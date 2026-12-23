# Curated by Paata Ivanisvili
# Second check of Proposition N, Section 6: second-order formulas for the length and the enclosed area of the nodal curve of J_0 + sum_{k>=2} 2Re(u_k e^{ik t}) J_k(r):
#   L - 2 pi j = pi sum 2 kappa_k^2 |u_k|^2 ((1+k^2)/j + 2 delta_k),   A - pi j^2 = 2 pi sum 2 kappa_k^2 |u_k|^2 (1 + j delta_k),  errors of third order.
import numpy as np
from scipy.special import jv, jvp, jn_zeros
j = jn_zeros(0, 1)[0]; J1 = jv(1, j); rng = np.random.default_rng(2); t = 2 * np.pi * np.arange(4096) / 4096; ks = np.arange(2, 8)
ka, de = jv(ks, j) / J1, jvp(ks, j) / jv(ks, j)
for eps in (3e-2, 1e-2, 3e-3):
    u = eps * (rng.standard_normal(6) + 1j * rng.standard_normal(6)) / ka / ks; r = np.full(4096, j)
    for _ in range(50):
        F, G = jv(0, r), -jv(1, r)
        for k, c in zip(ks, u): e = 2 * (c * np.exp(1j * k * t)).real; F = F + e * jv(k, r); G = G + e * jvp(k, r)
        r = r - F / G
    dr = np.fft.ifft(1j * np.fft.fftfreq(4096, 1 / 4096) * np.fft.fft(r)).real
    L, A = np.sqrt(r * r + dr * dr).mean() * 2 * np.pi, (r * r).mean() * np.pi; q = 2 * ka**2 * np.abs(u) ** 2
    print(f'eps={eps}: (L-2 pi j)/formula = {(L-2*np.pi*j)/(np.pi*(q*((1+ks**2)/j+2*de)).sum()):.4f},  (A-pi j^2)/formula = {(A-np.pi*j*j)/(2*np.pi*(q*(1+j*de)).sum()):.4f}')
print('leading term against simulation: ' + ', '.join(f'D=1e{d}: {100*(2*(e*e+2*e*o-o*o)/x-1):.0f}%' for d, e, o, x in ((-4, 8.95, 6.76, 277.4), (-8, 13.0, 9.66, 607.3), (-12, 16.93, 11.85, 1037.5), (-20, 22.96, 15.83, 1926.5), (-40, 37.0, 23.98, 5009.7), (-80, 62.58, 38.04, 14329))))
