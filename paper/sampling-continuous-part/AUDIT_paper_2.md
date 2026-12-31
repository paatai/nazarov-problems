Curated by Paata Ivanisvili

# Second hostile audit of "Sampling formulas with a continuous part, and explicit Remez inequalities in L^2"

Text: version 0.3, main.tex with md5 4cb0e9c5f09a51baeb55b7e2658ef9be, 9 pages. The paper was read from the end to the beginning; every statement was derived again. For Sections 1 to 6 no other report and no internal note was opened; the other report was read only for Section 7. Date: 31 December 2026.

## 1. Verdict on version 0.3

**FINAL**, 31 December 2026, 04:36 PT. Sections 1 to 5 are about version 0.3, Section 6 about the next version, Section 7 about version 1.0 (md5 e9e986e646e2fd5b88c898ab8f218468): ACCEPT after one correction (V1).

**ACCEPT WITH FIXES.** Fatal points: 0. Major points: 0. Minor points: 6. Cosmetic points: 8.

All theorems and corollaries are correct with the printed constants, except for one degenerate case of Theorem 4.2 (M3). I found no gap in a proof that needs a new idea. The abstract is correct after M5 and M6. The most important points are M1 (a false sentence in Section 6(c); the correct statement is stronger) and M2 (a missing reference).

The new texts below were put into a copy of the source: it compiles, 9 pages, no undefined references, no overfull lines. Every old text occurs exactly once in main.tex.

## 2. Points, in the order of importance

### M1 (minor). Section 6(c): "Section 2 cannot be used" is false for arithmetic progressions

Let Lambda = {r, r+k, ..., r+(n-1)k}. Then |p(w)| = |P(w^k)| with deg P <= n-1, and int_A |p|^2 = int_T |P|^2 g, where g(u) is 1/k times the number of the points w in A with w^k = u. So 0 <= g <= 1 and int g = gamma. For given P the integral is smallest for the indicator function of a set {|P|^2 < t} together with a part of {|P|^2 = t}; so (1.10) gives the inequality of the question with the same constant. This Lambda has gaps for k >= 2, and Section 2 was used. It also gives the case n = 2 at once, because two integers are always a progression. (The best constants for such Lambda and for n consecutive integers are the same: take the preimage of an arc under w -> w^k. So "n consecutive integers and an arc" are not the only maximizers.)

Old text:

```latex
If $\Lambda$ has gaps, then the space of these polynomials is not a model space, and Section~\ref{s:principle} cannot be used.
```

New text:

```latex
The answer is also yes if $\Lambda$ is an arithmetic progression with the difference $k$. Then $\abs{p(w)}=\abs{P(w^k)}$ with a polynomial $P$ of degree at most $n-1$, and $\int_A\abs p^2=\int_\T\abs P^2g$, where $0\le g\le1$ and $\int_\T g=\gamma$. For given $P$ the smallest value of the last integral is attained at the indicator function of a set of measure $\gamma$, so \eqref{circle} can be used. If $\Lambda$ is not an arithmetic progression, then the space of these polynomials is not a model space, and we do not know how to use Section~\ref{s:principle}.
```

### M2 (minor). Section 1.3 (iv): an earlier paper on the same constants is missing

A. Bonami, Ph. Jaming and A. Karoui (J. Math. Phys. 62 (2021), 033511) prove explicit bounds for the eigenvalues lambda_n(c) and apply them to "the constants appearing in the Remez- and Turan-Nazarov-type concentration inequalities" (their abstract). They treat the L^2 Remez constant for polynomials and intervals, and they give a lower bound for the constant in the inequality of [N00] (1/3 for the norms, that is 2/3 for the squares). The paper under review has the best value pi for the squares, so nothing is lost, but the comparison is not complete without this reference.

Old text 1:

```latex
and by (i) this is the best value.
```

New text 1:

```latex
and by (i) this is the best value. (Remez inequalities in $L^2$ for intervals, and lower bounds for the constant $C$, were studied before with prolate functions by Bonami, Jaming and Karoui \cite{BJK}.)
```

Old text 2:

```latex
\bibitem{dB} L.~de Branges
```

New text 2:

```latex
\bibitem{BJK} A.~Bonami, Ph.~Jaming, A.~Karoui, \emph{Non-asymptotic behavior of the spectrum of the sinc-kernel operator and related applications}, J.\ Math.\ Phys.\ \textbf{62} (2021), no.~3, 033511, doi:10.1063/1.5140496.
\bibitem{dB} L.~de Branges
```

### M3 (minor). Theorem 4.2 is false as printed for one arc that is the circle without one point

E = T without the point 1 is one open arc (N = 1), and the condition "disjoint closures" is empty. Then T without the closure of E is empty, so there are 0 points, not n-1. Also alpha_1 = beta_1, q = -1 is constant, and (4.1) is not true. Everywhere else |E| < 1 is used silently.

Old text 1:

```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures. Let the $j$-th arc begin
```

New text 1:

```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures, and let $\abs E<1$. Let the $j$-th arc begin
```

Old text 2:

```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures, let $z_1,\dots,z_n\in\D$
```

New text 2:

```latex
Let $E\subset\T$ be the union of $N\ge1$ open arcs with disjoint closures, let $\abs E<1$, let $z_1,\dots,z_n\in\D$
```

### M4 (minor). Proof of Corollary 1.2: wrong sign for x to minus infinity

S is even, so for x to minus infinity x S(x) = -sin(pi b |x|) + O(1/|x|) = + sin(pi b x) + O(1/|x|). The sign is + on both sides (test: at x = -1000.3, a = b = 1 the difference x S(x) - sin(pi b x) is 0.0009, the sum is -1.6). The conclusion beta = 0 is not affected.

Old text:

```latex
Since $xS(x)=\pm\sin(\pi bx)+O(\frac1{\abs x})$ for $x\to\pm\infty$ is not in $L^2(\R)$, we have $\beta=0$.
```

New text:

```latex
We have $xS(x)=\sin(\pi bx)+O(\frac1{\abs x})$ for $\abs x\to\infty$. So the function $xS(x)$ is not in $L^2(\R)$, and $\beta=0$.
```

### M5 (minor). Abstract: "prescribed poles on the unit circle" can be read as poles on the circle

The poles 1/conj(z_j) lie outside the closed disc. With poles on the circle the statement would be false (the integrals diverge).

Old text:

```latex
We also prove such formulas for polynomials and for rational functions with prescribed poles on the unit circle $\T$.
```

New text:

```latex
We also prove such formulas on the unit circle $\T$, for polynomials and for rational functions with prescribed poles outside the closed unit disc.
```

### M6 (minor). Abstract: "discrete set" and "For E = empty set"

For N >= 2 the set Lambda has N-1 finite accumulation points (the poles of phi), and Corollary 1.2 uses just this. A reader understands "discrete set" as a set without finite accumulation points. The case of the empty set is not in Theorem 1.1 (N >= 1, and phi would be 0/0); the text in Section 1.1 has the correct statement, the limit a to 0. (For two or more intervals that shrink to points the limit is not the classical formula.)

Old text:

```latex
over an explicit discrete set outside $E$. For $E=\emptyset$ this is the classical sampling formula.
```

New text:

```latex
over an explicit countable set outside $E$. If $E$ is one interval that shrinks to a point, then this becomes the classical sampling formula.
```

### C1 (cosmetic). Proposition 2.2 needs kappa <= 1

If |E| = 0, then "M >= kappa almost everywhere on E" is true for every kappa, and for kappa > 1 inequality (2.3) is false.

Old text:

```latex
In particular, if $M\ge\kappa>0$ almost everywhere on $E$, then
```

New text:

```latex
In particular, if $0<\kappa\le1$ and $M\ge\kappa$ almost everywhere on $E$, then
```

### C2 (cosmetic). Section 1.1: the order of the intervals is used but not said

The proof of Corollary 1.2 uses "between b_1 and a_2". The intervals also have to be bounded.

Old text:

```latex
$N\ge1$, be a union of intervals with disjoint closures, and let
```

New text:

```latex
$N\ge1$, be a union of bounded intervals with $a_1<b_1<a_2<\dots<b_N$, and let
```

### C3 (cosmetic). Proof of Proposition 2.3: bounded total masses

Convergence on a dense set of functions gives weak convergence only if the total masses are bounded. They are, but this should be said.

Old text:

```latex
So $\mu_r\to\mu$ weakly on $\T$, respectively
```

New text:

```latex
The total masses of $\mu_r$, respectively of $(1+x^2)^{-1}\mu_r$, are bounded, because up to a constant factor they are the values of the Poisson integrals at $0$, respectively at $i$. So $\mu_r\to\mu$ weakly on $\T$, respectively
```

### C4 (cosmetic). Section 6(a): "one cannot" is too strong

A few lines later the text says that one can, if all numbers b(theta_i - theta_j) are integers.

Old text:

```latex
But for $N\ge2$ intervals one cannot put $u_E$ in the place of $v$ in \eqref{sharp}.
```

New text:

```latex
But for $N\ge2$ intervals one cannot always put $u_E$ in the place of $v$ in \eqref{sharp}.
```

### C5 (cosmetic). Section 6(c): the quantifiers of the weaker form are missing

The implication for the exponent needs that alpha and C depend only on epsilon, not on n, Lambda or A. (With this the implication is correct, see the table.)

Old text:

```latex
The question is open even with an additional constant and only for small sets $\T\setminus A$, with $e^{(\pi+\eps)n\abs{\T\setminus A}}$ in the place of the power of the cotangent; this weaker form would imply that
```

New text:

```latex
The following weaker form is also open: for every $\eps>0$ there are $\alpha>0$ and $C$, depending only on $\eps$, with $\int_\T\abs p^2\le Ce^{(\pi+\eps)n\abs{\T\setminus A}}\int_A\abs p^2$ for all $n$, all such $p$ and all $A$ with $\abs{\T\setminus A}\le\alpha$. This weaker form would imply that
```

### C6 (cosmetic). Section 1.3 (i): for small b|E| the simple bound is better

From |F|^2 <= b int |F|^2 we get int_E |F|^2 <= b|E| int |F|^2. This is better than (1.7) exactly for b|E| < 0.8822... (the solution of tanh(pi x/2) = x). An honest comparison should say this.

Old text:

```latex
Hence the exponent in \eqref{remez} cannot be lowered.
```

New text:

```latex
Hence the exponent in \eqref{remez} cannot be lowered. (For $b\abs E\le0.88$ the simple estimate $\int_E\abs F^2\le b\,\abs E\int_\R\abs F^2$, which follows from $\abs F^2\le b\int_\R\abs F^2$, is better than \eqref{remez}.)
```

### C7 (cosmetic). Proof of Corollary 1.9: meaning of the series

For F only in L^2 the series over j converges in L^2 with respect to xi, for almost every x.

Old text:

```latex
by Poisson's formula.
```

New text:

```latex
by Poisson's formula, where the series on the left side converges in $L^2([0,1))$ as a function of $\xi$.
```

### C8 (cosmetic). Bibliography [Al]: title of the translation

The English translation has the word "coinvariant" without a hyphen.

Old text:

```latex
Isometric embeddings of co-invariant subspaces of the shift operator
```

New text:

```latex
Isometric embeddings of coinvariant subspaces of the shift operator
```

## 3. Statements and how they were checked

| Statement | How checked | Result |
|---|---|---|
| Section 6(c), n <= 2 | Gram matrix: smallest eigenvalue gamma - abs(int_A w^k); the bound sin(pi gamma)/pi for all k != 0 by rearrangement; then (1.10) for arcs. n = 1: abs(p) is constant | correct |
| Section 6(c), "Section 2 cannot be used" | counterexample: progressions | false, see M1 |
| Section 6(c), the weaker form implies the exponent pi | derived again from the cited paragraph and the proof for two arbitrary sets: dilate to abs(E) = alpha, periodize f with a random period; the periodic function vanishes outside a set of measure at most alpha; about (1+kappa)^3 abs(Sigma) terms remain, the rest is small in the mean; the weaker form gives abs(f^(xi))^2 <= C e^{(pi+eps)(1+kappa)^3 abs(E)abs(Sigma)} rho^2; integrate over Sigma | correct, if C and alpha depend only on eps (C5). The weaker form of the paper, with the measure of the complement in the exponent, implies the condition in the cited paragraph |
| Section 6(b) | compared with the cited problem sheet | correct |
| Section 6(a): u_E <= v, u_E = v for one interval | reflection (H is imaginary on E), least harmonic majorant of abs(Im z); numerically max u_E/v = 0.747 in the example | correct |
| Section 6(a): exact exponential rate | in outline only: upper bound by Phragmen-Lindelof for slightly larger E, lower bound by cos(pi b(H_E - theta_1)) times a decaying factor, for nearby E for which all b(theta_i - theta_j) are integers; numerically for the example with b = 6, ..., 30: the quotient of log sup abs(F(x))^2 and 2 pi b is 0.2033, 0.2819, 0.1501 at x = 0.1, 0.27, 0.5 for b = 30, and u_E(x) is 0.2044, 0.2889, 0.1501 (v is 0.486, 0.462, 0.203) | correct (standard) |
| Section 6(a): integers, example | M = const e^{2 pi i b H_E}; numerically the largest eigenvalue of the form with u_E is 1.000000 for b(theta_2 - theta_1) = 1 and 2, and 1.38 for b = 1. The numbers 1.351 and 0.917 confirmed: 1.351042869, 0.917123676 | correct; wording C4 |
| Corollary 1.9 | L^2 form of Poisson's formula (Zak transform is unitary); an open interval of length b contains at most ceil(b) points of xi + Z, consecutive; Parseval in xi | correct; C7 |
| Corollary 1.8 | Fubini for the partial transform; null sets do no harm | correct |
| Corollary 1.7 | C = 1/(1 - norm) derived directly: the smallest value of the form of 2 - P - Q is 1 - norm(PQ), since norm(P+Q) = 1 + norm(PQ); (1-t)/2 = 1/(1 + e^{pi abs(E)abs(Sigma)}) for t = tanh; the exchange C(E,Sigma) = C(Sigma,-E) | correct. (For abs(E) = abs(Sigma) = 0 the formula fails, the bound is still true.) |
| Corollary 1.6 (i), (ii) | degree k(n-1), so n is replaced by k(n-1)+1; limit of the roots; coth t - 1 >= 2e^{-2t}; continuity gives all x in E | correct |
| Theorem 1.5 | q = sin((theta-alpha)/2)/sin((theta+alpha)/2), eta = sin(alpha/2) coth y, m = e^{-2y}; outside m = e^{+-2i psi}, weights from d psi/d theta | correct, also for n = 1 |
| Text after Theorem 1.5 (U_{n-1}) | parity of U_{n-1} gives a polynomial of degree <= n-1; its zeros are the points theta_k; uniqueness by the number of zeros | correct |
| Theorem 1.4 | (2.3) with (4.4); approximation of T minus A by arcs, all abs(A) > 0, abs(A) = 1 trivial | correct |
| Lemma 4.1 | boundary values of arg q by inscribed angles; Re eta > 0; m = 1 only at the end points of E; the argument of m is strictly increasing, so it increases by exactly 2 pi on each component | correct |
| Theorem 4.2 | exactly n-1 points in each component; M' != 0 by the boundary Schwarz lemma; mass 1/abs(M'); at the end points 1 - M is a sum of terms with positive quotients, so there is no cancellation and no mass | correct for abs(E) < 1, see M3 |
| Text after Theorem 4.2 | number of zeros, N(n-1) <= n-1 only for n = 1 or N = 1 | correct |
| (3.1) - (3.4) | sum of angles < pi, Im H > 0, H = z + O(1), Herglotz representation gives Im H >= Im z | correct |
| Theorem 1.3 | (2.3) with kappa = e^{-pi b abs(E)}; approximation, F bounded | correct |
| Theorem 1.1 | density coth(pi b v) on E; masses 1/(b phi'(x)) with phi' > 0; no mass at end points (y times y^{-1/2}) and none at the poles p, since Im H tends to infinity there and G tends to 1; so the points of Lambda may accumulate at p. Passage to all F: uniform convergence and Cauchy sequence in L^2(mu) | correct |
| Formula (1.4), limit a to 0 | direct | correct |
| Corollary 1.2 | lower bound for S on both kinds of lines, consecutive vertical lines have bounded distance, F/S is a polynomial of degree <= 1 | correct; sign M4 |
| Formula with I_0 | numerically and by the known transform | correct |
| Lemma 2.1 | Theta times conj(F) is orthogonal to conj(H^2), so it is in H^2, on the circle with mean value 0; an H^1 function on the line has integral 0; on the circle the value at 0 is 0 | correct |
| Proposition 2.2 | Fatou's lemma, monotone in kappa | correct for kappa <= 1, see C1 |
| Proposition 2.3 | constant c = 0 from M(iy) to 0; mass at infinity excluded; test functions (1+x^2)F^2 are continuous on the compactified line with value 0 at infinity | correct; C3 |
| Section 1.3 (i) | c = pi a b; 1 - tanh c = 2/(1+e^{2c}); the abstract of 1985 has the band (-1,1), so its T is c; asymptotics confirmed numerically | correct; C6 |
| Section 1.3 (ii) | compared with the statements in both preprints | correct |
| Section 1.3 (iii) | T_N(1/sin 2x) = (cot^N x + tan^N x)/2; compared with Theorem 1.2 of the quoted paper (preprint version), s = 2 pi (1 - gamma) | correct |
| Section 1.3 (iv) | 2 log cot(pi(1-delta)/4) = pi delta + O(delta^3); best value by the asymptotics for an arc | correct; reference missing (M2) |
| Section 1.3 (v) | Theorem 1 of Baranov: compared with his text; Theorem 32 of de Branges: compared with quotations in two papers | correct |
| Abstract | sentence by sentence | correct after M5, M6 |
| Bibliography | 16 entries with DOI compared with the Crossref database; the others with preprint pages, library data or quotations | correct; C8 |

### Literature

I searched for the formulas (1.3), (1.4), (1.11), for the weight coth(pi b sqrt(a^2-x^2)), for the constant cot^{2n}(pi gamma/4) in L^2 and for explicit bounds of the largest eigenvalue. I did not find these formulas or the weighted inequality. Known and quoted correctly: the bound tanh c (report of 1985), extremal sets (two preprints of 2026), the maximum norm (Tikhonov and Yuditskii), the general theorem on isometric measures. A bound with the correct exponential rate for all c is also in the preprint of Mori, and it is weaker than tanh c, as the paper says: e^{-2(c+1)}/(4(c+1)(c+4)) < 2/(1+e^{2c}). Proposition 1.1 of [Iv] gives 1 - lambda_0 >= 1/(1+e^{2c}), weaker by the factor 2. Not quoted: Bonami, Jaming and Karoui (M2). For the discrete case I found explicit bounds only in the other direction, that is, upper bounds for 1 - lambda_k with a logarithm of n in the exponent (S. Karnik, J. Romberg, M. A. Davenport, arXiv:2006.00427); a reference is not necessary. A historical remark, also not necessary: J. F. Kaiser said in an interview (oral history, IEEE History Center) that he learned the pair of transforms with I_0 and sinh from B. F. Logan. For the measure in (1.11) with n = 1 one gets the equilibrium measure of the arc, which is classical; no reference is necessary.

## 4. Numerical tests (own programs, folder code_audit2)

1. `a1_line.py`: (1.3) for 1, 2, 3 intervals and random F: both sides agree up to 1e-6 or better relative to the size (the error comes from the extrapolation of the infinite sum near the poles of phi). (1.4) for three random F: difference at most 6e-9. Equality case (1.6): difference 1e-14. Formula with I_0 confirmed. Sign in M4.
2. `a2_circle.py`: (4.1), Lemma 4.1 and (4.5) for N = 1, 2, 3 arcs and n = 1, ..., 4 poles inside different places of the disc: arg q up to 1e-40, number of points N(n-1) in all cases, (4.5) up to 2e-12; (1.11) and the equality case for n = 1, 2, 5, 8 up to 1e-12.
3. `a3_eigen.py`: lambda_0(c) for c = 0.05, ..., 20 with 40 digits: tanh c, the second bound of 1985 and the asymptotics confirmed (ratio 0.978 at c = 20). Theorem 1.4 for 20000 random sets (n <= 8): largest quotient 0.9994 <= 1. Rate for arcs up to n = 32. The example of Section 6(a).
4. `a4_question.py`: n = 2 confirmed. Own search for n = 3, 4, 5, all sets of n integers in an interval of length 7 that contain 0 and are not progressions, at most four arcs, measure of the complement 0.15, 0.4, 0.7: the answer was always yes, and the value for n consecutive integers and an arc was always the worst one.
5. `a5_corollaries.py`: Theorem 1.3 and (1.5) for about 3000 random unions of at most 4 intervals: largest quotient 0.936 for (1 - tanh)/(1 - lambda); in (1.5) the largest eigenvalue is 1 up to 1e-11 for one interval and smaller than 1 for several intervals. Corollaries 1.6, 1.7, 1.9 in examples. The number 0.8822 in C6.
6. `a8_rate.py`: the exponential rate in Section 6(a), with 60 digits.

## 5. Not checked

- The printed texts of Nazarov 1993 and 2000, Logan, Volberg, Kaiser, Clark and de Branges. Their statements were compared only with quotations in other papers. The formula C = 1/(1 - norm) does not depend on this, because I derived it again; the numbers 130 and 66 do.
- The report of 1985: only its abstract, as a search engine shows it. The web page itself did not show the text to me.
- The correctness of the preprints of 2026. No proof of the paper depends on them.
- Slepian's asymptotic formula in the discrete case: only the exponential rate, by numbers up to n = 32.
- For the exact exponential rate in Section 6(a) I did not write out a complete proof (outline and numbers only).
- The programs of the paper were not used. Their recorded output for Section 6(c) was compared with the text, and it agrees.
- For completeness: besides the paper I read the two short status files next to it, the cited problem sheet (the parts that Section 6(c) uses) and the introduction of the cited preprint [Iv]. I did not open the internal folder. The other report was opened only after Sections 1 to 6 were finished.


## 6. Addition: next version

Text: the next version, main.tex with md5 b3fc79445b0457c730f9c66f29199d42, 10 pages. Checked: Proposition 3.1 with the text before and after it, and the new text in Section 6(c). The other changes were not read. The points M1 to C8 and their texts were fixed before I read the new text; the table and the rest of Sections 3 to 5 were written down after I had opened it. (The number 0.88, which is also in C6, was in the message that announced the new version.)

**Verdict on the new text: correct. ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 3.

**Is (3.6) known?** I did not find it in this form. It is a short consequence of classical formulas for spheroidal functions (N1), so it should not be called new; the text does not do so, but it should mention the connection.

### Points

#### N1 (minor). (3.6) follows from classical formulas; the text should say so

I did not find (3.6) in this form in the literature. But it is not far from known results. Let R1, R2 be the radial spheroidal functions of order 0 and degree 0, and r^2 = x^2 + xi^2 - 1. Flammer's expansion of e^{icr}/r in spheroidal functions gives, for a point on the segment between the foci and a point in the plane of symmetry, int psi sin(cr)/r dx = 2c psi(0) R1(1) R1(xi) and int psi cos(cr)/r dx = -2c psi(0) R1(1) R2(xi) for xi > 1. (These are his integral representations of R1 and R2; the second one is quoted by A. L. van Buren and J. E. Boisvert, Quart. Appl. Math. 62 (2004), from page 53 of his book.) Let xi tend to 0 in the upper half-plane. There R2 is a constant A times (psi(xi) (1/2) log((xi+1)/(xi-1)) + an odd function), so its value is -i pi A psi(0)/2, and the Wronskian 1/(c(xi^2-1)) gives A = -1/(c R1(1) psi(1)). With lambda_0 = (2c/pi) R1(1)^2 (Slepian and Pollak) this gives

int_{-1}^1 psi sinh(cu)/u dx = pi lambda_0 psi(0)^2/psi(1),  int_{-1}^1 psi cosh(cu)/u dx = pi psi(0)^2/psi(1),

and (3.6) is the quotient. (Test: both equations are true up to 2e-38 for c = 1 and c = 5.) The first one has also a direct proof: the left side with sin(cr)/r is an entire solution of the differential equation in xi, so it is a multiple of psi, and xi = 1 gives the factor by (3.5). So the proof of the paper is new to me and much shorter, but the formula should not be called new. Since both bounds of the abstract of 1985 follow from (3.6), it is well possible that the report contains it.

Old text 1:

```latex
So $\lambda_0(c)$ is a mean value of the function $\tanh cu$, and again $\lambda_0(c)<\tanh c$.
```

New text 1:

```latex
So $\lambda_0(c)$ is a mean value of the function $\tanh cu$, and again $\lambda_0(c)<\tanh c$. The two integrals in \eqref{lam} are equal to $\pi\lambda_0(c)\psi(0)^2/\psi(1)$ and $\pi\psi(0)^2/\psi(1)$; this can also be derived from the classical integral representations of the radial spheroidal functions with the kernels $\frac{\sin cr}r$ and $\frac{\cos cr}r$, $r^2=x^2+\xi^2-1$ \cite[Chapter~5]{Fla}, if one lets $\xi\to0$. We have not found \eqref{lam} in the literature, but it may be contained in the report \cite{BL}.
```

Old text 2:

```latex
\bibitem{Fuc} W.~H.~J.~Fuchs
```

New text 2:

```latex
\bibitem{Fla} C.~Flammer, \emph{Spheroidal wave functions}, Stanford Univ.\ Press, Stanford, CA, 1957.
\bibitem{Fuc} W.~H.~J.~Fuchs
```

#### N2 (cosmetic). Proof of Proposition 3.1: "Hence it is positive"

The reason is the sign of the derivative; the step uses psi g > 0, which is not said.

Old text:

```latex
Hence it is positive on $(0,1)$, and $\psi/g$ is increasing there.
```

New text:

```latex
As $\psi g>0$, the derivative changes its sign once, from $+$ to $-$. Hence the function is positive on $(0,1)$, and $\psi/g$ is increasing there.
```

#### N3 (cosmetic). Section 6(c): the equivalent form of the inequality is used but not said

The inequality of the question is the same as int_{T minus A} |p|^2 <= tanh(n log cot(pi gamma/4)) int_T |p|^2, because (K-1)/(K+1) = tanh(log(K)/2) for K = cot^{2n}. Without this the reader does not see why the chain of inequalities is enough.

Old text:

```latex
and $n(1-\gamma)\le\tanh\frac{\pi n(1-\gamma)}2\le\tanh\bigl(n\log\cot\frac{\pi\gamma}4\bigr)$.
```

New text:

```latex
and $n(1-\gamma)\le\tanh\frac{\pi n(1-\gamma)}2\le\tanh\bigl(n\log\cot\frac{\pi\gamma}4\bigr)$; the inequality in the question is the same as $\int_{\T\setminus A}\abs p^2\le\tanh\bigl(n\log\cot\frac{\pi\gamma}4\bigr)\int_\T\abs p^2$.
```

#### N4 (cosmetic). "a factor of the order log c" can be made exact

The numerator of the second bound is log(4c) + gamma_0 + o(1), gamma_0 Euler's constant, and the denominator is (1/4)(pi/c)^{1/2} e^{2c}(1+o(1)). So the quotient of the second bound and the true value is (log(4c) + gamma_0)/pi + o(1). Test: 1.8049 against 1.7992 for c = 40.

Old text:

```latex
The second bound is larger than the true value by a factor of the order $\log c$.
```

New text:

```latex
The second bound is larger than the true value by the factor $(\frac1\pi+o(1))\log c$.
```

### Statements and how they were checked

| Statement | How checked | Result |
|---|---|---|
| (3.5), psi as a projection | the kernel is that of the projection onto the functions with spectrum in [-b/2, b/2], c = pi b; so psi = projection of psi 1_E divided by lambda_0, and int psi S = (1/lambda_0) int_E psi S since S is in the space | correct |
| Polarized formula | (1.4) for F + S, F - S, F + iS, F - iS; S = 0 on Lambda, S = sinh(cu)/u on E, coth times sinh = cosh; the integrals converge, because 1/u is integrable | correct |
| (3.6) | from the two lines above; numerically with 40 digits for c = 0.01, ..., 40: error about 1e-40 | correct |
| Differential equation for psi | classical; residual 1e-29 | correct |
| Differential equation for g | (1-x^2)g' = -cxu sinh(cu); second derivative computed by hand; residual small | correct |
| Q increasing in u | derivative computed by hand; sinh y cosh y > y gives the lower bound 4cu^3 > 0; Q tends to -c^2 for u to 0, so nothing happens at the end point | correct |
| psi/g increasing | (1-x^2)(psi' g - psi g') is 0 at x = 0 (even functions) and at x = 1 (g' is bounded there); one change of sign | correct; N2 |
| Chebyshev's inequality | measure g^2/u dx on (0,1), one factor increasing, one decreasing, both not constant, so the inequality is strict | correct |
| Last computation | dx/u = dt; tanh g^2 = sinh(2y)/2, g^2 = (1 + cosh 2y)/2; int cosh(2c sin t) = (pi/2) I_0(2c); 1 + cosh - sinh = 1 + e^{-2y} | correct. It is exactly the bound in the abstract of 1985 |
| Upper bound | S as a test function; int_R S^2 = int_E coth(cu) S^2 by (1.4); (sinh 2y - cosh 2y + 1)/sinh 2y | correct (even strict) |
| "one half of the true value" | I_0(2c) ~ e^{2c}/(4 pi c)^{1/2}, so the first bound is ~ 2 (pi c)^{1/2} e^{-2c}, the true value is ~ 4 (pi c)^{1/2} e^{-2c}; numerically 0.518 for c = 20, 0.509 for c = 40 | correct as c tends to infinity |
| "factor of the order log c" | see N4 | correct |
| Section 6(c), arithmetic progressions | as in M1 | correct, also for n = 1 (take d = 1) |
| Section 6(c), n(1-gamma) <= 0.88 | Cauchy-Schwarz: abs(p)^2 <= n int abs(p)^2; tanh(pi x/2) >= x for x <= 0.8822; log cot(pi/4 - s) = 2 artanh(tan s) >= 2s; grid test without violation | correct, for all Lambda and all A; N3 |
| Section 6(c), second program | own alternating minimization (3480 pairs, n = 3, ..., 8, Lambda in an interval of length at most 3n+4): for all sets that are not progressions the smallest eigenvalue on A was at least 1.0117 times the value for n consecutive integers; for progressions the values are equal up to the error of the grid | the statement is plausible; the number 66000 and the program of the authors were not checked |

Programs: `a6_prolate.py` (Proposition 3.1 and N1, N4), `a7_alternating.py` (Section 6(c)). The new texts of this section were put into a copy of the next version; it compiles without errors.

Not checked: the book of Flammer itself (I know the formulas from other papers and from my own computation above), the classical facts on psi (even, positive, differential equation), and all other changes of the next version.


## 7. Check of version 1.0

File: version 1.0, main.tex with md5 e9e986e646e2fd5b88c898ab8f218468, 11 pages. It was read once completely, from the beginning to the end, together with both lists of changes and the other report.

**Verdict: ACCEPT after one correction (V1).** V1 must be changed: the inequality there is true, but the reason is not correct as printed. V2 should be changed (an inexact sentence). V3 to V5 are cosmetic. All theorems, propositions, corollaries and formulas of version 1.0 are correct. With V1 and V2 carried out in the words below, no further reading by me is necessary.

### Texts

#### V1 (must be changed). Section 6(a): the maximum principle needs the centre 0

The inequality is true for every interval of length b. But the function log|F| - pi b u_E is bounded from above only if the interval of the spectrum has the centre 0. Example: b = 1, spectrum [0,1], F(x) = e^{pi i x} sin(pi x)/(pi x). In the lower half-plane log|F(-iy)| is about 2 pi y, and pi u_E is about pi y. Without the bound from above the maximum principle cannot be used. Also "better" is true only for N >= 2; for one interval both statements are the same.

Old text:

```latex
If $F$ has its spectrum in an interval of length $b$, then the maximum principle for the subharmonic function $\log\abs F-\pi b\,u_E$ gives $\abs{F(x)}\le e^{\pi b\,u_E(x)}\norm F_{L^\infty(\R\setminus E)}$; this is classical, and it is better than the last statement of Corollary~\ref{c:even}.
```

New text:

```latex
If $F$ has its spectrum in an interval of length $b$, then we may assume that the centre of this interval is $0$. Then the subharmonic function $\log\abs F-\pi b\,u_E$ is bounded from above, and the maximum principle gives $\abs{F(x)}\le e^{\pi b\,u_E(x)}\norm F_{L^\infty(\R\setminus E)}$ for $x\in E$; this is classical, and for $N\ge2$ it is better than the last statement of Corollary~\ref{c:even}.
```

#### V2 (should be changed). Text after Corollary 1.2: what the window of Kaiser replaces

The window is a function of xi. It replaces the Fourier transform of the function F with the largest quotient, not F itself. (Both are prolate functions, so the first half of the sentence is correct.) Since the text now says that (1.6) is the Fourier transform of the window, the words after "that is" and the word "it" in the next sentence do not fit any more.

Old text:

```latex
that is, for the function that maximizes $\int_{-a}^a\abs F^2/\int_\R\abs F^2$. By Corollary~\ref{c:sharp} it is itself the exact solution of a similar problem, with a weight.
```

New text:

```latex
that is, for the Fourier transform of the function $F$ that maximizes $\int_{-a}^a\abs F^2/\int_\R\abs F^2$. By Corollary~\ref{c:sharp} the function \eqref{kaiser} is itself the exact solution of a similar problem, with a weight.
```

#### V3 (cosmetic). Remark on Logan: "with a weight in L^1"

The remark is correct. But "a weight in L^1" can be read as "the weight belongs to L^1", and 1/|x| does not. The class of the functions F should be named.

Old text:

```latex
in a problem of Logan \cite{Log71,Log} with a weight in $L^1$: for $x_0=\xi_0=0$ it minimizes $\int_{\abs x>a}\abs{F(x)/x}\,dx$ under the condition $F(0)=1$.)
```

New text:

```latex
in a problem of Logan \cite{Log71,Log} on a weighted norm in $L^1$: for $x_0=\xi_0=0$ it minimizes $\int_{\abs x>a}\abs{F(x)/x}\,dx$ among all $F$ with spectrum in $[-\frac b2,\frac b2]$ and $F(0)=1$.)
```

#### V4 (cosmetic). Text after Proposition 3.1: the second integral

The text gives a proof for the first integral only. One half-sentence is missing.

Old text:

```latex
and at $x=0$ it is the first integral in \eqref{lam}. So \eqref{lam} is close to known formulas.
```

New text:

```latex
and at $x=0$ it is the first integral in \eqref{lam}. The value of the second integral follows from this and \eqref{lam}. So \eqref{lam} is close to known formulas.
```

#### V5 (cosmetic). Section 6(c), last lines: "quotient" is not defined

The paper does not say which quotient is meant.

Old text:

```latex
it found no smaller quotient than the one for $n$ consecutive integers and an arc.
```

New text:

```latex
it found no smaller value of $\int_A\abs p^2/\int_\T\abs p^2$ than the one for $n$ consecutive integers and an arc.
```

Every old text occurs exactly once in the file. With all five new texts the file compiles: 11 pages, no undefined references, no overfull lines.

### The six questions

| Question | How checked | Result |
|---|---|---|
| (1) closed forms after Proposition 3.1 | the kernel sin(cr)/r commutes with the differential operator, there are no terms at the end points, and the integral is an entire solution, so it is a multiple of psi; the values at x = 1 and x = 0 by hand; numerically the quotient is constant up to 1e-38 at x = 0, 0.3, 0.7, 1, 1.6 for c = 3 | correct; V4 |
| (1) sentences on Flammer and on the report of 1985 | psi replaced by cosh cu in (3.6) gives exactly the first bound in (3.7); no novelty is claimed | correct and careful enough |
| (2) quantifiers of the weaker form | as in C5 | correct |
| (2) new proof that it implies the exponent pi | step by step: number of terms at most T abs(Sigma) + N; the image of E has the measure at most abs(E); (number of terms) times abs(E)/T tends to abs(E) abs(Sigma); Parseval in xi; the part outside the image of E is at most the integral over R minus E; C and eps do not depend on T; general Sigma by the Hilbert-Schmidt norm; finally C(E,Sigma) <= 2/(1 - norm^2) | correct and complete. It is shorter than the proof in the problem sheet |
| (3) maximum principle in Section 6(a) | log abs(F) <= pi b abs(Im z) + const <= pi b u_E + const for the centre 0; the point at infinity is no obstacle for a function that is bounded from above; 300 functions F numerically | inequality correct; the reason needs V1 |
| (4) Section 1.3 (i), text on Bonami, Jaming and Karoui, and C6 | compared with their paper (preprint version) and abstract | correct. (For lambda_0 their bound is a lower bound, so it is of the other kind than tanh c. "Other explicit bounds" is correct.) |
| (4) Section 1.3 (iv), lower bounds for C | they state a lower bound (1/3 for the norms) for the constant in the inequality of [N00] | the shortened sentence is correct |
| (5) function of Logan | own proof: for F with spectrum in [-b/2,b/2] the integral of F(x) sgn S(x)/abs(x) over abs(x) > a is 2 log coth(pi a b/2) F(0) (Fourier series of the sign, and the residue at 0 of F e^{i k pi b H}/z, H = (z^2-a^2)^{1/2}); equality for S; numerically up to 1e-8; the same constant is quoted from Logan's paper of 1971 in a thesis | correct; V3 |
| (5) window of Kaiser | see V2 | first half correct, V2 |
| (5) window of Saramaki | 1 + 2 sum T_k(g cos t + g - 1) = U_{2m}(g^{1/2} cos(t/2)) by hand and numerically (1e-24); so n = 2m+1 is odd | correct |
| (6) points of both reports | one by one | all carried out, and correctly, except that point 4 of the other report (its text has the same gap) needs V1, and point 14 of the other report needs V2 |
| Bibliography, new items | [Sar], [SP], [BJK]: public registry; [Log71]: list of references of [Log]; [Fla]: library data; all items are cited | correct |

Program: `a9_version_1_0.py`. Not checked again: the number 66000 and the second program of the authors, the books and papers that I listed in Section 5, and Flammer's book.
