# Curated by Paata Ivanisvili
"""Independent tests of the two additions made in the merge (evidence only; no proof uses them).
1. Theorem 6(a), exact rational arithmetic: r(a)^2 <= <r,r>_a for random J, k, a; strict if J is not {0,...,k-1}.
2. Proposition 8.1, exact: leading principal minors of (Delta_mn) for several a.
3. Theorem 6(b): cost for equal masses at the d-th roots of a point, d = 1,...,5, random K, against D(M,#K).
4. Lemma 8.6: Im N on the real line and in the upper half-plane; Lemma 8.5: monotonicity of V_x (mpmath, U-function).
5. Theorem 2(b): the numbers sum_i Q_mi y_i for y = (42,33,20,10,4,1), exact.
"""
from fractions import Fraction as Fr
from math import comb, factorial
import random, numpy as np, mpmath as mp
random.seed(5); rng = np.random.default_rng(5)

def coeffs(c, N):                                  # Taylor coefficients of exp(c z/(1-z)), c a Fraction
    e = [Fr(1)]
    for q in range(1, N+1): e.append(sum(j*c*e[q-j] for j in range(1, q+1))/q)
    return e
def solve(A, b):
    n = len(A); M = [r[:]+[x] for r, x in zip(A, b)]
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i and M[r][i] != 0: f = M[r][i]/M[i][i]; M[r] = [x-f*y for x, y in zip(M[r], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
bad = strict = tot = 0
for _ in range(400):
    k = random.randint(1, 14); J = sorted(random.sample(range(k), random.randint(0, k))); a = Fr(random.randint(1, 400), random.randint(5, 40)); b = coeffs(-a, k)
    G = lambda i, j: sum(b[i-m]*b[j-m] for m in range(min(i, j)+1)); L = lambda i: sum(b[:i+1])        # <L_i,L_j>_a and L_i(a)
    c = solve([[G(i, j) for j in J] for i in J], [G(i, k) for i in J]) if J else []
    ra = L(k)-sum(x*L(j) for x, j in zip(c, J)); nr = G(k, k)-sum(x*G(j, k) for x, j in zip(c, J)); full = J == list(range(k))
    tot += 1; bad += ra**2 > nr or (full and ra**2 != nr); strict += (not full) and ra**2 < nr
print("1. Theorem 6(a): %d exact cases, violations %d, strict in %d cases with J != {0,...,k-1}" % (tot, bad, strict))

def minors(a, n):
    E = coeffs(a, n+1); l = [sum(E[:m+1]) for m in range(n+1)]; H = lambda m, k: sum(E[m-q]*E[k-q] for q in range(min(m, k)+1))/(l[m]*l[k])
    A = [[H(m-1, k-1)-H(m, k) for k in range(1, n+1)] for m in range(1, n+1)]; ok = True
    for j in range(n):
        ok &= A[j][j] > 0
        for i in range(j+1, n): f = A[i][j]/A[j][j]; A[i] = [x-f*y for x, y in zip(A[i], A[j])]
    return ok
print("2. Proposition 8.1: Delta positive definite on {1,...,12}:", {str(a): minors(a, 12) for a in (Fr(1, 100), Fr(1, 2), Fr(3), Fr(20), Fr(90))})

def sexp(a, N):
    e = [mp.mpc(1)]
    for q in range(1, N+1): e.append(sum(j*a[j]*e[q-j] for j in range(1, q+1))/q)
    return e
mp.mp.dps = 60; worst = mp.mpf(-10); v = n = eq = 0
for _ in range(400):
    d = random.randint(1, 5); M = mp.mpf(random.uniform(.05, 6)); K = sorted(random.sample(range(1, 16), random.randint(1, 5))); N = max(K); w = mp.expjpi(2*random.random())
    mu = [M*mp.conj(w)**(q//d) if q % d == 0 else mp.mpc(0) for q in range(N+1)]; de = sexp([0]+[-2*t for t in mu[1:]], N)
    A = mp.matrix(len(K), N); rh = mp.matrix(len(K), 1)
    for r, k in enumerate(K):
        rh[r] = -de[k]
        for i in range(1, k+1): A[r, i-1] = de[k-i]
    y = A.H*mp.lu_solve(A*A.H, rh) if mp.norm(rh) > 0 else mp.matrix(N, 1); c2 = 1+sum(abs(t)**2 for t in y); D2 = sum(abs(t)**2 for t in sexp([0]+[2*M]*len(K), len(K)))
    n += 1; v += c2 > D2*(1+mp.mpf(10)**-30); worst = max(worst, mp.log(c2)/mp.log(D2)); eq += d == 1 and K != list(range(1, len(K)+1)) and c2 >= D2
print("3. Theorem 6(b): %d cases (d <= 5), violations %d, largest log cost^2/log D^2 = %s, equality for d = 1 and K != {1..n}: %d" % (n, v, mp.nstr(worst, 8), eq))

mp.mp.dps = 25
f = lambda z, t: mp.hyp1f1(1-z, 1, -t)
def g(z, t):                                       # g_z(t) = Gamma(1-z) U(1-z,1,t e^{-i pi})
    c = 1j*mp.pi-2*mp.euler-mp.digamma(1-z); s = mp.mpc(0); term = mp.mpc(1); h = mp.mpc(0)      # Frobenius series
    for j in range(1, 400):
        h += 1/(z-j)-mp.mpf(2)/j; term *= (z-j)*t/mp.mpf(j)**2; s -= term*h*1
        if abs(term*h) < mp.mpf(10)**-28*(1+abs(s)) and j > abs(z)+t: break
    return (c-mp.log(t))*f(z, t)+(-s*0-_reg(z, t))
def _reg(z, t):                                    # sum_j a_j(z) t^j * d/dr log a_j(r) at r = 0
    s = mp.mpc(0); a = mp.mpc(1); h = mp.mpc(0)
    for j in range(1, 500):
        a *= (z-j)*t/mp.mpf(j)**2; h += -1/(z-j)-mp.mpf(2)/j; s += a*h
        if abs(a)*(1+abs(h)) < mp.mpf(10)**-28 and j > abs(z)+t+5: break
    return s
chk = max(abs(g(z, t)-mp.gamma(1-z)*mp.hyperu(1-z, 1, mp.mpc(-t, -mp.mpf(10)**-40)))/abs(g(z, t)) for z in (mp.mpc(.3, .7), mp.mpc(-1.4, .2), mp.mpc(.45, 1.5)) for t in (.3, 1.7, 5))
def N(z, a): W = lambda z: (a*mp.diff(lambda t: g(z, t), a)+f(z, a))/g(z, a); return W(z)-W(z+1)
m1 = min(mp.im(N(mp.mpf(random.uniform(-6, 9))+mp.mpf('.0137'), mp.mpf(a))) for a in (.2, 1.5, 7) for _ in range(25))
m2 = min(mp.im(N(mp.mpc(random.uniform(-6, 9), random.uniform(.02, 6)), mp.mpf(a))) for a in (.2, 1.5, 7) for _ in range(25))
mono = all(all(y > x for x, y in zip(V, V[1:])) for V in ([mp.sqrt(t)*mp.exp(t)*abs(g(mp.mpf(x), t))**2 for t in (mp.mpf(i)/7 for i in range(1, 60))] for x in (-3.3, -.5, .4, .9, 1.2, 2.6, 5.5)))
print("4. g_z against Gamma(1-z)U(1-z,1,-t): rel. error %s; min Im N on the real line %s, in the upper half-plane %s; V_x increasing: %s" % (mp.nstr(chk, 3), mp.nstr(m1, 4), mp.nstr(m2, 4), mono))

y = [42, 33, 20, 10, 4, 1]; q = lambda k, i, m: Fr(m*(2*k-m)) if i == m else -Fr(min(i, m)*(k-max(i, m))**2, max(i, m))
S = {k: [sum(q(k, m, i)*y[i-1] for i in range(1, k)) for m in range(1, k)] for k in range(2, 8)}
print("5. k = 7:", ", ".join(map(str, S[7])), "; smallest number for k <= 6:", min(min(S[k]) for k in range(2, 7)), "> 98:", min(min(S[k]) for k in range(2, 7)) > 98)
