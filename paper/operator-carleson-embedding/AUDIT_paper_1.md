Curated by Paata Ivanisvili

# Paper audit 1 — `paper/operator-carleson-embedding/main.tex` (N010, partial)

22 December 2026, 08:55–09:27 PT. Final version.

**Audited version.** md5 `2b9c3c112cbec65a8ec8740cec0f006a`, 17 pages, 18 references, the version named in the task; the same md5 at the end of the audit. It compiles without warnings, without undefined references and without overfull or underfull boxes.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 3, MINOR 9.**

All numbered statements are correct, and all proofs are complete and correct as printed, including everything that `STATUS.md` lists as not checked twice. There is one wrong sentence, the last one of Remark 5.2 (a comparison that no proof uses; its result is right). The three MAJOR issues concern credit and novelty: two constructions are closer to earlier work than the text says, and one novelty claim has no hedge and is within reach of a proof that the paper cites. The paper says clearly that it gives no characterization.

- `code_audit1/fixes.diff` (md5 `ce8bf3dd684fdb88869fb85b65074bb9`) contains all fixes of Sections 2 and 3; use `patch -p1` in the paper folder. After the patch: md5 `f3e9769b967563101def3ae2f98b0753`, 17 pages, no warnings.
- `code_audit1/optional.diff` (md5 `61db82ed399cd003c7a952cbb17be25a`) is applied **after** `fixes.diff`. It adds one remark with a complete proof and one reference (Section 4). It needs a second check. After it: md5 `0a418d6dc203691966a4747041cff530`, 18 pages, no warnings.

## 2. MAJOR

**MAJOR 1. Rydhe's transfer of the example to H² is not credited (Section 1.3, "The examples").** The text says "In Theorem 5(b) the Rademacher functions are replaced by lacunary monomials", as if this step were made here, and cites [Ry2] only for Proposition 1.2. But this is the subject of [Ry2]: Theorem 1.3 and Section 4 there transfer the example of [NTV] to H²(H). The vectors are ω_I = Σ_{l<j} a_{j−l} e^{2πi 2^l C_I} e_l with a_s = 1/(s (log N)^{1/2}), |I| = 2^{−j}; the measure is explicit, with the density φ⊗φ(1−|w|²)dA, φ analytic; the test function is Σ w^{2^l} e_l; the result is C(μ) ≥ c log d · Int(μ). *Fix (M1a):* two sentences. *Fix (M1b):* the corrigendum of [Ry2] (IMRN 2018, no. 24, p. 7776, DOI 10.1093/imrn/rnx161) is added to the bibliography.
Compared with [Ry2], Theorem 5(b) adds the order log² d and the bound for the transposed measure.

**MAJOR 2. Section 8.1 is the construction of Limani, Perfekt and Rydhe, not only a "device" from it.** The text credits [LPR] with the numbering of the vertices in two orders. In fact [LPR, Section 4.1] has the whole construction: the tree with two depth-first orders, a condition on binary digits of x and y at each vertex, disjoint blocks of digits for different vertices, the dyadic rectangles below the paths, total mass 1. [LPR, Lemma 4.1] has both estimates with the same proofs: the bound Σ_{R⊂Q}|R| ≤ |Q| for dyadic rectangles (Lemma 8.3: the determined vertices are common ancestors, the others are independent), and |∪R| ≤ 4/(n+4) by the recursion 1−(1−η/2)² ((8.2)). The paper simplifies the condition (one digit of each variable instead of a block, no smoothing), which is possible because it does not need the embedding theorem for this measure. *Fix (M2a, M2b):* the paragraph "The bidisc" and the beginning of Section 8.1 say this. What the paper adds is Lemma 8.1 and the statement on the adjoint test.

**MAJOR 3. "New are the order log² d, the explicit measure, and the consequence (c)" (Section 1.3, "Analytic and antianalytic functions").** (i) The claim has no "as far as we know". (ii) The order log² d and an explicit measure also follow from the proof of [Ry1, Corollary 1.11], which the paper cites. That proof has two steps: if φ is bounded and analytic, then φ'f = (φf)' − φf' shows that the measure (φ')*φ'(1−|z|²)dA embeds the analytic functions; and for a suitable φ, chosen by a Schur multiplier argument, it does not embed the antianalytic ones. Take φ(z) = Σ_{j≠k} (j−k)^{−1} z^{n_j+n_k} E_{jk} (matrix units E_{jk}, 1 ≤ j, k ≤ d, n_j = 4·16^{j−1}). Then ‖φ‖ ≤ π by Hilbert's inequality, so the first constant is at most 4π²; and the test function d^{−1/2}(z^{n_1},…,z^{n_d}) shows that the second one is at least c log² d (complete proof in `optional.diff`, twelve lines; numerical check in `checks.txt`, item 7). So a referee who knows [Ry1] will not accept the present sentence. (iii) The question is not quoted correctly: [NTV, Section 4, question 3] does not ask whether the two embeddings are equivalent. It says that "one suspects that a measure can be an embedding measure for analytic vector valued functions but not for antianalytic vector valued functions" and asks for an example. *Fix (M3):* the four sentences are rewritten; (c) is called new as far as we know.

## 3. MINOR

| | Place | Issue | Fix |
|---|---|---|---|
| m1 | Section 1.1 | [NTV] proves the failure for averages over dyadic arcs (Corollary 1.3 there), not for H²(H); for H²(H) it is [NPTV] (see [Ry2, Proposition 1.2]). | reworded |
| m2 | Section 1.1, text after Theorem 1 | "A test with a loss that does not depend on d would answer the question." Theorem 1 is such a test in the sense of the definition two sentences earlier. The reader must be told why it is not an answer. | "A condition on μ that is substantially simpler than the inequality C(μ) < ∞ itself …"; and after Theorem 1: "It does not answer the question, because …" |
| m3 | Remark 5.2, last sentence | "(Cd)^{2d} vectors x suffice" is wrong: \|k°_λ(z)\| can be about e^{d/2} (z = λ = 1−e^{−d}), so vectors at distance 1/(Cd) are not enough. With \|k°_λ\| ≤ 2e^{d/2} on \|z\| ≤ 1−e^{−d} one needs e^{Cd²} vectors, and the result exp(Cd²) stays. | corrected |
| m4 | Section 2.1 | Sections 7.1, 7.5 and Appendix A take only polynomials f. One clause is missing: this is enough in the definition of C(μ), because ‖f_n‖ ≤ ‖f‖ and ∫_K(dμf,f) = lim ∫_K(dμf_n,f_n). | added |
| m5 | definition of A(μ) | The left side is not defined if the function (1.3) is not in H². | "We put ‖J*_μ g‖ = ∞ if …" |
| m6 | Section 7.1 | (1.3) is stated for polynomials f, but it is used for f = k_{z_I}x. The equality is the reproducing property of k_{z_I}. | said |
| m7 | proof of Theorem 3 | "For large d it has at most …": d_0(ε) is already fixed at this place. | "If d_0(ε) is chosen large enough, …" |
| m8 | Section 1.6 | Appendix A is not mentioned, although Theorems 3 and 6 use it. | one sentence |
| m9 | "The bidisc" | Missing credit: Pott and Sadosky (J. Funct. Anal. 189 (2002), 475–495) deduced the infinite dimensional counterexample from Carleson's example on the bidisc; [Ry2, Section 1] says so. | one sentence, cited through [Ry2] |

## 4. Optional (`optional.diff`)

- **O1.** Remark 6.2: the second proof of Theorem 5(b) that is described under MAJOR 3, with all details. It gives a measure with a smooth density. No other proof depends on it. I recommend it, because fix M3 then has a proof in the paper.
- **O2.** "Adjoint tests": one sentence on Bickel, Culiuc, Treil and Wick (Trans. AMS 371 (2019), 6213–6240, arXiv:1611.06667, Theorem 4.1): two weight estimates with matrix measures for well localized operators, in which the operator and its adjoint are tested on 1_Q e and on a second class of simple functions, with constants C(d). I read the theorem in the arXiv version. This is the closest T(1) theorem with matrix measures that I know.

## 5. Proof check

One complete reading in which every estimate was derived again, and a second reading of Sections 4.3, 5.1, 7.2–7.5, 8.1 and Appendix A.

| Statement | Result |
|---|---|
| (1.1), first part; (2.1)–(2.4), Lemma 2.1 | correct ((2+π)\|I\| ≤ 6\|I\|; corner of Hilbert's matrix with p+q−1 = l−j) |
| Theorem 1 | correct, constant 36 in the second inequality |
| Lemma 4.2, (4.1)–(4.3), part (iii) of Proposition 4.1 | correct: Chernoff exponents 0.307d and 0.193d, both at least d/6; Gram matrix 2+nθ ≤ 3; bad arcs at most 2L^{−1/4}+2L^{−1}; trace at most 5 |
| Part (ii) of Proposition 4.1 (lower bound), (4.4) | correct: 6L^{−1/2}, 5L^{−1/4}, 12√5 ≤ 27, H_{l−1}/4 |
| Lemma 4.3 | correct. The matrix G in (4.5) does not depend on l; the past is deterministic on 𝒢; only the future uses that F is fixed; ‖B‖ ≤ 2nL^{−2}\|I\|, tr B ≤ 2n\|I\|; (4.6) |
| Part (i) of Proposition 4.1: union bound, and all arcs | correct |
| Theorems 2 and 3, Corollary 4(a), (b), Lemma 5.1 | correct; the case d < d_0(ε) is covered by ee*δ_0 |
| Theorem 5(a)–(d), Remark 6.1 | correct; see also below |
| Section 7: (7.1)–(7.10), Lemmas 7.1, 7.2, Proposition 7.3, upper bound in Theorem 6 | correct. There is no circle: (1.1) is applied to κ, and Appendix A does not use Theorem 6 |
| Lemma 7.4, lower bound in Theorem 6 | correct |
| Lemma 8.1, (8.1), (8.2), Lemma 8.3, symmetrization, Proposition 8.2, Theorem 7 | correct |
| Appendix A | correct |

**The six items that `STATUS.md` lists as not checked twice.**
1. *Appendix A* — proof complete and correct. Step 1: the formula for ∂∂̄(X^{−1}f,f) with ξ, η is right, and it gives (A.1). Step 2: ‖Φ(t)‖² ≤ 1/t on the slit, ≤ C_5 d on the circle; the conformal map and ω = (4/π) arctan √δ are right.
2. *Lemmas 7.4 and 8.1* — proof complete and correct (2Kμ(Q_I) ≤ 2t²|I|; the boxes with |I| < h do not meet the support).
3. *Remark 5.2* — result correct, last sentence of the proof wrong, see m3.
4. *Constant 10 in Theorem 5(b)* — correct: the Hilbert–Schmidt part has square at most 9.1·10^{−4}, and π²+10^{−3} < 10. Numerically C(μ̄) = 4.31 for d = 160.
5. *Lemma 8.3* — proof complete and correct. The determined vertices are closed under passing to ancestors and lie on one path, because each of them precedes every u ∈ V in both orders. I checked the bound for all α, β and n ≤ 7 by computer.
6. *The text after Theorem 5* — correct: μ̄(E) = Jμ(E)J, real coefficients, singular values, the set of scalar measures without labels, systems of sets that are symmetric about the real axis.

**The points named in the task.**
- *Small families:* the measure depends on the family, the family may depend on d, and c_ε depends on ε. The text says all this. The counting is right: exp(2 exp(d^{1−ε})) functions, 2Lⁿ arcs, exceptional probability exp(−dL²/(4n)) with log L ≈ d^{1−ε/2}. The families are fixed before the random vectors are drawn.
- *Symmetric conditions:* Theorem 5(c) is for each fixed d and for arbitrary functions S; no regularity of S is used. Correct.
- *Adjoint test:* both directions are proved, up to constants: C(μ) ≤ C log(d+1)A(μ) in general, and C(μ^♯) ≥ c log d · A(μ^♯) for the measure of Lemma 7.4 built from Theorem 5(b).
- *Definitions:* operator measure, (dμf,f) for analytic f (compression to the span of the coefficients, limit in total variation on compact sets), Int, C, A: sound, with m4 and m5.
- *No characterization:* said in the last sentence of the abstract and in Section 1.5. Not beyond the sheet N010, except for the constant 10 and the normalization in Theorem 7; both are proved.

## 6. Sources

| Reference | Opened by me | Result |
|---|---|---|
| [NTV] 1997 | complete | question 4 quoted literally; see m1 and MAJOR 3 for the other two places; Appendix A is the proof of Theorem 1.1 there, transferred to H², as the paper says; [Ka] is credited there as independent |
| [Go] 2002 | complete | weights, Hilbert's matrix and order log² d as described |
| [Ry1] 2017 | Introduction, Section 5 | Corollary 1.11 and "of an abstract nature" are right; see MAJOR 3 |
| [Ry2] 2018 | Introduction, Section 4 | Proposition 1.2 is right; see MAJOR 1 |
| [BP] 2010 | Theorem 2.4 | right; I derived the dyadic analogue of the upper bound in Theorem 6 from it |
| [CD] 2025 | Introduction, Section 3 | quotation literal; the symmetrization is Lemma 3.2 there |
| [LPR] 2026 | Introduction, Sections 2, 3.5, 4 | Theorem 1.1 is described correctly; see MAJOR 2 |
| [Ha], [Ma] | statements | described correctly |
| [Tr] 1989 | Section 2 (Russian text) | "in essence a Hankel operator" is right |
| [NPTV] 2002 | **not accessible** | known to me only through [Ry1], [Ry2], [Go], [BP] and its zbMATH review |
| [Ca], [Ch], [DP], [Ga], [Ka], [Pa], [Po] | no | standard statements, or cited through the papers above; Potapov's factorization is used in the usual form |

Bibliographic data agree with Crossref, zbMATH and arXiv. Own search (arXiv, 22 December 2026: Carleson embedding with operator, vector or matrix values; reproducing kernel thesis; Carleson measures on the bidisc; vectorial Hankel operators; testing conditions with matrix weights): nothing that contains Theorems 2, 3, 5(c), 6 or 7.

## 7. House style

Author line and `pdfauthor` are as required; one Acknowledgments subsection, the disclosure sentence occurs exactly once; no names of companies or products elsewhere, no e-mail addresses; no internal words. Title and abstract are accurate.

## 8. Proposals for the sheet N010 (not edited by me)

1. "Theorem 5" in the ideas of the proofs: instead of "(such trees with two orders are used in \cite{LPR26})" write "(this construction and both estimates are those of \cite[Section~4.1 and Lemma~4.1]{LPR26}, up to the choice of the parameters)".
2. "Credits", after the sentence on Goldberg's example: "Lacunary exponentials in place of the Rademacher functions were used before by Rydhe \cite[Theorem~1.3 and Section~4]{Ry18}, with loss at least $c\log d$."
3. "Credits", last sentence: after "the order $\log^2d$ in Theorem~3" add "(it can also be obtained from the proof of \cite[Corollary~1.11]{Ry17}, with Hilbert's matrix and lacunary exponents)".

## 9. Files

`code_audit1/fixes.diff`, `code_audit1/optional.diff`, `code_audit1/checks.py`, `code_audit1/checks.txt`. The numerical checks are evidence only: C(μ), C(μ̄) in Theorem 5(b) for d ≤ 160; Lemma 8.3 and (8.2) for n ≤ 7, exact enumeration for n = 2; the size of k°_λ in Remark 5.2; the integral in (7.7); the identity (7.9) for point masses; the measure of MAJOR 3 for d ≤ 160.

## Appendix. Exact texts

Each old text occurs exactly once in the audited `main.tex`.

**M1a.** Old:

```latex
In Theorem~\ref{thm:sym}(b) the Rademacher functions are replaced by lacunary monomials. In the proofs of
```

New:

```latex
In Theorem~\ref{thm:sym}(b) the Rademacher functions are replaced by lacunary monomials. Rydhe \cite[Theorem~1.3 and Section~4]{Ry2} did this before us, when he transferred the example of \cite{NTV} to $H^2$. His explicit measure has a density $\phi\phi^*$ of rank one with respect to the area measure with the weight $1-|z|^2$, where the analytic function $\phi$ is built from multiples of the vectors $\sum_{l<j}\frac1{j-l}\,\zeta_I^{2^l}e_l$, one for each dyadic arc $I$ with the centre $\zeta_I$ and $|I|=2^{-j}$; it shows that the box condition loses at least a factor of order $\log d$ on $H^2$. In the proofs of
```

**M1b.** Old:

```latex
no.~24, 7655--7680; arXiv:1608.06728
```

New:

```latex
no.~24, 7655--7680; corrigendum, ibid., 7776; arXiv:1608.06728
```

**M2a.** Old:

```latex
The measure in Theorem~\ref{thm:bidisc} is built on a binary tree whose vertices are numbered in two depth-first orders; this device is from \cite{LPR}. By Lemma~\ref{lem:sqrt2}, the qualitative part of Theorem~\ref{thm:bidisc} is a short consequence of the result in \cite{CD}.
```

New:

```latex
The main part of the construction for Theorem~\ref{thm:bidisc} is taken from \cite[Section~4.1]{LPR}, up to the choice of the parameters: a binary tree whose vertices are numbered in two depth-first orders, and a condition on binary digits at every vertex. The estimate for rectangles and the estimate for the area of the union are \cite[Lemma~4.1]{LPR}; we include the short proofs. The passage to $H^2(\D^2)$ by symmetrization is from \cite{CD}. What we add is Lemma~\ref{lem:sqrt2}, which leads from the condition on rectangles to the test of the adjoint operator. With this lemma the qualitative part of Theorem~\ref{thm:bidisc} follows already from the result in \cite{CD}.
```

**M2b.** Old:

```latex
Let $n\ge1$. Consider the full binary tree of depth $n$; the root has depth $0$,
```

New:

```latex
The construction in this subsection and the two estimates \eqref{eq:U} and Lemma~\ref{lem:rect} are those of \cite[Section~4.1 and Lemma~4.1]{LPR}, up to the choice of the parameters. There the condition at a vertex concerns blocks of digits of $x$ and $y$, because the measure is also required to be a Carleson measure for $H^2(\D^2)$; for our purpose one digit of $x$ and one digit of $y$ suffice.

Let $n\ge1$. Consider the full binary tree of depth $n$; the root has depth $0$,
```

**M3.** Old:

```latex
Whether the embeddings of analytic and of antianalytic functions are equivalent was asked in \cite{NTV,NPTV}, and Rydhe \cite[Corollary~1.11]{Ry1} answered this in the negative, with the help of examples of Davidson and Paulsen \cite{DP}. This is part~(d) of Theorem~\ref{thm:sym}. New are the order $\log^2d$, the explicit measure, and the consequence~(c) for conditions on $\mu$.
```

New:

```latex
Nazarov, Treil and Volberg suspected that the embedding of the analytic functions can be bounded when that of the antianalytic functions is not, and they asked for an example \cite[Section~4, question~3]{NTV}; according to \cite{Ry1} the question is repeated in \cite{NPTV}. Rydhe \cite[Corollary~1.11]{Ry1} proved that such measures exist, with the help of results of Davidson and Paulsen \cite{DP}. This is part~(d) of Theorem~\ref{thm:sym}. The order $\log^2d$ in part~(b) is not stated there, but it can also be obtained from his proof, if one uses in it Hilbert's matrix and lacunary exponents. The consequence~(c) for conditions on $\mu$ is new as far as we know.
```

**m1.** Old:

```latex
Nazarov, Treil and Volberg \cite{NTV} showed that Carleson's theorem does not hold for infinite dimensional $H$, and they asked \cite[Section~4, question~4]{NTV}:
```

New:

```latex
Nazarov, Treil and Volberg \cite{NTV} showed that the analogue of Carleson's theorem for averages over dyadic arcs does not hold for infinite dimensional $H$; for $H^2(H)$ this was shown in \cite{NPTV}, see Section~\ref{ss:known}. In \cite[Section~4, question~4]{NTV} the following question is asked:
```

**m2a.** Old:

```latex
A test with a loss that does not depend on $d$ would answer the question.
```

New:

```latex
A condition on $\mu$ that is substantially simpler than the inequality $C(\mu)<\infty$ itself, and that has a loss independent of $d$, would answer the question.
```

**m2b.** Old:

```latex
This is an elementary consequence of the scalar theorem; we state it because it shows which class of test functions is large enough.
```

New:

```latex
This is an elementary consequence of the scalar theorem. It does not answer the question, because the class of these test functions is not essentially smaller than the unit ball of $H^2(H)$. We state it because it shows which class of test functions is large enough.
```

**m3.** Old:

```latex
So $e^{Cd}$ points $\lambda$ and $(Cd)^{2d}$ vectors $x$ suffice.
```

New:

```latex
Moreover $|k^\circ_\lambda(z)|\le2e^{d/2}$ for $|z|\le r$, because $|1-\bar\lambda z|\ge\max(1-|\lambda|,e^{-d})\ge((1-|\lambda|)e^{-d})^{1/2}$. So $e^{Cd}$ points $\lambda$ and $e^{Cd^2}$ vectors $x$ suffice.
```

**m4.** Old:

```latex
the limit is a positive measure on $\D$, which we denote by $(d\mu f,f)$.
```

New:

```latex
the limit is a positive measure on $\D$, which we denote by $(d\mu f,f)$. Since $\|f_n\|\le\|f\|$ for $f\in H^2(H)$, it is enough to take polynomials $f$ in the definition of $C(\mu)$.
```

**m5.** Old:

```latex
Let $A(\mu)$ be the least constant $A\in[0,\infty]$ such that
```

New:

```latex
We put $\|J_\mu^*g\|=\infty$ if the function \eqref{eq:adj} does not belong to $H^2(\C^d)$. Let $A(\mu)$ be the least constant $A\in[0,\infty]$ such that
```

**m6.** Old:

```latex
since $\|k\|^2=(1-|z_I|^2)^{-1}\le1/|I|$. Hence $\kappa_0\le CA|I|$, and
```

New:

```latex
by the reproducing property of $k$ for the function $J_\mu^*(\one_{Q_I}x)\in H^2(\C^d)$ and because $\|k\|^2=(1-|z_I|^2)^{-1}\le1/|I|$. Hence $\kappa_0\le CA|I|$, and
```

**m7.** Old:

```latex
For large $d$ it has at most $5^{2d}\exp(\exp(d^{1-\eps}))
```

New:

```latex
If $d_0(\eps)$ is chosen large enough, it has at most $5^{2d}\exp(\exp(d^{1-\eps}))
```

**m8.** Old:

```latex
Sections~\ref{s:sym}, \ref{s:adj} and~\ref{s:bidisc} contain the proofs of Theorems~\ref{thm:sym}, \ref{thm:adj} and~\ref{thm:bidisc}.
```

New:

```latex
Sections~\ref{s:sym}, \ref{s:adj} and~\ref{s:bidisc} contain the proofs of Theorems~\ref{thm:sym}, \ref{thm:adj} and~\ref{thm:bidisc}. Appendix~\ref{s:app} contains a proof of the known upper bound in \eqref{eq:known}, which is used for Theorems~\ref{thm:N} and~\ref{thm:adj}.
```

**m9.** Old:

```latex
by an example of Carleson \cite{Ca}. Chalmoukis and Dayan
```

New:

```latex
by an example of Carleson \cite{Ca}. Pott and Sadosky observed that the result of \cite{NTV} for infinite dimensional $H$ can be deduced from this example, see \cite[Section~1]{Ry2}. Chalmoukis and Dayan
```
