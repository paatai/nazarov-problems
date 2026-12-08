"""Independent cross-checks of the surrogate evaluator (evidence only).
(1) F_{n,j}(xi) by the truncated series vs mpmath.hyp2f1.
(2) z^j F_{n,j}(xi) vs the closed form j!(n-j)!/(n+j)! P_n^{(j)}(x3) (x1+i x2)^j of Lemma lem:closed, with P_n^{(j)} from mpmath.legenp
    (Ferrers: P_n^j(x) = (-1)^j (1-x^2)^{j/2} P_n^{(j)}(x)).
(3) u at a few points by direct mp summation (no FFT), with the background (k=1, n=600, K=3, rho=2.5, c=3.5).
(4) the FFT summation used in sign_surrogate.py (hi/lo split) vs direct mp summation, on one grid circle at several angles.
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

# (3) direct summation of u for the surrogate at single points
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

# (4) grid circle i=33 of the 36x720 grid of sign_surrogate.py: FFT path (same code) vs direct summation
NR, NPHI = 36, 720
i = 33
th = (i + mp.mpf("0.5")) / NR * r
zabs = mp.tan(th / 2); xi = mp.sin(th / 2) ** 2
F = [Fnj(xi, j) for j in range(N + k + 1)]
b = [1j * sig[j] * (rho / eps) ** j * zabs ** (j + k) * F[j + k] for j in range(N + 1)]
bins = [mp.mpc(0)] * NPHI
for j, bj in enumerate(b):
    bins[(j + k) % NPHI] += bj
hi = np.array([complex(x) for x in bins]); lo = np.array([complex(x - complex(x)) for x in bins])
u_fft = 2 * ((np.fft.ifft(hi) + np.fft.ifft(lo)) * NPHI).real
worst4 = 0.0; scale = float(rho / eps)
for jphi in [0, 37, 180, 251, 400, 613]:
    phi = 2 * mp.pi * jphi / NPHI
    u_dir = 2 * mp.re(mp.fsum(b[j] * mp.expj((j + k) * phi) for j in range(N + 1)))
    d = abs(u_fft[jphi] - float(u_dir)) * scale
    worst4 = max(worst4, d)
    print(f"(4) n*theta={float(n*th):.4f}, phi={float(phi):.4f}: FFT u*rho/eps = {u_fft[jphi]*scale:+.10e}, direct = {float(u_dir)*scale:+.10e}")
print("(4) max |FFT - direct| * rho/eps on the circle:", f"{worst4:.2e}")

# (5) same for k=2 (n=1000, K=2, rho=3.5, c=5.1), on the outer grid circle i=35 through the extremal off-strip point (phi index 92)
n = 1000; k = 2; K = mp.mpf(2); rho = mp.mpf("3.5"); c = mp.mpf("5.1"); N = 496
Rc = mp.mpf(4); M = 2048
samples = [mp.erf(-1j * K * mp.sinh(Rc * mp.expjpi(mp.mpf(2 * m) / M) / 2)) * mp.erf(-1j * K * mp.sinh(1j * Rc * mp.expjpi(mp.mpf(2 * m) / M) / 2))
           for m in range(M)]
cur = list(samples); sig = []
for j in range(N + 1):
    sig.append(mp.fsum(cur) / M / Rc**j)
    cur = [a * b_ for a, b_ in zip(cur, rot)]
r = c / n; eps = mp.tan(r / 2); i = 35
th = (i + mp.mpf("0.5")) / NR * r
zabs = mp.tan(th / 2); xi = mp.sin(th / 2) ** 2
F = [Fnj(xi, j) for j in range(N + k + 1)]
b = [1j * sig[j] * (rho / eps) ** j * zabs ** (j + k) * F[j + k] for j in range(N + 1)]
bins = [mp.mpc(0)] * NPHI
for j, bj in enumerate(b):
    bins[(j + k) % NPHI] += bj
hi = np.array([complex(x) for x in bins]); lo = np.array([complex(x - complex(x)) for x in bins])
u_fft = 2 * ((np.fft.ifft(hi) + np.fft.ifft(lo)) * NPHI).real
worst5 = 0.0; scale = float(rho / eps)
for jphi in [92, 180, 270, 450, 631]:
    phi = 2 * mp.pi * jphi / NPHI
    u_dir = 2 * mp.re(mp.fsum(b[j] * mp.expj((j + k) * phi) for j in range(N + 1)))
    worst5 = max(worst5, abs(u_fft[jphi] - float(u_dir)) * scale)
    print(f"(5) k=2 n*theta={float(n*th):.4f}, phi={float(phi):.4f}: FFT u*rho/eps = {u_fft[jphi]*scale:+.10e}, direct = {float(u_dir)*scale:+.10e}")
print("(5) max |FFT - direct| * rho/eps:", f"{worst5:.2e}")
