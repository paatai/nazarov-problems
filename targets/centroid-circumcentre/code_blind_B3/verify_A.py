"""Curated by Paata Ivanisvili
Rigorous verification of certificate A (d = 3, gamma = c_3, tilts 0 <= alpha <= 3/25), see blind_reconstruction_B3.md, Sections 3-5.
Interval arithmetic: iv.py (outward rounding, mean value form); constants and the arc functions of sector I: python-flint (arb).
In every chart the matrix inequality is divided by its exact zero factor; per box an affine tau and a constant beta >= 0 are chosen in floating point (any choice is allowed) and
the strict inequalities are then checked with intervals. Boxes that fail are divided into four.
Certificate coefficients = the IEEE doubles nearest to the decimals in certA.json.
"""
import json, os, sys, time
import numpy as np
from flint import arb, ctx
from iv import IV, Jet, iv, jet, variables, horner, dn, up
ctx.prec = 100
HERE = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(os.path.join(HERE, "certA.json")))
def of_arb(x): m, r = float(x.mid()), float(x.rad()); return IV(np.float64(np.nextafter(m-r-1e-15*(1+abs(m)), -np.inf)), np.float64(np.nextafter(m+r+1e-15*(1+abs(m)), np.inf)))
# h = cos(phi_c): zero of Q(h) = (phi/2 + sin phi cos phi/2 - h sin phi)/4 - h^3/24, phi = arccos h
def Qh(h): f = h.acos(); return (f/2+f.sin()*h/2-h*f.sin())/4-h**3/24
lo, hi = arb("0.79"), arb("0.80"); assert Qh(lo) > 0 and Qh(hi) < 0
for _ in range(80):
    mid = ((lo+hi)/2).mid()
    if Qh(arb(mid)) > 0: lo = arb(mid)
    elif Qh(arb(mid)) < 0: hi = arb(mid)
    else: break
H_ = lo.union(hi); FC = H_.acos(); M_ = (1-FC.sin())/H_
h, m, al = of_arb(H_), of_arb(M_), of_arb(arb(3)/25); al1c = of_arb(1-arb(3)/25); twelfth = of_arb(arb(1)/12); third = of_arb(arb(1)/3); hinv = of_arb(1/H_); mh = of_arb(M_*H_)
co = {k: np.array(v, float) for k, v in C.items() if k != "alpha1"}
b00 = -iv(np.float64(.125))
for q in co["be1"].ravel(): b00 = b00-iv(np.float64(q))
fl = lambda x: float((x.lo+x.hi)/2)
class Ctx:                                       # constants for interval mode / float mode
    def __init__(s, f): g = fl if f else (lambda x: x); s.h, s.m, s.al, s.ac, s.k12, s.k3, s.hi, s.mh, s.b00, s.f = g(h), g(m), g(al), g(al1c), g(twelfth), g(third), g(hinv), g(mh), g(b00), f
IVC, FLC = Ctx(False), Ctx(True)
def poly2(A, x, z, dx=0, dz=0):
    """sum A_ij x^i z^j or a first derivative"""
    A = np.array(A, float); fx = np.arange(A.shape[0]); fz = np.arange(A.shape[1])
    # derivative coefficients are products of a double and a small integer; they are formed inside the interval arithmetic
    rows = []
    for i in range(dx, A.shape[0]):
        cs = [(A[i, j], (i if dx else 1)*(j if dz else 1)) for j in range(dz, A.shape[1])]; rows.append(horner([mulc(a, k, x) for a, k in cs], z))
    return horner(rows, x)
def mulc(a, k, x): return a*k if not isinstance(x, Jet) else jet(iv(np.float64(a))*iv(np.float64(k)))
sq = lambda x: x*x if not isinstance(x, Jet) else Jet(x.v.sq(), x.c.sq(), x.g1*x.v*2., x.g2*x.v*2.)
def ones(x): return np.ones_like(x) if not isinstance(x, Jet) else jet(iv(np.ones_like(x.v.lo)))

def secII(K, dl, mu, r1, r2, sg):
    s, th = 1.-dl, 1.-mu; a, as_, at = [poly2(co["al1"], s, th, *q) for q in ((0, 0), (1, 0), (0, 1))]; b, bs, bt = [poly2(co["be1"], s, th, *q) for q in ((0, 0), (1, 0), (0, 1))]
    t = s*th*K.h; lin = K.h*.125-t*K.k12; w = 1.+2.*s; A1 = a*s-w*lin; A1s = a+as_*s-2.*lin+w*th*(K.h*K.k12); A1t = at+w*(K.h*K.k12); A2 = b*s+K.b00; A2s = b+bs*s; A2t = bt
    pt = lambda S, T: S*K.m+T*(K.hi-th*K.m); py = lambda S, T: S-T*th; T0 = (dl+mu-dl*mu)*(K.h*.25)
    c = dl*A1s-4.*A1-th*A1t; uv = (dl*(pt(A1s, A1t)+py(A2s, A2t))-A1*(2.*K.m)-2.*A2)*.5; vv = dl*(dl*pt(A2s, A2t)-A2*(2.*K.m))+T0+K.m*K.k12
    B = co["be1"]; nI, nJ = B.shape; G = [ones(s)]; Hh = [0.*ones(s), ones(s)]
    for i in range(1, nI): G.append(G[-1]*s+1.)
    for j in range(2, nJ): Hh.append(Hh[-1]*th+1.)
    Gs = 0.*ones(s); Hs = 0.*ones(s)
    for i in range(nI): Gs = Gs+G[i]*horner([jet(iv(np.float64(q))) if isinstance(s, Jet) else q for q in B[i]], th)
    for j in range(nJ):
        S_ = iv(np.float64(0.))
        for q in B[:, j]: S_ = S_+iv(np.float64(q))
        Hs = Hs+Hh[j]*(S_ if not K.f else fl(S_))
    z = r1*(2.*A2+s*A2s-.25)+2.*s*(r1*Gs+r2*Hs); E = r1*(dl*(2.*A1+s*A1s)-2.*s*A1)+(r1+r2-dl*r2)*(K.h*.25)
    perp = (a*sq(dl)+lin*(3.*s-2.*sq(s)))/(1.-th*K.mh)+T0; e1 = sg*E
    # out = (|x|^2-1)/sg : |x|^2 = s^2 D, D = (1-mh th)^2+h^2 th^2 = 1 - 2 h m mu + h^2 (1+m^2) mu^2 (use (1-mh)^2 + h^2 = 1)
    # conditions: tau (2E + dl r1 tau) >= sg z^2 ; X = c - tau - al b ; Y = vv - e1 - dl^2 tau + (1-al) dl^2 b ; X Y > uv^2 ; perp - e1 - dl^2 (tau + al b) > 0
    return dict(c1a=E, c1b=dl*r1, c1c=sg*sq(z), X=c, Y=vv-e1, e=sq(dl), uv2=sq(uv), pp=perp-e1, out=r2*(mu*(K.h*K.h*(1.+K.m*K.m))-2.*K.mh)-r1*(2.-dl)*(sq(1.-th*K.mh)+sq(th)*(K.h*K.h)))

def secL(K, dl, mu, r1, r2, sg):
    y = 1.-dl; t = -mu; o = ones(y); a, a_ = [poly2(co["al1"][:, :1], y, 0.*o, *q) for q in ((0, 0), (1, 0))]; b, b_ = [poly2(co["be1"][:, :1], y, 0.*o, *q) for q in ((0, 0), (1, 0))]
    l1, l1y, l1t = [poly2(co["L1"], y, t, *q) for q in ((0, 0), (1, 0), (0, 1))]; l2, l2y, l2t = [poly2(co["L2"], y, t, *q) for q in ((0, 0), (1, 0), (0, 1))]; q = dl+mu; rq = r1+r2
    A1 = a*y-(1.+2.*y)*(K.h*.125); A1s = a+a_*y-K.h*.25; c0 = dl*A1s-4.*A1; A2 = b*y+K.b00; A2s = b+b_*y; zII = 2.*A2*(dl-y)+dl*y*A2s-.25
    X = sq(r1)*c0-r2*(rq*(l1*(dl-4.*y)+y*(dl*l1y+mu*l1t))-r1*K.k3); uv = (rq*y*l1+r1*K.k12-r2*y*(l1t*q-l1)-2.*r1*A2+r1*dl*A2s-r2*l2y)*.5; z = r1*zII-r2*(3.*l2+y*l2y-mu*l2t)
    f = l1*q-K.k12; P1 = a*y*sq(dl)+(3.*sq(y)-2.*y*sq(y))*(K.h*.125)-f*mu*y; P1y = a*dl*(1.-3.*y)+a_*y*sq(dl)+y*dl*(K.h*.75)-f*mu-(l1y*q-l1)*mu*y; P1t = f*y-(l1t*q-l1)*mu*y
    e1 = 2.*P1+y*P1y-mu*P1t; T0 = (mu+K.h)*.25; vv = l2-mu*l2t+T0; perp = a*sq(dl)+(3.*y-2.*sq(y))*(K.h*.125)-f*mu+T0
    # tau = e1 + sg^2 tt : tt (2 e1 + sg^2 tt) >= z^2
    return dict(c1a=e1, c1b=sq(sg), c1c=sq(z), X=X, Y=vv-e1, e=sq(sg), uv2=sq(uv), pp=perp-e1, out=sq(y)+sq(mu)-1.)

# --- sector I: r, phi ------------------------------------------------------------------------------------------------------------------------------------------------
C0 = -H_*H_/24-(FC*FC.tan()/4-H_/(2*FC.cos())+FC.sin()**2/8+H_*FC.cos()/4)
def arc(f):                                       # values and derivatives of the functions of phi on the ball f
    S, Co = f.sin(), f.cos(); P1 = (f/2+S*Co/2-H_*S)/(4*Co**2); P1p = ((Co-H_)/4+2*S*P1)/Co; P1pp = ((-S/4+2*Co*P1+2*S*P1p)+P1p*S)/Co; T = S/Co
    P2 = (C0+f*T/4-H_/(2*Co)+S**2/8+H_*Co/4)/Co**2; P2p = (2*S*P2+2*P1/Co+T*(Co-H_)/4)/Co; P2pp = (2*Co*P2+2*S*P2p+2*P1p/Co+2*P1*S/Co**2+(Co-H_)/(4*Co**2)-T*S/4+P2p*S)/Co
    return [(S, Co), (Co, -S), (P1, P1p), (P2, P2p), (P1p, P1pp), (P2p, P2pp), (f/FC, 1/FC)]
TAB = {}
def arc_jets(f):                                  # f: Jet of phi (cells on a dyadic grid are cached)
    L, U, cc = f.v.lo, f.v.hi, f.c.lo; keys = list(zip(L.tolist(), U.tolist(), cc.tolist())); uniq = {}; idx = np.empty(len(keys), int)
    for i, k in enumerate(keys): idx[i] = uniq.setdefault(k, len(uniq))
    rows = []
    for k in uniq:
        if k not in TAB:
            B = arc(arb(k[0]).union(arb(k[1]))); P = arc(arb(k[2])); fs = []
            for (v, g), (c, _) in zip(B, P): v, c, g = of_arb(v), of_arb(c), of_arb(g); fs += [v.lo, v.hi, c.lo, c.hi, g.lo, g.hi]
            # phi/sin phi: increasing, value in [k0/sin k0, k1/sin k1], derivative in [0, 0.4 phi] on [0, 0.66]
            q0 = of_arb(arb(max(k[0], 0.))/arb(max(k[0], 0.)).sin()) if k[0] > 1e-6 else IV(np.float64(1.)); q1 = of_arb(arb(k[1])/arb(k[1]).sin()) if k[1] > 1e-6 else IV(np.float64(1.0000001)); qc = of_arb(arb(k[2])/arb(k[2]).sin()) if k[2] > 1e-6 else IV(np.float64(1.), np.float64(1.0000001))
            fs += [q0.lo, q1.hi, qc.lo, qc.hi, 0., up(.4*max(k[1], 0.))]; TAB[k] = [float(q) for q in fs]
        rows.append(TAB[k])
    R = np.array(rows)[idx]; z = iv(np.zeros(len(L))); return [Jet(IV(R[:, 6*q], R[:, 6*q+1]), IV(R[:, 6*q+2], R[:, 6*q+3]), z, IV(R[:, 6*q+4], R[:, 6*q+5])) for q in range(8)]
def arc_float(f):
    hh, fc = fl(h), float(FC.mid()); S, Co = np.sin(f), np.cos(f); P1 = (f/2+S*Co/2-hh*S)/(4*Co**2); P1p = ((Co-hh)/4+2*S*P1)/Co; T = S/Co; P2 = (float(C0.mid())+f*T/4-hh/(2*Co)+S**2/8+hh*Co/4)/Co**2; P2p = (2*S*P2+2*P1/Co+T*(Co-hh)/4)/Co
    return [S, Co, P1, P2, P1p, P2p, f/fc, np.where(np.abs(f) > 1e-6, f/np.where(np.abs(f) > 1e-6, S, 1), 1.)]
FCI = of_arb(1/FC)
def secI(K, r, f):
    S, Co, P1, P2, P1p, P2p, x, fs = arc_jets(f) if isinstance(f, Jet) else arc_float(f); dl = 1.-r; o = ones(r); fci = FCI if not K.f else fl(FCI)
    # exact polynomials (d = 3): E = 5 r^2 - 4 r^3 ; E/r ; (2E + rE')/(1-r) = 20 r^2 ; (E/r - r)/(1-r) = 4 r ; (1 - E/r)/(1-r) = 1 - 4 r
    # Q0 = (1-r)^2 (1+2r) ; (2 Q0 + r Q0')/(1-r) = 2 + 2 r - 10 r^2 ; Q0'/(1-r) = -6 r
    # D1 = ((h/8 - h r/12)(3 r^2 - 2 r^3) - (h/24) E)/(r (1-r)^2) = h r/6 ; D2 = (-1/8 + r/12 + E/24 + Q0/8)/(r (1-r)^2) = 1/12 ; D3 = -2
    er = 5.*r-4.*sq(r); re = 20.*sq(r); a0, a0r = [poly2(co["al1"], r, o, *q) for q in ((0, 0), (1, 0))]; b0, b0r = [poly2(co["be1"], r, o, *q) for q in ((0, 0), (1, 0))]
    aR, aRr = a0+r*(K.h*third_h(K)), a0r+K.h*third_h(K); bR, bRr = b0-2.*K.b00+K.k12, b0r
    xx = sq(x); w, wx = 1.-xx, -2.*x; a_, a_r, a_z = [poly2(co["alI"], r, xx, *q) for q in ((0, 0), (1, 0), (0, 1))]; b, br, bz = [poly2(co["beI"], r, xx, *q) for q in ((0, 0), (1, 0), (0, 1))]
    # alI(r,x) = x a_(r,x^2), beI(r,x) = b(r,x^2)
    a, ar, ax = x*a_, x*a_r, a_+2.*xx*a_z; bx = 2.*x*bz
    aI, aIr, aIf = aR*x+a*w, aRr*x+ar*w, (aR+a*wx+ax*w)*fci; bI, bIr, bIf = bR*xx+b*w, bRr*xx+br*w, (2.*x*bR+b*wx+bx*w)*fci
    g1 = 1.-3.*r; rd = r*dl; Ga, Gb = aI*g1+aIr*rd, bI*g1+bIr*rd; z0 = K.b00-.125; rq = 2.+2.*r-10.*sq(r)
    uu = Ga*S+aIf*(Co*dl)+20.*S*P1*r+(Co*(4.*r)+(1.-4.*r)*K.h)*.25; e1 = r*(aI*(2.*dl+g1)+aIr*rd)+P1*re; z = r*(bI*(2.*dl+g1)+bIr*rd)+P2*re+rq*z0
    uv = (Ga*Co-aIf*(S*dl)+Gb*S+bIf*(Co*dl)+20.*(Co*P1+S*P2)*r-6.*S*r*z0)*.5
    vv = dl*(Gb*Co-bIf*(S*dl))+Co*P2*(10.*r-12.*sq(r))-S*P2p*er-6.*Co*dl*r*z0+(K.h-r*Co)*.25
    # psi1/rho + (h-t)/4 = E/r Lam + (1-r) pp0, Lam = Psi1/sin(phi) + (h - cos phi)/4 >= 0 (Lemma 6), and 1/(1-r) >= 1 + r + ... + r^59
    pp = ((1.-4.*r)*K.h+4.*Co*r)*.25+dl*(aR+a_*w)*fci*fs; geo = horner([o]*60, r)
    pp = pp+er*geo*lam_term(P1, S, Co, K)
    # tau^2 >= e1^2 + z^2 ; X = uu - tau - al b ; Y = vv - dl tau + (1-al) dl b ; X Y > dl uv^2 ; pp - tau - al b > 0
    return dict(I=True, sqr=sq(e1)+sq(z), X=uu, Y=vv, e=dl, uv2=dl*sq(uv), pp=pp)
def lam_term(P1, S, Co, K):                      # Lam on cells with phi >= 0.02, 0 (a valid lower bound) on the other cells
    if K.f: return np.where(S > .02, P1/np.where(S > .02, S, 1)+(K.h-Co)*.25, 0.)
    g = S.v.lo > .02; one_ = iv(np.where(g, 0., 1.)); S1 = Jet(S.v+one_, S.c+one_, S.g1, S.g2); J = P1/S1+(K.h-Co)*.25; k = np.where(g, 1., 0.); return J*iv(k)
def third_h(K): return sixth if not K.f else 1/6
sixth = of_arb(arb(1)/6)

def tau_float(q):
    if "I" in q: return np.sqrt(np.maximum(q["sqr"], 0))
    A, B, Cc = q["c1a"], q["c1b"], q["c1c"]; R = np.sqrt(np.maximum(A*A+B*Cc, 0)); D = A+R; return np.where(D > 1e-14, Cc/np.where(D > 1e-14, D, 1), 0.)
def beta_float(q, t):
    I = "I" in q; a, e = .12, q["e"]; X, Y, U = q["X"]-t, q["Y"]-e*t, q["uv2"]; P = q["pp"]-(t if I else e*t); ep = 1. if I else e
    F = lambda b: np.minimum(np.minimum(X-a*b-U/np.maximum(Y+.88*e*b, 1e-12), .5*(P-a*ep*b)), Y+.88*e*b)
    lo, hi = 0*X, np.full(len(X), 60.)
    for _ in range(60): u, v = lo+(hi-lo)*.382, lo+(hi-lo)*.618; g = F(u) < F(v); lo, hi = np.where(g, u, lo), np.where(g, hi, v)
    b = (lo+hi)/2; return np.where(F(0*b) >= F(b), 0., b)

def run(name, fun, chart, box, skip=None, n0=32, depth=9, budget=600.):
    """chart(x1,x2) -> arguments of fun"""
    t0 = time.time(); (a1, b1), (a2, b2) = box; g1, g2 = np.linspace(a1, b1, n0+1), np.linspace(a2, b2, n0+1); c1, c2 = [q.ravel() for q in np.meshgrid((g1[1:]+g1[:-1])/2, (g2[1:]+g2[:-1])/2)]; r1 = np.full(len(c1), (b1-a1)/n0/2); r2 = np.full(len(c1), (b2-a2)/n0/2); tot = 0; disc = 0; worst = 9.
    for lev in range(depth+1):
        fail = []; bad = np.zeros(6, int)
        for k in range(0, len(c1), 20000):
            u1, u2, s1, s2 = c1[k:k+20000], c2[k:k+20000], r1[k:k+20000]*(1+1e-12)+1e-15, r2[k:k+20000]*(1+1e-12)+1e-15
            F0 = lambda p, q: fun(FLC, *chart(FLC, p, q)); q0 = F0(u1, u2); ta = tau_float(q0); e_ = 1e-6; tx, ty = (tau_float(F0(u1+e_, u2))-tau_float(F0(u1-e_, u2)))/(2*e_), (tau_float(F0(u1, u2+e_))-tau_float(F0(u1, u2-e_)))/(2*e_)
            kap = np.zeros(len(u1))
            for g, l in ((1, 1), (1, -1), (-1, 1), (-1, -1)): kap = np.maximum(kap, tau_float(F0(u1+g*s1, u2+l*s2))-(ta+g*s1*tx+l*s2*ty))
            ta = np.maximum(ta+1.5*kap+2e-6+.02*(s1+s2)**2, 1e-6+np.abs(tx)*s1*1.0001+np.abs(ty)*s2*1.0001)
            J1, J2 = variables(u1, s1, u2, s2); Q = fun(IVC, *chart(IVC, J1, J2)); L = lambda q: q.enc(s1, s2).lo; I = "I" in Q; Bq = iv(1.) if I else None
            affine = lambda ta: Jet(IV(dn(dn(ta-np.abs(tx)*s1*1.0001-np.abs(ty)*s2*1.0001)), up(up(ta+np.abs(tx)*s1*1.0001+np.abs(ty)*s2*1.0001))), iv(ta), iv(tx), iv(ty))
            cond1 = lambda T: sq(T)-Q["sqr"] if I else T*(2.*Q["c1a"]+Q["c1b"]*T)-Q["c1c"]
            for _ in range(4):                               # raise tau until tau^2 >= |eta|^2 is certified on the box
                low = L(cond1(affine(ta))); slope = 2*ta if I else 2*np.asarray(q0["c1a"])+2*np.asarray(q0["c1b"])*ta; ta = np.where(low < 0, ta+1.3*np.maximum(-low, 0)/np.maximum(slope, 1e-3)+1e-9, ta)
            if not I:                                        # near a zero of eta: a constant tau instead of an affine one
                b0_, a0_ = L(Q["c1b"]), L(Q["c1a"]); k_ = (L(cond1(affine(ta))) < 0) & (b0_ > 1e-3)
                tc = np.sqrt(np.maximum(-L(-Q["c1c"]), 0)/np.where(k_, b0_, 1))*1.000001+2*np.maximum(-a0_, 0)/np.where(k_, b0_, 1)+1e-7; ta, tx, ty = np.where(k_, tc, ta), np.where(k_, 0., tx), np.where(k_, 0., ty)
            T = affine(ta); be = beta_float(q0, ta)*(1-1e-9); B = jet(iv(be))
            pos = T.v.lo > 0
            c_1 = cond1(T); X = Q["X"]-T-B*al; Y = Q["Y"]-Q["e"]*T+Q["e"]*B*al1c; D = X*Y-Q["uv2"]; P = Q["pp"]-(T+B*al if I else Q["e"]*(T+B*al))
            v = [L(c_1), L(X), L(Y), L(D), L(P)]; bad = bad+np.array([(~pos).sum(), (v[0] < 0).sum(), (v[1] <= 0).sum(), (v[2] <= 0).sum(), (v[3] <= 0).sum(), (v[4] <= 0).sum()]); ok = pos & (v[0] >= 0) & (v[1] > 0) & (v[2] > 0) & (v[3] > 0) & (v[4] > 0)
            if "out" in Q: o = L(Q["out"]) > 0; disc += int((o & ~ok).sum()); ok |= o
            if skip is not None: ok |= skip(u1, u2, s1, s2)
            if ok.any(): worst = min(worst, float(np.min(np.where(ok & (v[3] > 0), v[3], 9))))
            tot += len(u1); f = ~ok; fail.append((u1[f], u2[f], s1[f], s2[f]))
        F = [np.concatenate(q) for q in zip(*fail)]
        if os.environ.get("PROGRESS"): print("   ", name, "fails by condition", bad.tolist(), "level", lev, "boxes", len(c1), "failed", len(F[0]), "%.0fs" % (time.time()-t0), [(round(float(a), 3), round(float(b), 3)) for a, b in list(zip(F[0], F[1]))[::max(1, len(F[0])//5)]], flush=True)
        if len(F[0]) == 0: print("%-4s VERIFIED: %d boxes, %d outside the domain, depth %d, smallest lower bound of det %.1e (%.0fs)" % (name, tot, disc, lev, worst, time.time()-t0), flush=True); return True
        if lev == depth or time.time()-t0 > budget: break
        h1, h2 = F[2]/2, F[3]/2; c1 = np.concatenate([F[0]+a*h1 for a in (1, 1, -1, -1)]); c2 = np.concatenate([F[1]+a*h2 for a in (1, -1, 1, -1)]); r1 = np.tile(h1, 4); r2 = np.tile(h2, 4)
    print("%-4s FAILED at level %d: %d boxes left, e.g." % (name, lev, len(F[0])), [(round(float(a), 5), round(float(b), 5)) for a, b in list(zip(F[0], F[1]))[::max(1, len(F[0])//6)]], "(%.0fs)" % (time.time()-t0), flush=True); return False
near = lambda u1, u2, s1, s2: (u1+s1 <= .25) & (u2+s2 <= .25)
one = lambda x: ones(x)
CH = dict(
    II=(secII, lambda K, a, b: (a, b, a, b, one(a)), ((0, 1), (0, 1)), near), IIa=(secII, lambda K, l, u: (l*u, u, l, one(l), u), ((0, 1), (0, .2500001)), None),
    IIb=(secII, lambda K, a, l: (a, l*a, one(l), l, a), ((0, .2500001), (0, 1)), None), O=(secII, lambda K, l, u: (-(l*u), u, -l, one(l), u), ((0, .5), (0, 1)), None),
    L=(secL, lambda K, a, b: (a, b, a, b, one(a)), ((0, 1), (0, 1)), near), La=(secL, lambda K, l, u: (l*u, u, l, one(l), u), ((0, 1), (0, .2500001)), None), Lb=(secL, lambda K, a, l: (a, l*a, one(l), l, a), ((0, .2500001), (0, 1)), None),
    I=(secI, lambda K, r, f: (r, f), ((0, 1), (0, float((FC.mid()))+1e-12)), None))
if __name__ == "__main__":
    print("h in [%.17g, %.17g], gamma = 3h/4 = %.15f" % (h.lo, h.hi, .75*fl(h))); names = sys.argv[1].split(",") if len(sys.argv) > 1 else list(CH); res = {}
    for n in names: fun, ch, bx, sk = CH[n]; res[n] = run(n, fun, ch, bx, sk)
    print("ALL VERIFIED" if all(res.values()) else "NOT COMPLETE", res)
