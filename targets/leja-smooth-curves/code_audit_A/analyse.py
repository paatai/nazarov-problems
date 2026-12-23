"""Audit of leja-smooth-curves: capacities (spectral solution of the equilibrium equation), excess M_m, derivative at the nodes,
Lebesgue constants, separation, and the constants needed in Lemma 7 (comparison) for explicit sets with smooth outer boundary.
usage: analyse.py runs   (runs the C program leja for a list of cases; one process at a time)"""
import os
import subprocess
import sys
import numpy as np

EXE = os.environ.get("LEJA_EXE", "/tmp/work/audit_n162_A/leja")
W = os.environ.get("LEJA_WORK", "/tmp/work/audit_n162_A")
NAMES = {0: "circle", 1: "ellipse w+0.6/w", 2: "arc |phi|<=2.4", 3: "segment+circle", 4: "ellipse w+0.95/w", 5: "segment [-2,2]",
         6: "w+.25/w+.15/w^2+.05i/w^3", 7: "two discs", 8: "parabola arc"}


def comps(S):
    e = lambda t: np.exp(1j * t)
    if S == 0: return [(e, False)]
    if S == 1: return [(lambda t: e(t) + 0.6 / e(t), False)]
    if S == 2: return [(lambda t: np.exp(2j * np.arcsin(np.sin(1.2) * np.cos(t))), True)]
    if S == 3: return [(lambda t: -2.0 + np.cos(t) + 0j, True), (lambda t: 1.5 + e(t), False)]
    if S == 4: return [(lambda t: e(t) + 0.95 / e(t), False)]
    if S == 5: return [(lambda t: 2 * np.cos(t) + 0j, True)]
    if S == 6: return [(lambda t: e(t) + .25 / e(t) + .15 / e(t) ** 2 + .05j / e(t) ** 3, False)]
    if S == 7: return [(e, False), (lambda t: 3 + 1j + .4 * e(t), False)]
    if S == 8: return [(lambda t: np.cos(t) + .4j * np.cos(t) ** 2, True)]


def equilibrium(S, n=256):
    """log cap and the densities p_i(theta) (d mu = p_i d theta / 2 pi in the *given* parameter of component i)"""
    C = comps(S)
    N = len(C)
    th = 2 * np.pi * (np.arange(n) + .5) / n
    l = np.fft.fftfreq(n, 1 / n)
    mult = np.where(l == 0, 0.0, -0.5 / np.abs(np.where(l == 0, 1, l)))
    F = np.exp(-1j * np.outer(l, th))
    S0 = ((np.exp(1j * np.outer(th, l)) / n) @ (mult[:, None] * F)).real
    A = np.zeros((N * n + 1, N * n + 1))
    for i, (zi, ai) in enumerate(C):
        Zi = zi(th)
        for j, (zj, aj) in enumerate(C):
            Zj = zj(th)
            D = np.abs(Zi[:, None] - Zj[None, :])
            if i != j:
                M = np.log(D) / n
            else:
                e1 = np.exp(1j * th)
                s = np.abs(e1[:, None] - e1[None, :])
                h = 1e-5
                dz = np.abs(zi(th + h) - zi(th - h)) / (2 * h)
                if ai:
                    s2 = np.abs(e1[:, None] - np.conj(e1)[None, :])
                    with np.errstate(divide='ignore', invalid='ignore'):
                        R = np.log(D / (s * s2))
                    k = np.arange(n)
                    dd = np.log(dz / np.abs(2 * np.sin(th)))
                    R[k, k] = dd
                    R[k, n - 1 - k] = dd
                    M = R / n + 2 * S0
                else:
                    with np.errstate(divide='ignore', invalid='ignore'):
                        R = np.log(D / s)
                    R[np.arange(n), np.arange(n)] = np.log(dz)
                    M = R / n + S0
            A[i * n:(i + 1) * n, j * n:(j + 1) * n] = M
    A[:-1, -1] = -1
    A[-1, :-1] = 1.0 / n
    b = np.zeros(N * n + 1)
    b[-1] = 1
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    p = x[:-1].reshape(N, n)
    for i, (_, a) in enumerate(C):
        if a:
            p[i] = .5 * (p[i] + p[i][::-1])
    return x[-1], p, th


class Param:
    """equilibrium parameter h_i(theta) of component i"""
    def __init__(self, S, n=256):
        self.S, self.C = S, comps(S)
        self.gamma, self.p, self.th = equilibrium(S, n)
        self.mass = self.p.mean(1)
        fine = np.linspace(0, 2 * np.pi, 20001)
        self.tab = []
        for i in range(len(self.C)):
            c = np.fft.fft(self.p[i]) / n * np.exp(-1j * np.fft.fftfreq(n, 1 / n) * self.th[0])
            l = np.fft.fftfreq(n, 1 / n)
            dens = np.real(np.exp(1j * np.outer(fine, l)) @ c)
            H = np.concatenate([[0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(fine))])
            self.tab.append((fine, H * 2 * np.pi / H[-1]))

    def h(self, i, t):
        f, H = self.tab[i]
        return np.interp(np.mod(t, 2 * np.pi), f, H)

    def inv(self, i, s):
        f, H = self.tab[i]
        return np.interp(np.mod(s, 2 * np.pi), H, f)

    def z(self, i, s):
        return self.C[i][0](self.inv(i, s))


def run(S, n, G, rule, tau, start, tag):
    pre = os.path.join(W, tag)
    subprocess.check_call(["nice", "-n", "10", EXE, str(S), str(n), str(G), str(rule), str(tau), str(start), pre])
    d = np.loadtxt(pre + ".nodes")
    return d[:, 0].astype(int), d[:, 1], d[:, 2] + 1j * d[:, 3], d[:, 4]


def logabs(Z, X):
    out = np.zeros(len(Z))
    for s in range(0, len(Z), 2000):
        with np.errstate(divide='ignore'):
            out[s:s + 2000] = np.log(np.abs(Z[s:s + 2000, None] - X[None, :])).sum(1)
    return out


def report(S, n, G, rule=0, tau=1.0, start=0, lam7=True, rng=np.random.default_rng(3)):
    P = Param(S)
    c, t, z, lm = run(S, n, G, rule, tau, start, "run_%d_%d_%d" % (S, rule, start))
    M = lm - np.arange(n) * P.gamma
    M[0] = 0
    ell = 1 + np.log(1 / tau)
    out = []
    for N in [2 ** k for k in range(4, 14) if 2 ** k <= n] + ([n] if 2 ** int(np.log2(n)) != n else []):
        X = z[:N]
        D = np.abs(X[:, None] - X[None, :])
        np.fill_diagonal(D, 1.0)
        ld = np.log(D).sum(1) - (N - 1) * P.gamma
        np.fill_diagonal(D, np.inf)
        sep = D.min() * N ** 2
        rec = [N, M[:N].max(), M[:N].max() / (ell * np.log(np.e * N)), ld.min(), ld.min() / np.log(np.e * N), sep]
        if N <= 1024:
            # Lebesgue constant on a grid with ~12 points per node
            Zs = []
            for i in range(len(P.C)):
                Zs.append(P.C[i][0](np.linspace(0, 2 * np.pi, 12 * N + 1)))
            Zs = np.concatenate(Zs)
            lw = logabs(Zs, X)
            with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
                L = np.exp(lw[:, None] - np.log(np.abs(Zs[:, None] - X[None, :])) - (ld + (N - 1) * P.gamma)[None, :])
            L = np.nansum(np.where(np.isfinite(L), L, 0), 1).max()
            rec += [L, np.log(L) / np.log(N)]
        out.append(rec)
    print("%s  rule=%d tau=%g start=%d  log cap=%.10f masses=%s" % (NAMES[S], rule, tau, start, P.gamma, np.round(P.mass, 4)))
    for r in out:
        print("   n=%5d lambda=%.3f (/(l log en)=%.3f)  min log|w'|/c^(n-1)=%.3f (/log en=%.3f)  n^2 sep=%.3f" % tuple(r[:6]) + ("  Lebesgue=%.4g (exponent %.3f)" % tuple(r[6:]) if len(r) > 6 else ""))
    if lam7:
        cons = []
        for m in [max(4, n // 16), n // 4, n - 1]:
            X = z[:m]
            lam = M[:m + 1].max()
            j0 = 1 if start == 1 else 0
            pos = [np.concatenate([P.h(i, t[j0:m][c[j0:m] == i])] + ([-P.h(i, t[j0:m][c[j0:m] == i])] if P.C[i][1] else [])) for i in range(len(P.C))]
            K = 6000
            i = rng.integers(0, len(P.C), K)
            best = 0
            for ic in range(len(P.C)):
                q = pos[ic]
                x = np.concatenate([rng.uniform(0, 2 * np.pi, K // 2), q[rng.integers(0, len(q), K // 2)] + rng.choice([-1, 1], K // 2) * 10 ** rng.uniform(-7, -.5, K // 2)])
                s = rng.choice([-1, 1], K) * 10 ** rng.uniform(-6, np.log10(.5), K)
                ux = logabs(P.z(ic, x), X)
                uy = logabs(P.z(ic, x + s), X)
                qs = np.sort(np.mod(q, 2 * np.pi))
                xm = np.mod(x, 2 * np.pi)
                k = np.searchsorted(qs, xm)
                dd = np.minimum(np.abs(((xm - qs[k % len(qs)]) + np.pi) % (2 * np.pi) - np.pi), np.abs(((xm - qs[k - 1]) + np.pi) % (2 * np.pi) - np.pi))
                dd = np.minimum(1, np.maximum(dd, 1e-12))
                Dx = np.maximum(0, -np.log(np.abs(P.z(ic, x) - z[0])))
                r = (uy - ux) / ((lam + 1) * np.abs(s) + ell * (1 + np.log(1 / dd)) + Dx)
                best = max(best, np.nanmax(r))
            cons.append((m, best))
        print("   constant needed in Lemma 7 (k = none): " + ", ".join("m=%d: %.3f" % a for a in cons))
    sys.stdout.flush()
    return M


if __name__ == "__main__":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
    G = int(sys.argv[3]) if len(sys.argv) > 3 else 65536
    if sys.argv[1] == "cap":
        for S in range(9):
            print(NAMES[S], [equilibrium(S, k)[0] for k in (64, 128, 256)])
        print("exact: 0, 0, log sin 1.2 = %.12f, -, 0, 0, 0" % np.log(np.sin(1.2)))
    if sys.argv[1] == "leja":
        for S in (1, 4, 6, 2, 5, 8, 3, 7):
            report(S, n, G)
    if sys.argv[1] == "start":
        for S in (1, 3, 7):
            report(S, n, G, start=1)
            report(S, n, G, start=2)
    if sys.argv[1] == "tau":
        for S in (0, 1, 2, 3):
            for tau in (.5, .1):
                for rule in (1, 2, 3, 4, 5):
                    report(S, n, G, rule=rule, tau=tau, lam7=(rule in (1, 4)))
