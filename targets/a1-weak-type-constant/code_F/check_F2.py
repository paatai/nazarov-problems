# Curated by Paata Ivanisvili
# Constructor F, N027. Stand-alone exact check of Theorem F2 for a certificate file (only the standard library, only rational arithmetic).
# File: Q and a list of [t_i, q_i/sqrt(Q), beta_i, G_i], where G_i is a lower bound of g(t_i,beta_i) = U(t_i,beta_i,Q) (from lowcert.cpp).
# With phi = sqrt(Q)*p and sigma = Q*s all conditions of Theorem F2 are rational: p(0) = 1, s(0) = 1/(2Q), p' = -q_i, s' = -q_i^2.
import sys, json
from fractions import Fraction as F
for fn in sys.argv[1:]:
    d=json.load(open(fn)); Q=F(d['Q']); nodes=[[F(v) for v in n] for n in d['nodes']]; t0=F(0); p=F(1); s=1/(2*Q); q0=F(0); st=[]
    for (t,q,be,G) in nodes:
        assert t>t0 and q>=q0 and q>0; p-=q*(t-t0); s-=q*q*(t-t0); assert p>0 and s>0; st.append((t,p,s,be,G)); t0,q0=t,q
    qn=s/p; assert qn>=q0; c=t0+p*p/s; qs=[n[1] for n in nodes[1:]]+[qn]
    for (t,p,s,be,G),qnext in zip(st,qs):
        assert 0<=be<=t+p/qnext          # beta_i <= c_{i+1}
        assert G>=Q*(p*p-(be-t)*s)       # g(t_i,beta_i) >= phi_i^2-(beta_i-t_i)*sigma_i
    k=10**6; print("%-22s Q = %.12g  =>  C(Q) >= %d/10^6   (%d anchors, exact)"%(fn.split('/')[-1],float(Q),(c*k).__floor__(),len(nodes)))
