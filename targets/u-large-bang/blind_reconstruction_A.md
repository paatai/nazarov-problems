Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `u-large-bang`, problem N139

Monday 21 December 2026. Started 15:29 PT, first version 15:35 PT, final version 15:50 PT.

Read before and during the work: the brief `blind_statements_A.md`, `targets/ROLES.md`, `problems/N139-*/problem.tex`, and the literature quoted in §8. No other file of this target, no planning file and no git history was opened.
(A general web search returned a few lines of the public overview page of this collection; for N139 they say only "no progress yet". Nothing about the claims was seen.)

## 0. Verdict table

| Claim | Verdict | Where | Remarks |
|---|---|---|---|
| P1 criterion | **VALID** | §3 | complete proof. The parameter n is redundant: automatically \|J_i\| ≤ M²/κ², so C = C(p,M,κ) |
| P2 blocks | **VALID** | §4 | complete proof, also of the version with L^p-bounded projections; (B) is not assumed, it follows up to the factor √n |
| P3 uniformly minimal | **VALID** | §5 | Hahn–Banach + P1 with n = 1; conversely P1 with n = 1 is the same statement as P3 |
| P4 examples | **VALID** | §6 | explicit trigonometric polynomials for (i), (ii), (iii) |
| P5 literature | **VALID** (as far as I can tell) | §8 | without loss, only orthonormal L^p-bounded systems found in print; the method is the classical one, so the novelty is modest |

No claim needs a correction to be true. Suggested simplifications are in §9. The general question of the sheet is not settled by P1–P3: Proposition 7.1 gives an orthonormal system with ∫|ψ_j| ≥ 1/3 to which P1 does not apply for any choice of the parameters.

External input: Khinchin's inequality, M. Riesz' theorem, and Kislyakov's correction theorem in its L² form. The last one is also derived from the Carleson–Hunt theorem in Appendix A, so its exact form in print does not matter.

## 1. Conventions and imported theorems

(F,ψ) = ∫Fψ dμ is bilinear; q = p/(p−1). For complex f, S_{m,n}(f̄) is the complex conjugate of S_{−n,−m}f, so ‖f̄‖_U = ‖f‖_U and ‖Re f‖_U ≤ ‖f‖_U. For trigonometric polynomials ‖f‖_∞ ≤ ‖f‖_U, so U is a Banach space of continuous functions and
‖f‖_2 ≤ ‖f‖_∞ ≤ ‖f‖_U on U.

(B) is used only in its dual form

(B*)  Σ_j(h,ψ_j)² ≤ ‖h‖_2² for all real h ∈ L².

(B) ⇒ (B*): for finite J' ⊂ J put c_j = (h,ψ_j); then Σ_{J'}c_j² = (h,Σ_{J'}c_jψ_j) ≤ ‖h‖_2(Σ_{J'}c_j²)^{1/2}. One nonzero c_j in (B) gives ‖ψ_j‖_2 ≤ 1.

* **(Kh) Khinchin.** For 2 ≤ p < ∞ there is K_p ≥ 1 with (E|Σε_ix_i|^p)^{1/p} ≤ K_p(Σx_i²)^{1/2} for finitely many real x_i and independent random signs ε_i.
* **(R) M. Riesz.** For 1 < p < ∞ there is c_p with ‖S_If‖_p ≤ c_p‖f‖_p for all intervals I ⊂ ℤ, finite or infinite; S_I is the projection on the frequencies in I.
* **(CH) Carleson–Hunt, case L².** ‖sup_{N≥0}|S_{−N,N}f| ‖_2 ≤ C‖f‖_2, f ∈ L²(𝕋). (Used only in Appendix A.)

By (Kh), Fubini and Minkowski's inequality in L^{p/2} (p ≥ 2), for finite sums with G_i ∈ L^p and real b_i

(1.1)  E‖Σε_ib_iG_i‖_p^p ≤ K_p^p∫(Σb_i²G_i²)^{p/2}dμ = K_p^p‖Σb_i²G_i²‖_{p/2}^{p/2} ≤ K_p^p(Σb_i²‖G_i‖_p²)^{p/2}.

## 2. The correction step

**Lemma 1 (Kislyakov, L² form).** There is an absolute constant C_0 such that for every real f with ‖f‖_∞ ≤ 1 and every 0 < δ ≤ 1/2 there is a real trigonometric polynomial g with ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C_0log(1/δ).

Source: Lemma 1 of [K79], p. 183: if ‖f‖_∞ ≤ δ and η > 0, then f = g + h with ‖g‖_U ≤ η and ‖h‖_2 ≤ cδ exp(−η/δ) (constants in the exponent are immaterial here); same form in [N97, Part 3] and in the sheet. In [K79] g ∈ U is complex; take real parts and approximate
g by a trigonometric polynomial. Appendix A contains a proof from (CH).

**Lemma 2 (L^p version, p > 2).** Let s = p/(p−2). There is C_p such that for every real Φ ∈ L^p and 0 < η ≤ 1/2 there is a real trigonometric polynomial H with ‖Φ − H‖_2 ≤ η‖Φ‖_p and ‖H‖_U ≤ C_pη^{−s}‖Φ‖_p.

*Proof.* Let ‖Φ‖_p = 1 (if Φ = 0 take H = 0) and λ = (2/η)^{2/(p−2)} ≥ 1. Then ‖Φ1_{|Φ|>λ}‖_2² ≤ λ^{2−p}‖Φ‖_p^p = (η/2)². Apply Lemma 1 to Φ1_{|Φ|≤λ}/λ with δ = η/(2λ) ≤ 1/4 and put H = λg. Then ‖Φ1_{|Φ|≤λ} − H‖_2 ≤ λδ = η/2, and
‖H‖_U ≤ C_0λlog(2λ/η) = C_0(2/η)^{2/(p−2)}·s·log(2/η) ≤ C_0s(2/η)^{1+2/(p−2)} = C_0s(2/η)^s. ∎

## 3. P1: the criterion

*Idea.* At each step the coefficients of the current function are fixed numbers. A block that is not good yet is repaired by adding ±b_iG_i, where b_i is chosen so that **both** signs are good for **all** j ∈ J_i. So the signs stay free, and they are used only to bound the L^p norm of the sum by the ℓ² norm of (b_i).
The L^p function is then replaced by a function in U with a small error in L². By (B*) this damages only few blocks, measured by Σa_j². The damaged mass decreases superexponentially, faster than any power of 1/η_k grows.

**Proof of P1.** Let a_j ≥ 0, Σa_j² ≤ 1. Let I be the (countable) index set of the blocks, A_i = max_{j∈J_i}a_j, I_+ = {i : A_i > 0}. Then Σ_iA_i² ≤ Σ_ja_j² ≤ 1. Put t_k = 1 + 2^{−k} for k ≥ 0, L = 9n/κ, D = K_pML ≥ 1. We construct real trigonometric
polynomials H_1, H_2, …. Let F_0 = 0, F_k = H_1 + … + H_k,

B_k = {i ∈ I_+ : |(F_k,ψ_j)| < t_kA_i for some j ∈ J_i}, σ_k = (Σ_{i∈B_k}A_i²)^{1/2}.

So B_0 = I_+ and σ_0 ≤ 1. Let F_k be constructed, k ≥ 0. If B_k = ∅, put H_{k+1} = 0; then B_{k+1} = ∅ because t_{k+1} < t_k. Let B_k ≠ ∅.

(a) *Choice of b_i.* Let i ∈ B_k. For j ∈ J_i and a sign ε, the set of b ∈ ℝ with |(F_k,ψ_j) + εb(G_i,ψ_j)| < 2A_i is an open interval of length 4A_i/|(G_i,ψ_j)| ≤ 4A_i/κ. There are at most 2n of these intervals, of total length ≤ 8nA_i/κ < LA_i. So there is b_i ∈ [0,LA_i] outside all of them:

(3.1)  |(F_k,ψ_j) ± b_i(G_i,ψ_j)| ≥ 2A_i for both signs and all j ∈ J_i.

(b) *Choice of the signs.* There are signs ε_i (i ∈ B_k) and a real Φ ∈ L^p with ‖Φ‖_p ≤ K_pM(Σ_{B_k}b_i²)^{1/2} ≤ Dσ_k and

(3.2)  (Φ,ψ_j) = ε_ib_i(G_i,ψ_j) if j ∈ J_i with i ∈ B_k;  (Φ,ψ_j) = 0 if j ∈ J_i with i ∉ B_k.

If B_k is finite, let Φ = Σ_{B_k}ε_ib_iG_i with signs such that ‖Φ‖_p^p is at most its mean, and use (1.1). If B_k is infinite, enumerate it. By (1.1) and Σ_{B_k}b_i² ≤ L²σ_k² < ∞ the partial sums of Σε_ib_iG_i form a Cauchy sequence in L^p(Ω×𝕋). Let Φ(ω) be the limit; E‖Φ(ω)‖_p^p ≤ K_p^pM^p(Σb_i²)^{p/2},
and a subsequence of the partial sums converges to Φ(ω) in L^p(𝕋) for almost every ω. With positive probability ‖Φ(ω)‖_p^p is at most its mean, so an ω with both properties exists. As ψ_j ∈ L² ⊂ L^q, (·,ψ_j) is continuous on L^p, and (3.2) follows from (G_i,ψ_j) = 0 for j ∉ J_i.

(c) *All blocks are good for F_k + Φ.* For all i ∈ I_+ and j ∈ J_i

(3.3)  |(F_k + Φ,ψ_j)| ≥ t_kA_i.

For i ∈ B_k this is (3.1), (3.2) and t_k ≤ 2. For i ∈ I_+∖B_k it holds because (Φ,ψ_j) = 0 and by the definition of B_k.

(d) *Correction.* Let η_{k+1} = 4^{−(k+1)}/(2D) ≤ 1/2, let H_{k+1} be the polynomial of Lemma 2 for Φ and η_{k+1}, and h = Φ − H_{k+1}. Then ‖h‖_2 ≤ η_{k+1}Dσ_k and ‖H_{k+1}‖_U ≤ C_pη_{k+1}^{−s}Dσ_k. Let i ∈ B_{k+1}. There is j(i) ∈ J_i with
|(F_k + Φ,ψ_{j(i)}) − (h,ψ_{j(i)})| = |(F_{k+1},ψ_{j(i)})| < t_{k+1}A_i, so by (3.3) |(h,ψ_{j(i)})| > (t_k − t_{k+1})A_i = 2^{−(k+1)}A_i. The j(i) are different for different i. By (B*)

(3.4)  σ_{k+1}² ≤ 4^{k+1}Σ_j(h,ψ_j)² ≤ 4^{k+1}‖h‖_2², hence σ_{k+1} ≤ 2^{k+1}η_{k+1}Dσ_k ≤ 2^{−(k+1)}σ_k.

*Conclusion.* σ_k ≤ 2^{−k(k+1)/2}, so Σ_{k≥0}‖H_{k+1}‖_U ≤ C_pDΣ_{k≥0}(2D·4^{k+1})^s2^{−k(k+1)/2} =: C(p,M,κ,n) < ∞. Hence F_k converges in U to a real F with ‖F‖_U ≤ C. Let i ∈ I_+, j ∈ J_i. If i ∈ B_k then σ_k ≥ A_i; since σ_k → 0, i ∉ B_k for all large k, and then |(F_k,ψ_j)| ≥ t_kA_i ≥ A_i.
Since ‖F − F_k‖_2 ≤ ‖F − F_k‖_U → 0, |(F,ψ_j)| ≥ A_i ≥ a_j. For i ∉ I_+ all a_j, j ∈ J_i, are 0. ∎

**Remark 3.1 (n is redundant).** By (B*), κ²|J_i| ≤ Σ_{j∈J_i}(G_i,ψ_j)² ≤ ‖G_i‖_2² ≤ M². So |J_i| ≤ M²/κ² in any case, and C depends only on p, M, κ.

**Remark 3.2 (what is used about U).** Only Lemma 2. The proof works for every real Banach space X ⊂ L²(μ), μ any probability measure, with ‖f‖_2 ≤ ‖f‖_X, such that every Φ ∈ L^p has a decomposition as in Lemma 2 with some power of 1/η.

## 4. P2: boundedly many functions per spectral block

Let 𝒫_i be the projection on the frequencies in Λ_i. Since Λ_i = −Λ_i, it maps real functions to real functions. Let p > 2 and Q ≥ 1 with ‖𝒫_i‖_{L^p→L^p} ≤ Q for all i. In the interval case take p = 4 and Q = max(1,c_4K): 𝒫_i is a sum of at most K projections S_I.

*Blocks.* ‖ψ_j‖_1 ≥ β > 0, so the spectrum of ψ_j is not empty and lies in exactly one Λ_i. Let J_i be the set of j with spectrum in Λ_i; omit the i with J_i = ∅. The remaining Λ_i are disjoint nonempty subsets of ℤ, so there are countably many, |J_i| ≤ n, and J = ⊔J_i is countable.

*(B).* Functions with spectra in different Λ_i are orthogonal, so ‖Σc_jψ_j‖_2² = Σ_i‖Σ_{j∈J_i}c_jψ_j‖_2² ≤ Σ_i(Σ_{j∈J_i}|c_j|)² ≤ nΣc_j². Hence the functions ψ̃_j = n^{−1/2}ψ_j satisfy (B).

*Test functions.* Fix i. For t ∈ [−1,1]^{J_i} let h_t = Σ_{k∈J_i}t_k sign ψ_k, so ‖h_t‖_∞ ≤ n and, for j ∈ J_i, (h_t,ψ_j) = t_j‖ψ_j‖_1 + Σ_{k∈J_i,k≠j}t_k(sign ψ_k,ψ_j). For fixed t_k (k ≠ j) the set of t_j with |(h_t,ψ_j)| < β/(2n) lies in an interval of length (β/n)/‖ψ_j‖_1 ≤ 1/n.
So for t uniformly distributed in the cube this event has probability ≤ 1/(2n) for each j, and ≤ 1/2 for some j ∈ J_i. Fix t with |(h_t,ψ_j)| ≥ β/(2n) for all j ∈ J_i and put G_i = 𝒫_ih_t. It is real and ‖G_i‖_p ≤ Q‖h_t‖_p ≤ Qn. By Parseval, (u,v) = Σ_kû(k)v̂(−k), and by the symmetry and disjointness of the Λ_i

(G_i,ψ_j) = (h_t,ψ_j) for j ∈ J_i, (G_i,ψ_j) = 0 for j ∉ J_i.

So {ψ̃_j} satisfies the hypotheses of P1 with M = Qn and κ = β/(2n^{3/2}) ≤ 1. P1 gives a real F with ‖F‖_U ≤ C and |(F,ψ_j)| = √n|(F,ψ̃_j)| ≥ a_j, where C = C(β,n,K) in the interval case and C = C(β,n,p,Q) in general. ∎

## 5. P3: uniformly minimal systems

Let p = q/(q−1) > 2 and let E_j be the closed linear span of {ψ_k : k ≠ j} in the real space L^q. The hypothesis is dist_{L^q}(ψ_j,E_j) ≥ ρ. By Hahn–Banach and (L^q)* = L^p there is a real G_j with ‖G_j‖_p = 1, (G_j,·) = 0 on E_j and (G_j,ψ_j) = dist(ψ_j,E_j) ≥ ρ. With all c_k = 0 the hypothesis gives
ρ ≤ ‖ψ_j‖_q ≤ ‖ψ_j‖_2 ≤ 1. So P1 applies with J_j = {j}, n = 1, M = 1, κ = ρ, and C = C(q,ρ). ∎

**Remark 5.1 (P1 without the functions G_i).** Let {ψ_j} satisfy (B), 1 < q < 2, p = q/(q−1), J = ⊔J_i with |J_i| ≤ n, and let i(j) be the block of j. Up to the values of the constants the following are equivalent:

(α) there are G_i as in P1 (with some M, κ);  (β) dist_{L^q}(ψ_j, span{ψ_k : k ∉ J_{i(j)}}) ≥ ρ > 0 for all j.

(α) ⇒ (β) with ρ = κ/M: for j ∈ J_i, κ ≤ |(G_i,ψ_j)| = |(G_i,ψ_j − Σ_{k∉J_i}c_kψ_k)| ≤ M‖ψ_j − Σ_{k∉J_i}c_kψ_k‖_q. (β) ⇒ (α): as in P3 there are G_{i,j}, j ∈ J_i, with ‖G_{i,j}‖_p = 1, (G_{i,j},ψ_k) = 0 for k ∉ J_i, (G_{i,j},ψ_j) ≥ ρ. Let G_i = Σ_{j∈J_i}t_jG_{i,j}; the choice of t in §4 (with ρ in place of β)
gives |(G_i,ψ_j)| ≥ ρ/(2n) for all j ∈ J_i, and ‖G_i‖_p ≤ n. So P1, P2, P3 are one statement: **U is large if (β) holds for some q < 2 and some partition into blocks of bounded size.** For n = 1 this is P3.

## 6. P4: examples

x ∈ [0,2π). F_m(x) = Σ_{|k|≤m}(1 − |k|/(m+1))e^{ikx} ≥ 0 is the Fejér kernel, ‖F_m‖_1 = 1, ‖F_m‖_2² = 1 + m(2m+1)/(3(m+1)) → ∞. Let φ_m = F_m/‖F_m‖_2: nonnegative, degree m, ‖φ_m‖_2 = 1, ‖φ_m‖_1 = 1/‖F_m‖_2 → 0, hence by Hölder

(6.0)  ‖φ_m‖_q ≤ ‖φ_m‖_1^{2/q−1}‖φ_m‖_2^{2−2/q} → 0 for every q ∈ [1,2).

Let m_j = 20 + j, N_j = 100·4^j (j ≥ 1), φ_j := φ_{m_j}, Λ_j = [−N_j−m_j,−N_j+m_j] ∪ [N_j−m_j,N_j+m_j]. The Λ_j are symmetric, pairwise disjoint, and unions of K = 2 intervals. φ_j² has degree 2m_j < 2N_j, so

(6.1)  ‖cos(N_jx)φ_j‖_2² = ‖sin(N_jx)φ_j‖_2² = 1/2,  ∫cos(N_jx)sin(N_jx)φ_jdμ = ½∫sin(2N_jx)φ_jdμ = 0.

**(i)** ψ_j = ½cos(N_jx)(1 + φ_j). The spectrum is in Λ_j, ‖ψ_j‖_2 ≤ ½(2^{−1/2} + 2^{−1/2}) < 1, and ∫|ψ_j| ≥ ½∫|cos N_jx| = 1/π since φ_j ≥ 0. So P2 applies with n = 1, K = 2, β = 1/π. Let g_j = cos(N_jx)φ_j. Then |ψ_j| ≥ ½|g_j|, ‖g_j‖_2² = 1/2, ‖g_j‖_1 ≤ ‖φ_j‖_1 → 0. For p > 2 let
1/2 = θ + (1−θ)/p, θ ∈ (0,1). By Hölder 2^{−1/2} ≤ ‖g_j‖_1^θ‖g_j‖_p^{1−θ}, so ‖ψ_j‖_p ≥ ½‖g_j‖_p → ∞ for every p > 2. The ψ_j are orthogonal; dividing by ‖ψ_j‖_2 < 1 gives an orthonormal system with the same properties.

**(ii)** e_j = √2cos(jx), ψ_j = (2/3)(e_j + ½e_{j+1}), j ≥ 1. ‖Σc_jψ_j‖_2 ≤ (2/3)(1 + ½)(Σc_j²)^{1/2}, which is (B); (ψ_j,ψ_{j+1}) = 2/9 ≠ 0. Let G_j = Σ_{i=1}^{j}(−½)^{j−i}e_i. Then ‖G_j‖_∞ ≤ 2√2, and with x_i = (G_j,e_i): (G_j,ψ_i) = (2/3)(x_i + ½x_{i+1}) = 2/3 for i = j and 0 for i ≠ j.
So the L^q distance of ψ_j to the span of the others is ≥ (2/3)/(2√2) = 1/(3√2) for all q ≥ 1, and P3 applies with any q ∈ (1,2). (P2 does not apply here: the spectra of ψ_j and ψ_{j+1} intersect, so all of them would have to lie in one Λ_i.)

**(iii)** ψ_j^± = cos(N_jx) ± sin(N_jx)φ_j. By (6.1), ‖ψ_j^±‖_2² = 1/2 + 1/2 = 1 and (ψ_j^+,ψ_j^−) = 1/2 − 1/2 = 0; for different j the spectra are disjoint. So the system is orthonormal. ‖F_{21}‖_2² > 14, so ‖φ_j‖_1 < 0.27 for all j ≥ 1 and ∫|ψ_j^±| ≥ 2/π − ‖φ_j‖_1 > 0.36 > 1/3. P2 applies with n = 2, K = 2, β = 1/3. But by (6.0),
for every q ∈ (1,2),

dist_{L^q}(ψ_j^+, span of the other functions) ≤ ‖ψ_j^+ − ψ_j^−‖_q = 2‖sin(N_jx)φ_j‖_q ≤ 2‖φ_j‖_q → 0,

so the hypothesis of P3 fails for all q ∈ (1,2), ρ > 0. By (ii), (iii), neither of P2, P3 contains the other.

## 7. Tests of the statements

* *p = 2 in P1, or q = 2 in P3, would be false.* Let E_j be disjoint sets with μ(E_j) = ½·4^{−2^j} (j ≥ 1), ψ_j = G_j = μ(E_j)^{−1/2}1_{E_j}: orthonormal, M = κ = n = 1, L² distance 1. For bounded F, |(F,ψ_j)| ≤ ‖F‖_∞μ(E_j)^{1/2} ≤ ‖F‖_∞2^{−2^j}, which is < a_j = 2^{−j/2} for large j.
* *The trivial necessary condition is implied.* Under the hypotheses of P1, for j ∈ J_i and λ > 0, κ ≤ |(G_i,ψ_j)| ≤ λ‖ψ_j‖_1 + ‖G_i1_{|G_i|>λ}‖_2 ≤ λ‖ψ_j‖_1 + λ^{1−p/2}M^{p/2}, so ‖ψ_j‖_1 ≥ β(p,M,κ) > 0.
* *Known special case.* Orthonormal systems with sup_j‖ψ_j‖_p < ∞, p > 2: P1 with G_j = ψ_j, n = κ = 1 (see §8). √2cos kx, √2sin kx: P2 with Λ_k = {±k}, n = 2.
* *Not trivially true.* For ψ_j = √2cos(jx) the statement contains the de Leeuw–Kahane–Katznelson theorem for U.

**Proposition 7.1 (limits of P1; an addition, not one of the claims).** There is an orthonormal system of real trigonometric polynomials with ∫|ψ_j| ≥ 1/3 for which (β) of Remark 5.1 fails for every q ∈ (1,2), every ρ > 0, every n and every partition into blocks of at most n elements. So none of P1, P2, P3 applies to it, for any parameters.

*Proof.* Fix n ≥ 1. Let N = N_n ≥ 4n² + 1 be the order of a symmetric conference matrix 𝒞 (Paley: N = p + 1, p ≡ 1 mod 4 prime): zero diagonal, off-diagonal entries ±1, 𝒞² = (N−1)I. Let S = (N−1)^{−1/2}𝒞, Π = ½(I + S), P = ½(I − S). Since S² = I and tr S = 0, these are complementary orthogonal projections of
rank N/2 with diagonal entries 1/2. Let the columns of the N×(N/2) matrices E, E' be orthonormal bases of ran P, ran Π. Let q_n = 2 − 1/n, and let m = m_n be so large that √(2N)‖φ_m‖_{q_n} ≤ 1/(100n). Let f_l = √2cos(K_lx), g_l = √2cos(R_lx)φ_m, 1 ≤ l ≤ N/2, with K_{l+1} > 3K_l, R_l > m and all spectra pairwise disjoint; these N functions are orthonormal. Put

ψ_k = u_k + v_k, u_k = Σ_lE_{kl}f_l, v_k = Σ_lE'_{kl}g_l, 1 ≤ k ≤ N ("group n").

(ψ_k,ψ_l) = P_{kl} + Π_{kl} = δ_{kl}. Use disjoint spectra for different groups; the union over n is orthonormal.

*L¹ norms.* ‖u_k‖_2² = P_{kk} = 1/2. As K_{l+1} > 3K_l, a relation ±K_{l_1} ± K_{l_2} ± K_{l_3} ± K_{l_4} = 0 holds only if the terms cancel in pairs, so ∫u_k⁴ is the same as for independent functions √2cosθ_l: ∫u_k⁴ = 3(ΣE_{kl}²)² − (3/2)ΣE_{kl}⁴ ≤ 3‖u_k‖_2⁴. By Hölder ‖u_k‖_1 ≥ ‖u_k‖_2³/‖u_k‖_4² ≥ ‖u_k‖_2/√3 = 6^{−1/2} > 0.40.
Also ‖v_k‖_1 ≤ ‖v_k‖_{q_n} ≤ Σ_l|E'_{kl}|·√2‖φ_m‖_{q_n} ≤ √(2N)‖φ_m‖_{q_n} ≤ 0.01. So ∫|ψ_k| > 1/3.

*(β) fails.* Let q ∈ (1,2) and a partition into blocks of at most n_0 elements be given. Take n ≥ n_0 with q_n ≥ q and any k in group n; let B be the part of the block of k that lies in group n, |B| ≤ n. The submatrix S_B has norm ≤ (|B|−1)/(N−1)^{1/2} ≤ 1/2, so Π_B = ½(I + S_B) ≥ ¼I. Let y ∈ ℝ^B, Π_By = e_k, |y| ≤ 4, extend y by 0 to ℝ^N and put w = Πy.
Then w ∈ ran Π, |w| ≤ 4, w_k = 1, w_l = 0 for l ∈ B∖{k}, and E^Tw = 0. Hence V = Σ_lw_lψ_l = Σ_l(E'^Tw)_lg_l has no u-part, and ‖V‖_{q_n} ≤ |w|·√N·√2‖φ_m‖_{q_n} ≤ 1/(25n). But V = ψ_k + Σ_{l∉B}w_lψ_l, with l running over elements of group n outside the block of k. So dist_{L^q}(ψ_k, span{ψ_l : l not in the block of k}) ≤ ‖V‖_q ≤ 1/(25n), and n → ∞. ∎

These systems are a natural next test case for the general question (not studied here). The span of the f_l is bounded in L^p by its L² norm without random signs, so the L^p bound is not the obstacle; but a correction of one coefficient by a function from this span changes the other coefficients of the group as well, and step (c) of §3 is lost.

**Numerics** (evidence only): `code_blind_A/check_examples.py`, output in `check_examples_output.txt`; run time a few seconds. It confirms orthonormality, the L¹ lower bounds, the growth of ‖ψ_j‖_p (p = 2.5, 3, 4) in (i), the biorthogonality in (ii), the decrease of the L^{1.5} distance in (iii), the boundedness of ‖G_i‖_4 for the P2 test functions of (iii)
(1.47–1.50 while ‖ψ^+‖_4 grows from 1.8 to 8.0), and the algebra of Proposition 7.1 for N = 6 and N = 102. `code_blind_A/toy_iteration.py` runs the iteration of §3 for 60 blocks of the type (iii), with truncation in L^∞ in place of the correction into U: an admissible b_i was always found, the damaged mass σ_k reached 0 after 2–3 steps, and |(F,ψ_j)| ≥ 1.28a_j for all j at the end.

## 8. P5: literature

**Orthonormal, L^p-bounded systems.**
* [K81] S. V. Kislyakov, *Fourier coefficients of boundary values of functions analytic in the disc and in the bidisc*, Trudy Mat. Inst. Steklov 155 (1981), 77–94 (Russian original read). §2, Theorem 1 (p. 80): abstract scheme for an **orthonormal** system E in a Hilbert space ℋ and a Banach space X ⊂ ℋ with the property (𝒟_ω) (random sums split into a part bounded in X and a small part in ℋ).
  §3, Theorem 3 (p. 86): (𝒟_ω) holds for uniformly **bounded** orthonormal E if the functionals on X satisfy a weak type inequality; for U this inequality is due to Vinogradov (1976). So U is large for uniformly bounded orthonormal systems, as stated in [N97, Part 1].
* [K88] S. V. Kislyakov, *Fourier coefficients of continuous functions and a class of multipliers*, Ann. Inst. Fourier 38:2 (1988), 147–183. Part II, Theorem 4 (p. 173): X satisfies axiom A1 (‖f‖_p ≤ C‖f‖_{X*}^α‖f‖_2^{1−α} for some 1 < p < 2, 0 < α < 1), {φ_n} orthonormal and uniformly bounded in L^∞ (and a second system with exact values); conclusion: |∫fφ̄_n| ≥ |a_n|, ‖f‖_X ≤ const.
  End of subsection 1.3 (p. 176): "We could also demand only that the system {φ_n} in Theorem 4 be uniformly L^s-bounded for some s > 2." A1 for X = U follows by Hölder (between r < 1 and 2) from ‖M_{ℤ₊}f‖_r ≤ C_r‖f‖_{U*}, 0 < r < 1, quoted there on p. 153 from Vinogradov (1981), and its mirror image for ℤ₋. So the statement "essentially in Kislyakov (1988)" is correct; "essentially" because the L^s case is a remark without proof and A1 for U is not stated separately.
* [N97] F. L. Nazarov, *The Bang solution of the coefficient problem*. Part 1 proves, for **orthonormal** {ψ_j}: if the random sums split as g_A + h_A with ‖g_A‖_X ≤ A, ‖h_A‖_2 ≤ Δ(A) and ∫^∞Δ(A)A^{−1}dA < ∞, then X is large. With Khinchin's inequality and Lemma 2 this also gives the L^p-bounded orthonormal case for U. About non-orthogonal systems with (B) the text says: "it seems that the entire idea of 'minor corrections' fails".
* B. S. Kashin, A. A. Saakyan, *Orthogonal Series*, Ch. 9, Theorem 5: orthonormal systems bounded in L^p, p > 2, for the space C instead of U. (Quoted from P. G. Dodds, E. M. Semenov, F. A. Sukochev, Studia Math. 151 (2002), Prop. 2.3; I did not see the book.)

**Correction theorem.** [K79] S. V. Kislyakov, *Quantitative aspect of correction theorems*, Zap. Nauchn. Sem. LOMI 92 (1979), 182–191 (Russian original read): Theorem 1(a) (p. 183): f ∈ L^∞, 0 < ε < 1 ⇒ there is g ∈ U with m{f ≠ g} ≤ Cε, ‖g‖_U ≤ C log(1/ε)‖f‖_∞; Lemma 1 (p. 183) is the L² form used here. The norm of U there is the same as in the brief.
Carleson–Hunt: checked in the form (1.9) of A. M. Olevskii's survey *Modifications of functions and Fourier series*, Russian Math. Surveys 40:3 (1985), whose sketch of Vinogradov's inequality is the same argument as A1–A3 below, and in M. T. Lacey's survey arXiv:math/0307008 (§7 and Remark 8.1).

**Searched without finding P1, P2 or P3:** the works listed in one bibliographic database as citing [K88] (15) and Lust-Piquard's J. Funct. Anal. 149 (1997) paper on spaces of matrices (13), checked by title; the survey of plank theorems by Verreault (arXiv:2203.05540, §5.3); Saucedo–Tikhonov, arXiv:2503.14133 (smoothness spaces); Kulikov–Saucedo–Tikhonov, arXiv:2605.06025 (C(𝕋), sparse spectrum, exponentials only);
Dodds–Semenov–Sukochev (biorthogonal RUC systems, but the majorant theorem only for orthonormal ones); arXiv title/abstract queries and English and Russian web queries combining the coefficient problem or the de Leeuw–Kahane–Katznelson theorem with "biorthogonal", "minimal system", "Riesz sequence", "frame", "Bessel system", "uniformly convergent Fourier series". Not seen: the 1986 seminar notes of
Billard–Kwapień–Pełczyński–Samuel on biorthogonal systems of random unconditional convergence; an expert should be asked about them before a novelty claim is printed.

**General Bessel systems and U.** The only statement found is the Proposition in [N97, Part 3]: for (B) and ∫|ψ_j| ≥ β, |(F,ψ_j)| ≥ a_j is solvable in U if Σa_j²|log a_j|^γ < ∞ for some γ > 2. It covers all systems of P1–P3 (the L¹ lower bound holds by §7), but with a logarithmic loss, so it does not imply P1, P2 or P3.

**Verdict P5: VALID as far as I can tell.** All statements found for U without such a loss require an orthonormal system that is bounded in some L^p, p > 2. New compared with them: non-orthogonal systems (P3), systems unbounded in every L^p, p > 2 (P2, already for n = 1), and blocks whose functions are not separated in L^q (P2, n ≥ 2). The method is the classical one: [K81], [K88] and [N97, Part 1] with the random sum Σε_jb_jψ_j replaced by Σε_ib_iG_i.
The only new device is the choice (3.1) of b_i that is good for both signs and for all functionals of the block. The novelty should be described as modest.

## 9. Suggested changes to the statements (none is needed for correctness)

1. P1: drop n from the hypotheses and from C (Remark 3.1), or state P1 in the form (β) of Remark 5.1, which contains P2 and P3.
2. P2: say that (B) is not assumed; it holds for n^{−1/2}ψ_j.
3. P3: say that q < 2 is essential (§7) and that ρ ≤ 1 is automatic.
4. P4: one can add that the system in (i) may be taken orthonormal, and that P2 and P3 are independent of each other.
5. P5: cite also [K81] (bounded orthonormal systems, abstract scheme), [N97, Part 1] and Kashin–Saakyan (space C), and mention Proposition 7.1 or a similar example to make clear what is not covered.

## Appendix A. Proof of Lemma 1 from the Carleson–Hunt theorem in L²

C denotes absolute constants, P_{≥m} = S_{[m,∞)}, P_{≤m} = S_{(−∞,m]}.

**A1.** ‖sup_{m∈ℤ}|P_{≤m}f| ‖_2 ≤ C‖f‖_2 for f ∈ L². *Proof.* Let f be a trigonometric polynomial of degree ≤ l and k ≥ l. For N ≥ 0, S_{−N,N}(e^{ikx}f) = e^{ikx}S_{−N−k,N−k}f = e^{ikx}P_{≤N−k}f, and N − k runs through all integers ≥ −k; for m < −l, P_{≤m}f = 0. So the claim is (CH) for e^{ikx}f. For f ∈ L² and a finite set of m approximate f in L² by polynomials; then use monotone convergence. ∎

**A2 (weak type).** Let f_m ∈ L², m in a finite set of integers, w = Σ_m|f_m|, T(f) = Σ_mP_{≥m}f_m. Then μ{|T(f)| > λ} ≤ C‖w‖_1/λ for all λ > 0.

*Proof.* Let λ > ‖w‖_1 (otherwise the claim is trivial). Let {Q} be the maximal dyadic arcs with μ(Q)^{−1}∫_Qw > λ. They are disjoint, λ < μ(Q)^{−1}∫_Qw ≤ 2λ, w ≤ λ a.e. outside Ω = ∪Q, μ(Ω) ≤ ‖w‖_1/λ. Let g_m = f_m outside Ω, g_m(x) = e^{imx}μ(Q)^{−1}∫_Qf_m(y)e^{−imy}dμ(y) for x ∈ Q, and b_m = f_m − g_m. Then Σ_m|g_m| ≤ 2λ,
∫Σ_m|g_m| ≤ ‖w‖_1, ∫Σ_m|b_m| ≤ 2‖w‖_1, and ∫_Qb_m(y)e^{−imy}dμ(y) = 0 for all Q and m.
*Good part.* For h ∈ L², |(T(g),h)| = |Σ_m∫g_mP_{≤−m}h dμ| ≤ ‖Σ_m|g_m| ‖_2‖sup_m|P_{≤m}h| ‖_2 ≤ C(2λ‖w‖_1)^{1/2}‖h‖_2 by A1. So ‖T(g)‖_2² ≤ Cλ‖w‖_1 and μ{|T(g)| > λ/2} ≤ C‖w‖_1/λ.
*Bad part.* Let Q* be the arc with the center y_Q of Q and three times its length (Q* = 𝕋 if 3μ(Q) ≥ 1), Ω* = ∪Q*, μ(Ω*) ≤ 3‖w‖_1/λ. By Abel summation, for almost all x ∉ Q*
P_{≥m}(b_m1_Q)(x) = e^{imx}∫_Qb_m(y)e^{−imy}(1 − e^{i(x−y)})^{−1}dμ(y) = e^{imx}∫_Qb_m(y)e^{−imy}[(1 − e^{i(x−y)})^{−1} − (1 − e^{i(x−y_Q)})^{−1}]dμ(y).
For x ∉ Q* and y ∈ Q the bracket is at most Cμ(Q)|x − y_Q|^{−2} in absolute value, and the integral of this over 𝕋∖Q* is ≤ C. So ∫_{𝕋∖Q*}|P_{≥m}(b_m1_Q)|dμ ≤ C∫_Q|b_m|dμ. Since b_m = Σ_Qb_m1_Q in L², summation over Q and m gives ∫_{𝕋∖Ω*}|T(b)|dμ ≤ 2C‖w‖_1, and Chebyshev's inequality finishes the proof. ∎

**A3 (Vinogradov's inequality).** For φ ∈ L² let ‖φ‖_* = sup{|(g,φ)| : g a trigonometric polynomial, ‖g‖_U ≤ 1}. Then μ{|φ| > λ} ≤ C‖φ‖_*/λ for all λ > 0.

*Proof.* Let 𝒯_N be the space of polynomials of degree ≤ N. For g ∈ 𝒯_N, ‖g‖_U = max_{−N≤m≤n≤N}‖S_{m,n}g‖_∞, so g ↦ (S_{m,n}g)_{−N≤m≤n≤N} is an isometric embedding of (𝒯_N,‖·‖_U) into a finite ℓ^∞-sum of copies of C(𝕋). By the theorems of Hahn–Banach and F. Riesz there are complex measures ν_{m,n} with Σ‖ν_{m,n}‖ ≤ ‖φ‖_* and (g,φ) = Σ_{m,n}∫S_{m,n}g dν_{m,n}
for g ∈ 𝒯_N. With g = z^k, |k| ≤ N, this says S_{−N,N}φ = Σ_{m,n}S_{−n,−m}ν_{m,n}. Hence F_r*S_{−N,N}φ = Σ_{m,n}(P_{≥−n} − P_{≥−m+1})(F_r*ν_{m,n}), and ‖F_r*ν‖_1 ≤ ‖ν‖. Collect the terms with equal −n, and those with equal −m+1, and apply A2 twice: μ{|F_r*S_{−N,N}φ| > λ} ≤ C‖φ‖_*/λ. Let r → ∞ (uniform convergence), then N → ∞ (convergence in measure). ∎

**A4.** For φ ∈ L², ‖φ‖_2 ≤ 1, 0 < δ ≤ 1/2: ‖φ‖_1 ≤ δ + C log(1/δ)‖φ‖_*.
*Proof.* ‖φ‖_1 = ∫_0^∞μ{|φ| > λ}dλ ≤ δ/2 + ∫_{δ/2}^{2/δ}C‖φ‖_*λ^{−1}dλ + ∫_{2/δ}^∞λ^{−2}dλ = δ + C‖φ‖_*log(4/δ²), and log(4/δ²) ≤ 4log(1/δ). ∎

**A5 (duality).** Let R = C log(1/δ) with the constant of A4 and 𝒦 = {g a trigonometric polynomial : ‖g‖_U ≤ R}; 𝒦 is convex and e^{iα}𝒦 = 𝒦. Let ‖f‖_∞ ≤ 1 and suppose d = dist_{L²}(f,𝒦) > δ. Let g_0 be the point of the L² closure of 𝒦 nearest to f and φ = (f̄ − ḡ_0)/d, ‖φ‖_2 = 1. Then Re(g − g_0,φ) ≤ 0 for g ∈ 𝒦, so Re(g_0,φ) ≥ sup_{g∈𝒦}Re(g,φ) = R‖φ‖_*, and
Re(f,φ) = d + Re(g_0,φ) > δ + R‖φ‖_*. But Re(f,φ) ≤ ‖φ‖_1 ≤ δ + R‖φ‖_* by A4, a contradiction. So d ≤ δ, and there is g ∈ 𝒦 with ‖f − g‖_2 ≤ 2δ. Replace δ by δ/2 (log(2/δ) ≤ 2log(1/δ)), and g by Re g for real f. This is Lemma 1. ∎
