Curated by Paata Ivanisvili

# STATUS: `paper/one-sided-uncertainty-distribution/` (problem N130, third paper)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1.0, 30 December 2026, 00:03 PT).

"A one-sided uncertainty principle for decay in distribution". 12 pages (draft: 12), 20 references (19 before the dated note; draft: 18), `amsart`. Target: `targets/one-sided-distribution-4/` (record of the checks of the proofs: `AUDIT.md` there). Merged by paper auditor 1.

| | |
|---|---|
| `main.tex` | md5 48f2c00a2c2e3169fcf87c6e1b053f98 (with the dated note of 30 December 2026, 01:20 PT; before it: 0b00d8ca85c58d2d621a73ab05340cc0) (audited draft, version 0.9: cf5b91ef9244fdb29a5f2a1a73fc8198) |
| `main.pdf` | md5 683354a428c35ccfc024a484db7bc120 (changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 09c684c70d054327671400b02c3a04ac: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 6 cosmetic, 3 optional); programs with output in `code_audit1/` (they only look for errors) |
| Audit 2 | `AUDIT_paper_2.md`, md5 e11bded771e42191e4acc7105bfb64d1: ACCEPT WITH FIXES (0 fatal, 0 major, 0 minor, 3 cosmetic, 6 optional); its programs were not stored |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull or underfull boxes. The numbers of all theorems, lemmas, remarks, equations and sections are those of the draft; the numbers in the bibliography from [6] on have changed ([6] is new). No theorem, no constant and no proof was changed.

## Fixes of the two audits (A1 = audit 1, A2 = audit 2)

| Item | Place | What was done |
|---|---|---|
| A1.1 (minor) | Remark 7.1 | "under the hypotheses of Theorem 1.4" in place of "under the hypothesis (1.7)" |
| A1.2 (minor) | after Theorem 1.2 | why M(f) depends on f: f and f̂ both far away from the half-line, with an explicit wave packet |
| A2.1 = A1.7 | Section 1.3, first sentence | "for two-sided conditions and f ≠ 0 … and all large M" (text of A2) |
| A2.2 = A1.4 | Section 1.4 | "tiny" means at most e^{−ηM}, where η > 0 depends only on ab (text of A2) |
| A1.5 | Section 1.4 | ∫\|O_L(z)\|²dL ≥ ℓe^{−cM} with a small c in place of "is not small"; the size of g_L is at most a small power of e^M |
| A1.6 | Section 1.3 | "[15, Theorem C] for (Q1), and so for (Q2)" |
| A1.3 = A2, optional 1 | Theorem 2.4 | "an absolute constant C_0 ≥ 1" (used in Step 6 of Proposition 3.1) |
| A2.3 = A1.8 | Section 7, open questions | ρ(M) = max(1, c log M) (text of A2) |
| A2, optional 2 | Section 1.1 | arguments of Phragmén–Lindelöf type "do not apply directly" |
| A2, optional 3 | Section 1.3 | exact places: [5, Theorem 1.6.5], [3, Theorem 7.2] |
| A2, optional 4, 5 | references [8], [9] | pages 84–130; title of the arXiv version |
| A2, optional 6 | proof of Theorem 2.4, reference [6] | history of the corona problem, Section 3.5: Rosenblum and Tolokonnikov 1980, bound Cδ^{−4}; Uchiyama, unpublished, Cδ^{−2}log(1/δ) (opened by the merger) |

**Not applied (three optional items of audit 1).** 1: a precise form of Remark 7.3 (the remark is correct as it stands; both audits confirm the power 1/2 for a loss CM^{1/2} in each step). 2: the book of Nikolskii as a source of Theorem 2.4 (replaced by [6], which names it). 3: "p, q > 1" in Corollary 1.3 (a) is superfluous, but harmless, and the sheet has the same words.

After the fixes every changed place was read again in the compiled PDF (pages 1, 2, 3, 5, 11, 12).

## Older record (version 0.9, draft, 29 December 2026, 23:29 PT; shortened)

**Why a new paper.** The two older papers on N130 (`paper/one-sided-morgan-distribution`, `paper/distributional-uncertainty-tail`) are final. They treat one condition in distribution and the other one pointwise or on a tail, with sharp constants. Here both conditions are in distribution, the method is different, and no proof uses the older papers. They are cited for the comparison only.

| Paper | Name on the sheet | Proof taken from |
|---|---|---|
| Theorem 1.4 (removal), Sections 3 to 5 | Theorem R | the blind reconstruction (`blind_reconstruction_U.md`, md5 049a2c2b7ab398f4d3bd975a79a9221b; the paper was written from its state of 22:59 PT, with the same proofs), Sections 1 to 4; it is shorter than the constructor's proof |
| Theorem 1.2 (quantitative form), Section 6 | second part of Theorem U | `constructor_A.md` (md5 fe362b783ddf4223a02c07bb01090f82), Section 5, and the remark at the end of its Section 6; confirmed by the hostile audit (issue I1) |
| Theorem 1.1 (uniqueness) | Theorem U | deduced from Theorem 1.2 |
| Corollary 1.3 | Corollary V | (a) `constructor_A.md`, Section 6; (b) issue I2 of the audit, in the form that is invariant under dilations |
| Remark 7.2 (wave packets) | not on the sheet | new in the paper, with proof; the example is in the hostile audit, Section 7; checked by both paper audits |

**Checks of the source.** Hostile audit: VALID, no required fix. Blind reconstruction, level 1: all three claims PROVED. See `AUDIT.md` of the target. The integrator read both proofs line by line and recomputed all numerical constants. The six points for the paper auditors (corona theorem with values in L²([1,2]); Steps 3 to 5 of Proposition 3.1; Lemmas 2.2 and 2.3; Section 5 for sets E with infinitely many pieces; Section 6; Remark 7.2) were checked by both, with the result "correct".

## Dated note, 30 December 2026, 01:20 PT

Added in Section 1.3 after "We expect that log M in (…) can be replaced by M, but we cannot prove it.", together with the entry [OSU2] of the bibliography:

```latex
(\emph{Note added on 30 December 2026.} With $\log^2M$ in place of $\log M$, and with $\sqrt{ab}$ in place of $ab$ in \eqref{eq:U}, the theorems are proved in \cite{OSU2}.)
```

The companion paper is `paper/one-sided-uncertainty-square-root` (draft, paper audits pending). **The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed.
