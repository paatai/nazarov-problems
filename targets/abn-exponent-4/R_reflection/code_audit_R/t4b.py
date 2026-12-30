# Curated by Paata Ivanisvili
# Hostile audit of n131_R: fixed pairs, two (three) intervals of different lengths, up to 1-lambda = 1e-40.
import math
from abn_hp import delta
from search import ref, scaled
pairs=[("S=[0,1]u[1.1,1.4], Sigma=[0,.6]u[.8,1.2]",[(0,1),(1.1,1.4)],[(0,.6),(.8,1.2)]),
("S=[0,1]u[1.02,1.5], Sigma=[0,.6]u[.62,1.02]",[(0,1),(1.02,1.5)],[(0,.6),(.62,1.02)]),
("S=[0,1]u[1.005,1.5], Sigma=[0,.5]u[.505,1.005]",[(0,1),(1.005,1.5)],[(0,.5),(.505,1.005)]),
("S=[-1/3,-.02]u[0,1]u[1.02,4/3], Sigma=[0,.3]u[.32,.7]u[.72,1.04]",[(-1/3,-.02),(0,1),(1.02,4/3)],[(0,.3),(.32,.7),(.72,1.04)]),
("S=[-.3,-.1]u[0,1]u[1.1,1.3], Sigma=[0,.1]u[.5,.9]u[2,2.5]",[(-.3,-.1),(0,1),(1.1,1.3)],[(0,.1),(.5,.9),(2,2.5)]),
("S=[0,1]u[1.25,1.5], Sigma=[0,1]u[3,3.5]",[(0,1),(1.25,1.5)],[(0,1),(3,3.5)])]
for nm,S,G in pairs:
    row=[];prev=None
    for T in (8.,16.,30.5,45.,60.,75.):
        v=delta(S,scaled(S,G,T))[0]; r=ref(T); rate="" if prev is None else f" rate {(v-prev[1])/(math.pi*(T-prev[0])):.4f} (intervals {(r-prev[2])/(math.pi*(T-prev[0])):.4f})"
        row.append(f"T={T:g}: Phi-Phi_int={v-r:.3f}, 1-lambda=1e{-v/math.log(10):.1f}{rate}"); prev=(T,v,r)
    print(nm+"\n   "+"\n   ".join(row),flush=True)
