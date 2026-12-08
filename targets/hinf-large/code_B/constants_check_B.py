"""Independent check of sigma_alpha, m_alpha and C = 2 m sqrt(2 sigma) (scipy quadrature of the defining integrals;
no hypergeometric closed form).  Compare with constants_B_out.txt."""
import numpy as np
from scipy.integrate import quad

def consts(a):
    w = lambda t: (1 + t * t) ** (-a)
    m = quad(w, 0, np.inf, limit=400)[0]
    p = lambda x: quad(w, 0, x, limit=200)[0] if x <= 4 else m - quad(w, x, np.inf, limit=200)[0]
    q1 = quad(lambda t: (1 - t) * w(t), 0, 1)[0]
    A1 = 1 / (2 * q1)
    b = lambda x: 2 * m * m / (p(x) ** 2 * x)
    B1 = b(1.0)
    Psi2 = lambda x: 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)
    # substitute x = 1/u^2 on [1, inf) to tame the x^{2a-3} tail
    integ = quad(lambda u: Psi2(u ** -2) * b(u ** -2) * 2 * u ** -3, 0, 1, limit=400)[0]
    sig = (2 ** a - 1) * A1 + (1 - (1 - a) * 2 ** a) * min(A1, B1) + integ
    return m, q1, A1, B1, integ, sig, 2 * m * np.sqrt(2 * sig)

for a in [0.75, 0.84067]:
    m, q1, A1, B1, integ, sig, C = consts(a)
    print(f"alpha={a}: m={m:.6f} q(1)={q1:.6f} A1={A1:.6f} B1={B1:.6f} int={integ:.6f} sigma={sig:.6f} "
          f"s_opt={np.sqrt(2*sig):.6f} C={C:.5f}")
