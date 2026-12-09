import numpy as np, time
from rev_zonoid import RevGrid, ball_measure
t=time.time()
G = RevGrid(N=120, Nphi=256, sub=1)
print("prep", time.time()-t)
A,B,m = ball_measure(G)
print("ball h(e1),h(e3):", G.h_e1_e3(A,B,m))
A2,B2,m2 = G.pi_step(A,B,m)
print("Pi ball h:", G.h_e1_e3(A2,B2,m2), "expected pi =", np.pi)
# shape check: ratio of new density to sin
dens = m2/(G.edges[1]-G.edges[0]); print("density/sin (should be const):", (dens/np.sin(G.th))[[0,10,60,110,119]])
# cylinder
A,B,m = 1.0, np.pi/2, np.zeros(G.N)
print("cyl h:", G.h_e1_e3(A,B,m))
A2,B2,m2,ab = G.normalised_step(A,B,m)
print("cyl step:", A2,B2,m2.sum(), ab)
