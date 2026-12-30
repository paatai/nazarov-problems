# Curated by Paata Ivanisvili
# (a) Theorem 1.3: sum b_i x_{i+l} / |s-s0| -> 0;  (b) Proposition 6.3;  (c) Proposition 4.5: ratios in c(|u-Psi|^2+g(s'))<=D<=C|u-Psi|^2+g(s)
from core import *
import random,sys,time
mp.dps=30
names={'x2':('x^2',[0]),'e2':('(2-x)^2',[2]),'e22':('(4-x^2)^2',[2,-2]),'i4':('(x-1)^4',[1,1]),'e4':('(2-x)^4',[2,2])}
which=sys.argv[1]; name,zeros=names[which]; W=Weight(zeros);k=W.k; random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1); nt=int(sys.argv[3]) if len(sys.argv)>3 else 12
def st_from(dj): return [ (mpf(d) if i%2==0 else 1+mpf(d)/2) for i,d in enumerate(dj)]
t0=time.time(); print('== A=%s, k=%d, b=%s'%(name,k,[M.nstr(x,4) for x in W.b]))
dirs=[]
for _ in range(4):
    v=[random.gauss(0,1) for _ in range(2*k)]; n=sum(x*x for x in v)**.5; dirs.append([mpf(x)/n for x in v])
for v in dirs:
    out=[]
    for e in ('1e-2','1e-3','1e-4','1e-5'):
        e=mpf(e)
        try: st=solve(W,st_from([e*x for x in v]))
        except RuntimeError as ex: out.append('fail'); continue
        x=[e*y for y in v]+[st.psi[0],2*(st.psi[1]-1)]
        r=max(abs(sum(W.b[i]*x[i+l] for i in range(2*k+1))) for l in (0,1))/e; out.append(M.nstr(r,3))
    print('  linear part, defect/|s-s0| for |s-s0|=1e-2..1e-5:',out)
if which=='x2':
    for (a,b) in ((.6,.8),(-.8,.6),(.3,-.95),(.7,-.7)):
        for R in ('1e-2','1e-3'):
            R_=mpf(R); n=sqrt(mpf(a)**2+mpf(b)**2); q=R_*mpf(a)/n; t=R_*mpf(b)/n; st=solve(W,[q,sqrt(1+t)]); q1,p1=st.psi
            print('  Prop 6.3: R=%s  errors/R^3: %s %s'%(R,M.nstr((q1+q*(1-R_/2))/R_**3,4),M.nstr((p1**2-1+t*(1-R_/2)-(t*t-q*q)/2)/R_**3,4)))
lo=mpf(10)**9; lo2=mpf(10)**9; hi=-mpf(10)**9; mD=mpf(10)**9; npt=0; fails=0
for tr in range(nt):
    e=mpf(10)**(-random.uniform(1.2,3.5)); v=[random.gauss(0,1) for _ in range(2*k)]; n=sum(x*x for x in v)**.5
    s=st_from([e*mpf(x)/n for x in v])
    try:
        st=solve(W,s); el=e**mpf(random.choice([1,1.5,2,2.5,3])); th=random.uniform(0,6.2831853)
        u=[st.psi[0]+el*M.cos(th),st.psi[1]+el*M.sin(th)]
        d,a,b=D(W,s,u,True)
    except RuntimeError: fails+=1; continue
    dist2=(u[0]-a.psi[0])**2+(u[1]-a.psi[1])**2; g0=g(a); g1=g(b); npt+= (g1>0)+(g0>0)
    lo=min(lo,d/(dist2+g1)); hi=max(hi,(d-g0)/dist2); mD=min(mD,d)
    if g1>0: lo2=min(lo2,d/g1)
print('  Prop 4.5, %d random (s,u) (%d failed solves), %d point masses: min D=%s, min D/(|u-Psi|^2+g(s\'))=%s, min D/g(s\')=%s, max (D-g(s))/|u-Psi|^2=%s   [%.0f s]'%(nt-fails,fails,npt,M.nstr(mD,3),M.nstr(lo,4),M.nstr(lo2,4) if lo2<1e8 else '-',M.nstr(hi,4),time.time()-t0))
