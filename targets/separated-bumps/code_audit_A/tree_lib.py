# Curated by Paata Ivanisvili
# Independent library of the hostile audit A (target separated-bumps).
# Finite trees of "cubes": every node has a Lebesgue measure, the children partition the node,
# the leaves carry constant values of u and v.  Nodes are numbered so that parent < child.
import numpy as np


class Tree:
    def __init__(self, parent, meas, inS):
        self.parent = np.asarray(parent, int)
        self.meas = np.asarray(meas, float)
        self.inS = np.asarray(inS, bool)
        n = len(self.parent)
        self.n = n
        self.children = [[] for _ in range(n)]
        for i in range(1, n):
            self.children[self.parent[i]].append(i)
        self.is_leaf = np.array([len(c) == 0 for c in self.children])
        self.leaves = np.where(self.is_leaf)[0]
        # preorder numbering of the leaves: every node = an interval of leaves
        order, lo, hi = [], np.zeros(n, int), np.zeros(n, int)
        stack = [(0, 0)]
        while stack:
            i, st = stack.pop()
            if st == 0:
                lo[i] = len(order)
                if self.is_leaf[i]:
                    order.append(i)
                    hi[i] = len(order)
                else:
                    stack.append((i, 1))
                    for c in reversed(self.children[i]):
                        stack.append((c, 0))
            else:
                hi[i] = len(order)
        self.order = np.array(order)
        self.lo, self.hi = lo, hi
        self.mleaf = self.meas[self.order]
        # check: children partition the parents
        for i in range(n):
            if not self.is_leaf[i]:
                assert abs(sum(self.meas[c] for c in self.children[i]) - self.meas[i]) < 1e-9 * self.meas[i]

    def integral(self, g):
        """g given on the leaves (preorder); integral over every node."""
        if not hasattr(self, 'levels'):
            d = np.zeros(self.n, int)
            for i in range(1, self.n):
                d[i] = d[self.parent[i]] + 1
            self.levels = [np.where(d == k)[0] for k in range(d.max() + 1)]
        c = np.zeros(self.n)
        c[self.order] = g * self.mleaf
        for idx in self.levels[:0:-1]:      # bottom-up: no cancellation, relative accuracy
            np.add.at(c, self.parent[idx], c[idx])
        return c

    def sum_up(self, a):
        """for every node: sum of a over the ancestors (node included)."""
        s = np.array(a, float)
        for i in range(1, self.n):
            s[i] += s[self.parent[i]]
        return s

    def sparse_ok(self):
        """1/2-sparseness: |union of the S-cubes strictly inside Q| <= |Q|/2, Q in S."""
        cov = np.zeros(self.n)  # measure of the union of S-cubes contained in the node (node included)
        inner = np.zeros(self.n)
        for i in range(self.n - 1, -1, -1):
            inner[i] = sum(cov[c] for c in self.children[i])
            cov[i] = self.meas[i] if self.inS[i] else inner[i]
        return all(inner[i] <= 0.5 * self.meas[i] * (1 + 1e-12) for i in range(self.n) if self.inS[i])


def luxemburg(tree, u, Phi, it=200):
    """Luxemburg norm of u on every node (bisection in log lambda)."""
    n = tree.n
    av = tree.integral(u) / tree.meas
    mx = np.array([u[tree.lo[i]:tree.hi[i]].max() for i in range(n)])
    out = np.zeros(n)
    for i in range(n):
        if mx[i] == 0:
            continue
        w = u[tree.lo[i]:tree.hi[i]]
        m = tree.mleaf[tree.lo[i]:tree.hi[i]] / tree.meas[i]
        f = lambda lam: np.dot(m, Phi(w / lam))
        a = b = mx[i]
        while f(b) > 1:
            b *= 2
        while f(a) <= 1:
            a /= 2
        for _ in range(it):
            c = np.sqrt(a * b)
            if f(c) > 1:
                a = c
            else:
                b = c
            if b / a < 1 + 1e-13:
                break
        out[i] = b
    return out


def amemiya(tree, u, Phi, lux, it=120):
    """A_Q(u) = inf_{lam>0} lam (1 + <Phi(u/lam)>_Q).  s -> (1+<Phi(su)>)/s is quasiconvex in s = 1/lam."""
    out = np.zeros(tree.n)
    g = (np.sqrt(5) - 1) / 2
    for i in range(tree.n):
        if lux[i] == 0:
            continue
        w = u[tree.lo[i]:tree.hi[i]]
        m = tree.mleaf[tree.lo[i]:tree.hi[i]] / tree.meas[i]
        f = lambda t: np.exp(t) * (1 + np.dot(m, Phi(w * np.exp(-t))))
        # the minimiser lies in [lux/64, 2 lux]: f(lam) >= lam, and inf <= 2 lux
        a, b = np.log(lux[i]) - 12, np.log(2 * lux[i]) + 1e-9
        c, d = b - g * (b - a), a + g * (b - a)
        fc, fd = f(c), f(d)
        for _ in range(it):
            if not np.isfinite(fc) or fc >= fd:
                a, c, fc = c, d, fd
                d = a + g * (b - a)
                fd = f(d)
            else:
                b, d, fd = d, c, fc
                c = b - g * (b - a)
                fc = f(c)
        out[i] = min(fc, fd, f(np.log(lux[i])))
    return out


def best_v(tree, weight, cap):
    """maximise sum_leaves weight*v*|leaf| subject to v(Q) <= cap_Q for every node (greedy = optimal: laminar family).
    returns v (density) on the leaves in preorder."""
    rem = cap.astype(float).copy()
    vm = np.zeros(len(tree.order))
    for j in np.argsort(-weight, kind='stable'):
        i = tree.order[j]
        path = []
        k = i
        while k >= 0:
            path.append(k)
            k = tree.parent[k]
        x = min(rem[k] for k in path)
        if x <= 0:
            continue
        vm[j] = x
        for k in path:
            rem[k] -= x
    return vm / tree.mleaf


# ---------------- Young functions with their p-integrability -----------------
def phi_loglog(eps):
    # t (1+log t)(1+log(1+log t))^{1+eps} for t >= 1, linear below (convex)
    def f(t):
        t = np.asarray(t, float)
        l = 1 + np.log(np.maximum(t, 1.0))
        return t * l * (1 + np.log(l)) ** (1 + eps)
    return f


def phi_log(beta):
    def f(t):
        t = np.asarray(t, float)
        return t * (1 + np.log(np.maximum(t, 1.0))) ** beta
    return f


def phi_exp(t):  # not doubling
    t = np.asarray(t, float)
    with np.errstate(over='ignore'):
        return np.expm1(t) / np.expm1(1.0)


def phi_vanish(t):  # vanishes on [0,1/2], then quadratic; Phi(1) = 1
    t = np.asarray(t, float)
    return 4 * np.maximum(t - 0.5, 0.0) ** 2


def phi_stairs(p, seed=0):
    """convex piecewise linear, long linear stretches and huge jumps of the slope (neither doubling nor
    'Phi/(t log t) increasing'); int^inf (t/Phi)^{p-1} dt/t < inf."""
    # slopes b_j on [T_j, T_{j+1}), T_0 = 1, T_{j+1} = T_j^2 * 16
    T = [1.0]
    b = [1.0]
    while len(T) < 9 and T[-1] < 1e60:
        T.append(T[-1] ** 1.7 * 16)
        # (t/Phi)^{p-1} ~ b^{-(p-1)} on a stretch of log-length ~ log T_{j+1}: choose b_j = (j^2 log T_{j+1})^{1/(p-1)}
        j = len(T) - 1
        b.append(max(b[-1], (j ** 2 * np.log(T[-1] ** 1.7 * 16)) ** (1.0 / (p - 1))))
    T, b = np.array(T), np.array(b)
    V = np.concatenate([[1.0], 1.0 + np.cumsum(b[:-1] * np.diff(T))])

    def f(t):
        t = np.asarray(t, float)
        k = np.clip(np.searchsorted(T, t, side='right') - 1, 0, len(T) - 1)
        return np.where(t <= 1, t, V[k] + b[k] * (t - T[k]))
    return f
