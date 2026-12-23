"""Evidence only.  Smooth non-symmetric bodies, origin = centroid + shift (any interior point): check Lemma 1, Lemma 2, (5), Lemma 3, (6), (I), (II)."""
import numpy as np
from scipy.optimize import brentq
N=720; ph=np.arange(N)*2*np.pi/N; dp=2*np.pi/N
def body(c3,c4,c5,s3):
    h=lambda p:1+c3*np.cos(3*p)+s3*np.sin(3*p)+c4*np.cos(4*p+.4)+c5*np.cos(5*p+1)+.1*np.cos(2*p)
    h1=lambda p:-3*c3*np.sin(3*p)+3*s3*np.cos(3*p)-4*c4*np.sin(4*p+.4)-5*c5*np.sin(5*p+1)-.2*np.sin(2*p)
    R=lambda p:1-8*c3*np.cos(3*p)-8*s3*np.sin(3*p)-15*c4*np.cos(4*p+.4)-24*c5*np.cos(5*p+1)-.3*np.cos(2*p)
    return h,h1,R
def run(par,shift=(0,0),Ds=(0.05,0.2,0.4,0.5,0.7,0.9)):
    h0,h10,R0=body(*par); assert R0(ph).min()>0
    e=np.c_[np.cos(ph),np.sin(ph)]; ep=np.c_[-np.sin(ph),np.cos(ph)]
    X=h0(ph)[:,None]*e+h10(ph)[:,None]*ep; w0=h0(ph)*R0(ph)*dp; A0=.5*w0.sum()
    c=(X*w0[:,None]).sum(0)/(3*A0)
    c=c+np.array(shift); X=X-c; h=(X*e).sum(1); R=R0(ph); dv=h*R*dp; Pi=dv.sum(); k=1/(h**3*R); Pio=(k*dv).sum(); kap=Pio/Pi
    # fine boundary for chords
    Nf=N*40; pf=np.arange(Nf)*2*np.pi/Nf
    Y=h0(pf)[:,None]*np.c_[np.cos(pf),np.sin(pf)]+h10(pf)[:,None]*np.c_[-np.sin(pf),np.cos(pf)]-c
    K=Pi/2; EA=np.pi/np.sqrt(kap)
    A=lambda f:(f*dv).sum()/Pi; Ao=lambda f:(f*k*dv).sum()/Pio
    prof=[]
    for i in range(N):
        n=ep[i]/h[i]; m=Y[:,0]*n[1]-Y[:,1]*n[0]; s=X[i,0]*Y[:,1]-X[i,1]*Y[:,0]
        i0=i*40; m=np.roll(m,-i0); s=np.roll(s,-i0); j=np.argmin(m)
        prof.append((m[:j+1],s[:j+1],np.r_[m[j:],m[0]],np.r_[s[j:],s[0]]))
    def ends(i,r):
        mq,sq,mp,sp=prof[i]; return np.interp(-r,-mq,sq),np.interp(r,mp,sp)
    for m in (0.,.3,.8):
        E=np.array([ends(i,m) for i in range(N)]); print("  L1 m=%.1f: %.6f %.6f vs %.6f"%(m,Ao(E[:,0]**2),Ao(E[:,1]**2),(1-m*m)/kap))
    for D in Ds:
        d=D*K; r=np.zeros(N);Mom=np.zeros(N);sq=np.zeros(N);sp=np.zeros(N)
        for i in range(N):
            lo=min(prof[i][0]); u=(1-np.cos(np.linspace(0,np.pi,1601)))/2; g=1-(1-lo)*u
            Q=np.array([np.interp(-g,-prof[i][0],prof[i][1]),np.interp(g,prof[i][2],prof[i][3])]); w=Q[0]-Q[1]
            a=np.r_[0,np.cumsum((w[1:]+w[:-1])/2*(g[:-1]-g[1:]))]; mo=np.r_[0,np.cumsum((w[1:]*g[1:]+w[:-1]*g[:-1])/2*(g[:-1]-g[1:]))]
            r[i]=np.interp(d,a,g); Mom[i]=np.interp(d,a,mo); sq[i],sp[i]=ends(i,r[i])
        w=sq-sp; rp=k*(sq+sp)/2
        th=lambda dd:brentq(lambda t:t-np.sin(t)*np.cos(t)-dd*np.sqrt(kap),1e-9,np.pi/2)
        Ms=lambda dd:2*np.sin(th(dd))**3/(3*np.sqrt(kap))
        dm=min(d,K-d,EA/2-1e-12); d2=min(d,EA/2-1e-12); M=A(Mom); cc=.25*12**(2/3)*kap**(1/3)
        print("  D=%.2f L2 %.6f=1 | (5) %.6f=%.6f | L3 %.2e<=%.2e | (6) %.5f>=%.5f | I: %.6f>=%.6f | II: %.6f<=%.6f"%(D,A(r*r)+A(k*w*w)/4-A(rp**2/k),M,A(k*w**3)/12,A(r*r)-A(r)**2,A(rp**2/k),A(r)**2,1-cc*M**(2/3),M,Ms(dm),Ao(Mom),Ms(d2)))
for par,sh in (((.03,.02,.01,.02),(0,0)),((.08,0,0,0),(0,0)),((0,.04,0,0),(0,0)),((.03,.02,.01,.02),(.35,.2)),((.08,0,0,0),(.6,-.1))):
    print(par,"shift",sh); run(par,sh)
