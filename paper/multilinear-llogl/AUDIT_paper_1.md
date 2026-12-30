Curated by Paata Ivanisvili

# Paper audit 1: "An m-linear L log L theorem and sparse operators on a weighted space" (N028)

Started 29 December 2026, 22:07 PST. Text read: EX/integration/n028/paper/multilinear-llogl/main.tex, md5 facd9390dd9eb59922006f3e10b264f1.

**Verdict: ACCEPT WITH FIXES.** Finished 29 December 2026, 22:24 PST. Fatal 0, major 0, minor 2 (issues 1, 3), cosmetic 3 (issues 2, 4, 5). No proof has a gap; the proofs in Sections 2 to 4, which only the integrator had read, are correct. AUDIT_paper_2 was not opened.

| Statement | Verdict |
|---|---|
| Theorem 1 | VALID WITH FIX (issue 1: the case f = 0 almost everywhere); true without the support condition (O1) |
| Corollary 2 | VALID |
| Theorem 3(a), (b) | VALID |
| Theorem 4(a), (b), (c); Corollary 5 | VALID, given [MSR]; quotations compared |
| Lemmas 2.1, 2.2; Proposition 3.1 | VALID (issue 1 for the standing assumption of Section 2) |
| Lemma 4.1 | VALID (issue 2, cosmetic) |
| Proposition 5.1, Remark 5.2 | VALID |

## A. Line-by-line reading of Sections 2 to 4 (proofs that only the integrator had read)

"ok" means: derived again by me on paper, hypotheses checked at the place of use.

| Place | What I checked | Result |
|---|---|---|
| (2.1), (2.2) | derivatives; factor -1/(d-1), d = mn >= 2; u > 0 | ok |
| Lemma 2.1 | Lebesgue point of F at (x,...,x); difference of the kernels: |z| <= t: C|z|t^(-d-1); |z| > t: C t^2|z|^(-d-2); odd; integration over y_2,...,y_m gives C||f||^(m-1) Mf; maximal truncations L^(2m) x ... -> L^2 | ok |
| Lemma 2.2 | d rho^(-d-1) comes from m n terms; bracket rho^2-t^2-|sum|^2 = - sum over i != k; m(m-1) ordered pairs; s^((d+1)/2) = exponent (d+3)/2-1 | ok |
| Prop. 3.1, Step 1 | |y|^2+1 <= (2m+1) t^(-2)(|x-y|^2+s^2) for t <= s <= 1; both legs of the path; both cases; power t^(m+2) | ok |
| Step 2 | (int f_1)^m <= C u(0,1); kernel difference for max|y_i| >= 3; weak type with exponent 1/m; int ds/s | ok |
| Step 3 | div X = Re w (u_t+v_x)/|w|^2, because v_t = u_x; normal (sgn x,1)dx on the graph; |w| >= |zeta|, |w| >= eps Z; Vitali for s -> 0 | ok |
| Step 4 | order of the constants C_2, C_3, eps, c(m,delta); |J| = 2 | ok |
| Theorem 3(a) | delta = theta/2; (a^m+b)^(1/m) <= a+b^(1/m) | ok |
| Theorem 1 | parent argument 8^k; |E_J| >= 3/4|J|; k+1 = number of ancestors; exchange of sums; disjointness | ok. The assumption "f = 0 outside I" is not used, see list O |
| Corollary 2 | layer cake; here "f = 0 outside I" is used | ok |
| Lemma 4.1 (i)-(iv) | Hoelder with sum a_j < infinity; e = nk-1+k/m > 0 also for n = k = 1; coarea on cubes; order eta, then tau; 1/2-1/8-1/8 = 1/4 | ok; one index set imprecise (issue list) |
| Theorem 3(b) | l(E) l(J)^(-d-1) l(J)^(mn) = l(E)/l(J) | ok |

## B. Section 5 and the quoted results of the companion paper [MSR]

[MSR] = paper/sparse-information-loss-multilinear/main.tex, md5 a7fe03fe42e3dea4f53a186463b12eaf, opened and compared.

| Quoted as | In [MSR] | Result |
|---|---|---|
| Lemma 2.3: N >= c | ||R_1^(1)||_w >= c | agrees |
| Section 2.1: thin sets, |E_R| >= 1/2|R|, splitting | same definition, C(n,Lambda) thin sets, [LN, Lemma 6.6] | agrees |
| (5.2) = (5.6) + proof of Theorem 2(b) | (5.6): sum (2^a kappa_a)^(1/p) + sup sum D_a; for p < 2: sum D_a <= CN[w]^(1/(mp+p')) and <= CN^(1+1/(m-1+p')) | agrees; needs p < 2, which is assumed |
| (5.3) = Prop. 5.3 with (5.2) | 2^a kappa_a <= CN^p kappa_a^(p/2) for all p; second inequality for p < 2 | agrees |
| Theorem 2(c) | two kinds of examples, for every n >= 1, 2-Carleson; s = max(2,p') = p' for p < 2 | agrees |
| Corollary 4(b), 4(c) | exponents for p >= 2, attained; known range mp >= 2+p', m >= p' | agrees |
| Lemma 5.1: [w] <= CN^p | last statement of the lemma | agrees |
| Sections 8.1, 8.3, 8.4: the cubes Q_I | l_|I| <= l(Q_I) <= 3 l_|I|, lambda = 2^(-L) -> 0; both examples use the same families | agrees; 1/8-porous: 2*2^n < 8^n, ok |
| Section 9: the question on Mf | (9.2) there: cubes Q in R^n, 2Q on the right | agrees |

| Place | What I checked | Result |
|---|---|---|
| Prop. 5.1 | sigma^r w = sigma; Hoelder with r/m = p; N^(p/r) = N^(1/m); S_R in Q disjoint; L -> infinity | ok |
| Theorem 4(a), (b) | kappa_a^m <= CN; omega(m-1/p+1/2) = 1/p; both geometric sums; value 1+1/(2m) at 2^a = N^(p-(2-p)/(2m)); pairwise disjoint S_R in (b) | ok |
| Theorem 4(c), Corollary 5 | logarithms do not change the infimum; N_J -> infinity; Lambda < 2 | ok |
| line 158 | equivalences for the two maxima; limit 1/(2m-1); m = 1: 1/(3p-2) | ok |
| Remark 5.2 | S_i in E_R, disjoint; J_i may leave R (allowed in Theorem 3(b)); subfamilies: maximality of R' excludes cubes between R_1 and R | ok |

## C. Tests with own programs (evidence, not proof)

- Lemma 2.2: the identity with k_s, h_s holds to 6e-13 relative error for random point masses, (n,m) = (1,2), (1,3), (2,2), (3,2), (2,3); the sign is always <= 0.
- Theorem 1, n = 1, m = 2: closed formula for R f of step functions (compared with a quadrature: 1e-10); hill climbing with peaks down to width 2^(-12): largest quotient of the two sides 0.84, no growth with the number of scales. The same for f that does **not** vanish outside I: 1.17, no growth.
- Proposition 3.1, m = 2: adversarial search with masses on [-200,200]: smallest quantiles of (f^2+|R f|)/<f>_J^2: 0.46 (delta = 1/2), 0.14 (1/4), 0.04 (1/10); they stay positive.
- Lemma 4.1(ii), n = m = 2: up to 6 far masses, hill climbing: max over E' of |V_g|/U is at least 0.39.
- Exponents of Section 5, line 158 and e in Lemma 4.1(iii): exact rational check for m = 2,...,11, p = 1+k/200, n <= 5: no failure.
- Build: three runs of pdflatex, 8 pages, no warning, no undefined reference, no overfull box; same text as main.pdf.

## D. Introduction, literature, formal points, sheet

| Point | Result |
|---|---|
| Abstract, 1.1, 1.2, line 142, Corollary 5 | follow from the theorems and from [MSR, Theorem 2, Corollary 4] |
| 1.4 "Ideas" | correct |
| Stein 1969 (opened) | Theorems 1 and 2 as described. Theorem 3 is local, with a larger ball for the Riesz transforms |
| Jodeit, Kenig, Shaw 1983 (opened: introduction, Section 2) | same ball on both sides if f >= 0 on R^n. So line 161 is right, but it mixes the two results (issue 3) |
| [LN], Theorem 13.2, Lemma 6.6, Section 14 (opened) | agree; Theorem 13.2 has a condition on the modulus of continuity (issue 4) |
| [DW] (opened: its Section 6 and the remark on this paper) | lines 165 and 397 agree |
| Novelty | two web searches (29 December): no m-linear L log L theorem of this kind found. "We do not know a source" is justified |
| Not opened | Grafakos-Torres (both), Stein-Weiss, Fefferman-Stein, Mueller, Conde-Alonso-Rey; statements known to me, used correctly |
| First page, pdfauthor, acknowledgments, no e-mail, no other names | ok |
| Sheet N028 (md5 486f25c29db936432cde68585a00e935): Theorems 11(d) and 12, outline, credits, line on this paper | agree with the paper; Theorem 12 is the weaker form with 2I, and the sheet says so |

## E. Issues (line numbers of main.tex)

**1. (minor) Lines 84, 178, 315: "not identically zero".** A function that is 0 almost everywhere but not everywhere has <f>_I = 0, and (1.3) contains 0/0; also u > 0 in (2.2) fails.
Line 84: replace "that vanishes outside $I$ and is not identically zero" by "that vanishes outside $I$ and has $\int f\,dx>0$" (or by the text in O1).
Line 178: replace "with bounded support, and $f$ is not identically zero." by "with bounded support and $\int f\,dy>0$."
Line 315: replace "We may assume that $f$ is not identically zero." by "We may assume that $\int f\,dx>0$."

**2. (cosmetic) Line 293, index set.** sum a_j g_j^m is the integral of G times the sum of a_j over j >= 0 with 2^j > max|y_i|; for |y_i| < 1 this contains j = 0, which the printed set excludes. The comparison is true. Replace the end of the sentence by:
`is comparable to the sum of the $a_j$ over all $j\ge0$ with $2^j>\max_i|y_i|$.`

**3. (minor, credit) Line 161, first four sentences** (up to "Jodeit, Kenig and Shaw \cite{JKS}."). Replace by:
```
Let $f\ge0$ be an integrable periodic function of $n$ variables. If all Riesz transforms of $f$ are integrable, then $f\in L\log L$ \cite[Theorem~2]{Ste}; Stein notes that for $n=1$, the case of the Hilbert transform, this was known before. He also shows that $Mf$ is integrable over a ball that contains the support of $f$ if and only if $f\in L\log L$ \cite[Theorem~1]{Ste}. There are local versions. If $f\in L^1(\R^n)$ is nonnegative on a ball $B$, and if all Riesz transforms of $f$ are integrable over $B$, then $f\in L\log L$ on every ball whose closure lies in $B$ \cite[Theorem~3]{Ste}. If $f\ge0$ on $\R^n$, then even $f\in L\log L$ on $B$; this is due to Jodeit, Kenig and Shaw \cite{JKS}.
```

**4. (cosmetic) Line 114.** Not every kernel is regular enough for [LN, Theorem 13.2]. Replace the first sentence by:
`Every $m$-linear Calder\'on--Zygmund operator with a sufficiently regular kernel is dominated pointwise by a sum of $3^n$ operators of this kind \cite[Theorem~13.2]{LN}; see also \cite{CAR}.`

**5. (cosmetic) Line 324.** "Then $N<\infty$" has no reference. Write: `Then $N<\infty$ \cite[Section~1.2]{MSR}, and $N\ge c$ by \cite[Lemma~2.3]{MSR}.`

## F. Optional improvements (all texts of E and F were compiled together in a copy: 8 pages, no warning)

**O1 (recommended). The support condition in Theorem 1 is not needed.** The proof uses only averages over intervals in I and Theorem 3(a), where the support of f is arbitrary. With this Theorem 1 is, for m-linear operators on the line, the full analogue of the theorem of Jodeit, Kenig and Shaw (same interval on both sides, f >= 0 on the whole line). No word of the proof changes. Only Corollary 2 needs the condition (its proof integrates {f > s} over the whole line).
Line 84: `every bounded interval $I$ and every bounded function $f\ge0$ on $\R$ with bounded support and $\int_If\,dx>0$`
Line 91: replace "Under the same assumptions" by `If in addition $f$ vanishes outside $I$, then`
Line 65 (abstract): replace " if $f$ vanishes outside the interval $I$." by ` for every interval $I$ with $\int_If\,dx>0$.`

**O2.** Theorem 4(c), line 138: the proof gives more. `Let $n\ge1$, $\Lambda>1$ and $0<\vt\le\frac18$. Then neither $\gamma$ nor $\beta$ can be replaced by a smaller number in \textup{(b)}.`

**O3.** Section 6, item 1 (line 396), at the end: `Bourgain and Wolff \cite{BW} constructed for $n\ge2$ a harmonic function $h\not\equiv0$ in the half-space, of class $C^1$ up to the boundary, whose gradient vanishes on a boundary set of positive measure. So already for $m=1$ the sign of $f$ has to be used.` Reference: `\bibitem{BW} J.~Bourgain and T.~Wolff, \emph{A remark on gradients of harmonic functions in dimension $\ge3$}, Colloq.\ Math.\ \textbf{60/61} (1990), no.~1, 253--260.` (opened; the theorem is on its first page)

**O4.** Line 65: "can exceed the norms of all components" is clearer as "can exceed the largest norm of the components".

**O5.** Sheet, Theorem 12: the interval 2I and the support condition can be dropped as in O1.
