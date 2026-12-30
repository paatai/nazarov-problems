Curated by Paata Ivanisvili

# N129: what is left of the question lim sup A_n^meas = 4 after Theorems T and S

Written by the integrator, 30 December 2026. It uses Theorem T and Theorem S of `constructor_T.md`, and Proposition B and Lemma D0 of `../turan-constant-four-C2/constructor_C2b.md`. **It has one reader so far, the integrator; it was not part of the two checks of Theorem T.** On the sheet only the last two sentences of the section "What is still open" use it, and they say so.

## 1. Notation and constants

A *sum of order m* has the exact list of its frequencies (with multiplicity) of m+1 elements; S(p) is its spread. A *block* B of a list is a sublist of consecutive elements. Efin is the class of finite unions of disjoint closed intervals of positive length in [0,1], w_E is the canonical measure of E ∈ Efin, and D_E(p;b) = log|p(b)| − ∫ log|p| dw_E. So |p(b)| ≤ e^{D_E(p;b)} sup_E|p|.

* δ₀ > 0: Theorem T. For all n, all lists of n real numbers and all |E| ≤ δ₀|I|: sup_I|p| ≤ (4|I|/|E|)^{n−1} sup_E|p|.
* κ₁ > 0: Theorem S (iii). If Λ has N ≥ 2 elements and spread ≤ κ₁(N−1), then D_E(q;0) ≤ (N−1) log(4/|E|) for all E ∈ Efin and q ∈ H_Λ with q(0) ≠ 0.
* K = K(1/10): Proposition B. If p has order m ≥ 1, S(p) ≥ Km and p(b) ≠ 0, then for one extreme frequency λ the sum p~ = p′ − iλp has order m−1, p~(b) ≠ 0, and D_E(p;b) ≤ D_E(p~;b) + log(4/|E|) − 0.13 for all E ∈ Efin.
* c₀ > 0: by the theorem of the sheet N234 there is an absolute c₀ with sup_I|p| ≤ 2^{n−1} sup_E|p| for all n ≥ 2, all lists of n real numbers and |E| ≥ (1−c₀)|I|.
* Lemma D0: D_E(q;b) ≤ m(log(4/|E|) + 7) for every sum q of order m and b ∈ [0,1].

**All these numbers are absolute.** δ₀, κ₁, K and c₀ do not depend on n, on the list, on I or on E: in the proof of Theorem T all quantities o(1) are functions of |E| only, κ₁ = κ₀/50 with the absolute κ₀ of Theorem Q, and K(η) depends on η only.

## 2. The statement

**Theorem R.** (i) Let ε ∈ (0,1), δ₀|I| ≤ |E|, and let Λ be a list of n real numbers. Suppose that no block B of Λ with |B| ≥ εn satisfies
  κ₁(|B|−1) < |I|·spread(B) < (2K/(εδ₀))(|B|−1).                                              (1)
Then sup_I|p| ≤ e^{8εn} (4|I|/|E|)^{n−1} sup_E|p| for all p ∈ H_Λ.

(ii) Suppose that for every η > 0 there is a number m₀(η) such that
  D_E(q;0) ≤ m( log(4/|E|) + η )                                                                (2)
for all m ≥ m₀(η), all E ∈ Efin with δ₀ ≤ |E| ≤ 1−c₀, and all sums q of order m with κ₁m < S(q) < Km and q(0) ≠ 0. Then A_n^meas → 4.

In words: only sets with δ₀|I| ≤ |E| ≤ (1−c₀)|I| are left, and lists with a block of a fixed proportion of the elements whose normalised spread |I|·spread(B)/(|B|−1) is neither small nor large.

## 3. Proof

**Step 1 (one side of the maximum point).** Let p ∈ H_Λ, p ≠ 0, I closed, |p(x₀)| = max_I|p|. Let I₊ be one of the two closed intervals into which x₀ divides I, |I₊| > 0, |E∩I₊| > 0. An affine map (and x ↦ −x) gives I₊ = [0,1], x₀ = 0. The frequencies are multiplied by |I₊| (and by −1), so blocks go to blocks, and |I₊|·spread is unchanged. Put δ = |E∩I₊|/|I₊|. The set {x ∈ [0,1] : |p(x)| ≤ sup_E|p|} is a finite union of closed intervals and points and contains E∩I₊. So it contains some E₁ ∈ Efin with |E₁| = δ, and |p(0)| ≤ e^{D_{E₁}(p;0)} sup_E|p|. Put l = log(4/δ) and D = D_{E₁}( · ;0).

**Step 2 (the chain).** p₀ = p has order M ≤ n−1. As long as p_j has order m_j ≥ 1 and S(p_j) ≥ Km_j, let p_{j+1} be the sum of Proposition B for b = 0. We stop at p_k with m_k = 0 or S(p_k) < Km_k. Then k + m_k = M and
  D(p) ≤ k(l − 0.13) + D(p_k).                                                                  (3)
Let B_j be the smallest block of Λ (in the new scale) that contains the exact list of p_j. It has the same spread as p_j, and m_j ≤ |B_j|−1. A step removes one end element of the exact list, so |B_{j+1}| ≤ |B_j|−1 and k + |B_k| ≤ n.

**Step 3 (proof of (i)).** Put ε₂ = εδ₀/2. If both parts of I at x₀ have length ≥ ε₂|I|, let I₊ be one with |I₊|/|E∩I₊| ≤ |I|/|E|. Otherwise let I₊ be the longer part; then |E∩I₊| ≥ |E| − ε₂|I| ≥ (1−ε/2)|E| and |I₊|/|E∩I₊| ≤ e^ε|I|/|E|. In both cases |I₊| ≥ ε₂|I| and l ≤ log(4|I|/|E|) + ε.
If m_k = 0, then D(p_k) = 0. Let m_k ≥ 1, so |B_k| ≥ 2.
If |B_k| < εn, then D(p_k) ≤ m_k(l+7) ≤ (|B_k|−1)l + 7εn by Lemma D0.
If |B_k| ≥ εn, then in the old scale |I|·spread(B_k) = S(p_k)|I|/|I₊| < Km_k/ε₂ ≤ (2K/(εδ₀))(|B_k|−1). By (1), |I|·spread(B_k) ≤ κ₁(|B_k|−1), and so S(p_k) ≤ κ₁(|B_k|−1). As p_k ∈ H_{B_k}, Theorem S (iii) for the list B_k gives D(p_k) ≤ (|B_k|−1)l.
In all cases D(p) ≤ kl + (|B_k|−1)l + 7εn ≤ (n−1)l + 7εn ≤ (n−1) log(4|I|/|E|) + 8εn. (If m_k = 0, use k ≤ n−1 and l > 0.) ∎

**Step 4 (proof of (ii)).** Let 0 < η ≤ 1, n ≥ 2, and let Λ, I, E, p be arbitrary. Choose I₊ with |E∩I₊|/|I₊| ≥ |E|/|I|. Then δ ≥ |E|/|I|. If δ ≤ δ₀, Theorem T for I₊ and E∩I₊ gives |p(x₀)| ≤ (4/δ)^{n−1} sup_E|p|. If δ ≥ 1−c₀, the last but one point of Section 1 gives |p(x₀)| ≤ 2^{n−1} sup_E|p|. Let δ₀ < δ < 1−c₀. We use (3). If m_k = 0, then D(p_k) = 0. If S(p_k) ≤ κ₁m_k, Theorem S (iii) for the exact list of p_k gives D(p_k) ≤ m_kl. If κ₁m_k < S(p_k) < Km_k, then (2) gives D(p_k) ≤ m_k(l+η) for m_k ≥ m₀(η), and Lemma D0 gives D(p_k) ≤ m_kl + 7m₀(η) for m_k < m₀(η). Hence D(p) ≤ Ml + ηM + 7m₀(η) ≤ (n−1)l + 2η(n−1) if n−1 ≥ 7m₀(η)/η. In all cases sup_I|p| ≤ (4e^{2η}|I|/|E|)^{n−1} sup_E|p| for n ≥ n₀(η), so A_n^meas ≤ 4e^{2η}. On the other hand A_n^meas ≥ A_n ≥ 4·2^{−1/(n−1)}. ∎

## 4. Remarks

1. **The upper end of the range is Km, not 3m.** The removal step for S(p) ≥ 3m (Proposition 5 of `../turan-constant-four-Z/constructor_Z.md`) is proved only for |E| ≤ δ₁ with a small absolute δ₁: an error term of the size C(m+S) must be small compared with m/|E|. These sets are already settled by Theorem T. For |E| ≥ δ₀ only Proposition B is available, and there K is a large absolute number (Cη^{−6} in the blind reconstruction). Numerical tests of the constructor suggest that 3m is sufficient for all |E|, but there is no proof.

2. **The condition (2) is about the canonical mean, not about the supremum.** From sup_I|q| ≤ e^{o(m)}(4|I|/|E|)^m sup_E|q| for all q in the range alone I cannot derive the inequality for lists of larger spread which contain a block in the range. In the chain (3) the ratios |p_{j+1}/p_j| are controlled only in the mean over E, and the set where they are large may be the set where |q| is large. So "only the range κ₁(n−1) ≤ S|I| ≤ K(n−1) is left" is correct for the statement (2), and for lists themselves in the form of (i), with blocks.

3. **The base point must be an end point.** For b in the interior the inequality (2) is false: for E = [0,1], b = ½ and q(x) = (e^{2πix}−1)^m one has D_E(q;b)/m = −∫log sin(πx) dw_E(x) = 1.5060…, and log 4 = 1.3862… This is why one side of the maximum point is chosen in Step 1. (Known to constructor C, third text, Remark 5; computed again.) For b = 0 I found no counterexample: one multiple zero, S/m ≤ 60, nine sets E; and a local search over sums of order 2, 3, 4, 6 with S/m ≤ 12 for eight sets E (`code_integration/`). This is evidence only.

4. **The first sufficient condition in the section "What is still open" of the sheet** (it is enough to prove (T) for every fixed ratio |E|/|I|, uniformly in E and in the frequencies) is correct. With Theorem T only the ratios in [δ₀, 1−c₀] are necessary, and the grid of ratios δ₀ < δ₁ < … with quotients ≤ 1+η does not depend on n. Theorem R (ii) is the sharper form: it restricts the lists, too.

5. **Mixtures.** Step 3 adds one more admissible property of a block to Theorem E of constructor C: spread(B) ≤ κ₁(|B|−1)/|I|. The proof is the same: the last block B_k may have this property, and then D(p_k) ≤ (|B_k|−1)l by Theorem S (iii). So for |E| ≥ δ₀|I| the inequality with the factor e^{8εn} holds if every block B with |B| ≥ εn has one of the properties (W), (G), (F), (A) of that theorem or this one. (The improved form of the theorem on mixtures, Theorem 4 of `../turan-constant-four-C3/constructor_C3.md`, contains such blocks as the case q = 1 of its property (A), there with κ₁ depending on ε.) (In the blind version of Theorem E the exact lists Λ_k are used in place of the blocks; this makes no difference.)

6. **What is open after that.** Fixed ratios δ₀ < |E|/|I| < 1−c₀, and lists with a block B, |B| ≥ εn, such that |I|·spread(B)/(|B|−1) lies between κ₁ and C/ε, B has more than κ₀n different elements also after finitely many small groups are replaced by points, and B has gaps longer than 0.65/|I|. Theorem M6 (`../turan-constant-four-M6`) settles lists inside one progression with step ≥ 2.8/|I|, whatever elements occur; so the example "3j, 1 ≤ j ≤ 3n/2, without a random third" of an earlier version of this note is no longer open. First open examples with |I| = 1, |E| = ½: the union of the progressions 2k and 2n+3k, 1 ≤ k ≤ n/2; the numbers 3k+ε_k with independent random ε_k ∈ [0,1]; the number 0 repeated n/2 times together with n+1, …, 3n/2. (None of these lists is symmetric. For symmetric lists one first has to check the condition on zeros in Theorem 1.7 of `paper/turan-constant-four-lists`.)
