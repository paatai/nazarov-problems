# Hostile audit 1 — target `weak-boundedness` (N036 / P030-Q2)

Auditor: hostile auditor 1 (with literature-novelty duty). Object audited: `constructor_A.md`, **version 4** (2026-12-07),
sections §0–§4 and §7–§8 (F1, F2, P1, P2, P3, E1, S, the §0 diagram). §5–§6 (S′, R′, Lemma Q, R) are audited by hostile
auditor 2 and are taken here as black boxes only for the coverage check of §0.
Interpretation: `NOTE.md` §2, version 1.1 (μ on ℝ^N with μ(B(x,r)) ≤ r^d; CZ kernels with size and Hölder smoothness in
both variables; all truncations T_ε, ε > 0, uniformly; closed axis-parallel cubes; closed balls; ∃A ≥ 1, C < ∞).
Source check: the quoted passage of NTV 2003, §0.3.3, pp. 166–167, and the CZ-kernel definition of §0 (p. 153) were compared
with `data/pdf/P030.txt`; NOTE §1–§2 reproduce them faithfully.

Status of this file: final. Scratch code: `code_audit1/audit_E1.py`, `code_audit1/audit_S.py` (numerical evidence only).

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

## 4. Example S (§4)
**g, Θ, θ_j (§4.1).** supp g ⊂ [3/4−δ, 7/4+δ] ⊂ (5/8,15/8) (δ < 1/8 since supp ω is a compact subset of (−1/8,1/8)), 0 ≤ g ≤ 1,
∫g = 1, Σ_n g(s+n) = ω*1 = 1 (the indicator sum is 1 off a null set). ∫θ_j = 2. **Correct.**
**Lemma 4.1.** Folding the integral over periods and Σ_nθ_j(s+n2^{−j}) = 2^jΣ_n[g(2^js+n)+g(−2^js−n)] = 2^{j+1}
(g(|x|) = g(x)+g(−x) because g vanishes on (−∞,0]). **Correct**; numerically exact (`code_audit1/audit_S.py`, j = 9, random
periodic step function: 1.176490 vs 1.176490).
**Digits.** frac(2^{Mi}t) ∈ [0,1/4) ∪ [3/4,1) iff (b_{Mi+1},b_{Mi+2}) ∈ {00,11}, so s_i = sign cos(2π2^{Mi}t) a.e.; frac maps
[−1/2,1/2) measure-preservingly onto [0,1), so digits are i.i.d. fair; S is odd. The 1D form B^ε equals
∫∫f'(t)f(u)K₁(t,u)1_{|t−u|>ε} (θ_i even). **Correct.**

**Lemma 4.2.** Checked step by step.
(1) x_i depends on digits up to b_{M(i−1)+2}: constant on dyadic intervals of length 2^{−(M(i−1)+2)}; |I∖Good_i| ≤
(2^{M(i−1)+2}+1)·2^{2−Mi} ≤ 2^{5−M}. (2) On Good_i the window [t−2^{1−Mi}, t+2^{1−Mi}] ⊃ supp θ_i(t−·) stays in I and in one
dyadic interval, so χ_G(t−s) = P_t(t−s) with P_t 2^{−Mi}-periodic (digits b_{Mi+1},… only); Lemma 4.1 gives 2m_i(t), and
over one period the digits b_{Mi+1},… are i.i.d. fair, so the period mean is P(x_i+ς_i+…+ς_k > 0). |R_i| ≤ 4·2^{5−M} (even
2·2^{5−M}). (3) The W-digits b_{Mi+3},…,b_{Mi+M} are ≡ 3,…,M−1,0 (mod M), never block digits (≡ 1,2) since M ≥ 6 > 2; W is
uniform on 2^{M−2} cell points and independent of (𝔅,F'); the Riemann-sum error is ≤ 2π2^{−M}; 4∫_{q/4}^{(q+1)/4}cos 2πv dv
= (2/π)(+1,−1,−1,+1) for q = 0,1,2,3 = (2/π)s_i. (4) E[s1{y+s>0}] = ½1{y ∈ {0,1}} for integer y; S'_i even ⇒
E[s_iχ_Gm_i] = ½E[m_i1{S'_i=0}]. (5) x_i ≥ 0 ⇒ m_i ≥ P(ς_i+…+ς_k > 0) ≥ 1/4 (= 1/2 for an odd number of signs, ≥ (1−1/2)/2
for an even number ≥ 2); the global flip of (s_{i'})_{i'≠i} is measure preserving, fixes {S'_i = 0} and maps x_i ↦ −x_i;
C(2n,n)4^{−n} ≥ (4n)^{−1/2} with 2n = k−1 gives P(S'_i=0) ≥ (2k)^{−1/2}. (6) Arithmetic: 2k·(2/π)(8√(2k))^{−1} = √k/(2√2π),
error k(8π+256)2^{−M}. (7) θ_i*1_I = 2 off a set of measure ≤ 2^{2−Mi} inside I; ∫c_iχ_G = (1/π)P(S'_i=0)+O(2π2^{−M});
∫_I c_i(θ_i*χ_G) = O(4π2^{−M}+2^{7−M}) since m_i is independent of s_i; per-scale error ≤ (8π+144)2^{−M}. **Correct.**
Numerics (M = 6, k = 3, grid 2^{−23}): per-scale values of 2T_i: 0.31285, 0.31823, 0.31899; of the B(1_I,χ_G) terms:
0.31285, 0.31822, 0.31882; predicted main terms 0.31831 each (the first scale feels the ends of I). Independent of, and
consistent with, the constructor's M = 5 run (note M = 5 violates the lemma's hypothesis M ≥ 6; evidence only anyway).

**Lemma 4.3.** Only scales with 2^{−Mi} < 2·(diameter) act (g vanishes on [0,5/8]); Σ_{2^{−Mi}<2ℓ}2^{−Mi} ≤ 2ℓ/(1−2^{−6})
≤ 2.04ℓ. (a) interior part: κ∫_{J'}c_i with κ = ∫θ_i^ε ∈ [0,2] and |∫_{J'}c_i| ≤ 2^{−Mi}/π; boundary part ≤ 2·2^{2−Mi}; per
term ≤ (2/π+8)2^{−Mi} ≤ 9·2^{−Mi}; total ≤ 18·2.04|J| ≤ 37|J|. (b) ∫|f'|(θ_i*|f|) ≤ 2min(‖f‖₁,‖f'‖₁) using 0 ≤ f,f' ≤ 1.
(c) for t ∈ F, θ_i^ε*1_E(t) ≠ 0 forces dist(t,∂F) < 2^{1−Mi} (the segment from t to a point of E leaves the interval F):
measure ≤ 2^{2−Mi}; for u ∈ E, dist(u,F) < 2^{1−Mi} confines u to a 2^{1−Mi}-neighbourhood of the near endpoint of each of the
≤ 2 components: measure ≤ 2^{2−Mi}; so each term ≤ 2^{3−Mi} (text: 2^{4−Mi}, valid), total ≤ 32·2.04ℓ ≤ 66ℓ. **Correct.**
Numerics: 12 random intervals/truncations, max |B^ε(1_J,1_J)|/|J| = 0.32, max |B^ε(1_E,1_F)|/ℓ = 0.07.

**Kernel (§4.1 end).** The (k,i) term needs (5/8)2^{−M_ki} < |x−y| < (15/8)2^{−M_ki} and min(|x₂−Y_k|,|y₂−Y_k|) < 1/4.
Annuli for distinct i are separated (15/8 < (5/8)2^{M_k}), strips for distinct odd k are ≥ 160 apart, so the supports of
distinct terms are disjoint closed sets and at each point at most one term (with all its derivatives) is non-zero. Symmetric
(Θ radial), |K| ≤ 4/|x−y|, |∇_xK|+|∇_yK| ≤ 2·2^{2M_ki}(‖ζ'‖_∞+2π+2‖g'‖_∞) ≤ C₁|x−y|^{−2} with C₁ independent of k, i;
Lipschitz CZ condition by the segment argument; second variable by symmetry. **Correct.**

**Measure (§4.2).** Block k occupies heights [Y_k−k−1, Y_k+η_k]; gap to block k+2 is 40k+40−k−3−η ≥ 39k. r ≤ 1: one block,
mass ≤ 6r. r > 1: all spines lie on {x₁ = 0} (≤ 2r), layers of ≤ 1+r blocks (mass 1 each): ≤ 4r. **Correct.**
"Where K lives": spines are at vertical distance ≥ 1 > 1/4+1/32 from Y_k; ζ(±η_k) = 1, so on one layer K = K₁. **Correct.**

**Lemma 4.4.** |g(2^{M_ki}((t−u)²+4η_k²)^{1/2}) − g(2^{M_ki}|t−u|)| ≤ 2‖g'‖_∞2^{M_ki}η_k, supported in |t−u| < 2^{1−M_ki};
Σ_i2^{M_ki} ≤ 2·2^{M_kk}; total ≤ 64‖g'‖_∞η_k2^{M_kk}·min ≤ ‖g'‖_∞·min since η_k2^{M_kk} = 2^{−M_kk}. Truncation mismatch set
{|t−u| ≤ ε < |x−y|}: relevant only if ε ≳ (5/8)2^{−M_kk} (else K = K₁ = 0 there), u-measure ≤ 8η_k²/ε, |K| ≤ 4/ε: ≤
32η_k²ε^{−2}·min ≤ min. **Correct.** (4.1) follows by splitting into the four layer pairs (same layer exact, two cross terms
each with error ≤ (‖g'‖+1)·min). **Correct.**

**Verification (§4.3).**
* ¬(W1): Q_k ∩ supp μ₀ = closure of L_k^− plus one spine point; for ε < 2^{−M_kk}/2 (below every active distance (5/8)2^{−M_kk})
  Φ_ε(Q_k) = B_k(χ_{G_k},χ_{G_k}) ≥ √k/(2√2π) − 1/4 (k(8π+256)2^{−M_k} ≤ 281.2/1200 < 1/4). μ₀(AQ_k) ≤ 1+A for large k.
  ¬(W2)_a: aQ_k contains both layers entirely (horizontal [−a/2,a/2] ⊃ I, vertical up to Y_k+(a−1)/2 ≥ Y_k+η_k) and only
  block k for k ≥ k₀(a), so f_{aQ_k} = 1_I and P_ε(aQ_k,Q_k) = B_k(1_I,χ_{G_k}) + O(1) ≥ (√2/π)√k − O(1); μ₀(A·aQ_k) ≤ 1+Aa.
  Both halves coincide by symmetry. Quantifiers fine. **Correct.**
* (W3) with A = 3: reduction to one block is legitimate (spines invisible, blocks do not interact, U_k disjoint so
  Σ_kμ₀(3B∩U_k) ≤ μ₀(3B)). R < 2^{−M_kk}/4: K = 0 on B×B. Otherwise f_B = 1_D + f_O (complementary densities on D),
  |B^ε(f_B,f_B)| ≤ 37|D| + 2·4k|O| + 4k|O| by Lemma 4.3(a),(b) (n ≤ k). Chord estimate |w_−−w_+|² ≤ |w_−²−w_+²| =
  4|z₂−Y_k|η_k ≤ 4(R+η_k)η_k, also when one chord is empty; |O| ≤ 2|w_−−w_+|. Case R ≥ 4: B̄(x₀,2R) ⊂ 3B contains the spine
  piece {0}×[Y_k−min(2R−1,k+1), Y_k−1] (distance from x₀ ≤ (1/4+(s+η_k)²)^{1/2} ≤ 2R for s ≤ 2R−1, R ≥ 1), so
  μ₀(3B∩U_k) ≥ min(2R−2,k) ≥ min(R,k); R ≤ k: 12k|O|/R ≤ 48√2k(η_k/R)^{1/2} ≪ 1; R > k: 12k|O| ≤ 12k ≤ 12μ₀(3B∩U_k).
  Case 2^{−M_kk}/4 ≤ R < 4: R ≥ 2η_k, every t ∈ I with |t−t₀| ≤ R carries exactly one layer point within √2R of x₀, so
  μ₀(3B∩U_k) ≥ min(R,1/2); with |O| ≤ 4(2Rη_k)^{1/2}: 12k|O| ≤ 96√2k2^{−M_kk/2}·R ≤ R for R ≤ 1/2, and
  12k|O| ≤ 96√2kη_k^{1/2} ≤ 1/2 for 1/2 < R < 4 (M_k ≥ 12); both ≤ min(R,1/2).
  Total constant ≤ 37+12+2+2‖g'‖_∞ ≤ 52+2‖g'‖_∞. **Correct.** The decisive case is the huge ball of E1 type (contains L_k^−
  only, |O| = 1, Φ ≍ √k): its 3-fold dilate contains the whole spine (mass k). This is the purpose of the spine and it works.
* (W4)_a with A = 3a: D ⊂ D_a (C_σ ⊂ C_σ^a), f_{aB∖B} = 1_{D_a∖D} + f_{O_a} − f_O ≥ 0, decomposition by bilinearity correct;
  Lemma 4.3(c) applies to (D_a∖D, D) inside D_a; the O-terms are ≤ 4k|O| + 4k|O_a| + 4k|O| and the (W3) case analysis
  applies verbatim to the disc aB (radius aR ≥ 2^{−M_kk}/4, meets the layers), giving 12k|O_a| ≤ 12μ₀(3aB∩U_k); |D_a| ≤
  μ₀(aB∩U_k). Small R: Φ_ε(B∩U_k) = 0, pair distances < (1+a)2^{−M_kk}/4 < (5/8)2^{−M_k(k−1)} once 2^{M_k} > 2(1+a)/5, so
  only scale k acts and Lemma 4.3(b) with n = 1 gives ≤ 4μ₀(B∩U_k); finitely many k < k₀(a) handled with constant 4k₀(a).
  Both halves equal by symmetry; the half P_ε(B,aB) is normalised by μ₀(3a·aB) ≥ μ₀(3aB). **Correct.**
* Robustness: positive conditions are about balls; with open balls C_± are open intervals and the analysis is unchanged.
  Negative conditions: open/half-open Q_k, aQ_k differ from the closed ones by μ₀-null sets (for large k the inclusions are
  strict). Rotated cubes: the negative conditions use axis-parallel cubes, which are among the rotated ones. Insensitive.
Verdict S: **VALID** (all constants check; no fix needed).

## 5. The §0 diagram (coverage of the 12 ordered pairs)
Ordered pairs (i,j), i ≠ j, and the example claimed to kill each (an example with (Wi) ∧ ¬(Wj) kills (i,j)):

| pair | killed by | pair | killed by | pair | killed by |
|---|---|---|---|---|---|
| (1,2) | E1 | (2,1) | R | (3,1) | S |
| (1,3) | S′ | (2,3) | S′ | (3,2) | E1, S |
| (1,4) | E1, S′ | (2,4) | S′ | (3,4) | E1 |
| (4,1) | S | (4,2) | S | (4,3) | R′ |

E1 = W1∧W3∧¬W2∧¬W4 kills (1,2),(1,4),(3,2),(3,4); S = W3∧W4∧¬W1∧¬W2 kills (3,1),(3,2),(4,1),(4,2);
S′ = W1∧W2∧¬W3∧¬W4 kills (1,3),(1,4),(2,3),(2,4); R = W2∧¬W1 kills (2,1); R′ = W4∧¬W3 kills (4,3). The union is all 12
pairs; the list in §0 is accurate. The logic is right and the parameter a is handled correctly (each example is built for
the given a, which is what "for a fixed a > 1" requires). What this audit establishes: E1 and S are valid, so 7 of the 12
pairs fail in ℝ², d = 1, every a > 1: (W1)⇏(W2)_a, (W1)⇏(W4)_a, (W3)⇏(W2)_a, (W3)⇏(W4)_a, (W3)⇏(W1), (W4)_a⇏(W1),
(W4)_a⇏(W2)_a. The other five, (W1)⇏(W3), (W2)_a⇏(W3), (W2)_a⇏(W4)_a, (W2)_a⇏(W1), (W4)_a⇏(W3), rest on S′, R, R′
(hostile auditor 2). The "[proved]" tag of the full diagram in §0 is justified only if those three are rated valid.
Remark on the NOTE's "ambiguities" clause (for the coordinator / auditor 2; not an error under NOTE §2): S′ uses the
axis-parallel convention in an essential way. A square rotated by 45° has faces parallel to the diagonal layers, can contain
L_k^− without L_k^+ over a parameter interval of length ≍ 1, and then Φ_ε ≍ √k with μ₀(A·) ≤ 1. So if (W1)/(W2) were required
for all rotated cubes, S′ would not satisfy them. NTV's cubes are axis-parallel (dyadic lattices), as fixed in NOTE §2, so
the diagram stands under the stated interpretation; the text should say explicitly that the cube conditions are for
axis-parallel cubes. E1 and S are insensitive to this choice.

## 6. §7 (numerics) and §8 (open questions)
§7 is labelled evidence and makes no proof claim. Re-runs: `code_A/check_E1.py` reproduces its figures exactly (Lemma 3.1
error 2.77·10^{−12}, γ(0) = 0.271120, exact fourth moments for k = 1…8; the aliased k = 32, 64 rows are correctly flagged).
`code_A/check_S.py` reproduces 2T_i = 0.30738, 0.31796, 0.31912 against 0.31831 and the periodisation identity
(0.79999 = 0.79999); `code_A/check_geom.py` reproduces 0.9999 (crossing bound) and 3.9566 (chord margin). These match the
figures quoted in §7 (the stated running times are optimistic: check_S.py took several CPU-minutes here, because it uses a
direct convolution at the coarsest scale; immaterial). My independent numerics (`code_audit1/`, see §§3–4 above) agree
with every analytic claim of §3–§4 that I tested. Note that check_S.py uses M = 5, outside the hypothesis M ≥ 6 of
Lemma 4.2; my run uses M = 6 and gives the same picture.
§8: the first bullet should read "N−1 < d ≤ N" (d = N is not covered either: P2 does not link cubes with balls); this is
consistent with the NOTE ledger row 4'. The second bullet is correctly labelled "not done".

## 7. Literature-novelty check
Question: are (i) the non-equivalence of the four NTV weak-boundedness conditions (explicit counterexamples, here E1, S;
with S′, R, R′ the full diagram in ℝ², d = 1), and (ii) the equivalences (W1)⇔(W2)_a, (W3)⇔(W4)_a for d > N−1 and the full
equivalence for N = 1, already known?
Searches done (2026-12-07; third-party texts read in /tmp only):
1. OpenAlex, NTV 2003 = W2080400389 (375 citations listed, 364 retrievable with `filter=cites:`):
   cites + full text "weak boundedness": 73 works, all titles inspected; cites + "weakly bounded": 6; cites + "weak
   boundedness" + "balls": 24; all 364 citing-work titles screened for weak / counterexample / equivalen / example / cube /
   ball / testing / accretiv. No work addresses the relation between the variants.
2. OpenAlex full text, all works: "weak boundedness" + "non-doubling" (74 hits); "weak boundedness" + "counterexample" +
   "non-homogeneous" (27); "weak boundedness" + "balls" + "cubes" + "not equivalent" (72); NTV's own phrases "not
   constructed any counterexamples" (13 hits, all unrelated fields) and "none of the four definitions" (22, unrelated).
3. arXiv API: abs:"weak boundedness" (13), ti:"weak boundedness" (8), abs:"weak boundedness" AND abs:"non-homogeneous" (0):
   nothing relevant.
4. Texts inspected: NTV preprint version (same remark: "None of the four definitions above follows from another one (at
   least formally, we have not constructed counterexamples)"); X. Tolsa, Adv. Math. 164 (2001), Def. 1.2 (cube version with
   ρQ, refers to NTV §1 for discussion, no comparison); Tolsa's survey "Analytic capacity and Calderón–Zygmund theory with
   non doubling measures" and lecture notes "Calderón–Zygmund theory with non doubling measures" (2010): cube version with
   A = 1, T(1) theorem also stated via L²-testing on χ_Q (which implies weak boundedness), no comparison; T. Hytönen and
   H. Martikainen, J. Geom. Anal. 22 (2012): ball version |⟨Tχ_B,χ_B⟩| ≤ Aμ(ΛB), with a remark that the ball condition need
   not transfer between balls of different quasimetrics, no comparison with cubes; H. Martikainen, Rev. Mat. Iberoam. 28
   (2012) (regularised ball version) and his 2011 thesis ("Many variants of the weak boundedness property exist", no
   comparison); A. Volberg and V. Eiderman's 2013 survey of non-homogeneous harmonic analysis (no discussion of weak
   boundedness variants); Sawyer et al., "A good-λ lemma, two weight T1 theorems without weak boundedness…" (2016/17;
   two-weight setting, removes the condition altogether, no comparison of variants). Tolsa's 2014 book (Progress in Math.
   307) and Volberg's 2003 CBMS monograph: full texts not accessible here; table of contents and the author's own surveys/
   lecture notes were checked instead; I cannot exclude a remark inside the book.
Conclusion:
* (i) Non-equivalence with explicit counterexamples: **NEW AS FAR AS WE CAN TELL.** NTV state they had not constructed
  counterexamples; every later source found fixes one variant (cubes with A ≥ 1 or A = 1, balls, regularised balls) and
  none compares them. Residual risk: the book of Tolsa (2014) and Volberg's CBMS notes could not be read in full.
* (ii) P2/P3: **NEW AS FAR AS WE CAN TELL** (no statement found), but elementary: it is the standard fact that interactions
  across a hyperplane or sphere are integrable when d > N−1. It should be presented as an observation, not a theorem of
  independent weight.

## 8. Summary of verdicts
| item | verdict |
|---|---|
| F1, F2 (§1) | VALID |
| Lemma P1 (§2) | VALID |
| Proposition P2 (§2) | VALID |
| Corollary P3 (§2) | VALID (parenthetical constant refers to the point case only; harmless) |
| sentence "Consequence: every counterexample needs N ≥ 2 and d ≤ N−1" (§2) | INVALID as stated; fix (a) |
| Example E1 (§3) | VALID (optional presentation fixes (c), (d)) |
| Example S (§4) | VALID |
| §0 diagram: coverage of the 12 pairs | VALID as logic; 5 of the 12 pairs conditional on S′, R, R′ (auditor 2) |
| §7 numerics | reproduced; evidence only |
| §8 | VALID WITH FIX (b) |

Required fixes (minor, fully specified):
(a) §2, after P3: replace "Consequence: every counterexample needs N ≥ 2 and d ≤ N−1." by "Consequence: every counterexample
    to (W1)⇔(W2)_a or (W3)⇔(W4)_a needs N ≥ 2 and d ≤ N−1; every counterexample to any of the twelve implications needs
    N ≥ 2."
(b) §8, first bullet: "N−1 < d < N" → "N−1 < d ≤ N".
Recommended (not errors under NOTE §2): state in §0 that the cube conditions are for axis-parallel cubes (S′ depends on it;
E1 and S do not). Optional: (c) §3.1 "at most 3 values of j" → "at most 2"; (d) §3.5 ¬(W4)_a: replace "distance to the
other blocks is ≥ (k−1)/η_k − 2" by the explicit conditions (A+1)/(4η_k) < (k−1)/η_k − 1 and (A−1)/(4η_k) < 2k/η_k − 1
(true for k ≥ k(A)), for AB_k and, with A = a, for aB_k.

Established by §0–§4 (after fix (a)), under the NOTE §2 interpretation:
* F1, F2; P1; P2 ((W1)⇔(W2)_a and (W3)⇔(W4)_a for every a > 1 whenever d > N−1); P3 (all four conditions equivalent for
  N = 1, every 0 < d ≤ 1).
* E1: for every a > 1 there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth antisymmetric CZ kernel of dimension 1 with (W1) and
  (W3) but neither (W2)_a nor (W4)_a.
* S: there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth symmetric CZ kernel of dimension 1 with (W3) and (W4)_a for every
  a > 1, but neither (W1) nor (W2)_a for any a > 1.
* Hence 7 of the 12 implications fail (N = 2, d = 1): (W1)⇏(W2)_a, (W1)⇏(W4)_a, (W3)⇏(W2)_a, (W3)⇏(W4)_a, (W3)⇏(W1),
  (W4)_a⇏(W1), (W4)_a⇏(W2)_a. In particular the cube–ball question is settled in one direction, (W3) ⇏ (W1), and the
  directions (W1)⇒(W2)_a, (W3)⇒(W4)_a of P2 fail at N = 2, d = 1 = N−1, so the hypothesis d > N−1 of P2 cannot be dropped.
  The remaining five non-implications, and so the full "no implication holds" diagram, stand or fall with S′, R, R′.
* Nothing in §0–§4 decides the cube-versus-ball implications for N ≥ 2, N−1 < d ≤ N (open, as §8 says after fix (b)).
No fatal error found in §0–§4, §7–§8.
