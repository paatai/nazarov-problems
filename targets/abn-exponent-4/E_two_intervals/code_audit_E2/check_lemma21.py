# Curated by Paata Ivanisvili
# Own check of the constants in Lemma 21 (middle part, far part, windows), of Lemma 20, and of (17.1) for pieces at arbitrary distances.
import numpy as np
from martin import Martin
from check_lemma17 import setup, lhs, Xi, rng
from check_lemma14 import major
a = lambda D: 2*np.sqrt(D*(1+D))/(1+2*D)
w2 = .0778; print('middle: (1+w^2)(1-w^2)^(-7/2) =', (1+w2)*(1-w2)**-3.5, '-> divided by pi:', (1+w2)*(1-w2)**-3.5/np.pi, '; .08/(.08+.95) =', .08/1.03, '; windows (.998r,r] between .07 and .08:', np.log(.08/.07)/-np.log(.998))
om = lambda s, l: 2/np.pi*np.arctan(np.sqrt(s/(s+l)))
for l in (.95, 1.0, 1.05, 1.1):
    r = .0698; s = r*np.exp(np.linspace(0, np.log(1e9), 2000001)); F = om(s, l); D = 1/a(s/1.06); val = F[0]*D[0]+((F[1:]-F[:-1])*(D[1:]+D[:-1])/2).sum()+(.5-F[-1])*1; print(f'far: l={l}: omega(r)/a(r/1.06) + int omega\' /a = {val:.5f}, half of it {val/2:.5f} (claim <= .41)')
nod = [.0698, .09, .12, .17, .25, .4, .7, 1.5, 5]; T = [om(nod[0], .95)/a(nod[0]/1.06)]+[(om(nod[i+1], .95)-om(nod[i], .95))/a(nod[i]/1.06) for i in range(8)]+[(.5-om(5, .95))/a(5/1.06)]; print('upper sum of the text:', [round(float(x), 4) for x in T], sum(T))
print('the same start with a gap smaller by q=1e-4 changes the value by', om(.0698, .95)/a(.0697/1.06)-T[0])
w = 0                                               # Lemma 20: K(P) <= (1/pi + C sqrt(p/r1)) p
for it in range(1500):
    k = rng.integers(1, 7); l = np.exp(rng.uniform(-6, 0, k)); l /= l.sum(); g = np.exp(rng.uniform(-6, 4, k)); g[0] = np.exp(rng.uniform(0, 12)); P = [(float(x), float(y)) for x, y in zip(g, l)]; w = max(w, (major(P)[0]-1/np.pi)*np.sqrt(g[0]))
print(f'Lemma 20 (p=1): max of (K(P)-1/pi)*sqrt(r1) = {w:.3f} (must be bounded; the proof gives C = (1/2-1/pi)*sqrt(2e) = {(.5-1/np.pi)*np.sqrt(2*np.e):.3f})')
wm, wf = -9, -9; cmin = 9
for it in range(3000):                              # (17.1): pieces at all distances e^-12 .. e^3; main terms only
    ell = float(rng.uniform(.95, 1.05)); q = float(np.exp(rng.uniform(-11, -4))); kR, kL = rng.integers(1, 6), rng.integers(0, 4)
    mk = lambda k, m: [(float(np.exp(rng.uniform(-12, 3))), float(x)) for x in (lambda z: m*z/z.sum())(np.exp(rng.uniform(-5, 0, k)))]
    fr = rng.uniform(.3, 1) if kL else 1; PR, PL = mk(kR, q*fr), mk(kL, q*(1-fr)) if kL else []; T, M, XR, XL, IR, IL = setup(PR, PL, ell); v, R, L = lhs(T, M, IR, IL, ell, ell*np.linspace(.01, .99, 99)); loss = .5*(ell+q)-v.max()
    far = sum(l for P, I in ((PR, IR), (PL, IL)) for (g, l), (x, y) in zip(P, I) if x > 20*np.sqrt(q) and x > .02); tot = loss/q; cmin = min(cmin, loss/(.05*(XR+XL)+1e-300))
    if far > .95*q: wf = max(wf, -loss/q)
print(f'(17.1): 3000 random sets, pieces at distances e^-12 to e^3: min of [ (|B|+q)/2 - max_x(u_B+E u~) ]/(.05(Xi_R+Xi_L)) = {cmin:.3f} (>= 1 would mean (14.1) without error terms at every distance); if 95% of the mass is far: gain at least {-wf:.3f} q (claim .02 q)')
