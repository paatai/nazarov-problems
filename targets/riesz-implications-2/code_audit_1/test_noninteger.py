# Curated by Paata Ivanisvili
# Hostile audit no. 1 of N058: the same quantities for s=1.5, d=2 (Cantor measures, a 3x3 grid Cantor measure, area measure),
# to see that A-averages, S_nu and the Wolff energy grow together when s is not an integer.
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from test_square_functions import run,show,cantor,K2
s=1.5
c4=np.array([[0,0],[1,0],[0,1],[1,1.]])
for n in range(1,6):
    r=4**(-1/s); show(f"4-corner Cantor s=1.5, n={n}",run(cantor(n,r,c4),np.ones(4**n)/4**n,s,r**n,8,Kfun=K2))
c9=np.array([[i/2,j/2] for i in range(3) for j in range(3)])
for n in range(1,4):
    r=9**(-1/s); show(f"3x3 grid Cantor s=1.5, n={n}",run(cantor(n,r,c9),np.ones(9**n)/9**n,s,r**n,8,Kfun=K2))
M=32; g=(np.arange(M)+.5)/M; G=np.array([(a,b) for a in g for b in g])
show("unit square (area), s=1.5",run(G,np.ones(M*M)/M**2,s,3/M,8,Kfun=K2))
