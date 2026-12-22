"""Independent plausibility tests of Theorems 1.1 and 1.2.
(a) linearisation at the disc (cap half-angle a), h=1+eps cos(k phi):
    flotation:  m_k(a)=sin(ka)/(k sin a)-cos a ;   buoyancy: n_k(a)=1-k^2-3(cos ka-cos a sin ka/(k sin a))/sin^2 a.
    Rigidity needs m_k!=0 (k even, k>=4) and n_k!=0 (k>=3); k=2 gives 0 (ellipses).
(b) nonlinear: symmetric bodies with vanishing 2nd harmonic of h (position in SL(2)); defect = osc(t/h)/|a| for flotation,
    osc(h_B/h)/|a| for buoyancy, minimised over random coefficient vectors of fixed size."""
import numpy as np
a=np.linspace(1e-3,np.pi/2-1e-3,4000)
m=lambda k:np.sin(k*a)/(k*np.sin(a))-np.cos(a)
b=np.linspace(1e-2,np.pi-1e-2,8000)
n=lambda k:1-k*k-3*(np.cos(k*b)-np.cos(b)*np.sin(k*b)/(k*np.sin(b)))/np.sin(b)**2
print('flotation, k=2: max|m|=%.1e;'%np.abs(m(2)).max(),'k even 4..40: sign changes in (0,pi/2):',[int((np.diff(np.sign(m(k)))!=0).sum()) for k in range(4,41,2)])
print('flotation, k odd 3..15: sign changes (asymmetric solutions exist):',[int((np.diff(np.sign(m(k)))!=0).sum()) for k in range(3,16,2)])
print('buoyancy, k=2: max|n|=%.1e;'%np.abs(n(2)).max(),'k=3..40: sign changes in (0,pi):',[int((np.diff(np.sign(n(k)))!=0).sum()) for k in range(3,41)])
rng=np.random.default_rng(2); N=1440
ph=np.linspace(0,2*np.pi,N,endpoint=False)
E=np.stack([np.cos(ph),np.sin(ph)],1); E1=np.stack([-np.sin(ph),np.cos(ph)],1)
def body(c,ks):
    h=np.ones(N);h1=np.zeros(N);r=np.ones(N)
    for (x,y),k in zip(c,ks):
        h+=x*np.cos(k*ph)+y*np.sin(k*ph); h1+=k*(-x*np.sin(k*ph)+y*np.cos(k*ph)); r+=(1-k*k)*(x*np.cos(k*ph)+y*np.sin(k*ph))
    return h,h[:,None]*E+h1[:,None]*E1,r
def caps(X,D):
    """for every direction: level t of the cap of area D|K| and integral of <x,e> over it (polygon, prefix sums, bisection)"""
    x,y=X[:,0],X[:,1]; A=.5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y); T=[];H=[]
    for j in range(0,N,24):
        e=E[j];e1=E1[j]; s=X@e;u=X@e1
        def cap(t):
            pos=s>t; i0=np.where(pos&~np.roll(pos,1))[0][0]; idx=(i0+np.arange(pos.sum()))%N; p=(i0-1)%N;q=(idx[-1]+1)%N
            lam=(t-s[p])/(s[i0]-s[p]); mu=(t-s[idx[-1]])/(s[q]-s[idx[-1]])
            S=np.concatenate([[t],s[idx],[t]]);U=np.concatenate([[u[p]+lam*(u[i0]-u[p])],u[idx],[u[idx[-1]]+mu*(u[q]-u[idx[-1]])]])
            cr=S*np.roll(U,-1)-np.roll(S,-1)*U; return .5*cr.sum(),((S+np.roll(S,-1))*cr).sum()/6
        lo,hi=s.min()+1e-9,s.max()-1e-9
        for _ in range(45):
            c=(lo+hi)/2
            if cap(c)[0]>D*A: lo=c
            else: hi=c
        T.append(lo);H.append(cap(lo)[1]/(D*A))
    return np.array(T),np.array(H)
sub=np.arange(0,N,24)
for D in (.05,.2,.35,.45):
    f=[];g=[]
    for _ in range(60):
        c=rng.normal(size=(3,2))/np.array([15,35,63])[:,None]; 
        h,X,r=body(c,(4,6,8)); sc=min(1,.9/max(1e-9,(1-r).max())); c=c*sc*rng.uniform(.3,1); h,X,r=body(c,(4,6,8)); assert r.min()>0
        T,H=caps(X,D); no=np.ptp(h)
        f.append(np.ptp(T/h[sub])/no); g.append(np.ptp(H/h[sub])/no)
    print('D=%.2f symmetric bodies, 2nd harmonic 0: min osc(t/h)/osc(h)=%.3f, min osc(h_B/h)/osc(h)=%.3f'%(D,min(f),min(g)))
