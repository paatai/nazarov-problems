# Hostile audit 1 — target `weak-boundedness` (N036 / P030-Q2)

Auditor: hostile auditor 1 (with literature-novelty duty). Object audited: `constructor_A.md`, **version 4** (2026-12-07),
sections §0–§4 and §7–§8 (F1, F2, P1, P2, P3, E1, S, the §0 diagram). §5–§6 (S′, R′, Lemma Q, R) are audited by hostile
auditor 2 and are taken here as black boxes only for the coverage check of §0.
Interpretation: `NOTE.md` §2, version 1.1 (μ on ℝ^N with μ(B(x,r)) ≤ r^d; CZ kernels with size and Hölder smoothness in
both variables; all truncations T_ε, ε > 0, uniformly; closed axis-parallel cubes; closed balls; ∃A ≥ 1, C < ∞).
Source check: the quoted passage of NTV 2003, §0.3.3, pp. 166–167, and the CZ-kernel definition of §0 (p. 153) were compared
with `data/pdf/P030.txt`; NOTE §1–§2 reproduce them faithfully.

Status of this file: work in progress (first save). Sections are filled in as the audit proceeds.

## 1. F1, F2 (§1)
**F1(a).** 1_{ε<|x−y|≤r} = 1_{|x−y|>ε} − 1_{|x−y|>r}, so P^{(r,ε)} = P_ε − P_r and every bound C·μ(·) for the one-sided family
gives 2C·μ(·) for the two-sided one (in (W2)/(W4) both halves separately). Conversely P^{(r,ε)}(E,F) = P_ε(E,F) when
r > diam(E∪F). Checked. **F1(b).** If (W2)_a holds with (A,C), then max ≤ Cμ(AaQ) (μ(AQ) ≤ μ(AaQ)); if max ≤ Cμ(A'Q) then
(W2)_a holds with A = A' (μ(A'Q) ≤ μ(A'aQ)). Checked; same for balls.
**F2.** Integrand bounded by C_Kε^{−d} on E×E, μ⊗μ(E×E) < ∞, Fubini, swap. Checked, also P_ε(F,E) = −P_ε(E,F).
Verdict F1: VALID. F2: VALID.

## 2. P1, P2, P3 (§2)
**Lemma P1.** Checked line by line.
* Hypothesis |x−y| ≥ s(x)+s(y): for complementary closed half-spaces the segment [x,y] meets Σ at some p, so
  |x−y| = |x−p|+|p−y| ≥ s(x)+s(y); for E ⊂ B̄(c,ρ), F ⊂ ℝ^N∖B(c,ρ): s(x) = ρ−|x−c|, s(y) = |y−c|−ρ, and
  |x−y| ≥ |y−c|−|x−c| = s(x)+s(y). Correct.
* (i) μ(Σ) = 0: Σ∩B(0,R) is covered by ≲ (R/δ)^{N−1} balls of radius δ, so μ(Σ∩B(0,R)) ≲ R^{N−1}δ^{d−N+1} → 0. Correct;
  removing μ-null sets changes neither side.
* (ii) Covering bound: s(·) is 1-Lipschitz, so the disjoint balls B(z_i,s/2) lie in {s ≤ 3s/2} ∩ B(y,R+s/2) ⊂ B(y,2R)
  (R ≥ s). Lebesgue measure of {s ≤ 3s/2} ∩ B(y,2R) ≤ 3s·c_N(2R)^{N−1}: for a hyperplane trivially; for a sphere by polar
  coordinates around c, using H^{N−1}(∂B(c,u) ∩ B(y,r)) ≤ c_N r^{N−1} uniformly in u (whole sphere if u ≤ r, a cap otherwise).
  Count ≤ C₂(N)(R/s)^{N−1}; the balls B(z_i,s) cover by maximality; closed balls also have μ ≤ s^d (limit from above). Correct.
* (iii) Dyadic annuli 2^ks ≤ |x−y| < 2^{k+1}s (k ≥ 0) cover {|x−y| ≥ s}; (ii) with R = 2^{k+1}s ≥ 2s gives
  Σ_k (2^ks)^{−d}C₂2^{(k+1)(N−1)}s^d = C₂2^{N−1}Σ_k2^{−k(d−N+1)} = C₀ < ∞ exactly because d > N−1. Symmetric split
  R₁/R₂ correct. (If μ(E) or μ(F) = ∞ the claim is trivial.)
Verdict P1: **VALID**.

**Proposition P2.** The 2N pieces F_{i,±} partition aQ∖Q, each lies in the closed half-space complementary to one containing
Q, so P1 applies; Σ_{i,±}(μ(Q)+μ(F_{i,±})) = 2Nμ(Q)+μ(aQ∖Q) ≤ 2Nμ(aQ), giving (2.1) with 4NC_KC₀. The identities
P_ε(aQ,Q) = Φ_ε(Q)+P_ε(aQ∖Q,Q), P_ε(Q,aQ) = Φ_ε(Q)+P_ε(Q,aQ∖Q) are correct (split of the y-set, resp. x-set). Both directions
then follow with A' = max(A,a) and F1(b). Balls: aB∖B ⊂ ℝ^N∖B(c,r), B ⊂ B̄(c,r), P1 with Σ = ∂B(c,r) (constant 2C_KC₀
even suffices). Only the size bound of K is used; truncation only decreases |K|-integrals. Robustness: P1 needs only
"complementary closed half-spaces / inside–outside a sphere", so open, half-open and rotated cubes, and open balls, are all
covered; moreover for d > N−1 hyperplanes and spheres are μ-null, so open/closed versions coincide.
Verdict P2: **VALID**.

**Corollary P3.** For N = 1 closed intervals are closed balls with the same dilates, so (W1) ≡ (W3), (W2)_a ≡ (W4)_a, and P2
applies (d > 0 = N−1). Robust to open/half-open intervals since μ has no atoms (μ({x}) ≤ r^d → 0).
Minor inaccuracy (no effect): the parenthetical "C₀ = 1/(1−2^{−d}) since μ(Slab_s ∩ B(y,R)) ≤ μ(B(p,s))" is right for the
hyperplane (= point) case, which is the only case P3 uses; for a "sphere" {c±ρ} in ℝ the slab is two intervals (constant 2/(1−2^{−d})).
Verdict P3: **VALID**.

**Overclaim in the text after P3 (fix required).** The sentence "Consequence: every counterexample needs N ≥ 2 and d ≤ N−1"
does not follow: P2 links cubes with cubes and balls with balls only, and the cube–ball implications for N ≥ 2, N−1 < d ≤ N
are open (as §8 and the NOTE ledger row 4' themselves say). Fix: "every counterexample to (W1)⇔(W2)_a or (W3)⇔(W4)_a needs
N ≥ 2 and d ≤ N−1; every counterexample to any of the 12 implications needs N ≥ 2."

## 3. Example E1 (§3)
**Kernel (§3.1).** Ψ(z) = z₁χ(|z|) is C^∞ (χ vanishes near 0), odd, supported in {1/2 ≤ |z| ≤ 2}. For x ≠ y only j with
2^j|x−y| ∈ (1/2,2) contribute (at most 2 values; the text says 3, harmless), locally finitely many, so K is C^∞ off the
diagonal. Antisymmetry from oddness of Ψ. Size: ≤ 3·(2/|x−y|)·2‖Ψ‖_∞. Gradient: ∇_x of one term is
2^j∇φ_j(x)Ψ(·) + 2^{2j}(φ_j(x)+φ_j(y))∇Ψ(·), |∇φ_j| ≤ 2^jβ, so |∇_xK| ≤ 12(β‖Ψ‖_∞+2‖∇Ψ‖_∞)|x−y|^{−2}; on the segment [x,x']
(|x−x'| ≤ |x−y|/2) one has |z−y| ≥ |x−y|/2, giving the Lipschitz bound with constant 48(…); the y-variable by antisymmetry.
This is exactly the NOTE §2 condition with d = 1, α = 1, at all scales (also |x−y| large: φ_j stays bounded with
|∇φ_j| ≤ 2^jβ). **Correct.**

**Lemma 3.1.** Support: 2^j|(t−u, −2η)| < 2 ⇒ |t−u| < 2^{1−j} ≤ (a−1)/2, so with |t| ≤ 1/2 the u-window lies in [−a/2,a/2].
Substitution u = t − 2^{−j}s: 2^j(x−y) = (s, −ρ), Ψ = sχ(√(s²+ρ²)), φ_j(y) = cos(2^jβt − βs), the factor 2^j cancels du.
Expanding cos(A−βs) and using oddness of the weight leaves sin(2^jβt)·γ(ρ). Sign conventions (x on the lower layer, the
inner variable y on the upper one) agree with P_ε(E,F) = ∫_F∫_E K(x,y)dμ(y)dμ(x). **Correct.**
Facts on γ: γ(ρ) = 0 for ρ ≥ 2 (χ(2) = 0); |γ| ≤ ‖χ‖_∞∫_{|s|≤2}|s| = 4‖χ‖_∞ (the text's 8‖χ‖_∞ is a valid upper bound);
γ(0) = 2∫_{1/2}^2 s sin(βs)χ(s)ds > 0 since βs ≤ 2β ≤ π/2 for m ≥ 3; for ρ ≤ 1/8 any non-zero term needs |s| ≥ (1/4−1/64)^{1/2}
> 0.48, so √(s²+ρ²)−|s| ≤ ρ²/0.96 and |γ(ρ)−γ(0)| ≤ (1/0.96)‖χ'‖_∞ρ²·4 ≤ 4.2‖χ'‖_∞ρ². **Correct.**

**Lemma 3.2.** Re-derived independently: the zero-sum condition Σε_r2^{i_r} = 0 with sorted i₁ ≥ … ≥ i₄, ε₁ = +1, forces
i₁ ≤ i₂+1; i₁ = i₂ gives only pairings; i₁ = i₂+1 forces ε₂ = −1 and then (i₃,ε₃) = (i₄,ε₄) = (i₂−1,−): 12 orderings × 2
signs = 24 tuples per i ∈ [i₀+1, i₀+k−2], product of signs −1. Pairing tuples: 3·(2k)² − 6k (all-equal tuples {p,p,p̄,p̄}
are counted by exactly two matchings; there are 6k of them), product +1. So ∫F⁴ = (12k²−6k−24max(k−2,0))/16 ≤ 3k²/4, and
Hölder (exponents 3/2, 3) gives ∫|F| ≥ (k/2)^{3/2}(3k²/4)^{−1/2} = (k/6)^{1/2}. **Correct.** Numerically: the exact formula
matches an aliasing-free grid for k = 1…18 and ∫|F| ≥ (k/6)^{1/2} holds there (`code_audit1/audit_E1.py`).

**Measure (§3.4).** Consecutive heights differ by k/η_{k+1} = k·2^{j₀+k+4} ≥ 2^{j₀+5} ≥ 256. A disc of radius r ≤ 1 meets at
most one block, i.e. two horizontal segments: mass ≤ 4r. Radius r > 1: at most 1+(2r+2)/16 ≤ r+1 blocks of mass ≤ 1+a: mass
≤ 2(1+a)r. This covers every disc (any centre, any radius) and closed discs by a limit. Normalisation μ = μ₀/C_μ scales the
left sides of (W1)–(W4) by C_μ^{−2} and the right sides by C_μ^{−1}: ratios still → ∞. **Correct.**

**Verification (§3.5).**
* (W1),(W3) with C = 0 by F2, for every ε and every bounded set. Correct.
* ¬(W2)_a: for k ≥ k₀(a), Q_k ∩ supp μ₀ = closure of S_k^−, (aQ_k∖Q_k) ∩ supp μ₀ = S_k^+ (vertical range of aQ_k is
  [Y_k−(1+a)/2, Y_k+(a−1)/2] ∋ Y_k+η_k as η_k ≤ 2^{−j₀−4} < (a−1)/2; other blocks at vertical distance ≥ (k−1)/η_k > a+2).
  For ε < 2η_k the truncation is void on S^−×S^+, and P_ε(aQ_k,Q_k) = 0 + ∫_{G_k}Σ_jI_j(t)dt (finite sum, so the exchange is
  trivial). The four j-ranges: j ≥ J_k+4 gives ρ_j ≥ 2 hence 0; J_k < j ≤ J_k+3 gives |I_j| ≤ γ_∞ (Lemma 3.1 applies since
  j ≥ j₀); j₀ ≤ j ≤ J_k gives γ(ρ_j)sin(2^jβt) with ρ_j = 2^{j−J_k−3} ≤ 1/8 and Σ|γ(ρ_j)−γ(0)| ≤ 4.2‖χ'‖_∞/48 ≤ 0.1‖χ'‖_∞;
  j < j₀: |I_j| ≤ 2^j·2‖Ψ‖_∞·2^{2−j} and I_j ≠ 0 needs 2^j(a+1) > 1/2, so ≤ N_a such j. Hence I = γ(0)F_k + E_k,
  |E_k| ≤ E* independent of k, t. With ∫_{−1/2}^{1/2}F_k = 0 (odd), ∫F_k^+ = ½∫|F_k|, 1-periodicity (frequencies
  2π2^{j−m}, j ≥ m) and Lemma 3.2 with i₀ = j₀−m ≥ 0: P_ε(aQ_k,Q_k) ≥ ½γ(0)(k/6)^{1/2} − E*. For fixed A and large k, AQ_k
  meets only block k, μ₀(AQ_k), μ₀(A·aQ_k) ≤ 1+a. Quantifiers: for every (A,C) one finds k and ε < 2η_k violating both
  halves (P_ε(Q_k,aQ_k) = −P_ε(aQ_k,Q_k)). **Correct.**
* ¬(W4)_a: chord half-length at height Y_k−η_k is (1/2−η_k²)^{1/2} ≥ 1/2, top of B_k at Y_k < Y_k+η_k, and
  |(u,Y_k+η_k)−(0,Y_k−R_k)|² = u²+R_k²+1/2+η_k² ≤ a²R_k² for k ≥ k₁(a). The phrase "distance to the other blocks is
  ≥ (k−1)/η_k − 2" is loose; what is needed (and true for k ≥ k(A)) is (A+1)R_k = (A+1)/(4η_k) < (k−1)/η_k − 1 (lower
  neighbour) and (A−1)R_k < k/η_{k+1} − 1 = 2k/η_k − 1 (upper neighbour), for AB_k and, with A = a, for aB_k. With that,
  P_ε(aB_k,B_k) is literally the same integral as P_ε(aQ_k,Q_k). **Correct** (presentation fix optional).
* Robustness: open/half-open cubes and open balls change Q_k, aQ_k, B_k, aB_k only by μ₀-null sets (segment endpoints;
  the inclusions S_k^− ⊂ B_k, S_k^+ ⊂ aB_k are strict for large k). Rotated cubes: the positive conditions hold for all sets,
  the negative ones use axis-parallel cubes. E1 is insensitive to all ambiguities listed in NOTE §2.
* Numerics (evidence): `code_audit1/audit_E1.py` computes the full cross interaction with the complete kernel (all j,
  including j < j₀, where Lemma 3.1 does not apply), with a different bump χ, for a = 1.5, m = 3, k = 1…9: the difference
  P − γ(0)∫F_k^+ is ≤ 5·10^{−3} and does not grow (0.005, 0.0012, 0.0011, −0.0002, 0.0005, 0.0001, 0.0002, 0.0001, 0.0002),
  while γ(0)∫F_k^+ grows like √k.
Verdict E1: **VALID** (optional presentation fixes: "at most 2 values of j"; make the block-separation condition for AB_k explicit).
