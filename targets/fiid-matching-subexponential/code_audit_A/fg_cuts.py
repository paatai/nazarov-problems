# Curated by Paata Ivanisvili
# Hostile audit A of N196: exact max-flow check of Lemma 3 for the Fabrykowski-Gupta group (intermediate growth), generators a, t of order 3.
from graphs import *; from lemma23_cuts import *
import time
G=fabrykowski_gupta(7); o,nb=G
L,dist=ball(G,13)
print([sum(1 for v in L if dist[v]<=k) for k in range(14)])
import graphs
# r1*: direct search with larger radii
N=nb(o); d=len(N)
for r in range(1,13):
    E=edges_touching(nb,dist,r)
    a=min(maxflow(E,[y],[o],d+3) for y in N)
    m=99
    for y in N:
        for z in nb(y):
            if z==o: continue
            for b in N:
                if b==y or b==z: continue
                m=min(m,maxflow(E,[y,z],[o,b],d+3))
    print('r',r,'min cut (i)',a,' min cut (ii)',m,flush=True)
    if m>=d+1: break
