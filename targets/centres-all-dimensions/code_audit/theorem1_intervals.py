# Curated by Paata Ivanisvili
# N121, audit of centres-all-dimensions/constructor_A.md, Theorem 1: all numbers of Section 1.6 with intervals (mpmath iv), from the definitions, not from the rounded values of the text.
from mpmath import iv, mp
iv.prec = 100; I = iv.mpf; pi, sq = iv.pi, iv.sqrt; hi = lambda x: I(x.b); lo = lambda x: I(x.a)
gam = lambda k: iv.gamma(I(k)/2)
def const(d):
    n = d-1; ka = sq(2*pi)*(I(1)/2-I(1)/d); De = sq(2/pi)-ka; De = De if De.b > 0 else I(0); assert De.a > 0 or De.b == 0; EG = sq(I(2))*gam(d+1)/gam(d); kp = ka-n*De
    cs = 1-De*d/sq(2*pi); Ds = De*d*EG/2; g = sq(I(2))*gam(n+1)/gam(n); return n, ka, De, EG, kp, cs, Ds, cs+Ds, (1/sq(2*pi)+kp/2)*g, I(1)/2+kp/sq(2*pi)
T = lambda al, kp: (al-iv.atan2(al, I(1))+kp*sq(pi/2)*(sq(1+al*al)-1))/(2*pi)
def case(d, a1, a2, h=I("0.6")):          # a1 <= frak a <= a2 ; returns lower bound of D(h)/rho_m and the upper bound allowed by (1.10)
    n, ka, De, EG, kp, cs, Ds, Cs, c1, c = const(d); assert kp.a > 0 and cs.a > 0; a2 = min(I(a2).b, (Cs/n).b); a2 = I(a2); rb = hi(c/(c1-a2)); assert ((c1-a2)/c).a > h.b and (h*rb).b < 1
    Am = hi(a2*rb); x, y = 0., 50.        # largest |a| with T(|a|) <= A
    for _ in range(60): m = (x+y)/2; x, y = (x, m) if T(I(m), kp).a > Am.b else (m, y)
    A = hi(sq(1+I(y)**2)); l0, l1 = a2/c1, (a2+c*h)/c1; sl = c/c1; J = lambda k: (l1**(k+1)-l0**(k+1))/((k+1)*sl)
    xi = hi(n*(A*J(n-1)+2*rb/(1-h*rb)*J(n))); assert xi.b < h.a; q = hi(xi/(1-rb*(h-xi))); fn = lo(1-rb*q); assert fn.a > 0; f = lo(iv.exp(iv.log(fn)/n)); D = (h*sum((f**j for j in range(n)), I(0))-q)/d
    return dict(rho=rb, absa=y, A=A, xi=xi, q=q, fn=fn, f=f, D=lo(D), bound=hi((Cs/n-I(a1))/cs))
f6 = lambda x: "%.6f" % float(mp.mpf(x.b) if hasattr(x, "b") else x)
v = const(5); print("d=5:", dict(zip("n kappa Delta E|G| kappa' c_* D_* C_* c1 c".split(), [v[0]]+[f6(x) for x in v[1:]])), "C_*/n", f6(v[7]/4), "kappa' sqrt(pi/2)", f6(v[4]*sq(pi/2)))
ok = True
for d, cs in ((5, [("0", "0.15"), ("0.15", "0.28815")]), (6, [("0", "0.2")]), (7, [("0", "0.1667")])):
    for a, b in cs: r = case(d, a, b); good = r["D"].a > r["bound"].b; ok &= good; print("d=%d, %s<=a<=%s:" % (d, a, b), {k: f6(x) for k, x in r.items()}, "contradiction:", good)
bad = [d for d in range(6, 400) if not (lambda r: r["D"].a > r["bound"].b)(case(d, "0", I(1)/(d-1)))]; print("6<=d<400 directly: exceptions", bad)
# the monotone bounds of the text for all d>=6
c16 = const(6)[8]; print("c1(6) =", f6(c16), " kappa sqrt(pi/2) = pi(1/2-1/d) >= pi/3:", f6(pi/3)); rb = 1/(c16-I("0.2")); assert rb.b < 0.6504 and (I("0.2")*I("0.6504")).b < 0.1301 and (1+I("0.1301")/I("0.1666")).b < 1.782 and (I("0.8")/c16).b < 0.4604 and (I("0.84")*I("0.4604")**4).b < 0.0378
xi = I("1.782")*I("0.0378")+2*I("0.6504")/(1-I("0.6")*I("0.6504"))*I("0.0175"); assert xi.b < 0.105; q = I("0.105")/(1-I("0.6504")*I("0.495")); assert q.b < 0.155 and (1-I("0.6504")*I("0.155")).a > 0.89 and ((I("0.534")*5-I("0.155"))/6).a > 0.41
print("d>=6, chain with the rounded numbers of the text: correct;  overall:", ok and not bad)
# how far does the method go?  d=4 with the best h
for h in ("0.3", "0.45", "0.6", "0.8"):
    try: r = case(4, "0", "9", I(h)); print("d=4, h=%s: D/rho >= %s, bound %s" % (h, f6(r["D"]), f6(r["bound"])))
    except AssertionError: print("d=4, h=%s: hypotheses fail" % h)
print("d=4: C_*/n, c1, c, kappa', c_*:", [f6(const(4)[i]/(3 if i == 7 else 1)) for i in (7, 8, 9, 4, 5)])
