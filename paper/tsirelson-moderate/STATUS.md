Curated by Paata Ivanisvili

## Version 1.3 (21:22 PT, 22 December 2026): a paper is cited in place of a problem sheet; the paper stays FINAL

Section 1.3 and the note after Question 9.3 (the rate function at t = κr) cited the problem sheet N078. They now cite `paper/gef-linear-statistics` (final), Theorem 2, which has the complete proof. The entry [N078] is replaced by [Iva26b]. The text was prepared by the author of that paper (Section 6 of its `STATUS.md`); the theorem number was compared with its final version.
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.3".
Acknowledgments: standard acknowledgment sentence.
16 pages. `main.tex` md5 `37e0f3dfa44d8a3c697c730a03fdc84e`, `main.pdf` md5 `a149e3e524f413003827ded38a71d4ae`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `209adc47f77a192e6d3c2763738bcfcd`, `main.pdf` md5 `4ea27ebeadd226e74e1ea1e223c8cc65`; its record follows.

## Version 1.2 (04:17 PT, 22 December 2026): the rate function at t = κr; the paper stays FINAL

Section 1.3 called Problem 7.1 of the companion paper open; it now says that Problems 7.1 and 7.3 are both answered. New: a dated note after Question 9.3 (the rate function at speed r²) with the formula. The bibliography is unchanged ([N078] was already there).
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
16 pages. `main.tex` md5 `209adc47f77a192e6d3c2763738bcfcd`, `main.pdf` md5 `4ea27ebeadd226e74e1ea1e223c8cc65`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `994bba9535433371382395c82f38ffde`, `main.pdf` md5 `c84fd657bdbd07a2a9dd055de23ba6ed`; its record follows.

## Version 1.1 (00:21 PT, 22 December 2026): one status sentence; the paper stays FINAL

One sentence of Section 1.3 called Problem 7.3 of the companion paper `gef-deviations` open; it is answered on the problem sheet N078. Reference [N078] added.

No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
15 pages. `main.tex` md5 `994bba9535433371382395c82f38ffde`, `main.pdf` md5 `c84fd657bdbd07a2a9dd055de23ba6ed`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the audited text: `main.tex` md5 `94f51e1b4918b052832beadaa7f03975`, `main.pdf` md5 `c94f4001f50685b806638e0fef3f5413`; its record follows.

# Status — paper/tsirelson-moderate

- Target: tsirelson-moderate (P067-Q7; problem N077). The question is the sentence of Nazarov and Sodin, *Random complex zeroes and
  random nodal lines* (ICM 2010, arXiv:1003.4237), §1.4.4, page 9 of the arXiv version: "It is not clear whether the assumption
  t log²r/r → 0 can be replaced by a more natural one t/r → 0." §1.1 of the paper quotes it verbatim from
  `data/src/P067/ICM2010-final.tex`, lines 566–567, together with the preceding Theorem 1.4 (Tsirelson; lines 544–559). Only the
  citation label and the reference to the variance formula (`eq:var1`, line 217; (1.1) in both papers) are adapted. §1.1 also
  records Tsirelson's footnote in arXiv:1909.03238, §1, that the centred statistic n̄(r,h) is meant.
- Answer, with the scope of `targets/tsirelson-moderate/AUDIT.md` (coordinator's verdict, 2026-12-07 17:18 PT): **N077 SOLVED (YES).**
  - Theorem 1: |log E e^{λX_r} − (λ²/2)V_r| ≤ C|λ|^{1/8}(λ²/2)V_r for all r ≥ r₁ and 0 < |λ| ≤ λ₀, where X_r = 2πr² n̄(r,h) and
    V_r = Var X_r. There is no relation between λ and r, so Tsirelson's linear response formula holds without λ log²r → 0.
  - Theorem 2: log P{±r n̄(r,h) > tσ‖Δh‖₂} = (1 + o(1)) log Φ̄(t) for both tails and every t(r) > 0 with t/r → 0, with a uniform
    version (uniform over 0 < t ≤ κ_ε r).
  - Corollary 3: at t = κr, c_±(κ)/κ² → ½ and C_±(κ)/κ² → ½ as κ → 0 in standardized units, that is, the constants are
    ~ 8πκ²/(ζ(3)‖Δh‖₂²) for the events {±r n̄(r,h) > κr}. This answers Problems 7.2 and 7.4 of the companion `paper/gef-deviations`,
    cited as "Curated by Paata Ivanisvili, *Large and huge deviations of smooth linear statistics of zeros of the Gaussian entire
    function*, preprint (2026)".
  - The constant C is very large and λ₀ small; the bound is informative only for λ astronomically close to 0. The abstract, §1.2 and
    Remark 8.1 say so: for h = (1 − |z|²)³₊/12 the written proof certifies 3% accuracy in Theorem 1 for |λ| ≤ 7·10⁻²⁵ (but not for
    |λ| ≥ 7.1·10⁻²⁵).
  - **Open** (Section 9): cumulant bounds and analyticity of Λ_r in a complex disc; the optimal error O(|λ|); the rate function for
    fixed κ (companion Problem 7.1); general splittable fields; other ensembles. Companion Problems 7.1 and 7.3 remain open (§1.3).
- Paper: `main.tex` / `main.pdf`, **15 pp.**, titled "Moderate deviations of smooth linear statistics of zeros of the Gaussian
  entire function in the full range t = o(r)". md5 (revision 1): `main.tex` 94f51e1b4918b052832beadaa7f03975, `main.pdf` c94f4001f50685b806638e0fef3f5413 (first draft: `main.tex` 95df8691764b3d7009eb172f78ea3391)
  - Author line "Curated by Paata Ivanisvili" (amsart, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`), with no affiliation,
    address or e-mail. PDF Author is "Curated by Paata Ivanisvili", with Creator and Producer empty (checked with pdfinfo).
    hyperref is loaded as `\usepackage[hidelinks,hypertexnames=false]{hyperref}`.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. Auxiliary files removed.
  - The only mention of companies or software agents is the required acknowledgment, the last line before the bibliography (grep
    over every file in this directory and over the PDF text).
- Written from `targets/tsirelson-moderate/`: `AUDIT.md`, `constructor_A.md` (all proofs), `audit_hostile.md` (verdict VALID,
  literature in §5, optional remarks in §6), `blind_reconstruction.md` (its T4′: decoupling with constant 1/16), and `code_audit/`.
  - The proofs follow the constructor. Numbering map, constructor → paper:
    - §0: Theorems 1, 2 and Corollary 3 → Theorems 1, 2 and Corollary 3 (Theorem 1 in quantitative form; item 1 below);
    - §1: (F1), (F2) → Lemma 2.1; (F3), (F4) → Lemma 2.2 and (2.2); (F5) → Lemma 2.3; (F6) → Lemma 2.4; (F10) → Lemma 2.5;
      (F8) → Lemma 2.6; (F7) → Lemma 2.7; (F9) → §6.2;
    - §2: Lemmas 1, 2, 3, 4 → Lemmas 3.1, 3.2, 3.3, 3.4; §3: Lemma 7 → Lemma 3.5;
    - §3: Lemma 5 → Proposition 4.1 (with the constant 1/16 of the blind reconstruction; item 2); Lemma 6 → Lemma 4.2;
    - §4: parameters → §5.1. The paper's (V1)–(V4) are the constructor's (V1), (V3), (V4), (V5); the constructor's (V2),
      2λG ≤ 1/16, served only its Lemma 5 and is not needed. §4.1 → §5.2, (E1)–(E5) and (5.5); §4.2 → §5.3 and (5.6);
      §4.3 and the rate remark → §5.4, including the paragraph "Uniformity in r";
    - §5 → §6.2; §6 → Lemma 6.1, Proposition 7.1 and the proof of Corollary 3 in §7;
    - §7, point 8 (cumulants, analyticity) → Question 9.1.
  - Optional remarks of `audit_hostile.md` §6: (1) superseded, since Proposition 4.1 uses the operator norm |K|/2 of the 2×2
    cross-covariance block; (2) Remark 8.2 (any δ = λ^α with 0 < α < ½; rate O(λ^{1/4} log^{3/2}(1/λ)) for α = ¼) and the scale
    reduction to G = 1 in Remark 8.1; (3) Remark 8.1 (effective but huge constants, recomputed for the paper's version);
    (4) the rates after (V1)–(V4) are stated as bounds for each condition; (5) concerns the constructor's file only.
  - Literature tags follow `audit_hostile.md` §5: Theorems 1, 2 and Corollary 3 are "new as far as we can tell". Gaussian
    interpolation is credited as classical (Kahane [Ka86]; Talagrand [Ta11, Lemma 1.3.1]) and its use for nodal sets ([RV19];
    [BG17] obtained a related quasi-independence estimate by a total-variation argument, not by interpolation); Jensen over a lattice cell, the Gaussian density bound and the Gershgorin bound are credited to the companion [Iva26].
- Not claimed: cumulant bounds or analyticity of Λ_r; asymptotics of the ratios P{±Z_r > t}/Φ̄(t) themselves (only of their
  logarithms); anything for general splittable fields or other ensembles.
- Omitted: the blind reconstruction's quantitative form of Theorem 1 (relative error C|λ|^{1/16} log^{3/2}(e/|λ|) for r ≥ r_*),
  which `AUDIT.md` lists as optional. Theorem 1 as stated, C|λ|^{1/8} for all r ≥ r₁, is stronger.
- Weakened: nothing.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the coordinator's conclusion in `AUDIT.md` (hostile audit and blind
reconstruction). "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Verbatim quote of [NS10, Thm 1.4] and of the question (p. 9 of arXiv:1003.4237); n̄ in place of n, as in [Ts19, §1]; t/r → 0 read as the full range of deviations of n̄ that tend to 0 | from the source |
| Thm 1 | \|Λ_r(λ) − (λ²/2)V_r\| ≤ C\|λ\|^{1/8}(λ²/2)V_r for r ≥ r₁, 0 < \|λ\| ≤ λ₀; E e^{λX_r} < ∞; (λ²r²)⁻¹Λ_r(λ) → s_h²/2 with no relation between λ and r | verified (constructor Thm 1 and rate remark; hostile; blind T1). BEYOND: the form C\|λ\|^{1/8} without the term r⁻¹log^{3/2}r (item 1) |
| Thm 2 | Gaussian moderate deviations for both tails whenever t/r → 0; uniform version | verified (constructor Thm 2; hostile; blind T2). The case t → ∞ is proved with Lemma 6.1 (item 4); uniform version: item 5 |
| Cor 3 | c_±(κ)/κ², C_±(κ)/κ² → ½; in companion units ~ 8πκ²/(ζ(3)‖Δh‖₂²) | verified (constructor Cor 3; hostile; blind T3) |
| §1.3 | Known results: [Ts19, (1.5), §1, §§4–5], [Ts18, Thm 1.5, Cor 1.6], [Ts16, §1] ("leaves a small gap"); companion Thm 1.1, Cor 1.4, Remark 3.8, Problems 7.1–7.4; novelty paragraph | statements checked in the source TeX (see References); novelty as in `audit_hostile.md` §5 (item 11) |
| Lemma 2.1 | One-point law, E u = −γ/2; X_r = ∫g_r(u + γ/2) dm, E\|X_r\| < ∞, E X_r = 0 | = [Iva26, Lemmas 2.1, 2.2] (constructor F1, F2) |
| Lemma 2.2 | Cov(u(z), u(w)) = k(z − w), 0 ≤ k ≤ (π²/24)e^{−\|y\|²}, ∫k = σ_X²; Cov(X_f, X_{f′}) formula, Var X_f ≤ M²m(A)σ_X²; V_r formula, V_r/r² → s_h² > 0 | verified (constructor F3, F4); [NS11, Lemma 2.2] checked in `data/src/P064/main.tex`, lines 509–518 |
| Lemma 2.3 | Gershgorin: eigenvalues in [1 − ε_ℓ, 1 + ε_ℓ], ε_ℓ ≤ 4.05e^{−ℓ²/2}, ε₃ ≤ 0.045 | = [Iva26, Lemma 3.4(a)] (constructor F5) |
| Lemma 2.4 | Density bound for Borel f_j ≥ 0; (ν₊/ν₋)^N ≤ e^{3xN} | verified (constructor F6, same generality); proof as in [Iva26, Lemma 3.2] |
| Lemma 2.5 | φ(x) = log Γ(1 + x) + γx ∈ [0, ζ(2)x²] for \|x\| ≤ ½ | = [Iva26, Lemma 2.4] (constructor F10) |
| Lemma 2.6 | Kolmogorov–Rozanov bound for circular pairs | cited [KR60], [Iva26, Lemma 4.3(c)] (constructor F8) |
| Lemma 2.7 | Gaussian interpolation, with a proof sketch | cited [Ka86], [Ta11, Lemma 1.3.1] (constructor F7) |
| Lemma 3.1 | One-site facts (a)–(e) | (a)–(d) verified (constructor Lemma 1). (e) is the blind reconstruction's bound, used only for integrability in Prop 4.1 (item 10) |
| Lemma 3.2 | Jensen over a lattice cell, general integrand | verified (constructor Lemma 2; = [Iva26, Lemma 3.1] with a general Ψ) |
| Lemma 3.3 | A-priori exponential moments (a), (b) | verified (constructor Lemma 3) |
| Lemma 3.4 | Var X_f ≤ M²m(A)σ_X²; Var R^ε_f ≤ (5π/2)M²m(A)ε²; E R^ε_f = −(c_ε/2)∫f | verified (constructor Lemma 4) |
| Lemma 3.5 | Cubic Taylor remainder with constant 4.3 | verified (constructor Lemma 7) |
| Prop 4.1 | Decoupling with constant 1/16, for all μ ∈ ℝ and ε > 0, no smallness hypotheses | blind T4′ (constant 1/16, no smallness); the constructor's Lemma 5 (constant 1/4 under \|μ\|M ≤ 1/16) is hostile-verified. BEYOND: the written proof (item 2) |
| Lemma 4.2 | Geometry of blocks (a)–(c) | verified (constructor Lemma 6) |
| §5.1–5.4 | Parameters; Regime I, (E1)–(E5) and (5.5); Regime II, (5.6); conclusion; uniformity in r | verified (constructor §4). BEYOND: the factor 4/s_h² (item 3); η₃ with 1/16 and (V2) dropped (item 2); η_II(λ) and the constant C (item 1) |
| Lemma 6.1 | Tilting lemma with explicit constants (τ ≤ 1/15, η ≤ τ²/16) | BEYOND (item 4); it abstracts the constructor's §6 computation |
| §6.2 | Proof of Theorem 2 (Curtiss, Pólya, Lemma 6.1); Gärtner–Ellis remark [DZ98, Thm 2.3.6] | statements verified (constructor §5); BEYOND: the route through Lemma 6.1 (item 4) and the uniform version (item 5) |
| Prop 7.1 | (1 − τ²/16)κ²/2 ≤ c_± ≤ C_± ≤ (½ + 3τ + 3τ²)κ² for 0 < κ ≤ κ₀(τ); rates ½ − C′κ^{1/8} ≤ c_±/κ² ≤ C_±/κ² ≤ ½ + C′κ^{1/16} | BEYOND (item 4) |
| Remark 8.1 | Scale reduction to G = 1; constants for h = (1 − \|z\|²)³₊/12 | BEYOND (items 6 and 7); numbers from `code/constants_budget.py` |
| Remark 8.2 | δ = λ^α for 0 < α < ½; rate O(λ^{1/4} log^{3/2}(1/λ)) for α = ¼ | `audit_hostile.md` §6, remark 2. BEYOND (item 8) |
| Remark 8.3 | What is used about F | descriptive |
| §9 | Questions 9.1–9.5 | open |
| App. A | Numerical evidence: constants, two-point decoupling test, simulation of X_r (Table 1) | numerical evidence only (item 9) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Theorem 1 in the form C|λ|^{1/8} uniformly in r ≥ r₁ = r₀′. The constructor's rate remark gives C_h(λ^{1/8} + r⁻¹log^{3/2}r). In
   Regime II (r < λ^{−1/2}) the paper bounds λrℓ′³ by λ^{1/2}(3 log(1/λ))^{3/2}, using λr < λ^{1/2} and log r < ½log(1/λ), instead
   of by r⁻¹(6 log r)^{3/2}. This gives η_II(λ) and the constant C = sup_{λ≤λ₀} max(η_I, η_II)/λ^{1/8} of §5.4.
2. Proposition 4.1 with constant 1/16 and no smallness hypotheses. The statement is the blind reconstruction's T4′, which was
   checked once (blind) and not by the hostile audit. The written proof is the paper's own: integrability of e^{cΣ|Y_k|} for every
   c > 0 by Jensen's inequality and Lemma 3.1(e); uniform integrability of the Riemann sums; interpolation in real coordinates with
   the 2×2 cross block B_pq = ½(Re K, −Im K; Im K, Re K) of norm |K|/2; the limit. Consequences: η₃ = πG²C₁λ¹⁰/(Lw), which is
   4 times smaller than with the constant 1/4 and changes nothing else, and the constructor's condition (V2) is not needed.
3. The factor 4/s_h² in (5.5), where the constructor writes 8/s_h². In the paper the upper and the lower bound each carry
   λ²r²(η₁ + … + η₆) once, and (λ²/2)V_r ≥ (λ²/4)s_h²r² by (2.2).
4. Lemma 6.1, a tilting lemma with explicit constants: for 0 < τ ≤ 1/15 and 0 ≤ η ≤ τ²/16 the two tilted probabilities have
   exponents at most −0.4τ² and −1.4τ² (times a_n x²), and the lower bound is −(½ + 3τ + 3τ²)x². It abstracts the constructor's
   §6 computation and replaces the Gärtner–Ellis step in the proof of Theorem 2; Gärtner–Ellis is kept as a remark.
   Proposition 7.1, with κ₀(τ) = s_h min{λ₀, (τ²/(16C))⁸}/(1 + 2τ), and the rates ½ − C′κ^{1/8} ≤ c_±(κ)/κ² ≤ C_±(κ)/κ² ≤
   ½ + C′κ^{1/16}, obtained with τ = 4C^{1/2}(2κ/s_h)^{1/16}.
5. The uniform version of Theorem 2. It is also in the constructor's §5 ("Uniform form"), but it is not part of the verdict in
   `AUDIT.md`.
6. Remark 8.1, scale reduction: Theorem 1 for h follows from Theorem 1 for h/G, with λ₀(h) = λ₀(h/G)/G, C(h) = G^{1/8}C(h/G) and
   r₁(h) = r₁(h/G), so that c₄ becomes an absolute constant and c₅ depends only on R₀ (suggested in `audit_hostile.md` §6,
   remark 2).
7. Remark 8.1, numbers for h = (1 − |z|²)³₊/12: λ₀ = 5.6·10⁻⁵, r₀′ = 38, η_I(10⁻²⁰) ≈ 0.88, η_I(10⁻²⁵) ≈ 0.015,
   η_II(10⁻²⁵) ≈ 1.3·10⁻⁴, C ≈ 3.9·10⁶, and 3% accuracy for |λ| ≤ 7·10⁻²⁵ and all r ≥ 38 (revision 1; the earlier 5.6·10⁻²⁵ was a grid point). They are recomputed with the paper's
   constants (1/16, 4/s_h², the uniform form of item 1). The hostile audit's "λ ≤ 10⁻²⁵ and r ≥ 10¹⁰" refers to the constructor's
   r-dependent rate.
8. Remark 8.2: δ = λ^α works for every 0 < α < ½, and α = ¼ gives the rate O(λ^{1/4} log^{3/2}(1/λ)). This is the hostile
   auditor's optional remark; it was not checked separately.
9. Appendix A: the paper's own runs (not those of `code_audit/`); evidence only.
10. Minor additions: Lemma 3.1(e) (from the blind reconstruction; used only in item 2); Lemma 2.2(b) for two functions f, f′.
11. §1.3: the novelty statements ("as far as we can tell") and the credits for the tools, as summarized from `audit_hostile.md` §5.

## References
Nineteen items.
- Checked against sources (arXiv TeX kept in /tmp, not in the repository; the ICM and IMRN TeX are in `data/src/`):
  - [NS10] (`data/src/P067/ICM2010-final.tex`): the quoted passage (lines 544–559 and 566–567); the variance (1.1) (`eq:var1`,
    line 217, first equation of §1, equations numbered within sections).
  - [NS11] (`data/src/P064/main.tex`): Lemma 2.2 (`lemma_covar`, lines 509–518; Lemma 2.1 = `lem_expansion` precedes it in §2,
    shared counter numbered within sections), with c₀ = E log|ζ| = −γ/2.
  - [Ts19] (arXiv:1909.03238, `sect1.tex`, `sect5.tex`): (1.5) with the condition λ log²r → 0; the field X_z = log|F(z)| − ½|z|² +
    ½γ, splittable by Theorem 5.25 in §5 (sufficient conditions in §4); the footnote that n(r,h) − E n(r,h) is meant in
    [NS10, Th. 1.4]; asymptotic normality; "Detailed … proofs are available now".
  - [Ts18] (arXiv:1810.05673, `sect1.tex`): Theorem 1.5 (linear response under λ log^d r → 0) and Corollary 1.6 (moderate
    deviations under (c log^d r)²/r^d → 0).
  - [Ts16] (arXiv:1612.08396, `sect1.tex`, line 106): "leaves a small gap between Corollary [3] and large deviations", for fields
    on ℝ.
  - [Iva26] (`paper/gef-deviations/main.tex`): Lemmas 2.1, 2.2, 2.4, 3.1, 3.2, 3.4(a), 4.3(c), Theorem 1.1(b),(c), Corollary 1.4,
    Remark 3.8 and Problems 7.1–7.4 (numbers read from a scratch compilation in /tmp; Problem 7.2 "Small κ", Problem 7.3
    "Macroscopic and larger deviations", Problem 7.4 "The intermediate range").
  - [Ta11, Lemma 1.3.1]: the interpolation formula φ′(t) = ½Σ(E u_iu_j − E v_iv_j) E ∂²F/∂x_i∂x_j(u(t)), checked in the author's
    online copy of Volume I.
  - [DZ98, Theorem 2.3.6]: the Gärtner–Ellis theorem, confirmed by several independent sources that quote it with this number
    (the book itself was not inspected).
- Bibliographic data checked online:
  - arXiv API (titles, authors, dates, journal references): [BG17] 1605.08605; [RV19] 1711.05009; [ST04] math/0210090 (Israel J.
    Math. 144 (2004), 125–149); [NS10] 1003.4237 (Proc. ICM 2010, Vol. III, 1450–1484, Hindustan Book Agency, New Delhi); [NS11]
    1003.4251 (IMRN 2011, no. 24, 5720–5759); [Ts08] 0801.1050; [Ts16] 1612.08396; [Ts17a] 1706.00991; [Ts17b] 1711.05247;
    [Ts18] 1810.05673; [Ts19] 1909.03238.
  - Crossref: [BG17] Publ. Math. IHÉS 126 (2017), 131–176; [RV19] Ann. Inst. Henri Poincaré Probab. Stat. 55 (2019), no. 3,
    1679–1711; [Ka86] Israel J. Math. 55 (1986), no. 1, 109–110; [Cu42] Ann. Math. Statist. 13 (1942), no. 4, 430–433; [KR60]
    Theory Probab. Appl. 5 (1960), no. 2, 204–208; [FH99] J. Phys. A 32 (1999), no. 16, 2961–2981; [DZ98] Springer, New York,
    1998; [HKPV09] Univ. Lecture Ser. 51, Amer. Math. Soc., 2009; [Ta11] Springer, Berlin, 2011.
- Cited only for attribution or classical facts, content not inspected: [Ka86], [Cu42] (Curtiss's theorem), [BG17], [RV19],
  [HKPV09] (no chapter or lemma numbers of the book are cited), [FH99], [ST04], [KR60] (used through [Iva26, Lemma 4.3(c)]).

## Reproducibility (`code/`)
All three scripts run single-threaded (thread counts of the linear-algebra backend set to 1); the directory is 14 kB. Lemma
numbers in the scripts are the paper's.
- `code/constants_budget.py`, about 3 s; output in `code/constants_budget.txt`. It checks the numerical constants of Lemmas 2.2,
  2.3, 2.5, 3.1 and 3.5 (worst ratios 0.959, 0.658, 0.914 in Lemma 3.1(a)–(c); max ε_ℓe^{ℓ²/2} = 4.0444 on [3, 12]; ε₃ = 0.04493;
  max φ(x)/(ζ(2)x²) = 0.690; ∫k dm = πζ(3)/4 to 12 digits; 8(4/e)³/6 = 4.2485). It then evaluates the budget of Remark 8.1:
  V_r/r² by quadrature, λ₀, η_I and η_II on a grid, r₀′ and C.
- `code/decoupling_two_point.py`, about 51 s; output in `code/decoupling_two_point.txt`. Exact two-point test of the interpolation
  step of Proposition 4.1 (Kibble bivariate exponential law): the largest ratio of the left to the right side is 0.476 over
  ρ ∈ {0.05, 0.3, 0.6, 0.9, 0.99}, ε ∈ {0.01, 0.1, 0.3, 0.5, 1, 2} and seven exponent pairs.
- `code/gef_sim.py`, about 47 s, seed 20261208; output in `code/gef_sim.txt`. Simulation of X_r for r = 2, 3, 5, 8, 10 (Table 1):
  sample variance, third cumulant and the ratio at λ = 0.1, with batch standard errors.

## Status
- Paper audit 1 (`AUDIT_paper_1.md`): PASS WITH FIXES (M1 3% threshold ≈ 7·10⁻²⁵; C1 [BG17] credit; C2 pages 8–9; P1 λ₀ small).
  Paper audit 2 (`AUDIT_paper_2.md`): PASS WITH FIXES (C1 pages 8–9; C2 [BG17] credit; P1–P2 "very large" only for C; P3 the 3% range).
  Both confirm every proof, including the uniform Theorem 1 and the decoupling constant 1/16.
- Revision 1 applies every required fix (`REVISIONS.md`); 15 pp., clean build.
- **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on main.tex md5 94f51e1b…, main.pdf md5 c94f4001…,
  15 pp.). Credit as recorded in `targets/tsirelson-moderate/AUDIT.md`: Theorems 1–2 and Corollary 3 new as far as we can tell; Gaussian
  interpolation classical; N077 SOLVED. Marked final 2026-12-07 18:41 PT.

Repository note (2026-12-09): the three script outputs are stored as `code/*.txt` (identical copies of the `.out` files, which `.gitignore` excludes outside `targets/`). The paper text is unchanged.
