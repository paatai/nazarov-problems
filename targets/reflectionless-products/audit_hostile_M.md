# Hostile audit M — constructor_M.md (thirteenth pass), reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor M, 2026-12-11. Audited file: `constructor_M.md`, md5 616ea16fe2d5df6f7ce838b1105bb0ae (version 4, final,
09:36 UTC). Paper: `paper/reflectionless-products/main.tex` (version 10). Scratch code: `code_hostile_M/`.
Not opened: `blind_statements_M.md` or any blind reconstruction of M.

## Verdict

**Theorem M: VALID WITH FIXES.** Every step of every [proved] claim was checked line by line against the exact statements in main.tex v10
(Lemmas potential, rearr, periodiccrit, nomerge, PLG, discreteapprox, PLGlimit, equilibria; Propositions minrefl, straddlechar;
Corollaries DG, uniqueness, AC$^*$; Theorem LG(a) and its proof; Remarks dilation, reduction(b),(c); Theorem A). No mathematical gap
was found. The fixes are three wording corrections (F1–F3), which change no statement that is used later, and one credit note (F4).

| claim | verdict |
|---|---|
| M.0 ($X,X^\pm\le\mathcal W$ everywhere) | VALID |
| M.1 ($\mathcal I_\nu(T)\ge\mathcal I_\nu(\mathrm{id})$) | VALID |
| M.2 (iff) | VALID WITH FIX F2 (in its "Consequently" sentence only) |
| M.3 (minimizers = $T-\mathrm{id}$ constant $\nu$-a.e.) | VALID |
| M.4 (discrete approximation; $T=\mathrm{id}+c$ $\nu$-a.e.; atoms converge to themselves) | VALID; summary (ii) needs F1 |
| M.5 (PLG$(2M/\kappa_\beta^2)$, (H1), $\nu_{\rm na}\le(2M/\kappa_\beta^2)m_1$, support bound) | VALID |
| M.6 (gap law at atoms) | VALID |
| M.6′ (two-point gap law; derived PLG and density bound $M/(2\kappa_\beta^2)$) | VALID |
| M.7 (disjoint gaps, $\lvert[0,1)\setminus\operatorname{supp}\nu\rvert\ge\kappa_\beta^2\nu_{\rm at}([0,1))/M$) | VALID |
| 5.1 (general periods) | VALID |
| 5.2 (product measures in $\mathbb R^d$) | VALID WITH FIX F3 |
| 5.3 ((H1-loc) and singular part for periodic measures) | VALID |
| 5.4 (limits of periodic measures, implication only) | VALID (as an implication) |

Novelty of the variational characterization: the **mechanism is KNOWN**, but the **statement is NEW AS FAR AS I CAN TELL** (§7).

## 1. Lemma M.0 — VALID

* $Z=\{X=\mathcal W\}$ has full Lebesgue measure by Proposition straddlechar (a)⇒(c) (stated for $\nu\ne0$, $1$-periodic, locally finite;
  no (H1)), hence $Z\cap(p,p+\varepsilon)$ and $Z\cap(p-\varepsilon,p)$ are nonempty for every $p$ and $\varepsilon$; so the sequences $p_k\in Z$ with
  $p_k\to p$, $p_k\downarrow p$ and $p_k\uparrow p$ used in the proof exist.
* Lower semicontinuity: for fixed $(u,v)$, $\mathbf 1_{\Lambda(u,v)}$ is lsc because $\Lambda$ is open. Fatou's lemma is applied to the
  positive measure $|\Phi_1(u-v)|\,\nu\otimes\nu$. This measure may have infinite mass when (H1) fails, but Fatou needs no finiteness, so
  the step is correct.
* One-sided limits: if $l\le\tilde p<r$ (lift of $p$ in the arc, which has length $<\frac12$, so there is no wrap-around), then $\tilde p+\varepsilon_k\in(l,r)$
  for large $k$. So $\mathbf 1_{[l,r)}(p)\le\liminf\mathbf 1_{(l,r)}(p+\varepsilon_k)$, and symmetrically $\mathbf 1_{(l,r]}(p)\le\liminf\mathbf 1_{(l,r)}(p-\varepsilon_k)$. The
  degenerate pairs ($|u-v|_{\mathbb Z}\in\{0,\frac12\}$) have $\Phi_1=0$ and contribute nothing. Correct.
* Consistency check: $X^+(p)=X(p)+Y_l(p)$ with $Y_l(p)=2\nu(\{p\})\int_{(p,p+1/2)}|\Phi_1(v-p)|\,d\nu(v)$ (ordered pairs), so M.0 contains the atom bound of
  Remark straddlebounds(a) and keeps $X^\pm$ finite everywhere. This is what M.1, Step 4, needs.

## 2. Proposition M.1 — VALID

**Step 1 (convexity).** For $0\le y\le x<1$: $x<1\le y+1$, so $T_1(y)\le T_1(x)\le T_1(y+1)=T_1(y)+1$, i.e. $z_1\in[0,1]$, and $z_0\in[0,1)$. The segment
$z_0+s(z_1-z_0)$ stays in $[0,1]$. $\mathcal V$ is continuous on $[0,1]$ with $\mathcal V''=-\Phi_1'>0$ on $(0,1)$, hence convex on the closed interval
(the one-sided derivatives $\mp\infty$ at the endpoints do not matter). The edge cases are fine. Pairs whose images are at distance exactly $1$
($T_1$ constant on $[x,y+1]$, $z_1=1$) and pairs with coinciding images ($z_1=0$) are endpoints of $[0,1]$ and allowed. The diagonal gives a
constant $f_{xx}=\mathcal V(0)$, also for atoms. Evenness gives $f_{xy}=f_{yx}$ for $x<y$. $e$ is finite ($\mathcal V$ bounded, $\nu([0,1))<\infty$) and convex.

**Step 2 (right derivative).** $q_{xy}(s)$ is nondecreasing in $s$, $q_{xy}(1)\le2\|\mathcal V\|_\infty$, and monotone convergence applied to $q_{xy}(1)-q_{xy}(s)\uparrow$ on
the finite measure space gives $D^+=\frac12\iint f'_{xy}(0+)\in[-\infty,\infty)$. This is correct, and the value $-\infty$ is correctly allowed
before Step 4. For $x\ne y$ in $[0,1)$, $x-y\in(-1,1)\setminus\{0\}$, which avoids $\mathbb Z$, where $\mathcal V\in C^1$ with $\mathcal V'=-\Phi_1$. So
$f'_{xy}(0)=-\Phi_1(x-y)(H(x)-H(y))$, and the sign is correct for $x<y$ by oddness. For $x=y$ (positive $\nu\otimes\nu$-mass at atoms), $f'=0=F$.

**Step 3 (short arc).** Both cases re-derived. For $z\in(0,\frac12)$: $l\equiv v$, $r\equiv u$, so $H(u)-H(v)=\Delta-z$. For $z\in(\frac12,1)$: $l\equiv u$,
$r=l+1-z\equiv v$, so $H(u)-H(v)=-(\Delta-(1-z))$ and $\Phi_1(z)<0$. Hence $F=|\Phi_1|(\Delta-|u-v|_{\mathbb Z})$ in both cases. Spot check with
coinciding images and $z_0>\frac12$: $\Delta=1$ and $F=|\Phi_1(z_0)|z_0$, which agrees with $F=\Phi_1(z_0)(0-z_0)$. $\Delta$ is lift-independent and Borel ($T_1$
monotone, $l,r$ piecewise continuous in $(u,v)$).

**Step 4 (the Stieltjes decomposition).** $T_1(r)-T_1(l)=\mu((l,r))+j^-(r)+j^+(l)$ holds identically:
$[T_1(r-)-T_1(l+)]+[T_1(r)-T_1(r-)]+[T_1(l+)-T_1(l)]$. It uses the actual value $T_1(p)$ at a jump, so right-continuity of $T_1$ is not
needed, and partial jumps ($j^-,j^+>0$ at the same $p$) are covered. $j^\pm>0$ only at the countably many atoms of $\mu$, so
$j^-(r(u,v))=\sum_pj^-(p)\mathbf 1[r(u,v)=p]$, and Tonelli for sums and integrals of nonnegative terms gives the formula for $A$. On $\mathbb T$,
$\mu(\Lambda(u,v))=\mu((l,r))$ because $r-l<\frac12$. The pairing is correct: $j^+$ sits at left endpoints, $\Lambda^+=[l,r)$ adds left endpoints, so
$X^+=X+Y_l$, and $X^-=X+Y_r$. An atom of $\nu$ at a jump point $p$ is covered automatically: the arcs straddling $p$ see the whole jump
$\mu(\{p\})=j^-+j^+$ through $X(p)$, and arcs ending (starting) at $p$ see $j^-(p)$ ($j^+(p)$) through $Y_r(p)$ ($Y_l(p)$). So the coefficient of the jump at
$p$ is exactly $j^-X^-(p)+j^+X^+(p)$. All quantities are finite by M.0, and $\mu_c(\mathbb T)+\sum_p\mu(\{p\})=\mu((a,a+1])=1$. So $A\le\mathcal W$.

**Step 5 (sign).** $A<\infty$ gives $F\in L^1$ and $\iint F=A-\mathcal W\le0$, so $D^+=\frac12(\mathcal W-A)\ge0$. By convexity, $e(1)-e(0)\ge(e(s)-e(0))/s\to D^+$.
The sign was confirmed numerically by finite differences (§8).

## 3. Corollary M.2 and Lemma M.3 — VALID (M.2 with F2)

* M.2. "⇐" is Proposition minrefl with $\nu_\star=\nu$, $T=\mathrm{id}$, and "⇒" is M.1. Correct.
* M.3. $T_{1/2}\in\mathcal T$, and $a,b\in[0,1]$ by Step 1 of M.1. Strict midpoint convexity on $[0,1]$ holds: a convex function that meets its chord at
  the midpoint is affine on the segment, and $\mathcal V''>0$ on the nondegenerate open segment excludes this. This covers $a=0$, $b=1$
  (then $\delta=\mathcal V(0)-\mathcal V(\frac12)>0$). $\delta$ is Borel and symmetric. "$\ge0$ and $\le0$" gives $\delta=0$ a.e. For the Fubini step, $E=\{D(x)\ne D(y)\}$ is Borel
  and $\nu_\star\otimes\nu_\star(E)=0$, so $\nu_\star(E_y)=0$ for $\nu_\star$-a.e. $y$. Then $D=c$ $\nu_\star$-a.e. on $[0,1)$, and on $\mathbb R$ because $D$ and $\nu_\star$ are
  $1$-periodic. "Exactly": if $T=\mathrm{id}+c$ $\nu$-a.e., then $T(x)-T(y)=x-y$ for $\nu\otimes\nu$-a.e. pair, so $\mathcal I(T)=\mathcal I(\mathrm{id})$ (directly; Lemma rearr is not even
  needed).
* Atoms only. One atom per period: every $T$ is a minimizer, and "$T-\mathrm{id}$ constant on $p+\mathbb Z$" holds for every $T\in\mathcal T$, which is consistent.
  Finitely many atoms: M.3 is the uniqueness of equilibria up to translation (Corollary uniqueness), which is consistent.
* Remark notmin is consistent with M.2, as the file says. The rearrangements of $T_\#\nu_\star$ cannot split its atoms, while those of $\nu_\star$
  can.

## 4. Setting and Proposition M.4 — VALID

* Hypotheses of Lemma discreteapprox (checked against its exact statement). $P_n\subset P$ are increasing and $1$-periodic, and the tail
  $\sum_{j>n}w_{p_j}\to0$. The bound $|\int\varphi\,d\mu_n-\int\varphi\,d\mu|\le\omega_\varphi(2^{-n})\mu([0,1))$ holds. The finite and empty atom lists are fine. Taking
  $x_{n,i}\notin P$ makes the atoms of $\nu_\star^{(n)}$ distinct mod 1. $\nu_\star^{(n)}\ne0$ because $\nu\ne0$.
* $\nu_n$ is a discrete $k$-reflectionless configuration with the weights of $\nu_\star^{(n)}$, and $q\in\Omega_{N_n}$ is an equilibrium. This uses Theorem ND(i),
  (ii) and the first statement of (iii), which by the remark after the proof of Theorem ND hold for every minimizer of any nonzero reference
  measure. It also uses Lemma equilibria(a) and Lemma nomerge, so the weight at $T_n(p_j)$ is exactly $w_{p_j}$. Neither (★) nor $\mu\ne0$ is used, as
  claimed.
* $T$ minimizes $\mathcal I_\nu$ (discreteapprox) and so does $\mathrm{id}$ (M.1), so M.3 gives $T=\mathrm{id}+c$ $\nu$-a.e. Atoms have positive mass, so $T(p)=p+c$ at every atom
  ($T(p+m)-(p+m)=T(p)-p$). $c$ is unique since $\nu\ne0$. Pointwise convergence at every point (Helly) gives $T_{n_k}(p_j)-c\to p_j$. Translating by $-c$ preserves
  vague convergence and $k$-reflectionlessness (Remark dilation). The bound $\max_i\mu(I_{n,i})\to0$ holds by uniform continuity of the distribution
  function of the non-atomic $\mu|_{[0,1)}$.
* **F1 (wording).** Theorem M(ii) says the approximants "contain the first $n$ atoms of $\nu$ with their exact weights". They contain particles
  **of the exact weights** $\nu(\{p_1\}),\dots,\nu(\{p_n\})$ located at $T_n(p_j)-c$, which converge to $p_j$ (along the subsequence). They do not contain the atoms at
  their positions. The body of M.4 states this correctly; align the summary with it.

## 5. Theorem M.5 — VALID

Corollary DG is normalized by the total mass $\sum_sc_s=M_n\le M$, as used. For $t=q_i$, $0<\rho\le1$, the particles in $(q_i,q_i+\rho)$ are $q_{i+1},\dots,q_j$ with
$j<i+N_n$ (because $q_{i+N_n}=q_i+1\ge q_i+\rho$), all distinct. The chain $\rho>\sum\gamma_l\ge\frac{\kappa_\beta^2}{M_n}\sum_{l=i+1}^jc_l$ is correct, and with the left side this gives
PLG$(2M_n/\kappa_\beta^2)\subset$PLG$(2M/\kappa_\beta^2)$. It agrees with Theorem LG(a) for $\kappa=2\kappa_\beta^2$ ($4M_\star/\kappa=2M_\star/\kappa_\beta^2$). Lemma PLGlimit is applied to the
subsequence (its proof uses only vague convergence). PLG is invariant under translation. Lemma PLG gives (H1) and the density bound.
$\nu_{\rm na}$ is carried by $\operatorname{supp}\nu$, which gives the support bound. "The singular part of $\nu$ is purely atomic" is the Lebesgue decomposition of
$\nu=\nu_{\rm at}+\nu_{\rm na}$ with $\nu_{\rm na}\ll m_1$. The remark after M.5 (every minimizer of every reference measure; $\nu([0,1))=M_\star$ by Lemma rearr(a);
$T_\#\nu_\star\ne0$) is correct.

## 6. M.6, M.6′, M.7 — VALID

* M.6. For $n_k\ge j$ the particle $y_k$ has weight exactly $w$. Both gaps are $\ge\kappa_\beta^2(w+c')/M_{n_k}>\kappa_\beta^2w/M$ (strict since $c'>0$, $M_{n_k}\le M$). With one particle
  per period the gap is $1$, and $2g\le2\kappa_\beta^2<\frac12$ so the punctured window does not reach $y_k\pm1$. The inclusion
  $U_s\subset(y_k-g,y_k+g)\setminus\{y_k\}$ for $|y_k-a|<s/2$ was re-checked. For the open set $U_s$, $\nu(U_s)\le\liminf\nu'_k(U_s)=0$. Correct.
* M.6′. The choice $y_k\to t$ for a non-atom $t$ needs the usual diagonal selection (as in Lemma PLGlimit), which is fine. For an atom,
  $y_k=T_{n_k}(p_j)-c+m\to t$ by M.4. For large $k$, $0<y'_k-y_k<1$, so the particles in $[y_k,y'_k]$ are consecutive and distinct. The sum
  $\sum_{l=i}^{j-1}(c_l+c_{l+1})=c_i+c_j+2\nu'_k((y_k,y'_k))$ is correct, including the case $j=i+1$. Also $c_i\ge\nu(\{t\})$ and $c_j\ge\nu(\{t'\})$, with equality for atoms. Since
  $(t+s,t'-s)\subset(y_k,y'_k)$ eventually, the liminf bound holds, and the conclusion follows from $M_{n_k}\le M$.
  - Derived statements. "Contains M.6" is correct ($g\le\kappa_\beta^2<1$). The density bound $\nu_{\rm na}\le\frac M{2\kappa_\beta^2}m_1$ is correct: $t<t'$ because $\nu_{\rm na}(J)>0$
    excludes a one-point $\operatorname{supp}\nu\cap J$; $t,t'\in\operatorname{supp}\nu$ because it is closed; $\nu_{\rm na}(J)=\nu_{\rm na}((t,t'))$; then outer regularity as in Lemma PLG. This is
    **4 times better** than M.5 (the summary could quote it). The re-derivation of PLG$(2M/\kappa_\beta^2)$ via $t'=\sup(\operatorname{supp}\nu\cap(t,t+r))$ is correct in both cases
    ($t'<t+r$; $t'=t+r$ with $s_m\uparrow t+r$, $s_m-t<1$).
* M.7. $(a,a+g_a)$ is an open $\nu$-null set, hence disjoint from $\operatorname{supp}\nu$. If $a<b$ are atoms (any integer shifts), then $b\ge a+g_a$. So the projections to $\mathbb T$
  are disjoint, and $|\mathbb T\setminus\operatorname{supp}\nu|\ge\sum_ag_a=\kappa_\beta^2\nu_{\rm at}([0,1))/M$. Consistency: with M.6′, $|\mathbb T\setminus\operatorname{supp}|+|\operatorname{supp}|$-bounds sum to at most
  $2\kappa_\beta^2<1$.
* Sanity checks. $c\,m_1$: M.6′ reads $t'-t\ge2\kappa_\beta^2(t'-t)$, which holds. Alternating lattice $a\delta_0+b\delta_{1/2}$ (period 1): $\frac12\ge\kappa_\beta^2$, which holds. Theorem C
  as $\delta\to\frac12$: $b=A_1(\delta)=O(1-2\delta)$, so the bound $O((1-2\delta)^{1+\beta})$ for the short gap $(1-2\delta)/3$ is not violated. I checked this because a naive
  estimate with $b$ bounded seemed to violate Corollary DG; it does not.

## 7. §5 — VALID (5.2 with F3); novelty

* **5.1.** Remark dilation preserves $k$-reflectionlessness. $\tilde M=P\bar D$. Scaling gives PLG with $2\bar D/\kappa_\beta^2$ for $0<r\le P$, density
  $(D_P)_\#(c\,m_1)=(c/P)m_1$, so $2\bar D/\kappa_\beta^2$, and $g_a=P\cdot\kappa_\beta^2\nu(\{a\})/(P\bar D)$. (H1) transfers because $k$ is homogeneous of degree $-\beta$. Correct.
* **5.2.** Remark reduction(b) (rigid motions) and (c) (local finiteness plus invariance give a product) apply. Composing with the translation
  by $(-v',0)$ gives invariance under $(0,P)$, $P\ne0$ because $v\notin L$. So $\nu$ is $|P|$-periodic, $\nu\ne0$, and $k$-reflectionless by Theorem A. The
  conclusions follow from 5.1 and M.5. Theorems C and D are indeed periodic and discrete (periods 3 and $N$); ND, PS, NSfalse and slabs are
  $1$-periodic. **F3 (wording).** The displayed decomposition holds for the rotated measure $O_\#\mu$. For $\mu$ itself it reads: the weighted
  hyperplanes are parallel to $L$, and the density is $\rho(\langle x,n\rangle)\,dm_d$ with $n$ the unit normal of $L$. Say so.
* **5.3.** "(H1-loc) holds for every periodic $k$-reflectionless measure" is correctly derived: (H1) for all bounded intervals trivially gives (H1-loc)
  at every $x\in A'$. The open problem (H1-loc) for general measures stays open, and the file does not claim otherwise. "The singular part
  of a periodic $k$-reflectionless measure is purely atomic" is correct, and so is "a counterexample to the singular question must be
  non-periodic". The gap law answers Remark gaplawopen with the constant $\kappa_\beta^2\nu(\{a\})/M_\star$ asked there. The Structure bullet is correct: Corollary AC$^*$
  as stated gives $\rho$ continuous and positive on open intervals of $S$. Lemma pointwise under (H1) gives $W_\nu=c$ $\nu$-a.e.
* **5.4.** Correct as an implication. The proof of Lemma PLGlimit uses only vague convergence plus uniform PLG of the approximants, and
  $P_k\ge1$ covers $r\le1$. Nothing non-periodic is claimed. The remark on $t_+^{\beta/2}dt$ is correct: a bounded $D$ would give a bounded density.
* **F2 (wording, M.2 "Consequently").** "The class of Theorem ND without (★) is all of them" is imprecise. Theorem ND also assumes
  $(\nu_\star)_{\rm na}\ne0$, and $\nu_{\rm na}=T_\#(\nu_\star)_{\rm na}$ holds for every minimizer. So without (★) the class is exactly the $1$-periodic $k$-reflectionless measures
  with $\nu_{\rm na}\ne0$. Dropping $(\nu_\star)_{\rm na}\ne0$ as well gives all of them.
* **Novelty (searched: 1D interaction energies, displacement convexity, Wasserstein critical points vs minimizers, periodic Riesz gases).**
  - **The mechanism is known.** "In 1D an interaction energy whose kernel is convex on $(0,\infty)$ is convex along monotone transport, so
    solutions of the Euler–Lagrange equation are minimizers" goes back to McCann (Adv. Math. 1997). It is stated for exactly this situation
    (kernel convex on each half-line but not on $\mathbb R$; "any solution of the Euler–Lagrange equation is a minimizer") by Carlen, Carvalho,
    Esposito, Lebowitz and Marra, *Displacement convexity and minimal fronts at phase boundaries*, Arch. Ration. Mech. Anal. (2009). It is
    also in Carrillo–Chipot–Huang [CCH, Remark 3.4] / Carrillo–Ferreira–Precioso [CFP], which the paper already cites. For the periodic
    1D Riesz gas with equal charges, minimality of the lattice by convexity is classical (Ventevogel 1978; Sandier–Serfaty; Leblé 2015). That
    Lebesgue measure minimizes $\iint\mathcal V\,d\sigma\,d\sigma$ is the classical positive-definiteness statement.
  - **Inside the paper.** Theorem MP and Remark MP(c) already use "reflectionless ⇒ zero first variation ⇒ minimizer along monotone
    images" on intervals, under (H1) (and Theorem MPs † without (H1) on atom-free intervals).
  - **What appears new as far as I can tell:** the periodic, global statement M.1/M.2 for arbitrary $1$-periodic $k$-reflectionless measures
    (atoms allowed, no (H1), the reflectionless condition only in the weak Lipschitz sense), against all monotone competitors (jumps, merges,
    images at distance 1). Its key extra ingredient is the everywhere straddle bounds $X^\pm\le\mathcal E_\nu$, which control the first variation at
    jumps of $T_1$. I found no statement of this, nor of the consequences M.3–M.7, for periodic Riesz-type gases with unequal charges or
    mixed measures. The closest recent work on periodic 1D Riesz gases with pair potential $-|x|^a$ (an unrefereed 2026 preprint on
    displacement bounds) is statistical-mechanical and does not contain it.
  - **F4 (credit, not a mathematical fix).** When M.1 enters the paper, present it as the periodic, (H1)-free analogue of Remark MP(c). Cite McCann,
    CCH/CFP and Carlen–Carvalho–Esposito–Lebowitz–Marra for the mechanism, and claim novelty only for the measure-level statement and its
    consequences.

## 8. Numerics

**Spot check of `code_M/`.** I read `check_firstvar.py` and its output. The checks are algebraic: $\iint F=A-\mathcal W$ computed from the same data,
and the Stieltjes decomposition of $A$. At an equilibrium they are nearly automatic ($X=\mathcal W$ on the gaps, $X^\pm=\mathcal W$ at the particles, so $A=\mathcal W$ for
every $T_1$). They do not test the derivative of $\mathcal I$. The membership test for arc ends relies on $10^{-12}$ tolerances (the one-ulp issue is
reported in the file). The results are consistent with mine.

**Independent check (`code_hostile_M/fd_check.py`, own implementation, 30 digits; outputs `fd_check_beta{0.2,0.5,0.85}.txt`).**
$\mathcal V$ is computed in closed form, $\mathcal V(z)=-[\zeta(\beta-1,z)+\zeta(\beta-1,1-z)]/(1-\beta)+$const on $[0,1]$, with $\mathcal V'=-\Phi_1$ verified to $10^{-20}$. The test uses
6 particles of unequal weights at an equilibrium (residual $10^{-31}$) and a perturbed configuration. The maps $T_1$ mix steps with partial
jumps at particles ($\theta$-interpolated values), pure step maps that merge particles and create image differences exactly $1$, and smooth
monotone maps.

* **Derivative and sign.** The finite difference $(e(s)-e(0))/s$ at $s=10^{-6}$ agrees with $(\mathcal W-A)/2$ to at most $2.6\cdot10^{-7}$ in all 24 perturbed runs
  (3 values of $\beta$; values of size $10^{-5}$ to $1.6\cdot10^{-2}$). The error shrinks linearly from $s=10^{-4}$ to $10^{-6}$, an $O(s)$ error. This includes negative
  values, i.e. descent directions for a non-reflectionless configuration, which confirms the sign in Step 5 directly. The decomposition
  matches the direct value of $A$ to $2\cdot10^{-31}$.
* **Minimality and convexity.** At the equilibrium, $(\mathcal W-A)/2=0$ to $10^{-32}$ and the finite differences are $O(s)$. In all 36 runs, $e(1)-e(0)>0$
  (smallest $1.1\cdot10^{-4}$) and all second differences of $e$ on a 21-point grid are positive.

Evidence only. It agrees with M.1 in every case tried.

## 9. Required fixes (all minor, fully specified)

* **F1.** Theorem M(ii): replace "which contain the first $n$ atoms of $\nu$ with their exact weights" by "which contain particles of the exact
  weights $\nu(\{p_1\}),\dots,\nu(\{p_n\})$, at the points $T_n(p_j)-c\to p_j$ (along a subsequence)".
* **F2.** M.2: replace "the class of Theorem ND without (★) is all of them" by "without (★), the class of Theorem ND is exactly the set of
  $1$-periodic $k$-reflectionless measures with $\nu_{\rm na}\ne0$; dropping also $(\nu_\star)_{\rm na}\ne0$ gives all of them".
* **F3.** 5.2: state that the displayed decomposition is for the rotated measure; for $\mu$ the hyperplanes are parallel to $L$ and the density is
  $\rho(\langle x,n\rangle)$.
* **F4 (credit).** As in §7: cite the displacement-convexity mechanism and Remark MP(c); claim novelty for the measure-level periodic statement.

Optional: quote the better density bound $M/(2\kappa_\beta^2)$ of M.6′ in Theorem M(iii).

Auditor's re-checks of the two ‡ steps on which M rests:
* The periodicity of $\mathcal V$ (Lemma potential), used through Lemma discreteapprox. $\mathcal V(\cdot+1)-\mathcal V$ is continuous, with zero derivative off $\mathbb Z$, so it is
  constant; it is $0$ at $-\frac12$ by evenness.
* The term count in Step 2 of Lemma periodiccrit, used through minrefl and straddlechar. For $|m|\ge N+R_1$ the sum is empty. For
  $M_N<|m|<N+R_1$ there are $4R_1$ values of $m$, each sum is bounded by $4R_1\|g\|_\infty$, and $|k|\le(M_N-1)^{-\beta}$.

Both are correct.
