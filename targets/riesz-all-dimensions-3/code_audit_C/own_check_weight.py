# Curated by Paata Ivanisvili
# Hostile audit of constructor_C.md, Theorem 1(ii), Lemma 4.
# Independent rigorous check (ball arithmetic, outward rounding everywhere) of
#   (*)  N(u,c) <= (1/2) w(u) J(u,c)      for lambda>=3, u>0, |c|<=1,
# written from (4.4) and Steps 1-3 of the text, not from the formula for ghat.
# Unknowns: z=hu in [z0,z1], x=1/(lambda+1) in [0,1/4], h=(lambda+1)/2, t=u/2=zx.
# After Steps 1-3:  N/(J/2) <= h*B,  so (*) follows from  B*z^{3/2} <= g(z)*z^{3/2}.
# Here B is evaluated as  exp(log B)  with
#   log(cosh z-1) + (lambda+1/2) log(1-tanh(t)/T) computed WITHOUT the inequality 1-w<=exp(-w) of Step 4 for x>=x_min,
# and with the text's bound (ghat) for 0<=x<=x_min.  So the two programs share only Steps 1-3.
from flint import arb, ctx
import sys
ctx.prec = 100
E = arb(1).exp(); PI = arb.pi()

def hull(a, b):
    return a.union(b)

def T(z):
    return (z.sinh() - z)/(z.cosh() - 1)

def B32_direct(z0, z1, x0, x1):
    """enclosure of z^{3/2} B on the box, B as at the end of Step 3 (x>0)"""
    z = hull(z0, z1); x = hull(x0, x1)
    lam_half = (1 - arb(3)*x/2)/x            # lambda-1/2
    lam = (1 - x)/x
    Tz = hull(T(z0), T(z1))                  # T increasing
    t0 = z0*x0; t1 = z1*x1
    th = hull(t0.tanh(), t1.tanh())
    tau_lo = (t0.tanh()/T(z1)); tau_hi = (t1.tanh()/T(z0))
    if not (tau_lo < 1):                     # then N=0 on the whole box
        return None
    # upper bound of (1-tau)^(lambda+1/2) * (cosh z -1): decreasing in tau; use tau_lo
    one = 1 - tau_lo
    # exponent lambda+1/2 = 1/x-1/2, smallest at x1 (one<1)
    expo_lo = 1/x1 - arb(1)/2
    logpow = expo_lo*one.log()
    lead = (2/(E*PI.sqrt()))*(z1.cosh() - 1)*logpow.exp()
    fac = lam.sqrt()/lam_half*(1/tau_lo).sqrt()
    br = 1 + 2/(E*lam_half*tau_lo)
    er = (lam*tau_lo).sqrt().erf()
    return lead*fac*br/er*z.sqrt()

def tanhc(t):
    return arb(1) if t == 0 else t.tanh()/t
def lcc(t):
    return arb(0) if t == 0 else t.cosh().log()/t
def exc(t):
    return arb(1) if t == 0 else (2*t).expm1()/(2*t)

def B32_text(z0, z1, x0, x1):
    """z^{3/2} ghat(z,x) (text), evaluated by monotone pieces with outward rounding; allows x0=0"""
    z = hull(z0, z1); x = hull(x0, x1)
    t0 = z0*x0; t1 = z1*x1
    if x0 == 0: t0 = arb(0)
    tc = hull(tanhc(t0), tanhc(t1)); lc = hull(lcc(t0), lcc(t1)); ec = hull(exc(t0), exc(t1)); t = hull(t0, t1)
    Tz = hull(T(z0), T(z1))
    c = (1 - x).sqrt()/(1 - arb(3)*x/2)
    r = z*(1 - x/2)
    ex = t/2 - r*lc - r*ec*(1/Tz - 1)
    v = (1 - (-z).exp())**2*Tz.sqrt()*c/tc.sqrt()*ex.exp()/(E*PI.sqrt())
    v = v*(1 + 2/E*Tz/(z*(1 - arb(3)*x/2)*tc))/(z*(1 - x)*tc/Tz).sqrt().erf()
    return v

def g32_lower(z0, z1):
    """lower bound of z^{3/2} g(z) on [z0,z1]"""
    c0 = arb(23)/100
    if z0 >= 8: return c0
    if z1 <= 8:
        return c0*(z0/8)**(arb(3)/2)*(arb(5)/2 - 3*z1/16)
    return None

def verify(fun, zs, xs, name):
    stack = []
    for i in range(len(zs) - 1):
        for j in range(len(xs) - 1):
            stack.append((zs[i], zs[i+1], xs[j], xs[j+1]))
    n = 0
    while stack:
        z0, z1, x0, x1 = stack.pop(); n += 1
        ok = False
        G = g32_lower(z0, z1)
        v = fun(z0, z1, x0, x1)
        if v is None: ok = True
        elif G is not None and v < G: ok = True
        if ok: continue
        if n > 6000000 or ((z1 - z0) < arb(2)**-30 and (x1 - x0) < arb(2)**-34):
            print(name, "FAIL near", z0, z1, x0, x1, v, G); return False
        if (z1 - z0) > 8*(x1 - x0):
            m = (z0 + z1)/2; m = m.mid()
            stack += [(z0, m, x0, x1), (m, z1, x0, x1)]
        else:
            m = ((x0 + x1)/2).mid()
            stack += [(z0, z1, x0, m), (z0, z1, m, x1)]
    print(name, "verified, boxes", n); return True

Z = [arb(k)/8 for k in range(4, 97)] + [arb(12) + arb(k)/2 for k in range(1, 57)]      # exact dyadic points, [1/2,40]
XM = arb(1)/64
ok1 = verify(B32_direct, Z, [XM] + [arb(k)/64 for k in range(2, 17)], "direct B, x in [1/64,1/4], z in [1/2,40]:")
ok2 = verify(B32_text, Z, [arb(0), XM/4, XM/2, XM], "text ghat, x in [0,1/64], z in [1/2,40]:")
ok3 = verify(B32_text, Z, [arb(k)/64 for k in range(0, 17)], "text ghat, x in [0,1/4], z in [1/2,40]:")
Om = arb(23)/100*arb(15)/4/arb(8).sqrt()
print("Omega =", Om, "< 0.305:", Om < arb(305)/1000)
sys.exit(0 if (ok1 and ok2 and ok3) else 1)
