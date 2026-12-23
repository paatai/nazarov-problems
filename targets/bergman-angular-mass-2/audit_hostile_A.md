Curated by Paata Ivanisvili

# Hostile audit A — target `bergman-angular-mass-2` (problem N062)

**FINAL VERSION.** Work done Monday 21 December 2026, 21:45–23:46 PT.

Audited file: `constructor_A.md`, md5 98323cd9d5dea122d06702be29531e0d (checked). Also read: `constructor_A2.md` (additions, md5 c3c4d4dfb468740e8e3dfbd6fbe12c48), `blind_statements_A.md` (statements only, named in the task),
the sheet `problems/N062-*/problem.tex`, the block N062 of `catalog/recheck/sweep2_C1.md`, the first-run record (`targets/bergman-angular-mass/NOTE.md`, `AUDIT.md`).
No `blind_reconstruction_*` or `code_blind_*` file was opened.
Sources opened by me: Nazarov–Sodin (arXiv v1), Marshall–Smith (journal PDF, page images), Ortel–Smith (journal PDF, page images), Pérez-González–Ramos Fernández 2004 and 2009, Ramos Fernández–Pérez-González 2004.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (every ε ∈ (0,π), every f ∈ L¹_a with f(0) = 0; no univalence) | **VALID** |
| **Theorem 2(a)** (inequality if p(2−2ε/π) < 2+β; p > 0, β > −1) | **VALID** |
| **Theorem 2(b)** (failure if p(2−2ε/π) ≥ 2+β, equality included, univalent f_r) | **VALID** |
| **Corollary 3** (statement on κ ∈ L^∞, no quasiconformal theory) | **VALID** |
| **Reading for extremal dilatations** (conjecture of Ortel and Smith, 1988) | **VALID**, given the necessity half of the Hamilton–Krushkal–Reich–Strebel theorem |
| Match with the verbatim question of Nazarov and Sodin | exact, for all openings; also for functions of infinite norm (Remark 1(b)) |
| Lemmas 1, 2, Proposition 3 | VALID, constants not circular |
| Sections 10–13 (match, literature, sheet text) | **VALID WITH FIXES** (credit and wording only; section 2 below) |
| Novelty | Theorem 1, Corollary 3, Theorem 2(a) without univalence: **NEW AS FAR AS WE CAN TELL**. Theorem 2(b): **KNOWN for p ≥ 1** (stated in 2004 with the same range of ε), new only for ½ < p < 1. |

No error was found in any proof. I tried to break the statement analytically and numerically and failed (section 6).

## 2. Required fixes (none touches a proof)
1. **Credit for Theorem 2(b).** F. Pérez-González, J. C. Ramos Fernández, *Imágenes inversas de sectores de funciones en el espacio de Bergman con peso*, Rev. Colombiana Mat. 38 (2004), 17–25,
   p. 18, formula (2): for p ≥ 1 and β > −1 they take the Riemann maps f_n onto ℂ∖(1+Σ_{ε_n}), ε_n = π(p−1)/p − πβ/(2p) + 1/n, and state, without details ("se comprueba"), that for 0 < ε ≤ ε_∞ the integrals over the
   inverse images of the sectors stay bounded while ‖f_n‖ → ∞. Here ε_∞ = π(p−1)/p − πβ/(2p), and ε ≤ ε_∞ is the same condition as p(2−2ε/π) ≥ 2+β. (I checked their claim with the estimate of §7: the sector mass is ≤ C∫_0ρ^{β+1−q_n}ρ^{α_n(1+β)}dρ, bounded also for ε = ε_∞.)
   So for p ≥ 1 part (b), with the critical angle and with equality, is in print. Sections 7, 9.5, 11 and the sheet must say so. What §7 adds: a complete proof, functions holomorphic across the closed disc, and the range ½ < p < 1.
2. **Credit for the known univalent cases of (a), and the second open question that is answered.** Known for univalent f and all ε: p = 1, β ≥ 0 (Divulg. Mat. 12 (2004) 65–86, Theorem 1.2); p ≥ 1, β > 2p−1 (the paper in item 1,
   Theorem 1.1); 0 < p ≤ 1, β ≥ 0 (Pérez-González, Ramos Fernández, *Inverse images of sectors by functions in weighted Bergman–Orlicz spaces*, J. Aust. Math. Soc. 86 (2009), 233–247, Theorem 1.2 with φ(t) = t^p, Corollary 1.3 for β = 0). The last paper says on p. 234:
   "We do not know what happens for values of α between 2p−2 and 2p−1. It is another open question to see whether or not the univalence hypothesis in Theorem A can be dropped" (α is our β, Theorem A is Marshall–Smith).
   The same two questions are repeated in R. E. Castillo, J. C. Ramos Fernández, Bull. Belg. Math. Soc. Simon Stevin 14 (2007), 303–310, and in their survey, Bol. Mat. 18 (2011), 39–54. Theorem 2(a) answers both: if β ≥ 2p−2, then p(2−2ε/π) < 2p ≤ 2+β for every ε > 0.
   Moreover the 2004 paper opens (p. 18) with the general problem "given ε > 0, find the α > −1 and p ≥ 1 such that (1) holds for every f ∈ A^p_α with f(0) = 0", no univalence: Theorem 2 is the complete answer. This belongs in section 11 and in the paper; it strengthens the result.
   (Their sentence of 2009 that the estimate "is not true for any ε > 0 and α < 2p−2" must be read as "fails for some ε": by Theorem 2(a) it holds for ε > ε_∞.)
3. **Sheet text, "Proof in brief".** The sentence "By normal families this persists, for one fixed k, when the sector carries a very small part of the mass near the box" omits a hypothesis that the proof needs (Lemma 2: I(B_0) ≤ A·I(Q_0)).
   Write: "… when the sector carries a very small part of the mass near the box and the mass near the box is at most a fixed multiple of the mass of the box."
4. **Sheet text, class of functions in the weighted statement.** "More generally, for p > 0 and β > −1 the inequality … holds" must name the class: f ∈ A^p_β, f(0) = 0 (this is what Theorem 2 states). The reduction of infinite norm to finite norm in Remark 1(b) is written only for p = 1, β = 0; it extends verbatim to β ≥ 0
   (the weights (1−|z|²/ρ²)^β increase to (1−|z|²)^β), but for −1 < β < 0 it needs an extra argument. One that works (mine): the mean over ρ ∈ [1−2s,1−s] of (1−|z|²/ρ²)_+^β is ≤ C(1−|z|²)^β, while (1−|z|²/ρ²)^β ≥ (1−|z|²)^β; so if the sector mass of f were finite and its total mass infinite, some dilates f(ρz), ρ → 1, would violate Theorem 2(a). Hence the restriction can be dropped if this remark is added.
5. **Krushkal's paper.** Use S. L. Krushkal, *Extremal quasiconformal mappings*, Siberian Math. J. 10 (1969), 411–418. The reference "Dokl. Akad. Nauk SSSR 187 (1969) 267–269" in `blind_statements_A.md` is wrong: pages 266–269 of that volume are a paper of
   another author, and the author index of volume 187 has no paper by Krushkal.
6. **`constructor_A2.md`, remark 1** is not correct and should not be used: the printed paper of Marshall and Smith does have the bar, κ = k·f̄/|f|, in Theorem 1.2, in Theorem 1.3 and in the text on p. 95. (The bar disappears only in the text layer of the PDF.) There is no difference of conventions.
7. **Notation.** κ denotes the density constant in (3.1)–(5.2) and the dilatation in §8. Rename one of them in the paper.

Optional: say in §8 that only the necessity half (Hamilton; Krushkal) is needed for the conjecture; and that "dense" means: every open arc contains κ/|κ| on a set of positive measure.

## 3. The question (attack 1)
Source, Section 1, p. 3: "… a result of Marshall and Smith [3] that says that for any univalent analytic function f in 𝔻 and any sector S of opening α ∬_{f^{-1}S}|f|dArea ≥ κ(α)∬_𝔻|f|dArea, (1.6) where κ depends only on α. It remains an open question
whether (1.6) persists for arbitrary analytic functions f in 𝔻 vanishing at the origin." Sectors are defined on p. 1: S = {0 < |w| < ∞, θ_1 < arg w < θ_2}, α = θ_2−θ_1. No restriction on α is made, so the question is for all α; the content is in small α.
Theorem 1 with Remark 1 is exactly this statement: rotations are harmless, κ(α) = δ(α/2), infinite norm is covered by dilation (f(ρz) is bounded, δ does not depend on ρ, monotone convergence). α = 2π is trivial.
The precise restatement of the sheet is Theorem 1 word for word. Marshall–Smith (p. 94) ask the same: "it is an open problem to prove (1.1) without the restriction that f be univalent".

## 4. Proof, line by line (attack 3)
**3.1–3.3.** dA = e^{−2v}du dv; (1−e^{−2v})/v ∈ [1−e^{−2},2] on (0,1], so (3.1) holds for β of either sign. T_Q(D_k^0) = D_k(Q); T_Q(P_i) = Q^{(k)} for i ≡ j mod 2^k. The closures of Q_0, D_k^0, P_i lie in B_0 (P_i ⊂ [−2^k+1,2^k]×[2^k,2^{k+1}]). Under (3.2) B(Q) is embedded. Correct.
**3.4–3.5.** (S) follows from Schwarz–Pick and |d log|ζ|| ≤ |dζ|/Re ζ. I recomputed the Poisson kernel of the half disc from the conformal map −(w/ρ+ρ/w): it agrees with the formula to 3·10^{−16}, its minimum on [−½,½] is 0.1906 > 1/6. The bound d(ih_1,3i/4) ≤ log(1/h_1) holds on (0,½]. (`check_tools.py`)
**Lemma 1, step 0.** Zeros are excluded by the open mapping theorem, constants separately. |arg(−G)| = π−|arg G| ≤ π−ε, away from the cut; (π−ε)/α = π/2. Nothing uses ε ≤ π/2 or convexity. The case Re φ ≡ 0 is treated.
**Step 1.** Qualitative, C(k) = exp(diameter of L in B_0). **Step 2.** R = (−4,4)×(1/8,8) = B_0(1) ⊂ B_0(k): C_2 is absolute. **Step 3.** The base of the half disc is at height y/2 ≥ 2^{−k−1} > 2^{−k−2}, its top at y/2+3/2 ≤ 2. The exponent of 1/y is 1, as needed.
**Step 4.** H_λ ≥ ½ for |ζ| ≥ λ (Thales) and H_λ ≤ (8/π)|ζ|/λ: correct (numerically sup H_λ·λ/|ζ| ≈ 0.95). The half disc on the segment [−½,½]+½+iy lies in B_0; the chain from ½+i(y+¾), y+¾ ∈ (¾,7/4], to w_0 has length ≤ ¾, three Harnack steps of length ¼ with radius ½. C_3 = 2592/π, absolute.
**Step 5.** The layer-cake integral gives Cb^q y^{−(q−1)} (q > 1), Cb(1+log(1/y)) (q = 1), Cb^q (q < 1); integration against y^β over one dyadic layer gives 2^{−kτ} with τ = min(1+β, 2+β−q). C_1 depends on p, β, ε only. Correct.
*Independent proof of (i), mine, without Kolmogorov.* For q > 1: represent φ in a half disc with base at height y/2 by the Herglotz formula with a positive measure of mass ≤ Cb and a kernel ≤ C(1+1/|w−ζ|); Minkowski's inequality in L^q(0,1) gives ∫_0^1|φ(x+iy)|^qdx ≤ Cb^q y^{1−q}.
For q < 1: |φ|^q cos(πq/2) ≤ Re φ^q, which is positive and harmonic, so ∫_0^1|φ(x+iy)|^qdx ≤ Cb^q. For q = 1 the first argument gives the logarithm. So the lemma is right for two independent reasons (and the factor k+1 is needed only for q = 1).
**Choice of k.** Possible because τ > 0, and this is the only place where (H) is used. For p = 1, β = 0 one has 2+β−q = 2ε/π > 0 for every ε.
**Lemma 2.** Mass does not have to stay in B_0: only convergence on the closures of Q_0, D_k^0, P_i (compact in B_0) is used. I(B_0) ≤ A gives local bounds through subharmonicity of |G|^p (also for p < 1). The limit is not 0 because I(Q_0) = 1 survives. The limit omits Σ_ε: a closed disc L ⊂ G^{-1}(Σ_ε) is mapped into Σ_ε by G_j for large j, so its mass is 0, impossible. Finitely many conclusions, one subsequence. Correct.
**Constants.** Order k → c(k) → C' → (N, n_0, η) → A → δ' → δ_1; no loop. Overlap: v/ℓ_n ∈ (2^{−k−2},2^{k+2}) leaves ≤ 2k+4 values of n, and ≤ 2^{k+2}+1 values of j. Largest overlaps found by sampling for k = 1, 2, 3, 4: 48, 128, 256, 448; bounds N: 63, 153, 363, 845.
**Proposition 3 (the local-to-global step).** Bad boxes: ≤ ηM+(κ²N/δ')δ_1M = 2ηM. (5.1), (5.2): the powers of κ and ℓ_n are right. Every box Q' of generation ≥ n_0+k falls into one of the three classes, by its ancestor Q = Q'^{(k)}: Q good, ≤ ½M; Q bad and Q' good, ≤ 2^kC'·2ηM (here (5.2) is applied to Q', legitimate since its generation is ≥ n_0 ≥ k);
Q' bad, ≤ 2ηM. Sum ≤ (½+2η(2^kC'+1))M = ¾M. This is the point where escape of mass to the boundary is excluded, and it is excluded for every f whose sector mass is ≤ δ_1M, whatever f(0) is. Correct.
**Section 6.** Now the compactness in the disc is legitimate, since ¼ of the mass stays in {|z| ≤ ρ_0}. The limit f is not ≡ 0, f(0) = 0, so f(𝔻) is a neighbourhood of 0 and meets Σ_ε. Correct.
*Measurability, zeros.* f^{-1}(Σ_ε) is open; the zero set is countable. Zeros accumulating at the boundary play no role: in every fixed B(Q) the function is holomorphic, and zeros can occur only where the sector is visited.
*Dependence of constants.* The contradiction in Lemma 2 and in Section 6 is run for fixed (p,β,ε); so δ depends on (p,β,ε) only. No rate is claimed, and none follows.

## 5. Theorem 2(b) and Corollary 3 recomputed (attacks 4 and 5)
**(b).** ζ = 1−rz has Re ζ > 0 for |z| < 1/r; the arguments of ζ^{−α} fill (−απ/2,απ/2), of length απ < 2π: f_r is univalent and holomorphic in |z| < 1/r, f_r(0) = 0. −ζ^{−α} has |arg| = π−α|arg ζ| > ε, so the sector can be entered only through the summand 1; this gives |arg ζ| > π/2−C_4|ζ|^α for |ζ|^{−α} ≥ 2 (triangle inequality for angles, θ ≤ (π/2)sin θ, |1+w| ≥ |w|/2).
1−|z|² = r^{−2}(2ρcos φ−ρ²−(1−r²)): correct. Lower bound ≥ cI_r and upper bound with the extra factor ρ^{α(1+β)}: correct, for −1 < β < 0 as well (only β > −1 is needed to integrate y^β). I_r → ∞ exactly when q ≥ 2+β, so the ratio tends to 0 also at equality.
Direct quadrature (`fr_ratio.py`, 1−r² from 10^{−1} to 10^{−12}): at equality the ratio times log(1/(1−r²)) tends to a constant (four tests: (p,β,ε) = (1.5,0,π/3), (1,−½,π/4), (3,2,π/3), (0.7,−0.8,π/7)), i.e. the ratio tends to 0 logarithmically; above the threshold it tends to 0 like a power; below it stays bounded away from 0 (p = 1, β = 0, ε = 0.3: 0.0237 at 1−r² = 10^{−12}, extrapolated limit 0.0236). Winding numbers of the boundary curves confirm univalence.
**Corollary 3.** ‖φ_n−φ‖ → 1−‖φ‖ (dominated convergence), hence κφ = k|φ| if φ ≢ 0. If φ ≡ 0, φ_n(0) → 0 and Theorem 1 applies to ψ_n; for ψ_n ∈ S_1 the argument of κψ_n is at distance ≥ ε_1 from 0, cos ε_1 > 0, and the contradiction is as written. The constant c in the first alternative can be absorbed into φ. Correct.
**The conjecture (Ortel–Smith, p. 499, read in the original).** Theorem 1 there: κ bounded measurable, π/2 < θ < π/2+arctan(1/2C(B)), sgn κ ∈ S(θ)∪{0} a.e.; then κ is extremal if and only if κ = k·sgn f̄ with k ∈ [0,1), f in the unit sphere of L¹_a. After Corollary 2: "it is easy to conjecture that the number π/2+arctan(1/2C(B)) may be replaced by π in Theorem 1, but a proof of this is not known to us."
Marshall–Smith, p. 95, restate it as density of the arguments. Corollary 3 with Hamilton–Krushkal gives "only if" for every θ < π; the "if" part is the sufficiency half (Reich–Strebel), since ∫κf = k‖f‖ for κ = k·f̄/|f|. So the conjecture is proved in its original form.
**The theorem used.** Hamilton (Trans. AMS 138 (1969) 399–406, Theorem 1) and Krushkal (1969): an extremal κ has sup{|∫κφ| : ‖φ‖₁ = 1} = ‖κ‖_∞; Reich–Strebel (1974): converse, for the disc. The statement in §8 (unit disc, same boundary values, ‖κ‖_∞ < 1, pairing ∫κφ without a bar) agrees with Ortel–Smith p. 499, Marshall–Smith Theorem 1.2 and the statement in the supplement by Earle and Kra to Ahlfors' *Lectures* (Theorem 4). No hypothesis is missing.
**Optional strengthening of Corollary 3 (mine, one line).** The same proof gives more: if the first alternative fails, then for every open arc I ≠ ∅, every k' < k and every compact K ⊂ 𝔻 the set {z ∈ 𝔻∖K : |κ(z)| > k', κ(z)/|κ(z)| ∈ I} has positive measure. Indeed, if it is a null set, then a.e. on ψ_n^{-1}(S_1)∖K
either |κ| ≤ k' or the argument of κψ_n is at distance ≥ ε_1 from 0, so k|ψ_n|−Re(κψ_n) ≥ (k−max(k', k cos ε_1))|ψ_n| there, and ∫_K|ψ_n| → 0. This contains Huang's version of the theorem of Ortel and Smith (values of modulus ≤ k' < k are allowed outside the sector) for all θ < π.
**Consistency with known extremals.** κ = k·ḡ/|g| with g meromorphic on the closed disc is extremal if and only if g ∈ L¹_a or g has a boundary pole of order exactly 2 (Ortel 1982): at a double pole arg g runs over a full circle. The affine stretches of a strip (g = (1−z²)^{−2}) and of a chimney are extremal and not of the first form; the arguments of g are dense. Real extremal κ are constant (Ortel–Smith, Corollary 2). All agree with Corollary 3.

## 6. Attempts to build a counterexample (attack 2)
*Where a counterexample would have to live.* If the sector mass is o(1), then (Section 6 of the proof) all mass goes to the boundary, so it must be passed on from scale to scale. A function that omits Σ_ε near a box is −φ^α and loses mass at the average rate 2^{−2ε/π} per generation (ε < π/2). To keep its mass over many generations it must visit Σ_ε with a fixed proportion of the mass. Heavily unbalanced neighbourhoods (exponential growth) are the only other way out, and they are charged to the heavier neighbours. For p > 1 the rate is 2^{−(2−αp)}, which is no loss at all when αp ≥ 2: this is the known counterexample.
*Explicit families* (`families.py`; R = worst sector ratio divided by ε/π, so R = 1 for z^n; ε = 5°, 10°, 20°, 45°; the worst direction of the sector is taken): z^n: 1. z·exp(Mz), z·exp(Mz^8): 0.83–1. z·exp of the Poisson-type singularity: 0.99. Singular inner factor: 0.98. Koebe function and Koebe(z^5): 0.99. z(1−z)^{−2.9}: 0.89. Lacunary sums and products −z∏(1−0.9z^{2^j}), 1−exp(lacunary): 0.65–0.93 (here and below for ε ≤ 20°).
1−φ^α with φ the Herglotz transform of a six-scale atomic measure or of a Riesz product: 0.74–0.91. g−g(0) with g onto a thin sector: 0.64–0.68. The univalent f_r (single atom): 0.15 at ε = 5°, 0.19 at 10°, 0.30 at 20° for 1−r = 10^{−6}, with a positive limit. In these examples, splitting the mass over several scales or points increases the ratio.
*Optimizer over polynomials* (`polymin.py`, L-BFGS on a smoothed indicator, continuation in the degree, random restarts; values recomputed with the sharp indicator on a finer grid). Smallest ratios found, divided by ε/π:

| ε | n=4 | 8 | 12 | 16 | 24 | 32 | 48 | 64 |
|---|---|---|---|---|---|---|---|---|
| 5° | 0.484 | 0.289 | 0.219 | 0.180 | 0.160 | 0.128 | 0.124 | 0.109 |
| 10° | 0.506 | 0.309 | 0.236 | 0.199 | 0.163 | 0.144 | 0.125 | 0.114 |
| 20° | 0.551 | 0.359 | 0.285 | 0.247 | 0.209 | 0.189 | 0.168 | 0.156 |
| 90° | 0.885 | 0.822 | – | 0.786 | – | 0.763 | – | 0.750 |

The gain per doubling of n shrinks by a factor of about 0.5–0.6 each time, so the values point to positive limits (rough extrapolation: 0.08·ε/π for 10°, 0.11·ε/π for 20°, 0.73·ε/π for 90°). These are upper bounds for the minimum over degree n and evidence only; for n ≥ 48 there were few restarts. The stored polynomials for n = 8 and 64 were re-evaluated by an independent routine (`recheck_polymin.py`, Horner, no FFT): agreement within 0.2 %.
*Test of the threshold with non-univalent polynomials* (`polymin_p.py`, n = 4, 8, 16, 32; decay exponents between n and 2n):

| p, β, ε | side of the threshold | smallest ratios | exponents |
|---|---|---|---|
| 2, 0, 70° | fails (q−2−β = 0.44) | 0.195, 0.131, 0.089, 0.058 | 0.57, 0.57, 0.61 |
| 2, 0, 90° | fails (equality) | 0.292, 0.239, 0.187, 0.151 | 0.29, 0.35, 0.31 |
| 2, 0, 110° | holds (−0.44) | 0.415, 0.361, 0.329, 0.307 | 0.20, 0.14, 0.10 |
| 2, 0, 130° | holds (−0.89) | 0.561, 0.515, 0.487, 0.471 | 0.12, 0.08, 0.05 |
| 1, −½, 30° | fails (0.17) | 0.090, 0.056, 0.037, 0.026 | 0.67, 0.60, 0.50 |
| 1, −½, 45° | fails (equality) | 0.156, 0.111, 0.083, 0.065 | 0.49, 0.42, 0.35 |
| 1, −½, 70° | holds (−0.28) | 0.298, 0.253, 0.222, 0.200 | 0.24, 0.19, 0.15 |

On the "holds" side the exponents shrink towards 0; on the "fails" side they stay large (there f_r gives power decay with exponent ≥ min(q−2−β, α(1+β)), and only logarithmic decay at equality). This agrees with Theorem 2. (One more case on the "holds" side, (3,4,20°), is not yet in the asymptotic range at n = 32: exponents 1.85, 1.53, 1.14.)
*Infinitely many separated scales* (`selfsim.py`). G(w) = w^{−2}h(log w) on the half-plane with h(ζ+T) = h(ζ) puts the same mass on every scale e^{jT}; truncated and moved to the disc it gives competitors with as many generations as one likes, and their ratio tends to a ratio over one period cell. Minimising over trigonometric polynomials h of degree K = 1, 2, 4, 8, 16, 32
for ε = 10° gives, in units of ε/π, 0.513, 0.410, 0.310, 0.270, 0.230, 0.216 for T = 2; 0.557, 0.454, 0.345, 0.288, 0.239, 0.214 for T = 4; 0.594, 0.472, 0.382, 0.321, 0.277, 0.228 for T = 8. For ε = 45° and T = 2: 0.815, 0.773, 0.691, 0.637, 0.604, 0.587. The gains shrink and the values stay well above the polynomial minima. So keeping mass on infinitely many scales costs a fixed proportion of visits to the sector, as Proposition 3 says.
*Attack on Lemma 1(i)* (`lemma1_rate.py`): maximising ∫_{D_k}/∫_{Q_0} over positive combinations of up to 24 Poisson-type kernels with poles at height 2^{−k−2}, for ten triples (p,β,ε), k ≤ 8: the maximum divided by (k+1)2^{−kτ} stays between 0.28 and 1.8 and does not grow except (very slowly) at q = 1, as it should.

## 7. Novelty (attack 6)
*Searches (21 December 2026).* Citing works of Marshall–Smith (13) and Ortel–Smith (10) in two citation databases, and of the weighted-case papers; a bibliographic database; arXiv abstracts; web searches in English, Spanish, Chinese and Russian for the argument (range, image domain, value set) of extremal dilatations or Beltrami coefficients, for Hamilton sequences and arguments, and for sectors and Bergman functions without univalence.
The problem collection of Hayman and Lingham (2019) contains a related problem (8.9, the norm for κ = sgn Re z) but not this conjecture. Opened: the papers listed at the top, Castillo–Ramos Fernández 2007 and 2011 (the passages on this question), Huang's 1994 note, Ortel 1982, Fehlmann 1988, Earle–Kra.
- **Theorem 1:** the question was stated as open in 1999, 2004, 2007, 2009 and 2011. Later papers treat univalent functions or normalized classes. No proof or disproof found. NEW AS FAR AS WE CAN TELL.
- **Corollary 3 / conjecture of Ortel and Smith:** known: θ < π/2+arctan(1/2C(B)) (1988), θ < π/2+arcsin(1/(2C(B)−1)) (Huang 1993). I found nothing that covers all θ < π; in the later literature on extremality and unique extremality that I could search (Reich, Strebel, Božin–Lakic–Marković–Mateljević, Shen, Yao, Fehlmann) there is no result on the arguments of general extremal dilatations. NEW AS FAR AS WE CAN TELL. (The handbook chapters of Reich (2002) and Krushkal (2005) cite Ortel–Smith; I could not open their text. The text of Huang's 1993 paper was not available either; its theorem is quoted in his note of 1994.)
- **Theorem 2(a):** new for non-univalent f; for univalent f new outside {p ≤ 1, β ≥ 0} and {p ≥ 1, β > 2p−1}; it answers the open range 2p−2 ≤ β ≤ 2p−1.
- **Theorem 2(b):** known for p ≥ 1 (item 1 of section 2); for β = 0, p > 1 also Marshall–Smith, Example 4.3; for p = 1, −1 < β < 0 also Divulg. Mat. 2004, Section 4.
The proof is short and uses only classical tools, but the statement is not trivial: exact omission of a sector is classical (Smirnov, Cargo, Hansen 1970: such functions lie in H^s for s < 1/α, hence in A^p_β for pα < 2+β); the new step is that this survives when the sector carries a small part of the mass, by Lemma 2 and the count of boxes in Proposition 3.

## 8. Wording that I accept for the sheet
```latex
\textbf{Answer: yes.} For every $\varepsilon\in(0,\pi)$ there is $\delta(\varepsilon)>0$ such that
$\int_{f^{-1}(\Sigma_\varepsilon)}|f|\,dA\ge\delta(\varepsilon)\int_{\mathbb D}|f|\,dA$ for every holomorphic $f$ in $\mathbb D$ with
$f(0)=0$; univalence is not needed. More generally, let $p>0$, $\beta>-1$. The inequality with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ holds
for all holomorphic $f$ with $f(0)=0$ and finite right-hand side, with a constant depending on $p,\beta,\varepsilon$ only, if and only if
$p(2-2\varepsilon/\pi)<2+\beta$. (For $p\ge1$ and univalent $f$ the failure in the complementary range was noted by P\'erez-Gonz\'alez and
Ramos Fern\'andez in 2004; their question about $2p-2\le\beta\le2p-1$ is answered positively.) Consequently, by the theorem of Hamilton
and Krushkal, the conjecture of Ortel and Smith holds: if an extremal dilatation $\kappa$ of the disc is not of the form
$k|\varphi|/\varphi$ with $\varphi\in L^1_a$, then its arguments are dense in the unit circle, that is, $\kappa/|\kappa|$ lies in every open
arc on a set of positive measure. No explicit value of $\delta(\varepsilon)$ is claimed.
```
The "Proof in brief" of the constructor is accepted with item 3 of section 2. Status label: solved (positive answer); "new as far as we can tell" for Theorem 1, Theorem 2(a) and Corollary 3.

## 9. Files and limits
`code_audit_A/` (one process, one thread): `check_tools.py` (tools of Lemma 1, overlap, density, averaging step of item 4), `fr_ratio.py` (Theorem 2(b)), `lemma1_rate.py`, `families.py`, `polymin.py`, `recheck_polymin.py`, `polymin_p.py`, `selfsim.py`; outputs in the `.out` files, optimal coefficients in the `.json` files.
Numerics are evidence only; the verdicts rest on sections 4 and 5. In `families.py` a first version with a uniform angular grid gave a spurious value for a function concentrated on an arc of length 10^{−6}; the version in the folder uses graded grids.
