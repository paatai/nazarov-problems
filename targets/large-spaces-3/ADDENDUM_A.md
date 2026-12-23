Curated by Paata Ivanisvili

# Addendum to constructor_A.md (target large-spaces-3), 22 December 2026, 04:05 PT

Not part of the reviewed statement file. constructor_A.md and blind_statements_A.md are unchanged by this addendum.

**Corollary 2' (enumeration form).** Let J = N and let X satisfy (D) with constant c (for example, X finitely C_0-large, c = 1/C_0). Let gamma = gamma(c) be as in Theorem 1. If a_j in [0,1] and sum_j a_j^2 (ln(ej))^gamma < oo, then some F in X
satisfies |F_j| >= a_j for all j.
Proof. Put a'_j = max(a_j, 1/j) in (0,1]. Then ln(e/a'_j) <= ln(ej), so sum a'_j^2 (ln(e/a'_j))^gamma <= sum (a_j^2 + j^{-2}) (ln(ej))^gamma =: Q < oo. For 0 < eta <= 1, ln(e/(eta a'_j)) <= (1 + ln(1/eta)) ln(e/a'_j), hence
sum (eta a'_j)^2 (ln(e/(eta a'_j)))^gamma <= eta^2 (1 + ln(1/eta))^gamma Q <= 1 for small eta. Theorem 1 gives F' in X with |F'_j| >= eta a'_j; take F = F'/eta. QED
So the loss in N141 and N142 is a power of ln j in any enumeration of the system, and the enumeration may be chosen to fit (a_j).

**Remark on Corollary 2.** Its conclusion uses only (D); finite largeness enters only through c = 1/C_0.
