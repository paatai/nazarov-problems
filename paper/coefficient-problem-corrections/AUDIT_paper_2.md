Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/coefficient-problem-corrections/main.tex, md5 f1b4f29cc23fbd0a0829a866453f55f4 (commit 50bea60e9), and main.pdf, 10 pages; sheets N141 (md5 88fcd953…) and N142 (md5 e05b3ab1…). Started 2026-12-30 03:36 PT, finished 2026-12-30 04:02 PT. The report of the other auditor was not opened.

All theorems, propositions and lemmas are true as printed, and all proofs are complete. No fatal and no major issue. Three minor and two cosmetic issues in the paper, all in the abstract, in the introduction and in the hypothesis of Proposition 6(b). Three minor and two cosmetic issues on the sheet N141; none on N142. All replacement texts are written out, each old text occurs exactly once, and paper and sheet compile with them (10 and 23 pages, no undefined references).

# N141, N142, paper audit 2 of 2: "The method of successive corrections in the coefficient problem"

## 1. Statements

| statement | verdict | what I did |
|---|---|---|
| Lemma 2.1 | VALID | derived again |
| Lemma 2.2 (point 3 of STATUS.md) | VALID | value eta^2 r^2 and slope -r at r from both sides; stop condition (1-eta^2)r >= 1-3 eta^2; (2.1), (2.2) with G convex; at most 8 eta^-4 rho^-1/2 moves, cost sqrt(32) <= 6. Tested against optimized opponents, real and complex, also non-collinear answers |
| Theorem 1(a) | VALID | rho_* = 2^50 eta^10, cost 10 t_0 + 6 t_0, 6/ln(3/2) = 14.80 < 15; the bound for the number of steps (the integer I) also computed for a range of m |
| Corollary 2 | VALID | 80 sqrt 2 = 113.2 <= 120 |
| Theorem 1(b), Lemma 3.1 (point 2) | VALID | every step of 3.1-3.6: at most two active levels, existence of H_k and Q_k, price 0.1+0.82, (3.4), (3.6), induction (3.7), (3.8), choice of K, exponent 1/20.9 > 1/24, small m. Section 3.4 carried out by a program on 111,000 critical states: no violation |
| Theorem 3(a), (b) (point 1; new text of the integrator) | VALID | the answers (4.1), complex scalars, start with 12 moves in both parts, tail (4.2), limit in X, 1.1*12/ln(3/2) = 32.6 < 33, order of the constants. The conditions "eta small" need eta < 3*10^-4 |
| Theorem 3, remark on the second question | VALID | (1.2) with c = 1/C_0 follows for finite and then for all b |
| Theorem 4 (point 4) | VALID | (5.2) by induction, W = rho_{i-1}, k <= log*(m)+1 also for m = 1; recursion also computed |
| Proposition 5 (point 5) | VALID | duality, truncation, entropy, all signs on D, Step 5; Theorem 1 of [MV] compared with the source: exact, same definition of t-shattered |
| Proposition 6(a) | VALID | |
| Proposition 6(b) | VALID, hypothesis too strong for its use | issue 1 |
| Abstract, Sections 1.1-1.5 | VALID WITH FIX | issues 1-5 |

Point 6 of STATUS.md: yes, the text says clearly that Theorem 1(b) is about the method and not about L(V); one sentence goes too far in another direction, see issue 2.

## 2. Issues of the paper (old text, new text)

**Issue 1. Minor (a conclusion does not follow from the statement as printed).** Place: Proposition 6(b), line 127; the sentence after it, line 133; its proof, line 413; last sentence of the abstract.

The hypothesis asks for bodies V^(n) for *every* n >= 1 with ln(e m_n) <= A^n. For n = 1 this forces A >= ln(e m_1). For the n-fold composition of a body in R^m with itself, the case that the abstract speaks about, it means A >= 1+ln m, and then the conclusion L(V_0) <= A q^-6/kappa is not better than the known bound. The proof needs only infinitely many n; then A = 2 (even every A > 1) is possible for every m, because 1+n ln m <= 2^n for large n. So one word repairs the statement, the abstract and the sentence after the proposition.

Old (1): `Suppose that for every $n\ge1$ there is a body $V^{(n)}$ in the unit ball of $\R^{m_n}$ with`

New (1): `Suppose that for infinitely many $n$ there is a body $V^{(n)}$ in the unit ball of $\R^{m_n}$ with`

Old (2):
```latex
So \eqref{eq:Q} would follow if for every $V_0$ such bodies exist with $q,\kappa,\alpha,A$ that depend only on $d(V_0)$.
```
New (2):
```latex
So \eqref{eq:Q} would follow if for every $V_0$ such bodies exist with $q,\kappa,\alpha,A$ that depend only on $d(V_0)$. (For an $n$-fold composition of a body in $\R^m$ with itself $\ln(em_n)=1+n\ln m\le2^n$ for all large $n$, so $A=2$ is possible for every $m$.)
```
Old (3): `for all $n$. Take $n$-th roots and let $n\to\infty$.`

New (3): `for infinitely many $n$. Take $n$-th roots and let $n\to\infty$.`

**Issue 2. Minor (the introduction claims more than Theorem 1(b)).** Place: Section 1.2, line 86, and Section 1.5, line 136.

"No refinement of the method that uses only (1.4) can remove the dependence on m" is not proved. The game allows only xi+u and xi-u, and the sign is chosen before the next vector is named. A body also allows su with |s| < 1, and the signs may be chosen after several answers (as in Bang's method); both use only (1.4). The opponent of Section 3 does not cover the first case: let k be a low level, 2 rho_k the mass at x = 0, and beta = t_k/s there with s < lambda/2; the sets H_k (|u_j| = |x_j|, |x_j| near t_{k+1}) do not help, since |x_j|(1-s) > t_k, and n_k falls to 0 (program multiples.py).

Old (1):
```latex
and no refinement of the method that uses only \eqref{eq:answer} can remove the dependence on $m$. This is a statement about the method and not about $L(V)$.
```
New (1):
```latex
and no choice of the vectors $\beta$ and of the signs in the game can remove the dependence on $m$. This is a statement about the method and not about $L(V)$. A body also allows two things that are not moves of the game: one may add a multiple $su$ with $|s|<1$, because $V$ is convex, and one may ask for several answers before one chooses their signs. Theorem~\ref{t:game}(b) does not say whether this helps.
```
Old (2):
```latex
To prove \eqref{eq:Q} one has to use more of $V$, for example the convexity for several vectors that belong to the same $b$, or the fact that the answers of $V$ do not depend on the current vector.
```
New (2):
```latex
To prove \eqref{eq:Q} one has to leave the game and to use more of $V$, for example the convexity (multiples of an answer, or combinations of several answers to the same $b$), or the fact that the answers of $V$ do not depend on the current vector, so that the signs can be chosen after several answers.
```

**Issue 3. Minor (hypotheses are missing in the abstract).** The upper bounds are proved for eta <= 2^-25 and eps <= 2^-51. Without "small" the second one is false: for m = 1 and V = [-d,d] we have L(V) = 1/d, while the right side is C.

Old (1): `We describe the method by a game and show that its cost is between`

New (1): `We describe the method by a game and show that for small $\eta$ its cost is between`

Old (2): `if $d(V)\ge1-\eps$, and a version for all real and complex Banach spaces`

New (2): `if $d(V)\ge1-\eps$ with a small $\eps$, and a version for all real and complex Banach spaces`

**Issue 4. Cosmetic.** Abstract: without a bound for the vectors the sentence on log* says nothing.

Old: `can be reached with $\log^*(m)+1$ vectors in place of one.`

New: `can be reached with $\log^*(m)+1$ vectors of a fixed multiple of $V$ in place of one.`

**Issue 5. Cosmetic.** Section 1.1, definition of L(V): the inner set is empty for some V with d(V) = 0, and the maximum over a needs a proof (the older papers write sup and min of the empty set = infinity).

Old: `L(V)=\max_a\min\{\lambda\ge0:` and `where $a$ and $b$ run through the unit vectors with nonnegative entries.`

New: `L(V)=\sup_a\min\{\lambda\ge0:` and `where $a$ and $b$ run through the unit vectors with nonnegative entries, and $\min\emptyset=\infty$.`


## 3. The sheets

**N141, items (xx)-(xxiii), (xix), the head, "Open", ideas of the proofs: correct, with these exceptions.**

**Issue S1. Minor (the same as issue 1).** Item (xxiii).

Old: `there are for all $n$ bodies $K^{(n)}\subset B_2^{m_n}$ with`

New: `there are for infinitely many $n$ bodies $K^{(n)}\subset B_2^{m_n}$ with`

**Issue S2. Minor (the same as issue 2).** Paragraph "Open", after "compare (x), (xix) and (xx)". Item (xx) itself is worded correctly.

Old:
```latex
For these bodies a proof has to use more of $K$ than the sizes of the answers to single vectors $b$, and a counterexample
```
New:
```latex
For these bodies the corrections in (xx) alone are not enough: a proof has to use more of $K$, for example multiples or combinations of the answers, or signs that are chosen after several answers; and a counterexample
```
**Issue S3. Minor (a pointer that became wrong).** End of "Proof of the first statement of (xix), main steps", line 374. The new draft now stands first in the list of papers, and its Section 5 is about log*. The proof is in Section 5 of the paper coefficient-problem-reduction.

Old: `in Section~5 of the first paper named below.`

New: `in Section~5 of the paper \texttt{coefficient-problem-reduction} named below.`

**Issue S4. Cosmetic.** Ideas for (xx). In the proof of the paper the price is 0.92 of the allowed error, and the potential is determined only together with its smoothness.

Old (1): `The energy that he needs for this is a small part of the error`

New (1): `The energy that he needs for this is a part of the error`

Old (2): `let $\varphi$ be the even function with $\varphi`

New (2): `let $\varphi$ be the even continuously differentiable function with $\varphi`

**Issue S5. Cosmetic.** Item (xx): the game with the uniform weights 1/m describes the flat target only.

Old: `All procedures of this kind are strategies in the following game.`

New: `For the target $a_j=m^{-1/2}$ all procedures of this kind are strategies in the following game.`

**N142, item (xv), the head and "Open": correct.** Item (xv) is Theorem 3(b) with C = 66; if the sum is only finite, scaling gives the statement (even for arbitrary z_j).

*For the merger:* the lines "version~1.0, 10~pp.; draft, two paper audits pending" stand on both sheets (N141 line 399, N142 line 166).

## 4. Optional improvements

1. *Section 1.2.* [RED, Section 1.4] says that no lower bound is known for the corrections of its Theorem 8 and that it is open whether they can give a bounded L(V). One can add after Theorem 1: "This answers a question that was left open in \cite[Section~1.4]{RED}."
2. *Theorem 3, exponents.* Take f with sum b_j|x_j(f)| >= (1-1.1 eps)|b|^2 in place of (1-2 eps)|b|^2. Then eta^2 = 2.2 eps, sigma = 6.6 eps and 1.1*6.6/ln(3/2) = 17.91, so 18 eps and 36 eps are possible in place of 33 eps and 66 eps, with no other change.
3. *Theorem 4.* The proof uses only [MM, Theorem 2]. So it holds for m functionals on every real or complex Banach space with (1.1) and (1.2), with F^1, ..., F^k in X, |F^1| <= C(c,delta), |F^i| <= delta 2^-i. The head of the sheet N141 speaks of "elements of X" already; one sentence in the paper would cover it.
4. *Multiples su.* I expect that Theorem 1(b) stays true, with a smaller constant than 1/24, if the solver may use su with |s| <= 1 (heuristic: sets H_k for every dyadic size of s, whose prices form a geometric series, a smoothed corner of f_k, and positions spread evenly near the levels). With a proof the first half of the old sentence in issue 2 would be right.
5. *Section 3.4(a).* Reason for the rounding: "(note that rho_k m >= rho_0 m >= m^{2/3} >= 1)".
6. *Credits.* Next to [Sp] one can name I. Bárány, On a class of balancing games, J. Combin. Theory Ser. A 26 (1979), no. 2, 115-126.
7. *Sheet N142, "Open".* The exponent 2+4 log_2 C_0 can be replaced by C eps if C_0 <= 1/(1-eps), eps small, by (xv).

## 5. References and formal points

| reference | checked how | result |
|---|---|---|
| [RED] Theorems 2, 8, Proposition 9 | final version 1.1 in the repository | quoted correctly |
| [MM] Theorem 2, Corollary 4 | final version 1.1 | quoted correctly; not proved again |
| [CPB] Theorems 1, 8 | final version 2.1 | quoted correctly (exponents, bounds, shifts z_j) |
| [Na] | text not reachable today; compared with the verbatim copy in catalog/papers/P014.md | the quotation is exact, Part 1 is right |
| [MV] Theorem 1 | arXiv math/0203275 | exact |
| [Sp] | Crossref; description of the game in Bárány, arXiv:2412.08238 | correct |
| [Bang], [El], [Ta] | Crossref, texts not opened | data correct |

A short search (balancing games, plank problems, online vector balancing) found no game with approximate answers. First page and pdfauthor, acknowledgments sentence, no company or product names elsewhere, no e-mail addresses, all labels and citations defined: in order. My build gives the same text as main.pdf.

## 6. Own computations (n141B_AUDIT_paper_2_code/)

- fine_step.py: Lemma 2.2 for eta = 1/8, 1/12, 1/20, real and complex, against answers optimized by a Lagrange multiplier: the mean of P falls by at least 0.24 ||beta||^2 (needed: 0.125), also if 95 % of the mass below 1 lies in the zone [r,1], where the opponent is strongest; cost and number of moves far below the bounds.
- one_move.py: Section 3.4 for divisible masses, eta = 0.5, 0.3, 0.1, up to 4 critical levels (rho_K = lambda/20, so that all levels can be critical): in 111,000 moves H_k and Q_k always exist, the price is at most 0.80 eta^2 b^2, (3.4) and (3.6) hold.
- constants.py: all numerical constants, and the recursion (5.2) for kappa from 1 to 10^-60. multiples.py: the example in issue 2.

These programs test single inequalities; no proof depends on them.

## Log
- 03:36 PT: rules, STATUS.md, paper read; Sections 2 to 7 derived on the way.
- 03:41 PT: quoted papers compared; target folders 8 and 9 read (constructor, hostile audit, blind text, second reading). The proofs of Sections 3, 5, 6 are those of the blind text; Section 4 is new and correct.
- 03:45 to 03:52 PT: sources, programs. First version of one_move.py produced no critical states (with rho_K = 1/2 the top levels cannot be critical); repaired with a small rho_K. The first example in multiples.py was not a low level; repaired with s = lambda/10.
- 03:52 to 03:58 PT: sheets, pointers, replacement texts compiled.
- 04:02 PT: harder states for Lemma 2.2 tested; report finished.
