# Blind reconstruction — `maximal-lower-bound` (level 1)

**Role:** blind reconstructor, **level 1** (only the original hypotheses and the claimed conclusions M1, M2 were given).
**Inputs used in Phase 1:** `targets/ROLES.md`; the source TeX `data/src/P107/main.tex` (Ivanisvili–Jaye–Nazarov,
"Lower bounds for uncentered maximal functions in any dimension", arXiv:1602.05895); the task statement.
No file of `targets/maximal-lower-bound/` other than my own outputs (this file and `blind_code/`) was opened before
Phase 1 below was complete. Code: `targets/maximal-lower-bound/blind_code/`.

---

## 0. Statement reconstructed

A *rectangle* is a product $R=I_1\times\dots\times I_n$ of bounded intervals of positive length (open, closed or half-open:
this does not change $M_S$, because averages are continuous in the endpoints for $f\in L^1_{loc}$). For $f\ge 0$,
$f\in L^1_{loc}(\mathbb R^n)$,
$$M_Sf(x)=\sup_{R\ni x}\frac1{|R|}\int_R f ,\qquad
c_n(p)=\inf\Big\{\frac{\|M_Sf\|_p^p}{\|f\|_p^p}:\ 0\le f\in L^p(\mathbb R^n),\ f\neq 0\Big\}.$$
For $n=1$ this is the uncentered Hardy–Littlewood maximal function over intervals.

**Theorem.** For $n\in\{1,2\}$ and every $p\in(1,\infty)$: $c_n(p)=\dfrac{p}{p-1}$. (M1) is $n=1$, (M2) is $n=2$.

* Lower bound $c_n(p)\ge p/(p-1)$: known (Lerner for $n=1$; Ivanisvili–Jaye–Nazarov, Corollary 1.1 of the source, for
  parallelepipeds). For completeness §1 gives a short self-contained proof (rising sun lemma in 1D, slicing in 2D). **[proved]**
* Upper bound $c_n(p)\le p/(p-1)$: §2–§3 construct, for every $\varepsilon>0$, a bounded set $E$ (finite union of
  intervals/squares) with $\|M_S\chi_E\|_p^p\le (p/(p-1)+\varepsilon)|E|$. **[proved]** — one construction handles
  $n=1$ and $n=2$ simultaneously ("multiscale diagonal Swiss cheese").

**Phase-1 outcome:** M1 reconstructed completely; M2 reconstructed completely. M2 did *not* resist once the right
set was found; the single point where $n=2$ needs an idea absent in $n=1$ is the *line property* (F2) of the hole
pattern (every axis-parallel line meets the holes of every cell in exactly the proportion $\rho$), which is what defeats
the product obstruction explained in §4.

---

## 1. Lower bound (known; self-contained proof) **[proved]**

**1.1 Reduction.** If $0\le f\in L^p$, put $f_N=\min(f,N)\chi_{[-N,N]^n}\uparrow f$. For every rectangle,
$\int_R f_N\uparrow\int_R f$, hence $M_Sf_N\uparrow M_Sf$ pointwise, and by monotone convergence it suffices to prove
$\|M_Sf\|_p^p\ge\frac p{p-1}\|f\|_p^p$ for bounded, compactly supported $f\ge0$.

**1.2 $n=1$ (Lerner's argument).** Let $0\le f\le C$, $\operatorname{supp}f\subset[-N,N]$, and
$u(x)=\sup_{b>x}\frac1{b-x}\int_x^bf$ (right maximal function). Clearly $Mf\ge u$; $u\le C$, $u=0$ on $[N,\infty)$,
$u(x)\le\|f\|_1/(-N-x)$ for $x<-N$, so $u\in L^p$. For $t>0$ let $F_t(x)=\int_0^xf-tx$ (continuous). Then
$U_t:=\{u>t\}=\{x:\exists b>x,\ F_t(b)>F_t(x)\}$.
(i) $U_t$ is open (if $F_t(b)>F_t(x)$, the same $b$ works near $x$).
(ii) $U_t\subset(-N-\|f\|_1/t,\,N)$: $F_t$ is strictly decreasing on $[N,\infty)$; and if $x<-N-\|f\|_1/t$ then for
$b\in(x,-N]$, $F_t(b)-F_t(x)=-t(b-x)<0$, while for $b>-N$, $F_t(b)-F_t(x)\le\|f\|_1-t(-N-x)<0$.
(iii) If $(\alpha,\beta)$ is a component of $U_t$ (bounded by (ii)), then $F_t(\alpha)=F_t(\beta)$. Indeed
$\alpha,\beta\notin U_t$. For $x\in(\alpha,\beta)$ let $c\in[x,\beta]$ maximize $F_t$ on $[x,\beta]$; if $c<\beta$ then
$c\in U_t$ gives $b>c$ with $F_t(b)>F_t(c)$, necessarily $b>\beta$, so $F_t(b)>F_t(\beta)$, contradicting
$\beta\notin U_t$. So $F_t(x)\le F_t(\beta)$ on $(\alpha,\beta)$, whence $F_t(\alpha)\le F_t(\beta)$ by continuity;
and $\alpha\notin U_t$ gives $F_t(\beta)\le F_t(\alpha)$.
Hence $\int_\alpha^\beta f=t(\beta-\alpha)$ on every component, i.e. $t|U_t|=\int_{U_t}f$. Multiplying by $t^{p-2}$ and
integrating over $t\in(0,\infty)$ (Tonelli):
$$\tfrac1p\|u\|_p^p=\int_0^\infty t^{p-1}|\{u>t\}|\,dt=\int f(x)\int_0^{u(x)}t^{p-2}\,dt\,dx=\tfrac1{p-1}\int fu^{p-1}.$$
At every Lebesgue point, $u(x)\ge\lim_{b\downarrow x}\frac1{b-x}\int_x^bf=f(x)$, so $fu^{p-1}\ge f^p$ a.e. and
$\|Mf\|_p^p\ge\|u\|_p^p\ge\frac p{p-1}\|f\|_p^p$. (Identity used again in §5: for $f=\chi_E$, $u=1$ a.e. on $E$, so
$\int_{E^c}u^p=|E|/(p-1)$.)

**1.3 $n=2$ by slicing.** Let $0\le f\in L^p(\mathbb R^2)$. For rational $a<b$, $\Phi_{a,b}(y)=\int_a^bf(s,y)\,ds$ is in
$L^1_{loc}(\mathbb R)$ (Tonelli), so for a.e. $y$, $\frac1{2h}\int_{y-h}^{y+h}\Phi_{a,b}\to\Phi_{a,b}(y)$ as $h\to0$,
simultaneously for all rational $a<b$. For such $y$, every $x$ and rational $a<x<b$:
$M_Sf(x,y)\ge\frac1{(b-a)2h}\int_{[a,b]\times[y-h,y+h]}f\to\frac1{b-a}\int_a^bf(s,y)ds$. Since averages over
$[a,b]\ni x$ are limits of averages over rational $[a',b']$ with $a'<x<b'$, we get $M_Sf(x,y)\ge M[f(\cdot,y)](x)$ for a.e.
$y$ and all $x$ ($M$ = 1D uncentered maximal function). By Fubini and 1.2,
$\|M_Sf\|_p^p\ge\int\|M[f(\cdot,y)]\|_p^p\,dy\ge\frac p{p-1}\int\|f(\cdot,y)\|_p^p\,dy=\frac p{p-1}\|f\|_p^p$. $\square$

(The same slicing gives the lower bound for axis-parallel boxes in every dimension.)

---

## 2. The construction (one construction for $n=1$ and $n=2$)

**Parameters.** $n\in\{1,2\}$; integers $m\ge2$, $k\ge1$, $N_1,\dots,N_k\ge1$; $\rho:=1/m$. Put $\ell_0:=g_0:=1$ and for
$i=1,\dots,k$
$$\ell_i:=g_{i-1}/N_i,\qquad g_i:=\ell_i/m .$$
So $g_{i-1}/\ell_i=N_i\in\mathbb N$, $\ell_i/g_i=m$, $\ell_{i+1}\le\ell_i/2$, and all scales are reciprocals of integers.

**Grids.** $Q_0=[0,1)^n$. For $s$ with $1/s\in\mathbb N$, $\mathcal G_s$ = the cubes $\prod_j[a_js,(a_j+1)s)$,
$a\in\{0,\dots,1/s-1\}^n$ (a partition of $Q_0$). If $s/s'\in\mathbb N$, every cube of $\mathcal G_s$ is a union of cubes of
$\mathcal G_{s'}$. *Level-$i$ cells* := $\mathcal G_{\ell_i}$; *level-$i$ subcubes* := $\mathcal G_{g_i}$.

**Holes.** For a level-$i$ cell $C$ with lower corner $c$:
* $n=1$: $\mathrm{holes}(C)=[c,c+g_i)$ (one subinterval);
* $n=2$: $\mathrm{holes}(C)=\bigcup_{a=0}^{m-1}[c_1+ag_i,c_1+(a+1)g_i)\times[c_2+ag_i,c_2+(a+1)g_i)$ (the $m$ *diagonal*
  subsquares; any permutation pattern would do).

$P_i:=\bigcup_{C\in\mathcal G_{\ell_i}}\mathrm{holes}(C)$, $E_0:=Q_0$, $E_i:=E_{i-1}\setminus P_i$, $E:=E_k$.
Notation: $D_i:=(1-\rho)^{k-i}$, $\lambda_i:=2\rho\sum_{j=i+1}^k\ell_j$ ($0\le i\le k$; $D_k=1$, $\lambda_k=0$).

**Structural facts.**

**(F1) Nesting.** For $0\le i<j\le k$, every level-$i$ cell and every level-$i$ subcube is a union of level-$j$ cells,
because $g_i/\ell_j=N_{i+1}\prod_{r=i+2}^{j}(mN_r)\in\mathbb N$. Hence $Q_0$, $P_i$ and $E_i$ are unions of level-$j$
cells whenever $i<j$.

**(F2) Line property.** $P_i\cap C=\mathrm{holes}(C)$ for every level-$i$ cell $C$ (holes of other cells lie in those
cells). For $n=2$ and $y\in[c_2+ag_i,c_2+(a+1)g_i)$ the horizontal section $\{x:(x,y)\in\mathrm{holes}(C)\}$ is
$[c_1+ag_i,c_1+(a+1)g_i)$, of length $g_i=\rho\ell_i$; likewise every vertical section. Integrating: for every interval $J$
contained in the $y$-projection of $C$,
$$|(C\cap P_i)\cap(\mathbb R\times J)|=\rho\,|C\cap(\mathbb R\times J)|,\tag{★}$$
and the same with the coordinates exchanged. For $n=1$: $|C\cap P_i|=\rho|C|$.

**(F3) Measure.** $E_{i-1}$ is a union of level-$i$ cells (F1) and each loses exactly the fraction $\rho$ (F2), so
$|E_i|=(1-\rho)|E_{i-1}|$, $|E|=(1-\rho)^k=D_0$, and $D_i=|E|/|E_i|$.

**(F4) Decomposition.** $Q_0\setminus E=\bigsqcup_{i=1}^k(E_{i-1}\cap P_i)$, and $E_{i-1}\cap P_i$ is the disjoint union
of the holes of those level-$i$ cells contained in $E_{i-1}$ (the *active holes of level $i$*); each is a cube of side
$g_i$, and their total measure is $\rho|E_{i-1}|=|E_{i-1}|-|E_i|$.

---

## 3. Estimates

### Lemma A (counting lemma) **[proved]**
Let $0\le i\le k-1$, let $G\subset Q_0$ be a (possibly empty) union of level-$(i+1)$ cells, and
$A:=Q_0\setminus(G\cup P_{i+1}\cup\dots\cup P_k)$. For every rectangle $R$ with $R\cap Q_0=I_1\times\dots\times I_n\neq\emptyset$:
$$|R\cap A|\le D_i\,|(R\cap Q_0)\setminus G|+\lambda_i\,\sigma,\qquad \sigma:=1\ (n=1),\quad \sigma:=\min(|I_1|,|I_2|)\ (n=2).$$

*Proof ($n=2$; $n=1$ is identical with a single row).* Write $R\cap Q_0=I\times J$, $B_i:=(I\times J)\setminus G$ and
$B_j:=B_{j-1}\setminus P_j$ for $j=i+1,\dots,k$; then $B_k=R\cap A$. Fix $j$. The set
$U:=Q_0\setminus(G\cup P_{i+1}\cup\dots\cup P_{j-1})$ is a union of level-$j$ cells (F1) and $B_{j-1}=(I\times J)\cap U$.
Group the level-$j$ cells into rows (common $y$-projection $Y$); put $J_Y=J\cap Y$. Let $C=X_C\times Y\subset U$ be a cell
of a row with $J_Y\ne\emptyset$:
* if $X_C\subset I$, then $B_{j-1}\cap C=C\cap(\mathbb R\times J_Y)$ and by (★) $|(B_{j-1}\cap C)\setminus P_j|=(1-\rho)|B_{j-1}\cap C|$;
* if $X_C\cap I\ne\emptyset$ but $X_C\not\subset I$, then $X_C$ (convex) contains an endpoint of $I$; the grid intervals are
  disjoint, so there are at most two such cells per row, and for them
  $|(B_{j-1}\cap C)\setminus P_j|\le|B_{j-1}\cap C|\le(1-\rho)|B_{j-1}\cap C|+\rho\,\ell_j|J_Y|$.

Cells with $X_C\cap I=\emptyset$ or $C\not\subset U$ do not meet $B_{j-1}$. Summing over the row and over all rows
($\sum_Y|J_Y|=|J|$): $|B_j|\le(1-\rho)|B_{j-1}|+2\rho\ell_j|J|$. Using columns and the vertical version of (★) instead:
$|B_j|\le(1-\rho)|B_{j-1}|+2\rho\ell_j|I|$. Hence $|B_j|\le(1-\rho)|B_{j-1}|+2\rho\ell_j\sigma$, and iterating
($1-\rho\le1$): $|B_k|\le(1-\rho)^{k-i}|B_i|+2\rho\sigma\sum_{j>i}\ell_j=D_i|B_i|+\lambda_i\sigma$. $\square$

**Corollary A′.** With $w_1,\dots,w_n$ the side lengths of $R$: $\dfrac{|R\cap A|}{|R|}\le D_i\dfrac{|R\setminus G|}{|R|}+\dfrac{\lambda_i}{\max_jw_j}$
(for $n=2$: $\sigma\le\min(w_1,w_2)$ and $|R|=\min\cdot\max$).

This is the heart of the matter: *no* rectangle, however thin, sees a density of $E$ above the "finer-scale density"
$D_i$ except for an error $\lambda_i/(\text{long side})$, with $\lambda_i\le 4\rho\,\ell_{i+1}$. Thin rectangles cannot
sneak between holes because of (F2).

### Proposition B (pointwise bounds) **[proved]**
Let $M:=M_S\chi_E$. (B0) $M\le1$.
(B1) Let $H=\prod_j[h_j,h_j+g_i)$ be an active hole of level $i\in\{1,\dots,k\}$, $z\in\operatorname{int}H$,
$d_H(z):=\min_j\min(z_j-h_j,\,h_j+g_i-z_j)$. Then $M(z)\le\min\{1,\ D_i+\lambda_i/d_H(z)\}$ (for $i=k$: $M(z)\le1=D_k$).
(B2) For $z\in\mathbb R^n$ with $X_j:=\operatorname{dist}(z_j,[0,1])$ and $r:=\max_jX_j>0$:
$M(z)\le\big(D_0+\lambda_0(1+1/r)\big)W(z)$, where $W(z):=\prod_j(1+X_j)^{-1}$.

*Proof.* (B1) $E\subset A:=Q_0\setminus(H\cup P_{i+1}\cup\dots\cup P_k)$ (as $H\subset P_i$), and for $i<k$, $H$ is a
union of level-$(i+1)$ cells (F1). Let $R\ni z$. If $|R\setminus H|=0$ the average of $\chi_E$ over $R$ is $0$.
Otherwise $R$ contains a point $q\notin\overline H$ ($|\partial H|=0$), so $|q_j-z_j|\ge d_H(z)$ for some $j$; since
$q,z\in R$, the $j$-th side satisfies $w_j\ge d_H(z)$, hence $\max_jw_j\ge d_H(z)$, and Corollary A′ (with $G=H$; note
$z\in R\cap Q_0$) gives $\frac{|R\cap E|}{|R|}\le D_i\frac{|R\setminus H|}{|R|}+\frac{\lambda_i}{\max_jw_j}\le D_i+\lambda_i/d_H(z)$.
(B2) Let $R=\prod I_j\ni z$ meet $Q_0$, $I'_j:=I_j\cap[0,1)$, $w'_j:=|I'_j|\le1$. Since $I_j\supset I'_j\cup\{z_j\}$,
$|I_j|\ge w'_j+X_j$. Lemma A ($i=0$, $G=\emptyset$, $A=E$): $|R\cap E|\le D_0\prod_jw'_j+\lambda_0\sigma$. First term:
$D_0\prod_j\frac{w'_j}{w'_j+X_j}\le D_0W(z)$ ($t\mapsto t/(t+X)$ is nondecreasing). Second term, $n=1$:
$\lambda_0/|I_1|\le\lambda_0/r=\lambda_0(1+1/r)W(z)$. $n=2$: take $j^*$ with $X_{j^*}=r$, $j'$ the other index; $\sigma\le w'_{j'}$, so
$\frac{\lambda_0\sigma}{|R|}\le\frac{\lambda_0}{w'_{j^*}+r}\cdot\frac{w'_{j'}}{w'_{j'}+X_{j'}}\le\frac{\lambda_0}{r}\cdot\frac1{1+X_{j'}}=\lambda_0\big(1+\tfrac1r\big)W(z).$ $\square$

### Proposition C (integrated bounds) **[proved]**
Let $C_p:=1+\frac{p^22^{p-1}}{p-1}$ and $\varphi(x):=x(1+\log^+(1/x))$ (nondecreasing on $(0,\infty)$, $\varphi(0+)=0$).

(C1) For an active hole $H$ of level $i$: $\int_HM^p\le(1+\theta_i)D_i^p|H|$, with
$\theta_i:=2nC_pD_i^{-p}\varphi(\lambda_i/g_i)$ for $i<k$ and $\theta_k:=0$.

*Proof.* $i=k$: (B0). $i<k$: put $g=g_i$, $D=D_i$, $\lambda=\lambda_i$, $\psi(t)=\min\{1,D+\lambda/t\}^p-D^p$ (nonincreasing,
$0\le\psi\le1$). By (B1), $\int_HM^p\le D^pg^n+\int_H\psi(d_H)$. Under Lebesgue measure on $H$,
$|\{d_H\le t\}|=g^n-(g-2t)^n$ ($0\le t\le g/2$), with density $2n(g-2t)^{n-1}\le2ng^{n-1}$; so
$\int_H\psi(d_H)\le2ng^{n-1}\int_0^{g/2}\psi$. If $\lambda\ge g/2$, $\int_0^{g/2}\psi\le\lambda$. If $\lambda<g/2$:
$\int_0^\lambda\psi\le\lambda$, and for $t\ge\lambda$, by the mean value theorem and $(D+x)^{p-1}\le2^{p-1}(D^{p-1}+x^{p-1})$,
$\psi(t)\le p2^{p-1}\big(D^{p-1}\tfrac\lambda t+(\tfrac\lambda t)^p\big)$, whence (using $D\le1$)
$\int_\lambda^{g/2}\psi\le p2^{p-1}\big(\lambda\log\tfrac g\lambda+\tfrac\lambda{p-1}\big)$. In all cases
$\int_0^{g/2}\psi\le C_p\lambda(1+\log^+\tfrac g\lambda)=C_p\,g\,\varphi(\lambda/g)$, which gives (C1). $\square$

(C2) $\displaystyle\int_{Q_0\setminus E}M^p\le(1+\bar\theta)(1-\rho)^{-p}\frac{|E|}{p-1}$, $\ \bar\theta:=\max_i\theta_i$.

*Proof.* By (F4), (C1), (F3): $\int_{Q_0\setminus E}M^p\le(1+\bar\theta)\sum_{i=1}^kD_i^p\rho|E_{i-1}|
=(1+\bar\theta)|E|^p\sum_i(|E_{i-1}|-|E_i|)|E_i|^{-p}$. For $V\in[|E_i|,|E_{i-1}|]$, $|E_i|\ge(1-\rho)V$, so
$(|E_{i-1}|-|E_i|)|E_i|^{-p}\le(1-\rho)^{-p}\int_{|E_i|}^{|E_{i-1}|}V^{-p}dV$; summing,
$\le(1-\rho)^{-p}\int_{|E|}^1V^{-p}dV\le(1-\rho)^{-p}|E|^{1-p}/(p-1)$. $\square$

(C3) For $0<r_0\le1$: $\displaystyle\int_{\mathbb R^n\setminus Q_0}M^p\le2n3^{n-1}r_0+\big(D_0+\lambda_0(1+1/r_0)\big)^pK_{n,p}$,
$K_{n,p}:=\big(\tfrac{p+1}{p-1}\big)^n-1$.

*Proof.* On $\{0<r<r_0\}$ (measure $(1+2r_0)^n-1\le2n3^{n-1}r_0$) use $M\le1$; $\{r=0\}\setminus Q_0$ is null; on
$\{r\ge r_0\}$ use (B2) and $\int_{\mathbb R^n\setminus[0,1]^n}W^p=\big(\int_{\mathbb R}(1+\operatorname{dist}(t,[0,1]))^{-p}dt\big)^n-1=(1+\tfrac2{p-1})^n-1$. $\square$

### Theorem D (upper bound) **[proved]**
Collecting (B0) on $E$, (C2), (C3):
$$\|M_S\chi_E\|_p^p\le|E|\Big[1+\frac{(1+\bar\theta)(1-\rho)^{-p}}{p-1}\Big]+2n3^{n-1}r_0+\big(|E|+\lambda_0(1+1/r_0)\big)^pK_{n,p}.$$

**Choice of parameters.** Since $\ell_{j+1}\le\ell_j/2$: $\lambda_0\le4\rho\ell_1=\frac4{mN_1}$ and, for $1\le i<k$,
$\lambda_i\le4\rho\ell_{i+1}=4\rho g_i/N_{i+1}$, i.e. $\lambda_i/g_i\le4/N_{i+1}$; also $D_i\ge D_0=|E|$. Given
$\varepsilon\in(0,1]$:
1. pick $\eta\in(0,1]$ and $m\ge2$ with $(1+\eta)(1-1/m)^{-p}\le1+(p-1)\varepsilon/4$;
2. pick $k$ with $\delta:=(1-1/m)^k$ satisfying $2^pK_{n,p}\,\delta^{p-1}\le\varepsilon/4$;
3. put $r_0:=\varepsilon\delta/(8n3^{n-1})$;
4. pick $N_1\ge8/(m\delta r_0)$, so that $\lambda_0(1+1/r_0)\le2\lambda_0/r_0\le\delta$;
5. pick $N_2=\dots=N_k=N$ with $2nC_p\delta^{-p}\varphi(4/N)\le\eta$, so that $\bar\theta\le\eta$.

Then, dividing Theorem D by $|E|=\delta$:
$$\frac{\|M_S\chi_E\|_p^p}{\|\chi_E\|_p^p}\le1+\frac1{p-1}+\frac\varepsilon4+\frac\varepsilon4+2^pK_{n,p}\delta^{p-1}\le\frac p{p-1}+\frac{3\varepsilon}4 .$$
Hence $c_n(p)\le p/(p-1)$ for $n=1,2$, and with §1, **$c_1(p)=c_2(p)=p/(p-1)$** (M1 and M2). $\blacksquare$

---

## 4. Where the difficulty lies (explanation; not needed for the proof)

* **1D mechanism.** For $f=\chi_E$, $|E|<\infty$: $M\chi_E=\max(u,v)$ (an average over $[a,b]\ni x$ is a convex combination
  of the averages over $[a,x]$ and $[x,b]$), and by 1.2, $\int_{E^c}u^p=\int_{E^c}v^p=|E|/(p-1)$. Hence
  $\|M\chi_E\|_p^p=\frac p{p-1}|E|+\int_{E^c}(v^p-u^p)_+$: near-extremality $\iff$ $u\approx v$ on $E^c$ in $L^p$.
  A single interval has two disjoint tails (ratio $(p+1)/(p-1)$). A sparse multiscale set has $u\approx v\approx D_i$ on
  the gaps of level $i$, with mismatch only in boundary layers (width $\sim\ell_{i+1}$, controlled by $\lambda_i/d_H$) and in
  the two outer tails ($\sim|E|^{p-1}$, small because the set is sparse at the top scale).
* **2D obstruction and how it is avoided.** Slicing (1.3) gives $M_Sf\ge\max(M_xf,M_yf)$, so a near-extremal $f$ must be
  1D near-extremal on a.e. horizontal *and* a.e. vertical line, and $M_S$ must not exceed $\max(M_x,M_y)$ by much.
  Products fail: $M_S(\chi_{E_1}\otimes\chi_{E_1})=M\chi_{E_1}\otimes M\chi_{E_1}$ gives ratio $\ge(p/(p-1))^2$, the loss
  sitting on "crossings" ($x,y\notin E_1$), where both slices through the point are empty while $M_S>0$. The diagonal
  hole pattern has no crossings: by (F2) every horizontal or vertical line loses *exactly* the fraction $\rho$ in every
  cell at every level, so line densities equal area densities, and Lemma A controls *all* rectangles, however thin.
* The only scale-sensitive error is the boundary layer $\lambda_i/(\text{long side of }R)$, made negligible by
  $\ell_{i+1}\ll g_i$ (step 5), and the outer layer, made negligible by $\ell_1\ll|E|^2$ (step 4).

## 5. Numerical evidence (`blind_code/`) **[numerical — evidence only]**

* `swiss.py`: builds $E$ exactly on the pixel grid of side $g_k$; checks $|E|=(1-1/m)^k$ for $n=1,2$.
* `check_lemma.py`: Lemma A on 4000 random rectangles (aspect ratios $10^{-3}$–$10^{3}$, partly outside $Q_0$) for each of
  7 parameter sets ($n=1,2$; $m=2,3,4$; random $G$ = a level-$i$ subsquare or a random union of level-$(i+1)$ cells),
  integrals exact (bilinear prefix sums). Max violation $\max(\mathrm{LHS}-\mathrm{RHS})\le3\cdot10^{-12}$ (rounding);
  the error term is used to at most $37\%$ (`(LHS - D|R\G|)/(λσ) ≤ 0.373`).
* `max2d.py`, run via `run_sep.py`: exact $M_S\chi_E(z)$ (all extremal candidate boxes enumerated) at random points, $p=2$.
  For $(m,N)=(2,[2,8]),(2,[1,16]),(3,[1,8]),(2,[1,8,4])$: $\max M/\text{bound}\le1$ on holes (B1) (bound $<1$ at
  25/68/28/26 sampled points) and $\max M/\text{bound}=0.21/0.14/0.29/0.08$ outside (B2). Mean of $M^p$ on level-$i$
  holes tracks $D_i^p$ (e.g. $(2,[1,8,4])$: $0.067,0.270,0.727$ vs $0.0625,0.25,1$).
* `max1d.py`: rigorous two-sided brackets for $\|M\chi_E\|_p^p/|E|$ in 1D (monotonicity of $u$, $v$ on gaps). Single
  interval: $[2.994,3.006]\ni3=(p+1)/(p-1)$ ($p=2$). The identity $\int_{E^c}u^p/|E|=1/(p-1)$ reproduced to 4 digits in
  all 24 runs. The ratio decreases with more levels ($p=2$: $2.71\to2.55\to2.43$), but feasible parameters stay far from
  the limit.
* `max1d_split.py`, `max1d_limits.py` ($p=2$): excess $=$ far tail $+$ interior. Interior excess at $k=2$,
  $N=[8,32]$: $0.245,0.060,0.015,0.0037,0.0009$ for $m=2,4,8,16,32$ ($\approx\rho^2$ per level). Far tail $\to|E|^{p-1}/(p-1)$
  as $N_1$ grows ($0.531,0.320,0.268,0.254\to0.25$). Both limits are exactly those taken in §3. Getting within 1% of
  $p/(p-1)$ would need $m\sim10^3$ and $k\sim10^4$ levels, so the numerics test the lemma and the mechanism, not the limit.

## 6. Remarks

* **All dimensions (sketch, beyond M1/M2, not audited).** With holes $C(a)$, $a\in\{0,\dots,m-1\}^n$,
  $a_1+\dots+a_n\equiv0\pmod m$ (every axis-parallel line of subcubes contains exactly one hole), the same proof
  goes through verbatim: in Lemma A use lines of cells in the direction of the longest side, and in (C1) use the density
  $2n(g-2t)^{n-1}$ and $K_{n,p}=((p+1)/(p-1))^n-1$. This gives $c_n(p)=p/(p-1)$ for every $n$, and by a linear change of
  variables the same for parallelepipeds with sides parallel to fixed independent vectors. That would answer the
  source's question ("We wonder if the constant $(p/(p-1))^{1/p}$ is the best possible in Corollary 1"). Novelty not checked.
* Near-extremizers need **all** of $|E|\to0$, $\rho\to0$, $k\to\infty$ and scale separation $\to\infty$. Fixed $\rho$
  leaves an interior excess, fixed $|E|$ leaves a far tail $\approx|E|^{p-1}/(p-1)$, and poor separation inflates the
  boundary layers (§5).
* Not claimed: whether the infimum is attained.

---

## Phase 2 — comparison with `constructor_A.md` (read only after Phase 1 above was written)

Version compared: `constructor_A.md`, first pass dated 2026-12-06 (Theorem I.8 for M1, Theorem II.8 for M2).

### M1: verdict **VALID** (level 1)
* **A's route.** A uses a hierarchical set $E_{m,K}$: two children per cluster and gaps of length $L_i/m$, with no extra
  scale separation. The proof rests on the exact level-set identity $|\{M1_E>s\}|=2|E|/s-|A_s|$, obtained from
  $M=\max(M_L,M_R)$, the rising sun lemma with equality, and inclusion–exclusion. It is completed by the covering bound
  $|A_s|\ge|E|/d_i$ on $[t_{i+1},t_i)$ and the layer-cake formula.
* **Checked line by line, no error found:**
  * Lemmas I.1–I.6 and Corollary I.3. In Lemma I.6(i) the strict bound $>\rho d_j$ is right, using the interval up to the
    far end of the adjacent cluster.
  * Proposition I.7. The levels $[t_{i+1},t_i)$ partition $[\rho d_K,1)$, and $1/d_i\ge\rho/s$.
  * Theorem I.8. The bound is $(2-\rho)+\rho\theta^{p-1}$, $2-\rho=1+\frac1{m+1}$, and $d_K\le e^{-K/(2m+1)}$.
* **Agreement with my reconstruction.** The mechanism is the same: a sparse multiscale set whose two one-sided level sets
  coincide outside a set of relative size $\to0$, plus a far tail of size about $d^{p-1}/(p-1)$. A's Proposition I.9
  (excess at least $d^{p-1}/(p-1)$) matches my numerically observed far tail ($0.254\to0.25$ at $p=2$). A's proof is
  shorter, needs no scale separation (it bounds $|A_s|$ from below instead of bounding $M$ pointwise from above) and gives
  an explicit rate.

### M2: verdict **VALID** (level 1)
* **A's route differs from mine.**
  * A uses diagonal functions $G=g(y-x)$, i.e. strips at 45°, with $M_SG=Tg(y-x)$, where $T$ is the supremum over
    trapezoid kernels and $T=\max(M,K_L,K_R)$.
  * Localization by truncating along the diagonal (Lemma II.3).
  * The bound $T\le\frac32M$ (Lemma II.4).
  * Sharp density envelopes $\psi$ and $\rho'\psi$ (Lemmas II.5–II.6).
  * The bound $T1_E\le(1+\eta_m)M1_E$ on the hull (Lemma II.7), combined with the Part I level sets (Theorem II.8).
* **Checked, no error found:**
  * II.1, both directions, including the choice of $c$.
  * II.2: the plateau/ramp mixture weights.
  * II.3:
    * the Jacobian is 1;
    * the slab bound uses $F_n\le G$;
    * $\iota(x,y)=(n-y,n-x)$ preserves $F_n$, rectangles and $u$, and maps $\Omega_+$ to $\Omega_-$;
    * the bound $\Gamma$ holds: sections of $D_n$ have length $\le w$, the distance argument is right, and $|Q\cap D_n|\le w(n+w)$;
    * regions I/II/III cover $\Omega_-$ because $R>w/4$;
    * every off-slab integral is $o(n)$ for all $p>1$, including the corner term $w^p(n+w)^{2-p}/(2(p-1)^2)$.
  * II.4: identity $(*)$ gives $s(1+\frac a{2b})\le\frac32s$.
  * II.5: the induction is right; $h$ is nonincreasing and $h(L_{K-1})=0$.
  * II.6: the three cases of (a) and the index count in (b).
  * II.7:
    * after (Z), Cases 1–3 cover every $a\le b$;
    * $1/(\rho\rho')=1+\frac2m$;
    * in Case 2, $F(w)\ge\varphi_j(w-r)$ needs $w-r\le L_j$, which $a\le r+L_j$ guarantees;
    * the inequality $w-\rho'(w-r)_+\le r+(1-\rho')w$ holds;
    * the last step is Bernoulli's inequality, $(1+\frac1{2m})^{3+\log_2m}\ge1+\frac3{2m}$.
  * II.8: off the hull, $|\{M>s\}\setminus H|\le2(1-\rho)|E|/s$; with $K=m^2$ the bound tends to $p/(p-1)$.
* **Comparison.** The constructions differ but rest on the same principle. Every horizontal and vertical line meets the set
  in a 1D near-extremal pattern (no "crossings", unlike products), and rectangles beat line averages only by a factor
  $\to1$. In A, line slices are reflected copies of $E$ and the rectangle excess is the trapezoid-versus-interval comparison
  (II.7). In mine, slices are the 1D Swiss cheese and all rectangles are handled by the counting lemma (Lemma A). A's rate is
  explicit, $O(\log m/m)+O((3/2)^p(\frac1m+d_K^{p-1}))$; mine is not explicit, since it needs scale separation.

### Remarks for the coordinator (not affecting the verdicts)
* No error found in A's M1/M2 proofs. Minor: A's (A12), $c_n(p)=p/(p-1)$ for $n\ge3$, is tagged conditional on an
  $n$-dimensional localization lemma (L$_n$). The construction of this file (§6: holes $a_1+\dots+a_n\equiv0\pmod m$)
  appears to give $c_n(p)=p/(p-1)$ for every $n$ *without* localization. The modifications are routine (lines of cells in
  the direction of the longest side in Lemma A; density $2n(g-2t)^{n-1}$; $K_{n,p}$), but this is a sketch here and should
  be written out and audited before it is upgraded.
* Neither A nor I checked novelty. The source asks whether $(p/(p-1))^{1/p}$ is optimal; both routes say yes for $n=2$
  (and, by a linear change of variables, for parallelograms).

**Final verdicts (level 1): M1 — VALID. M2 — VALID.** Independent reconstruction succeeded for both, by a different 2D
construction, and agrees with constructor A's conclusions; A's written proofs were checked and no gap was found.
