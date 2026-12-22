# Curated by Paata Ivanisvili
# Uniformity in the degree, tested on exact planar solutions (floating point, illustration).  phi'(z)=(1-1/z^2)^{b/pi} maps the upper half-plane onto a Lipschitz graph
# domain that is a half-plane at large scales and the sector of opening pi-2b (slopes tan b) at small scales.  u=Im z^k (k=degree at large scales).
# Lemma 4: N_u(0,.) does not cross mu_k=(2k+3)log2 if tan(b)(1+mu_k)<=c_1.  True threshold: 2k/(1-2b/pi)=2k+1, i.e. b=pi/(2(2k+1)), so tan(b)*mu_k -> (pi/2)log 2=1.09.
import numpy as np
L2=np.log(2)
def supN(k,b,nt=60001,nth=240):
    t=np.linspace(-9,6,nt); dt=t[1]-t[0]; x,w=np.polynomial.legendre.leggauss(nth); th=(x+1)*np.pi/2; w=w*np.pi/2
    r=np.geomspace(np.exp(-4.5),np.exp(3.5),161); H=np.zeros((2,len(r)))
    for a,wa in zip(th,w):
        z=np.exp(t+1j*a); q=1-1/z**2; q=np.abs(q)*np.exp(1j*np.angle(q)); d=np.exp(b/np.pi*(np.log(np.abs(q))+1j*np.angle(q)))      # Im(1-1/z^2)>0 in the upper half-plane
        g=d*z; F=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2)*dt])+g[0]/(1-2*b/np.pi)                                          # phi, starting from the sector asymptotics
        R=np.log(np.abs(F)); lam=2*k+2; s=np.abs(d)**2                                                                             # int_{-inf}^t e^{lam s}s(t)dt, scaled by e^{-lam t}
        e=np.exp(-lam*dt); inc=(s[1:]+e*s[:-1])*dt/2*(lam*dt/2/np.tanh(lam*dt/2))/(lam*dt/2/np.tanh(lam*dt/2)); c=np.empty(nt); c[0]=s[0]/(lam-4*b/np.pi)
        wt=(1-e)/lam/((1+e)/2)
        for i in range(1,nt): c[i]=e*c[i-1]+wt*(s[i]+e*s[i-1])/2
        lc=np.log(c)+lam*t
        for m,f in enumerate((1,2)): H[m]+=wa*np.sin(k*a)**2*np.exp(np.interp(np.log(f*r),R,lc)-lam*np.log(r))
    return r,np.log(H[1]/H[0])
for k in (1,4,16,48):
    mu=(2*k+3)*L2
    for q in (.5,.9,1.1):
        b=q*np.pi/(2*(2*k+1)); r,N=supN(k,b,nt=20001,nth=max(80,4*k)); lim=(2*k/(1-2*b/np.pi)+2)*L2
        print('k=%2d  b/b_crit=%.1f  tan(b)*mu_k=%.3f : N at large scales - mu_k = %+.4f (exact %+.4f), sup N - mu_k = %+.4f (limit at 0: %+.4f)  crossing: %s'%(k,q,np.tan(b)*mu,N[-1]-mu,-L2,N.max()-mu,lim-mu,N.max()>mu))
