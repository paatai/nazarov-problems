import numpy as np
from skel import *
N=7; seed=99; it=15
rng=np.random.default_rng([seed,it]); A=random_config(N,rng)
x=np.array([0.45199,-0.695799,-0.558183]); x/=np.linalg.norm(x)
print('dist to zeros', np.sort(np.linalg.norm(A-x,axis=1)))
# index count: total index of X over the sphere minus small disks around zeros; compute winding of X
# around many small circles on a fine grid is costly; instead compute sum over grid cells of the
# winding of X in a chart (sends a far point to infinity)
c=np.array([0.0,0,1.0])
Qr=rot_to_north(c)
# use a chart where infinity is a regular point: check field at north pole
print('field at north', np.linalg.norm(field(np.array([0,0,1.0]),A,1.0)))
a=to_plane(A)
def dV(z):
    return np.sum(1/(z-a)) - N*np.conj(z)/(1+abs(z)**2)
# winding of conj(dV) (= gradient direction) along big circle |z|=Rbig counts all zeros of gradient inside minus poles
def wind(center, rad, n=20000):
    th=np.linspace(0,2*np.pi,n+1)
    z=center+rad*np.exp(1j*th)
    w=np.array([np.conj(dV(t)) for t in z])
    ang=np.unwrap(np.angle(w))
    return (ang[-1]-ang[0])/(2*np.pi)
print('winding big circle', wind(0,1e3))
# count critical points: grid search of the winding on small squares
