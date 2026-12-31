Curated by Paata Ivanisvili

# Audit 1 of "Sampling formulas with a continuous part, and explicit Remez inequalities in L^2"

Version audited in Sections 1 to 6: 0.3, main.tex with md5 4cb0e9c5f09a51baeb55b7e2658ef9be. Section 7 is about the next version, Section 8 about version 1.0.

## 1. Verdict on version 0.3

**FINAL**, 31 December 2026, 04:35 PT. (Verdict on version 1.0, Section 8: ACCEPT after the change of one sentence, R1.)

**ACCEPT WITH FIXES.** Fatal points: 0. Major points: 0. Minor points: 7. Cosmetic points: 10.

I derived all statements and proofs again, line by line. All theorems, corollaries and formulas are correct. Two statements are wrong only in degenerate cases (points 1 and 2). The other minor points are inexact sentences about the literature and missing credits. The numerical tests with my own programs agree with all printed formulas and numbers. I found no counterexample to the question in Section 6 (c).

## 2. Points, in the order of importance

Every old text occurs exactly once in main.tex.

### Minor points

**1. Proposition 2.2, inequality (2.3), is false as printed if E is a null set and kappa > 1.** Then "M >= kappa almost everywhere on E" is true for every kappa, and (2.3) says that the integral of |F|^2 is at most (1+1/kappa)/2 < 1 times itself. If |E| > 0, then kappa < 1 follows. It is enough to assume kappa <= 1.

Old:
```latex
In particular, if $M\ge\kappa>0$ almost everywhere on $E$, then
```
New:
```latex
In particular, if $0<\kappa\le1$ and $M\ge\kappa$ almost everywhere on $E$, then
```

**2. Section 4: the case that E is the circle without one point must be excluded.** For N=1 the words "open arcs with disjoint closures" allow the arc whose closure is the whole circle. Then alpha_1=beta_1, q=-1 is constant, the complement of the closure of E is empty, and Theorem 4.2 is wrong: there are 0 and not n-1 points. (For N >= 2 this cannot happen.)

Old:
```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures. Let the $j$-th arc begin
```
New:
```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures, and let $\abs E<1$. Let the $j$-th arc begin
```
Old:
```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures, let $z_1,\dots,z_n\in\D$, and let
```
New:
```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures, let $\abs E<1$ and $z_1,\dots,z_n\in\D$, and let
```

**3. Section 1.3 (v): the description of all isometric measures is not exact.** (a) On the line the correspondence holds only for those M for which Re (1+M)/(1-M) has no term c Im z with c > 0. For c > 0 the embedding is not isometric; this is the main point of Baranov's paper (his Theorem 1 has the additional term with the limit of |yF(iy)|^2). (b) Clark's theorem is about constant M_1 of modulus 1. The singular isometric measures correspond to all inner functions M_1, so "for singular measures Clark" is not exact.

Old:
```latex
for singular measures Clark \cite{Cl}). They correspond to the analytic functions $M=\Theta M_1$ with $\abs{M_1}\le1$, where $\Theta$ is the inner function of the space.
```
New:
```latex
the case of a constant $M_1$ below with $\abs{M_1}=1$ is due to Clark \cite{Cl}). They correspond to the analytic functions $M=\Theta M_1$ with $\abs{M_1}\le1$, where $\Theta$ is the inner function of the space; on the line one has to assume in addition that the harmonic function $\re\frac{1+M}{1-M}$ has no term $c\im z$ with $c>0$.
```

**4. Corollary 1.6 (ii), last statement: a better bound is classical.** Let u_E be the function of Section 6 (a). The function log|F| - pi b u_E is subharmonic in the domain, bounded from above, and at most log sup|F| over R\E on the boundary. So the maximum principle gives |F(x)| <= exp(pi b u_E(x)) sup|F| over R\E. For one interval this is the statement of the corollary; for N >= 2 intervals it is better, because u_E < v. The reader should be told this. (The function log|F| - pi b u_E is bounded from above only if the interval of the spectrum has the centre 0; the final form of the text is R1 in Section 8.)

Old:
```latex
For one interval $u_E=v$. The number
```
New:
```latex
For one interval $u_E=v$. The maximum principle for the subharmonic function $\log\abs F-\pi b\,u_E$ gives $\abs{F(x)}\le e^{\pi b\,u_E(x)}\norm F_{L^\infty(\R\setminus E)}$, if $F$ has its spectrum in an interval of length $b$; this is classical, and it is better than the last statement of Corollary~\ref{c:even}. The number
```

**5. Theorem 1.5: a credit is missing.** The extremal polynomials U_{n-1}(cos(theta/2)/cos(alpha/2)) are known in signal processing. They are the frequency responses of the window of Saramaki (1989), which was introduced for the same purpose as Kaiser's window: it is a simple substitute for the first discrete prolate function. Indeed his formula 1 + 2 sum_{k<=M} T_k(g cos t + g - 1) is U_{2M}(sqrt(g) cos(t/2)), and g = 1/cos^2(alpha/2), n = 2M+1. This is the exact analogue of the remark on Kaiser's window after Corollary 1.2.

Old:
```latex
and only for them; here $U_{n-1}$ is the Chebyshev polynomial of the second kind.
```
New:
```latex
and only for them; here $U_{n-1}$ is the Chebyshev polynomial of the second kind. For odd $n$ this is the frequency response of the window of Saram\"aki \cite{Sar}, which is the analogue of Kaiser's window for finite sequences.
```
Old:
```latex
\bibitem{Sle} D.~Slepian, \emph{Some asymptotic expansions
```
New:
```latex
\bibitem{Sar} T.~Saram\"aki, \emph{A class of window functions with nearly minimum sidelobe energy for designing FIR filters}, in: Proc.\ 1989 IEEE Int.\ Symp.\ on Circuits and Systems, Portland, OR, 1989, pp.~359--362, doi:10.1109/ISCAS.1989.100365.
\bibitem{Sle} D.~Slepian, \emph{Some asymptotic expansions
```

**6. Section 6 (c): the implication for the inequality of Amrein, Berthier and Nazarov rests only on an unpublished source.** The reader cannot check it. I found a proof of four lines, so it can be given in the text. (Let Sigma be a finite union of N intervals and T > 0. For almost every xi the function sum_j F(x+jT) e^{-2 pi i j xi} is, up to a factor of modulus 1, a trigonometric polynomial of period T with at most T|Sigma|+N terms. The image of E on the circle of length T has the normalized measure at most |E|/T. The product of these two numbers tends to |E||Sigma|. For general Sigma one uses that the norm of P_E(P_Sigma-P_Sigma') is at most the Hilbert-Schmidt norm, the square root of |E| times the measure of the symmetric difference.)

Old:
```latex
is $\pi$ for all pairs of sets of finite measure \cite[Section~3.6]{PS}.
```
New:
```latex
is $\pi$ for all pairs of sets of finite measure \cite[Section~3.6]{PS}. (If $\hat F=0$ outside a finite union $\Sigma$ of intervals, one uses it for the functions $\sum_jF(x+jT)e^{-2\pi ij\xi}$. Up to a factor of modulus $1$ they are trigonometric polynomials of period $T$ with $T\abs\Sigma+O(1)$ terms, and the image of $E$ on the circle of length $T$ has the normalized measure at most $\abs E/T$. One integrates over $\xi\in[0,1)$ and lets $T\to\infty$. A general set $\Sigma$ is approximated by finite unions of intervals.)
```

**7. The remark on Logan after Corollary 1.2.** The extremal property of this function was proved by Logan in a conference paper of 1971 (Optimal truncation of the Hilbert transform kernel for bounded high-pass functions, Proc. Fifth Annual Princeton Conference on Information Sciences and Systems, 1971, 10-12). The paper [Log] of 1988 quotes this and uses it. I know this from a secondary source and from the list of references of [Log]; I have not seen the two papers.

Old:
```latex
(The same function is extremal in a problem of Logan \cite{Log} on norms in $L^1$.)
```
New:
```latex
(The same function is extremal in a problem of Logan on norms in $L^1$; see \cite{Log} and his paper of 1971 that is quoted there.)
```

### Cosmetic points

**8. Proof of Corollary 1.2, last line: the sign.** S is even, so xS(x) is odd, and xS(x) = +sin(pi b x) + O(1/|x|) at both ends. With "plus-minus" on both sides the formula is wrong for x tending to minus infinity, if the signs are read together.

Old:
```latex
Since $xS(x)=\pm\sin(\pi bx)+O(\frac1{\abs x})$ for $x\to\pm\infty$ is not in $L^2(\R)$
```
New:
```latex
Since $xS(x)=\sin(\pi bx)+O(\frac1{\abs x})$ for $\abs x\to\infty$ is not in $L^2(\R)$
```

**9. Abstract: E empty.** Theorem 1.1 needs N >= 1; for the empty set q=1 and phi is not defined.

Old:
```latex
For $E=\emptyset$ this is the classical sampling formula.
```
New:
```latex
If $E$ shrinks to a point, this becomes the classical sampling formula.
```

**10. Abstract: "prescribed poles on the unit circle" can be misunderstood.** The poles are outside the closed disc.

Old:
```latex
We also prove such formulas for polynomials and for rational functions with prescribed poles on the unit circle $\T$.
```
New:
```latex
On the unit circle $\T$ we prove such formulas for polynomials and for rational functions with prescribed poles.
```

**11. Theorem 1.1: the points of Lambda accumulate.** For N >= 2 the set Lambda has N-1 accumulation points outside the closure of E. "Discrete set" in the abstract is correct only in the sense that every point is isolated. A reader should see this next to the theorem.

Old:
```latex
So in \eqref{one} one point of the lattice $\frac1b\Z$ is replaced by the interval $(-a,a)$, and the other points move outwards.
```
New:
```latex
So in \eqref{one} one point of the lattice $\frac1b\Z$ is replaced by the interval $(-a,a)$, and the other points move outwards. For $N\ge2$ the points of $\Lambda$ accumulate at the $N-1$ points with $q=1$, from both sides, and the weights $1/(b\,\varphi')$ tend to $0$ there.
```

**12. Order of the intervals.** The proof of Corollary 1.2 uses that a_2 is the next end point after b_1.

Old:
```latex
$N\ge1$, be a union of intervals with disjoint closures, and let
```
New:
```latex
$N\ge1$, where $a_1<b_1<a_2<b_2<\dots<a_N<b_N$, and let
```

**13. Proof of Proposition 2.3: bounded masses.** Convergence on a dense set of functions gives weak convergence only if the total masses are bounded. This is true, but it should be said. The text also uses |M| < 1 in the domain, which is the only reason for "Theta not constant" in Lemma 2.1.

Old:
```latex
So $\mu_r\to\mu$ weakly on $\T$, respectively
```
New:
```latex
The total masses are bounded, because they are values of the Poisson integrals (at the point $0$, respectively, up to the factor $\pi$, at the point $i$). So $\mu_r\to\mu$ weakly on $\T$, respectively
```
Old:
```latex
Let $\mu$ be the measure that belongs to $\re\frac{1+M}{1-M}$.
```
New:
```latex
Since $\Theta$ is not constant, we have $\abs M\le\abs\Theta<1$ in $\Omega$. Let $\mu$ be the measure that belongs to $\re\frac{1+M}{1-M}$.
```

**14. Kaiser's window.** The window is the function I_0(...) of xi; the function (1.6) is its Fourier transform.

Old:
```latex
This is the window of Kaiser \cite{Kai}, which is used
```
New:
```latex
So it is the Fourier transform of the window of Kaiser \cite{Kai}, which is used
```

**15. Section 6 (c), numerical part: the maximum is not unique.** If the frequencies are multiplied by d and A is replaced by its inverse image under w -> w^d, then the constant does not change. So arithmetic progressions with d components of the complement of A give the same maximum, and a search can also end there.

Old:
```latex
In all cases with $n\ge2$ the search ended at $n$ consecutive integers and an arc, and the answer to the question was yes.
```
New:
```latex
In all cases with $n\ge2$ the largest constant was the one for $n$ consecutive integers and an arc (the map $w\mapsto w^d$ gives further examples with the same constant), and the answer to the question was yes.
```

**16. Section 6 (c): the case n=1.** The text says "for n <= 2" and then treats only n=2.

Old:
```latex
For $n\le2$ the answer is yes. Indeed, for $n=2$
```
New:
```latex
For $n\le2$ the answer is yes. For $n=1$ the function $\abs p$ is constant, and this is \eqref{circle}. For $n=2$
```

**17. The bibliography item [BL].** The web page is not stable: with a direct request I got only a general page, the text of the abstract came from a search index. Give the content in the paper, so that it is not lost: the second bound of the abstract is 1-lambda_0(c) > (1+(2/pi) int_0^1 e^{-2cx}(1-x^2)^{-1/2} dx)/(1+I_0(2c)).

Old:
```latex
together with a better bound, in which $1-\lambda_0(c)$ has the right order $\sqrt c\,e^{-2c}$.
```
New:
```latex
together with a better bound, in which $1-\lambda_0(c)$ has the right order $\sqrt c\,e^{-2c}$, namely $1-\lambda_0(c)>\bigl(1+\frac2\pi\int_0^1\frac{e^{-2cx}}{\sqrt{1-x^2}}\,dx\bigr)/(1+I_0(2c))$.
```

## 3. Table of the statements

| statement | how checked | result |
|---|---|---|
| (1.1), (1.2), signs and monotonicity of q and phi, solutions of q=1 | new derivation | correct |
| Theorem 1.1, (1.3) | new derivation; numerically for 1, 2 and 3 intervals (7 cases) | correct, relative error at most 5e-13 |
| (1.4), limit a -> 0 | derivation; numerically with the printed weights (3 cases) | correct, relative error at most 3e-22 |
| Corollary 1.2, equality, uniqueness | derivation (lower bound of S in two regions, maximum principle, degree at most 1, beta=0); equality tested numerically | correct; sign in the last line (point 8) |
| Formula with I_0 after Corollary 1.2 | numerically at 3 points for two pairs a, b | correct |
| Theorem 1.3, both forms of (1.7) | derivation; largest eigenvalue for 6000 random unions of 1, 2, 3, 5 intervals | correct, ratio to the bound always below 1 |
| Theorem 1.4, (1.9), (1.10) | derivation; smallest eigenvalues of Gram matrices, random poles and arcs (up to 2800 cases) | correct, ratio always below 1 |
| Theorem 1.5, (1.11), equality for U_{n-1} | derivation; numerically for n = 1, 2, 3, 5, 8, 13 | correct, relative error at most 3e-16 |
| Section 1.3 (i): lambda_0(c), tanh c, 4 sqrt(pi c) e^{-2c}; discrete rate | derivation; numerically for c up to 16; Slepian's formula (58) read in the original, rate = 2 log cot(pi gamma/4) exactly | correct |
| Section 1.3 (ii) | abstracts of the two preprints of 2026 and the statement of Theorem 1.1 and 2.1 of [AS] | correct |
| Section 1.3 (iii) | Theorem 1.2 of [TY] read; it is stated for algebraic polynomials of every degree on the circle | correct |
| Section 1.3 (iv) | abstract of [N00]; expansion 2 log cot(pi(1-d)/4) = pi d + O(d^3) | correct |
| Section 1.3 (v) | text of Baranov's paper with the theorems of de Branges and Aleksandrov; first pages of Clark's paper | inexact, point 3 |
| Lemma 2.1 | derivation, line and circle | correct |
| Proposition 2.2 | derivation (Fatou) | correct with kappa <= 1 (point 1) |
| Proposition 2.3 | derivation; weak convergence on the closed line, no mass at infinity because c = 0 | correct; bounded masses should be mentioned (point 13) |
| Section 3: arg q, H, Im H >= Im z, values on E and outside, masses 1/(b phi'), end points, points with q=1 | derivation | correct |
| Approximation of F and of measurable sets E | derivation | correct |
| (4.1), Lemma 4.1 | derivation; (4.1) numerically by integration of the Poisson kernel | correct, error at most 2e-25 |
| (4.3), (4.4) | derivation; min M/kappa on a grid is above 1 in 8 cases | correct |
| Theorem 4.2: number N(n-1), masses 1/abs(M'), end points, (4.5) | derivation; numerically with random poles, N = 1, 2, 3, n up to 5, also a triple pole | correct for abs(E) < 1 (point 2), relative error at most 2e-16 |
| Remarks after Theorem 4.2 (n=1; uniqueness for N=1) | derivation | correct |
| Corollary 1.6 | derivation; the bounds of the supremum norm numerically | correct; see point 4 |
| Corollary 1.7 | derivation, also of C = 1/(1-norm of P_Sigma P_E) from the norm of a sum of two projections | correct |
| Corollaries 1.8, 1.9 | derivation (slices; Poisson's formula, at most ceil(b) consecutive terms) | correct |
| Section 6 (a), u_E <= v, integers b(theta_i-theta_j), example | derivation; u_E computed by two different methods | correct: 1.35104..., 0.91712... |
| Section 6 (b) | reading | correct |
| Section 6 (c), n <= 2 and the implication | derivation | correct (points 6, 16) |
| Section 6 (c), question | search for a counterexample, n = 3, 4, 5, 6, 7, 8, 9, 10, 12 | none found |

## 4. Numerical tests

All programs are my own; they and their outputs are in the folder code_audit1. I did not open the programs of the authors.

1. t1_line_formula: (1.3) for the sets (-0.7,0.7); (-0.3,0.9); (-0.9,-0.2)+(0.1,0.8); (-0.54,-0.04)+(0.04,0.54); three intervals (two values of b); three intervals with b=2.6. F is a random sum of shifted and modulated 4th powers of sinc functions. The sums near the points with q=1 are computed with the Euler-Maclaurin formula. Relative errors between 4e-18 and 5e-13.
2. t2_circle_formula: (1.11) and equality for U_{n-1}; (4.5) with random poles, the number of points, the increase of the argument, (4.1), (4.4).
3. t3_inequalities: (1.7), (1.9), (1.10) for random sets (cases with a smallest eigenvalue below 1e-9 were left out), 1-lambda_0(c) for c = 0.5, ..., 16. The quotient of 1-lambda_0(c) and the second bound of the abstract of 1985 grows from 1.005 to 1.91; so this bound is correct in the tests and has the right order. The quotient of 1-lambda_0(c) and 2/(1+e^{2c}) is 1.28, 1.79, 3.32, 6.13, 9.44, 11.8, 13.8.
4. t4_section6a: the example in Section 6 (a). u_E by an elliptic integral and by collocation of an integral equation; the two methods agree to 12 digits. Results 1.35104287 and 0.91712368; theta_2-theta_1 = 0.42485 is not an integer.
5. t5_question6c: for given frequencies the quotient of int_A |p|^2 and int |p|^2 is minimized over all p and over all measurable sets A of measure gamma, by alternating minimization (for given p the best A is a sublevel set of |p|). n = 3, 4, 5, 6, all sets of frequencies without common divisor in [0,D] up to reflection (for n=4, 5, 6 at most 130 of them), D = 14, 11, 10, 9, gamma = 0.05, 0.2, 0.4, 0.6, 0.75, 0.9. The smallest quotient was always the one for consecutive integers and an arc; the other sets were larger by a factor between 1.012 and 3.96. The quotient of the best constant and the bound in the question was at most 0.80. (For n=6 and gamma=0.05 the values are at the limit of double precision.) A control run with consecutive integers gives back the arc.
6. t5b_question6c_large: the same search for n = 7, 8, 9, 10, 12 with structured sets (products of two progressions, progressions with one term moved, squares, powers of 2) and random sets, 93162 runs with repetitions. The smallest quotient was at least 1.0039 times the value for consecutive integers and an arc, and the best constant was at most 0.76 times the bound.
7. t6_direct_checks: (1.4) with the printed weights, equality for (1.6), the formula with I_0, the sign in xS(x), the limit a -> 0, the identities in Section 1.3, Slepian's rate for W = 0.1, 0.25, 0.4 and n up to 40, the supremum bounds in Corollary 1.6.

## 5. Literature and bibliography

* The data of all items with a DOI except [Mor] agree with the public registry of DOIs; [Mor] and the web preprint [GT] exist with the given titles, authors and dates. [AS] has the given title. All items are cited in the text.
* The abstract of [BL] says what the paper claims: lambda_0(T) is compared with tanh T (the sign is lost), and a second bound with I_0 is given. The page names no author.
* [Mor]: the bound is 1-lambda_0(c) >= e^{-2(c+1)}/(4(c+1)(c+4)). It is weaker than (1.7), as the paper says.
* I found no earlier source for the formulas (1.3), (1.4), (1.11), (4.5), for the weighted inequality (1.5) with its extremal function, or for (1.9) and (1.10). The paper does not claim more than this.
* Missing credits: points 4, 5 and 7.
* Optional: for polynomials (all z_j = 0) the description of the measures in Section 1.3 (v) is much older and elementary. The measure must have the trigonometric moments 1, 0, ..., 0 up to the order n-1, and the lemma of Schwarz gives G = (1+M)/(1-M) with M = w^n M_1. This is the trigonometric moment problem (Caratheodory, Schur).

## 6. What I did not check

* The source texts of [dB], [Al], [Fuc], [Sle], [Vol], [HJK], [Kai], [Kov], [Rez], [EMN] beyond abstracts and quotations in other papers.
* The number 130 e^{66 abs(E) abs(Sigma)} in Nazarov's theorem and the reference to Section 2.2 of [N93]; I had no access to the text. The formula C = 1/(1-norm) itself is correct.
* The unpublished sources [Iv] and [PS].
* The numerical search of the authors in Section 6 (c).

## 7. Addition: next version

Text audited: next version of the paper (10 pages), main.tex with md5 b3fc79445b0457c730f9c66f29199d42; the new Proposition 3.1 with its proof, the remarks around it, the new sentences in Section 1.3 (i), the new sentence on Logan, and the new text in Section 6 (c). Every old text in this section occurs exactly once in this file.

### 7.1 Verdict on the new text

**CORRECT. ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3 (points A1, A2, A3). Cosmetic: 7. Formula (3.6), both bounds in (3.7), all steps of the proof, and the statements "one half of the true value" and "factor of the order log c" are correct. The new text in Section 6 (c) is correct.

### 7.2 Is formula (3.6) known?

I found no printed source for (3.6). But it is close to known facts, and the paper should say so.

* **The report of 1985.** The first bound in (3.7) is exactly what one gets if psi is replaced by cosh cu in (3.6). So it is likely that the report has (3.6), or the identity below, and the same comparison of psi with cosh cu. I cannot prove this, because only the abstract is accessible.
* **A proof of two lines without (1.4).** For all real t with |t| <= 1 the integral of cosh(c sin s) cos(ct cos s) over (0,pi) is pi I_0(c sqrt(1-t^2)). So on the band the Fourier transform of the function (cosh cu)/u on (-1,1) is equal to the Fourier transform of S (this is the formula with I_0 after Corollary 1.2). This gives the identity "int_R F S dx = int_{-1}^1 F (cosh cu)/u dx" for all F with spectrum in the band at once. The identity is therefore classical in substance. (Checked numerically in t9_identity_next.)
* **The numerator is classical.** The kernel K(x,y) = sin(cr)/r with r^2 = x^2+y^2-1 commutes with the prolate differential operator. (Integral equations of this kind are treated in the books on spheroidal functions, for example in Chapter 5 of Flammer's book, to which the NIST Digital Library, Section 30.10, refers.) So int_{-1}^1 K(x,y) psi(y) dy = kappa psi(x). At x=1 this gives kappa psi(1) = pi lambda_0 psi(0), and at x=0 it gives int psi (sinh cu)/u dx = pi lambda_0 psi(0)^2/psi(1). Hence (3.6) is equivalent to int_{-1}^1 psi (cosh cu)/u dx = pi psi(0)^2/psi(1). I checked both closed forms numerically to 39 digits or more for c between 0.1 and 30. This is an independent confirmation of (3.6).
* (3.6) is true with the same proof for every even prolate function psi_n and its eigenvalue lambda_n(c), if the denominator is not 0; by the closed form it is never 0.

### 7.3 Points

**A1 (minor). Say that (3.6) may be in the report of 1985.**

Old:
```latex
The first bound in \eqref{two} is the better bound in \cite{BL}; as $c\to\infty$ it is
```
New:
```latex
The first bound in \eqref{two} is the better bound in \cite{BL}. It is what one gets from \eqref{lam}, if $\psi$ is replaced by $\cosh cu$; so it is likely that \eqref{lam} or an equivalent formula is in that report, too. As $c\to\infty$ this bound is
```

**A2 (minor). Section 1.3 (v), still open from point 3: on the line one condition is missing.** The correspondence with all M = Theta M_1 is true on the circle only. On the line the measures with a term c Im z, c > 0, must be excluded; this is the main point of Baranov's paper.

Old:
```latex
where $\Theta$ is the inner function of the space; the case of a constant $M_1$ of modulus $1$ is due to Clark \cite{Cl}.
```
New:
```latex
where $\Theta$ is the inner function of the space (on the line one has to assume in addition that $\re\frac{1+M}{1-M}$ has no term $c\im z$ with $c>0$); the case of a constant $M_1$ of modulus $1$ is due to Clark \cite{Cl}.
```

**A3 (minor). Other known bounds for 1-lambda_0(c).** (a) The new sentence in Section 1.3 (i) mixes two kinds of bounds. The bounds in [Iv] and [Mor] are lower bounds for 1-lambda_0(c), as (1.7) and the first bound in (3.7). For lambda_0 the paper [BJK] has only a bound in the other direction, 1-lambda_0(c) <= 7 c^{-1/2} e^{-c}, with half of the true exponent. (b) The second bound in (3.7) must be compared with another preprint of Mori (October 2026): 1-lambda_0(c) <= 18.34 c^{1/2} e^{-2c} for c >= 10 pi. This has the right power of c. It is better than the second bound in (3.7) for c > 475, about, and worse for smaller c. (I know it from its abstract and from the author's summary; the value 18.34 is from the summary.) R3 in Section 8 has a safer form of the text.

Old:
```latex
Other explicit bounds are in \cite{BJK}, where they are used for inequalities of Remez and of Tur\'an and Nazarov in $L^2$, in \cite[Proposition~1.1]{Iv}, and in a recent preprint of Mori \cite{Mor}.
```
New:
```latex
Weaker explicit bounds of this kind are in \cite[Proposition~1.1]{Iv} and in a recent preprint of Mori \cite{Mor}. In the other direction, $1-\lambda_0(c)\le7c^{-1/2}e^{-c}$ is proved in \cite{BJK}, where such bounds are used for inequalities of Remez and of Tur\'an and Nazarov in $L^2$, and $1-\lambda_0(c)\le18.34\,c^{1/2}e^{-2c}$ for $c\ge10\pi$ in another preprint of Mori \cite{Mor1}; for large $c$ this is better than the second bound in \eqref{two}.
```
Old:
```latex
\bibitem{N93} F.~L.~Nazarov, \emph{Local estimates
```
New:
```latex
\bibitem{Mor1} R.~Mori, \emph{A non-asymptotic bound with the sharp power of $c$ for the eigenvalue defect $1-\lambda_n(c)$ of time and frequency limiting}, preprint, October 2026, doi:10.5281/zenodo.23092453.
\bibitem{N93} F.~L.~Nazarov, \emph{Local estimates
```

**A4 (cosmetic). "Exact formula for lambda_0(c)".** The right side of (3.6) contains psi. It is a formula of the same kind as lambda_0 = (c/(2 pi)) (int_{-1}^1 psi dx/psi(0))^2. The reader should not expect a closed form.

Old:
```latex
contains a proof of both bounds and an exact formula for $\lambda_0(c)$.
```
New:
```latex
contains a proof of both bounds and an exact formula that expresses $\lambda_0(c)$ by the first prolate spheroidal function.
```

**A5 (cosmetic). The factor of the second bound can be given exactly.** The numerator in (3.7) is log(4c) + gamma + o(1) with Euler's constant gamma, and the denominator is (1/4) sqrt(pi/c) e^{2c} (1+o(1)). So the quotient of the bound and the true value is (log(4c)+gamma)/pi + o(1). For c <= 8 it is at most 1.31.

Old:
```latex
The second bound is larger than the true value by a factor of the order $\log c$.
```
New:
```latex
The second bound is larger than the true value by the factor $(\frac1\pi+o(1))\log c$.
```

**A6 (cosmetic). Proof of Proposition 3.1: why the function is positive on (0,1).** The step needs psi g > 0 and one change of sign.

Old:
```latex
and vanishes for $x=0$ and for $x=1$. Hence it is positive on $(0,1)$,
```
New:
```latex
and vanishes for $x=0$ and for $x=1$. As $\psi g>0$, the derivative changes its sign once, from plus to minus. Hence the function is positive on $(0,1)$,
```

**A7 (cosmetic). Chebyshev's inequality: name the measure.**

Old:
```latex
By Chebyshev's inequality for monotone functions, and with $x=\cos t$,
```
New:
```latex
By Chebyshev's inequality for the monotone functions $\tanh cu$ and $\psi/g$ and the measure $g^2\,\frac{dx}u$ on $(0,1)$, and with $x=\cos t$,
```

**A8 (cosmetic). Section 6 (c), arithmetic progressions: name the set.** "A set on which |P| is smallest" is not clear.

Old:
```latex
For given $P$ this is smallest if $\varrho$ is the indicator function of a set on which $\abs P$ is smallest, and we can use \eqref{circle}.
```
New:
```latex
For given $P$ this is smallest if $\varrho$ is the indicator function of a set of measure $\gamma$ of the form $\{\abs P\le s\}$ (if $\abs P$ is constant, all $\varrho$ give the same value), and for this set we can use \eqref{circle}.
```

**A9 (cosmetic). Section 6 (c), n(1-gamma) <= 0.88: say why this is the claim.** The inequality of the question is equivalent to int_{T\A} |p|^2 <= tanh(n log cot(pi gamma/4)) int_T |p|^2. This is used, but not said.

Old:
```latex
\le\tanh\bigl(n\log\cot\frac{\pi\gamma}4\bigr)$.
```
New:
```latex
\le\tanh\bigl(n\log\cot\frac{\pi\gamma}4\bigr)=\frac{1-\kappa}{1+\kappa}$ with $\kappa=\tan^{2n}\frac{\pi\gamma}4$; as in \eqref{kappa} this is the inequality of the question.
```

**A10 (cosmetic). Abstract: the new sentence.** The parameter c is not defined there, and the next words "A consequence" now seem to refer to the sentence about lambda_0(c).

Old:
```latex
The same formula shows that the largest eigenvalue $\lambda_0(c)$ of time and band limiting is a mean value of $\tanh(c\sqrt{1-x^2})$, $-1<x<1$. A consequence for all measurable sets $E$ is
```
New:
```latex
The same formula shows that the largest eigenvalue $\lambda_0(c)$ of time and band limiting, with $c=\pi ab$, is a mean value of $\tanh(c\sqrt{1-x^2})$, $-1<x<1$. The general formula implies for all measurable sets $E$ that
```

### 7.4 Table

| statement | how checked | result |
|---|---|---|
| Polarized form of (1.4) with S | derivation; second proof with the Fourier transform of (cosh cu)/u | correct |
| psi = lambda_0^{-1} times the projection of psi 1_E; the left side for F = psi | derivation | correct |
| (3.6) | derivation; closed forms of numerator and denominator; numerically for c = 0.1, 0.5, 1, 2, 4, 8, 15, 30 | correct; 1-lambda_0 agrees with a relative error below 1e-25 |
| Equation for psi | known; numerically | correct, error below 1e-47 |
| Equation for g = cosh cu, Q = c(2u-1/u) tanh cu | derivation; numerically | correct |
| Formula for dQ/du and the bound > 4cu^3 | derivation (sinh y cosh y > y); numerically | correct |
| (1-x^2)(psi' g - psi g') has the derivative (Q-chi) psi g, zero at x=0 and x=1, positive between | derivation; numerically one change of sign of Q-chi | correct |
| psi/g increasing | derivation; numerically on a grid | correct |
| Chebyshev's inequality, strict | derivation | correct |
| Last computation, dx/u = dt, I_0(2c) | derivation | correct |
| First bound in (3.7) | derivation; numerically: bound/true value = 1.0000, 0.9946, 0.957, 0.797, 0.613, 0.548, 0.524, 0.512 for the eight values of c | correct |
| Second bound in (3.7) | derivation (test function S; sinh y (cosh y - sinh y) = (1-e^{-2y})/2); numerically: bound/true value = 1.0000, 1.00002, 1.0005, 1.013, 1.114, 1.309, 1.500, 1.715 | correct |
| "(2+o(1)) sqrt(pi c) e^{-2c}, one half of the true value" | derivation; numerically up to c = 30 | correct |
| "factor of the order log c" | derivation: (log(4c)+gamma)/pi + o(1); numerically up to c = 10^4 | correct |
| "mean value of tanh cu", lambda_0(c) < tanh c, sentence in the abstract | the weight psi (cosh cu)/u is positive | correct |
| New sentence on Logan: S minimizes the integral of abs(F(x)/x) over abs(x) > a under F(0)=1 | own proof: the integral of F(x) sgn S(x)/abs(x) over abs(x) > a is 2 log coth(pi a b/2) F(0) for all F of the space; numerically for 4 functions | correct |
| Section 6 (c), arithmetic progressions | derivation (image measure under w -> w^d, sublevel set) | correct |
| Section 6 (c), n(1-gamma) <= 0.88 | derivation; s <= tanh(pi s/2) holds for 0 <= s <= 0.8822; numerically for n < 40 | correct |
| "not of the kind considered in Section 2", if Lambda is not an arithmetic progression | derivation: quotients of functions of a model space of dimension n are rational of degree at most n-1 | correct |
| Second program, 66000 pairs | not checked; my own program of the same kind gives the same result for n = 3, 4, 5, 6 | consistent |
| [BJK], [SP], [Sar], [Log71] | public registry of DOIs; [Log71] from two lists of references | data correct |

The program is t7_prolate_next. It computes psi from its Legendre expansion with 50 digits, and lambda_0(c) from the finite Fourier transform of psi, so it does not use (3.6). The sentence on Logan is tested in t8_logan_next, the second proof of the identity and the integral equation with the kernel sin(cr)/r in t9_identity_next.

### 7.5 Points on version 0.3 that are still open in the next version

Points 1, 2, 5, 7, 8, 9, 16 are settled there, and the first half of 13, too. Still open: 3 (a) (see A2), 4 (the classical bound with u_E), 6 (a proof for the implication), 10 (abstract, "prescribed poles on the unit circle"), 11 (accumulation of the points of Lambda, next to the theorem), 12 (order of the intervals), 13, second half (|M| < 1 in the domain), 14 (Kaiser's window is the function I_0(...) itself), 15 (the map w -> w^d gives the same constants), 17 (content of the abstract of 1985; now less important, because the bound is in (3.7)).

## 8. Check of version 1.0

File: version 1.0, main.tex with md5 e9e986e646e2fd5b88c898ab8f218468, 11 pages. I read all differences to the next version and the whole of Section 6, and I compared the old and new texts of both reports with the file by a program. The file compiles without errors, without undefined references and without overfull lines, and it gives the text of the printed version.

### 8.1 Verdict

**ACCEPT after the change of one sentence (R1).** R1 corrects a sentence that I proposed myself (point 4): it is not true as printed for an interval that is not centred at 0. R2 and R3 are recommended, R4 is optional. All statements of theorems, propositions and corollaries are correct.

### 8.2 Texts

Every old text occurs exactly once in the file.

**R1 (must be changed). Section 6 (a), the maximum principle.** Let the spectrum be in an interval with the centre xi_0. Then |F(x+iy)| <= C exp(-2 pi xi_0 y + pi b|y|). So the function log|F| - pi b u_E is bounded from above only for xi_0 = 0. The bound for |F(x)| is true for every interval of length b, because a translation of the spectrum does not change |F| on the line. Also, for one interval the bound is the same as in Corollary 1.6, not better.

Old:
```latex
If $F$ has its spectrum in an interval of length $b$, then the maximum principle for the subharmonic function $\log\abs F-\pi b\,u_E$ gives $\abs{F(x)}\le e^{\pi b\,u_E(x)}\norm F_{L^\infty(\R\setminus E)}$; this is classical, and it is better than the last statement of Corollary~\ref{c:even}.
```
New:
```latex
Let $F$ have its spectrum in an interval of length $b$; we may assume that its centre is $0$. Then the maximum principle for the subharmonic function $\log\abs F-\pi b\,u_E$ gives $\abs{F(x)}\le e^{\pi b\,u_E(x)}\norm F_{L^\infty(\R\setminus E)}$ for $x\in E$; this is classical, and for $N\ge2$ it is better than the last statement of Corollary~\ref{c:even}.
```

**R2 (recommended). Section 6 (c), end of the proof of the implication.** The proof is correct, and the constants depend only on eps. Two steps are left to the reader: why the approximation of Sigma is allowed, and how one comes from the inequality for F to C(E,Sigma). (With K = C e^{(pi+eps)|E||Sigma|} the inequality says that the square of the norm of P_E P_Sigma is at most t = 1-1/K, and 1/(1-sqrt t) <= 2/(1-t) = 2K. The norm of P_E(P_Sigma-P_Sigma') is at most the Hilbert-Schmidt norm.)

Old:
```latex
A general set $\Sigma$ is approximated by finite unions of intervals.
```
New:
```latex
A general set $\Sigma$ of finite measure is approximated by finite unions $\Sigma'$ of intervals; in the notation of the proof of Corollary~\ref{c:abn} we have $\norm{P_E(P_\Sigma-P_{\Sigma'})}^2\le\abs E\,\abs{\Sigma\triangle\Sigma'}$. As in that proof it follows that $C(E,\Sigma)\le2C\,e^{(\pi+\eps)\abs E\abs\Sigma}$.
```

**R3 (recommended, this is point A3 of Section 7). Section 1.3 (i), other explicit bounds.** Point A3 was not yet in the form of my report that was merged into version 1.0. (The points A4 to A10 had the numbers A3 to A9 there.) The sentence in the paper is not false, but it mixes lower and upper bounds for 1-lambda_0(c), and the best known upper bound for large c is not mentioned next to the second bound in (3.7). The text below is a safer form of the text in A3, without numerical constants.

Old:
```latex
Other explicit bounds are in \cite{BJK}, where they are used for inequalities of Remez and of Tur\'an and Nazarov in $L^2$, in \cite[Proposition~1.1]{Iv}, and in a recent preprint of Mori \cite{Mor}.
```
New:
```latex
Weaker lower bounds for $1-\lambda_0(c)$ are in \cite[Proposition~1.1]{Iv} and in a recent preprint of Mori \cite{Mor}. In the other direction, an explicit upper bound of the order $c^{-1/2}e^{-c}$ is in \cite{BJK}, where such bounds are used for inequalities of Remez and of Tur\'an and Nazarov in $L^2$, and an upper bound of the right order $c^{1/2}e^{-2c}$, for $c\ge10\pi$, is in another preprint of Mori \cite{Mor1}; for large $c$ this is better than the second bound in \eqref{two}.
```
Old:
```latex
\bibitem{N93} F.~L.~Nazarov, \emph{Local estimates
```
New:
```latex
\bibitem{Mor1} R.~Mori, \emph{A non-asymptotic bound with the sharp power of $c$ for the eigenvalue defect $1-\lambda_n(c)$ of time and frequency limiting}, preprint, October 2026, doi:10.5281/zenodo.23092453.
\bibitem{N93} F.~L.~Nazarov, \emph{Local estimates
```

**R4 (optional). After Proposition 3.1: the second integral.** The text explains the value of the first integral only.

Old:
```latex
and at $x=0$ it is the first integral in \eqref{lam}. So \eqref{lam} is close to known formulas.
```
New:
```latex
and at $x=0$ it is the first integral in \eqref{lam}. The value of the second integral then follows from \eqref{lam}. So \eqref{lam} is close to known formulas.
```

### 8.3 The changed places

| place | result |
|---|---|
| (1) After Proposition 3.1: closed forms pi lambda_0 psi(0)^2/psi(1) and pi psi(0)^2/psi(1) | correct; numerically true with 39 digits or more for c = 0.1, ..., 30 |
| (1) The proof for the first one | correct: at x=1 we have r^2=y^2, and (3.5) at x=0 gives pi lambda_0 psi(0); at x=0 we have r = iu and (sin cr)/r = (sinh cu)/u. The function is a multiple of psi, because the kernel commutes with the differential operator and the function is regular at x = 1 and x = -1. Numerically the quotient with psi is constant (4 points, c = 1 and 5, 15 digits) |
| (1) [Fla, Chapter 5], [BL] | the title and the table of contents of the book fit (integral representations and relations); I have not seen the chapter. The sentence on [BL] is careful and correct |
| (1) "one half of the true value", factor (1/pi+o(1)) log c | correct |
| (2) Quantifiers of the weaker form | correct and sufficient: alpha and C depend only on eps |
| (2) Proof of the implication | correct: at most T abs(Sigma)+N terms, normalized measure at most abs(E)/T <= alpha for large T, the exponent tends to (pi+eps) abs(E) abs(Sigma), integration over xi gives F on R and on R minus (E+TZ). End of the proof: see R2 |
| (2) Set of the form abs(P) <= s, equality with (1-kappa)/(1+kappa), map w -> w^d | correct |
| (3) Section 6 (a), bound with u_E | the bound is correct; the sentence needs R1. "One cannot always" is correct |
| (4) b abs(E) <= 0.88 | correct: s <= tanh(pi s/2) for 0 <= s <= 0.8822, and abs(F)^2 <= b times the integral of abs(F)^2 |
| (4) Lower bounds for C in [BJK] | correct: the preprint version of that paper gives A >= 1/3 for the norms in L^2, that is, C >= 2/3 |
| (4) The term c Im z in 1.3 (v), Clark | correct |
| (5) Abstract (one interval, Fourier transforms of the window, c = pi ab, "general formula", poles outside the closed disc) | correct |
| (5) Order of the intervals, accumulation points of Lambda, Kaiser's window, Saramaki, abs(M) < 1, proof of Proposition 3.1, proof of Corollary 1.9, title of [Al], new item [Fla] | correct |

All points of both reports are carried out, and correctly, with two exceptions: R1 (the text that I proposed was not exact) and R3 (added later). Point 17 is settled by (3.7).
