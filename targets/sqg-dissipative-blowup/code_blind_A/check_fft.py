"""FFT tests on the torus (n x n points) of the signs and of the error sizes used in the proof.
(A) velocity gradient at 0 of a[cos(xi.x)-c cos(xi^perp.x)] = -a|xi|(e^perp x e + c e x e^perp), formula (2.1), non-axis-parallel xi.
(B) steady state: u.grad theta = 0 for that theta (integer xi); with |eta| != |xi| it is not 0.
(C) theta'=chi cos(xi.x), theta''=-c kappa cos(xi^perp.x): the interaction term, divided by c|xi|, is O(1/(|xi| lambda)).
(D) self-interaction of a packet divided by |xi| is O(1/(|xi| l)).
(E) growth: a small packet with xi parallel to e_1 in the flow of theta_1=cos x_1-c cos x_2: |grad| grows like cosh(sqrt(c) t)."""
import numpy as np
n = 512; x = 2*np.pi*np.arange(n)/n; x = np.where(x > np.pi, x-2*np.pi, x); X, Y = np.meshgrid(x, x, indexing='ij')
k = np.fft.fftfreq(n, 1/n); KX, KY = np.meshgrid(k, k, indexing='ij'); KK = np.hypot(KX, KY); KI = np.where(KK > 0, 1/np.where(KK > 0, KK, 1), 0)
F, I = np.fft.fft2, lambda z: np.real(np.fft.ifft2(z))
def vel(t): h = F(t); return I(-1j*KY*KI*h), I(1j*KX*KI*h)
def grad(t): h = F(t); return I(1j*KX*h), I(1j*KY*h)
def adv(s, t): u = vel(s); g = grad(t); return u[0]*g[0]+u[1]*g[1]
bump = lambda r: np.where(r < 1, np.exp(1-1/np.clip(1-np.minimum(r, 1)**2, 1e-12, None)), 0)
def cut(r):                                             # 1 for r<1/2, 0 for r>1
    s = np.clip(2*r-1, 0, 1); f = lambda z: np.where(z > 0, np.exp(-1/np.clip(z, 1e-9, None)), 0); return f(1-s)/(f(s)+f(1-s))
R = np.hypot(X, Y)
xi = np.array([3., 4.]); xp = np.array([-4., 3.]); c = 0.3; N = 5.
th = np.cos(xi[0]*X+xi[1]*Y)-c*np.cos(xp[0]*X+xp[1]*Y); u = vel(th)
G = np.array([[grad(u[i])[l][0, 0] for l in (0, 1)] for i in (0, 1)]); e, ep = xi/N, xp/N
print("(A) error of (2.1): %.1e" % abs(G+N*(np.outer(ep, e)+c*np.outer(e, ep))).max(), "  eigenvalues", np.linalg.eigvals(G), " sqrt(c)|xi| =", np.sqrt(c)*N)
bad = np.cos(3*X+4*Y)-c*np.cos(-3*X+3*Y)
print("(B) sup|u.grad theta|: equal wave numbers %.1e, different wave numbers %.2f" % (abs(adv(th, th)).max(), abs(adv(bad, bad)).max()))
print("(C),(D): |xi|, interaction/(c|xi|) for lambda=0.8 (times |xi| lambda), self-interaction/|xi| for l=0.8 (times |xi| l)")
for m in (5, 10, 20, 40, 80):
    z, zp = m*np.array([3., 4.])/5*1.0, m*np.array([-4., 3.])/5
    t1 = cut(R/2.5)*np.cos(z[0]*X+z[1]*Y); t2 = -c*cut(R/0.8)*np.cos(zp[0]*X+zp[1]*Y); w = np.hypot(*z)
    i = abs(adv(t1, t2)+adv(t2, t1)).max()/(c*w); one = abs(adv(t1, t2)).max()/(c*w)
    p = cut(R/0.8)*np.cos(z[0]*X+z[1]*Y); s = abs(adv(p, p)).max()/w
    print("   %3d   %.4f (%.3f)  [single term: %.3f]    %.4f (%.3f)" % (m, i, i*w*0.8, one, s, s*w*0.8))
c = 0.25; t1 = np.cos(X)-c*np.cos(Y); u = vel(t1); l = 0.12; q = 1e-6*cut(R/l)*np.cos(30*X)*1.0
def rhs(h):
    t = I(h); g = I(1j*KX*h), I(1j*KY*h); v = I(-1j*KY*KI*h), I(1j*KX*KI*h); b1 = grad(t1)
    return -F(u[0]*g[0]+u[1]*g[1]+v[0]*b1[0]+v[1]*b1[1])*(KK < 130)
h = F(q); dt = 0.01; g0 = np.hypot(I(1j*KX*h), I(1j*KY*h)).max(); out = []
for s in range(240):
    a1 = rhs(h); a2 = rhs(h+dt/2*a1); a3 = rhs(h+dt/2*a2); a4 = rhs(h+dt*a3); h = h+dt/6*(a1+2*a2+2*a3+a4)
    if (s+1) % 60 == 0: out.append(((s+1)*dt, np.hypot(I(1j*KX*h), I(1j*KY*h)).max()/g0))
C, S = np.cosh, np.sinh; r = np.sqrt(c)
print("(E) t, growth of sup|grad q|, prediction |xi(t)|/|xi(0)|:", ["%.1f: %.3f %.3f" % (t, g, np.hypot(C(r*t), r*S(r*t))) for t, g in out])
