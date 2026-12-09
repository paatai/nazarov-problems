# Blind reconstruction A — uncentered-maximal-dimension (N029), level 1

**Role.** Blind reconstructor at level 1: I was given only the hypotheses and conclusions in `blind_statements_A.md`.
**Read:** `blind_statements_A.md`, `NOTE.md` §1–§3, `paper/maximal-lower-bound/main.tex` (N024, cited as [N024]), `targets/ROLES.md`, and
published results (Lerner 2010 / F. Riesz's rising sun lemma; reverse Hardy inequality; Newton's theorem).
**Not read:** `constructor_A.md`, `code_A/`, any audit, git history. So I make no comparison with the written proofs; the
coordinator should do that.
**Scratch:** `code_blind_A/` (scripts + `.txt` outputs). All numerics are single-threaded at `nice -n 10`, and they are evidence only.

## Summary

| | status | extra hypotheses / discrepancies |
|---|---|---|
| R1 | **reconstructed (proved)** | none. The "hence" part also follows directly from [N024] and $M_{\rm cube}\le M_S$ (NOTE §3) |
| R2 | **implication reconstructed (proved)**; FPL$_{1,1}$ **proved** | the proof needs the boundary of $\{Mf>t\}$ to be null, which holds for all but countably many $t$; the remaining $t$ follow by a limit. **FPL$_{n,1}$ is plausible:** every one of the 846 tested voxel sets in $\mathbb R^2$ (and 8 in $\mathbb R^3$) admits an *exact* partition by admissible lattice squares, so $\eta=0$. No proof; FPL$_{n,1}$ implies the open problem $c_{\rm cube}(n,p)=\frac p{p-1}$ |
| R3 | **reconstructed (proved)** | none |
| R4 | **reconstructed (proved)** | none |
| R5 | (a) **proved**, (b) **proved** | none; the Chebyshev constant in (b) is crude (the true slab fraction is $\ge0.816$, while $\frac12$ is claimed) |
| R6 | **reconstructed (proved)** | none |
| R7 | **reconstructed (proved)** | the second term $\frac n2\lambda^{n-2}$ in $\kappa_n$ is **redundant**: it equals the first expression at $v=\lambda$. Harmless. The $O(n^2\lambda^2)$ holds uniformly for $\lambda\le\min(\frac16,\frac1{2n})$ with constant 2 |

No statement was found false. No extra hypotheses are needed beyond those stated, with the understanding that all functions are
non-negative and that $f\in L^p$, $f\ne0$, wherever a ratio is formed.

Conventions. A cube is a closed axis-parallel cube $Q$, with side $\ell(Q)$. Averages over open, closed or half-open cubes coincide, so $M$ may use closed
bodies. For $f\ge0$ in $L^p$, $p>1$, every $M_\lambda$ considered is sublinear and bounded on $L^p$ (it is dominated by the
uncentered operator, which is bounded). Hence $|M_\lambda f-M_\lambda g|\le M_\lambda|f-g|$, and $f\mapsto\|M_\lambda f\|_p$ is Lipschitz on
$L^p$. In particular $R_p$ is continuous on $L^p_+\setminus\{0\}$, so **every infimum $c_K(n,p)$ may be computed over $C_c^+$, or over
bounded compactly supported $f$** (density). This fact is used in R1 and R2.

---

## R2 — fractional-partition criterion

### R2.1 Three facts about $M=M_{\rm cube}$ for $f\in C_c^+(\mathbb R^n)$, $f\ne0$

(a) *$Mf$ is uniformly continuous.* Let $\omega$ be the modulus of continuity of $f$. For every $h\in\mathbb R^n$,
$Mf(x+h)=\sup_{Q\ni x}\frac1{|Q|}\int_Qf(\cdot+h)$, and $|f(\cdot+h)-f|\le\omega(|h|)$, so $|Mf(x+h)-Mf(x)|\le\omega(|h|)$.

(b) *$U_t=\{Mf>t\}$ is a bounded open set for $t>0$.* It is open by (a). If $\operatorname{supp}f\subset B$, a cube containing $x$ and meeting $B$ has
side at least $\operatorname{dist}_\infty(x,B)$, so $Mf(x)\le\|f\|_1\operatorname{dist}_\infty(x,B)^{-n}\to0$ as $|x|\to\infty$.

(c) $\partial U_t\subset\{Mf=t\}$, by (a): $\overline{U_t}\subset\{Mf\ge t\}$. The sets $\{Mf=t\}$, $t>0$, are disjoint, so
$|\{Mf=t\}|>0$ for at most countably many $t$. Call these $t$ *exceptional*.

### R2.2 Level-set inequality

**Claim.** If FPL$_{n,C}$ holds, then $\int_{U_t}f\le C\,t\,|U_t|$ for all $f\in C_c^+$ and $t>0$.

*Proof.* Fix a non-exceptional $t$, write $U=U_t$, and let $V_j$ be the union of the closed dyadic cubes of side $2^{-j}$ that meet $\overline U$.
This is a voxel set: a finite union, since $\overline U$ is compact. FPL is dilation invariant, so the lattice $2^{-j}\mathbb Z^n$ is as good as $\mathbb Z^n$.

* $\overline U\subset\operatorname{int}V_j$. For $x\in\overline U$, every closed dyadic cube of side $2^{-j}$ containing $x$ meets $\overline U$, so it
  lies in $V_j$. The cubes not containing $x$ form a locally finite family of closed sets, so their union is closed and misses $x$. Hence the cubes
  containing $x$ cover a neighbourhood of $x$.
* $V_{j+1}\subset V_j$ and $\bigcap_jV_j=\overline U$. A point at positive distance from $\overline U$ is excluded once $\sqrt n\,2^{-j}$ is smaller than that distance. Hence
  $|V_j|\downarrow|\overline U|=|U|$, using R2.1(c) and $t$ non-exceptional.
* If $Q\in\mathcal Q(V_j)$, then $Q\not\subset\operatorname{int}V_j\supset U$, so $Q$ contains a point $y\notin U$. Since $Q\ni y$,
  $\frac1{|Q|}\int_Qf\le Mf(y)\le t$.

Apply FPL$_{n,C}$ to $V_j$ and $\eta>0$. Since $f\ge0$ and $\sum_i\lambda_i1_{Q_i}\ge1$ a.e. on $V_j$, Tonelli gives
$$\int_Uf\le\int_{V_j}f\le\sum_i\lambda_i\int_{Q_i}f\le t\sum_i\lambda_i|Q_i|\le(C+\eta)\,t\,|V_j|.$$
Let $\eta\to0$ and then $j\to\infty$. For exceptional $t$, take non-exceptional $t_k\downarrow t$. Then $U_{t_k}\uparrow U_t$, and monotone convergence on
both sides gives the claim. $\square$

### R2.3 Norm bound

For $f\in C_c^+$ we have $Mf\ge f$ everywhere, by continuity and shrinking cubes. By the layer-cake formula, R2.2 and Tonelli,
$$\|Mf\|_p^p=p\!\int_0^\infty\!t^{p-1}|U_t|\,dt\ \ge\ \frac pC\int_0^\infty\!t^{p-2}\!\!\int_{U_t}\!f\,dx\,dt=\frac pC\int f\,\frac{(Mf)^{p-1}}{p-1}\ \ge\ \frac{p}{(p-1)C}\|f\|_p^p .$$
This extends to all $0\le f\in L^p$ by density, using the convention above. **Constant:** $\frac p{(p-1)C}$, as claimed.
With $C=1$, the bound gives $c_{\rm cube}(n,p)\ge\frac p{p-1}$. Combined with $M_{\rm cube}\le M_S$ and [N024, Thm 1.1]
($\inf\|M_Sf\|_p^p/\|f\|_p^p=\frac p{p-1}$), this gives **$c_{\rm cube}(n,p)=\frac p{p-1}$**, as claimed.

### R2.4 FPL$_{1,1}$ holds (with $\eta=0$)

A voxel set $V\subset\mathbb R$ is a finite disjoint union of closed intervals $[a_j,b_j]$, separated by gaps of positive length. The endpoint $a_j$ is not in
$\operatorname{int}V$, so $[a_j,b_j]\in\mathcal Q(V)$. Take $Q_j=[a_j,b_j]$ and $\lambda_j=1$. Then $\sum1_{Q_j}=1_V$ and $\sum|Q_j|=|V|$. $\square$
(This is exactly the mechanism of Lerner's rising-sun proof.)

### R2.5 Remark (duality; heuristic, not needed)

The LP dual of FPL for a fixed $V$ is: maximise $\int_Vw$ over $w\ge0$ on $V$ with $\int_Qw\le|Q|$ for all $Q\in\mathcal Q(V)$. Any such $w$ satisfies
$\{Mw>1\}\subset\operatorname{int}V$, and $w\le Mw\le1$ a.e. off $\{Mw>1\}$. So a level-set inequality with constant $C\ge1$ would
give $\int_Vw\le C|V|$. Thus FPL$_{n,C}$ is, up to discretisation and LP-duality technicalities, *equivalent* to the level-set
inequality with constant $C$, and the criterion in R2 loses nothing. For boxes in place of cubes, the level-set inequality with $C=1$
holds by slicing and the 1-D rising sun. For cubes it is open.

### R2.6 Is FPL$_{n,1}$ plausible? — **Yes, numerically. No proof.**

*Method* (`code_blind_A/fpl_lp.py`). For a voxel set $V\subset\mathbb R^2$ of unit voxels and a resolution $k$, I computed
$\tau_k(V)=\min\{\sum\lambda_Q|Q|/|V|\}$ over squares with corners in $\frac1k\mathbb Z^2$, $Q\not\subset\operatorname{int}V$, with $Q$ in a 1-voxel
padding of the grid. The method is column generation, with pricing of *all* lattice squares by prefix sums.

* Trivially $\tau_k(V)\ge1$, because $\sum\lambda|Q|\ge\int_V\sum\lambda1_Q$.
* $\tau_k(V)$ is an upper bound for the FPL constant of $V$, and $\tau_k\to\tau$ as $k\to\infty$: an arbitrary admissible square is
  contained in a slightly larger lattice square, which is still admissible.
* Hence **$\tau_1(V)=1$ proves FPL$_{2,1}$ for that $V$ with $\eta=0$.**
* Every primal solution, in all batches including the random search, was re-verified independently (`verify` in `run_fpl2.py`): geometric
  admissibility of each square, coverage $\ge1$ on every cell of $V$, and cost.

*Results.* In **every** one of the 846 sets, $\tau_1(V)=1.000000$, with verified certificates; $\tau_2=1$ as well wherever it was computed. The cases were:

* small shapes (square, L-shape, plus, Swiss-cheese level 1, squares minus a centre voxel or a $2\times2$ block, disk, annulus, two holes);
  see `run_fpl.txt`;
* larger sets with deep interior points: $9\times9$ and $11\times11$ minus the centre, off-centre and multiple holes, disks with holes, random
  $10\times10$ and $12\times12$ sets; see `run_fpl2.txt`;
* adversarial unit-hole lattices with periods $D=3,4,5,6$ in $13$–$25$ squares. Here every hole-free square has side $\le D-1$, and the
  width-1 corridors between holes force squares anchored at holes. Also staggered and random holes, and two-level Swiss cheese; see
  `run_fpl3.txt` and `run_fpl4.txt`;
* multi-scale $27\times27$ sets: two-level cheese with inner refinement, Sierpiński carpet level 3, unit holes at the centres of all
  $3^j$-blocks, and a two-scale hole lattice; see `run_fpl4.txt`;
* staircase triangles, diamonds with and without a hole, a 5-armed star; see `run_fpl5.txt`;
* **800 random voxel sets** (i.i.d. voxels, squares with random holes, unions of rectangles; sizes $5$–$11$); see `search_fpl_seed0.txt`.

For three sets where the LP optimum was fractional, an exact MILP over all lattice squares $Q\subset V$ meeting $\partial V$ found an
**integral** exact partition (`milp_integral.txt`). In $\mathbb R^3$, exact fractional partitions by lattice cubes $Q\subset V$ meeting
$\partial V$ exist for $5^3,7^3,9^3$ minus the centre, $9^3$ minus 6 random voxels, three random $7^3$ sets, and a voxelised ball of radius 5
(`fpl3d.txt`).

*Conclusion.* All data are consistent with the stronger statement

> **(EP$_n$)** every voxel set $V\subset\mathbb R^n$ is, up to a null set, a disjoint union of lattice cubes $Q\subset V$, each meeting $\partial V$.

(EP$_n$) implies FPL$_{n,1}$ with $\eta=0$, which by R2 implies $c_{\rm cube}(n,p)=\frac p{p-1}$. That equality is the open problem [N024, Problem
"Cubes and other convex bodies"]. So (EP$_2$) is the smallest concrete missing lemma that the numerics point to.

Facts relevant to a proof:

* Every cell lies in a boundary square: a largest lattice square in $V$ containing a given cell must meet $\partial V$, by maximality.
  Hence FPL$_{n,C}$ holds with *some* $C$ (Besicovitch-type). The whole difficulty is exactness.
* Naive greedy schemes fail. Removing a square creates new boundary that does not belong to $\partial V$, and pockets enclosed by chosen squares
  cannot be covered.

Caveats: the tested sizes are small (side $\le27$ in 2-D, $\le10$ in 3-D), with at most 3 levels of scales, and numerics are not proof.

---

## R1 — monotonicity in $n$ for cubes

$c_{\rm cube}(1,p)=c_1(p)=\frac p{p-1}$ for $p>1$. The lower bound is Lerner [N024, Lemma 2.4]; the upper bound is [N024, Thm 1.2/Cor 3.5]. In
$\mathbb R$, cubes are intervals.

**Claim.** $c_{\rm cube}(n+1,p)\le c_{\rm cube}(n,p)$.

*Proof.* By the convention, take $0\le f\ne0$ bounded with $\operatorname{supp}f\subset[-1,1]^n$; $R_p$ is translation and dilation invariant.
Put $F_T(x,y)=f(x)1_{[0,T]}(y)$ on $\mathbb R^{n+1}$, so $\|F_T\|_p^p=T\|f\|_p^p$. A cube of $\mathbb R^{n+1}$ is $Q\times I$, with $Q$ a cube of
$\mathbb R^n$ and $I$ an interval, $|I|=\ell(Q)=s$. Its average of $F_T$ is $\big(\frac1{|Q|}\int_Qf\big)\frac{|I\cap[0,T]|}{s}$.

* *Slab.* For all $(x,y)$, $MF_T(x,y)\le Mf(x)$, so $\int_{\mathbb R^n\times[0,T]}(MF_T)^p\le T\|Mf\|_p^p$.
* *Caps.* Let $A_sf(x)=\sup\{\frac1{|Q|}\int_Qf:\ Q\ni x,\ \ell(Q)=s\}$. Then $A_sf\le\min(\|f\|_\infty,\|f\|_1s^{-n})$, and $A_sf(x)=0$ if
  $s<|x|_\infty-1$. Put $G(x,u)=\sup_{s>u}A_sf(x)\le\min\big(\|f\|_\infty,\|f\|_1\max(u,|x|_\infty-1)^{-n}\big)$.
  At $y=T+u$ (and symmetrically at $y=-u$), a cube with $|I\cap[0,T]|>0$ has $s>u$ and $|I\cap[0,T]|\le\min(T,s-u)$. Hence
  $MF_T(x,T+u)\le G(x,u)$, and $MF_T(x,T+u)\le\frac TuG(x,u)$.
  Splitting $\{|x|_\infty\le1+u\}$ and its complement gives $\int_{\mathbb R^n}G(x,u)^p\,dx\le C_f\min(1,u^{n-np})$. Hence
  $$\int_{\rm caps}(MF_T)^p\le2C_f\Big(1+\int_1^Tu^{n-np}du+\int_T^\infty T^pu^{-p}u^{n-np}du\Big)=O\big(1+\log T+T^{\,n+1-np}\big)=o(T),$$
  since $n+1-np<1$ for $p>1$.

Therefore $R_p(F_T)\le R_p(f)+o(1)$, and $c_{\rm cube}(n+1,p)\le R_p(f)$. Take the infimum over $f$. $\square$

**Hence** $c_{\rm cube}(n,p)\le\frac p{p-1}$, i.e. $\varepsilon^*_{\rm cube}(n,p,1)\le(\frac p{p-1})^{1/p}-1$. **Constants check.**
(This is also immediate from $M_{\rm cube}\le M_S$ and [N024], as NOTE §3 says. R1's new content is the monotonicity.)

---

## R3 — $K$-radial non-increasing functions

**Claim.** For $f=\varphi(\|x\|_K)\in L^p$ with $\varphi\ge0$ non-increasing, $R_p(f)\ge\frac p{p-1}$.

*Proof.* For $x\ne0$, put $r=\|x\|_K$. The body $rK\in\mathcal K$ contains $x$, so $Mf(x)\ge\frac1{|rK|}\int_{rK}f$. The push-forward of Lebesgue
measure under $x\mapsto\|x\|_K$ is $n|K|\rho^{n-1}d\rho$, since $|\{\|x\|_K<\rho\}|=|K|\rho^n$. Substitute $v=\rho^n$ and $g(v)=\varphi(v^{1/n})$,
which is non-increasing. Then
$$\frac1{|rK|}\int_{rK}f=\frac1{r^n}\int_0^{r^n}g=:Ag(r^n),\qquad \|Mf\|_p^p\ge|K|\int_0^\infty Ag(v)^p\,dv,\qquad \|f\|_p^p=|K|\int_0^\infty g^p.$$

*Reverse Hardy, with proof.* First let $g$ be bounded and compactly supported. Then $vA'(v)=g-A$, and integration by parts (both boundary terms vanish) gives
$(p-1)\int A^p=p\int A^{p-1}g$. Since $g$ is non-increasing, $A\ge g$, hence $\int A^p\ge\frac p{p-1}\int g^p$. The general case follows from
$g_k=\min(g,k)1_{[0,k]}\uparrow g$ and $Ag_k\le Ag$. So $R_p(f)\ge\frac p{p-1}$. $\square$

**Constants check.**

---

## R5 — balls

**(a)** For $x\ne0$, let $B=B(x/2,|x|/2)\ni x$. The spheres $|y|=|x|/\sqrt2$ and $|y-x/2|=|x|/2$ meet in the hyperplane $y\cdot\hat x=|x|/2$, which passes
through the centre of $B$. On the half of $B$ with $y\cdot\hat x\le|x|/2$, we have $|y|^2=|y-\frac x2|^2+y\cdot x-\frac{|x|^2}4\le\frac{|x|^2}2$.
So at least half of $B$ lies in $\bar B(0,|x|/\sqrt2)$, where $f\ge\varphi(|x|/\sqrt2)$. Hence $M_{\rm ball}f(x)\ge\frac12f(x/\sqrt2)$, and
$\|Mf\|_p^p\ge2^{-p}\int f(x/\sqrt2)^pdx=2^{n/2-p}\|f\|_p^p$. **Constant $2^{n/2-p}$ checks.**

**(b)** Let $Z$ be the first coordinate of a uniform point of $B^n$. Then $\mathbb EZ^2=\frac1{n+2}$, because $\mathbb E|X|^2=\frac n{n+2}$. Put
$\rho=\frac12\sqrt{(n+2)/2}$ and $a=\frac1{2\rho}=\sqrt{2/(n+2)}$. By Chebyshev, $\mathbb P(|Z|<a)\ge1-\frac{1/(n+2)}{a^2}=\frac12$. So the ball
$B((\frac12,x'),\rho)$ has at least half its volume in the slab $\{0\le y_1\le1\}$. If $|x'|\le R-\rho$, it lies in $\{|y'|\le R\}$, and it contains every
$(x_1,x')$ with $|x_1-\frac12|\le\rho$. Hence $M_{\rm ball}f_R\ge\frac12$ on a set of measure $2\rho\,\omega_{n-1}(R-\rho)^{n-1}$. Since
$\|f_R\|_p^p=\omega_{n-1}R^{n-1}$,
$$R_p(f_R)\ge2^{-p}\sqrt{(n+2)/2}\,(1-\rho/R)^{n-1}\to2^{-p}\sqrt{(n+2)/2}.$$
**Constants check.** Numerically the true slab fraction of this ball is $\ge0.8165$ for $n\le200$ (`const_checks.txt`), so the constant is crude but correct.

---

## R7 — balls, small $\lambda$

Let $h(v)=\frac12v^{n-2}(n-(n-2)(v-\lambda)^2)$ and $\kappa^\circ=\max_{[\lambda,1+\lambda]}h$.

*Kernel lemma.* Let $g(w)=|w|^{2-n}$, $B=B(c,r)$ and $x\in\lambda B=B(c,\lambda r)$. Newton's theorem gives
$\frac1{|B|}\int_Bg=|c|^{2-n}$ if $|c|\ge r$, and $\frac{nr^2-(n-2)|c|^2}{2r^n}$ if $|c|<r$. (The interior formula is the radial solution of
$\Delta u=-n(n-2)r^{-n}$ that matches $|w|^{2-n}$ at $|w|=r$.) Since $|x|\le|c|+\lambda r$, we may scale to $r=1$ and put $s=|c|$:
* for $s\ge1$, the ratio $\operatorname{avg}_Bg/g(x)$ is at most $(1+\lambda/s)^{n-2}\le(1+\lambda)^{n-2}=h(1+\lambda)$;
* for $s<1$, it is at most $\frac12(n-(n-2)s^2)(s+\lambda)^{n-2}=h(s+\lambda)$.

So $\operatorname{avg}_Bg\le\kappa^\circ g(x)$, and the constant is sharp for $g$.

*Superposition.* By Newton's theorem, $f=\min(1,|x|^{2-n})=\int_{S^{n-1}}g(x-y)\,d\sigma(y)$, with $\sigma$ normalised. The condition
$x\in\lambda B$ is translation invariant, so Fubini gives $\operatorname{avg}_Bf\le\kappa^\circ f(x)$. Hence **$M_\lambda f\le\kappa^\circ f\le\kappa_n(\lambda)f$**.
Here $\frac n2\lambda^{n-2}=h(\lambda)$, so in fact $\kappa_n=\kappa^\circ$; the second term is redundant.

Moreover $f\in L^p$ if and only if $p>\frac n{n-2}$, so $\varepsilon^*(n,p,\lambda)\le\kappa_n(\lambda)-1$.

*Asymptotics.*
* Lower bound: $\kappa_n\ge h(1+\lambda)=(1+\lambda)^{n-2}\ge1+(n-2)\lambda$.
* Upper bound, case $s=v-\lambda=1-\delta\ge\frac12$. With $\phi(s)=\frac12s^{n-2}(n-(n-2)s^2)$, we have
  $(\log\phi)'=\frac{n(n-2)(1-s^2)}{s(n-(n-2)s^2)}\ge2(n-2)(1-s)$, so $\phi(1-\delta)\le e^{-(n-2)\delta^2}$. Then
  $h=\phi(s)(1+\frac\lambda s)^{n-2}\le e^{(n-2)(\lambda+2\lambda\delta-\delta^2)}\le e^{(n-2)(\lambda+\lambda^2)}$.
* Upper bound, case $s<\frac12$. Here $h\le\frac n2(\frac12+\lambda)^{n-2}\le1$ when $\lambda\le\frac16$.

Hence $1+(n-2)\lambda\le\kappa_n(\lambda)\le e^{(n-2)(\lambda+\lambda^2)}$, so $0\le\kappa_n-1-(n-2)\lambda\le2n^2\lambda^2$ for $\lambda\le\min(\frac16,\frac1{2n})$. This is the claimed
$1+(n-2)\lambda+O(n^2\lambda^2)$. Numerically, $\max|\kappa_n-1-(n-2)\lambda|/(n^2\lambda^2)=0.47$ for $\lambda\le0.1/n$ and $n\le50$. A direct check by quadrature over
spherical caps, independent of Newton's theorem, gives $\sup\operatorname{avg}_Bf/f(x)\le\kappa_n$ (e.g. $n=5$, $\lambda=0.5$: $3.176\le3.526$); see `const_checks.txt`.

---

## R4 — products, cubes

*Product bound.* Fix $s$. Since $a\mapsto\int_a^{a+s}g$ is continuous, $m_sg(y)$ is attained by an interval $I_y\ni y$. The cube $\prod_jI_{x_j}$ has
side $s$, contains $x$, and its average is $\prod_jm_sg(x_j)$. Hence $M(g^{\otimes n})\ge(m_sg)^{\otimes n}$, so
$R_p(g^{\otimes n})\ge(\|m_sg\|_p^p/\|g\|_p^p)^n$. Taking the supremum over $s$ gives $\rho(g)^n$.

*Value at $g=1_{[0,1]}$.*
* For $s\le1$: $m_s=1$ on $[0,1]$ and $m_s=(1-u/s)_+$ at distance $u$ outside, so $\|m_s\|_p^p=1+\frac{2s}{p+1}$.
* For $s\ge1$: $m_s=\frac1s$ within distance $s-1$ of $[0,1]$, and $\frac{s-u}s$ for $u\in[s-1,s]$, so
  $\|m_s\|_p^p=s^{-p}(2s-1+\frac2{p+1})$. Its derivative is $s^{-p-1}\big(2s(1-p)+\frac{p(p-1)}{p+1}\big)<0$ for $s\ge1$.

So the maximum is at $s=1$: $\rho=\frac{p+3}{p+1}$. **Checks** (numerically too: $p=1.2,2,5$ in `const_checks.txt`).

---

## R6 — comparison in $\lambda$

Let $S=c+rK\ni x$. Put $t=\frac{1-\lambda}{1+\lambda}$, $c'=c+t(x-c)$ and $r'=(1+t)r=\frac{2r}{1+\lambda}$. By the triangle inequality for
$\|\cdot\|_K$ (here central symmetry is used): $\|c-c'\|_K+r\le(1+t)r=r'$, so $S\subset S'=c'+r'K$; and
$\|x-c'\|_K=(1-t)\|x-c\|_K\le(1-t)r=\lambda r'$, so $x\in\lambda S'$. Hence
$\operatorname{avg}_{S'}f\ge\frac{|S|}{|S'|}\operatorname{avg}_Sf=(\frac{1+\lambda}2)^n\operatorname{avg}_Sf$, and so
$M_\lambda f\ge(\frac{1+\lambda}2)^nM_1f$. **Constant checks** ($\lambda=0$ gives the classical $2^{-n}$).

---

## Discrepancies / notes for the coordinator

1. R7: in $\kappa_n(\lambda)$ the term $\frac n2\lambda^{n-2}$ equals the first expression at $v=\lambda$, so it can be deleted. The constant
   $\kappa_n$ is the exact best constant for the kernel $|x|^{2-n}$. For $f$ itself it is probably not sharp: the sampled supremum of
   $\operatorname{avg}_Bf/f(x)$ is 2–10% below $\kappa_n$ for $n\in\{3,5\}$ and $\lambda\in\{0.1,0.5\}$. Sampling only bounds the true supremum from below.
2. R2: the passage from FPL to the level-set inequality needs $|\partial\{Mf>t\}|=0$. This holds for all but countably many $t$, since $Mf$ is continuous
   for $f\in C_c$, and the remaining $t$ follow by monotone limits. A written proof should say this. FPL is essentially the LP dual of the level-set
   inequality (R2.5), so the criterion is natural. FPL$_{n,1}$ remains unproved; it is strongly supported numerically, including its exact
   ($\eta=0$) and integral form (EP$_2$).
3. R1: the stated consequence also follows from [N024] directly. Only the monotonicity is new.
4. R5(b): correct, with a crude constant.

## Files (`code_blind_A/`)

`fpl_lp.py` (column-generation LP); `run_fpl.py`…`run_fpl5.py` with outputs `run_fpl.txt`…`run_fpl5.txt`; `search_fpl.py` with output
`search_fpl_seed0.txt` (800 random sets); `milp_integral.py` with output `milp_integral.txt`; `fpl3d.py` with output `fpl3d.txt`; `const_checks.py`
with output `const_checks.txt`.
