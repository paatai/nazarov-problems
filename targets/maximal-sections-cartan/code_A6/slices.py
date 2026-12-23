# Curated by Paata Ivanisvili
# R^5 (m = 1), numerical, Section 1 of NOTE_R5.md: second derivative in t at t=0 of the contribution of one slice eta = const; its sign is not fixed.
# m=1: slice function E(eta,z;u,t)=int_0^a int_0^b W^(-1/2) I(z/2,k) dx dy, I(P,k)=(2/3)(P+2k) sqrt(P-k)_+ +(4/3)(-k)_+^(3/2), k=(T+2 l x)(T-2 l y)/(x+y)^2
import numpy as np
g,w=np.polynomial.legendre.leggauss(48)
def nodes(a,b,rc,nr=5,nz=48):
    # polar-like coordinates near the corner: x=a sin^2(p/2), y=b sin^2(q/2), p,q in (0,pi): dx/sqrt(x(a-x))=dp. then polar in (p,q): p=R cos(phi), q=R sin(phi)
    # panels in R graded towards 0 (scale rc)
    P=[];Q=[];Wt=[]
    phi=np.pi/4*(1+g); wph=np.pi/4*w
    ed=[0]+list(rc*2.0**np.arange(-3,40)); 
    for ph,wp in zip(phi,wph):
        Rm=np.pi/max(np.cos(ph),np.sin(ph)); e=[r for r in ed if r<Rm*0.8]+[Rm]
        for r0,r1 in zip(e[:-1],e[1:]):
            R=(r0+r1)/2+(r1-r0)/2*g16; P.append(R*np.cos(ph)); Q.append(R*np.sin(ph)); Wt.append(wp*(r1-r0)/2*w16*R)
    p,q=np.concatenate(P),np.concatenate(Q); wt=np.concatenate(Wt)
    x=a*np.sin(p/2)**2; y=b*np.sin(q/2)**2; return x,y,wt/np.sqrt((a+y)*(b+x))
g16,w16=np.polynomial.legendre.leggauss(14)
def I(P,k): return 2/3*(P+2*k)*np.sqrt(np.maximum(P-k,0))+4/3*np.maximum(-k,0)**1.5
def E(eta,z,eps,ts):
    c,s=np.cos(eps),np.sin(eps); a=(c-np.sqrt(3)*s)/np.sqrt(2); b=(c+np.sqrt(3)*s)/np.sqrt(2); l=np.sqrt(1.5)*eta; out=[]
    for t in ts:
        T=t+2*eta*s; x,y,wt=nodes(a,b,max(abs(T),1e-3)**.5*1.5); k=(T+2*l*x)*(T-2*l*y)/(x+y)**2; out.append((wt*I(z/2,k)).sum())
    return np.array(out)
if __name__=='__main__':
    # test with the ball: sum over slices = const (1-t^2)^2
    ge,we=np.polynomial.legendre.leggauss(40); et=ge/2; wt=we/2
    for eps in (0.0,0.2,0.45):
        ts=np.array([0,.05,.1,.2]); v=sum(ww*E(e,1-4*e*e,eps,ts) for e,ww in zip(et,wt)); print('ball eps=%.2f'%eps, v/v[0], (1-ts**2)**2)
    h=.04
    for s in (0.02,.2,.5,.8,.97):
        eps=-np.arcsin(s)/3
        row=[]
        for sr in (-1.5,-.8,-.4,-.2,-.1,0,.1,.2,.4,.8,1.5):   # eta/sqrt(z)
            v=E(sr,1.0,eps,np.array([-h,0,h])); row.append((v[0]+v[2]-2*v[1])/h**2)
        print('s=%.2f  E_tt(eta/sqrt z):'%s,' '.join('%7.3f'%q for q in row),flush=True)
