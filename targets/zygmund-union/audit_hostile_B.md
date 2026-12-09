# Hostile audit B — zygmund-union (N132): `constructor_B.md` and `code_B/`

Auditor role: hostile auditor B (protocol `targets/ROLES.md`). Audited version: `constructor_B.md` **version 3** (403 lines,
2026-12-09, about 10:25 UTC) and every script and output file in `code_B/`. Reference texts: the final paper
`paper/zygmund-union/main.tex` (read in full), and the earlier verified material `AUDIT.md`, `audit_hostile.md`,
`blind_reconstruction.md`. Line numbers "cB l." refer to `constructor_B.md`, "paper l." to `main.tex`. Scratch code and outputs are
in `code_hostile_B/`. All runs used `nice -n 10`, at most 2 threads, and `timeout 600`. AFAWCT = as far as we can tell.

**Status: COMPLETE.**

## 1. Summary

- **No fatal error and no serious error found.** Every claim tagged [proved] survives a line-by-line check of its inequalities,
  hypotheses and quantifiers. The required fixes are minor (§3): one citation (Missing Lemma A), one unsupported sentence (B5 item 4),
  and several overstatements in the numerics section (B7.2, B7.3, Outcome (v), ledger #13).
- **Lemma D is correct, and it changes the framing of the paper.** The paper calls the test case "the simplest case that we cannot
  decide" (paper l. 152) and "the simplest one that is not covered by Theorems 1.2, 1.3 and 1.5" (paper l. 552). By Lemma D, Question 9.1
  is *exactly* the $(R_1,R_2)=(1,2)$ case of (S): the displacement structure imposes no restriction. The undecided case that is
  genuinely smaller is two sets with $R\le1$. See §5.
- **Proposition F is correct, and its class is literally outside Theorem 1.5.** It is, however, a quantitative Fejér-type averaging
  lemma on top of Theorem 1.5 and Lemma 2.4. It says nothing about scales between $1/\operatorname{diam}\Lambda$ and $1$, where
  (S) is open. The constructor says this (cB l. 133–135).
- **Proposition C is correct and its certificate is rigorous.** (a) was re-proved by an independent brute force. (b) was re-certified
  with exact rational-plus-interval arithmetic. The witness, after explicit padding, is a genuine test-case pair. The extremal set is
  an arc, so (b) is an upper bound for the arc constant, which is inside the class of Theorem 1.5. It does not bear on the answer to
  Question 9.1, as the constructor says (cB l. 342).
- **Every rerun reproduces the numbers in the file**: `verify5.py`, `exp5.py` ($W=12$–$24$), `exp5r.py` ($W=64$, the certificate
  script), and `exp3.py` at $p=31$.

## 2. Verdicts

| Ledger # | Claim | Verdict | Findings |
|---|---|---|---|
| 1 | Lemma D: Question 9.1 ⇔ (S) on $\mathcal Z_1\times\mathcal Z_2$; the $R(B)\le1$ variant ⇔ two Sidon sets | **VALID** | m1 (cosmetic) |
| 2 | Lemma T (a) transference, (b) two-scale equivalence | **VALID** | m2 (cosmetic) |
| 3 | Independent-fibre model on $\mathbb T^2$ | **VALID** | — |
| 4 | Lemma B | **VALID** | m3 (cosmetic) |
| 5 | Corollary B (uniform counts on $\mathfrak B_{\rho,k}$) | **VALID** | m4 (wording) |
| 6 | Missing Lemma E; why the proof of Thm 1.5 does not give it | labelled [conjecture]/[failed]; the obstruction argument is plausible | — |
| 7 | Block structure (B4), consequences 1–2 | **VALID** | — |
| 8 | Missing Lemma A ⇔ Question 9.1 | **VALID WITH FIXES** | m5 (citation) |
| 9 | B5: energy, no $C_4$, cluster obstruction | **VALID**; item 4, last sentence, unsupported | m6 |
| 11 | Conjecture S$^+$, proved cases (i)–(iv) | **VALID** | — |
| 12–15 | Numerics B7.1–B7.4 | **VALID WITH FIXES** | m7, m8, m9 |
| 16 | Proposition C(a) | **VALID** (computer-assisted, re-proved independently) | — |
| 17 | Proposition C(b) | **VALID** (rigorous; witness checked) | m10 (cosmetic) |
| 18 | Proposition F | **VALID** | m11 (cosmetic), m12 (scope/credit) |
| — | Novelty of Lemma D and Proposition F | new AFAWCT; both elementary | §6 |

## 3. Findings by severity

**Fatal:** none. **Serious:** none.

**Minor** (each with location and fix):

- **m1 (Lemma D, cB l. 51).** "Choose $L>10(\max|A|+\max|B|+1)$": $L$ must be a positive integer, so that $-L8^j$ and $L^28^j$
  are in $\mathbb Z$. *Fix:* "choose an integer $L>\dots$".
- **m2 (Lemma T(a), cB l. 81).** "balanced base-$M$ digits" is not the right reason. *Fix:* if $n,n'\in\tilde\Lambda-\tilde\Lambda$ then
  $c=n-n'$ has $|c_j|\le2\max|n|_\infty<M$, and $\sum_jc_jM^{j-1}=0$ with all $|c_j|<M$ forces $c=0$ (look at the lowest nonzero digit
  modulo $M$).
- **m3 (Lemma B(b), cB l. 143).** If $\varepsilon>m$, then $\beta(m-\varepsilon)$ is evaluated outside $[0,1]$. The inequality is
  then trivially true, since $\beta(t)=t-\sin(\pi t)/\pi$ is increasing on $\mathbb R$ and negative for $t<0$. *Fix:* say so, or assume
  $\varepsilon\le m$.
- **m4 (Corollary B, cB l. 169–176).** (i) The box variant is correct with the *same* $L$, since $\varepsilon\le2k\rho/(\pi\sqrt L)$
  again, and with $N=2R(4kL+1)^\rho$. Only $\#\Delta$ is stated; state $N$. (ii) "These are the sets that §9 and §10 single out
  as necessary for a counterexample" misreads the paper. The paper says that a counterexample needs sets that are neither in
  $\mathcal A_k$ nor dilates of such sets (paper l. 564, l. 594); it does not single out $\mathfrak B_{\rho,k}$. *Fix:* "these sets
  satisfy the necessary condition of §9 and §10". (iii) "Equivalently: …" (cB l. 174) is the contrapositive of Lemma B(c) for an
  arbitrary $L$. It is more general than Corollary B, not equivalent to it. *Fix:* "More generally, by Lemma B: …".
- **m5 (Missing Lemma A ⇔ Question 9.1, cB l. 204).** "By Thm 1.7 and Lemma D this is *equivalent*" does not apply literally.
  Theorem 1.7 is a statement about the class $\mathcal Z_R\times\mathcal Z_R$, while Lemma D lands in $\mathcal Z_1\times\mathcal Z_2$,
  and (S) on $\mathcal Z_2\times\mathcal Z_2$ is stronger than (S) on $\mathcal Z_1\times\mathcal Z_2$. The equivalence is nevertheless
  true, because both directions of the proof of Theorem 1.7 work one pair at a time:
  - (a)⇒(c) (paper l. 530) uses only $C(E,\Lambda_1\cup\Lambda_2)\le\Phi$ for the given pair, $\Phi\ge1/m$, and Lemma 2.5.
  - (c)⇒(a) (paper l. 524–528) uses (c) for the given pair, Lemma 2.5 and Proposition 3.4.

  Since $|X_E|=(\sum_d|X^{(d)}|^2)^{1/2}$ (B4), Missing Lemma A is Theorem 1.7(c) restricted to test-case pairs, with $R=2$.
  *Fix:* "By the proof of Theorem 1.7, (a)⇔(c), which works for any family of pairs, this is equivalent …". Lemma D is not needed.
- **m6 (B5 item 4, cB l. 223).** "A complete bipartite heavy structure … is impossible: Sidon forces $\#(B_0-A_0)\gtrsim K^2/2$"
  has no proof and is false without size hypotheses: $\#A_0=\#B_0=1$ is such a structure whenever one heavy difference exists. What is
  true is the following. If $\#A_0\ge K$, $\#B_0=K$ and $A$ is Sidon, then the translates $b-A_0$ ($b\in B_0$) pairwise share at most
  one element, so $\#(B_0-A_0)\ge K^2/2$. With item 1 ($\#\{r:\rho_{12}(r)\ge K\}\le3N^2/K^2$) this excludes the structure only when
  $K^4>6N^2$. *Fix:* state the hypotheses and this conclusion, or drop the sentence. Item 4 is not in the ledger, so no ledger
  change is needed.
- **m7 (B7.2, cB l. 275 and l. 280; Outcome (v), cB l. 24–27; B7.6, cB l. 347; ledger #13).** The statements "At $k=1$ every
  minimizer found is a dilated arc … or a dilate of a few-arc set" and "The observed minima are within 1% of these values" hold for
  the *smallest value at each $p$*, not for every family. The $k=1$ rows of the exp3 outputs are:
  - `adv`, $p=53$: $\lambda_1=5.168\cdot10^{-3}$, 1272 arcs, started from `per293`;
  - `adv`, $p=101$: $3.248\cdot10^{-3}$, 2274 arcs, started from `per379`;
  - `adv`, $p=151$: $5.307\cdot10^{-3}$, 473 arcs, started from an arc;
  - `distinct`, $p=53$: $1.189\cdot10^{-3}$, 19% below $\mu_0(3)$.

  The first three are not within 1% of any $\mu_0(l)$. 1272 is not a multiple of 293 and 2274 is not a multiple of 379, and no check
  of dilation invariance was made. None of these is a counterexample, since all are $\ge1.19\cdot10^{-3}$. But "every small eigenvalue
  found is explained by a local cluster" is an interpretation that was not checked row by row. *Fix:* restrict both sentences and
  ledger #13 to "the smallest value at each $p$", list the four exceptions, and label the cluster explanation [interpretation].
- **m8 (B7, cB l. 252–253).** "rank-2 Bohr sets (outside Thm 1.5)" is loose. Each tested set
  $\{D_1x\in I_1\}\cap\{D_2x\in I_2\}$ equals $\{gx\in F\}$ with $g=\gcd(D_1,D_2)$ and $F$ a union of at most $d_1+d_2$ arcs, where
  $d_i=D_i/g$. So each tested set is covered by Theorem 1.5 with $k=d_1+d_2$, and only the family, with $d_1+d_2$ unbounded, is
  outside. *Fix:* "rank-2 Bohr sets with many arcs (each set is covered by Thm 1.5 with $k=d_1+d_2$, but not uniformly)".
- **m9 (B7.1 and B7.3, cB l. 256 and l. 298–300).** (i) "It is minimized by alternation": alternation decreases $\Theta_k$ monotonically
  and stops at a local minimum. *Fix:* "decreased by alternation". (ii) "In 7 of 9 runs it ends at a set whose number of arcs is exactly
  $D_1$ or $D_2$ (a dilate $\{Dx\in F\}$)": the arc count suggests a dilate, but invariance under $x\mapsto x+1/D$ was not checked.
  *Fix:* "(presumably a dilate)", or test the invariance. (iii) The single-spectrum comparison (cB l. 335) quotes the best of two windows.
  In `exp6_single.txt` the $W=24$ value is *worse* than the $W=12$ value for $R_0=2,3$ ($2.54\cdot10^{-5}>2.22\cdot10^{-5}$ and
  $6.46\cdot10^{-7}>4.99\cdot10^{-7}$). Since $[0,12)\subset[0,24)$, the searches are not converged; the text concedes this only for
  the test-case search. The sentence "the test-case clusters behave like single spectra with the same local multiplicity" (cB l. 336)
  is therefore an interpretation.
- **m10 (Proposition C(b), cB l. 324).** The printed radius "$\pm3.3\cdot10^{-27}$" is the radius of the *displayed* 12-digit ball
  (`str(..., radius=True)` adds the rounding of the midpoint). The computed ball has radius of about $10^{-58}$. The certificate is
  rigorous either way, since $2.12110835654\cdot10^{-15}+3.3\cdot10^{-27}<2.1212\cdot10^{-15}$. *Fix (optional):* print `x.rad()`.
- **m11 (Proposition F, cB l. 107).** State $D_1,D_2\in\mathbb N$ (or $\mathbb Z\setminus\{0\}$, using $|D_j|$). The proof is unchanged
  for negative $D_j$, and the case $\operatorname{diam}\Lambda=0$ is trivial.
- **m12 (Proposition F, scope; cB l. 29–32, l. 130–135, ledger #18).** The class is literally outside Theorem 1.5. For instance, if $H$
  is a fat Cantor set, then $E$ has no interior. The cB l. 131 example ($k\ge D/4$) is also correct. But the mechanism is the classical
  weak-* convergence $\chi_H(Dx)\rightharpoonup\mu(H)$ (Fejér's lemma), made quantitative on $L^2_\Lambda$ through $\Lambda(4)$.
  *Fix:* add one sentence of credit ("a quantitative form of Fejér's lemma") next to "cheap, though", so that "outside Thm 1.5" is
  not read as progress on the open regime.

## 4. Claim-by-claim checks

### 4.1 Lemma D (cB l. 46–58) — VALID
Every item on the checklist was checked by hand, then numerically (`check_lemmaD.py`, `check_lemmaD_out.txt`: 800 random pairs with
$R(B)\le1$ and $R(B)\le2$, including empty pieces and negative elements; 0 failures).
- *New differences of $A'$.* They are $\pm L(8^l-8^j)$ ($l\ne j$) and $\pm(a+L8^j)$. Since $|a|\le\max|A|<L/10$, the second kind lies in
  the windows $L8^j\pm L/10$, which are pairwise disjoint and determine $j$, and then $a$. The first kind: $L|8^l-8^j|\ge7L\cdot8^{\min}$
  has a unique base-8 pattern, so $(l,j)$ is determined. Its distance to every $L8^{j'}$ is $\ge L\,|8^l-8^j-8^{j'}|\ge8L$ in the
  nonvanishing cases, and $8^l=8^j+8^{j'}$ never holds. So first-kind and second-kind differences never coincide. Old differences have
  absolute value $<L/5$, so none of the new ones is in $A-A$. Hence $R(A')\le1$. The script also confirms that every old count is
  unchanged and that every new difference has exactly one representation.
- *$B'$.* The same argument with $L^2$: old differences are $<L/5$, and new ones are $\ge L^2\cdot8-L/10$. So $N_{B'}=N_B$ on $B-B$,
  every new count is 1, and $R(B')\le\max(R(B),1)\le2$.
- *Disjointness.* $A'\subset(-\infty,-8L]\cup A$ and $B'\subset B\cup[8L^2,\infty)$; $A\cap B=\emptyset$; $|A|,|B|<L/10$.
- *Admissibility.* With $n=n_A+n_B$ and both sets sorted: for $j\le n_B$, $a_j\le-8L<\min B\le b_j$; for $j>n_B$, $a_j\in A$ and
  $b_j\ge8L^2>\max A$. So $i(a_j)=b_j-a_j\ge1$, and $B'=\{a+i(a)\}$ with $\#B'=\#A'$, $A'\cap B'=\emptyset$, $R(B')\le2$ and
  $R(A')\le1$. These are exactly the conditions of paper l. 552.
- *Monotonicity.* $A\cup B\subset A'\cup B'$, so $C(E,A'\cup B')\ge C(E,A\cup B)$ by Lemma 2.1(a). The reduction to finite disjoint
  pieces uses Lemma 2.1(b),(d). Question 9.1 has $\mu(E)=m$ while $\Phi_{1,2}$ uses $\mu(E)\ge m$; the two agree by monotonicity in
  $E$.
- *Consequences (cB l. 60–65).* (2) is correct: Lemma 4.1 preserves each $R$ separately. (3) is correct.

### 4.2 Lemma T (cB l. 71–91) and the two models — VALID
- (a): injectivity (m2); $R$ and disjointness are preserved; $\|P\circ\psi_M\|=\|P\|$; the equidistribution of $\psi_M$ for Riemann-integrable
  functions; and the measure adjustment. All correct.
- (b): with $x=(j+u)/M$, $\tilde E$ has $\mu(\tilde E)=\mu(E)$. The proof's bound is $|\partial_{x_1}|F|^2|\le4\pi N_1\|F\|_\infty^2$; the
  sharper bound $2\pi(N_1-1)$ also holds. Together with $\|F\|_\infty^2\le\#\tilde\Lambda\|F\|^2$, the cost is
  $\le4\pi N_1\#\tilde\Lambda\|F\|^2/M\le\varepsilon\|F\|^2$. Numerical check (`check_B4_T.py`): on four kinds of $E$ (random cells,
  an arc, a comb aligned with the scale $1/M$, and a comb inside an arc), the exact operator distance between the 1D and 2D Gram matrices
  is between $3\cdot10^{-14}$ and $4\cdot10^{-3}$, against the bound $\varepsilon=0.5$, with $\mu(\tilde E)=\mu(E)$ exactly.
- Parabola model and independent-fibre model: correct. The fibre bound needs Nazarov's theorem only at measure $\ge m/2$ on a set of
  $y$ of measure $\ge m/2$, plus Lemma 2.3(c) on each two-term fibre function.

### 4.3 Lemma B and Corollary B (cB l. 140–176) — VALID
- (a): each element of $B_i$ is the first entry of a pair in $\Lambda_i^2$ with difference in $\Delta$, and there are $\le R\,\#\Delta$
  such pairs.
- (b): elements of $\Lambda\setminus B$ have no partner at a difference in $P\setminus\{0\}$ inside their own $\Lambda_i$. Two partners
  in the other piece would put that piece's elements in its $B_j$. So the pairs form a matching, and $\int\Phi|g|^2$ splits into
  $2\times2$ blocks.
- The bathtub bound $|\hat\Phi(r)|\le\sin(\pi\hat\Phi(0))/\pi$ uses only $0\le\Phi\le1$. Then $\hat\Phi(0)\ge m-\varepsilon$, and the
  error is $\le2(1+R)^{1/2}\varepsilon$ by Lemma 2.2(b) with $J=2$. Correct.
- (c): the range of the spectral projection meets $L^2_{\Lambda\setminus B}$ only in $0$, which bounds the rank by
  $\#B\le2R\#\Delta$. Correct.
- Corollary B: the product of Fejér means is $[0,1]$-valued, with spectrum in $\sum_jD_j[-L,L]$. Also $\varepsilon\le2\rho k/(\pi\sqrt L)$
  and $\beta(m-\varepsilon)\ge\beta(m)-2\varepsilon$, since $0\le\beta'\le2$. With the stated $L$, the threshold is
  $\ge\beta(m)-\eta$, and $N$ is independent of the $D_j$ and of $\Lambda\in\mathcal U_R$. Correct.

### 4.4 Block structure, Missing Lemma A, B5, S$^+$ (cB l. 187–235)
- $|X_E|^2=\sum_d|X^{(d)}|^2$ holds because the ranges are orthogonal.
- The entries of $Y_d$ are values $\hat\chi_E(d+a'-a)$ at pairwise distinct frequencies, by the Sidon property. None of them is $0$ or
  $d$: $d+a'-a=0$ would put $b_{a'}=a\in A$. So $\|Y_d\|_{HS}^2\le m(1-m)$ by Parseval.
- Weyl's inequality gives the count in consequence 1. Consequence 2 is the pairwise (a)⇒(c) of Theorem 1.7 applied to a translate pair.
  Correct.
- Numerical check (`check_B4_T.py`, 5 random test-case pairs): the identity holds to $2\cdot10^{-19}$, and $\|Y_d\|_{HS}^2$,
  $\|\sum_d\hat\chi_E(d)J_d\|\le s(E)$ and the Weyl count all satisfy the stated bounds.
- Missing Lemma A ⇔ Question 9.1: see m5.
- B5 items 1–3 are correct:
  - Energy: $a=a'$ forces $b=b'$; otherwise use $N_A\le1$ and $N_B\le2$.
  - No $C_4$: $b-v,\ b'-v',\ b-v',\ b'-v\in A$ gives $(b-v)+(b'-v')=(b-v')+(b'-v)$, a nontrivial additive quadruple unless
    $b=b'$ or $v=v'$. Then Kővári–Sós–Turán applies.
  - The cluster obstruction counts correctly.
- Item 4: see m6.
- S$^+$ proved cases (i)–(iv) are correct. (iii) uses $m-s(E)\ge\beta(m)$ (Lemma 2.3(a)), and (iv) is Corollary B.

### 4.5 Proposition F (cB l. 105–135) — VALID
Each requested step was checked.
- **Fourier expansion.** $\chi_H(Dx)=\sum_n\hat\chi_H(n)e_{nD}(x)$ in $L^2$, and $\chi_{F_1}|f|^2\in L^2$, so
  $\int_E|f|^2=\sum_n\hat\chi_H(n)\widehat{\chi_{F_1}|f|^2}(-nD)$ (Parseval). The $n=0$ term is $\mu(H)\int_{F_1}|f|^2$.
- **$|\hat\chi_{F_1}(\eta)|\le k_1/(\pi|\eta|)$.** One arc gives $|\sin(\pi\eta\ell)|/(\pi|\eta|)\le1/(\pi|\eta|)$; then use the triangle
  inequality over $k_1$ arcs.
- **Separation.** $|r|\le\operatorname{diam}\Lambda\le D/2$ gives $|nD-r|\ge|n|D-D/2\ge|n|D/2$ for $n\ne0$.
- **$\sum_r|\widehat{|f|^2}(r)|\le(2\operatorname{diam}\Lambda+1)^{1/2}\|f\|_4^2$.** By Cauchy–Schwarz over at most
  $2\operatorname{diam}\Lambda+1$ frequencies, using $\sum_r|\widehat{|f|^2}(r)|^2=\|f\|_4^4$.
- **$\|f\|_4^2\le2(1+R)^{1/2}\|f\|^2$.** This is Lemma 2.2(b) with $J=2$: $\|f\|_4\le\|f_1\|_4+\|f_2\|_4$ and
  $\|f_j\|_4^4\le(1+R)\|f_j\|^4$.
- **Constant.** $\frac{2k_1}{\pi D}\cdot\frac{\pi}{\sqrt3}\cdot\mu(H)^{1/2}\cdot(2\operatorname{diam}\Lambda+1)^{1/2}\cdot2(1+R)^{1/2}=K\mu(H)^{1/2}(2\operatorname{diam}\Lambda+1)^{1/2}/D$,
  with $K=\frac4{\sqrt3}k_1(1+R)^{1/2}$. Correct.
- **Main term.** Thm 1.5 after shrinking $F_1$ to measure exactly $m$ (an arc subset; Lemma 2.1(a)). If
  $D\ge2KM_1(2\operatorname{diam}\Lambda+1)^{1/2}m^{-1/2}$, the error is $\le\frac12\mu(H)\|f\|^2/M_1$, so
  $C\le2M_1/\mu(H)\le2M_1/m$.
- **Small-$D$ case.** With $t=(2\operatorname{diam}\Lambda+1)^{1/2}$, $t^2-1\le D<2KM_1m^{-1/2}t$ gives
  $t<KM_1m^{-1/2}+(K^2M_1^2/m+1)^{1/2}\le2KM_1m^{-1/2}+1$. Hence $\#\Lambda\le\operatorname{diam}\Lambda+1<((2KM_1m^{-1/2}+1)^2+1)/2$,
  so $\#\Lambda\le J_0$. Lemma 2.4 applies because $c_J$ is decreasing in $J$ and $J_0\ge28$ always ($K\ge3.2$, $M_1\ge1/m$).
- **Case $D_1>1$.** $\chi_E$ has spectrum in $D_1\mathbb Z$, so residue classes mod $D_1$ are orthogonal for $\chi_E\,d\mu$. Then
  $f_\rho=e_\rho\,g_\rho(D_1x)$, and $\int_E|f_\rho|^2=\int_G|g_\rho|^2$ with $G=F_1\cap\{qy\in H\}$, $q=D_2/D_1$, $\mu(G)=\mu(E)$ (Lemma 2.1(c)).
  $\Lambda'_\rho$ is a disjoint union of two sets in $\mathcal Z_R$, and $\operatorname{diam}\Lambda'_\rho\le\operatorname{diam}\Lambda/D_1$,
  so $q\ge2\operatorname{diam}\Lambda'_\rho$. In step (i), $\mu(F_1)\ge\mu(G)\ge m$ and $\mu(H)\ge m$. Correct.
- **Independent numerical check** (`check_propF_hostile.py`, `check_propF_hostile_out.txt`). $\hat\chi_E$ was computed directly from the
  interval geometry of $E$, not from the expansion. The cases covered $R\le1,2,3$, the $[0,9)$ split, sparse spectra, $k_1\in\{1,2\}$,
  $D\in\{2\operatorname{diam},2\operatorname{diam}+1,4\operatorname{diam}\}$, and both random $H$ (30–300 arcs) and adversarial $H$
  (alternating sub- and super-level sets of the periodized weight). The exact norm of $T_E-\mu(H)T_{F_1}$ is at most 0.130 times the
  proved bound. The residue reduction of step (ii) holds to $1.5\cdot10^{-15}$ in 6 cases with $D_1>1$.
- **Scope.** See m12. The example at cB l. 131 is correct. A set inside $[0,\frac12]$ of positive measure cannot be invariant under
  $x\mapsto x+1/D'$ with $D'\ge2$, and the set has about $D/2$ components.

### 4.6 Proposition C (cB l. 311–324) — VALID
- **(a).** My own brute force over all $2^l$ labelings (`check_propC.py`) gives the following numbers of valid splittings (Sidon part
  and $R\le2$ part): $l=1..12$: 2, 4, 7, 12, 19, 26, 27, 22, 14, 0, 0, 0. So $[0,10)$ admits none and $[0,9)$ admits 14, including the
  quoted $\{0,1,4,6\}\sqcup\{2,3,5,7,8\}$. The other steps are correct:
  - an affine image $j\mapsto a+dj$ preserves the counts $N$;
  - the property passes to sub-runs;
  - the converse is the padding of Lemma D.

  `verify5.py` reruns identically (`rerun_verify5.txt`).
- **(b), witness.** $J_A$ is Sidon ($R=1$), $R(J_B)=2$, the two are disjoint, $\#S_*=20$, $R(S_*)=13$. The explicit Lemma D padding
  ($L=1211$) gives $\#A'=\#B'=20$, $R(A')=1$, $R(B')=2$, disjoint, every $i(a)\ge1$ (minimum 9747), and $B'=\{a+i(a)\}$. So it is a
  genuine test-case pair containing $S_*$.
- **(b), certificate.** For $J=[-\frac18,\frac18]$, $\langle T_Je_s,e_t\rangle=\sin(\pi(s-t)/4)/(\pi(s-t))$; $\mu(J)=\frac14$.
  - The bound uses Rayleigh–Ritz with any $v\in L^2_{S_*}$ and Lemma 2.1(a), so rounding $v$ is harmless. The only point that needs
    rigour is the evaluation of the quotient.
  - Reruns: `exp5r.py` reruns identically (`rerun_exp5r_W64.txt`: $[2.12110835654\cdot10^{-15}\pm3.26\cdot10^{-27}]$, display radius,
    see m10), and so does `exp5.py` at $W=12$–$24$.
  - Independent re-certification: for this $J$ the diagonal is $\frac14$, and every off-diagonal entry is $(p+q\sqrt2)/\pi$ with
    $p,q\in\mathbb Q$, because the sines lie in $\{0,\pm1,\pm\frac{\sqrt2}2\}$. For the rounded vector $v$ (rational coordinates), the
    quotient is therefore exactly $\frac14+(\alpha+\beta\sqrt2)/(\pi|v|^2)$ with $\alpha,\beta,|v|^2\in\mathbb Q$ computed in exact
    rationals. Evaluated in interval arithmetic, it is $2.121108356543252210787\ldots\cdot10^{-15}<2.1212\cdot10^{-15}$, and
    $1/\text{upper}=4.7145\cdot10^{14}\ge4.7\cdot10^{14}$.
  - The 60-digit bottom eigenvalue is $2.12110835654325221\cdot10^{-15}$. On the *full* padded union (40 points) the bottom
    eigenvalue is $2.12110777\cdot10^{-15}$, consistent with monotonicity.
- **Caveat** (stated by the constructor). The extremal set is an arc, inside Theorem 1.5 with $k=1$. So (b) bounds the arc constant
  from above and says nothing about $c_{9.1}(1/4)>0$.

### 4.7 Numerics (B7) — VALID WITH FIXES (m7–m9)
Reruns:
- `exp3.py` at $p=31$: 20/20 rows identical to `exp3_m025_p31_53_v2.txt`, up to timings.
- `exp5.py` ($W=12$–$24$), `exp5r.py` ($W=64$) and `verify5.py`: identical.

Checked against the output files:
- the B7.1 table at $p=31,53,101,151$;
- the B7.3 minima ($5.39$–$5.96\cdot10^{-3}$ in 7 of 9 runs; $2.12\cdot10^{-2}$ and $3.52\cdot10^{-2}$) and the alternation end states;
- the B7.4 values $n_{\rm eff}\in[1.00,2.78]$ and $\sigma_1\in[0.176,0.323]$;
- the $W$ table, including $W=32$ ($7.773\cdot10^{-15}$) and $W=40$ ($2.741\cdot10^{-15}$);
- `exp6_single.txt`.

Recomputed (`check_mu0.py`, `check_lemmaD.py`):
- $\mu_0(l,\frac14)$ for $l=2..9$ agrees with cB l. 277–279 in every printed digit;
- $\mu_0(12,\frac14)=8.585\cdot10^{-16}$;
- the fibre prediction $|I_2|\mu_0(3,|I_1|)=0.0060688327271$ and $|I_2|\beta(|I_1|)=0.048325$;
- $\beta(\frac14)=0.024920920960723$.

The `BBuilder.ok` correction (midpoint case) was read and is right. The family generators were tested against an independent
difference counter (`check_families.py`): 56 generated pairs (`shift`, `rand`, `distinct`, `adv`; $p=31,53,101,151$; several seeds)
all have $R(A)=1$, $R(B)\le2$, $\#B=\#A$, $A\cap B=\emptyset$ and every $i(a)\ge1$.

## 5. Consequence for the paper (not an error in `constructor_B.md`)
By Lemma D, the paper's description of Question 9.1 as "the simplest case that we cannot decide" (paper l. 152) and "the simplest one
that is not covered" (paper l. 552) is inaccurate. For the uniform question, the test case is equivalent to (S) for all pairs
$\Lambda_1\in\mathcal Z_1$, $\Lambda_2\in\mathcal Z_2$. The displacement map carries no structure, and the partial results listed in §9
for bounded $\#i(A)$ and the anchoring $a+i(a)\mapsto a$ refer to an arbitrary choice of bijection.

The restricted family that the paper also cannot decide ($A=A_p$, $i:A_p\to\{1,\dots,2p\}$, paper l. 564) is not affected. Lemma D
uses huge displacements.

*Recommendation for a revision:* state Lemma D (with its short proof) after Question 9.1, and name two sets with $R\le1$ as the
simplest undecided case. In that sentence, "Sidon" must mean $R\le1$, as in the paper, not the harmonic-analysis notion (see §6).

## 6. Novelty
- **Lemma D.** Not found in the literature AFAWCT. It is a short padding argument. Its value is the reformulation in §5, not depth.
- **Proposition F.** Not found AFAWCT. The mechanism is classical (m12), and its class is literally outside Theorem 1.5 (§4.5). It does
  not reach the regime $1/\operatorname{diam}\Lambda\ll\text{scale}\ll1$, where an open case would have to live.
- **Terminology trap.** "Two Sidon sets" in cB l. 17 and l. 64 means two $B_2$ sets ($R\le1$). In harmonic analysis, a "Sidon set" is
  a different notion, and unions of two such sets are again Sidon (Drury's union theorem, 1970). That theorem does not touch the case
  here: dense finite $B_2$ sets have unbounded harmonic Sidon constants (Rudin's bound $\#(\Lambda\cap P)\lesssim\kappa^2\log\#P$ on
  arithmetic progressions $P$, applied to $\#A\sim\sqrt n$ in $[1,n]$).
  - *Fix (cosmetic):* in B1 write "two sets with $R\le1$ ($B_2$ sets)".
- **Corollary B, Lemma B, Lemma T.** Routine extensions of the paper's Lemma 6.1 and standard transference. Correctly labelled as new
  only in form.
- **Openness.** The constructor's re-check (B9) is limited to listings and keywords, as it says. Two further web searches by this
  auditor found nothing on unions of two sets with $R\le1$, or on two-scale sets of the form of Proposition F. Still open AFAWCT.

## 7. Files (`code_hostile_B/`)
| File | Content |
|---|---|
| `check_lemmaD.py`, `check_lemmaD_out.txt` | Lemma D padding on 800 random pairs; $\mu_0(12,\frac14)$; fibre prediction values |
| `check_propC.py`, `check_propC_out.txt` | brute force for C(a); witness and explicit padding; exact rational and interval certificate for C(b); full padded union |
| `check_propF_hostile.py`, `check_propF_hostile_out.txt` | Proposition F with $\hat\chi_E$ from geometry; random and adversarial $H$; residue reduction |
| `check_B4_T.py`, `check_B4_T_out.txt` | block identities of B4; Lemma T(b) on four kinds of $E$ |
| `check_mu0.py`, `check_mu0_out.txt` | $\mu_0(l,\frac14)$, $l=2..9$, 50 digits |
| `check_families.py`, `check_families_out.txt` | test-family generators of `code_B/` against an independent difference counter |
| `rerun_verify5.txt`, `rerun_exp5_W12_24.txt`, `rerun_exp5r_W64.txt`, `rerun_exp3_p31.txt` | reruns of the constructor's scripts |
