## Version 1.1 (20:49 PT, 22 December 2026): three questions of the paper have been answered since, and one claim of novelty was too broad; the paper stays FINAL

The abstract, Section 1.4, two places of Section 1.5, the text after Problem 1.4, Section 7.3 and the list of open problems now say what has been proved since this paper was written: Lemma U and with it the upper tail for the Bargmann–Fock field, and the second part of the question of Nazarov and Sodin (ensembles on compact manifolds). Problem N095 is solved; see the sheet. **Credit, narrowed:** Theorem 1.1 is new only if the covariance is not compactly supported. For compactly supported covariances it follows from the block argument of Rivera–Vanneuville and Beliaev–Muirhead–Rivera; the lower tail also follows from the lower-deviation half of the argument of Nazarov and Sodin (2009), see sheet N095, item (16). The lines below that call N095 partial, or Lemma U, the upper tail or Problem 1.4 open, are history.
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
15 pages. `main.tex` md5 `094ffdf8b0c0621ed9de67e99f02ee57`, `main.pdf` md5 `1278d83da51339a1485bd93719e99622`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `87725a17d170ddbcd372f846861b5e12`, `main.pdf` md5 `0cc476fdccb2345778677839826a2078`; its record follows.

# Status — paper/nodal-concentration-bf

- Target: nodal-concentration-bf (catalogue P100-Q3, problem N095): Nazarov–Sodin, exponential concentration of the number of
  nodal components for Gaussian fields that are not eigenfunction fields.
- Source of the question: Nazarov–Sodin, "Asymptotic laws for the spatial distribution and the number of connected components of
  zero sets of Gaussian random functions", arXiv:1507.02017 v1, §1.6.3 (in §1.6 "Pertinent works"), pp. 14–15
  (`data/src/P100/main.tex` lines 864–881, `data/pdf/P100.txt` lines 664–681). Quoted verbatim in §1.1 (citation keys of the
  source replaced by ours; "Theorem 1" is the source's `\ref{thm:Euclid-version}` as rendered in the arXiv PDF).
- Result: the lower tail at speed R² for planar white-noise fields F = q∗W with (W1)–(W3), including the Bargmann–Fock
  field, for which this speed is optimal (Proposition 1.2); previously e^{−c₀R} (Rivera–Vanneuville Thm 1.4) and e^{−γR}
  for every γ (Beliaev–Muirhead–Rivera Cor. 1.6) for Bargmann–Fock. Also a necessary condition for the upper tail (finite
  range) and the upper tail for Bargmann–Fock conditional on Lemma U. Verified upstream in
  `targets/nodal-concentration-bf/AUDIT.md`: hostile audit VALID WITH FIXES (all minor), blind reconstruction level 1 VALID
  for L1–L3; coordinator's verdict VERIFIED for Theorem 1, Propositions 5 and 6; N095 PARTIAL.
- Scope (stated in the abstract, §1.5 "Scope" and §8): only the lower tail (L) is proved. The upper tail (U) is open for every
  planar non-eigenfunction field; Theorem 1.5 is conditional on Lemma U (for the Bargmann–Fock field: joint exponential
  moments of the numbers of components in unit boxes and of zeros on their edges), which is stated as an open problem
  (Problem 1.4). Part (b) of the question (non-eigenfunction ensembles on compact manifolds, e.g. Kostlan's ensemble) is not
  addressed. Dimensions m ≥ 3, other levels and long-range fields are not treated; c(ε) is not explicit.
- Paper: `main.tex` / `main.pdf` (**15 pp.**, amsart 11pt), "The lower tail of the number of nodal components of planar Gaussian
  fields at the optimal speed". Author line "Curated by Paata Ivanisvili" (`\NoCaseChange`), pdfauthor set, Creator/Producer
  empty. The required acknowledgment line is the last line before the bibliography; it is the only place in the paper and in
  this file where such names occur. No code and no numerics in this paper.
- Build (revision 1): `main.tex` built in a scratch directory with four pdflatex passes (stable; `main.out` unchanged);
  final log clean (no errors, warnings, overfull/underfull boxes or undefined references); only `main.pdf` copied back, no
  auxiliary files in the paper directory.
- **Note of 21 December 2026, 17:52 PT:** Lemma U (Problem 1.4) is proved in `paper/nodal-upper-tail-plane`, Theorem 1.6. A note after Problem 1.4 and one reference were added; nothing else was changed. md5 now: `main.tex` e66b191c7bde5b65f8fa034cf3c8c01b, `main.pdf` cf0b18ee503e0562a517b2bf445e67e1; 15 pages.
- md5 (revision 1): `main.tex` 9ede8b96cc6fcb7e975ad9abe65bcd42, `main.pdf` d4c7d2e15d676fcd7b5b940cf0d77aaa; 15 pages.
- md5 of the audited draft (commit 66f34a7): `main.tex` 2386e815ca4bb25d8eefd7e793c85f60, `main.pdf`
  691c5282280bad2b0f6436494ba4b394; 15 pages.
- Revision 1: every change, with location, old and new text, and the declined suggestions with reasons, is listed in
  `REVISIONS.md`. A word diff against commit 66f34a7 shows no other change.
- Status: **FINAL** (passed two independent paper audits; both re-reviews of revision 1 PASS on `main.tex` md5 9ede8b96…, `main.pdf`
  md5 d4c7d2e1…, 15 pp.). Credit as recorded in `targets/nodal-concentration-bf/AUDIT.md`: Theorem 1.1 (lower tail at speed R²) new as far
  as we can tell, by the mechanism of Basu–Dembo–Feldheim–Zeitouni transferred to the plane; Proposition 1.2 (optimality of the speed for
  Bargmann–Fock) and Proposition 1.3 verified; Theorem 1.5 conditional on Lemma U (Problem 1.4, open); N095 PARTIAL. Marked final
  2026-12-08 11:11 PT. (History: revision 1 was awaiting confirmation by both paper auditors; both re-reviews returned PASS.)

## Contents (15 pages)
1. Introduction: the question (NS16 Theorem 1 quoted; verbatim quote of §1.6.3, with a note on how its references are
   rendered; Question (a)/(b); split into (L) and (U));
   the fields (W1)–(W3), Bargmann–Fock; results (Theorem 1.1, Proposition 1.2, Proposition 1.3, Problem 1.4 = Lemma U,
   Theorem 1.5 conditional); known results and credit (BDFZ mechanism, RV19 Thm 1.4, BMR20 Cor. 1.6, McAuley, NS09, Roz17,
   LP26, the project's paper Iva26); Scope; organization.
2. Preliminaries: white noise and truncation (Lemma 2.1), NS input (Lemma 2.2), Morrey (Lemma 2.3), remainder (Lemma 2.4),
   Borell–TIS (2.2), Hoeffding, Hölder–Hoeffding (Lemma 2.5), convex geometry (Lemma 2.6).
3. Stability (Lemma 3.1) and counting consequences (Corollary 3.2: locality, superadditivity, lower semicontinuity,
   measurability).
4. Few boxes where the remainder is large (Lemmas 4.1, 4.2).
5. Proof of Theorem 1.1 (Proposition 5.1, Remark 5.2).
6. Proof of Proposition 1.2 (Remark 6.1).
7. Upper tail: proof of Proposition 1.3 (§7.1), proof of Theorem 1.5 conditional on Lemma U (§7.2), heuristics on Lemma U
   (§7.3, explicitly not used).
8. Open problems (upper tail; part (b) not addressed; higher dimensions and levels; constants); acknowledgments; 20 references.

## Results and their sources
Constructor numbering refers to `targets/nodal-concentration-bf/constructor_A.md`; L1–L3 and Lemmas S, P, L, G to
`blind_reconstruction.md`; F-items and §-numbers of the hostile audit to `audit_hostile.md`. Both paper audits re-derived
every statement and proof below and found no mathematical error or gap; revision 1 changes none of them.

| Paper | Statement | Source | Status |
|---|---|---|---|
| Theorem 1.1 | (W1)–(W3): P{N_S(R;F) < (ν−ε) vol S(R)} ≤ 2e^{−c vol S(R)} for R ≥ R₀, c = c(ε,q); incl. Bargmann–Fock | Theorem 1; L1 | VERIFIED (hostile + blind), with the Lemma 1 repair |
| Proposition 1.2 | Bargmann–Fock: P{N_S(R;F) = 0} ≥ p₀^{vol S(R)+√2R per S+2π}, 0 < p₀ ≤ ½; speed R² optimal for 0 < ε < ν | Proposition 5; L2 | VERIFIED (hostile + blind) |
| Proposition 1.3 | supp q ⊂ {\|x\| ≤ a}: an upper tail C₁e^{−c₁R²} forces P{N(F;Λ°(0,1)) ≥ k} ≤ C′e^{−c′k} | Proposition 6; L3 (route used) | VERIFIED (hostile with fix + blind) |
| Problem 1.4 (Lemma U) | Bargmann–Fock: E exp(θ₀ Σ_{i∈I} T_i) ≤ C_U^{\|I\|} for all finite I | §7, Lemma U | OPEN (stated as an open problem) |
| Theorem 1.5 | assuming Lemma U, Bargmann–Fock: P{N_S(R;F) > (ν+ε) vol S(R)} ≤ 7e^{−c vol S(R)} | Theorem 2 | CONDITIONAL on Lemma U; upstream only a brief check (hostile §8); proof written out in full here and checked in full by both paper audits |
| Lemma 2.1 | C² versions, derivatives, locality of k∗W | §1 (standard) | standard; proof written out |
| Lemma 2.2 | (ρ1)–(ρ4), ν > 0, Σ positive definite, no singular zeros, P{Crit_μ ≠ ∅} → 0 | §1, (F1)–(F8) | VERIFIED (hostile (F1)–(F8)); ν > 0 argument simplified (see below) |
| Lemma 2.3 | Morrey on unit squares, C_M = 8 max{1, 2(3·2^{1/3}π)³} | hostile §3 (fix of Lemma 1) | new short proof |
| Lemma 2.4 | E sup_Q\|G_r\|⁴, E sup_Q\|∂_iG_r\|⁴ → 0 | Lemma 1 + hostile fix | VERIFIED with fix |
| Lemma 2.5 | Hölder–Hoeffding over residue classes | Lemma 3 | VERIFIED |
| Lemma 2.6 | inner parallel set, Steiner formula, tile counts | §1; L2 | standard; (a) sketched (coarea) |
| Lemma 3.1 | stability (flow box), only sup\|g\| enters | Lemma 2; Lemma S | VERIFIED (hostile + blind) |
| Corollary 3.2 | locality, superadditivity, lower semicontinuity, measurability | hostile item M; blind | new short proofs |
| Lemma 4.1 | few boxes with sup\|H\| ≥ μ (single Borell–TIS supremum, Schur test) | Lemma 4; Lemma G | VERIFIED (hostile + blind) |
| Lemma 4.2 | σ_H² ≤ σ_W² (needs β > 2), also for ∂_iG_r | Lemma 4 | VERIFIED; constants re-derived in the paper |
| Proposition 5.1 | E X ≥ (ν − 3η)s² for every r ≥ r₀ (choices s → M → μ → r₀) | Proposition 1; Lemmas P, L | VERIFIED (inherits the Lemma 1 fix) |
| Remark 5.2 | where the hypotheses are used; source of the speed R² | constructor/blind notes | remark |
| Remark 6.1 | Proposition 1.2 extends to fields with q∗q̃ ≥ 0 | new | short argument; not audited upstream; confirmed by both paper audits |

## Fixes and changes relative to the constructor's text
- Hostile Lemma 1 fix (gradient bound applied a Sobolev fact to a C¹ function): replaced by Morrey's W^{1,4} inequality on unit
  squares, Lemma 2.3, and fourth moments, Lemma 2.4; used in Proposition 5.1 step (4) and in (P4) of the proof of Theorem 1.5.
- Hostile measurability item M: all counts are taken in open squares; Corollary 3.2(c)–(d) (lower semicontinuity ⇒
  measurability) and the paragraph after it; measurability of T_i (edge zeros) in §7.2. This replaces the suggested
  closed-square limit argument.
- Hostile Proposition 6 fix (locality set for the closed square): §7.1 counts components in the open boxes Λ°(Dz,1), which are
  functions of F on the closed boxes Λ(Dz,1), hence 𝓕(Λ(Dz,1)+B̄(0,a))-measurable; D = 2a+2 separates these sets and the
  independence is spelled out. The proof follows the blind route L3 (many separated independent boxes) and does not use
  Theorem 1.1. Statement for the open unit square.
- Hostile wording fixes (§9): kernel vs covariance decay ("this class overlaps those of [RV19, BMR20]", §1.4); optimality only
  for Bargmann–Fock (abstract, Proposition 1.2, §1.3; §1.5 since revision 1); ν > 0 automatic (§1.2, Lemma 2.2(a)); ordered
  pairs in the fourth moment identity (Lemma 2.2(a)); the qualifier "conditional on Lemma U" wherever Theorem 1.5 is
  mentioned (abstract, §1.3, §1.5, §8; since revision 1 also §1.6 and the §7.2 heading).
- Credit to Basu–Dembo–Feldheim–Zeitouni (the mechanism is their one-dimensional lower-tail argument transferred to the plane):
  abstract and §1.4, with the three steps of their argument named and the new planar ingredients identified.
- Blind insights: only the sup norm of the remainder enters the speed-R² step (Lemma 3.1, Lemma 4.1, the sentence after
  Lemma 2.4, Remark 5.2(c)); the order of choices, δ before r, legitimate because Proposition 5.1 is uniform in r (proof of
  Theorem 1.1, explicit sentence); β > 2 used only in the Borell–TIS step (Remark 5.2(a)); Proposition 1.2 via
  P{min_{[0,1]²} F > 0}, Pitt and a Cameron–Martin shift (§6); the requirement ε < ν (Proposition 1.2, §1.3).
- Lemma 2.2(a): ν > 0 is derived from NS16 App. C.1 using that spt ρ has positive Lebesgue measure (ρ absolutely continuous and
  nonzero), so q ∈ L¹ is not needed there; consistent with the blind finding that β > 2 is used only once.
- Literature statements re-checked against the sources (arXiv TeX in /tmp, not saved in the repository): RV19 Theorem 1.4
  and its Conditions 1.10–1.11, BMR20 Corollary 1.6 and its Kostlan corollary, McAuley (arXiv:2601.04002) title and
  "Superpolynomial concentration" corollary, NS16 v1 reference [YR]; bibliographic data checked by DOI where available
  (NZ24: AIHP 60 (2024), no. 2, 1077–1089).

## Items flagged for the paper auditors (draft) and their outcome
1. Theorem 1.5 (conditional): the proof in §7.2 ((P1)–(P4), displays (7.1)–(7.4), seven exceptional events) was written out
   here for the first time in full. Outcome: checked in full by both audits, correct as a conditional proof.
2. Proposition 1.3: proof route differs from the constructor's (blind L3 instead of single box + Theorem 1); stated for the
   open unit square. Outcome: correct and independent of Theorem 1.1 (both audits).
3. Citation precision: GT01 Lemma 7.16, Sch14 §4.1, AT07 Theorem 2.1.1, NS16 numbering (Theorem 1; Lemmas 2–3; Lemma 6 in
   §5.3; App. A.9; App. C.1), NS09 Claim 4.2, Iva26 Lemma 3.1; the paraphrases of RV19, BMR20 and McAuley in §1.4. Outcome:
   correct, except that the RV19 quotation concerns the Kostlan polynomials (fixed: R1 = audit 2's fix 2), NS16 App. A.9 does
   not match its use (replaced by the Kolmogorov–Chentsov theorem: R4), and the Steiner locator is §4.2 of the 2nd edition
   (changed: O3 = audit 2's optional 3).
4. Lemma 2.6(a), coarea sketch. Outcome: correct (both audits); the suggested explicit concavity step (O2) was declined.
5. Lemma 2.3, the Morrey constant C_M ≈ 2.68·10⁴. Outcome: correct (both audits; audit 2 also numerically).
6. Remark 6.1. Outcome: correct (both audits).
7. §7.3, heuristics about Lemma U. Outcome: not used anywhere (both audits); its last sentence reworded (audit 2's
   optional 4).

## Items for the confirmation of revision 1
1. §8(2): audit 1's R2 text is used verbatim instead of audit 2's Required fix 4 (same correction; no corollary number;
   precise scope of the BMR20 bound). See `REVISIONS.md`, item 4.
2. Audit 1's O7 is adapted per entry ("Theorems are cited ..." for RV19, "Corollaries are cited ..." for BMR20), in the form
   used for NS09 and NS16 (`REVISIONS.md`, item 15).
3. Audit 1's O1 text for RV19 is applied verbatim; it does not spell out the derivative-decay part of RV19's Condition 1.11
   (`REVISIONS.md`, item 8).
4. Declined: audit 1 O2, O5 and the alternative text of R4; audit 2 optional 1, 2 and 5 (reasons in `REVISIONS.md`).

## Audits
- 2026-12-08 10:20 PT: paper written (15 pp., clean build); audited draft committed in 66f34a7 (`main.tex` 2386e815…,
  `main.pdf` 691c5282…).
- 2026-12-08 10:53 PT: paper audit 2 (`AUDIT_paper_2.md`, md5 8796bcdb580190058835dd055aa2b7da): **PASS WITH FIXES**, no
  mathematical error or gap; all results re-derived, Theorem 1.5 checked in full, bibliography checked against Crossref.
  Required fixes: (1) abstract: the Lemma U reduction is for the Bargmann–Fock field and involves the zeros on the edges;
  (2) §1.4: the RV19 quotation concerns the Kostlan polynomials; (3) §1.5: optimality only for the Bargmann–Fock field;
  (4) §8(2): the lower tail is open only at the natural rate, credit BMR20. Optional suggestions 1–5.
- 2026-12-08 10:55 PT: paper audit 1 (`AUDIT_paper_1.md`, md5 fc64bb2a1e4b94fec99de9d1ee1ad6b5): **PASS WITH FIXES**, no gap;
  all constants re-derived, novelty confirmed by an own literature search, bibliography and pinpoint citations checked.
  Required fixes: R1 (= audit 2's fix 2); R2 (§8(2), same sentence as audit 2's fix 4); R3 ("conditional on Lemma U" in §1.6
  and in the §7.2 heading); R4 (Kolmogorov–Chentsov instead of NS16 App. A.9 in Lemma 2.1). Optional suggestions O1–O7.
- 2026-12-08 11:00 PT: revision 1 applied (`REVISIONS.md`): all required fixes of both audits with the auditors' exact texts
  (R1 = fix 2 applied once; for §8(2) audit 1's R2 text); optional suggestions applied: audit 1 O1, O3 (= audit 2's
  optional 3), O4, O6, O7 (adapted per entry), audit 2's optional 4; declined: audit 1 O2, O5, R4's alternative text, audit 2's
  optional 1, 2, 5. Wording and citations only. Rebuilt in a scratch directory: 15 pp., clean log. Word diff against
  66f34a7: 13 lines changed, nothing else. New md5: `main.tex` 9ede8b96…, `main.pdf` d4c7d2e1…. (Then awaiting confirmation of
  revision 1 by both paper auditors.)
- 2026-12-08 11:09 PT: re-review of revision 1 by paper audit 2 (appendix of `AUDIT_paper_2.md`, file md5 now 9ebd1acd…): **PASS**. All
  four required fixes applied correctly (fix 4 through audit 1's R2 text); the other changes correct; clean build reproducing the committed
  PDF; md5 values match; no remaining required fix.
- 2026-12-08 11:10 PT: re-review of revision 1 by paper audit 1 (appendix of `AUDIT_paper_1.md`, file md5 now 0ec21f51…): **PASS**. All
  fixes of both audits correct; the applied optional texts accurate; nothing else changed; the build reproduces the committed PDF; md5
  values match; no remaining required fix. **FINAL.**

**Acknowledgments (22 December 2026, 00:26 PT).** The earlier acknowledgment sentence is replaced by the standard one, "The proofs in this paper were generated using Grok Bot using Grok Build." Nothing else changed. `main.tex` md5 87725a17d170ddbcd372f846861b5e12, `main.pdf` 15 pages, md5 0cc476fdccb2345778677839826a2078; four runs, clean log. The paper stays FINAL.
