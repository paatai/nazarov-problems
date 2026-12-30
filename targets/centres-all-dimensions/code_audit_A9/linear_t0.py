# Curated by Paata Ivanisvili
# A9, Remark 9.5.1: value of the linear method (Lemma 6.1) at t=0, c=1; needs gen_T6.py and libver.so of n121_T67_BO2_audit_code. Output: n=7: 1.15802, 1.15835, 1.15841; n=1000: 1.20628, 1.20663, 1.20669 (three grids)
import sys; sys.path.insert(0,'/tmp/w'); import numpy as np, gen_T6 as G
def fine(fa):
    G.AN=G.u(np.concatenate([np.linspace(0,.7,34*fa),np.linspace(.7,1.4,45*fa),1.4*(20/1.4)**(np.arange(1,36*fa+1)/(36*fa))])); G.BN=G.u(np.concatenate([np.linspace(0,1.5,72*fa),1.5*(20/1.5)**(np.arange(1,44*fa+1)/(44*fa))]))
    G.AL,G.BE=G.AN/1024,G.BN/1024; G.NA,G.NB=len(G.AN),len(G.BN); G.KV=G.NA+G.NB-1; G.ALLN=np.concatenate([-G.BE[:0:-1],G.AL]); G.IDX=np.concatenate([np.arange(G.NA+G.NB-2,G.NA-1,-1),np.arange(G.NA)]); G.D_,G.A_,G.B_=G.Jmat()
for fa in (1,2,3):
    fine(fa)
    for n in (7,1000): f,C,v=G.lp(n,1.0,0.0); print('nodes x%d, n=%d: linear method at t=0, c=1: %.5f'%(fa,n,v),flush=True)
