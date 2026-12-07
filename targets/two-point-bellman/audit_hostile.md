# Hostile audit (with literature duty) — two-point-bellman (N209 = P120-Q4)

Auditor: hostile auditor with literature duty, 2026-12-07 (single pass).
Audited: `NOTE.md` (ledger TP0–TP8 and "Q-tight background"), `constructor_A.md` §§0–11, scripts in `code_A/`.
Source: P. Ivanisvili, F. Nazarov, A. Volberg, *Square functions and the Hamming cube: duality*, Discrete Analysis 2018:1,
arXiv:1706.01930. "src L$n$" means line $n$ of `data/src/P120/ivanisvili2017.tex`.
Audit code: `code_audit/` (four scripts with their `.out` files; single core; every file < 10 kB).
Conventions (source, NOTE): $\partial_jf=\frac12(f-f\circ S_j)$, $|\nabla f|^2=\sum_j(\partial_jf)^2$; (25) is the dyadic main
inequality, (29) the two-point inequality, (29) with $b=0$ is (25).

## 1. Summary

**No fatal error found.** I checked the interpretation against the source text, and every proof line by line. I recomputed
all closed-form values exactly (rational and symbolic arithmetic), reran the three constructor scripts (the outputs reproduce
the stored `.out` files exactly), and ran four independent audit computations. The three negative examples are correct.

- Theorem A: $\widetilde O=\frac54x_+^2-y^2$ satisfies the cube bound $F_A=3x_+^2+\frac12x_-^2$, but no real $M\ge\widetilde O$
  satisfies even the dyadic condition (25).
- Theorem B: for $\widetilde O_K=x^2-y^2-K\,d(x)$, $K\ge1$, the sharp cube bound at mean $\frac14$ is $0$ and is attained, while
  every (25)-supersolution has $M(\frac14,0)\ge\frac1{16}$.
- Theorem D: for $|x|-\Lambda y$ no real $M$ satisfies (29), for any $\Lambda>0$. For $\Lambda=\frac\pi2$ the cube bound with
  $F=|x|$ holds (Ben-Efraim–Lust-Piquard; the normalization matches the source's $\partial_j$) and is attained by constants.

Theorem C (the least two-point supersolution is the value function of a relaxed cube problem) is correct, including the
degenerate concatenation case $y_\epsilon=0$. I exercised that case by realizing the Theorem D tree as an explicit relaxed pair
on $\{-1,1\}^{10}$: all constraints hold exactly and the value is $\frac{13}4-\pi$.

**N209 as posed is answered: NO** (Theorems A, B, D). The answer survives every reasonable reading: with or without
monotonicity in $y$, the vector form of the companion C. R. note, (29) restricted to $|b|\le y$, the sharp $F$, and (for
Theorems B and D) a bounded range $J\ni0$. The second half of the question ("identify the extremal problem for $M$") is
answered by Theorem C.

**Literature.** None of the works citing the source (7 in OpenAlex, 9 in a second bibliographic citation index), and no later
work of the authors that I found, addresses necessity. One of the authors restated the question as open in 2018 lecture
slides. So the negative answer and Theorems A, B, C (cube realization), D(i) and Corollary D1 are NEW AS FAR AS WE CAN TELL.
Theorem D(ii) is KNOWN (Ben-Efraim–Lust-Piquard 2008; also quoted in the source). Contrary to the constructor's tags, the
substance of TP4 and the "conditional" item §8(3b) are also KNOWN: Davis' constant $\nu_1=s_1\approx1.30693$ is sharp already
for mean-zero dyadic $g$. The source itself says so (src L185–191, citing Davis 1976), and Wang (Trans. AMS 1991) states it for
Haar functions. Also, $\sigma(1)=1$, the conjecture that TP6 says the method cannot reach, was proved in 2026 by a different
(set-function) two-point method.

**Required fixes** (none affects the answer to N209): F1 re-tag TP4 / §8(3b) as known and correct "$C_D\approx1.303$"; F2 update
the context of TP6; F3 the obstacle of Theorem B is locally Lipschitz, not Lipschitz. Recommended additions R1–R5 are in §5.

## 2. FINAL VERDICT per claim

| Claim | Verdict | Novelty |
|---|---|---|
| Interpretation (NOTE §2: Q, Q-tight, Q-right) | VALID | — |
| Lemma 1 (a)(b)(c) | VALID | standard tools; (a) removes the footnote's $C^1$ hypothesis (minor; new as far as we can tell) |
| Lemma 2 | VALID | KNOWN (standard Walsh–Fourier) |
| Lemma 3 | VALID | elementary; NEW AS FAR AS WE CAN TELL |
| Theorem A (i)(ii)(iii) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem A, Remarks 1–3 | VALID (R4, a one-line note) | one-sided Poincaré constant $\frac43$: not found in the literature |
| Theorem B (i)(ii)(iii), Remarks | VALID WITH FIXES (F3, wording) | NEW AS FAR AS WE CAN TELL |
| Theorem C (i)(ii)(iii), Corollary C1 | VALID | general principle standard; the relaxed-cube realization NEW AS FAR AS WE CAN TELL |
| Theorem D (i) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem D (ii) | VALID (R1, normalization remark) | KNOWN |
| Corollary D1, Theorem D Remarks | VALID; Remark (1) WITH FIXES (F1) | NEW AS FAR AS WE CAN TELL |
| TP4 = §8(3a), computer-assisted $0.78393<\sqrt{2/\pi}$ | VALID WITH FIXES (F1) | KNOWN in substance (weaker than Davis–Wang) |
| §8(3b), tagged "conditional" | VALID WITH FIXES (F1): not conditional, a known theorem | KNOWN |
| TP5 (numerics) | reproduced | — |
| TP6 = §8(2) | VALID WITH FIXES (F2) | barrier NEW AS FAR AS WE CAN TELL; $\sigma(1)=1$ itself proved elsewhere (2026) |
| TP7 = §6 Remark 2 | VALID | direct consequence of Harper's inequality |
| Q-tight background | VALID | elementary |
| **N209 (P120-Q4) as posed** | **answered: NO** | NEW AS FAR AS WE CAN TELL |

## 3. Detailed checks

### 3.1 Interpretation against the source
1. *Text.* src L505–516: $\widetilde O$ is real valued; the targets are $f:\{-1,1\}^n\to\mathbb R$ for all $n\ge1$; (28) is
   $M\ge\widetilde O$; (29) is the two-point inequality; (30) gives $\mathbb E\widetilde O(f,|\nabla f|)\le M(\mathbb Ef,0)$. The
   source says it is unclear whether (28)–(29) "are necessary to obtain the bound $\mathbb E\widetilde O(f,|\nabla f|)\le
   M(\mathbb Ef,0)$", and then "we do not know what is the corresponding extremal problem for $M$, i.e., what is the right
   Bellman function $M$". The bound involves $M$ only through $M(\cdot,0)$. So the only non-vacuous reading is the NOTE's Q:
   given a valid cube bound $F$, must some $M$ satisfy (28)–(29) with $M(\cdot,0)\le F$? This is exactly the dyadic converse
   of src L490–504 (the Bellman function (27) satisfies (24)–(25) and is the least such function), which the source says
   fails to transfer because cube test functions do not concatenate. The project catalogue's statement of N209
   (`catalog/openness/G_prob_comb.md`, P120-Q4) is the same.
2. *Roles of (28) and (29).* (28) is the obstacle and (29) the main inequality. With $b=0$, (29) is (25) (src L565: "(29)
   clearly implies (25)"). So obstructions to (25) (Theorems A(iii), B(iii)) are obstructions to (29).
3. *Monotonicity in $y$.* The source's induction uses $M$ non-increasing in $y$. Footnote 1 (src L516) derives concavity in $y$
   from (29) with $a=0$, and $M_y(x,0)\le0$ from $y=b=0$, $a\to0+$, "if $M$ is $C^1$". Lemma 1(a) gets monotonicity with no
   regularity at all. So Q is the same question with or without a monotonicity requirement. In any case, adding requirements
   only shrinks the class, so the negative answers would stand.
4. *The instance $a=0$.* The footnote itself applies (29) with $a=0$, so $a=0$ is admissible in the authors' own reading. The
   "split" of Theorem D ($a=0$, $b=y$, children $(x,2y)$ and $(x,0)$) is exactly this instance. It is not an artefact of
   quantifying over all $b$: the cube induction (via the vector form, Lemma 1(b)) uses (29) at $(x,Y)$ with
   $B=\frac12(\|\mathbf y+\mathbf b\|-\|\mathbf y-\mathbf b\|)$, so it needs exactly the range $|B|\le Y$, and every move of
   Theorem D satisfies $|b|\le y$. Under that restriction, monotonicity is no longer automatic: Lemma 1(a) uses $a=0$ with
   $|b|>y$. Sufficiency then needs the footnote's $C^1$ argument, which still works (concavity on $[0,\infty)$ from $a=0$,
   $|b|\le y$, plus $M_y(x,0)\le0$), or monotonicity as a hypothesis. Necessity is not rescued: the Theorem D tree argument
   uses only (29) at its nodes and $M\ge\widetilde O$ at its leaves, with no monotonicity or finiteness (point 5).
5. *Real-valuedness.* The source evaluates $M(\mathbb Ef,0)$ as a bound, so $M$ is real valued. Under $M(\cdot,0)\le F<\infty$
   this is automatic: (29) with $y=a=0$ gives $M(x,|b|)\le M(x,0)\le F(x)$, and $M\ge\widetilde O>-\infty$. Hence "no real $M$"
   (Theorems A(iii), D(i)) means exactly "Q fails". By Lemma 1(a), even $(-\infty,\infty]$-valued solutions are $\equiv+\infty$ on
   every vertical line where they are infinite at one point. In any case, the tree and dyadic inductions of Theorems A, B and
   D give $M(p,0)\ge$ (tree value) also for $(-\infty,\infty]$-valued $M$, since $M\ge\widetilde O>-\infty$ excludes
   $\infty-\infty$. So the negative answers hold for extended-valued $M$ as well.
6. *Vector form.* The companion C. R. note (C. R. Math. Acad. Sci. Paris 355 (2017) 1072–1076, eq. (8)) states the condition
   for $\mathbf y,\mathbf b\in\mathbb R^N$, all $N\ge1$. $N=1$ is (29), and Lemma 1(b) derives the vector form from (29). The
   two formulations define the same class.
7. *Sharp $F$.* Theorem B uses the best possible $F=B_K$; Theorem D(ii) uses $F=|x|$, attained by constants.
8. *Bounded range* (the NOTE's Q-J). Not claimed by the constructor. It holds for Theorems B and D; see R2 in §5.
9. *Regularity of $\widetilde O$.* All three obstacles are non-increasing in $y$, as in every application in the source.
   Theorem A's obstacle is $C^1$, with a real-analytic variant (Remark 2). For Theorem D, the smooth obstacle
   $\sqrt{x^2+\varepsilon^2}-\Lambda y\ge|x|-\Lambda y$ has the valid cube bound $F=|x|+\varepsilon$ (at $\Lambda=\frac\pi2$), and
   still no supersolution by Corollary D1. So no smoothness requirement on $\widetilde O$ rescues necessity.

Verdict: VALID. I found no reading of the source under which the examples fail to answer the question.

### 3.2 Lemma 1
(a) (29) with $(y,a,b)=(t,0,h)$, $t\ge0$, reads $2\varphi(t)\ge\varphi(|t+h|)+\varphi(|t-h|)$ for $\varphi(t)=M(x,|t|)$.
Evenness extends this to $t<0$ ✓. Dichotomy: $2\varphi(s/2)\ge\varphi(s)+\varphi(0)$ with $\varphi>-\infty$, and
$2\varphi(0)\ge2\varphi(s)$ ✓. Bernstein–Doetsch applies because $\varphi\ge\widetilde O(x,|\cdot|)$ is bounded below on bounded
intervals ✓. An even concave function is non-increasing on $[0,\infty)$ ✓ (the $\lambda$ formula checked).
(b) $Y=\frac12(u_++u_-)\ge\|\mathbf y\|$ by the triangle inequality, $Y\pm B=u_\pm$, then (29) at $(x,Y)$ with $(a,B)$, and
monotonicity from (a) ✓.
(c) Only (25) is used; $S_k$ is constant on rank-$k$ intervals ✓; $+\infty$ case trivial ✓.
Verdict: VALID.

### 3.3 Lemmas 2 and 3
Lemma 2: $\partial_jw_S=\mathbf 1_{j\in S}w_S$ under the half-difference convention, so $\mathbb E|\nabla f|^2=\sum|S|\hat f(S)^2$ ✓;
$V$ is odd ✓. Lemma 3: $\mathbb E[\phi(f)-|\nabla f|^2]=\mathbb E\psi(f)+(\mathbb Ef^2-\mathbb E|\nabla f|^2)\le x^2+\mathbb E[\psi(f)-R^2]$,
pointwise $\psi(x+V+R)-R^2\le\Psi(x+V)$, then symmetrization in $V$ ✓. Verdict: both VALID.

### 3.4 Theorem A
- (i) Recomputed by hand. $\Psi(s)=\frac13s^2$ for $s\ge0$ (maximizer $r=s/3$) and $-\frac12s^2$ for $s<0$ (maximizer
  $r=-s/2$; the branch $s+r>0$ gives $<-\frac34s^2$). $\sup\Theta_x=2x^2$ for $x\ge0$ (at $v=5x$; the identity
  $\frac16(x+v)^2-\frac14(v-x)^2=2x^2-\frac1{12}(v-5x)^2$ checked). $\sup\Theta_x=-\frac12x^2$ for $x<0$. Total bound
  $F_A(x)=3x_+^2+\frac12x_-^2$ ✓.
  Independent numerics (`code_audit/cube_numerics.py`): maximizing $(\mathbb E\widetilde O(f,|\nabla f|)-F_A(\mathbb Ef))/\mathbb Ef^2$
  over $n\le7$ (40 random and structured starts per $n$, L-BFGS) gives at most $-0.1958$ ($n=1$) and $-0.1359$ ($n=2,\dots,7$).
  The bound is never violated.
- (ii) Exact (`code_audit/exact_checks.py`, symbolic): with $\mu=\frac18$, the lower bound is
  $\frac{21}{2048}N^2+\frac{35}{128}Np+\frac5{32}p^2\to\infty$ ✓.
- (iii) Lemma 1(c) and (ii) ✓.
- Remarks. Remark 1: the $s<0$ step "$\psi(s+r)-r^2<(c-2)r^2\le-\frac12s^2$" needs $c\le\frac32$. This holds in the stated range
  $1<c<\frac43$. In fact $\Psi(s)=-\frac12s^2$ for $s<0$ for all $c<2$, since $r\mapsto(c-1)(s+r)^2-r^2$ is concave and decreasing
  on $r\ge-s$. The $c^*$ dichotomy argument is correct. Remark 2: $\frac5{16}(t+\sqrt{t^2+1})^2-\frac54t_+^2$ is bounded ✓.
  Remark 3: at $c=\frac43$, $\Psi(s)=\frac12s|s|$ and $\Theta_0\equiv0$ ✓.

Verdict: VALID.

### 3.5 Theorem B
- (i) Since $d$ is 1-Lipschitz, $d(s+r)\ge(\delta-|r|)_+$; the minimum of $K(\delta-u)_++u^2$ over $u\ge0$ is $H_K(\delta)$ ✓.
- (ii) At $x=\frac14$, checked all three ranges of $v$ by hand. On $[0,\frac14]$ the two distances are $\frac14\pm v$, both
  $\le\frac12\le\frac K2$ (this uses $K\ge1$). On $[\frac14,\frac34]$ they are $\frac34-v$ and $v-\frac14$, with sum $\frac12$. For
  $v\ge\frac34$, $H_K(d_2)\ge H_K(\frac12)=\frac14$. So the infimum is $\frac18$ and $F_K(\frac14)=0$ ✓.
  Attainment, exact: for $f=\mathbf 1\{x_1=x_2=1\}$, $\mathbb Ef=\mathbb Ef^2=\mathbb E|\nabla f|^2=\frac14$ and
  $\mathbb E\widetilde O_K=0$.
- (iii) Exact dyadic computation: $g=\mathbf 1_{[0,1/4)}$ gives $\int g=\frac14$, $\int S^2=\frac3{16}$, value $\frac1{16}$ ✓.
- Remark 1 ($0<K<1$): the infimum is positive, since both distances cannot vanish at once ✓. Remark 2 (Harper): ✓.
- Wording: "$\widetilde O_K$ (Lipschitz, …)" is false, because $x^2-y^2$ is not globally Lipschitz. It is continuous and
  locally Lipschitz, which is all that is used (F3).

The least supersolution is finite here, since $x^2-y^2\ge\widetilde O_K$ itself satisfies (29). So the gap $\frac1{16}$ is
between two real functions.

Verdict: VALID WITH FIXES (F3, wording only).

### 3.6 Theorem D
**(i)** The moves are dyadic moves ((29) with $b=0$) and splits ((29) with $a=0$, $b=y$). Splits do not change $x$, and the
split leaf is $(x,0)$. In the $(m,k)$ tree:
- Inductively $Y_j=2^{k(j-1)}\sqrt j$, since $Y_{j+1}^2=4^{kj}+4^k\cdot4^{k(j-1)}j$ ✓.
- The mass reaching layer $j$ is $\mu_j=2^{-k(j-1)}$ ✓.
- $a_j\ge\sum_{i<j}a_i$, so $\mathbb E|x_j|=a_j$ ✓.
- The split leaves of layer $j$ contribute $\mu_j(1-2^{-k})a_j=1-2^{-k}$, and the final leaves contribute
  $\mu_m(a_m-\Lambda Y_m)=1-\Lambda\sqrt m$ ✓.

Exact symbolic recursion over the actual tree (`code_audit/exact_checks.py`) for
$(m,k)=(4,2),(3,3),(2,1),(5,2),(6,1)$ gives
$\frac{13}4-2\Lambda,\ \frac{11}4-\sqrt3\Lambda,\ \frac32-\sqrt2\Lambda,\ 4-\sqrt5\Lambda,\ \frac72-\sqrt6\Lambda$, equal to the closed form
in every case. At $\Lambda=\frac\pi2$, $(4,2)$ gives exactly $\frac{13}4-\pi=0.1084073464102067615\ldots>0$ (depth 10).

The inequality $M(0,0)\ge$ (tree value) uses (29) at internal nodes and $M\ge\widetilde O$ at leaves; $M\ge\widetilde O>-\infty$
rules out $\infty-\infty$ ✓. Scaling: $\widetilde O$ is 1-homogeneous and (29) is invariant under $(x,y,a,b)\mapsto t(x,y,a,b)$,
so $M(0,0)\ge t(\frac{13}4-\pi)$ for every $t>0$ ✓. For general $\Lambda$, take $k=2$ and $\sqrt m\ge\frac43\Lambda$ ✓.

Cross-check with Theorem C (`code_audit/tree_as_relaxed_pair.py`). The $(4,2)$ tree, built as a relaxed pair on
$\{-1,1\}^{10}$ by the concatenation of Theorem C(i), has constraint residual $0$ and
$\mathbb E[|f|-\frac\pi2|G|]=0.108407346410$. The cube value of the same $f$ is $-9.73$: a concrete instance of the
relaxed/cube gap.

Corollary D1 ✓: if $M\ge\widetilde O\ge\kappa|x|-\Lambda y-C$ satisfies (29), then so does $(M+C)/\kappa\ge|x|-(\Lambda/\kappa)y$,
which (i) forbids.
Remark (1): correct as a statement, but the threshold is $C_D=\nu_1$ exactly (F1).

Verdict: VALID.

**(ii)** Normalization. The source uses $\partial_jf=\frac12(f-f\circ S_j)$ (src L117–123). It quotes Ben-Efraim–Lust-Piquard
as $\frac2\pi\,\mathbb E|f-\mathbb Ef|\le\mathbb E|\nabla f|$ at $p=1$ ((3), src L168–169), and again as $T_1=c_1\ge\frac2\pi$
(src L640, L651). Independent derivation with this convention (the semigroup
proof of Ivanisvili–Li–van Handel–Volberg, arXiv:1811.05584, §2): with $P_t=e^{-tL}$, $L=\sum_j\partial_j$ ($\partial_j^2=\partial_j$)
and $\|g\|_\infty\le1$, one has pointwise $|\nabla P_tg|\le e^{-t}(1-e^{-2t})^{-1/2}$. Hence
$$\mathbb E[(f-\mathbb Ef)g]=\int_0^\infty\sum_j\mathbb E[\partial_jf\,\partial_jP_tg]\,dt\le\mathbb E|\nabla f|\int_0^1\frac{du}{\sqrt{1-u^2}}=\frac\pi2\,\mathbb E|\nabla f| .$$
So $\mathbb E|f|-\frac\pi2\mathbb E|\nabla f|\le|\mathbb Ef|$, with equality for constants ✓. The same normalization is stated
explicitly in Beltran–Ivanisvili–Madrid and in Durcik–Ivanisvili–Roos–Xie (both use the half-difference $D_j$). The conclusion
does not depend on the constant anyway: Talagrand's $T_1>0$ gives some finite $\Lambda$, and (i) covers every $\Lambda>0$.

Numerically (`cube_numerics.py`), $\mathbb E|\nabla f|/\mathbb E|f-\mathbb Ef|\ge1.000$ in all trials with $n\le5$, consistent
with the bound $2/\pi$.

Verdict: VALID (KNOWN, cited correctly).

### 3.7 Theorem C
- Identity: $\mathbb E[\partial_jf\mid\mathcal F_j]=\frac12(\mathbb E[f\mid\mathcal F_j]-\mathbb E[f\mid\mathcal F_j]\circ S_j)=d_jf$ ✓.
  The cube ($G_0\equiv y$, $G_j=\partial_jf$) and dyadic ($G_j=d_jf$) choices are members ✓.
- (i) Concatenation, with the new coordinate $\epsilon$ placed first:
  - $\mathbb Ef=x$ ✓ and $\mathbb EG_0=y$ ✓.
  - New constraint: $\mathbb E[G_1\mid\epsilon]=\epsilon a=\mathbb E[\partial_1f\mid\epsilon]$ ✓.
  - Old constraints are unchanged, because the old pairs are reproduced on each half and old $\partial_j$ act within halves ✓.
  - $|G|^2=|G^\epsilon|^2$, since $(y+\epsilon b)^2+a^2=y_\epsilon^2$ ✓.
  - Degenerate case $y_\epsilon=0$: then $a=0$ and $y+\epsilon b=0$, and $(G_0,G_1)=(G_0^\epsilon,0)$ meets both constraints ✓.
  - Padding with trailing dummies ✓.

  All of this is confirmed numerically (`cube_numerics.py`: 400 random relaxed pairs and 200 random concatenations, residual
  $<10^{-15}$) and exactly on the Theorem D tree (§3.6), which uses the degenerate case at every split.
- (ii) Minimality: on an atom of $\mathcal F_{k-1}$, $X_k=\xi+x_ka$ and $Y_k=(\mathbf y+x_k\mathbf b,\;x_ka)$, so
  $\|Y_k\|^2=\|\mathbf y\pm\mathbf b\|^2+a^2$. Then Lemma 1(b) applies, and backward induction gives
  $\mathbb E\widetilde O(f,|G|)\le M(x,y)$ ✓. Numerically, real supersolutions ($x^2-y^2$ and $\mathrm{Re}(x+iy)^{3/2}$) are
  never exceeded by random relaxed pairs (maximum gaps $-1.6\cdot10^{-5}$ and $-1.9\cdot10^{-5}$).
- (iii) If some $M$ exists, then $\mathbf M\le M<\infty$, $\mathbf M\ge\widetilde O$ ($n=0$), and $\mathbf M$ satisfies (29) by (i),
  so $\mathbf M(\cdot,0)\le F$. The converse is the relaxed inequality at $y=0$ ✓.

The characterization is the cube form of the standard principle that the least solution of a family of two-point
concavity conditions above an obstacle is the value of the associated finite-tree (martingale) game. The new content is
that this game is realized exactly by the relaxed cube pairs.

Verdict: VALID.

### 3.8 Ledger items TP4–TP7 and numerics
- **TP4 / §8(3a).** The certificate is rigorous: $\theta^*$ is the root of $r_4(\theta)=1$, bracketed by the intermediate value
  theorem. All quantities are enclosed in 50-digit interval arithmetic over the bracket, the backward recursion is exact for
  the stopped chain, and the resulting enclosure of the ratio exceeds $\sqrt{\pi/2}$. The object is a finite dyadic
  (Paley–Walsh, predictable step) martingale of rank $\le1001$. An independent forward propagation at 60 digits
  (`code_audit/cert_forward.py`) gives $\theta^*=0.29632633823652137\ldots$, the down-move identities to $10^{-62}$,
  $\int|g|=29.4767570766030\ldots$, $\int S(g)=23.1075280872640\ldots$ and ratio $1.27563437184999\ldots$, matching
  `l1_certificate.out`.

  Known in substance, however. The source states (Davis02), $\|B_T\|_p\le s_p\|T^{1/2}\|_p$ for $0<p\le2$, as sharp (src
  L185–189). It adds (src L191, citing Davis 1976): "the same sharp estimates … hold with $B_T$ replaced by an integrable
  function $g$ on $[0,1]$ with mean zero, and $T^{1/2}$ replaced by the dyadic square function of $g$". Wang (Trans. AMS 328
  (1991) 393–419, cited in the source) says in the abstract that the constants $\nu_p$ "are also best possible for the
  Marcinkiewicz–Paley inequalities for Haar functions", and in §1 "The constants are also the best in the Haar case". (If an
  approximating Haar series has a constant first term, one extra fair dyadic step removes it without changing $\int|g|$ or
  $\int S(g)$.) Hence $\sup\{\int|g|/\int S(g):g\text{ mean-zero finite dyadic}\}=\nu_1=s_1=1.3069297277\ldots$.

  Consequently (25)-certificates (obstacle $|x|-y/c$, $M(x,0)\le|x|$) exist **iff** $c\le1/\nu_1=0.76515\ldots$. For "if", the
  dyadic Bellman function is real when $\Lambda\ge\nu_1$, and
  $\int|g|-\nu_1\int S(g)\le|p|+\int|g-p|-\nu_1\int S(g-p)\le|p|$. So §8(3b) is not conditional, the computer-assisted bound
  $0.78393$ is a weaker corollary, and the value-iteration threshold $1.3030$ (§8(3), §9 Remark (1), §10, NOTE TP8) is a grid
  underestimate of $\nu_1$ (F1).
- **TP5.** Reproduced (`cube_checks.out` identical).
- **TP6 / §8(2).** Exact check: $S(g_\star)^2=\frac12,\frac12,\frac32,\frac32,\frac12,\frac12,\frac32,\frac32$ on the eighths, and
  $\int S(g_\star)=\sqrt{\frac{\sqrt3}4+\frac12}=\cos15^\circ$ (symbolic difference $0$). The logic is correct for (25), hence for
  (29). The context is outdated: Durcik–Ivanisvili–Roos–Xie (arXiv:2602.20462, 2026), Theorem 1.3, gives
  $\|\nabla f\|_1\ge\|f-\mathbb Ef\|_1$ for Boolean $f$. For $f=\mathbf 1_A$ with $|A|=\frac12$, $|\nabla f|=\frac12\sqrt{w_A}$,
  so $\mathbb E\sqrt{w_A}\ge1$, i.e. $\sigma(1)=1$. Their proof is an induction on a two-point inequality for set functions
  (Kahn–Park type), not a function of $(x,y)$ satisfying (25)/(29). So TP6 is a limitation of the (25)/(29) method only (F2).
- **TP7.** $\mathbb E|\nabla\mathbf 1_A|^2=\frac14\mathbb Ew_A\ge\frac12\mu\log_2\frac1\mu$ (Harper), which equals $\frac14$ at
  $\mu=\frac14$, versus $\int S(\mathbf 1_A)^2=\frac3{16}$ dyadically ✓.
- **Q-tight background.** The $n=1$ test makes $\phi-t^2$ midpoint concave; locally bounded below suffices for concavity;
  then (29) for $\phi(x)-y^2$ reduces to $2\phi(x)\ge\phi(x+a)+\phi(x-a)-2a^2-2b^2$ ✓.

### 3.9 Reruns and audit code
- Reruns (outputs in `/tmp`, not in the repository): `l1_split_tree.py`, `l1_certificate.py` (0.13 s) and `cube_checks.py`
  (26 s). All three reproduce the stored `.out` files exactly (empty `diff`).
- `code_audit/exact_checks.py`: Theorem D tree values (symbolic), Theorem B values, TP6, and the Theorem A(ii) coefficient.
- `code_audit/cube_numerics.py`: Theorem A(i) optimization ($n\le7$), the $L^1$ ratio, and Theorem C random relaxed pairs and
  concatenations.
- `code_audit/cert_forward.py`: independent forward propagation of the §8(3a) chain.
- `code_audit/tree_as_relaxed_pair.py`: the Theorem D trees realized as relaxed pairs (Theorem C(i)), with exact constraint
  check.

## 4. Literature

### 4.1 Searches done (2026-12-07)
- OpenAlex: the source is W2623512859 (DOI 10.19086/da.3113). `filter=cites:W2623512859` returns 7 works:
  - Beltran–Ivanisvili–Madrid, *On sharp isoperimetric inequalities on the hypercube*, Trans. AMS (2026), arXiv:2303.06738;
  - Cordero-Erausquin–Eskenazis, *Discrete logarithmic Sobolev inequalities in Banach spaces*, J. London Math. Soc. (2024),
    arXiv:2304.03878;
  - Ivanisvili–Li–van Handel–Volberg, *Improving constant in end-point Poincaré inequality on Hamming cube*, arXiv:1811.05584;
  - Ivanisvili–Russell, *Exponential integrability in Gauss space*, Anal. PDE 16 (2023) 1271–1288 (arXiv:2004.09704, titled
    there *Exponential integrability for log-concave measures*);
  - Ivanisvili–Volberg, *Martingale transform and square function: some weak and restricted weak sharp weighted estimates*,
    arXiv:1711.10578;
  - Li–Volberg, *Poincaré type and spectral gap inequalities with fractional Laplacians on Hamming cube*, arXiv:1802.04411;
  - Nayar–Rutkowski, *A short direct proof of the Ivanisvili–Volberg inequality*, Lecture Notes in Math. (2023).
- A second bibliographic citation index: 9 citing works. It adds the Vasyunin–Volberg monograph *The Bellman function technique
  in harmonic analysis* (2020), the companion C. R. note *Hamming cube and martingales* (OpenAlex W2763135263, itself cited 9
  times), and Zhang–Yang, *Sharp $p/\log p$ bounds for metric $X_p$ inequalities and arbitrary Rademacher chaos*
  (arXiv:2609.26287, 2026).
- Full text read and searched ("necess", "two-point", "two point", "Bellman", "supersolution", "converse"): the C. R. note;
  the TeX sources of arXiv:1811.05584, 2303.06738, 2304.03878, 2004.09704, 1802.04411 and 2609.26287; arXiv:2602.20462
  (Durcik–Ivanisvili–Roos–Xie, *Sharp isoperimetric inequalities on the Hamming cube II: the critical exponent*, 2026).
  arXiv:1711.10578 (TeX source) cites the C. R. note only in passing, in a list of isoperimetric-type PDE methods, and
  never uses "necessary". Abstract only for the Nayar–Rutkowski paper (a direct proof of a sufficiency-type inequality).
  Table of contents and preview only for the monograph.
- Lecture slides by A. Volberg (ICMAT, 29 May 2018), slide 33: the necessity question is restated as open.
- Davis/Wang: G. Wang, *Sharp square-function inequalities for conditionally symmetric martingales*, Trans. AMS 328 (1991),
  no. 1, 393–419 (abstract, §1, §11); A. Osękowski, *Weak type inequalities for conditionally symmetric martingales*
  (introduction: Wang's constants are best "even if we restrict ourselves … to dyadic martingales"); B. Davis, *On the $L^p$
  norms of stochastic integrals and other martingales*, Duke Math. J. 43 (1976), no. 4, 697–704. Davis was read through the
  summaries in the source (src L185–191, L225) and in Wang; the article itself was not accessible. Both are in the source's
  bibliography.
- General web searches, several phrasings: "two-point inequality" with "necessary" and "Hamming cube" Bellman; least
  supersolution on the Hamming cube; relaxed Bellman function on the cube; impossibility of an $L^1$ Poincaré inequality by a
  two-point function; one-sided Poincaré $\mathbb E|\nabla f|^2\ge c\,\mathbb Ef_+^2$. Nothing relevant beyond the above.
- The project catalogue's own searches (2026-12-06, `catalog/openness/G_prob_comb.md`) also found nothing.

### 4.2 Findings
- **Necessity of (28)–(29).** Not addressed in any work found, and no counterexample is known. The question was restated as
  open in 2018. The C. R. note's question list does not mention it.
- **$L^1$ via two-point functions.** The "Bellman-type" proofs of Ivanisvili–Li–van Handel–Volberg are semigroup arguments, not
  functions satisfying (29), so there is no conflict with Theorem D. The source observes that its own dual functions
  degenerate as $p\to1$ ($s_{p'}\to0$), but it claims nothing about all $M$. Theorem D's impossibility for every $\Lambda>0$
  was not found anywhere.
- **Davis–Wang** (§3.8): TP4 and §8(3b) are known in substance. The dyadic sharpness of $s_1$ for mean-zero $g$ is stated in
  the source itself (src L191).
- **$\sigma(1)=1$**: proved in arXiv:2602.20462 (2026). Earlier, Beltran–Ivanisvili–Madrid had $\sigma(1)\ge\sqrt{2^{3/2}-2}\approx0.91$.
- **Theorem C.** The principle "least supersolution = value of the tree game" is standard in Bellman-function theory (the
  dyadic converse in the source; "Bellman induction" in the monograph). Its realization by relaxed cube pairs was not found.
- **One-sided Poincaré** ($\frac43$ proved, $\frac85$ numerical): not found.

### 4.3 Novelty per claim
- NEW AS FAR AS WE CAN TELL:
  - the negative answer to N209;
  - Theorems A, B, D(i), and Corollary D1;
  - Theorem C as a statement about the cube;
  - Lemma 3;
  - Lemma 1(a) as a $C^1$-free form of the footnote (minor);
  - the TP6 barrier and its explicit witness;
  - the explicit TP4 witness, though not its conclusion.
- KNOWN:
  - Theorem D(ii) (Ben-Efraim–Lust-Piquard 2008, quoted in the source; semigroup proof in arXiv:1811.05584);
  - Lemma 2 (standard);
  - TP4's conclusion and §8(3b) (Davis 1976; Wang 1991; stated in the source, src L191);
  - Harper's inequality used in TP7;
  - the general least-supersolution principle behind Theorem C;
  - $\sigma(1)=1$ (2026).

### 4.4 Is N209 answered as posed?
Yes. The catalogue asks: "If $\mathbb E\widetilde O(f,|\nabla f|)\le F(\mathbb Ef)$ holds for all $n$ and all real $f$ on
$\{-1,1\}^n$, must there be $M\ge\widetilde O$ with $M(\cdot,0)\le F$ satisfying (29) for all $x,a,b$ and $y\ge0$?" The answer
is **NO**:
- Theorem A: no real $M$ at all, for an explicit continuous obstacle with a valid cube bound.
- Theorem B: the best $F$ is attained, and every supersolution exceeds it by $\frac1{16}$.
- Theorem D: the $L^1$-Poincaré obstacle $|x|-\frac\pi2y$ with $F=|x|$, tight at constants; no real $M$ for any $\Lambda$.

The catalogue's "Equivalently: identify the extremal problem whose value function is the least such $M$" is answered by
Theorem C. The least $M$ is the value function of the relaxed cube problem, which strictly dominates the cube problem in
general (Theorems A, B, D). Status recommendation: SOLVED (negative), pending the blind reconstruction required by the
protocol.

## 5. Fixes

### Required (fully specified)
**F1 (TP4, §8(3a)–(3b), §9 Remark (1), §10, §11 item 5; NOTE TP4 and TP8).**
- In `constructor_A.md` §8(3b), replace the tag "[conditional on Davis' constant $s_1$ being approached by dyadic martingales]"
  by "[known: stated in the source, src L185–191 ((Davis02) and the sentence after it), citing B. Davis, Duke Math. J. 43
  (1976) 697–704; G. Wang, Trans. Amer. Math. Soc. 328 (1991) 393–419, abstract and §1: $\nu_p$ is best possible also for Haar
  functions]".
- Replace its text by: "$\sup\{\int|g|/\int S(g): g$ mean-zero finite dyadic$\}=\nu_1=s_1=1.30692972\ldots$ (a constant first
  term is removed by one extra fair dyadic step). Hence a function $M\ge|x|-y/c$ with (25) and $M(x,0)\le|x|$ exists iff
  $c\le1/\nu_1=0.76515\ldots$. For 'if', the dyadic Bellman function is real for $\Lambda\ge\nu_1$, and
  $\int|g|-\nu_1\int S(g)\le|p|$ when $\int g=p$."
- In §8(3a), append to the tag: "a weaker explicit instance of the known value $\nu_1$ (§8(3b))".
- In NOTE TP4, replace "Two-point (even dyadic) certificates … need $c<0.78393<\sqrt{2/\pi}\approx0.79788$" and the
  "[conditional …]" sentence by: "[known, Davis 1976 / Wang 1991] Dyadic (25)-certificates of
  $c(\mathbb E|f|-|\mathbb Ef|)\le\mathbb E|\nabla f|$ exist iff $c\le1/\nu_1\approx0.7652<\sqrt{2/\pi}$. An explicit finite
  witness with ratio $1.27563$ is computer-verified (ca §8(3a)). (29)-certificates exist for no $c>0$ (TP8)."
- In §9 Remark (1), §8(3) and NOTE TP8, replace "numerically (the threshold is) $\approx1.303$ / $C_D\approx1.303$" by
  "$C_D=\nu_1\approx1.30693$ (Davis 1976; Wang 1991); the grid value iteration's $1.3030$ underestimates it".
- In §10, add "(true value $\nu_1=1.30693$)" after "$\Lambda^*\in[1.3030,1.3031]$".
- Delete §11 item 5 (resolved).

**F2 (TP6, §8(2), §11 item 4; NOTE TP6).**
- In §8(2), replace "In particular it cannot prove the natural conjecture $\sigma(1)=1$ (exhaustive search for $n\le4$ gives
  1)." by: "In particular it cannot prove $\sigma(1)=1$, although this is true. Durcik–Ivanisvili–Roos–Xie (arXiv:2602.20462,
  2026), Theorem 1.3 ($\|\nabla f\|_1\ge\|f-\mathbb Ef\|_1$ for Boolean $f$), applied to $f=\mathbf 1_A$ with $|A|=\frac12$, gives
  $\mathbb E\sqrt{w_A}\ge1$. Their proof inducts on a two-point inequality for set functions (Kahn–Park type), not on a function of
  $(x,y)$ satisfying (25)/(29). Earlier bound: $\sigma(1)\ge\sqrt{2^{3/2}-2}\approx0.91$ (Beltran–Ivanisvili–Madrid)."
- In NOTE TP6, replace "(in particular not $\sigma(1)=1$)" by "(in particular not $\sigma(1)=1$, which holds by a different
  method: arXiv:2602.20462)".
- In §11 item 4, add "the target value $\sigma(1)=1$ is known (arXiv:2602.20462)".

**F3 (Theorem B statement, §6).** Replace "(Lipschitz, non-increasing in $y$)" by "(continuous, locally Lipschitz,
non-increasing in $y$)". Do the same in any summary that calls this obstacle "Lipschitz".

### Recommended (optional, fully specified)
- **R1 (Theorem D(ii)).** After "(ii) … cited", add: "Normalization: with $\partial_jf=\frac12(f-f\circ S_j)$ as in the source, the
  source states $c_1=T_1\ge2/\pi$ (its §3.5). Self-contained proof [arXiv:1811.05584, §2]: for $\|g\|_\infty\le1$,
  $|\nabla P_tg|\le e^{-t}(1-e^{-2t})^{-1/2}$, so $\mathbb E[(f-\mathbb Ef)g]=\int_0^\infty\mathbb E\langle\nabla f,\nabla P_tg\rangle dt\le\frac\pi2\mathbb E|\nabla f|$."
- **R2 (scope, after Corollary D1).** Add: "Bounded ranges. If $f$ takes values in an interval $J$ with $0\in\mathrm{int}\,J$ and
  (29) is required only when $x\pm a\in J$, the answer is still negative for $F=|x|$. Along the $(4,2)$ tree,
  $|x|\le1+4+16+64=85$, so the tree scaled by $t\le\mathrm{dist}(0,\partial J)/85$ stays in $J$ and gives
  $M(0,0)\ge t(\frac{13}4-\pi)>0=F(0)$. Theorem B persists for $J\supseteq[0,1]$ (its $g$ takes values in $[0,1]$). Theorem
  A(iii) uses unbounded $g$ and is claimed only for $J=\mathbb R$."
- **R3 (NOTE §3, last bullet).** Replace "No later paper addresses necessity (openness block P120-Q4)" by "No later paper
  addresses necessity: the 7 OpenAlex citers and 9 citers in a second index were checked (list in `audit_hostile.md` §4.1),
  and the question was restated as open in 2018 lecture slides by one of the authors."
- **R4 (Theorem A Remark (1)).** After the formula for $\Psi$, add: "(for $s<0$ the crude bound needs $c\le\frac32$; in fact
  $\Psi(s)=-\frac12s^2$ for $s<0$ for every $c<2$, by concavity of $r\mapsto(c-1)(s+r)^2-r^2$ on $r\ge-s$)".
- **R5 (Lemma 1(a) citation).** I could not check the theorem number "Kuczma, Thm. 6.4.2". Either verify it, or cite "the
  Bernstein–Doetsch theorem (Kuczma, *An Introduction to the Theory of Functional Equations and Inequalities*, 2nd ed., Ch. 6)".
  The statement as quoted is the standard one.
