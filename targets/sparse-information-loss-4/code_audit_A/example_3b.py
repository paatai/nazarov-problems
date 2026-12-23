# Hostile audit A, test 2 (Theorem 3(b), n=1, m=2, p=2, r=4): the weight of Section 6 for the operator D^(1,2), kernel (y1-y2)/((x-y1)^2+(x-y2)^2)^{3/2} (zero at (u,u) for all u), u=1.
# Own discretization: cells on R graded to 0, to the points p_i=2^-i (i in I) and to -p_i; lower estimate of the norm L^4(w)xL^4(w)->L^2(w) by a nonlinear power method with several starts; exact sparse operator on the test function f=sigma 1_{(-1,1)}.
# Claimed orders: ||D|| <= C J^2, ||A_{S,2}|| >= c J^3, [w]_{A_4} ~ J^5. Parameters: rho=1/4, delta=J^-2, L0=2 (the constants of the text are not needed for small J). Usage: python3 example_3b.py
import numpy as np
def weight(J, rho=.25, L0=2):
    al = 1+1.; de = J**-2.; I = range(2, J-L0+1)
    s0 = lambda x: np.where(np.abs(x) <= 2.**-J, 2.**J, np.where(np.abs(x) <= 1, np.maximum(1/(J*np.maximum(np.abs(x), 1e-300)), 2.**-J/np.maximum(x*x, 1e-300)), 1./J))
    def w(x):
        r = s0(x)**-3.
        for i in I: v = np.abs(2.**i*x-1); r = np.where(v <= rho, r*(np.maximum(v, de)/rho)**-al, r)
        return r
    return w, s0, I, de
def grid(J, I, de, rho=.25):
    b = [0]+[2.**-J*q for q in (.25, .5, .75, 1)]
    for l in range(J-1, -1, -1): b += list(2.**-(l+1)*np.array([1.125, 1.25, 1.375, 1.5, 1.625, 1.75, 1.875, 2]))
    b += [1.5, 2.2, 3.3, 5, 8, 14, 30]; b = set(b)
    for i in I:
        t = [0, de/2, de]
        while t[-1]*1.7 < rho: t.append(t[-1]*1.7)
        t.append(rho); b |= {2.**-i*(1+s*q) for q in t for s in (-1, 1)}
    b = np.array(sorted(b)); b = b[np.concatenate([[True], np.diff(b) > 1e-12*np.abs(b[1:])])]; return np.concatenate([-b[:0:-1], b])
G = np.array([-1, 0, 1])*np.sqrt(.6); WG = np.array([5, 8, 5])/18.
def run(J):
    w, s0, I, de = weight(J); b = grid(J, I, de); lo, hi = b[:-1], b[1:]; m = len(lo); hh = hi-lo; xx = ((lo+hi)/2)[:, None]+hh[:, None]/2*G; ww = (w(xx)*WG).sum(1)*hh; mid = (lo+hi)/2
    # kernel averaged over y1-cell x y2-cell at x=mid: 3x3 Gauss points, near the singularity a subdivision; the kernel is odd under y1<->y2
    Y = xx; W3 = WG; T = np.zeros((m, m, m), np.float32)
    for a in range(m):
        d1 = (mid[a]-Y)**2; S = np.zeros((m, m))
        for q in range(3):
            for s in range(3): S += WG[q]*WG[s]*(Y[:, q][:, None]-Y[:, s][None])/(d1[:, q][:, None]+d1[:, s][None]+1e-300)**1.5
        S[a, a] = 0; T[a] = S*hh[:, None]*hh[None]
    def norm(f): return (np.sum(np.abs(f)**4*ww))**.25
    best = 0; rng = np.random.default_rng(1); core = (np.abs(mid) < 1)*s0(mid); starts = [core, core*(mid > 0)]+[rng.normal(size=m)*core for _ in range(3)]
    for f in starts:
        f = f/norm(f); g = np.where(rng.random(m) < .5, f, core*rng.random(m)); g = g/norm(g)
        for it in range(40):
            o = np.einsum('aij,i,j->a', T, f, g, optimize=True); v = np.sqrt(np.sum(o*o*ww)); best = max(best, v)
            z = np.einsum('aij,a,j->i', T, o*ww, g, optimize=True)/ww; f = np.sign(z)*np.abs(z)**(1/3); f /= norm(f)
            o = np.einsum('aij,i,j->a', T, f, g, optimize=True); z = np.einsum('aij,a,i->j', T, o*ww, f, optimize=True)/ww; g = np.sign(z)*np.abs(z)**(1/3); g /= norm(g)
    fc = np.linspace(-1, 1, 1); s = s0(xx)*0+w(xx)**(-1/3.); sg = (s*WG).sum(1)*hh; A = np.zeros(m)   # sigma=w^{-1/3}; sparse family: intervals (-2^{3-i}/3, 2^{4-i}/3)
    for i in I:
        L, H = -2.**(3-i)/3, 2.*2.**(3-i)/3; ins = (mid > max(L, -1)) & (mid < min(H, 1)); A += (np.sum(sg[ins])/2.**(3-i))**2*((mid > L) & (mid < H))
    fn = np.sum(sg[np.abs(mid) < 1])**.25; nA = np.sqrt(np.sum(A*A*ww))/fn**2; Q = np.abs(mid) < 1; K = np.sum(ww[Q])/2*(np.sum(sg[Q])/2)**3
    print(f'J={J:2d} cells={m}: ||D||>={best:9.2f}  /J^2={best/J**2:6.3f}   ||A_S||>={nA:9.2f}  /J^3={nA/J**3:6.4f}   [w]>= {K:9.3g}  /J^5={K/J**5:7.4f}   ratio ||A||/||D||={nA/best:6.3f}  ratio/J={nA/best/J:7.4f}', flush=True)
if __name__ == "__main__":
    for J in (6, 8, 10, 12): run(J)
