# Curated by Paata Ivanisvili
# Audit test 8: Remark 2 of constructor_A.md.  The certified lower bounds for M_n(r)/T_{n-1}(2r-1) in
# targets/turan-constant/audit_hostile.md, 6.1-6.2, are compared with rho(r)^{n-1} (x0 = 2r-1).
# If all of them stay below rho^{n-1}, they do not show that a factor in front of rho^{n-1} is needed.
import math

print("Curated by Paata Ivanisvili")
print("Audit test 8: known counterexamples to M_n(r)=T_{n-1}(2r-1) against rho(r)^{n-1}")
data = [(3, 1.03, 1.04056), (3, 1.05, 1.01741), (3, 1.10, 1.01389), (3, 1.12, 1.00779), (4, 1.03, 1.10006),
        (4, 1.10, 1.00553), (5, 1.01, 1.13375), (5, 1.05, 1.05521)]
for n, x0, q in data:
    E = math.acosh(x0)
    T = math.cosh((n - 1) * E)
    print("n=%d x0=%.2f r=%.3f: M_n >= %.4f, T_{n-1} = %.4f, rho^{n-1} = %.4f, M_n lower bound / rho^{n-1} = %.3f"
          % (n, x0, (x0 + 1) / 2, q * T, T, math.exp((n - 1) * E), q * T / math.exp((n - 1) * E)))
print("Proposition H: M_3(1+h/2) >= 1+(3/4)h^(2/3), against rho(1+h/2)^2:")
for h in (1e-2, 1e-4, 1e-6, 1e-9, 1e-12):
    print("   h=%.0e: %.9f < %.9f" % (h, 1 + .75 * h ** (2 / 3), math.exp(2 * math.acosh(1 + h)) if h > 1e-8 else 1 + 2 * math.sqrt(2 * h)))
