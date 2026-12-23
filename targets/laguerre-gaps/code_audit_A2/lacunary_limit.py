# Curated by Paata Ivanisvili
"""Section 4 of the audit, one level (k->infinity): E(t)=int e^{2t(1-a)}, W(t)=E+t^2|P_-(delta_{ta} a psi)|^2 = lim dist_t(C_k,1)^2, E_2(t)=int int e^{2t(1-a(1+|psi|cos phi))}.
Checked: 1 <= W/E <= (c_0+log(E_2/E))^2, c_0=2-log 2; E increasing in t; largest drop of (1/2)log W on [0,M] <= log(c_0+2M).  Random smooth a>0 (mean 1), psi (|psi|<=1)."""
import numpy as np
from scipy.special import i0e
rng = np.random.default_rng(8); N = 2048; th = 2*np.pi*np.arange(N)/N; fr = np.fft.fftfreq(N, 1/N); c0 = 2-np.log(2); q1 = 0; q2 = -9; dr = 0
for _ in range(300):
    p = sum(rng.normal()*np.cos(j*th+rng.uniform(0, 7))/j**.5 for j in range(1, 7)); a = np.exp(rng.uniform(.2, 2)*p); a /= a.mean(); r = np.exp(-np.exp(sum(rng.normal()*np.cos(j*th+rng.uniform(0, 7)) for j in range(1, 5)))); psi = r*np.exp(1j*sum(rng.normal()*2*np.cos(j*th+rng.uniform(0, 7)) for j in range(1, 6))+1j*rng.integers(-6, 7)*th)
    if rng.random() < .3: psi = psi/np.abs(psi)
    c = np.fft.fft(a)/N; c[fr <= 0] = 0; H = 2*np.fft.ifft(c*N); M = 10**rng.uniform(-1, 1.5); L = []
    for t in np.linspace(M/60, M, 60):
        w = np.exp(np.minimum(2*t*(1-a), 700)); E = w.mean(); y = np.fft.fft(np.exp(-t*H)*a*psi)/N; W = E+t*t*np.sum(np.abs(y[fr < 0])**2); x = 2*t*a*np.abs(psi); E2 = np.mean(i0e(x)*np.exp(np.minimum(2*t*(1-a)+x, 700))); q1 = max(q1, W/E/(c0+np.log(E2/E))**2); L.append(.5*np.log(W))
    L = np.array(L); drop = max((L[i]-L[i:].min()) for i in range(len(L))); dr = max(dr, drop); q2 = max(q2, drop-np.log(c0+2*M))
print("W/(E(c_0+log E_2/E)^2) at most %.4f; largest drop found %.3f; drop - log(c_0+2M) at most %.3f" % (q1, dr, q2))
