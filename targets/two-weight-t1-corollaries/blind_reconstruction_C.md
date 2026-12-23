Curated by Paata Ivanisvili

# N017: blind reconstruction of three strengthenings, (R), (B+), (A+)

Blind reconstructor (level 1). Tuesday 22 December 2026, 01:10–02:00 PT (first version).
Read before the proofs were written: the task text, Section 1 of `constructor_A.md` (claims and notation), `RULES_BLIND2.md`. Nothing else in the target folder.

## Verdicts

| Claim | Verdict |
|---|---|
| (R) `n = 1`, unconditional: `𝒜_2 <= C(C_0,c_0) (𝒯 + 𝒯^t)` | **VALID** (complete proof, Sections 1–4). The constant depends neither on `m` nor on `χ`. |
| (A+) first part, all `n`, unconditional: `𝒜_2 <= C(n,C_0,c_0) (B_0 + B_0^t)` | **VALID** (complete proof, Section 5) |
| (A+) second part, conditional on (H): `N ∼ B_n + B_n^t` | **VALID**, given Theorem A of `constructor_A.md` (stated there) |
| (B+) conditional on (H): `N ∼ 𝒯 + 𝒯^t` | **VALID**, given Theorem B of `constructor_A.md` (stated there) and (R). Theorem B itself was not reconstructed here. |

**One correction to the wording.** In (R) and (A+), "`A_2`" must be the one-tailed constant `𝒜_2 = A^{1/2} + (A*)^{1/2}` of Section 1, in which the integrals run over the *complement* of the interval (cube). The two-sided constant `A_2^{1/2} = (sup_Q σ(Q)w(Q)|Q|^{-2})^{1/2}` cannot be bounded by any test when common atoms are allowed: for `σ = w = δ_0` every truncation gives `T_τ 1_Q = 0`, because `k_τ(x,x) = 0`, so `𝒯 = 𝒯^t = B_0 = B_0^t = N = 0`, while `A_2 = ∞`. (For `𝒜_2` this example gives `𝒜_2 = 0`, as it should.) I use `𝒜_2` throughout.

**Route for (R).** (i) *Subtraction trick*: a local test on an interval `J = A ∪ B` and one on its right part `B` together control the action of the left part `A` on `B`, `‖1_B T^t_τ 1_A‖ <= 2𝒯^t w(A∪B)^{1/2}`. (ii) Hence `w(P)σ(P') <= C Θ dist(P,P')^2` for intervals `P, P'` that are small compared with their distance (`Θ = (𝒯+𝒯^t)^2`), by an extremal argument that decides which of the two tests to use. (iii) The near part of the tail follows by a Whitney decomposition; the far part follows by grouping the dyadic shells according to the size of `w` between the interval and the shell, and by applying (i) with the group of shells as the interval `B`.

---

## 0. Notation and two lemmas

`n = 1` until Section 5. As in Section 1 of `constructor_A.md`: `k_τ(x,y) = χ(|x-y|/a)χ(b/|x-y|)k(x,y)`, `τ = (a,b)`, `k_τ(x,x) = 0`; `T_τf(x) = ∫k_τ(x,y)f(y)dσ(y)`, `T^t_τg(y) = ∫k_τ(x,y)g(x)dw(x)`; `𝒯 = sup_{τ,I}‖1_I T_τ 1_I‖_{L²(w)} σ(I)^{-1/2}`, `𝒯^t = sup_{τ,I}‖1_I T^t_τ 1_I‖_{L²(σ)} w(I)^{-1/2}`, over closed intervals `I` (`0/0 = 0`). Note that `k_τ = k` on pairs with `2a <= |x-y| <= b/2`. `Θ := (𝒯+𝒯^t)^2`; we may assume `Θ < ∞`. Only the bounds `|k| <= C_0|x-y|^{-1}`, `|∂_xk| + |∂_yk| <= C_0|x-y|^{-2}` and `|k| >= c_0|x-y|^{-1}` are used. Put `η_0 = c_0/(4C_0)`; since `c_0 <= C_0`, `η_0 <= 1/4`. All integrals below converge: `k_τ` is bounded and vanishes for `|x-y| > b`, and the measures are locally finite. Constants `C` depend only on `C_0, c_0`.

**Lemma 1.** Let `E` be a closed interval, `y ∉ E`, `diam E <= η_0 dist(y,E)`, `μ` a positive measure, and let `τ = (a,b)` satisfy `2a <= dist(y,E)`, `b >= 2(dist(y,E) + diam E)`. Then `|∫_E k_τ(x,y) dμ(x)| >= (c_0/4) μ(E)/dist(y,E)`. The same holds with the variables exchanged.

*Proof.* Write `D = dist(y,E)`. On `E` we have `k_τ(·,y) = k(·,y)`. Let `x_0 ∈ E`. For `x ∈ E` the segment from `x_0` to `x` stays at distance `>= D` from `y`, so `|k(x,y)-k(x_0,y)| <= C_0 D^{-2} diam E <= C_0η_0/D = c_0/(4D)`. Also `|k(x_0,y)| >= c_0/|x_0-y| >= c_0/(2D)`. Hence `|∫_E k dμ| >= (c_0/(2D) - c_0/(4D)) μ(E)`. ∎

**Lemma 2 (subtraction trick).** Let `A = [l,p]`, `B = [p,q]` and `w({p}) = 0`. Then for every `τ`: `‖1_B T^t_τ 1_A‖_{L²(σ)} <= 2𝒯^t w(A∪B)^{1/2}`. If `σ({p}) = 0`, then `‖1_B T_τ 1_A‖_{L²(w)} <= 2𝒯 σ(A∪B)^{1/2}`. The same holds if `A` lies to the right of `B`.

*Proof.* `T^t_τ1_{A∪B} = T^t_τ1_A + T^t_τ1_B` pointwise, because the point `p` is counted twice only with mass `w({p}) = 0`. So `‖1_BT^t_τ1_A‖ <= ‖1_{A∪B}T^t_τ1_{A∪B}‖ + ‖1_BT^t_τ1_B‖ <= 𝒯^t(w(A∪B)^{1/2} + w(B)^{1/2})`. ∎

---

## 1. Separated `A_2`

**Proposition 3.** *There is `η = η(C_0,c_0) ∈ (0,1)` such that `w(P)σ(P') <= CΘ d²` for all closed intervals `P, P'` with `d = dist(P,P') > 0` and `|P|, |P'| <= ηd` (`P` on either side of `P'`).*

*Proof.* Let `η = η_0/32`. Call such pairs admissible and put `q(P,P') = w(P)σ(P')/d²`. For `R, ρ > 0` let `𝒬(R,ρ)` be the supremum of `q` over admissible pairs with `P ∪ P' ⊂ [-R,R]` and `d >= ρ`. Then `𝒬(R,ρ) <= w([-R,R])σ([-R,R])/ρ² < ∞`, and `𝒬(R,·)` is nonincreasing. If `𝒬(R,ρ) = 0` for all `ρ`, there is nothing to prove for this `R`. Otherwise let `ρ_j = 8^{-j}ρ_0` with `𝒬(R,ρ_0) > 0`. For infinitely many `j`

`𝒬(R,ρ_{j+1}) <= 128 𝒬(R,ρ_j)`;   (1)

otherwise `𝒬(R,ρ_j) >= c·128^j` for large `j`, which contradicts `𝒬(R,ρ_j) <= C_R 64^j`. Fix such a `j`, write `ρ = ρ_j`, `𝒬 = 𝒬(R,ρ)`, and choose an admissible pair in `[-R,R]` with `d >= ρ` and `q(P,P') >= 𝒬/2`. By the reflection `x → -x` (which preserves the hypotheses on `k`, `𝒯` and `𝒯^t`) we may assume that `P` lies to the left of `P'`: `P = [l,p]`, `P' = [p',q']`, `d = p'-p`.

*Step 1 (no atoms at the inner end points).* Choose `p_1 ∈ [p,p+ηd]` with `w({p_1}) = 0` and `p_1' ∈ [p'-ηd,p']` with `σ({p_1'}) = 0`. Put `P_1 = [l,p_1]`, `P_1' = [p_1',q']`, `J = [l,q']`. Then `dist(P_1,P_1') >= (1-2η)d >= d/2`, `|P_1|, |P_1'| <= 2ηd`, `d <= |J| <= 2d`, and `w(P_1)σ(P_1') >= w(P)σ(P') >= 𝒬d²/2`.

*Step 2 (the two tests).* For `y ∈ P_1'` we have `d/2 <= dist(y,P_1) <= 2d` and `diam P_1 <= 2ηd <= η_0 dist(y,P_1)`. Lemma 1 with `τ = (d/4, 8d)` gives `|T^t_τ1_{P_1}(y)| >= (c_0/8)w(P_1)/d`. Lemma 2 with `A = P_1`, `B = [p_1,q']` gives `σ(P_1')(c_0w(P_1)/(8d))² <= 4Θw(J)`, that is

`w(P_1)σ(P_1') <= CΘd² · w(J)/w(P_1)`.   (2)

In the same way, with `A = P_1'`, `B = [l,p_1']` and `T_τ`,

`w(P_1)σ(P_1') <= CΘd² · σ(J)/σ(P_1')`.   (3)

*Step 3 (comparison by extremality).* Let `J_1 = [l,l+d/4]`, `J_3 = [q'-d/4,q']`. Divide `P_1` into at most `17` intervals `P_{1,i}` of length `<= ηd/8`. Let `Q' ⊂ [l+d/4,q']` be an interval of length `<= ηd/8`. Then `dist(P_{1,i},Q') >= d/4-2ηd >= d/8 >= ρ_{j+1}`, so the pair `(P_{1,i},Q')` is admissible, and by (1) `w(P_{1,i})σ(Q') <= 128𝒬·(2d)² <= 1024 w(P_1)σ(P_1')`. Summing over `i` and dividing by `w(P_1) > 0`: `σ(Q') <= Cσ(P_1')`. Covering `[l+d/4,q']` by `C/η` such intervals:

`σ(J∖J_1) <= Cσ(P_1')`, and in the same way `w(J∖J_3) <= Cw(P_1)`.   (4)

The intervals `J_1` and `J_3` are at distance `>= |J| - d/2 >= d/2`. Applying (1) to pairs of pieces of `J_3` (for `w`) and of `J_1` (for `σ`) gives

`w(J_3)σ(J_1) <= C𝒬d² <= Cw(P_1)σ(P_1')`.   (5)

*Step 4.* If `w(J_3) <= w(P_1)`, then `w(J) <= Cw(P_1)` by (4), and (2) gives `w(P_1)σ(P_1') <= CΘd²`. If `w(J_3) > w(P_1)`, then `σ(J_1) <= Cσ(P_1')` by (5), so `σ(J) <= Cσ(P_1')` by (4), and (3) gives the same. Hence `𝒬(R,ρ_j) <= 2w(P_1)σ(P_1')/d² <= CΘ` with `C` independent of `R` and `j`. This holds for infinitely many `j`, and `𝒬(R,·)` is nonincreasing, so `𝒬(R,ρ) <= CΘ` for all `R` and `ρ`. ∎

**Corollary 4.** *If `P, P'` are closed intervals with `dist(P,P') = d > 0` and `|P|, |P'| <= Md`, then `w(P)σ(P') <= C(M,C_0,c_0) Θ d²`.* (Divide both intervals into at most `M/η+1` pieces of length `<= ηd`; the distances between pieces lie in `[d,(1+2M)d]`.)

---

## 2. The near part of the tail

Let `I = [α,β]`, `ℓ = |I|`, `c` its centre. Here `w({β})` and `σ({β})` may both be positive.

**Lemma 5.** `w(I)σ((β,β+4ℓ]) <= CΘℓ²`.

*Proof.* For `i, j >= 0` let `I_i = [β-2^{-i}ℓ, β-2^{-i-1}ℓ]` and `R_j = [β+2^{1-j}ℓ, β+2^{2-j}ℓ]`. Every `(x,y) ∈ I × (β,β+4ℓ]` lies in one of the sets `I_i × [β, β+2^{1-i}ℓ]` or `[β-2^{-j}ℓ, β] × R_j`: if `x = β`, take the `j` with `y ∈ R_j`; if `x ∈ I_i` and `y ∈ R_j`, the first set contains `(x,y)` if `j > i`, the second if `j <= i`. In the first set the two intervals are at distance `2^{-i-1}ℓ` and have lengths `<= 4·2^{-i-1}ℓ`; in the second they are at distance `2^{1-j}ℓ` and have lengths `<= 2^{1-j}ℓ`. By Corollary 4

`w(I)σ((β,β+4ℓ]) <= Σ_i CΘ4^{-i}ℓ² + Σ_j CΘ4^{-j}ℓ² <= CΘℓ²`. ∎

(An atom of `σ` at `β` is harmless: it does not belong to `(β,β+4ℓ]`, and in the first family it is counted together with `w(I_i)`, where `I_i` is at positive distance from `β`.)

---

## 3. The far part of the tail

Let `W = w(I) > 0` (otherwise there is nothing to prove). For `k >= 1` let `W_k = w([α, β+2^kℓ])`, so `W_k >= W`. For `k >= 2` let `S_k = (β+2^kℓ, β+2^{k+1}ℓ]` and `u_k = σ(S_k)/(2^kℓ)²`.

**Lemma 6.** `Σ_{k>=2} u_k <= CΘ/W`.

*Proof.* *(a)* By Corollary 4 with `P = [α,β+2^{k-1}ℓ]` and `P'` the closure of `S_k` (distance `2^{k-1}ℓ`, lengths `<= 2·2^{k-1}ℓ`):

`u_k <= CΘ/W_{k-1}`, `k >= 2`.   (6)

*(b)* For `l >= 0` let `𝒦_l = {k >= 2 : 2^lW <= W_k < 2^{l+1}W}`. Since `W_k` is nondecreasing and `>= W`, the nonempty `𝒦_l` are disjoint intervals of integers that cover `{k >= 2}`. Let `𝒦_l ≠ ∅`, `k_l = min 𝒦_l`, and let `N_0 >= 2` satisfy `2^{-N_0} <= η_0/3`. Let `K ∈ 𝒦_l`, `K > k_l + N_0`. Choose `p ∈ (β+2^{k_l}ℓ, β+(2^{k_l}+1/4)ℓ)` with `w({p}) = 0`, and put `A = [α,p]`, `q = β+2^Kℓ`, `B = [p,q]`. Then `w(A) >= W_{k_l} >= 2^lW` and `w(A∪B) = W_K < 2^{l+1}W`. Let `y ∈ S_k` with `k_l+N_0 <= k <= K-1`; then `y ∈ B`,

`2^{k-1}ℓ <= dist(y,A) <= 2^{k+1}ℓ`, `diam A <= (2^{k_l}+5/4)ℓ <= (4/3)2^{k_l}ℓ <= (8/3)2^{-N_0} dist(y,A) <= η_0 dist(y,A)`.

Lemma 1 with `τ = (ℓ, 4(q-α))` (note `2ℓ <= 2^{k-1}ℓ`, because `k >= 4`) gives `|T^t_τ1_A(y)| >= (c_0/8)2^lW/(2^kℓ)`. By Lemma 2

`(c_0/8)² 4^l W² Σ_{k=k_l+N_0}^{K-1} u_k <= ‖1_BT^t_τ1_A‖²_{L²(σ)} <= 4Θ·2^{l+1}W`,

so `Σ_{k=k_l+N_0}^{K-1} u_k <= CΘ/(2^lW)`. Let `K` run through `𝒦_l` (to `∞` if `𝒦_l` is infinite). Thus

`Σ u_k <= CΘ/(2^lW)`, sum over `k ∈ 𝒦_l` with `k >= k_l+N_0`, except `k = max 𝒦_l` if `𝒦_l` is finite.   (7)

*(c)* The remaining `k ∈ 𝒦_l` are `k_l, …, k_l+N_0-1` and possibly `max 𝒦_l`. For `k > k_l` we have `W_{k-1} >= W_{k_l} >= 2^lW`, so (6) gives `u_k <= CΘ/(2^lW)`. For `k = k_l` there are two cases. If `k_l = 2`, then `W_1 >= W` and `u_2 <= CΘ/W`. If `k_l > 2`, then `k_l-1 = max 𝒦_{l'}` for some `l' < l`, and `u_{k_l} <= CΘ/(2^{l'}W)`; each `l'` occurs at most once. Summing (7) and these bounds over `l`: `Σ_{k>=2}u_k <= (CΘ/W)(Σ_l (N_0+2)2^{-l} + 1 + Σ_{l'}2^{-l'}) <= CΘ/W`. ∎

---

## 4. Proof of (R)

Let `I = [α,β]`, `ℓ = |I|`. On `S_k` we have `|y-c| >= 2^kℓ`. By Lemmas 5 and 6

`w(I)∫_{y>β}(ℓ+|y-c|)^{-2}dσ(y) <= w(I)σ((β,β+4ℓ])/ℓ² + w(I)Σ_{k>=2}u_k <= CΘ`.

The part `y < α` follows by the reflection `x → -x`. So `A = sup_I w(I)∫_{I^c}(ℓ+|y-c|)^{-2}dσ <= CΘ`. For `A*` exchange the roles: put `σ̃ = w`, `w̃ = σ`, `k̃(x,y) = k(y,x)`. The hypotheses on `k` are symmetric, the operator `T̃_τ` of `(σ̃,w̃,k̃)` is `T^t_τ`, and `T̃^t_τ = T_τ`; so `𝒯̃ = 𝒯^t`, `𝒯̃^t = 𝒯`, and `A*` for `(σ,w,k)` is `A` for `(σ̃,w̃,k̃)`. Hence `A* <= CΘ`, and `𝒜_2 = A^{1/2} + (A*)^{1/2} <= C(𝒯+𝒯^t)`. The constant depends on `C_0, c_0` only. ∎

**Remark.** Both tests are needed in the argument: in Step 4 of Proposition 3 and in (7) one uses `𝒯^t` for the pair (mass of `w`, mass of `σ`), and `𝒯` for the pair with the roles exchanged. I have not examined whether one of them alone suffices.

---

## 5. (A+)

**First part (unconditional, all `n`).** Let `|k(x,y)| >= c_0|x-y|^{-n}`, `|k| <= C_0|x-y|^{-n}`, `|∇_xk| + |∇_yk| <= C_0|x-y|^{-n-1}`. Put `η_0 = 2^{-n-1}c_0/C_0`. *Lemma 1* holds for closed cubes `E` in the form `|∫_E k_τ(x,y)dμ(x)| >= 2^{-n-1}c_0 μ(E) dist(y,E)^{-n}` (same proof, with `|x_0-y| <= 2D`).

*Separated pairs.* Let `a, b` be closed cubes, `d = dist(a,b) > 0`, `diam a, diam b <= η_0 d`. For `y ∈ b` Lemma 1 (with `2a_τ <= d`, `b_τ` large) gives `|T^t_τ1_a(y)| >= c w(a)d^{-n}`, so `c²w(a)²σ(b)d^{-2n} <= ‖T^t_τ1_a‖²_{L²(σ)} <= (B_0^t)²w(a)`, that is `w(a)σ(b) <= C(B_0^t)²d^{2n}`.   (8)

*Far part.* Let `Q` be a closed cube with side `ℓ` and centre `c`. Divide `Q` into at most `C` closed cubes `Q_i` with `diam Q_i <= η_0ℓ`. If `|y-c|_∞ >= 3ℓ`, then `diam Q_i <= η_0 dist(y,Q_i)`, and `dist(y,Q_i) ∼ |y-c|`. So for `τ = (a_τ,b_τ)` with `a_τ` small and `b_τ` large `|T^t_τ1_{Q_i}(y)| >= c w(Q_i)|y-c|^{-n}` for all `y` with `|y-c|_∞ >= 3ℓ` and `|y-c| <= b_τ/4`. Hence `w(Q_i)∫_{|y-c|_∞>=3ℓ}|y-c|^{-2n}dσ(y) <= C(B_0^t)²` (let `b_τ → ∞`), and summing over `i`, `w(Q)∫_{|y-c|_∞>=3ℓ}|y-c|^{-2n}dσ(y) <= C(B_0^t)²`.

*Near part.* Let `U = {y ∉ Q : |y-c|_∞ < 3ℓ}`. If `x ∈ Q`, `y ∈ U`, then `δ := |x-y|_∞ > 0`. In the dyadic grid in which `Q` is a cube, take closed cubes `a ∋ x`, `b ∋ y` with side in `(θδ/2,θδ]`, `θ = θ(n,C_0,c_0)` small. Then `diam a, diam b <= η_0 dist(a,b)` and `dist(a,b) ∼ δ`, so (8) applies. Since the segment from `x` to `y` meets `∂Q`, both cubes lie within `C2^{-m}ℓ` of `∂Q`, where `2^{-m}ℓ` is their side; so there are at most `C2^{m(n-1)}` such pairs for each `m`, and

`w(Q)σ(U) = (w×σ)(Q×U) <= Σ_{m>=0} C2^{m(n-1)}·C(B_0^t)²(2^{-m}ℓ)^{2n} <= C(B_0^t)²ℓ^{2n}`.

(Points `x = y` do not occur, because `U` excludes `Q`; so common atoms on `∂Q` do no harm.)
Together `A <= C(B_0^t)²`, and by symmetry `A* <= C(B_0)²`. So `𝒜_2 <= C(n,C_0,c_0)(B_0+B_0^t)`. ∎

**Second part (conditional on (H)).** Let `k ∈ 𝒦(C_0)`, `|k| >= c_0|x-y|^{-n}`. By Theorem A of `constructor_A.md`, `N ∼ 𝒜_2 + B_n + B_n^t`. Since polynomials of degree `0` are polynomials of degree `<= n`, `B_0 <= B_n` and `B_0^t <= B_n^t`, so `𝒜_2 <= C(B_n+B_n^t)` and `N <= C(B_n+B_n^t)`. Conversely `B_n <= N` and `B_n^t <= N` directly from the definitions. The constants are those of Theorem A and of the first part. ∎

---

## 6. (B+)

Let `n = 1`, `k ∈ 𝒦(C_0)`, `|k| >= c_0|x-y|^{-1}`. By Theorem B of `constructor_A.md` (conditional on (H)), `N ∼ 𝒜_2 + 𝒯 + 𝒯^t` with constants depending on `m, C_0, c_0, χ`. By (R) `𝒜_2 <= C(𝒯+𝒯^t)`, so `N <= C(𝒯+𝒯^t)`; and `𝒯, 𝒯^t <= N` trivially. ∎
So (B+) is exactly Theorem B with the `𝒜_2` condition removed; its status is that of Theorem B.

---

## 7. Special cases tested

1. *Common atoms.* `σ = w = δ_0`: all quantities are `0`. `w = δ_0 + ωδ_1`, `σ = sδ_1` (common atom at `1`), Hilbert kernel: for `J ∋ 0,1`, `T_τ1_J(0) = -s`, so `𝒯² >= s`; `𝒯^{t2} >= s/(1+ω)`; `A` for `I = [-1/2,1/2]` is `∼ s`. The bound comes from `𝒯`, not from `𝒯^t`, if `ω` is large. This is why Proposition 3 uses both tests.
2. *Kernels whose direction turns.* `k(x,y) = |x-y|^{-1}(cos(γ log|x-y|), sin(γ log|x-y|))`, `sgn(x-y)` multiplied to it or not; here `C_0 ∼ 1+γ`. Contributions of masses at distances whose ratio is `e^{π/γ}` cancel exactly, so a single test may be small even when much mass is present. The proof never integrates over a set whose diameter is comparable with its distance; the only constant that sees the turning is `η_0 ∼ c_0/C_0`.
3. *Mass near one end point.* `w = δ_0`, `σ = Σ_j s_jδ_{2^{-j}}`: with `I = [-ε,0]`, `A >= w(I)σ((0,2ε])/ (4ε²)`; Lemma 5 needs the pairs at all scales near `0`, which is why the Whitney families are infinite.
4. *Large masses that hide each other.* If a large mass of `w` lies next to a small mass of `σ`, and a large mass of `σ` next to a small mass of `w`, the two natural tests for the small pair both have large right sides; the pair of the two large masses is then itself separated and violates the assumed near-extremality ((5) in Proposition 3).

## 8. What an auditor should check

(1) The comparison (1) of the suprema at the scales `ρ_j` and `ρ_{j+1}`, and that every comparison pair in Step 3 lies in `[-R,R]` and has distance `>= ρ_{j+1}`. (2) Lemma 2 at atoms: in every application the splitting point carries no mass of the measure that is integrated. (3) The case distinction in Lemma 6(c), in particular the first shell of each group. (4) In (A+), that the covering of `Q×U` never uses a pair with `x = y`.

## 9. Numerical search (evidence only)

`code_blind_C/r_search.py` maximizes the ratio `𝒜_2/(𝒯+𝒯^t)` over discrete pairs `(w,σ)` with common atoms (6 or 12 points, masses over several orders of magnitude, hill climbing), for the Hilbert kernel, the kernel `|x-y|^{-1}`, and the vector kernels `|x-y|^{-1}(cos(γ log|x-y|), sin(γ log|x-y|))` with `γ = 3` and `8`, with and without the factor `sgn(x-y)`. Tests are taken over all intervals and a grid of smooth truncations. When this report was frozen the largest ratio found was below 2 (Hilbert kernel, 12 points); logs of the remaining kernels are added to `code_blind_C/` when they finish. No sign of a counterexample.

**Time.** Proofs complete 01:50 PT; report frozen 01:55 PT.
