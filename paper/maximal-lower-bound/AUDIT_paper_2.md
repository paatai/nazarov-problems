# Referee report (Paper Auditor 2) on `paper/maximal-lower-bound/main.tex`

**Verdict: PASS WITH MINOR REVISIONS.**

The paper is *Sharpness of Lerner's lower bound for uncentered maximal functions in all dimensions* by Paata Ivanisvili (12 pages). Its main theorem, $c_n(p)=\inf\|M_Sf\|_p^p/\|f\|_p^p=p/(p-1)$ for the uncentered maximal operator $M_S$ over axis-parallel boxes, for every $n\ge1$ and $1<p<\infty$, is correctly proved.

- **Mathematics.** I checked every proof line by line and recomputed all constants. I also tested the key lemmas numerically, with exact computations of the maximal function in dimensions 1, 2 and 3. I found no mathematical error and no gap.
- **The question.** It is quoted verbatim, with the correct attribution, operator and function class.
- **Novelty.** A fresh search up to December 2026 found no prior answer, and the paper's hedge is appropriate.
- **Compilation and writing rules.** The paper compiles cleanly, and the writing rules are respected except for one overclaim of wording in the abstract.

The five required revisions below are wording and bibliographic corrections; none of them affects a result.

Scope and hygiene:

- Audit date: 2026-12-06.
- Read: `targets/ROLES.md`, the verified record `targets/maximal-lower-bound/AUDIT.md`, the paper (`main.tex`, `main.pdf`), the catalog entries and sources of the question, and the project's literature file.
- `AUDIT_paper_1.md` was not read.
- Scratch work, code and downloaded third-party files are in `/tmp/audit2` (outside the repository).
- No other repository file was modified, and no git write command was run.

---

## 1. Required revisions

**R1. Line 45 (abstract): overclaim.** The sentence "The near-extremizers are indicator functions of multiscale ``Swiss cheeses''" reads as a description of *all* near-extremizers.

- The paper proves nothing about all near-extremizers.
- It exhibits others itself: the sets $E_{m,K}$ of Theorem 1.2, the other hole patterns of §5.2, and the diagonal-slab functions of §5.3.

*Fix:* replace it by "Our near-extremizers are indicator functions of multiscale ``Swiss cheeses''".

**R2. Lines 69 and 586–587 (the poster [IJN13]): dead URL and unsupported year.**

(a) The URL is dead. `https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf` returns the server's own page "404 – File or directory not found" (checked twice on 2026-12-06).

- An archived copy exists: `http://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf`, captured 2015-08-11.
- It is byte-identical to the project's copy `data/pdf/P089.pdf`.
- Cite the archived copy.

(b) The year 2013 is not supported by the document.

- The poster carries no date.
- Its PDF was produced on 2015-04-14.
- A talk with the same title, "Lerner's inequality in arbitrary dimension", was given by P. Ivanisvili at the Fifth Ohio River Analysis Meeting (Cincinnati, 28 February – 1 March 2015).
- The only source for "2013" is a bibliographic-database record (OpenAlex W2552723761) carrying the placeholder date 2013-01-01. The only year printed on the poster is 2013, in its single reference [MNS].

*Fix:* replace "the 2013 poster \cite{IJN13}" (line 69) by "the poster \cite{IJN13}". Replace "poster, 2013, \url{...}" (line 587) by "undated poster (PDF dated April 2015), \url{http://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}". The claim that the poster "preceded \cite{IJN}" remains correct, since arXiv:1602.05895 dates from February 2016.

**R3. Line 106: "every" should be "almost every".** The sentence "By slicing, $M_Sf$ dominates the one-dimensional maximal function of $f$ along every coordinate line" should say "along almost every coordinate line".

- Lemma 2.5 proves the domination only for almost every $x'$.
- For a general $f\in L^p$ it can fail on single lines. Changing $f$ on one line changes the one-dimensional maximal function on that line but not $M_Sf$.
- The second half of the same sentence already says "almost every line".

**R4. Line 314 (Remark 3.8): add $K\ge2$.** "Given $K$ with $(p-1)K>\log K$" should read "Given an integer $K\ge2$ with $(p-1)K>\log K$". For $K=1$ the condition holds, but the choice $m=\frac{(p-1)K}{2\log K}-\frac12$ divides by $\log1=0$.

**R5. Line 564 (Problem 6.1): add "almost everywhere".** "an extremizer would have to satisfy $Mf=M_Rf=M_Lf$" should read "an extremizer would have to satisfy $Mf=M_Rf=M_Lf$ almost everywhere". Equal norms together with $Mf\ge M_Rf$ and $Mf\ge M_Lf$ give equality only almost everywhere.

## 2. Optional suggestions (not required)

- **S1. Title (line 35, and `pdftitle` on line 6).** The title mirrors the title of [IJN], but the theorem concerns maximal operators over boxes and parallelepipeds. For cubes and balls the lower constant is open (Problem 6.2), and for the ball even the upper bound $p/(p-1)$ is unknown. The abstract is precise, so this is optional. An example: "... for maximal functions over parallelepipeds in all dimensions".
- **S2. Line 318 (Remark 3.8) and line 572 (Problem 6.3): uniformity in $p$.** The displayed bound is $\eps\le\frac1K\big(1+\frac{2\log K}{p-1}\big)$ with $K=\log_2N$, that is $\eps=O\big(\frac{1}{\log N}+\frac{\log\log N}{(p-1)\log N}\big)$. The shorter form $O\big(\frac{\log\log N}{(p-1)\log N}\big)$ has a constant that is uniform only for $p$ in a bounded range. Add "for $p$ in a bounded range", or keep the two-term form.
- **S3. §5.3 (lines 545–559): label the sketch more clearly.** The paragraph says "We only sketch it", but it opens with the assertion "There is a second route". Steps (i) and (ii) have one-line justifications only. Consider "We sketch a second route ...; we omit the details of steps (i) and (ii)." The constants agree with the verified record (see §5.6 below).
- **S4. Context.** Optionally mention later work on lower bounds that cites [IJN] or [Le]: W.-Y. Pan and X.-H. Dong, arXiv:2210.00526 (2022), and A. K. Lerner, Bull. London Math. Soc. 58 (2026), no. 6, arXiv:2601.19272. Neither addresses sharpness (see §7). Lerner's restricted reverse weak-type bound implies, by the layer-cake formula, $\|M\mathbf 1_E\|_p^p\ge(1+\frac{1}{B_n(p-1)})|E|$ for the uncentered cube maximal operator, for every set $E$ of finite measure. This is natural context for Problem 6.2.
- **S5. Bibliography.** Add DOIs (listed in §8), add "no. 1" to [Le], and optionally give [Ri] as vol. s1-7, no. 1.
- **S6. Notation.** The letter $E_j$ denotes the intermediate sets of the construction (line 334) and also the sequence of Proposition 4.8 (line 506 and Remark 5.2). The letters $K$, $N$ and $\delta$ are each used with two or three meanings. Renaming the sequence, for example to $E^{(j)}$, would avoid the clash inside Section 4.
- **S7. Layout.** Page 12 contains only the last reference, [Ri].

---

## 3. Independent proof plan (written before reading the paper's proofs)

Before reading any proof, I read only the abstract, the statements of Theorems 1.1 and 1.2, the Ideas subsection, and the definitions of the two constructions. I then wrote the plan below. It is reproduced verbatim from `/tmp/audit2/independent_plan.md`; only line-number artifacts were removed.

```text
# Independent proof plan (written BEFORE reading the paper's proofs; only abstract + statements + "Ideas" read)

Notation: M_S over closed axis-parallel boxes containing x; c_n(p) = inf ||M_S f||_p^p / ||f||_p^p over 0<=f in L^p, f != 0.

## Lower bound c_n(p) >= p/(p-1)
1D: M f >= M_R f (one-sided). Rising sun (F(x)=int_0^x f - s x, f in L^p so F(y)-F(x) -> -inf as y->inf and F(x)->+inf as x->-inf,
components bounded): {M_R f > s} = disjoint union of (a_k,b_k) with int_{a_k}^{b_k} f = s(b_k-a_k). Hence s|{M_R f>s}| = int_{M_R f>s} f
>= int_{f>s} f (Lebesgue points). Integrate p s^{p-2} ds: ||M_R f||_p^p >= p int f int_0^f s^{p-2} ds = p/(p-1) ||f||_p^p.
Only one one-sided operator is needed.
n-dim (slicing): for a.e. x' (Lebesgue differentiation in x' of g_{a,b}(x') = int_a^b f(t,x') dt for rational a<b, countably many),
M_S f(x_1,x') >= M[f(.,x')](x_1) for all x_1 (rational intervals approximate every interval containing x_1, incl. one-sided ones).
Fubini + 1D => ||M_S f||_p^p >= p/(p-1)||f||_p^p. Parallelepipeds: Q-boxes = A(axis boxes) with A e_j = v_j; ratio invariant.

## 1D two-sided bounds for E_{m,K}
L_j = (2+1/m)^j, |E| = 2^K, D_j = (1+1/(2m))^{-j}. For indicators and s in (0,1): rising sun gives |{M_R 1_E>s}| = |{M_L 1_E>s}| = |E|/s
(E subset of both a.e.), M = max(M_L,M_R), so |{M 1_E > s}| = 2|E|/s - |L_s cap R_s|.
Upper: every point of the hull of a level-k block B lies in L_s cap R_s when s < D_{k-1}/(1+1/m) = D_k (2m+1)/(2m+2)
(mediant: [x, end B] = rest of level-j sub-block (density >= D_{j-1}/(1+1/m)) + pieces "gap+level-i block" with density D_i/(1+1/m),
i <= k-1). So for s in [s_{k+1}, s_k), s_k := D_k(2m+1)/(2m+2) (s_0 := 1), |{M>s}| <= 2|E|/s - |E|/D_k and 1 - s/D_k <= 1/(m+1).
For s < s_K: |{M>s}| <= 2|E|/s. Integrating: ratio <= p/(p-1)[1 + (1-s_K^{p-1})/(m+1) + s_K^{p-1}], s_K <= D_K <= e^{-K/(2m+1)}
(ln(1+x) >= x/(1+x)).
Lower: E subset of I = hull, |I| = L_K; for s < D_K: points left of I within |E|/s - L_K are in R_s \ L_s; symmetric identity
||M 1_E||_p^p = p/(p-1)|E| + p int_0^1 s^{p-1}|R_s \ L_s| ds gives >= p/(p-1)|E| (1 + D_K^{p-1}/p), and D_K >= e^{-K/(2m)}.
n-dim density version: slice in direction 1 + Jensen: if E subset of box Q, delta = |E|/|Q|: ratio >= p/(p-1)(1 + delta^{p-1}/p).

## Upper bound, all n (Swiss cheese)
Levels i = 0..K-1, cell sides l_i, l_{i+1} = l_i/(m N_i). Level-i hole H in a surviving level-i cell C: subcubes a with sum a = 0 mod m.
U_i = union of surviving level-i cells, U_i = H_i (holes) disjoint-union U_{i+1}, |H_i| = |U_i|/m, E = U_K, D_i := |E|/|U_i| = (1-1/m)^{K-i}.
(1) Exact line density: every generic axis-parallel line crossing a surviving level-i cell meets E in exactly D_i * l_i (induction: one
hole interval of length l_i/m per cell; surviving subcube segments cross N_i full level-(i+1) cells).
(2) Segment bound: segment S of length w on such a line: full level-i cells (density <= D_i) + at most 2 partial level-i cells
(inside: full level-(i+1) cells density <= D_{i+1}, at most 2 partial level-(i+1) cells <= l_{i+1} each):
|E cap S| <= D_i w + (D_{i+1}-D_i) min(w, 2 l_i) + 4 l_{i+1}.
(3) Deep points: x in a level-i hole with dist_inf(x, boundary) >= r = eta l_i/m. A box R containing x either lies in the hole (average 0)
or has longest side w >= r. Fubini along the longest side + (2): avg_R 1_E <= D_{i+1} + 4 l_{i+1}/r = D_{i+1} + 4/(eta N_i).
Same for x outside the top cube Q (= one level-0 cell) at sup-distance >= eta l_0/m: avg <= D_1 + 4/(eta N_0).
(4) Level sets: choose eps' := max 4/(eta N_i) <= delta D_1. For s in (D_{k+1}(1+delta), D_{k+2}(1+delta)] (k >= 0):
{M_S 1_E > s} subset of U_{k+1} union X, X = non-deep parts of holes (|X| <= 2n eta |U_0| = 2n eta |E|/D_0) + layer around Q
(relative measure ~ 2n eta/(m D_0)). |U_{k+1}| = |E|/D_{k+1} <= (1+delta)/(1-1/m) |E|/s.
(5) Small s (s <= s_0 := D_1(1+delta)): strong maximal function is not weak (1,1) and the hull bound 1_E <= 1_Q fails for p <= 2
(gives D_0^{p-2} log^{n-1}). Use L^q boundedness of M_S for some 1<q<p: |{M_S 1_E > s}| <= ||M_S||_q^q |E| s^{-q}; contribution
<= p ||M_S||_q^q s_0^{p-q}/(p-q) |E|; or the L log^{n-1} L weak type.
(6) Total: ratio <= p/(p-1) (1+delta)/(1-1/m) + 2n eta/D_0 (1 + 1/m) + C(n,p,q) s_0^{p-q}.
Parameter order: m (error 1/m) -> K (s_0 = (1-1/m)^{K-1}(1+delta) small; K >> m) -> delta -> eta << D_0 -> N_i >> 1/(eta delta D_1).
Expected: no covering lemma needed; only (1)-(3), Fubini, and a crude estimate for small s.

## Points to check in the paper
- whether small-s levels are handled correctly (the naive hull bound fails for p <= 2 in n >= 2);
- the outside of the top cube; the non-deep parts of holes; order of parameters; whether D_{i+1} vs D_i is accounted (1/(m-1) loss);
- the claim "density at most D_i + lambda_i / w_max" (my bound has D_{i+1} for short boxes, w < l_i; is D_i correct?).
```

## 4. Comparison of the plan with the paper

- **Lower bound.** The paper takes the same route.
  - Lemma 2.4 uses only $M_R$ and the rising sun lemma (Lemma 2.2), and gives the identity $\|M_Rf\|_p^p=\frac{p}{p-1}\int f(M_Rf)^{p-1}$.
  - Lemma 2.5 slices with Lebesgue differentiation of $F_I(x')=\int_I f(s,x')\,ds$ over the countably many rational intervals $I$, exactly as planned.
  - Lemma 2.1 handles parallelepipeds by the linear map with columns $v_1,\dots,v_n$.
- **1D upper bound.** The paper's thresholds $t_i=\rho d_{i-1}$, with $\rho=\frac{m}{m+1}$, are my thresholds $s_k$: indeed $\rho d_{i-1}=\frac{m}{m+1}(1+\frac{1}{2m})d_i=\frac{2m+1}{2m+2}d_i$.
  - For a gap point, the paper's covering argument (Lemma 3.3(i)) uses the interval from $x$ to the far end of the adjacent cluster. This is simpler than my mediant argument, and the conclusion is the same.
  - The error terms are the same, $\frac{1}{m+1}$ and $\rho t_{K+1}^{p-1}\le d_K^{p-1}\le e^{-(p-1)K/(2m+1)}$.
- **1D lower bound and density.** Proposition 3.7 proves my bound $\frac{p}{p-1}(1+\frac1p d^{p-1})$ more directly, using $M_L\mathbf 1_E(x)\ge|E|/(x-\alpha)$ to the right of the hull and Lemma 2.4 elsewhere. Proposition 5.1 is my slicing-plus-Hölder extension to boxes.
- **Swiss cheese, counting.** My items (1)–(3) are Lemma 4.1(b), Lemma 4.2 and Corollary 4.4(b).
  - My $D_{i+1}$ is the paper's $D_i$, which is the density of $E$ on the non-hole part of a level-$i$ cell. The point I flagged ("is $D_i$ correct?") is therefore resolved in the paper's favour; it is an index shift, not a loss.
  - The paper's error $\lambda_i=\frac2m\sum_{j>i}\ell_j$ comes from an induction over all finer levels (inequality (4.1)). It is sharper than my two-level estimate $4\ell_{i+1}$.
- **Swiss cheese, integration.** This is the main difference: the paper uses no level sets in dimension $n$.
  - It integrates the pointwise bound $\min\{1,D_i+\lambda_i/d_V\}$ directly over each active hole (C1). This needs only the slab estimate $|\{d_V<t\}|\le2ntg^{n-1}$.
  - Outside $Q_0$ it uses the explicit far-field bound (B2), $M_S\mathbf 1_E\le(|E|+\lambda_0(1+1/r))W$. Since $\int W^p=K_{n,p}<\infty$ for every $p>1$, the far field contributes a relative error of order $|E|^{p-1}$, and Proposition 5.1 shows that this order is unavoidable.
  - This removes the difficulty I had flagged for small levels $s$, for which I had planned to use the $L^q$-boundedness of $M_S$ with $q<p$.
- **Parameter order.** The paper chooses $m,\eta\to k\to r_0\to N$, the same as my $m\to K\to\delta\to\eta\to N$.
- Every point I had listed for checking is handled correctly. Small levels are treated by direct integration and (B2). The outside of the top cube is treated by (B2) and the shell $\Sigma_1$. The non-deep parts of holes produce the term $\varphi(\lambda_i/g_i)$ in (C1). The parameter order is right, and the index of $D_i$ is right.

## 5. Line-by-line check of the mathematics

### 5.1 Introduction (lines 40–111)

- **(1.1) and line 57.** The boxes are closed with $a_j<b_j$ and the operator is uncentered. The bound $M_Sf\ge|f|$ a.e. follows from Lebesgue differentiation along cubes. Correct.
- **(1.2) and (1.3)** are stated as in [Le] and [IJN] (§6 below).
- **(1.4), line 76.** Sign-insensitivity holds since $M_Sf=M_S|f|$. The equivalence with every family $\mathcal Q$ follows from Lemma 2.1, and $c_n(p)\ge p/(p-1)$ follows from (1.3). Correct.
- **Theorem 1.1 (lines 78–84).** The quantifiers are correct: for all $n$, $p$ and $\eps>0$ there is a finite union of cubes. The "Consequently" sentence follows from Lemma 2.1.
- **Line 86.** "a single sequence ... for all $p$" is Proposition 4.8. The lower bound by slicing is Lemma 2.5.
- **Line 88.** The description of $E_{m,K}$ agrees with §3.1, since $L_{i+1}=2L_i+L_i/m$.
- **Line 97.** The relative error for $K=m^2$ is at most $\frac{1}{m+1}+e^{-(p-1)m/3}$, which is uniform in $p\ge1+\delta$. Necessity of $(p-1)K/m\to\infty$ for this family follows from the left inequality. Correct.
- **Line 102 (identity).** It follows from Corollary 2.3 and Lemma 3.1, since $|\{M\mathbf 1_E>s\}|=|E|/s+|L_s\setminus R_s|$. The single-interval ratio $\frac{p+1}{p-1}$ follows from $M\mathbf 1_{[0,1]}(x)=1/(1+\operatorname{dist}(x,[0,1]))$.
- **Line 106.** This is revision R3.
  - The tensor identity $M_S(f_1\otimes f_2)=M_Sf_1\otimes M_Sf_2$ for $f_i\ge0$ is correct, since the supremum over product boxes factorizes.
  - The statement on operator norms matches [GMS]: by its Corollary, the norm of the strong maximal operator is the $n$-th power of the one-dimensional norm.
- **Line 108.** This heuristic summary is consistent with §4.

### 5.2 Section 2 (lines 113–194)

- **Notation (line 116).** Averages depend continuously on the endpoints, so open and half-open boxes give the same $M_S$. Lower semicontinuity follows by enlarging the box slightly, and Borel measurability follows. Correct.
- **Lemma 2.1.** Each parallelepiped of $\mathcal Q$ is $B(R)$ for a box $R$, and $y\in B(R)\iff B^{-1}y\in R$. Averages are preserved, so $M_{\mathcal Q}f=M_S(f\circ B)\circ B^{-1}$. Both $p$-th powers of norms scale by $|\det B|^{-1}$, and $f\mapsto f\circ B$ is a bijection of the nonnegative $L^p$ functions. Correct.
- **Lemma 2.2 (rising sun).** I checked every step:
  - $U$ is open.
  - Under (H), $G\to-\infty$ at $+\infty$ and $G\to+\infty$ at $-\infty$.
  - The maximum of $G$ on $[x,\infty)$ is attained at some $x^*\notin U$, so $x^*\ge b$ and $b<\infty$.
  - Then $\max_{[x,\infty)}G=G(b)$, and $G(x)<G(b)$ for $x\in(a,b)$.
  - $a>-\infty$ because $G\to+\infty$ at $-\infty$.
  - $G(a)=G(b)$ follows from $a\notin U$ and continuity.
  - The countable sum is fine, and so is the reflection giving the statement for $M_L$.
  - The Hölder remark on (H) is correct.
- **Corollary 2.3.** One-sided Lebesgue density holds a.e. on $E$, so a.e. $E\subset U$ and $s|U|=\int_U\mathbf 1_E=|E|$. Correct.
- **Lemma 2.4.** The layer cake formula, Lemma 2.2 and Tonelli give the identity in $[0,\infty]$. Then $M_Rf\ge f$ a.e., and for indicators $M_R\mathbf 1_E=1$ a.e. on $E$ gives equality. Correct.
- **Lemma 2.5.** The argument works:
  - $f$ is integrable on $I\times Q'$ by Hölder.
  - Countably many rational $I$ suffice.
  - For a fixed good $x'$, every compact $J\ni x_1$, including one-sided $J$, is approximated from outside by rational $I_k$.
  - The limit $\delta\to0$ is justified by Lebesgue differentiation of $F_{I_k}$.
  - The final Tonelli step needs joint measurability of $(x_1,x')\mapsto M[f(\cdot,x')](x_1)$. This is standard: it is a supremum over rational intervals with $x_1$ in their interior. The paper leaves it implicit, which is acceptable.

### 5.3 Section 3 (lines 196–319)

- **Lemma 3.1.** $Mf=\max(M_Lf,M_Rf)$ by the convex-combination identity. Correct.
- **Construction and Lemma 3.2.**
  - (a): the two copies are separated by $L_i/m$, and the symmetry $F_i=L_i-F_i$ holds.
  - (b): $d_{i+1}=2|F_i|/((2+\frac1m)L_i)=d_i/(1+\frac1{2m})$.
  - (c): $|J_i|=2^{K-i}L_i=2^K/d_i=|E|/d_i$.
  - (d) and (e): correct, using that $0$ and $L_i$ belong to $F_i$.
- **Lemma 3.3.**
  - (i): for $x$ in a gap of order $j$, $h\in(L_j,(1+\frac1m)L_j)$, and $|E\cap[x,x+h]|\ge2^j=d_jL_j$, so the ratio exceeds $\rho d_j$. The inequality is strict.
  - (ii): $d_j\ge d_{i-1}$ for $j\le i-1$, and $\partial E$ is finite.
- **Proposition 3.4.** Inclusion–exclusion and Corollary 2.3 give the identity. For $t_{i+1}\le s<t_i$: $|\Omega_s|\ge|E|/d_i\ge\rho|E|/s$.
- **Theorem 3.5.** Split $2|E|/s=(2-\rho)|E|/s+\rho|E|/s$ for $s<t_{K+1}$; this gives $\frac{p}{p-1}|E|[(2-\rho)+\rho t_{K+1}^{p-1}]$. Then $2-\rho=1+\frac{1}{m+1}$, and $\rho t_{K+1}^{p-1}=\rho^pd_K^{p-1}\le d_K^{p-1}\le e^{-(p-1)K/(2m+1)}$ by $\log(1+x)\ge x/(1+x)$.
- **Corollary 3.6.** $\frac{m^2}{2m+1}\ge\frac m3\iff m\ge1$. Correct.
- **Proposition 3.7.** $M_R\mathbf 1_E=0$ on $(\beta,\infty)$, so $\int_{-\infty}^\beta(M_R\mathbf 1_E)^p=\frac{p}{p-1}|E|$. Also $\int_\beta^\infty|E|^p(x-\alpha)^{-p}dx=\frac{|E|\,d^{p-1}}{p-1}$. Correct.
- **Proof of Theorem 1.2.** $d_K=(1+\frac1{2m})^{-K}\ge e^{-K/(2m)}$. Correct.
- **Remark 3.8.** With $2m+1=\frac{(p-1)K}{\log K}$ one gets $\frac{1}{m+1}=\frac{2}{2m+2}\le\frac{2\log K}{(p-1)K}$ and $e^{-(p-1)K/(2m+1)}=\frac1K$, so the display is correct; $m>0$ is equivalent to $(p-1)K>\log K$. Two issues remain: R4 ($K\ge2$) and S2 (uniformity of the $O$-constant in $p$).

### 5.4 Section 4 (lines 321–515)

- **Construction.** $1/\ell_i=N_1\cdots N_i\,m^{i-1}$ is an integer, and the half-open cells tile $Q_0$. $E$ is a finite union of cubes of side $g_k$, with $D_k=1$ and $\lambda_k=0$.
- **Lemma 4.1.**
  - (a): a level-$i$ subcube has side $g_i=N_{i+1}\ell_{i+1}$ and corners in $\ell_{i+1}\mathbb Z^n$.
  - (b): exactly one residue $a_q\equiv-\sum_{j\ne q}a_j$. Because the cubes are half-open, this holds for every axis-parallel line meeting $C$, with no exceptional lines.
  - (c) and (d) follow, with $|A_i|=|E_{i-1}|-|E_i|=\frac1m(1-\frac1m)^{i-1}$.
- **Lemma 4.2 (counting on lines).** The downward induction is correct:
  - At the inductive step $G$ is a union of level-$i$ cells, so each level-$i$ cell is either inside $G$ or disjoint from it.
  - $G'=G\cup P_i$ is a union of level-$(i+1)$ cells, and $A^{(i-1)}_G=A^{(i)}_{G'}$.
  - Full cells give the exact factor $1-\frac1m$.
  - At most two partial cells occur, each adding at most $\ell_i/m$, since $|\sigma|\le(1-\frac1m)|\sigma|+\frac{\ell_i}m$ for $|\sigma|\le\ell_i$.
  - The bookkeeping holds: $D_i(1-\frac1m)=D_{i-1}$, $D_i\le1$ (used to drop the factor $D_i$ in front of $2\ell_i/m$), and $\lambda_i+\frac{2\ell_i}m=\lambda_{i-1}$.
- **Lemma 4.3 (counting in boxes).** Fubini along direction $q$. Each $L_y\cap R\cap Q_0$ is an interval. Correct.
- **Corollary 4.4.**
  - (a): take $i=0$, $G=\emptyset$ and $q$ the longest side; $|I_l|\le w_l(R)$.
  - (b): $E\subset A^{(i)}_V$. If $R\not\subset V$, some $y\in R$ leaves $V$ in some coordinate $j$, so $w_{\max}(R)\ge|y_j-x_j|\ge d_V(x)$. Then $|R\cap E|\le D_i|R|+\lambda_i|R|/w_{\max}(R)$.
  - This is the precise form of "thin boxes gain nothing". The line count of Lemma 4.2 is uniform over all parallel lines, so Fubini along the longest side makes the thin sides irrelevant.
- **Proposition 4.5.** (B0) and (B1) are correct. In (B2), $|R\cap E|>0$ forces $|I_j|>0$. The $j$-th side contains $x_j$ and meets $[0,1)$, so $w_j\ge|I_j|+X_j$. Also $\frac{|I_j|}{|I_j|+X_j}\le\frac{1}{1+X_j}$ for $|I_j|\le1$, and $\frac1{X_q}\le\frac{1+1/r}{1+X_q}$ for $X_q\ge r$. Correct.
- **Proposition 4.6.**
  - (C1):
    - $F^p-D^p\le pF^{p-1}(F-D)\le p(F-D)$ on $[D,1]$, and $\min\{1-D_i,u/d\}\le\min\{1,u/d\}$.
    - The $2n$ face slabs give $|\{d<t\}|\le2ntg^{n-1}$.
    - In the layer cake formula, split at $\tau=2u/g$: $2ug^{n-1}(1+n\log\frac{g}{2u})\le4n\frac ug(1+\log\frac gu)g^n$.
    - The case $u\ge g/2$ uses $4n\varphi(\frac12)=2n(1+\log2)\ge1$.
    - $\varphi$ is nondecreasing, since $\varphi'(u)=-\log u\ge0$ on $(0,1]$.
    - For $i=k$, $\theta_k=0$ is consistent.
  - (C2):
    - $\sum_{i=1}^kD_i^p|A_i|=(1-a)a^{pk-1}\sum_{i=1}^ka^{-(p-1)i}$. The geometric bound gives $\frac{(1-a)a^{k-1}}{1-a^{p-1}}$.
    - The mean value theorem gives $1-a^{p-1}=(p-1)\xi^{p-2}(1-a)$ with $\xi^{p-2}\ge a^{p-1}$. For $p\ge2$, $\xi^{p-2}\ge a^{p-2}\ge a^{p-1}$; for $p<2$, $\xi^{p-2}\ge1\ge a^{p-1}$.
    - Hence the sum is at most $a^{-p}|E|/(p-1)$. Correct.
  - (C3): $|\Sigma_1|\le(1+2r_0)^n-1\le2nr_0(1+2r_0)^{n-1}\le2n3^{n-1}r_0$ for $r_0\le1$. Further, $\Sigma_2\subset\mathbb R^n\setminus[0,1]^n$ and $\int_{\mathbb R^n\setminus[0,1]^n}W^p=(1+\frac2{p-1})^n-1=K_{n,p}$. Correct.
- **Theorem 4.7** is (C2)+(C3) divided by $|E|$, using $|E|+\frac{|E|}{p-1}=\frac{p}{p-1}|E|$ for the main term. Correct.
- **Proof of Theorem 1.1 (lines 492–501).** All four terms check out:
  - Since $mN\ge2$, $\sum_{j>i}\ell_j\le2\ell_{i+1}$. Hence $\lambda_0\le\frac{4}{mN}$ and $\lambda_i/g_i=\frac{2}{\ell_i}\sum_{j>i}\ell_j\le\frac{4}{mN}<\frac4N$.
  - $D_i\ge\delta$ gives $\bar\theta\le4np\,\delta^{-p}\varphi(4/N)\le\eta$, so the first two terms total at most $\frac p{p-1}+\frac\eps4$ by step 1.
  - The third term equals $\eps/4$ by step 3.
  - $\lambda_0(1+\frac1{r_0})\le\frac{2\lambda_0}{r_0}\le\frac{8}{mNr_0}\le\delta$ by step 4, so the fourth term is at most $2^pK_{n,p}\delta^{p-1}\le\eps/4$ by step 2.
  - Each parameter depends only on parameters chosen earlier: $m,\eta$, then $k$, then $r_0$, then $N$.
- **Line 503** is consistent with Proposition 5.1 and with the estimates.
- **Proposition 4.8.**
  - From $-x-x^2\le\log(1-x)\le-x$: $e^{-j-1}\le\delta_j\le e^{-j}$, hence $e^{-2j}\le\delta_j$.
  - With $r_0=\delta_j/j$: $\frac{8}{N_j\delta_j}\le8e^{2j-j^3}\le e^{-2j}$ for $j\ge3$; at $j=3$ this reads $8e^{-21}\le e^{-6}$.
  - $\lambda_i/g_i\le\frac{4}{jN_j}\le2e^{-j^3}$.
  - $\varphi(2e^{-j^3})=2e^{-j^3}(1+j^3-\log2)\le2(1+j^3)e^{-j^3}$, which gives $\bar\theta\le8np(1+j^3)e^{2pj-j^3}$.
  - All of this is uniform for $p$ in compact subsets of $(1,\infty)$. Correct.

### 5.5 Parameter order: worked instances (evidence)

Following steps 1–4 of the proof of Theorem 1.1 literally, I took for $m$, $k$ and $N$ the smallest admissible values (up to a 5% search grid in $N$). I then evaluated the right-hand side of Theorem 4.7 exactly, with $\lambda_i/g_i=2\sum_{t=1}^{k-i}(mN)^{-t}$:

| $n$ | $p$ | $\eps$ | $\eta$ | $m$ | $k$ | $\lvert E\rvert$ | $N$ | Thm 4.7 RHS | target $\frac p{p-1}+\eps$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 0.1 | 17 | 81 | 7.37e-3 | 2.3e8 | 2.4414 | 3 |
| 3 | 1.5 | 0.5 | 0.05 | 128 | 2025 | 1.27e-7 | 1.7e15 | 3.2106 | 3.5 |
| 1 | 4 | 0.2 | 0.02 | 34 | 60 | 0.167 | 7.6e7 | 1.4288 | 1.5333 |

In every case each term met its budget. For example, in the first row the first two terms total 2.1324, below the budget of 2.25, and the fourth term is 0.059, below 0.25. The sets are astronomically large, as Remark 5.2 says.

### 5.6 Section 5 (lines 517–559)

- **Proposition 5.1.** Hölder gives $\int_{Q'}|E_{x'}|^p\ge|Q'|^{1-p}|E|^p$, and $|I||Q'|=|Q|$. Correct. The sentence on line 520 is correct.
- **Remark 5.2.** With $r_0=\delta_j/j^2$:
  - the second term is $\frac{1}{p-1}(1+\frac pj+O(j^{-2}))$;
  - the third is $2n3^{n-1}/j^2$;
  - the fourth is exponentially small.

  This gives $\frac{p}{p-1}+\frac{p}{(p-1)j}+O_{n,p}(j^{-2})$, as claimed. The unavoidability of a relative error of order $|E|^{p-1}$ follows from Proposition 5.1 with $Q=[0,1]^n$. The honest statement "We do not know whether ... are necessary" is appropriate.
- **§5.2.** The proof uses only the two stated properties of the pattern. I checked where the pattern enters: Lemma 4.1(b)–(d), Lemma 4.2, and the cube shape of holes in the slab bound of (C1).
  - For $n=2$, the diagonal $\{a_1=a_2\}$ has one hole per row.
  - For $n=1$, the hole is the leftmost subinterval, and this family differs from $E_{m,K}$.
  - The product pattern $\{\min_ja_j=0\}$ generates the $n$-fold product of one-dimensional Swiss cheeses; its rows contain one hole or $m$ holes.
  - The tensor identity gives ratio $\ge(p/(p-1))^n$.

  All correct.
- **§5.3 (sketch).** The identity $M_S\tilde g=T_ng(x_1+\dots+x_n)$ is correct.
  - The bounds $Mg\le T_ng\le nMg$ hold: the density of $\mu$ is at most $1/\max_i\lambda_i$, its support has length at most $\sum_i\lambda_i\le n\max_i\lambda_i$, and degenerate limits give $T_ng\ge Mg$.
  - I recomputed (iii) from $\Omega_s\subset\{M\mathbf 1_E>s\}\cap[0,L_K]$: $|\{M\mathbf 1_E>s\}\setminus[0,L_K]|\le2|E|/s-2|\Omega_s|\le2(1-\rho)|E|/s$ for $s\ge t_{K+1}$. Integrating gives $\frac{2pn^p}{p-1}(\frac1{m+1}+d_K^{p-1})|E|$.
  - The final display follows from (ii), (iii) and Theorem 3.5.
  - The constant in (ii), $(1+\frac2m)(1+\frac1{2m})^{2+\log_2(mn)}$, and the localization (i) agree with the verified record (route (ii) of Claim C, constructor Lemmas 9.1–9.4).
  - The section is labelled a sketch (see S3).

### 5.7 Section 6 (lines 561–573) and non-attainment

- **Problem 6.1.** The question is posed as open: "We do not address this question here." This complies with the verified record, where non-attainment is not verified.
  - The reduction to $n=1$ is correct: by Lemma 2.5 and Tonelli, equality forces equality for almost every slice.
  - So are the one-dimensional necessary conditions, through the chain of equalities in Lemma 2.4. They hold almost everywhere (R5).
- **Problem 6.2.** $c_K(p)>1$ follows from [IJN, Theorem 1]. For axis-parallel cubes $M_K\le M_S$, so $c_K(p)\le\frac p{p-1}$. Correct.
- **Problem 6.3.** This is consistent with Remark 3.8 (see S2).

## 6. The quoted question and its attribution

- **Catalog.** I grepped `catalog/` for "Lerner" and "Jaye". The question is catalogued as P107-Q2 (from [IJN]) and P089-Q2 (from the poster).
- **[IJN] source** (`data/src/P107/main.tex`):
  - Corollary 1 (lines 247–252) concerns $M_{\mathcal Q}$, where $\mathcal Q$ is the family of all parallelepipeds with sides parallel to $n$ fixed linearly independent vectors. It states $\|M_{\mathcal Q}f\|_p\ge(\frac{p}{p-1})^{1/p}\|f\|_p$ for all $f\ge0$, $f\in L^p$.
  - Line 253, in §1.2 "Other maximal functions" and directly after the corollary, reads: "We wonder if the constant $\bigl(\frac{p}{p-1}\bigl)^{1/p}$ is the best possible in Corollary~\ref{cor1}."
  - In the arXiv PDF this is on page 3.
  - **Result:** the paper's quote (line 67), the location "[IJN, §1.2], p. 3 of the arXiv version", the operator, and the function class ($f\ge0$, $f\in L^p$, parallelepipeds) all match.
- **Poster** (`data/pdf/P089.pdf`): the panel "Conclusions and Questions", second bullet, reads "Is the constant $(\frac{p}{p-1})^{1/p}$ the best possible? The same question in the case of parallelepipeds." This matches line 69 verbatim. Only the date is unsupported (R2).
- **Attribution to Lerner.**
  - [IJN] (line 196) says that Theorem 1 "answers a question raised to the authors by Andrei Lerner", and that for $n=1$, $\lambda=1$ the inequality "is due to Lerner".
  - Its line 510 says the rising-sun argument "is due to Lerner".
  - The project's literature file records Lerner 2010, §4 "On the lower operator norm of M", defining $\|M\|^l_X=\inf_{\|f\|_X=1}\|Mf\|_X$ (marked as read).
  - The full text of [Le] is closed access and was not reachable from this environment. I therefore rely on the literature file and on [IJN]'s description; both agree with lines 57–61.
- **Equivalence of the operator.** Theorem 1.1 treats axis-parallel boxes. Lemma 2.1 shows that the best constant is the same for every family of parallelepipeds with edges parallel to fixed independent vectors. Hence it answers exactly the question as posed, in every dimension, including $n=1$ (Lerner's inequality).

## 7. Literature and novelty (to December 2026)

My searches were independent of the project's literature file, and I compared the results with it afterwards.

- **Citing works (OpenAlex).** There are 5 records citing [IJN] and 35 citing [Le]. I screened all their titles and abstracts. The on-topic ones are below; for Lerner 2026 I also read the introduction and main theorem in the arXiv source.
  - W.-Y. Pan and X.-H. Dong, arXiv:2210.00526 (2022). Uniform lower $L^p$ bounds greater than 1 for uncentered maximal operators with respect to measures, on metric measure spaces with the Besicovitch property. No sharpness statement.
  - W.-Y. Pan, arXiv:2211.15147 (2022). Fixed points of the uncentered operator.
  - A. K. Lerner, *On an improved restricted reverse weak-type bound for the maximal operator*, arXiv:2601.19272 (Bull. London Math. Soc. 58 (2026), no. 6). For the uncentered cube maximal operator $M_Q$ localized to a cube $Q$, it proves $C_n(\lambda)\ge1+\frac{1-\lambda}{B_n\lambda}$ for all $\lambda\in(0,1)$, where $C_n(\lambda)$ is the infimum of $|\{M_Q\mathbf 1_E>\lambda\}|/|E|$ over $E\subset Q$ with $0<|E|\le\lambda|Q|$ and $B_n$ is a dimensional constant.
    - A small cube in a corner of $Q$ gives $C_n(\lambda)\le1/\lambda$. Lerner's bound therefore lies below $1/\lambda$ and does not conflict with Theorem 1.1.
    - It is a statement about level sets of indicators, not about sharpness of the $L^p$ lower bound.
    - Integrating it against $p\lambda^{p-1}$ gives $\|M\mathbf 1_E\|_p^p\ge\big(1+\frac{1}{B_n(p-1)}\big)|E|$ for the cube maximal operator on $\mathbb R^n$ and every set of finite measure. This may deserve a sentence near Problem 6.2 (cf. S4).
  - Ivanisvili–Zbarsky (2019), Zbarsky (2021) and Pérez Lázaro (2020) treat the centered operator, which is a different problem.
- **arXiv.** API queries on titles and abstracts covered "lower bound(s)" with "maximal" and "uncentered", "strong maximal", "parallelepiped" or "Lerner", from 2016 to December 2026. Nothing relevant came up. The two most recent hits are unrelated: arXiv:2607.10753 on regularity of discrete maximal functions, and arXiv:2612.04645 on rectangles and uniform $A_1$ decompositions.
- **Web search.** No source proves or claims that the constant is sharp. Automatically generated web summaries that call it "sharp" cite [IJN] or Pan–Dong; I checked both texts, and neither claims it.
- **Agreement with the project's literature file.** My results agree with `targets/maximal-lower-bound/literature.md`, and I found nothing new.
- **Verdict: NEW AS FAR AS WE CAN TELL.** The paper's hedge on line 69, "As far as we know, the question has been open also for $n=1$", is appropriate.

## 8. Bibliographic data

Each entry was checked against DOI metadata, zbMATH or the source itself.

| Key | Status | Verified data |
|---|---|---|
| [GMS] | correct | L. Grafakos, S. Montgomery-Smith, *Best constants for uncentred maximal functions*, Bull. London Math. Soc. 29 (1997), no. 1, 60–64, DOI 10.1112/blms/29.1.60. Its Corollary gives the $n$-th power statement used on line 106. |
| [IJN] | correct | P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, IMRN 2017, no. 8, 2464–2479 (zbMATH 1405.42033), DOI 10.1093/imrn/rnw106, arXiv:1602.05895 (18 Feb 2016). |
| [IJN13] | needs fixing (R2) | The title and authors are correct. The URL is dead (archived copy given in R2). The year 2013 is unsupported: the poster is undated and its PDF is dated 2015-04-14. |
| [Le] | correct | A. K. Lerner, *Some remarks on the Fefferman–Stein inequality*, J. Anal. Math. 112 (2010), no. 1, 329–349, DOI 10.1007/s11854-010-0032-1. |
| [MNS] | correct | A. D. Melas, E. N. Nikolidakis, Th. Stavropoulos, *Sharp local lower $L^p$-bounds for dyadic-like maximal operators*, Proc. Amer. Math. Soc. 141 (2013), no. 9, 3171–3181, DOI 10.1090/S0002-9939-2013-11789-2. |
| [Ri] | correct | F. Riesz, *Sur un théorème de maximum de MM. Hardy et Littlewood*, J. London Math. Soc. s1-7 (1932), no. 1, 10–13, DOI 10.1112/jlms/s1-7.1.10. |

Every bibliography entry is cited in the text, and every citation resolves.

## 9. Writing rules

- **Sole author.** `\author{Paata Ivanisvili}` (line 36) and `pdfauthor` (line 7). The PDF metadata shows Author "Paata Ivanisvili", with Creator and Producer empty (line 10 suppresses the engine information). Pass.
- **Mentions of companies, AI or tools.** I searched the TeX source (which has no comments) and the PDF text. The only such mention is the prescribed acknowledgment sentence at line 576, which matches the prescribed wording. Pass.
- **Overclaiming.** There is one overclaim of wording, in the abstract (R1); see also the optional S1 on the title. Elsewhere the claims are accurate and hedged:
  - "As far as we know" (line 69);
  - "We do not address this question here" (line 564);
  - "We do not know whether the conditions ... are necessary" (line 538);
  - "We only sketch it" (line 545).
- **Style.** The text is written in complete sentences, with no internal project jargon and no references to project files.

## 10. Compilation and rendering

- **Build.** I compiled a copy in `/tmp/audit2/build` with `pdflatex`, three runs.
  - There are no errors and no LaTeX or package warnings. The only log line containing "warning" is a package description.
  - There are no undefined references or citations, and no overfull or underfull boxes.
  - The output has 12 pages.
- **Match with the committed PDF.** The extracted text of the compiled PDF is identical to that of the committed `main.pdf`.
- **Rendering.** I rendered all 12 pages to images and inspected them. Displays, theorem environments and the bibliography render correctly. Page 12 holds only [Ri] (S7).

## 11. Numerical evidence (evidence only; code in `/tmp/audit2`)

### 11.1 Exact one-dimensional computation

**Method.** For a finite union of disjoint closed intervals, take $x$ in a gap. Then $1/M_R\mathbf 1_E(x)=\min_u\frac{b_u-x}{F(b_u)-F(x)}$, where $F(x)=|E\cap(-\infty,x]|$ is constant on the gap. This is a lower envelope of affine functions of $x$, and only the vertices of the upper convex hull of the points $(b_u,F(b_u))$ matter; $M_L$ is symmetric. Hence $1/M\mathbf 1_E$ is piecewise affine on each gap, and $\int(M\mathbf 1_E)^p$ and $|\{M\mathbf 1_E>s\}|$ can be computed in closed form.

**Validation.** The method gives exactly $\frac{p+1}{p-1}$ for one interval. It matches a brute-force evaluation on $E_{1.5,3}$ to within $5\cdot10^{-7}$ for $p=1.5$, $2$ and $3$.

**Results.**

- **Corollary 2.3.** $s|\{M_R\mathbf 1_E>s\}|/|E|$ and $s|\{M_L\mathbf 1_E>s\}|/|E|$ equal 1 up to $3.7\cdot10^{-13}$. This was tested on six sets $E_{m,K}$ ($m\in\{0.5,1,2,3,5,8\}$, $K\le11$), at about 320 levels each.
- **Lemma 3.3(ii).** $\min|\Omega_s|/(|E|/d_i)-1=-8.3\cdot10^{-13}$, i.e. the bound holds with zero slack up to rounding.
- **Proposition 3.4.** $\max|\{M\mathbf 1_E>s\}|/\text{bound}-1=-2.0\cdot10^{-10}$, tight at the thresholds $t_i$.
- **Theorem 1.2, Theorem 3.5 and Proposition 3.7.** I tested 70 configurations: $(m,K)\in\{(0.5,6),(1,8),(2,8),(2,12),(3,9),(3,12),(4,12),(6,12),(10,12),(3,13)\}$ and $p\in\{1.1,1.25,1.5,2,3,5,10\}$.
  - In every configuration: Theorem 1.2 lower bound $\le$ Proposition 3.7 bound $\le$ exact ratio $\le$ Theorem 3.5 middle bound $\le$ Theorem 1.2 upper bound.
  - Example, $m=3$, $K=12$, $p=2$: $2.1353\le2.3680\le2.6769\le2.8602$.
- **Remark 3.8.** The rate holds in all twelve tested cases ($p\in\{1.5,2,3\}$, $K\in\{8,10,12,13\}$). For example, $p=2$, $K=13$ gives $\eps=0.184\le0.472$.
- **One-dimensional Swiss cheese ($n=1$ in §4).** At feasible sizes, up to 6561 intervals, the exact values of $\frac{p-1}{p}\|M\mathbf 1_E\|_p^p/|E|$ lie between 1.08 and 1.53. They decrease with the number of levels; for $m=3$, $p=2$ and $N_i=1$ they are 1.323, 1.269 and 1.244 for $k=4,6,8$. This is consistent with, but far from, the asymptotic statement, as expected: the estimates need $m\to\infty$ and $N\to\infty$.

### 11.2 Exact $M_S$ on Swiss cheeses in dimensions 1, 2 and 3

**Method.** Let $E$ be a union of cells of a uniform grid in $[0,1)^n$, and let $x$ lie off the grid hyperplanes.

- The average over a box is, in each edge coordinate separately, a ratio of affine functions between consecutive grid values, so it is monotone there. Hence the supremum over boxes containing $x$ is a maximum over boxes whose edges lie at grid values or at $x_j$, together with the degenerate slice limits $[x_j,x_j]$.
- I computed these averages as tensor contractions with nonnegative normalized weights, with no cancellation. An earlier version based on inclusion–exclusion of cumulative sums suffered from floating-point cancellation for boxes that are degenerate in several coordinates. It was replaced, and all results below come from the stable version.
- Configurations, with $(n;m,k,N)$:
  - $(1;3,3,(2,3,3))$ and $(1;2,4,(1,2,2,3))$;
  - $(2;3,2,(1,4))$, $(2;3,2,(2,3))$, $(2;2,3,(1,2,2))$, $(2;4,2,(1,3))$ and $(2;5,2,(1,2))$;
  - $(3;2,2,(1,3))$ and $(3;3,2,(1,2))$.
- Finest grids: 192 and 486 cells in 1D, $G^2$ cells with $32\le G\le54$ in 2D, and $12^3$ and $18^3$ cells in 3D.

**Results.**

- **Structure.** $|E|=(1-\frac1m)^k$, $|A_i|=\frac1m(1-\frac1m)^{i-1}$, and the line property all hold exactly in every configuration.
- **Lemma 4.2, tested exhaustively.**
  - Coverage: all rows in all coordinate directions, all intervals with grid endpoints, all levels $0\le i\le k$, and $G\in\{\emptyset$, random unions of level-$(i+1)$ cells, a level-$i$ hole$\}$.
  - Grid endpoints suffice, since both sides are piecewise linear in the endpoints with grid breakpoints.
  - In total 15.1 million cases, between 0.54 and 2.83 million per configuration.
  - The maximum of $|I\cap A^{(i)}_G|-(D_i|I\setminus G|+\lambda_i)$ is exactly 0 in every configuration. It is attained at $i=k$, where the inequality is an identity.
- **(B1).** 384 random interior points of active holes.
  - $\max\big(M_S\mathbf 1_E-\min\{1,D_i+\lambda_i/d_V\}\big)<0$ in every configuration, ranging from $-2.1\cdot10^{-2}$ to $-2.7\cdot10^{-8}$.
  - Deep inside holes ($d_V>g_i/4$), $M_S\mathbf 1_E/D_i\le0.972$. In 3D the values are 0.876 and 0.597.
- **(B2).** 152 random points outside $[0,1]^n$, with $r=\max_jX_j$. The bound $(|E|+\lambda_0(1+1/r))W(x)$ holds everywhere; $\max(M_S\mathbf 1_E/\text{bound}-1)$ ranges from $-0.96$ to $-0.45$.

None of these tests replaces the proofs; they only confirm the lemmas on small instances. Integrated tests of Theorem 4.7 at feasible sizes would be vacuous, because the theorem's error terms are large unless $N$ is huge.

## 12. Consistency with the verified record (`targets/maximal-lower-bound/AUDIT.md`)

- **Theorem 1.1 (all $n$)** is Claim C, marked verified on 2026-12-06.
  - The paper's proof is route (i), the Swiss cheese.
  - §5.3 sketches route (ii), localization plus hull lemmas. Its constants agree with the record.
- **Theorem 1.2 and Corollary 3.6** are M1 ($n=1$), which is verified. M2 ($n=2$) is subsumed.
- **Non-attainment** (C10, not verified) appears only as the open Problem 6.1, which explicitly does not address it. The paper therefore stays within the verified record.

---

## Re-review of the revision

**Final verdict: PASS.**

All five required revisions are made correctly, and the other changed passages contain no new error. The bibliographic data of all eight references are correct. The new sentence on later work describes [PD] and [Le2] accurately, and the novelty statement remains accurate in view of that work. The revised paper compiles cleanly. No required or optional revision remains.

Scope:

- Re-review date: 2026-12-06.
- Revised `main.tex`: 606 lines, md5 `ee169f38b284288149d48d83800caa73`. Revised `main.pdf`: 12 pages, md5 `bb61321bf93a58477c934b37f03bbed5`. Both match `REVISIONS.md`.
- I compared the revised source with the audited version (600 lines, md5 `13cedeff8f7dd2a630d0661287ac03f6`) by a word-level diff of copies in `/tmp/audit2`, and I read every changed passage. Lines 1–577 keep their numbers; the bibliography grew by six lines.
- `AUDIT_paper_1.md` was not read. No git write command was run, and no file other than this report was modified. Downloads are in `/tmp/audit2/rr`.

### A. The five required revisions

- **R1 (line 45): done.** The abstract now reads "Our near-extremizers are indicator functions of multiscale ``Swiss cheeses'': in every cube of a grid one removes the subcubes whose index sum is divisible by $m$, and one iterates this at much finer scales." It no longer suggests that every near-extremizer is of this kind.
- **R2 (lines 69 and 586–587): done.**
  - Line 69 no longer gives a year: "The same question appears in the poster \cite{IJNP} that preceded \cite{IJN} (panel ``Conclusions and Questions''), first for the real line: ``Is the constant $(\frac{p}{p-1})^{1/p}$ the best possible? The same question in the case of parallelepipeds.''"
  - The entry, now labelled [IJNP] instead of [IJN13], reads "P. Ivanisvili, B. Jaye and F. Nazarov, *Lerner's inequality in arbitrary dimension*, undated poster (PDF dated April 2015), `https://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf`".
  - The URL is the https form of the snapshot I proposed. It returned HTTP 200, `application/pdf`, 115,756 bytes, md5 `d32262aa013e905d5c99211db7b12af5`. The file is byte-identical to `data/pdf/P089.pdf`.
  - The archived poster has the title "Lerner's inequality in arbitrary dimension" and a PDF creation date of 2015-04-14.
  - It has a panel headed "Conclusions and Questions". Its bullet on the real line states Lerner's bound and asks "Is the constant … the best possible? The same question in the case of parallelepipeds." The quotation, the panel name and "first for the real line" are therefore accurate.
- **R3 (line 106): done.** "By slicing (Lemma~\ref{lem:slice}), $M_Sf$ dominates the one-dimensional maximal function of $f$ along almost every coordinate line, so a near-extremizer must be near-extremal, in an averaged sense, along the lines in each coordinate direction; …"
  - The second half used to say "along almost every line". The new wording is more accurate. By Tonelli, the slice ratios must be close to $p/(p-1)$ only on average, weighted by $\|f(\cdot,x')\|_p^p$.
- **R4 (line 314): done.** "Given an integer $K\ge2$ with $(p-1)K>\log K$, the choice $m=\frac{(p-1)K}{2\log K}-\frac12$ gives $2m+1=\frac{(p-1)K}{\log K}$ and …"
  - The condition $m>0$ is equivalent to $(p-1)K>\log K$.
  - Section 3 allows any real $m>0$ (lines 88, 210 and 267), so the choice is admissible.
- **R5 (line 564): done.** "an extremizer would have to satisfy $Mf=M_Rf=M_Lf$ almost everywhere and $\int f(M_Rf)^{p-1}=\int f^p$, i.e., $M_Rf=f$ almost everywhere on $\{f>0\}$."

### B. Other changed passages

- **Line 61.** The attribution is reordered: "Ivanisvili, Jaye and Nazarov \cite{IJN}, answering a question of Lerner, proved that …". The content is unchanged and correct.
- **Line 69, new sentence.** It reads: "Later work includes lower $L^p$ bounds greater than $1$ for uncentered maximal operators with respect to Radon measures satisfying mild conditions, with constants independent of the measure \cite{PD}, and an improved restricted reverse weak-type bound for the maximal operator over cubes \cite{Le2}, proved with the method of \cite{IJN}; neither addresses the sharpness of the constant $(\frac{p}{p-1})^{1/p}$." Each part checks out.
  - **[PD].** Its abstract states uniform lower $L^p$ bounds, independent of $\mu$ and strictly greater than 1, for Radon measures $\mu$ on $\mathbb R^d$. These require a mild continuity assumption and $\mu(\mathbb R^d)=\infty$, and counterexamples show the continuity condition cannot be dropped. The description is accurate.
  - **[Le2].** The paper works with cubes and states that its proof follows a method from the paper of Ivanisvili, Jaye and Nazarov. The description is accurate.
  - **"Neither addresses the sharpness."** This is accurate.
    - In the source of [PD], "sharp" occurs only in the title of a cited work (its line 652), and "best possible" and "optimal" do not occur. Its one-dimensional remark extends Lerner's constant to measures without discussing optimality.
    - The source of [Le2] contains none of these words and says nothing on the sharpness of $(p/(p-1))^{1/p}$.
- **Line 318 (Remark 3.8).** It reads: "unions of $N$ intervals achieve $\eps\le\frac{\log2}{\log N}\big(1+\frac{2\log\log_2N}{p-1}\big)$ whenever $N\ge4$ and $(p-1)\log_2N>\log\log_2N$; for fixed $p$ this is $O\big(\frac{\log\log N}{\log N}\big)$." It is correct.
  - With $K=\log_2N$ one has $\frac1K=\frac{\log2}{\log N}$ and $K\ge2\iff N\ge4$, and the condition on $K$ becomes the stated condition on $N$.
  - The words "for fixed $p$" settle my optional point S2.
  - Here $N=2^K$ is a power of 2. The bound in Problem 6.3, which is stated for every $N$, still follows, because $\eps_p(N)$ is nonincreasing in $N$.
- **Problem 6.3 (line 572).** "$\eps_p(N)=O\big(\frac{\log\log N}{\log N}\big)$ for each fixed $p$." Correct, as above.
- **§5.3 (lines 545–559).** Three changes.
  - The opening now reads "We sketch a second route to Theorem~\ref{thm:main}, … The details of steps (i) and (ii) below are omitted." This adopts S3.
  - The side lengths are renamed $h_i$, which removes the clash with the $\lambda_i$ of Section 4.
  - A justification is added: "Since the density of $\mu$ is at most $1/\max_ih_i$ and its support has length at most $n\max_ih_i$, one has $T_ng\le n\,Mg$; letting all side lengths but one tend to $0$ gives $Mg\le T_ng$." Both claims are correct.
    - **Upper bound.** Convolving the uniform density on $[0,\max_ih_i]$ with probability measures keeps the density at most $1/\max_ih_i$. The support $J=[\sigma,\sigma+\sum_ih_i]$ has length at most $n\max_ih_i$. Hence $\int g\,d\mu\le\frac{n}{|J|}\int_Jg\le n\,Mg(u)$ for every $u\in J$.
    - **Lower bound.** Given an interval $I\ni u$, take $\sigma$ to be the left endpoint of $I$, $h_1=|I|-(n-1)\delta$, and $h_j=\delta$ for $j\ge2$. For small $\delta$ the densities are bounded by $2/|I|$, are supported in $I$, and converge almost everywhere to $|I|^{-1}\mathbf 1_I$. Dominated convergence gives $\int g\,d\mu_\delta\to\frac1{|I|}\int_Ig$, and the supremum over $I\ni u$ gives $Mg\le T_ng$.
- **Lines 506, 508, 514 and 538.** The sequence of Proposition 4.8 is renamed $E^{(j)}$ (S6), consistently. No $E_j$ in the sense of that sequence remains.
- **Problem 6.1 (line 564).** The phrase "so it suffices to treat the real line" became a precise implication: "By Lemma~\ref{lem:slice} and Tonelli's theorem, if $\|M_Sf\|_p^p=\frac{p}{p-1}\|f\|_p^p$ for some $0\le f\ne0$, then almost every slice $f(\cdot,x')$ is an extremizer for $n=1$ (or vanishes); hence, if the infimum is not attained for $n=1$, it is not attained for any $n$."
  - This is correct. Lemma 2.5, Lerner's bound on almost every slice and Tonelli's theorem give $\|M_Sf\|_p^p\ge\int\|M[f(\cdot,x')]\|_p^p\,dx'\ge\frac{p}{p-1}\|f\|_p^p$, so equality forces equality on almost every slice.
  - The statement is conditional and asserts no non-attainment. The paper therefore still stays within the verified record, where non-attainment (C10) is not verified.
- **Problem 6.2 (line 568).** The convex body is renamed $\mathcal K$, with $M_{\mathcal K}$ and $c_{\mathcal K}(p)$ (S6). No `c_K` or `M_K` remains.
- **Bibliography (lines 578–604).** The following changed, and all of it is correct (see §C):
  - the widest label is now declared as `{IJNP}`;
  - DOIs were added to six entries, and "no. 1" to [Le1] and [Ri];
  - [IJN] now ends with "Theorem, corollary and section numbers and page references are those of the arXiv version";
  - the entries [Le2] and [PD] are new;
  - the citation key `Le` of [Le1] is unchanged.

### C. Bibliographic data

All eight entries are cited, and every citation resolves. All six DOIs resolve at doi.org (HTTP 301 or 302), and their registered metadata match the printed data.

| Entry | Verified data | Status |
|---|---|---|
| [GMS] | Bull. London Math. Soc. 29, no. 1, 60–64, 1997; the DOI is an alias of 10.1112/S0024609396002081 | correct |
| [IJN] | DOI registered for the advance article, online 2016-06-14; issue 2017, no. 8, 2464–2479 (see §8); arXiv:1602.05895 (Ivanisvili, Jaye, Nazarov; 2016-02-18) | correct |
| [IJNP] | the archived PDF (see R2) | correct |
| [Le1] | J. Anal. Math. 112, no. 1, 329–349, 2010 | correct |
| [Le2] | Bull. London Math. Soc. 58, no. 6, article e70419, June 2026; title and author as printed; arXiv:2601.19272 (A. K. Lerner, 2026-01-27) | correct |
| [MNS] | Proc. Amer. Math. Soc. 141, no. 9, 3171–3181, 2013 | correct |
| [PD] | arXiv:2210.00526v1 (2022-10-02), by Wu-yi Pan and Xin-han Dong, title as printed; no journal reference on arXiv, and no published version found by title search | "preprint (2022)" is correct |
| [Ri] | J. London Math. Soc. s1-7, no. 1, 10–13, 1932 | correct; printed as vol. 7, the usual form |

### D. Novelty in view of the later work

- As shown in §B, neither of the two works cited in the new sentence addresses the sharpness of $(p/(p-1))^{1/p}$.
- I also looked at the works citing them, using a citation index on 2026-12-06. None concerns the sharpness question.
  - [PD] is cited by two 2022 preprints of W.-Y. Pan. One is on fixed points of the uncentered maximal operator (arXiv:2211.15147), the other on comparing the centered and uncentered operators (arXiv:2211.03121).
  - [Le2] is cited by one preprint, on the maximal operator on variable Lebesgue spaces (arXiv:2603.09388).
  - [IJN] is cited by five works, the same five as at the first audit.
- Further searches of arXiv abstracts and of DOI-registered titles found four more related works. None addresses the sharpness of the lower constant.
  - Z. Wu and Q. Guo, Canad. Math. Bull. 69 (2026), no. 1, 344–352, determine the $L^p$ operator norm of $M_\mu$ on $\mathbb R$. That is an upper constant.
  - X. Nie, D. Wu and P. Wang, J. Geom. Anal. (2023), arXiv:2305.00703, prove a rearrangement inequality $cf^{**}\le(M_\mu f)^*\le Cf^{**}$ and compute the norm of $M_\mu$ on $L^{p,\infty}$.
  - S.-Y. Liao, J. Madrid, E. Palsson and J. Weigt, arXiv:2607.10753 (2026), treat characteristic functions on $\mathbb Z$. Their case $k=0$, $C_{0,p}=(\frac{p+1}{p-1})^{1/p}$, is the sharp *upper* constant, approached by intervals.
  - F. Liu, Y. Lian and Y. Wang, arXiv:2611.15377 (2026), concern maximal operators on finite graphs.
- Hence both the hedged statement "As far as we know, the question has been open also for $n=1$" and the new sentence remain accurate.

### E. Compilation and writing rules

- **Compilation.** I compiled a copy in `/tmp/audit2/build2` with three `pdflatex` passes, each with exit status 0.
  - The log has no errors, no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - The output has 12 pages, in US letter format.
  - The PDF metadata give the author as "Paata Ivanisvili". The Creator, Producer, Subject and Keywords fields are empty.
  - The text of my build, extracted with `pdftotext -layout`, is identical to that of the committed `main.pdf`.
- **Rendering.** I rendered and inspected pages 1, 2, 6, 11 and 12, which between them contain every changed passage.
  - Everything typesets correctly. The long archived URL breaks cleanly, and the [IJNP] label fits the label column.
  - Page 12 now holds the end of §6, the acknowledgment and all eight references, which resolves S7.
- **Writing rules.** Paata Ivanisvili is the sole author. In both the source and the PDF text, the only mention of companies or tools is the prescribed acknowledgment sentence at line 576. The revision introduces no overclaim and removes the one in the abstract (R1).

### F. The optional suggestions

- S2, S3, S5 and S6 were adopted; for S6 that covers $E^{(j)}$, $\mathcal K$ and $h_i$. S2 was adopted in the form "for fixed $p$". S7 was resolved by the longer bibliography.
- S4 was adopted only as the context sentence on later work, without the inequality I derived from [Le2]. This is acceptable: the inequality was optional context, and it lies outside the verified record.
- S1, the title, was declined. This is acceptable for two reasons. The abstract and Theorem 1.1 state the scope precisely. And the bound $(p/(p-1))^{1/p}$ is known in all dimensions, by Corollary 1 of [IJN], only for parallelepipeds, which is the case the paper settles.
