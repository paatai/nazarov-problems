"""Curated by Paata Ivanisvili.  Evidence only.  Size of the lower-bound event of Section 6 for n = 400 and thinner bands; class Sph from check_change_of_law.py."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_change_of_law.py')).read().split('print("Part 1")')[0])
n, reps, A2 = 400, 10, 6.0
S = Sph(n, 12); m = np.arange(n+1); N0 = np.array([S.N(S.field(np.ones(n+1))) for _ in range(2*reps)]); a = N0.mean()/n**2; e0 = N0.std()/np.sqrt(2*reps)/n**2
print("n=%d: mean of N/n^2 = %.5f +- %.5f, standard deviation of N = %.0f" % (n, a, e0, N0.std()), flush=True)
for rho in (.1, .2, .4):
    b = A2/rho; hi = m >= n*np.cos(rho); D1 = 2*hi.sum(); ent = D1/2*(b-np.log(1+b)); N1 = np.array([S.N(S.field(1+b*hi)) for _ in range(reps)]); eps = a-N1.mean()/n**2; e = np.hypot(e0, N1.std()/np.sqrt(reps)/n**2)
    print("  A^2=%.0f rho=%.2f dim=%d: decrease of the mean eps=%.5f +- %.5f = %.2f a sin(rho), relative entropy %.1f = %.0f eps n (+- %.0f)" % (A2, rho, D1, eps, e, eps/(a*np.sin(rho)), ent, ent/(eps*n), ent/(eps*n)*e/eps), flush=True)
