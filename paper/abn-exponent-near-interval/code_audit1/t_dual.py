# Curated by Paata Ivanisvili
# Lemma 6.4: exponent Theta on the path Gamma_2, Gamma_3, Gamma_4 and Gamma_1 for T_n = K + N (b_S=b_T=mu=0),
# compared with u_K(z)+2 e_+ y.  All differences to u_K(z) are computed without cancellation.
import numpy as np
from martin import Martin
def v_of(m,b1,b2):
    out=np.zeros(len(b1))
    for i in range(m.N):
        if m.a[i]>.4 or m.b[i]<-.4:
            s=abs(m.X[i])-.5; bp=2*np.arcsinh(np.sqrt(s)); w=m.U[i]*m.W[i]/np.sqrt(s*(1+s)); sg=1 if m.a[i]>.4 else -1
            for t in (bp,-bp):
                den=2*np.sinh((b2[:,None]-t)/2)**2+(2*np.sin(b1/2)**2 if sg>0 else 2*np.cos(b1/2)**2)[:,None]
                out+=((np.sin(b1)[:,None]/den)*w).sum(axis=1)/(2*np.pi)
    return out
worst=0; worst_else=-1e9
for Lam in (20,60,200,600):
  for eps in (.1,.3):
    A=16/eps
    for r in (1e-7,1e-9,1e-11,1e-13):
        rho=1/(4*Lam*np.sqrt(r))
        if A/(2*rho)>.8: continue
        for frac in (1e-3,.1,.5):
            M=r*frac; E=[(-.5,.5),(.5+.1*r*(1-frac),.5+.1*r*(1-frac)+.7*M),(.5+r-.3*M-1e-3*r,.5+r-1e-3*r)]; 
            m=Martin(E,100)
            ep=sum(2/np.pi*(m.U[i]*m.W[i]/np.sqrt((m.X[i]-.5)*(m.X[i]+.5))).sum() for i in range(1,m.N))
            for ca in (eps,.5,.9,1.0):
              for sgn in (1,-1):
                al=sgn*np.arccos(ca); iz=rho*np.exp(-1j*al); y=iz.real; Rr=iz*np.sqrt(1+.25/iz**2); b0=np.arcsin(.5/Rr)
                sl=b0.real*2*rho/np.cos(al/2)
                s=np.unique(np.concatenate([np.linspace(-sl*(1-1e-7),A,4001),np.linspace(-eps/4,eps/4,4001),np.sign(np.linspace(-1,1,401))*np.logspace(-9,-1,401)*eps]))
                s=s[s>-sl]; d2=s/(2*rho)*np.exp(1j*al/2); b=b0+d2
                D2=-(2*Rr*np.sin(d2/2)**2).real+v_of(m,b.real,b.imag)
                be=np.linspace(b[-1].imag,0,1500); b3=b[-1].real+1j*be; D3=-(2*Rr*np.sin((b3-b0)/2)**2).real+v_of(m,b3.real,b3.imag)
                b4=np.linspace(b[-1].real,np.pi*(1-1e-9),3000); D4=-(2*Rr*np.sin((b4-b0)/2)**2).real+v_of(m,b4,0*b4)
                q=D2[np.abs(s)<=eps/4].max()/(2*ep*y); worst=max(worst,q)
                el=max(D2[np.abs(s)>eps/4].max(),D3.max(),D4.max()); 
                # Gamma_1 : real points 1/2+sig, u_{T_n} <= (2M)^(1/2) replaced by its true maximum
                sigm=max(r,.5*(np.cosh((b0-sl/(2*rho)*np.exp(1j*al/2)).imag)-1)); D1=y*(1+2*sigm)+max(U.max() for U in m.U[1:])-Rr.real
                worst_else=max(worst_else,el*rho)
                if ca in (eps,1.0) and sgn==1 and frac==.5 and r in (1e-9,1e-13): print(f"Lam={Lam} eps={eps} r={r:.0e} rho={rho:.0f} cos={ca}: main {q:.5f}; elsewhere*rho {el*rho:.4f}; Gamma_1*rho {D1*rho:.4f}")
print("largest quotient on the main part",worst,"; largest value elsewhere (times rho)",worst_else)
