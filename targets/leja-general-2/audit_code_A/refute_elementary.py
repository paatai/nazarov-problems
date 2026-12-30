# Curated by Paata Ivanisvili
# Random attempts to refute the elementary inequalities: Lemma 1, Lemma 2, (B2) of Section 7', (8.1).
import numpy as np
rng=np.random.default_rng(7); N=2_000_000; ka=0.2
lu=lambda lo,hi,n=N: np.exp(rng.uniform(np.log(lo),np.log(hi),n))
a,b=lu(1e-4,1e4),lu(1e-4,1e4); al,be=b/(a+b),a/(a+b)
def L(z):  # log|1+z| without cancellation, z complex or real
    z=np.asarray(z); return np.where(np.abs(z)<0.5,0.5*np.log1p(np.where(np.abs(z)<0.5,2*z.real+np.abs(z)**2,0)),np.log(np.abs(1+z)+1e-300))
Phi=lambda t: al*L(a/t)+be*L(-b/t)
t=np.exp(-ka)*b*lu(1,1e5); print("L1(i)  max Phi*t(t+a)/(ab) =",np.max(Phi(t)*t*(t+a)/(a*b)),"(<= -0.19)")
t=np.exp(-ka)*b/lu(1,1e5); m=np.minimum; r=Phi(t)/(np.log(b/t)+np.log(m(a,b)/m(a,t))); print("L1(ii) max ratio =",r.max(),"(<= 10)")
x=lu(1e-5,1e5)*np.exp(1j*rng.uniform(0,2*np.pi,N)); F=al*L(a/x)+be*L(-b/x); print("L1(iii) max F*2|x|^2/(ab) =",np.max(F*2*np.abs(x)**2/(a*b)),"(<= 1)")
om=rng.uniform(1e-3,np.pi-1e-3,N); chi=1+np.cos(om); eps=a*b/(a+b); cc=np.minimum(chi/4,.095)
Pc=lambda x: al*L(-a*np.exp(1j*om)/x)+be*L(-b/x)
t=np.exp(-ka)*b*lu(1,1e5); print("L2(i)  max Phi^c*t/(cc*eps) =",np.max(Pc(t)*t/(cc*eps)),"(<= -1)")
t=np.exp(-ka)*b/lu(1,1e5); r=Pc(t)/(np.log(b/t)+np.log(m(a,b)/m(a,t))); print("L2(ii) max ratio =",r.max(),"(<= 10)")
print("L2(iii) max =",np.max(Pc(x)/(2*eps/np.abs(x)+(a+b)*eps/(2*np.abs(x)**2))),"(<= 1)")
# (B2): x = xi+iv, v <= 1e-4*xi, xi >= e^{-0.23} b : F <= -0.055 ab/(|x|(|x|+a))
xi=np.exp(-.23)*b*np.where(rng.random(N)<.5,lu(1,3),lu(1,1e4)); v=1e-4*xi*rng.random(N); x=xi+1j*v; T=np.abs(x)
F=al*L(a/x)+be*L(-b/x); print("(B2)   max F*T(T+a)/(ab) =",np.max(F*T*(T+a)/(a*b)),"(<= -0.055)")
u=v**2/xi**2; k=xi>=2*b; q=(al*v**2/(xi+a)**2+be*v**2/(xi-b)**2-u)/(u*a*b/(xi*(xi+a))+1e-300); print("(B2)   max (al p1+be p2-u)/(u ab/(xi(xi+a))) =",np.max(q[k]),"(<= 16)")
# (8.1) on a C^{1,1} curve: curvature jumps, kappa(s)=k0*sign(sin(7 s)) etc.
s=np.linspace(-.5,.5,400001); ds=s[1]-s[0]; worst=0
for trial in range(6):
    kap=3*np.sign(np.sin(rng.uniform(3,60)*s+rng.uniform(0,6))); th=np.cumsum(kap)*ds; g=np.cumsum(np.exp(1j*th))*ds; n=len(s)
    i0=rng.integers(int(.3*n),int(.7*n),100000); A=np.maximum(1,(lu(1e-4,1e-1,100000)/ds).astype(int)); B=np.maximum(1,(lu(1e-4,1e-1,100000)/ds).astype(int)); tt=(rng.choice([-1,1],100000)*lu(1e-4,.29,100000)/ds).astype(int)
    ok=(tt!=0)&(tt!=-A)&(tt!=B); i0,A,B,tt=i0[ok],A[ok],B[ok],tt[ok]; aa,bb,t=A*ds,B*ds,tt*ds; al1,be1=bb/(aa+bb),aa/(aa+bb); X=g[i0+tt]
    P2=al1*np.log(np.abs(X-g[i0-A]))+be1*np.log(np.abs(X-g[i0+B]))-np.log(np.abs(X-g[i0])); P=al1*np.log(np.abs(t+aa))+be1*np.log(np.abs(t-bb))-np.log(np.abs(t))
    worst=max(worst,np.max((P2-P)/np.minimum(aa*bb/np.abs(t),np.minimum(aa,bb))))
print("(8.1)  worst C_gamma =",worst," (bounded; curvature 3 with jumps)")
