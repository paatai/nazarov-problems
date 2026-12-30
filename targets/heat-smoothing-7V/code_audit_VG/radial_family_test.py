# Curated by Paata Ivanisvili
# Near-extremal functions in R^n: f = (Laplace^j g_a)/g_1, g_a density of N(0,a I_n), level d=2j, 0<a<p/(p-1);
# exact flow e^{-tN}f = e^{-dt} f_{a_t}, a_t=1+(a-1)e^{-2t}; f = const a^{-j-n/2} L_j^{(n/2-1)}(|x|^2/2a) exp((1-1/a)|x|^2/2).
# k/d = -(1/d) d/dt log||e^{-tN}f||_p at t=0.  Theorem G: k/d >= 2/p.
import numpy as np
def table(j,n,p,bmin):
    d=2*j; al=n/2-1; Y=1.5*np.sqrt((d*p+n)/bmin)+12/np.sqrt(bmin); s=np.linspace(0,Y,80001)[1:]; z=s*s/2
    P0=np.ones_like(z); P1=(1+al-z)/np.sqrt(1+al); L=np.zeros_like(z)
    for k in range(1,j):
        P0,P1=P1,((2*k+1+al-z)*P1-np.sqrt(k*(k+al))*P0)/np.sqrt((k+1)*(k+1+al))
        m=np.maximum(np.abs(P0),np.abs(P1)); big=(m>1e60)|((m<1e-60)&(m>0))
        P0[big]/=m[big]; P1[big]/=m[big]; L[big]+=np.log(m[big])
    return s,np.log(np.abs(P1)+1e-300)+L
def lognorm(a,T,j,n,p):
    s,l=T; b=p-a*(p-1); e=p*l-b*s*s/2+(n-1)*np.log(s); M=e.max(); assert e[-1]<M-30,(a,j,n,p)
    return (-(2*j+n)/2+n/(2*p))*np.log(a)+(M+np.log(np.exp(e-M).sum()*(s[1]-s[0])))/p
print('Curated by Paata Ivanisvili'); print('p (bound 2/p), n, then d: minimum of k/d over the grid for a [a at the minimum]'); low=9
for p in (2.5,4,10):
    c=p/(p-1); G=np.concatenate([np.linspace(.05,c/2*.99,20),c/2+c/2*np.linspace(0,.92,60)]); h=1e-4
    for n in (1,2,10,50,200,1000):
        out=[]
        for d in (2,10,40,200,800):
            T=table(d//2,n,p,p-(G[-1]+h)*(p-1)); f=lambda a:lognorm(a,T,d//2,n,p)
            v=[1+2*(a-1)*(f(a+h)-f(a-h))/(2*h)/d for a in G]; i=int(np.argmin(v)); low=min(low,v[i]*p/2)
            out.append('%d: %.4f [%.2f]'%(d,v[i],G[i]))
        print(p,'(%.4f)'%(2/p),n,'; '.join(out),flush=True)
print('smallest value of (k/d)/(2/p): %.4f'%low)
