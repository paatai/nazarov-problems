Curated by Paata Ivanisvili

# u-large-bang (N139: is U(𝕋) large for every real Bessel system with ∫|ψ_j| ≥ β?) — hostile audit A

**Object:** `constructor_A.md`, md5 b84c93bce3a3559f533b77277f118119 (unchanged during the audit), and `code_A/` (rerun: same conclusions). **Audit:** 2026-12-21, 15:28–16:00 PT.
**Read:** `targets/ROLES.md`, the N139 sheet, the older target `u-large-bessel`; [N97] in the author's English text (Parts 1–3, 5); [Ki95] (scan, §§1–2, Theorems 1 and 4); [Ki88] (scan, Introduction, Part I §1.1, Part II §§1–2.1). **Not opened:** `blind_statements_A.md` and anything of the blind reconstruction. No git write command was used. "§", "Lemma", "Remark" without a label refer to the audited file.

## 1. Verdict

**The theorems are correct. I found no gap in Theorem A, Lemma 3.1, Corollaries B and C, Examples E1–E3, Lemma 6.1 and Proposition 6.2.** Every inequality, the order of the constants and every cited theorem were checked. What needs repair is what the report says *around* the theorems: Remark 3.3 has a hypothesis that is false as stated (F1), and the examples E1 and E3 do not show what they are said to show, because for fast growing frequencies they are contained in Kislyakov's paper of 1988 (F2). Both fixes are minor and are given in full.

| Statement | Verdict | Remark |
|---|---|---|
| §1: (K), (R) and the two facts labelled (F1), (F2) there | **VALID** | [Ki95, Theorem 4] says exactly what is quoted, with the two-sided norm |
| Theorem A | **VALID** | §3 below; the parameter n is redundant (F3); a shorter proof is S1 |
| Lemma 3.1 | **VALID** | |
| Corollary B | **VALID** | for real F the growth of the constant with n is unavoidable (F1) |
| Remark 3.2 | **VALID** | |
| Remark 3.3 | **VALID WITH FIXES** | F1: the condition (B) is missing; without it the assumption of the remark is false and the remark is empty |
| Corollary C | **VALID** | |
| E1, E2, E3 | **VALID** | as mathematics; for the comparison with known results see F2 |
| §5 (S*F ∈ L^p) | **VALID** | known, as the report says |
| Lemma 6.1, (6.1), Proposition 6.2 | **VALID** (conditional on (ND_U)) | (ND_U) was neither proved nor refuted; nothing else depends on it |
| Proposed sheet text §10 | needs F1, F2, F4, F5 | replacement: `code_audit_A/n139_text.tex` |

**Novelty (details in §5).** Theorem A, Corollary B: NEW AS FAR AS WE CAN TELL in the stated generality; a special case of Corollary B is KNOWN ([Ki88], F2). Corollary C: PARTLY KNOWN (orthonormal systems: [Ki88]). E1, E3 with fast growing frequencies: KNOWN. §5: KNOWN. The size of the step should be stated soberly: it is the classical scheme with one additional elementary observation (S1).

**Does it answer the question?** The source asks whether U(𝕋) is large for *every* system with ‖Σa_jψ_j‖_2 ≤ (Σa_j²)^{1/2} and ∫|ψ_j|dμ ≥ β > 0 ([N97, Part 5]). The report answers it for a subclass and says so. N139 stays open; the correct label is "partial".

## 2. Fixes

| # | Grade | Where | What |
|---|---|---|---|
| F1 | must (accuracy) | header, Remark 3.3, §7, §10 | "A constant independent of n in Corollary B" is impossible as Corollary B is stated: it does not assume (B), F is real, and then C(β,n,K) ≥ (2/π)√n. The condition (B) has to be added in Remark 3.3 |
| F2 | must (credit) | E1, E3, §8, §10 | For lacunary blocks whose functions have a common large Fourier coefficient the result is contained in [Ki88, Part II, Corollary of Lemma 4]. This covers E1 and E3 when N_i, Q_i grow fast. A new example E1′ is not covered |
| F3 | should (statement) | Theorem A | "with at most n elements" is redundant: (B) gives \|J_i\| ≤ M²/κ² |
| F4 | must (citation) | Corollary C, §8, §10 | place and data of [Ki88]; "appears to be contained" can be replaced by "is contained" |
| F5 | should (wording) | §7, §10 | "separated" is a technical term in [Ki88] (lacunary); say "disjoint frequency blocks". In §10 S*F is not defined, the bibliography entries are commented out, and de Leeuw–Kahane–Katznelson has no reference |

**Exact replacement text.**

**F1.** (a) Header, replace the last sentence of "Not claimed" by:
> The constant of Corollary B must grow with n, because (B) is not assumed there (Remark 3.3(a)). If (B) is added to the hypotheses, then a constant independent of n, even for one block, is the same as a solution of N139 for all finite systems with a bound C(β) (Remark 3.3(b)); this is exactly the open part.

(b) Replace Remark 3.3 by:
> 3.3. *Dependence on n.* (a) For β ≤ 2√2/π and K ≥ 2 the constant of Corollary B is at least (2/π)√n. Take ψ_j = √2cos(Nθ − πj/n), 1 ≤ j ≤ n (one block {±N}, ∫|ψ_j| = 2√2/π), and a_j = n^{−1/2}. For real F, (F,ψ_j) = √2|F̂(N)|cos(πj/n + φ), φ = arg F̂(N). For some j the cosine is at most sin(π/(2n)) ≤ π/(2n) in modulus, so |(F,ψ_j)| ≥ n^{−1/2} for all j forces ‖F‖_2 ≥ √2|F̂(N)| ≥ (2/π)√n (compare [N97, Part 2, Remark 1]). The best constant in the Bessel inequality for this system is (n/2)^{1/2} (n ≥ 2), so it is no obstruction to N139. (For complex F it is none either: F = √2z^N is a solution.)
> (b) *Suppose that, with (B) added to its hypotheses, Corollary B holds for K = 1 and the single block Λ = [−D,D] with a constant C(β) independent of n and D. Then every finite real system with (B) and ∫|ψ_j| ≥ β has, for all a_j ≥ 0 with Σa_j² ≤ 1, a solution F with ‖F‖_U ≤ C(β/2).* Proof. For large D the functions σ_j = S_{−D,D}ψ_j are real, satisfy (B) (S_{−D,D} is an orthogonal projection) and ∫|σ_j| ≥ β/2. If F solves the problem for {σ_j}, then S_{−D,D}F solves it for {ψ_j}, because (S_{−D,D}F,ψ_j) = (F,σ_j), and ‖S_{−D,D}F‖_U ≤ ‖F‖_U. ∎ So under (B) one block, uniformly in n, is the whole of N139 for finite systems. The content of Corollary B is the simultaneous treatment of infinitely many blocks with bounded multiplicity.

(The proof in the report, with modulations, is correct once (B) is added, but the modulation is unnecessary: all trigonometric polynomials of degree ≤ D already lie in one block.)

(c) §7, replace "(by Remark 3.3 this is the whole of N139 already for one block)" by "(under (B) this is the whole of N139 for finite systems, already for one block; Remark 3.3(b))".

**F2.** (a) Add after E3 and in place of its last sentence ("So Corollary B reaches …"):
> **Remark 4.1 (relation to Kislyakov's massive sets).** Let the blocks be Λ_i = ±[α_i,β_i] with α_{i+1} ≥ Bβ_i for some B > 1, and suppose that for every i there is m_i ∈ [α_i,β_i] with |ψ̂_j(m_i)| ≥ κ for all j ∈ J_i. Then U(𝕋) is large with respect to {ψ_j} by [Ki88, Part II, Corollary of Lemma 4], without any restriction on |J_i|. Indeed, up to finitely many frequencies, E = ℤ_+∖⋃_i([α_i,β_i]∖{m_i}) has 1_E in the class 𝒜_1 of [Ki88, Part I, §1.1] (intervals [α_i−1,β_i+1], points c_i = m_i, and at most two removed intervals [α_i,m_i−1], [m_i+1,β_i] in each of them), so E is massive for U_A (adding or removing finitely many frequencies does not affect this). There is therefore g ∈ U with ĝ = 0 outside E, |ĝ(m_i)| ≥ κ^{−1}max_{j∈J_i}a_j and ‖g‖_U ≤ C/κ, and (g,ψ_j) = ĝ(m_i)ψ̂_j(−m_i). This applies to E1 (m_i = N_i, |ψ̂(N_i)| ≥ 1/(2√5)) and to E3 (block ±[Q_i−M_i,P_i], m_i = P_i, ψ̂_{i,±}(P_i) = 1/2) whenever N_i, respectively Q_i, grow fast enough. Corollary B needs neither lacunary blocks nor a large Fourier coefficient; see E1′.
>
> **E1′ (Corollary B, n = 1, K = 2; unbounded in every L^p, p > 2, Fourier coefficients tending to 0).** For i ≥ 1 let M = 2^i, N = 2^{i+1}, L = 2^{i−1}. Let R(z) = Σ_{m=0}^{M−1}r_mz^m, r_m = ±1, be the Rudin–Shapiro polynomial, |R| ≤ (2M)^{1/2} on 𝕋. Put u_i = (2/M)^{1/2}Re(z^NR(z)), w_i = F_L(θ)cos((N+L)θ)/ν_i with ν_i = ‖F_Lcos((N+L)·)‖_2, and ψ_i = (4u_i + w_i)/5. The spectra lie in the pairwise disjoint blocks ±[2^{i+1},3·2^i]. We have ‖u_i‖_2 = 1 and |u_i| ≤ 2, so ‖u_i‖_1 ≥ 1/2. Since F_L² has degree 2L < 2(N+L), ν_i² = ½‖F_L‖_2² ≥ ½(1 + L/3) ≥ 2/3, so ‖w_i‖_1 ≤ 1/ν_i ≤ (3/2)^{1/2}. Hence ‖ψ_i‖_2 ≤ 1 and ∫|ψ_i|dμ ≥ (2 − (3/2)^{1/2})/5 > 1/7. All Fourier coefficients of ψ_i are at most (4(2M)^{−1/2} + (2ν_i)^{−1})/5 → 0 in modulus. For p > 2 and 1/2 = θ + (1−θ)/p, 1 = ‖w_i‖_2 ≤ ‖w_i‖_1^θ‖w_i‖_p^{1−θ} gives ‖w_i‖_p → ∞, so ‖ψ_i‖_p ≥ (‖w_i‖_p − 8)/5 → ∞. [proved]
>
> So Corollary B reaches (after normalization) orthonormal systems with ∫|ψ_j| ≥ β that are outside the L^p-bounded case and outside the case of a common large Fourier coefficient. E3 shows that it also reaches systems that are not uniformly minimal in any L^q, q < 2.

(b) §8, replace "I found nothing on U(𝕋) for spectral block systems, non-orthogonal systems with bounded biorthogonal systems, or groups of functions." by:
> [Ki88, Part II, Lemma 4 and its Corollary] also gives the case of Corollary B described in Remark 4.1. I found nothing on U(𝕋) for general functions in spectral blocks, for non-orthogonal systems with bounded biorthogonal systems, or for groups of functions with a common test function.

and in the item "Theorem A, Corollary B" insert after "NEW AS FAR AS WE CAN TELL": "(except for the case of Remark 4.1)".

**F3.** Theorem A: replace "K. There is C = C(p,M,κ,n)" and "a partition into nonempty sets with at most n elements" by: "There is C = C(p,M,κ) …", "a partition into nonempty sets", and add at the end of the statement:
> (By (B*), κ²|J_i| ≤ Σ_{j∈J_i}|(G_i,ψ_j)|² ≤ ‖G_i‖_2² ≤ M². So every J_i has at most n := ⌊M²/κ²⌋ elements; this n is used in the proof.)

**F4.** Corollary C, "Special case (known)", and §8: replace the passage on [Ki88] by:
> the L^p case is contained in Kislyakov [Ki88, Part II, Theorem 4 (p. 173) and the remark at the end of §1 (p. 176) that uniform L^s-boundedness, s > 2, suffices], applied to X = U(𝕋); his axiom A1 for U(𝕋) follows by interpolation from Vinogradov's weak type inequality ([Ki95, §2.5]).

(The remark stands after the proof of Theorem 4, not after Lemma 3.) References: "[Ki88] … Ann. Inst. Fourier (Grenoble) 38 (1988), no. 2, 147–183, DOI 10.5802/aif.1138" (checked on the title page); add "K. de Leeuw, Y. Katznelson, J.-P. Kahane, Sur les coefficients de Fourier des fonctions continues, C. R. Acad. Sci. Paris Sér. A 285 (1977), 1001–1003".

**F5.** §7: "systems with separated spectra" → "systems with disjoint frequency blocks". §10 is replaced as a whole by `code_audit_A/n139_text.tex`.

## 3. What was checked in Theorem A and Corollary B

3.1. **(K).** [Ki95, §2.5, p. 183]: norm sup{|Σ_{k≤n≤l}f̂(n)ζ^n|}; Theorem 4: for ‖F‖_∞ ≤ 1, 0 < ε ≤ 1 there is G ∈ U^∞ with |G| + |F−G| = |F|, m{F ≠ G} ≤ ε‖F‖_1, ‖G‖ ≤ const(1 + log ε^{−1}). This is the quoted form. With ε = δ²/4, ‖F−G‖_2² ≤ m{F ≠ G} ≤ δ²/4. The Poisson means have absolutely convergent Fourier series and do not increase the norm, so they lie in U. 1 + log(4/δ²) ≤ (4 + 1/log 2)log(1/δ) for δ < 1/2. Taking real parts is harmless. The same form is quoted in [N97, Part 3]. It also follows from the 1979 theorem (g ∈ U, m{f ≠ g} ≤ Cε, ‖g‖_U ≤ C log(1/ε)) with ε = cδ³, so nothing depends on the 1995 paper alone.

3.2. **Step 0 for infinite index sets.** E‖f^{N'} − f^N‖_2² ≤ M²ΣT_i² over the tail, so the series converges in L²(𝕋×Ω). Along a subsequence with summable errors f^{N_l}(·,ω) → f(·,ω) in L²(𝕋) for a.e. ω, and (f^{N_l}(·,ω),ψ_j) is eventually t_iγ_j or 0. Countably many j: one null set. The p-th moment follows from Fatou. Minkowski in L^{p/2} needs p ≥ 2, the step from the fourth moment needs p ≤ 4; both hold.

3.3. **Step 1.** p − 2η = 2, so ‖f − f_λ‖_2² ≤ (bλ)^{−2η}(K_0b)^p = K_0^pb²λ^{−2η}. δ = λ^{−p/2} < 1/2 for λ ≥ 2. Correct.

3.4. **Step 2, bad amplitudes.** F_k is fixed before the t_i are drawn. For i ∈ I_k we have B_i > 0, so t_i has a density. One function G_i serves the whole group with the same target B_i, so the bad set of t_i is a union of at most n intervals of length ≤ 2B_i/κ, and P ≤ n/(κτ) = 1/4. Only linearity of expectation is used for the sum, also for infinite I_k. Markov: P(bad mass > b_k²/2) ≤ 1/2, P(‖f‖_p^p too large) ≤ 1/4, so an ω outside the null set exists. 4^{1/p} ≤ 2 gives K_0.

3.5. **Step 2, failures.** Groups i ∉ I_k keep their coefficients for F_k + f because (G_{i'},ψ_j) = 0. A failure after division by 1 − c_k gives |(h,ψ_j)| > c_kB_i for some j in the group. One j per group is enough, and (B*) for the *whole* system gives Σ B_i² ≤ c_k^{−2}‖h‖_2² ≤ b_k²/4, since ‖h‖_2 ≤ A_0τb_kλ_k^{−η} = c_kb_k/2. Total ≤ ¾b_k² = b_{k+1}².

3.6. **Order of the constants, convergence.** p, M, κ, n → η, K_0, A_0, τ → Λ → λ_k, c_k, s_k. c_0 = 1/2. c_k ~ 2^{−ηνk/2} and s_k ~ k2^{−νk/2} are summable; −log(1−c) ≤ 2c on [0,½]; ‖F_k‖_U ≤ PS by induction. Convergence is absolute in the Banach space U, so F ∈ U and not only F ∈ U^∞. There is no passage from finite to countable systems: the proof treats countable systems directly, so the known difficulty of that passage (N142) does not arise. For every i, i ∈ I_k only while b_k ≥ B_i, and the coefficients converge because |(F−F_k,ψ_j)| ≤ ‖F−F_k‖_∞.

3.7. **Block projections.** Re F⁴ = u⁴ − 6u²ũ² + ũ⁴ and ∫F⁴ = 0 give ‖ũ‖_4 ≤ √6‖u‖_4; the constant for S_{[0,∞)} on real functions is 2 + √6 < 5. A union of at most K intervals is a disjoint union of at most K intervals. All correct.

3.8. **Corollary B.** The pairing is Σ_mF̂(m)ψ̂(−m), so Λ_i = −Λ_i is needed exactly where it is used: G_i is real, functions of different blocks are orthogonal, (S_{Λ_i}h,ψ_j) = (h,ψ_j) in the block and = 0 outside. ψ_j ≠ 0 because of β > 0, so the block of ψ_j is unique. The Bessel constant after division by √n is 1. Lemma 3.1: R_l does not depend on u_l; union bound 1/2.

3.9. **Corollary C.** The functional has norm ≤ 1/ρ on the closed span (the lower bound passes to limits); Hahn–Banach in the real space L^q; groups of one element. Correct.

3.10. **E3.** ‖F_M‖_2² = 1 + M(2M+1)/(3(M+1)) was verified exactly for M < 200; ν_i² ≥ 11/2 for M ≥ 30; 2/π − 11^{−1/2} = 0.33511 > 1/3; Gram matrix of 12 consecutive blocks = I up to 5·10^{−14}; ‖ψ_{i,+} − ψ_{i,−}‖_q ≤ √2ν_i^{−θ} → 0. So the system is not uniformly minimal in any L^q, q < 2. E3 is right.

Numerics: `code_audit_A/check_audit.py` (independent; norms in E3 and E1′, the lower bound (2/π)√n, S1, a coefficient model of the shorter iteration). Evidence only.

## 4. Simplifications and additions (proved here; optional)

**S1. Theorem A without random amplitudes.** *The amplitudes can be chosen before the signs, so that no amplitude is bad.* Let b_k = 2^{−k}, λ_k = Λ2^{k/2}, c_k = 2A_0τλ_k^{−η}, s_k = 2C_Kτb_kλ_k log λ_k, with K_0, A_0, τ, Λ as in the report; then c_k = ½2^{−ηk/2}. Let F_k be given with Σ_{i∈I_k}B_i² ≤ b_k², and put x_j = (F_k,ψ_j).
For i ∈ I_k, j ∈ J_i and s ≥ 0 we have min_±|x_j ± sγ_j| = ||x_j| − s|γ_j||. So the set of s ≥ 0 where this is < B_i is an interval of length ≤ 2B_i/κ. At most n such intervals cannot cover [0,τB_i], because τB_i = 4nB_i/κ. Choose s_i ∈ [0,τB_i] outside all of them. Let f = Σ_{i∈I_k}ε_is_iG_i with independent random signs. Step 0 applies with t_i = ε_is_i (only the independence and symmetry of the signs is used), so for some signs ‖f‖_p ≤ 3^{1/4}Mτb_k ≤ K_0τb_k, together with the coefficient identities. Then |(F_k+f,ψ_j)| ≥ B_i for *all* i and j ∈ J_i. Step 1 gives f = g + h with ‖g‖_U ≤ s_k, ‖h‖_2 ≤ ½c_kb_k. Put F_{k+1} = (F_k+g)/(1−c_k). As in 3.5, Σ_{i∈I_{k+1}}B_i² ≤ c_k^{−2}‖h‖_2² ≤ b_k²/4 = b_{k+1}². The series Σc_k and Σs_k converge, and Step 3 is unchanged. ∎
So the only new point compared with the classical scheme is that one number s_i repairs a whole group. The sheet text uses this version.

**S2. The finite problem.** (a) *A positive answer to N139 for all countable systems implies a bound C(β) for all finite systems* (so the one-block problem of Remark 3.3(b) is a necessary part of N139). Suppose there were finite systems {ψ^k_j}_j with (B) and ∫|ψ^k_j| ≥ β, and a^k_j with Σ_j(a^k_j)² ≤ 1, all of whose solutions have norm ≥ 8^k. By the projection argument of Remark 3.3(b) we may take ψ^k_j of degree ≤ D_k, with β/2 in place of β. Choose N_k > D_k so large that the blocks ±[N_k−D_k,N_k+D_k] are disjoint and ψ''_{k,j} = √2cos(N_kθ)ψ^k_j has ∫|ψ''_{k,j}| ≥ β/3 (Fejér's lemma: the limit is ≥ (2√2/π)(β/2)). The union of these systems satisfies (B). A solution F ∈ U for the targets 2^{−k}a^k_j gives the solutions 2^k√2cos(N_kθ)F of the k-th problem, of norm ≤ 2^k√2‖F‖_U. So 8^k ≤ 2^k√2‖F‖_U for all k, a contradiction. ∎
(b) *Known bound for n functions.* The construction of [N97, Part 3] with δ_k = exp(−k^{2/γ}), γ > 2, gives F with ‖F‖_U ≤ C(β,γ) and |(F,ψ_j)| ≥ (β²/16)a_j/k(a_j), where k(a) = min{k : δ_k ≤ β²a²/32} ≤ 1 + (log(32/(β²a²)))^{γ/2}. Replace a_j by ((a_j² + 1/n)/S)^{1/2} ≥ a_j/√2, S = 1 + Σa_j² ≤ 2. These targets have square sum 1 and are ≥ (2n)^{−1/2}, so k ≤ C(β,γ)(log(n+1))^{γ/2} for all of them. Hence every system of n functions with (B) and ∫|ψ_j| ≥ β has solutions with ‖F‖_U ≤ C'(β,γ)(log(n+1))^{γ/2}. ∎

## 5. Novelty

| Result | Verdict | Basis |
|---|---|---|
| Theorem A | NEW AS FAR AS WE CAN TELL | for orthonormal {ψ_j}, G_j = ψ_j, it is [Ki88, Part II, Theorem 4 + remark p. 176]; groups and test functions G_i ≠ ψ_j were not found |
| Corollary B | NEW AS FAR AS WE CAN TELL; PARTLY KNOWN | known: lacunary blocks with a common large Fourier coefficient (Remark 4.1, from [Ki88, Part II, Corollary of Lemma 4]). Not contained in [N97]: its Proposition loses \|log a_j\|^{γ/2}, and its Part 1 needs orthonormal bounded systems. Not contained in [Ki88, Theorem 4]: that needs L^s-bounded orthonormal systems, or L¹ ~ L² on the span of the functions with prescribed coefficients, which fails for E1′ and E3 |
| Corollary C | PARTLY KNOWN | orthonormal case [Ki88]; the non-orthogonal case is a routine extension, not found in print |
| E1, E3 | KNOWN for fast growing frequencies | F2 |
| §5 | KNOWN | Nazarov's L^∞ theorem and Carleson–Hunt |
| Lemma 6.1, Proposition 6.2 | routine | Bang, Nazarov |

**Credits the sheet must give:** de Leeuw–Katznelson–Kahane 1977 (scheme of corrections), as presented in [N97, Part 1]; Kislyakov 1995 (correction theorem; the theorem with uniformly convergent series is from 1979); Kislyakov 1988 (orthonormal L^s-bounded systems, massive sets); M. Riesz and Khinchine by name. All are in the sheet text.
**Searches:** web searches on 21 December 2026 (coefficient problem and U(𝕋), Bessel, biorthogonal and minimal systems, disjoint spectra or blocks, Theorem on Massiveness, plank theorems 2020–2026, the same in Russian). All 11 works citing [N97] listed on Math-Net (among them Ball 2001, Peller 2007, Bochkarev 2021, Li–Queffélec 2018) and the lists of works citing [Ki88] (15) and [Ki95] (26 entries, with duplicates), by title, and by abstract where the title was unclear. None treats U(𝕋) and general systems. Closest: arXiv:2605.06025 (2026; exponential system, C(𝕋), spectra in ⋃[2^k−r_k,2^k+r_k]) and arXiv:2503.14133 (2025; exponential system, smoothness classes). Verreault's survey, §5.3, does not mention U(𝕋). [Ki81] was not available; it is described in [Ki88] and treats the exponential system and orthonormal systems.

## 6. Sheet text

`code_audit_A/n139_text.tex`: heading paragraph, section "Our progress" (Theorems 1 and 2, Corollary 3, dependence on n, proof in brief, what was known, what remains open), three bibliography entries, one optional change in "Previous results". It uses only macros of the sheet. Compiled in a copy of the sheet under /tmp: 4 pages, no overfull boxes, no undefined references. The parts that are not claims of the constructor are the shorter proof S1, F1, F3 and the sentence on massive sets (Remark 4.1); they are proved above. A few further sentences (from S2 and E1′) are marked OPTIONAL there.

## 7. Unfinished

Nothing. (ND_U) was not tested numerically; it is only a sufficient condition for the conditional Proposition 6.2, which is not in the sheet text.
