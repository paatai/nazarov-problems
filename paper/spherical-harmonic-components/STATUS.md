## Version 1.3 (15:33 PT, corrected at 16:54 PT, 29 December 2026): Leydold's conjecture for nonsingular harmonics fails already in degree 10; the paper stays FINAL

A counterexample of degree 10 is implicit in the physics literature since 2017 (S. Dharmavaram, F. Xie, W. Klug, J. Rudnick, R. Bruinsma, Phys. Rev. E 95 (2017), 062402: the icosahedral harmonic of degree 10 has thirty-two maxima). A dated note in Section 1 after the corollary on Leydold's conjecture gives the harmonic and a short complete proof that there is a nonsingular harmonic of degree 10 with at least 33 > 31 nodal domains; it uses Corollary 2.3. One sentence each in the abstract, in the corollary and in the list of new results; one new reference. The results of this paper for degrees n ≥ 2128 divisible by 28 are not affected. Checks of the note: harmonicity, the values at the vertices, face centres and edge midpoints and the polynomial on the arc in exact arithmetic; a computer count gives 32 positive components and one negative one. No older theorem, proof or number of a statement changed. The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
**Second reader of the note:** `SECOND_CHECK_degree10.md` md5 54946672630be114a083fcba55bd90f2, **VALID WITH FIXES** (blind proof first, with an own numerical test; then a line-by-line reading of the note, of all changed places and of the source). He read `main.tex` md5 `b3aeb7a8058e6042c48e6450d82d2afb`. All four fixes were applied at 16:54 PT: Section 9 no longer says that the scripts contain all constants of the paper (they do not contain the note); a new short argument at the end of the note shows that the icosahedral harmonic itself is nonsingular and has exactly 33 nodal domains (before: only a small perturbation of it, at least 33); two changes of wording. The new argument is by the second reader; it was checked step by step by the writer, who added one sentence on the parity of the three numbers and tested the numbers of zeros on the sides (1, 1, 2) and the gradient on the zero set numerically. **The two paper auditors have not read version 1.3.**
`main.tex` md5 `5bf435de509c812c0872396dc3fb724a`, `main.pdf` md5 `38ad80da9974d631d4415db8175a21f8`, 24 pages (version 1.2: 23). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `d2df6f73cc79087aed50fab3dda0ff73`, `main.pdf` md5 `20915ec9c83c2a06400e52171f261e3a`; the md5 sums and page numbers further below belong to it or to older versions.

## Version 1.2 (20:58 PT, 22 December 2026): the question on upper bounds is answered; the paper stays FINAL

The known upper bound for 𝒩 (the limsup of max N(g)/n²) was 4/j₀,₁² − δ = 0.6916… − δ with a tiny δ. The later paper `paper/spherical-harmonics-nodal-count` proves N(g) ≤ n/sin θ_n and 𝒩 < 1/j₀,₁ = 0.4158…, so 𝒩 is also different from the constant for nodal domains. Dated additions say so in the abstract, in Section 1.2 (upper bounds) and in the items 1 and 3 of the open problems. New reference [Iv]. The lower bound of this paper, 𝒩 ≥ 0.25108…, and its other results are not affected.
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
23 pages. `main.tex` md5 `d2df6f73cc79087aed50fab3dda0ff73`, `main.pdf` md5 `20915ec9c83c2a06400e52171f261e3a`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `333df31b5515f96588efdbf7353b0ab1`, `main.pdf` md5 `b0da10a69d1b33ffef52b15cad4e2cc0`; its record follows.

# STATUS — paper/spherical-harmonic-components (N089, P067-Q14)

- **Title:** Spherical harmonics with more than n²/4 nodal components, and a conjecture of Leydold
- **Author line:** Curated by Paata Ivanisvili
- **Current version:** 1.2 (see the section above). Version 1.1 added credits to Arnold and Karpushkin; see the last section. The text down to that section describes version 1.
- **Revision:** 2. Revision 1 was `main.tex` md5 `ce328ecf0a8d1824abc97c69d980093f`, `main.pdf` md5 `bb2f2701b1716cc2a0f94e0993d9d63c`, commit 836347e1. Revision 0 was `main.tex` md5 `0f062806d0c0de11eaf099c02b1d602a`, `main.pdf` md5 `48c6e199fd0bc269cc271523a44cd054`, commit 634bdbc9. Every change is listed in `REVISIONS.md`.
- **Pages:** 22
- **md5(main.tex):** `e76c8c302e3a933465bfd4e5ceb220d0`
- **md5(main.pdf):** `a956cf46d2c8026b444b5809291cd1f8`
- **Build:** `pdflatex`, four passes. The log is clean: no undefined references or citations, no warnings, no overfull or underfull boxes. Theorem, lemma, remark, table and equation numbers are the same as in revisions 0 and 1.
- **Status:** **FINAL** (2026-12-08 16:20 PT; passed two independent paper audits: both PASS WITH FIXES on revision 0; on revision 1 auditor 2 PASS and auditor 1 FAIL on the stated Pleijel-type bound; both confirmed revision 2 with PASS — `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 2)"; revision 2: `main.tex` md5 e76c8c302e3a933465bfd4e5ceb220d0, `main.pdf` md5 a956cf46d2c8026b444b5809291cd1f8, 22 pp., commit 05a62445; every numerical inequality used in proofs certified in interval arithmetic by `code/certify_intervals.py`). (History) revision 2 was awaiting confirmation by both paper auditors

**Paper audits of revision 0.** Both returned PASS WITH FIXES:
- `AUDIT_paper_1.md` (md5 `2010af6c7723d1465210853a3b5d32f9`): required fixes 1–4.
- `AUDIT_paper_2.md` (md5 `c9307e687ae77b285fb9e2171acf468d`): required fixes R1–R5.

Revision 1 applies all nine required fixes and the cheap optional corrections and clarifications from both reports. It also corrects one printed digit found by the new certifying script. `REVISIONS.md` gives each change with its audit item, old and new line, and exact old and new text, and lists the suggestions not adopted with reasons.

**Confirmation round on revision 1.**
- `AUDIT_paper_1.md` (now md5 `e8097f2cfb58a27ea1d1a6604d285b2a`): **FAIL**, for one problem present since revision 0. The paper stated the known upper bound for c_N as 0.69 and 0.691 − δ. The known bound is 4/j₀,₁² = 0.6916…, lowered only by a tiny δ.
- `AUDIT_paper_2.md` (now md5 `82f0b71d8e6200ce5e31e5d3cc566947`): **PASS**, with one non-blocking recommendation, CR-O1: the helper `frac` in `code/certify_intervals.py` drops signs.

Revision 2 makes three changes:
- It applies audit 1's exact fix, on lines 46, 73, 897 and 899.
- It cites Bérard–Meyer for Pleijel's bound on closed surfaces: the citation is on line 73, and the new bibliography entry [BM82] is on lines 915–917.
- It applies CR-O1.

`REVISIONS.md`, section "Revision 2", gives each change with its old and new text.

**Files:**
- `main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md`.
- `code/`, 74 KB in total: six Python 3 + mpmath scripts, `constants.py`, `band.py`, `caps.py`, `count.py`, `tradeoff.py` and `certify_intervals.py`, each with its `.txt` output.

All six scripts were rerun at the end of revision 2 (nice 10, timeout 900) and reproduce their `.txt` files byte for byte. All six outputs are unchanged from revision 1. Against revision 0, the outputs of the five old scripts differ only in corrected label lines (A1 O8, A2 O8).

| Script | md5 | Output md5 |
|---|---|---|
| `constants.py` | `93ba5a47ba4783cbb89f1a19000a5284` | `6a32db7c9a0aa3918ad691366f5215a3` |
| `band.py` | `9d3ddf4d673701e794587ac7f5f61529` | `e5d5428e780c25e7dac6d7712caf8152` |
| `caps.py` | `638471b79e66d56c8300d96a49836a4c` | `ec2705ed576b830390fe27643c57d56e` |
| `count.py` | `81f7013b3b75d3cdf9439e0ffba2e868` | `946fe5721415cba24ea5b49b87d80ecf` |
| `tradeoff.py` | `1f83aca57e7af4e2b713e40ea15b5694` | `89290ca189876c712fa011d503d291f4` |
| `certify_intervals.py` | `6b260839c81315de5331b7ef0ab2ae89` | `90b7adffb4881244a660bd1c2713d50a` |

**Certifying script.** `code/certify_intervals.py` is new in revision 1.
- **Revision 2:** the helper `frac` now keeps the sign of an endpoint and rejects non-finite endpoints (audit 2, CR-O1). The positivity and range assertions are therefore in force, and they pass. The output is byte-identical to revision 1. In revision 1 the script's md5 was `ac3eb5370fad434c16752de6e7b75467`.
- **Source:** adapted from the paper auditors' interval scripts `code_audit1/iv_conditions.py` (audit 1) and `code_audit2/ia_check.py` (audit 2).
- **Method:** mpmath interval arithmetic with outward rounding at 60 digits; every inequality is decided by exact rational comparison of the enclosure endpoints.
- **Coverage:** it verifies every numerical inequality used in a proof, 61 checks:
  - θ₁, σ₁ and c₀(1/28);
  - the elementary inequalities of §§3–8;
  - (B0)–(B4) at n = 1008, with g_b ≤ 2.042, sin θ_c(n/2) ≥ 0.4997 and r_b < 10⁻⁷;
  - (C0)–(C6) at (1008, 0.005), (2268, 0.002) and (6188, 0.001);
  - ρ⁻₂₁₂₈ > 15 and ρ⁻₂₂₆₈ > 17.
- **Supplementary checks** (54) confirm the printed digits of Tables 1–3 and of the constants in the text.
- **Result:** all 115 checks PASS.
  - The smallest margins are those of (C1): ratio ≤ 0.99736289 at (6188, 0.001) and ≤ 0.99212284 at (2268, 0.002).
  - ρ⁻₂₁₂₈ ≥ 15.310833 and ρ⁻₂₂₆₈ ≥ 17.703891.
  - These agree with both audits.
- **In the paper:** this is stated in §9 and at the three places where the proofs use the numbers: the proofs of Lemma 6.1, Lemma 7.1 and Corollary 1.3.

## Results and verification sources

All target files are in `targets/spherical-harmonic-components/`. Both paper audits re-derived every proof of the paper and confirmed every numerical input in interval arithmetic (`AUDIT_paper_1.md` §1, `AUDIT_paper_2.md` §C).

| Paper | Statement | Verified in |
|---|---|---|
| Theorem 1.1 | For n ∈ 28ℕ, n ≥ N₀(η) (N₀ = 1008, 2268, 6188 for η = 0.005, 0.002, 0.001), g_n = p_n^{n/2} cos(nφ/2) − n⁻⁶ sinⁿθ cos nφ + 2⁻ⁿn⁻¹⁰ p_n^{n/28} cos(nφ/28) satisfies N(g) ≥ m(m−1) + 2m′(ρ_n−1)⁺ for all g near g_n; ρ_n ≥ ⌈ρ_n⁻⌉ | target Theorem 4, Lemma T, Proposition C: `audit_hostile_lemmaT.md` (hostile, all parts VALID after F1, F2, C1–C3); `blind_reconstruction_T4_L2.md` (level-2 blind: Lemma T(a), T(b), certification lemma, Proposition C, Theorem 4); `blind_reconstruction_T4_L1.md` (level-1 blind, independent construction with c_N > 1/4); `AUDIT.md`, "Coordinator's verdict on Theorem 4"; numerical conditions interval-certified in `code/certify_intervals.txt` |
| Corollary 1.2 | liminf N(g_n)/n² ≥ 1/4 + c₀(1/28), hence c_N ≥ 0.2510820722616943… | same sources; c₀(1/28) interval-certified in `code/constants.txt` and `code/certify_intervals.txt` |
| Corollary 1.3 | For n = 2k ∈ 28ℕ, n ≥ 2128: N(g_n) ≥ k(k+1) + n/14 and a nonsingular g with D(g) > k² + k + 1 (n = 2128: D ≥ 1 133 313; n = 2268: D ≥ 1 287 577); Leydold's 1993 thesis conjecture (Remark, p. 66) is false; Leydold 1996 unaffected | `audit_hostile_lemmaT.md` (instances 2128, 2268; threshold 2128 with η = 0.005); `blind_reconstruction_T4_L2.md` (asks for the explicit degree); `code/count.txt`; ρ⁻₂₁₂₈ > 15 and ρ⁻₂₂₆₈ > 17 interval-certified in `code/certify_intervals.txt` |
| Theorem 1.4 | Near Y_{n,m} (and its rotations), N(g) ≤ m(n − m + 1) | target Theorem 3: `audit_hostile.md` (VALID WITH FIXES); `blind_reconstruction.md` §2 (H2); `AUDIT.md`, "Coordinator's verdict (interim)" |
| Proposition 1.5 | N lower semicontinuous; D = N + 1 for nonsingular g; max N attained by a nonsingular harmonic, ≤ n² | target Proposition 1: `audit_hostile.md`; `blind_reconstruction.md` §1 (H1) |

## Fixes applied (location in main.tex)

**Revision 2** (confirmation round on revision 1). Details are in `REVISIONS.md`, section "Revision 2".
- The known upper bound for c_N is now stated correctly. Source: A1, confirmation round (exact fix).
  - Abstract: c_N ≤ 0.6917 (line 46).
  - §1.2: N(g) ≤ (0.6917 + o(1))n² and c_N ≤ 4/j₀,₁² − δ = 0.6916… − δ (line 73).
  - §10, items 1 and 3: 0.6916… − δ (lines 897 and 899).
  - The Nazarov–Sodin quotation on line 63 is unchanged.
- Pleijel's bound on closed surfaces now cites [BM82, Theorem II.7] (line 73), with a new bibliography entry (lines 915–917). Source: task instruction.
- `code/certify_intervals.py`: `frac` keeps signs and rejects non-finite endpoints; the output is unchanged. Source: A2 CR-O1.

**Revision 1** (paper audits). Details are in `REVISIONS.md`. These line numbers are unchanged in revision 2.
- Interval verification is stated in the proofs of Lemma 6.1 (line 619) and Lemma 7.1 (line 726), in the proof of Corollary 1.3 (line 829), and in §9 (line 868 and table row 881). Sources: A1 fix 1, A2 R5, A2 O11.
- Remark 8.2 is labelled numerical (lines 854–855). Sources: A1 fix 2, A2 R4.
- The proof of Proposition 7.5, item (Z), is corrected (line 796). Source: A1 fix 3.
- The internal names are removed from the titles of Propositions 6.5, 7.5 and 8.1 (lines 672, 791, 803). Source: A1 fix 4.
- The abstract now says n ≥ 1008 (line 46). Source: A2 R1.
- Leydold is credited for the band construction (line 155). Source: A2 R2.
- The quotation label is now [Ley96] (line 75). Source: A2 R3.
- Optional items:
  - Nazarov–Sodin location pp. 22–23 (line 56).
  - Pleijel and Donnelly scope (line 73).
  - EJN location, Remark 1.2 (line 75).
  - Range of n after Theorem 1.1 (line 112).
  - Lemma 4.4 proof gives n + 2 (line 364).
  - Remark 4.9, Q > (n+½)² (line 408).
  - Lemma 7.3, r_c < n^{−1/2} (line 773).
  - Sign of A in the southern cap (line 798).
  - Remark 8.4, "numerically" (line 863).
  - Script labels in `code/`.
- One printed digit is corrected: ρ⁻₂₂₆₈ = 17.7038… (line 833).

**Revision 0** (target audits). The line numbers below are unchanged in revisions 1 and 2, except open problem 4, which moved from line 899 to line 900 in revision 1.
- **F1** (Fact Z only for μ ≥ 1): Lemma 4.8 `lem:FactZ` (line 399) is stated and proved for 1 ≤ μ ≤ n. Remark 4.9 (line 408) says it is not available for μ = 0, where Q > (n+½)², and that it is used only for μ ∈ {n/2, n/28}.
- **F2** (diagonal estimate on the full ball width): Lemma 5.1 `lem:diag` (lines 484–503) is proved for every z on the diagonal of the whole ball B; remark at line 503.
- **C1** ("m even"): Lemma 4.10 `lem:Pstar` (line 412 ff.); the proof uses n − m = m even.
- **C2** (rename s_c): the lower bound sin(θ_a − r_c) is now `\sbar` = s̲ (macro line 31; §7 lines 699–711, Lemma 7.4). s and s_c denote signs only.
- **C3** (one rounding convention for ρ_n): Proposition 8.1 `prop:C` (line 803: ρ_n ≥ ⌈ρ_n⁻⌉), line 818, Theorem 1.1 (line 105), Table 3.
- **Tube widths** (first hostile audit, Lemma 3.1 / Proposition 2): moot. Proposition 2 is not in the paper; ovals are certified in octagons with pairwise disjoint interiors (Definition 5.2, Proposition 5.3, lines 536–575), and §3 uses pieces with explicit widths (δ1)–(δ4).
- **Theorem 3 wording** (m = 1; unquantified neighbourhood): paragraph after Theorem 1.4 (lines 141–143); open problem 4 in §10 (line 900).
- **Remark 4(b) and §7 item 2** (false): omitted.
- **Remark 5.4(2)** (off by 3.6·10⁻⁷): Remark 8.3 `rem:tradeoff` (line 858) states the gain ≈ 3.6·10⁻⁷ at s ≈ 1/2 + 1.3·10⁻⁴ (`code/tradeoff.txt`).
- **Explicit degree 2128**: Corollary 1.3 (lines 121–128), its proof (line 829 ff.), abstract, Table 3.
- **Southern-cap ovals for m′ odd come from cells with h < 0**: proof of Proposition 7.5 `prop:caps` (line 798). It now says how to flip the sign of (A, a) (A1 O4, A2 O6).
- **Local band gradient γ ≤ 2.1εnE(p_ij)**: Lemma 6.3 `lem:gradband` (line 655) and Remark 6.4.

## Flagged items

1. **Rewritten or added arguments.** No target verifier saw these in this form; both paper audits re-derived them.
   - Lemma T is presented through a general certification scheme: Lemma 5.1, Definition 5.2 (octagons), Proposition 5.3 with conditions (K1)–(K5), Lemma 5.4 (slope lemma). The band and cap conditions are repackaged as (B0)–(B4) and (C0)–(C6) (§§5–7).
   - Closed forms for S(θ) and G_μ(θ) were added (Lemma 4.12). They are checked against quadrature in `code/constants.txt` and by interval Riemann sums in `code/certify_intervals.txt`.
   - The argument that the count exceeds m(m+1) for every n ≥ 2128 is written here (§8): equivalence with ⌈ρ_n⁻⌉ ≥ 16, monotonicity of ρ_n⁻, and the check at 2128.
   - Monotonicity of the (C0)–(C6) ratios (Lemma 7.1): the (C4) ratio is written exactly as 8√π V_c²(1/s̲ + 784 n r_c)² Λ_n / q^{1/2}, a product of nonincreasing factors.
   - Corollary 1.2 is stated as a liminf along n ∈ 28ℕ, because the O(n^{3/2}) error is uniform only for fixed η.
   - The proofs of Proposition 1.5 and Theorem 1.4 are rewritten from `blind_reconstruction.md`: a counting lemma for closed topological discs via invariance of domain (Lemma 2.2), Lemma 3.1 (no small nodal domains) and Lemma 3.2 (crossing lemma).
   - Lemma 4.4: the proof gives the factor (n + 2), and since revision 1 it says so; the statement keeps the audited (n + 4).
2. **Numerical items.**
   - **Now interval-certified:** every numerical inequality used in a proof (`code/certify_intervals.txt`; stated in §9).
     - The smallest margins are those of (C1): 0.99736… at (6188, 0.001) and 0.99212… at (2268, 0.002).
     - Audit 2's proposed §9 text and verdict call (2268, 0.002) the smallest margin, which is inaccurate; its own §C8 gives 0.26 %. The paper states both ratios (`REVISIONS.md` §6).
   - **Floating point only (30 or 40 digits), not used in any proof:** the remaining table entries, the scans up to n = 2·10⁵, and Remarks 8.2 and 8.3.
   - **Remark 8.2** (with η adapted to n, the count already exceeds m(m+1) at n = 2044, 2072, 2100) is labelled numerical in its title and first sentence. Its three instances are also confirmed in interval arithmetic in the supplementary part of `code/certify_intervals.txt`; the paper does not claim this.
   - **Remarks 8.3 and 8.4** are heuristic or numerical and are labelled as such. Remark 8.4 now says "numerically".
3. **Citations.** Both paper audits checked them against the sources.
   - **Leydold's thesis:** Theorem 1 on p. 63, its proof on pp. 63–64, and the Remark on p. 66 were checked by both audits. The band-construction credit now follows pp. 63–64 (A2 R2).
   - **Nazarov–Sodin quotation:** verbatim (both audits); the location is now pp. 22–23 (A2 O2).
   - **EJN quotation:** located in Remark 1.2 of [EJN07] (A1 O1, A2 O3).
   - **Badger–Jeznach quotation:** verbatim; the label inside it is now [Ley96], as in the source (A2 R3).
   - **Pleijel on closed surfaces, [BM82]** (new in revision 2, so not yet checked by the audits). The reviser checked the reference against its DOI metadata (Crossref) and against the article itself. Theorem II.7 (p. 524) is Pleijel's bound for compact Riemannian manifolds whose boundary may be empty, and the article gives γ(2) = 4/j₀² on p. 525.
   - **Pleijel improvements:**
     - Bourgain and Steinerberger were checked against their abstracts.
     - Donnelly was checked against the zbMATH review (A2 §B4). The paper now states his setting, relatively compact domains in complete Riemannian manifolds (A1 O2).
     - Bourgain's IMRN page range was confirmed by both audits.
   - **Remaining locators:**
     - Audit 2 checked DLMF 14.2.2, 14.5.1 and 14.10.5, Hatcher Thm 3.44, Gilbarg–Trudinger Thm 3.5 and Lemma 7.7, and Maehara 1984.
     - Audit 1 found the section-level citations correct: Zygmund, Hartman, Szegő and Courant–Hilbert.
     - All 13 DOIs and 6 arXiv identifiers resolve to the cited works. The 13th DOI, that of [BM82], was added and checked in revision 2.
4. **Placement of the mandated final sentence.** Following the repository convention (e.g. `paper/nodal-concentration`), it is the only line of an unnumbered Acknowledgments subsection placed just before the bibliography. It is the last line of the text, but the reference list follows it in the PDF. It is unchanged in revisions 1 and 2.

## Version 1.1 (2026-12-21 23:15 PT): credits only
- Current version: **1.1**, 23 pp., `main.tex` md5 333df31b5515f96588efdbf7353b0ab1, `main.pdf` md5 b0da10a69d1b33ffef52b15cad4e2cc0. Version 1 is revision 2 above (22 pp.).
- Added: the question for nodal domains is Problem 1 of the list of 1989, posed by V. I. Arnold (§1.1); Karpushkin's bounds for every n ≥ 2 and their form for
  components (§1.2; Russian Math. Surveys 57 (2002), Corollary, read in the original; Eremenko–Jakobson–Nadirashvili 2007, Remark 1.2). They do not
  change the asymptotic bounds quoted in the paper.
- Acknowledgment sentence replaced. Version and date on the first page.
- Results, proofs, `code/` and all numbers of sections, statements, equations and tables are those of version 1 (the label tables of the two builds agree).
- Build: four runs of pdflatex, no warnings, no undefined references, no overfull or underfull boxes.
- Status: **FINAL** (version 1 passed two independent paper audits; the new sentences were not read by the auditors). Old and new sentences:
  `REVISIONS.md` and `catalog/recheck/paper_credit_updates_A.md`.
