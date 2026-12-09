"""Assembly of Theorem C4 (a), (b) and the lam <= 1/2 variant from the certified constants (interval arithmetic)."""
from mpmath import iv
from ia import I, hi, lo
from propA import chain
from normalise4 import C4

pi = iv.pi
for lam_max, c0, Dlo_str, eps_str in [("0.4", "0.63", None, "1/9"), ("0.5", "0.42", "0.348", None)]:
    CA = chain(lam_max, "0.01", ncell=400, verbose=False)["CA"]
    G4 = I("0.01")
    ok_a = (CA * G4).b <= I(c0).a            # d2 <= C_A lam^2 d4 <= C_A Gamma4 lam^2 <= c0' lam^2
    print(f"lam_max = {lam_max}: C_A <= {hi(CA):.4f}, c0' = {c0}, Gamma_4 = 0.01: C_A*Gamma_4 = {hi(CA*G4):.5f} <= c0': {ok_a}")
    g4 = I("1e-4")
    C = C4("1e-4", verbose=False)
    ok_b = (C * g4).b <= G4.a
    print(f"   gamma_4 = 1e-4: C_4 <= {hi(C):.4f}, C_4 gamma_4 <= {hi(C*g4):.6f} <= Gamma_4: {ok_b}")
    ratio = ((1 + G4) / (1 - G4))**2             # (R/r)^2 for the normalised body, ||f||_oo <= Gamma_4
    epsmax = I(lam_max) / (pi * ratio)
    print(f"   lam <= pi (R/r)^2 (1/2 - D) < pi (1.01/0.99)^2 eps;  admissible eps <= {lo(epsmax):.6f}")
    if eps_str:
        eps = I(1) / 9
        print(f"   eps = 1/9: pi (R/r)^2 eps <= {hi(pi*ratio*eps):.6f} <= {lam_max}: {(pi*ratio*eps).b <= I(lam_max).a}")
    if Dlo_str:
        eps = I("0.5") - I(Dlo_str)
        print(f"   D > {Dlo_str}: pi (R/r)^2 (1/2 - D) <= {hi(pi*ratio*eps):.6f} <= {lam_max}: {(pi*ratio*eps).b <= I(lam_max).a};"
              f"  D-range limit 1/2 - eps_max = {hi(I('0.5') - epsmax):.6f}")
