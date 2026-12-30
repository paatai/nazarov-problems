# Curated by Paata Ivanisvili
# Own check (integrator) of Proposition 8.4 of the unrefereed preprint arXiv:2605.06722v1.
# Claim there: for 2<=k<=m, a product M_n of k factors D^a alpha and k factors conj(D^b alpha)
# (D = S-1, bounded shifts, total number of differences m+1-k) satisfies, for every eps>0,
#   |sum_{n<=N} M_n| <= eps*sum|D^m alpha_n|^2 + eps*sum|alpha_n|^{2m+2} + C(eps,m)   for all N>=0.
# Test 1: alpha_n = a*exp(i a n) (a fixed sequence).  Test 2: alpha_n -> 0, both conditions of the theorem hold.
import numpy as np

def D(x, j):
    for _ in range(j):
        x = x[1:] - x[:-1]
    return x

print("Test 1: alpha_n = a exp(i a n), M_n = (D^{m+1-k} alpha)_n conj(alpha_n) |alpha_n|^{2k-2}")
print(" m k    a     |M_n| (constant in n)   |D^m alpha_n|^2+|alpha_n|^{2m+2}   quotient   quotient*2*a^{m+1-k}")
for m in (2, 3, 4, 5):
    for k in range(2, m + 1):
        for a in (0.5, 0.1, 0.01):
            n = np.arange(0, 200)
            al = a * np.exp(1j * a * n)
            L = 100
            M = D(al, m + 1 - k)[:L] * np.conj(al[:L]) * np.abs(al[:L]) ** (2 * k - 2)
            assert np.max(np.abs(M - M[0])) < 1e-12 * abs(M[0]) + 1e-17 or a < 0.05
            q = abs(np.exp(1j * a) - 1)
            exactM = q ** (m + 1 - k) * a ** (2 * k)
            assert abs(abs(M[0]) - exactM) < 1e-6 * exactM or a < 0.05
            R = q ** (2 * m) * a ** 2 + a ** (2 * m + 2)
            print(f" {m} {k} {a:5.2f}   {exactM:.6e}              {R:.6e}                    {exactM/R:10.3e}   {exactM/R*2*a**(m+1-k):.4f}")

print()
print("Test 2: alpha_n = r_n exp(i phi_n), r_n = (n+4)^{-s}, phi_{n+1}-phi_n = r_n, 1/(2m+2) < s < 1/(m+k+1)")
print("Partial sums up to N: L = |sum M_n|, R1 = sum|D^m alpha_n|^2, R2 = sum|alpha_n|^{2m+2} (R1+R2 stays bounded, L tends to infinity)")
for (m, k) in ((3, 2), (4, 3), (5, 3), (5, 4)):
    s = 0.5 * (1 / (2 * m + 2) + 1 / (m + k + 1))
    Nmax = 10 ** 6
    n = np.arange(0, Nmax + m + 3, dtype=float)
    r = (n + 4.0) ** (-s)
    phi = np.concatenate(([0.0], np.cumsum(r)[:-1]))
    al = r * np.exp(1j * phi)
    M = D(al, m + 1 - k)[:Nmax] * np.conj(al[:Nmax]) * np.abs(al[:Nmax]) ** (2 * k - 2)
    cM = np.cumsum(M)
    c1 = np.cumsum(np.abs(D(al, m)[:Nmax]) ** 2)
    c2 = np.cumsum(np.abs(al[:Nmax]) ** (2 * m + 2))
    tail = lambda N: (N + 4.0) ** (1 - s * (2 * m + 2)) / (s * (2 * m + 2) - 1)
    print(f" m={m} k={k} s={s:.4f}: exponents s(m+k+1)={s*(m+k+1):.3f}<1, s(2m+2)={s*(2*m+2):.3f}>1; sum over all n of |alpha_n|^(2m+2) <= {c2[-1]+tail(Nmax):.3f}")
    for N in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, Nmax):
        print(f"    N={N:9d}  L={abs(cM[N-1]):10.4f}  R1={c1[N-1]:8.4f}  R2={c2[N-1]:8.4f}  L/(R1+R2)={abs(cM[N-1])/(c1[N-1]+c2[N-1]):8.3f}")
