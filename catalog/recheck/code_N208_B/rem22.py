import mpmath as mp
mp.mp.dps=30
exec(open('refute.py').read().split('# 1. exhaustive')[0].replace('mp.mp.dps=50','mp.mp.dps=30'))
w0=mp.findroot(lambda w: mp.sqrt(2)*w*I(1/(2*w))-mp.mpf(1)/2,0.8957); print("w0 =",w0)
Jold=lambda x: mp.sqrt(2)*w0*I((1-x)/w0)
xs=[mp.mpf(1)/2+mp.mpf(k)/400 for k in range(1,200)]+[1-mp.mpf(10)**-k for k in range(3,18)]
print("min J_old/J on (1/2,1):",mp.nstr(min(Jold(x)/J(x) for x in xs),12)," 0.997 J_old/J near 1:",mp.nstr(mp.mpf('0.997')*Jold(1-mp.mpf(10)**-12)/J(1-mp.mpf(10)**-12),10)," sign change of 0.997J_old-J at x =",mp.nstr(mp.findroot(lambda x: mp.mpf('0.997')*Jold(x)-J(x),0.57),8))
xQ=mp.findroot(lambda x: mp.diff(Q,x),0.528); print("Q'(x)=0 at",mp.nstr(xQ,10),"-> x+y =",mp.nstr(2*xQ,10))
# (3.12): the printed bound with Q at the right end point, example of a wrong monotonicity step
print("Q(9/16)=",mp.nstr(Q(mp.mpf(9)/16),10),"> Q(5/8)=",mp.nstr(Q(mp.mpf(5)/8),10))
# (Jlower) ratio
print("min J(1-x)/(x sqrt(log(w1/x))) on (0,1/64]:",mp.nstr(min(J(1-x)/(x*mp.sqrt(mp.log(w/x))) for x in [mp.mpf(1)/64*mp.mpf(10)**(-mp.mpf(k)/10) for k in range(0,150)]),8))
# majority: E sqrt(w_A) and E w_A^{p/2}, n odd
for n in (3,5,9,101,10001):
    N=mp.mpf(2)**n; b=2*mp.binomial(n,(n-1)//2)/N
    print("majority n=%d: E sqrt w = %s, E w^{0.45} = %s (p=0.9)"%(n,mp.nstr(b*mp.sqrt(mp.mpf(n+1)/2),8),mp.nstr(b*(mp.mpf(n+1)/2)**mp.mpf('0.45'),8)))
