Curated by Paata Ivanisvili

# Second check of the optional additions, paper/sparse-information-loss

22 December 2026, 04:15–04:31 PT, by the writer of the paper, who also made the merge. Numbers of statements are those of the final version. Every line was derived again; the numerical tests are listed at the end and are not part of the check.

| Addition | Author | In the paper | Verdict |
|---|---|---|---|
| `code_audit1/optional_exponents.diff` (md5 b3b2ec4c7c92e5ec850b4c5bede7b264) | paper audit 1 | Theorem 7, Lemma 8.3, Section 8.4 | **VALID** |
| `code_audit1/optional_lambda.diff` (md5 7662f18186fed6d159a7a389bc2436a8) | paper audit 1 | Remark 6.2 | **VALID** |
| `code_audit2/optional_onesided.diff` (md5 7dec85edcb5db36281343ee0fb5c4ad5) | paper audit 2 | Remark 9.4 | **VALID**, one phrase corrected |

No proof needed a repair. So each of these three statements has one proof and one independent line-by-line check.

## 1. Theorem 7 (all exponents 1 < p < ∞)

**Setting.** (p−1)(p′−1) = 1, so for σ = w^{1−p′} we have σ^{1−p} = w, and ‖·‖_{p;σ→w} is the norm on L^p(w).

**Lemma 8.3.** The cubes that contain a point form a chain.
- (s+a)^q − s^q = ∫ q t^{q−1} dt over (s, s+a) ≤ qa(s+a)^{q−1}. Adding from the smallest cube gives the bound with the inner sums over Q′ ⊂ Q.
- q ≤ 2: ∫_Q h^{q−1} dμ ≤ μ(Q)^{2−q}(∫_Q h dμ)^{q−1} ≤ μ(Q)(Ba_Q)^{q−1}.
- q > 2: adding from the largest cube, the partial sums are s_Q; the same inequality with q−1 ≥ 1 in place of q gives s_Q^{q−1} ≤ (q−1)Σ a_{Q′}s_{Q′}^{q−2}. Hölder: a²s^{q−2} = (as^{q−1})^{(q−2)/(q−1)}(a^q)^{1/(q−1)}, because 2 − (q−2)/(q−1) = q/(q−1). X is finite because 𝒢 is finite. C_q = q·max(1, (q−1)^{q−1}).

**(a)**
- One cube: (1.3) with h = σ1_Q gives ⟨σ⟩_Q^p w(Q) ≤ C𝒩^p σ(Q), that is, ⟨σ⟩_Q^{p−1}⟨w⟩_Q ≤ C𝒩^p.
- For all signs the averaged operators belong to C_n𝒦₀ (Lemma 8.1), and they are applied to σ1_R = fσ with f = 1_R. Khintchine's inequality gives (8.2) with (Σd_k²)^{p/2}. Where M₀μ > C₃λ₁ we have M₀μ ≤ 2C₃A·d_{k−1} ≤ 2C₃A(Σd_i²)^{1/2}; elsewhere in R, M₀μ ≤ C₃A⟨σ⟩_R, and ⟨σ⟩_R^p w(R) ≤ C𝒩^p σ(R). The constants do not depend on i₀.
- From (8.3) to (a): the proof of Theorem 5 with 2^{kp}, ν = w(E)⟨σ⟩_Q^p and the Carleson embedding theorem in L^p(σ).

**(b)**
- (8.4), 𝒦₀: the averages along a chain grow by the factor 2, so the sum of the p-th powers is at most (1−2^{−p})^{−1} ≤ 2 times the last one.
- (8.4), martingale transforms: |T(fσ)| = ⟨σ⟩_I1_I for f = |I|^{1/2}h_I^e. On F′ chosen in F, P_F(σ1_R) = ⟨σ⟩_{F′} − ⟨σ⟩_F ≥ ½⟨σ⟩_{F′}. An infinite chain occurs only on a null set; with the restriction ℓ_I ≥ δ all sums are finite.
- Second half of (8.4): the operators have symmetric bounded kernels, so ∫T(fσ)gw = ∫fσT(gw) for f, g ∈ L₀^∞, and the norm from L^{p′}(w) to L^{p′}(σ) is the same. No local boundedness of the weights is needed.
- Testing theorem: Treil, arXiv:1201.1455, Theorem 2.1, is stated for 1 < p < ∞; Lacey, Sawyer and Uriarte-Tuero, arXiv:0911.3437, Theorem 1.11, for 1 < p ≤ q < ∞. Read at the source.
- Exchange of (p, σ, w) and (p′, w, σ): a and A become a^{p′−1} and A^{p′−1}; the logarithm changes by the factor p′−1.
- (8.6), p ≤ 2: with s = 2−p ∈ [0,1) the integral of (M_𝒟(σ1_Q))^s over Q is at most ⟨σ⟩_Q^s|Q| + σ(Q)·s/(1−s)·⟨σ⟩_Q^{s−1} = ⟨σ⟩_Q^s|Q|/(p−1). For p > 2 the same with w, p′ and (2^{k+1}a)^{p′−1}.
- Last display: 2^{k+1}a·2⟨σ⟩_F·Λ|R_i| summed is 4Λ⟨σ⟩_F Σ2^ka|R_i|; then 2^ka|R_i| ≤ ⟨σ⟩_{R_i}^{p−1}w(R_i) ≤ (2⟨σ⟩_F)^{p−1}w(R_i). With Lemma 8.3, B = CΛ: Λ^{p−1}·Λ = Λ^p, so the norm is linear in Λ. If σ(R) = 0, no cube of 𝒮 lies in R.

**(c)**, p ≥ 2
- σ^{p−1}w = ε^p on each of the five sets. W = σ^{1−p}, W^{1−p′} = σ.
- (A1), (A3) are clear (ε^p ≤ ε). (A2): μ_j = ε(1−4^{−n}) + 4^{−n}ε^{1+p′} + (1−ε)[ε(1−4^{−n}) + μ_{j+1}], hence 1 ≤ μ_j ≤ 3.
- Proposition 5.1 needs p ≥ 2, and this is the case. Off Q₀: σ = ε, so ‖εf‖_{L^p(dx)} = ε^{1/p′}‖f‖_{L^p(σ)}, and w ≤ 1 everywhere.
- Lower bound: (N/2)^p Σx_j^p x_j^{1−p}|F_j|.
- A_p constant: on Q∖R, w = εx_{j−1}^{1−p} ≤ 4^{n(p−1)}x_j^{1−p}. For Q = R_N^e: ⟨σ⟩ ≥ ½, ⟨w⟩ ≥ 2^{−n}. log₂[W]_{A_p} ≥ pn(N−1) − p − n + 1 ≥ pn(N−3) + 1, so C^{−1}N ≤ log[W]_{A_p} holds for all N ≥ 4.
- 1 < p < 2: the dual of L^p(w) is L^{p′}(w^{1−p′}) = L^{p′}(W), and [W]_{A_{p′}}^{p−1} = sup⟨W^{1−p}⟩⟨W⟩^{p−1} = [w]_{A_p}.

## 2. Remark 6.2 (dependence on Λ)

- N = ⌊2^{δ(kr−3)}/δ⌋ ≥ 1; kr ≥ 4, as the construction requires. For N = 1, 2^{δkr} ≤ 16.
- ℓ_J = 2^{mr−2}ℓ_P with 1 ≤ m ≤ k−1 and ℓ_P = 2^{−kr−i}ℓ_R. This gives 4ℓ_P ≤ ℓ_J ≤ 2^{−r−i−2}ℓ_R. R_i^e∖D_{i+1}(R) is a union of dyadic cubes of side 2^{−i−1}ℓ_R, so J lies in it. J is different from all cubes of 𝒮_{N,kr}.
- Ratios of consecutive sides: 2^r, and at most 2^{kr+3−(k−1)r} = 2^{r+3}. For the cubes R_i^e they are 2 and 4. (ii) follows from (i), because the children are disjoint.
- Carleson constant: a cell that meets Q and is not contained in Q would strictly contain J, hence another cell. For fixed m the added cubes of one generation are pairwise disjoint (same ring: equal sides; different rings or different R: disjoint sets). Σ_{i≥0}4^{−ni} ≤ 4/3. Total 8/3 + (4/3)(k−1).
- Consequence for C(Λ): with r → ∞ for fixed k, C(Λ) ≥ k = ¾Λ − 1.
- Consequence for Theorem 3(a): start with 𝒮_{N,N}, N = kr, r = 4; then c_n·4k ≤ 7·C_n·C(n,Λ). For Λ ≥ 8/3 take k = ⌊3Λ/4⌋ − 1 ≥ 1.

## 3. Remark 9.4 (one-sided operators)

- Tf₊ = 0 almost everywhere on (−∞,0) because K(x,y) = 0 for x < 0 ≤ y; first for f with bounded support, then by density.
- ⟨w⟩_I⟨w^{−1}⟩_I = s² + (1−s)² + s(1−s)(A+1/A).
- *Correction.* The diff says "no power of ‖T‖_{L²(w)} alone bounds the sparse operators". The paper says "no nondecreasing function of ‖T‖_{L²(w)}": ‖T‖_{L²(w)} stays bounded, while the norm of the average tends to ∞.
- The existence of such operators in 𝒦₀ is shown in Section 1.4 by an elementary example (convolution with a nonzero function in C_c^∞((0,∞))) and not by Lemma 1.4 of the paper of 1997, which I could not open.

## 4. Numerical tests (evidence only)

`code/optional_check.py`, output `code/optional_check.txt`, dimension 1.
1. Lemma 8.3 for q = 1.2, …, 5, 300 random families each: the quotient of the two sides is at most 0.65.
2. Weight of Theorem 7(c), p = 2, 2.5, 3, 5, N = 4, 6, 8, 10: 1 ≤ μ_j ≤ 1.32; the supremum of ⟨σ⟩^{p−1}⟨w⟩ over the cubes of the chains lies between 0.19 and 0.34; the lower bound for the norm divided by N lies between 0.33 and 0.71 and does not decrease in N.
3. Family of Remark 6.2, two or three generations, exact arithmetic, r = 4, k = 1, 2, 3: Carleson constants 2.14, 2.19, 2.83, 2.69 (bounds 2.67, 4, 4, 5.33); the largest ratio of consecutive sides is 128 = 2^{r+3}.
4. Remark 9.4 for A = 1, …, 10⁴: the norm of the average agrees with ((A+1)²/(4A))^{1/2} to four decimals; the norm of a one-sided convolution operator does not grow.
