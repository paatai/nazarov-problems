# Curated by Paata Ivanisvili
"""Third reading (recorder): exact check, a rational, of the reduction "(b) implies (a)" as it stands on the sheet N134, item (12):
M=G+wG+Gw-l l^T with w_k=0, w_{k-j}=e_{j-1}/phi_j; the entry of G^{-1}MG^{-1} at (k-i,k-j) is 0 for ij=0 and lam_i lam_j Delta_{i-1,j-1} otherwise,
lam_j=e_{j-1}e_j/phi_j; and |r|^2-r(a)^2 = x^T M x > 0 for random J, x = coefficients of the residual r."""
import random
from flint import fmpq, fmpq_mat
random.seed(7)


def coef(a, N, sg):
    b = [fmpq(1)]
    for j in range(1, N+1):
        s, c, x = fmpq(0), fmpq(1), fmpq(1)
        for i in range(1, j+1): x = x*sg*a/i; s += c*x; c = c*(j-i)/i
        b.append(s)
    return b


for t in range(60):
    k = random.randint(1, 12); a = fmpq(random.randint(1, 90), random.choice([1, 4, 9, 30])); d, ph = coef(a, k+1, -1), coef(a, k+1, 1); n = k+1
    e = [sum(ph[:i+1], fmpq(0)) for i in range(k+2)]; l = [sum(d[:i+1], fmpq(0)) for i in range(n)]
    G = [[sum((d[i-m]*d[j-m] for m in range(min(i, j)+1)), fmpq(0)) for j in range(n)] for i in range(n)]
    H = [[sum((ph[i-m]*ph[j-m] for m in range(min(i, j)+1)), fmpq(0)) for j in range(k+2)] for i in range(k+2)]
    Dl = lambda i, j: H[i][j]/(e[i]*e[j])-H[i+1][j+1]/(e[i+1]*e[j+1]); w = [fmpq(0)]*n
    for j in range(1, k+1): w[k-j] = e[j-1]/ph[j]
    M = fmpq_mat([[G[i][j]*(1+w[i]+w[j])-l[i]*l[j] for j in range(n)] for i in range(n)]); Gi = fmpq_mat(G).inv(); X = Gi*M*Gi
    for i in range(n):
        for j in range(n):
            v = X[k-i, k-j]; lam = lambda q: e[q-1]*e[q]/ph[q]
            assert v == (0 if i*j == 0 else lam(i)*lam(j)*Dl(i-1, j-1)) and Gi[i, j] == H[k-i][k-j]
    J = sorted(random.sample(range(k), random.randint(0, k-1))); x = [fmpq(0)]*n; x[k] = fmpq(1)
    if J:
        c = fmpq_mat([[G[i][j] for j in J] for i in J]).solve(fmpq_mat([[G[i][k]] for i in J]))
        for q, i in enumerate(J): x[i] = -c[q, 0]
    xv = fmpq_mat([[v] for v in x]); nr = (xv.transpose()*fmpq_mat(G)*xv)[0, 0]; ra = sum((p*q for p, q in zip(x, l)), fmpq(0)); assert nr-ra*ra == (xv.transpose()*M*xv)[0, 0] and nr > ra*ra
print("exact for 60 random (k,J,a), k<=12: block form of G^{-1}MG^{-1}, G^{-1}, and |r|^2-r(a)^2=x^T M x>0")
