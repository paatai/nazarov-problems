# Curated by Paata Ivanisvili
# Deep check N112 (reader A): column "End" of the table l. 3431-3458 against a_n = (n/2)log(pi(n+2)) - log Gamma(1+n/2) - 1.2296 n (ball arithmetic)
from flint import arb, fmpq, ctx
ctx.prec = 160
end = '15.206 15.390 15.574 15.758 15.942 16.126 16.310 16.495 16.679 16.863 17.048 17.232 17.417 17.601 17.786 17.971 18.155 18.340 18.525 18.710 18.895 19.080 19.264 19.449 19.634 19.820'.split()
ok = True
for n, e in zip(range(90, 116), end):
    a = arb(fmpq(n, 2))*(arb.pi()*(n+2)).log() - arb(fmpq(n, 2)+1).lgamma() - arb(fmpq(12296, 10000))*n
    E = arb(fmpq(int(e.replace('.', '')), 1000)); good = a < E; ok &= bool(good)
    print(n, a.str(8), e, bool(good), 'slack', (E-a).str(3))
print('every printed end point is >= a_n:', ok)
