"""Curated by Paata Ivanisvili.  Hostile audit of supplement_A3.md (N013): Theorem A with rank three, tested on explicit finite models.

mu = finitely many atoms x_k (masses m_k).  The dual measure nu (spectral measure of V = (I-2(.,1)1)U) has exactly one atom in every gap; it is
found from F(w) = sum m_k cot((x_k-w)/2) = 0.  All differences of points are computed relative to the nearest atom, so scales down to 1e-10 are exact
to double precision.  Written independently of code_A/check_dual.py.
Part 1  identities: Phi unitary, (R1.1), G_mu G_nu = 1, (R1.3), Lemma 3 (c), rank(XU-UX) = 3 (also with 50 digits).
Part 2  Lemma 5 with its own definitions (cases I and II, r_J by the median) and Lemma 6, for one scale and very unequal masses.
Part 3  a tree with several scales: the operator T = sum T_m + cross terms of R5; norm, rank and -Im (D_N(X)1,1) at every N = N_m.
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_A3.py
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 50


class Dual:
    def __init__(s, x, m):
        o = sorted(range(len(x)), key=lambda k: x[k]); s.x = [mp.mpf(x[k]) for k in o]; s.m = np.array([float(m[k]) for k in o]); s.m /= s.m.sum()
        n = s.n = len(x); s.DX = np.array([[float(a - b) for b in s.x] for a in s.x])                       # x_i - x_k
        gap = np.array([float(s.x[i + 1] - s.x[i]) for i in range(n - 1)] + [float(s.x[0] + 2 * mp.pi - s.x[-1])]); R = np.roll(np.arange(n), -1)
        F = lambda D: (s.m[None, :] / np.tan(D / 2)).sum(1)
        left = F(-s.DX - gap[:, None] / 2) > 0                                                             # root in the left half of the gap
        lo, hi = np.full(n, np.log(1e-280)), np.log(gap / 2)
        for _ in range(75):
            th = np.exp((lo + hi) / 2)[:, None]; D = np.where(left[:, None], -s.DX - th, -s.DX[R] + th); f = F(D)
            up = np.where(left, f < 0, f > 0); mid = np.log(th[:, 0]); lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
        th = np.exp((lo + hi) / 2)[:, None]; s.D = np.where(left[:, None], -s.DX - th, -s.DX[R] + th)       # D[w,k] = x_k - w
        s.nu = 1 / (s.m[None, :] / np.sin(s.D / 2) ** 2).sum(1)
        i, j = np.meshgrid(np.arange(n), np.arange(n), indexing="ij"); a = np.minimum(i, j); l = np.minimum(a + 1, n - 1)
        W = s.D[np.maximum(i, j), l] - s.D[a, l]; s.W = np.where(i < j, W, np.where(i > j, -W, 0.0))        # w_i - w_j
        s.Phs = 2 * np.sqrt(np.outer(s.nu, s.m)) * s.inv(-s.D)                                             # Phi^* in orthonormal coordinates
        s.w = np.array([float(s.x[k]) for k in range(n)]) - np.diag(s.D)

    @staticmethod
    def inv(t):                                                                                            # 1/(1-exp(i t)), relative precision
        with np.errstate(divide="ignore", invalid="ignore"): r = 1j * np.exp(-1j * t / 2) / (2 * np.sin(t / 2))
        return np.where(t == 0, 0, r)

    def T(s, al, be): return 1j * np.sqrt(np.outer(s.nu, s.nu)) * np.outer(be, al) * s.inv(s.W)          # rows z, columns w; z - w = W[z,w]
    def X(s, T): return s.Phs.conj().T @ T @ s.Phs

    def comm(s, X): t = s.DX; x = np.array([float(a) for a in s.x]); return X * (-2j * np.sin(t / 2) * np.exp(1j * (x[:, None] + x[None, :]) / 2))

    def DN(s, X, N):
        t = s.DX; sn = np.sin(t / 2); g = np.where(t == 0, 0, np.sin(N * t / 2) * np.sin((N + 1) * t / 2) / np.where(t == 0, 1, sn))
        r = np.sqrt(s.m); return (r @ (X * (2j / N) * g)) @ r

    def P2(s, N):                                                                                          # |P_N(w,z)|^2, rows w, columns z
        A = np.exp(-1j * (N + 1) * s.D / 2) * np.sin(N * s.D / 2) / np.sin(s.D / 2); P = np.abs((A * s.m) @ s.inv(-s.D).T) ** 2; np.fill_diagonal(P, 0); return P

    def Pi(s, al, be, P2): return (al * s.nu) @ P2 @ (be * s.nu)
    def G(s, x, r): u = np.exp(1j * (np.array([float(a - x) for a in s.x]))); z = 1 - r; return (s.m * (u + z) / (u - z)).sum()


sv = lambda A: np.linalg.svd(A, compute_uv=False)


def part1(rng):
    print("Part 1. identities (errors) and rank")
    for n in (6, 15, 40):
        d = Dual(list(rng.uniform(-3, 3, n)), rng.exponential(1, n)); r = np.sqrt(d.m)
        uni = np.abs(d.Phs @ d.Phs.conj().T - np.eye(n)).max(); one = np.abs(d.Phs @ r - np.sqrt(d.nu)).max()
        x = np.array([float(a) for a in d.x]); W1 = d.Phs @ np.diag(np.exp(1j * x)) @ d.Phs.conj().T; M = np.diag(np.exp(1j * d.w)); a1 = d.Phs @ (np.exp(-1j * x) * r)
        r11 = np.abs(W1 - M - 2 * np.outer(np.sqrt(d.nu), a1.conj())).max()
        z = 0.3 + 0.4j; Gm = (d.m * (np.exp(1j * x) + z) / (np.exp(1j * x) - z)).sum(); Gn = (d.nu * (np.exp(1j * d.w) + z) / (np.exp(1j * d.w) - z)).sum()
        N = 7; ph = lambda t: np.cos(2 * t + 1) + 0.3 * np.sin(5 * t); P2 = d.P2(N); Cp = (d.nu[:, None] * (ph(d.w)[:, None] - ph(x)[None, :]) / np.tan(-d.D / 2)).sum(0)
        lhs = 16 * (np.outer(d.nu, d.nu) * P2 * (ph(d.w)[:, None] - ph(d.w)[None, :]) ** 2).sum()
        t = d.DX + np.eye(n); dph = -2 * np.sin(2 * x + 1) + 1.5 * np.cos(5 * x); k = (Cp[:, None] - Cp[None, :]) / np.sin(t / 2); np.fill_diagonal(k, 0)
        rhs = (np.outer(d.m, d.m) * np.abs(np.exp(1j * N * x)[:, None] - np.exp(1j * N * x)[None, :]) ** 2 * k ** 2).sum()
        S = rng.random(n) < .5; al, be = rng.random(n) * S, rng.random(n) * ~S; T = d.T(al, be); X = d.X(T)
        c3 = max(abs(-d.DN(X, N).imag - 2 / N * (d.Pi(al, be, d.P2(N)) + d.Pi(al, be, d.P2(N + 1)) - d.Pi(al, be, d.P2(1)))) for N in (1, 2, 5, 40))
        q = sv(d.comm(X)); print(f"  n={n:3d} unitary {uni:.1e}, Phi 1=1 {one:.1e}, (R1.1) {r11:.1e}, G G=1 {abs(Gm * Gn - 1):.1e}, (R1.3) {abs(lhs / rhs - 1):.1e}, Lemma 3(c) {c3:.1e}, sing. values of XU-UX: "
                                    + " ".join(f"{v:.1e}" for v in q[:5]))
    n = 9; x = [mp.mpf(k) * mp.mpf("0.61") - mp.mpf("2.5") + mp.mpf(int(rng.integers(1000))) / 5000 for k in range(n)]; m = [mp.mpf(int(rng.integers(1, 99))) for _ in range(n)]; t = sum(m); m = [a / t for a in m]
    F = lambda w: sum(a * mp.cot((b - w) / 2) for a, b in zip(m, x)); w = []
    for i in range(n):
        a, b = x[i], (x[i + 1] if i < n - 1 else x[0] + 2 * mp.pi)
        for _ in range(170):
            c = (a + b) / 2
            if F(c) < 0: a = c
            else: b = c
        w.append((a + b) / 2)
    nu = [1 / sum(a / mp.sin((b - v) / 2) ** 2 for a, b in zip(m, x)) for v in w]
    Ph = mp.matrix(n, n); T = mp.matrix(n, n)
    for i in range(n):
        for k in range(n):
            Ph[i, k] = 2 * mp.sqrt(nu[i] * m[k]) / (1 - mp.expj(w[i] - x[k]))
            if i % 2 == 0 and k % 2 == 1: T[i, k] = mp.sqrt(nu[i] * nu[k]) * (i + 1) * (k + 2) * 1j / (1 - mp.expj(w[i] - w[k]))
    X = Ph.H * T * Ph; K = mp.matrix(n, n)
    for i in range(n):
        for k in range(n): K[i, k] = X[i, k] * (mp.expj(x[k]) - mp.expj(x[i]))
    print("  50 digits, n=9: singular values of XU-UX:", " ".join(mp.nstr(v, 3) for v in list(mp.svd_c(K, compute_uv=False))[:5]))


L1, EPS2 = 6.0, 0.05


def local(d, xJ, s, muJ, P2):
    """alpha_J, beta_J, r_J exactly as in the proof of Lemma 5; returns also the constants in (i)-(v)."""
    N = int(1 / s); rho = muJ / s; y = np.array([float(a - xJ) for a in d.x]); pw = y - np.diag(d.D); pw = (pw + np.pi) % (2 * np.pi) - np.pi      # w - x_J
    mJ = abs(d.G(xJ, s)); S = np.abs(pw) <= 3 * s; far = np.abs(d.W) >= EPS2 * s; w2 = np.outer(d.nu, d.nu) * P2
    near = np.abs(pw) <= 2 * L1 * s; tot = (w2 * far)[S].sum(); inn = (w2 * far)[np.ix_(S, near)].sum()
    if tot == 0: return None
    if inn >= tot / 2:
        r = 2 * L1 * s; h = EPS2 * s / 4; c = np.floor((pw + r) / h).astype(int); best = (0, None)
        for a in np.unique(c[S]):
            row = w2[S & (c == a)].sum(0)
            for b in np.unique(c[near]):
                if (abs(a - b) - 1) * h >= EPS2 * s / 2:
                    v = row[near & (c == b)].sum()
                    if v > best[0]: best = (v, (a, b))
        if best[1] is None: return None
        al, be = ((c == best[1][0]) & near) * mJ / rho ** .5, ((c == best[1][1]) & near) * mJ / rho ** .5; case = 1; five = 0
    else:
        F = lambda r: w2[np.ix_(S, np.abs(pw) > r)].sum(); F0 = F(2 * L1 * s); q = np.sort(np.abs(pw)[np.abs(pw) > 2 * L1 * s]); r = q[-1]
        for v in q:
            if F(v) < F0 / 2: r = v; break
        al = S * (r ** .5 * mJ / muJ ** .5); be = ((np.abs(pw) >= 2 * L1 * s) & (np.abs(pw) <= r)) * (muJ ** .5 / r ** .5); case = 2; five = r * abs(d.G(xJ, min(r, .5))) / muJ
    ball = d.m[np.abs((y + np.pi) % (2 * np.pi) - np.pi) <= 50 * r].sum() / muJ
    return dict(al=al, be=be, r=r, case=case, i=((al ** 2 + be ** 2) * d.nu).sum() / r, ii=np.linalg.norm(d.T(al, be)), iii=2 / N * d.Pi(al, be, P2) / muJ, iv=ball, v=five, x=xJ, mu=muJ)


def R2(d, xJ, s, muJ, K, e1):
    y = np.array([float(a - xJ) for a in d.x]); y = np.abs((y + np.pi) % (2 * np.pi) - np.pi)
    return (d.m * s ** 2 / (s ** 2 + y ** 2)).sum() <= K * muJ and (d.m * s ** 2 / np.maximum(y, 1e-300) ** 2)[y >= L1 * s].sum() <= e1 * muJ


def part2(rng):
    print("Part 2. Lemma 5 and Lemma 6, one scale (L_1=6, eps_2=0.05; arcs with (R2.1), K=20, and (R2.2), eps_1=0.3)")
    for sigma in (0.0, 1.5, 3.0):
        for noise in (0, 60):
            for s in (1e-2, 1e-4, 1e-6):
                x, m, J = [], [], []; pos = -2.8
                for j in range(22):
                    pos += s * (1 + 2.0 ** rng.uniform(1, 18 if s < 1e-3 else 5)) if s < 1e-3 else 0.25; pos = min(pos, 2.9); wj = np.exp(sigma * rng.normal()); lab = []
                    for p in (0, 1):
                        for a in range(rng.integers(1, 5)): lab.append(len(x)); x.append(pos + s * (0.62 * p + 0.05 + 0.3 * rng.random())); m.append(wj * np.exp(.5 * rng.normal() + 0.5 * sigma * p * rng.normal()))
                    J.append((pos + s / 2, lab))
                for _ in range(noise): x.append(rng.uniform(-3.1, 3.1)); m.append(np.exp(-9 * rng.random() - 2))
                mt = sum(m); d = Dual(x, m); P2 = d.P2(int(1 / s)); L = []
                for c, lab in J:
                    muJ = sum(m[k] for k in lab) / mt
                    if R2(d, mp.mpf(c), s, muJ, 20, 0.3):
                        q = local(d, mp.mpf(c), s, muJ, P2)
                        if q: L.append(q)
                L.sort(key=lambda q: -q["r"]); fam = []
                for q in L:
                    if all(abs(float(q["x"] - p["x"])) > 10 * (q["r"] + p["r"]) for p in fam): fam.append(q)
                g = lambda k, f: f(q[k] for q in L) if L else 0; al, be = sum(q["al"] for q in fam) if fam else np.zeros(d.n), sum(q["be"] for q in fam) if fam else np.zeros(d.n)
                D = -d.DN(d.X(d.T(al, be)), int(1 / s)).imag / max(sum(q["mu"] for q in fam), 1e-300)
                print(f"  sigma={sigma} noise={noise:2d} s={s:.0e}: arcs {len(L):2d} (case II: {sum(q['case'] == 2 for q in L)}), family {len(fam):2d} | (i)<={g('i', max):.2f} (ii)<={g('ii', max):.2f} (iii)>={g('iii', min):.4f} "
                      f"(iv)<={g('iv', max):.1f} (v)<={g('v', max):.2f} | Lemma 6 norm {sv(d.T(al, be))[0]:.2f} | -Im(D_N 1,1)/mass {D:.3f}")


def part3(rng):
    print("Part 3. several scales: x = sum lambda_m p(omega_m), dg digits, random masses; stages m = 2..M. A stage uses only arcs away from the atoms of nu used before,")
    print("        so in these small models the mass of the arcs decreases with m; the ratio to that mass must stay bounded below, the norms bounded above.")
    for dg, M, ratio, sigma in ((3, 5, 1e-2, 0.0), (3, 5, 1e-2, 1.0), (4, 4, 1e-2, 0.0), (4, 4, 3e-3, 0.7), (7, 3, 1e-3, 0.0), (7, 3, 1e-3, 1.0)):
        cells = [(mp.mpf(-1), 1.0)]; levels = []; lam = mp.mpf(1)
        for l in range(1, M + 1):
            new = []; levels.append([(c, mu, float(lam)) for c, mu in cells])
            for c, mu in cells:
                q = np.exp(sigma * rng.normal(size=dg)); q /= q.sum()
                for i, w in enumerate(q): new.append((c + lam * mp.mpf((i + 0.4 * rng.random()) / dg), mu * w))
            cells = new; lam *= mp.mpf(ratio)
        d = Dual([c for c, _ in cells], [mu for _, mu in cells]); al, be, used, Ns = np.zeros(d.n), np.zeros(d.n), np.zeros(d.n, bool), []
        for l in range(1, M):
            arcs = levels[l]; s = arcs[0][2]; P2 = d.P2(int(1 / s)); L = []
            for c, mu, _ in arcs:
                xJ = c + mp.mpf(s) / 2
                if R2(d, xJ, s, mu, 20, 0.3):
                    q = local(d, xJ, s, mu, P2)
                    if q and not (used & ((q["al"] > 0) | (q["be"] > 0))).any(): L.append(q)
            L.sort(key=lambda q: -q["r"]); fam = []
            for q in L:
                if all(abs(float(q["x"] - p["x"])) > 10 * (q["r"] + p["r"]) for p in fam): fam.append(q)
            a, b = sum(q["al"] for q in fam), sum(q["be"] for q in fam); al = al + a; be = be + b; used |= (a > 0) | (b > 0); Ns.append((int(1 / s), sum(q["mu"] for q in fam), sv(d.T(a, b))[0]))
        T = d.T(al, be); X = d.X(T); q = sv(d.comm(X))
        print(f"  dg={dg} M={M} ratio={ratio} sigma={sigma}: atoms {d.n}, ||T||={sv(T)[0]:.2f}, ||X||={sv(X)[0]:.2f}, sing. values of XU-UX " + " ".join(f"{v:.1e}" for v in q[:5]))
        for N, mass, nr in Ns:
            f = 2 / N * (d.Pi(al, be, d.P2(N)) + d.Pi(al, be, d.P2(N + 1)) - d.Pi(al, be, d.P2(1)))
            print(f"     N={N:.1e}: mass of the arcs {mass:.2f}, norm of the stage {nr:.2f}, -Im(D_N(X)1,1) = {-d.DN(X, N).imag:.4f} (Lemma 3 (c): {f:.4f}), ratio to the mass {f / mass if mass else float('nan'):.3f}")


if __name__ == "__main__":
    rng = np.random.default_rng(7); part1(rng); part2(rng); part3(rng)
