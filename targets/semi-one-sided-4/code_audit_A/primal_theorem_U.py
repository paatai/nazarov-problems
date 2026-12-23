# Curated by Paata Ivanisvili
# Second test of Theorem U (addition of the auditor), independent of the construction of v: the PRIMAL problem
#   K_l = max { |B(z_0)| : ||h|| <= 1, int_F |h|^2 <= rho^2, spectrum of h in {-k_1,...,-k_J} u {0,...,M} },  B = part with frequencies >= 0,
# with k_i = q_{l+i}-q_l and rho = rho_l as in the proof, from the Gram matrix of the exponentials on F (double precision, Lagrange duality).
# The proof claims K_l <= sqrt2 ||v|| <= sqrt2 * (product bound) <= C s^{q_l}.  Values of sqrt2||v|| are copied from uniqueness_any_measure.txt.
import re, math, numpy as np
from primal_extremal import chi_hat
from uniqueness_any_measure import make_F
rows = open('uniqueness_any_measure.txt').read().split('\ntheta=')
G = 240
par = [(3.0, [3 ** j for j in range(1, 8)], 'arc', 0.93, 1), (3.0, [3 ** j for j in range(1, 8)], 'holes', 0.95, 2), (2.4, [5, 13, 32, 77, 186, 447, 1074], 'holes', 0.95, 3),
       (2.4, [5, 13, 32, 77, 186, 447, 1074], 'dust', 0.95, 4), (2.0, [2 ** j for j in range(2, 11)], 'arc', 0.96, 5), (2.0, [3, 7, 15, 31, 64, 129, 260, 521, 1044], 'dust', 0.96, 6)]
for (theta, Q, kind, s, seed), block in zip(par, rows):
    mask = make_F(G, kind, np.random.default_rng(seed))
    for m in re.finditer(r'l=(\d+) q_l=(\d+) heads=(\d+) log\(1/rho\)=([\d.]+): \|\|v\|\|=([\d.e+-]+) <= product bound ([\d.e+-]+)', block):
        l, ql, nh, lam, nv = int(m[1]), int(m[2]), int(m[3]), float(m[4]), float(m[5])
        if lam > 16: continue                                    # double precision
        ks = [q - ql for q in Q[l:]][:nh]; out = []
        for M in (200, 400, 800):
            fr = np.array([-k for k in ks[::-1]] + list(range(M + 1))); dif = fr[:, None] - fr[None, :]
            u, inv = np.unique(dif, return_inverse=True); A = chi_hat(mask, u)[inv].reshape(dif.shape); A = (A + A.conj().T) / 2
            w, V = np.linalg.eigh(A); w = np.clip(w, 0, 1); c = np.where(fr >= 0, s ** np.maximum(fr, 0).astype(float), 0.0); b = np.abs(V.conj().T @ c) ** 2
            out.append(math.sqrt(min(float((b / (t + (1 - t) * math.exp(2 * lam) * w)).sum()) for t in np.r_[np.logspace(-6, -0.001, 400), 1 - np.logspace(-6, -1, 200)])))
        print(f'theta={theta} {kind} l={l} q_l={ql} heads={ks} log(1/rho)={lam}: primal maximum for M=200,400,800: ' + ', '.join('%.4e' % x for x in out) + f'; sqrt2||v|| = {math.sqrt(2)*nv:.4e}; ratio {out[-1]/(math.sqrt(2)*nv):.3f}; s^q_l = {s**ql:.3e}')
        assert max(out) <= math.sqrt(2) * nv * 1.001
print('no violation')
