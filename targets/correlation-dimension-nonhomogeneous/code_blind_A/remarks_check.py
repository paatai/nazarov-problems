"""Checks for the remarks of the report (not part of the claims).
(a) general weights in Theorem 3: the pinned walk with step probabilities (alpha, 1-alpha) and reward 3/2 at zeros
    grows iff |1-2 alpha| < 1/3, with rate (9/8)*4 alpha(1-alpha) per two steps;
(b) every q > 1: reward rho = (1+2^(q-1))/2 at zeros, growth rho^2/(2 rho-1) per two steps;
(c) planar analogue: maps lam R_{+-theta} x + translation; exact count of coincidences of the projection x1+x2."""
import itertools, math
import numpy as np

def Zpin(n, rho, alpha=0.5):
    st = {0: 1.0}
    for i in range(n):
        new = {}
        for h, w in st.items():
            if h == 0: w *= rho
            new[h+1] = new.get(h+1, 0)+w*alpha
            new[h-1] = new.get(h-1, 0)+w*(1-alpha)
        st = new
    return st.get(0, 0.0)

print("(a) growth of the pinned walk per two steps, numerically (n=800->802) and predicted")
for al in (0.5, 0.45, 0.4, 0.35, 0.33, 0.25):
    g = Zpin(802, 1.5, al)/Zpin(800, 1.5, al)
    x = 4*al*(1-al)
    pred = 9/8*x
    print("  alpha=%.2f  numeric %.5f  predicted %.5f  exponential gain: %s" % (al, g, pred, pred > 1))
print("(b) reward (1+2^(q-1))/2")
for q, n in ((1.2, 6000), (1.5, 1000), (2, 400), (3, 200), (6, 100)):
    rho = (1+2**(q-1))/2
    # renewal recursion for z_k = Z_{2k} theta^k with theta = (2 rho-1)/rho^2 (avoids overflow)
    th0 = (2*rho-1)/rho**2
    m = n//2
    K = [0.0, 0.5]
    for k in range(2, m+2): K.append(K[-1]*(2*k-3)/(2*k))
    Kt = np.array([K[k]*th0**k for k in range(m+2)])
    z = np.zeros(m+2); z[0] = 1
    for k in range(1, m+2): z[k] = rho*np.dot(Kt[1:k+1], z[k-1::-1] if k-1 >= 0 else z[:0])
    print("  q=%.1f rho=%.4f growth per two steps: numeric %.6f, predicted rho^2/(2rho-1) = %.6f" % (q, rho, z[m+1]/z[m]/th0, 1/th0))

print("(c) planar analogue, lam=1/20, theta=1 rad: coincidences of x1+x2 at level n")
lam, th = 1/20, 1.0
D4 = [np.array(d) for d in itertools.product((0, .5), repeat=2)]
b = {1: np.zeros(2), -1: np.array([.25, .25])}
def R(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
for n in (2, 4):
    tot = 0; low = 0
    for w in itertools.product((1, -1), repeat=n):
        if sum(w): continue
        S = np.concatenate([[0], np.cumsum(w)[:-1]])
        pts = np.zeros(1)
        for i in range(n):
            dig = np.array([(R(S[i]*th)@(d+b[w[i]])).sum() for d in D4])*lam**i
            pts = (pts[:, None]+dig[None, :]).ravel()
        k = np.unique(np.round(pts/1e-11).astype(np.int64), return_counts=True)[1]
        tot += int((k.astype(np.int64)**2).sum()); L = int((S == 0).sum()); low += 6**L*4**(n-L)
    print("  n=%d: number of coincident pairs (same type word) = %d, predicted lower bound sum_w 6^L 4^(n-L) = %d, 8^n Z_n = %.1f" % (n, tot, low, 8**n*Zpin(n, 1.5)))

print("(d) direct evaluation of the grouped sums of Extras 1 and 2 against the closed formulas (n = 2, 4, 6)")
from scipy.optimize import brentq
def groups_sum(n, p16, p36, q):
    """sum over w in T_n and over the groups of m^q, m = p_w 2^-n * prod(multiplicity)"""
    tot = 0.0
    for w in itertools.product((16, 36), repeat=n):
        if 2*w.count(16) != n: continue
        S = 0; val = 1.0
        for a in w:
            pa = p16 if a == 16 else p36
            val *= (pa/2)**q*((2+2**q) if S == 0 else 4)
            S += 1 if a == 16 else -1
        tot += val
    return tot
D2 = math.log(2)/math.log(24)
for p16, p36 in ((0.30, 0.20), (0.26, 0.24)):                       # Extra 1, q = 2
    D = brentq(lambda x: 2*p16**2*16**x+2*p36**2*36**x-1, 0, 2)
    al = 2*p16**2*16**D
    print("  weights %.2f,%.2f: alpha=%.4f D(mu)=%.5f" % (p16, p36, al, D),
          [abs(groups_sum(n, p16, p36, 2)/(24**(-n*(D+D2))*(4*al*(1-al))**(n/2)*Zpin(n, 1.5))-1) < 1e-10 for n in (2, 4, 6)])
for q in (1.5, 3.0):                                               # Extra 2
    t = brentq(lambda t: 2**(1-2/q)*(16**(-t/q)+36**(-t/q))-1, 1e-9, 20)
    p16, p36 = 4**(-1/q)*16**(-t/q), 4**(-1/q)*36**(-t/q)
    rho = (2+2**q)/4
    print("  q=%.1f: weights %.5f,%.5f D_q(mu)=%.5f" % (q, p16, p36, t/(q-1)),
          [abs(groups_sum(n, p16, p36, q)/(24**(-n*(q-1)*(t/(q-1)+D2))*Zpin(n, rho))-1) < 1e-10 for n in (2, 4, 6)])
