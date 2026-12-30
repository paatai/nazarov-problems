# Curated by Paata Ivanisvili
"""Checks for the line, A = (4-y^2)^{2k}:
(1) two-sided sum rule: local formula = (1/pi) int A sqrt(4-y^2) log|a| dy + sum F_A(E_j);
(2) scaling: x_j = t^2 (u_+(tj) + (-1)^j u_-(tj)): t^{-(4k+3)} H_A(x) converges, also for potentials with bound states;
(3) homogeneous parts."""
import numpy as np
from line_lib import H_local, H_scatt, Apoly

rng = np.random.default_rng(3)
print("(1) sum rule")
for k in [1, 2]:
    for trial in range(3):
        n = 9
        p = 1 + 0.25 * rng.uniform(-1, 1, n)
        q = 0.5 * rng.uniform(-1, 1, n)
        A = Apoly(k)
        s, I, ev = H_scatt(p, q, A)
        print("  k=%d local %.9f  scattering side %.9f (integral part %.6f, eigenvalues %s)" % (k, H_local(p, q, A), s, I, np.round(ev, 4)))


def bump(x):
    y = np.zeros_like(x)
    i = np.abs(x) < 1
    y[i] = np.exp(1 - 1 / (1 - x[i] ** 2))
    return y


up = lambda x: 3.0 * bump(x / 1.5) * np.cos(2 * x + 0.3)
um = lambda x: -2.0 * bump((x - 0.2) / 1.3) * (1 + x)


def seq(t, s=1.0):
    J = int(1.6 / t) // 2 * 2 + 2
    j = np.arange(-J, J + 2)
    x = s * t ** 2 * (up(t * j) + (-1.0) ** j * um(t * j))
    return 1 + x[0::2] / 2, x[1::2]


print("(2) t^{-(4k+3)} H_A(x^t)")
for k in [1, 2]:
    A = Apoly(k)
    print("  k=%d" % k, ["%.6g" % (H_local(*seq(t), A) / t ** (4 * k + 3)) for t in ([0.2, 0.1, 0.05, 0.025] if k == 1 else [0.2, 0.14, 0.1])])

print("(3) homogeneous parts s=2,... divided by t^{4k+3}")
k = 1
A = Apoly(k)
for t in [0.2, 0.1, 0.05]:
    deg = 7
    ss = np.concatenate([-np.linspace(0.4, 1.6, 4), np.linspace(0.4, 1.6, 4)])[:deg]
    vals = np.array([H_local(*seq(t, si), A) for si in ss])
    V = np.array([[si ** j for j in range(2, deg + 2)] for si in ss])
    co = np.linalg.solve(V, vals)
    print("  t=%.3f" % t, ["%.4f" % (co[j] / t ** (4 * k + 3)) for j in range(4)])
