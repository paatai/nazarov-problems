# Curated by Paata Ivanisvili
# Explicit numbers in Section 2 (Lemmas 2.2, 2.7 and 2.8) in ball arithmetic (python-flint).
# Every line is a strict inequality that is decided by the balls.  Usage: python3 section2_numbers.py
from flint import arb, ctx
ctx.prec = 128
pi = arb.pi(); q = lambda a, b=1: arb(a)/arb(b); D = lambda s: arb(s)   # D('0.1789'): ball around the decimal number
ok = True
def less(name, a, b):
    global ok
    r = bool(a < b); ok = ok and r
    print(f"{name:58s} {a.str(8, radius=False):>12s} < {b.str(8, radius=False):<12s} {r}")
def S(p, a, b):                      # int_a^b sin^p, by the reduction formula
    if p == 0: return b-a
    if p == 1: return a.cos()-b.cos()
    F = lambda t: -t.cos()*t.sin()**(p-1)
    return (F(b)-F(a))/p + q(p-1, p)*S(p-2, a, b)
def E(m, al):                        # the function E_m(alpha)
    Q = 1/S(m-2, arb(0), pi); ab = (pi+al)/2
    return 1+Q*(al.sin()**(m-1)/(m-1)+al.cos()*S(m-2, al, ab)-S(m-2, ab, pi))
print("Lemma 2.2")
J = lambda p: S(p, pi/4, 5*pi/8)/(pi/8).cos()**p
less("(1+sqrt2)/2 < J(5)", (1+arb(2).sqrt())/2, J(5))
less("J(5) < J(6)", J(5), J(6))
less("1.2 < 2pi/(3 sqrt3)", D('1.2'), 2*pi/(3*arb(3).sqrt()))
less("1/cos(pi/6) < cot(pi/3)+(7/2)tan(pi/8)", 1/(pi/6).cos(), (pi/3).cot()+q(7, 2)*(pi/8).tan())
less("sqrt3 < 2(1/2-1/12+1/160)(2/sqrt3)^5", arb(3).sqrt(), 2*(q(1, 2)-q(1, 12)+q(1, 160))*(2/arb(3).sqrt())**5)
print("Lemma 2.7")
less("4 sin(pi/8) tan(pi/8) < 0.6341", 4*(pi/8).sin()*(pi/8).tan(), D('0.6341'))
print("Lemma 2.8")
G = lambda d: q(2*d, 2*d-1) if d % 2 else q(2*(d+1)**2, (d+2)*(2*d-1))
T2 = lambda d: d+1 if d % 2 else d+3
g = lambda d: (2*G(d)/pi).sqrt()
less("bound for g_8 < 0.8292", g(8), D('0.8292')); less("bound for g_9 < 0.8292", g(9), D('0.8292'))
less("0.3416 <= 2(1-0.8292)", D('0.34159'), 2*(1-D('0.8292'))); less("0.3416 < 1-0.8292/2", D('0.3416'), 1-D('0.8292')/2)
less("d=9: d(d+2)/(6(d-1)^2) < 0.258", q(99, 384), D('0.258')); less("d=8: d(d+4)/(6(d-1)^2) < 0.327", q(96, 294), D('0.327'))
less("1.4107 < E_7(pi/4)", D('1.4107'), E(7, pi/4)); less("1.4730 < E_9(pi/4)", D('1.4730'), E(9, pi/4))
less("1-sqrt(2/pi) < 0.2022", 1-(2/pi).sqrt(), D('0.2022')); less("0.2022^2 < 0.0409", D('0.2022')**2, D('0.0409'))
L = lambda d, a2: D('0.31705')*d*(T2(d)+a2)/(d-1)**2
for d, a0, l, e, r in ((9, '0.1789', '0.4477', '1.4107', '0.504'), (10, '0.1779', '0.5106', '1.4730', '0.524'), (12, '0.1825', '0.4731', '1.4107', '0.514')):
    less(f"d={d}: {a0} < A_0", D(a0), 1-g(d)); less(f"d={d}: left side < {l}", L(d, D('0.0409')), D(l))
    less(f"d={d}: {r} < right side", D(r), 2*D(a0)*D(e)); less(f"d={d}: {l} < {r}", D(l), D(r))
less("0.1747 < mu_7([5pi/8,pi])", D('0.1747'), q(15, 16)*S(5, 5*pi/8, pi))
less("d=8: 0.3156 < 1-0.8292*0.8253", D('0.3156'), 1-D('0.8292')*D('0.8253'))
less("d=8: left side < 0.575", L(8, D('0.3156')**2), D('0.575')); less("d=8: 0.890 < right side", D('0.890'), 2*D('0.3156')*D('1.4107'))
print("ALL TRUE" if ok else "FAILED")
