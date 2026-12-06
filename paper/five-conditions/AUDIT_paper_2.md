# Audit of `paper/five-conditions/` (Paper Auditor 2, independent)

Date: 2026-12-06. Audited: `main.tex`, `main.pdf` (15 pages) and `code/`. Sources compared: the arXiv source of the paper by Nazarov, Treil and Volberg (NTV) in `data/src/P011/`, the arXiv PDF of math/9711209 (36 pages), and the text of the journal article (J. Amer. Math. Soc. 12 (1999), 909–928). I did not read any other paper audit. All scratch work is in `/tmp/audit2/`, run on at most 2 cores.

## 1. Summary

The paper claims four things:

- **Theorem A.** Joint \(A_2\) (1.1) with constant \(Q\) plus the first testing condition (T1) with constant \(T\) implies the Carleson condition (1.2) with constant \(\frac{16}{3}Q+3T\), and symmetrically for (1.3).
- **Corollary B.** Uniform boundedness of the multipliers is equivalent to (1.1) plus the boundedness of \(T_0\).
- **Theorem C.** Each of eight explicit sets is the fail-set of some pair, so (1.1), (T1), (T2) are independent.
- **Table 1 and Section 7.** Of the 32 possible fail-sets, 7 are excluded, 13 are realised and 12 are undecided. Section 7 adds reductions and necessary conditions for the basic undecided problem.

The mathematics is correct. I found no error in any theorem, proof, example, table entry or constant. I wrote my own exact-rational code directly from the definitions, without using the paper's code, and it reproduces every number in the paper. Exact checks on 9216 random trees, plus adversarial searches, found no violation of Theorem A, of its local form, or of the strict-reading Corollary 3.3. The largest observed ratio to the constant of Theorem A is 0.7934, from the paper's own extremal family. This is consistent with the lower bound \(\frac{27}{34}\approx0.7941\) of Remark 3.4. I re-derived the proof of Theorem A by hand, in both the Bellman form and the walk form, along with all proofs of Section 7. All are correct.

The paper's four scripts rerun with byte-identical outputs. The paper compiles cleanly. The PDF metadata and the author line are as prescribed. The writing rule holds: the only company or product names are in the prescribed acknowledgment line.

One citation problem must be fixed. The bibliography entry [NTV99] gives the journal article, but every locator used in the paper refers only to the longer arXiv preprint: Theorems 0.2/0.3, Sections 1/7/10, (7.1)–(7.3), Lemma 3.3, Theorems 3.1/3.2, the Remark after Theorem 5.1, and page 35. The quotation also comes from the preprint. None of these locators exists in the journal version, whose wording of the question also differs. A minor cleanup of stale labels in the code is also required.

Literature search: I screened all 272 works citing the journal article by title and abstract, and ran targeted searches. Nothing answers the NTV independence question, and nothing contains Theorem A or Corollary B. The novelty claim stands. One related remark in [VV] should optionally be mentioned (O4).

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS**

## 3. Required changes

### R1. Make clear which version of [NTV99] the locators refer to

**Problem.** The entry reads "J. Amer. Math. Soc. 12 (1999), no. 4, 909–928; arXiv:math/9711209." The two are different texts:

- The journal article (20 pages) consists of an introduction, Section 1 (weighted Carleson imbedding), Section 2 (Sawyer theorem for positive kernels), Section 3 (square function), Section 4 (Haar multipliers, for general coefficient sequences \(a_J\)) and concluding remarks.
- In the journal article the conditions are labelled (1), (2\(_w\)), (2\(_v\)). There is no Theorem 0.2 or 0.3, no Section 7, no (7.1)–(7.3), no Lemma 3.3, no Theorem 3.1 or 3.2, no Theorem 5.1 and no Section 10.
- The question is stated there as: "We do not know whether these five conditions are independent. We strongly believe they are."

Every locator in the paper is correct for the arXiv preprint. I checked each one against `data/src/P011/main.tex` and the arXiv PDF:

| Locator in the paper | arXiv source line |
|---|---|
| Theorem 0.2 | 331 |
| Theorem 0.3 | 358 |
| Section 1: (1.1)–(1.3), the one-weight remark, "In general this is not the case" | 440–505 |
| Theorem 3.1 | 766 |
| Theorem 3.2 | 835 |
| Lemma 3.3 | 862 |
| Theorem 5.1 and the Remark after it | 1431–1452 |
| Section 7, (7.1)–(7.3) | 1649–1754 |
| Section 10, item 2 (page 35 of the 36-page PDF; quote verbatim) | 2445 |

A reader who follows the journal reference finds none of them. The paper says "page 35 of the arXiv version" only once, at the quotation.

**Required fix (minimal version; exact wording).**

(a) Replace the bibliography entry by:

```latex
\bibitem[NTV99]{NTV99}
F.~Nazarov, S.~Treil, and A.~Volberg, \emph{The Bellman functions and two-weight inequalities for Haar multipliers}, J. Amer. Math. Soc. \textbf{12} (1999), no.~4, 909--928. Expanded preprint version: \emph{Bellman functions and two weight inequalities for Haar multipliers}, arXiv:math/9711209, 1997.
```

(b) In Section 1.1, replace "The labels \eqref{c11}--\eqref{c13} are those of~\cite[Section~1]{NTV99}." by:

> Theorem, section, equation and page numbers of~\cite{NTV99} refer to its preprint version arXiv:math/9711209, which is longer than the journal version and numbered differently. In the journal version, with all coefficients equal to $1$, \eqref{c11}, \eqref{c12}, \eqref{c13} are the conditions (1), (2$_w$), (2$_v$), and \eqref{t1}, \eqref{t2} are the conditions of its Section~2 for $T_0$. The labels \eqref{c11}--\eqref{c13} are those of~\cite[Section~1]{NTV99}.

(c) Replace "In the concluding remarks of~\cite{NTV99} (Section~10, item~2; page~35 of the arXiv version) the authors write:" by "In the concluding remarks of the preprint version of~\cite{NTV99} (Section~10, item~2, page~35) the authors write:". After the quotation, add:

> The concluding remarks of the journal version list the five conditions explicitly as (1), (2$_v$), (2$_w$) and the two conditions for $T_0$, and say: ``We do not know whether these five conditions are independent. We strongly believe they are.''

This sentence also supports the paper's reading of "the 5 conditions" in the next paragraph.

An equivalent alternative is to split the entry into two keys, for example [NTV97] for the preprint and [NTV99] for the article, and to use [NTV97] for every locator. There are about 15 such `\cite[...]{NTV99}` commands, at lines 72, 74, 78, 82, 86, 122, 126, 132, 156, 196, 200, 204, 328, 501, 503 and 681.

### R2. Remove stale "under verification" labels from the shipped code (trivial)

The paper presents Section 7 with complete proofs, and I re-derived all of them. The accompanying code still describes Section 7 as unverified:

- In `code/check_identities.py`, line 103, replace `print("== Section 7 (under verification): identities")` by `print("== Section 7: identities")`, then regenerate `code/check_identities.txt`. Only that one line of the output changes.
- In `code/check_pending.py`, line 1, replace `"""Checks for Section 7 (statements under independent verification).` by `"""Checks for Section 7.`. Renaming the file to `check_section7.py` is optional; if you do, update its `Run:` line and its output file name.

## 4. Optional suggestions

- **O1 (Remark 7.6(i), explicit range of ε).** The counterexample is correct, but the contradiction with Proposition 7.5 requires \(\varepsilon\) small, not every \(\varepsilon\in(0,1)\). For example, at \(\varepsilon=1/2\) the ratio is \(2\), below \(1+\sqrt{2V}+4V\). After "The ratio of the two constants is at least $1/\eps$, while $V<1$." add:

  > Since $1+\sqrt{2V}+4V<5+\sqrt2$ for $V<1$, the strict reading of Proposition~\ref{prop:relAinf} fails for every $\eps<1/(5+\sqrt2)$, and letting $\eps\to0$ shows that in the strict reading the constant of \eqref{t1} is not bounded by any function of $V$ times the constant of \eqref{t2}.

- **O2 (Remark 3.4, the factor \(1-2^{-n}\) is not needed).** Use \(J=[0,2^j)\) instead of \(J_0\). Then \(P_J/b_J=\bigl[4(2^n-1)+4(1-2^{-j})\bigr]/(1+\varepsilon2^j)\), which tends to \(4\cdot2^n\) as \(\varepsilon\to0\) and then \(j\to\infty\), while \(Q\) and \(T\) do not change. So the ratio tends to \(\frac{27}{34}\) already for every fixed \(n\ge2\). Exact check at \(n=6\), \(\varepsilon=2^{-30}\), on the window \([0,64)\): the supremum ratio is 0.792567, against 0.781710 at \(J_0\). The stated lower bound is correct as it stands.

- **O3 (Remark 5.3(ii)).** NTV give no example, and none seems to be known. Suggested addition:

  > No example is given there. By Corollary~\ref{cor:B}, such an example exists if and only if one of the undecided sets $\{\Tone\}$, $\{\Ttwo\}$, $\{\Tone,\Ttwo\}$ is a fail-set.

- **O4 (related work).** [VV] remarks in its introduction, citing a Bellman-function argument of Nazarov and Volberg, that (1) and (2\(_u\)) together are not sufficient. In the paper's notation this means (1.1) with one Carleson-type condition. Theorem C gives explicit pairs with the exact fail-sets \(\{1.3,\mathrm{T2}\}\) and \(\{1.2,\mathrm{T1}\}\). Suggested sentence for Section 1.3:

  > It is remarked in~\cite{VV} that \eqref{c11} together with one of \eqref{c12}, \eqref{c13} is not sufficient; Theorem~\ref{thm:C} gives explicit pairs with fail-sets $\{1.3,\Ttwo\}$ and $\{1.2,\Tone\}$.

  Also optional: D. Chung, W. Huang, J. C. Moraes, M. C. Pereyra and B. D. Wick, *Weighted inequalities for t-Haar multipliers*, J. Geom. Anal. 35 (2025), no. 6, Paper No. 173 (arXiv:2303.14556). It proves a two-weight characterization in the NTV form and shows that, in the one-weight case \(u=v\) with \(t\notin(0,1)\), the positive-operator condition follows from the other three. This is a one-weight analogue of the redundancy phenomenon. It is not an overlap.

- **O5 ([N]).** The preprint is usually cited as an unpublished manuscript; for example, S. Kakaroumpas and S. Treil, Adv. Math. 376 (2021), 107450, cite it as "A counterexample to Sarason's conjecture, unpublished manuscript". The current entry matches how NTV cite it, so no change is needed.

- **O6 (Corollary 3.3).** The strict-reading constant \(\frac{160}{3}Q+24\sqrt{QT'}+3T'\) is far from sharp: the largest observed ratio was 0.0716. This is harmless, since the statement is qualitative. A remark that the constant was not optimized would be enough.

- **O7 (context, no change needed).** The journal version's concluding remarks also state, without proof, that (1) alone suffices if \(v\) or \(w\) is in \(A_\infty\). Remark 5.3(i) correctly relies on the proved preprint Theorems 3.1 and 3.2 instead.

## 5. Verification record

### 5.1 Independent code

My code is in `/tmp/audit2/a2lib.py`. It has two independent evaluators on finite dyadic trees with piecewise-constant weights, both in exact rational arithmetic:

- `literal`: every left side computed from the definitions, both readings (\(\subseteq\) and \(\subsetneq\)).
- `recursive`: the recursions of Lemma 2.1.

Tests are in `test_thmA.py`, `test_examples.py`, `test_E1.py`, `test_thmC.py`, `test_sec7.py`, `test_symbolic.py` and `search.py`.

### 5.2 Theorem A, local form (Theorem 3.2), strict reading (Corollary 3.3)

The random runs used 9216 trees (6 seeds × 1536), of depth 2–9, from six families: uniform, heavy, one-weight, cascade, spine and spikes.

- For 8460 trees of depth ≤ 6, the literal and recursive evaluations agree exactly at every node.
- About 3.77 million exact identities and about 8.6 million exact inequalities were checked, with 0 failures. They cover Lemma 2.1(a)–(c); the Lemma 3.1 identity with \(\rho\ge0\), and its mirror; Theorem 3.2 and its mirror; all forms of Corollary 3.3; and \(P_J\le P^{\subsetneq}_J+4Qb_J\).

Observed maxima:

| Quantity | Max observed |
|---|---|
| \(C_{1.2}/(\frac{16}{3}C_{1.1}+3C_{T1})\) | 0.72692 (spikes) |
| Mirror \(C_{1.3}/(\frac{16}{3}C_{1.1}+3C_{T2})\) | 0.72656 |
| Local \(\frac{P_J}{b_J}\big/(\frac{16}{3}Q_J+3T_J-4s_J)\) | 0.738185 |
| Strict \(C^{\subsetneq}_{1.2}/(\frac{16}{3}Q+3T^{\subsetneq})\) | 0.7157 |
| \(C_{1.2}/(\frac{160}{3}Q+24\sqrt{QT'}+3T')\) | 0.0716 |

Adversarial searches, each re-verified exactly:

- Floating-point hill-climbing over depth-5 trees: best 0.766.
- Spine search at depth 8: 0.693845.
- The Remark 3.4 family is a local maximum under perturbation. At \(J_0\) it gives 0.744485, 0.781710, 0.791016 and 0.793342 for \(n=4,6,8,10\), equal to \(\frac{27}{34}(1-2^{-n})\). The supremum over the window is 0.792567 at \(n=6\) (see O2).
- No ratio exceeded \(\frac{27}{34}\).

### 5.3 Remark 3.4 ("On the constant")

I checked exactly, for \(n=2,3,4,6\), \(c\in\{0,\frac19,\frac14\}\) and \(\varepsilon\in\{1,2^{-10},2^{-30}\}\):

- \(P_{J_0}/b_{J_0}=4(2^n-1)/(1+\varepsilon)\);
- \(Q=(1-c)(2^n+\varepsilon)\);
- \(T\le 8c^22^n\);
- the displayed lower bound;
- the argmin \(c=\frac19\) of \(\frac{16}{3}(1-c)+24c^2\), the value \(\frac{136}{27}\), and the limit \(\frac{27}{34}\);
- for \(c=0\): \(T=0\) and \(C_{1.2}/Q\to4(1-2^{-n})\), so \(\alpha\ge4\).

### 5.4 Theorem C (all eight fail-sets) and the examples

**Example 4.4** (\(v=w=W\), the dyadic logarithm, fail-set {1.1}):

- Best constants: (1.2) = (1.3) = 12 and (T1) = (T2) = \(96\ln2-48\approx18.5421\).
- Strict constants: 8, 8 and \(48\ln2-24\approx9.2711\), the last attained at \([0,2)\).
- (1.1) is unbounded: \((L+2)^2\) at truncation \(L\).
- On the window \([0,4)\), the block value of (1.2) at \([0,4)\) tends to 3 as \(L\to\infty\) (2.998962 at \(L=14\)).
- The untruncated value of (T1) at \(J_n\) is at most \(96/(n+2)^2\).

**Example 4.5** (spine blocks): all closed forms hold exactly. For example, at \(L=8\), \(\eta=\frac18\): (1.1) = 1, (1.2) = 19.7607 (strict 16.6982), (1.3) = 1.1878 < 8/3, (T1) = 44.4117 (strict 36.4501), (T2) = 10.8246 ≤ 16. The bounds for \(\eta=1/L\) hold, and so does Remark 4.6.

**Lemma 4.2** (gluing): I placed three blocks on \([1,4)\) inside the window \([0,8)\). The inclusive best constants of the glued pair equal the supremum of the block constants. Each strict constant lies between the strict and the inclusive block suprema.

**Theorem C**: I realised all eight patterns by blocks and unions. Failing constants grow with \(L=4,8,12\); for example, the strict (1.2) constant is 5.20, 16.70, 28.90 and the strict (T1) constant is 7.25, 36.45, 71.28. In the {1.1} pattern, (1.1) is 9, 25, 49. The holding constants stay bounded: at most 3.00 for (1.2)/(1.3) and at most 12.48 for (T1)/(T2).

### 5.5 Table 1, Proposition 5.1, Proposition 7.2, Remarks 5.3 and 7.9

I re-did the combinatorics by hand: 13 realised, 7 excluded and 12 undecided, for a total of 32.

- In Remark 5.3(iii), the five left-column sets and the sets \(\{1.1\}\cup F'\) follow from Lemma 4.2.
- The seven right-column unions in Remark 7.9 are correct.
- "All 12 undecided sets are realised if \(\{\mathrm{T1}\}\) is realised by blocks" is correct.
- Remark 5.3(i) agrees with preprint Theorems 3.1 and 3.2.

### 5.6 Section 7

**Example 7.1** (\(v=1\), \(w=\frac34x^{-1/4}\) on \([0,1)\)):

- \(P/b\) at \([0,1)\) is exactly \(\frac12\).
- Truncated sums: 0.484147 (\(|I|\ge2^{-9}\)), 0.498018 (\(2^{-15}\)), 0.499505 (\(2^{-19}\)), 0.499825 (\(2^{-22}\)), 0.499876 (\(2^{-23}\)). The paper reports 0.49988.
- The level contributions decay by the ratio \(2^{-1/2}\).
- Homogeneity holds: \(P/b\) at \([0,h)\) is \(\frac12h^{-1/4}\).
- Strict unboundedness, the mirror pair and the unions of Proposition 7.2 check out.

**Lemma 7.3, Lemma 7.4, Propositions 7.5 and 7.7, Corollary 7.8**: 1504 random trees and 260,288 exact checks, with 0 failures. I re-derived all of these proofs by hand.

**Remark 7.6(i)**: exact values

- strict (T1) at \(J\) = \(\varepsilon/2\);
- the strict left side of (T2) is \(2^{-k}\varepsilon^2/2\) at \([0,2^k)\), \(k\ge0\), and \(0\) elsewhere, so its best constant is \(\varepsilon^2/2\);
- \(V=(1-\varepsilon)^2\);
- inclusive (T1) = (T2) = \(\varepsilon\).

These hold for \(\varepsilon=\frac12,\frac1{10},10^{-3},10^{-6}\) and for my own choices. The contradiction requires \(\varepsilon<1/(5+\sqrt2)\) (see O1).

**Symbolic checks**: my own 39 identities, all exact. They cover:

- Lemma 3.1 and its three parts, for both signs of \(xy\);
- the walk form;
- Lemma 7.3, \(8|xy|K-\ell=16x^2y^2s\), \(f^2a+f(K_-+K_+)=b\ell\) and \(\Phi=m^2/s+\ell\);
- (7.1), the variance identity, and the \(u\)-martingale with its jumps and quadratic variation;
- the constants of Theorem 3.2, Corollary 3.3 and Remark 3.4;
- the series of Examples 4.4 and 4.5.

### 5.7 Independent re-derivation of the proof of Theorem A

I re-derived the following:

- **Bellman function.** \(B=ab^2-\frac12bK+\frac{K^2}{4a}=b\Psi(s,K)\) with \(\Psi(s,X)=s-\frac X2+\frac{X^2}{4s}=\frac34s+\frac{(X-s)^2}{4s}\ge\frac34s\).
- **Walk identities.** \(\mathbb E_w[s]-s=s(y^2+2xy)\), \(\mathbb E_w[K]-K=y\delta-4|xy|s\), and \(\mathbb E_w[K^2/s]-K^2/s=\frac{(\delta-mx)^2}{s(1-x^2)}-\ell\).
- **Lemma 3.1.** \(\frac12(B_1+B_{-1})-B=\frac34y^2sb-\frac5{16}b\ell+b\rho\) with \(\rho\ge0\).
- **Telescoping.** The bounds \(B\le(Q+\frac T4)b\) at the bottom level, \(\sum|I|b_I\ell_I=|J|M_J\le|J|Tb_J\), and \(B_J\ge\frac34s_Jb_J\) give exactly \(P_J\le(\frac{16}{3}Q_J+3T_J-4s_J)b_J\).

Limiting cases:

- \(|x|,|y|<1\) and \(s>0\) hold for admissible pairs, so no division by zero occurs; \(1-x^2>0\) in the walk identity.
- All summands are nonnegative, so \(n\to\infty\) is monotone convergence.
- If \(T=0\), then \(K\equiv0\) and the bound is \((\frac{16}{3}Q-4s_J)b_J\). This is consistent with \(\alpha\in[4,\frac{16}{3}]\).
- If \(Q\) or \(T\) is infinite, the statement is vacuous.
- The strict reading follows via \(M_I/b_I\le(\sqrt{T^{\subsetneq}}+4\sqrt Q)^2\).
- Corollary B follows from preprint Theorems 0.2 and 0.3 plus Theorem A, in both readings.

### 5.8 Citations

**[NTV99]**: see R1. The quotation agrees verbatim with arXiv source line 2445. The preprint's (1.2) is \(|\Delta w|^2\langle v\rangle\le C\langle w\rangle\), matching the paper. Preprint Lemma 3.3 with \(\alpha=1\) is the joint-\(A_2\) bound for \(|J|^{-1}\sum|\Delta v||\Delta w||I|\).

**[VV]**: Theorem 2 of [VV] is exactly this estimate, with constant \(16M\), and [VV] finds its exact Bellman function. The paper's description is correct.

**Other entries**: B, FKP, LSU (arXiv:0911.3437), NTV08 (Math. Res. Lett. 15 (2008), 583–597), S1, S2, Tr (Abel Symp. 9, 2015, 185–195), VV (Algebra i Analiz 18:2 (2006), 24–56; St. Petersburg Math. J. 18 (2007), 201–222) and Vu (J. Fourier Anal. Appl. 22 (2016), 1059–1075). I checked all of them against DOI registry data or arXiv metadata; all are correct. [N] matches NTV's own citation.

### 5.9 Novelty

I screened all 272 works citing the journal article in an open citation index, by title and abstract, and ran targeted searches for the independence question, for "joint \(A_2\) + testing implies Carleson", and for "Haar multipliers characterized by joint \(A_2\) and \(T_0\)". Nothing answers the NTV question or contains Theorem A or Corollary B.

The closest works are:

- NTV08 (individual multipliers);
- Thiele–Treil–Volberg, Adv. Math. 285 (2015), which is one-weight and non-homogeneous;
- Bañuelos–Osękowski, Math. Z. 278 (2014), which concerns a different Bellman function;
- Chung–Huang–Moraes–Pereyra–Wick, 2025 (see O4);
- the remark in [VV] (see O4).

The claim "As far as we can tell, Theorems A and C and Corollary B are new" is supported.

### 5.10 The paper's code

I copied `code/` to /tmp and reran all four scripts with one thread each:

| Script | Runtime | Output |
|---|---|---|
| `check_identities` | 3 s | byte-identical to the shipped `.txt` |
| `check_examples` | 4 s | byte-identical |
| `check_pending` | 5 s | byte-identical |
| `check_theorem1` | 36 s | byte-identical |

The numbers quoted in Sections 6 and 7.4 match the outputs:

- 33 + 13 identities;
- 4446 trees, of which 3300 were compared by brute force;
- 513,102 identities and 3,471,030 inequalities;
- maximum ratio 0.74677 (the paper says 0.747);
- the four extremal-family values;
- the logarithm limits, with the \(L=60\) error below \(10^{-14}\);
- eight spine blocks;
- 1608 trees and 682,800 checks;
- 0.49987615.

### 5.11 Build, metadata, writing rule

**Build.** Three LaTeX passes in /tmp, each with exit code 0. The log has no warnings, no overfull or underfull boxes and no undefined references. The result is 15 pages, and its text is identical to the shipped `main.pdf`.

**Metadata** (built and shipped PDFs):

- Author is exactly "Curated by Paata Ivanisvili".
- Title is the full title.
- Creator, Producer, Subject and Keywords are empty, and there is no engine banner.
- There is no `\address`, `\email` or `\thanks`.
- The author line appears on the title page and in the running heads.

**Writing rule.** I ran a case-insensitive search for company, laboratory and product names and e-mail domains over `main.tex`, `STATUS.md`, `code/*` and the PDF text. The only hit is the prescribed acknowledgment line, which appears once, at the end of the text. The other matches were false positives: the subscript "a_I" in the PDF text, and a generic phrase in `STATUS.md` that names no company.

## Re-review

Date: 2026-12-06. Re-checked: the revised `main.tex` (758 lines), `main.pdf` (15 pages) and `code/`, using `REVISIONS.md` and the full diff against the copy of `main.tex` I audited. I did not open the other audit; `REVISIONS.md`, which summarizes the requests of both audits, was read as instructed. All scratch work is in `/tmp/audit2/`, run single-threaded.

### Re-review verdict

**PASS**

Both required changes are made correctly. The sharpened Remark 3.4 and the repaired gluing argument are correct, and no changed passage introduces an error. The build and the metadata are clean. Three optional wording points are listed at the end; none is needed for acceptance.

### R1 (NTV citation): resolved

The entry is split into [NTV97] (arXiv:math/9711209, 1997) and [NTV99] (J. Amer. Math. Soc. 12 (1999), no. 4, 909–928, journal only).

- Every preprint locator now cites [NTV97]: Theorems 0.2, 0.3, 3.1, 3.2, Lemma 3.3, Sections 1 and 7, (3.1), (7.1)–(7.3), the Remark after Theorem 5.1, and Section 10, item 2, p. 35.
- [NTV99] carries only journal locators: Sections 2, 2.1, 4, 4.3 and 5 (p. 926).

I checked every journal locator against an archived copy of the published article (20 pages, pp. 909–928):

| Claim in the paper | Published article |
|---|---|
| Quotation at [NTV99, Section 5, p. 926] | "5. Concluding remarks" begins on p. 926. The three quoted sentences are verbatim. The first one ends a paragraph and the other two open the next. |
| (1), (2\(_w\)), (2\(_v\)) of Section 4 are (1.1)–(1.3) up to constant factors when \(a_J=1\) | They are stated on p. 924, in the proof of the Section 4 theorem. The journal's Haar functions are \(L^\infty\)-normalized, so its \(\Delta_J\) is half of the paper's \(\Delta_I\), and (1) reads \(\langle w\rangle_I\langle v\rangle_I\le4Ca_I^{-2}\). |
| Section 2 states the testing conditions with full test functions | Section 2 (p. 914) states \(\int_I\lvert T_0(w\chi_I)\rvert^2v\le C\int_Iw\) and its dual, and recalls Sawyer's original form with integrals over \(\mathbb R\). This also supports the new sentence in Remark 2.3(ii). |
| (T1), (T2) are the relaxed forms of Section 2.1 | Section 2.1 (p. 915) defines the truncated operator \(T_0^{(I)}\) and condition 1′, which it calls "just a slightly relaxed Sawyer's condition 1". |
| \(\widetilde T_0\) of Section 4.3 corresponds to \(T_0\) when \(a_J=1\) | On p. 926, \(\widetilde T_0f=\sum_J a_JA^{(w)}_JA^{(v)}_J\langle f\rangle_J\chi_J\) with \(A^{(w)}_J=\Delta_Jw/\langle w\rangle_J\). The coefficients are signed, although Section 5 calls it an operator with positive kernel. So "corresponds" is the right word. |

The new statements about the preprint also hold:

- **(7.1), (7.3)** (source lines 1709–1754). The discrete Laplacians of \(M\) and \(N\) are \(\lvert J\rvert^{-1}\langle w\rangle_JK_J\alpha_J\) and \(\lvert J\rvert^{-1}\langle v\rangle_JK_J\alpha_J\). So the exact factor \(K_J+m_J\) of Lemma 2.1 "appears as \(K_J\)".
- **Theorem 3.1** (proof at lines 772–815). The proof begins "Let \(v\in A_\infty\). Then (see [FKP]) we have (3.1)". After that it uses only (3.1), Lemma 2.1 and (1.2). So "uses \(A_\infty\) only through the summation condition (3.1)" is accurate, and the conclusion drawn in Remark 5.3(i) follows. Section 1 of the preprint attributes this kind of estimate to "[FKP] or [B]".
- **Section 1** (line 504). It says "In general this is not the case" with no proof and no example, as the new Remark 5.3(ii) states.
- **[VV].** Its introduction is "§0". Its operator is \(M_{\sqrt v}T_0M_{\sqrt u}\), so its condition (2\(_u\)) is the paper's (1.2), and the new sentence "(1.1) and (1.2) together do not suffice" is accurate. The only Nazarov–Volberg item in its reference list is J. Anal. Math. 87 (2002), 385–414, which is the new [NV] entry.

### R2 (stale code labels): resolved

- No file in `code/` contains "under verification".
- `check_identities.py` prints `== Section 7: identities`.
- `check_section7.py` (formerly `check_pending.py`) begins "Checks for Section 7."
- Neither `main.tex` nor `code/` refers to `check_pending`. `STATUS.md` and `REVISIONS.md` mention it only as history.

I copied `code/` to /tmp and reran all four scripts, one thread each. Every output is byte-identical to the shipped file:

| Script | Runtime | Output |
|---|---|---|
| `check_identities` | 5 s | byte-identical |
| `check_examples` | 6 s | byte-identical |
| `check_section7` | 8 s | byte-identical |
| `check_theorem1` | 52 s | byte-identical |

Compared with the first-round outputs, the changes are exactly those that `REVISIONS.md` describes:

- `check_examples.txt` is unchanged.
- `check_identities.txt` differs only in the Section 7 header and the Corollary 3.3 label.
- In `check_theorem1.txt` the random-tree part is unchanged. The extremal-family lines now say where the supremum is attained, and the window check of Remark 3.4 is new.
- `check_section7.txt` differs from the old `check_pending.txt` only in Part 3. It adds the comparison of \(1/\varepsilon\) with \(1+\sqrt{2V}+4V\) (False at \(\varepsilon=\frac12\); True at \(\frac1{10}\), \(10^{-3}\) and \(10^{-6}\)) and the note on \(\varepsilon<1/(5+\sqrt2)\).

### Remark 3.4 (sharpened): correct

**By hand.** Each step of the remark is right:

- \(b_{J_k}=\varepsilon+2^k\) for all \(k\le n\), including \(k<0\), and \(\Delta_{J_k}w=2^{k+1}\) for \(k<n\).
- \(P_{J_{-j}}=2^{-j}\cdot4(2^n-2^{-j})\), which gives the displayed formula.
- The list of values of \(s_I\) is complete, so \(Q=(1-c)(2^n+\varepsilon)\).
- \(M_I/b_I=8c^22^n/(\lvert J_k\rvert b_{J_k})\), with \(\lvert J_k\rvert b_{J_k}=1+2^{-k}\varepsilon\ge1\).
- The limits are right, and so are the minimizer \(c=\frac19\), the value \(\frac{136}{27}\), the limit \(\frac{27}{34}\), and \(\alpha\ge4\) from \(c=0\).

In Theorem A, \(T\) is the (T1) constant, so bounding \(M_I/b_I\) is all that is needed; the (T2) side happens to give the same maximum. The order of limits is also right. For fixed \(\varepsilon\) the lower bound tends to \(0\) as \(j\to\infty\), so \(\varepsilon\to0\) must be taken first, as the text does. This still gives \(\frac{27}{34}\) for every fixed \(n\ge2\).

**Exact check.** I used my own library, which evaluates every quantity from the definitions (`test_rr34.py`, log `rr_34.log`). The window \([0,2^m)\) is rescaled to \([0,1)\). This is legitimate because all normalized quantities are invariant under dilation. With \(\varepsilon=2^{-30}\), the following hold exactly:

- \(P_{J_k}/b_{J_k}=4(2^n-2^k)/(1+2^{-k}\varepsilon)\) for all \(-m\le k\le n\). This includes the displayed formula at \(J_{-j}\) for \(0\le j\le m\).
- \(P_J=0\) for every \(J\) other than the \(J_k\) with \(k<n\).
- \(Q=(1-c)(2^n+\varepsilon)\) and \(T=8c^22^n/(1+2^{1-n}\varepsilon)\).

The suprema over each window:

| \(c\) | \(n\) | \(m\) | Supremum of the ratio over the window | Attained at |
|---|---|---|---|---|
| 1/9 | 6 | 0, 3, 6, 8 | 0.781710, 0.792567, 0.793924, 0.794069 | \([0,2^m)\) |
| 1/9 | 2 | 0, 6, 12 | 0.595588, 0.791016, 0.794066 | \([0,2^m)\) |
| 0 (ratio to \(Q\)) | 2; 6 | 12; 8 | 3.999741; 3.999755 | \([0,2^m)\) |

These match Section 6 and `check_theorem1.txt`. The closed forms also hold for \(c=\frac14\), \(c=\frac15\) and \(\varepsilon=1\). The local form of Theorem A holds at every node of every window with at most 10 levels.

**Strictness.** In every case the ratio is strictly below \(4/(\frac{16}{3}(1-c)+24c^2)\le\frac{27}{34}\), and this holds for the whole family. Write \(A=\frac{16}{3}(1-c)\) and \(B=24c^2\). For \(k\le n-1\) we have \(2^{-k}\ge2^{1-n}\), so
\[
(1+2^{-k}\varepsilon)\Bigl[A(2^n+\varepsilon)+\frac{B\,2^n}{1+2^{1-n}\varepsilon}\Bigr]>(A+B)\,2^n>(A+B)(2^n-2^k).
\]
So \(\frac{27}{34}\) is approached but never attained, which is consistent with the closing sentence of the remark.

### Remark 2.3(iv) and the repaired gluing argument (Lemma 4.2): correct

**Remark 2.3(iv).** The increasing affine map \(\theta\) of \(J\in\mathcal D\) onto \(J'\in\mathcal D\) maps \(\mathcal D(J)\) onto \(\mathcal D(J')\). It preserves halves, averages and ratios of lengths. The normalized quantities depend only on these, so the claim holds in both readings.

**Lemma 4.2.** Translation is now used only with \(J=[j,j+1)\) and \(J'=[0,1)\), which gives the lower bounds. If \(\lvert J\rvert\le1\), then \(J\) lies in a single unit interval, which is either a block or background. If \(\lvert J\rvert\ge2\):

- Every unit interval has both averages equal to \(1\). So \(s_I=1\) when \(\lvert I\rvert\ge1\). When \(\lvert I\rvert\ge2\), both halves of \(I\) are unions of unit intervals, so \(\Delta_Iv=\Delta_Iw=0\).
- Hence \(F_J=\sum_UF_U\) with disjoint supports, and \(b_J=b_U=\lvert U\rvert=1\). So \(P_J/b_J\), \(P^*_J/a_J\), \(M_J/b_J\) and \(N_J/a_J\) are exact averages of their values at the unit intervals \(U\subseteq J\).
- The term of \(J\) itself vanishes, so the strict values at \(J\) are the same averages.
- Each value at a unit interval is either a value of a block in the \(\subseteq\) reading or \(0\). For \(s\) the value is \(1\), which is at most \(C_{1.1}(\beta)\).

This gives the upper bounds in both readings. The statement of the lemma is unchanged, so my first-round exact test of gluing (three blocks on \([1,4)\) inside \([0,8)\)) still applies.

### Other changed passages: no new errors

I classified every line of the diff. Most changes only replace the citation key NTV99 by NTV97 or change "realise" to "realize". No "realis" remains, the label `def:realize` resolves, and Table 1 changed only in spelling: left column 4/7/5, right column 9/7, in total 13 realized, 7 excluded and 12 undecided.

The substantive changes are all correct:

- **§1.1.** The locator sentence and the paragraph on the journal's five conditions (checked above).
- **Remark 2.3(ii).** The new reference to [NTV99, Section 2] (checked above).
- **Comparison remark.** The wording "heuristic computations".
- **Corollary 3.3.** The added sentence "We did not try to optimize this constant".
- **Proof of Corollary B.** The new citations.
- **Remark 5.3(i)–(iii).** In (ii), "such an example exists if and only if one of \(\{\mathrm{T1}\}\), \(\{\mathrm{T2}\}\), \(\{\mathrm{T1},\mathrm{T2}\}\) is a fail-set" follows from Corollary B. Such an example is a pair whose fail-set is nonempty and contained in \(\{\mathrm{T1},\mathrm{T2}\}\).
- **Remark 7.6(i).** Since \(1+\sqrt{2V}+4V<5+\sqrt2\) for \(V<1\), the strict reading of Proposition 7.5 fails for \(\varepsilon<1/(5+\sqrt2)\). The ratio is \(1/\varepsilon\), so no \(\psi\) that is bounded on \([0,1)\) works.
- **§1.3.** The sentences on [VV], [NV] and [CHMPW].
- **Part (iii) in Section 7.** The new citation order.
- **Bibliography.** The data of the new entries [NTV97], [NTV99], [NV] and [CHMPW] are correct. There are 14 items, and the label width is set by `CHMPW`.

### Build, metadata, writing rule

- **Build.** Three LaTeX passes in /tmp, each with exit code 0. The log has no warnings, no overfull or underfull boxes and no undefined references. The result has 15 pages, and its text is identical to the shipped `main.pdf`; the two files also have the same size, 418063 bytes.
- **Metadata.** Author is exactly "Curated by Paata Ivanisvili", and the title is the full title. Creator, Producer, Subject and Keywords are empty, and there is no embedded metadata stream. The author line appears on the title page and in the running heads.
- **Writing rule.** I searched `main.tex`, `REVISIONS.md`, `STATUS.md`, `code/*` and the PDF text. The only company or product names are in the prescribed acknowledgment line, which appears once, at the end. The other matches were a false positive ("mathematical" in `REVISIONS.md`) and the names of open-source tools in the code and in `STATUS.md`, as in the first round.

### Corrections to my first report

- **O2.** The value 0.792567 is for the window \([0,8)\), not \([0,64)\); the window \([0,64)\) gives 0.793924. The correction in `REVISIONS.md` is right.
- **O1.** My suggested sentence ("not bounded by any function of \(V\)") was too strong. Since \(V\to1\) as \(\varepsilon\to0\), a \(\psi\) that blows up at \(1\) is not excluded. The revised wording ("bounded on \([0,1)\)") is correct.
- **Missed claims.** I missed two false claims: the maps \(t\mapsto2^jt+k\) preserve \(\mathcal D\) (old Remark 2.3(iv)), and integer translations preserve \(\mathcal D\) (old proof of Lemma 4.2). No conclusion depended on them, and the revision repairs both.
- **Journal structure.** In R1, the journal's introduction and concluding remarks are numbered Section 0 and Section 5.

### Optional wording points (not required)

- **§1.1.** "Theorem, section, equation and page numbers of the work of Nazarov, Treil and Volberg refer to the arXiv preprint" literally conflicts with the explicit [NTV99, Section …] locators. Every locator carries its own key, so nothing is ambiguous. If desired, begin the sentence with "Unless~\cite{NTV99} is cited,".
- **Remark 2.3(iv), last sentence.** "integer translations preserve only the dyadic intervals of length at most 1" is literally false for even translations: translation by 2 maps \([0,2)\) onto \([2,4)\in\mathcal D\). Only the positive statement is used. Suggested wording: `but an integer translation need not map longer dyadic intervals into $\D$: translation by $1$ maps $[0,2)$ onto $[1,3)\notin\D$.`
- **Quotation.** The quotation joins two consecutive journal paragraphs. This is acceptable in a block quotation.
