# Curated by Paata Ivanisvili
# n017 B3, Theorem B8 for n=2, R_1: the planar measures of the audit of part B (random multiscale sets, Cantor type, thin slab, common points), now with tests on 1_R(alpha+beta x1) ONLY.
# rho = N^2/(T^2+T*^2) over a finite family of squares (tests underestimated, rho overestimated), at start and after hill climbing over the masses.
import sys, os, numpy as np
sys.path.insert(0,sys.argv[1]); import check_plane as cp
cp.EXPO=[(0,0),(1,0)]; cp.rng=np.random.default_rng(11); rng=cp.rng
for mode in ('uniform','cantor','slab','common points'):
    for K in (24,48):
        best=None
        for rep in range(3):
            P=cp.cascade(K,7,'cantor' if mode=='common points' else mode); Q=P[rng.permutation(K)].copy() if mode=='common points' else cp.cascade(K,7,mode)
            S=cp.squares(P,Q,260); w=cp.nn(P)**2; sg=cp.nn(Q)**2; e=cp.evaluate(P,Q,sg,w,S); r0=r=e[0]/e[1]
            for it in range(260 if K<30 else 150):
                h=1.0 if it%2 else .4; w1=w*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); s1=sg*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); e1=cp.evaluate(P,Q,s1,w1,S)
                if e1[0]/e1[1]>r: w,sg,e,r=w1,s1,e1,e1[0]/e1[1]
            if best is None or r>best[1]: best=(r0,r)
        print('  %-14s K=%3d: rho = %.2f -> %.2f'%(mode,K,best[0],best[1]),flush=True)
