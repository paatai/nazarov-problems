# Curated by Paata Ivanisvili
# first level in Gauss space, exact: f = exp(-al x^2/2 + b x), al, b complex; J(s) = E( P_{rho+c s} |P_s f|^2 )^q ; (log J)'' = A c^2 + 2 B c + C ; c* = largest root
from mpmath import mp, mpf, mpc, exp, log, sqrt, re
import random
from multiprocessing import Pool
mp.dps=60; h=mpf(10)**(-13)
def P(A,B,C,s): s2=1-exp(-2*s); D=1+A*s2; return A*exp(-2*s)/D,B*exp(-s)/D,C+B*B*s2/(2*D)-log(D)/2
def F(s,al,b,rho,c,q):
    A,B,C=P(al,b,mpc(0),s); A,B,C=2*re(A),2*re(B),2*re(C); A,B,C=P(A,B,C,rho+c*s); A,B,C=q*A,q*B,q*C; return re(C+B*B/(2*(1+A))-log(1+A)/2)
def cs(al,b,rho,q):
    y=[(F(h,al,b,rho,mpf(c),q)-2*F(mpf(0),al,b,rho,mpf(c),q)+F(-h,al,b,rho,mpf(c),q))/h**2 for c in (0,1,2)]; C=y[0]; A=(y[2]-2*y[1]+y[0])/2; B=(y[1]-y[0]-A)/2; d=B*B-A*C
    if A<=mpf(10)**(-20)*(abs(B)+abs(C)): return mpf(0)
    return max(mpf(0),(-B+sqrt(d))/A) if d>0 else mpf(0)
def job(a):
    q,seed=a; q=mpf(q); R=random.Random(seed); best=(mpf(-1),None)
    def ev(z):
        ar,ai,br,bi,lr=z; al=mpc(mpf(10)**ar-mpf('.4')/q if ar<-0.5 else mpf(10)**ar,ai*mpf(10)**max(ar,0)); b=mpc(br,bi); rho=mpf(10)**lr
        if 1+2*q*al.real<=0.05: return mpf(0)
        try: return cs(al,b,rho,q)
        except Exception: return mpf(0)
    for t in range(500):
        z=[R.uniform(-3,5),R.gauss(0,1)*10**R.uniform(-1,2),R.gauss(0,1)*10**R.uniform(-1,5),R.gauss(0,1)*10**R.uniform(-1,5),R.uniform(-7,.5)]; v=ev(z)
        if v>best[0]: best=(v,z)
    st=.5
    for t in range(700):
        z=[x+R.gauss(0,1)*st*(1 if i in (0,4) else .3*abs(x)+.01) for i,x in enumerate(best[1])]; v=ev(z)
        if v>best[0]: best=(v,z)
        elif t%60==59: st*=.7
    return q,best
if __name__=="__main__":
    with Pool(8) as p: R=p.map(job,[(q,s) for q in (1.1,1.25,1.5,1.75,1.9,1.97) for s in range(8)],chunksize=1)
    for q in (1.1,1.25,1.5,1.75,1.9,1.97):
        b=max((x for x in R if abs(x[0]-mpf(q))<1e-9),key=lambda x:x[1][0])[1]; print("q=%.2f: sup c* found (complex Gaussians) = %s   (q-1 = %.2f), log10 rho = %.2f"%(q,mp.nstr(b[0],6),q-1,b[1][4]))
