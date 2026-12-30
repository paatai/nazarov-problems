# Curated by Paata Ivanisvili
# d=2: L curves per period L in y, weights w_j(1+sigma_j), y=p_j+h_j(kx); Newton for F=0 with eps = coefficient of (-1)^j cos in h fixed
import numpy as np, sys
from scipy.special import kv, gamma
from numpy.polynomial.legendre import leggauss
M=40; th=2*np.pi*np.arange(M)/M; D=th[:,None]-th[None,:]
def per(y,L,b,N=60):  # sum over n of sgn(y-nL)|y-nL|^{-b}, 0<y<L
    n=np.arange(N)[:,None,None]; S=((y+n*L)**-b-(L-y+n*L)**-b).sum(0); a,c=y+N*L,L-y+N*L
    return S+(c**(1-b)-a**(1-b))/(L*(1-b))+(a**-b-c**-b)/2+b*L*(a**(-b-1)-c**(-b-1))/12
def field(k,p,H,Sg,w,s):
    L=len(w); b=s-1; nu=s/2; c1=np.sqrt(np.pi)*gamma(s/2)/gamma((s+1)/2); mh=np.arange(1,H.shape[1]+1); ms=np.arange(1,Sg.shape[1]+1)
    h=p[:,None]+H @ np.cos(np.outer(mh,th)); dn=1+Sg @ np.cos(np.outer(ms,th)); Fx=np.zeros((L,M)); Fy=np.zeros((L,M))
    x,wg=leggauss(16); P=60; ed=np.concatenate([[0],2*np.pi*2.0**np.arange(-22,0),np.pi*np.arange(2,2*P+1)]); a_,b_=ed[:-1],ed[1:]
    v=((b_-a_)[:,None]*(x+1)/2+a_[:,None]).ravel(); wv=((b_-a_)[:,None]*wg/2).ravel(); V=ed[-1]
    for i in range(L):
        def A(sg):
            W=sg*v; q=k*sum(-2*H[i,m-1]*np.sin(m*(th[:,None]-W/2))*np.sin(m*W/2) for m in mh)/W
            r=(1+q*q)**(-(s+1)/2)*(1+sum(Sg[i,m-1]*np.cos(m*(th[:,None]-W)) for m in ms)); return r,q*r
        (ax,ay),(bx,by)=A(1),A(-1); f=w[i]*k**(s-1)
        Fx[i]+=f*((ax-bx)*v**-s @ wv); Fy[i]+=f*((ay-by)*v**-s @ wv)+f*k*2*(h[i]-p[i])*V**-s/s
        Fx[i]+=f*sum(Sg[i,m-1]*2*np.sin(m*th)*V**-s*np.cos(m*V)/m for m in ms)
        for j in range(L):
            Y0=h[i][:,None]-h[j][None,:]
            if j!=i: base=np.where(Y0>0,Y0,Y0+L); Ky=c1*per(base,L,b); 
            else:    # images of the same curve: n!=0
                n=np.arange(1,61)[:,None,None]; Ky=c1*(((Y0+n*L)**-b-(n*L-Y0)**-b).sum(0)); a,c=Y0+61*L,61*L-Y0
                Ky=Ky+c1*((c**(1-b)-a**(1-b))/(L*(1-b))+(a**-b-c**-b)/2+b*L*(a**(-b-1)-c**(-b-1))/12)
            Kx=np.zeros((M,M))
            for n in range(-14//L-1,14//L+2):
                if j==i and n==0: continue
                Y=Y0-n*L; aY=np.abs(Y)
                for m in range(1,60):
                    z=m*k*aY
                    if z.min()>38: break
                    pre=2*np.sqrt(np.pi)/gamma(nu+.5)*(m*k/(2*aY))**nu
                    Ky=Ky+2*Y*pre*kv(nu,z)*np.cos(m*D); Kx=Kx+2*pre*aY*kv(nu-1,z)*np.sin(m*D)
            Fx[i]+=w[j]*(Kx*dn[j]).mean(1); Fy[i]+=w[j]*(Ky*dn[j]).mean(1)
    return Fx,Fy
def run(w,eps,s=1.5,k0=1.858247149,mh=4,ms=4,it=8):
    L=len(w); w=np.array(w,float); alt=(-1.0)**np.arange(L)
    def unpack(u):
        k=u[0]; p=np.arange(L)*1.0; p[1:]+=u[1:L]; p-= (p-np.arange(L)).mean(); H=u[L:L+L*mh].reshape(L,mh).copy(); Sg=u[L+L*mh:].reshape(L,ms)
        H[:,0]+=(eps-(alt*H[:,0]).mean())*alt; return k,p,H,Sg
    def res(u):
        k,p,H,Sg=unpack(u); Fx,Fy=field(k,p,H,Sg,w,s); mm=np.arange(0,mh+1)
        a=2*Fy @ np.cos(np.outer(mm,th)).T/M; c=2*Fx @ np.sin(np.outer(np.arange(1,ms+1),th)).T/M
        pin=(alt*u[L:L+L*mh].reshape(L,mh)[:,0]).mean()-eps        # makes the redundant unknown definite
        return np.concatenate([a.ravel()[1:],c.ravel(),[pin]]),max(abs(Fx).max(),abs(Fy).max())
    u=np.zeros(L+L*(mh+ms)); u[0]=k0; u[L:L+L*mh:mh]=eps*alt
    for n in range(it):
        r,mx=res(u); print("  it",n,"mode residual %.2e max|F| %.2e k %.7f"%(abs(r).max(),mx,u[0]),flush=True)
        if abs(r).max()<1e-10: break
        J=np.zeros((len(r),len(u)))
        for i in range(len(u)): d=np.zeros(len(u)); d[i]=1e-4; J[:,i]=(res(u+d)[0]-res(u-d)[0])/2e-4
        u=u-np.linalg.solve(J,r)
    k,p,H,Sg=unpack(u); return k,p,H,Sg,mx
if __name__=="__main__":
    np.set_printoptions(precision=6,suppress=True,linewidth=150)
    for w,eps in (((1,1),0.05),((1.15,0.85),0.05),((1.3,0.7),0.05)):
        print("w",w,"eps",eps); k,p,H,Sg,mx=run(w,eps); print(" k",k,"p",p,"\n H",H,"\n Sigma",Sg)
