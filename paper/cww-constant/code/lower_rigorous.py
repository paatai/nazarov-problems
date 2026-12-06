"""Rigorous (interval-arithmetic) lower bound for c = B(sqrt3)/Phi(sqrt3).

Facts used (Nazarov-Vasyunin-Volberg, arXiv:2204.01336):
  (F1) Bellman inequality B(x) >= (B(X(x,tau)) + B(X(x,-tau)))/2, X(x,tau)=(x+tau)/sqrt(1-tau^2)   [Sec. 2.3]
  (F2) B nonincreasing, B = 1 on (-inf,0]                                                          [definition]
  (F3) V = B o Psi concave on (0, Phi(-inf)); V(0+) = 0                                            [Sec. 2.4, 2.5]
  (F4) B(A(k/2^n)) >= 1 - k/2^n (dyadic suspension bridge; induction from B(0)=1, B(1)>=1/2, (F1)) [Sec. 2.7]
  (F5) B(x) <= c Phi(x) for every real x (ratio B/Phi nondecreasing, = c on [sqrt3,inf))           [Sec. 2.4, 2.6]

Scheme: nodes 0 = xi_0 < xi_1 < ... (bridge nodes on [0,1], grid nodes on (1, XMAX]); each node carries a float
w_k with w_k <= B(xi_k).  L(x) = chord (in t = Phi(x)) between the two nodes bracketing x (or the chord to (0,0)
beyond the last node) is a lower bound for B(x) by (F2),(F3).  Each sweep applies, at every grid node, the
Bellman inequality (F1) with a fixed finite list of moves tau (from the float solver), then the concavity
(hull) step (F3) and the monotonicity step (F2).  Every iterate is a rigorous lower bound, so by (F5)
c >= w_k / Phi(xi_k) for every k.

Rigour: Phi is evaluated with arb balls (python-flint, 128-bit); all other operations are float64 with
emulated downward rounding: dn(y) = nextafter(fl(y), -inf) is <= the exact result y of any single
round-to-nearest operation.

usage: python3 lower_rigorous.py float_solution.npz nbridge K NSWEEP out.npz
"""
import numpy as np, sys, time
from flint import arb, ctx
ctx.prec = 128
SQ2 = arb(2).sqrt()
SQPI2 = (arb.pi() / 2).sqrt()

def Phi_arb(x):
    return SQPI2 * (arb(x) / SQ2).erfc()

def dn(f):
    return np.nextafter(f, -np.inf)

def up(f):
    return np.nextafter(f, np.inf)

def lo(a):
    return float(dn(float(a.lower())))

def hi(a):
    return float(up(float(a.upper())))

def bridge_arb(n):
    m = 2 ** (n - 1)
    A = [None] * (m + 1)
    A[0] = arb(0); A[m] = arb(1)
    step = m
    while step > 1:
        h = step // 2
        for i in range(h, m, step):
            a, b = A[i - h], A[i + h]
            A[i] = (a + b) / (4 + (a - b) ** 2).sqrt()
        step = h
    return A

# ---------------- float helpers (non-rigorous, only used to SELECT moves) ----------------
from scipy.special import erfc as erfc_f
def Phi_f(x):
    return np.sqrt(np.pi / 2) * erfc_f(np.asarray(x, float) / np.sqrt(2.0))

def landing_taus(x, theta):
    out = []
    d = 1 + theta ** 2 - x ** 2
    ok = d >= 0
    th = theta[ok]; sd = np.sqrt(d[ok])
    for sgn in (+1, -1):
        out.append((-x + sgn * th * sd) / (1 + th ** 2))
        out.append((x + sgn * th * sd) / (1 + th ** 2))
    t = np.concatenate(out)
    return t[(t > 0) & (t < 1)]

def select_moves(sol, K, NT=300):
    X, V, isg = sol['X'], sol['V'], sol['isg']
    tt = np.concatenate([[0.0], Phi_f(X)[::-1]]); vv = np.concatenate([[0.0], V[::-1]])
    def L(x):
        out = np.ones_like(x); p = x > 0
        out[p] = np.interp(Phi_f(x[p]), tt, vv); return out
    u = np.linspace(0, 1, NT + 2)[1:-1]
    coarse = np.unique(np.concatenate([u, u ** 2, 1 - (1 - u) ** 2]))
    moves = {}
    for x in X[isg]:
        taus = np.concatenate([landing_taus(x, X[X > 0]), coarse])
        s = np.sqrt(1 - taus ** 2)
        r = 0.5 * (L((x + taus) / s) + L((x - taus) / s))
        o = np.argsort(-r)[:K]
        moves[float(x)] = taus[o]
    return moves

# ---------------- rigorous part ----------------
class Certificate:
    def __init__(self, xgrid, nbridge, moves):
        t0 = time.time()
        A = bridge_arb(nbridge)
        m = len(A) - 1
        bx = [0.0] + [lo(a) for a in A[1:]]
        bw = [1.0 - k / 2.0 ** nbridge for k in range(m + 1)]   # exact dyadics
        assert all(bx[i] < bx[i + 1] for i in range(m)), 'bridge nodes not separated'
        xg = sorted(float(x) for x in xgrid if x > 1.0)
        self.xi = np.array(bx + xg)
        assert np.all(np.diff(self.xi) > 0)
        self.nb = m + 1
        self.isg = np.zeros(len(self.xi), bool); self.isg[self.nb:] = True
        self.w = np.array(bw + [0.0] * len(xg))
        # Phi at nodes: enclosures [Tlo, Thi]; virtual last node t=0 (w=0)
        Ts = [Phi_arb(x) for x in self.xi]
        self.Tlo = np.array([lo(T) for T in Ts] + [0.0])
        self.Thi = np.array([hi(T) for T in Ts] + [0.0])
        self.Ts = Ts
        self.N = len(self.xi)
        # precompute landing data for every (grid node, move)
        node_of, kL, kR, lL, lR = [], [], [], [], []
        for gi in range(self.nb, self.N):
            x = self.xi[gi]
            for tau in moves[float(x)]:
                tau = float(tau)
                s = (1 - arb(tau) ** 2).sqrt()
                for sgn in (+1, -1):
                    Xb = (arb(x) + sgn * arb(tau)) / s
                    data = self.landing(hi(Xb))
                    kL.append(data[0]); kR.append(data[1]); lL.append(data[2]); lR.append(data[3])
                node_of.append(gi)
        self.node_of = np.array(node_of)
        self.kL = np.array(kL).reshape(-1, 2); self.kR = np.array(kR).reshape(-1, 2)
        self.lL = np.array(lL).reshape(-1, 2); self.lR = np.array(lR).reshape(-1, 2)
        print('precompute %.1fs, nodes %d, grid %d, moves %d' % (time.time() - t0, self.N, self.N - self.nb,
                                                                   len(node_of)), flush=True)

    def landing(self, Xbar):
        """Return (kL, kR, lamL, lamR) with B(X) >= w[kL]*lamL + w[kR]*lamR for every X <= Xbar, valid
        whenever w is nonincreasing in the node index (w[N] = 0 virtual)."""
        if Xbar <= 0.0:
            return (0, 0, 1.0, 0.0)
        k = int(np.searchsorted(self.xi, Xbar, side='right')) - 1   # xi[k] <= Xbar < xi[k+1]
        P = Phi_arb(Xbar)
        if k == self.N - 1:   # beyond last node: chord to (0,0):  V(t) >= w_K * t / T_K
            lam = P / self.Ts[k]
            return (k, self.N, lo(lam), 0.0)
        TL, TR = self.Ts[k], self.Ts[k + 1]
        lam = (P - TR) / (TL - TR)          # weight on node k (larger t, larger value)
        laml = lo(lam)
        laml = min(max(laml, 0.0), 1.0)
        mu = lo(1 - arb(laml))
        return (k, k + 1, laml, max(mu, 0.0))

    def Lvals(self, wext, j):
        return dn(dn(wext[self.kL[:, j]] * self.lL[:, j]) + dn(wext[self.kR[:, j]] * self.lR[:, j]))

    def sweep(self):
        wext = np.concatenate([self.w, [0.0]])
        R = dn(0.5 * dn(self.Lvals(wext, 0) + self.Lvals(wext, 1)))
        best = np.zeros(self.N)
        np.maximum.at(best, self.node_of, R)
        w = np.maximum(self.w, np.where(self.isg, best, 0.0))
        w = self.monotone(w)
        w = self.hull(w)
        w = self.monotone(w)
        d = np.max(w - self.w)
        self.w = w
        return d

    @staticmethod
    def monotone(w):
        # (F2): B(xi_k) >= B(xi_j) >= w_j for j >= k
        return np.maximum.accumulate(w[::-1])[::-1]

    def hull(self, w):
        # upper concave hull in t (float, only a CHOICE); then rigorous chord values at non-vertex nodes
        t = np.concatenate([0.5 * (self.Tlo[:-1] + self.Thi[:-1]), [0.0]])[::-1]
        v = np.concatenate([w, [0.0]])[::-1]
        H = []
        for i in range(len(t)):
            while len(H) >= 2:
                i1, i2 = H[-2], H[-1]
                if (v[i2] - v[i1]) * (t[i] - t[i1]) <= (v[i] - v[i1]) * (t[i2] - t[i1]):
                    H.pop()
                else:
                    break
            H.append(i)
        H = np.array(H)
        # back to original indexing: reversed index r corresponds to original N - r (with N virtual)
        Ho = (self.N - H)[::-1]            # increasing original indices (decreasing t)
        out = w.copy()
        pos = np.searchsorted(Ho, np.arange(self.N), side='right') - 1
        for k in range(self.N):
            if k in (Ho[pos[k]],):
                continue
            j, l = Ho[pos[k]], Ho[pos[k] + 1]   # xi_j < xi_k < xi_l ; T_j > T_k > T_l
            num = dn(self.Tlo[k] - self.Thi[l])
            den = up(self.Thi[j] - self.Tlo[l])
            if num <= 0 or den <= 0:
                continue
            lam = min(dn(num / den), 1.0)     # lower bound of (T_k - T_l)/(T_j - T_l)
            wl = 0.0 if l == self.N else w[l]
            wj = w[j]
            if wj < wl:
                continue
            val = dn(dn(wj * lam) + dn(wl * dn(1.0 - lam)))
            if val > out[k]:
                out[k] = val
        return out

    def cbound(self):
        r = np.array([dn(self.w[k] / self.Thi[k]) for k in range(self.N)])
        k = int(np.argmax(r))
        return r[k], self.xi[k]

if __name__ == '__main__':
    sol = np.load(sys.argv[1]); nb = int(sys.argv[2]); K = int(sys.argv[3]); NS = int(sys.argv[4]); out = sys.argv[5]
    t0 = time.time()
    moves = select_moves(sol, K)
    print('moves selected %.1fs' % (time.time() - t0), flush=True)
    C = Certificate(sol['xg'], nb, moves)
    for it in range(NS):
        d = C.sweep()
        cb, xb = C.cbound()
        print(it, '%.3e' % d, '%.15f' % cb, xb, flush=True)
        if d == 0.0:
            break
    np.savez(out, xi=C.xi, w=C.w, Tlo=C.Tlo, Thi=C.Thi)
    print('FINAL rigorous lower bound: c >= %.15f (attained at node x = %r)' % C.cbound())
