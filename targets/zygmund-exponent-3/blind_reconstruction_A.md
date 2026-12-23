Curated by Paata Ivanisvili

# Blind reconstruction A: a reduction for the quantitative Zygmund theorem (target `zygmund-exponent-3`, problem N133), level 1

- Statements: `blind_statements_A.md`, md5 ea783d5f4ff1e4650f89413341491e4f. No other file of the folder was opened, no hints were used, and neither the sheet N133 nor the other `zygmund-*` targets and papers.
- Disclosure: earlier today, in another task, a command printed the log entry of 22 December (01:55 PT) on N133. I saw there a reference to O. Kovrizhkin, J. Math. Anal. Appl. 288 (2003), Lemma 1, and that a bound with the power 2 is on record. It contains nothing about the claims below.
- First version: 06:22 PT, 22 December 2026 (all proofs). FINAL VERSION: 22 December 2026, 06:25 PT; since the first version only wording, Section 7.3 and Section 9 were changed, no proof.
- |·| is Lebesgue measure. Logarithms are natural. Constants C, C_0, C_1, C_2 are absolute.

## 1. Verdicts

| Claim | Verdict | Uses |
|---|---|---|
| 0 (closure) | VALID, own complete proof (for every θ > 0) | nothing |
| 1 (growth) | VALID, own complete proof, even with 1 + θ/2 in place of 1 + θ/16 | (F1), (F2) |
| 2 (reduction) | VALID, own complete proof, with the stated constants | Claims 0, 1, (F3) |
| 3 (dense form) | VALID, own complete proof, with A_R = (3/ε)A′_R | Claim 0 |

No statement needs a correction. (F1)–(F3) are used as given; their proofs were not reconstructed.

## 2. Conventions

𝕋 is oriented. [u,v] is the closed arc from u to v in the positive direction, (u,v) the open one. An arc-set F ≠ 𝕋 is a disjoint union of closed arcs c_1,…,c_k of positive length, k ≥ 1, in cyclic order. Its complement is the disjoint union of k open arcs, the gaps g_i between c_i and c_{i+1} (indices modulo k). For k = 1 there is one gap, and both of its neighbours are c_1.

Let g be a θ-thin gap of F. *Filling* g means passing to F ∪ ḡ. If k = 1, the result is 𝕋. If k ≥ 2, it is an arc-set with k−1 components, and its gaps are the other gaps of F, unchanged. In all cases

(2.1) |g| ≤ 2θ|F| for a θ-thin gap g of F:

for k ≥ 2 the neighbours are two different components, so ℓ_c + ℓ_{c′} ≤ |F|; for k = 1 the condition is |g| ≤ 2θℓ_c = 2θ|F|.

An arc-set is called *stable* (for a given θ) if it is 𝕋 or θ-thick.

## 3. Claim 0

**Lemma 3.1.** Let θ > 0, let K ≠ 𝕋 be an arc-set, g a θ-thin gap of K, and H ⊃ K a stable arc-set. Then ḡ ⊂ H.

*Proof.* Let H ≠ 𝕋. Let c, c′ be the neighbours of g, and g = (u,v) with u ∈ c, v ∈ c′. Suppose that ḡ ⊄ H. As u, v ∈ K ⊂ H, some point of g is not in H.

Let h be a gap of H that meets g. It is connected and disjoint from H ⊃ K, so it lies in one component of 𝕋∖K, and this is g. So the gaps of H that meet g are contained in g. Let h_1,…,h_p, p ≥ 1, be these gaps in the order from u to v. All other points of g belong to H.

The arc from u to the start of h_1 is connected, contained in H, and contains u ∈ c. So it lies in the component C of H that contains c, and C is the left neighbour of h_1. In the same way the component C′ of H that contains c′ is the right neighbour of h_p. For 1 ≤ i < p the closed arc d_i between h_i and h_{i+1} is contained in H and has a gap on each side; so it is a component of H, the right neighbour of h_i and the left neighbour of h_{i+1}. (It has positive length, since H has no isolated points.)

H has no θ-thin gap. Summing |h_i| > θ(length of the left neighbour + length of the right neighbour) over i = 1,…,p gives

(3.1) |g| ≥ Σ_i|h_i| > θ(ℓ_C + 2Σ_{i<p}ℓ_{d_i} + ℓ_{C′}) ≥ θ(ℓ_C + ℓ_{C′}).

If c ≠ c′, then c ⊂ C and c′ ⊂ C′ give ℓ_C ≥ ℓ_c and ℓ_{C′} ≥ ℓ_{c′}; this is also true if C = C′. So |g| > θ(ℓ_c + ℓ_{c′}), which contradicts the thinness of g. If c = c′ (K has one component), then C = C′ ⊃ c and |g| > 2θℓ_c, again a contradiction. ∎

(If H has one component, then p = 1 and the condition for h_1 reads |h_1| > 2θℓ_C; this is (3.1) with C = C′.)

**Proof of Claim 0.** *(a) The procedure stops.* Let F ≠ 𝕋 have k gaps and let 𝒯 be the set of its θ-thin gaps. If 𝒯 contains all gaps, then F ∪ ⋃_{g∈𝒯}ḡ = 𝕋. Otherwise this set is an arc-set whose gaps are the gaps of F that are not in 𝒯, unchanged. So each round with 𝒯 ≠ ∅ gives 𝕋 or lowers the number of gaps, and the procedure stops after at most k rounds. The result contains F, so it is non-empty, and it is 𝕋 or has no θ-thin gap. So cl_θ(F) is well defined and stable.

*(b) cl_θ(F) is the smallest stable arc-set that contains F.* Let H ⊃ F be stable. If K is a set that occurs in the procedure for F, K ≠ 𝕋 and K ⊂ H, then by Lemma 3.1 the closures of all θ-thin gaps of K lie in H, so the next set of the procedure lies in H too. Hence cl_θ(F) ⊂ H.

*(c) Monotonicity.* If F ⊂ F′, then cl_θ(F′) is stable and contains F. By (b), cl_θ(F) ⊂ cl_θ(F′).

*(d) Filling one gap at a time.* Let F = K_0 ⊂ K_1 ⊂ … ⊂ K_m with K_{i+1} = K_i ∪ ḡ_i, g_i a θ-thin gap of K_i, where K_m is 𝕋 or has no θ-thin gap. (Every such process ends, since each step lowers the number of gaps by one or gives 𝕋.) K_m is stable and contains F, so cl_θ(F) ⊂ K_m by (b). Conversely K_0 ⊂ cl_θ(F), and if K_i ⊂ cl_θ(F), then ḡ_i ⊂ cl_θ(F) by Lemma 3.1 with K = K_i, H = cl_θ(F). So K_m ⊂ cl_θ(F). ∎

*A consequence used in Section 6.* (3.2) If F ⊂ K ⊂ cl_θ(F) are arc-sets, then cl_θ(K) = cl_θ(F). Indeed cl_θ(F) ⊂ cl_θ(K) by (c). By (c) again cl_θ(K) ⊂ cl_θ(cl_θ(F)), and this is cl_θ(F), because cl_θ(F) is stable.

## 4. Claim 1

Let G be θ-thick with the components c of length ℓ_c. Put M = |G| and u = R/M. As R ≥ 1 ≥ M, we have u ≥ 1.

**4.1. The scale t.** For τ > 0 let m(τ) = Σ_{ℓ_c≥τ}ℓ_c, the measure of the components of length at least τ. Let t be the largest of the numbers ℓ_c with m(ℓ_c) ≥ M/2; the smallest ℓ_c has this property, because m = M there. So m(t) ≥ M/2, and also

(4.1) Σ_{ℓ_c≤t}ℓ_c ≥ M/2.

Otherwise Σ_{ℓ_c>t}ℓ_c > M/2. Then there are components longer than t, and the smallest length t′ > t satisfies m(t′) = Σ_{ℓ_c>t}ℓ_c > M/2, which contradicts the choice of t. Put δ = t/8, so 0 < δ < 1/8.

**4.2. The set G₁.** For a component c = [a,b] with ℓ_c ≤ t put e_c = θℓ_c/2 and c* = [a − e_c, b + e_c]. For a component with ℓ_c > t put c* = c. Let G₁ be the union of all c*.

Let g be a gap of G with the neighbours c, c′. The two parts of G₁∖G in g have together length at most θ(ℓ_c + ℓ_{c′})/2 < |g|/2, because G is θ-thick. (For one component the two parts at the two ends of c have together length at most θℓ_c < |g|/2.) So the arcs c* are pairwise disjoint and do not fill any gap. G₁ is an arc-set, G₁ ≠ 𝕋, G₁ ⊃ G, it depends only on G and θ, and by (4.1)

|G₁| = M + Σ_{ℓ_c≤t}θℓ_c ≥ (1 + θ/2)M ≥ (1 + θ/16)|G|.

**4.3. Arcs for (F2).** Let c = [a,b], ℓ_c ≤ t = 8δ. As θ ≤ 1/16, e_c ≤ 4θδ ≤ δ/4. Put m_c = min(ℓ_c, δ − e_c). Then m_c ≥ e_c: if m_c = ℓ_c, because e_c = θℓ_c/2 < ℓ_c; if m_c = δ − e_c, because this is at least 3δ/4. Let

J_c^− = [a − e_c, a + m_c], J_c^+ = [b − m_c, b + e_c].

These are arcs of length m_c + e_c ≤ δ. Their parts [a, a+m_c] and [b−m_c, b] lie in c ⊂ G, so |J_c^± ∩ G| ≥ m_c ≥ ½|J_c^±|. Both arcs lie in c*, and the sets c* are pairwise disjoint; so no point lies in more than two of all these arcs. Together the arcs cover G₁∖G.

**4.4. The approximate linear dependence.** Let G′ = {x ∈ 𝕋: x + [0,4δ] ⊂ G}. This is a closed set. If c = [a,b] has ℓ_c ≥ t = 8δ, then [a, b − 4δ] ⊂ G′. Hence

(4.2) |G′| ≥ Σ_{ℓ_c≥t}(ℓ_c − 4δ) ≥ ½Σ_{ℓ_c≥t}ℓ_c ≥ M/4.

Let 1 ≤ R(Λ) ≤ R and let f ∈ L²_Λ, f ≠ 0; choose a representative that is finite at every point. Let V be the subspace of (F1) for E′ = G′. By (4.2), dim V ≤ 4R/|G′| ≤ 16u. Put n = ⌈16u⌉ ≥ 16; so dim V ≤ n.

Let s_0,…,s_n ∈ [0,4δ]. The functions f(·+s_k) belong to L²_Λ. The linear map ℂ^{n+1} → V that sends a to the orthogonal projection of Σ_ka_kf(·+s_k) to V has a kernel of dimension at least n + 1 − dim V ≥ 1. Let a be a unit vector in the kernel and h = Σ_ka_kf(·+s_k). Then h ∈ L²_Λ is orthogonal to V. By (F1) and the Cauchy–Schwarz inequality |h(x)|² ≤ Σ_k|f(x+s_k)|²,

‖h‖² ≤ (2/|G′|)∫_{G′}|h|² ≤ (2/|G′|)Σ_{k=0}^n∫_{G′}|f(x+s_k)|²dx ≤ (2(n+1)/|G′|)∫_G|f|² ≤ κ², κ² := (8(n+1)/M)∫_G|f|².

In the third inequality G′ + s_k ⊂ G was used.

**4.5. Conclusion.** The number κ does not depend on s_0,…,s_n. So (F2) applies with F = G, this n, κ and δ, and with the arcs J_c^±, ℓ_c ≤ t. We may assume C_0 ≥ 1. So

∫_{G₁∖G}|f|² ≤ C_0^n(1 + 8(n+1)/M)∫_G|f|².

Here n ≤ 17u, n + 1 ≤ 18u and 1/M ≤ R/M = u. So the constant is at most 145u²C_0^{17u}, and

∫_{G₁}|f|² ≤ (1 + 145u²C_0^{17u})∫_G|f|² ≤ exp(C_1u)∫_G|f|², C_1 = 6 + 17 log C_0,

because 146u² ≤ e^{6u} for u ≥ 1. For f = 0 there is nothing to prove. ∎

*Where the scale t is used.* Half of the measure of G is in components of length at least t = 8δ. This makes |G′| ≥ |G|/4, so that dim V is at most a constant times R/|G|. The other half is in components of length at most t. These are lengthened by a fixed fraction of their length, and the added pieces are shorter than δ/4, so that arcs of length at most δ reach them. The constant C_1 does not depend on θ.

## 5. Claim 2

*(i) ⟹ (ii).* |F| > 0, so ∫_{cl_θ(F)}|f|² ≤ ∫_𝕋|f|² ≤ C(F,Λ)∫_F|f|² ≤ exp(B_R|F|^{−β})∫_F|f|². So A_R = B_R.

*(ii) ⟹ (i).* First, A_R ≥ 0: Λ is not empty (R(Λ) ≥ 1), and (ii) for the function e^{2πiλx}, λ ∈ Λ, gives |F| ≤ |cl_θ(F)| ≤ exp(A_R|F|^{−β})|F|. We may assume C_1 ≥ 1 and put C_2 = 17C_1, B_R = (C_2/θ)(A_R + R). So B_R ≥ 1.

Let 1 ≤ R(Λ) ≤ R and |E| = μ > 0. If μ = 1, then C(E,Λ) = 1. Let μ < 1. By (F3) the trigonometric polynomials in L²_Λ are dense in L²_Λ. As both sides of the inequality are continuous in L², it is enough to prove

(5.1) ∫_𝕋|f|² ≤ exp(B_Rμ^{−β})∫_E|f|²

for trigonometric polynomials f ∈ L²_Λ, f ≠ 0.

*Case 1: |f|² is constant.* Then ∫_𝕋|f|² = μ^{−1}∫_E|f|² ≤ exp(μ^{−1})∫_E|f|² ≤ exp(μ^{−β})∫_E|f|², and (5.1) follows.

*Case 2: |f|² is not constant.* Let F be the sublevel set of (F3) with |F| = μ. Up to finitely many points it is an arc-set H_0, H_0 ≠ 𝕋, and ∫_{H_0}|f|² = ∫_F|f|² ≤ ∫_E|f|². Put

G_k = cl_θ(H_k), and, as long as G_k ≠ 𝕋, H_{k+1} = the set G₁ of Claim 1 for G = G_k.

By Claim 0, G_k is θ-thick if it is not 𝕋, so H_{k+1} is defined. We have H_k ⊂ G_k ⊂ H_{k+1} and |H_{k+1}| ≥ (1+θ/16)|G_k| ≥ (1+θ/16)|H_k|. With q = (1+θ/16)^{−1}

(5.2) |G_k| ≥ |H_k| ≥ q^{−k}μ.

All measures are at most 1. So there is a first index m with G_m = 𝕋. Apply (ii) to the arc-sets H_0,…,H_m and Claim 1 to G_0,…,G_{m−1}:

∫_𝕋|f|² = ∫_{G_m}|f|² ≤ exp(A_RΣ_{k=0}^m|H_k|^{−β} + C_1RΣ_{k=0}^{m−1}|G_k|^{−1})∫_{H_0}|f|².

As β ≥ 1, (5.2) gives |H_k|^{−β} ≤ q^{kβ}μ^{−β} ≤ q^kμ^{−β} and |G_k|^{−1} ≤ q^kμ^{−1} ≤ q^kμ^{−β}. Moreover Σ_{k≥0}q^k = 1/(1−q) = 1 + 16/θ ≤ 17/θ. So the exponent is at most (17/θ)(A_R + C_1R)μ^{−β} ≤ (C_2/θ)(A_R + R)μ^{−β} = B_Rμ^{−β}. As ∫_{H_0}|f|² ≤ ∫_E|f|², this is (5.1). ∎

*Remarks.* 1. β ≥ 1 is used only for |G_k|^{−1} ≤ |G_k|^{−β}, the cost of Claim 1. If (ii) holds with some β ∈ (0,1), the same proof gives log C(E,Λ) ≤ (C_2/θ)(A_R + R)/|E|, so (i) with the exponent 1. 2. If (i) holds with the exponent β, then (ii) holds with the exponent β for every θ ∈ (0,1/16]; so for a given β ≥ 1 the truth of (ii) does not depend on θ.

## 6. Claim 3

*(ii) ⟹ dense form.* H ⊂ cl_θ(F), so ∫_H|f|² ≤ exp(A_R|F|^{−β})∫_F|f|², and A′_R = A_R.

*Dense form ⟹ (ii).* A′_R ≥ 0, as one sees with H = F and f = e^{2πiλx}. For F = 𝕋 there is nothing to prove. Let F ≠ 𝕋 be an arc-set and T = cl_θ(F). By Claim 0, T is reached from F by filling θ-thin gaps one at a time:

F = K_0 ⊂ K_1 ⊂ … ⊂ K_N = T, K_{i+1} = K_i ∪ ḡ_i, and by (2.1) |K_{i+1}∖K_i| = |g_i| ≤ 2θ|K_i| ≤ (ε/4)|K_i|.

If N = 0, there is nothing to prove. Otherwise define 0 = i_0 < i_1 < … < i_m = N as follows: if i_j < N, let i_{j+1} be the smallest i > i_j with |K_i∖K_{i_j}| ≥ (ε/2)|K_{i_j}| if there is such an i, and N otherwise. Put H_j = K_{i_j}; so H_0 = F and H_m = T.

*Increments.* Let i = i_{j+1} − 1. By the choice of i_{j+1}, |K_i∖H_j| < (ε/2)|H_j| (for i = i_j this set is empty). So

|H_{j+1}∖H_j| < (ε/2)|H_j| + (ε/4)|K_i| ≤ (ε/2)|H_j| + (ε/4)(1 + ε/2)|H_j| ≤ (7/8)ε|H_j| ≤ ε|H_j|, as ε ≤ 1.

*Growth.* If j + 1 < m, then i_{j+1} < N was chosen by the inequality, so |H_{j+1}| ≥ (1+ε/2)|H_j|. Hence |H_j| ≥ (1+ε/2)^j|F| for 0 ≤ j ≤ m − 1.

*Conclusion.* H_j and H_{j+1} are arc-sets, H_j ⊂ H_{j+1} ⊂ T = cl_θ(H_j) by (3.2). So the dense form applies to each pair (H_j, H_{j+1}), and

∫_T|f|² ≤ exp(A′_RΣ_{j=0}^{m−1}|H_j|^{−β})∫_F|f|², Σ_{j=0}^{m−1}|H_j|^{−β} ≤ |F|^{−β}Σ_{j≥0}(1+ε/2)^{−j} = (1 + 2/ε)|F|^{−β} ≤ (3/ε)|F|^{−β},

since β ≥ 1, |H_j| ≥ |F| and ε ≤ 1. So (ii) holds with A_R = (3/ε)A′_R. ∎

The condition θ ≤ ε/8 is used only for |g_i| ≤ (ε/4)|K_i|: every single step has to be small compared with the current set.

## 7. Remarks and special cases

1. *One arc.* If F is an arc of length ℓ, then cl_θ(F) = F for ℓ < 1/(1+2θ), and cl_θ(F) = 𝕋 otherwise. So (ii) contains the estimate for all large arcs.
2. *Room for Claim 1.* A θ-thick set satisfies |G| < 1/(1+2θ): sum |g| > θ(ℓ_c+ℓ_{c′}) over all gaps; every component is counted twice. So 1 + θ/2 leaves room. Without thickness Claim 1 is false: if 𝕋∖G consists of short gaps with total length less than θ/17, then (1+θ/16)|G| > 1.
3. *Closure of many scales.* The closure can be much larger than F: split an interval of length less than 1/(1+2θ) by a gap in the middle of relative length θ/(1+θ), do the same with the two halves, and so on. After d steps the set has the measure (1+θ)^{−d} times the length of the interval, but its closure is the whole interval, because the gaps of the last step are θ-thin, and filling them gives the set of step d−1. So (ii) is not a statement about small changes of F; Claim 3 splits the passage to the closure into steps that change the measure at most by the factor 1 + ε, at the price of a factor 3/ε in the constant.

## 8. Tests

Programs and outputs in `code_blind_A/`; no proof uses them.
- `check_closure.py`: exact arithmetic with end points on a grid. For θ from 1/100 to 1: 15000 random arc-sets; the closure is the same for simultaneous and for random single fillings, and it is monotone. For all arc-sets of a grid with 12 cells and θ = 1/16, 1/4, 1/2, cl_θ(F) is the smallest stable arc-set that contains F ("closed" in the output means stable). For θ ≤ ε/8 the chain of Section 6 satisfies all its inequalities.
- `check_growth.py`: 9000 random θ-thick sets with 1 to 200 components and lengths over five orders of magnitude: the set G₁, the arcs J_c^± and |G′| ≥ |G|/4 satisfy all conditions of Section 4. The iteration of Section 5 reached 𝕋 in all 600 runs. Chains for Cantor-type sets with 4096 components. For the lacunary set {3^k: k < 13}, where R(Λ) = 1, and 60 thick sets G with |G| ≥ 0.05, the logarithm of the best constant in ∫_{G₁}|f|² ≤ C∫_G|f|² was at most 0.17/|G|.

## 9. Literature (searched after the first version was saved)

Seven arXiv queries and three web searches, 06:23–06:25 PT. No result showed text from this repository.
- *Origin of the method.* F. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66 (St. Petersburg Math. J. 5 (1994), 663–717): the quantitative Zygmund theorem (Theorem 3.6 in the numbering quoted by Kovrizhkin). The proof extends the estimate step by step to larger sets, with an estimate for functions orthogonal to a finite-dimensional space (as in (F1)) and local estimates for approximate solutions of linear recurrences (as in (F2)). I know this proof only through the next reference.
- O. Kovrizhkin, *A version of the uncertainty principle for functions with lacunary Fourier transforms*, J. Math. Anal. Appl. 288 (2003), 606–633, Lemma 1 (proof read), after his PhD thesis of 2000. One step adds a set δE to E with |δE| ≥ |E|/(4n), where n is of the order N/|E| and N is the constant of lacunarity; so the relative gain of one step is of the order |E|/N, and about N/|E| steps are needed.
- *Comparison.* Claim 1 has a relative gain θ/2 that does not depend on E and R, but only for sets without θ-thin gaps. This is the point of the reduction: the θ-closure deals with the thin gaps, and between two closures the set grows by a fixed factor, so that the costs of the steps form a geometric series.
- *Not found:* the θ-closure, Claims 0–3. A paper of 2026 on the Logvinenko–Sereda theorem for lacunary spectra (M. Saucedo, S. Tikhonov, arXiv:2603.21950) has no quantitative dependence on |E|.
- *Verdict.* New in this form as far as I can tell. Given (F1)–(F3), the claims are elementary; they reduce the problem to the passage from a set to its θ-closure and do not prove a new bound for C(E,Λ).
