# Curated by Paata Ivanisvili
"""Check 1 of PLANAR_LOWER.md (evidence only): the parallelograms +-A0, +-V with perimeter 2 pi that belong to S(rho0), and min a - L56."""
import math
PI = math.pi; MU = 0.56; MS = math.sqrt(PI*PI/4-1)
T = [tuple(map(float, l.split()[:2])) for l in open(__file__.rsplit('/', 1)[0]+'/../code_Q2/lower_target_56.txt') if l[0] != '#']
L = lambda x: next(p+(q-p)*(x-a)/(b-a) for (a, p), (b, q) in zip(T, T[1:]) if a <= x <= b)
def beta(nu):
    b = math.sqrt(max(1.0, PI*PI/4-nu*nu)); t = PI/2*(1-1/b); x, y = 0.0, PI/2
    for _ in range(60):
        m = (x+y)/2
        if m-math.sin(m) > t: y = m
        else: x = m
    return b*math.cos(x)
def rad(C, th):                                     # radius of the parallelogram in the direction th
    u = (math.sin(th), math.cos(th))
    for (a, b) in zip(C, C[1:]+[(-C[0][0], -C[0][1])]):
        for sg in (1, -1):
            v = (sg*u[0], sg*u[1]); c1 = a[1]*v[0]-a[0]*v[1]; c2 = v[1]*b[0]-v[0]*b[1]
            if c1 >= -1e-13 and c2 >= -1e-13: return (a[1]*b[0]-a[0]*b[1])/((b[0]-a[0])*v[1]-(b[1]-a[1])*v[0])
    return float('nan')
def ok(r0, V):
    C = [(0, r0), V]
    for a, b in ((C[0], V), (V, (0, -r0))):
        if (a[1]*b[0]-a[0]*b[1])/math.hypot(b[0]-a[0], b[1]-a[1]) < MU-1e-12: return False
        for k in range(60):
            t = k/60; p = (a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])); nu = math.hypot(*p)
            if nu > MS+1e-9: return False
            if nu >= 1:
                q = rad(C, math.atan2(p[0], p[1])+PI/2)
                if q < beta(min(nu, MS))-1e-9 or q > math.sqrt(max(1.0, PI*PI/4-nu*nu))+1e-9: return False
    return True
best = (9,)
for i in range(1000, 1212, 2):
    r0 = i/1000; b = math.sqrt(PI*PI/4-r0*r0); m = None
    for k in range(4001):                          # V on the ellipse with foci +-A0 and the sum of distances pi
        s = PI/2*k/4000*0.95; V = (b*math.sqrt(1-(2*s/PI)**2), s); a = 2*r0*math.log(V[0]/(2*r0))
        if (m is None or a < m[0]) and ok(r0, V): m = (a, V)
    if m:
        d = m[0]-L(r0); best = min(best, (d, r0, m))
        if i % 20 == 0 or 1130 <= i <= 1150 and i % 4 == 0: print('%.3f  a = %.5f  a-L56 = %+.4f  V = (%.4f, %.4f)' % (r0, m[0], d, *m[1]))
print('smallest a - L56 over the parallelograms: %+.4f at rho0 = %.3f' % best[:2])
