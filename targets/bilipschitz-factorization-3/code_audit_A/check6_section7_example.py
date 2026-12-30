# Curated by Paata Ivanisvili
# Audit of N082 (constructor A), Section 7.1: H=P[d_i-d_{-i}], Psi=P[d_1-d_{-1}], S_H=|H|+(1-|z|)|grad H|.
import numpy as np
def h1(z): return -(2j/np.pi)*z/(1+z*z)
def dh1(z): return -(2j/np.pi)*(1-z*z)/(1+z*z)**2
def p1(z): return (2/np.pi)*z/(1-z*z)
def dp1(z): return (2/np.pi)*(1+z*z)/(1-z*z)**2
# check of the closed forms against Poisson kernels
P=lambda z,w:(1-abs(z)**2)/(2*np.pi*abs(z-w)**2); z=0.3+0.4j
print('closed forms:',abs(h1(z).real-(P(z,1j)-P(z,-1j))),abs(p1(z).real-(P(z,1)-P(z,-1))))
print('S_H(0) S_Psi(0) =',abs(dh1(0))*abs(dp1(0)))
for s in (1e-1,1e-2,1e-3,1e-4,1e-5):
    u=np.concatenate([[0],np.geomspace(s*1e-3,np.pi/4,20000)]); I=0
    for c in (0,np.pi/2,np.pi,3*np.pi/2):
        for sg in (1,-1):
            t=c+sg*u; z=(1-s)*np.exp(1j*t); g=(abs(h1(z).real)+s*abs(dh1(z)))*(abs(p1(z).real)+s*abs(dp1(z)))/s*(1-s)
            I+=np.sum((g[1:]+g[:-1])/2*np.diff(u))
    print('s=%.0e integral=%.4e  integral/(s log(1/s))=%.3f'%(s,I,I/(s*np.log(1/s))))
