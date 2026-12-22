Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): large spaces and the coefficient problem (`large-spaces-2`; N139, N141, N142)

Tuesday 22 December 2026. Start 00:14 PT; all proofs (Sections 1-8) complete and saved at 00:21 PT; numerics until 00:23 PT; literature search from 00:24 PT, only after that.

**What was read.** `/tmp/work/RULES_BLIND2.md` and `blind_statements_A.md` (md5 f03d43a140ecb6733f73fb3438299c02), nothing else of this folder, none of the sheets N139, N141, N142, nor `paper/large-spaces`, `targets/large-spaces`, `catalog/recheck/sweep2_E2.md`. No repository search, no git history.

**Previous knowledge.** I had not seen these statements, their proofs, or any file on these problems before. From the published literature I knew the idea of Bang's lemma as it is used for the coefficient problem (choose the signs that maximize a norm and use the norming functional), the theorem of de Leeuw, Kahane and Katznelson, and the standard fact that
$\ell^2$-weights can be absorbed by an $L^1$ function with slowly decaying Fourier coefficients. The proofs below were written before any literature search (Section 12).

## 0. Verdicts

| Claim | Verdict | What the proof gives | Section |
|---|---|---|---|
| Theorem 1 | **VALID** | even with $k\beta^2/M$ instead of $k\beta^2/(2M)$ | 2 |
| Theorem 1' | **VALID** | the claimed constant $s\beta^2/M$ | 2 |
| Corollary 1 | **VALID** | $C=C_0^4/(kc^2)$; only one-point $(b_j)$ are needed in (D) | 2 |
| Theorem 2 | **VALID** | the claimed constant $32c^{-3}$ | 3 |
| Theorem 3 | **VALID** | $C_1=250$ (finite), $2000$ (countable) | 4 |
| Theorem 4 | **VALID** | as claimed, every $C'>C$ | 6 |
| Theorem 5 | **VALID** | $C'$-large for every $C'>C$; real version too | 7 |
| Theorem 6 | **VALID** | $C'$-large for every $C'>C(c/2)$ | 7 |
| Theorem 7 | **VALID** | also for complex systems, and for other spaces | 8 |

**Route in short.** (1) Bang's argument with the norm of $Y$ itself as the functional: choose unimodular $\varepsilon_j$ that maximize $\|\sum a_j\varepsilon_jx_j\|$; convexity of power type 2 and a norming functional give the lower bound. (2) One application of (D) catches a part $\ge c^2/4$ of the weight $\sum a_j^2$; a sign $\pm$
saves half of it, the hereditary condition protects what was reached, and the rest decays geometrically. (3) Separation theorem, then a random sum with $N\sim c^{-2}s^{-1}\log\frac2s$ terms and random coefficients. (4)-(6) Convolution with $g=\sum p_iK_{M_i}$ makes bounded sequences of $X$ relatively compact. For characters $g*z^n$ is a multiple of $z^n$; for a general system
the scales $M_i$ are adapted to the system so that $\hat g$ is almost constant on the essential spectrum of each $\psi_j$; then $g*\psi_j$ is, up to a factor $\mu_j$ that absorbs an $\ell^2$ weight, a small perturbation of $\psi_j$. (7) Modulation by $\sqrt2\,\mathrm{Re}\,z^{L}$ puts bad finite systems into disjoint frequency bands, and $U(\mathbb T)$ is invariant under multiplication by characters.

No correction of a statement is necessary. No black box is used except the Hahn-Banach theorem, the separation theorem in $\mathbb R^n$, the maximum principle for continuous subharmonic functions, the Banach-Alaoglu theorem and elementary facts on Fejér kernels. The theorem of Nazarov on uniform constants is not needed.

## 1. Conventions

Index sets are finite or countable. $\|c\|$ is the $\ell^2$ norm of a scalar sequence. For a Bessel system and $f\in L^2(m)$

(1.1) $\quad\sum_j|(f,\psi_j)|^2\le\|f\|_2^2.$

(For a finite set $I$ put $c_j=\overline{(f,\psi_j)}$; then $\sum_I|(f,\psi_j)|^2=(f,\sum_Ic_j\psi_j)\le\|f\|_2(\sum_I|c_j|^2)^{1/2}$.) On $\mathbb T$ we have $\hat\psi(n)=(z^{-n},\psi)$, so (1.1) gives

(1.2) $\quad\sum_j|\hat\psi_j(n)|^2\le1$ for every $n\in\mathbb Z$.

*Scaling.* If $X$ is $C$-large and $a_j\ge0$, $\sum a_j^2\le R^2$, there is $F\in X$ with $\|F\|_X\le CR$ and $|(F,\psi_j)|\ge a_j$ for all $j$.

*In (D) always $c\le1$*: $c\le\sum b_j|(f,\psi_j)|\le(\sum|(f,\psi_j)|^2)^{1/2}\le\|f\|_2\le\|f\|_X\le1$.

## 2. Theorem 1, Theorem 1', Corollary 1

**Lemma 2.1.** *Let $Y$ be 2-uniformly PL-convex with constant $k$, let $S,h\in Y$ with $\|S-h+\zeta h\|\le\|S\|$ for all $|\zeta|=1$, and let $y^*\in Y^*$, $\|y^*\|=1$, $y^*(S)=\|S\|$. Then $\|S\|\,\mathrm{Re}\,y^*(h)\ge k\|h\|^2$.*

*Proof.* Let $z=S-h$ and $v(\zeta)=\|z+\zeta h\|^2-k\|h\|^2|\zeta|^2$, $\zeta\in\mathbb C$. This is a continuous function. The hypothesis on $Y$, applied to $z+\zeta_0h$ and $\rho h$, gives for every circle
$$\frac1{2\pi}\int_0^{2\pi}v(\zeta_0+\rho e^{it})dt\ge\|z+\zeta_0h\|^2+k\rho^2\|h\|^2-k\|h\|^2(|\zeta_0|^2+\rho^2)=v(\zeta_0).$$
So $v$ is subharmonic. On $|\zeta|=1$ we have $v\le\|S\|^2-k\|h\|^2$, and by the maximum principle the same holds for $|\zeta|\le1$, i.e. $\|z+\zeta h\|^2\le\|S\|^2-k\|h\|^2(1-|\zeta|^2)$. Take $\zeta=1-\lambda$, $0<\lambda<1$. Then $z+\zeta h=S-\lambda h$, and for small $\lambda$
$$(\|S\|-\lambda\,\mathrm{Re}\,y^*(h))^2\le\|S-\lambda h\|^2\le\|S\|^2-k\|h\|^2(2\lambda-\lambda^2).$$
(If $S=0$, the inequality before gives $k\|h\|^2\le0$ at $\zeta=0$, so $h=0$.) Subtract $\|S\|^2$, divide by $2\lambda$ and let $\lambda\to0$. $\square$

**Lemma 2.2.** *Let $Y$ be a real Banach space as in Theorem 1', let $S,h\in Y$ with $\|S-2h\|\le\|S\|$, and let $y^*\in Y^*$, $\|y^*\|=1$, $y^*(S)=\|S\|$. Then $\|S\|\,y^*(h)\ge s\|h\|^2$.*

*Proof.* Let $g(\lambda)=\|S-2\lambda h\|^2$ and $q(\lambda)=4s\|h\|^2\lambda^2$, $\lambda\in\mathbb R$. The hypothesis for $x=S-2\lambda h$, $y=S-2\mu h$ reads $g(\frac{\lambda+\mu}2)+s(\lambda-\mu)^2\|h\|^2\le\frac12(g(\lambda)+g(\mu))$, and $\frac12(q(\lambda)+q(\mu))-q(\frac{\lambda+\mu}2)=s(\lambda-\mu)^2\|h\|^2$.
So $g-q$ is midpoint convex and continuous, hence convex. As $g(0)=\|S\|^2\ge g(1)$, for $0\le\lambda\le1$
$$g(\lambda)\le q(\lambda)+(1-\lambda)g(0)+\lambda(g(1)-q(1))\le\|S\|^2-4s\|h\|^2\lambda(1-\lambda).$$
For small $\lambda>0$ the left side is at least $(\|S\|-2\lambda y^*(h))^2$. (If $S=0$, then $\lambda=\frac12$ gives $h=0$.) Subtract $\|S\|^2$, divide by $4\lambda$ and let $\lambda\to0$. $\square$

**Proof of Theorem 1 with the constant $k\beta^2/M$.** *Finite families.* Let $j=1,\dots,n$. We may drop the indices with $a_j=0$. For $\varepsilon\in\mathbb T^n$ let $S(\varepsilon)=\sum_ja_j\varepsilon_jx_j$. The continuous function $\|S(\varepsilon)\|$ attains its maximum on $\mathbb T^n$, say at $\varepsilon$; put $S=S(\varepsilon)$. Then $\|S\|\le M(\sum a_j^2)^{1/2}\le M$.
Let $y^*$ be a norming functional of $S$ (Hahn-Banach). For fixed $j$ let $h=a_j\varepsilon_jx_j$. For $|\zeta|=1$ the vector $S-h+\zeta h$ is $S(\varepsilon')$, where $\varepsilon'$ arises from $\varepsilon$ by $\varepsilon_j\mapsto\zeta\varepsilon_j$. So the hypothesis of Lemma 2.1 holds, and
$$\|S\|\,a_j|y^*(x_j)|\ge\|S\|\,\mathrm{Re}\,y^*(h)\ge ka_j^2\|x_j\|^2\ge ka_j^2\beta^2 .$$
Since $\|S\|\le M$ (and $\|S\|>0$ by this inequality), $|y^*(x_j)|\ge(k\beta^2/M)a_j$.

*Countable families.* In the closed unit ball $\mathcal B$ of $Y^*$, which is weak* compact, let $\mathcal K_j=\{y^*\in\mathcal B:|y^*(x_j)|\ge(k\beta^2/M)a_j\}$. These sets are weak* closed, and by the finite case any finitely many of them have a common point. So all of them have a common point. $\square$

(The direct use of the definition, without the maximum principle, gives $2\|S\|\mathrm{Re}\,y^*(h)\ge k\|h\|^2$, i.e. exactly the constant $k\beta^2/(2M)$ of the claim: $\|S\|^2\ge\frac1{2\pi}\int\|z+e^{it}h\|^2dt\ge\|z\|^2+k\|h\|^2\ge|\,\|S\|-y^*(h)|^2+k\|h\|^2$.)

**Proof of Theorem 1'.** The same with $\varepsilon\in\{-1,1\}^n$ and Lemma 2.2: changing the sign $\varepsilon_j$ replaces $S$ by $S-2h$, $h=a_j\varepsilon_jx_j$, so $\|S-2h\|\le\|S\|$ and $\|S\|\,a_j|y^*(x_j)|\ge s a_j^2\beta^2$. Countable families as before. $\square$

**Proof of Corollary 1.** For finitely supported $(c_j)$, with $f=J^{-1}y^*$,
$$\Bigl\|\sum c_jx_j\Bigr\|=\sup_{\|y^*\|\le1}\Bigl|\sum c_j(f,\psi_j)\Bigr|=\sup_{\|y^*\|\le1}\Bigl|\bigl(f,\sum c_j\psi_j\bigr)\Bigr|\le C_0\|c\|,$$
because $\|f\|_2\le\|f\|_X\le C_0$. So $M=C_0$. By (D) with $b=e_j$ there is $f\in X$, $\|f\|_X\le1$, $|(Jf)(x_j)|=|(f,\psi_j)|\ge c$; as $\|Jf\|\le C_0$, $\|x_j\|\ge c/C_0=:\beta$. Theorem 1 gives $y^*$, $\|y^*\|\le1$, with $|y^*(x_j)|\ge\frac{kc^2}{C_0^3}a_j$. Let $F=\frac{C_0^3}{kc^2}J^{-1}y^*$.
Then $|(F,\psi_j)|\ge a_j$ and $\|F\|_X\le C_0^4/(kc^2)$. $\square$

## 3. Theorem 2 (hereditary (D))

**Lemma 3.1 (one step).** *Let $J$ be a set of indices, $a_j>0$ for $j\in J$, $A^2=\sum_Ja_j^2\in(0,\infty)$. Under the hypothesis of Theorem 2 there are $f\in X_J$ with $\|f\|_X\le2A/c$ and a set $G\subset J$ with $\sum_Ga_j^2\ge\frac{c^2}4A^2$ and $|(f,\psi_j)|\ge a_j$ for $j\in G$.*

*Proof.* Take $f_0\in X_J$, $\|f_0\|_X\le1$, for $b_j=a_j/A$, and let $u_j=|(f_0,\psi_j)|$; so $\sum_Ja_ju_j\ge cA$ and $\sum u_j^2\le1$. Let $G=\{j\in J:u_j\ge\frac c{2A}a_j\}$. Then $\sum_{J\setminus G}a_ju_j\le\frac c{2A}A^2=\frac{cA}2$, so
$\frac{cA}2\le\sum_Ga_ju_j\le(\sum_Ga_j^2)^{1/2}$. Put $f=\frac{2A}cf_0$. $\square$

**Proof of Theorem 2.** Let $a_j\ge0$, $\sum a_j^2\le1$. Let $S_0=\{j:a_j>0\}$, $F_0=0$. Suppose that $F_{i-1}\in X$ and $S_{i-1}$ are constructed, and let $A_{i-1}^2=\sum_{S_{i-1}}a_j^2$. If $S_{i-1}=\emptyset$ we stop. Otherwise let $f_i\in X_{S_{i-1}}$ and $G_i\subset S_{i-1}$ be given by Lemma 3.1. For $j\in G_i$ and $u=(F_{i-1},\psi_j)$, $v=(f_i,\psi_j)$ we have
$\max(|u+v|,|u-v|)^2\ge|u|^2+|v|^2\ge a_j^2$. So for one of the two signs $\sigma_i=\pm1$ the set
$G_i'=\{j\in G_i:|(F_{i-1}+\sigma_if_i,\psi_j)|\ge a_j\}$ satisfies $\sum_{G_i'}a_j^2\ge\frac12\sum_{G_i}a_j^2\ge\frac{c^2}8A_{i-1}^2$. Let $F_i=F_{i-1}+\sigma_if_i$ and $S_i=S_{i-1}\setminus G_i'$. Then $A_i^2\le(1-\frac{c^2}8)A_{i-1}^2$, so $A_i\le(1-\frac{c^2}8)^{i/2}$, and
$$\sum_i\|f_i\|_X\le\frac2c\sum_{i\ge0}\Bigl(1-\frac{c^2}8\Bigr)^{i/2}=\frac2c\cdot\frac1{1-(1-c^2/8)^{1/2}}\le\frac2c\cdot\frac{16}{c^2}=\frac{32}{c^3},$$
because $1-(1-x)^{1/2}\ge x/2$. Hence $F=\lim F_i$ exists in $X$ and $\|F\|_X\le32c^{-3}$. Let $a_j>0$. Since $A_i\to0$, there is an $i$ with $j\in G_i'$. For $l>i$ the function $f_l$ belongs to $X_{S_{l-1}}$ and $j\notin S_{l-1}$, so $(f_l,\psi_j)=0$. Therefore $(F,\psi_j)=(F_i,\psi_j)$ has modulus at least $a_j$. $\square$

*Remark.* If the hypothesis is given only for finitely supported $(b_j)$, the proof works with $b$ replaced by a finite part of $a/A$ that carries almost the whole norm; the constant becomes any number larger than $32c^{-3}$.

## 4. Theorem 3 (almost largeness)

**Step 1 (convexity).** Let the index set $I$ be finite, $a_j>0$, $\sum_Ia_j^2=1$, and $0<c'<c$. *There are $f_1,\dots,f_r\in X$ with $\|f_i\|_X\le1$ and probabilities $p_1,\dots,p_r$ with $\sum_ip_i|(f_i,\psi_j)|\ge c'a_j$ for all $j\in I$.*

Let $\mathcal V\subset\mathbb R^I$ be the convex hull of the vectors $(|(f,\psi_j)|/a_j)_{j\in I}$, $\|f\|_X\le1$, and $\mathcal Q=\{v:v_j\ge c'\ \forall j\}$. If the claim is false, these convex sets are disjoint, and there is $t\in\mathbb R^I\setminus\{0\}$ with $\sup_{\mathcal V}t\cdot v\le\inf_{\mathcal Q}t\cdot v$. The infimum is finite only if all $t_j\ge0$; we normalize $\sum t_j=1$; then it equals $c'$. Let $b_j=t_j/a_j$. Then
$1=\sum a_jb_j\le\|b\|$. By (D) there is $f$ with $\|f\|_X\le1$ and $\sum_jt_j|(f,\psi_j)|/a_j=\sum b_j|(f,\psi_j)|\ge c\|b\|\ge c>c'$, a contradiction.

**Step 2 (random functions).** Let $\xi$ be a random element of $X$ with $P(\xi=f_i)=p_i$. So $\|\xi\|_X\le1$, $E|(\xi,\psi_j)|\ge c'a_j$, and $m_j:=E|(\xi,\psi_j)|^2$ satisfies $\sum_jm_j\le E\|\xi\|_2^2\le1$. Let $S_1=\{j:m_j>\frac3sa_j^2\}$; then $\sum_{S_1}a_j^2\le\frac s3\sum m_j\le\frac s3$. For $j\notin S_1$ the Paley-Zygmund inequality gives
$$P\bigl(|(\xi,\psi_j)|\ge\tfrac12c'a_j\bigr)\ge\frac14\cdot\frac{(E|(\xi,\psi_j)|)^2}{m_j}\ge\frac{c'^2s}{12}.$$
(For $V\ge0$: $EV\le\frac12EV+E(V1_{V\ge EV/2})\le\frac12EV+(EV^2)^{1/2}P(V\ge\frac12EV)^{1/2}$.) Let $N=\lceil\frac{12}{c'^2s}\log\frac3s\rceil$, let $\xi_1,\dots,\xi_N$ be independent copies of $\xi$, and let $\theta_1,\dots,\theta_N$ be independent, uniformly distributed on $[-1,1]$, independent of the $\xi_i$. Put $H=\sum_{i\le N}\theta_i\xi_i$.

Fix $j\notin S_1$. The probability that $|(\xi_i,\psi_j)|<\frac12c'a_j$ for all $i$ is at most $(1-\frac{c'^2s}{12})^N\le e^{-Nc'^2s/12}\le\frac s3$. If $|(\xi_i,\psi_j)|\ge\frac12c'a_j$ for some $i$, we fix all variables except $\theta_i$ for one such $i$. For complex $\alpha\ne0$ and $\gamma$ the set $\{\theta\in\mathbb R:|\theta\alpha+\gamma|<\rho\}$ is an interval of length at most
$2\rho/|\alpha|$; so the conditional probability of $|(H,\psi_j)|<\rho$ is at most $\rho/|\alpha|\le\frac{2\rho}{c'a_j}$, which is $\frac s3$ for $\rho=\rho_j:=\frac{sc'a_j}6$. Hence
$$E\sum_{j\notin S_1}a_j^2\,1\{|(H,\psi_j)|<\rho_j\}\le\frac{2s}3 .$$
Choose a realization for which the sum is at most $\frac{2s}3$, let $S_2$ be the set of the indices in this sum, and $F=\frac6{sc'}H$, $S=S_1\cup S_2$. Then $\sum_Sa_j^2\le s$, $|(F,\psi_j)|\ge a_j$ for $j\notin S$, and
$$\|F\|_X\le\frac{6N}{sc'}\le\frac{78}{c'^3s^2}\log\frac3s ,$$
since $N\le\frac{13}{c'^2s}\log\frac3s$ (note $\frac1{c'^2s}\log\frac3s\ge1$). With $c'=2^{-1/3}c$ and $\log\frac3s\le\frac{\log3}{\log2}\log\frac2s\le1.6\log\frac2s$ we get $\|F\|_X\le250\,c^{-3}s^{-2}\log\frac2s$. $\square$

**Countable systems.** Let $I_0$ be a finite set with $\sum_{j\notin I_0}a_j^2\le\frac s2$ and $A_0^2=\sum_{I_0}a_j^2\in[\frac12,1]$. We apply the finite case to $(\psi_j)_{j\in I_0}$, $a_j/A_0$ and $\frac s2$. This gives $F$ and $S'\subset I_0$ with $\sum_{S'}a_j^2\le\frac s2$ and $|(F,\psi_j)|\ge a_j/A_0\ge a_j$ for $j\in I_0\setminus S'$. The set
$S=S'\cup(\mathbb N\setminus I_0)$ has $\sum_Sa_j^2\le s$, and $\|F\|_X\le250c^{-3}\frac4{s^2}\log\frac4s\le2000\,c^{-3}s^{-2}\log\frac2s$. $\square$

## 5. Homogeneous Banach spaces

$K_M$, $M\ge1$ an integer, is the Fejér kernel: $K_M\ge0$, $\int K_Mdm=1$, $K_M$ is even and real, $\hat K_M(n)=(1-|n|/M)_+$. We write $\check g(z)=g(z^{-1})$; $g$ is even if $\check g=g$.

**Lemma 5.1.** *Let $X$ be a homogeneous Banach space on $\mathbb T$ and $g\in L^1(\mathbb T)$.*
(a) *For $f\in X$ we have $g*f\in X$, $\|g*f\|_X\le\|g\|_1\|f\|_X$ and $(g*f)^\wedge(n)=\hat g(n)\hat f(n)$. In particular $\hat f(n)z^n\in X$.*
(b) *If $F_R\in X$, $\|F_R\|_X\le B$ for $R=1,2,\dots$, then a subsequence of $(g*F_R)$ converges in the norm of $X$. Its limit $G$ satisfies $\|G\|_X\le B\|g\|_1$ and $(G,\psi)=\lim(g*F_R,\psi)$ for all $\psi\in L^2$.*
(c) *If $g$ is even, $(g*f,\psi)=(f,g*\psi)$ for all $f,\psi\in L^2$.*

*Proof.* (a) The map $\zeta\mapsto f(\zeta^{-1}\cdot)$ from $\mathbb T$ to $X$ is continuous and its values have norm $\|f\|_X$. So $\int g(\zeta)f(\zeta^{-1}\cdot)dm(\zeta)$ exists as a Bochner integral in $X$, with norm at most $\|g\|_1\|f\|_X$. As $X\to L^2$ is continuous, it is equal to the convolution in $L^2$. For $g=z^n$ we get $\hat f(n)z^n$.
(b) We have $|\hat F_R(n)|\le\|F_R\|_2\le B$. Pass to a subsequence such that $\hat F_R(n)$ converges for every $n$. Let $\eta>0$ and let $p$ be a trigonometric polynomial with $\|g-p\|_1\le\eta$. Then $\|g*(F_R-F_{R'})\|_X\le2B\eta+\sum_n|\hat p(n)|\,|\hat F_R(n)-\hat F_{R'}(n)|\,\|z^n\|_X$, where the sum is finite and runs only over those $n$ for which $z^n\in X$
(by (a), $\hat f(n)=0$ for all $f\in X$ if $z^n\notin X$). So $(g*F_R)$ is a Cauchy sequence in $X$. The rest is clear, since $\|\cdot\|_2\le\|\cdot\|_X$.
(c) Fubini's theorem: $(g*f,\psi)=\iint g(\zeta)f(\zeta^{-1}z)\psi(z)=\int f(w)\int g(\zeta)\psi(\zeta w)=(f,\check g*\psi)$. $\square$

*$U(\mathbb T)$ is homogeneous:* $\|f\|_2\le\|f\|_\infty\le\|f\|_U$ (let $n\to-\infty$, $m\to\infty$); rotations are isometries; the partial sums of $f$ converge to $f$ in $\|\cdot\|_U$ (Cauchy criterion for the uniform convergence), so trigonometric polynomials are dense and $z\mapsto f(z\cdot)$ is continuous.

## 6. Theorem 4 (characters)

Let $a_n\ge0$ ($n\in L$), $\sum a_n^2\le1$, $C'>C$. Choose $\varepsilon\in(0,1)$ with $(1+\varepsilon)^{1/2}/(1-\varepsilon)\le C'/C$. Choose integers $1\le N_1<N_2<\dots$ with $\sum_{n\in L,|n|>N_i}a_n^2\le\varepsilon8^{-i}$ and integers $M_i\ge N_i/\varepsilon$, and let
$$g=\sum_{i\ge1}2^{-i}K_{M_i}\in L^1(\mathbb T),\qquad\|g\|_1=1,\qquad\lambda_n=\hat g(n).$$
If $|n|\le N_1$, then $\hat K_{M_i}(n)\ge1-\varepsilon$ for all $i$, and $\lambda_n\ge1-\varepsilon$. If $N_i<|n|\le N_{i+1}$, then $\hat K_{M_l}(n)\ge1-\varepsilon$ for $l\ge i+1$, and $\lambda_n\ge(1-\varepsilon)2^{-i}$. So
$$\sum_{n\in L}\frac{a_n^2}{\lambda_n^2}\le\frac1{(1-\varepsilon)^2}\Bigl(\sum_{|n|\le N_1}a_n^2+\sum_{i\ge1}4^i\sum_{|n|>N_i}a_n^2\Bigr)\le\frac{1+\varepsilon}{(1-\varepsilon)^2}\le\Bigl(\frac{C'}C\Bigr)^2 .$$
For $R=1,2,\dots$ the space $X$ is $C$-large for $(z^{-n})_{n\in L,|n|\le R}$. So there is $F_R\in X$, $\|F_R\|_X\le C'$, with $|\hat F_R(n)|\ge a_n/\lambda_n$ for $n\in L$, $|n|\le R$. By Lemma 5.1(b) a subsequence of $g*F_R$ converges in $X$ to some $G$ with $\|G\|_X\le C'$, and $|\hat G(n)|=\lim\lambda_n|\hat F_R(n)|\ge a_n$ for all $n\in L$. $\square$

## 7. Theorems 5 and 6

**Lemma 7.1 (regularization).** *Let $(\psi_j)_{j\ge1}$ be a Bessel system in $L^2(\mathbb T)$, $a_j\ge0$, $\sum a_j^2\le1$, $0<\delta\le\frac14$, $\varepsilon>0$. There are an even real function $g\in L^1(\mathbb T)$, $\|g\|_1=1$, and numbers $\mu_j\in(0,1]$ such that $\varphi_j=\mu_j^{-1}g*\psi_j$ satisfies*
(i) $\sum_ja_j^2\mu_j^{-2}\le1+\varepsilon$;
(ii) $\|\sum_jc_j(\varphi_j-\psi_j)\|_2\le4\delta\|c\|$ *for all finitely supported $(c_j)$. If $\psi_j$ is real, so is $\varphi_j$.*

*Proof.* **Blocks.** Let $\varepsilon_0=0$, $\varepsilon_k=\delta^28^{-k}$ for $k\ge1$. Let $N_{-1}=-1$, $N_0=1$, $j_0=0$. Given $N_k$ and $j_k$, let $M_k=\lceil N_k/\delta\rceil$; choose $j_{k+1}>j_k$ and then $N_{k+1}\ge M_k$ such that

(7.1) $\quad\sum_{j>j_{k+1}}\sum_{|n|\le N_k}|\hat\psi_j(n)|^2\le\varepsilon_{k+1},\qquad\sum_{j\le j_{k+1}}\sum_{|n|>N_{k+1}}|\hat\psi_j(n)|^2\le\varepsilon_{k+1}.$

This is possible by (1.2) and because $\psi_j\in L^2$. Let $B_k=\{j:j_k<j\le j_{k+1}\}$, $k\ge0$; these blocks form a partition of the index set. Let the $k$-th shell be $\Sigma_k=\{n:N_{k-1}<|n|\le N_k\}$, $k\ge0$, and let $Q_k$ be the orthogonal projection of $L^2$ to the functions with frequencies in $\Sigma_k\cup\Sigma_{k+1}$. By (7.1), with $k-1$ and $k$ in place of $k$,

(7.2) $\quad\sum_{j\in B_k}\|(1-Q_k)\psi_j\|_2^2\le\varepsilon_k+\varepsilon_{k+1}\qquad(k\ge0).$

**The function $g$.** Let $A_k^2=\sum_{j\in B_k}a_j^2$, so $\sum A_k^2\le1$. Choose $0=k_0<k_1<\dots$ with $\sum_{k\ge k_i}A_k^2\le\varepsilon(1-\delta)^{2i}2^{-i}$ for $i\ge1$, and let $\Lambda_k=(1-\delta)^i$ for $k_i\le k<k_{i+1}$. Then

(7.3) $\quad\Lambda_0=1,\quad(1-\delta)\Lambda_k\le\Lambda_{k+1}\le\Lambda_k,\quad\Lambda_k\to0,\quad\sum_kA_k^2\Lambda_k^{-2}\le1+\varepsilon.$

Let $p_k=\Lambda_k-\Lambda_{k+1}\ge0$, so $\sum_{i\ge k}p_i=\Lambda_k$, and $g=\sum_{i\ge0}p_iK_{M_i}$, $\lambda_n=\hat g(n)\in[0,1]$. This is an even real function with $\|g\|_1=1$. Put $\mu_j=\Lambda_k$ for $j\in B_k$. Then (i) is (7.3).

Let $n\in\Sigma_k$. If $i\ge k$, then $|n|\le N_k\le N_i\le\delta M_i$, so $1-\delta\le\hat K_{M_i}(n)\le1$. If $i\le k-2$, then $M_i\le N_{i+1}\le N_{k-1}<|n|$, so $\hat K_{M_i}(n)=0$. Hence, with $\Lambda_{-1}:=\Lambda_0$ and $p_{-1}:=0$,
$$(1-\delta)\Lambda_k\le\lambda_n\le p_{k-1}+\Lambda_k=\Lambda_{k-1}\qquad(n\in\Sigma_k).$$
So for $n\in\Sigma_k\cup\Sigma_{k+1}$ we have $(1-\delta)^2\Lambda_k\le(1-\delta)\Lambda_{k+1}\le\lambda_n\le\Lambda_{k-1}\le(1-\delta)^{-1}\Lambda_k$ and

(7.4) $\quad|\lambda_n/\Lambda_k-1|\le2\delta\qquad(n\in\Sigma_k\cup\Sigma_{k+1}).$

For all other $n$ we use $|\lambda_n/\Lambda_k-1|\le\Lambda_k^{-1}$, which holds because $0\le\lambda_n\le1$ and $\Lambda_k\le1$.

**Proof of (ii).** Let $T_k$ be the Fourier multiplier with the symbol $\lambda_n/\Lambda_k-1$; so $\varphi_j-\psi_j=T_k\psi_j$ for $j\in B_k$. Let $u_k=\sum_{j\in B_k}c_j\psi_j$, so $\|u_k\|_2^2\le\sum_{B_k}|c_j|^2$. Then
$$\sum_jc_j(\varphi_j-\psi_j)=\sum_kT_kQ_ku_k+\sum_k\sum_{j\in B_k}c_jT_k(1-Q_k)\psi_j .$$
Each frequency $n$ belongs to $\Sigma_k\cup\Sigma_{k+1}$ for at most two values of $k$. So by (7.4) the square of the norm of the first sum is at most $2\sum_k\|T_kQ_ku_k\|_2^2\le8\delta^2\sum_k\|u_k\|_2^2\le8\delta^2\|c\|^2$. By the Cauchy-Schwarz inequality, (7.2) and $\Lambda_k^{-2}\le(1-\delta)^{-2k}\le2^k$, the norm of the second sum is at most
$$\|c\|\Bigl(\sum_k\Lambda_k^{-2}(\varepsilon_k+\varepsilon_{k+1})\Bigr)^{1/2}\le\|c\|\,\delta\Bigl(\sum_{k\ge1}4^{-k}+\frac18\sum_{k\ge0}4^{-k}\Bigr)^{1/2}=\frac{\delta}{\sqrt2}\|c\| .$$
Altogether the norm is at most $(2\sqrt2+\frac1{\sqrt2})\delta\|c\|<4\delta\|c\|$. $\square$

**Lemma 7.2.** *In the situation of Lemma 7.1 let $\chi_j=\varphi_j/(1+4\delta)$. Then $(\chi_j)$ is a Bessel system. Let $X$ be a homogeneous Banach space on $\mathbb T$ and suppose that there is a constant $C_*$ such that $X$ is $C_*$-large for $(\chi_j)_{j\le R}$, $R=1,2,\dots$. Then there is $G\in X$ with $\|G\|_X\le C_*(1+\varepsilon)^{1/2}$ and $|(G,\psi_j)|\ge a_j$ for all $j$.*

*Proof.* The first statement follows from (ii). By (i) and the scaling in Section 1 there is $F_R\in X$ with $\|F_R\|_X\le C_*(1+\varepsilon)^{1/2}$ and $|(F_R,\chi_j)|\ge a_j/((1+4\delta)\mu_j)$ for $j\le R$. By Lemma 5.1(c)
$$|(g*F_R,\psi_j)|=|(F_R,g*\psi_j)|=\mu_j(1+4\delta)|(F_R,\chi_j)|\ge a_j\qquad(j\le R).$$
Lemma 5.1(b) gives $G$. $\square$

**Proof of Theorem 5.** For a finite system the conclusion is contained in the hypothesis. Let $(\psi_j)_{j\ge1}$ be a countable Bessel system with $\int|\psi_j|\ge\beta$, $a_j\ge0$, $\sum a_j^2\le1$, and $\varepsilon>0$. Use Lemma 7.1 with $\delta=\beta/16$. By (ii) with one coefficient, $\int|\varphi_j|\ge\int|\psi_j|-\|\varphi_j-\psi_j\|_2\ge\beta-\frac\beta4$, so
$\int|\chi_j|\ge\frac{3\beta/4}{5/4}>\frac\beta2$. By hypothesis $X$ is $C$-large for every finite part of $(\chi_j)$. By Lemma 7.2 there is $G\in X$ with $\|G\|_X\le C(1+\varepsilon)^{1/2}$, $|(G,\psi_j)|\ge a_j$ for all $j$. Since $\varepsilon$ does not depend on $(a_j)$, $X$ is $C'$-large for $(\psi_j)$, for every $C'>C$.
If the $\psi_j$ are real, the $\chi_j$ are real, and the hypothesis is needed only for real systems. For $U(\mathbb T)$ apply this with $\beta=\inf_j\int|\psi_j|dm\in(0,1]$ and the constant $C(\beta/2)$. $\square$

**Proof of Theorem 6.** Let $X$ satisfy (D) with constant $c$ for $(\psi_j)_{j\ge1}$ and take $\delta=c/16\le\frac1{16}$. Let $(b_j)$ be finitely supported, $b_j\ge0$, $\|b\|=1$, and let $f$ be as in (D). With suitable $|\sigma_j|=1$
$$\sum b_j|(f,\varphi_j)|\ge\sum b_j|(f,\psi_j)|-\sum b_j\sigma_j(f,\varphi_j-\psi_j)\ge c-\|f\|_2\Bigl\|\sum b_j\sigma_j(\varphi_j-\psi_j)\Bigr\|_2\ge c-\frac c4 .$$
So $X$ satisfies (D) with constant $\frac{3c/4}{1+c/4}\ge\frac{3c}5>\frac c2$ for $(\chi_j)$ and for its finite parts. By hypothesis $X$ is $C(c/2)$-large for these, and Lemma 7.2 completes the proof as before. For a finite system the conclusion is the hypothesis. $\square$

## 8. Theorem 7

Suppose that for some $\beta\in(0,1]$ there is no $C(\beta)$. Then for every $k\ge1$ there are a finite Bessel system of real functions $\psi_{k,j}$, $j\le n_k$, with $\int|\psi_{k,j}|\ge\beta$, and numbers $a_{k,j}\ge0$, $\sum_ja_{k,j}^2\le1$, such that

(8.1) no $F\in U(\mathbb T)$ satisfies $\|F\|_U\le k$ and $|(F,\psi_{k,j})|\ge a_{k,j}$ for all $j\le n_k$.

**One system for all $k$.** Let $\eta_k=\frac\beta{8k\sqrt{n_k}}$, and let $q_{k,j}$ be real trigonometric polynomials with $\|q_{k,j}-\psi_{k,j}\|_2\le\eta_k$. For fixed $k$, $\|\sum_jc_jq_{k,j}\|_2\le(1+\sqrt{n_k}\eta_k)\|c\|\le\frac98\|c\|$. So $\tilde q_{k,j}=\frac89q_{k,j}$, $j\le n_k$, is a Bessel system, and
$\int|\tilde q_{k,j}|\ge\frac89(\beta-\eta_k)\ge\frac89\cdot\frac78\beta=\frac79\beta$. Let $d_k$ be a bound for the degrees of $q_{k,j}$, $j\le n_k$. Let
$$\varphi_{k,j}(z)=\sqrt2\,\mathrm{Re}(z^{L_k})\,\tilde q_{k,j}(z)$$
with integers $L_k$ such that $L_k>d_k$, $L_{k+1}-d_{k+1}>L_k+d_k$, and $\int|\varphi_{k,j}|dm\ge\frac45\int|\tilde q_{k,j}|dm$ for $j\le n_k$. The last condition holds for all large $L_k$, because $\int\sqrt2|\mathrm{Re}(z^L)|\,|\tilde q|dm\to\frac{2\sqrt2}\pi\int|\tilde q|dm$ as $L\to\infty$ (Fejér's lemma) and $\frac{2\sqrt2}\pi>\frac45$.

*The functions $\varphi_{k,j}$ ($k\ge1$, $j\le n_k$) form a Bessel system.* For $u=\sum_jc_j\tilde q_{k,j}$ we have $\int2(\mathrm{Re}\,z^{L_k})^2|u|^2=\int|u|^2+\int\mathrm{Re}(z^{2L_k})|u|^2=\|u\|_2^2$, as $|u|^2$ has degree at most $2d_k<2L_k$. For different $k$ the spectra of the $\varphi_{k,j}$, which lie in $\{L_k-d_k\le|n|\le L_k+d_k\}$, are disjoint. So
$\|\sum_{k,j}c_{k,j}\varphi_{k,j}\|_2^2=\sum_k\|\sum_jc_{k,j}\tilde q_{k,j}\|_2^2\le\|c\|^2$. Moreover $\int|\varphi_{k,j}|\ge\frac45\cdot\frac79\beta>\frac\beta2$, and the functions are real.

**Contradiction.** By hypothesis $U(\mathbb T)$ is $C_*$-large for this countable system, for some $C_*<\infty$. Take $k\ge3C_*$. Let $a_j'=\frac12(a_{k,j}+n_k^{-1/2})$, $j\le n_k$; then $\sum_ja_j'^2\le\frac12\sum_j(a_{k,j}^2+\frac1{n_k})\le1$. There is $F\in U(\mathbb T)$ with $\|F\|_U\le C_*$ and $|(F,\varphi_{k,j})|\ge a_j'$ for $j\le n_k$. Let
$$G=\sqrt2\,\mathrm{Re}(z^{L_k})F=\tfrac1{\sqrt2}(z^{L_k}F+z^{-L_k}F).$$
Multiplication by $z^L$ is an isometry of $U(\mathbb T)$, because $\sum_{l=n}^m(z^LF)^\wedge(l)z^l=z^L\sum_{l=n-L}^{m-L}\hat F(l)z^l$. So $G\in U(\mathbb T)$ and $\|G\|_U\le\sqrt2C_*$. Moreover $(G,\tilde q_{k,j})=(F,\varphi_{k,j})$, so $|(G,q_{k,j})|\ge a_j'$, and
$$|(G,\psi_{k,j})|\ge a_j'-\|G\|_2\eta_k\ge\tfrac12a_{k,j}+\tfrac1{2\sqrt{n_k}}-\frac{\sqrt2C_*}{8k\sqrt{n_k}}\ge\tfrac12a_{k,j}.$$
So $|(2G,\psi_{k,j})|\ge a_{k,j}$ for all $j\le n_k$ and $\|2G\|_U\le2\sqrt2C_*\le k$. This contradicts (8.1). $\square$

The last sentence of the claim (equivalence for N139) follows from Theorem 5 in the real version (finite $\Rightarrow$ countable) and Theorem 7 (countable $\Rightarrow$ finite).

## 9. Special and degenerate cases

1. *Ranges of the constants.* $k\le1$ (take $z=0$), $s\le1$ (take $y=-x$), $c\le1$, $\beta\le M$. If all $a_j=0$, everything is trivial ($y^*=0$, $F=0$).
2. *Theorem 1 is sharp in form.* For $Y=\ell^2$, $x_j=e_j$ we have $k=\beta=M=1$ and $y^*=\sum a_je_j$; no constant larger than $1$ is possible, and $k\beta^2/M=1$. The same example shows that $s\beta^2/M$ in Theorem 1' cannot be improved in general.
3. *$Y=L^1(m)$, complex.* Here $k=\frac12$. For $r\ge0$ let $I(r)=\frac1{2\pi}\int|1+re^{it}|dt$. For $r\le1$, $I(r)=\sum_n\binom{1/2}n^2r^{2n}\ge1+\frac{r^2}4$, so $I(r)^2\ge1+\frac{r^2}2$; for $r>1$, $I(r)=rI(1/r)$ gives $I(r)^2\ge r^2+\frac12\ge1+\frac{r^2}2$. Hence
$(\frac1{2\pi}\int\|z+e^{it}h\|_1^2dt)^{1/2}\ge\int\frac1{2\pi}\int|z+e^{it}h|\,dt\,dm\ge\int(|z|^2+\frac12|h|^2)^{1/2}dm\ge(\|z\|_1^2+\frac12\|h\|_1^2)^{1/2}$ (Minkowski). With $x_j=\psi_j$, $M=1$, $\beta=\inf\int|\psi_j|$ Theorem 1 says: $L^\infty(m)$ is $2\beta^{-2}$-large for every Bessel system with $\int|\psi_j|\ge\beta$. This agrees with the known theorem
of Nazarov (bound $\le5\beta^{-2}$ for real systems) and with his example, which shows that the order $\beta^{-2}$ is right.
4. *$X=C(\mathbb T)$.* For finite systems, $F\in L^\infty$ from item 3 can be replaced by $K_M*F$ with large $M$. So $C(\mathbb T)$ is $C$-large for all finite Bessel systems with $\int|\psi_j|\ge\frac\beta2$, for every $C>8\beta^{-2}$. So the hypothesis of Theorem 5 is not empty, and its conclusion for $C(\mathbb T)$ is a known theorem of Nazarov. Since (D) with constant $c$ implies $\int|\psi_j|\ge c$
(one-point $b$), the hypothesis of Theorem 6 holds for $C(\mathbb T)$, too.
5. *Theorem 2 is not empty and its hypothesis is not necessary.* Let $X$ be homogeneous and $L$ a Sidon set. For $J\subset L$ there is a measure $\nu_J$ with $\hat\nu_J=1$ on $J$, $\hat\nu_J=0$ on $L\setminus J$, $\|\nu_J\|\le\sigma(L)$. Then $\nu_J*f\in X_J$, so (D) with constant $c$ for $(z^{-n})_{n\in L}$ implies the hereditary condition with $c/\sigma(L)$. On the other hand, for $X=C(\mathbb T)$ and
$L=\mathbb Z$ the hereditary condition fails (take $J$ an infinite Sidon set: $\sum_J|\hat f(n)|\le\sigma\|f\|_\infty$ for $f\in X_J$, so $\sum b_n|\hat f(n)|\le\sigma\max b_n$), although $C(\mathbb T)$ is large for all characters (de Leeuw, Kahane, Katznelson).
6. *The lower bound on $\int|\psi_j|$ is necessary for $L^\infty$, $C(\mathbb T)$, $U(\mathbb T)$:* for $\psi_j=|I_j|^{-1/2}1_{I_j}$ with disjoint intervals, $|(F,\psi_j)|\le\|F\|_\infty|I_j|^{1/2}\to0$.
7. *Theorem 4.* If $z^n\notin X$ for some $n\in L$, then $\hat f(n)=0$ for all $f\in X$ and $X$ is not finitely large; so there is no conflict with Lemma 5.1.

## 10. What is really used; small sharpenings

- Theorem 1 holds with $k\beta^2/M$. Corollary 1 needs (D) only for one-point $b$: for such spaces "large" is equivalent to $\inf_j\sup_{\|f\|_X\le1}|(f,\psi_j)|>0$.
- Theorems 5 and 6 for one given system. Let $X$ be homogeneous and $(\psi_j)$ a countable Bessel system. *If there are $\eta>0$ and $C$ such that $X$ is $C$-large for every finite Bessel system $(\chi_j)_{j\le R}$ with $\|\sum_{j\le R}c_j(\chi_j-\psi_j)\|_2\le\eta\|c\|$, then $X$ is $C'$-large for $(\psi_j)$ for every $C'>C$.* (Lemma 7.2 with $8\delta\le\eta$.)
So for homogeneous spaces the question N142 is a question on the stability of finite $C$-largeness under small perturbations in the Bessel norm. For characters this stability is trivial for the perturbations that occur, and this is Theorem 4. In Theorem 5 the number $\beta/2$ can be replaced by any $\beta'<\beta$, in Theorem 6 $C(c/2)$ by $C(c')$, $c'<c$.
- Theorem 7 and its proof hold for every homogeneous Banach space $X$ on $\mathbb T$ with $\sup_{L\in\mathbb Z}\|z^Lf\|_X\le K\|f\|_X$, and also for complex-valued systems (the same $\varphi_{k,j}$).
- In Theorem 2 the hypothesis is used only for $b=a1_J/\|a1_J\|$, where $a$ is the given sequence.

## 11. Numerical sanity checks (evidence only; no proof depends on them)

Scratch programs outside the repository. (a) Theorem 1 in $\ell^1_5(\mathbb C)$ ($k=\frac12$, 150 random families of 6 vectors) and $\ell^2_5(\mathbb C)$ ($k=1$): at a coordinatewise maximum of $\|S(\varepsilon)\|$ the quotient $\|S\|\mathrm{Re}\,y^*(h_j)/(k\|h_j\|^2)$ is always $\ge1$ (minimum 1.83 and 1.0000). (b) Theorem 1' in $\ell^p_6(\mathbb R)$, $s=p-1$, $p=1.1,\dots,2$, 3000 families each: minimum of the
quotient 1.17, 1.26, 1.09, 1.04, 1.0000. (c) Lemma 7.1 with $\delta=0.25,0.1,0.05$: (7.4) without exception, norm of the perturbation about $0.15\cdot4\delta$. (d) Theorem 7: the union of three modulated copies of a Bessel system has norm $1.000000000000$; the quotient of the $L^1$ norms is $0.9002$ (limit $0.9003$). (e) Theorem 3, 40 Walsh functions, $X=\ell^\infty$: exceptional weight at most $s$ in all
60 runs.

## 12. Literature (searched after the proofs were written; no result showed text from a copy of this repository)

- **F. Nazarov**, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272-287 (St. Petersburg Math. J. 9 (1998), 407-419). Read: the preprint text, complete. It contains the definitions, the remark on the uniform constant, the conjecture that (D) implies "large", the theorem for $L^p$, $2\le p\le\infty$, with $\|F\|_p\le5\beta^{-2}$, the example for the order $\beta^{-2}$, the result for
$C(\mathbb T)$, the question whether uniform largeness for finite subsystems suffices (said to be open even for orthonormal systems), and a result for $U(\mathbb T)$ with a logarithmic loss. Theorems 1-7 are not there. Its proofs use the functionals $\int\Phi(f)$ or the distance to a convex set, not the norm of a predual.
- **F. Lust-Piquard**, *On the coefficient problem: a version of the Kahane-Katznelson-de Leeuw theorem for spaces of matrices*, J. Funct. Anal. 149 (1997), 352-376. Read: Introduction, Theorem 5 with its proof, the section on envelopes. Theorem 5 is the version for tracial von Neumann algebras (bound of order $\beta^{-3}$). Theorem 1 here with $Y=L^1(M,\tau)$ contains it with the order $\beta^{-2}$, because preduals of von Neumann algebras
are 2-uniformly PL-convex (Haagerup, in the paper of Davis, Garling and Tomczak-Jaegermann, J. Funct. Anal. 55 (1984), 110-150; known to me only from the review and from later papers). Condition (D) is discussed there as an embedding of $\ell^2$ into an envelope of $X$. An abstract statement like Theorem 1 is not there.
- **S. Kislyakov**, Ann. Inst. Fourier 38 (1988), no. 2, 147-183. Read: Introduction. "Massive" sets $E$: for every $a\in\ell^2(E)$ there is $f\in X$ with $|\hat f|\ge|a|$ on $E$ *and $\hat f=0$ off $E$*. This is a relative of the hereditary condition in Theorem 2; the theorem itself is not there.
- **Plank problems:** K. Ball, Invent. Math. 104 (1991), 535-543 (weights in $\ell^1$, every Banach space); G. Ambrus, *A generalization of Bang's lemma*, Proc. Amer. Math. Soc., DOI 10.1090/proc/16228, arXiv:2201.08823; the survey arXiv:2203.05540. Read: statements. No version with $\ell^2$ weights and uniform convexity was found.
- **2-uniform convexity:** K. Ball, E. Carlen, E. Lieb, Invent. Math. 115 (1994), 463-482: $L^p$, $1<p\le2$, satisfies the hypothesis of Theorem 1' with $s=p-1$. So Theorem 1' gives $\|F\|_{p'}\le(p'-1)\beta^{-2}$ for $X=L^{p'}$, $2\le p'<\infty$, which is weaker than Nazarov's bound for large $p'$.
- Recent work on the theorem of de Leeuw, Kahane and Katznelson: M. Saucedo, S. Tikhonov, arXiv:2503.14133; A. Limani, arXiv:2505.08980 (abstracts). Other directions.

**Verdict.** I found none of Theorems 1-7 in the literature. Theorem 1 is a short variant of the known argument (Bang, Nazarov), and Theorem 4 uses a standard device (absorbing $\ell^2$ weights by an $L^1$ convolver). Theorems 2 and 3 are elementary once (D) is combined with the Paley-Zygmund argument. The point of Theorems 5-7 is Lemma 7.1, the choice of the convolver adapted to the system. The search was short (nine queries),
so this is not a statement on priority.

