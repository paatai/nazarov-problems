Curated by Paata Ivanisvili

# N027: the dependence of C(Q) on Q, and a recursion with an almost linear rate (constructor D, second text)

**Status: 29 December 2026, 23:14 PT.** PROVED by hand; not yet checked by a second reader. d = 1, multipliers ±1 (same function as for |ε_J| ≤ 1, sheet N026).
Used: (Rec) = Proposition "rec" of the paper `a1-weak-type-exact` (sheet: Proposition 4); (Fam) = Theorem 5(a) of the sheet = [R], Theorem 10(a); (Nd) = Theorem 1 of `constructor_A.md` in this folder (nondegeneracy).

## 1. Results

For Q > 1 put κ = 1−1/Q, Γ(κ) = C(Q)/Q.

**Theorem D2.** Let 0 < κ < κ' < 1, Q = 1/(1−κ), ε = κ'/κ−1, L_ε = 4Qε·log(2Q/ε²). If ε ≤ 1/10 and L_ε ≤ 1, then

Γ(κ) ≤ Γ(κ') ≤ Γ(κ)·ϱ(ε), ϱ(ε) = (1+2L_ε)/(1−3ε)². (1)

So C(Q')/C(Q) = 1+O_Q((Q'−Q)·log(1/(Q'−Q))) for Q' ↓ Q: the function C is Lipschitz up to a logarithm. (Before: Hölder continuous with exponent ½, by (Nd).)

**Theorem D3 (recursion with geometric levels).** Let 0 < h < ½, N = ⌈(2/h)·log(Q/h)⌉, p_k = (1−h)^k for 0 ≤ k ≤ N, p_{N+1} = 0. For k = 0,1,…,N+1 let y^−_k be the least function on ℝ² that is concave on horizontal and vertical lines, is ≥ 1−|a−b|/2 where min(a,b) ≤ 0 and ≥ κp_k at the points (b,b), and satisfies

y^−_k(P) ≥ ½(y^−_j(P₊)+y^−_j(P₋)) whenever j < k, P = ½(P₊+P₋), P₊−P₋ is horizontal or vertical, and y^−_j(P₊) ≥ p_j. (2)

Let y⁺_k be defined in the same way, with the condition y⁺_j(P₊) ≥ p_{j+1} in place of y_j(P₊) ≥ p_j. Let Γ^−_h be the supremum of all c with y^−_{N+1}(c',c') > 0 for 0 ≤ c' ≤ c, and Γ⁺_h = c_h/(1−√2·h)², c_h = inf{c > 0 : y⁺_{N+1}(c,c) ≤ h²}. If ε = h/(1−h) satisfies ε ≤ 1/10, L_ε ≤ 1 and κ(1+ε) < 1, then

**Γ(κ)·(1−√2h)²/ϱ(ε) ≤ Γ^−_h ≤ C(Q)/Q ≤ Γ⁺_h ≤ Γ(κ)·ϱ(ε)/(1−√2h)².** (3)

So N+2 steps, N ~ (2/h)log(1/h), give lower and upper bounds for C(Q) with the relative error O_Q(h·log(1/h)) = O_Q(N^{−1}log²N). (With equidistant levels and (Nd) alone the proved error is O(N^{−1/2}).) *Remark:* y^−_k and y⁺_k depend only on the functions with smaller index. They can be replaced by finite tables (as in Theorem D1, with a mesh that is a high power of h): an additive error ≤ h² in y^∓_{N+1} changes only the constant √2 in (3). So the rate K^{−1/2} of the finite certificates in Theorem D1 can be improved in the same way.

## 2. Normalization and strategies

Let y_κ(ζ) = U(Qζ,Q)/Q, ζ = (a,b), ξ = (b−a)/2. By (Rec), y_κ is the least function y that is concave on lines (horizontal and vertical ones), y = 1−|ξ| where min(a,b) ≤ 0, y ≥ 0 on the diagonal, and

y(P) ≥ ½y(P₊)+½x_p[y](P₋), p = y(P₊), for P = ½(P₊+P₋) on a line, y(P₊) ≥ 0; (4)

x_p[y] is the least function that is concave on lines, ≥ y, equal to 1−|ξ| where min(a,b) ≤ 0, and ≥ κp on the diagonal. So κ is the only parameter. Γ(κ) is the first zero of c ↦ y_κ(c,c). If κ < κ', then y_κ' satisfies (4) for κ; so y_κ ≤ y_κ' and Γ(κ) ≤ Γ(κ').

**Strategies.** A strategy τ from ζ is a finite tree of the following steps; its value v_κ(τ) is defined at the same time.
*Gain:* if min(a,b) ≤ 0, stop; v = 1−|ξ|. *Death:* if a = b, stop; v = 0.
*Move:* ζ = λζ_1+(1−λ)ζ_2 on a line, strategies τ_i from ζ_i; v = λv(τ_1)+(1−λ)v(τ_2).
*Jump:* ζ = ½(P₊+P₋) on a line; a strategy τ₊ from P₊; a finite tree of moves from P₋ whose end points are points ζ_i (probabilities π_i, with strategies τ_i) and points of the diagonal ("light deaths", total probability t = 1−Σπ_i);
v = ½[(1+κt)v(τ₊)+Σπ_iv(τ_i)].

**Lemma 1.** y_κ(ζ) = sup_τ v_κ(τ).
*Proof.* v_κ(τ) ≤ y_κ(ζ) by induction. For a jump let p = y_κ(P₊). By induction v ≤ ½[(1+κt)p+Σπ_iy_κ(ζ_i)]. If p ≥ 0, then x_p[y_κ](P₋) ≥ Σπ_iy_κ(ζ_i)+tκp, and (4) gives v ≤ y_κ(ζ). If p < 0, then (1+κt)p ≤ p, y_κ ≥ 0 at the light deaths, and v ≤ ½(y_κ(P₊)+y_κ(P₋)) ≤ y_κ(ζ). Conversely f = sup_τv_κ(τ) is concave on lines, f = 1−|ξ| where min(a,b) ≤ 0 (f ≤ y_κ), f ≥ 0 on the diagonal; and f satisfies (4), because x_p[f](P₋) is the supremum of the averages Σπ_if(ζ_i)+tκp over finite trees of moves from P₋. So y_κ ≤ f. ∎

Let M_e be the product of the factors 1+κt over all jumps for which the leaf e lies on the side of P₊, and P_e the probability of e. Then v_κ(τ) = α−B, α = ΣP_eM_e, B = ΣP_eM_e|ξ_e|, both sums over the gain leaves. If all points of τ are divided by s ≥ 1, one gets a strategy τ/s from ζ/s, and v_κ(τ/s) = α−B/s.

**Lemma 2.** Let γ > 0, (1+κ)^{1+γ} < 2. For every strategy the sum of P_eM_e^{1+γ} over all leaves (light deaths included) is at most H = 1/(2−(1+κ)^{1+γ}).
*Proof.* Induction. For a leaf the sum is 1 ≤ H, for a move it is an average. For a jump it is at most ½[(1+κt)^{1+γ}H+(1−t)H+t]. This is a convex function of t ∈ [0,1], equal to H at t = 0 and equal to ½[(1+κ)^{1+γ}H+1] = H at t = 1. ∎

We use γ = γ(κ) with (1+κ)^{1+γ} = (3+κ)/2; then H = 2/(1−κ) = 2Q. As log(1+u) ≥ 0.8u for 0 ≤ u ≤ ½,
γ = log(1+(1−κ)/(2(1+κ)))/log(1+κ) ≥ 0.8(1−κ)/(4 log 2) ≥ 1/(4Q). (5)

## 3. Proof of Theorem D2

Let τ be a strategy from ζ, and let v_κ'(τ), M'_e be formed with κ' = (1+ε)κ. By Bernoulli's inequality 1+(1+ε)κt ≤ (1+κt)^{1+ε}, so M_e ≤ M'_e ≤ M_e^{1+ε}, and

v_κ'(τ) = ΣP_eM'_e(1−|ξ_e|) ≤ ΣP_eM_e^{1+ε}−B. (6)

Let 0 < ε < γ. By Hölder's inequality and Lemma 2, ΣP_eM_e^{1+ε} ≤ α^{1−ε/γ}(2Q)^{ε/γ}. Let α₀ = ε² and 1+η = (2Q/α₀)^{ε/γ}.
If α ≥ α₀, then v_κ'(τ) ≤ (1+η)α−B = (1+η)v_κ(τ/(1+η)) ≤ (1+η)y_κ(ζ/(1+η)). If α < α₀, then v_κ'(τ) ≤ α₀^{1−ε/γ}(2Q)^{ε/γ} = (1+η)α₀. With Lemma 1 for κ' we get

**y_κ'(ζ) ≤ (1+η)·max{ y_κ(ζ/(1+η)), ε² } for all ζ.** (7)

By (5) (ε/γ)log(2Q/ε²) ≤ L_ε ≤ 1. In particular ε < γ (because log(2Q/ε²) > 1), and 1+η ≤ e^{L_ε} ≤ 1+2L_ε ≤ 3, 1+η ≤ e.
Let c = (1+η)Γ(κ). By (7) y_κ'(c,c) ≤ (1+η)ε². If Γ' = Γ(κ') > c, then (Nd) for Q' = 1/(1−κ') says y_κ'(c,c) ≥ ½(1−(c/Γ')^{1/2})². So 1−(c/Γ')^{1/2} ≤ (2(1+η))^{1/2}ε ≤ (2e)^{1/2}ε < 3ε, and Γ' ≤ c/(1−3ε)². This is (1). For the statement on C note that C(Q')/C(Q) = (Q'/Q)Γ(κ')/Γ(κ) and ε = (Q'−Q)/(Q'(Q−1)). ∎

## 4. Proof of Theorem D3

Let x^κ_p = x_p[y_κ] for 0 < p ≤ 1 and x^κ_p = y_κ for p ≤ 0. (Fam) in this normalization: (x^κ_p)_{0≤p≤1} is the least family of functions that are concave on lines, ≥ 1−|ξ| where min(a,b) ≤ 0, ≥ κp on the diagonal, and satisfy

x_p(P) ≥ ½(x_q(P₊)+x_q(P₋)) if p < q ≤ 1, P = ½(P₊+P₋) on a line, x_q(P₊) ≥ q; (8)

and (8) holds for x^κ also for p ≤ 0 or q ≤ 0 (for q ≤ 0 it is concavity; for p ≤ 0 < q it is contained in the case p = 0).

Let κ₋ = (1−h)κ, κ₊ = κ/(1−h). *We show*

y_{κ₋}−e₋ ≤ y^−_{N+1} ≤ y_κ ≤ y⁺_{N+1} ≤ y_{κ₊}+e₊, e₋ = κ₋p_N/(1−κ₋), e₊ = κp_N. (9)

*(i) y^−_k ≤ x^κ_{p_k}.* By induction x^κ_{p_k} is one of the functions in the definition of y^−_k: if y^−_j(P₊) ≥ p_j, then x^κ_{p_j}(P₊) ≥ p_j, and (8) applies. For k = N+1: y^−_{N+1} ≤ y_κ.
*(ii) y_{κ₋} ≤ y^−_{N+1}+e, e = e₋.* For 0 ≤ p ≤ 1 let k(p) be the least k ∈ {0,…,N+1} with p_k ≤ p−e, and k(p) = N+1 if p < e. Since p−e < 1, k(p) ≥ 1. Put F_p = y^−_{k(p)}+e. We check the conditions of (Fam) for κ₋. *Diagonal:* if k = k(p) ≤ N, then p_{k−1} > p−e, so p_k > (1−h)(p−e) and κp_k+e ≥ κ₋(p−e)+e ≥ κ₋p. If k(p) = N+1, then p < p_N+e, and κ₋p ≤ κ₋p_N+κ₋e = e. *(8):* let p < q and F_q(P₊) ≥ q. If k(p) = k(q), use concavity. Otherwise k(q) < k(p), k(q) ≤ N, y^−_{k(q)}(P₊) ≥ q−e ≥ p_{k(q)}, and (2) gives the claim. So the least family for κ₋ is ≤ F; for p = 0 this is (ii).
*(iii) y_κ ≤ y⁺_{N+1}.* Put F_p = y⁺_j for p ∈ (p_{j+1},p_j], 0 ≤ j ≤ N, and F_0 = y⁺_{N+1}. On the diagonal F_p ≥ κp_j ≥ κp. If p < q ∈ (p_{j+1},p_j] and F_q(P₊) = y⁺_j(P₊) ≥ q > p_{j+1}, then (8) follows from the recursion or, for p in the same interval, from concavity. Use (Fam).
*(iv) y⁺_{N+1} ≤ y_{κ₊}+e, e = e₊.* Let r_k = p_{k+1}−e for 0 ≤ k ≤ N, r_{N+1} = −1, and Z_k = x^{κ₊}_{r_k}+e. By induction y⁺_k ≤ Z_k, because Z_k is one of the functions in the definition of y⁺_k: *Diagonal:* for k ≤ N−1 (note r_k ≥ p_N−κp_N > 0) Z_k ≥ κ₊r_k+e = κp_k+(1−κ₊)e ≥ κp_k; Z_N = Z_{N+1} = y_{κ₊}+e ≥ e = κp_N. *Recursion:* let j < k and y⁺_j(P₊) ≥ p_{j+1}. Then x^{κ₊}_{r_j}(P₊) ≥ p_{j+1}−e = r_j, and (8) for κ₊ with the levels r_k ≤ r_j (concavity if r_k = r_j or r_j ≤ 0) gives Z_k(P) ≥ ½(Z_j(P₊)+Z_j(P₋)) ≥ ½(y⁺_j(P₊)+y⁺_j(P₋)). For k = N+1 this is (iv).

*Conclusion.* p_N ≤ e^{−hN} ≤ (h/Q)², so e₋ ≤ Qp_N ≤ h² and e₊ ≤ h². Theorem D2 applies to the pairs κ₋ < κ and κ < κ₊, both with ε = h/(1−h) (and 1/(1−κ₋) ≤ Q): Γ(κ₋) ≥ Γ(κ)/ϱ(ε), Γ(κ₊) ≤ Γ(κ)ϱ(ε).
*Lower bound:* y^−_{N+1} ≤ y_κ gives Γ^−_h ≤ Γ(κ). If c < Γ(κ₋)(1−√2h)², then by (Nd) y_{κ₋}(c,c) ≥ ½(1−(c/Γ(κ₋))^{1/2})² > h² ≥ e₋, so y^−_{N+1}(c,c) > 0. Hence Γ^−_h ≥ Γ(κ₋)(1−√2h)².
*Upper bound:* at c = c_h we have y_κ(c,c) ≤ y⁺_{N+1}(c,c) ≤ h², and (Nd) gives Γ(κ) ≤ c_h/(1−√2h)² = Γ⁺_h (trivial if Γ(κ) ≤ c_h). At c = Γ(κ₊) y⁺_{N+1}(c,c) ≤ e₊ ≤ h², so c_h ≤ Γ(κ₊). This proves (3). ∎

## 5. Remarks

1. (7) is the main point: a relative change of κ acts like a change of the cost, up to a set of strategies with small gain; this uses only the exponential integrability of the number of jumps (Lemma 2, whose exponent is sharp: 2^{−n}(1+κ)^n for n jumps with t = 1). (Nd) then removes the small gain ε².
2. (Nd) is used only to pass from "y ≤ small on the diagonal" to "zero a little later". So the power 2 in (Nd) does not enter the rate.
3. Not proved: that C is Lipschitz, or differentiable, as a function of Q.
4. *Test (not used in the proofs).* `code_D/test_d3.cpp`: on a lattice, with all jumps between lattice points, (9) holds in all tested cases (κ = 0.2, 0.5, 0.75; h = 0.1, 0.05), with y_κ, y_{κ₋}, y_{κ₊} computed independently from (4).
