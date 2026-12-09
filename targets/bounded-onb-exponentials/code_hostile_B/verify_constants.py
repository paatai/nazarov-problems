"""Hostile audit B: interval-arithmetic (python-flint arb, 200 bits) check of every numerical constant
in the proof of Theorem B1 and Proposition B2 of constructor_B.md.  Writes verify_constants.txt."""
import os
from flint import arb, ctx

ctx.prec = 200
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_constants.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")

pi = arb.pi()
def a_of(d):
    d = arb(d)
    return (2 / pi) * ((1 / (d / 4).tan()).log() + d + (2 * d / (d / 2).sin()).sqrt())
def bL(L):
    L = arb(L); return (1 - 1 / (L * L)) ** arb("-0.5")
def mM14(L):
    L = arb(L); return (2 / (pi * L).sqrt()) * (1 - 1 / (L * L)) ** arb("0.125")
def kap_bound(v):
    v = arb(v); return (4 / pi) * (v.asin() - v * (1 - v * v).sqrt())
def s(x, n=8):
    return x.str(n, radius=False)

say("== below regime (L = 1.24, D <= 1.17(n+1)) ==")
theta = arb("0.62") * arb("1.17")
r = (1 - (1 - theta * theta).sqrt()) / theta
say(f"theta = 0.62*1.17 = {s(theta)};  r = (1 - sqrt(1-theta^2))/theta = {s(r, 10)}  (doc: 0.429656)")
say(f"check r = theta/(2 - theta r): {s(theta / (2 - theta * r), 10)}")
tail = 1 / (1 - r) + r / (3 * (1 - r) ** 2)
say(f"1/(1-r) + r/(3(1-r)^2) = {s(tail, 10)}  (doc: 2.19361)")
b124 = bL("1.24")
say(f"b_1.24 = {s(b124, 10)}  (doc: 1.69119);  b_1.24^(1/2) = {s(b124.sqrt(), 8)}")
Bb = b124 * tail
say(f"sup_I|g| bound = b_L * tail = {s(Bb, 10)}  (doc: < 3.7098)  -> holds: {bool(Bb < arb('3.7098'))}")
q = mM14("1.24")
say(f"(m_L M_L)^(1/4), L = 1.24: {s(q, 10)}  (doc: 0.88858)")
say(f"C_below = max(b^(1/2), B*(mM)^(1/4)) = max({s(b124.sqrt(), 6)}, {s(Bb * q, 8)})  (doc: < 3.30)")
say("(mu^2 - 1/4)^(1/2)/mu at mu = 3: " + s(((arb(9) - arb("0.25")).sqrt()) / 3, 6) + "  (doc: >= 0.98)")

say("\n== above regime (L = 3, D >= 1.17(n+1)) ==")
phi0 = (arb(1) / 3).acos()
vmax = 1 / (arb("1.5") * arb("1.17"))
say(f"phi0 = arccos(1/3) = {s(phi0, 10)};  v_max = 1/1.755 = {s(vmax, 10)}  (doc: v <= 0.5698)")
for d in ("0.625", "0.624", "0.623", "0.62", "0.6"):
    sd = (phi0 - arb(d)).sin()
    say(f"  delta = {d}: sin(phi0 - delta) = {s(sd, 8)} ; >= 1/1.755 ? {bool(sd > vmax)} ;  a(delta) = {s(a_of(d), 8)} ; a < 2.86 ? {bool(a_of(d) < arb('2.86'))}")
dstar = phi0 - vmax.asin()
say(f"largest admissible delta: phi0 - arcsin(1/1.755) = {s(dstar, 8)}")
# (n-1)/Lam at D = 1.17(n+1): (n-1)/(1.755(n+1)); first n where it exceeds sin(phi0 - 0.625)
s625 = (phi0 - arb("0.625")).sin()
nfail = None
for n in range(2, 100000):
    if arb(n - 1) / (arb("1.755") * (n + 1)) > s625:
        nfail = n; break
say(f"with delta = 0.625, condition (3.1) [Lam sin(phi0-delta) >= n-1] fails at D = 1.17(n+1) for all n >= {nfail}")
# Watson term
LamMin = arb("1.755") * 3
J = (2 / (pi * LamMin)).sqrt() * (1 - vmax * vmax) ** arb("-0.25")
say(f"Watson: (2/(pi*5.265))^(1/2)(1-v^2)^(-1/4) = {s(J, 8)}  (doc: <= 0.3836) holds: {bool(J < arb('0.3836'))}")
b3 = arb(9) / 8
b3 = b3.sqrt()
say(f"b_3 = {s(b3, 8)}")
S_doc = arb("2.86") + 2 * arb("0.3836") * b3
say(f"2.86 + 2*0.3836*b_3 = {s(S_doc, 8)}  (doc: < 3.673) holds: {bool(S_doc < arb('3.673'))}")
S_exact625 = a_of("0.625") + 2 * J * b3
S_exact62 = a_of("0.62") + 2 * J * b3
say(f"a(0.625) + 2*J*b_3 = {s(S_exact625, 8)};  a(0.62) + 2*J*b_3 = {s(S_exact62, 8)}")
kb = kap_bound(vmax)
say(f"(4/pi)(arcsin v - v sqrt(1-v^2)) at v = 1/1.755: {s(kb, 8)}  (doc: <= 0.1754) holds: {bool(kb < arb('0.1754'))}")
kb2 = kap_bound("0.5698")
say(f"   same at v = 0.5698: {s(kb2, 8)}")
kap = 1 - kb
say(f"kappa >= {s(kap, 8)}  (doc: 0.8246)")
for lab, S in (("doc numbers 2.86/0.3836", S_doc), ("delta = 0.62 exact", S_exact62)):
    g = (1 + S) / kap.sqrt()
    say(f"  [{lab}] sup_I|g| <= (1 + {s(S, 6)})/kappa^(1/2) = {s(g, 8)} ; C = g*(m3M3)^(1/4) = {s(g * mM14(3), 8)}")
g_doc = (1 + arb("3.673")) / arb("0.8246").sqrt()
say(f"doc chain: (1+3.673)/0.8246^(1/2) = {s(g_doc, 8)} (doc < 5.147); x {s(mM14(3), 8)} = {s(g_doc * mM14(3), 8)} (doc < 3.305)")
say(f"(9/8)^(1/4) = {s((arb(9) / 8) ** arb('0.25'), 8)}")

say("\n== corrected chain proposed in audit_hostile_B.md (delta = 0.62) ==")
chk = [("sin(phi0 - 0.62) > 1/1.755", (phi0 - arb("0.62")).sin() > vmax),
       ("a(0.62) < 2.86", a_of("0.62") < arb("2.86")),
       ("Watson term (2/(pi 5.265))^(1/2)(1 - (1/1.755)^2)^(-1/4) < 0.3836", J < arb("0.3836")),
       ("2.86 + 2*0.3836*b_3 < 3.6738", arb("2.86") + 2 * arb("0.3836") * b3 < arb("3.6738")),
       ("(4/pi)(asin v - v sqrt(1-v^2)) at v = 1/1.755 < 0.17573", kap_bound(vmax) < arb("0.17573")),
       ("(1 + 3.6738)/0.82427^(1/2) < 5.1480", (1 + arb("3.6738")) / arb("0.82427").sqrt() < arb("5.1480")),
       ("5.1480 * (m3 M3)^(1/4) < 3.3048", arb("5.1480") * mM14(3) < arb("3.3048")),
       ("3.7098 * (m M)^(1/4) at L = 1.24 < 3.2965", arb("3.7098") * mM14("1.24") < arb("3.2965"))]
for lab, ok in chk:
    say(f"  {lab}: {ok}")
a_lo = None
for k in range(6100, 6250):
    d = arb(k) / 10000
    if a_of(d) < arb("2.86"):
        a_lo = k / 10000; break
say(f"  smallest delta (step 1e-4) with a(delta) < 2.86: {a_lo};  admissible window for delta: [{a_lo}, {s(dstar, 6)}]")

say("\n== Lemma 3.3 values ==")
for d in ("0.2", "0.3", "0.6", "0.625", "1.0"):
    say(f"a({d}) = {s(a_of(d), 8)}")
say("\n== Proposition B2 ==")
d = arb("0.2")
sd = (phi0 - d).sin()
say(f"sin(phi0 - 0.2) = {s(sd, 8)};  (4/3)/sin(phi0 - 0.2) = {s(arb(4) / 3 / sd, 8)}  (doc: D >= 1.56 n)")
say(f"b_3 (1 + a(0.2)) = {s(b3 * (1 + a_of('0.2')), 8)}  (doc: < 4.6)")
out.close()
