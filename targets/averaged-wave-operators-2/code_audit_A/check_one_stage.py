"""Curated by Paata Ivanisvili.  Hostile audit A of averaged-wave-operators-2 (N013): one stage of the construction in Section 6 (Theorem A).

Measure: arcs J (length s) with two separated parts A_J, B_J; in every part arcs K (length tau << s) with two separated parts; the masses are products of
independent weights exp(sigma * normal), so neighbouring masses differ by many orders of magnitude.  The operators of the paper are built with
random signs: field functions alpha, beta on the parts A_J, jumps a0, b0 inside the good set G, corrections b1 = -h/A, a2 = -h'/B.
Checked: norms of T, S, S', Y = T+S+S' for growing spread sigma (must stay bounded), ||Y f|| << ||T f|| for smooth f when the mass density mu(J)/s
grows, and the lower bound for the quadratic form of D_N(T) at N ~ pi/tau.   Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_one_stage.py
"""
import numpy as np

rng = np.random.default_rng(5)


def experiment(MJ, MK, s, tau, sigma):
    x, m, J, part, K, half = [], [], [], [], [], []
    for j in range(MJ):
        wj = np.exp(sigma * rng.normal()); base = -2.5 + 5.0 * j / MJ
        for p in (0, 1):
            wp = np.exp(0.4 * rng.normal())
            for k in range(MK):
                wk = np.exp(sigma * rng.normal())
                pos = base + s * (0.02 + 0.25 * (k + 0.5 * rng.random()) / MK + 0.7 * p)
                for q in (0, 1):
                    x.append(pos + tau * (0.8 * q + 0.1 * rng.random())); m.append(wj * wp * wk * np.exp(0.3 * rng.normal()))
                    J.append(j); part.append(p); K.append((j, p, k)); half.append(q)
    x, m, J, part, half = map(np.array, (x, m, J, part, half)); m = m / m.sum(); z = np.exp(1j * x)
    Kid = np.unique(np.array([a * 10 ** 6 + b * 10 ** 4 + c for a, b, c in K]), return_inverse=True)[1]
    D = z[None, :] - z[:, None]; np.fill_diagonal(D, 1.0); C = 1 / D; np.fill_diagonal(C, 0.0)          # C[x,y] = 1/(z_y - z_x)
    muJ = np.bincount(J, m); muK = np.bincount(Kid, m)
    rJ, rK = (s / muJ[J]) ** 0.5, (tau / muK[Kid]) ** 0.5
    best = None
    for _ in range(30):
        al = rng.choice([-1, 1], MJ)[J] * rJ * (part == 0); be = rng.choice([-1, 1], MJ)[J] * rJ * (part == 0)
        A, B = C @ (al * m), (be * m) @ C
        G = (part == 1) & (np.abs(A) > 0.05 / rJ) & (np.abs(B) > 0.05 / rJ)
        if best is None or m[G].sum() > best[0]: best = (m[G].sum(), al, be, A, B, G)
    mG, al, be, A, B, G = best
    full = np.bincount(Kid, ~G) == 0; G = G & full[Kid]
    om, o = rng.choice([-1, 1], Kid.max() + 1)[Kid], rng.choice([0, 1], Kid.max() + 1)[Kid]
    b0, a0 = om * rK * (half == o) * G, om * rK * (half != o) * G
    r = np.sqrt(m); op = lambda u, v: (u * r)[:, None] * C * (v * r)[None, :]
    h, h1 = b0 * (C @ (a0 * m)), a0 * ((b0 * m) @ C)
    b1, a2 = np.where(G, -h / np.where(G, A, 1), 0), np.where(G, -h1 / np.where(G, B, 1), 0)
    T, S, S1 = op(b0, a0), op(b1, al), op(be, a2); Y = T + S + S1
    nrm = lambda M: np.linalg.norm(M, 2)
    f = np.cos(x) * r; N = int(np.pi / tau) - 1; t = x[:, None] - x[None, :]; np.fill_diagonal(t, 1.0)
    GN = np.sin((N + 1) * t / 2) * np.sin(N * t / 2) / (N * np.sin(t / 2) ** 2); np.fill_diagonal(GN, 0)
    q = (b0 * m) @ GN @ (a0 * m)
    return dict(massG=m[G].sum(), T=nrm(T), S=nrm(S), S1=nrm(S1), Y=nrm(Y), Tf=np.linalg.norm(T @ f), Yf=np.linalg.norm(Y @ f), Ttf=np.linalg.norm(f @ T), Ytf=np.linalg.norm(f @ Y),
                DN=q, small=(np.abs(b1) ** 2 * m).sum() ** .5 + (np.abs(a2) ** 2 * m).sum() ** .5, maxK=muK.max(), spread=muJ.max() / muJ.min() * (muK.max() / muK.min()))


print("Y f must be small compared with T f only if mu(J)/s is large AND max mu(K) is small (first j, then i to infinity).")
print("  s      tau   arcs K  sigma | mass(G)  |T|    |S|    |S'|   |Y|   | |Tf|  |Yf|  |T'f| |Y'f| | |b1|+|a2|  form of D_N  max mu(K) | mass spread")
for s, tau, MK in ((1e-2, 1e-6, 14), (1e-3, 1e-7, 14), (1e-5, 1e-9, 7), (1e-5, 1e-9, 14), (1e-5, 1e-9, 45)):
    for sigma in (0.0, 1.5, 3.0):
        R = [experiment(10, MK, s, tau, sigma) for _ in range(1 if MK > 20 else 3)]; g = lambda k: np.mean([r[k] for r in R])
        print(f"{s:.0e} {tau:.0e} {MK:4d} {sigma:7.1f} | {g('massG'):.3f} {g('T'):6.2f} {g('S'):6.2f} {g('S1'):6.2f} {g('Y'):6.2f} | {g('Tf'):.3f} {g('Yf'):.3f} {g('Ttf'):.3f} {g('Ytf'):.3f} | {g('small'):.3f}  {g('DN'):.3f}  {g('maxK'):.3f} | {max(r['spread'] for r in R):.1e}")
