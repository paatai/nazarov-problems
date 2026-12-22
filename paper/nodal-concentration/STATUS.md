## Version 1.4 (04:50 PT, 22 December 2026): the optimal exponent is quoted from its paper; the paper stays FINAL

The result p_* = 1 now has a final paper, `paper/nodal-concentration-exponent` (both paper audits: ACCEPT WITH FIXES, all fixes applied). The reference [N087] (problem sheet) is replaced by [Iva26b] (that paper), in the dated note after Corollary 1.3, in Section 1.5 and in Section 9; the power of the logarithm in the quoted upper bound is 3/2 instead of 5/2, as in that paper.
No theorem, proof or number of a statement changed. The version line is printed on the first page. **The changed sentences were not read by the paper auditors of this paper.** Exact old and new text: `REVISIONS.md`, section "Version 1.4".
19 pages. `main.tex` md5 `6a51e682827e84db4023a1b8e93356b7`, `main.pdf` md5 `89931654d6f9216ecd74f712e7164976`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `c98f13ae49a9e4fe396e260194cf1063`, `main.pdf` md5 `e52c6da9c9fd51483ac071cb3c76cddb`; its record follows.

## Version 1.3 (03:08 PT, 22 December 2026): the optimal exponent is known, p_* = 1; the paper stays FINAL

The question that the paper leaves open has been answered: the optimal exponent in the exponential concentration of N(f_n)/n² is p_* = 1 (sheet N087, Theorem A; for n ≥ n₀(ε)). Changed: the last sentence of the abstract, the dated note after Corollary 1.3, two sentences of Section 1.5, two sentences before the list of questions in Section 9 (questions (1) and (2) are answered); reference [N087] added. The two theorems of the paper are true and unchanged. They are not contained in the new result, because their prefactors do not depend on ε and they hold for all n.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.3".
Acknowledgments: standard acknowledgment sentence.
19 pages. `main.tex` md5 `c98f13ae49a9e4fe396e260194cf1063`, `main.pdf` md5 `e52c6da9c9fd51483ac071cb3c76cddb`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `fb91b4fdaab8be9616b085a7202f8808`, `main.pdf` md5 `793b981e8fad5aec1381b3c84103a77e`; its record follows.

## Version 1.2 (03:01 PT, 22 December 2026): the bound for the variance is now C n^{5/2}; the paper stays FINAL

The notes of version 1.1 (02:58 PT) had the bound C n³. One minute later the better bound c n ≤ Var N(f_n) ≤ C n^{5/2} was recorded (sheet N096, Theorem 3). Changed: the abstract, the dated note after Corollary 1.3, question (3) of Section 9. The two theorems on concentration are not affected.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
19 pages. `main.tex` md5 `fb91b4fdaab8be9616b085a7202f8808`, `main.pdf` md5 `793b981e8fad5aec1381b3c84103a77e`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `2aa4cd0c4aa741d719978e92da18f7a4`, `main.pdf` md5 `08ec763ea3a954d73d72eb63709eb726`; its record follows.

## Version 1.1 (02:58 PT, 22 December 2026): a better bound for the variance is known; the paper stays FINAL

Corollary 1.3 (variance at most C_γ n^{10/3+γ}) is no longer the best bound: c n ≤ Var N(f_n) ≤ C n³ (sheet N096). Changed: one sentence in the abstract, a dated note after Corollary 1.3, question (3) of Section 9; reference [N096] added. The two theorems on concentration are not affected. The words "awaiting confirmation" below are of 6 December 2026, 15:28 PT; both auditors confirmed at 15:30 and 15:31 PT.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
19 pages. `main.tex` md5 `2aa4cd0c4aa741d719978e92da18f7a4`, `main.pdf` md5 `08ec763ea3a954d73d72eb63709eb726`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `2a36bf9bef775492b9c9ad517d63095b`, `main.pdf` md5 `f9d363ddcc34b08bb91c842937ff5386`; its record follows.

# Status — paper/nodal-concentration

- Result: target nodal-concentration (P040-Q1 = P067-Q15, problem N087; also improves N096). In Nazarov–Sodin's exponential
  concentration of the number of nodal lines of Gaussian spherical harmonics one can take c(ε) = c_γ ε^{3+γ} for every γ > 0 (their
  proof gives ε^{15}); consequently Var N(f_n) ≤ C_γ n^{10/3+γ}, improving the companion bound C n^{7/2}. Verified in
  `targets/nodal-concentration/AUDIT.md`: hostile audit VALID WITH FIXES (F1–F5, all minor), blind reconstruction VALID for the
  power-9 theorem, independent blind check of the local count (constructor Lemma 7) VALID.
- Paper: `main.tex` / `main.pdf` (**19 pp.**, amsart 11pt), "Exponential concentration of the number of nodal domains of random
  spherical harmonics: from ε^{15} to ε^{3+γ}". Author line "Curated by Paata Ivanisvili" (`\NoCaseChange`), pdfauthor set,
  Creator/Producer empty. The required acknowledgment line is the last line before the bibliography; it is the only place in the
  paper, the code and this file where such names occur.
- Build: pdflatex run three times after the revisions; final log clean (no errors, warnings, overfull/underfull boxes or undefined
  references); auxiliary files removed.
- Status of version 1: **FINAL**. Both paper audits returned PASS WITH MINOR REVISIONS
  (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`); every requested change and the optional suggestions applied are listed in `REVISIONS.md`,
  and both auditors confirmed the revisions with PASS on 6 December 2026, 15:30 and 15:31 PT. (Line corrected on 22 December 2026, 04:20 PT:
  it still said that the confirmation was awaited.)

## Contents (19 pages)
1. Introduction: verbatim quotes of NS09 Theorem 1.1 and Remark 1.2 (arXiv version) and of the ICM 2010 restatement (Theorem 5.7,
   §5.4); the problem (c(ε) ≥ c₀ε^p with p < 15; the exponent p_*); Theorems 1.1, 1.2, Corollary 1.3; Remark 1.4 (constants:
   c_m explicit, C'_m not effective; explicitly no ε^{3+o(1)} claim; ε-dependent prefactor for the limit a; log^{3+6/m}
   refinement); "where the powers of ε go" with Table 1 (NS09 vs. Theorem 1.2 vs. Theorem 1.1); related work and novelty ("new as
   far as we can tell"); limitations.
2. Preliminaries: local amplitude H_u, cells and net counts (M(1)=22, M₀=61, M₄=199, M₁=890), facts quoted from NS09 with arXiv
   numbering (Claims 2.2, 2.3, 2.4, 2.7, 2.9, 2.11, 2.12), Mehler–Heine, (Iso) with c_L = ½ proved from Sudakov–Tsirelson/Borell,
   (GC); Lemma 2.1 (regular harmonics).
3. Local stability (Lemma 3.1, Corollary 3.2).
4. Counting nodal lines near a set of cells (Lemmas 4.1–4.3).
5. The exceptional set (Proposition 5.1).
6. Stability lemma, concentration lemma, proof of Theorem 1.2, median → limit (Lemma 6.3).
7. Local multiplicity: zeros of entire functions in a strip (Lemmas 7.1–7.2), Cauchy estimate (7.3), local count (7.4), radius
   remark (7.5), small ball (7.6) and the size of C_m (7.7), two rare events (7.8–7.9), multiplicity bound (Proposition 7.10).
8. Proofs of Theorem 1.1 and Corollary 1.3.
9. Discussion: heuristic Remark 9.1 (why 3 is the limit of the one-sided scheme; tagged as not a proof), conditional heuristic
   p_* ≥ ½ (unverified), rigorous p_* ≥ 0 (from NS09 Remark 1.2), open questions.
10. Numerical evidence (Tables 2, 3); acknowledgments; 13 references.

## Results and their sources
Constructor numbering refers to `targets/nodal-concentration/constructor_A.md`; L7 refers to `blind_reconstruction_L7.md`.

| Paper | Statement | Source | Status |
|---|---|---|---|
| Theorem 1.2 | P{\|N/n² − a_n\| > ε} ≤ 16 exp(−c₀ ε⁹ n / log²(e/ε)), c₀ absolute | Theorem A | VERIFIED (hostile + blind) |
| Theorem 1.1 | for m ≥ 3: ≤ C'_m exp(−c_m ε^{3+6/m} n / log⁵(e/ε)); hence c(ε) = c_γ ε^{3+γ}, p_* ≤ 3 | Theorem C | VERIFIED (hostile + blind) |
| Corollary 1.3 | Var N(f_n) ≤ C_γ n^{10/3+γ} | Corollary 13 | VERIFIED (hostile + blind) |
| Lemma 2.1 | E_sing closed and null; N+1 nodal domains; N+1 ≤ n²/c_FK | §2 (standard) | standard; proof written out |
| Lemma 3.1 | local stability near each nodal line (flow box) | Lemma 2 | VERIFIED |
| Corollary 3.2 | N locally constant off E_sing (measurability) | fix F4 | new short proof |
| Lemma 4.1 | ≤ σ(D)n²/c_FK nodal lines inside a disk | inside Lemma 3 | VERIFIED |
| Lemma 4.2 | ≤ C_N k^{1/3} n^{4/3} lines within 2/n of k points | Lemma 3 | VERIFIED |
| Lemma 4.3 | few cells where the perturbation is large | Lemma 4 | VERIFIED |
| Proposition 5.1 | P(E_nd(α,δ)) ≤ 3 exp(−c₅ δ³ n / log²(e/δ)) | Proposition 5 | VERIFIED (with F1, F4) |
| Lemma 6.1 | one-sided stability ⇒ concentration about the median | §6 / NS §4.1 | VERIFIED (with F1) |
| Lemma 6.2 | stability outside E_nd ∪ E_sing | Lemma 6 | VERIFIED |
| Lemma 6.3 | median → limit a at rate κ(ε/2) | — | standard; proof written out |
| Lemmas 7.1, 7.2 | two-constants bound in a strip; zero count by Jensen | L7 Lemmas P, Z | VERIFIED (blind L7) |
| Lemma 7.3 | Cauchy estimate (3k/(2t))^k for harmonic functions | L7 Lemma C | VERIFIED (blind L7) |
| Lemma 7.4 | K₀ ≤ C_B + C_J log(sup_{D(z,36/n)}\|u\| / s_A), n ≥ 100 | Lemma 7 (+ L7 Lemma A) | VERIFIED (with F2) |
| Remark 7.5 | any radius R/n with R > 3 works | L7 | VERIFIED (blind L7) |
| Lemma 7.6 | P{s_A ≤ η} ≤ C_m η^m for n ≥ n_m | Lemma 8 | VERIFIED |
| Remark 7.7 | n_m ≥ (m−1)/2; log C_m ≥ (¼ − o(1)) m² log m | new | proof sketched in text; numerics |
| Lemmas 7.8, 7.9 | E_small, E_big rare | Lemmas 9, 10 | VERIFIED |
| Proposition 7.10 | multiplicity bound C^{ML}_m θ log(e/θ) n² off an event of prob. ≤ 3e^{−c^{ML}_m θ^{3+6/m} n} | Proposition 11 | VERIFIED |
| Remark 9.1 | exponent 3 is the limit of the one-sided scheme | §8 | heuristic (tagged) |

## Fixes and changes relative to the constructor's text
- F1 (perturbation radius halved): Lemma 6.1 applies (Iso) with radius ρ/2; Proposition 5.1 and Lemma 7.8 use the remark "v ∈ F_{+τ}
  ⇒ some u ∈ F with ‖v − u‖ ≤ 2τ" (τ and τ_s are defined accordingly).
- F2 (geometry in Lemma 7): Lemma 7.4, Step 3, bounds the angle between X and z and between p' ∈ B̄(X, κ/n) and X, giving
  d(p'/|p'|, z) ≤ R_*/n < 36/n.
- F3 (ε ≥ 1 in the variance bound): proof of Corollary 1.3 uses P{|X − a_n| > ε} ≤ P{|X − a_n| > ½} for 1 ≤ ε ≤ 1/c_FK.
- F4 (measurability): Lemma 2.1(a), Corollary 3.2; E_nd, E_A, E_small, E_big, E_ML are shown to be closed.
- F5 (no ε^{3+o(1)}): Remark 1.4(b) states that the proof gives no bound ε^{3+γ(ε)} with γ(ε) → 0; open question (2) in §9.
- Lemma 7.6 and Proposition 7.10 assume n ≥ n_m (resp. n ≥ max(100, n_m)); n < n_* is absorbed into C'_m.
- Lemma 7.4 counts nodal lines that *meet* D(z, 2/n) and splits them into lines inside D(z, r) and lines that meet the circle.
- Lemma 7.4 constants (from L7): strip half-width β = 3/2, κ = 57/2, ℓ = π/9, p = 4, n ≥ 100; q ≈ 0.9139, R_* ≈ 35.958,
  log C_M ≈ 31.156, C_J ≈ 1.053·10⁴, C_B ≈ 9/(4c_FK) + 3.281·10⁵.
- NS09 claim numbers checked against the arXiv v1 text and the compiled TeX source: 2.2 (mean value), 2.3 (length), 2.4 (area),
  2.7 (reproducing kernel), 2.9 (Hilb), 2.11 (Lévy), 2.12 (independence), 4.2 (annulus claim); §4.1 main lemma, §§4.2–4.4.

## Numerics (`code/`, all files < 11 kB; evidence only, not used in proofs)
- `multiplicity.py` → `multiplicity_n40.txt`, `multiplicity_n80.txt`, `multiplicity_n120.txt` (20/8/3 samples, seeds 2/3/4, grid
  12n × 24n, Fibonacci net of ⌊4πn²⌉ points): K₀ ≤ 3 in all 1,588,388 disks; frequency of K₀ ≥ 3 between 0.34% and 0.40%; worst θn² disks at
  θ = 10⁻² meet 2.4–3.0 θn² lines; log(S₃₆/s_A) ≤ 2.65; tree identity exact in every sample. Table 2.
- `lemma7_constants.py` → `lemma7_constants.txt`: constants of Lemma 7.4 and Remark 7.5 (30 digits); Poisson-kernel mass check.
- `small_ball_constants.py` → `small_ball_constants.txt`: det Σ_∞ (two ways), C_m for m = 3…20, det Σ_n / det Σ_∞. Table 3.

## Open (stated in the paper)
- p_* is not determined: p_* ≤ 3 is proved; whether the exponent 3 itself is admissible is open; p_* ≥ ½ only heuristically
  (rigorously p_* ≥ 0).
- C'_m is not effective (threshold n_m from the Mehler–Heine asymptotics); c_m is explicit in terms of C_m and C_0, C_1, c_FK, C_B,
  C_J; c_γ decays faster than e^{−C/γ}.
- Var N(f_n) remains far from the conjectured order n².

## Audits
- 2026-12-06 15:10 PT: paper audit 1 (bc-e54fab52…) and paper audit 2 (bc-66c4f592…) launched.
- 2026-12-06 15:17 PT: paper audit 2: PASS WITH MINOR REVISIONS (no mathematical error; bookkeeping and Var N ≤ n^{10/3+γ} hold; scripts reproduce).
  Required: rename C_m, c_m to C^{ML}_m, c^{ML}_m in §1.3(b′) and §7 (notation clash); Remark 1.4(a): only C′_m depends on n_m, c_m is explicit.
  To be applied with audit 1's list.
- 2026-12-06 15:19 PT: paper audit 1: PASS WITH MINOR REVISIONS (no mathematical errors; quotes verbatim; nothing beats ε^15 in the literature).
  Required wording: Remark 1.3(c); C^{ML}_m, c^{ML}_m; rename q in Cor. 1.3's proof; Lemma 7.1 'strip'; cite NS09 §§4.1, 4.4; §9 'p_* ≥ 1/2'
  conditional. Writer resumed with both lists.
- 2026-12-06 15:24 PT: revisions applied (`REVISIONS.md`): all required items of both audits (audit 1 R1–R6, audit 2 R1–R2) and all
  optional suggestions (audit 1 O1–O6, audit 2 items 1–5; O6 and item 4 were checks that needed no change). Wording, notation and
  citations only. Rebuilt: 19 pp., clean log. Awaiting confirmation by both auditors.
- 2026-12-06 15:28 PT: revisions applied (REVISIONS.md; 19 pp.). Confirmations requested from audit 1 (bc-e54fab52…) and audit 2 (bc-66c4f592…),
  including the writer's optional additions (p_* ≥ 0; log^{3+6/m} remark).
- 2026-12-06 15:30 PT: audit 2 re-review: **PASS** (both items fixed; optional additions correct). Awaiting audit 1's confirmation.
- 2026-12-06 15:31 PT: audit 1 re-review: **PASS**. **FINAL**: both paper audits PASS on the current version (19 pp.).
