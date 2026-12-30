# Curated by Paata Ivanisvili
# Test of the addendum (Proposition A.1): (1) the derivative of K_E(x,x) when the first component moves is |K(a_1,x)|^2-|K(b_1,x)|^2;
# (2) hypothesis (END) and (3) the conclusion |p(0)|^2 <= polynomial constant, on random lists and sets. Evidence only. 50 digits.
import mpmath as mp, random
mp.mp.dps=50; random.seed(7)
def kernel(lam,E):
    n=len(lam); G=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            w=1j*(lam[i]-lam[j]); G[j,i]=sum((b-a) if i==j else (mp.exp(w*b)-mp.exp(w*a))/w for a,b in E)   # <f_i,f_j>
    Gi=G**-1; f=lambda x: mp.matrix([mp.expj(l*x) for l in lam])
    def K(x,y):
        u,v=f(x),f(y); return sum(u[i]*Gi[i,j]*mp.conj(v[j]) for i in range(n) for j in range(n))
    return K
err=0; low={}; viol=-10
for t in range(260):
    m=random.choice([1,2,3,4]); n=m+1; s=random.choice([.5,1,1.5,2,2.5,3,5]); lam=[mp.mpf(random.random()) for _ in range(n)]
    if random.random()<.4: lam=[mp.mpf(0)+mp.mpf(j)/1000 if random.random()<.5 else mp.mpf(1)-mp.mpf(j)/1000 for j in range(n)]
    r=max(lam)-min(lam)
    if r<mp.mpf('.01'): continue
    lam=[l*s*m/r for l in lam]; k=random.choice([2,3]); c=sorted(mp.mpf(random.uniform(.05,1)) for _ in range(2*k)); c[-1]=mp.mpf(1)
    E=[(c[2*i],c[2*i+1]) for i in range(k)]
    if min(b-a for a,b in E)<.004 or min(E[i+1][0]-E[i][1] for i in range(k-1))<.004: continue
    K=kernel(lam,E); a1,b1=E[0]; xs=[a1*i/40 for i in range(41)]; x=max(xs,key=lambda y: mp.re(K(y,y)))
    if t<25:
        h=mp.mpf(10)**-12; K1=kernel(lam,[(a1+h,b1+h)]+E[1:]); d=mp.re(K1(x,x)-K(x,x))/h; e=abs(K(a1,x))**2-abs(K(b1,x))**2; err=max(err,abs(d-e)/(1+abs(e)))
    q=float(mp.log(abs(K(a1,x)))-mp.log(abs(K(b1,x)))); low[s]=min(low.get(s,9),q)
    L=sum(b-a for a,b in E); pol=sum((2*i+1)*mp.legendre(i,2/L-1)**2 for i in range(n))/L; viol=max(viol,float(mp.log(mp.re(K(0,0))/pol)))
print('derivative formula, largest relative error: %s'%mp.nstr(err,3)); print('(END): smallest log|K(a_1,x*)/K(b_1,x*)| for each S|I|/m:',{k:round(v,4) for k,v in sorted(low.items())}); print('largest log of K_E(0,0)/(value of polynomials): %.4f (conclusion: <= 0)'%viol)
