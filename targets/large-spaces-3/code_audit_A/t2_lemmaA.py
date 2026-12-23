"""Lemma A on random bodies, real and complex.  K = {sum t_i v^i : ||t||_p <= 1}, p=1,2,inf, scaled into the unit ball of l^2 (Bessel).
For the vector b of the lemma the constant of (D) is the exact maximum over K; the lemma is tested with this value of c.
V is random, or the worst one for the given y (the coordinates outside S' where the second difference is kappa|y|^2)."""
from common import *
import itertools
rng = np.random.default_rng(2)


def oracle(A, p, b, cplx):
    """max of sum b_j |v_j| over v = A t, ||t||_p <= 1; returns f (exact for p=1; for real p=2,inf by enumeration of signs; a local maximum for complex p=2, which is enough)"""
    k = A.shape[1]
    if p == 1: i = np.argmax(b@np.abs(A)); return A[:, i]
    if p == 2 and not cplx:
        best = None
        for e in itertools.product([1, -1], repeat=len(b)-1):
            w = A.T@(b*np.array((1,)+e)); n = np.linalg.norm(w)
            if best is None or n > best[0]: best = (n, A@(w/n))
        return best[1]
    if p == 2:
        best = None
        for _ in range(8):
            t = rng.normal(size=k)+1j*rng.normal(size=k); t /= np.linalg.norm(t)
            for _ in range(60): v = A@t; w = A.conj().T@(b*np.exp(1j*np.angle(v))); t = w/np.linalg.norm(w)
            val = b@np.abs(A@t)
            if best is None or val > best[0]: best = (val, A@t)
        return best[1]
    best = None
    for e in itertools.product([1, -1], repeat=k):
        v = A@np.array(e); s = b@np.abs(v)
        if best is None or s > best[0]: best = (s, v)
    return best[1]


stat = {}
for trial in range(4800):
    cplx = trial % 2 == 1; p = [1, 2, np.inf][trial % 3]; m = int(rng.integers(2, 9)); k = int(rng.integers(1, 7))
    A = rng.normal(size=(m, k))+(1j*rng.normal(size=(m, k)) if cplx else 0); A = A*10**rng.uniform(-1.5, 0, (m, 1))
    if p == np.inf and cplx: continue
    if p == 1: A = A/np.linalg.norm(A, axis=0)*rng.uniform(.3, 1, k)
    elif p == 2: A = A/np.linalg.norm(A, 2)
    else: A = A/max(np.linalg.norm(A@np.array(e)) for e in itertools.product([1, -1], repeat=k))
    al = 10**rng.uniform(-3, 1, m); s = int(rng.integers(1, m+1)); S = np.zeros(m, bool); S[rng.permutation(m)[:s]] = True
    M = np.sum(al[S]**2); b = np.where(S, al, 0)/np.sqrt(M); f = oracle(A, p, b, cplx); c = min(1.0, float(b@np.abs(f)))*(1-1e-12)
    if c < 1e-3: continue
    kap, rho = consts(c); y = c/2*np.sqrt(M)*f; ph = np.exp(2j*np.pi*rng.uniform(size=m)) if cplx else rng.choice([-1, 1], m)
    Sp = S & (np.abs(y) <= al)
    for mode in range(2):
        V = al*ph*np.where(S, rng.uniform(0, 1, m)*(1-1e-12), rng.uniform(1, 1.2*rho, m))
        if mode == 1:                       # worst positions: outside S' the segment V+-y stays in 2 <= |x| <= rho (radial direction) if it fits
            u = np.where(np.abs(y) > 0, y/np.where(np.abs(y) > 0, np.abs(y), 1), 1); V = np.where(S, V, al*u*np.minimum((2+rho)/2, 2+np.abs(y)/al))
        C = mp.mpf(c); AL = [mp.mpf(a) for a in al]; VV = [mp.mpmathify(v) for v in V]; F = [mp.mpmathify(v) for v in f]
        MM = mp.fsum(a*a for a, i in zip(AL, S) if i); Y = [C/2*mp.sqrt(MM)*v for v in F]                                  # 60 digits from here on
        P0 = Psi_mp(VV, AL, C); Pp = Psi_mp([v+w for v, w in zip(VV, Y)], AL, C); Pm = Psi_mp([v-w for v, w in zip(VV, Y)], AL, C)
        q = float((P0-min(Pp, Pm))/(C**4*MM/64)); q2 = float(-(Pp+Pm-2*P0)/(C**4*MM/32)); mass = float(mp.fsum(abs(w)**2 for w, i in zip(Y, Sp) if i)/(C**4*MM/16))
        key = ('C' if cplx else 'R', p, mode); a = stat.get(key, [0, np.inf, np.inf, np.inf]); stat[key] = [a[0]+1, min(a[1], q), min(a[2], q2), min(a[3], mass)]
print('smallest value of: decrease/(c^4 m/64), -(second difference)/(c^4 m/32), mass in S\' /(c^4 m/16); each must be >= 1')
for k in sorted(stat, key=str): print('  E=%s p=%-3s %-12s tests %4d:  %.3f  %.3f  %.3f' % (k[0], k[1], 'worst V' if k[2] else 'random V', *stat[k]))
# sharpness of the constants: one coordinate, |y_1| = alpha_1 (c/2)c, all the remaining l^2 mass on indices in the region 2<|x|<rho
for c in (1., .5, .2):
    kap, rho = consts(c); al = np.array([1.0]+[1e-3]*200); f = np.r_[c, np.sqrt(1-c*c)*np.ones(200)/np.sqrt(200)]; y = c/2*f; V = np.r_[0.0, 1e-3*(2+rho)/2*np.ones(200)]
    print('  one index, c=%.1f: decrease/(c^4 m/64) = %.2f' % (c, (Psi(V, al, c)-min(Psi(V+y, al, c), Psi(V-y, al, c)))/(c**4/64)))
