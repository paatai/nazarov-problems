# Hostile audit A — target `rm-lower-tail` (N095(a) in every dimension m ≥ 2 and at every level)

Curated by Paata Ivanisvili.

**File audited:** `targets/rm-lower-tail/constructor_A.md`, md5 `50d3a4f91a7b0f46ec68e078aa762ceb`, 739 lines (md5 re-checked at
06:00 PT, unchanged), and `targets/rm-lower-tail/code_A/check_elementary.py`.
**Auditor:** hostile auditor A. **Started:** Mon Dec 21 2026, 05:51 PT. This file was written incrementally; the final save time is
at the end.
**Sources read (all kept in `/tmp/audA_rm/`, none copied into the repository):** NS16 (arXiv:1507.02017, TeX source: Theorem 1,
§5.1–5.8, Lemmas 4, 6, 8, 9, 10, §6.3 with Lemma 11, Appendix C.1); BMR20 (arXiv:1811.08169v3: §1.3, Corollaries 1.2 and 1.6,
Remarks 1.3–1.5, and the proof of Corollary 1.6 in §6); RV19 (arXiv:1711.05009: Theorem 1.4); McA26 (arXiv:2601.04002v2: §1.2,
§2 up to Corollary 2.5); BMW19 (arXiv:1901.09000: §1.1–1.4, Definition 1.4, Theorem 1.5). In the repository: the planar paper
`paper/nodal-concentration-bf/main.tex` (Lemmas 2.1–2.6, 3.1, 3.2, 4.1, 4.2, Proposition 5.1, proof of Theorem 1.1, Remark 5.2,
§6, open problem (3)), `targets/kostlan-lower-tail/constructor_A.md` §9 and Lemma 10.2, `targets/kostlan-lower-tail/AUDIT.md`,
`targets/SEVENTH_PASS_CANDIDATES.md` (note 5) and the sheet `problems/N095-*/problem.tex`. Added during the audit: FFM26
(arXiv:2605.20587, TeX source: §1, Theorems 1, 3, 5, Examples 1–2) and the abstracts listed in §10 below.
**Not opened (as instructed):** `targets/rm-lower-tail/blind_reconstruction_A.md`, `targets/rm-lower-tail/code_blind_A/`.
`blind_statements_A.md` was read.

## Verdict summary

**No fatal error was found.** Every claim of the ledger (§0) is VALID; the mathematics needs no fix. There are two must-fix items, both
about the text that would go on the sheet: F1 (the novelty statement overlooks finite-range covariances, misstates what BMR20 gives for
fast-decaying covariances, and only says "compare" about the FFM26 persistence bounds) and F2 (two precision points in the proposed
item (11) and in "Still open"). The optional remarks are R1–R8.

| Ledger claim (§0 of the constructor's file) | Verdict |
|---|---|
| Theorem A (speed R^m, every m ≥ 2, β > m) | VALID |
| Theorem B (Bargmann–Fock, every level; speed R^m optimal for it) | VALID |
| Theorem C(a) (ν(ℓ) exists, = sup, 0 < ν(ℓ) ≤ C(q) uniformly in ℓ, ν(0) = ν) | VALID |
| Theorem C(b) (lower tail at speed R^m at every level) | VALID |
| Theorem C(c) (a.s. liminf; L¹ law of large numbers in cubes) | VALID |
| Theorem C(d) (= McAuley's constant under C⁵) | VALID (McA26, Thm 2.2 used as a black box; hypotheses and the normalisation Λ_R = [−R/2, R/2]^d checked in the source) |
| Proposition D (β ∈ (m/2, m]; β > m sharp) | VALID (stated with "R ≥ R_0" in §1; the ledger row and the proposed sheet text drop it: F2) |
| Lemma 3.1 (C^j versions, locality) | VALID |
| Lemma 3.2 ((ρ1)–(ρ4) in ℝ^m, ν > 0, Σ > 0, density bound) | VALID |
| Lemma 3.3 (Bulinskaya at every level, uniform in ℓ) | VALID |
| Lemma 3.5 (remainder bounds, Morrey with p = 2m, no decay) | VALID |
| Lemma 3.8(c) | VALID |
| Lemma 5.1 (σ_W² < ∞ for β > m) | VALID |
| Lemma 6.1 (superadditivity) | VALID |
| Proposition 6.2 (mean of the truncated counts at level ℓ) | VALID |
| Proposition 8.1 (ν(ℓ) > 0) | VALID |
| Proposition 8.2 (ν(ℓ) ≤ C(q) uniformly in ℓ) | VALID |
| Remark 8.5(a) (nodal lower concentration of BMW19) | VALID (wording, R4) |
| Remark 8.5(b) (conditional on BMW19, Thm 1.5(b)) | VALID as a conditional statement (hypotheses and statement match the source) |
| Planner's note (§11) | VALID (quote exact; verdicts follow from the proof) |
| Numerics (§14) | VALID as evidence (re-run: all checks pass) |
| *Not in the ledger, also checked:* Lemmas 3.4, 3.6, 3.7, 3.8(a)(b), 3.9, Cor. 3.10, (3.1), (3.2), Theorem 7.1, Proposition 8.3, Remark 7.2 | VALID |
| *Literature verdicts (§12)* | VALID WITH FIXES (F1) |
| *Proposed sheet text (§13)* | VALID WITH FIXES (F1, F2) |

## Per-claim findings

### 1. Regularity in ℝ^m with three L² derivatives (highest priority)

**Lemma 3.1 — VALID.** For |α| ≤ j, E|Z_α(x) − Z_α(y)|² = ‖∂^αk(x−·) − ∂^αk(y−·)‖² ≤ |x−y|²‖∇∂^αk‖², which needs only
∇∂^αk ∈ L², i.e. derivatives of k of order ≤ j+1 in L² (planar proof, Minkowski's integral inequality, dimension-free). Gaussian
increments give E|ΔZ|^{2m} = (2m−1)!!(E|ΔZ|²)^m ≤ C|x−y|^{2m} = C|x−y|^{m+m}; the Kolmogorov–Chentsov criterion for fields indexed by
ℝ^m (exponent a = 2m, excess b = m > 0; Kallenberg, FMP 2nd ed., Thm 3.23) gives continuous versions. Any moment order p > m would do;
Gaussianity makes them free. The differentiability step (Riemann sums of the L²-valued integral
∫_0^t ∂^{α+e_i}k(x+τe_i−·)dτ, applied to the isometry W, valid simultaneously for rational x, t and then for all by continuity) needs
only the continuity of Z_{α+e_i}, |α+e_i| ≤ j, which is the previous step; it runs in each coordinate direction verbatim. Locality:
(k*W)(x) is F(B̄(x,a))-measurable when supp k ⊂ B̄(0,a) (symmetric ball), and a continuous path on E is determined by a countable
dense subset; the completed σ-algebras absorb the version. With j = 2 the hypothesis is exactly (W1_m). **No hidden extra
smoothness is needed in higher dimensions**; the planar constructor's remark (⌊m/2⌋+3 derivatives via Sobolev embedding) was
conservative.

For the truncation: q_r = qχ_r is C³ with compact support (so all its derivatives up to order 3 are bounded and compactly supported,
hence in L²); k_r = q(1−χ_r) satisfies (3.1) by the Leibniz rule (derivatives of χ_r are bounded uniformly in r ≥ 1 and vanish on
B(0,r)) and dominated convergence. supp q_r ⊂ B̄(0,2r), so restrictions of F_r to closed sets at mutual distance > 4r are measurable
for σ-algebras of pairwise disjoint sets, hence independent as a family (jointly Gaussian generators, uncorrelated across sets).

**Lemma 3.4 (Morrey, p = 2m) — VALID.** GT01, Lemma 7.16 with Ω = S = U (convex, |U| = 1, d = √m) gives
|φ(x) − φ_U| ≤ ((√m)^m/m)∫_U|x−y|^{1−m}|∇φ(y)|dy. Hölder with exponents p' = 2m/(2m−1) and p = 2m: the kernel
|x−y|^{(1−m)p'} is integrable on U iff (m−1)·2m/(2m−1) < m iff −2 < −1, always true. With |φ_U| ≤ ‖φ‖_{L^p(U)} and
|∇φ|^p ≤ m^{p/2−1}Σ|∂_iφ|^p the claim follows. (Also verified in the Kostlan audit, tool 9.3.)

**Lemma 3.5 — VALID.** Pathwise Morrey on each of ≤ (s+1)^m closed unit cubes of Q (possible since s ≥ 1), applied to φ = G_r ∈ C²
and to φ = ∂_iG_r ∈ C¹. The right-hand sides are finite pathwise (continuous integrands on compact cubes); Tonelli and
stationarity give E∫_U(|∂^αG_r|^p) = c_p‖∂^αk_r‖^p, |α| ≤ 2, by Lemma 3.1 (∂^αG_r is a version of (∂^αk_r)*W). **Which derivatives
are used:** the sup bounds involve L² norms of derivatives of k_r of order ≤ 2 only; the third derivatives of q enter only through
Lemma 3.1 (to have a C² version, so that ∂_iG_r ∈ C¹ and Morrey applies pathwise to it). All of these exist under (W1_m) and tend to
0 by (3.1). The Markov steps are correct ((√m)^{2m} = m^m). No decay of q is used: correct.

### 2. Where β > m is used

**(3.2) and Lemma 5.1 — VALID.** The split at |w| = |y|/2 gives |K_{G_r}(y)| ≤ 2^{β+1}c_{β,m}A²(1+|y|)^{−β} uniformly in r (since
|k_r| ≤ |q|), with c_{β,m} = |S^{m−1}|B(m, β−m) < ∞ iff β > m. For |j−k|_∞ = t ≥ 6: |y|_∞ ≥ st − s − 4 ≥ t − 5 ≥ t/6, using
(s−1)(t−1) ≥ 0. Near indices 11^m, shells n_m(t) = (2t+1)^m − (2t−1)^m ≤ 2m(2t+1)^{m−1}; the series is O(Σt^{m−1−β}) < ∞ iff β > m.
The threshold is the right one: for |q| ≍ |x|^{−β} with m/2 < β < m, K ≍ |y|^{m−2β} and the row sum diverges.

**Borell–TIS and Lemma 3.7 — VALID**, dimension-free (planar Lemma 4.1 verbatim: Φ = sup Σ_j a_jH(t_j) over a countable family,
Schur test, EΦ ≤ √|J|m_H ≤ ½μ√(δ|J|), then Borell–TIS with u = ½μ√(δ|J|)). It uses σ_H only through Lemma 5.1.

**Nothing else uses β > 2, β > m, or planar geometry.** I traced every use of decay: Theorem 7.1 uses it only through σ_W (Lemma
5.1); Theorem C(a) (Lemmas 3.2, 6.1, Props 8.1, 8.2) uses none; Proposition 8.3 uses it through Theorem 7.1; Theorem C(d) uses it
for q ∈ L¹ and for (CovDecay-Weak); Theorem B and Proposition D use none (Gaussian facts only). Planar geometry entered the planar
paper only in the stability lemma (curves), the counting corollary (arcs), Lemma 2.6 (Steiner's formula) and the constants 121 and
8t; all four are replaced (Kostlan 9.1, 9.2, Lemma 3.8, the 11^m/n_m(t) counts).

### 3. Lemma 3.2 and Lemma 3.3

**Lemma 3.2(a) — VALID.** NS16 Theorem 1 (read in the source): (ρ1) ∫|λ|⁴dρ < ∞, (ρ2) no atoms, (ρ3) not supported on a linear
hyperplane, conclusion a.s. and L¹ convergence of N_S(R;F)/vol S(R) for every bounded open convex S ∋ 0, and ν > 0 under (ρ4):
"there exist a finite compactly supported Hermitian measure μ with spt μ ⊂ spt ρ and a bounded domain D with Fμ|_{∂D} < 0 and
(Fμ)(u_0) > 0 for some u_0 ∈ D". NS16 normalises k = Fρ with e^{2πix·λ}, matching the constructor's Plancherel computation. The
(ρ1) identity ∫|λ|⁴|q̂|² = (2π)^{−4}Σ_{i,j}‖∂_i∂_jq‖² is correct. Appendix C.1 (read): if (ρ4) fails then spt ρ lies in a quadric
{Aλ·λ = b} (the source writes "b ∈ ℝ^m", a typo for b ∈ ℝ; the proof uses the (m(m+1)/2+1)-vectors (1, λ_iλ_j)); such a set with
(A,b) ≠ 0 is the zero set of a nonzero polynomial, hence Lebesgue-null, while spt ρ has positive Lebesgue measure because
0 ≠ ρ ≪ dλ. Proof valid in every m. The L¹ convergence with S = Λ°(0,1) gives a_0(t)/t^m → ν. No decay used: correct.

**Lemma 3.2(b) — VALID.** E F(x)∂_iF(x) = ⟨q, ∂_iq⟩ = ∂_ik(0) = 0 (k even and C¹; also NS16 Lemma 4). If ‖a·∇q‖ = 0 then a·∇q ≡ 0
(continuous), q is constant on lines parallel to a, and q ∈ L² plus Fubini forces q = 0 on a.e. line, hence q ≡ 0 by continuity.
This genuinely removes the planar use of (W2) here. Density bound: (F(x),∇F(x)) ~ N(0, diag(‖q‖², Σ)), D = (2π)^{−(m+1)/2}
(‖q‖²det Σ)^{−1/2}.

**Lemma 3.3 — VALID, uniformly in ℓ.** On {sup_Q|∇F| ≤ A, sup_Q‖∇²F‖ ≤ A}, a point of Crit_μ(F−ℓ;Q) in the sub-cube of centre u_l
gives |F(u_l) − ℓ|, |∇F(u_l)| ≤ μ + A√mμ/2 ≤ (1+A√m)μ (segments stay in the convex sub-cube). The box probability is at most
D(2a)^{m+1} for every ℓ, and n ≤ ((s+1)/μ)^m because μ ≤ 1. The first two terms do not involve ℓ or x_0 (stationarity) and tend to
0 as A → ∞. (b) follows by monotone limits and a countable cover. The level enters only through a shift of the Gaussian vector,
and the density bound is uniform: correct.

### 4. The level-ℓ constant

**Lemma 6.1 — VALID.** k^m disjoint open sub-cubes of side t inside Λ°(0,t'); superadditivity (Cor. 3.10(b)) and stationarity give
a_ℓ(t') ≥ k^m a_ℓ(t), and (kt/t')^m ≥ (1 − t/t')^m. Values in [0,∞] are allowed; liminf ≥ sup ≥ limsup. Measurability of the
counts by Lemma 3.3(b) and Cor. 3.10(d).

**Proposition 6.2 — VALID.** Checked line by line: (1) uses only t^{−m}a_ℓ(t) → ν(ℓ) (Lemma 6.1), not NS16's L¹ limit; (3) Lemma
3.3(a) with threshold 2μ ≤ 1; (4) Lemma 3.5. On B, Crit_μ(F_r−ℓ;Q) = ∅ (triangle inequality), and Lemma 3.9 with u = F−ℓ,
g = −G_r, thresholds (2μ, 2μ), l = 1, W_Γ ⊂ Λ°(0,s−2) (half-side (s−4)/2 + 1) gives distinct components of
Z(F_r−ℓ) in Q^−. Hence Y ≥ N_0 on B and EX ≥ (κ+5η)s^m − M·ηs^m/M.

**Proposition 8.1 — VALID.** NS16 Lemma 11 (read: "Let μ be a compactly supported Hermitian measure with spt μ ⊂ spt ρ. Then for
each closed ball B̄ and each ε > 0, P{‖F − μ̂‖_{C(B̄)} < ε} > 0") applies to ±λμ, which is again compactly supported, Hermitian, with
the same support. The sign bookkeeping is right in both cases (λ > (|ℓ|+1)/a; on ∂D, ±λh − ℓ has the strict sign opposite to its
value at u_0). For G uniformly close to h_± on D̄, Z(G−ℓ) ∩ D ≠ ∅ (connectedness of D) and Z(G−ℓ) ∩ D = Z(G−ℓ) ∩ D̄ is clopen in
Z(G−ℓ), so every component meeting D lies in D ⊂ Λ°(0,t). This is NS16 §6.3.2 with a scaling; correct.

**Proposition 8.2 — VALID.** I read NS16 §5.1 (standing assumptions (i) C^{2,2} kernel with constant M, (ii) det C_x ≥ κ), Lemma 8
(abstract counting lemma), Lemma 10 (regular components) and §5.8. Checks:
- the standing assumptions hold for f = F/‖q‖ with M_f = max_{|α|≤2}‖∂^αq‖²/‖q‖² and κ_f = det Σ/‖q‖^{2m}, independent of ℓ;
- Lemma 10's proof uses the level only in two places: z_i is an interior extremum of |f−ℓ'| on the regular domain Y_i, so
  ∇f(z_i) = 0 (unchanged), and the nearest boundary point p satisfies f(p) = ℓ', so |f(x) − ℓ'| ≲ ρ_iW_j on V_i ∩ X_j (the source
  writes ≤ ρ_iW_j; the honest constant is 2, irrelevant); the gradient bound |∇f(x)| ≤ ρ_i^βW_j uses only ∇f(z_i) = 0;
- with Φ_{ℓ'} = |f−ℓ'|^{−t}|∇f|^{−tm}, independence of f(x) and ∇f(x) (constant variance) gives
  EΦ_{ℓ'}^{q_0} = E|Z−ℓ'|^{−tq_0}·E|∇f|^{−tmq_0} with E|Z−ℓ'|^{−s} ≤ 1 + 2(2π)^{−1/2}/(1−s) for every ℓ' (split at |Z−ℓ'| = 1) and
  E|∇f|^{−tmq_0} < ∞ since tmq_0 < m and ∇f(0) has a bounded density; Lemma 8 then gives E*N_reg^{q_0} ≤ C_1R^{q_0m} uniformly in ℓ';
- §5.8 needs only that Z(f−ℓ') is a closed C¹ hypersurface (Lemma 3.3(b)); the "trivial bound" R^m for domains of volume
  ≥ vol B(1) inside B_R is volume counting. E*X ≤ (E*X^{q_0})^{1/q_0} holds for outer expectations.
So E N(F−ℓ; B(0,R)) ≤ C_0(q)R^m uniformly in ℓ, and ν(ℓ) ≤ C_0(q)(m/4)^{m/2}. Correct.

**Theorem C(a) — VALID** (Lemma 6.1, Lemma 3.2(a), Props 8.1, 8.2; no decay used).

### 5. Theorem 7.1 (= Theorem A and Theorem C(b)) and Remark 7.2

**VALID.** Checked every line:
- η = (ν(ℓ)−κ)/8 gives κ + 7η < ν(ℓ); δ = ηs^m/M ∈ (0,1]; r fixed with m_r(s) ≤ μ√δ/2 (possible since m_r(s) → 0); p = ⌈4r/s⌉+2.
- (7.1) from Lemma 3.8(b) with K = S(R), per S(R) = R^{m−1}per S (Lemma 3.8(a) for convex K in ℝ^m: coarea and monotonicity of
  surface area under inclusion of convex bodies; checked in the Kostlan audit, tool 9.6).
- Deterministic step: Lemma 3.9 with u = F_r−ℓ ∈ C², g = G_r, thresholds (μ, μ), l = 1, W_Γ ⊂ Λ°(sj,s); components from different
  tiles are distinct (disjoint open tiles), so (7.2) holds.
- Colour classes: distinct j, k ∈ J_a have |j−k|_∞ ≥ p, so dist(Q_j,Q_k) ≥ (p−1)s ≥ 4r+s > 4r; X_j is a function of F_r|_{Q_j},
  hence (X_j)_{j∈J_a} are independent; Hoeffding with P = p^m classes.
- Lemma 3.7 with H = G_r: the tiles Q_j = Λ(sj, s) are admissible there (side s' = s ∈ [s, s+4], Q_j ⊂ Λ(sj, s+4));
  m_H = m_r(s) by stationarity; σ_H ≤ σ_W by Lemma 5.1.
- Conclusion: N_S ≥ |J|(EX − ηs^m) − Mδ|J| ≥ (κ+2η)|J|s^m; R_2 and R_1 are correctly computed; c = min(η²s^m/(p^mM²),
  μ²η/(16Mσ_W²)). The exponents in Remark 7.2 are right (the only m-dependence is P = p^m, the tile count (7.1), Morrey's p = 2m and
  the moment order 2m).
- Stability for compact C² hypersurfaces (Kostlan 9.1): the flow of X = ∇u/|∇u|² on Γ × (−μ, μ) is C¹, injective, with invertible
  differential (∂_sΨ = X is transversal to {u = s}; the time-s flow maps T_pΓ injectively into T{u = s}); Steps 2–3 are
  dimension-free. Corollary 3.10(c) ("a single arc" becomes "a connected C² hypersurface patch"). Correct.
- Lemma 3.8(c): the convex-combination identity x + v = (R+τ/r_S)[λx/R + (1−λ)r_Sv/τ] with λ = R/(R+τ/r_S) checks out; ∂S is
  Lebesgue-null.
Measurability of the truncated counts: as in planar Cor. 3.2(d), with Ω' replaced by {Crit_μ(F_r−ℓ;Q_j) = ∅}. Correct.

### 6. Proposition 8.3, Theorem C(d), Remark 8.5

**Proposition 8.3 — VALID.** Borel–Cantelli along integers (Σ_n e^{−c vol S(n)} < ∞), monotonicity S(n) ⊂ S(R) for n ≤ R < n+1,
then E|Z_R − ν(ℓ)| = E(Z_R−ν(ℓ)) + 2E(ν(ℓ)−Z_R)^+ ≤ 2E(ν(ℓ)−Z_R)^+ → 0 by dominated convergence (the positive part is bounded
by ν(ℓ) < ∞, and EZ_R ≤ ν(ℓ) because ν(ℓ) is a supremum). Neat and correct.

**Theorem C(d) — VALID.** McA26 v2 (read in the source): Theorem 2.2 (label `t:lln`; Definition 2.1 precedes it, assumptions are
unnumbered) — "Let f satisfy Assumption (Basic) and ℓ ∈ ℝ and suppose ... Assumption (CovDecay-Weak) holds ... there exists
c = c(ℓ) ∈ ℝ such that Φ(Λ_R, f)/R^d → c almost surely and in L²". (Basic): d ≥ 2; E f(0) = 0, Var f(0) = 1; f C⁴ a.s.;
sup_{|α|≤2}|∂^αK(x)| → 0; the support of the spectral measure contains an open set. (CovDecay-Weak):
∫_{Λ_R²}K̃(x−y)dxdy = O(R^{2d}(log R)^{−1−ε}), with McAuley's remark that |K(x)| ≤ C(1+|x|)^{−β}, β > 0, suffices. McAuley's
spectral measure uses e^{it·x} (no 2π), which does not affect "contains an open set". The constructor's verification of each item is
correct: C⁴ paths by Lemma 3.1 with j = 4 (needs q ∈ C⁵, five L² derivatives); ∂^αK(y) = ⟨∂^αq(·+y), q⟩/‖q‖² → 0; q ∈ L¹ by
(W2_m), so {q̂ ≠ 0} is a nonempty open subset of spt ρ; (3.2) gives the power bound. Components of {f = ℓ} meeting Λ_R but not
∂Λ_R are exactly those in the open cube. L² convergence implies L¹, so c(ℓ/‖q‖) = ν(ℓ) by Proposition 8.3.

**Remark 8.5(a) — VALID (R4 optional).** BMW19 Definition 1.4 and Theorem 1.5 read in the source (numbering checked: Defs 1.1,
1.2, Thm 1.3, Def 1.4, Thm 1.5). The bijection "nodal domain G with Ḡ ⊂ B(R) ↦ outer boundary" onto components of Z(F) in B(R)
holds when 0 is a regular value: the boundary of the unbounded component of ℝ^m∖G is connected (unicoherence of ℝ^m) and lies in
one component γ ⊂ ∂G; if γ is the outer boundary of G then G lies on the bounded side of γ (otherwise the bounded side of γ together
with γ would be a bounded component of ℝ^m∖G, because G fills a one-sided collar of γ); the inverse sends γ to the domain adjacent
on its bounded side, whose closure lies in conv γ ⊂ B(R). A domain contained in B(R) whose closure meets ∂B(R) forces a tangency of
Z(F) with ∂B(R) (a transversal crossing would put part of G outside B(R)), which is excluded a.s. by NS16 Lemma 6(ii) applied to
F/‖q‖ (its hypotheses are NS16's §5.1 standing assumptions, which hold). The exponential bound is then o(R^{−d}).

**Remark 8.5(b)** is correctly tagged [conditional]; the quoted statement of BMW19 Theorem 1.5(b) and the axioms ((ρ1) no atoms,
(ρ2) a moment of order p > 6, (ρ3), (ρ4) c_NS > 0) match the source. The kernels q_β satisfy all these axioms, so the last sentence
of the remark (the exponential form fails for some fields satisfying all axioms) is correct.

### 7. Theorem B

**VALID.** Step 1: E F(x)ξ = (q*e)(x), F^⊥ independent of ξ, F + tg = (ξ + t‖h‖)(q*e) + F^⊥, mutual absolute continuity of the
laws on C(Q_0); on {sup_{Q_0}|F| < tγ}, min(F + tg) > 0. Step 2: Pitt (nonnegative covariances ⇒ association, any finite
dimension), Esary–Proschan–Walkup for increasing events, monotone limits in L then η. Step 3: the lattice cubes meeting S̄(R) have
disjoint interiors and lie in S̄(R) + B̄(0,√m), so n ≤ (1 + √m/(r_SR))^m vol S(R) by Lemma 3.8(c). Level ℓ: ℓ ≤ 0 handled by
{min F > 0}, ℓ > 0 by {max F < 0} and the symmetry F ↦ −F. Since p_0 < 1, p_0^n ≥ p_0^{bound}. The closing parenthetical (any q*W
with q*q̃ ≥ 0) is the planar remark verbatim and holds (q*h = Σ_l K(·−y_l) > 0 on Q_0 for a fine grid since K(0) > 0, K ≥ 0).

### 8. Proposition D

**VALID.** Checks: q_β ∈ C^∞ with |∂^αq_β| ≤ C_α(1+|x|)^{−β−|α|}, all in L² since 2β > m; |q_β| ≤ 2^{β/2}(1+|x|)^{−β}; ν > 0 by
Lemma 3.2 (no decay). Cameron–Martin in the single coordinate ξ = W(e) and Cauchy–Schwarz: P{F ∈ E} ≥ P{F + q*h ∈ E}²e^{−‖h‖²},
‖h‖² = a²ω_m(2R')^m. For |x| ≤ R', B(0,R') ⊂ B(x,2R'), so (q*h)(x) ≥ a∫_{B(0,R')}q ≥ aθ(R') with θ = c_1R'^{m−β} (β < m, once
R'^{m−β} ≥ 2) or c_2 log R' (β = m). Borell–TIS for the process (εF(t))_{t∈Λ(z,1)∩ℚ^m, ε=±1} (σ² = ‖q‖², no decay needed) and a
union bound over ≤ (2R'+2)^m unit cubes give P{sup_{S̄(R)}|F| ≤ H} ≥ ½ with H² ≤ C log R. With a = 2H/θ: exponent
4H²ω_m2^mR'^m/θ² = O(R^{2β−m}log R) (β < m) or O(R^m/log R) (β = m), both o(R^m) because 2β − m < m.

*Does it show what is claimed?* Yes. (i) β > m cannot be weakened within (W2_m): for every β ≤ m the class "(W1_m), (W3) and
|q| ≤ A(1+|x|)^{−β}" contains q_m (since (1+|x|)^{−m} ≤ (1+|x|)^{−β}), for which Theorem A fails; and for each β ∈ (m/2, m] it
contains q_β itself. (ii) For m = 2, q_2 = (1+|x|²)^{−1} satisfies (W1), (W3) and |q_2| ≤ 2(1+|x|)^{−2}, i.e. every hypothesis of
sheet item (1) except the strict inequality, and P{N_S(R;F) = 0} ≥ ¼e^{−CR²/log R} ≫ 2e^{−cR²}; so β > 2 cannot be replaced by
β ≥ 2. Remark (ii) of §10 (general q ≥ 0) is also correct as stated.

### 9. Planner's note (§11) and proposed sheet text (§13)

**§11 — VALID.** The quote is exact (`targets/SEVENTH_PASS_CANDIDATES.md`, notes for the coordinator, item 5, line 463). The
step-by-step verdicts follow from the audited proof: the toolkit transfers; the variance proxy forces β > m (Lemma 5.1, Proposition
D); at ℓ ≠ 0 the constant ν(ℓ), its positivity and finiteness, and Bulinskaya at level ℓ are genuine extra inputs (NS16 Theorem 1
and Lemma 6 are stated at level 0 only — checked in the source).

**§13 — VALID WITH FIXES.** I compared the proposed replacements with the current sheet (`problem.tex`, "Answer (partial)" at
line 125, credits at lines 269–300, "Still open" at line 302); the quoted passages to be replaced are verbatim. Every mathematical
sentence of the proposed item (11) is proved, with these exceptions:
- the lower bounds for q_β are stated without "for R ≥ R_0" (F2(a)): as written they fail for small R (for R < 1, log R < 0 and
  ¼e^{−CR^{2β−m}log R} > ¼ can exceed 1 when C is large; the β = m bound is undefined at R = 1 and exceeds 1 just below it);
- the proposed "Still open" text says "long-range fields (β ≤ m in (W2_m), where speed R^m fails by (11))" (F2(b)): (11) shows
  failure only for the kernels (1+|x|²)^{−β/2} (and, by §10 remark (ii), for some q ≥ 0), not for every kernel that satisfies the
  decay bound only with β ≤ m (an oscillating kernel with such a bound is not covered);
- the novelty paragraph (F1, see §10 below).
The proposed "Answer (partial)" calls R^m "the optimal speed" for the whole class; optimality is proved for Bargmann–Fock (Theorem
B) and for kernels with q*q̃ ≥ 0 (the parenthetical after Theorem B), not for every kernel of the class (R1). This mirrors the
existing planar sentence of the sheet, so it is optional.

### 10. Literature and novelty

**Sources checked in full text (TeX sources in `/tmp`).** NS16, RV19 (Theorem 1.4: planar; C_0e^{−c_0s} under Gaussian covariance
decay, C_0s^{4−α+δ} under |κ| ≤ C|x|^{−α}, α > 4 — matches the constructor's §12), BMR20 v3, McA26 v2, BMW19, FFM26.

**BMR20, Corollary 1.6, and finite-range covariances (the main literature finding).** The statement (read in v3): for a
super-additive topological count with a law of large numbers, under (1.4) (∂^ακ → 0, |α| ≤ 2), for every affine stratified B and
ε, C > 0 there are c_1, c_B with P[N(sB)/(s^d Vol B) ≤ c_N − ε] ≤ c_1 inf_{r∈[1,s]}(e^{−C(s/r)^d} + e^{c_B(s/r)^d}(rs)^d κ̄(r)),
κ̄(r) = sup_{|x|≥r}|κ(x)|; consequences: polynomial for power decay, exp(−γ s^{dα/(d+α)}) for κ ≤ c e^{−β|x|^α} (every α > 0,
not only α = 2). The proof (§6) treats only mesoscopic r ∈ [g_s, s/g_s] and extends to all r by "the right-hand side is bounded
below otherwise". Two consequences for this target:
1. *Finite-range covariances.* If κ = q*q̃ vanishes outside B(0, r_0) (e.g. q compactly supported), the proof of Corollary 1.6
   run at a **fixed** block size r > r_0, r ≥ r_h (the scale at which the law of large numbers makes a block bad with probability
   < h), has zero mixing error (r-separated blocks are independent), and gives P ≤ 2^{(Vol B+o(1))(s/r)^d}h^{ν'(s/r)^d} ≤ e^{−c s^d}
   once h < 2^{−Vol B/ν'}, where ν' = c_dεVol B/(2c_N − ε) is BMR20's constant (their "ν"). This is the constructor's own proof
   with G_r ≡ 0 (for supp q ⊂ B̄(0,a) and r ≥ a, q_r = q). So, for compactly supported covariances, speed R^m in
   every dimension (and at level ℓ, given a law of large numbers in cubes at level ℓ: McA26, Theorem 2.2 under C⁴, or NS16
   "verbatim" according to McA26) is a routine consequence of the RV19/BMR20 block argument. I found it stated nowhere: McA26's
   2026 survey of known lower concentration (§1.2, "Concentration bounds") lists only the polynomial and the R^{dα/(d+α)} bounds.
   Verdict: folklore; no novelty should be claimed for it.
2. *A caution on citing BMR20 for it.* Read literally at a fixed r > r_0 (where κ̄(r) = 0), (1.3) would give
   P ≤ c_1e^{−C(s/r_0)^d} for every C > 0, which is false when κ ≥ 0 (e.g. q ≥ 0 compactly supported: the Theorem B argument
   gives P{N(sB) = 0} ≥ e^{−C's^d}); the reduction to mesoscopic r fails exactly there. So the finite-range case should be credited to the method, not to the statement.

The constructor's §12 ("None gives a lower tail for component counts at speed R^m, m ≥ 3") and the proposed novelty sentence ("the
previous lower-tail bounds in ℝ^m were polynomial, or of speed R^{2m/(m+2)} for the Bargmann–Fock field") therefore need F1.

**McA26 (v2).** Theorem 2.2 (LLN at every level, a.s. and L², under (Basic) incl. C⁴ paths, and (CovDecay-Weak)); Corollary 2.5
(super-polynomial two-sided concentration when (CovDecay-Pol) holds for every β > d, in the setting of Theorem 2.4); Theorem 2.4(3)
for level-set component counts in d ≥ 3 needs (ArmDecay-NonCrit), which McAuley says holds for |ℓ| > ℓ_c and not at all non-critical
levels in d ≥ 3; at ℓ = 0 with ℓ_c > 0 both alternatives of (ArmDecay-NonCrit) fail (the sets {f ≥ −ε} and {f ≤ ε} percolate). The
constructor's description is accurate. McAuley's remark that the NS16 proof "holds verbatim for excursion sets and arbitrary
levels" is in §1.2 ("Related literature", line 119 of the source).

**FFM26 (arXiv:2605.20587, May 2026; Feldheim, Feldheim, Muirhead; title as in the constructor's bibliography entry).** Theorem 1:
θ_μ(T) := −log P[f ≥ 0 on B(T)] ~ ‖μ_{a.c.}‖(d−α) cap_f(B(T)) log T for spectral singularity of order α ∈ [0, d) under
(Non-singularity) and (Regular capacity growth). Theorem 3 and Example 2(1): if μ_{s.c.} = 0 and K(x) ~ γ^{−1}|x|^{−α}, α ∈ (0, d),
then θ_μ(T) ~ cT^α log T. Theorem 5 (stated for **every** continuous centred non-degenerate stationary Gaussian field):
θ_μ(T) ≤ (m^+(d−α^−)_+ + δ) log T · cap_f(B(T+T^δ)) eventually, where m^+ is FFM26's constant (= ‖μ_{a.c.}‖ when μ_{s.c.} = 0). FFM26
state that their results hold for persistence above any fixed level, so {F ≥ ℓ'} ⊂ {F > 0} with small ℓ' > 0 covers strict
positivity, and persistence on B(0, ρ_SR) ⊃ S̄(R) implies persistence on S̄(R). For q_β, m/2 < β < m: μ = |q̂|²dλ (absolutely
continuous) and K(y) ~ C_R|y|^{m−2β} (Riesz composition; confirmed numerically for m = 3 in `code_audit_A/check_cov_decay.py`), so
α = 2β−m and FFM26 gives −log P{F ≥ 0 on B(0,T)} ~ cT^{2β−m}log T: the persistence bound of Proposition D for β < m is a weak form
of a known result, and its order is exact. For β = m, α^− = m, so Theorem 5 gives θ = o(log T · cap_f(B(T))); with cap_f(B(T)) ≍ T^m/log²T (my estimate from
K(y) ~ 8π|y|^{−3}log|y| in m = 3, confirmed numerically, and the Fourier lower bound for the energy; not checked in detail) this
would be o(T^m/log T), slightly stronger than Proposition D. The constructor's §12 already disclaims novelty for the persistence bound
("of the order given by Feldheim–Feldheim–Muirhead"); the proposed sheet text only says "compare", which F1 corrects.

**Other recent work (2024–2026).** I opened the abstracts of 2501.14707 (McAuley–Muirhead, GFF cluster counts), 2512.17524
(Gass–Peccati, nodal volume), 2602.20434 and 2606.15630 (Beliaev–Hegde: high maxima; excursion fluctuations), 2610.37240
(Cheng–Liu–Shao–Xu: CLTs for the unbounded excursion component), 2612.12353 (Hegde: critical-point holes); all exist, all are as
described in the constructor's §12, and none gives a lower tail for component counts at speed R^m in m ≥ 3 or at ℓ ≠ 0. My own
searches: two web searches (lower tail of nodal/level-set component counts at volume speed in d ≥ 3; finite-range large
deviations for component counts) and four arXiv abstract searches through the HTML interface ("nodal components" concentration;
"level set" components "lower tail"; "Nazarov-Sodin" concentration; "number of connected components" "large deviations" Gaussian).
The arXiv API refused my queries (HTTP 429) for the whole session, so I did not repeat the constructor's author queries. One web
search summary claimed that McA26 proves exponential volume-order bounds in d ≥ 3; the source says otherwise (Corollary 2.5 is
super-polynomial, and §1.2 lists exponential concentration only for eigenfunction fields). Nothing else relevant turned up.

## Fixes

**Must fix (to be applied by whoever records the result; the constructor's file is not to be edited).**

**F1 — novelty statement (§12 verdicts and the §13 novelty paragraph).** *Gap:* (i) for compactly supported covariances, speed R^m
(m ≥ 3, and ℓ ≠ 0 given a law of large numbers at level ℓ) follows routinely from the RV19/BMR20 block argument (§10 above), so
"None gives a lower tail ... at speed R^m, m ≥ 3" and "the previous lower-tail bounds in ℝ^m were polynomial, or of speed
R^{2m/(m+2)}" are inaccurate; (ii) BMR20 gives speed R^{mα/(m+α)} for every covariance O(e^{−c|x|^α}), not only R^{2m/(m+2)};
(iii) the persistence bounds in the sharpness statement are (weak forms of) FFM26 results. *Fix:* replace the proposed novelty
paragraph by:

> (11) is new as far as we can tell for $m\ge3$, and for $\ell\ne0$ in every dimension, when the covariance $q*\tilde q$ is not
> compactly supported (for instance for the Bargmann--Fock field and for the kernels $(1+|x|^2)^{-\beta/2}$, $\beta>m$). For such fields
> the previous lower-tail bounds in $\R^m$ were polynomial for power-law covariances and of speed $R^{m\alpha/(m+\alpha)}$ for covariances
> $O(e^{-c|x|^\alpha})$ ($R^{2m/(m+2)}$ for the Bargmann--Fock field) \cite[Corollary~1.6]{BMR20}, and McAuley's super-polynomial bounds
> \cite[Corollary~2.5]{McA26} need covariance decay faster than every power and, for level sets in $m\ge3$, an arm-decay hypothesis that
> fails at $\ell=0$ whenever the critical level $\ell_c$ is positive (expected for $m\ge3$, and proved under fast covariance decay, as
> recalled in \cite{McA26}). For compactly supported covariances the speed $R^m$ follows from the block argument of \cite{RV19,BMR20}
> run at a fixed block size larger than the range, where exact independence replaces the mixing bound, given a law of large numbers
> in cubes; no novelty is claimed in that case. The existence of $\nu(\ell)$ is known under $C^4$ smoothness \cite[Theorem~2.2]{McA26};
> here it follows from superadditivity, NS16's positivity argument and NS16's moment bound run at level $\ell$. The proof is that of (1)
> with Morrey's inequality for $p=2m$, $p^m$ residue classes and the covariance row sum, which is where $\beta>m$ is used. The persistence
> lower bounds in the sharpness statement also follow from the general bounds of Feldheim--Feldheim--Muirhead
> \cite[Theorem~5]{FFM26}, which for $\frac m2<\beta<m$ give the exact order $R^{2\beta-m}\log R$ \cite[Theorem~3 and Example~2]{FFM26};
> no novelty is claimed for them. New, as far as we can tell, is the consequence for the component count: $\beta>m$ is sharp in (11),
> and $\beta>2$ cannot be replaced by $\beta\ge2$ in (1).

and change the §12 verdict bullets for Theorem A and Theorem C to "NEW AS FAR AS WE CAN TELL for covariances that are not
compactly supported; for compactly supported covariances routine from the RV19/BMR20 block argument at a fixed scale (no novelty)".
RV19 must then be in the sheet's bibliography (it is already cited there as \cite{RV19}).

**F2 — precision of the proposed sheet text (§13).**
(a) In item (11), replace "and $\P\{N_S(R;F)=0\}\ge\frac14e^{-CR^{2\beta-m}\log R}$ ($\beta<m$), $\ge\frac14e^{-CR^m/\log R}$ ($\beta=m$)" by
"and, for $R\ge R_0$ with $C,R_0<\infty$ depending on $m,\beta,S$, $\P\{N_S(R;F)=0\}\ge\frac14e^{-CR^{2\beta-m}\log R}$ ($\beta<m$),
$\ge\frac14e^{-CR^m/\log R}$ ($\beta=m$)" (as in the constructor's own §1 statement of Proposition D; the ledger row should say the same).
(b) In the proposed "Still open" text, replace "($\beta\le m$ in (W2$_m$), where speed $R^m$ fails by (11))" by "($\beta\le m$ in
(W2$_m$), where speed $R^m$ can fail, by (11))", and "is at most $R^{2\beta-m}\log R$ by (11)" by "is at most $R^{2\beta-m}\log R$ by
(11) (and $R^m/\log R$ for $\beta=m$)".

**Optional.**
- **R1.** "Answer (partial)": "holds at the optimal speed $R^m$" → "holds at the speed $R^m$, which is optimal for the Bargmann--Fock
  field". Optimality is proved only for Bargmann–Fock and for kernels with q*q̃ ≥ 0. (The current planar sentence has the same
  looseness.)
- **R2.** §10 remark (i): cite FFM26 Theorem 5 (no regularity hypotheses) and Theorem 3/Example 2(1) (hypotheses μ_{s.c.} = 0 and
  K ~ c|x|^{−α} hold for q_β, β < m) instead of "Theorem 1 ... under regularity conditions that we did not check"; FFM26's theorem
  counter is global, so "Theorem 1" is the right number for the log-asymptotics.
- **R3.** The letter D is both the density bound (Lemmas 3.2(b), 3.3) and NS16's bounded domain (Proposition 8.1); rename one.
- **R4.** Remark 8.5(a): BMW19's Definition 1.4 refers to their c_NS(ρ), defined under their axioms ((ρ2) with a moment of order
  p > 6); under (W1_m) alone say "the property (1.11) with c_NS replaced by ν", or add the hypothesis of Remark 8.5(b).
- **R5.** Item (11): "an open set $U$" → "a bounded open set $U$"; "$\nu(0)=\nu$" → "$\nu(0)=\nu$, the Nazarov--Sodin constant of $F$
  (\cite[Theorem~1]{NS16})", since ν is defined on the sheet only for the planar field.
- **R6.** §14, last bullet: "(Proposition D gives at most $R^{2\beta-m}\log R$)" → add "for β < m, and R^m/log R for β = m".
- **R7.** Outside this target, for the coordinator: the sheet's credit "(1) is new as far as we can tell" for the planar item has
  the same finite-range caveat as F1 (RV19's argument at a fixed block size gives speed R² for compactly supported covariances).
- **R8.** Informational: NS16 Appendix C.1 writes "b ∈ ℝ^m" for the constant of the quadric (it is a scalar); the constructor uses
  it correctly. In NS16 Lemma 10 the bound |f(x) − ℓ'| ≤ ρ_iW_j holds with a factor 2; irrelevant.

## Literature verdict

- **Theorem A for m ≥ 3: NEW AS FAR AS WE CAN TELL for covariances that are not compactly supported** (in particular the
  Bargmann–Fock field on ℝ^m and the power-law kernels with β > m). Previous best: BMR20, Corollary 1.6 (speed R^{mα/(m+α)} for
  covariances O(e^{−c|x|^α}); polynomial for power decay), and McA26, Corollary 2.5 (super-polynomial, not covering the nodal count for
  m ≥ 3 when ℓ_c > 0). **For compactly supported covariances: essentially KNOWN (folklore)** — routine from the block argument of
  RV19 (proof of Theorem 1.4) and BMR20 (proof of Corollary 1.6) at a fixed scale; not stated in either paper.
- **Theorem C (ℓ ≠ 0, every m ≥ 2, including m = 2): NEW AS FAR AS WE CAN TELL**, with the same finite-range qualification (there the
  block argument needs a law of large numbers at level ℓ, available from McA26, Theorem 2.2, under C⁴). Known ingredients: existence
  of ν(ℓ) (McA26, Theorem 2.2, C⁴; NS16 "verbatim" per McAuley); ν(ℓ) > 0 is NS16's argument with a scaling.
- **Sharpness consequence of Proposition D: NEW AS FAR AS WE CAN TELL** as a statement about the component count (β > m cannot be
  weakened within power decay; β > 2 cannot be β ≥ 2 in sheet item (1)). The persistence lower bounds behind it are **KNOWN**:
  FFM26 (arXiv:2605.20587), Theorem 5 in general, and Theorem 3 with Example 2(1) for the exact order R^{2β−m}log R when β < m. The
  consequence is a two-line corollary of either FFM26 or the constructor's elementary Cameron–Martin argument.
- Theorem B and Remark 8.5: no novelty claimed by the constructor; none to add.

## Numerics (evidence only)

- Re-ran `code_A/check_elementary.py` (`nice -n 10`, one thread): every check prints OK; the σ_W² partial sums converge for
  m = 3, β = 3.5, 3.2 and grow logarithmically for β = 3 = m, as Lemma 5.1 predicts.
- `code_audit_A/check_cov_decay.py` (output in `code_audit_A/check_cov_decay.out`, `nice -n 10`, one thread, about 3 s): the exact
  radial convolution K = q_β*q_β in ℝ³ at |y| = 10, …, 10⁴ gives K(y)|y|^{2β−3}/C_R → 1 for β = 1.75, 2.25, 2.75 (C_R the Riesz
  composition constant; convergence like |y|^{β−3}), K(y)|y|³/(8π log|y|) → 1 slowly for β = 3, and K(y)|y|^β/(2∫q) → 1 for β = 3.5, 4.
  This supports the constructor's §10 remark (i) and the applicability of FFM26 Theorem 3/Example 2(1) to q_β (β < m), α = 2β − m.

## What I did not check

- Proofs of the NS16 lemmas used as black boxes (Lemmas 6, 8, 10 and 11, §5.8, Appendix A): I read their statements and traced
  where the level enters, not the full proofs.
- McA26: proofs not read; Theorem 2.2 used as a black box (v2 numbering; v1 numbering not checked).
- BMW19 Theorem 1.5 and RV19 proofs; BMR20 Corollary 1.2 (mixing) proof.
- FFM26: statements of Theorems 1, 3, 5 and Example 2 only; their proofs, the exact meaning of "non-degenerate", and my estimate
  cap_f(B(T)) ≍ T^m/log²T for β = m were not checked in detail.
- Kallenberg's theorem number (FMP, 2nd ed., Thm 3.23) is quoted from memory; GT01 Lemma 7.16 was not re-read (it was checked in
  the Kostlan audit). The Kostlan §9 tools were re-read and their dimension-free arguments re-traced, not re-derived from scratch.
- No constant chasing.

**Audit completed:** Mon Dec 21 2026, 06:19 PT (constructor's file re-checked at that time: md5 `50d3a4f91a7b0f46ec68e078aa762ceb`,
739 lines, unchanged).
