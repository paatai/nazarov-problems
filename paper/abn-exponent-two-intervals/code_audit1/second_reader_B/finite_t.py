# Curated by Paata Ivanisvili
# Attempt to refute Props 5.2-5.5 with real operators.  For E (|E|=1) and Sigma (|Sigma|=1) let K=P_E P_{t Sigma} P_E.  Then
#   sup_f |f^(t eta)|^2/E_t(f) = <(1-K)^{-1} e_eta, e_eta>_{L^2(E)},   1/delta(E,t Sigma) = 1/(1-largest eigenvalue).
# High precision (flint), Gauss-Legendre nodes.  Exponents = slopes between two values of t (kills constants, leaves O(log)).
import sys,time
import numpy as np
from flint import arb,acb,acb_mat,arb_mat,ctx,fmpq,arb_poly
import mpmath as mp
ctx.prec=330
TWO_PI=2*arb.pi()
_gl={}
def gl(n):
    if n not in _gl:
        xs,ws=[],[]
        for j in range(n):
            x=arb.legendre_p_root(n,j,weight=True) if hasattr(arb,'legendre_p_root') else None
            xs.append(x[0].mid()); ws.append(x[1].mid())
        _gl[n]=(xs,ws)
    return _gl[n]
def nodes(E,t,ext):
    X,W=[],[]
    for (u,v) in E:
        n=int(28+3.6*t*ext*(v-u)+10); xs,ws=gl(n); c,h=(arb(u)+arb(v))/2,(arb(v)-arb(u))/2
        X+= [(c+h*x).mid() for x in xs]; W+=[(h*w).mid() for w in ws]
    return X,W
def inv_form(E,Sig,t,etas):
    """values <(1-K)^{-1}e_eta,e_eta> for eta in etas; Sig list of intervals"""
    c0=(Sig[0][0]+Sig[-1][1])/2; ext=Sig[-1][1]-Sig[0][0]
    X,W=nodes(E,t,ext); N=len(X); sq=[w.sqrt() for w in W]; piv=arb.pi()
    M=[[None]*N for _ in range(N)]
    T=[((arb(a_)+arb(b_))/2-c0, (arb(b_)-arb(a_))*t) for a_,b_ in Sig]
    for i in range(N):
        for j in range(i,N):
            z=X[i]-X[j]; s=acb(0)
            for c,L in T:
                r=L if i==j else (piv*L*z).sin()/(piv*z)
                ph=TWO_PI*t*c*z; s+=acb(ph.cos(),ph.sin())*r
            s*=sq[i]*sq[j]; s=acb(s.real.mid(),s.imag.mid())
            M[i][j]=(1-s) if i==j else -s
            if i!=j: M[j][i]=-acb(s.real,-s.imag)
    A=acb_mat(M); B=[]
    for i in range(N):
        B.append([acb((TWO_PI*t*(arb(e)-c0)*X[i]).cos(),(TWO_PI*t*(arb(e)-c0)*X[i]).sin())*sq[i] for e in etas])
    B=acb_mat(B); S=A.solve(B,algorithm='approx') if True else A.solve(B)
    out=[]
    for m in range(len(etas)):
        v=acb(0)
        for i in range(N): b=B[i,m]; v+=acb(b.real,-b.imag)*S[i,m]
        out.append(float(v.real.mid().log()))
    # trace bound for 1/delta by a few inverse power steps from the largest vector
    m=int(np.argmax(out)); v=acb_mat([[S[i,m]] for i in range(N)])
    for _ in range(3):
        nv=arb(0)
        for i in range(N): nv+=v[i,0].real**2+v[i,0].imag**2
        nv=nv.sqrt().mid(); u=acb_mat([[acb((v[i,0].real/nv).mid(),(v[i,0].imag/nv).mid())] for i in range(N)]); v=A.solve(u,algorithm='approx')
    r=acb(0)
    for i in range(N): r+=acb(u[i,0].real,-u[i,0].imag)*v[i,0]
    return np.array(out),float(r.real.mid().log())
# --- general Martin function for a finite union (floating point)
def martin(E,n=1500):
    m=len(E); th=(np.arange(n)+.5)*np.pi/n; X=[(u+v)/2+(v-u)/2*np.cos(th) for u,v in E]; Wt=[]
    for j in range(m):
        w=np.ones(n)
        for i,(u,v) in enumerate(E):
            if i!=j: w=w/np.sqrt(np.abs((X[j]-u)*(X[j]-v)))
        Wt.append(w)
    M=np.array([[np.mean(Wt[j]*X[j]**p) for p in range(m)] for j in range(m)]); r=-np.array([np.mean(Wt[j]*X[j]**m) for j in range(m)]); c=np.linalg.solve(M,r)
    us=[]
    for j in range(m):
        f=(X[j]**m+sum(c[p]*X[j]**p for p in range(m)))*Wt[j]*(-1)**(m-1-j); cs=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)])*np.pi/n+f[0]*np.pi/n/2; us.append(cs)
    return X,us
def aD(D): return 2*np.sqrt(D*(1+D))/(1+2*D)
def test(E,q,k,t1,t2,neta=9,verbose=True):
    Sig=[(-(1-q)-k/2,-k/2),(k/2,k/2+q)]
    XE,uE=martin(E); lam=[u.max() for u in uE]; mE=max(lam)
    e1=np.linspace(Sig[0][0]+.02*(1-q),-k/2-1e-3*q,neta+4); e2=np.linspace(k/2+1e-3*q,k/2+q*.98,neta); et=np.concatenate([e1,e2])
    L1,d1=inv_form(E,Sig,t1,et); L2,d2=inv_form(E,Sig,t2,et); f=1/(2*np.pi*(t2-t1)); b=(L2-L1)*f; A=(d2-d1)*f
    corr=np.log(t2/t1)*f      # size of a factor t in the slope
    XS,uS=martin(Sig); u1=np.interp(e1,XS[0][::-1],uS[0][::-1]); u2=np.interp(e2,XS[1][::-1],uS[1][::-1]); n=uS[1].max(); Y=b[len(e1):].max(); res={}
    # Prop 5.4
    res['5.4']=.5*Y+(1-q)*mE-A
    # Prop 5.2 for every partition: I_0 = hull of a run of consecutive components, others single
    m=len(E); best_a,best_b=9,9; viol_a=viol_b=9
    for i in range(m):
        for j in range(i,m):
            I0=E[j][1]-E[i][0]; rest=sorted([lam[r] for r in range(m) if not i<=r<=j],reverse=True)+[0,0]; l=max([I0]+[E[r][1]-E[r][0] for r in range(m) if not i<=r<=j])
            Ya=max((1+k)*rest[0],l*n+.5*(1+k)*(rest[0]+rest[1])) if m>j-i+1 else l*n
            viol_a=min(viol_a,Ya-Y); bb=I0*np.concatenate([u1,u2])+(1+k)*rest[0]-b; viol_b=min(viol_b,bb.min())
    res['5.2a']=viol_a; res['5.2b']=viol_b
    # Prop 5.3 with l = nonincreasing majorant of the measured exponent on Sigma_2 (constant to the left of the first node, on the gap)
    hb=np.maximum.accumulate(b[len(e1):][::-1])[::-1]; hb=np.maximum(hb,0); r=q+k; v=(np.arange(4000)+.5)/4000*np.sqrt(r); s=v*v; x=s-k/2; lv=np.interp(x,e2,hb); a1=1-q; w=[]
    for xi,bx in zip(e1,b[:len(e1)]):
        de=-k/2-xi; den=2/np.pi*np.sqrt(de*(a1-de))/((s+de)*np.sqrt(s+a1)); w.append(np.sqrt(de*(a1-de))+(den*lv).sum()*np.sqrt(r)/4000-bx)
    res['5.3']=min(w); res['A<=1/2']=.5-A
    if verbose: print('m=%d q=%.3f k=%.3f mE=%.3f A=%.4f Y=%.4f n=%.3f 1 factor t=%.4f |'%(len(E),q,k,mE,A,Y,n,corr),' '.join('%s:%+.4f'%z for z in res.items()),flush=True)
    return res,corr
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3); T=float(sys.argv[2]) if len(sys.argv)>2 else 100
    t0=time.time(); worst={}
    # control: E an interval -> exponent of A must be 1/2 up to the log term
    r,c=test([(-.5,.5)],.3,.2,8,16); worst=dict(r)
    while time.time()-t0<T:
        m=int(rng.choice([2,2,3])); L=rng.dirichlet(np.ones(m)*rng.choice([.6,2,6])); 
        if L.min()<.02: continue
        g=np.exp(rng.uniform(-3.5,0,m-1)); u=np.concatenate([[0],np.cumsum(L[:-1]+g)]); E=[(float(p),float(p+l)) for p,l in zip(u,L)]
        q=float(rng.uniform(.05,.5)); k=float(np.exp(rng.uniform(-4,-.5))); r,c=test(E,q,k,8,16)
        for z in r: worst[z]=min(worst[z],r[z])
    print('WORST MARGINS',worst)
