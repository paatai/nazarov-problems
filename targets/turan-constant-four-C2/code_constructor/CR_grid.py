# Curated by Paata Ivanisvili
# (B.0): lower bound of d(delta)=log(2/delta)-B(delta) on [0.01,1] by monotonicity: d >= log(2/d2)-B(d1) on [d1,d2], B decreasing; 40 digits
from mpmath import mp, mpf, log, acosh, sqrt
mp.dps=40
B=lambda d:(1+d)*acosh(1/d)-sqrt(1-d*d)
N=9900; g=[mpf(1)/100+mpf(k)/10000 for k in range(N+1)]; print("end",g[-1]); b=[B(x) for x in g]
print("min of log(2/d2)-B(d1):",mp.nstr(min(log(2/g[k+1])-b[k] for k in range(N)),10)); d=mpf(1)/100; print("d at 0.01 (lower bound):",mp.nstr(sqrt(1-d*d)-d*log(2/d),8))
