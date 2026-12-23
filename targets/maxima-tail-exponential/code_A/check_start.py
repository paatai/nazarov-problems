# Curated by Paata Ivanisvili
# Floating-point check (evidence only) of the start function Psi, of the neck and of the crest near a junction.
# usage: python3 check_start.py
import numpy as np
AL,D0,NU=0.95,0.3,0.1; E=NU/(2*AL*D0)
def theta(w): return -AL*((w-1-E)**2-E*E)+NU*np.log((1.3-w)/D0)            # w complex, not on [1.3,oo)
def retheta(u,v): return -AL*((u-1-E)**2-v*v-E*E)+NU/2*np.log(((1.3-u)**2+v*v)/D0**2)
print('E=%.6f theta(0)=%.5f'%(E,theta(0+0j).real))
v=np.linspace(0,50,500001)
print('sup_v Re theta(iv)-0.98 v^2 = %.5f'%np.max(retheta(0,v)-0.98*v*v))
u=np.linspace(1.3001,6,400001); print('right bump: max %.5f'%retheta(u,0*u).max(),' sup_{w>=2} theta/w^2 = %.4f'%np.max(retheta(u[u>=2],0)/u[u>=2]**2))
U,V=np.meshgrid(np.linspace(-6,8,1401),np.linspace(-8,8,1601)); Z=retheta(U,V)-V*V
i=np.unravel_index(np.nanargmax(Z),Z.shape); print('sup of Re theta - v^2 in the plane %.4f at u=%.2f v=%.2f'%(Z[i],U[i],V[i]))
print('sup of Re theta - v^2 + 0.03 (v^2+min(u,0)^2) = %.4f'%np.nanmax(Z+0.03*(V*V+np.minimum(U,0)**2)))
uu=np.linspace(0.001,7,7000); 
for sl in (1/20,1/4): 
    vv=np.minimum(sl*uu,.5); T=np.max([retheta(1+uu,t*vv) for t in np.linspace(0,1,21)],axis=0)
    print('wedge slope %.3f: sup of Re theta/min(0.8u^2,0.07) = %.4f (must be <= -1); for u>=1 sup Re theta/(1+u)^2 = %.4f'%(sl,np.max(T/np.minimum(.8*uu**2,.07)),np.max((T/(1+uu)**2)[uu>=1])))
y=np.linspace(-.5,.5,101); t=np.linspace(0,30,3001); 
print('strip |y|<=X/2: sup of y^2-t^2+Re theta(y-it)+0.01t^2 = %.4f'%max(np.max(a*a-t*t+retheta(a,-t)+0.01*t*t) for a in y))
