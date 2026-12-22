# Curated by Paata Ivanisvili
# Floating-point sanity check (not used in the proof) of the vertex model of Section 3:
#   uhat(xi) = -|xi|^2/2 + (1/2-eps) Re (1+xi^d)^(2/d),  m_d(xi) = |xi|^2 - Re (1+xi^d)^(2/d).
import numpy as np
eps=0.05
def P(xi,d): return np.exp((2/d)*np.log(1+xi**d))      # principal branch
for d in range(2,13):
    # values on both sides of the cuts (d>=3)
    mu=min(1,1-np.cos(2*np.pi/d)) if d>=3 else None
    s=np.concatenate([np.linspace(1.0001,3,4000),np.linspace(3,60,2000)])
    if d>=3:
        z=s*np.exp(1j*np.pi/d)
        mc=min(np.min(np.abs(z)**2-P(z*np.exp(1j*t),d).real) for t in (1e-9,-1e-9))
    # sublevel set {m_d < mu/2}: distance to the cuts
    x=np.linspace(-6,6,1201); X,Y=np.meshgrid(x,x); Z=X+1j*Y
    M=np.abs(Z)**2-P(Z,d).real
    if d>=3:
        S=M<mu/2; ang=np.abs((np.angle(Z)*d/(2*np.pi)+0.5)%1-0.5)*2*np.pi/d   # angle to the nearest ray
        near=S&(np.abs(Z)>=1)
        print(d,'min m_d on cuts %.4f >= mu_d %.4f'%(mc,mu),'| max angle to nearest ray in {m_d<mu/2,|xi|>=1}: %.3f < pi/d = %.3f'%(ang[near].max(),np.pi/d),end=' ')
    # on the ray: radial derivative and second derivatives
    t=np.linspace(1e-3,40,200000); q=(1+t**d)**(2/d)
    du=-t+(0.5-eps)*np.gradient(q,t); d2=np.gradient(np.gradient(q,t),t)[5:-5]
    print('| max(uhat_t+2 eps t) %.2e <= 0, min q\'\' %.3f >= 0'%(np.max((du+2*eps*t)[5:-5]),d2.min()))
