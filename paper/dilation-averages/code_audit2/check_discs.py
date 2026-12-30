# Curated by Paata Ivanisvili
# Theorem 1.3 (a), Section 3.1: is every point z of D_R outside of Q_R a core point of A'_R with the parameter delta? Brute force. Evidence only.
# On the arc L_i the set outside of A is E_i in (0,1] with |E_i cap (0,h]| <= delta h for all h (this is all that A in A(C) says about [x_i,y_i]).
import numpy as np
rng = np.random.default_rng(1)
M = 4000
def gaps(delta):                                   # saturated random patterns with |E cap (0,h]| <= delta h
    kind = rng.integers(3); E = np.zeros(M, bool); s = 0
    if kind == 0: E[int(np.ceil((1 - delta)*M)):] = True; return E            # one gap at the end
    want = (np.sin(np.arange(M)/M*2*np.pi*rng.integers(1, 40) + rng.random()*6) > rng.uniform(-1, .5)) if kind == 1 else rng.random(M) < .97
    for i in range(M):
        if want[i] and s + 1 <= delta*(i + 1): E[i] = True; s += 1
    return E
tot = bad = out = 0; worst = 0; area = 0
for delta in (.2, .35, .5, .8):
    for k in (1, 2, 3, 6):
        for fac in (1.01, 5.):
            R = 16*k*k/delta**2*fac; p = rng.dirichlet(np.ones(k)) if rng.random() < .7 else np.r_[np.full(k - 1, 1e-3), 1 - 1e-3*(k - 1)]
            al = 2*np.pi*np.cumsum(np.r_[0, p])[:-1]; E = np.array([gaps(delta) for _ in range(k)]); ell = np.sqrt(2*R + 1)/delta; n = 3000
            near = rng.random(n) < .6; ang = np.where(near, rng.choice(al, n) + rng.normal(size=n)*1.5*ell/R, rng.random(n)*2*np.pi)
            rad = R - np.minimum(rng.exponential(1.5/delta, n)*(rng.random(n) < .8), R*.9); z = rad*np.exp(1j*ang)
            dirn = np.exp(1j*(np.where(rng.random(n) < .7, ang + np.pi/2*rng.choice([-1, 1], n) + rng.normal(size=n)*2/np.sqrt(R), rng.random(n)*2*np.pi)))
            b = (z*dirn.conj()).real; ex = -b + np.sqrt(b*b - rad**2 + (R + 1)**2); e0 = -b + np.sqrt(np.maximum(b*b - rad**2 + R*R, 0))   # exit from D_{R+1}, D_R
            t = (ex - e0)*np.where(rng.random(n) < .5, 1, rng.random(n))
            # exact lengths: |e0 + tau v| = R + r has the solution tau(r); the cells ((j-1)/M, j/M] of r are intervals of tau
            c0 = (b + e0); rs = np.arange(M + 1)/M; T = -c0[:, None] + np.sqrt(c0[:, None]**2 + 2*R*rs + rs**2); T = np.minimum(np.maximum(T, 0), t[:, None])
            mid = (T[:, 1:] + T[:, :-1])/2; ph = np.mod(np.angle(z[:, None] + dirn[:, None]*(e0[:, None] + mid)), 2*np.pi)
            i = np.searchsorted(al, ph, side='right') - 1; miss = (np.diff(T, axis=1)*E[i, np.arange(M)]).sum(1); ratio = miss/np.maximum(e0 + t, 1e-300)
            # distance of z from the radial segments {r alpha_j : R <= r <= R+1}
            w = z[:, None]*np.exp(-1j*al)[None, :]; dist = np.abs(w - np.clip(w.real, R, R + 1)).min(1); Q = (rad > R - 3/delta) & (dist < ell)
            v = ratio > delta*(1 + 1e-9); tot += n; bad += v.sum(); out += (v & ~Q).sum(); worst = max(worst, (ratio[~Q]/delta).max())
            g = R*np.sqrt(rng.random(200000)); g = g*np.exp(2j*np.pi*rng.random(200000)); wg = g[:, None]*np.exp(-1j*al)[None, :]
            a = ((np.abs(g) > R - 3/delta) & (np.abs(wg - np.clip(wg.real, R, R + 1)).min(1) < ell)).mean()*np.pi*R*R; area = max(area, a/(17*k/delta**2*np.sqrt(R)))
print('segments tested: %d; not core points: %d; of these outside of Q_R: %d' % (tot, bad, out))
print('largest (missing part)/(delta length) for z outside of Q_R: %.12f (allowed: 1)' % worst)
print('largest |Q_R| / (17 q R): %.3f' % area)
