"""Numerics for the kinked-background construction of Theorems B and B_k of main.tex (Sections 6-8, Appendix A).
Evidence only.

k = 1 (one diameter-vein):  p(zeta) = i*zeta*s(zeta),          s(zeta) = erf(-2iA sinh(zeta/2)).
k = 2 (two diameters):       p(zeta) = -i*zeta^2*s(zeta)*s(-i*zeta).
The spherical harmonic is u = T_n[p_N(rho*t/eps)], eps = tan(c/(2n)), evaluated directly from the definition
T_n[p](z) = 2 Re sum_j p_j (rho z/eps)^j F_{n,j}(|z|^2/(1+|z|^2))  (p_0 = 0),  F_{n,j} = 2F1(-n, n+1; 1+j; .).
p has real Taylor coefficients, so u = 2 sum_j p_j (rho|z|/eps)^j F_{n,j}(x) cos(j psi).
The code uses the surrogate s: the dbar-correction that turns s into the entire jump function S of main.tex,
Section 6, is omitted. On the discs |zeta| <= rho < 3*pi/2 used here, s has a single strip of large values, and for
pi/2 <= |Im zeta| <= 3*pi/2 it is within e^{-2A^2}/(sqrt(2 pi) A cosh(Re zeta/2)) of sgn(Im zeta). The difference S - s
is small but not negligible: for A = 1.5 it is about 8e-6 on |zeta| <= 3 and 5e-5 on |zeta| <= 3.8 (jump_S.py).
Since u is T_n of a polynomial of degree N <= n, it is an exact element of H_n, so every certified sign is the sign of
a genuine spherical harmonic with the predicted structure; it is not the harmonic of the theorems.
Ball arithmetic (python-flint); every printed sign is certified unless reported otherwise. Single-threaded.

Usage: python3 kinked_sign.py k n A rho c1 c2 ...
"""
import math
import sys

from flint import arb, acb, ctx


def s_coeffs(A, M, prec):
    """Taylor coefficients (complex, as acb) of s(zeta) = erf(-2iA sinh(zeta/2)) up to degree M.
    s' = -i (2A/sqrt(pi)) G(zeta) cosh(zeta/2),  G = exp(2A^2 (cosh zeta - 1))  (positive coefficients)."""
    ctx.prec = prec
    A = arb(A)
    # F = 2A^2 (cosh zeta - 1): coefficients F_m
    F = [arb(0)] * (M + 2)
    fact = [arb(1)]
    for m in range(1, M + 3):
        fact.append(fact[-1] * m)
    for m in range(2, M + 2, 2):
        F[m] = 2 * A * A / fact[m]
    # G = exp(F):  (m+1) G_{m+1} = sum_{k=0}^{m} (k+1) F_{k+1} G_{m-k}
    G = [arb(0)] * (M + 2)
    G[0] = arb(1)
    for m in range(0, M + 1):
        tot = arb(0)
        for k in range(0, m + 1):
            if F[k + 1] != 0 and G[m - k] != 0:
                tot += (k + 1) * F[k + 1] * G[m - k]
        G[m + 1] = tot / (m + 1)
    # C = cosh(zeta/2)
    C = [arb(0)] * (M + 2)
    for l in range(0, M + 2, 2):
        C[l] = arb(1) / (arb(2) ** l * fact[l])
    H = [arb(0)] * (M + 1)
    for m in range(0, M + 1, 2):
        tot = arb(0)
        for l in range(0, m + 1, 2):
            tot += G[m - l] * C[l]
        H[m] = tot
    pref = 2 * A / arb.pi().sqrt()
    s = [acb(0)] * (M + 2)
    for m in range(0, M + 1, 2):
        s[m + 1] = acb(0, -1) * pref * H[m] / (m + 1)
    return s


def p_coeffs(k, A, N, prec):
    """Real Taylor coefficients of p (degree <= N)."""
    s = s_coeffs(A, N, prec)
    if k == 1:
        p = [arb(0)] * (N + 1)
        for j in range(1, N):
            if j + 1 <= N:
                p[j + 1] = (acb(0, 1) * s[j]).real
        return p
    if k == 2:
        # S2 = -s(zeta) s(-i zeta);  p = i zeta^2 S2
        t = [acb(0)] * (N + 1)
        for j in range(N + 1):
            if j < len(s):
                t[j] = s[j] * acb(0, -1) ** j
        prod = [acb(0)] * (N + 1)
        for a in range(1, N + 1, 2):
            if s[a] == 0:
                continue
            for b in range(1, N + 1 - a, 2):
                prod[a + b] += s[a] * t[b]
        p = [arb(0)] * (N + 1)
        for j in range(0, N - 1):
            val = acb(0, 1) * (-prod[j])
            p[j + 2] = val.real
        return p
    raise ValueError(k)


def hyp_row(n, N, X):
    tiny = arb(2) ** (-(ctx.prec + 20))
    Aser = [arb(1)]
    for kk in range(n):
        Aser.append(Aser[-1] * (kk - n) * (n + 1 + kk) * X / (kk + 1))
        if kk > 10 and abs(Aser[-1]) < tiny:
            break
    out = [None] * (N + 1)
    for j in range(0, N + 1):
        tot, poch = arb(0), arb(1)
        for kk in range(len(Aser)):
            if kk > 0:
                poch *= (j + kk)
            tot += Aser[kk] / poch
        out[j] = tot
    return out


def cos_table(N, psi):
    # cos(j psi) evaluated independently for each j: Horner in e^{i psi} inflates ball radii geometrically
    # (rectangular complex balls), although the actual rounding error stays small.
    return [arb(0)] + [(j * psi).cos() for j in range(1, N + 1)]


def cos_sum(b, ct):
    acc = arb(0)
    for j in range(1, len(b)):
        if b[j] != 0:
            acc += b[j] * ct[j]
    return acc


def main():
    k = int(sys.argv[1]); n = int(sys.argv[2]); A = float(sys.argv[3]); rho = float(sys.argv[4])
    cs = [float(x) for x in sys.argv[5:]]
    # size estimate of the largest Taylor term on |zeta| = rho (Cauchy on a slightly larger circle)
    Nmax = n
    prec0 = 64 + int(3.33 * (A * A * 2 * math.cosh(rho + 1.0) * k / math.log(10) + 60))
    p = p_coeffs(k, A, Nmax, prec0)
    # truncation degree: tail sum_{j>N} |p_j| rho^j < 1e-15
    tail, N = arb(0), Nmax
    for j in range(Nmax, 0, -1):
        tail += abs(p[j]) * arb(rho) ** j
        if tail > arb(1e-15):
            N = j
            break
    N = min(N + 4, Nmax)
    lg = max(float((abs(p[j]).mid() * arb(rho) ** j).log()) / math.log(10)
             for j in range(1, N + 1) if abs(p[j]).mid() > 0)
    prec = 64 + int(3.33 * (lg + 45))
    print(f"k={k} n={n} A={A} rho={rho}: truncation N={N} (tail < 1e-15), largest term ~1e{lg:.1f}, "
          f"prec={prec} bits; tail check |p_n| rho^n = {float((abs(p[Nmax]) * arb(rho) ** Nmax).mid()):.1e}", flush=True)
    p = p_coeffs(k, A, N, prec)
    ctx.prec = prec
    pi = arb.pi()
    nr, nphi = 24, 192
    psis = [2 * pi * (ip + arb(0.5)) / nphi for ip in range(nphi)]
    cts = [cos_table(N, psi) for psi in psis]
    for c in cs:
        eps = (arb(c) / (2 * n)).tan()
        worst_off, worst_dev = -1e300, 0.0
        pos = tot = strip = 0.0
        unc, maxrad, noff, unc_off = 0, 0.0, 0, 0
        for ir in range(nr):
            r = eps * (ir + arb(0.5)) / nr
            X = r * r / (1 + r * r)
            Fr = hyp_row(n, max(N, k), X)
            q = arb(rho) * r / eps
            b = [arb(0)] * (N + 1)
            qp = arb(1)
            for j in range(1, N + 1):
                qp *= q
                b[j] = 2 * p[j] * qp * Fr[j]
            w = float((r * (eps / nr) * 4 / (1 + r * r) ** 2).mid())
            zr = float(q.mid())
            Fk = float(Fr[k].mid())
            for ip in range(nphi):
                psi = psis[ip]
                u = cos_sum(b, cts[ip])
                rad = float(u.rad())
                maxrad = max(maxrad, rad)
                uf = float(u.mid())
                if abs(uf) <= rad:
                    unc += 1
                ps = float(psi.mid())
                x_, y_ = zr * math.cos(ps), zr * math.sin(ps)
                if k == 1:
                    off = abs(y_) >= math.pi / 2
                    bg = -2 * abs(y_) * Fk
                else:
                    off = abs(y_) >= math.pi / 2 and abs(x_) >= math.pi / 2
                    bg = -2 * abs(2 * x_ * y_) * Fk
                tot += w
                strip += 0.0 if off else w
                pos += w if uf > 0 else 0.0
                if off:
                    worst_off = max(worst_off, uf)
                    worst_dev = max(worst_dev, abs(uf - bg))
                    noff += 1
                    unc_off += 1 if abs(uf) <= rad else 0
        print(f"  c={c:5.3f}: max u off strips = {worst_off:+.4f} | max |u - background| off strips = {worst_dev:.4f} | "
              f"frac(u>0) = {pos / tot:.4f} | frac(strips) = {strip / tot:.4f} | max radius {maxrad:.1e}, "
              f"uncertified signs {unc}/{nr * nphi} (off strips {unc_off}/{noff})", flush=True)


if __name__ == "__main__":
    main()
