# Curated by Paata Ivanisvili
"""Constants in the six estimates of Lemma 23 for random non-linear local fields with |F'| <= k3 (k3 plays the role of K^3), D(q,varpi).
Reported: sup over the curve of |quantity| / (bound without the constant C)."""
import numpy as np
from scipy.integrate import solve_ivp
S2=np.sqrt(2.0); rng=np.random.default_rng(23)
sup=np.zeros(6); supx=0; n=0; skipped=0; worst=None
for tr in range(400):
    k3=1.0; vp=10**rng.uniform(-3,-1.3); xc=10**rng.uniform(-9,-2.5); kappa=rng.choice([-1,1])
    lp=rng.choice([-1,0,1])*0.0
    lp=rng.choice([-2.0*np.sqrt(k3*xc),0.0,1e-3,0.05,0.5,3.0,20.0])
    b2=0.5*k3*rng.uniform(0.2,0.9)*np.exp(2j*np.pi*rng.uniform()); b3=0.5*k3*np.exp(2j*np.pi*rng.uniform())
    X0=xc*(1+1j*kappa)/S2
    X=lambda z: z-np.conj(-np.conj(X0)+(1+lp)*z+b2*z*z+b3*z**3)
    F=lambda z:(1+lp)+2*b2*z+3*b3*z*z
    lam=lp+2
    for back in (True,False):
        s=-1.0 if back else 1.0
        rhs=lambda t,v:(lambda w:[s*w.real,s*w.imag])(X(v[0]+1j*v[1]))
        ev=lambda t,v: np.hypot(v[0],v[1])-vp
        ev.terminal=True
        # stop also when c_R leaves the right sign (then the part no longer belongs to the lemma)
        def ev2(t,v):
            z=v[0]+1j*v[1]; w=X(z); return (F(z)*(w/abs(w))**2).real*(1 if back else -1)+1e-3
        ev2.terminal=True; ev2.direction=-1
        sol=solve_ivp(rhs,(0,1e5),[0.0,0.0],method='DOP853',rtol=1e-10,atol=1e-16,events=[ev,ev2])
        z=sol.y[0]+1j*sol.y[1]; w=X(z); x=np.abs(w); d=(-z if back else z)
        A=d.real; B=d.imag*kappa; Xa=w.real; Xb=w.imag*kappa; j=np.abs(z)>1e-12
        if j.sum()<3: continue
        absF=np.abs(F(z))
        if np.any(1-absF>2.83*np.sqrt(k3*x)): skipped+=1; continue
        n+=1; vv=max(np.abs(z).max(),1e-300); vv=vp
        if back:
            sup[0]=max(sup[0],np.max(np.abs(Xa-Xa[0]-lp*A)[j]/(k3*vv*A[j])))
            sup[1]=max(sup[1],np.max(np.abs(Xb/Xa)[j]/(np.minimum(1,xc**2/A[j]**2)+k3*vv)))
            q=np.max(np.abs(Xb/Xa)[j]/(np.minimum(1,xc**2/A[j]**2)+k3*vv))
            if worst is None or q>worst[0]: worst=(q,lp,xc,vp,b2,x.min(),np.abs(Xb/Xa)[j].max(),len(sol.t),sol.t[-1])
            sup[2]=max(sup[2],np.max(np.abs(B)[j]/(xc+k3*vv*A[j])))
            # x(v)<=3x(r) for r<=v<=t ?   index increases backwards in time
            supx=max(supx,np.max(np.maximum.accumulate(x)/x))
        else:
            sup[3]=max(sup[3],np.max(np.abs(Xb-Xb[0]-lam*B)[j]/(k3*vv*B[j])))
            sup[4]=max(sup[4],np.max(np.abs(Xa)[j]/(xc+k3*vv*Xb[j])))
            sup[5]=max(sup[5],np.max(np.abs(A)[j]/(xc*np.log(2+B[j]/xc)+k3*vv*B[j])))
print("pieces",n,"skipped (Lemma 14(i) violated, i.e. the backward curve would end in a local maximum)",skipped); print("worst X_b/X_a case",worst)
for nm,v in zip(("X_a formula","X_b/X_a (a)","B (a)","X_b formula","X_a (b)","A (b)"),sup): print(f"{nm:14s} sup ratio = {v:.3f}")
print(f"sup of x(v)/x(r), r<=v<=t: {supx:.2f}  (an earlier version of the text claimed <= 3)")
