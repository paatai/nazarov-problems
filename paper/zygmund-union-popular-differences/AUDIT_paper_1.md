Curated by Paata Ivanisvili

# N132: paper audit 1 of paper/zygmund-union-popular-differences

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 9 (issues 1-9; issue 1 must be fixed), cosmetic 4 (issues 10-13).
main.tex read: md5 b8b83d67324f1badb3f29509ef805744 (commit fb3ae3fbe is contained in the checkout 288ab1c9); main.pdf md5 90877f73a281c131290e21c2c824cb09; sheet problem.tex md5 559868bc45b94ff5da2bbac49afc32c0.
Started: Wed Dec 30 12:52:35 AM PST 2026
Rules: briefs/PAPER_AUDIT_BRIEF.md. The report of the second auditor was not opened.

## Table of statements
| Statement | Verdict |
|---|---|
| (1.3), Lemma 2.1 | VALID |
| Lemma 2.2 | VALID |
| Lemma 2.3 (quoted; D = 0 proved) | VALID (agrees with the source, fourth paper, Lemma 4.2) |
| Lemma 2.4 | VALID |
| Lemma 3.1 | VALID |
| Lemma 3.2 (main lemma) | VALID (all constants recomputed) |
| Theorem 1.2(a) | VALID |
| Theorem 1.2(b), (c) | VALID WITH FIX (empty pieces must be allowed: issue 2) |
| Corollaries 1.3, 1.4, 1.5 | 1.3, 1.5 VALID; 1.4 VALID WITH FIX (definition of blocks, issue 1) |
| Corollary 1.8 | VALID |
| Theorem 1.6, Corollary 1.7 | VALID |
| Proposition 7.1 | VALID |
| Proposition 7.2 | VALID; (iv) too narrow for the use made of it (issues 3-7) |
| Introduction, literature, abstract | CORRECT WITH FIXES (issues 8-13); quotations and theorem numbers correct |
| Sheet N132 | AGREES with the paper; two small additions (S1, S2) |

## Section notes
### Section 2 (tools) - derived again, all correct
- (1.3): sum nu = #C#D <= n^2; sum nu(nu-1) <= R n^2. Correct. R(A u B) <= 4R without popular differences: correct.
- Lemma 2.1: fourth paper, Lemma 2.1(b) with J = 2 gives 1/(4*4*(1+R)) = 1/(16(1+R)); Lemma 2.2 there is quoted with its hypotheses; the negation of (ii) is used correctly.
- Lemma 2.2: (a) Q/n; (b) 2*2+2*2 = 8, second estimate by Cauchy-Schwarz twice; (c) identity checked: (1/4)(1+X)^2+(1/2)(F-1-X)+1/4 = F/2+X^2/4, integral <= 1/(2n)+R/n = (1+2R)/(2n).
- Lemma 2.3: same intervals and same constants as fourth paper, Lemma 4.2; (2.6) checked, also tau = 0.
- Lemma 2.4: minimum over sets of measure m is m - sin(pi m)/pi; correct.

### Quoted statements compared with the four earlier papers (main.tex in paper/, md5 9140fedf…, a78824a6…, 67b49eb4…, 82c8c360…)
- Theorem numbers checked with the \\newtheorem commands: first paper 1.1, 1.2, 1.3, 1.5; second paper Theorems 1, 4, 5; third paper 1.1, 1.2, Lemma 6.1; fourth paper 1.1, 1.3, Lemmas 2.1, 2.2, 4.2, Section 8: all correct.
- Fourth paper, Lemma 2.1(b) (J = 2), Lemma 2.2 and Lemma 4.2 agree with their use.
- Grids of Section 1.5: from Steps 1, 2 of the proof of Theorem 8.1 there: A_i, B_i, i <= p-1, p elements each; differences Z+psi(z), z = kappa mod p, at most 8 p^2; |(2^i-2^j)T| > 2w for i != j, so at most one representation for each i, at most p-1 in all; (p^2(p-1))^2/(8p^2) = n^2/8. Correct.
- Not opened: Nazarov 1993 (author's page and web archive not reachable today); the quotation agrees word for word with the sheet and with the first three papers, where it was compared with the author's draft. Zygmund, Mikheev, Hare: not opened.

### Section 3 (weights) - derived again
- Lemma 3.1: k <= 1+k(k-1)/2; at most R elements c for each pair r != r'; M theta >= 2 > 3/2. Correct.
- Lemma 3.2: dual form correct. Far levels: |rho rho'| <= 2^{-l}2^{-j}2^{-j'} <= 4*2^{-l}rho_d rho_d', sum <= 1/n+4R2^{-l} <= sigma^2/64, twice sigma/8. Kind (1): 2*2^{l/2}eps_1^{1/2}(alpha_i+beta_j), total 4l2^{l/2}eps_1^{1/2} = sigma/8. Kind (2): N < 2K^2R by the sum of nu_r,
  N >= 2K^2R by 2N-K(2K-1)R >= N, total 4lK^2R eta_1 = sigma/16. Kind (3): 4K2^{-(i'-i)}alpha_i beta_{i+o}, sum 2hK/n+16K2^{-h}/4 <= (sigma/16l)^2, total sigma/8. Sum 9 sigma/16 < sigma. eps_1 depends on R, sigma only; h and n_1 on K. Correct.

### Section 4 (Theorem 1.2) - derived again
- (a): #F < 2M, s <= 1+(2M)^2R/n = 1+4M^2R/n; both cases s <= 1, s > 1 of (4.3) correct; 2 sigma = beta_0/4; contradiction for large n. eps_0 = eps_1(R, beta(m/2)/8) does not depend on K. Correct.
- (c): kinds of pairs in S x T complete; (4.7) correct; rho(S) >= theta^2 > theta^2/2; removal of r != r_0 with w_r >= eta: at most R elements c, coefficient <= R/n, fewer than 2M such r; H has at most D_0+1 dyadic intervals, norm <= 9; if w_{r_0} < eta, r_0 is removed in (i), which does no harm. The constants
  theta, tau_*, sigma, K, eta, M are chosen before n; side, r_0, S, I may depend on n. Step 2 correct. Reflection for each n and j: rho(C_j) does not change. Correct.

### Section 6 (Theorem 1.6) - derived again
- Lemma 2.2(a) with the factors zeta; (6.2); |z+z'| >= (|z|+|z'|)cos(psi/2): difference (|z|-|z'|)^2 sin^2(psi/2), correct; angle <= pi/L, factor 1/cos(pi/2L) <= 2; int Y <= kappa_L+2L delta_n; (Im V)^2 <= 2|V|(Y+|w|) <= (1+2Y)(Y+|w|); H = w-2i Im V; ||H|| <= 1/2+sqrt2(1/2+delta_n) < 2.
  Order: L first, then n. Correct. Corollary 1.7: potentials checked in all four cases.

### Build and programs
- main.tex compiled in a scratch directory (four runs): 13 pages, no error, no undefined reference, no overfull or underfull box; the text of the PDF in the repository is identical with my build. pdfauthor "Curated by Paata Ivanisvili".
- Own programs: Proposition 7.2(a) for 16 pairs (L,V), 2 <= L <= 7: generic choice found at once, R(A) = R(B) = 1, the popular differences have exactly V representations, all others one. Lemma 2.4 on 20000 random sets, potentials of Corollary 1.7 for t <= 11 blocks and both starts, inequality of Step 2 in Section 6: no counterexample.

### Section 5 (corollaries of Theorem 1.2) - derived again
- 1.3: eps(K') = R+1 for K' < 2K, 4Q/K' for K' >= 2K: at least half of the nu_r pairs lie in P, (n/K')*2*Q*2n. Correct. 1.4: correct for nonempty blocks (index larger => c < d); see issue 1. 1.5: sum nu(nu-1) <= R^2*(eps_0/2R^2)n^2, nu^2 <= 2nu(nu-1), K^2 >= n_0. Correct.
- 1.8: (a) correct. (b) negation and choice of the sign correct; eps_l(K) nonincreasing in K, zero for K^2 > max #; sup_l eps_l(K) -> 0 because for each i only finitely many l are exceptional. Correct.

### Section 7 - derived again
- 7.1: (a) Q = 1, J = 2; (b) r+s is a difference in Gamma, at most R representations for r != -s; (c) 2J pieces, D_0 = JD, eps = 0 for K > JR: correct. The remarks after the proof (three sets, D = 0, max{R,K}; two sets, D = 1) are correct.
- 7.2(a): number of equations (LV^2)^4 < H, each excludes at most 1/H; comparison of the linear forms correct, also L = 2. (b) forest, Q = 1; Corollary 1.7 with one-point blocks: correct. (c)(i) at most J^2D exceptional i, L-1-J^2D >= J(J^2D+1), a run of J consecutive i, direction -r_i(v) = x_i-x_{i+1}, j <= j' correct;
  (ii), (iii) correct (L >= 4 is used for (B,A)); (iv) correct for its hypothesis; (v) x_1(z) <= H, cos >= 1/2 for |x| <= 1/(6H), V <= 2e alpha(2+log 3H): correct.

### Comparison with the sheet N132, items (xx)-(xxiii)
(xx) = Theorem 1.2, (xxi) = Corollaries 1.3-1.5, (xxii) = Theorem 1.6 and Corollary 1.7, (xxiii) = Corollary 1.8: same hypotheses, same dependence of the constants. The outlines of the proofs and the paragraph "What remains open" are correct. In (xi)(b) of the sheet the condition N_{j+1} >= (2D+2)N_j is
present, so issue 4 does not concern the sheet. The example with sets in F_p^4 (R <= 6, K = 4): label set and bounds 2 and 4 confirmed by brute force for p = 5, 7, 11, 13, 17. The sheet compiles (18 pages).

## Issues: necessary changes (all old texts occur exactly once in main.tex; the changed file compiles)

**1. minor (must be fixed)** - Section 1.2, line 109, definition of "consecutive blocks" (used in Corollary 1.4).
The definition does not exclude empty blocks. With empty blocks the proof of Corollary 1.4 fails, and the corollary would answer the open question: for finite disjoint A, B take one cluster A u B with I_1 = A, I_2 = I_3 = empty, I_4 = B (J = 4); all conditions are satisfied vacuously, no r has a representation in different clusters, and the corollary would bound C(E, A u B) for every pair. The proof uses that a larger index means larger elements. (Corollary 1.7 is not affected.)
Old text:
```latex
if it is their disjoint union and every element of $I_i$ is smaller than every element of $I_{i+1}$ for $1\le i<t$.
```
New text:
```latex
if these sets are nonempty, $\Lambda'$ is their disjoint union, and every element of $I_i$ is smaller than every element of $I_{i+1}$ for $1\le i<t$.
```

**2. minor** - Theorem 1.2(c), line 92.
The proof (heredity in Section 4.2), the proof of Corollary 1.4 and the proof of Proposition 7.1(c) use pieces C_j that can be empty; a partition usually has nonempty parts, and for an empty C_j the set D_j is not defined.
Old text:
```latex
be a partition such that every $C_j$ is contained in $A$ or in $B$, and let $D_j$ be the union of all $C_i$ with $i>j$ that lie in the other one of the two sets than $C_j$.
```
New text:
```latex
be a disjoint union, where some of the sets may be empty, such that every $C_j$ is contained in $A$ or in $B$, and let $D_j$ be the union of all $C_i$ with $i>j$ that lie in the other one of the two sets than $C_j$ (and $D_j=\emptyset$ if $C_j=\emptyset$).
```

**3. minor** - Proposition 7.2(c), line 517.
New parameter j_0 for issue 4.
Old text:
```latex
\item[(c)] Let $J,D,d,K,R'\in\N$, $\alpha>0$
```
New text:
```latex
\item[(c)] Let $J,D,d,K,R',j_0\in\N$, $\alpha>0$
```

**4. minor** - Proposition 7.2(c)(iv), line 522.
After the proof the paper says that the hypotheses of [Iv2, Theorem 4] are not satisfied with bounded parameters. But parts (b), (c) of that theorem do not assume N_{j+1} >= (2D+2)N_j for all j; their growth conditions give this only for large j. So (iv) as printed does not cover them.
Old text:
```latex
for some positive integers $N_j$ with $N_{j+1}\ge(2D+2)N_j$;
```
New text:
```latex
for some positive integers $N_1<N_2<\cdots$ with $N_{j+1}\ge(2D+2)N_j$ for all $j\ge j_0$;
```

**5. minor** - proof of Proposition 7.2(c)(iv), line 552.
Proof of the new form of (iv).
Old text:
```latex
(iv) We count the elements of $s+\Sigma$ in $[1,H]$. Let two of them have the digits $(k_j)$ and $(k_j')$, and let $j$ be the largest index with $k_j\ne k'_j$. Since $\sum_{i<j}N_i\le\frac{N_j}{2D+1}$, the modulus of their difference is at least $N_j-2D\sum_{i<j}N_i\ge\frac{N_j}{2D+1}$.
```
New text:
```latex
(iv) We count the elements of $s+\Sigma$ in $[1,H]$. There are at most $(2D+1)^{j_0}$ possibilities for the digits $k_j$ with $j<j_0$; we fix one of them. Let two elements with these first digits have the digits $(k_j)$ and $(k_j')$, and let $j\ge j_0$ be the largest index with $k_j\ne k'_j$. Since $\sum_{j_0\le i<j}N_i\le\frac{N_j}{2D+1}$, the modulus of their difference is at least $N_j-2D\sum_{j_0\le i<j}N_i\ge\frac{N_j}{2D+1}$.
```

**6. minor** - the same proof, line 552, end.
The same.
Old text:
```latex
At most $h=1+\log_2((2D+1)H)$ indices remain. So there are at most $(1+2Dh)^d$ such elements. But the $V^2$ numbers $x_1(z)$ are in $[1,H]$, and $H=(LV^2)^4+1$. So $V^2\le(1+2Dh)^d$, which is false for large $V$.
```
New text:
```latex
At most $h=1+\log_2((2D+1)H)$ indices $j\ge j_0$ remain. So there are at most $(2D+1)^{j_0}(1+2Dh)^d$ elements of $s+\Sigma$ in $[1,H]$. But the $V^2$ numbers $x_1(z)$ are in $[1,H]$, and $H=(LV^2)^4+1$. So $V^2\le(2D+1)^{j_0}(1+2Dh)^d$, which is false for large $V$.
```

**7. minor** - end of Section 7, line 557.
[Iv3, Theorem 1.2(b)] has no hypothesis on the pair, only on E; it applies to these pairs with bounded parameters (as [Iv2, Theorem 1] and [Iv1, Theorem 1.5] do). Only part (a) belongs to this list. The link between [Iv2, Theorem 4] and (iv) has to be stated.
Old text:
```latex
\cite[Theorems~4, 5]{Iv2}, \cite[Theorems~1.1, 1.2]{Iv3} and \cite[Theorem~1.1]{Iv4} are not satisfied with bounded parameters. By (a)
```
New text:
```latex
\cite[Theorems~4, 5]{Iv2}, \cite[Theorems~1.1, 1.2(a)]{Iv3} and \cite[Theorem~1.1]{Iv4} are not satisfied with bounded parameters. (In \cite[Theorem~4(a)]{Iv2} we may assume that $Q\ge2D+2$. The growth conditions in parts (b) and (c) of that theorem give $N_{j+1}\ge(2D+2)N_j$ for all $j\ge j_0$; in (c) the index $j_0$ depends only on the parameters named there, in (b) it depends on the sequence.) The theorems that hold for all pairs with $R(A),R(B)\le R$ apply, but they restrict the set $E$. By (a)
```

**8. minor** - Section 1.3, line 156, last sentence.
"the earlier theorems just quoted" include results for all pairs ([Iv2, Theorem 1], [Iv1, Theorem 1.5], [Iv3, Theorem 1.2(b)]) and [Iv4, Theorem 1.3]; their parameters are bounded for these pairs (R = 1), but they restrict E.
Old text:
```latex
while in the hypotheses of the earlier theorems just quoted the parameters are unbounded.
```
New text:
```latex
while the earlier theorems just quoted give no such bound: either they restrict the set $E$, or their parameters are unbounded for these pairs.
```

**9. minor** - Section 1.4, line 165.
In this step one negative frequency r_0 always remains, so Jensen's inequality alone (D = 0) is never enough; and the argument with S = A gives only rho(A) -> 0, not yet a contradiction (see (4.4)).
Old text:
```latex
This contradicts Jensen's inequality, or its version for few dyadic intervals from \cite{Iv4}. Hence no $r<0$ has a large weight, and the same argument with $S=A$ gives a contradiction.
```
New text:
```latex
This contradicts the version of Jensen's inequality for few dyadic intervals from \cite{Iv4}. Hence no $r<0$ has a large weight, and the same argument with $S=A$ gives $\sum_{a\in A}\rho(a,a)\to0$. Then $\sum_{b\in B}\rho(b,b)\to0$ in the same way, but the two sums add up to $1$.
```

**10. cosmetic** - Section 1.4, line 163.
The bounds hold in the sense of L^2, not at every point.
Old text:
```latex
we have $|g|\le\frac12+o(1)$ on $\T$ and $g=-\frac12+o(1)$ on $E$ as $n\to\infty$, and
```
New text:
```latex
we have $|g|\le\frac12+o(1)$ on $\T$ and $g=-\frac12+o(1)$ on $E$ as $n\to\infty$, with errors that are small in $L^2$, and
```

**11. cosmetic** - Section 1.4, line 167.
The pairs outside of Q are missing.
Old text:
```latex
but $g=U+V$, where $U$ contains the frequencies $r>0$ and $V$ those with $r<0$, becomes $e^{i\vartheta}U+V$.
```
New text:
```latex
but $g=U+V+o(1)$, where $U$ contains the frequencies $r>0$ and $V$ those with $r<0$ that come from $\cQ$, becomes $e^{i\vartheta}U+V+o(1)$.
```

**12. cosmetic** - Section 1.5, line 170.
Families covered by the earlier results of Section 1.3 do not remain either (the sheet says this correctly).
Old text:
```latex
and that are not covered by Theorem~\ref{thm:W}.
```
New text:
```latex
and that are covered neither by Theorem~\ref{thm:W} nor by the results quoted in Section~\ref{ss:known}.
```

**13. cosmetic** - Section 7, line 503.
Some earlier results do apply, but only for restricted E (see issue 8).
Old text:
```latex
Now we describe pairs to which the new results apply, but not the earlier ones.
```
New text:
```latex
Now we describe pairs for which the new results, but not the earlier ones, give one bound for all sets of positive measure.
```

**Sheet.** S1 (line 487, as issue 1): "each of which consists of at most $J$ consecutive blocks" -> "each of which consists of at most $J$ consecutive nonempty blocks". S2 (line 479, as issue 2): "be a partition such that every $C_j$" -> "be a disjoint union (empty sets are allowed) such that every $C_j$".
After the merger: "version~1.0, paper audits pending" and the sentence on the generic choice ("checked by the writer only") are out of date; I derived it again and checked it by computer.

## Optional improvements
1. Abstract: "A special case are pairs whose ..." -> "A special case is that of pairs whose ...".
2. Section 1.1: "Zygmund \cite{Zyg} proved" -> add "; see also \cite[\S3.4]{N93}" (the general form with R < infinity is quoted from there, as the first paper says).
3. Section 1.5: "by \cite[Section~8]{Iv4}" -> "by the proof of \cite[Theorem~8.1]{Iv4}".
4. Section 1.5: add that for fixed K the r with nu_r < K contribute at most Kn^2/(p-1), and that nu_r <= p-1 = n/p; so the example violates E(Z,K,1/9) for large p.
5. Proposition 7.1(c): say that D >= 0 is an integer.

## Not checked
Texts of Zygmund, Nazarov 1993, Mikheev and Hare (not reachable or not opened); the theorems of the four earlier papers were compared as statements, and the proofs of Lemmas 2.1, 2.2, 4.1 and 4.2 of the fourth paper were read again (no gap).

Finished: Wed Dec 30 01:07:09 AM PST 2026
