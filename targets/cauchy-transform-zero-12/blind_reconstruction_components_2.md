Curated by Paata Ivanisvili

# N054, surfaces with several components (Theorems H3, H6, H4): blind reconstruction 2

Started: 30 December 2026, 09:12 PM PT. Input: EX/blind_inputs/N054_components_blind_L1.md (md5 93afe83d…), the earlier input files that it refers to, my own reports n054_ends_blind_2.md ("[E]"), n054_ends2_blind_2.md ("[E2]"), n054_B1_blind_reconstruction.md, n054_C2a_blind_reconstruction.md ("[2a]"). None of the excluded files was opened. H1, H2, Lemma 3 and H5 are not part of this task and are not used.

**Verdict: H6, H4 and "the numbers R_i cannot be omitted" are PROVED as stated; H3 is PROVED with one change: in (c) X must have at least one end.** Level 1 (no hints). No gap is known to me. What is only quoted is listed in Section 7.

| Claim | Verdict | Level |
|---|---|---|
| H3 (a), (b), (d), O connected | PROVED (Section 2) | 1 |
| H3 (c), O connected | PROVED WITH CHANGES (Section 2.3): one has to assume that X has at least one end; for X without ends use (d) | 1 |
| H3, O not connected (system written down in 3.1) | PROVED (Section 3), with the same change in (c) | 1 |
| H6 (systems for all components together) | PROVED (Section 4) | 1 |
| H4 (all surfaces) | PROVED (Section 5) | 1 |
| "the numbers R_i cannot be omitted" (H4) | PROVED by an example (Section 6) | 1 |

## 0. Plan

1. *Tools.* Area identity: ‖K_J‖²-‖J∘t-s_0-S_J‖² = ∫|J'|²dA over the complement of t(X). Balance of L∘t in terms of the jets of t. A lemma of Runge type: if ∫_Δ|p|² <= ∫_{ℂ∖G}|p|² for all polynomials p, G open and connected, ∞ ∈ G, then Δ∩G = ∅.
2. *H3.* The free disc is a part of the complement; this gives (0.2). Conversely the limit of the solutions is an embedding by [E2]; w_0 stays bounded (J(ω) = ω²), and the Runge lemma shows that the disc is free.
3. *H3, O not connected.* The same inequality for every pole y_i, with the image of the disc under ω ↦ b_{i,1}/(ω-b_{i,0}).
4. *H6.* The other components lie in the complement: ‖g_J‖²+Σ_c‖J∘w_i‖²_{X_c} <= ‖K_J^i‖². The bounds R_c keep the components from shrinking to points in the limit; then injectivity as in [E2, 4.1, 6.4].
5. *H4.* Weak limits in 𝒜_i converge a.e. (averages along the two flows are integral operators); lower semicontinuity.
6. *R_i:* a component that fills the sphere and one that can be shrunk.

## 1. Tools

Notation of [E2]: X_r, 𝒲, 𝒜_y, S_A, K_A for a base point y with the coordinate q; ⟨g,K_n⟩ = πn[g]_{0,n}. "Embedding with a simple pole at y": t = c/q+O(1) at y. For an a.e. open connected X, O is regarded as X up to null sets ([E2, Lemma 3.1]).

**Lemma 1.1 (area identity).** *Let t be an embedding of the connected surface X with a simple pole at y, J a polynomial, J∘t = Σ_{n>=1}s_nq^{-n}+s_0+O(q), g = J∘t-s_0-S_J. Then* (1.1) ‖K_J‖²-‖g‖² = ∫_{ℂ∖t(X)}|J'|²dA.
*Proof.* This is the proof of [E2, Proposition 2.3], where the inequality (2.4) is now used as an identity: by (F1) ∫_{X_r}|(J∘t)'|² = ∫_{t(X_r)}|J'|²dA, and the integral of |J'|² over the domain inside the curve t(|q| = r) is πΣn|s_n|²r^{-2n}+o(1). The difference is the integral over ℂ∖t(X). The left sides were compared there: ∫_{X_r}|(J∘t)'|² = πΣn|s_n|²r^{-2n}+‖g‖²-‖K_J‖²+o(1). ∎

**Lemma 1.2 (balance of L∘t).** *Let t = 1/q+O(q) at y_0, t = t_j+A_jq_j+D_jq_j²+… at an isolated end x_j ≠ y_0, and L(ω) = (αω+β)/(γω+δ), αδ-βγ ≠ 0. L∘t is balanced at x_j, or L(t_j) = ∞, if and only if*
(1.2) (γt_j+δ)(D_j(γt_j+δ)-γA_j²) = 0.
*If y_0 is an end, then L∘t is balanced at y_0, or L∘t(y_0) = ∞, if and only if γδ = 0.*
*Proof.* If γt_j+δ = 0, L(t_j) = ∞. Otherwise the coefficient of q_j² of L∘t is (αδ-βγ)(D_j(γt_j+δ)-γA_j²)/(γt_j+δ)³. At y_0: L∘t(y_0) = ∞ iff γ = 0. If γ ≠ 0, L∘t = α/γ-((αδ-βγ)/γ)/(γt+δ), and 1/(γt+δ) = (1/γ)(q-(δ/γ)q²+O(q³)), so the coefficient of q² vanishes iff δ = 0. ∎

**Lemma 1.3 (Runge).** *Let G ⊂ S² be open and connected, ∞ ∈ G, E ⊂ ℂ∖G measurable, Δ ⊂ ℂ an open disc, and suppose* (1.3) ∫_Δ|p|²dA <= ∫_E|p|²dA *for all polynomials p. Then Δ∩G = ∅.*
*Proof.* Otherwise let B ⊂ Δ∩G be a closed disc. K := (ℂ∖G)∪B is compact, and S²∖K = G∖B is connected (a path in G can be led around B). The function that is 1 near B and 0 near ℂ∖G is holomorphic in a neighbourhood of K. By Runge's theorem there are polynomials p_n that converge to it uniformly on K. Then ∫_E|p_n|²dA → 0, since E ⊂ ℂ∖G is bounded, while ∫_Δ|p_n|²dA >= ∫_B|p_n|²dA → |B| > 0. This contradicts (1.3). ∎
*Every polynomial p is J' for a polynomial J with J(0) = 0.*

## 2. Theorem H3, O connected

**Proposition 2.1.** *Let X be connected and a.e. open, O connected, x_0 ∈ O the base point (an end or not), δ > 0, Δ(w) := {|ω-w| < δ}. (i) If t ∈ EMB_0 and |Δ(w_0)∩t(X)| = 0, then the coefficients of t together with w_0 satisfy (G_N^δ) for all N >= 2. (ii) For every N >= 2 let a solution of (G_N^δ) be given. Then a subsequence converges coefficientwise, with w_0^{(N)} → w_0, and the limits of the b_n, t_j, A_j, D_j are the coefficients of some t ∈ EMB_0 with t(O)∩Δ(w_0) = ∅.*
*Proof.* (i) Let J have the degree <= N, g = J∘t-s_0-S_J. By (1.1) ‖K_J‖²-‖g‖² >= ∫_{Δ(w_0)}|J'|²dA = B_δ(J), so B_δ(J) <= ‖K_J‖² and ‖g‖² <= ‖K_J‖²-B_δ(J). LS = ⟨g,Y⟩ with Y = Σz_nK_n+Σy_{j,i}K_{j,i} ([E2, (2.5)]), so |LS|² <= ‖g‖²‖Y‖². This is (0.2).
(ii) (0.2) implies (G_N). So [E2, 5.2] gives the convergent subsequence for b_n, t_j, A_j, D_j. *w_0^{(N)} is bounded:* for J(ω) = ω² we have J(q^{-1}+b_1q+…) = q^{-2}+2b_1+O(q), so K_J = K_2, and B_δ(J) = π(4|w_0|²δ²+2δ⁴) <= ‖K_2‖². (Here N >= 2 is used.) Take a further subsequence with w_0^{(N)} → w_0. In the limit |ℓ_J(Y)|² <= (‖K_J‖²-B_δ(J))‖Y‖² for all J and all finite Y, in the notation of [E2, (5.2)], with B_δ(J) formed with the limit w_0. So the elements g_J ∈ 𝒜 of [E2, 5.2] satisfy
(2.1) ‖g_J‖² <= ‖K_J‖²-B_δ(J).
By [E2, 5.3, 5.4] f = S_1+g_{J_1} has the limits as coefficients, J∘f = s_0+S_J+g_J for all J, f is injective on O, and f ∈ EMB_0. The set G := f(O) is open and connected, ∞ = f(x_0) ∈ G, and f(X) = G up to a null set. (1.1) for t = f and (2.1) give
 ∫_{Δ(w_0)}|J'|²dA = B_δ(J) <= ‖K_J‖²-‖g_J‖² = ∫_{ℂ∖G}|J'|²dA for all polynomials J.
By Lemma 1.3 Δ(w_0)∩G = ∅. ∎

**2.2. Proof of (a), (b), (d).** *A Möbius map L and free discs:* if |Δ∩Y(X)| = 0 for a disc Δ ⊂ ℂ, then L∘Y leaves a disc in ℂ free, namely L(Δ') for a disc Δ' ⊂ Δ whose closure does not contain L^{-1}(∞).
*(a)* If Y is balanced, Y(x_0) = ∞, and leaves a disc free, then t = (Y-β)/α ∈ EMB_0 for suitable α ≠ 0, β leaves a disc Δ(w_0) free, with some radius δ > 0, and D_j = 0 for j >= 1 ([E2, Lemma 1]; no condition if there are no ends). By 2.1(i) its coefficients solve (G_N^δ) for all N. Conversely, solutions with D_j = 0 have by 2.1(ii) a limit t ∈ EMB_0 with D_j = 0 for all j >= 1 that leaves Δ(w_0) free. t is balanced, and t(x_0) = ∞.
*(b)* Let Y be balanced without an end at ∞ and leave a disc free. If X has ends, Y = β+α/t with t ∈ EMB_0, t_jD_j = A_j² ([E2, Section 1]); if X has no end, let t ∈ EMB_0 be any map L∘Y. t leaves a disc free; use 2.1(i). Conversely, the limit t in 2.1(ii) satisfies t_jD_j = A_j² for all j >= 1, so 1/t is balanced and has no end at ∞ ([E2, Section 1]), and it leaves a disc free.
*(d)* Let X have no end. If Y is bounded, it leaves a disc free; so does t = L∘Y ∈ EMB_0; use 2.1(i). Conversely, the limit t in 2.1(ii) satisfies |t-w_0| >= δ a.e., so 1/(t-w_0) is a bounded embedding; there is no condition of balance. ∎

**2.3. Part (c).** *Let X have at least one end, so that x_0 is an end.* If Y is a bounded balanced embedding, then no end point is ∞ and Y = β+α/t, t ∈ EMB_0, t_jD_j = A_j² ([E2, Section 1]; the balance at x_0 is used here). |Y-β| <= R a.e. gives |t| >= |α|/R =: δ a.e. So t leaves Δ(0) free, and 2.1(i) with w_0 = 0 gives solutions of (G_N^δ). Conversely, the limit t in 2.1(ii) for w_0^{(N)} = 0 has t(O)∩{|ω| < δ} = ∅ and t_jD_j = A_j². So 1/t is balanced and |1/t| <= 1/δ a.e. ∎
**If X has no end, (c) needs a change:** x_0 is then an arbitrary point with an arbitrary coordinate, and *w_0 = 0 is a condition on q_0, not on X.* Let X have no end and a bounded embedding Y, let ζ = Y-Y(x_0) be the coordinate at x_0, |ζ| < ρ, and take q_0 := ζ+κζ² with |κ| > 2/ρ. Every t ∈ EMB_0 is t = 1/q_0+O(q_0) = 1/ζ-κ+O(ζ). So t_1 := t+κ = 1/ζ+O(ζ) is injective on |ζ| < ρ, and the values that it omits there satisfy |ω| <= 2/ρ (Koebe). Hence κ ∈ t_1(O), that is, 0 is an inner point of t(O), for every t ∈ EMB_0. By 2.1(ii) (G_N^δ) with w_0 = 0 is not solvable for all N, for any δ > 0, although X has a bounded embedding. *Correction:* in (c) assume that X has at least one end; if X has no end, use (d). (The converse direction "system solvable ⇒ bounded embedding" is true also without ends.) I have not constructed a surface without ends that has a bounded embedding; the Corollary of H2 in the input file speaks of such surfaces.

## 3. Theorem H3, O not connected

**3.1. The changed system (G_N^{+,δ}), N >= 2.** Unknowns: those of (G_N^+) (jets T_i, 0 <= i <= N', b_{i,1} ≠ 0, b_{i,0} different) and w_0 ∈ ℂ. Conditions: |b_{i,0}-w_0| > δ for 1 <= i <= N'. Put
(3.1) c_0 := w_0, r_0 := δ; for i >= 1: a_i := w_0-b_{i,0}, c_i := b_{i,1}conj(a_i)/(|a_i|²-δ²), r_i := |b_{i,1}|δ/(|a_i|²-δ²).
*{|ω-c_i| < r_i} is the image Δ_i of Δ = {|ω-w_0| < δ} under ω ↦ b_{i,1}/(ω-b_{i,0})* (Δ_0 = Δ). For polynomials J of degree <= N, J(0) = 0, let
(3.2) B^i(J) := ∫_{Δ_i}|J'|²dA = πΣ_{k=1}^N k|J^{[k]}(c_i)|²r_i^{2k}.
For all i with 0 <= i <= N', all J and all complex z_k, y_{j,k} as in (G_N^+):
(3.3) B^i(J) <= ‖K_J^i‖², |LS_i|² <= (‖K_J^i‖²-B^i(J))·‖Σ_kz_kK_k^i+Σ_{j,k}y_{j,k}K_{j,k}^i‖²,
LS_i = the number between the bars in (G_N^+). *Equations:* at the ends y_i, 1 <= i <= N': b_{i,2} = 0 in (a); b_{i,0}b_{i,2} = b_{i,1}² in (b); the same and w_0 = 0 in (c) (X with at least one end, y_0 = x_0 an end); none in (d). (r_i² and c_i are rational in the unknowns and their conjugates with the positive denominators |a_i|²-δ²; after multiplication with powers of them, (3.3) for fixed i says that one Hermitian matrix with polynomial entries is positive semidefinite: LS_i is linear in J and conjugate linear in (z,y), and ‖K_J^i‖²-B^i(J) is a Hermitian form in J.)

**Proposition 3.1.** *Proposition 2.1 holds for (G_N^{+,δ}): (i) the jets of every t ∈ EMB_0 that leaves Δ(w_0) free solve it for all N >= 2; (ii) solutions for all N >= 2 have a subsequence that converges to the jets of some t ∈ EMB_0 with t(O)∩Δ(w_0) = ∅.*
*Proof.* (i) t(O) is open and |t(O)∩Δ| = 0, so t(O)∩Δ = ∅; a neighbourhood of b_{i,0} = t(y_i) lies in t(O), so |b_{i,0}-w_0| > δ. w_i = b_{i,1}/(t-b_{i,0}) (w_0 = t for i = 0, by abuse of notation) is an embedding with a simple pole at y_i that leaves Δ_i free. Lemma 1.1 with the base point y_i gives ‖g‖² <= ‖K_J^i‖²-B^i(J) for g = J∘w_i-s_0-S_J^i, and (3.3) follows as in 2.1(i); the cut-off of the jets does not matter ([E2, 6.1]).
(ii) (3.3) implies (G_N^+). By [E2, 6.2–6.5] a subsequence of the jets converges at every y_j; the limits are the jets of an embedding f ∈ EMB_0 that is injective on O, all b_{i,1} ≠ 0, and the functions W_i := b_{i,1}/(f-b_{i,0}), W_0 := f satisfy J∘W_i = s_0+S_J^i+g_J^i. w_0^{(N)} is bounded as in 2.1 (i = 0, J = ω²); let w_0^{(N)} → w_0. For J(ω) = ω and i >= 1, B^i(J) = πr_i², so r_i^{(N)} <= π^{-1/2}‖K_1^i‖. As b_{i,1}^{(N)} → b_{i,1} ≠ 0, |a_i^{(N)}|²-δ² = |b_{i,1}^{(N)}|δ/r_i^{(N)} stays above a positive number; so |b_{i,0}-w_0| > δ, and c_i^{(N)}, r_i^{(N)} converge to the numbers (3.1) of the limit. Passing to the limit in (3.3) as in 2.1, and using (1.1) for the embedding W_i, we get for all i >= 0 and all polynomials J
 ∫_{Δ_i}|J'|²dA = B^i(J) <= ‖K_J^i‖²-‖g_J^i‖² = ∫_{ℂ∖W_i(X)}|J'|²dA.
Let O_i be the component of O that contains y_i, G_i := W_i(O_i): an open connected set with ∞ = W_i(y_i) ∈ G_i. Up to a null set ℂ∖W_i(X) ⊂ ℂ∖G_i. So Lemma 1.3 gives Δ_i∩W_i(O_i) = ∅. The map ω ↦ b_{i,1}/(ω-b_{i,0}) is a bijection of S², so Δ∩f(O_i) = ∅. Every component of O is some O_i. ∎
*It is necessary to have (3.3) for a pole in every component: with the pole x_0 only, Lemma 1.3 shows only that Δ does not meet the image of the component of x_0.*

**3.2. Proof of H3 for O not connected.** Replace Proposition 2.1 by Proposition 3.1 in 2.2 and 2.3; the equations at the ends y_i, i >= 1, are those of [E2, Section 1] in the coefficients b_{i,l}. (a), (b), (d) hold as stated; (c) holds if X has at least one end, with the same remark as in 2.3. **Theorem H3 is proved** (with this change in (c)). ∎
*The last sentence of H3* (H2 and H3 together are a criterion with finite systems, one component at a time) follows from H2, which I did not prove: for "bounded balanced embedding" use (c) for the components with ends and (d) for those without ends; for "balanced embedding that leaves a disc free" use (a) and (b).

## 4. Theorem H6

Notation as in 4.5 of the input file; 𝐎 := the disjoint union of the O_c. For i let a = c(i) and let H_i := 𝒜_i ⊕ ⊕_{c≠a}𝒜_{e(c)} (Hilbert sum; 𝒜_i on X_a with base point y_i, 𝒜_{e(c)} on X_c with base point y_{e(c)}). For a vector (z_k,y_{j,k}) let 𝐘 := (𝕂_i,(𝕂_{i,c})_{c≠a}) ∈ H_i; ‖𝐘‖² is the last factor in (4.1) of the input file ("(4.1*)").

**Lemma 4.1 (area theorem for all components).** *Let t be an embedding of M with a simple pole at y_i, J a polynomial. Then g := J∘t-s_0-S_J^i ∈ 𝒜_i on X_a, g_c := J∘t-J(t(y_{e(c)})) ∈ 𝒜_{e(c)} on X_c, and* (4.1) ‖g‖²+Σ_{c≠a}‖g_c‖² <= ‖K_J^i‖².
*Proof.* t(X_a) contains a neighbourhood of ∞ up to a null set, so t is bounded on X_c, c ≠ a, and ‖g_c‖² = ∫_{X_c}|(J∘t)'|² = ∫_{t(X_c)}|J'|²dA by (F1). The sets t(X_c), c ≠ a, are pairwise disjoint and lie in ℂ∖t(X_a), up to null sets. So Σ‖g_c‖² <= ∫_{ℂ∖t(X_a)}|J'|²dA = ‖K_J^i‖²-‖g‖² by (1.1). ∎

**Proposition 4.2.** *Let W be a function on 𝐎, holomorphic except for a simple pole at y_i, W = 1/q_i+O(1), O' the component of O_a that contains y_i. Suppose that for every polynomial J the functions g_J := J∘W-s_0(J)-S_J^i on X_a and g_{J,c} := J∘W-J(W(y_{e(c)})) on X_c, c ≠ a, form an element of H_i with* (4.2) ‖g_J‖²+Σ_c‖g_{J,c}‖² <= ‖K_J^i‖². *Then W(z) ≠ W(x) for z ∈ O' and every x ∈ 𝐎, x ≠ z, for which W is not constant on the component of 𝐎 that contains x.*
*Proof.* For x ∈ O_a this is [E2, Proposition 4.1] (its proof needs only x' with W(x') ≠ W(x), x' ∈ O'). Let x ∈ O_c, c ≠ a. As in Step 1 there, T K_J^i := (g_J,(g_{J,c})_c) defines a conjugate linear contraction T from the closed span 𝒦 of the K_n^i into H_i; let T_c be its component in 𝒜_{e(c)}. For z ∈ O', K^z ∈ 𝒦, and z ↦ [T_cK^z]dζ(z), [G] := G(x)-G(x'), is a holomorphic 1-form on O' for all x, x' ∈ O_c (Step 2 there: [T_cK] = ⟨k,K⟩ with k ∈ 𝒦, so [T_cK^z] = πk'(z)). For z near y_i the polynomials J_M of Step 3 (ii) there satisfy K_{J_M}^i → K^z, and [J_M∘W] = [g_{J_M,c}] = [T_cK_{J_M}^i] → [T_cK^z]. So
(4.3) W_q'(z){1/(W(x)-W(z))-1/(W(x')-W(z))} = [T_cK^z] for z near y_i.
(There is no term S^z, because S_J^i lives on X_a only.) Both sides, multiplied by dq(z), are meromorphic 1-forms on O', so they agree on O', and the right side has no poles. By assumption there is x' in the component of x with W(x') ≠ W(x). If W(z_0) = W(x) for some z_0 ∈ O', the left side has a pole at z_0: a contradiction. ∎

**4.3. Necessity.** Let Z be a balanced embedding of M. Let L be the Möbius map for which t := L^{-1}∘Z = 1/q_0+O(q_0) at y_0; write L(ω) = (αω+β)/(γω+δ) with |γ|²+|δ|² = 1. t is an embedding of M, injective on 𝐎 as a holomorphic function (it is injective off a null set, not constant on any component of 𝐎, and open). So b_{i,0} := t(y_i) ∈ ℂ, i >= 1, are different and b_{i,1} := dt/dq_i(y_i) ≠ 0. For c >= 1 let R_c := max(|b_{e(c),0}|,1/|b_{e(c),1}|). This does not depend on N. (i) holds. (ii) holds by Lemma 1.2, because Z = L∘t is balanced. For (iii) apply Lemma 4.1 to the embeddings w_0 = t and w_i = b_{i,1}/(t-b_{i,0}), which have a simple pole at y_i with the leading coefficient 1. With the jets of w_i, [g_c]_{j,k} = J_{j,k} for k >= 1 and [g_c]_{j,0} = J_{j,0}-J_{e(c),0}. So LS_i+Σ_{c≠c(i)}LS_{i,c} = ⟨(g,(g_c)),𝐘⟩ in H_i, and (4.1) with the Cauchy–Schwarz inequality is (4.1*). Cutting off the jets of t after the order 3N does not change the numbers that occur ([E2, 6.1]; for y_j in another component only b_{j,l} with l <= N, b_{i,0} and b_{i,1} occur). So (G_N^M) has a solution for every N. ∎

**4.4. Sufficiency.** Let the numbers R_c (c >= 1) be given, and for every N a solution of (G_N^M); superscripts (N) are omitted in the estimates, C denotes bounds that do not depend on N (but on i, j, k, c).
*Step 1. Bounds.* Use (4.1*) for J(ω) = ω and vectors with one component different from 0.
*i = 0:* on X_0 the b_{0,l}, l >= 1, and all b_{j,l} (c(j) = 0) are bounded as in [E2, 6.2]. On X_c, c >= 1: |b_{j,k}| = |J_{j,k}| <= ‖K_1^0‖‖K_{j,k}^{e(c)}‖ for k >= 1, and |b_{j,0}-b_{e(c),0}| <= C; with |b_{e(c),0}| <= R_c all b_{j,l} are bounded.
*i >= 1:* let w_i = 1/q_i+s_0+Σ_{k>=1}a_kq_i^k at y_i, a = c(i). (4.1*) bounds the a_k (k >= 1); the numbers J_{j,k}, k >= 1, for all j ≠ i; J_{j,0}-s_0 for c(j) = a; and J_{j,0}-J_{e(c),0} for c(j) = c ≠ a. *Claim:*
(4.4) *J_{e(c),0} is bounded for every c with e(c) ≠ i, and s_0 is bounded.*
For c = 0, i.e. e(c) = 0: T has a pole at y_0, so J_{0,0} = w_i(y_0) = 0. For c >= 1, e := e(c) ≠ i, let Δ := b_{e,0}-b_{i,0} ≠ 0, which is bounded. From w_i = b_{i,1}/(T-b_{i,0})
 J_{e,0} = b_{i,1}/Δ, J_{e,1} = -b_{i,1}b_{e,1}/Δ².
J_{e,1} is bounded and |b_{e,1}| >= 1/R_c, so |b_{i,1}| <= C R_c|Δ|² and |J_{e,0}| <= C R_c|Δ| <= C'. *This is the place where the condition |b_{e(c),1}| >= 1/R_c is used.* Now s_0: if e(a) ≠ i, then J_{e(a),0}-s_0 and J_{e(a),0} are bounded. If i = e(a) (then a >= 1), s_0 = -b_{i,2}/b_{i,1}, which is bounded by |b_{i,2}|R_a.
So all coefficients of fixed order of T and of all w_i at all y_j are bounded.
*Step 2. Limits.* For a subsequence all these coefficients converge, and (γ,δ) converges, |γ|²+|δ|² = 1. (4.1*) passes to the limit for every J and all finite vectors. As in [E2, 5.2, 6.3], Riesz' theorem in H_i (for finitely many c at a time; then all c) gives for every i >= 0 functions W_i on 𝐎 with the limit expansions of w_i at every y_j, W_i = S_1^i+const+(element of 𝒜_i) on X_{c(i)} and W_i = const+(element of 𝒜_{e(c)}) on the other X_c, such that (4.2) holds for all J (each component of 𝐎 contains some y_j, so functions with the same expansions at all y_j agree on 𝐎). So Proposition 4.2 holds for W_i. Let f := W_0; its expansion at y_j is Σ_lb_{j,l}q_j^l with the limits b_{j,l}. From w_i(T-b_{i,0}) = b_{i,1} we get in the limit
(4.5) W_i·(f-b_{i,0}) = b_{i,1} on 𝐎, i >= 1.
*Step 3. f is an embedding of M.* Let O' be a component of 𝐎 on which f is not constant, y_i ∈ O'. If i >= 1, then b_{i,1} ≠ 0: otherwise (4.5) and the pole of W_i at y_i give f = b_{i,0} on O'. So f = b_{i,0}+b_{i,1}/W_i on 𝐎, and W_i is not constant on a component on which f is not constant. By Proposition 4.2
(4.6) f(z) ≠ f(x) for z ∈ O', x ∈ O'', x ≠ z, *whenever f is not constant on the components O', O'' of 𝐎.*
Since f' = 0 on the other components, ∫_Mh(f)|f_φ|²dμ <= 2∫h dA for h >= 0. Let c be given, and suppose that f = b on some component of O_c. By the cut-off argument ([E, proof of 3.1]) the set {f = b}∩X_c, which is not a null set, is invariant under the flows; X_c is connected, so f = b on X_c. For c = 0 this is impossible, because f has a pole at y_0. For c >= 1 the limit satisfies |b_{e(c),1}| >= 1/R_c > 0, so f is not constant near y_{e(c)}: impossible, too. So f is not constant on any component of 𝐎, and (4.6) holds for all of them: f is injective on 𝐎. f is holomorphic on every X_c, so f is an embedding of M (all properties except (E3) are clear, and (E3) is (F4)), f = 1/q_0+O(q_0) at y_0.
*Step 4. Balance.* Let L(ω) = (αω+β)/(γω+δ) with the limits γ, δ and any α, β with αδ-βγ = 1. In the limit the equations (ii) hold for all ends y_i, i >= 1, and γδ = 0 if y_0 is an end. By Lemma 1.2 Z := L∘f is balanced at every end with Z ≠ ∞. So Z is a balanced embedding of M. **Theorem H6 is proved.** ∎
*Remarks.* (1) No bound is needed for the component M_0, because T is normalized there. (2) Without (i) the solutions may degenerate: b_{e(c),1}^{(N)} → 0 means that M_c shrinks to a point. (3) If M is connected, (i) is empty, and H6 combines the two cases of [E2, F2].

## 5. Theorem H4

t_i, 𝒜_i, S_1^i, K_1^i: base point y_i, an isolated end or a disc point of X_i, with the coordinate q_i. Section 2 of [E2] (the spaces, S_1, K_1, Proposition 2.3) holds for disc points as well: only the disc around the base point is used. |.| and dA on S² are spherical in this section.

**Lemma 5.1 (compactness).** *Let X_i be connected, k^n ∈ 𝒜_i, ‖k^n‖ <= C. A subsequence converges weakly in 𝒜_i to some k, k^n → k a.e. on X_i, and k^n → k locally uniformly in the coordinates q_i at y_i and q_j at all isolated ends; in particular all coefficients converge.*
*Proof.* Take a weakly convergent subsequence. The coefficients and the values at points of the discs are bounded functionals ([E2, Lemma 2.1]), so they converge, and bounded families of holomorphic functions converge locally uniformly. *Convergence a.e.:* let u^n be the real or the imaginary part of k^n-k; D(u^n) <= C', the derivatives u^n_φ, u^n_ψ tend to 0 weakly in L², and u^n → 0 near y_i. Put v^n = arctan u^n; D(v^n) <= C'. For 0 < δ < 1 let A_δv(p) = (4δ²)^{-1}∬_{|a|,|b|<δ}v(ψ_bφ_ap)da db. Then ‖v^n-A_δv^n‖_{L²} <= C''δ, by integration along the orbits and the invariance of μ. By the area formula [2a, (1.1)] A_δv(p) = ∫κ_δ(p,p')v(p')dμ(p') with κ_δ(p,·) ∈ L¹ for a.e. p. For a subsequence v^n converges weakly-* in L^∞, so A_δv^n(p) converges for a.e. p, boundedly, hence in L²(B) for every B of finite measure. So limsup_{n,n'}‖v^n-v^{n'}‖_{L²(B)} <= 2C''δ for every δ: v^n converges in L²(B), and for a subsequence u^n → U ∈ [-∞,∞] a.e. By Fatou's lemma liminf_n∫_0^{|s|}|u^n_φ(φ_{±a}p)|da < ∞ for a.e. p, so |U(φ_sp)| < ∞ if |U(p)| < ∞, the same for ψ. The invariant set {|U| < ∞} contains a disc around y_i, so it is X_i. The functions u^n(φ_sp)-u^n(p) = ∫_0^su^n_φ(φ_ap)da are bounded in L² and tend to 0 weakly; they converge a.e. to U(φ_sp)-U(p), which is therefore 0. So U is invariant, hence constant, and U = 0 near y_i. ∎

**5.2. Necessity.** Let Z be a balanced embedding of M, Z_i = Z|M_i. Let L_i ∈ SL(2,ℂ) with t_i^* := L_i^{-1}∘Z_i = 1/q_i+O(q_i) at y_i (L_i is unique up to the sign), and R_i := |L_i|. By [E2, Proposition 2.3] for J(ω) = ω, t_i^* = S_1^i+k_i^* with k_i^* ∈ 𝒜_i, ‖k_i^*‖ <= ‖K_1^i‖. There are finite linear combinations k_i^{(m)} of the f^i_l with k_i^{(m)} → k_i^* in 𝒜_i and ‖k_i^{(m)}‖ <= ‖K_1^i‖ (multiply by numbers <= 1 that tend to 1; if K_1^i = 0, take 0). Let t_i^{(m)} = S_1^i+k_i^{(m)}, h_i^{(m)} = L_i∘t_i^{(m)}. For L = (α,β;γ,δ) ∈ SL(2,ℂ) and h = L∘t
(5.1) |h_φ| = 2|t_φ|/(|αt+β|²+|γt+δ|²) (spherical norm), |αt+β|²+|γt+δ|² >= c(|L|)(1+|t|²), c(|L|) > 0.
Off a disc around y_i (t_i^{(m)})_φ → (t_i^*)_φ in L², t_i^{(m)} → t_i^* a.e. for a subsequence (Lemma 5.1), and in the disc the convergence is uniform in the spherical metric with the derivatives. So for each l
 ∫_{X_i}χ_l(h_i^{(m)})|(h_i^{(m)})_φ|² → ∫_{X_i}χ_l(Z_i)|(Z_i)_φ|² = ∫_{Z_i(M_i)}χ_ldA (F1).
The sets Z_i(M_i) are disjoint up to null sets, so the sum of the limits over i <= n is <= ∫_{S²}χ_ldA. For given n and large m (0.3) holds. The coefficients t_j, A_j, D_j of t_i^{(m)} converge to those of t_i^*, for which the numbers in (0.4) are 0 by Lemma 1.2 (Z_i = L_i∘t_i^* is balanced); so (0.4) holds for large m. R_i does not depend on n. ∎

**5.3. Sufficiency.** Let R_i be given, and for every n combinations k_i^n and matrices L_i^n (i <= n) as in the theorem. As ‖k_i^n‖ <= ‖K_1^i‖ and |L_i^n| <= R_i, there is a subsequence such that for every i ∈ I k_i^n → k_i in the sense of Lemma 5.1 and L_i^n → L_i ∈ SL(2,ℂ) (this set of matrices is compact; *here R_i is used*). Let t_i = S_1^i+k_i, h_i = L_i∘t_i. h_i is holomorphic on X_i as a map to S², and not constant, since t_i has a pole at y_i and L_i is invertible.
*(E2).* Fix l. By (5.1), off a disc {|q_i| < r} the function χ_l(h_i^n)^{1/2}|(h_i^n)_φ| is |ϱ^n(t_i^n)_φ| with 0 <= ϱ^n <= C(R_i), ϱ^n → ϱ a.e., and (t_i^n)_φ → (t_i)_φ weakly in L². So ϱ^n(t_i^n)_φ → ϱ(t_i)_φ weakly, and the norm is lower semicontinuous; in the disc the convergence is uniform. Hence for every finite set I' ⊂ I
 Σ_{i∈I'}∫_{X_i}χ_l(h_i)|(h_i)_φ|² <= liminf_nΣ_{i<=n}∫_{X_i}χ_l(h_i^n)|(h_i^n)_φ|² <= ∫_{S²}χ_ldA.
So this holds for I' = I and, since the χ_l are dense, for all continuous χ >= 0, hence for all Borel functions χ >= 0. For the map h: M → S², h|M_i = h_i, this is (E2). h is not constant on any component, so (E3) holds by (F4), and h is an embedding of M.
*Balance.* The coefficients t_j^n, A_j^n, D_j^n converge (Lemma 5.1), and so do γ_i^n, δ_i^n. By (0.4) the limits satisfy (γ_it_j+δ_i)(D_j(γ_it_j+δ_i)-γ_iA_j²) = 0 at all ends x_j ≠ y_i, and γ_iδ_i = 0 if y_i is an end. By Lemma 1.2 h_i = L_i∘t_i is balanced. So h is a balanced embedding of M. **The criterion of Theorem H4 is proved.** ∎

## 6. The numbers R_i cannot be omitted

**Claim.** *There is a surface M with two components that has no embedding at all, although for every n there are k_i and L_i ∈ SL(2,ℂ) with (0.3), (0.4). (Only |L_2| is unbounded in n.)*

*M_1:* the surface of ν_1 = mδ_0, m = 1+i. X_1 = ℂ∖{0}, F = m/z; in the coordinate W = m log z it is the flat cylinder ℂ/2πimℤ, φ and ψ are the translations by s and it. M_1 consists of two copies of X_1 (F dz has a global sign), ε = ±1. (S) is clear; no orbit is closed, since s and it, s, t ≠ 0, do not lie in 2πimℤ; the orbits are smooth curves in ℂ that cross transversally, so (P) holds. The ends are 0 and ∞, isolated, with the natural coordinates z and 1/z. Every embedding of M_1 is an injective holomorphic map ℂ∖{0} → S² ((F6)), hence a Möbius map: *its image has full measure.* Z = z is balanced.
*M_2:* the surface of Lemma 8 of part 3 with X_2 = D, one end y_0 = 0, m_0 = 1 and c_0^* = 0 (rotated by some e^{iθ}, so that (S), (P), (N) hold). F dζ = e^{iθ}(1/ζ+O(ζ))dζ, so the natural coordinate is q_2 = ζ(1+O(ζ²)), and ζ = q_2+O(q_2³). ζ is a bounded embedding, and it is balanced.
*M = M_1 ⊔ M_2 has no embedding:* for an embedding Z, Z(M_1) has full measure and Z(M_2) has positive measure by (F1); they are not disjoint.

*The conditions without R_i.* Let y_1 = 0 ∈ X_1, q_1 = z. A holomorphic function on ℂ∖{0} with a finite Dirichlet integral is constant; so 𝒜_1 = {0}, K_1^1 = 0, S_1^1 = 1/z. Take k_1 = 0, L_1 = the identity, h_1 = 1/z. At the end ∞, with the coordinate q = 1/z, t_1 = q; so (0.4) reads |(0+1)(0-0)| = 0 and γ_1δ_1 = 0. ∫_{X_1}χ_l(h_1)|(h_1)_φ|² = ∫_{S²}χ_ldA.
Let y_2 = 0 ∈ D. t_2^* := 1/ζ = 1/q_2+O(q_2) is an embedding of M_2, so t_2^* = S_1^2+k_2^* with ‖k_2^*‖ <= ‖K_1^2‖. For 0 < a < 1 let L_2^a := (0, ia^{1/2}; ia^{-1/2}, 0) ∈ SL(2,ℂ), that is ω ↦ a/ω. Then L_2^a∘t_2^* = aζ, whose image has a spherical area <= 4πa². (0.4) for i = 2 is γ_2δ_2 = 0; there are no other ends.
Given n, choose a so small that 4πa²·max χ_l <= 1/(2n) for l <= n, and then, as in 5.2 (convergence for the fixed matrix L_2^a), a finite combination k_2 of the f^2_l with ‖k_2‖ <= ‖K_1^2‖ so near to k_2^* that ∫_{X_2}χ_l(h_2)|(h_2)_φ|² <= 1/n for l <= n, h_2 = L_2^a∘(S_1^2+k_2). So (0.3), (0.4) hold for every n, with |L_2| = a^{-1/2} → ∞. By the claim above the criterion without R_2 is false. ∎
*In this example M_2 shrinks to a point in the limit; the area inequality does not see this.*

## 7. Self-check

**Changes.** Only H3 (c): X must have at least one end (2.3). All other statements are proved as they stand.

**Quoted.** (F1)–(F6); from [E2]: Lemma 1, Proposition 2.3 and the lemmas of Section 2, Lemma 3.1, Proposition 4.1, Sections 5 and 6; from [E]: the cut-off argument for level sets; from [2a]: the area formula (1.1); Lemma 8 of part 3 (only in Section 6). Standard: Runge's theorem, Koebe's bound for omitted values, Riesz' theorem.

**Where the hypotheses enter.** δ > 0 fixed for all N: 2.1(ii) (bound for w_0, free disc of fixed size). N >= 2: J(ω) = ω². Connectedness of the components: 4.4 Step 3, Lemma 5.1. |b_{e(c),1}| >= 1/R_c: (4.4) and Step 3. |b_{e(c),0}| <= R_c: Step 1 (i = 0). |L_i| <= R_i: 5.3 (compactness), and Section 6 shows that it is needed.

**Numerical/symbolic checks.** Lemma 1.2 (computer algebra) and the image disc (3.1) (numerically). The area identity (1.1) was checked numerically in [E2, Section 8]. The sufficiency parts were not tested numerically.

**Points to attack.** 2.1(ii) (use of Lemma 1.3); 3.1 (the bound for r_i excludes |b_{i,0}-w_0| = δ in the limit); 4.2 ((4.3) has no S-term); 4.4, (4.4); Lemma 5.1. So far only I have checked the text.

**Finished:** 30 December 2026, 09:20 PM PT (started 09:12 PM PT).

