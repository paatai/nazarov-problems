# Curated by Paata Ivanisvili
# SU(4) on R^15, independent Monte Carlo test of the second identity in (2.2) of constructor_A16.md for h=exp(-|x|^2/2) and h=exp(-|x|^2/2) tr x^3.
# For these h the sections are explicit: A_h(u,t)=(2pi)^7 exp(-t^2/2) and (2pi)^7 exp(-t^2/2)(t^3-3t) tr u^3 , tr u^3 = 3s-12s^3-12sy^2 on the slice; so
# l0(A_h(u,0)-A_h(u,tau s)) = -(2pi)^7 (51/2 tau^2+3/8 tau^4) and -(2pi)^7 (459 tau+45/2 tau^3).
import numpy as np
rng=np.random.default_rng(5); S1=[];S3=[];S2=[];S4=[]
for _ in range(40):
    n=50000; A=(rng.normal(size=(n,4,4))+1j*rng.normal(size=(n,4,4)))/2; X=A+np.conj(np.transpose(A,(0,2,1)))   # GUE with density exp(-tr x^2/2)
    e=np.linalg.eigvalsh(X)[:,::-1]; e=e-e.mean(1,keepdims=True); g=-np.diff(e,axis=1); a,b,c=g.T; D=(a+b)*(b+c)*(a+b+c); r2=(e**2).sum(1); C=(e**3).sum(1); w=(r2-21)*C
    P1=24*(a/(a+b)-c/(b+c)+(a-c)/(a+b+c)); P3=12*(a-c)/D; P2=12*(a*a+c*c+3*a*c+6*b*(a+b+c))/D; P4=3/D
    S1.append((w*P1).mean()); S3.append((w*P3).mean()); S2.append(((r2-15)*P2).mean()); S4.append(((r2-15)*P4).mean())
f=lambda s:"%.3f +- %.3f"%(np.mean(s),np.std(s)/np.sqrt(len(s))); k=np.sqrt(2)/np.sqrt(2*np.pi)
print("E r^2 (15):",r2.mean()); print("tau  :",f(S1),"expected",-459*k); print("tau^3:",f(S3),"expected",-22.5*k); print("tau^2:",f(S2),"expected",-25.5*k); print("tau^4:",f(S4),"expected",-3/8*k)
