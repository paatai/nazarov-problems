# Curated by Paata Ivanisvili
# Test of the combinatorial part (Lemma 5 and the induction H_b <= y_b/4 of Prop. 6) on random and structured sequences, index by index as in the text.
# Input: 0 = lam_J <= ... <= lam_0, z_j, M_j >= max(z_j, lam_j - lam_{j+1}) for z_j >= 1, jumps only where z_j >= 1.
# For arbitrary parameters s0, C4, N0, D the proof of Lemma 5 gives
#  |bad (i)| <= 2 s0 sum M,  |bad (ii)| <= C4 sum M / N0,  |bad (iii)| <= (1+C4)[(2/D)(2.5027 lam_0 + 1.582 C0 sum z) + 1.582 n/D].
import numpy as np
rng = np.random.default_rng(77)
C0 = 1.5
def seq(kind, J):
    if kind == 0: z = rng.integers(0, 6, J)
    elif kind == 1: z = (rng.random(J) < .2) * rng.integers(1, 200, J)
    elif kind == 2: z = np.ones(J, int)
    elif kind == 3: z = np.maximum(1, (300 * 2. ** (-(np.arange(J) % 12))).astype(int))
    else: z = rng.geometric(.05, J)
    jump = np.where(z > 0, {0: rng.random(J) * 5, 1: rng.pareto(.8, J), 2: (rng.random(J) < .1) * rng.pareto(.6, J) * 3,
                            3: rng.random(J) * z, 4: np.zeros(J) + .5}[kind], 0.)
    jump = np.minimum(jump, 2000)
    if rng.random() < .3: jump *= (np.arange(J) > rng.integers(0, J))   # flat pieces at the coarse end
    lam = np.concatenate([np.cumsum(jump[::-1])[::-1], [0.]])
    M = np.where(z > 0, np.maximum(z * (1 + rng.random(J)), jump), 0.)
    return z, lam, M
worst = np.zeros(3); badpath = 0; paths = 0; empt = 0
for trial in range(500):
    J = int(rng.integers(3, 80)); z, lam, M = seq(trial % 5, J)
    if lam[0] <= 0: continue
    n = max(2., z.sum() / 2, M.sum() / 8)
    s0, C4, N0, D = 10 ** rng.uniform(-2.5, 0), 10 ** rng.uniform(.6, 1.5), 10 ** rng.uniform(0, 2), 10 ** rng.uniform(1, 3.5)
    mus = np.sort(rng.uniform(0, lam[0], 150)); bad = np.zeros((3, len(mus)), bool)
    for a, mu in enumerate(mus):
        js = np.flatnonzero(lam > mu).max(); assert js < J and z[js] >= 1 and lam[js + 1] <= mu
        S = np.concatenate([[0.], np.cumsum(M[js:])])            # S[b-js] = S_b
        y = mu - lam
        bs = np.arange(js + 1, J + 1)
        if (y[bs] < s0 * S[bs - js]).any(): bad[0, a] = True
        B = [js] + [b for b in range(js + 1, J) if z[b] >= 1 and y[b] <= C4 * M[b]]
        if len(B) > 1 + N0: bad[1, a] = True
        for b in B:
            i = np.arange(0, b + 1); zz = z[b - i]
            if ((lam[b - i] + C0 * zz > mu + D / 2 * M[b] * np.exp(i)) & (zz >= 1)).any() or n > D * M[b] * np.exp(b): bad[2, a] = True
        if not bad[0, a]:                                        # the path with maximal losses, kappa = s0/8
            c4 = max(C4, 4 * C0, 8 * np.log(8 / s0)); H = 0.; ok = True
            for b in range(js, J):
                if z[b] >= 1:
                    H += s0 / 8 * M[b] if (b == js or y[b] <= c4 * M[b]) else 2 * np.exp(-y[b] / 2)
                if H > y[b + 1] / 4 + 1e-9: ok = False
            paths += 1; badpath += not ok
    mes = bad.mean(1) * lam[0]
    bound = np.array([2 * s0 * M.sum(), C4 * M.sum() / N0, (1 + C4) * ((2 / D) * (2.5027 * lam[0] + 1.582 * C0 * z.sum()) + 1.582 * n / D)])
    worst = np.maximum(worst, (mes - 3 * lam[0] / np.sqrt(150) * .5 * (mes > 0)) / bound)
print("Curated by Paata Ivanisvili")
print("max of (measured size of the bad set of levels, minus 1.5 sampling errors) / (bound of the proof), for (i), (ii), (iii):", np.round(worst, 3), "(must be <= 1)")
print("paths followed:", paths, " violations of H_b <= y_b/4:", badpath)
