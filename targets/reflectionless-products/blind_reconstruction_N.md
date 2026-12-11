# Blind reconstruction N (level 1) — reflectionless-products, fourteenth pass

Curated by Paata Ivanisvili

Level 1 (statements R1–R7 of `blind_statements_N.md` only). No git write command was run.

## Verdicts

| Statement | Verdict |
|---|---|
| R1 window minimality | PROVED (with the implicit hypothesis $\nu\ne0$) |
| R2 discrete window problems | (a), (b) PROVED; (c) PROVED WITH CORRECTION (the hypothesis on the atom cells must be uniform in $j$, see R2(c)) |
| R3 monotone harmonic measure | PROVED |
| R4 merging in a window | PROVED (walls handled by a regularization with atoms of mass $\varepsilon$ at $a,b$) |
| R5 continuum equilibrium | PROVED (for $m>0$) |
| R6 no singular continuous part | PROVED (a) and (b) |
| R7 (H1) near a two-sided point | PROVED |

**Black boxes used (paper v11, all unmarked):** the definitions of §1.2 (`subsec:defs`; the statements say "§2"): $k$-reflectionless, restricted growth, admissible point; the window field (eq:WOmega); Proposition WI (prop:WI) **only for windows whose endpoints have finite upper density** (the verified case, Remark blindroutes(b)), with its global constant $c$; Theorem F (thm:F). Lemma PLG, Lemma PLGlimit and Section 18 were read for orientation only and are not used. Standard analysis: Helly's selection theorem; the Lebesgue–Besicovitch differentiation theorem (finite upper derivative of a locally finite measure w.r.t. $m_1$ at $m_1$-a.e. point, [Mattila, Thm 2.12]); Fourier transform of the homogeneous function $|x|^{1-\beta}$ (a homogeneous distribution $C_\beta|\xi|^{-(2-\beta)}$, $C_\beta\ne0$, no term at $0$ since $2-\beta\notin\mathbb Z$); pseudolocality of classical pseudodifferential operators ($\operatorname{singsupp}Pf\subset\operatorname{singsupp}f$); the implicit function theorem.

**Files read:** `targets/ROLES.md`, `targets/reflectionless-products/blind_statements_N.md`, `paper/reflectionless-products/main.tex` (§1.1–1.3 statements, §1 Method/Verification/Markers, start of §14 incl. the proof of Prop WI and Remark blindroutes, §16.2 (PLG lemmas), §17, §18). I did not open `constructor_N.md`, `code_N/`, `audit_hostile_N.md`, `AUDIT.md`, `NOTE.md`, `STATE.md`; I also did not need (and did not open) the J–M constructor/reconstruction files. No numerics were run (`code_blind_N/` is empty).

**Conventions.** Throughout $\nu\ne0$ (for $\nu=0$, R1's "strictly decreasing" fails and $c$ is not unique). $V'=-k$, $V''=\psi>0$ off $0$, $V(0)=0$; $V$ is strictly convex on $[0,\infty)$ and on $(-\infty,0]$; $k$ is decreasing on $(0,\infty)$ and on $(-\infty,0)$. $\lambda:=\nu|_{\mathbb R\setminus\Omega}$. A finite-upper-density point $e$ has $\nu(\{e\})=0$ and is admissible (layer cake: $\int_{|\tau-e|<h_0}|\tau-e|^{-\beta}d\nu\le Mh_0^{1-\beta}/(1-\beta)$).

---

## R1 — PROVED

**Field.** For $t\in[a,b]$, $\tau<a$: $|t-\tau|^{-\beta}\le(a-\tau)^{-\beta}$; $\tau>b$: $|t-\tau|^{-\beta}\le(\tau-b)^{-\beta}$; these majorants are $\nu$-integrable near $a$, $b$ (admissibility) and $\nu(\{a\})=0$; far away $|\kappa(t,\tau)|\le C(1+|\tau|)^{-1-\beta}$ uniformly in $t\in[a,b]$ (mean value theorem), integrable by restricted growth. Dominated convergence: $W^\Omega$ is finite and continuous on $[a,b]$; for $t\in(a,b)$ one may differentiate under the integral: $W^{\Omega\prime}(t)=-\int\psi(t-x)\,d\lambda(x)$, and $W^\Omega\in C^\infty(a,b)$. Strict decrease: for $a\le t<t'\le b$ and $\tau\in\mathbb R\setminus[a,b]$, $k(t-\tau)>k(t'-\tau)$ (monotonicity of $k$ on each half-line); $\nu(\{a\})=0$. So $W^\Omega(t)-W^\Omega(t')=\int[k(t-\tau)-k(t'-\tau)]d\lambda>0$ as soon as $\lambda(\mathbb R\setminus[a,b])>0$. If it were $0$, $\nu$ would be finite, hence a single atom by **Theorem F**, excluded. So $U'=c-W^\Omega$ is continuous and strictly increasing: **$U$ is strictly convex on $[a,b]$.**

**Window straddle identity.** For $p\in[a,b]$ let
$X(p)=\iint_{y<p<x}(x-y)^{-\beta}d\nu d\nu$, $X^-(p)=\iint_{y<p\le x}$, $X^+(p)=\iint_{y\le p<x}$ (all over $x,y\in\Omega$), and
$Y(p)=\int_{(p,b]}U'\,d\nu$, $Y^-(p)=\int_{[p,b]\cap\Omega}U'\,d\nu$.
Let $g$ be Lipschitz on $[a,b]$. The integrand $k(t-\tau)(g(t)-g(\tau))$ is symmetric, so by Fubini ($\iint_{\tau<t}(t-\tau)^{1-\beta}<\infty$)
$\tfrac12\iint_{\Omega^2}k(t-\tau)(g(t)-g(\tau))=\iint_{\tau<t}(t-\tau)^{-\beta}\int_\tau^tg'=\int_a^bg'X\,dp$, and, writing $g(t)=g(a)+\int_a^tg'$,
$\int_\Omega g(W^\Omega-c)d\nu=-g(a)Y(a)-\int_a^bg'Y\,dp$. **Prop WI** (verified case) says $\Gamma_\Omega(g)=c\int_\Omega g\,d\nu$, i.e. $\int_a^bg'(X-Y)\,dp=g(a)Y(a)$ for all such $g$. With $g\equiv1$: $Y(a)=0$; then $g'$ ranges over $L^\infty(a,b)$ and $X-Y\in L^1$, so **$X=Y$ Lebesgue-a.e. on $(a,b)$.**

**Straddle bounds everywhere.** $Y$ is right-continuous with left limits $Y(p-)=Y^-(p)$ (dominated convergence, $U'$ bounded). For $p\in(a,b)$ take $p_k\downarrow p$ in the full-measure set $\{X=Y\}$: if $y\le p<x$ then $y<p_k<x$ for large $k$, so Fatou gives $X(p)\le X^+(p)\le\liminf X(p_k)=Y(p)$. With $p_k\uparrow p$: $X^-(p)\le\lim Y(p_k)=Y^-(p)$. At the ends: $X^+(a)=X(a)=0=Y(a)$, $X^-(b)=X(b)=0=Y^-(b)=Y(b)$ ($\nu(\{b\})=0$). In particular $X,X^\pm\le m\|U'\|_\infty$.

**Minimality.** Let $T:\Omega\to[a,b]$ be nondecreasing; $j^\pm(p)$ its one-sided jumps on $(a,b)$, $j^-(b)=T(b)-T(b-)$, $j^+(a):=T(a+)-a\ge0$, $\mu_c$ the continuous part of its Lebesgue–Stieltjes measure on $(a,b)$. For $a<y<x\le b$: $T(x)-T(y)=\mu_c((y,x))+\sum_{p\in(y,x)}(j^-+j^+)(p)+j^-(x)+j^+(y)$, and $T(x)-a=j^+(a)+\mu_c((a,x))+\sum_{p\in(a,x)}(j^-+j^+)(p)+j^-(x)$. With $\delta=|x-y|$, $\Delta=|T(x)-T(y)|$ (same sign as $x-y$), the tangent inequalities $V(\Delta)=V(\delta)-\delta^{-\beta}(\Delta-\delta)+B$, $B\ge0$, and $U(T(x))=U(x)+U'(x)(T(x)-x)+C(x)$, $C\ge0$, $C(x)>0$ iff $T(x)\ne x$ (strict convexity), and Tonelli give (all terms finite by the bounds above)
$$E_\Omega(T)-E_\Omega(\mathrm{id})=\tfrac12\!\iint\!B+\!\int\! C\,d\nu+\!\int_a^b\!(X-Y)dp+\!\int(Y-X)d\mu_c+\sum_p\big[j^-(p)(Y^--X^-)(p)+j^+(p)(Y-X^+)(p)\big].$$
(The coefficient of $j^-(p)$ collects the pairs with $y<p\le x$, that of $j^+(p)$ those with $y\le p<x$; the $U$-part gives the same structure with $Y^-$, $Y$, and $j^+(a)$ comes with $Y(a)=0$.) The third term is $0$, the rest are $\ge0$: $E_\Omega(T)\ge E_\Omega(\mathrm{id})+\int C\,d\nu$. Equality forces $\int C\,d\nu=0$, i.e. $T=\mathrm{id}$ $\nu$-a.e.; the converse is trivial. $\square$

**Quantile form (used below).** For nondecreasing $R:(0,m)\to[a,b]$ let $\mathfrak E(R)=\frac12\iint V(R(u)-R(v))\,du\,dv+\int U(R)\,du=\mathcal E(R_\#\mathrm{Leb})$. Then $\mathfrak E(Q)=E_\Omega(\mathrm{id})$. If $R$ is constant on every $J_j$, define $T(x)=R(F(x))$ for non-atoms $x\in\Omega$ and $T(p_j)=R|_{J_j}$; $T$ is nondecreasing, $T\circ Q=R$ off the countable set $\bigcup\partial J_j$ (if $Q(u)=x$ is not an atom then $F(x)=u$; if $Q(u)=p_j$ then $u\in\bar J_j$), so $T_\#\nu|_\Omega=R_\#\mathrm{Leb}$ and $\mathfrak E(R)=E_\Omega(T)$. Hence **(R1′)** $\mathfrak E(R)\ge\mathfrak E(Q)$ for every such $R$, with equality iff $R=Q$ a.e.

---

## R2 — (a),(b) PROVED; (c) PROVED WITH CORRECTION

$\partial_iE_{\mathcal P}(q)=c_i(c-F_i(q))$ at strictly ordered $q$; $E_{\mathcal P}(q)=\mathcal E(\sum_ic_i\delta_{q_i})$ because $V(0)=0$.

**(a)** $E_{\mathcal P}$ is continuous on the compact convex $K_N$; on $K_N$, $q_i-q_l$ has a fixed sign for $i>l$, so each $V(q_i-q_l)$ is convex, and $\sum c_iU(q_i)$ is strictly convex: unique minimizer. Strict order: if a maximal block $q_s=\dots=q_t=y$, $s<t$, existed, move $q_t$ to $y+\epsilon$ (if $y<b$) or $q_s$ to $y-\epsilon$ (if $y=b$); the pairs inside the block change $E$ by $-c\,\epsilon^{1-\beta}/(1-\beta)$ ($c>0$), all other terms by $O(\epsilon)$ ($V\in C^1$ off $0$, $U\in C^1[a,b]$): contradiction. KKT: interior $q_i$ can move both ways, so $F_i=c$; only $q_1$ can be at $a$ (only rightward moves: $F_1\le c$) and only $q_N$ at $b$ ($F_N\ge c$).

**(b)** Let $q=q^{\mathcal P}$, $D=\rho-q$, and suppose $D_s=\max D>0$. Then $\rho_s>a$, so $F_s(\rho)\ge c$; $q_s<b$, so $F_s(q)\le c$ by (a). For $l\ne s$, $\rho_s-\rho_l\ge q_s-q_l$ with the same sign, so $k(\rho_s-\rho_l)\le k(q_s-q_l)$; and $W^\Omega(\rho_s)<W^\Omega(q_s)$ (R1). Hence $F_s(\rho)<F_s(q)\le c$, a contradiction. The second statement is the mirror argument at $\min D<0$. $\square$

**(c) Correction.** The proof needs the atom cells to be close to the atoms *uniformly*: $\sum_{j\le n}\big(|J^{(n)}_j|-w_j\big)\to0$ (e.g. $J^{(n)}_j=J_j$). Read literally ("$|J^{(n)}_j|\to w_j$ for each fixed $j$"), the cell $J^{(n)}_n$ may keep a length $\ge\ell>0$ while $w_n\to0$. Then its particle carries mass $\ge\ell$, and the limit has an atom of mass $\ge\ell$ wherever these cells contain a fixed interval of $(0,m)\setminus\bigcup J_j$. This happens when, in $u$-order, an atom-free piece of $\nu|_\Omega$ of positive mass is followed by atoms with increasing indices accumulating at its end. I do not know whether a $k$-reflectionless $\nu$ with this configuration exists, so I only claim the corrected statement.

*Proof (corrected).* Let $Q_n=\sum_iq_i^{(n)}\mathbf 1_{I_i}$, so that $\lambda_n=(Q_n)_\#\mathrm{Leb}$ and $E_{\mathcal P_n}(q^{(n)})=\mathfrak E(Q_n)$. By Helly, a subsequence of any subsequence converges pointwise on $(0,m)$ to a nondecreasing $\bar Q$, which is constant on each $J_j$ ($Q_n$ is, for $n\ge j$). Dominated convergence gives $\mathfrak E(Q_n)\to\mathfrak E(\bar Q)$.

Competitor: $\rho^{(n)}_i=Q(u_i)$ with $u_i\in J_j$ if $I_i=J^{(n)}_j$ and $u_i\in I_i$ otherwise; it is nondecreasing in $i$. $R_n=\sum\rho^{(n)}_i\mathbf 1_{I_i}$ differs from $Q$ by more than $\varepsilon$ only on $\bigcup_{j\le n}(J^{(n)}_j\setminus J_j)$ (measure $\to0$) or at points $u$ where the oscillation of $Q$ over $[u-h_n,u+h_n]$ exceeds $\varepsilon$, $h_n\to0$ (measure $\to0$, since $Q$ has countably many jumps). So $R_n\to Q$ in measure and $\mathfrak E(R_n)\to\mathfrak E(Q)$. Thus $\mathfrak E(\bar Q)=\lim\mathfrak E(Q_n)\le\lim\mathfrak E(R_n)=\mathfrak E(Q)$, and (R1′) gives $\bar Q=Q$ a.e. Hence $\lambda_n\to Q_\#\mathrm{Leb}=\nu|_\Omega$ weakly (the limit is independent of the subsequence). The particle of $J^{(n)}_j$ is $Q_n(u)$, $u\in J_j$; a.e. convergence on $J_j$ (positive measure) along sub-subsequences gives the limit $p_j$. $\square$

---

## R3 — PROVED

Let $g(s)=\int\psi(s-x)\,d\lambda(x)$ (finite and continuous on $(a,b)$, $>0$). Let $L$ be the grounded Laplacian, $(L\eta)_\sigma=\sum_{l\ne\sigma}C_{\sigma l}(\eta_\sigma-\eta_l)+C_{\sigma G}\eta_\sigma$. Then $\eta^{\mathsf T}L\eta=\frac12\sum C_{\sigma l}(\eta_\sigma-\eta_l)^2+\sum C_{\sigma G}\eta_\sigma^2>0$ for $\eta\ne0$.

**Existence and uniqueness.** The system has $N$ equations and $N$ unknowns. If $\eta$ solves it with $\eta_{r+1}-\eta_r=0$, then $\sum_\sigma(L\eta)_\sigma=\sum C_{\sigma G}\eta_\sigma=0$ forces $(L\eta)_r+(L\eta)_{r+1}=0$. So $\eta^{\mathsf T}L\eta=\eta_r[(L\eta)_r+(L\eta)_{r+1}]=0$ and $\eta=0$.

**Reformulation.** The condition $\sum C_{\sigma G}\eta_\sigma=0$ is harmonicity at the node $G$ (with $\eta_G=0$). Put $\tilde\eta=\eta-\eta_r$. Then $\tilde\eta$ is harmonic at every node of $\{1,\dots,N,G\}$ except $r,r+1$, with $\tilde\eta_r=0$, $\tilde\eta_{r+1}=1$, $\tilde\eta_G=-\eta_r$. The claim is equivalent to strict decrease of $\tilde\eta$ along the cyclic order $r+1,r+2,\dots,N,G,1,\dots,r$ (then subtract $\tilde\eta_G$).

**Ratio monotonicity.** For two consecutive harmonic nodes $i,i'$ of the cycle, list the other nodes in cyclic order from $\mathrm{succ}(i')$ to $\mathrm{pred}(i)$. Then $\rho_\tau=C_{i\tau}/C_{i'\tau}$ is strictly monotone along the list:

- (A) $i,i+1$ particles: for particles $\tau$ to the right, $\rho_\tau\propto(u/(u+\delta))^{1+\beta}$ with $u=q_\tau-q_{i+1}$ (increasing, $<1$); for particles to the left, $\rho_\tau\propto((w+\delta)/w)^{1+\beta}$ with $w=q_i-q_\tau$ (increasing in $\tau$, $>1$). $\rho_G$ is an average with positive weights $\psi(q_{i+1}-x)d\lambda$ of the same expressions at $x\ge b>q_N$ and $x\le a<q_1$, hence strictly between the last right value and the first left value.
- (B) $(N,G)$: $\rho_\tau=c_N\psi(q_N-q_\tau)/g(q_\tau)$ and $g(s)/\psi(q_N-s)=\int_{x\le a}\big(\tfrac{q_N-s}{s-x}\big)^{1+\beta}d\lambda+\int_{x\ge b}\big(\tfrac{q_N-s}{x-s}\big)^{1+\beta}d\lambda$, where both integrands are strictly decreasing in $s<q_N$.
- (C) $(G,1)$ is the mirror of (B).

**Two-row lemma.** Let $a_\tau>0$, $\rho_\tau$ strictly monotone, $\sum a_\tau h_\tau=\sum a_\tau\rho_\tau h_\tau=0$, and $h$ change sign once. Choose $\theta$ at the sign change. All terms of $\sum a_\tau(\rho_\tau-\theta)h_\tau=0$ have one sign, so $h=0$ except at most at one $\tau^*$, and then $a_{\tau^*}h_{\tau^*}=0$.

**Continuity argument.** Use the parameters $(q,c,t)$ with $\lambda_t=t\lambda$, $t>0$; this set is convex, and $\tilde\eta$ depends continuously on it. Let $\mathcal G$ be the set where the strict chain holds; it is open.

*Nonempty.* Take $c_r=c_{r+1}=1$, other weights $\epsilon$, and $t=\epsilon'$. Divide the row of each other particle by $\epsilon$ and the row of $G$ by $\epsilon'$. The rescaled system is continuous in $(\epsilon,\epsilon')$ and nonsingular at $(0,0)$, where $\tilde\eta_\sigma=1/(1+R_\sigma)$ with $R_\sigma=\psi(q_\sigma-q_r)/\psi(q_\sigma-q_{r+1})$ and $\tilde\eta_G=1/(1+R_G)$ with $R_G=g(q_r)/g(q_{r+1})$. As in (A), $R$ is strictly increasing along $r+2,\dots,N,G,1,\dots,r-1$, so the chain is strict at $(0,0)$ and hence for small $\epsilon,\epsilon'>0$.

*Closed.* At a limit point the chain holds weakly. Suppose two cyclically consecutive values are equal:
- If $\tilde\eta_{\mathrm{succ}(r+1)}=1$: that node is harmonic and has positive conductance to $r$ (particle–particle, particle–$G$ and $G$–particle conductances are all positive), so its value is $<1$. Contradiction.
- $\tilde\eta_{\mathrm{pred}(r)}=0$ is excluded in the same way.
- Otherwise the rows at $i,i'$ give $\sum_\tau C_{i\tau}h_\tau=\sum_\tau C_{i'\tau}h_\tau=0$ with $h_\tau=v-\tilde\eta_\tau$, which is $\ge0$ from $\mathrm{succ}(i')$ to $r$ and $\le0$ from $r+1$ to $\mathrm{pred}(i)$. The two-row lemma gives $h=0$, so $\tilde\eta_r=\tilde\eta_{r+1}$. Contradiction.

Hence $\mathcal G$ is everything; take $t=1$. (For $N=2$ only $G$ is harmonic and the argument reduces to the first two bullets.) $\square$

---

## R4 — PROVED

**Regularization.** For $\varepsilon>0$ put $U_\varepsilon=U+\varepsilon V(\cdot-a)+\varepsilon V(\cdot-b)$ and $W_\varepsilon=W^\Omega+\varepsilon k(\cdot-a)+\varepsilon k(\cdot-b)$, so that $U_\varepsilon'=c-W_\varepsilon$ on $(a,b)$. Then:
- $U_\varepsilon$ is strictly convex and continuous on $[a,b]$, $C^\infty$ on $(a,b)$, with $U_\varepsilon'(a+)=-\infty$ and $U_\varepsilon'(b-)=+\infty$;
- $W_\varepsilon$ is strictly decreasing, with $W_\varepsilon'(s)=-\int\psi(s-x)\,d\lambda_\varepsilon$ for $\lambda_\varepsilon=\lambda+\varepsilon\delta_a+\varepsilon\delta_b$, an admissible exterior measure for R3.

Let $E^\varepsilon_{\mathcal P}$ be $E_{\mathcal P}$ with $U_\varepsilon$, and $A_t=\{q\in K_N:q_{r+1}-q_r=t\}$ for $0\le t<b-a$.

**Constrained minimizers.** $E^\varepsilon$ is strictly convex on the compact convex $A_t$, so it has a unique minimizer $q^\varepsilon(t)$. For $t\in(0,b-a)$, $q^\varepsilon(t)$ is strictly ordered and lies in $(a,b)^N$:
- A block of coinciding points avoiding $r,r+1$ is split as in R2(a).
- A block whose last point is $r$ (at $y$): if $y>a$, move its first point left. If $y=a$, move the pair $(r,r+1)$ right; this is legal because $r+1$ is simple by the previous step and $q_{r+1}=a+t<b$. Blocks containing $r+1$ are mirror cases.
- A particle at a wall is moved inward (the pair together if it is $r$ or $r+1$); the wall term $\varepsilon V$ has infinite slope there.

In every case the energy drops by $\asymp\epsilon'^{1-\beta}$ or faster against an $O(\epsilon')$ cost. The same holds for the unconstrained minimizers $q^{\varepsilon,\mathcal P}$ and $q^{\varepsilon,\mathcal P'}$.

**KKT and IFT.** On the dense, relatively open set of interior strictly ordered points of $A_t$, the conditions $F^\varepsilon_\sigma=c$ ($\sigma\ne r,r+1$) and $c_r(c-F^\varepsilon_r)+c_{r+1}(c-F^\varepsilon_{r+1})=0$ characterize $q^\varepsilon(t)$ by convexity. The Jacobian of this system in $(q_\sigma)_{\sigma\ne r,r+1},q_r$ (with $q_{r+1}=q_r+t$) is minus the R3 matrix, which is nonsingular. So $q^\varepsilon\in C^\infty(0,b-a)$. Differentiating, $\eta=dq^\varepsilon/dt$ satisfies $(L\eta)_\sigma=0$ for $\sigma\ne r,r+1$, $(L\eta)_r+(L\eta)_{r+1}=0$ (so $\sum C_{\sigma G}\eta_\sigma=0$) and $\eta_{r+1}-\eta_r=1$, with $\lambda_\varepsilon$ in place of $\lambda$. By **R3**, for consecutive $\sigma,\sigma+1\notin\{r,r+1\}$, $\frac d{dt}(q^\varepsilon_{\sigma+1}-q^\varepsilon_\sigma)=\eta_{\sigma+1}-\eta_\sigma<0$.

**Continuity at $0$.** $A_t$ is Hausdorff-continuous on $[0,b-a)$: to shrink the pair, lower $q_{r+1}$; to widen it, squeeze $[a,q_r]$ toward $a$ and $[q_{r+1},b]$ toward $b$ affinely. Hence $q^\varepsilon$ is continuous on $[0,b-a)$. Moreover $q^\varepsilon(0)$ is $q^{\varepsilon,\mathcal P'}$ (because $V(0)=0$ and the weights add), and $q^\varepsilon(t^{**})=q^{\varepsilon,\mathcal P}$ with $t^{**}\in(0,b-a)$. So every gap in question is at least as large in $q^{\varepsilon,\mathcal P'}$ as in $q^{\varepsilon,\mathcal P}$.

**$\varepsilon\to0$.** $E^\varepsilon\to E$ uniformly on $K_N$ (since $|\varepsilon V|\le\varepsilon(b-a)^{1-\beta}/(1-\beta)$) and the minimizers are unique, so the minimizers converge and the non-strict inequalities pass to the limit.

**Blocks.** Merge one adjacent pair at a time. At every step the two particles of a gap outside the block are outside the merged pair, and there are at least 4 particles. $\square$

(The same computation shows that the two gaps adjacent to the merged pair do not decrease either: $\eta_{r+2}<\eta_{r+1}$ and $\eta_r<\eta_{r-1}$.)

---

## R5 — PROVED (for $m>0$)

**(i) Existence and uniqueness.** $\mathcal E$ is weakly continuous on the weakly compact set of measures of mass $m$ on $[a,b]$, so a minimizer exists. In quantile form, $\mathfrak E$ is convex along linear interpolation of quantile functions (the sign of $R(u)-R(v)$ is that of $u-v$), and strictly convex by $U$. So the minimizer $\mu_{\rm eq}$ is unique.

**Euler–Lagrange.** Let $P=\int V(\cdot-z)\,d\mu_{\rm eq}+U$ (continuous on $[a,b]$). The variation $\mu\to(1-s)\mu+s\,m\delta_x$ gives $P\ge\ell:=\frac1m\int P\,d\mu_{\rm eq}$ on $[a,b]$. Hence $P=\ell$ $\mu_{\rm eq}$-a.e., and on $\operatorname{supp}\mu_{\rm eq}$ by continuity.

**(ii) No atoms.** Suppose $\mu_{\rm eq}$ has an atom $w$ at $y<b$ (the case $y=b$ is mirrored), and let $J=(u_0,u_0+w)$ be the corresponding interval of $u$. Define $Q_\delta=Q_{\rm eq}$ for $u\le u_0$ and $Q_\delta=\max\big(Q_{\rm eq},\min(y+\delta(u-u_0)/w,\ y+\delta)\big)$ for $u>u_0$. Then $Q_\delta$ is monotone, $|Q_\delta-Q_{\rm eq}|\le\delta$, and the two differ only on $J\cup K_\delta$ with $|K_\delta|=\mu_{\rm eq}((y,y+\delta))\to0$. The contributions to $\mathfrak E(Q_\delta)-\mathfrak E(Q_{\rm eq})$ are:
- pairs inside $J$: $-\kappa_1w^2\delta^{1-\beta}$ with $\kappa_1>0$;
- pairs involving $K_\delta$, or a partner with $|Q_{\rm eq}-y|<\eta$: $O(\delta^{1-\beta})\cdot\big(|K_\delta|+\mu_{\rm eq}(\{0<|z-y|<\eta\})\big)$;
- far partners: $O(\delta\,\eta^{-\beta})$;
- the $U$-term: $O(\delta)$.

Choosing $\eta\to0$ slowly makes the total $-\kappa_1w^2\delta^{1-\beta}+o(\delta^{1-\beta})<0$. Contradiction.

**(iii) The support is an interval.** If $x_1<x_2$ in the support bounded a gap, $P$ would be strictly convex on $[x_1,x_2]$ (every $V(\cdot-z)$ with $z\notin(x_1,x_2)$ is convex there, and $U$ is strictly convex), with $P(x_1)=P(x_2)=\ell$, contradicting $P\ge\ell$. So the support is $[\alpha,\alpha']$, and $\alpha<\alpha'$ by (ii).

**(iv) Smooth density.** On $[\alpha,\alpha']$, $\Pi:=|\cdot|^{1-\beta}*\mu_{\rm eq}=(1-\beta)(U-\ell)$, which is $C^\infty$ on $(\alpha,\alpha')$. Fix $O''\Subset O'\Subset(\alpha,\alpha')$ and $\chi\in C_c^\infty((\alpha,\alpha'))$ with $\chi=1$ on $O'$. Then $f=|\cdot|^{1-\beta}*(\chi\mu_{\rm eq})=\Pi-|\cdot|^{1-\beta}*((1-\chi)\mu_{\rm eq})$ is $C^\infty$ on $O''$, and $\hat f=C_\beta|\xi|^{-(2-\beta)}\widehat{\chi\mu_{\rm eq}}$. With $\theta\in C_c^\infty$ equal to $1$ near $0$:
$\chi\mu_{\rm eq}=C_\beta^{-1}\mathrm{Op}\big((1-\theta)|\xi|^{2-\beta}\big)f+\mathcal F^{-1}\big(\theta\,\widehat{\chi\mu_{\rm eq}}\big)$.
The first term is smooth on $O''$ by pseudolocality and the second is entire. So the density is $C^\infty$ on $(\alpha,\alpha')$.

**(v) Convergence.** Repeat the proof of R2(c) without atoms: $\mathfrak E(\bar Q)\le\mathfrak E(Q_{\rm eq})$ forces $\bar Q=Q_{\rm eq}$ a.e. Since $Q_{\rm eq}$ is continuous (by (ii),(iii)), monotone a.e. convergence upgrades to convergence everywhere, and uniform convergence on compact subsets of $(0,m)$; the whole sequence converges. $\square$

---

## R6 — PROVED

**(a)** Let $u_1=\nu((a,a'))>0$ and $u_2=\nu((a,b'])<m$. By R5, $Q_{\rm eq}$ is a continuous increasing bijection $(0,m)\to(\alpha,\alpha')$, so $\rho_{\rm eq}\le D<\infty$ on $Q_{\rm eq}([u_1,u_2])\Subset(\alpha,\alpha')$. Hence $Q_{\rm eq}(s')-Q_{\rm eq}(s)\ge(s'-s)/D$ on $[u_1,u_2]$, and $dQ_{\rm eq}$ has no atoms.

*Imposing finitely many atoms.* Let $\mathcal Q_K$ be the set of nondecreasing $R:(0,m)\to[a,b]$ that are constant on $J_1,\dots,J_K$. It is convex and closed under pointwise limits, and $\mathfrak E$ is strictly convex on it, so it has a unique minimizer $Q^{(K)}$. Let $\mathcal P^{(K)}_n$ have the cells $J_1,\dots,J_K$ and all other cells of length $\le1/n$, and let $\mathcal P^{\rm fine}_n$ split each $J_j$, $j\le K$, into cells of length $\le1/n$.

The proof of R2(c), with $\mathcal Q_K$ in place of the atom constraint, gives $Q^{(K)}_n\to Q^{(K)}$ at continuity points. By R5(v), $Q^{\rm fine}_n\to Q_{\rm eq}$ everywhere. $\mathcal P^{(K)}_n$ arises from $\mathcal P^{\rm fine}_n$ by merging $K$ blocks, so by **R4** (applied block by block) every gap between consecutive non-atom cells is at least as large in $q^{(K)}_n$ as in $q^{\rm fine}_n$. Summing over the consecutive cells between $s<s'$ in one component of $(0,m)\setminus\bigcup_{j\le K}\bar J_j$ and letting $n\to\infty$:
$$Q^{(K)}(s')-Q^{(K)}(s)\ge Q_{\rm eq}(s')-Q_{\rm eq}(s).$$
Summing over the finitely many components met by $[s,s']$ gives $Q^{(K)}(s')-Q^{(K)}(s)\ge dQ_{\rm eq}\big([s,s']\setminus\bigcup_{j\le K}J_j\big)$.

*$K\to\infty$.* Since $Q\in\mathcal Q_K$, $\mathfrak E(Q^{(K)})\le\mathfrak E(Q)$. Every Helly limit of $Q^{(K)}$ is constant on all $J_j$, so (R1′) forces it to equal $Q$ a.e. Hence $Q^{(K)}\to Q$ at continuity points, and
$$Q(s')-Q(s)\ge dQ_{\rm eq}([s,s']\cap Z)\ge|[s,s']\cap Z|/D\quad\text{for }[s,s']\subset[u_1,u_2],\qquad Z=(0,m)\setminus\textstyle\bigcup_jJ_j.$$

*Conclusion.* For $(x,x')\subset(a',b')$ put $s=F(x)$ and $s'=F(x'-)$. Then $[s,s']\subset[u_1,u_2]$, $Q(s'-)-Q(s+)\le x'-x$, and $\nu_{\rm na}((x,x'))=|(s,s')\cap Z|$. Letting the continuity points tend to $s$ and $s'$ gives $\nu_{\rm na}((x,x'))\le D(x'-x)$. Outer regularity gives $\nu_{\rm na}\le D\,m_1$ on $(a',b')$.

**(b)** Let $x$ be two-sided. Then $\nu$ is not a single atom. Choose $b'\in(x,x+\delta)$ with $\nu((b',x+\delta))>0$, and $b\in(x+\delta,x+2\delta)$ of finite upper density (Lebesgue–Besicovitch: $m_1$-a.e. point qualifies); choose $a'$ and $a$ in the same way on the left. Then (a) gives a bounded density near $x$.

The non-two-sided points that carry mass are endpoints of components of $\mathbb R\setminus\operatorname{supp}\nu$, a countable set, so they carry no $\nu_{\rm na}$-mass. By Lindelöf, $\nu_{\rm na}\ll m_1$, and the singular part of $\nu$ is purely atomic. $\square$

---

## R7 — PROVED

Read "(H1) on a neighbourhood of $x$" as $\iint_{I\times I}|k|\,d\nu\,d\nu<\infty$ for some open $I\ni x$.

($\Rightarrow$) The sum over pairs of distinct atoms is part of this integral.

($\Leftarrow$) Shrink $I$ into $(a',b')$ from R6, where $\nu_{\rm na}\le C\,m_1$. Then:
- $\iint|t-\tau|^{-\beta}\,d\nu_{\rm na}\,d\nu_{\rm na}\le C^2\iint_{I^2}|t-\tau|^{-\beta}<\infty$;
- the mixed atom–non-atomic part is $\le\sum_jw_j\,C\int_I|p_j-\tau|^{-\beta}d\tau\le C'\nu(I)$;
- distinct atom pairs are finite by hypothesis;
- the diagonal contributes nothing since $k(0)=0$. $\square$
