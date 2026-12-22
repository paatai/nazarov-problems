from fractions import Fraction as F
import itertools, random
def f(u,v):
    au,av=abs(u),abs(v); a,b=max(au,av),min(au,av)
    if a>=1: return 1-2*abs(u+v)
    if u*v>=0: return -a-b-a*b
    if b<=F(1,2): return (a-b)*(1/(1-b)-2)
    return (2*a-1)*(2*b-1)
def H(u,v):
    x,y=(u+v)/2,(u-v)/2
    return (1 if abs(y)>=1 else 0)-4*abs(x)
# biconcavity and f>=H on a rational lattice
n=24; G=[F(k,n) for k in range(-2*n,2*n+1)]
bad=0; badH=0
for v in G:
    for i in range(1,len(G)-1):
        if 2*f(G[i],v)<f(G[i-1],v)+f(G[i+1],v): bad+=1
        if 2*f(v,G[i])<f(v,G[i-1])+f(v,G[i+1]): bad+=1
    for u in G:
        if f(u,v)<H(u,v): badH+=1
print('violations of concavity on lattice 1/24:',bad,' f<H:',badH)
c=F(7,12)
A=lambda s: F(1,2)*f(c+s,F(0))+f(c-s,F(0)); B=lambda s: F(1,2)*f(c,s)+f(c,-s)
S=[F(k,480) for k in range(-1200,1201)]
print('max A',max(A(s) for s in S),' max B',float(max(B(s) for s in S)),' -2/3=',-2/3, ' A at 5/12,1/2,7/12:',A(F(5,12)),A(F(1,2)),A(F(7,12)))
t=F(3,5); s=1-t; print('B formula check',B(s),F(3,4)-(29*t+10/t)/24)
print('290>289:',290>289,' 3/4-17/12=',F(3,4)-F(17,12))
# (ii)
P1=(F(13,24),F(11,24)); P2=(F(1,24),F(1,8)); print('midpoint',(P1[0]+P2[0])/2,(P1[1]+P2[1])/2,' ratio',(P1[1]-P2[1])/(P1[0]-P2[0]))
uv=lambda P:(P[0]+P[1],P[0]-P[1]); print(uv(P1),uv(P2)); print('sum bound',F(1,2)*(1-4*P1[0])-F(5,66),-F(29,44),-F(2,3)+F(1,132))
# is the lower bound consistent with f (upper bound for U)?
print('upper bound f at these points:',F(1,2)*f(*uv(P1))+f(*uv(P2)))
