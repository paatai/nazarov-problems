Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 6 in the paper, 3 on the sheet. Cosmetic: 4 in the paper, 2 on the sheet. No theorem, no proof idea and no number changes.

# N104: paper audit 1 of `paper/dilation-homogeneous` (draft 0.9)

md5 of the main.tex read: `2c83b779692312d7c8f127e3a461ef99` (identical in the repository, commits d4d7849f9 and 1a1aed1d1). Sheet N104, the same commits: `72d318ad14a119ccc78a78a1568e93f1`. Start 30 December 2026, 12:21 PM PST; end 12:40 PM PST. The report of the other auditor was not opened.

## Table of all statements

| Statement | Verdict | Remarks |
|---|---|---|
| **Theorem 1.1** (volume, weak hypothesis for caps) | VALID | Prop. 2.3 (second case), 3.1, 5.1; no other inequality enters |
| **Theorem 1.2** (homogeneous measures, (i)-(vii)) | VALID | scheme (vii)→(i)→(ii)→(vi)→(iv)→(v)→(vii), (vii)→(iii)→(vi) is complete |
| **Theorem 1.3** (a), (b), (c), (d), (e) | VALID | (d): issue 10. All constants recomputed |
| Sentence after Theorem 1.3 ("cannot be replaced by a weaker one") | VALID WITH FIX | issue 1 |
| **Proposition 1.4** | VALID | ε₂ depends on d only |
| **Theorem 1.5** | VALID |  |
| Lemma 2.1, Lemma 2.2 | VALID | also for −∞ and for an empty core |
| Proposition 2.3, first case | VALID | (1+ct/m)^m = e^{ct}(1+O(m^{-1/2})); the factors e^{cτ}/c cancel exactly |
| Proposition 2.3, second case | VALID | order of limits k, η, r, σ; N/k ≤ n+r+1; if δ' < δ₀ the set is empty |
| Remark 2.4 | VALID |  |
| Proposition 3.1, Lemma 3.2 | VALID |  |
| Lemma 3.3 (densities from thin slabs; new arrangement) | VALID | positive measure of the slabs, α = 1, ψ ≤ α/(b−a) |
| Remark 3.4 | VALID |  |
| Lemma 4.1 (inequality on a segment; new proof) | VALID | see below |
| Proposition 5.1, Steps 1 and 2 (limit; new arrangement) | VALID WITH FIX | α ≥ 1 has to be said: issue 6 |
| Lemma 6.1, Proposition 6.2 | VALID | issue 8 (v ≠ 0) |
| Lemma 6.3, Proposition 6.4 | VALID | see below |
| Remark 7.1 | VALID |  |
| Lemmas 8.1, 8.2 | VALID | the constant 10 is far from sharp (about 0.25 in tests) |
| Remark 9.1 | heuristic, and marked so |  |
| Section 10, last remark (powers of μ) | VALID | see below |
| Sections 1.6, 1.7, 1.8 (claims, literature, what is quoted) | VALID WITH FIX | issues 2, 4 |

## The places with fewer readers (STATUS.md), derived twice

1. **Lemma 4.1.** (b): the first point y with ψ(z(y)) = ψ(y) exists or y = b; z ≤ e' because otherwise z(y') = e' gives an earlier equality; the three comparisons of ψ with θ hold also for e' = c, e' = b and on plateaus. The function θ̃ is nonincreasing from c, so (a) applies. Y' ↦ Y'−M(X,Y')−δY' is nondecreasing by (4.1). (c): if d ∉ C, then d = 1, c ∈ C and X₂ = 0. The choice of b needs X₁ ≤ X₁/X ≤ 1−X₂, that is, X₂(1−X) ≥ 0; X₁ = 0 or X₂ = 0 is allowed, then b = c or b = d and both sides of (4.3) are 0. The proof uses α ≥ 1 only, not α = n.
2. **Lemma 3.3 and Proposition 5.1, Step 2.** Lemma 3.3 is used for every K_j; it needs only μ(K_j) > 0, so p may vanish on a part of the cone, and then [a_j,b_j] may be smaller than g(K_j). No mass is lost: ψ_j ≤ α/(b_j−a_j), and ψ_j(s) = 0 for large j if s is outside of [a,b]. If a = b, the limit is a point mass at x, and ζ > 0, q > 1−M(ζ,1) ≥ 0 give x ∈ C∩F.
3. **Lemma 6.3, Step 1.** h'(u)h(u)^D = (uQ)^D/α, so uQ/h is nonincreasing; the bound for the upper right derivative is s+O(U^{1−α}), α ≥ 2, and the left side does not depend on U. The other side follows by reflection, because both signs are in the hypothesis.
4. **Proposition 6.4, Step 4.** The sets Γ'_ξ are open and convex, so an interior point of the closure is a point of the set; this makes the p_ξ agree. For Γ = ℝⁿ: with x' = x+λt, y' = y−(1−λ)t and t not parallel to x the point (1−λ)x'+λy' does not move and 0 is not on [x',y'].
5. **Section 10, last remark.** z = 1−δ₀/2 belongs to η = 1/2 exactly. With t₁ < 1/2 both gaps are strict and survive the uniform limit r → ∞; then N = k(n+r)+1 gives κ.

## The limits of the claims (task)

- "(1.1) cannot be left out": the paper says this for the class of homogeneous measures only, and it says for the volume alone that the statement has no meaning and that the Brunn-Minkowski inequality can be quoted instead (Sections 1.6, 10). Correct. One sentence goes further than the theorems: issue 1.
- "Needed in unboundedly many dimensions": for the class only, by Theorem 1.3(b). Correct. The words "one dimension higher" in Section 1.1 do not fit to this: issue 7.
- (1.1) is applied to caps of auxiliary bodies, never to A: said three times, correct.

## Issues in the paper

**Issue 1** (minor), Section 1.4, after Theorem 1.3, line 136.

As a sentence this is false: (1.6) for caps and one $\delta$, or (1.6) for infinitely many $m$ only (the proof of Proposition 2.3 uses a sequence $m\to\infty$), are weaker and suffice. What is proved concerns the four listed forms.

Old:
```latex
So in Theorem~\ref{thm:equiv}\,(ii) the inequality \eqref{eq:D} cannot be replaced by a weaker one: not by \eqref{eq:D} with a constant $c<1$, not by \eqref{eq:D} with an exponent $\delta'>\delta$, not by its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and not by \eqref{eq:D} in a bounded number of dimensions.
```
New:
```latex
So in Theorem~\ref{thm:equiv}\,(ii) the inequality \eqref{eq:D} cannot be replaced by any of the following four weaker ones: \eqref{eq:D} with a constant $c<1$, \eqref{eq:D} with an exponent $\delta'>\delta$, its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and \eqref{eq:D} in a bounded number of dimensions.
```

**Issue 2** (minor), Section 1.7, "The first two parts", line 159.

Credit. Balls of a growing dimension $m$ with the radius $1+ct/m$, which give the weight $e^{ct}$, are a well-known device. Klartag calls the method folklore and describes it as "to consider a geometric inequality in dimension $n+s$" and to let $s$ tend to infinity. The claim of novelty for Proposition 2.3 should say this.

Old:
```latex
New, as far as we know, is that \eqref{eq:df} for caps in all dimensions gives the log-concave form (Proposition~\ref{prop:caps}), and that every exponent $\delta'<1$ is enough if the powers of the measure are used.
```
New:
```latex
New, as far as we know, is that \eqref{eq:df} for caps in all dimensions gives the log-concave form (Proposition~\ref{prop:caps}), and that every exponent $\delta'<1$ is enough if the powers of the measure are used. The bodies in this proof, with balls of a growing dimension that produce the weight $e^{ct}$, are a well-known device; see \cite{Kla}.
```

**Issue 3** (minor), Bibliography, line 625.

New entry for issue 2 (data compared with Crossref; the text of the note was opened).

Old:
```latex
\bibitem[KLS]{KLS}
```
New:
```latex
\bibitem[Kla]{Kla} B.~Klartag, \emph{Marginals of geometric inequalities}, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math. \textbf{1910}, Springer, 2007, 133--166.

\bibitem[KLS]{KLS}
```

**Issue 4** (minor), Section 1.7, "The third part", line 161.

Missing reference: Bobkov and Melbourne (Probab. Surv. 13 (2016), Theorem 1.3) extended (1.3) and (1.5) of [BN] to locally convex spaces. I read the arXiv version: a converse is not discussed there, so the claims of novelty are not touched.

Old:
```latex
The reduction of \eqref{eq:df} and \eqref{eq:sharp} to segments and the inequality on a segment are in \cite{NSV,BN,Fra}.
```
New:
```latex
The reduction of \eqref{eq:df} and \eqref{eq:sharp} to segments and the inequality on a segment are in \cite{NSV,BN,Fra}. Bobkov and Melbourne \cite[Theorem~1.3]{BM} extended the inequalities of \cite{BN,Fra} to locally convex spaces.
```

**Issue 5** (minor), Bibliography, line 611.

New entry for issue 4 (data compared with Crossref).

Old:
```latex
\bibitem[BN]{BN}
```
New:
```latex
\bibitem[BM]{BM} S.~G.~Bobkov and J.~Melbourne, \emph{Hyperbolic measures on infinite dimensional spaces}, Probab. Surv. \textbf{13} (2016), 57--88; arXiv:1405.2961.

\bibitem[BN]{BN}
```

**Issue 6** (minor), Proof of Proposition 5.1, first line, line 331.

The function $M$ of Section 4 and (4.1) are defined for $\alpha\ge1$ only. This is true here by Lemma 3.2, but the proof does not say it.

Old:
```latex
Suppose that \eqref{eq:S} is false for $K$, $A$ and $\delta$. This means
```
New:
```latex
By Lemma~\ref{lem:alpha} we have $\alpha\ge n\ge1$, so we can use the function $M$ of Section~\ref{s:segment}. Suppose that \eqref{eq:S} is false for $K$, $A$ and $\delta$. This means
```

**Issue 7** (cosmetic), Section 1.1, last sentence, line 65.

Proposition 2.3 needs $m\to\infty$, and by Proposition 1.4 the dimension cannot be bounded for the class of homogeneous measures. "One dimension higher" says something else.

Old:
```latex
We show that the missing parameter is found one dimension higher.
```
New:
```latex
We show that the missing parameter is found in higher dimensions: there \eqref{eq:df} can be applied to bodies with two ends that are chosen freely.
```

**Issue 8** (cosmetic), Proof of Proposition 6.2, Step 3, line 387.

Step 1 is stated for $v\ne0$.

Old:
```latex
\emph{Step 3: $\alpha>n\ge2$.} Let $v\in\Gamma$ and $w\in\R^n$,
```
New:
```latex
\emph{Step 3: $\alpha>n\ge2$.} Then $0\notin\Gamma$, because $p(0)=r^{\alpha-n}p(0)$ would give $p(0)=0$. Let $v\in\Gamma$ and $w\in\R^n$,
```

**Issue 9** (cosmetic), Abstract, line 37.

For $n=1$ the measure $|x|^d\,dx$ on a half-line is log-concave.

Old:
```latex
For $|x|^d\,dx$, $d>0$, on narrow cones both are false,
```
New:
```latex
For $|x|^d\,dx$, $d>0$, on narrow cones in $\R^n$, $n\ge2$, both are false,
```

**Issue 10** (cosmetic), Proof of Theorem 1.3 (d), line 488.

(c) is used, so its condition on $\varepsilon$ has to be named.

Old:
```latex
If $1-\tau\le r<1$, we use (c).
```
New:
```latex
If $1-\tau\le r<1$, we use (c), for $\eps$ as there.
```

Every old text occurs exactly once. All replacements together: 15 pages, no undefined reference, no overfull box.

For the new STATUS.md: "Lemma 3.2 (densities on thin slabs)" and "the use of Lemma 3.2 for every K_j" mean Lemma 3.3.

## Issues on the sheet N104

**Issue S1** (minor), Section 4, text after Theorem 2, line 216.

The sentence speaks of an argument that proves (S) for all homogeneous measures; there is none, since (S) is false for some of them. The paper (Section 1.6) has the correct form.

Old:
```latex
An argument that proves \eqref{e:S} for all homogeneous measures cannot do without \eqref{e:D}, because both are false whenever $p$ is not log-concave.
```
New:
```latex
Both are false whenever $p$ is not log-concave. So a proof of \eqref{e:S} has to use some information about $\mu$, and every assumption on $\mu$ that implies \eqref{e:S} also implies \eqref{e:D}.
```

**Issue S2** (minor), Section 3, "What is known", line 196.

Credit as in issue 2.

Old:
```latex
New, as far as we know, is Step~1.
```
New:
```latex
New, as far as we know, is Step~1. The bodies $K_\tau$, with balls of a growing dimension that produce the weight $e^{ct}$, are a well-known device; see Klartag \cite{Kla07}.
```

**Issue S3** (minor), Bibliography of the sheet, line 327.

New entry for S2.

Old:
```latex
\bibitem[KLS95]{KLS95}
```
New:
```latex
\bibitem[Kla07]{Kla07} B.~Klartag, \emph{Marginals of geometric inequalities}, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math.\ \textbf{1910}, Springer, 2007, 133--166, DOI 10.1007/978-3-540-72053-9\_9.
\bibitem[KLS95]{KLS95}
```

**Issue S4** (cosmetic), Section 1, last paragraph, line 92.

As issue 7.

Old:
```latex
In the proof of Theorem~\ref{t:main} such a parameter is found one dimension higher: (1.1) is applied to a body with two ends $U_0$ and $U_1$ that can be chosen freely.
```
New:
```latex
In the proof of Theorem~\ref{t:main} such a parameter is found in higher dimensions: (1.1) is applied to bodies with two ends $U_0$ and $U_1$ that can be chosen freely.
```

**Issue S5** (cosmetic), Last paragraph before the bibliography, line 314.

The product name stands a second time, outside the disclosure sentence.

Old:
```latex
were made by automated readers ([product name]), not by human referees.
```
New:
```latex
were made by automated readers, not by human referees.
```

The proof of Theorem 1 on the sheet was read line by line: correct (it is the proof of the paper for α = n). Theorems 2, 3, 4 agree with 1.2, 1.3, 1.5. At the merge: "draft, paper audit pending" (line 306).

## Optional improvements

1. Theorem 1.3(c): the proof gives 1−δt−10δt² in place of 1−δt−10t².
2. Section 1.7: Tsuji (2021, 2024) and Klartag's needle decomposition are named on the sheet as extensions; one sentence would make the two texts equal.

## Sources

| Source | What was compared | Result |
|---|---|---|
| [BN], text of the journal, pp. 54-57 | quotation on p. 55, definition of A_δ, (1.1)-(1.5), Theorem 1.1 | exact, also "opposit"; κ ≤ 1 covers κ = 1/α |
| [Fra], arXiv | Theorem 1, Section 4 | correct; he writes that [BN] was "simultaneously and independently" |
| [NSV], arXiv | proposition and its version for measures | E is closed there, as the paper says; log-concave measures included |
| [FG] | not opened (no free copy found). [Fra, Section 4] quotes its main theorem in full: s ≤ 1/2, upper semicontinuous f, convex upper semicontinuous Φ, extremal ν on a segment with ψ^{s/(1−s)} affine | used correctly with s = 1/N; I could not check the number "Theorem 2" |
| [CEK], arXiv | introduction | says what is claimed |
| Bobkov-Melbourne, arXiv 1405.2961 | Theorem 1.3, Sections 5 to 7 | extension to locally convex spaces; no converse. Not cited: issue 4 |
| Klartag, Marginals of geometric inequalities | introduction, Section 2 | the device of Proposition 2.3 is folklore: issue 2 |
| Tsuji 2021, 2024; Marsiglietti-Melbourne 2020 | searched for converses | none |
| [Avg], [Seg], [Obs], [DL] in the repository | titles, the theorems that are described | correct |
| all other references | Crossref records | correct, also the corrigendum to [MR] |

Not opened: [Bor], [BL], [Pre], [PW], [LS], [KLS], [CRS], [MR]. A short search found no earlier form of (ii) ⇒ (vi), (v) ⇒ (vii) or Theorem 1.5.

## Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgments sentence exact; no company names, no e-mail addresses; 17 references, all cited; no undefined references; no overfull boxes.

## Programs (folder `n104_paper_H_audit1_code`)

| Program | Test | Result |
|---|---|---|
| `lemma41_lp.py` | Lemma 4.1 for real α ≥ 1, Lemmas 8.1 and 8.2: the largest ν(F) for given C as a linear program | 3999 + 2999 + 368 cases, no violation; Lemma 4.1 is attained up to 10⁻² in 1795 cases |
| `converse_tests.py` | caps that violate (1.8) for \|x\|^d; the second case of Proposition 2.3 with δ' = 0.9; βQ(0) > 1 in Proposition 1.4 | as claimed; for d = 1 the threshold in N is about 75 to 215 times ε^{-2}log²(1/ε) |
| `segments_weak.py` | (8.1) on segments of narrow cones, also across the cone, at the largest allowed ε | 6885 cases (877 not log-concave), no violation. For d = 1/2, ε = 0.05 a violating tube has to be about 2^18 times longer than its start: the converse is true, but numerically delicate |

