# Curated by Paata Ivanisvili
# Compare the lower bounds from finite trees (trees.py) with the formula of Theorem 3 (formula.py).
import sys, numpy as np
from formula import Sol
f=sys.argv[1]; Q=float(sys.argv[2]); step=int(sys.argv[3]); D=np.load(f); g,s,U=D['g'],D['s'],D['U']; S=Sol(Q)
worst=-9; gap=[]; rows=[]
n=len(g)-1; m=len(s)-1
for i in range(step,n+1,step):
    for j in range(i,n+1,step):
        for k in sorted(set([0,m//4,m//2,3*m//4,m])):
            u=S.U(g[i],g[j],s[k]); d=u-U[i,j,k]; gap.append(d); rows.append((g[i],g[j],s[k],U[i,j,k],u,d))
gap=np.array(gap)
print("Q=%g points %d: formula-tree value: min %.3e max %.3e mean %.3e"%(Q,len(gap),gap.min(),gap.max(),gap.mean()))
rows.sort(key=lambda t:t[-1]); 
for r in rows[:3]+rows[-3:]: print("a=%.3f b=%.3f s=%.3f tree %.6f formula %.6f diff %.2e"%r)
sel=[r for r in rows if abs(r[2]-Q)<1e-12]; sel=sel[::max(1,len(sel)//12)]
for r in sorted(sel): print("   a=%.3f b=%.3f s=%.3f tree %.6f formula %.6f diff %.2e"%r)
db=np.array([U[i,i,m] for i in range(n+1)]); pos=np.where(db>1e-9)[0].max(); print("largest grid b with g(b,b)>0 (tree):",g[pos],"value",db[pos]," c*=",S.cstar)
