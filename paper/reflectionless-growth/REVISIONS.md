Curated by Paata Ivanisvili

# Revisions — paper/reflectionless-growth

## Revision 1
2026-12-08, 14:35 UTC, after paper audits 1 and 2, both PASS WITH FIXES.
- Audit files: `AUDIT_paper_1.md` (md5 6172f2c28adb23bcfd6efe59061fcbf6) and `AUDIT_paper_2.md`
  (md5 8fca69463c754c1ee408c8eab3e964b4).
- Before (revision 0): `main.tex` md5 6e4c3e22eac31e30c8460d3b9045794f, `main.pdf` md5 864eec0e054cf1ddd17f3717bf3d01a9,
  13 pp.
- After (revision 1): `main.tex` md5 00953388ee6fb597b30dcfd38bf2bc40, `main.pdf` md5 d2919194a3e6cec8b537f4f8e3b6e2ad,
  13 pp.

Every required fix of both audits is applied: audit 1 R1–R5 and audit 2 §6 Fixes 1–4. Audit 2's Fixes 1–4 address the
same passages as audit 1's R5, R1, R2 and R3; R4 is requested by audit 1 only. Where the two replacement texts differ, the
more precise one was taken verbatim, and the "Request" column says which and why. Line numbers refer to revision 0, as in
both audits; the other locations use the numbering of the compiled paper.

No statement of a theorem, proposition, lemma or corollary changed, no constant changed, and no other text changed: a word
diff against revision 0 shows exactly the five edits below. The numbering is unchanged. The §1.5 paragraph grows by about two
lines, which is absorbed on p. 5; pages 6–13 begin as before.

| Request | Location | Change |
|---|---|---|
| Audit 1 R5 = audit 2 Fix 1 (required; audit 1's text) | abstract, second-to-last sentence (l. 61) | "the same conclusion holds" → "a similar conclusion, with a larger constant, holds". Audit 2 proposed "with a worse constant". Audit 1's wording is the more precise one: it says how the explicit constant s(s+1)2^{2s+1} of the preceding sentence changes (Corollary 7.9 gives the factor Γ/(s(s+1)2^{2s+5}), for Γ ≥ 4, in place of Γ/(s(s+1)2^{2s+1})). |
| Audit 1 R1 = audit 2 Fix 2 (required; audit 2's text) | §1.5, first paragraph, fourth sentence (l. 200) | "A nice measure has infinite energy unless it is zero, and the coordinate functions cannot be used globally." → "A nonzero nice reflectionless measure has infinite mass (Lemma~\ref{lem:infinite}) and infinite energy \cite[\S1.3, p.~5]{JN2}, so the coordinate functions cannot be used globally." Audit 1 proposed "A nice reflectionless measure has infinite energy unless it is zero, and the coordinate functions cannot be used globally." Audit 2's text is the more precise one: it gives a source for each fact and names both properties that the argument of [JN2, Prop. 10.2], described in the preceding sentence, requires (a finite measure with finite energy). Checked: [JN2, (1.1)] is µ(B(x,r)) ≤ r^s, and reflectionlessness is invariant under µ ↦ cµ, so the statement of [JN2, §1.3, p. 5] covers every nonzero Λ-nice reflectionless measure. |
| Audit 1 R2 = audit 2 Fix 3 (required; audit 2's text) | §1.5, second paragraph, after the sentence on the proof of [CLL, Theorem 1.1] (l. 202) | inserted: "In \cite{CLL}, reflectionless measures are in addition required to have uniformly $L^2(\mu)$-bounded truncated Riesz transforms \cite[Definition~2.1]{CLL}, a condition not assumed here." Audit 1 proposed a parenthesis with the same content after "is supported in a translate of $P$". Audit 2's text is the more precise one: it cites the exact place of the condition, [CLL, Definition 2.1] (arXiv v1, p. 6; checked). |
| Audit 1 R3 = audit 2 Fix 4 (required; identical texts) | §6, proof of Corollary D(ii) (l. 417) | "$D(p,t)<D_j$" → "$D(p,t)\le D_j$". The strict inequality fails when D_j = 0; the proof uses only "≤". |
| Audit 1 R4 (required; audit 1 only) | Remark 8.2(a) (l. 548) | "is at most $\frac12<\frac s2$." → "is at most $\frac12$, which is less than $\frac s2$ for $s>1$." Section 8 allows s = 1, where ½ = s/2. |

Outside the paper: `STATUS.md` updated (md5 values, the CLL item and the credits paragraph to match the new §1.5 text, the
table rows of Corollary D, Corollary 7.9 and Remark 8.2, the audit record, the status line).

Not applied: the optional suggestions, because this revision is restricted to the required fixes. These are audit 1 O1
("comparable to" instead of "proportional to"), O2 (growth rates in §1.4), O3 ("All the main proofs"), and audit 2 §7
suggestions 1 (growth rates in §1.4), 2 (a direct proof of infinite energy via Proposition 7.1) and 3 (the exact values of
X/ρ₂ in §9.2(a)).

Build: four pdflatex passes, each with exit code 0. No warnings, no undefined references or citations, no over- or underfull
boxes, 13 pp. The PDF metadata are unchanged (Title, Author "Curated by Paata Ivanisvili", Creator and Producer empty). The
author line and the acknowledgment line are unchanged. The build was done in /tmp, and no auxiliary files are in this
directory.

## Version 2
2026-12-08, 17:28 UTC. This is a new version with a new main result (the power lower bound, Theorem 1), not a revision in
response to paper audits. It follows the coordinator's verdict on the second pass in `targets/reflectionless-growth/AUDIT.md`
("Paper version 2: make Corollary 8.3 the headline").
- Before (version 1, revision 1): `main.tex` md5 00953388ee6fb597b30dcfd38bf2bc40, `main.pdf` md5
  d2919194a3e6cec8b537f4f8e3b6e2ad, 13 pp.
- After (version 2): `main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5 e88870248c097b67c08643f2d0941833,
  25 pp.
- The new title, the numbering map, the sources, the new results and their verification status, the fixes of hostile audit B,
  the flagged items and the changes in §§1–8 are recorded in `STATUS.md`, section "# Version 2". In §§2–8 only three passages
  changed: the variable in (M2), Remark 8.1(d) and the last sentence of Remark 8.2(c).

## Version 2, revision 1
2026-12-08, 18:00 UTC. This revision follows the two version-2 paper audits, both PASS WITH FIXES and both without a
mathematical error.
- Audit files: `AUDIT_paper_1_v2.md` (md5 7bb1a1ea21eadf31d8f9f9425760ea4f; required fix R1 in §6) and `AUDIT_paper_2_v2.md`
  (md5 fe52879bb74c81849a96682b245dc6b0; required Fixes 1 and 2 in §5).
- Before (version 2): `main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5 e88870248c097b67c08643f2d0941833,
  25 pp.
- After (version 2, revision 1): `main.tex` md5 def5dd6777232e9309c7583c82ec1763, `main.pdf` md5
  0fea57a789323a170ba1bced23183cf2, 25 pp.

Every required fix is applied: audit 1 R1, and audit 2 Fixes 1 and 2. Audit 1 R1 and audit 2 Fix 1 concern the same passage, and
for it one text combining both auditors' wording was used (explained below). Line numbers refer to version 2, as in both
audits.

No statement, proof or constant changed, and no other text changed. A token diff against version 2 shows exactly the three edits
below. The numbering is unchanged. Every label has the same number and page as in version 2, and every page begins as before.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (first replacement) | §13.2(d), list of tested measures (l. 1122) | "computed exactly: uniform, power-law, …" → "computed exactly: $1500$ equally spaced atoms, power-law, …". This is audit 1's text, verbatim. |
| Audit 1 R1 (second replacement) = audit 2 Fix 1 (combined text) | §13.2(d), the sentence on the uniform measure (l. 1122) | "For the uniform measure on the interval the ratio equals …, which is $19.3$ for $s=1.95$ and grows like $(2-s)^{-1}$ (Remark~\ref{rem:cut}(a))." → "For the normalized length measure on the interval, the limit of equally spaced atoms, the ratio equals …, which is $19.3$ for $s=1.95$ and grows like $(2-s)^{-1}$ (Remark~\ref{rem:cut}(a)); its approximation by $1500$ equally spaced atoms, one of the measures above, gives only $5.9$ for $s=1.95$, because for $s$ close to $2$ most of this value comes from pairs at distance less than the spacing of the atoms." The formula is unchanged. |
| Audit 2 Fix 2 | Proposition 12.1, first sentence of the conclusion (l. 962) | "Then $(3\tau)^aM\le\Lambda T^s$, and there is a Borel set" → "Then $(3\tau)^aM\le\Lambda T^s$ (this inequality holds without \eqref{eq:Ha}), and there is a Borel set". This is audit 2's text, verbatim. |

How the combined text of §13.2(d) was chosen:
- Both audits require the same thing. The tested "uniform" measures are 1500 equally spaced atoms (median ratio 5.8653 at s = 1.95
  in `code/cut_lemma_tests_output.txt`), while 19.3 is the exact value for the length measure (19.342). Both audits have the
  value 5.9 and leave the formula and "grows like $(2-s)^{-1}$ (Remark~\ref{rem:cut}(a))" unchanged.
- The list of tested measures is audit 1's text. With it the list names the atomic measure, so audit 2's phrase "one of the
  measures above" refers to an item of the list.
- The sentence begins with audit 1's text "For the normalized length measure on the interval, the limit of equally spaced
  atoms", which names the measure precisely and says how it relates to the atoms. It replaces audit 2's "For the uniform (length)
  measure on the interval itself".
- The sentence then continues with the unchanged "which is $19.3$ … (Remark~\ref{rem:cut}(a))", followed by audit 2's clause,
  verbatim from the semicolon on.
- Audit 2's clause replaces audit 1's parenthesis "(for $1500$ equally spaced atoms it is $5.9$, because the limit is approached
  slowly when $s$ is close to $2$)". It states the same value and adds the reason why the limit is approached slowly.
- That reason was checked. For the normalized length measure, the pairs at distance less than δ contribute (δ/L)^{2−s}/(2−s) to
  the ratio at every cut away from the ends of the interval. For δ = L/1500 and s = 1.95 this is 13.87 of 19.34, as audit 2
  states (13.9).

Not applied, because this revision is restricted to the required fixes:
- audit 1's optional O1 (Theorem 12.5: the reference for (3τ)^aM ≤ Λ(τρ)^s). After audit 2's Fix 2, Proposition 12.1 states
  this inequality without (12.2), which is the form that Theorem 12.5 cites;
- audit 1's optional O2 (§1.5, "$a_0\le\frac12<\frac s2$") and O3 (Lemma 9.9, a smaller factor);
- audit 2's optional O1 (§1.6, the far cut for 1 < s < 2), O2 (global cut-lemma constants in §13.2(d)) and O3 (the exponent
  b_*(s) itself for s > 2).

Audit 1 §8 (remarks on `STATUS.md`, records only) is addressed in `STATUS.md`, "Version 2, revision 1".

Build: four pdflatex passes plus a fifth to confirm that the `.aux` file is stable, each with exit code 0. Passes 4 and 5 have no
warnings, no undefined references or citations and no over- or underfull boxes; 25 pp.
- The PDF metadata are unchanged: Title, Author "Curated by Paata Ivanisvili", and empty Creator and Producer.
- The author line and the acknowledgment line are unchanged.
- The build was done in /tmp, and there are no auxiliary files in this directory. `code/` is unchanged.

## Version 3 (15:30 PT, 29 December 2026): larger exponents along a sequence of radii

Reason: target `riesz-reflectionless-additions`, Part B (hostile audit and blind reconstruction passed; `targets/riesz-reflectionless-additions/AUDIT.md`). All numbers of the older theorems, equations, problems and sections are unchanged (checked with the label files of both versions: 91 old labels, no change).

New:
1. **Theorem 3** in Section 1.4 with the paragraph after it.
2. **Section 14**, "Larger exponents along a sequence of radii": Proposition 14.3, Lemmas 14.4, 14.6, 14.7, Proposition 14.9, Lemma 14.12, Remarks 14.21 to 14.23, and the credits (paragraph "What is known").
3. References [Ang], [CWY], [Eil].
4. `code/gamma_phase_exact.py` with its output (exact arithmetic for Lemma 14.7).

Changed sentences:
- Date line "Version 3, 29 December 2026" (the earlier versions had no date line).
- Abstract: the sentence on sequences of radii, the statement of what is answered, one sentence on the method and on Eilertsen's theorem.
- Section 1.1, last paragraph; Section 1.3, last sentence; Section 1.6, credits: one sentence on Theorem 3; Section 1.7: what is proved and open along a sequence of radii; Section 1.8: one sentence.
- Section 13: first paragraph; the paragraph after Problem 2 (its first question is answered for all s, its second question for more s).

No old theorem, proof or constant changed. Title and acknowledgment unchanged.
Before: `main.tex` md5 a6b5e4cc68ab8900a2a4a52286ed3897 (25 pages). After: `main.tex` md5 8cbb27892ded559bc9a118406006597e, 31 pages. Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Version 3, final (29 December 2026, 17:41 PT): fixes of the two paper audits

Before: `main.tex` md5 8cbb27892ded559bc9a118406006597e (31 pages). After: `main.tex` md5 f9b3b5cc6699a62d57411efe0c69568c, 32 pages.
1. New Lemma 14.24 (the set of the pairs (s, κ) that satisfy (14.2) is open; for s > 5 the condition holds for all κ < 4+ε) with proof, one sentence on end points, and new Remark 14.25 (it is enough to require (14.2) for l = 0). Both stand at the end of Section 14; no old number changed.
2. Theorem 3(ii). Old: "for every $g<4$, if $s\ge5$". New: "for every $g<4+\eps$ with some $\eps=\eps(d,s)>0$, if $s>5$" (the case s = 5 is contained in (i)). Its proof uses Lemma 14.24.
3. The range of s with exponents above s/2 along a sequence of radii: "2 < s < 8" → "2 < s ≤ 8" in the abstract, in the paragraph after Theorem 3, in Sections 1.7 and 13 and in Remark 14.21; "for every g < 4 if s ≥ 5" → "for every g ≤ 4 if s > 5" in the abstract; the open range is now s = 2 (d ≥ 4) and a part of 8 < s < d−7 (d ≥ 23) (Sections 1.7, 13); Remark 14.22(b): "s ≥ 8" → "s > 8"; Remark 14.23, last sentence: d = 20, 21 and 22.
4. Abstract: "for $1<s<d-1$" added in the sentence on sequences of radii.
5. Section 14, "What is known": the method of diagonalization and formula (i) of Lemma 14.12 credited to [Eil]; the sentence on biharmonic maps made precise; case (a) of Lemma 14.4 "for $s\le5$".
6. After (14.11): "because $0<b<\tau$". Section 14.3, Step 1: "because $K$ is odd".

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, no warnings, no undefined references, no overfull boxes.

## Dated notes (29 December 2026, 23:00 PT)

29 December 2026, 23:00 PT: three dated notes (Section 1.7, after Problem 2, Remark 14.22(b)) and one reference: `paper/reflectionless-all-dimensions` covers the range 8 < s < d−7 along a sequence of radii. In Remark 14.22(b) "the fields X_p do not give" is replaced by "the argument of this section gives no". No theorem and no proof changed. (Texts from the merge of the audits of `paper/reflectionless-all-dimensions`.) `main.tex` md5 ddffbe28102237f72c3c8aa63f1fe573.
