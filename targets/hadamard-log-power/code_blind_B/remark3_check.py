# Curated by Paata Ivanisvili
# Remark 3: f = sum_j a_j e(2^j theta), a_j = prod_{l != j} (2^j - 2^l)^{-1}, on the arc [-2^-K, 2^-K].
from mpmath import mp, mpf, exp, pi, factorial, quad, log
mp.dps = 80
for K in (4, 6, 8, 10):
    x = [mpf(2) ** j for j in range(1, K + 1)]
    a = []
    for j in range(K):
        v = mpf(1)
        for l in range(K):
            if l != j: v /= (x[j] - x[l])
        a.append(v)
    f = lambda t: sum(a[j] * exp(2j * pi * x[j] * t) for j in range(K))
    h = mpf(2) ** (-K)
    I_E = quad(lambda t: abs(f(t)) ** 2, mp.linspace(-h, h, 9))
    I_T = sum(v ** 2 for v in a)
    bound = mpf(2) ** (-K * (K - 1)) * (2 * pi) ** (K - 1) * exp(2 * pi) / factorial(K - 1)
    sup = max(abs(f(-h + 2 * h * k / 400)) for k in range(401))
    L = K * log(2)
    print(f"K={K:2d} ratio={mp.nstr(I_E / I_T, 5):>12s}  2^(-K^2/2)={mp.nstr(mpf(2)**(-mpf(K*K)/2), 5):>12s}"
          f"  sup_E|f|/bound={mp.nstr(sup / bound, 4)}  -log(ratio)/L^2={mp.nstr(-log(I_E / I_T) / L ** 2, 4)}")
