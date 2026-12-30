# Curated by Paata Ivanisvili
# Lemma 4.3(a) (vertex) with the constants of the paper: replaces the vertex part of test_state_exact.py, whose tail bound h/(2t^2) was used also for scales h >> t and gave false positive values.
# Here all scales with h > 2^-12 t are summed exactly; only the scales h <= 2^-12 t are bounded by h/(2t^2) (their sum is < 2^-12/t).
from test_one_exact import *
import random
random.seed(1)
def G(D,ev,q): return log(fabs(D.inv(q,guess(D,q,ev))))
for D in (Dom('square'),Dom('triangle'),Dom('bent',pi/3),Dom('bent',2*pi/3),Dom('bent',pi/18)):
    e1,e2,ev,nu=frame(D); r=mpf(1)/4; f=1j*ev; hs=[r*mpf(2)**-j for j in range(1,31)]
    gv=[(G(D,ev,h*f)+G(D,ev,-h*f))/2 for h in hs]; ra=[a/h for a,h in zip(gv,hs)]
    assert all(ra[i+1]>ra[i] for i in range(29)),'g(v+-hf)/h is not increasing for h->0'
    cv=min(ra[0],mpf(1)/2); chi=1+mp.cos(D.beta); c5=min(chi/4,mpf(1)/40); Bs=1+2/r+1/r**2; Mv=2*Bs/cv; kv=int(mp.ceil(max(8/(cv*r),40*Mv/c5))); c4=min(r,c5/8)
    P=[('Gamma',x) for x in gamma_pts(D,e1,e2,[])]
    if D.name!='bent':
        n=40
        for i in range(1,n):
            for j in range(1,n):
                if D.name=='square' or i+j<n:
                    for s in (1,mpf(10)**-3,mpf(10)**-9): P.append(('W',(e1*mpf(i)+e2*mpf(j))/n*s))
    res={}
    for kind,x in P:
        t=fabs(x)
        if t==0: continue
        S=mpf(0);k=0
        while True:
            k+=1; h=r*mpf(2)**-k
            if k>kv: break
            if h<=t*mpf(2)**-12: S+=2*h/(2*t*t)-(kv-k+1)*cv; break
            S+=log(fabs(1-(h*f/x)**2))/(2*h)-(gv[k-1]/h if k<=30 else cv)
        N=Mv/kv*S; first=-mp.re((e1+e2)/x); val=t*(first+N); near='t<r*' if t<r else 't>=r*'
        key=(kind,near)
        if key not in res or val>res[key][0]: res[key]=(val,t,t*first,t*N)
    print(D.name,'angle/pi',mp.nstr(D.beta/pi,4),'c1(v)=%s M_v=%s k_v=%d claim: t*cost/eps <= -c4 = -%s'%(mp.nstr(cv,4),mp.nstr(Mv,6),kv,mp.nstr(c4,4)))
    for key,v in sorted(res.items()): print('    %s, %s: sup = %s at t=%s (near references %s, far references %s)'%(*key,*[mp.nstr(q,5) for q in v]),flush=True)
