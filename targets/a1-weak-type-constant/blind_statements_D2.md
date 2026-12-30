Curated by Paata Ivanisvili

# Blind statements D2: dependence of C(Q) on Q, recursion with geometric levels (N027, d = 1)

Setting and claims only. The constructor's proof is in `constructor_D2.md`; do not open it.

**Setting.** For 0 < κ < 1 let y_κ be the least function y on ℝ² such that y is concave on horizontal and vertical lines ("lines"), y(a,b) = 1−|a−b|/2 if min(a,b) ≤ 0, y(b,b) ≥ 0 for all b, and
y(P) ≥ ½y(P₊)+½x_p[y](P₋), p = y(P₊), whenever P = ½(P₊+P₋), P₊−P₋ is horizontal or vertical, y(P₊) ≥ 0.
Here x_p[y] is the least function that is concave on lines, ≥ y, equal to 1−|a−b|/2 if min(a,b) ≤ 0, and ≥ κp at all points (b,b). (With κ = 1−1/Q this is U(Qz,Q)/Q for the function U of the problem; so the first zero Γ(κ) of c ↦ y_κ(c,c), c > 0, is C(Q)/Q.)

**Facts that may be used.** (1) y_κ exists; y_κ(c,c) is continuous, does not increase in c ≥ 0, is > 0 for c < Γ(κ) and 0 for c ≥ Γ(κ); Γ(κ) < ∞. (2) *Nondegeneracy:* y_κ(c,c) ≥ ½(1−(c/Γ(κ))^{1/2})² for 0 ≤ c ≤ Γ(κ). (3) *Least family:* put x_p = x_p[y_κ] for 0 < p ≤ 1, x_0 = y_κ. Then (x_p)_{0≤p≤1} is the least family of functions that are concave on lines, ≥ 1−|a−b|/2 if min(a,b) ≤ 0, ≥ κp on the diagonal, and satisfy x_p(P) ≥ ½(x_q(P₊)+x_q(P₋)) whenever p < q ≤ 1, P = ½(P₊+P₋) on a line and x_q(P₊) ≥ q.

**Claim D2.** Let 0 < κ < κ' < 1, Q = 1/(1−κ), ε = κ'/κ−1 ≤ 1/10, and suppose L_ε = 4Qε·log(2Q/ε²) ≤ 1. Then Γ(κ) ≤ Γ(κ') ≤ ϱ(ε)Γ(κ) with ϱ(ε) = (1+2L_ε)/(1−3ε)².

**Claim D3.** Let 0 < h < ½, N = ⌈(2/h)·log(Q/h)⌉, p_k = (1−h)^k (0 ≤ k ≤ N), p_{N+1} = 0. For k = 0,…,N+1 let y^−_k be the least function that is concave on lines, ≥ 1−|a−b|/2 if min(a,b) ≤ 0, ≥ κp_k on the diagonal, and satisfies y^−_k(P) ≥ ½(y^−_j(P₊)+y^−_j(P₋)) whenever j < k, P = ½(P₊+P₋) on a line and y^−_j(P₊) ≥ p_j. Let y⁺_k be defined in the same way with the condition y⁺_j(P₊) ≥ p_{j+1}. Let Γ^−_h = sup{c : y^−_{N+1} > 0 at (c',c') for 0 ≤ c' ≤ c}, c_h = inf{c > 0 : y⁺_{N+1}(c,c) ≤ h²}, Γ⁺_h = c_h/(1−√2h)². If ε = h/(1−h) ≤ 1/10, L_ε ≤ 1 and κ(1+ε) < 1, then
Γ(κ)(1−√2h)²/ϱ(ε) ≤ Γ^−_h ≤ Γ(κ) ≤ Γ⁺_h ≤ Γ(κ)ϱ(ε)/(1−√2h)².
