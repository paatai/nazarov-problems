# Curated by Paata Ivanisvili
# Certificate for PLANE_1.md, Part A (planar convex bodies, centroid against circumcentre relative to the mean width): Parts 0, 1, 2, 5.
# Parts 3 and 4 are in cert_N121_centroid_boxes.cpp (boxes in three variables). About 11 s of processor time.
# Ball arithmetic (python-flint). A comparison of balls is True only if it is certain. Floating point only gives starting values.
import sys
from flint import arb, acb, ctx
ctx.prec = 80
h_, th, e38 = arb(1)/2, arb(1)/3, arb(3)/8
def I(a, b): return arb(a).union(arb(b))
class J:                                    # 2-jet (value, first, second derivative) in one variable
    __slots__ = ('v', 'd', 'e')
    def __init__(s, v, d=0, e=0): s.v, s.d, s.e = v, d, e
    def __add__(s, o): return J(s.v+o.v, s.d+o.d, s.e+o.e) if isinstance(o, J) else J(s.v+o, s.d, s.e)
    __radd__ = __add__
    def __neg__(s): return J(-s.v, -s.d, -s.e)
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, J): return J(s.v*o, s.d*o, s.e*o)
        return J(s.v*o.v, s.d*o.v+s.v*o.d, s.e*o.v+2*s.d*o.d+s.v*o.e)
    __rmul__ = __mul__
    def comp(s, a, b, c): return J(a, b*s.d, c*s.d*s.d+b*s.e)
    def sqrt(s, an=False): r = s.v.sqrt(analytic=True) if an else s.v.sqrt(); return s.comp(r, 1/(2*r), -1/(4*r*s.v))
    def acos(s): r = (1-s.v*s.v).sqrt(); return s.comp(s.v.acos(), -1/r, -s.v/(r*r*r))
def seg(y): return (y.acos()-y*(1-y*y).sqrt())*h_          # int_y^1 sqrt(1-t^2) dt
def mom(y): r = (1-y*y).sqrt(); return r*r*r*th            # int_y^1 t sqrt(1-t^2) dt
def Bd(s, G, t, g0, N=48, exact=False):                     # dual bound of one side, start height s < G, top height 1
    x0 = (1-s*s).sqrt(); a = G-s; y1 = s+a*(3*h_); q = a*h_
    y2 = G+t+((G+t)*(G+t)-G*G+q*q+2*g0).sqrt(); w = y2-y1
    if exact:                                                # integral by the integrator of arb (parameters are points)
        def comp(k):
            def f(z, an):
                y = y1+w*z; g = g0-h_*((y-G)*(y-G)-q*q); r = (t*t-g*g).sqrt(an); return (r.v, r.d, r.e)[k]
            return acb.integral(f, 0, 1).real
        T = J(comp(0), comp(1), comp(2))
    else:
        T = s*0
        for i in range(N):
            y = y1+w*I(arb(i)/N, arb(i+1)/N); g = g0-h_*((y-G)*(y-G)-q*q); T = T+(t*t-g*g).sqrt()
        T = T*(arb(1)/N)
    return g0*x0-e38*a*a*x0-(y1-s)*(t*t-g0*g0).sqrt()-T*w+mom(y2)-(G+2*t)*seg(y2), y2
def B0(u, v, **k):                                           # B = 2 Bd(0) - 2 tau at u + x v
    G, t, g = (J(u[i], arb(v[i]), arb(0)) for i in range(3))
    return 2*Bd(J(arb(0), arb(0), arb(0)), G, t, g, **k)[0]-2*t
# ---- Part 0: the critical point (interval Newton / Krawczyk for F = (B_g, B - tau B_tau, B - G B_G))
E = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
def FJ(u, **k):
    a = [B0(u, e, **k) for e in E]; H = [[None]*3 for _ in E]
    for i in range(3):
        H[i][i] = a[i].e
        for j in range(i):
            p = B0(u, tuple(E[i][l]+E[j][l] for l in range(3)), **k); H[i][j] = H[j][i] = (p.e-a[i].e-a[j].e)*h_
    B, D = a[0].v, [x.d for x in a]
    F = (D[2], B-u[1]*D[1], B-u[0]*D[0])
    Jm = [[H[2][j] for j in range(3)], [(D[j] if j != 1 else arb(0))-u[1]*H[1][j] for j in range(3)], [(D[j] if j != 0 else arb(0))-u[0]*H[0][j] for j in range(3)]]
    return F, Jm, B
def inv3(M):
    a = [[float(x.mid()) for x in r] for r in M]; import itertools
    det = sum(a[0][i]*(a[1][(i+1) % 3]*a[2][(i+2) % 3]-a[1][(i+2) % 3]*a[2][(i+1) % 3]) for i in range(3))
    return [[(a[(j+1) % 3][(i+1) % 3]*a[(j+2) % 3][(i+2) % 3]-a[(j+1) % 3][(i+2) % 3]*a[(j+2) % 3][(i+1) % 3])/det for j in range(3)] for i in range(3)]
uc = [arb('0.426656871440339'), arb('0.123859202698'), arb('-0.0499961910825')]
for _ in range(4):                                            # refine the centre (not rigorous, not needed to be)
    F, Jm, B = FJ(uc, exact=True); C = inv3(Jm); uc = [(uc[i]-sum(arb(C[i][j])*F[j] for j in range(3))).mid() for i in range(3)]
rad = arb('1e-15'); box = [x+arb(0, rad) for x in uc]
F = FJ(uc, exact=True)[0]; Jb = FJ(box, N=400)[1]; ok = True
for i in range(3):
    k = uc[i]-sum(arb(C[i][j])*F[j] for j in range(3))
    for j in range(3): k += ((1 if i == j else 0)-sum(arb(C[i][l])*Jb[l][j] for l in range(3)))*arb(0, rad)
    ok = ok and bool(abs(k-uc[i]) < rad)
Gs, ts, gs = box; a = [B0(box, e, N=400) for e in E]
B = B0(uc, E[2], exact=True).v+sum(x.d*arb(0, rad) for x in a); m = -Gs*ts/B; im = 1/m
print('Part 0:', ok, ' G*', Gs.str(12), ' tau*', ts.str(12), ' g*', gs.str(12), ' C =', (m*arb.pi()).str(14)); sys.stdout.flush()
Gmin, Gmax = 4*m, arb('0.42788')                              # G < 0.42788 is proved with cert_N121_ds.py
rho, kap = arb('0.3'), arb('0.02')
# ---- Part 1: S = 0, tau = tau* - rho (G - G*), g0 = g*: second derivative in G negative
def part1(n=40):
    lo, hi = Gmin.lower(), Gmax; ok = True; worst = -9
    for i in range(n):
        G = I(lo+(hi-lo)*i/n, lo+(hi-lo)*(i+1)/n); z = arb(0)
        g = J(G, arb(1), z); t = J(ts-rho*(G-Gs), -rho, z)
        W = 2*Bd(J(z, z, z), g, t, J(gs, z, z))[0]-2*t+t*g*im; ok = ok and bool(W.e < 0); worst = max(worst, float(W.e.upper()))
    print('Part 1:', ok, n, 'intervals, second derivative <=', round(worst, 3)); return ok
# ---- Part 2: tilt S <= .30, top height Y >= y2: W_S / S < 0, tau as in Part 1, g0 = g* + kap S (right), g* - kap S (left)
def quad(f, a, w, N):                                        # f convex or concave: the integral lies between trapezoidal and midpoint sum
    T = (f(a)+f(a+w))*h_
    for i in range(1, N): T += f(a+w*i/N)
    return (T*w/N).union(sum(f(a+w*(2*i+1)/(2*N)) for i in range(N))*w/N)
def NQ(s, G, t, g0, N=10):                                   # N = d Bd / d g0 (closing defect), Q = int tau^2/(tau^2-g^2)^(3/2) dy
    x0 = (1-s*s).sqrt(); a = G-s; q = a*h_; r0 = (t*t-g0*g0).sqrt(); z2 = t+(t*(2*G+t)+q*q+2*g0).sqrt(); w = z2-q; b = g0+q*q*h_
    r = lambda z: (t*t-(b-z*z*h_)**2).sqrt(); y2 = G+z2
    return x0+3*h_*a*g0/r0-(1-y2*y2).sqrt()+quad(lambda z: (b-z*z*h_)/r(z), q, w, N), quad(lambda z: t*t/r(z)**3, q, w, N), r0, x0, a, y2
def WS(G, S):                                                # enclosure of W_S / S
    t = ts-rho*(G-Gs); k = -kap; U = S.upper(); gm = gs+k*I(-U, U); rm = (t*t-gm*gm).sqrt()
    nl, _, rl, C, _, yl = NQ(S, G, t, gs+k*S); nr, _, rr, C, _, yr = NQ(-S, G, t, gs-k*S)
    if S > arb('0.04'): E_ = (nr-nl)/S
    else:                                                    # (nr-nl)/S = -2 n'(sigma), n(sigma) = N(sigma, g* + k sigma)
        M = max(1, int(float(U)/0.004)); v = None
        for i in range(-M, M):
            s = I(U*i/M, U*(i+1)/M); g0 = gs+k*s; _, Q, r0, x0, a, _ = NQ(s, G, t, g0)
            d = -s/x0-g0/r0-a/4*Q+k*(3*h_*a*t*t/r0**3+Q); v = d if v is None else v.union(d)
        E_ = -2*v
    e = -2*C-2*gs/C-4*gs*k/(rl+rr)+(G*G+S*S)*3/(4*C)+e38*((G*G+S*S)*2*k*t*t/rm**3-2*G*((gs+k*S)/rl+(gs-k*S)/rr))+C*4/3-S*S*2/(3*C)
    return e+(G/4-k)*E_+(nr+nl)/4, bool(yl < 1 and yr < 1 and yr > 2*t+G)
def part2(nG=47, nS=61):
    lo, hi = Gmin.lower(), Gmax; ok = True; w = -9
    for i in range(nG):
        G = I(lo+(hi-lo)*i/nG, lo+(hi-lo)*(i+1)/nG)
        for k in range(nS):
            e, top = WS(G, I(arb(k)/200, arb(k+1)/200)); ok = ok and bool(e < 0) and top; w = max(w, float(e.upper()))
    print('Part 2:', ok, nG*nS, 'boxes, W_S/S <=', round(w, 3)); sys.stdout.flush(); return ok
# ---- Part 5: tau = 0, G = 4m: M(K)-4m|K| < 0 if n = (psi-chi)/2 >= .2
def R0(s, G, lo):
    y = (3*G-s)*h_ if lo else s
    top = mom(y)-G*seg(y) if y < 1 else I(0, mom(y.lower())) if y.lower() < 1 else arb(0)      # int_y^1 (t-G) sqrt(1-t^2) dt
    return top-(e38*(G-s)**2*(1-s*s).sqrt() if lo else 0)
def V0(psi, n):
    G = Gmin; chi = psi-2*n; S, c = psi.sin(), chi.sin(); xa, xb = psi.cos(), -chi.cos(); ya, yb = -S-G, c-G
    if S > 2-3*G: return True                                  # c(K)_u <= (2-S)/3 < 4m
    v = R0(-S, G, True)-(c+S)*((ya*xa+yb*xb)/3+(ya*xb+yb*xa)/6)
    return all(v+R0(c, G, lo) < 0 for lo in ([True] if c < G else [False] if c > G else [True, False]))
cnt5 = [0]
def prove5(a, b, c, d, dep=0):                                 # psi in [a,b], n in [c,d]
    if c >= b: return True
    cnt5[0] += 1
    if V0(I(a, b), I(c, d)): return True
    if dep > 22: print('FAIL', a, b, c, d); return False
    if b-a > d-c: e = (a+b)/2; return prove5(a, e, c, d, dep+1) and prove5(e, b, c, d, dep+1)
    e = (c+d)/2; return prove5(a, b, c, e, dep+1) and prove5(a, b, e, d, dep+1)
if __name__ == '__main__':
    r1 = part1(); r2 = part2(); r5 = prove5(arb('.2'), arb('1.5708'), arb('.2'), arb('1.5708')); print('Part 5:', r5, cnt5[0], 'boxes')
    good = ok and r1 and r2 and r5                             # ok is the result of Part 0
    print('all parts proved' if good else 'NOT PROVED'); sys.exit(0 if good else 1)
