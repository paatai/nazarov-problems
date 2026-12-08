"""Independent recomputation of the sign pattern of Theorems B and B_k of main.tex (Appendix A). Evidence only.

Independent of kinked_sign.py in every step:
  * Taylor coefficients of p(zeta) = i zeta^k S_k(zeta), S_k = (-1)^(k-1) prod_l s(e^{-i pi l/k} zeta), s = erf(-2iA sinh(zeta/2)),
    from Arb's power-series erf composed with the series of -2iA sinh(zeta/2) (not the ODE recursion of kinked_sign.py); for k = 1,
    rho <= 3 they are cross-checked against a ball-arithmetic DFT of p on |zeta| = 1.3 rho (M = 4096; aliasing negligible there);
  * F_{n,j}(x) = 2F1(-n, n+1; 1+j; x) from Arb's hypgeom_2f1 (not a hand-written series);
  * a different polar grid (offset radii and angles) plus the outer rim r = eps (n theta = c) and points on the strip edges.
As in kinked_sign.py, the dbar-correction is omitted: on |Im zeta| < 3pi/2 the function s has one strip of large values and
satisfies the analogue of (S1) (jump_S.py measures |S - s| ~ 1e-5 on |zeta| <= 3.8 for A = 1.5); the computed u is an exact
element of H_n (T_n of a polynomial of degree N <= n), so every certified sign is a sign of a genuine spherical harmonic, though
not the harmonic of the theorems.
Usage: python3 sign_check.py k n A rho c1 c2 ...
Single-threaded.
"""
import math
import sys

from flint import arb, acb, ctx


def p_coeffs_dft(k, A, rho, Nmax, prec, M=4096):
    ctx.prec = prec
    R = arb(rho) * arb("1.3")
    Aa = arb(A)
    pi = arb.pi()
    vals = []
    rots = [acb(arb(-l) / k).exp_pi_i() for l in range(k)]
    for m in range(M):
        w = acb(arb(2 * m) / M).exp_pi_i() * R
        prod = acb(1)
        for l in range(k):
            zz = rots[l] * w
            prod *= (acb(0, -2) * Aa * (zz / 2).sinh()).erf()
        if (k - 1) % 2 == 1:
            prod = -prod
        vals.append(acb(0, 1) * w ** k * prod)
    # forward DFT with e^{-2 pi i j m / M}: c_j = (1/M) sum_m p(R w_m) w_m^{-j} = p_j R^j (+ aliasing)
    ft = acb.dft(vals)
    coeffs = []
    for j in range(Nmax + 1):
        cj = ft[j] / M / R ** j
        coeffs.append(cj)
    # aliasing bound: |sum_{l>=1} p_{j+lM} R^{j+lM}| / R^j <= sum_l max_{|z|=R2}|p| (R/R2)^{j+lM} / R^j  (Cauchy on |z| = R2)
    R2 = arb(rho) * arb("1.6")
    # crude max of |p| on |z| = R2:  |erf Z| <= 1 + (2/sqrt(pi)) |Z| e^{|Z|^2},  |Z| <= 2A cosh(R2/2)
    Zb = 2 * Aa * (R2 / 2).cosh()
    smax = 1 + 2 / pi.sqrt() * Zb * (Zb * Zb).exp()
    pmax = R2 ** k * smax ** k
    alias = pmax * (R / R2) ** M / (1 - (R / R2) ** M)
    return coeffs, R, alias


def p_coeffs_series(k, A, Nmax, prec):
    """Taylor coefficients of p = i zeta^k S_k via Arb power series: s = erf(Z), Z = -2iA sinh(zeta/2)."""
    from flint import acb_series
    ctx.prec = prec
    L = Nmax + 1
    ctx.cap = L
    Zc = [acb(0)] * L
    fact = arb(1)
    for m in range(1, L):
        fact *= m
        if m % 2 == 1:
            Zc[m] = acb(0, -2) * arb(A) / (arb(2) ** m * fact)
    s = acb_series(Zc, prec=L).erf()
    sc = [s.coeffs()[j] if j < len(s.coeffs()) else acb(0) for j in range(L)]
    prod = None
    for l in range(k):
        rot = [sc[j] * acb(arb(-l * j) / k).exp_pi_i() for j in range(L)]
        ser = acb_series(rot, prec=L)
        prod = ser if prod is None else prod * ser
    pc = prod.coeffs()
    pc = [pc[j] if j < len(pc) else acb(0) for j in range(L)]
    sign = -1 if (k - 1) % 2 == 1 else 1
    out = [acb(0)] * L
    for j in range(k, L):
        out[j] = acb(0, 1) * sign * pc[j - k]
    return out


def main():
    k = int(sys.argv[1]); n = int(sys.argv[2]); A = float(sys.argv[3]); rho = float(sys.argv[4])
    cs = [float(x) for x in sys.argv[5:]]
    Nmax = n
    # working precision: largest term ~ max |p| on |z| = rho
    est = k * 2 * A * A * math.cosh(rho) / math.log(10) + 3
    prec = 64 + int(3.33 * (est + 60))
    coeffs = p_coeffs_series(k, A, Nmax, prec + Nmax + 300)
    if rho <= 3.0 and k == 1:
        cd, R, alias = p_coeffs_dft(k, A, rho, Nmax, prec)
        ctx.prec = prec
        dmax = max(float((abs(coeffs[j] - cd[j]) * arb(rho) ** j).mid()) for j in range(Nmax + 1))
        print(f"  cross-check: max_j |p_j(series) - p_j(DFT on |z|={float(R.mid()):.2f})| rho^j = {dmax:.1e}")
    R, alias = arb(0), arb(0)
    ctx.prec = prec
    imag_max = max(abs(c.imag) * arb(rho) ** j for j, c in enumerate(coeffs))
    p = [c.real for c in coeffs]
    # truncation degree
    tail, N = 0.0, Nmax
    for j in range(Nmax, 0, -1):
        tail += float((abs(p[j]) * arb(rho) ** j).upper())
        if tail > 1e-15:
            N = j
            break
    N = min(N + 4, Nmax)
    wid = max(float((p[j].rad()) * arb(rho) ** j) for j in range(1, N + 1))
    print(f"  truncation: tail sum_(j>N) |p_j| rho^j <= {tail:.1e} (upper bounds); max ball radius of p_j rho^j, j<=N: {wid:.1e}")
    big = max(float((abs(p[j]) * arb(rho) ** j).mid()) for j in range(1, N + 1))
    print(f"k={k} n={n} A={A} rho={rho}: Arb series coefficients, prec={prec} bits; "
          f"max_j |Im p_j| rho^j = {float(imag_max.mid()):.1e} (real coefficients expected); "
          f"N={N}, largest term {big:.2e}", flush=True)
    pi = arb.pi()
    nr, nphi = 20, 176
    radial = [(ir + arb("0.37")) / nr for ir in range(nr)] + [arb(1)]
    psis = [2 * pi * (ip + arb("0.21")) / nphi for ip in range(nphi)]
    lines = [l * math.pi / k for l in range(k)]
    cos_tab = [[arb(0)] + [(j * psi).cos() for j in range(1, N + 1)] for psi in psis]
    for c in cs:
        eps = (arb(c) / (2 * n)).tan()
        worst_off, worst_dev, unc_off, noff = -1e300, 0.0, 0, 0
        pos = tot = 0.0
        for ir, fr in enumerate(radial):
            r = eps * fr
            X = r * r / (1 + r * r)
            F = [X.hypgeom_2f1(arb(-n), arb(n + 1), arb(1 + j)) for j in range(N + 1)]
            q = arb(rho) * fr
            coef = [arb(0)] * (N + 1)
            qp = arb(1)
            for j in range(1, N + 1):
                qp *= q
                coef[j] = 2 * p[j] * qp * F[j]
            zr = float(q.mid())
            Fk = float(F[k].mid())
            w = float((r * (eps / nr) * 4 / (1 + r * r) ** 2).mid()) if ir < nr else 0.0
            for ip, psi in enumerate(psis):
                ct = cos_tab[ip]
                u = arb(0)
                for j in range(1, N + 1):
                    if coef[j] != 0:
                        u += coef[j] * ct[j]
                ps = float(psi.mid())
                zeta = complex(zr * math.cos(ps), zr * math.sin(ps))
                dists = [abs((zeta * complex(math.cos(-t), math.sin(-t))).imag) for t in lines]
                off = min(dists) >= math.pi / 2
                uf = float(u.mid())
                tot += w
                pos += w if uf > 0 else 0.0
                if off:
                    noff += 1
                    bg = -2 * abs((zeta ** k).imag) * Fk
                    worst_off = max(worst_off, uf)
                    worst_dev = max(worst_dev, abs(uf - bg))
                    if abs(uf) <= float(u.rad()):
                        unc_off += 1
        print(f"  c={c:6.3f}: max u off strips = {worst_off:+.4f} | max |u - bg| off strips = {worst_dev:.4f} | "
              f"frac(u>0) (interior grid) = {pos / tot:.4f} | off-strip points {noff}, uncertified {unc_off}", flush=True)


if __name__ == "__main__":
    main()
