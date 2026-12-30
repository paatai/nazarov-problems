# Curated by Paata Ivanisvili
# Sign and constant in Lemma 9 and (9') of constructor_B.md: u = U o h, U = Re W harmonic, h = z + eps V (V a smooth bump field).
# (i)  I1 = int (Lap u) psi + 4 Re int mu f_u psi_z  must be O(eps^2);
# (ii) with g = Re(h_z - 1): Re int h_zbar Theta_zz = (1/4) int Re(h_z-1) Lap Theta exactly.
import numpy as np
n=1200; L=1.0; x=np.linspace(-L,L,n,endpoint=False)+L/n; X,Y=np.meshgrid(x,x,indexing='ij'); z=X+1j*Y; dA=(2*L/n)**2
def bump(c,R):          # smooth bump b=(1-|z-c|^2/R^2)^8 with derivatives b_z, b_zz, b_zzbar
    w=z-c; s=np.clip(1-abs(w)**2/R**2,0,None); k=8
    b=s**k; bz=-k*s**(k-1)*np.conj(w)/R**2; bzz=k*(k-1)*s**(k-2)*np.conj(w)**2/R**4
    bzzb=k*(k-1)*s**(k-2)*abs(w)**2/R**4-k*s**(k-1)/R**2
    return b,bz,bzz,bzzb
psi,psz,_,pszzb=bump(0.05+0.02j,0.7)
Th,Tz,Tzz,Tzzb=bump(-0.03+0.06j,0.75)
v1,v1z,_,_=bump(0.1-0.05j,0.85); v2,v2z,_,_=bump(-0.08+0.1j,0.8)
co=(0.7-0.4j)
V=co*z*v1+1j*np.conj(z)**2*v2
Vz=co*(v1+z*v1z)+1j*np.conj(z)**2*v2z
Vzb=co*z*np.conj(v1z)+1j*(2*np.conj(z)*v2+np.conj(z)**2*np.conj(v2z))
W=lambda w:(1.2+0.3j)*w+0.8j*w**2+0.5*w**3; Wp=lambda w:(1.2+0.3j)+1.6j*w+1.5*w**2
for eps in(0.08,0.04,0.02,0.01):
    h=z+eps*V; hz=1+eps*Vz; hzb=eps*Vzb; mu=hzb/hz
    u=W(h).real; fu=Wp(h)*hz+np.conj(Wp(h)*hzb)
    A=(u*4*pszzb).sum().real*dA            # int u Lap psi = int Lap u psi
    B=4*(mu*fu*psz).sum().real*dA
    C=(hzb*Tzz).sum().real*dA; D=0.25*((hz-1).real*4*Tzzb.real).sum()*dA
    print(f'eps={eps}: int Lap u psi={A:.6e}  -4Re int mu f psi_z={-B:.6e}  sum/eps^2={(A+B)/eps**2:.4f}   (ii) {C:.8e} {D:.8e}')
