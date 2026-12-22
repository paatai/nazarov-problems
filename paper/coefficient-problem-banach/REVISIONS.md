Curated by Paata Ivanisvili

# Revisions of paper/coefficient-problem-banach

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
