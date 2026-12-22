Curated by Paata Ivanisvili

# Blind reconstruction A, level 1 — target `beurling-constructive` (problem N148)

**Read before and during the work:** `/tmp/work/RULES_BLIND.md`, `/tmp/work/PROMPT_NOTE.md`, the brief `blind_statements_A.md`, `targets/ROLES.md`, `problems/N148-*/problem.tex`, and third-party papers (Section 10). Nothing else in the target folder was opened or listed, and no git history was used.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| P1 (1.1), main claim | **VALID**, complete proof, full range of parameters | Sections 1–4 |
| P1 (1.2) | **VALID**, complete proof | Section 5 |
| P2 (a), (b), (c) | **VALID**, complete proofs; (b) holds with $c=1$ | Section 6 |
| P3 | **VALID**, both directions | Section 7 |
| P4 | **VALID**, by $x=\cos\theta$ | Section 8 |
| P5 | **VALID**, corollary of (1.1); the rate $c\beta j$ is not optimal for large $j$ | Sections 8, 9 |
| P6, "P1 and P2 are not in print" | **CONFIRMED as far as I could search**, for general $\lambda$; for regular $\lambda$ stronger bounds are in print | Section 10 |
| P6, "this answers both requests of the source" | constructive proof: **yes**; sharp form: **only in a restricted sense, the wording needs a correction** | Sections 9, 10 |

**Correction to the wording of P6.** (1.1) is sharp as a bound in terms of the single number $S(\Lambda)$ (this is what P2(b) shows). It is not sharp for a fixed class: for regular $\lambda$ with $S(\infty)=\infty$, Theorem B of part I (Nazarov–Sodin–Volberg) is much stronger as $\Lambda\to\infty$, and for very lacunary Bernstein classes Theorem A of the source gives a faster decay than P5. These two theorems are the benchmark named in the source. Section 9 shows that the same proof gives a finer recursion, which improves P5 and contains a form of Theorem A of the source.

**Route for (1.1) in five lines.** (1) On an arc of length $R\approx c_0A/n$ a polynomial $P\in\mathcal T_n$, $\|P\|\le 2$, equals an algebraic polynomial of degree $\le 0.09A$ up to $e^{-A}$. (2) A local Remez argument then shows that $\{|P|\le e^{-A/8}\}$ is larger than $\{|P|\le 4e^{-A}\}$: an arc on which the small set has density $\ge 1/2$ is filled together with its two neighbours, and on the other arcs the density $\delta$ grows to $\max(2\delta, c\,\delta^{7/8})$. (3) Summed over the arcs, $\log(2\pi e/|\cdot|)$ is multiplied by at most $1-\kappa A/n$. (4) Apply this for a sparse sequence $n_1<n_2<\dots$ along which $\mu_n=\min(\lambda_n,\Lambda,n)$ grows by the factor 8, from the largest index down to $n_1$. The loss $A\to A/8$ is paid by the growth of $\mu$. (5) $S(\Lambda)\le C+C\sum_j\mu_{n_j}/n_j$, whatever the irregularity of $\lambda$.

Only Bernstein's inequality (with a proof), Taylor's formula, Lagrange interpolation and the factorization of polynomials are used. There is no duality, no compactness argument, no complex-analytic estimate of harmonic measure and no theory of quasianalytic classes.

**Conventions.** $|\cdot|$ is Lebesgue measure on sets, $\log$ is natural, polynomials have complex coefficients, $e^{-\infty}=0$. For an interval $I$, $3I$ is the concentric interval of triple length. Constants are absolute.

## 1. Elementary tools

**(B) Bernstein's inequality with a crude constant.** For $P\in\mathcal T_n$, $n\ge1$: $\|P'\|\le 2n\|P\|$, hence $\|P^{(k)}\|\le(2n)^k\|P\|$.
*Proof.* Let $F_n(t)=\sum_{|j|<n}(1-|j|/n)e^{ijt}\ge0$ be the Fejér kernel, $\frac1{2\pi}\int F_n=1$. For $|k|\le n$ the $k$-th Fourier coefficient of $2\sin(nt)F_n(t)$ is $\frac1i\big[(1-\frac{|k-n|}n)_+-(1-\frac{|k+n|}n)_+\big]=\frac{k}{in}$. So $P'(x)=-\frac1{2\pi}\int P(x-t)\,2n\sin(nt)F_n(t)\,dt$, and $\|P'\|\le2n\|P\|$. ∎

**Lemma 1 (Remez inequality, crude constant).** Let $J$ be a bounded interval, $G\subset J$ measurable, $|G|>0$, and $Q$ an algebraic polynomial of degree $\le m$. Then $\max_J|Q|\le\big(2e|J|/|G|\big)^m\sup_G|Q|$.
*Proof.* Let $m\ge1$ ($m=0$ is trivial). The function $\phi(x)=|G\cap(-\infty,x]|$ is continuous, nondecreasing and 1-Lipschitz, with range $[0,|G|]$. For $i=0,\dots,m$ there is $x_i\in\overline G$ with $\phi(x_i)=i|G|/m$: take the smallest solution if $i\geq 1$ and the largest one if $i=0$; on one side of it every neighbourhood contains a part of $G$ of positive measure. Then $|x_i-x_j|\ge|i-j||G|/m$, and $|Q(x_i)|\le\sup_G|Q|$ by continuity. Lagrange interpolation gives for $x\in J$
$$|Q(x)|\le\sup_G|Q|\sum_{i=0}^m\prod_{j\ne i}\frac{|x-x_j|}{|x_i-x_j|}\le\sup_G|Q|\Big(\frac{m|J|}{|G|}\Big)^m\sum_{i=0}^m\frac1{i!(m-i)!}=\sup_G|Q|\Big(\frac{m|J|}{|G|}\Big)^m\frac{2^m}{m!},$$
and $m^m/m!\le e^m$. ∎

**Lemma 2 (Remez inequality on the circle, crude constant).** Let $n\ge1$, $P\in\mathcal T_n$, $E\subset\mathbb T$ measurable, $|E|>0$. Then $\|P\|\le(C_1/|E|)^{2n}\sup_E|P|$ with $C_1=3\sqrt3\,\pi e<45$.
*Proof.* View $E\subset[0,2\pi)$. As in Lemma 1 choose $\theta_i\in\overline E$ with $|E\cap[0,\theta_i]|=i|E|/(2n+1)$, $i=0,\dots,2n$. For $i<j$ both arcs between $\theta_i$ and $\theta_j$ are long: $\theta_j-\theta_i\ge(j-i)|E|/(2n+1)$ and $2\pi-(\theta_j-\theta_i)\ge(2n+1-(j-i))|E|/(2n+1)$. By $|\sin(t/2)|\ge|t|/\pi$ for $|t|\le\pi$, $|\sin\frac{\theta_i-\theta_j}2|\ge\frac{|E|}{\pi(2n+1)}\min(|i-j|,2n+1-|i-j|)$. For fixed $i$ the last minimum takes each value $1,\dots,n$ exactly twice. The interpolation formula $P(\theta)=\sum_iP(\theta_i)\prod_{j\ne i}\frac{\sin((\theta-\theta_j)/2)}{\sin((\theta_i-\theta_j)/2)}$ (both sides are in $\mathcal T_n$ and agree at $2n+1$ points) gives
$$\|P\|\le(2n+1)\Big(\frac{\pi(2n+1)}{|E|}\Big)^{2n}\frac{1}{(n!)^2}\sup_E|P|\le(2n+1)\Big(\frac{3\pi e}{|E|}\Big)^{2n}\sup_E|P|,$$
since $n!\ge(n/e)^n$ and $(2n+1)/n\le3$. Finally $2n+1\le3^n$. ∎

**Lemma 3 (localization).** Put $\tau=0.09$ and $c_0=\frac\tau ee^{-2/\tau}\in(0,1)$. Let $P\in\mathcal T_n$, $n\ge1$, $\|P\|\le2$, $A\ge17$, and let $K\subset\mathbb R$ be an interval with $|K|\le c_0A/n$. Then there is an algebraic polynomial $Q$ of degree $\le m:=\lfloor\tau A\rfloor$, $m\ge1$, with $|P-Q|\le e^{-A}$ on $K$.
*Proof.* Let $Q$ be the Taylor polynomial of degree $m$ of $P$ at the midpoint of $K$. By (B) and $(m+1)!\ge((m+1)/e)^{m+1}$, and $m+1>\tau A$,
$$|P-Q|\le\frac{(|K|/2)^{m+1}}{(m+1)!}(2n)^{m+1}\cdot2\le2\Big(\frac{en|K|}{m+1}\Big)^{m+1}\le2\Big(\frac{ec_0}\tau\Big)^{m+1}=2e^{-2(m+1)/\tau}\le2e^{-2A}\le e^{-A}\quad\text{on }K.\ ∎$$

## 2. The local spreading lemma

**Lemma 4.** Let $B\ge15$, let $m$ be an integer with $1\le m\le B/10$, $Q$ an algebraic polynomial of degree $\le m$, $J$ a compact interval, $\max_J|Q|\le3$. Let $G\subset J$ be measurable, $|G|=\delta|J|$ with $\delta>0$, $|Q|\le e^{-B}$ on $G$, and put $F=\{x\in J:|Q(x)|\le e^{-B/4}\}$. Then

1. if $\delta\ge1/2$, then $|Q|\le e^{-B/4}$ on $3J$;
2. $|F|\ge\min(|J|,2|G|)$;
3. if $\delta\le16^{-4}$, then $|F|\ge\frac16\delta^{7/8}|J|$.

*Proof.* If $Q\equiv0$ everything is trivial. Let $Q\not\equiv0$. Note $G\subset F$.

*(1)* By Lemma 1 on $3J\supset G$: $\max_{3J}|Q|\le(12e)^me^{-B}\le e^{-B(1-0.1\log(12e))}\le e^{-0.65B}\le e^{-B/4}$.

*Remark on components.* On any compact interval $I\subset J$ the set $F\cap I$ is a finite union of disjoint compact intervals (possibly points), because $|Q|^2$ is a polynomial on $\mathbb R$. If $F\cap I\ne I$ and $H$ is a nondegenerate component of $F\cap I$, then some endpoint $y$ of $H$ is interior to $I$ and is a limit of points of $I\setminus F$. By continuity $|Q(y)|=e^{-B/4}$.

*(2)* Let $F\ne J$ and let $H$ be a component of $F$ with $|G\cap H|>0$. With $y$ as in the remark for $I=J$, Lemma 1 on $H$ gives $e^{-B/4}\le(2e|H|/|G\cap H|)^me^{-B}$. So $|H|\ge\frac1{2e}e^{3B/(4m)}|G\cap H|\ge\frac{e^{7.5}}{2e}|G\cap H|\ge2|G\cap H|$. Sum over the components.

*(3)* An affine change of variable allows $J=[0,1]$. Put $L=\log(1/\delta)\ge16\log2$, $r=\delta^{1/2}\le1/256$, $\nu_0=4B/L$. Let $z_1,z_2,\dots$ be the zeros of $Q$ in $\mathbb C$ with multiplicity (at most $m$ of them), $\overline D(x,r)$ the closed disc.

*Case I: some $x_1\in[0,1]$ has $\nu\ge\nu_0$ zeros in $\overline D(x_1,r)$.* Write $Q=q\prod_{|z_j-x_1|\le r}(x-z_j)$, $\deg q\le m-\nu$. The set $G_1=\{x\in[0,1]:|x-x_1|\ge1/4\}$ has $|G_1|\ge1/2$, and there $|x-z_j|\ge\frac14-r\ge\frac18$ for these zeros. So $|q|\le3\cdot8^\nu$ on $G_1$, and by Lemma 1, $|q|\le3\cdot8^\nu(4e)^{m-\nu}\le3(4e)^m$ on $[0,1]$. For $y\in[0,1]$, $|y-x_1|\le r$:
$$|Q(y)|\le3(4e)^m(2r)^\nu=3(4e)^me^{-\nu(L/2-\log2)}\le3(4e)^me^{-\nu L/4}\le3(4e)^me^{-B}\le3e^{-0.76B}\le e^{-B/4},$$
using $\log2\le L/16$, $\nu L\ge4B$, $m\log(4e)\le0.24B$, $\log 3\le0.51B$. So $F\supset[0,1]\cap[x_1-r,x_1+r]$ and $|F|\ge r=\delta^{1/2}$.

*Case II: for every $x\in[0,1]$ the disc $\overline D(x,r)$ contains fewer than $\nu_0$ zeros.* Divide $[0,1]$ into $N=\lceil2/r\rceil$ equal compact intervals $I_k$ with centres $x_k$ and length $\ell=1/N\in[r/3,r/2]$. Fix $k$ and write $Q=q_1q_2$, where $q_1=\prod_{|z_j-x_k|\le r}(x-z_j)$ has degree $\nu_k<\nu_0$ and $q_2$ contains the other zeros and the leading coefficient. If $|z-x_k|>r$ and $x,y\in I_k$, then $|x-z|\ge\frac34r$ and $|x-y|\le\frac r2$, so $|y-z|\le2|x-z|$. Hence $\max_{I_k}|q_2|\le2^m\min_{I_k}|q_2|$.

Suppose $F\cap I_k\ne I_k$, and let $H$ be a component of $F\cap I_k$ with $|G\cap H|>0$. Take $y$ from the remark. By Lemma 1 for $q_1$ on $H$,
$$e^{-B/4}=|q_1(y)q_2(y)|\le\Big(\frac{2e|H|}{|G\cap H|}\Big)^{\nu_k}\sup_{G\cap H}|q_1|\cdot2^m\min_{I_k}|q_2|\le\Big(\frac{2e|H|}{|G\cap H|}\Big)^{\nu_k}2^me^{-B}.$$
So $(2e|H|/|G\cap H|)^{\nu_k}\ge e^{3B/4-0.07B}\ge e^{B/2}$. Hence $\nu_k\ge1$, and $2e|H|/|G\cap H|\ge e^{B/(2\nu_k)}\ge e^{B/(2\nu_0)}=e^{L/8}=\delta^{-1/8}$. Summing over the components $H$: $|F\cap I_k|\ge\frac1{2e}\delta^{-1/8}|G\cap I_k|$ (trivially true if $|G\cap I_k|=0$).

If $F\cap I_k=I_k$ for some $k$, then $|F|\ge r/3=\frac13\delta^{1/2}$. Otherwise we sum over $k$ and get $|F|\ge\frac1{2e}\delta^{7/8}$. In all cases $|F|\ge\frac16\delta^{7/8}$. ∎

*Comment.* Part 3 is a crude and uniform version of the comparison lemma of the source (Section 3 there), with a different proof. It (a power gain, not only a constant factor) is what produces the double exponential. With part 2 alone, one step at $A\approx n$ would only multiply the measure by a constant, and (1.1) would have $\log(C/|E|)$ in place of $\log\log(C/|E|)$. The point of the proof is that small sets with few zeros nearby see a polynomial of smaller degree $\nu_0=4B/\log(1/\delta)$.

## 3. The global spreading lemma

**Lemma 5.** There is an absolute constant $\kappa\in(0,1)$ with the following property. Let $n\ge1$, $P\in\mathcal T_n$, $\|P\|\le2$, $17\le A\le n$, $E\subset\mathbb T$ measurable, $|E|>0$, $|P|\le4e^{-A}$ on $E$, and $E'=\{x\in\mathbb T:|P(x)|\le e^{-A/8}\}$. If $E'\ne\mathbb T$, then
$$\log\frac{2\pi e}{|E'|}\le\Big(1-\kappa\frac An\Big)\log\frac{2\pi e}{|E|}.$$

*Proof.* Let $N=\lceil6\pi n/(c_0A)\rceil$, $R=2\pi/N$. Then $3R\le c_0A/n$, and $N\le7\pi n/(c_0A)$, so $R\ge\frac{2c_0}7\frac An$. Divide $\mathbb T$ into $N$ consecutive arcs $I_1,\dots,I_N$ of length $R$ (cyclic order). Let $Q_i$ be the polynomial of Lemma 3 for $K=3I_i$, and $B=A-\log5$. Since $A\ge17$, $B\ge0.9A\ge15$ and $m=\lfloor0.09A\rfloor\le B/10$. On $E\cap I_i$: $|Q_i|\le4e^{-A}+e^{-A}=e^{-B}$. On $3I_i$: $|Q_i|\le3$. Where $|Q_i|\le e^{-B/4}$ on $3I_i$ we have $|P|\le e^{-B/4}+e^{-A}\le2e^{-B/4}\le2e^{-0.1A}e^{-A/8}\le e^{-A/8}$. Also $E\subset E'$, because $4e^{-A}\le e^{-A/8}$.

Put $\delta_i=|E\cap I_i|/R$, $\delta_i'=|E'\cap I_i|/R$, $\rho=1/N=R/2\pi$, $\delta=|E|/2\pi=\rho\sum\delta_i$, $\delta'=|E'|/2\pi=\rho\sum\delta'_i$. Lemma 4 with $J=\overline{I_i}$, $G=E\cap I_i$, $Q=Q_i$ gives, whenever $\delta_i>0$:

(i) $\delta_i\ge\frac12$ implies $3I_i\subset E'$; (ii) $\delta'_i\ge\min(1,2\delta_i)$; (iii) $\delta_i\le16^{-4}$ implies $\delta'_i\ge\frac16\delta_i^{7/8}$.

*Case 1: $\delta_i\ge\frac12$ for some $i$.* Not for all $i$, since $E'\ne\mathbb T$. So there are neighbours $i,i'$ with $\delta_i\ge\frac12>\delta_{i'}$, and $I_{i'}\subset3I_i\subset E'$. Hence $|E'|\ge|E|+R/2$, that is $\delta'\ge\delta(1+t)$ with $t=\frac{R}{4\pi\delta}$. Here $t\le1$, because $\delta\ge\frac1{2\pi}\cdot\frac R2$. By $\log(1+t)\ge t\log2$ on $[0,1]$ and $\log\frac e\delta=1+\log\frac1\delta\le\frac1\delta$,
$$\log\frac e{\delta'}\le\log\frac e\delta-\frac{R\log2}{4\pi\delta}\le\Big(1-\frac{\log2}{4\pi}R\Big)\log\frac e\delta.$$

*Case 2: $\delta_i<\frac12$ for all $i$.* By (ii), $\delta'\ge2\delta$. Put $\eta=e^{-127}$ (so $\eta\le16^{-4}$).

*Case 2a: $\delta\ge\eta\rho^2$.* Then $\rho\log\frac e\delta\le\rho\log\frac e\eta+2\rho\log\frac1\rho\le128+1=129$, so $\log\frac e{\delta'}\le\log\frac e\delta-\log2\le(1-\frac{\log2}{129}\rho)\log\frac e\delta$.

*Case 2b: $\delta<\eta\rho^2$.* Every $\delta_i\le\delta/\rho\le\eta\rho\le16^{-4}$, so (iii) applies. By $\sum\delta_i^{7/8}\ge(\sum\delta_i)^{7/8}$ and $\rho\ge\delta^{1/2}$ (as $\delta<\eta\rho^2\leq \rho^2$),
$$\delta'\ge\frac\rho6\sum_i\delta_i^{7/8}\ge\frac\rho6\Big(\frac\delta\rho\Big)^{7/8}=\frac16\rho^{1/8}\delta^{7/8}\ge\frac16\delta^{15/16}.$$
So $\log\frac e{\delta'}\le\frac{15}{16}\log\frac e\delta+\log(6e)\le\frac{15}{16}\log\frac e\delta+4$. Since $\log\frac e\delta\ge\log\frac e\eta=128$, $4\le\frac1{32}\log\frac e\delta$, and $\log\frac e{\delta'}\le\frac{31}{32}\log\frac e\delta\le(1-\frac\rho{32})\log\frac e\delta$.

In every case $\log\frac e{\delta'}\le(1-\kappa_1R)\log\frac e\delta$ with an absolute $\kappa_1>0$, and $R\ge\frac{2c_0}7\frac An$. ∎

## 4. Proof of P1, (1.1)

Put $\mu_n=\min(\lambda_n,\Lambda,n)$, $n\ge n_0$. This is a finite nondecreasing sequence, $\mu_n\le n$. Let $P_n\in\mathcal T_n$, $\|f-P_n\|=E_n(f)\le e^{-\lambda_n}\le e^{-5}$. So $1-e^{-5}\le\|P_n\|\le2$.

*Choice of the scales.* Let $n_1$ be the least $n\ge n_0$ with $\mu_n\ge17$, and let $n_{j+1}$ be the least $n>n_j$ with $\mu_n\ge8\mu_{n_j}$, as long as such $n$ exist. The sequence may be empty, finite or infinite. Since $\sum_{n\ge k}n^{-2}\le2/k$,
$$S(\Lambda)\le17\sum_{n\ge1}\frac1{n^2}+\sum_j8\mu_{n_j}\sum_{n\ge n_j}\frac1{n^2}\le34+16\sum_j\frac{\mu_{n_j}}{n_j}.\tag{4.1}$$

*Claim.* For every $J$ for which $n_J$ is defined, $\kappa\sum_{j\le J}\mu_{n_j}/n_j\le\log\log\frac{2\pi e}{|E|}$.

*Proof.* We construct sets $F_J,F_{J-1},\dots,F_0$ of positive measure with $|f|\le2e^{-\mu_{n_j}}$ on $F_j$ for $1\le j\le J$. Let $F_J=E$, where $|f|\le e^{-\Lambda}\le e^{-\mu_{n_J}}$. Given $F_j$, $j\ge1$: on $F_j$ we have $|P_{n_j}|\le2e^{-\mu_{n_j}}+e^{-\lambda_{n_j}}\le4e^{-\mu_{n_j}}$. Apply Lemma 5 with $n=n_j$, $P=P_{n_j}$, $A=\mu_{n_j}\in[17,n_j]$, and let $F_{j-1}=\{|P_{n_j}|\le e^{-\mu_{n_j}/8}\}$. It is not $\mathbb T$, because $e^{-17/8}<1-e^{-5}\le\|P_{n_j}\|$. So
$$\log\log\frac{2\pi e}{|F_{j-1}|}\le\log\log\frac{2\pi e}{|F_j|}+\log\Big(1-\kappa\frac{\mu_{n_j}}{n_j}\Big)\le\log\log\frac{2\pi e}{|F_j|}-\kappa\frac{\mu_{n_j}}{n_j}.$$
If $j\ge2$, then on $F_{j-1}$: $|f|\le e^{-\mu_{n_j}/8}+e^{-\lambda_{n_j}}\le2e^{-\mu_{n_j}/8}\le2e^{-\mu_{n_{j-1}}}$, as required. After $J$ steps, since $|F_0|\le2\pi$, $0\le\log\log\frac{2\pi e}{|F_0|}\le\log\log\frac{2\pi e}{|E|}-\kappa\sum_{j\le J}\frac{\mu_{n_j}}{n_j}$. ∎

The claim holds for all $J$, so with (4.1)
$$\boxed{\ S(\Lambda)\le34+\frac{16}\kappa\log\log\frac{2\pi e}{|E|}\ }$$
which is (1.1). If $S(\Lambda)=\infty$, no such $E$ with $|E|>0$ exists.

*The second form.* Let $E=\{|f|\le e^{-\Lambda}\}$, and let $C\ge 2\pi e$ be the constant in (1.1). If $|E|=0$ there is nothing to prove. If $S(\Lambda)\ge2C$, then $\log\log\frac C{|E|}\ge\frac{S}{C}-1\ge\frac{S}{2C}$, so $|E|\le C\exp(-\exp(S/2C))$. If $S(\Lambda)<2C$, then $|E|\le2\pi\le2\pi e^e\exp(-\exp(S/2C))$. Conversely, the second form gives (1.1) by taking logarithms twice. So the two forms are equivalent up to the values of the constants. ∎

**Remarks on the statement.** (a) Monotonicity of $\lambda$ is no restriction: $E_n(f)$ is nonincreasing in $n$, so $\lambda_n$ may always be replaced by $\max_{n_0\le k\le n}\lambda_k$. (b) The lower bound 5 is used only through $e^{-5}<1-e^{-17/8}$. (c) Existence of best approximants is not needed: near-best ones do as well, so there is no hidden compactness. (d) For $\Lambda=\infty$, (1.1) says: if $\sum_n\min(\lambda_n,n)/n^2=\infty$, then $f\ne0$ almost everywhere. This is the "if" part of Beurling's theorem.

## 5. Proof of P1, (1.2)

Let $n\ge n_0$, $s=\min(\lambda_n,\Lambda)$. On $E$, $|P_n|\le e^{-\Lambda}+e^{-\lambda_n}\le2e^{-s}$. By Lemma 2, $1-e^{-5}\le\|P_n\|\le(C_1/|E|)^{2n}2e^{-s}$. So $s<\infty$ and $s\le2n\log\frac{C_1}{|E|}+\log\frac2{1-e^{-5}}\le3n\log\frac{C_1}{|E|}$, because $\log\frac2{1-e^{-5}}<1<\log\frac{C_1}{2\pi}$. ∎

## 6. Proof of P2

**(a)** Let $c\in(0,1)$ be a small absolute constant, fixed below, and $S(\Lambda)\le c$, $\mu_n=\min(\lambda_n,\Lambda,n)$.

*Consequences.* For $n\ge n_0$, $\mu_n/n\le\sum_{k\ge n}\mu_n/k^2\le S(\Lambda)\le c$, so $\mu_n\le cn<n$ and $\mu_n=\min(\lambda_n,\Lambda)$. Since $\mu_n\ge5$ for $n\ge\max(n_0,5)$, also $c\ge5/\max(n_0,5)$, so $n_0\ge5/c$. (So the hypothesis forces $n_0$ to be large, and the statement is not vacuous.)

*The basic function.* Let $2^{k_0}\le n_0<2^{k_0+1}$. For $k\ge k_0$ put $M_k=\mu_{2^{k+1}}$, $p_k=\lceil2M_k\rceil+2k+10$, $a_k=e2^{-k}$. The block $[2^{k+1},2^{k+2})$ contributes at least $M_k2^{k+1}4^{-(k+2)}=M_k2^{-k-3}$ to $S(\Lambda)$, so $\sum_{k\ge k_0}M_k2^{-k}\le8c$. Hence
$$\sigma:=\sum_{k\ge k_0}p_ka_k\le e\Big(16c+\sum_{k\ge k_0}(2k+11)2^{-k}\Big)\le\frac\pi2$$
if $c$ is small enough, because $2^{k_0}>n_0/2\ge\frac5{2c}$. This fixes $c$. Let $X=\sum_{k\ge k_0}\sum_{i\le p_k}a_kU_{k,i}$ with independent $U_{k,i}$ uniform on $[-1,1]$. The series converges absolutely, $|X|\le\sigma\le\pi/2$, the law of $X$ is symmetric, and its characteristic function is $G(\xi)=\prod_{k\ge k_0}\big(\frac{\sin a_k\xi}{a_k\xi}\big)^{p_k}$, real and even, $G(0)=1$. If $2^k\le|j|<2^{k+1}$ with $k\ge k_0$, then $|a_kj|\ge e$ and $|G(j)|\le e^{-p_k}\le e^{-2M_k-2k-10}$. For $n\ge n_0$ and $2^k\le n<2^{k+1}$ we have $M_i\ge M_k\ge\mu_n$ for $i\ge k$, so
$$\sum_{|j|>n}|G(j)|\le\sum_{i\ge k}2^{i+1}e^{-2M_i-2i-10}\le e^{-2\mu_n-10}\,\frac2{1-2e^{-2}}\le e^{-8}e^{-2\mu_n}\qquad(n\ge n_0).\tag{6.1}$$
So $g(x)=\frac1{2\pi}\sum_{j\in\mathbb Z}G(j)e^{ijx}$ is a continuous function on $\mathbb T$; it is the density of $X$. It is real, even, $\ge0$, $g=0$ on $\{\pi/2\le|x|\le\pi\}$, and $\int g=1$, so $\|g\|\ge1/\pi$.

*If $\lambda_n<\Lambda$ for all $n\ge n_0$:* then $\mu_n=\lambda_n$. Take $f=g/\|g\|$. It vanishes on $\{\pi/2\le|x|\le\pi\}$, and $E_n(f)\le\frac\pi{2\pi}e^{-8}e^{-2\lambda_n}\le e^{-\lambda_n}$.

*Otherwise* let $n_1$ be the least $n\ge n_0$ with $\lambda_n\ge\Lambda$. Then $\Lambda=\mu_{n_1}\le cn_1<\infty$. Take $h=\frac1{2\pi}\sum_{|j|\le n_1}G(j)e^{ijx}\in\mathcal T_{n_1}$ and $f=h/\|h\|$, real and even. By (6.1), $\|g-h\|\le\frac1{2\pi}e^{-8-2\Lambda}$, so $\|h\|\ge\frac1\pi-\frac1{2\pi}=\frac1{2\pi}$, and on $\{\pi/2\le|x|\le\pi\}$ $|f|\le2\pi\cdot\frac1{2\pi}e^{-8-2\Lambda}\le e^{-\Lambda}$. For $n\ge n_1$, $E_n(f)=0$. For $n_0\le n<n_1$, $\lambda_n<\Lambda$, $\mu_n=\lambda_n$, and $E_n(f)\le2\pi\cdot\frac1{2\pi}\sum_{|j|>n}|G(j)|\le e^{-8-2\lambda_n}\le e^{-\lambda_n}$. ∎

**(b)** Let $0<\delta\le e^{-5/2}$, $h(x)=\sin^2(x/2)=\frac{1-\cos x}2\in\mathcal T_1$, $f_0=\max(h-\delta^2/4,0)$, $f=f_0/(1-\delta^2/4)$. Then $\|f\|=1$, and $f=0$ where $|\sin(x/2)|\le\delta/2$, in particular on $[-\delta,\delta]$, a set of measure $2\delta$. Since $0\le h-f_0\le\delta^2/4$, $E_n(f)\le\frac{\delta^2/4}{1-\delta^2/4}\le\delta^2$ for all $n\ge1$. Take $n_0=1$ and $\lambda_n=2\log\frac1\delta\ge5$ for all $n$. Then $S(\infty)\ge\sum_{n\le2\log(1/\delta)}\frac1n\ge\log\big(2\log\tfrac1\delta\big)\ge\log\log\tfrac1\delta$. ∎

So the double exponential in (1.1) cannot be improved, already for a constant sequence $\lambda$.

**(c)** $f(x)=\sin^{2n}(x/2)=\big(\frac{1-\cos x}2\big)^n\in\mathcal T_n$, $\|f\|=1$, and on $[-\delta,\delta]$ $|f|\le(\delta/2)^{2n}=e^{-2n\log(2/\delta)}$. ∎ (Valid for all $0<\delta\le\pi$ and $n\ge1$. $\Lambda\ge5$ holds for all $n\geq 1$ if $\delta\le2e^{-5/2}$.) With $\lambda_n=\infty$ this shows that (1.2) is sharp up to the constant.

## 7. Proof of P3

*Transference.* For $f\in C[-1,1]$ let $F(\theta)=f(\cos\theta)$. Then $E_n(F)=E_n^{\rm alg}(f)$. Indeed, $p(\cos\theta)\in\mathcal T_n$ for $\deg p\le n$. Conversely the even part of a best approximant $T\in\mathcal T_n$ of $F$ is at least as good and has the form $p(\cos\theta)$ with $\deg p\le n$. If $Z\subset[-1,1]$ is measurable and $\tilde Z=\{\theta\in\mathbb T:\cos\theta\in Z\}$, then $|\tilde Z|\ge2|Z|$, since $\cos$ is 1-Lipschitz and maps each of the two halves of $\tilde Z$ onto $Z$.

*Convergence ⟹ a function with a zero set of positive measure.* Assume $\sum n^{-2}\log(1/e_n)<\infty$. Then all $e_n>0$. Let $\lambda_n=\max(5,\log\frac1{e_n})$, nondecreasing, with $\sum\lambda_n/n^2<\infty$. Choose $n_0$ with $\sum_{n\ge n_0}\lambda_n/n^2\le c$, $c$ from P2(a). By P2(a) with $\Lambda=\infty$ there is a real even $F$, $\|F\|=1$, $E_n(F)\le e^{-\lambda_n}\le e_n$ for $n\ge n_0$, $F=0$ on $\{\pi/2\le|\theta|\le\pi\}$. Define $f$ by $f(\cos\theta)=e_{n_0}F(\theta)$. Then $f\in C[-1,1]$, $f\not\equiv0$, $f=0$ on $[-1,0]$. For $n\ge n_0$, $E_n^{\rm alg}(f)\le e_{n_0}e_n\le e_n$, and for $1\le n<n_0$, $E_n^{\rm alg}(f)\le\|f\|=e_{n_0}\le e_n$. So $f\in\mathcal F$.

*A function with a zero set of positive measure ⟹ convergence.* Let $f\in\mathcal F$ vanish on $Z$, $|Z|>0$. If $\lim e_n>0$, the series converges. Let $e_n\to0$. Put $F(\theta)=f(\cos\theta)/\|f\|$ and $\lambda_n=\log(\|f\|/e_n)$, a nondecreasing sequence with limit $\infty$. Choose $n_0$ with $\lambda_{n_0}\ge5$. Since $E_n(F)\le e^{-\lambda_n}$ and $F=0$ on $\tilde Z$, $|\tilde Z|>0$, (1.1) with $\Lambda=\infty$ gives $\sum_{n\ge n_0}\min(\lambda_n,n)/n^2<\infty$. If $\lambda_n\ge n$, then $\sum_{k=n}^{2n}\min(\lambda_k,k)/k^2\ge n(n+1)/(4n^2)\ge\frac14$. Infinitely many such $n$ would give infinitely many disjoint blocks $[n,2n]$ and a divergent sum. So $\lambda_n\ge n$ for finitely many $n$ only. Hence every $\lambda_n$ is finite, $\sum_{n\ge n_0}\lambda_n/n^2<\infty$, and $\sum_{n\ge1}n^{-2}\log(1/e_n)<\infty$, because $\log(1/e_n)=\lambda_n-\log\|f\|$. ∎

## 8. Proofs of P4 and P5

**P4.** Let $f\in C[-1,1]$, $\|f\|=1$, $E^{\rm alg}_n(f)\le e^{-\lambda_n}$ for $n\ge n_0$, $E\subset[-1,1]$, $|E|>0$, $|f|\le e^{-\Lambda}$ on $E$. Apply P1 to $F(\theta)=f(\cos\theta)$ and $\tilde E=\{\cos\theta\in E\}$, $|\tilde E|\ge2|E|$ (Section 7). The right-hand sides of (1.1) and (1.2) are decreasing functions of the measure, so they hold with $|E|$ in place of $|\tilde E|$. ∎

**P5.** Let $n_0:=n_1$ and $\lambda_n=\beta n_i$ for $n_i\le n<n_{i+1}$ (if the sequence is finite, the last value is kept for all larger $n$). This is nondecreasing, $\lambda_n\ge\beta n_1\ge5$, and $E_n(f)\le E_{n_i}(f)\le e^{-\lambda_n}$. Let $\Lambda=\beta n_j\ge5$. For $i\le j$ and $n_i\le n<2n_i\le n_{i+1}$, $\min(\lambda_n,\Lambda,n)=\beta n_i$, since $\beta\le1$. So
$$S(\Lambda)\ge\sum_{i\le j}\beta n_i\sum_{n_i\le n<2n_i}\frac1{n^2}\ge\sum_{i\le j}\beta n_i\cdot\frac{n_i}{4n_i^2}=\frac{\beta j}4,$$
and the second form of (1.1) gives $|\{|f|\le e^{-\beta n_j}\}|\le C\exp(-\exp(c\beta j/4))$. ∎

## 9. In which sense (1.1) is sharp, and what the same proof gives beyond it

**9.1. Sharp as a function of $S$.** For $s\ge1$ let $M(s)$ be the supremum of $|\{|f|\le e^{-\Lambda}\}|$ over all $f,n_0,\lambda,\Lambda$ as in P1 with $S(\Lambda)\ge s$. Then
$$2\exp(-e^{s})\le M(s)\le C\exp(-e^{cs}).$$
The right inequality is (1.1). The left one is Section 6(b) with $\delta=\exp(-e^s)$ (here $e^s\ge5/2$). This is the precise content of the word "sharp" for P1 and P2.

**9.2. Lemma 6 (addition to Lemma 5).** There is an absolute constant $C_2$ such that in Lemma 5, with $\ell=\log\frac{2\pi e}{|E|}$ and $\ell'=\log\frac{2\pi e}{|E'|}$: if $\ell'\ge C_2+2\log\frac nA$, then $\ell\ge\frac{32}{31}\ell'$.
*Proof.* $E\subset E'$, so $\ell\ge\ell'$. In the notation of the proof of Lemma 5, $\rho=\frac R{2\pi}\ge\frac{c_0}{7\pi}\frac An$, so $\delta=e^{1-\ell}\le e^{1-C_2}(\frac An)^2<\eta\rho^2$ if $C_2$ is large. Since $\eta\rho^2<\rho/2$, Case 1 is excluded (there $\delta\ge\rho/2$), and Case 2b gives $\ell'\le\frac{31}{32}\ell$. ∎

*Recursion.* In Section 4 put $\rho_j=\mu_{n_j}/n_j$, $\ell_j=\log\frac{2\pi e}{|F_j|}$, so $\ell_0\ge1$. By Lemmas 5 and 6, $\ell_j\ge L_j$ for $0\le j\le J$, where
$$L_0=1,\qquad L_j=\tfrac{32}{31}L_{j-1}\ \text{ if }L_{j-1}\ge C_2+2\log\tfrac1{\rho_j},\qquad L_j=(1+\kappa\rho_j)L_{j-1}\ \text{ otherwise}$$
(induction; use $\ell_j\ge\ell_{j-1}/(1-\kappa\rho_j)\ge(1+\kappa\rho_j)\ell_{j-1}$). So $|E|\le2\pi e\cdot e^{-L_J}$. Only the ratios $\mu_{n_j}\ge8\mu_{n_{j-1}}$ and $\mu_{n_1}\ge17$ are used, so any such sequence of indices is allowed. (1.1) is what remains if only the second alternative is used.

**9.3. P5 improved.** Let $f,\beta,(n_i)$ be as in P5. Then for all $j\ge1$
$$|\{|f|\le e^{-\beta n_j}\}|\le2\pi e\exp\Big(-\big(\tfrac{32}{31}\big)^{\lfloor j/3\rfloor-k_0(\beta)}\Big),\qquad k_0(\beta)=\Big\lceil\frac2{\kappa\beta}\log\big(C_2+2\log\tfrac1\beta\big)\Big\rceil .$$
So for $j\ge C\beta^{-1}\log\log(C/\beta)$ the inner exponent grows at an absolute linear rate in $j$, not at the rate $c\beta$.
*Proof.* Let $\Lambda=\beta n_j$. Then $\mu_{n_i}=\beta n_i$ for $i\le j$. Use the indices $j,j-3,j-6,\dots\ge3$; there are $J=\lfloor j/3\rfloor$ of them, consecutive ones have ratio $\ge8$, $\mu_{n_3}\ge4\beta n_1\ge20$, and every $\rho$ equals $\beta$. Each step gives at least the factor $1+\kappa\beta$ (note $\kappa<\frac1{31}$), so $L_k\ge(1+\kappa\beta)^k\ge e^{\kappa\beta k/2}$, and $L_k\ge C_2+2\log\frac1\beta$ for $k\ge k_0$ (we may take $C_2\geq 2$). From then on each step gives the factor $\frac{32}{31}$. If $J\le k_0$, the bound is trivial. ∎

**9.4. A form of Theorem A of the source.** Let in addition $(n_i)$ be infinite, $n_{i+1}/n_i\to\infty$, and $m_j=|\{|f|\le e^{-\beta n_j}\}|$. Then $|\log m_{j+1}|/|\log m_j|\to\infty$.
*Proof.* Let $\ell^*_j=\log\frac{2\pi e}{m_j}$; it tends to $\infty$ by P5. Fix $j$, $T=n_{j+1}/n_j$, $P=P_{n_{j+1}}$, $A_i=8^{-i}\beta n_{j+1}$, and an integer $q\ge0$ with $8^q\le T/2$, so $A_q\ge2\beta n_j\geq 10$. Let $G_0=\{|f|\le e^{-A_0}\}$ (assume $|G_0|>0$) and $G_i=\{|P|\le e^{-A_i}\}$, $1\le i\le q$. On $G_i$, $|P|\le4e^{-A_i}$, so for $i<q$ Lemma 5 applies with $n=n_{j+1}$, $A=A_i\ge80$, $E=G_i$, $E'=G_{i+1}$. On $G_q$: $|f|\le e^{-A_q}+e^{-A_0}\le2e^{-2\beta n_j}\le e^{-\beta n_j}$. So $|G_i|\le|G_q|\le m_j$ for all $i$. If $\ell^*_j\ge C_2+2\log\frac1\beta+2q\log8$, Lemma 6 applies in all $q$ steps, and $\ell^*_{j+1}\ge(\frac{32}{31})^q\ell^*_j$. Both conditions on $q$ allow $q\to\infty$ as $j\to\infty$. ∎
(The source has the levels $E^*_{n_j}(f)=\max(E_{n_j}(f),e^{-n_j})$ in place of $e^{-\beta n_j}$.)

**9.5. (1.1) is not sharp for a fixed regular class.** Let $\lambda_n=n/\log n$ for $n\ge n_0\ge20$. Here $S(\Lambda)\le\log\log\Lambda+C(n_0)$ for large $\Lambda$, so the right-hand side of (1.1) is at least $C\exp(-C'(n_0)(\log\Lambda)^{c})$. The truth is much smaller: $|\{|f|\le e^{-\Lambda}\}|\le C(n_0)e^{-c(n_0)\Lambda}$.
*Proof from Theorem B of part I.* For $k>n_0$, $|\hat f(\pm k)|\le E_{k-1}(f)\le e^{-\lambda_{k-1}}$, and $|\hat f|\le1$. Hence $\|f^{(j)}\|\le K^{j+1}(j\log(j+e))^j$ with $K=K(n_0)\geq 1$. The function $g(x)=K^{-1}f(2\pi x)$ on $[0,1]$ satisfies $\|g^{(j)}\|\le M_j$, $M_0=1$, $M_j=M_{j-1}A(j)$, $A(s)=K_1s\log(s+e)$, $K_1=K_1(n_0)$. $A$ is $C^1$, nondecreasing, $sA'(s)/A(s)\le2$, and $\sum1/A(j)=\infty$. So its Bang degree $\mathfrak n$ is bounded in terms of $n_0$ (as $\|g\|=1/K$), and Theorem B (for complex $f$ applied to $\mathrm{Re}(e^{i\alpha}g)$, with $\alpha$ chosen at a maximum point of $|g|$) gives $1/K\le(8\pi e^{6}/|E|)^{2\mathfrak n}e^{-\Lambda}/K$, that is $|E|\le8\pi e^6e^{-\Lambda/(2\mathfrak n)}$. ∎
(The recursion of 9.2 gives here a bound of the type $\exp(-c(n_0)\Lambda^{c})$: better than (1.1), weaker than Theorem B.)

## 10. P6, literature (searched 21 December 2026)

**Read at the source (TeX or full text).**
- *Borichev–Nazarov–Sodin, Lower bounds for quasianalytic functions II* (arXiv:math/0301217, source dated 19 January 2003). Theorem A: if $E_{n}(f)\le e^{-\beta n}$ on a sequence with $n_{j+1}/n_j\to\infty$, then $|\log m_f(E^*_{n_{j+1}})|/|\log m_f(E^*_{n_j})|\to\infty$. Corollary (1.4): $\log|\log m_f(E^*_{n_j})|/j\to\infty$. Sections 2, 3: spreading and comparison lemmas (sets of small measure, $\delta\ge\delta_0$). It does not treat general $\lambda$, and (1.4) is asymptotic, for one $f$. In its regime the growth in (1.4) is faster than in P5 (the levels differ slightly, $e^{-n_j}\le E^*_{n_j}\le e^{-\beta n_j}$ if $\beta\le1$; for the levels of P5 see 9.4). Section 6.1 contains the request and says that Beurling's proof gives an estimate "essentially weaker" than Theorem A and than Theorem B of part I.
- *Nazarov–Sodin–Volberg, part I* (arXiv:math/0208233). Theorem B: for $f$ with $\|f^{(j)}\|_{[0,1]}\le M_j$, $M_0=1$, $M_j=M_{j-1}A(j)$, $A$ nondecreasing and $C^1$: $\|f\|_I\le(\Gamma(2\mathfrak n_f)|I|/|E|)^{2\mathfrak n_f}\|f\|_E$, $\Gamma(n)=4e^{4+\gamma(n)}$, $\gamma(n)=\sup_{1\le s\le n}sA'(s)/A(s)$. Corollary 5.5.1 is a propagation-of-smallness form for regular quasianalytic classes with partial integrals of $1/A$. For a fixed regular class (for example $\lambda_n=n/\log n$, see 9.5) this is stronger than (1.1) as $\Lambda\to\infty$. It needs smoothness of $f$ and regularity of $A$ through $\gamma$, so it does not give (1.1) for general $\lambda$, nor with absolute constants.
- *Jaye–Mitkovski* (arXiv:1808.02149, version of October 2020). Theorem 1.3 and Proposition 1.4: $\|f\|_2\le C\|f\|_{L^2(E)}$ for relatively dense $E$ if $\int|\hat f|^2W^2\le C_W^2\|f\|_2^2$ and $\int\log W/(1+t^2)=\infty$. It assumes that $\log r\mapsto\log W(r)$ is convex, and the proof goes through Denjoy–Carleman classes and Theorem B of part I. No bound by partial sums of the series, no general $\lambda$.
- *Rainer* (arXiv:2606.08183), Theorem 1.1 and the sublevel-set estimates of its Section 7: Denjoy–Carleman classes only.
- *Lecture notes on the uncertainty principle* (arXiv:2604.24900), Theorems 5.9 and 5.11: Beurling's theorem for measures and for periodic functions with $\rho_n=\sum_{k\ge n}|\hat f(k)|$, $\sum n^{-2}\log\rho_n=-\infty$ (a one-sided condition). Qualitative; Laplace transform and harmonic measure at a density point. In my reading, making that proof explicit in the obvious way gives a relation like $S\lesssim C_f/|E|$, because the harmonic measure constant is of order $|E|$. This is far from $\log\log(1/|E|)$ and agrees with the remark in the source.

- *Koosis, The Logarithmic Integral I*, Chapter VII.B.2–3, pp. 268–280 (machine-readable copy of the text). Theorem (Beurling), p. 276: let $\varphi$ be bounded and continuous on an arc $\gamma\subset\partial\mathscr D$ and let $e^{-M(A)}$ be the infimum of $\sup_\gamma|\varphi-f|$ over $f$ analytic in $\mathscr D$, continuous on the closure, with $|f|<e^A$; if $\int_1^\infty M(A)A^{-2}dA=\infty$ and $\varphi=0$ on a subset of $\gamma$ of positive measure, then $\varphi\equiv0$. With $\mathscr D$ a strip and $f=P_n$ this contains the "if" part of P3 without any regularity. The proof is qualitative (harmonic measure at a density point, uniqueness for the Fourier transform); there is no estimate of level sets.

**Seen only in excerpts or abstracts.** Beurling's lectures (Collected Works I, Chapter III, pp. 396–403): only as quoted in the source; I had no access to the text. The table of contents lists a Section 7, "Two remarks on the Bernstein class" (p. 416); somebody with the volume should look at it before the novelty claim is printed. Borichev–Volberg (Algebra i Analiz 1:1 (1989), 146–177) and Borichev (Mat. Sb. 1988): uniqueness theorems for almost analytic functions under regularity conditions, qualitative. Bang: through part I. Pleśniak (1977 memoir; 2013 survey on identity principles for Bernstein classes): zero sets of positive capacity, qualitative. Ganzburg (Constr. Approx. 2001; J. Approx. Theory 2000): Remez-type inequalities for polynomials, no classes. Kozma–Olevskii (Annals 2006): a one-sided threshold, qualitative. arXiv:2606.04530 (2026), Theorem 1.12: quantitative uniqueness on compact manifolds, Denjoy–Carleman classes only.

**Searches.** Web and arXiv searches for quantitative or constructive forms of Beurling's theorem and for Remez inequalities in Bernstein classes. Lists of works citing part II (7 entries) and part I (40 entries) in a public citation index, scanned by title: no title points to P1 or P2.

**Verdict on P6.**
1. *Not in print:* I found no statement that contains or implies (1.1) for general $\lambda$, nor P2(a) in this uniform form, and no constructive proof of the "if" part of P3 (the proofs in print that I saw use harmonic measure). The method of P2(a) (infinite convolution) is standard; P2(b), (c) are elementary examples. P3 itself is Beurling's theorem, so only its proof can be new.
2. *Constructive proof:* yes. Sections 1–4 and 7 use only polynomial inequalities.
3. *Sharp quantitative form:* correct only in the sense of 9.1. The paper should say "sharp among bounds that depend on $S(\Lambda)$ alone", and should state openly that Theorem B of part I (regular classes) and Theorem A of the source (very lacunary classes) are stronger in their regimes. The source calls Beurling's estimate weaker than exactly these two theorems, so P1 alone does not settle what a "sharp form" could mean for a fixed class. The recursion 9.2 narrows this difference.

## 11. Special cases and numerics

*Special cases of (1.1).* (i) $\Lambda$ or $\sup\lambda$ bounded by an absolute constant: $S\le C$, no content. (ii) $\lambda_{n_0}=\infty$ ($f\in\mathcal T_{n_0}$), $\Lambda\ge n_0$: $S(\Lambda)=\log(\Lambda/n_0)+O(1)$ and (1.1) gives $C\exp(-c(\Lambda/n_0)^c)$, consistent with the exact order $\exp(-\Lambda/2n_0)$ of Remez and P2(c). (iii) $\Lambda=\infty=S(\infty)$: Beurling's theorem. (iv) $\lambda$ with long constant stretches and large jumps: only the first index of each stretch is selected, and (4.1) holds. (v) $S(\Lambda)\le c$: by P2(a) the level set can have half of the full measure, so an additive constant in (1.1) is necessary.

*Numerics* (`code_blind_A/check_blind_A.py`, one core, 14 s; evidence only). Lemma 1: the ratio of the logarithms of the two sides is at most 0.34 in 300 random trials. Lemma 4: 216 random polynomials with clustered zeros (degree $\le5$, $B\le90$, roots in 160 digits), no violation; the margins are large. P2(a): for $n_0=512$, $\lambda_n=5\sqrt{n/512}$, $\Lambda=25$, the construction has support radius $0.55<\pi/2$, $|f|\le3.5\cdot10^{-15}<e^{-25}$ on $\{\pi/2\le|x|\le\pi\}$ (rounding level), and the Fourier tails are below $e^{-\lambda_n}$ for all $n$. P2(b): $S(\infty)-\log\log(1/\delta)$ stays between 2.2 and 2.3 for $\delta=10^{-3},\dots,10^{-300}$.

**Imported results.** None in Sections 1–8 and 9.1–9.4: Bernstein's and Remez's inequalities are proved above with crude constants. Only 9.5, a comparison and not a claim of the brief, uses Theorem B of part I; its hypotheses are checked there.

**Times (Pacific, 21 December 2026).** Start 16:16, first saved version (P1–P5 complete, P6 open) 16:25, final version 16:37.
