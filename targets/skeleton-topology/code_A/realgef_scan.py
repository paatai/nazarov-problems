"""Real GEF f = sum xi_k z^k / sqrt(k!), xi_k iid real N(0,1).  For every real critical point x of U with w(x) > 1
(saddle whose descending directions are vertical), trace the upper descending separatrix; by conjugation symmetry the
saddle is a loop saddle iff it ends at a REAL zero.  Vectorised fixed-step RK4 in arclength.  Evidence only.

usage: python3 realgef_scan.py seed nsamples [X1=4.0] [RESC=6.0]"""
import numpy as np, sys
from math import lgamma

K = 110


def coeffs(rng, n):
    xi = rng.standard_normal((n, K))
    sc = np.exp(-0.5 * np.array([lgamma(k + 1) for k in range(K)]))
    return xi * sc


def fff(C, idx, z):
    """f, f', f'' at points z (1-d complex array), coefficient rows C[idx]."""
    f = np.zeros_like(z); f1 = np.zeros_like(z); f2 = np.zeros_like(z)
    for k in range(K - 1, -1, -1):
        f2 = f2 * z + 2 * f1
        f1 = f1 * z + f
        f = f * z + C[idx, k]
    return f, f1, f2


def real_crit(C, X1, dx=0.004):
    n = C.shape[0]
    xs = np.arange(-X1, X1 + dx, dx)
    out = []
    for i in range(n):
        idx = np.full(xs.size, i)
        f, f1, f2 = fff(C, idx, xs.astype(complex))
        f = f.real; f1 = f1.real
        G = f1 / f - xs
        sc = np.where((np.sign(G[:-1]) != np.sign(G[1:])) & (np.sign(f[:-1]) == np.sign(f[1:])))[0]
        for j in sc:
            x = 0.5 * (xs[j] + xs[j + 1])
            for _ in range(30):
                a, b, c = fff(C, np.array([i]), np.array([complex(x)]))
                a = a.real[0]; b = b.real[0]; c = c.real[0]
                L = b / a; w = c / a - L * L
                step = (L - x) / (w - 1.0)
                x -= step
                if abs(step) < 1e-14:
                    break
            out.append((i, x, w))
    return out


def trace(C, starts, idx, h=0.004, nmax=4000, rcap=0.02, resc=6.0):
    z = starts.astype(complex).copy()
    alive = np.ones(z.size, bool); status = np.zeros(z.size, int)  # 0 running, 1 near zero, 2 escaped, 3 stalled
    def field(zz, ii):
        f, f1, _ = fff(C, ii, zz)
        L = f1 / f
        X = zz - np.conj(L)
        return X / np.abs(X), np.abs(L)
    for it in range(nmax):
        a = np.where(alive)[0]
        if a.size == 0:
            break
        zz = z[a]; ii = idx[a]
        k1, aL = field(zz, ii)
        k2, _ = field(zz + 0.5 * h * k1, ii)
        k3, _ = field(zz + 0.5 * h * k2, ii)
        k4, _ = field(zz + h * k3, ii)
        z[a] = zz + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        near = aL > 1.0 / rcap
        esc = np.abs(z[a]) > resc
        status[a[near]] = 1; status[a[esc & ~near]] = 2
        alive[a[near | esc]] = False
    status[alive] = 3
    return z, status


def newton_zero(C, i, z0):
    z = complex(z0)
    for _ in range(50):
        f, f1, _ = fff(C, np.array([i]), np.array([z]))
        st = f[0] / f1[0]; z -= st
        if abs(st) < 1e-14:
            break
    return z


if __name__ == "__main__":
    seed = int(sys.argv[1]); n = int(sys.argv[2])
    X1 = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
    RESC = float(sys.argv[4]) if len(sys.argv) > 4 else 6.0
    rng = np.random.default_rng(seed)
    C = coeffs(rng, n)
    cr = real_crit(C, X1)
    V = [(i, x, w) for (i, x, w) in cr if w > 1]
    nmax_ = sum(1 for (i, x, w) in cr if abs(w) < 1); nh = sum(1 for (i, x, w) in cr if w < -1)
    print("samples %d  real crit %d  (max %d, saddle_h %d, saddle_v %d)" % (n, len(cr), nmax_, nh, len(V)), flush=True)
    idx = np.array([v[0] for v in V]); st = np.array([complex(v[1], 1e-7) for v in V])
    z, status = trace(C, st, idx, resc=RESC)
    nreal = 0; nnon = 0
    for k, (i, x, w) in enumerate(V):
        if status[k] != 1:
            continue
        a = newton_zero(C, i, z[k])
        if abs(a.imag) < 1e-7:
            nreal += 1
            print("LOOP? sample %d saddle %.6f w=%.4f -> real zero %.6f%+.2ei" % (i, x, w, a.real, a.imag), flush=True)
        else:
            nnon += 1
    print("upper separatrices: to real zero %d, to non-real zero %d, escaped %d, stalled %d" % (
        nreal, nnon, int(np.sum(status == 2)), int(np.sum(status == 3))))
