# Curated by Paata Ivanisvili
# scaling T -> lam T of the worst cases of poltest.py: does the violation grow like T or stay bounded?
import math, sys
from flint import ctx
from hp import solve
from poltest import pol
C=[([(-4.206,-2.859),(-1.376,0.827),(1.965,2.394),(3.942,4.206)],[(-2.215,-0.82),(-0.817,0.615),(0.798,2.215)],-3.442),
   ([(-1.453,-0.663),(-0.594,0.855),(0.864,1.453)],[(-1.965,-0.97),(0.037,0.924),(1.018,1.965)],-0.711),
   ([(-2.207,-2.101),(-2.059,-1.442),(-0.587,0.086),(0.775,2.207)],[(-1.9,-1.466),(-0.67,1.211),(1.387,1.9)],-0.12)]
k=int(sys.argv[1]); S,G,c=C[k]; S2=pol(S,c); T=sum(r-l for l,r in S)*sum(r-l for l,r in G)
for lam in (.5,1,1.5,2,3,4,6):
    ctx.prec=int(200+3*lam*T); G2=[(l*lam,r*lam) for l,r in G]; a=solve(S,G2)[0]; b=solve(S2,G2)[0]; print('case',k,'T %.1f'%(lam*T),'L %.3f Lpol %.3f diff %.3f'%(a,b,b-a),flush=True)
