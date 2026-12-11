# Hostile audit N — constructor_N.md (fourteenth pass), reflectionless-products (N060)

Curated by Paata Ivanisvili

Audited file: `targets/reflectionless-products/constructor_N.md`, md5 65140185a05564b2f1a83ff4dc772af6 (checked before and after
the audit). Reference: `paper/reflectionless-products/main.tex` (version 11). Scratch code and outputs: `code_hostile_N/`.
Not opened: `blind_statements_N.md`, any blind reconstruction of N.

Status: COMPLETE (single hostile pass, about 60 minutes).

## 0. Verdict

No [proved] claim is INVALID. One claim needs a real (local) correction of an error term with the conclusion unchanged (N.8a);
the other fixes are cosmetic. **(B) is answered negatively by Corollary N.12′** (no $k$-reflectionless measure has a nonzero
singular continuous part), subject to the protocol's independent blind reconstruction. (A)/(H1-loc) is not decided; N.12″ reduces it
at two-sided points to the atom–atom energy.

| claim | verdict | note |
|---|---|---|
| N.0 (good windows; $W^\Omega$ continuous, strictly decreasing) | VALID | Theorem F gives nonzero exterior |
| N.1′ (window straddle identity, everywhere bounds) | VALID | uses Prop WI only for good windows |
| N.1 (window minimality, equality case) | VALID | everywhere bound N.1′(iii) is exactly what Step 3 needs |
| N.2 ((L1) on the line) | VALID | optional clarity fix F6 |
| N.3 (unique strictly ordered minimizer, KKT, comparison, convergence) | VALID | |
| N.4 (product/Frostman bounds) | VALID | |
| N.5a, N.5b, N.5 (monotone harmonic measure with ground node) | VALID | cosmetic fix F2 in the N.5a statement |
| N.5′ (battery at the ground) | VALID | |
| N.6 (merging, under (NW)) | VALID | |
| N.6′ (merging without (NW): (b′), (c′), (L), (f′), (g′)) | VALID | cosmetic fix F4; new numerics across wall-detachment times |
| N.8a (continuum window equilibrium) | VALID WITH FIXES | F1: the error term in "no atoms" is $\varepsilon\,o(\delta^{1-\beta})$, not $O(\varepsilon\delta)$ |
| N.11a, N.11b, N.11, Remark (1) after N.11 | VALID | cosmetic fix F3 (index $b$) |
| N.12a (support an interval; $C^\infty$ density) | VALID | |
| N.12 (local density bound $\nu_{\rm na}\le C_*m_1$) | VALID | Step 2 checked in detail (§2.12) |
| N.12′ (answer to (B)) | VALID | |
| N.12″ ((H1) near two-sided points $\iff$ atom–atom sum finite) | VALID | consistent with $k(0)=0$ of the paper |
| §8 side claims (discrete Harnack, discrete straddle) | VALID WITH FIXES (cosmetic) | F5; not used anywhere |

## 1. Use of cited results

* **Proposition WI** is used only through (2.1) in the proof of N.1′, for a good window $(a,b]$ (both endpoints of finite upper
  density). This is the verified case (paper text after prop:WI; Remark blindroutes (b); also blind_reconstruction_G, seventh pass).
  Dependence: N.1′ → N.1 → N.2, N.3(c) → N.7 (conditional) and N.12 (through $\mu_n\to\nu|_\Omega$ and $\mu^u_n\to\nu_{\rm na}|_\Omega$).
  N.5, N.5′, N.6, N.6′, N.8a, N.12a do not use Prop WI at all (they are statements about the frozen-exterior window problem).
  No † result of the paper is used as an input (§10 of the constructor is accurate).
* **Theorem F** (verified) is used in N.0(b): $\nu(\mathbb R\setminus\Omega)>0$. This is load-bearing twice: strict decrease of
  $W^\Omega$ (strict convexity of $U$, uniqueness in N.1, N.3, comparison without pinning) and $\lambda_0=\min c_i\cdot\inf_{[a,b]}w>0$ in N.6′(L).
* Standard results: Lebesgue–Besicovitch, Helly, Schoenberg ($-|z|^\alpha$, $0<\alpha<2$, conditionally positive definite), microlocal
  elliptic regularity for $x$-independent elliptic symbols in $S^m_{1,0}$, Rademacher in one variable, Mattila Thm 6.9. All are
  applied within their hypotheses (checked below).

## 2. Claim-by-claim

### 2.1 N.0
(a) Dyadic shells give admissibility; $\nu(\{e\})\le Mh\to0$; density of good endpoints from Lebesgue–Besicovitch. (b) Bounds uniform
in $t\in[a,b]$: near the window, $(a-\tau)^{-\beta}$ and $(\tau-b)^{-\beta}$ are $\nu$-integrable by admissibility of $a,b$; far away the mean
value bound $\beta|t|(|\tau|/2)^{-1-\beta}$ and restricted growth. Strict decrease: integrand $k(s-\tau)-k(t-\tau)>0$ for every exterior
$\tau$, and the exterior is $\nu$-nonnull by Theorem F. VALID.

### 2.2 N.1′
The rewriting of $\Gamma_\Omega(g)$ as $\int g'X_\Omega$ is absolutely convergent ($B\le(b-a)^{1-\beta}\nu(\Omega)^2$). (i) $g=1$; (ii) $g=t$ and
$g=\int\varphi$; $X_\Omega=\tilde Z$ a.e. and $\tilde Z=Z$ off atoms. (iii) Fatou along $p_n\uparrow p$ (indicator limit $\mathbf 1_{y<p\le x}$) and
$p_n\downarrow p$ (limit $\mathbf 1_{y\le p<x}$), with $Z(p_n)\to Z(p)$, resp. $Z(p+)$, by dominated convergence ($W^\Omega$ bounded on $[a,b]$).
The displayed two-sided bound follows from (i) and monotonicity of $W^\Omega$. VALID.

### 2.3 N.1
Step 1: convexity along $T_s$ (arguments $T_s(x)-T_s(y)\ge0$ affine in $s$; $V$ convex on $[0,\infty)$). Step 2: the quotients of a
convex function decrease to $\phi'(0)$ and are bounded above, so monotone convergence gives $D^+e(0)=B-\mathcal A(T)+\int(c-W^\Omega)(T-x)\,d\nu$
in $[-\infty,\infty)$ (correct even if $\mathcal A(T)=\infty$ a priori). Step 3: $T(x)-T(y)=j^-(x)+\mu_T((y,x))+j^+(y)$; the jump terms combine
with the atoms of $\mu_T$ into $j^\mp X^\mp_\Omega$; the continuous part $\mu^c_T$ may be singular with respect to Lebesgue measure, so the
a.e. identity $X_\Omega=Z$ would not suffice — the proof correctly uses the **everywhere** bound $X_\Omega\le X^-_\Omega\le Z$ of N.1′(iii).
The bracket after Fubini is $\mu_T((x,b))+j^+(x)=T(b-)-T(x)$; $x=b$ is $\nu$-null (N.0(a)). Step 4 uses N.1′(iv). Step 5: a convex $e$
with $e(1)=e(0)$ and $D^+e(0)\ge0$ is constant; pointwise midpoint defects vanish a.e.; strict convexity of $U$ gives $T=\mathrm{id}$
$\nu$-a.e. VALID.

### 2.4 N.2
$T(K)\subset K$; the mean-zero condition makes the outer integral absolutely convergent. The term $(T(x)-x)k(-\tau)\mathbf 1_{|\tau|>1}$ must
stay inside the $\tau$-integral ($\int|\tau|^{-\beta}d\nu$ may diverge); the proof does this implicitly: the combined integrand is
$O(L|\tau|^{-1-\beta})$ on $K\times(\mathbb R\setminus\Omega)$, the order is exchanged, and the inner $x$-integral of $(T(x)-x)k(-\tau)$ vanishes
for every $\tau$. Bookkeeping of $\frac12\iint_{\Omega^2}$ versus $K^2$, $K\times(\Omega\setminus K)$ is correct. VALID (optional fix F6).

### 2.5 N.3
(a) Strict convexity on $K_N$ (linear arguments of $V$ of fixed sign; $\sum c_iU(q_i)$ strictly convex); strict order by the cusp
$V(\delta)-V(0)=-\delta^{1-\beta}/(1-\beta)$ against $O(\delta)$ changes, with the moves feasible by maximality (block at $a$: move the last
particle right; otherwise the first particle left); KKT signs at the walls correct. (b) Comparison without pinning: at the maximum
$D_s>0$ one has $\rho_s>a$ and $q_s<b$, all pair terms move the right way, and $W^\Omega(\rho_s)<W^\Omega(q_s)$ is strict; no pinning needed
because $W^\Omega$ is strictly decreasing. (c) Upper bound by the quantile discretization, Helly compactness, the representation
$S\circ Q=R$ a.e. (the treatment of atoms via $J_j$ and of $F(x)\in\{0,m\}$ is correct), then Theorem N.1. VALID.

### 2.6 N.4
(i) from $X^+_\Omega(p)\le Z(p+)\le C_\Omega$. (ii) median point $p\in\bar I\subset(a,b)$ of $\nu_{\rm na}|_I$. (iii) Tonelli,
$\int\lambda((-\infty,x))\,d\lambda(x)=\frac12(\lambda(\mathbb R)^2-\sum\lambda(\{x\})^2)\ge\frac12\lambda_{\rm na}(\mathbb R)^2$. (iv) Mattila 6.9(1) on the
good set; countably many good windows. VALID.

### 2.7 N.5a, N.5b, N.5
* N.5a (α): interior ratios are monotone in $q_\tau$ with the right block $>c_{i+1}/c_i>$ left block; $\rho_G$ is an average of exterior
  values each strictly between the two blocks (right exterior: below every right interior ratio and above 1; left exterior: above every
  left interior ratio and below 1). Also correct when $u,u'$ lie left of the pair (the list then reads $i+2,\dots,r,r+1,\dots,N,G,1,\dots,i-1$,
  same monotonicity). (β): integrands $((q_N-q_\tau)/(q_\tau-x))^{1+\beta}$ and $((q_N-q_\tau)/(x-q_\tau))^{1+\beta}$ (base derivative
  $(q_N-x)/(x-q_\tau)^2<0$) decrease in $q_\tau$, so $\rho$ **decreases along the list $1,\dots,N-1$ itself** — the parenthetical "(in case (β):
  along the reversed list)" in the statement contradicts the proof (fix F2); harmless, since N.5b only needs strict monotonicity.
  (γ): correct.
* N.5b: correct (choose $\theta$ between the two blocks; one exceptional index).
* N.5: base point (weights $1,1,\varepsilon,\dots$; exterior $\theta\lambda$): the limit linear system is nonsingular with the stated unique
  solution, so solutions converge; $\eta^0_N>0$ because $w_{r+1}/w_r$ is an average of exterior ratios each $<R(q_N)$. Continuation over
  the convex data space (positions fixed, weights and exterior scale vary; $w$ continuous by dominated convergence). Case (1): one sign
  change of $h_\tau=v-\eta_\tau$ along the list, then N.5a+N.5b force $\eta_r=\eta_{r+1}$. Case (2): a harmonic neighbour of $r+1$ (or $r$)
  is a strictly positive average of all values, all on one side. Conductances to $G$ are positive since $\lambda\ne0$. VALID.

### 2.8 N.5′
Base point $\eta^0_\sigma=c_{r+1}\psi_{\sigma,r+1}/(c_{r+1}\psi_{\sigma,r+1}+w'_\sigma)\in(0,1)$, strictly decreasing (both exterior ratios increase in
$q_\sigma$, including the mass $c_r\delta_a$). Continuation: interior consecutive equalities by N.5a(α) with exterior $\lambda+c_r\delta_a$ (allowed by
Remark (1) after N.5); $\eta_{r+2}=1$ and $\eta_N=0$ excluded because both terminals have positive conductance to every node. Mirror case
and the case with $N$ also at $b$ (extra exterior mass at $b$) are covered. Re-run of `code_N/exp_eta_wall.py`: 11 850 trials, smallest
consecutive decrease $6.3\cdot10^{-18}>0$ (rounding level, as reported). VALID.

### 2.9 N.6 (under (NW))
(a), (d), (e) correct (on $A_0$, $E_{\mathcal P}=E_{\mathcal P'}$ because $V(0)=0$ and the diagonal carries no self-energy). (b), (c) correct
under (NW). (f): the Hessian of $E_{\mathcal P}$ at a strictly ordered interior point is exactly $L$ (off-diagonal $-c_ic_l\psi$, diagonal
$\sum_lC_{il}+c_iw_i$ with $w=-(W^\Omega)'$); differentiating the equilibrium equations gives $(H_\sigma)$, the summed pair equation, hence
$(H_G)$, and (P); so $\dot q=\eta$ of N.5. (g) sign of the gap derivatives. VALID.

### 2.10 N.6′ (the requested first target)
* **(b′)** Case analysis complete: a coincident block cannot contain both $r,r+1$ ($t>0$); interior block: an end that is not a pair member
  moves outward; block at $a$: $B=\{1,\dots,j\}$, $r+1\notin B$; if $j\ne r$ move $j$; if $j=r$ move the pair rigidly unless $r+1$ starts a
  block at $a+t<b$, which is interior and handled by the first case. The cusp gives a decrease of order $\delta^{1-\beta}$ against $O(\delta)$.
  Consequence: only $q_1=a$ and $q_N=b$ can occur.
* **(c′)** KKT as stated.
* **(L)** Checked line by line. The stretching map $x\mapsto b-(b-x)\kappa$, $\kappa=\frac{b-p_r-s'}{b-p_r-s}>0$, is increasing, fixes $b$ and sends
  $p_{r+1}$ to $p_r+s'$, so $S_{s\to s'}(A_s)\subset A_{s'}$. Exactly $\Delta_\sigma=(b-q'_\sigma)(t-t')/(b-q'_{r+1})$, so $|\Delta_\sigma|\le2(b-q'_\sigma)|t-t'|/\theta_0$
  (the stated 4 is safe), and $|\Delta+\Delta'|\le C|t-t'|\,|q-q'|$ (denominators $\ge\theta_0/2$). The variational inequalities hold because
  $q$ minimizes the $C^1$ convex $E$ on the convex set $A_t$ and $S_{t'\to t}(q')\in A_t$. Strong monotonicity: the pair part is convex on
  $K_N$ (gradient monotone along the segment $[q,q']\subset K_N$), and $U''=w\ge\inf_{[a,b]}w>0$ (exterior nonzero, Theorem F). Field term:
  $w(s)\le C_1((b-s)^{-\beta}+1)$ on $[a+t_0,b)$ from the finite upper density of $b$ (dyadic shells; $b$ carries no atom), and the
  two-case estimate gives $|W^\Omega(x)-W^\Omega(y)|(b-y)\le C|x-y|$ ($W^\Omega$ is continuous at $b$, so the fundamental theorem of calculus
  applies up to $b$). Pair forces Lipschitz on the segment (gaps $\ge g_0/2$). The quadratic inequality gives $|q(t)-q(t')|\le C'|t-t'|$
  uniformly for $|t-t'|<\delta_0$, hence Lipschitz on $[t_0,\gamma^{**}]$. Minor: take $|q-q'|<\min(g_0,\theta_0)/4$ so that the side
  chosen at $t$ also works at $t'$ (fix F4).
* **(f′)** At a differentiability point: a wall particle has $\eta=0$ (minimum of $q_1-a$); interior particles keep $F_\sigma=c$ on a
  neighbourhood (continuity), so $(H_\sigma)$ holds; the pair equation holds when the pair is off the walls; stuck particles join the ground
  node, and the reduced system is exactly N.5 (pair off the walls) or N.5′ ($r=1$ at $a$, or $r+1=N$ at $b$); $r=1$ at $a$ together with
  $r+1=N$ at $b$ would force $N=2$. The ground Kirchhoff law of the reduced system follows from the reduced equations as in N.5.
* **(g′)** Signs: a stuck neighbour has $\eta=0$ and the free neighbour is on the correct side of $0$. Lipschitz gaps are absolutely
  continuous, so a.e. negative derivative integrates. Then $t_0\downarrow0$ with (e), (d). VALID.
* *Observation (not needed, but it sharpens the picture).* By (g′), particles left of the pair are nonincreasing in $t$ and particles
  right of it nondecreasing, so as $t$ decreases particles only **leave** the walls; since only particles $1$ and $N$ can touch them,
  there are at most two switching times. The numerics of §3 realize exactly these detachment events.

### 2.11 N.8a
Existence (weak compactness, continuity of $V,U$ on compacts) and uniqueness (Schoenberg: for compactly supported signed $\sigma\ne0$
with $\sigma(\mathbb R)=0$, $-\iint|x-y|^{\alpha}d\sigma d\sigma=c_\alpha\int|\hat\sigma|^2|\xi|^{-1-\alpha}>0$, the integral converging at $0$ because $\hat\sigma(\xi)=O(|\xi|)$
and $\alpha<2$) are correct. **No atoms: the error term is wrong as written.** Moving mass $\varepsilon$ from an atom $w\delta_p$ to $p+\delta$
changes $\mathcal E$ by
$$-\varepsilon(w-\varepsilon)\frac{\delta^{1-\beta}}{1-\beta}+\varepsilon\int[V(p+\delta-y)-V(p-y)]\,d\mu'(y)+\varepsilon[U(p+\delta)-U(p)],\qquad\mu'=\mu_{\rm eq}-w\delta_p .$$
The middle term is not $O(\varepsilon\delta)$ in general ($V$ is only $(1-\beta)$-Hölder at $0$ and $\mu'$ may charge every neighbourhood of
$p$). It is $\varepsilon\,o(\delta^{1-\beta})$: for $|y-p|<2\delta$ the integrand is $\le2(3\delta)^{1-\beta}/(1-\beta)$ and $\mu'((p-2\delta,p+2\delta))\to\mu'(\{p\})=0$;
for $|y-p|\ge2\delta$ it is $\le2^\beta\delta|p-y|^{-\beta}$, and $\delta\int_{|y-p|\ge2\delta}|p-y|^{-\beta}d\mu'\le2^{-\beta}\delta^{1-\beta}\mu'(B(p,\eta)\setminus\{p\})+\delta\eta^{-\beta}m_\Omega=o(\delta^{1-\beta})$.
So first fix $\delta$ small, then $\varepsilon\le w/2$ small: the change is negative and the conclusion stands (fix F1). Convergence of the
discrete minimizers: as N.3(c) ($E_{\mathcal P}(q)=\mathcal E(\mu_q)$ exactly, since $V(0)=0$), with uniqueness of $\mu_{\rm eq}$. VALID WITH FIXES.

### 2.12 N.12a, N.12, N.12′, N.12″ (the requested second target)
* **N.12a.** (i) first variation toward $m_\Omega\delta_x$ (derivative $m_\Omega P(x)-\int P\,d\mu_{\rm eq}$, the $\frac12$ doubling correctly); $P$
  continuous. (ii) On a gap $[\alpha_1,\alpha_2]$ with endpoints in the support, every $V(\cdot-y)$, $y\in\operatorname{supp}\mu_{\rm eq}$, is convex (the
  sign of $x-y$ is fixed, also for $y=\alpha_1,\alpha_2$) and $U$ is strictly convex, so $P<\lambda$ inside, contradicting (i). Support is a
  non-degenerate interval; $Q_{\rm eq}$ continuous and strictly increasing with values in $(\alpha,\alpha')$. (iii) $V\in W^{1,1}_{\rm loc}$,
  $V'=-k$, so $k*\mu_{\rm eq}=c-W^\Omega$ on $(\alpha,\alpha')\subset(a,b)$; $W^\Omega\in C^\infty(a,b)$ by differentiation under the integral
  (restricted growth). $\hat k(\xi)=-2i\Gamma(1-\beta)\cos(\pi\beta/2)\operatorname{sign}(\xi)|\xi|^{\beta-1}$ is correct (convention $\hat f=\int fe^{-ix\xi}$) and
  nonzero for $\beta\in(0,1)$; $(1-\theta)\hat k\in S^{\beta-1}_{1,0}$ ($x$-independent, smooth, symbol estimates) and elliptic; $(\theta\hat k\hat\mu_{\rm eq})^\vee$
  is smooth ($\theta\hat k\in L^1$ compactly supported, $\hat\mu_{\rm eq}$ bounded); $\mu_{\rm eq}\in\mathcal E'$. Microlocal elliptic regularity applies.
  VALID.
* **N.12 Step 1.** $\varepsilon(h)\to0$: N.8a gives a.e. convergence for every sequence of partitions with mesh $\to0$; monotone functions
  converging a.e. to a continuous limit converge uniformly on compacts of $(0,m_\Omega)$, and $\mathcal U\subset(0,m_\Omega)$ is compact. Correct.
* **N.12 Step 2 (the questions asked).** *Is $q^{0,n}$ obtained from $q^n$ by splitting atoms, so that merging gives $q^n$ from $q^{0,n}$?*
  Yes. $\mathcal P^0_n$ is by definition $\mathcal P_n$ with each atom cell $J^{(n)}_j$ split into pieces of lengths in $[m_n,2m_n]$ (possible
  because $|J^{(n)}_j|\ge w_j\ge2m_n$). Merging the pieces of each atom cell one neighbour at a time is a finite chain of partitions from
  $\mathcal P^0_n$ to $\mathcal P_n$. Each link is a single merge of two consecutive cells, compared by N.6′ between the unique minimizers of
  consecutive partitions (same frozen exterior $\nu|_{\mathbb R\setminus\Omega}$, same good window). The end of the chain is $q^{\mathcal P_n}=q^n$
  by uniqueness (N.3(a)). *Do runs of unit cells stay consecutive?* Yes: unit cells of $\mathcal P_n$ are cells of every intermediate
  partition (identified by their quantile intervals; only indices shift), merges happen only inside atom cells, and two consecutive cells of
  a run are never a merging pair. So at every link the gap between two consecutive particles of a run is a gap with
  $\sigma,\sigma+1\notin\{r,r+1\}$, and N.6′ (no (NW)) says it does not decrease. Summing consecutive gaps gives
  $q^n_{i'}-q^n_i\ge q^{0,n}_{i'}-q^{0,n}_i$. Correct.
* **N.12 Step 3.** For large $n$, unit particles in $(a',b')$ have cells in $(u_1/2,(u_2+m_\Omega)/2)\subset\mathcal U$. This follows from $R_n\to Q$ at
  continuity points $u'\in(u_1/2,u_1)$ with $Q(u')\le a'-\delta$ and $u''\in(u_2,(u_2+m_\Omega)/2)$ with $Q(u'')\ge b'+\delta$. The particles of a run
  in a component $J$ form a consecutive block with quantile union $[s,s']$. Step 1 at interior points of the end cells plus continuity of
  $Q_{\rm eq}$ gives the endpoint estimates; with Step 2, $Q_{\rm eq}(s')-Q_{\rm eq}(s)\le q^n_{i_k}-q^n_{i_1}+2\varepsilon_n$ (also for $k=1$). The masses
  equal $\mu_{\rm eq}([Q_{\rm eq}(s),Q_{\rm eq}(s')])$ (no atoms, $Q_{\rm eq}$ strictly increasing). The images have disjoint interiors inside $K_{\rm eq}$.
  The hulls are disjoint inside $G$: different components are disjoint, and different runs in one component are separated by an
  atom particle. There are at most $n+1$ runs because there are $n$ atom cells. Hence
  $\mu^u_n(G)\le C_*(|G|+2r(n+1)\varepsilon_n)$ and $\varepsilon_n\le n^{-2}$. Correct.
* **N.12 Step 4.** $\mu^u_n\to\nu_{\rm na}|_\Omega$ weakly on $[a,b]$ (proof of N.7: atom particles $\to p_j$, $|J^{(n)}_j|\to w_j$, $\sum_{j>n}w_j\to0$, and
  small atoms inside unit cells disappear in the limit); portmanteau for the open set $G$; increasing unions; outer regularity. VALID.
* **N.12′.** The set $Y$ of one-sided support points is countable (rational in the empty side), hence $\nu_{\rm na}$-null; points off
  $\operatorname{supp}\nu$ are $\nu$-null. Around a two-sided $x$: a good window $(a,b]\ni x$ (N.0(a)) and $a<a'-\delta<a'<x<b'<b'+\delta<b$ with
  $F(a'-\delta)>0$, $F(b'+\delta)<m_\Omega$ (two-sidedness). Lindelöf covering. Nothing is claimed at one-sided points, where the density
  may be unbounded; that is consistent with the statement ("locally bounded near points charged on both sides"). VALID.
* **N.12″.** The paper sets $k(0)=0$ (main.tex l. 107), so the diagonal, including atoms, contributes nothing to (H1); na–na and
  mixed parts are finite by the density bound on a small $I\ni x$ (two-sided). VALID.

### 2.13 N.11a, N.11b, N.11
N.11a: $\varphi'\ge0$ via Jensen for $s\mapsto s^{(1+\beta)/\beta}$; equality at $t=0$; re-run of `code_N/check_lineL2.py`: margins $\ge0$ for
$\beta\in\{0.05,\dots,0.99\}$. N.11b: max-principle argument as in N.3(b); entries of $\rho$ below $a$ are allowed since only $F_s$ with
$\rho_s\in(a,b]$ is used. N.11(i): right-of-block bound via N.11a with $t=u-\ell$, $L=p\ell$ (step function below the left Riemann
average), left-of-block bound by Jensen and $\bar y<\zeta_R$, shift by $s\le0$ (if $\rho^s_\sigma\in(a,b]$ then $x_\sigma\in(a,b]$), then N.11b. (ii)
mirror, (iii) trivial. Remark (1): along each merging path (N.6′, a.e. signs of N.5/N.5′) the block hull only shrinks, and the end
point $q^*$ does not depend on the merge order (uniqueness). VALID; rename the block index $b$ (fix F3).

### 2.14 §8 side claims
(i) Discrete Harnack: correct for interior $i,i+1$, but $\max|(W^\Omega)'|$ must be taken over $[q_i,q_{i+1}]$ (over $[a,b]$ it can be $+\infty$,
since $|(W^\Omega)'|\asymp\operatorname{dist}^{-\beta}$ near an endpoint with exterior density). (ii) Discrete straddle: $X^\mu=Z^\mu$ on gaps needs all particles
interior (otherwise wall multipliers enter), and the bound is $\sup_{[a,b]}|W^\Omega-c|\,m_\Omega$, not "$C_\Omega m_\Omega$" ($C_\Omega$ is defined in N.4 for
$\nu$). Not used anywhere (fix F5).

## 3. Numerics

Short re-runs of the constructor's code (nice 10, one thread): `exp_eta_wall.py` (11 850 trials; min decrease $6.3\cdot10^{-18}>0$) and
`check_lineL2.py` (margins $\ge0$): consistent with §9 of the constructor.

Independent tests of N.6′ **with wall contact** (the constructor's solver keeps particles off the walls). Window $[0,1]$, exterior
Lebesgue densities $d_L,d_R\in[0,2]$ on both sides plus random exterior atoms, weights over up to 3 decades, $\beta\in\{0.3,0.5,0.8\}$.

* `code_hostile_N/wall_merge.py` (active-set Newton with KKT release and a Newton polish): path $q(t)$ on $A_t$ from $t=\gamma^{**}$ to
  $10^{-7}\gamma^{**}$ (65 points). `wall_merge_rand_s3.txt`: 27 trials, 23 with a particle at a wall; smallest final relative change of
  another gap $+9.7\cdot10^{-11}$; smallest step change $-8.9\cdot10^{-10}$ with KKT residual $3.2\cdot10^{-11}$ (solver level);
  path end vs. direct merged minimizer $2.0\cdot10^{-8}$. `wall_merge_crit_s2.txt`: marginal contact, 4 successful trials (several
  solver failures at $\beta=0.8$, reported as such).
* `code_hostile_N/wall_switch.py` (for each of the four wall patterns, an equality-constrained damped Newton solve; keep the KKT-valid
  pattern). The force is tuned by bisection so that particle 1 is just stuck at $a$ in $q^{**}$, next to the merging pair, so the merge
  pulls it off the wall. `wall_switch_s12.txt` and `wall_switch_s13.txt`: 21 trials ($\beta=0.3,0.5$), **12 with a contact switch along
  the path** (detachment of particle 1, sometimes with particle $N$ staying at $b$; switching at $t/\gamma^{**}\in[0.31,0.99]$). The smallest
  relative step change of another gap is $-2.1\cdot10^{-12}$ (rounding level), and $\max|\Delta q/\Delta t|<1$ with no growth at the
  switching times (Lipschitz path). No violation of N.6′. Limitation: no $\beta=0.8$ trial survived the bisection (solver failures at
  extreme compression). Only detachments occur, which by the observation in §2.10 are the only possible switches.

* `code_hostile_N/run_stretch.py` (direct check of **N.12 Step 2**): $\mathcal P$ = 20–50 unit cells of lengths in $[m,2m]$ with 1–3 atom cells
  of lengths in $[2m,8m]$ at random places; $\mathcal P^0$ = the same with the atom cells split into equal pieces in $[m,2m]$; random
  two-sided exteriors with atoms near the walls, random uniform force, walls allowed. `run_stretch_s22.txt`: 86 solved trials
  ($\beta\in\{0.3,0.5,0.8\}$; 4 solver failures, reported), 51 of them with a particle at a wall. **Every** gap between consecutive unit
  particles of a run is larger in $q^{\mathcal P}$ than in $q^{\mathcal P^0}$; smallest relative increase $+7.4\cdot10^{-6}$.

N.12 Steps 1, 3, 4 and N.12a are analytic statements and were not tested numerically.

## 4. Novelty

Brief search (reflectionless measures for Riesz-type kernels $s\in(d-1,d)$; Jaye–Nazarov, reflectionless measures I/II and the
nonexistence results quoted in the paper; product measures $m_{d-1}\otimes\nu$; singular continuous reflectionless measures). We found no
statement that the non-atomic part of a $k$-reflectionless measure ($k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $0<\beta<1$) on the line is absolutely
continuous; the paper itself (version 11, §§ on open problems, l. 3471 and l. 3677) lists this as open for non-periodic measures.
For $\beta=1$ (Cauchy kernel, spectral notion), a 2026 preprint (arXiv 2609.27133, Widom-type sets) has reflectionless measures with
singular continuous parts; this does not conflict with N.12′, whose proof uses $\beta<1$ essentially ($V(0)=0$ finite, so merging is a
deformation inside $K_N$; $V$ convex on $[0,\infty)$). **Verdict: NEW AS FAR AS WE CAN TELL.**

## 5. Required and recommended fixes (exact)

* **F1 (N.8a, required, local).** Replace "changes $\mathcal E$ by $-\varepsilon w\delta^{1-\beta}/(1-\beta)+O(\varepsilon\delta)+O(\varepsilon^2)<0$" by
  "changes $\mathcal E$ by $-\varepsilon(w-\varepsilon)\delta^{1-\beta}/(1-\beta)+\varepsilon\,o(\delta^{1-\beta})+O(\varepsilon\delta)$, where $o(\cdot)$ is uniform in $\varepsilon$ and comes from the interaction
  with $\mu'=\mu_{\rm eq}-w\delta_p$ (split $|y-p|<2\delta$, using $\mu'(\{p\})=0$, and $|y-p|\ge2\delta$, using $|V(p+\delta-y)-V(p-y)|\le2^\beta\delta|p-y|^{-\beta}$);
  choose $\delta$ small, then $\varepsilon\le w/2$ small."
* **F2 (N.5a statement, cosmetic).** Delete "(in case (β) below: along the reversed list)".
* **F3 (N.11, cosmetic).** Rename the first block index $b$ (clashes with the window endpoint $b$, e.g. in "$x_\sigma\in(a,b]$" next to $x_{b+p}$).
* **F4 (N.6′(L), cosmetic).** State $\Delta_\sigma=(b-q'_\sigma)(t-t')/(b-q'_{r+1})$, so $|\Delta_\sigma|\le2(b-q'_\sigma)|t-t'|/\theta_0$ and $|\Delta+\Delta'|\le C|t-t'||q-q'|$; require
  $|q-q'|<\min(g_0,\theta_0)/4$ so that the side chosen at $t$ works at $t'$.
* **F5 (§8 (i), (ii), cosmetic).** In (i) take $\max|(W^\Omega)'|$ over $[q_i,q_{i+1}]$; in (ii) assume interior particles and replace $C_\Omega m_\Omega$ by
  $\sup_{[a,b]}|W^\Omega-c|\cdot m_\Omega$.
* **F6 (N.2, optional clarity).** Say explicitly that the term with $(T(x)-x)k(-\tau)\mathbf 1_{|\tau|>1}$ is integrated jointly with the $V$-difference
  (absolutely integrable on $K\times(\mathbb R\setminus\Omega)$), and that the inner $x$-integral vanishes for each $\tau$; it cannot be split off,
  since $\int|\tau|^{-\beta}d\nu$ may diverge.
* Optional addition to N.6′: the observation of §2.10 (only detachments, at most two switching times).

## 6. Answer to (B)

Yes: Corollary N.12′ answers (B) **negatively** for every $k$-reflectionless measure on $\mathbb R$, periodic or not ($\nu_{\rm na}\ll m_1$, with
locally bounded density near two-sided points). The chain N.1′ → N.1 → N.3 → N.12 (with N.5/N.5′ → N.6′ and N.8a → N.12a) has no gap
after fix F1, and it uses Proposition WI only in its verified case and Theorem F. Per protocol this is a single-pass result until an
independent blind reconstruction confirms it. (A)/(H1-loc) remains open; by N.12″ it reduces at two-sided points to finiteness of
$\sum_{j\ne l}w_jw_l|p_j-p_l|^{-\beta}$ for the atoms near the point, and one-sided points are not covered.
