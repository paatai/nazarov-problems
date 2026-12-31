# Curated by Paata Ivanisvili
# B15, Section 3: constant of the boundary curve for nested gadgets (toy parameters).
# Stage 1: unit disc.  Stage j+1: the thick labyrinth T (spine sector, M thick arcs) is attached by zz -> rho*(zz+3-rho1)+b
# at the point b of maximal real part; at the outer corner of the outermost arc a new wedge (half angle arctan th0,
# pointing to the right, length L in the gadget scale) is attached; its apex is the next b.
# Constant of a Jordan polygon: max over pairs of vertices of min(diam of the two arcs)/distance  (O(n^2), exact on the vertices).
import numpy as np

def geo(a, b, n, r=0.02):
    # n points between a and b (excluded), graded towards both ends (smallest step about r^2*|b-a|)
    t = np.linspace(-1, 1, n + 2)[1:-1]; k = np.log(1 / r) * 1.0
    u = (np.tanh(k * t / 2) / np.tanh(k / 2) + 1) / 2
    return a + (b - a) * u

def upper_T(M, X, al, rho1, n):
    # boundary of T in the upper half plane from -3e^{-i rho1} (upper end of the spine) to the vertex 0; list of (points), angle measured from +
    r = X ** (np.arange(M) - M * 1.0); pts = []
    rin = 3.0
    for lam in range(M - 1, -1, -1):
        ro, ri = r[lam] * np.exp(rho1), r[lam] * np.exp(-rho1)
        pts += [np.array([-rin * np.exp(-1j * rho1)]), -np.exp(np.linspace(np.log(rin), np.log(ro), n)[1:-1]) * np.exp(-1j * rho1)]
        ang = np.concatenate([[np.pi - rho1], geo(np.pi - rho1, al, 3 * n), [al]])
        pts += [ro * np.exp(1j * ang)]
        pts += [np.exp(np.linspace(np.log(ro), np.log(ri), 6)[1:-1]) * np.exp(1j * al)]
        pts += [ri * np.exp(1j * ang[::-1])[:-1]]
        rin = ri
    pts += [np.array([-rin * np.exp(-1j * rho1)]), -np.exp(np.linspace(np.log(rin), np.log(rin * 1e-3), 4 * n)[1:]) * np.exp(-1j * rho1), np.array([0j])]
    return np.concatenate(pts)

def gadget(M, X, al, rho1, th0, L, n):
    # path from the upper end of the spine to its lower end through the vertex 0, with the wedge at the outer corner of the upper end of A_{M-1};
    up = upper_T(M, X, al, rho1, n); low = np.conj(up)[::-1][1:]
    c = X ** (-1.0) * np.exp(rho1 + 1j * al)                      # rightmost corner of T (upper)
    i = int(np.argmin(np.abs(up - c)))
    apex = c + L; ln = np.exp(np.linspace(np.log(L), np.log(L * 1e-7), 60))
    w1 = apex - ln * (1 - 1j * th0); w2 = apex - ln[::-1] * (1 + 1j * th0)
    # base of the wedge near the corner: upper side meets the outer circle, lower side the radial end of the thick arc
    keep1 = np.abs(w1) > np.exp(rho1) / X; keep2 = ~((np.angle(w2) > al) & (np.abs(w2) < np.exp(rho1) / X) & (np.abs(w2) > np.exp(-rho1) / X))
    path = np.concatenate([up[:i], w1[keep1], [apex], w2[keep2], up[i + 1:], low])
    return path, apex

def constant(z):
    n = len(z); z = z.astype(complex); D = np.zeros((n, n), np.float32); prev = np.zeros(n); dist = np.zeros((n // 2 + 1, n), np.float32)
    for L in range(1, n):
        ch = np.abs(z - np.roll(z, -L)); prev = np.maximum(np.maximum(prev, np.roll(prev, -1)), ch) if L > 1 else ch
        D[L] = prev
        if L <= n // 2: dist[L] = ch
    best = 0; arg = None
    for L in range(1, n // 2 + 1):
        q = np.minimum(D[L], np.roll(D[n - L], -L)) / dist[L]; k = int(np.argmax(q))
        if q[k] > best: best = float(q[k]); arg = (k, (k + L) % n)
    return best, arg

def build(stages, M, X, al, rho1, th0, L, ratio, n):
    # list of polygons.  Every polygon is stored in coordinates centred at its point b of maximal real part, unit = scale of the last gadget;
    # so no cancellation occurs for deep nesting.
    t = np.linspace(-np.pi, np.pi, 400, endpoint=False); s = np.sign(t) * np.abs(t / np.pi) ** 4 * np.pi
    t = np.unique(np.concatenate([s, t])); z = -2 * np.sin(t / 2) ** 2 + 1j * np.sin(t); unit = ratio; out = [z]
    for j in range(stages):
        path, apex = gadget(M, X, al, rho1, th0, L, n)
        rot = int(np.argmin(np.abs(z))); zz = np.roll(z, -rot)[1:]
        w = zz / unit - 3 + rho1
        inside = (np.abs(w) <= 3) & (np.abs(np.angle(-w)) <= rho1)
        w = w[~inside]
        z = np.concatenate([w, path[::-1]]) - apex
        out.append(z); unit = L * ratio
    return out

if __name__ == "__main__":
    par = dict(X=1.6, al=0.6)
    print("(1) one gadget on the disc: dependence on M and rho1   (th0=0.1)")
    for rho1 in (.08, .04, .02):
        for M in (1, 2, 4, 8):
            z = build(1, M, par["X"], par["al"], rho1, .1, .05, .01, 24)[-1]; c, a = constant(z)
            print("  rho1=%.2f M=%d n=%5d  constant %8.2f   constant*rho1 = %.3f   attained at distance %.2e" % (rho1, M, len(z), c, c * rho1, abs(z[a[0]] - z[a[1]])), flush=True)
    print("(2) nested gadgets (M=2): constant C_j of the stage j")
    for rho1, th0 in ((.08, .1), (.04, .1), (.04, .05)):
        for ratio in (.1, .01, .001):
            gs = build(4, 2, par["X"], par["al"], rho1, th0, .05, ratio, 14)
            print("  rho1=%.2f th0=%.2f scale ratio %.3f: " % (rho1, th0, ratio) + "  ".join("C_%d=%.2f" % (j + 1, constant(g)[0]) for j, g in enumerate(gs)) + "    2/(th0*rho1)=%.0f" % (2 / (th0 * rho1)), flush=True)
