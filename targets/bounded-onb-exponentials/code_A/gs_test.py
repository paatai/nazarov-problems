"""Numerical evidence (constructor_A §7): sup over I = [0,1] of the frequency-ordered Gram-Schmidt
orthonormalisation of e^{i xi_j x} (and of the Loewdin basis G^{-1/2}) in L^2(w) for fixed weights w on 3I = [-1,2].

Weights:  'leb'  w = 1_{[-1,2]}           hat(t) = (e^{2it} - e^{-it})/(it)
          'semi' w = (8/(9 pi)) sqrt(9/4 - (x-1/2)^2) on [-1,2]  hat(t) = e^{it/2} 2 J_1(3t/2)/(3t/2)
Here hat(t) = int e^{itx} w(x) dx and G_{jk} = <e_k, e_j>_w = hat(xi_k - xi_j).
High precision (mpmath) because clustered frequencies give exponentially ill-conditioned Gram matrices.
Usage: python3 gs_test.py [dps]
"""
import sys
import random
import mpmath as mp

DPS = int(sys.argv[1]) if len(sys.argv) > 1 else 120
mp.mp.dps = DPS


def hat(t, kind):
    t = mp.mpf(t)
    if kind == 'leb':
        if abs(t) < mp.mpf(10) ** (-DPS // 2):
            return mp.mpf(3)
        return (mp.expj(2 * t) - mp.expj(-t)) / (1j * t)
    if kind == 'semi':
        if abs(t) < mp.mpf(10) ** (-DPS // 2):
            return mp.mpf(1)
        u = 3 * t / 2
        return mp.expj(t / 2) * 2 * mp.besselj(1, u) / u
    raise ValueError(kind)


def onb_sup(xis, kind, ngrid=241):
    n = len(xis)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            G[j, k] = hat(xis[k] - xis[j], kind)
    L = mp.cholesky(G)               # G = L L^*
    A = mp.inverse(L).H              # u_m = sum_j A[j,m] e_j, A upper triangular
    xs = [mp.mpf(i) / (ngrid - 1) for i in range(ngrid)]
    E = mp.matrix(ngrid, n)
    for i, x in enumerate(xs):
        for j in range(n):
            E[i, j] = mp.expj(xis[j] * x)
    U = E * A
    gs = max(abs(U[i, m]) for i in range(ngrid) for m in range(n))
    # Loewdin basis G^{-1/2}
    ev, Q = mp.eighe(G)
    Dm = mp.diag([1 / mp.sqrt(e) for e in ev])
    B = Q * Dm * Q.H
    U2 = E * B
    lo = max(abs(U2[i, m]) for i in range(ngrid) for m in range(n))
    cond = max(ev) / min(ev)
    return gs, lo, cond


def configs():
    random.seed(1)
    out = []
    for N in [10, 20, 30]:
        for d in [0.05, 0.3, 1.0, 2.0, 3.0]:
            out.append((f"AP N={N} step={d}", [mp.mpf(d) * j for j in range(N)]))
    for N in [20, 30]:
        out.append((f"two clusters N={N} eps=0.05 gap=5", [mp.mpf('0.05') * j for j in range(N // 2)]
                    + [5 + mp.mpf('0.05') * j for j in range(N // 2)]))
        out.append((f"two clusters N={N} eps=0.05 gap=N", [mp.mpf('0.05') * j for j in range(N // 2)]
                    + [N + mp.mpf('0.05') * j for j in range(N // 2)]))
        out.append((f"cluster+separated N={N}", [mp.mpf('0.05') * j for j in range(N // 2)]
                    + [3 + 4 * j for j in range(N // 2)]))
        out.append((f"geometric 1.3^j N={N}", [mp.mpf('1.3') ** j for j in range(N)]))
        out.append((f"squares j^2/10 N={N}", [mp.mpf(j * j) / 10 for j in range(N)]))
        for scale in [0.2, 1.0, 5.0]:
            xs = sorted(mp.mpf(random.random()) * scale * N for _ in range(N))
            out.append((f"random uniform N={N} width={scale}N", xs))
        # hierarchical (Cantor-like) clusters
        pts = [mp.mpf(0)]
        s = mp.mpf(N)
        while len(pts) < N:
            pts = pts + [p + s for p in pts]
            s = s / 4
        out.append((f"Cantor-like N={len(pts)}", sorted(pts)))
    return out


if __name__ == "__main__":
    print(f"dps={DPS}")
    for name, xis in configs():
        row = [name]
        for kind in ['leb', 'semi']:
            try:
                gs, lo, cond = onb_sup(xis, kind)
                row.append(f"{kind}: GS={float(gs):.3f} Loewdin={float(lo):.3f} cond={float(cond):.1e}")
            except Exception as ex:  # noqa
                row.append(f"{kind}: failed {ex}")
        print(" | ".join(row), flush=True)
