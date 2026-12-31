Curated by Paata Ivanisvili

# Revisions — paper/reflectionless-products

## Revision 1
2026-12-08, 18:11 UTC, after paper audits 1 and 2, both PASS WITH FIXES.
- Audit files: `AUDIT_paper_1.md` (md5 45b7ba058df2feec6d800272d92205f6; required fixes F1–F3 in §9) and
  `AUDIT_paper_2.md` (md5 94ba6868f0f4f58f08768a96d4942227; one required fix, Fix 1).
- Before (revision 0): `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e, `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83,
  20 pp.
- After (revision 1): `main.tex` md5 e35809192222fc94b2c5cf9d10759adf, `main.pdf` md5 3df94d5b95085339465a25632bf15b59,
  20 pp.

Every required fix of both audits is applied, with the auditors' texts verbatim. Audit 2's Fix 1 concerns the same
passage as audit 1's F1, and audit 1's text is used for it (reasons below). F2 and F3 are requested by audit 1 only. Line
numbers refer to revision 0, as in both audits. Each edit replaces text within one source line, so the line numbers are the
same in revision 1.

No statement, proof or constant changed, and no other text changed: a word diff against revision 0 shows exactly the
three edits below, on lines 78, 186 and 573. The numbering is unchanged, and all 63 labels have the same numbers as in
revision 0. The paragraph after Corollary E is one line longer, which moves (2.7) from p. 6 to p. 7. Remark 4.4(a) is two
lines longer, which moves §8.2 and Lemma 8.2 from p. 17 to p. 18. Every other label is on the same page as in revision 0,
and the paper has no page references.

| Request | Location | Change |
|---|---|---|
| Audit 1 F1 = audit 2 Fix 1 (required by both audits; audit 1's text) | §1.2, last sentence of the paragraph that defines reflectionless measures (l. 78; PDF p. 2) | "(which requires, among other things, $\mu(B(x,r))\le\Lambda r^s$ for all balls); the three examples above all violate this bound for small $r$." → "(that is, $\mu(B(x,r))\le\Lambda r^s$ for all balls $B(x,r)$ and some $\Lambda>0$); the three examples above all violate this bound, $m_d$ for large $r$ and the two examples made of hyperplanes for small $r$." |
| Audit 1 F2 (required; audit 1 only) | Remark 4.4(a), the whole paragraph (l. 573; PDF p. 14) | "… By Theorem~\ref{thm:D}, $Z\cap U_0$ is $4$-dimensional for $N=3$, so near the lattice there are also reflectionless configurations with $w_1\ne w_2$, which are not of the form in Theorem~\ref{thm:C} even after translations and scalings; \S\ref{subsec:numerics}(b) contains a numerical example." → "… By Theorem~\ref{thm:D}(ii), $Z\cap U_0$ is the graph of a function of $(x_0,y)\in V_0$, so near the lattice there are also reflectionless configurations whose three weights $w_0,w_1,w_2$ are pairwise distinct. Translations and scalings preserve the property that two of the three weights in a period are equal, so these configurations are not of the form in Theorem~\ref{thm:C} even after translations and scalings; \S\ref{subsec:numerics}(b) contains a numerical example ($w=(1,1.1,0.95)$)." The first sentence of the paragraph ("(a) For $N=3$ and small $\delta$, … $w=(a/b,1,1)$.") is the same in both texts. |
| Audit 1 F3 (required; audit 1 only) | paragraph after Corollary E, last sentence (l. 186; PDF p. 4) | "Since $N$ is arbitrary, no finite or countable list of such families, each with a bounded number of parameters, contains all reflectionless product measures." → "Since $N$ is arbitrary, no finite list of such families, and no countable list of such families with a common bound on the number of parameters, contains all reflectionless product measures." |

Why the three passages were wrong:
- §1.2 (F1, Fix 1). [JN2] (arXiv v1, TeX l. 236, §2) defines "Λ-nice" as exactly the bound μ(B(x,r)) ≤ Λr^s, and
  "nice" as Λ-nice for some Λ > 0, so "among other things" was inaccurate. Also, m_d(B(x,r)) = ω_d r^d violates the bound
  for large r (since s < d), not for small r. The two examples made of hyperplanes violate it for small r (since s > d−1).
- Remark 4.4(a) (F2). The criterion w_1 ≠ w_2 does not exclude the measures of Theorem C up to translation. Translating
  such a measure by 1 gives the point x = (−δ, 0, δ), w = (1, a/b, 1) of Z ∩ U_0, which has w_1 ≠ w_2 when a ≠ b. The
  remark's conclusion holds for configurations whose three weights are pairwise distinct. Such configurations exist near
  the lattice because, by Theorem D(ii), Z ∩ U_0 is a graph over the open set V_0 of the variables (x_0, y). The example
  of §8.3(b), w = (1, 1.1, 0.95), has pairwise distinct weights.
- After Corollary E (F3). Corollary E covers a countable list only when the numbers of parameters have a common bound N.
  The old wording, "each with a bounded number of parameters", can be read as allowing the number of parameters to be
  unbounded along a countable list, and that statement is not proved.

How the text for §1.2 was chosen. The two replacement texts agree up to "violate this bound,". They differ only in how the
examples are named: audit 1 has "$m_d$ for large $r$ and the two examples made of hyperplanes for small $r$", and audit 2
has "the Lebesgue measure for large $r$ and the two hyperplane examples for small $r$". The mathematical content is the
same. Audit 1's text is used verbatim, so the sentence is one auditor's text and nothing is mixed. Audit 1's text was
chosen because it names the first example by the symbol $m_d$ of the quoted passage of [JNRT], which is where "the three
examples above" are listed. The symbol is unambiguous, whereas the next paragraph of §1.2 uses "the Lebesgue measure on
hyperplanes" and "the Lebesgue measure on ℝ^{d−1}" for other measures.

Not applied, because this revision is restricted to the required fixes (no other statement, proof or constant may change):
- audit 1 §10 (optional remarks): the wording "Shrinking $V_0'$ and then $V_0$ …" in the proof of Theorem D(ii); the
  wording of the sentence on a/b in §1.3 (l. 157); the remark in §8.2 that any such ρ_l is nonzero; the loose window bound
  in the proof of Proposition 4.3, which the auditor calls valid;
- audit 2 §5 (minor remarks, optional): (a) J. Elliott's priority for the case N = 1 of Getoor's formula; (b) the
  one-dimensional crystallization literature for §1.4 and Remark 4.4(b); (c) the abstract's "not equally spaced" family
  contains the case δ = 0, which the auditor calls harmless.

Outside the paper: `STATUS.md` is updated, covering the md5 values, the table rows of §1.2, Corollary E and Remark 4.4,
flagged item 3, the new audit record and the status line. `code/` is unchanged, and so are the audit files and the
auditors' directories `code_audit1/` and `code_audit2/`.

Build: four pdflatex passes in this directory, each with exit code 0. The log of the last pass has no warnings, no
undefined references or citations, and no over- or underfull boxes; the output has 20 pp.
- The PDF metadata are unchanged: Title, Author "Curated by Paata Ivanisvili", and empty Creator and Producer.
- The author line (l. 42) and the acknowledgment line (unnumbered subsection, l. 802–803) are unchanged.
- The auxiliary files (`main.aux`, `main.log`, `main.out`) were removed.
- A rebuild of the same `main.tex`, copied alone into a fresh /tmp directory, gives a PDF identical to `main.pdf` after
  masking /CreationDate, /ModDate and /ID.

## Version 2, revision 1 (2026-12-09 00:34 PT, coordinator)
Applied with the auditors' exact texts:
- Audit 1 F1 (§1.7, l. 282): "The audit found no fatal and no serious mathematical issue in the second pass; it required the attribution ... and, among nine minor fixes, a correct description of the relation between Theorems K and F."
- Audit 1 F2 (§9.3(k), l. 1190): the claims D(β/2) = 0 up to 10⁻²⁵ and D < 0 below β/2 restricted to β ∈ {0.3, 0.8}, λ ∈ {1.25, 2, 30} (the pairs the script checks).
- Audit 2 Fix 1 (§1.7, l. 282): the first-pass verification sentence now has two qualifications (Theorem D(iii): the reconstruction proved only a dimension bound; Corollary E: our formulation, at the audit's request).
No other change. Clean build, 30 pp.


## Version 18 (16:03 PT, 29 December 2026): measures with a continuous field

Reason: target `riesz-reflectionless-additions`, Part C (hostile audit and blind reconstruction passed, with one correction of the statement; `targets/riesz-reflectionless-additions/AUDIT.md`). All numbers of the older theorems, formulas, problems and sections are unchanged (checked with the label files of both versions: 416 old labels, no change). (The records of versions 3 to 17 are in `STATUS.md`.)

New:
1. **Theorem CF** in Section 1.10, after the paragraph on Section 23, with one paragraph before and one after it.
2. **Section 25**, "Measures with a continuous field": Lemma 25.2, Proposition 25.3, Lemmas 25.4 to 25.6 and 25.11, the proof of Theorem CF, Remark 25.13, credits.
3. References [BnB], [CRS], [CSi], [CSS].

Changed:
- Date line "Version 18, 29 December 2026" (the earlier versions had no date line).
- Abstract: the last sentence is new. To make room on page 1, remarks on the history of the versions were removed ("which settles … the growth conjecture of the second version", "which answers a question of the third version", "which answers the question of the first version", "Earlier versions proved these statements under …", "which refutes a structure statement of the earlier versions"); no mathematical statement of the abstract was dropped.
- Section 1.12 (Scope): one sentence added, one changed. Section 1.13 (Verification): new paragraph "Results added in version 18"; the paragraph "Markers" names Section 25 and versions 4 to 18. Section 1.14 (Organization): one sentence.
- Section 24.1, after the problem "Beyond products": one sentence.

No old theorem, proof or constant changed. Title and acknowledgment unchanged.
Before: `main.tex` md5 2b5f02bc96f4b23c9fe9e4fd338a6836 (154 pages). After: `main.tex` md5 72c813efac3df81a655f9b9836b45ca6, 160 pages. Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Version 18, final (29 December 2026, 17:44 PT): fixes of the two paper audits

Before: `main.tex` md5 72c813efac3df81a655f9b9836b45ca6 (160 pages). After: `main.tex` md5 5fa897e33351e774f4bc8e81bd02703f, 160 pages.
1. Section 25, first paragraph. Old: "and it does not use the results of Sections 2–23." New: "From Sections 2–23 the proofs use only the elementary Remark 2.9(c)."
2. Before Lemma 25.5: two sentences on the Martin representation of [BKK, Theorems 2 and 3].
3. (P1): "by [BKK, (19)], applied with $D$ in place of $U$ and $B_r$ in place of $D$". (P2): "[BKK, Section 2, after (19)]; recall that $D$ is bounded".
4. Remark 25.13(a): the third sentence replaced by four sentences (continuity of the field, Theorem I, sign of $F\cdot e_d$, mean value property).
5. New Remark 25.14 (a continuous field implies diffuseness), and one sentence on it in Section 1.13.
6. Abstract: "the same lower bound holds" → "the lower bound $\nu([0,R])\ge cR^{1+\beta/2}$ holds, too".

No number changed. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, no warnings, no undefined references, no overfull boxes.

## Dated notes (29 December 2026, 23:00 PT)

29 December 2026, 23:00 PT: one dated note after the problem "Beyond products" and one reference: the measure on two orthogonal hyperplanes (`paper/reflectionless-all-dimensions`, Theorem 1.6(b)) answers two of the open questions there for s = d−1+0.42505…. No theorem and no proof changed. 161 pages. `main.tex` md5 4e33c81b0af091a42b4030821cf279ae.

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.12, first sentence, added: "(\emph{Note added on 31 December 2026:} for product measures it is now known; see the first paragraph of Section~\ref{sec:open}.)"
2. Section 24, first paragraph, after the sentence that ends with "is partial", added: "(\emph{Note added on 31 December 2026.} All $k$-reflectionless measures on $\R$, and so all reflectionless product measures, are now described by their ordered masses; see item~(36) on the problem sheet N060 of this project. For measures that are not products the problem is still open.)"
3. Section 24.1, after the note of 29 December 2026, added: "\emph{Note added on 31 December 2026.} The questions of this paragraph are now answered for every $s\in(d-1,d)$; see items (37), (38) and~(40) on the problem sheet N060 of this project. The rotation-invariant reflectionless measures are described by their ordered masses, and so are the products of such measures with Lebesgue measures, for instance measures on cylinders. There are reflectionless measures that are invariant under no nontrivial one-parameter group of rigid motions. For every $s$ there is a reflectionless measure on $L_1\cup L_2$ with $\gamma\in(d-1,d)$. A description of all reflectionless measures is still open."

No theorem, proof or number changed. The new text was not read by the paper auditors. 161 pages. `main.tex` md5 `7386df9240b6fb7451fadf2473ffc4b1` (before: `4e33c81b0af091a42b4030821cf279ae`), `main.pdf` md5 `7aca9fcd7a80f36ced184916856b6f54` (before: `a025c0c05e8dc9a7a4612675bc3ac337`).
