# Curated by Paata Ivanisvili
# Sanity check of Lemma 2.1: loss of D^2phi1(nu',nu')+D^2phi1(v',v') against H on region R1, divided by the bracket in (R2);
# and J >= X/4 on region R2.  Exact derivatives, random cubic polynomials phi_0.
import sys
import numpy as np
rng = np.random.default_rng(7)
def sym3(T):
    import itertools
    return sum(np.transpose(T,p) for p in itertools.permutations(range(3)))/6
def theta(u): return np.where(abs(u)<1,(15/16)*(1-u*u)**2,0)
def Theta(u):
    u=np.clip(u,0,1); return (15/16)*(u-2*u**3/3+u**5/5)
def ITheta(u):   # int_0^u Theta
    v=np.clip(u,0,1); base=(15/16)*(v**2/2-v**4/6+v**6/30); return base+0.5*np.maximum(u-1,0)
def gfun(t,dl):
    k=np.round(t); u=t-k; a=abs(u); sg=np.sign(u)
    g2=1-theta(a/dl)/dl; g1=sg*(a-Theta(a/dl)); g0=a*a/2-dl*ITheta(a/dl)
    return g0,g1,g2
def cut1d(u,e):   # u in [-1,1] scaled so the cube is |u|<=1; 1 for |u|<=1-2e, 0 for |u|>=1-e
    t=np.clip((abs(u)-(1-2*e))/e,0,1); f=1-(10*t**3-15*t**4+6*t**5)
    f1=-(30*t**2-60*t**3+30*t**4)/e*np.sign(u); f2=-(60*t-180*t**2+120*t**3)/e**2
    return f,f1,f2
def cutoff(y,l,e):
    n=len(y); u=2*y/l; F=[cut1d(ui,e) for ui in u]
    f=np.array([a[0] for a in F]); f1=np.array([a[1] for a in F])*2/l; f2=np.array([a[2] for a in F])*4/l**2
    val=np.prod(f); gr=np.zeros(n); H=np.zeros((n,n))
    for i in range(n):
        gr[i]=f1[i]*np.prod(np.delete(f,i))
        for j in range(n):
            H[i,j]= f2[i]*np.prod(np.delete(f,i)) if i==j else f1[i]*f1[j]*np.prod(np.delete(f,[i,j]))
    return val,gr,H
def trial(n):
    B=rng.normal(size=(n,n)); B=(B+B.T)/2; B*=rng.uniform(0.2,1)/(4*np.sqrt(n))/np.linalg.norm(B,2)
    T=sym3(rng.normal(size=(n,n,n))); T/=np.sqrt((T**2).sum())/rng.uniform(0.3,1.5)
    Qr,_=np.linalg.qr(rng.normal(size=(n,n)))      # rows: orthonormal frame e_1..e_n in cube coordinates
    c=np.zeros(n); c[1]=1.0
    dl=10**rng.uniform(-4,-1); eta=10**rng.uniform(-1.5,-0.95); l=10**rng.uniform(-3,-1.3)
    m=10**rng.uniform(np.log10(48),3)
    h=rng.uniform(0.01,1)*0.02*eta*l/m*10**rng.uniform(-1.0,0)
    if rng.random()<0.5: B[1,2]=B[2,1]=B[1,2]*10**rng.uniform(-3,0)
    C=np.zeros((n,n))
    for k in range(n): C[0,k]=C[k,0]=-B[2,k]
    C[1,1]=-B[0,2]
    b0=abs(B[1,2])
    br=l*l+b0*l+m*l**4/dl+m**3*h*h/dl+(m*h)**2/(eta*l)+h*h/(eta*l)**2+m*dl*h*h/(eta*l)**2
    worst=0; worstR2=9e9
    for _ in range(60):
        yc=rng.uniform(-l/2,l/2,size=n)       # cube coordinates
        if rng.random()<0.5: # put some points in the cutoff layer
            i=rng.integers(n); yc[i]=np.sign(yc[i])*l/2*(1-eta*rng.uniform(0.2,2.2))
        y=Qr @ yc
        # move y in direction e_3 to be near a ridge with prob 1/2
        om=y[2]+0.5*y @ C @ y
        if rng.random()<0.6:
            y=y.copy(); y[2]+= (np.round(om/h)*h-om)+h*dl*rng.uniform(-2,2); yc=Qr.T @ y
            if np.max(abs(yc))>l/2: continue
            om=y[2]+0.5*y @ C @ y
        gp=np.zeros(n); gp[0]=1; gp=gp+B @ y+0.5*np.einsum('ijk,j,k',T,y,y); D2=B+np.einsum('ijk,k',T,y)
        a0=np.linalg.norm(gp); a=gp/a0; v=c-(c @ a)*a; v/=np.linalg.norm(v)
        H=a @ D2 @ a+v @ D2 @ v
        x1,g1c,h1c=cutoff(yc,l,eta/2); x2,g2c,h2c=cutoff(yc,l*(1-eta),eta/2)
        Tt=12.0
        X=2*Tt*x1+(m-2*Tt)*x2; gX=Qr @ (2*Tt*g1c+(m-2*Tt)*g2c); hX=Qr @ (2*Tt*h1c+(m-2*Tt)*h2c) @ Qr.T
        g0,g1,g2=gfun(np.array(om/h),dl); g0,g1,g2=float(g0),float(g1),float(g2)
        go=C @ y; go=go.copy(); go[2]+=1
        gPsi=h*g1*X*go+h*h*g0*gX
        HPsi=g2*X*np.outer(go,go)+h*g1*X*C+h*g1*(np.outer(go,gX)+np.outer(gX,go))+h*h*g0*hX
        N=gp+gPsi; nu=N/np.linalg.norm(N); M=D2+HPsi
        f=go-(go @ nu)*nu; f/=np.linalg.norm(f)
        dist=abs(om/h-np.round(om/h))
        if X<=2*Tt or dist<=2*dl:
            vp=v-(v @ nu)*nu-(v @ f)*f; vp/=np.linalg.norm(vp)
            K=nu @ M @ nu+vp @ M @ vp
            worst=max(worst,(H-K)/br)
        if X>=Tt and dist>=dl:
            worstR2=min(worstR2,(nu @ M @ nu+f @ M @ f)/X)
    return worst,worstR2,(n,dl,eta,l,m,h,b0,br)
for n in (3,4):
    res=[trial(n) for _ in range(int(sys.argv[1]))]
    w=np.array([r[0] for r in res]); w2=np.array([r[1] for r in res])
    i=w.argmax(); print("n",n,"max loss/bracket",w.max(),"at",res[i][2]," min J/X on R2",w2.min(),flush=True)
