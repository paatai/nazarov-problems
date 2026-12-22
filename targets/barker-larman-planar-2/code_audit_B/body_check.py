# Curated by Paata Ivanisvili
# Audit B: takes the corrections found by two_loops.py (both sides of P, all stages) and checks, for the resulting f,
#  (1) that the two departing branches, started deep below all corrections, are back on the unperturbed unstable curve above them;
#  (2) that the zero Fourier mode of the remaining deviation goes to 0 when the number of nodes grows (exactness, no lost constant);
#  (3) the chords of the body dK={(1+iR(u))e^{iu}}, R=U on [0,pi/2], R(u)=L(u-pi/2) on [pi/2,pi], found by intersecting
#      tangent lines of the unit circle with the curve (no use of the reduction formula): l_K(v+pi/2)-l_K(v).
# usage: body_check.py delta zeta0 nstages gap M bits  (the same numbers as for two_loops.py)
import sys, pickle, random, time
_argv = list(sys.argv)
src = open('two_loops.py').read().split("X0 = {c:")[0]
exec(compile(src, 'two_loops_head', 'exec'))
data = pickle.load(open('/tmp/work/stagesB_%s.pkl' % delta, 'rb'))
NUSE = int(sys.argv[7]) if len(sys.argv) > 7 else 99
for c in (1, -1):
    for (X, s0, sh, P, C) in data[c][:NUSE]:
        st = Stage(); st.X = arb(X); st.s0 = arb(s0); st.shift = sh; st.C = arb(C)
        st.P = acb_poly([acb(arb(a), arb(b)) for a, b in P]); stages[c].append(st)
J = len(stages[1]); Xtop = {c: fl(stages[c][0].X) for c in (1, -1)}; Xbot = {c: fl(stages[c][-1].X) + 10 for c in (1, -1)}
print('delta=%s stages used: %d; first window at %.2f, last correction below position %.2f' % (delta, J, Xtop[1], Xbot[1]))

# (1) departing branches
def dep_dev(c, frac):
    """start on side c at time s deep below the corrections, iterate, compare with the unperturbed unstable curve above them"""
    s = arb(Xbot[c] + 12) + arb(frac); u, S = depart(c, s); big = 0
    while True:
        y = m(pi/2 - u) if c == 1 else u; q = m(S - 1) if c == 1 else m(1 - S)
        q0 = -L.w[-c](y) - d2*(4*y).sin(); dev = abs(fl(q - q0)/fl(y)); x = fl(L.X(y, -c))
        if x < Xtop[c] + 3: return dev, big
        big = max(big, dev); u, S = F(u, S)
for c in (1, -1):
    r = [dep_dev(c, str(k/7)) for k in range(7)]
    print('(1) side %+d departing branch: largest relative deviation inside the corrections %.2e, after them %.2e' % (c, max(a[1] for a in r), max(a[0] for a in r)))

# (2) zero mode after the last stage
SDEEP = Xbot[1] + 15
for c in (1, -1):
    for Mn in (24, 96):
        rho, err = window(c, Xbot[c], Mn); print('(2) side %+d nodes %4d: mean of rho %.2e, sup %.2e' % (c, Mn, abs(fl(sum(rho, zero)/Mn)), max(abs(fl(r)) for r in rho)), flush=True)

# (3) the body
class Loop:
    """the loop that departs on side d (=+1: upper loop U, =-1: lower loop L) as a function of a real time T (decreasing distance to arrival)"""
    def __init__(A, d):
        A.d = d; A.s0 = Xbot[d] + 12; A.cache = {}
    def pt(A, T):
        # point F^n(start(s)), T=n-s+s0
        n = int(float(T.mid())) + 1; s = arb(A.s0) + n - T; u, S = depart(A.d, m(s))
        for _ in range(n): u, S = F(u, S)
        return u, S
    def val(A, u):
        """S-coordinate of the loop over u in (0,pi/2)"""
        uf = fl(u)
        # U moves left (u decreasing), L moves right: bracket in T, then secant
        lo = 0.0; hi = 2*A.s0
        sign = -1 if A.d == 1 else 1
        g = lambda T: sign*(A.pt(T)[0] - u)
        for _ in range(12):
            mid = (lo + hi)/2
            if fl(g(arb(mid))) < 0: lo = mid
            else: hi = mid
        a, b = arb(lo), arb(hi); ga, gb = g(a), g(b)
        for _ in range(60):
            t = m(b - gb*(b - a)/(gb - ga)); a, ga = b, gb; b = t; gb = g(b)
            if abs(fl(gb)) < 2.0**(-BITS*0.8): break
        return A.pt(b)[1]
Uc, Lc = Loop(1), Loop(-1)
YMIN = {c: fl(L.Yx(arb(Xbot[c] + 2), c)) for c in (1, -1)}
def R(u):
    n = int(fl(u)//float(fl(pi))); v = m(u - n*pi)
    if fl(v) < fl(pi)/2:
        if fl(v) < YMIN[-1]: return 1 - L.w[-1](v)              # below the last correction: stable curve (error = remaining deviation)
        return Uc.val(v)
    v = m(v - pi/2)
    if fl(pi)/2 - fl(v) < YMIN[1]: return 1 + L.w[1](pi/2 - v)
    return Lc.val(v)
def chord(v):
    """length of K cap L_v: one end is x(v); the other is x(t) with Re(x(t)e^{-iv})=1, t near v-pi/2"""
    h = lambda t: (t - v).cos() - R(t)*(t - v).sin() - 1
    a = m(v - pi/2 - arb('0.05')); b = m(v - pi/2 + arb('0.05')); ga, gb = h(a), h(b)
    for _ in range(25):
        if fl(gb - ga) == 0: break
        t = m(b - gb*(b - a)/(gb - ga)); a, ga = b, gb; b = t; gb = h(b)
        if abs(fl(gb)) < 2.0**(-BITS*0.75): break
    Rt = R(b); Rv = R(v)
    s2 = (b - v).sin() + Rt*(b - v).cos()            # Im(x(t)e^{-iv})
    return m(Rv - s2)
random.seed(5); t0 = time.time(); worst = 0
names = [('generic', arb(repr(random.uniform(0.05, 1.5)))) for _ in range(3)]
for c, nm in ((-1, 'right of P, inside correction'), (1, 'left of P, inside correction')):
    for j in range(J):
        y = L.Yx(stages[c][j].X + 6, c); names.append((nm + ' %d' % (j + 1), m(y) if c == -1 else m(pi/2 - y)))
for c, nm in ((-1, 'right of P, where the last window is glued to the stable curve'), (1, 'left of P, where the last window is glued to the stable curve')):
    for t in ('1.15', '1.4', '1.65'):
        y = m(L.Yx(arb(Xbot[c]) + arb(t), c)); names.append((nm, y if c == -1 else m(pi/2 - y)))
for nm, v in names:
    a = chord(v); b = chord(v + pi/2); df = abs(fl(b - a))
    print('(3) v=%.8f  l_K(v)=%.12f  |l_K(v+pi/2)-l_K(v)|=%.2e   R(v)-R(v+pi/2)=%.3e   [%s] %.0fs' % (fl(v), fl(a), df, fl(R(v) - R(v + pi/2)), nm, time.time() - t0), flush=True)
