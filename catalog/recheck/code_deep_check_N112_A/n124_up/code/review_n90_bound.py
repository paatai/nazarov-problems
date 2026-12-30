# Curated by Paata Ivanisvili
"""Independent (floating point) re-evaluation of the residual estimates of the joint matrix system for 90<=n<=123: every call of its function prove.bound is repeated with own code,
and the stored multipliers are tested (smallest eigenvalue relative to the largest).
usage: python3 review_n90_bound.py DIR n1 n2 ...      DIR = folder code/ of that system (its certificates are in DIR/../cert)"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import prove as P
fl = P.fl; old = P.bound; dev = []; neg = []
def mine(m, unit, duals, obj):
    v = {k: 0. for k in m.var}; beta = 0.
    for k, c in obj.items():
        if k == 1: beta += fl(c)
        else: v[k] += fl(c)
    for z in duals:
        M = m.blocks[z[0]][1]; R = len(M); Y = np.zeros((R, R)); Y[np.triu_indices(R)] = np.array(z[1:], float)*unit; Y = Y+np.triu(Y, 1).T
        s = np.array([2.0**(-round(np.log2(np.sqrt(max([1e-300]+[abs(fl(c))*(1. if k == 1 else fl(m.var[k])) for k, c in M[r][r].items()]))))) for r in range(R)])
        w, U = np.linalg.eigh(Y); neg.append(w[0]/max(w[-1], 1e-300)); Y = ((U*np.clip(w, 0, None)) @ U.T)*np.outer(s, s)
        for i in range(R):
            for j in range(R):
                for k, c in M[min(i, j)][max(i, j)].items():
                    if k == 1: beta += Y[i, j]*fl(c)
                    else: v[k] += Y[i, j]*fl(c)
    return beta+sum(abs(c)*fl(m.var[k]) for k, c in v.items())
def bound(m, unit, duals, obj):
    a = old(m, unit, duals, obj); dev.append(abs(fl(a)-mine(m, unit, duals, obj))); return a
P.bound = bound
for n in map(int, sys.argv[2:]): P.check(n)
print('calls %d, largest difference between the two evaluations %.2g, most negative eigenvalue of a stored multiplier / largest %.2g' % (len(dev), max(dev), min(neg)))
