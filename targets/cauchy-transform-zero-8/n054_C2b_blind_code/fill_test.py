# Curated by Paata Ivanisvili
import numpy as np
R=1.0; a=0.12*np.exp(0.7j)
rho=lambda n:R*(1-2.0**(-n-1)); gap=R/4
def chi(r):
    s=np.clip((r-(rho(0)+gap/4))/(gap/2),0,1)
    return 1-(6*s**5-15*s**4+10*s**3)
def dchi(r):
    s=np.clip((r-(rho(0)+gap/4))/(gap/2),0,1)
    return -(30*s**4-60*s**3+30*s**2)/(gap/2)
E0=lambda z:-0.5*np.log(1-a*a/z**2)
om=lambda z:E0(z)*dchi(np.abs(z))*z/np.abs(z)/2   # dbar chi = chi'(r) z/(2|z|)
out=1.0*np.exp(1j*np.linspace(0,2*np.pi,400)); inn=0.4*out
rng=np.random.default_rng(1)
for h in (0.04,0.02,0.01,0.005):
    g=np.arange(-1,1,h)+h/2; X,Y=np.meshgrid(g,g); Q=(X+1j*Y).ravel()
    r=np.abs(Q); Q=Q[(r>rho(0))&(r<rho(1))]
    # means of om over the squares by a 4x4 rule
    q=(np.arange(4)+0.5)/4*h-h/2; d=sum(om(Q+x+1j*y) for x in q for y in q)/16*h*h/np.pi
    c=Q+(h/10)*np.sqrt(rng.uniform(size=Q.size))*np.exp(2j*np.pi*rng.uniform(size=Q.size)); A=c+2*d
    L=lambda z:sum(0.5*(np.log(1-cc/z)-np.log(1-aa/z)) if abs(z[0])>0.9 else 0.5*np.log((z-cc)/(z-aa)) for cc,aa in zip(c,A))
    print(f"h={h}: before: max|log G| on |z|=R = {np.max(np.abs(E0(out))):.2e}; after: {np.max(np.abs(E0(out)+L(out))):.2e}; change on |z|=0.4: {np.max(np.abs(L(inn))):.2e}; slits {Q.size}, total length {2*np.sum(np.abs(d)):.3f}")
