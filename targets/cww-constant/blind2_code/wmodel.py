"""Rigorous construction of the comparison function W (arb balls, python-flint).

h(t) := W(Psi(t)), t = Phi(x), Phi(x) = int_x^oo exp(-y^2/2) dy.
  * x in [1, x_v]: h = piecewise-linear interpolation of (Phi(X_k), V_k) over the kept nodes
    X_0 = 1 < X_1 < ... < X_N = x_v (V_0 = 1/2, V_k = w at grid nodes), kept nodes = upper
    concave hull computed in floats, then CERTIFIED in arb (strictly increasing slopes).
  * x >= x_v: W = c_W Phi, c_W = V_N / Phi(x_v).
  * x in [0, 1]: W = BB = 1 - A^{-1} (bridge), represented through rigorous bridge values.
Lines: cell k (k = 1..N) is [X_{k-1}, X_k]; L_k(t) = alpha_k + beta_k t.  Line N+1: c_W t.
"""
import numpy as np
from flint import arb, ctx
import bisect, os

ctx.prec = 128
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'code_A', 'rf2f.npz')

SQRT_HALF_PI = (arb.pi() / 2).sqrt()
INV_SQRT2 = 1 / arb(2).sqrt()
SQRT3 = arb(3).sqrt()


def Phi(x):
    """Phi(x) = int_x^oo e^{-y^2/2} dy = sqrt(pi/2) erfc(x/sqrt2), x arb."""
    return SQRT_HALF_PI * (x * INV_SQRT2).erfc()


def phi(x):
    return (-(x * x) / 2).exp()


def M(a, b):
    return (a + b) / (4 + (b - a) ** 2).sqrt()


def float_hull(t, v):
    """upper concave hull of points (t_i, v_i); t strictly decreasing in i. Returns kept indices."""
    order = np.argsort(t)
    ti, vi = t[order], v[order]
    hull = []
    for i in range(len(ti)):
        while len(hull) >= 2:
            i1, i2 = hull[-2], hull[-1]
            s12 = (vi[i2] - vi[i1]) / (ti[i2] - ti[i1])
            s2i = (vi[i] - vi[i2]) / (ti[i] - ti[i2])
            if s12 > s2i:
                break
            hull.pop()
        hull.append(i)
    return np.sort(order[np.array(hull)])


class WModel:
    def __init__(self, xv=1.7310625, verbose=True):
        from scipy.special import erfc
        d = np.load(DATA)
        xi, w = d['xi'], d['w']
        NB = 2049
        assert abs(xi[NB - 1] - 1.0) < 1e-15 and w[NB - 1] == 0.5 and xi[NB] > 1.0
        iv = int(np.where(xi == xv)[0][0])
        Xall = xi[NB - 1:iv + 1].copy()
        Vall = w[NB - 1:iv + 1].copy()
        Xall[0] = 1.0   # exact node x=1 with exact value BB(1)=1/2
        Vall[0] = 0.5
        assert np.all(np.diff(Xall) > 0) and np.all(np.diff(Vall) <= 0)
        Tall = [Phi(arb(float(x))) for x in Xall]
        Varb = [arb(float(v)) for v in Vall]
        # upper concave hull with CERTIFIED strict comparisons (arb); a node is kept only if
        # the slope strictly decreases there (in increasing t); ambiguous -> node deleted.
        idx = list(range(len(Xall)))[::-1]         # increasing t = decreasing x
        hull = []
        for i in idx:
            while len(hull) >= 2:
                i1, i2 = hull[-2], hull[-1]
                s12 = (Varb[i2] - Varb[i1]) / (Tall[i2] - Tall[i1])
                s2i = (Varb[i] - Varb[i2]) / (Tall[i] - Tall[i2])
                if s12 > s2i:
                    break
                hull.pop()
            hull.append(i)
        keep = np.array(sorted(hull))
        assert keep[0] == 0 and keep[-1] == len(Xall) - 1
        self.X = Xall[keep]            # floats (exact binary numbers)
        self.V = Vall[keep]
        self.N = len(self.X) - 1
        self.xv = float(self.X[-1])
        N = self.N
        T = [Tall[i] for i in keep]
        self.T = T
        beta = [None] * (N + 2)
        alpha = [None] * (N + 2)
        for k in range(1, N + 1):
            beta[k] = (arb(float(self.V[k - 1])) - arb(float(self.V[k]))) / (T[k - 1] - T[k])
            alpha[k] = arb(float(self.V[k])) - beta[k] * T[k]
        self.cW = arb(float(self.V[N])) / T[N]
        beta[N + 1] = self.cW
        alpha[N + 1] = arb(0)
        self.alpha, self.beta = alpha, beta
        # certification of concavity: beta_1 < beta_2 < ... < beta_N < cW
        ok = all(beta[k] < beta[k + 1] for k in range(1, N + 1))
        self.concave_ok = ok
        self.min_gap = min((beta[k + 1] - beta[k]).lower() for k in range(1, N + 1))
        self.gap_xv = (self.cW - beta[N])
        # monotone (h non-decreasing in t) <=> all slopes > 0 (V non-increasing): beta_1 > 0 suffices
        self.monotone_ok = bool(beta[1] > 0)
        # float copies for fast lookup
        self.Xf = list(map(float, self.X))
        self.beta_f = np.array([float(b.mid()) if b is not None else np.nan for b in beta])
        if verbose:
            print('W: PL nodes total %d, kept %d (N=%d cells), x_v=%r' % (len(Xall), N + 1, N, self.xv))
            print('W: c_W =', self.cW.str(20, radius=True))
            print('W: concavity certified:', ok, ' min slope gap (lower bound) = %.3e' % float(self.min_gap))
            print('W: slope gap at x_v: c_W - beta_N =', self.gap_xv.str(5, radius=True))
            print('W: beta_1 =', beta[1].str(10), ' beta_N =', beta[N].str(15))

    # ----- cell lookup on PL region -----
    def cell_of(self, x):
        """index k (1..N) of a PL cell [X_{k-1},X_k] containing float x in [1,x_v]."""
        k = bisect.bisect_left(self.Xf, x)
        return min(max(k, 1), self.N)

    def cells_meeting(self, xlo, xhi):
        """PL cell indices k with [X_{k-1},X_k] meeting [xlo,xhi] (clipped to [1,x_v])."""
        xlo = max(xlo, 1.0)
        xhi = min(xhi, self.xv)
        if xlo > xhi:
            return []
        k1 = bisect.bisect_left(self.Xf, xlo)   # first index with X >= xlo
        k1 = max(k1, 1)
        k2 = bisect.bisect_left(self.Xf, xhi)
        k2 = min(max(k2, 1), self.N)
        return list(range(k1, k2 + 1))

    def h_line(self, k):
        return self.alpha[k], self.beta[k]

    def W_PL(self, x):
        """exact enclosure of W at float x in [1, inf) (PL or tail)."""
        if x >= self.xv:
            return self.cW * Phi(arb(x))
        k = self.cell_of(x)
        return self.alpha[k] + self.beta[k] * Phi(arb(x))


class Bridge:
    """Rigorous dyadic suspension bridge A(j/2^n) (arb), memoized.
    A(0)=0, A(1/2)=1, A(t)=M[A(t-2^-n),A(t+2^-n)] for t in D_n minus D_{n-1}.
    Bridge cell (j,n): x in [A(j/2^n), A((j+1)/2^n)], parameter t in [j/2^n,(j+1)/2^n] subset [0,1/2];
    exact values there (P5): BB(A(j/2^n)) = 1 - j/2^n."""

    def __init__(self):
        self.memo = {(0, 1): arb(0), (1, 1): arb(1)}

    def A(self, j, n):
        while n > 1 and j % 2 == 0:
            j //= 2
            n -= 1
        if n == 1 or j == 0:
            return arb(0) if j == 0 else self.memo[(j, n)]
        key = (j, n)
        r = self.memo.get(key)
        if r is None:
            r = M(self.A(j - 1, n), self.A(j + 1, n))
            self.memo[key] = r
        return r

    def value(self, j, n):
        """exact value of BB at A(j/2^n) (P5)."""
        return 1 - arb(j) / arb(2) ** n

    def chord(self, j, n):
        """line (alpha,beta) in t through the two endpoints of bridge cell (j,n) in (t=Phi(x), h)."""
        x0, x1 = self.A(j, n), self.A(j + 1, n)
        t0, t1 = Phi(x0), Phi(x1)
        v0, v1 = self.value(j, n), self.value(j + 1, n)
        beta = (v0 - v1) / (t0 - t1)
        return v1 - beta * t1, beta


if __name__ == '__main__':
    Wm = WModel()
    br = Bridge()
    d = np.load(DATA)
    xi = d['xi']
    err = max(abs(float(br.A(k, 12).mid()) - xi[k]) for k in range(0, 2049, 7))
    print('bridge level-12 nodes vs data: max |diff| = %.3e' % err)
    print('A(1/4) =', br.A(1, 2).str(25, radius=True), ' (sqrt(1/5)*... check M[0,1]=1/sqrt5 =',
          (1 / arb(5).sqrt()).str(25), ')')
    print('h at x=1:', Wm.W_PL(1.0), ' at x_v:', Wm.W_PL(Wm.xv), ' cW*Phi(xv):', Wm.cW * Phi(arb(Wm.xv)))
