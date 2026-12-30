Curated by Paata Ivanisvili

# N129, paper `paper/turan-measurable-progressions`, draft of version 2.1, new Section 12: paper audit 2

**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 5, cosmetic 4). All theorems, propositions and lemmas of Section 12 are true as printed, and their proofs are complete.
Read: `EX/n129_paper_S12_audit_version/main.tex`, md5 c628ab76a238a2b7eb4cad11c8be0505. Started: Wednesday 30 December 2026, 12:06 PT; finished 12:23 PT. I have not opened `n129_AUDIT_paper_S12_1.md`. The sources C4 and C5 were read after my own derivation (`constructor_C4.md`, Section 1; `constructor_C5.md`, Sections 1 and 2; both `AUDIT.md`; parts of `audit_hostile_C4.md`).

## 1. Statements
| Statement | Result |
|---|---|
| Theorem 12.1 | VALID, also for D_i = 2pi/abs(I) and for unions with different periods |
| Proposition 12.2 | VALID, with multiplicities |
| Lemma 12.3, (12.1) | VALID |
| Theorem 12.4, (12.2), (12.3), Steps 1-3 | VALID, all n >= 1, closed strips, complex coefficients, multiplicities |
| Proposition 12.5 | VALID |
| Remark 12.6 | VALID WITH FIX (issues 2, 5) |
| Text after Theorem 12.1, Prop. 12.2, Theorem 12.4 | VALID WITH FIX (issues 6, 3, 4) |
| Abstract, new sentence; Section 1.2, last paragraph | VALID WITH FIX (issues 1, 7) |

**The points of STATUS.md.** 1: (12.1), Sturm for kappa < D/2, an intermediate function 0: correct. 2: unions as lists satisfy the hypothesis of [L3, Theorem 1.7] (published version: with eta > 0, exactly as quoted; repetitions allowed; n >= 2); the limit is correct. 3: common zeros, n = 2, all zeros on the two lines, main term in Step 3(c): correct. 4: signs correct. 5: rational eps/D correct; the sentences on lists that are not symmetric need issue 5. 6: see Section 5.

## 2. Issues (old text, new text)
Fatal 0, major 0, minor 5 (1-5), cosmetic 4 (6-9). No theorem, proof or constant has to be changed. All replacements were applied together to a copy: every old text occurs exactly once; 23 pages, no warnings, no overfull boxes, all 97 labels keep their numbers. Machine-readable list: `n129_AUDIT_paper_S12_2_code/fixes.py`.

**1a. (minor) abstract, line 35.** Theorem 12.1 needs that the cluster lies in an open interval of length D and that the translates are consecutive. For longer clusters Prop. 12.2 is false (K = {-0.6D, 0.6D}, N = 1: zeros at the distance 0.83 * 2pi/D; also F8 of the hostile audit of C4), so nothing is proved there.

Old:
```latex
The constant $4$ is also sufficient for translates of a symmetric cluster of frequencies with a period of at most $2\pi/|I|$.
```
New:
```latex
The constant $4$ is also sufficient if the frequencies are the consecutive translates of a symmetric cluster with a period $D\le2\pi/|I|$, and if the cluster is shorter than $D$.
```

**1b. (minor) Section 1.2, last paragraph, line 120.** The same condition is missing.

Old:
```latex
we consider lists that consist of translates of one symmetric cluster of frequencies by the multiples of $D\le2\pi/|I|$, for example the pairs $Dj,\,Dj+\epsilon$.
```
New:
```latex
we consider lists that consist of consecutive translates of one symmetric cluster of frequencies. The cluster lies in an open interval of length $D\le2\pi/|I|$, and it is translated by multiples of $D$. An example are the pairs $Dj,\,Dj+\epsilon$, $0\le j<N$.
```

**2. (minor) Remark 12.6, first sentence, line 933.** As a general statement this is not right: for large D|I| and n the answer is known. The final companion paper `turan-constant-four-sets`, Theorem 1.3, gives every constant A > 2 if every interval of length Kn/|I| contains at most theta n elements. For pairs such an interval contains at most 2Kn/(D|I|)+2 elements, which is at most theta n for n >= 4/theta, D|I| >= 4K/theta. So only a bounded range of D|I| (and small n) is open.

Old:
```latex
For pairs and $D|I|>2\pi$ we do not know whether the constant $4$ is sufficient for all sets.
```
New:
```latex
For pairs and $D|I|>2\pi$ we do not know in general whether the constant $4$ is sufficient for all sets. It is sufficient if $n$ and $D|I|$ are larger than an absolute constant. This follows from \cite[Theorem~1.3]{L5}, a theorem on lists without concentration, because an interval of length $\ell$ contains at most $\frac{2\ell}D+2$ elements of the list.
```

**3. (minor) after Proposition 12.2, line 817.** The sentence is not true. Voorhoeve's Corollary 3 depends on the largest gap h only: at most n-1 zeros in intervals (even strips) of length pi/h. The companion paper `turan-measurable-gaps`, Section 1, quotes it. For pairs pi/h lies between pi/D and 2pi/D, so it is not 'much smaller'; for K = {-D/3,0,D/3} it is 3pi/D, more than Prop. 12.2 gives. Prop. 12.2 is new for lists with a gap longer than D/2. 'Best possible' is clear only for one list.

Old:
```latex
For $K_i=\{0\}$ and $N_i\ge2$ the number $2\pi/D_i$ is best possible. The known general bounds for the length of such intervals depend only on the largest modulus of the frequencies, see Troch \cite{Tr}; for large $N_i$ they are much smaller than $2\pi/D_i$.
```
New:
```latex
For one list with $K=\{0\}$ and $N\ge2$ the number $2\pi/D$ is best possible, as the function $\sin^{N-1}\frac{Dx}2$ shows. Two general bounds for the length of such intervals are known. One of them depends only on the largest modulus of the frequencies, see Troch \cite{Tr}; for large $N_i$ it is much smaller than $2\pi/D_i$. The other one is $\pi/h$ if the frequencies are different and all gaps are at most $h$; this is a theorem of Voorhoeve \cite[Corollary~3]{Vo}, also for complex coefficients. For pairs with $N\ge2$ and $\epsilon\ne\frac D2$ we have $h>\frac D2$, and Proposition~\ref{prop:chebyshev} gives more. For clusters with small gaps $\pi/h$ can be larger than $2\pi/D$.
```

**4. (minor) after Theorem 12.4, line 863.** No source is named, and the quoted bound (Langer) is not the best known one: Voorhoeve's Corollary 2 gives (n-1)(1-theta) + spread/D, for eps = D/2 exactly n-1. For real coefficients and the open strip the theorem is classical (zeros of A+Bf, f a Markov function, A, B real). The record of C4 says so ('Credits'), the paper does not.

Old:
```latex
The bound for general lists is the number $n-1$ plus the quotient of the spread and $D$, so about $\frac32(n-1)$.
```
New:
```latex
For general lists the best bound that we know is due to Voorhoeve \cite[Corollary~2]{Vo}; here it is about $(\frac32-\theta)(n-1)$ with $\theta=\min\{\frac\epsilon D,1-\frac\epsilon D\}$. In the open strip $p$ is, up to a factor without zeros, of the form $A(u)+u^\sigma B(u)$ with $u=-e^{iD(x-\alpha)}$, $\sigma\in\{\frac\epsilon D,1-\frac\epsilon D\}$, polynomials $A$, $B$ and the principal branch of the power. If $A$ and $B$ are real, then the bound $n-1$ is classical. Its proof is the argument with residues in Step~2 below; compare \cite[Theorem~2.1]{LL} for Markov functions in place of the power. We did not find the case of complex coefficients in the literature.
```

**5. (minor) Remark 12.6, line 933.** The source (Theorem 1.1 of C5) has two assumptions, and the result has a factor n. The printed sentence has only one assumption and no factor.

Old:
```latex
For other lists it would be sufficient that the argument of a certain quotient has a modulus of at most $\frac\pi2$. We know this only for lists of small spread,
```
New:
```latex
For other lists the gaps can be closed in the same way, and one obtains \eqref{eq:nazarov} with $A=4$ and an additional factor $n$, if no $p\not\equiv0$ in $H_\Lambda$ has $n$ zeros in an interval that is a little longer than $I$, and if the argument of a certain quotient has a modulus of at most $\frac\pi2$. We know the second condition only for lists of small spread,
```

**6. (cosmetic) after Theorem 12.1, line 811.** [L3, Theorem 1.7] has steps smaller than 2pi/|I|; and it contains also the lists with gaps smaller than pi/|I|.

Old:
```latex
For $K_i=\{0\}$ the theorem is contained in \cite[Theorem~1.7]{L3}. That theorem says more:
```
New:
```latex
For $K_i=\{0\}$ and $D_i<2\pi/|I|$ the theorem is contained in \cite[Theorem~1.7]{L3}, and also if the elements of $\Lambda$ are different and all gaps are smaller than $\pi/|I|$. That theorem says more:
```

**7. (cosmetic) abstract, line 35.** The sentences before say that the proofs of the inequalities with the constant 4 use the concavity of the sine, Chebyshev's theorem and the arcsine law. This is not so for the clusters.

Old:
```latex
For progressions with missing terms we estimate the mean cost of the removal of one term. The exact constants
```
New:
```latex
For progressions with missing terms we estimate the mean cost of the removal of one term. For clusters we count real zeros and use a theorem of a companion paper. The exact constants
```

**8. (cosmetic) Step 3(c) of the proof of Theorem 12.4, line 897.** 'In this order' can be read in two ways.

Old:
```latex
The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order.
```
New:
```latex
The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order, so that $\Lambda_h$ contains the smallest frequencies.
```

**9. (cosmetic) proof of Proposition 12.5, first sentence, line 911.** The case of equal y_l is not excluded in the proposition.

Old:
```latex
We may assume that $D=1$, $\Lambda=\Lambda_n(\epsilon)$, $n\ge2$, and that the numbers
```
New:
```latex
If two of the $y_l$ are equal, then the right side is $0$. So we may assume that $D=1$, $\Lambda=\Lambda_n(\epsilon)$, $n\ge2$, and that the numbers
```

**ref-a. (minor) bibliography (for issue 2), line 977.** New reference for issue 2.

Old:
```latex
\bibitem[LA]{LA}
```
New:
```latex
\bibitem[L5]{L5}
Curated by Paata Ivanisvili, \emph{Tur\'an's lemma for measurable sets: dense sets and widely spread frequencies}, companion preprint, version~1.1, 2026.

\bibitem[LA]{LA}
```

**ref-b. (minor) bibliography (for issue 4), line 983.** New reference for issue 4 (Theorem 2.1 and the volume number checked).

Old:
```latex
\bibitem[Na1]{N1}
```
New:
```latex
\bibitem[LL]{LL}
G.~L\'opez Lagomasino, \emph{An introduction to multiple orthogonal polynomials and Hermite--Pad\'e approximation}, in: Orthogonal Polynomials: Current Trends and Applications, SEMA SIMAI Springer Ser., vol.~22, Springer, Cham, 2021, pp.~237--271; arXiv:1910.08548.

\bibitem[Na1]{N1}
```

**ref-c. (minor) bibliography (for issues 3, 4), line 1002.** New reference for issues 3 and 4 (same entry as in `turan-measurable-gaps`).

Old:
```latex
P.~Tur\'an, \emph{Eine neue Methode in der Analysis und deren Anwendungen}, Akad\'emiai Kiad\'o, Budapest, 1953.
```
New:
```latex
P.~Tur\'an, \emph{Eine neue Methode in der Analysis und deren Anwendungen}, Akad\'emiai Kiad\'o, Budapest, 1953.

\bibitem[Vo]{Vo}
M.~Voorhoeve, \emph{A generalization of Descartes' rule}, J. London Math. Soc. (2) \textbf{20} (1979), no.~3, 446--456. We use the numbering of the preprint ZW 115/78, Mathematisch Centrum, Amsterdam, 1978.
```

### Optional
O1. After Theorem 12.1: "By \cite[Theorem~1.7]{L3} the factor $(\frac{49}{60})^{1/2}(4|I|/|E|)^{n-1}$ can be replaced by the smaller number $c_n(|I|/|E|)$ defined there." (For D_i = 2pi/|I| by the same limit, since c_n is continuous.)
O2. After Prop. 12.2, if AT systems are mentioned: for pairs the proposition says that the weights cos(kappa x), cos(kappa x+phi) form an AT system on the unit circle without one point; compare R. Kozhan and M. Vaktnäs, arXiv:2410.12094 and arXiv:2410.20813.

## 3. Own derivations
Derived from the printed text alone, before I opened the sources.

* **Lemma 12.3.** t_x = (1+t^2)/2, t_xx = t t_x, c^2 = 1/(1+t^2), so 4c^2 t_x = 2, 4c^2 t_x^2 = 1+t^2: the formula for A_M is right, also the coefficient r(r+1)-M(M-1). Leading coefficients in the case kappa = 0 and in (12.1): c^(-(N+1)+2N-(N-1)) = 1. Kernels: c^(N-1)Y_N has the dimension 2N because 0 < kappa < 1/2. Sturm: psi <= kappa^2 < 1/4 on (-pi,pi), cos(x/2) has no zero there, so a solution has at most one zero in J; g_0 with g_0 = 0 at the left end of J' has no zero in J'; (g_0^2 v')'/g_0 = g''+psi g. Count: 2N if Lf is not 0; 2(N-1)+1 if Lf = 0. Correct, also with infinitely many zeros and if an intermediate function is 0.
* **Prop. 12.2.** Correct; real operators, because each list is symmetric.
* **Theorem 12.1.** Correct for D_i < 2pi/|I|; the limit I' -> I is correct (|E n I'| -> |E|, sup over I' -> sup over I).
* **Theorem 12.4.** (12.3): both sides of the cut give 2i sin(pi eps), q(-t) = (-1)^n prod(t+r_i)^(n_i): correct. Step 2: pair x_0, x_0+2pi: P(r) = Q(r) = 0, n = 2 impossible, n = 3 gives Q = 0 and p_1 constant, n >= 3 by (A_(n-2)): correct. No pair: residues, b_0, b_1 real, tau not real, 2N_2-2 <= n-2: correct with multiplicities. Step 3(a), (b): correct; (b) needs only one point in the interior, and this is Step 2. Step 3(c): exchange of lambda < lambda' between two groups changes the exponent by (y_g'-y_g)(lambda'-lambda): the bound min(eps,1-eps) min(y_(g+1)-y_g) is right; the block determinants are bounded from below by (A_m), m < n, for eps_k in a compact part of (0,1).
* **Prop. 12.5.** Block form (0|M), antitriangular part with determinant +-1, (-1)^n M(1) > 0 by (12.3), real mu_k; Laplace: (-1)^(sum of the column numbers) = (-1)^(rho-v), so F(sigma) = +-sum R_v(-sigma)^v with all minors positive; mu in (0,1) gives a negative zero; |1+(sigma-1)mu|^2 = 1-2mu(1-mu)(1-Re sigma). Correct. n = 1 and equal y_l are trivial.

## 4. Own tests
Programs: `n129_AUDIT_paper_S12_2_code/`. Evidence, no part of a proof.

1. **Prop. 12.2** (`crit.py`, 120 digits). For an operator with constant coefficients the first conjugate point eta is the first zero of one of the two-point determinants W_k (zeros of order k and n-k at the end points). I computed eta for 10 clusters K with up to 5 points and N <= 5, and for 7 unions with different periods. Always eta >= 2pi/max D_i; equality for K = {0}, N >= 2; for pairs eta D/(2pi) decreases with N (K = {-.49,.49}: 1.0204, 1.0102, 1.0068, 1.0051, 1.0041). *Control:* for clusters longer than the period eta is smaller than 2pi/D (K = {-.6,.6}: 0.833 for N = 1, 0.917 for N = 2). So the condition K in (-D/2,D/2) is necessary for the proposition (see issue 1). (My first version of the program missed zeros of even order, for example K = {0}, N = 3; corrected.)
2. **Theorem 12.4** (`strip.py`, 60 digits). For eps = a/b the function is a polynomial in e^{ix/b}. n-1 zeros were prescribed in the closed strip (inside, on the two lines, double zeros), n = 2,...,8, nine values of eps, both types of lists: 2268 cases. All other zeros were computed: none of them lies in the strip; the smallest distance is 0.57 (eps = 1/12).
3. **Prop. 12.5** (`twolines.py`, 100 digits). 6000 random cases, n = 2,...,8, both types of lists: smallest quotient of the two sides 1.0 (all points on one line); hill climbing with points on both lines: 1.00000000003. *Control:* for frequencies that are not consecutive the quotient can be 0.15.
4. **Theorem 12.1** (`lp.py`, linear programming, |I| = 1). Six lists (pairs with D|I| = 2pi, three points with D|I| = 5, a union of pairs and a progression), n = 4,...,8, |E| = 0.35, 0.6, 0.85, 60 random unions of 2 or 3 intervals each. For the right end point of I no union is worse than the best interval of the same measure (largest quotient 0.9986), and sup_I / (c_n(|I|/|E|) sup_E) <= 0.27. *Control:* one progression with D|I| = 2.8 pi and two intervals at the distance of one period: 10.8 times worse than one interval.
5. **New text of issue 4** (`vor.py`). Voorhoeve's bound for n <= 59, 39 values of eps, both types of lists: between n-1 and (3/2-theta)(n-1)+0.48. Classical case: 3000 random real A, B, exponents a/b: at most n-1 zeros in the slit plane, and n-1 occurs for n = 2, 3, 4, 5, 7.

## 5. Earlier literature
Opened: Voorhoeve, preprint ZW 115/78 (ir.cwi.nl/pub/6828) of J. London Math. Soc. (2) 20 (1979), 446-456; Troch 1981 (abstract only); Aldaz, Kounchev, Render, arXiv:0805.1618; Beccari, Casciola, Mazure, arXiv:1904.09253; Carnicer, Mainar, Peña 2022 (doi 10.1007/s13398-022-01365-8); López Lagomasino, arXiv:1910.08548, Section 2; Peyerimhoff, Michigan Math. J. 13 (1966), 193-214 (Theorem 1).

* **Critical lengths.** The general lower bound pi/max|lambda| is in Troch and again in Aldaz, Kounchev, Render (Theorem 9) and Beccari, Casciola, Mazure (Prop. 4.2). For four frequencies +-a, +-b the critical length is known explicitly (Carnicer, Mainar, Peña; quoted in arXiv:1904.09253, 4.3.2); it agrees with my program for K = {-.1,.1}, {-.4,.4}, {-.49,.49}, N = 2. For three pairs only pictures are known there. **Nothing like Prop. 12.2 found.**
* **But the sentence of the paper "The known general bounds ... depend only on the largest modulus of the frequencies" is not true.** Voorhoeve, Corollary 3: if (s-r)(alpha_(k+1)-alpha_k) < pi for all k, then a sum of m terms has at most m-1 zeros in the closed strip r <= Im z <= s, for complex coefficients. So the length pi/h is known, h = largest gap. For pairs with eps not D/2 this is between pi/D and 2pi/D. For clusters with small gaps it is even longer than 2pi/D (K = {-D/3,0,D/3}: 3pi/D). See issue 3.
* **Theorem 12.4.** For real coefficients (after a normalization) and the open strip it is the classical zero count for A+Bf with a Markov function f and real polynomials A, B: at most deg A+deg B+1 zeros outside of the support (López Lagomasino, Theorem 2.1, case m = 1; for constant B Peyerimhoff 1966, Theorem 1). The proof is the residue argument of Step 2. For complex coefficients and closed strips I found nothing. See issue 4.
* **Prop. 12.5:** nothing found.
* **AT systems on the unit circle** (Kozhan, Vaktnäs, arXiv:2410.12094, 2410.20813; Milovanović, Stanić and others): for pairs Prop. 12.2 is a statement of this type. The systems proved there are Nikishin systems, generated by measures on disjoint arcs. The quotient tan(kappa x) is not of this form: as a function of z = e^{ix} it has a cut from 0 to -1 inside the disc. So the proposition is not contained in these papers.
The search was short: eight web searches and the sources named above.

## 6. Quotations; difference to version 2; formal points
* [L3, Theorem 1.7] (main.tex md5 a108fd3e781dadeb0cb946e9c8f4d438 on the branch, version 1.1): as quoted; (49/60)^{1/2} is (1.6) there. [L4, Theorem 1.1] (b) is the case of small spread: as quoted. Theorem 11.1 with step D/b: as used. C5, Theorem 1.1: see issue 5. [Tr]: only the abstract was available ("depend only on the maximum eigenfrequency"); data right (Crossref).
* Difference to version 2 (md5 8691485ddfa16a0c65cb1ab2c782a51c, still the version on the branch): line 35 (abstract), lines 119-120 (Section 1.2), a label in line 754, lines 793-934 (Section 12), lines 998-1000 ([Tr]). Nothing else. Section 9 ("What remains open") does not contradict Section 12.
* Own build: 23 pages, no warnings. Author line, pdfauthor and the sentence on the proofs as required; no other product names, no e-mail addresses. `code_section12/check12.py` runs.
* The sheet N129, item (j) and the text on complex zeros, has the right hypotheses (cluster in the open interval of length D). It needs no change for Section 12.

## 7. Not checked
* The proofs of [L3, Theorem 1.7], [L4, Theorem 1.1], Theorem 1.3 of `turan-constant-four-sets` and Theorem 1.1 of C5 were not derived again here; only the statements were compared. (The first one I derived in my audit of that paper this morning.)
* Not opened: Troch 1981 (full text), Langer 1931, the journal version of Voorhoeve, Karlin-Studden. The sections of the paper before Section 12 were not audited again.
