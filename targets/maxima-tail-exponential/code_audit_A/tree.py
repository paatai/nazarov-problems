"""Exact evaluation (ball arithmetic) of the function F = e^{delta J} F_J of the constructor and of its derivative.

Only the recursion of Sections 4 and 5 of the file is used:
  omega, Psi, R_i, G_i = e^{z^2/2} Psi R_i,  F_i = G_i + i e^{-delta} sum_l [T_l F_{i-1} + (T_l F_{i-1})*],
  (T_l g)(z) = g(-i(z-x_l)) exp(z x_l - x_l^2/2),  g*(z) = conj g(conj z).
K is a small number here (the proof takes K = exp(4.1 X^2)), all other parameters are those of the text.
"""
from flint import arb, acb, ctx, fmpq
import math

class Tree:
    def __init__(self, X2, K, J, bits=1500, W=60, kappa=None, spacing=20):
        assert X2 % 20 == 0
        ctx.prec = bits; self.bits = bits; self.K, self.J, self.W = K, J, W
        self.X2 = X2; self.X = arb(X2).sqrt(); X = self.X; self.Xf = float(X.mid()) if hasattr(X, 'mid') else math.sqrt(X2)
        self.n = X2//10; self.al = arb(fmpq(95, 100)); self.e0 = arb(fmpq(10, 57))
        self.t1 = (2*X.log()).sqrt(); self.t2 = self.t1 + 1; self.delta = (X + self.t1)**2; self.ed = (-self.delta).exp()
        self.b = X*(1 + self.e0); self.g = X*(arb(fmpq(3, 10)) - self.e0)
        self.kst = (-arb(fmpq(42, 10))*X2).exp() if kappa is None else kappa
        # normalisation int omega = 1
        a = self.al; I0 = (arb.pi()/a).sqrt(); I1 = self.g*I0; I = [I0, I1]
        for k in range(2, self.n + 1): I.append(((k - 1)*I[k - 2] + 2*a*self.g*I[k - 1])/(2*a))
        self.Iinf = I[self.n]
        # geometry, in units of X (integers)
        Dj = lambda j: math.ceil(spacing*self.Xf*math.sqrt(j + 1) - 1e-12)
        self.D = [Dj(j) for j in range(J + 3)]
        self.N = [X2]; self.H = [0]; self.x = [[]]
        for i in range(1, J + 1):
            H1 = self.H[i - 1]; xs = [H1 + self.D[i + 1] + l*(2*H1 + self.D[i]) for l in range(K)]
            self.H.append(self.N[i - 1]); self.x.append(xs); self.N.append(xs[-1] + H1 + self.D[i])
        self.kap = []; self.suf = []
        for i in range(J + 1): self.kap.append(self.make_kappa(i))
        for i in range(J + 1):
            s = [arb(0)]*(self.N[i] + 2)
            for j in range(self.N[i], -1, -1): s[j] = s[j + 1] + self.kap[i][j]
            self.suf.append(s)
        self.s2 = arb(2).sqrt(); self.phi0 = 1/(2*arb.pi()).sqrt()
    def make_kappa(self, i):
        N = self.N[i]; out = []
        for j in range(N):
            v = arb(1)/(1 + j)**2 + arb(1)/N
            for jp in self.x[i]:
                if abs(j - jp) <= 40: v += self.kst*(-arb(fmpq(2, 100))*self.X2*(j - jp)**2).exp()
            out.append(v)
        return out + [arb(1)]
    def Psi(self, z):
        """Psi(z) and lambda = omega/Psi"""
        a = self.al; s = z - self.b; e = (-a*s*s).exp(); ra = a.sqrt()
        I0 = (arb.pi()/a).sqrt()/2*(-ra*s).erfc(); I1 = self.g*I0 + e/(2*a); u = self.g - s; pw = u*e
        A, B = I0, I1
        for k in range(2, self.n + 1): A, B = B, (pw + (k - 1)*A + 2*a*self.g*B)/(2*a); pw = pw*u
        self.om = pw/self.Iinf                       # omega(z); after the loop pw = u^n e
        return B/self.Iinf, (pw/B if not B.contains(0) else acb(0))
    def R(self, i, z):
        N, kap = self.N[i], self.kap[i]; w = z/self.X; c = float(w.real.mid()) if hasattr(w.real, 'mid') else float(w.real)
        lo = max(0, math.ceil(c - self.W)); hi = min(N, math.floor(c + self.W))
        val = acb(self.suf[i][max(0, hi + 1)] if hi + 1 <= N else 0); der = acb(0)
        for j in range(lo, hi + 1):
            t = j - w; val += kap[j]*(-t/self.s2).erfc()/2; der += kap[j]*(-t*t/2).exp()*self.phi0
        return val, -der/self.X
    def G(self, i, z):
        P, lam = self.Psi(z); R, R1 = self.R(i, z); e = (z*z/2).exp(); om = self.om
        return e*P*R, e*(z*P*R + om*R + P*R1)
    def F(self, i, z):
        """F_i(z), F_i'(z)"""
        v, d = self.G(i, z)
        if i == 0: return v, d
        I = acb(0, 1)
        for xl in self.x[i]:
            w = xl*self.X
            f, f1 = self.F(i - 1, -I*(z - w)); e = (z*w - w*w/2).exp(); v += I*self.ed*f*e; d += I*self.ed*e*(-I*f1 + w*f)
            zb = z.conjugate(); f, f1 = self.F(i - 1, -I*(zb - w)); e = (zb*w - w*w/2).exp()
            v += I*self.ed*(f*e).conjugate(); d += I*self.ed*(e*(-I*f1 + w*f)).conjugate()
        return v, d
    # ---- potential of e^{delta J} F_J
    def U(self, z):
        f, f1 = self.F(self.J, z); return abs(f).log() - abs(z)**2/2 + self.delta*self.J
    def grad(self, z):
        f, f1 = self.F(self.J, z); return (f1/f).conjugate() - z
    # ---- a crest is a list of pairs (l, sign), from the root; natural coordinate -> plane
    def place(self, crest, zeta):
        gen = self.J - len(crest); z = zeta
        for l, s in reversed(crest):
            gen += 1; z = self.x[gen][l]*self.X + acb(0, 1)*z
            if s < 0: z = z.conjugate()
        return z
    def pull(self, crest, v0, v):
        """gradient vector v at the plane point -> components in the natural coordinate"""
        out = v
        for l, s in crest:
            if s < 0: out = out.conjugate()
            out = -acb(0, 1)*out
        return out

def f(x):
    try: v = float(x.mid())
    except AttributeError: v = float(x)
    if v != v: raise ValueError('NaN')
    return v
