# Curated by Paata Ivanisvili
"""Type A near a stop that is not deep (Lambda x_c = Yc large), linear model, h = e^{zeta z}; V from the right for all r."""
import numpy as np
from typeB_model import curve
rng=np.random.default_rng(3)
def run(xc,lp,kappa,zeta,n=400001):
    rr=np.linspace(-12,8,200001); X,d,x,al,cR=curve(rr,xc,lp,kappa); J=(zeta*d).real-rr; P=J.max(); k=np.where(J>P-45)[0]
    r=np.linspace(rr[k[0]]-.01,rr[min(k[-1]+1,len(rr)-1)],n); X,d,x,al,cR=curve(r,xc,lp,kappa); J=(zeta*d).real-r; y=zeta*X
    E=np.exp(J-P)/x*np.exp(1j*(zeta*d).imag); g=y*E; rho=r-np.log(x); dr=r[1]-r[0]; er=np.exp(-(rho-rho[-1])); S=er*g
    inc=.5*dr*(S[1:]+S[:-1]); W=-np.concatenate([np.cumsum(inc[::-1])[::-1],[0]])/er
    q=np.trapezoid((np.conj(W)*g).imag+np.abs(W)**2*al,dx=dr); de=np.abs(E)**2*np.abs(y)**2/np.abs(y-2)**2*(y.imag+al); M=np.trapezoid(de,dx=dr)
    nn=J>P-8; return q,M,np.sign(y.imag[nn]).min(),np.sign(y.imag[nn]).max(),r[J.argmax()]
bad=0;tot=0
for Yc in (3,10,30,100,1000):
    worst=0;mx=0
    for tr in range(60):
        lp=rng.choice([0,0.1,1,3.]); kappa=rng.choice([-1,1]); th=rng.uniform(0.1,np.pi/2-0.1)*kappa; zeta=np.exp(1j*th)
        q,M,s1,s2,rs=run(float(Yc),lp,kappa,zeta); tot+=1; ok=q*kappa>0; bad+=not ok; worst=max(worst,abs(q/M-1)); mx+=s1<s2
    print(f"Lambda x_c={Yc:5d}: worst |Q/Main-1|={worst:.4f}, sets with mixed sign of Im y: {mx}")
print("tests",tot,"sign violations (sign must be sign b = kappa)",bad)
