Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N225, Q2: Morse inequalities, explicit high levels, variance of order R^{2d−α})

Audited file: `targets/highlevel-variance-order/constructor_A.md`, md5 082918c0b3cdce946d808f28ed9f6fd0, 972 lines (checked at the
start and at the end, unchanged). Sheet: `problem.tex` of N225, md5 622e9a9179a3ea86d3dbf02b64ffff58, 490 lines.

**VERDICT: VALID WITH FIXES.** The mathematics of §§2–6 is correct: I re-derived every lemma and theorem and found no gap, for (a),
(b), (c) with α < 2, (c) with 2 ≤ α < d, (d) and (e). Of the six required fixes, five concern the credits and the proposed sheet text (§9
of the report), and one adds a missing sentence on balls. The replacement text in §7 below contains F1–F5 and compiles; F6 is one sentence.

Required fixes (details in §4):

- **F1 (credit).** The lattice analogue of (b)–(c) at all sufficiently high levels is in print: McAuley–Muirhead [MM25, Lemma 4.2]
  prove μ′(ℓ) ≠ 0 for all large |ℓ| for the Gaussian free field on ℤ^d, d ≥ 3, and with their Theorem 1.4 this gives
  Var ∼ β_{d,1}μ′(ℓ)²R^{d+2} at all those levels, including α = d − 2 ≥ 2. The report did not read [MM25] and does not say this.
- **F2 (false formula in the sheet text).** The isotropic formula for ℓ_* is stated for every K(x) = k(|x|²). It holds only for
  k(0) = 1.
- **F3 (wrong deduction in the sheet's "Proof in brief").** The displayed inequality with p_d − p_0 − … − p_{d−1} does not give (a);
  it is weaker, for excursion sets in every d ≥ 2 and for level sets in every d ≥ 3.
- **F4 (overstatement in "What remains").** "(N) gives it at all levels |ℓ| > ℓ_*" is not proved for the excursion count at
  ℓ < −ℓ_*.
- **F5 (undefined references in the sheet text).** "(RV) of (9)", "s m_T" and "the sandwich of (9)" do not exist in the sheet, and
  "Let q be as in (8)" imports the hypothesis on q̃, which is not needed.
- **F6 (missing sentence on balls).** The sheet claims the ball bound at the levels ℓ > ℓ_*, |ℓ| > ℓ_*. The report proves it at ℓ_0 (Theorem 6.2), and
  Prop 6.1 transfers only Theorems 5.2–5.4 to ℓ_*. The same proof works; the sentence to add is in §4.2.

## 0. Status log (PT)

- 2026-12-21 12:37 PST. Read ROLES, AUDIT, the report, the N225 sheet, and the invoked statements in items (3), (8), (9) with their
  audit records. md5 confirmed. First pass over §§2–6 by hand.
- 2026-12-21 12:45 PST. Third-party sources read in /tmp (list in §5). Bibliography data confirmed. Jump-table test, d = 2 and 3.
- 2026-12-21 12:50 PST. Kac–Rice test (index and height), d = 2 and 3. Sheet patch drafted and compiled in /tmp.
- 2026-12-21 13:09 PST. Density test finished. Final version. The LaTeX of §7 was re-applied from this file to the sheet and is identical to the
  compiled copy; the patch file passes a dry run on the current sheet.

## 1. Verdict claim by claim

| Claim | Verdict | How checked |
|---|---|---|
| (a) Morse inequalities, limit and finite R (Thm 5.1) | **VALID** | Signs derived independently by handle attachment and surgery (§2.1). Lemmas 2.1–2.8, 3.1–3.3 re-derived line by line. Exact combinatorial test: 39,299 critical points in d = 2, 3, no violation. |
| (b) high levels (Lemma 4.1, Cor 4.2, Thm 5.2) | **VALID** | Regression, tail bound and determinant bounds recomputed with constants. Dini signs and evenness of ν_LS checked. |
| (c) for α < min(2, d) (Thm 5.3) | **VALID** | Item (9) quoted with its exact hypotheses and with fix F3 of its audit (normalisation (2R)^{−d}). |
| (c) for 2 ≤ α < d (Lemma 5.5, Thm 5.4) | **VALID** | Every input taken from item (9) re-proved for α < d (§2.4). The boundary error is C R^{d−1}·δ_T, not C R^{d−1}. No circular choice of constants. Upper bound and example re-derived for all α < d. |
| (d) threshold ℓ_* (Prop 6.1) | **VALID** | Moment bound by Jensen, algebra and isotropic formula recomputed (7.67, 12.21, 17.45 for d = 2, 3, 4). The formula in the sheet text needs F2. |
| (e) balls (Thm 6.2) | **VALID** | Ball lemmas of item (8) quoted with the right hypotheses; ties, boundary count and sensitivity bound re-derived on the ball. At the levels ℓ_* one sentence is missing in the report (F6). |
| Literature (§7) | **NEEDS F1** | All claims on [BMM18], [BMM20], [BMM22], [BMM25], [Gay22], [McA26], [AD22] confirmed at the source. [MM25] missing. No other prior result found. |
| Bibliography | **CONFIRMED** | All five new entries agree with the DOI registry or arXiv (§5.3). |
| Sheet text (§9) | **NEEDS F1–F6** | Sentence by sentence; replacement in §7. |

Lemma by lemma: 2.1, 2.2, 2.3 (wording W1), 2.4, 2.5, 2.6 (wording W3), 2.7, Prop 2.8, 3.1, 3.2, 3.3, 4.1, Cor 4.2, Thms 5.1–5.3,
Lemma 5.5, Thm 5.4, Prop 6.1, Thm 6.2: all correct. §6.3: the numerics are labelled as evidence; one sentence is wrong as worded (W2).

## 2. What was re-derived, and how I tried to break it

### 2.1 The jump table (Lemmas 2.1–2.4)

*Independent derivation.* When the level decreases through an interior critical value of index k (k negative eigenvalues),
{g ≥ t} gains a handle of index d − k, and {g = t} undergoes the surgery that replaces S^{d−k−1} × D^k by D^{d−k} × S^{k−1}. Hence:

- excursion count: a 0-handle (k = d) adds a component; a 1-handle (k = d−1) merges two components or none; a handle of index ≥ 2
  (k ≤ d−2) changes nothing;
- level count: ∅ → S^{d−1} (k = d, +1); S^{d−1} → ∅ (k = 0, −1); two sheets → a connected tube (k = d−1, d ≥ 3, −1 or 0); a connected
  tube → two sheets (k = 1, d ≥ 3, 0 or +1); connected → connected (2 ≤ k ≤ d−2, 0); two arcs → two arcs (d = 2, k = 1; −1, 0, +1).

This is the table of Lemma 2.4.

*Attempts at a counterexample* (all fail).

- Nested shells in d = 3: an island inside a shell-shaped component, joined by an index-2 point. Excursion −1; the island's sphere
  merges with the inner sphere of the shell, level −1.
- A handle attached to one component: excursion 0; level 0 for d = 3 (sphere to torus) and +1 for d = 2.
- An index-1 point in d = 3 that closes a neck of the complement: excursion 0, level +1 (one surface splits in two), never −1.
- A component touching ∂D: merging with an interior component gives −1; splitting at k = 1 gives 0 or +1.

A merging or splitting cannot change the count by more than one, because each side has at most two local pieces (see W4).

*Lemma 2.1.* All three parts checked, including quasi-components, the case T_− = ∅, and the injectivity of Ψ (images of the first kind
miss P; the image of C_−⁰ meets P). Boundary components need no separate treatment, since P ⊂ D° and the two sets agree off int P.

*Lemma 2.2.* |∇g_s − H(x−p)| ≤ (1 + C_χ)ω(2r)|x−p| recomputed; it uses |x−p| ≤ 2r and |e| ≤ ½ω(2r)|x−p|². So p is the only critical
point of g_s in B(p, 2r). On P∖P′, |∇_z g̃| ≥ ε/2 and |∇_z ρ| ≤ √2 L_φ/ε, so θ_1 < ε²/(4L_φ) suffices. In D∖P the values move by at most
sθ ≤ θ_0, so none reaches v. No other stratified critical point enters the window.

*Lemma 2.3.* Slices and connectedness recomputed for every k. The dimension counts d−k−1 ≥ 1 and k ≥ 2 are used exactly where needed.

### 2.2 No ties, genericity, two-point non-degeneracy (Lemmas 2.5–2.7, Prop 2.8)

- Lemma 2.5 uses only q, ∂_jq ∈ L² and q̂ ≠ 0 on a set of positive measure, so β > d/2 is enough. The Fourier factor
  e^{−iξ·x}(c_0 − ic·ξ) is right, and e^{is|w|²} cannot equal a rational function of s.
- Lemma 2.6: Y has dimension m + m′ + 1 on a parameter set of dimension m + m′, C¹ paths, full row rank. Correct.
- Lemma 2.7: [WN, Cor 6.3] allows χ ≡ 0 and gives finiteness, s ∈ I°, and strong non-degeneracy. The parameter s = ℓ − value is right.
- Prop 2.8: the telescoping and the one-sided constancy intervals are right. Values on the boundary, vertices included, are excluded
  from the window by "no ties". For d ≥ 2 the indices 0 and d−1 differ, so nothing is counted twice.

### 2.3 Kac–Rice and the boundary term (§3), the conditional Hessian (§4)

- [AW09, Theorems 6.2 and 6.4] are quoted correctly (checked in the text posted by the authors). For Z = ∇F, W a point and
  Y^t = (F(t), ∇²F(t)) all hypotheses hold. The set {(s, H) : s ∈ I, det H ≠ 0, ind H = k} is open, so continuous weights increase to its
  indicator, and monotone convergence applies on both sides. [AD22, Appendix A] does the same.
- Lemma 3.1: Cov(F, ∂_i∂_jF) = −Λ_{ij}, odd orders vanish because |q̂| is even. Correct.
- **Lemma 3.3, factor δ.** With ψ ≡ −δ in [WN, Lemma 7.2] the weight is |k_*| = δ and the events (θ, x) correspond one to one to
  boundary critical points with value ℓ + θδ. So E B ≤ C(1+|ℓ|+2δ)^{d−1}R^{d−1}δ. The bound is proportional to δ, vertices included.
- §4: H_u = −(u/σ²)Λ + Z with Z independent of (F(0), ∇F(0)); E e^{|G|²/4} = 2^{d²/2}; the exponents 1/(16τ²) and 1/(8τ²) in Lemma 4.1 are
  right. No isotropy is used.

### 2.4 The new range 2 ≤ α < d (Lemma 5.5, Theorem 5.4)

The audit of item (9) covered α < 2 only, so I re-proved each input and noted where α enters.

| Input from item (9) | Use of α | Valid for α < d? |
|---|---|---|
| Lemmas 4.1–4.2 (ν_⋆ exists, E N_⋆ < ∞) | none | yes |
| Prop 2.2, Cor 2.3 (Cameron–Martin bound), cost √(e−1) | none | yes |
| Prop 3.1, Lemmas 3.2–3.3 (sensitivity), constant C_1(d, λ_0, Λ_0) | none | yes |
| Prop 7.1, Claims A and B (Potter) | δ ∈ (0, d−α) | yes |
| Prop 7.1(i)–(iii), hence (LF2), (LF3) | \|w\|^{−α−δ} locally integrable | yes |
| Prop 8.1 (upper bound) | Karamata with exponent d−1−α > −1; R^{d−α}L(R) → ∞ | yes |
| Prop 7.2 (example) | β < d near w = 0, −e_1; 2β > d at ∞ | yes, d/2 < β < d |
| Prop 4.5 (mean-count bounds) and Tσ_T → ∞ | α < 2 | **not used** |

- *Derivatives of the shift.* ∂^γ(K∗ψ_T)(Tz) = T^{−|γ|−α}L(T)∫τ_T(z−w)(∂^γψ)(w)dw, which is ≤ C_γT^{−|γ|−α}L(T) by Claim B on
  |z−w| ≤ 1 + ρ_ψ. Dividing by σ_T and using T^{−α}L(T) ≤ (2/I)σ_T² gives |∂^γ(s m_T)| ≤ (2C_γ/I)σ_T T^{−|γ|}. This tends to 0 for every
  α ∈ (0, d). It replaces the bound 1/(Tσ_T) of item (9), which needs α < 2.
- *Sign of the shift.* s m_T(0) = −εδ_T and N(F + c; ℓ) = N(F; ℓ − c), so the level moves to ℓ + εδ_T: up for ℓ ≥ ℓ_0, down for the level
  count at ℓ ≤ −ℓ_0. Both are the directions in which Theorem 5.2(iii) applies.
- *Boundary error.* It enters twice. In (5.1) it is C_∂(2+|ℓ|)^{d−1}R^{d−1}δ_T, absorbed for R ≥ R_1(ℓ), where R_1 does not depend on δ. In (5.4)
  the faces contribute at most C(2R+2)^dσ_Tη. So the error is R^{d−1} times the shift, and no term of size R^{d−1} alone appears.
- *Order of constants.* λ_*, λ^* → M_* = 2 + λ^* → C_6(ℓ) → κ (from (LF3), with threshold c′λ_*2^d/(2C_6)) → R_0(ℓ). C_1 and C_6 do not depend
  on κ. Not circular. η ≤ 1 is secured before M_* is used.
- *Final constant.* (c′λ_*)²4^dIκ^{−α}/(16(e−1)) recomputed.
- *Upper bound.* [BMM25, Theorem 4] has no restriction on α; for a cube of side 2R the integral runs over Λ_{4R}.

### 2.5 Section 6

- Prop 6.1: with weights w_i/s², Jensen gives E‖Z‖_F^{2d} ≤ s^{2d}E g^{2d} = (2d−1)!!s^{2d}. On {ind H_u < d}, u ≤ ‖Z‖/μ, so
  |det H_u| ≤ (1+M/μ)^d‖Z‖^d. The condition ρ^{2d} > 2^{d+1}(1+M/μ)^d(2d−1)!! is right. The p_k are continuous.
- Isotropic case, k(0) = 1: Var Z_ii = 12k″ − 4k′², Var Z_ij = 4k″, s² = 4(d(d+2)k″ − dk′²), μ = M = 2|k′|. The formula follows.
- Theorem 6.2: (i) the pairs of strata {ball, sphere} give the same dimension count in graph charts, with σ_min(Dφ) ≥ 1. (ii) [LR, Lemma 8.6]
  with ψ ≡ 1 on I = [−δ, 0] again gives the factor δ. (iii) The sensitivity bound on D_R follows from [LR, Lemmas 8.1, 8.3, 8.5, 8.6] as
  described; on the sphere |k_*| = |u_1 − c| is the weight. The upper bound is correctly not claimed.

## 3. Numerics (evidence only; `code_audit_A/`)

- `jump_table_pl.py`: exact test on piecewise linear functions (Freudenthal triangulation, random trigonometric sums, box with boundary).
  d = 2: 14,274 interior critical points; d = 3: 25,025. Every jump lies in the table and every listed value occurs, e.g. for d = 3 level
  count: k = 3: +1; k = 2: −1 (2068), 0 (7527); k = 1: 0 (7585), +1 (1985); k = 0: −1. Boundary vertices: |jump| ≤ 1 in all 24,000 cases.
- `kac_rice_newton.py`: critical points of the smooth functions located by Newton's method; density by index and height against ∫_I p_k:
  largest deviation 1.36 (d = 2) and 1.43 (d = 3) standard errors. This confirms Lemma 3.2 with its normalisation.
- `density_check_fft.py`: inequality (a) for ν_ES. The Bargmann–Fock field is simulated exactly as a Gaussian field; components are counted by their
  highest point, so there is no boundary term; grid bias is extrapolated away. The excess of ν_ES(ℓ) − ν_ES(ℓ′) over ∫(p_d − p_{d−1}) is, with
  standard errors in units of the last digit,
  - d = 2: +0.00019(9), +0.00004(7), +0.00007(5), +0.00002(4) on [1, 1.5], [1.5, 2], [2, 2.5], [2.5, 3], where the integrals are 0.0074, 0.0137,
    0.0102, 0.0049;
  - d = 3: +0.00072(22), +0.00019(17), −0.00007(12) on [1.5, 2], [2, 2.5], [2.5, 3].

  So (a) is confirmed, and at high levels it is nearly an equality. (A first, smaller run with a trigonometric approximation of the field had one
  cell 3 standard errors low; this run, with nine times the area, does not reproduce it.)
- `mean_count_check.py`: counts in boxes (Theorem 5.1). At high levels the mean difference per unit volume is below the integral, and the deficit
  shrinks when the side doubles (d = 2, levels 2.5 to 3: 0.00116 at side 12.5, 0.00065 at side 25), as the boundary term allows.
- `code_A/` of the report was read; its output agrees with the numbers quoted in §6.3.

## 4. Issues

### 4.1 Fatal

None.

### 4.2 Must fix (credits and sheet text; the proofs are not affected)

**F1. [MM25] already has the lattice analogue at high levels.** Read in the source (arXiv:2501.14707v2):

- Lemma 4.2: "There exists ℓ_0 > 0 such that for all |ℓ| ≥ ℓ_0, μ′(ℓ) ≠ 0."
- After Theorem 1.4: "the case μ′(ℓ) ≠ 0 in Theorem 1.4 occurs at all sufficiently high levels".
- Their proof is the lattice form of (b): given f(0) = ℓ, the site 0 is a local maximum with probability tending to 1.

This does not cover fields on ℝ^d, so the novelty claim for ℝ^d stands, but the result must be credited. In the report (for the record):

- ledger row 13 (line 34): after "NEW AS FAR AS WE CAN TELL" add "for fields on ℝ^d; the lattice analogue at all sufficiently high levels is
  KNOWN ([MM25, Lemma 4.2, Theorem 1.4])";
- line 790: delete "and of [MM25] (relied on the sheet's description of [MM25])";
- lines 816–817: replace "at levels with μ′(ℓ) ≠ 0." by "at levels with μ′(ℓ) ≠ 0, which by [MM25, Lemma 4.2] include all sufficiently large
  |ℓ|; this is the lattice analogue of Theorem 5.4."

**F2. Isotropic formula (report line 872).** It needs k(0) = 1, as §6.1 of the report says. Without it the formula is false: for
K = 4e^{−|x|²/2} in d = 2 it gives ℓ_* = 0, while Proposition 6.1 gives ℓ_* = 2 · 7.67 = 15.3.

**F3. "Proof in brief" (report lines 893–894).** The display subtracts all of p_0, …, p_{d−1}. For excursion sets (a) subtracts only p_{d−1}, and for
level sets only p_{d−1} and p_0. So the display is weaker than (a), except for level sets in d = 2, and "which gives (a)" is wrong. The display
must carry P_ES = p_d − p_{d−1} and P_LS = p_d − p_{d−1} − p_0, as in Theorem 5.1. The crude form is enough for (b) and (c) only.

**F4. "What remains" (report line 927).** For excursion sets only ℓ > ℓ_* is proved. "Open: α ≥ 2 at levels |ℓ| ≤ ℓ_*" has the same defect.

**F5. References that do not exist in the sheet (report lines 855, 874, 898–899).** Item (9) of the sheet has no label (RV), no symbol m_T and no
"sandwich". And "q as in (8)" includes the hypothesis on q̃; the sheet's own item (9) had to exclude it explicitly.

**F6. Balls at the levels ℓ_* (report lines 690–691 and 876–877).** In Prop 6.1 replace "Hence all conclusions of Theorems 5.2–5.4 hold with ℓ_0
replaced by any ℓ > ℓ_*, with c_ℓ := min_{[ℓ, ℓ+1]}(p_d − Σ_{k<d}p_k) > 0" by

> Hence all conclusions of Theorems 5.2–5.4 and of Theorem 6.2(ii)–(iii) hold with ℓ_0 replaced by any ℓ > ℓ_*, with
> c_ℓ := min_{[ℓ, ℓ+1]}(p_d − Σ_{k<d}p_k) > 0

The proof is the same. Theorem 6.2(i) holds at every level, and with the positivity of p_d − Σ_{k<d}p_k on [ℓ, ℓ+1] it gives, for 0 < δ ≤ 1,
E N^∘_⋆(R; ℓ) − E N^∘_⋆(R; ℓ+δ) ≥ |B_R|c_ℓδ − C(2+|ℓ|)^{d−1}R^{d−1}δ ≥ ½|B_R|c_ℓδ for R ≥ R_1(ℓ). The proof of Theorem 6.2(iii) uses the levels only
through this inequality.

### 4.3 Wording (optional)

- **W1** (line 231). "(θ ≤ ε²/8)" does not justify θL_φ/ε ≤ ε/8, since L_φ ≥ 4. Write "(θL_φ ≤ ε²/8)"; this holds because θ ≤ θ_1.
- **W2** (lines 771–772). "can only hold above the largest zero of He_d" is not what the argument shows: He_4 > 0 on |u| < 0.74. Write "can only hold
  where He_d > 0; so it cannot hold on a half-line (ℓ, ∞) with ℓ below the largest zero of He_d". The ledger (row 14) states it correctly.
- **W3** (Lemma 2.6). For two vertices the parameter set is a point; there the claim is that F(v) − F(v′) is a non-degenerate Gaussian variable
  (Lemma 2.5).
- **W4** (Lemma 2.4). |J_⋆| ≤ 1 at interior points follows from Lemma 2.1 alone, so [BMM25, Lemma 2] is not needed there. This is worth adding, because
  the printed proof of that lemma has sign slips at interior points (it says that at index 0 the excursion set goes from empty to a ball). Proof, to
  add after line 301:

  > Alternatively: let n_± be the number of components of Y_± that meet P and not ∂D. By Lemma 2.1(i), N_+ − N_− = n_+ − n_−. In the remaining
  > cases T_± is non-empty and has at most two components (Lemma 2.3 and the slice description), so n_± ≤ 2. If n_+ = 2, no component of
  > Y_+ that meets P meets ∂D. Suppose n_− = 0. Then a component C of Y_− that meets P contains some y ∈ ∂D. The component of Y_+
  > through y meets ∂D, so it misses P, so by Lemma 2.1(i) it is a component of Y_−; it contains y, so it is C, which meets P. This is a
  > contradiction. So n_+ = 2 implies n_− ≥ 1, and conversely; hence |J_⋆| ≤ 1.

  At boundary points [LR, Lemma 8.2(a)] has a self-contained proof that works verbatim for boxes (as noted there). With both remarks, (a), (b) and
  the lower bounds in (c) use [BMM25] only through its Lemma 12.

- **W5.** "Nodal density" for a level u ≠ 0 should be "density of level-set components". The sheet writes χ, not λ, for the parameter of
  [BMM18], and B(R), not B(0, R). The letter μ is already used for the cluster density of [MM25].
- **W6** (credit). [BMM25, Remark 5, "General lower bounds"] gives a lower bound that would imply the order R^{2d−α} in every dimension, conditionally on a
  differentiability property. One sentence is added in §7.
- **W7** (bibliography, existing entries). [BMM20] can be completed and [HLR24] has appeared; see change 9 in §7.

## 5. Literature

### 5.1 Claims checked at the source

- [BMM18] (arXiv v2, published version compared): Theorem 1.9 under Conditions 1.1 gives both identities; Remark 1.11 is quoted correctly;
  Corollary 1.19 (threshold √2/λ) is stated for the isotropic parameter λ, and its proof starts from exactly the planar form of (a). For d = 2 every field
  with (H′) satisfies Conditions 1.1 after normalising the variance (Lemma 2.5, and ∇²F(0) is non-degenerate because |q̂|²dξ is absolutely
  continuous). So (a) is known for d = 2, as the report says.
- [BMM20]: Propositions 2.20–2.22 and (5.14) as described (1.03 for the Bargmann–Fock field).
- [BMM22, Theorem 2.7]: planar, spectral hypotheses, one-sided Dini condition. As described.
- [BMM25] (v2): Assumption 1, Lemmas 2 and 12, Theorem 4, Corollary 2(1). As quoted.
- [Gay22]: Theorem 1.11 and Remark 1.12(4) as quoted. Its hypotheses include a C^8 covariance. It gives ν(ℓ) up to a relative error O(e^{−cℓ²}), hence
  increments only for δ ≫ e^{−cℓ²}, and no Dini derivative.
- [McA26, §1.1]: states c_1R^{2d−α} ≤ Var ≤ c_2R^{2d−α} for α ∈ (0, d), "while the lower bound requires some condition which should hold for generic ℓ",
  citing [BMM22, BMM25]. As described.
- [AD22, Appendix A]: same passage to indicators, through [AW09, Theorem 6.4].

### 5.2 Is (a), (b) or (c) for d ≥ 3 already in print?

Not found for fields on ℝ^d. Closest:

- [MM25, Lemma 4.2 and Theorem 1.4]: lattice, all high levels (F1).
- McAuley's thesis (Oxford, 2020), Remark 2.1.8: the planar identities "could be generalised to higher dimensions", not pursued.
- McAuley's lecture slides of March and June 2026: for regularly varying covariance only the lattice theorem is listed; "Chaos expansion for smooth
  fields?" is listed as an open question.
- Beliaev–Hegde, arXiv:2602.20434 (Poisson limit of high local maxima): no statement on component densities.
- Marinucci–Stecconi, arXiv:2409.20129, and Gayet: asymptotics at high levels, no increments.

Searches (21 December 2026): six web searches; author listings of McAuley and Muirhead and eight topic queries on arXiv; the citing works of [BMM18],
[BMM20], [BMM22], [BMM24], [BMM25] and [Gay22] in an open citation index, screened by title. Not searched: MathSciNet, zbMATH.

**Verdict:** (a), (b), (c) for d ≥ 3 and (c) for 2 ≤ α < d: NEW AS FAR AS WE CAN TELL for fields on ℝ^d; expected ([BMM18, Remark 1.11],
[BMM22, §2.3], [McA26, §1.1]); the lattice analogue is known [MM25].

### 5.3 New bibliography entries

| Entry | Confirmed at | Result |
|---|---|---|
| [AW09] Azaïs, Wschebor, Wiley | DOI registry, 10.1002/9780470434642 | correct (print 2009; online July 2008) |
| [Gay22] Gayet, J. Reine Angew. Math. 790 (2022) 149–195 | DOI registry, 10.1515/crelle-2022-0027; arXiv:2104.05276 | correct |
| [AD22] Azaïs, Delmas, Stochastic Process. Appl. 150 (2022) 411–445 | DOI registry, 10.1016/j.spa.2022.04.013; arXiv:1911.02300 | correct |
| [CS18] Cheng, Schwartzman, Bernoulli 24 (2018), no. 4B, 3422–3446 | DOI registry, 10.3150/17-BEJ964; arXiv:1511.06835 | correct |
| [KMI26] Kuriki, Matsubara, Iso, arXiv:2607.23903 | arXiv (27 July 2026) | correct; gives the index densities with height in every dimension |

## 6. Decisions for the coordinator

1. Item number: §7 uses (10), as planned.
2. After the blind reconstruction, add one sentence on it at the end of "Proof in brief of (10)".
3. The explicit ℓ_* is kept, so that "explicit levels" is literally true; no new computation is involved. If a shorter item is preferred, the sentence
   with the isotropic formula can go.
4. Changes 2, 3 and 9 in §7 are optional.
5. The constructor's file need not be revised: F1–F6 and W1–W4 can be recorded in `AUDIT.md`. The literature paragraph of `AUDIT.md` needs the
   same credit as F1.

## 7. Sheet corrections (exact LaTeX, against `problem.tex` md5 622e9a91…, 490 lines)

Use this instead of §9 of the report. The nine changes below, applied to a copy in /tmp, compile without errors, undefined references or overfull
lines (16 pages). The same changes are in `code_audit_A/n225_item10.patch` (unified diff; from the repository root:
`patch -p1 < targets/highlevel-variance-order/code_audit_A/n225_item10.patch`).

### Change 1 (line 45, header; inside the line)

Replace

```latex
If the covariance is regularly varying with index $\alpha\in(0,2)$, the variance is at least $cR^{2d-\alpha}L(R)$, its exact order under mild extra conditions, on sets of levels of positive measure in every half-line, in every dimension (expected;
```

by

```latex
If the covariance is regularly varying with index $\alpha\in(0,d)$, the variance is at least $cR^{2d-\alpha}L(R)$, its exact order under mild extra conditions, at every sufficiently high level (large $|\ell|$ for level sets, large $\ell$ for excursion sets) and, if $\alpha<2$, on sets of levels of positive measure in every half-line, in every dimension (expected;
```

### Change 2 (line 83, "Previous results"; inside the line; optional, supports F1)

Replace

```latex
at non-critical levels with $\mu'(\ell)\ne0$ (smaller orders occur where $\mu'(\ell)=0$)
```

by

```latex
at non-critical levels with $\mu'(\ell)\ne0$, which include all sufficiently large $|\ell|$ \cite[Lemma~4.2]{MM25} (smaller orders occur where $\mu'(\ell)=0$)
```

### Change 3 (lines 432–433, credit for (9); optional)

Replace

```latex
These results include $\alpha\ge2$ ($d\ge4$), which
(9) does not reach.
```

by

```latex
These results include $\alpha\ge2$ ($d\ge4$), which
(9) does not reach (for fields on $\R^d$ at high levels, (10) does).
```

### Change 4 (lines 441–442, "Not covered")

Replace

```latex
\item Not covered: $\alpha\ge2$; levels at which no one-sided Dini derivative of $\nu_\star$ has the required sign (presumably including
the nodal level of $N_{\mathrm{LS}}$); explicit levels in $d\ge3$; balls.
```

by

```latex
\item Not covered by (9): $\alpha\ge2$; levels at which no one-sided Dini derivative of $\nu_\star$ has the required sign (presumably
including the nodal level of $N_{\mathrm{LS}}$); explicit levels in $d\ge3$; balls. At high levels (10) covers $2\le\alpha<d$, explicit levels
and, for the lower bound, balls.
```

### Change 5 (new item (10): insert after line 444, i.e. before `\noindent\emph{What remains.}` on line 445)

```latex
\begin{quote}
\textbf{Partial result (Q2, white-noise fields in every dimension): Morse inequalities for the mean number of components, and variance of order $R^{2d-\alpha}$ at every high level for all $0<\alpha<d$.}

Let $d\ge2$ and $F=q*W$ with $q$ as in (9): $q\in C^3$ is real, $q\not\equiv0$, and $|\partial^\gamma q(x)|\le A(1+|x|)^{-\beta}$ for all $x$
and all $|\gamma|\le3$, for some $A<\infty$ and $\beta>d/2$. Isotropy is not assumed, and (a) and (b) need no further hypothesis on the
covariance $K$. Write $N_\star(R;\ell)$ for the count $N_\star(R)$ of (3) at the level $\ell$, and $\nu_\star(\ell)$ for its mean density as in
(9) (the limit exists for every such $q$). Put $\sigma^2=K(0)$, $\Lambda=\operatorname{Cov}\nabla F(0)$ and
$Z=\nabla^2F(0)+\sigma^{-2}F(0)\Lambda$. The Gaussian matrix $Z$ is independent of $(F(0),\nabla F(0))$, so that, given $F(0)=u$ and
$\nabla F(0)=0$, the Hessian $\nabla^2F(0)$ has the law of $H_u:=-u\sigma^{-2}\Lambda+Z$. For $0\le k\le d$ let
\[
p_k(u)=\frac{\phi_\sigma(u)}{(2\pi)^{d/2}(\det\Lambda)^{1/2}}\,\mathbb E\bigl[|\det H_u|\,\mathbf 1\{\operatorname{ind}H_u=k\}\bigr],
\]
where $\operatorname{ind}$ is the number of negative eigenvalues and $\phi_\sigma$ is the density of $N(0,\sigma^2)$. By the Kac--Rice formula,
$p_k$ is the mean density, per unit volume and in the height $u$, of the critical points of $F$ of index $k$.
\begin{itemize}
\item[(10)] \emph{Morse inequalities and high levels.}
(a) For all $\ell\in\R$ and $\delta>0$,
\[
\begin{aligned}
\nu_{\mathrm{ES}}(\ell)-\nu_{\mathrm{ES}}(\ell+\delta)&\ge\int_\ell^{\ell+\delta}(p_d-p_{d-1})\,du,\\
\nu_{\mathrm{LS}}(\ell)-\nu_{\mathrm{LS}}(\ell+\delta)&\ge\int_\ell^{\ell+\delta}(p_d-p_{d-1}-p_0)\,du.
\end{aligned}
\]
(b) There are $c,C,u_0>0$ with $p_d(u)\ge cu^d\phi_\sigma(u)$ and $p_0(u)+\dots+p_{d-1}(u)\le Ce^{-cu^2}p_d(u)$ for $u\ge u_0$. Let
$\lambda_{\min}\le\lambda_{\max}$ be the extreme eigenvalues of $\Lambda$, let $s^2=\mathbb E\|Z\|_F^2$ (Frobenius norm), and put
\[
\ell_*=\frac{s\,\sigma^2}{\lambda_{\min}}\,\max\Bigl(2\sqrt2,\ \bigl(2^{d+1}(1+\lambda_{\max}/\lambda_{\min})^d\,(2d-1)!!\bigr)^{1/(2d)}\Bigr).
\]
Then $p_d>p_0+\dots+p_{d-1}$ on $(\ell_*,\infty)$. Consequently, for every $\ell>\ell_*$ there is $c_\ell>0$ with
$\nu_\star(\ell+\delta)-\nu_\star(\ell)\le-c_\ell\delta$ for $0<\delta\le1$ and both $\star$; in particular $D^+\nu_\star(\ell)<0$ for
$\ell>\ell_*$ and, since $\nu_{\mathrm{LS}}$ is even, $D_-\nu_{\mathrm{LS}}(\ell)>0$ for $\ell<-\ell_*$.

(c) Assume that $K(x)=|x|^{-\alpha}L(|x|)\bigl(\Theta(x/|x|)+o(1)\bigr)$ as $|x|\to\infty$, with $L$ and $\Theta$ as in (9) and
$0<\alpha<d$. For $N_{\mathrm{ES}}$ at every level $\ell>\ell_*$, and for $N_{\mathrm{LS}}$ at every level with $|\ell|>\ell_*$, there are $c>0$
and $R_0<\infty$ such that $\operatorname{Var}N_\star(R;\ell)\ge cR^{2d-\alpha}L(R)$ for all $R\ge R_0$. The same lower bound holds for the
numbers of components contained in the open ball $B(R)$. If moreover $q\in C^4$ with the same decay for $|\gamma|\le4$, and the support of
$|\hat q(\xi)|^2d\xi$ contains a non-empty open set, then for the cube $\operatorname{Var}N_\star(R;\ell)\asymp R^{2d-\alpha}L(R)$ at these levels.
\end{itemize}
By $F\mapsto-F$, the statements about $N_{\mathrm{ES}}$ at the levels $\ell>\ell_*$ hold for the number of components of $\{F\le\ell\}$ at the
levels $\ell<-\ell_*$. If $K(x)=k(|x|^2)$ with $k(0)=1$, then
$\ell_*=2\,(2\,(2d-1)!!)^{1/(2d)}\sqrt{d(d+2)k''(0)-d\,k'(0)^2}\,/\,|k'(0)|$. For $q=(1+|x|^2)^{-\beta/2}$ with $d/2<\beta<d$ all the
hypotheses hold with $\alpha=2\beta-d$ and $L\equiv1$, so $\operatorname{Var}N_\star(R;\ell)\asymp R^{3d-2\beta}$ at these levels; for $d\ge3$
and $\beta\ge d/2+1$ this is outside the range of (9).
\end{quote}

\noindent\emph{Proof in brief of (10).}
\begin{itemize}
\item \emph{Jumps.} For a generic $C^2$ function the count in a closed box, as a function of the level, changes only at the values of
stratified critical points. Let the level decrease through the value of an interior critical point of index $k$, the only stratified critical
point with that value. Then $N_{\mathrm{ES}}$ changes by $+1$ if $k=d$, by $0$ or $-1$ if $k=d-1$, and not at all if $k\le d-2$, while
$N_{\mathrm{LS}}$ changes by $+1$ if $k=d$, by $-1$ if $k=0$, by at least $-1$ if $k=d-1$, and by at least $0$ if $1\le k\le d-2$. To see
this, make the function exactly quadratic near the critical point, replace the change of level by a local bump (both by the Morse continuity
lemma of \cite{BMM25}), describe the two local pieces, and glue them to the rest. A stratified critical point on the boundary changes either
count by at most $1$, by the jump lemma of (3). Almost surely no two stratified critical points of $F$ in the box have the same value, by
Bulinskaya's lemma applied to pairs of points.
\item \emph{Mean counts.} By the Kac--Rice formula with marks \cite[Theorems~6.2 and~6.4]{AW09}, and since $\nabla F(0)$ is independent of
$(F(0),\nabla^2F(0))$, the expected number of critical points of index $k$ in $(-R,R)^d$ with value in an interval $I$ is $(2R)^d\int_Ip_k$.
The expected number of stratified critical points on the boundary of the cube with value in $(\ell,\ell+\delta)$ is at most
$C(1+|\ell|+\delta)^{d-1}R^{d-1}\delta$ for $R\ge1$; the factor $\delta$ is essential for (c). With $P_{\mathrm{ES}}:=p_d-p_{d-1}$ and
$P_{\mathrm{LS}}:=p_d-p_{d-1}-p_0$ this gives
\[
\mathbb EN_\star(R;\ell)-\mathbb EN_\star(R;\ell+\delta)\ge(2R)^d\int_\ell^{\ell+\delta}P_\star\,du-C(1+|\ell|+\delta)^{d-1}R^{d-1}\delta,
\]
and (a) follows on dividing by $(2R)^d$ and letting $R\to\infty$. Both $P_\star$ are at least $p_d-p_0-\dots-p_{d-1}$.
\item \emph{High levels.} If $\|Z\|<u\lambda_{\min}/(2\sigma^2)$, then $H_u$ is negative definite and
$|\det H_u|\ge(u\lambda_{\min}/(2\sigma^2))^d$; if $\operatorname{ind}H_u<d$, then $\|Z\|\ge u\lambda_{\min}/\sigma^2$. Gaussian moment bounds
for $Z$ give (b).
\item \emph{Variance.} The proof of (9) is used with two changes. First, the mean counts at the two levels are compared at finite $R$ by the
last display, whose error is proportional to the level shift, and not through $\nu_\star$ and the mean-count bounds of (9), whose error
$R^{d-1}$ needs $\alpha<2$. Second, regular variation bounds the first and second derivatives of the shift $q*\varphi$ by $C\sigma_T/T$ on
$\{|x|\le T\}$ for every $\alpha<d$. The other steps of (9), including the upper bound and the example, use only $\alpha<d$. For the ball,
the stratified Morse lemmas are those of (8).
\end{itemize}

\noindent\emph{Novelty and credit for (10).}
\begin{itemize}
\item For fields on $\R^d$ with $d\ge3$, (a), (b) and (c) are new as far as we can tell, and so is a proof of any lower bound of order
$R^{2d-\alpha}$ with $2\le\alpha<d$. The authors of \cite{BMM18} expect their planar identities to extend to higher dimensions
\cite[Remark~1.11]{BMM18}; (a) is a one-sided form of such an extension, which avoids classifying the critical points of index $1$ and $d-1$.
For fields with $C^8$ covariance, \cite[Theorem~1.11]{Gay22} gives $\nu_{\mathrm{LS}}(u)$ as $u\to\infty$ up to a relative error
$O(e^{-cu^2})$, in every dimension, and his Remark~1.12 the same for $\nu_{\mathrm{ES}}$; this does not control one-sided derivatives.
\cite[\S1.1]{McA26} states the two-sided variance bound for all $0<\alpha<d$ (see the credit for (9)), the lower one under ``some condition
which should hold for generic $\ell$''. \cite[Remark~5]{BMM25} gives a general lower bound that would imply this order, conditionally on a
differentiability property of their interpolation formula.
\item The lattice analogue is known. For the Gaussian free field on $\mathbb Z^d$, $d\ge3$, \cite[Lemma~4.2]{MM25} proves $\mu'(\ell)\ne0$ for
all sufficiently large $|\ell|$, so that at all these levels \cite[Theorem~1.4]{MM25} gives
$\operatorname{Var}N_R(\ell)\sim\beta_{d,1}\mu'(\ell)^2R^{d+2}$ (notation as in the credit for (9)); this includes $\alpha=d-2\ge2$. The
reason is the same as in (b): given that the field has a high value at a site, the site is a local maximum with probability close to $1$.
\item In the plane, (a) follows from the identities of \cite[Theorem~1.9]{BMM18}, and \cite[Corollary~1.19]{BMM18} is proved in this way: for
isotropic fields both mean densities are strictly decreasing at the levels $\ell>\sqrt2/\chi$ (with $\chi$ and the unit of level as in the
credit for (8)). This threshold is much better than $\ell_*$: for the Bargmann--Fock field it is $\sqrt2$, lowered to $1.03$ in
\cite[Proposition~2.21]{BMM20}, while $\ell_*\approx7.7$. So for planar isotropic fields (c) is (9), or \cite[Theorem~2.7]{BMM22}, combined
with \cite[Corollary~1.19]{BMM18}.
\item The strategy is that of \cite{BMM18,BMM22}: Morse theory and the Kac--Rice formula give the sign of the derivative of the mean density,
and a shift of the level by an almost constant Cameron--Martin vector gives the variance. For isotropic fields the densities $p_k$ are
explicit in every dimension \cite{CS18,AD22,KMI26}; we did not use this to improve $\ell_*$.
\end{itemize}
```

### Change 6 (lines 451–456, third bullet of "What remains"; fixes F4)

Replace

```latex
\item For long-range white-noise fields, the order of the variance. When the covariance is regularly varying with index $\alpha<2$, (9)
gives a lower bound of order $R^{2d-\alpha}L(R)$ on sets of levels of positive measure in every half-line, and this is the exact order under
the additional hypotheses of (9). Open: $\alpha\ge2$ (possible for $d\ge3$), where for fields on $\R^d$ only (8)
and the upper bounds of \cite{BMM25} are known, although for the lattice Gaussian free field ($\alpha=d-2$) the order
$R^{d+2}=R^{2d-\alpha}$ is proved in \cite{MM25}; the remaining levels, including the nodal level of the level-set count; and explicit levels
in $d\ge3$.
```

by

```latex
\item For long-range white-noise fields, the order of the variance. When the covariance is regularly varying with index $\alpha<d$, (10) gives a
lower bound of order $R^{2d-\alpha}L(R)$ for the level-set count at every level $|\ell|>\ell_*$ and for the excursion-set count at every level
$\ell>\ell_*$; for $\alpha<2$, (9) gives it on sets of levels of positive measure in every half-line. Under the additional hypotheses of (9) this
is the exact order. Open: the remaining levels, including the nodal level of the level-set count and the low levels of the excursion-set
count; there, for $\alpha\ge2$ (possible for $d\ge3$) and fields on $\R^d$, only (8) and the upper bounds of \cite{BMM25} are known, although for
the lattice Gaussian free field ($\alpha=d-2$) the order $R^{d+2}=R^{2d-\alpha}$ is proved in \cite{MM25} at every non-critical level with
$\mu'(\ell)\ne0$. Also open in $d\ge3$: a good threshold ($\ell_*$ is crude).
```

### Change 7 (lines 464–465, audit record)

Replace

```latex
item (9): \texttt{targets/longrange-variance-order/AUDIT.md} (hostile audits and
blind reconstructions, December 2026).
```

by

```latex
item (9): \texttt{targets/longrange-variance-order/AUDIT.md}; item (10):
\texttt{targets/highlevel-variance-order/AUDIT.md} (hostile audits and blind reconstructions, December 2026).
```

### Change 8 (bibliography: insert after line 488, before `\end{thebibliography}`)

```latex
\bibitem{AW09} J.-M.~Aza\"is, M.~Wschebor, \emph{Level Sets and Extrema of Random Processes and Fields}, John Wiley \& Sons, Hoboken, NJ, 2009. DOI~10.1002/9780470434642.
\bibitem{Gay22} D.~Gayet, \emph{Asymptotic topology of excursion and nodal sets of Gaussian random fields}, J.\ Reine Angew.\ Math.\ \textbf{790} (2022), 149--195. DOI~10.1515/crelle-2022-0027; arXiv:2104.05276.
\bibitem{CS18} D.~Cheng, A.~Schwartzman, \emph{Expected number and height distribution of critical points of smooth isotropic Gaussian random fields}, Bernoulli \textbf{24} (2018), no.~4B, 3422--3446. DOI~10.3150/17-BEJ964; arXiv:1511.06835.
\bibitem{AD22} J.-M.~Aza\"is, C.~Delmas, \emph{Mean number and correlation function of critical points of isotropic Gaussian fields and some results on GOE random matrices}, Stochastic Process.\ Appl.\ \textbf{150} (2022), 411--445. DOI~10.1016/j.spa.2022.04.013; arXiv:1911.02300.
\bibitem{KMI26} S.~Kuriki, T.~Matsubara, S.~Iso, \emph{Expected number density of critical points of smooth Gaussian random fields in arbitrary dimensions}, arXiv:2607.23903 (2026).
```

### Change 9 (lines 474 and 478, existing entries; optional; data from the DOI registry)

In line 474 replace

```latex
Electron.\ J.\ Probab.\ \textbf{25} (2020); arXiv:1905.09759.
```

by

```latex
Electron.\ J.\ Probab.\ \textbf{25} (2020), paper no.~93, 1--37. DOI~10.1214/20-EJP470; arXiv:1905.09759.
```

and in line 478 replace

```latex
Gaussian critical points}, arXiv:2411.11429.
```

by

```latex
Gaussian critical points}, Ann.\ Appl.\ Probab.\ \textbf{36} (2026), no.~5, 4430--4464. DOI~10.1214/26-AAP2333; arXiv:2411.11429.
```

