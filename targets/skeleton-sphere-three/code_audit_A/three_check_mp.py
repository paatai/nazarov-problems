# Curated by Paata Ivanisvili
# Hostile audit of N069 for three points: the algebraic tests in 40-digit (or 80-digit) arithmetic (evidence only, no proof), separatrices in double precision.
# A configuration is given by three stereographic coordinates z_i (exact double numbers); everything else is computed from them with 40 digits.
# Tests: number of critical points and Lemma 2; Lemma 1 (sign and formula (3.4)); Lemma 3; identities (1), (2), the order lemma (3) and the
# index count (5) of the audit report, Section 4; Theorem 1 by integration of both descending separatrices of every saddle; zero graph (Theorem 2).
import sys, numpy as np, mpmath as mp
from three_check import families, rot, end
mp.mp.dps = int(sys.argv[2]) if len(sys.argv) > 2 else 40      # digits; the roots cluster if the points nearly collide, then use 80
rng = np.random.default_rng(6902)
dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
lin = lambda *t: [sum(c * v[m] for c, v in t) for m in range(3)]
unit = lambda a: [t / mp.sqrt(dot(a, a)) for t in a]
def sph(w): r = abs(w) ** 2; return [2 * mp.re(w) / (r + 1), 2 * mp.im(w) / (r + 1), (r - 1) / (r + 1)]
def critical_mp(z):
    e1, e2, e3 = z[0] + z[1] + z[2], z[0] * z[1] + z[0] * z[2] + z[1] * z[2], z[0] * z[1] * z[2]
    mul = lambda a, b: [mp.fsum(a[i] * b[k - i] for i in range(len(a)) if 0 <= k - i < len(b)) for k in range(len(a) + len(b) - 1)]
    n = [mp.mpc(3), -2 * e1, e2]; d = [-e1, 2 * e2, -3 * e3]; E1, E2, E3 = mp.conj(e1), mp.conj(e2), mp.conj(e3)
    nn, nd, dd = mul(n, n), mul(n, d), mul(d, d)
    a = [3 * nn[k] - 2 * E1 * nd[k] + E2 * dd[k] for k in range(5)]; b = [-E1 * nn[k] + 2 * E2 * nd[k] - 3 * E3 * dd[k] for k in range(5)]
    pol = [-b[0]] + [a[k] - b[k + 1] for k in range(4)] + [a[4]]
    out = []
    for w in mp.polyroots(pol, maxsteps=400, extraprec=300):
        N = (3 * w - 2 * e1) * w + e2; D = (-e1 * w + 2 * e2) * w - 3 * e3
        if abs(mp.conj(N) - w * mp.conj(D)) < mp.mpf(10) ** (-22 * mp.mp.dps // 40) * (abs(N) + abs(w * D)): out.append(w)
    return out
def test(A, st, name, integrate=True):
    B = A @ rot(rng); z = [mp.mpc(complex((b[0] + 1j * b[1]) / (1 - b[2]))) for b in B]; A = [sph(w) for w in z]; Af = np.array([[float(t) for t in a] for a in A])
    st['triples'] += 1; W0 = critical_mp(z)
    if len(W0) not in (3, 5): st['no conclusion'] += 1; return
    side = [mp.sqrt(sum((A[(k + 1) % 3][m] - A[(k + 2) % 3][m]) ** 2 for m in range(3))) for k in range(3)]
    big, small = side.index(max(side)), side.index(min(side)); M = S = opp = 0; lune = [[0, 0] for _ in range(3)]; edges = []
    det = dot(A[0], cross(A[1], A[2]))
    for w in W0:
        p = sph(w); c = [dot(p, a) for a in A]; x = [(1 + t) / (1 - t) for t in c]; g = [mp.sqrt(t) for t in x]; G = sum(x)
        u = [unit(lin((1, A[k]), (-c[k], p))) for k in range(3)]; v = [[g[k] * t for t in u[k]] for k in range(3)]
        st['equilibrium'] = max(st['equilibrium'], float(mp.norm(lin((1, v[0]), (1, v[1]), (1, v[2]))) / sum(g)))
        lam = [dot(p, cross(A[(k + 1) % 3], A[(k + 2) % 3])) / det for k in range(3)]
        e = u[0]; f = cross(p, e); W = sum(mp.mpc(dot(t, e), dot(t, f)) ** 2 for t in v)
        i2 = abs(abs(W) ** 2 - 2 * ((x[0] - x[1]) ** 2 + (x[0] - x[2]) ** 2 + (x[1] - x[2]) ** 2)) / (1 + G) ** 2; pr = (1 + x[0]) * (1 + x[1]) * (1 + x[2])
        i1 = max(abs(1 - 4 * (2 * G - 3 * x[k]) * (1 + x[k]) / pr / side[k] ** 2) for k in range(3)); st['id'] = max(st['id'], float(i1), float(i2))
        far, near = g.index(min(g)), g.index(max(g))
        if abs(W) < 3:
            M += 1; lune[far][1] += 1; opp += all(t < 0 for t in lam)
            if far != big or near != small: st['BAD order at a maximum'] += 1
        else:
            S += 1; lune[far][0] += 1
            if not all(t > 0 for t in lam): st['BAD saddle position'] += 1
            if integrate:
                xi = mp.sqrt(W / abs(W)); xi = [float(mp.re(xi) * e[m] + mp.im(xi) * f[m]) for m in range(3)]; pf = np.array([float(t) for t in p])
                h = 1e-5 * min(1, np.linalg.norm(Af - pf, axis=1).min()); E = []
                for sg in (1, -1): y = pf + sg * h * np.array(xi); E.append(end(Af, y / np.linalg.norm(y)))
                mid = [k for k in range(3) if k not in (far, near)][0]; st['saddles'] += 1
                if -1 in E: st['integration failed'] += 1
                elif set(E) != {near, mid}: st['BAD endpoints'] += 1; print("  endpoints", E, "expected", near, mid, "for", name, [complex(t) for t in z])
                edges.append(tuple(sorted(E)))
        if all(t > 0 for t in lam):
            for k in range(3):
                i, j = [m for m in range(3) if m != k]; nk = cross(p, u[k]); q = unit(lin((lam[i], A[i]), (lam[j], A[j])))
                r = mp.sqrt(sum((q[m] - p[m]) ** 2 for m in range(3))) / 2; T = -r / mp.sqrt(1 - r * r)
                if not (-2 / g[k] < T < 0): st['BAD Lemma 3'] += 1
                for t in (T / 2, T * mp.mpf('0.99'), 1 / (2 * g[k]), mp.mpf('0.99') / g[k]):
                    X = lin(((1 - t * t) / (1 + t * t), p), (2 * t / (1 + t * t), u[k])); com = [1 / (1 - dot(X, a)) for a in A]
                    lhs = sum(com[m] * dot(nk, A[m]) for m in range(3)) / 2                  # n.X, since n.x = 0
                    di = sum((u[k][m] - t * v[i][m]) ** 2 for m in range(3)); dj = sum((u[k][m] - t * v[j][m]) ** 2 for m in range(3))
                    rhs = (1 + t * t) / 2 * dot(nk, v[i]) * (x[j] - x[i]) * t * (t + 2 / g[k]) / (di * dj); st['sign tests'] += 1
                    st['(3.4)'] = max(st['(3.4)'], float(abs(lhs - rhs) / abs(rhs)))
                    if lhs * dot(nk, A[i]) * (x[j] - x[i]) * t <= 0: st['BAD sign'] += 1
    want = [[1, 0], [1, 0], [1, 0]]; want[big] = [M - 1, M]
    if S != M + 1 or opp != 1: st['BAD count'] += 1
    if lune != want: st['BAD lune'] += 1
    if integrate and (len(set(edges)) != len(edges) or any(a == b for a, b in edges)): st['BAD zero graph'] += 1
    st['M=%d' % M] += 1
if __name__ == '__main__':
    num = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    keys = ['triples', 'saddles', 'M=1', 'M=2', 'no conclusion', 'integration failed', 'equilibrium', 'id', '(3.4)', 'sign tests', 'BAD endpoints', 'BAD zero graph', 'BAD count', 'BAD lune', 'BAD order at a maximum', 'BAD saddle position', 'BAD Lemma 3', 'BAD sign']
    names = ('uniform', 'near a great circle', 'two points close', 'three points close', 'nearly isosceles', 'nearly equilateral', 'nearly antipodal pair')
    for name in names if len(sys.argv) < 4 else [names[int(k)] for k in sys.argv[3]]:
        st = {k: 0 for k in keys}
        for _ in range(num): test(families(name), st, name)
        print(name + ':', ', '.join('%s %s' % (k, ('%.0e' % st[k]) if k in ('id', '(3.4)', 'equilibrium') else st[k]) for k in keys if not (k.startswith('BAD') and st[k] == 0)), '| violations:', sum(st[k] for k in keys if k.startswith('BAD')), flush=True)
