"""Auditor's alternative lower bound: test of the approximate solution
   Th_bar = sin x1 sin x2 + N^-1 sin(N phi + sigma)
of the inviscid equation theta_t + v.grad theta = 0, v = -grad^perp Lambda^-1 theta, on the torus,
phi = x2 transported by V = v[sin x1 sin x2], (d_s+V.grad) sigma = (grad^perp phi . grad(sin x1 sin x2))/|grad phi|.
Pseudospectral RK4 for the exact solution. Output: N, s, exact gradient at 0, sup |grad|, exp(s/sqrt2), N^2 ||w||_4."""
import sys, numpy as np
from numpy.fft import rfft2, irfft2
n = int(sys.argv[1]); Ns = [int(a) for a in sys.argv[2].split(',')]; smax = float(sys.argv[3]); eps_on = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
x = 2*np.pi*np.arange(n)/n; X1, X2 = np.meshgrid(x, x, indexing='ij')
k1 = np.fft.fftfreq(n, 1/n)[:,None]; k2 = np.arange(n//2+1)[None,:]
lam = np.sqrt(k1**2+k2**2); il = np.zeros_like(lam); il[lam>0] = 1/lam[lam>0]
mask = ((np.abs(k1) < n/3) & (np.abs(k2) < n/3)).astype(float)
s2 = 2**-0.5
def rhs(h, eps):
    psi = h*il
    v1 = irfft2(1j*k2*psi, s=(n,n)); v2 = irfft2(-1j*k1*psi, s=(n,n))
    t1 = irfft2(1j*k1*h, s=(n,n)); t2 = irfft2(1j*k2*h, s=(n,n))
    return -mask*rfft2(v1*t1+v2*t2) - eps*lam*h
def Vf(P): return np.array([s2*np.sin(P[0])*np.cos(P[1]), -s2*np.cos(P[0])*np.sin(P[1])])
def approx(N, s):
    m = max(1, int(np.ceil(s/0.02))); d = s/m
    Y = np.array([X1.copy(), X2.copy()])
    for _ in range(m):
        a = Vf(Y); b = Vf(Y-d/2*a); c = Vf(Y-d/2*b); e = Vf(Y-d*c); Y = Y-d/6*(a+2*b+2*c+e)
    phi = Y[1].copy()
    p = np.array([np.zeros_like(X1), np.ones_like(X1)]); sig = np.zeros_like(X1); P = Y.copy()
    def f(P, p):
        c1, c2, q1, q2 = np.cos(P[0]), np.cos(P[1]), np.sin(P[0]), np.sin(P[1])
        a11, a12, a21, a22 = s2*c1*c2, -s2*q1*q2, s2*q1*q2, -s2*c1*c2       # a_ij = d_j V_i
        dp = -np.array([a11*p[0]+a21*p[1], a12*p[0]+a22*p[1]])
        mu = (-p[1]*c1*q2 + p[0]*q1*c2)/np.hypot(p[0], p[1])
        return Vf(P), dp, mu
    for _ in range(m):
        A = f(P, p); B = f(P+d/2*A[0], p+d/2*A[1]); C = f(P+d/2*B[0], p+d/2*B[1]); D = f(P+d*C[0], p+d*C[1])
        P = P+d/6*(A[0]+2*B[0]+2*C[0]+D[0]); p = p+d/6*(A[1]+2*B[1]+2*C[1]+D[1]); sig = sig+d/6*(A[2]+2*B[2]+2*C[2]+D[2])
    return np.sin(X1)*np.sin(X2)+np.sin(N*phi+sig)/N
for N in Ns:
    eps = eps_on/N**2
    h = rfft2(np.sin(X1)*np.sin(X2)+np.sin(N*X2)/N); s = 0.0; dt = min(0.02, 1.2/n*2.0); nxt = 0.5
    steps = int(round(0.5/dt)); dt = 0.5/steps
    while s < smax-1e-9:
        for _ in range(steps):
            a = rhs(h, eps); b = rhs(h+dt/2*a, eps); c = rhs(h+dt/2*b, eps); e = rhs(h+dt*c, eps); h = h+dt/6*(a+2*b+2*c+e)
        s += 0.5
        th = irfft2(h, s=(n,n)); g1 = irfft2(1j*k1*h, s=(n,n)); g2 = irfft2(1j*k2*h, s=(n,n))
        w = th-approx(N, s); w -= w.mean()
        tail = np.sqrt((np.abs(h[(lam > 0.8*n/3)])**2).sum())/np.sqrt((np.abs(h)**2).sum())
        print(f"N={N:3d} s={s:.1f} grad(0)={np.hypot(g1[0,0],g2[0,0]):8.3f} sup={np.hypot(g1,g2).max():8.3f} exp={np.exp(s*s2):8.3f}  N^2||w||_4={N**2*(w**4).mean()**0.25:9.4f}  N||w||_2={N*(w**2).mean()**0.5:8.4f} tail={tail:.1e}", flush=True)
