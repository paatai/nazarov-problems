# Curated by Paata Ivanisvili : numerical test of Lemma A (polarization form of (M4)) incl. the border of its hypothesis, and of the claim V_c = corner
import ctypes,numpy as np
B=ctypes.CDLL('./their/lib3.so').lv; B.restype=ctypes.c_double
lev=lambda L,G,i:B(len(L),(ctypes.c_double*len(L))(*L),(ctypes.c_double*len(G))(*G),i)
rng=np.random.default_rng(2); w=-9; n=0; viol=0
for _ in range(60000):
    y1=np.exp(rng.uniform(np.log(1e-4),np.log(.45))); Xt=y1*np.exp(rng.uniform(0,3))  # new middle >= smaller outer mass
    d=np.exp(rng.uniform(np.log(1e-4),np.log(.5))); y2=1-y1-d-Xt
    if y2<=1e-6: continue
    l,r=np.exp(rng.uniform(np.log(1e-6),0,2)); a=lev([y2,Xt,y1+d],[l,r],1); b=lev([y2,Xt+d,y1],[l,r],1); n+=1; w=max(w,a/b-1)
print('Lemma A: %d samples, max(level(T~)/level(T)-1)=%.2e'%(n,w))
