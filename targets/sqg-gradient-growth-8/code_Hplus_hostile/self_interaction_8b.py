# Curated by Paata Ivanisvili
# Section 8 (b): self-interaction of the deficit with the weight phi = phi'(y) theta omega.
# Claim: S := int int d d' phi G_x  <=  (1/2) int d phi (-U_2+J) + C (LL^2/L1) a^{1/2} int d phi,
# and the net effect b int d phi U_2 + b S has no positive part except (b/2) int d phi (U_2+J) + commutator.
# Discrete version: cells of size s on Q_{R1}, R1 = 1; the principal value on the same cell is 0 by oddness.
import numpy as np
rng = np.random.default_rng(3)
s = 1/48
c = (np.arange(48)+0.5)*s
X, Y = [a.ravel() for a in np.meshgrid(c, c, indexing="ij")]
keep = np.hypot(X, Y) < 1
X, Y = X[keep], Y[keep]
def dN(a, b):
    r3 = (a*a+b*b)**1.5
    with np.errstate(divide="ignore", invalid="ignore"):
        v = -a/(2*np.pi*r3)
    v[r3 < 1e-18] = 0
    return v
x, y, xp, yp = X[:, None], Y[:, None], X[None, :], Y[None, :]
A = dN(x-xp, y-yp); Bm = dN(x+xp, y-yp); Cm = dN(x-xp, y+yp); D = dN(x+xp, y+yp)
Gx = A-Bm-Cm+D; GXp = -A-Bm+Cm+D
w = s*s
U2 = -(Gx.sum(1))*w; J = (GXp.sum(1))*w                     # J = int G_{x'} dz'
LL, L1 = 5.0, 0.12                                          # model values of log(1/kappa) and L_1
dphi = np.where(Y >= L1/4, 2*Y, 0.5*L1*np.exp(-(L1/4-Y)*LL**2/L1))
th = np.exp(-(np.maximum(X-0.15, 0)+np.maximum(Y-0.15, 0))*8.0)
phi = dphi*th*(np.hypot(X, Y) < 0.5)
R = np.hypot(x-xp, y-yp); np.fill_diagonal(R, np.inf)
worst_id = 0; worst_c = 0; worst_net = -np.inf
for k in range(400):
    kind = k % 5
    if kind == 0: d = rng.random(X.size)*(rng.random(X.size) < 10**rng.uniform(-2, 0))
    elif kind == 1: d = (X < 10**rng.uniform(-1.7, -.5)).astype(float)
    elif kind == 2: d = (Y < 10**rng.uniform(-1.7, -.5)).astype(float)
    elif kind == 3: q = rng.random(2)*.5; d = (np.hypot(X-q[0], Y-q[1]) < rng.uniform(.03, .3)).astype(float)
    else: d = np.clip(1-np.minimum(X, Y)/10**rng.uniform(-1.5, 0), 0, 1)
    if d.sum() == 0 or (d*phi).sum() == 0: continue
    S = (d*phi) @ (Gx @ d)*w*w
    main = 0.5*(d*phi) @ (-U2+J)*w
    comm = 0.5*np.einsum("i,j,ij->", d, d, (phi[None, :]-phi[:, None])*GXp)*w*w
    pos = 0.5*(d*phi) @ ((Gx+GXp) @ d)*w*w
    worst_id = max(worst_id, abs(S-pos-comm)/max(abs(S), 1e-9))
    assert pos <= main+1e-12
    a = d.sum()*w
    worst_c = max(worst_c, comm/((LL**2/L1)*np.sqrt(a)*(d*phi).sum()*w))
print("identity S = positive part + commutator, relative error:", worst_id)
print("positive part <= (1/2) int d phi (-U2+J): true in all cases")
print("largest commutator/( (LL^2/L1) a^{1/2} int d phi ):", worst_c)
print("max of (U2+J)/y over |z|<1/8 (text: O(1/R1)):", ((U2+J)/Y)[np.hypot(X, Y) < 1/8].max())
