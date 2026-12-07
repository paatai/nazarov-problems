# Blind reconstruction B (level 1) — target rough-burgers (N170)

**Status: IN PROGRESS — §§0–3 (preliminaries, B1, B2) written; B3, B4, numerics pending.**

Sources used: `targets/ROLES.md`, `targets/rough-burgers/blind_statements_B.md`, `NOTE.md` §§1–5 only (lines 1–89),
KNS source (`data/src/P046/main.tex` §5), companion paper `paper/burgers-continuity/main.tex` (Lemmas 2.2, 2.6, 3.5, 4.1, 4.4,
Prop. 4.2). Not opened: `constructor_A.md`, `NOTE.md` §§6–7, any audit file, `blind_statements_A.md`, `code_A/`, any other
agent's work on this target. Level: 1 (statements only).

| Claim | Verdict |
|---|---|
| B1 | VALID (complete proof §2; uniqueness even holds for $\theta=1$, Remark 2.2) |
| B2(a) | VALID (§3.1) |
| B2(b) | VALID, with a wording remark (§3.2) |
| B2(c) | (pending) |
| B3 | (pending) |
| B4 | (pending) |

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
$\sigma=T_1/2$, put $\Phi=\zeta\tilde\varphi$ (supported in $\mathbb T\times[-\sigma,T']$) and $\Phi_j=\rho_j*\Phi$ with a space–time
mollifier $\rho_j\ge0$ supported in $\{|x|,|t|\le1/j\}$. For large $j$ the restriction of $\Phi_j$ to $t\ge0$ lies in
$C_c^\infty(\mathbb T\times[0,T_1))$ (support in $t\le T'':=\frac{T'+T_1}2$), and $\partial^\alpha\Phi_j\to\partial^\alpha\varphi$ uniformly on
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

### 3.3 B2(c) — (pending)
