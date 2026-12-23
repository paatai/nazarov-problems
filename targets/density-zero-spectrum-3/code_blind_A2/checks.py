"""Curated by Paata Ivanisvili
Sanity checks for blind_reconstruction_A2.md (evidence only; no proof uses them).
(1) Step 1 of the proof of Theorem 2 on Z_n x Z_n: if beta satisfies beta(x)+beta(y) = beta(x')+beta(y') for equal sums and beta(0) = 0 (here beta is a character
    of the frequency group), the function with Fourier transform e^{i beta} (1_S)^ is again an indicator function.
(2) The same after one pair of phases has been changed, so that the relation fails: idempotency is lost.
(3) S = (-1,1), beta(x) = -x: the squared L^2 distance |S_h /\\ S| is 2h, not o(h); so the integral in Theorem 2 has to diverge.
(4) Theorem 1' with l^1 replaced by l^2 is false: B_N = c_N 1_[0,1], c_N the Fourier coefficients of the indicator function of an arc A, lambda^(k) = k (one frequency):
    F_k(t) = 1_[0,1](t) 1_A(kt) has the values 0 and 1 only, sum |c_N|^2 < infinity, sum |c_N| = infinity.
"""
import numpy as np
rng = np.random.default_rng(4); n = 12; worst = 0.; bad = np.inf
for trial in range(200):
    S = rng.random((n, n)) < .4; G = np.fft.fft2(S*1.); a, b = rng.integers(0, n, 2)
    ph = np.exp(-2j*np.pi*np.add.outer(a*np.arange(n), b*np.arange(n))/n); g = np.fft.ifft2(G*ph); worst = max(worst, abs(g*g-g).max())
    P = ph.copy(); P[1, 2] *= np.exp(1j); P[-1, -2] *= np.exp(-1j); g2 = np.fft.ifft2(G*P); bad = min(bad, abs(g2*g2-g2).max())
print("(1) largest |g^2 - g| = %.1e ; (2) one pair of phases changed: smallest defect over 200 random sets %.1e" % (worst, bad))
M = 2**16; t = np.linspace(-8, 8, M, endpoint=False); dt = t[1]-t[0]; S = (abs(t) < 1)*1.; x = 2*np.pi*np.fft.fftfreq(M, dt); om = []
for h in (.4, .2, .1, .05, .025):
    m = round(h/dt); om.append(dt*np.sum(abs(np.fft.ifft(np.fft.fft(S)*np.exp(-1j*x*m*dt)).real-S)**2)/(m*dt))
print("(3) |S_h /\\ S| / h for h = .4, .2, .1, .05, .025:", np.round(om, 4))
N = np.arange(-4000, 4001); th = .3; k = 40; cN = np.where(N == 0, th/(2*np.pi), np.sin(N*th/2)/(np.pi*np.where(N == 0, 1, N))); tt = np.linspace(.001, .999, 1501)
F = np.array([np.sum(cN*np.exp(1j*N*k*y)).real for y in tt]); ang = abs((k*tt+np.pi) % (2*np.pi)-np.pi); away = abs(ang-th/2) > .02
print("(4) partial sums, distance to {0,1} away from the jumps: %.3f ; sum |c_N| for |N| <= 40, 400, 4000: %s ; sum |c_N|^2 = %.4f = theta/2pi = %.4f" %
      (np.minimum(abs(F), abs(F-1))[away].max(), [round(float(abs(cN[abs(N) <= m]).sum()), 2) for m in (40, 400, 4000)], (cN**2).sum(), th/(2*np.pi)))
