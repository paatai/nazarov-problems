# Curated by Paata Ivanisvili
# left sides of (6.3) from the definitions; usage: own_scan.py seed points
from own_definitions import *
import sys, subprocess
from scipy.integrate import cumulative_simpson
M0=np.sqrt(PI**2/4-1); tab=np.array([[float(x) for x in l.split()] for l in open(ANC+'lower_table.txt') if l[0]!='#' and l.strip()]); mu=np.array([float(l) for l in open(ANC+'mu_table.txt') if l[0]!='#' and l.strip()]); assert len(mu)==len(tab)==127
# D(mu,a) of Lemma 5.1 by quadrature (own code)
tq,wq=np.polynomial.legendre.leggauss(60); zg=np.linspace(0,1.8,3601); Dt=[]
for m in mu:
    D0=m*(np.exp(m*np.cos(tq*PI/2))*np.cos(tq*PI/2)*wq).sum()*PI/2; Dt.append(D0+2*cumulative_simpson(np.sinh(m*zg/np.sqrt(1+zg**2)),x=zg,initial=0))
Dt=np.log(np.array(Dt))
def mD(d):
    hd=np.sqrt(PI**2/4-d*d); q=PI/(2*hd); lo,hi=0.,PI/2
    for _ in range(60):
        k=.5*(lo+hi)
        if k+np.cos(k)<q: lo=k
        else: hi=k
    return hd*np.sin(lo)
def xmax(r):
    m=mD(r); io=(r**-2+m**-2)**-.5; return np.sqrt(max(r*r/max(.577,io)**2-1,0))
NP=256; ph=np.arange(NP)*PI/NP; c,s=np.cos(ph),np.sin(ph); fr=2*np.abs(np.fft.fftfreq(NP,1/NP)); DD=lambda g: np.fft.ifft(np.fft.fft(g)*fr).real
def left(r,x):
    """left sides of (6.3), only from the definitions: L[A] at Q=0, Q=E11, E22, E12 and det Q"""
    X=x*x; yy=np.log(r); a,b=x*c,-x*s; k=min(max(np.searchsorted(tab[:,1],r),0),126); ell=tab[k,3]+tab[k,4]*(r-tab[k,2]); de=mu[k]*PI-2*r*np.interp(x*abs(c),zg,Dt[k])-ell; assert de.min()>0,(r,x,de.min())
    one=np.ones(NP)
    def LL(Q11,Q22,Q12,dQ):
        Qtt=Q11*c*c+Q22*s*s+2*Q12*s*c; Qnn=Q11*s*s+Q22*c*c-2*Q12*s*c; Qnt=(Q22-Q11)*s*c+Q12*(c*c-s*s); tr=Q11+Q22; Qvv=X*Q11
        G=kern(yy*one,a,b,Qtt,Qnt,Qnn,dQ*one,tr*one,Qvv*one,X*one); return (r-1)*G.mean()+sum(float(t) for t in local(yy,X,tr,Qvv,dQ)), DD(G)
    z=LL(0,0,0,0); d=[tuple(p-q for p,q in zip(LL(*v),z)) for v in ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))]
    low=lambda t: (t[0]-(np.maximum(-t[1],0)*de).mean()/2)/X
    q=[]
    for o in np.linspace(0,PI,65)[:-1]:
        C,S=np.cos(o),np.sin(o); co=(C*C,S*S,S*C); q.append(low(tuple(sum(w*d[i][e] for i,w in enumerate(co)) for e in (0,1))))
    return low(z),min(q),low(d[3])
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2])
    if 1:
        mn=[9]*3; at=[None]*3
        for t in range(n):
            r=.577+(M0-.577)*rng.random(); xm=xmax(r); x=xm*(1-.15*rng.random()**2 if t%3==0 else rng.random()**(1+t%2)); 
            if x<3e-3: continue
            v=left(r,x)
            for i in range(3):
                if v[i]<mn[i]: mn[i]=v[i]; at[i]=(round(r,4),round(x,4))
        # local refinement at the three smallest points
        for i in range(3):
            p=np.array(at[i]); st=np.array([.01,.02])
            for _ in range(250):
                q=p+st*rng.normal(size=2); q[0]=min(max(q[0],.577),M0-1e-9); q[1]=min(max(q[1],3e-3),xmax(q[0])); v=left(*q)[i]
                if v<mn[i]: mn[i]=v; p=q
                else: st*=.98
            at[i]=tuple(np.round(p,4))
        print('points',n,'smallest left sides of (6.3): %.4f at %s, %.4f at %s (needs > 2^-9 resp. 0) , L2 %.4f at %s'%(mn[0],at[0],mn[1],at[1],mn[2],at[2]))
