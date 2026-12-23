Curated by Paata Ivanisvili

# Paper audit 1: `paper/homogeneous-kernels-wolff-energy/main.tex` (N056)

22 December 2026, 08:55–09:31 PT. Final version. Hostile reading. No file of the second paper auditor was opened.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 9** (credits, precision, wording; no statement and no proof changes).

| File | md5 |
|---|---|
| `main.tex`, audited version (08:51 PT, 16 pages), the same at the start and at the end | 63da7878e1b57bd3c8294f5d276ff497 |
| `code_audit1/fixes.diff` (tested with `patch -p1`: 16 pages, no warning, no overfull or underfull box) | f263c549951b891dda65d89ff2ab8d92 |
| `code_audit1/optional_s_le_3.diff` (optional, to be applied after `fixes.diff`; tested: 18 pages, no warning; see Section 5) | 1cfaed6315712d8096ebf3dc90b485dd |

The version ad2864c5 named in the first order was replaced by the author at 08:51 PT; I have not seen it.

## 1. Statements and proofs

Every proof was derived again by hand, line by line. "num." means that there is also an own computation (Section 4).

| Statement | Result |
|---|---|
| Theorem 1.1 | correct; follows from Theorem 1.2 as said |
| Theorem 1.2, s > 3 | correct, proof complete (Sections 2–7) |
| Theorem 1.2, 1 < s < 3 | correct; quoted from [RSF, Theorem 1.4(b), Corollary 1.3(a)], where hypotheses, normalization and constant agree |
| equivalence (i)–(iv) after Theorem 1.2 | correct: (iv)⇒(i) is [JN16, Theorem 1.1], (i)⇒(ii)⇒(iii) trivial, (iii)⇒(iv) Theorem 1.2 with the largest of finitely many norms |
| Corollary 1.3 (proof not checked before) | correct, proof complete |
| Proposition 1.4(a), (b) and (1.9) (closed form not checked before in this form) | correct, proof complete; num. |
| Proposition 1.5 | correct, proof complete (Section 8) |
| Lemma 2.1 | correct |
| **Lemma 2.2 (new proof)** | correct, proof complete; num. |
| Lemma 2.3 | correct |
| Lemmas 3.1, 3.2, 3.3 | correct; num. for 3.2(a) |
| Proposition 4.1, Lemmas 4.2, 4.3, Corollary 4.4 | correct |
| **Lemma 5.1 (new)**, Lemma 5.2 | correct, proofs complete; num. |
| Lemmas 6.1, 6.2, Proposition 6.3 | correct; num. |
| Lemma 7.1, Proposition 7.2, Lemma 7.3 | correct |
| Sections 8.1–8.5 | correct; num. for (8.5) |

Points at which I tried to break the proof:

1. *Lemma 2.2.* The derivative of the Gaussian is bounded by |y||z|(2u+4u²|y−z|²)e^{−u|y−z|²}, and the integral of this over du/u is 6|y||z||y−z|^{−2}, which is integrable because d ≥ 4 > 2; so Fubini is allowed. κ_l(v) = O(e^v) at −∞ and O(e^{−(d−3)v/2}) at +∞; the strip −(d−3)/2 < Re ζ < 1 contains the imaginary axis exactly because d ≥ 4. In Step 3 the boundary terms vanish for −(d−3)/2 < Re ζ < 0; the double integral converges absolutely there; the factor ζ cancels the pole at ζ = 0 for l = 0. The identification of the two even continuous functions by modulated g is right.
2. *Proposition 1.4(b).* All terms of the power series of (1−c²)^{−a} have the same sign as the first one, so Σc_k|H_k| = |B_0| and the series may be integrated term by term. |H_k| ≤ C(δ)|y−z|^{−2} needs growth of order s > 2. No positivity of the function B_x itself is used.
3. *Lemma 3.2.* The exponent κ = s−3 is smaller than s−1. In the region e^{−1} ≤ p/q ≤ e the angle at y is used, not the one at x. (d): p, q > δ ≥ r gives 1/2 < p/q < 2.
4. *Lemma 5.2.* The two vertices of the shortest side carry opposite values f(α) and −f(α+γ); γ ≤ π(p/q)sin α; the sine on [α, α+γ] is at least ½ sin α by concavity; the third vertex gives (p/r)² ≤ 2p/q for every exponent s−2, because s−(s−2) = 2. Constants do not depend on n.
5. *Proposition 6.3.* On the part with sin α ~ 2^{−k} the loss is 2^{k(s−2)} and the gain 2^{−k(s−1)}; the logarithm in Lemma 6.2 costs a factor 1+k. The sum over i ≤ j converges because of the factor 2^{i−j}.
6. *Order of the constants in Proposition 7.2.* C_0 and ϱ_0 (Corollary 4.4), C_1 (Proposition 6.3): depend on d, s only. Then n, then C(n). W_δ(ν) < ∞ for every finite ν with growth, so it may be absorbed. W_{δ_1} ≤ W_δ + Λ²ν(ℝ^d)log(1/ϱ_0).
7. *Section 4.* The rigidity lemma uses s ∉ ℤ only at the very end; no condition on (s,d) is used. The compactness argument needs (iii) only to exclude a point mass. Both absorptions are absorptions into the same finite W.
8. *Section 8.* Radial exponent in (8.3): d−s−2σ_* = ε_* > 0; angular exponent d+1−s > −1. The function in (8.5) is odd times (even part), because the odd part of Ψ vanishes. In Section 8.5 the bound ϖ^{1−s} and s−1+2σ_* < d−1 are enough, also for d = 2, 3.

**Range.** 1 < s < d, s ∉ ℤ, is exact: for integers the implication is false (s-planes), and s < 1 is not claimed. For s = 3 < d nothing is claimed in the theorems; Propositions 1.4 and 1.5 and Sections 3, 5, 6 are stated for the ranges for which they are proved.

**Converse.** (1.2) ⇒ boundedness of all operators with kernels (1.1), with one constant, is [JN16, Theorem 1.1] for s ∉ ℤ; the proof is [JN19, Theorem A.1], for every s ∈ (0,d). The paper quotes it correctly and does not claim it.

## 2. Quoted results, opened at the sources

| Source | Result |
|---|---|
| [JN16] arXiv:1604.02014, pp. 1–4 | Theorem 1.1 with the kernels (1.1), one constant, all cubes: as quoted. The quotation from p. 3 is exact (a misprint in the source, "condion", is hidden by the bracket). The footnote on constants that depend on the kernel is covered by (ii). |
| [JNT18] arXiv:1612.04754 | Section 1.1 (name of the conjecture), Theorems 1.1–1.3, 3.1, Theorem D: as quoted; the kernels in Theorem 1.3 have ψ ∈ C^∞([0,∞)), see m4 |
| [JNRT20] arXiv:1602.02821 | Theorem 1.1, d−1 < s < d: as quoted |
| [JN19] arXiv:1507.08329 | Appendix A, Theorem A.1: sufficiency for every s ∈ (0,d) |
| [CP16] arXiv:1401.6863 | Theorem 1.1: kernels x_i^{2n−1}/\|x\|^{2n−1+α} in the plane, 0 < α < 1, capacity comparable with C_{2(2−α)/3,3/2}; the proof uses the Wolff energy (its Section 5): as quoted |
| [CMPT12] arXiv:1110.1302 | kernels x^{2n−1}/\|z\|^{2n}: as quoted |
| [CPT16] arXiv:1410.5272 | Theorem 1.1: Wolff energy and differences of densities, all non-integer s |
| [ENV10] arXiv:0801.1855 | Theorem 4.6 (used in [JN19, Appendix A]) |
| [GS19], [JNT18] for integers | Theorem D and Theorem 1.2 of [JNT18]: as quoted |
| [Dav91], Chapter 3, Proposition 1.4 | quoted in the same way in [JN16, Section 2.3] and [JNT18, Section 2.7]; the paper gives its own proof |
| [RSF] | (1.2), (1.3), (1.5), Theorem 1.2, Corollary 1.3(a), Theorem 1.4(b), Lemma 2.1, Proposition 6.3, Section 1.1: numbers and contents agree |
| [SFR] (draft 1, md5 2d6f9cfb) | Theorem 1.4 with the ranges (62,36), (32,60); Section 5 with (61,97), (31,91); ranges d ≤ 51, min(s,d−s) ≤ 13: agree. *Compare again when that paper is final.* |

Not accessible: [MPV05], [Mat95], [Ste70], [Dav91] (standard statements; quoted as in the papers above). Bibliographic data of all journal articles compared with Crossref: no error.

## 3. History and novelty

The text agrees with `catalog/recheck/priority_check_1222.md`, Section 2. The question was open for 1 < s < d−1; the paper says so, and says that for the pairs in [RSF, SFR] the theorem is not new. "As far as we know" is used. An own short search (arXiv: Wolff energy, Mateu–Prat–Verdera, homogeneous kernels of non-integer dimension) found no earlier result. Two credits should be added (m2, m3).

## 4. Computations (own code, `code_audit1/`; no proof depends on them)

- `check_a1.py`: Proposition 1.4(a) and (3.1) exact in the squared sides; (2.3) exact at a rational point; the algebra in Lemma 2.3 exact; Lemma 2.2 against quadrature for (d,l,τ) = (4,0,0.7), (4,1,1.3), (5,2,0.4), (7,3,2.1): 10 digits; Lemma 3.2(a): constants at most 30; a first random test of Lemma 5.2.
- `code/check_kernel.py`, `check_comparison.py`, `check_pairing.py` of the paper were run again: same outputs.
- `check_a4.py`: Lemma 5.2 on a dense grid: for s = 3.2, 4.5, 7.5, 15.5 the best constant converges to 1.0, 6.9, 17.5, 37.4 as n runs from 1 to 4096. So it does not depend on n, and the rate n^{−1/2} cannot be improved.
- `check_a3.py`: see Section 5.
- `check_a2.py`: J(BΦ) with B at the three vertices and J(G°Φ) agree to 8 digits for four choices of (d,s,Φ); Proposition 6.3 on a random Cantor measure of dimension 3.5 in ℝ⁴ (4096 points): the quotient of the two sides is 3.36, 0.80, 0.16, 0.03 for n = 1, 4, 16, 64.

## 5. The alternative in the blind reconstruction

The alternative is in Section 7 of `blind_reconstruction_A.md`; its Sections 5 and 6 contain Proposition 1.5 and remarks. I checked its Sections 1–5 and 7 line by line: correct. Answer to the question whether the paper should use it:

| Part | What it would replace | Recommendation |
|---|---|---|
| 7.5: [JNT18, Theorem 3.1] and a mollification | Section 4 up to Proposition 4.1 | **Not needed.** Section 4 is a complete proof; its reference to [RSF, Proposition 6.3] is a credit, not an input. Keep it and add the sentence m5, so that the reader sees the refereed source. (If the paper has to be shortened: with 7.5 this step takes about one page instead of almost three, and Corollary 4.4 needs only l = 1.) |
| 7.1, 7.2: size, multipliers and positivity of the kernel [RSF, (1.2)] for 1 < s ≤ 3 | the quotations of [RSF] in Theorem 1.2 for 1 < s < 3 and in Section 8.5 (Proposition 1.5 for s ≤ 3) | **Yes, recommended.** These are the only two places where a proof of the paper rests on an unpublished text. |
| Lemmas 3, 4 (weighted norm, Weierstrass) | Lemmas 5.1, 5.2 | No. The partial sums of the power series in the paper are simpler, with a rate. |
| Lemma 1 (dyadic cubes) | Lemma 6.1 (net of directions) | No. Both are correct; the paper's version is complete. |

`optional_s_le_3.diff` contains the second item, written in the notation of the paper: a new Section 8, "The range 1 < s ≤ 3" (two pages), with a complete proof of

- Lemma 8.1: the kernel on ℝ×S is β = 2∂_t[sinh(½(s+1)t)·(2cosh t−2c)^{(1−s)/2} − sinh t], its size, its multipliers, their positivity for s ≤ 3 (a telescoping sum of arctangents, where s+1 ≤ 4 is used) and the lower bounds for all l;
- Proposition 8.2: W_δ(ν) ≤ C(Σ_m∫|T_{K_1m,ϱ_0δ}ν|²dν + Λ²ν(ℝ^d)) for 1 < s < 3, s ≠ 2, hence Theorem 1.2 for these s with D = 1.

The dual certificates become Section 9, and Section 9.5 uses Lemma 8.1. No statement of the paper changes. After this change no proof in the paper uses a companion paper; m1 is adapted. The multipliers are computed with the Gaussian integral and Hecke's identity from the paper's own Lemma 2.2, which is shorter than both sources.

*State of the checks of this part:* the statements are [RSF, Theorem 1.2, Corollary 1.3(a), Theorem 1.4(b)] (two paper audits there); the argument for the positivity is that of the blind reconstruction, 7.2; I derived every line again; `check_a3.py` confirms the formula for β, the vertex sum, the multipliers for l = 0,…,3 and d = 2, 3, 4, 7 (5 digits or more) and 0 < Θ_l < π in 300 random cases. The text itself was written by me, so the merger should read it once line by line before it is used. If there is no time for this, `fixes.diff` alone is enough: the quotation of [RSF] is correct.

*Remark for later versions, not proposed now.* [SFR, Theorem 1.7] (draft) proves the step of Section 4 without compactness and with l = 1 only. With it the constants, and so D(d,s), could be computed in principle; the sentence in Section 1.5 that the dependence of D is not known because of the compactness argument is correct for the present proof.

## 6. House style

Author line, `pdfauthor` and the Acknowledgments sentence are exact; the sentence occurs once. No other product, company or address is named. 15 references, all cited, none missing. The abstract claims nothing beyond the theorems; it should say that the case s < 3 is quoted (m1).

## 7. Issues (all MINOR; every old text occurs exactly once)

**m1 (abstract).** For s < 3 the theorem is not proved here but quoted; the introduction says so, the abstract does not.
- old: `The proof uses an explicit function of the three vertices of a triangle, which contains a power of the area.`
- new: `For $s<3$ the $s$-Riesz transform alone suffices; this is proved in a companion paper. The proof for $s>3$ uses an explicit function of the three vertices of a triangle, which contains a power of the area.`

**m2 (Section 1.2, credit before Corollary 1.3).** The qualitative statement for s < 1 and s > d−1 is credited only through a companion paper.
- old: `The following qualitative consequence is known for the $s$-Riesz transform alone if $0<s<1$ or $d-1<s<d$, and for the pairs $(s,d)$ in \cite{RSF,SFR}; see \cite[Section~1.1]{RSF}.`
- new: `The following qualitative consequence is known for the $s$-Riesz transform alone if $0<s<1$ \cite{MPV05} or $d-1<s<d$ \cite{ENV14,JNRT20}, and for the pairs $(s,d)$ in \cite{RSF,SFR}; see \cite[Section~1.1]{RSF}.`

**m3 (Section 1.5, open question (2)).** For s = d−1 and for the integer pairs in the companion papers the answer is known, already for the Riesz transform.
- old: `We do not know whether, for all integers $1<s<d$, the boundedness of all homogeneous odd operators implies this condition.`
- new: `The boundedness of the $s$-Riesz transform alone implies this condition if $s=d-1$ \cite[Theorem~1.2]{DT26}, and also if $d\le53$ or $\min\{s,d-s\}\le13$ \cite[Theorem~1.6(c)]{RSF}, \cite[Theorem~1.8(d)]{SFR}. For the other integers $1<s<d$ we do not know whether the boundedness of all homogeneous odd operators implies it.`

**m4 (Section 1.5, class of kernels in [JNT18, Theorem 1.3]).** The source has C^∞([0,∞)).
- old: `where $\ph\in C^\infty(0,\infty)$ and $|\ph^{(k)}(t)|\le C_kt^{-k}$.`
- new: `where $\ph\in C^\infty([0,\infty))$ and $|\ph^{(k)}(t)|\le C_kt^{-k}$ for all $k\ge0$.`

**m5 (Section 4).** The reader should know that this step is also available from a refereed theorem.
- old: `Similar results are \cite[Theorem~3.1]{JNT18} and \cite[Theorem~1.1]{CPT16}. We give the proof for completeness.`
- new: `Similar results are \cite[Theorem~3.1]{JNT18} and \cite[Theorem~1.1]{CPT16}. (One can also deduce Corollary~\ref{cor:lower} from \cite[Theorem~3.1]{JNT18}, which concerns the square function with the single kernel $u\,\ph(|u|)$, where $\ph$ is a smooth cut-off function: apply it to the convolution of $\nu$ with a smooth probability density supported in $B(0,\delta)$, and use the terms with $l=1$ in \eqref{eq:squares}.) We give a proof for completeness.`

**m6 (proof of Lemma 6.1).** "sin∠(z−x,e_i) ≤ 2ϑ" uses the triangle inequality for the sine.
- old: `For $e,e'\in S$ the number $\sin\angle(e,e')$ depends only on the lines $\R e$ and $\R e'$.`
- new: `For $e,e'\in S$ the number $\sin\angle(e,e')$ depends only on the lines $\R e$ and $\R e'$, and it is a metric on the set of these lines.`

**m7 (proof of Lemma 3.3).** (1.7) was defined for measures with bounded support, the lemma is stated for finite measures.
- old: `By Lemma~\ref{lem:sizeB}(c) $B_x(y,z)$ is integrable over $\{p>\delta,\,q>\delta\}$ with respect to $d\nu^3$.`
- new: `By Lemma~\ref{lem:sizeB}(c) $B_x(y,z)$ is integrable over $\{p>\delta,\,q>\delta\}$ with respect to $d\nu^3$, and \eqref{eq:Q} converges absolutely for every $x$.`

**m8 (proof of Lemma 7.3).** "tends to at least".
- old: `As $\eps\to0$, the right side tends to at least $\frac12(2\varrho)^{1-s}\mu(B)^2$, because $\mu$ has no atoms.`
- new: `As $\eps\to0$, the lower limit of the right side is at least $\frac12(2\varrho)^{1-s}\mu(B)^2$, because $\mu$ has no atoms.`

**m9 (preamble).** The operator name `\im` is never used; remove the line.

**Bibliography for m2, m3** (before [Dav91] and before [GS19]):

```latex
\bibitem{DT26}
D.~D{\fontencoding{T1}\selectfont\k{a}}browski and X.~Tolsa, \emph{The measures with $L^2$-bounded Riesz transform and the Painlev\'e problem}, Mem. Amer. Math. Soc. \textbf{321} (2026), no.~1634; arXiv:2402.08615.

\bibitem{ENV14}
V.~Eiderman, F.~Nazarov and A.~Volberg, \emph{The $s$-Riesz transform of an $s$-dimensional measure in $\mathbb R^2$ is unbounded for $1<s<2$}, J. Anal. Math. \textbf{122} (2014), 1--23; arXiv:1109.2260.
```

`code_audit1/make_fixes.py` applies all replacements; `code_audit1/make_optional.py` makes the optional change.

**For the merger.** [SFR] is still a draft: compare the ranges in Section 1.4, Section 1.5 and in m3 (d ≤ 51, d ≤ 53 for integers, min(s,d−s) ≤ 13, the pairs (62,36), (32,60), (61,97), (31,91)) and the numbers of its Theorems 1.4, 1.8(d) and Section 5 with its final version.
