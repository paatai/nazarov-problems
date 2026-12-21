Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `u-large-bang`, problem N139

Monday 21 December 2026, started 15:29 PT. FIRST VERSION (complete proofs of P1–P4; literature part P5 in progress).
Read before writing: the brief `blind_statements_A.md`, `targets/ROLES.md`, `problems/N139-*/problem.tex`, and the literature quoted below. Nothing else of this
target was opened.

## 0. Verdict table

| Claim | Verdict | Where | Remarks |
|---|---|---|---|
| P1 criterion | **VALID** | §3 | complete proof; the parameter `n` is redundant: automatically \|J_i\| ≤ M²/κ², so C = C(p,M,κ) |
| P2 blocks | **VALID** | §4 | complete proof, including the general version with L^p-bounded projections; (B) is not assumed but holds up to the factor √n |
| P3 uniformly minimal | **VALID** | §5 | Hahn–Banach + P1 with n = 1; in fact P3 ⇔ P1 with n = 1 |
| P4 examples | **VALID** | §6 | explicit examples for (i), (ii), (iii) |
| P5 literature | in progress | §8 | |

## 1. Conventions, imported theorems

Real functions on 𝕋 with normalized measure μ; (F,ψ) = ∫Fψ dμ (bilinear); q = p/(p−1). S_{m,n}, ‖·‖_U, U as in the brief. For complex f, S_{m,n}(f̄) is the complex conjugate of
S_{−n,−m}f, so ‖f̄‖_U = ‖f‖_U and ‖Re f‖_U ≤ ‖f‖_U. Also ‖f‖_∞ ≤ ‖f‖_U for trigonometric polynomials f, hence on U; U is complete.

(B) is used only in its dual form

(B*)  Σ_j (h,ψ_j)² ≤ ‖h‖_2² for all real h ∈ L².

(B) ⇒ (B*): for finite J' ⊂ J put c_j = (h,ψ_j); then Σ_{J'}c_j² = (h, Σ_{J'}c_jψ_j) ≤ ‖h‖_2 (Σ_{J'}c_j²)^{1/2}. Taking one nonzero c_j in (B): ‖ψ_j‖_2 ≤ 1.

Imported:

* **(Kh) Khinchin.** For 2 ≤ p < ∞ there is K_p with (E|Σε_ix_i|^p)^{1/p} ≤ K_p(Σx_i²)^{1/2} for finitely many real x_i and independent signs ε_i.
* **(R) M. Riesz.** For 1 < p < ∞ there is c_p with ‖S_If‖_p ≤ c_p‖f‖_p for every interval I ⊂ ℤ, finite or infinite (S_I = projection on frequencies in I).
* **(CH) Carleson–Hunt, only for L².** ‖sup_{N≥0}|S_{−N,N}f| ‖_2 ≤ C‖f‖_2 for f ∈ L²(𝕋).

From (Kh) and Minkowski in L^{p/2} (p ≥ 2): for G_i ∈ L^p, real b_i, finite sums,

(1.1)  E‖Σε_ib_iG_i‖_p^p ≤ K_p^p ∫(Σb_i²G_i²)^{p/2}dμ = K_p^p‖Σb_i²G_i²‖_{p/2}^{p/2} ≤ K_p^p (Σb_i²‖G_i‖_p²)^{p/2}.

## 2. The correction step

**Lemma 1 (L² form of Kislyakov's correction theorem).** There is an absolute constant C_0 such that for every real f with ‖f‖_∞ ≤ 1 and every 0 < δ ≤ 1/2 there is a real
trigonometric polynomial g with ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C_0 log(1/δ).

This is the version quoted in the problem sheet (there with g ∈ U). A proof from (CH) is in Appendix A, so nothing depends on the exact form in the literature.

**Lemma 2 (L^p version, p > 2).** Put s = p/(p−2). There is C_p such that for every real Φ ∈ L^p and 0 < η ≤ 1/2 there is a real trigonometric polynomial H with
‖Φ − H‖_2 ≤ η‖Φ‖_p and ‖H‖_U ≤ C_p η^{−s}‖Φ‖_p.

*Proof.* Let ‖Φ‖_p = 1 and λ = (2/η)^{2/(p−2)} ≥ 1. Then ‖Φ1_{|Φ|>λ}‖_2² ≤ λ^{2−p}‖Φ‖_p^p = (η/2)². Apply Lemma 1 to f = Φ1_{|Φ|≤λ}/λ with δ = η/(2λ) ≤ 1/4 and put H = λg. Then
‖Φ1_{|Φ|≤λ} − H‖_2 ≤ η/2 and ‖H‖_U ≤ C_0λ log(2λ/η) = C_0(2/η)^{2/(p−2)}·(p/(p−2))·log(2/η) ≤ C_0 (p/(p−2)) (2/η)^{1+2/(p−2)}, and 1 + 2/(p−2) = s. ∎

## 3. P1: the criterion

**Theorem P1.** Hypotheses as in the brief. Then for all a_j ≥ 0 with Σa_j² ≤ 1 there is a real F ∈ U with ‖F‖_U ≤ C(p,M,κ,n) and |(F,ψ_j)| ≥ a_j for all j.

*Idea.* At every step the coefficients of the current function are deterministic numbers c_j. A block that is not yet good is repaired by adding ±b_iG_i, with b_i chosen so that BOTH signs are
good for ALL j ∈ J_i. The signs stay free and are used only to keep the L^p norm of the sum down to the ℓ² norm of (b_i). The L^p function is then replaced by a function in U with a small L² error, which by
(B*) damages only few blocks, where "few" is measured by Σa_j². Repeat; the damaged mass decreases superexponentially.

*Proof.* Let I be the index set of the blocks (countable), i(j) the block of j, A_i = max_{j∈J_i}a_j. Then Σ_iA_i² ≤ Σ_ja_j² ≤ 1. Let I_+ = {i : A_i > 0}. We may assume I_+ ≠ ∅. Put t_k = 1 + 2^{−k} (k ≥ 0),
L = 9n/κ, D = K_pML ≥ 1.

We construct real trigonometric polynomials H_1, H_2, …; F_k = H_1 + … + H_k, F_0 = 0;

B_k = {i ∈ I_+ : |(F_k,ψ_j)| < t_kA_i for some j ∈ J_i}, σ_k = (Σ_{i∈B_k}A_i²)^{1/2}.

So B_0 = I_+ and σ_0 ≤ 1. Suppose F_k is constructed (k ≥ 0). If B_k = ∅ put H_{k+1} = 0 [then F_{k+1} = F_k, t_{k+1} < t_k and B_{k+1} = ∅]. Otherwise:

(a) *Choice of b_i.* Let i ∈ B_k. For j ∈ J_i and a sign ε the set of b ∈ ℝ with |(F_k,ψ_j) + εb(G_i,ψ_j)| < 2A_i is an open interval of length 4A_i/|(G_i,ψ_j)| ≤ 4A_i/κ. These are at most 2n intervals, of total
length ≤ 8nA_i/κ < LA_i, so there is b_i ∈ [0, LA_i] outside all of them:

(3.1)  |(F_k,ψ_j) ± b_i(G_i,ψ_j)| ≥ 2A_i for both signs and all j ∈ J_i.

(b) *Choice of the signs.* We claim that there are signs ε_i (i ∈ B_k) and a real Φ = Φ_{k+1} ∈ L^p with ‖Φ‖_p ≤ K_pM(Σ_{B_k}b_i²)^{1/2} ≤ Dσ_k and

(3.2)  (Φ,ψ_j) = ε_ib_i(G_i,ψ_j) if j ∈ J_i, i ∈ B_k;  (Φ,ψ_j) = 0 if i(j) ∉ B_k.

If B_k is finite, take Φ = Σ_{B_k}ε_ib_iG_i with signs for which ‖Φ‖_p^p is at most its mean and use (1.1). If B_k is infinite, enumerate it; by (1.1) and Σb_i² ≤ L²Σ_{B_k}A_i² < ∞ the partial sums of Σε_ib_iG_i are Cauchy
in L^p(Ω×𝕋), so they converge there to some Φ(ω), with E‖Φ(ω)‖_p^p ≤ K_p^pM^p(Σb_i²)^{p/2}, and a subsequence of the partial sums converges to Φ(ω) in L^p(𝕋) for almost every ω. Take such an ω with
‖Φ(ω)‖_p^p at most the mean. Since ψ_j ∈ L² ⊂ L^q, the functional (·,ψ_j) is continuous on L^p, and (3.2) follows from (G_i,ψ_j) = 0 for j ∉ J_i.

(c) *Consequence.* For all i ∈ I_+ and j ∈ J_i

(3.3)  |(F_k + Φ,ψ_j)| ≥ t_kA_i :

for i ∈ B_k by (3.1), (3.2) and t_k ≤ 2; for i ∈ I_+∖B_k because (Φ,ψ_j) = 0 and by the definition of B_k.

(d) *Correction.* Let η_{k+1} = 2^{−2(k+1)}/(2D) ≤ 1/2 and let H_{k+1} be the polynomial of Lemma 2 for Φ and η_{k+1}; h = Φ − H_{k+1}. Then ‖h‖_2 ≤ η_{k+1}Dσ_k and ‖H_{k+1}‖_U ≤ C_pη_{k+1}^{−s}Dσ_k. If i ∈ B_{k+1}, there is j ∈ J_i
with |(F_k + Φ,ψ_j) − (h,ψ_j)| = |(F_{k+1},ψ_j)| < t_{k+1}A_i, so by (3.3) |(h,ψ_j)| > (t_k − t_{k+1})A_i = 2^{−k−1}A_i. The blocks are disjoint, so by (B*)

(3.4)  σ_{k+1}² = Σ_{B_{k+1}}A_i² ≤ 4^{k+1}Σ_j(h,ψ_j)² ≤ 4^{k+1}‖h‖_2², i.e. σ_{k+1} ≤ 2^{k+1}η_{k+1}Dσ_k = 2^{−(k+1)−1}σ_k.

*Summation.* By (3.4) σ_k ≤ 2^{−k(k+1)/2}. Hence Σ_k‖H_{k+1}‖_U ≤ C_pD Σ_{k≥0}(2D·4^{k+1})^s 2^{−k(k+1)/2} =: C(p,M,κ,n) < ∞. So F_k converges in U to a real F with ‖F‖_U ≤ C. If i ∈ I_+ and j ∈ J_i, then i ∉ B_k as soon as σ_k < A_i,
i.e. for all large k; for these k |(F_k,ψ_j)| ≥ t_kA_i ≥ A_i. Since ‖F_k − F‖_2 ≤ ‖F_k − F‖_U → 0, |(F,ψ_j)| ≥ A_i ≥ a_j. For i ∉ I_+, a_j = 0 and there is nothing to prove. ∎

**Remark 3.1 (n is redundant).** By (B*), κ²|J_i| ≤ Σ_{j∈J_i}(G_i,ψ_j)² ≤ ‖G_i‖_2² ≤ M². So |J_i| ≤ M²/κ² automatically, and C depends on p, M, κ only.

## 4. P2: boundedly many functions per spectral block

Let 𝒫_i = projection on the frequencies in Λ_i. Since Λ_i = −Λ_i, 𝒫_i maps real functions to real functions. By (R), ‖𝒫_i‖_{L^4→L^4} ≤ c_4K, since 𝒫_i is a sum of at most K interval projections. In the general version let p > 2 and
sup_i‖𝒫_i‖_{L^p→L^p} = Q < ∞; below p = 4, Q = c_4K in the interval case.

*Blocks.* ‖ψ_j‖_1 ≥ β > 0, so ψ_j has nonempty spectrum, and since the Λ_i are disjoint exactly one Λ_i contains it. Let J_i be the set of these j; drop the i with J_i = ∅. The remaining Λ_i are disjoint nonempty subsets of ℤ, so there are countably many, and |J_i| ≤ n.
So J is countable.

*(B).* Functions with spectra in different Λ_i are orthogonal, so ‖Σc_jψ_j‖_2² = Σ_i‖Σ_{J_i}c_jψ_j‖_2² ≤ Σ_i(Σ_{J_i}|c_j|)² ≤ nΣc_j². Hence ψ̃_j = n^{−1/2}ψ_j has (B).

*Test functions.* Fix i. For t ∈ [−1,1]^{J_i} let h_t = Σ_{k∈J_i}t_k sign ψ_k; ‖h_t‖_∞ ≤ n. For j ∈ J_i, (h_t,ψ_j) = t_j‖ψ_j‖_1 + Σ_{k≠j}t_k(sign ψ_k,ψ_j). For fixed t_k, k ≠ j, the set of t_j ∈ [−1,1] with |(h_t,ψ_j)| < β/(2n) is contained in an interval of
length (β/n)/‖ψ_j‖_1 ≤ 1/n. So for t uniformly distributed the probability that this happens for a given j is at most 1/(2n), and for some j ∈ J_i at most 1/2. Fix t with |(h_t,ψ_j)| ≥ β/(2n) for all j ∈ J_i and put G_i = 𝒫_ih_t, a real function with
‖G_i‖_p ≤ Q‖h_t‖_p ≤ Qn. By Parseval (u,v) = Σ_kû(k)v̂(−k), and Λ_i = −Λ_i:

(G_i,ψ_j) = (h_t,ψ_j) for j ∈ J_i, (G_i,ψ_j) = 0 for j ∉ J_i.

So {ψ̃_j} satisfies the hypotheses of P1 with M = max(1,Qn), κ = β/(2n^{3/2}) ≤ 1 (β ≤ 1). P1 gives a real F with ‖F‖_U ≤ C(β,n,K) [C(β,n,p,Q) in the general case] and |(F,ψ_j)| ≥ |(F,ψ̃_j)| ≥ a_j. ∎

## 5. P3: uniformly minimal systems

Let p = q/(q−1) > 2 and let E_j be the closed linear span of {ψ_k : k ≠ j} in the real space L^q. By hypothesis dist_{L^q}(ψ_j,E_j) ≥ ρ. By Hahn–Banach and (L^q)* = L^p there is a real G_j ∈ L^p with ‖G_j‖_p = 1, (G_j,·) = 0 on E_j, and
(G_j,ψ_j) = dist(ψ_j,E_j) ≥ ρ. Taking all c_k = 0: ρ ≤ ‖ψ_j‖_q ≤ ‖ψ_j‖_2 ≤ 1. So P1 applies with J_j = {j}, n = 1, M = 1, κ = ρ. ∎

**Remark 5.1 (what P1 says without the G_i).** Let 1 < q < 2, p = q/(q−1), and let J = ⊔J_i with |J_i| ≤ n. The following are equivalent (constants depend on each other and on n only):
(α) there are G_i as in P1; (β) dist_{L^q}(ψ_j, span{ψ_k : k ∉ J_{i(j)}}) ≥ ρ > 0 for all j.
(α)⇒(β) with ρ = κ/M: κ ≤ |(G_i,ψ_j)| = |(G_i,ψ_j − Σ_{k∉J_i}c_kψ_k)| ≤ M‖ψ_j − Σ_{k∉J_i}c_kψ_k‖_q. (β)⇒(α): Hahn–Banach gives G_{i,j} with ‖G_{i,j}‖_p = 1, (G_{i,j},ψ_k) = 0 for k ∉ J_i, (G_{i,j},ψ_j) ≥ ρ; then G_i = Σ_{j∈J_i}t_jG_{i,j}, with t chosen as in §4,
has ‖G_i‖_p ≤ n and |(G_i,ψ_j)| ≥ ρ/(2n), j ∈ J_i. In particular P3 is exactly P1 with n = 1.

## 6. P4: examples

Notation: x ∈ [0,2π), F_m(x) = Σ_{|k|≤m}(1 − |k|/(m+1))e^{ikx} ≥ 0 the Fejér kernel, ‖F_m‖_1 = 1, ‖F_m‖_2² = Σ_{|k|≤m}(1 − |k|/(m+1))² → ∞. φ_m = F_m/‖F_m‖_2: φ_m ≥ 0, even, deg φ_m = m, ‖φ_m‖_2 = 1, ‖φ_m‖_1 = 1/‖F_m‖_2 → 0. By Hölder, ‖φ_m‖_q → 0 for every q < 2.
Fix m_j → ∞ and N_j > m_j such that the sets Λ_j = [−N_j−m_j, −N_j+m_j] ∪ [N_j−m_j, N_j+m_j] are pairwise disjoint (e.g. m_j = 20+j, N_j = 100·4^j). They are symmetric unions of K = 2 intervals. Write φ_j for φ_{m_j}. Since φ_j² has degree ≤ 2m_j < 2N_j,

(6.1)  ‖cos(N_jx)φ_j‖_2² = ‖sin(N_jx)φ_j‖_2² = 1/2, ∫cos(N_jx)sin(N_jx)φ_j dμ = 0.

**(i)** ψ_j = ½cos(N_jx)(1 + φ_j). Spectrum in Λ_j; ‖ψ_j‖_2 ≤ ½(2^{−1/2} + 2^{−1/2}) < 1; ∫|ψ_j| ≥ ½∫|cos N_jx| = 1/π, because φ_j ≥ 0. So P2 applies with n = 1, K = 2, β = 1/π. Let g_j = cos(N_jx)φ_j; |ψ_j| ≥ ½|g_j|, ‖g_j‖_2² = 1/2, ‖g_j‖_1 ≤ ‖φ_j‖_1 → 0. For p > 2 and
1/2 = θ + (1−θ)/p, θ ∈ (0,1), Hölder gives 2^{−1/2} ≤ ‖g_j‖_1^θ‖g_j‖_p^{1−θ}, so ‖ψ_j‖_p → ∞ for every p > 2. The system is orthogonal; dividing by ‖ψ_j‖_2 ≤ 1 makes it orthonormal and keeps all these properties.

**(ii)** Let e_j = √2cos(jx) and ψ_j = (2/3)(e_j + ½e_{j+1}), j ≥ 1. ‖Σc_jψ_j‖_2 ≤ (2/3)(1 + ½)‖c‖_2 = ‖c‖_2, so (B) holds; (ψ_j,ψ_{j+1}) = 2/9 ≠ 0. For G_j = Σ_{i=1}^{j}(−½)^{j−i}e_i: ‖G_j‖_∞ ≤ 2√2, and with x_i = (G_j,e_i) we get (G_j,ψ_i) = (2/3)(x_i + ½x_{i+1}), which is 2/3 for i = j and 0 for i ≠ j.
Hence for every q and every j the L^q distance of ψ_j to the span of the others is ≥ (2/3)/(2√2) = 1/(3√2). So P3 applies for every q ∈ (1,2). (P2 does not apply to this system: the spectra of ψ_j and ψ_{j+1} intersect, so all of them would lie in one Λ_i.)

**(iii)** ψ_j^± = cos(N_jx) ± sin(N_jx)φ_j. By (6.1) and ‖cos(N_jx)‖_2² = 1/2: ‖ψ_j^±‖_2² = 1 and (ψ_j^+,ψ_j^−) = 1/2 − 1/2 = 0; for different j orthogonality follows from the disjoint spectra. So this is an orthonormal system. ∫|ψ_j^±| ≥ 2/π − ‖φ_j‖_1 ≥ 1/3 as soon as ‖F_{m_j}‖_2² ≥ 11.2, because then
‖φ_j‖_1 ≤ 0.299 and 2/π > 0.636. P2 applies with n = 2, K = 2, β = 1/3. But for every q ∈ [1,2)

dist_{L^q}(ψ_j^+, span of the others) ≤ ‖ψ_j^+ − ψ_j^−‖_q = 2‖sin(N_jx)φ_j‖_q ≤ 2‖φ_j‖_q → 0,

so the hypothesis of P3 fails for every q ∈ (1,2) and every ρ > 0.

## 7. Tests of the statements

* *p > 2 cannot be replaced by p = 2 in P1.* Take disjoint sets E_j with μ(E_j) = 4^{−2^j}·(1/2), ψ_j = G_j = μ(E_j)^{−1/2}1_{E_j}; orthonormal, M = κ = n = 1. For bounded F, |(F,ψ_j)| ≤ ‖F‖_∞μ(E_j)^{1/2}, which is not ≥ a_j = 2^{−j/2} for all j.
* *Consistency with the trivial necessary condition.* Under the hypotheses of P1, κ ≤ |(G_i,ψ_j)| ≤ λ‖ψ_j‖_1 + ‖G_i1_{|G_i|>λ}‖_2 ≤ λ‖ψ_j‖_1 + λ^{1−p/2}M^{p/2}, so ‖ψ_j‖_1 ≥ β(p,M,κ) > 0. The same holds under P3.
* *Special cases.* Orthonormal systems with sup‖ψ_j‖_p < ∞, p > 2: P1 with G_j = ψ_j, n = 1. ψ = √2cos kx, √2sin kx: P2 with Λ_k = {±k}, n = 2.

## 8. P5: literature

(in progress)

## Appendix A. Proof of Lemma 1 from the Carleson–Hunt theorem in L²

C denotes absolute constants. Put P_{≥m} = S_{[m,∞)}, P_{≤m} = S_{(−∞,m]}.

**A1.** ‖sup_m|P_{≤m}f| ‖_2 ≤ C‖f‖_2, f ∈ L². For a trigonometric polynomial f of degree ≤ l and k ≥ l we have S_{−N,N}(e^{ikx}f) = e^{ikx}S_{−N−k,N−k}f = e^{ikx}P_{≤N−k}f for N ≥ 0, and N − k takes all values ≥ −k; P_{≤m}f = 0 for m < −l. So the claim is (CH) for e^{ikx}f. For general f and finitely many m
approximate f in L², then let the set of m increase.

**A2 (weak type).** Let f_m ∈ L² for m in a finite set of integers, w = Σ_m|f_m|, T(f) = Σ_mP_{≥m}f_m. Then μ{|T(f)| > λ} ≤ C‖w‖_1/λ for all λ > 0.
*Proof.* We may assume λ > ‖w‖_1. Let {Q} be the maximal dyadic arcs with μ(Q)^{−1}∫_Qw > λ; then λ < μ(Q)^{−1}∫_Qw ≤ 2λ, w ≤ λ a.e. outside Ω = ∪Q, μ(Ω) ≤ ‖w‖_1/λ. Let g_m = f_m outside Ω and g_m(x) = e^{imx}μ(Q)^{−1}∫_Qf_m(y)e^{−imy}dμ(y) on Q; b_m = f_m − g_m. Then Σ_m|g_m| ≤ 2λ,
∫Σ_m|g_m| ≤ ‖w‖_1, ∫Σ_m|b_m| ≤ 2‖w‖_1, and ∫_Qb_me^{−imy}dμ = 0 for all Q, m.
*Good part.* For h ∈ L², |(T(g),h)| = |Σ_m∫g_mP_{≤−m}h dμ| ≤ ‖Σ|g_m| ‖_2 ‖sup_m|P_{≤m}h| ‖_2 ≤ C(2λ‖w‖_1)^{1/2}‖h‖_2 by A1. So ‖T(g)‖_2² ≤ Cλ‖w‖_1 and μ{|T(g)| > λ/2} ≤ C‖w‖_1/λ.
*Bad part.* Let Q* be the arc with the same center y_Q and three times the length (Q* = 𝕋 if this is ≥ 1), Ω* = ∪Q*, μ(Ω*) ≤ 3‖w‖_1/λ. For a.e. x ∉ Q* (Abel summation)
P_{≥m}(b_m1_Q)(x) = e^{imx}∫_Qb_m(y)e^{−imy}(1 − e^{i(x−y)})^{−1}dμ(y) = e^{imx}∫_Qb_m(y)e^{−imy}[(1 − e^{i(x−y)})^{−1} − (1 − e^{i(x−y_Q)})^{−1}]dμ(y).
For x ∉ Q*, y ∈ Q the bracket is ≤ Cμ(Q)/|x−y_Q|², whose integral over x ∉ Q* is ≤ C. So ∫_{𝕋∖Q*}|P_{≥m}(b_m1_Q)|dμ ≤ C∫_Q|b_m|dμ. Since b_m = Σ_Qb_m1_Q in L², summing over Q and m gives ∫_{𝕋∖Ω*}|T(b)|dμ ≤ C‖w‖_1. Chebyshev finishes the proof. ∎

**A3.** For φ ∈ L² put ‖φ‖_* = sup{|(g,φ)| : g a trigonometric polynomial, ‖g‖_U ≤ 1}. Then μ{|φ| > λ} ≤ C‖φ‖_*/λ for all λ > 0.
*Proof.* Fix N and let 𝒯_N be the polynomials of degree ≤ N. For g ∈ 𝒯_N, ‖g‖_U = max_{−N≤m≤n≤N}‖S_{m,n}g‖_∞, so g ↦ (S_{m,n}g)_{−N≤m≤n≤N} is an isometric embedding of (𝒯_N,‖·‖_U) in a finite ℓ^∞-sum of copies of C(𝕋). By Hahn–Banach and Riesz there are complex measures ν_{m,n} with Σ‖ν_{m,n}‖ ≤ ‖φ‖_* and
(g,φ) = Σ_{m,n}∫S_{m,n}g dν_{m,n} on 𝒯_N. Taking g = z^k we get S_{−N,N}φ = Σ_{m,n}S_{−n,−m}ν_{m,n}. Convolve with F_r: F_r*S_{−N,N}φ = Σ_{m,n}(P_{≥−n} − P_{≥−m+1})(F_r*ν_{m,n}), and ‖F_r*ν‖_1 ≤ ‖ν‖. Collect the terms with equal −n, resp. equal −m+1, and use A2 twice:
μ{|F_r*S_{−N,N}φ| > λ} ≤ C‖φ‖_*/λ. Let r → ∞ (uniform convergence), then N → ∞ (convergence in measure). ∎

**A4.** For φ ∈ L² with ‖φ‖_2 ≤ 1 and 0 < δ ≤ 1/2: ‖φ‖_1 ≤ δ + C log(1/δ)‖φ‖_*.
*Proof.* ‖φ‖_1 = ∫_0^∞μ{|φ| > λ}dλ ≤ ∫_0^{δ/2}dλ + ∫_{δ/2}^{2/δ}C‖φ‖_*dλ/λ + ∫_{2/δ}^∞dλ/λ² = δ/2 + C‖φ‖_*log(4/δ²) + δ/2, and log(4/δ²) ≤ 4log(1/δ). ∎

**A5 (duality).** Let R = C log(1/δ) with the constant of A4 and 𝒦 = {trigonometric polynomials g : ‖g‖_U ≤ R}, convex and symmetric (𝒦 = e^{iα}𝒦). Let ‖f‖_∞ ≤ 1 and suppose d = dist_{L²}(f,𝒦) > δ. Let g_0 be the point of the L²-closure of 𝒦 nearest to f and φ = conj(f − g_0)/d. Then ‖φ‖_2 = 1,
Re(g − g_0,φ) ≤ 0 for g ∈ 𝒦, so Re(g_0,φ) ≥ sup_𝒦Re(g,φ) = R‖φ‖_*, and Re(f,φ) = d + Re(g_0,φ) > δ + R‖φ‖_*. But Re(f,φ) ≤ ‖φ‖_1 ≤ δ + R‖φ‖_* by A4, a contradiction. So d ≤ δ and there is g ∈ 𝒦 with ‖f − g‖_2 ≤ 2δ. Replace δ by δ/2, and g by Re g if f is real. ∎
