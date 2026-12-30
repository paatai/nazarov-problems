# Curated by Paata Ivanisvili
# Section 6 as an optimisation problem: largest D with (2.1), (2.2), (6.1), Prop. 8 and Hmax = ell + D + Lam (all constants C0). Compare with a^7 kap L.
# Also: the same without the coupling through Gam (weight 1/Lam) to see where the term kap*L comes from.
import numpy as np
def feasible(D,L,kap,a,C0,ell):
    D,L,kap,a=map(np.longdouble,(D,L,kap,a))   # range 1e4932, no overflow
    b=1+ell; Lam=2*L; H=ell+D+Lam
    for g in np.concatenate([[0.0],np.logspace(np.longdouble(-3),3*np.log10(L)+30,3000)]):
        E=C0*Lam*kap*(np.log(2+Lam*kap+H)+np.log(1+g)); Q=C0*b*(E+(E*kap*H)**.5+(E*g)**.5)
        if D>b*Q-g: continue
        a1=np.log(2+L+H+Q+g); V=3*L+C0*(kap*a1*(kap*H+b*Q+g))**.5
        if D<=C0*(a**3+b)*V+2*L+C0: return True
    return False
for C0 in [1.0,3.0]:
    for ell in [0.0,30.0]:
        for lab,kf in [("kap=L",lambda L:L),("kap=log L",lambda L:np.log(L))]:
            row=[]
            for e in [4,16,32,64,128]:
                L=np.longdouble(10)**e; kap=kf(L); a=30*np.log(L); lo,hi=np.longdouble(1),1e6*C0**6*(1+ell)**4*a**7*kap*L
                if feasible(hi,L,kap,a,C0,ell): row.append("NOT BOUNDED"); continue
                for _ in range(45):
                    mid=(lo*hi)**.5
                    if feasible(mid,L,kap,a,C0,ell): lo=mid
                    else: hi=mid
                row.append("%.2e"%(lo/(a**7*kap*L)))
            print("C0=%.0f ell=%4.0f %-9s max D/(a^7 kap L) for L=1e4,1e16,1e32,1e64,1e128: "%(C0,ell,lab)+" ".join(row),flush=True)
