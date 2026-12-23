# Status — paper/respectable-interior

- Target: respectable-interior (P045-Q1; problem N152). Question of Baratchart, Nazarov and Peller, *Analytic approximation
  of matrix functions in L^p*, J. Approx. Theory 158 (2009), no. 2, 242–278, arXiv:0805.4366: the Remark closing §5
  (page 24 of arXiv:0805.4366v1), quoted verbatim in §1.1 of the paper (checked word by word against the v1 text in
  `data/pdf/`, git-ignored). The paper notes that the last sentence is garbled as printed and states how it reads it. Both
  questions ("nonempty interior in L^p(M_{m,n})?", "is diag(z̄,0) interior?") are **answered negatively** for m, n ≥ 2 and
  2 ≤ p < ∞ (Corollary B).
- Paper: `main.tex` / `main.pdf`, **16 pp.**, "Weird matrix functions are dense in L^p: on a question of Baratchart, Nazarov
  and Peller". Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. Three pdflatex passes, with no warnings, no undefined references and no over- or
  underfull boxes; auxiliary files removed. The only mention of companies or software agents is the required last line
  before the bibliography. `main.tex` 819 lines (md5 bc7af58d…), `main.pdf` md5 afcd0153… (audited version: 16aa988f…, d134a560…; changes in `REVISIONS.md`).
- Written from `targets/respectable-interior/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`, `code_A/`, `code_audit/`). Fixes 1–3 of `audit_hostile.md` are applied: Fix 1 is Remark 3.4
  (general automorphisms reduced to φ_r by rotations; only φ_r is used); Fix 2 is the proof of Corollary B(ii)
  (R_p ∪ H^p = {h = d} is the complement of the open dense weird set); Fix 3 is Corollary 6.3 (any best approximant, any
  m × n, invariance by Lemma 2.1(b)). The literature section follows `audit_hostile.md` §4. The three-term Hölder argument
  of `blind_reconstruction.md` is included as a sketch (Remark 4.10); the main proof keeps the two-frame lemma
  (Lemma 4.4), which also gives the exact limits.

## Contents and status of the results
Numbering as in the compiled paper.

| Item | Statement | Status |
|---|---|---|
| Lemma 2.1 | duality, invariance under H^p, h ≤ d, Lipschitz bounds (weird set open), compactness of H_Φ with weak / weak-* limits (q = ∞ included), maximizing vectors | known [BNP (4.1), Lemmas 4.1, 4.3, Cor. 4.2]; short proofs included because p = 2 is needed |
| Lemma 2.2 | W ⊕ 0 and constant unitaries preserve h and d | elementary |
| Thms. 2.3, 2.4 | [BNP, Thm. 4.4 (iii)⇒(i)], [BNP, Thm. 6.1] | KNOWN, cited; p = 2 adjustment checked; used only in Theorem C and §§7–8, **not** in Theorem A or Corollary B |
| Thm. 2.5 | BNP's U (their Lemma 5.2 + Thm. 5.4) is p-badly approximable and weird for **every** p ∈ [2, ∞); d_U = 1, Θ_U = zQ dual extremal of rank 2 | KNOWN, credited; the two additions (p = 2 maximizing vector by weak-* compactness, Lemma 2.1(e); tr(BC) ≡ 1 forces C = I for every constant C) and the implicit step F = ff*A⁻¹ ∈ H^∞ are written out and credited as additions; verified |
| Lemmas 3.1–3.2, Prop. 3.3, Remark 3.4 | Möbius covariance: V_r preserves L^p norm, H^p, h, d, the weird set, R_p, p-badly approximable functions; V^#_r preserves H^{p'}_0 and the pairing; general automorphisms via rotations (Fix 1) | standard ingredients [Fo]; verified (`AUDIT.md`, `audit_hostile.md`); identities also checked numerically (`transport_check.txt`, errors ≤ 6.3e-13) |
| Def. 4.1, Lemmas 4.2–4.4 | concentration, weak nullity and norm splitting; two-frame lemma ‖f‖^t + ‖g‖^t ≤ liminf ‖f_k‖^t (replaces Brezis–Lieb) | NEW as far as we can tell (elementary); verified |
| Props. 4.5–4.7, Thm. 4.8 | decoupling: d^p → d_Φ^p + ε^p d_W^p (all p); limsup h^p ≤ h_Φ^p + ε^p h_W^p (all p, including p = 2, q = ∞); equality of the limit for p > 2 | NEW as far as we can tell; verified |
| Remark 4.9 | p = 2 lower bound for h not claimed | — |
| Remark 4.10 | three-term Hölder route (from `blind_reconstruction.md`), sketch only, not used | sketch; see beyond-verified list |
| **Theorem A** (§5) | W weird, Φ arbitrary, ε > 0 ⟹ Φ + εV_rW weird for r close to 1; ‖εV_rW‖_p = ε‖W‖_p | NEW as far as we can tell; verified |
| **Corollary B** (§5) | m, n ≥ 2, 2 ≤ p < ∞: (i) weird functions open and dense; (ii) R_p nowhere dense, empty interior (Fix 2); (iii) Φ₀ = diag(z̄,0) respectable and p-badly approximable but not interior: Φ₀ + εV_r(U ⊕ 0) weird, at L^p-distance exactly ε | NEW as far as we can tell; verified; answers the BNP question negatively |
| Remark 5.1 | the perturbation has L^∞ norm ε((1+r)/(1−r))^{1/p}; limiting gap (ε^p/p)(1 − h_U^p) + O(ε^{2p}) for p > 2 | elementary |
| Remark 5.2 | regularly approximable functions are nowhere dense | immediate from [BNP, Thm. 4.4] and Corollary B; see beyond-verified list |
| Lemmas 6.1–6.2, **Theorem C** | p-badly approximable weird ⟹ s₀ = s₁ a.e. ⟹ ‖Φ(ζ) − Φ₀(ζ)‖ ≥ ½ a.e.; radius ½ in the first assertion of the BNP Remark | target's Prop. 5.1 with matrix Lemma 5.0; NEW as far as we can tell; verified |
| Remark after Thm. C, §10 item 2 | the optimal radius ρ* satisfies ½ ≤ ρ* ≤ 1 (upper bound from t(U ⊕ 0), t → 0) | upper bound new in the paper (one line); see beyond-verified list |
| Corollary 6.3 | weird X with ‖X − Φ₀‖_p ≤ ½ − δ ⟹ every best approximant has ‖Q‖_p ≥ δ (Fix 3) | verified (with Fix 3) |
| Remark 6.4 | 0 is an almost best approximant of Φ₀ + εV_r(U ⊕ 0) but far from every best approximant | elementary; see beyond-verified list |
| Lemma 7.1, **Prop. 7.2**, Remark 7.3 | order > k (via I_k ⊗ Φ): open, and dense if nonempty; U ⊕ 0 has order exactly 2 | target's Prop. 6.1; **beyond the verified list, needs a blind check by the paper audits** |
| Question 8.1, **Prop. 8.2** | L^∞ question stated as open; for 2 × 2 p-badly approximable weird G: ‖G − (Φ₀ − Q)‖_∞ ≥ ½ ess inf ‖G(·)‖ for all Q ∈ H^p | target's Prop. 7.1; **beyond the verified list, needs a blind check by the paper audits** |
| Lemma 9.1, **Prop. 9.2** | block inequality h_{diag(Ψ₁,Ψ₂)} ≤ (h₁^p + h₂^p)^{1/p}; block family diag(V_{−r}z̄, εU) ∈ M₃: h ≤ (1 + ε^p h_U^p)^{1/p}, d ≥ Λ(r) → (1 + ε^p)^{1/p} (a second proof of Corollary B(iii) for m, n ≥ 3; the sufficient condition Λ(r) > T, hence an admissible r₀, is given by h_U and one-dimensional integrals) | new in the paper; **beyond the verified list, needs a blind check by the paper audits** |
| §9 numerics, Tables 1–3 | 1 − h_U ≤ 1 − h_asc, which is between 0.004 and 0.024 (three parameter pairs, p = 2.5…8); transition respectable → weird along Φ₀ + εV_sU, p = 4 (weird-looking for r ≥ 0.9, i.e. s ≥ 0.9945); block family crossing 1 − r₀ ≈ 1.5e-5 … 2.6e-4 | **evidence only**, stated as such; not used in any proof |
| §10 | open questions: L^∞ topology; optimal radius ρ* ∈ [½, 1]; explicit r₀; order > 2 for n ≥ 3; p = 2 Hankel limit | — |

## Beyond the verified list (needs a blind check by the paper audits)
Complete proofs are in the paper, but these statements are not covered by `AUDIT.md` / `audit_hostile.md` /
`blind_reconstruction.md` as written:
1. Lemma 7.1 and Proposition 7.2 (functions of order > k: open, dense if nonempty), and Remark 7.3 (U ⊕ 0 has order exactly 2).
2. Proposition 8.2 (partial L^∞ result for 2 × 2) and the discussion after it.
3. Lemma 9.1 and Proposition 9.2 (block inequality and block-diagonal family).
4. The bound ρ* ≤ 1 (remark after Theorem C, §10 item 2), Remark 6.4 (almost best vs best approximants), Remark 5.2
   (regularly approximable functions nowhere dense): short consequences, written for the paper.
5. Remark 4.10: a sketch only (from `blind_reconstruction.md`), explicitly not used.

## Code (`code/`, Python 3 + NumPy/SciPy, single thread, all files < 10 kB; evidence only)
- `bnp_weird.py`: module (U by block-Toeplitz Cholesky factorization; Hankel ascent; dual and primal distance bounds).
- `transport_check.py` → `transport_check.txt` (≈ 2 s): identities of Lemmas 3.1–3.2 and Prop. 3.3, max error 6.3e-13.
- `weird_U.py` → `weird_U.txt` (≈ 3 s): Table 1; residuals ≤ 2.2e-13; K = 96 and K = 192 agree.
- `family_2x2.py` → `family_2x2.txt` (≈ 13 min): Table 2.
- `focus_r090.py` → `focus_r090.txt` (≈ 2 min): r = 0.9, ε = 1, 16 starts × K ∈ {600, 900}: all h_asc = 1.283547 < d_dual = 1.283742.
- `block_family.py` → `block_family.txt` (< 1 min): Table 3.
Revision (audit 1 R3): `weird_U.py`, `block_family.py`, `family_2x2.py` and `focus_r090.py` now set `OMP_NUM_THREADS` and
`OPENBLAS_NUM_THREADS` before importing NumPy, as `transport_check.py` already did. All five programs were then re-run, each
on one core. Every number of the committed outputs is reproduced (only wall-clock timings differ), so the outputs are unchanged.

## References
Twelve items; bibliographic data (authors, title, journal, volume, issue, pages, year) re-checked against OpenAlex on
2026-12-07: [BNP] JAT 158(2) 242–278, doi 10.1016/j.jat.2008.08.009; [BS] JFA 191(1) 52–122; [Be] JAT 174 113–120;
[BL] PAMS 88(3) 486–490; [CLY] Trans. LMS 8(1) 299–412; [Co] JFA 257(3) 659–682; [Fo] Canad. J. Math. 16 721–728;
[Li] Ann. IHP Anal. Non Linéaire 1(2) 109–145; [Ne] Ann. of Math. 65 153–162; [Pe] Springer Monographs in Math., 2003;
[Pr] JAT 116(2) 380–396; [WM] Acta Math. 98 111–150. BNP locations (Remark at the end of §5, p. 24; Lemmas 4.1, 4.3,
4.6, 5.1–5.3; Thms. 4.4, 5.4, 6.1; Cor. 2.2; Definition after Thm. 6.6; p. 3 on p = 2) refer to arXiv v1 (checked against
the local v1 copy). Literature statement ("new as far as we can tell"; six citing works, three of them on scalar or other
topics; "weird"/"respectable" only in BNP and CLY) follows `audit_hostile.md` §4.

## Unresolved
- The L^∞-topology question (Question 8.1) is open; the perturbations of Corollary B are small in L^p but large in L^∞.
- Optimal radius ρ* ∈ [½, 1]; explicit r₀ in Theorem A; existence of order > 2 for n ≥ 3; the p = 2 limit of h.

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 bc7af58d…, main.pdf md5 afcd0153…).
Both paper audits returned PASS WITH MINOR REVISIONS with no mathematical error. All required changes are applied (audit 1 R1–R3, audit 2 R1–R2). Of the optional suggestions, audit 1
S3–S7, S9, S10 and part of S8, and audit 2 O1 and O3–O7 are applied. Audit 1 S1, S2 and S8 for Q, and audit 2 O2, O8 and O9
are declined. `REVISIONS.md` gives the details and the reasons.

## Audits
- 2026-12-06 22:34 PT: paper audit 1 (bc-c7298059…) and paper audit 2 (bc-b9e02b9d…) launched (time box ~2.5 h). Blind checks of the statements beyond the
  verified list: audit 1 re-derives Lemma 7.1 / Prop. 7.2 / Remark 7.3 (order > k) and Prop. 8.2 (L^∞ partial result); audit 2 re-derives Lemma 9.1 / Prop. 9.2
  (block family) and gives a second reading of Props. 7.2, 8.2.
- 2026-12-06 23:00 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — main line re-derived with no mathematical error (Möbius
  covariance, the distance and Hankel-norm limits, Theorems A and C, Corollary B); build, metadata, references and BNP credit fine; `block_family.py`,
  `family_2x2.py` reproduce. Beyond the list, all VALID: Lemma 9.1 and Prop. 9.2 (its advance derivations match), Props. 7.2 and 8.2 (second reading), ρ* ≤ 1,
  Remarks 4.10, 5.2, 6.4. Required: R1 (l. 121, 717) 'the threshold r₀' → 'an admissible value of r₀' (Prop. 9.2 gives only a sufficient condition); R2
  (l. 751, 771) Λ(r) is a maximum over a/b built from one-dimensional integrals, not 'a one-dimensional integral'. Paper audit 1 pending.
- 2026-12-06 23:10 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS** — no mathematical error; build, metadata, quotation, references fine.
  Beyond the list (blind): Lemma 7.1, Prop. 7.2, Remark 7.3 VALID; Prop. 8.2 VALID (an orthogonality argument would improve its constant from 1/2 to 1, which
  appears sharp numerically — a new claim, not to be added without checks). Required: R1 (abstract, l. 53) the Hankel norm is said to decouple as an ℓ^p sum,
  but for p = 2 only the upper bound is proved; R2 (Remark 5.2, l. 548) BNP Theorem 4.4 applies only to Φ ∉ H^p; R3 (§9, l. 671) 'runs on one core' is false
  (four programs import NumPy before setting the thread variables).
- 2026-12-06 23:33 PT: revisions applied (`REVISIONS.md`), with all required items done. Audit 1: R1 (abstract: distance limit for every p, Hankel-norm limit
  for p > 2, only the upper bound for p = 2); R2 (Remark 5.2: BNP Theorem 4.4 for Φ ∉ H^p); R3 (the four programs set the thread variables before importing
  NumPy; all five re-run on one core; every number reproduced; outputs unchanged). Audit 2: R1 (l. 121, 717: an admissible value of r₀); R2 (l. 751, 771: Λ(r)
  is built from one-dimensional integrals). Optional items applied: audit 1 S3–S7, S9, S10 and S8 for (a, b); audit 2 O1, O3–O7. Declined: audit 1 S1 (constant 1
  in Prop. 8.2, a new claim), S2 and S8 for Q; audit 2 O2, O8, O9. `main.tex` 819 lines, md5 bc7af58d…; `main.pdf` md5 afcd0153…, 16 pp. Awaiting confirmation
  by both auditors.
- 2026-12-06 23:56 PT: paper audit 2 re-review (round 1, main.tex md5 bc7af58d…): **PASS** — all five required changes (its R1–R2, audit 1's R1–R3) applied correctly and completely, none of the issues recurs elsewhere; applied optional changes correct, no unconditional claim added; declined items soundly reasoned; clean three-pass build, committed PDF matches a fresh build, metadata and writing rule fine; the thread fix verified (revised programs run single-threaded; all five reproduce every committed number on ≤ 2 cores). Three optional wording notes. Paper audit 1 re-review pending.
- 2026-12-06 23:57 PT: paper audit 1 re-review (round 1, main.tex md5 bc7af58d…): **PASS** — its R1–R3 and audit 2's R1–R2 applied correctly and completely; applied optional changes correct, no unconditional claim added; declined items soundly reasoned; clean three-pass build, committed PDF matches a rebuild (dates and document ID normalized), metadata and writing rule fine; all six programs run on one thread, the five that write output files reproduce the committed numbers. Status: **FINAL** (passed two independent paper audits).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 b0c3e5d9cabbd5188df261b7212845ed (before: bc7af58d49deeb668b170bf19b36c3f1), `main.pdf` 16 pages, md5 c5fdf2638735ad0571bafeab784a5bef (before: afcd015320de914d8ad439d66d4b49ce); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
