Curated by Paata Ivanisvili

# Revisions of paper/coefficient-problem-banach

## Version 2.1, final version (29 December 2026, 18:08 PT)

Two paper audits of Section 8 and of the other new sentences of version 2.1 (`main.tex` md5 `7f41cdc2e9fc33ce1a128a9c475eb02e`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 0 and 1): `AUDIT_paper_1_v2_1.md` (A1), `AUDIT_paper_2_v2_1.md` (A2). All fixes are applied. No statement, no proof, no constant and no number has changed. 18 pages, 19 references. New: `main.tex` md5 `28540406e268d4ff6724973d741b92bb`. The complete difference is in `code_audit1_v2_1/merged_fixes.diff`.

| Finding | Answer | Place |
|---|---|---|
| A2 no. 1 (minor): "under the assumptions of Corollary 5" contains a condition on (a_j) that is not needed | the hypotheses are written out: (1.1) and finitely C₀-large | paragraph after Corollary 5 |
| A1 no. 4 (cosmetic): "up to such a factor" | "up to powers of logarithms" (abstract: 1918 characters, limit 1920) | abstract |
| A1 no. 5 = A2 no. 5 (cosmetic): indices with a_j = 0, finite families | one sentence (text of A2) | before the proof of Proposition 8.1 |
| A2 no. 3 (cosmetic): "can be stated in terms of the weak* topology" | "has a consequence for the weak* topology" | text before Remark 8.2 |
| A2 no. 4 (cosmetic, credit) | two sentences on what Kadets' argument and the complex plank theorem of Ball give in a real Hilbert space; the merger checked Theorem 3.1, (c) ⇒ (a), in arXiv:math/0312131 | text before Remark 8.2 |
| A1 no. 2 = A2 no. 2 (cosmetic): "Combinations F+λF′ … do not help" | text of A2: only the attempt with a measure of the bad λ gives nothing new | Remark 8.2(a), beginning |
| A1 no. 1 (cosmetic): Ball's theorem needs inf‖x_j‖ > 0 | "Since X is finitely C₀-large, ‖x_j‖ ≥ 1/C₀ for all j" | Remark 8.2(a), end |
| A1 no. 3 (cosmetic) | shorter: x_0(F) = 1 ≥ a_0 and x_(n,l)(F′) = a_(n,l) | Remark 8.2(b) |

Not used: the example in A1 no. 2 (combinations fail in general also for another reason); the shorter text of A2 was taken.

## Version 2.1 (29 December 2026, 15:34 PT): a solution with two elements

Previous version: `main.tex` md5 `8750af20b75f3cced373c3b6dfddd379`, `main.pdf` md5 `963d0193256f67cbfd31f0ccdd70f656`. New: `main.tex` md5 `7f41cdc2e9fc33ce1a128a9c475eb02e`, 18 pages, 19 references. Source: target `targets/sidon-spectra-uniform`, Part C (hostile audit VALID, blind reconstruction PROVED). No theorem, proof or constant of version 2 changed. The numbers of all statements, equations and sections of version 2 are unchanged; the references from [12] on are shifted by one.

1. **New Section 8**, "Finite subfamilies: a solution with two elements": Proposition 8.1, Remark 8.2, equations (8.1)–(8.4). It stands before the Acknowledgments.
2. After Corollary 5, one new paragraph: "Nothing is lost if one allows two elements of X: …".
3. Section 1.4, last paragraph: "and Section 8 in version 2.1.) Proposition 8.1 is also new as far as we know; its proof is an elementary construction with blocks and gaps."
4. Section 1.6 (1), one sentence at the end: "For the second question Proposition 8.1 shows that two elements of X are always enough; the question is whether one can do with one."
5. New reference [12] (V. Kadets, 2004).
6. Version line: "Version 2.1, 29 December 2026".
7. Abstract. New sentence before the last one: "If all finite problems have solutions of bounded norm, there are F, F′ ∈ X with max(|x_j(F)|,|x_j(F′)|) ≥ a_j for all j." To make room for it (limit 1920 characters, now 1911):
   - "Let X be a Banach space, and let {x_j} be a finite or countable family of functionals on X with" → "Let {x_j} be a finite or countable family of functionals on a Banach space X with"
   - "One can even achieve" → "One can achieve"; "for all square-summable families" → "for square-summable families"; "So for m functionals" → "For m functionals"
   - "questions of Ball on spaces of cotype 2 and of Nazarov on finite subfamilies have positive answers up to a power of a logarithm" → "questions of Ball on cotype 2 and of Nazarov on finite subfamilies have positive answers up to such a factor"
   - "with a small ε" → "with small ε"
   - "For real scalars the inequality Σ_j|x_j(f)|² ≤ ‖f‖² cannot be omitted" → "For real scalars the first inequality cannot be omitted"
   - "a bounded martingale in the dual space with a large quadratic variation" → "a bounded martingale with a large quadratic variation"
   - "The conjecture itself remains open" → "The conjecture remains open"

(At that time the new parts had not been read by the paper auditors; see the section above.)

## Version 2, final version (22 December 2026, 10:26 PT)

Two paper audits of draft 1 (`main.tex` md5 `b9d562d57d2db19f1e43739943978545`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 3 and 3): `AUDIT_paper_1_v2.md` (A1), `AUDIT_paper_2_v2.md` (A2). All fixes are applied. No statement, no proof, no constant and no number has changed. 17 pages, 18 references.

| Finding | Answer | Place |
|---|---|---|
| A1-1: the abstract has more characters than arXiv accepts (1920) | Done, text of A1 with two changes: see A2-1, and "the dual condition gives a solution" for "under the dual condition there is a solution". 1914 characters, counted without private macros | abstract |
| A2-1: "the signs in the dual condition" is not understandable | Done: "the signs of the x_j(f) in the dual condition" | abstract |
| A1-2, A2-2: how Theorem 5.3 of [LS] is used | Done, both together: the space of sequences is regarded as a subspace of L²[0,1] by means of an orthonormal sequence (A2; that theorem is stated for a probability space), and for real scalars some family (±b_j) is a limit of families (x_j(f)) with ‖f‖ ≤ 1 (A1) | Section 1.3, after Theorem 8 |
| A1-3: "it cannot even be taken …, not even if" | Done | Section 1.3, before Proposition 10 |
| A2-3: a_j > 0 for j ∈ B, so w > 0 | Done | proof of Lemma 6.1 |
| A1, remark: a sentence of Section 1.3 is repeated in Section 1.6 (1) | Not changed, see STATUS.md | – |
| A1, `optional.diff` | Not applied (not part of the task), see STATUS.md | – |

## Version 2, draft 1 (22 December 2026, 09:40 PT)

Reason: order of the coordinator (paper on the part of N141/N142 recorded on 22 December 2026, `targets/large-spaces-3/` and `targets/large-spaces-4/`). Version 1 is kept as `main_v1.tex`, `main_v1.pdf`, `STATUS_v1.md`. No theorem, proof or constant of version 1 changed, and no number of a theorem, equation or section, except that Sections 1.3, 1.4, 1.5 are now 1.4, 1.5, 1.6; the references from [10] on are shifted.

**Added (complete new text):** Section 1.3 (Theorem 8, Corollary 9, Propositions 10 and 11); the last paragraph of Section 1.5; Section 6 (proofs of Theorem 8 and Corollary 9); Section 7 (proofs of Propositions 10 and 11); references [10] (Erdős–Hajnal) and [17] (Pisier).

**Changed lines.** Each old text occurs exactly once in `main_v1.tex`, each new text exactly once in `main.tex`.

1. Author line, version line.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}} / \date{Version 2.0, 22 December 2026}`
2. Abstract, one sentence added.
   - Old: `have positive answers up to a power of a logarithm. We also show that nothing is lost`
   - New: `have positive answers up to a power of a logarithm. If $c=1-\eps$ with a small $\eps$, then the exponent $\gamma$ can be taken of the order $\sqrt\eps$, and for $m$ functionals the loss is bounded by an absolute constant as long as $\ln(em)\le\exp(c_0/\sqrt\eps)$. We also show that nothing is lost`
3. Abstract, one sentence added.
   - Old: `cannot be omitted. The conjecture itself remains open.`
   - New: `cannot be omitted. For the problem in $\R^m$ we prove that the signs in the dual condition cannot be taken from a bounded list, and that a large loss leads to a bounded martingale in the dual space with a large quadratic variation. The conjecture itself remains open.`
4. Section 1.4 (was 1.3), novelty.
   - Old: `As far as we know, the results of Section~\ref{ssec:results} are new.`
   - New: `As far as we know, the results of Sections~\ref{ssec:results} and~\ref{ssec:close} are new, except for the last statement of Proposition~\ref{prop:mart}. (Section~\ref{ssec:close} and Sections~\ref{sec:close} and~\ref{sec:fdq} were added in version~2 of this paper.)`
5. Section 1.6 (was 1.5), (1).
   - Old: `for every $p>1+2\log_2\frac1c$.`
   - New: `for every $p>1+2\log_2\frac1c$. If $c$ is close to $1$, then by Theorem~\ref{thm:close} the numbers $2+4\log_2\frac1c$ and $1+2\log_2\frac1c$ can be replaced by a constant times $\sqrt{1-c}$. But there is no $c<1$ for which we know whether $L(V)$ stays bounded.`
6. Section 3.2, label.
   - Old: `\subsection{Finite dimension: proof of Corollary \ref{cor:fd}}`
   - New: `\subsection{Finite dimension: proof of Corollary \ref{cor:fd}}\label{ssec:fd}`

## Version 1, final version (22 December 2026, 05:35 PT)

Two paper audits of draft 1 (`main.tex` md5 `d2abd1ff94f6b992b9758dc53a651364`), both ACCEPT WITH FIXES (FATAL 0, MAJOR 0; MINOR 6 and 8): `AUDIT_paper_1.md` (A1), `AUDIT_paper_2.md` (A2). All fixes are applied. No statement, no proof of a theorem and no constant has changed. 11 pages, 16 references (draft: 11 pages, 14 references).

| Finding | Answer | Place |
|---|---|---|
| A1-1: the example is for real scalars | Done, text of A1 | abstract |
| A1-2: complex scalars; Ball's complex plank theorem | Done, text of A1 with the addition "if z_j = 0 for all j", because the theorem has no shifts. Compared with the paper of Ball (Theorem 2: finitely many unit vectors, Σt_j² = 1) | after Proposition 7; new reference [2] |
| A1-3: for costs up to exp(bδ^(−α)), α < 2/3, X is known to be large | Done; the condition is written as an inequality, A(δ) ≤ A₀exp(bδ^(−α)), as in [6, Theorem 3] | Section 3.5 |
| A1-4: Corollary 4 concerns one half of Ball's guess | Done, with a reference to Remark 3.1 | before Corollary 4 |
| A1-5: "for convex bodies in ℝ^m" cannot be understood in the abstract | Done, text of A1 ("for m functionals"). The paper now says that the proof of Corollary 3 gives this for spaces of infinite dimension, too | abstract; after Corollary 5 |
| A1-6, A2-1: hypothesis of Theorem 6 in the abstract | Done, both together: "reflexive spaces that are 2-uniformly convex or, for complex scalars, 2-uniformly PL-convex" | abstract |
| A2-2: n ≥ 1, so that n − 1 can be used | Done, text of A2 | Section 2.4, Step 1; Section 2.5 |
| A2-3: direct proof of the dual condition for spaces that approximate the bounded functions | Done, text of A2; the mean over the signs is written as an expectation, and the convergence of the series is mentioned | Section 3.5 |
| A2-4: PL-convexity is used before it is explained | Done | Section 1.1 |
| A2-5: Johnson's bound log n is better in his special case and does not need (1.6) | Done | Section 1.3 |
| A2-6: "never close" in the example | Done: distance at least 2^(−1/2) | Section 1.4 |
| A2-7: the best exponent; c = 1 | Done | Section 1.5 (2) |
| A2-8: ℕ = {1,2,…} | Done | Section 1.2 |
| A1, optional 2: the other half of Ball's guess | Included as Remark 3.1 after a complete check (`SECOND_CHECK_optional.md`); shortened, r in place of q | Section 3.3; new reference [14] |
| A1, optional 1: one element for all levels | Checked, correct, not included: not part of the task of this merge | – |
| A2, Sections 5 and 6: Theorem 6 with shifts; loss in one stage | Not included: only one reader | – |

Changed passages were read line by line. The Khinchin inequality in Section 3.5 is used for real or complex coefficients with the constant 2^(−1/2); any constant that is at least 1/2, for example 3^(−1/2) from fourth moments, would be enough for the bound β/2.

## Version 1, draft 1 (22 December 2026, 04:50 PT)
`main.tex` md5 `d2abd1ff94f6b992b9758dc53a651364`, `main.pdf` md5 `fc9ea172730bfb18fbcbda39d1251852`. Its sources and its deviations from the reports of the target are listed in STATUS.md.

## Dated note, 30 December 2026, 01:20 PT

Added after item (2) of the subsection "What remains open", together with two entries at the end of the bibliography (so no number of a reference changed):

```latex
\emph{Note added on 30 December 2026.} Two companion papers continue this work. There is an absolute constant $C$ with $L(V)\le C\,d(V)^{-6}\ln(em)$ for all $m$ and all compact absolutely convex sets $V\subset B^m$ with $d(V)>0$ \cite[Corollary~4]{MART}, so that the exponent in Corollary~\ref{cor:fd} can be replaced by $1$. Nothing is lost if, for example, the closed linear span of the $x_j$ in $X^*$ is a UMD space \cite[Theorem~1]{MART}. The conjecture is true if and only if for every $c>0$ the numbers $L(V)$ with $d(V)\ge c$ are bounded, and this would also give a positive answer to the second question \cite[Theorem~2]{RED}. For real scalars and small $\eps$ the condition $d(V)\ge1-\eps$ implies $L(V)\le C(\ln(em))^{C\eps}$ \cite[Theorem~8]{RED}; compare \eqref{eq:closefd}. The two questions of Nazarov are still open.
```

**The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed.

## Dated note (06:16 PT, 30 December 2026): Remark 8.2, new part (c)

1. `main.tex`, line 713 of the old text (Remark 8.2, new part (c); inserted)
   - Old:
```
we have $x_0(F)=1\ge a_0$ and $x_{n,l}(F')=n/r_n=a_{n,l}$ for all $n$ and $l$.
```
   - New:
```
we have $x_0(F)=1\ge a_0$ and $x_{n,l}(F')=n/r_n=a_{n,l}$ for all $n$ and $l$.

(c) (Added on 30~December 2026.) The sets of indices for the two elements can be chosen independently of the numbers $a_j$. If $X$ is finitely $C$-large, then there are disjoint sets $A$, $B$ with $A\cup B=\N$ such that for every $C'>C$ and all $(a_j)$ there are $F,F'\in X$ of norm at most $C'|a|$ with $|x_j(F)|\ge a_j$ for $j\in A$ and $|x_j(F')|\ge a_j$ for $j\in B$ \cite[Theorem~1(a)]{FS}. There both norms can be of the size $C|a|$, whereas Proposition~\ref{prop:two} gives $\|F'\|\le\eps$.
```
2. `main.tex`, line 741 of the old text (bibliography; inserted)
   - Old:
```
\bibitem{HI}
```
   - New:
```
\bibitem{FS}
Curated by Paata Ivanisvili, \emph{Finite subsystems and large Banach spaces in the coefficient problem}, manuscript, 2026.

\bibitem{HI}
```

No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 dd10258e2cbdf3e75335281456558bec (before: 3e6e5e26a1d84cc8346894cb712eda07), `main.pdf` 18 pages.
