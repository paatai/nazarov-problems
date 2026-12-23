# Curated by Paata Ivanisvili
"""Independent Monte Carlo test of Theorem 1 of constructor_A.md (numerical evidence only).

Random plane wave g on the square W = [-H,H]^2, sampled as Re sum_j c_j exp(i x.xi_j) with J equidistant directions; the covariance is J_0 up to
J_J(2 sqrt2 H), which is negligible for J > 2 sqrt2 H + 40.  For each level l:
  N_ES = number of components of {g >= l} that do not meet the boundary of W, N_LS = N_ES + number of components of {g < l} that do not meet it,
  nu   = unbiased density: every counted component with bounding box w x h has the weight 1/((2H-w)(2H-h)).
Q = int_W (g^2-1).  Printed: slope b of the regression of N on Q, the prediction c = -(l/2) nu'(l) with nu' from finite differences of the unbiased
density, Var N/H^3, the prediction I l^2 nu'^2 with I = I([-1,1]^2) = 3.7856, and Var(N - bQ)/H^3.
usage: python3 mc_square.py H samples seed [mesh [novar]]   (with "novar": only the levels 0, 0.5, 1, 1.5, 2 and no finite differences)"""
import sys, time
import numpy as np
from scipy import ndimage
H, S, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); h = float(sys.argv[4]) if len(sys.argv) > 4 else 0.25
rng = np.random.default_rng(seed)
n = int(round(2*H/h))+1; t = np.linspace(-H, H, n); h = t[1]-t[0]
J = int(2*np.sqrt(2)*H)+45; th = 2*np.pi*np.arange(J)/J
A = np.exp(1j*np.outer(t, np.cos(th))).astype(np.complex64); B = np.exp(1j*np.outer(t, np.sin(th))).astype(np.complex64).T
w1 = np.full(n, h); w1[0] = w1[-1] = h/2
short = len(sys.argv) > 5
main = np.array([0.0, 0.5, 1.0, 1.5, 2.0]) if short else np.array([-1.0, 0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]); d = 0.0 if short else 0.1
lev = np.unique(np.round(np.concatenate([main, main-d, main+d]), 6)); idx = {v: i for i, v in enumerate(lev)}
four = ndimage.generate_binary_structure(2, 1); eight = np.ones((3, 3))
def comps(mask, st):
    lab, k = ndimage.label(mask, structure=st)
    if k == 0: return 0, 0.
    touch = np.zeros(k+1, bool); touch[0] = True
    for e in (lab[0], lab[-1], lab[:, 0], lab[:, -1]): touch[e] = True
    c = 0; dens = 0.
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        if touch[i]: continue
        c += 1; a = (sl[0].stop-sl[0].start)*h; b = (sl[1].stop-sl[1].start)*h; dens += 1/((2*H-a)*(2*H-b))
    return c, dens
NE, NL, DE, DL = (np.zeros((S, len(lev))) for _ in range(4)); Q = np.zeros(S); t0 = time.time()
for s in range(S):
    c = ((rng.standard_normal(J)+1j*rng.standard_normal(J))/np.sqrt(J)).astype(np.complex64)   # Re sum c_j e^{i x xi_j}: covariance (1/J) sum cos((x-y).xi_j)
    g = ((A*c[None, :])@B).real
    Q[s] = w1@(g.astype(float)**2-1)@w1
    for j, l in enumerate(lev):
        m = g >= l
        # alternate the two adjacency conventions to remove the lattice bias at saddles
        a, b = (four, eight) if s % 2 else (eight, four)
        NE[s, j], DE[s, j] = comps(m, a); k, dk = comps(~m, b); NL[s, j] = NE[s, j]+k; DL[s, j] = DE[s, j]+dk
np.savez(f'/tmp/work/n225_audit/mc_H{H:g}_s{seed}.npz', NE=NE, NL=NL, DE=DE, DL=DL, Q=Q, lev=lev)
I = 4*(np.log(1+np.sqrt(2))+(1-np.sqrt(2))/3)*8/(2*np.pi); q = Q-Q.mean()
print(f"H={H:g} mesh={h:.3f} samples={S} time={time.time()-t0:.0f}s  Var Q/(4 I H^3)={Q.var()/(4*I*H**3):.3f} (limit 1)")
for name, N, D in (('ES', NE, DE), ('LS', NL, DL)):
    print(name, "  level   nu        nu'       c=-(l/2)nu' (+-se)      slope b (+-se)       VarN/H^3   I l^2 nu'^2   Var(N-bQ)/H^3  corr")
    for l in main:
        i0, ip, im = (idx[round(x, 6)] for x in (l, l+d, l-d)); y = N[:, i0]-N[:, i0].mean(); b = (y*q).mean()/(q*q).mean(); r = y-b*q
        se = np.sqrt((q*q*r*r).mean()/S)/(q*q).mean(); dd = (D[:, ip]-D[:, im])/(2*d) if d else np.zeros(S); nup, sen = dd.mean(), dd.std()/np.sqrt(S)
        print(f"   {l:6.2f} {D[:, i0].mean():9.5f} {nup:9.5f}   {-(l/2)*nup:9.5f}+-{abs(l/2)*sen:.5f}   {b:9.5f}+-{se:.5f}   {y.var()/H**3:9.6f}  {I*l*l*nup**2:9.6f}   {(r*r).mean()/H**3:9.6f}   {(y*q).mean()/np.sqrt(max(y.var(), 1e-30)*q.var()):6.3f}")
