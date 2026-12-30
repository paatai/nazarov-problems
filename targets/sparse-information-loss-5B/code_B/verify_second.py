# Curated by Paata Ivanisvili
# Second, independent evaluation of (C1)-(C3) at random points with 30-digit arithmetic, written from the statement of Lemma 14 only
# (R_n by symbolic differentiation of p_n; Taylor coefficients [rho^n]F_j by mpmath.taylor / Cauchy sums; b_n from the closed form of Theta).
import json, random, mpmath as mp
mp.mp.dps=30
z=json.load(open('cert_i1.json')); gam=[[mp.mpf(t) for t in r] for r in z['gamma']]; lam=[mp.mpf(1)/4,mp.mpf(1),mp.mpf(3),mp.mpf(9)]; L=[1]+[1+4*t for t in lam]
al=mp.mpf(7)/5; be=2*mp.sqrt(2)-(1+mp.sqrt(2))*al
def Theta(y):
    P=mp.sqrt(5)/2*mp.sqrt((6+2j)/mp.mpf(5))*mp.sqrt(1-y*5/(6+2j))*mp.sqrt((6-2j)/mp.mpf(5))*mp.sqrt(1-y*5/(6-2j)); S=mp.sqrt(3-2*y+2*P)
    return al*S/(2*P)+be*(2-3*y+2*P)/(4*P*S)
def cauchy(f,rad,K,nmax):     # Taylor coefficients by the trapezoidal rule on |z|=rad
    v=[f(rad*mp.expjpi(mp.mpf(2)*k/K)) for k in range(K)]
    return [mp.re(mp.fsum(v[k]*mp.expjpi(-mp.mpf(2)*k*n/K) for k in range(K)))/K/rad**n for n in range(nmax+1)]
NM=120; T=cauchy(Theta,mp.mpf(1),512,NM); th=mp.mpf(1); b=[]
for n in range(NM+1):
    if n: th*=(n-mp.mpf(1)/2)/n
    b.append(T[n]/th)
print('b_0..b_5',[mp.nstr(t,8) for t in b[:6]],'b_100',mp.nstr(b[100],5))
r=mp.mpf(9)/10
def c(n,j):
    if n==0: return mp.mpf(0)
    return r**n*gam[n-1][j] if n<=24 else (r**n if j==0 else mp.mpf(0))
p=lambda n,v:(mp.mpf(1) if n==0 else b[n]+mp.fsum(c(n,j)*(1-mp.exp(-lam[j]*v)) for j in range(4)))
random.seed(1); m1=(mp.inf,)
for n in range(1,31):
    for v in [mp.mpf(0),mp.mpf(".024")]+[mp.mpf(10)**random.uniform(-3,2) for _ in range(5)]:
        d1=mp.diff(lambda t:p(n,t),v,1,direction=1 if v==0 else 0,h=mp.mpf(10)**-8); d2=mp.diff(lambda t:p(n,t),v,2,direction=1 if v==0 else 0,h=mp.mpf(10)**-6) if v>0 else mp.mpf(0)
        R=4*v*d2+(2-v)*d1+n*(p(n-1,v)-p(n,v)); m1=min(m1,(R/r**n,n,v))
print('(C1) smallest R_n/r^n found:',mp.nstr(m1[0],6),'n =',m1[1],'v =',mp.nstr(m1[2],4))
print('(C3)',mp.nstr(max(n*abs(b[n-1]-b[n])/r**n for n in range(26,NM+1)),6))
def W(y,q):
    F=lambda j:(lambda rho:(1-rho**2)*L[j]*((1-q)*(1-rho*y)+q*L[j]*(1-rho**2))**mp.mpf(-1.5)); K=360; co=[cauchy(F(j),mp.mpf('.97'),K,NM) for j in range(5)]
    return mp.fsum(b[n]*co[0][n]+mp.fsum(c(n,j)*(co[0][n]-co[j+1][n]) for j in range(4)) for n in range(NM+1))
pts=[(mp.mpf('.42'),mp.mpf('1e-5')),(mp.mpf(1),mp.mpf(0)),(mp.mpf(-1),mp.mpf('.05'))]+[(mp.mpf(random.uniform(-1,1)),mp.mpf(10)**random.uniform(-3,0)) for _ in range(5)]
for y,q in pts: print('W(%s,%s) = %s'%(mp.nstr(y,5),mp.nstr(q,5),mp.nstr(W(y,q),10)))
