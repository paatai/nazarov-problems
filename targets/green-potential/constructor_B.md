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

## 3. Integrability: the new pair is in (R4)

**Lemma 3.1 [proved].** $0<u\le\kappa$ on $\mathbb T$, $\int_{\mathbb T}u^{-1}dm\le9\cdot10^4$, and $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1(\mathbb T)$. Moreover $\tilde w,\tilde v\ge u>0$
everywhere, so $(\tilde w,\tilde v)$ is in (R4), hence in (R2), (R3) and (R5).

*Proof.* By Lemma 1.1(1), $\int_{\mathbb T}u^{-1}dm=\frac1\pi\int_{\mathbb R}U^{-1}\frac{dt}{1+t^2}$. We split $\mathbb R$ by Lemma 2.1(1):
* dips: $\#\widehat Z_N=\sum_{k<N}2^k=2^N-1$ and $\frac{2\ell_N}{u_N}=\frac{128}{c_0}(\frac38)^N$, so $\int_{\mathcal D_N}U^{-1}\le\frac{128}{c_0}(\frac34)^N$, with sum $\le\frac{384}{c_0}$;
* $A_N\setminus\mathcal D_N$: $|A_N|=\frac{25}88^{-N}$, so the integral is $\le\frac{25}{8\kappa N^2}$, with sum $\le\frac{25\pi^2}{48\kappa}\le514.1$;
* $B_N\setminus A_N$: $|B_N|=\frac988^{-N}+2^{-N-1}$, so the integral is $\le\kappa^{-1}2^{N/2}(\frac988^{-N}+2^{-N-1})$, with sum $\le145$;
* the rest: $U=\kappa$, and $\int_{\mathbb R}\frac{dt}{1+t^2}=\pi$, giving $\le\pi/\kappa$.

Using $\frac1{1+t^2}\le1$ in the first three items, $\int_{\mathbb R}U^{-1}\frac{dt}{1+t^2}\le\frac{384}{c_0}+514.1+145+100\pi\le2.81\cdot10^5$, and dividing by $\pi$
gives the bound. Then $\tilde w^{-1}\le u^{-1}$, $\tilde v^{-1}\le u^{-1}$, and $\tilde w=w+u$, $\tilde v=v+u$ are integrable since $w,v\in L^1$ and $u\le\kappa$. Finally,
$\log\tilde w\le\tilde w$ and $-\log\tilde w\le\tilde w^{-1}$ give (R5). $\square$

## 4. Boundedness of $H:L^2(\tilde w^{-1})\to L^2(\tilde v)$

Write $\|H\|_{a,b}=\|H\|_{L^2(a^{-1})\to L^2(b)}\in[0,\infty]$ (Definition 2.4 of the paper: the supremum of $\|Hf\|_{L^2(b)}$ over
$\|f\|_{L^2(a^{-1})}\le1$, where $L^2(a^{-1})\subset L^1$ and $Hf=\tilde f-i\hat f(0)$).

### 4.1 Splitting
**Lemma 4.1 (exact splitting inequality) [proved].** For weights $a_1,a_2,b_1,b_2$,
$$\|H\|^2_{a_1+a_2,\ b_1+b_2}\le\sum_{i,j\in\{1,2\}}\|H\|^2_{a_i,b_j}.$$
*Proof.* Let $f\in L^2((a_1+a_2)^{-1})$, and put $f_i=fa_i/(a_1+a_2)$, with $f_i=0$ where $a_1+a_2=0$ (there $f=0$ a.e.). Then $f_i$ vanishes on
$\{a_i=0\}$, $f=f_1+f_2$, and $|f_i|^2a_i^{-1}=|f|^2a_i(a_1+a_2)^{-2}$, so $\|f_1\|^2_{L^2(a_1^{-1})}+\|f_2\|^2_{L^2(a_2^{-1})}=\|f\|^2_{L^2((a_1+a_2)^{-1})}$. As $H$ is linear on $L^1$,
$Hf=Hf_1+Hf_2$ a.e., and for each $j$, by the Cauchy–Schwarz inequality in $i$,
$\|Hf\|_{L^2(b_j)}\le\sum_i\|H\|_{a_i,b_j}\|f_i\|_{L^2(a_i^{-1})}\le(\sum_i\|H\|^2_{a_i,b_j})^{1/2}\|f\|_{L^2((a_1+a_2)^{-1})}$. Square and add over $j$, using
$\|Hf\|^2_{L^2(b_1+b_2)}=\sum_j\|Hf\|^2_{L^2(b_j)}$. $\square$

This is the inequality behind the paper's remark in §8 ("bounded for the four pairs"), with constant $1$ in front of each term. With
$a_1=w$, $b_1=v$, $a_2=b_2=u$:
$$\|H\|^2_{\tilde w,\tilde v}\le\|H\|^2_{w,v}+\|H\|^2_{u,v}+\|H\|^2_{w,u}+\|H\|^2_{u,u}.\tag{4.1}$$
By (C1), $\|H\|^2_{w,v}\le\frac4{\pi^2}(2(\mathfrak N+1)^2+3)$. By (C2), $\|H\|_{u,u}\le\|u\|_\infty\le\kappa$.

### 4.2 The pair $(u,v)$
**Proposition 4.2 [proved].** $\|H\|^2_{u,v}\le B_{uv}^2:=2\max_{M\ge1}C_V(\frac94)^Ma_M+\frac2{\pi^2}\sum_{M\ge1}(2b_M+8\kappa4^{-M})\le4.585$, where
$C_V=2(16/c_0^2)^{1-\alpha}\le722$.

*Proof.* (i) $\sup\widehat V_M=\sup V_M\le C_V(\frac94)^M$: by (C3), $V_M(x)\le\frac{4\epsilon_M^\alpha}{2\epsilon_M}=2\epsilon_M^{\alpha-1}=2(16/c_0^2)^{1-\alpha}\,9^{M(1-\alpha)}$, and $9^{1-\alpha}=\frac94$.

(ii) Let $f\in L^2(u^{-1})$ and let $v_M$ be the weight with $v_M\circ\Phi=\widehat V_M$. The supports $\mathrm{supp}\,\widehat V_M\subset L_M$ are disjoint, so
$\|Hf\|^2_{L^2(v)}=\sum_M\int|Hf|^2v_M\,dm$. Fix $M$ and split $f=f^{\rm loc}_M+f^{\rm far}_M$, $f^{\rm loc}_M=f\mathbf 1_{\Phi(A_M)}$. Local part, by Lemma 1.3(1) (which needs no
closedness) and $U\le a_M$ on $A_M$:
$\int|Hf^{\rm loc}_M|^2v_M\,dm\le C_V(\frac94)^Ma_M\|f\mathbf 1_{\Phi(A_M)}\|^2_{L^2(u^{-1})}$.
Far part: $f^{\rm far}_M$ vanishes outside the closed set $\Gamma=\Phi(\mathbb R\setminus A_M)\cup\{1\}$, and $\Lambda=\Phi(\mathrm{supp}\,\widehat V_M)$ is disjoint from $\Gamma$. By
Lemmas 1.3(2) and 1.4,
$$\int_\Lambda|Hf^{\rm far}_M|^2v_M\,dm\le\frac{\|f\|^2_{L^2(u^{-1})}}{\pi^2}\int\widehat V_M(y)\int_{\mathbb R\setminus A_M}\frac{U(x)\,dx}{(x-y)^2}\,dy .$$
For $y\in\mathrm{supp}\,\widehat V_M$, Lemma 2.1(4) gives $\mathrm{dist}(y,\mathbb R\setminus A_M)\ge8^{-M}$ and $\mathrm{dist}(y,\mathbb R\setminus B_M)\ge2^{-M-2}$; since $U=b_M$ on $B_M\setminus A_M$ and
$U\le\kappa$ off $B_M$, the inner integral is $\le2b_M8^M+2\kappa2^{M+2}$. With $\|\widehat V_M\|_1=8^{-M}$ the far part is
$\le\pi^{-2}(2b_M+8\kappa4^{-M})\|f\|^2_{L^2(u^{-1})}$.

(iii) $\int|Hf|^2v_M\le2(\text{local})+2(\text{far})$; summing over $M$ and using $\sum_M\|f\mathbf 1_{\Phi(A_M)}\|^2\le\|f\|^2$ (the $A_M$ are disjoint) gives the
bound. Numerically, $\max_MC_V(\frac94)^Ma_M=\max_M C_V\kappa M^2(\frac9{32})^M$ is attained at $M=2$ and is $\le2.2845$, and the sum is $\le0.0750$. $\square$

### 4.3 The pair $(w,u)$
**Proposition 4.3 [proved].** $\|H\|^2_{w,u}\le B_{wu}^2:=\frac1{16}+\frac{2304}{35\pi^2}\sum_Nu_N|\mathcal D_N|+\frac9{5\pi^2}\sum_N\bigl(4\cdot8^{-N}\frac{a_N}{\ell_N}+2b_N+8\kappa4^{-N}\bigr)\le45.01.$

*Proof.* Let $f\in L^2(w^{-1})$. Then $f=0$ a.e. outside $\{w>0\}\subset\Phi(\bigcup_N\bigcup_{z}T_N(J_z))$. Put $f_N=f\mathbf 1_{\Phi(T_N([0,1]))}$, so that $f=\sum_Nf_N$ and
$\sum_N\|f_N\|^2_{L^2(w^{-1})}=\|f\|^2_{L^2(w^{-1})}$. Write $\mathcal D=\bigcup_N\mathcal D_N$ and split the target circle into the arcs $\Phi(\mathcal D_N)$ and the rest $\Lambda_0$.

(i) Target $\Phi(\mathcal D_N)$, source $f_N$. On $\Phi(T_N([0,1]))$, $w=\widehat W_N\circ\Phi^{-1}\le\max_z\frac{s_z}{2\epsilon_N}\le\frac1{2\epsilon_N}$, and $u=u_N=\frac{\epsilon_N}{16}$ on $\Phi(\mathcal D_N)$. By Lemma 1.3(1),
$\int_{\Phi(\mathcal D_N)}|Hf_N|^2u\,dm\le\frac1{32}\|f_N\|^2_{L^2(w^{-1})}$.

(ii) Target $\Phi(\mathcal D_N)$, source $f-f_N$. It vanishes outside the closed set $\Gamma_N=\Phi(\{0\}\cup\bigcup_{M\ne N}\bigcup_zT_M(J_z))$, which is disjoint
from $\Phi(\mathcal D_N)$. For $y\in\mathcal D_N\subset L_N$ and $x\in L_M$, $|x-y|\ge d_{NM}\ge2^{-\min(N,M)-2}$ (paper, (7.1)). By Lemmas 1.3(2) and 1.4,
$$\int_{\Phi(\mathcal D_N)}|H(f-f_N)|^2u\,dm\le\frac{\|f\|^2}{\pi^2}\,u_N|\mathcal D_N|\sum_{M\ne N}\tfrac958^{-M}4^{\min(N,M)+2}\le\frac{1152}{35\pi^2}\,u_N|\mathcal D_N|\,\|f\|^2,$$
since $\sum_{M<N}2^{-M}+4^N\sum_{M>N}8^{-M}\le1+\frac17$.

(iii) Target $\Lambda_0=\mathbb T\setminus(\{-1\}\cup\bigcup_N\Phi(\mathcal D_N))$, source $f$. It vanishes outside the closed set $\Gamma=\Phi(\{0\}\cup\bigcup_{N,z}T_N(J_z))$ (the
intervals $T_N(J_z)$ accumulate only at $0$, and $\Phi(0)=-1$), and $\Gamma\cap\Lambda_0=\emptyset$ because $T_N(J_z)\subset D_{\hat z}$. By Lemmas 1.3(2) and 1.4,
$$\int_{\Lambda_0}|Hf|^2u\,dm\le\frac{\|f\|^2}{\pi^2}\sum_N\int\widehat W_N(x)\int_{\mathbb R\setminus\mathcal D}\frac{U(y)\,dy}{(x-y)^2}\,dx .$$
Let $x\in T_N(J_z)$. On $A_N\setminus\mathcal D_N\subset\mathbb R\setminus D_{\hat z}$ we have $U=a_N$ and $|x-y|\ge\ell_N/2$ (Lemma 2.1(2)); on $B_N\setminus A_N$, $U=b_N$ and
$|x-y|\ge8^{-N}$; off $B_N$, $U\le\kappa$ and $|x-y|\ge2^{-N-2}$ (Lemma 2.1(4)). As $\int_{|y-x|\ge d}(x-y)^{-2}dy=\frac2d$, the inner integral is
$\le\frac{4a_N}{\ell_N}+2b_N8^N+8\kappa2^N$, and $\|\widehat W_N\|_1\le\frac958^{-N}$.

(iv) Adding, with $(\alpha+\beta)^2\le2\alpha^2+2\beta^2$ on each $\Phi(\mathcal D_N)$:
$\|Hf\|^2_{L^2(u)}\le\sum_N\bigl(\frac2{32}\|f_N\|^2+\frac{2304}{35\pi^2}u_N|\mathcal D_N|\|f\|^2\bigr)+\frac9{5\pi^2}\sum_N(4\cdot8^{-N}\frac{a_N}{\ell_N}+2b_N+8\kappa4^{-N})\|f\|^2\le B^2_{wu}\|f\|^2$.

Numerics: $8^{-N}\frac{a_N}{\ell_N}=\frac{4\kappa}{c_0}N^2(\frac38)^N$ and $\sum_NN^2(\frac38)^N=\frac{264}{125}$, so $\sum_N8^{-N}\frac{a_N}{\ell_N}=\frac{4\kappa}{c_0}\cdot\frac{264}{125}=61.586$;
$\sum_N2b_N=\frac{2\kappa}{\sqrt2-1}\le0.0483$; $\sum_N8\kappa4^{-N}=\frac{8\kappa}3$; $\sum_Nu_N|\mathcal D_N|\le\sum_N\frac{c_0^3}{512}108^{-N}<10^{-13}$. Hence
$B_{wu}^2\le\frac1{16}+\frac9{5\pi^2}(246.35+0.049+0.027)+10^{-12}\le45.01$. $\square$

*Why the dips are needed.* Step (i) is the only place where the size of $U$ next to the atoms enters; it forces $U\lesssim\epsilon_N$ on
neighbourhoods of the smeared atoms. Remark B0 / §7.1 shows that this is necessary, not an artefact of the proof.

### 4.4 Conclusion
**Theorem 4.4 [proved].** $H$ is bounded from $L^2(\tilde w^{-1})$ to $L^2(\tilde v)$ and
$$\|H\|^2_{\tilde w,\tilde v}\le\frac4{\pi^2}\bigl(2(\mathfrak N+1)^2+3\bigr)+B_{uv}^2+B_{wu}^2+\kappa^2\le\frac4{\pi^2}\bigl(2(\mathfrak N+1)^2+3\bigr)+49.6 .$$
*Proof.* (4.1), (C1), (C2), Propositions 4.2 and 4.3. $\square$

<!-- CONTINUE -->
