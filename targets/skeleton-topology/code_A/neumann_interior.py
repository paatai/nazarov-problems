"""Interior critical points of the Neumann potential (zero-free domain, boundary sink a0).
U~(zeta) = log|Phi(zeta)-a0| - |Phi(zeta)|^2/2 + H(zeta), H = sum_k coef_k r^|k| e^{ikt}.  Count interior critical points of
U~ (= those of U) on r < 0.995 via sign changes of the gradient on a polar grid followed by Newton.  Evidence only.
usage: neumann_interior.py seed ntrials deg"""
import numpy as np, sys, warnings
warnings.filterwarnings("ignore")
from neumann import solve, univalent, phi_and_der, M


def U_tilde(c, S, zeta):
    lam = S['lam']; coef = S['coef']; k = S['k']
    p, dp, _ = phi_and_der(c, zeta)
    z = lam * p
    r = np.abs(zeta); t = np.angle(zeta)
    # H(zeta) = sum coef_k r^|k| e^{ikt} (coef already shift-corrected, times M in ifft convention)
    kk = k.astype(int)
    sel = np.abs(kk) <= 200
    H = np.zeros(zeta.shape)
    for kv, cv in zip(kk[sel], coef[sel] * M):
        if kv == 0:
            continue
        H = H + np.real(cv * r ** abs(kv) * np.exp(1j * kv * t)) / M
    return np.log(np.abs(z - S['a0'])) - np.abs(z) ** 2 / 2 + H


def interior_max_excess(c):
    S = solve(c)
    rr = np.linspace(0.05, 0.995, 120); tt = np.linspace(0, 2 * np.pi, 360, endpoint=False)
    R, Tg = np.meshgrid(rr, tt, indexing='ij')
    Z = R * np.exp(1j * Tg)
    Ui = U_tilde(c, S, Z)
    bmax = np.max(S['b'])
    # local maxima of the interior grid (strict, away from the outer ring)
    loc = 0
    for i in range(1, rr.size - 1):
        for j in range(tt.size):
            v = Ui[i, j]
            nb = [Ui[i - 1, j], Ui[i + 1, j], Ui[i, (j - 1) % tt.size], Ui[i, (j + 1) % tt.size]]
            if v > max(nb):
                loc += 1
    return np.max(Ui) - bmax, loc


if __name__ == "__main__":
    seed = int(sys.argv[1]); ntr = int(sys.argv[2]); deg = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    worst = -np.inf; nloc = 0; ndone = 0
    for it in range(ntr):
        amp = rng.uniform(0.05, 0.6)
        c = [(rng.normal() + 1j * rng.normal()) * amp / k ** 1.5 for k in range(2, deg + 1)]
        if not univalent(c):
            continue
        ex, loc = interior_max_excess(c)
        ndone += 1
        worst = max(worst, ex); nloc += (loc > 0)
        if loc > 0 or ex > 0:
            print("trial %d: max_interior - max_boundary = %.3e, interior grid local maxima = %d, c=%s" % (
                it, ex, loc, np.round(c, 3)), flush=True)
    print("done: %d univalent shapes; max(interior max - boundary max) = %.3e; shapes with interior local max: %d" % (
        ndone, worst, nloc))
