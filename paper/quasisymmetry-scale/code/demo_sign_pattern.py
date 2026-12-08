"""Numerical demonstration for Theorem A (main.tex, Section 4 and Appendix A) -- evidence only.

Surrogate for the normalized NPS function: F(zeta) = exp(e^R (e^zeta - 1)), F(0) = 1.
On the disc |zeta| <= rho with rho < 3*pi/2 it has exactly the structure used in the proof
(|F| <= 1 where e^x cos y <= 1, |F| <= exp(-e^R) where |y| in [pi/2, 3pi/2]); the true F_R of the
proof (built from the entire function E of NPS) is needed only for rho -> infinity.

The spherical harmonic (independent of the integral formula of Lemma 3.5):
    u(z) = T_n[f_N](z) = Re sum_{j=1}^N phi_j zeta^j F_{n,j}(|z|^2/(1+|z|^2)),   zeta = rho z / eps,
where F = sum phi_j zeta^j, f_N = (1/2) sum_{j=1}^N phi_j (rho t/eps)^j, eps = tan(c/(2n)), N <= n.
This is a genuine real spherical harmonic of degree n vanishing at the north pole (Lemma 3.3).

Reports, for several c (disc radius c/n): the maximum of u over grid points with zeta outside the
half-strip H = {|Im zeta| <= pi/2, Re zeta >= -a e^{-R}}, the spherical-area fraction of {u > 0},
and the area fraction of H inside the disc.
"""
import sys
import mpmath as mp

mp.mp.dps = 70


def taylor_coeffs(R, jmax):
    """phi_j for F(zeta) = exp(x (e^zeta - 1)), x = e^R, via F' = x e^zeta F."""
    x = mp.e ** R
    phi = [mp.mpf(1)]
    inv_fact = [mp.mpf(1)]
    for k in range(1, jmax + 2):
        inv_fact.append(inv_fact[-1] / k)
    for j in range(0, jmax):
        s = mp.fsum(phi[j - k] * inv_fact[k] for k in range(0, j + 1))
        phi.append(x * s / (j + 1))
    return phi


def hyp_table(n, N, xval):
    """F_{n,j}(x) = sum_k (-n)_k (n+1)_k x^k / (k! (j+1)_k), j = 1..N."""
    A = [mp.mpf(1)]
    for k in range(0, n):
        A.append(A[-1] * (-n + k) * (n + 1 + k) * xval / (k + 1))
    out = [None] * (N + 1)
    for j in range(1, N + 1):
        tot = mp.mpf(0)
        poch = mp.mpf(1)
        for k in range(0, n + 1):
            if k > 0:
                poch *= (j + k)
            term = A[k] / poch
            tot += term
            if k > 10 and abs(term) < mp.mpf(10) ** (-mp.mp.dps):
                break
        out[j] = tot
    return out


def run(c, n, R=1.5, rho=2.5, a=3.0, nr=24, nphi=240):
    phi = taylor_coeffs(R, n)
    # choose N: smallest N with tail sum_{j>N} |phi_j| rho^j < 1e-8 (estimated up to n)
    N = n
    tail = mp.mpf(0)
    for j in range(n, 0, -1):
        tail += abs(phi[j]) * mp.mpf(rho) ** j
        if tail > mp.mpf('1e-8'):
            N = j
            break
    eps = mp.tan(mp.mpf(c) / (2 * n))
    maxF = mp.exp(mp.e ** R * (mp.e ** rho - 1))
    worst_outside = -mp.inf
    pos_area = mp.mpf(0)
    tot_area = mp.mpf(0)
    H_area = mp.mpf(0)
    for ir in range(nr):
        r = eps * (ir + 0.5) / nr                      # midpoint radii
        xval = r ** 2 / (1 + r ** 2)
        Ftab = hyp_table(n, N, xval)
        w_r = r * (eps / nr) * 4 / (1 + r ** 2) ** 2    # spherical area weight (times dphi)
        for ip in range(nphi):
            ang = 2 * mp.pi * (ip + 0.5) / nphi
            z = r * mp.expj(ang)
            zeta = rho * z / eps
            s = mp.mpc(0)
            zp = mp.mpc(1)
            for j in range(1, N + 1):
                zp *= zeta
                s += phi[j] * zp * Ftab[j]
            u = mp.re(s)
            inH = (abs(mp.im(zeta)) <= mp.pi / 2) and (mp.re(zeta) >= -a * mp.e ** (-R))
            tot_area += w_r
            if inH:
                H_area += w_r
            if u > 0:
                pos_area += w_r
            if not inH:
                worst_outside = max(worst_outside, u)
    return dict(c=c, n=n, N=N, maxF=float(maxF), worst_outside=float(worst_outside),
                pos_frac=float(pos_area / tot_area), H_frac=float(H_area / tot_area),
                J0c=float(mp.besselj(0, c)))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 260
    cs = [float(v) for v in sys.argv[2:]] if len(sys.argv) > 2 else [1.0, 2.0, 2.3, 2.7, 3.2]
    for c in cs:
        res = run(c, n)
        print(f"c={res['c']:.2f} n={res['n']} N={res['N']}  max|F| on B(0,rho)={res['maxF']:.2e}  "
              f"J0(c)={res['J0c']:+.3f}  max u outside H={res['worst_outside']:+.4f}  "
              f"area frac(u>0)={res['pos_frac']:.4f}  area frac(H)={res['H_frac']:.4f}", flush=True)
