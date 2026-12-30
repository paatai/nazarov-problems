# Curated by Paata Ivanisvili
"""RIGOROUS proof of the cubic transport variant, main.tex l. 2401-2407:  n e >= sum_i P_3(d_i), P_3(t)=3t+.16t^2+4t^3, d_i = eigenvalues of D_0,
 with the 20 own weights of transport_cubic.json (found by linear programming).  Notation:
 H=(x^i-b^i)_+/i, U=(x^(2i+1)-b^(2i+1))_+/((2i+1)x) ; family 1: cost (1-x)_+^2, lam=1 ; family 2: cost (H-lam(x-1))^2/(1+t(x-1)) ;
 q0=x-1-log x+sum om (H^2-U/2-cost), B0=sum om lam^2.   For every d-interval numbers b,c>0,m are proposed by a small linear programme (floating point) and then
 (1) q0(x)>=b(x-1)+c(x-1)^2-m for all x>0 and (2) F(d)=-b d+c(6d-2d^2)-m+B0 d^2-2d-.16d^2-4d^3>=0 (F is concave: end points) are proved in ball arithmetic.
usage: python3 transport_cubic_proof.py"""
import numpy as np, json, os, time
from scipy.optimize import linprog
from flint import arb, ctx
ctx.prec = 100
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'transport_cubic.json')))['weights']; act = [(float(o), (int(c[0]), int(c[1]), float(c[2]), float(c[3]), float(c[4]))) for o, c in W]
def terms(x, typ, i, b, lam, t):
    H = np.where(x > b, (x**i-b**i)/i, 0.0); U = np.where(x > b, (x**(2*i+1)-b**(2*i+1))/((2*i+1)*x), 0.0)
    cost = np.where(x < 1, (1-x)**2, 0.0) if typ == 1 else (H-lam*(x-1))**2/(1+t*(x-1))
    return H*H-U/2-cost
xs = np.concatenate([np.geomspace(1e-7, .02, 60), np.linspace(.021, 4, 4000), np.geomspace(4.01, 3e3, 200)]); xs = xs[np.abs(xs-1) > 1e-9]; s1 = xs-1
q0f = s1-np.log(xs)+sum(o*terms(xs, *c) for o, c in act); B0f = sum(o*c[3]**2 for o, c in act)
cuts = [0, .003, .006, .010, .016, .025, .040, .065, .105, .16, .24, .35, .42, .5, .6, .7, .85, 1.0]; nI = len(cuts)-1; bcm = []
sc = 1/(s1**2+1e-3)
for k in range(nI):                            # unknowns b,c,m,delta : q0>=b s+c s^2-m+delta s^2/(1+.01 s^2), F>=0 at the end points
    R = np.column_stack([s1, s1**2, -np.ones_like(s1), s1**2/(1+.01*s1**2)])*sc[:, None]; rhs = q0f*sc
    dd = np.array(cuts[k:k+2]) if k else np.array([cuts[1]]); R2 = np.column_stack([dd, -(6*dd-2*dd**2), np.ones_like(dd), 1e-6*dd]); r2 = B0f*dd**2-(2*dd+.16*dd**2+4*dd**3)-1e-7*dd
    z = linprog([0, 0, 0, -1.0], A_ub=np.concatenate([R, R2]), b_ub=np.concatenate([rhs, r2]), bounds=[(0, 0) if k == 0 else (None, None), (0, None), (0, 0) if k == 0 else (0, None), (None, .05)], method='highs')
    bcm.append([float(t) for t in z.x[:3]]); print('   d in [%g,%g]  b,c,m = %.6f %.6f %.6f  margin %.5f' % (cuts[k], cuts[k+1], *z.x), flush=True)
Q = arb; pre = [(Q(o), c, Q(c[2]), Q(c[2])**c[1], Q(c[2])**(2*c[1]+1), Q(c[3]), Q(c[4])) for o, c in act]
def ball(a, b): return arb((a+b)/2, (b-a)/2*(1+1e-12)+1e-300)
def pos(z): return arb(0) if z <= 0 else (z if z >= 0 else ball(0.0, max(0.0, float(z.upper())*(1+1e-15))))
def val(x, bcm3):
    """enclosure of q0(x)-b(x-1)-c(x-1)^2+m and of its derivative on the ball x (away from thresholds the function is smooth)"""
    s = x-1; f = s-x.log(); g = 1-1/x
    for o, c, bb, bi, bu, lam, t in pre:
        i = c[1]
        if x <= bb: H = U = h1 = u1 = arb(0)
        else:
            xi = x**i; xu = xi*xi*x; H = pos((xi-bi)/i); U = pos((xu-bu)/((2*i+1)*x)); h1 = xi/x; u1 = xi*xi/x-U/x
            if not x > bb: h1 = pos(h1).union(arb(0)); u1 = u1.union(arb(0))
        if c[0] == 1:
            z = pos(1-x); f += o*(H*H-U/2-z*z); g += o*(2*H*h1-u1/2+2*z)
        else:
            W = 1+t*s; J = H-lam*s; f += o*(H*H-U/2-J*J/W); g += o*(2*H*h1-u1/2-(2*J*(h1-lam)*W-J*J*t)/(W*W))
    b_, c_, m_ = bcm3; return f-b_*s-c_*s*s+m_, g-b_-2*c_*s
def bis(par, a, b, lim=60000):
    """positivity on [a,b]: direct enclosure or mean value form (the function is C^1 between and Lipschitz across thresholds)"""
    st = [(a, b)]; cnt = 0
    while st:
        a, b = st.pop(); cnt += 1; x = ball(a, b); f, g = val(x, par)
        if f > 0: continue
        mid = (a+b)/2; f0, _ = val(arb(mid), par)
        if f0+g*(x-arb(mid)) > 0: continue
        if cnt > lim or b-a < 1e-12: return False, (a, b), cnt
        st += [(mid, b), (a, mid)]
    return True, None, cnt
B0 = sum((o*lam*lam for o, c, bb, bi, bu, lam, t in pre), arb(0)); allok = True; X1 = 60.0; t0 = time.time()
Fd = lambda d, p: -p[0]*d+p[1]*(6*d-2*d*d)-p[2]+B0*d*d-2*d-Q(16)/100*d*d-4*d**3
for k in range(nI):
    p = [Q(z) for z in bcm[k]]; assert p[1] > 0 and -4*p[1]+2*B0-Q(32)/100 < 0
    if k == 0:                                  # b=m=0 ; near 1 all H=U=0 and x-1-log x>=(x-1)^2(1/2-eta/3)
        p = [arb(0), p[1], arb(0)]; eta = arb(1)/64; ok0 = all(bb > 1+eta for _, _, bb, *_ in pre) and Q(1)/2-eta/3-sum((o*lam*lam/(1-t*eta) for o, c, bb, bi, bu, lam, t in pre), arb(0))-p[1] > 0
        r = [bis(p, 1e-7, 1-1/64), bis(p, 1+1/64, X1)]; dq = bool(6*p[1]-2+(B0-2*p[1]-Q(16)/100)*Q(cuts[1])-4*Q(cuts[1])**2 >= 0)      # F(d)/d is decreasing
        r = (bool(ok0) and r[0][0] and r[1][0], (r[0][1], r[1][1]), r[0][2]+r[1][2])
    else: r = bis(p, 1e-7, X1); dq = bool(Fd(Q(cuts[k]), p) >= 0) and bool(Fd(Q(cuts[k+1]), p) >= 0)
    # x<=1e-7: H=U=0, costs <= om (family 1) and om lam^2/(1-t) (family 2)
    lo = -Q(1e-7).log()-1-sum((o*lam*lam/(1-t) for o, c, bb, bi, bu, lam, t in pre), arb(0))-abs(p[0])-p[1]-abs(p[2]) > 0
    # x>=60 (b<=6 in family 1, b<=3.5, t>=1/2, i<=3 in family 2): every term is >=0, and the terms with i=2 are >= .13 om x^4 >= 468 om x^2
    hi = 468*sum((o for o, c, *_ in pre if c[0] == 2 and c[1] == 2), arb(0)) > abs(p[0])+p[1]+abs(p[2]) and all((c[0] == 1 and c[2] <= 6) or (c[0] == 2 and c[2] <= 3.5 and c[4] >= .5 and c[3] <= 1.7) for _, c, *_ in pre)
    print('   d in [%g,%g]: q0 bound on [1e-7,60]' % (cuts[k], cuts[k+1]), r, ' x<1e-7:', bool(lo), ' x>60:', bool(hi), ' d-inequality:', dq, flush=True); allok = allok and r[0] and bool(lo) and bool(hi) and dq
print('CUBIC VARIANT n e >= sum P3(d_i):', 'PROVED' if allok else 'NOT PROVED', ' time %.1f' % (time.time()-t0))
