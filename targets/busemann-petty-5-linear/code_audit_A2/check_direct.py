# Curated by Paata Ivanisvili
# Direct floating-point test of part (ii) from the definitions of the text: the exact supremum of
#   Psi = Phi + K_y y + K_s s - Z b^2 z   over all (y,z,s) with s >= D, s^2 <= y z, 0 <= y <= A^2
# at random points (rho,h,c), rho in [r,R], h in [rho,H(rho)], c in [c1,c2], including the boundary and both sides of the nodes.  No theta is used here.
# For given y and s the best z is s^2/y, for given y the best s is max(D, K_s y/(2 Z b^2)); y is scanned.
import sys, math
import numpy as np
src = open('verify_certs.py').read().replace('if __name__ == "__main__": main()', ''); exec(src)
rng = np.random.default_rng(5); f = lambda z: int(z.p)/int(z.q)
def supPsi(C, rho, h, c, left):
    """left = True: at a node rho = t_j the hat j counts as active (value for rho -> t_j from below)"""
    k = C.k; b = c/h; D = 1-rho/h; r = f(C.r); A2 = np.maximum(rho**2/r**2-1, 0); g = [rho**a-1. for a in C.a]; gd = [a*rho**a for a in C.a]
    Phi = f(C.eta)*(b-1)**2-(f(C.m1)+f(C.m1p)*(c-1))*g[0]-(f(C.m2)+f(C.m2p)*(c-1))*(b-1); Ky = 0*rho; Ks = 0*rho
    for i in range(k):
        Phi = Phi+2*(b-1)*f(C.sig[i])*g[i]; Ks = Ks-2*b*f(C.tau[i])*gd[i]
        for j in range(k): Phi = Phi+f(C.T0[i][j])*g[i]*g[j]; Ky = Ky+f(C.T1[i][j])*gd[i]*gd[j]
    for a, ka, o in C.om: Phi = Phi+f(o)*(g[0]-f(a)*g[1]+f(ka))**2
    for t, w in C.hat: t, w = f(t), f(w); Phi = Phi+(C.n-1)/rho*w*np.maximum(t-rho, 0); Ky = Ky-w*((rho <= t) if left else (rho < t))
    zb = f(C.Z)*b*b; best = np.where(D <= 0, Phi, -np.inf)                # y = 0 forces s = 0, possible only if D = 0
    for u in np.concatenate([np.geomspace(1e-9, 1, 70), np.linspace(.02, 1, 60)]):
        y = np.maximum(u*A2, 1e-300); s = np.maximum(D, Ks*y/(2*zb)); best = np.maximum(best, np.where((D <= 0) | (A2 > 0), Phi+Ky*y+Ks*s-zb*s*s/y, -np.inf))
    return best, (rho-1)**2+(b-1)**2+(c-1)**2
print("# Curated by Paata Ivanisvili")
for fn in sys.argv[1:]:
    top = -9.; near = -9.; N = 6000; pts = 0; certs = read(fn)
    for C in certs:
        r, R, c1, c2 = C.fl[2], C.fl[3], C.fl[0], C.fl[1]; rho = rng.uniform(r, R, N); T = np.array([f(t) for t, _ in C.hat if r < f(t) < R])
        rho[:200] = r; rho[200:400] = R; rho[400:1400] = rng.choice(T, 1000) if len(T) else rho[400:1400]
        if C.near: rho[2000:4000] = 1+10**rng.uniform(-5, -1.3, 2000)*rng.choice([-1, 1], 2000)
        H = r*r/rho+np.sqrt(np.maximum((1-r*r/rho**2)*(R*R-r*r), 0)); x = rng.random(N)**2; x[rng.random(N) < .2] = 0; x[rng.random(N) < .1] = 1
        if C.near: x[2000:4000] *= 10**rng.uniform(-5, 0, 2000)
        h = rho+x*np.maximum(H-rho, 0); c = rng.uniform(c1, c2, N); c[::7] = c1; c[1::7] = c2
        if C.near: c[2000:4000] = 1+(c2-1)*10**rng.uniform(-4, 0, 2000); c[2000:2300] = 1
        for left in (True, False):
            v, dq = supPsi(C, rho, h, c, left); pts += N
            if C.near: near = max(near, np.max(v/np.maximum(dq, 1e-14)))
            else: top = max(top, v.max())
    print("n=%d: %d certificates, %d points: largest sup Psi for the certificates with c1 > 1: %.2e; near the ball largest sup Psi/((rho-1)^2+(b-1)^2+(c-1)^2): %.2e" % (certs[0].n, len(certs), pts, top, near))
