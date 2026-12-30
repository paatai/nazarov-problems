# Curated by Paata Ivanisvili
# N121, audit 3: numbers of Section 1.6 (and 0.3) of HIGHER_1.md (Theorem B, d>=6), intervals (mpmath iv).
from mpmath import iv, mp
iv.prec = 80
def data(d):
    n = d-1; I = iv.mpf; g = iv.sqrt(2)*iv.gamma(I(n+1)/2)/iv.gamma(I(n)/2); ka = iv.sqrt(2*iv.pi)*(I(1)/2-I(1)/d); c1 = (ka/2+1/iv.sqrt(2*iv.pi))*g; th = I(d)/n*(c1-I(1)/n); xi = lambda x: (I(1)/n+I(n)/d*x)/c1
    A = I(2*d)/(d-2); Int = (d*c1/n)*(xi(1)**n-xi(0)**n); Y = (A+2*xi(1)/(th-1))*Int/(1-th**(-n)); return ka-iv.sqrt(2/iv.pi), c1, th, xi(1), Y, n-Y*(1+(n-1)/th)
for d in (4, 5, 6, 7, 8, 12, 30): v = data(d); print("d=%d: kappa-sqrt(2/pi) %.4f c1 %.5f theta %.5f xi(1) %.5f Y %.4f bracket %.4f  d/n %.4f" % ((d,)+tuple(float(x.a) for x in v)+(d/(d-1),)))
bad = [d for d in range(6, 400) if not (data(d)[0].a > 0 and data(d)[2].a > 1 and data(d)[5].a > d/(d-1))]; print("6<=d<400: exceptions", bad)
