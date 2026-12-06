# Blind reconstruction 2 — target lp-boundary (LEVEL 2 for T2, T4; LEVEL 1 for F3a, F3b)

Author: Paata Ivanisvili. Role: blind reconstructor (second, independent). Date: 2026-12-06.

**Reading log before Phase 1 was saved.** `targets/ROLES.md`; `NOTE.md` §§1–5 only; the ANP source
`data/src/P142/main.tex` (§4, no-boundary energy decay, and §6); the GPZ v2 source (arXiv:2512.05424v2, extracted to /tmp):
all *statements* in §§1–6, the short proofs in GPZ §2 (Claims 2.1–2.6, Props 2.7, 2.9: convexity, monotonicity, comparison,
Perron) and the proof of GPZ Corollary 1.4 (in the introduction, $p<2$ rescaling). **Not read before Phase 1:** the GPZ proofs of
Claims 3.3–3.5, Lemmas 3.6–3.8, Propositions 3.1, 3.2, 3.9, Theorem 1.3, §3.6, §4, §5; `constructor_A.md`, `audit_hostile.md`,
`blind_reconstruction.md`, `AUDIT.md`, `code_A/`. Scratch code: `/tmp/br2/` (not part of the repository).

---------------------------------------------------------------------------------------------------------------------------------

# PHASE 1 — independent reconstruction

## 0. Conventions

$n=|I|$, $N=|V|$. For $v\in I$: $\deg v=d_I(v)+k_v$. $A=2|E_I|$, $D=\max(1,A/n)$, so $A\le nD$ and $1\le D\le\max(1,n-1)\le n$.
$L_v(f):=\sum_{w\sim v}U(f(v)-f(w))$, so $\partial_{f(v)}\mathcal E_p(f)=pL_v(f)$; $f$ is *superharmonic* if $L_v(f)\ge0$ for all
$v\in I$. $\alpha:=\frac{p-2}{p-1}\in[0,1)$; convention $0^0=1$ (used only at $p=2$, where $|\nabla f|^{p-2}\equiv1$).
$F_*^{-1}=n^{\beta_p}(D/n)^{\theta_p}=n^3D^{\theta_p}$ for $p\ge2$ (for $2\le p\le3$: $\frac{2p}{p-1}-\frac{3-p}{p-1}=3$; for $p\ge3$:
$\beta_p=3,\theta_p=0$). For $p\le3$: $2\alpha-1=\frac{p-3}{p-1}=-\theta_p$. Edges inside $B$ contribute a constant to
$\mathcal E_p$, cancel in $\Phi$, and contribute $0=0$ to both sides of every Dirichlet-form inequality below (all test functions
vanish on $B$); they are ignored. $C_U:=(p-1)2^{(p-3)^+}$, $c_U:=\frac{p-1}{8}6^{-(p-2)}$, $C_B:=\frac{p(p-1)}2 2^{(p-3)^+}$,
$c_B:=\frac{p(p-1)}{32}24^{-(p-2)}$.

## 1. Elementary facts [proved]

**F1 (local update).** For a profile $a$, $F_a(y)=\sum_{w\sim v}U(y-a(w))$ is continuous, strictly increasing, $\to\pm\infty$;
its unique zero is $m_v(a)$ (the unique minimiser of the strictly convex $y\mapsto\sum|y-a(w)|^p$, whose derivative is $pF_a$),
and $m_v(a)\in[\min_{w\sim v}a(w),\max_{w\sim v}a(w)]$. If $a\le b$ then $F_a\ge F_b$, hence $m_v(a)\le m_v(b)$. Since $U$ is odd
and $(p-1)$-homogeneous, $m_v(\lambda a+c)=\lambda m_v(a)+c$ for all $\lambda\ne0$, $c\in\mathbb R$.

**F2 (superharmonicity is preserved).** If $f$ is superharmonic and $f^\sharp$ is the update at $v$: $F_f(f(v))=L_v(f)\ge0=F_f(m_v)$,
so $f^\sharp(v)=m_v\le f(v)$; $L_v(f^\sharp)=0$; for $v'\ne v$ only a neighbour value decreased, so
$L_{v'}(f^\sharp)\ge L_{v'}(f)\ge0$. Hence the dynamics from a superharmonic profile stay superharmonic and are pointwise
nonincreasing in $t$.

**F3 (comparison; existence/uniqueness of $h$).** If $f$ is superharmonic, $h$ is $p$-harmonic and $f=h$ on $B$, then $f\ge h$:
otherwise $d:=\min(f-h)<0$ is attained on $Z\subseteq I$, $Z\ne V$; by connectedness pick $v\in Z$ with a neighbour outside $Z$;
for all $w\sim v$, $f(v)-f(w)\le h(v)-h(w)$, strictly for $w\notin Z$, so $L_v(f)<L_v(h)=0$, a contradiction. Existence of $h$: a
minimiser of the coercive convex $\mathcal E_p$ on $\{f|_B=\varphi\}$ exists and satisfies $L_v=0$; uniqueness: apply comparison
both ways. ($U$ odd $\Rightarrow$ the harmonic extension of $1-\varphi$ is $1-h$.)

**F4.** If $f\ge h$ (same boundary values) then $m_v(f)\ge m_v(h)=h(v)$ (F1; $F_h(h(v))=L_v(h)=0$). So for superharmonic $f$,
$\delta_v:=f(v)-m_v(f)$ satisfies $0\le\delta_v\le g(v):=f(v)-h(v)$.

**F5 (envelopes).** $f_0^+:=\mathbb 1_I+\varphi\mathbb 1_B$, $f_0^-:=\varphi\mathbb 1_B$, same update sequence. By F1 and induction
$f_t^-\le f_t\le f_t^+$. $f_0^+$ is superharmonic (at $v\in I$ its value $1$ dominates all neighbours), so by F2–F3 $f_t^+$ is
superharmonic, nonincreasing in $t$, $\ge h$, with values in $[0,1]$; symmetrically $1-f^-_t$ is the upper envelope for data
$1-\varphi$ (harmonic extension $1-h$). With $\tau^+:=\min\{t:f_t^+\le h+\epsilon\}$, $\tau^-:=\min\{t:f_t^-\ge h-\epsilon\}$,
monotonicity in $t$ gives $h-\epsilon\le f_t^-\le f_t\le f_t^+\le h+\epsilon$ for $t\ge\max(\tau^+,\tau^-)$, so
$\tau(\epsilon)\le\max(\tau^+,\tau^-)$.

**F6 (strong Markov for i.i.d. updates; coupon collector).** $\mathcal F_t=\sigma(v_1,\dots,v_t)$. For an a.s. finite stopping
time $\sigma$, $A\in\mathcal F_\sigma$ and $u_1,\dots,u_k\in I$:
$P(A\cap\{v_{\sigma+i}=u_i,i\le k\})=\sum_sP(A\cap\{\sigma=s\})n^{-k}=P(A)n^{-k}$, because $A\cap\{\sigma=s\}\in\mathcal F_s$ is
independent of $(v_{s+1},\dots)$. So $(v_{\sigma+i})_{i\ge1}$ is i.i.d. uniform and independent of $\mathcal F_\sigma$.
Consequence used below: if $\Psi\ge0$ and $\mathbb E[\Psi(f^\sharp)]\le\rho\Psi(f)$ for every $f$ in a class preserved by updates,
and $f_\sigma$ is in the class, then by induction over the stopping times $\sigma+t$,
$\mathbb E[\Psi(f_{\sigma+t})\mid\mathcal F_\sigma]\le\rho^t\Psi(f_\sigma)$. $T_{cc}:=\min\{t:\{v_1,\dots,v_t\}=I\}$ has
$\mathbb ET_{cc}=\sum_{j=0}^{n-1}\frac n{n-j}=nH_n$.

## 2. (H-U) and (H-Br) [proved]

Let $p\ge2$, $\delta=y-x$, $u(t)=x+t\delta$, $M=\max(|x|,|y|)$. Since $s\mapsto|s|^p$ is $C^2$ with second derivative
$p(p-1)|s|^{p-2}$:
$$U(y)-U(x)=(p-1)\delta\!\int_0^1\!|u|^{p-2}dt,\qquad \mathrm{Br}(y,x):=|y|^p-|x|^p-pU(x)\delta=p(p-1)\delta^2\!\int_0^1\!|u|^{p-2}(1-t)\,dt .$$
*Upper bounds.* $|u(t)|\le M\le|y|+|\delta|$ and $(a+b)^q\le2^{(q-1)^+}(a^q+b^q)$ give
$|U(y)-U(x)|\le C_U|\delta|(|y|^{p-2}+|\delta|^{p-2})$ and $\mathrm{Br}\le C_B\delta^2(|y|^{p-2}+|\delta|^{p-2})$.

*Measure fact.* If $u$ is affine on an interval $J$ of length $\ell$ and $M_J=\max_J|u|$, then
$|\{t\in J:|u(t)|\ge M_J/2\}|\ge\ell/4$. (The max is at an endpoint $t_0$; WLOG $u(t_0)=M_J>0$; then
$u(t)=M_J-|u'||t-t_0|$ on $J$ and $|u'|\ell\le2M_J$; $u\ge M_J/2$ on $\{|t-t_0|\le M_J/(2|u'|)\}$, of length
$\ge\min(\ell,\ell/4)$.)

*Lower bounds.* (U) On $[0,1]$: $\int_0^1|u|^{p-2}\ge\frac14(M/2)^{p-2}$, and $M\ge(|y|+|\delta|)/3$ (as $|\delta|\le2M$); with
$(a+b)^q\ge\frac12(a^q+b^q)$: $|U(y)-U(x)|\ge c_U|\delta|(|y|^{p-2}+|\delta|^{p-2})$. (Br) Keep $t\in[0,\frac12]$, where $1-t\ge\frac12$;
there $M'=\max(|x|,|x+\delta/2|)\ge\max(|\delta|/4,\ |y|-|\delta|)\ge(|y|+|\delta|)/12$ (split $|y|\le2|\delta|$ / $|y|>2|\delta|$),
and the set where $|u|\ge M'/2$ has measure $\ge\frac18$. So $\mathrm{Br}\ge p(p-1)\delta^2\cdot\frac12\cdot\frac18(M'/2)^{p-2}\ge
c_B\delta^2(|y|^{p-2}+|\delta|^{p-2})$.

**Which variable carries $|\cdot|^{p-2}$.** The forms as stated (weight $|y|^{p-2}$, $y$ = the point of evaluation, $x$ = the base
point of the linearisation / of the first-order condition) are correct. The variant with $|x|^{p-2}$ is equally correct, because
$|x|+|\delta|\le2(|y|+|\delta|)$ and $|y|+|\delta|\le2(|x|+|\delta|)$. What is *false* is dropping the $|\delta|^{p-2}$ term (e.g.
$y=0$: $\mathrm{Br}(0,x)=(p-1)|x|^p>0=\delta^2|y|^{p-2}$ for $p>2$). In every application below the weight must be the
*pre-update / current* quantity: for an update at $v$, $y=f(v)-f(w)$, $x=m_v-f(w)$, $\delta=\delta_v$; for $\Phi$, $y=\nabla_ef$,
$x=\nabla_eh$, $\delta=\nabla_eg$ — exactly the stated form. (Numerics, §11: both forms and all four explicit constants confirmed
on $2\cdot10^6$ random pairs per $p$; apparent violations were floating-point cancellation, re-evaluated at 60 digits.)

## 3. (H-Cheeger) [proved] (for an arbitrary vertex measure $m\ge0$ on $I$)

Let $w\ge0$ on $E$, $m:I\to[0,\infty)$, $\Phi_B=\min\{w(S,V\setminus S)/m(S):\varnothing\ne S\subseteq I,\ m(S)>0\}$. Claim: for
$x|_B=0$, $\sum_ew_e(\nabla_ex)^2\ge\frac{\Phi_B}{n}\sum_{i\in I}m(i)x_i^2$.

*Proof.* Replacing $x$ by $|x|$ does not increase the left side and keeps the right side. Order $I$ as $v_{(1)},\dots,v_{(n)}$ with
$x_{(1)}\ge\dots\ge x_{(n)}\ge x_{(n+1)}:=0$, $\delta_s:=x_{(s)}-x_{(s+1)}\ge0$, $S_s:=\{v_{(1)},\dots,v_{(s)}\}$. (a) An edge with
$x$-values $x_{(a)}\ge x_{(b)}$ ($b=n+1$ for a boundary endpoint) lies in $\partial S_s$ exactly for $a\le s<b$ and
$(x_{(a)}-x_{(b)})^2=(\sum_{s=a}^{b-1}\delta_s)^2\ge\sum_{s=a}^{b-1}\delta_s^2$; summing, $\sum_ew_e(\nabla_ex)^2\ge\sum_s\delta_s^2
w(\partial S_s)\ge\Phi_B\sum_s\delta_s^2m(S_s)$ (trivial when $m(S_s)=0$). (b) $x_{(r)}^2=(\sum_{s\ge r}\delta_s)^2\le
n\sum_{s\ge r}\delta_s^2$ (Cauchy–Schwarz, $\le n$ terms), so $\sum_rm(v_{(r)})x_{(r)}^2\le n\sum_s\delta_s^2\sum_{r\le s}m(v_{(r)})
=n\sum_s\delta_s^2m(S_s)$. Combine (a), (b). $\square$

(With $m(i)=\sum_{j\sim i}w_{ij}$ one has $\Phi_B\le1$, so this linear bound $\Phi_B/n$ beats the classical $\Phi_B^2/2$ whenever
$\Phi_B\le2/n$, which is the regime here.)

## 4. (H3) interior spectral gap with interior ranks [proved]

**Statement.** Totally order $V$; let $a_{ij}\ge0$ ($i<j$), $a_{ij}=0$ unless $ij\in E$, with
(c) $\mathrm{in}(i):=\sum_{j<i}a_{ji}\ge\mathrm{out}(i):=\sum_{j>i}a_{ij}$ for every $i\in I$, and
(d) $a_{ij}\le a_{ik}$ whenever $i<j<k$, $ij,ik\in E$.
Put $w_{ij}=a_{ij}^\alpha$, $m(i)=\sum_{j\sim i}w_{ij}$. Then for all $x$ with $x|_B=0$:
$\sum_{ij\in E}w_{ij}(x_i-x_j)^2\ge\lambda_I\sum_{ij\in E}w_{ij}(x_i^2+x_j^2)$ with
$$\lambda_I=\tfrac1{5n^2}\ (\alpha\ge\tfrac12),\qquad \lambda_I=\tfrac{D^{2\alpha-1}}{(1+2^{3\alpha})n^2}\ (0<\alpha<\tfrac12),\qquad
\lambda_I=\tfrac1{2n^2D}\ (\alpha=0;\ \text{(c),(d) not needed}).$$
In all cases $\lambda_I\ge\frac1{5n^2D^{\theta_p}}$ for $\alpha=\frac{p-2}{p-1}$ (note $1+2^{3\alpha}<1+2^{3/2}<5$).

*Proof.* $\sum_ew_e(x_i^2+x_j^2)=\sum_{i\in I}m(i)x_i^2$, so by §3 it suffices to show $\Phi_B\ge n\lambda_I$. Fix
$\varnothing\ne S\subseteq I$, $k=|S|\le n$, $m(S)>0$; $W_{\rm cut}=w(S,V\setminus S)$, $W_{\rm int}=\sum_{ij\in E,\,i,j\in S}w_{ij}$;
$m(S)=2W_{\rm int}+W_{\rm cut}$.

*$\alpha=0$.* $W_{\rm cut}=\#\partial S\ge1$ ($G$ connected, $B\subseteq V\setminus S\neq\varnothing$), $W_{\rm int}\le|E_I|\le nD/2$,
so $m(S)/W_{\rm cut}\le1+nD\le2nD$.

*Flow lemma ($\alpha>0$).* List $S=\{s_1<\dots<s_k\}$; for an internal edge $e=s_is_j$ ($i<j$) let $\ell_e=j-i\ge1$; let
$c:=\sum_{u\notin S,\,s\in S,\,u<s}a_{us}$ (flow entering $S$ from below). Then $\sum_{e\ \rm internal}\ell_ea_e\le(k-1)c$.
Indeed, for $2\le q\le k$ put $L=\{s_1,\dots,s_{q-1}\}$, $R=S\setminus L$, $F(X\to Y)=\sum_{x\in X,y\in Y,x<y}a_{xy}$. As $L$ is an initial
segment of $S$: $\sum_{i\in L}\mathrm{in}(i)=F(L\to L)+F(V\setminus S\to L)$ and $\sum_{i\in L}\mathrm{out}(i)=F(L\to L)+F(L\to R)+
F(L\to V\setminus S)$; (c) summed over $L\subseteq I$ gives $F(L\to R)\le F(V\setminus S\to L)\le c$. The edge $s_is_j$ is counted
in $F(L\to R)$ for exactly $\ell_e$ values of $q$; sum over $q$.

*Per-vertex bound.* For $i\in S$ let $j_1<\dots<j_d$ ($d=d_i$) be its neighbours in $S$ above it, $b_r=a_{ij_r}$, $\ell_r=\ell_{ij_r}$.
The $\ell_r$ are distinct positive integers, so $\ell_r\ge r$; by (d) $b_1\le\dots\le b_d$; Chebyshev's sum inequality gives
$X_i:=\sum_r\ell_rb_r\ge\sum_rrb_r\ge\frac{d+1}2\sum_rb_r$. Hölder: $\sum_rb_r^\alpha\le d^{1-\alpha}(\sum_rb_r)^\alpha\le
2^\alpha d^{1-2\alpha}X_i^\alpha$. Also $W_{\rm cut}\ge\sum_{\rm incoming}a^\alpha\ge c^\alpha$ (subadditivity of $t^\alpha$); if $c=0$
the flow lemma forces all internal $a_e=0$, so $W_{\rm int}=0$ and $m(S)=W_{\rm cut}$.

*$\alpha\ge\frac12$.* $d^{1-2\alpha}\le1$: $W_{\rm int}\le2^\alpha\sum_{i\in S}X_i^\alpha\le2^\alpha k^{1-\alpha}(\sum_iX_i)^\alpha\le
2^\alpha k^{1-\alpha}((k-1)c)^\alpha\le2kc^\alpha\le2kW_{\rm cut}$, so $m(S)\le(4k+1)W_{\rm cut}\le5nW_{\rm cut}$.

*$0<\alpha<\frac12$.* Three-factor Hölder (exponents $\frac1{1-2\alpha},\frac1\alpha,\frac1\alpha$):
$W_{\rm int}\le2^\alpha(\sum_id_i)^{1-2\alpha}(\sum_iX_i)^\alpha k^\alpha\le2^\alpha|E_I|^{1-2\alpha}k^{2\alpha}c^\alpha$; with
$|E_I|\le nD/2$, $k\le n$: $m(S)/W_{\rm cut}\le1+2^{1+\alpha}(nD/2)^{1-2\alpha}n^{2\alpha}=1+2^{3\alpha}nD^{1-2\alpha}\le
(1+2^{3\alpha})nD^{1-2\alpha}$.

Only edges inside $S\subseteq I$ were counted in $W_{\rm int}$, hence only $|E_I|$ and $n=|I|$ appear. $\square$

**Application.** For superharmonic $f$, order $V$ so that $f$ is nondecreasing and set $a_{ij}=(f(j)-f(i))^{p-1}$ ($i<j$, $ij\in E$).
Then (c) is $L_i(f)\ge0$, (d) holds because $f(j)\le f(k)$, $w_{ij}=|\nabla_{ij}f|^{p-2}$ and $m(i)=S_i(f):=\sum_{w\sim i}
|f(i)-f(w)|^{p-2}$. Hence for every $x$ with $x|_B=0$:
$$\textstyle\sum_{v\in I}S_v(f)x_v^2=\sum_e|\nabla_ef|^{p-2}(x_u^2+x_w^2)\le5n^2D^{\theta_p}\sum_e|\nabla_ef|^{p-2}(\nabla_ex)^2.\tag{4.1}$$

## 5. (H2) interior Poincaré [proved]

For $g|_B=0$, $v\in I$: a shortest path from $v$ to $B$ has all vertices but the last in $I$, so length $L\le n$, and
$|g(v)|\le\sum_{\rm path}|\nabla g|\le L^{(p-1)/p}\mathcal E_p(g)^{1/p}$: **$|g(v)|^p\le n^{p-1}\mathcal E_p(g)$**. Next,
$\sum_vk_v|g(v)|^p$ is exactly the boundary-edge part of $\mathcal E_p(g)$ and $\sum_vd_I(v)|g(v)|^p\le A\,n^{p-1}\mathcal E_p(g)$, so
**$\sum_{v\in I}\deg(v)|g(v)|^p\le(n^pD+1)\mathcal E_p(g)\le2n^pD\,\mathcal E_p(g)$** (uniform in the $k_v$).

## 6. (H1) warm-up [proved, with a better constant]

Convexity of $\mathcal E_p$ in $f|_I$: $\Phi(f)\le\sum_v\partial_v\mathcal E_p(f)(f-h)(v)=p\sum_{v\in I}L_v(f)(f-h)(v)$. Let
$t\ge T_{cc}$, $v\in I$, $s\le t$ the last update time of $v$. Then $L_v(f_s)=0$, $f_t(v)=f_s(v)$, boundary values are unchanged, so
$L_v(f_t)=\sum_{w\in I,w\sim v}[U(f_t(v)-f_t(w))-U(f_s(v)-f_s(w))]$. Each bracket is a difference of two numbers in $[-1,1]$, so for
any $f_0\in[0,1]^V$: $\Phi(f_t)\le p\sum_v2d_I(v)=4p|E_I|$. For a pointwise nonincreasing process (the envelope $f^+$) each bracket is
$U(a')-U(a)$ with $a\le a'\le a+1$, $a,a'\in[-1,1]$, hence in $[0,1]$ (cases $0\le a$; $a\le0\le a'$, where
$a'^{p-1}+|a|^{p-1}\le(a'-a)^{p-1}\le1$; $a'\le0$), and $0\le f-h\le1$: **$\Phi(f^+_t)\le2p|E_I|\le pnD$ for $t\ge T_{cc}$.** (Both
$\le6p|E_I|$ as in the hint; $E_I=\varnothing$ gives $f_t=h$ after warm-up, consistent.)

## 7. (H4) energy decay with interior parameters [proved]

**Claim.** $f$ superharmonic, $h$ harmonic, $f=h$ on $B$, $f^\sharp$ = update at a uniform $v\in I$. Then
$\mathbb E[\Phi(f^\sharp)]\le(1-c_4F_*(n,p,D))\Phi(f)$, $c_4=\min\{\frac{c_B^2}{20p^2C_U^2},\ c_B(2pC_U)^{-p/(p-1)}(c_B/2)^{1/(p-1)}\}$.

*Proof.* $g=f-h\ge0$ (F3), $g|_B=0$, $0\le\delta_v\le g(v)$ (F4), $S_v=\sum_{w\sim v}|f(v)-f(w)|^{p-2}$.
(i) *Decrease at $v$.* (H-Br) with $y=f(v)-f(w)$, $x=m_v-f(w)$, and $\sum_wU(m_v-f(w))=0$:
$\Delta_v:=\mathcal E_p(f)-\mathcal E_p(f^{(v)})\ge c_B(\delta_v^2S_v+\deg(v)\delta_v^p)$; so $\mathbb E\Delta=\frac1n\sum_{v\in I}\Delta_v$.
(ii) *Size of $\Phi$.* $\Phi=\sum_e\mathrm{Br}(\nabla_ef,\nabla_eh)$ because $\sum_eU(\nabla_eh)\nabla_eg=\sum_{u}g(u)L_u(h)=0$; hence
$c_B\sum_e(\nabla_eg)^2(|\nabla_ef|^{p-2}+|\nabla_eg|^{p-2})\le\Phi$, in particular $\mathcal E_p(g)\le\Phi/c_B$.
(iii) *Upper bound by the Laplacian.* $\Phi\le p\sum_vL_vg_v$ (§6) and, by (H-U) with $y=f(v)-f(w)$, $x=m_v-f(w)$:
$L_v=\sum_w[U(y)-U(x)]\le C_U(\delta_vS_v+\deg(v)\delta_v^{p-1})$. So $\Phi\le pC_U(T_1+T_2)$, $T_1=\sum\delta_vS_vg_v$,
$T_2=\sum\deg(v)\delta_v^{p-1}g_v$.
*Case $T_1\ge T_2$.* $\Phi\le2pC_U(\sum\delta^2S)^{1/2}(\sum S_vg_v^2)^{1/2}$ and by (4.1) and (ii)
$\sum S_vg_v^2\le5n^2D^{\theta_p}\Phi/c_B$; so $\mathbb E\Delta\ge\frac{c_B}n\sum\delta^2S\ge\frac{c_B^2}{20p^2C_U^2}n^{-3}D^{-\theta_p}\Phi$.
*Case $T_2>T_1$.* Hölder and §5: $\Phi\le2pC_U(\sum\deg\,\delta^p)^{\frac{p-1}p}(2n^pD\Phi/c_B)^{\frac1p}$, so
$\sum\deg\,\delta^p\ge(2pC_U)^{-\frac p{p-1}}(c_B/2)^{\frac1{p-1}}n^{-\frac p{p-1}}D^{-\frac1{p-1}}\Phi$ and
$\mathbb E\Delta\ge c\,n^{-\frac{2p-1}{p-1}}D^{-\frac1{p-1}}\Phi\ge cF_*\Phi$, because for $1\le D\le n$:
$n^{-\frac{2p-1}{p-1}}D^{-\frac1{p-1}}/(n^{-3}D^{-\theta_p})$ equals $(n/D)^{\frac{p-2}{p-1}}\ge1$ ($p\le3$) and
$n^{\frac{p-2}{p-1}}D^{-\frac1{p-1}}\ge n^{\frac{p-3}{p-1}}\ge1$ ($p\ge3$). Since $\mathbb E\Delta=\Phi(f)-\mathbb E\Phi(f^\sharp)$, done. $\square$

All inputs are interior: $n=|I|$ (averaging, Cheeger, rank counts), $|E_I|$ (via $D$), and the boundary degrees enter only through
$\deg(v)$ on *both* sides of case 2 (§5 absorbs $\sum k_vg_v^p$ into the boundary-edge energy).

## 8. (T2) [proved] — $\mathbb E\tau_p(\epsilon)\le nH_n+C_pF_*^{-1}\log(2n/\epsilon)$ (a fortiori with $2nH_n$)

By F5, $\tau\le\max(\tau^+,\tau^-)\le T_{cc}+(\tau^+-T_{cc})^++(\tau^--T_{cc})^+$; by symmetry ($1-f^-$) it suffices to bound
$\mathbb E(\tau^+-T_{cc})^+$. Put $a_2:=c_B\epsilon^pn^{1-p}$. If $\|f^+_s-h\|_\infty>\epsilon$ then by §7(ii) and §5,
$\Phi(f^+_s)\ge c_B\mathcal E_p(g)\ge c_B\|g\|_\infty^pn^{1-p}>a_2$; and $\tau^+>s$ iff $\|f_s^+-h\|_\infty>\epsilon$ (as $f^+_s\ge h$).
By F6 with the stopping times $T_{cc}+t$, H4 and §6:
$\mathbb E\Phi(f^+_{T_{cc}+t})\le(1-\rho)^t\,\mathbb E\Phi(f^+_{T_{cc}})\le(1-\rho)^t2p|E_I|$, $\rho:=c_4F_*\in(0,1]$. Markov's
inequality: $P(\tau^+>T_{cc}+t)\le\min(1,Ke^{-\rho t})$, $K:=2p|E_I|/a_2\le pn^pD/(c_B\epsilon^p)$. Hence
$\mathbb E(\tau^+-T_{cc})^+=\sum_{t\ge0}P(\tau^+>T_{cc}+t)\le\frac{\log^+K+1}\rho+2$ (take $t_0=\lceil\log^+K/\rho\rceil$ and use
$1/(1-e^{-\rho})\le1+1/\rho$). As $D\le n$, $\epsilon\le\frac12$: $\log^+K\le\log\frac p{c_B}+(p+1)\log n+p\log\frac1\epsilon\le
(\frac{\log(p/c_B)}{\log4}+p+1)\log\frac{2n}\epsilon$. So $\mathbb E\tau\le nH_n+C_pF_*^{-1}\log(2n/\epsilon)$, $C_p$ depending only on
$p$, uniformly in $|B|$ and the $k_v$. Finally $F_*^{-1}=n^3D^{\theta_p}\le n^{3+\theta_p}=n^{\beta_p}$ and $nH_n\le
n^3\log(2n/\epsilon)$, so $\mathbb E\tau\le C_p'n^{\beta_p}\log(2n/\epsilon)$. $\square$

## 9. (H5) and (T4) [proved]

**Hitting-time lemma (HT).** Let $X_t\ge0$ be adapted and nonincreasing, $\sigma$ an a.s. finite stopping time with
$X_\sigma\le x_0$, $a>0$, $r:[a,\infty)\to(0,\infty)$ nondecreasing, and suppose that on $\{t\ge\sigma,X_t>a\}$,
$\mathbb E[X_t-X_{t+1}\mid\mathcal F_t]\ge r(X_t)$. Let $T=\min\{t\ge\sigma:X_t\le a\}$. Then
$\mathbb E[T-\sigma]\le\int_a^{x_0}\frac{dx}{r(x)}+\frac a{r(a)}$.
*Proof.* $\psi=1/r$ on $[a,\infty)$, $\psi\equiv1/r(a)$ on $(-\infty,a)$ is nonincreasing; $\Psi(x)=\int_a^x\psi$ satisfies
$\Psi\ge-a/r(a)$ on $[0,\infty)$ and $\Psi(x)-\Psi(y)\ge(x-y)\psi(x)$ for $y\le x$. The drift hypothesis transfers to the stopping
times $\sigma+t$ (decompose over $\{\sigma+t=s\}\in\mathcal F_s$). So $Y_t=\Psi(X_{(\sigma+t)\wedge T})+((\sigma+t)\wedge T-\sigma)$ is a
supermartingale for $\mathcal F_{\sigma+t}$: on $\{\sigma+t<T\}$, $\mathbb E[Y_{t+1}-Y_t\mid\mathcal F_{\sigma+t}]\le
1-\psi(X_{\sigma+t})r(X_{\sigma+t})=0$. Optional stopping at the bounded times $t$:
$\mathbb E[(\sigma+t)\wedge T-\sigma]\le\Psi(x_0)+a/r(a)$; monotone convergence as $t\to\infty$. $\square$

**Nash-type drift (ND).** Let $G$ be superharmonic, $G|_B=0$, $0\le G\le1$, $\mathcal E:=\mathcal E_p(G)\le pnD$ ($h\equiv0$,
$\Phi=\mathcal E$). Then $\mathbb E[\mathcal E(G)-\mathcal E(G^\sharp)]\ge r(\mathcal E):=c_5\max\{F_*\mathcal E,\min(I_1(\mathcal E),
I_2(\mathcal E))\}$, $I_1(x)=\frac{x^{1+2/p}}{n(nD)^{2/p}}$, $I_2(x)=\frac{x^{p/(p-1)}}{n(nD)^{1/(p-1)}}$, $c_5>0$ depending only on $p$.
*Proof.* Keep §7(i),(iii). New input from $G\le1$: $\sum_v\deg(v)G_v^p\le A+\sum_vk_vG_v^p\le nD+\mathcal E\le(p+1)nD$.
Case $T_1\ge T_2$: besides (4.1), Hölder gives $\sum S_vG_v^2\le\mathcal E^{\frac{p-2}p}(\sum_e(G_u^2+G_w^2)^{p/2})^{\frac2p}\le
\mathcal E^{\frac{p-2}p}(2^{p/2-1}\sum\deg\,G^p)^{\frac2p}\le2(p+1)\mathcal E^{\frac{p-2}p}(nD)^{\frac2p}$, so
$\mathbb E\Delta\ge\frac{c_B}{8p^2(p+1)C_U^2}I_1(\mathcal E)$, and $\ge c_4F_*\mathcal E$ by §7. Case $T_2>T_1$: Hölder with
$\sum\deg\,G^p\le(p+1)nD$ gives $\mathbb E\Delta\ge c_B(2pC_U)^{-\frac p{p-1}}(p+1)^{-\frac1{p-1}}I_2(\mathcal E)$, and $\ge c_4F_*\mathcal E$.
Thus $\mathbb E\Delta\ge c_5\min\{\max(F_*\mathcal E,I_1),\max(F_*\mathcal E,I_2)\}=c_5\max\{F_*\mathcal E,\min(I_1,I_2)\}$;
$r$ is nondecreasing. $\square$

**(T4)** $\varphi\equiv c$. By F1 (affine covariance) $f^+_t=c+(1-c)G_t$ and $f^-_t=c-cG_t$, where $G_t$ is the process from
$\mathbb 1_I$ with zero data and the same updates. Hence $|f_t-c|\le\max(c,1-c)G_t\le G_t$ and
$\tau(\epsilon)\le\tau_G:=\min\{t:\|G_t\|_\infty\le\epsilon\}$ (one process, hence $nH_n$ and not $2nH_n$). Apply (HT) to
$X_t=\mathcal E_p(G_t)$ (nonincreasing), $\sigma=T_{cc}$, $x_0=pnD$ (§6), $a=\epsilon^pn^{1-p}$; for $t\ge T_{cc}$ the state satisfies
(ND) and $v_{t+1}$ is uniform and independent of $\mathcal F_t$, so the drift hypothesis holds. At $T$, $X_T\le a$ forces
$\|G_T\|_\infty\le\epsilon$ (§5), so $\tau_G\le T$. Since $1/\max(A',\min(B',C'))\le1/\max(A',B')+1/\max(A',C')$ and
$I_j(x)=F_*x(x/x_j^*)^{\gamma_j}$ with $\gamma_1=\frac2p$, $\gamma_2=\frac1{p-1}$, $x_1^*=(nF_*)^{p/2}nD$, $x_2^*=(nF_*)^{p-1}nD$:
$$\int_a^{x_0}\frac{dx}{r}\le\frac1{c_5F_*}\sum_{j=1,2}\Big[\log^+\frac{x_j^*}a+\frac1{\gamma_j}\Big],\qquad
\frac{x_1^*}a=D^{1-p\theta_p/2}\epsilon^{-p}\le D\epsilon^{-p},\quad \frac{x_2^*}a=n^{2-p}D^{1-\theta_p(p-1)}\epsilon^{-p}\le D\epsilon^{-p}.$$
With $a/r(a)\le1/(c_5F_*)$: $\mathbb E[T-T_{cc}]\le\frac1{c_5F_*}(2\log D+2p\log\frac1\epsilon+\frac{3p}2)$, and
$\mathbb E\tau\le nH_n+C_pF_*^{-1}(1+\log D+\log\frac1\epsilon)$ — no $\log n$. $\square$

## 10. (F3a), (F3b) from (T1) [proved]

**Lemma G.** For $v\in I$, $\mathcal G(v,v)=\deg(v)/C_v$, $C_v:=\min\{\mathcal E_2(\psi):\psi(v)=1,\psi|_B=0\}$. *Proof.*
$u(x)=P_x(\tau_v<\tau_B)$ has $u(v)=1$, $u|_B=0$, is harmonic on $I\setminus\{v\}$, hence is the (unique) minimiser:
$\mathcal E_2(u)=C_v$. Green: $\mathcal E_2(u)=\sum_xu(x)\Delta u(x)=\Delta u(v)=\sum_{y\sim v}(1-u(y))=\deg(v)P_v(\tau_B<\tau_v^+)$ (first
step; the killed walk is absorbed a.s.). Visits to $v$ before $\tau_B$ are geometric (strong Markov at return times), so
$\mathcal G(v,v)=1/P_v(\tau_B<\tau^+_v)=\deg(v)/C_v$. $\square$
Lower bounds for $C_v$: $C_v\ge k_v$ (the $k_v$ edges to $B$ each carry $(1-0)^2$); $C_v\ge1/\mathrm{dist}(v,B)$ (Cauchy–Schwarz on a
shortest path). Hence $\mathcal G(v,v)\le1+d_I(v)$ if $k_v\ge1$, $\le d_I(v)\mathrm{dist}(v,B)\le nd_I(v)$ if $k_v=0$, and always
$\mathcal G(v,v)\le\deg(v)\mathrm{dist}(v,B)$.

**(F3a)** $\mathrm{Tr}\,\mathcal G\le\sum_{v\in I}(1+nd_I(v))=n(1+A)\le n+n^2D\le2n^2D$; with (T1),
$\mathbb E\tau_2(\epsilon)\le4n^3D\lceil\log_2(1/\epsilon)\rceil$. Sharp up to a constant: path with $B$ at one end has
$\mathrm{Tr}\,\mathcal G=n^2$ (numerics).
**(F3b)** $\mathrm{Tr}\,\mathcal G\le\sum_{v\in I}\deg(v)\mathrm{dist}(v,B)\le2|E|\mathrm{Diam}(G)$ (dist to $B$ is the same with or without
edges inside $B$, and $\le$ either diameter); with (T1), $\mathbb E\tau_2(\epsilon)\le4|I||E|\mathrm{Diam}(G)\lceil\log_2(1/\epsilon)\rceil$.

**Comparison with the GPZ source (checked in the TeX).**
- *Theorem 1.3(b) at $p=2$* reads $\mathbb E\tau_2\le C\,N^3D_G\log(N/\epsilon)$ ($N=|V|$, $D_G=2|E|/N$; $F_*^{-1}=N^3D$ at $p=2$).
  Since $n^3D=n^2\max(n,A)\le N^2\cdot ND_G$ ($D_G\ge1$ for connected $G$, $N\ge2$), F3a gives $\mathbb E\tau_2(\epsilon)\le
  4N^3D_G\lceil\log_2\frac1\epsilon\rceil$: **the $\log N$ factor is removed at $p=2$**, which answers, at $p=2$ and affirmatively,
  the point left open in GPZ Remark 5.6 ("This example does not settle whether the logarithmic factor in the coarser worst-case
  bound of Theorem 1.3(b) can be removed", TeX line 2533). It is a remark, not a numbered question; it does not touch $p>2$.
- *Sharpness in $(n,D)$ at fixed $\epsilon$.* GPZ Theorem 1.3 lower bound / Theorem 4.2 (ANP's no-boundary examples with one pinned
  vertex): for $N\ge C$, $2\le D\le N$ there is an instance with $|V|\le N$, $D_G\le D$, $\tau_2(\frac12)\ge cN^3D$ for every update
  sequence. There $n=|V|-1$ and $D_I\le\max(1,2D_G)\le2D$, so $\tau_2(\frac12)\ge\frac c2n^3D_I$, matching F3a's $4n^3D_I$; and F3a
  itself forces $n\asymp N$, $D_I\asymp D$ on these instances, so every order of magnitude of $(n,D)$ is realised. Sharp in
  $(n,D)$ at fixed $\epsilon$, up to constants. (Neither paper has a lower bound growing with $\log\frac1\epsilon$ for $p\ge2$.)
- *Question 6.2 display* (TeX line 2572): $\mathbb E\tau_2\le8|I||E|\mathrm{Diam}(G)\log(n/\epsilon)$, $n=|V|$. F3b improves it to
  $4|I||E|\mathrm{Diam}(G)\lceil\log_2\frac1\epsilon\rceil$ (no $\log|V|$). Question 6.2 itself asks about $p>2$; F3b does not
  answer it.

## 11. Numerical sanity checks (evidence only; scripts in /tmp/br2)

- (H-U), (H-Br) with the explicit $c_U,C_U,c_B,C_B$ above, $p\in\{2,2.2,2.5,3,4,6,10\}$, $2\cdot10^6$ pairs each: all within bounds
  (both weight forms).
- 480 random instances ($n\le10$; random/path/cycle/complete/lollipop interiors; heavy boundaries; 0/1 data), superharmonic states
  from the dynamics and from "harmonic off $Z$, pinned to 1 on $Z$": min over states of $\lambda/\lambda_I\ge2.3$,
  $\Phi_B/(n\lambda_I)\ge1.33$, $\lambda/(\Phi_B/n)\ge1.65$, $\mathbb E\Delta/(F_*\Phi)\ge1.7$; (H1) $\Phi\le2p|E_I|$ and both parts
  of (H2) never violated.
- Interior path $n=6$ with $K\in\{1,\dots,5000\}$ boundary vertices on two interior vertices: $\mathbb E\Delta/(F_*\Phi)$ and
  $\lambda/\lambda_I$ stay $\ge4$ (no degradation with boundary degree).
- (ND): $\mathbb E\Delta/\max(F_*\mathcal E,\min(I_1,I_2))\ge1.79$ on 120 zero-data instances after warm-up.
- Green traces, 3000 instances ($n\le24$): $\mathcal G(v,v)\le\min(1+nd_I(v),\deg(v)\mathrm{dist}(v,B))$, $\mathrm{Tr}\,\mathcal G\le
  n(1+A)$, $\le2n^2D$ (max ratio 0.5), $\le2|E|\mathrm{Diam}$ (max ratio 0.63).

## 12. Phase-1 tags

(H-U) [proved]; (H-Br) [proved] (stated form correct; $|x|$-form also correct; the $|\delta|^{p-2}$ term is indispensable);
(H-Cheeger) [proved] (any $m\ge0$); (H1) [proved] ($2p|E_I|$ for the envelope, $4p|E_I|$ in general); (H2) [proved];
(H3) [proved] with the stated $\lambda_I$ ($\frac1{5n^2}$ for $\alpha\ge\frac12$; $\frac{D^{2\alpha-1}}{(1+2^{3\alpha})n^2}$ for
$0<\alpha<\frac12$; $\frac1{2n^2D}$ at $\alpha=0$); (H4) [proved]; (H5) [proved]; **(T2) [proved]** (even with $nH_n$);
**(T4) [proved]**; **(F3a) [proved]** + GPZ comparison as above; **(F3b) [proved]**.

*End of Phase 1 (saved before any blinded file was opened).*

---------------------------------------------------------------------------------------------------------------------------------

# PHASE 2 — comparison (written after Phase 1 was saved)

**Reading log (Phase 2).** `constructor_A.md` §0 (claims table, "New relative to GPZ"), §1 (conventions, cited (U), (Br)), §3
(Lemmas 3.1–3.3, Prop. 3.4, Theorem 2), §5 (Lemmas 5.1–5.2, Theorem 4). GPZ v2 source: proofs of Claims 3.3–3.5, Lemma 3.6,
Lemma 3.8, Prop. 3.9, Prop. 3.2, Theorem 1.3(a),(b); statement of Theorem 1.3 with its lower bounds; Remark 5.6; Question 6.2.
F3a/F3b are not in `constructor_A.md`; to locate them I read `NOTE.md` §§6–7, `AUDIT.md`, and `audit_hostile.md` §0 (edit F3), §1,
§§2.4–2.5, §3.1. Not opened: `blind_reconstruction.md`, `code_A/`, the remaining sections of `constructor_A.md` and `audit_hostile.md`.

## P1. Inputs

- **(U), (Br).** `constructor_A.md` §1 states them verbatim as GPZ Claims 3.4, 3.5: weight $|y|^{p-2}$, $x$ = base point of the
  linearisation. GPZ prove them by homogeneity ($U(ab)=U(a)U(b)$; normalise $x=1$) and compactness of a continuous positive ratio
  with positive limits as $y\to1$ and $|y|\to\infty$: valid, constants not explicit. Phase 1 §2 has explicit constants and shows the
  $|x|$-form is equivalent. In every application (constructor §3 (i)–(iii) and §5; GPZ Prop. 3.2) $y$ is the pre-update/current
  quantity ($y=f(v)-f(w)$, $x=m_v(f)-f(w)$; resp. $y=\nabla f$, $x=\nabla h$), as Phase 1 requires. **H-Br: the stated form is
  correct; no fix.** The only false variant is the one without the $|y-x|^{p-2}$ term.
- **(H-Cheeger)** = GPZ Prop. 3.9, same proof (order the interior values, level sets, telescoping, Cauchy–Schwarz over $\le|I|$
  terms). GPZ order only $I$ (the boundary value $0$ plays the role of $v_0$), so the factor is $\Phi_B/|I|$.
- **(H3)** vs constructor Lemma 3.3 vs GPZ Lemma 3.8. GPZ: the weighted sum $\sum_{i\in S}\frac{N+1-i}N(\mathrm{in}-\mathrm{out})\ge0$
  with labels in $V$ gives $\sum_{\partial S}a\ge\frac1N\sum_{E_S}(j-i)a$; then Hölder against $F=\sum_{E_S}(j-i)^{-s}$, and for
  $\alpha\ge\frac12$ Chebyshev via (d). The constructor does the same with interior ranks $\rho$ and $\phi=\frac{n+1-\rho}n$. The
  replacement is legitimate: $\phi$ is evaluated only on $S\subseteq I$; an edge of $\partial S$ (to $I\setminus S$ or to $B$) gets
  coefficient $\pm\phi\in[-1,1]$; an internal edge gets $-(\rho\text{-gap})/n$; at most $n$ edges of $E_S\subseteq E_I$ share a gap;
  $|E_I|\le nD/2$ replaces $|E|$. Phase 1 reaches the same kind of bound by a different route (ranks inside $S$ and level cuts,
  $\sum\ell_ea_e\le(k-1)c$) and uses (d) also for $0<\alpha<\frac12$. That gives the $\alpha$-uniform constant $1+2^{3\alpha}<5$,
  whereas the constructor's $C_\alpha$ (no (d)) tends to $\infty$ as $p\uparrow3$. Both give $\lambda_I=\frac1{5n^2}$ for
  $\alpha\ge\frac12$ and $\frac1{2n^2D}$ at $\alpha=0$. Both are valid for fixed $p$.
- **(H1)** vs constructor Lemma 3.1. The constructor bounds the interior Bregman part by $2p$ per edge and the boundary part by
  $2p\,d_I(v)$ (first-order condition at the last update), giving $6p|E_I|$. Phase 1 uses one convexity inequality,
  $\Phi\le p\sum_vL_v(f)(f-h)(v)$, with the same first-order condition, giving $4p|E_I|$, or $2p|E_I|$ for the envelope. Both are
  valid; only the constant differs.
- **(H2)** = constructor Lemma 3.2. It is identical, including the absorption of $\sum k_vg^p$ into the boundary-edge energy, and is
  the interior form of GPZ Lemma 3.6 ($\|g\|_p^p\le N^pD_G\mathcal E_p(g)$).

## P2. (H4) and (T2)

- **(H4)** vs constructor Prop. 3.4 vs GPZ Prop. 3.2: the same scheme in all three.
  - The decrease at $v$ comes from (Br) and the first-order condition.
  - $\Phi\asymp Y_1+Y_2$ by (Br), and $\Phi$ is bounded above by $X_1+X_2$ via (U).
  - Case 1 uses Cauchy–Schwarz and the spectral gap ((c) is superharmonicity, (d) is the monotone ordering). Case 2 uses Hölder and
    Poincaré.
  - Finally, $n^{-\frac{2p-1}{p-1}}D^{-\frac1{p-1}}\ge F_*$.

  The one difference: GPZ and the constructor reach $\Phi\lesssim X_1+X_2$ through
  $\sum_e\nabla_eg\,(U(\nabla_ef)-U(\nabla_eh))\ge c(Y_1+Y_2)$ and $\Phi\le C(Y_1+Y_2)$. Phase 1 uses $\Phi\le p\sum_vg_vL_v(f)$,
  which is the same sum because $L_v(h)=0$. GPZ's proof of Thm 1.3(b) uses $|V|$ in four places, and the constructor, the auditor and
  Phase 1 identify the same four: the average over updates ($1/|I|$, which GPZ bound by $1/N$), path lengths in Poincaré, ranks in
  the gap, and the initial energy $\mathcal E_p(f_0)\le|E|$. The first three are routine replacements; the fourth is replaced by the
  warm-up (H1). No discrepancy.
- **(T2)** vs constructor Theorem 2: the same structure (warm-up until the coupon-collector time, contraction via (SM), Markov's
  inequality with the Poincaré threshold, tail sum). The constructor uses $\tau\le\tau^++\tau^-$ with separate bounds ($2nH_n$,
  $A_0=3pn^{p+1}/(c\epsilon^p)$). Phase 1 uses a common $T_{cc}$ and $\tau\le\max(\tau^+,\tau^-)$, giving $nH_n$; the stated $2nH_n$
  holds a fortiori. GPZ's proof of Thm 1.3(b) uses the same tail argument, with $\mathbb EM_0\le N^2$ in place of the warm-up. ✓

## P3. (T4)

Constructor Lemma 5.1 is a drift bound with $A$ in place of $nD$ ($A_1=(3p+2)^{p/2}A$, $A_2=(1+3p)A$, $\kappa=(2n^pD)^{-1/(p-1)}$).
Lemma 5.2 uses a concave $\Psi$ with left derivative $\ge1/r$ and $\Psi\ge-a/r(a)$. These correspond to Phase 1 (ND) and (HT). Both
reduce to the zero-data process started from $\mathbb 1_I$ (one process, hence $nH_n$), use the same linear and power-law regimes,
and estimate the crossover the same way: the powers of $n$ cancel and the ratios are $\le C_pD\epsilon^{-p}$. Since $A\le nD$, the
constructor's constants are, if anything, slightly better. No discrepancy. GPZ have no constant-data result for $p\ge2$ (their
Cor. 1.4 is for $p<2$).

## P4. (F3a), (F3b)

F3a/F3b come from the hostile audit (edit F3); they are not in `constructor_A.md`. The auditor's derivation
($\mathcal G(v,v)\le1+d_I(v)$ if $k_v\ge1$, $\le nd_I(v)$ if $k_v=0$; $R_{\rm eff}(v\leftrightarrow B)\le\mathrm{dist}(v,B)$) is the same
as Phase 1 §10. I re-checked the comparisons in the GPZ source:
- Thm 1.3(b) at $p=2$ is $C\,N^3D_G\log(N/\epsilon)$. Since $n^3D\le N^3D_G$, F3a gives $4N^3D_G\lceil\log_2\frac1\epsilon\rceil$:
  **the log is removed at $p=2$.**
- Remark 5.6 sits in GPZ's $p=2$ section and says the star example "does not settle whether the logarithmic factor in the coarser
  worst-case bound of Theorem 1.3(b) can be removed." F3a settles this at $p=2$, affirmatively, for every graph and every
  $\epsilon\in(0,\frac12]$. On wording: it is a remark, not a numbered question; nothing follows for $p>2$; and the remark's last
  sentence (the optimal graph-dependent time) remains open.
- Sharpness: Thm 1.3's lower bound gives instances with $|V|\le N$, $D_G\le D$ and $\tau_2(\frac12)\ge cN^3D$ for every update
  sequence, with one pinned vertex (Thm 4.2). There $\tau_2(\frac12)\ge\frac c2n^3D_I$, so F3a is sharp in $(n,D)$ at fixed
  $\epsilon$. ✓
- Question 6.2 displays $8|I||E|\mathrm{Diam}(G)\log(N/\epsilon)$. F3b gives $4|I||E|\mathrm{Diam}(G)\lceil\log_2\frac1\epsilon\rceil$,
  with no $\log N$. The question itself ($p>2$) is untouched. ✓

**Discrepancy in constructor §0 item 1 (bears on F3a).** It calls "$Cn^4\log(n/\epsilon)$" "their Thm 1.3(b) at $p=2$" and says T1
removes the log of Remark 5.6. In fact Thm 1.3(b) at $p=2$ is $C|V|^3D_G\log(|V|/\epsilon)$; the $|V|^4$ form is Thm 1.2(b). T1's
$2n^4$ removes the log only from Thm 1.2(b). Removing it from Thm 1.3(b), which is what Remark 5.6 is about, needs F3a. **Fix:**
correct the label and add F3a (one line) to §0 item 1, as the auditor proposed. I did not check the auditor's further remark that
GPZ's Thm 1.3(a) argument, extended to $p=2$, is also log-free with an $|\partial E|$-dependent constant; it does not bear on validity.

## P5. Summary of discrepancies

None affects validity. Constants: the warm-up bound $6p|E_I|$ can be improved to $4p|E_I|$ ($2p|E_I|$ for the envelope); T2's
$2nH_n$ can be $nH_n$; Lemma 3.3's $C_\alpha$ for $\alpha<\frac12$ can be made uniform in $\alpha$ via (d); (U) and (Br) can be given
explicit constants (Phase 1 §2). Wording: constructor §0 item 1 (P4).

## P6. Verdicts

- **T2 (level 2): VALID.**
- **T4 (level 2): VALID.**
- **F3a (level 1): VALID**, including the GPZ comparison: it removes the $\log N$ from Thm 1.3(b) at $p=2$, which settles at $p=2$
  the point left open in Remark 5.6, and it is sharp in $(n,D)$ at fixed $\epsilon$.
- **F3b (level 1): VALID.** It is the log-free form, with constant 4 instead of 8, of the display in Question 6.2; the question
  itself ($p>2$) remains open.

*End of Phase 2.*
