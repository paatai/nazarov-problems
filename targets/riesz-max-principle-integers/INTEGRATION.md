Curated by Paata Ivanisvili

# INTEGRATION: target riesz-max-principle-integers (package n047v3), problems N047 and N052

30 December 2026, 05:13 PT. Base of the sheets: commit e24283e60. Both problems stay **partial**; no label and no count changes.

## (a) `problems.yaml`

Complete new fields: `integration/n047v3/yaml_fields.md` (N047 `our_status`, `short_title`; N052 `our_status`), made from the present file; not entered at 05:13 PT. In addition: N047 `papers` and N052 `papers`: add `riesz-max-principle-integers`; N047 `keywords`: add `integer orders`, `entropy`. `target` of N047: `riesz-max-principle-integers` or as it is.

## (b) `catalog/openness/B_riesz.md`

*Block P082-Q2 / P083-Q3 / P118-Q1 (N047):*

- 2026-12-30, 05:13 PT: status unchanged (STILL OPEN). **P118-Q1 proved for integers \(s=n\), \(2\le n\le d-2\), and for \(n\le s<n+\eta(n,d)\), if \(d\le11\), or \(\min(n,d-n)\le3\), or \(\min(n,d-n)=4\) and \(d\le15\), or \(\min(n,d-n)=5\) and \(d=12\), by this project** (two independent proofs: hostile audit VALID WITH FIXES, blind reconstruction PROVED; `targets/riesz-max-principle-integers/AUDIT.md`; sheet N047, third Theorem; draft paper `riesz-max-principle-integers`). So for \(d\le11\) all integers \(1\le s\le d-1\) are settled, and \(s=2,3\) in every dimension. Open now, for \(1\le s<d-1\): the integers \(s=6\) for \(d=12\), \(5\le s\le d-5\) for \(13\le d\le15\), \(4\le s\le d-4\) for \(d\ge16\); and the non-integer \(s\) with \(4/3+\eta_d\le s\le d-1-\eta(d)\) that are not close from above to one of the settled integers.

*Block P092-Q2 / P104-Q1 (N052):*

- 2026-12-30, 05:13 PT: status unchanged (PARTIALLY SOLVED). **A restriction for all real \(1<s\le d-2\), by this project:** a nonzero reflectionless measure with \(\mu(B(x,r))\le r^s\) has \(\int_B\int_0^1(\mu(B(x,r))/r^s)^2r^{-\kappa}\frac{dr}r\,d\mu=\infty\) for some ball \(B\) and some \(\kappa<2\) (`targets/riesz-max-principle-integers/AUDIT.md`: hostile audit of the general form VALID WITH FIXES; sheet N052, restriction (4)). It decides no new case of (a) or (b). Open: as before.

The complete fields are made from `problems.yaml` at commit 6c9f31e88. For N052 they keep the sentence on measures with comparable balls, which another package added.

## (c) `catalog/recheck/LOG.md`

- 2026-12-30, 05:13 PT: **N047 stays partial: integer orders.** Commit …, `targets/riesz-max-principle-integers/AUDIT.md`. No label and no count changed.
  *New:* the maximum principle for integers 2 ≤ n ≤ d − 2 and for n ≤ s < n + η(n, d), if d ≤ 11, or min(n, d − n) ≤ 3, or min(n, d − n) = 4 and d ≤ 15, or min(n, d − n) = 5 and d = 12. For all real 1 < s ≤ d − 2: a reflectionless measure whose weighted square functions are finite for every κ < 2 is zero (Statement T; restriction (4) on N052).
  *Checks:* two independent proofs. First proof: hostile audit VALID WITH FIXES. Second proof: blind reconstruction at level 1, hostile audit of Statement T in this generality (VALID WITH FIXES, three short fixes), complete third reading by the integrator.
  *Open part rewritten:* integers that do not satisfy the condition (first case s = 6, d = 12), and non-integers that are not close from above to a settled integer.
  *New paper:* `riesz-max-principle-integers` (22 pages), draft.

## (d) `PROGRESS.md`

- 2026-12-30 05:13 PT — **N047 (stays partial): the maximum principle for Riesz transforms of integer order.** Conjecture 1.1 of Eiderman and Nazarov is true for integers 2 ≤ s ≤ d − 2 if d ≤ 11, for s = 2 and s = 3 in every dimension d > s, and for a few more pairs; with s = 1 and s = d − 1 all integers are settled for d ≤ 11. Two independent proofs. Open: other integers for d ≥ 12, the first is s = 6, d = 12; non-integers as listed on the sheet. `targets/riesz-max-principle-integers/AUDIT.md`. New paper `riesz-max-principle-integers` (22 pages), draft. The counts do not change.

## (e) `STATE.md`, paragraph "FOURTH RUN"

Old: "…and for the maximum principle also the integers 2 ≤ s ≤ d − 2." New: "…and for the maximum principle also the integers 4 ≤ s ≤ d − 4 for which (s, d) does not satisfy the condition (d ≥ 12); `targets/riesz-max-principle-integers` (N047) settles all integers for d ≤ 11." Add the draft `riesz-max-principle-integers` to the list of papers.

## (f) Files

New: `paper/riesz-max-principle-integers/{main.tex,main.pdf,STATUS.md}`. Changed: `targets/riesz-max-principle-integers/{AUDIT.md,INTEGRATION.md}` (and `audit_hostile_T.md`, `code_audit_T/`, already on the branch), `problems/N047-*/problem.{tex,pdf}` (two places: the paper is named, the new audit is in the records). N052 and N051: no further change. Not for the repository: `work/`, `STARTED.txt`, `SHEET_READY.txt`, `DONE.txt`, `yaml_fields.md`.

## (g) What was not done

The paper has not had a paper audit. The records are only proposed here. The remark that one constant works for all s in [n,n+η) rests on the first proof and its hostile audit only.
