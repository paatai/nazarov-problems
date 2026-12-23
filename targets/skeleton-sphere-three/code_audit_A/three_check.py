# Curated by Paata Ivanisvili
# Hostile audit of N069 for three points: independent numerical tests (evidence only, no proof).
# Critical points: roots of the degree-5 polynomial of z = conj R(R#), R = p'/(3p - z p'), polished by Newton's method on the sphere.
# Tests for every triple
#  (a) number of critical points 3 or 5, S = M + 1, saddles in the open triangle, exactly one maximum in the opposite triangle
#  (b) Theorem 1: both descending separatrices of every saddle integrated; they must end at the two nearest points, one at each
#  (c) Theorem 2: zero graph = path (M = 1) or triangle (M = 2)
#  (d) identities of the auditor, x_i = g_i^2, G = x_1+x_2+x_3:  |W|^2 = 2 sum_{i<j} (x_i-x_j)^2,
#      |a_i-a_j|^2 = 4 (2G-3x_k)(1+x_k)/prod(1+x_l)
#  (e) lemma of the auditor: at a local maximum the farthest point is the vertex opposite to the longest side, the nearest the one
#      opposite to the shortest side; and every "lune" {a_k farthest} contains (saddles, maxima) = (1,0),(1,0),(M-1,M)
#  (f) formula (3.4) of Lemma 1 and Lemma 3 (-2/g_k < T(q_k)) at every critical point in the triangle
# For nearly colliding points double precision is at its limit; the algebraic tests are repeated with 40 and 80 digits in three_check_mp.py.
import sys, numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(69)

def rot(rng):
    q, r = np.linalg.qr(rng.normal(size=(3, 3))); q = q * np.sign(np.diag(r)); return q if np.linalg.det(q) > 0 else -q
def X(x, A):
    c = A @ x; w = 0.5 / (1 - c); return w @ A - (w @ c) * x
def critical(A):
    for attempt in range(6):
        Q = rot(rng); B = A @ Q.T; z = (B[:, 0] + 1j * B[:, 1]) / (1 - B[:, 2])
        e1, e2, e3 = z.sum(), z[0] * z[1] + z[0] * z[2] + z[1] * z[2], z.prod()
        n = np.array([3, -2 * e1, e2]); d = np.array([-e1, 2 * e2, -3 * e3]); E1, E2, E3 = np.conj([e1, e2, e3])
        nn, nd, dd = np.polymul(n, n), np.polymul(n, d), np.polymul(d, d)
        pol = np.polysub(3 * nn - 2 * E1 * nd + E2 * dd, np.polymul([1, 0], -E1 * nn + 2 * E2 * nd - 3 * E3 * dd))
        P = []
        for w in np.roots(pol):
            x = np.array([2 * w.real, 2 * w.imag, abs(w) ** 2 - 1]) / (abs(w) ** 2 + 1) @ Q
            sc = lambda y: (1 / np.maximum(np.linalg.norm(A - y, axis=1), 1e-300)).sum()      # size of the three terms of X
            for _ in range(60):                                   # Newton's method on the sphere
                if np.linalg.norm(A - x, axis=1).min() < 1e-9: break
                F = X(x, A)
                if np.linalg.norm(F) < 1e-15 * sc(x): break
                u = np.cross(x, [1, 0, 0] if abs(x[0]) < 0.8 else [0, 1, 0]); u /= np.linalg.norm(u); v = np.cross(x, u); J = np.zeros((2, 2)); T = np.array([u, v])
                c = A @ x; om = 1 / (1 - c)
                H = np.zeros((2, 2))
                for a, ci, o in zip(A, c, om):
                    y = T @ a; H += 0.5 * (ci * o * np.eye(2) - o * o * np.outer(y, y))
                s = np.linalg.lstsq(H, T @ F, rcond=None)[0]; L = np.linalg.norm(s); s = s * min(1, 0.3 * np.linalg.norm(A - x, axis=1).min() / max(L, 1e-300)); x = x + s @ T; x /= np.linalg.norm(x)
            dm = np.linalg.norm(A - x, axis=1).min()
            if dm > 1e-9 and np.linalg.norm(X(x, A)) < 1e-10 * sc(x) and all(np.linalg.norm(x - y) > 1e-6 * min(dm, 1) for y in P): P.append(x)
        if len(P) in (3, 5): return P
    return P
def end(A, x0):
    ev = lambda t, x: min(np.linalg.norm(A - x, axis=1)) - rad; ev.terminal = True
    D = min(np.linalg.norm(A[i] - A[j]) for i in range(3) for j in range(i)); rad = min(1e-3, 1e-2 * D)
    def f(t, x):
        x = x / np.linalg.norm(x); F = X(x, A); return F / (np.linalg.norm(F) + 1e-300)
    s = solve_ivp(f, (0, 60), x0, method='DOP853', rtol=1e-11, atol=1e-13, events=ev)
    if s.status != 1: return -1
    return int(np.argmin(np.linalg.norm(A - s.y[:, -1], axis=1)))

def test(A, st, name):
    P = critical(A); n = len(P); st['triples'] += 1
    if n not in (3, 5): st['no conclusion'] += 1; return
    side = np.array([np.linalg.norm(A[1] - A[2]), np.linalg.norm(A[0] - A[2]), np.linalg.norm(A[0] - A[1])])     # side[k] is opposite to a_k
    if min(abs(side[0] - side[1]), abs(side[0] - side[2]), abs(side[1] - side[2])) < 1e-12: st['tie']+=1; return
    Ai = np.linalg.inv(A.T); M = S = 0; lune = np.zeros((3, 2), int); edges = []; opp = 0
    for p in P:
        lam = Ai @ p; c = A @ p; g = np.sqrt((1 + c) / (1 - c)); x = g * g; G = x.sum()
        u = A - c[:, None] * p; u = u / np.linalg.norm(u, axis=1)[:, None]; v = g[:, None] * u
        e = u[0]; f = np.cross(p, e); w = (v @ e) + 1j * (v @ f); W = (w ** 2).sum()
        i1 = abs(abs(W) ** 2 - 2 * ((x[0] - x[1]) ** 2 + (x[0] - x[2]) ** 2 + (x[1] - x[2]) ** 2)) / (1 + G * G)
        pr = np.prod(1 + x); i2 = max(abs(side[k] ** 2 - 4 * (2 * G - 3 * x[k]) * (1 + x[k]) / pr) for k in range(3))
        st['id'] = max(st['id'], i1, i2); far = int(np.argmin(g)); near = int(np.argmax(g))
        if abs(W) < 3:
            M += 1; lune[far, 1] += 1; opp += all(lam < 0)
            if far != np.argmax(side) or near != np.argmin(side): st['BAD max order'] += 1
        else:
            S += 1; lune[far, 0] += 1
            if not all(lam > 0): st['BAD saddle position'] += 1
            xi = np.sqrt(W / abs(W)); xi = xi.real * e + xi.imag * f; order = np.argsort(-g)
            h = 1e-6 * min(1, np.linalg.norm(A - p, axis=1).min())
            E = []
            for sg in (1, -1):
                y = p + sg * h * xi; E.append(end(A, y / np.linalg.norm(y)))
            if -1 in E: st['no conclusion'] += 1; return
            st['saddles'] += 1
            if set(E) != {int(order[0]), int(order[1])}: st['BAD endpoints'] += 1; print("   counterexample?", name, A.tolist(), E, g.tolist())
            edges.append(tuple(sorted(E)))
        if all(lam > 0):
            for k in range(3):
                i, j = [m for m in range(3) if m != k]; ek = u[k]; nk = np.cross(p, ek); y = lam[i] * A[i] + lam[j] * A[j]; y /= np.linalg.norm(y)
                r = np.linalg.norm(y - p) / 2; T = -r / np.sqrt(1 - r * r)          # chord formula; arccos(y.p) loses all digits if q_k is within 1e-8 of p
                if not (-2 / g[k] < T < 0): st['BAD Lemma 3'] += 1
                for t in (0.5 * T, 0.95 * T, 0.5 / g[k], 0.95 / g[k]):
                    q = p * (1 - t * t) / (1 + t * t) + ek * 2 * t / (1 + t * t)
                    lhs = nk @ X(q, A); den = np.sum((ek - t * v[i]) ** 2) * np.sum((ek - t * v[j]) ** 2)
                    rhs = 0.5 * (1 + t * t) * (nk @ v[i]) * (x[j] - x[i]) * t * (t + 2 / g[k]) / den
                    st['(3.4)'] = max(st['(3.4)'], abs(lhs - rhs) / (1 + abs(lhs))); st['sign tests'] += 1
                    if lhs * (nk @ A[i]) * (x[j] - x[i]) * t <= 0 and abs(lhs) > 1e-12: st['BAD sign'] += 1
    if S != M + 1 or opp != 1: st['BAD count'] += 1
    big = int(np.argmax(side)); want = np.array([[1, 0]] * 3); want[big] = [M - 1, M]
    if not np.array_equal(lune, want): st['BAD lune'] += 1
    simple = len(set(edges)) == len(edges) and all(a != b for a, b in edges)
    if not simple or len(edges) != M + 1: st['BAD zero graph'] += 1
    st['M=%d' % M] += 1

def uni(): v = rng.normal(size=3); return v / np.linalg.norm(v)
def nrm(a): return a / np.linalg.norm(a)
def families(name):
    if name == 'uniform': return np.array([uni() for _ in range(3)])
    if name == 'near a great circle':
        t = rng.uniform(0, 2 * np.pi, 3); h = 10 ** rng.uniform(-6, -1, 3) * rng.choice([-1, 1], 3); return np.array([nrm([np.cos(a), np.sin(a), b]) for a, b in zip(t, h)]) @ rot(rng)
    if name == 'two points close':
        a, b = uni(), uni(); return np.array([a, b, nrm(b + 10 ** rng.uniform(-4, -1) * rng.normal(size=3))])
    if name == 'three points close':
        a = uni(); e = 10 ** rng.uniform(-3, -0.5); return np.array([nrm(a + e * rng.normal(size=3)) for _ in range(3)])
    if name == 'nearly isosceles':
        th = np.arccos(rng.uniform(-1, 1)); ph = rng.uniform(0.02, np.pi - 0.02); d = 10 ** rng.uniform(-8, -2) * rng.choice([-1, 1])
        return np.array([[0, 0, 1], [np.sin(th), 0, np.cos(th)], [np.sin(th + d) * np.cos(ph), np.sin(th + d) * np.sin(ph), np.cos(th + d)]]) @ rot(rng)
    if name == 'nearly equilateral':
        r = rng.uniform(0.05, 0.999); B = np.array([[r * np.cos(a), r * np.sin(a), np.sqrt(1 - r * r)] for a in (0, 2 * np.pi / 3, 4 * np.pi / 3)]); return np.array([nrm(b + 10 ** rng.uniform(-7, -2) * rng.normal(size=3)) for b in B]) @ rot(rng)
    if name == 'nearly antipodal pair':
        a = uni(); return np.array([a, nrm(-a + 10 ** rng.uniform(-5, -1) * rng.normal(size=3)), uni()])
if __name__ == '__main__':
    num = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    keys = ['triples', 'saddles', 'M=1', 'M=2', 'no conclusion', 'tie', 'id', '(3.4)', 'sign tests', 'BAD endpoints', 'BAD zero graph', 'BAD count', 'BAD lune', 'BAD max order', 'BAD saddle position', 'BAD Lemma 3', 'BAD sign']
    for name, f in (('uniform', 4), ('near a great circle', 1), ('two points close', 1), ('three points close', 1), ('nearly isosceles', 2), ('nearly equilateral', 1), ('nearly antipodal pair', 1)):
        st = {k: 0 for k in keys}
        for _ in range(num * f): test(families(name), st, name)
        print(name + ':', ', '.join('%s %s' % (k, ('%.1e' % st[k]) if k in ('id', '(3.4)') else st[k]) for k in keys if not (k.startswith('BAD') and st[k] == 0) and not (k == 'tie' and st[k] == 0)), '| violations:', sum(st[k] for k in keys if k.startswith('BAD')), flush=True)
