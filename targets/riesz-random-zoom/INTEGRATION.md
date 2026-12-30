Curated by Paata Ivanisvili

# INTEGRATION: target `riesz-random-zoom`, version 2 (Theorems Z and Y with their corollaries, Proposition 6), problems N052 (a) and N047

30 December 2026, 02:13 PT. Base: commit ef30cee9b. Version 1 (Theorem Z, Corollary Z′) was published in commit 755388af0. Version 2 adds Theorem Y (d−1−η(d) < s < d−1, every d ≥ 3), Corollary Y′ and Proposition 6 (s = d−1). Both problems stay **partial**; no label and no count changes.

## (a) Fields of `problems.yaml` (complete new fields, made from the fields at the base; `status_refs` do not change)

**N052, `our_status`** (complete new field)

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the answer to (a) is yes for 1 < s < 4/3 in every dimension d ≥ 3, and for 4/3 ≤ s < 4/3 + η_d with some η_d > 0 that is not explicit: the only measure μ on ℝᵈ with μ(B(x, r)) ≤ rˢ for all balls that is reflectionless for the s-Riesz transform is zero. The same holds for n < s < n + η(n, d), with some η(n, d) > 0 that is not computed, for integers 2 ≤ n ≤ d − 2 and for the pairs (n, d) with d ≤ 11, or min(n, d − n) ≤ 3, or min(n, d − n) = 4 and d ≤ 15, or min(n, d − n) = 5 and d = 12, and for d − 1 − η(d) < s < d − 1, with some η(d) > 0 that is not computed, in every dimension d ≥ 3 (30 December 2026). Before, (a) was known only for 0 < s < 1 and d − 1 < s < d. For other non-integer s ∈ (1, d − 1) with s ≤ 3, or s ≥ d − 3, or d ≤ 11, let k = ⌈s⌉. For μ-almost every x such a measure satisfies μ(B(x, r)) = o(r^t) as r → 0 for every t < k, and r^{−k}μ(x + r·) approaches the set of multiples of ℋᵏ on k-planes as r → 0, with a square function bound (growth at infinity: N055). Tools: an identity that writes ∫(K_s∗ρ)·(K_{s+κ}∗ρ)ρ as an average of non-negative quadratic forms, the bounds of Jaye and Nazarov for reflectionless measures, compactness, and an induction on κ; for s slightly larger than n the centre of the quadratic form is integrated over the whole measure, and the only remaining error has the factor s − n; for s slightly smaller than d − 1, compactness and the stress–energy tensor of the field F near a hyperplane, where (1 − |F|²)/(d − 1 − s) would tend to a non-negative function r such that r + 2 log(distance to the hyperplane) is superharmonic on ℝᵈ, which is impossible. New as far as we can tell. The answer to (b) is yes for s = d − 1. Every (d − 1)-AD-regular measure on ℝᵈ, d ≥ 2, that is reflectionless for the (d − 1)-Riesz transform is c·ℋᵈ⁻¹ on a hyperplane; new for d ≥ 3 as far as we can tell. It also answers the Ahlfors regular case of Question 4.10 in Tolsa’s ICM 2026 survey for n = d − 1; without a lower mass bound, a reflectionless measure for s = d − 1 is flat if the length of its field attains its supremum over ℝᵈ off the support (30 December 2026). For integers 2 ≤ s ≤ d − 2 the answer to (b) is yes if one blow-down of μ is close to an s-plane (the mechanism is also in the unrefereed preprint of 2026 that solves problem N046), if the support lies in an (s+1)-plane, if μ(B(x, r))/rˢ is almost constant on the support, in particular for s-uniform measures, if ℋˢ on the support is a stationary varifold (a generalized minimal submanifold), and if the support is a locally finite union of convex polyhedra or a closed C² submanifold with mean curvature in Lˢ. Call (s, d) good if d ≤ 11, or min(s, d − s) ≤ 3, or min(s, d − s) = 4 and d ≤ 15, or min(s, d − s) = 5 and d = 12. For good pairs it is yes for conical measures, for measures whose potential is bounded below on the support by an affine function, and for measures whose support has a boundary modulo 2 of locally finite mass, in particular if the support is a Lipschitz graph, a bi-Lipschitz image of ℝˢ, or a C¹ submanifold outside a closed set of locally finite ℋˢ⁻¹ measure. If (s − 1, d − 1) is good, for example if s = 4, a conical measure that is not flat is singular exactly at its vertex. The David–Semmes theorem (N046) gives uniform rectifiability of the measures in (b), not flatness; (b) implies that theorem, and no argument in the other direction is known. A related statement without a lower mass bound: if a Lipschitz function u satisfies Δu = ω_d μ ≠ 0 and div(2∇u⊗∇u − |∇u|²I) = 0 on ℝᵈ and attains its infimum over the support of μ, then μ is flat (known in substance if u is constant on the support, by Tavares and Terracini). Earlier results that stay on the sheet: if the support bounds a UR domain and μ = hσ with 0 < h ≤ C is reflectionless, then μ is flat, also for densities h without a positive lower bound; every rotation-invariant reflectionless measure with 0 < s ≤ d − 1 is zero (new for 1 ≤ s ≤ d − 1); for every integer n the closed convex hull of the support of an n-AD-regular reflectionless measure is an affine subspace, of dimension at least n + 2 if the measure is not flat. For s-AD-regular measures (a) follows from Jaye–Nazarov I and a theorem of Vihtilä (1996). Facts for all 1 < s < d (29 December 2026; they decide no new case of (a) or (b)): every nonzero reflectionless measure has infinite Wolff energy; and by compactness it is enough in question (a) to exclude measures whose Gaussian density has a maximum over all points and all scales. Open: (b) for integers 2 ≤ s ≤ d − 2 in general: for good pairs only for supports whose singular set S is not empty and has Hausdorff dimension at least s − 1 + α, α > 0, in every ball centred on S; for all other pairs, that is, min(s, d − s) = 4 and d ≥ 16, min(s, d − s) = 5 and d ≥ 13, min(s, d − s) ≥ 6, even for Lipschitz graphs and conical measures; (a) for the non-integer s with 4/3 + η_d ≤ s ≤ d − 1 − η(d) that lie in no interval (n, n + η(n, d)) with such an integer n, for measures without a lower mass bound; Question 4.10 for measures without a lower mass bound, for all 2 ≤ n ≤ d − 1'
```

**N052, `short_title`** (complete new field)

```yaml
  short_title: 'Reflectionless measures for the s-Riesz transform: zero for 1 < s < 4/3 and, for d ≤ 11, for s slightly larger than an integer, and for s slightly smaller than d − 1; if AD-regular, flat for s = d − 1, for polyhedral or stationary supports, and for d ≤ 11 if conical or on a Lipschitz graph'
```

**N047, `our_status`** (complete new field)

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the maximum principle sup_{ℝᵈ}|Rˢμ| ≤ C(d, s) sup_{supp μ}|Rˢμ|, for all μ ≥ 0 with continuous compactly supported density, holds for 1 ≤ s < 4/3 in every dimension d ≥ 3, and for 4/3 ≤ s < 4/3 + η_d with some η_d > 0 that is not explicit. It also holds for n < s < n + η(n, d), with some η(n, d) > 0 that is not computed, for integers 2 ≤ n ≤ d − 2 and for the pairs (n, d) with d ≤ 11, or min(n, d − n) ≤ 3, or min(n, d − n) = 4 and d ≤ 15, or min(n, d − n) = 5 and d = 12, and for d − 1 − η(d) < s < d − 1, with some η(d) > 0 that is not computed, in every dimension d ≥ 3 (30 December 2026). This is Conjecture 1.1 of Eiderman and Nazarov (2018) for these s; it was known for 0 < s < 1 and d − 1 ≤ s < d. For 1 < s < 4/3 + η_d, for n < s < n + η(n, d) and for d − 1 − η(d) < s < d − 1 the proof is their compactness argument together with the theorem that for these s the only reflectionless measure with μ(B(x, r)) ≤ Crˢ is zero (N052). For s = 1 lines carry such measures, and another argument is used: by the positivity of the symmetrized scalar kernels (Mateu, Prat and Verdera 2011) the limit measure of a failing sequence and its blow-downs are not carried by a line, whereas a bound for the Menger curvature shows that one of them is. New as far as we can tell. Results on the best constant C*(d, s): for measures with continuous density on an m-plane, m − 1 ≤ s < m, the sharp constant is ρ_m(s) = Γ((m − s)/2)Γ((m + 1)/2)/(Γ(m/2)Γ((m + 1 − s)/2)) (approached, never attained; π/2 in ℝ³ at s = 1). For every integer m ≤ d − 1 and 0 < s < m, C*(d, s) ≥ (1 + ρ_m(s)²)^{1/2}; so C*(d, s) → ∞ as s ↑ m, also as s ↑ d − 1, the constant of Eiderman and Nazarov for 0 < s < 1 blows up as s ↑ 1, and C*(3, 1) ≥ 1.8620. The principle also holds for measures f dσ on round spheres in ℝ³ for every 0 < s < 2, and on round m-spheres in ℝᵈ for s = 1, m ≥ 2, and for m − 1 ≤ s < m, s > 1, in the last case with best constant of exact order (m − s)⁻¹ as s ↑ m. New as far as we can tell, except the Menger curvature identity at s = 1 (Melnikov–Verdera). Open: the principle for all integers 2 ≤ s ≤ d − 2, and for the non-integer s with 4/3 + η_d ≤ s ≤ d − 1 − η(d) that lie in no interval (n, n + η(n, d)) with such an integer n'
```

**N047, `short_title`** (complete new field)

```yaml
  short_title: 'Maximum principle for the s-Riesz transform for 1 ≤ s < 4/3 in every dimension d ≥ 3 and, for d ≤ 11, for s slightly larger than an integer, and for s slightly smaller than d − 1; sharp constants on planes, lower bounds for all s'
```

**N052 and N047, `papers`:** add `reflectionless-below-codimension-one` at the end of both lists. **`keywords`:** N052: add `stress–energy tensor`; N047: no change.

**N055, `our_status`, one sentence** (the field itself is with the package n055G). Old: "(For 1 < s < 4/3 + η_d, and for s slightly larger than an integer n, 2 ≤ n ≤ d − 2, for the pairs". New: "(For 1 < s < 4/3 + η_d, for s slightly smaller than d − 1, and for s slightly larger than an integer n, 2 ≤ n ≤ d − 2, for the pairs".

## (b) Lines for `catalog/openness/B_riesz.md`

*Block P092-Q2 / P104-Q1 (N052):*

- 2026-12-30, 02:13 PT: status unchanged (PARTIALLY SOLVED). **Part (a) for \(d-1-\eta(d)<s<d-1\), \(\eta(d)>0\) not computed, in every dimension \(d\ge3\), by this project** (hostile audit VALID, blind reconstruction PROVED at level 1; `targets/riesz-random-zoom/AUDIT.md`; sheet N052, Theorem V; draft paper `reflectionless-below-codimension-one`). Four searches of 30 December 2026: nothing on (a) for exponents near \(d-1\) in the literature. Open now: (a) exactly for the non-integer \(s\) with \(4/3+\eta_d\le s\le d-1-\eta(d)\) that lie in no interval \((n,n+\eta(n,d))\) with an integer \(n\) of the line before; for \(d=3\): \(4/3+\eta_3\le s\le2-\eta(3)\). (b) as before: settled for \(s=1\) and \(s=d-1\), open for integers \(2\le s\le d-2\). Question 4.10 of Tolsa for \(n=d-1\) without a lower mass bound: yes if the length of the field attains its supremum off the support; otherwise open. Credit: for \(0<s<1\) the answer of Prat and Tolsa needs no extra hypothesis, because the \(L^2\) bound is automatic for these measures.

*Block P082-Q2 / P083-Q3 / P118-Q1 (N047):*

- 2026-12-30, 02:13 PT: status unchanged (STILL OPEN). **P118-Q1 proved for \(d-1-\eta(d)<s<d-1\) in every dimension \(d\ge3\), by this project** (`targets/riesz-random-zoom/AUDIT.md`; sheet N047, fourth Theorem), by the reduction of Eiderman and Nazarov; the best constant is not bounded as \(s\uparrow d-1\). Open now, for \(1\le s<d-1\): all integers \(2\le s\le d-2\), and the non-integer \(s\) with \(4/3+\eta_d\le s\le d-1-\eta(d)\) that lie in no interval \((n,n+\eta(n,d))\) of the line before.

## (c) Line for `catalog/recheck/LOG.md`

- 2026-12-30, 02:13 PT: **N052 (a) and N047 stay partial: exponents slightly smaller than d − 1.** Commit …, `targets/riesz-random-zoom/AUDIT.md`. No label and no count changed.
  *New:* for every d ≥ 3 there is η(d) > 0, not computed, such that for d − 1 − η(d) < s < d − 1 the only measure with μ(B(x, r)) ≤ Λr^s that is reflectionless for the s-Riesz transform is zero (sheet N052, Theorem V), and the maximum principle holds, with a constant that is not bounded as s ↑ d − 1 (sheet N047, fourth Theorem). For s = d − 1, without a lower mass bound: a reflectionless measure is flat if the length of its field attains its supremum off the support.
  *Checks:* hostile audit VALID with five cosmetic remarks, all carried out; blind reconstruction PROVED at level 1, no statement changed. The integrator took no part in these checks.
  *Open part rewritten on both sheets:* the open exponents are now listed exactly.
  *Credit changed (N052):* for 0 < s < 1 the answer of Prat and Tolsa needs no extra hypothesis (paper audit 2 of `reflectionless-near-integers`). *Not recorded:* the integer orders 2 ≤ s ≤ d − 2 of N047; their blind reconstruction is not finished.
  *New paper:* `reflectionless-below-codimension-one` (11 pages), draft.

## (d) Line for `PROGRESS.md`

- 2026-12-30 02:13 PT — **N052 (a), N047 (stay partial): exponents slightly smaller than d − 1.** For every d ≥ 3 and d − 1 − η(d) < s < d − 1 the only measure with μ(B(x, r)) ≤ r^s that is reflectionless for the s-Riesz transform is zero, so the maximum principle of Eiderman and Nazarov holds for these s. η is not computed. For d = 3 both questions are open now only for 4/3 + η₃ ≤ s ≤ 2 − η(3); for d ≥ 4 also between the integers, and N047 for the integers 2 ≤ s ≤ d − 2. Hostile audit VALID, blind reconstruction PROVED. `targets/riesz-random-zoom/AUDIT.md`. New paper `reflectionless-below-codimension-one` (11 pages), draft. The counts do not change.

## (e) `STATE.md`, paragraph "FOURTH RUN"

Old: "s slightly smaller than an integer is open for both questions, and the integers 2 ≤ s ≤ d − 2 for the maximum principle."
New: "the same holds for d − 1 − η(d) < s < d − 1 in every dimension d ≥ 3; open for both questions are the other non-integer s between 4/3 + η_d and d − 1 (for d = 3 the interval 4/3 + η₃ ≤ s ≤ 2 − η(3)), and for the maximum principle also the integers 2 ≤ s ≤ d − 2."
In the list of papers of this paragraph add `reflectionless-below-codimension-one` (draft).

## (f) Sheet N055 (not changed here; the package n055G has it at the moment)

Four sentences need the exceptions "s slightly larger than an integer in the cases of Theorem IV" and "s slightly smaller than d − 1". The script `integration/n052Z/work/edit_N055_v2.py` makes exactly these four changes (it replaces `edit_N055.py`). Tested on the file of the branch (md5 5f16a7ec…) and on the file of n055G (md5 068700ad…); both build without warnings.

## (g) For the reader who merges the paper audits of `reflectionless-near-integers`

- The comments in Sections 1.3 and 1.5 of that paper can now be carried out instead of deleted, because Theorem Y has passed its checks; \cite{Y} is `paper/reflectionless-below-codimension-one`, Theorem 1. The comment after Proposition 8.1 still waits for a second reader.
- Already done on the sheet N052: items 5a and 5b of audit 2, and issue 3 of audit 1 (item (viii)). Checked before: Lemma 7.1 of Jaye and Nazarov I bounds the truncated transforms uniformly. The quotation from the published version of [JN19] was read by audit 2 only.
- When that paper is final, change "9~pp.; draft, paper audit pending" on both sheets.
- `reflectionless-cubic-identity`, Section 1, has the same restriction for 0 < s < 1; change it at its next revision.

## (h) Integer orders (N047, 2 ≤ s ≤ d − 2): not taken in

The hostile audit is positive (VALID WITH FIXES), but the second blind reconstruction (`n047_integers_blind_reconstruction_2.md`) was still in progress when this file was written (last change 01:50 PT). The text waits in the comment `% BLIND` after the third Theorem on the sheet N047. When the check is positive: remove the comment signs, change the header, the open list and the audit records of N047; the proof needs its own target and paper. For the coordinator: Sections 4 to 6 of `blind_reconstruction_Z.md` prove Theorem T of that text for integers s without its hypothesis (H); they were written before the reader knew that text.

## (i) Files

New: `paper/reflectionless-below-codimension-one/{main.tex,main.pdf,STATUS.md}`; `targets/riesz-random-zoom/{constructor_Z2.md,blind_statements_Z2.md,audit_hostile_Y.md,blind_reconstruction_Y.md,code_audit_Y/,code_blind_Y/}` (the reports and programs are copies without change). Changed: `targets/riesz-random-zoom/{AUDIT.md,INTEGRATION.md}`, `problems/N052-*/problem.{tex,pdf}`, `problems/N047-*/problem.{tex,pdf}`. Not changed: `paper/reflectionless-near-integers/` (do not copy it from this package; its audits are merged by another reader). Not for the repository: `work/`, `STARTED.txt`, `SHEET_READY.txt`, `DONE.txt`, `DONE_v2.txt`.

## (j) What was not done

`problems.yaml`, the openness files, LOG, PROGRESS, STATE and the sheet N055 are only proposed here. The paper `reflectionless-below-codimension-one` has not had a paper audit. No constant η is computed.
