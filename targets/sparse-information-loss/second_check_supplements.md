Curated by Paata Ivanisvili

# Second check of Supplements A and B of `audit_hostile_A.md` (N028, `sparse-information-loss`)

* Checked file: `audit_hostile_A.md`, md5 `88b5f78341da7899306b22d02a92228d`, Sections 4 and 5. The references in Section 4 to Steps 1–4, (5.1), (5.4), (5.6) and Lemmas 2–4, 6 are to `constructor_A.md`, md5 of the version read: `ea8ec15795b608a01266e93ad3c1cf7a`.
* Tuesday, December 22, 2026, 02:12–02:33 PT. I read these two files only after my blind reconstruction was final.
* Notation: H f(x) = p.v.∫f(y)(x−y)^{-1}dy (no factor 1/π); σ = w^{-1} in one-weight statements; [σ]_{A_∞} = sup_Iσ(I)^{-1}∫_IM(σ1_I)dx (Fujii–Wilson constant).

## 1. Result

| Statement | Verdict | Weak points found |
|---|---|---|
| Supplement A (claim, construction, both bounds) | **VALID** | none (C in "mω(C2^{-r}) ≤ 1" is a fixed number; the proof needs C ≥ 4) |
| Consequence: loss ≥ c2^{δr} for the modulus δt^δ, upper bound C/ω(2^{-C(Λ)r}) | **VALID** | none |
| Supplement B (all five estimates) | **VALID** | one trivial omission in (B3), see 3.4 |
| Consequence: ‖𝒜_𝒮‖ ≥ c[w]_{A₂}^{1/6}‖H‖; Theorem 5 fails for H alone; the square in Nieraeth's Theorem A cannot be replaced by a power below 4/3 | **VALID**, but **not sharp** | Section 5 gives the exact exponent |

**Addition of mine (Section 5; needs a check by somebody else).** The question of Supplement B has an exact answer: for every w ∈ A₂(ℝ) and every Λ-Carleson family 𝒮
‖𝒜_𝒮‖_{L²(w)} ≤ CΛ‖H‖^{3/2}_{L²(w)} and ‖𝒜_𝒮‖_{L²(w)} ≤ CΛ[w]_{A₂}^{1/4}‖H‖_{L²(w)},
and both exponents, 3/2 and 1/4, are attained by the construction of Supplement B with N, N² in place of N², N³. So the "1/4" that the auditor saw in the numbers is correct and cannot be improved.

## 2. Supplement A, step by step

**Geometry.** o is a vertex of dyadic cubes of side ℓ/4, so all Q_i^e (i ≥ 2) are dyadic, D_2 is the child p+[0,ℓ/2)^n of P, and Q_{i+1}^e ⊂ Q_i^e. In D_i∖D_{i+1} (i ≥ 2) we have 2^{-i-1}ℓ ≤ |y−o| ≤ 2^{-i}ℓ and ℓ_G = 2^{-r-i}ℓ; in D_1∖D_2, ℓ/4 ≤ |y−o| ≤ ¾ℓ and ℓ_G = 2^{-r}ℓ. This gives (a) and (b). Note that neighbouring cells can differ by the factor 4 in size (between D_1∖D_2 and D_2∖D_3); (\*) allows this.

**Family.** Ratios: G° has side ℓ_G/4 and lies in Q_i^e∖Q_{i+1}^e (or in P∖D_2), so the ratio to the next cube of 𝒮 is 2^{r+2}; Q_{i+1}^e : Q_i^e is 2, Q_2^e : P is 4. Children: P has 2^n+(1−2^{-n})2^{nr} ≤ 2^{n(r+1)}, Q_i^e has 1+(1−2^{-n})2^{nr} ≤ 2^{nr}. Sparseness: P∖(D_2∪⋃G°) and Q_i^e∖(Q_{i+1}^e∪⋃G°) have relative measure (1−2^{-n})(1−4^{-n}) ≥ 3/8. All correct.

**Lower bound.** σ(G) = σ(G°) = a^{j+1}|G|/a = a^j|G| by backward induction, σ = a^j on the core; so ⟨σ⟩_P = ⟨σ⟩_{Q_i^e} = a^j. E_P lies in P, Q_2^0, …, Q_m^0: m cubes. |E_P| = 2^{-n(m+1)}|P| and Σ_{𝒫_j}|P| = a^{-j}(1−2^n/K)^j. So ∫(𝒜_𝒮σ)²w ≥ m²2^{-n(m+1)}Σ_{j<K}(1−2^n/K)^j ≥ 4^{-n}(1−e^{-2^n})m², σ(Q_0) = 1. Correct.

**Upper bound, own cells.** For x ∈ E_P and y ∈ G ∈ 𝒢(P): |x−o| ≤ 2^{-m-1}ℓ ≤ ½|y−o|, so |x−y| ≥ ½|y−o| ≥ 2^{r-3}ℓ_G ≥ 2ℓ_G (here r ≥ 4 is used). After subtraction of the mean value the smoothness in y gives a factor ω(2^{2−r}) and the kernel |y−o|^{-n}. The integral of |y−o|^{-n}F_P over one shell D_i∖D_{i+1} is at most C_n⟨F_P⟩_{D_i}, and there are m−1 shells: this is where the number m enters, and mω(2^{2−r}) ≤ 1 removes it. ⟨F_P⟩_{D_i} ≤ a^j([|f|]_{P\*}+C_nM(D_P|f|)(x)), because x ∈ D_i. T1_P and T1_{D_m} are bounded on E_P: the distance from E_P to the complement is ℓ/4 for P and a quarter of the side for D_m, so Lemma 2 applies with θ = 1/4. With a^j|E_P| ≤ σ(P)/K ≤ 2σ(P\*)/K the constant part costs K^{-1}∫_{P\*}|f|²dσ per cube, and there are K levels. Correct.

**Upper bound, ancestors.** (\*) follows from (a) for G′, the triangle inequality and (b) for G. *Near cells:* ℓ_{G′} ≤ 4ℓ_G+2^{2−r}|x−y| with some y ∈ G′, |x−y| < ℓ_{G′}, gives ℓ_{G′} ≤ (16/3)ℓ_G; with G and G′ exchanged, ℓ_G ≤ 4ℓ_{G′}+¼ℓ_{G′}. So there are at most C_n near cells of comparable size, and |x−y| ≥ ℓ_G/4. *Other cells:* |y−c_{G′}| ≤ ½|x−y|, so the smoothness condition may be used, with ω(ℓ_{G′}/(2|x−y|)) ≤ ω(min(½,4ℓ_G/|x−y|))+ω(4·2^{-r}), the second term only for |x−y| ≥ 2^rℓ_G. The first term gives C_ninf_GMF_R by the Dini condition. In the second one the range is 2^rℓ_G ≤ |x−y| ≤ ℓ_R, and 2^rℓ_G ≥ 2^{1−m}ℓ_R; so there are at most m+1 dyadic shells, each contributes at most C_nω(4·2^{-r})inf_GMF_R, and mω(C2^{-r}) ≤ 1 is used for the second time. *Core of R and h = F̃_R1_{R∖G}:* both vanish on G, Lemma 3 applies. So (5.4) holds with the stated δ_G, and Σδ_G²|G| ≤ C_na^i∫_R|f|²dσ, since ‖F_R‖²_2 ≤ Σ(σ(G)/|G|)∫_G|f|²dσ and σ = a^i on the core. (5.6) needs only Σ_{P∈𝒫_j,P⊂G}|P| ≤ a^{i−j}|G|, which is true because every step multiplies the measure by at most 1/a. The factor |E_P|/|P| ≤ 1/K compensates the sum over i < K. Correct.

**A second derivation.** With the method of my report (comparison with averages generation by generation, not along the ancestors) one gets the same result; the own cells and the constant part are treated as above. One needs in addition that θ(x,y) = ω(C2^{-r}ℓ(y)/|x−y|)|x−y|^{-n}1_{|x−y|≥ℓ(y)}, y ∈ ⋃𝒫_j, with ℓ(y) the side of the cube of 𝒫_j that contains y, is the kernel of a bounded operator on L²(dx). This follows from Schur's test: the integral in x is at most C_n; for the integral in y the part of level i < j has the density a^{-(j−i)} and at most m+1 shells with |x−y| ≥ 2^rℓ_G, so it is at most C_na^{-(j−i)}(1+mω(C2^{-r})). So the claim does not depend on details of `constructor_A.md`.

**Consequences.** ω(t) = δt^δ is subadditive with Dini integral 1, and mω(C2^{-r}) = mδC^δ2^{-δr} ≤ 1 for m = c(n,δ)2^{δr}. *Upper bound:* the operators of Lemma 6 have the modulus C min(1,2^{q+2}t) with q ≤ C(Λ)r. By subadditivity ω(t) ≥ (t/2t_0)ω(t_0) for t ≤ t_0; with t_0 = 2^{-q-2} these operators belong to (C/ω(t_0))𝒦(ω). *Dini normalization:* ω(2^{-r})r log 2 ≤ ∫_{2^{-r}}^1ω dt/t ≤ 1, so m ≈ r is always possible, in agreement with Theorem 4. The two exponents δr and C(Λ)δr differ by a constant factor; the exact exponential rate is open.

## 3. Supplement B, step by step

Lengths: |I| = 16^{-k}, γ(I) = 2^{-k}, γ(I)/|I| = 8^k, 128^{-k} = 8^{-k}16^{-k} for I ∈ 𝒞_k.

**3.1. Zeros.** At p+3ℓ/8 the interval I₁ contributes at least 8·½8^k = 4·8^k and I₂ at least −(8/3)·½8^k = −(4/3)8^k; at p+5ℓ/8 they contribute at most (16/5)·½8^k = 1.6·8^k and −(16/3)·½8^k. The rest is at most Σ_{l≤k}2^{-l}16^l/7 ≤ (8/49)8^k < 0.17·8^k. So Hγ ≥ 2.4·8^k on the left and ≤ −0.8·8^k on the right, and Hγ is strictly decreasing between I₁ and I₂. Correct. Since η ≤ 1/32, dist(J_I,I₁∪I₂) ≥ ℓ/32.

**3.2. (B1).** The functions Δ_Qf are orthogonal in L²(γ), and Σ_Qe_Q² ≤ (16/15)Σδ_Q². (\*\*) holds: with the mean value 0 the term Q′ gives C|Q′||Q|^{-2}γ(Q′)^{1/2}δ_{Q′}, and Σ_{Q′⊂Q}(|Q′|/|Q|)γ(Q′) ≤ (16/15)γ(Q). In the decomposition for x ∈ J_I:
* H(fγ) = cHγ+∫(f−c)dγ/(x−y) uses the *same* measure γ, whose transform vanishes at ζ_I; this is the point of the construction. |(Hγ)′| ≤ 1024·128^k+Σ_{l≤k}128^l/49 ≤ 1025·8^k/|I| on J_I.
* For Q = I′^{(l)}: dist(x,Q) ≥ 7|Q|; e_Q ≤ 4e_{I^{(l−1)}}; |[f]_Q−[f]_I| ≤ CΣ_{i=l−1}^{k−1}γ(I^{(i)})^{-1/2}δ_{I^{(i)}}. Summation over l gives C Σ_{i<k}8^{i+1}u_i.
* λ(J_I) = 2·128^{-k} = 2·8^{-2k}γ(I). The first terms sum to at most Cη²N‖f‖², which is why η² ≈ 1/N is needed. In the second ones the coefficient of e_Q², Q ∈ 𝒞_i, is C16^iΣ_{k≥i}2^{k−i}16^{-k} ≤ C.
Correct.

**3.3. (B2).** (\*\*\*): |x−y| ≥ 7·16^{-l} on I′^{(l)}, so the l-th term is at most 16^l2^{1−l}[|f|]_{I^{(l−1)}}/7. On Z_I the own part gives 8^k∫_{I_i}|f|²dγ (for k+1 = N by the L²(dx) bound with density 8^N), and v = 8^{-k}; the sum over k < N gives the factor N. The other parts sum to CΣ_lΣ_Qγ(Q)[|f|]_Q² ≤ CN‖f‖². Off [0,1) and for w₃ as stated. Correct.

**3.4. (B3).** ρ(Q) = (7/8)(N−l)2^{-l} for Q ∈ 𝒞_l. All four groups of terms were recomputed; the sum over k converges because 2 < 128^{1/2}, and the second factor N comes from Σ_lΣ_{𝒞_l}Φ_Q² ≤ N‖f‖². *Omission:* for k = 0 and x ∈ J_{[0,1)} the part of fρ off [0,1) belongs to none of the listed groups ("off [0,1) if k ≥ 1"; the near parts for λ are Z_I and I₁∪I₂). It is trivial: the distance is at least 11/32, so the part is at most C‖f‖, and λ(J_{[0,1)}) = 2. Correct with this line.

**3.5. Assembly.** σ ≤ γ+N^{-2}ρ and w ≤ N³λ+N²v+w₃ hold on all pieces (on J_I because ηN^{-3} ≤ N^{-2}). With ‖H‖_{sσ→tw} = (st)^{1/2}‖H‖_{σ→w} the six terms are N^{3/2}, N·N^{1/2}, 1, N^{-1}·N^{3/2}·N, N^{-1}·N·N, N^{-1}·N: all ≤ N^{3/2}. Correct.

**3.6. Lower bounds and [w]_{A₂}.** σ ≥ γ, so ⟨σ⟩_I ≥ 8^k; w(J_I) = 2N³128^{-k}; Σ_k2^k64^k·2N³128^{-k} = 2N⁴; σ([0,1)) ≤ 1+N^{-1}. The intervals of 𝒞_k are dyadic and |Z_I| = (7/8)|I|. For the A₂ constant all cases were recomputed: a small interval R that meets a child I_i contains an end point of I_i (otherwise I_i would be a smaller tree interval containing R), and R∩I_i has length < |I_i|/8, so it does not reach the children of I_i. For intervals that leave [0,1): if |R| < 1/8, then σ = N^{-2} on R; if |R| ≥ 1/8, then ⟨σ⟩_R ≤ C and ⟨w⟩_R ≤ CN³. Correct.

## 4. Consistency

For the weight of Supplement B, Q := [w]_{A₂} ≈ N³:
* **Sharp A₂ bound.** ‖H‖ ≈ N^{3/2} ≈ Q^{1/2}, ‖M‖, ‖𝒜_𝒮‖ ≈ N² ≈ Q^{2/3}; all ≤ CQ. Q^{1/2} is the smallest possible order for ‖H‖, because [w]_{A₂} ≤ 4‖H‖² (see 5.2).
* **Mixed bound.** ‖M‖² ≤ CQ[σ]_{A_∞} (Hytönen–Pérez) and ‖M‖² ≥ cN⁴ require [σ]_{A_∞} ≥ cN. This is true: ∫_0^1M(σ1_{[0,1)}) ≥ Σ_{k<N}8^k·2^k·(7/8)16^{-k} = (7/8)N, while σ([0,1)) ≤ 2.
* **Nieraeth, Theorem A.** ‖𝒜_𝒮‖ ≤ C‖H‖² reads N² ≤ CN³.
* **Theorem 5 and the maximal function.** Theorem 5(a) bounds 𝒜_𝒮 by the supremum over *all* T ∈ 𝒦₀ (or all martingale transforms). So this supremum is at least cN²/log N, and by the theorem on the maximal function at least c‖M‖ ≥ cN². It is much larger than ‖H‖ ≈ N^{3/2}. There is no contradiction: H is one element of the class, and the weight is adapted to the zeros of one function Hγ.

## 5. The exact exponent (my addition, not audited)

**Theorem S.** (a) For every w ∈ A₂(ℝ), σ = w^{-1}: [w]_{A₂}^{1/2}+[w]_{A_∞}+[σ]_{A_∞} ≤ C‖H‖_{L²(w)}.
(b) For every Λ-Carleson family 𝒮 of dyadic intervals ‖𝒜_𝒮‖_{L²(w)} ≤ CΛ‖H‖^{3/2}_{L²(w)} and ‖𝒜_𝒮‖_{L²(w)} ≤ CΛ[w]_{A₂}^{1/4}‖H‖_{L²(w)}. The same holds for M (without Λ).
(c) For every N ≥ 1 there are a weight w, bounded and bounded away from 0, and a 7/8-sparse 𝒮 with 2N² ≤ [w]_{A₂} ≤ CN², ‖H‖_{L²(w)} ≤ CN, ‖𝒜_𝒮‖_{L²(w)} ≥ N^{3/2} and ‖M‖_{L²(w)} ≥ N^{3/2}.

So on one weight the largest loss for H alone is exactly of the order [w]_{A₂}^{1/4}, and for X = L²(w), T = H the square in [Nie, Theorem A] can be replaced by the power 3/2 and by no smaller one.

### 5.1. An L log L lemma

**Lemma S1.** For an interval I and 0 ≤ f ∈ L²(I) (zero outside), ∫_IMf dx ≤ C(∫_I|Hf|dx+∫_If dx).

*Proof.* Let I = (0,1), f_I = ∫f, g = f−f_I1_I.
*Step 1:* ‖Hg‖_{L¹(ℝ)} ≤ C(∫_I|Hf|+∫f). Off (−1,2), |Hg(x)| ≤ C|x−½|^{-2}‖g‖_1, because ∫g = 0. On (−1,2), |Hg| ≤ |Hf|+f_I|log|x/(x−1)||, and the last function is integrable. It remains to estimate Hf on (1,2) and (−1,0). On (1,2), Hf ≥ 0 and ∫_1^2Hf = ∫f(y)log((2−y)/(1−y))dy ≤ ∫f(y)(log 2+log(1/(1−y)))dy. Let ψ = 0 on (0,⅓), ψ(x) = 3x−1 on (⅓,⅔), ψ = 1 on (⅔,1), ψ = 0 off I. Integration by parts gives for y ∈ I
Hψ(y) = log(1/(1−y))+3∫_{1/3}^{2/3}log|y−x|dx, and the last term is at most 3 in modulus.
Since ∫fHψ = −∫ψHf and 0 ≤ ψ ≤ 1, ∫f(y)log(1/(1−y))dy ≤ ∫_I|Hf|+3∫f. The interval (−1,0) is treated in the same way.
*Step 2:* ‖g‖_1 ≤ 2∫f, so g ∈ H¹(ℝ) with norm ≤ C(∫_I|Hf|+∫f). Let 0 ≤ φ ∈ C_c^∞(−1,1), φ ≥ c on (−½,½), ∫φ = 1. By Fefferman and Stein ‖sup_t|φ_t∗g|‖_1 ≤ C(‖g‖_1+‖Hg‖_1). For x ∈ I, f ≥ 0: Mf(x) ≤ C sup_tφ_t∗f(x) ≤ C sup_t|φ_t∗g(x)|+Cf_I. Integrate over I. ∎

(With ∫_{2I}|Hf| in place of ∫_I|Hf| this is the inequality behind the characterization of A_∞ by N. Fujii, 1978; see Section 6. For (a) it is essential to stay in I, since σ(2I) is not controlled by σ(I).)

### 5.2. Proof of (a)

*A₂.* Let I₋, I₊ be the halves of I. On I₊, |H(σ1_{I₋})| ≥ σ(I₋)/|I| = ½⟨σ⟩_{I₋}, so ¼⟨σ⟩²_{I₋}w(I₊) ≤ ‖H‖²σ(I₋), that is ⟨σ⟩_{I₋}⟨w⟩_{I₊} ≤ 4‖H‖²; the same with + and − exchanged. Hence ⟨σ⟩_I⟨w⟩_I = ¼Σ⟨σ⟩_{I_±}⟨w⟩_{I_±} ≤ ½[w]_{A₂}+2‖H‖². Take the supremum: [w]_{A₂} ≤ 4‖H‖². In particular ‖H‖ ≥ ½.
*A_∞.* Let f_n = min(σ,n)1_I = h_nσ, 0 ≤ h_n ≤ 1_I. By the Cauchy–Schwarz inequality ∫_I|Hf_n|dx ≤ (∫|H(h_nσ)|²w)^{1/2}σ(I)^{1/2} ≤ ‖H‖(∫h_n²σ)^{1/2}σ(I)^{1/2} ≤ ‖H‖σ(I). By Lemma S1 ∫_IMf_n ≤ C(1+‖H‖)σ(I) ≤ C‖H‖σ(I). Let n → ∞: [σ]_{A_∞} ≤ C‖H‖. Since H^* = −H, ‖H‖_{L²(σ)} = ‖H‖_{L²(w)}, and the bound for [w]_{A_∞} follows. ∎

### 5.3. Proof of (b)

This is the mixed bound of Hytönen and Pérez for sparse operators. For a dyadic interval R, all sums over 𝒮, σ_Q = ⟨σ⟩_Q:
∫(Σ_{Q⊂R}σ_Q1_Q)²w ≤ 2Σ_{Q⊂R}σ_QΣ_{Q′⊂Q}σ_{Q′}w(Q′) ≤ 2Λ[w]_{A₂}Σ_{Q⊂R}σ_Q|Q| ≤ 2Λ²[w]_{A₂}∫_RM(σ1_R) ≤ 2Λ²[w]_{A₂}[σ]_{A_∞}σ(R),
and the same with σ and w exchanged. The testing theorem for positive dyadic operators gives ‖𝒜_𝒮‖ ≤ CΛ([w]_{A₂}([σ]_{A_∞}+[w]_{A_∞}))^{1/2} ≤ CΛ[w]_{A₂}^{1/2}‖H‖^{1/2} by (a). Now use [w]_{A₂}^{1/2} ≤ 2‖H‖ for the first inequality, and [w]_{A₂}^{1/2}‖H‖^{1/2} = [w]_{A₂}^{1/2}‖H‖^{-1/2}‖H‖ ≤ 2^{1/2}[w]_{A₂}^{1/4}‖H‖ for the second one. M is dominated pointwise by three sparse operators with families that depend on the function. ∎

### 5.4. Proof of (c)

The tree, γ, ζ_I, η = (32√N)^{-1}, J_I, ρ, v, λ, w₃ are those of Supplement B. Let σ = 8^N on 𝒞_N, σ = N^{-1}8^k on Z_I∖J_I, σ = ηN^{-2}8^k on J_I (I ∈ 𝒞_k, k < N), σ = N^{-1} off [0,1); w = 1/σ. Then σ ≤ γ+N^{-1}ρ and w ≤ N²λ+Nv+w₃. We use (B1), (B2), the bounds ‖H‖²_{ρ→v}, ‖H‖²_{ρ→w₃} ≤ CN² of (B3), and in place of ‖H‖²_{ρ→λ} ≤ CN²

**Lemma S2.** ‖H‖²_{ρ→λ} ≤ CN.

Then the six terms of ‖H‖_{σ→w} are at most a constant times N·1, N^{1/2}N^{1/2}, 1, N^{-1/2}·N·N^{1/2}, N^{-1/2}N^{1/2}·N, N^{-1/2}·N. So ‖H‖_{L²(w)} ≤ CN.
*Lower bounds:* w(J_I) = 2N²128^{-k}, 𝒜_𝒮(σ1_{[0,1)}) ≥ 8^k on J_I, so ∫𝒜_𝒮(σ1_{[0,1)})²w ≥ Σ_{k<N}2^k64^k·2N²128^{-k} = 2N³, and σ([0,1)) ≤ 1+N^{-1}ρ([0,1)) < 2. For the uncentred maximal function the same bound holds.
*[w]_{A₂}:* ⟨σ⟩⟨w⟩ ≥ w(J_{[0,1)}) = 2N² on [0,1). Above: σ(I) ≤ 2·2^{-k} and w(I) ≤ CN²128^{-k} for I ∈ 𝒞_k give CN² for all intervals R with |R| ≥ |I|/128, I the smallest tree interval containing R. If |R| < |I|/128 and R meets no child of I, then ⟨σ⟩_R⟨w⟩_R ≤ N^{-1}8^k·η^{-1}N²8^{-k} = 32N^{3/2}; if R meets a child, then σ ≤ 8·8^k and w ≤ N8^{-k} on R. Intervals that leave [0,1) as in 3.6. ∎

*Proof of Lemma S2.* Let m_i = (7/8)(N−i)2^{-i}; so ρ(Q) = m_i for Q ∈ 𝒞_i, i ≤ N. Let [f]_Q be the averages with respect to ρ, and for Q ∈ 𝒞_i, i < N,
Δ_Qf = (f−[f]_Q)1_{Z_Q}+Σ_{ν=1,2}([f]_{Q_ν}−[f]_Q)1_{Q_ν} (without the sum if i = N−1), δ_Q = ‖Δ_Qf‖_{L²(ρ)}, e_Q² = Σ_{Q′⊂Q}(|Q′|/|Q|)δ_{Q′}².
These functions have ρ-mean 0 and are orthogonal in L²(ρ), so ΣδQ² ≤ ‖f‖² and Σe_Q² ≤ (16/15)‖f‖². Let I ∈ 𝒞_k, k < N, x ∈ J_I, and split fρ into the parts on Z_I; on Z_{I^{(l)}}, l < k, and off [0,1); and on the intervals of 𝒬(I) = {I₁,I₂}∪{I′^{(l)} : 1 ≤ l ≤ k} (without I₁,I₂ if k = N−1, since ρ = 0 there).

(1) *Z_I:* the L²(dx) bound gives ∫_{J_I}|·|²λ ≤ Cη^{-1}∫_{Z_I}|f|²ρ. The sum over I is at most CN^{1/2}‖f‖².
(2) *Z_{I^{(l)}} and the complement of [0,1):* the distance is at least c16^{-l}, and ρ(Z_{I^{(l)}}) = (7/8)2^{-l}. So the part is at most C128^{l/2}‖f1_{Z_{I^{(l)}}}‖, respectively C‖f‖. As in (B3), now without the factor N, the sum over I is at most C‖f‖².
(3) *Oscillation on Q ∈ 𝒬(I), Q ∈ 𝒞_j.* dist(x,Q) ≥ ½|Q|. As in (\*\*), |∫_Q(f−[f]_Q)ρ(y)(x−y)^{-1}dy| ≤ C|Q|^{-2}Σ_{Q′⊂Q}|Q′|ρ(Q′)^{1/2}δ_{Q′} ≤ C|Q|^{-1}m_j^{1/2}e_Q ≤ CN^{1/2}128^{j/2}e_Q, since Σ_{Q′⊂Q}(|Q′|/|Q|)ρ(Q′) ≤ Cm_j. Moreover e_{I_ν} ≤ 4e_I and e_{I′^{(l)}} ≤ 4e_{I^{(l−1)}}. So these parts are together at most CN^{1/2}Σ_{i≤k}128^{i/2}e_{I^{(i)}}. We square, use the Cauchy–Schwarz inequality as before, multiply by λ(J_I) = 2·128^{-k} and sum over I: at most CNΣ_Qe_Q² ≤ CN‖f‖².
(4) *Averages.* Let h_Q(x) = ∫_Qρ(y)(x−y)^{-1}dy, g_Q(x) = ∫_Q(x−y)^{-1}dγ(y). The remaining sum is Σ_Q[f]_Qh_Q = [f]_IΣ_Qh_Q+Σ_Q([f]_Q−[f]_I)h_Q.
 (4a) *Claim:* |Σ_{Q∈𝒬(I)}h_Q| ≤ C(1+η(N−k))8^k on J_I. For Q ∈ 𝒞_j we have h_Q = (7/8)(N−j)g_Q+O(8^j): for every i with j ≤ i < N the function 8^i1_{Z_{Q′}} and the measure (7/8)γ have the same mass on each Q′ ∈ 𝒞_i, Q′ ⊂ Q; so on Q′ the difference contributes at most C|Q′||Q|^{-2}γ(Q′), on Q at most C16^{-i}16^{2j}2^{-j}, and the sum over i is at most C8^j. Since Hγ = Σ_{Q∈𝒬(I)}g_Q on J_I (for k = N−1 with I₁,I₂ included, but then N−j = 0 for them),
 Σ_Qh_Q = (7/8)(N−k−1)Hγ+(7/8)Σ_{l=1}^k(k+1−l)g_{I′^{(l)}}+O(8^k).
 Here |Hγ| ≤ Cη8^k on J_I, and |g_{I′^{(l)}}| ≤ 8^l/7, so the second sum is O(8^k). This proves the claim. The contribution of [f]_IΣh_Q is at most
 CΣ_{k<N}Σ_{I∈𝒞_k}128^{-k}64^k(1+η²(N−k)²)[f]_I² ≤ CΣ_{k<N}((N−k)^{-1}+η²(N−k))Σ_{I∈𝒞_k}ρ(I)[f]_I² ≤ C(1+log N+η²N²)‖f‖² ≤ CN‖f‖²,
 because 2^{-k} = (8/7)ρ(I)/(N−k) and Σ_{𝒞_k}ρ(I)[f]_I² ≤ ‖f‖².
 (4b) |h_Q| ≤ C16^jm_j for Q ∈ 𝒞_j, and |[f]_{Q_ν}−[f]_Q| ≤ ρ(Q_ν)^{-1/2}δ_Q. For Q = I_ν the term is at most C16^{k+1}m_{k+1}^{1/2}δ_I ≤ CN^{1/2}128^{k/2}δ_I. For Q = I′^{(l)}, |[f]_Q−[f]_I| ≤ 2Σ_{i=l}^km_i^{-1/2}δ_{I^{(i−1)}}; since Σ_{l≤i}16^lm_l ≤ C8^i(N−i+1) ≤ C16^im_i for i ≤ k ≤ N−1, the sum over l is at most CΣ_{i=1}^k16^im_i^{1/2}δ_{I^{(i−1)}} ≤ CN^{1/2}Σ_{i=1}^k128^{i/2}δ_{I^{(i−1)}}. As in (3), these parts contribute at most CNΣδ_Q² ≤ CN‖f‖². ∎

**Why 1/4 is natural.** Let S_k8^k be the average of σ over I ∈ 𝒞_k and τ_k8^k its density on Z_I, so S_k−S_{k+1} ≈ τ_k. The set Z_I alone forces Σ_kS_k²/τ_k ≤ C‖H‖²S_0, since |Hσ| ≈ S_k8^k on most of Z_I and w = 1/σ there. The sparse testing sum is at most [w]_{A₂}Σ_kS_k, and (Σ_kS_k)² ≤ Σ_k(S_k²/τ_k)·Σ_kτ_k ≤ C‖H‖²S_0². This is the inequality [σ]_{A_∞} ≤ C‖H‖ for this family.

## 6. Literature

* **Supplement A.** I found nothing comparable. The dependence on the modulus of continuity is studied in sparse domination only through the Dini integral.
* **Supplement B and Theorem S.** Z. Nieraeth, *The Muckenhoupt condition* (arXiv:2405.20907; J. Funct. Anal. 290 (2026)), Theorem A: sup_𝒮‖𝒜_𝒮‖_{X→X} ≤ C‖T‖²_{X→X} for one non-degenerate T (source read, with the proof). The sharpness of the square is not discussed there. For X = L²(w) the square is just [w]_{A₂} ≤ C‖T‖² together with the A₂ theorem for sparse operators.
* T. Hytönen and C. Pérez, *Sharp weighted bounds involving A_∞* (arXiv:1103.5562), Theorem 1.3 and (1.5): mixed bound; "the 'reverse A₂ conjecture' [w]_{A₂} ≤ c_T‖T‖ is false". This also covers the auditor's remark on arXiv:1006.2630 (Section 6 of the audit); quote it there.
* **Theorem S (a)** is close to known facts. N. Fujii (Math. Japon. 22 (1978), 529–534; not opened) characterized A_∞ by sup_Qw(Q)^{-1}∫_{2Q}|R_j(w1_Q)| < ∞, with comparable constants, as quoted in Y. Tsutsui, Proc. Japan Acad. 90 (2014), Remark 2.3 (seen in the text returned by the search). The step from 2I to I in Lemma S1, the inequality [σ]_{A_∞} ≤ C‖H‖_{L²(w)}, and (b), (c) I did not find.
* **Origin of the construction.** M. Lacey, E. Sawyer, I. Uriarte-Tuero (arXiv:1001.4043, Section 10; there ratio 3, point masses at the zeros of Hω, two measures) and M. C. Reguera, J. Scurry (arXiv:1109.2027, Section 6). What is new in Supplement B is the passage to one A₂ weight with control of the constants. This credit should be given in the text of Supplement B itself, not only at the end of Section 4 of the audit.
* X. Cen (arXiv:2611.22097): weights for which H is *larger* than one-supremum characteristics by a power of a logarithm; the opposite direction, no overlap.
* Searches (from 02:26 PT on): norm of the Hilbert transform against the maximal operator on L²(w); lower bounds by A_∞ constants; quantitative converse of the A₂ theorem for one operator. No earlier source for Supplement B or for the exponents 3/2 and 1/4. "New as far as I can tell."

## 7. Numerical checks (`code_second_check/`, evidence only)

* `supplement_B.py` (own Galerkin code, graded partition, neighbourhood of [0,1) included, N = 2,…,7). Parameters of Supplement B: ‖H‖/N^{3/2} = 11.3, 10.0, 9.5, 9.1, 8.8, 8.5; ‖𝒜_𝒮‖/N² ≈ 1.65–1.83; [w]_{A₂}/N³ ≈ 15.2–15.9; ‖H‖_{γ→λ} = 5.71–5.73. Parameters of Theorem S: ‖H‖/N = 14.1, 13.4, 12.9, 12.4, 11.9, 11.4; ‖𝒜_𝒮‖/N^{3/2} ≈ 1.81–2.00; [w]_{A₂}/N² ≈ 19–23; ‖H‖_{ρ→λ}/N^{1/2} = 14.9, …, 10.4 (Lemma S2); the ratio sparse/H grows from 0.20 to 0.42. Galerkin values are lower bounds for the norms; with 12 instead of 3–6 subintervals per piece they grow by at most 10 % (`convergence.py`: ‖H‖/N = 13.9 for N = 3, 13.0 for N = 5).
* `supplement_A_and_star.py`: for Supplement A, n = 1, one level: max|H(σ−1_P)| on the target is 0.25·m/2^r for r = 4,…,7 and m/2^r = ½,…,4, while the sparse sum is m. So for the Lipschitz kernel of H the bound mω(C2^{-r}) ≤ 1 is exactly the right condition. For Lemma S1: the largest quotient ∫_IMf/(∫_I|Hf|+∫_If) found by a random search is 0.72.

## 8. Recommendations

1. Supplement A can be used as it stands. Suggested sentence: "For operators with a fixed Hölder modulus δt^δ the loss can be at least c2^{δr}, and it is at most C2^{C(Λ)δr}."
2. Supplement B can be used after the line in 3.4 has been added and [LSU12], [RS] are credited at the construction.
3. If Theorem S is confirmed by a third reader, replace the sentence proposed in Section 8 of the audit by: "*One operator, one weight.* For the Hilbert transform alone $\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C\,[w]_{A_2}^{1/4}\|H\|_{L^2(w)}$ for every $w\in A_2(\mathbb R)$ and every sparse family of dyadic intervals, and the exponent $1/4$ cannot be replaced by a smaller one." What to check first: Step 1 of Lemma S1 (the test function ψ) and (4a) in Lemma S2.
4. The list "Not settled" then loses "the loss for one given operator on one weight, for instance the Hilbert transform"; other operators (one Riesz transform, n ≥ 2) stay open.
