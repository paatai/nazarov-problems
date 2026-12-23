# Curated by Paata Ivanisvili
# Proposition B: for fixed M, int |v|^2 dmubar is unbounded over all mubar and K = {k}.  (1) limit functional 1+R+R'/2, R = M^2|u|^2/(E+M^2|p|^2), for a = (1+P_r)/2, X = a|delta_a| e^{i phi0}, phi0 odd,
# = pi/2 on [eps,1], 0 for |t| > 2 (FFT on a graded problem: N points);  (2) comparison with finite k for dmubar = a(1+cos(k t+phi))dm.
import numpy as np
def smooth(x): x = np.clip(x, 0, 1); return x*x*x*(10-15*x+6*x*x)
def setup(N, r, eps):
    t = 2*np.pi*np.arange(N)/N; t = np.where(t > np.pi, t-2*np.pi, t); s = np.abs(t); ph = np.sign(t)*np.pi/2*smooth(s/eps)*(1-smooth(s-1)); P = (1-r*r)/(1-2*r*np.cos(t)+r*r); return t, .5*(1+P), ph
def herglotz(a): N = len(a); c = np.fft.fft(a)/N; c[N//2:] = 0; c[1:] *= 2; return np.fft.ifft(c)*N       # a + i a~ on the circle
def limit(a, ph0, M):                                                                                     # delta_{ma} = exp(-m(a-1)-i m a~), psi = e^{i phi0 + i M a~}
    N = len(a); con = herglotz(a).imag; psi = np.exp(1j*(ph0+M*con)); q = np.fft.fftfreq(N)*N
    def R(m): x = a*np.exp(-m*(a-1))*np.exp(1j*(ph0+(M-m)*con)); c = np.fft.fft(x)/N; return m*m*abs(c[0])**2/(np.exp(-2*m*(a-1)).mean()+m*m*(abs(c[q < 0])**2).sum())
    h = 1e-6; return R(M), (R(M+h)-R(M-h))/(2*h), psi
def finite(a, psi, k, M):                                                                                 # density a(1+Re(e^{-ikt}... )): c_q = a^(q) + (a psi)^(q-k)/2 + conj part
    N = len(a); t = 2*np.pi*np.arange(N)/N; w = a*(1+(np.exp(1j*k*t)*psi).real); w /= w.mean(); c = np.fft.fft(w)/N
    def cost(m):
        l = -2*m*c[:k+1]; l[0] = 0; d = np.zeros(k+1, complex); d[0] = 1; jl = np.arange(k+1)*l
        for i in range(1, k+1): d[i] = np.dot(jl[1:i+1], d[i-1::-1] if i > 1 else d[:1])/i
        return 1+abs(d[k])**2/(abs(d[:k])**2).sum(), d
    c2, d = cost(M); v = np.zeros(N, complex); v[0] = 1; G = (abs(d[:k])**2).sum(); v[1:k+1] = -d[k]/G*np.conj(d[k-1::-1]); return c2, (abs(np.fft.ifft(v)*N)**2*w).mean()
for M in (1.0, 4.0):
    for eps, r, N in ((.3, .9, 2**14), (.03, .99, 2**16), (.003, .999, 2**18), (3e-4, .9999, 2**20), (3e-5, .99999, 2**22)):
        t, a, ph = setup(N, r, eps); R, Rp, psi = limit(a, ph, M); s = 'M = %g, eps = %g, r = %g: limit of cost^2 = %.4f, of int|v|^2 dmubar = %.4f  (Lambda^2 = %g)' % (M, eps, r, 1+R, 1+R+Rp/2, (1+2*M)**2)
        if N <= 2**16: k = 400 if N == 2**14 else 4000; c2, I = finite(a, psi, k, M); s += ';  k = %d: %.4f, %.4f' % (k, c2, I)
        print(s, flush=True)
