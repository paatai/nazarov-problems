# Numerical tests for the additions with one author (dimension 1; evidence only, not used in any proof).
# 1. Lemma 8.4 on sums; 2. the weight of Theorem 7(c) for several p; 3. the family of Remark 6.1; 4. Remark 9.4.
import math, random
from fractions import Fraction as Fr
random.seed(28)

# ---- 1. int (sum a_Q 1_Q)^q dmu <= C_q B^(q-1) sum a_Q^q mu(Q), C_q = q for q <= 2 and q (q-1)^(q-1) for q > 2
def lemma_sums(q, depth, trials):
    worst = 0.0
    for _ in range(trials):
        leaves = 2**depth
        mu = [random.expovariate(1)**random.choice([1, 3]) for _ in range(leaves)]
        G = {}
        for d in range(depth+1):
            for i in range(2**d):
                if random.random() < 0.6: G[(d, i)] = random.expovariate(1)**random.choice([1, 2, 4])+1e-9
        if not G: continue
        def rng(Q): w = leaves >> Q[0]; return Q[1]*w, (Q[1]+1)*w
        m = {Q: sum(mu[slice(*rng(Q))]) for Q in G}
        B = max(sum(G[P]*m[P] for P in G if P[0] >= Q[0] and P[1] >> (P[0]-Q[0]) == Q[1])/(G[Q]*m[Q]) for Q in G)
        lhs = sum(mu[l]*sum(a for (d, i), a in G.items() if l >> (depth-d) == i)**q for l in range(leaves))
        Cq = q*max(1.0, (q-1)**(q-1))
        worst = max(worst, lhs/(Cq*B**(q-1)*sum(a**q*m[Q] for Q, a in G.items())))
    return worst
print("1. Lemma on sums, largest quotient of the two sides (must be <= 1):", {q: round(lemma_sums(q, 5, 300), 3) for q in (1.2, 1.5, 2, 2.5, 3, 5)})

# ---- the construction of Section 4 for n = 1: R = [q-h, q+h), D_i = [q-h 2^(1-i), q+h 2^(1-i)); cells of side 2^(-r-i) |R|
# The weights are self-similar, so averages are computed by recursion over the generations.
def weight(p, N):
    # all averages are divided by x_j (sigma) and x_j^(1-p) (w); x_{j+1} = 4 x_j
    K = 2**(N-1); e = 1.0/K; pp = p/(p-1)
    mu = [1.0]*(K+1); nu = [e**p]*(K+1)
    for j in range(K-1, -1, -1):
        mu[j] = e*3/4+e/4*e**pp+(1-e)*(3/4*e+mu[j+1])
        nu[j] = e*3/4*e**p+e/4+(1-e)*(3/4*e+4**(-p)*nu[j+1])
    # averages over the cubes R (i = 1) and R_i, 2 <= i <= N, that contain F(R); the core has the length e |R|
    def av(j, i):
        L = 1.0 if i == 1 else 2.0**(-i); core = e if i == 1 else e/2; rest = L-core
        cs = core-e/4+e/4*e**pp; cw = (core-e/4)*e**p+e/4
        return (cs+rest*(3/4*e+mu[j+1]))/L, (cw+rest*(3/4*e+4**(-p)*nu[j+1]))/L
    sup = max(av(j, i)[0]**(p-1)*av(j, i)[1] for j in range(K) for i in range(1, N+1))
    # int (A_S(sigma 1_{Q0}))^p w over the sets F(R) only; x_j |F_j| = (e/4)(1-e)^j; sigma(Q0) = mu_0
    low = sum(sum(av(j, i)[0] for i in range(1, N+1))**p*e/4*(1-e)**j for j in range(K))
    return min(mu), max(mu), sup, (low/mu[0])**(1/p)
print("2. Theorem 7(c), n = 1: p, N, min and max of mu_j (in [1,3]), sup over the chain cubes of <sigma>^(p-1)<w>, lower bound for the norm divided by N")
for p in (2, 2.5, 3, 5):
    for N in (4, 6, 8, 10):
        a, b, c, d = weight(p, N); print(f"   p={p} N={N}: {a:.3f} {b:.3f} {c:.4f} {d/N:.4f}")

# ---- 3. Remark on Lambda: exact Carleson constant of the enlarged family over all dyadic intervals of the family, n = 1
def family(N, r, k, gens):
    """intervals (left, length) of S_{N,kr} with added cubes; only the first `gens` generations of R_j"""
    s = k*r; S = set(); add = set(); cur = [(Fr(0), Fr(1))]
    for g in range(gens):
        nxt = []
        for (a, L) in cur:
            q = a+L/2; S.add((a, L))
            for i in range(2, N+1):
                h = L/2**i; S.add((q-h, h)); S.add((q, h))
            if g+1 == gens: continue
            for i in range(1, N):
                h = L/2**i; c = L/2**(s+i)
                for lo in (q-h, q+h/2):            # the two halves of D_i minus D_{i+1}
                    m = int((h/2)/c)
                    for t in range(m):
                        P = (lo+t*c, c); Pp = (P[0]+c/4, c/4); nxt.append(Pp)
                        for mm in range(1, k):
                            J = Pp[1]*2**(mm*r); add.add(((Pp[0]//J)*J, J))
        cur = nxt
    return S, add
def carleson(F):
    F = sorted(F, key=lambda Q: (Q[0], -Q[1])); best = Fr(0); st = []; tot = {}
    for Q in F:
        while st and not (Q[0] < st[-1][0]+st[-1][1]): st.pop()
        for P in st: tot[P] += Q[1]
        tot[Q] = Q[1]; st.append(Q)
    return max(tot[Q]/Q[1] for Q in tot)
print("3. Remark on Lambda, n = 1, r = 4 (two or three generations): k, N, Carleson constant of the enlarged family, bound (4/3)(k+1), largest ratio of consecutive sides (bound 2^(r+3) = 128)")
for (k, N, gens) in ((1, 3, 3), (2, 2, 2), (2, 3, 2), (3, 2, 2)):
    S, add = family(N, 4, k, gens); F = S | add
    assert not (S & add)
    srt = sorted(F, key=lambda Q: (Q[0], -Q[1])); st = []; rat = 0
    for Q in srt:
        while st and not (Q[0] < st[-1][0]+st[-1][1]): st.pop()
        if st: rat = max(rat, st[-1][1]/Q[1])
        st.append(Q)
    print(f"   k={k} N={N}: {float(carleson(F)):.4f} <= {4/3*(k+1):.4f}, ratio {rat}")

# ---- 4. one-sided operator: T = convolution with a function supported in (0,1); norm on L^2(w), w = A on (-inf,0), 1 on [0,inf)
import numpy as np
M = 600; h = 0.02; t = (np.arange(M)-M/2+0.5)*h
k = lambda u: np.where((u > 0) & (u < 1), np.sin(2*np.pi*u)*np.exp(-1/np.maximum(u*(1-u), 1e-9)), 0.0)
T = k(t[:, None]-t[None, :])*h; T0 = np.linalg.norm(T, 2)
print("4. one-sided T: A, ||T||_{L^2(w)}/||T||_{L^2} (at most sqrt 2), norm of the average over [-1,1), ((A+1)^2/(4A))^(1/2)")
for A in (1, 10, 100, 10000):
    w = np.where(t < 0, float(A), 1.0); s = np.sqrt(w)
    I = (np.abs(t) < 1); E = np.outer(I, I)*h/2
    print(f"   A={A}: {np.linalg.norm(s[:, None]*T/s[None, :], 2)/T0:.4f}  {np.linalg.norm(s[:, None]*E/s[None, :], 2):.4f}  {(A+1)/(2*math.sqrt(A)):.4f}")
