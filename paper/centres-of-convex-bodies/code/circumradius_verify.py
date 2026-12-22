# Curated by Paata Ivanisvili
# Rigorous verification of the conditions (S1)-(S3) and (F) in Section 6 of the paper (python-flint).
#   python3 circumradius_verify.py fixed d1 d2     every integer d1 <= d <= d2 separately
#   python3 circumradius_verify.py boxes D         all real d >= D (boxes in mu = d^(-1/3), the first one contains mu = 0)
# (S4) means rhohat*|q_-| < 1: the lower limit of the integral is rhohat*q for all q.  It holds for d >= 4; for d = 3 the limit is -1 if q < -1/rhohat.
# The program stops with an error if one of the conditions cannot be decided.
from circumradius_functions import *
import sys, time
Q0 = 0.16                      # F'' < 0 is checked on [-Q0,Q0], F < 0 on the rest
stat = {'ev': 0}

def second_neg(P, a, b, depth=0):
    """F'' < 0 on [a,b]"""
    stat['ev'] += 1
    v = P.F(hull(a, b), 2)[2]
    if v < 0: return up(v)
    if depth > 14: raise ValueError(('second', float(a), float(b), v.str(5)))
    m = (a + b)/2
    return max(second_neg(P, a, m, depth + 1), second_neg(P, m, b, depth + 1), key=float)

def first_neg(P, a, b, depth=0):
    """F < 0 on [a,b]: Taylor form of order 2 about the midpoint, or plain evaluation"""
    m = arb(((a + b)/2).mid()); D = hull(a, b) - m
    best = None
    try:
        stat['ev'] += 2
        w = P.F(hull(a, b), 2); u = P.F(m, 2)
        t = u[0] + u[1]*D + w[2]*D*D/2
        if t < 0: return up(t)
    except ClipError:              # x_1 = 0 is not excluded on this ball
        stat['ev'] += 1
        t = P.F(hull(a, b), 0)[0]
        if t < 0: return up(t)
    if depth > 18: raise ValueError(('first', float(a), float(b), t.str(5)))
    return max(first_neg(P, a, m, depth + 1), first_neg(P, m, b, depth + 1), key=float)

def grid(a, b, step):
    k = max(1, math.ceil((float(b) - float(a))/step - 1e-9))
    pts = [a + (b - a)*i/k for i in range(k + 1)]
    return list(zip(pts[:-1], pts[1:]))

def check(P, fixed3=False):
    qm, qp = lo(P.qminus), up(P.qplus)
    s2 = max((second_neg(P, x, y) for x, y in grid(arb(-Q0), arb(Q0), 0.04)), key=float)
    if fixed3:            # d = 3: for q < -1/rhohat the lower limit of the integral is -1
        class R:          # same function with lower limit -1
            F = staticmethod(lambda q, order=2: P.F(q, order, x0const=arb(-1)))
        z = -1/P.rhohat
        f0 = max((first_neg(R, x, y) for x, y in grid(qm, up(z), 0.05)), key=float)
        f1 = max((first_neg(P, x, y) for x, y in grid(lo(z), arb(-Q0), 0.08)), key=float); f1 = max(f0, f1, key=float)
    else:
        f1 = max((first_neg(P, x, y) for x, y in grid(qm, arb(-Q0), 0.08)), key=float)
    f2 = max((first_neg(P, x, y) for x, y in grid(arb(Q0), qp, 0.08)), key=float)
    return float(s2), float(f1), float(f2)

def side_fixed(P):
    ok = P.rho > P.r2 and P.eps < P.h and (1 + P.rho)*P.eps**2 < 1 and P.r2/(P.r2 + P.rho**2) < P.gamma**2
    ok4 = bool(abs(P.qminus)*P.rhohat < 1)
    return bool(ok), ok4

def side_box(B):
    mu, e = B.mu, B.e
    s1 = B.rho_over_mu > B.r2.upper() and B.rho_over_mu > 2*e*mu**3
    s2 = B.eps < B.h and (1 + B.rho)*B.eps**2 < 1
    s3 = (e*mu/B.rhohat)**2 < (B.h/(1 + B.w))**2          # s_+^2 <= r^2/rho^2 = (e mu/rhohat)^2
    s4 = abs(B.qminus)*B.rhohat < 1
    return bool(s1 and s2 and s3), bool(s4)

def guess_e(mu, lo_=0.7, hi_=1.4):
    """floating point value of the root e(mu) (only a guess; the bracket is verified in Box.__init__)"""
    class T(Box):
        def __init__(self): self.mu = arb(mu)
    t = T(); ctx.cap = 1
    for _ in range(40):
        m = 0.5*(lo_ + hi_)
        if float(t.Phi(arb(m)).mid()) < 0: lo_ = m
        else: hi_ = m
    ctx.cap = 3
    return 0.5*(lo_ + hi_)

def make_box(a, b):
    ea, eb = guess_e(a), guess_e(b); l, u = min(ea, eb), max(ea, eb); mg = 1e-9
    for _ in range(60):
        try: return Box(a, b, l - mg, u + mg)
        except AssertionError: mg *= 1.6
    raise ValueError('no bracket')

def run_boxes(D, step=0.002):
    top = D**(-1/3.)*(1 + 1e-12); assert up(1/arb(top)**3) <= D
    k = math.ceil(top/step); pts = [0.0] + [top*i/k for i in range(1, k)] + [top]; todo = list(zip(pts[:-1], pts[1:]))
    done = []; worst = [-9, -9, -9]
    while todo:
        a, b = todo.pop()
        try:
            B = make_box(a, b); s, s4 = side_box(B); assert s and s4, 'side'
            r = check(B)
        except (ValueError, AssertionError) as ex:
            if b - a < 1e-5: print('FAILED', a, b, ex); return False
            m = 0.5*(a + b); todo += [(a, m), (m, b)]; continue
        worst = [max(x, y) for x, y in zip(worst, r)]; done.append((a, b))
    done.sort()
    assert done[0][0] == 0 and done[-1][1] == top and all(done[i][1] == done[i + 1][0] for i in range(len(done) - 1))
    print('boxes: all real d >= %g: OK, %d boxes, min width %.2e; upper bounds: F\'\' on [-Q0,Q0] %.4f, F left %.5f, F right %.5f; evaluations %d'
          % ((D, len(done), min(y - x for x, y in done)) + tuple(worst) + (stat['ev'],)))
    return True

if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'fixed':
        d1, d2 = int(sys.argv[2]), int(sys.argv[3]); worst = [-9, -9, -9]; bad_ = []
        for d in range(d1, d2 + 1):
            P = Fixed(d); s, s4 = side_fixed(P)
            assert s and (s4 or d == 3), ('side', d)
            r = check(P, fixed3=(d == 3))
            worst = [max(x, y) for x, y in zip(worst, r)]
            if d <= 12 or d % 100 == 0: print('d = %d: OK  F\'\' <= %.4f, F left <= %.5f, F right <= %.5f' % ((d,) + r), flush=True)
        print('every integer %d <= d <= %d: OK; upper bounds: F\'\' on [-Q0,Q0] %.4f, F left %.5f, F right %.5f; evaluations %d'
              % ((d1, d2) + tuple(worst) + (stat['ev'],)))
    else:
        assert run_boxes(float(sys.argv[2]))
    print('time %.0f s' % (time.time() - t0))
