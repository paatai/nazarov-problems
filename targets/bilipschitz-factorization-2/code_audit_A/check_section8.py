"""Curated by Paata Ivanisvili

Numerical checks for Sections 6 and 8 of constructor_A.md.

A. The boundary relation p * F(h) = F_1 + i n with n = n_0 + kappa Re(conj(l) G) is solved
   (nonlinear Riemann-Hilbert problem, h' = p, mean p = 1) and log p is compared with
   kappa Re(c_2 G), the main term of Section 8.6.
B. Lemma 5: |B(K_2, Khat) - <K_1 Khat>| against sqrt(E) for three layers and several densities p.
C. Lemma 3: sup 2y|(b^N)'| for a composed structure, both parts with sup 2y|b'| = 0.49.
"""
import numpy as np
from scipy.interpolate import CubicSpline

rng = np.random.default_rng(3)


def conj_re(Y):
    """imaginary part -> real part of a holomorphic function (positive frequencies), mean 0"""
    k = np.fft.fftfreq(len(Y), 1/len(Y))
    return np.fft.ifft(1j*np.sign(k)*np.fft.fft(Y)).real


def periodic_spline(x, f):
    return CubicSpline(np.append(x, x[0] + 2*np.pi), np.append(f, f[0]), bc_type='periodic')


print("A. nonlinear problem against the first-order formula")
M = 2**12
x = 2*np.pi*np.arange(M)/M
G = np.exp(1j*x) + 0.6*np.exp(1j*(2*x + 1)) - 0.5j*np.exp(5j*x)
for trial in range(3):
    F0 = np.exp(1j*rng.uniform(-1.2, 1.2))
    n0 = rng.uniform(0.2, 1.0)
    ell = F0*(n0 + 1j*rng.uniform(-1, 1))
    bF0 = F0 + 1j*n0
    r = 1/bF0
    c2 = -1j*np.conj(ell)*np.conj(r)
    line = []
    for kap in (0.04, 0.02, 0.01):
        bF = F0 + kap*G + 1j*(n0 + kap*(np.conj(ell)*G).real)
        A, B = np.angle(bF), np.log(np.abs(bF))
        p = np.ones(M)
        for _ in range(60):
            eta = np.fft.fft(p - p.mean())
            k = np.fft.fftfreq(M, 1/M); k[0] = 1
            e = eta/(1j*k); e[0] = 0
            h = x + np.fft.ifft(e).real
            h = h - h[0]
            hs = np.append(h, 2*np.pi)
            Ainv = CubicSpline(hs, np.append(A, A[0]))(x)          # arg of F on the second line
            X = periodic_spline(x, conj_re(Ainv))(h)
            pn = np.exp(B - X)
            p = pn/pn.mean()
        dev = np.log(p) - kap*(c2*G).real
        main = (p*((c2/abs(c2))*G).real).mean()/(kap*abs(c2)*(np.abs(G)**2).mean()/2)
        line.append((np.abs(np.log(p)).max()/kap, np.abs(dev).max()/kap**2, main))
    print("  F0=%.2f%+.2fi n0=%.2f |c2|=%.2f:" % (F0.real, F0.imag, n0, abs(c2)),
          " ".join("sup|log p|/k=%.3f sup|dev|/k^2=%.2f <p Khat>/main=%.4f;" % t for t in line))

print("B. Lemma 5, three layers, a = 1/2")
M = 2**17
x = 2*np.pi*np.arange(M)/M
a = 0.5
Ns = [8, 8*32, 8*32*32]
S, mu, H = [], np.ones(M), np.ones(M, complex)
S.append(np.exp(-H))
for N in Ns:
    H = H + a*np.exp(1j*N*x)*mu
    mu = mu*(1 + a*np.cos(N*x))
    S.append(np.exp(-H))
G = S[-1] - np.exp(-1)
c3, ch = 0.8 - 0.5j, np.exp(0.7j)
K1, K2, Kh = (c3*G).real, (c3*G).imag, (ch*G).real
base = (K1*Kh).mean()
print("  <K1 Khat> = %.4f, mean|G|^2 = %.4f" % (base, (np.abs(G)**2).mean()))


def Bform(p):
    p = p/p.mean()
    h = np.concatenate([[0], np.cumsum(0.5*(p + np.roll(p, -1)))])*2*np.pi/M
    h = h*2*np.pi/h[-1]
    ff = CubicSpline(h, np.append(K2, K2[0]))(x)
    gg = CubicSpline(h, np.append(Kh, Kh[0]))(x)
    E = (p*np.log(p)).mean()
    return (conj_re(ff)*gg).mean(), E


tests = {"exp(e*Khat)": Kh, "exp(e*cos 3x)": np.cos(3*x), "exp(e*cos(1.5 N_2 x))": np.cos(1.5*Ns[1]*x),
         "exp(e*cos(N_2 x/2))": np.cos(Ns[1]*x/2), "exp(e*cos(1.01 N_3 x))": np.cos(round(1.01*Ns[2])*x),
         "exp(e*cos(2 N_3 x+1))": np.cos(2*Ns[2]*x + 1), "exp(e*sum cos(2 N_k x+1))": sum(np.cos(2*N*x + 1) for N in Ns),
         "exp(e*all three)": np.cos(3*x) + np.cos(1.5*Ns[1]*x) + np.cos(round(1.01*Ns[2])*x)}
print("  p = 1: B - <K1 Khat> = %.1e" % (Bform(np.ones(M))[0] - base))
for name, T in tests.items():
    out = []
    for e in (0.1, 0.4, 1.0):
        b, E = Bform(np.exp(e*T))
        out.append("e=%.1f: |diff|/sqrt(E) = %.3f" % (e, abs(b - base)/np.sqrt(E)))
    print("  %-26s" % name, "  ".join(out))

print("C. composed structure")
M = 2**11
x = 2*np.pi*np.arange(M)/M
al = 0.49*np.e/2


def bump(t):
    t = np.clip(t, 0, 1)
    f = lambda s: np.where(s > 0, np.exp(-1/np.maximum(s, 1e-12)), 0)
    return f(t)/(f(t) + f(1 - t))


xi = []
for (l, r) in ((0.5, 2.6), (3.0, 5.6)):
    w = 0.15
    xi.append(1 - bump((x - l)/w)*bump((r - x)/w))
k = np.fft.fftfreq(M, 1/M)
co = []
for X in xi:
    c = np.fft.fft(X)/M
    c = np.where(k > 0, 2*c, np.where(k == 0, c, 0))
    co.append(c)
for N in (2**4, 2**7, 2**10, 2**14, 2**20):
    best = 0
    for y in np.concatenate([np.geomspace(1e-3/N, 20/N, 120), np.geomspace(20/N, 10, 120)]):
        z = x + 1j*y
        d = 1j*al*np.exp(1j*z)
        for c in co:
            ph = np.exp(-np.maximum(k, 0)*y)
            T = np.fft.ifft(c*ph)*M
            dT = np.fft.ifft(1j*k*c*ph)*M
            tau, dtau = np.log(N)*T, np.log(N)*dT
            d = d + 1j*al*np.exp(1j*((N*x) % (2*np.pi)) - N*y - tau)*(N + 1j*dtau)
        best = max(best, (2*y*np.abs(d)).max())
    print("  N = 2^%d: sup 2y|(b^N)'| = %.4f" % (round(np.log2(N)), best))
