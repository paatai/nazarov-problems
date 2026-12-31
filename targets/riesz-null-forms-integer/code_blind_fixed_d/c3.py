# Curated by Paata Ivanisvili
# (C3): for every k: sum_u beta(k,u,1/2) = beta(k,1/2,0). Then c(C) = lim_{t->oo} l(t,C) = -C sum_k (C^2-4)^k sum_u (1-u) beta(k,u,0) is odd, and b^_l(0) = 0 for even l.
from forms import *
for f in FILES:
    m,d,K,B=load(f); h=Fr(1,2); c3=[sum(b for k,u,v,b in B if k==kk and v==h)-sum(b for k,u,v,b in B if k==kk and u==h and v==0) for kk in range(K+1)]
    e1=[-sum((1-u)*b for k,u,v,b in B if k==kk and v==0) for kk in range(K+1)]
    print(os.path.basename(f),'(C3) holds:',all(x==0 for x in c3),' coefficients e_k of C(C^2-4)^k in c(C):',['%.6g'%float(x) for x in e1])
