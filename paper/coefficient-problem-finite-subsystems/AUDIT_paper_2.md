Curated by Paata Ivanisvili

# Paper audit 2 of `paper/coefficient-problem-finite-subsystems` (N142, N141)

**Verdict: ACCEPT WITH FIXES.** I derived every step again and found all theorems, lemmas, corollaries and remarks right as printed. Fatal 0, major 0, minor 3, cosmetic 2: the relation to the question of the source is not stated, one credit is missing, one introductory sentence on Bang's method lacks a hypothesis.
Text read: commit babe29bbb, main.tex md5 6cb9cadeb665feb75040de9daa7dd47f (645 lines), main.pdf md5 bbf1385d97de6ae7c70b174be314b996 (14 pages). Started 30 December 2026, 06:02 AM PT; finished 30 December 2026, 06:21 AM PT. Rules: briefs/PAPER_AUDIT_BRIEF.md, OWN_VM_RULES.md. The report of the other auditor was not opened.

## 1. Table of statements
VALID: right as printed, with the printed constants; every step was derived again (Section 3).

| Statement | Result |
|---|---|
| Theorem 1 (splitting; one right side with small gaps) | VALID |
| Theorem 2 (union: (U) suffices; (U) ⇔ uniform infinite form) | VALID |
| Theorem 3, Lemma 6.1, Remark 6.2 (small perturbations) | VALID |
| Proposition 1.1 ((Q) ⇒ (U), (Q) ⇒ (S)) | VALID |
| Theorem 4, Corollary 5 (one-sided sections, projections) | VALID; credit missing for 5(b) (issue 2) |
| Theorem 6 (bounded spill) | VALID |
| Theorem 7, Remarks 8.1, 8.2 (one right side) | VALID, also for all non-summable a |
| Theorem 8, Remark 9.1, Corollary 9 (Bang with errors, twisted sums) | VALID |
| Lemmas 2.1, 2.2, 5.1, 5.2, 5.3; weights (2.3), (6.1) | VALID |
| Section 10, statements in (1) and (2) | VALID |
| Section 1.6, sentence on Bang's method for vectors in a Hilbert space | needs a lower bound for the norms (issue 3) |

**The four special points of the task.**
1. *Uniform finite form.* (U) is for all m with one ψ(C). Theorem 2(b) is right in both directions; the constant for A ∪ B is ψ(48ψ(C)²)/(2ψ(C)), or 2ψ(C) if A ∪ B is finite; so it depends only on C. Theorem 2(a) uses (U) for the one constant 12C² and for the bodies K_n, whose number of coordinates tends to infinity: the uniformity in m is used, and it is assumed.
2. *Limits.* No ultraproduct occurs. Norm limits in fixed compact sets: Theorems 2(a), 3. Finite sets and diagonal sequences: Lemma 2.2, Theorem 6(a). Weak limits in ℓ² (points of 𝒦, not of X): Section 1.4, Lemma 5.2, Corollary 5(a); there the way back to X is Lemma 2.1(b) or the corrections f_k. Weak limit in X: Theorem 6(b), by weak compactness of W. In no place is a limit in the bidual taken for an element of X.
3. *Splitting and bounded spill.* Both proofs are complete. In Theorem 1 the sets depend on X and (x_j) only; in (b) the hypothesis is used only through the liminf.
4. *Which part of the question is answered.* None, and the paper says so three times. What is missing is the relation between its setting and Nazarov's (issue 1).

## 2. Issues and necessary changes
Fatal 0, major 0, minor 3 (1, 2, 3), cosmetic 2 (4, 5). No theorem, lemma or proof is affected. Every old text occurs exactly once. The changed file was compiled on a copy: 15 pages, no error, no undefined reference, all numbers unchanged, one vertical box on a page is 4.0 pt too high, abstract 1710 characters.

**1 (minor; Section 1.1, lines 55–59).** *The question of the source.* The displayed "Question" is a translation, but the text around it ("He asked … whether the finite subsystems decide:") lets it look like Nazarov's wording. His X is a space of functions on a probability space and his system is orthonormal; the paper takes arbitrary functionals with (1.1) and does not say that this is the same question. It is: see [CPR, Section 1.1]. Without this sentence the reader cannot see to which question the theorems belong. The new text has the source's words, compared letter by letter with the author's text.
Old:
```latex
He asked \cite[p.~282]{Na} whether the finite subsystems decide:
\begin{quote}
\textbf{Question.} Let $X$ be finitely $C$-large for some $C<\infty$. Must $X$ be large?
\end{quote}
He writes that ``nobody can prove or disprove the result that general''. The question is open, and we do not answer it.
```
New:
```latex
He writes \cite[p.~282]{Na} that ``nobody can prove or disprove the result that general (namely, it is not known whether it is always enough to check that $X$ is large with respect to all finite subsystems of the system $\{\psi_j\}$ (which you may assume even exactly orthogonal) with uniform estimate for the norm to conclude that $X$ is large)''. In our terms this is the following question.
\begin{quote}
\textbf{Question.} Let $X$ be finitely $C$-large for some $C<\infty$. Must $X$ be large?
\end{quote}
In \cite{Na} $X$ is a space of functions as in the main example. This is no restriction: up to the common kernel of the $x_j$, which plays no role, every $X$ is of this kind, because for every orthonormal system $\{\psi_j\}$ the map $f\mapsto\sum_jx_j(f)\psi_j$ is a contraction from $X$ to $L^2$ \cite[Section~1.1]{CPR}. The question is open, and we do not answer it.
```

**2 (minor, credit; after Corollary 5, line 133).** Corollary 5(b) looks new, but the case of projections that are bounded for all q, with M′ > 2M₁C, is [LS, Corollary 5.4] (= Theorem 1.7(c) there). The sheet N142, item (iv), and `targets/finite-subsystems-3/AUDIT.md` say this; the latter even says that the paper does.
Old:
```latex
In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.
```
New:
```latex
For projections that are bounded for all $q$ part (b) was proved in \cite[Corollary~5.4]{LS}, for $M'>2M_1C$. In (a) and (b) of Theorem~\ref{t:sections} the solutions have no spill at all to the other side of a cut.
```

**3 (minor; Section 1.6, line 163).** "Bang's method … solves all right sides" is not true for arbitrary vectors: if some x_j = 0, the body is not large, and if ‖x_j‖ is small, the constant is large. At the maximum of ⟨V(y),y⟩ one has y_jV(y)_j ≥ ‖x_j‖²a_j². So a lower bound is needed, and the constant is 1/c₀. (Norm 1 would be too much: with (1.1) it makes the x_j orthonormal.)
Old (3a):
```latex
Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space.
```
New:
```latex
Let $K$ be the coefficient body of vectors $x_1,\dots,x_m$ in a Hilbert space with $\|x_j\|^2\ge c_0>0$ for all $j$.
```
Old (3b):
```latex
such that $\ip{V(y)}y$ is as large as possible, solves all right sides.
```
New:
```latex
such that $\ip{V(y)}y$ is as large as possible, solves all right sides with the constant $1/c_0$.
```

**4 (cosmetic; Section 1.8, line 191).** UMD spaces are reflexive ([MM, Section 4] says so), so "reflexive or a UMD space" has only one case. The separate result of [MM] is Theorem 8(b), X = C(T;Y) with a UMD space Y.
Old:
```latex
if the closed linear span of the $x_j$ in $X^*$ is reflexive \cite{MM} or a UMD space \cite{MM},
```
New:
```latex
if the closed linear span of the $x_j$ in $X^*$ is reflexive, for example a UMD space, and for $X=C(T;Y)$ with a compact space $T$ and a UMD space $Y$ \cite{MM},
```

**5 (cosmetic; abstract, line 41).** For complex X the bodies are in ℂ^m (Section 1.3). "if the closed coefficient body has …, and if the spill … stays bounded" can be read as one hypothesis; these are two theorems.
Old (5a):
```latex
a statement on convex bodies in $\R^m$ with constants that do not depend on $m$
```
New:
```latex
a statement on convex bodies in $\R^m$ (in $\C^m$ for complex $X$) with constants that do not depend on $m$
```
Old (5b):
```latex
in particular if $X$ has the finite property with every constant $C>1$, and if the spill of approximants to later coordinates stays bounded.
```
New:
```latex
in particular if $X$ has the finite property with every constant $C>1$. The same holds if the spill of approximants to later coordinates stays bounded.
```

## 3. Derivations, section by section
**Section 1.** Proposition 1.1, (Q)⇒(U): one of |b1_A|, |b1_B| is ≥ 1/√2, w = v/(C|b1_A|) gives (1.2) with c = 1/(√2C): correct. Theorem 1 for a larger h, and the contrapositive of (b): correct.
**Section 2.** Lemma 2.1: b_j+δ ≤ b′_j ≤ b_j+2δ, |b′| ≤ 1+2δ√q = 1+η; (b): Σ_g|x(g)−v|² ≤ n₀·ζ²/n₀; also S = ∅: correct. Lemma 2.2: the choice in the order n,…,1 is possible by (2.1); diagonal subsequence, tails ≤ M₀Σ_{l>L}R_l uniformly in n; (ii) is used only for i < k: correct. Weights: 4M₀−1 ≥ 3M₀, ‖F‖ ≤ M₀(B₀+e)+e/3: correct.
**Section 3.** (a): h(q_{l−1}) ≥ h(q_k) for l > k; each q_{k−1} has finitely many conditions, all of which hold for large q_{k−1} ∈ Q when q₁,…,q_{k−2} are fixed: correct. (b): ‖g*_k‖ ≤ 2C_*4^{k+1}s^{3/2}; the liminf is used only to choose q_k with ‖g*_k‖ ≤ n_k; |â| ≤ 1+e/2; the sum over i ≥ k−1 is even ≤ R_k/16; failure probability ≤ Σ2·4^{−k−1} = 1/6, also for complex scalars (disc ∩ line): correct.
**Section 4.** t_{k−1} is chosen after 𝒢_1,…,𝒢_{k−2}, as (4.1) needs. T is a norm limit of finite-rank operators and Z is reflexive, so T(ball) is norm-compact and K_n is compact. |z(u)| ≤ (4/3+κ+1/8)|u|. ‖L‖ ≤ e/3+1/(κ²−1), (9/8)(1/24+1/15) = 0.1219 < 1/8, |r| ≤ (9/7)C; |c^k| ≤ β(k)+(Lr)_k; 2C(κ+2) = 8C²+4C ≤ 12C²; |b̃|² ≤ 1+e²/12. *Limit:* all f_n lie in one norm-compact set, so the limit F is in X, not only in the bidual; the last constant is even ≤ 0.3ψ/C. (b): both directions, also for finite A∪B: correct.
**Section 5.** Lemma 5.1: Theorem 1(a) without gaps, by Lemma 2.1(b). Lemma 5.2: *weak limit* v of v^n ∈ M|b|𝒦; coordinates converge, so the inequalities and the equations v_j = 0 pass to v; ‖F‖ ≤ (1+e)M+4e/3; Σ_{l≥k}δ_l ≤ e·w_{p_k} ≤ e·w_j: correct. Lemma 5.3: p sets of length ≤ 2 in [0,2p+1]: correct. Theorem 4(c): in the second colour q is chosen in H beyond the support of b: correct. Corollary 5(a): *weak limit* v ∈ ∩(1+1/n)𝒦 = 𝒦, and |v| ≤ 1 = |b| forces v_j = 0 for j > q: correct. (b): M₁C ≥ 1 holds automatically: correct.
**Section 6.** Weights: s_{i−1} = s_i(1+d_i), Σ_{l>i}c_l = s_i: correct. Theorem 3: |y′−y| ≤ (ε/2+ε/2)‖f‖_Z ((6.3) with i−1 for l); |β+δw| ≤ 1+δ; ‖f̃‖_Z ≤ (1+δ)C+δ ≤ (1+2δ)C ≤ C₁; |b̃| ≤ 1+d₁+δ/2. The space Z depends on n, but r_l, E_l, c_l and the set {Σc_lh_l : ‖h_l‖ ≤ (1+δ)D} do not. *Limit:* this set is a continuous image of a product of compact balls, so F ∈ X: correct. (S) is applied to a normed space Z of infinite dimension, as its statement allows. Lemma 6.1: with g₀/(1+ε) for v: correct; c = 1/(2C+1) for ε = 1/(2C), as in Proposition 1.1. Remark 6.2: property (1.2) for c ≥ c₀ implies it for c₀: correct.
**Section 7.** (a): R = C(1+δ+3δR); the three terms of θ_j/D_j have norms ≤ δ/√3, δ, δ/√3; *limit* by finite sets and a diagonal subsequence, in norm: correct. (b): d^i_j → 1 and ρ^i_j → 0 are used only for j ≤ r_{k−1}, (7.2) and (7.3) alternate; R(1−δ−3δC) = (1+2δ)C, positive for δ < 1/(6C); *weak limit* of (Wf_n) in X, because W = Σc_kS_{i_k} is weakly compact as a norm limit: correct.
**Section 8.** Theorem 7: x_j(f) = α_j+a_jΣ_{n≥j}γ_n; ‖x_j‖ = 1 by the class of (e_j,0); if f solves a, then |α_j| ≥ a_j/2 for large j: correct, for every a with |a| ≤ 1 that is not summable. Remark 8.1: |α_j| ≥ k^{−1/2}−2Ca_j ≥ ½k^{−1/2}, so 2C ≥ ½k^{1/2}: correct. Remark 8.2: w_j = a_j/(D‖x_j‖), Σw_j < 1: correct; real parts for complex X.
**Section 9.** Theorem 8: max(|a1_{S∩A}|,|a1_{S∩B}|) ≥ √2ρ; w_t ≥ ½(c₀−δ)|h_t|² = (3c₀/8)|h_t|²; Σw_t ≥ 24ε; |r′| ≤ ε(1+2H+H²/2) ≤ 16ε; P grows by ≥ 16ε per phase and |P| ≤ C/2; at the end v ∈ 2CK, |u| < 2δρ = 16ε, total (4/c₀)·18C. (1.6) is used only for h_t, whose support lies in A or in B; no positivity between A and B: correct. If 2ρ > 1, the process stops at once: correct. Corollary 9: C+C/ε ≤ C+48C⁷ for ε > 1/(48C⁶); (9.1)–(9.3); |z(y)| ≥ |y|/(2C) needs ε ≤ 1/(4C²); |β(y)| ≤ (1+9C⁴)^{1/2}|y|; 4C²+4C³+16C⁴ ≤ 24C⁴; 6C⁴ε ≤ 1/(8C²) is exactly ε ≤ 1/(48C⁶); ε₁B^m ⊂ 24C⁴·3C²K; C′ = 72·72·8·C⁸: correct.
**Section 10.** (1): (U) for C = 1 with ψ(1) = √2; (S) for C = 1 ⇔ Λ(c) < ∞ for some c < 1 (Σ(|v_j|−b_j)² ≤ 2−2c, x′(f) ∈ ‖f‖K): correct. (2): for (b) of Theorem 4 note that the property for p = 0 holds automatically with M = C, so it fails along every infinite set of cuts: correct.
No ultraproduct is used in the paper; the only limits are the ones marked *limit* above.

## 4. The question of the source, quotations, credits
**Source.** The author's text (coe.tex) was opened on his server and compared. The words "nobody can prove or disprove the result that general" are exact. The definition of "large" with the remark on a uniform bound (Part 1), the conjecture with Σb_j|(f,ψ_j)| ≥ c (Part 1) and the question (Part 3, "From boundedness to continuity") are as the paper says. The page numbers 272, 273, 282 of the Russian original could not be compared with a scan.
**What is answered.** The paper says in the abstract, in Section 1.1 and in Section 10 that the question is open and not answered; every theorem is a reduction, a conditional or partial positive answer, or a counterexample to a stronger statement. That is exact. Not said: the displayed "Question" is not Nazarov's wording, and his X is a space of functions on a probability space with an orthonormal system, while the paper takes arbitrary functionals with (1.1). Both forms are equivalent ([CPR, Section 1.1]); see issue 1.

| Place | Source | Result |
|---|---|---|
| Section 1.3: (Q) = [LS, Question 1.4]; equivalent to the conjecture; implies a positive answer | [LS], [CPR, Theorem 2(b), (c)] | right |
| Remark 6.2 | [CPR, Theorem 2(c)] | right |
| Section 1.4: [LS, Theorem 5.3], open remark on initial intervals | end of Section 5 there | right |
| Corollary 5(b) | [LS, Corollary 5.4, Theorem 1.7(c)] has the case of all q with M′ > 2M₁C | **not said**, issue 2 |
| Section 1.4: [CPR, Corollary 6] | there also eigenvalues ≥ −M | right |
| Section 1.2: [CPB, Proposition 8.1]; Section 1.5: [CPB, Section 5]; Section 1.8: logarithm | Corollary 5 there | right |
| Section 1.8: [CPU] for C(T), U(𝕋); Section 1.3: homogeneous spaces | Theorems 1, 5, 7, Corollary 6 there | right |
| Remark 8.2 | Ball's theorem in the survey arXiv:2203.05540v2, Theorem 3.7 (infinite sequences, Σw_j < 1, real scalars) | right; [Ball] itself was not opened |
| Bibliography: [Ball], [Bang], [ELP], [KP] | Crossref | right; [dLKK] and the journal data of [Na] agree with the sheet, not opened |
| Section 1.8: [MM], "reflexive or a UMD space" | Theorem 1, Proposition 6, C(T;Y) there | redundant, issue 4 |

## 5. Sheets N142 and N141
Read: N142 (md5 c30f06a53a0abade1ea2371e5fbc7ede) completely, except the reference list; N141 (md5 9b5893c5b05198810a7ecdbb86ce34ff) only in the parts that concern this paper (item (xxiv), the passages on (FD-U), (FD-S), N142 and the records).

| Sheet | Paper | Result |
|---|---|---|
| N142: (FD-U), (FD-S), implications, infinite form | (U), (S), Theorems 2, 3, Proposition 1.1 | agree, except the constant (S1) |
| N142 (iv) with its consequences | Theorem 4, Corollary 5 | agree; the sheet names the older results also for the projections (issue 2) |
| N142 (xvi) | Theorem 1 | agree; the proof of (b) there has factors in [1,2], in the paper in [0,1]; this does not matter |
| N142 (xvii) | Theorem 7, Remark 8.1 | agree, same proof |
| N142 (xviii) | Theorem 6 | the paper is stronger (S4) |
| N142 "What a counterexample must look like" | Section 10 (2) | agree |
| N141 (xxiv) (a), (b) | Theorem 8, Corollary 9 | agree, same constants; see S5 |
| N141 lines 92, 233 on (FD-U), (FD-S) | Section 1.3 | agree |

The sheet N142 quotes the question verbatim and says STILL OPEN; the claims "new as far as we can tell" agree with Section 1.8. "draft, paper audit pending" (one place on each sheet) is right until the merger.

Changes of the sheets (each old text occurs once; tested on copies: 14 and 24 pages as before):

**S1 (necessary; N142, line 75).** Reason: the sheet refers for the proofs to the paper, which has 12C² (Theorem 2(a)); 128C² is the constant of the older text F3. Old:
```latex
under (FD-U) a finitely $C$-large $X$ is $C'$-large with $C'=\psi(128C^2)/C$.
```
New:
```latex
under (FD-U) a finitely $C$-large $X$ is $C'$-large with $C'=\psi(12C^2)/C$.
```

**S2 (recommended; N142, line 77).** Reason: this is the proof of the text F3 (operators on ℓ¹, Mazur, bidual); the paper has another proof (Section 6.1), without a limit in the bidual. Old:
```latex
(FD-S) $\Rightarrow$ N142: with an operator from $\ell^1$ to $X$ one passes to the case $X=\ell^1$. There one finds operators $S_i$ of finite rank with $\|S_i\|\le1$ and $\|S_i^*x_j-x_j\|\to0$ for every $j$. By Mazur's theorem suitable averages $S$ of the $S_i$ satisfy $S^*x_j=D_jx_j'$, where $D_j\to0$ as slowly as one likes and $(x_j')$ is an arbitrarily small perturbation of $(x_j)$. A weak$^*$ limit of solutions for $x_1',\dots,x_n'$ in the bidual is mapped back to the space by $S^{**}$.
```
New:
```latex
(FD-S) $\Rightarrow$ N142: one replaces $F\in X$ by averages $\sum_lc_lF_l$, where $F_l$ belongs to a fixed finite-dimensional space $E_l\subset X$ and is close to $F$ on the first $l-1$ blocks of indices, and where $c_l$ is small compared with $\sum_{i>l}c_i$. On the space of all bounded sequences $(F_l)$, $F_l\in E_l$, the coefficients of these averages, divided by slowly decreasing numbers, are a small perturbation of a system for which this space is large. So (FD-S) gives solutions for the first $n$ blocks. They all lie in one norm-compact set of averages that does not depend on $n$.
```

**S3 (recommended; N142, line 163).** Reason: as S2. Old:
```latex
The tools are standard: gliding blocks, compactness, Mazur's theorem and Ramsey's theorem.
```
New:
```latex
The tools are standard: gliding blocks, compactness, averages with slowly decreasing weights and Ramsey's theorem.
```

**S4 (recommended; N142, line 161).** Reason: Theorem 6(b) of the paper does not need this condition. Old:
```latex
and $d^i_j\in[0,1]$ numbers with $d^i_j=0$ for all large $j$ (depending on $i$), such that
```
New:
```latex
and $d^i_j\in[0,1]$ numbers such that
```

**S5 (recommended; N141, line 208).** Reason: as issue 3 and O3 of the paper. Old:
```latex
is linear, symmetric and positive, and (a) is Bang's argument.
```
New:
```latex
is linear, symmetric and positive, and (a) with $B=\emptyset$ and $\varepsilon\to0$ is Bang's argument, which needs the last condition only for multiples of the unit vectors, that is, $\|x_j\|^2\ge c_0$.
```

## 6. Formal points
- First page and `pdfauthor` "Curated by Paata Ivanisvili"; the acknowledgments sentence is as prescribed; no other product or company name, no e-mail address.
- Own build of main.tex: 14 pages, no error, no warning, no overfull box; the text of the committed PDF is identical. 63 labels, none doubled, no undefined reference; 11 references, all cited, versions of the five companion papers right.
- `code/check_constants.py` was run: same output as in the folder.
- STATUS.md speaks of four earlier papers on the coefficient problem; there are six (also `coefficient-problem-martingales` and `coefficient-problem-corrections`).
- Program of this audit (evidence only): `n142_AUDIT_paper_fs_2_code/check_bang.py`, the process of Section 9.1 with a nonlinear V, errors of the largest allowed size and an indefinite coupling of A and B, m ≤ 200, 1,728 runs: no violation, smallest gain of P in a complete phase 68.7ε (the proof gives 16ε).
- Not opened: [Ball] (its theorem was compared in a survey), [dLKK], [Bang], [ELP], [KP], and the printed versions of [Na]. The archive address in [Na] could not be reached from here; the author's file https://users.math.msu.edu/users/fedja/Published/coe.tex could.

## 7. Optional improvements
O1–O3 were compiled together with the changes of Section 2.

**O1 (Section 1.5, line 160).** For reflexive spans one right side is enough; and Theorem 7 is an example in Nazarov's setting, too.
Old:
```latex
The space $X$ in Theorem~\ref{t:one} is a quotient of $\ell^1$.
```
New:
```latex
If the closed linear span of the $x_j$ in $X^*$ is reflexive, the condition on finite subsystems for $a$ alone is always sufficient \cite[Proposition~6]{MM}. The space $X$ in Theorem~\ref{t:one} is a quotient of $\ell^1$. The common kernel of the $x_j$ is $\{0\}$; so by Section~\ref{ssec:question} it can be regarded as a space of functions with an orthonormal system.
```

**O2 (Section 1.8, line 191, and bibliography, line 631).** The sixth paper of the series has a better exponent for C close to 1.
Old:
```latex
then $a$ has a solution on $\N$ \cite{CPB}.
```
New:
```latex
then $a$ has a solution on $\N$ \cite{CPB}; if $C\le1/(1-\eps)$ with a small $\eps$, then $\gamma=66\eps$ is enough \cite[Theorem~3]{SC}.
```
Old:
```latex
\bibitem{dLKK}
```
New:
```latex
\bibitem{SC}
Curated by Paata Ivanisvili, \emph{The method of successive corrections in the coefficient problem}, companion preprint, version~1.1, 2026.

\bibitem{dLKK}
```

**O3 (Section 1.6, line 176).** Bang needs less than (1.6), and no positivity of V.
Old:
```latex
For $B=\emptyset$, a linear symmetric positive $V$ and $\eps\to0$ this is Bang's argument.
```
New:
```latex
For $B=\emptyset$, a linear symmetric $V$ and $\eps\to0$ this is Bang's argument, which needs \eqref{eq:V4} only for multiples of the unit vectors.
```

**O4 (no text).** Theorem 2(a): the proof gives C′ = 1.17ψ(12C²)/(4C+2), about 0.3ψ(12C²)/C.
