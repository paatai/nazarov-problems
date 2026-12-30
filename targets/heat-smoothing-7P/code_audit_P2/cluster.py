# Curated by Paata Ivanisvili
# Theorem 8 on clusters of levels near 1: does the value of c tend to the Taylor bounds .3907 (m=2), .3632 (m=3)?
import warnings; warnings.filterwarnings("ignore")
import mp89, time
for S in ([1,1.3],[1,1.1],[1,1.03],[1,1.01],[1,1.15,1.3],[1,1.05,1.1]):
    t=time.time(); r=mp89.flat(S,nodes=8,rounds=5,prec=400,eps=1e-16); print(S,"c <=",round(r[0],6),"worst eigenvalue",f"{r[1]:.1e}",round(time.time()-t,1),"s",flush=True)
