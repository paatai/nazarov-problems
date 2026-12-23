Curated by Paata Ivanisvili

# Blind reconstruction: quantitative Zygmund theorem on multi-scale sets (problem N133), Statements A–F

22 December 2026. Started 11:35 PT. First version 11:49 PT. FINAL VERSION, 12:13 PT.

**Level 1 for all statements.** Read: `/tmp/work/RULES_BLIND2.md`, `blind_statements_A.md` (md5 9e958124e8b7b7c49eb1353728291a1a), `blind_statements_A2.md` (md5 f87d4cdaddab0e539e4d7370c1f96810), and Theorem 1.4 of Nazarov's paper of 1993 as the source of (F2); after the proofs, the papers in §9. No hint file, constructor file, sketch, audit file or code of this folder was opened, the folder was not listed, and `paper/zygmund-exponent` was not opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| D (approximate recurrences) | **VALID**, complete proof, with exactly the constant of the statement | §2 |
| C (filling small clusters) | **VALID**, complete proof, with exactly the constant of the statement | §3 |
| E (any number of scales) | **VALID**, complete proof; Q_j ≥ 8A is sufficient in the place of Q_j ≥ 16A | §4 (Theorem 1) |
| A (first form, with the term L) | **VALID**; contained in Theorem 1, and the term L is not needed | §5 |
| B(a), B(b) with the random part | **VALID** | §5 |
| F | **VALID** | §5 |
| *Extra, not in the statements:* Theorem 2, the bound of E **without the factor A**, with Q_j ≥ 8 as the only condition on the ratios | complete proof, one reader only; needs a second check | §6 |

In the numbering of the task I read D as Lemma 1, A (now E) as Theorem 2, B (now also F) as Corollary 3 and C as Proposition 4. No correction of a statement is necessary. Imported: only (F2). (F1) is proved in §1, and (F3) is used once, in a weaker form with an additional logarithm, which is proved in the appendix.

## 1. Conventions and tools

Subsets of 𝕋 are identified with 1-periodic subsets of ℝ; the measure is taken over one period. C, c are positive absolute constants, C_0 = 64e/π. The norm ‖·‖ is that of L²(𝕋).

**(F1), proof.** On L²_Λ let T have the matrix (\hat 1_{E'}(λ−λ'))_{λ≠λ'} with zero diagonal. T is self-adjoint, and ‖T‖²_{HS} ≤ RΣ_{r≠0}|\hat 1_{E'}(r)|² ≤ R|E'|. Let V be spanned by the eigenvectors of T with eigenvalues < −|E'|/2. Then dim V·|E'|²/4 ≤ R|E'|, and for h ⊥ V: ∫_{E'}|h|² = |E'|‖h‖²+⟨Th,h⟩ ≥ ½|E'|‖h‖². ∎

**(F2), source.** F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66 (English: St. Petersburg Math. J. 5 (1994), 663–717), Theorem 1.4: for p(z) = Σ_{k=1}^n c_kz^{m_k} with integers m_1 < … < m_n and measurable E ⊂ 𝕋, Σ|c_k| ≤ (16e/(π|E|))^{n−1} sup_E|p|, with normalized measure on 𝕋. Opened; the same as (F2).

**(F3′), the weak form of (F3).** If J is an arc, R(Λ) ≤ R and R ≥ 1, then log C(J,Λ) ≤ C(R/|J|)log(2R/|J|). This is weaker than (F3). Proof in the appendix.

## 2. Statement D

Let v = u on G and v = 0 off G, and g'_l = Σ_{k=0}^n a_kv_{l+k}. Then g'_l = 0 for l ∉ W. For l ∈ W
g'_l = g_l − Σ_{k: l+k∉G} a_ku_{l+k},
and here l+k ∈ ∂G, because {l,…,l+n} meets G. By the Cauchy–Schwarz inequality the last sum is at most (Σ_{k: l+k∉G}|u_{l+k}|²)^{1/2} in modulus. Every m ∈ ∂G has the form l+k for at most n+1 pairs (l,k). So

(2.1) Σ_l|g'_l|² ≤ 2S, S := Σ_{l∈W}|g_l|²+(n+1)Σ_{l∈∂G}|u_l|².

Let p(θ) = Σ_ka_ke^{2πikθ} and q(θ) = Σ_{m∈G}v_me^{−2πimθ}. Then Σ_lg'_le^{−2πilθ} = p(θ)q(θ), so ∫_𝕋|p|²|q|² ≤ 2S. We have ∫|p|² = 1 and |p|² ≤ n+1. The set B = {|p|² ≥ ½} satisfies 1 ≤ ½+(n+1)|B|, so |B| ≥ 1/(2(n+1)), and ∫_B|q|² ≤ 4S. Let B' = {θ∈B: |q(θ)|² ≤ (2/|B|)∫_B|q|²}. By Chebyshev's inequality |B'| ≥ |B|/2 ≥ 1/(4(n+1)), and on B' we have |q|² ≤ 8S/|B| ≤ 16(n+1)S. The polynomial q has the frequencies −m, m ∈ G. By (F2) for the set B'

(Σ_{m∈G}|v_m|)² ≤ (16e·4(n+1)/π)^{2(N−1)}·16(n+1)S = (C_0(n+1))^{2N−2}·16(n+1)S ≤ (C_0(n+1))^{2N−1}S,

since 16 ≤ C_0 = 55.4…. As Σ_G|u_l|² ≤ (Σ_G|v_m|)², this is Statement D. ∎

## 3. Statement C

**Lemma 1.** Let E, μ, R, Λ, n, t be as in Statement C. For every f ∈ L²_Λ there is a ∈ ℂ^{n+1} with Σ|a_k|² = 1 such that h = Σ_{k=0}^na_kf(·+kt) satisfies ‖h‖² ≤ (4(n+1)/μ)∫_E|f|².

*Proof.* Let E' = ⋂_{k=0}^n(E−kt), |E'| ≥ μ/2, and let V be the space in (F1). dim V ≤ 4R/|E'| ≤ 8R/μ, so dim V ≤ n. The n+1 functions f(·+kt) belong to L²_Λ. So some combination h with Σ|a_k|² = 1 is orthogonal to V. If x ∈ E', then x+kt ∈ E for 0 ≤ k ≤ n. Hence ½|E'|‖h‖² ≤ ∫_{E'}|h|² ≤ ∫_{E'}Σ_k|f(x+kt)|²dx ≤ (n+1)∫_E|f|². ∎

*Proof of C.* Fix f, and a, h from Lemma 1. Note that 0 ∈ G_x for x ∉ E. If l ∉ G_x and |l−j| ≤ n for some j ∈ G_x, then x+lt ∈ E, because otherwise the chain to j could be continued to l. So x+lt ∈ E for all l ∈ ∂G_x.

F is measurable: {x ∈ F: G_x = G} is, for each of the finitely many sets G ⊂ [−w,w] with 0 ∈ G, |G| ≤ N that are connected by steps ≤ n, the set of all x with x+lt ∉ E for l ∈ G and x+lt ∈ E for l ∈ ∂G; for the other sets G it is empty.

For x ∈ F we apply Statement D to u_l = f(x+lt), g_l = h(x+lt) and G = G_x. As |G_x| ≤ N and C_0(n+1) ≥ 1,

|f(x)|² ≤ (C_0(n+1))^{2N−1}(Σ_{l∈W_x}|h(x+lt)|²+(n+1)Σ_{l∈∂G_x}|f(x+lt)|²1_E(x+lt)).

Here W_x ⊂ [−w−n,w] and ∂G_x ⊂ [−w−n,w+n]. We integrate over F and estimate every integral on the right by the one over 𝕋:

∫_F|f|² ≤ (C_0(n+1))^{2N−1}((2w+n+1)‖h‖²+(n+1)(2w+2n+1)∫_E|f|²),

and Lemma 1 gives Statement C. ∎

## 4. The multi-scale theorem

> **Theorem 1.** Let L, d_j, Q_j, M, I, ρ_j, the holes, E, μ, A, R, Λ be as in Statement A; in particular ρ_j ≤ 1/64, d_1 ≤ μ/4 and **Q_j ≥ 8A** for j < L. Then
> log C(E,Λ) ≤ C(R/μ)(1+AΣ_{j≤L}ρ_j+AΣ_{j<L}1/Q_j) log(2AR/μ).

**Idea.** The holes are filled from the smallest scale upwards by Statement C. Points close to larger holes cannot be filled; so the larger holes grow a little, by O(d_{i+1}) when the scales > i are done. A scale i with many holes ("heavy") is filled alone, with a step t that is small compared with d_i; the clusters have O(An(ρ_i+1/Q_i)) elements. A block of consecutive scales with small total density ("light") is filled at once, with a random step t: every point of the block is isolated with probability ≥ ½, so N = 1, and the cost is one factor (2AR/μ)^C for the whole block. The number of blocks is O(1+An(Σρ_j+Σ1/Q_j)).

### 4.1. Set-up

Put X = 2AR/μ ≥ 2, n̄ = 9R/μ, c_1 = 1/1200, θ = c_1/(An̄).

Let 𝓗_j, 1 ≤ j ≤ L, be the set of all holes of scale j, continued periodically to ℝ; we take them closed and omit those of length 0, which changes E only by a null set. As 1/d_j ∈ ℕ, every cell [kd_j,(k+1)d_j], k ∈ ℤ, contains at most one H ∈ 𝓗_j. Let 𝓗_0 be the set of the closures of the components of ℝ∖I (empty if |I| = 1). Let H^e = {x: dist(x,H) ≤ e}, and for 0 ≤ i ≤ L, e ≥ 0

E_i(e) = ℝ ∖ ⋃_{j=0}^i⋃_{H∈𝓗_j}H^e.

E_L(0) = E up to a null set. We construct indices L = i_0 > i_1 > … > i_m = 0, the *active* indices, and numbers e_i for active i, with e_L = 0 and

(4.1) e_i ≤ d_{i+1}/6 for active i < L.

We write E_i = E_i(e_i). For an active i ≥ 1, (4.1) has three consequences.

(a) *In one period the complement of E_i is a union of at most m_i ≤ (3/2)|I|/d_i closed intervals.* There are at most |I|/d_j holes of scale j, and Σ_{j≤i}1/d_j ≤ (8/7)/d_i because Q_j ≥ 8. For the interval in 𝓗_0 we use 1 ≤ |I|/(4d_1) ≤ |I|/(4d_i), since 4d_1 ≤ μ ≤ |I|. And 8/7+1/4 ≤ 3/2.

(b) *|E_i| ≥ (15/16)μ.* Indeed |E_i| ≥ μ−2e_im_i, and for i < L we have 2e_im_i ≤ |I|d_{i+1}/(2d_i) = |I|/(2Q_i) ≤ μ/16. So n_i := ⌊8R/|E_i|⌋ satisfies 8 ≤ n_i ≤ n̄.

(c) For j ≤ i put ρ'_j = ρ_j+2e_i/d_j. *Then |H^{e_i}| ≤ ρ'_jd_j for H ∈ 𝓗_j*, and for every i' ≤ i we have Σ_{j=i'}^i2e_i/d_j ≤ (8/7)·2e_i/d_i ≤ 1/(2Q_i) if i < L; for i = L this sum is 0.

### 4.2. Heavy step: ρ'_i > θ. From E_i to E_{i−1}

Let t = d_i/(64An_i), s = n_it = d_i/(64A), ℓ = ρ'_id_i = ρ_id_i+2e_i, and
e_{i−1} = e_i+2ℓ+2s = 5e_i+2ρ_id_i+2s.
(4.1) holds for i−1: e_{i−1} ≤ (5/48+1/32+1/32)d_i = d_i/6.

*The set E_i and the number t satisfy the hypothesis of Statement C.* If x ∈ E_i and x+kt ∉ E_i for some k ≤ n_i, then [x,x+s] meets one of the intervals in (a). The measure of these x is at most m_is ≤ (3/128)μ ≤ |E_i|/2.

*Clusters.* Let x ∈ E_{i−1}∖E_i. The interval Y = [x−2ℓ−2s,x+2ℓ+2s] does not meet H^{e_i} for H ∈ 𝓗_j, j < i, since dist(x,H) > e_{i−1} = e_i+2ℓ+2s. So Y∖E_i is covered by the intervals K_k = H_k^{e_i}, where H_k ∈ 𝓗_i is the hole in the k-th cell of scale i (if there is one). These intervals have lengths at most ℓ. Of two consecutive gaps, between K_{k−1} and K_k and between K_k and K_{k+1}, at least one is longer than s: otherwise the k-th cell, which lies between H_{k−1} and H_{k+1}, would give
d_i ≤ e_i+s+ℓ+s+e_i ≤ (1/24+1/32+1/64+1/24)d_i < d_i.
(If K_k is missing, the gap between K_{k−1} and K_{k+1} is at least d_i−2e_i > s.) Let x ∈ K_k, and let Z be the union of K_k and of those of its neighbours K_{k±1} whose distance from K_k is at most s. There is at most one such neighbour, and beyond it there is again a gap longer than s. So Z ⊂ [x−2ℓ−s,x+2ℓ+s], and all points off Z whose distance from Z is at most s belong to Y and to E_i. A chain as in Statement C starts at x ∈ Z and has steps of length at most n_it = s, so it stays in Z. As Z consists of at most two intervals of length at most ℓ,

|G_x| ≤ N := ⌊2ℓ/t⌋+2, G_x ⊂ [−w,w], w := N+n_i.

*Cost.* By Statement C for E_i, ∫_{E_{i−1}∖E_i}|f|² ≤ K∫_{E_i}|f|² with K = (C_0(n_i+1))^{2N−1}(2w+2n_i+1)(4(n_i+1)/|E_i|+n_i+1). Here N ≤ 128An_iρ'_i+2 ≤ (128+2/c_1)An̄ρ'_i, because An̄ρ'_i > c_1. Moreover N, n_i and 1/|E_i| are at most CX. So

(4.2) ∫_{E_{i−1}}|f|² ≤ exp(C·An̄ρ'_i·log X)∫_{E_i}|f|², f ∈ L²_Λ.

### 4.3. Light step: ρ'_i ≤ θ. From E_i to E_h with h < i

Let h ≥ 0 be the smallest index with η := Σ_{j=h+1}^iρ'_j ≤ θ. Put T = d_{h+1}/(16n_i) and
e_h = e_i+n_iT = e_i+d_{h+1}/16.
(4.1) holds for h: e_i ≤ d_{i+1}/6 ≤ d_{h+1}/48 if i < L, so e_h ≤ d_{h+1}/12. Let U be the union of all H^{e_i} with H ∈ 𝓗_j, h < j ≤ i. By (c) |U| ≤ Σ_{j=h+1}^i(|I|/d_j)ρ'_jd_j = |I|η.

*For every t ∈ [T/2,T] the hypothesis of Statement C is satisfied for E_i.* Let x ∈ E_i and x+kt ∉ E_i, 1 ≤ k ≤ n_i. Either x+kt ∈ U; the measure of these x is at most n_i|U| ≤ n̄|I|θ = c_1μ. Or [x,x+n_iT] meets H^{e_i} for some H ∈ 𝓗_j, j ≤ h. If h ≥ 1, the measure of these x is at most (3/2)(|I|/d_h)·d_{h+1}/16 = (3/32)|I|/Q_h ≤ 3μ/256, as in (a). If h = 0, it is at most d_1/16 ≤ μ/64. The sum is less than |E_i|/2.

*Isolated points.* Let x ∈ E_h∖E_i, and let t be uniformly distributed in [T/2,T]. **Claim:** with probability at least ½ we have x+lt ∈ E_i for all l with 1 ≤ |l| ≤ n_i.

For |l| ≤ n_i we have |lt| ≤ n_iT, and dist(x,H) > e_h = e_i+n_iT for all H ∈ 𝓗_j, j ≤ h. So x+lt ∉ H^{e_i} for these H, and only U matters. Let K = H^{e_i} be one of the intervals of U, of scale j. Its length is at most ρ'_jd_j ≤ θd_{h+1} ≤ c_1d_{h+1}/n_i = 16c_1T < T/2.
- If x ∈ K, then |lt| ≥ T/2 > |K|, so x+lt ∉ K.
- Let K lie to the right of x, at the distance D > 0, and let l ≥ 1. The probability of x+lt ∈ K is at most 2|K|/(lT). It is zero unless D ≤ lT and lT/2 ≤ D+|K| < D+T/2, that is, unless D/T ≤ l < 2D/T+1. The sum of 1/l over these l is at most 3 (for D ≤ T only l = 1, 2 are possible; for D > T there are at most D/T+2 such l, and 1/l ≤ T/D). So Σ_{l≥1}P(x+lt ∈ K) ≤ 6|K|/T.
- The intervals K of scale j that meet [x,x+n_iT] come from cells that meet [x−e_i,x+n_iT+e_i]. Their number is at most n_iT/d_j+3, since 2e_i ≤ d_j.

So the probability that x+lt ∈ U for some 1 ≤ l ≤ n_i is at most
Σ_{j=h+1}^i(6ρ'_jd_j/T)(n_iT/d_j+3) = Σ_j(6n_iρ'_j+18ρ'_jd_j/T) ≤ (6+18·16)n_iη = 294n_iη,
because d_j/T ≤ d_{h+1}/T = 16n_i. The same bound holds for −n_i ≤ l ≤ −1. Together 588n_iη ≤ 588n̄θ ≤ 588c_1 < ½. This proves the claim.

*Cost.* Let F_t be the set of all x ∉ E_i with x+lt ∈ E_i for 1 ≤ |l| ≤ n_i. For x ∈ F_t we have G_x = {0}. Statement C with N = w = 1 gives ∫_{F_t}|f|² ≤ K'∫_{E_i}|f|² with K' = C_0(n_i+1)(2n_i+3)(4(n_i+1)/|E_i|+n_i+1) ≤ CX^4, for every t ∈ [T/2,T]. We average over t. By the claim and Fubini's theorem ½∫_{E_h∖E_i}|f|² ≤ K'∫_{E_i}|f|². So

(4.3) ∫_{E_h}|f|² ≤ (1+2K')∫_{E_i}|f|² ≤ X^C∫_{E_i}|f|², f ∈ L²_Λ.

### 4.4. Conclusion

We start with i = L, e_L = 0 and make heavy or light steps until the index 0 is reached. E_0 is an arc of length at least |I|−2e_0 ≥ |I|−d_1/3 ≥ (11/12)μ, or E_0 = 𝕋. By (F3′), or trivially, log C(E_0,Λ) ≤ C(R/μ)log X. Put Σ = Σ_{j≤L}ρ_j+Σ_{j<L}1/Q_j.

*Heavy steps.* By (c) ρ'_i ≤ ρ_i+1/(2Q_i) for i < L and ρ'_L = ρ_L. Every i occurs at most once, so by (4.2) all heavy steps together cost at most exp(C·An̄Σ·log X).

*Light steps.* Let a light step lead from i to h ≥ 1. By the choice of h and by (c)
θ < Σ_{j=h}^iρ'_j ≤ Σ_{j=h}^iρ_j+1/(2Q_i) (without the last term if i = L).
The sets {h+1,…,i} of different steps are disjoint, so every j belongs to at most two of the sets {h,…,i}. Hence the number of light steps is at most 1+2Σ/θ = 1+(2/c_1)An̄Σ; the 1 stands for the step with h = 0. By (4.3) all light steps together cost at most exp(C(1+An̄Σ)log X).

Altogether log C(E,Λ) ≤ C(R/μ)log X+C(1+An̄Σ)log X. As n̄ = 9R/μ and R/μ ≥ 1, this is Theorem 1. ∎

## 5. Statements A, B, E, F

**E and A.** Statement E is Theorem 1 with the stronger hypothesis Q_j ≥ 16A. The right side in Statement A is at least the one in Theorem 1. ∎

**F.** The holes of scale j have total length at most ρ_j|I|. So μ ≥ |I|(1−Σρ_j) ≥ |I|/2 and A ≤ 2. Then Q_j ≥ 32 ≥ 16A, the bracket is at most 1+1+2 = 4, and log(4R/μ) ≤ 2log(2R/μ) because 2R/μ ≥ 2. ∎

**B(a).** Again A ≤ 2, and Q_j ≥ 16 ≥ 8A. Σ_{j<L}1/Q_j ≤ (L−1)/L < 1. So Theorem 1 gives log C(E,Λ) ≤ C(R/μ)log(2R/μ), which is stronger than B(a). ∎

**B(b), every placement.** Put R = nμ/8 ≥ 1; then R(Λ) ≤ R. We have ρ_j ≤ 1/(n+1) ≤ 1/64, Σρ_j ≤ L/(n+1) < 1 and Σ_{j<L}1/Q_j ≤ (L−1)/n < 1. Theorem 1 with R/μ = n/8 gives log C(E,Λ) ≤ C(n/8)(1+2A)log(An/4) ≤ CAn log(2An). ∎

**B(b), random positions.** The holes have fixed lengths ≤ ρ_jd_j, and the left end point of a hole of length r in the cell [kd_j,(k+1)d_j) is uniform in [kd_j,(k+1)d_j−r]. For fixed x ∈ I the probability that the hole of scale j in the cell of x contains x is at most r/(d_j−r) ≤ ρ_j/(1−ρ_j) ≤ 1/n. The scales are independent. So P(x ∈ E) ≥ (1−1/n)^L ≥ (1−1/n)^n ≥ 1/3; the last inequality holds for n ≥ 6. Hence the mean value of μ is at least |I|/3. The numbers |E∩[kd_1,(k+1)d_1)|, 0 ≤ k < M, are independent, because every hole lies in one cell of scale 1, and they have values in [0,d_1]. So Var μ ≤ Md_1²/4 = |I|d_1/4, and by Chebyshev's inequality
P(μ < |I|/6) ≤ (|I|d_1/4)/(|I|/6)² = 9d_1/|I|.
If μ ≥ |I|/6, then A ≤ 6, nμ ≥ n|I|/6 ≥ 8, d_1 ≤ |I|/24 ≤ μ/4 and Q_j ≥ n ≥ 63 ≥ 8A. So the first part of B(b) applies to every Λ with 8R(Λ) ≤ nμ and gives log C(E,Λ) ≤ 6Cn log(12n) ≤ C'n log n. ∎

## 6. Extra: the factor A is not needed (not part of the statements; needs a second check)

> **Theorem 2.** Let L, d_j, Q_j, M, I, ρ_j, the holes, E, R, Λ be as in Statement A, but assume only ρ_j ≤ 1/64, M ≥ 4 and **Q_j ≥ 8** for j < L. Let μ_j be the measure of I without the holes of the scales 1,…,j; so μ_0 = |I| and μ_L = |E| = μ. Then μ_j ≥ (1−2ρ_j)μ_{j−1} for all j, in particular μ > 0, and
> log C(E,Λ) ≤ C R(1/|I|+Σ_{j≤L}ρ_j/μ_j+Σ_{j<L}1/(Q_jμ_j)) log(2R/μ) ≤ C(R/μ)(1+Σ_{j≤L}ρ_j+Σ_{j<L}1/Q_j) log(2R/μ).
>
> **Corollary.** Let in addition every cell of scale j in I contain a hole of length at least κρ_jd_j, 0 < κ ≤ 1. Then Σ_jρ_j/μ_j ≤ 4/(κμ). If moreover ρ_j ≥ ρ > 0 for all j, then log C(E,Λ) ≤ (C/(κρ))(R/μ)log(2R/μ) for every number L of scales.

This contains A, B, E and F, because 4d_1 ≤ μ gives M ≥ 4. It is new information only if A = |I|/μ is large. By (6.2) log A ≤ 3Σρ_j, so for large A the bound in E is at least of the order (R/μ)A = R|I|/μ², up to a logarithm; in Theorem 2 this factor A is missing. The Corollary applies to all stages of a construction of Cantor type with fixed ratio Q ≥ 8 and fixed relative hole size ρ ≤ 1/64, for which μ → 0 exponentially in L.

**Counting.** The factor A came from comparing the number |I|/d_j of all holes with μ. But most of these holes may lie in larger ones. Call H ∈ 𝓗_j *relevant* if it is not contained in the union of the holes of the scales < j. Let m*_j be the number of relevant holes of scale j in one period. The union of all holes of the scales ≤ i is the union of the relevant ones, and the same holds for the unions of their e-neighbourhoods. We claim for 1 ≤ j ≤ L
- (6.1) m*_j ≤ 2μ_{j−1}/d_j,
- (6.2) μ_j ≥ (1−2ρ_j)μ_{j−1} ≥ (31/32)μ_{j−1},
- (6.3) 1+Σ_{k≤j}m*_k ≤ 3μ_j/d_j.

*Proof.* Let H be relevant, of scale j, in the half-open cell c. If c meets no larger hole, then c lies in the set with the measure μ_{j−1}; there are at most μ_{j−1}/d_j such cells. Otherwise let k < j be the smallest scale of a hole H' that meets c. Then H' is relevant, since otherwise c would meet a still larger hole. And c is not contained in H', since H is relevant. So c contains an end point of H'. Hence m*_j ≤ μ_{j−1}/d_j+2Σ_{k<j}m*_k. Assume (6.1) and (6.2) for all k < j. As μ_{k−1} ≤ (32/31)^{j−k}μ_{j−1} and 1/d_k ≤ 8^{−(j−k)}/d_j,
2Σ_{k<j}m*_k ≤ 4Σ_{k<j}μ_{k−1}/d_k ≤ (4μ_{j−1}/d_j)Σ_{r≥1}(4/31)^r = (16/27)μ_{j−1}/d_j,
and (6.1) follows for j. The relevant holes of scale j have total measure at most m*_jρ_jd_j ≤ 2ρ_jμ_{j−1}; this is (6.2). In the same way Σ_{k≤j}m*_k ≤ 2Σ_{k≤j}μ_{k−1}/d_k ≤ (2μ_j/d_j)(32/31)Σ_{r≥0}(4/31)^r = (64/27)μ_j/d_j. Finally μ_j/d_j ≥ (31/32)^j·4·8^{j−1} ≥ 31/8, so 1 ≤ (17/27)μ_j/d_j, and (6.3) follows. ∎

**Changes in Section 4.** Let X = 2R/μ and c_1 = 1/1200 as before. The active indices, e_i, E_i and (4.1) are as in 4.1; now (4.1) gives e_i ≤ d_i/48 for i < L because Q_i ≥ 8.
- *(a), (b).* The complement of E_i is the union of the e_i-neighbourhoods of the relevant holes of the scales ≤ i and of the element of 𝓗_0 (if there is one). By (6.3) these are at most 3μ_i/d_i intervals in a period. So |E_i| ≥ μ_i−6e_iμ_i/d_i ≥ (7/8)μ_i, and n_i = ⌊8R/|E_i|⌋ satisfies 8 ≤ n_i ≤ 10R/μ_i. (c) is unchanged.
- *Threshold.* The step at i is heavy if ρ'_i > θ_i := c_1/n_i.
- *Heavy step.* t = d_i/(64n_i), s = d_i/64, and ℓ, e_{i−1}, N, w as in 4.2. The proof of (4.1), the bounds for the gaps and the description of the clusters are unchanged. The exceptional measure for Statement C is at most (3μ_i/d_i)s ≤ (3/64)μ_i < |E_i|/2. Now N ≤ 128n_iρ'_i+2 ≤ (128+2/c_1)n_iρ'_i, and the cost is at most exp(Cn_iρ'_i log X).
- *Light step.* h is the smallest index with η = Σ_{j=h+1}^iρ'_j ≤ θ_i; T and e_h are as in 4.3. By (6.2) μ_i ≥ (1−2η)μ_h ≥ ½μ_h. The complement of E_i is covered by the neighbourhoods of the relevant holes of scale ≤ h, by the interval of 𝓗_0, and by the union U* of the neighbourhoods of the relevant holes of the scales h+1,…,i. By (6.1) |U*| ≤ Σ_{j=h+1}^i(2μ_{j−1}/d_j)ρ'_jd_j ≤ 2μ_hη ≤ 4μ_iη. So the exceptional measure for Statement C is at most n_i|U*| ≤ 4c_1μ_i, plus (3μ_h/d_h)·d_{h+1}/16 ≤ (3/128)μ_h ≤ (3/64)μ_i if h ≥ 1, or d_1/16 ≤ μ_0/64 ≤ μ_i/32 if h = 0. The sum is less than |E_i|/2. The claim on isolated points and its proof are unchanged; at the end 588n_iη ≤ 588c_1 < ½. The cost is X^C.
- *Sum.* The heavy steps cost at most exp(CΣ_in_iρ'_i log X), and n_iρ'_i ≤ (10R/μ_i)(ρ_i+1/(3Q_i)), without the last term for i = L. For a light step from i to h ≥ 1 we have θ_i < Σ_{j=h}^iρ'_j ≤ Σ_{j=h}^iρ_j+1/(2Q_i), so 1 < (10R/(c_1μ_i))(Σ_{j=h}^iρ_j+1/(2Q_i)), and here μ_i ≥ ½μ_j for h ≤ j ≤ i. Every j belongs to at most two of the sets {h,…,i}. So the number of light steps is at most 1+CR(Σ_jρ_j/μ_j+Σ_{j<L}1/(Q_jμ_j)). The set E_0 is an arc of length at least (11/12)|I| or 𝕋, so log C(E_0,Λ) ≤ C(R/|I|)log X by (F3′). As R/|I| ≥ 1, this proves Theorem 2. ∎

*Proof of the Corollary.* For j ≥ 2 the set I without the holes of the scales < j consists of at most 1+Σ_{k<j}m*_k ≤ 3μ_{j−1}/d_{j−1} intervals. An interval of length λ contains at least λ/d_j−2 cells of scale j. So at least μ_{j−1}/d_j−6μ_{j−1}/d_{j−1} ≥ μ_{j−1}/(4d_j) cells of scale j are free of larger holes; for j = 1 all M = μ_0/d_1 cells are. Hence μ_{j−1}−μ_j ≥ (κ/4)ρ_jμ_{j−1}, that is, ρ_j/μ_j ≤ (4/κ)(1/μ_j−1/μ_{j−1}). The sum over j is at most 4/(κμ). If ρ_j ≥ ρ, then Σ_{j<L}1/(Q_jμ_j) ≤ (1/(8ρ))Σ_jρ_j/μ_j ≤ 1/(2κρμ). ∎

## 7. Remarks on the statements

1. *Range of Q_j.* By §4, 8A is sufficient in E. So E contains A completely, not only up to constants.
2. *Degenerate cases.* The hypotheses of A imply |I| ≥ 4d_1, so M ≥ 4. If ρ_j = 0 for all j, then E = I and the theorem is (F3′). If R(Λ) = 0, then Λ has at most one element and C(E,Λ) ≤ 1/μ, which is much smaller than the bound. If I = 𝕋, then 𝓗_0 is empty and E_0 = 𝕋.
3. *Not needed.* 1/d_1 ∈ ℕ is used only for the periodic continuation of the cells. If I ≠ 𝕋, it can be dropped, since only cells in I contain holes.
4. *Infinitely many scales.* The bounds do not depend on L. By monotone convergence of ∫|f|² over the decreasing sets they hold also for infinitely many scales, if |E| > 0 and the sums are finite.
5. *B(b).* In the random part n ≥ 63 is needed only for ρ_j ≤ 1/64 and Q_j ≥ 8A.
6. *The role of (F3).* The factor log(2AR/μ) stands before all terms of the claims, so the weak form (F3′) is sufficient.

## 8. Numerical checks (evidence only; no proof depends on them)

Folder `code_blind_A/`, every script with its output `.txt`.
- `check_recurrence.py`: Statement D, best constant for given (a,G) by an eigenvalue computation with 50 digits, 200 cases with n, N ≤ 5, among them polynomials with all zeros at one point of the circle: no violation; log(best constant) is at most 0.12 of log(bound).
- `check_steps.py`: the steps of 4.2 and 4.3 in exact integer arithmetic for 16 multi-scale sets. Heavy steps: (4.1), (b), |G_x| ≤ N and G_x ⊂ [−w,w] hold; if neighbouring holes touch in pairs, the largest cluster has 53 elements for N = 54. Light steps: the observed probability that a point is not isolated is at most 50n_iη (bound 588n_iη; only 60 samples of t for each point, so this is rough). One interval: the sum over l is at most 2|K|/T (bound 6|K|/T).
- `check_filling.py`: Statement C and Lemma 1 for five sets Λ with up to 30 elements and 13 sets E: true with a large margin. The quotient log C(J,Λ)/((R/|J|)log(2R/|J|)) is at most 0.66 for 8 pairs (J,Λ). Random model: the mean value of μ/|I| is 0.396 for n = L = Q = 6 (claim ≥ 1/3), and μ < |I|/6 did not occur.
- `check_counting.py`: (6.1)–(6.3), |E_i| ≥ (7/8)μ_i and the Corollary for 12 sets with up to 5 scales, also with holes placed next to larger ones: no violation.

## 9. Literature (searched 12:03–12:06 PT, after the proofs had been saved at 11:49 PT)

12 queries to the arXiv interface and 5 to Crossref. No result came from a copy of this repository.
- F. L. Nazarov 1993 (Chapter 3, read in part): Theorem 3.6 is the general bound with the exponent 2+ε. The proof of (F1) is the computation in his §3.4, and Lemma 1 is his device of nearly linearly dependent small shifts, with the same number n. Statement C applies it locally, only to the clusters of missing positions. I did not find C or D in this form there.
- M. Saucedo, S. Tikhonov, *A Logvinenko–Sereda theorem for lacunary spectra*, arXiv:2603.21950 (introduction read), after O. Kovrizhkin, Contemp. Math. 320 (2003) (not opened: the server returned an error twice): inequalities on ℝ for arbitrary thick sets and lacunary spectra; no dependence of the constant on R and |E|, no multi-scale sets. No overlap.
- Nothing found on constants for sets with holes at several scales.

**Verdict.** As far as I can tell the multi-scale theorem is new; its tools are due to Nazarov (and Zygmund, Turán). The search was short.

## 10. Disclosures

The first version was saved at 11:49 PT with the proofs of §§1–5 and of the appendix. §6 was added after that, before the final version. At 11:43 PT I tested whether the two names of my output files were free, by these names only. In the folder of the target I opened only the two statement files and my own files.

## Appendix. Proof of (F3′)

Let J be an arc, μ = |J| < 1, R(Λ) ≤ R, R ≥ 1. Let n = ⌊8R/μ⌋ ≥ 8, q = ⌈2n/μ⌉, t = 1/q, ω = e^{2πi/q}. Then nt ≤ μ/2, so |⋂_{k=0}^n(J−kt)| ≥ μ/2. Let f ∈ L²_Λ. Lemma 1 for E = J gives a and h with ‖h‖² ≤ (4(n+1)/μ)∫_J|f|². With p(z) = Σ_{k=0}^na_kz^k we have \hat h(λ) = p(ω^λ)\hat f(λ), and max_{|z|=1}|p| ≥ 1.

*Few bad classes.* Let B be the set of all residues b mod q with |p(ω^b)| < q^{−n}. **Then |B| ≤ n.** Suppose that b_0,…,b_n ∈ B are different, and let z_i = ω^{b_i}. Two different q-th roots of unity have a distance of at least 4/q. By Lagrange's formula, for |z| = 1,
|p(z)| ≤ Σ_{i=0}^n|p(z_i)|Π_{k≠i}|z−z_k|/|z_i−z_k| < (n+1)q^{−n}2^n(q/4)^n = (n+1)2^{−n} < 1,
a contradiction.

*Splitting.* Let f = f_1+f_2, where f_2 contains the frequencies λ with λ mod q ∈ B. Then ‖f_1‖ ≤ q^n‖h‖. We have f_2 = Σ_{b∈B}F_b, where F_b has the frequencies λ ≡ b, so F_b(y+l/q) = ω^{bl}F_b(y). We enlarge B to a set of exactly n residues (q ≥ n). Let l_0 ∈ ℤ, and let r be an integer. Let α(z) = Σ_{k=0}^{n−1}α_kz^k be the polynomial with α(ω^b) = ω^{b(l_0−r)} for b ∈ B. Then f_2(y+l_0/q) = Σ_{k=0}^{n−1}α_kf_2(y+(r+k)/q), and by Lagrange's formula Σ|α_k| ≤ n2^{n−1}(q/4)^{n−1} ≤ q^{n−1}·n2^{1−n} ≤ q^{n−1}. As μq ≥ 2n, for every y the arc J contains n consecutive points y+(r+k)/q, 0 ≤ k < n. So
Σ_{l_0 mod q}|f_2(y+l_0/q)|² ≤ q·q^{2n−2}Σ_{l mod q: y+l/q∈J}|f_2(y+l/q)|².
Integration over 0 ≤ y < 1/q gives ‖f_2‖² ≤ q^{2n−1}∫_J|f_2|² ≤ 2q^{2n−1}(∫_J|f|²+‖f_1‖²).

*Sum.* ‖f‖² = ‖f_1‖²+‖f_2‖² ≤ 3q^{2n−1}(∫_J|f|²+‖f_1‖²) ≤ 3q^{2n−1}(1+4(n+1)q^{2n}/μ)∫_J|f|². So log C(J,Λ) ≤ Cn log q ≤ C(R/μ)log(2R/μ), because q ≤ 17(R/μ)². ∎
