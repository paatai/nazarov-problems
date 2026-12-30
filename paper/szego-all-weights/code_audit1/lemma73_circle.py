# Curated by Paata Ivanisvili
# Paper audit 1 of szego-all-weights: Theorem 1.7 for weights with zeros on the circle.  For finitely supported alpha the sum of the costs must be
# comparable to int W log(1/w) dm + V(a_0), V(a) = int W log(1/(1-|f_a|^2)) dm.  Lemma 7.3:
# D is computed as int W log(1/w) for (a,x,0,0,...) minus the same with the first entry removed, plus V(a')-V(a).
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(2)
M = 1024; z = np.exp(2j * np.pi * (np.arange(M) + .5) / M)
def schur_to_f(al):                               # Schur function with parameters al, then 0
    f = np.zeros(M, complex)
    for a in reversed(al): f = (a + z * f) / (1 + np.conj(a) * z * f)
    return f
ZP = np.array([z ** (-j) for j in range(8)])
def taylor(f, n): return ZP[:n] @ f / M
def spectral_factor(P):                           # outer A, |A|^2 = P >= 0 trig. polynomial (values), via log on a circle; zeros on T allowed (regularized)
    c = np.fft.fft(np.log(P)) / M                  # grid shifted by half a step
    k = np.arange(M); c = c * np.exp(-1j * np.pi * k / M)
    h = np.zeros(M, complex); h[0] = c[0].real / 2; h[1:M // 2] = c[1:M // 2]
    return np.exp(np.fft.ifft(h * np.exp(1j * np.pi * k / M)) * M)
def fB(B, W): 
    b = np.polyval(B[::-1], z); P = W + abs(b) ** 2
    return b / spectral_factor(P)
def params(f, n):                                 # first n Schur parameters from Taylor coefficients
    t = list(taylor(f, n)); out = []
    for i in range(n):
        a = t[0]; out.append(a); m = len(t)
        num = np.array(t[1:] + [0]); den = -np.conj(a) * np.array(t); den[0] += 1
        q = np.zeros(m, complex)
        for j in range(m - 1): q[j] = (num[j] - sum(q[l] * den[j - l] for l in range(j))) / den[0]
        t = list(q[:m - 1])
    return np.array(out)
def minimizer(a, W, L):
    F = lambda v: (lambda d: np.concatenate([d.real, d.imag]))(params(fB(v[:L] + 1j * v[L:], W), L) - a)
    s = least_squares(F, np.concatenate([a.real, a.imag]) * .7, xtol=1e-13, ftol=1e-13, gtol=1e-13)
    f = fB(s.x[:L] + 1j * s.x[L:], W); p = params(f, L + 1)
    return p[L], -np.mean(W * np.log(1 - abs(f) ** 2)), np.max(abs(s.fun))
I = lambda al, W: -np.mean(W * np.log(1 - abs(schur_to_f(al)) ** 2))
print("Curated by Paata Ivanisvili")
for name, ang in (("(1-cos t)(1-cos(t-pi/2))", (0, np.pi / 2)), ("(1-cos t)^2", (0, 0)), ("(1-cos t)^2(1+cos t)", (0, 0, np.pi))):
    W = np.prod([1 - np.real(z * np.exp(-1j * t)) for t in ang], axis=0); L = len(ang)
    for R in (0.05, 0.5, 0.9):
        lo, hi, bad = 9e9, 0, 0
        for _ in range(25):
            a = R * np.sqrt(rng.random(L)) * np.exp(2j * np.pi * rng.random(L)); psi, Va, e1 = minimizer(a, W, L)
            x = psi + (1 - abs(psi)) * rng.choice([.03, .3, .9]) * np.exp(2j * np.pi * rng.random()) * rng.random()
            _, Vb, e2 = minimizer(np.append(a[1:], x), W, L)
            if max(e1, e2) > 1e-9: bad += 1; continue
            al = np.append(a, x); D = I(al, W) - I(al[1:], W) + Vb - Va; q = D / abs(x - psi) ** 2; lo, hi = min(lo, q), max(hi, q)
        print("%-26s |a|<=%.2f: D/|x-Psi|^2 in [%.4f, %.4f], unsolved %d" % (name, R, lo, hi, bad), flush=True)
