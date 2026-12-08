"""Evidence only: symbolic checks of exponent algebra used in Theorem 2.3(iii) and Step 7 (s>2)."""
import sympy as sp
s, a, tau, rho, M, Lam, m, L = sp.symbols('s a tau rho M Lambda m L', positive=True)
T = m**(s/(s-1)) * Lam**((s-2)/(s-1)) * L**(-s/(s-1))
print("m^2 L^-s / (T (m/(Lam L^s))^((s-2)/(s-1))) =",
      sp.simplify(sp.powsimp(m**2*L**(-s) / (T*(m/(Lam*L**s))**((s-2)/(s-1))), force=True)))
r0 = (6*m/(Lam*L))**(1/(s-1))
print("24 Lam r0 m/L - 144 r0^(2-s) m^2/L^2 =", sp.simplify(sp.powsimp(24*Lam*r0*m/L - 144*r0**(2-s)*m**2/L**2, force=True)))
print("Lam r0 m/L / (6^(1/(s-1)) T) =", sp.simplify(sp.powsimp(Lam*r0*m/L/(6**(1/(s-1))*T), force=True)))
# Step 7, s>2: 7 tau rho A (4 tau)^{as/(s-1)} M^{s/(s-1)} Lam^{(s-2)/(s-1)} (tau rho)^{-s/(s-1)} / (rho^{1-s} M^2)
lhs = tau*rho*(4*tau)**(a*s/(s-1))*M**(s/(s-1))*Lam**((s-2)/(s-1))*(tau*rho)**(-s/(s-1))/(rho**(1-s)*M**2)
D = M/rho**s
rhs = 4**(a*s/(s-1))*tau**(-(1-a*s)/(s-1))*(Lam/D)**((s-2)/(s-1))
print("Step 7 ratio lhs/rhs =", sp.simplify(sp.powsimp(sp.expand_power_base(lhs/rhs, force=True), force=True)))
# Step 6 far-field constant
far = s*2**(s+3)*tau**2*(2*tau)**a*(s+1)*(4*tau)**(a-s-1)/(s+1-a)
print("Step 6 first-term / ((s/(s+1-a))(s+1)2^(1+3a-s)tau^(1+2a-s)) =",
      sp.simplify(sp.powsimp(sp.expand_power_base(far/((s/(s+1-a))*(s+1)*2**(1+3*a-s)*tau**(1+2*a-s)), force=True), force=True)))
# K3: b = a/(1+s-a) at a=(s-1)/2 equals (s-1)/(s+3); inverse map
b = sp.symbols('b', positive=True)
print("b at a=(s-1)/2:", sp.simplify(((s-1)/2)/(1+s-(s-1)/2)), "; a(b)=b(1+s)/(1+b) gives", sp.simplify((b*(1+s)/(1+b))/(1+s-b*(1+s)/(1+b))))
