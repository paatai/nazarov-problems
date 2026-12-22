# Random floating point test of the pointwise relations of section 3 (not part of a proof): random positive definite D_+, D_- with D_+ + D_- = 2 Dbar.
import numpy as np
rng = np.random.default_rng(11); w1 = w2 = w3 = 9.
for it in range(60000):
    d = int(rng.integers(3, 9)); m = d-1; w = rng.uniform(-.97, .97); ap, am = 1+w, 1-w; g = np.exp(rng.uniform(-5, 1)); sp, sm = (g/ap)**2, (g/am)**2
    Db = np.eye(m); Db[0, 0] += d*g*g/(1-w*w); Q, _ = np.linalg.qr(rng.normal(size=(m, m))); L = np.sqrt(np.diag(Db)); ev = .5+.5*rng.uniform(-1, 1, m)*rng.choice([1, .3, .1, .03]); Dp = 2*(L[:, None]*(Q*ev)@Q.T*L[None, :]); Dm = 2*Db-Dp
    fp = (ap*ap+g*g)**((d+1)/2)/(ap*np.linalg.det(Dp)); fm = (am*am+g*g)**((d+1)/2)/(am*np.linalg.det(Dm)); Hp, Hm = ap*(1+sp)**(-m/2), am*(1+sm)**(-m/2); Ap, Am = ap*(1+sp)**(d/m), am*(1+sm)**(d/m); tp, tm = fp/Hp, fm/Hm
    G4 = Ap+Am-2*(1+d*g*g/(1-w*w))**(1/m); w1 = min(w1, (Am*(1-tm**(-1/m))-G4-Ap*(tp**(-1/m)-1))/(Ap+Am)); y = fm-Hm
    if y > 0:
        v = y/Hm; E = ((1+sm)/(1+sp))**(d/m+m/2)*y*m*(1-(1+v)**(-1/m))/v-m*G4*(1+sp)**(-(d/m+m/2)); bound = Hp*(1-(1+max(E, 0)/(m*Hp))**(-m)); w2 = min(w2, bound-max(Hp-fp, 0))
        lap = m*ap+d*g*g/ap-np.trace(Dp); w3 = min(w3, (Am*(1-(1+v)**(-1/m))-(Am-am*(1+d/m*sm))+lap/m)/(Ap+Am))
print("(1.2): %.3g   (3.2): %.3g   Laplacian bound: %.3g   (all must be >= 0 up to rounding)" % (w1, w2, w3))
