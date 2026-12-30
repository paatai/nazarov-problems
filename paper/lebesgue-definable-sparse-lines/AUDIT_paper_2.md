Curated by Paata Ivanisvili

# N223: paper audit 2 of "Lebesgue constants of definable sets, and of lattice sets with few points on short lines"

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 1. Cosmetic: 4. No theorem, constant or proof changes. The parts without a second reader (**Theorem 7.1, Corollary 7.2, last paragraph of Section 7, Corollary 1.3 with its two remarks**) are correct, except for one half-sentence after Corollary 1.3 (issue 1).

- File read: `paper/lebesgue-definable-sparse-lines/main.tex`, md5 `a2d2cbc834c02d2c6876a71b33a2d642`, commit 839ebf735; `main.pdf`, 13 pages. Equation numbers as in the PDF, line numbers as in main.tex.
- Audit: 30 December 2026, 00:23 PT to 00:37 PT. I had no part in N223 before. The report of the other auditor was not opened. The records of the target were read after my own derivation.
- All replacement texts were built together: 13 pages, no errors, no undefined references, no overfull boxes.

## 1. Statements

| Statement | Result | What was recomputed |
|---|---|---|
| Theorem 1.1, (2.1)-(2.3) | VALID | layers at distance > R from the surface (1-0.88R < 0 for R >= 2); factor abs(sin 4 pi R xi_n) <= (4 pi R abs(xi_n))^(1/2) removes xi_n; no dependence on b; issue 4 |
| Lemmas 2.1, 2.2, Theorem 1.2 | VALID | segment avoiding Z (image of Z x [1,oo) has dimension <= n-1); no jump point: contradiction to boundedness; (4n)^(-n) c_1(n) |
| Corollary 1.3 | VALID | W in cl P and P in W, because a ball in W\P or P\W has dimension n |
| remarks after Corollary 1.3 | VALID WITH FIX | issues 1, 2; cusps: w'' = e^(-1/tau)/tau^3 > 0, finitely many at positive distance |
| Lemmas 3.1-3.4, (3.1)-(3.5) | VALID | 1/31 <= 0.24; 0.03 <= 0.12; also numerically |
| Theorem 1.4 | VALID | gain c_1 (alpha/8) ln X - C_1; norm(G_y)^2 <= X^(-1+alpha); other rows <= 1; c_2 C^2 >= 2 |
| Corollary 1.5, Theorem 1.6, example of ramps | VALID | 6N^(3/2) <= (3N^2)^(4/5); optional (a) |
| Theorem 1.7, (5.1)-(5.4), Remark 5.1 | VALID | weights 1/4+1/4; 1/(32e) in (3.1), equality in (3.2); exponent -eps/8 in (5.4) |
| Lemma 6.1 | VALID | N/(4m) >= 1+2/m for N/m >= 16; also numerically |
| Corollaries 1.8, 1.9 | VALID | X^(1-alpha) M^(1-beta) >= N^2 X^(-3 eps/4)/(15C); 5C N^2 X^(-2 eps) |
| Corollary 1.10 | VALID | (2 kappa)^(-1/2) >= 2K/c |
| Theorem 7.1, (7.1) | VALID | rho^(1/2) >= 64 Lambda, kappa_i >= 0.992, eta_i <= k_i^(-1/2)/(80 Lambda); (3.1): 1/80; (3.2): 1/150 <= 0.0306; ln rho <= 13 ln(2 Lambda); (7.1) is used only at k = k_1,...,k_J |
| Corollary 7.2, last paragraph | VALID | 75C^2 <= X^(eps/4); c' depends on c_0, eps only; N_0 does not depend on e |
| Sections 1.4-1.6 (equivalence, examples, literature) | VALID WITH FIX | issue 3 |

## 2. Issues of the paper, with replacement texts

**1. Minor. Line 97, Podkorytov's set: "it is not definable in any o-minimal structure" is not proved and, for sets of this kind, false in this generality.** The corollary concerns o-minimal expansions of the *real field*. There are o-minimal structures on (R,<) without multiplication. Example: let E be compact, convex and symmetric in both coordinate directions, with x-range [9,11] and y-range [19,21]. Its boundary function maps [10,11] strictly decreasingly onto [20,21]. An increasing homeomorphism h of R, chosen on the four half-ranges one after the other, makes this function and the two reflections affine. So h x h maps E to a tilted square, and (R,<,E) is isomorphic to a structure of semilinear sets, hence o-minimal; E may have infinitely many sides. *Old:* `By the corollary it is not definable in any o-minimal structure.` *New:*

```latex
By the corollary it is not definable in any o-minimal expansion of the real field.
```

**2. Cosmetic. Line 97, credit for closed polyhedra.** The conclusion "no growth between ln^n N and N^(1/2)" needs both bounds for closed polyhedra that need not be convex. According to the sheet, [Bai] has the upper bound for all closed polyhedra, but the lower bound only for convex ones. *Old:* `For closed polyhedra the Lebesgue constants have the order $\ln^nN$ \cite{Be,Bai}, \cite[(6.1)]{Li}.` *New:*

```latex
For closed polyhedra with interior points the Lebesgue constants have the order $\ln^nN$: see \cite{Be,Bai} and \cite[(6.1)]{Li} for the upper bound, and \cite[Theorem~1.7(1)]{I} for the lower bound, which is needed here also for polyhedra that are not convex.
```

**3. Cosmetic. Line 160: "A stronger statement ... is Corollary 7.2" without a reason.** The two corollaries have different sets E, H and different hypotheses, and Corollary 7.2 says nothing for Lambda > N^(c'). I checked the comparison: with s < N/m the set E of 7.2 is contained in that of 1.10, its H is larger, so its k-th element is not lower; for k above the old |H| use the total number of lines. *Old:* `A stronger statement for $R\subset[-CN,CN]^2$ is Corollary~\ref{c:lines2}.` *New:*

```latex
For $R\subset[-CN,CN]^2$ and $\Lambda\le N^{c'}$ with a small $c'>0$ Corollary~\ref{c:lines2} is stronger: if the hypothesis of $(a)$ below holds with $\Lambda$, then the hypothesis of Corollary~\ref{c:lines2} holds with $\max(\Lambda,15C)$, because $R$ meets at most $5CmN$ of the lines $\ell_j$ and $\abs H\ge mN/3$ (Lemma~\ref{l:longlines}).
```

**4. Cosmetic. Line 202.** The test is quoted from a text on smooth phases; here g is only C^2. *Old:* `By the second derivative test of van der Corput \cite[Chapter~VIII, Section~1.2]{St} the integral` *New:* `By the second derivative test of van der Corput \cite[Chapter~VIII, Section~1.2]{St}, whose proof needs only a phase of class $C^2$, the integral`

**5. Cosmetic. Line 232.** "A definable set has finitely many components" is 4.3 (component theorem) in [DM]; 4.4 is the uniform bound on fibres. *Old:* `\cite[4.2, 4.4 and 4.7]{DM}` *New:* `\cite[4.2, 4.3 and 4.7]{DM}`

## 3. Optional improvements

(a) *Theorem 1.6, line 121:* the constant depends on eps only, because Corollary 1.5 has this property. `There are $c>0$ and $X_0$, which depend only on $\eps$ and $\kappa$, such that` -> `There are $c>0$, which depends only on $\eps$, and $X_0$, which depends on $\eps$ and $\kappa$, such that`

(b) *Line 188:* `This follows from the inverse theorem of Alsalem \cite{Als}, see` -> `This follows from the inverse theorem in the unrefereed preprint \cite{Als} of Alsalem, see`

(c) *Line 182, after* `more general results are in \cite{LRZ}.` *add:* `For convex sets in the plane there is a lower bound of this order without any smoothness, if the curvature radius of the boundary is positive on a set of directions of positive measure (Guti\'errez, see \cite[Theorem~1.4]{Li}).`

## 4. Sheet N223 (`problem.tex` of the same commit)

Read: header, items (v), (xvii)-(xix), proofs 15 and 16, "Still open", "What a counterexample must look like", credits. They agree with the paper. The sheet proves (xviii)(a) in another way (random classes and Hanson's inequality); I recomputed it: 4(XY)^(-3 eps/4), at most 3M_1 points in a class, delta/6, kappa/6, V >= half of its mean with probability >= kappa delta/144. Correct. (b): XY >= N^2 and N^(2-c_0 eps) <= (XY)^(1-c_0 eps/3). Correct.

- **S1. Minor, line 186 (as issue 1).** `a counterexample is not definable in any o-minimal structure` -> `a counterexample is not definable in any o-minimal expansion of the real field`
- **S2. Status, after both audits.** Line 180: `Besides him only the reader who wrote these items has checked it` -> `It was also checked by the reader who wrote these items and in the paper audit`; line 420: `draft, paper audit pending` -> new status.

## 5. Sources and formal points

- **Opened:** [Li] (p. 38 conjecture; Theorems 1.3, 1.4, 4.2, 6.1; (6.1)), [Ha] (Theorems 1.2, 1.3), [Pe] (Theorem 1.2 and the question of Gowers), [BG] (Lemma 2.1), [Als] (abstract), [Br1], [Br2] (hypotheses and theorems), [DM] (revised version of 2001, 4.2-4.7), [I] (version 4: Theorems 1.5, 1.7, 1.11, Section 1.4, definition of (N)), [G] (cusps). All are quoted correctly, apart from the issues above. The "other proofs" named in Section 1.5 are on record in the target folder.
- **Bibliographic data** of all journal references agree with Crossref ([Be], [St] not checked there).
- **Not opened:** [Bai], [Be], [Ko], [MPS], [LRZ], [Pi], [Po], [St], [Wi], [Yu]; used for classical facts or cited after [Li]. The remark on [Bai] in issue 2 is taken from the sheet.
- First page, pdfauthor and acknowledgment sentence as prescribed; no other product names, no e-mail addresses; 20 references, all cited; no undefined references.

## 6. Own numerical tests (own programs; evidence, not proof)

- *Lemmas 3.1, 3.2:* test function computed by FFT, conditions (3.1), (3.2) computed exactly. 28 configurations with 2 or 3 blocks, up to 16384 rows, amplitudes with heavy tails, and extra rows between and above the full ones as in Section 7 (Lambda = 2, 4). Smallest quotient (left side)/(main sum) = 0.992, needed 0.5; sup|F| <= 0.61, bound 2; c_y = 0 below the last block (1e-10). (A first series with k_1 = 1 was empty, because its blocks do not interact; it is not counted.)
- *Lemma 3.4:* 4 types of sets, up to 5000 points: (a) margin >= 2.0; (b) quotient <= 1.
- *Lemma 6.1:* 277 pairs (N, e), 16 <= N <= 700: no violation.
- *Theorem 1.1:* one arc of a circle, a chessboard pattern below it and a far rectangle: norm/N^(1/2) = 2.47, 2.73, 2.85, 2.86 for N = 50, 100, 200, 400.
