# Curated by Paata Ivanisvili
# n = 2 separately (evidence only): full equation for bodies with two axes of symmetry, one level; Newton from non-circular starts, and iteration of the operator.
import numpy as np
M=720; ph=(np.arange(M)+.5)*2*np.pi/M; J=6
def body(c):            # h = 1 + sum c_j (cos 2j phi - 1 or +-) ; returns boundary points and h
    h=1+sum(c[j]*np.cos(2*(j+2)*ph) for j in range(J)); h1=sum(-2*(j+2)*c[j]*np.sin(2*(j+2)*ph) for j in range(J)); R=1+sum(c[j]*(1-4*(j+2)**2)*np.cos(2*(j+2)*ph) for j in range(J))
    return h,h1,R
def buoy(h,h1,R,D):     # h_{B_delta} at the angles ph[:M//4], area by dA = h R dphi/2, first moments by boundary integrals
    x=np.stack([h*np.cos(ph)-h1*np.sin(ph),h*np.sin(ph)+h1*np.cos(ph)],1); w=h*R*2*np.pi/M; out=[]
    A=w.sum()/2
    for m in range(0,M//4,6):
        u=np.array([np.cos(ph[m]),np.sin(ph[m])]); s=x@u
        # polar coordinates: cap area(t)=1/2 int (1-(t/s)^2)_+ w, moment = 1/3 int s(1-(t/s)^3)_+ w
        lo,hi=0,h[m]
        for _ in range(60):
            t=(lo+hi)/2; ok=s>t; a=.5*((1-(t/s[ok])**2)*w[ok]).sum()
            if a>D*A: lo=t
            else: hi=t
        ok=s>t; out.append(((s[ok]*(1-(t/s[ok])**3))*w[ok]).sum()/3/(D*A))
    return np.array(out),h[np.arange(0,M//4,6)]
rng=np.random.default_rng(3)
def F(c,D):
    h,h1,R=body(c); b,hh=buoy(h,h1,R,D); q=b/hh; return q-q.mean()
for D in (.5,.3,.1,.02):
    res=[]
    for run in range(8):
        c=rng.normal(size=J)/((2*(np.arange(J)+2))**2-1); c*=rng.uniform(.3,.9)/np.abs(c*((2*(np.arange(J)+2))**2-1)).sum(); c0=np.abs(c).sum(); f=F(c,D)
        for it in range(40):
            Jm=np.array([(F(c+1e-6*e,D)-f)/1e-6 for e in np.eye(J)]).T; d=-np.linalg.lstsq(Jm,f,rcond=None)[0]; s=1.
            while s>1e-4:
                cn=c+s*d
                if body(cn)[2].min()>0 and np.linalg.norm(F(cn,D))<np.linalg.norm(f): break
                s/=2
            c=c+s*d if s>1e-4 else c; f=F(c,D)
            if np.linalg.norm(f)<1e-9 or s<=1e-4: break
        res.append((np.linalg.norm(f)<1e-6,np.abs(c).sum()))
    print('n=2 D=%.2f: converged %d/8, largest distance of a converged solution from the disc %.1e'%(D,sum(r[0] for r in res),max([r[1] for r in res if r[0]] or [np.nan])))
