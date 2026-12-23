# Curated by Paata Ivanisvili
# (A) Proposition 3 and its pointwise form on genuine non-elliptic solutions: Radon curves (n = 2, where R is the rotation by 90 degrees).
# (B) What the exponents in Section 7 give for n_0 if all constants were 1.  Evidence only.
import math
import numpy as np

N = 400000
phi = (np.arange(N)+.5)*2*math.pi/N; Q = N//4
def test(name, rho, h, smooth):
    a = np.roll(rho, -Q)                              # Rq(u) = rho(u + 90 degrees), q = rho^(n-1) = rho
    c = h*a
    print("  %-28s h*Rq: max/min-1 = %.1e;" % (name, c.max()/c.min()-1), end=" ")
    d = lambda f: (np.roll(f, -1)-np.roll(f, 1))/(4*math.pi/N)
    g = d(a)*d(rho); D = 1-rho/h
    lhs = np.mean(g)+np.mean(a*rho*D)                 # sum lambda_l nu_l |q_l|^2 + (n-1) mean[a q (1-rho/h)]
    pw = g+a*rho*D
    if not smooth: pw = pw[np.abs(np.roll(rho, -1)+np.roll(rho, 1)-2*rho) < 1e-8]
    print("Prop. 3: first term %.4f, second %.4f, sum %.4f <= 0; pointwise max of <grad a,grad q>+aq(1-rho/h): %.1e" % (np.mean(g), np.mean(a*rho*D), lhs, pw.max()))

print("(A) Radon curves")
test("ellipse 1:2", 1/np.sqrt(np.cos(phi)**2/4+np.sin(phi)**2), np.sqrt(4*np.cos(phi)**2+np.sin(phi)**2), True)
v = np.array([[math.cos(k*math.pi/3), math.sin(k*math.pi/3)] for k in range(6)])
u = np.stack([np.cos(phi), np.sin(phi)])
nrm = np.array([[math.cos((k+.5)*math.pi/3), math.sin((k+.5)*math.pi/3)] for k in range(6)])*2/math.sqrt(3)
test("regular hexagon", 1/(nrm@u).max(0), (v@u).max(0), False)
for p in (1.5, 3.0, 1.1):
    q = p/(p-1); x, y = np.abs(np.cos(phi)), np.abs(np.sin(phi)); I = np.cos(phi)*np.sin(phi) > 0
    rho = np.where(I, (x**p+y**p)**(-1/p), (x**q+y**q)**(-1/q))       # l_p in quadrants 1,3 and l_q in quadrants 2,4
    h = np.where(I, (x**q+y**q)**(1/q), (x**p+y**p)**(1/p))           # normals stay in the same quadrant
    test("l_p / l_q, p = %.1f" % p, rho, h, True)

print("(B) n_0 from the exponents alone (all constants 1)")
def solve(F, lo, hi):
    for _ in range(200):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if F(mid) < 0 else (lo, mid)
    return hi
L1 = solve(lambda L: L/10-math.log(2*L*L), 20, 400)
L2 = solve(lambda L: math.exp(L/6)/2-2*L, 10, 400)
print("   as written: n^(1/10) >= 2 (log n)^2 needs log n >= %.1f, n >= 10^%.0f" % (L1, L1/math.log(10)))
print("   with k ~ log(e/theta) and log(1/theta) ~ n^(1/6): exp(-n^(1/6)/2) <= n^(-2) needs n >= 10^%.0f" % (L2/math.log(10)))
print("(C) local version of Section 7.3: (n-1)|nu_6| = 15/((n+1)(n+3)) for n=3..8:", [round(15/((n+1)*(n+3)), 3) for n in range(3, 9)])

print("(D) candidate K = B^{n-2} (+)_2 C, C a Radon curve: ||(x,y)||^2 = |x|^2+||y||_C^2.  For u = (u1,u2), A = |u2|/|u1|, th = arg u2,")
print("    h_K(u)|K n u^perp| = const * F(A,th), F = (1+A^2 h_C(th)^2)^{1/2} * int dphi/(2(A^2 cos^2(phi-th)+||phi||_C^2)), for every n >= 3")
M = 20000; ph = (np.arange(M)+.5)*2*math.pi/M
def F(rhoC, hC, A, th): return math.sqrt(1+A*A*hC(th)**2)*np.mean(.5/(A*A*np.cos(ph-th)**2+1/rhoC(ph)**2))*2*math.pi
hexr = lambda x: 1/np.max([np.cos(x-(k+.5)*math.pi/3) for k in range(6)], axis=0)*math.sqrt(3)/2
hexh = lambda x: max(math.cos(x-k*math.pi/3) for k in range(6))
one = lambda x: 1+0*np.asarray(x, float)
for name, r, h in [("disc", one, lambda x: 1.0), ("regular hexagon", hexr, hexh)]:
    vals = np.array([[F(r, h, A, th) for th in (0, .1, .3, math.pi/6)] for A in (0, .1, .3, 1, 3, 30)])
    print("   %-16s max F/min F = %.4f; relative change of F between A=0 and A=0.1, 0.3: %.1e, %.1e (typical A is n^{-1/2})" % (name, vals.max()/vals.min(), abs(vals[1]/vals[0]-1).max(), abs(vals[2]/vals[0]-1).max()))
