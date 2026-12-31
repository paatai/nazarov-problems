Curated by Paata Ivanisvili

# Hostile audit of n017 B10 (N017): one Riesz transform, p ≠ 2: the extremal test function does not suffice

**Verdict: Theorem B21 and the Corollary are correct; the proof is complete after one condition is added to a definition (I1).** I found no gap in any estimate. Two sentences of the explanations in B10.4 (2) need repair: one is not proved in the text (I2), one has a wrong reason (I3); what they are meant to say is true, and complete replacements are given.

Text audited: n017_B911_audit_version/constructor_B10.md, md5 a47902fb8733d3bc4eeeaf815d8f7971. Used: [B4] (B4.3 and Lemma 2) and [B5] (Lemma 2), both audited by me before (n017_B45_audit_hostile.md). No blind report opened. Automated reader. Started Wed Dec 30, 14:44 PT 2026; finished: see the last line.

## 0. Claims and verdicts

| Claim | Verdict |
|---|---|
| **Theorem B21 (a)**, p < 2: tests on 𝒢_α, α ≠ 1, and all adjoint tests on 1_Rϕ(x₁) hold, sup‖T_{a,b}‖ = ∞ | **VALID WITH FIXES**: only I1 (add "σ(S) > 0" in the definition of w) |
| **Theorem B21 (b)**, p > 2: the same with α ≠ p′−1 | **VALID**; true for every 1 < p < ∞ (Proposition (b′) in I2) |
| **Theorem B21 (c)**, duality | **VALID** (given (a), (b)) |
| **Corollary**: tests on 1_R and on the extremal functions do not suffice, p ≠ 2 | **VALID** (given (a) with I1) |
| B10.4 (2), "a criterion must contain at least 1, y₁−c, \|y₁−c\|^{r′−2}(y₁−c) on the side r < 2" | **not proved** in the text for the third function; true in the form given in I2, with proof; the function 1 is redundant |
| B10.4 (2), the projections are not ℓ²-bounded on L^r, r > 2 | true; **the reason given is wrong**; correct reason in I3 |
| "sufficiency of 1, y₁−c, \|y₁−c\|^{r′−2}(y₁−c) is open" | correct; on lacunary trees the list is sufficient (R3, mine) |

## 1. Order of the constants; step table

n, p (and α only in the constants, never in the measures) → J → K = 4^J → M ≥ (CK2^J)² → H with C8^JH^{−2}K^{1/p} ≤ ⅓ → ϵ ≤ min(2^{−J−5}, 16^{−J}) with C2^JϵK^{1/p} ≤ ⅓ and C(J,M,H)ϵ^n ≤ ⅓ → the translations z_J. No circle. One pair (σ,w) serves all α at the same time.

| Step | What I checked | Result |
|---|---|---|
| (1.1) | Σ_tπ_S(t) = 1; π_S(±1) ∈ (⅓,½]; ⅓t^{−2} ≤ π_S(t) ≤ min(½,t^{−2}) for allowed digits | correct |
| geometry | \|y₁−c_S\| ≤ 2^{J+1}s_k ≤ s_{k−1}/16 on S; (St)* ⊂ S*, the (St)* are disjoint (centres ≥ s_k apart, radii s_k/4); the c_S are different | correct |
| (F1), (F2) | symmetry; every y with positive mass has X(y) ≤ 2KJ+K ≤ 3KJ (2K4^{−i} is an integer) | correct, (F2) with a better constant |
| definition of w | σ(S)^{1−p} is ∞ if S contains a forbidden digit | **I1** |
| (1.2) | p/q = p−1; the M heights have equal weight | correct |
| 1.1, y ∈ S | \|y₁−c_S−s_kt_k\| ≤ 2^{J+1}ϵs_k; r−D ≤ (y₁−c_S)²/(2D); derivative of ϱ_{a,b}(r)r^{−N} ≤ Cr^{−N−1} uniformly in a, b; Hölder on S; sum over K lengths | correct |
| 1.1, y ∉ S | \|c_S−y₁\| ≥ ⅞s_l; s_k^{N−1}s_{k−1}^{−n} = ϵ^n because N−1 = n; finitely many S | correct |
| 1.2 | R_ν ∩ {x_{S,i}} is an interval of i, g_ν is constant there; D^{−N}w ∝ 2^{iN(p−1)}; exponent −1/p+½−1/q = −½ | correct, uniform in a, b |
| 1.3 | F_S(f) = s_k∫_St_k² (terms l < k and l > k vanish by (F1)); Jensen with total weight K; Markov: P(i ∉ A(S)) ≤ ½; θK^{1/p}(J/2)(5KJ)^{−1/2} = J^{1/q}/(2√5) | correct |
| 2.1 | S not active: S ⊂ I_ν or S ∩ I_ν = ∅; relative variation of g_ν on S ≤ C_α2^Jϵ; norm ≤ C4^JϵK^{1/p} ≤ C for ϵ ≤ 16^{−J} | correct |
| (2.2) | see D2; D′ arbitrary; t = τ and τ = 0 included | correct |
| (2.3) | non-special: \|t−τ\| ≥ ¼, values of \|y₁−c_ν\| on St vary by a factor ≤ 5/3; special: π\|t\| ≤ π^{1/2} | correct |
| (2.4) | the active words that contain y form an initial piece; each ν is counted once | correct |
| (2.5) | σ(S)π^{p/2} = σ(St)π^{−(1−p/2)}, π^{−1} ≤ 3t² | correct |
| (2.6) | ≤ 3 active words of each length (the Q* of one length are disjoint); ℓ^p ⊂ ℓ²; 2^{−j(p−1)/p} = 2^{−j/q} | correct |
| (2.7) | Hölder in j (the remaining exponent 1−1/(2p) > 0) | correct |
| 2.4 | exponents 2/p, 2/(2−p); Σ_{Q∋y}W_Q^{2/(2−p)} ≤ CX(y); θ^p(KJ)^{1−p/2} = 1 | correct |
| B10.3 (a) | superposition: D4 | correct |
| B10.3 (b), (c) | D5 | correct |

## 2. The deciding points, own derivation

Notation: for a small and b large, (1.2) gives ‖T^♯f‖^p_{L^p(w)} = Σ_Sν_S|∫_St_Sf dσ|^p with ν_S = θ^pσ(S)^{1−p}, t_S = t_k on S (|S| = k−1); for all a, b "≤". Put e_S² = σ(S)^{−1}∫_St_S²dσ = |A(S)|+2π_S(1) ≤ J+1.

**D1. The norm: ‖T^♯‖ ≈ J^{1/q}, from both sides.** *Below.* f = Σ_kt_k: ∫_St_Sf dσ = σ(S)e_S². Let W = Σ_Sσ(S)e_S² = ∫X dσ. By orthogonality ‖f‖_p ≤ ‖f‖_2 = W^{1/2}, by Jensen's inequality (total weight Σ_Sσ(S) = K) Σ_Sσ(S)e_S^{2p} ≥ K^{1−p}W^p. So ‖T^♯‖ ≥ θK^{1/p−1}W^{1/2}. The mean of N_i(S) over the words of one length is ≤ K4^{−i}, hence P(i ∉ A(S)) ≤ ½ and W ≥ KJ/2. This gives ‖T^♯‖ ≥ J^{1/q}/√2 (the text has J^{1/q}/(2√5)). *Above (not in the text; a check of the scales, and of the use of Rosenthal's inequality).* The norm is the supremum of ‖Σ_Sg_St_S1_S‖_{L^q(σ)} over Σ_Sν_S^{1−q}|g_S|^q = θ^{−q}Σ_Sσ(S)|g_S|^q ≤ 1. The sums over the words of one length are martingale differences, and the inequality of Burkholder and Rosenthal (q > 2) gives
  ‖T^♯‖ ≤ C_qθ[(J+1)^{1/2}K^{1/2−1/q}+max_S(σ(S)^{−1}∫_S|t_S|^q)^{1/q}] ≤ C_q[J^{1/q}+J^{−(1/2−1/q)}],
since σ(S)^{−1}∫_S|t_S|^q ≤ C_q2^{J(q−2)} = C_qK^{q/2−1} and 1/p−1/2 = 1/2−1/q. The second term is what one cube with the extremal function |t|^{q−2}t sees: it tends to 0. The first one is seen only by many cubes with the function t. So the mechanism of the text is right, and no other contribution exists.

**D2. The tests of T^♯ for α ≠ 1.** *One cluster.* Let v_t = |t|^{−1}|t−τ|^α. For |t| ≤ |τ|/4 it is, up to the factors (5/4)^α, (4/3)^α, equal to |τ|^α|t|^{−1}, for |t| ≥ 4|τ| equal to |t|^{α−1}; with |t| = 2^i these are geometric sequences with the ratios ½ and 2^{α−1} ≠ 1. There are ≤ 8 digits with |τ|/4 < |t| < 4|τ|. So Σ_{D′}v_t ≤ C_αmax_{D′}v_t for every set D′ of digits, and (2.2) follows from 3^{−1/2} ≤ π_S(t)^{1/2}|t| ≤ 1. For α = 1, τ = 0 and all digits the quotient is (2J+2)^{1/2}: exactly here y₁−c is exceptional.
*All clusters.* For a given ν the active words form a tree with ≤ 3 words of each length. With the functions a_Q of 2.3 (Σ_{Q∋y}a_Q(y)² = h(y)²) the inequalities (2.3)-(2.7) give a stronger statement than (2.1), namely
  Σ_Sν_S(Σ_{ν: S active}|∫_St_Sf_ν dσ|²)^{p/2} ≤ C(n,p,α)θ^p∫h^pX^{1−p/2}dσ. (∗)
I derived (∗) again: first term of (2.3): Σ_SΣ_tσ(St)π_S(t)^{−(1−p/2)}⟨a_S^p⟩_{St} ≤ 3∫Σ_{S∋y}a_S^p|t_S|^{2−p}dσ and Hölder's inequality in S with 2/p, 2/(2−p). Second term: with x_Q = (σ(Q)/σ(U))⟨a_Q^p⟩_Q^{1/p} the sum over Q ⊆ U, |Q| = |U|+j, is ≤ √3(Σ_Qx_Q²)^{1/2} ≤ √3(Σ_Qx_Q^p)^{1/p}, and x_Q^p = (σ(Q)/σ(U))^{p−1}σ(U)^{−1}∫_Qa_Q^p ≤ 2^{−j(p−1)}σ(U)^{−1}∫_Qa_Q^p; the sum over j converges, and the weights W_Q satisfy Σ_{Q∋y}W_Q^{2/(2−p)} ≤ CX(y). From (∗) the test constant is ≤ C(n,p,α)(max X/(KJ))^{1/p−1/2} ≤ C(n,p,α). So (F2) is used at one place only, and the rule "digits that were used too often are forbidden" is what makes it true at every point.

**D3. The adjoint tests.** For fixed S all points x_{S,i} have the first coordinate c_S. So a function 1_Rϕ(x₁) is on them a constant times the indicator of an interval of indices i, and since D_{S,i}^{−N}w_{S,i} grows geometrically in i, only the highest point in R counts. Hence Σ_ν|T^♯*g_ν|² is on S, for the contribution of S, at most C(s_kt_k)²Σ_i(D_{S,i}^{−N}w_{S,i})²Γ_{S,i}² with D_{S,i}^{−N}w_{S,i} = M^{−1/p}θs_k^{−1}σ(S)^{−1/q}w_{S,i}^{1/q}. Hölder's inequality on the M terms (exponent q/2 > 1) costs M^{1/2−1/q}; together this is M^{−1/2}. The K lengths and |t_k| ≤ 2^J cost K2^J, and M is chosen after J. The norm of T does not notice M, because Σ_iw_{S,i}D_{S,i}^{−Np} does not depend on M. Correct for all a, b (|ϱ_{a,b}| ≤ 1).

**D4. Superposition.** The off-diagonal part is dominated by a positive operator of norm ≤ 1 if the translations z_J are chosen one after the other and |z_J| → ∞ fast (the masses do not depend on z_J); it satisfies every quadratic test. On the J-th configuration 1_Rg is again such a function with the same cube and the translated c; the p-th powers of the two sides of the diagonal part add. A cube may meet many configurations. Locally finite: yes, finitely many points in each ball. Supports disjoint: heights D_{S,i} > 0. For given J one takes a small, b large, so sup‖T_{a,b}‖ ≥ cJ^{1/q}−1 for each J. Correct.

**D5. (b) and (c).** p > 2, σ = Σ_{k≤K}K^{−1}2^{kp′}δ_{2^{−k}e₁}, w = Σ_{j≤M}2^{jNp}δ_{2^je₂}, M = ⌈K^{p/2}⌉. The kernel at (2^je₂,2^{−k}e₁) is −2^{−k}2^{−jN}(1+4^{−j−k})^{−N/2}. With v_k = 2^{k(p′−1)}f(2^{−k}e₁) one has ‖f‖_p^p = K^{−1}Σ_k|v_k|^p and ‖Tf‖_p ≤ M^{1/p}K^{−1}Σ_k|v_k|, with "≥ c" for v_k ≥ 0. So v_k = 1 shows ‖T‖ ≥ cM^{1/p} ≥ cK^{1/2}. If Σ_I|v_k| ≤ C(Σ_Iv_k²)^{1/2} on intervals I, then with V_k² = Σ_ν|v_{ν,k}|² the left side of the quadratic test is
  ≤ CM^{1/p}K^{−1}(Σ_kV_k²)^{1/2} ≤ CM^{1/p}K^{−1/2}(K^{−1}Σ_kV_k^p)^{1/p} ≤ C‖(Σ_ν|f_ν|²)^{1/2}‖_p.
For g ∈ 𝒢_α the v_k are geometric with the exponents p′−1−α ≠ 0 (2^{−k} ≥ 4|c|) and p′−1 > 0 (2^{−k} ≤ |c|/4), up to ≤ 4 indices (the text says 5). T*: all points of w have x₁ = 0; with u_j = 2^{jN(p−1)}g(2^je₂) one has ‖g‖_{p′} = ‖u‖_{ℓ^{p′}} and ‖T*g‖_{p′} ≤ Σ_j|u_j|; only the largest j in R counts, and ℓ^{p′} ⊂ ℓ². (c): the kernel of T*_{a,b} is −k_{a,b}(y,x). In the Corollary one needs α = 0 and α = p′−1 > 1 for p < 2, and by (c) α = 0 and α = p−1 > 1 for T* if p > 2. All correct.

## 3. Attack points of the task

1. **Families of cubes.** *Cubes that cut clusters:* E_ν contains the endpoints of I_ν = R_ν ∩ ℝe₁, so a cut word is active, and a word that is not active lies completely in I_ν or outside. *Repeated cubes, very different sizes, different c_ν, λ_ν for the same cube:* the sums over ν are taken inside a_Q before anything depends on the size; no counting of cubes occurs. *Cubes that contain c_ν or not:* no difference. Critical example: 1_R with S ∩ R = {t ≥ 2^i}. One cube: ratio θ2^{i(2/p−1)} ≤ J^{−(1/p−1/2)}; all words S at the same time: ≈ θK^{1/p−1/2} = J^{−(1/p−1/2)}. Both tend to 0. No counterexample.
2. **Truncations.** ϱ_{a,b}(D_{S,i}) is one number for the whole cluster, |ϱ_{a,b}| ≤ 1, and E does not depend on a, b. The cancellation (F1) is used only inside one cluster at one height, so a cut-off never destroys it. Correct for the smooth truncations of the text; for sharp ones see R2.
3. **Tree probability.** π_S depends on S only through the numbers N_i(S); σ is a probability; symmetry in the sign of each digit holds. Words with a forbidden digit: I1.
4. **Lower bound by one function:** D1, correct, and the upper bound shows that J^{1/q} is the true size.
5. **Rosenthal's inequality** is used only in "Idea of (a)", and there it is quoted correctly: for i.i.d. symmetric digits and q = p′ > 2 the norm of (g_S) ↦ Σg_St_S1_S, from Σσ(S)|g_S|^q ≤ 1 to L^q(σ), is ≈ (E|t|^q)^{1/q}+K^{1/2−1/q}(Et²)^{1/2}. The proof does not need it. (The digits of B10.1 are not independent; the martingale form gives D1.)
6. **Superposition:** D4. **Duality:** D5.
7. **Consistency with known theorems.** (i) p = 2: α = 1 is then also the extremal function, and in the construction θ = 1, ‖T^♯‖ ≈ J^{1/2}, seen by the tests on y₁−c; no conflict with [B3]. (ii) Kernels without zeros ([A], n = 1): not concerned, k vanishes on x₁ = y₁ and all clusters use this zero. (iii) Vector of Riesz transforms (arXiv:2612.37913: quadratic tests on indicators suffice): in (a) the second component has the kernel D|x−y|^{−N} ≈ D^{−n}, and the pair (S, x_{S,M}) alone gives the norm ≥ cM^{−1/p}θ2^MH, which is large, and indicators see it. No conflict. (iv) Sawyer's theorem for the Poisson integral: in (b) the kernel has one sign, and exactly his dual test function (the extremal one) is left out.
8. **Is the example degenerate?** Yes: σ lives on a line, w on points far above it, and from there R₁f is a first moment F_S(f). A_p fails for the pair. This is allowed for one Riesz transform and arbitrary measures (A_p is not necessary), but the text should say it. For doubling measures nothing is claimed and nothing follows.

## 4. Numerics (n = 2; no proof value; programs in n017_B10_audit_code/)

*Exact kernel against T^♯* (J = 1, K = 4, all words): ‖|R₁−T^♯|‖ = 0.011 (p = 1.5), 0.009 (p = 1.2) for M = 1, H = 2^7, ϵ = 2^{−16}; 0.33 and 0.25 for M = 3. With ϵ = 2^{−9} it is 129 and 112: the order "H, M before ϵ" is needed (the size is (2^MH)³ϵ²).

*Small trees, all intervals (also cutting ones), many c, both signs, families by ascent over weights; lower bounds of the constants:*

| p; J, K; points | norm of T^♯ | tests α = 0 | ½ | 1 | p′−1 | 3 |
|---|---|---|---|---|---|---|
| 1.5; 1, 4; 176 | 1.60 | 1.39 | 1.39 | 1.40 | 1.37 | 1.40 |
| 1.5; 2, 5; 3232 | 1.76 | 1.31 | 1.39 | 1.46 | 1.42 | 1.30 |
| 1.2; 1, 4; 176 | 2.06 | 1.84 | 1.87 | 1.88 | 1.84 | 1.85 |
| 1.2; 2, 5; 3232 | 2.15 | 1.71 | 1.76 | 1.73 | 1.72 | 1.72 |

(K = 5 instead of 16 for J = 2, because 6^16 words cannot be listed.) For J ≤ 2 nothing can be decided: J^{1/q} is ≤ 1.26.

*Growth, K = 4^J, Monte Carlo over the words, p = 1.5, J = 1, …, 6.* ‖T^♯f‖/‖f‖ for f = Σt_k: 1.43, 1.60, 1.78, 1.88, 1.97, 2.01 (bound of D1: J^{1/3}/√2). Families {|t_S|^αsgn(t_S)1_S}_S, all S together: α = 1: 1.31, 1.45, 1.59, 1.70, 1.81, 1.91 (grows); α = 0: 1.24, 1.27, 1.28, 1.27, 1.25, 1.22; α = 2: 1.27, 1.35, 1.37, 1.35, 1.33, 1.31; α = 3: 1.19 → 1.02; α = ½: 1.29, 1.39, 1.48, 1.54, 1.58, 1.60 (still rising, increments .10, .09, .06, .04, .02; the limit order is J^{−1/6}).

*(2.2), supremum over τ and all D′, J = 5, 10, 20, 40:* α = 0: 2.41–2.45; ½: 3.01–3.41; 2: 2.85–3.46; 5: 2.68–2.86; 0.9 and 1.1: 3.44, 4.58, 5.99, 7.2–7.4 (bounded, but C_α is large near 1); α = 1: 3.46, 4.69, 6.48, 9.06 = (2J+2)^{1/2}.

## 5. Issues, with the exact text of the fixes

**I1 (to be fixed; the only fix the theorem needs).** In B10.1 w_{S,i} contains σ(S)^{1−p}; for a word with a forbidden digit σ(S) = 0 and this is ∞. After (1.1) insert:
> "From now on a *word* is a word S with σ(S) > 0, and a digit after S is a digit t with π_S(t) > 0; the other ones do not occur in supp σ."

and in the definition of w write "For every word S of length k−1 < K with σ(S) > 0 and 1 ≤ i ≤ M …". Nothing else changes ((F1) is a sum over allowed digits, which are symmetric).

**I2 (to be fixed; explanation, not theorem).** B10.4 (2), first sentence. (i) That |y₁−c|^{r′−2}(y₁−c) is needed on the side r < 2 follows neither from (a) nor from (b). It is true. (ii) "must contain 1" is not correct as stated: 1_R is the limit of −c^{−1}(y₁−c)1_R and of |c|^{1−r′}|y₁−c|^{r′−2}(y₁−c)1_R (c → −∞), and the quadratic tests pass to the limit for fixed a, b, so 1_R is contained in the closure of both families. Replace the sentence by:
> "(2) So a criterion for p ≠ 2 with tests on cubes and functions from finitely many classes 𝒢_α must use on the side r < 2 both classes 𝒢₁ and 𝒢_{r′−1}, and on the side r > 2 the class 𝒢_{r′−1}. For 𝒢₁ this is (a), for 𝒢_{r′−1} it is (b) if r > 2 and Proposition (b′) if r < 2. The natural list is therefore y₁−c and |y₁−c|^{r′−2}(y₁−c), c ∈ ℝ, for r < 2, and |y₁−c|^{r′−2}(y₁−c), c ∈ ℝ, for r > 2. (The function 1 is a limit of both families, c → −∞.) Whether this is enough is open."
>
> "**Proposition (b′).** Let 1 < p ≤ 2. There are σ, w (sums of point masses, no common points) with sup‖T_{a,b}‖ = ∞ for which the quadratic tests hold, uniformly in a, b, for T_{a,b} on all 1_Rg, g ∈ 𝒢_α, for every α ≥ 0, α ≠ p′−1, and for T*_{a,b} on all 1_R(x)ϕ(x₁).
> *Proof.* q = p′, K ≥ 1, K₁ = ⌈K^{q/2}⌉, u_i = 2^{−i}, h_j = 2^{−jN}, σ = Σ_{i≤K₁}u_i^{−q}δ_{u_ie₁}, w = Σ_{j≤K}K^{−1}h_j^{−p}δ_{2^je₂}. The kernel of T_{a,b} at (2^je₂,u_ie₁) is −u_ih_jm_{ij} with 0 ≤ m_{ij} ≤ 1, and m_{ij} ≥ c for a small, b large. *T.* Let ψ_i = u_i^{1−q}f(u_ie₁). Since (q−1)p = q, ‖f‖_p^p = Σ|ψ_i|^p, and |T_{a,b}f(2^je₂)| ≤ h_jΣ_i|ψ_i|. For f_ν = 1_{R_ν}g_ν, g_ν ∈ 𝒢_α, ψ_{ν,i} ≠ 0 only on an interval of indices, and |ψ_{ν,i}| = |λ_ν|2^{i(q−1)}|2^{−i}−c_ν|^α is comparable with |λ_ν|2^{i(q−1−α)} if 2^{−i} ≥ 4|c_ν|, with |λ_ν||c_ν|^α2^{i(q−1)} if 2^{−i} ≤ |c_ν|/4; at most 4 other i exist. So Σ_i|ψ_{ν,i}| ≤ C(Σ_i|ψ_{ν,i}|²)^{1/2}, C = C(p,α). As Σ_jK^{−1}h_j^{−p}h_j^p = 1 and p ≤ 2,
>   ‖(Σ_ν|T_{a,b}f_ν|²)^{1/2}‖_{L^p(w)} ≤ C(Σ_iΣ_ν|ψ_{ν,i}|²)^{1/2} ≤ C(Σ_i(Σ_ν|ψ_{ν,i}|²)^{p/2})^{1/p} = C‖(Σ_ν|f_ν|²)^{1/2}‖_{L^p(σ)}.
> *T\*.* g_ν = 1_{R_ν}ϕ_ν(x₁) is constant on R_ν ∩ supp w, and h_j·K^{−1}h_j^{−p} grows geometrically in j. With Γ_j² = Σ_ν|g_ν(2^je₂)|², G_j = h_j^{1−p}Γ_j we have ‖Γ‖^q_{L^q(w)} = K^{−1}ΣG_j^q ((p−1)q = p), hence
>   (Σ_ν|T*_{a,b}g_ν(u_ie₁)|²)^{1/2} ≤ Cu_iK^{−1}(Σ_jG_j²)^{1/2} ≤ Cu_iK^{−1/2−1/q}(Σ_jG_j^q)^{1/q} = Cu_iK^{−1/2}‖Γ‖_{L^q(w)},
> and since Σ_iu_i^{−q}u_i^q = K₁, the norm in L^q(σ) is ≤ CK₁^{1/q}K^{−1/2}‖Γ‖ ≤ C‖Γ‖. *Norm.* f(u_ie₁) = u_i^{q−1}: ψ_i = 1, ‖f‖_p = K₁^{1/p}, ‖T_{a,b}f‖_p ≥ cK₁, so ‖T_{a,b}‖ ≥ cK₁^{1/q} ≥ cK^{1/2} for a small, b large. Superposition for K = 4^l as in [B4], B4.3. ∎"

(The block is the one of [B5], Lemma 2; checked also numerically, check_block_b_prime.out: the norm is K^{1/2}, the tests stay bounded except for α = p′−1.) So (b) may be stated for all 1 < p < ∞.

**I3 (to be fixed; explanation).** B10.4 (2), example: for r > 2 the bound Σ_S‖f_S‖_r^r ≤ 1 does not control ‖(Σ_S|f_S|²)^{1/2}‖_r (ℓ² is larger than ℓ^r). Replace "(Example: … ≤ 1.)" by:
> "(Example: a tree as in B10.1 with K = ⌈Λ^{r′}⌉ generations and independent digits, ±Λ with probability Λ^{−r′} and ±1 otherwise; S runs through the words, which are the traces of dyadic intervals of a suitable lattice if ϵ is small. For f_S = 1_{{|t_S| = Λ}}sgn t_S on S the projections have modulus ≥ ½Λ^{1−r′} at the points of S with |t_S| = 1. So the square function of the projections is ≥ cK^{1/2}Λ^{1−r′} ≥ cΛ^{1−r′/2} on a set of measure ≥ ½, and this tends to ∞ with Λ. But Σ_S|f_S|² is the number of the digits ±Λ; it has a binomial distribution with mean ≤ 2, so ‖(Σ_S|f_S|²)^{1/2}‖_r ≤ C_r.)"

**I4 (cosmetic).** (i) (F2): "≤ 3KJ" (the last use of ±2^i needs N_i < 2K4^{−i}, an integer). (ii) B10.3 (b): "at most 4 other k". (iii) 1.1: write |T_{a,b}f−T^♯f| ≤ E|f|, and state the two conditions ηK^{1/p} ≤ ½ and C(J,M,H)ϵ^n ≤ ½. (iv) 1.3: with W = ∫X dσ in both places one gets J^{1/q}/√2.

**I5 (to be added; scope).** Both pairs violate the two-weight A_p condition: in (a) w({x_{S,M}})^{1/p}σ(S)^{1/q}D_{S,M}^{−n} = M^{−1/p}θ2^MH → ∞, in (b) one point of w and σ give ≥ cK^{−1/p′}2^K. Add after the Corollary:
> "*Remark.* The pairs σ, w in (a) and (b) do not satisfy the two-weight A_p condition. For one Riesz transform and arbitrary measures this condition is not necessary for boundedness. Theorem B21 says nothing about pairs that satisfy it, in particular about doubling measures."

## 6. Remarks (mine, not audited)

**R1. Convex sets.** The proofs use of a cube only that it meets a line in an interval (I_ν in B10.2, the indices i in 1.2, k and j in (b)). So Theorem B21 holds for tests on all bounded convex sets R (balls, boxes in any position), not only on cubes.

**R2. Sharp truncations.** Theorem B21 holds also with 1_{(a,b)}(|x−y|) in place of ϱ_{a,b}(|x−y|). In (b), (b′) and in the superposition only |k_{a,b}| ≤ |k| is used. In (a) let x = x_{S,i}, y ∈ S; then D_{S,i} ≤ |x−y| < 2D_{S,i}. For given S the intervals [D_{S,i},2D_{S,i}), i ≤ M, are disjoint, so at most two indices i are exceptional, namely those whose interval contains a or b; for the others the cut-off is constant on S and 1.1 applies. For exceptional i the kernels of T_{a,b} and T^♯ are both ≤ 2^{J+1}s_kD_{S,i}^{−N}, and by (1.2), where each i has the share 1/M, this part of the error has the norm ≤ (2/M)^{1/p}2^{J+2}K^{1/p} ≤ 1 if M ≥ M(J). The rest of the proof uses only that the factors at the points x_{S,i} lie in [0,1].

**R3. On lacunary trees the list y₁−c, |y₁−c|^{r′−2}(y₁−c) (and 1) is sufficient.** So examples of the type of B10.1 cannot refute the remaining candidate. *Setting.* 𝒮 a finite tree of sets of positive finite σ-measure (each S that is not a leaf is the disjoint union of its children; below S is never a leaf), t_S a real function on S that is constant on each child, ν_S > 0, Vf = (∫_St_Sf dσ)_S from L^p(σ) to ℓ^p(ν), q = p′, t̄_S the mean of t_S on S, t⁰_S = t_S−t̄_S. (T^♯ is of this form; in B10.1 t̄_S = 0.) *Claim.* ‖V‖ ≤ C_pA if V satisfies with the constant A the tests on 1_R (one R at a time), on |t⁰_R|^{q−2}t⁰_R1_R (one R at a time) and, if p < 2, the quadratic test on the functions λ_Rt⁰_R1_R.
*Proof.* (1) The first test gives Σ_{S⊆R}ν_S|t̄_S|^pσ(S)^p ≤ A^pσ(R); by Carleson's embedding theorem f ↦ (|t̄_S|∫_S|f|dσ)_S has the norm ≤ C_pA. It is positive, so it satisfies all quadratic tests, and we may replace V by V⁰f = (∫_St⁰_Sf dσ)_S and A by C_pA. Keeping only the terms S = R we get
  ν_S(∫_S|t⁰_S|^q)^{p−1} ≤ A^p, (E)  Σ_Sν_S|λ_S∫_S(t⁰_S)²|^p ≤ A^p∫(Σ_Sλ_S²(t⁰_S)²1_S)^{p/2}dσ. (L)
(2) ‖V⁰‖ is the supremum of ‖Σ_Sg_St⁰_S1_S‖_{L^q(σ)} over Σν_S^{1−q}|g_S|^q ≤ 1, and the sums over one generation are martingale differences. By (E), ∫_S|t⁰_S|^q ≤ A^qν_S^{1−q}. If p ≥ 2, the inequality of von Bahr and Esseen (1 ≤ q ≤ 2) gives ‖V⁰‖^q ≤ 2A^q. Let p < 2, A = 1. By Burkholder and Rosenthal the norm is ≤ C_q(‖Σ_S|g_S|²e_S²1_S‖_{q/2}^{1/2}+1), e_S² = σ(S)^{−1}∫_S(t⁰_S)². Put m = 2/(2−p), a_S = ν_Sσ(S)^{p−1}e_S^p, b_S = a_S^m, s = (q/2)′ = p/(2−p). By duality and Hölder's inequality the first term is ≤ sup{(Σ_Sb_Sσ(S)⟨h⟩_S^s)^{1/(2s)} : h ≥ 0, ‖h‖_s = 1} (use 2(q−1)/q = 2/p, 2s/p = m, s−1 = (p−1)m). So by Carleson's theorem it is enough that
  Σ_{S⊆R}b_Sσ(S) ≤ C_pσ(R) for all R. (C)
(3) With λ_S = κ_S/e_S, (L) and E(ΣX_k)^ρ ≤ C_ρE(ΣE_{k−1}X_k)^ρ (X_k ≥ 0 adapted, ρ = p/2 < 1; Lenglart 1977) give Σ_Sσ(S)a_S|κ_S|^p ≤ C₂∫(Σκ_S²1_S)^{p/2}dσ. One S: b_S ≤ C₂^m. Given R and λ, let 𝒰 be the set of the S ⊆ R with Σ_{S⊆S′⊆R}b_{S′} ≤ λ, κ_S² = b_S on 𝒰 and 0 otherwise; since a_Sb_S^{p/2} = b_S, ∫Σ_𝒰b_S1_S ≤ C₂λ^{p/2}σ(R). The maximal S ⊆ R outside 𝒰 have a union E on which Σ_𝒰b_S1_S ≥ λ−C₂^m; so σ(E) ≤ ½σ(R) if λ = λ(p) is large. If B is the best constant in (C) (finite tree), then B ≤ C₂λ^{p/2}+½B. ∎
A counterexample to the remaining candidate must therefore use clusters with several scales in one step (y₁−c not nearly constant on the children), or points of w among the points of σ.

## 7. The question of the sheet; novelty; what was not checked

**Sheet.** N017 asks for a real-variable necessary and sufficient condition for two-weight estimates of Calderón–Zygmund operators. B21 is a negative result about one possible form of such a condition for one Riesz transform, n ≥ 2, p ≠ 2: the quadratic tests on 1_R and on the extremal functions of one cube are necessary, but not sufficient; also the functions y₁−c have to be tested. It gives no criterion. Open: whether 1, y₁−c, |y₁−c|^{r′−2}(y₁−c) suffice (true in the model R3); what happens for pairs that satisfy the A_p condition.

**Novelty and credit** (two short searches). Nearest results: M. Alexis, J. L. Luna-Garcia, E. Sawyer, I. Uriarte-Tuero, arXiv:2308.15739 (one Riesz transform in the plane, p ≠ 2: *scalar* tests on indicators and A_p do not suffice, even for doubling measures); J. Li, E. T. Sawyer, C.-Y. Shen, B. D. Wick, arXiv:2612.37913 (22 December 2026; the *vector* of Riesz transforms: quadratic tests on indicators suffice for all p; I searched its text for statements on a single component with p ≠ 2 and found none); Sawyer, Trans. AMS 308 (1988), for the dual test function t^{p−1} of the Poisson integral. Neither contains B21, and B21 does not improve them. I found nothing on tests with |y₁−c|^{p′−2}(y₁−c) for one Riesz transform; this is no proof of novelty. Plainly: the candidate that the Corollary refutes was proposed in [B4], B4.5, not in the literature as far as I saw. So B21 should be printed as a proposition that explains what a criterion must contain, not as progress on the characterization itself. For the construction (a tree whose digits have second moments spread evenly over many scales) I found no source; the principle behind it is Rosenthal's inequality.

**Not checked:** [B4] and [B5] again (only the parts used); [A], [B3], [B7] (only quoted in B10.4); R1–R3 have no second reader. The numerics have no proof value.

## 8. Log
- 14:44 PT. Skeleton saved.
- 14:49 PT. Text read completely; first derivation of every step: (1.1), (F1), (F2) (even X <= 3KJ), (1.2), 1.1 (both parts of E, order J, M, H, ϵ), 1.2 (exponent −1/2), 1.3 (F_S(f), Jensen, Markov, J^(1/q)), 2.1, (2.2), (2.3), (2.4), (2.5), (2.6), (2.7), 2.4, B10.3 (a), (b), (c), Corollary: no error found. Found: (1) words with σ(S) = 0 must be excluded in the definition of w (σ(S)^(1−p)); (2) B10.4 (2): "must contain at least …" is not proved for |y_1−c|^(r'−2)(y_1−c) on the side r < 2 (true, by the block of [B5], Lemma 2); (3) B10.4 (2), example: Σ‖f_S‖_r^r <= 1 does not bound the square function for r > 2 (true by another reason).
- 15:00 PT. Second reading completed, every estimate repeated: again no error in B21. Numerics finished (J = 1 complete, J = 2 with five generations, growth for K = 4^J up to J = 6, inequality (2.2), block for Proposition (b′)). Writing the report.
- 15:10 PT. Report written in five parts, read once more completely, small corrections. Found while writing: 1_R is redundant in the list (I2), both pairs violate A_p (I5), sufficiency on lacunary trees (R3). Programs cleaned and run again, same output.
- Finished Wed Dec 30, 15:10 PT 2026.
