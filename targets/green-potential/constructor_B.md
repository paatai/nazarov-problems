# Constructor B — green-potential (N006), Problems 8.3 and 8.4 of the paper: a counterexample in the class (R4)

Author: Curated by Paata Ivanisvili. Version 1 (written incrementally). Tags: **[proved]** (written proof here, audit pending),
**[conditional on X]**, **[numerical]** (evidence only), **[failed]**.

"The paper" is `paper/green-potential/main.tex` (FINAL version). Its numbering is used throughout: Lemma 2.6 (transfer), (2.3) (the
identity $Hf\circ\Phi=\frac1\pi\mathcal HF+c_F$), Prop. 4.1, Lemma 6.2 = (G1)–(G4), Prop. 7.3 (glued pair bounded), Lemma 7.4 (cones),
Prop. 7.5 ($\|H_0\|\ge c_\star\sqrt N$), equations (7.1) = `eq:dnm`, (7.3) = `eq:gradP`, (7.4) = `eq:smeared`.

## 0. Results

**Theorem B (main) [proved].** There are weights $\tilde w,\tilde v$ on $\mathbb T$ with $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1(\mathbb T)$
(class (R4); hence also (R2), (R3), (R5)) such that $H:L^2(\tilde w^{-1})\to L^2(\tilde v)$ is bounded, and

1. $\|H_0\|_{L^2(\tilde w^{-1})\to L^2(\tilde v)}=\infty$, i.e. (8.4) fails; quantitatively $\|H_0\|\ge\frac{24}{65}c_\star\sqrt N$ for every $N\ge14$;
2. (8.2) fails: $G(|\tilde v'|^2\tilde w)/\tilde v\ge c_{8.2}\,N$ at the point $\Phi(T_N(\frac12+i))$, $N\ge14$;
3. (8.3) fails: $G(|\tilde w'|^2\tilde v)/\tilde w\ge c_{8.3}\,N$ at points above the atoms of copy $N$, $N\ge14$;
4. (8.5) and (8.6) fail, with ratios $\ge c\,N$ at points above the atoms of copy $N$, $N\ge14$.

Here $\tilde w=w+u$, $\tilde v=v+u$, where $(w,v)$ is the glued pair of Theorem D of the paper (unchanged, all copies $n\ge1$)
and $u$ is an explicit bounded piecewise constant function with $u^{-1}\in L^1(\mathbb T)$ (§2). All constants are explicit.

**Consequences.** Problem 8.3 of the paper has a negative answer in the classes (R2), (R3), (R4), (R5), and Problem 8.4 has a
negative answer. Together with Theorem A: in the class (R4), boundedness of $H$ implies (8.1) and none of (8.2)–(8.6). Only the
doubling case of Problems 8.3–8.4 stays open (§7.3).

**Remark B0 [proved].** Sketch S3 of `audit_hostile.md`, taken verbatim with the paper's constants, fails: if $U$ is constant
$=N^28^{-N}$ on the $8^{-N}$-neighbourhood of copy $N$, then $H:L^2((W+U)^{-1})\to L^2(V+U)$ is unbounded (§7.1). S3 was designed for
the earlier smoothing scale $\epsilon3^{-N}$ of `constructor_A.md`; the paper smooths at the scale $\epsilon_N=c_0^29^{-N}/16$. The
repair is to give $U$ narrow dips at the atoms (§2).

**Main structural points of the proof.**
* Splitting (§4.1, exact form): $\|H\|^2_{(w+u,v+u)}\le\|H\|^2_{(w,v)}+\|H\|^2_{(u,v)}+\|H\|^2_{(w,u)}+\|H\|^2_{(u,u)}$.
* Cross pairs (§§4.3–4.5): unitarity of $H$ on $L^2(\mathbb T)$ for the local parts; for the far parts the pointwise bound
  $|Hf(s)|\le2\int|f(t)||s-t|^{-1}dm(t)$ and the exact identity
  $\iint a(t)b(s)|s-t|^{-2}\,dm\,dm=\frac1{4\pi^2}\iint A(x)B(y)(x-y)^{-2}\,dx\,dy$ under the Cayley map.
* Lower bound (§5): on the cones $\widehat S_z$ of Lemma 7.4, $P_{\mathbb H}[U]\le u_N+\Xi_N\eta$ and $|\nabla P_{\mathbb H}[U]|\le\Xi_N$
  with $\Xi_N\le8^N/25$ for $N\ge14$, which is small against every main term of Lemma 7.4.

## 1. Notation, cited results, and four tools

### 1.1 The glued pair (paper, §§6–7; unchanged)
$c_0=3^{-6}$; $E$, $\omega$, $\alpha=\log2/\log3$; atoms $z\in Z_k$ (zeros of $\mathcal H\omega$ in the gaps), $s_z=(2/9)^{k(z)}$, gaps $G_z$
with $|G_z|=3^{-k(z)-1}$, $\delta_z=\mathrm{dist}(z,E)$, and by (6.1) $c_03^{-k-1}\le\delta_z\le\frac123^{-k-1}$; distinct atoms satisfy
$|z-z'|\ge\delta_z+\delta_{z'}$; all atoms lie in $(0,1)$. For $N\ge1$: $d_N=c_03^{-N}$, $\epsilon_N=d_N^2/16=c_0^29^{-N}/16$,
$J_z=[z-\epsilon_N,z+\epsilon_N]$ ($z\in Z_{<N}$),
$$W_N=\sum_{z\in Z_{<N}}\frac{s_z}{2\epsilon_N}\mathbf 1_{J_z},\qquad V_N(x)=\frac{\omega([x-\epsilon_N,x+\epsilon_N])}{2\epsilon_N},$$
$T_N(x)=2^{-N}+8^{-N}x$, $L_N=T_N([-\frac1{16},\frac{17}{16}])$, $\widehat W_N=W_N\circ T_N^{-1}$, $\widehat V_N=V_N\circ T_N^{-1}$,
$W=\sum_N\widehat W_N$, $V=\sum_N\widehat V_N$, and $w\circ\Phi=W$, $v\circ\Phi=V$, $w(1)=v(1)=0$, with $\Phi(\zeta)=\frac{\zeta-i}{\zeta+i}$.
Facts from the paper: $\mathrm{supp}\,\widehat W_N\subset T_N((0,1))$; $\mathrm{supp}\,\widehat V_N\subset T_N(E+[-\epsilon_N,\epsilon_N])\subset L_N$;
$\|\widehat W_N\|_1\le\frac958^{-N}$, $\|\widehat V_N\|_1=8^{-N}$; $\sum_{z\in Z_{<N}}s_z=\sum_{k<N}(4/9)^k\le\frac95$; on $T_N(J_z)$,
$W=\widehat W_N=\frac{s_z}{2\epsilon_N}$. We write $\lambda=\lambda_N=8^{-N}$, $\hat z=T_N(z)$, $\rho=c_0/8$, and
$$\widehat S_z=\{\zeta=\xi+i\eta\in\mathbb H:\ 4\lambda\epsilon_N\le|\zeta-\hat z|\le\rho\lambda|G_z|,\ \eta\ge|\xi-\hat z|\}\qquad(z\in Z_{<N}).$$
On $\widehat S_z$, with $r=|\zeta-\hat z|$: $\eta\le r\le\sqrt2\,\eta$, $\eta\le\rho\lambda|G_z|\le\rho\lambda/3$, and $\eta\ge r/\sqrt2\ge2\sqrt2\,\lambda\epsilon_N$.

### 1.2 Results of the paper that are used (with their hypotheses)
* **(C1) = Prop. 7.3.** For the glued pair, $H:L^2(w^{-1})\to L^2(v)$ is bounded, $\|H\|\le\frac2\pi(2(\mathfrak N+1)^2+3)^{1/2}$, where $\mathfrak N$ is
  the absolute constant of Cor. 6.5. (Cor. 6.5 rests on Theorem 6.3 = [LSSU, Thm 1.3] + [L], for locally finite positive Borel measures
  without common point masses; its hypotheses are verified in Prop. 6.4.)
* **(C2) = Prop. 4.1(i).** If $a,b\in L^\infty(\mathbb T)$ are weights, then $\|H\|_{L^2(a^{-1})\to L^2(b)}\le(\|a\|_\infty\|b\|_\infty)^{1/2}$.
* **(C3) = Lemma 6.2 (G1).** $\omega(B(y,t))\le4t^\alpha$ for all $y\in\mathbb R$, $t>0$.
* **(C4) = Lemma 7.4 and inequalities proved inside its proof.** Let $N\ge3$, $z\in Z_{<N}$, $k=k(z)$, $\zeta\in\widehat S_z$, $r=|\zeta-\hat z|$,
  and let $\mathcal W=P_{\mathbb H}[W]$, $\mathcal V=P_{\mathbb H}[V]$ for the glued pair. Then
  * (C4.a) $|\nabla\mathcal W(\zeta)|\ge\frac12\frac{\lambda s_z}{\pi r^2}$ and $\mathcal W(\zeta)\le3\frac{\lambda s_z\eta}{\pi r^2}$ (proof of (a), "Hence ...");
  * (C4.b) $|\nabla\mathcal V(\zeta)|\ge\partial_\eta\mathcal V(\zeta)\ge\frac{192}{625\pi}(\frac92)^k\lambda^{-1}$ (proof of (b));
  * (C4.c) if $\varphi\ge0$ and $\varphi\ge\varphi_z$ on $T_N(J_z)$, then $P_{\mathbb H}[\varphi\widehat W_N](\zeta)\ge\frac{16}{25}\varphi_z\frac{\lambda s_z\eta}{\pi r^2}$ (statement (c));
    with $\varphi=1$ and positivity, $\mathcal W(\zeta)\ge\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}$;
  * (C4.d) $P_{\mathbb H}[\widehat V_N](\zeta)\ge\frac{16}{25}(\frac92)^k\frac{\eta}{\pi\lambda}$ and $\mathcal V(\zeta)\le2P_{\mathbb H}[\widehat V_N](\zeta)$ (proof of (d));
  * (C4.e) the sets $\widehat S_z$, $z\in Z_{<N}$, are pairwise disjoint subsets of $\{|\zeta|\le2\}$, $\int_{\widehat S_z}\eta r^{-2}dA\ge\rho\lambda|G_z|/\sqrt2$,
    and $8\epsilon_N\le\rho3^{-N}\le\rho|G_z|$ (last paragraph of the proof).
* **(C5) Classical facts** used by the paper (§2.2): $H$ is unitary on $L^2(\mathbb T)$; $f\mapsto Hf$ is continuous from $L^1(\mathbb T)$ to
  the measurable functions with convergence in measure (Kolmogorov, [Ga, Ch. III]); $L^2(a^{-1})\subset L^1$ for every weight $a$ (2.2).

### 1.3 Four tools
**Lemma 1.1 (Cayley transfer, no support condition) [proved].** Let $a\in L^1(\mathbb T)$, $a\ge0$, and $A=a\circ\Phi$ on $\mathbb R$.
1. $\int_{\mathbb T}F\,dm=\frac1\pi\int_{\mathbb R}(F\circ\Phi)(t)\frac{dt}{1+t^2}$ for every Borel $F\ge0$ on $\mathbb T$.
2. $a(\Phi(\zeta))=P_{\mathbb H}[A](\zeta):=\frac1\pi\int_{\mathbb R}\frac{\eta A(t)}{|t-\zeta|^2}dt$ for $\zeta\in\mathbb H$, and $|a'(\Phi(\zeta))||\Phi'(\zeta)|=|\mathcal A'(\zeta)|$, $\mathcal A=P_{\mathbb H}[A]$.
3. $G(\Phi(\zeta),\Phi(\zeta'))=G_{\mathbb H}(\zeta,\zeta'):=\frac12\log\bigl(1+\frac{4\eta\eta'}{|\zeta-\zeta'|^2}\bigr)\ge\frac12\frac{X}{1+X}$, $X=\frac{4\eta\eta'}{|\zeta-\zeta'|^2}$. Hence for
   weights $a,b$ on $\mathbb T$ and $\zeta\in\mathbb H$:
   $G(|b'|^2a)(\Phi\zeta)=\int_{\mathbb H}G_{\mathbb H}(\zeta,\zeta')|\mathcal B'|^2\mathcal A\,dA(\zeta')$, $K(\Phi\zeta)=\int G_{\mathbb H}(\zeta,\cdot)|\mathcal A'||\mathcal B'|\,dA$, and
   $M(\Phi\zeta)=\int G_{\mathbb H}(\zeta,\cdot)(K\circ\Phi)\frac{|\mathcal A'||\mathcal B'|}{\mathcal B}dA$, $N(\Phi\zeta)=\int G_{\mathbb H}(\zeta,\cdot)(K\circ\Phi)\frac{|\mathcal A'||\mathcal B'|}{\mathcal A}dA$
   (for the pair $(w,v)=(a,b)$).
4. If $a_1,b_1$ are weights and $f,g\ge0$ are integrable and vanish outside $\Phi([0,1])$, $F=f\circ\Phi$, $G=g\circ\Phi$, then
   $(H_0f,g)_{(a_1,b_1)}\ge\frac29\int_{\mathbb H\cap\{|\zeta|\le2\}}P_{\mathbb H}[F]\,P_{\mathbb H}[G]\,\frac{|\mathcal A_1'|}{\mathcal A_1}\frac{|\mathcal B_1'|}{\mathcal B_1}\,\eta\,dA$, where $\mathcal A_1=P_{\mathbb H}[a_1\circ\Phi]$ etc.

*Proof.* (1) $dm(\Phi(t))=\frac{dt}{\pi(1+t^2)}$ and $\{1\}$ is $m$-null. (2) $P_{\Phi(\zeta)}(\Phi(t))=\frac{\eta(1+t^2)}{|t-\zeta|^2}$ (proof of Lemma 2.6(ii));
integrate against $a\,dm$ using (1). This identity is pointwise in $t$, so no support condition is needed. Since $\Phi$ is holomorphic,
$\partial_\zeta(a\circ\Phi)=(\partial_za)\circ\Phi\cdot\Phi'$. (3) From $\Phi(\zeta)-\Phi(\zeta')=\frac{2i(\zeta-\zeta')}{(\zeta+i)(\zeta'+i)}$ and
$1-\overline{\Phi(\zeta)}\Phi(\zeta')=\frac{-2i(\zeta'-\bar\zeta)}{(\bar\zeta-i)(\zeta'+i)}$ one gets $\bigl|\frac{1-\overline{\Phi(\zeta)}\Phi(\zeta')}{\Phi(\zeta)-\Phi(\zeta')}\bigr|=\frac{|\zeta-\bar\zeta'|}{|\zeta-\zeta'|}$, and
$|\zeta-\bar\zeta'|^2=|\zeta-\zeta'|^2+4\eta\eta'$; $\log(1+X)\ge\frac X{1+X}$. Substituting $z'=\Phi(\zeta')$, $dA(z')=|\Phi'(\zeta')|^2dA(\zeta')$, each density
($|b'|^2a$, $|a'||b'|$, $K|a'||b'|/b$, $K|a'||b'|/a$) carries exactly one factor $|\Phi'|^{-2}$ by (2). (4) This is the proof of Lemma 2.6(ii)
verbatim: it uses only (2), the invariance of $|a_1'/a_1||b_1'/b_1|dA$, and $1-|\Phi(\zeta)|\ge\frac{2\eta}9$ on $\{|\zeta|\le2\}$; the support condition
of Lemma 2.6 on the weights enters only through (2), which holds in general. $\square$

**Lemma 1.2 (Poisson extensions of bounded functions) [proved].** Let $g$ be a bounded Borel function on $\mathbb R$ and $\zeta=\xi+i\eta\in\mathbb H$.
Then $P_{\mathbb H}[g]$ is harmonic, $|P_{\mathbb H}[g]|\le\sup|g|$, $P_{\mathbb H}[1]=1$, and $|\nabla P_{\mathbb H}[g](\zeta)|\le\frac1\pi\int|g(t)||t-\zeta|^{-2}dt$. If $S\subset\mathbb R$ is Borel
and $\mathrm{dist}(\zeta,S)\ge d>0$, then $\int_S|t-\zeta|^{-2}dt\le\frac4d$. Always $\int_{\mathbb R}\eta|t-\zeta|^{-2}dt=\pi$.

*Proof.* $\frac{\eta}{|t-\zeta|^2}=\mathrm{Im}\frac1{t-\zeta}$, and for holomorphic $h$, $|\nabla\mathrm{Im}\,h|=|h'|$; here $|h'|=|t-\zeta|^{-2}$. Differentiation under the
integral sign is legitimate because $|t-\zeta|^{-2}\le C_K(1+t^2)^{-1}$ for $\zeta$ in a compact $K\subset\mathbb H$. For $t\in S$,
$|t-\zeta|^2\ge\max(d^2,(t-\xi)^2)$, and $\int_{\mathbb R}\min(d^{-2},(t-\xi)^{-2})dt=\frac2d+\frac2d$. $\square$

**Lemma 1.3 (local and far bounds on $\mathbb T$) [proved].** Let $a,b$ be weights, $\Gamma\subset\mathbb T$ closed, and $f\in L^2(a^{-1})$ vanishing outside $\Gamma$.
1. (local) For every Borel $\Lambda$: $\int_\Lambda|Hf|^2b\,dm\le(\mathrm{ess\,sup}_\Lambda b)(\mathrm{ess\,sup}_\Gamma a)\,\|f\|^2_{L^2(a^{-1})}$.
2. (far) For every $s=e^{i\theta}\in\mathbb T\setminus\Gamma$, $Hf(s)=\int f(t)\bigl(\cot\frac{\theta-\tau}2-i\bigr)dm(t)$ ($t=e^{i\tau}$), absolutely convergent, and
   $|Hf(s)|\le2\int|f(t)||s-t|^{-1}dm(t)$. Consequently, for Borel $\Lambda\subset\mathbb T\setminus\Gamma$,
   $\int_\Lambda|Hf|^2b\,dm\le4\|f\|^2_{L^2(a^{-1})}\int_\Lambda\int_\Gamma a(t)b(s)|s-t|^{-2}dm(t)\,dm(s)$.

*Proof.* (1) $\int_\Lambda|Hf|^2b\le\sup_\Lambda b\,\|Hf\|_2^2=\sup_\Lambda b\,\|f\|_2^2$ (unitarity), and $|f|^2\le(\sup_\Gamma a)|f|^2a^{-1}$. (2) As in Prop. 4.2:
$Hf=\tilde f-i\hat f(0)$; for $s\notin\Gamma$ the truncated conjugate-function integrals are constant for small truncation (the integrand
vanishes near $s$), so the a.e.-defined $\tilde f$ equals the absolutely convergent integral at $s$. $|\cot x-i|=1/|\sin x|$ and
$2|\sin\frac{\theta-\tau}2|=|s-t|$. Cauchy–Schwarz (using that $f=0$ a.e. on $\{a=0\}\cup(\mathbb T\setminus\Gamma)$):
$(\int|f||s-t|^{-1})^2\le\int|f|^2a^{-1}\cdot\int_\Gamma a(t)|s-t|^{-2}dm(t)$. $\square$

**Lemma 1.4 (exact Cayley identity for the far kernel) [proved].** For Borel $A,B\ge0$ on $\mathbb R$, Borel $S,R\subset\mathbb R$, and
$a=A\circ\Phi^{-1}$, $b=B\circ\Phi^{-1}$ on $\mathbb T\setminus\{1\}$:
$$\int_{\Phi(R)}\int_{\Phi(S)}\frac{a(t)b(s)}{|s-t|^2}\,dm(t)\,dm(s)=\frac1{4\pi^2}\int_R\int_S\frac{A(x)B(y)}{(x-y)^2}\,dx\,dy .$$
*Proof.* $|\Phi(x)-\Phi(y)|^2=\frac{4(x-y)^2}{(1+x^2)(1+y^2)}$ and $dm(\Phi(x))\,dm(\Phi(y))=\frac{dx\,dy}{\pi^2(1+x^2)(1+y^2)}$; the conformal factors cancel. $\square$

## 2. The perturbation $U$

### 2.1 Definition
Fix $\kappa=\frac1{100}$. For $N\ge1$ put
$$A_N=\{t:\mathrm{dist}(t,L_N)<8^{-N}\},\quad B_N=\{t:\mathrm{dist}(t,L_N)<2^{-N-2}\},\quad \ell_N=\tfrac{c_0}4\,24^{-N}=\tfrac{c_0}4\lambda_N3^{-N},$$
$D_{\hat z}=[\hat z-\ell_N,\hat z+\ell_N]$ for $\hat z\in\widehat Z_N:=T_N(Z_{<N})$, $\mathcal D_N=\bigcup_{\hat z\in\widehat Z_N}D_{\hat z}$ ("dips"), and the levels
$$u_N=\frac{\epsilon_N}{16}=\frac{c_0^2\,9^{-N}}{256},\qquad a_N=\kappa N^28^{-N},\qquad b_N=\kappa2^{-N/2}.$$
Define $U:\mathbb R\to(0,\kappa]$ by
$$U=u_N\ \text{on}\ \mathcal D_N,\qquad U=a_N\ \text{on}\ A_N\setminus\mathcal D_N,\qquad U=b_N\ \text{on}\ B_N\setminus A_N,\qquad U=\kappa\ \text{on}\ \mathbb R\setminus\textstyle\bigcup_NB_N ,$$
and $u$ on $\mathbb T$ by $u\circ\Phi=U$, $u(1)=\kappa$. The new pair is
$$\tilde w=w+u,\qquad\tilde v=v+u,\qquad\text{i.e.}\qquad\widetilde W=W+U,\ \ \widetilde V=V+U\ \text{on}\ \mathbb R,$$
with Poisson extensions $\widetilde{\mathcal W}=\mathcal W+\mathcal U$, $\widetilde{\mathcal V}=\mathcal V+\mathcal U$, $\mathcal U=P_{\mathbb H}[U]$ (Lemma 1.1(2)).

Heuristics: $U$ must be (i) $\lesssim\epsilon_N(\frac92)^{k}/s_z\cdot$const on the smeared atoms, where $W\simeq s_z/\epsilon_N$ (local part of the pair
$(w,u)$); (ii) $\lesssim(\frac49)^N$ on the support of $\widehat V_N$, where $V\lesssim(\frac94)^N$ (local part of $(u,v)$); (iii) $\lesssim8^N\eta$ in
Poisson average at the bottom of the cones $\widehat S_z$, where $\eta\gtrsim\lambda\epsilon_N$ (lower bound for $H_0$); (iv) $\int U^{-1}<\infty$.
A constant on $A_N$ cannot satisfy (i), (iii) and (iv) at once, because $|A_N|\simeq8^{-N}$ while (i), (iii) force $U\lesssim9^{-N}$ near the
atoms; the dips have total length $\simeq2^N24^{-N}$, which is $\ll9^{-N}$.

### 2.2 Geometry
**Lemma 2.1 [proved].** For all $N\ge1$:
1. the sets $B_N$ are pairwise disjoint, $\bigcup_NB_N\subset(0,1)$, and $A_N\subset B_N$;
2. the dips $D_{\hat z}$, $\hat z\in\widehat Z_N$, are pairwise disjoint subsets of $L_N\subset A_N$, and $T_N(J_z)\subset D_{\hat z}$ with
   $\mathrm{dist}(T_N(J_z),\mathbb R\setminus D_{\hat z})\ge\ell_N-\lambda\epsilon_N\ge\ell_N/2$;
3. $0<u_N\le a_N\le b_N\le\kappa$; hence $0<U\le\kappa$, $U\le a_N$ on $A_N$, and $U\le\kappa$ on $\mathbb R\setminus B_N$;
4. if $x\in T_N([0,1])$, or $x\in\mathrm{supp}\,\widehat V_N$, or $\zeta\in\widehat S_z$ for some $z\in Z_{<N}$, then (with $x$ replaced by $\zeta$ in the last case)
   $\mathrm{dist}(x,\mathbb R\setminus A_N)\ge8^{-N}$ and $\mathrm{dist}(x,\mathbb R\setminus B_N)\ge2^{-N-2}$.

*Proof.* (1) $L_{N+1}$ lies to the left of $L_N$. The left end of $B_N$ minus the right end of $B_{N+1}$ is
$2^{-N}(1-\frac14-\frac12-\frac18)-8^{-N}(\frac1{16}+\frac{17}{128})=\frac{2^{-N}}8-\frac{25}{128}8^{-N}\ge\frac{39}{512}2^{-N}>0$, using $8^{-N}\le\frac142^{-N}$.
The left end of $B_N$ is $\frac342^{-N}-\frac{8^{-N}}{16}>0$, and the right end of $B_1$ is $\frac12+\frac{17}{128}+\frac18<1$.
$8^{-N}\le2^{-N-2}$ for $N\ge1$. (2) $\hat z\in T_N((0,1))$ and $\ell_N\le\lambda/16$, so $D_{\hat z}\subset L_N$. For $\hat z\ne\hat z'$ in $\widehat Z_N$,
$|\hat z-\hat z'|=\lambda|z-z'|\ge\lambda(\delta_z+\delta_{z'})\ge2c_0\lambda3^{-N}>2\ell_N$ (by (6.1), $k\le N-1$). The half-width of $T_N(J_z)$ is
$\lambda\epsilon_N=\frac{c_0^2}{16}72^{-N}\le\frac12\ell_N$. (3) $u_N\le a_N$ is clear; $a_N\le b_N$ iff $N^2\le(8/\sqrt2)^N$, true for $N\ge1$;
$b_N\le\kappa$. The values of $U$ on $A_N$ are $u_N$ and $a_N$; off $B_N$ they are $\kappa$ or $u_M,a_M,b_M$ ($M\ne N$), all $\le\kappa$.
(4) $\mathrm{dist}(T_N([0,1]),\mathbb R\setminus L_N)=\frac{\lambda}{16}$ and $\mathrm{supp}\,\widehat V_N\subset T_N([-\epsilon_N,1+\epsilon_N])$ with $\epsilon_N<\frac1{16}$, so these points
lie in $L_N$, at distance $\ge8^{-N}$ from $\mathbb R\setminus A_N$ and $\ge2^{-N-2}$ from $\mathbb R\setminus B_N$. For $\zeta\in\widehat S_z$: $|\zeta-\hat z|\le\rho\lambda/3<\lambda/16$,
so $\mathrm{dist}(\zeta,\mathbb R\setminus A_N)\ge\frac\lambda{16}+8^{-N}-\frac{\rho\lambda}3\ge8^{-N}$, and likewise for $B_N$. $\square$

All inequalities of Lemma 2.1 were also checked in exact rational arithmetic for $N\le60$ (`code_B/check_B.py`) [numerical cross-check].

<!-- CONTINUE -->
