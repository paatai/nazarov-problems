# Curated by Paata Ivanisvili
"""N034 paper audit 1: the function B of the own model against the certified lower bound W of the paper cww-constant (file rf2f.npz: nodes xi, values w).
Usage: python3 compare_lower.py <folder paper/cww-constant/code>"""
import sys; folder=sys.argv[1]; sys.argv=['x']
from scan import *
z=np.load(folder+'/rf2f.npz'); x=z['xi']; w=z['w']
k=(x>=1)&(x<=1.7310626); print("nodes",k.sum(),x[k][0],x[k][-1]); x=x[k]; w=w[k]
v=cs*(P(x)-Gf(x)); d=v-w
for hi in (1.4,1.7095,1.7272): q=x<=hi; print("x<=%.4f: B-W in [%.3e,%.3e]"%(hi,np.nanmin(d[q]),np.nanmax(d[q])))
