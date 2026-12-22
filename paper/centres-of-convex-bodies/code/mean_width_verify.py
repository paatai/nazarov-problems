# Curated by Paata Ivanisvili
# Rigorous verification (ball arithmetic, python-flint) of the inequalities of Section 7.4 of the paper for 4 <= d <= 9.
# Names: r is the number rho of the paper, bp = c = (d-1)r/d, RHO = sigma_-, SIG = sigma_+, S = s, J = J_{phi_2}, r_of_eps = f_d (r_d in the output), eps_of_r = eps_d.
# Parts: (0) upper bounds for c_4, ..., c_9;  (1) Case 1;  (2) Case 2.
# Angle x = arccos tau.  J(x) = 1/4 int_{-pi/2}^{pi/2} cos t * phi(m) dt, m = cos(t-x)/cos t, phi = A + B m + C m log|m| + E m^2 on each sector.
# With X = sin t, Y = sin(t-x), L(z) = ((1+z)log(1+z)-(1-z)log(1-z))/2 - z the four primitives are
#   X;  Y;  L(Y) - cos x L(X) - sin x (cos t - cos t log cos t);  cos^2 x X - 2 sin x cos x cos t + sin^2 x (artanh X - X).
# J is evaluated at points; between the points explicit Lipschitz constants in x and r are used:
#   |dJ/dx| = |1/4 int phi'(m) sin(t-x) dt| <= (pi*max|B+C+2Em| + 2 pi log 2*max|C|)/4;   |dJ/db'| <= (1+C2)/2, C2 = 1/s+(sig/d+1/sig)/b'.
import sys, time, math
from flint import arb, acb, ctx
ctx.prec = 100
q = lambda s: arb(s); pi = arb.pi(); LOG2 = arb(2).log()
RHO, SIG, S = arb(9)/10, arb(5)/4, arb(19)/20
def r_of_eps(d, e): t = 1-d*e/(d+1); return ((d*d-1+t*t).sqrt()-t)/(d-1)
def eps_of_r(d, r): Y = (d-1)*r; return (1-(d*d-1-Y*Y)/(2*Y))*(d+1)/d
def sectors(d, bp):
    """breakpoints (increasing m) and (A,B,C,E) on the 7 sectors, from the definition of g_+, g_-"""
    k = 1+arb(1)/d; a2 = bp/(1-SIG/d); b1, b2, b3 = RHO*S, SIG*S, SIG*a2; Lam = SIG-1/SIG
    w1 = lambda b: (1/S+1/b)*(bp+k*b)-2                                   # g_- on [rho s, sig s]
    g3 = w1(b2)+bp*(1/b3-1/b2)+k*SIG*(b3/b2).log()                        # g_-(sig alpha_2)
    gp = 2-bp*(1/S-1/a2)-k*SIG*(a2/S).log()                               # g_+(alpha_2)
    z = arb(0)
    sec = [(z, -(g3-Lam*b3.log()), -Lam, z), (bp, -(w1(b2)-bp/b2-k*SIG*b2.log()), -k*SIG, z), (bp, -(bp/S+k-2), z, k/S), (bp, -(w1(b1)-bp/b1-k*RHO*b1.log()), -k*RHO, z),
           (bp, 2-bp/S+k*RHO*S.log(), -k*RHO, z), (bp, 2-bp/S+k*SIG*S.log(), -k*SIG, z), (z, gp+Lam*a2.log(), -Lam, z)]
    return [-b3, -b2, -b1, z, S, a2], sec
def L(o, u): return ((1+o)*(1+o).log()-u*u.log())/2-o                       # o = z, u = 1-z > 0
def Lz(z, w2):                                                               # L(z) for z = +-sqrt(1-w2), w2 = 1-z^2 > 0
    a = abs(z); u = w2/(1+a); v = L(a, u); return v if z > 0 else -v
def prims(mu, c, s):
    if mu is None: return None
    D = ((mu-c)**2+s*s).sqrt(); X, b, Y = (mu-c)/D, s/D, (mu*c-1)/D; a = mu*b
    if mu == 0: Y = -arb(1); LY = -(LOG2-1)
    elif Y > 0 or Y < 0: LY = Lz(Y, a*a)
    else: LY = ((1+Y)*(1+Y).log()-(1-Y)*(1-Y).log())/2-Y
    if X > 0 or X < 0: LX = Lz(X, b*b); at = (((1+abs(X))/b).log())*(1 if X > 0 else -1)
    else: LX = ((1+X)*(1+X).log()-(1-X)*(1-X).log())/2-X; at = ((1+X)/(1-X)).log()/2
    return X, Y, LY-c*LX-s*(b-b*b.log()), c*c*X-2*s*c*b+s*s*(at-X)
def ends(c, s):      # t = -pi/2, t = pi/2   (a = -sin x, +sin x; b = 0); the E-primitive is not needed there
    LY = Lz(c, s*s) if (c > 0 or c < 0) else ((1+c)*(1+c).log()-(1-c)*(1-c).log())/2-c
    L1 = LOG2-1; return (-arb(1), -c, -LY+c*L1), (arb(1), c, LY-c*L1)
def J(x, brk, sec):
    c, s = x.cos(), x.sin(); lo, hi = ends(c, s); P = [lo]+[prims(m, c, s) for m in brk]+[hi]; v = arb(0)
    for i, (A, B, C, E) in enumerate(sec):
        p, n = P[i], P[i+1]; v += A*(n[0]-p[0])+B*(n[1]-p[1])+C*(n[2]-p[2])
        if i == 2: v += E*(n[3]-p[3])
    return v/4
def lipschitz(d, bp_lo, bp_hi):      # uniform for b' in [bp_lo,bp_hi]
    B = (bp_lo+bp_hi)/2+(bp_hi-bp_lo)/2*arb(0, 1); brk, sec = sectors(d, B); mB = arb(0); mC = arb(0)
    for i, (A, b, c, e) in enumerate(sec): mB = max(mB, arb((abs(b+c)+2*e*abs(brk[1])).upper()), key=float); mC = max(mC, arb(abs(c).upper()), key=float)
    return (pi*mB+2*pi*LOG2*mC)/4, (1+1/S+(SIG/d+1/SIG)/bp_lo)/2
def choose_c(d, brk, sec, xm):       # floating point choice of the slope; no proof needed
    ys = [(math.cos(x), float(J(arb(x), brk, sec))) for x in [xm*(i+.5)/40 for i in range(40)]+[1e-3, xm]]; lo, hi = -3., 1.
    f = lambda c: min(y-c*t for t, y in ys)
    for _ in range(50):
        a, b = lo+(hi-lo)/3, hi-(hi-lo)/3
        if f(a) < f(b): lo = a
        else: hi = b
    return round((lo+hi)/2, 5)
def case2(d, rc, hr):
    r = arb(float(r_of_eps(d, q('0.05')).lower())-1e-9); r0 = r; rc = q(rc); n = 0; nc = 0; worst = 9
    while r < rc:
        r1 = arb(float(r)+2*hr); mid = arb(float(r)+hr); f = arb(d-1)/d; Lx, Lb = lipschitz(d, f*r, f*r1); Lr = 1+f*Lb
        brk, sec = sectors(d, f*mid); e0 = eps_of_r(d, r); assert e0 > q('0.049'); xm = arb((-1+e0).acos().upper()); c = choose_c(d, brk, sec, float(xm)); ca = arb(c); Lt = Lx+abs(ca); loss = Lr*(arb((r1-r).upper())/2+q('1e-15'))
        N = 600
        while True:
            h = xm/(2*N); low = None; ok = True
            for i in range(N):
                x = h*(2*i+1); v = J(x, brk, sec)-mid-ca*x.cos()-Lt*h-loss; n += 1
                if not v > 0: ok = False; break
                low = float(v.lower()) if low is None else min(low, float(v.lower()))
            if ok: break
            N *= 2; assert N < 40000, 'failed at r = %f, x = %f' % (float(mid), float(x))
        worst = min(worst, low); r = r1; nc += 1
    print('d=%d case 2: J(tau;r) > r + c tau PROVED for %.6f <= r <= %s, -1+eps_d(r) <= tau <= 1; %d intervals of r, %d evaluations, Lipschitz constants %.2f, %.2f; smallest proved margin %.5f' % (d, float(r0), rc.str(5), nc, n, float(Lx), float(Lr), worst), flush=True)
def constant(d, b):                   # c_d < b: the left side minus the right side of the equation for c_d is negative at eta = (d+1)b/d; r_c = (d+1)b/(d-1)
    h = (d+1)*q(b)/d; n = d-1
    v = n*d*acb.integral(lambda a, _: a.cos()**(n-1)*(a.cos()-h), acb(0), acb(h.acos())).real-h**d      # entire integrand
    assert v < 0 and h < 1
    print('d=%d: c_d < %s PROVED, so r < (d+1)/(d-1)*%s = %s' % (d, b, b, ((d+1)*q(b)/(d-1)).str(6)), flush=True)
def riemann(f, a, b, N):             # rigorous enclosure of an integral by an interval Riemann sum
    h = (b-a)/N; v = arb(0)
    for i in range(N): v += f(a+h*(i+arb(1)/2)+h/2*arb(0, 1))
    return v*h
def case1(d, N=6000):
    bp = arb(d-1)/d
    def A1(tau, der):
        K = (lambda m: 3*m/(1-2*m*tau+m*m)**2/(1-2*m*tau+m*m).sqrt()) if der else (lambda m: 1/(1-2*m*tau+m*m)/(1-2*m*tau+m*m).sqrt())
        return (riemann(lambda m: (bp-m)*K(m), arb(0), bp, N)+riemann(lambda b: (d-1)**2*(1-b)**2/(d*(d-1+b))*K(-b), arb(0), arb(1), N))/4
    t0, t1 = -q('0.95'), -q('0.1'); a, b, a0, b0 = A1(t0, 0), A1(t0, 1), A1(t1, 0), A1(t1, 1); R = r_of_eps(d, q('0.05'))-1
    assert b < 0 and a*q('0.05') > R                                       # tau <= -.95 (chord of the convex function f_d) and tau = -.95
    lowT = lambda x, x0, u, v: (1+x)*(u+v*(x-x0))
    assert lowT(-q('0.9'), t0, a, b) > R                                    # [-.95,-.9]: concave in tau
    b0lo = arb(b0.lower()); b0hi = arb(b0.upper()); a0lo = arb(a0.lower())
    # [-.9,1]: tangent at -.1 with slope in [b0lo,b0hi]: a0+b0 y >= a0lo+b0hi y for y <= 0, >= a0lo+b0lo y for y >= 0; product with (1+tau): check end points and y = 0, both pieces are concave or increasing
    e = [(1+x)*(a0lo+(b0hi if x < t1 else b0lo)*(x-t1)) for x in (-q('0.9'), t1, arb(1))]; assert all(v > R for v in e) and a0lo-q('0.8')*abs(b0hi) > 0
    print('d=%d case 1: PROVED; A_1(-.95)=%s, (r_d(.05)-1)/.05=%s, A_1\'(-.95)=%s, A_1(-.1)=%s, A_1\'(-.1)=%s; value at -.9: %.5f > %.5f' % (d, a.str(4), (R/q('0.05')).str(5), b.str(4), a0.str(4), b0.str(3), float(e[0].lower()), float(R)), flush=True)
if __name__ == '__main__':
    t = time.time(); ctx.prec = 80
    for d, b in ((4, '0.6897'), (5, '0.7482'), (6, '0.7885'), (7, '0.8179'), (8, '0.8402'), (9, '0.8578')): constant(d, b)
    ctx.prec = 60
    for d in range(4, 10): case1(d)
    ctx.prec = 100
    for d, rc, hr in ((4, '1.1495', .0012), (5, '1.1223', .002), (6, '1.1039', .002), (7, '1.09054', .002), (8, '1.08026', .002), (9, '1.07226', .002)): case2(d, rc, hr)
    print('ALL PROVED (%.0f s)' % (time.time()-t))
