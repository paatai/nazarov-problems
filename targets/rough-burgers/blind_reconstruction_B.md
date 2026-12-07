# Blind reconstruction B (level 1) — target rough-burgers (N170)

**Status: COMPLETE — proofs §§1–5, numerical sanity checks §6, summary §7. Verdicts: B1 VALID; B2(a) VALID; B2(b) VALID (wording
remark); B2(c) VALID for the norm (parenthetical overstated: $\theta=1$ also works); B3 VALID; B4 VALID for $\mathcal W^b_p(T)$, the
$\mathcal W^\infty(T)$ clause INCONCLUSIVE as stated (needs $C([0,T];L^1)$).**

Sources used: `targets/ROLES.md`, `targets/rough-burgers/blind_statements_B.md`, `NOTE.md` §§1–5 only (lines 1–89),
KNS source (`data/src/P046/main.tex` §5), companion paper `paper/burgers-continuity/main.tex` (Lemmas 2.2, 2.6, 3.5, 4.1, 4.4,
Prop. 4.2). Not opened: `constructor_A.md`, `NOTE.md` §§6–7, any audit file, `blind_statements_A.md`, `code_A/`, any other
agent's work on this target. Level: 1 (statements only).

| Claim | Verdict |
|---|---|
| B1 | VALID (complete proof §2; uniqueness even holds for $\theta=1$, Remark 2.2) |
| B2(a) | VALID (§3.1) |
| B2(b) | VALID, with a wording remark (§3.2) |
| B2(c) | VALID for the norm statement ($\|\mathcal K\|=1$ exactly, not attained). The parenthetical is overstated: $\theta=1$ is reachable with this operator (§3.3) |
| B3 | VALID (complete proof §4: Oleinik-type duality with a mollified one-sided-Lipschitz adjoint) |
| B4 | VALID for $\mathcal W^b_p(T)$, all $p\in(1,\infty)$. The clause "(and in $\mathcal W^\infty(T)$)" is INCONCLUSIVE as stated: it needs $v\in C([0,T];L^1)$, which is not part of $\mathcal W^\infty(T)$ (§5) |

---

## 0. Conventions

- $e_k(x)=e^{2\pi ikx}$, $\hat f(k)=\int_{\mathbb T}f\,\overline{e_k}$, $\lambda_k=2\pi|k|$, $\kappa_k=2\pi k$ (so $|\kappa_k|=\lambda_k$);
  $\Lambda e_k=\lambda_ke_k$, $\partial_xe_k=i\kappa_ke_k$. $\|\cdot\|_q$ = norm of $L^q(\mathbb T)$; $|\mathbb T|=1$.
- *Distributional solution on $[t_0,T_1)$ with datum $f\in L^1$*: Definition D with $[0,T)$ replaced by $[t_0,T_1)$, i.e.
  $u\in L^2_{loc}(\mathbb T\times[t_0,T_1))$ and
  $\int_{t_0}^{T_1}\!\int(u\varphi_t+\frac12u^2\varphi_x-u\Lambda\varphi)+\int f\varphi(\cdot,t_0)=0$ for all $\varphi\in C_c^\infty(\mathbb T\times[t_0,T_1))$.
- For measurable $u$ on $\mathbb T\times I$, $\hat u(k,t)$ is defined for a.e. $t\in I$ (Fubini).
- For $u\in C([0,T];L^1)$, $u(t)$ denotes the continuous representative; the measurable function $u(x,t)$ equals $u(t)(x)$ for a.e. $t$
  and a.e. $x$.
- $\mathcal O_\kappa$ ($\kappa\ge0$): the set of $f\in L^1(\mathbb T)$ such that for every $h>0$, $f(x+h)-f(x)\le\kappa h$ for a.e. $x$.
- "C2.2" etc. = companion paper numbering: C2.2 `lem:kernel` (kernel formula, $\Lambda f(x_0)\ge0$ at a maximum, for $f\in C^2$),
  C2.6 `lem:smooth` ($U_\psi\in C([0,\infty);H^1)$, smooth on $[t_1,t_2]\subset(0,\infty)$), C3.5 `lem:oleinik`, C4.1 `lem:limit`,
  C4.2 `prop:S`, C4.4 `lem:rough`. (S1)–(S5) = the facts listed in `blind_statements_B.md`.

## 1. Preliminary lemmas

**Lemma P1 (scalar ODE lemma).** Let $t_0<T_1<\infty$, $\lambda\ge0$, $\kappa\in\mathbb R$, $g,F\in L^1(t_0,T_1)$ complex valued,
$g_0\in\mathbb C$, and assume
$$\int_{t_0}^{T_1}\big[\chi'g-\chi(\lambda g+i\kappa F)\big]\,dt+\chi(t_0)\,g_0=0\qquad\text{for all real }\chi\in C_c^\infty([t_0,T_1)).$$
Then $g=G$ a.e., where $G(t):=e^{-\lambda(t-t_0)}g_0-i\kappa\int_{t_0}^te^{-\lambda(t-s)}F(s)\,ds$ is absolutely continuous (AC) on
$[t_0,T_1]$, $G(t_0)=g_0$ and $G'=-\lambda G-i\kappa F$ a.e.

*Proof.* $G=e^{-\lambda t}\cdot\big(e^{\lambda t_0}g_0-i\kappa\int_{t_0}^te^{\lambda s}F\big)$ is a product of AC functions, with the stated
derivative. For $\chi\in C_c^\infty([t_0,T_1))$, integration by parts (AC times $C^1$) gives
$\int\chi'G=-\chi(t_0)g_0-\int\chi G'=-\chi(t_0)g_0+\int\chi(\lambda G+i\kappa F)$. Hence $h:=g-G\in L^1$ satisfies
$\int(\chi'-\lambda\chi)h=0$ for all $\chi$. Taking $\chi=e^{\lambda t}\eta$, $\eta\in C_c^\infty((t_0,T_1))$, gives
$\int\eta'\,e^{\lambda t}h=0$, so $e^{\lambda t}h=C_0$ a.e. (du Bois-Reymond). Taking $\chi$ with $\chi(t_0)=1$:
$0=C_0\int(\chi'-\lambda\chi)e^{-\lambda t}dt=C_0\int(\chi e^{-\lambda t})'dt=-C_0e^{-\lambda t_0}$, so $C_0=0$. ∎

**Lemma P2 (mode-wise Duhamel identity for a difference).** Let $0\le t_0<T_1<\infty$ and let $u,v\in L^2(\mathbb T\times(t_0,T_1))$ be
distributional solutions of (B) on $[t_0,T_1)$ with data $u_{t_0},v_{t_0}\in L^1$. Put $w=u-v$, $a=\frac12(u+v)$, $w_0=u_{t_0}-v_{t_0}$,
$F_k(t)=\widehat{aw}(k,t)$. Then $F_k\in L^1(t_0,T_1)$, and for every $k\in\mathbb Z$ the function $\hat w(k,\cdot)$ coincides a.e. with an AC
function $g_k$ on $[t_0,T_1]$ such that $g_k(t_0)=\hat w_0(k)$ and $g_k'=-\lambda_kg_k-i\kappa_kF_k$ a.e.

*Proof.* Only the test functions $\chi(t)\cos2\pi kx$, $\chi(t)\sin2\pi kx$ with real $\chi\in C_c^\infty([t_0,T_1))$ are used; they lie in
$C_c^\infty(\mathbb T\times[t_0,T_1))$. The identity of Definition D is real-linear in $\varphi$, so it holds for
$\varphi=\chi\,\overline{e_k}=\chi(\cos2\pi kx-i\sin2\pi kx)$, for which $\varphi_x=-i\kappa_k\varphi$, $\Lambda\varphi=\lambda_k\varphi$.
Subtracting the identities for $u$ and $v$ and using $\frac12u^2-\frac12v^2=aw$:
$$\int_{t_0}^{T_1}\big[\chi'(t)\hat w(k,t)-i\kappa_k\chi(t)F_k(t)-\lambda_k\chi(t)\hat w(k,t)\big]dt+\chi(t_0)\hat w_0(k)=0 .$$
Here $|\hat w(k,t)|\le\|w(t)\|_1$ and $|F_k(t)|\le\|a(t)w(t)\|_1$ are in $L^1(t_0,T_1)$ because $u,v\in L^2$. Apply P1. ∎

P2 uses no time continuity of $u,v$ and no test function outside Definition D.

**Lemma P3 (Definition D extends to $C^{1,2}$ test functions).** Let $u$ be a distributional solution on $[t_0,T_1)$ with datum
$f\in L^1$. Let $\mathcal T(t_0,T_1)$ be the set of $\varphi:\mathbb T\times[t_0,T_1)\to\mathbb R$ such that $\varphi,\varphi_t,\varphi_x,\varphi_{xx}$
exist and are continuous on $\mathbb T\times[t_0,T_1)$ ($\varphi_t$ one-sided at $t_0$), and $\varphi=0$ for $t\ge T'$, for some $T'<T_1$.
For $\varphi\in\mathcal T$, $\Lambda\varphi(\cdot,t)$ is given by the absolutely convergent kernel formula of C2.2, is bounded and continuous
on $\mathbb T\times[t_0,T_1)$, and the identity of Definition D holds for $\varphi$.

*Proof.* The proof of C2.2 gives $\|\Lambda g\|_\infty\le(\|g''\|_\infty+4\|g\|_\infty)/\pi$ for $g\in C^2(\mathbb T)$; applied to
$g=\varphi(\cdot,t)-\varphi(\cdot,s)$, with the uniform continuity of $\varphi,\varphi_{xx}$, this gives continuity of $\Lambda\varphi$. Let
$t_0=0$ (translate). Put $\tilde\varphi=\varphi$ for $t\ge0$ and $\tilde\varphi(x,t)=2\varphi(x,0)-\varphi(x,-t)$ for $-T_1<t<0$; then
$\tilde\varphi,\tilde\varphi_t,\tilde\varphi_x,\tilde\varphi_{xx}$ are continuous on $\mathbb T\times(-T_1,T_1)$ (both one-sided $t$-derivatives
at $t=0$ equal $\varphi_t(x,0)$). Let $\zeta\in C^\infty(\mathbb R)$ with $\zeta=1$ on $[-\sigma/2,\infty)$, $\zeta=0$ on $(-\infty,-\sigma]$,
$\sigma=\min(1,T_1)/2$ (so $T_1=\infty$ is allowed), put $\Phi=\zeta\tilde\varphi$ (supported in $\mathbb T\times[-\sigma,T']$) and
$\Phi_j=\rho_j*\Phi$ with a space–time mollifier $\rho_j\ge0$ supported in $\{|x|,|t|\le1/j\}$. Fix $T''\in(T',T_1)$. For
$j>1/(T''-T')$ the restriction of $\Phi_j$ to $t\ge0$ lies in $C_c^\infty(\mathbb T\times[0,T_1))$ (support in $t\le T''$), and
$\partial^\alpha\Phi_j\to\partial^\alpha\varphi$ uniformly on
$\mathbb T\times[0,T_1)$ for $\alpha\in\{0,t,x,xx\}$; hence $\Lambda\Phi_j\to\Lambda\varphi$ uniformly. Since $u,u^2\in L^1(\mathbb T\times(0,T''))$
and $f\in L^1$, every term of the identity for $\Phi_j$ converges to the corresponding term for $\varphi$. ∎

**Lemma P4 (time traces of solutions in $C([0,T];L^1)$).** Let $v\in C([0,T];L^1)\cap L^2_{loc}(\mathbb T\times[0,T))$ be a distributional
solution on $[0,T)$ with datum $u_0$. Then:
1. $v(0)=u_0$;
2. for $0\le t_1<t_2<T$ and every $\varphi\in C^{1,2}(\mathbb T\times[t_1,t_2])$ ($\varphi,\varphi_t,\varphi_x,\varphi_{xx}$ continuous on the
   closed strip),
$$\int v(t_2)\varphi(t_2)-\int v(t_1)\varphi(t_1)=\int_{t_1}^{t_2}\!\!\int\big(v\varphi_t+\tfrac12v^2\varphi_x-v\Lambda\varphi\big)\,dx\,dt;\tag{Tr}$$
3. $\int v(t)\,dx=\int u_0$ for every $t\in[0,T]$;
4. for $0<t_1<T$, $v$ is a distributional solution on $[t_1,T)$ with datum $v(t_1)$.

*Proof.* Fix $H\in C^\infty(\mathbb R)$ non-decreasing with $H=0$ on $(-\infty,0]$, $H=1$ on $[1,\infty)$, and $H_\delta(s)=H(s/\delta)$. For
$0<\delta<\frac{t_2-t_1}2$ let $\eta_\delta(t)=H_\delta(t-t_1)-H_\delta(t-t_2+\delta)$ if $t_1>0$ and $\eta_\delta(t)=1-H_\delta(t-t_2+\delta)$ if
$t_1=0$. Then $\eta_\delta$ vanishes together with all its derivatives outside $(t_1,t_2)$ (resp. on $[t_2,\infty)$), so $\varphi\eta_\delta$,
extended by $0$, belongs to $\mathcal T(0,T)$, and $\Lambda(\varphi\eta_\delta)=\eta_\delta\Lambda\varphi$. By P3, with
$\Phi(t):=\int v(t)\varphi(t)\,dx$ (we use $v(x,t)=v(t)(x)$ for a.e. $t$):
$$\int\!\!\int\big(v\varphi_t+\tfrac12v^2\varphi_x-v\Lambda\varphi\big)\eta_\delta+\int\eta_\delta'(t)\Phi(t)\,dt+[t_1=0]\int u_0\varphi(0)=0 .$$
$\Phi$ is continuous on $[t_1,t_2]$: $|\Phi(t)-\Phi(s)|\le\|v(t)-v(s)\|_1\|\varphi\|_\infty+\|v(s)\|_1\|\varphi(t)-\varphi(s)\|_\infty$. The functions
$H_\delta'(\cdot-t_1)$, $H'_\delta(\cdot-t_2+\delta)$ are approximate identities supported in $[t_1,t_1+\delta]$, $[t_2-\delta,t_2]$. Let $\delta\to0$
(dominated convergence in the first term, $v,v^2\in L^1(\mathbb T\times(0,t_2))$): for $t_1>0$ we get (Tr); for $t_1=0$ we get
$\int v(t_2)\varphi(t_2)=\int u_0\varphi(0)+\int_0^{t_2}\!\int(\dots)$ $(\ast)$. For 1, take $\varphi(x,t)=\phi(x)$, $\phi\in C^\infty(\mathbb T)$, in
$(\ast)$ and let $t_2\to0$: $\int v(0)\phi=\int u_0\phi$ for all $\phi$, so $v(0)=u_0$; then $(\ast)$ is (Tr) with $t_1=0$. For 3 take
$\varphi\equiv1$. For 4, given $\varphi\in C_c^\infty(\mathbb T\times[t_1,T))$ choose $t_2<T$ with $\varphi=0$ on $[t_2,T)$ and apply (Tr). ∎

**Lemma P5 (the classes $\mathcal O_\kappa$).** (a) $\mathcal O_\kappa$ is closed in $L^1$; $\mathcal O_\kappa+\mathcal O_{\kappa'}\subset\mathcal O_{\kappa+\kappa'}$;
$s\,\mathcal O_\kappa\subset\mathcal O_{s\kappa}$ ($s\ge0$); if $f\in\mathcal O_\kappa$, $\rho\ge0$, $\int\rho=1$, then $\rho*f\in\mathcal O_\kappa$.
(b) If $f\in\mathcal O_\kappa$ then $\operatorname{ess\,osc}f\le\kappa$, hence $\|f\|_\infty\le|\int f|+\kappa$.

*Proof.* (a) If $f_n\to f$ in $L^1$ and $f_n\in\mathcal O_\kappa$, then $\int(\tau_hf-f-\kappa h)_+\le\int(\tau_hf_n-f_n-\kappa h)_++2\|f-f_n\|_1=2\|f-f_n\|_1\to0$.
The rest is immediate, e.g. $\rho*f(x+h)-\rho*f(x)=\int\rho(y)\,[f(x+h-y)-f(x-y)]\,dy\le\kappa h$. (b) The set
$E=\{(x,h)\in\mathbb T\times(0,1):f(x+h)-f(x)>\kappa h\}$ is measurable with null $h$-sections, hence null (Tonelli). Since
$(x,h)\mapsto(x,x+h)$ preserves measure, $f(y)-f(x)\le\kappa$ for a.e. $(x,y)\in\mathbb T^2$. If $\operatorname{ess\,osc}f>\kappa$ there are
$\alpha<\beta$ with $\beta-\alpha>\kappa$ and $|\{f<\alpha\}|,|\{f>\beta\}|>0$; on the positive-measure set $\{f<\alpha\}\times\{f>\beta\}$ we would have
$f(y)-f(x)>\kappa$. Finally $\operatorname{ess\,inf}f\le\int f\le\operatorname{ess\,sup}f$. ∎

**Lemma P6 (the KNS solution is a distributional solution).**
(a) For $\psi\in H^1$, $U_\psi=S(\cdot)\psi$ is a distributional solution on $[0,\infty)$ with datum $\psi$.
(b) For $u_0\in L^1$ and $t>0$: $\int S(t)u_0=\int u_0$, $S(t)u_0\in\mathcal O_{1/t}$, $\|S(t)u_0\|_\infty\le|\int u_0|+1/t$.
(c) If $u_0\in L^\infty$, then $\operatorname{ess\,inf}u_0\le S(t)u_0\le\operatorname{ess\,sup}u_0$ a.e., and $S(\cdot)u_0$ is a distributional solution on
$[0,\infty)$ with datum $u_0$.
(d) If $u_0\in L^p$, $1<p<\infty$, then $S(\cdot)u_0\in L^2_{loc}(\mathbb T\times[0,\infty))$ and it is a distributional solution on $[0,\infty)$
with datum $u_0$.

*Proof.* (a) Let $\varphi\in C_c^\infty(\mathbb T\times[0,\infty))$ vanish for $t\ge T'$, and $0<\epsilon<T'$. By C2.6, $U=U_\psi$ is a smooth
solution on $[\epsilon,T']$; integrating by parts in $t$ and in $x$ (and $\int U\Lambda\varphi=\int\Lambda U\,\varphi$ by Parseval):
$\int_\epsilon^{T'}\!\int(U\varphi_t+\frac12U^2\varphi_x-U\Lambda\varphi)=-\int_\epsilon^{T'}\!\int(U_t+UU_x+\Lambda U)\varphi-\int U(\epsilon)\varphi(\epsilon)=-\int U(\epsilon)\varphi(\epsilon)$.
As $\epsilon\to0$, $U(\epsilon)\to\psi$ in $L^2$ (C2.6) and the left side converges (dominated convergence, $\sup_{t\le T'}\|U(t)\|_2<\infty$).
(b) For a smooth solution $\frac d{dt}\int U=-\int(UU_x+\Lambda U)=0$, and $\partial_xU_\psi(t)\le1/t$ (C4.1(d)), i.e. $U_\psi(t)\in\mathcal O_{1/t}$.
Pass to the $L^1$-limit of C4.2(a) and use P5 (or C4.4(ii) directly).
(c) By (S1) and since constants are fixed points, $\int(S(t)u_0-M_0)_+\le\int(u_0-M_0)_+=0$, $M_0=\operatorname{ess\,sup}u_0$; same for
$m_0=\operatorname{ess\,inf}u_0$. Let $\psi_N$ be the Fejér means of $u_0$: smooth, $m_0\le\psi_N\le M_0$, $\psi_N\to u_0$ in $L^1$. Then
$U_N:=S(\cdot)\psi_N$ satisfies (a), $m_0\le U_N\le M_0$, and $U_N\to u:=S(\cdot)u_0$ in $L^1$ uniformly in $t$ (C4.2(a)). With
$R=\max(|m_0|,|M_0|)$, $|U_N^2-u^2|\le2R|U_N-u|$, so every term of the identity for $U_N$ converges to that for $u$.
(d) Let $\psi_N$ be the Fejér means of $u_0$: $\psi_N\to u_0$ in $L^p$ and $L^1$, $\|\psi_N\|_p\le\|u_0\|_p$, $\int\psi_N=m:=\int u_0$. For
$f\in\{U_N(t),u(t)\}$, (S5) and (b) give $\|f\|_p\le\|u_0\|_p$, $\|f\|_\infty\le|m|+1/t$, so $\|f\|_2^2\le\beta(t)$, where
$\beta=\|u_0\|_p^2$ if $p\ge2$ and $\beta(t)=(|m|+1/t)^{2-p}\|u_0\|_p^p$ if $p<2$ (write $|f|^2=|f|^{2-p}|f|^p$). Since $2-p<1$,
$\beta\in L^1_{loc}([0,\infty))$; thus $u\in L^2_{loc}(\mathbb T\times[0,\infty))$. For $\varphi$ supported in $t<T'$ and $0<\delta<T'$,
$$\int_0^{T'}\!\!\int|U_N^2-u^2||\varphi_x|\le\|\varphi_x\|_\infty\Big(2\int_0^\delta\beta\,dt+2\big(|m|+\tfrac1\delta\big)T'\sup_t\|U_N(t)-u(t)\|_1\Big),$$
which is small for small $\delta$ and then large $N$; the linear terms and the datum term converge by $L^1$-convergence. ∎

---

## 2. B1 — VALID

**Claim B1.** Let $0\le t_1<T<\infty$, let $u,v\in L^2(\mathbb T\times(t_1,T))$ be distributional solutions on $[t_1,T)$ with data
$u_{t_1},v_{t_1}\in L^1$, $w_1:=u_{t_1}-v_{t_1}\in L^2$, and assume $|u+v-2c(t)|\le2\theta$ a.e. on $\mathbb T\times(t_1,T)$ with $c$ measurable and
$\theta\in[0,1)$. Then $\|u-v\|_{L^2(\mathbb T\times(t_1,T))}\le(1-\theta)^{-1}(T-t_1)^{1/2}\|w_1\|_2$. In particular (with $t_1=0$, same datum
$u_0\in L^1$, $w_1=0$) $u=v$ a.e.

*Proof.* Write $w=u-v$, $a=\frac12(u+v)$, $\|\cdot\|=\|\cdot\|_{L^2(\mathbb T\times(t_1,T))}$.

*Step 1 ($c\in L^1$).* For a.e. $t$ the bound holds for a.e. $x$; integrating in $x$, $|c(t)|\le\|a(t)\|_1+\theta$, and
$t\mapsto\|a(t)\|_1$ is in $L^2(t_1,T)$. So $c\in L^2(t_1,T)\subset L^1(t_1,T)$. Put $b:=a-c(t)$: measurable, $|b|\le\theta$ a.e.

*Step 2 (removal of the drift, mode by mode).* Let $g_k$ be as in P2 (with $t_0=t_1$, $T_1=T$). For a.e. $t$,
$F_k(t)=c(t)\hat w(k,t)+B_k(t)$ with $B_k(t):=\widehat{bw}(k,t)$, so $F_k=cg_k+B_k$ a.e.; $cg_k\in L^1$ ($g_k$ is bounded) and
$|B_k(t)|\le\theta\|w(t)\|_1$. Let $C(t)=\int_{t_1}^tc$ and $E_k(t)=\exp\big(\lambda_k(t-t_1)+i\kappa_kC(t)\big)$. $E_k$ is AC on $[t_1,T]$
($\exp$ is $C^1$ and the exponent is AC and bounded), with $E_k'=(\lambda_k+i\kappa_kc)E_k$ a.e. By the product rule for AC functions,
$(E_kg_k)'=(\lambda_k+i\kappa_kc)E_kg_k+E_k(-\lambda_kg_k-i\kappa_kcg_k-i\kappa_kB_k)=-i\kappa_kE_kB_k$ a.e., hence
$$g_k(t)=\frac{\hat w_1(k)}{E_k(t)}-i\kappa_k\int_{t_1}^t\frac{E_k(s)}{E_k(t)}\,B_k(s)\,ds,\qquad\Big|\frac{E_k(s)}{E_k(t)}\Big|=e^{-\lambda_k(t-s)} ,$$
and, since $|\kappa_k|=\lambda_k$,
$$|g_k(t)|\le e^{-\lambda_k(t-t_1)}|\hat w_1(k)|+\int_{t_1}^t\lambda_ke^{-\lambda_k(t-s)}|B_k(s)|\,ds .\tag{2.1}$$
(The unimodular factor $e^{-i\kappa_k(C(t)-C(s))}$ is the Galilean change of variables $x\mapsto x-C(t)$ written in Fourier variables. Doing
it in $x$ would require the test functions $\varphi(x+C(t),t)$, which are only $W^{1,1}$ in $t$ when $c\in L^1$ and are not admissible in
Definition D without an extension argument; the mode-wise version needs none.)

*Step 3 (Young).* With $\rho_k(r)=\lambda_ke^{-\lambda_kr}\mathbf 1_{[0,T-t_1]}(r)$, $\|\rho_k\|_{L^1}=1-e^{-\lambda_k(T-t_1)}<1$ ($=0$ for $k=0$),
Young's inequality gives $\|\rho_k*|B_k|\|_{L^2(t_1,T)}\le(1-e^{-\lambda_k(T-t_1)})\|B_k\|_{L^2(t_1,T)}$; also
$\|e^{-\lambda_k(\cdot-t_1)}\|_{L^2(t_1,T)}\le(T-t_1)^{1/2}$.

*Step 4 (Parseval).* By Parseval in $x$ for a.e. $t$ and Tonelli, $\|w\|^2=\sum_k\|g_k\|^2_{L^2(t_1,T)}$,
$\sum_k\|B_k\|^2_{L^2(t_1,T)}=\|bw\|^2\le\theta^2\|w\|^2$, $\sum_k|\hat w_1(k)|^2=\|w_1\|_2^2$. Minkowski's inequality in
$\ell^2(\mathbb Z;L^2(t_1,T))$ applied to (2.1) gives $\|w\|\le(T-t_1)^{1/2}\|w_1\|_2+\theta\|w\|$. Since $\|w\|<\infty$,
$(1-\theta)\|w\|\le(T-t_1)^{1/2}\|w_1\|_2$. ∎

**Remark 2.1 (what is used).** Only Definition D's own test functions $\chi(t)\cos2\pi kx$, $\chi(t)\sin2\pi kx$; no time continuity, no
regularity of $c$ beyond measurability (integrability of $c$ is a consequence). In operator form (with $w_1=0$):
$w=-U_C\,\mathcal K\,U_C^{-1}(bw)$, where $(U_Cf)(x,t)=f(x-C(t),t)$ is unitary on $L^2(\mathbb T\times(t_1,T))$ and $\mathcal K$ is the Duhamel
operator of B2(c).

**Remark 2.2 (the endpoint $\theta=1$; proved).** *Uniqueness in B1 (same datum) also holds for $\theta=1$.* Indeed, with $w_1=0$,
(2.1) and Step 3 give $\|g_k\|_{L^2}\le(1-e^{-\lambda_kT'})\|B_k\|_{L^2}$ ($T'=T-t_1$) for $k\ne0$ and $g_0\equiv0$, so, for $|b|\le1$,
$$\|w\|^2\le\sum_{k\ne0}(1-e^{-\lambda_kT'})^2\|B_k\|^2\le\sum_k\|B_k\|^2=\|bw\|^2\le\|w\|^2 .$$
Hence $\sum_{k\ne0}\big[1-(1-e^{-\lambda_kT'})^2\big]\|B_k\|^2+\|B_0\|^2=0$, so $B_k=0$ for all $k$, so $g_k\equiv0$ by the representation formula, so
$w=0$. (The quantitative bound of course needs $\theta<1$.) Consequently B2(a) holds with $\operatorname{ess\,osc}u+\operatorname{ess\,osc}v\le4$, and
B2(b) with $\delta_0\le2$, $\delta\le4-\delta_0$.

---

## 3. B2

### 3.1 B2(a) — VALID

Let $u,v\in L^\infty(\mathbb T\times(0,T))$, $T<\infty$ (for $T=\infty$ apply the result on every $(0,T')$), be distributional solutions with
the same datum, $\operatorname{osc}u(t)+\operatorname{osc}v(t)\le4\theta$ for a.e. $t$, $\theta<1$.

*Measurability.* Fix bounded representatives. For a.e. $t$, $x\mapsto u(x,t)$ is measurable and
$M_u(t):=\operatorname{ess\,sup}_xu(\cdot,t)=\lim_{p\to\infty}\frac1p\log\int e^{pu(x,t)}dx$ ($\|f\|_{L^p(dx)}\to\|f\|_\infty$ on a probability space,
applied to $f=e^{u(\cdot,t)}$); each $t\mapsto\int e^{pu(x,t)}dx$ is measurable (Tonelli), so $M_u$ is measurable; likewise
$m_u=-M_{-u}$, $M_v$, $m_v$. Put $c:=\frac14(M_u+m_u+M_v+m_v)$. The set $\{(x,t):u(x,t)>M_u(t)\}$ is measurable with null $t$-sections for a.e.
$t$, hence null; similarly for the other three inequalities. Hence a.e. on $\mathbb T\times(0,T)$
$$m_u+m_v-2c\le u+v-2c\le M_u+M_v-2c,\qquad M_u+M_v-2c=\tfrac12(\operatorname{osc}u+\operatorname{osc}v)=-(m_u+m_v-2c),$$
so $|u+v-2c|\le\frac12(\operatorname{osc}u+\operatorname{osc}v)\le2\theta$. Since $T<\infty$, $u,v\in L^2(\mathbb T\times(0,T))$, and B1 gives $u=v$. ∎

### 3.2 B2(b) — VALID (wording remark below)

Let $u_0\in L^\infty$, $m_0=\operatorname{ess\,inf}u_0$, $M_0=\operatorname{ess\,sup}u_0$, $\delta_0=M_0-m_0<2$.
1. $m_0\le S(t)u_0\le M_0$ and $S(\cdot)u_0$ is a distributional solution in $L^\infty(\mathbb T\times(0,T))$ with datum $u_0$: Lemma P6(c). In
   particular $\operatorname{osc}S(t)u_0\le\delta_0$ for every $t$.
2. Let $v\in L^\infty(\mathbb T\times(0,T))$ be a distributional solution with datum $u_0$ and $\operatorname{osc}v(t)\le\delta$ for a.e. $t$, where
   $\delta<4-\delta_0$. Then $\operatorname{osc}S(t)u_0+\operatorname{osc}v(t)\le\delta_0+\delta=:4\theta$ with $\theta<1$, and B2(a) gives
   $v=S(\cdot)u_0$.
3. The maximum-principle class $m_0\le v\le M_0$ is the case $\delta=\delta_0$, admissible because $\delta_0<4-\delta_0\iff\delta_0<2$. ∎

*Wording remark.* "$S(t)u_0$ is the only solution with $\operatorname{osc}v\le\delta$" is literally true only for $\delta_0\le\delta<4-\delta_0$. For
$\delta<\delta_0$ the class is **empty**: if $\operatorname{osc}S(t_n)u_0\le\delta$ along $t_n\to0$, then a subsequence of $S(t_n)u_0$ converges a.e.
to $u_0$, so $M_0\le\liminf\operatorname{ess\,sup}S(t_n)u_0$, $m_0\ge\limsup\operatorname{ess\,inf}S(t_n)u_0$ and $\delta_0\le\delta$; and any element of the
class would equal $S(\cdot)u_0$ by step 2. So the correct reading is "every such $v$ equals $S(\cdot)u_0$". By Remark 2.2 the statement extends to
$\delta_0\le2$, $\delta\le4-\delta_0$.

### 3.3 B2(c) — VALID as a statement about the operator norm; the parenthetical is overstated at $\theta=1$

*Definition of the operator.* For $f\in L^2(\mathbb T\times(0,T))$ let
$\widehat{\mathcal Kf}(k,t):=i\kappa_k\int_0^te^{-\lambda_k(t-s)}\hat f(k,s)\,ds$. For $f\in L^2(0,T;H^1)$ the Bochner integral
$\int_0^t\partial_xe^{-(t-s)\Lambda}f(s)\,ds$ converges in $L^2(\mathbb T)$ ($\|\partial_xe^{-r\Lambda}g\|_2\le\|g_x\|_2$) and has these coefficients; for
general $f\in L^2$ it need not converge absolutely, since $\|\partial_xe^{-r\Lambda}\|_{L^2\to L^2}=\sup_k\lambda_ke^{-\lambda_kr}\approx(er)^{-1}$ is not
integrable at $r=0$. So the map in B2(c) is understood as $\mathcal K$, its unique bounded extension (or mode-wise). $\mathcal K$ maps real functions to
real functions, so its norms on real and complex $L^2$ agree.

**Proposition.** $\|\mathcal Kf\|^2\le\sum_{k\ne0}(1-e^{-\lambda_kT})^2\|\hat f(k,\cdot)\|_{L^2(0,T)}^2$; hence $\|\mathcal Kf\|<\|f\|$ for $f\ne0$, and
$\|\mathcal K\|_{L^2\to L^2}=1$ exactly (not attained), for every $T\in(0,\infty)$.

*Proof.* By Parseval, $\|\mathcal Kf\|^2=\sum_k\|V_k\hat f(k,\cdot)\|^2_{L^2(0,T)}$ with $V_kg(t)=i\kappa_k\int_0^te^{-\lambda_k(t-s)}g(s)ds$; $V_0=0$ and, by Young,
$\|V_k\|\le\|\lambda_ke^{-\lambda_k\cdot}\|_{L^1(0,T)}=1-e^{-\lambda_kT}$. Lower bound: for $f_n=\cos2\pi nx$ one computes
$\widehat{\mathcal Kf_n}(\pm n,t)=\pm\frac i2(1-e^{-\lambda_nt})$, i.e. $\mathcal Kf_n=-(1-e^{-\lambda_nt})\sin2\pi nx$, and
$\|\mathcal Kf_n\|^2/\|f_n\|^2=T^{-1}\int_0^T(1-e^{-\lambda_nt})^2dt\ge1-\frac2{\lambda_nT}\to1$. ∎

The operator relevant to B1 with drift is $U_C\mathcal KU_C^{-1}$ (Remark 2.1), unitarily equivalent to $\mathcal K$, so it has the same norm.

*Assessment of the parenthetical ("so $\theta<1$ cannot be relaxed by an argument based on this operator alone").*
1. Correct: a contraction argument that uses only $\|\mathcal K\|\le1$ needs $\theta<1$.
2. Overstated at the endpoint: the same operator gives $\theta=1$, because the norm is not attained and the mode-wise bounds are strict
   (Remark 2.2, proved). So "$\theta<1$" *can* be relaxed to "$\theta\le1$" by an argument based on $\mathcal K$ alone.
3. For $\theta>1$: nonuniqueness for the linear problem "$w=-\mathcal K(bw)$, $|b|\le\theta$, $w\ne0$" is *equivalent* to the existence of
   $f\ne0$ in $L^2(\mathbb T\times(0,T))$ with $|f|\le\theta|\mathcal Kf|$ a.e. (given $f$, put $w=-\mathcal Kf$, $b=f/w$ on $\{w\ne0\}$, $b=0$ elsewhere;
   given $w,b$, put $f=bw$). Whether such $f$ exist for $\theta$ slightly above $1$ is a pointwise question that the norm does not decide; I did not
   settle it. So for $\theta>1$ the parenthetical is a heuristic, neither proved nor refuted here.

Verdict: the mathematical content of B2(c) (exact norm $1$) is VALID; the inference in parentheses should read "cannot be relaxed beyond
$\theta\le1$ by a norm argument".

---

## 4. B3 — VALID

**Claim B3.** $1<p<\infty$, $u_0\in L^p$, $T>0$, $v\in C([0,T];L^1)\cap L^2_{loc}(\mathbb T\times[0,T))$ a distributional solution with datum $u_0$
satisfying (O). Then $v(t)=S(t)u_0$ for all $t\in[0,T]$; in particular $S(\cdot)u_0$ is the unique distributional solution in $C([0,T];L^1)$
with $v(x+h,t)-v(x,t)\le h/t$.

The idea is Oleinik's duality (Holmgren) argument for Burgers. On $[\epsilon,\tau]$ both $v$ and $u:=S(\cdot)u_0$ are bounded and
one-sided Lipschitz, so $a=\frac12(u+v)$ satisfies $\partial_xa\le K$. One solves the backward adjoint problem
$\varphi_t+a_n\varphi_x-\Lambda\varphi=0$ with a mollified coefficient $a_n$. The one-sided bound survives mollification and gives a Lipschitz bound on
$\varphi_n$ that is uniform in $n$. With that bound the commutator $\iint w(a-a_n)\partial_x\varphi_n$ tends to $0$, and the maximum principle for
$\varphi_n$ gives $\|w(\tau)\|_1\le\|w(\epsilon)\|_1$ with constant $1$.

**Lemma 4.1 (adjoint problem under a one-sided Lipschitz bound).** Let $S>0$, $K\ge0$, $b\in C^\infty(\mathbb T\times[0,S])$ (all derivatives
continuous on the closed strip) with $\partial_xb\le K$, and $\psi\in C^\infty(\mathbb T)$. There is $\phi\in\bigcap_mC^1([0,S];H^m(\mathbb T))$ with
$$\phi_s+\Lambda\phi=b\,\phi_x\ \text{ on }\mathbb T\times[0,S],\qquad\phi(\cdot,0)=\psi ;$$
$\phi$, $\phi_s$ and all their $x$-derivatives are continuous on $\mathbb T\times[0,S]$, and
(a) $\min\psi\le\phi\le\max\psi$; (b) $\|\phi_x(\cdot,s)\|_\infty\le e^{Ks}\|\psi'\|_\infty$ for $0\le s\le S$.

*Proof.* Existence (Galerkin; standard linear theory written out). Let $\|f\|_{H^m}^2=\sum_{j\le m}\|\partial_x^jf\|_2^2$ and let $P_N$ be the
$L^2$-projection onto $\mathrm{span}\{e_k:|k|\le N\}$; it maps real functions to real functions, commutes with $\partial_x$ and $\Lambda$, and
$\|P_N\|_{H^m\to H^m}\le1$. The linear ODE $\phi^N_s=-\Lambda\phi^N+P_N(b\phi^N_x)$, $\phi^N(0)=P_N\psi$, in the finite-dimensional space $P_NL^2$
has a coefficient continuous in $s$, hence a unique $C^1$ solution on $[0,S]$. For $j\ge0$, since $\langle\Lambda f,f\rangle\ge0$ and $P_N$ is
self-adjoint with $P_N\partial_x^j\phi^N=\partial_x^j\phi^N$,
$$\tfrac12\tfrac d{ds}\|\partial_x^j\phi^N\|_2^2\le\langle\partial_x^j(b\phi^N_x),\partial_x^j\phi^N\rangle
=-\tfrac12\langle\partial_xb,(\partial_x^j\phi^N)^2\rangle+\sum_{i=1}^j\tbinom ji\langle\partial_x^ib\,\partial_x^{j+1-i}\phi^N,\partial_x^j\phi^N\rangle
\le C_j\|\phi^N\|_{H^j}^2,$$
with $C_j$ depending on $\max_{1\le i\le j+1}\|\partial_x^ib\|_\infty$ (for the first term,
$|\langle\partial_xb,(\partial_x^j\phi^N)^2\rangle|\le\|\partial_xb\|_\infty\|\partial_x^j\phi^N\|_2^2$). Summing over $j\le m$: $\|\phi^N(s)\|_{H^m}\le e^{C'_ms}\|\psi\|_{H^m}$ for all $m$,
uniformly in $N$, and then $\|\phi^N_s(s)\|_{H^m}\le C''_m$. By Arzelà–Ascoli (equicontinuity in $H^m$, pointwise boundedness in $H^{m+1}$,
Rellich) and a diagonal argument, a subsequence converges in $C([0,S];H^m)$ for every $m$ to some $\phi$. In
$\phi^N(s)=P_N\psi+\int_0^s[-\Lambda\phi^N+P_N(b\phi^N_x)]d\sigma$ we have
$\|P_N(b\phi^N_x)-b\phi_x\|_{H^m}\le\|b(\phi^N_x-\phi_x)\|_{H^m}+\|(P_N-I)(b\phi_x)\|_{H^m}\to0$ uniformly in $s$ (the set $\{b\phi_x(s)\}$ is compact
in $H^m$, and $P_N\to I$ strongly with norms $\le1$). Hence $\phi(s)=\psi+\int_0^s[-\Lambda\phi+b\phi_x]d\sigma$ with integrand in $C([0,S];H^m)$ for
all $m$, so $\phi\in C^1([0,S];H^m)$ and $\phi_s=-\Lambda\phi+b\phi_x$. Since $H^{j+1}(\mathbb T)\subset C^j(\mathbb T)$, the pointwise statements follow.

(a) $M(s):=\max_x\phi(\cdot,s)$ is Lipschitz ($\phi_s$ is bounded). At a.e. $s\in(0,S)$, $M$ is differentiable; pick $x_s$ with
$\phi(x_s,s)=M(s)$. Then $s'\mapsto M(s')-\phi(x_s,s')\ge0$ vanishes at $s'=s$, so $M'(s)=\phi_s(x_s,s)=-\Lambda\phi(x_s,s)+b\,\phi_x(x_s,s)=-\Lambda\phi(x_s,s)\le0$
(by C2.2, since $\phi_x(x_s,s)=0$). So $M$ is non-increasing. The same argument applied to $-\phi$, which solves the same equation, gives the
lower bound.

(b) $q:=\phi_x\in C^1([0,S];H^m)$ for all $m$ and $q_s+\Lambda q=bq_x+(\partial_xb)q$ pointwise. Let $Q(s)=\max_xq(\cdot,s)$; $Q\ge0$ because
$\int q\,dx=0$, and $Q$ is Lipschitz. At a.e. $s$, as in (a), $Q'(s)=q_s(x_s,s)=-\Lambda q(x_s,s)+(\partial_xb)(x_s,s)\,Q(s)\le KQ(s)$, using
$\Lambda q(x_s,s)\ge0$, $q_x(x_s,s)=0$, $Q(s)\ge0$ and $\partial_xb\le K$. So $(e^{-Ks}Q)'\le0$ a.e. and $Q(s)\le e^{Ks}Q(0)$. Similarly
$\underline q(s):=\min_xq(\cdot,s)\le0$ satisfies $\underline q'\ge(\partial_xb)\underline q\ge K\underline q$ a.e. (because $\underline q\le0$ and
$\partial_xb\le K$), so $\underline q(s)\ge e^{Ks}\underline q(0)$. ∎

Only the upper bound $\partial_xb\le K$ enters (a)–(b); $\|\partial_xb\|_\infty$ enters only the qualitative existence part.

**Proof of B3.** Fix $0<\epsilon<\tau<T$; let $m=\int u_0$, $u(t)=S(t)u_0$, $\kappa=\kappa_\epsilon$.

*Step 1 ($v$ on $[\epsilon,T]$).* By P4: $v(0)=u_0$, $\int v(t)=m$ for all $t$, and (Tr) holds. By (O), $v(t)\in\mathcal O_\kappa$ for a.e. $t\in(\epsilon,T)$
(for a.e. $t$ the section $v(\cdot,t)$ equals $v(t)$ a.e.). This set of times is dense in $[\epsilon,T]$ and $t\mapsto v(t)\in L^1$ is continuous,
so P5(a) gives $v(t)\in\mathcal O_\kappa$ for every $t\in[\epsilon,T]$, and P5(b) gives $\|v(t)\|_\infty\le|m|+\kappa$. Hence $|v|\le|m|+\kappa$ a.e. on
$\mathbb T\times(\epsilon,T)$.

*Step 2 ($u$ on $[\epsilon,\tau]$).* By (S3), $u$ is a smooth classical solution on $\mathbb T\times[\epsilon,\tau]$; by P6(b),
$u(t)\in\mathcal O_{1/t}\subset\mathcal O_{1/\epsilon}$ and $|u|\le|m|+1/\epsilon$ there. For $\varphi\in C^{1,2}(\mathbb T\times[\epsilon,\tau])$, $t\mapsto\int u(t)\varphi(t)$
is $C^1$ with derivative $\int(u_t\varphi+u\varphi_t)=\int(\frac12u^2\varphi_x-u\Lambda\varphi+u\varphi_t)$ (integration by parts in $x$;
$\int\Lambda u\,\varphi=\int u\Lambda\varphi$ by Parseval). Integrating from $\epsilon$ to $\tau$ gives (Tr) for $u$ on $[\epsilon,\tau]$. Also
$u\in C([0,\infty);L^1)$ with $u(0)=u_0$ (C4.2(a)).

*Step 3 (the coefficient and its mollification).* Let $a=\frac12(u+v)$, $K=\frac12(\kappa+1/\epsilon)$, $A=|m|+K$. By P5(a),
$a(t):=\frac12(u(t)+v(t))\in\mathcal O_K$ for every $t\in[\epsilon,\tau]$, and $|a|\le A$. Let $\bar a=a$ on $\mathbb T\times(\epsilon,\tau)$,
$\bar a(x,t)=a(\epsilon)(x)$ for $t\le\epsilon$ and $\bar a(x,t)=a(\tau)(x)$ for $t\ge\tau$; $\bar a$ is measurable, $|\bar a|\le A$, and
$\bar a(\cdot,t)\in\mathcal O_K$ for a.e. $t\in\mathbb R$. Let $a_n=\rho_n*\bar a$ with a space–time mollifier $\rho_n\ge0$, $\int\rho_n=1$. Then
$a_n\in C^\infty(\mathbb T\times\mathbb R)$ with bounded derivatives, $|a_n|\le A$,
$a_n(x+h,t)-a_n(x,t)=\iint\rho_n(y,s)\,[\bar a(x+h-y,t-s)-\bar a(x-y,t-s)]\,dy\,ds\le Kh$ for $h>0$, i.e. $\partial_xa_n\le K$, and $a_n\to a$ in
$L^1(\mathbb T\times(\epsilon,\tau))$.

*Step 4 (adjoint).* Fix $\psi\in C^\infty(\mathbb T)$. Apply Lemma 4.1 with $S=\tau-\epsilon$, $b(x,s)=a_n(x,\tau-s)$ (so $\partial_xb\le K$), and put
$\varphi_n(x,t)=\phi(x,\tau-t)$. Then $\varphi_n\in C^{1,2}(\mathbb T\times[\epsilon,\tau])$,
$\partial_t\varphi_n+a_n\partial_x\varphi_n-\Lambda\varphi_n=0$, $\varphi_n(\tau)=\psi$, $|\varphi_n|\le\|\psi\|_\infty$ and
$\|\partial_x\varphi_n\|_\infty\le L:=e^{K(\tau-\epsilon)}\|\psi'\|_\infty$, independent of $n$.

*Step 5 (duality).* Let $w=v-u$. Subtract (Tr) for $u$ (Step 2) from (Tr) for $v$ (P4), both with the test function $\varphi_n$ on
$[\epsilon,\tau]$, and use $\frac12v^2-\frac12u^2=aw$:
$$\int w(\tau)\psi-\int w(\epsilon)\varphi_n(\epsilon)=\int_\epsilon^\tau\!\!\int w\,(\partial_t\varphi_n+a\,\partial_x\varphi_n-\Lambda\varphi_n)
=\int_\epsilon^\tau\!\!\int w\,(a-a_n)\,\partial_x\varphi_n .$$
Hence $|\int w(\tau)\psi|\le\|w(\epsilon)\|_1\|\psi\|_\infty+(2|m|+\kappa+1/\epsilon)\,L\,\|a-a_n\|_{L^1(\mathbb T\times(\epsilon,\tau))}$. Letting $n\to\infty$:
$|\int w(\tau)\psi|\le\|w(\epsilon)\|_1\|\psi\|_\infty$ for every $\psi\in C^\infty(\mathbb T)$. Taking $\psi_j=\rho_j*\operatorname{sgn}w(\tau)$ ($|\psi_j|\le1$,
$\psi_j\to\operatorname{sgn}w(\tau)$ a.e. along a subsequence) and using dominated convergence:
$$\|v(\tau)-S(\tau)u_0\|_1\le\|v(\epsilon)-S(\epsilon)u_0\|_1\qquad(0<\epsilon<\tau<T).$$

*Step 6 ($\epsilon\to0$).* $\|v(\epsilon)-S(\epsilon)u_0\|_1\le\|v(\epsilon)-u_0\|_1+\|u_0-S(\epsilon)u_0\|_1\to0$, since $v(0)=u_0$ (P4.1),
$v\in C([0,T];L^1)$ and $S(\cdot)u_0\in C([0,\infty);L^1)$. So $v(\tau)=S(\tau)u_0$ for $\tau\in(0,T)$; at $\tau=0$ both equal $u_0$, and at $\tau=T$
equality follows by continuity. ∎

*Step 7 (the "in particular").* By P6(d), $S(\cdot)u_0\in L^2_{loc}(\mathbb T\times[0,\infty))$ is a distributional solution with datum $u_0$. It lies
in $C([0,T];L^1)$ (C4.2(a)) and satisfies the Oleinik bound (C4.4(ii)), which is (O) with $\kappa_\epsilon=1/\epsilon$. Conversely, every
distributional solution in $C([0,T];L^1)$ with the Oleinik bound (for a.e. $t$) satisfies the hypotheses of B3 with $\kappa_\epsilon=1/\epsilon$
(Definition D includes $L^2_{loc}$), so it equals $S(\cdot)u_0$. ∎

**Remarks 4.2.**
1. *Where each hypothesis enters.* $C([0,T];L^1)$: the traces (P4: $v(0)=u_0$, (Tr) at $t=\epsilon,\tau$) and the limit $\epsilon\to0$.
   $L^2_{loc}$: only so that Definition D makes sense near $t=0$ (P4.1). (O): only through $\partial_xa_n\le K$ in Lemma 4.1(b). $p>1$: only
   through (S3) and in Step 7. The constant $1$ in $\|w(\tau)\|_1\le\|w(\epsilon)\|_1$ does not depend on $\kappa_\epsilon$, so $\kappa_\epsilon$ may blow up
   arbitrarily fast as $\epsilon\to0$.
2. *The main statement also holds for $u_0\in L^1$.* By P6(b), $S(t')u_0\in\mathcal O_{1/t'}\subset L^\infty$, so by the semigroup property and (S3)
   applied to $S(t')u_0$, $S(\cdot)u_0$ is smooth on $\mathbb T\times[t_1,t_2]$ for $0<t_1<t_2$, and Steps 1–6 go through unchanged. (Step 7 needs
   $p>1$.)
3. *Why (O) is needed in this argument.* For a merely bounded $a$, $\partial_xa_n$ is not bounded above uniformly in $n$. The backward adjoint
   then has converging characteristics where $a$ jumps up, $\|\partial_x\varphi_n\|_\infty$ is not bounded uniformly in $n$, and the commutator
   $\iint w(a-a_n)\partial_x\varphi_n$ need not vanish. This is exactly the gap between B3 and Lemma M in B4 (see §6 for a numerical illustration).

---

## 5. B4 — VALID for $\mathcal W^b_p(T)$; the clause "(and in $\mathcal W^\infty(T)$)" has a gap (INCONCLUSIVE as stated)

**Proof for $\mathcal W^b_p(T)$, $1<p<\infty$.** Let $v\in\mathcal W^b_p(T)$ with datum $u_0\in L^p$, i.e. a distributional solution with
$v\in C([0,T];L^p)\cap L^2(\mathbb T\times(0,T))\cap L^\infty_{loc}((0,T];L^\infty)$. Fix $\epsilon\in(0,T)$. Then
$v\in C([\epsilon,T];L^1)\cap L^\infty(\mathbb T\times(\epsilon,T))$, and by P4.4 $v$ is a distributional solution on $[\epsilon,T)$ with datum $v(\epsilon)$.
Lemma M with $t_1=\epsilon$, $t_2=T$ gives $v(t)=S(t-\epsilon)v(\epsilon)$ for $t\in[\epsilon,T]$. For $0<\epsilon<t\le T$, the semigroup property and (S1)
give
$$\|v(t)-S(t)u_0\|_1=\|S(t-\epsilon)v(\epsilon)-S(t-\epsilon)S(\epsilon)u_0\|_1\le\|v(\epsilon)-S(\epsilon)u_0\|_1\le\|v(\epsilon)-u_0\|_1+\|u_0-S(\epsilon)u_0\|_1\xrightarrow[\epsilon\to0]{}0,$$
using $v(0)=u_0$ (P4.1) and the $L^1$-continuity of $v$ and of $S(\cdot)u_0$ at $t=0$. So every element of $\mathcal W^b_p(T)$ with datum $u_0$ equals
$S(\cdot)u_0$. ∎ (Moreover $S(\cdot)u_0\in\mathcal W^b_p(T)$, by (S4) with Galilean invariance, P6(b) and P6(d), so the class is exactly
$\{S(\cdot)u_0\}$; this is not needed for uniqueness.)

**The clause for $\mathcal W^\infty(T)$.** In NOTE §2, $\mathcal W^\infty(T)$ = distributional solutions in $L^\infty(\mathbb T\times(0,T))$, with *no* time
continuity. The argument above needs (i) $v\in C([\epsilon,T];L^1)$, to invoke Lemma M, and (ii) $v(\epsilon)\to u_0$ in $L^1$. For
$v\in\mathcal W^\infty(T)$, Lemma P1 applied to each Fourier coefficient (with $F=\widehat{\frac12v^2}(k,\cdot)$) only gives a representative with
$t\mapsto\hat v(k,t)$ AC for every $k$, i.e. $v\in C_w([0,T];L^2)$ with $v(0)=u_0$ weakly. Strong continuity does not follow from Definition D
alone; it would follow from an energy equality or from entropy inequalities, which distributional solutions need not satisfy. I could neither
prove strong continuity for bounded distributional solutions nor apply Lemma M without it.
- On $\mathcal W^\infty(T)\cap C([0,T];L^1)$ the implication holds: this class lies in $\mathcal W^b_p(T)$ for every $p$, because
  $\|f\|_p^p\le\|f\|_\infty^{p-1}\|f\|_1$ gives $C([0,T];L^p)$.
- Smallest missing lemma for the clause as stated: *every bounded distributional solution of (B) on $[0,T)$ with datum $u_0$ has a
  representative in $C([0,T];L^1)$*, or alternatively a version of Lemma M for weakly continuous bounded $v$.

---

## 6. Numerical evidence (evidence only; no proof above uses it)

Code: `code_blindB/b2c_norm.py`, `code_blindB/adjoint_lip.py` (numpy, single-threaded, under a minute each). Raw outputs are in
`/tmp/rb_blindB/*.out` (scratch, not kept).

**6.1 B2(c).** This is the Galerkin approximation (piecewise constants, $n$ cells) of the per-mode operator
$V_\lambda g(t)=\int_0^t\lambda e^{-\lambda(t-s)}g(s)ds$ on $L^2(0,T)$. Its top singular value is a lower bound for $\|V_\lambda\|$ and converges to it under
refinement ($V_\lambda$ is Hilbert–Schmidt).

| $\lambda T$ | $n$ | $\|V_\lambda\|$ (Galerkin) | lower $\sqrt{1-2/(\lambda T)}$ | upper $1-e^{-\lambda T}$ |
|---|---|---|---|---|
| 1 | 400 | 0.442120 | 0 | 0.632121 |
| 3 | 400 | 0.773817 | 0.577350 | 0.950213 |
| 10 | 400 | 0.961377 | 0.894427 | 0.999955 |
| 30 | 400 | 0.994899 | 0.966092 | 1.000000 |
| 100 | 400 | 0.999512 | 0.989949 | 1.000000 |
| 300 | 1200 | 0.999945 | 0.996661 | 1.000000 |
| 1000 | 3000 | 0.999995 | 0.998999 | 1.000000 |

This is consistent with $\|\mathcal K\|=\sup_k\|V_{\lambda_k}\|=1$, with no mode attaining it.

**6.2 Lemma 4.1(b) and the direction of the one-sided bound.** The equation is $\phi_s+\Lambda\phi=b\phi_x$ with $\phi(0)=\sin2\pi x$ and
$\|\psi'\|_\infty=2\pi$. The coefficient $b$ is the Gaussian mollification (width $1/n$) of $\pm K(\mathrm{frac}(x)-\frac12)$:
- case D ($+$): downward jump, so $\partial_xb\le K$ for every $n$, the hypothesis of Lemma 4.1;
- case U ($-$): upward jump, so $\max\partial_xb\approx Kn/\sqrt{2\pi}\to\infty$.

Discretization: pseudo-spectral with $N$ points and 2/3 dealiasing, integrating-factor RK4. Final time $S=0.5$ for $K=5$ and $S=0.15$ for
$K=20$. "ratio" $=\max_s\|\phi_x(s)\|_\infty/(e^{Ks}\|\psi'\|_\infty)$, which Lemma 4.1(b) predicts is $\le1$ in case D.

| case | $K$ | $n$ | $N$ | $\max b_x$ | ratio | $\max_s\|\phi_x\|_\infty/2\pi$ | $\max\lvert\phi\rvert$ |
|---|---|---|---|---|---|---|---|
| D | 5 | 16 | 1024 | 5.00 | 1.0000 | 1.0000 | 1.0000 |
| D | 5 | 64 | 1024 | 5.00 | 1.0000 | 1.0000 | 1.0000 |
| D | 5 | 256 | 4096 | 5.00 | 1.0000 | 1.0000 | 1.0000 |
| U | 5 | 16 | 1024 | 26.91 | 1.4800 | 2.0642 | 1.0000 |
| U | 5 | 64 | 1024 | 122.62 | 4.8893 | 6.6451 | 1.0000 |
| U | 5 | 256 | 4096 | 505.48 | 14.4398 | 19.4177 | 1.0000 |
| D | 20 | 16 | 1024 | 20.00 | 1.0000 | 1.6641 | 1.0000 |
| D | 20 | 64 | 1024 | 20.00 | 1.0000 | 1.6491 | 1.0000 |
| D | 20 | 256 | 4096 | 20.00 | 1.0000 | 1.6483 | 1.0000 |
| U | 20 | 16 | 1024 | 107.66 | 4.3197 | 9.3316 | 1.0000 |
| U | 20 | 64 | 1024 | 490.48 | 22.4759 | 38.1676 | 1.0000 |
| U | 20 | 256 | 4096 | 2021.92 | 88.2985 | 143.1139 | 1.0000 |

Resolution check (case U, $K=20$, $n=256$): the ratio is 88.3 at $N=4096$ and 92.5 at $N=8192$. Case D at $N=8192$ still gives ratio 1.0000.

Reading:
- In case D the Lipschitz bound of Lemma 4.1(b) holds with room and does not depend on $n$; a ratio of $1.0000$ means the maximum is at
  $s=0$.
- In case U the Lipschitz constant grows roughly linearly in $n$, so no bound uniform in $n$ exists.
- The maximum principle $|\phi|\le1$ holds in every run.

This is the mechanism of Remark 4.2.3: the duality argument for B3 depends on the *direction* of the one-sided bound.

---

## 7. Summary for the coordinator

1. **B1 — VALID.** The proof works mode by mode: Definition D with the test functions $\chi(t)e^{-2\pi ikx}$ gives an AC Duhamel formula for each
   Fourier coefficient. The measurable drift $c$ (automatically in $L^1$) enters only through a unimodular phase, and Young's inequality bounds
   each mode by $1-e^{-2\pi|k|T}<1$. Then Parseval. *Bonus (proved):* uniqueness also holds for $\theta=1$, because the norm 1 is not
   attained (Remark 2.2).
2. **B2(a) — VALID.** Take $c=\frac14(\sup u+\inf u+\sup v+\inf v)$; it is measurable via $\operatorname{ess\,sup}=\lim_p\frac1p\log\int e^{pu}$. Then
   apply B1.
3. **B2(b) — VALID.** Two facts are used: $S(\cdot)u_0$ is a bounded distributional solution with values in $[m_0,M_0]$ (Lemma P6(c)), and B2(a).
   *Wording:* "is the only solution with $\operatorname{osc}\le\delta$" holds only for $\delta\ge\delta_0$; for $\delta<\delta_0$ the class is empty. The
   correct form is "every such $v$ equals $S(\cdot)u_0$".
4. **B2(c) — VALID** for the norm: $\|\mathcal K\|=1$ exactly, not attained, with per-mode norm in $[\sqrt{1-2/(\lambda_kT)},\,1-e^{-\lambda_kT}]$.
   *The parenthetical is overstated:* $\mathcal K$ alone gives $\theta=1$. For $\theta>1$, whether an argument based on $\mathcal K$ can work is
   equivalent to a pointwise question ("is there $f\ne0$ with $|f|\le\theta|\mathcal Kf|$?") that I did not settle.
5. **B3 — VALID.** The proof is an Oleinik/Holmgren duality.
   - On $[\epsilon,\tau]$ both solutions are bounded and one-sided Lipschitz.
   - Mollify $a=\frac12(u+v)$; mollification keeps $\partial_xa_n\le K$.
   - The backward adjoint $\varphi_t+a_n\varphi_x-\Lambda\varphi=0$ is solved by Galerkin. The maximum principle gives $|\varphi_n|\le\|\psi\|_\infty$,
     and the maximum principle for $\varphi_x$, which uses only $\partial_xa_n\le K$ and $\int\varphi_x=0$, gives $\|\partial_x\varphi_n\|_\infty\le e^{K(\tau-t)}\|\psi'\|_\infty$.
   - The commutator tends to $0$, so $\|w(\tau)\|_1\le\|w(\epsilon)\|_1$; then let $\epsilon\to0$.
   - Two auxiliary lemmas are needed and proved: a $C^{1,2}$ test-function extension of Definition D (P3), and time traces for
     $C([0,T];L^1)$ solutions, including $v(0)=u_0$ (P4).
   - The main statement holds even for $u_0\in L^1$ (Remark 4.2.2).
6. **B4 — VALID for $\mathcal W^b_p(T)$.** The proof uses the trace lemma, Lemma M on $[\epsilon,T]$, $L^1$-contraction and the semigroup property,
   then $\epsilon\to0$. **The clause "(and in $\mathcal W^\infty(T)$)" is INCONCLUSIVE as stated.** $\mathcal W^\infty(T)$ (NOTE §2) has no time
   continuity, and Lemma M needs $v\in C([t_1,t_2];L^1)$; a bounded distributional solution is a priori only in $C_w([0,T];L^2)$. The clause is
   valid for $\mathcal W^\infty(T)\cap C([0,T];L^1)$, which is contained in $\mathcal W^b_p(T)$. Missing lemma: strong $L^1$-continuity of bounded
   distributional solutions.
7. *Points a written proof must handle (for the comparison, which the blindness rule leaves to the coordinator):*
   - the passage from Definition D to $C^{1,2}$ test functions and to traces at $t_1>0$;
   - deriving $v(0)=u_0$ from Definition D plus $C([0,T];L^1)$;
   - measurability of $t\mapsto\operatorname{ess\,sup}_xu$;
   - in B3, (i) using only the *upper* bound on $\partial_xa_n$ in the Lipschitz estimate of the adjoint, (ii) checking that the
     mollification preserves it, and (iii) checking that $\int\varphi_x=0$ forces $\max\varphi_x\ge0$, which is what makes the one-sided bound
     sufficient.
