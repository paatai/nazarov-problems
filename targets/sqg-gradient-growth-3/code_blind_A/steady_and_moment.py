# Curated by Paata Ivanisvili
# Blind reconstruction A: numerical illustration (evidence only, not used in the proof).
# (1) steady state  Lambda psi = th*F(psi), F(s) = sig*f(s/sig), f'(s) = s^2 for |s|<1/2 rising to 1 at |s|=1:  th, first-shell part, mixed derivative on the line l.
# (2) critical SQG with theta0 = thetabar + w0, w0 = a g(x/a) k(y/ly) odd in x = (x1+x2)/sqrt2; passive w; first moment Q = int_{x>0} x exp(-M y^2) w and max |grad theta|.
import numpy as np, sys, time
N = int(sys.argv[1]) if len(sys.argv) > 1 else 256
a = float(sys.argv[2]) if len(sys.argv) > 2 else .1
kap = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-3
sig = .3; A = 2.
h = 2*np.pi/N; g1 = np.arange(N)*h; X1, X2 = np.meshgrid(g1, g1, indexing='ij')
k = np.fft.fftfreq(N, 1/N); kr = np.fft.rfftfreq(N, 1/N); K1, K2 = np.meshgrid(k, kr, indexing='ij'); KK = np.sqrt(K1**2+K2**2); Ki = np.where(KK > 0, 1/np.where(KK > 0, KK, 1), 0)
F2 = np.fft.rfft2; I2 = lambda q: np.fft.irfft2(q, s=(N, N))
s0 = np.linspace(0, 1, 20001); fp = np.where(s0 < .5, s0**2, .25+.75*(3*((s0-.5)/.5)**2-2*((s0-.5)/.5)**3)); f0 = np.concatenate([[0], np.cumsum((fp[1:]+fp[:-1])/2)])*(s0[1]-s0[0]); c = 1-f0[-1]
f = lambda s: np.sign(s)*np.where(abs(s) < 1, np.interp(np.minimum(abs(s), 1), s0, f0), abs(s)-c)
Fs = lambda p: sig*f(p/sig)
S1 = np.cos(X1)-np.cos(X2); n1 = (S1**2).sum(); phi = np.zeros_like(S1)
for it in range(200):
    psi = A*S1+phi; Fp = Fs(psi); th = (psi*S1).sum()/(Fp*S1).sum(); R = th*Fp-psi; R -= (R*S1).sum()/n1*S1
    q = F2(R); m = KK > 1.2; new = I2(np.where(m, q/np.where(m, KK-1, 1), 0)); d = abs(new-phi).max(); phi = new
    if d < 1e-13: break
psi = A*S1+phi; tb = th*Fs(psi); res = abs(I2(KK*F2(psi))-tb).max()
# mixed derivative d_x d_y in rotated coordinates = (d22 - d11)/2 ; on l: x1+x2=0
ph = F2(psi); mix = I2((-(K2**2)+K1**2)*ph)/2; idx = np.arange(N); line = mix[idx, (-idx) % N]; y = ((idx*h+np.pi) % (2*np.pi)-np.pi)*(-np.sqrt(2)); ref = A*np.cos(y/np.sqrt(2))
print("(1) iterations %d, residual %.1e, theta-factor %.4f, max|phi| %.3f; mixed derivative at P1 %.4f (A = %g), sup over l of its deviation from A cos: %.3f" % (it, res, th, abs(phi).max(), line[0], A, abs(line-ref).max())); sys.stdout.flush()
x = (X1+X2)/np.sqrt(2); yy = (X2-X1)/np.sqrt(2)
def per(fun):
    out = np.zeros_like(X1)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1): out += fun(((X1+2*np.pi*i)+(X2+2*np.pi*j))/np.sqrt(2), ((X2+2*np.pi*j)-(X1+2*np.pi*i))/np.sqrt(2))
    return out
ly = 3*a; w = per(lambda u, v: a*2*(u/a)*np.exp(-(u/a)**2)*np.exp(-(v/ly)**4)); M = 20.
W1 = per(lambda u, v: np.where((abs(u) < .6), abs(u), 0)*np.exp(-M*v**2)); sgn = per(lambda u, v: np.where(abs(u) < .6, np.sign(u), 0)*np.where(abs(v) < 2, 1, 0))
dea = (KK < N/3)
def rhs(th_, w_):
    q = F2(th_)*dea; u1 = I2(-1j*K2*Ki*q); u2 = I2(1j*K1*Ki*q); o = []
    for qq in (q, F2(w_)*dea): o.append(-F2(u1*I2(1j*K1*qq)+u2*I2(1j*K2*qq))*dea)
    return o
T = tb+w; t = 0.; dt = .35*h/3.5; tend = 1.6*np.log(1/a); E = np.exp(-kap*KK*dt/2); rows = []; q1, q2 = F2(T), F2(w); t0 = time.time(); nxt = 0.; lam = line[0]
while t < tend:
    if t >= nxt:
        T, w = I2(q1), I2(q2); gr = np.sqrt(I2(1j*K1*q1)**2+I2(1j*K2*q1)**2).max(); Q = (W1*sgn*w).sum()*h*h; rows.append((t, np.exp(lam*t), gr, Q)); nxt += tend/12
        print("(2) t %.2f  e^{lam t} %8.2f  max|grad theta| %7.2f  Q %.3e  Q e^{lam t}/Q0 %.3f  min w on x>0: %.1e" % (t, np.exp(lam*t), gr, Q, Q*np.exp(lam*t)/rows[0][3], (sgn*w).min())); sys.stdout.flush()
    k1 = rhs(I2(q1), I2(q2)); s = [E*(q+dt/2*r) for q, r in zip((q1, q2), k1)]; k2 = rhs(I2(s[0]), I2(s[1])); s = [E*q+dt/2*r for q, r in zip((q1, q2), k2)]
    k3 = rhs(I2(s[0]), I2(s[1])); s = [E*E*q+dt*E*r for q, r in zip((q1, q2), k3)]; k4 = rhs(I2(s[0]), I2(s[1]))
    q1, q2 = [E*E*q+dt/6*(E*E*r1+2*E*(r2+r3)+r4) for q, r1, r2, r3, r4 in zip((q1, q2), k1, k2, k3, k4)]; t += dt
print("time %.0fs" % (time.time()-t0))
