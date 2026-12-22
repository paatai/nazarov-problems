Curated by Paata Ivanisvili

# STATUS: paper/dilation-from-dimension-free

**Status: DRAFT 1, waits for the checks and for two paper audits.** The paper presents a PARTIAL result; it does not claim to answer the question of Bobkov and Nazarov.

Written 22 December 2026, last change 05:54 PT. Title: "From the dimension-free dilation inequality to the sharp one: an obstruction and a sufficient property", 10 pp. Problem N104 (Bobkov and Nazarov 2007, Section 1, pp. 54-55). Target: `targets/dilation-from-dimension-free-2`.

| File | md5 |
|---|---|
| `main.tex` | 9796681a3834044759782e6331dcbc8d |
| `main.pdf` | d6bfc0bc0e2298fa4d262de0733162bb |
| `constructor_A.md` (source, frozen) | e7ab5448481701650becb1291776c27c |
| `blind_statements_A.md` (statements, frozen) | 2ab261a433b6a37b2eefe928a90882d0 |
| `audit_hostile_A.md`, version read at 05:32 PT (all proofs VALID; fixes 1-7) | f458cf1169c3b848b8f52e27e423f6f6 |
| `audit_hostile_A.md`, version of 05:37 PT, read at 05:41 PT (NOT FINAL; verdict on Theorem 2 suspended, see below) | d860d3138153b9984d104146ab8019a5 |
| `blind_reconstruction_A.md` (final, 05:30 PT; all claims VALID) | 5f77382863ebc7d3c1e7f2e1ad8d6e7c |

Three pdflatex runs: no errors, no warnings, no overfull or underfull boxes. Abstract below the 1920 characters of arXiv. No computation is used.

## Open point in the checks
The hostile audit is not final. Since 05:37 PT it suspends its verdict on Theorem 2 (Theorem 1.3 of the paper), because a numerical test of the operation with the sharp sign gave a quotient 0.985 < 1. The writer tested the same statement (n = 1) with the condition decided at its finitely many critical points, up to rounding, and not on a grid: 3000 random sets and a search that minimizes the quotient; the smallest value is 1.000000000, and it is attained in the known equality cases. A coarse grid gives values below 1, because it tests only finitely many instances of the condition; they disappear under refinement (`targets/dilation-from-dimension-free-2/code_addendum_A/`). No error in the proof is known. Theorem 1.3 must not be recorded before the auditor's final verdict; if it falls, the paper falls with it, except Theorems 1.1 and 1.4.

## Statements and their checks

| Paper | Source | Checks |
|---|---|---|
| Theorem 1.1 | Theorem 1 | both |
| Theorem 1.3 | Theorem 2, items 1-7 | blind reconstruction: VALID; audit: proof read, VALID, but the verdict is suspended (see above) |
| Theorem 1.4 | Proposition 3 and Corollary 5 | both |
| Section 6.2, proof of (1.3) for n = 1 from the definition | second half of the proof of Proposition 6; audit, 2.2 | both |
| Section 6.2, derivation from (1.1) by insertion | constructor, Section 7 | audit only (it is not in the statements file) |

**Not covered by the two checks; complete proofs in the text; the paper auditors should check them:**
1. Remark 5.1 (the operation with the sharp sign is the largest one with (S) and (1.2) for n = 1). New.
2. Remark 6.3 ((E) is equivalent to (S) and (E0)) and Remark 6.4 (gluing). Found by the hostile auditor, checked line by line by the writer.
3. Remark 6.5 (an operation that satisfies (1.3) for n = 1 is contained in the core operation). New. Remark 6.2 (why the argument for n = 1 does not carry over to n >= 2: the linear inequality fails for cones). New.
4. Section 3: Lemma 3.1 is Lemma 1 of the report with 1/a, 1/b instead of a, b. Lemma 3.2: the proof is a variant of the one in the report (the same formula for h'', then a comparison with the exponential function). Proposition 3.3 has a new and shorter proof. It describes the same density as Proposition 4 of the report: P(Y > r) = P(T < u(1-r)/(r(1-u))) is the closed form that the hostile auditor found (Section 5, item 2). The writer checked the identity by hand and numerically.
Items 1-3 are remarks; no theorem uses them (item 4 is used), and each can be deleted without other changes (for Remarks 6.2 and 6.4 also one sentence each in Section 1.4).

## Fixes demanded by the audit

| No. | Fix | Done |
|---|---|---|
| 1 | nonempty core, measurability in Corollary 5 | (1.3) is stated for a core of positive measure; measurability is part of Definition 1.2 |
| 2 | restrictions are not covered by Theorem 1 | Section 1.2, last paragraph |
| 3 | no claim "with (E): yes"; "largest operation" | title, abstract, Sections 1.3 and 1.4 |
| 4 | for n = 1 the inequality (1.3) follows from the definition | abstract, Sections 1.4 and 6.2 |
| 5 | credit for Lemma 2 | Ball (Theorem 5), Klartag (Theorem 2.2), before Lemma 3.2; both sources opened |
| 6 | self-contained | yes |
| 7 | example in Section 7 of the report | not in the paper |
Correction of the blind reader (the volume inequality is a hypothesis of Proposition 6): it is a hypothesis of Theorem 1.4.

## One deviation from the prescribed wording
Prescribed: "whether (E) can be removed remains open". Without a qualification this would contradict Theorem 1.3, which both checks accept: (M), (P), (S) and (1.2) without (E) do NOT imply (1.3). For n = 1 it would be wrong for another reason: there (1.3) follows from the definition alone. The paper says: (E) cannot be dropped without a substitute; for n >= 2 it remains open whether (E) can be removed by using the definition of the core in another way, and whether there is a direct derivation.

## Points that a referee should check first
1. Section 1.4: is the description of what is proved and what is open exact?
2. Lemma 4.1, Case 3, and the choice of M (independent of the measure).
3. Theorem 2.1: the case s = 0 of the theorem of Fradelizi and Guedon; compared with its restatement in Fradelizi 2009, Section 4 (the published paper of 2004 was not opened by the writer).
4. Section 5.3: the splitting of a gap.

## Not in the paper
`targets/dilation-from-dimension-free-2/ADDENDUM_A.md`: a proof of (1.3) for n >= 2 from (1.1) for intervals, (E) and localization. It is the known proof in a short form, it is not a direct derivation, and nobody has checked it.
