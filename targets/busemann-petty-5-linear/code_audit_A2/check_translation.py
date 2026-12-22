# Curated by Paata Ivanisvili
# Do the polynomial forms used in verify_certs.py / verify_certs3.py agree with the definitions of the text?  Tiny boxes against a direct evaluation of
#   V2 = Phi - theta D + theta_2 B^2,   V1 = V2 + A^2 (K_y + (K_s+theta)^2/(4(Z b^2+theta_2)))      (floating point, relative to the size of the terms)
import sys, math
import numpy as np
import verify_certs as V, verify_certs3 as W
rng = np.random.default_rng(2); f = lambda z: int(z.p)/int(z.q)
def direct(C, r, h, c, th, th2, F):
    b = c/h; D = 1-r/h; g = [r**a-1. for a in C.a]; gd = [a*r**a for a in C.a]; k = C.k; T = [f(C.eta)*(b-1)**2, -(f(C.m1)+f(C.m1p)*(c-1))*g[0], -(f(C.m2)+f(C.m2p)*(c-1))*(b-1)]; Ky = Ks = 0.
    for i in range(k):
        T.append(2*(b-1)*f(C.sig[i])*g[i]); Ks -= 2*b*f(C.tau[i])*gd[i]
        for j in range(k): T.append(f(C.T0[i][j])*g[i]*g[j]); Ky += f(C.T1[i][j])*gd[i]*gd[j]
    for a, ka, o in C.om: T.append(f(o)*(g[0]-f(a)*g[1]+f(ka))**2)
    for t, w in C.hat:
        if f(t) > r: T.append((C.n-1)/r*f(w)*(f(t)-r)); Ky -= f(w)
    for a, m, w in F: w = f(w); T.append((C.n-1)*w*r**(a-1)*D**m); Ky += w*r**(a-1)*(a*D**m-m*D**(m-1)*(1-D)); Ks += w*m*r**(a-1)*D**(m-1)*(1-D)
    r0, R0 = C.fl[2], C.fl[3]; Z = f(C.Z); V2 = sum(T)-th*D+th2*(R0**2/h**2-1); A2 = r**2/r0**2-1; return V2, V2+A2*(Ky+(Ks+th)**2/(4*(Z*b*b+th2))), sum(map(abs, T))+A2*abs(Ky)+1e-6
print("# Curated by Paata Ivanisvili")
for fn in sys.argv[1:]:
    head = [l for l in open(fn) if l[0].isdigit()][0].split(); new = len(head) == 6; certs = (W.read3 if new else V.read)(fn); e2 = e1 = 0.; cnt = z = 0
    for C in certs:
        c1, c2, r0, R0 = C.fl
        for _ in range(12):
            r = rng.uniform(r0*1.001, R0*.999); H = r0*r0/r+math.sqrt((1-r0*r0/r**2)*(R0*R0-r0*r0)); h = r+rng.random()**2*(H-r); c = rng.uniform(c1, c2); D = 1-r/h; seg = sum(1 for t, _w in C.hat if f(t) <= r-1e-9)
            if any(abs(f(t)-r) < 1e-6 for t, _w in C.hat) or D < 1e-6: continue
            e = 1e-11
            if new:
                s = W.Seg3(C, seg); B = (r-e, r+e, D-e, D+e, c-e, c+e); dat = s.data(B[0], B[1]); vt, ze = s.choose(dat, .5*(B[2]+B[3]), .5*(B[4]+B[5])); v2, v1, _s = s.bound(*B); cc = c*c
            else:
                s = V.Seg(C, seg); x = 1-D; ze = 0.; v2, v1, _s = s.bound(r-e, r+e, x-e, x+e, c-e, c+e); cc = 1.
                T, dd, m, kap, Ky, A2, xm = s.data(r-e, r+e); b0 = c*x/m; best = None
                for v in (kap+s.Z*b0*D/A2, kap+math.sqrt(max(0., -Ky*s.Z)), kap, 0.):
                    v = max(v, 0.); u = -2*b0*v*D+max(0., A2*(Ky+(v-kap)**2/s.Z))
                    if best is None or u < best[0]: best = (u, v)
                vt = best[1]
            b = c/h; d2, d1, size = direct(C, r, h, c, 2*b*vt, f(C.Z)*b*b*ze, C.F if new else []); e2 = max(e2, abs(float(v2)-d2)/size); e1 = max(e1, abs(float(v1)/cc-d1)/size); cnt += 1; z += ze > 0
    print("n=%d (%s type), %d points (%d with theta_2 > 0): largest relative difference V2: %.1e, V1: %.1e" % (certs[0].n, "A3" if new else "A2", cnt, z, e2, e1))
