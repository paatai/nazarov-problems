"""Curated by Paata Ivanisvili
Audit A of zygmund-exponent-3: the counting step for periodic thin holes at any number of levels (Section 6 of audit_hostile_A.md). Evidence only.
One batch of b levels, unit lambda = 1, D = Q^b. Level i (coarse to fine) has period Q^(b+1-i) and one hole of r Q^(b-i) units at an arbitrary fixed place in each period, rho = r/Q.
For random x inside a hole of the batch and random steps t in {1..N}, N = c1 D/n, c1 = 1/64: proportion of t for which x+mt avoids all holes of the batch for all 0<|m|<=n ("good steps");
and the measure kept by all n+1 shifts x+kt, relative to the density of the batch. All positions are exact integers.
"""
import random, math
rnd = random.Random(5)
def run(n, Q, b, r, nx=40, nt=60, c1=1/64):
    D = Q**b; per = [Q**(b+1-i) for i in range(1, b+1)]; hol = [(rnd.randrange(Q-r)*(p//Q), r*(p//Q)) for p in per]; N = D//(64*n)
    inh = lambda x: any((x-p) % q < l for (p, l), q in zip(hol, per)); res = []
    for _ in range(nx):
        i = rnd.randrange(b); x = rnd.randrange(D//per[i])*per[i]+hol[i][0]+rnd.randrange(hol[i][1])
        res.append(sum(all(not inh(x+m*t) and not inh(x-m*t) for m in range(1, n+1)) for t in (rnd.randint(1, N) for _ in range(nt)))/nt)
    kept = sum(1 for _ in range(1500) if (lambda x, t: all(not inh(x+k*t) for k in range(n+1)))(rnd.randrange(D), rnd.randint(1, N)))/1500
    print("n=%d Q=%d levels in the batch=%d rho=%.1e (rho n log 2n = %.4f) sum of rho = %.4f/n : good steps worst %.2f mean %.2f ; kept/density %.3f" % (n, Q, b, r/Q, r/Q*n*math.log(2*n), n*b*r/Q, min(res), sum(res)/nx, kept/(1-r/Q)**b), flush=True)
for n in (8, 16):
    Q = 2048*n*n; r = 1; run(n, Q, 1, r); run(n, Q, 4, r); run(n, Q, 32, r)                      # hypotheses of the proposition
for n in (8, 16):
    Q = 16*n*n; run(n, Q, Q//(64*n), 1)                                                           # rho = 1/Q, L = Q levels in all: the example of Section 7 of constructor_A.md (rho_j = 1/L, L of order n^2)
