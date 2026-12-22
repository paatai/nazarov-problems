# Curated by Paata Ivanisvili
# Hostile audit A2: exponents in Sections 2 and 3 of constructor_A2.md, symbolically.
import sympy as sp
k, s, tau, b, kp, q, T = sp.symbols('k s tau b kappa_prime q T', positive=True); M = 2*k+6; kc = 2*(k-s); ka = kc-2*tau; g = 2*k/3
chk = {
 "(2.1): -2s-kappa = -2k+2tau": -2*s-ka-(-2*k+2*tau),
 "(e1): -M+k = -(k+6)": -M+k+(k+6),
 "Step 2: k+1/4-(k+3) = -11/4": k+sp.Rational(1, 4)-(k+3)+sp.Rational(11, 4),
 "Step 5(a) tail: k+(2-M)+1/4 = -k-15/4": k+2-M+sp.Rational(1, 4)+k+sp.Rational(15, 4),
 "Step 5(a) second part: -M+k+11/4 = -k-13/4": -M+k+sp.Rational(11, 4)+k+sp.Rational(13, 4),
 "Step 5(a) far part: 2-M+k+1/4 = -(k+15/4)": 2-M+k+sp.Rational(1, 4)+k+sp.Rational(15, 4),
 "s+kappa_c = 2k-s": s+kc-(2*k-s),
 "3g-2s = kappa_c": 3*g-2*s-kc,
 "3.1 Step 2: exponent of S for t<=R": (b+kp)+(kc-kp)-(b+kc),
 "3.1 Step 2: other parts 2(g-s)+b+g = kappa_c+b": 2*(g-s)+b+g-(kc+b),
 "3.1 Step 2: total -1+[(kc-k')+(kc+b)]/2 = 2 tau, b = 2-2kappa+k'": sp.expand(-1+((kc-kp)+(kc+(2-2*ka+kp)))/2-2*tau),
 "3.2(b): 2(k-s)-s = 3(g-s)": 2*(k-s)-s-3*(g-s),
 "3.2(c): 2(k-g)-g = 0": 2*(k-g)-g,
 "short proof: 3g-2k = 0": 3*g-2*k,
}
for n, e in chk.items(): print(("ok   " if sp.simplify(e) == 0 else "WRONG"), n)
print("Step 5(c): power of t:", "t^(k+2) (one ball) / t^k (mass) * (t^(-1/4)+1+1/t) -> t^1")
