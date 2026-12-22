"""How much does a pair of side crests disturb the main crest?  (Section 5.3, (6.10).)

J = 1, K = 1.  All slopes of the main crest near the junction are switched off (kappa_j = 0 for j < N, kappa_N = 1),
so that the ridge would be exactly flat without the side crests.  The ridge y = y(x) of U and the slope
H'(x) = U_x(x, y(x)) are computed with enough digits to see quantities of size e^{-2 delta - 2.27 X^2}.
 - with the phase factor i of the construction the disturbance is of second order,
 - with a real factor (variant) it is of first order.
Then the smallest kappa' is found such that the profile kappa' exp(-0.02 X^2 (j-j')^2) of the text makes the ridge monotone;
the construction uses kappa' = kappa_* = exp(-4.2 X^2).
"""
from tree import *
import numpy as np, sys

class Flat(Tree):
    phase = 1
    def make_kappa(self, i):
        out = super().make_kappa(i)
        return [arb(0)]*(len(out) - 1) + [arb(1)] if i == self.J else out
    def F(self, i, z):
        if self.phase == 1 or i == 0: return super().F(i, z)
        # variant: real factor 1 in place of i
        v, d = self.G(i, z); I = acb(0, 1)
        for xl in self.x[i]:
            w = xl*self.X; f_, f1 = self.F(i - 1, -I*(z - w)); e = (z*w - w*w/2).exp(); v += self.ed*f_*e; d += self.ed*e*(-I*f1 + w*f_)
            zb = z.conjugate(); f_, f1 = self.F(i - 1, -I*(zb - w)); e = (zb*w - w*w/2).exp(); v += self.ed*(f_*e).conjugate(); d += self.ed*(e*(-I*f1 + w*f_)).conjugate()
        return v, d

def ridge(T, x):
    y = arb(0)
    for _ in range(6):
        g = T.grad(acb(x, y)); y = (y + g.imag/2); y = arb(y.mid())
    g = T.grad(acb(x, y)); return g.real, y, g.imag

def lg(v):                       # natural logarithm of |v| for extremely small v
    a = abs(v); return float(a.log().mid())

if __name__ == '__main__':
    for X2, bits, W in ((100, 2600, 12), (200, 4600, 12), (400, 8600, 12)):      # the window W only changes the side crests (they keep their symmetry)
        T = Flat(X2, 1, 1, bits=bits, W=W); X = T.Xf; dl = f(T.delta); xl = T.x[1][0]*T.X
        ts = np.arange(-2.4, 2.41, .16)*X + .013*X
        for ph in (1, 0):
            T.phase = ph; H = []; 
            for t in ts:
                h, y, chk = ridge(T, xl + arb(float(t))); H.append(h)
            L = np.array([lg(h) for h in H]); pos = [i for i, h in enumerate(H) if h > 0]
            k = int(np.argmax(L)); m1 = dl + 1.1366996*X2
            print(f"X^2={X2} factor {'i' if ph else '1'}: max log|H'| = {L[k]:.1f} at (x-x_l)/X = {ts[k]/X:.2f};  delta+1.1367X^2 = {m1:.1f}, twice = {2*m1:.1f}; sign changes of H': {sum((H[i] > 0) != (H[i+1] > 0) for i in range(len(H)-1))}", flush=True)
            # smallest kappa': H'(x) <= kappa'/X sum_k e^{-0.02X^2k^2} phi(k - t/X) / R(x), R = 1 here
            need = -1e300
            for t, h in zip(ts, H):
                if not h > 0: continue
                prof = sum(np.exp(-.02*X2*k*k)*np.exp(-(k - t/X)**2/2)/np.sqrt(2*np.pi) for k in range(-8, 9))/X
                need = max(need, lg(h) - np.log(prof))
            print(f"        smallest sufficient log kappa' = {need:.1f} = {need/X2:.3f} X^2;  text: log kappa_* = {-4.2*X2:.1f}, log(1/K) = {-4.1*X2:.1f}, -4 delta = {-4*dl:.1f}", flush=True)
