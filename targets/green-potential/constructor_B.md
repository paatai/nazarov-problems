# Constructor B — green-potential (N006), Problems 8.3 and 8.4 of the paper: a counterexample in the class (R4)

Author: Curated by Paata Ivanisvili. Version 1 (written incrementally). Tags: **[proved]** (written proof here, audit pending),
**[conditional on X]**, **[numerical]** (evidence only), **[failed]**.

"The paper" is `paper/green-potential/main.tex` (FINAL version). Its numbering is used throughout: Lemma 2.6 (transfer), (2.3) (the
identity $Hf\circ\Phi=\frac1\pi\mathcal HF+c_F$), Prop. 4.1, Lemma 6.2 = (G1)–(G4), Prop. 7.3 (glued pair bounded), Lemma 7.4 (cones),
Prop. 7.5 ($\|H_0\|\ge c_\star\sqrt N$), equations (7.1) = `eq:dnm`, (7.3) = `eq:gradP`, (7.4) = `eq:smeared`.

## 0. Results

**Theorem B (main) [proved; the boundedness part is conditional on the paper's Prop. 7.3, exactly as Theorem D is].** There are
weights $\tilde w,\tilde v$ on $\mathbb T$ with $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1(\mathbb T)$ (class (R4); hence also (R2), (R3), (R5)) such that
$H:L^2(\tilde w^{-1})\to L^2(\tilde v)$ is bounded, $\|H\|^2\le\frac4{\pi^2}(2(\mathfrak N+1)^2+3)+49.6$, and, for every $N\ge13$:

1. $\|H_0\|_{L^2(\tilde w^{-1})\to L^2(\tilde v)}\ge\theta c_\star\sqrt N\ge\frac12c_\star\sqrt N$ ($\theta\ge0.5127$, $c_\star$ as in the paper's Prop. 7.5); so $\|H_0\|=\infty$ and (8.4) fails;
2. at the point $z_N=\Phi(T_N(\frac12+i))\in\mathbb D$ the four ratios
   $\frac{G(|\tilde v'|^2\tilde w)}{\tilde v}$, $\frac{G(|\tilde w'|^2\tilde v)}{\tilde w}$, $\frac{\mathbf M}{\tilde w}$, $\frac{\mathbf N}{\tilde v}$ are at least $1.2\cdot10^{-12}N$, $9.3\cdot10^{-3}N$, $3.5\cdot10^{-12}N$, $2.0\cdot10^{-16}N$;
   so (8.2), (8.3), (8.5) and (8.6) all fail ($\mathbf M,\mathbf N$ are the potentials $M,N$ of NTV Theorem 8.3, renamed to avoid a clash with
   the copy index).

Here $\tilde w=w+u$, $\tilde v=v+u$, where $(w,v)$ is the glued pair of Theorem D of the paper (unchanged, all copies $n\ge1$)
and $u$ is an explicit bounded piecewise constant function with $u^{-1}\in L^1(\mathbb T)$ (§2). All constants are explicit.

**Consequences.** Problem 8.3 of the paper (finiteness of $\|H_0\|$) has a negative answer in the classes (R2), (R3), (R4), (R5), and
Problem 8.4 ((8.2), (8.3), (8.5), (8.6) in (R4)) has a negative answer, by one pair. Together with Theorem A: in the class (R4),
boundedness of $H$ implies (8.1) and none of (8.2)–(8.6). The doubling case of Problems 8.3–8.4 stays open (§7.2).

**Remark B0 [proved].** Sketch S3 of `audit_hostile.md`, taken verbatim with the paper's constants, fails: if $U\ge N^28^{-N}$ on the
$8^{-N}$-neighbourhood of copy $N$ for infinitely many $N$, then $H:L^2((w+u)^{-1})\to L^2(v+u)$ is unbounded (Cor. 7.2). S3 was designed
for the smoothing scale $\epsilon3^{-N}$ of `constructor_A.md`; the paper smooths at the much smaller scale $\epsilon_N=c_0^29^{-N}/16$. The
repair is to give $U$ narrow dips at the atoms (§2). The same lemma shows that adding one function to both weights of Theorem D can
never give a doubling counterexample (Cor. 7.3).

**Main structural points of the proof.**
* Splitting (§4.1, exact form): $\|H\|^2_{(w+u,v+u)}\le\|H\|^2_{(w,v)}+\|H\|^2_{(u,v)}+\|H\|^2_{(w,u)}+\|H\|^2_{(u,u)}$.
* Cross pairs (§§4.2–4.3): unitarity of $H$ on $L^2(\mathbb T)$ for the local parts; for the far parts the pointwise bound
  $|Hf(s)|\le2\int|f(t)||s-t|^{-1}dm(t)$ and the exact identity
  $\iint a(t)b(s)|s-t|^{-2}\,dm\,dm=\frac1{4\pi^2}\iint A(x)B(y)(x-y)^{-2}\,dx\,dy$ under the Cayley map.
* Lower bound (§5): on the cones $\widehat S_z$ of Lemma 7.4, $P_{\mathbb H}[U]\le u_N+\Xi_N\eta$ and $|\nabla P_{\mathbb H}[U]|\le\Xi_N$
  with $\Xi_N\le8^N/25$ for $N\ge13$, which is small against every main term of Lemma 7.4. The test norms in $\|H_0\|$ only decrease
  when the weights increase ($g$ is measured in $L^2(v^{-1})$).
* Green potentials (§6): on the same cones, $|\widetilde{\mathcal W}'||\widetilde{\mathcal V}'|\gtrsim|\zeta-\hat z|^{-2}$ (because $s_z(\frac92)^{k(z)}=1$), which gives $\mathbf K\gtrsim1$ there; the
  four potentials at $z_N$ then grow like $N$, through the number of atoms or through $\int r^{-2}dA$ over a cone ($\log9^N$).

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

**Lemma 1.3 (local and far bounds on $\mathbb T$) [proved].** Let $a,b$ be weights, $\Gamma\subset\mathbb T$ Borel (closed in part 2), and $f\in L^2(a^{-1})$ vanishing
outside $\Gamma$.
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

Heuristics: $U$ must be (i) $\lesssim\epsilon_N/s_z$ next to the smeared atoms of copy $N$, where $W=s_z/(2\epsilon_N)$ (local part of the pair
$(w,u)$; Lemma 7.1 shows this is necessary); (ii) $\lesssim(\frac49)^N$ on the support of $\widehat V_N$, where $V\lesssim(\frac94)^N$ (local part of $(u,v)$); (iii) $\lesssim8^N\eta$ in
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

## 5. The lower bound for $H_0$ survives

Throughout this section $N\ge13$, $z\in Z_{<N}$, $k=k(z)$, $\zeta=\xi+i\eta\in\widehat S_z$, $r=|\zeta-\hat z|$, and
$$\Xi_N=\frac4\pi\Bigl(\frac{a_N}{\ell_N}+b_N8^N+4\kappa2^N\Bigr),\qquad\frac{\Xi_N}{8^N}=\frac4\pi\Bigl(\frac{4\kappa}{c_0}N^2\bigl(\tfrac38\bigr)^N+\kappa2^{-N/2}+4\kappa4^{-N}\Bigr).$$

**Lemma 5.1 ($\mathcal U$ on the cones) [proved].** For every $N\ge1$ and $\zeta\in\widehat S_z$: $0<\mathcal U(\zeta)\le u_N+\Xi_N\eta$ and $|\nabla\mathcal U(\zeta)|\le\Xi_N$.
Moreover $\Xi_N\le8^N/25$ for every $N\ge13$.

*Proof.* $\mathcal U=u_N+P_{\mathbb H}[U-u_N]$ and $\nabla\mathcal U=\nabla P_{\mathbb H}[U-u_N]$. The function $g=U-u_N$ vanishes on $\mathcal D_N\supset D_{\hat z}$, and
$|g|\le a_N$ on $A_N\setminus\mathcal D_N$, $|g|\le b_N$ on $B_N\setminus A_N$, $|g|\le\kappa$ off $B_N$ (Lemma 2.1(3); $0<U,u_N\le$ the respective level). For $t\in\mathbb R$,
$|t-\hat z|\le|t-\xi|+|\xi-\hat z|\le|t-\xi|+\eta\le\sqrt2|t-\zeta|$ because $\zeta$ is in the cone; hence
$\int_{\mathbb R\setminus D_{\hat z}}|t-\zeta|^{-2}dt\le2\int_{|t-\hat z|\ge\ell_N}|t-\hat z|^{-2}dt=\frac4{\ell_N}$. By Lemma 2.1(4) and Lemma 1.2,
$\int_{\mathbb R\setminus A_N}|t-\zeta|^{-2}dt\le4\cdot8^N$ and $\int_{\mathbb R\setminus B_N}|t-\zeta|^{-2}dt\le4\cdot2^{N+2}$. So
$\frac1\pi\int|g(t)||t-\zeta|^{-2}dt\le\Xi_N$, and Lemma 1.2 gives both bounds (for $\mathcal U$ multiply by $\eta$). The sequence $\Xi_N/8^N$ is decreasing
for $N\ge3$ (each term is), and at $N=13$ it equals $0.01834\le\frac1{25}$ (at $N=12$ it is $0.0415$). $\square$

Constants: $\delta_1=\frac{2\pi\rho^2}{225}\le8.3\cdot10^{-10}$, $\delta_2=\frac{\pi c_0^2\rho}{384}6^{-N}\le10^{-21}$, $\delta_3=\frac{\delta_1}6+\frac{\delta_2}3$,
$$\theta_a=\frac{1-\delta_1}{1+\delta_3}\ge1-10^{-9},\qquad\theta_b=1-\frac{25\pi}{192}\ge0.5909,\qquad\theta_d=\frac2{2+\frac{25\pi}{512\sqrt2}+\frac\pi{16}}\ge0.8677 .$$

**Lemma 5.2 (perturbed cone lemma) [proved].** For $N\ge13$, $z\in Z_{<N}$, $\zeta\in\widehat S_z$:
* (a~) $|\nabla\widetilde{\mathcal W}(\zeta)|\ge\frac12(1-\delta_1)\frac{\lambda s_z}{\pi r^2}$ and $\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}\le\widetilde{\mathcal W}(\zeta)\le3(1+\delta_3)\frac{\lambda s_z\eta}{\pi r^2}$; hence $\frac{|\widetilde{\mathcal W}'(\zeta)|}{\widetilde{\mathcal W}(\zeta)}\ge\frac{\theta_a}{12\eta}$;
* (b~) $|\widetilde{\mathcal V}'(\zeta)|\ge\theta_b\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$;
* (d~) $P_{\mathbb H}[\widehat V_N](\zeta)\le\widetilde{\mathcal V}(\zeta)\le\frac2{\theta_d}P_{\mathbb H}[\widehat V_N](\zeta)$.

*Proof.* Three lower bounds on $\widehat S_z$: (I) $\frac{\lambda s_z}{\pi r^2}\ge\frac{9\cdot2^k}{\pi\rho^2\lambda}\ge\frac{9\cdot8^N}{\pi\rho^2}$, since $r\le\rho\lambda3^{-k-1}$;
(II) $\frac{\lambda s_z\eta}{\pi r^2}\ge\frac{\lambda s_z}{2\pi r}\ge\frac{3(2/3)^k}{2\pi\rho}\ge\frac3{2\pi\rho}(\frac23)^N$, since $\eta\ge r/\sqrt2$; (III) $P_{\mathbb H}[\widehat V_N](\zeta)\ge\frac{16}{25}(\frac92)^k\frac\eta{\pi\lambda}\ge\frac{16}{25\pi}8^N\eta$
(C4.d), and $\eta\ge2\sqrt2\lambda\epsilon_N$, so $P_{\mathbb H}[\widehat V_N](\zeta)\ge\frac{32\sqrt2}{25\pi}\epsilon_N$.

(a~) By (C4.a) and Lemma 5.1, $|\nabla\widetilde{\mathcal W}|\ge|\nabla\mathcal W|-|\nabla\mathcal U|\ge\frac12\frac{\lambda s_z}{\pi r^2}-\Xi_N$, and by (I), $\Xi_N\le\frac{8^N}{25}\le\frac{\pi\rho^2}{225}\frac{\lambda s_z}{\pi r^2}=\frac{\delta_1}2\frac{\lambda s_z}{\pi r^2}$.
The lower bound for $\widetilde{\mathcal W}\ge\mathcal W$ is (C4.c) with $\varphi=1$. For the upper bound, $\widetilde{\mathcal W}\le3\frac{\lambda s_z\eta}{\pi r^2}+u_N+\Xi_N\eta$, with
$\Xi_N\eta\le\frac{\delta_1}2\frac{\lambda s_z\eta}{\pi r^2}$ as before and $u_N\le\delta_2\frac{\lambda s_z\eta}{\pi r^2}$ by (II), because $u_N\cdot\frac{2\pi\rho}3(\frac32)^N=\frac{\pi c_0^2\rho}{384}6^{-N}$. Finally
$|\widetilde{\mathcal W}'|=\frac12|\nabla\widetilde{\mathcal W}|$.

(b~) By (C4.b) and Lemma 5.1, $|\nabla\widetilde{\mathcal V}|\ge\frac{192}{625\pi}(\frac92)^k\lambda^{-1}-\frac{8^N}{25}\ge(\frac{192}{625\pi}-\frac1{25})(\frac92)^k\lambda^{-1}=\theta_b\frac{192}{625\pi}(\frac92)^k\lambda^{-1}$, using
$(\frac92)^k\lambda^{-1}\ge8^N$.

(d~) $\widetilde{\mathcal V}\ge\mathcal V\ge P_{\mathbb H}[\widehat V_N]$ by positivity. By (C4.d) and Lemma 5.1, $\widetilde{\mathcal V}\le2P_{\mathbb H}[\widehat V_N]+u_N+\Xi_N\eta$; by (III),
$u_N=\frac{\epsilon_N}{16}\le\frac{25\pi}{512\sqrt2}P_{\mathbb H}[\widehat V_N]$ and $\Xi_N\eta\le\frac{8^N\eta}{25}\le\frac\pi{16}P_{\mathbb H}[\widehat V_N]$. $\square$

**Proposition 5.3 [proved].** For every $N\ge13$,
$$\|H_0\|_{L^2(\tilde w^{-1})\to L^2(\tilde v)}\ge\theta\,c_\star\sqrt N\ge\tfrac12c_\star\sqrt N,\qquad\theta=\theta_a\theta_b\theta_d\ge0.5127,\quad c_\star=\frac{\pi c_4\rho}{27\sqrt2}.$$
Hence $\|H_0\|=\infty$ for the pair $(\tilde w,\tilde v)$.

*Proof.* Take the test functions of the paper's Prop. 7.5: $\varphi=\sum_{z\in Z_{<N}}(\frac32)^{k(z)}\mathbf 1_{T_N(J_z)}$, $F=\varphi\widehat W_N$, $G=\widehat V_N$, $f\circ\Phi=F$,
$g\circ\Phi=G$. They are nonnegative and vanish outside $\Phi([0,1])$. Since $\tilde w\ge w$ and $\tilde v\ge v$, and $f$ vanishes where $w=0$,
$\|f\|^2_{L^2(\tilde w^{-1})}\le\|f\|^2_{L^2(w^{-1})}\le\frac{\lambda N}\pi$ and $\|g\|^2_{L^2(\tilde v^{-1})}\le\|g\|^2_{L^2(v^{-1})}\le\frac\lambda\pi$ (the computation in the paper). By Lemma 1.1(4) for
$(\tilde w,\tilde v)$ and (C4.e) (disjoint cones inside $\{|\zeta|\le2\}$),
$$(H_0f,g)_{(\tilde w,\tilde v)}\ge\frac29\sum_{z\in Z_{<N}}\int_{\widehat S_z}P_{\mathbb H}[F]\,\frac{P_{\mathbb H}[G]}{\widetilde{\mathcal V}}\,\frac{|\widetilde{\mathcal W}'|}{\widetilde{\mathcal W}}\,|\widetilde{\mathcal V}'|\,\eta\,dA .$$
On $\widehat S_z$: $P_{\mathbb H}[F]\ge\frac{16}{25}\varphi_z\frac{\lambda s_z\eta}{\pi r^2}$ (C4.c; $F$ is unchanged), $\frac{P_{\mathbb H}[G]}{\widetilde{\mathcal V}}\ge\frac{\theta_d}2$ (d~), $\frac{|\widetilde{\mathcal W}'|}{\widetilde{\mathcal W}}\ge\frac{\theta_a}{12\eta}$ (a~),
$|\widetilde{\mathcal V}'|\ge\theta_b\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$ (b~). These are the four factors used in the paper's proof, multiplied by $\theta_d,\theta_a,\theta_b$. The remaining
computation is the paper's, word for word, and gives $(H_0f,g)\ge\theta\frac{c_4\rho}{27\sqrt2}\lambda N\ge\theta c_\star\sqrt N\|f\|_{L^2(\tilde w^{-1})}\|g\|_{L^2(\tilde v^{-1})}$. $\square$

**Check of every ingredient (as requested).**
| ingredient of the paper's proof | status for $(\tilde w,\tilde v)$, $N\ge13$ |
|---|---|
| test norms $\|f\|_{L^2(w^{-1})}$, $\|g\|_{L^2(v^{-1})}$ | only decrease (weights increase; $g$ is measured in $L^2(v^{-1})$, Def. of $\|H_0\|$) |
| Lemma 2.6(ii) transfer | holds for arbitrary weights (Lemma 1.1(4)); the support hypothesis on $W,V$ is not needed |
| Lemma 7.4(c) | unchanged (concerns $F$ only) |
| Lemma 7.4(a): $\lvert\mathcal W'\rvert/\mathcal W\ge1/(12\eta)$ | factor $\theta_a\ge1-10^{-9}$; margin: $\Xi_N/(\frac12\frac{\lambda s_z}{\pi r^2})\le8.3\cdot10^{-10}$, $u_N/(\frac{\lambda s_z\eta}{\pi r^2})\le10^{-21}$ |
| Lemma 7.4(b) | factor $\theta_b\ge0.59$ (uniform); binding constraint is $\Xi_N\le8^N/25$ against $\frac{192}{625\pi}8^N\approx0.098\cdot8^N$ |
| Lemma 7.4(d) | factor $\theta_d\ge0.87$; margins $u_N\le0.109\,P_{\mathbb H}[\widehat V_N]$, $\Xi_N\eta\le0.197\,P_{\mathbb H}[\widehat V_N]$ |
| disjointness, $\int_{\widehat S_z}\eta r^{-2}$ | unchanged (geometry) |

For $N\le12$, $\Xi_N>8^N/25$, and for $N\le10$ even $\Xi_N>\frac{192}{625\pi}8^N$, so (b~) is not available; this does not matter, since
infinitely many $N$ suffice. The threshold $N_0=13$ comes from the term $a_N/\ell_N$ (the level of $U$ just outside the dips): the
gradient bound wants $a_N\ll8^N\ell_N\simeq3^{-N}$, integrability wants $\sum_N8^{-N}/a_N<\infty$, and $a_N=\kappa N^28^{-N}$ satisfies both
with room ($8^{-N}a_N/\ell_N=\frac{4\kappa}{c_0}N^2(\frac38)^N$).

## 6. Failure of (8.2), (8.3), (8.5), (8.6)

To avoid a clash with the copy index $N$, write $\mathbf K=G(|\tilde w'\tilde v'|)$, $\mathbf M=G(\mathbf K|\tilde w'||\tilde v'|/\tilde v)$, $\mathbf N=G(\mathbf K|\tilde w'||\tilde v'|/\tilde w)$ for the
potentials of NTV Theorem 8.3 for the pair $(\tilde w,\tilde v)$; (8.5) is $\mathbf M\le C\tilde w$ and (8.6) is $\mathbf N\le C\tilde v$. By Lemma 1.1(3) all four potentials are
integrals over $\mathbb H$ against $G_{\mathbb H}$ of densities built from $\widetilde{\mathcal W},\widetilde{\mathcal V}$ and their derivatives $\widetilde{\mathcal W}'=\partial_\zeta\widetilde{\mathcal W}$, $\widetilde{\mathcal V}'$.

Fix $N\ge13$, $\zeta_0=T_N(\frac12+i)=\xi_0+i\lambda$, $z_N=\Phi(\zeta_0)\in\mathbb D$. Let $z_0$ be the atom of generation $0$ ($s_{z_0}=1$), and
$$\widehat S'_z=\{\hat z+re^{i\vartheta}:\ 8\lambda\epsilon_N\le r\le\tfrac12\rho\lambda|G_z|,\ \tfrac\pi3\le\vartheta\le\tfrac{2\pi}3\}\subset\widehat S_z .$$

**Lemma 6.1 [proved].** (i) $\widetilde{\mathcal W}(\zeta_0)\le\frac9{5\pi}+\kappa+\frac{1152}{35\pi}8^{-N}\le0.583$ and $\widetilde{\mathcal V}(\zeta_0)\le\frac1\pi+\kappa+\frac{128}{7\pi}8^{-N}\le0.3284$.
(ii) $G_{\mathbb H}(\zeta_0,\zeta)\ge\frac32\frac\eta\lambda$ for $\zeta\in\widehat S_z$, $z\in Z_{<N}$.

*Proof.* (i) For $g\ge0$, $P_{\mathbb H}[g](\zeta_0)\le\frac{\|g\|_1}{\pi\lambda}$; for $M\ne N$, $\mathrm{dist}(\zeta_0,L_M)\ge d_{NM}\ge2^{-\min(N,M)-2}$, so
$P_{\mathbb H}[\widehat W_M](\zeta_0)\le\frac{\lambda\|\widehat W_M\|_1}{\pi}4^{\min(N,M)+2}$, and $\sum_{M\ne N}8^{-M}4^{\min(N,M)}\le\frac87$; $\mathcal U\le\kappa$. The same for $V$ with $\|\widehat V_M\|_1=8^{-M}$.
(ii) $|\xi_0-\xi|\le|\xi_0-\hat z|+r\le\lambda(\frac12+\frac\rho3)$ and $0\le\lambda-\eta\le\lambda$, so $X=\frac{4\lambda\eta}{|\zeta_0-\zeta|^2}\ge\frac{4}{(\frac12+\frac\rho3)^2+1}\frac\eta\lambda\ge3.1998\frac\eta\lambda$; also
$|\zeta_0-\zeta|\ge\lambda-\eta\ge\lambda(1-\frac\rho3)$ gives $X\le2.3\cdot10^{-4}$. Then $G_{\mathbb H}\ge\frac12\frac X{1+X}\ge1.5995\frac\eta\lambda$. $\square$

**Lemma 6.2 [proved].** For $N\ge13$ and $z\in Z_{<N}$, with $c_d=(1-\delta_1)\theta_b\frac{24}{625\pi^2}\ge2.29\cdot10^{-3}$, $c_K=0.025\,c_d$, and
$C_{\rm up}=(\frac{14}{13})^2\frac8{2-\alpha}(\frac{7c_0}{24})^{\alpha-2}\le3.05\cdot10^5$:
* (a) $|\widetilde{\mathcal W}'(\zeta)||\widetilde{\mathcal V}'(\zeta)|\ge c_d\,|\zeta-\hat z|^{-2}$ for $\zeta\in\widehat S_z$;
* (b) $\mathbf K(\Phi(\zeta))\ge c_K$ for $\zeta\in\widehat S'_z$;
* (c) $P_{\mathbb H}[\widehat V_N](\zeta)\le C_{\rm up}(\frac92)^k\frac\eta{\pi\lambda}$ for $\zeta\in\widehat S_z$; hence $\widetilde{\mathcal V}(\zeta)\le\frac2{\theta_d}C_{\rm up}(\frac92)^k\frac\eta{\pi\lambda}$.

*Proof.* (a) By (a~) and (b~), $|\widetilde{\mathcal W}'||\widetilde{\mathcal V}'|\ge\frac14(1-\delta_1)\frac{\lambda s_z}{\pi r^2}\cdot\theta_b\frac{96}{625\pi}(\frac92)^k\lambda^{-1}=c_d\,s_z(\frac92)^kr^{-2}$, and
$s_z(\frac92)^k=1$.

(b) Let $\zeta\in\widehat S'_z$, $r=|\zeta-\hat z|$. Every $\zeta'\in B(\zeta,r/20)$ lies in $\widehat S_z$: $|\zeta'-\hat z|\in[0.95r,1.05r]\subset[4\lambda\epsilon_N,\rho\lambda|G_z|]$ and
$|\arg(\zeta'-\hat z)-\arg(\zeta-\hat z)|\le\arcsin\frac1{20}<\frac\pi{12}$. For such $\zeta'$, $\eta\ge\frac{\sqrt3}2r$, $\eta'\ge(\frac{\sqrt3}2-\frac1{20})r$, so
$X=\frac{4\eta\eta'}{|\zeta-\zeta'|^2}\ge1600\cdot\frac{\sqrt3}2(\frac{\sqrt3}2-\frac1{20})\ge1130$ and $G_{\mathbb H}(\zeta,\zeta')\ge\frac12\log1131\ge3.515$. By Lemma 1.1(3) and (a),
$\mathbf K(\Phi\zeta)\ge\int_{B(\zeta,r/20)}G_{\mathbb H}(\zeta,\zeta')\frac{c_d\,dA(\zeta')}{|\zeta'-\hat z|^2}\ge3.515\cdot\frac{c_d}{1.1025r^2}\cdot\frac{\pi r^2}{400}\ge0.025\,c_d$.

(c) Put $\zeta'=T_N^{-1}\zeta=\xi'+i\eta/\lambda$. Then $P_{\mathbb H}[\widehat V_N](\zeta)=\frac\eta{\pi\lambda}\int V_N(x)|x-\zeta'|^{-2}dx$. Since $|\xi'-z|\le\rho|G_z|$ and $\delta_z\ge c_0|G_z|$,
$d:=\mathrm{dist}(\xi',E)\ge\frac78c_0|G_z|=\frac{7c_0}{24}3^{-k}\ge\frac{7c_0}83^{-N}$. Hence $\epsilon_N/d\le\frac{c_0^29^{-N}/16}{(7c_0/8)3^{-N}}\le\frac1{14}$, and for $y\in E$,
$|x-y|\le\epsilon_N$ we get $|x-\zeta'|\ge|y-\zeta'|-\epsilon_N\ge\frac{13}{14}|y-\zeta'|$ (as $|y-\zeta'|\ge d$). Writing $V_N(x)=\frac1{2\epsilon_N}\int\mathbf 1_{|x-y|\le\epsilon_N}d\omega(y)$,
$$\int V_N(x)|x-\zeta'|^{-2}dx\le\Bigl(\frac{14}{13}\Bigr)^2\int\frac{d\omega(y)}{|y-\xi'|^2}=\Bigl(\frac{14}{13}\Bigr)^2\int_d^\infty\frac{2\,\omega(B(\xi',s))}{s^3}ds\le\Bigl(\frac{14}{13}\Bigr)^2\frac{8\,d^{\alpha-2}}{2-\alpha}$$
by the layer-cake formula and (C3). Finally $d^{\alpha-2}\le(\frac{7c_0}{24})^{\alpha-2}(3^{2-\alpha})^k=(\frac{7c_0}{24})^{\alpha-2}(\frac92)^k$. The bound for $\widetilde{\mathcal V}$ follows from (d~). $\square$

**Proposition 6.3 [proved].** For every $N\ge13$, at the point $z_N=\Phi(T_N(\frac12+i))$:
1. $G(|\tilde v'|^2\tilde w)(z_N)\ge c_{82}N$ with $c_{82}=\frac1{25}\theta_b^2(\frac{96}{625})^2(\frac\pi4+\frac12)\frac{\rho^2}{\pi^3}\ge4.0\cdot10^{-13}$;
2. $G(|\tilde w'|^2\tilde v)(z_N)\ge c_{83}N$ with $c_{83}=\frac3{25}(1-\delta_1)^2(\frac\pi4+\frac12)\frac{\log3}{\pi^3}\ge5.4\cdot10^{-3}$;
3. $\mathbf M(z_N)\ge c_{85}N$ with $c_{85}=\frac{\pi^2\theta_d\log3}{2C_{\rm up}}c_Kc_d\ge2.0\cdot10^{-12}$;
4. $\mathbf N(z_N)\ge c_{86}N$ with $c_{86}=\frac{\pi^2}{576(1+\delta_3)}c_Kc_d\rho^2\ge6.6\cdot10^{-17}$.

Together with Lemma 6.1(i), the ratios $G(|\tilde v'|^2\tilde w)/\tilde v$, $G(|\tilde w'|^2\tilde v)/\tilde w$, $\mathbf M/\tilde w$, $\mathbf N/\tilde v$ at $z_N$ are at least
$1.2\cdot10^{-12}N$, $9.3\cdot10^{-3}N$, $3.5\cdot10^{-12}N$, $2.0\cdot10^{-16}N$. So (8.2), (8.3), (8.5), (8.6) all fail for $(\tilde w,\tilde v)$.

*Proof.* All integrands are nonnegative, so we may restrict to the disjoint cones; $G_{\mathbb H}(\zeta_0,\cdot)\ge\frac32\frac\eta\lambda$ there (Lemma 6.1(ii)).
Polar coordinates about $\hat z$ ($\eta=r\sin\vartheta$, $\int_{\pi/4}^{3\pi/4}\sin^2\vartheta\,d\vartheta=\frac\pi4+\frac12$) give, with $R=\rho\lambda|G_z|$ and $R_0=4\lambda\epsilon_N\le R/2$:
$\int_{\widehat S_z}\frac{\eta^2}{r^2}dA\ge(\frac\pi4+\frac12)\frac38R^2$, $\int_{\widehat S_z}\frac{\eta^2}{r^4}dA=(\frac\pi4+\frac12)\log\frac R{R_0}$, $|\widehat S'_z|\ge\frac\pi6\cdot\frac34(\frac R2)^2$,
$\int_{\widehat S'_z}r^{-2}dA=\frac\pi3\log\frac{R}{16\lambda\epsilon_N}$ (for $|\widehat S'_z|$ we used $8\lambda\epsilon_N\le\frac R4$, i.e. $32\epsilon_N\le\rho|G_z|$, which holds because
$32\epsilon_N=2c_0^29^{-N}\le16c_03^{-N}\cdot\frac{c_0}83^{-N}\le\frac14\rho|G_z|$). Moreover $\frac R{R_0}=\frac{9^N3^{-k}}{6c_0}$ and
$\frac R{16\lambda\epsilon_N}=\frac{9^N3^{-k}}{24c_0}$, both $\ge9^N$ for $k=0$.

1. By (b~) and (a~), $|\widetilde{\mathcal V}'|^2\widetilde{\mathcal W}\ge\theta_b^2(\frac{96}{625\pi})^2(\frac92)^{2k}\lambda^{-2}\cdot\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}$. Multiplying by $\frac32\frac\eta\lambda$ and integrating over
   $\widehat S_z$: the contribution of $z$ is $\ge\frac32\cdot\frac{16}{25}\cdot\frac38\cdot\frac19\,\theta_b^2(\frac{96}{625})^2\frac{(\pi/4+1/2)\rho^2}{\pi^3}(\frac92)^{2k}s_z9^{-k}=c_{82}2^{-k}$, and
   $\sum_{z\in Z_{<N}}2^{-k(z)}=N$.
2. By (a~) and (d~), $|\widetilde{\mathcal W}'|^2\widetilde{\mathcal V}\ge\frac1{16}(1-\delta_1)^2\frac{(\lambda s_z)^2}{\pi^2r^4}\cdot\frac{16}{25}(\frac92)^k\frac\eta{\pi\lambda}$. For $z=z_0$ the contribution is
   $\ge\frac32\cdot\frac1{25}(1-\delta_1)^2\pi^{-3}(\frac\pi4+\frac12)\log9^N=c_{83}N$.
3. For $z=z_0$ and $\zeta\in\widehat S'_{z_0}$, by Lemma 6.2: $\mathbf K(\Phi\zeta)\frac{|\widetilde{\mathcal W}'||\widetilde{\mathcal V}'|}{\widetilde{\mathcal V}}\ge c_K\cdot\frac{c_d}{r^2}\cdot\frac{\theta_d\pi\lambda}{2C_{\rm up}\eta}$. Multiplying by $\frac32\frac\eta\lambda$ and
   integrating: $\mathbf M(z_N)\ge\frac{3\pi\theta_d}{4C_{\rm up}}c_Kc_d\cdot\frac\pi3\log9^N=c_{85}N$.
4. For $\zeta\in\widehat S'_z$, by Lemma 6.2 and (a~): $\mathbf K\frac{|\widetilde{\mathcal W}'||\widetilde{\mathcal V}'|}{\widetilde{\mathcal W}}\ge c_K\frac{c_d}{r^2}\cdot\frac{\pi r^2}{3(1+\delta_3)\lambda s_z\eta}$. Multiplying by $\frac32\frac\eta\lambda$ and
   integrating over $\widehat S'_z$: the contribution of $z$ is $\ge\frac{\pi c_Kc_d}{2(1+\delta_3)\lambda^2s_z}\cdot\frac\pi{32}\rho^2\lambda^29^{-k-1}=\frac{\pi^2c_Kc_d\rho^2}{576(1+\delta_3)}2^{-k}$; sum over $z$. $\square$

**Remarks.** (1) The mechanisms differ: (8.2) and (8.6) fail because of the number of atoms ($\sum_z2^{-k(z)}=N$), (8.3) and (8.5)
because of the logarithmic integral $\int r^{-2}$ over a single cone from scale $\lambda\epsilon_N$ to $\lambda$ ($\log9^N$). (2) The constants are tiny
because of $\rho^2\approx2.9\cdot10^{-8}$ and $C_{\rm up}$; they were not optimized. (3) The unperturbed glued pair also fails all four
conditions at the same points (same proof with $\mathcal U=0$ and all $\theta$'s equal to $1$); the paper's Theorem D states only the
failure of (8.4). (4) By Theorem A, (8.1) holds for $(\tilde w,\tilde v)$.

## 7. Necessity of the dips; sketch S3; doubling weights

### 7.1 A necessary condition next to the atoms
**Lemma 7.1 [proved].** Let $u_1,u_2$ be weights and suppose $H:L^2((w+u_1)^{-1})\to L^2(v+u_2)$ is bounded with norm $B$. Let $N\ge1$, $z\in Z_{<N}$,
$I=\Phi(T_N(J_z))=\{e^{i\tau}:\tau_1\le\tau\le\tau_2\}$, $\ell=\tau_2-\tau_1$, and $I'=\{e^{i\theta}:\tau_2<\theta\le\tau_2+\ell\}$. Then
$$\frac1{m(I')}\int_{I'}u_2\,dm\le\Bigl(\frac{2\pi}{\log2}\Bigr)^2\frac{2\epsilon_N}{s_z}\,B^2 .$$
*Proof.* On $[0,1]$ the angle $\theta(t)$ of $\Phi(t)$ increases with $\frac{d\theta}{dt}=\frac2{1+t^2}\in[1,2]$, so $\ell\le4\lambda\epsilon_N\le1$. Let $f=\mathbf 1_I$; then
$\|f\|^2_{L^2((w+u_1)^{-1})}\le\int_Iw^{-1}dm=\frac{2\epsilon_N}{s_z}m(I)$. For $s=e^{i\theta}\in I'$, Lemma 1.3(2) (with $\Gamma=I$) gives
$\mathrm{Re}\,Hf(s)=\frac1{2\pi}\int_{\tau_1}^{\tau_2}\cot\frac{\theta-\tau}2\,d\tau$. Here $0<\frac{\theta-\tau}2\le\ell\le1$, and $x\cot x\ge\cot1>\frac12$ on $(0,1]$, so $\cot\frac{\theta-\tau}2\ge\frac1{\theta-\tau}$
and $\mathrm{Re}\,Hf(s)\ge\frac1{2\pi}\log\frac{\theta-\tau_1}{\theta-\tau_2}\ge\frac{\log2}{2\pi}$. Hence $(\frac{\log2}{2\pi})^2\int_{I'}u_2\,dm\le\|Hf\|^2_{L^2(v+u_2)}\le B^2\frac{2\epsilon_N}{s_z}m(I)$, and $m(I)=m(I')$. $\square$

For our $U$: $\Phi^{-1}(I')\subset(\hat z,\hat z+5\lambda\epsilon_N]\subset D_{\hat z}$ (as $\ell_N=\frac4{c_0}3^N\lambda\epsilon_N$), where $U=u_N=\frac{\epsilon_N}{16}$, consistent with Lemma 7.1.

**Corollary 7.2 (S3 verbatim fails) [proved].** If $u'$ is a weight with $u'\ge N^28^{-N}$ on $\Phi(A_N)$ for infinitely many $N$ (S3 of
`audit_hostile.md` puts $U=N^28^{-N}$ on $A_N$), then $H:L^2((w+u')^{-1})\to L^2(v+u')$ is unbounded.

*Proof.* Lemma 7.1 with $u_1=u_2=u'$, $z=z_0$ ($s_{z_0}=1$; $\Phi^{-1}(I')\subset L_N\subset A_N$) gives
$B^2\ge(\frac{\log2}{2\pi})^2\frac{N^28^{-N}}{2\epsilon_N}=(\frac{\log2}{2\pi})^2\frac8{c_0^2}N^2(\frac98)^N\to\infty$. $\square$

S3 was designed for the smoothing scale $\epsilon3^{-N}$ of `constructor_A.md`, at which $N^28^{-N}/(\epsilon3^{-N})\to0$; with the paper's
$\epsilon_N=c_0^29^{-N}/16$ the level of $U$ next to the atoms must be $O(9^{-N})$, while integrability forbids $U\lesssim9^{-N}$ on all of $A_N$
($|A_N|\simeq8^{-N}$). The dips resolve this: they have total length $\simeq2^N24^{-N}=o(9^{-N})$.

### 7.2 Doubling weights: what fails
**Corollary 7.3 [proved].** Let $u'$ be a weight such that $w+u'$ is doubling: $\mu(2J)\le C_d\,\mu(J)$ for all arcs $J$, where $\mu=(w+u')\,dm$ and
$2J$ is the concentric arc of twice the length. Then $H:L^2((w+u')^{-1})\to L^2(v+u')$ is unbounded. So the route suggested at the end
of §8 of the paper (add one function $U$ to both weights of Theorem D) cannot produce a doubling counterexample.

*Proof.* Take $z=z_0$ and $I,I'$ as in Lemma 7.1. Then $I\subset3I'\subset2(2I')$, so $\mu(I)\le C_d^2\mu(I')$. On $I'$, $w=0$ (the preimage lies in
$D_{\hat z}\setminus T_N(J_z)$, where $W=0$), so $\mu(I')=\int_{I'}u'$, while $\mu(I)\ge\int_Iw=\frac{m(I)}{2\epsilon_N}$. Thus the mean of $u'$ over $I'$ is
$\ge C_d^{-2}(2\epsilon_N)^{-1}$, and Lemma 7.1 gives $B^2\ge(\frac{\log2}{2\pi})^2(4C_d^2\epsilon_N^2)^{-1}\to\infty$. $\square$

What a doubling counterexample would need, judging from the proof: in Theorem D the $H_0$ lower bound uses (a) that near $\hat z$, at heights
$\lambda\epsilon_N\lesssim\eta\lesssim\lambda3^{-k}$, $\mathcal W$ is dominated by one smeared atom (so $|\mathcal W'|/\mathcal W\simeq1/\eta$ on a long range of scales), and (b)
that $V$ has no mass within distance $\simeq\lambda3^{-k}$ of $\hat z$ (so $|\mathcal V'|\simeq\mathcal V/\eta$ and $P_{\mathbb H}[g]/\mathcal V\gtrsim1$). A doubling $w$ has, in every annulus around $\hat z$,
mass comparable to that of the next annulus, and a doubling $v$ cannot vanish on the gap $G_z$. Whether (a), (b) can be replaced by
weaker multi-scale estimates compatible with doubling, while keeping $H$ bounded (now without the separation that makes the far
parts of the cross pairs small), is not addressed here. Problems 8.3 and 8.4 for doubling weights remain **open**.

## 8. Numerical cross-checks [numerical]
`code_B/check_B.py` (single-threaded, exact rationals or 40-digit arithmetic; output in `code_B/check_B_output.txt`) recomputes every
constant above. It is a check of arithmetic only; every inequality is proved in the text. Output summary:
* Lemma 2.1: all inequalities hold in exact arithmetic for $N\le60$ (they are proved for all $N$).
* §3: $\sum(2^N-1)2\ell_N/u_N=223948.8\le384/c_0=279936$; $\sum|A_N|/a_N=514.03$; $\sum|B_N|/b_N=144.87$; $\int u^{-1}dm\le8.95\cdot10^4$.
* §4: $C_V=721.99$, $9^{1-\alpha}=2.25$; $\max_MC_V(\frac94)^Ma_M=2.2844$ ($M=2$); $B_{uv}^2\le4.5841$; $\sum8^{-N}a_N/\ell_N=61.5859=\frac{4\kappa}{c_0}\frac{264}{125}$;
  $B_{wu}^2\le45.0039$; $B_{uv}^2+B_{wu}^2+\kappa^2\le49.588$.
* §5: $\Xi_N/8^N$ = 13.94, 20.89, 17.63, 11.75, 6.886, 3.719, 1.898, 0.930, 0.442, 0.205, 0.0929, 0.0415, **0.0183** for $N=1,\dots,13$, then
  decreasing (checked to $N=400$); $\theta_a=1-9.6\cdot10^{-10}$, $\theta_b=0.590938$, $\theta_d=0.867747$, $\theta=0.512785$; $c_\star=1.171\cdot10^{-8}$.
* §6: $\widetilde{\mathcal W}(\zeta_0)\le0.58296$, $\widetilde{\mathcal V}(\zeta_0)\le0.32831$; $G_{\mathbb H}(\zeta_0,\cdot)\ge1.5996\,\eta/\lambda$; $c_d=2.2992\cdot10^{-3}$, $c_K=5.758\cdot10^{-5}$, $C_{\rm up}=3.0403\cdot10^5$;
  $c_{82}=4.017\cdot10^{-13}$, $c_{83}=5.465\cdot10^{-3}$, $c_{85}=2.049\cdot10^{-12}$, $c_{86}=6.670\cdot10^{-17}$.
* §7.1: the S3 lower bound $(\frac{\log2}{2\pi})^2\frac8{c_0^2}N^2(\frac98)^N$ is $5.8\cdot10^4$ already at $N=1$ and $4.1\cdot10^{12}$ at $N=80$.

## 9. Claim ledger
| # | claim | tag |
|---|---|---|
| 1 | $u$ bounded, $u^{-1}\in L^1$; $(\tilde w,\tilde v)\in$ (R4) $\subset$ (R2), (R3), (R5) (Lemma 3.1) | [proved] |
| 2 | exact splitting inequality, four squared norms, constant 1 (Lemma 4.1) | [proved] |
| 3 | $\|H\|^2_{u,v}\le4.585$, $\|H\|^2_{w,u}\le45.01$, $\|H\|_{u,u}\le\kappa$ (Props. 4.2, 4.3; (C2)) | [proved] |
| 4 | $H:L^2(\tilde w^{-1})\to L^2(\tilde v)$ bounded, $\|H\|^2\le\frac4{\pi^2}(2(\mathfrak N+1)^2+3)+49.6$ (Thm 4.4) | [conditional on the paper's Prop. 7.3, i.e. on Cor. 6.5 / Thm 6.3 (LSSU + Lacey) as used there] |
| 5 | $\mathcal U\le u_N+\Xi_N\eta$, $|\nabla\mathcal U|\le\Xi_N$ on $\widehat S_z$; $\Xi_N\le8^N/25$ for $N\ge13$ (Lemma 5.1) | [proved] |
| 6 | perturbed cone lemma (Lemma 5.2) | [proved, using inequalities from the proof of the paper's Lemma 7.4] |
| 7 | $\|H_0\|_{(\tilde w,\tilde v)}\ge0.5127\,c_\star\sqrt N$ for $N\ge13$; $\|H_0\|=\infty$ (Prop. 5.3) | [proved, same dependence as 6] |
| 8 | (8.2), (8.3), (8.5), (8.6) fail at $z_N=\Phi(T_N(\frac12+i))$ with ratios $\ge cN$ (Prop. 6.3) | [proved, same dependence as 6] |
| 9 | Theorem B (all of the above for one pair) | [proved, modulo item 4's citation] |
| 10 | Lemma 7.1 (necessary bound next to atoms); S3 verbatim unbounded (Cor. 7.2) | [proved] |
| 11 | no common perturbation $w+u'$, $v+u'$ of the glued pair with $w+u'$ doubling has $H$ bounded (Cor. 7.3) | [proved] |
| 12 | S3 as written in `audit_hostile.md` (constant $U$ on $A_N$, paper's $\epsilon_N$) | [failed] (Cor. 7.2) |
| 13 | Problems 8.3–8.4 for doubling weights | open |
| 14 | constants in §§3–7 | [numerical] cross-check, `code_B/check_B_output.txt` |

**What remains.** (1) An independent audit of this file (it has not been audited). (2) Theorem B inherits the dependence of Theorem D
on the paper's Prop. 7.3 (LSUT/LSSU testing for the Cantor pair) and on inequalities inside the proof of the paper's Lemma 7.4; nothing
new is assumed. (3) The doubling case of Problems 8.3–8.4 is open; Cor. 7.3 shows it needs a base pair different from Theorem D's
(or different perturbations of the two weights), and I could not isolate a single missing lemma for it.

<!-- END -->

## Post-audit fix (applied by the coordinator, 2026-12-07 02:48 PT; from `audit_hostile_B.md`)
- **Lemma 1.3(2).** Read "for every s" as "for a.e. s"; no bound changes. The boundedness statement is conditional exactly on the final paper's
  Prop. 7.3, as Theorem D is; the lower bound for ‖H₀‖ uses only unconditional results of the paper and quotes the inequalities from the proof of
  its Lemma 7.4 exactly.

