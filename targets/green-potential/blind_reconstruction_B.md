# Blind reconstruction B: perturbing the Theorem D pair (Problems 8.3 and 8.4)

**Level: 1.** Only the claim and the hint of Section 8 of the paper were given. Files read: `targets/ROLES.md` and the final
paper `paper/green-potential/main.tex`. No other file of `targets/green-potential/` was opened. I did not read `STATE.md`,
`PROGRESS.md` or any git history. Because of this blindness, no comparison with a written proof is made here; that is for the
coordinator (§9 lists the points most worth checking).

Paper numbering used below: Lemma 2.6 = `lem:transfer`, (2.3) = `eq:transferH`, (6.1) = `eq:deltaz`,
Lemma 6.2 = `lem:growth` (G1)–(G4), Lemma 7.1 = `lem:stageN`, Lemma 7.2 = `lem:gluing`, (7.1) = `eq:dnm`,
Prop. 7.3 = `prop:gluedbounded`, (7.3) = `eq:gradP`, (7.4) = `eq:smeared`, Lemma 7.4 = `lem:cones`, Prop. 7.5 = `prop:H0lower`.

## 0. Claim, choice of u, verdicts

**Claim (level 1).** There are weights $\tilde w,\tilde v$ on $\mathbb T$ with $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1$ (class (R4)) such that
$H:L^2(\tilde w^{-1})\to L^2(\tilde v)$ is bounded, $\|H_0\|_{L^2(\tilde w^{-1})\to L^2(\tilde v)}=\infty$, and (8.2), (8.3), (8.5), (8.6) fail.

**Choice.** $(w,v)$ is the glued pair of Theorem D (paper §7: $W=\sum_N\widehat W_N$, $V=\sum_N\widehat V_N$ on $\mathbb R$, $w\circ\Phi=W$,
$v\circ\Phi=V$). Put $\tilde w=w+u$, $\tilde v=v+u$, where $u\circ\Phi=U$ and
$$
U(x)=\min\{1,\ \kappa\,\delta(x)^{1+\beta}\},\qquad
\delta(x)=\inf_{N\ge1}\frac{\max\bigl(\operatorname{dist}(x,T_N(S_N)),\ \lambda_N\varepsilon_N\bigr)}{\lambda_N},\qquad S_N=E\cup Z_{<N},
$$
with $\beta=\tfrac14$, $\kappa=10^{-5}$, $\lambda_N=8^{-N}$ (so $T_N(x)=2^{-N}+\lambda_Nx$), $\varepsilon_N=c_0^2 9^{-N}/16$.
In words: inside the $N$th copy, $u$ equals $\kappa$ times the $5/4$ power of the distance to the Cantor set and to the atoms of
that copy, measured in units of the copy's length $\lambda_N$, floored at the smearing scale $\varepsilon_N$ and capped at $1$.

**Verdicts** (details in §8).

| part | verdict |
|---|---|
| class (R4) | VALID |
| $H$ bounded, explicit bound in terms of the constant $\mathfrak N$ of Cor. 6.5 | VALID |
| $\Vert H_0\Vert=\infty$ (with $\Vert H_0\Vert\ge (c_\star/9)\sqrt N$ for every $N\ge3$) | VALID |
| failure of (8.2), (8.3), (8.5), (8.6) | VALID |

The mechanism is simple once $u$ is chosen this way: the exponent $1+\beta>1$ makes all cross-pair estimates follow from local
$L^2$ bounds plus a Hilbert–Schmidt bound, uniformly in $N$; the exponent $\beta<\log2/\log9$ keeps $\int u^{-1}$ finite after
summing over the copies; and $\kappa$ small makes $u$ negligible on the cones $\widehat S_z$ that carry the lower bounds.

## 1. Notation and facts used from the paper

$E$ is the middle-thirds Cantor set, $\omega$ the Cantor measure, $\alpha=\log2/\log3$ (so $3^\alpha=2$, $9^\alpha=4$, $3^{2-\alpha}=9/2$),
$c_0=3^{-6}$, $\rho=c_0/8$, $s_k=(2/9)^k$, atoms $z\in Z_k$ with $s_z=s_{k(z)}$, $|G_z|=3^{-k(z)-1}$, $|Q_z|=3^{-k(z)}$. For $N\ge1$:
$\varepsilon=\varepsilon_N$, $J_z=[z-\varepsilon,z+\varepsilon]$, $W_N=\sum_{z\in Z_{<N}}\frac{s_z}{2\varepsilon}\mathbf 1_{J_z}$,
$V_N(x)=\omega([x-\varepsilon,x+\varepsilon])/(2\varepsilon)$, $\widehat W_N=W_N\circ T_N^{-1}$, $\widehat V_N=V_N\circ T_N^{-1}$,
$L_N=T_N([-\frac1{16},\frac{17}{16}])$, $\hat z=T_N(z)$. For a function $F$ on $\mathbb R$ with $\int|F|/(1+t^2)<\infty$,
$P[F]=P_{\mathbb H}[F]$; $\mathcal W=P[W]$, $\mathcal V=P[V]$, $\mathcal U=P[U]$, $\widetilde{\mathcal W}=\mathcal W+\mathcal U$,
$\widetilde{\mathcal V}=\mathcal V+\mathcal U$; $\mathcal F'=\partial\mathcal F/\partial\zeta$, so $|\mathcal F'|=\frac12|\nabla\mathcal F|$ for real $\mathcal F$.
$\mathcal Hl$ is the unnormalized Hilbert transform on $\mathbb R$ (norm $\pi$ on $L^2(\mathbb R)$).

Facts used (all from the paper, as established):

* (F1) (6.1): $c_03^{-k(z)-1}\le\delta_z=\operatorname{dist}(z,E)$; distinct atoms satisfy $|z-z'|\ge\delta_z+\delta_{z'}$.
* (F2) Lemma 7.1(a): the $J_z$ ($z\in Z_{<N}$) are pairwise disjoint, $J_z\subset G_z$; $\int W_N\le\frac95$; $\int V_N=1$;
  $W_N$ vanishes outside $[0,1]$; $V_N$ vanishes outside $E+[-\varepsilon,\varepsilon]$. Also $\varepsilon\le d_N/16\le c_0|G_z|/16$ for $z\in Z_{<N}$,
  where $d_N=c_03^{-N}\ (\ge 16\varepsilon)$, and $\sum_{z\in Z_{<N}}s_z=\sum_{k<N}(4/9)^k\le\frac95$.
* (F3) (G1): $\omega(B(y,t))\le4t^\alpha$, hence $V_N\le 2\varepsilon^{\alpha-1}$; and $\int\frac{d\omega(x)}{|x-\zeta|^2}\le\frac8{2-\alpha}R^{\alpha-2}$ with $R=\max(\operatorname{Im}\zeta,\operatorname{dist}(\operatorname{Re}\zeta,E))$.
* (F4) (7.1): $\operatorname{dist}(L_n,L_m)\ge2^{-\min(n,m)-2}$; $L_n\subset(0,1)$; $\|\widehat W_n\|_1\le\frac95 8^{-n}$, $\|\widehat V_n\|_1=8^{-n}$.
* (F5) Prop. 7.3: $\|H\|_{L^2(w^{-1})\to L^2(v)}\le\frac2\pi\bigl(2(\mathfrak N+1)^2+3\bigr)^{1/2}$; $\|W\|_1\le\frac9{35}$, $\|V\|_1=\frac17$.
* (F6) (2.3) (proof of Lemma 2.6): if $f\in L^1(\mathbb T)$ vanishes outside $\Phi([0,1])$ and $F=f\circ\Phi$, then
  $Hf\circ\Phi=\frac1\pi\mathcal Hl F+c_F$ a.e. on $\mathbb R$, with $|c_F|\le\|F\|_1/\pi$.
* (F7) Lemma 7.4, for the glued pair, $N\ge3$, $z\in Z_{<N}$, $k=k(z)$, $\zeta\in\widehat S_z$, $r=|\zeta-\hat z|$, $\lambda=8^{-N}$:
  (a) $|\mathcal W'|\ge\mathcal W/(12\eta)$; (b) $|\mathcal V'|\ge\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$;
  (c) $\varphi\ge\varphi_z$ on $T_N(J_z)$ implies $P[\varphi\widehat W_N]\ge\frac{16}{25}\varphi_z\frac{\lambda s_z\eta}{\pi r^2}$; (d) $P[\widehat V_N]\ge\frac12\mathcal V$;
  the $\widehat S_z$ are pairwise disjoint subsets of $\{|\zeta|\le2\}$, and $\int_{\widehat S_z}\eta r^{-2}dA\ge\rho\lambda|G_z|/\sqrt2$.
  By definition $\widehat S_z=\{\hat z+re^{i\theta}:4\lambda\varepsilon\le r\le\rho\lambda|G_z|,\ \frac\pi4\le\theta\le\frac{3\pi}4\}$, so $\eta\ge r/\sqrt2$ on it.
* (F8) Lemma 2.6(ii) and its proof. The proof uses only $P_{\Phi(\zeta)}(\Phi(t))=\eta(1+t^2)/|t-\zeta|^2$ and $dm(\Phi(t))=dt/(\pi(1+t^2))$,
  which give $q(\Phi(\zeta))=P[q\circ\Phi](\zeta)$ for **every** $q\in L^1(\mathbb T)$ (the support restriction in its statement is not used),
  the chain rule, and $1-|\Phi(\zeta)|\ge2\eta/9$ for $|\zeta|\le2$. Hence for any weights $\tilde w,\tilde v$ on $\mathbb T$ and
  $F,G\ge0$ integrable, vanishing outside $[0,1]$, $f\circ\Phi=F$, $g\circ\Phi=G$:
  $(H_0f,g)_{\tilde w,\tilde v}\ge\frac29\int_{\mathbb H\cap\{|\zeta|\le2\}}P[F]P[G]\frac{|\widetilde{\mathcal W}'|}{\widetilde{\mathcal W}}\frac{|\widetilde{\mathcal V}'|}{\widetilde{\mathcal V}}\eta\,dA$,
  where $\widetilde{\mathcal W}=P[\tilde w\circ\Phi]$, $\widetilde{\mathcal V}=P[\tilde v\circ\Phi]$.

Two elementary facts used repeatedly:

* (E1) For $a>0$, $\int_0^\infty\min(1,as^{1+\beta})s^{-2}ds=a^{1/(1+\beta)}(1+\frac1\beta)$ (split at $s_0=a^{-1/(1+\beta)}$).
  With $\beta=\frac14$, $\kappa=10^{-5}$: $\kappa^{1/(1+\beta)}=\kappa^{4/5}=10^{-4}$ and $\kappa^{4/5}(1+\frac1\beta)=5\cdot10^{-4}$.
* (E2) For real harmonic $\mathcal F=P[F]$ with $F\ge0$ bounded: $|\nabla\mathcal F(\zeta)|\le\frac1\pi\int F(t)|t-\zeta|^{-2}dt$.
  (The kernel $\eta/|t-\zeta|^2=\operatorname{Im}\frac1{t-\zeta}$ has gradient of modulus $|t-\zeta|^{-2}$; differentiation under the integral is
  justified since this is $\le C(1+t^2)^{-1}$ locally uniformly in $\zeta$.) Also $P[F]\le\|F\|_\infty$.

## 2. Basic properties of U

* (U-a) $\delta$ is the infimum of a sequence of continuous functions, hence Borel. For $x\ne0$ the $N$th term tends to $\infty$
  (it is $\ge\operatorname{dist}(x,L_N)/\lambda_N$ and $\operatorname{dist}(x,L_N)\to|x|$), and at $x=0$ it is $\ge(2^{-N}-8^{-N}/16)8^N\ge2$; each term is $\ge\varepsilon_N>0$.
  So $\delta>0$ everywhere and $0<U\le1$.
* (U-b) For $N\ge1$, $z\in Z_{<N}$ and $s\in\mathbb R$: $U(\hat z+\lambda_Ns)\le\bar U(s):=\min\{1,\kappa\max(|s|,\varepsilon_N)^{1+\beta}\}$,
  because $\delta(x)$ is at most its $N$th term and $\operatorname{dist}(x,T_N(S_N))\le|x-\hat z|$.
* (U-c) For $N\ge1$ and $y\in\mathbb R$: $U(T_Ny)\le\min\{1,\kappa\max(\operatorname{dist}(y,Z_{<N}),\varepsilon_N)^{1+\beta}\}=:\bar U_N(y)$ and
  $U(T_Ny)\le\min\{1,\kappa\max(\operatorname{dist}(y,E),\varepsilon_N)^{1+\beta}\}=:\bar U_N^E(y)$, since $\operatorname{dist}(T_Ny,T_N(S_N))=\lambda_N\operatorname{dist}(y,S_N)$.

## 3. Class (R4)

**Lemma 3.1.** For $N\ge1$ and $0<\varepsilon<1$, $\displaystyle\int_{\mathbb R}\max(\operatorname{dist}(y,S_N),\varepsilon)^{-1-\beta}dy\le\Bigl(10\bigl(1+\tfrac1\beta\bigr)+1\Bigr)\varepsilon^{-\alpha-\beta}$.

*Proof.* $\mathbb R\setminus S_N$ consists of $(-\infty,0)$, $(1,\infty)$ and bounded components. A gap of generation $j<N$ contains exactly one atom
(Z_j has one atom per gap) and splits into two components; a gap of generation $j\ge N$ is itself a component. So the bounded components
coming from generation $j$ are at most $2^{j+1}$ in number, with total length $2^j3^{-j-1}$. On a component $(a,b)$,
$\operatorname{dist}(y,S_N)=\operatorname{dist}(y,\{a,b\})$, and
$\int_a^b\max(\operatorname{dist}(y,\{a,b\}),\varepsilon)^{-1-\beta}dy\le\min\bigl((b-a)\varepsilon^{-1-\beta},\,2(1+\frac1\beta)\varepsilon^{-\beta}\bigr)$,
because $2\int_0^\infty\max(s,\varepsilon)^{-1-\beta}ds=2(1+\frac1\beta)\varepsilon^{-\beta}$. Each unbounded component contributes at most
$(1+\frac1\beta)\varepsilon^{-\beta}$. Let $j_*\ge0$ be the integer with $3^{-j_*-1}<\varepsilon\le3^{-j_*}$; then $2^{j_*}=(3^{j_*})^\alpha\le\varepsilon^{-\alpha}$ and
$(2/3)^{j_*+1}=(3^{-j_*-1})^{1-\alpha}<\varepsilon^{1-\alpha}$. Generations $j\le j_*$ contribute at most
$\sum_{j\le j_*}2^{j+2}(1+\frac1\beta)\varepsilon^{-\beta}\le8(1+\frac1\beta)\varepsilon^{-\alpha-\beta}$; generations $j>j_*$ contribute at most
$\varepsilon^{-1-\beta}\sum_{j>j_*}2^j3^{-j-1}=\varepsilon^{-1-\beta}(2/3)^{j_*+1}\le\varepsilon^{-\alpha-\beta}$; the unbounded components at most
$2(1+\frac1\beta)\varepsilon^{-\beta}\le2(1+\frac1\beta)\varepsilon^{-\alpha-\beta}$. $\square$

**Proposition 3.2.** $u^{-1}\in L^1(\mathbb T)$, and $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1(\mathbb T)$.

*Proof.* $U^{-1}=\max(1,\kappa^{-1}\delta^{-1-\beta})\le1+\kappa^{-1}\delta^{-1-\beta}$ and
$\delta^{-1-\beta}=\sup_N(\cdot)^{-1-\beta}\le\sum_N\lambda_N^{1+\beta}\max(\operatorname{dist}(x,T_N(S_N)),\lambda_N\varepsilon_N)^{-1-\beta}$.
Substituting $x=T_Ny$ and using Lemma 3.1 with $\beta=\frac14$,
$$
\int_{\mathbb T}u^{-1}dm=\frac1\pi\int_{\mathbb R}\frac{U^{-1}(t)\,dt}{1+t^2}\le1+\frac{1}{\pi\kappa}\sum_{N\ge1}\lambda_N\cdot51\,\varepsilon_N^{-\alpha-1/4}
=1+\frac{51}{\pi\kappa}\Bigl(\frac{16}{c_0^2}\Bigr)^{\alpha+1/4}\sum_{N\ge1}\Bigl(\frac{4\sqrt3}{8}\Bigr)^N ,
$$
since $9^{\alpha+1/4}=4\sqrt3$. The last sum is $\sum(\sqrt3/2)^N=3+2\sqrt3$, so $\int_{\mathbb T}u^{-1}dm\le1+\frac{51(3+2\sqrt3)}{\pi}10^5(16\cdot3^{12})^{\alpha+1/4}<\infty$
(about $1.3\cdot10^{13}$). The convergence needs exactly $9^\beta<2$, i.e. $\beta<\log2/\log9\approx0.315$. Finally $\tilde w\ge u$, so $\tilde w^{-1}\le u^{-1}$,
and $\tilde w\le w+1\in L^1$ because $\|w\|_{L^1(\mathbb T)}\le\|W\|_1/\pi$; the same for $\tilde v$. $\square$

So the pair is in (R4), hence in (R2), (R3), (R5).

## 4. Boundedness of H for the perturbed pair

Write $\|H\|_{a\to b}=\|H\|_{L^2(a^{-1})\to L^2(b)}$ in the sense of Definition 2.4.

**Lemma 4.1 (four pairs).** Let $w,v,u$ be weights with $u>0$ a.e. Then
$\|H\|_{w+u\to v+u}\le\bigl(\|H\|_{w\to v}^2+\|H\|_{w\to u}^2\bigr)^{1/2}+\bigl(\|H\|_{u\to v}^2+\|H\|_{u\to u}^2\bigr)^{1/2}$.
If $u\le1$, then $\|H\|_{u\to u}\le1$.

*Proof.* Let $f\in L^2((w+u)^{-1})$; $f\in L^1$ by (2.2). Put $f_1=fw/(w+u)$, $f_2=fu/(w+u)$. Then $f_1$ vanishes on $\{w=0\}$ and
$\|f_1\|^2_{L^2(w^{-1})}=\int|f|^2w/(w+u)^2\le\|f\|^2_{L^2((w+u)^{-1})}$; likewise $\|f_2\|_{L^2(u^{-1})}\le\|f\|$. $Hf=Hf_1+Hf_2$ a.e. (linearity on $L^1$),
and $\|Hf_i\|^2_{L^2(v+u)}=\|Hf_i\|^2_{L^2(v)}+\|Hf_i\|^2_{L^2(u)}$. Minkowski's inequality gives the bound. If $u\le1$ and $f\in L^2(u^{-1})$, then
$\int|f|^2\le\int|f|^2u^{-1}$, so $\int|Hf|^2u\le\int|Hf|^2=\int|f|^2\le\int|f|^2u^{-1}$. $\square$

**Lemma 4.2 (one copy, atoms, unit scale).** Let $N\ge1$, $\varepsilon=\varepsilon_N$. For $\psi\in L^2(W_N)$,
$\int_{\mathbb R}|\mathcal Hl(\psi W_N)|^2\bar U_N\,dy\le B_1^2\|\psi\|^2_{L^2(W_N)}$ with
$B_1^2=2\pi^2\kappa(2\varepsilon)^\beta+\frac{144}5\kappa^{1/(1+\beta)}(1+\frac1\beta)\le0.015$.

*Proof.* For $z\ne z'$ in $Z_{<N}$, (F1) gives $|z-z'|\ge2d_N\ge32\varepsilon$, so the intervals $2J_z=[z-2\varepsilon,z+2\varepsilon]$ are pairwise disjoint.
For $y\in\mathbb R$ let $A(y)=\{z':|y-z'|\ge2\varepsilon\}$; for $z'\in A(y)$ and $t\in J_{z'}$ we have $|y-t|\ge|y-z'|-\varepsilon\ge|y-z'|/2$. At most one atom
is not in $A(y)$. Put $a_{z}^2=\int_{J_z}|\psi|^2W_N$ and $\Phi_y=\sum_{z'\in A(y)}\int_{J_{z'}}\frac{\psi W_N(t)}{y-t}dt$ (absolutely convergent). By the
Cauchy–Schwarz inequality, first on each $J_{z'}$ (where $\int_{J_{z'}}W_N|y-t|^{-2}dt\le4s_{z'}|y-z'|^{-2}$) and then in $z'$,
$|\Phi_y|^2\le\|\psi\|^2\sum_{z'\in A(y)}4s_{z'}|y-z'|^{-2}$. Since $\mathcal Hl(\psi W_N)(y)=\mathcal Hl(\psi W_N\mathbf 1_{J_z})(y)+\Phi_y$ for $y\in2J_z$, and
$=\Phi_y$ for $y$ in no $2J_z$,
$$
\int|\mathcal Hl(\psi W_N)|^2\bar U_N\le2\sum_z\int_{2J_z}|\mathcal Hl(\psi W_N\mathbf 1_{J_z})|^2\bar U_N+2\|\psi\|^2\sum_{z'}4s_{z'}\int_{|y-z'|\ge2\varepsilon}\frac{\bar U_N(y)}{|y-z'|^2}dy .
$$
On $2J_z$, $\bar U_N\le\kappa(2\varepsilon)^{1+\beta}$, and $\|\mathcal Hl(\psi W_N\mathbf 1_{J_z})\|^2_{L^2}=\pi^2\int_{J_z}|\psi|^2W_N^2=\pi^2\frac{s_z}{2\varepsilon}a_z^2$; so the first sum is
$\le2\pi^2\kappa(2\varepsilon)^\beta\sum_zs_za_z^2\le2\pi^2\kappa(2\varepsilon)^\beta\|\psi\|^2$. For $|y-z'|\ge2\varepsilon$, $\bar U_N(y)\le\min(1,\kappa|y-z'|^{1+\beta})$, so by (E1)
the inner integral is $\le2\kappa^{1/(1+\beta)}(1+\frac1\beta)$; with $\sum s_{z'}\le\frac95$ the second term is $\le\frac{144}5\kappa^{1/(1+\beta)}(1+\frac1\beta)\|\psi\|^2$.
Numerically $\frac{144}5\cdot5\cdot10^{-4}=0.0144$ and $2\pi^2\kappa(2\varepsilon)^\beta<2\cdot10^{-4}$. $\square$

**Lemma 4.3 (one copy, Cantor part, unit scale).** For $g\in L^2(V_N)$,
$\int_{\mathbb R}|\mathcal Hl(gV_N)|^2\bar U_N^E\,dy\le B_2^2\|g\|^2_{L^2(V_N)}$ with
$B_2^2=2^{2+\beta}\pi^2\kappa\varepsilon^{\alpha+\beta}+4\kappa^{1/(1+\beta)}(1+\frac1\beta)\le0.0025$.

*Proof.* Near part, $\{y:\operatorname{dist}(y,E)<2\varepsilon\}$: there $\bar U_N^E\le\kappa(2\varepsilon)^{1+\beta}$, and
$\int|\mathcal Hl(gV_N)|^2=\pi^2\int|g|^2V_N^2\le2\pi^2\varepsilon^{\alpha-1}\|g\|^2$ by (F3); the contribution is $\le2^{2+\beta}\pi^2\kappa\varepsilon^{\alpha+\beta}\|g\|^2$.
Far part, $\operatorname{dist}(y,E)\ge2\varepsilon$: if $V_N(t)>0$ then $\operatorname{dist}(t,E)\le\varepsilon$ (F2), so $|y-t|\ge\varepsilon$ and
$\operatorname{dist}(y,E)\le|y-t|+\varepsilon\le2|y-t|$, whence $\bar U_N^E(y)\le\min(1,2^{1+\beta}\kappa|y-t|^{1+\beta})$. The integral $\mathcal Hl(gV_N)(y)$ converges absolutely and
$|\mathcal Hl(gV_N)(y)|^2\le\|g\|^2\int V_N(t)|y-t|^{-2}dt$. By Tonelli and (E1), the far part is at most
$\|g\|^2\int V_N(t)\int_{|y-t|\ge\varepsilon}\min(1,2^{1+\beta}\kappa|y-t|^{1+\beta})|y-t|^{-2}dy\,dt\le4\kappa^{1/(1+\beta)}(1+\frac1\beta)\|g\|^2$, as $\int V_N=1$. $\square$

**Lemma 4.4 (glued line estimates).** For $\varphi\in L^2(W)$ and $g\in L^2(V)$,
$$
\|\mathcal Hl(\varphi W)\|^2_{L^2(U)}\le B_W^2\|\varphi\|^2_{L^2(W)},\quad B_W^2=2B_1^2+\tfrac{96}5\le19.23;\qquad
\|\mathcal Hl(gV)\|^2_{L^2(U)}\le B_V^2\|g\|^2_{L^2(V)},\quad B_V^2=2B_2^2+\tfrac{32}3\le10.672 .
$$

*Proof.* Let $R_N=\{x:\operatorname{dist}(x,L_N)<2^{-N-3}\}$. For $n<m$, (F4) gives $\operatorname{dist}(L_n,L_m)\ge2^{-n-2}>2^{-n-3}+2^{-m-3}$, so the $R_N$ are pairwise disjoint;
and $x\notin R_M$ means $\operatorname{dist}(x,L_M)\ge2^{-M-3}$. Let $\varphi_n=\varphi\mathbf 1_{L_n}$, so $\varphi W=\sum_n\varphi_n\widehat W_n$. For $x\notin R_M$,
$|\mathcal Hl(\varphi_M\widehat W_M)(x)|\le\|\widehat W_M\|_1^{1/2}\|\varphi_M\|_{L^2(\widehat W_M)}\operatorname{dist}(x,L_M)^{-1}$ (absolutely convergent integral). As in the proof of
Lemma 7.2, $\mathcal Hl(\varphi W)=\sum_n\mathcal Hl(\varphi_n\widehat W_n)$ a.e.: partial sums of $\sum\varphi_n\widehat W_n$ converge in $L^1$, $\mathcal Hl$ is of weak type $(1,1)$, and for
$x\ne0$ the series converges because all terms but at most one are bounded by $(\frac95)^{1/2}8^{-n/2}2^{n+3}\|\varphi\|$, which is summable. For $x\in R_N$ the
Cauchy–Schwarz inequality in $M$ gives $|\mathcal Hl(\varphi W)(x)|^2\le2|\mathcal Hl(\varphi_N\widehat W_N)(x)|^2+2\|\varphi\|^2\sum_{M\ne N}\|\widehat W_M\|_1\operatorname{dist}(x,L_M)^{-2}$, and for $x$
in no $R_N$ the same without the first term. Using $U\le1$ for the far terms,
$$
\int|\mathcal Hl(\varphi W)|^2U\le2\sum_N\int_{\mathbb R}|\mathcal Hl(\varphi_N\widehat W_N)|^2U+2\|\varphi\|^2\sum_M\|\widehat W_M\|_1\int_{x\notin R_M}\frac{dx}{\operatorname{dist}(x,L_M)^2}.
$$
The last integral is $\le2\cdot2^{M+3}$, and $\sum_M\frac958^{-M}2^{M+4}=\frac{48}5$. In the first term substitute $x=T_Ny$: $\mathcal Hl(\varphi_N\widehat W_N)(T_Ny)=\mathcal Hl((\varphi_N\circ T_N)W_N)(y)$
and $U(T_Ny)\le\bar U_N(y)$ by (U-c), so by Lemma 4.2
$\int|\mathcal Hl(\varphi_N\widehat W_N)|^2U\le\lambda_NB_1^2\|\varphi_N\circ T_N\|^2_{L^2(W_N)}=B_1^2\|\varphi_N\|^2_{L^2(\widehat W_N)}$; summing over $N$ gives $2B_1^2\|\varphi\|^2$.
The proof for $V$ is identical, with $\widehat V_M$ supported in $L_M$, $\|\widehat V_M\|_1=8^{-M}$, $\sum_M8^{-M}2^{M+4}=\frac{16}3$, $\bar U_N^E$ and Lemma 4.3. $\square$

**Lemma 4.5 (transfer to the circle).** $\|H\|^2_{w\to u}\le\frac4{\pi^2}(B_W^2+\pi\|W\|_1)\le8.13$ and $\|H\|^2_{v\to u}\le\frac4{\pi^2}(B_V^2+\pi\|V\|_1)\le4.51$;
so $\|H\|_{w\to u}\le2.86$, $\|H\|_{v\to u}\le2.13$.

*Proof.* Let $f\in L^2(w^{-1})$. Then $f$ vanishes a.e. outside $\Phi([0,1])$ (since $W$ vanishes outside $[0,1]$), $f\in L^1$, $F=f\circ\Phi$, and $\varphi:=F/W$ on $\{W>0\}$
($0$ elsewhere). As $1+t^2\le2$ on $[0,1]$, $\|f\|^2_{L^2(w^{-1})}\ge\frac1{2\pi}\|\varphi\|^2_{L^2(W)}$, and $\|F\|_1\le\|W\|_1^{1/2}\|\varphi\|_{L^2(W)}$. By (F6), $U\le1$
and $\int U(1+t^2)^{-1}dt\le\pi$,
$$
\int_{\mathbb T}|Hf|^2u\,dm=\frac1\pi\int_{\mathbb R}\Bigl|\frac1\pi\mathcal Hl F+c_F\Bigr|^2\frac{U\,dt}{1+t^2}\le\frac2{\pi^3}\int|\mathcal Hl(\varphi W)|^2U+2|c_F|^2
\le\frac2{\pi^3}\bigl(B_W^2+\pi\|W\|_1\bigr)\|\varphi\|^2_{L^2(W)},
$$
and $\|\varphi\|^2\le2\pi\|f\|^2$. Same for $v$. Numbers: $B_W^2+\pi\|W\|_1\le19.23+\frac{9\pi}{35}\le20.04$, $B_V^2+\pi\|V\|_1\le10.672+\frac\pi7\le11.13$. $\square$

**Lemma 4.6 (the pair $(u,v)$ by duality).** $\|H\|_{u\to v}\le\|H\|_{v\to u}+2\|u\|_{L^1}^{1/2}\|v\|_{L^1}^{1/2}\le2.13+2(7\pi)^{-1/2}\le2.56$.

*Proof.* For $p,q\in L^2(\mathbb T)$, $\int(Hp)q\,dm=\int p\,(H^tq)\,dm$ with $H^tq=-Hq-2i\hat q(0)$: both sides are bounded bilinear forms on $L^2$, and on monomials
$p=t^j$, $q=t^l$ both equal $-i$ if $l=-j\le0$, $i$ if $l=-j>0$, and $0$ if $j+l\ne0$. Let $f\in L^2(u^{-1})$; as $u\le1$, $f\in L^2$ and $Hf\in L^2$. Let $q$ be bounded,
zero on $\{v=0\}$, with $\|q\|_{L^2(v^{-1})}<\infty$. Since $|\hat q(0)|\le\|q\|_{L^1}\le\|v\|_{L^1}^{1/2}\|q\|_{L^2(v^{-1})}$ by (2.2),
$|\int(Hf)q|\le\|f\|_{L^2(u^{-1})}\|H^tq\|_{L^2(u)}\le\|f\|_{L^2(u^{-1})}\bigl(\|H\|_{v\to u}+2\|v\|_{L^1}^{1/2}\|u\|_{L^1}^{1/2}\bigr)\|q\|_{L^2(v^{-1})}$.
Take $q_n=\overline{Hf}\,v\,\mathbf 1_{\{|Hf|\le n,\ v\le n\}}$: then $\int(Hf)q_n=\|q_n\|^2_{L^2(v^{-1})}=\int_{\{|Hf|\le n,v\le n\}}|Hf|^2v$, so this quantity is at most the square of
the constant times $\|f\|^2$; let $n\to\infty$ (monotone convergence). Finally $\|u\|_{L^1(\mathbb T)}\le1$ and $\|v\|_{L^1(\mathbb T)}\le\|V\|_1/\pi=1/(7\pi)$. $\square$

**Theorem 4.7.** $H$ is bounded from $L^2(\tilde w^{-1})$ to $L^2(\tilde v)$, and
$$
\|H\|_{L^2(\tilde w^{-1})\to L^2(\tilde v)}\le\Bigl(\frac4{\pi^2}\bigl(2(\mathfrak N+1)^2+3\bigr)+8.13\Bigr)^{1/2}+\bigl(2.56^2+1\bigr)^{1/2}
\le\Bigl(\frac8{\pi^2}(\mathfrak N+1)^2+9.35\Bigr)^{1/2}+2.75 .
$$

*Proof.* Lemma 4.1 with (F5), Lemmas 4.5, 4.6 and $\|H\|_{u\to u}\le1$. $\square$

## 5. The perturbation is negligible on the cones

Throughout this section $N\ge3$, $\lambda=8^{-N}$, $\varepsilon=\varepsilon_N$, $z\in Z_{<N}$, $k=k(z)$, $\zeta=\xi+i\eta\in\widehat S_z$, $r=|\zeta-\hat z|$.
Recall $4\lambda\varepsilon\le r\le\rho\lambda|G_z|$ and $\eta\ge r/\sqrt2$ (F7). Also $16\varepsilon=c_0^29^{-N}\le\frac{c_0}83^{-N}\le\rho|G_z|$ (as $8c_0\le3^N$).

**Lemma 5.1.** $\mathcal U(\zeta)\le\Theta\,\eta/(\pi\lambda)$ and $|\nabla\mathcal U(\zeta)|\le\Theta/(\pi\lambda)$, where
$\Theta=16\cdot2^\beta\kappa+8\kappa^{1/(1+\beta)}(1+\frac1\beta)\le4.2\cdot10^{-3}$.

*Proof.* Put $\zeta''=(\zeta-\hat z)/\lambda=\xi''+i\eta''$, so $r''=|\zeta''|=r/\lambda\in[4\varepsilon,\rho|G_z|]\subset(0,1)$ and $\eta''\ge r''/\sqrt2$. Substituting
$t=\hat z+\lambda s$ and using (U-b) and (E2),
$\mathcal U(\zeta)=\frac{\eta''}\pi\int\frac{U(\hat z+\lambda s)}{|s-\zeta''|^2}ds\le\frac{\eta''}\pi I$ and $|\nabla\mathcal U(\zeta)|\le\frac1\pi\int\frac{U(t)dt}{|t-\zeta|^2}\le\frac{I}{\pi\lambda}$, with
$I=\int\bar U(s)|s-\zeta''|^{-2}ds$. On $|s|\le2r''$: $\bar U(s)\le\kappa(2r'')^{1+\beta}$ (as $r''\ge4\varepsilon$) and $|s-\zeta''|\ge\eta''\ge r''/\sqrt2$, which gives at most
$\kappa(2r'')^{1+\beta}\cdot4r''\cdot2r''^{-2}=8\cdot2^{1+\beta}\kappa r''^\beta\le16\cdot2^\beta\kappa$. On $|s|>2r''$: $|s-\zeta''|\ge|s|/2$ and $\bar U(s)\le\min(1,\kappa|s|^{1+\beta})$,
which by (E1) gives at most $8\kappa^{1/(1+\beta)}(1+\frac1\beta)$. So $I\le\Theta$; numerically $16\cdot2^{1/4}\cdot10^{-5}<2\cdot10^{-4}$ and $8\cdot5\cdot10^{-4}=4\cdot10^{-3}$. $\square$

**Lemma 5.2 (cone estimates for the perturbed pair).** With $p_0:=\frac{16}{25}(\frac92)^k\frac{\eta}{\pi\lambda}$ and
$C_V:=(\frac{14}{13})^2\frac8{2-\alpha}(\frac{24}{7c_0})^{2-\alpha}$:

1. $p_0\le P[\widehat V_N](\zeta)\le C_V(\frac92)^k\frac\eta{\pi\lambda}$;
2. $\mathcal U\le p_0/4$, $\mathcal U\le\mathcal W$, $|\nabla\mathcal U|\le\mathcal W/(12\eta)$ and $|\nabla\mathcal U|\le\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$ at $\zeta$;
3. $|\widetilde{\mathcal W}'|\ge\mathcal W/(24\eta)\ge\widetilde{\mathcal W}/(48\eta)$, and $|\widetilde{\mathcal W}'|\ge\frac2{75}\frac{\lambda s_z}{\pi r^2}$;
4. $|\widetilde{\mathcal V}'|\ge\frac{48}{625\pi}(\frac92)^k\lambda^{-1}$;
5. $p_0\le\widetilde{\mathcal V}\le\frac94P[\widehat V_N]\le\frac94C_V(\frac92)^k\frac\eta{\pi\lambda}$; in particular $P[\widehat V_N]\ge\frac49\widetilde{\mathcal V}$.

*Proof.* (1) Let $\zeta'=T_N^{-1}\zeta=z+\zeta''$. Then $|\operatorname{Re}\zeta'-z|\le\rho|G_z|$, $\operatorname{Im}\zeta'\le\rho|G_z|$, and since the endpoints of $G_z$ lie in $E$,
$\operatorname{dist}(z,\mathbb R\setminus G_z)\ge\delta_z\ge c_0|G_z|>\rho|G_z|$ (F1); so $\operatorname{Re}\zeta'\in G_z\subset Q_z$. The substitution $t=T_Nx$ gives
$P[\widehat V_N](\zeta)=\frac\eta{\pi\lambda}\int V_N(x)|x-\zeta'|^{-2}dx$. *Lower bound:* for $x\in Q_z^\varepsilon=Q_z+[-\varepsilon,\varepsilon]$,
$|x-\zeta'|^2\le((\frac{17}{16})^2+\frac{\rho^2}9)|Q_z|^2\le\frac{25}{16}9^{-k}$ (using $\varepsilon\le|Q_z|/16$), and
$\int_{Q_z^\varepsilon}V_N\ge\omega(Q_z)=2^{-k}$ because $V_N(x)=\frac1{2\varepsilon}\int\mathbf 1_{|x-y|\le\varepsilon}d\omega(y)$. *Upper bound:*
$\operatorname{dist}(\operatorname{Re}\zeta',E)\ge\delta_z-\rho|G_z|\ge\frac78c_0|G_z|\ge14\varepsilon$, so for $y\in E$ and $|u|\le\varepsilon$, $|\zeta'-y-u|\ge\frac{13}{14}|\zeta'-y|$; hence
$\int V_N(x)|x-\zeta'|^{-2}dx\le(\frac{14}{13})^2\int|\zeta'-y|^{-2}d\omega(y)\le(\frac{14}{13})^2\frac8{2-\alpha}R^{\alpha-2}$ by (F3), with
$R\ge\frac78c_0|G_z|=\frac{7c_0}{24}3^{-k}$, and $R^{\alpha-2}\le(\frac{24}{7c_0})^{2-\alpha}(\frac92)^k$ because $3^{2-\alpha}=\frac92$.

(2) By Lemma 5.1, $\mathcal U\le\Theta\eta/(\pi\lambda)\le p_0/4$ since $\Theta\le\frac4{25}$, and $|\nabla\mathcal U|\le\Theta/(\pi\lambda)\le\frac{96}{625\pi}(\frac92)^k\lambda^{-1}$ since $\Theta\le\frac{96}{625}$.
By (F7)(c) with $\varphi\equiv1$ and $W\ge\widehat W_N$, $\mathcal W\ge\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}$, and $\frac{\lambda s_z}{r^2}\ge\frac{\lambda(2/9)^k}{\rho^2\lambda^29^{-k-1}}=\frac{9\cdot2^k}{\rho^2\lambda}$.
So $\mathcal W\ge\frac{144}{25}\frac{2^k\eta}{\pi\rho^2\lambda}\ge\frac{\Theta\eta}{\pi\lambda}\ge\mathcal U$ and $\frac{\mathcal W}{12\eta}\ge\frac{12}{25}\frac{2^k}{\pi\rho^2\lambda}\ge\frac\Theta{\pi\lambda}\ge|\nabla\mathcal U|$.

(3) $|\widetilde{\mathcal W}'|\ge|\mathcal W'|-\frac12|\nabla\mathcal U|\ge\frac{\mathcal W}{12\eta}-\frac{\mathcal W}{24\eta}=\frac{\mathcal W}{24\eta}$ by (F7)(a) and (2); and $\mathcal W\ge\frac12(\mathcal W+\mathcal U)=\frac12\widetilde{\mathcal W}$.
The last bound follows from $\mathcal W\ge\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}$.

(4) $|\widetilde{\mathcal V}'|\ge|\mathcal V'|-\frac12|\nabla\mathcal U|\ge\frac{96}{625\pi}(\frac92)^k\lambda^{-1}-\frac{48}{625\pi}(\frac92)^k\lambda^{-1}$ by (F7)(b) and (2).

(5) $\widetilde{\mathcal V}\ge\mathcal V\ge P[\widehat V_N]\ge p_0$ since $U\ge0$, $V\ge\widehat V_N$; and $\widetilde{\mathcal V}\le2P[\widehat V_N]+\frac14p_0\le\frac94P[\widehat V_N]$ by (F7)(d), (2) and (1). $\square$

## 6. The lower bound for H_0 survives

**Proposition 6.1.** For every $N\ge3$, $\|H_0\|_{L^2(\tilde w^{-1})\to L^2(\tilde v)}\ge\frac{c_\star}9\sqrt N$, with $c_\star=\frac{\pi c_4\rho}{27\sqrt2}$, $c_4=\frac{128}{15625\pi^2}$
as in Prop. 7.5. Hence $\|H_0\|=\infty$ and (8.4) fails.

*Proof.* Take the test functions of Prop. 7.5: $\varphi=\sum_{z\in Z_{<N}}(\frac32)^{k(z)}\mathbf 1_{T_N(J_z)}$, $F=\varphi\widehat W_N$, $G=\widehat V_N$, $f\circ\Phi=F$, $g\circ\Phi=G$. They vanish
outside $[0,1]$, and $F$ vanishes where $W=0$. Since $\tilde w\circ\Phi=W+U\ge W$ and $W\ge\widehat W_N$,
$\|f\|^2_{L^2(\tilde w^{-1})}\le\frac1\pi\int F^2W^{-1}dt\le\frac1\pi\int\varphi^2\widehat W_N=\frac{\lambda N}\pi$, and similarly $\|g\|^2_{L^2(\tilde v^{-1})}\le\frac1\pi\int\widehat V_N=\frac\lambda\pi$.
By (F8) for the pair $(\tilde w,\tilde v)$, restricting to the disjoint sets $\widehat S_z\subset\{|\zeta|\le2\}$, and using (F7)(c) with $\varphi_z=(\frac32)^{k(z)}$ together with
Lemma 5.2 (3), (4), (5):
$$
(H_0f,g)\ge\frac29\sum_{z}\int_{\widehat S_z}P[F]\,\frac{P[G]}{\widetilde{\mathcal V}}\,\frac{|\widetilde{\mathcal W}'|}{\widetilde{\mathcal W}}\,|\widetilde{\mathcal V}'|\,\eta\,dA
\ge\frac29\sum_z\int_{\widehat S_z}\frac{16}{25}\varphi_z\frac{\lambda s_z\eta}{\pi r^2}\cdot\frac49\cdot\frac1{48\eta}\cdot\frac{48}{625\pi}\Bigl(\frac92\Bigr)^{k}\frac1\lambda\cdot\eta\,dA .
$$
The constant is $\frac29\cdot\frac{16}{25}\cdot\frac49\cdot\frac1{625\pi^2}=\frac{c_4}{81}$ (Prop. 7.5 has $\frac{c_4}9$ at this point; the factors $\frac12,\frac1{12},\frac{96}{625\pi}$ there became
$\frac49,\frac1{48},\frac{48}{625\pi}$, a loss of $\frac19$). With $\int_{\widehat S_z}\eta r^{-2}dA\ge\rho\lambda|G_z|/\sqrt2$ and $|G_z|=3^{-k-1}$,
$$
(H_0f,g)\ge\frac{c_4\rho\lambda}{243\sqrt2}\sum_{z\in Z_{<N}}\varphi_zs_z\Bigl(\frac32\Bigr)^{k(z)}=\frac{c_4\rho\lambda}{243\sqrt2}\sum_{k<N}2^k\Bigl(\frac94\Bigr)^k\Bigl(\frac29\Bigr)^k=\frac{c_4\rho}{243\sqrt2}\lambda N
\ge\frac{\pi c_4\rho}{243\sqrt2}\sqrt N\,\|f\|_{L^2(\tilde w^{-1})}\|g\|_{L^2(\tilde v^{-1})},
$$
and $\frac{\pi c_4\rho}{243\sqrt2}=\frac{c_\star}9$. $\square$

## 7. Failure of (8.2), (8.3), (8.5), (8.6)

### 7.1 Transfer of the Green potentials to the half-plane
Let $G_{\mathbb H}(a,b)=\log\frac{|a-\bar b|}{|a-b|}$. From $\Phi(a)-\Phi(b)=\frac{2i(a-b)}{(a+i)(b+i)}$ and
$1-\overline{\Phi(a)}\Phi(b)=\frac{2i(\bar a-b)}{(\bar a-i)(b+i)}$ we get $G(\Phi(a),\Phi(b))=G_{\mathbb H}(a,b)$. By (F8), $\tilde w\circ\Phi=\widetilde{\mathcal W}$ and
$\tilde v\circ\Phi=\widetilde{\mathcal V}$ on $\mathbb H$, and by the chain rule $|\tilde w'(\Phi(\zeta))|\,|\Phi'(\zeta)|=|\widetilde{\mathcal W}'(\zeta)|$. Changing variables $z=\Phi(\zeta)$,
for $\zeta_0\in\mathbb H$:
$$
G(|\tilde v'|^2\tilde w)(\Phi(\zeta_0))=\int_{\mathbb H}G_{\mathbb H}(\zeta_0,\zeta)|\widetilde{\mathcal V}'|^2\widetilde{\mathcal W}\,dA,\qquad
G(|\tilde w'|^2\tilde v)(\Phi(\zeta_0))=\int_{\mathbb H}G_{\mathbb H}(\zeta_0,\zeta)|\widetilde{\mathcal W}'|^2\widetilde{\mathcal V}\,dA,
$$
and $\tilde K\circ\Phi=K_{\mathbb H}:=\int G_{\mathbb H}(\cdot,\zeta)|\widetilde{\mathcal W}'\widetilde{\mathcal V}'|\,dA$,
$\tilde M\circ\Phi=\int G_{\mathbb H}(\cdot,\zeta)K_{\mathbb H}|\widetilde{\mathcal W}'||\widetilde{\mathcal V}'|\widetilde{\mathcal V}^{-1}dA$,
$\tilde N\circ\Phi=\int G_{\mathbb H}(\cdot,\zeta)K_{\mathbb H}|\widetilde{\mathcal W}'||\widetilde{\mathcal V}'|\widetilde{\mathcal W}^{-1}dA$, where $\tilde K,\tilde M,\tilde N$ are $K,M,N$ of the paper for the pair
$(\tilde w,\tilde v)$. All integrands are $\ge0$, so the integrals may be restricted to the disjoint sets $\widehat S_z$. We use
$G_{\mathbb H}(a,b)\ge\frac{2\operatorname{Im}a\operatorname{Im}b}{|a-\bar b|^2}$, which follows from $\log\frac1y\ge\frac{1-y^2}2$ with $y=\frac{|a-b|}{|a-\bar b|}$ and
$|a-\bar b|^2-|a-b|^2=4\operatorname{Im}a\operatorname{Im}b$.

### 7.2 The test points
Fix $N\ge3$, $\lambda=8^{-N}$, and put $\zeta_0=T_N(\frac12)+i\lambda$, $z_N=\Phi(\zeta_0)$. Let $\widehat S_z^-=\{\zeta\in\widehat S_z:r\le\frac12\rho\lambda|G_z|\}$.

* (Z1) $\widetilde{\mathcal W}(\zeta_0)\le2$ and $\widetilde{\mathcal V}(\zeta_0)\le2$. Indeed $\widehat W_N,\widehat V_N$ vanish outside $L_N$ and $|t-\zeta_0|\ge\lambda$ there, so
  $P[\widehat W_N](\zeta_0)\le\frac\lambda\pi\cdot\frac95\lambda\cdot\lambda^{-2}=\frac9{5\pi}$ and $P[\widehat V_N](\zeta_0)\le\frac1\pi$. For $M\ne N$, $\operatorname{dist}(\zeta_0,L_M)\ge\operatorname{dist}(L_N,L_M)\ge2^{-\min(N,M)-2}$
  by (F4), so by (7.3) the other copies contribute at most $\frac\lambda\pi\cdot\frac95\cdot16\sum_{M\ne N}8^{-M}4^{\min(N,M)}\le\frac\lambda\pi\cdot\frac{144}5(1+\frac1{56})<0.02$ to $\mathcal W(\zeta_0)$, and less
  to $\mathcal V(\zeta_0)$. So $\mathcal W(\zeta_0),\mathcal V(\zeta_0)<1$, and $\mathcal U(\zeta_0)\le1$ because $U\le1$.
* (Z2) For $z\in Z_{<N}$ and $\zeta\in\widehat S_z$: $G_{\mathbb H}(\zeta_0,\zeta)\ge\eta/(2\lambda)$. Indeed $\hat z\in T_N([0,1])$, so $|\operatorname{Re}\zeta_0-\hat z|\le\lambda/2$, and
  $|\zeta-\hat z|\le\rho\lambda/3$; hence $|\zeta_0-\bar\zeta|\le\frac\lambda2+\frac{\rho\lambda}3+\lambda+\frac{\rho\lambda}3\le1.6\lambda$ and $G_{\mathbb H}\ge\frac{2\lambda\eta}{2.56\lambda^2}$.
* (Z3) For $z\in Z_{<N}$ and $\zeta\in\widehat S_z^-$: $K_{\mathbb H}(\zeta)\ge c_K:=\frac{16\log2}{140625\pi}\ (\approx2.51\cdot10^{-5})$. Indeed, let
  $A_\zeta=\{\hat z+r'e^{i\theta}:r\le r'\le2r,\ \frac\pi4\le\theta\le\frac{3\pi}4\}\subset\widehat S_z$. For $\zeta'\in A_\zeta$, $|\zeta-\bar\zeta'|\le r+r'\le3r$ and $\eta\eta'\ge r^2/2$, so
  $G_{\mathbb H}(\zeta,\zeta')\ge\frac19$; by Lemma 5.2 (3), (4) and $s_z(\frac92)^k=1$, $|\widetilde{\mathcal W}'(\zeta')||\widetilde{\mathcal V}'(\zeta')|\ge\frac2{75}\cdot\frac{48}{625}\cdot\frac1{\pi^2r'^2}$; and
  $\int_{A_\zeta}r'^{-2}dA'=\frac\pi2\log2$. So $K_{\mathbb H}(\zeta)\ge\frac19\cdot\frac{96}{46875\pi^2}\cdot\frac\pi2\log2=c_K$.

Polar integrals over the cones (centre $\hat z$, $\frac\pi4\le\theta\le\frac{3\pi}4$, $\eta=r\sin\theta$, $\int\sin^2\theta\,d\theta=\frac\pi4+\frac12$), using $16\varepsilon\le\rho|G_z|$ and
$\frac{\rho|G_z|}{4\varepsilon}=\frac{3^{2N-k+5}}2\ge3^N$, $\frac{\rho|G_z|}{8\varepsilon}=\frac{3^{2N-k+5}}4\ge3^N$ (as $k\le N-1$):
(P1) $\int_{\widehat S_z}\eta^2r^{-4}dA=(\frac\pi4+\frac12)\log\frac{\rho|G_z|}{4\varepsilon}\ge(\frac\pi4+\frac12)N\log3$;
(P2) $\int_{\widehat S_z}\eta^2r^{-2}dA\ge(\frac\pi4+\frac12)\frac{15}{32}(\rho\lambda|G_z|)^2$;
(P3) $\int_{\widehat S_z^-}r^{-2}dA=\frac\pi2\log\frac{\rho|G_z|}{8\varepsilon}\ge\frac\pi2N\log3$;
(P4) $|\widehat S_z^-|\ge\frac{3\pi}{64}(\rho\lambda|G_z|)^2$.

### 7.3 The four lower bounds
In each case $k=k(z)$, the sum is over $z\in Z_{<N}$ ($2^k$ atoms of generation $k<N$), and $s_z=(2/9)^k$, $|G_z|=3^{-k-1}$.

**(8.3).** By (Z2), Lemma 5.2 (3) and (5) ($\widetilde{\mathcal V}\ge p_0$), and (P1):
$$
G(|\tilde w'|^2\tilde v)(z_N)\ge\sum_z\int_{\widehat S_z}\frac\eta{2\lambda}\Bigl(\frac2{75}\frac{\lambda s_z}{\pi r^2}\Bigr)^2\frac{16}{25}\Bigl(\frac92\Bigr)^k\frac\eta{\pi\lambda}dA
=\frac{32}{140625\pi^3}\sum_z\Bigl(\frac29\Bigr)^k\int_{\widehat S_z}\frac{\eta^2}{r^4}dA\ge\frac{32(\frac\pi4+\frac12)\log3}{140625\pi^3}N .
$$
(The $k=0$ term alone gives the bound; the constant is $\approx1.04\cdot10^{-5}$.) Since $\tilde w(z_N)\le2$ by (Z1), the best constant in (8.3) is $\ge5\cdot10^{-6}N$.

**(8.2).** By (Z2), Lemma 5.2 (4), $\widetilde{\mathcal W}\ge\mathcal W\ge\frac{16}{25}\frac{\lambda s_z\eta}{\pi r^2}$, $(\frac92)^{2k}s_z=(\frac92)^k$, and (P2):
$$
G(|\tilde v'|^2\tilde w)(z_N)\ge\sum_z\frac{18432}{9765625\pi^3}\Bigl(\frac92\Bigr)^k\lambda^{-2}\int_{\widehat S_z}\frac{\eta^2}{r^2}dA
\ge\frac{960(\frac\pi4+\frac12)}{9765625\pi^3}\rho^2\sum_z2^{-k}=\frac{960(\frac\pi4+\frac12)}{9765625\pi^3}\rho^2N .
$$
With $\tilde v(z_N)\le2$, the best constant in (8.2) is $\ge5\cdot10^{-14}N$.

**(8.5).** By (Z2), (Z3), Lemma 5.2 (3), (4), (5) ($\widetilde{\mathcal V}\le\frac94C_V(\frac92)^k\frac\eta{\pi\lambda}$, so $|\widetilde{\mathcal V}'|/\widetilde{\mathcal V}\ge\frac{64}{1875}\frac1{C_V\eta}$), and (P3):
$$
\tilde M(z_N)\ge\sum_z\int_{\widehat S_z^-}\frac\eta{2\lambda}c_K\frac2{75}\frac{\lambda s_z}{\pi r^2}\frac{64}{1875C_V\eta}dA=\frac{64c_K}{140625\pi C_V}\sum_z\Bigl(\frac29\Bigr)^k\int_{\widehat S_z^-}\frac{dA}{r^2}
\ge\frac{32c_K\log3}{140625\,C_V}N .
$$
Here $C_V\approx3.04\cdot10^5$, and the constant is $\approx2.1\cdot10^{-14}$. With $\tilde w(z_N)\le2$, (8.5) fails.

**(8.6).** By (Z2), (Z3), Lemma 5.2 (3) ($|\widetilde{\mathcal W}'|/\widetilde{\mathcal W}\ge\frac1{48\eta}$), (4) and (P4):
$$
\tilde N(z_N)\ge\sum_z\int_{\widehat S_z^-}\frac\eta{2\lambda}c_K\frac1{48\eta}\frac{48}{625\pi}\Bigl(\frac92\Bigr)^k\frac1\lambda dA\ge\sum_z\frac{c_K}{1250\pi}\Bigl(\frac92\Bigr)^k\frac{3\pi}{64}\rho^2 9^{-k-1}
=\frac{c_K\rho^2}{240000}N .
$$
With $\tilde v(z_N)\le2$, (8.6) fails.

Since these lower bounds hold at $z_N$ for every $N\ge3$ while $\tilde w(z_N),\tilde v(z_N)\le2$, no finite constant $C$ works in any of (8.2), (8.3), (8.5), (8.6). $\square$

The constants are tiny ($\rho^2\approx2.9\cdot10^{-8}$), but only their positivity and independence of $N$ matter. Note also that the
failure comes from the logarithmic number of scales ($\asymp N$) inside each copy, not from the perturbation; the perturbation only
has to be harmless on the cones, which is Lemma 5.2.

## 8. Verdicts (level 1)

* **Class (R4): VALID.** Proposition 3.2. $u$ is Borel, $0<u\le1$, and $\int_{\mathbb T}u^{-1}dm<\infty$ by the counting bound of Lemma 3.1, which
  needs $\beta<\log2/\log9$; then $\tilde w^{\pm1},\tilde v^{\pm1}\in L^1$.
* **$H$ bounded: VALID.** Theorem 4.7, with
  $\|H\|\le(\frac8{\pi^2}(\mathfrak N+1)^2+9.35)^{1/2}+2.75$, where $\mathfrak N$ is the constant of Cor. 6.5 (an absolute constant coming from the
  two-weight theorem of Lacey, Sawyer, Shen and Uriarte-Tuero, completed by Lacey; it enters only through Prop. 7.3). The cross pairs
  are handled by Lemmas 4.2–4.6. Only local $L^2$ bounds, a Hilbert–Schmidt bound and duality are used; no further two-weight theorem
  is needed.
* **$\|H_0\|=\infty$: VALID.** Proposition 6.1: $\|H_0\|\ge(c_\star/9)\sqrt N$ for all $N\ge3$, the same test functions as Prop. 7.5, with a loss
  of a factor $9$ coming from Lemma 5.2.
* **Failure of (8.2), (8.3), (8.5), (8.6): VALID.** §7. At the points $z_N=\Phi(T_N(\frac12)+i8^{-N})$ the four left sides are $\ge c\,N$ with explicit
  $c>0$, while $\tilde w(z_N),\tilde v(z_N)\le2$.

Consequently the claim holds as stated, and it answers Problem 8.3 (for the classes (R2)–(R5); not for doubling weights, which was not
claimed) and Problem 8.4 (for the class (R4)) negatively.

## 9. Remarks for the comparison

1. **Inputs from the paper.** Lemma 7.4 (statements (a)–(d), disjointness of the cones and $\int_{\widehat S_z}\eta r^{-2}dA$), Prop. 7.3, (2.3), (6.1), (G1),
   (7.1), (7.3), Lemma 7.1(a), and the computations of Lemma 2.6(ii). The only places where I go beyond a statement of the paper are:
   (i) (F8): Lemma 2.6(ii) for weights that do not vanish outside $\Phi([0,1])$. I checked that its proof never uses the support restriction
   on the weights (only on $F,G$); (ii) the two-sided bound for $P[\widehat V_N]$ on the cones (Lemma 5.2(1)), re-derived here from (6.1)
   and (G1). The lower half also appears inside the proof of Lemma 7.4(d).
2. **Why the exponent $1+\beta>1$ is needed.** For a single smeared atom of mass $s$, testing $H$ from $L^2(W^{-1})$ to $L^2(U)$ on $f=W\mathbf 1_J$
   forces $\int U(x)|x-z|^{-2}dx\lesssim1/s$, so $U\approx|x-z|$ (power exactly $1$) already produces a logarithmic divergence. With power
   $1+\beta$ and the normalisation $U\approx\kappa(\operatorname{dist}/\lambda_N)^{1+\beta}$, the bound $\int U|x-\hat z|^{-2}dx\lesssim\kappa^{4/5}/\lambda_N$ is summable against the masses
   $\lambda_Ns_z$, because $\sum_zs_z\le\frac95$ in each copy (Lemma 4.2). The same works for the Cantor part, because $V_N$ has total mass $1$
   (Lemma 4.3). Separate copies are decoupled by the disjoint neighbourhoods $R_N$, exactly as in Lemma 7.2.
3. **Why $\beta<\log2/\log9$ is needed.** Inside copy $N$, $u^{-1}$ has integral about $\lambda_N\varepsilon_N^{-\alpha-\beta}\asymp8^{-N}4^N9^{\beta N}$.
4. **Why $\kappa$ small is needed.** On the cones, $\mathcal V\asymp(\frac92)^k\eta/\lambda$ at generation $k=0$ is comparable to the Poisson extension of a
   weight of size $\asymp1$ at distance $\asymp\lambda$. So $u$ has to be small, not just bounded, on a neighbourhood of size comparable to the copy.
   That is why $u$ reaches $1$ only at distance $\approx\kappa^{-4/5}\lambda_N$ from a copy (Lemma 5.1 gives $\Theta\le4.2\cdot10^{-3}$).
5. **Numerical checks** (`/tmp/blindB/check.py`, not saved in the repository): (E1) checked by quadrature for three values of $a$; all
   numerical constants above ($\Theta$, $B_1^2$, $B_2^2$, $B_W^2$, $B_V^2$, the norms in Lemmas 4.5 and 4.6, $C_V$, $c_K$, the four constants of §7.3
   and the bound for $\int u^{-1}$) recomputed. These checks concern only arithmetic, not the inequalities themselves.
6. **Smallest missing lemma.** None identified at level 1. A hostile reader should check most carefully:
   (a) Lemma 4.4's decoupling of copies (the near region $R_N$ only for the own copy; the other copies use $U\le1$);
   (b) the duality step of Lemma 4.6 (the transpose of $H$ for the bilinear pairing is $-H-2iP_0$, not $-H$);
   (c) that Lemma 7.4 is applied to the glued pair $(W,V)$, whose Poisson extensions are those of the unperturbed pair. The
   perturbation enters only through $\mathcal U$, and is controlled by Lemma 5.1, which uses only $U(\hat z+\lambda s)\le\bar U(s)$.

