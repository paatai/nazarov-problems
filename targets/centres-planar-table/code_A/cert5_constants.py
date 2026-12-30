# Curated by Paata Ivanisvili
"""Part III: the one-parameter family S=(1+B/cos^2)dtheta on [-phi,phi], one horizontal edge a (perimeter 2 pi).
With g=cos(phi)G(phi), q=B/cos(phi)=(pi-phi-sin phi)/(g+sin phi):
 a=2 sin phi+2 q g,  j=2q(g-sin phi cos phi)+q^2(sin phi-cos phi g),  p=dj/da=(1+cos phi)(1-q),  H=p a-j, H'=p' a.
Checks: (1) p'>0 on [0.9,1.3], H(0.9)<0, H>0 on [1.3,pi/2]  => H has exactly one zero phi_5 in [0.9,pi/2);
(2) enclosures of phi_5, lambda=max j/a, C_5, C_7;  (3) j<1/2 whenever a<=2.1;  (4) the numbers of Steps A, B, C."""
from ballad import *
from flint import ctx
def gam(x): c = cos(x); return c*log((1+sin(x))/c)
def fam(f, g=None):
    s, c = sin(f), cos(f); g = gam(f) if g is None else g; q = (PI-f-s)/(g+s)
    return q*c, 2*s+2*q*g, 2*q*(g-s*c)+q*q*(s-c*g), (1+c)*(1-q)
def cells(lo, hi, n): 
    x = [arb(lo)+(arb(hi)-arb(lo))*i/n for i in range(n+1)]; return list(zip(x[:-1], x[1:]))
def grange(x, y): return (arb(0) if bool(y > arb("1.5707")) else gam(y)).union(gam(x))   # g decreases on [1,pi/2]
# (1)
ok = all(bool(fam(V(ball(x, y), [arb(1)]))[3].d[0] > 0) for x, y in cells("0.9", "1.3", 400))
print("p'>0 on [0.9,1.3]:", ok)
def H(f, g=None): B, a, j, p = fam(f, g); return p*a-j
print("H(0.9)<0:", bool(H(arb("0.9")) < 0), "  H>0 on [1.3,pi/2]:", all(bool(H(ball(x, y), grange(x, y)) > 0) for x, y in cells("1.3", PI/2, 400)))
# (3)
print("a(1)>2.1:", bool(fam(arb(1))[1] > arb("2.1")), "  on [1,pi/2] a>2.1 or j<1/2:",
      all(bool(fam(ball(x, y), grange(x, y))[1] > arb("2.1")) or bool(fam(ball(x, y), grange(x, y))[2] < arb("0.5")) for x, y in cells(1, PI/2, 2000)))
# (2)
ctx.dps = 40
PI = arb.pi()
lo, hi = arb("1.0"), arb("1.05"); assert bool(H(lo) < 0) and bool(H(hi) > 0)
for _ in range(110):
    m = arb(((lo+hi)/2).mid()); h = H(m)
    if bool(h < 0): lo = m
    elif bool(h > 0): hi = m
    else: break
f = lo.union(hi); B, a, j, p = fam(f)
print("phi_5  =", f.str(22)); print("B      =", B.str(20)); print("a_5    =", a.str(20)); print("j_5    =", j.str(20))
print("lambda =", p.str(20), "   (j_5/a_5 =", (j/a).str(20), ")")
print("C_5 = lambda/(2 pi) =", (p/(2*PI)).str(20)); print("C_7 = 2 C_5         =", (p/PI).str(20))
print("0.2549583<lambda<0.2549584:", bool(p > arb("0.2549583")) and bool(p < arb("0.2549584")))
y0 = 1-f.cos()+B/f.cos()-B
print("height of K_5 =", y0.str(12), "  height/a_5 =", (y0/a).str(12), "  2 sqrt(B) =", (2*B.sqrt()).str(12))
# (4)
print("lambda*2.1 =", (p*arb("2.1")).str(12), "  lambda*2.044-0.021 =", (p*arb("2.044")-arb("0.021")).str(12), " (both > 1/2)")
def E(D): D = arb(D); return PI*(D-2)*((9*D*D/4+(PI-D)**2/4).sqrt()+(PI-D)/2+PI*(D-2)/4)
print("Step A: bound(2.0435) =", E("2.0435").str(10), "< 2 lambda =", (2*p).str(10), ";  bound(2.044) =", E("2.044").str(10), "< 2.0435 lambda =", (p*arb("2.0435")).str(10))
