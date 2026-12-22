# Curated by Paata Ivanisvili
# Do the polynomial forms used in verify_certs3.py agree with the definitions of constructor_A3.md?  Tiny boxes against a direct evaluation of
#   V2 = Phi - theta D + theta_2 B^2,   V1 = V2 + A^2 (K_y + (K_s+theta)^2/(4(Z b^2+theta_2)))      (floating point, relative to the size of the terms)
# usage: python3 check_translation3.py ../code_A3/certs_n5.txt ...
import sys, math
import numpy as np
import verify_certs3 as W
rng = np.random.default_rng(2); f = lambda z: int(z.p)/int(z.q)
def direct(C, r, h, c, th, th2):
    b = c/h; D = 1-r/h; g = [r**a-1. for a in C.a]; gd = [a*r**a for a in C.a]; k = C.k; T = [f(C.eta)*(b-1)**2, -(f(C.m1)+f(C.m1p)*(c-1))*g[0], -(f(C.m2)+f(C.m2p)*(c-1))*(b-1)]; Ky = Ks = 0.
    for i in range(k):
        T.append(2*(b-1)*f(C.sig[i])*g[i]); Ks -= 2*b*f(C.tau[i])*gd[i]
        for j in range(k): T.append(f(C.T0[i][j])*g[i]*g[j]); Ky += f(C.T1[i][j])*gd[i]*gd[j]
    for a, ka, o in C.om: T.append(f(o)*(g[0]-f(a)*g[1]+f(ka))**2)
    for t, w in C.hat:
        if f(t) > r: T.append((C.n-1)/r*f(w)*(f(t)-r)); Ky -= f(w)
    for a, m, w in C.F: w = f(w); T.append((C.n-1)*w*r**(a-1)*D**m); Ky += w*r**(a-1)*(a*D**m-m*D**(m-1)*(1-D)); Ks += w*m*r**(a-1)*D**(m-1)*(1-D)
    r0, R0 = C.fl[2], C.fl[3]; V2 = sum(T)-th*D+th2*(R0**2/h**2-1); A2 = r**2/r0**2-1; return V2, V2+A2*(Ky+(Ks+th)**2/(4*(f(C.Z)*b*b+th2))), sum(map(abs, T))+A2*abs(Ky)+1e-6
print("# Curated by Paata Ivanisvili")
for fn in sys.argv[1:]:
    certs = W.read3(fn); e2 = e1 = 0.; cnt = z = 0
    for C in certs:
        c1, c2, r0, R0 = C.fl
        for m in range(12):
            r = rng.uniform(r0*1.001, R0*.999); H = r0*r0/r+math.sqrt((1-r0*r0/r**2)*(R0*R0-r0*r0)); h = r+(rng.random()**2 if m % 3 else 1-1e-3*rng.random())*(H-r); c = rng.uniform(c1, c2); D = 1-r/h; seg = sum(1 for t, _w in C.hat if f(t) <= r-1e-9)
            if any(abs(f(t)-r) < 1e-6 for t, _w in C.hat) or D < 1e-6: continue
            e = 1e-11; s = W.Seg3(C, seg); B = (r-e, r+e, D-e, D+e, c-e, c+e); vt, ze = s.choose(s.data(B[0], B[1]), .5*(B[2]+B[3]), .5*(B[4]+B[5]))
            if m % 4 == 0: ze = float(rng.random()); s.choose = lambda dat, D, c, v=(vt, ze): v      # arbitrary theta_2 as well
            v2, v1, _s = s.bound(*B); b = c/h; d2, d1, size = direct(C, r, h, c, 2*b*vt, f(C.Z)*b*b*ze); e2 = max(e2, abs(float(v2)-d2)/size); e1 = max(e1, abs(float(v1)/(c*c)-d1)/size); cnt += 1; z += ze > 0
    print("n=%d, %d points (%d with theta_2 > 0): largest relative difference V2: %.1e, V1: %.1e" % (certs[0].n, cnt, z, e2, e1))
