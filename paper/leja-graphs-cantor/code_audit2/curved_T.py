# Curated by Paata Ivanisvili
# Lemma 5.7 of leja-graphs-cantor (compensating kernel) on a letter T with CURVED edges.
# Exterior map of a star: f(e^{i phi}) has modulus prod |2 sin((phi-th_k)/2)|^{al_k} and constant argument between the th_k;
# sector angles pi*al_k at the vertex 0. The Moebius map M(z)=z/(1-e z) turns the rays into circular arcs.
# Everything is computed from the definitions: q_z by (5.4), R_z, a_z by int R_z dmu = 0, psi_z = A_0 R_z/(2 pi) as a principal value.
import numpy as np
from numpy.polynomial.legendre import leggauss
al=np.array([1.0,0.5,0.5]); th=np.array([0.0,2.3,4.1]); kap=1/al
e=0.45*np.exp(0.9j); xg,wg=leggauss(10)
def mod(p): return np.prod([np.abs(2*np.sin((p-t)/2))**a for t,a in zip(th,al)],axis=0)
SC=max(mod(np.linspace(0,2*np.pi,200001))); 
arg=[0.0]                                                         # direction of the ray on (th_k,th_{k+1}): jumps by pi*al at th
for a in al[1:]: arg.append(arg[-1]-np.pi*a)
arg=np.array(arg)
def edge(p): return np.searchsorted(th,np.mod(p,2*np.pi),side='right')-1
def dlog(p): return sum(a/2/np.tan((p-t)/2) for t,a in zip(th,al))
def F(p):
    k=edge(p); z=mod(p)/SC*np.exp(1j*arg[k]); return z/(1-e*z),k
def dF(p):                                                        # |d/dphi F|
    k=edge(p); r=mod(p)/SC; z=r*np.exp(1j*arg[k]); return np.abs(r*dlog(p))/np.abs(1-e*z)**2
def frame(rz,k):                                                  # point, unit tangent, curvature of the edge k at the parameter |z|=rz
    z=rz*np.exp(1j*arg[k]); M1=1/(1-e*z)**2; T=M1*np.exp(1j*arg[k])/abs(M1); K=(np.exp(1j*arg[k])*2*e/(1-e*z)).imag/abs(M1)
    return z/(1-e*z),T,K
def smooth(x): x=np.clip(x,0,1); return x**3*(10-15*x+6*x*x)      # C^2 step
def bis(fun,a,b):
    fa=fun(a)
    for _ in range(200):
        c=(a+b)/2
        if (fun(c)>0)==(fa>0): a=c
        else: b=c
    return (a+b)/2
def pre(r,k):                                                     # the two preimages of the point |z|=r on ray k
    lo=th[k];hi=th[k+1] if k+1<len(th) else 2*np.pi; tip=bis(dlog,lo+1e-13,hi-1e-13)
    g=lambda p: mod(p)/SC-r
    return [bis(g,lo+1e-16 if lo==0 else lo,tip),bis(g,hi,tip)],tip
class Z:
    def __init__(s,r,k,cs,c1,m1=5,p=5,r0=0.12):
        s.k=k; s.z,s.T,s.K=frame(r,k); s.d=abs(s.z); s.cs=cs; s.c1=c1; s.m1=m1; s.p=p; s.r0=r0; s.a=0.0
        s.ph,_=pre(r,k); s.jac=[dF(np.array([q]))[0] for q in s.ph]
    def parts(s,ph):
        X,k=F(ph); D=s.z-X; D=np.where(np.abs(D)<1e-300,1e-300,D); q=(s.T**2/D**2-1j*s.K*s.T/D).real
        h=np.abs(D)*s.K/2; arc=np.abs(D)*np.where(np.abs(h)>1e-9,np.arcsin(np.clip(h,-1,1))/np.where(h==0,1,h),1)
        on=k==s.k; chi=np.where(on,smooth((arc/s.d-s.cs/2)/(s.cs/2)),1.0)
        x=np.abs(X)/s.d; Sg=np.where(on,s.d**-2*x**s.m1/(1+x**(s.m1+s.p))*(1-smooth(np.abs(X)/s.r0-1)),0)
        return X,q,chi,Sg
    def R(s,ph): X,q,chi,Sg=s.parts(ph); return chi*(np.where(chi>0,q,0)-s.c1*Sg)-s.a/s.d**2*(1-chi)
def mesh(sing,scales,lo,hi):                                      # graded composite Gauss rule
    b=[lo,hi]
    for t,sc in zip(sing,scales):
        for sg in (-1,1): b+=list(t+sg*np.pi*2.0**-np.arange(0,sc))
        b.append(t)
    b=np.unique([x for x in b if lo<=x<=hi]); b=b[np.concatenate([[True],np.diff(b)>1e-15])]; h=np.diff(b)/2; m=(b[1:]+b[:-1])/2
    return (m[:,None]+h[:,None]*xg).ravel(),(h[:,None]*wg).ravel()
def feat(s):                                                      # singular points of R o F: vertices and the preimages of z
    S=[];L=[]
    for t in list(th)+[2*np.pi]: S.append(t);L.append(46)
    for q,j in zip(s.ph,s.jac):
        w=s.cs*s.d/j; n=int(np.ceil(np.log2(np.pi/w)))+4; S.append(q);L.append(n)
        for v in np.linspace(-1.2,1.2,9): S.append(q+v*w);L.append(n)
    return S,L
def halfder(s,p,fun):                                             # (1/4pi) pv int (f(p')-f(p))/sin^2((p-p')/2) dp'
    S,L=feat(s); S2=[];L2=[]
    for t,l in zip(S,L):
        for u in ((t-p)%(2*np.pi),(p-t)%(2*np.pi)):
            u=min(u,2*np.pi-u); S2.append(u);L2.append(l)
    S2.append(0);L2.append(44)
    t,w=mesh(S2,L2,0,np.pi); f0=fun(np.array([p]))[0]
    lo=1e-6*min([x for x in S2 if x>0]+[1.0]); g=np.where(t>lo,fun(p+t)+fun(p-t)-2*f0,0.0)
    i=np.argmin(np.where(t>lo,t,9)); g=np.where(t>lo,g,g[i]*(t/t[i])**2)
    return (w*g/np.sin(t/2)**2).sum()/(4*np.pi)
def pole():
    from numpy.linalg import norm
    ze=1.5*np.exp(-1j*np.angle(e)); tgt=1/e
    def ff(z): return np.prod([(z-np.exp(1j*t))**a for t,a in zip(th,al)])/z
    # normalise the constant argument with the boundary values
    c=F0(1.0)/ff(np.exp(1j*1.0)*(1+1e-12))
    for _ in range(200):
        h=1e-6; v=c*ff(ze)-tgt; dv=(c*ff(ze+h)-c*ff(ze-h))/(2*h); st=v/dv; st*=min(1,0.2/abs(st)); ze-=st
    assert abs(c*ff(ze)-tgt)<1e-8 and abs(ze)>1.0; return ze
def F0(p): return mod(np.array([p]))[0]/SC*np.exp(1j*arg[edge(np.array([p]))[0]])
if __name__=='__main__':
    zp=pole(); cs,c1=0.05,0.02
    pois=lambda ph: (abs(zp)**2-1)/np.abs(np.exp(1j*ph)-zp)**2/(2*np.pi)
    print('curved T: curvatures of the edges',['%.3f'%frame(.3,k)[2] for k in range(3)],' pole of M at zeta=%.3f%+.3fi'%(zp.real,zp.imag))
    for k in range(3):
        for r in (0.05,0.015,0.004,0.001):
            s=Z(r,k,cs,c1); S,L=feat(s); t,w=mesh(S,L,0,2*np.pi); X,q,chi,Sg=s.parts(t); mu=pois(t)
            s.a=s.d**2*(w*mu*chi*(np.where(chi>0,q,0)-c1*Sg)).sum()/(w*mu*(1-chi)).sum()
            assert abs((w*mu*s.R(t)).sum())<1e-6*s.d**-2
            P=lambda pw: sum(1/(4*np.pi*np.sin((pz-q)/2)**2*jz*jq) for pz,jz in zip(s.ph,s.jac) for q,jq in pw)
            sup=0;near=9e9;info=None
            for kk in range(3):
                _,tip=pre(1e-3,kk); rmax=mod(np.array([tip]))[0]/SC
                for rw in np.concatenate([r*np.geomspace(1e-3,1e3,61),rmax*(1-np.geomspace(1e-4,.5,8)),r*(1+cs*np.array([-3,-2.2,-1.5,-1,-.6,-.2,.2,.6,1,1.5,2.2,3]))]):
                    if rw>=rmax*.99999: continue
                    pw,_=pre(rw,kk); pw=[(q,dF(np.array([q]))[0]) for q in pw]
                    psi=sum(halfder(s,q,s.R)/j for q,j in pw)/(2*np.pi); Xw=frame(rw,kk)[0]
                    if kk==k and abs(Xw-s.z)<=.25*cs*s.d: near=min(near,psi*s.d**3); continue
                    ra=abs(psi)*s.d/P(pw)
                    if ra>sup: sup=ra;info=(kk,rw/r)
            print(f'edge {k} (kappa next to it {kap[k]:.0f},{kap[(k+1)%3]:.0f}) d={s.d:.5f}: a_z c*^2={s.a*cs**2:.3f} (in [0.5,5]); min psi d^3 near z={near:.2e}>0; sup |psi| d/P = {sup:.2e} at edge {info[0]}, |w|/|z|={info[1]:.3g}')
