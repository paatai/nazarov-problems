# Status — paper/zygmund-union

- Target: zygmund-union (P005-Q3; problem N132). Nazarov's question whether the constant in Zygmund's theorem can depend only on
  μ(E) when Λ is a union of two spectra each satisfying (3.1), from *Local estimates for exponential polynomials and their
  applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3–66 (N93); quoted verbatim
  from the English draft `paper.tex` dated 28 December 1992 (archived copy of 22 March 2023 cited in the paper; read in `/tmp`,
  not saved in the repository), §3.4, lines 3778–3784, right after Theorem 3.6 and Corollary 3.7. **The question remains open**;
  the paper says so in the abstract, in §1.1, in §1.5 ("What remains open") and in §10.
- Paper: `main.tex` / `main.pdf`, **16 pp.**, "On Nazarov's question about unions of two Zygmund spectra", author line "Curated by
  Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata Ivanisvili", Creator and Producer empty. Three pdflatex
  passes, with no warnings, no undefined references and no over- or underfull boxes; auxiliary files removed with `latexmk -c`.
  The only mention of companies or software agents is the required last line before the bibliography. `main.tex` 630 lines
  (md5 5e65a451…), `main.pdf` md5 db063645… (revised version; audited version d7cbbd2c… / e5bccf15…, see `REVISIONS.md`).
- Written from `targets/zygmund-union/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`). Fixes F1–F7 of `audit_hostile.md` are applied: F1 in Proposition 3.4 by passing to a subset
  E′ ⊂ G_t with μ(E′) = m/2, so that only N(m/2), K(m/2) enter and no monotone envelope is needed; F2 in the proof of Theorem 1.3
  (c_* is a minimum over 1 ≤ ρ ≤ R + 2); F3 is Example 5.4; F4 in Theorem 1.7(b),(c) (ranks of spectral projections, δ_R(m) < m,
  finiteness for fixed E when δ_R(m) < β(m)); F5 in Theorem 1.7(e) (optimal constants 𝒞_{R,k}, not the proof bounds); F6 by
  naming the N93 input at each use (Theorem 1.4 in Lemma 2.4 for J ≥ 3; Corollary 3.5′ and its proof in Lemma 3.3 and
  Proposition 3.4; Theorem 3.6 only in Theorem 1.3 and Corollary 5.3; Corollary 1.4 has a direct proof without Theorem 3.6);
  F7 in Lemma 2.2. F8 is not needed: Lemma 6.1 uses a different exceptional set with #B ≤ 8LR. The essential spectrum is stated
  in the sharper form [μ − s, μ + s] of `blind_reconstruction.md` (B5), and Theorem 1.5 follows the blind mechanism (inner sets
  with at most k arcs; W itself, with P ≤ k partition arcs).

## Contents and status of the results
Numbering as in the compiled paper. "NEW AFAWCT" = new as far as we can tell.

| Item | Statement | Status |
|---|---|---|
| §1.1 | Nazarov's question, quoted verbatim (N93 §3.4, lines 3778–3784); weak form (W, fixed pair) and strong form (S, uniform over 𝒰_R) | as locked in `NOTE.md`; OPEN |
| Thm. 1.1, Lemma 4.1 | (W) for every pair Λ1, Λ2 ∈ 𝒵_R ⟺ (S); gluing of finite blocks D_j A_j with D_{j+1} = 2D_jL_j + 1 preserves R exactly | NEW AFAWCT (elementary); verified (A1.3 / B1) |
| Thm. 1.2, Lemma 5.1, Remark 5.2 | Λ inside J translates Γ + s_j of one Γ ∈ 𝒵_R: C(E, Λ) ≤ F_{R,J}(μ(E)), uniform in the shifts; clusters of size ≤ J, cross multiplicity N′ ≤ J²R, Hilbert–Schmidt remainder; explicit n ≤ 757R/m⁵ and log F_{R,2} ≤ BR²m^{−11} log(2R/m) | mechanism known (N93 §3.5 on the line; Kovrijkine's thesis §1.4.3, Lemma 5: consecutive shifts on the circle, constant depending on their number); uniformity in the shifts NEW AFAWCT; verified (A3 / B2); the explicit constants of Remark 5.2 were written for the paper |
| Thm. 1.3 | anchored unions: C(E, Λ1 ∪ Λ2) ≤ G_{R,K}(μ(E)) whenever K_φ ≤ K for some anchoring φ : Λ2 → Λ1 | NEW AFAWCT; verified (A4 with F2) |
| Cor. 1.4, Remark 5.5 | two q0-lacunary sequences in ℕ, any q0 > 1: bound H_{q0}(μ(E)); direct proof with R_0, K_0, R′(q0); nearest-point anchoring has K_φ ≤ 1 + log((3q0 − 1)/(q0 − 1))/log q0 | NEW AFAWCT (qualitative fixed-E version classical: Zygmund 1948, Mikheev); verified (A4′ / B3); Remark 5.5 elementary |
| Cor. 5.3 | at most T differences λ − λ′ with more than K representations ⟹ bound G_{R,K+RT} | NEW AFAWCT (elementary consequence of Thm. 1.3) |
| Example 5.4 | Λ1 = {N_k}, Λ2 = {N_k + j_k}: R(Λ_i) ≤ 1, K_φ ≤ 1, R(Λ1 ∪ Λ2) = ∞, not inside finitely many translates of any Zygmund set | as specified by F3; checked in `code/checks.txt` on 45 terms |
| Thm. 1.5, Remark 7.1 | every union Λ1 ∪ Λ2, Λ_i ∈ 𝒵_R, and every E = {Dx ∈ F} with F a union of ≤ k arcs: bound F^arc_{R,k}(μ(E)), uniform in the spectra and in D | NEW AFAWCT; verified (A6, A6-arc / B4); uses N93 Cor. 3.5′ and the structure of its proof (Lemma 3.3(ii)) |
| Thm. 1.6, Lemma 6.1, Remarks 6.2–6.3 | fixed E: σ_ess(T_E) ⊂ [μ(E) − s(E), μ(E) + s(E)], μ − s ≥ β(μ) > 0, ‖X_E‖_ess ≤ s(E); scale-L matching lemma (#B ≤ 8LR); sharpness for Λ1 = {4^j}, Λ2 = Λ1 + 1 and arcs; bad subspace of dimension ≤ 8LR for fixed E | NEW AFAWCT as stated; technique classical (Zygmund 1948); verified (A5 / B5, sharper form of B5) |
| Thm. 1.7, Remark 8.1 | (S) ⟺ (b) finite-codimension form ⟺ (c) uniform rank bound for large singular values of the cross compression ⟺ (d) distribution form ⟺ (e) sup_k 𝒞_{R,k}(m) < ∞; finite Λ suffice; for Λ ⊂ [a, a+N] the extremal sets are in 𝒜_N; (b) on ⋃_k 𝒜_k suffices | NEW AFAWCT (reformulations; (b) ⟹ (a) by Prop. 3.4); verified (Corollary A2, A7.1 / B6, with F1, F4, F5) |
| Lemmas 2.1–2.5, Remark 2.6 | elementary facts; Λ(4) bound ‖g‖₄⁴ ≤ (1 + R)‖g‖⁴ and C(E, Λ) ≤ 2 for μ(E) ≥ μ_R; bathtub bound s(E) ≤ sin(πm)/π, β(m) ≥ π²m³/12; Turán-type constants c_J(m) (N93 Thm. 1.4 for J ≥ 3); Hilbert–Schmidt lemma; qualitative finiteness via Mikheev's theorem as stated in N93 | standard or known, credited |
| Def. 3.1, Thm. 3.2, Lemma 3.3 | EP^n_loc; N93 Corollary 3.5′ (quoted); white-arc form from its proof (N93 lines 3521–3609, 3840–3876, with the correction in line 3876) | KNOWN, Nazarov; Lemma 3.3(ii) (free partition size P ≤ 1/(M_0τ)) read off the proof, checked against the draft by the hostile audit |
| Prop. 3.4, Remark 3.5 | Nazarov's expansion scheme: (N1) + (N2) ⟹ explicit bound | KNOWN in essence (N93 proof of Thm. 3.6, lines 4017–4262; Main lemma of Nazarov's 1995 preprint); credited |
| §9, Question 9.1, Table 1 | test case Λ1 = A Sidon, Λ2 = {a + i(a)}: open; numerics for Erdős–Turán sets A_p (p ≤ 31, m = 1/4 and 1/2), consistent with the progression bounds (B1), (B2) | Question 9.1 OPEN; numerics are evidence only (`code/smallest_case.py`, `code/smallest_case.txt`); at m = 1/4, 38 of the 40 values are attained by preimages {dx ∈ F} of at most three arcs, covered uniformly by Thm. 1.5 |
| §10 | question open in both forms; what a counterexample must look like | — |

## Numerics and checks (evidence only)
- `code/smallest_case.py` → `code/smallest_case.txt` (about 2 min, one thread, fixed seeds 1 and 2026; reproduced byte for byte):
  exact Gram matrices for sets E = {x : dx mod 1 ∈ F}, F a union of 2^15 cells, with χ̂_E(r) = χ̂_F(r/d)·[d | r].
  - Alternating minimization starts from an arc, a random set and four sublevel sets, and from the periodized arcs
    {x : dx mod 1 ∈ [0, m)} for the ten best positive differences d of S. Each periodized arc is used exactly, with the alternation
    inside the preimage sets (residue classes mod d), and as a grid set with d = 1.
  - Local searches over the displacements and over single sets; their final configurations are evaluated again from the
    periodized arcs.
  - Each reported value is min(value found, v_l) for the longest l-term progression in the set (bounds (B1), (B2) from
    Lemma 2.1(a),(c) and Remark 6.2; ≤ β(m) is asserted). The minimum changes no printed digit.
  - Reproduces Table 1, the m = 1/2 ranges (rounded outward) and the progression values (l = 2 agrees with β(1/4) to five
    digits), and prints the configurations found.
- `code/checks.py` → `code/checks.txt` (all pass, about 2 s): constants (1 − sinc x ≥ min(x², 1)/12, β(m) ≥ π²m³/12,
  (K_0/(K_0 − 1))² ≤ q0, 73728/π⁴ < 757); Lemma 2.2; Lemma 2.3(a), Lemma 6.1(c), Remark 6.2 with exact Fourier coefficients of
  unions of arcs; Lemma 4.1; Example 5.4; cluster counts of Theorems 1.2 and 1.3; Corollary 5.3; Corollary 1.4 and Remark 5.5 for
  q0 ∈ {1.05, 1.3, 2, 3}; Lemma 6.1(a),(b); Steps 2–3 of Theorem 1.5; the component count of extremal sets in Theorem 1.7.

## References
Nine items, bibliographic data checked (sources in `/tmp`, not in the repository): [BD] Collect. Math. 2006, Vol. Extra, 1–36
(zbMATH 1107.30021); [ET] J. London Math. Soc. 16 (1941), no. 4, 212–215 (zbMATH; issue from Crossref); [HJ] Ergebnisse (3) 28,
Berlin, 1994 (zbMATH 0827.42001; publisher omitted); [Ko] O. E. Kovrijkine, Ph.D. thesis, California Institute of Technology,
Pasadena, 2000, DOI 10.7907/0p2k-ah86 (title page of the scanned thesis; DataCite record "Kovrijkine, Oleg E."; §1.4.3, Lemma 5
read in a partly legible OCR text); [Mi] Mikheev, Mat. Sb. 98 (1975), no. 4, 538–563 (from Nazarov's bibliography, ref. 4 of N93)
and Math. USSR-Sb. 27 (1975), no. 4, 481–502 (zbMATH 0371.42006; issue from Crossref, DOI 10.1070/SM1975v027n04ABEH002525); the paper itself
was not inspected, its theorem is used only as stated in N93, lines 3724–3735; [Na1] Algebra i Analiz 5 (1993), no. 4, 3–66
(zbMATH 0801.42001) and St. Petersburg Math. J. 5 (1994), no. 4, 663–717 (zbMATH record of the translation, and Kovrijkine's
bibliography), locations by line number of the archived `paper.tex` (archive timestamp 20230322034253 verified); [Na2] preprint
1995, title and year from `logp.tex` and the author's preprint page (archive timestamp 20230322021940 verified); [Sa] Sartori,
Comm. Math. Phys. 402 (2023), no. 2, 1513–1549 (zbMATH 1528.42012; Theorem 4.3 and Appendix A read); [Zy] Ann. Soc. Polon. Math.
21 (1948), 52–69 (zbMATH 0032.06301). The printed translation of N93 was not compared with the draft (no page numbers are used).

## Status
**FINAL** (passed two independent paper audits; both re-reviews PASS on main.tex md5 5e65a451…, main.pdf md5 db063645…; `REVISIONS.md`).

## Audits
- 2026-12-06 18:52 PT: paper audit 1 (bc-75a25a7a…) and paper audit 2 (bc-451ea748…) launched. Statements beyond the verified list get blind checks:
  audit 1 re-derives the sharpness claims of Remarks 6.2–6.3 (and checks the explicit constants of Remark 5.2); audit 2 re-derives the direct proof
  of Corollary 1.4 and the anchoring bound of Remark 5.5 (and checks Example 5.4, Corollary 5.3) before reading the paper's arguments.
- 2026-12-06 19:29 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS** — no mathematical error; Nazarov citations, quotation,
  attribution, references, build, metadata and both code reruns fine; blind check of Remarks 6.2–6.3 and the constants of Remark 5.2 done. Required:
  R1 (§9, l. 566–590, `code/smallest_case.py`): the numerical search never starts from sets {x : dx mod 1 ∈ I}; by Lemma 2.1 and Remark 6.2 any two
  frequencies give ≤ β(m) and an l-term progression gives ≤ its progression value, and several Table 1 entries exceed these bounds (e.g. A₁₇ ∪ (A₁₇+1)
  contains 36, 206, 376, 546, so its value is ≤ 7.3·10⁻⁵, not 4.4·10⁻³) — rerun with these starts, regenerate Table 1, the m = 1/2 ranges and l. 588,
  delete 'increase slowly with p', reword 'check of the method'; R2 (l. 594): 'explicit' contradicts l. 371 (B_ρ unknown) — reword.
- 2026-12-06 19:29 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — every proof re-derived; Nazarov's hypotheses met;
  its own derivations of Corollary 1.4 and Remark 5.5 (blind) agree; quotation verbatim; openness stated clearly; references, build, metadata, code fine.
  Required: R1 (l. 586) \sci{3.4}{6} → \sci{3.3}{6} (computed 3.348·10⁻⁶). Optional O1–O10 (e.g. round the l. 588 intervals outward; restrict
  Remark 5.2(1) to J ≥ 3 with an example).
- 2026-12-06 20:12 PT: revisions applied (`REVISIONS.md`): audit 1 R1 (periodized-arc starts, reported values min(search, v_l), rerun with fixed seeds; Table 1 entries decreased or stayed the same, configurations unchanged; trend sentence deleted, l. 586–590 rewritten) and R2; audit 2 R1 (3.3·10⁻⁶); optional audit 1 O1, O3, O5 ([Ko] DOI), O6 and audit 2 O1–O7, O9, O10 applied, audit 1 O2, O5 ([BD] volume) and audit 2 O8 declined (O4 needs no change); `main.tex` 630 lines (md5 5e65a451…), `main.pdf` 16 pp. (md5 db063645…), clean three-pass build.
- 2026-12-06 20:29 PT: paper audit 2 re-review (round 1, md5 5e65a451…): **PASS** — its R1 and optional edits correct (incl. Remark 5.2(1) for J ≤ 2 vs J ≥ 3 and the outward-rounded l. 588 intervals); its rerun of `smallest_case.py` matches the committed output byte for byte; all 80 regenerated values respect the progression bounds; no new claims; clean build, PDF current, metadata fine. Optional note (l. 566 understates the effort used to compute v_l) not applied, to keep the audited version. Paper audit 1 re-review pending.
- 2026-12-06 20:30 PT: paper audit 1 re-review (round 1, md5 5e65a451…): **PASS** — its rerun of `smallest_case.py` reproduces the committed output byte for byte and Table 1 matches; an independent closed-form check shows all 80 entries respect β(m) and the progression bounds; R1, R2 and audit 2's items (incl. Remark 5.2(1)) correctly applied; clean build, PDF current, metadata correct. Status: **FINAL** (passed two independent paper audits).
