# Curated by Paata Ivanisvili
"""Second set: Taylor forms T_2,T_3,T_4 of the local density, checked against Lemma 2.6 (symbol), 2.7, 2.8, (2.16), Lemma 4.2, (5.1), Lemma 5.1."""
import numpy as np, sys
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
rng=np.random.default_rng(5)
from numpy.polynomial import polynomial as Pl
def cat(k):
    from math import comb
    return 0. if k%2 else 2.*comb(k,k//2)/(k//2+1)
def phi(Ac):
    m=len(Ac)-1; d=np.zeros(m+2); d[1:]+=Ac
    for k in range(1,m+1):
        for i in range(k): d[k-1-i]-=Ac[k]*cat(i)
    return Pl.polyint(d),sum(Ac[k]*cat(k) for k in range(m+1))
class ser:                                                     # truncated power series in lambda up to order 5
    n=6
def smul(a,b):
    c=np.zeros((ser.n,)+np.broadcast(a[0],b[0]).shape)
    for i in range(ser.n):
        for j in range(ser.n-i): c[i+j]+=a[i]*b[j]
    return c
def energy_series(xs,Ac):
    """xs[k][j]: coefficient of lambda^k of the 2N-periodic sequence x_j; returns the series of E_A(J_x)"""
    Ph,cA=phi(Ac); per=xs.shape[1]; N=per//2; L=len(Ph)
    p=xs[:,0::2]/2.; p=p.copy(); p[0]+=1; q=xs[:,1::2]; W=L+1
    # <J^k e_n,e_n> by transfer of vectors with series coefficients
    tot=np.zeros(ser.n)
    for n in range(N):
        v=np.zeros((ser.n,2*W+1)); v[0,W]=1; idx=(n+np.arange(-W,W+1)); pn=p[:,idx%N]; qn=q[:,idx%N]; pn1=p[:,(idx+1)%N]; acc=np.zeros(ser.n); acc[0]+=Ph[0]
        for k in range(1,len(Ph)):
            up=np.zeros_like(v); up[:,1:]=v[:,:-1]; dn=np.zeros_like(v); dn[:,:-1]=v[:,1:]      # (Jv)_m = p_m v_{m-1}+q_m v_m+p_{m+1} v_{m+1}
            v=smul(pn,up)+smul(qn,v)+smul(pn1,dn); acc+=Ph[k]*v[:,W]
        tot+=acc
    # subtract J0 value and logs
    e0=sum(Ph[k]*(0 if k%2 else __import__('math').comb(k,k//2)) for k in range(len(Ph))); tot[0]-=N*e0
    u=p.copy(); u[0]-=1; lg=np.zeros((ser.n,N)); pw=u.copy()
    for k in range(1,ser.n): lg+=(-1)**(k+1)/k*pw; pw=smul(pw,u)
    tot-=cA*lg.sum(1); return tot/N
def seq(xi,per,deg=1):
    j=np.arange(per); y=np.zeros(per,complex)
    for h,c in xi.items(): y+=c*np.exp(1j*np.pi*2*h*j/per)
    return y
def kap(z): return (z+1)/(z-1)
def Kform(xi,per,skip=(1,-1)):
    j=np.arange(per); K=np.zeros(per,complex)
    for h,c in xi.items():
        for g,d in xi.items():
            z,w=np.exp(2j*np.pi*h/per),np.exp(2j*np.pi*g/per)
            if min(abs(z-1),abs(z+1),abs(w-1),abs(w+1))<1e-9: continue
            K+=(kap(z)*kap(w)+(-1.)**j*kap(-z)*kap(-w))*c*d*(z*w)**j/8
    return K.real
def rnd(per,crit=None,pm=False):
    N=per//2; xi={}
    for h in range(1,N):
        if crit is None or h in crit: c=rng.normal()+1j*rng.normal(); xi[h]=c; xi[-h]=np.conj(c)
    if pm: xi[0]=rng.normal()+0j; xi[N]=rng.normal()+0j
    return xi
def aS(y,Ac,per):
    Y=np.fft.fft(y); h=np.arange(per); return np.fft.ifft(Y*Pl.polyval(2*np.cos(2*np.pi*h/per),Ac)).real
def poly(roots,extra=(1.,)):
    P=np.array([1.])
    for r,mu in roots:
        for _ in range(mu): P=np.convolve(P,[-r,1.])
    return np.convolve(P,extra)
def S(*rows): 
    x=np.zeros((ser.n,len(rows[0]))); 
    for k,r in rows_enum(rows): x[k]=r
    return x
def rows_enum(rows): return [(k+1,r) for k,r in enumerate(rows)]
# (A) quadratic part and Lemma 2.6 in the form <T_3(y)> = <K(y) a(S) y> for a general A (no zeros needed), without and with frequency +-1 absent
for per in (10,14):
    Ac=rng.normal(size=5); xi=rnd(per); y=seq(xi,per).real; e=energy_series(S(y),Ac)
    print("per %d  T2: %.10f vs %.10f   T3: %.10f vs %.10f"%(per,e[2],np.mean(y*aS(y,Ac,per)),e[3]/2,np.mean(Kform(xi,per)*aS(y,Ac,per))))
# (B) symbol at triples with a frequency 1 or -1: compare <T_3> of a wave combination with the limit formula (2.24)
def sym(z,Ac,sg):                                              # s^+-(z), regularized numerically by moving on Sigma
    a=lambda z: Pl.polyval(z+1/z,Ac); z=[sg*w for w in z]; aa=lambda w: a(sg*w)
    def val(z): return .25*sum(aa(z[i])*kap(z[j])*kap(z[k]) for i,j,k in ((0,1,2),(1,2,0),(2,0,1)))
    r=[]
    for m in range(16):
        th=2*np.pi*m/16; e=1e-2*np.exp(1j*th); r.append(val([z[0]*np.exp(e),z[1]*np.exp(e*(.7+.3j)),z[2]*np.exp(-e*(1.7+.3j))]))
    return np.mean(r)
per=12; xi=rnd(per,None,True); y=seq(xi,per).real; Ac=rng.normal(size=5); e=energy_series(S(y),Ac); tot=0
for h1,c1 in xi.items():
    for h2,c2 in xi.items():
        for h3,c3 in xi.items():
            m=(h1+h2+h3)%per
            if m in (0,per//2): tot+=sym([np.exp(2j*np.pi*h/per) for h in (h1,h2,h3)],Ac,1 if m==0 else -1)*c1*c2*c3/6
print("Lemma 2.6 with frequencies +-1 included: <T_3>= %.9f, symbol sum %.9f"%(e[3]/2,tot.real))
# (C) (2.16): expansion of the Geronimus relations is tested through Lemma 5.1; Q_A and Lemma 4.2, 5.1
def QA(xi,per,Ac): 
    y=seq(xi,per).real; K=Kform(xi,per); T4=energy_series(S(y),Ac)[4]/2; return T4-.5*np.mean(K*aS(K,Ac,per))
def lower(xi,per,Ac,crit,pm):
    N=per//2; A2=lambda x: .5*Pl.polyval(x,Pl.polyder(Ac,2)); s=0; V1=xi.get(0,0).real if 0 in xi else 0; Vm=xi.get(N,0).real if N in xi else 0
    if pm: s+=5/8*(A2(2.)*V1**4+A2(-2.)*Vm**4)
    for h in crit:
        th=np.pi*h/N; a=A2(2*np.cos(th)); D=4*a*np.sin(th)**2; g=V1/np.tan(th/2)-Vm*np.tan(th/2); s+=a*abs(xi[h])**4+.25*D*g*g*abs(xi[h])**2
    return s
mn=9; mr=[]
for trial in range(60):
    N=int(rng.integers(3,8)); per=2*N; crit=sorted(set(rng.integers(1,N,size=int(rng.integers(1,4))).tolist())); pm=bool(rng.integers(0,2))
    Ac=poly([(2*np.cos(np.pi*h/N),2) for h in crit]+([(2.,2),(-2.,2)] if pm else []),(rng.uniform(.2,1),0.,rng.uniform(.2,1)))
    xi=rnd(per,crit,pm); q=QA(xi,per,Ac); l=lower(xi,per,Ac,crit,pm); mr.append((q-l)/max(l,1e-12)); mn=min(mn,mr[-1])
print("Lemma 4.2: min over 60 random cases of (Q_A-lower)/lower = %.3e, max %.3e"%(mn,max(mr)))
for N,h,mu in ((5,2,4),(7,3,4),(4,1,6),(6,3,4),(6,2,4)):
    per=2*N; tau=rng.uniform(0,6); c=.5*np.exp(1j*tau); xi={h:c,-h:np.conj(c)}; Ac=poly([(2*np.cos(np.pi*h/N),mu)],(rng.uniform(.5,1),.1,1.)); th=np.pi*h/N; j=np.arange(per)
    K=(1/np.tan(th/2)**2+(-1.)**j*np.tan(th/2)**2)*(1-np.cos(2*th*j+2*tau))/16
    print("Lemma 5.1(a) theta=%d pi/%d mu=%d: Q_A = %.2e (T_4 mean %.3f);  (5.1) error %.1e"%(h,N,mu,QA(xi,per,Ac),energy_series(S(seq(xi,per).real),Ac)[4]/2,np.abs(K-Kform(xi,per)).max()))
