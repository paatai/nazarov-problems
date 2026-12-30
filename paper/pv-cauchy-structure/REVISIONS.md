Curated by Paata Ivanisvili

# REVISIONS — paper/pv-cauchy-structure

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | d9210f8d80d42ebe313282548f62592e | 783 lines, 17 pages; read completely by both paper auditors |
| **final** | 594d667508d281b8b3ce8ffa79666ba0 | 792 lines, 17 pages (06:53 PT, 22 December 2026) |
| final, with two more references | 0d2c61d0ac926ec28a315c8ef37b4276 | 798 lines, 17 pages (16:55 PT, 22 December 2026); only the change in the last section |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (F1–F13, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (1–11, `code_audit2/fixes.diff`), M = the merger. These are all changes. Numbers of sections, statements and formulas are the same as in draft 1.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract | "For positive measures and for complex measures of finite upper linear density this was proved in an earlier paper"; before: "This was known for …" | A1-F13 | A1 |
| Section 1.2, after Theorem 2 | Tolsa's two hypotheses are named (Theorems 1.1 and 1.3 of his paper); condition (1.1) is formally weaker than each of them | A1-F2, A2-2 | A1 |
| Theorem 2(b), Sections 1.3, 7, Remark 10.1 | the part of zero density is called μ°; before: μ₀, the name of the localized measure in Sections 6 and 7 | A1-F3, A2-9 | A1 |
| Theorem 4 | the principal values h and b_pv exist almost everywhere | A1-F11 | A1 |
| After Theorem 4 | "complex solutions without atoms, but no positive ones" (a point mass is a positive solution) | A1-F6, A2-3 | A1 |
| Before Corollary 1.2 | Conjecture 5.13 is a conjecture; Problem 5.1 asks the question for compact polar sets | A1-F7, A2-4 | A1 |
| Corollary 1.2 and its proof | "contains no interval"; before: "without interior points" | A1-F8; in the proof M | A1, M |
| Section 1.3, complex measures | credit: solutions without atoms on a line are absolutely continuous (remark at the end of [MPV], from [JP]); C¹ curves [JP, Theorem 1.4 and Section 4.1]; "not carried by countably many C¹ curves" | A1-F4, A2-5 | A1 |
| Section 1.3, solutions on the line | without the hypothesis of [MPV, Theorem 5.4] the principal value of the harmonic measure vanishes almost everywhere with respect to length [NVY, Theorem 1.1]; measures with this weaker property can have a singular continuous part [Li, Theorem 1.1], solutions cannot | A2-6 (second half), A2-7 | A2 |
| Section 1.4 | hypothesis on F as in (N2) | A1-F12 | A1 |
| Section 1.4, item (3) | cΛ²; before: cA² | A1-F1, A2-1 | both |
| After Theorem A | why discs centred on the support suffice | A1-F10, A2-8 | A1 |
| Before the proof of Lemma 5.1 | reference to Preiss | A1-F5 | A1 |
| Lemma 5.2, end of Step 2 | the finite measure τ is supported in a point by Lemma 5.1; before: a separate argument for the same fact | A2-10 | A2 |
| Proof of Corollary 1.2, last lines | "−2πi times the density of ν_E at x"; before a formula with h, which is the test function in this proof | A1-F9 | A1 |
| Remark 10.3 | "every Borel subset" | A2-11 | A2 |
| Bibliography | new: Li, Nazarov–Volberg–Yuditskii (A2), Preiss (A1; data compared with Crossref) | | |

Not used: the first half of A2-6 (it holds only for the arXiv version of [MPV], see `STATUS.md`, Deviations), and the optional addition of audit 1.

Checked by the merger in the sources before use: [JP, Section 4.1] ("The requirement that μ is positive is not crucial as well"), [MPV, Theorem 5.4 and the final remark] in the published version, [VA, Section 5] (posed by Rakhmanov and Martínez-Finkelshtein, for compact sets of zero capacity), [NVY, Theorem 1.1], [Li, Theorem 1.1], and that Lemma 5.1 applies to τ (finite, (5.1) at every point of its support).

## Credit to earlier texts (22 December 2026, 16:55 PT)

Reason: message of the coordinator of 22 December 2026; `catalog/recheck/sweep5_A.md`, Section 5.

1. After Corollary 1.2. Old: "An unrefereed preprint \cite{Ko} announced a positive solution with this property before; its support is an interval, and the construction is different."
   New: "Such solutions were given before by Koide in an unrefereed preprint \cite{Ko} of 5~December 2026 and by V\'azquez Velasco in two unrefereed texts \cite{Vaz1,Vaz2}, which are public since 17~December 2026. Their measures are different from $\nu_E$; in \cite{Ko} and \cite{Vaz2} there are examples whose support is an interval."
2. Bibliography: new entries [Vaz1], [Vaz2] (commits 0c58188e0 and 768b6b6e4), before [Vo]. The number of Volberg's book changes from [28] to [30].

"Announced" became "given", because the whole text of Koide's preprint has been read now: it contains a complete proof.

## Note of 22 December 2026, 19:37 PT: a missing credit and a note on the open questions

1. `main.tex`, line 138
   - Old:
```
… continuous part \cite[Theorem~1.1]{Li}; by Theorem~\ref{thm:main}, solutions cannot.
```
   - New:
```
… continuous part \cite[Theorem~1.1]{Li}; by Theorem~\ref{thm:main}, solutions cannot. For bounded sets $E\subset\R$ of positive length the existence of non-zero complex solutions without atoms was known. For $1<p<2$ the functions $g\in L^p(E)$ with $C(g\,dx)=0$ almost everywhere on $E$ form the null space of the finite Hilbert transform on $L^p(E)$. Its dimension is $m$ if $E$ is a union of $m$ disjoint intervals (Widom \cite{Wi}, as quoted in \cite{Cl}), and it is infinite if $E$ is not a finite union of intervals up to a null set (Clancey \cite[Theorem~1]{Cl}).
```
2. `main.tex`, line 140
   - Old:
```
… stated, Theorem~\ref{thm:main} and Theorem~\ref{thm:sets}(b), (c) are new.
```
   - New:
```
… stated, Theorem~\ref{thm:main} and Theorem~\ref{thm:sets}(b), (c) are new; for subsets of a line, (c) was known by the results quoted above.
```
3. `main.tex`, line 701 (inserted)
```
\emph{Note added on 22 December 2026.} Partial answers are now in \cite{N054}. Let $E$ be a countably $1$-rectifiable Borel set with $\cH(E)<\infty$ and let $g\in L^1(\cH|_E)$. Then $C(g\,\cH|_E)=0$ almost everywhere on $E$ if and only if $g\,\cH|_E$ is a limit, in total variation, of explicit algebraic solutions without atoms on finite unions $\gamma^n$ of $C^1$ arcs with $\cH(E\,\triangle\,\gamma^n)\to0$. This is an approximation theorem and gives no parametrization of the weights; a parametrization is known only on a line and on a Lipschitz graph. In the space of non-empty compact sets with the Hausdorff metric, the sets that carry a non-zero positive solution without atoms form an analytic family that is not a Borel set. So these sets cannot be described by a condition that is built by countably many operations.
```
4. `main.tex`, line 711 (inserted)
```
\bibitem{Cl}
K.~F.~Clancey, \emph{On finite Hilbert transforms}, Trans. Amer. Math. Soc. \textbf{212} (1975), 347--354.
```
5. `main.tex`, line 762 (inserted)
```
\bibitem{N054}
Curated by Paata Ivanisvili, \emph{Measures in $\C$ whose principal-value Cauchy transform vanishes a.e.\ on the measure}, problem sheet N054 (with proofs) of a collection of open problems found in the papers of F.~Nazarov, December 2026.
```
6. `main.tex`, line 804 (inserted)
```
\bibitem{Wi}
H.~Widom, \emph{Singular integral equations in $L_p$}, Trans. Amer. Math. Soc. \textbf{97} (1960), no.~1, 131--160.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `8144e7a3c30b6ed319921bf1c224a300`, `main.pdf` md5 `94317f82cade6575f0f411af92821969`, 17 pages.

## Version 2 (16:02 PT, 29 December 2026): solutions with atoms and an integrable maximal function

Reason: target `riesz-reflectionless-additions`, Part D (hostile audit and blind reconstruction passed; `targets/riesz-reflectionless-additions/AUDIT.md`). All numbers of the older theorems, formulas and sections are unchanged (checked with the label files of both versions: 61 old labels, no change).

New:
1. **Section 11**, "Solutions with atoms and an integrable maximal function": Proposition 11.1, Remarks 11.2 (credit) and 11.3 (scope and examples).
2. Reference to O'Neil (1987); the later references have moved by one ([23] and higher).

Changed:
- Date line "Version 2, 29 December 2026" (the earlier versions had no date line).
- Abstract: one sentence. Section 1.2: one paragraph at the end ("Solutions with atoms").

No old theorem, proof or constant changed. Title and acknowledgment unchanged.
Before: `main.tex` md5 8144e7a3c30b6ed319921bf1c224a300 (17 pages). After: `main.tex` md5 54b051e2e02a2a1e91cace6691cfb0c3, 19 pages. Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, three runs, no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Version 2, final (29 December 2026, 17:45 PT): fixes of the two paper audits

Before: `main.tex` md5 54b051e2e02a2a1e91cace6691cfb0c3 (19 pages). After: `main.tex` md5 024853015a507e04a20456fd92361f85, 19 pages.
1. Abstract. Old: "For measures with atoms $m_j\delta_{z_j}$ and an integrable maximal Cauchy transform we show, …, that the principal values vanish if and only if …". New: "For measures with atoms $m_j\delta_{z_j}$ whose principal values exist $|\nu|$-almost everywhere and whose maximal Cauchy transform is integrable with respect to $|\nu|$ we show, …, that the principal values vanish $|\nu|$-almost everywhere if and only if …".
2. Section 1.2, last sentence of "Solutions with atoms": "It" → "Proposition 11.1".
3. Section 11, first paragraph. Old: "Their proof uses only once that there are no atoms. If atoms are allowed, it gives the following." New: "The hypothesis that there are no atoms is used at one place of their proof and is not repeated in the statement of the theorem; for $\nu=\delta_0$ the formula fails. If atoms are allowed, the proof gives the following."
4. Proof of Proposition 11.1(a): "an absolutely convergent series" added.
5. Remark 11.2: "stationary point vortices" → "an equilibrium of point vortices, in which all velocities are zero"; the kernels of [MPV, Theorem 2.6] are bounded outside every neighbourhood of 0.
6. Remark 11.3(b): "a positively oriented circle such that $0$ does not belong to the closed disc bounded by it", and one sentence on the hypotheses. Remark 11.3(c): one sentence on the hypotheses.

No number changed. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, no warnings, no undefined references, no overfull boxes.

## 29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public

The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `0a9bb576cd888c664ebea2668b23c285`, `main.pdf` md5 `64a162d4ab1ea827a7b3892b4b86f1bf`, 19 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `024853015a507e04a20456fd92361f85`, `main.pdf` md5 `c0a0e40732764c5af5782bfb31275e8c`.
