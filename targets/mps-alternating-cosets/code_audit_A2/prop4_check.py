"""Curated by Paata Ivanisvili
Audit A2, check 2: Proposition 4 on finite sections of the completed sequence.  For the linear map b -> T_k (data on J_k) we compute
 op    = norm l^2(J_k) -> L^2(I);
 sup   = max over ALL flat data |b| <= 2^-k and all t of |T_k(t)|   (= max_t 2^-k sum |psi_lambda(t)|, exact on a grid of t);
 dec   = max over y in {1, next blocks} of  y^2 4^-k * norm(b -> (T_k^(y+l))_{l>=0});
 int   = error of the interpolation conditions on Lambda;  typ = error of the sampling formula at other points (type exactly pi)."""
from common import *
import sys
def tk(lam, a, k, wide=6):
    top = lam[min(len(lam), 2 ** (k + 1)) - 1]; X = int(wide * max(top, 16)); lam = lam[lam <= 3 * top + 8]
    z, pos, f = complete(lam, a, X, X); r = np.arange(1, len(lam) + 1); J = np.where((r >= 2 ** k) & (r < 2 ** (k + 1)))[0]
    z = z - lam[0] + 1; lam = lam - lam[0] + 1; assert abs(z[np.argmin(abs(z))]) < 1e-9
    G = np.sinc(z[:, None] - z[None, :]); P = np.zeros((len(z), len(J))); P[pos[J], np.arange(len(J))] = 1 / V(lam[J], k); c = np.linalg.solve(G, P)
    ev = lambda y: V(y, k)[:, None] * (np.sinc(y[:, None] - z[None, :]) @ c)
    ys = np.arange(-X, X) + .5; E = ev(ys); op = np.linalg.norm(E, 2)
    t = np.linspace(-.5, .5, 1601); psi = np.exp(-2j * np.pi * np.outer(t, ys)) @ E; sup = 2.0 ** -k * np.abs(psi).sum(1).max()
    I = np.zeros((len(lam), len(J))); I[J, np.arange(len(J))] = 1; inter = np.abs(ev(lam + 1e-9) - I).max()
    yt = np.random.default_rng(1).uniform(-X / 3, X / 3, 40); typ = np.abs(np.sinc(yt[:, None] - ys[None, :]) @ E - ev(yt)).max()
    dec = 0
    for y in [1.0] + [lam[i] for i in (2 ** (k + 1) - 1, 2 ** (k + 1) + 2 ** k) if i < len(lam)]:
        g = np.arange(0, int(X / 2)) + y; g = g[np.abs(g - np.rint(g)) < 2]; dec = max(dec, y ** 2 / 4 ** k * np.linalg.norm(ev(g + 1e-9), 2))
    return op, sup, dec, inter, typ
if __name__ == "__main__":
    print("runs of equal length L alternately in Z and theta+Z"); 
    for theta in (0.0, .25, .4, .45, .49, .499, .5):
        for L in (4, None):
            row = []
            for k in (3, 5, 7, 8):
                l = L or 2 ** (k - 1); op, sup, dec, i, ty = tk(alternating(theta, l, 3 * 2 ** (k + 1)), 0.0, k); row.append("k=%d: %5.2f %5.2f %5.2f (%.0e %.0e)" % (k, op, sup, dec, i, ty))
            print("theta=%.3f L=%s  op sup dec (int typ) " % (theta, L or "2^(k-1)"), " | ".join(row), flush=True)
    print("random sets, gaps up to 2Q, residues in [0, eta]"); rnd = np.random.default_rng(7)
    for eta in (.2, .4, .48):
        for mode in ('iid', 'ends', 'walk', 'blocks'):
            m = np.zeros(5)
            for k in (2, 4, 6, 7):
                for rep in range(4 if k < 6 else 1): m = np.maximum(m, tk(random_set(eta, 3 * 2 ** (k + 1), rnd, mode), 0.0, k))
            print("eta=%.2f %-6s  max over k = 2,4,6,7:  op %.2f  sup %.2f  dec %.2f  (int %.0e, typ %.0e)" % (eta, mode, *m), flush=True)
