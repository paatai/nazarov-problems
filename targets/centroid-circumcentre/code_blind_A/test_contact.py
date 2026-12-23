# Theorem 3: random contact sets P at height -sigma with barycentre on the axis, K = conv(P u points of the unit ball).
# Lemma 2: S(Q) = integral_{bd Q} h_C dS >= (rho/R)|Q| for Q in the ball of radius R, C = conv{q_j}, |q_j| = rho, 0 in conv.
# Usage: python3 test_contact.py [random] [climb] [family] [lemma]   (no argument: everything)
import numpy as np, math, sys
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from bodies import centroid
from constants import c
rng = np.random.default_rng(5)

def balanced(m, n):
    """m unit vectors in R^n with 0 in their convex hull (for m <= n in a random subspace of dimension m-1)"""
    if 2 < m <= n: return balanced(m, m-1)@np.linalg.qr(rng.normal(size=(n, m-1)))[0].T
    while True:
        q = rng.normal(size=(m, n)); q /= np.linalg.norm(q, axis=1)[:, None]
        if m == 2: q[1] = -q[0]; return q
        if n == 1:
            if q.min() < 0 < q.max(): return q
            continue
        r = linprog(np.zeros(m), A_eq=np.r_[q.T, np.ones((1, m))], b_eq=np.r_[np.zeros(n), 1], bounds=[(0, None)]*m, method='highs')
        if r.status == 0: return q

def random_bodies():
    for d in (2, 3, 4):
        cd = float(c(d)); n = d-1; worst = -9; N = {2: 300, 3: 250, 4: 80}[d]
        for _ in range(N):
            s = rng.choice([0, 0, rng.uniform(0, .95)]); m = 2 if n == 1 else rng.integers(2, n+3); q = balanced(m, n)
            P = np.c_[q*math.sqrt(1-s*s), np.full(m, -s)]
            k = rng.integers(2, 30); X = rng.normal(size=(k, d)); X /= np.linalg.norm(X, axis=1)[:, None]; X *= (rng.random(k)**(rng.choice([0, .1, .5])))[:, None]
            if rng.random() < .8: X[:, -1] = np.abs(X[:, -1])
            if n > 1 and rng.random() < .5: X[:, 1:-1] *= np.exp(-4*rng.random())*X[:, -1:]
            g, V, H = centroid(np.r_[P, X]); worst = max(worst, g[-1]/cd)
        print('d=%d  random bodies: max (height of centroid)/c_d = %.4f' % (d, worst), flush=True)

def climb(d, P, k, steps, thin):
    """hill climbing over the free points for sigma = 0: can c_d be exceeded?"""
    cd = float(c(d)); X = rng.normal(size=(k, d)); X[:, -1] = np.abs(X[:, -1])+.3
    if thin: X[:, 1:-1] *= .15
    X /= np.maximum(1, np.linalg.norm(X, axis=1))[:, None]; f = centroid(np.r_[P, X])[0][-1]; st = .2
    for it in range(steps):
        Y = X.copy(); i = rng.integers(k); Y[i] += st*rng.normal(size=d)*rng.choice([1, .1]); Y[i] /= max(1, np.linalg.norm(Y[i]))
        if rng.random() < .1: Y[:, 1:-1] *= .97
        try: fy = centroid(np.r_[P, Y])[0][-1]
        except Exception: continue
        if fy > f: X, f = Y, fy
        if it % 400 == 399: st *= .8
    return f/cd, np.abs(X[:, 1:-1]).max()

def climb_all():
    for name, P in (('P={+-e1}', np.array([[1., 0, 0], [-1, 0, 0]])), ('P=triangle', np.array([[math.cos(a), math.sin(a), 0] for a in (0, 2*math.pi/3, 4*math.pi/3)]))):
        for thin in (0, 1): print('d=3 hill climbing', name, 'thin start' if thin else 'fat start', ' best/c_3 = %.4f  half thickness %.3f' % climb(3, P, 14, 1500, thin), flush=True)

def family():
    """near-extremal bodies for d = 3, 4: hull of (+-rho, 0, -sigma) and {|y| <= eps (t+sigma), t >= h} in the ball, h = ((d+1)c_d+sigma)/d"""
    for d in (3, 4):
        cd = float(c(d)); D = [np.array([1.]), np.array([-1.])] if d == 3 else [np.array([math.cos(a), math.sin(a)]) for a in np.arange(12)*math.pi/6]
        for sg, eps in ((0, (.3, .1, .03, .01)), (.05, (.01,)), (.2, (.01,)), (.4, (.01,))):
            h = ((d+1)*cd+sg)/d; rho = math.sqrt(1-sg*sg)
            if h >= 1: continue
            for e in eps:
                X = [np.r_[s*rho, np.zeros(d-2), -sg] for s in (1, -1)]
                for a in np.linspace(-math.acos(h), math.acos(h), 40):
                    for u in D:
                        p = np.r_[math.sin(a), e*(math.cos(a)+sg)*u, math.cos(a)]; X.append(p/np.linalg.norm(p))
                print('d=%d sigma=%.2f eps=%.2f: height/c_d = %.5f' % (d, sg, e, centroid(np.array(X))[0][-1]/cd), flush=True)

def lemma2():
    for n in (2, 3):
        worst = 9
        for _ in range(200):
            m = rng.integers(2, n+3); q = balanced(m, n)*rng.uniform(.2, 2); rho = np.linalg.norm(q[0])
            X = rng.normal(size=(rng.integers(n+1, 25), n)); X /= np.linalg.norm(X, axis=1)[:, None]; X *= np.exp(-3*rng.random(n)); X *= rng.uniform(.3, 2)/np.linalg.norm(X, axis=1).max()
            H = ConvexHull(X); R = np.linalg.norm(X, axis=1).max(); M = 0
            for s, eq in zip(H.simplices, H.equations):
                E = X[s[1:]]-X[s[0]]; ar = math.sqrt(max(0, np.linalg.det(E@E.T)))/math.factorial(n-1); M += ar*max(0, (q@eq[:-1]).max())
            worst = min(worst, M/((rho/R)*H.volume))
        print('Lemma 2, n=%d: min of left/right = %.4f (must be > 1)' % (n, worst), flush=True)

if __name__ == '__main__':
    parts = {'random': random_bodies, 'climb': climb_all, 'family': family, 'lemma': lemma2}
    for a in sys.argv[1:] or parts: parts[a]()
    print('finished')
