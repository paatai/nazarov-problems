# Curated by Paata Ivanisvili
# Hostile audit A: the factor T of Theorem 3 (binomial tail) and the constants 100K, 25K, 12/25.
from mpmath import mp, mpf, binomial, sin, pi, exp, log, asin
mp.dps = 60
def tail(d, q):  # P(Bin(4d-1,q) >= d)
    M = 4*d-1
    return sum(binomial(M, i)*q**i*(1-q)**(M-i) for i in range(d, M+1))
bad = 0
for d in (80, 81, 120):
    K_L = mpf(d-1)/2           # K*Lambda_1 with d = ceil(2 K Lambda_1) => K Lambda_1 in ((d-1)/2, d/2]
    m = max(1-tail(d, mp.cos(x/2)**2) for x in [mpf(j)*pi/40 for j in range(0, 21)])
    if not m <= exp(-mpf(d)/2): bad += 1
    for j in range(1, 40):
        x = pi-mpf(j)*pi/80; q = mp.cos(x/2)**2
        if not tail(d, q) <= (16*q)**d: bad += 1
    print("d=%d: sup_{|x|<=pi/2}(1-T) = %s <= e^{-d/2} = %s" % (d, mp.nstr(m, 5), mp.nstr(exp(-mpf(d)/2), 5)))
print("violations:", bad)
for A in (2, 3, 7):
    K = 2*A*A; c3 = mpf(1)/(200*K)
    assert 8*c3 == mpf(1)/(25*K) and 2*c3 == mpf(1)/(100*K) and K*2*c3 <= mpf(1)/10
    # Lambda_1 <= N1/(25K), d <= 2K Lambda_1+1 <= 3K Lambda_1 (K Lambda_1 >= 40): 4d <= 12 K Lambda_1 <= 12 N1/25
    assert K*5 >= 40 and 12*K*8*c3 == mpf(12)/25
print("constants of Section 6: ok")
