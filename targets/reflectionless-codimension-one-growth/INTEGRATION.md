Curated by Paata Ivanisvili

# INTEGRATION: target reflectionless-codimension-one-growth (package n051X), problems N052 (b) and N051

Updated 30 December 2026, 06:10 PT. **Ready to be published:** hostile audit VALID, blind reconstruction with a second proof PROVED at level 1 (AUDIT.md). Replace "…" by commit and time. Both problems stay partial; no label and no count changes.

## (a) `problems.yaml`
Run `work/make_yaml_X.py problems.yaml out.md` on the current file; it gives the complete new fields (N052 `our_status`, `short_title`; N051 `our_status`). `yaml_fields.md` was made from commit 0bb7173c5 (problems.yaml md5 37c7408e65a8c41adc61d9623cf1c693). If other packages change these fields before, run the script again.

## (b) `catalog/openness/B_riesz.md`
*Block P092-Q2 / P104-Q1 (N052):*
- 2026-12-30, …: status unchanged (PARTIALLY SOLVED). **For \(s=d-1\) the lower mass bound is not needed, by this project:** every nonzero measure on \(\mathbb R^d\) with \(\mu(B(x,r))\le Cr^{d-1}\) that is reflectionless for the \((d-1)\)-Riesz transform is \(c\,\mathcal H^{d-1}|_L\) for a hyperplane \(L\) (`targets/reflectionless-codimension-one-growth/AUDIT.md`; sheet N052, Theorem 1′). This answers Question 4.10 of Tolsa (ICM 2026) for \(n=d-1\), for measures with polynomial growth, too. Before: AD-regular measures; Tolsa, arXiv:2512.14534, Corollary 1.4. Open: Question 4.10 and part (b) for \(2\le n\le d-2\); part (a) as before.

*Block of N051:* the same sentence in short: "For \(n=d-1\) the lower mass bound is not needed (sheet N052, Theorem 1′)."

## (c) LOG
- 2026-12-30, …: **N052 (b), N051 stay partial: codimension one without a lower mass bound.** Commit …, `targets/reflectionless-codimension-one-growth/AUDIT.md`. No label and no count changed.
  *New:* Theorem 1′ on N052. *Checks:* hostile audit of Theorem X VALID; blind reconstruction PROVED at level 1, with a different proof.
  *Open part changed:* the item on Question 4.10 now concerns 2 ≤ n ≤ d − 2 only.

## (d) PROGRESS
- 2026-12-30 … — **N052 (b), N051 (stay partial): reflectionless measures of codimension one are flat without a lower mass bound.** This answers Question 4.10 of Tolsa's ICM survey for n = d − 1 in full. Open for 2 ≤ n ≤ d − 2. The counts do not change.

## (e) STATE, paragraph "FOURTH RUN"
Add: "`targets/reflectionless-codimension-one-growth` (N052 (b), N051): for s = d − 1 every nonzero reflectionless measure with μ(B(x, r)) ≤ Cr^(d−1) is flat; no lower mass bound."

## (f) Files
New: `targets/reflectionless-codimension-one-growth/`. Changed: `problems/N051-*/problem.{tex,pdf}`, `problems/N052-*/problem.{tex,pdf}` (base: commit 0bb7173c5; `problem.tex` there: N051 md5 bd7b5153e5591cdda1e6074404658b67, N052 md5 9496491a8e5a63250deecddb8c988f98). If these sheets change before publication, run `work/edit_X_N051.py` and `work/edit_X_N052.py` on the new files.

## (g) Paper
A paper with a complete proof is being written now (status DRAFT, then two paper audits). The sheets do not name it yet. `paper/flat-reflectionless-measures` has two outdated sentences (AUDIT.md, item 6).

**Added on 30 December 2026, 07:26 PT.** The paper of part (g) is `paper/reflectionless-codimension-one-growth`, version 1.1, final after two paper audits. The sheets name it, and the two sentences of `paper/flat-reflectionless-measures` have dated notes.
