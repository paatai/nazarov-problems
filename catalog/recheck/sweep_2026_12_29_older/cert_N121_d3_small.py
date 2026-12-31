# Curated by Paata Ivanisvili
# Part A of the certificate for Result 1k of notes_F.md (problem N121): |c(K)-o| < wbar(K)/2 for every convex body K in R^3.
# Proved here: wbar(K) > rho*R for every K with rho := 2|c(K)-o|/R <= 1.1205 (R = circumradius; for rho <= 1 this is wbar(K) > R), by the method of Section 7 of
# paper/centres-of-convex-bodies:  (1) 1 < rho <= f_3(1/100) = 1.0025: criterion (7.3) with the function phi_1;  (2) f_3(1/100) <= rho <= 1.1205: J(tau) > rho + C*tau for
# -1+eps_3(rho) <= tau <= 1 with the function phi_2, on 32 intervals of rho.
# Ball arithmetic (package python-flint). J_{phi_2}, its sectors and Lipschitz constants, eps_d and f_d are imported from the program of the paper,
# paper/centres-of-convex-bodies/code/mean_width_verify.py; they are valid for every d >= 3 if s < c/(1-sigma_-/d) and s < alpha_2, which is asserted below.
# Run:  python3 cert_N121_d3_small.py     (in this folder; the path to the program of the paper is relative)     Running time: about 10 seconds of processor time.
# Expected output: first line "(1) True ...", then lines of progress, last line (the time at its end differs)
#   (2) PROVED for 1.002504 <= rho <= [1.12050 +/- 3e-10]: 32 intervals, smallest margin 0.00014, 30 s
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'paper', 'centres-of-convex-bodies', 'code'))
import mean_width_verify as m
from flint import arb, ctx
ctx.prec = 80; q = arb; d = 3; t0 = time.time()
# (1)
def A1(tau, der, N=20000):
    bp = arb(2)/3
    K = (lambda x: 3*x/(1-2*x*tau+x*x)**2/(1-2*x*tau+x*x).sqrt()) if der else (lambda x: 1/(1-2*x*tau+x*x)/(1-2*x*tau+x*x).sqrt())
    return (m.riemann(lambda x: (bp-x)*K(x), arb(0), bp, N)+m.riemann(lambda b: 4*(1-b)**2/(3*(2+b))*K(-b), arb(0), arb(1), N))/4
R = m.r_of_eps(d, q('0.01'))-1                                              # rho - 1 <= R, and rho - 1 <= 100 R (1+tau) if 1+tau <= 1/100 (f_3 is convex)
a, b = A1(-q('0.99'), 0), A1(-q('0.99'), 1); a9, b9 = A1(-q('0.9'), 0, 4000), A1(-q('0.9'), 1, 4000); a1, b1 = A1(-q('0.1'), 0, 4000), A1(-q('0.1'), 1, 4000)
ok = bool(b < 0 and a > 100*R)                                                # tau <= -.99: A_1 decreases there (convex, negative slope at -.99)
ok = ok and all(e*(a+b*(e-q('0.01'))) > R for e in (q('0.01'), q('0.02')))    # -.99 <= tau <= -.98: tangent at -.99, concave in tau after multiplication by 1+tau
ok = ok and bool(b9 < 0 and q('0.02')*a9 > R)                                 # -.98 <= tau <= -.9
ok = ok and bool(q('0.1')*(a1-q('1.1')*abs(b1)) > R)                          # -.9 <= tau <= 1: tangent at -.1
print('(1)', ok, 'A_1(-.99) =', a.str(5), " A_1'(-.99) =", b.str(4), ' 100 R =', (100*R).str(6), ' A_1(-.9) =', a9.str(4), ' A_1(-.1) =', a1.str(4), " A_1'(-.1) =", b1.str(3)); sys.stdout.flush()
# (2)
def piece(r, r1):                                                             # all rho in [r,r1]; returns the proved margin or None
    f = arb(2)/3; mid = (r+r1)/2; Lx, Lb = m.lipschitz(d, f*r, f*r1); brk, sec = m.sectors(d, f*mid); e0 = m.eps_of_r(d, r); assert e0 > q('0.0099')
    assert m.S < f*r/(1-m.RHO/d) and m.S < brk[5]
    xm = arb((-1+e0).acos().upper()); c = m.choose_c(d, brk, sec, float(xm)); Lt = Lx+abs(arb(c)); loss = (1+f*Lb)*(arb((r1-r).upper())/2+q('1e-15')); N = 400
    while N <= 7000:
        h = xm/(2*N); low = 9.; good = True
        for i in range(N):
            x = h*(2*i+1); v = m.J(x, brk, sec)-mid-arb(c)*x.cos()-Lt*h-loss
            if not v > 0: good = False; break
            low = min(low, float(v.lower()))
        if good: return low, N
        N *= 2
    return None
r = arb(float(m.r_of_eps(d, q('0.01')).lower())-1e-9); end = q(sys.argv[1]) if len(sys.argv) > 1 else q('1.1205'); step = .001; n = 0; worst = 9.; start = float(r)
while r < end:
    while True:
        r1 = arb(float(r)+step); z = piece(r, r1)
        if z: break
        step /= 2; assert step > 1e-5, float(r)
    n += 1; worst = min(worst, z[0])
    if n % 5 == 0: print('   rho up to %.5f, step %.5f, N %d, %.0f s' % (float(r1), step, z[1], time.time()-t0)); sys.stdout.flush()
    r = r1; step = min(.004, step*1.5)
print('(2) PROVED for %.6f <= rho <= %s: %d intervals, smallest margin %.5f, %.0f s' % (start, end.str(6), n, worst, time.time()-t0))
