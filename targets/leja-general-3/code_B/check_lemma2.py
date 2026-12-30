# Curated by Paata Ivanisvili
# check of Lemma 2 (direction of the inequality): K = finite grid on the T, true Leja sequence (tau = 1) on K; compare M_N - M_{j+1} - sum_{j<i<N} log|x_j-x_i| with the total cost of the strategy
import numpy as np
from strategy_graph3 import generator
from strategy_test import total_cost
segs=[(-1,0),(0,1),(0,-1j)]; V=[0,-1,1,-1j]
for m in (16,32):
    mid,E,Q,neg,s,d=generator(segs,V,m,0.08,5.,5.); n=len(mid); LD=np.log(np.abs(mid[:,None]-mid[None,:])+np.eye(n))
    for start in (0,n//2,n-1):
        x=[start]; u=LD[:,start].copy(); u[start]=-np.inf; M=[0.0,u.max()]
        N=n-2
        for k in range(1,N+1):
            j=int(np.argmax(u)); x.append(j); u=u+LD[:,j]; u[j]=-np.inf
            if k<N: M.append(u.max())
        # M[k] = log max |w_k| on K ; nodes x_0..x_N
        viol=[]; ratio=[]
        for j in range(0,N-2,max(1,N//12)):
            left=M[N]-M[j+1]-sum(LD[x[j],x[i]] for i in range(j+1,N)); tot,pos,P=total_cost(mid,Q,x[j],x[j+1:N+1]); viol.append(tot-left); ratio.append((left,tot,pos))
        print('m=%d start=%d N=%d: min over j of (total cost - left side) = %.4f ; max left side %.2f ; max positive cost %.2f ; log(1/delta)=%.2f'%(m,start,N,min(viol),max(r[0] for r in ratio),max(r[2] for r in ratio),np.log(m)),flush=True)
