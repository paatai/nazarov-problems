# Status — paper/nodal-concentration-bf

- Target: nodal-concentration-bf (catalogue P100-Q3, problem N095): Nazarov–Sodin, exponential concentration of the number of
  nodal components for Gaussian fields that are not eigenfunction fields.
- Source of the question: Nazarov–Sodin, "Asymptotic laws for the spatial distribution and the number of connected components of
  zero sets of Gaussian random functions", arXiv:1507.02017 v1, §1.6.3 (in §1.6 "Pertinent works"), pp. 14–15
  (`data/src/P100/main.tex` lines 864–881, `data/pdf/P100.txt` lines 664–681). Quoted verbatim in §1.1 (citation keys of the
  source replaced by ours; "Theorem 1" is the source's `\ref{thm:Euclid-version}` as rendered in the arXiv PDF).
- Result: the lower tail at the optimal speed R² for planar white-noise fields F = q∗W with (W1)–(W3), including the
  Bargmann–Fock field (previously e^{−c₀R}, Rivera–Vanneuville Thm 1.4, and e^{−γR} for every γ, Beliaev–Muirhead–Rivera
  Cor. 1.6); optimality of the speed for Bargmann–Fock; a necessary condition for the upper tail (finite range); the upper tail
  conditional on Lemma U. Verified upstream in `targets/nodal-concentration-bf/AUDIT.md`: hostile audit VALID WITH FIXES (all
  minor), blind reconstruction level 1 VALID for L1–L3; coordinator's verdict VERIFIED for Theorem 1, Propositions 5 and 6;
  N095 PARTIAL.
- Scope (stated in the abstract, §1.5 "Scope" and §8): only the lower tail (L) is proved. The upper tail (U) is open for every
  planar non-eigenfunction field; Theorem 1.5 is conditional on Lemma U, which is stated as an open problem (Problem 1.4).
  Part (b) of the question (non-eigenfunction ensembles on compact manifolds, e.g. Kostlan's ensemble) is not addressed.
  Dimensions m ≥ 3, other levels and long-range fields are not treated; c(ε) is not explicit.
- Paper: `main.tex` / `main.pdf` (**15 pp.**, amsart 11pt), "The lower tail of the number of nodal components of planar Gaussian
  fields at the optimal speed". Author line "Curated by Paata Ivanisvili" (`\NoCaseChange`), pdfauthor set, Creator/Producer
  empty. The required acknowledgment line is the last line before the bibliography; it is the only place in the paper and in
  this file where such names occur. No code and no numerics in this paper.
- Build: pdflatex run four times (stable; no rerun request); final log clean (no errors, warnings, overfull/underfull boxes or
  undefined references); auxiliary files removed.
- md5: `main.tex` 2386e815ca4bb25d8eefd7e793c85f60, `main.pdf` 691c5282280bad2b0f6436494ba4b394; 15 pages.
- Status: **awaiting two independent paper audits.**

## Contents (15 pages)
1. Introduction: the question (NS16 Theorem 1 quoted; verbatim quote of §1.6.3; Question (a)/(b); split into (L) and (U));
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
`blind_reconstruction.md`; F-items and §-numbers of the hostile audit to `audit_hostile.md`.

| Paper | Statement | Source | Status |
|---|---|---|---|
| Theorem 1.1 | (W1)–(W3): P{N_S(R;F) < (ν−ε) vol S(R)} ≤ 2e^{−c vol S(R)} for R ≥ R₀, c = c(ε,q); incl. Bargmann–Fock | Theorem 1; L1 | VERIFIED (hostile + blind), with the Lemma 1 repair |
| Proposition 1.2 | Bargmann–Fock: P{N_S(R;F) = 0} ≥ p₀^{vol S(R)+√2R per S+2π}, 0 < p₀ ≤ ½; speed R² optimal for 0 < ε < ν | Proposition 5; L2 | VERIFIED (hostile + blind) |
| Proposition 1.3 | supp q ⊂ {\|x\| ≤ a}: an upper tail C₁e^{−c₁R²} forces P{N(F;Λ°(0,1)) ≥ k} ≤ C′e^{−c′k} | Proposition 6; L3 (route used) | VERIFIED (hostile with fix + blind) |
| Problem 1.4 (Lemma U) | Bargmann–Fock: E exp(θ₀ Σ_{i∈I} T_i) ≤ C_U^{\|I\|} for all finite I | §7, Lemma U | OPEN (stated as an open problem) |
| Theorem 1.5 | assuming Lemma U, Bargmann–Fock: P{N_S(R;F) > (ν+ε) vol S(R)} ≤ 7e^{−c vol S(R)} | Theorem 2 | CONDITIONAL on Lemma U; upstream only a brief check (hostile §8); proof written out in full here |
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
| Remark 6.1 | Proposition 1.2 extends to fields with q∗q̃ ≥ 0 | new | short argument; not audited upstream |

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
  for Bargmann–Fock (abstract, Proposition 1.2, §1.3); ν > 0 automatic (§1.2, Lemma 2.2(a)); ordered pairs in the fourth
  moment identity (Lemma 2.2(a)); the qualifier "conditional on Lemma U" is kept wherever Theorem 1.5 is mentioned (abstract,
  §1.3, §1.5, §8).
- Credit to Basu–Dembo–Feldheim–Zeitouni (the mechanism is their one-dimensional lower-tail argument transferred to the plane):
  abstract and §1.4, with the three steps of their argument named and the new planar ingredients identified.
- Blind insights: only the sup norm of the remainder enters the speed-R² step (Lemma 3.1, Lemma 4.1, the sentence after
  Lemma 2.4, Remark 5.2(c)); the order of choices, δ before r, legitimate because Proposition 5.1 is uniform in r (proof of
  Theorem 1.1, explicit sentence); β > 2 used only in the Borell–TIS step (Remark 5.2(a)); Proposition 1.2 via
  P{min_{[0,1]²} F > 0}, Pitt and a Cameron–Martin shift (§6); the requirement ε < ν (Proposition 1.2, §1.3).
- Lemma 2.2(a): ν > 0 is derived from NS16 App. C.1 using that spt ρ has positive Lebesgue measure (ρ absolutely continuous and
  nonzero), so q ∈ L¹ is not needed there; consistent with the blind finding that β > 2 is used only once.
- Literature statements re-checked against the sources (arXiv TeX in /tmp, not saved in the repository): RV19 Theorem 1.4,
  BMR20 Corollary 1.6, McAuley (arXiv:2601.04002) title and summary; bibliographic data checked by DOI where available
  (NZ24: AIHP 60 (2024), no. 2, 1077–1089).

## Items flagged for the paper auditors
1. Theorem 1.5 (conditional): the upstream audits gave it only a brief check; the proof in §7.2 (parameters (P1)–(P4),
   displays (7.1)–(7.4), seven exceptional events) is written out here for the first time in full and should be checked.
2. Proposition 1.3: proof route differs from the constructor's (blind L3 instead of single box + Theorem 1); stated for the
   open unit square.
3. Citation precision: GT01 Lemma 7.16 (potential estimate), Sch14 §4.1 (Steiner formula), AT07 Theorem 2.1.1 (Borell–TIS),
   NS16 numbering (Theorem 1; Lemmas 2–3; Lemma 6 in §5.3; App. A.9; App. C.1, whose statement writes "b ∈ ℝ^m" for a scalar
   b), NS09 Claim 4.2, Iva26 Lemma 3.1; the paraphrases of RV19 Theorem 1.4, BMR20 Corollary 1.6 and McAuley in §1.4.
4. Lemma 2.6(a): the inner-parallel-set bound is proved by a coarea sketch (level sets of the distance function; monotonicity
   of perimeter for convex sets).
5. Lemma 2.3: the explicit Morrey constant C_M.
6. Remark 6.1 (extension of Proposition 1.2 to q∗q̃ ≥ 0): new, not audited upstream.
7. §7.3: heuristics about Lemma U, explicitly not used anywhere.

## Audits
- 2026-12-08 10:20 PT: paper written (15 pp., clean build). Awaiting two independent paper audits.
