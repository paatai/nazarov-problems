# Curated by Paata Ivanisvili
# Program 2 for Theorem A (Section 5 of HIGHER_2.md): if K is a convex body in R^3 with o(K) = 0, R(K) = 1 and 1 < rho <= 1.1205, rho := 2|c(K)|, then the mean width of K is > rho.
#
# PART 1 proves (5.8):  (1+tau) A_1(tau) > f(min(1+tau, 1/100)) - 1  for -1 < tau <= 1.
# PART 2 proves (5.10): for every rho with f(1/100) <= rho <= 1.1205 there is a number C with  J(tau) > rho + C tau  for -1+eps_3(rho) <= tau <= 1, where J = J_phi2 depends on rho.
#
# METHOD: ball arithmetic (python-flint); every number is a ball that contains the exact value.  A comparison is true only if it holds for all points of the balls; it is false for undefined
# values (nan). So nothing is accepted because of an undefined value. Every condition is tested by the function need(), which stops the program with "NOT PROVED" if it fails.
# Part 1: A_1 and A_1' at three points by Riemann sums with balls (each piece is evaluated on the ball that contains the whole piece).
# Part 2: rho runs through intervals [r,r1]. For each interval the slope C is chosen by a floating point search (no justification needed). J is evaluated at the points x = h(2i+1), i < N, of
#         [0,xm], tau = cos x, for the midpoint of [r,r1]; the points in between and the other rho are covered by the Lipschitz constants (5.11).
# Run:  python3 -u partA_small.py       Expected last line:
#   ALL PROVED: Part 1 and Part 2 (1.002504 <= rho <= 1.12050, 32 intervals, smallest margin 0.00014)
import sys, math, time
from flint import arb, ctx
ctx.prec = 80
q = arb; pi = arb.pi(); LOG2 = arb(2).log(); t0 = time.time()

def need(cond, what):
    if not cond: sys.exit('NOT PROVED: '+what)

def f(e): y = 1-3*e/4; return ((8+y*y).sqrt()-y)/2                             # (5.4): rho <= f(1-t_K)
def eps3(r): return (1-2/r+r)*4/3                                              # inverse function of f

# ---------------------------------------------------------------- Part 1
def riemann(F, a, b, N):
    h = (b-a)/N; v = arb(0)
    for i in range(N): v += F(a+h*(i+arb(1)/2)+h/2*arb(0, 1))
    return v*h
def A1(tau, der, N):                                                           # A_1(tau) (der = 0) or A_1'(tau) (der = 1)
    def K(m): D = 1-2*m*tau+m*m; return 3*m/D**2/D.sqrt() if der else 1/D/D.sqrt()
    b = arb(2)/3
    return (riemann(lambda m: (b-m)*K(m), arb(0), b, N)+riemann(lambda s: 4*(1-s)**2/(3*(2+s))*K(-s), arb(0), arb(1), N))/4
R = f(q('0.01'))-1
a99, d99 = A1(-q('0.99'), 0, 20000), A1(-q('0.99'), 1, 20000)
a90, d90 = A1(-q('0.9'), 0, 4000), A1(-q('0.9'), 1, 4000)
a10, d10 = A1(-q('0.1'), 0, 4000), A1(-q('0.1'), 1, 4000)
need(d99 < 0 and a99 > 100*R, '(5.8) for tau <= -.99')
need(q('0.01')*a99 > R and q('0.02')*(a99+q('0.01')*d99) > R, '(5.8) for -.99 <= tau <= -.98')
need(d90 < 0 and q('0.02')*a90 > R, '(5.8) for -.98 <= tau <= -.9')
need(q('0.1')*(a10-q('1.1')*abs(d10)) > R, '(5.8) for -.9 <= tau <= 1')
print("Part 1 PROVED: A_1(-.99) = %s, A_1'(-.99) = %s, 100(f(.01)-1) = %s, A_1(-.9) = %s, A_1'(-.9) = %s, A_1(-.1) = %s, A_1'(-.1) = %s   (%.0f s)"
      % (a99.str(4), d99.str(3), (100*R).str(5), a90.str(4), d90.str(3), a10.str(4), d10.str(3), time.time()-t0)); sys.stdout.flush()

# ---------------------------------------------------------------- Part 2
SM, SP, S0, k = arb(9)/10, arb(5)/4, arb(19)/20, arb(4)/3                      # sigma_-, sigma_+, s_0, k
LAM = SP-1/SP
def sectors(b):
    """break points of phi_2 (increasing) and the coefficients (a0,a1,a2,a3) of phi_2(m) = a0 + a1 m + a2 m log|m| + a3 m^2 on the seven intervals: table (5.9) of the text"""
    al2 = 12*b/7; b1, b2, b3 = SM*S0, SP*S0, SP*al2
    w1 = lambda s: (1/S0+1/s)*(b+k*s)-2                                        # g_- on [b1,b2]
    g3 = w1(b2)+b*(1/b3-1/b2)+k*SP*(b3/b2).log()                               # g_-(b3)
    gp = 2-b*(1/S0-1/al2)-k*SP*(al2/S0).log()                                  # g_+(alpha_2)
    z = arb(0)
    sec = [(z, -(g3-LAM*b3.log()), -LAM, z), (b, -(w1(b2)-b/b2-k*SP*b2.log()), -k*SP, z), (b, -(b/S0+k-2), z, k/S0), (b, -(w1(b1)-b/b1-k*SM*b1.log()), -k*SM, z),
           (b, 2-b/S0+k*SM*S0.log(), -k*SM, z), (b, 2-b/S0+k*SP*S0.log(), -k*SP, z), (z, gp+LAM*al2.log(), -LAM, z)]
    return [-b3, -b2, -b1, z, S0, al2], sec
# L(z) = ((1+z)log(1+z)-(1-z)log(1-z))/2-z, an odd function, L' = log(1-z^2)/2
def L0(z): return ((1+z)*(1+z).log()-(1-z)*(1-z).log())/2-z                    # used for z near 0 only
def L1(z, w2):                                                                 # L(z) for z != 0 if w2 = 1-z^2 > 0 is known more exactly than from z
    a = abs(z); u = w2/(1+a); v = ((1+a)*(1+a).log()-u*u.log())/2-a; return v if z > 0 else -v
def prims(m, c, s):                                                            # the four primitives (5.12) at the angle theta with cos x + sin x tan theta = m
    D = ((m-c)**2+s*s).sqrt(); X, co, Y = (m-c)/D, s/D, (m*c-1)/D              # X = sin theta, co = cos theta, Y = sin(theta-x); cos(theta-x) = m co
    if m == 0: Y = -arb(1); LY = 1-LOG2                                        # L(-1)
    elif Y > 0 or Y < 0: LY = L1(Y, (m*co)**2)
    else: LY = L0(Y)
    if X > 0 or X < 0: LX = L1(X, co*co); at = ((1+abs(X))/co).log()*(1 if X > 0 else -1)      # artanh X
    else: LX = L0(X); at = ((1+X)/(1-X)).log()/2
    return X, Y, LY-c*LX-s*(co-co*co.log()), c*c*X-2*s*c*co+s*s*(at-X)
def ends(c, s):                                                                # theta = -pi/2 and theta = pi/2; the fourth primitive is not needed there (a3 = 0 on the first and the last interval)
    LY = L1(c, s*s) if (c > 0 or c < 0) else L0(c)
    return (-arb(1), -c, -LY+c*(LOG2-1)), (arb(1), c, LY-c*(LOG2-1))
def J(x, brk, sec):                                                            # J_phi2(cos x)
    c, s = x.cos(), x.sin(); lo, hi = ends(c, s); P = [lo]+[prims(m, c, s) for m in brk]+[hi]; v = arb(0)
    for i, (a0, a1, a2, a3) in enumerate(sec):
        p, n = P[i], P[i+1]; v += a0*(n[0]-p[0])+a1*(n[1]-p[1])+a2*(n[2]-p[2])
        if i == 2: v += a3*(n[3]-p[3])
    return v/4
def lipschitz(b_lo, b_hi):                                                     # (5.11), uniform for b in [b_lo,b_hi]: constants for the variables x and b
    brk, sec = sectors((b_lo+b_hi)/2+(b_hi-b_lo)/2*arb(0, 1)); m1 = arb(0); m2 = arb(0)
    for (a0, a1, a2, a3) in sec:                                               # a3 is not 0 only on [-b2,-b1], where |m| <= b2 = |brk[1]|
        u = arb((abs(a1+a2)+2*a3*abs(brk[1])).upper()); w = arb(abs(a2).upper()); need(u >= 0 and w >= 0, 'Lipschitz constant undefined'); m1 = u if u > m1 else m1; m2 = w if w > m2 else m2
    return (pi*m1+2*pi*LOG2*m2)/4, (1+1/S0+(SP/3+1/SP)/b_lo)/2
def slope(brk, sec, xm):                                                       # floating point choice of C
    ys = [(math.cos(x), float(J(arb(x), brk, sec))) for x in [xm*(i+.5)/40 for i in range(40)]+[1e-3, xm]]; lo, hi = -3., 1.
    g = lambda c: min(y-c*t for t, y in ys)
    for _ in range(50):
        a, b = lo+(hi-lo)/3, hi-(hi-lo)/3
        if g(a) < g(b): lo = a
        else: hi = b
    return round((lo+hi)/2, 5)
def piece(r, r1):                                                              # all rho in [r,r1] (exact numbers); returns (margin, N), or None if this interval is too long
    mid = (r+r1)/2; b_lo, b_hi = 2*r/3, 2*r1/3; brk, sec = sectors(2*mid/3)
    need(S0 < b_lo/(1-SM/3) and S0 < 12*b_lo/7, 'the conditions (5.7)')        # b increases with rho, so they hold on [r,r1]
    e0 = eps3(r); need(e0 > 0, 'eps_3 > 0')                                    # eps_3 increases, so -1+eps_3(rho) >= -1+e0 on [r,r1]
    xm = arb((-1+e0).acos().upper()); C = arb(slope(brk, sec, float(xm))); Lx, Lb = lipschitz(b_lo, b_hi)
    Lt = Lx+abs(C); loss = (1+2*Lb/3)*((r1-r)/2+q('1e-15')); N = 400
    while N <= 7000:
        h = xm/(2*N); low = 9.; good = True                                    # the N intervals [2ih,2(i+1)h] cover [0,xm]
        for i in range(N):
            x = h*(2*i+1); v = J(x, brk, sec)-mid-C*x.cos()-Lt*h-loss
            if not v > 0: good = False; break
            low = min(low, float(v.lower()))
        if good: return low, N
        N *= 2
    return None
r = float(f(q('0.01')).lower())-1e-9; start = r; END = 1.1205; step = .001; n = 0; worst = 9.
while r < END:
    while True:
        r1 = r+step; z = piece(arb(r), arb(r1))
        if z is not None: break
        step /= 2; need(step > 1e-5, 'Part 2 at rho = %f' % r)
    n += 1; worst = min(worst, z[0])
    if n % 8 == 0: print('   rho up to %.5f, step %.5f, N %d   (%.0f s)' % (r1, step, z[1], time.time()-t0)); sys.stdout.flush()
    r = r1; step = min(.004, step*1.5)
need(arb(start) < f(q('0.01')) and r >= END, 'range of rho')
print('ALL PROVED: Part 1 and Part 2 (%.6f <= rho <= %.5f, %d intervals, smallest margin %.5f)' % (start, END, n, worst))
