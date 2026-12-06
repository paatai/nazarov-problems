# Blind reconstruction 2 — level 1

**Target:** `gef-normality`.
**Claims reconstructed:** Z1 (weak-$L^p$ sharpness example $h=|x|^{-s}\psi$) and Z2 (negative answer to the
Nazarov–Sodin question on $C^\alpha$, $-1<\alpha<0$, when $C^\alpha$ is read as $B^\alpha_{\infty,\infty}$).
**Level:** 1 (only the hypotheses and the claimed conclusions were given).
**Protocol:** Phase 1 (§0–§3) was written **before** any other file in `targets/gef-normality/` was opened.
Phase-1 sources: Nazarov–Sodin, IMRN 2011 (`data/src/P064/main.tex`, cited [NS-IMRN]); Nazarov–Sodin, CMP 2012
(`data/src/P063/main.tex`, cited [NS-CMP]); the "known" $L^p$-cumulant criterion quoted in the task (used **only** in
remarks / consistency checks, never inside the proofs of Z1 or Z2). Phase 2 (§4) was written after reading
`constructor_A.md` and `audit_hostile.md`.

---

## 0. Notation and the facts used

$F(z)=\sum_k\zeta_k z^k/\sqrt{k!}$ is the GEF, $\mathcal Z$ its zero set, $n(R,h)=\sum_{a\in\mathcal Z}h(a/R)$,
$\bar n=n-\mathbb E n$, $\sigma(R,h)^2=\mathbb V(R,h)=\operatorname{Var} n(R,h)$. $F^*(x)=F(x)e^{-|x|^2/2}$,
$b=\mathbb E\log|\zeta|=-\gamma_E/2$, $\bar U=\log|F^*|-b$. Fourier transform
$\hat f(\lambda)=\int f(x)e^{-2\pi i\langle\lambda,x\rangle}\,dA(x)$. $D(x,r)$ are open discs.

* **(F1) First intensity.** $\mathbb E\sum_{a}f(a)=\frac1\pi\int f$ for $f\in L^1$ [NS-IMRN §1.2].
* **(F2) Variance formula** [NS-IMRN Thm 1.1]. For $f\in L^1\cap L^2(\mathbb R^2)$,
  $\mathbb V(R,f)=R^2\int|\hat f(\lambda)|^2M(\lambda/R)\,dA(\lambda)$,
  $M(\lambda)=\pi^3|\lambda|^4\sum_{j\ge1}j^{-3}e^{-\pi^2|\lambda|^2/j}$.
  (NS prove it for $C^2_0$ and assert continuity; this is easy: by monotone convergence
  $\mathbb E\,n(1,|f|)^2=\frac1\pi\|f\|_2^2+\iint|f(x)||f(y)|\rho_2(x,y)\le\frac1\pi\|f\|_2^2+\|\rho_2\|_\infty\|f\|_1^2$ with
  $\rho_2$ bounded [NS-CMP Thm 1.3], and $M\le C_M$; so the identity extends from $C^\infty_c$ to $L^1\cap L^2$ by density.)
  Elementary bounds: $M(\lambda)\le\pi^3\zeta(3)|\lambda|^4$; $M\le C_M$; $M(\lambda)\ge c_M:=\pi^3e^{-\pi^2}/16$ for
  $|\lambda|\ge1$ (keep only $|\lambda|^2\le j\le2|\lambda|^2$). Consequences, for $f\in L^1\cap L^2$:
  * (V1) $\mathbb V(R,f)\le C_MR^2\|f\|_2^2$;
  * (V2) $\mathbb V(R,f)\le\frac{\zeta(3)}{16\pi}R^{-2}\|\Delta f\|_2^2$ if moreover $\Delta f\in L^2$;
  * (V3) $\mathbb V(R,f)\ge c_MR^2\int_{|\lambda|\ge R}|\hat f|^2$;
  * (V4) $\mathbb V(R,f)\le C\big[R^{-2}\int_{|\lambda|\le R}|\hat f|^2|\lambda|^4+R^2\int_{|\lambda|>R}|\hat f|^2\big]$.

  $\sigma(R,\cdot)=\|\bar n(R,\cdot)\|_{L^2(\mathbb P)}$ is a seminorm, continuous for $\|\cdot\|_{L^2}$ by (V1); hence the
  triangle inequality holds for $L^2$-convergent series.
* **(F3) Green / Edelman–Kostlan, pathwise.** For $g\in C^2_c$: $\bar n(1,g)=\frac1{2\pi}\int\Delta g\,\bar U\,dA$.
  (Because $\frac1{2\pi}\Delta\log|F|=\sum_a\delta_a$ in $\mathcal D'$, $\frac1{2\pi}\int\Delta g\,\frac{|x|^2}2=\frac1\pi\int g
  =\mathbb E n(1,g)$ and $\int\Delta g=0$.) For each $x$, $F^*(x)$ is standard complex Gaussian, so
  $\|\bar U(x)\|_{L^q(\mathbb P)}=\|\log|\zeta|-b\|_q=:\kappa_q<\infty$ for every $q<\infty$.
* **(F4)** $\mathbb E\,n_F(D(0,r))^q<\infty$ for all $q,r<\infty$ [NS-IMRN §4: $\mathbb E n_F(\rho)^p\le C(p)\rho^{2p}$].
* **(F5) Positive hole probability.** $p_{\rm hole}(r):=\mathbb P\{F\ne0\text{ on }\overline{D(0,r)}\}>0$.
  *Proof.* Let $c_j=2^{-j-1}\sqrt{j!}\,r^{-j}$. On $E_2=\{|\zeta_j|\le c_j\ \forall j\ge1\}$,
  $\sup_{|z|\le r}|\sum_{j\ge1}\zeta_jz^j/\sqrt{j!}|\le\sum_j2^{-j-1}=\tfrac12$; on $E_1=\{|\zeta_0|>1\}$ we then get $|F|>\tfrac12$
  on $\overline{D(0,r)}$. $\mathbb P(E_1)=e^{-1}$, $\mathbb P(E_2)=\prod_j(1-e^{-c_j^2})>0$ (all factors positive,
  $\sum_je^{-c_j^2}<\infty$ since $c_j\to\infty$), and $E_1,E_2$ are independent. $\square$
* **(F6)** $\rho_2\le C$ on $\mathbb C^2$ [NS-CMP Thm 1.3] (used only for the tail lower bound in Z1(d)).

---

## 1. Claim Z1 (weak-$L^p$ sharpness)

### 1.1 Precise statement

**Theorem Z1.** Let $0<s<1$, let $\psi\in C^\infty_c(\mathbb R^2)$ be real with $\psi(0)\neq0$, and $h(x)=|x|^{-s}\psi(x)$.

(a) $h\in L^{2/s,\infty}$, $h\in L^q$ for all $q<2/s$, $h\notin L^{2/s}$.

(b) Fix $\psi_0\in C^\infty_c$ with $\psi_0\equiv1$ on $D(0,r_0)$, $\operatorname{supp}\psi_0\subset D(0,r_1)$, and put
$$X_R:=\sum_{a\in\mathcal Z}|a|^{-s}\psi_0(a/R)-\frac1\pi\int|x|^{-s}\psi_0(x/R)\,dA(x).$$
Then $X_R\to\Xi$ in $L^2(\mathbb P)$ as $R\to\infty$, with $\|X_R-\Xi\|_2\le CR^{-1-s}$, and $\Xi$ does not depend on
$\psi_0$ ("renormalised Riesz sum $\sum_a|a|^{-s}$ of the zero process seen from the origin").

(c) $R^{-s}\bar n(R,h)=\psi(0)X_R+O_{L^2}(R^{-1})\to\psi(0)\,\Xi$ in $L^2(\mathbb P)$.

(d) $\mathbb E|\Xi|^q<\infty$ for $q<2/s$ and $\mathbb E|\Xi|^q=\infty$ for $q\ge2/s$; more precisely
$\mathbb P\{\Xi>t\}\ge c\,t^{-2/s}$ for large $t$, while $\mathbb P\{|\Xi|>t\}\le C_qt^{-q}$ for every $q<2/s$.

(e) Consequently $\|\Xi\|_2>0$, $\sigma(R,h)=|\psi(0)|\,\|\Xi\|_2\,R^{s}(1+o(1))$, and
$\bar n(R,h)/\sigma(R,h)\to\operatorname{sgn}\psi(0)\,\Xi/\|\Xi\|_2$ in $L^2(\mathbb P)$. The limit law has infinite
$(2/s)$-th moment, so it is **not Gaussian**: $n(R,h)$ is not asymptotically normal.

### 1.2 Proof

**Step 1 (a).** $|\{|h|>t\}|\le|\{|x|<(\|\psi\|_\infty/t)^{1/s}\}|=\pi\|\psi\|_\infty^{2/s}t^{-2/s}$; integrability of $|x|^{-sq}$ near
$0$ iff $sq<2$; $\psi(0)\ne0$ gives $h\notin L^{2/s}$.

**Step 2 (Laplacian bound).** For $R\ge1$ and $x\ne0$ let $\Lambda_R=\Delta\big[|x|^{-s}\psi_0(x/R)\big]$. Using
$\Delta|x|^{-s}=s^2|x|^{-s-2}$, $|\nabla|x|^{-s}|=s|x|^{-s-1}$, and $R^{-1}\le r_1/|x|$ on the support of
$\nabla[\psi_0(\cdot/R)]$:
$\Lambda_R(x)=s^2|x|^{-s-2}$ for $|x|<r_0R$, and $|\Lambda_R(x)|\le C_0|x|^{-s-2}$ for all $x\ne0$, with
$C_0=s^2\|\psi_0\|_\infty+2sr_1\|\nabla\psi_0\|_\infty+r_1^2\|\Delta\psi_0\|_\infty$.

**Step 3 (b).** For $R'\ge R\ge1$, $X_{R'}-X_R=\bar n(1,g)$ with
$g=|x|^{-s}[\psi_0(x/R')-\psi_0(x/R)]\in C^\infty_c$, which vanishes on $D(0,r_0R)$ and satisfies
$|\Delta g|\le2C_0|x|^{-s-2}\mathbf 1_{|x|\ge r_0R}$ by Step 2. By (V2) with $R=1$,
$$\|X_{R'}-X_R\|_2^2\le\tfrac{\zeta(3)}{16\pi}\cdot\tfrac{4\pi C_0^2}{s+1}(r_0R)^{-2s-2}.$$
So $(X_R)$ is Cauchy in $L^2$, converges to some $\Xi$, and $\|X_R-\Xi\|_2\le CR^{-1-s}$. Replacing
$\psi_0(\cdot/R')$ by $\psi_0'(\cdot/R)$ (another admissible cutoff) the same estimate shows
$\|X_R^{\psi_0}-X_R^{\psi_0'}\|_2\lesssim R^{-1-s}\to0$, so $\Xi$ is independent of $\psi_0$.

**Step 4 (c).** Since $h(a/R)=R^s|a|^{-s}\psi(a/R)$, $R^{-s}n(R,h)=\sum_a|a|^{-s}\psi(a/R)$ and likewise for the
means. Write $\psi=\psi(0)\psi_0+\psi_1$, $\psi_1(0)=0$, so $|\psi_1(y)|\le\|\nabla\psi_1\|_\infty|y|$, and
$R^{-s}\bar n(R,h)=\psi(0)X_R+\bar n(1,k_R)$, $k_R(x)=|x|^{-s}\psi_1(x/R)$. Take $\theta\in C^\infty_c(D(0,2))$, $\theta=1$ on
$D(0,1)$. (i) $\|k_R\theta\|_2^2\le\|\nabla\psi_1\|_\infty^2R^{-2}\int_{D(0,2)}|x|^{2-2s}\lesssim R^{-2}$, so
$\mathbb V(1,k_R\theta)\lesssim R^{-2}$ by (V1). (ii) $k_R(1-\theta)\in C^\infty_c$, and for $1\le|x|\le r_1'R$
(where $\operatorname{supp}\psi_1\subset D(0,r_1')$) one checks $|k_R|\lesssim|x|^{1-s}/R$, $|\nabla k_R|\lesssim|x|^{-s}/R$,
$|\Delta k_R|\lesssim|x|^{-s-1}/R$; hence $\|\Delta(k_R(1-\theta))\|_2^2\lesssim R^{-2}(1+\int_1^\infty r^{-2s-1}dr)\lesssim R^{-2}$
and $\mathbb V(1,k_R(1-\theta))\lesssim R^{-2}$ by (V2). Thus $\|\bar n(1,k_R)\|_2\lesssim R^{-1}$ and (c) follows from (b).

**Step 5 (d).** Decompose $X_1=(Y_0-\mathbb EY_0)+(Y_1-\mathbb EY_1)$ with
$Y_0=\sum_{|a|<r_0}|a|^{-s}\ge0$, $Y_1=\sum_{r_0\le|a|<r_1}|a|^{-s}\psi_0(a)$, and let $T:=\Xi-X_1=L^2\text{-}\lim_R(X_R-X_1)$.
So $\Xi=Y_0+W$, $W:=-\mathbb EY_0+(Y_1-\mathbb EY_1)+T$.

* $|Y_1|\le r_0^{-s}\|\psi_0\|_\infty n_F(D(0,r_1))$, so $Y_1\in L^q$ for all $q$ (F4).
* $X_R-X_1=\bar n(1,g_{1,R})$, $g_{1,R}=|x|^{-s}[\psi_0(x/R)-\psi_0(x)]$, and $\|\Delta g_{1,R}\|_{L^1}\le2C_0\int_{|x|\ge r_0}|x|^{-s-2}
  =\frac{4\pi C_0}{s}r_0^{-s}$ uniformly in $R$. By (F3) and Minkowski's integral inequality,
  $\|X_R-X_1\|_q\le\frac1{2\pi}\|\Delta g_{1,R}\|_1\kappa_q\le C_q$. Along an a.s. convergent subsequence, Fatou gives
  $\|T\|_q\le C_q$. Hence **$W\in L^q$ for every $q<\infty$.**
* $\mathbb EY_0=\frac1\pi\int_{D(0,r_0)}|x|^{-s}<\infty$, and for $q\ge1$, $(\sum y_i)^q\ge\sum y_i^q$ gives
  $\mathbb EY_0^q\ge\mathbb E\sum_{|a|<r_0}|a|^{-sq}=\frac1\pi\int_{D(0,r_0)}|x|^{-sq}\,dA=\infty$ for $q\ge2/s$ (F1).
  For $q<2/s$: with $n_0=n_F(D(0,r_0))$, $d_0=\min_a|a|$, Hölder with $p>1$, $sqp<2$:
  $\mathbb EY_0^q\le(\mathbb En_0^{qp'})^{1/p'}(\mathbb E\sum_{|a|<r_0}|a|^{-sqp})^{1/p}<\infty$.
* Hence (Minkowski) $\|\Xi\|_q<\infty$ iff $q<2/s$. Tail: by Paley–Zygmund and (F6), with $n_\varepsilon=n_F(D(0,\varepsilon))$,
  $\mathbb P\{n_\varepsilon\ge1\}\ge(\mathbb En_\varepsilon)^2/\mathbb En_\varepsilon^2\ge\varepsilon^2/(1+C\varepsilon^2)$; a zero in
  $D(0,(2t)^{-1/s})$ forces $Y_0>2t$, so $\mathbb P\{\Xi>t\}\ge\mathbb P\{Y_0>2t\}-\mathbb P\{W<-t\}\ge c(2t)^{-2/s}-\|W\|_q^qt^{-q}$
  with any $q>2/s$, i.e. $\ge c't^{-2/s}$ for large $t$. Upper tails from Chebyshev with $q<2/s$.

**Step 6 (e).** $R^{-s}\sigma(R,h)=\|R^{-s}\bar n(R,h)\|_2\to|\psi(0)|\|\Xi\|_2$, positive since $\Xi\notin L^{2/s}$ forces
$\Xi\not\equiv0$. Then $\bar n/\sigma\to\operatorname{sgn}\psi(0)\Xi/\|\Xi\|_2$ in $L^2$, hence in law. If $n(R,h)$ were
asymptotically normal, uniqueness of limits in law would make $\Xi/\|\Xi\|_2$ standard Gaussian, which has all moments,
contradicting (d). $\square$

### 1.3 Remarks on Z1

1. **Meaning of "sharpness".** With $p=2/s$: $\sigma(R,h)\asymp R^{2/p}$, so $\sigma R^{-2/p}\not\to\infty$; the example does
   not contradict the $L^p$ criterion. It shows (i) the criterion cannot be extended from $L^p$ to $L^{p,\infty}$ at the
   threshold $\sigma\asymp R^{2/p}$; (ii) for each $q$, $h\in L^q$ whenever $s<2/q$, with $\sigma\asymp R^{s}$ and $s\uparrow2/q$,
   so the exponent $2/q$ in "$\sigma R^{-2/q}\to\infty$" cannot be lowered (sharp on the power scale). This is the exact
   $\alpha\mapsto-s$ analogue of NS's $|x|^\alpha\psi$ example ($0<\alpha<1$, $\sigma\simeq R^{-\alpha}$).
2. **The "compound-Poisson-type" heuristic is inaccurate.** The limit is the explicit variable $\Xi$ (the whole zero
   process contributes, at all scales $1\ll|a|\ll R$); I see no Poisson structure in it. What *is* true, and is
   what breaks normality, is the heavy right tail of index exactly $2/s$ coming from the zero nearest the origin. I
   accept Z1 as a statement ("not asymptotically normal"), not the "compound Poisson" description.
3. NS's own route ($\Delta h\in L^1$, $\xi=\int|x|^{\alpha-2}\bar U$, Laplace-transform lemmas) does not transfer literally,
   because $\Delta|x|^{-s}=s^2|x|^{-s-2}\notin L^1_{\rm loc}$. Above, the zeros near $0$ are kept as the point sum $Y_0$;
   that also gives non-Gaussianity directly (infinite moment) without NS's Lemmas 5.4–5.7.
4. **Weak-$L^p$ reading of the NS question (side remark, conditional on the quoted $L^p$ criterion).** If "$C^\alpha$,
   $\alpha<0$" were read as "$h\in L^{2/|\alpha|,\infty}$, compact support", the analogue of NS Thm 1.2 is **true**: such $h$ lies
   in $L^q$ for all $q<2/|\alpha|$, and $\sigma\ge R^{|\alpha|+\epsilon}$ gives $\sigma R^{-2/q}\to\infty$ for $q$ with
   $2/q<|\alpha|+\epsilon$. Z1 shows $\epsilon=0$ is not allowed there.

---

## 2. Claim Z2 ($B^\alpha_{\infty,\infty}$, $-1<\alpha<0$)

The NS question [NS-IMRN §1.4]: the assertion of Thm 1.2 ("$h\in C^\alpha_0$ and $\sigma(R,h)>R^{-\alpha+\epsilon}$ for some
$\epsilon>0$ and all large $R$ $\Rightarrow$ asymptotic normality") should extend to $h\in C^\alpha\cap L^2_0$,
$-1<\alpha<0$. Reading $C^\alpha=B^\alpha_{\infty,\infty}$, I show it is **false for every $\alpha\in(-1,0)$**.

$B^\alpha_{\infty,\infty}$ norm: $\|f\|=\sup_{j\ge0}2^{j\alpha}\|\Delta_jf\|_\infty$ for a fixed dyadic partition of unity
$\varphi_0+\sum_{j\ge1}\varphi(2^{-j}\cdot)\equiv1$ ($\varphi_0\in C^\infty_c$, $\varphi$ supported in an annulus).

### 2.1 Construction

Let $a:=-\alpha\in(0,1)$.

* Choose $g$ with $\max\{0,a-\tfrac12\}<g<\min\{a,\tfrac12\}$ and set $\theta:=\tfrac12+g$; then $\max\{a,\tfrac12\}<\theta<1$.
* Choose $\beta$ with $\theta/a<\beta<1/a$; then $\beta>1$ and $\theta<\beta a<1$.
* $L:=\max\{2,\beta(2+a)\}$, $R_1\ge2$ large, $R_{k+1}:=R_k^{L}$, $N_k:=R_k^{\beta}$, $A_k:=N_k^{a}$, $M_k:=N_k/R_k=R_k^{\beta-1}\to\infty$.
  ($N_{k+1}/N_k\ge2$, and $\sum_kR_k^{-\delta}<\infty$ for every $\delta>0$.)
* **Oscillating bumps:** $\chi\in C^\infty_c(D(0,1))$ real, $\chi\not\equiv0$; $b_k(y):=A_k\cos(N_ky_1)\,\chi(R_ky)$.
* **Line singularity:** $\eta\in C^\infty_c(-2,2)$, $0\le\eta\le1$, $\eta=1$ on $[-1,1]$; $u(t)=|t|^{-g}\eta(t)$;
  $v\in C^\infty_c(\mathbb R)$, $v\ge0$, $v\not\equiv0$; $\ell(y):=v(y_1)\,u(y_2)$ (singular along the $y_1$-axis).
* $h:=\ell+\sum_{k\ge1}b_k$.

**Theorem Z2.** $h$ is real, compactly supported, $h\in L^1\cap L^2\cap B^\alpha_{\infty,\infty}$, and

(i) there are $c>0$, $R_0$ with $\sigma(R,h)\ge cR^{\theta}$ for all $R\ge R_0$; in particular
$\sigma(R,h)>R^{-\alpha+\epsilon}$ for all large $R$, with $\epsilon:=(\theta-a)/2>0$ (so $\sigma\to\infty$ and
$R^{\alpha}\sigma\to\infty$);

(ii) $\sigma(R_k,h)\asymp A_k=R_k^{\beta a}$, and for every $\delta>0$,
$\liminf_k\mathbb P\{|\bar n(R_k,h)|\le\delta\,\sigma(R_k,h)\}\ge p_{\rm hole}(1)>0$. Hence every subsequential limit in law of
$\bar n(R_k,h)/\sigma(R_k,h)$ has an atom of mass $\ge p_{\rm hole}(1)$ at $0$, and **$n(R,h)$ is not asymptotically normal.**

### 2.2 Proof

**Step 0 (integrability, support).** $\|b_k\|_2\le\|\chi\|_2A_kR_k^{-1}=\|\chi\|_2R_k^{\beta a-1}$,
$\|b_k\|_1\le\|\chi\|_1A_kR_k^{-2}$: summable since $\beta a<1$. $u\in L^1\cap L^2$ since $g<\tfrac12$. The series converges in
$L^1\cap L^2$; $\operatorname{supp}h\subset(\operatorname{supp}v\times[-2,2])\cup\overline{D(0,1)}$.

**Step 1 (Fourier transforms).** With $\nu_k=\frac{N_k}{2\pi}e_1$:
$\hat b_k(\xi)=\frac{A_k}{2R_k^2}\big[\hat\chi(\tfrac{\xi-\nu_k}{R_k})+\hat\chi(\tfrac{\xi+\nu_k}{R_k})\big]$,
$|\hat\chi(\zeta)|\le C_m(1+|\zeta|)^{-m}$ for every $m$. $\hat\ell(\lambda)=\hat v(\lambda_1)\hat u(\lambda_2)$, and
$$\hat u(\tau)=c_g|\tau|^{g-1}+O(|\tau|^{-2})\quad(|\tau|\ge1),\qquad c_g=\pi^{g-1/2}\frac{\Gamma(\frac{1-g}2)}{\Gamma(\frac g2)}>0 .$$
(Proof: $\widehat{|t|^{-g}}=c_g|\tau|^{g-1}$ as tempered distributions; $w=|t|^{-g}(1-\eta)$ is smooth with
$w'\in L^1$, $w''\in L^1$, so on $\tau\ne0$, $\hat w=(2\pi i\tau)^{-2}\widehat{w''}=O(|\tau|^{-2})$.) Hence
$|\hat u(\tau)|\le C(1+|\tau|)^{g-1}$ and $|\hat u(\tau)|\ge\frac{c_g}2|\tau|^{g-1}$ for $|\tau|\ge\tau_0$.

**Step 2 ($h\in B^\alpha_{\infty,\infty}$).**
*Lemma B.* Let $\alpha<0$, $\Psi_t(x)=t^{-2}e^{-\pi|x|^2/t^2}$ (so $\hat\Psi_t=e^{-\pi t^2|\xi|^2}$). If $f\in L^1$ and
$K_f:=\sup_{0<t\le1}t^{-\alpha}\|f*\Psi_t\|_\infty<\infty$, then $\|f\|_{B^\alpha_{\infty,\infty}}\le C K_f$.
*Proof.* $\Delta_jf=G_j*(f*\Psi_{2^{-j}})$ with $\hat G_j(\xi)=\varphi(2^{-j}\xi)e^{\pi4^{-j}|\xi|^2}$, i.e. $G_j=2^{2j}G(2^j\cdot)$,
$\hat G=\varphi e^{\pi|\cdot|^2}\in C^\infty_c$, $\|G_j\|_1=\|G\|_1$; so $2^{j\alpha}\|\Delta_jf\|_\infty\le\|G\|_1K_f$ ($j=0$ alike). $\square$

* *Line part.* $\Psi_t=g_t\otimes g_t$ ($g_t$ the 1-D Gaussian), so $\|\ell*\Psi_t\|_\infty\le\|v\|_\infty\|u*g_t\|_\infty$ and, by the
  rearrangement inequality ($|y|^{-g}$, $g_t$ symmetric decreasing), $\|u*g_t\|_\infty\le\int|y|^{-g}g_t=\kappa_gt^{-g}$.
  Thus $t^{a}\|\ell*\Psi_t\|_\infty\le\|v\|_\infty\kappa_g t^{a-g}\le C$ for $t\le1$ (as $g<a$).
* *Bumps.* Substituting $\xi=\pm\nu_k+R_k\zeta$ and splitting at $|\zeta|=M_k/4\pi$:
  $\|b_k*\Psi_t\|_\infty\le\int|\hat b_k|\hat\Psi_t\le A_k\big[\|\hat\chi\|_1e^{-t^2N_k^2/16\pi}+C_mM_k^{-m}\big]$; also
  $\|b_k*\Psi_t\|_\infty\le A_k\|\chi\|_\infty$. Since $t^aA_k=(tN_k)^a$,
  $$t^{a}\sum_k\|b_k*\Psi_t\|_\infty\le\|\chi\|_\infty\!\!\sum_{tN_k\le1}\!(tN_k)^a+\|\hat\chi\|_1\!\!\sum_{tN_k>1}\!(tN_k)^ae^{-(tN_k)^2/16\pi}
  +C_m\sum_kA_kM_k^{-m}.$$
  By lacunarity ($N_{k+1}\ge2N_k$) the first two sums are bounded by absolute constants (at most one $tN_k$ per dyadic
  interval), and the third is finite for $m>\beta a/(\beta-1)$ because $A_kM_k^{-m}=R_k^{\beta a-m(\beta-1)}$.
  (Convergence in $L^1$ justifies $(\sum b_k)*\Psi_t=\sum b_k*\Psi_t$.)

By Lemma B, $h\in B^\alpha_{\infty,\infty}$. (Note $\|b_k\|_{B^{\alpha'}_{\infty,\infty}}\asymp N_k^{a-a'}\to\infty$ for
$\alpha'>\alpha$: the regularity index is sharp, and $\|b_k\|_\infty=A_k\|\chi\|_\infty\to\infty$.)

**Step 3 (lower bound (i) for all large $R$).** Let $\Omega_R=\{|\lambda_1|\le1,\ |\lambda_2|\ge R\}\subset\{|\lambda|\ge R\}$.
By (V3), $\mathbb V(R,h)\ge c_MR^2\|\hat h\|^2_{L^2(\Omega_R)}$.
$\|\hat\ell\|^2_{L^2(\Omega_R)}=\int_{-1}^1|\hat v|^2\cdot\int_{|\tau|\ge R}|\hat u|^2\ge c'R^{2g-1}$ ($R\ge\tau_0$; $\hat v(0)=\int v>0$).
On $\Omega_R$, $|\lambda\mp\nu_k|\ge|\lambda_2|$ and $|\lambda\mp\nu_k|\ge|\nu_k|-1\ge N_k/4\pi$, so
$|\lambda\mp\nu_k|^{2m}\ge|\lambda_2|^2(N_k/4\pi)^{2m-2}$ and
$$\|\hat b_k\|_{L^2(\Omega_R)}\le C_m\,A_kR_k^{m-2}(4\pi/N_k)^{m-1}R^{-1/2}=C_m'R_k^{\beta a+\beta-2-m(\beta-1)}R^{-1/2},$$
summable in $k$ for $m$ large: $\sum_k\|\hat b_k\|_{L^2(\Omega_R)}\le C_hR^{-1/2}$. Since $g>0$,
$\|\hat h\|_{L^2(\Omega_R)}\ge\sqrt{c'}R^{g-1/2}-C_hR^{-1/2}\ge\tfrac12\sqrt{c'}R^{g-1/2}$ for $R\ge R_0$, so
$\mathbb V(R,h)\ge cR^{1+2g}=cR^{2\theta}$. As $\theta>a$, (i) follows.

**Step 4 (the $k$-th bump dominates at $R=R_k$).**
* $\sigma(R_k,b_k)\ge c_1A_k$: by (V3), $\mathbb V(R_k,b_k)\ge c_MR_k^2(\|b_k\|_2^2-\int_{|\lambda|<R_k}|\hat b_k|^2)$;
  $\|b_k\|_2^2=\frac{A_k^2}{2R_k^2}(\|\chi\|_2^2+O(M_k^{-m}))$, and on $|\lambda|<R_k$, $|\lambda\mp\nu_k|/R_k\ge M_k/4\pi$, so
  $\int_{|\lambda|<R_k}|\hat b_k|^2\le\pi A_k^2R_k^{-2}C_m^2(4\pi/M_k)^{2m}$. Hence $\mathbb V(R_k,b_k)\ge c_MA_k^2(\frac12\|\chi\|_2^2-o(1))$.
  (Also $\mathbb V(R_k,b_k)\le C_MR_k^2\|b_k\|_2^2\lesssim A_k^2$.)
* Higher bumps, (V1): $\sum_{k'>k}\sigma(R_k,b_{k'})\lesssim R_k\sum_{k'>k}R_{k'}^{\beta a-1}\lesssim R_k^{1-L(1-\beta a)}=o(R_k^{\beta a})$ since $L>1$.
* Lower bumps, (V2): $\|\Delta b_{k'}\|_2\le4A_{k'}N_{k'}^2R_{k'}^{-1}\|\chi\|_{W^{2,2}}$, so
  $\sum_{k'<k}\sigma(R_k,b_{k'})\lesssim R_k^{-1}\sum_{k'<k}N_{k'}^{2+a}\lesssim R_k^{-1}R_{k-1}^{\beta(2+a)}\le1$ (as $L\ge\beta(2+a)$).
* Line part, (V4) with Step 1: $\mathbb V(R,\ell)\lesssim R^{-2}\big(1+\int_{|\tau|\le R}(1+|\tau|)^{2g-2}\tau^4d\tau\big)+R^2\big(R^{2g-1}+R^{-m}\big)\lesssim R^{2\theta}$,
  so $\sigma(R_k,\ell)\lesssim R_k^{\theta}=o(A_k)$ because $\theta<\beta a$.

By the triangle inequality for $\sigma(R_k,\cdot)$: $\sigma(R_k,h-b_k)=o(A_k)$ and $\sigma(R_k,h)=\sigma(R_k,b_k)(1+o(1))\asymp A_k$.

**Step 5 (non-normality).** $n(R_k,b_k)=A_k\sum_a\cos(M_ka_1)\chi(a)$ vanishes on $H:=\{F\ne0\text{ on }\overline{D(0,1)}\}$,
and $|\mathbb En(R_k,b_k)|=\frac{A_k}\pi|\int\cos(M_kx_1)\chi|\le C_mA_kM_k^{-m}$. Write $Z_k=\bar n(R_k,h)/\sigma(R_k,h)=V_k+W_k$
with $V_k=\bar n(R_k,b_k)/\sigma(R_k,h)$, $W_k=\bar n(R_k,h-b_k)/\sigma(R_k,h)$. On $H$, $|V_k|\le C_mM_k^{-m}/c_1\to0$; and
$\|W_k\|_2\to0$. So $\liminf_k\mathbb P\{|Z_k|\le2\delta\}\ge\mathbb P(H)=p_{\rm hole}(1)>0$ for every $\delta>0$ (F5).
If $Z_k\Rightarrow N(0,1)$, the Portmanteau theorem would give $\limsup\mathbb P\{|Z_k|\le2\delta\}\le\mathbb P\{|N|\le2\delta\}\le4\delta/\sqrt{2\pi}$,
which is false for small $\delta$. $(Z_k)$ is tight (unit variance), and any subsequential limit $Z$ satisfies
$\mathbb P\{|Z|\le2\delta\}\ge p_{\rm hole}(1)$ for all $\delta$, i.e. $\mathbb P\{Z=0\}\ge p_{\rm hole}(1)$. $\square$

### 2.3 Remarks on Z2

1. **Mechanism.** NS's proof for $\alpha>0$ hinges on $\|h_{\tt H}\|_\infty\lesssim R^{-\alpha}$ (their Lemma 4.2) in the $p$-th
   moment step. For $\alpha<0$, $B^\alpha_{\infty,\infty}$ gives no sup-norm control of the high-frequency part: a bump with
   frequency $N$ and amplitude $N^{|\alpha|}$ has unit norm. Put at spatial scale $1/R_k$ with $N_k\gg R_k$, it carries
   unscreened ("Poisson-like") fluctuations of $O(1)$ zeros, of size $A_k=N_k^{|\alpha|}\gg R_k^{|\alpha|+\epsilon}$. With
   positive probability there are no zeros there at all.
2. **Role of the line singularity.** It only supplies the variance floor $\sigma\gtrsim R^{\theta}$ at *every* large $R$ (the
   sparse bumps alone leave gaps between scales). On its own it is asymptotically normal (by the quoted $L^q$ criterion:
   $\ell\in L^q$ for $q<1/g$ and $\theta>2g$ since $g<\tfrac12$), so the non-normality comes from the bumps alone.
   Its Fourier mass lies near the $\lambda_2$-axis, while the bumps' mass lies near $\pm\nu_k$ on the $\lambda_1$-axis. That
   is why the lower bound in Step 3 survives adding the bumps.
3. **Consistency checks.** $h$ is unbounded (needed: bounded $h$ with $\sigma\ge R^\delta$ is normal by [NS-CMP Thm 1.6]).
   $h\in L^q$ only for $q<\min\{1/g,2/(\beta a)\}$, and at $R=R_k$, $\sigma R_k^{-2/q}\asymp R_k^{\beta a-2/q}\to0$ for such $q$.
   So the quoted $L^q$ criterion never applies at the bad scales.
4. **Scope.** The negative answer depends on the $B^\alpha_{\infty,\infty}$ reading. Under the weak-$L^{2/|\alpha|}$ reading
   the analogue is true (§1.3, remark 4). I have not analysed other readings (e.g. Morrey-type pointwise bounds).

---

## 3. Phase-1 verdicts (blind)

* **Z1: TRUE — proved** (Theorem Z1). The precise form is $R^{-s}\bar n(R,h)\to\psi(0)\Xi$ in $L^2$, with
  $\sigma\sim|\psi(0)|\|\Xi\|_2R^s$ and $\mathbb E|\Xi|^{2/s}=\infty$. The parenthetical "compound-Poisson-type limit"
  is not literally correct; the limit is the renormalised Riesz sum $\Xi$.
* **Z2: TRUE in the $B^\alpha_{\infty,\infty}$ reading, for every $\alpha\in(-1,0)$ — proved** (Theorem Z2). The
  counterexample is oscillating bumps plus a line singularity. It satisfies NS's hypothesis
  $\sigma>R^{-\alpha+\epsilon}$ for all large $R$, and non-normality occurs along $R_k$, with an atom at $0$ from the
  hole event.

---

## 4. Phase 2 — comparison with `constructor_A.md` and `audit_hostile.md`

*Appended after Phase 1 (§0–§3) was complete and saved. Nothing in §0–§3 was changed after reading.*

### 4.1 Z1 vs constructor_A Proposition S (§3.3)

* **Statement.** Prop S takes $\psi$ radial, $0\le\psi\le1$, $\psi\equiv1$ on $D(0,\frac12)$. It proves
  $R^{-s}\bar n(R,h_s)\to X_\infty$ in $L^2$, with $X_\infty\notin L^{2/s}$, $R^{-s}\sigma\to c_s>0$, and the normalised
  statistic $\to X_\infty/c_s$ in $L^2$, hence non-normal. This is my Theorem Z1(b)(c)(e) with $\psi(0)=1$, and
  $X_\infty=\Xi$.
* **Route.** The routes coincide step by step:
  * the scaling identity $n(R,h_s)=R^s n(1,G_R)$;
  * the far part $m_R$ vanishing near $0$, with $|\Delta m_R|\le C|x|^{-s-2}$, so Cauchy in $L^2$ by [V2];
  * all moments of the far part from Edelman–Kostlan, Minkowski's integral inequality and Fatou;
  * the heavy tail from $G_1\ge0$, $(\sum y)^q\ge\sum y^q$ and $\rho_1=1/\pi$.

  I checked each step; I found no gap.
* **Differences (extensions, not discrepancies).** My version allows any real $\psi\in C^\infty_c$ with $\psi(0)\ne0$: the
  part $|x|^{-s}(\psi-\psi(0)\psi_0)$ has variance $O(R^{2s-2})$. It also shows $\Xi$ does not depend on the cutoff, gives
  the rate $\|X_R-\Xi\|_2\lesssim R^{-1-s}$, and pins down the tail index: $\Xi\in L^q$ iff $q<2/s$, and
  $\mathbb P\{\Xi>t\}\gtrsim t^{-2/s}$.
* **Wording.** Constructor A does not use the "compound-Poisson-type" wording that appears in the task's version of Z1; it
  should not be adopted. The limit is the renormalised Riesz sum $\Xi$.
* **Consistency.** Prop S is consistent with constructor A's Theorems L and wL ($h_s\notin L^{2/s}$,
  $R^{-2/p}\sigma\not\to\infty$). My §1.3 remark 4 is a weaker, conditional form of their Theorem wL (I did not
  reconstruct Lemma M, Theorem L or Theorem wL).

**Verdict Z1: VALID** (level 1). My independent reconstruction succeeded and agrees with Prop S.

### 4.2 Z2 vs constructor_A Theorem Z (§4)

* **Construction.** The architecture is identical to mine:
  * a line singularity $|x_2|^{\beta}\psi_1(x_1)\psi_2(x_2)$ (their $\beta$ = my $-g$; they also allow $\beta>0$ when
    $a<\frac12$), used only as a variance floor $\sigma\gtrsim R^{1/2-\beta}$;
  * lacunary bumps $A_k\cos(2\pi\nu_kx_1)\phi(R_kx)$ with $\nu_k=R_k^{\theta}$, $A_k=\nu_k^{a}$ and
    $\theta a\in(\max\{a,\frac12-\beta\},1)$ (their $\theta$ = my $\beta$).

  The parameter windows coincide. I checked their constant $\hat c_\beta$ against mine via the duplication and
  reflection formulas; they agree.
* **Variance floor at all scales (their Lemma Z2 ↔ my Step 3).** Same strip $\Omega_R$ around the $\lambda_2$-axis and the
  same Schwartz-tail estimate for the bumps. Their relative bound $\|\hat h_k\|_{L^2(\Omega_R)}\le C_\Omega R_k^{-1}\|\hat h_0\|_{L^2(\Omega_R)}$
  is slightly neater than mine and holds for all $R\ge\eta_0$. Checked.
* **Besov membership (their Lemma Z1 ↔ my Step 2).** They split the LP pieces into resonant, low and high ranges; I used
  the heat-kernel criterion (Lemma B). The two are equivalent, and their exponent bookkeeping under (P6) checks
  ($\le-1$ off resonance; each $j$ resonant for at most one $k$).
* **Dominance at $R_k$ (their Lemma Z5 + proof of (ii) ↔ my Step 4).** Same use of [V1] for later bumps, [V2] for earlier
  bumps, and the two-term bound for the line. Their growth conditions (G1)–(G3) play the role of my $R_{k+1}=R_k^L$.
  Checked.
* **Non-normality (different but both valid).**
  * Constructor A shows the moments of $S_\tau=\sum_a\cos(2\pi\tau\,{\rm Re}\,a)\phi(a)$ converge (Riemann–Lebesgue, Lemma Z4).
    It computes $\mu_4-3\mu_2^2=\kappa^\infty(\phi)=\frac34\int|\widehat{\phi^2}|^2(M-\frac1{2\pi})$ (I re-derived this),
    makes it negative with a wide profile (Lemma Z3, re-derived), and then uses uniform integrability from the sixth
    moment.
  * I use the positive hole probability. The bump statistic vanishes exactly when $F$ has no zeros on the bump's support,
    so every subsequential limit has an atom at $0$ of mass $\ge p_{\rm hole}$. This works for **any** profile and makes
    Lemmas Z3–Z4 and the [numerical] sign table unnecessary.
  * *Optional suggestion:* add the hole-event argument as a remark or alternative proof, for robustness. It is not
    needed for correctness.

**Verdict Z2: VALID** (level 1), in the $B^\alpha_{\infty,\infty}$ reading, for every $\alpha\in(-1,0)$. My independent
reconstruction (§2) succeeded and agrees with Theorem Z.

### 4.3 On `audit_hostile.md`

I concur with its VALID verdicts on Prop S (its §7) and Theorem Z (its §8), and with the interpretive caveat in its §8.5.
The negative answer is specific to the Hölder–Zygmund reading; under the integrability readings the analogue holds. I
found no issue it missed in these two items. Its items on Lemma M, Theorem C, Theorem L and Theorem wL are outside this
reconstruction's scope; I did not reconstruct them.

### 4.4 Final verdict table

| Claim | Written proof compared | Verdict | Level | Issues |
|---|---|---|---|---|
| Z1 (weak-$L^p$ sharpness, $h=\lvert x\rvert^{-s}\psi$) | constructor_A Prop S | **VALID** | 1 | None in the proof. Drop "compound-Poisson-type" from any statement of Z1. Optional extensions: general $\psi$ with $\psi(0)\neq0$, exact tail index $2/s$. |
| Z2 (NS question false in $B^\alpha_{\infty,\infty}$, $-1<\alpha<0$) | constructor_A Theorem Z | **VALID** | 1 | None. Optional: the hole-probability proof of non-normality replaces Lemmas Z3–Z4. Any write-up must state that the result depends on the $B^\alpha_{\infty,\infty}$ reading. |
