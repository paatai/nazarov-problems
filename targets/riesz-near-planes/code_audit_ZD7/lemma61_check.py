# Curated by Paata Ivanisvili
# Lemma 6.1 of [D7]: P=T^2+c|G|^2, L=Delta_z+d_yy+((s-n)/y)d_y, exact derivatives for random finite measures; LP>=0 for c>=n/(n-s-1), and the sharpness of the step.
import numpy as np
rng=np.random.default_rng(1)
def LP(z,y,pts,w,s,n,c):
    # U=(1-s)^{-1} sum w rho^{1-s}; G=grad_z U, T=U_y; LP/2=T LT+|grad T|^2+c(|D^2U|^2+|grad_z T|^2), LT=-((n-s)/y^2)T
    d=z-pts; r2=y*y+(d**2).sum(1); a=w*r2**(-(s+1)/2); b=w*r2**(-(s+3)/2)
    T=y*a.sum(); G=(d*a[:,None]).sum(0)
    D2=np.eye(n)*a.sum()-(s+1)*np.einsum('i,ij,ik->jk',b,d,d)
    gT=-(s+1)*y*(d*b[:,None]).sum(0); Ty=a.sum()-(s+1)*y*y*b.sum()
    return T*(-(n-s)/y**2*T)+gT @ gT+Ty**2+c*((D2**2).sum()+gT @ gT), T, abs(np.trace(D2)-((n-s)/y*T-Ty))
for n,s in ((4,2.0),(5,2.3),(6,3.5),(8,2.0)):
    c=n/(n-s-1); m=1e9;m2=1e9;err=0
    for _ in range(20000):
        k=rng.integers(1,30); pts=rng.normal(size=(k,n))*rng.uniform(0.1,3); w=rng.exponential(size=k); z=rng.normal(size=n)*rng.uniform(0,2); y=np.exp(rng.uniform(-3,3))
        v,T,e=LP(z,y,pts,w,s,n,c); m=min(m,v/(T*T/y**2)); err=max(err,e/(T/y)); m2=min(m2,LP(z,y,pts,w,s,n,0.8*c)[0]/(T*T/y**2))
    print('n',n,'s',s,'c=%.3f'%c,'min LP/(2T^2/y^2) = %.5f'%m,' with 0.8c: %.5f'%m2,' div G identity error %.1e'%err)
