Curated by Paata Ivanisvili

# N180: bounded, exponentially decaying solutions of $(Ax)'=-x+\mathcal G(x)$ that are not in $H^1$ (constructor A)

Problem: N180 (F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5, second paragraph).
Times (Pacific): started Mon Dec 21 19:16 PST 2026; first complete draft Mon Dec 21 19:51 PST 2026; final Mon Dec 21 20:03 PST 2026.

**STATUS: PROVED.** Theorems 1, 2 and 3 of `blind_statements_A.md` are true as stated; complete proofs are in Sections 3–9. Exactly this is proved. Let $A$ be any bounded self-adjoint operator on a separable real Hilbert space and let $\mathcal G$ be $C^2$ near $0$ with
$\mathcal G(0)=0$, $\|D\mathcal G(0)\|<1$ (every bounded bilinear $\mathcal G(x)=B(x,x)$ is included, with no smallness of $B$). If the positive spectrum of $A$ accumulates at $0$, there are arbitrarily small, exponentially decaying solutions
$x\in C([0,\infty);\mathbb H)$ that do not belong to $H^1(0,\infty)$; if it does not accumulate at $0$, every small bounded solution belongs to $H^1(0,\infty)$. For $\frac12<s<1$ the small $H^s$ solutions form a $C^1$ manifold, larger than the $H^1$ stable manifold
of Pogan and Zumbrun. Not claimed: anything about solutions that are large in $L^\infty$ (heteroclinic orbits, large shocks), and a description of *all* small bounded solutions (there are some outside every $H^s$, $s>\frac12$, already for $\mathcal G=0$).

## 0. The proof in the model case, on one page

Let $\mathcal G(x)=B(x,x)$ and $\frac12<s<1$. The solution operator $T=(A\frac d{dt}+I)^{-1}$ on the line is the Fourier multiplier $(i\omega A+I)^{-1}$, of norm $\le1$ for every $\omega$. It is unbounded on $L^\infty$, and this is what stops the usual fixed-point
argument. But it is a contraction on $H^s(\mathbb R;\mathbb H)$ for *every* $s$, and for $s>\frac12$ the space $H^s$ is an algebra inside $L^\infty$. Let $\mathcal E$ be the even reflection. It is bounded from $H^s(0,\infty)$ to $H^s(\mathbb R)$ for $0\le s\le1$.
For $\kappa\in\mathbb H_+$ let $U\kappa(t)=e^{-tA_+^{-1}}\kappa$. A one-line computation with the spectral measure gives
$$U\kappa\in H^s(0,\infty)\iff\kappa\in\operatorname{Ran}A_+^{s-1/2}\quad(\tfrac12<s\le1).$$
If $\sigma(A)$ accumulates at $0$ from the right, $\operatorname{Ran}A_+^{1/2}$ is a proper subspace of $\operatorname{Ran}A_+^{s-1/2}$. Take $\kappa$ in the second space, outside the first one, with $\|U\kappa\|_{H^s}$ small, and solve
$$x=U\kappa+(T\,\mathcal E\,B(x,x))|_{(0,\infty)}$$
by contraction in a small ball of $H^s(0,\infty)$. The solution $x$ solves (1.1) and is small in $L^\infty$. If $x$ were in $H^1(0,\infty)$, then $B(x,x)\in H^1(0,\infty)$, so $T\mathcal EB(x,x)\in H^1(\mathbb R)$, so $U\kappa\in H^1(0,\infty)$ and $\kappa\in\operatorname{Ran}A_+^{1/2}$: a
contradiction. The energy $\langle Ax,x\rangle$ gives exponential decay and $x\in H^1(t_0,\infty)$ for $t_0>0$ (Lemma 4). Details: Section 8.1.

## 1. Claims

> **Setting.** $\mathbb H$ is a separable real Hilbert space with norm $|\cdot|$, $A$ a bounded self-adjoint operator on $\mathbb H$, $E(\cdot)$ its spectral measure, $\mathbb H_+=E((0,\infty))\mathbb H$, $v_+=E((0,\infty))v$, and $A_+$ the restriction of $A$ to $\mathbb H_+$.
> $\mathcal G$ is a map of class $C^2$ from a ball $\{|u|<r_0\}$ of $\mathbb H$ to $\mathbb H$ with $\mathcal G(0)=0$ and $\|D\mathcal G(0)\|<1$. The equation is
>
> (1.1) $\quad\frac d{dt}(Ax)=-x+\mathcal G(x),\qquad t>0.$
>
> A *solution* is a function $x\in L^2_{loc}((0,\infty);\mathbb H)$ with $|x(t)|<r_0$ for a.e. $t$, $Ax\in H^1_{loc}((0,\infty);\mathbb H)$, that satisfies (1.1) for a.e. $t$. (These are the "weak $L^2_{loc}$ solutions" of Nazarov–Zumbrun.)
> $H^s(0,\infty)=H^s((0,\infty);\mathbb H)$ is the Sobolev(–Slobodeckij) space. For $\frac12<s\le1$ let $\mathcal K_s=\operatorname{Ran}(A_+^{s-1/2})\subset\mathbb H_+$ with the graph norm $|\kappa|_{\mathcal K_s}^2=|\kappa|^2+|A_+^{1/2-s}\kappa|^2$ (a Hilbert space).
>
> **Theorem 1.** Suppose $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$. Then for every $\delta>0$ there is a solution $x\in C([0,\infty);\mathbb H)$ of (1.1) with
> $$|x(t)|\le\delta e^{-ct}\ (t\ge0),\qquad c=\frac{1-\|D\mathcal G(0)\|}{4\|A\|},\qquad\int_0^1|x'(t)|^2dt=\infty .$$
> So $x$ is bounded and exponentially decaying and $x\notin H^1((0,\infty);\mathbb H)$, while $x\in H^1((t_0,\infty);\mathbb H)$ for every $t_0>0$. For every $s\in(\frac12,1)$ one can choose $x\in H^s(0,\infty)$ with $\|x\|_{H^s(0,\infty)}\le\delta$.
>
> **Theorem 2.** Suppose $\sigma(A)\cap(0,\varepsilon)=\varnothing$ for some $\varepsilon>0$. Then there are $\delta>0$ and $C$ such that every solution of (1.1) with $\|x\|_{L^\infty(0,\infty)}\le\delta$ belongs to $H^1((0,\infty);\mathbb H)$ and
> $\|x\|_{H^1(0,\infty)}\le C\|x\|_{L^\infty(0,\infty)}$. (Here it is enough that $\mathcal G$ is $\gamma$-Lipschitz near $0$ with some $\gamma<1$.)
>
> Hence: small bounded solutions outside $H^1(0,\infty)$ exist if and only if $\operatorname{Ran}A_+$ is not closed.
>
> **Theorem 3.** There is $s_0\in(\frac12,1)$, depending only on $\|D\mathcal G(0)\|$, such that the following holds for every $s\in(s_0,1)$. There are $\eta>0$, an open neighbourhood $\mathcal O$ of $0$ in $\mathcal K_s$ and an injective $C^1$ map $\Psi:\mathcal O\to H^s(0,\infty)$,
> $\Psi(0)=0$, which is an immersion and a homeomorphism onto its image, such that
> $$\{x:\ x\text{ solves (1.1)},\ \|x\|_{H^s(0,\infty)}<\eta\}=\Psi(\mathcal O),\qquad \Psi^{-1}(x)=(x-\mathcal G(x))_+(0).$$
> Such a solution belongs to $H^1(0,\infty)$ if and only if $(x-\mathcal G(x))_+(0)\in\operatorname{Ran}(A_+^{1/2})$. If $D\mathcal G(0)=0$ or $A\ge0$, then $s_0=\frac12$ is allowed.
>
> **Theorem 3⁺ (all $s\in(\frac12,1)$, all $\|D\mathcal G(0)\|<1$).** Let $\frac12<s<1$, $L=D\mathcal G(0)$, and let $\mathcal S_s$ be the space of all $h\in H^s(0,\infty)$ with $(Ah)'=-h+Lh$. Then $\mathcal S_s$ is a closed subspace of $H^s(0,\infty)$, isomorphic to $\mathcal K_s$, and there
> is a $C^1$ diffeomorphism $\Xi$ of a neighbourhood $\mathcal V$ of $0$ in $H^s(0,\infty)$ onto another one, $\Xi(0)=0$, $D\Xi(0)=I$, such that $x\in\mathcal V$ solves (1.1) if and only if $\Xi(x)\in\mathcal S_s$, and $x\in\mathcal V$ is in $H^1(0,\infty)$ if and only if $\Xi(x)$ is. If
> $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$, then the solutions $x\in\mathcal V$ with $x\notin H^1(0,\infty)$ are dense in the set of all solutions $x\in\mathcal V$ (in the norm of $H^s$).
>
> **Corollary 4 (the form of Pogan–Zumbrun; steady Boltzmann equation).** (a) Let $\Gamma,\mathsf E$ be bounded self-adjoint operators on $\mathbb X$, $\mathsf E\le-\nu I$ with $\nu>0$, $D$ bounded bilinear, and suppose $\sigma(\Gamma)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$.
> Then $(\Gamma u)'=\mathsf Eu+D(u,u)$ has solutions $u\in C([0,\infty);\mathbb X)$ ($\Gamma u\in H^1(0,\infty)$, equation a.e.), arbitrarily small in $L^\infty$, exponentially decaying, with $u\notin H^1(0,\infty)$. (b) Let $(Au)_\tau=Q(u)$ satisfy (H1), (H3), (H4), (H5) of [PZ1], and let $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every
> $\varepsilon>0$ (true for the steady Boltzmann equation with hard spheres in the formulation of [PZ1], where $A$ is multiplication by $\xi_1/\langle\xi\rangle$ and $\sigma(A)=[-1,1]$). Then near each equilibrium $u^+$ as in (H3) there are solutions on $(0,\infty)$ with
> $|u(\tau)-u^+|\le\delta e^{-c\tau}$, $\delta$ arbitrarily small, $c>0$ fixed, and $u-u^+\notin H^1(0,\infty)$.

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem 1, bilinear case | [proved], self-contained | 8.1 with Lemmas 1–4 |
| Theorem 1, general case | [proved], two independent proofs | 8.2–8.3 (Lemmas 1–5, Propositions 6, 7); again from Theorem 3 in 9.5 |
| Theorem 2 | [proved] | Section 6 |
| Theorem 3 with $s_0<1$; $s_0=\frac12$ if $D\mathcal G(0)=0$ | [proved] | Section 9 |
| Theorem 3 with $s_0=\frac12$ if $A\ge0$ | [proved] | 10.2 |
| Theorem 3⁺ | [proved] | 8.2, 10.1 |
| Corollary 4 | [proved]; part (b) uses the reduction of [PZ1, Section 4], checked in Section 11 | Section 11 |
| $x\in C^\infty(0,\infty)$ if $\mathcal G=B(x,x)$ | [proved] from [NZ, Theorem 1.3], cited | 10.4 |
| Is $s_0>\frac12$ really necessary for some indefinite $A$ and $D\mathcal G(0)\ne0$? | not decided, not claimed | 13.4 |
| Numerical sanity check | [numerical] | Section 16 |

## 3. Notation and function spaces

**3.1 Conventions.** We may assume $A\ne0$ (if $A=0$, (1.1) reads $x=\mathcal G(x)$ and the only small solution is $0$). Put $\alpha=\|A\|$, $\mathbb H_0=\ker A$, $\mathbb H_-=E((-\infty,0))\mathbb H$, $v=v_++v_0+v_-$. $A_+$ is injective on $\mathbb H_+$, and $A_+^\beta$, $\beta\in\mathbb R$, is
defined by the spectral calculus; $A_-$ is the restriction of $A$ to $\mathbb H_-$. $\mu_v(\cdot)=\langle E(\cdot)v,v\rangle$. For $n\ge1$ let $P_n=E(\{0\}\cup\{|a|\ge\frac1n\})$. These projections commute with $A$, $P_n\to I$ strongly, and $A$ has a bounded inverse on the range of
$E(\{|a|\ge\frac1n\})$. When the Fourier transform is used, $\mathbb H$ is replaced by its complexification; all operators below map real functions to real functions. $L=D\mathcal G(0)$, $q=\|L\|<1$, $N=\mathcal G-L$. $C$ denotes constants that depend only on $s$, $\alpha$, $q$.

**3.2 Spaces.** Let $J=(0,\infty)$ or $J=\mathbb R$. $\|\cdot\|$ is the norm of $L^2(J)=L^2(J;\mathbb H)$. For $0<s<1$
$$[f]_{s,J}^2=\int_J\int_J\frac{|f(t)-f(\tau)|^2}{|t-\tau|^{1+2s}}\,dt\,d\tau,\qquad\|f\|_{s,J}^2=\|f\|^2+[f]_{s,J}^2,\qquad H^s(J)=\{f\in L^2(J):[f]_{s,J}<\infty\}.$$
$H^1(J)$ is the usual space, $[f]_{1,J}=\|f'\|$, $\|f\|^2_{1,J}=\|f\|^2+\|f'\|^2$. For $\frac12<s\le1$ we write $X_s=H^s((0,\infty);\mathbb H)$, $\|\cdot\|_s$, $[\cdot]_s$. $\mathcal Ef(t)=f(|t|)$, $t\in\mathbb R$, is the even reflection of a function on $(0,\infty)$; $1_+f$ is the extension of $f$ by $0$.
The Fourier transform is unitary on $L^2(\mathbb R)$.

**(F1)** For $0<s<1$: $[F]_{s,\mathbb R}^2=c(s)\int|\omega|^{2s}|\hat F(\omega)|^2d\omega$ with $0<c(s)<\infty$. (Plancherel for $F(\cdot+h)-F$, then integrate against $|h|^{-1-2s}dh$.)

**(F2)** For $0<s<1$: $[\mathcal Ef]_{s,\mathbb R}^2=2[f]_s^2+2\int_0^\infty\!\!\int_0^\infty|f(t)-f(\tau)|^2(t+\tau)^{-1-2s}dtd\tau\le4[f]_s^2$, because $t+\tau\ge|t-\tau|$. For $f\in H^1(0,\infty)$, $\mathcal Ef\in H^1(\mathbb R)$ and $\|(\mathcal Ef)'\|^2=2\|f'\|^2$. So $\|\mathcal Ef\|_{s,\mathbb R}\le2\|f\|_s$ for $0<s\le1$.

**(F3)** Let $\frac12<s\le1$. Every $f\in X_s$ has a continuous representative (always used below), $f(t)\to0$ as $t\to\infty$, and
$$\|f\|_\infty\le C_s\|f\|_s,\qquad|f(t)-f(\tau)|\le C_s[f]_s|t-\tau|^{s-1/2}\quad(t,\tau\ge0).$$
Proof: let $F=\mathcal Ef$. $\int|\hat F|\le(\int(1+|\omega|^{2s})^{-1}d\omega)^{1/2}(\int(1+|\omega|^{2s})|\hat F|^2d\omega)^{1/2}<\infty$, so $F\in C_0(\mathbb R)$ with the first bound; and
$|F(t)-F(\tau)|\le(2\pi)^{-1/2}(\int|e^{i\omega(t-\tau)}-1|^2|\omega|^{-2s}d\omega)^{1/2}(\int|\omega|^{2s}|\hat F|^2)^{1/2}$, where the first integral is $C|t-\tau|^{2s-1}$, finite because $\frac12<s<\frac32$.

**(F4)** For $f\in H^1(0,\infty)$ and $0<s<1$: $[f]_s\le C_s\|f\|^{1-s}\|f'\|^s$. (Apply Hölder's inequality to $\int|\omega|^{2s}|\hat F|^2$, $F=\mathcal Ef$, and (F1), (F2).) In particular $X_1\subset X_s$ continuously.

## 4. The linear equation on the line

**Lemma 1.** Let $L\in\mathcal B(\mathbb H)$, $\|L\|\le q<1$. For $\omega\in\mathbb R$ the operator $m_L(\omega)=(i\omega A+I-L)^{-1}$ exists, $\|m_L(\omega)\|\le(1-q)^{-1}$, and $m_L$ is norm-continuous. Let $T_LF$ be the function with $\widehat{T_LF}=m_L\hat F$, $F\in L^2(\mathbb R)$.
(a) $y=T_LF$ is the only $y\in L^2(\mathbb R)$ with $Ay\in H^1(\mathbb R)$ and $(Ay)'+y-Ly=F$.
(b) $\|T_LF\|\le(1-q)^{-1}\|F\|$, $[T_LF]_{s,\mathbb R}\le(1-q)^{-1}[F]_{s,\mathbb R}$ for $0<s<1$, and $\|(T_LF)'\|\le(1-q)^{-1}\|F'\|$ for $F\in H^1(\mathbb R)$.
For $L=0$ we write $T=T_0$; then $q=0$ and all these norms are $\le1$.

*Proof.* $\langle Av,v\rangle$ is real, so $\operatorname{Re}\langle(i\omega A+I-L)v,v\rangle\ge(1-q)|v|^2$, and the same holds for the adjoint $-i\omega A+I-L^*$. So the operator is bijective with the stated bound. Continuity: $m_L(\omega)-m_L(\omega')=i(\omega'-\omega)m_L(\omega)Am_L(\omega')$. (a) $i\omega A\hat y=\hat F-\hat y+L\hat y\in L^2$, which
gives $Ay\in H^1(\mathbb R)$ and the equation; if $F=0$ then $(i\omega A+I-L)\hat y=0$, so $\hat y=0$. (b) Plancherel and (F1). $\square$

**Lemma 2.** Let $F\in L^2(\mathbb R)$ and $y=TF$. Then $y_0=F_0$, and for every $n$
$$P_ny_+(t)=\int_{-\infty}^tA_+^{-1}e^{-(t-\tau)A_+^{-1}}P_nF_+(\tau)\,d\tau,\qquad P_ny_-(t)=\int_t^\infty|A_-|^{-1}e^{-(\tau-t)|A_-|^{-1}}P_nF_-(\tau)\,d\tau.\tag{4.1}$$
Consequently: (a) if $F=0$ on $(-\infty,0)$, then $|A_+^{1/2}y_+(t)|^2\le\frac12\int_0^t|F|^2$ for a.e. $t>0$; (b) if $F=0$ on $(0,\infty)$, then $y_-=y_0=0$ on $(0,\infty)$.

*Proof.* $T$ commutes with the spectral projections of $A$. On $\mathbb H_0$ the equation is $y_0=F_0$. On $P_n\mathbb H_+$ the operator $A_+^{-1}$ is bounded and $\ge\alpha^{-1}$, and $y_n=P_ny_+$ satisfies $y_n'=-A_+^{-1}y_n+A_+^{-1}P_nF_+$. The right side of (4.1) is an $L^2(\mathbb R)$ solution of
this equation (convolution with a kernel of norm $\le ne^{-t/\alpha}$, $t>0$). The difference of two $L^2(\mathbb R)$ solutions is $e^{-tA_+^{-1}}c$, which is in $L^2(\mathbb R)$ only for $c=0$. The case of $\mathbb H_-$ is symmetric. (a) For $v\in\mathbb H_+$
$$\langle A_+^{1/2}P_ny_+(t),v\rangle=\int_0^t\langle F_+(\tau),A_+^{-1/2}e^{-(t-\tau)A_+^{-1}}P_nv\rangle d\tau\le\Big(\int_0^t|F|^2\Big)^{1/2}\Big(\int_{[1/n,\alpha]}\int_0^\infty\frac{e^{-2\sigma/a}}a\,d\sigma\,d\mu_v(a)\Big)^{1/2}\le\Big(\tfrac12\int_0^t|F|^2\Big)^{1/2}|v|.$$
Let $n\to\infty$. (b) is clear from (4.1). $\square$

## 5. Free solutions

For $\kappa\in\mathbb H_+$ let $U\kappa(t)=e^{-tA_+^{-1}}\kappa=\int_{(0,\alpha]}e^{-t/a}dE(a)\kappa$, $t\ge0$. Note $|\kappa|_{\mathcal K_s}^2=\int(1+a^{1-2s})d\mu_\kappa(a)$.

**Lemma 3.** (a) $U\kappa\in C([0,\infty);\mathbb H)\cap L^2(0,\infty)$, $U\kappa(0)=\kappa$, $AU\kappa\in H^1(0,\infty)$, $(AU\kappa)'=-U\kappa$.
(b) Let $\frac12<s\le1$. $U\kappa\in X_s$ if and only if $\kappa\in\mathcal K_s$, and then $C^{-1}|\kappa|_{\mathcal K_s}\le\|U\kappa\|_s\le C|\kappa|_{\mathcal K_s}$. Moreover $\|(U\kappa)'\|^2=\frac12|A_+^{-1/2}\kappa|^2$ for $\kappa\in\mathcal K_1$.
(c) If $u\in C([0,\infty);\mathbb H)\cap L^2(0,\infty)$, $Au\in H^1_{loc}(0,\infty)$ and $(Au)'=-u$, then $u=U(u_+(0))$.
(d) For $g\in\mathbb H_+$ let $u_g(t)=A_+^{-1/2}e^{-tA_+^{-1}}g$, $t>0$. Then $\|u_g\|^2=\frac12|g|^2$, $Au_g\in H^1(0,\infty)$, $(Au_g)'=-u_g$, and $A_+^{1/2}u_g(t)\to g$ as $t\to0$.
(e) If $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$, there is $\kappa\in\bigcap_{1/2<s<1}\mathcal K_s$ with $\kappa\notin\mathcal K_1$.

*Proof.* (a) Continuity: dominated convergence. $\|U\kappa\|^2=\int\int_0^\infty e^{-2t/a}dt\,d\mu_\kappa=\frac12\int a\,d\mu_\kappa\le\frac\alpha2|\kappa|^2$. Since $|a(e^{-(t+h)/a}-e^{-t/a})/h|\le1$ for $h>0$, dominated convergence gives $(AU\kappa)'=-U\kappa$.
(b) Let $s<1$. By Tonelli's theorem and the substitution $t=at'$, $\tau=a\tau'$,
$$[U\kappa]_s^2=\int\Big(\int_0^\infty\!\!\int_0^\infty\frac{|e^{-t/a}-e^{-\tau/a}|^2}{|t-\tau|^{1+2s}}dtd\tau\Big)d\mu_\kappa(a)=\theta_s\int a^{1-2s}d\mu_\kappa(a),\qquad\theta_s=[e^{-t}]^2_{s}\in(0,\infty)$$
($\theta_s<\infty$ by (F4)). For $s=1$, $\|(U\kappa)'\|^2=\int\int_0^\infty a^{-2}e^{-2t/a}dtd\mu_\kappa=\frac12\int a^{-1}d\mu_\kappa$ (if one side is finite, so is the other). Finally $a\le\alpha$ gives $|\kappa|^2\le\alpha^{2s-1}\int a^{1-2s}d\mu_\kappa$.
(c) $u_0=-(A u_0)'=0$. On $P_n\mathbb H_-$: $P_nu_-'=|A_-|^{-1}P_nu_-$, so $P_nu_-=e^{t|A_-|^{-1}}c$, which is in $L^2(0,\infty)$ only if $c=0$. On $P_n\mathbb H_+$: $P_nu_+'=-A_+^{-1}P_nu_+$, so $P_nu_+(t)=e^{-tA_+^{-1}}P_nu_+(0)$. Let $n\to\infty$.
(d) $\int_0^\infty\int a^{-1}e^{-2t/a}d\mu_gdt=\frac12|g|^2$; $Au_g=A_+^{1/2}e^{-tA_+^{-1}}g$ has the derivative $-u_g$ for $t>0$; $A_+^{1/2}u_g=Ug\to g$.
(e) Choose $a_n\in\sigma(A)\cap(0,1)$ with $a_{n+1}<a_n/4$. The intervals $I_n=(\frac{a_n}2,\frac{3a_n}2)$ are disjoint and $E(I_n)\ne0$. Let $e_n\in E(I_n)\mathbb H$ be unit vectors and $\kappa=\sum a_n^{1/2}e_n$. Then $|\kappa|^2=\sum a_n<\infty$, $|A_+^{1/2-s}\kappa|^2\le C\sum a_n\cdot a_n^{1-2s}=C\sum a_n^{2-2s}<\infty$ for
$s<1$, and $|A_+^{-1/2}\kappa|^2\ge\sum a_n\cdot\frac2{3a_n}=\infty$. $\square$

## 6. A priori estimates; proof of Theorem 2

**Lemma 4.** Let $0\le\gamma<1$. Let $x\in L^2_{loc}((0,\infty);\mathbb H)$, $Ax\in H^1_{loc}((0,\infty);\mathbb H)$ and $(Ax)'=-x+g$ a.e., where $|g(t)|\le\gamma|x(t)|$ and $|g(t)-g(t')|\le\gamma|x(t)-x(t')|$ for all $t,t'$ outside a null set. Put $c_0=2(1-\gamma)/\alpha$.
(i) If $x\in L^\infty(0,\infty)$, then $\int_t^\infty|x|^2\le\frac\alpha{2(1-\gamma)}\|x\|_\infty^2e^{-c_0t}$ for all $t\ge0$. In particular $x\in L^2(0,\infty)$.
(ii) If $x\in L^\infty(0,\infty)$, then $x\in H^1(t,\infty)$ for every $t>0$ and $\int_t^\infty|x'|^2\le\frac{(1+\gamma)^2}{4(1-\gamma)^2}\frac{\|x\|_\infty^2}t$.
(iii) If $x\in L^2(0,\infty)$ (and $x$ is not assumed to be bounded), then $\int_t^\infty|x'|^2\le\frac{(1+\gamma)^2}{4(1-\gamma)^2}\frac{\|x\|^2}{t^2}$ for every $t>0$.
(iv) If $x\in L^\infty(0,\infty)$, then $|x(t)|\le C_1\|x\|_\infty e^{-c_0t/4}$ for all $t>0$, with $C_1$ depending only on $\alpha,\gamma$.
(v) If $x\in L^\infty(0,\infty)$ and $\sigma(A)\cap(0,\varepsilon)=\varnothing$, $\varepsilon>0$, then $x\in H^1(0,\infty)$ and $\int_0^\infty|x'|^2\le\frac{(1+\gamma)^2}{2(1-\gamma)\varepsilon}\|x\|_\infty^2$.

*Proof.* **Energy identity** ([NZ, Lemma 2.3]). If $z\in L^2_{loc}$ and $Az\in H^1_{loc}$ on an open interval, then $\langle Az,z\rangle$ has an absolutely continuous representative and $\frac d{dt}\langle Az,z\rangle=2\langle(Az)',z\rangle$ a.e. Indeed, for mollifications $z_\epsilon$ we have
$\frac d{dt}\langle Az_\epsilon,z_\epsilon\rangle=2\langle Az_\epsilon',z_\epsilon\rangle=2\langle((Az)')_\epsilon,z_\epsilon\rangle$ ($A$ is self-adjoint), and both sides converge in $L^1_{loc}$.

(i) Let $\varphi=\langle Ax,x\rangle$. Then $\varphi'=2\langle-x+g,x\rangle\le-2(1-\gamma)|x|^2\le-c_0|\varphi|$, because $|\varphi|\le\alpha|x|^2$. So $\varphi$ is nonincreasing. If $\varphi(t_1)<0$, then $\varphi<0$ and $\varphi'\le c_0\varphi$ on $(t_1,\infty)$, so $\varphi(t)\le\varphi(t_1)e^{c_0(t-t_1)}\to-\infty$, which contradicts
$|\varphi|\le\alpha\|x\|_\infty^2$. So $\varphi\ge0$, $\varphi'\le-c_0\varphi$, and $\varphi(t)\le e^{-c_0(t-t')}\alpha\|x\|_\infty^2$ for $0<t'<t$; let $t'\to0$. Finally $2(1-\gamma)\int_t^{t_2}|x|^2\le\varphi(t)-\varphi(t_2)\le\varphi(t)$; let $t_2\to\infty$, and for $t=0$ let $t\to0$.

(ii), (iii) Let $\tau>0$, $z(t)=\tau^{-1}(x(t+\tau)-x(t))$. In both cases $x\in L^2(0,\infty)$, so $z\in L^2(0,\infty)$. We have $(Az)'=-z+k$ with $|k|\le\gamma|z|$ a.e. Let $\psi=\langle Az,z\rangle$; as before $\psi'\le-2(1-\gamma)|z|^2$. $\psi$ is nonincreasing and integrable on $(0,\infty)$, so $\psi\ge0$ and
$\psi(t)\to0$ as $t\to\infty$. Hence, with $I(t)=\int_t^\infty|z|^2$ and $p(t)=|Az(t)|$, for a.e. $t>0$
$$2(1-\gamma)I(t)\le\psi(t)\le p(t)|z(t)|.\tag{6.1}$$
Moreover $Az(t)=\tau^{-1}\int_t^{t+\tau}(-x+g)$, so $p(t)\le(1+\gamma)\tau^{-1}\int_t^{t+\tau}|x|$. Thus $p\le(1+\gamma)\|x\|_\infty$ if $x$ is bounded, and in any case $\int_0^\infty p^2\le(1+\gamma)^2\|x\|^2$ (Jensen and Fubini). Suppose $I(t)>0$. Then $I>0$ on $(0,t]$, so $p>0$ a.e. there by (6.1), and
$-I'=|z|^2\ge4(1-\gamma)^2I^2/p^2$, i.e. $(1/I)'\ge4(1-\gamma)^2p^{-2}$ a.e. on $(0,t)$. Therefore
$$\frac1{I(t)}\ge4(1-\gamma)^2\int_0^t\frac{d\sigma}{p(\sigma)^2}\ge4(1-\gamma)^2\frac{t^2}{\int_0^tp^2},$$
the last step by the Cauchy–Schwarz inequality. In case (ii) $\int_0^tp^2\le t(1+\gamma)^2\|x\|_\infty^2$, in case (iii) $\int_0^tp^2\le(1+\gamma)^2\|x\|^2$. So $\int_t^\infty|z|^2$ is bounded by the right sides in (ii), (iii), uniformly in $\tau>0$. As $\tau\to0^+$, $z\to x'$ in the sense of distributions, so $x'\in L^2(t,\infty)$ with the
same bounds.

(iv) For $t\ge1$, $|x(t)|^2=-2\int_t^\infty\langle x,x'\rangle\le2(\int_t^\infty|x|^2)^{1/2}(\int_t^\infty|x'|^2)^{1/2}\le C\|x\|_\infty^2e^{-c_0t/2}$ by (i) and (ii). For $0<t<1$ use $|x(t)|\le\|x\|_\infty\le e^{c_0/4}\|x\|_\infty e^{-c_0t/4}$ ($x$ is continuous on $(0,\infty)$ by (ii)).

(v) Now $A_+\ge\varepsilon$ on $\mathbb H_+$. With $z$ as above, by (6.1), for a.e. $t>0$,
$$2(1-\gamma)\int_t^\infty|z|^2\le\langle Az,z\rangle(t)\le\langle A_+z_+,z_+\rangle(t)=|A_+^{-1/2}(Az)_+(t)|^2\le\varepsilon^{-1}|Az(t)|^2\le\varepsilon^{-1}(1+\gamma)^2\|x\|_\infty^2 .$$
The right side does not depend on $t$ or $\tau$. Let $t\to0$, then $\tau\to0$. ($x\in L^2(0,\infty)$ by (i).) $\square$

**Proof of Theorem 2.** Let $q<\gamma<1$. By continuity of $D\mathcal G$ there is $\delta\in(0,r_0)$ with $\|D\mathcal G\|\le\gamma$ on $\{|u|\le\delta\}$. If $x$ is a solution with $\|x\|_\infty\le\delta$, then $g=\mathcal G(x)$ satisfies the hypotheses of Lemma 4. By (v) and (i),
$x\in H^1(0,\infty)$ and $\|x\|_{H^1(0,\infty)}\le C\|x\|_\infty$ with $C$ depending on $\alpha,\gamma,\varepsilon$. $\square$

The proof uses only that $\mathcal G$ is $\gamma$-Lipschitz near $0$, $\gamma<1$, and $\mathcal G(0)=0$.

## 7. The superposition operator

Fix $\gamma=\frac{1+q}2$, and then $r\in(0,r_0)$ and $M$ such that $\|D\mathcal G\|\le\gamma$ and $\|D^2\mathcal G\|\le M$ on $B_r=\{|u|<r\}$. This is possible because $D\mathcal G$ and $D^2\mathcal G$ are continuous at $0$. On $B_r$: $|\mathcal G(u)-\mathcal G(v)|\le\gamma|u-v|$, $\|DN(u)\|\le M|u|$, $|N(u)-N(v)|\le M\max(|u|,|v|)|u-v|$.
For $\frac12<s\le1$ let $\mathcal U_s=\{x\in X_s:\|x\|_\infty<r\}$, an open subset of $X_s$ by (F3).

**Lemma 5.** Let $\frac12<s<1$. (a) $\mathcal N(x)=N\circ x$ is a $C^1$ map from $\mathcal U_s$ to $X_s$, $D\mathcal N(x)h=DN(x)h$, $\mathcal N(0)=0$, $D\mathcal N(0)=0$, and $\|\mathcal N(x)\|_s\le M\|x\|_\infty\|x\|_s$.
(b) If $x\in\mathcal U_1$, then $\mathcal G\circ x,N\circ x\in H^1(0,\infty)$, $|(\mathcal G\circ x)'|\le\gamma|x'|$ and $|(N\circ x)'|\le M\|x\|_\infty|x'|$ a.e.

*Proof.* (b) is the chain rule. (a) The bound for $\|\mathcal N(x)\|_s$ follows from the bound for $N(u)-N(v)$. We use the following elementary remark. If $\Phi:[0,\infty)\to\mathcal B(\mathbb H)$ is continuous and bounded and $h\in X_s$, then
$|\Phi(t)h(t)-\Phi(\tau)h(\tau)|\le\|\Phi\|_\infty|h(t)-h(\tau)|+\|\Phi(t)-\Phi(\tau)\|\|h\|_\infty$, so
$$\|\Phi h\|_s\le2\|\Phi\|_\infty\|h\|_s+2\|h\|_\infty\Big(\iint\frac{\|\Phi(t)-\Phi(\tau)\|^2}{|t-\tau|^{1+2s}}dtd\tau\Big)^{1/2}.\tag{7.1}$$
With $\Phi=DN(x)$ this gives $\|DN(x)h\|_s\le C M\|x\|_s\|h\|_s$, so $h\mapsto DN(x)h$ is a bounded operator on $X_s$.

Let $x\in\mathcal U_s$. The closed convex hull $\mathsf K$ of $\{x(t):t\ge0\}\cup\{0\}$ is compact, since $x$ is continuous and $x(t)\to0$, and $\mathsf K\subset B_r$. $D^2N$ is continuous, so
$\varpi(\rho)=\sup\{\|D^2N(u)-D^2N(v)\|:u\in\mathsf K,\ v\in B_r,\ |u-v|\le\rho\}\to0$ as $\rho\to0$. Let $k\in X_s$ with $x+k\in\mathcal U_s$ and $\Phi(t)=DN(x(t)+k(t))-DN(x(t))$. Then $\|\Phi\|_\infty\le M\|k\|_\infty$, and with $\Delta x=x(t)-x(\tau)$, $\Delta k=k(t)-k(\tau)$
$$\Phi(t)-\Phi(\tau)=\int_0^1\big[D^2N(x(\tau)+k(\tau)+\eta(\Delta x+\Delta k))-D^2N(x(\tau)+\eta\Delta x)\big](\Delta x,\cdot)\,d\eta+\int_0^1D^2N(x(\tau)+k(\tau)+\eta(\Delta x+\Delta k))(\Delta k,\cdot)\,d\eta .$$
In the first integral $x(\tau)+\eta\Delta x\in\mathsf K$, and the two arguments differ by $(1-\eta)k(\tau)+\eta k(t)$. So
$$\|\Phi(t)-\Phi(\tau)\|\le\varpi(\|k\|_\infty)|\Delta x|+M|\Delta k|.$$
By (7.1), $\|\Phi h\|_s\le C\|h\|_s\big(M\|k\|_s+\varpi(C\|k\|_s)[x]_s\big)$ for all $h\in X_s$. (7.2)
This says that $x\mapsto DN(x)\in\mathcal B(X_s)$ is continuous on $\mathcal U_s$. Applied with $\theta k$ in place of $k$, $0\le\theta\le1$, and $h=k$, it gives
$$\|\mathcal N(x+k)-\mathcal N(x)-DN(x)k\|_s=\Big\|\int_0^1[DN(x+\theta k)-DN(x)]k\,d\theta\Big\|_s\le C\|k\|_s\big(M\|k\|_s+\varpi(C\|k\|_s)[x]_s\big)=o(\|k\|_s)$$
($\varpi$ is nondecreasing; the norm of the integral is at most the integral of the norms, by Minkowski's inequality). So $\mathcal N$ is $C^1$ with the stated derivative. $\square$

For $\mathcal G(x)=B(x,x)$ the map $\mathcal N$ is a continuous quadratic polynomial on $X_s$ and Lemma 5 is trivial.

## 8. Proof of Theorem 1

For $\frac12<s\le1$ and $f\in X_s$ let $\mathsf V_Lf=(T_L\mathcal Ef)|_{(0,\infty)}$. By Lemma 1 and (F2)
$$\|\mathsf V_Lf\|_s\le2(1-q)^{-1}\|f\|_s\quad(\tfrac12<s\le1),\qquad A\mathsf V_Lf\in H^1(0,\infty),\quad(A\mathsf V_Lf)'=-\mathsf V_Lf+L\mathsf V_Lf+f\ \text{ on }(0,\infty).\tag{8.1}$$
In particular $\mathsf V_L$ maps $H^1(0,\infty)$ to itself.

**8.1 The case $\mathcal G(x)=B(x,x)$.** Let $|B(u,v)|\le b|u||v|$, $L=0$, $\frac12<s<1$. From $|B(u(t),v(t))-B(u(\tau),v(\tau))|\le b\|u\|_\infty|v(t)-v(\tau)|+b\|v\|_\infty|u(t)-u(\tau)|$ and (F3) we get $\|B(u,v)\|_s\le2bC_s\|u\|_s\|v\|_s$. Let $\kappa\in\mathcal K_s\setminus\mathcal K_1$
(Lemma 3(e)), multiplied by a small number such that $\|U\kappa\|_s\le\eta$, where $32bC_s\eta\le1$. On the ball $\{\|x\|_s\le2\eta\}$ of $X_s$ consider $\Theta(x)=U\kappa+\mathsf V_0B(x,x)$. By (8.1)
$$\|\mathsf V_0B(x,x)\|_s\le2\cdot2bC_s(2\eta)^2\le\eta,\qquad\|\Theta(x)-\Theta(y)\|_s\le2\cdot2bC_s(\|x\|_s+\|y\|_s)\|x-y\|_s\le16bC_s\eta\|x-y\|_s\le\tfrac12\|x-y\|_s .$$
So $\Theta$ has a fixed point $x$, $\|x\|_s\le2\eta$. By Lemma 3(a) and (8.1), $Ax\in H^1(0,\infty)$ and $(Ax)'=-U\kappa-\mathsf V_0B(x,x)+B(x,x)=-x+B(x,x)$. So $x$ is a solution, continuous on $[0,\infty)$, with $\|x\|_\infty\le2C_s\eta$.

$x\notin H^1(0,\infty)$: otherwise $B(x,x)\in H^1(0,\infty)$, hence $\mathsf V_0B(x,x)\in H^1(0,\infty)$ and $U\kappa=x-\mathsf V_0B(x,x)\in H^1(0,\infty)$, i.e. $\kappa\in\mathcal K_1$ by Lemma 3(b), a contradiction. The rest (decay, $H^1(t_0,\infty)$) is in 8.3.

**8.2 The general case.** Let $X_0=L^2(0,\infty)$. For $s\in\{0\}\cup(\frac12,1]$ let
$$\mathcal S_s=\{h\in X_s:\ Ah\in H^1(0,\infty),\ (Ah)'=-h+Lh\}.$$
This is a closed subspace of $X_s$: if $h_n\to h$ in $X_s$, then $Ah_n\to Ah$ and $(Ah_n)'\to-h+Lh$ in $L^2(0,\infty)$. Clearly $\mathcal S_1\subset\mathcal S_s\subset\mathcal S_0$.

**Proposition 6.** Let $\frac12<s<1$ and $\Xi(x)=x-\mathsf V_L\mathcal N(x)$, $x\in\mathcal U_s$. (a) $x\in\mathcal U_s$ is a solution of (1.1) if and only if $\Xi(x)\in\mathcal S_s$. (b) $\Xi:\mathcal U_s\to X_s$ is $C^1$, $\Xi(0)=0$, $D\Xi(0)=I$. So there are open neighbourhoods $\mathcal V\subset\mathcal U_s$ and
$\mathcal W$ of $0$ in $X_s$ such that $\Xi:\mathcal V\to\mathcal W$ is a $C^1$ diffeomorphism. (c) If $x\in\mathcal U_s\cap H^1(0,\infty)$, then $\Xi(x)\in H^1(0,\infty)$.

*Proof.* (a) Let $y=\mathsf V_L\mathcal N(x)\in X_s$. By (8.1), $Ay\in H^1(0,\infty)$ and $(Ay)'=-y+Ly+N(x)$. Hence $(Ax)'=-x+Lx+N(x)$ holds if and only if $h=x-y$ satisfies $(Ah)'=-h+Lh$. (If $x\in\mathcal U_s$ is a solution, then $(Ax)'=-x+\mathcal G(x)\in L^2(0,\infty)$, so $Ax\in H^1(0,\infty)$.) (b) Lemma 5(a), (8.1)
and the inverse function theorem. (c) Lemma 5(b) and (8.1) with $s=1$. $\square$

**Proposition 7.** If $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$, then $\mathcal S_s\not\subset H^1(0,\infty)$ for every $s\in(\frac12,1)$.

*Proof.* If $L=0$, take $h=U\kappa$ with $\kappa$ from Lemma 3(e). In general, suppose that $\mathcal S_s\subset H^1(0,\infty)$. Then $\mathcal S_s=\mathcal S_1$. Both are Banach spaces with their norms $\|\cdot\|_s$, $\|\cdot\|_1$, and the identity $(\mathcal S_1,\|\cdot\|_1)\to(\mathcal S_s,\|\cdot\|_s)$ is continuous by (F4) and
bijective. By the open mapping theorem $\|h\|_1\le C'\|h\|_s$ for $h\in\mathcal S_1$. By (F4), $\|h\|_1\le C''(\|h\|+\|h\|^{1-s}\|h\|_1^s)$; for $\|h\|_1=1$ this bounds $\|h\|$ from below, so by homogeneity
$$\|h\|_1\le C_3\|h\|\qquad\text{for all }h\in\mathcal S_1.\tag{8.2}$$
Let $g\in\mathbb H_+$ be arbitrary. *There is $h\in\mathcal S_0$ with $A_+^{1/2}h_+(t)\to g$ as $t\to0$ along a set of full measure.* Indeed, let $\mathcal T_+f=(T1_+f)|_{(0,\infty)}$, a contraction on $L^2(0,\infty)$. Since $\|\mathcal T_+L\|\le q<1$, there is $h\in L^2(0,\infty)$ with
$h=u_g+\mathcal T_+(Lh)$, $u_g$ from Lemma 3(d). By Lemma 3(d) and Lemma 1(a), $Ah\in H^1(0,\infty)$ and $(Ah)'=-u_g-\mathcal T_+(Lh)+Lh=-h+Lh$. By Lemma 3(d), $A_+^{1/2}u_g(t)\to g$; by Lemma 2(a), $|A_+^{1/2}(\mathcal T_+Lh)_+(t)|^2\le\frac12\int_0^t|Lh|^2\to0$.

By Lemma 4(iii), applied to $x=h$, $g=Lh$, $\gamma=q$, the translates $h_\tau=h(\cdot+\tau)$, $\tau>0$, are in $\mathcal S_1$. By (8.2), $\int_\tau^\infty|h'|^2\le\|h_\tau\|_1^2\le C_3^2\|h_\tau\|^2\le C_3^2\|h\|^2$ for all $\tau>0$. Hence $h\in H^1(0,\infty)$, $h$ is continuous on $[0,\infty)$, and $g=\lim A_+^{1/2}h_+(t)=A_+^{1/2}h_+(0)$.
So $\operatorname{Ran}A_+^{1/2}=\mathbb H_+$. Since $A_+^{1/2}$ is injective on $\mathbb H_+$, it has a bounded inverse, and so has $A_+$. Then $\sigma(A)\cap(0,\varepsilon)=\varnothing$ for some $\varepsilon>0$, a contradiction. $\square$

**8.3 End of the proof of Theorem 1.** Let $\delta>0$ and $s\in(\frac12,1)$. By Proposition 7 there is $h\in\mathcal S_s$, $h\notin H^1(0,\infty)$. For small $\theta>0$ we have $\theta h\in\mathcal W$; let $x_\theta=\Xi^{-1}(\theta h)\in\mathcal V$. By Proposition 6(a) $x_\theta$ is a solution, by (c) $x_\theta\notin H^1(0,\infty)$, and $\|x_\theta\|_s\to0$
as $\theta\to0$. (In the case of 8.1 we can use the solution found there.) $x_\theta\in X_s$ is continuous on $[0,\infty)$, and $\|x_\theta\|_\infty\le C_s\|x_\theta\|_s$. Since $\|x_\theta\|_\infty<r$, $g=\mathcal G(x_\theta)$ satisfies the hypotheses of Lemma 4 with $\gamma=\frac{1+q}2$. By (iv), $|x_\theta(t)|\le C_1\|x_\theta\|_\infty e^{-ct}$ for $t>0$, hence also for
$t=0$, with $c=\frac{c_0}4=\frac{1-\gamma}{2\alpha}=\frac{1-q}{4\alpha}$. Choose $\theta$ with $C_1C_s\|x_\theta\|_s\le\delta$ and $\|x_\theta\|_s\le\delta$. By (ii), $x=x_\theta\in H^1(t_0,\infty)$ for every $t_0>0$. If $\int_0^1|x'|^2$ were finite, then $x\in L^2(0,\infty)$ and $x'\in L^2(0,\infty)$, i.e. $x\in H^1(0,\infty)$, a contradiction. $\square$

## 9. Proof of Theorem 3

**9.1 Lemma 8 (fractional Hardy inequality).** Let $\frac12<s<1$, $f\in X_s$. Then $\int_0^\infty|f(t)-f(0)|^2t^{-2s}dt\le\frac12\big(\frac{2s+1}{2s-1}\big)^2[f]_s^2$.

*Proof.* Let $g=f-f(0)$, $m(t)=\frac1t\int_0^tg$. By Jensen's inequality $|g(t)-m(t)|^2\le\frac1t\int_0^t|g(t)-g(\tau)|^2d\tau$, so, since $t\ge t-\tau$,
$$\int_0^\infty\frac{|g-m|^2}{t^{2s}}dt\le\iint_{0<\tau<t}\frac{|g(t)-g(\tau)|^2}{t^{1+2s}}d\tau dt\le\tfrac12[f]_s^2 .$$
Next $m'=(g-m)/t$. By (F3) $|g(t)|\le Ct^{s-1/2}$, so $|m'(t)|\le Ct^{s-3/2}$ is integrable at $0$, $m(0+)=0$, and $m(t)=\int_0^1t\,m'(\theta t)d\theta$. By Minkowski's inequality
$$\|t^{-s}m\|\le\int_0^1\|t^{1-s}m'(\theta t)\|d\theta=\int_0^1\theta^{s-3/2}d\theta\,\|t^{1-s}m'\|=\frac2{2s-1}\|t^{-s}(g-m)\| .$$
So $\|t^{-s}g\|\le(1+\frac2{2s-1})\|t^{-s}(g-m)\|$. $\square$

**9.2 The solution operator with a prescribed trace.** For $f\in X_s$, $\frac12<s\le1$, let
$$Sf=U(f_+(0))+(T1_+f)|_{(0,\infty)}\in L^2(0,\infty).$$
(This is $T$ applied to the extension of $f$ by the constant $f(0)$ to $t<0$, written without functions that are not in $L^2$.)

**Lemma 9.** Let $\frac12<s\le1$. (a) For $f\in X_s$: $A\,Sf\in H^1(0,\infty)$, $(A\,Sf)'=-Sf+f$. (b) $S$ is a bounded operator on $X_s$, with a norm that depends only on $s$ and $\alpha$, and $(Sf)_+(0)=f_+(0)$. (c) For $f\in H^1(0,\infty)$: $\|(Sf)'\|\le\|f'\|$.
(d) Let $f,x\in X_s$. Then $Ax\in H^1_{loc}(0,\infty)$ and $(Ax)'=-x+f$ if and only if $x=U\kappa+Sf$ with $\kappa=x_+(0)-f_+(0)$; in this case $\kappa\in\mathcal K_s$.

*Proof.* (a) Lemma 3(a) and Lemma 1(a).

(b), $s<1$. Let $y=T\mathcal Ef\in H^s(\mathbb R)$; $\|y\|_{s,\mathbb R}\le2\|f\|_s$. We compare $Sf$ with $y$. On $(0,\infty)$, $T1_+f=y-T(1_{(-\infty,0)}\mathcal Ef)$, and by Lemma 2 the last function has only an $\mathbb H_+$ component there, with
$$P_nT(1_{(-\infty,0)}\mathcal Ef)(t)=\int_{-\infty}^0A_+^{-1}e^{-(t-\tau)A_+^{-1}}P_nf_+(-\tau)d\tau=e^{-tA_+^{-1}}q_n,\qquad q_n=\int_0^\infty A_+^{-1}e^{-\sigma A_+^{-1}}P_nf_+(\sigma)d\sigma .$$
Since $\int_0^\infty A_+^{-1}e^{-\sigma A_+^{-1}}d\sigma=I$ on $P_n\mathbb H_+$, $\rho_n:=P_nf_+(0)-q_n=\int_0^\infty A_+^{-1}e^{-\sigma A_+^{-1}}P_n(f(0)-f(\sigma))_+d\sigma$. For $v\in P_n\mathbb H_+$
$$\langle A_+^{1/2-s}\rho_n,v\rangle=\int_0^\infty\big\langle\sigma^{-s}(f(0)-f(\sigma)),\ \sigma^sA_+^{-1/2-s}e^{-\sigma A_+^{-1}}v\big\rangle d\sigma\le\|\sigma^{-s}(f-f(0))\|\Big(\iint\sigma^{2s}a^{-1-2s}e^{-2\sigma/a}d\sigma\,d\mu_v(a)\Big)^{1/2}\le C[f]_s|v| ,$$
by Lemma 8 and $\int_0^\infty\sigma^{2s}a^{-1-2s}e^{-2\sigma/a}d\sigma=\int_0^\infty\rho^{2s}e^{-2\rho}d\rho$. So $|A_+^{1/2-s}\rho_n|\le C[f]_s$ and $|\rho_n|\le\alpha^{s-1/2}|A_+^{1/2-s}\rho_n|\le C[f]_s$ for all $n$. Since $\rho_n=P_n\rho_m$ for $m\ge n$, $|\rho_m-\rho_n|^2=|\rho_m|^2-|\rho_n|^2$, and the bounded
monotone sequence $|\rho_n|^2$ converges, so $\rho_n\to\rho\in\mathbb H_+$ with $P_n\rho=\rho_n$, $\rho\in\mathcal K_s$ and $|\rho|_{\mathcal K_s}\le C[f]_s$. We have shown $P_nSf=P_nUf_+(0)+P_ny-U(P_nf_+(0)-\rho_n)=P_ny+U\rho_n$ on $(0,\infty)$. Let $n\to\infty$:
$$Sf=(T\mathcal Ef)|_{(0,\infty)}+U\rho,\qquad|\rho|_{\mathcal K_s}\le C[f]_s .\tag{9.1}$$
With Lemma 3(b), $\|Sf\|_s\le C\|f\|_s$. By (4.1), $P_ny_+(0)=q_n$, so $P_n(Sf)_+(0)=q_n+\rho_n=P_nf_+(0)$ for all $n$.

(b), (c), $s=1$. Let $f\in H^1(0,\infty)$, $w=(T1_+(f'))|_{(0,\infty)}$, $\|w\|\le\|f'\|$. We claim $(P_nSf)'=P_nw$ for every $n$; then $(Sf)'=w$. On $\mathbb H_0$: $Sf=f$, $w=f'$. On $P_n\mathbb H_+$: $\zeta=P_n(Sf)_+$ is, by (4.1), the solution of $\zeta'=-A_+^{-1}\zeta+A_+^{-1}P_nf_+$ on $(0,\infty)$, $\zeta(0)=P_nf_+(0)$.
Then $\zeta'\in H^1$, $\zeta'(0)=0$ and $(\zeta')'=-A_+^{-1}\zeta'+A_+^{-1}P_nf_+'$, so $\zeta'(t)=\int_0^tA_+^{-1}e^{-(t-\tau)A_+^{-1}}P_nf_+'(\tau)d\tau=P_nw_+(t)$. On $P_n\mathbb H_-$: $\zeta=P_n(Sf)_-\in L^2(0,\infty)$ solves $\zeta'=-A_-^{-1}\zeta+A_-^{-1}P_nf_-$; so $\zeta'\in L^2(0,\infty)$ solves the same equation with $f'$ in place
of $f$, as does $P_nw_-$, and the difference $e^{t|A_-|^{-1}}c\in L^2(0,\infty)$ is $0$. This proves (c). Moreover $\|Sf\|\le\|f\|+(\alpha/2)^{1/2}|f(0)|$ and $P_n(Sf)_+(0)=P_nf_+(0)$, which gives (b).

(d) If $x=U\kappa+Sf$ with $\kappa\in\mathbb H_+$, then $(Ax)'=-x+f$ by (a) and Lemma 3(a). Conversely let $x\in X_s$ satisfy $(Ax)'=-x+f$. Then $u=x-Sf\in X_s$ is continuous on $[0,\infty)$, $(Au)'=-u$, so $u=U(u_+(0))$ by Lemma 3(c), and $u_+(0)=x_+(0)-f_+(0)=\kappa$ by (b). Since $U\kappa=u\in X_s$,
$\kappa\in\mathcal K_s$ by Lemma 3(b). $\square$

**9.3 Lemma 10 (interpolation).** Let $w$ be a measurable function on $(0,\infty)$ with $w\ge w_0>0$, bounded on bounded sets, and $Z_\sigma=L^2((0,\infty),w^{2\sigma}d\omega;\mathbb H)$. Let $\sigma_0<\sigma_1$, and let $R$ be a linear operator that is bounded on $Z_{\sigma_0}$ with norm $N_0$ and maps $Z_{\sigma_1}$ to
itself with norm $N_1$. Then $R$ maps $Z_\sigma$, $\sigma=(1-\theta)\sigma_0+\theta\sigma_1$, $0<\theta<1$, to itself with norm $\le N_0^{1-\theta}N_1^\theta$.

*Proof* (Stein–Weiss; included for completeness). Complexify. Let $u,v$ be bounded functions with bounded support, and $\zeta(z)=(1-z)\sigma_0+z\sigma_1$. The function $\Phi(z)=\langle R(w^{-\zeta(z)}u),\,w^{\overline{\zeta(z)}}v\rangle_{L^2(d\omega)}$ is continuous and bounded on $0\le\operatorname{Re}z\le1$ and analytic inside, because $w$ is bounded above
and below on the supports. For $\operatorname{Re}z=0$, $|\Phi(z)|\le\|w^{\sigma_0}R(w^{-\zeta(z)}u)\|\|v\|\le N_0\|w^{\sigma_0}w^{-\zeta(z)}u\|\|v\|=N_0\|u\|\|v\|$; for $\operatorname{Re}z=1$, $|\Phi(z)|\le N_1\|u\|\|v\|$. By the three lines theorem $|\Phi(\theta)|\le N_0^{1-\theta}N_1^\theta\|u\|\|v\|$. So $\|w^\sigma R(w^{-\sigma}u)\|\le N_0^{1-\theta}N_1^\theta\|u\|$ for
these $u$. They are dense in $L^2(d\omega)$, and $R$ is continuous on $Z_{\sigma_0}\supset Z_\sigma$, so the bound holds for all $w^{-\sigma}u\in Z_\sigma$. $\square$

**9.4 Lemma 11.** There is $s_0\in(\frac12,1)$, depending only on $q$, such that for every $s\in(s_0,1)$ and every $L\in\mathcal B(\mathbb H)$ with $\|L\|\le q$ the operator $I-SL$ is invertible on $X_s$. ($L$ acts pointwise. For $q=0$ this is trivial for all $s\in(\frac12,1)$.)

*Proof.* *Scaling.* Let $S_A$ be the operator $S$ for $A$ and $D_\lambda f(t)=f(\lambda t)$. If $y=S_Af$ then $(\lambda^{-1}A\,D_\lambda y)'=D_\lambda((Ay)')=-D_\lambda y+D_\lambda f$ and $(D_\lambda y)_+(0)=(D_\lambda f)_+(0)$, so $D_\lambda S_A=S_{A/\lambda}D_\lambda$ by Lemma 9(d). $D_\lambda$ is an isomorphism of $X_s$ that commutes with $L$. So
we may assume $\alpha=\|A\|=1$.

*Norms.* Let $\mathcal C$ be the cosine transform, $\mathcal Cf(\omega)=(2/\pi)^{1/2}\int_0^\infty f(t)\cos(\omega t)dt$, unitary from $L^2(0,\infty)$ to $L^2((0,\infty),d\omega)$; $\widehat{\mathcal Ef}(\omega)=\mathcal Cf(|\omega|)$. For $\mu\in(0,1]$ and $0\le\sigma\le1$ let
$$|f|_{\sigma,\mu}^2=\int_0^\infty(\mu^2+\omega^2)^\sigma|\mathcal Cf(\omega)|^2d\omega .$$
By (F1), (F2), for $0<\sigma<1$ this is finite if and only if $f\in H^\sigma(0,\infty)$, and it is an equivalent norm on this space. For $f\in H^1(0,\infty)$ the sine transform of $f'$ is $-\omega\,\mathcal Cf$, so $|f|_{1,\mu}^2=\mu^2\|f\|^2+\|f'\|^2$, and this is finite exactly for $f\in H^1(0,\infty)$. $L$ commutes with $\mathcal C$, so
$|Lf|_{\sigma,\mu}\le\|L\||f|_{\sigma,\mu}$ for all $\sigma$.

*Endpoint $\sigma=1$.* By Lemma 9(c) $\|(Sf)'\|\le\|f'\|$. Further $\|Sf\|\le\|f\|+2^{-1/2}|f(0)|$ and $|f(0)|^2\le2\|f\|\|f'\|\le\mu^{-1}|f|_{1,\mu}^2$. So $\mu\|Sf\|\le\mu\|f\|+(\mu/2)^{1/2}|f|_{1,\mu}$, and by the triangle inequality in $\mathbb R^2$
$$|Sf|_{1,\mu}\le(1+(\mu/2)^{1/2})|f|_{1,\mu} .$$
*Endpoint $\sigma=\frac34$.* By Lemma 9(b) $|Sf|_{3/4,\mu}\le N_0(\mu)|f|_{3/4,\mu}$, with $N_0(\mu)<\infty$ independent of $A$ ($\|A\|=1$).

*Interpolation.* Choose $\mu\in(0,1]$ with $q_1:=(1+(\mu/2)^{1/2})q<1$. Apply Lemma 10 to $R=\mathcal CS\mathcal C^{-1}$, $w=(\mu^2+\omega^2)^{1/2}$, $\sigma_0=\frac34$, $\sigma_1=1$. For $s=\frac34(1-\theta)+\theta$ the norm of $SL$ on $(X_s,|\cdot|_{s,\mu})$ is at most $q\,N_0(\mu)^{1-\theta}(1+(\mu/2)^{1/2})^\theta$, which tends to $q_1<1$
as $\theta\to1$. So it is $<1$ for $s\in(s_0,1)$ with some $s_0<1$ that depends only on $q$, and $I-SL$ is invertible by the Neumann series. $\square$

**9.5 Proof of Theorem 3.** Let $s\in(s_0,1)$ if $L\ne0$, and $s\in(\frac12,1)$ if $L=0$. Let $\kappa(x)=(x-\mathcal G(x))_+(0)$ for $x\in\mathcal U_s$.

*Reformulation.* By Lemma 5, $\mathcal G\circ x=Lx+\mathcal N(x)\in X_s$ for $x\in\mathcal U_s$. By Lemma 9(d) with $f=\mathcal G\circ x$, for $x\in\mathcal U_s$ and $\kappa\in\mathcal K_s$:
$$x\text{ is a solution of (1.1) and }\kappa(x)=\kappa\iff F(\kappa,x):=x-U\kappa-SLx-S\mathcal N(x)=0,\tag{9.2}$$
and $\kappa(x)\in\mathcal K_s$ for every solution $x\in\mathcal U_s$. (For "$\Leftarrow$": if $F(\kappa,x)=0$, then $x_+(0)=\kappa+(Sf)_+(0)=\kappa+f_+(0)$ by Lemma 9(b).)

*Implicit function theorem.* $F:\mathcal K_s\times\mathcal U_s\to X_s$ is $C^1$ (Lemma 3(b), Lemma 5(a), Lemma 9(b)), $F(0,0)=0$, $D_xF(0,0)=I-SL$ is invertible (Lemma 11). So there are $\varepsilon_1,\varepsilon_2>0$ and a $C^1$ map $\Psi:\{|\kappa|_{\mathcal K_s}<\varepsilon_1\}\to\{\|x\|_s<\varepsilon_2\}\subset\mathcal U_s$, $\Psi(0)=0$, such that for $|\kappa|_{\mathcal K_s}<\varepsilon_1$, $\|x\|_s<\varepsilon_2$
the equation $F(\kappa,x)=0$ is equivalent to $x=\Psi(\kappa)$.

*All small solutions.* If $x\in\mathcal U_s$ is a solution and $\kappa=\kappa(x)$, then $U\kappa=x-S(\mathcal G\circ x)$, so by Lemma 3(b) $|\kappa(x)|_{\mathcal K_s}\le C\|U\kappa\|_s\le C_4\|x\|_s$. Let $\eta=\min\{\varepsilon_2,\varepsilon_1/C_4\}$ and $\mathcal O=\{|\kappa|_{\mathcal K_s}<\varepsilon_1:\|\Psi(\kappa)\|_s<\eta\}$, an open neighbourhood of $0$. If $x$ is a solution with
$\|x\|_s<\eta$, then $|\kappa(x)|_{\mathcal K_s}<\varepsilon_1$ and $x=\Psi(\kappa(x))$, $\kappa(x)\in\mathcal O$. Conversely every $\Psi(\kappa)$, $\kappa\in\mathcal O$, is a solution of norm $<\eta$ with $\kappa(\Psi(\kappa))=\kappa$. This is the asserted description, and $\Psi$ is injective.

*Immersion and homeomorphism.* For $x=\Psi(\kappa)$, $\bar x=\Psi(\bar\kappa)$: $U(\kappa-\bar\kappa)=x-\bar x-S(\mathcal G\circ x-\mathcal G\circ\bar x)$, so $|\kappa-\bar\kappa|_{\mathcal K_s}\le C\|x-\bar x\|_s$ ($\mathcal G\circ{}$ is Lipschitz near $0$ in $X_s$ by Lemma 5, after decreasing $\eta$). So $\Psi^{-1}$ is Lipschitz, and
$\|D\Psi(\kappa)k\|_s\ge C^{-1}|k|_{\mathcal K_s}$. So $D\Psi(\kappa)$ is injective with closed range, and the image is an embedded $C^1$ submanifold of the Hilbert space $X_s$.

*The $H^1$ criterion.* Let $x=\Psi(\kappa)$, $\kappa\in\mathcal O$. If $x\in H^1(0,\infty)$, then $\mathcal G\circ x\in H^1(0,\infty)$ (Lemma 5(b)), $S(\mathcal G\circ x)\in H^1(0,\infty)$ (Lemma 9(b), $s=1$), so $U\kappa\in H^1(0,\infty)$ and $\kappa\in\mathcal K_1$ (Lemma 3(b)).
Conversely let $\kappa\in\mathcal K_1$. Let $|\cdot|_*$ be an equivalent norm on $X_s$ in which $SL$ has norm $q_2<1$ (proof of Lemma 11). After decreasing $\eta$ we may assume that $S(\mathcal G\circ{})$ is a contraction, with constant $q_3<1$, on a ball $\{|x|_*\le\beta\}\subset\mathcal U_s$, that $|U\kappa|_*\le(1-q_3)\beta$ for $\kappa\in\mathcal O$, and that
$\Psi(\mathcal O)$ is contained in this ball. So $x_0=0$, $x_{j+1}=U\kappa+S(\mathcal G\circ x_j)$ stays in the ball and converges in $X_s$ to the fixed point $x=\Psi(\kappa)$. By induction $x_j\in H^1(0,\infty)$, and by Lemma 9(c) and Lemma 5(b)
$$\|x_{j+1}'\|\le\|(U\kappa)'\|+\|(\mathcal G\circ x_j)'\|\le\|(U\kappa)'\|+\gamma\|x_j'\|,\qquad\text{so}\quad\|x_j'\|\le(1-\gamma)^{-1}\|(U\kappa)'\|\ \text{ for all }j .$$
Hence $x\in H^1(0,\infty)$ and, by Lemma 3(b),
$$\|x'\|\le\frac{|A_+^{-1/2}\kappa|}{\sqrt2(1-\gamma)} .\tag{9.3}$$
This proves Theorem 3 for $s\in(s_0,1)$, and for all $s\in(\frac12,1)$ if $D\mathcal G(0)=0$. The case $A\ge0$ is in 10.2. $\square$

**Second proof of Theorem 1.** Let $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for all $\varepsilon>0$, $s\in(s_0,1)$, $\kappa$ from Lemma 3(e). For small $\theta>0$, $x=\Psi(\theta\kappa)$ is a solution, small in $X_s$, and $x\notin H^1(0,\infty)$ by the $H^1$ criterion. Continue as in 8.3.

## 10. Complements

**10.1 Proof of Theorem 3⁺.** The statements about $\Xi$ and $\mathcal S_s$ are Proposition 6. *$H^1$ regularity.* If $x\in\mathcal V\cap H^1(0,\infty)$, then $\Xi(x)\in H^1(0,\infty)$ by Proposition 6(c). Conversely, choose $\beta>0$ so small that $\mathsf V_L\mathcal N$ has the Lipschitz constant
$\le\frac12$ on the ball $\{\|x\|_s\le\beta\}\subset\mathcal U_s$ (Lemma 5(a)) and that $2(1-q)^{-1}MC_s\beta\le\frac12$, and make $\mathcal V$ so small that $\mathcal V\subset\{\|x\|_s\le\beta\}$ and $\|\Xi(x)\|_s\le\frac\beta2$ on $\mathcal V$. Let $x\in\mathcal V$ and $h=\Xi(x)\in H^1(0,\infty)$. The iteration $x_0=0$,
$x_{j+1}=h+\mathsf V_L\mathcal N(x_j)$ stays in the ball and converges in $X_s$ to its only fixed point there, which is $x$. By (8.1) with $s=1$ and Lemma 5(b), $\|x_{j+1}\|_1\le\|h\|_1+2(1-q)^{-1}M\|x_j\|_\infty\|x_j\|_1\le\|h\|_1+\frac12\|x_j\|_1$, so $\|x_j\|_1\le2\|h\|_1$ for all $j$ and $x\in H^1(0,\infty)$.
*Density.* By Proposition 7 $\mathcal S_s\cap H^1(0,\infty)$ is a proper linear subspace of $\mathcal S_s$, so its complement is dense in $\mathcal S_s$; if $\Xi(x)\notin H^1(0,\infty)$, then $x\notin H^1(0,\infty)$ by Proposition
6(c); and $\Xi^{-1}$ is continuous. *Isomorphism.* On $H^s(\mathbb R)$ use the Hilbert norm $\|F\|_{(s)}^2=\int(1+|\omega|^{2s})|\hat F|^2d\omega$. Let $\mathcal Z=\{F\in H^s(\mathbb R):F=0\text{ on }(0,\infty)\}$ and let $\Pi$ be the orthogonal projection onto $\mathcal Z^\perp$. For $f\in X_s$ let $\mathcal E_sf=\Pi F$, where $F$ is any
extension of $f$; this is the extension of minimal norm, and $\|f\|_{(s)}:=\|\mathcal E_sf\|_{(s)}$ is an equivalent norm on $X_s$. If $M\in\mathcal B(\mathbb H)$, then $M$ and $M^*$ map $\mathcal Z$ to $\mathcal Z$, so $M$ maps $\mathcal Z^\perp$ to $\mathcal Z^\perp$, and $\mathcal E_sMf=M\mathcal E_sf$. Let $\mathsf V'f=(T\mathcal E_sf)|_{(0,\infty)}$. Then
$\|\mathsf V'Lf\|_{(s)}\le\|T\mathcal E_sLf\|_{(s)}\le\|L\mathcal E_sf\|_{(s)}\le q\|f\|_{(s)}$, so $I-\mathsf V'L$ is invertible on $X_s$, for every $s\in(\frac12,1)$. For $h\in X_s$: $h\in\mathcal S_s$ if and only if $h-\mathsf V'Lh$ is a free solution (Lemma 1(a)), i.e. $h-\mathsf V'Lh=U\kappa$ with $\kappa\in\mathcal K_s$ (Lemma 3(b),(c)). So
$\kappa\mapsto(I-\mathsf V'L)^{-1}U\kappa$ is an isomorphism of $\mathcal K_s$ onto $\mathcal S_s$. $\square$

**10.2 The case $A\ge0$: $s_0=\frac12$ in Theorem 3.** By 9.5 it is enough to find, for each $s\in(\frac12,1)$ and $\epsilon>0$, an equivalent norm on $X_s$ in which $\|Lf\|_*\le\|L\|\|f\|_*$ for all $L\in\mathcal B(\mathbb H)$ and $\|Sf\|_*\le(1+\epsilon)\|f\|_*$. For $f\in X_s$ let $f^\circ=(f-f(0))1_{(0,\infty)}$ on $\mathbb R$. We have
$[f^\circ]_{s,\mathbb R}^2=[f]_s^2+\frac1s\int_0^\infty|f(t)-f(0)|^2t^{-2s}dt$, so by Lemma 8 $[f]_s\le[f^\circ]_{s,\mathbb R}\le C[f]_s$. Let $A\ge0$ and $y=Sf$. Then $y(0)=f(0)$ (Lemma 9(b) on $\mathbb H_+$; $y_0=f_0$ on $\mathbb H_0$). Hence $y^\circ$ is continuous on $\mathbb R$, and $(Ay^\circ)'+y^\circ=f^\circ$ on $\mathbb R$ in the sense of
distributions. For $h>0$ the differences $\Delta_hy^\circ=y^\circ(\cdot+h)-y^\circ$ and $\Delta_hf^\circ$ are in $L^2(\mathbb R)$ (they vanish for $t<-h$, are bounded, and are differences of $L^2$ functions for $t>0$), and $(A\Delta_hy^\circ)'+\Delta_hy^\circ=\Delta_hf^\circ$. By Lemma 1, $\Delta_hy^\circ=T\Delta_hf^\circ$ and $\|\Delta_hy^\circ\|\le\|\Delta_hf^\circ\|$.
Integrating $\|\Delta_h\cdot\|^2$ against $2h^{-1-2s}dh$ gives $[y^\circ]_{s,\mathbb R}\le[f^\circ]_{s,\mathbb R}$. Let $\|f\|_*^2=[f^\circ]_{s,\mathbb R}^2+\mu^{2s}\|f\|^2$. $L$ acts as required. $\|Sf\|\le\|f\|+(\alpha/2)^{1/2}|f(0)|$, and $|f(0)|\le C\|f\|^{1-1/(2s)}[f]_s^{1/(2s)}$ by scaling in (F3), so
$\mu^s|f(0)|\le C\mu^{1/2}\|f\|_*$. Hence $\|Sf\|_*\le(1+C\mu^{1/2})\|f\|_*$; take $\mu$ small. $\square$

**10.3 Finite but arbitrarily large $H^1$ norm.** Let $s\in(s_0,1)$, $\kappa\in\mathcal O\cap\mathcal K_1$, $x=\Psi(\kappa)$. By (9.3) and $U\kappa=x-S(\mathcal G\circ x)$, Lemma 9(c), $\frac{|A_+^{-1/2}\kappa|}{\sqrt2(1+\gamma)}\le\|x'\|\le\frac{|A_+^{-1/2}\kappa|}{\sqrt2(1-\gamma)}$. If $\sigma(A)$ accumulates at $0$ from the right, there are $\kappa\in\mathcal K_1$ with $|\kappa|_{\mathcal K_s}$ as small and
$|A_+^{-1/2}\kappa|$ as large as we like. So there are also solutions that are arbitrarily small in $L^\infty$ and have a finite, arbitrarily large $H^1(0,\infty)$ norm. Both readings of "not small in $H^1$" are covered.

**10.4 Smoothness for $t>0$.** Let $\mathcal G(x)=B(x,x)$ and let $\chi\in C_c^\infty(\mathbb R)$ be $1$ on $[-1,1]$. The map $\tilde{\mathcal G}(x)=\chi(|x|^2/\rho^2)B(x,x)$ is $C^\infty$ on $\mathbb H$ with bounded derivatives of all orders and $\sup\|D\tilde{\mathcal G}\|\le C\rho\le\frac14$ for small $\rho$, i.e. it satisfies (1.2) of [NZ]. If
$\|x\|_\infty<\rho$, then $x$ solves the equation with $\tilde{\mathcal G}$, and [NZ, Theorem 1.3] gives $x\in C^\infty((0,\infty);\mathbb H)$ and $|x^{(k)}(t)|\le C_kt^{-k}$ for $0<t<1$, $\le C_ke^{-c't}$ for $t\ge1$. Not used in the proofs.

**10.5 An explicit example.** $\mathbb H=\ell^2(\{0,1,2,\dots\})$, $A=\operatorname{diag}(2^{-n})$, $B(x,y)=\frac\beta2(x_0y+y_0x)$, so $\mathcal G(x)=\beta x_0x$. Then $x_0'=-x_0+\beta x_0^2$ and $x_n(t)=x_n(0)\exp(-2^n\int_0^t(1-\beta x_0))$. For small $x_0(0)$ and $x(0)\in\ell^2$ this is a bounded decaying solution, and it is in
$H^1(0,\infty)$ if and only if $\sum2^n|x_n(0)|^2<\infty$. Here $(x-\mathcal G(x))_n(0)=(1-\beta x_0(0))x_n(0)$, in agreement with Theorem 3. Theorem 1 says that the same phenomenon occurs for every $B$ and every $A$ whose positive spectrum accumulates at $0$.

## 11. The form of Pogan–Zumbrun and the steady Boltzmann equation: proof of Corollary 4

**Lemma 12 (congruence).** Let $\Gamma$ be bounded and self-adjoint on a Hilbert space, $\mathsf C$ bounded with bounded inverse, $\Gamma'=\mathsf C\Gamma\mathsf C^*$. If $\sigma(\Gamma)\cap(0,\varepsilon)=\varnothing$ for some $\varepsilon>0$, then $\sigma(\Gamma')\cap(0,\varepsilon')=\varnothing$ for some $\varepsilon'>0$, and conversely.

*Proof.* Let $P$, $N$ be the spectral subspaces of $\Gamma$ for $[\varepsilon,\infty)$ and $(-\infty,0]$, $P'=\mathsf C^{*-1}P$, $N'=\mathsf C^{*-1}N$. The space is the topological direct sum of $P'$ and $N'$. For $p'=\mathsf C^{*-1}p\in P'$, $\langle\Gamma'p',p'\rangle=\langle\Gamma p,p\rangle\ge\varepsilon|p|^2\ge\varepsilon'|p'|^2$ with
$\varepsilon'=\varepsilon\|\mathsf C^{-1}\|^{-2}$, and $\langle\Gamma'n',n'\rangle\le0$ on $N'$. Let $0<\lambda<\varepsilon'$ and $R=\Gamma'-\lambda$, $c=\min(\varepsilon'-\lambda,\lambda)>0$. For $v=p'+n'$ we have, $R$ being symmetric,
$\langle Rv,p'-n'\rangle=\langle Rp',p'\rangle-\langle Rn',n'\rangle\ge c(|p'|^2+|n'|^2)\ge\frac c2|v|^2$, and $|p'-n'|\le C|v|$. So $|Rv|\ge c'|v|$; $R$ is self-adjoint, hence invertible. The converse follows by symmetry. $\square$

**Proof of (a).** Let $\mathsf C=(-\mathsf E)^{-1/2}$, $A=\mathsf C\Gamma\mathsf C$, $z=\mathsf C^{-1}u$, $B(z,w)=\mathsf CD(\mathsf Cz,\mathsf Cw)$. Since $\mathsf C\mathsf E\mathsf C=-I$, multiplication by $\mathsf C$ turns $(\Gamma u)'=\mathsf Eu+D(u,u)$ into $(Az)'=-z+B(z,z)$, and back. $B$ is bounded and bilinear, and $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$ by
Lemma 12. Apply Theorem 1; $u=\mathsf Cz$ is small, decays exponentially, and is in $H^1(0,\infty)$ if and only if $z$ is.

**Proof of (b).** (Reduction of [PZ1, Section 4], formulas (4.2)–(4.5) there.) Hypotheses: (H1) $A$ is bounded and self-adjoint, $Q(u)=B(u,u)$ with $B:\mathbb H\times\mathbb H\to\mathbb V$ bounded, bilinear, symmetric, $\mathbb V$ a closed subspace, $\dim\mathbb V^\perp<\infty$; (H3) $Q(u^+)=0$ and $Q'(u^+)$ is self-adjoint with
kernel $\mathbb V^\perp$ and $\le-\nu I$ on $\mathbb V$ (and a Kawashima condition, not needed here); (H4) $\ker A=0$; (H5) $A_{11}=P_{\mathbb V^\perp}A|_{\mathbb V^\perp}$ is invertible. Write $w=u-u^+=(h,v)\in\mathbb V^\perp\oplus\mathbb V$ and $A=(A_{ij})$. For a function $v$ with values in $\mathbb V$ put
$h=Jv:=-A_{11}^{-1}A_{12}v$. Then $(Aw)_1=0$ and $(Aw)_2=\tilde Av$ with $\tilde A=A_{22}-A_{21}A_{11}^{-1}A_{12}$, so $w=v+Jv$ solves $(Aw)'=Q'(u^+)w+Q(w)$ if and only if
$(\tilde Av)'=Q'_{22}(u^+)v+D(v,v)$, $D(v_1,v_2)=B(v_1+Jv_1,v_2+Jv_2)$. This is the equation in (a) with $\Gamma=\tilde A$, $\mathsf E=Q_{22}'(u^+)\le-\nu I$. Moreover
$$A=\mathsf C\begin{pmatrix}A_{11}&0\\0&\tilde A\end{pmatrix}\mathsf C^*,\qquad\mathsf C=\begin{pmatrix}I&0\\A_{21}A_{11}^{-1}&I\end{pmatrix}.$$
If $\sigma(\tilde A)\cap(0,\varepsilon)$ were empty for some $\varepsilon>0$, the same would hold for $\operatorname{diag}(A_{11},\tilde A)$ (with a smaller $\varepsilon$, since $A_{11}$ is an invertible matrix), hence for $A$ by Lemma 12, contrary to the hypothesis. So (a) applies to $v$, and $w=v+Jv$, $v=P_{\mathbb V}w$ shows that $w$ has all
the asserted properties. [PZ1, Sections 1.1 and 1.3] state that the steady Boltzmann equation with hard spheres satisfies (H1)–(H5) after the change of variables $f\to\langle\xi\rangle^{1/2}f$, with $A$ = multiplication by $\xi_1/\langle\xi\rangle$, $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$ ((H5) is the case of nonzero characteristic speeds). The
spectrum of this $A$ is the closure of the range of the function $\xi_1/\langle\xi\rangle$, i.e. $[-1,1]$. $\square$

## 12. The coordinator's sketch, step by step

| Step of `SKETCH.md` | Verdict |
|---|---|
| 1. $(i\omega A+I)^{-1}$ is a contraction on $\dot H^s$; $H^s$ is an algebra for $s>\frac12$ | Correct (Lemma 1, (F3)). "Word for word as in [PZ1]" is almost right: on the half-line the correction of the trace needs the fractional Hardy inequality (Lemma 9(b)), which has no counterpart at $s=1$. For Theorem 1 alone one can avoid it by even reflection (Section 8). |
| 2. Formula for $x$; extension by the constant $g(0)$; $x_+(0)-g_+(0)=\kappa$ | Correct. $g-g(0)$ extended by $0$ is not in $L^2$ (it tends to $-g(0)$ at $+\infty$), so $T$ is not defined on it by the $L^2$ theory. Repaired by the definition $Sf=U(f_+(0))+T(1_+f)$ (9.2). |
| 3. $U\kappa\in H^s\iff\kappa\in\operatorname{Ran}A_+^{s-1/2}$; $x\in H^1\iff\kappa\in\operatorname{Ran}A_+^{1/2}$ | Correct. The sketch proves only "$x\in H^1\Rightarrow\kappa\in\operatorname{Ran}A_+^{1/2}$" (enough for Theorem 1). The converse needs the a priori bound in 9.5, because $\kappa$ is not small in $\operatorname{Ran}A_+^{1/2}$. |
| 4. $\operatorname{Ran}A_+^{1/2}\subsetneq\operatorname{Ran}A_+^{s-1/2}$ | Correct (Lemma 3(e)). |
| 5. Linear part $L=D\mathcal G(0)$, first variant: norm of the constant extension tends to $1$ as $s\to1$ by the fractional Hardy inequality | The conclusion is correct, the reason is not sufficient. In the Gagliardo normalization one would need a Hardy inequality with the factor $1-s$, and for indefinite $A$ also a bound for the truncation on the $\mathbb H_-$ side. Repaired by interpolation between $s=\frac34$ and $s=1$ (Lemmas 10, 11). |
| 5. Second variant: treat $A\frac d{dt}+I-L$ as a whole | Correct and better: it gives Theorem 1 and Theorem 3⁺ for *all* $s\in(\frac12,1)$. No Mikhlin condition is needed, only boundedness of the symbol (Lemma 1). The price: for $L\ne0$ the space of free solutions is not explicit, and $\mathcal S_s\not\subset H^1$ needs an argument (Proposition 7). |
| 6. Behaviour at infinity by [NZ, Theorem 1.3] | Correct, but that theorem is stated for $\mathcal G\in C^\infty(\mathbb H)$ with $\sup\|D\mathcal G\|\le\frac14$. Lemma 4 is a self-contained version that needs only a Lipschitz constant $\gamma<1$ near $0$. |
| 7. Converse | Correct. Done with difference quotients (Lemma 4(v)), so the equation need not be differentiated and Theorem 2 holds for Lipschitz $\mathcal G$. |
| Remark: "for indefinite $A$ the same operator loses $\sqrt{\log(1/t)}$" | Not used here; the optional questions are treated in `constructor_A2.md`. |

Statement changes with respect to `blind_statements_A.md`: none of the three theorems had to be weakened. Added: explicit rate $c$, $x\in H^s$ in Theorem 1, $s_0=\frac12$ for $A\ge0$, Theorem 3⁺, Corollary 4.

## 13. Does this answer the open problem?

**13.1 The question.** [NZ, Section 5, p. 18 of arXiv v1]: "An interesting remaining open problem is to construct $L^\infty$ decaying solutions of (1.1) that are not small in $H^1$, i.e., backward extensions of the manifold of $H^1$ solutions constructed in [8]. (Here, we showed that solutions that are eventually small in $L^\infty$ in fact decay
to this manifold, but did not produce any such.)" ([8] = [PZ1].) The class of solutions in [NZ, Introduction]: "Our a priori assumptions are just that $x:(0,+\infty)\to\mathbb H$ belongs to ($\mathbb H$-valued) $L^2_{loc}(0,+\infty)$ and $Ax\in H^1_{loc}(0,+\infty)$, with (1.1) holding as an equation in $L^2_{loc}(0,+\infty)$; we call such a function a
'weak $L^2_{loc}$ solution'". Our solutions are in this class; more precisely $x\in C([0,\infty);\mathbb H)\cap L^2(0,\infty)$ and $Ax\in H^1(0,\infty)$. They are also mild solutions in the sense of [PZ1, Definition 4.1], since $x(0)$ exists in $\mathbb H$ and, by Lemma 9(d), $x=U(x_+(0))+(T1_+\mathcal G(x))|_{(0,\infty)}$, which is formula
(4.12) of [PZ1, Lemma 4.4] (cf. [NZ, Section 3.2]).

**13.2 What Pogan and Zumbrun construct, and what they say is missing.** [PZ1, Theorem 5.7]: a local stable manifold of $\Gamma\mathbf u'=E\mathbf u+D(\mathbf u,\mathbf u)$, "tangent to $\mathbb X_s\cap\mathbb X_{1/2}$, locally invariant under the flow [...] and uniquely determined by the property that $\mathbf u\in H^1(\mathbb R_+,\mathbb X)$", where
$\mathbb X_{1/2}=\operatorname{dom}|\Gamma^{-1}E|^{1/2}$; in our notation the parameter is $\kappa=(x-\mathcal G(x))_+(0)\in\operatorname{Ran}A_+^{1/2}$. They explain why not $L^\infty$ (Section 1.2): "such an argument does not seem to be possible, since the Fourier multiplier $\mathcal K_{\Gamma,E}$ cannot be extended to a bounded linear operator on
$L^\infty(\mathbb R,\mathbb H)$, see Example 4.7. Therefore, a crucial point of our construction is to find a proper subspace of $L^\infty(\mathbb R,\mathbb H)$ that is invariant under $\mathcal K_{\Gamma,E}$." Their choice is $H^1$. In Section 1.4.2 (Open problems): "Our arguments can be modified to construct successively smaller stable manifolds in
$H^s(\mathbb R_+)$, any $s\ge1$, but for constructing profiles one would like to intersect unstable/stable manifolds that are as large as possible, thus in the weakest possible space." Theorems 3 and 3⁺ do this for $\frac12<s<1$: $H^s$ is again a subspace of $L^\infty$ that is invariant under the multiplier, it is larger than $H^1$, and the
manifold is strictly larger whenever $\sigma(A)$ accumulates at $0$ from the right. In [PZ3] (2019) they ask for more: "whether there exists a 'full' stable manifold, tangent to the entire linear stable subspace", and give one under a structural condition on the bilinear map (see Section 14).

**13.3 Judgement.** Theorem 1 answers the question of [NZ] as it is asked, for the motivating model $\mathcal G(x)=B(x,x)$ with every bounded bilinear $B$, for every $A$ for which this is possible, and Theorem 2 shows that it is impossible for all other $A$. In detail:
(i) the solutions are bounded and decay exponentially; (ii) they are not small in $H^1(0,\infty)$, they are not even in $H^1(0,\infty)$ (and 10.3 gives solutions with finite but arbitrarily large $H^1$ norm), while they are as small as we like in $L^\infty$; (iii) they are backward extensions of trajectories of the manifold of [PZ1]: for
$t_0\ge t_*(x)$ the norm $\|x(t_0+\cdot)\|_{H^1(0,\infty)}$ is small, so $x(t_0+\cdot)$ lies on that manifold, for every $t_0>0$ it is finite, and it tends to $\infty$ as $t_0\to0$. So the word "eventually" in the abstract of [NZ] ("hence lie eventually in the $H^1$ stable manifold") cannot be removed, and the affirmative answer in [NZ, Section 4] to
the question "Are small (in sup norm) $L^2_{loc}(\mathbb R_+)$ solutions necessarily in $H^1$ or higher Sobolev spaces?" holds on $(t_0,\infty)$, $t_0>0$, but on $(0,\infty)$ it holds if and only if $\operatorname{Ran}A_+$ is closed.
Two cautions. First, "backward extension of the manifold" cannot mean that *every* trajectory on it extends backwards: already for $\mathcal G=0$ the solution $U\kappa$ extends to $(-\tau,\infty)$ if and only if $\kappa\in\operatorname{Ran}e^{-\tau A_+^{-1}}$. Second, if the authors had in mind solutions that are *large* in $L^\infty$ (parts of
heteroclinic orbits), our theorems say nothing about them; the sentence in brackets in the quotation ("solutions that are eventually small in $L^\infty$ [...] did not produce any such") speaks for the reading adopted here.

**13.4 What stays open.** (1) All small bounded solutions for indefinite $A$ and general bounded $B$: which small $h\in\mathbb H_+$ are of the form $x_+(0)$ for a bounded solution? Not all of them: a separate file, `constructor_A2.md`, has an explicit $A$ and $B$ for which arbitrarily small $h$ exist without any bounded solution, so a full stable manifold
does not exist in general (separate claim, not part of this report). Theorem 3 treats data $\kappa=(x-\mathcal G(x))_+(0)$ in the dense subspaces $\mathcal K_s$, $s>\frac12$, that are small in the norm of $\mathcal K_s$; it does not treat all small $\kappa\in\mathbb H_+$, and small
bounded solutions outside all $H^s$, $s>\frac12$, exist already for $\mathcal G=0$ ($U\kappa$ with $\kappa=\sum n^{-1}e_n$, $e_n$ as in Lemma 3(e)). (For $A\ge0$ all small $h$ are admissible by the classical theory of fully nonlinear parabolic equations, for special $B$ by [PZ3]; see Section 14.) The exact set of traces is open. (2) Is $s_0>\frac12$ necessary in Theorem 3 when $D\mathcal G(0)\ne0$ and $A$ is indefinite? (By Theorem 3⁺ this concerns only the parametrization by the trace, not the manifold.) (3) Solutions that are large in $L^\infty$, heteroclinic orbits, the structure problem for
shocks. (4) Backward uniqueness for (1.1) (N181).

## 14. Literature and credit

**14.1 Searches (Dec 21, 2026).** Three citation databases: [NZ] has no citing work; [PZ1] has ten and [PZ2] eight (overlapping lists), all checked by title and abstract, [PZ3] in full. arXiv listings ("degenerate evolution" with Boltzmann or kinetic; "steady Boltzmann" with "stable manifold"; the authors of [NZ], [PZ1]): nothing on (1.1) after
March 2022. Web and full-text searches on: stable manifolds of ill-posed equations and bi-semigroups in fractional, interpolation or weighted spaces; nonlinear half-space problems and boundary regularity for the stationary Boltzmann equation; abstract kinetic equations; fully nonlinear parabolic equations.

**14.2 Verdicts.**

| Claim | Verdict |
|---|---|
| Theorem 1 | NEW AS FAR AS WE CAN TELL when $\sigma(A)$ accumulates at $0$ from both sides (the case of [NZ], [PZ1] and of the Boltzmann equation) and $B$ is a general bounded bilinear map. For $A\ge0$ it follows from classical results (item 3); special $B$ and the hard-sphere equation: items 2 and 4. |
| Theorem 2 | NEW AS FAR AS WE CAN TELL as a statement; elementary (energy argument of [NZ]). |
| Theorems 3, 3⁺ | NEW AS FAR AS WE CAN TELL. The method is that of [PZ1] with $H^1$ replaced by $H^s$; the linear ingredients are standard (items 5, 6). |
| Corollary 4(b), hard spheres | The conclusion is implicit in the theory of Boltzmann boundary layers (item 4); the derivation from the abstract theorem is new. |

**14.3 What is known, and has to be credited.**

1. *$\mathcal G=0$.* $U\kappa$ with $\kappa\notin\operatorname{Ran}A_+^{1/2}$ (sheet N180; implicit in [PZ1, Lemma 5.1], [PZ3, Introduction]). For the linearized Boltzmann equation with hard spheres: bounded exponentially relaxing solutions of the half-space problem for every incoming datum in the full Hilbert space, with $\partial_xf\in L^2$ only on
$(\delta,\infty)$: Bardos–Caflisch–Nicolaenko [BCN].
2. *Special bilinear maps.* Pogan–Zumbrun [PZ3, Theorem 1.5]: if the space $\mathbb H_*$ of functions with $\int(\sup_t|u_\lambda(t)|)^2d\mu_\lambda<\infty$ ($u_\lambda$ the coordinates in the spectral representation of $A$) is closed under $u\mapsto B(u,u)$, for instance if the kernel of $B$ is absolutely bounded, then there is a full stable
manifold, a graph over all of $\mathbb H_+$ near $0$. This contains bounded decaying solutions outside $H^1$, so it proves Theorem 1 for these $B$. They show by an example that the condition fails for some bounded $B$ [PZ3, Section 3.2], and write that for the Boltzmann equation "it is not at all clear how one would check that absolute
boundedness condition". ([PZ3] predates [NZ], which poses the problem and does not cite it.) Their general scheme, a space $\mathcal Z\subset L^\infty$ invariant under the solution operator and under $B$, is also ours; we take $\mathcal Z=H^s$, $\frac12<s<1$. It has the two invariance properties for *every* $B$, but contains $U\kappa$ only for
$\kappa\in\operatorname{Ran}A_+^{s-1/2}$.
3. *$A\ge0$.* If $A\ge0$ is injective, $y=Ax$ satisfies $y'=-(I-\mathcal G)(A^{-1}y)$, a fully nonlinear parabolic equation whose linearization $-(I-L)A^{-1}$ is sectorial with spectrum in a left half-plane. The classical stability theorem (Da Prato–Lunardi [DPL]; Lunardi [Lu, Section 9.1.1]) then gives a bounded decaying solution for every small
$x(0)\in\mathbb H$, hence Theorem 1 for $A\ge0$. (We read the table of contents of [Lu], the abstract of [DPL] and a later paper that quotes the statement, not the proofs. Petzeltová and Staffans [PS] construct stable manifolds for fully nonlinear equations in a Hilbert space whose linear part generates an analytic semigroup; only the abstract was accessible, and we cannot exclude that
they use fractional Sobolev spaces in time. This would concern the case $A\ge0$ only.) So the point of Theorem 1 is the indefinite case, in which (1.1) is ill-posed in both time directions; this is the case of [NZ], [PZ1] and of the Boltzmann equation.
4. *The Boltzmann equation itself.* For hard spheres on a half-line, small incoming data that are merely bounded functions of the velocity (in a weighted sup norm) give solutions that are bounded and decay exponentially: Ukai–Yang–Yu [UYY], Golse [Go], Bernhoff–Golse [BG]; compare Liu–Yu [LY]. H. Chen [Ch] proves $\partial_xf\in L^p$, $p<2$, for such
solutions and $\partial_xf\in L^2$ only for $x>\delta$. We found no statement that $\partial_xf\notin L^2$, but these solutions are in general not in $H^1$ up to $x=0$. The proofs use the structure of the collision operator and sup norms in the velocity, which have no counterpart in (1.1). For the stationary equation in bounded convex domains it is
known that $f\in L^2_vH^s_x$ for all $s<1$, also in the weakly nonlinear case (Kawagoe [Ka], by a contraction in $L^\infty\cap H^s$ with a bilinear estimate), and that $H^1_x$ fails in general near a flat piece of the boundary (Chen–Hsia–Kawagoe–Su [CHKS], linearized equation). (Linearized: Chen–Chuang–Hsia–Su [CCHS]; for a time-dependent problem Guo–Kim–Tonon–Trescases [GKTT] conjecture $f\notin H^1$.) So the use of $H^s_x$, $s<1$, for the Boltzmann
equation is not new; what is new here is the abstract equation, the half-line, the stable manifold and the exact criterion.
5. *Traces.* For $\frac12<s\le1$, $\operatorname{Ran}A_+^{s-1/2}$ is the interpolation space $(\mathbb H_+,D(A_+^{-1}))_{s-1/2,2}$, the trace space of the classical maximal regularity theory in fractional or time-weighted spaces (Da Prato–Grisvard; Prüss–Simonett; Köhne–Prüss–Wilke [KPW]). For $s=1$ the parametrization by $(x-\mathcal G(x))_+(0)\in\operatorname{Ran}A_+^{1/2}$ is that of
[PZ1].
6. *Tools:* Plancherel, the fractional Hardy inequality, interpolation with change of measure (Stein–Weiss), superposition operators in $H^s$; all standard, proofs included for completeness.
7. *Checked, not containing the results:* stable or center manifolds for ill-posed equations and bi-semigroups (ElBialy, J. Funct. Anal. 262 (2012); de la Llave, J. Dynam. Differential Equations 21 (2009); Cheng–de la Llave, J. Differential Equations 268 (2020)) assume that the nonlinearity loses strictly less than the linear part gains, while in
$x'=-A^{-1}x+A^{-1}\mathcal G(x)$ gain and loss are equal; Mielke's results on the critical case concern center and unstable manifolds; abstract kinetic theory (Beals; Greenberg–van der Mee–Protopopescu; van der Mee; Karabash) is linear.

**14.4 Credit.** The question is from [NZ]. The fixed-point scheme, the parametrization and the obstruction in $L^\infty$ are from [PZ1], [PZ3]; the energy argument is from [NZ]. The new points are the choice of $H^s$ with $\frac12<s<1$, which is still an algebra in $L^\infty$ and invariant under the multiplier but does not force $\kappa\in\operatorname{Ran}A_+^{1/2}$;
the treatment of $D\mathcal G(0)\ne0$ (Lemma 11, Proposition 7); the converse; the exact $H^1$ criterion.

**14.5 References** (data checked against Crossref or arXiv).
[NZ] F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), no. 4, 729–752; arXiv:2203.14862 (read in full, TeX source).
[PZ1] A. Pogan, K. Zumbrun, Stable manifolds for a class of singular evolution equations and exponential decay of kinetic shocks, Kinet. Relat. Models 12 (2019), no. 1, 1–36; arXiv:1607.03028v2 (read: Sections 1, 3–5; numbering of the arXiv version).
[PZ2] A. Pogan, K. Zumbrun, J. Differential Equations 264 (2018), 6752–6808; arXiv:1612.05676.
[PZ3] A. Pogan, K. Zumbrun, Reverse norms and $L^\infty$ exponential decay for a class of degenerate evolution systems arising in kinetic theory, J. Math. Anal. Appl. 475 (2019), no. 1, 190–202; arXiv:1701.04443 (read in full).
[BCN] C. Bardos, R. E. Caflisch, B. Nicolaenko, Comm. Pure Appl. Math. 39 (1986), no. 3, 323–352. (Read as restated in later papers.)
[UYY] S. Ukai, T. Yang, S.-H. Yu, Comm. Math. Phys. 236 (2003), no. 3, 373–393. (Read: the authors' announcement with the full theorem.)
[Go] F. Golse, Bull. Inst. Math. Acad. Sin. (N.S.) 3 (2008), no. 1, 211–242. [BG] N. Bernhoff, F. Golse, Arch. Ration. Mech. Anal. 240 (2021), no. 1, 51–98; arXiv:1909.00034. (Read: main theorems.)
[LY] T.-P. Liu, S.-H. Yu, Arch. Ration. Mech. Anal. 209 (2013), no. 3, 869–997. (Read: abstract only.)
[Ch] H. Chen, On regularity of a kinetic boundary layer, Nonlinear Anal. 261 (2025), 113891; arXiv:2406.06916. (Read: introduction and theorems.)
[Ka] D. Kawagoe, arXiv:2507.18211. [CHKS] I-K. Chen, C.-H. Hsia, D. Kawagoe, J.-K. Su, Geometric effects on $W^{1,p}$ regularity of the stationary linearized Boltzmann equation, Indiana Univ. Math. J. 74 (2025), no. 6, 1749–1791; arXiv:2311.12387. (Read: introductions and theorems.)
[CCHS] I-K. Chen, P.-H. Chuang, C.-H. Hsia, J.-K. Su, J. Stat. Phys. 189 (2022), no. 2, Paper 17; arXiv:2011.00180. [GKTT] Y. Guo, C. Kim, D. Tonon, A. Trescases, Invent. Math. 207 (2017), no. 1, 115–290; arXiv:1212.1694. (Read: introductions.)
[PS] H. Petzeltová, O. J. Staffans, J. Differential Equations 138 (1997), no. 2, 301–327. (Read: abstract only.)
[DPL] G. Da Prato, A. Lunardi, Arch. Rational Mech. Anal. 101 (1988), no. 2, 115–141. [Lu] A. Lunardi, Analytic Semigroups and Optimal Regularity in Parabolic Problems, Birkhäuser, 1995.
[KPW] M. Köhne, J. Prüss, M. Wilke, J. Evol. Equ. 10 (2010), no. 2, 443–463; arXiv:0909.1480.

## 15. The steps an auditor should attack hardest

1. **Lemma 5** (the superposition operator is $C^1$ in $H^s$ with only $\mathcal G\in C^2$): the modulus $\varpi$ is taken on the compact convex hull of the range of $x$; the identity for $\Phi(t)-\Phi(\tau)$. (For the bilinear case and for existence only, Lipschitz bounds suffice.)
2. **Lemma 9(b)**, formula (9.1): $Sf=T\mathcal Ef+U\rho$ with $\rho\in\mathcal K_s$; the use of Hardy's inequality; the limit $n\to\infty$ in the spectral truncation; the trace $(Sf)_+(0)=f_+(0)$.
3. **Lemma 11**: the norm of $S$ at $s=1$ with the weight $\mu$, the cosine-transform norms, and that $L$ has norm $\le\|L\|$ in the interpolated norm.
4. **Proposition 7**: the open mapping argument, the existence of $L^2$ solutions with arbitrary $g=A_+^{1/2}h_+(0)$, and Lemma 4(iii) for unbounded $L^2$ solutions.
5. **Lemma 4(ii), (iii)**: the differential inequality for $I(t)$ and the uniformity in $\tau$.
6. The $H^1$ criterion in 9.5, direction "$\kappa\in\operatorname{Ran}A_+^{1/2}\Rightarrow x\in H^1$", for $\kappa$ that is small in $\mathcal K_s$ but not in $\mathcal K_1$.
7. The interpretation in 13.3.

## 16. Numerical sanity check [numerical, not used in any proof]

`code_A/check_model.py` takes $A=\operatorname{diag}(2^{-n},-2^{-n})_{0\le n<N}$, $\mathcal G(x)=Lx+B(x,x)$ with a random non-symmetric $L$ and a random bounded $B$ (one fixed problem, truncated at $N$), and solves $x=U\kappa+S(\mathcal G(x))$ by iteration on a geometric time grid. Results ($\epsilon=0.02$):

| $\|L\|$ | $\kappa_n$ | $N$ | $\sup|x|/\epsilon$ | $\int_0^1|x'|^2/\epsilon^2$ | $[x]_{3/4}^2/\epsilon^2$ |
|---|---|---|---|---|---|
| 0 | $\epsilon2^{-n/2}$ | 4, 8, 12, 16 | 1.37, 1.41, 1.42, 1.42 | 1.93, 3.93, 5.93, 7.93 | 5.02, 6.27, 6.58, 6.66 |
| 0 | $\epsilon2^{-n/2}/(n+1)$ | 4, 8, 12, 16 | 1.08, 1.08, 1.08, 1.08 | 0.64, 0.69, 0.71, 0.72 | 2.46, 2.49, 2.50, 2.50 |
| 0.5 | $\epsilon2^{-n/2}$ | 4, 8, 12, 16 | 1.28, 1.33, 1.34, 1.35 | 1.82, 3.77, 5.66, 7.40 | 4.56, 5.75, 6.15, 6.30 |
| 0.5 | $\epsilon2^{-n/2}/(n+1)$ | 4, 8, 12, 16 | 0.99, 1.00, 1.00, 1.00 | 0.61, 0.66, 0.69, 0.72 | 2.18, 2.22, 2.24, 2.28 |

For $\kappa\notin\operatorname{Ran}A_+^{1/2}$ (rows 1, 3) the integral of $|x'|^2$ grows linearly in the number of modes, while the sup norm and the $H^{3/4}$ seminorm stay bounded; for $\kappa\in\operatorname{Ran}A_+^{1/2}$ (rows 2, 4) all three stay bounded. This agrees with Theorems 1 and 3.

## 17. Proposed sheet text (LaTeX)

To be placed at the beginning of the section "Our progress" of the sheet N180; the text on the Lipschitz version stays below it. (Only after the audit and the blind reconstruction.)

```latex
\noindent\textbf{Our progress:} solved for every bounded bilinear $\cG(x)=B(x,x)$ and every bounded self-adjoint $A$: bounded,
exponentially decaying solutions outside $H^1(0,\infty)$ exist if and only if the positive part of $A$ does not have closed range.

\begin{quote}
\textbf{The question of the source.} Let $A$ be bounded and self-adjoint on a separable real Hilbert space $\bH$, $A_+$ its positive part
(its restriction to the spectral subspace $\bH_+$ of $(0,\infty)$), and let $\cG$ be of class $C^2$ near $0$, $\cG(0)=0$, $\|D\cG(0)\|<1$
(for instance $\cG(x)=B(x,x)$, $B$ bounded bilinear, or any $\cG$ satisfying (1.2)).

\textbf{Theorem 1.} If $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ for every $\varepsilon>0$, then for every $\delta>0$ there is a solution
$x\in C([0,\infty);\bH)$ of (1.1) with $|x(t)|\le\delta e^{-ct}$, $c=(1-\|D\cG(0)\|)/(4\|A\|)$, and $\int_0^1|x'|^2dt=\infty$. So $x\notin H^1(0,\infty)$,
while $x\in H^1(t_0,\infty)$ for every $t_0>0$.

\textbf{Theorem 2.} If $\sigma(A)\cap(0,\varepsilon)=\varnothing$ for some $\varepsilon>0$, then there are $\delta,C>0$ such that every weak solution with
$\|x\|_{L^\infty(0,\infty)}\le\delta$ is in $H^1(0,\infty)$, with $\|x\|_{H^1(0,\infty)}\le C\|x\|_{L^\infty(0,\infty)}$.

\textbf{Theorem 3.} For $\frac12<s<1$ the set of all solutions that are small in $H^s((0,\infty);\bH)$ is an embedded $C^1$ manifold, modelled on
$\mathcal K_s=\operatorname{Ran}A_+^{s-1/2}$ (graph norm). For $s_0<s<1$, where $s_0<1$ depends only on $\|D\cG(0)\|$ and $s_0=\frac12$ is allowed if
$D\cG(0)=0$ or $A\ge0$, it is parametrized by the trace $\kappa=(x-\cG(x))_+(0)\in\mathcal K_s$, and $x\in H^1(0,\infty)$ if and only if
$\kappa\in\operatorname{Ran}A_+^{1/2}$. If $\sigma(A)$ accumulates at $0$ from the right, this manifold is strictly larger than the $H^1$ stable manifold of
\cite{PZ1}, and the solutions outside $H^1$ are dense in it.

So the solutions of Theorem 1 are backward extensions of trajectories of the manifold of \cite{PZ1}: $x(t_0+\cdot)$ lies on it for large $t_0$, and
$\|x\|_{H^1(t_0,\infty)}\to\infty$ as $t_0\to0$. By the reduction of \cite{PZ1} Theorem~1 applies to the steady Boltzmann equation with hard spheres
near an equilibrium ($\sigma(A)=[-1,1]$ there).
\end{quote}
\emph{Proof in brief} (for $\cG(x)=B(x,x)$). The operator $T=(A\frac d{dt}+I)^{-1}$ on $\R$ has the symbol $(i\omega A+I)^{-1}$ of norm $\le1$. It is
unbounded on $L^\infty$, but it is a contraction on $H^s(\R;\bH)$ for every $s$, and $H^s$ is an algebra inside $L^\infty$ for $s>\frac12$. For $\kappa\in\bH_+$
the function $U\kappa(t)=e^{-tA_+^{-1}}\kappa$ satisfies $[U\kappa]_{H^s(0,\infty)}^2=c_s\int a^{1-2s}\,d\langle E(a)\kappa,\kappa\rangle$, so for $\frac12<s\le1$ it is in
$H^s(0,\infty)$ if and only if $\kappa\in\operatorname{Ran}A_+^{s-1/2}$. Fix $\frac12<s<1$. If $\sigma(A)$ accumulates at $0$ from the right, there is a small
$\kappa\in\operatorname{Ran}A_+^{s-1/2}\setminus\operatorname{Ran}A_+^{1/2}$. Solve $x=U\kappa+(T\mathcal E B(x,x))|_{(0,\infty)}$ in a small ball of $H^s(0,\infty)$, where
$\mathcal E$ is the even reflection. If $x$ were in $H^1$, so would be $B(x,x)$, $T\mathcal EB(x,x)$ and $U\kappa$, a contradiction. The decay and
$x\in H^1(t_0,\infty)$ follow from $\frac d{dt}\langle Ax,x\rangle\le-c|x|^2$ and the same inequality for difference quotients, as in \cite{NZ}. If $A_+\ge\varepsilon$
on $\bH_+$, the difference quotients $z$ of a small bounded solution satisfy
$c\int_t^\infty|z|^2\le\langle Az,z\rangle(t)\le\varepsilon^{-1}|Az(t)|^2\le C\varepsilon^{-1}\|x\|_\infty^2$ for a.e.\ $t>0$, which gives Theorem~2.

\noindent\emph{Novelty and credit.} We found no earlier proof when $\sigma(A)$ accumulates at $0$ from both sides and $B$ is a general bounded map. The fixed-point scheme and the
parametrization by $(x-\cG(x))_+(0)$ are those of \cite{PZ1} for $H^1$; the new point is that $H^s$, $\frac12<s<1$, has the same invariance properties and
does not force $\kappa\in\operatorname{Ran}A_+^{1/2}$. For bilinear maps with an absolutely bounded kernel in the spectral representation of $A$, Pogan and Zumbrun
\cite{PZ3} have a full stable manifold, a graph over all of $\bH_+$. For $A\ge0$ equation (1.1) is a fully nonlinear parabolic equation for $Ax$, and
bounded solutions for all small $x(0)$ follow from the classical theory \cite{DPL,Lu}. For the Boltzmann equation with hard spheres, small bounded
decaying solutions with bounded measurable incoming data are known \cite{UYY,Go,BG}; their regularity is studied in \cite{Ch}, and
$H^s_x$ regularity, $s<1$, of stationary solutions in bounded domains in \cite{Ka,CHKS}.

\noindent\emph{What remains.} The exact set of traces $x_+(0)$ of small bounded solutions for indefinite $A$ and general $B$ (for some bounded $B$ it is
not a neighbourhood of $0$ in $\bH_+$: separate claim, \texttt{constructor\_A2.md}); solutions that are not small in $L^\infty$ (heteroclinic orbits). Full proof: \texttt{targets/bounded-not-h1/constructor\_A.md}.

% bibliography entries (data checked against Crossref/arXiv)
\bibitem{PZ3} A.~Pogan, K.~Zumbrun, \emph{Reverse norms and $L^\infty$ exponential decay for a class of degenerate evolution systems arising in kinetic theory}, J.\ Math.\ Anal.\ Appl.\ \textbf{475} (2019), no.~1, 190--202; arXiv:1701.04443.
\bibitem{DPL} G.~Da~Prato, A.~Lunardi, \emph{Stability, instability and center manifold theorem for fully nonlinear autonomous parabolic equations in Banach space}, Arch.\ Rational Mech.\ Anal.\ \textbf{101} (1988), no.~2, 115--141.
\bibitem{Lu} A.~Lunardi, \emph{Analytic semigroups and optimal regularity in parabolic problems}, Birkh\"auser, Basel, 1995.
\bibitem{UYY} S.~Ukai, T.~Yang, S.-H.~Yu, \emph{Nonlinear boundary layers of the Boltzmann equation. I. Existence}, Comm.\ Math.\ Phys.\ \textbf{236} (2003), no.~3, 373--393.
\bibitem{Go} F.~Golse, \emph{Analysis of the boundary layer equation in the kinetic theory of gases}, Bull.\ Inst.\ Math.\ Acad.\ Sin.\ (N.S.) \textbf{3} (2008), no.~1, 211--242.
\bibitem{BG} N.~Bernhoff, F.~Golse, \emph{On the boundary layer equations with phase transition in the kinetic theory of gases}, Arch.\ Ration.\ Mech.\ Anal.\ \textbf{240} (2021), no.~1, 51--98; arXiv:1909.00034.
\bibitem{Ch} H.~Chen, \emph{On regularity of a kinetic boundary layer}, Nonlinear Anal.\ \textbf{261} (2025), 113891; arXiv:2406.06916.
\bibitem{Ka} D.~Kawagoe, \emph{$H^s_x$ regularity of solutions to the stationary Boltzmann equation with the incoming boundary condition}, arXiv:2507.18211.
\bibitem{CHKS} I-K.~Chen, C.-H.~Hsia, D.~Kawagoe, J.-K.~Su, \emph{Geometric effects on $W^{1,p}$ regularity of the stationary linearized Boltzmann equation}, Indiana Univ.\ Math.\ J.\ \textbf{74} (2025), no.~6, 1749--1791; arXiv:2311.12387.
```

## Errata after the audit (21 December 2026)

Required by `audit_hostile_A.md`, Section 9. No statement and no proof in Sections 1–12 changes. The sheet text proposed in Section 17 is superseded by the sheet N180, where all points below are applied.

1. (F1) *Section 17, first sentence.* For the bilinear model the "only if" part is false without "small in $L^\infty$". Counterexamples (audit, 3.1): $A=\operatorname{diag}(1,0)$, $B(x,x)=(0,x_2^2)$, $x=(0,1_{(0,1)}(t))$; and, with $A$ injective, $A=\operatorname{diag}(1;-2^{-n})_{n\ge1}$,
   $B(x,x)=(0;x_0x_n+\varepsilon_nx_0^2)$, $x_0=Re^{-t}$, $R>1$. Replaced by the wording in Section 10 of the audit.
2. (F2) *Section 13.3, first sentence.* Read: "Theorem 2 shows that for all other $A$ no such solution is small in $L^\infty$".
3. (F3) *Section 17, Boltzmann equation.* Read: "near an equilibrium with nonzero characteristic speeds (hypothesis (H5) of [PZ1])".
4. (F4) *Section 17, "What remains".* Add the solutions of the bilinear model that are large in $L^\infty$; for them the range of $A_+$ is not the right criterion (item 1).
5. (F5) *Section 17, credit.* [PZ1, Section 1.4.2] already mentions $H^s$, $s\ge1$, and asks for "the weakest possible space" (quoted in 13.2).
6. (F6) The statements of openness on the sheet and in `paper/nonsmooth-decay/main.tex` were changed at the same time (revision 2.3 of that paper).
7. (F7) *Section 17, proof in brief.* "a small $\kappa$" means: small in the graph norm of $\operatorname{Ran}A_+^{s-1/2}$.
8. (F8; audit, 3.5) *Theorem 2 holds without smallness under (1.2).* Lemma 4(v) uses only that $\mathcal G$ is $\gamma$-Lipschitz, $\gamma<1$, on a ball that contains the values of $x$. So under (1.2) every bounded weak solution is in $H^1(0,\infty)$ if $\operatorname{Ran}A_+$ is closed, and for $\mathcal G(x)=B(x,x)$
   every weak solution with $\sup|x|<1/(2\|B\|)$ is.
