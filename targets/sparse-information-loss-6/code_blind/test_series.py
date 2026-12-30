# Curated by Paata Ivanisvili
# test: second derivatives in om from the power series against difference quotients; and form.py against the coefficient vector E
from check import *
import numpy as np, form
ctx.cap=3
rng=np.random.default_rng(1); mx=0; m2=0
for w in (0.05,0.31,0.77,0.96):
    om=arb_series([arb(w),arb(1)],prec=3); E,ye,c=coefE(om,sconv); h=1e-4
    f=lambda x: coefE(arb(x),q2)[0]
    A,B,C=f(w-h),f(w),f(w+h)
    prec=min(x.prec if hasattr(x,'prec') else 3 for x in E.d.values()); 
    for k in E.d:
        d2=float((A.d[k]-2*B.d[k]+C.d[k])/arb(h)**2); s2=float(E.d[k][2]*2); mx=max(mx,abs(d2-s2)); m2=max(m2,abs(s2))
    cc=(1-w*w)/(1+w*w); ss=2*w/(1+w*w)
    for _ in range(50):
        x=rng.normal(size=10); D=np.array([[x[4],x[5],x[6]],[x[5],x[7],x[8]],[x[6],x[8],x[9]]]); T=x[0]; p=x[1:4]; S=0.5*p @ p
        v=form.I1(np.array([T]),D[None],p[None],np.array([S]),np.array([cc]),np.array([ss]))[0]
        val=sum(float(a)*np.prod([x[i] for i in k]) for k,a in B.d.items()); kp=-T-np.trace(D); yy=float(coefE(arb(w),q2)[1])
        assert abs(v-(yy*kp+cc*val))<1e-9*(1+abs(v)),(v,yy*kp+cc*val)
print('max difference of second derivatives %.2e, largest %.1f'%(mx,m2))
