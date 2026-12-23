"""S2, Theorem 2, for f0(x)=2^{1/4}exp(-pi x^2) (norm 1), a=b.  h(x)=e^{2 pi i b x} f0(x-a) on (0,infty), Lambda=(1-delta) 2 pi a b.
Printed: ||f-f0||^2 = int_{l<Lambda}|Uh|^2 + int_{-infty}^{-a}|f0|^2, and (1/(ab)) log(1/sigma_f(b)) with sigma_f(b)=int_{l>Lambda}|Uh|^2/(1+e^{2 pi l}).
Theorem: the first tends to 0, the second is >= 4 pi^2 (1-delta)."""
import numpy as np
def Uh2(a, b, lam):
    x = np.linspace(max(1e-9, a-4.5), a+4.5, 24001); w = np.full(x.size, x[1]-x[0]); w[0] /= 2; w[-1] /= 2
    g = 2**0.25*np.exp(-np.pi*(x-a)**2)*x**-0.5*w/np.sqrt(2*np.pi); lx = np.log(x)
    return np.array([abs(np.sum(g*np.exp(1j*(2*np.pi*b*x-l*lx))))**2 for l in lam])
print("4 pi^2 = %.4f" % (4*np.pi**2))
for delta in (0.5, 0.3, 0.2):
    for a in (3, 5, 8, 12):
        b = a; L = (1-delta)*2*np.pi*a*b; W = 40*a
        lam = np.linspace(2*np.pi*a*b-W, 2*np.pi*a*b+W, 6001); d = lam[1]-lam[0]; u = Uh2(a, b, lam)
        lost = np.sum(u[lam < L])*d
        up = lam >= L; e = np.log(np.maximum(u[up], 1e-300))-2*np.pi*lam[up]; M = e.max()
        s = M+np.log(np.sum(np.exp(e-M))*d)              # log sigma, using 1/(1+e^{2 pi l}) <= e^{-2 pi l}
        print("delta=%.1f a=b=%2d  total=%.6f  ||f-f0||^2=%.2e   log(1/sigma)/(ab)=%.3f  >= 4pi^2(1-delta)=%.3f" % (delta, a, np.sum(u)*d, lost, -s/(a*b), 4*np.pi**2*(1-delta)))
