# Curated by Paata Ivanisvili
# Own test of (S1), (S2) of Lemma 13 with exact pointwise values: A_x = log sup{|F(x)|^2 : int off S |F|^2 <= 1, spec F in T Sigma}/(2 pi T) = log(k_x^* (I-K^*K)^{-1} k_x)/(2 pi T); B, J = hulls of SEVERAL components.
import math, numpy as np
from flint import arb, acb, acb_mat
from exact import nodes, hull
from martin import Martin
rng = np.random.default_rng(5)
def point(S, Q, xs):                                # list of A_x*(2 pi T), spectrum in Q
    X, Y = nodes(S, hull(Q)), nodes(Q, hull(S)); n, m = len(X), len(Y); two = arb.pi()*2; K = acb_mat(n, m, [acb(0, -two*x*y).exp()*(u*v) for x, u in X for y, v in Y]); G = K.conjugate().transpose()*K
    A = acb_mat(m, m, [((acb(1) if i == j else acb(0))-G[i, j]).mid() for i in range(m) for j in range(m)]); k = acb_mat(m, len(xs), [acb(0, two*arb(x)*y).exp()*v for y, v in Y for x in xs]); z = A.solve(acb_mat(m, len(xs), [c.mid() for c in k.entries()]))
    return [math.log(abs(float(sum((k[i, j].conjugate()*z[i, j] for i in range(m)), acb(0)).real))) for j in range(len(xs))]
def build(l, g): I = []; y = 0; [I.append((y+(g[i-1] if i else 0), (y := y+(g[i-1] if i else 0)+l[i]))) for i in range(len(l))]; return I
nrm = lambda l, m=1.: list(map(float, np.array(l)*m/np.sum(l)))
w1 = w2 = -9; T = 10.
for it in range(40):
    k = int(rng.integers(3, 6)); S = build(nrm(np.exp(rng.uniform(-2.5, 0, k))), list(map(float, np.exp(rng.uniform(-6, -.7, k-1))))); N = int(rng.integers(2, 5)); Q = build(nrm(np.exp(rng.uniform(-2.5, 0, N))), list(map(float, np.exp(rng.uniform(-6, -.7, N-1)))))
    if hull(S)*hull(Q) > 3.5: continue
    TQ = [(a*T, b*T) for a, b in Q]; t = np.linspace(.04, .96, 9); xs = [float(a+(b-a)*s) for a, b in S for s in t]; A = np.array(point(S, TQ, xs))/(2*math.pi*T); A = np.maximum(A, 0); xs = np.array(xs)
    i = int(rng.integers(0, k-1)); j = int(rng.integers(i, k-1)) if i else int(rng.integers(1, k-1)) if k > 2 else 0; al, be = S[i][0], S[j][1]; ell = be-al; R = [(x, a) for x, a in zip(xs, A) if x > be]; Lf = [(al-x, a) for x, a in zip(xs, A) if x < al]
    def Eout(P, aa, bb):                             # expectation of the outward majorant (upper step function) on one side; bb = distance of x from that end
        if not P: return 0
        P = sorted(P); ps = np.array([p for p, a in P]); va = np.maximum.accumulate(np.array([a for p, a in P])[::-1])[::-1]; F = lambda s: 2/np.pi*np.arctan(np.sqrt(aa*s/(bb*(s+ell)))); e = np.r_[0, F(ps)]; return ((e[1:]-e[:-1])*va).sum()+0*va[-1]
    for x, a in zip(xs, A):
        if al < x < be: w2 = max(w2, (a-math.sqrt((x-al)*(be-x))-Eout(R, x-al, be-x)-Eout(Lf, be-x, x-al))*math.pi*T)
    p = int(rng.integers(0, N)); r = int(rng.integers(p, N)); J = (Q[p][0], Q[r][1]); rest = [q for h, q in enumerate(Q) if h < p or h > r]                 # (S1)
    b = max([0]+list(np.array(point(Q, [(c*T, d*T) for c, d in S], [float(c+(d-c)*s) for c, d in rest for s in t]))/(2*math.pi*T))) if rest else 0
    M = Martin(S); u = np.concatenate([np.interp([float(c+(d-c)*s) for s in t], *M.at(h)) for h, (c, d) in enumerate(S)]); w1 = max(w1, ((A-(J[1]-J[0])*u-b).max())*math.pi*T)
print(f'(S2): max over x, 40 random pairs (T=10) of log|F(x)| - pi T (u_B(x)+E l) = {w2:.3f};  (S1): max of log|F(x)| - pi T(|J| u_S(x)+b) = {w1:.3f}   (both must stay O(log T); log T = {math.log(T):.2f}, one interval alone gives about {point([(0,1)],[(0,T)],[.5])[0]/2-math.pi*T/2:.3f})')
