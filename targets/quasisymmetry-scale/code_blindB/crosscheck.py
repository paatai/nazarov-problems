"""Independent cross-checks of the surrogate evaluator (evidence only).
(1) F_{n,j}(xi) by the truncated series vs mpmath.hyp2f1.
(2) z^j F_{n,j}(xi) vs the closed form j!(n-j)!/(n+j)! P_n^{(j)}(x3) (x1+i x2)^j of Lemma lem:closed, with P_n^{(j)} from mpmath.legenp
    (Ferrers: P_n^j(x) = (-1)^j (1-x^2)^{j/2} P_n^{(j)}(x)).
(3) u at a few points by direct mp summation (no FFT) vs the FFT path of sign_surrogate.py (k=1, n=600, K=3, rho=2.5, c=3.5).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 60
n = 600


def Fnj(xi, j):
    term = mp.mpf(1); s = mp.mpf(1); m = 0
    while True:
        term *= (m - n) * (m + n + 1) * xi / ((m + 1) * (m + 1 + j))
        s += term; m += 1
        if abs(term) < mp.mpf(10) ** (-45) or m >= n:
            return s


worst1 = 0
for j in [0, 1, 2, 5, 40, 200, 343]:
    for th in [mp.mpf("0.001"), mp.mpf("0.003"), mp.mpf(3.9) / n]:
        xi = mp.sin(th / 2) ** 2
        a = Fnj(xi, j); b = mp.hyp2f1(-n, n + 1, 1 + j, xi)
        worst1 = max(worst1, abs(a - b) / max(abs(b), mp.mpf(10) ** -30))
print("(1) max rel. diff series vs hyp2f1:", mp.nstr(worst1, 3))

worst2 = 0
mp.mp.dps = 80
for j in [1, 2, 7, 30]:
    for th in [mp.mpf("0.002"), mp.mpf("0.006")]:
        phi = mp.mpf("0.7")
        z = mp.tan(th / 2) * mp.expj(phi); xi = mp.sin(th / 2) ** 2
        lhs = z**j * Fnj(xi, j)
        x3 = mp.cos(th); x12 = mp.sin(th) * mp.expj(phi)
        Pj = mp.legenp(n, j, x3, type=2) * (-1) ** j / (1 - x3**2) ** (mp.mpf(j) / 2)
        rhs = mp.factorial(j) * mp.factorial(n - j) / mp.factorial(n + j) * Pj * x12**j
        worst2 = max(worst2, abs(lhs - rhs) / abs(rhs))
print("(2) max rel. diff z^j F_{n,j} vs closed form:", mp.nstr(worst2, 3))

# (3) direct summation of u for the surrogate, compared with sign_surrogate's FFT path (re-implemented here directly)
mp.mp.dps = 60
K = mp.mpf(3); rho = mp.mpf("2.5"); c = mp.mpf("3.5"); k = 1
Rc = mp.mpf(3); M = 2048
samples = [mp.erf(-1j * K * mp.sinh(Rc * mp.expjpi(mp.mpf(2 * m) / M) / 2)) for m in range(M)]
N = 343
rot = [mp.expjpi(-mp.mpf(2 * m) / M) for m in range(M)]
cur = list(samples); sig = []
for j in range(N + 1):
    sig.append(mp.fsum(cur) / M / Rc**j)
    cur = [a * b for a, b in zip(cur, rot)]
r = c / n; eps = mp.tan(r / 2)
for (yy, phi) in [(mp.mpf("3.4"), mp.mpf("1.9")), (mp.mpf("1.0"), mp.mpf("1.2")), (mp.mpf("3.0"), mp.mpf("0.3")), (mp.mpf("2.0"), mp.mpf("0.05"))]:
    th = yy / n
    z = mp.tan(th / 2) * mp.expj(phi); xi = mp.sin(th / 2) ** 2
    u = 2 * mp.re(mp.fsum(1j * sig[j] * (rho / eps) ** j * z ** (j + 1) * Fnj(xi, j + 1) for j in range(N + 1)))
    zeta = rho * z / eps
    bg = -2 * Fnj(xi, 1) * abs(mp.im(z))
    print(f"(3) n*theta={float(yy)}, phi={float(phi)}: zeta={complex(zeta):.3f}, |Im zeta|>pi/2: {abs(float(mp.im(zeta)))>np.pi/2};"
          f"  u*rho/eps = {float(u*rho/eps):+.6e}, background*rho/eps = {float(bg*rho/eps):+.6e}")
