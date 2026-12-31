Curated by Paata Ivanisvili

# Revisions — paper/homogeneous-kernels-wolff-energy

## Version 1 (22 December 2026): answers to the two paper audits of draft 1

Draft 1: `main.tex` md5 63da7878e1b57bd3c8294f5d276ff497, 16 pages, 15 references. Audit 1: `AUDIT_paper_1.md` (0 fatal, 0 major, 9 minor); audit 2: `AUDIT_paper_2.md` (0 fatal, 1 major, 5 minor); both ACCEPT WITH FIXES. Both auditors found all statements correct and all proofs complete.

Version 1: `main.tex` md5 e367f35e7f4acf96effc3a43e8803701, `main.pdf` md5 7b86ed52a51d297f9512ff96172693ba, 17 pages, 17 references.

Theorems 1.1 and 1.2, Corollary 1.3 and Proposition 1.4 are unchanged. Proposition 1.5 is now stated for 3 < s < d (before: 1 < s < d). Proposition 7.2 is now stated for all non-integer s in (1,d) (before: s > 3). All numbers of statements, sections and old equations are unchanged; equation (7.1) got a number, and (7.2) is new.

| Item | Place | Change |
|---|---|---|
| 2-M, recommended also by audit 1 (its Section 5) | Sections 1.2, 1.4, 1.5, 7, 8 | **No theorem, proposition or corollary depends on an unpublished companion paper any more.** Theorem 1.2 for 1 < s < 3 was quoted from [RSF]. It is now proved: Proposition 7.2 for (s+2, d+2) is applied to the product of ν with the Lebesgue measure on [0,L]²; one divides by L² and lets L → ∞ ("Proof for 1 < s < 3" in Section 7). The stronger result D = 1 for these s is still quoted, as a known fact that is not used. Text: `code_audit2/selfcontained.diff`. |
| 2-M | Proposition 1.5, Section 8.5 | The proposition is stated for 3 < s < d, where it is proved with the means of the paper. For 1 < s ≤ 3 Section 8.5 is a remark with references to [RSF]; it is not used elsewhere. |
| 1-m1, adapted | abstract | One sentence on s < 3. The text of the audit says that this case is quoted from a companion paper; since it is now proved, the sentence is "This is done for s > 3; the case s < 3 is reduced to it by passing to s+2 and ℝ^(d+2)." |
| 1-m2 | Section 1.2, before Corollary 1.3 | Direct credit for the known ranges: [MPV05] for 0 < s < 1, [ENV14, JNRT20] for d−1 < s < d. |
| 1-m3, with new ranges | Section 1.5, (2) | Integers s: the Riesz transform alone suffices if s = d−1 [DT26, Theorem 1.2], and for 1 < s < d if d ≤ 59 or min{s,d−s} ≤ 14 [RSF, Theorem 1.6(c)], [SFR, Theorem 1.8(d)]. The words "for 1 < s < d" were added at the merge. [DT26, Theorem 1.2] was read at the source. |
| ranges of [SFR] | Section 1.5 | d ≤ 51, min ≤ 13 → d ≤ 57, min{s,d−s} ≤ 14 for real s; open: d ≥ 58 and 14 < s < d−14. Source: supplements A5 and A6 of `targets/riesz-null-forms-integer`, each with a positive hostile audit and a positive blind reconstruction. |
| 1-m4 | Section 1.5 | φ ∈ C^∞([0,∞)) and all k ≥ 0, as in [JNT18, Theorem 1.3]. |
| 1-m5 and 2-m1 (same place) | Section 4, after Proposition 4.1 | One new paragraph from both texts: [JNT18, Theorem 3.1] is an inequality of this kind; how Corollary 4.4 follows from it; the proof given is the one of [RSF, Proposition 6.3] with small changes. |
| 1-m6 | proof of Lemma 6.1 | The sine of the angle is a metric on the set of lines. |
| 1-m7 | proof of Lemma 3.3 | The integral (1.7) converges absolutely also for finite measures. |
| 1-m8 | proof of Lemma 7.3 | "the lower limit … is at least" in place of "tends to at least". |
| 1-m9 | preamble | Unused operator name removed. |
| 2-m2 | Section 1.5 | "and Propositions 1.4 and 1.5 are new" |
| 2-m3 | Section 1.4 | "this is seen as in (8.5), with F in place of G" |
| 2-m4 | Section 8.4 | "by continuity everywhere except at (0,e)" |
| 2-m5 | Section 1.5, (1) | The restriction "For s > 3" is removed. |

New entries in the bibliography: [DT26], [ENV14] (data from audit 1).

### Optional proposal that was not used

Audit 1, `code_audit1/optional_s_le_3.diff`: a new section of two pages on the range 1 < s ≤ 3 with a second kernel, a proof of its positivity, D = 1 for 1 < s < 3 and Proposition 1.5 for all 1 < s < d. It repairs the same point as 2-M and proves more. The shorter repair was chosen because it needs no second kernel and because D = 1 for these s is already Theorem 1.4(b) of [RSF].

## 30 December 2026, 21:37 PT: a dated note on the range (no change of version)

From `main.tex` md5 `e367f35e7f4acf96effc3a43e8803701` to `f5bfb7e410c50cee935c4d075b7f3d0f`. The old text occurs exactly once in the old file; the new text is the old one with the note added at its end.

Old:
```latex
(1) The Mateu--Prat--Verdera conjecture if $d\ge58$ and $14<s<d-14$, except for some of these pairs.
```
New:
```latex
(1) The Mateu--Prat--Verdera conjecture if $d\ge58$ and $14<s<d-14$, except for some of these pairs. (\emph{Note added on 30~December 2026.} The conjecture is now proved also for $d\le62$ and for $\min\{s,d-s\}\le15$, in part with the help of a computer, in exact and ball arithmetic; the present list of pairs is on problem sheet N041 of the same collection.)
```

## 31 December 2026, 14:35 PT: a dated note on integer orders (no change of version)

From `main.tex` md5 `f5bfb7e410c50cee935c4d075b7f3d0f` to `dfa0d036f8f1f97f929d31f276912067`. The old text occurs exactly once in the old file; the new text is the old one with the note added at its end.

Old:
```latex
For the other integers $1<s<d$ we do not know whether the boundedness of all homogeneous odd operators implies it.
```
New:
```latex
For the other integers $1<s<d$ we do not know whether the boundedness of all homogeneous odd operators implies it. (\emph{Note added on 31~December 2026.} The boundedness of the $s$-Riesz transform alone is now known to imply this condition also for all integers $1<s<d$ with $d\le64$ or $\min\{s,d-s\}\le15$, in part with the help of a computer, in exact and ball arithmetic; the present list of pairs is on problem sheet N050 of the same collection.)
```
