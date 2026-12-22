# Curated by Paata Ivanisvili
# Hostile audit A, test 2: the body K from the loops computed by scheme.py. R = U on [0,varpi], R = L(.-varpi) on [varpi,2 varpi] (Section 3.1).
# The chords are measured by geometry only: the line L_v is intersected with the curve (1+iR(u))e^{iu} by root finding.
# usage: python3 body.py N p delta
import sys, numpy as np
from scipy.optimize import brentq
N, p = int(sys.argv[1]), int(sys.argv[2]); delta = float(sys.argv[3]); beta = np.pi*p/N; tb = np.tan(beta); per = 2*np.pi/N; kap = 2*np.arcsinh(delta)
Z = np.load('/tmp/audana/loops_%d_%d_%s.npz' % (N, p, sys.argv[3])); s, ym, yp = Z['s'], Z['ym'], Z['yp']; U = tb+Z['Um']/(2*np.cos(beta)**2); L = tb+Z['Lp']/(2*np.cos(beta)**2); h = s[1]-s[0]
def lag(f, x, m=6):                                     # Lagrange interpolation with 2m points
    i = int(np.floor((x-s[0])/h)); k = np.arange(i-m+1, i+m+1); t = (x-s[0])/h-k; w = np.array([np.prod([t[b]/(k[a]-k[b]) for b in range(2*m) if b != a]) for a in range(2*m)]); return float(w@f[k])
def ev(u, y, F):
    if min(u, per-u) < 1e-7: return tb
    x = -np.log(np.tan(N*u/4))/kap
    for _ in range(50):
        e = lag(y, x)-u; x -= e/((lag(y, x+.01)-lag(y, x-.01))/.02)
        if abs(e) < 1e-15: break
    return lag(F, x)
def R(u):
    u = u % (2*per); return ev(u, ym, U) if u < per else ev(u-per, yp, L)
def chord(v):
    f = lambda u: np.cos(u-v)-R(u)*np.sin(u-v)-1         # Re(x(u)e^{-iv})-1 ; root u=v gives the end with s=R(v)>0
    a = brentq(f, v-2*beta-.35*beta, v-2*beta+.35*beta, xtol=1e-15, rtol=1e-15); return R(v)-(np.sin(a-v)+R(a)*np.cos(a-v))
rng = np.random.default_rng(1); V = rng.uniform(0, 2*np.pi, 12); d = [chord(v+per)-chord(v) for v in V]; l = [chord(v) for v in V]
m = 256; g = np.arange(m)*2*per/m; Rg = np.array([R(u) for u in g]); c = np.abs(np.fft.rfft(Rg))/m*2; dR = np.fft.irfft(np.fft.rfft(Rg)*1j*np.arange(m//2+1)*np.pi/per, m); d2 = np.fft.irfft(-np.fft.rfft(Rg)*(np.arange(m//2+1)*np.pi/per)**2, m)
curv = 1+(dR*(1+dR)-Rg*d2)/(Rg**2+(1+dR)**2)
print('N=%d p=%d delta=%s: max|l(v+2pi/N)-l(v)| over 12 lines = %.1e ; l_K varies by %.1e ; max|R-R(.-2pi/N)| = %.3f' % (N, p, sys.argv[3], max(map(abs, d)), max(l)-min(l), np.abs(Rg-np.roll(Rg, m//2)).max()))
print('   radius sec(beta) = %.4f ; min|x(u)| = %.4f > 1 ; min of 1+omega\' (curvature factor) = %.3f > 0 ; R(varpi/2)-tan(beta) = %+.4f, R(3varpi/2)-tan(beta) = %+.4f' % (1/np.cos(beta), np.sqrt(1+Rg.min()**2), curv.min(), R(per/2)-tb, R(1.5*per)-tb))
print('   harmonics of R (period 4pi/N), m = 1,3,5,8,12,16,24,32,40: ' + ' '.join('%.0e' % c[k] for k in (1, 3, 5, 8, 12, 16, 24, 32, 40)))
