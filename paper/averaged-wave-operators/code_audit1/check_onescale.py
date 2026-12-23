# Curated by Paata Ivanisvili
# Test of Sections 5-7 (rank three) on concrete measures, own code, evidence only.
# mu: atomic measures with n = 512 atoms that imitate singular measures without atoms on the scales that are used
#     (Cantor measures, biased Bernoulli measures, random cascades with very unequal masses and gaps).
# nu: from G_mu G_nu = 1: atoms at the zeros of c(w) = sum m_i cot((x_i-w)/2), masses 1/sum_i m_i/sin^2((x_i-w)/2).
# For every scale s, N=[1/s], and every arc J of length s of the grid of Lemma 4.1 that is split (part A_J, distant part B_J), with (6.1) for
# K=12, the program computes
#   rho_J, m_J;  products P_mu P_nu <= 1;  Lambda_J/(rho_J/m_J)^2 with the functions phi_J of the three cases of Lemma 6.1;
#   the quality of the operators of Lemma 7.1:  q_J = (2/N) Pi_N(alpha_J,beta_J) / (mu(J) ||T_{alpha_J,beta_J}||_HS) in the better one of the two cases;
#   the case as in the proof (I if at least half of (7.2) comes from |z-x_J| <= 2 L_1 s, with L_1=6, eps_2=1/8, else II), and the constants in (iv), (v)
#   for the arcs that satisfy also (6.2) with eps_1=1/20 (this condition is needed: without it (iv) and (v) are not bounded);
# then the family of Lemma 7.2 (disjoint arcs B(x_J,10 r_J)), the norm of T_{alpha,beta}, and  -Im(D_N(X)1,1)/||T||  for this family, directly from
# the matrices of U^n (not from the formula of Lemma 5.3).
import numpy as np, sys
np.seterr(all='ignore')
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
circ = lambda u: np.abs((u + np.pi) % (2 * np.pi) - np.pi)

def bernoulli(L, lam, p):
    x = np.zeros(1); m = np.ones(1)
    for i in range(1, L + 1): x = np.concatenate([x, x + lam ** i]); m = np.concatenate([m * (1 - p), m * p])
    o = np.argsort(x); return x[o] * (.5 / x.max()), m[o]
def cascade(L, lo):
    seg = [(0., .5, 1.)]
    for _ in range(L):
        new = []
        for a, b, w in seg:
            l = b - a; r1, r2 = rng.uniform(.15, .45, 2); p = np.exp(rng.uniform(np.log(lo), 0)) if rng.random() < .5 else 1 - np.exp(rng.uniform(np.log(lo), 0)) * .999
            p = min(max(p, lo), 1 - lo); new += [(a, a + r1 * l, w * p), (b - r2 * l, b, w * (1 - p))]
        seg = new
    x = np.array([(a + b) / 2 for a, b, _ in seg]); m = np.array([w for *_, w in seg]); return x, m / m.sum()

def dual(x, m):
    n = len(x); lo = x.copy(); hi = np.append(x[1:], x[0] + 2 * np.pi)
    a, b = lo.copy(), hi.copy()
    for _ in range(70):
        c = (a + b) / 2; v = np.zeros(n)
        for k in range(0, n, 256): v[k:k + 256] = (m[None, :] / np.tan((x[None, :] - c[k:k + 256, None]) / 2)).sum(1)
        a, b = np.where(v < 0, c, a), np.where(v < 0, b, c)
    w = (a + b) / 2; nu = np.array([1 / (m / np.sin((x - ww) / 2) ** 2).sum() for ww in w]); return w, nu

def Cn(k, x, m, w):
    E = np.exp(1j * k * x); return (m[None, :] * (E[None, :] - np.exp(1j * k * w)[:, None]) / np.tan((x[None, :] - w[:, None]) / 2)).sum(1)

def run(name, x, m, scales):
    w, nu = dual(x, m); n = len(x); res = []; print(f"{name}: |nu(T)-1| = {abs(nu.sum() - 1):.0e}", flush=True)
    Pm = lambda p, r: (m * r / (r * r + circ(x - p) ** 2)).sum(); Pn = lambda p, r: (nu * r / (r * r + circ(w - p) ** 2)).sum()
    G = lambda z: (m * (np.exp(1j * x) + z) / (np.exp(1j * x) - z)).sum()
    dz = w[:, None] - w[None, :]; H = nu[:, None] * nu[None, :] / np.maximum(4 * np.sin(dz / 2) ** 2, 1e-300); np.fill_diagonal(H, 0)
    for s in scales:
        M = 2 * int(np.ceil(np.pi / s)); s = 2 * np.pi / M; N = int(1 / s); C = Cn(N, x, m, w)
        with np.errstate(all='ignore'): P2 = np.abs((C[:, None] - C[None, :]) / (4 * np.sin(dz / 2))) ** 2
        np.fill_diagonal(P2, 0); W = P2 * nu[:, None] * nu[None, :]
        fam = []
        for l in range(2 * M):
            a = l * s / 2; J = (x >= a) & (x <= a + s); mj = m[J].sum()
            if mj < 1e-7: continue
            q = 32; bins = np.minimum(((x[J] - a) / (s / q)).astype(int), q - 1); mass = np.bincount(bins, m[J], q); ia = mass.argmax()
            far = np.ones(q, bool); far[max(0, ia - 1): ia + 2] = False; eta = min(mass[ia], mass[far].sum()) / mj
            if eta < 1 / q: continue
            xJ = a + s / 2; K = (m * s * s / (s * s + circ(x - xJ) ** 2)).sum() / mj
            if K > 12: continue
            e2 = (np.where(circ(x - xJ) >= 6 * s, m * s * s / np.maximum(circ(x - xJ), s) ** 2, 0)).sum() / mj
            rho = mj / s; mJ = abs(G((1 - s) * np.exp(1j * xJ))); d = circ(w - xJ)
            prod = max(Pm(xJ, r) * Pn(xJ, r) for r in s * 2. ** np.arange(0, 6))
            # Lemma 6.1: phi_J
            lip = lambda u, r0, r1: np.clip((r1 - u) / (r1 - r0), 0, 1)
            aA0, aA1 = a + ia * s / q, a + (ia + 1) * s / q; dA = np.maximum(np.maximum(aA0 - w, w - aA1), 0)
            phis = [lip(dA, s / q / 4, s / q / 2), lip(d, s, 2 * s)] + [lip(circ(w - (xJ + t * s)), .02 * s, .04 * s) for t in np.arange(-2, 2.01, .04)]
            lamb = max((W * (ph[:, None] - ph[None, :]) ** 2).sum() for ph in phis[:2] + [max(phis[2:], key=lambda p: (nu * p).sum())])
            r61 = lamb / (rho / mJ) ** 2
            # Lemma 7.1
            L1 = 6.; best = (0, None)
            SJ = d <= 3 * s; near = d <= 2 * L1 * s; big = circ(dz) >= s / 8; tot = (W * big)[SJ].sum(); inner = (W * big)[np.ix_(SJ, near)].sum(); case1 = inner >= tot / 2
            idx = np.flatnonzero(near); cells = np.floor((w[idx] - xJ) / (s / 4)).astype(int); cc, inv = np.unique(cells, return_inverse=True)
            B1 = np.zeros((len(cc), len(idx))); B1[inv, np.arange(len(idx))] = 1
            Hc = B1 @ H[np.ix_(idx, idx)] @ B1.T; Wc = B1 @ W[np.ix_(idx, idx)] @ B1.T; okp = np.abs(cc[:, None] - cc[None, :]) >= 2
            if okp.any() and case1:
                Q = np.where(okp, 2 / N * Wc / np.sqrt(np.maximum(Hc, 1e-300)) / mj, 0); u, v = np.unravel_index(Q.argmax(), Q.shape)
                A = np.zeros(n, bool); A[idx[inv == u]] = True; B = np.zeros(n, bool); B[idx[inv == v]] = True; best = (Q[u, v], ('I', A, B, 2 * L1 * s))
            order = np.argsort(-d); col = W[SJ].sum(0); F = np.cumsum(col[order]); out = d[order] > 2 * L1 * s
            if not case1 and out.any() and F[out][-1] > 0:
                F0 = F[out][-1]; rJ = d[order][np.searchsorted(F, .5 * F0)]; B = (d > 2 * L1 * s) & (d <= rJ)
                if B.any() and rJ < .5:
                    val = 2 / N * W[np.ix_(SJ, B)].sum() / np.sqrt(H[np.ix_(SJ, B)].sum()) / mj
                    if val > best[0]: best = (val, ('II', SJ, B, rJ))
            if best[1] is None: continue
            kind, A, B, rJ = best[1]; c4 = m[circ(x - xJ) < 50 * rJ].sum() / mj; c5 = rJ * abs(G((1 - min(rJ, .5)) * np.exp(1j * xJ))) / mj
            fam.append((mj, xJ, rJ, A, B, best[0], r61, prod, eta, kind, c4, c5, e2 <= .05))
        if not fam: continue
        # one residue class modulo 4 is not needed: take a greedy disjoint family of arcs B(x_J,10 r_J)
        fam.sort(key=lambda f: (-f[2], -f[0])); sel = []
        for f in fam:
            if all(circ(f[1] - g[1]) > 10 * (f[2] + g[2]) for g in sel): sel.append(f)
        al = np.zeros(n); be = np.zeros(n)
        for f in sel:
            A, B, rJ = f[3], f[4], f[2]; h = np.sqrt(H[np.ix_(A, B)].sum()); ra = np.sqrt(nu[B].sum() / nu[A].sum())
            al[A] = np.sqrt(1 / h) * np.sqrt(ra); be[B] = np.sqrt(1 / h) / np.sqrt(ra)
        ia, ib = np.flatnonzero(al), np.flatnonzero(be); sn = np.sqrt(nu)
        T = 1j * (be[ib] * sn[ib])[:, None] * (al[ia] * sn[ia])[None, :] / (1 - np.exp(1j * (w[ib][:, None] - w[ia][None, :]))); nT = np.linalg.norm(T, 2)
        # direct computation of (D_N(X)1,1): Phi^* e_k by the resolvent formula of Lemma 5.1(a)
        tot = 0
        ns = np.arange(1, N + 1) if N <= 60 else None
        if ns is not None:
            for k in ns:
                ck = (m * np.exp(1j * k * x)).sum(); ap = (ck - 1j * Cn(k, x, m, w)) * sn; am = (np.conj(ck) - 1j * np.conj(Cn(k, x, m, w))) * sn
                tot += np.vdot(am[ib], T @ am[ia]) - np.vdot(ap[ib], T @ ap[ia])
            direct = -(tot / N).imag
        else: direct = np.nan
        C1 = Cn(N + 1, x, m, w)
        with np.errstate(all='ignore'): P3 = np.abs((C1[:, None] - C1[None, :]) / (4 * np.sin(dz / 2))) ** 2
        np.fill_diagonal(P3, 0)
        form = 2 / N * ((be[:, None] * al[None, :] * (P2 + P3).T * nu[:, None] * nu[None, :]).sum() - .25 * (al * nu).sum() * (be * nu).sum())
        res.append((s, N, len(fam), min(f[5] for f in fam), min(f[6] for f in fam), max(f[7] for f in fam), sum(f[12] for f in fam), max([f[10] for f in fam if f[12]] + [0]), max([f[11] for f in fam if f[9] == 'II' and f[12]] + [0]),
                    sum(f[9] == 'II' for f in fam), sum(f[9] == 'II' and f[12] for f in fam), len(sel), sum(f[0] for f in sel), nT, form / nT, direct / nT)); r = res[-1]; allv[0] = max(allv[0], max(f[10] for f in fam)); allv[1] = max([allv[1]] + [f[11] for f in fam if f[9] == 'II'])
        print("   s=%.1e N=%6d split arcs %4d: min q_J %.4f, min Lambda-ratio %.4f, max P_mu P_nu %.3f; %d of them with (6.2): (iv) %.0f, (v) %.1f; case II %d, with (6.2) %d | family of %d arcs, mass %.2f, ||T|| %.2f, -Im(D_N 1,1)/||T||: formula %.4f, direct %.4f" % r, flush=True)
    return min(r[3] for r in res), min(r[4] for r in res), max(r[5] for r in res), max(r[7] for r in res), max(r[8] for r in res)

L = 9; out = []; allv = [0, 0]
out.append(run("Cantor, ratio 1/3", *bernoulli(L, 1 / 3, .5), [.1, .03, .01, 3e-3, 1e-3]))
out.append(run("Cantor, ratio 0.45", *bernoulli(L, .45, .5), [.1, .03, .01, 5e-3]))
out.append(run("Bernoulli, ratio 1/3, p=0.05", *bernoulli(L, 1 / 3, .05), [.1, .03, .01, 3e-3, 1e-3]))
for lo in (.2, .1, .05, .02): out.append(run(f"random cascade, smallest relative mass {lo}", *cascade(L, lo), [.1, .03, .01, 3e-3]))
print("over all: min q_J = %.4f, min Lambda-ratio = %.4f, max P_mu P_nu = %.4f; with (6.2): max of (iv) %.0f, max of (v) %.1f" % (min(o[0] for o in out), min(o[1] for o in out), max(o[2] for o in out), max(o[3] for o in out), max(o[4] for o in out)) + "; without (6.2): %.0f and %.1f" % tuple(allv))

# Lemma 7.2: the part Sigma for K disjoint arcs B(x_J,10 r_J), with alpha_J, beta_J replaced by point masses of size r_J^(1/2) at random points
# of the arcs (the extreme case of Lemma 7.1(i)): norm of the matrix (r_J r_J')^(1/2) cot((w_J'-z_J)/2)/2, J != J'. It must stay bounded in K.
# (This is also the weighted Hilbert inequality of Montgomery and Vaughan.)
line = []
for K in (4, 16, 64, 256, 1024):
    top = 0
    for _ in range(6):
        g = np.exp(rng.normal(0, 3, K)); r = g / g.sum() * 2 * np.pi / 20 * .999; c = np.cumsum(20 * r) - 10 * r
        a, b = c + r * rng.uniform(-1, 1, K), c + r * rng.uniform(-1, 1, K); M = np.sqrt(np.outer(r, r)) / np.tan((a[None, :] - b[:, None]) / 2) / 2; np.fill_diagonal(M, 0)
        top = max(top, np.linalg.norm(M, 2))
    line.append(f"K={K}: {top:.3f}")
print("Lemma 7.2, norm of the interaction of K arcs with very different radii: " + ", ".join(line))
