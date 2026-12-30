# Curated by Paata Ivanisvili
# Hostile audit of N066 T3, 7.8 and 7.9: the form Q(h,h)=int w[Im(conj V~ V~')+|V~|^2 alpha'] near a stop, on exact orbits of the linear field
# X_a'=-lam' X_a, X_b'=lam X_b (lam=lam'+2, e_a=1, e_b=kappa*i), stop at r=0, constraint V~(0)=0: V~=-int_r^0 (r<0), V~=int_0^r (r>0).
# Test functions h=exp(zeta u)(u-q)^{m_j} (q = the stop). Claims: type B (max of J_zeta near the stop, a>0): sign Q = sign b for all j, also when both sides
# of the stop contribute; different m_j almost orthogonal. All quantities are scaled by exp(-2 max J_j).
import numpy as np, numba as nb, sys
from multiprocessing import Pool
@ nb.njit
def forms(zr, zi, kap, lp, xc, ms, Rs, Re, dt):
    lam = lp + 2; J = len(ms); n1 = int(Rs / dt); n2 = int(Re / dt); z = zr + 1j * zi; res = np.zeros((J, J), np.complex128); side = np.zeros((J, 2)); mx = np.full(J, -1e300)
    xa0 = xc / np.sqrt(2.)
    def pt(r):
        Xa = xa0 * np.exp(-lp * r); Xb = xa0 * np.exp(lam * r); A = -xa0 * np.expm1(-lp * r) / lp if abs(lp) > 1e-12 else xa0 * r; B = xa0 * np.expm1(lam * r) / lam
        return Xa + 1j * kap * Xb, A + 1j * kap * B
    for s, n in ((-1, n1), (1, n2)):                      # first pass: maxima of J_j
        for i in range(1, n + 1):
            r = s * i * dt; X, u = pt(r); base = (z * u).real - r
            for j in range(J): mx[j] = max(mx[j], base + ms[j] * np.log(abs(u)))
    for s, n in ((-1, n1), (1, n2)):
        W = np.zeros(J, np.complex128); prev = np.zeros(J, np.complex128); xp = xc; rp = 0.     # W = w^{1/2} V~ (scaled), prev = w^{1/2} V~' at the previous point
        for i in range(1, n + 1):
            r = s * i * dt; X, u = pt(r); x = abs(X); fac = np.exp(r - rp) * xp / x; Fc = (X * X).conjugate() * 0 + 1.; ad = -(1 + lp) * (X * X).imag / (x * x) * (-1.)
            ad = (1 + lp) * (X * X).imag / (x * x)        # alpha' = c_I = Im(F X/conj X), F=|F|=1+lam' (slow direction e_a=1)
            base = z * u - r
            for j in range(J):
                y = z * X + ms[j] * X / u; cur = y / x * np.exp(base + ms[j] * np.log(u) - mx[j])         # w^{1/2} V~' = y e^{J}/x (complex phase kept)
                W[j] = fac * W[j] + s * dt * (fac * prev[j] + cur) / 2 * 1.; prev[j] = cur
            for j in range(J):
                for l in range(J):
                    v = (np.conj(W[j]) * prev[l] - W[l] * np.conj(prev[j])) / 2j + np.conj(W[j]) * W[l] * ad
                    res[j, l] += v * dt
                    if j == l: side[j, 0 if s < 0 else 1] += v.real * dt
            xp = x; rp = r
    return res, side, mx
def job(seed):
    rng = np.random.default_rng(seed); Lam = 10 ** rng.uniform(3.2, 4.2); m0 = int(rng.integers(120, 400)); ms = np.array([m0 + j * max(40, int(m0 ** .8)) for j in range(3)], float); lp = rng.uniform(.0, 2.5); xc = 10 ** rng.uniform(-3, 1) / Lam; kap = rng.choice([-1, 1])
    # type B: J_zeta decreases away from the stop on the incoming side: a > 1/X_a at the relevant distance; |a|,|b| >= .1|zeta|
    th = rng.uniform(.12, np.pi / 2 - .12) * rng.choice([-1, 1]); z = Lam * np.exp(1j * th); a, b = z.real, z.imag; Amax = 6 * ms[-1] / a
    # incoming length: until A = Amax
    lam = lp + 2; xa0 = xc / np.sqrt(2); Rs = np.log1p(lp * Amax / xa0) / lp if lp > 1e-3 else Amax / xa0
    if Rs > 60: return None
    Bmax = 6 * ms[-1] / abs(b); Re = np.log1p(lam * Bmax / xa0) / lam
    G = lambda A: a - 1 / (xa0 + lp * A)
    if G(ms[0] / (2 * a)) <= .1 * a: return None           # slow leg not dominated by the spatial decay: not of type B at this place
    if kap * b < 0: Re = min(Re, np.log1p(lam * .2 / Lam / xa0) / lam)   # J_zeta increases on the exit side: excluded by type B (sup would be elsewhere); keep only a short exit piece
    dt = min(2e-3, .03 / (Lam * max(xa0 + lp * Amax, xa0 + lam * Bmax if kap * b > 0 else xa0)))
    if (Rs + Re) / dt > 6e6: return None
    Q, side, mx = forms(a, b, kap, lp, xc, ms, Rs, Re, dt); d = np.diag(Q).real; off = max(abs(Q[j, l]) / np.sqrt(abs(d[j] * d[l])) for j in range(3) for l in range(3) if j != l)
    ev = np.linalg.eigvalsh((Q + Q.conj().T) / 2 / np.sqrt(np.outer(abs(d), abs(d)))) * np.sign(b)
    return bool((np.sign(d) == np.sign(b)).all()), off, ev.min(), kap * b > 0, float(min(side[:, 1] / d) if kap * b > 0 else 0), float(max(side[:, 1] / d) if kap * b > 0 else 0), (round(Lam), m0, round(lp, 2), round(xc * Lam, 4), round(th, 2), int(kap))
if __name__ == "__main__":
    forms(100., 50., 1, .5, .01, np.array([5., 9., 13.]), 1., 1., .01)
    with Pool(8) as P: R = [r for r in P.map(job, range(int(sys.argv[1])), chunksize=1) if r]
    print("cases %d (exit side contributing in %d); sign Q(h_j,h_j) = sign b in all: %s; largest normalised off-diagonal %.3g; smallest eigenvalue of sigma*Q (normalised) %.3f" % (len(R), sum(r[3] for r in R), all(r[0] for r in R), max(r[1] for r in R), min(r[2] for r in R)))
    bad = [r for r in R if not r[0]]; print("violations:", bad[:3]); ex = [r for r in R if r[3]]; print("share of the exit side in Q_jj ranges over [%.2g, %.3f]" % (min(r[4] for r in ex), max(r[5] for r in ex)))
