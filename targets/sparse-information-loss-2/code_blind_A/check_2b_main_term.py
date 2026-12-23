# Curated by Paata Ivanisvili
# Section 8.5, n = 1, q = 2: norm of the main term f -> ( u(G_I)^(1/2) int_{E_{k+1}} v f dy/(z_I - y) )_I from L^2(v) to l^2.
# The proof gives <= C nu. With a displaced point z_I the cancellation (8.4) fails and the norm has to grow like nu^(3/2).
import numpy as np, sys

def main_term(nu, mode):
    X = float(nu); delta = 2.0 ** (-6 - X); ae = 1 - 1 / X
    gens = [np.array([[0.0, 1.0]])]
    for k in range(nu):
        g = gens[-1]
        gens.append(np.concatenate([np.stack([g[:, 0] + g[:, 1] / 4, g[:, 1] / 16], 1), np.stack([g[:, 0] + 11 * g[:, 1] / 16, g[:, 1] / 16], 1)]))
    g = gens[nu]
    left, length, mass = g[:, 0], g[:, 1], 8.0 ** nu * g[:, 1]        # cells: Gen_nu first
    gl, gn, gm = left, length, mass
    def fld(t, L, N, M):
        c = L + N / 2; d = t[:, None] - c[None, :]
        near = N[None, :] > 0.02 * np.abs(d)
        with np.errstate(divide="ignore", invalid="ignore"):
            lg = np.log(np.abs((t[:, None] - L[None, :]) / (t[:, None] - (L + N)[None, :]))) / N[None, :]
        return np.where(near, lg, (1 + (N[None, :] / d) ** 2 / 12) / d) * M[None, :]
    int_rho = 2 * ((0.5 - 0.0) ** (1 / X) * X - delta ** (1 / X) * X) + 2 * delta ** (1 / X)   # up to a factor <= 2
    rows = []
    for k in range(nu - 1, -1, -1):
        a, l = gens[k][:, 0], gens[k][:, 1]
        if mode in ("good", "gamma", "shift"):
            src = (left, length, mass) if mode != "gamma" else (gl, gn, gm)
            lo, hi = a + 5.05 * l / 16, a + 10.95 * l / 16
            for _ in range(48):
                mid = (lo + hi) / 2; f = fld(mid, *src).sum(1)
                lo = np.where(f > 0, mid, lo); hi = np.where(f > 0, hi, mid)
            z = (lo + hi) / 2
            if mode == "shift": z = z + 0.1 * l
        else:
            z = a + l / 2
        R = fld(z, left, length, mass) / np.sqrt(mass)[None, :]
        ug = nu * 8.0 ** (-k) * l * int_rho
        rows.append((R * np.sqrt(ug)[:, None], len(left)))
        # add the gaps G_I as cells
        for (p, s) in ((0, .25), (.3125, .375 / 3), (.4375, .125), (.5625, .125), (.75, .25)):
            cL = a + p * l; cN = np.full_like(l, s) * l
            t = (np.arange(200) + .5) / 200
            rho = np.maximum(delta, np.abs(cL[:, None] + cN[:, None] * t[None, :] - z[:, None]) / l[:, None])
            cM = 8.0 ** k / nu * (rho ** ae).mean(1) * cN
            left = np.concatenate([left, cL]); length = np.concatenate([length, cN]); mass = np.concatenate([mass, cM])
    M = np.zeros((sum(r[0].shape[0] for r in rows), len(left))); i = 0
    for r, m in rows:
        M[i:i + r.shape[0], :m] = r; i += r.shape[0]
    return np.sqrt(np.linalg.eigvalsh(M @ M.T)[-1])

numax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
print("nu    " + "".join("%-26s" % m for m in ("good", "gamma", "mid", "shift")) + " (norm/nu, norm/nu^1.5)")
for nu in range(2, numax + 1):
    s = "%-4d" % nu
    for mode in ("good", "gamma", "mid", "shift"):
        x = main_term(nu, mode); s += "  %8.3f %8.3f       " % (x / nu, x / nu ** 1.5)
    print(s, flush=True)
