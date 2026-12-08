# Hostile audit — reflectionless-growth (P104-Q3 / N055)

Role: hostile auditor (ROLES.md). Audited version: `constructor_A.md` as of 2026-12-08 12:52
(file timestamp), claims 2.1–8.1 and the kernel/measure facts (K1)–(K4), (M1)–(M3); code in
`code_A/check_constants.py`. Definitions checked against [JN2] = `data/src/P104/main.tex`
(§2.1 l. 236, §2.3 l. 293–309, §10 l. 1057–1158) and [JN1] = `data/src/P097/main.tex`
(published "Part I", §3 l. 236–282, §4 l. 433–455, §5 l. 482–486; `data/src/P092/` is an
earlier arXiv version of Part I with the same definitions). Scratch code: `code_hostile/`.
Not read: `blind_reconstruction.md`, `constructor_B.md` (parallel roles).

Status: COMPLETE.

## Summary of verdicts

| item | verdict | one-line reason |
|------|---------|-----------------|
| (K1)–(K4), (M1)–(M3) | VALID | all re-derived; (K2) lossy (exact sup is s(s+1)), (M1) sharp on flat measures |
| 2.1 | VALID | verifies the exact hypothesis of [JN2, Lemma 10.1] for every R with µ(B(0,R)) > 0 |
| 2.2 | VALID | [JN2, Prop. 10.2] applies (its proof is written for finite µ, which is the case used) |
| 3.1 | VALID | re-derived; checked to 1e−14 on discrete measures, two different cut-offs |
| 3.2 | VALID | re-derived; signs/factors checked numerically (pairing = −½𝔼 − N to 1e−14) |
| 4.1 | VALID | constant c₄ = s(s+1)2^{2s+1} re-derived |
| 5.1 | VALID WITH FIXES | fix F1 (which c₅ in the summed statement) |
| 6.1 | VALID | |
| 6.2 | VALID WITH FIXES | fix F2 (degenerate b₁ = 0) |
| 7.1 | VALID WITH FIXES | identity (7.1) checked on flat measures s = 1, 2 to 1e−11; fix F3 (false remark) |
| 7.2 | VALID (superseded) | correct but needlessly weak; see S1: threshold can drop the factor ρ/ρ₂ |
| 7.3 | VALID WITH FIXES | fix F4 (false parenthetical remark); its "diffuse" hypothesis is automatic, S1 |
| 8.1 | VALID WITH FIXES (as implication from LAL) | fix F5: the "JN exponent" sentence is vacuous, a₀ ≤ 1/2 |

**Overall verdict: VALID WITH FIXES.** No fatal error found. All fixes are minor and fully
specified in §F. One strengthening (S1) is recorded. Nothing here proves (Q_JN), (Q_s), (P_a)
or (P'_a) unconditionally, and the constructor does not claim it.

**Novelty verdict (details §N):** Lemma 2.2 is KNOWN (JN2, intro l. 203 together with
Prop. 10.2). Lemma 2.1, Lemma 3.1, Prop. 7.1 and Cor. 7.2/7.3 are routine. The gap/far-field
matrix virial identity (Prop. 3.2), the isolated-cluster bound (Thm 4.1), near-flatness of
isolated clusters (Thm 5.1) and lacunary-shell rigidity (Cor. 6.1/6.2) are NEW AS FAR AS WE
CAN TELL. They are short consequences of a classical mechanism: the coordinate test functions
x_j of [JN2, Prop. 10.2], plus the positivity of (x−y)·K(x−y) and of div K. The closest
literature is a block version of the virial identity under finite orthogonal energy, for
integer dimension, in an unrefereed 2026 preprint (L. Chen, H. Liu, H. Liu, arXiv:2609.32179,
Thm 1.1).

---------------------------------------------------------------------------------------------

## 0. Definitions (NOTE §2) versus the sources

* Λ-nice: [JN2, l. 236] "µ(B(x,r)) ≤ Λr^s for every ball B(x,r)" (open balls); same in
  [JN1, l. 482]. For closed balls µ(B̄(x,r)) = lim_{r'↓r} µ(B(x,r')) ≤ Λr^s, so S(p,t) ≤ Λ
  as used by the constructor. OK.
* Diffuse: [JN2, l. 297], [JN1, l. 248]: |x−y|^{1−s} ∈ L¹_loc(µ×µ). OK.
* Restricted growth at infinity: [JN2, l. 302], [JN1, l. 267], with α = smoothness exponent;
  for K(x) = x|x|^{−s−1}, α = 1. Nice ⇒ diffuse and restricted growth [JN1, l. 486]. OK.
* Pairing: [JN2, l. 298–304] exactly as in NOTE §2 (ψ ≡ 1 on a neighbourhood of supp f).
  [JN1, l. 267–270] defines it as lim_k⟨Tν,ψ_kφ⟩_µ, equivalently with ψ ≡ 1 on a
  neighbourhood of supp(ν), ν = fµ. Since supp(fµ) ⊂ supp f, NOTE's choice is admissible, and
  the value does not depend on ψ. OK.
* Reflectionless: [JN2, l. 307–309], [JN1, l. 435–438]: ⟨T(fµ),1⟩_µ = 0 for all f ∈ Lip_0
  with ∫f dµ = 0 (vector identity for R^d-valued K). No L²(µ)-boundedness is assumed. OK.
  (Prat–Tolsa 2015 and Tolsa 2025 use a variant that also requires L²(µ)-boundedness; NOTE
  correctly follows JN.)
* Sign convention: JN's R̄_µ(1)(x) − R̄_µ(1)(x') = ∫[K(y−x) − K(y−x')]dµ(y) [JN2, l. 832],
  i.e. JN's R̄_µ(1) is −R(µ) in the constructor's convention. The constructor never uses
  R̄_µ(1); it works directly with ⟨R(fµ),1⟩_µ, so there is no sign issue.
* Verdict on NOTE §2: ACCURATE.

## 1. Kernel and measure facts

* (K1) ∂_jK_i(w) = |w|^{−s−1}(δ_ij − (s+1)ŵ_iŵ_j). The eigenvalues are 1 (on ŵ^⊥) and −s
  (on ŵ), so ‖DK‖ = max(1,s)|w|^{−s−1} = s|w|^{−s−1} for s ≥ 1, and tr DK = (d−s−1)|w|^{−s−1}.
  VALID.
* (K2) The tensor T_{ijl} = (s+1)|w|^{−s−5}[(s+3)w_iw_jw_l − |w|²(δ_ijw_l + δ_ilw_j + δ_jlw_i)]
  is fully symmetric, so |T[a,b,c]| ≤ (s+1)|w|^{−s−2}(s+3+3). The claimed bound
  c₂ = (s+1)(s+6) is VALID. The exact supremum (Banach's theorem for symmetric forms: take
  a = b = c, maximise |(s+3)t³ − 3t| over t ∈ [−1,1]) is s(s+1) for s ≥ 1. Checked
  numerically in `code_hostile/check_thm41_51_chain.py` (d). So c₂ is lossy by the factor
  (s+6)/s, which is harmless.
* (K3) tr(DK(w)P) = |w|^{−s−1}(k − (s+1)|Pŵ|²) ≥ (k−s−1)|w|^{−s−1}. VALID.
* (K4) Trivial. VALID.
* (M1) Layer cake: for τ < r^{1−s} the level set is B(x,r) (mass ≤ Λr^s); for τ > r^{1−s}
  it is a ball of radius τ^{−1/(s−1)} (mass ≤ Λτ^{−s/(s−1)}). Total ≤ Λr + (s−1)Λr = sΛr
  (µ has no atoms). VALID, and sharp: equality for H^s on an s-plane with x on the plane
  (Λ = ω_s).
* (M2) {g > τ} = {t ≤ |x−p| < τ^{−1/(s+1)}}, empty for τ ≥ t^{−s−1}; mass ≤ S(p,t)τ^{−s/(s+1)}.
  This integrates to (s+1)S(p,t)/t. VALID.
* (M3) For w ∈ [z,m] ⊂ B̄(p,r): |x−w| ≥ |x−p| − r ≥ |x−p|/2, then use (K1). VALID.
* `code_A/check_constants.py` re-run: all four checks pass.

## 2. Lemma 2.1 — VALID

[JN2, Lemma 10.1] (l. 1061–1070), exact hypotheses: µ is reflectionless for a CZO T (so
diffuse, with restricted growth), and for every ε > 0 there is δ > 0 such that

  µ(B(0,R))^{−1} ∬_{x,y∈B(0,R), |x−y|<δR} (R|x−y|^{s−1})^{−1} dµ(y)dµ(x) < ε

for all sufficiently large R; and (10.1) holds. Lemma 2.1 bounds the inner y-integral by
R^{−1}·sΛδR (by (M1) with r = δR) for every x. So the quantity is ≤ sΛδ for every R with
µ(B(0,R)) > 0. The hypothesis is therefore verified, and the conclusion of Lemma 10.1 follows
for nice µ satisfying (10.1).

I also read the proof of Lemma 10.1 for hidden hypotheses. It uses sup_{R>1}µ(B(0,R))/R^s < ∞
(true for nice µ) to find doubling radii 3^ℓ. It uses Σ_j D(B(0,3R_j)) < ∞, which follows from
(10.1). And it applies the uniform diffuseness at the radii 3R_j with δ_j → 0, which is fine
because the condition is monotone in δ. No further hypotheses are needed. Lemma 2.1 is not
used by any later proved result; it appears only in route 9.1.

## 3. Lemma 2.2 — VALID

If µ(R^d) < ∞ then, by (M1) with r = 1, E(µ) ≤ (sΛ + µ(R^d))µ(R^d) < ∞. [JN2, Prop. 10.2]
(l. 1120–1148) is stated for s ∈ (0,d), reflectionless µ, and finite energy. Its proof begins
"Let us suppose that µ is a finite reflectionless measure satisfying (10.2)", which is exactly
the case used here.

Hypotheses of Lemma 10.1 inside that proof: (10.1) holds because µ is finite. Uniform
diffuseness holds because the quantity is ≤ E/(Rµ(B(0,R))) → 0, or by Lemma 2.1.

Side remark for NOTE K2: finite energy does NOT imply finite mass when s > 1. For example,
take unit masses spread uniformly over balls B(4^k e₁, 2^k). This is nice and infinite, and
Σ_k 2^{k(1−s)} plus the cross terms converge. Still, the JN2 proof works verbatim for infinite
µ with finite energy. (10.1) follows from ∫|x₀−y|^{1−s}dµ(y) < ∞ for a.e. x₀. The
off-diagonal terms ½φ(y)(1−ψ(x)) + ½φ(x)(1−ψ(y)) are integrable against K by (10.1) and
cancel by antisymmetry. Dominated convergence uses C|x−y|^{1−s} ∈ L¹(µ×µ). So NOTE's K2 and
"(10.2) forces µ = 0" are correct as stated. The word "finite" in the JN2 proof is harmless.

## 4. Lemma 3.1 (splitting formula) — VALID

Re-derived line by line. If θ(x) < 1 then x lies outside a neighbourhood U of supp f, so
f(x) = 0. The three regions give H = ½(f(y) − f(x)), ½f(y)θ(x), and −½θ(y)f(x). The
renaming x ↔ y with K odd shows (iii) = (ii). Adding ∫(1−θ)R(fµ)dµ, which vanishes on Ω,
gives (3.1).

Absolute convergence: the Ω×Ω term is bounded by ‖f‖_Lip ∬_{Ω²}|x−y|^{1−s} ≤ ‖f‖_Lip·sΛ·
diam(Ω)·µ(Ω) by (M1). For the tail, dist(R^d∖U, supp f) =: δ₀ > 0 because supp f is compact
and U is open. Minor precision, no fix needed: the bound |R(fµ)(x)| ≤ C_f(1+|x|)^{−s−1} uses
the mean-zero difference K(x−y) − K(x−m) only for |x| large. On the bounded part of R^d∖Ω,
use |K| ≤ δ₀^{−s} instead, since the segment [y,m] may leave supp f. Integrability then
follows from (M2).

Numerical check (`code_hostile/check_split_virial_discrete.py`, part A): on finite discrete
measures with a gap (diagonal terms set to 0, consistent with H(x,x) = 0), the pairing
computed from the JN definition with two different admissible cut-offs agrees with the
right side of (3.1) specialised in Prop. 3.2, to relative error ≤ 1.6e−14 (d = 3,…,6,
s = 1.3,…,3.9). This is an algebraic check only, since discrete measures are not nice.

## 5. Proposition 3.2 (matrix virial identity) — VALID

* Test functions: f_k = (x−m)_kθ₁ is Lipschitz (bounded factor on supp θ₁) and compactly
  supported, so f_k ∈ Lip_0. ∫f_k dµ = ∫_C(x−m)_k dµ = 0, because θ₁ = 1_C µ-a.e. by (gap).
  So the defining property of reflectionless measures applies. OK.
* Cut-offs: with η = (ρ₂−ρ₁)/3 > 0, supp θ₁ = B̄(p,ρ₁+η) and θ₂ ≡ 1 on B̄(p,ρ₁+2η) ⊃
  B(p,ρ₁+2η), which is a neighbourhood of supp f_k. Both vanish on {|x−p| ≥ ρ₂}. Since
  µ(open annulus) = 0, Ω ∩ supp µ = C. OK.
* Role of the gap: it makes the test function exactly (x−m)_k on C and 0 on the rest of
  supp µ. The first term of (3.1) is then exactly −½𝔼_{jk}, and the second is exactly the
  far-field term. Without the gap one gets (7.1) instead.
* Fubini: |K(x−y) − K(x−m)||y−m| ≤ s2^{s+1}|x−p|^{−s−1}(2ρ₁)². The double integral is
  ≤ 4s2^{s+1}ρ₁²µ(C)I(p,ρ₂) < ∞. OK. (ρ₂ ≥ 2ρ₁ is only used here and in (M3); ρ₂ > ρ₁
  would suffice for the identity itself.)
* Signs: K_j(x−y) − K_j(x−m) = −[K_j(y−x) − K_j(m−x)], so the far term is −N_{jk}. Together
  with the first term, 0 = −½𝔼_{jk} − N_{jk}. Confirmed numerically (part A above). The
  general identity "pairing = −½𝔼 − N" holds for every nice µ with a gap. Reflectionlessness
  enters only through "pairing = 0".
* Consistency check (concentric shells, `code_hostile/check_shells.py`): µ = σ_{S(0,1)} +
  Mσ_{S(0,R)} in R³. tr N/M is > 0 for s < 2 = d−1, = 0 at s = 2 (Newton's shell theorem),
  and < 0 for s > 2. Moreover R^{s+1}tr N/M → (2−s)/3 = tr(AM), exactly as the Taylor
  expansion in Thm 5.1 predicts. For s < d−1, tr(pairing) = −½E − tr N < 0 for every M, R,
  so such measures are never reflectionless, consistent with Thm 5.1 and Cor. 6.2.

## 6. Theorem 4.1 — VALID

|G(y)| ≤ s2^{s+1}|y−m|I(p,ρ₂) by (M3). E(µ_C) = −2∫G·(y−m) ≤ s2^{s+2}I∫_C|y−m|². The
barycentre minimises the second moment, so ∫_C|y−m|² ≤ ∫_C|y−p|² ≤ ρ₁²µ(C). Also
E(µ_C) ≥ (2ρ₁)^{1−s}µ(C)², using 1−s ≤ 0 and diam C ≤ 2ρ₁. This gives
µ(C) ≤ s2^{s+2}·2^{s−1}ρ₁^{s+1}I = s2^{2s+1}ρ₁^{s+1}I(p,ρ₂). Then (M2) gives
c₄ = s(s+1)2^{2s+1}. Constants confirmed. Random far fields satisfy |G|/(s2^{s+1}|y−m|I)
≤ 0.23 (check (a)). Remark (a) (bounded support ⇒ µ = 0) is correct. No sanity conflict:
flat measures have no gaps, and Theorem 4.1 is only a necessary condition for balance.

## 7. Theorem 5.1 — VALID WITH FIXES (F1)

* Smoothness: for z within ε of C and |x−p| ≥ ρ₂ we have |z−x| ≥ (½ − ε/ρ₂)|x−p|. So two
  differentiations under the integral sign are dominated by C|x−p|^{−s−3} ∈ L¹(µ_far). G is
  C², G(m) = 0, and A = ∫DK(m−x)dµ_far is symmetric. OK.
* Taylor: |H(y)| ≤ ½ sup_{[m,y]}‖D²G‖|y−m|². By (K2), ‖D²G(z)‖ ≤ c₂2^{s+2}∫|x−p|^{−s−2}dµ_far
  ≤ c₂2^{s+2}I/ρ₂. Then ‖Err‖ ≤ ½c₂2^{s+2}(I/ρ₂)(2ρ₁)³µ(C) = 2^{s+4}c₂(ρ₁³/ρ₂)Iµ(C). OK.
  Numerically the ratio is ≤ 2e−5, so the bound is very lossy.
* Trace argument: B_k ⪰ 0 and 𝔼 ⪰ 0 give tr(B_k𝔼) ≥ 0. tr(B_kAM) = tr(AMB_k) = tr(AP_k).
  |tr(B_kErr)| ≤ ‖Err‖_op tr B_k ≤ k‖Err‖/λ_k. OK.
* (K3): only k > s+1 is used, so the factor (k−s−1) is positive. Then |m−x| ≤ (3/2)|x−p|
  gives tr(AP_k) ≥ (k−s−1)(2/3)^{s+1}I. OK. Numerically min[tr(AP_k) − (k−s−1)(2/3)^{s+1}I]
  ≥ 0 for k > s+1 (check (c)). For k ≤ s+1 this step would fail, which is why the theorem is
  restricted to k > s+1.
* Constant: c₅(s,k) = 2^{s+4}(s+1)(s+6)(3/2)^{s+1}k/(k−s−1). Re-derived. OK.
* **F1.** The summed statement "∫_C dist(y,m+W)²dµ ≤ (d−⌊s⌋−1)c₅(ρ₁/ρ₂)ρ₁²µ(C)" leaves c₅
  without its k argument. Since k/(k−s−1) decreases in k, write c₅ := c₅(s,⌊s⌋+2) there.
  Note c₅(s,⌊s⌋+2) blows up as s ↑ an integer.

## 8. Corollary 6.1 — VALID

Constancy of t ↦ µ(B̄(p,t)) on [ρ,Γρ) is equivalent to µ({ρ<|x−p|<Γρ}) = 0, which is
equivalent to the gap. Then apply Thm 4.1 with ρ₂ = Γρ ≥ 2ρ.

## 9. Corollary 6.2 (lacunary thin shells) — VALID WITH FIXES (F2)

The bound S(p,a_{k+1}) ≤ β^sσ: every τ ≥ a_{k+1} lies in some [a_j,b_j] or (b_j,a_{j+1})
with j ≥ k+1 ≥ 2, because b_j → ∞. In the first case D(p,τ) ≤ (b_j/a_j)^sD_j ≤ β^sD_j,
using b_j ≤ βa_j for j ≥ 2. In the second case D(p,τ) ≤ D_j. OK.

The gap {b_k < |x−p| < a_{k+1}} holds because the radii are increasing. ρ₂ = a_{k+1} ≥ λb_k ≥
2b_k. Then σ ≤ (c₄β^s/λ)σ with σ ≤ Λ < ∞, so σ = 0 and µ = 0. OK.

**F2.** If b₁ = 0 (allowed by 0 ≤ a₁ ≤ b₁), D₁ = µ({p})/0^s is undefined and Thm 4.1 needs
ρ₁ > 0. Fix: µ({p}) = 0 for nice µ, so discard k = 1 (or set D₁ := 0).

The Example is correct. m_kσ_{S(p,λ^k)} is nice because s ≤ d−1, a ball meets O(1) spheres
of radius > r, and the masses of smaller spheres sum geometrically.

## 10. Proposition 7.1 — VALID WITH FIXES (F3)

* Identity (7.1): the algebraic identity (a−b)·(aψ_x − bψ_y) = ½|a−b|²(ψ_x+ψ_y) +
  ½(|a|²−|b|²)(ψ_x−ψ_y) is re-derived. θ = min(1, max(0, ρ₂/2+1−|x−p|)) has
  {θ = 1} = Ω ⊃ B(p,ρ₂/2), a neighbourhood of B̄(p,2ρ), since ρ₂/2 ≥ 4ρ. m is chosen so that
  ∫F dµ = 0. OK.
* **Independent test on genuinely reflectionless measures** (`code_hostile/
  check_identity_71_flat.py`). I used µ = H¹ on a line (s = 1; Prop. 7.1 allows s ≥ 1) and
  µ = H² on a 2-plane (s = 2), with p at height h = 0.5 off the flat set, ρ = 1, ρ₂ = 10.
  Both sides were computed by independent quadratures (elliptic-integral reductions for
  s = 2). s = 1: LHS = RHS = 0.8777308024, difference 2e−15. s = 2: LHS = RHS =
  5.2025013876, difference 8e−12. This confirms (3.1), the algebra and all signs.
* Bound (7.2): every step was re-derived. If ψ(y) > 0 then |y−m| ≤ 4ρ. Also
  ||a|²−|b|²| ≤ |x−y|² + 8ρ|x−y| and |ψ_x−ψ_y| ≤ min(1,|x−y|/ρ), so the product is ≤ 9|x−y|².
  (M3) applies with r = 2ρ since |x−p| > ρ₂/2 ≥ 4ρ, and I(p,ρ₂/2) ≤ 2(s+1)S(p,ρ₂/2)/ρ₂. The
  constant s(s+1)2^{s+6} is correct (a factor 4 could be saved via ∫|y−m|²ψ ≤ 4ρ²µ(B̄(p,2ρ))).
* **F3 (false remark).** "In (7.2) all three terms are ≍ ρ^{s+1} for the flat measure
  H^s|_V, p ∈ V: the inequality is balanced" is false. X contains all pairs (x ∈ A, y ∈ Ω
  with ψ(y) = 0), so for flat measures X ≍ ρ^s·ρ₂. Monte Carlo (part B of
  `check_split_virial_discrete.py`, s = 2, ρ = 1) gives X/ρ₂ = 57, 69, 74, 76 for ρ₂ = 8, 16,
  32, 64, against LHS(7.2) = 2.47. The quadratures above show the same mechanism. The two
  terms on the left of (7.1) are individually ≍ ρ^sρ₂ (14.0 and −13.2 for s = 1; 101.0 and
  −95.8 for s = 2) and cancel down to the small right side. So (7.2) is very unbalanced on
  flat measures: it loses a factor ρ₂/ρ there. The remark must be replaced by: "for flat
  measures X ≍ ρ^sρ₂ ≫ ρ^{s+1}; (7.2) is informative only when the annulus Ω∖B̄(p,ρ) is
  light". This does not affect any proof.

## 11. Corollary 7.2 — VALID (superseded by S1)

Re-derived. The pairs counted in X either have a point in A, or have one point in B̄(p,ρ) and
the other in Ω∖B(p,2ρ), at distance ≥ ρ. For x ∈ A, Ω ⊂ B(x,ρ₂) (since 2ρ < ρ₂/2), so (M1)
gives ≤ sΛρ₂. Under the hypothesis, each of (9/2)sΛρ₂m_A and (9/2)ρ^{1−s}µ(B̄)m_A is
≤ (1/8)(2ρ)^{1−s}µ(B̄)², with equality in the first. µ(B̄(p,2ρ)) ≤ µ(B̄) + m_A ≤ 2µ(B̄). The
final constant s(s+1)2^{2s+8} is correct.

**S1 (strengthening, not an error).** Split at scale ρ instead of ρ₂. For any x ∈ Ω∖B̄(p,ρ),
(M1) with r = ρ gives

  ∫_Ω|x−y|^{1−s}dµ(y) ≤ sΛρ + ρ^{1−s}µ(Ω) = ρD(p,ρ)[sΛ/D(p,ρ) + 1 + m_A/µ(B̄(p,ρ))].

So the "diffuse annulus" hypothesis of Cor. 7.3 holds automatically with
K₀ = sΛ/D(p,ρ) + 2 whenever m_A ≤ µ(B̄(p,ρ)). Cor. 7.3 then yields, unconditionally:

  m_A ≤ η₀µ(B̄(p,ρ)), η₀ := 2^{−s}/(9(sΛ/D(p,ρ)+3)) (≥ 2^{−s}D(p,ρ)/(9(s+3)Λ))
  ⇒ D(p,ρ) ≤ s(s+1)2^{2s+8}(ρ/ρ₂)S(p,ρ₂/2).

This is LAL with a threshold η ≍ D(p,ρ)/Λ, without the factor ρ/ρ₂ of Cor. 7.2. It
sharpens §10: the missing lemma is exactly the removal of the factor D(p,ρ)/Λ from η.
Equivalently, the obstruction is mass of the annulus that is locally dense at scales ≪ ρ, as
in §10(ii). It does not give growth via Thm 8.1: in the heavy-annulus case D(p,·) can drop by
the factor (2/λ)^s(1+η), so the gains ∏(1+cD_i/Λ) can converge (e.g. logarithmic growth).

## 12. Corollary 7.3 — VALID WITH FIXES (F4)

The proof is correct: X ≤ 2(K₀+1)ρ^{1−s}µ(B̄)m_A, and (9/4)X ≤ ¼(2ρ)^{1−s}µ(B̄)² under the
hypothesis.

**F4.** The parenthetical "the potential at annulus points is always ≥ (3ρ)^{1−s}µ(B̄(p,ρ))"
holds only for annulus points in B̄(p,2ρ). For |x−p| up to ρ₂/2 the inner-ball contribution
is only ≥ (|x−p|+ρ)^{1−s}µ(B̄(p,ρ)). Restrict the remark to A = {ρ<|x−p|<2ρ}, or delete it.
The remark is not used.

## 13. Theorem 8.1 — VALID WITH FIXES (F5), as an implication from LAL

The dichotomy and the iteration are correct. Case 1 gives the factor (1+η) = (λ/2)^{a₀} at
t = λρ/2. Case 2: S(p,λρ/2) ≥ (λ/C_*)D(p,ρ) > D(p,ρ) (D > 0, λ > C_*), which gives
t ≥ λρ/2 with µ(B̄(p,t)) > (t/ρ)^sµ(B̄(p,ρ)) ≥ (t/ρ)^{a₀}µ(B̄(p,ρ)). In both cases
t_{i+1} ≥ 4t_i and the ratios multiply. For the centre 0 use B(0,R+|p|+1) ⊃ B̄(p,R)
(trivial). "Known cases" of LAL: η = 0 is Thm 4.1 with ρ₂ = λρ/2, so C_* = 2c₄ is correct.

**F5.** With LAL as stated (η ∈ (0,1], λ ≥ 8) one always has a₀ = log(1+η)/log(λ/2)
≤ log 2/log 4 = 1/2 < s/2, since s > 1. So the sentence "If LAL holds with 1+η = (λ/2)^a for
some a > s/2 … this gives JN's exponent along a sequence" is vacuous. Fix: state that
Thm 8.1 gives at most a₀ ≤ 1/2. To reach a > s/2, LAL would have to be formulated with
η ∈ (0, (λ/2)^s − 1] (the step a₀ ≤ s needs 1+η ≤ (λ/2)^s), i.e. a much stronger conjecture.
The consistency check §10(iv) (flat measures violate the hypothesis) then has to be redone
for that η.

Also note: the LAL conjecture itself is untested beyond flat measures. I found no
counterexample: flat measures with p on or off V always violate its hypothesis for λ ≥ 8,
η ≤ 1.

## 14. Other remarks in constructor_A.md

* §9.1 "zero net force" ∫_C R(µ_far)dµ_C = 0 under (10.1): re-derived (φ = θ₁, ψ = θ₂; the
  first term vanishes identically on supp µ × supp µ). Correct. Not claimed as a result.
* §5 Remark (b): re-derived. Correct.
* §5 Remark (c): JN2 Lemma 9.3 (l. 996–1012) indeed uses div K = (d−s−1)|w|^{−s−1}.
  Correct.
* §10(iii): uses Cor. 6.1. Correct.
* §10(iv): see F5.

## F. List of fixes (all minor)

* F1 (Thm 5.1): write c₅ := c₅(s,⌊s⌋+2) in the summed flatness statement.
* F2 (Cor. 6.2): handle b₁ = 0 (µ({p}) = 0; drop k = 1).
* F3 (after (7.2)): replace the false "all three terms ≍ ρ^{s+1} / balanced" remark; for flat
  measures X ≍ ρ^sρ₂.
* F4 (after Cor. 7.3): restrict the potential lower bound to A = {ρ<|x−p|<2ρ}.
* F5 (Thm 8.1): delete or correct the "JN exponent" sentence (a₀ ≤ 1/2 under the stated
  LAL).
* Optional S1: replace Cor. 7.2 by the unconditional version with η₀ ≍ D(p,ρ)/Λ, and update
  §8 "Known cases" and §10 accordingly.

Recommended ledger tags (NOTE §6): A1 [proved] (routine); A2–A5 [proved] after F1/F2;
A6 [proved] after F3/F4 (optionally strengthened by S1); A7 [conditional on LAL] after F5,
with exponent a₀ ≤ 1/2.

## N. Literature / novelty check (searches 2026-12-08)

Searches done:
1. OpenAlex `filter=cites:W2046368230` (JN2, DOI 10.4171/JEMS/844): 15 works. These are
   Dąbrowski–Tolsa (Memoir 2026); Tolsa (survey 2026; arXiv:2512.14534; arXiv:2106.00680);
   Hoffman–Jaye 2025; David–Mayboroda 2022; JNRT Memoir 2020; JN1; Jaye–Nazarov–Tolsa 2018;
   Mattila survey 2021; Perstneva 2023 (two works); Jaye–Nazarov arXiv:1604.02014;
   Engelstein–Jeznach–Mayboroda 2024; and L. Chen–H. Liu–H. Liu, arXiv:2609.32179 (2026).
2. OpenAlex citing works of JN1: published W2884476344, 11 works (same circle plus
   Giannitsi–Lacey 2023); arXiv v1 W1641578578, 2 works (JN2; Volberg–Eiderman survey);
   arXiv W1917303945, 4 works (JNRT; JN 2016; Eiderman–Nazarov ×2, maximum principle).
3. arXiv API: "reflectionless AND Riesz" (4 hits: the 2026 preprint, Prat–Tolsa 1502.01483,
   JN 1309.6661, one unrelated); "uniformly disconnected AND Riesz" (Reguera–Tolsa
   1402.3104, d−1 < s < d only); "Riesz AND Cantor" (Eiderman–Volberg 1012.0941:
   regularisation/probabilistic method); "Cartan AND Riesz" (ENV 0801.1855: Menger-type
   symmetrisation); "virial AND Riesz", "Pohozaev AND Riesz AND equilibrium" (nothing
   relevant); "Riesz transform non-integer" (Mayboroda–Volberg 0906.2666; Ruiz de Villa–Tolsa
   0812.2421; Reguera–Tolsa).
4. Full-text greps: Chen–Liu–Liu 2026; ENV 2014 (1109.2260, Fourier/Newton-potential
   method); ENV 2008; Eiderman–Volberg 2010; JN 2016 (1604.02014); Tolsa 2512.14534
   (codimension one). Two general web searches (growth at infinity / Question 10.4; energy
   identity with gaps/Cantor sets) found nothing relevant.

Findings:
* Trace virial identity ∬(x−y)·K(x−y) = E(µ) for finite-energy reflectionless measures:
  KNOWN ([JN2, Prop. 10.2]). The same proof gives the full matrix identity 𝔼 = 0, because
  each coordinate test x_j yields one column. The analogous moment identity is standard
  folklore for odd kernels (e.g. vortex dynamics, arXiv:1203.0846, eq. (2.10)).
* Block version: L. Chen, H. Liu, H. Liu, arXiv:2609.32179 (unrefereed 2026 preprint),
  Thm 1.1 (integer n, n-Riesz). If µ is reflectionless with upper growth, an assumed lower
  bound µ(B(O,r)) ≥ a₀rⁿ at large scales, and finite orthogonal energy
  E^⊥_P = ∬|Π_{P⊥}(U−V)|²|U−V|^{−n−1} < ∞, then supp µ ⊂ b+P. The proof uses JN2 §10's
  coordinate tests e·⟨R(gµ),1⟩ = −B_µ(h_e,g), which is the first term of (3.1). It contains
  no gap/far-field identity, no cluster bound, no growth result. It assumes the lower growth
  that Question 10.4 asks about, which incidentally shows the question's relevance.
* Prop. 3.2 (gap + far field, no energy assumption), Thm 4.1 (isolated clusters are light,
  with the factor ρ₁/ρ₂), Thm 5.1 (isolated clusters are nearly (⌊s⌋+1)-flat via
  tr(DK P) ≥ (k−s−1)|w|^{−s−1}), Cor. 6.1/6.2 (exact stagnation is short; lacunary thin-shell
  supports are excluded): NEW AS FAR AS WE CAN TELL. They are short derivations from the
  classical mechanism. Thm 5.1 is the most original piece: the B_k trace argument combined
  with the rank-k version (K3) of the divergence positivity used in [JN2, Lemma 9.3].
* Lemma 2.1: routine (JN2 assert the analogue for Λ-reasonable measures without proof,
  l. 1082). Lemma 2.2: KNOWN (JN2 intro l. 203, "infinite energy", plus Prop. 10.2; also a
  commented-out "infinite mass" proposition in the JN2 source, l. 400). Lemma 3.1,
  Prop. 7.1, Cor. 7.2/7.3: routine. Thm 8.1: routine conditional iteration.
* No work addressing Question 10.4 or any lower growth bound was found. This agrees with
  NOTE §1 (P104-Q3 STILL OPEN).

## Numerical evidence index (evidence only, not proof)

* `code_hostile/check_identity_71_flat.py`: identity (7.1) on H¹|line (s = 1) and
  H²|plane (s = 2); differences 2e−15 and 8e−12; exhibits the ρ^sρ₂-size cancellation (F3).
* `code_hostile/check_split_virial_discrete.py`: (A) pairing = −½𝔼 − N on discrete gap
  configurations, relative error ≤ 1.6e−14, independent of the cut-off; (B) X/ρ₂ → ≈ 77 for
  the flat plane (F3).
* `code_hostile/check_thm41_51_chain.py`: (M3)-bound for G (ratio ≤ 0.23); Taylor bound
  (ratio ≤ 2e−5); (K3)-step for k > s+1 (≥ 0); exact (K2) supremum s(s+1).
* `code_hostile/check_shells.py`: concentric spheres; sign of tr N changes at s = d−1;
  leading term (2−s)/3·R^{−s−1} = tr(AM).
