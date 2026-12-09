# mps-inequality — Constructor B (second pass)

Target: N138 = Nazarov's question "C(1) > 0?". Notation as in `NOTE.md` §2 and `paper/mps-inequality/main.tex`:
I = [−1/2, 1/2], e_λ(t) = e^{2πiλt}, z = e(t) = e^{2πit}, f = f_{Λ,a} = Σ_λ a_λ e_λ, R(λ) = rank of λ in Λ from the bottom,
W(a) = Σ_λ |a_λ|/R(λ), ρ(Λ, a) = ∫_I|f| / W(a), C(1) = inf over finite 1-separated Λ.
Version 2 (complete proofs). All [proved] items are by this constructor and **await audit**.
Code: `code_B/` (`dual_check.py`, `leak_growth.py`, `constants.py`; outputs `*.txt`).

## 0. Summary
- **Theorem A [proved].** Let Λ = Λ₁ ∪ Λ₂ be finite and 1-separated with Λ₁ < Λ₂, Λ₁ ⊂ α + Z and Λ₂ ⊂ β + Z (α, β ∈ R arbitrary).
  Then ∫_I |f_{Λ,a}| ≥ W(a)/313.5 for all coefficients a.
  - The constant is uniform in α, β, |Λ₁|, |Λ₂| and the sparsity of both blocks.
  - This answers the paper's Question 7.1 (sets Λ_M^θ) positively, and it is NOTE's C11 / constructor A's ML1.
  - The constant is not optimised; numerically the truth is ≈ the integer value (paper §6: r_N ≈ 0.95–1.01).
- **Protected lattice runs [proved].** A *lattice run* is a set Γ of consecutive elements of Λ lying in one coset α + Z.
  For every 1-separated Λ and every lattice run Γ ⊂ Λ:
  Σ_{λ∈Γ} |a_λ|/R(λ) ≤ C ∫_I|f|, with C = 251.6 if Γ is at the bottom (Thm B), 61.9 at the top (Thm C), 260.1 in general
  (Thm D). All other frequencies are arbitrary 1-separated reals.
- **Corollary E [proved].** If Λ is a union of k lattice runs, i.e. Λ has k − 1 non-integer gaps, then ρ(Λ, a) ≥ 1/(260.1 k).
  - Equivalently, a family with ρ → 0 needs at least 1/(260.1ρ) − 1 non-integer gaps.
  - Caveat: this beats Ingham's ρ ≥ 1/(2H_N) only when H_N > 130k. The content is uniformity, not size.
- **Mechanism (new as far as we can tell).** No Nazarov window is used; by paper Thm 4.3 none can work on these sets.
  1. *Ingham absorption* (Lemma 2.1): since |a_λ| ≤ 2∫_I|f| (Ingham 1950), cross-block errors only need to be ℓ¹-summable
     in absolute terms; only same-block errors must be relatively small.
  2. *Contour identity* (Lemma R): for h ∈ H^∞ and s > 0, ∫_I e_s h(e(t)) dt = (sin πs/π) ∫_0^1 r^{s−1} h(−r) dr.
     So the upward leakage of an analytic-type dual is a Hausdorff moment of h on the radius [−1, 0], and its ℓ¹ sum is
     ≤ (1/π) ∫_0^1 |h(−r)| dr/(1−r).
  3. *Cutoffs at z = −1*: the j-th dyadic piece of the MPS dual is multiplied by v_j = (1+z)/(1+z+ε²2^{−j}). This makes the
     radial Dini integral O(ε^{−2}) while costing only O(ε) relative error on the block's own coefficients.
     Without cutoffs the leakage grows like log L ([numerical], §7).
  4. *Downward leakage*: a discrete Hilbert sum ≤ (1 + π²/6)/π = 0.842 in ℓ¹, plus a Bessel term O(η).
- **Not proved / open:**
  - k-independence (first open test case: dyadic twists, §9);
  - interleaved unions of lattices with many runs;
  - bounded gap ratio.
  - No counterexample was found or attempted beyond §8.
- **Openness (checked 2026-12-09):** still open; nothing after 2026-12-06 bears on it (§10).

## 1. The class, and why it is the first case beyond the paper
**Definition (two-block sets).** Λ = Λ₁ ∪ Λ₂, finite, 1-separated, max Λ₁ < min Λ₂, Λ₁ ⊂ α + Z, Λ₂ ⊂ β + Z.

**Normal form.** Multiplying f by e_{−α} does not change |f|, so take α = 0. Write Λ₁ = A ⊂ Z with M = max A, and
Λ₂ = θ + B with θ ∈ [0, 1) and B ⊂ Z. Then 1-separation forces B ⊂ [M+1, ∞). We have f = P + e_θ Q with P = Σ_{n∈A} a_n e_n and
Q = Σ_{n∈B} b_n e_n. The weight is W = Σ_{n∈A}|a_n|/r_A(n) + Σ_{n∈B}|b_n|/(|A| + r_B(n)). This is exactly NOTE C11.

**Why it is the first non-trivial case.**
- Cases already covered:
  - one coset (Λ ⊂ α + Z): ∫_I|f| = ‖e_{−α}f‖_{L¹(T)}, so MPS applies with C_Z;
  - N fixed: Ingham gives C_N(1) ≥ 1/(2H_N);
  - all gaps ≥ g > 1: scaling plus Nazarov give C(g) > 0;
  - gaps → ∞: JKSW.
- Up to translation and conjugation, two-block sets are exactly the 1-separated sets with **one non-integer gap**: the smallest
  departure from a lattice that keeps unit gaps.
- They are where the known proof breaks. Paper Thm 4.3 shows Nazarov's diagonal-dominance step fails on Λ_M^θ for every
  bounded window.
- They contain Ingham's L² counterexample sets {±(n + (1+α)/2)}, which are translates of Λ_M^α. So at Δ = 1 the L²
  inequality fails on this class while the weighted L¹ inequality holds uniformly (Thm A).
- They are the subject of the paper's Question 7.1.
- Remark: in Z ∪ (Z + θ) every gap between the two cosets is ≥ 1 + min(θ, 1 − θ). So unit gaps occur only inside runs.

## 2. Tools
**Lemma 2.1 (Ingham absorption) [proved].** Let Λ be 1-separated and Λ = Λ' ⊔ Λ''. Let T ∈ L^∞(I), w_λ > 0 and u_λ = ā_λ/|a_λ|
for λ ∈ Λ' (u_λ = 1 if a_λ = 0). Assume:
- |∫_I e_λ T − u_λ w_λ| ≤ ρ₀ w_λ for λ ∈ Λ', with ρ₀ < 1;
- Σ_{λ∈Λ''} |∫_I e_λ T| ≤ L.

Then (1 − ρ₀) Σ_{λ∈Λ'} |a_λ| w_λ ≤ (‖T‖_∞ + 2L) ∫_I|f|.

*Proof.* Write ∫_I f T = Σ_λ a_λ ∫_I e_λ T.
- The Λ'-part has real part ≥ (1 − ρ₀) Σ |a_λ| w_λ.
- The Λ''-part is at most max_λ|a_λ|·L ≤ 2L ∫_I|f|, by Ingham's inequality ∫_I|f| ≥ ½ max|a_λ| (paper (1.3); Ingham 1950).
- Finally |∫_I fT| ≤ ‖T‖_∞ ∫_I|f|. ∎

**Lemma 2.2 (Bessel) [proved; standard].** If μ_1, …, μ_m are 1-separated and F ∈ L²(I), then Σ_k |∫_I F e_{μ_k}|² ≤ 2‖F‖²_{L²(I)}.

*Proof.* By duality it is equivalent to ∫_I |Σ c_k e_{μ_k}|² ≤ 2 Σ|c_k|². This follows from Selberg's majorant M ≥ 1_I, with
supp M̂ ⊂ [−1, 1] and M̂(0) = |I| + 1 = 2. ∎ Consequently Σ_k |∫_I F e_{μ_k}| ≤ √(2m) ‖F‖_{L²(I)}.

**Lemma R (contour identity) [proved; numerical check 1e−13].** For h ∈ H^∞(𝔻) and s > 0:
∫_{−1/2}^{1/2} e^{2πist} h(e^{2πit}) dt = (sin πs / π) ∫_0^1 r^{s−1} h(−r) dr.

*Proof.*
- Polynomials. For h = z^k both sides equal (−1)^k sin(πs)/(π(s+k)).
- Contour argument, equivalently. Use z^s with the principal branch on 𝔻 ∖ (−1, 0]. The circle integral (1/2πi)∮ z^{s−1}h dz
  equals the integrals along the two edges of the cut, which give (e^{iπs} − e^{−iπs}) ∫_0^1 r^{s−1} h(−r) dr / (2πi).
- General h ∈ H^∞. Apply the identity to h_ρ(z) = h(ρz) and let ρ ↑ 1. The left side converges since h_ρ → h in L¹(T). The
  right side converges by dominated convergence (|h_ρ| ≤ ‖h‖_∞ and r^{s−1} ∈ L¹(0,1)). ∎

*Corollary R′.* Let Σ ⊂ [1, ∞) be 1-separated. Then Σ_{s∈Σ} |∫_I e_s h| ≤ (1/π) ∫_0^1 |h(−r)| dr/(1−r), because
Σ_{s∈Σ} r^{s−1} ≤ Σ_{k≥0} r^k.

**Lemma 2.4 (MPS pieces; survey 2311.17714 §3, with weights from a rank function) [proved].**
Setup:
- Γ ⊂ Z is finite, R: Γ → {1, 2, …} is strictly increasing, and |u_n| = 1.
- Γ_j = {n : 2^j ≤ R(n) < 2^{j+1}} and f_j = Σ_{n∈Γ_j} (u_n/R(n)) z^{−n}.
- h_j is analytic in 𝔻, continuous on the closed disc, with Re h_j = |f_j| on T and Im h_j(0) = 0.
- g_j = exp(−η Σ_{r>j} h_r), with η ∈ (0, 1).

Then:
- (i) ‖f_j‖_∞ ≤ 1 and ‖f_j‖_2 ≤ 2^{−j/2}. Also |g_j| ≤ 1 on the closed disc, and |g_j| = exp(−ηΣ_{r>j}|f_r|) on T.
- (ii) ‖g_j − 1‖_2 ≤ κη 2^{−j/2}, where κ = 1/(1 − 2^{−1/2}) = 3.4142.
- (iii) If φ_j ∈ H^∞ with |φ_j| ≤ 1, then |Σ_j f_j g_j φ_j| ≤ E_η := 1/(1 − e^{−η}) on T.
- (iv) If moreover ‖g_jφ_j − 1‖_2 ≤ β 2^{−j/2} for all j, then T := Σ_j f_j g_j φ_j satisfies |T̂(−n) − u_n/R(n)| ≤ 4β/R(n) for
  n ∈ Γ.

*Proof.*
- (i): Γ_j has at most 2^j elements and each weight is ≤ 2^{−j}.
- (ii): use |1 − e^{−w}| ≤ |w| for Re w ≥ 0, and ‖h_r‖_2 ≤ √2‖f_r‖_2. This gives ‖g_j − 1‖_2 ≤ √2 η Σ_{r>j} 2^{−r/2} = κη2^{−j/2}.
- (iii): set s_j = Σ_{r≥j}|f_r|. Then x ≤ (1 − e^{−ηx})/(1 − e^{−η}) for x = |f_j| ∈ [0, 1], so
  Σ_j |f_j| e^{−η s_{j+1}} ≤ E_η Σ_j (e^{−η s_{j+1}} − e^{−η s_j}) ≤ E_η.
- (iv): write T̂(−n) = u_n/R(n) + Σ_j (f_j(g_jφ_j − 1))^(−n), and let j(n) be the block containing n.
  - For j < j(n), every frequency of f_j is −n′ with n′ < n, and g_jφ_j − 1 ∈ H^∞, so the term vanishes.
  - For j ≥ j(n), the term is ≤ ‖f_j‖_2 ‖g_jφ_j − 1‖_2 ≤ β2^{−j}.
  - Summing gives ≤ 2β 2^{−j(n)} < 4β/R(n). ∎

**Lemma 2.5 (cutoffs) [proved].** For δ > 0 let v_δ(z) = (1+z)/(1+z+δ). It is analytic on |z| < 1 + δ.
- |v_δ| ≤ 1 on the closed disc. On T this holds because |1+z+δ|² − |1+z|² = 2δ Re(1+z) + δ² ≥ 0; then use the maximum
  principle.
- ‖v_δ − 1‖²_2 = δ²/((1+δ)² − 1) = δ/(2+δ) ≤ δ/2.
- v_δ(−r) = (1−r)/(1−r+δ).

**Lemma 2.6 [proved].** Let J(K, δ) := ∫_0^1 r^K dr/(1−r+δ) for integers K ≥ 0. Then
J(K, δ) ≤ min{ 1/((K+1)δ), log(1 + 1/((K+1)δ)) + 0.56 }.

*Proof.* For the first estimate use 1/(1−r+δ) ≤ 1/δ and ∫_0^1 r^K dr = 1/(K+1). For the second, substitute x = 1 − r, use
(1−x)^K ≤ e^{−Kx}, and split at x = 1/(K+1).
- On [0, 1/(K+1)]: ∫ dx/(x+δ) = log(1 + 1/((K+1)δ)).
- On [1/(K+1), 1]: the piece is ≤ ∫_{1/(K+1)}^∞ e^{−Kx} dx/x = E_1(K/(K+1)) ≤ E_1(1/2) = 0.5598 for K ≥ 1, and it is absent for
  K = 0. ∎

## 3. Theorem B (a lattice run at the bottom is protected) [proved]
**Theorem B.** Let A ⊂ Z be finite, M = max A, a = |A|, and let Λ₂ ⊂ [M+1, ∞) be any finite set with A ∪ Λ₂ 1-separated.
For f = Σ_{n∈A} a_n e_n + Σ_{μ∈Λ₂} b_μ e_μ:
Σ_{n∈A} |a_n|/r_A(n) ≤ C_B ∫_I|f|, where C_B = min_{η,ε} [E_η + 2L_up(ε)]/(1 − 4κη − 2√2 ε) = 251.6 (η = 0.0171, ε = 0.122),
L_up(ε) = (1/π)(ε^{−2} + 2 log(1/ε) + 2.47).
By translation the same holds for A ⊂ α + Z.

*Proof.* Apply Lemma 2.4 to Γ = A with R = r_A, u_n = ā_n/|a_n|, φ_j = v_j := v_{δ_j} and δ_j = ε²2^{−j}.
Set T^A = Σ_j f_j g_j v_j.
- (a) |T^A| ≤ E_η, by Lemma 2.4(iii) and Lemma 2.5.
- (b) Own block. ‖g_jv_j − 1‖_2 ≤ ‖g_j − 1‖_2 + ‖v_j − 1‖_2 ≤ (κη + ε/√2) 2^{−j/2}. By Lemma 2.4(iv), for n ∈ A,
  ∫_I e_n T^A = T̂^A(−n) = u_n/r_A(n) + O_≤((4κη + 2√2 ε)/r_A(n)).
- (c) Leakage. Put h = z^M T^A = Σ_j (z^M f_j) g_j v_j ∈ H^∞; each z^M f_j is a polynomial because A ⊂ (−∞, M].
  - For μ ∈ Λ₂, ∫_I e_μ T^A = ∫_I e_{μ−M} h with s = μ − M ≥ 1. Corollary R′ gives
    Σ_μ |∫_I e_μ T^A| ≤ (1/π) ∫_0^1 |h(−r)| dr/(1−r).
  - Using |g_j(−r)| ≤ 1 and Lemma 2.5: |h(−r)| ≤ Σ_{n∈A} (r^{M−n}/r_A(n)) (1−r)/(1−r+δ_{j(n)}).
    Hence ∫_0^1 |h(−r)| dr/(1−r) ≤ Σ_{n∈A} J(M − n, δ_{j(n)})/r_A(n).
  - Let n_i be the element of rank i. Then M − n_i ≥ a − i and δ_{j(n_i)} ≥ ε²/i, so the sum is ≤ Σ_{i=1}^a J(a − i, ε²/i)/i.
    - For i ≤ (a+1)/2, use the first bound of Lemma 2.6: J/i ≤ 1/((a−i+1)ε²) ≤ 2/((a+1)ε²). At most (a+1)/2 terms contribute
      ≤ ε^{−2}.
    - For i > (a+1)/2, put k = a + 1 − i ∈ [1, m], m = ⌊a/2⌋. Then J/i ≤ (2/(a+1))[2log(1/ε) + log(1 + a/k) + 0.56], and
      Σ_{k≤m} log(1 + a/k) ≤ a[t log(1+1/t) + log(1+t)] ≤ 0.955a with t = m/a ≤ 1/2. The total is ≤ 2log(1/ε) + 0.56 + 1.91.
  - So the leakage is ≤ L_up(ε).
  - If Λ₂ ⊂ θ + Z it carries the extra factor |sin πθ|, since |sin πs| = |sin πθ|.
- (d) Apply Lemma 2.1 with Λ' = A, w = 1/r_A, ρ₀ = 4κη + 2√2ε, L = L_up(ε). ∎

## 4. Theorem C (a lattice run at the top is protected) [proved]
**Theorem C.** Let B ⊂ Z be finite and θ ∈ R. Let Λ₁ ⊂ (−∞, θ + min B − 1] be any finite set with Λ₁ ∪ (θ + B)
1-separated, and a := |Λ₁|. For f = Σ_{λ∈Λ₁} a_λ e_λ + Σ_{n∈B} b_n e_{θ+n}:
Σ_{n∈B} |b_n|/(a + r_B(n)) ≤ C_C ∫_I|f|, where C_C = min_η [E_η + 2(0.8420 + 2κ²η)]/(1 − 4κη) = 61.9 (η = 0.0335).

*Proof.* Apply Lemma 2.4 to Γ = B with R(n) = a + r_B(n), u_n = b̄_n/|b_n| and φ_j = 1. Set S = Σ_j f_j g_j and T^B = e_{−θ}S.
- (a) |T^B| ≤ E_η.
- (b) Own block. ∫_I e_{θ+n} T^B = Ŝ(−n) = u_n/R(n) + O_≤(4κη/R(n)).
- (c) Leakage to λ ∈ Λ₁. Split S = T₀ + D with T₀ = Σ_{n∈B} (u_n/R(n)) e_{−n} and D = Σ_j f_j(g_j − 1).
  - T₀ part. |∫_I e_{λ−θ} T₀| ≤ Σ_n (1/R(n)) / (π(θ + n − λ)). For n with r_B(n) = s, the k-th largest λ ∈ Λ₁ satisfies
    θ + n − λ ≥ s + k with k ≥ 0. So
    Σ_λ|…| ≤ (1/π) Σ_{s≥1} (1/(a+s)) Σ_{k=0}^{a−1} 1/(s+k) ≤ (1/π) Σ_s [1/(s(a+s)) + log(1 + a/s)/(a+s)]
    ≤ (1/π)(H_a/a + ∫_0^∞ log(1+1/y) dy/(1+y)) = (1/π)(H_a/a + π²/6) ≤ 0.8420.
    The integral is Li₂(1) = π²/6, and the sum is bounded by it because the summand is decreasing in s.
  - D part. By Lemma 2.4(ii), ‖D‖_2 ≤ Σ_{j≥j_0} κη 2^{−j/2} = κ²η 2^{−j_0/2}, where 2^{j_0} ≤ a + 1 < 2^{j_0+1}. Lemma 2.2 gives
    Σ_λ |∫_I e_{λ−θ} D| ≤ √(2a) κ²η √(2/(a+1)) < 2κ²η = 23.31η.
- (d) Apply Lemma 2.1. ∎

## 5. Theorem A (two blocks) [proved]
With the normal form of §1, Theorem B applies to A (with Λ₂ = θ + B) and Theorem C to θ + B (with Λ₁ = A). Adding them:
**W(a) ≤ (C_B + C_C) ∫_I|f| = 313.5 ∫_I|f|.** ∎

Remarks:
- The proof treats the blocks asymmetrically, and that is forced. The lower block's dual is of analytic type, so its upward leakage
  is radial (Lemma R) and needs the cutoffs. The upper block's weights are ≤ 1/(|A|+1), so its downward leakage is a convergent
  Hilbert sum.
- Theorem B does not need Λ₂ to be a lattice, and Theorem C does not need Λ₁ to be one. For example, if a lattice run A sits
  at the bottom and b arbitrary points sit above it, then ρ ≥ 1/(C_B + 2 log(1 + b/|A|)), using Ingham for the rest.
- Uniformity as θ → 0: by the |sin πθ| factor in Theorem B(c), the leakage vanishes in the integer limit.

## 6. Runs anywhere; k runs [proved]
**Theorem D.** Let Λ be finite and 1-separated, let Γ ⊂ Λ be a lattice run (consecutive elements of Λ in one coset α + Z),
and ℓ = #{λ ∈ Λ : λ < min Γ}. Then
Σ_{λ∈Γ} |a_λ|/R(λ) ≤ C_D ∫_I|f| with C_D = min_{η,ε} [E_η + 2(L_up(ε) + 0.842 + 2κ²η + √2κε)]/(1 − 4κη − 2√2ε) = 260.1.

*Proof.* Use the dual e_{−α} Σ_j f_j g_j v_j, built from Γ − α with global ranks R = ℓ + r_Γ and δ_j = ε²2^{−j}.
- Own block and sup norm: as in Theorem B.
- Upward leakage: as in Theorem B(c). Now δ_{j(n)} ≥ ε²/(ℓ+i) for the element of run-rank i, and the bounds reduce to the
  ℓ = 0 case:
  - J/(ℓ+i) ≤ 1/((a−i+1)ε²) in the first range;
  - x ↦ log(1 + x/y)/x is decreasing in the second range.
- Downward leakage: as in Theorem C(c), with D = Σ_j f_j(g_jv_j − 1). Here ‖g_jv_j − 1‖_2 ≤ (κη + ε/√2)2^{−j/2}, so the
  D part is ≤ 2κ(κη + ε/√2) = 23.31η + 4.83ε.
- Then apply Lemma 2.1 with Λ'' = Λ ∖ Γ. ∎

**Corollary E.** If Λ = R_1 ∪ … ∪ R_k is the decomposition into maximal lattice runs (R_1 < … < R_k, with a_i = |R_i| and
ℓ_i = |R_1| + … + |R_{i−1}|), then
W(a) ≤ [C_B + Σ_{i≥2} min{C_D, 2 log(1 + a_i/ℓ_i)}] ∫_I|f| ≤ 260.1 k ∫_I|f|.
The min with 2log(1 + a_i/ℓ_i) is Ingham's bound for one run. Hence:
- ρ(Λ, a) ≥ max{1/(260.1k), 1/(2H_N)};
- any family with ρ → 0 must have k → ∞, and in fact Σ_{i≥2} min{C_D, 2log(1 + a_i/ℓ_i)} → ∞;
- **a near-extremal configuration with ρ(Λ, a) = ρ has at least 1/(260.1ρ) − 1 non-integer gaps.** ∎

## 7. Numerics [numerical]
All runs used `nice -n 10`, ≤ 2 threads, a grid of 2^20 points, and random unimodular u_n.
Outputs: `code_B/dual_check.txt`, `code_B/leak_growth.txt`, `code_B/constants.txt`.
- **Lemma R** against adaptive quadrature: 5 random polynomials (degree 8–23), s ∈ (0.2, 6). Error ≤ 3·10^{−13}.
- **Duals of Theorems B and C** with η = 0.03 and ε = 0.25. The theoretical bounds are sup ≤ E_η = 33.8, relative errors
  ≤ 4κη + 2√2ε = 1.12 (B) and ≤ 4κη = 0.41 (C), L_up(0.25) = 6.76, and leakage of C ≤ 0.842 + 23.31η = 1.54.
  Configurations: full blocks with M ∈ {32, …, 2048} and |B| ∈ {M, 4M}; sparse random blocks; θ ∈ {0.05, 0.25, 0.5, 0.75, 0.95};
  A = [1, 16] with |B| up to 8192.
  - Observed sup|T^A| ≤ 2.79 and relative own errors ≤ 0.13 (B) and ≤ 0.013 (C).
  - Cut leakage of T^A ≤ 0.12 for M ≥ 32, ≤ 0.07 for M ≥ 128, and ≤ 0.56 for M = 16. It is smallest for θ near 0 or 1
    (0.0020 at θ = 0.05, 0.0036 at θ = 0.95, 0.019 at θ = 0.25), as the |sin πθ| factor predicts.
  - Leakage of T^B ≤ 0.14.
- **Cutoffs are necessary for the MPS dual** (`leak_growth.txt`, A = [1, 16], θ = 1/2, L up to 2^18):
  - with cutoffs the leakage saturates at 0.1427 (0.0998, 0.1406, 0.1425, 0.1427, 0.1427 at L = 2^6, 2^10, 2^13, 2^16, 2^18);
  - without cutoffs it is 0.534, 1.473, 2.233, 2.998, 3.509. Each factor 8 in L adds 0.765, and the predicted slope is
    (|T^A(−1)|/π) log 8 = 0.766.
- **Constants** (`constants.py`): C_B = 251.55, C_C = 61.93, C_D = 260.07, and 1/c_A = 313.5.
- **Elementary bounds** (`bounds_check.py`/`.txt`):
  - The J-sum of Theorem B(c), Σ_i J(a−i, ε²2^{−⌊log₂ i⌋})/i, stays below 1/ε² + 2log(1/ε) + 2.47 for ε ∈ {0.05, 0.12, 0.25, 0.5}
    and a ≤ 5000. It saturates in a at ≈ 17.0, 9.4, 5.1 and 2.6. So the ε^{−2} term is an artefact of the first-range estimate;
    a log²(1/ε) bound would cut C_B to about 100. This is not pursued.
  - The Hilbert sum of Theorem C(c) equals 0.318, 0.493, 0.520 and 0.5228 at a = 1, 10, 100 and 10⁴. The bound
    (H_a/a + π²/6)/π is 0.842, 0.617, 0.540 and 0.5239, so it is asymptotically sharp.
- **Non-lattice neighbours** (Theorems B and C allow arbitrary 1-separated reals in the other block). The neighbours were random
  reals with gaps 1 + Exp(0.6).
  - Theorem B: leakage of T^A into 400–600 such reals above M = 64 or 512 is 0.053 and 0.020.
  - Theorem C: leakage of T^B into 100–400 such reals below is 0.021 and 0.005, against a bound of 1.54.

## 8. Where the method stops
- **F1 [proved/numerical].** The MPS dual of the lower block without cutoffs has upward leakage
  ≈ (|sin πθ| |T^A(−1)|/π) log L, which is unbounded (§7). Some vanishing at z = −1 (t = ±1/2) is needed.
- **F2 [sketch]. k-dependence is intrinsic to Ingham absorption.**
  - Across a junction with relative shift β, the T₀ part of the upper run's dual leaks (|sin πβ|/π) × (discrete Hilbert
    transform of u_n/R(n)) into the lower run. For adversarial phases (u_n(−1)^n constant), its relative size at distance d
    below the junction is ≈ (|sin πβ|/π) log(R/d), which is unbounded. Its ℓ¹ mass is ≍ |sin πβ|.
  - The analytic-type upward leakage behaves the same way, being the same Hilbert sum seen through Lemma R.
  - So each junction must be paid for in ℓ¹, and Ingham's ℓ^∞ bound charges every junction separately. Summing per-run duals
    also adds up their sup norms E_η.
- **F3 [failed]. A single global dual with twisted blocks** F_j = Σ_i e_{−α_i} f_{j,i}.
  - What works: |T| ≤ E_η, since ‖F_j‖_∞ ≤ 1 and ‖F_j‖_{L²(I)} ≤ √2·2^{−j/2} by Lemma 2.2. The cutoffs vanish exactly at the
    jump t = ±1/2 of the twists, and the T₀ and Lemma R cross terms carry factors |sin π(α_i − α_{i'})|.
  - What fails: the cross terms of the corrections f_{j,i'}(g_jv_j − 1). Twisted pairings smear coefficients by the
    non-summable sinc kernel, so there is no pointwise (relative) bound. Lemma 2.2 gives O(η + ε) per run, with no sin factor
    (the factor π/|sin πβ| of the shifted Hilbert transform cancels it). The total is again O(k).
- **F4 [failed]. Interleaved unions of lattices.** In Λ ⊂ Z ∪ (Z+θ) the number of runs can be ≍ N. Alternating patterns are
  (1+τ)-separated with τ = min(θ, 1−θ), so they are covered by Nazarov with C(1+τ), but not uniformly in τ. Patterns with runs
  at all scales fall under F2.
- **F5 [failed]. Perturbation from Z** (Λ = {n + δ_n}, small δ_n). ‖f_Λ − f_Z‖_{L¹(I)} ≤ πΣ|a_n||δ_n| is not comparable with W.
  For piecewise-constant δ_n, the L¹ norms of the run projections of f_Z cost log factors. The run-dual approach above is the
  correct replacement, and it yields Corollary E.
- **No counterexample.** By Corollary E, a family with C → 0 needs ≥ c/ρ non-integer gaps with the logarithmic scale spread
  over many runs. Dyadic twists are the natural candidates; constructor A found ratio ≈ 0.92 of the integer value for them,
  with no decay.

## 9. Missing lemma (next case)
- **ML-B1 (dyadic twists) [conjecture].** Let Λ = ∪_{i≥0} (θ_i + ([2^i, 2^{i+1} − 1) ∩ Z)) with arbitrary θ_i ∈ [0, 1). This is
  1-separated because each junction gap is 2 + θ_{i+1} − θ_i ≥ 1. Then inf_{N,θ,a} ρ > 0.
  - Corollary E gives only ≥ 1/(260 log₂ N), which is worse than Ingham.
  - This is the first case where every junction carries a fixed share log 2 of the logarithmic weight, i.e. where the F2
    obstruction is active at every scale.
- **ML-B2 (k-independence) [open].** ρ ≥ c for unions of k lattice runs, uniformly in k. Every finite Λ is such a union, so
  ML-B2 is equivalent to C(1) > 0. Corollary E shows that only the dependence on k remains.
- What a proof of ML-B1 must do: cancel junction leakage rather than absorb it. A plausible route is a dual whose
  junction-adjacent coefficients are corrected recursively from the top run down (a Neumann series in the junction
  operators). It needs an operator-norm bound < 1 for the junction Hilbert operators in a norm mixing the relative weights
  1/R with ℓ¹ near junctions. We do not have one.

## 10. Openness re-check (2026-12-09)
- Web searches covered: Nazarov T = 1; MPS for real frequencies at the critical length; Z ∪ (Z+θ) L¹ bounds.
  - The surveys (2303.10919, 2311.17714 / Adv. Pure Appl. Math. 2024) and JKSW (2409.07093) still list T = 1 as open.
  - Only one item falls after 2026-12-06: arXiv 2612.11148 (submitted 2026-12-07), on minimal L¹ norms of integer polynomials
    with |a_k| ≥ 1. It has no non-harmonic content (grep for Nazarov / non-harmonic / Ingham: no hits).
  - Other recent items, 2610.14981 (uses JKS at T ≥ 72) and 2610.31956 (L² Riesz bases for Z ∪ (Z+δ) on two intervals), do
    not address the question.
- **Status: Nazarov's question remains open.**
- No prior art was found for the two-coset weighted L¹ inequality at Δ = 1 (Theorem A); novelty is "as far as we can tell".

## Claims ledger
- **B1** [proved; numerical 3e−13] Lemma R (contour identity) and Corollary R′.
- **B2** [proved] Lemma 2.1 (Ingham absorption); Lemmas 2.2, 2.4–2.6 (standard ingredients, constants as stated).
- **B3** [proved] Theorem B: a bottom lattice run is protected against arbitrary 1-separated frequencies above, C_B = 251.6.
- **B4** [proved] Theorem C: a top lattice run (global ranks) is protected against arbitrary 1-separated frequencies below,
  C_C = 61.9.
- **B5** [proved] **Theorem A: two-block sets satisfy ρ ≥ 1/313.5 uniformly.** This answers paper Q7.1 and proves NOTE C11 /
  constructor A ML1.
- **B6** [proved] Theorem D: any lattice run anywhere in Λ is protected, C_D = 260.1.
- **B7** [proved] Corollary E: k runs give ρ ≥ 1/(260.1k), plus the refined form. Near-extremals with ρ need ≥ 1/(260.1ρ) − 1
  non-integer gaps.
- **B8** [numerical; analytic sketch] Cutoffs are necessary for the MPS dual; the uncut leakage grows like
  (|T^A(−1)|/π) log L (slope matched to 3 digits).
- **B9** [sketch] F2: Θ(|sin πβ|) ℓ¹ leakage per junction, so Ingham absorption is k-dependent.
- **B10** [failed] F3–F5: global twisted dual, interleaved unions, perturbation from Z.
- **B11** [conjecture] ML-B1 (dyadic twists uniform); ML-B2 ⇔ C(1) > 0.
- **B12** [checked 2026-12-09] Still open; nothing relevant after 2026-12-06.
- All [proved] items await an independent audit. The highest-risk steps are:
  - Lemma 2.4(iv) with arbitrary rank offsets ℓ;
  - the J-sum in Theorem B(c);
  - the use of Lemma 2.2 in Theorem C(c) with a = |Λ₁| points.
