"""Even real design with controllable bump size:
    g = (z^2-a^2)(z^2+b^2) exp(H(z^2)),  H(w) = h1 w + h2 w^2 + h3 w^3 + h4 w^4.
On the imaginary axis dU/dy = y*phi(y^2),  phi(t) = 2/(t+a^2) - 2/(b^2-t) - 1 + c(t),
c(t) = -2 H'(-t) = c0 + c1 t + c2 t^2 + c3 t^3.
Prescribe phi(0) = sig (>0: origin is a saddle with vertical ascending direction) and roots t1<t2<t3.
Exploration only.
"""
import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2


def design(a, b, sig, t1, t2, t3):
    phi0 = lambda t: 2 / (t + a * a) - 2 / (b * b - t) - 1
    pts = [0.0, t1, t2, t3]
    rhs = np.array([sig - phi0(0.0)] + [-phi0(t) for t in (t1, t2, t3)])
    A = np.array([[1, t, t * t, t ** 3] for t in pts])
    c = np.linalg.solve(A, rhs)
    # c(t) = -2(h1 - 2h2 t + 3h3 t^2 - 4h4 t^3)
    h1, h2, h3, h4 = -c[0] / 2, c[1] / 4, -c[2] / 6, c[3] / 8
    qc = [-(a * b) ** 2, 0, b * b - a * a, 0, 1]
    pc = [0, 0, h1, 0, h2, 0, h3, 0, h4]
    phi = lambda t: phi0(t) + c[0] + c[1] * t + c[2] * t * t + c[3] * t ** 3
    return QexpPField(qc, pc), (h1, h2, h3, h4), phi


def run(a, b, sig, t1, t2, t3, B=2.5, verbose=False):
    F, hs, phi = design(a, b, sig, t1, t2, t3)
    zer = np.array([a, -a, 1j * b, -1j * b], dtype=complex)
    crit, Lp = crit_points(F, B, h=0.04)
    sad = np.abs(Lp) > 1
    # saddle on positive imaginary axis at y2
    y2 = np.sqrt(t2)
    i = int(np.argmin(np.abs(crit - 1j * y2)))
    s, w = crit[i], Lp[i]
    al = np.angle(w)
    desc = 1j * np.exp(-0.5j * al)
    st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
    end, fin = trace_all2(F, st, -1, zer, crit, ds=0.003, nmax=40000, rz=0.01, rc=0.003, box=B + 3)
    ok = sorted([e[1] for e in end if e[0] == "z"]) == [0, 1]
    U = lambda z: F.U(np.array([z]))[0]
    j1 = int(np.argmin(np.abs(crit - 1j * np.sqrt(t1))))
    j0 = int(np.argmin(np.abs(crit)))
    info = dict(h=np.round(hs, 4), s=s, ws=abs(w), wp1=abs(Lp[j1]), w0=abs(Lp[j0]),
                dU_p1_s=U(crit[j1]) - U(s), dU_p1_0=U(crit[j1]) - U(crit[j0]), ends=end, ok=ok,
                ncrit=len(crit), nsad=int(sad.sum()))
    if verbose:
        for k in range(len(crit)):
            print("   ", "sad" if sad[k] else "max", np.round(crit[k], 4), round(abs(Lp[k]), 4), round(U(crit[k]), 5))
    return info


if __name__ == "__main__":
    a, b = 1.0, 2.0
    for sig in [0.05, 0.1, 0.2, 0.4]:
        for (t1, t2, t3) in [(0.02, 0.06, 0.3), (0.03, 0.1, 0.4), (0.05, 0.15, 0.5), (0.1, 0.25, 0.8)]:
            try:
                inf = run(a, b, sig, t1, t2, t3)
            except Exception as e:
                print(sig, t1, t2, t3, "ERR", e)
                continue
            print("sig=%.2f t=(%.2f,%.2f,%.2f) ok=%s |w_s|=%.3f |w_p1|=%.3f |w_0|=%.3f dU(p1-s)=%.2e dU(p1-0)=%.2e h=%s ends=%s nsad=%d" %
                  (sig, t1, t2, t3, inf["ok"], inf["ws"], inf["wp1"], inf["w0"], inf["dU_p1_s"], inf["dU_p1_0"], inf["h"],
                   inf["ends"], inf["nsad"]), flush=True)
