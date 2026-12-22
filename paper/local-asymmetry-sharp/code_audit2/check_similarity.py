"""Independent numerical test of Lemmas 2.1, 2.2 and of the inclusion {|arg G|<pi/3} in {F>0}.
Extremal case |grad log phi| = 1/2: phi = exp(x/2), F = phi*u solves Laplace F = F/4, F = sum a_n I_n(r/2) cos(n th + p_n).
Second case: q = 1/8 constant, phi0 = J_0(k r)/J_0(k), F = sum a_n J_n(k r) cos(n th + p_n), k = 8^{-1/2} (normalized phi(0)=1).
s is computed as the Cauchy transform of b*conj(w)/w in polar coordinates about each point; then G = exp(-s) w must have no negative Fourier modes."""
import numpy as np
from scipy.special import iv, jv, ivp, jvp
rng = np.random.default_rng(20261221)
gl_x, gl_w = np.polynomial.legendre.leggauss(20)
gl01, wl01 = (gl_x+1)/2, gl_w/2

class Case:
    def __init__(self, kind, N):
        self.kind = kind
        self.n = np.arange(1, N+1)                       # no n=0 mode: F(0)=0
        k = {'exp': 0.5, 'q': 8**-0.5}[kind]; self.k = k
        amp = (iv if kind == 'exp' else jv)(self.n, k)
        self.a = rng.normal(size=N)/amp*np.exp(rng.uniform(-1, 1, N)); self.p = rng.uniform(0, 2*np.pi, N)
    def F_grad(self, z):
        r = np.maximum(np.abs(z), 1e-14); th = np.angle(z); k = self.k
        f, fp = (iv, ivp) if self.kind == 'exp' else (jv, jvp)
        F = np.zeros(z.shape); Fr = np.zeros(z.shape); Ft = np.zeros(z.shape)
        for n, a, p in zip(self.n, self.a, self.p):
            R = f(n, k*r); c = np.cos(n*th+p); s_ = np.sin(n*th+p)
            F += a*R*c; Fr += a*k*fp(n, k*r)*c; Ft += -a*n*R/r*s_
        return F, Fr*np.cos(th)-Ft*np.sin(th), Fr*np.sin(th)+Ft*np.cos(th)
    def phi(self, z):
        if self.kind == 'exp':
            ph = np.exp(z.real/2); return ph, ph/2, 0*ph
        r = np.abs(z); k = self.k; ph = jv(0, k*r); d = -k*jv(1, k*r)
        rr = np.maximum(r, 1e-14); return ph, d*z.real/rr, d*z.imag/rr
    def w_b(self, z):
        F, Fx, Fy = self.F_grad(z); ph, px, py = self.phi(z)
        # v = int_0^1 (-P2 x + P1 y)(tz) dt, P = phi grad F - F grad phi
        v = np.zeros(z.shape)
        for t, wt in zip(gl01, wl01):
            zt = t*z; f, fx, fy = self.F_grad(zt); p, qx, qy = self.phi(zt)
            v += wt*(-(p*fy-f*qy)*z.real + (p*fx-f*qx)*z.imag)
        return F + 1j*v/ph, (px+1j*py)/(2*ph), F
def s_at(case, z0, nr=48, nt=128):
    th = (np.arange(nt)+.5)*2*np.pi/nt; e = np.exp(1j*th)
    b = np.real(np.conj(z0)*e); L = -b+np.sqrt(b*b+1-abs(z0)**2)
    x, wx = np.polynomial.legendre.leggauss(nr); x = (x+1)/2; wx = wx/2
    rho = np.outer(x, L); xi = z0+rho*e
    w, bb, _ = case.w_b(xi); b1 = bb*np.conj(w)/w
    return np.sum(-b1*np.exp(-1j*th)*wx[:, None]*L)*(2*np.pi/nt)/np.pi
for kind in ('exp', 'q'):
    for N in (3, 5):
        case = Case(kind, N)
        # Lemma 2.1: dbar w = b conj w by finite differences
        z = np.sqrt(rng.uniform(0, .8, 200))*np.exp(2j*np.pi*rng.uniform(size=200)); h = 1e-4
        wx = (case.w_b(z+h)[0]-case.w_b(z-h)[0])/(2*h); wy = (case.w_b(z+1j*h)[0]-case.w_b(z-1j*h)[0])/(2*h)
        w, b, F = case.w_b(z); res = np.max(np.abs((wx+1j*wy)/2-b*np.conj(w)))/np.max(np.abs(w))
        # Lemma 2.2: holomorphy of G on the circle r = 0.55
        M = 48; r = .55; th = 2*np.pi*np.arange(M)/M; zz = r*np.exp(1j*th)
        s = np.array([s_at(case, c) for c in zz]); w, b, F = case.w_b(zz); G = np.exp(-s)*w
        c = np.fft.fft(G)/M; neg = np.max(np.abs(np.append(c[M//2:], c[0])))/np.max(np.abs(c))
        inc = np.all(F[np.abs(np.angle(G)) < np.pi/3] > 0)
        print(f"{kind:4s} N={N}: residual of dbar w=b conj(w) {res:.1e}; max|s| {np.max(np.abs(s)):.3f} (bound 1/2); negative+zero modes of G {neg:.1e}; inclusion {inc}; max|b| {np.max(np.abs(b)):.3f}")
