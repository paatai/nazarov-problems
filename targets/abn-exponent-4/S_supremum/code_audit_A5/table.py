# Curated by Paata Ivanisvili : conditions (G1)-(G3),(H) for T=[0,h1] u [h1+g,1+g], |T|=1
import numpy as np, math, sys
from numpy import sqrt, pi
GL=np.polynomial.legendre.leggauss(400)
def Om2(m,g,n=4000):    # Omega_2(m;g): u' = (x^2+al x+be)/sqrt|prod(x-e_i)|, int u' = 0 over each interval
    e=[0,1-m,1-m+g,1+g]; al=-sum(e)/2; t=np.cos(pi*(np.arange(n)+.5)/n); y=(e[2]+e[3])/2+(e[3]-e[2])/2*t
    k=1/sqrt((y-e[0])*(y-e[1])); be=-np.sum((y*y+al*y)*k)/np.sum(k); z=-al/2-sqrt(al*al/4-be)
    f=0; c=1-np.concatenate([[1],np.logspace(-.3,-9,40),[0]])
    for a,b in zip(c[:-1],c[1:]):
        x=z*((a+b)/2+(b-a)/2*GL[0])**2; f+=np.sum(GL[1]*(b-a)*(x*x+al*x+be)/sqrt((e[1]-x)*(e[2]-x)*(e[3]-x))*sqrt(z))
    return 2*abs(f)

def d_of(m,g): return 1-Om2(m,g)
def Pex(x,L,r):      # B=(0,L): P_x(L<X<L+r), exact: harmonic measure, substitution
    c=L/2; R=c; X=x-c; th=np.sqrt(np.maximum(R*R-X*X,0)); n=400; q=np.linspace(0,math.sqrt(r),n+1); q=(q[1:]+q[:-1])/2; dq=math.sqrt(r)/n
    y=R+q*q; return float(np.sum(th/np.pi*2*dq/np.sqrt(y+R)/(y-X)))
def G1val(L,reach,beta):  # max over x of u_B+beta*P ; and largest admissible c0 from the second condition
    xs=L/2+L/2*np.sin(np.linspace(-np.pi/2,np.pi/2,801)); u=np.sqrt(np.maximum(xs*(L-xs),0)); v=np.array([ui+beta*(Pex(x,L,reach) if 0<x<L else (1. if x>=L else 0.)) for x,ui in zip(xs,u)])
    c=min(.5-beta,.25)
    for c0 in np.linspace(.25,0,251):
        s=u<=c0
        if np.all(v[s]<=.5-c0+1e-12) and beta<=.5-c0: c=c0; break
    else: c=0
    return v.max(),xs[int(np.argmax(v))],c
def Bplus(h1,h2,g): E=math.sqrt((g+h1)*(g+h2)); return E/math.pi*math.log(1/math.tan(math.pi*g/(4*(g+h2)))),E
def row(h1,g):
    h2=1-h1; Bp,E=Bplus(h1,h2,g); b2=.5*h2*E/g; b1c=.5*h1*E/g; hull=.5*(1+g); d=d_of(h2,g)
    beta2=min(Bp,b2,hull)                      # bound for K_2 from (B1),(B2)
    beta1=min(b1c,hull)
    for _ in range(6):                         # (B4) used alternately
        beta1=min(beta1,G1val(h1,h2+g,beta2)[0]); beta2=min(beta2,G1val(h2,h1+g,beta1)[0])
    v,x,c=G1val(h1,h2+g,beta2)
    pairs=[('hull',1+g,0.),('h1-h2',h1-h2,Bp),('J=K1',h1,beta2),('J=K2',h2,beta1)]
    G3=[(n,k/2+b) for n,k,b in pairs]; g3=min(G3,key=lambda t:t[1])
    H=[(n,1-(1-2*b)/k,b) for n,k,b in pairs if k>1e-12]; hh=min(H,key=lambda t:t[1])
    # G2 with K empty: S'=[-ze,h1+eta] u K2
    g2=9; arg=None; eR=g+h2; 
    for eta in np.linspace(0,g*.999,30):
        ze=max(0,eR-.5*h1-1.5*eta,.5*eR-.5*h1-1*eta if False else 0,3*eR-h1-2*g-2*eta)
        # conditions with e_L=0 (no component on the left): (W1) e_R'<=l'/2, e_R'/2<=l'/2 ; (W2) 3e_R'<=l'+2g'
        ze=max(0.,2*(eR-eta)-(h1+eta),3*(eR-eta)-(h1+eta)-2*(g-eta)); l=h1+eta+ze; M=l+h2; mm=M*Om2(h2/M,(g-eta)/M)/2 if g-eta>1e-9 else M/2
        if mm<g2: g2=mm; arg=(round(float(eta),3),round(float(ze),3))
    return dict(g=g,d=d,Bp=Bp,b2=b2,beta2=beta2,beta1=beta1,G1=v,c0=c,G2=g2,G2arg=arg,G3=g3,H=hh)
if __name__=="__main__":
    for h1 in (.5,.8):
        print('T = [0,%.1f] u [%.1f+g,1+g]'%(h1,h1))
        for g in (1e-4,1e-3,.01,.03,.0731/2 if h1==.5 else .05,.1,.2,.3,.5,1.,3.):
            r=row(h1,g); print(' g=%-7.4g d=%.4f B+=%.4f (B2)=%.4g beta2=%.4f beta1=%.4f | G1=%.4f%s c0=%.3f | G2=%.4f%s %s | G3=%.4f%s (%s) | h=%.4f %s (%s, beta=%.3f)'%(g,r['d'],r['Bp'],r['b2'],r['beta2'],r['beta1'],r['G1'],'*' if r['G1']<=.5 else ' ',r['c0'],r['G2'],'*' if r['G2']<=.5+1e-9 else ' ',r['G2arg'],r['G3'][1],'*' if r['G3'][1]<=.5 else ' ',r['G3'][0],r['H'][1],'(H)*' if r['d']>=r['H'][1] and r['H'][2]<.5 else '-',r['H'][0],r['H'][2]),flush=True)
