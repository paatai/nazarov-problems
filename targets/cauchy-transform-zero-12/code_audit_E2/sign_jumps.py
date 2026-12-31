# Curated by Paata Ivanisvili
# Audit of constructor_A_ends: why Theorem E2 needs "eps constant on V_+" (hypothesis added in the 19:44 version).
# F = sig m/z, sig = -1 on the discs D_k = B(r_k,rho_k), r_k = 16^-k, rho_k = r_k^(3/2)/4, sig = 1 elsewhere.  nu = m del_0 + sum_k nu_k, nu_k = (m/(pi i)) dz/z on the circle (counterclockwise).
# Surface = cylinder with the isolated ends 0, oo, q = z, EMB = {z}, p = p' = 0, so (ii), (iii), (v) are true.  But C_r(nu)(0) has no limit: (i) is false.
import numpy as np
m=1.+.3j; K=9; t=2*np.pi*(np.arange(20000)+.5)/20000; r=16.**-np.arange(1,K+1); rho=r**1.5/4
W=[];dn=[]
for a,b in zip(r,rho):
    z=a+b*np.exp(1j*t); W.append(z); dn.append((m/(1j*np.pi))*1j*b*np.exp(1j*t)*(2*np.pi/len(t))/z)
W=np.array(W);dn=np.array(dn)
print('||nu_k|| =',np.round(abs(dn).sum(1),6),' sum =',round(abs(dn).sum(),5),'; nu_k(C) max =','%.0e'%abs(dn.sum(1)).max())
C=lambda R:-(np.where(abs(W)>R,dn/W,0)).sum()
print('C_r(nu)(0), r between the discs:',' '.join('%.0e'%abs(C(a*4)) for a in r)); print('C_r(nu)(0), r = r_k:',' '.join('%.2f'%abs(C(a)) for a in r),'; predicted 2|m|rho_k/(pi r_k^2):',' '.join('%.2f'%x for x in 2*abs(m)*rho/np.pi/r**2))
F=lambda w:m/w+(dn/(w-W)).sum(); e=[]
for k in (0,3,6):
    for u in np.exp(1j*np.array([.4,2.1,4.7])):
        i_,o_=r[k]+rho[k]*u*(1-5e-3),r[k]+rho[k]*u*(1+5e-3); e+=[abs(F(i_)*i_/m+1),abs(F(o_)*o_/m-1)]
print('F = -m/z inside, m/z outside of the discs, max relative error: %.0e (so C(nu) = 0 on the circles)'%max(e))
