Curated by Paata Ivanisvili

# Hostile audit A — `targets/sparse-information-loss/constructor_A.md` (N028)

Tuesday 22 December 2026, 01:06–02:10 PT.

**Object:** `constructor_A.md`, md5 8eec5c6097d149879e86f431f19c9113 (01:08 PT). I began with the version of 01:05 PT (md5 3828130b85115127968db2355c1c1231). The differences (a self-contained proof of Theorem 6, the references [Nie] and [Rut16]) were checked too.

## 1. Result

**No fatal error. Every proof is complete and correct.** The required fixes concern the text around the theorems, not the proofs.

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem 1 (class as a whole) | VALID | known in substance, see 3.1 |
| Theorem 1′ (measures, every point) | VALID | routine extension, not found in print |
| Proposition 1 (difference = paraproducts) | VALID | routine (David–Journé), not found in print |
| Theorem 2 (martingale transforms) | VALID | new as far as I can tell |
| Theorem 3 (a)–(e) | VALID | new as far as I can tell; for the Hilbert transform alone known |
| Proposition 4 (mean oscillations) | VALID | new as far as I can tell |
| Theorem 4, upper bound and sharpness | VALID WITH FIXES (interpretation, F1, F2) | new as far as I can tell |
| Theorem 5 (one weight, logarithm) | VALID | new as far as I can tell |
| Theorem 6 (maximal function) | VALID | two-weight form not found in print; the dyadic case is a short stopping time argument |
| Sections 1, 10, 11, 13 (discussion, sheet text) | VALID WITH FIXES (F1–F6) | |

**N028 is not solved by this. It is a partial answer** (Section 2).

**Two additions of mine, not audited by anyone.** Do not use them before a second check.
- **Supplement A.** The linear order in r of Theorem 4 belongs to the normalization by the Dini integral. For operators with a fixed Hölder modulus t^δ the loss can be at least c·2^{δr}.
- **Supplement B.** For the Hilbert transform alone, on one weight, the loss can be a power of [w]_{A₂}, not only a logarithm. This concerns the question that the report leaves open.

## 2. Does this answer the question of N028?

**No.** The question ("How much information will be lost on this way?") fixes neither the operators, nor the inequalities, nor the way to measure the loss. No theorem can solve it as posed. The report fixes these three things in several ways and proves a sharp statement each time.

| Reading | Answer | Value for the question |
|---|---|---|
| All Calderón–Zygmund operators against all sparse operators | nothing is lost (Theorem 1) | Low. It follows from the authors' own Theorem 13.2 and one remark. They write that the fit is "not perfectly tight", so they had something else in mind. |
| All operators with T1 = T\*1 = 0 against sparse operators | two weights: a real loss; one weight: exactly a logarithm (Theorems 3–5) | High. This is new, and "tight up to a logarithm" is a good precise form of "pretty tight but not perfectly tight". |
| One operator, for instance H | not answered in the report | This is what most readers will think of first. |

**What a sceptical reader would say**
1. "You chose the questions that you answer."
2. "Theorem 1 is folklore. The class contains positive operators that look like sparse operators, so of course nothing is lost."
3. "That a singular integral can be bounded when sparse operators are not has been known since 2011 (Reguera–Scurry; Lacey–Sawyer–Uriarte-Tuero)." The new part is one pair of weights for all operators at once.
4. "The logarithm in Theorem 4 comes from your normalization." This is correct, see Supplement A.
5. "What about H on one weight?" The report has no answer. The known bound is ‖𝒜_S‖ ≤ C‖H‖² [Nie, Theorem A]. Supplement B shows that no logarithmic bound can hold.
6. "You compare with all sparse families. The pointwise domination chooses the family for each f, so it keeps more information." This is correct. The report measures the loss of uniform bounds.

**Recommendation:** record N028 as "partial answer". Theorem 5 is the best single sentence for the sheet. If Supplement B is confirmed, the picture is much more complete: a logarithm for the class, a power for H alone.

## 3. What was checked

All of Sections 3–8 was read line by line. Every constant that matters, every use of (1.1) and every exchange of sums was recomputed.

### 3.1. Monotone inequalities and Theorem 1

- **Is the definition natural?** Yes. (M1) and (M3) are exactly what is needed to transport a pointwise bound. (M2) is needed because sparse operators see only |f|. All weighted strong, weak and modular inequalities are covered. The examples satisfy (M3).
- **Is Theorem 1 trivial?** Given this definition, it is a formal consequence of two pointwise dominations: |T f| ≤ C Σ𝒜_{S_j}|f| ([LN, Theorem 13.2], constants and hypotheses checked at the source) and 𝒜_S|f| ≤ C T_S|f| with a positive smooth operator T_S (Lemma 1, correct). So it is the known two-sided domination in disguise. Lacey stated the consequence for L^p(σ) → L^p(w) in 2013 [L13, Theorem D].
- **What is outside?** Inequalities that use cancellation of f (H¹ → L¹) or are not monotone (BMO), and sharp constants.
- Lemma 1: size, smoothness, weak type and the passage to the lattices of the cubes 3Q are correct. Theorem 1′: both ranges of cubes in (a), and (b), (c), are correct.

### 3.2. The weights of Theorem 3

- **Positivity, local boundedness:** correct (gluing function τ, Lemma 5).
- **Lower bound (4.5):** correct. The averages over all N+1 cubes of a chain are equal, and K = 2^{nN} levels compensate the small measure of P_N.
- **Uniformity over all T:** this is Proposition 2, and it holds.
  - T1 is used only in Step 2, for the constant part of f. This part costs 1/K per level, and there are K levels.
  - The other parts are orthogonal in L²(σ), also where σ vanishes; if σ(G) = 0 for one cell, then h_P = 0.
  - (5.4) is correct for cells next to G and for cells in the core.
  - (5.6) is correct: the coefficient of δ_G² is a^{-i}|G|Σ_{l≥1}a^{-3l/2}.
- **Proposition 3, (c), (d), (e), Proposition 4:** correct. In (d) the use of T\* is legitimate, since 𝒦₀ is closed under adjoints.
- **Independent confirmation** (dimension 1, dyadic): by the theorem of Nazarov, Treil and Volberg, uniform boundedness of all martingale transforms is equivalent to four conditions. I computed them exactly for all K levels, N ≤ 11. They stay bounded (1.0; 0.42 and 4.0; 5.1 and 1.7), and the testing constant of the sparse operator is about 0.35(N+1)².

### 3.3. Theorem 4

- **Lemma 6** is correct. The three exceptional sets are disjoint, so two points x, y are both good for at least one k. The kernels have the modulus C min(1, 2^{q+2}t), with Dini integral C(1+q).
- **Cases (i) and (ii)** are correct, also for infinite families.
- **Sharpness** is correct for the class 𝒦₀ as it is defined.
- **Interpretation:** see F1, F2 and Supplement A.

### 3.4. Theorems 5 and 6

- **Lemma 7** is correct: only the mean of the coefficients over the shifts matters, and the kernel is Lipschitz with a constant C_n.
- **Lemma 8** is correct: E_{k+1} − E_k uses disjoint sets of cubes for different k; the proportion of good shifts is at least 3/4; d_{k−1} ≥ λ_k/2.
- **Theorem 6:** the new proof (maximal cubes, Carleson embedding) is correct.
- **Theorem 5 (a):** Step 3 is correct (at most 2 + log₂(A/a) classes; 2^k|R_i| ≤ 8σ_F w(R_i)).
- **Theorem 5 (b):** admissibility with C₀ = 3^n+3, w ≤ K²w_N + Kv_N, and (8.5) for all positions of R are correct. The four conditions of 3.2, divided by 4^N, stay bounded for N ≤ 11, and the sparse testing constant is about 0.17(N+1)².
- **Robustness:** Theorem 5 stays true with the same order for every fixed Hölder modulus, because Lemma 7 gives Lipschitz kernels.

## 4. Supplement A: the order in Theorem 4 depends on the normalization

*Auditor's result, not audited.*

Let ω be nondecreasing and subadditive on (0,1], ∫₀¹ω(t)dt/t ≤ 1. Let 𝒦(ω) be the set of all T with ‖T‖_{L²→L²} ≤ 1, C_K ≤ 1, modulus ω in both variables and ‖T1‖_* ≤ 1.

> **Claim.** There is C = C(n) such that for all integers r ≥ 4 and m ≥ 4 with mω(C2^{-r}) ≤ 1 there are bounded weights σ, w with bounded support and a 3/8-sparse family 𝒮 of dyadic cubes that satisfies (i) of Theorem 4 with r+2 and (ii) with n(r+1), such that ‖T‖_{σ→w} ≤ C for all T ∈ 𝒦(ω), and ‖𝒜_𝒮‖_{σ→w} ≥ m/C.

For ω(t) = δt^δ one can take m = c(n,δ)2^{δr}. So for a fixed Hölder modulus the loss is at least c·2^{δr}. Lemma 6 gives the upper bound C/ω(2^{-C(Λ)r}), which is also exponential in r. For the Dini normalization ω(2^{-r}) ≤ C/r, and one recovers m ≈ r.

**Construction.** a = 4^n, K = 2^{nm}. For P = p+[0,ℓ)^n let o = p+(ℓ/4)**1**, D₁ = P and D_i = o+[−2^{-i}ℓ, 2^{-i}ℓ)^n for 2 ≤ i ≤ m. D_i is the union of the 2^n dyadic cubes Q_i^e = o − 2^{-i}ℓe + [0,2^{-i}ℓ)^n, e ∈ {0,1}^n.
- Core C(P) = D_m. Target E_P = o+[0,2^{-m-1}ℓ)^n.
- Cells 𝒢(P): dyadic cubes of side 2^{-r}ℓ in D₁∖D₂, and of side 2^{-r-i}ℓ in D_i∖D_{i+1}, 2 ≤ i < m.
- G°, the tree 𝒫₀,…,𝒫_K and the shells are as in Section 4.1.
- σ = a^j on C(P) for P ∈ 𝒫_j, j < K; σ = a^K on 𝒫_K; σ = 0 elsewhere. w = a^{-j} on E_P for P ∈ 𝒫_j, j < K; w = 0 elsewhere.
- 𝒮 consists of all P and Q_i^e(P), 2 ≤ i ≤ m, P ∈ 𝒫_j, j < K.

As in (4.3), σ(G) = a^j|G| for every cell. Hence σ has the average a^j on P and on every Q_i^e. A cube G° with G ⊂ D_i∖D_{i+1} lies in a Q_i^e, and the ratio of sides is 2^{r+2}; the other ratios are 2 and 4. The family is 3/8-sparse as in 4.3. Since |C(P)| = 2^n|P|/K, we have Σ_{𝒫_j}|P| = a^{-j}(1−2^n/K)^j.

**Lower bound.** E_P lies in the m cubes P, Q₂⁰,…,Q_m⁰. As in (4.5), ∫(𝒜_𝒮σ)²w ≥ m²2^{-n(m+1)}Σ_{j<K}(1−2^n/K)^j ≥ c_nm², and σ(Q₀) = 1.

**Upper bound.** Let T ∈ 𝒦(ω). In (5.1) the shells do not contribute. The core is estimated as in Step 1.

*Geometry.* For y ∈ G ∈ 𝒢(P): (a) ℓ_G ≤ 2^{2−r}|y−o|, (b) |y−o| ≤ 2^rℓ_G.

*Cells of P, x ∈ E_P.* Here |x−o| ≤ ½|y−o|, so |x−y| ≥ ½|y−o| ≥ 2ℓ_G. Let m_G, |m|_G be the averages of fσ, |f|σ over G, and F_P = Σ|m|_G**1**_G. By the smoothness in y,

|T(fσ**1**_{P\*})(x) − T(Σm_G**1**_G)(x)| ≤ C_nω(2^{2−r})∫_{P\*}|y−o|^{-n}F_P dy ≤ C_n m ω(2^{2−r}) max_i⟨F_P⟩_{D_i} ≤ C_na^j([|f|]_{P\*} + M(D_P|f|)(x)).

Moreover T(Σm_G**1**_G) = a^jT(D_Pf) + a^j[f]_{P\*}(T**1**_P − T**1**_{D_m}), and the last two functions are bounded on E_P by Lemma 2 with θ = 1/4. With σ(G) = a^j|G| and a^j|E_P| ≤ 2σ(P\*)/K one concludes as in Step 2.

*Ancestors.* Let R ∈ 𝒫_i, G ∈ 𝒢(R), x ∈ G°, y ∈ G′ ∈ 𝒢(R), G′ ≠ G. Then |x−y| ≥ ℓ_G/4, and (a), (b) give

ℓ_{G′} ≤ 2^{2−r}(|x−o|+|x−y|) ≤ 4ℓ_G + 2^{2−r}|x−y|.  (\*)

- *Near cells*, dist(x,G′) < ℓ_{G′}. By (\*) and the same inequality with G, G′ exchanged, ℓ_{G′} ≤ 6ℓ_G and ℓ_G ≤ 5ℓ_{G′}. There are at most C_n of them. By the size of the kernel each contributes at most C_n|m|_{G′} ≤ C_n inf_G MF_R, for fσ**1**_{G′} and for m_{G′}**1**_{G′}.
- *Other cells.* We use cancellation. By (\*), ℓ_{G′}/|x−y| ≤ 8max(ℓ_G/|x−y|, 2^{-r}), and the second number is the larger one only if |x−y| ≥ 2^rℓ_G. The first part is at most C_n inf_G MF_R as in Lemma 3. The second part is at most C_nω(C2^{-r}) times the sum over at most m+1 dyadic shells, since 2^rℓ_G ≥ 2^{1−m}ℓ. So it is at most C_n inf_G MF_R.
- The function fσ**1**_{C(R)} vanishes on G; Lemma 3 applies.

So (5.4) holds with δ_G² = |G|^{-1}∫_G(|TF̃_R|² + (MF_R)² + |T(fσ**1**_{C(R)})|² + (M(fσ**1**_{C(R)}))²), where F̃_R = Σm_{G′}**1**_{G′}, and Σ_{𝒢(R)}δ_G²|G| ≤ C_na^i∫_R|f|²dσ. The proof of (5.6) uses only |G°| = |G|/a. With |E_P| ≤ |P|/K one concludes as in Step 4. ∎

**Numerical check** (`hilbert_check.py`): for H and m = 2^r, r = 3, 4, 5, the norm on this pair is 2.11, while the sparse sum is 8, 16, 32. For m ≫ 2^r the mean of |Hσ| on the targets grows like 1.07 + 0.25·m/2^r.

**One operator, two weights.** For H alone no bound in terms of r exists. In the known example [RS, Section 6], [LSU12, Section 10], γ is the Cantor measure and λ has the mass (2/9)^k at the zero of Hγ in the middle gap of each Cantor interval I of generation k. H is bounded from L²(γ) to L²(λ). The Cantor intervals form a sparse family with ratio 3 and two children each, and ∫(𝒜_𝒮γ)²dλ ≥ Σ_k 2^k(9/4)^k(2/9)^k = ∞. So for one operator more is lost than T1 and T\*1 (compare Theorem 6).

## 5. Supplement B: the Hilbert transform alone, one weight

*Auditor's result, not audited.* Hf(x) = p.v.∫f(y)(x−y)^{-1}dy.

> **Claim.** For every N ≥ 1 there are a weight w on ℝ, bounded and bounded away from 0, and a 7/8-sparse family 𝒮 of dyadic intervals such that cN³ ≤ [w]_{A₂} ≤ CN³, ‖H‖_{L²(w)} ≤ CN^{3/2}, ‖𝒜_𝒮‖_{L²(w)} ≥ cN² and ‖M‖_{L²(w)} ≥ cN².

So ‖𝒜_𝒮‖_{L²(w)} ≥ c[w]_{A₂}^{1/6}‖H‖_{L²(w)}, and the same for M. The trivial bound in the other direction is C[w]_{A₂}^{1/2}. The exponent 1/6 is not optimized; the numbers suggest 1/4 for other parameters. Theorem 5 therefore fails for H in place of 𝒦₀, and in [Nie, Theorem A] the square cannot be replaced by a power below 4/3.

**Construction.** 𝒞₀ = {[0,1)}. I = [p,p+ℓ) ∈ 𝒞_k has the children I₁ = [p+ℓ/4,p+5ℓ/16) and I₂ = [p+3ℓ/4,p+13ℓ/16) in 𝒞_{k+1}, k < N. So |I| = 16^{-k}. Z_I = I∖(I₁∪I₂). Let γ be the measure with γ(I) = 2^{-k} for I ∈ 𝒞_k and constant density 8^N on the intervals of 𝒞_N. Then γ(I)/|I| = 8^k.

*The points ζ_I.* On [p+3ℓ/8,p+5ℓ/8], Hγ is decreasing. The parts of γ in I₁, I₂ give at least (8/3)8^k at the left end and at most −8^k at the right end. The rest gives at most Σ_{l≤k}2^{-l}16^l/7 ≤ 0.17·8^k. So Hγ has exactly one zero ζ_I there. Let η = (32√N)^{-1} and J_I = (ζ_I−ηℓ, ζ_I+ηℓ).

*The weight.* w = 1/σ with σ = 8^N on 𝒞_N; σ = N^{-2}8^k on Z_I∖J_I and σ = ηN^{-3}8^k on J_I for I ∈ 𝒞_k, k < N; σ = N^{-2} off [0,1).

Let ρ = 8^k on Z_I, ρ = 1 off [0,1), ρ = 0 on 𝒞_N; v = 1/ρ where ρ > 0, v = 0 on 𝒞_N; λ = η^{-1}8^{-k} on J_I, λ = 0 elsewhere; w₃ = 8^{-N} on 𝒞_N. Then σ ≤ γ+N^{-2}ρ and w ≤ N³λ+N²v+w₃. By (1.1), ‖H‖²_{L²(w)} ≤ CN³ follows from

(B1) ‖H‖_{γ→λ} ≤ C; (B2) ‖H‖²_{γ→v} ≤ CN, ‖H‖_{γ→w₃} ≤ C; (B3) ‖H‖²_{ρ→λ}, ‖H‖²_{ρ→v}, ‖H‖²_{ρ→w₃} ≤ CN².

*Notation.* For I ∈ 𝒞_k let I^{(l)} ∈ 𝒞_l, l ≤ k, be its ancestors and I′^{(l)} the other child of I^{(l−1)}. For x ∈ I: |x−y| ≥ 7·16^{-l} if y ∈ I′^{(l)}, and |x−y| ≥ (3/16)16^{-l} if y ∉ I^{(l)}, l < k.

**(B1).** This is the only place where the zeros are used. Let [f]_Q be the mean of f with respect to γ. For Q ∈ 𝒞_j, j < N, let Δ_Qf = Σ_i([f]_{Q_i}−[f]_Q)**1**_{Q_i}; for Q ∈ 𝒞_N let Δ_Qf = (f−[f]_Q)**1**_Q. These functions are orthogonal with mean 0. Put δ_Q = ‖Δ_Qf‖_{L²(γ)} and e_Q² = Σ_{Q′⊂Q}(|Q′|/|Q|)δ_{Q′}². Then Σ_Qe_Q² ≤ C‖f‖².

If x has distance at least c|Q| from Q₁∪Q₂ (from Q, if Q ∈ 𝒞_N), then
|∫_Q(f−[f]_Q)(x−y)^{-1}dγ| ≤ C8^jγ(Q)^{-1/2}e_Q.  (\*\*)
Indeed, by the mean value 0 the term with Q′ ⊂ Q is at most C|Q′||Q|^{-2}γ(Q′)^{1/2}δ_{Q′}; use the Cauchy–Schwarz inequality and Σ_{Q′⊂Q}(|Q′|/|Q|)γ(Q′) ≤ Cγ(Q).

Let x ∈ J_I, I ∈ 𝒞_k, c = [f]_I. Then H(fγ)(x) is the sum of three parts.
- cHγ(x). Since Hγ(ζ_I) = 0 and |(Hγ)′| ≤ C8^k/|I| on J_I, it is at most C|c|η8^k.
- ∫_I(f−c)(x−y)^{-1}dγ, estimated by (\*\*).
- Σ_{l=1}^k∫_Q(f−c)(x−y)^{-1}dγ with Q = I′^{(l)}. By (\*\*), by |∫_Q(x−y)^{-1}dγ| ≤ 8^l and by telescoping [f]_Q−c, the l-th term is at most C8^lΣ_{i=l−1}^{k−1}u_i, where u_i = γ(I^{(i)})^{-1/2}e_{I^{(i)}}. Here e_Q ≤ 4e_{I^{(l−1)}} was used.

Together |H(fγ)(x)| ≤ C(η8^k|[f]_I| + Σ_{i≤k}8^iu_i). We have λ(J_I) = 2·8^{-2k}γ(I). The first terms contribute at most Cη²Σ_{k<N}Σ_{𝒞_k}γ(I)|[f]_I|² ≤ Cη²N‖f‖² ≤ C‖f‖². For the second ones, (Σ_{i≤k}8^iu_i)² ≤ C8^kΣ_{i≤k}8^iu_i², and after summation the coefficient of e_Q², Q ∈ 𝒞_i, is at most C8^i2^iΣ_{k≥i}2^{k−i}2^{-k}8^{-k} ≤ C. ∎

**(B2).** Let x ∈ I ∈ 𝒞_k. Then
Σ_l|H(fγ**1**_{I′^{(l)}})(x)| ≤ CΣ_{l<k}8^l[|f|]_{I^{(l)}}.  (\*\*\*)
- *v on Z_I.* ∫_{Z_I}|H(fγ**1**_{I_i})|²dx ≤ C8^k∫_{I_i}|f|²dγ: if k+1 < N, then γ lies in I_i at a distance ≥ c16^{-k} from Z_I; if k+1 = N, use the L²(dx) bound. With v = 8^{-k} the sum over all I is at most CN‖f‖². The square of (\*\*\*) is at most C8^kΣ_{l<k}8^l[|f|]²_{I^{(l)}}, and v(Z_I) ≤ 128^{-k}; summation gives CΣ_lΣ_{𝒞_l}γ(Q)[|f|]_Q² ≤ CN‖f‖².
- *v off [0,1).* |H(fγ)(x)| ≤ C(1+|x|)^{-1}∫|f|dγ.
- *w₃.* On I ∈ 𝒞_N the L²(dx) bound gives ∫_I|f|²dγ for fγ**1**_I. The rest is (\*\*\*) with k = N; summation gives CΣ_l8^{l−N}‖f‖². ∎

**(B3).** Only the size of the kernel and the L²(dx) bound are used. Let Φ_Q² = ∫_Q|f|²ρ. For Q ∈ 𝒞_l, ρ(Q) ≤ N2^{-l}.
- *Distant parts.* Let x ∈ I ∈ 𝒞_k. The parts of fρ on I′^{(l)}, l ≤ k, on Z_{I^{(l)}}, l ≤ k−2 (l ≤ k−1 if x ∈ J_I), and off [0,1) if k ≥ 1, contribute at most CN^{1/2}Σ_{l<k}128^{l/2}Φ_l, with Φ_l = Φ_{I^{(l)}} for l ≥ 1 and Φ₀ = ‖f‖. The square is at most CN128^{k/2}Σ_{l<k}128^{l/2}Φ_l². The masses λ(J_I), v(Z_I) and w₃(I) (k = N) are at most 2·128^{-k}. Since 2 < 128^{1/2}, summation over I and k gives CNΣ_lΣ_{𝒞_l}Φ_Q² ≤ CN²‖f‖².
- *Near parts, λ.* On Z_I: L²(dx) gives η^{-1}∫_{Z_I}|f|²ρ. On I₁∪I₂: the distance is at least |I|/32, which gives CN^{1/2}128^{k/2}Φ_I, and after integration CNΦ_I². The sum over I is at most CN²‖f‖².
- *Near parts, v on Z_I.* On Z_I, Z_{I^{(k−1)}} (or the complement of [0,1) if k = 0) and Z_{I_i} the densities are comparable with 8^k, and L²(dx) gives C∫|f|²ρ. The part on I_i∖Z_{I_i} has distance ≥ c16^{-k} from Z_I and gives CNΦ_I². Off [0,1) the argument is the same.
- *Near parts, w₃.* The part on Z_{I^{(N−1)}}: L²(dx). ∎

**Sparse and maximal operators.** 𝒮 = ∪_{k<N}𝒞_k, E_I = Z_I, |Z_I| = 7|I|/8. On J_I both 𝒜_𝒮(σ**1**_{[0,1)}) and 2M(σ**1**_{[0,1)}) are at least γ(I)/|I| = 8^k. As w(J_I) = 2N³128^{-k}, the integral of the square with respect to w is at least cΣ_{k<N}2^k64^kN³128^{-k} = cN⁴, and σ([0,1)) ≤ 1+N^{-1} ≤ 2.

**[w]_{A₂}.** For I ∈ 𝒞_k: σ(I) ≤ 2·2^{-k} and w(I) ≤ CN³128^{-k}, so ⟨σ⟩_I ≤ 2·8^k, ⟨w⟩_I ≤ CN³8^{-k}. Let R ⊂ [0,1) be an interval and I ∈ 𝒞_k the smallest tree interval that contains it. If k = N, then σ, w are constant on R.
- If k < N and |R| ≥ |I|/128, the bounds for I give CN³.
- If |R| < |I|/128, then R does not meet both J_I and a child of I.
  - If it meets no child, then ⟨σ⟩_R ≤ N^{-2}8^k and ⟨w⟩_R ≤ η^{-1}N³8^{-k}, so the product is at most CN^{3/2}.
  - If it meets a child I_i, then R∩I_i lies near an end of I_i, where σ = N^{-2}8^{k+1}, or σ = 8^N if k+1 = N. So ⟨σ⟩_R ≤ 8·8^k and ⟨w⟩_R ≤ N²8^{-k}.
- Intervals that are not contained in [0,1) are treated in the same way.

From below take R = [0,1). ∎

**Numerical check** (`hilbert_one_weight.py`, N ≤ 7): ‖H‖_{γ→λ} = 5.74–5.76 for all N. ‖H‖²_{L²(w)}/N³ decreases to 70, [w]_{A₂}/N³ is about 14, and ‖𝒜_𝒮(σ**1**)‖²/N⁴ about 2.7. The ratio of the sparse operator to H grows like √N. With N, N² in place of N², N³ the behaviour is the same, which suggests the exponent 1/4.

## 6. Literature

Opened at the cited places, statements correct: [LN] (Definitions 6.1, 6.2, Lemmas 6.3, 6.6, Theorems 3.1, 13.2, Sections 8, 14), [L13, Theorem D], [Ler13b, Theorem 1.1], [RS, Theorem 1.9], [LSU12, Theorem 10.1], [HM], [Kak, Proposition 1.8], [Li, Theorem 1.2], [Ler26], [DiP], [CLR] and [Cen] (introductions), [Tre, Theorem 2.1], [Nie, Theorems 1.2 and A], [NTV]. The bibliographic data were compared with Crossref where available.

Also examined (introductions, and a search for the relevant terms in the text), no overlap with the claims:
- Beznosova–Chung–Moraes–Pereyra, arXiv:1602.02084. It compares two-weight bounds for paraproducts, martingale transforms and M, but contains no example of this kind.
- Lai–Treil; Bickel–Culiuc–Treil–Wick; Kakaroumpas–Treil; Domelevo–Petermichl–Treil–Volberg; Conde-Alonso–Rey; Culiuc–Di Plinio–Ou.
- Chung, arXiv:2611.20497 (growth of paraproducts in [w]_{A₂}); Wu, arXiv:2612.24322 (two-weight bumps).

**A remark in print that seems to contradict Theorem 5.** Pérez, Treil and Volberg (arXiv:1006.2630, after Theorem 2.1) write that for all "interesting" operators [w]_{A₂} ≤ c‖T‖_{L²(w)}. Then nothing could be lost on one weight. As it stands this is false: for w = 1 on (−∞,0) and w = Q on (0,∞), [w]_{A₂} ≥ Q/4, but ‖T‖_{L²(w)} ≤ Q^{1/2}‖T‖_{L²}. So there is no conflict.

**Novelty.** I found no earlier source for Theorems 2–5, Proposition 4 and the two supplements. An expert would expect Theorem 2 from the Nazarov–Treil–Volberg conditions, since these see only differences of averages; I did not find it written down.

## 7. Required fixes

- **F1, Section 10.** Old: "In the two-weight $L^2$ problem the loss for a sparse family is exactly of the order of the logarithm of the largest ratio of consecutive cubes, or of the largest number of children (Theorem 4)". This is an upper bound for each family, attained for some families. New: "In the two-weight $L^2$ problem, measured against $\mathcal K_0$, the loss for a sparse family is at most of the order of the logarithm of the largest ratio of consecutive cubes, or of the largest number of children, and for some families and weights it is of this order (Theorem 4)".
- **F2, Section 1 (item 3), Section 10 (open point 1), sheet.** Say that the order 1+r belongs to the normalization by the Dini integral. If Supplement A is confirmed, replace open point (1) by it.
- **F3, Section 1 (item 2) and Section 10.** "What is lost is the cancellation $T1$, $T^*1$" and "For individual operators the information in $T1$ and $T^*1$ is lost" are true for classes only. For one operator more is lost: H can be bounded when M is not, which is impossible for the class 𝒦₀ by Theorem 6. New: "Between the class of all operators and the class $T1=T^*1=0$ exactly the information in $T1$, $T^*1$ is lost; for one operator more can be lost."
- **F4, Section 10 (open point 2).** For two weights the loss for H alone is infinite, already for families with ratio 3 (end of Section 4 above). Open is the case of one weight. If Supplement B is confirmed, quote it.
- **F5, Section 11 and sheet.** Theorem 1: "known in substance: a formal consequence of [LN, Theorem 13.2] and of the remark that smoothed sparse operators are Calderón–Zygmund operators".
- **F6, sheet.** "We propose the following answer" → partial answer. State that the constants depend on n and on the Carleson constant, and that the martingale transforms belong to the lattice of 𝒮. Add the remark on arXiv:1006.2630 to Section 11.

## 8. Text that I accept for the sheet

The label stays "claimed, audit pending" until the blind reconstruction is finished; then "partial answer". The text compiles without warnings in a copy of the sheet with the new `\bibitem`s L13, LSU12, Nie, Rut16 from Section 13 of the report.

```latex
\section{Our progress}
The question has no single precise form. We fix three precise versions of it; in this sense the answer is partial. Let $\mathcal A_{\mathcal S}f=\sum_{Q\in\mathcal S}\langle f\rangle_Q\chi_Q$. For a Calder\'on--Zygmund operator $T$ let $|||T|||$ be the sum of its $L^2$ norm, the size constant of the kernel and the Dini integral of the modulus of continuity of the kernel. Let $\mathcal K_0$ be the set of all $T$ with $T1=T^*1=0$ and $|||T|||\le1$; it contains multiples of the Hilbert and Riesz transforms. Constants $C$ depend only on $n$ and on the Carleson constant of $\mathcal S$.
\begin{itemize}
\item \emph{The class as a whole: nothing is lost (known in substance).} An inequality that depends only on $|f_1|,\dots,|f_m|$ and monotonically on $|T[f_1,\dots,f_m]|$ holds uniformly for all normalized $m$-linear Calder\'on--Zygmund operators if and only if it holds uniformly for all $m$-linear sparse operators. One direction is \cite[Theorem~13.2]{LN}. For the other one we replace $\chi_Q$ by smooth bumps; this gives a positive Calder\'on--Zygmund operator that dominates the sparse one. For the two-weight strong type inequality the equivalence is stated in \cite[Theorem~D]{L13}. For operators on one Banach function space see \cite{Rut16} and \cite[Theorem~1.2]{Nie}.
\item \emph{Two weights: the cancellation is lost.} There are positive, locally bounded weights $\sigma,w$ on $\R^n$ and a sparse family $\mathcal S$ of dyadic cubes such that $\|T(f\sigma)\|_{L^2(w)}\le C|||T|||\,\|f\|_{L^2(\sigma)}$ for all $T$ with $T1=0$ and for all martingale transforms, but $f\mapsto\mathcal A_{\mathcal S}(f\sigma)$ is unbounded from $L^2(\sigma)$ to $L^2(w)$. For the Hilbert transform alone this was known \cite{RS,LSU12}; new, as far as we can tell, is one pair of weights for all these operators.
\item \emph{Two weights: how much is lost.} If consecutive cubes of $\mathcal S$ have ratio of sides at most $2^r$, or if every cube of $\mathcal S$ has at most $2^r$ children in $\mathcal S$, $r\ge1$, then for all weights $\sigma,w$
\[
\|\mathcal A_{\mathcal S}(\cdot\,\sigma)\|_{L^2(\sigma)\to L^2(w)}\le C\,r\,\sup_{T\in\mathcal K_0}\|T(\cdot\,\sigma)\|_{L^2(\sigma)\to L^2(w)} .
\]
The order $r$ cannot be improved. It belongs to the normalization of $\mathcal K_0$ by the Dini integral.
\item \emph{One weight: how much is lost.} For $w\in A_2$ and every sparse family of dyadic cubes
\[
\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C(1+\log[w]_{A_2})\sup_{T\in\mathcal K_0}\|T\|_{L^2(w)},
\]
and the same is true with the martingale transforms of the lattice of $\mathcal S$ in place of $\mathcal K_0$. The logarithm cannot be removed: for some weights with $[w]_{A_2}\to\infty$ and some sparse families the opposite inequality holds with a constant $c>0$.
\item \emph{Maximal function.} For all weights $\sigma,w$ the norm of $f\mapsto M(f\sigma)$ from $L^2(\sigma)$ to $L^2(w)$ is at most $C\sup_{T\in\mathcal K_0}\|T(\cdot\,\sigma)\|_{L^2(\sigma)\to L^2(w)}$. For the Hilbert transform alone this is false \cite{RS,LSU12}.
\end{itemize}
\emph{Not settled:} the loss for one given operator on one weight, for instance the Hilbert transform; a description of the pairs of weights for which $\mathcal K_0$ is bounded; the quantitative statements for $p\ne2$; matrix weights.
```

*Only after a second check of the supplements*, add:
```latex
\item \emph{One operator, one weight.} For the Hilbert transform alone the loss is larger than a logarithm: there are weights with $[w]_{A_2}\to\infty$ and sparse families $\mathcal S$ with $\|\mathcal A_{\mathcal S}\|_{L^2(w)}\ge c\,[w]_{A_2}^{1/6}\|H\|_{L^2(w)}$.
```
and to the third item: "For operators with a fixed H\"older modulus $t^\delta$ the loss can be at least $c\,2^{\delta r}$."

## 9. Computations

`code_audit_A/`, one process; all output in `output.txt`. They test statements on examples and are no part of a proof.

| Script | Test |
|---|---|
| `ntv_check.py` | the four Nazarov–Treil–Volberg conditions and the sparse testing constants for both examples, exact recursion over all levels, N ≤ 11 |
| `hilbert_check.py` | norm of H on the pair of Section 4 (2.17–2.31 for N ≤ 10) and on the pair of Supplement A |
| `lemma_checks.py` | Lemma 6: kernel inequality and cancellation for random families; Lemma 7: Lipschitz constant below 2 for 3–7 scales; Section 8.3: [w]_{A₂}/4^N between 0.25 and 0.29 |
| `hilbert_one_weight.py` | Supplement B |

The script of the report (`code_A/check_cancellation.py`) runs and gives the numbers stated in 9.3.

## 10. Not checked, reading record

- Quoted theorems were not re-proved: [LN, Theorem 13.2], sparse domination for Dini kernels, David–Journé, the testing theorem of [Tre], Carleson embedding, the L^p theory.
- [Rut16] was seen only through [Nie]. [Saw], [DJ], [Hyt12], [Pet], [Buc] were not opened.
- Not opened: `blind_statements_A.md` and every other `blind_*` file, `SKETCH.md`.
