# Curated by Paata Ivanisvili
# Test 7: Claim G (circle). Solve B -> first L Schur parameters by Newton/continuation, Psi_W, V, e_W;
# (a) quotient e_W/|a_L-Psi|^2 for random points of D^{L+1} (not small); (b) sequences of known status.
import numpy as np
import numpy.polynomial.polynomial as Pl
rng = np.random.default_rng(12)

def laurent_mul(f, g):            # coefficient vectors centred: length 2L+1
    return np.convolve(f, g)

def spectral_factor(Q):
    """Q: coefficients of a nonneg trig polynomial, index -L..L. returns A of degree <=L, no zeros in |z|<1, A(0)>0"""
    L = (len(Q) - 1) // 2
    # Kolmogorov via FFT + Newton polishing (works also for zeros on the circle only up to sqrt accuracy)
    Qc = Q.copy()
    while L > 0 and abs(Qc[0]) < 1e-15 * np.max(np.abs(Qc)):
        Qc = Qc[1:-1]; L -= 1
    if L == 0:
        return np.array([np.sqrt(Qc[0].real)], complex)
    r = Pl.polyroots(Qc)           # polynomial z^L Q(z)
    r = sorted(r, key=lambda z: -abs(z))[:L]
    A = np.array([1.0 + 0j])
    for z in r:
        A = Pl.polymul(A, [1.0, -1.0 / z])
    c = np.sqrt(Qc[L].real / np.sum(np.abs(A) ** 2))
    A = c * A
    # Newton polishing of A*A~ = Q
    for _ in range(4):
        n = L + 1
        F = np.array([np.sum(A[j:] * np.conj(A[:n - j])) for j in range(n)]) - Qc[L:]
        M = np.zeros((2 * n, 2 * n))
        for i in range(n):
            for im in (0, 1):
                dA = np.zeros(n, complex); dA[i] = 1j if im else 1.0
                dF = np.array([np.sum(dA[j:] * np.conj(A[:n - j])) + np.sum(A[j:] * np.conj(dA[:n - j])) for j in range(n)])
                M[:n, 2 * i + im] = dF.real; M[n:, 2 * i + im] = dF.imag
        M = np.vstack([M, np.zeros(2 * n)]); M[-1, 1] = 1.0
        rhs = np.concatenate([-F.real, -F.imag, [-A[0].imag]])
        s = np.linalg.lstsq(M, rhs, rcond=1e-13)[0]
        A = A + s[0::2] + 1j * s[1::2]
    return A

def schur_params(num, den, n):
    N = n + 1
    f = np.zeros(N, complex)
    a = np.zeros(N, complex); b = np.zeros(N, complex)
    a[:min(N, len(den))] = den[:N]; b[:min(N, len(num))] = num[:N]
    for i in range(N):
        f[i] = (b[i] - np.dot(a[1:i + 1], f[i - 1::-1][:i]) if i else b[0]) / a[0]
    out = []
    g = f.copy()
    for i in range(N):
        al = g[0]; out.append(al)
        if i == N - 1: break
        # g -> (g-al)/(z(1-conj(al) g))
        nume = g[1:].copy(); dene = -np.conj(al) * g; dene[0] += 1
        m = len(nume)
        h = np.zeros(m, complex)
        for j in range(m):
            h[j] = (nume[j] - (np.dot(dene[1:j + 1], h[j - 1::-1][:j]) if j else 0)) / dene[0]
        g = h
    return np.array(out)

class Circle:
    def __init__(self, W):                    # W: index -L..L
        self.W = np.asarray(W, complex); self.L = (len(W) - 1) // 2
        self.th = (np.arange(1 << 14) + 0.5) * 2 * np.pi / (1 << 14)
        z = np.exp(1j * self.th)
        self.Wv = np.maximum(sum(c * z ** (j - self.L) for j, c in enumerate(self.W)).real, 0)
        self.D0 = abs(spectral_factor(self.W)[0])
    def params(self, B):
        L = self.L
        bb = np.zeros(L, complex); bb[:len(B)] = B
        corr = np.array([np.sum(bb[j:] * np.conj(bb[:L - j])) if j < L else 0 for j in range(L + 1)])
        Q = self.W.copy(); Q[L:] += corr; Q[:L] += np.conj(corr[1:])[::-1]
        A = spectral_factor(Q)
        return schur_params(bb, A, L), A
    def solve(self, a):
        """damped Newton from B0 = [D f_a]_{<L} + small perturbation; several starts"""
        L = self.L; a = np.asarray(a, complex)
        D = spectral_factor(self.W)
        g = np.zeros(L + 1, complex)
        for al in a[::-1]:
            zg = np.concatenate([[0], g[:-1]])
            num = zg.copy(); num[0] += al
            den = np.conj(al) * zg; den[0] += 1
            r = np.zeros(L + 1, complex)
            for j in range(L + 1):
                r[j] = (num[j] - (np.dot(den[1:j + 1], r[j - 1::-1][:j]) if j else 0)) / den[0]
            g = r
        B00 = np.convolve(D, g)[:L]
        size = np.max(np.abs(a)) + 1e-300
        loc = np.random.default_rng(1)
        best = None
        for trial in range(40):
            pert = size * 10.0 ** loc.uniform(-3, 0) * (loc.normal(size=L) + (1j * loc.normal(size=L) if np.any(np.abs(a.imag) > 0) else 0))
            Bn = B00 + (pert if trial else 0.3 * size ** 2 * np.ones(L))
            r = self.params(Bn)[0][:L] - a
            for _ in range(60):
                nr = np.linalg.norm(r)
                if nr < 1e-13 * max(1, size): break
                J = np.zeros((2 * L, 2 * L)); h = 1e-7 * max(np.max(np.abs(Bn)), size ** 2)
                for i in range(L):
                    for im in (0, 1):
                        e = np.zeros(L, complex); e[i] = h * (1j if im else 1)
                        d = (self.params(Bn + e)[0][:L] - self.params(Bn - e)[0][:L]) / (2 * h)
                        J[:L, 2 * i + im] = d.real; J[L:, 2 * i + im] = d.imag
                s = np.linalg.lstsq(J, -np.concatenate([r.real, r.imag]), rcond=1e-14)[0]
                s = s[0::2] + 1j * s[1::2]
                lam = 1.0
                while lam > 1e-6:
                    rn = self.params(Bn + lam * s)[0][:L] - a
                    if np.linalg.norm(rn) < (1 - 0.2 * lam) * nr: break
                    lam /= 2
                if lam <= 1e-6: break
                Bn, r = Bn + lam * s, rn
            nr = np.linalg.norm(r)
            if best is None or nr < best[0]: best = (nr, Bn)
            if nr < 1e-10 * size: break
        if best[0] > 1e-6 * size: raise RuntimeError(('no convergence', best[0], a))
        B = best[1]
        pr, A = self.params(B)
        z = np.exp(1j * self.th)
        V = np.mean(np.where(self.Wv > 0, self.Wv * np.log(np.abs(Pl.polyval(z, A)) ** 2 / np.maximum(self.Wv, 1e-300)), 0))
        return B, A, pr[L], V
    def h(self, a):
        L = self.L
        # Taylor coefficients of f_1 with the parameters a_1..a_L, then log(1+conj(a0) z f1)
        f = np.zeros(L, complex)
        # build by inverse Schur algorithm on truncated power series
        g = np.zeros(L + 1, complex)
        for al in a[:0:-1]:
            zg = np.concatenate([[0], g[:-1]])
            num = zg.copy(); num[0] += al
            den = np.conj(al) * zg; den[0] += 1
            r = np.zeros(L + 1, complex)
            for j in range(L + 1):
                r[j] = (num[j] - (np.dot(den[1:j + 1], r[j - 1::-1][:j]) if j else 0)) / den[0]
            g = r
        u = np.concatenate([[0], g[:L]]) * np.conj(a[0])
        lg = np.zeros(L + 1, complex)
        for m in range(1, L + 1):
            lg[m] = u[m] - sum(j * lg[j] * u[m - j] for j in range(1, m)) / m
        W0 = self.W[L].real
        return -W0 * np.log(1 - abs(a[0]) ** 2) + 2 * np.real(sum(self.W[L - j] * lg[j] for j in range(1, L + 1)))

def cosprod(ths):
    w = np.array([1.0 + 0j])
    for t in ths:
        w = np.convolve(w, [-0.5 * np.exp(1j * t), 1.0, -0.5 * np.exp(-1j * t)])
    return w
if __name__ == '__main__':
    tests = {'1-cos': cosprod([0]), '(1-cos)^2': cosprod([0, 0]), '(1-cos)^2(1+cos)': cosprod([0, 0, np.pi]),
             'A=2-x : 4sin^2(2-2cos)': 8 * cosprod([0, 0, np.pi]), 'A=4-x^2: 16 sin^4': 16 * cosprod([0, 0, np.pi, np.pi]),
             '(1-cos)(1-cos(t-1))': cosprod([0, 1.0]), '1+0.5cos (no zero)': np.array([0.25, 1.0, 0.25], complex)}
    for name, w in tests.items():
        C = Circle(w); L = C.L
        lo, hi, bound = 9e9, 0, 9e9
        for _ in range(40):
            rad = rng.choice([0.05, 0.3, 0.6])
            a = rad * np.sqrt(rng.uniform(0, 1, L + 1)) * np.exp(2j * np.pi * rng.uniform(0, 1, L + 1))
            B, A, psi, V = C.solve(a[:L])
            if rng.uniform() < 0.5: a[L] = psi + 0.1 * (a[L])
            _, _, _, V1 = C.solve(a[1:])
            e = C.h(a) + V1 - V
            d2 = abs(a[L] - psi) ** 2
            lo = min(lo, e / d2); hi = max(hi, e / d2)
            bound = min(bound, e / d2 / (C.D0 ** 2 * np.prod(1 - np.abs(a[:L]) ** 2) ** 2))
        print(f"{name:26s} L={L}: e_W/|a_L-Psi|^2 in [{lo:.3f},{hi:.3f}], min quotient to the proved lower bound D(0)^2 prod(1-|a|^2)^2: {bound:.3f} (must be >=1)", flush=True)
    print('Sequences: n*|a_{n+L}-Psi|^2 at n=1e2..1e6')
    C = Circle(cosprod([0, 0, np.pi]))
    def scan(C, al):
        r = []
        for n in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
            v = []
            for i in range(2):
                a = np.array([al(n + i + j) for j in range(C.L + 1)], complex)
                v.append(abs(a[-1] - C.solve(a[:-1])[2]) ** 2)
            r.append(n * np.mean(v))
        return " ".join(f"{v:.2e}" for v in r)
    print(' Lukic (1+(-1)^n)/(3(n+1)^{1/4}), W=(1-cos)^2(1+cos) (integral = -infty):', scan(C, lambda n: (1 + (-1.0) ** n) / (3 * (n + 1) ** 0.25)))
    print(' (2/3)(n+1)^{-1/4}, same W (finite: slow part at 0 with m=2, l^6):', scan(C, lambda n: 2 / (3 * (n + 1) ** 0.25)))
    print(' (-1)^n(2/3)(n+1)^{-0.3}, same W (finite, s>1/4):', scan(C, lambda n: (-1.0) ** n * 2 / (3 * (n + 1) ** 0.3)))
    print(' (-1)^n(2/3)(n+1)^{-1/4}, same W (infinite):', scan(C, lambda n: (-1.0) ** n * 2 / (3 * (n + 1) ** 0.25)))
