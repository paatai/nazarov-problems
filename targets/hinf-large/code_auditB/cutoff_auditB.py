"""Audit B: the Lemma B.4 chain with the outer cutoff ACTIVE (evidence only; single-threaded).

psi = 1 (b = ||1||_* = 1, norming function nu = 1, ||psi||_2 = 1), so Y = max(sqrt2 s, 8 m/(p(1) theta)) is about 26-28
for theta in {0.9, 0.95}, below max V for spike inputs. f = c0 + c1 h with h = analytic, mean-zero part of a narrow spike,
f' = f - t psi. Checked links (each must hold):
  D1  ||1-O||^2 <= 2 int log+(V/Y)                              (paper Lemma 4.6(ii); discrete outer function)
  D2  2 int log+(V/Y) <= 2 sum_i (sqrt2/Y) X_{Y/sqrt2}(u_i)
  D3  ... <= 16 m^2/(p(1)^2 Y^2) + 32 sqrt2 sqrt(lam)/(s p(1) Y)  (Lemma B.1(b) at R = Y/sqrt2)
  D4  ... <= theta^2 b^2
  P   |<tau,psi>| >= (1-theta) b
  W   int |tau|^2/omega(V) <= 1 + 2 s^-2 (sigma + e(lam, Y/s))
  B   Br >= (t^2/2)|<tau,psi>|^2/int|tau|^2/omega(V) >= Lemma B.4 bound
"""
import numpy as np
from tails_auditB import M, AN, Z, SIG, PowFun, partial_min, outer, proj, nrm


def spike_part(w):
    u = np.zeros(M)
    u[:w] = 1.0
    c = np.fft.fft(u.astype(complex)) / M
    c[~AN] = 0
    c[0] = 0
    h = np.fft.ifft(c) * M
    return h / nrm(h)


def run(fun, lam, w, c0, t, thetas=(0.9, 0.95)):
    h = spike_part(w)
    c1 = np.sqrt(1 - c0 ** 2)
    f = c0 + c1 * np.exp(0.4j) * h
    fp = f - t
    sc = max(1.0, nrm(f), nrm(fp))
    f, fp = f / sc, fp / sc
    g, kv, G, e1 = partial_min(f, fun, lam)
    gp, kpv, Gp, e2 = partial_min(fp, fun, lam)
    u1, u2 = np.abs(g), np.abs(gp)
    V = np.sqrt(u1 ** 2 + u2 ** 2)
    Br = np.mean(fun.phi(u2)) - np.mean(fun.phi(u1)) - np.mean((G * np.conj(gp - g)).real)
    s, m, p1, b = fun.s, fun.m, fun.p(1.0), 1.0
    tt = t / sc
    print(f"  w={w} c0={c0} t={t}: ||f||={nrm(f):.3f} ||f'||={nrm(fp):.3f} max V={V.max():.1f} EL=({e1:.1e},{e2:.1e})")
    ok_all = True
    for th in thetas:
        Y = max(np.sqrt(2) * s, 8 * m / (p1 * th * b))
        O = outer(np.minimum(1.0, Y / V))
        if np.abs(O).max() > 1:
            O = O / np.abs(O).max()
        d1 = nrm(1 - O) ** 2
        d1b = 2 * np.mean(np.log(np.maximum(V / Y, 1.0)))
        d2 = 2 * sum((np.sqrt(2) / Y) * np.mean(np.maximum(u - Y / np.sqrt(2), 0)) for u in (u1, u2))
        d3 = 16 * m ** 2 / (p1 ** 2 * Y ** 2) + 32 * np.sqrt(2) * np.sqrt(lam) / (s * p1 * Y)
        d4 = th ** 2 * b ** 2
        ip = abs(np.mean(O))
        wint = np.mean(np.abs(O) ** 2 / fun.omega(V))
        e = 8 * np.sqrt(lam) * (1 + fun.dPsi(Y / s)) / p1
        D = 1 + 2 * (SIG[fun.a] + e) / s ** 2
        cs = 0.5 * tt ** 2 * ip ** 2 / wint
        lem = 0.5 * tt ** 2 * (1 - th) ** 2 * b ** 2 / D
        frac = np.mean(V > Y)
        ok = (d1 <= d1b * (1 + 1e-6) + 1e-12 and d1b <= d2 + 1e-12 and d2 <= d3 and d3 <= d4 and ip >= (1 - th) * b
              and wint <= D and Br >= cs * (1 - 1e-6) and cs >= lem)
        ok_all &= ok
        print(f"    theta={th}: Y={Y:.2f} m(V>Y)={frac:.4f} | ||1-O||^2={d1:.3e} <= 2int log+={d1b:.3e} <= tails={d2:.3e} "
              f"<= B.1 bound={d3:.3e} <= theta^2={d4:.3f} | |<tau,psi>|={ip:.4f} >= {1-th:.2f} | weight={wint:.4f} <= D={D:.4f} "
              f"| Br={Br:.3e} >= CS={cs:.3e} >= lemma={lem:.3e} | all: {ok}")
    return ok_all


def main():
    lam = 1e-6
    ok = True
    for fun in (PowFun(0.75, 1.0), PowFun(0.75, 5.16479299)):
        print(f"Lemma B.4 with active cutoff: alpha={fun.a} s={fun.s} M={M} lam={lam:g}")
        for w, c0, t in [(1, 0.3, 0.6), (1, 0.1, 0.2), (2, 0.3, 0.6), (1, 0.5, 1.0)]:
            ok &= run(fun, lam, w, c0, t)
        print()
    print("ALL LINKS HOLD:", ok)


if __name__ == "__main__":
    main()
