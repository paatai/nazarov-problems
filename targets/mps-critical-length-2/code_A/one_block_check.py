# Curated by Paata Ivanisvili
# Sanity check of one block g(tau) = D(P tau + eta) Dir_L(tau) on (0,1): L^1 norm, L^2 norm in the middle, mean coefficient.
import numpy as np
def block(L, n, a, pts_per_osc=16):
    P = L + 1 - a; eta = a/2
    Nmax = 4*(n-1)*P + L
    M = int(pts_per_osc*Nmax)
    tau = (np.arange(M)+0.5)/M
    y = P*tau + eta
    s = np.sin(np.pi*y); s = np.where(np.abs(s)<1e-14, 1e-14, s)
    D = np.abs(np.sin(np.pi*n*y)/s)**4/n**3
    Dir = np.abs(np.sin(np.pi*L*tau)/np.sin(np.pi*tau))
    g = D*Dir
    mid = (tau>0.1)&(tau<0.9)
    return g.mean(), g[mid].sum()/M, np.sqrt((g[mid]**2).sum()/M), np.sqrt((g**2).mean())
print("  L    n    a     ||g||_1   mid L1   mid L2/sqrt(n)   L2/sqrt(nL)   [sum|coef|/(nL) = 1]")
for L in (32,128,512):
    for a,n in ((0.5,8),(0.5,16),(0.2,40),(0.1,80),(0.1,20),(1e-9,40)):
        r = block(L,n,a)
        print(f"{L:4d} {n:4d} {a:6.2g}  {r[0]:8.4f} {r[1]:8.4f} {r[2]/np.sqrt(n):10.4f} {r[3]/np.sqrt(n*L):12.4f}")
