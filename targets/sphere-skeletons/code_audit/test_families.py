"""Check the explicit configurations of Thm 5 and Sec. 5 of constructor_A with the independent classifier."""
import numpy as np
from crit import istereo, shess, sgrad
from skel import classify

def chart(zs, include_inf=False):
    pts = [istereo(z) for z in zs]
    if include_inf:
        pts.append(np.array([0, 0, 1.0]))
    return np.array(pts)

def platonic(name):
    phi = (1 + 5 ** 0.5) / 2
    if name == 'tetra':
        v = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
    elif name == 'octa':
        v = np.vstack([np.eye(3), -np.eye(3)])
    elif name == 'cube':
        v = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
    elif name == 'icosa':
        v = []
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                v += [[0, s1, s2 * phi], [s1, s2 * phi, 0], [s2 * phi, 0, s1]]
        v = np.array(v, float)
    elif name == 'dodeca':
        v = [[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                v += [[0, s1 / phi, s2 * phi], [s1 / phi, s2 * phi, 0], [s2 * phi, 0, s1 / phi]]
        v = np.array(v, float)
    return v / np.linalg.norm(v, axis=1)[:, None]

def show(label, info, expect=None):
    keys = ['M', 'S', 'maxdeg', 'facedeg', 'loops_K', 'loops_G', 'multi_G', 'consistent', 'flags']
    s = {k: info.get(k) for k in keys}
    ok = ''
    if expect is not None:
        ok = 'OK' if all(info.get(k) == v for k, v in expect.items()) else 'MISMATCH'
    print(label, s, ok, flush=True)
    return info

if __name__ == "__main__":
    rng = np.random.default_rng(11)
    show('N=1', classify(np.array([[0, 0, 1.0]])), dict(M=1, S=0))
    v = rng.standard_normal((2, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    show('N=2', classify(v), dict(M=1, S=1, maxdeg=[2], facedeg=[1, 1], loops_K=1))
    for t in [0.3, 0.6, 0.8, 0.83, 1.0, 1.5]:
        th = t * t < 2 / 3
        exp = dict(M=2, S=3, maxdeg=[3, 3], facedeg=[2, 2, 2]) if th else dict(M=1, S=2, maxdeg=[4], facedeg=[1, 1, 2])
        show('N=3 {t,-t,inf} t=%.2f (%s)' % (t, 'theta' if th else 'fig8'), classify(chart([t, -t], True)), exp)
    for N in [3, 4, 5, 7]:
        for r in [0.5, 1.0, 2.0]:
            zs = r * np.exp(2j * np.pi * np.arange(N) / N)
            show('dipole N=%d r=%.1f' % (N, r), classify(chart(zs)), dict(M=2, S=N, maxdeg=[N, N], facedeg=[2] * N))
    for N, r in [(3, 0.9), (4, 1.0), (5, 1.2), (6, 1.3)]:
        m = N - 1
        thr = 2 * (m - 2) ** ((m - 2) / 2) if m > 2 else 2.0
        assert N * r ** m > thr
        zs = r * np.exp(2j * np.pi * np.arange(m) / m)
        show('petals N=%d r=%.1f' % (N, r), classify(chart(zs, True)),
             dict(M=1, S=m, maxdeg=[2 * m], facedeg=sorted([1] * m + [m])))
    for N, r in [(4, 0.7071), (5, 0.8), (6, 0.9)]:
        m = N - 1
        zs = r * np.exp(2j * np.pi * np.arange(m) / m)
        show('pyramid below threshold (wheel?) N=%d r=%.3f' % (N, r), classify(chart(zs, True)))
    for N in [3, 4, 5, 6]:
        b = np.sort(rng.uniform(-1, 1.5, N))
        if abs(b.sum()) < 0.1:
            b[-1] += 0.3
        show('nested chain N=%d' % N, classify(chart(0.02 * b)),
             dict(M=1, S=N - 1, maxdeg=[2 * (N - 1)], facedeg=sorted([1, 1] + [2] * (N - 2))))
    exps = dict(tetra=dict(M=4, S=6, maxdeg=[3] * 4, facedeg=[3] * 4),
                octa=dict(M=8, S=12, maxdeg=[3] * 8, facedeg=[4] * 6),
                icosa=dict(M=20, S=30, maxdeg=[3] * 20, facedeg=[5] * 12),
                cube=dict(M=6, S=12, maxdeg=[4] * 6, facedeg=[3] * 8),
                dodeca=dict(M=12, S=30, maxdeg=[5] * 12, facedeg=[3] * 20))
    for name in ['tetra', 'octa', 'icosa', 'cube', 'dodeca']:
        a = platonic(name)
        Q, _ = np.linalg.qr(rng.standard_normal((3, 3)))
        show(name, classify(a @ Q.T, ngrid=8000), exps[name])
    # Hessian eigenvalues at edge midpoints (Sec. 5.2 step (3))
    for name, ij in [('tetra', (0, 1)), ('octa', (0, 1)), ('icosa', None)]:
        a = platonic(name)
        if ij is not None:
            i, j = ij
        if name == 'icosa':
            x0 = np.array([0, 0, 1.0])
        else:
            x0 = (a[i] + a[j]); x0 /= np.linalg.norm(x0)
        H, _ = shess(x0, a)
        print('edge-midpoint Hessian', name, np.linalg.eigvalsh(H), '|grad|=%.1e' % np.linalg.norm(sgrad(x0, a)))
