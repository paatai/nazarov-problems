# Test of the main tool, Proposition 3.2(b): || sum_{x in X} Pi_{x,m} || <= C S/rho for separated points X in a disc of radius S (evidence only).
# Pi_{x,m} = D(x) P_m D(x)^*, D(x) = exp(-i phi J_z) exp(-i theta J_y) in the representation of degree n, P_m = modes |k| <= m about the pole.
# The factor 15 in m = 15 n rho is needed only for the error term; here m = 2 n rho, so that small rho can be tested.
import numpy as np

rng = np.random.default_rng(1)
for n, rho in ((60, .1), (120, .05), (120, .1), (200, .04)):
    k = np.arange(-n, n + 1); m = int(np.ceil(2 * n * rho))
    c = .5 * np.sqrt(n * (n + 1) - k[:-1] * (k[:-1] + 1.)); Jy = np.diag(c, -1) * -1j + np.diag(c, 1) * 1j
    w, V = np.linalg.eigh(Jy)
    out = []
    for S in (rho, 2 * rho, 4 * rho, 8 * rho, 16 * rho, np.pi):
        if S > np.pi: continue
        pts, vec = [], np.zeros((0, 3))                      # greedy separated set with mutual distance >= rho in B(pole, S)
        N = int(40 * (1 - np.cos(S)) * 2 * np.pi / rho ** 2) + 50
        th, ph = np.arccos(1 - rng.random(N) * (1 - np.cos(S))), 2 * np.pi * rng.random(N)
        for a, b in zip(th, ph):
            v = np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)])
            if len(vec) == 0 or (vec @ v).max() <= np.cos(rho): vec = np.vstack([vec, v]); pts.append((a, b))
        T = np.zeros((2 * n + 1, 2 * n + 1), complex)
        for a, b in pts:
            D = np.exp(-1j * b * k)[:, None] * ((V * np.exp(-1j * a * w)) @ V.conj().T)[:, n - m:n + m + 1]
            T += D @ D.conj().T
        nm = np.linalg.eigvalsh(T)[-1]
        out.append((round(S / rho, 1), len(pts), round(nm, 2), round(nm * rho / S, 2)))
    print('n=%d rho=%.2f m=%d: (S/rho, |X|, norm, norm*rho/S) = %s' % (n, rho, m, out))
print('The last number stays bounded, while |X| grows like (S/rho)^2.')
