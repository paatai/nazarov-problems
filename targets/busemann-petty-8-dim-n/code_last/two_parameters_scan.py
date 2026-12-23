# Curated by Paata Ivanisvili
# n = 7: points (g,N) with lamh in [1,1.3], T in [0,0.15], all other means free (floating point, grid only)
from p8_two_parameters import *
n=7; G=Geo(n); fk=FK(n); t0=time.time(); w=1e-6
for g in (1.,.98,1.02,.95,1.01,.92,.88):
    row=[]
    for N in (1.0005,1.01,1.03,1.06,1.1,1.2):
        if time.time()-t0>105: break
        q=Ext2(G,(g-w/2,g+w/2),(N-w/2,N+w/2),(1.,1.3),(0.,.15),x0=1.7,NG=16,NA=14,fk=fk); r=q.solve(mar=1e-5,tl=7.,iters=200); row.append('N=%.3f: %s'%(N,'closed %.0e'%q.val if r>0 else 'not closed'))
    if row: print('g',g,'; '.join(row),flush=True)
