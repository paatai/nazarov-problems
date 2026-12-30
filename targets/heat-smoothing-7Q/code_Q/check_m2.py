# Curated by Paata Ivanisvili
# N213, Line Q: three-level functional (m=2). (A) check of (Q14) on the cube against finite differences; (B) check of the Hessian formula (Q15) in the one-dimensional Gauss space.
import numpy as np
def cube(n,r,L1,rho1,rho2,t,T,R1,R2,rng):
    N=1<<n; I=np.arange(N); fl=[I^(1<<j) for j in range(n)]; G=np.zeros((N,N))
    for f in fl: G[I,f]+=.5; G[I,I]-=.5
    w,V=np.linalg.eigh(G); P=lambda s:(V*np.exp(s*w)) @ V.T; f0=rng.normal(size=N); r1,r2,r3=r; a1,a2,a3=[x-1 for x in r]
    def b(s): u=P(t+s) @ f0; g=P(T+L1*s) @ (u*u); K1=P(R1+rho1*s) @ g**r1; K2=P(R2+rho2*s) @ K1**r2; return np.log(np.mean(K2**r3))
    h=2e-4; num=(-b(2*h)+16*b(h)-30*b(0)+16*b(-h)-b(-2*h))/(12*h*h)
    D=lambda v,f:(v-v[f])/2; u=P(t) @ f0; Gam=sum(D(u,f)**2 for f in fl); G2=Gam+sum(D(D(u,fl[i]),fl[j])**2 for i in range(n) for j in range(n) if i!=j)
    g=P(T) @ (u*u); th=(P(T) @ Gam)/g; N2=(P(T) @ G2)/g; p1,p2=P(R1),P(R2); K0=g; K1=p1 @ g**r1; K2=p2 @ K1**r2
    A=lambda v,ax:v.reshape([-1 if i==ax else 1 for i in range(3)])*np.ones((N,N,N))    # axes: X2,X1,X0
    p=(p2[:,:,None]*p1[None,:,:]); k0,k1,k2=A(K0,2),A(K1,1),A(K2,0); H0=k2**a3*k1**a2*k0**a1; H1=k2**a3*k1**a2; H2=k2**a3; Ga=p*H0*k0; Ga/=Ga.sum(); E=lambda f:(Ga*f).sum()
    def LJ(H): return sum(.5*(H[np.ix_(f,f,f)]-H) for f in fl)
    c1=lambda f:((Ga*f).sum(2,keepdims=True)/Ga.sum(2,keepdims=True))*np.ones((N,N,N)); c2=lambda f:((Ga*f).sum((1,2),keepdims=True)/Ga.sum((1,2),keepdims=True))*np.ones((N,N,N))
    nu=[A(G @ K/K,ax) for K,ax in ((K0,2),(K1,1),(K2,0))]; chi=[LJ(H)/H for H in (H0,H1,H2)]; eta=[nu[i]-chi[i] for i in range(3)]; a=[a1,a2,a3]; rr=[r1,r2,r3]; ro=[1+L1,rho1,rho2]; q=[r1*r2*r3,r2*r3,r3,1.]
    Yy=[a[i]*nu[i]+chi[i] for i in range(3)]; ka0=ro[0]*nu[0]-2*A(th,2); ka1=ro[1]*nu[1]+r1*c1(ka0); ka2=ro[2]*nu[2]+r2*c2(ka1); G0=ro[0]*eta[0]; d1=c1(G0); G1=ro[1]*eta[1]+d1; d2=c2(G1); G2_=ro[2]*eta[2]+d2
    Yt=[r1*ka0-G0,r2*ka1-G1,r3*ka2-G2_]; d=[0,d1,d2]; Rj=[E(ro[j]**2*eta[j]*Yy[j]+2*ro[j]*d[j]*Yy[j]+a[j]*d[j]**2) for j in range(3)]
    return num, E(Yt[2]**2)-E(Yt[2])**2+q[1]*E((Yt[0]-c1(Yt[0]))**2)+q[2]*E((Yt[1]-c2(Yt[1]))**2)+sum(q[j+1]*Rj[j] for j in range(3))+4*q[0]*E(A(N2-th**2,2))
rng=np.random.default_rng(1)
print('(A) cube n=2: finite diff %.6f  (Q14) %.6f'%cube(2,(1.5,1.4,1.3),2.,8.,30.,.1,.2,.3,.4,rng)); print('(A) cube n=3: finite diff %.6f  (Q14) %.6f'%cube(3,(1.2,1.7,1.5),1.,3.,5.,.05,.1,.2,.1,rng))
def gauss(r,ro,R1,R2,rng,M=150,X=13.,sc=.6):
    x=np.linspace(-X,X,M); r1,r2,r3=r; a=[y-1 for y in r]; rr=list(r); q=[r1*r2*r3,r2*r3,r3,1.]; gm=np.exp(-x*x/2); gm/=gm.sum()
    c=rng.normal(size=5); cen=rng.normal(size=5)*1.5; bb=rng.normal(size=5)*sc; ex=np.exp(c+np.outer(x,bb)); g0=ex.sum(1)+.3; g1=(ex*bb).sum(1); g2=(ex*bb*bb).sum(1); w=[np.log(g0)]; b=[g1/g0]; La=[g2/g0-(g1/g0)**2]; e=[np.exp(-R1),np.exp(-R2)]; mus=[]
    for j in range(2):
        ker=np.exp(-(x[None,:]-e[j]*x[:,None])**2/(2*(1-e[j]**2))); ker/=ker.sum(1,keepdims=True); m=ker*np.exp(rr[j]*w[j])[None]; K=m.sum(1); m=m/K[:,None]; mus.append((ker,m)); B=e[j]*rr[j]*(m @ b[j]); w.append(np.log(K)); b.append(B); La.append(e[j]**2*(m @ (rr[j]*La[j]+rr[j]**2*b[j]**2))-B*B)
    A=lambda v,ax:v.reshape([-1 if i==ax else 1 for i in range(3)])*np.ones((M,M,M)); ax=[2,1,0]
    G=gm[:,None,None]*mus[1][0][:,:,None]*mus[0][0][None]*A(np.exp(r1*w[0]+0),2)*A(np.exp(a[1]*w[1]),1)*A(np.exp(a[2]*w[2]),0); G/=G.sum(); E=lambda f:(G*f).sum()
    c1=lambda f:((G*f).sum(2,keepdims=True)/G.sum(2,keepdims=True))*np.ones((M,M,M)); c2=lambda f:((G*f).sum((1,2),keepdims=True)/G.sum((1,2),keepdims=True))*np.ones((M,M,M))
    C=np.array([[1,e[0],e[0]*e[1]],[e[0],1,e[1]],[e[0]*e[1],e[1],1]]); Lw=[A(La[i]-x*b[i],ax[i]) for i in range(3)]; bA=[A(b[i],ax[i]) for i in range(3)]; LA=[A(La[i],ax[i]) for i in range(3)]
    ip=lambda u,v:sum(C[i,l]*u[i]*v[l]*bA[i]*bA[l] for i in range(3) for l in range(3)); hs=lambda u,v:sum(C[i,l]**2*u[i]*v[l]*LA[i]*LA[l] for i in range(3) for l in range(3))
    unit=np.eye(3); hj=[np.array([a[l] if l>=j else 0. for l in range(3)]) for j in range(3)]; nu=[Lw[j]+bA[j]**2 for j in range(3)]; chi=[sum(hj[j][l]*Lw[l] for l in range(3))+ip(hj[j],hj[j]) for j in range(3)]; eta=[nu[j]-chi[j] for j in range(3)]; Yy=[a[j]*nu[j]+chi[j] for j in range(3)]
    d1=c1(ro[0]*eta[0]); d2=c2(ro[1]*eta[1]+d1); d=[0*d1,d1,d2]; lhs=sum(q[j+1]*E(ro[j]**2*eta[j]*Yy[j]+2*ro[j]*d[j]*Yy[j]+a[j]*d[j]**2) for j in range(3))
    s=np.cumsum(ro); om=[ro[0]*(1-a[0])]; oh=[0.]
    for j in (0,1): oh.append(om[j]/rr[j]-s[j]*a[j+1]); om.append(ro[j+1]*(1-a[j+1])+oh[j+1])
    rhs=0
    for j in range(3):
        up=np.array([a[l] if l>j else 0. for l in range(3)]); psi=(1-a[j])*unit[j]-up; Ph=oh[j]*unit[j]-(s[j-1] if j>0 else 0)*up; al=ro[j]**2*psi+2*ro[j]*Ph; be=a[j]*unit[j]+hj[j]; rhs+=q[j+1]*(E(hs(al,be)+ip(al,be))+a[j]*E(hs(Ph,Ph)+ip(Ph,Ph)))
    for i in range(2):
        for l in range(i+1,3): rhs+=q[i+1]*a[l]*(om[i]/rr[i])**2*C[i+1,l]**2*E(LA[l]*(LA[i+1]-rr[i]*e[i]**2*c1(LA[0]) if i==0 else LA[l]*(LA[i+1]-rr[i]*e[i]**2*c2(LA[1]))/LA[l]))
    return lhs,rhs
for p in [((1.5,1.4,1.3),(1.,3.,9.),.3,.5),((1.2,1.7,1.5),(2.,5.,7.),.8,.4),((1.8,1.3,1.6),(1.,2.,3.),.2,.3),((1.4,1.4,1.4),(3.,1.,2.),1.5,.2)]: print('(B) Gauss: sum q E R_j %.8f   Hessian formula %.8f'%gauss(*p,rng))
