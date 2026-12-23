# Curated by Paata Ivanisvili
"""Fixed mubar with c_1 != 0, fixed K, M -> infinity: cost ~ (2 M |c_1|)^n / prod(K) (leading term of the determinants; heuristic in the audit).  Check with 120 digits."""
from mpmath import mp, mpf, mpc, matrix, det, exp, pi, sqrt, conj
mp.dps = 120
def cost(at, K):
    m = max(K); mu = [sum(w*exp(-2j*pi*q*t) for w, t in at) for q in range(m+1)]; d = [mpc(1)]
    for q in range(1, m+1): d.append(-mpf(2)/q*sum(j*mu[j]*d[q-j] for j in range(1, q+1)))
    B = lambda J: matrix([[sum(d[j-i]*conj(d[k-i]) for i in range(min(j, k)+1)) for k in J] for j in J])
    return sqrt((det(B(K))/det(B([k-1 for k in K]))).real)
bar = [(mpf('0.5'), mpf('0.03')), (mpf('0.3'), mpf('0.31')), (mpf('0.2'), mpf('0.77'))]; c1 = abs(sum(w*exp(-2j*pi*t) for w, t in bar))
for K in ((2, 3, 7), (1, 4), (3, 5, 6, 8)):
    p = 1
    for k in K: p *= k
    print('K =', K, ' cost / ((2M|c_1|)^n/prod K):', [float(cost([(M*w, t) for w, t in bar], K)/((2*M*c1)**len(K)/p)) for M in (mpf(10)**3, mpf(10)**5, mpf(10)**7)])
