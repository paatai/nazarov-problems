Curated by Paata Ivanisvili

# N017: hostile audit of the text B11 (Theorem B22: every non-degenerate smooth kernel, every p, common point masses allowed: local quadratic tests on indicators); comparison of the second version of B9

**Verdict:** Theorem B22: **VALID WITH FIXES**, no fatal gap. One step of the written proof is wrong for p > 2: (1.2) relies at the top scale on a statement that is false with common point masses (F1; repaired completely). One clause is missing in the choice of a weight (F2). For p = 2 the proof is right as written. Second version of B9: VALID (one wrong letter). Audited text: n017_B911_audit_version/constructor_B11.md, md5 bbb7dd75b371d719f6ebaec2fdb6d7b5.
Started: Wednesday, 30 December 2026, 2:44 PM PT. Finished: 3:17 PM PT. No blind report and no other report on this text was opened.

## 1. Verdict per claim

| claim | verdict |
|---|---|
| (1.1), (1.3), finite norms | **VALID** |
| (1.2) (weighted one-scale condition for disjoint sets, p > 2) | the statement is true, **the proof given is incomplete: VALID WITH FIXES** (F1: at the top scale the proof in [B8] uses a statement that is false with common point masses; complete repair in F1) |
| Lemma 1 (tail at a point in L^p) | **VALID** (own derivation D2; also a limit case of Theorem `t:locA` (i) of the sheet) |
| Lemma 2 (weighted tail at a point) | **VALID**, given (1.2) |
| B11.4 (end of the proof; list of the places where tails enter) | **VALID WITH FIXES** (F2: the family {J°} in the choice of the weight v); the list is complete (Section 5) |
| Necessity with common point masses and k(x,x) = 0 | **VALID** (D4) |
| **Theorem B22** (all non-degenerate smooth kernels, all n, 1 < p < ∞, all pairs of measures) | **VALID WITH FIXES** (F1, F2). For p = 2 no fix is needed in the proof |
| Text for the sheet, credit | F3, F4 |
| Second version of B9 | **VALID**, proof unchanged; one wrong letter in a new parenthesis (Section 10) |

There is no fatal gap. F1 is a real gap in the written proof, but not in the theorem; it is closed with (1.1) in ten lines, and one parameter (B′) gets larger.

## 2. Table: step, what I checked, result

| step | what I checked | result |
|---|---|---|
| [B8], Lemma 1 | compactness, Titchmarsh, induction; point masses at x, x₀ | correct for all σ |
| (1.1) | [B8], Lemma 2 for disjoint sets, end of the bisection | correct |
| (1.2) | [B8], Lemma 3 (a), (b), (c) and 3.1, step by step | (c) and "k exists" correct; "no k ≤ k₁" in (a), (b): **F1** |
| (1.3), finite norms | random partition; three cases | correct |
| Lemma 1 | groups I_j, count of the exceptional scales, choice of λ, lower bound on A_i in ℂ^m, small cubes, infinite last group, a → 0 | correct |
| [A], 1.2, Lemma 1.1, 1.3 with C𝒬 | only (1.1) of [A] is used | correct |
| lists ℱ, 𝒢, (3.1) | hypothesis of Lemma 2.3 for the pairs at the points t; ν_tμ_t ≤ C𝒬²ℓ_t^{2n} | correct; families for v: **F2** |
| Lemma 2 | both claims; S against A_i; 13·2^{−λ} ≤ 1; exponent θ in the dual claim; p = 2 | correct |
| Lemma 4.1 (a), (b), (c), (P3) | sum over the common point masses with ℓ_t < ℓ(I); ball and cube | correct |
| [B7], B7.2a | geometry of R(R′), local test, Hardy operator, y = t; (K3); singletons; cell that contains t′ | correct |
| [A], Sections 5–8, [B7], Section B7.2 | read completely for uses of 𝒜 | Section 5 |
| necessity | [B6], Step 1, with atoms; also for T* | correct |
| n = 1, Hilbert transform | against arXiv:2612.37913, Theorem 1.1 | agrees (D6 (e)) |
| B9, second version | diff with the first version | Section 10 |

## 3. Issues

**Fatal:** none.

**To be fixed**

**F1. (1.2) is not "the same proof": Lemma 3 of [B8], (a) and (b), uses Lemma 2 of [B8] for the whole cube X, and that statement is false with common point masses.** In (a), last case ("If there is no such k ≤ k₁"), [B8] writes "so by Lemma 2 for G = X ν(Q)μ(Q) ≤ C(w(X)^{1/p}σ(X)^{1/p′})²σ(Q)/σ(X) ≤ C𝒬²L^{2n}2^{−4B′k₁}", and in (b) the same bound for w(X)^{1/p}σ(X)^{1/p′} is used. For σ = w = δ_0 one has 𝒬 = 0 and w(X)^{1/p}σ(X)^{1/p′} = 1. B11 (B11.0 and (1.2)) names only the last clauses of the two lemmas as the places where the hypothesis was used. The statement (1.2) is true; the two cases need another argument, which uses (1.1) only for disjoint sets, and a larger B′. *Replace the sentence after (1.2) by:*
"The same proof (Lemma 3 of [B8], (a), (b), (c) without the last clause), with B′ := max((2n+1)/θ, 2n(p−1)+1) and with the following change for p > 2. In (a) and (b) the case that no k ≤ k₁ exists was treated with Lemma 2 of [B8] for G = X, which is not available now. Let P = Q(x₀,r), so Q∪Q(x₀,ηr) ⊂ P ⊂ X. By (3.1) of [B8] and Hölder's inequality
 ν(P)μ(P) ≤ Cw(P)^{2/p}σ(P)σ(X)^{1/r₀}, 1/r₀ = 1−2/p = 2/p′−1. (∗)
*(a)* Now σ(X) ≥ 2^{4B′(k₁+1)}σ(P), so σ(X∖P) ≥ ½σ(X), and (1.1) for the disjoint sets P, X∖P in X gives w(P)^{1/p}σ(X)^{1/p′} ≤ C𝒬Lⁿ. So by (∗) ν(P)μ(P) ≤ C(w(P)^{1/p}σ(X)^{1/p′})²σ(P)/σ(X) ≤ C𝒬²L^{2n}2^{−4B′k₁} ≤ C𝒬²r^{2n}, since L ≤ Cr_{k₁} = C2^{4k₁}r and B′ ≥ 2n.
*(b)* Now q := w(P)/w(X) ≤ 2^{−4B′(k₁+1)}, so w(X∖P) ≥ ½w(X), and (1.1) gives w(X)^{1/p}σ(P)^{1/p′} ≤ C𝒬Lⁿ. Let τ = σ(P)/σ(X). By (∗) ν(P)μ(P) ≤ C(w(X)^{1/p}σ(P)^{1/p′})²q^{2/p}τ^{−1/r₀} ≤ C𝒬²L^{2n}q^{2/p}τ^{−1/r₀}. If τ ≥ ½, this is ≤ C𝒬²L^{2n}q^{2/p} ≤ C𝒬²L^{2n}q^{1/(p−1)}. If τ < ½, then σ(X∖P) ≥ ½σ(X), and as in (a) also ν(P)μ(P) ≤ C𝒬²L^{2n}τ. The minimum of τ and q^{2/p}τ^{−1/r₀} is at most τ^{1−s}(q^{2/p}τ^{−1/r₀})^s with s = r₀/(1+r₀) = p/(2p−2), which is q^{1/(p−1)}. In both cases ν(P)μ(P) ≤ C𝒬²L^{2n}2^{−4B′k₁/(p−1)} ≤ C𝒬²r^{2n}, since B′ ≥ 2n(p−1)."
*In B11.0 replace* "was used in [B8] at the end of the proofs of Lemmas 2 and 3" *by* "was used in [B8] at the end of the proofs of Lemmas 2 and 3, in the proof of Lemma 3 (a), (b) at the top scale (Lemma 2 for G = X)".

**F2. The family {J° : J ∈ 𝒟′} is missing in the choice of v.** B11.3 takes the weights "as in [B8], 3.1"; there Lemma 2.2 of [A] is applied for w to the families 𝒮^α and 𝒟′ only, because J° = J without common point masses. With common point masses the proof of [A] needs (A₁) for v also on the nodes J°: in (P1) (condition (2.1) for the nodes of the tree for w) and in (P4), case (B) (ν(S°) ≤ C(w(S°)/w(S₁°))^θν(S₁°)). *Add in B11.3 after "as in [B8], 3.1 (u = v = 1 if p = 2)":* ", but Lemma 2.2 of [A] is applied for w to the 3ⁿ+2 families 𝒮^α, 𝒟′ and {J° : J ∈ 𝒟′} (as in [A], 4.1)".

**F3. Credit for Lemmas 1 and 2.** The method (group the scales by the size of σ(Q(t,2^i)); on each group use the local test on the largest cube and on small cubes 3Q with bounded overlap; sum a geometric series over the groups) is the one of J. Li, C.-Y. Shen, A. Volberg, B. Wick, arXiv:2612.32079, proof of Lemma 2.1, Step 2 (p = 2), and of J. Li, E. T. Sawyer, C.-Y. Shen, B. Wick, arXiv:2612.37913, Section 2.3 (p ≠ 2, for the measures with the auxiliary weights), both for the vector of the Riesz transforms. Lemma 1 is moreover the limit case of Theorem `t:locA` (i) of the sheet. B11 has no line on sources. *Add at the end of B11.5:* "*Sources.* The method of Lemmas 1 and 2 is that of arXiv:2612.32079 (proof of Lemma 2.1, Step 2) and arXiv:2612.37913 (Section 2.3) for the vector of the Riesz transforms (unrefereed, not used). Here the direction of k(x,t) is not known; so the masses in the neighbouring scales are not made small but are estimated by local tests on small cubes, and this works for every non-degenerate kernel. Lemma 1 follows also from Theorem `t:locA` (i) of the sheet, if the cube shrinks to a point. For the vector of the Riesz transforms the theorem is known for all pairs of measures, with the same truncation in all terms (arXiv:2612.37913, Theorem 1.1)."

**F4. Text for the sheet (B11.5).** (1) `\eqref{e:size}` is not defined on the sheet. (2) The draft of the next version of the sheet has already a Theorem `t:locall` (parts (i)–(iii), "without common point masses"); the text of B11.5 has the same label and would lose parts (ii), (iii). *Do not add a theorem; change the draft:* in its first sentence replace "and let $\sigma,w$ be positive locally finite measures on $\R^n$ without common point masses." by "and let $\sigma,w$ be any positive locally finite measures on $\R^n$; common point masses are allowed.", and delete after the theorem the sentence "For weights, that is for measures with densities, the hypothesis on point masses is satisfied." Part (iii) of the draft holds for all pairs of measures too, by Theorem B16 in the second version of B7. In the credits the words "for two weights without common point masses and $p=2$" (they concern the literature) stay.

**Cosmetic**

C1. (1.2) is stated for cubes in [−3L,3L]ⁿ; in (1.3), in Lemma 2 (i) and in Lemma 4.1 larger cubes occur. Add: "If the cube is not contained in [−3L,3L]ⁿ, replace it by [−2L,2L]ⁿ, which contains the sets in question and has a side ≤ C times the side of the cube."
C2. If 𝒬 = 0 (for example σ = w = δ_0), ℓ_t is not defined; add "we may replace 𝒬 by a larger number, so 𝒬 > 0" (as in [A], Section 1).
C3. Lemma 1 (ii): "C may depend on λ" is needed in (2.1)–(2.3); λ itself must be chosen with constants that do not depend on C: add "λ is chosen in (2.2), where only n, c₀, C₀, C₁ enter".
C4. In (i) of Lemma 1 add the reason for the count: "if i−1 ∈ I_l, then i ∈ I_l or i−1 = max I_l".
C5. State that the constants are not explicit (compactness in Lemma 1 of [B8]) and depend on χ through the classes 𝒦(C₀′,C₁′,…).
C6. B11.4: "Lemma 2, and (1.2) for the points between the ball and the cube": the norm in [A] is Euclidean, in Lemma 2 it is |·|_∞; this is what is meant.

## 4. The points that decide the validity, own derivations

**D1. (1.1) to (1.3).** *(1.1).* Lemma 1 of [B8] concerns one measure σ and a point x; it holds also if x or x₀ is a point mass of σ (k(x,x) = 0 and χ(0) = 0). I checked its proof again (compactness, Titchmarsh's theorem in log|y|, induction over the number of zero coordinates). In the proof of Lemma 2 of [B8] for disjoint E, F ⊂ Q only (2.1), (2.2) and the bisection are used; the procedure ends at sets that shrink to ∅ or to one point t, and t ∈ E∩F is impossible. So (1.1) is right for all pairs of measures. *(1.2)* for p = 2 is (1.1). For p > 2 the parts "k exists" of (a), (b) and all of (c) use only (3.2)–(3.4) of [B8]; the two parts "no k ≤ k₁" use Lemma 2 for G = X and must be replaced (F1). *(1.3):* E[ν(E)μ(F)] = ¼Σν(cell)μ(cell′) over different cells; the union of these products increases to {x ≠ y}. Correct. *Finite norms:* the three cases (no heavy point; heavy point of σ; heavy point of w only) are complete; the partition w(E_i) ≥ ¼w(G) needs only that w has no point with more than half of the mass. Correct.

**D2. Lemma 1 (tail at a point), own derivation.** Let s = σ({t}), M_i = σ(Q(t,2^i)) ↓ s. *Why the masses at the scales near i do no harm:* on A_i the part of σ in Q(t,2^{i−λ}) acts like a point mass M_{i−λ} at t, because k(x,·) is nearly constant there: |∫k(x,y)dσ(y)| ≥ (|k(x,t)|−C2^{−λ−in})M_{i−λ}. This is the triangle inequality in ℂ^m; no sign or direction of k(x,t) is used, so vector-valued and sign-changing kernels are allowed. The part of R outside Q(t,2^{i+λ}) contributes ≤ C2^{−λn}2^{−in}σ(R) ≤ 4C2^{−λn}2^{−in}M_{i−λ}, because all scales between i−λ and i′ belong to one I_j. The part N_i in between is not small; it is moved to the other side and estimated with the local test on 3Q and with (1.1) for Q and N_i∖3Q, where C may depend on λ. λ is fixed before (n, c₀, C₀, C₁), so there is no circle. *Exceptional scales:* I_j∖I_j° has at most 3λ+1 elements (all of I_j, if I_j is short); for them (1.1) for A_i and Q(t,2^{i−1}) gives s^p2^{−inp}w(A_i) ≤ C𝒬^ps(s/M_{i−1})^{p−1}. If i−1 ∈ I_l, then either i ∈ I_l, or i−1 = max I_l; so there are at most 3λ+2 of them for each l, and the sum is ≤ C𝒬^psΣ_l4^{−l(p−1)}. *Regular scales:* Σ_{I_j°}(4^js)^p2^{−inp}w(A_i) ≤ C𝒬^pσ(R) ≤ C𝒬^p4^{j+1}s, a gain 4^{−j(p−1)}. If I_j is not bounded above (σ finite), one takes i′ finite; the bound does not depend on i′. Every i ∈ ℤ lies in one I_j. **Correct;** the constant grows like 1/(p−1) for p → 1 and like 1/(p′−1) for p → ∞, which is allowed.
*Independent confirmation:* Lemma 1 is the limit case Q ↓ {t} of Theorem `t:locA` (i) of the sheet (s = n), which is stated for all pairs of measures.

**D3. Lemma 2 (weighted tail), own check, p > 2.** Let E = Q(t,2^{i₀}), M_i = σ(Q(t,2^i)∩X).
*Exceptional scales i ≥ i₀+5:* S is a cube of one of the 3ⁿ systems with Q(t,2^{i−5}) ⊂ S ⊂ Q(t,2^{i−1}) (side ≤ 6·2^{i−4}, and 2^{−5}+6·2^{−4} < ½). S and A_i are disjoint, so (1.2) gives ν(A_i)μ(S) ≤ C𝒬²2^{2in}; from u ≥ cu(S)/σ(S) on S and σ(S)² ≤ u(S)μ(S) one gets μ(E) ≤ Cσ(E)σ(S)/u(S) ≤ C(σ(E)/σ(S))μ(S). So the weighted tail inherits the factor M_{i₀}/M_{i−5} although μ itself need not grow. The number of exceptional i with i−5 ∈ I_l is ≤ C(λ), also with the extra scales 2^i ≥ c_λL.
*Regular scales:* the L²(ν) version of D2: Σ(4^jM_{i₀})²2^{−2in}ν(A_i) ≤ C𝒬²u(R); for the neighbours ρ^{−2n}σ(F)²ν(Q) ≤ ρ^{−2n}μ(F)u(F)ν(Q) ≤ C𝒬²u(F), F and Q disjoint. With R ⊂ S ⊂ Q(t,2^{i′}) (13·2^{−λ} ≤ 1): μ(E)u(R) ≤ Cσ(E)σ(S)u(R)/u(S) ≤ CM_{i₀}4^{j+1}M_{i₀}. Gain 4^{−j}. *Dual claim:* v has only ν(E) ≤ C(w(E)/w(S))^θν(S) in place of the pointwise comparison; the gains become 4^{−θl}, 4^{−θj}, with w(E)/w(S) ≤ 4^{−j} because i′−λ ∈ I_j. **Correct,** given (1.2) (F1). The common point mass at t itself belongs to E and never to A_i; it is harmless.

**D4. Necessity with common point masses.** In [B6], Step 1, all operators have kernels m(|x−y|)k_{a₀,b₀}(x,y) with bounded m, and k_{a₀,b₀}(x,x) = 0. The identity χ(s/a)χ(b/s) = 1−(1−χ(s/a))−(1−χ(b/s))+(…)(…) is multiplied by k_{a₀,b₀}, so the value at s = 0 plays no role. The Fourier series is used only for pairs of cubes of side δϱ at distance ≥ c_ψϱ, where |x−y| is smooth; the near part N_ϱ is Σ_Q1_QT1_{Q*} minus such an operator. The Marcinkiewicz–Zygmund inequality holds for every bounded linear operator L^p(σ) → L^p(w). So 𝒬 ≤ CM for all pairs of measures. **Correct.**

**D5. The remaining steps.** ν_tμ_t ≤ C𝒬²ℓ_t^{2n}: from the pair (σ_tℓ_t^{−n}1_{{t}},1_{{t}}) one gets σ_t²ℓ_t^{−2n}v(t)w_t ≤ C𝒬²u(t)σ_t. For p > 2 this pair is needed, because without it u(t) could be small at the point t. Lemma 4.1 (a): the points t ∈ D∩I with 2^{−i−1}ℓ(I) ≤ ℓ_t < 2^{−i}ℓ(I) are 2^{−i}ℓ(I)-separated, at most C2^{in} of them; Σ_i2^{in}2^{−2in} converges. (∗) in B7.2a: 5λ_i < |x−t| ≤ 19λ_i on R, R ∌ t; the test on R is local; the rest has the kernel max(|x−t|,|y−t|)^{−n} and is a Hardy operator. I checked B7.2a line by line: correct for every t ∈ S, not only for t ∈ D. The components of a vector-valued T are treated one after the other; (1.1)–(1.3) and Lemmas 1, 2 use the full kernel, |k| ≥ c₀|x−y|^{−n}.

**D6. Measures of the task.** (a) σ = w = Mδ_t: T = 0 and 𝒬 = 0; the theorem is trivial, but Lemma 2 of [B8] for whole cubes fails (F1). (b) σ = w = Σm_jδ_{t_j}: for two points the test on the smallest interval that contains them gives m_im_j|t_i−t_j|^{−2} (p = 2, |k| = 1/|x−y|), that is the norm of this pair; quickly growing weights do not help, see Section 6. (c) *σ = sδ_t+σ′, w near t:* to hide the tail of the point t from all tests, T1_R must be small on w for all R ∋ t. The field of the mass inside Q(t,2^{i−λ}) at the scale 2^i can only be compensated by a comparable mass at the scale 2^i; then M_i grows geometrically, and the tail Σ_iw(A_i)s^{p−1}2^{−inp} is dominated by Σ(s/M_{i−1})^{p−1}. This is the content of the proof of Lemma 1. (d) *p near 1 or large:* only the constants 1/(p−1), 1/(p′−1), θ, B′ change. (e) *n = 1, Hilbert transform:* the theorem of Li, Sawyer, Shen and Wick (arXiv:2612.37913, Theorem 1.1) has the same a, b in all terms of the test and all pairs of Radon measures. Its test constant is ≤ 𝒬, and 𝒬 ≤ CN_p by D4. So the two statements agree; for this kernel the known one needs fewer tests.

## 5. Where [A], B7, B8 use "no common point masses"

**In [B8] (second version).** Lemma 1: not used. Lemma 2: only in the last paragraph (from disjoint sets to whole cubes, and the finite norm). Lemma 3: (1) last clause of (c); (2) *(a), last case, and (b), last case: Lemma 2 for G = X (F1; overlooked in B11)*. 3.1: J° = J (F2). B8.4: Lemma 4.1 (c), the second and third integrals in (4.1), (4.2) of [A], and T̃ = T.

**In [A]** (line numbers of `constructor_A.md`) every place where 𝒜, (4.1), (4.2), (4.4) or Lemmas 4.1–4.3 occur; right column: what B11 puts there.

| lines | place | now |
|---|---|---|
| 43 | (1.1), tail at a point | Lemma 1 of B11 |
| 45–57 | ℓ_t, (1.2), Lemma 1.1 | need only (1.1); correct with C𝒬 in place of 𝒜 |
| 60–61 | T̃, (1.4) | positive operator of norm ≤ C𝒬; local quadratic tests for T̃, T̃* |
| 64–66 | (1.5) | not available for cubes, not needed; only the points: pairs (σ_tℓ_t^{−n}1_{{t}},1_{{t}}) and (3.1) |
| 68–70 | finite norm | B11.1, "Finite norms" |
| 146–147 | families for v; lists ℱ, 𝒢 | **family {J°} missing (F2)**; lists correct |
| 149–152 | (4.1), (4.2) | first integrals: local, (3.2) for T_{α,β} and T̃; second integrals only for {t}: Lemma 2 with ϱ → 0; third integral: only for points, (3.1) |
| 154 | (4.4) | used only in the old proof of Lemma 4.1 |
| 156, 161 | Lemma 4.1 (a) | (1.3) and (3.1) with Σ_i2^{in}2^{−2in} |
| 157, 162 | Lemma 4.1 (b) | (1.3) |
| 159, 163 | Lemma 4.1 (c) | Lemma 2, and (1.2) between ball and cube |
| 165–168 | Lemma 4.2 | contains no size condition |
| 170–174 | Lemma 4.3 | [B7], B7.2a, (∗): local test for T̃*, Lemmas 4.1 (b), (c), 4.2, and Lemma 2 for y = t |
| 184–189 | (P1), (P3), (P4) | (P1) and (P4), case (B), need (A₁) on J° (F2); (P3): Cauchy–Schwarz and Lemma 4.1 (a) |
| 286–298 | (7.1) | (K3) local; (7.5): Lemma 4.1 (a) |
| 303 | 7.3 (i) | (∗), and the local test if S° = S |
| 304 | 7.3 (ii) | k = 0: second claim of Lemma 2 with ϱ → 0, multiplied by w_t²/ν_t = v(t)^{−1}w_t; k ≥ 1: Lemma 4.1 (a), here the pair x = y = t counts, ν_tμ_t ≤ C𝒬²ℓ_t^{2n} |
| 305 | 7.3 (iii) | Lemma 4.1 (a) |
| 316–317 | top cubes, close pairs | [B7], 2.1–2.4 and B7.2a, Step 3 |
| 319 | pairs that are not close | Lemma 4.1 (a) |
| 323 | end | ‖T‖ ≤ ‖T̃‖+C𝒬 by Lemma 1 |

**In [B7] (second version):** 2.1 (pairs that are not close: Lemma 4.1 (a)), 2.3 (Lemma 4.1 (b)), B7.2a: Step 1 (see above), Step 2 (second integral for {t}), Step 3 (Lemma 4.1 (b) for the pairs (C,{t}); (∗) for the cell that contains t′). There is no other place. So apart from F1 and F2 the list in B11.4 is complete.

## 6. Tests

`code_n017_B11_hostile/line_tests.py`, output `out_line_tests.txt`; it decides nothing. n = 1, finite measures with 1 to 3 common point masses and up to 6+6 other points, masses between e^{−60} and e^{60}; kernels 1/(x−y), 1/|x−y| and |x−y|^{−1+3i} (complex, |k| = 1/|x−y|); p = 1.05, 1.2, 2, 5, 21. The denominator is the largest local test for ONE interval over 41 smooth truncations (these tests are contained in 𝒬). Hill climbing (5 seconds for each entry) for the largest quotient:
1. tail at a point (Lemma 1): between 1.2 and 2.8 in all 45 cases, no growth with the number of points beyond this;
2. disjoint sets, (1.1): between 1.0 and 1.5;
3. norm for p = 2 (Theorem B22): between 1.2 and 1.7;
4. whole intervals, w(Q)^{1/p}σ(Q)^{1/p′} against 𝒬ℓ(Q): 10^{18} to 10^{26}, only limited by the allowed masses. So the statement that [B8] uses for G = X fails without the hypothesis, as F1 says.
A first run had meaningless entries (10^{49}) for p = 1.05 and p = 21, caused by underflow of 21st powers; the norms were then scaled and all runs repeated. *Not tested:* the weighted statements (1.2) and Lemma 2, the norm for p ≠ 2, and n ≥ 2. The exponent in F1 (minimum of τ and q^{2/p}τ^{−1/r₀} at most q^{1/(p−1)}) was checked on 200000 random triples (p,q,τ).

## 7. Order of the constants

n, p, m, c₀ and the C_j are given. K in (1.1)–(1.3) of [A] (n, p); s, θ, c in (3.3) (3ⁿ+2 families, n, p); B′ = max((2n+1)/θ, 2n(p−1)+1) (changed by F1); ε = 1/300; K, η and the finitely many pairs (a_j,R_j) of Lemma 1 of [B8] (by compactness, not explicit); the constant in (1.1); λ (n, c₀, C₀, C₁); the constants C(λ) in Lemmas 1, 2; then ℓ_t with C𝒬; then the constants of [A], Sections 5–7; then κ, then δ in [B7]. λ does not depend on constants that are chosen later; ℓ_t is defined after Lemma 1, and Lemma 1 does not use ℓ_t; the weights are chosen after T̃; (1.2) is proved with the weights and is used in Lemma 2. No circle. If 𝒬 = 0, replace 𝒬 by an arbitrary positive number. ‖T̃‖ < ∞ before the absorption: B11.1.

## 8. Answer to the question of the sheet; what is open

The sources ask for a real-variable condition, necessary and sufficient, for the two-weight inequality of a Calderón–Zygmund operator, for weights or measures. With F1 and F2 Theorem B22 answers this for every smooth non-degenerate kernel (|k| ≥ c₀|x−y|^{−n}), every n and p and every pair of measures: quadratic tests on indicators of cubes, output on the tested cube, no A_p condition. Compared with what is there: Theorem `t:all` (i) has global tests with one truncation (a,b) in all terms, for all pairs of measures; Theorem B19 has local tests without common point masses. For p = 2 the statement is already Corollary B17 (b) in the second version of B7, for all pairs of measures. New is therefore the case p ≠ 2 with common point masses. For weights (densities) nothing changes.
*Open:* whether for p ≠ 2 and n ≥ 2 one truncation (a,b) in all terms of a local test is enough (known for n = 1 and for the vector of the Riesz transforms); explicit constants; kernels with finitely many derivatives (the proof uses about (2n+1)/θ of them); degenerate kernels, where the statement is false (one Riesz transform, n ≥ 2, p = 2, Theorem `t:oneR` (iii)).

## 9. Novelty and credit

Read for this audit: arXiv:2612.32079, Lemma 2.1 (statement, Step 1 and most of Step 2), arXiv:2612.37913, Theorem 1.1 and the beginning of Section 2.3. One search on general kernels, quadratic local tests and common point masses, besides the searches made for my report on B9: only results for the vector of the Riesz transforms and the Hilbert transform (all pairs of measures), and for general kernels with doubling measures or energy conditions. I found no statement like Theorem B22 for other kernels on ℝⁿ, n ≥ 2. The method of Lemmas 1 and 2 is known (F3); what is specific here is that the direction of the kernel is not used. This was a short search.

## 10. B9, second version against the first version

First version md5 a598e57c… (audited by me), second version md5 6fbd2d65…; compared with `diff`, line by line. *The proof is unchanged.* The changes:

| place | change | right? |
|---|---|---|
| title lines | reference to `constructor_B7_v2.md`, note on the second version | the note stands in the middle of the list of references, between [B7] and [S]; move it to the end (cosmetic). B7.4 is the same in both versions of B7, except for "at its beginning read ∫ over R of T1_R squared ≤ σ(R)", which is right |
| B9.0, kernels of T_{a,b} written out | kernel with the cut-offs χ(·/a), χ(b/·), χ non-decreasing | right |
| B9.0, sentence after the theorem | c is now the mean with respect to σ, resp. w | right |
| B9.0, new parenthesis "(With another c the two tests need not control the function (x_i−c)1_R of small norm.)" | | **wrong letter:** with another c the function (x_i−c)1_R is itself tested; what is not controlled is (x_i−m)1_R, m the mean. *Replace by:* "(With another c the two tests need not control the function (x_i−m)1_R, m the mean, whose norm can be much smaller.)" |
| B9.1, source and tests on 1_G alone | identity and bound √2𝒯_{loc}(…)^{1/2} | right (D4 of my report on B9) |
| B9.2, pairs of two cubes in one larger cube | | right |
| after the proof: corollary 𝒜_P ≤ C𝒯_{loc}; remark on sharp truncations | | right; [B], Theorem B1 (ii), bounds 𝒜_P by the global tests, hence by the norm |
| B9.3, item (iv) for Theorem `t:oneR` | the text of my report | right, identical |

Verdict: the second version of B9 is **VALID** with one wording to correct (the parenthesis).

## Log
- 2:44 PM PT skeleton saved (the file name was free), md5 of the text checked
- 2:45 PM PT B11, B8 (second version) and B7 (second version) read completely once
- 2:45 PM PT [A], Sections 1 to 4 read
- 2:49 PM PT [A] read completely; first finding: (1.2) uses Lemma 2 of B8 for G = X (top scale), which is false with common point masses; repair found
- 2:51 PM PT Section 3: F1 (top scale in (1.2), complete repair) and F2 (family of the nodes J°) saved
- 2:52 PM PT Section 10 (B9, second version) saved: proof unchanged, one wrong letter in a new parenthesis
- 2:56 PM PT line_tests.py: first short run (tail at a point, disjoint sets, norm for p = 2 bounded by about 2.6; the statement for whole cubes fails with common point masses, as F1 says); long run started
- 2:56 PM PT Section 4, D1 and D2 saved
- 2:57 PM PT Section 5 (complete list of the places) saved
- 2:57 PM PT Section 4 (D3 to D6) and Section 7 saved
- 2:58 PM PT Sections 1, 2, 3 saved (F3, F4, C1 to C6 added)
- 2:58 PM PT Sections 8 and 9 saved
- 3:09 PM PT line_tests.py: for p = 1.05 and p = 21 powers under- and overflowed (meaningless values of 1e49); norms are now scaled, all tests repeated
- 3:17 PM PT Section 6 and the verdict line saved; report proofread; finished
