"""Curated by Paata Ivanisvili
Audit A of zygmund-exponent-3: the counting step for periodic thin holes at any number of levels (Proposition A in audit_hostile_A.md). Evidence only.
One batch of b levels, unit lambda = 1, D = Q^b. Level i (coarse to fine) has period Q^(b+1-i) and one hole of r Q^(b-i) units at an arbitrary fixed place in each period, rho = r/Q.
Steps t = N/2..N, N = [c1 D/n], c1 = 1/64. For random x inside a hole of the batch: proportion of the t for which x+mt avoids all holes of the batch for all 0<|m|<=n ("good steps");
and the measure kept by all n+1 shifts x+kt, relative to the density of the batch. All positions are exact integers.
"""
import random
rnd = random.Random(5)
def run(n, Q, b, r, nx=40, nt=60):
    D = Q**b; per = [Q**(b+1-i) for i in range(1, b+1)]; hol = [(rnd.randrange(Q-r)*(p//Q), r*(p//Q)) for p in per]; N = D//(64*n)
    inh = lambda x: any((x-p) % q < l for (p, l), q in zip(hol, per)); res = []; tau = sum(Q % g == 0 for g in range(1, n+1))
    for _ in range(nx):
        i = rnd.randrange(b); x = rnd.randrange(D//per[i])*per[i]+hol[i][0]+rnd.randrange(hol[i][1])
        res.append(sum(all(not inh(x+m*t) and not inh(x-m*t) for m in range(1, n+1)) for t in (rnd.randint((N+1)//2, N) for _ in range(nt)))/nt)
    kept = sum(1 for _ in range(1500) if (lambda x, t: all(not inh(x+k*t) for k in range(n+1)))(rnd.randrange(D), rnd.randint((N+1)//2, N)))/1500
    print("n=%d Q=%d levels in the batch=%d : n rho=%.1e, n tau_n(Q)/Q=%.1e, sum of rho=%.4f/n : good steps worst %.2f mean %.2f ; kept/density %.3f" % (n, Q, b, n*r/Q, n*tau/Q, n*b*r/Q, min(res), sum(res)/nx, kept/(1-r/Q)**b), flush=True)
for n, Q in ((8, 65537), (8, 2**18), (16, 131101)):                                       # hypotheses of Proposition A hold (c0 = 2^-13)
    for b in (1, 4, 64): run(n, Q, b, 1)
for n in (64, 128, 256): run(n, n*n, max(1, n//64), 1, 20, 30)                            # beyond them: rho = 1/n^2, Q = n^2 (n^2 levels in all), the example in Section 7 of constructor_A.md
for n in (8, 16): run(n, 1024*n, 12, 1); run(n, 1024*n, 1, 2)                             # beyond them: Q = 1024 n
