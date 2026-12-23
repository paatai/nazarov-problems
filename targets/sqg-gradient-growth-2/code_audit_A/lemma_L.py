"""Appendix B, Lemma B1: L_j^{-1} g = g/(|j| m) + O(N^{-1} j^{-2}(|g'|+|b''||g|)) on lines Im z = y,
L_j^{-1} g = exp(iNjb) (j^2 - N^-2 d^2)^{-1/2} (exp(-iNjb) g),  b = tau cos z, m = sqrt(1+b'^2);
and L_j g = |j| m g + O(N^{-1} ...)."""
import numpy as np
n = 1 << 17; x = 2*np.pi*np.arange(n)/n; k = np.fft.fftfreq(n, 1/n)
print(" tau    N   j    y      N*sup|L^-1 g - g/(|j|m)|*j^2/(|g'|+tau|g|)    N*sup|L g-|j|m g|/((1+tau)(|g'|+tau|g|))")
for tau in (3., 10.):
    for N in (200, 800, 3200):
        for j in (1, 3):
            for y in (0.0, 0.02/tau, -0.2/tau):
                if N*j*tau*np.sinh(abs(y)) > 25: continue
                z = x+1j*y; b = tau*np.cos(z); bp = -tau*np.sin(z); m = np.sqrt(1+bp**2)
                g = np.exp(1j*np.sin(2*z))*(1+0.5*np.cos(3*z)); gp = np.exp(1j*np.sin(2*z))*(2j*np.cos(2*z)*(1+0.5*np.cos(3*z))-1.5*np.sin(3*z))
                e = np.exp(1j*N*j*b); w = np.fft.fft(g/e)
                Li = e*np.fft.ifft(w/np.sqrt(j*j+(k/N)**2)); L = e*np.fft.ifft(w*np.sqrt(j*j+(k/N)**2))
                D = np.abs(gp).max()+tau*np.abs(g).max()
                print(f"{tau:4.0f} {N:5d} {j:3d} {y:7.4f}   {N*np.abs(Li-g/(j*m)).max()*j*j/D:10.4f}   {N*np.abs(L-j*m*g).max()/((1+tau)*D):10.4f}")
