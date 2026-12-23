# Curated by Paata Ivanisvili
# Independent check of Proposition 5.1 from the text of the paper only: formulas (2.1), (2.4)-(2.10), (3.5), Table 2, Lemma 5.2.
#   usage: python3 check_paper.py main.tex d q grid_file        (numpy, python-flint)
# Thresholds are read from Table 2 in main.tex. Rigorous part: ball arithmetic of python-flint (arb), evaluated at points only:
# M(z,s)v <= M^+(xbar,t_k)v - M^-(xunder,t_{k+1})v, by the monotonicity stated before (5.1). Candidates: own numpy code.
import sys,re,time
import numpy as np
from math import comb
from flint import arb,ctx
tex=open(sys.argv[1],encoding='utf-8').read(); d=int(sys.argv[2]); q=int(sys.argv[3]); J=100
i=tex.index("{$d=%d$, $q=%d$}"%(d,q)); j=min(x for x in (tex.find("\\midrule",i),tex.find("\\bottomrule",i)) if x>0)
th=[None]+[int(x) for x in re.findall(r"\d+",tex[i:j].split("\n",1)[1])]; assert len(th)==J+1
grid=[float(x) for l in open(sys.argv[4]) if l[0]!="#" for x in l.split()]; K=len(grid)-1; assert grid[0]==0 and grid[-1]==1
mil=lambda n,i:min(1000,max(0,th[n]-1000*i))
# ---- first phase, (2.4)-(2.6), with 1500 bits; then the numbers are kept as balls with 120 bits
ctx.prec=1500; A=arb
pi=[None]+[[A(mil(n,i))/1000 for i in range(d+1)] for n in range(1,J+1)]; co=[None]+[[A(1000-mil(n,i))/1000 for i in range(d+1)] for n in range(1,J+1)]
p=[A(0)]*d+[A(1)]; P=[A(1)]; al,ga,be,de,si=([None] for _ in range(5)); D=range(1,d+1)
for n in range(1,J+1):
    l=[x/P[-1] for x in p]; a=sum((l[i]*pi[n][i] for i in D),A(0)); g=sum((l[i]*pi[n][i]*(1-a)**(i-1) for i in D),A(0)); s=sum((l[i]*co[n][i]*(1-g)**(i-1) for i in D),A(0))
    b=a-g; r=1-a-s
    p=[A(0)]+[sum((p[i]*co[n][i]*comb(i-1,k-1)*s**(k-1)*(b+r)**(i-k) for i in range(k,d+1)),A(0)) for k in D]
    # exact zeros: beta_n=0 iff only i=1 is activated with positive probability; delta_n=0 iff only i=1 stays or gamma_n=0
    if all(mil(n,i)==0 for i in range(2,d+1)): b=A(0)
    if all(mil(n,i)==1000 for i in range(2,d+1)): r=A(0)
    for L,x in ((al,a),(ga,g),(be,b),(de,r),(si,s)): L.append(x)
    P.append(P[-1]*s)
w=max((x.rad()/abs(x.mid())).log().mid()/A(10).log() for L in (al,ga,be,de,si,P) for x in L if x is not None and not x.contains(0) and x.rad()!=0)
ctx.prec=120
cut=lambda x: x if x is None else +x
al,ga,be,de,si,P=[[cut(x) for x in L] for L in (al,ga,be,de,si,P)]; pi=[None]+[[+x for x in r] for r in pi[1:]]; co=[None]+[[+x for x in r] for r in co[1:]]
print("d=%d q=%d: first phase, largest relative radius 10^(%.0f); P_100=%.6f; all sigma_n>0: %s"%(d,q,w,float(P[-1]),all(x>0 for x in si[1:])))
T=[(c,n) for n in range(1,J+1) for c in "rbcs"]+["e"]
# ---- polynomials (2.7)-(2.10). A value is a pair (a,b)=a+b eps, or (a,None)
class V:
    __slots__=("a","b")
    def __init__(s,a,b=None): s.a=a; s.b=b
    def __add__(s,o): return V(s.a+o.a, s.b if o.b is None else o.b if s.b is None else s.b+o.b)
    def __sub__(s,o): return V(s.a-o.a, (s.b if o.b is None else -o.b if s.b is None else s.b-o.b))
    def __mul__(s,o):
        if s.b is None: return V(s.a*o.a, None if o.b is None else s.a*o.b)
        return V(s.a*o.a, s.b*o.a if o.b is None else s.b*o.a+s.a*o.b)
    def k(s,c): return V(s.a*c, None if s.b is None else s.b*c)
def pows(x,n,one):
    r=[V(one)]
    for _ in range(n): r.append(r[-1]*x)
    return r
def Hall(y,N,nu,one):                                            # N=(al,ga,be,de,si,pi,co)
    al,ga,be,de,si,pi,co=N; W=[None]*(J+1); W[0]={d:V(one)}; e=[None]*(J+1); h=[None]*(J+1); H={}
    for n in range(1,J+1):
        h[n]=V(one) if nu is None else V(one-nu[n])+y["s",n].k(nu[n]); e[n]=y["r",n].k(de[n])+y["b",n].k(be[n]); pe=pows(e[n],d,one); W[n]={}
        for k in D:
            t=None
            for i,w in W[n-1].items():
                if i>=k and mil(n,i)<1000: z=(w*pe[i-k]).k(co[n][i]*comb(i-1,k-1)*si[n]**(k-1)); t=z if t is None else t+z
            if t is not None: W[n][k]=t
    pl=pows(y["e"],d,one); R=pl; t=None
    for i,w in W[J].items(): z=w*pl[i-1]; t=z if t is None else t+z
    H["e"]=t
    acc=lambda key,z: H.__setitem__(key, H[key]+z if key in H else z)
    for n in range(J,0,-1):
        for i,w in W[n].items(): acc(("s",n),w*R[i-1])
        f=h[n].k(si[n])+e[n]; m=h[n].k(si[n])+y["r",n].k(de[n]); z=y["c",n].k(al[n]); g=V(one*0+ga[n])
        pf,pfg,pm,pmz,pe=pows(f,d,one),pows(f+g,d,one),pows(m,d,one),pows(m+z,d,one),pows(e[n],d,one)
        for i,w in W[n-1].items():
            if mil(n,i)<1000 and i>1: acc(("r",n),(w*(pfg[i-1]-pf[i-1])).k(co[n][i]))
            if mil(n,i)>0:
                acc(("c",n),(w*pmz[i-1]).k(pi[n][i]))
                if i>1: acc(("b",n),(w*(pmz[i-1]-pm[i-1])).k(pi[n][i]))
        Q=[]
        for i in range(d+1):
            t=V(one*0)
            if mil(n,i)>0 and i>0: t=t+(pmz[i]-pm[i]).k(pi[n][i])
            if mil(n,i)<1000:
                u=pfg[i]-pf[i]
                for k in range(i+1): u=u+(pe[i-k]*R[k]).k(comb(i,k)*si[n]**k)
                t=t+u.k(co[n][i])
            Q.append(t)
        R=Q
    return H,R[d]
NA=(al,ga,be,de,si,pi,co); one=A(1); H1,R0=Hall({k:V(one) for k in T},NA,None,one)
live=[k for k in T if k in H1 and not (k!="e" and {"r":de,"b":be,"c":al,"s":None}[k[0]] is not None and {"r":de,"b":be,"c":al}[k[0]][k[1]]==0)]
assert all(H1[k].a>0 for k in live); dens=1-R0.a
print("types with H(1)>0: %d of %d; density of I = %s; average degree of F = %.4f"%(len(live),len(T),dens.str(8,radius=False),float(d*(1-2*dens)/(1-dens))))
nu=[None]+[H1["s",n].a/P[n] if ("s",n) in live else A(0) for n in range(1,J+1)]; assert all(-1e-12<float(x)<1+1e-12 for x in nu[1:])
def GM(x,v,t,N,nu,H1,one,num):                                   # returns (G+,G-) as V; (3.5), y=(1-t)^3(1-(j/q)(1-x))
    s=1-t; out=[{},{}]
    for j in range(2,q+1):
        y={k:V(num((s**3)*(one*(q-j)/q)) + (x[k]*(j*s**3/q) if k in x else 0*one), (v[k]*(j*s**3/q) if (v is not None and k in x) else None)) for k in T}
        H,_=Hall(y,N,nu,one)
        for k in live:
            z=H[k].k((j-1)*comb(q,j)*s/H1[k]); o=out[j%2]; o[k]=o[k]+z if k in o else z
    return out
# ---- candidates in double precision, all grid points at once
f=lambda L:[None if x is None else float(x) for x in L]; NF=(f(al),f(ga),f(be),f(de),f(si),[None]+[f(r) for r in pi[1:]],[None]+[f(r) for r in co[1:]]); nF=f(nu); HF={k:float(H1[k].a) for k in live}
tt=np.array(grid[1:-1]); o=np.ones(K-1); idn=lambda z:z
x={k:o.copy() for k in live}; t0=time.time()
for it in range(3000):
    a,b=GM(x,None,tt,NF,nF,HF,o,idn); y={k:a[k].a-(b[k].a if k in b else 0) for k in live}; e=max(np.max(np.abs(y[k]-x[k])) for k in live); x=y
    if e<2e-13: break
v={k:o.copy() for k in live}
for iv in range(3000):
    a,b=GM(x,v,tt,NF,nF,HF,o,idn); y={k:1+a[k].b-(b[k].b if k in b else 0) for k in live}; e2=max(np.max(np.abs(y[k]/v[k]-1)) for k in live); v=y
    if e2<1e-4: break
print("candidates: %d and %d iterations, %.0f s; largest component of v: %.2f"%(it+1,iv+1,time.time()-t0,max(np.max(v[k]) for k in live)),flush=True)
# spectral radius along the curve (floating point)
u=dict(v); 
for _ in range(400):
    a,b=GM(x,u,tt,NF,nF,HF,o,idn); y={k:a[k].b-(b[k].b if k in b else 0) for k in live}; nrm=np.max([np.abs(y[k])/1 for k in live],axis=0); rho=np.max([y[k]/np.maximum(u[k],1e-300) for k in live],axis=0); u={k:np.maximum(y[k]/np.maximum(nrm,1e-300),1e-290) for k in live}
m=int(np.argmax(nrm)); print("floating point spectral radius: largest value %.4f at t=%.5f"%(nrm[m],tt[m]),flush=True)
# ---- rigorous: Lemma 5.2 at points
EPS=1e-7; lo={k:np.maximum(0,x[k]-EPS*v[k]) for k in live}; hi={k:np.minimum(1,x[k]+EPS*v[k]) for k in live}; bad=0; worst=0
nr=lambda z:z
for k0 in range(K):
    vk={k:A(float(v[k][k0-1])) if k0>0 else A(1) for k in live}; assert all(z>0 for z in vk.values())
    top={k:A(float(hi[k][k0-1])) if k0>0 else A(1) for k in live}; low={k:A(float(lo[k][k0])) if k0<K-1 else A(0) for k in live}
    if not all(low[k]<=top[k] for k in live): bad+=1
    tk,tn=A(grid[k0]),A(grid[k0+1])
    ab=GM(top,vk,tk,NA,nu,{k:H1[k].a for k in live},one,nr); cd=GM(low,vk,tn,NA,nu,{k:H1[k].a for k in live},one,nr)
    eta=max(((ab[0][k].b-(cd[1][k].b if k in cd[1] else 0))/vk[k]).upper() for k in live)
    if not eta<0.996: bad+=1
    worst=max(worst,float(eta))
    if k0>0 and not all(ab[0][k].a-(ab[1][k].a if k in ab[1] else 0)<=top[k] for k in live): bad+=1        # (b), upper bound at t_k
    if k0<K-1 and not all(cd[0][k].a-(cd[1][k].a if k in cd[1] else 0)>=low[k] for k in live): bad+=1       # (b), lower bound at t_{k+1}
    if k0<K-1 and not all(low[k]<=A(float(hi[k][k0])) for k in live): bad+=1
    if (k0+1)%50==0: print("  %d boxes, %.0f s"%(k0+1,time.time()-t0),flush=True)
print("RESULT: %s; %d boxes; largest quotient in (a): %.6f"%("VERIFIED" if bad==0 else "NOT VERIFIED (%d)"%bad,K,worst))
