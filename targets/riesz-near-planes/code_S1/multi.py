# Curated by Paata Ivanisvili
# can the enemy satisfy V(0,t_j)=0 (trace at the centre 0 and several scales t_j) together with the maximum condition? M orthogonal planes, F(counts) on +-orthant
import sys, numpy as np, time
from count2 import *
s=int(sys.argv[1]); edges=[float(v) for v in sys.argv[2].split(',')]+[np.inf]; ts=[float(v) for v in sys.argv[3].split(',')]; fr=float(sys.argv[4])
S0=Setup(s,edges,nq=6); tot=S0.e0.sum(); e=tot*fr; Ss=[S0 if abs(t-1)<1e-12 else Setup(s,[ed/np.sqrt(t) for ed in edges],nq=6) for t in ts]
# V(t) in the normalization Theta(0,1)=1: own -(1/e)F'QF, cross (1-2e)/e^2 F'CF with the weight of scale t (scale invariant)
Hs=[-S.Q/e+(1-2*e)*S.C/e**2 for S in Ss]
Aeq=np.array([S0.e0/e,S0.dt/e]); beq=np.array([1.0,0.0]); Aub=S0.Lt/e; n=len(S0.e0); J=len(ts)
def V(F): return np.array([F @ H @ F for H in Hs])
rng=np.random.default_rng(0); best=None
for st in range(int(sys.argv[5])):
    g=rng.standard_normal(n)*S0.e0; r=linprog(g/np.abs(g).max(),A_ub=Aub,b_ub=np.ones(len(Aub)),A_eq=Aeq,b_eq=beq,bounds=(0,1),method='highs'); F=r.x; tr=0.5; v=V(F)
    for it in range(60):
        G=np.array([2*H @ F for H in Hs])
        # variables F' , slack s_j : |v_j+G_j(F'-F)|<=s_j ; trust region |F'-F|<=tr
        c=np.r_[np.zeros(n),np.ones(J)]
        A1=np.block([[G,-np.eye(J)],[-G,-np.eye(J)]]); b1=np.r_[-v+G @ F,v-G @ F]
        A=np.block([[A1],[np.c_[Aub,np.zeros((len(Aub),J))]]]); b=np.r_[b1,np.ones(len(Aub))]
        bd=[(max(0,f-tr),min(1,f+tr)) for f in F]+[(0,None)]*J
        r=linprog(c,A_ub=A,b_ub=b,A_eq=np.c_[Aeq,np.zeros((2,J))],b_eq=beq,bounds=bd,method='highs')
        if r.status!=0: break
        F2=r.x[:n]; v2=V(F2)
        if np.abs(v2).sum()<np.abs(v).sum()-1e-9: F,v=F2,v2; tr=min(1,tr*1.5)
        else: tr*=0.4
        if np.abs(v).sum()<1e-7 or tr<1e-6: break
    if best is None or np.abs(v).sum()<np.abs(best[0]).sum(): best=(v,F); print('s=%d start %d sum|V|=%.2e V='%(s,st,np.abs(v).sum()),np.round(v,5),'rho at t: ',np.round([ (S.e0 @ F)/e for S in Ss],4),flush=True)
    if np.abs(v).sum()<1e-6: break
