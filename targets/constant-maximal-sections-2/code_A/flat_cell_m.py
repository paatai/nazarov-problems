# Curated by Paata Ivanisvili
# Flat cell problem with m(psi) = sum_{j<=J} a_j cos((2j+1)psi) + b_j sin((2j+1)psi) (few free parameters), g odd doubly periodic.
import numpy as np, sys
from flat_cell import Flat
class FlatM(Flat):
    def __init__(s, N, k1, k2, sigma, J):
        super().__init__(N, k1, k2, sigma)
        psi = np.arctan2(s.u[:, 1], s.u[:, 0])
        P = []
        for j in range(J+1):
            P += [np.cos((2*j+1)*psi), np.sin((2*j+1)*psi)]
        s.P = np.array(P).T
    def resid(s, c, mfun=None):
        A = s.quad(c); Eq = A @ c
        cx = np.where(s.self >= 0, c[s.self], 0.0); L = 2*s.xl*cx
        W = s.w[:, None]*L[:, None]*s.P
        Q, R = np.linalg.qr(W)
        r0 = s.w*Eq
        mu = -np.linalg.lstsq(W, r0, rcond=None)[0]
        mm = s.P @ mu
        r = r0+W @ mu
        J = 2*A
        rows = np.nonzero(s.self >= 0)[0]
        J[rows, s.self[rows]] += 2*s.xl[rows]*mm[rows]
        WJ = s.w[:, None]*J
        WJ = WJ-Q @ (Q.T @ WJ)
        en = 2*np.sum(s.hl**2*c**2)
        rn = r/en; Jn = WJ/en-np.outer(r, 4*s.hl**2*c)/en**2
        s.mu = mu
        return rn, Jn, mm, Eq+mm*L, en
from flat_cell import LM
if __name__ == "__main__":
    N = int(sys.argv[1]); lat = sys.argv[2]; sigma = float(sys.argv[3]); seeds = int(sys.argv[4]); J = int(sys.argv[5])
    k2 = (0, 1) if lat == 'sq' else (-0.5, np.sqrt(3)/2)
    F = FlatM(N, (1, 0), k2, sigma, J)
    print("N", N, lat, "unknowns", F.n, "equations", F.M, "m-params", 2*J+2, flush=True)
    for sd in range(seeds):
        rng = np.random.default_rng(sd)
        c = rng.normal(size=F.n)*np.exp(-F.hl/(1+2*rng.random()))/F.hl
        c /= np.sqrt(2*np.sum(F.hl**2*c**2))
        c, f, m, E = LM(F, c, it=400)
        F.resid(c)
        spec = [np.sqrt(2*np.sum((F.hl**2*c**2)[(F.hl > a) & (F.hl <= a+1)])) for a in range(0, N)]
        print(sd, "f=%.3e" % f, "spec", " ".join("%.0e" % x for x in spec), "mu", np.round(F.mu, 2), flush=True)
