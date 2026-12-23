"""Curated by Paata Ivanisvili
Sanity checks for Section 6 of blind_reconstruction_A2.md (Theorem 1, version 2); evidence only, no proof uses them.
(1) || sum B_n e^{i mu_n t} ||_2^2 <= C_0 sum ||B_n||_{H^1}^2, C_0 = 1 + pi coth(pi), for 1-separated mu_n: largest quotient over random examples.
(2) Hypothesis (a) cannot be dropped: every indicator function is sum_n B_n e^{int} with band-limited B_n and sum ||B_n||_{H^1}^2 <= (5/4)|S|.
(3) The transfer step: for a trigonometric polynomial G(t,theta) in two angles and lambda^(k) -> infinity, int dist(G(t,t lambda^(k)),{0,1})^2 dt tends to the
    integral over t and theta.
"""
import numpy as np
rng = np.random.default_rng(7); M = 2**15; L = 40.; t = np.linspace(-L/2, L/2, M, endpoint=False); dt = L/M; x = 2*np.pi*np.fft.fftfreq(M, dt); h1 = lambda B: dt*np.sum(abs(B)**2)+dt*np.sum(abs(np.fft.ifft(1j*x*np.fft.fft(B)))**2)
C0 = 1+np.pi/np.tanh(np.pi); best = 0.
for trial in range(300):
    n = int(rng.integers(2, 30)); mu = np.cumsum(1+rng.exponential(.05, n)); c = rng.uniform(-6, 6); wd = rng.uniform(.05, 1.5); ph = rng.uniform(0, 2*np.pi)
    B = [np.exp(-abs(t-c)/wd*(1+.3*rng.random()))*np.exp(-1j*m*c+1j*ph) for m in mu]; F = sum(b*np.exp(1j*m*t) for b, m in zip(B, mu)); best = max(best, dt*np.sum(abs(F)**2)/sum(h1(b) for b in B))
print("(1) C_0 = %.3f, largest quotient found %.3f" % (C0, best))
S = ((t > -1.3) & (t < .4)) | ((t > 2) & (t < 2.25)); g = np.fft.fft(S*1.)
sq = sum(np.sum(abs(np.where((x >= n-.5) & (x < n+.5), g, 0))**2*(1+(x-n)**2)) for n in range(int(-abs(x).max())-1, int(abs(x).max())+2))*dt/M
print("(2) |S| = %.4f, sum of ||B_n||_{H^1}^2 = %.4f <= 5/4 |S| = %.4f" % (dt*S.sum(), sq, 1.25*dt*S.sum()))
b = lambda s: np.exp(-s*s); G = lambda s, u, v: b(s)*(.5+.4*np.cos(u)+.3*np.cos(v)+.2*np.cos(u-2*v)); d2 = lambda z: np.minimum(z**2, (z-1)**2)
s = np.linspace(-5, 5, 400001); ds = s[1]-s[0]; q = np.linspace(0, 2*np.pi, 120, endpoint=False); U, V = np.meshgrid(q, q); lim = sum(d2(G(r, U, V)).mean() for r in np.linspace(-5, 5, 801))*(10/800)
print("(3) limit %.5f ; k = 3, 10, 30, 100:" % lim, [round(float(d2(G(s, s*k, s*k*np.sqrt(2))).sum()*ds), 5) for k in (3, 10, 30, 100)])
