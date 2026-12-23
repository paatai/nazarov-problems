# Curated by Paata Ivanisvili
"""Tests of Lemma 8.2 of audit_hostile_A.md (all head terms of one scale are removed at once):
   B in [eta X, X], d=#B, max A <= X, psi=exp(l(H[chi_F]-nu))  ==>  cost_psi(A u B) <= 2 (e(5+2l/d)/eta)^d cost_psi(A).
Also tested: the explicit competitor v' = truncation of psi^{-1} P(theta)(psi v), P(x)=prod_{b in B}(1-x/b), satisfies all the conditions."""
import random, sys
import mpmath as mp
mp.mp.dps = 50
random.seed(int(sys.argv[1])); CASES = int(sys.argv[2])
from check_psi_core import psi_coeffs, ld, G

worst = -mp.inf; worst2 = -mp.inf
for case in range(CASES):
    q0 = random.randint(1, 3); pts = sorted(random.random() for _ in range(2*q0))
    arcs = [(mp.mpf(pts[2*i]), mp.mpf(pts[2*i+1])) for i in range(q0)]
    l = mp.mpf(random.choice([.5, 2, 6, 15, 40])); X = random.randint(2, 40); eta = random.choice([.2, .5, .8])
    lo = max(1, int(mp.ceil(eta*X))); d = random.randint(1, min(6, X-lo+1)); B = sorted(random.sample(range(lo, X+1), d)); X = B[-1]; eta = mp.mpf(B[0])/X
    A = sorted(set(random.sample(range(1, X+1), random.randint(0, min(5, X))))-set(B))
    c = psi_coeffs(arcs, l, X+1); D = lambda S: ld(c, S)
    cost2 = lambda S: D(S)-D([0]+S)
    ratio = (cost2(sorted(A+B))-cost2(A))/2
    bound = mp.log(2)+d*(1+mp.log(5+2*l/d)-mp.log(eta))
    worst = max(worst, ratio-bound); assert ratio <= bound
    # competitor
    S = [0]+A; Gr = G(c, S); e0 = mp.matrix(len(S), 1); e0[0] = 1; co = mp.lu_solve(Gr.T, e0)
    v = [sum(co[i]*(mp.conj(c[s-m]) if s >= m else 0) for i, s in enumerate(S)) for m in range(X+1)]
    Phi = [sum(c[k-m]*v[m] for m in range(k+1)) for k in range(X+1)]
    P = lambda x: mp.fprod(1-mp.mpf(x)/b for b in B)
    T = [P(k)*Phi[k] for k in range(X+1)]
    w = []                                            # psi*w = T up to degree X
    for k in range(X+1):
        w.append(T[k]-sum(c[k-m]*w[m] for m in range(k)))
    assert abs(w[0]-1) < 1e-30
    chk = [sum(c[k-m]*w[m] for m in range(k+1)) for k in range(X+1)]
    assert max([abs(chk[k]) for k in A+B]) < 1e-20
    nv = mp.sqrt(sum(abs(x)**2 for x in v)); nw = mp.sqrt(sum(abs(x)**2 for x in w))
    assert abs(mp.log(nv)-cost2(A)/2) < 1e-15
    assert mp.log(nw) >= cost2(sorted(A+B))/2-1e-20
    worst2 = max(worst2, mp.log(nw/nv)-bound); assert mp.log(nw/nv) <= bound
print("seed", sys.argv[1], "cases", CASES, ": log(cost ratio)-log(bound) <=", mp.nstr(worst, 5), "; log(||v'||/||v||)-log(bound) <=", mp.nstr(worst2, 5))
