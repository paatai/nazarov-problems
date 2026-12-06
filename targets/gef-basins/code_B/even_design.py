"""Even real design g = (z^2-a^2)(z^2+b^2) exp(h(z^2)),  h(w) = h1 w + h2 w^2 + h3 w^3.

On the imaginary axis (t = y^2 < b^2):  dU/dy = y * phi(t),
   phi(t) = 2/(t+a^2) - 2/(b^2-t) - 1 + c(t),   c(t) = -2 h'(-t) = c0 + c1 t + c2 t^2.
We prescribe roots t1<t2<t3 of phi (=> max p1, saddle s, max p3 on the axis) and solve for c.
Exploration only.
"""
import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2


def design(a, b, t1, t2, t3):
    phi0 = lambda t: 2 / (t + a * a) - 2 / (b * b - t) - 1
    A = np.array([[1, t, t * t] for t in (t1, t2, t3)])
    rhs = -np.array([phi0(t) for t in (t1, t2, t3)])
    c0, c1, c2 = np.linalg.solve(A, rhs)
    h1, h2, h3 = -c0 / 2, c1 / 4, -c2 / 6
    qc = [-(a * b) ** 2, 0, b * b - a * a, 0, 1]
    pc = [0, 0, h1, 0, h2, 0, h3]
    phi = lambda t: phi0(t) + c0 + c1 * t + c2 * t * t
    return QexpPField(qc, pc), (h1, h2, h3), phi


def analyse(F, zer, B=3.0, verbose=True, h=0.04):
    crit, Lp = crit_points(F, B, h=h)
    sad = np.abs(Lp) > 1
    res = []
    for s, w in zip(crit[sad], Lp[sad]):
        al = np.angle(w)
        asc = np.exp(-0.5j * al)
        desc = 1j * asc
        st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
        end, fin = trace_all2(F, st, -1, zer, crit, ds=0.003, nmax=40000, rz=0.01, rc=0.003, box=B + 3)
        res.append((s, w, end))
        if verbose:
            print("  saddle %-22s |w|=%7.3f U=%8.4f -> %s" % (np.round(s, 4), abs(w), F.U(np.array([s]))[0],
                  [("z", np.round(zer[e[1]], 3)) if e[0] == "z" else e for e in end]))
    if verbose:
        for s, w in zip(crit[~sad], Lp[~sad]):
            print("  max    %-22s |w|=%7.3f U=%8.4f" % (np.round(s, 4), abs(w), F.U(np.array([s]))[0]))
    return crit, Lp, res


if __name__ == "__main__":
    a, b, t1, t2, t3 = [float(x) for x in sys.argv[1:6]]
    F, hs, phi = design(a, b, t1, t2, t3)
    ts = np.linspace(1e-4, b * b - 1e-3, 20000)
    ph = phi(ts)
    roots = ts[:-1][np.sign(ph[:-1]) != np.sign(ph[1:])]
    print("h =", np.round(hs, 5), " axis roots y =", np.round(np.sqrt(roots), 4), " phi(0+) =", round(phi(1e-6), 4))
    zer = np.array([a, -a, 1j * b, -1j * b], dtype=complex)
    analyse(F, zer)
