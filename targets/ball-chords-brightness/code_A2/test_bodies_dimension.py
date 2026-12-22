"""Curated by Paata Ivanisvili
Test of Lemmas 1-3 of constructor_A2.md on bodies of revolution in R^{n+1} with rho^n = 1 + y, y odd (so (H1) holds, (H2) does not)."""
import numpy as np
from numpy.polynomial import polynomial as P
cn = {2: 2*np.log(2), 3: 1.5, 4: 2/3*(1+2*np.log(2)), 5: 5/3}
def body(n, co):
    t = np.linspace(1e-5, np.pi-1e-5, 400001); c, s = np.cos(t), np.sin(t)
    y = sum(v*c**j for j, v in co.items()); y1 = sum(-v*j*c**(j-1)*s for j, v in co.items())
    y2 = sum(v*(j*(j-1)*(c**(j-2) if j > 1 else 0)*s*s - j*c**j) for j, v in co.items())
    def geo(e):
        a = 1+e*y; f1 = e*y1/(n*a); f2 = e*y2/(n*a)-n*f1**2; x = f1**2
        m, o = 1+x-f2, 1-c/s*f1; B = m*o**(n-1)
        return a, x, m, o, a*(1+x)**((n+2)/2)/B, a*(1+x)**(-n/2), t+np.arctan(-f1)
    return t, s, geo(1), geo(-1)
rows = 0
print("n  coefficients            Q      eta    | D >= exp(-n c_n eta) | mean area <= bound | s_K+s_L at n_1 >= inf g")
for n in (2, 3, 4, 5):
    for co in ({1: .1}, {1: .3}, {1: .5}, {3: .1}, {1: -.1, 3: .2}, {1: .3, 3: -.1}, {1: .6, 3: -.15}, {1: .1, 5: .05}):
        t, s, (aK, xK, m, o, sK, hK, NK), (aL, xL, mL, oL, sL, hL, NL) = body(n, co)
        if min(m.min(), o.min(), mL.min(), oL.min()) <= 0: print(n, co, "not convex"); continue
        i = np.argmax(np.where(hK < 1, sK/hK, 0)); Q = (sK/hK)[i]; q = Q**(-1/n); eta = 1-q
        w = s**(n-1)/np.trapezoid(s**(n-1), t); mean = np.trapezoid(aK*np.sqrt(1+xK)*w, t)
        D = aK.min(); val = sK[i]+np.interp(NK[i], NL, sL)
        al = np.linspace(D, 1, 20001); g = (Q*al+(2-al)**(n+1)/(2-q*al)**n).min()
        r = (D >= np.exp(-n*cn[n]*eta)-1e-9, 2*mean-2 <= eta*np.log(2-np.exp(-n*eta))+1e-9 or (n+1)*q < 1, val >= g-1e-4*Q)
        print(n, str(co).ljust(22), "%.4f %.4f | %.4f %.4f %s | %.5f %.5f %s | %.4f %.4f %s" % (Q, eta, D, np.exp(-n*cn[n]*eta), r[0], 2*mean-2, eta*np.log(2-np.exp(-n*eta)), r[1], val, g, r[2])); rows += all(r)
print("all inequalities hold in", rows, "cases")
