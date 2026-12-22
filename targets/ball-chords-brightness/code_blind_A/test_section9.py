# Random floating point tests of the pointwise inequalities of section 9 (not part of the proof).
import numpy as np
rng = np.random.default_rng(5); worst = dict(ss=9., W=9., W0=9., tr=9., q=9.)
for it in range(200000):
    d = int(rng.integers(3, 12)); m = d-1; w = rng.uniform(-.98, .98); g = np.exp(rng.uniform(-6, 1.5)); ap, am = 1+w, 1-w; sp, sm = (g/ap)**2, (g/am)**2; vp = (d*d+1)/m**2
    bp, bm = ap*(1+d/m*sp), am*(1+d/m*sm); Hp, Hm = ap*(1+sp)**(-m/2), am*(1+sm)**(-m/2); B = bm*Hp/(Hm*bp); xm = 1-Hm
    q = lambda x: np.log((1+x)/(1-x))-2*x/(1+x) if x > 0 else 0.
    worst['W'] = min(worst['W'], vp*(q(xm)-q(w))-np.log(B)); worst['W0'] = min(worst['W0'], vp*np.log(am/Hm)-np.log(B))
    if it % 20 == 0:                                        # random positive definite D_+ < 2 Dbar
        Db = np.eye(m); Db[0, 0] += d*g*g/(1-w*w); G = rng.normal(size=(m, m)); Q, _ = np.linalg.qr(G); ev = rng.uniform(0, 1, m); L = np.sqrt(np.diag(Db)); Dp = 2*(L[:, None]*(Q*ev)@Q.T*L[None, :]); Dm = 2*Db-Dp
        fp = (ap*ap+g*g)**((d+1)/2)/(ap*np.linalg.det(Dp)); fm = (am*am+g*g)**((d+1)/2)/(am*np.linalg.det(Dm)); tp, tm = fp/Hp, fm/Hm
        worst['ss'] = min(worst['ss'], (bp*(1-tp**(-1/m))+bm*(1-tm**(-1/m)))/(bp+bm)); lap = m*ap+d*g*g/ap-np.trace(Dp)              # = Delta w/m
        worst['tr'] = min(worst['tr'], (bp*(1-tp**(-1/m))-lap/m)/(bp+bm), (bm*(1-tm**(-1/m))+lap/m)/(bp+bm))
print({k: float(v) for k, v in worst.items()}, "(all must be >= 0 up to rounding)")
