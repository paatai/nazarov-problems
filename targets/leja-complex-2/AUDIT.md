Curated by Paata Ivanisvili

# AUDIT — target `leja-complex-2` (problem N162; December 2026, PT)

**Subject.** Andrievskii and Nazarov (J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2) bound the Lebesgue constants Λ_n of Leja and τ-Leja sequences on compact subsets of the real line and say that it is unclear how to generalize their technique to the complex setting. The restatement on the sheet asks, for K ⊂ ℂ, for subexponential growth of Λ_n (known: Totik 2023), for polynomial growth if K is uniformly perfect, and for a substitute for their Key Lemma. This target continues `targets/leja-complex` (circles; the disc for τ = 1; failure of the separated Key Lemma).

## Verdict (22 December 2026, 00:12 PT): VERIFIED — N162 stays PARTIAL
Notation: w_m(z) = ∏_{j<m}(z − x_j), c = cap K, g the Green function of the unbounded component of ℂ∖K. (H): g(z) ≤ A·dist(z,K)^b near K, for some A ≥ 1, 0 < b ≤ 1; every uniformly perfect K satisfies (H).
1. **Theorem A.** For every τ ∈ (0,1] there is C_τ, depending only on τ, such that Λ_n ≤ n^{C_τ} for n ≥ 2, for every compact K with {|z| = 1} ⊂ K ⊂ {|z| ≤ 1} and every τ-Leja sequence of K, with any starting point and with points allowed in the open disc. For these K this is, up to the exponent, the bound asked for on the sheet (addition to Section 8 of the constructor's text).
2. **Theorem B.** Under (H), Λ_n ≤ exp(C√n log n) for every τ-Leja sequence, C = C(A, b, τ, cap K, diam K).
3. **Theorem C.** Under (H), c^m ≤ ‖w_m‖_K ≤ c^m exp(C log² m), C as in Theorem B.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | f10c46fd46dd480f7b18ffca5c63ac0e (audited); cc7965a500fd99ddf66e74f697ae0e51 (now) | Theorems A–C with proofs. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 490a762969dc2b6723344cd1345c701d | hostile audit, with fixes F1–F5 and the accepted wording |
| `blind_statements_A.md` | 85abe00e3aa826f0157654209c0a79b2 | statements given to the blind reader |
| `blind_reconstruction_A.md` | 93766e237884f3a62dfe7ec1405c844e | Theorems A, B, C, level 1, with complete own proofs |

`code_audit_A/`, `code_blind_A/`: numerical checks (evidence only; no proof depends on them).

## Checks
- **Hostile audit A** (21 December, 22:50–23:25 PT): Theorems A, B, C VALID, every line of Sections 3–6 checked, [P, Theorem 2.1] compared with the source. The four points about which the constructor had doubts (total cost of the kept nodes; marginals of the random path; a very small first reference; the discrete energy in Pritsker's theorem) are settled in favour of the proof. Numerics: the complete switching strategy on adversarial τ-Leja sequences.
- **Blind reconstruction A** (level 1: from the statements and the published papers [AN], [P] only; 21 December, 22:56 PT, to 22 December, 00:05 PT): Theorems A, B, C VALID, complete own proofs, no correction of the statements. The proofs differ from the constructor's:
  - *Theorem C.* The averaged inequality is applied to linear lower bounds, β_i ≥ β_m − s(m−i) − e; each application halves the slope s and costs O(log N). This shorter proof is on the sheet.
  - *Theorem B.* Each node is replaced by the uniform measure on a circle about it, and the Cauchy–Schwarz inequality for the energy form is used directly, so that Pritsker's theorem is not needed as a black box. This proof is on the sheet.
  - *Theorem A.* L_{k,n} is bounded directly, as in [AN], with the nodes x_i, i > k, only; the interior nodes give reference points on the circle by the same use of the Poisson–Jensen formula. This works for nodes at distance O(log n/n) from the circle; the deeper nodes are treated by duality, with polynomials of degree < n that are 1 at x_k, bounded on the disc and small at the other deep nodes.
- **Third reading** (recorder, 22 December, after the first version of this record): every step of Sections 1–4 of the blind reconstruction was rechecked, and the proof on the sheet; no error. The two proofs of Theorem A share two ideas, reference points on the circle that are not nodes and the two-sided references of [AN]; they differ in what is estimated (‖w_n‖/|w_n(y_0)| with all factors, or L_{k,n} with the nodes after x_k), in the summation over the interior nodes, and in the treatment of the nodes deep in the disc.

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet: F1 (two separate bounds at the end of 6.3), F2 (τ = 1 in 6.1(b)), F3 (credits), F4 (scope of Theorem C), F5 (sheet text).

## Corrections to the audit report and to the first version of this record (22 December 2026, 00:23 PT)
None of them concerns Theorems A, B, C.
- *Overstatement on circles.* The head line proposed in Section 8 of the audit, and the first version (00:12 PT) of the sheet and of the index entry, said or suggested that Λ_n grows polynomially on every regular compact subset of a circle. What is proved (`paper/leja-complex`, Theorem B) is the bound of Andrievskii–Nazarov with twice the exponent for every regular compact subset; it is polynomial if the Green function is Hölder continuous, for example for uniformly perfect subsets. The sheet is corrected.
- *Papers citing Totik 2023* (audit, Section 9). At the time of the audit only their number was known to the auditor. Looked up now: Semantic Scholar lists 10 (OpenAlex counts 11; its list was not accessible). Texts opened: arXiv:2607.01836, 2406.11499, 2405.05436, 2303.11871, 2311.06511; the other five were judged by title or abstract. None of the texts has a rate for τ-Leja sequences in ℂ; they quote "subexponential". The novelty verdict is unchanged.
- *Numerics* (audit, Section 6). In `out_check_start.txt` the maximum over k was taken over 60–100 sampled indices; with all k (`out_check_start_all.txt`) the values are the same, at most n^{0.9}. In `check_BC.py` the block inequality was tested for every seventh s and for q = 1, 2, 4, …, 512 only. All maxima over K are maxima over grids.

## Known and new
- *Known.* Λ_n^{1/n} → 1 for all τ and all K of positive capacity, no rate (Totik 2023; Taylor–Totik 2010 for τ = 1 and piecewise smooth outer boundary). Polynomial growth: subsets of the real line (Andrievskii–Nazarov 2022; Pouchol 2026, preprint); the disc for τ = 1 and a start on the circle (Calvi–Phung 2011; Chkifa 2013; Ounaïes 2017). ‖w_n‖_K ≤ c^n exp(C√n log n) for Leja sequences under (H) (Pritsker 2011, Corollary 2.3). Pseudo Leja sequences: Białas-Cież–Calvi 2012.
- *Earlier results of this project* (`targets/leja-complex`): regular compact subsets of circles; the disc for τ = 1 with an exponent depending on the start.
- *From the literature in the proofs.* The two-sided switching of references and Elementary Inequality 1 (Andrievskii–Nazarov); the equidistribution theorem and the test-function method (Pritsker); the averaging argument (Steinerberger 2021, on the circle).
- *New as far as we can tell:* Theorems A, B and C. Theorem B is a short application of Pritsker's theorem.

## What stays open
Polynomial growth of Λ_n for general uniformly perfect K ⊂ ℂ. A bound for the quantity I_τ of Andrievskii–Nazarov on the configurations generated by τ-Leja sequences (Theorem A does not use I_τ).

## Record
Sheet N162: progress partial (before and after); literature status PARTIALLY SOLVED (unchanged); Section "Previous results" completed (Pritsker, Białas-Cież–Calvi, Taylor–Totik, Steinerberger, Chkifa 2013, publication data). Openness file `catalog/openness/E2_approx_fourier.md` (P129-Q1), index entry N162. The results on the sheet are lettered and refer to each other by labels; a comment in the source says what has to be changed when a further result is added. The theorem for the disc answers Problem 10.4 and the second question of Problem 10.5 of `paper/leja-complex`; the sentences there that are outdated are listed in Section 10 of the audit; the paper was not changed.

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open.
