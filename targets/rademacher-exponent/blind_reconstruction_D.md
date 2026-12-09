# Blind reconstruction D — rademacher-exponent (N080), fourth pass

Curated by Paata Ivanisvili

**Level 1.** Read: `targets/ROLES.md`, `blind_statements_D.md`, `NOTE.md`, `AUDIT.md`, `paper/rademacher-exponent/main.tex` (v3; cited:
Definition 2.3, Lemma 2.1, Theorem 1.6, Lemmas 10.1–10.3, Proposition 6.1). **Not read:** `constructor_D.md`, `code_D/`, any
`audit_hostile_*.md`, git history. So I cannot compare my proofs with the constructor's; each verdict below is for the statement.
Scratch code and outputs: `code_blind_D/` (single-threaded, `nice -n 10`).

## Summary

| R | verdict | constant reconstructed (stated) | how |
|---|---|---|---|
| R4 | **proved** | $\log\frac{12}\nu\log\frac{8AN}\nu$ ($\log\frac{12}\nu\log\frac{20AN}\nu$) | rearrange each ω-section into a sublevel set of $\lvert f(\omega,\cdot)\rvert^2$ (at most $N-1$ arcs); average over rotations to get $X\times I$ with $P(X)>\frac\nu2$, $m(I)=\frac\nu{4(N-1)}$; apply Thm 1.6 with $b=0$ |
| R1 | **proved** | (a), (b) as stated; (c) $\log\frac{12}\nu\log\frac{4A}\nu$ ($16A$); (d) $\log\frac{24}\nu\log\frac{8AK}\nu$ ($32AK$) | a selection lemma and a threshold lemma find one product, then Thm 1.6 |
| R2 | **proved** | $\frac1{10}(\nu/A)^{2s+2}$, as stated | the $s$ largest coefficients, independence of the rest, and Prop 6.1 |
| R5 | **proved** | (a) $3.21$ in place of $4.2$; (b) $C=8c_0^{-1}+3$ holds | (a) a net in $t$ plus Lemma 10.2(a); (b) the proof of Thm 1.6 with $\lVert\widetilde S\rVert\le(N+1)p$ |
| R3 | **proved** | $m(I)\ge\frac\nu{4s}$ ($\frac\nu{5s}$); $\log\frac{12}\nu\log\frac{8As}\nu$ ($10As$) | same averaging over rotations as in R4 |
| R6 | **proved** | as stated | exact, plus an exact-arithmetic check |
| R7 | **proved** | as stated | continuity of a convolution, Lebesgue measure |
| R8 | **partly proved; discrepancy** | measure and product bound: proved for all $\mu_0$; "both VC dimensions $=2$": proved only for $\mu_0=1$ and for $\mu_0\le\frac{q+1}{q^2}$ | for $\mu_0<1$ the natural construction has an empty section, and then that family has VC dimension **3** |

No statement among R1–R7 was found false. Every stated constant is valid, and in R1(c), R1(d), R3, R4 and R5(a) the reconstruction gives a
stronger constant. Extra hypotheses: none, apart from the interpretation of "piecewise threshold set" in R1(d) (stated below) and the
VC-dimension convention in R8.

**Conventions.** $\lVert\cdot\rVert$ is the norm of $L^2(Q)$; $A\ge2$ (Thm 2.6); $c_0\in(0,1]$; $C_{11}=2c_0^{-1}+4$. *Use of Thm 1.6:* if
$\mu((X\times G)\setminus E)=0$, $P(X)\ge p>0$ and $m(G)\ge g>0$, then for $f\in L^2_{\tt RF}$ and a random constant $b$ with
$\lVert b\rVert_\infty\le\frac1{20}\lVert f\rVert$ we have $\int_E|f-b|^2\ge\int_{X\times G}|f-b|^2$. Theorem 1.6 applied to $X\times G$ gives
$\lVert f\rVert^2\le\exp(C_{11}\log\frac6p\log\frac{2A}g)\int_E|f-b|^2$, since both logarithms decrease in $P(X)$ and $m(G)$. This is (2.1) of the
statements. The case $f=0$ is trivial throughout.

---

## R4 (band-limited $f$, every $E$, $b=0$) — PROVED, with $8AN$ in place of $20AN$

**Claim.** Suppose $f=\sum_{k\in W}a_k\varphi_k\ne0$, where $W=\{k_0+jh:0\le j<N\}$ with $h\ge1$ ($h=1$: consecutive integers). Then for every measurable
$E$ with $\nu=\mu(E)>0$,
$$\lVert f\rVert^2\le\exp\Bigl(C_{11}\log\tfrac{12}\nu\log\tfrac{8AN}\nu\Bigr)\int_E|f|^2\,d\mu,$$
which is stronger than the stated bound with $20AN$.

**How $E$ is reduced to a structured set.** $E$ is replaced by a set $F'$ with the same measure, a smaller integral of $|f|^2$, and
ω-sections that are sublevel sets of $|f(\omega,\cdot)|^2$ (in the variable $u=h\theta$). These are unions of at most $N-1$ arcs. An
averaging over rotations then finds a product set inside $F'$.

**Which product-set bound is used.** Theorem 1.6 of the paper with $b=0$, applied to a product $X\times\Pi^{-1}(I)$ with $P(X)>\nu/2$ and
$m(I)=\nu/(4s)$, where $s=\max(N-1,1)$. One cannot reach $b\neq0$ this way: $|f-b|^2$ is not band-limited.

*Step 1 (polynomial structure).* For **every** ω (the sum is finite), $f(\omega,\theta)=e(k_0\theta)P_\omega(h\theta)$ with
$P_\omega(u)=\sum_{j<N}a_{k_0+jh}\xi_{k_0+jh}(\omega)e(ju)$. So $Q_\omega:=|P_\omega|^2$ is a real trigonometric polynomial of degree at most $N-1$.
It depends on ω only through the $N$ signs $\xi_{k_0+jh}$, so it takes at most $2^N$ values.

*Step 2 (sectionwise bathtub).* Let $v_\omega=m(E_\omega)$; it is measurable in ω by Fubini. Put $\Pi(\theta)=h\theta$ and
$h_\omega(u)=\frac1h\sum_{r=0}^{h-1}\mathbf 1_{E_\omega}(\frac{u+r}h)\in[0,1]$. Substituting on each $[\frac rh,\frac{r+1}h)$ gives
$\int_{E_\omega}|f(\omega,\theta)|^2d\theta=\int_{\mathbb T}Q_\omega h_\omega\,du$ and $\int h_\omega=v_\omega$. Now define $F_\omega$:
- If $v_\omega=0$, put $F_\omega=\emptyset$.
- If $v_\omega>0$ and $Q_\omega$ is not constant, its level sets are finite. So $\Phi_\omega(t)=m\{Q_\omega<t\}$ is continuous and non-decreasing, with value $0$
  for $t\le\min Q_\omega$ and $1$ for $t\ge\max Q_\omega$. Let $t_\omega=\min\{t:\Phi_\omega(t)\ge v_\omega\}$, so that $\Phi_\omega(t_\omega)=v_\omega$, and put
  $F_\omega=\{Q_\omega<t_\omega\}$.
- If $v_\omega>0$ and $Q_\omega$ is constant, put $F_\omega=[0,v_\omega)$.

In the first case
$$\int Q_\omega(\mathbf 1_{F_\omega}-h_\omega)=\int_{F_\omega}Q_\omega(1-h_\omega)-\int_{F_\omega^c}Q_\omega h_\omega\le t_\omega\Bigl(m(F_\omega)-\int h_\omega\Bigr)=0 .$$
In the second case equality holds. *Measurability:* for each of the finitely many sign patterns ε, $v\mapsto t_\varepsilon(v)$ is non-decreasing on $(0,1]$, hence Borel.
So $\widetilde F=\{(\omega,u):u\in F_\omega\}$ and $F'=\{(\omega,\theta):\Pi(\theta)\in F_\omega\}$ are measurable. Since $\Pi$ preserves $m$,
$\mu(F')=\int m(F_\omega)=\nu$ and $\int_{F'}|f|^2=\int_\Omega\int_{F_\omega}Q_\omega\le\int_E|f|^2$.

*Step 3 (number of arcs).* Let $R=Q_\omega-t$ with $Q_\omega$ non-constant. It is a nonzero real trigonometric polynomial of degree at most $N-1$, so it has at most
$2(N-1)$ zeros counted with multiplicity. The open set $\{R<0\}$ is a union of open arcs whose endpoints are zeros of $R$. A zero that is an endpoint of two of these arcs is a
local maximum of $R$ with value $0$, so its multiplicity is at least 2. Counting endpoint incidences, $2\cdot\#\text{arcs}\le\sum\text{mult}\le2(N-1)$. Hence every
$F_\omega$ is a union of at most $s=\max(N-1,1)$ arcs. (Numerically: 1199 random cases, never more than $N-1$ arcs, no bathtub violation;
`checks_r1_r5.txt`, C4.)

*Step 4 (Lemma P below, applied to $\widetilde F$).* There are an arc $I$ with $m(I)=\frac\nu{4s}$ and an event $X$ with $P(X)>\frac\nu2$ such that
$X\times I\subset\widetilde F$ a.e. Then $X\times\Pi^{-1}(I)\subset F'$ a.e., and $m(\Pi^{-1}(I))=m(I)$.

*Step 5.* By Thm 1.6 with $b=0$, $p>\nu/2$, $g=\nu/(4s)\ge\nu/(4N)$:
$$\lVert f\rVert^2\le e^{C_{11}\log\frac{12}\nu\log\frac{8As}\nu}\int_{F'}|f|^2\le e^{C_{11}\log\frac{12}\nu\log\frac{8AN}\nu}\int_E|f|^2 .\qquad\square$$

**Lemma P (averaging over rotations).** Let $F\subset Q$ be measurable with $\nu=\mu(F)>0$, and suppose that for a.e. ω, $F_\omega$ equals a.e. a union of at
most $s\ge1$ arcs. Let $\ell=\frac\nu{4s}$ and $I=[0,\ell)$. Then for some $t$ the event $X_t=\{\omega:m((I+t)\setminus F_\omega)=0\}$ has $P(X_t)>\frac\nu2$, and
$\mu((X_t\times(I+t))\setminus F)=0$.

*Proof.* $(\omega,t)\mapsto m((I+t)\setminus F_\omega)=\int\mathbf 1_I(\theta-t)(1-\mathbf 1_F(\omega,\theta))d\theta$ is jointly measurable (Tonelli). Merge
overlapping arcs, so that $F_\omega$ equals a.e. a union of $r\le s$ disjoint arcs $J_1,\dots,J_r$ with $\sum|J_i|=m(F_\omega)$; if one of them is $\mathbb T$, the
count below is trivial. If $I+t\subset J_i$ then $t$ lies in an arc of length $(|J_i|-\ell)_+$, and these arcs are disjoint for different $i$. Hence
$m\{t:I+t\subset F_\omega\text{ a.e.}\}\ge\sum_i(|J_i|-\ell)_+\ge m(F_\omega)-s\ell$. By Fubini,
$$\int_{\mathbb T}P(X_t)\,dt=\int_\Omega m\{t:m((I+t)\setminus F_\omega)=0\}\,dP\ge\nu-s\ell=\tfrac34\nu>\tfrac\nu2 ,$$
so some $t$ has $P(X_t)>\frac\nu2$. Finally $\mu((X_t\times(I+t))\setminus F)=\int_{X_t}m((I+t)\setminus F_\omega)=0$. $\square$
(The rate $\nu-s\ell$ is attained by evenly rotated arcs: `r3_adversarial.txt` gives a best $P(X)/\nu$ of $0.77$–$0.80$ at $|I|=\nu/(4s)$.)

---

## R1 (one polynomial side) — PROVED; (c) and (d) with better constants

**Lemma S (selection).** Let $\nu=\sum_{i=1}^Kx_iy_i>0$ with $x_i\in[0,1]$, $y_i\ge0$ and $\sum y_i\le1$. Then some $i$ has $x_i\ge\frac\nu2$ and $x_iy_i\ge\frac\nu{2K}$,
hence also $y_i\ge\frac\nu{2K}$.

*Proof.* Otherwise let $S_1=\{i:x_i<\frac\nu2\}$ and $S_2=S_1^c$, where $x_iy_i<\frac\nu{2K}$. Then $\sum_{S_1}x_iy_i\le\frac\nu2\sum y_i\le\frac\nu2$. If $S_2\neq\emptyset$, also
$\sum_{S_2}x_iy_i<\frac\nu2$, so the total is $<\nu$; if $S_2=\emptyset$, the total is at most $\frac\nu2<\nu$. Either way this is a contradiction. $\square$

**(a)** Let $\mathbb T=\bigsqcup G_i$ and $E=\bigcup X_i\times G_i$ a.e. The union is disjoint, so $\nu=\sum P(X_i)m(G_i)$. Lemma S with $x_i=P(X_i)$ and
$y_i=m(G_i)$ gives $X_i\times G_i\subset E$ with $p\ge\frac\nu2$ and $g\ge\frac\nu{2K}$. Thm 1.6 gives $\exp(C_{11}\log\frac{12}\nu\log\frac{4AK}\nu)$, **as stated**.

**(b)** Symmetric: $\nu=\sum P(Y_j)m(H_j)$, and Lemma S with $x_j=m(H_j)$, $y_j=P(Y_j)$ gives $p\ge\frac\nu{2K}$ and $g\ge\frac\nu2$. The factor is
$\exp(C_{11}\log\frac{12K}\nu\log\frac{4A}\nu)$, **as stated**.

**Lemma T (threshold).** Let $G\subset\mathbb T$ with $m(G)>0$, and let $F:\Omega\to[-\infty,\infty]$, $H:G\to[-\infty,\infty]$ be measurable. Let
$E_G=\{(\omega,\theta):\theta\in G,\ F(\omega)<H(\theta)\}$ (resp. $\le$), with $\nu_G=\mu(E_G)>0$ and $\rho=\nu_G/m(G)$. Put
$c^*=\inf\{c\in[-\infty,\infty]:P(F\le c)\ge\rho/2\}$. Then $P(F\le c^*)\ge\rho/2$, and $G'=G\cap\{H>c^*\}$ (resp. $G\cap\{H\ge c^*\}$) has
$m(G')\ge\nu_G/2$. Moreover $\{F\le c^*\}\times G'\subset E_G$.

*Proof.* $P(F\le c^*)\ge\rho/2$ by right-continuity; at $c^*=-\infty$ use $P(F=-\infty)=\lim_{c\downarrow-\infty}P(F\le c)$. In the strict case, if $H(\theta)\le c^*$ then
$P(F<H(\theta))\le P(F<c^*)=\lim_{c\uparrow c^*}P(F\le c)\le\rho/2$. In the non-strict case, if $H(\theta)<c^*$ then $P(F\le H(\theta))<\rho/2$ by the definition
of $c^*$. Hence $\nu_G=\int_GP(F<H(\theta))\,dm\le m(G')+\frac\rho2m(G)$, that is, $m(G')\ge\nu_G/2$. This also excludes $c^*=+\infty$ in the strict case. The
inclusion is clear. $\square$ (Exhaustive random test, 36,625 cases: the minimum of $P/\nu$ and $m/\nu$ was $0.500008$, so the factor $\frac12$ is sharp for
this choice of $c^*$; `checks_r1_r5.txt`, C1.)

**(c)** Lemma T with $G=\mathbb T$ and $\rho=\nu$ gives $p\ge\frac\nu2$ and $g\ge\frac\nu2$. The factor is $\exp(C_{11}\log\frac{12}\nu\log\frac{4A}\nu)$, stronger
than the stated $16A$.

**(d)** *Interpretation* (not specified in the statement): $\mathbb T=G_1\sqcup\dots\sqcup G_K$ is measurable, and on each $\Omega\times G_i$ the set $E$ agrees
a.e. with $\{F_i(\omega)<H_i(\theta)\}$ or $\{F_i(\omega)\le H_i(\theta)\}$. Let $\nu_i=\mu(E\cap(\Omega\times G_i))$ and $\rho_i=\nu_i/m(G_i)$. Lemma S with
$x_i=\rho_i$ and $y_i=m(G_i)$ gives $i$ with $\rho_i\ge\frac\nu2$ and $\nu_i\ge\frac\nu{2K}$. Lemma T on $G_i$ gives a product with $p\ge\rho_i/2\ge\frac\nu4$ and
$g\ge\nu_i/2\ge\frac\nu{4K}$. The factor is $\exp(C_{11}\log\frac{24}\nu\log\frac{8AK}\nu)$, stronger than the stated $32AK$. Part (a) is the special case
$F_i=\mathbf 1_{X_i^c}$, $H_i\equiv\frac12$, and part (c) is $K=1$.

---

## R2 (θ-sections depending on at most $s$ varying signs, $b=0$) — PROVED, constant $\frac1{10}$ as stated

Let $\lVert f\rVert=1$, $f=\sum a_k\varphi_k$ and $\beta=(\nu/A)^{2s+1}$. Let $T$ be a set of indices of the $s$ largest $|a_k|$; it exists because $a\in\ell^2$. Put
$\delta=\sum_{k\notin T}|a_k|^2$. No regularity of $\theta\mapsto J_\theta$ is used.

*Bound 1: $\int_E|f|^2\ge\delta\nu$.* Fix θ in the full-measure set where Lemma 2.1(c) holds and $E^\theta\in\sigma(\xi_j:j\in J_\theta)$ (mod $P$), with
$|J_\theta|\le s$. Write $f(\cdot,\theta)=Y+Z$, where $Y=\sum_{k\in J_\theta}a_ke(k\theta)\xi_k$ and $Z$ is the $L^2$-sum over $k\notin J_\theta$. Then $Z$ is
independent of $\sigma(\xi_{J_\theta})$ and has $\mathbb EZ=0$, so
$$\int_{E^\theta}|f(\cdot,\theta)|^2dP=\int_{E^\theta}|Y|^2dP+P(E^\theta)\sum_{k\notin J_\theta}|a_k|^2\ge P(E^\theta)\,\delta,$$
because $\sum_{k\in J_\theta}|a_k|^2\le\sum_{k\in T}|a_k|^2=1-\delta$. The left side is measurable in θ by Fubini; integrating gives Bound 1.

*Bound 2: $\int_E|f|^2\ge(\sqrt{(1-\delta)\beta}-\sqrt\delta)_+^2$.* Let $f_T=\sum_{k\in T}a_k\varphi_k$; it has at most $s$ terms. Prop 6.1 with $b=0$, and $\nu/A<1$, give
$\int_E|f_T|^2\ge\beta(1-\delta)$. Also $\int_E|f-f_T|^2\le\delta$. Apply Minkowski in $L^2(E)$.

*Combination.* Let $\gamma=\frac1{10}(\nu/A)^{2s+2}=\frac{\beta\nu}{10A}$. If $\delta\ge\frac\beta{10A}$, Bound 1 gives at least $\gamma$. Otherwise
$\delta<\frac\beta{20}\le\frac1{160}$ (since $\beta\le\frac18$ for $s\ge1$), and Bound 2 gives at least $\beta(\sqrt{1-1/160}-\sqrt{1/20})^2\ge0.597\beta\ge\gamma$. For $s=0$,
$T=\emptyset$, $\delta=1$ and Bound 1 gives $\nu\ge\gamma$. $\square$

Remark: the exponent $2s+2$ is the $2s+1$ of Prop 6.1 plus one factor $\nu$ from Bound 1. There is no $4^{-s}$, unlike paper Cor. 10.5(a) for fixed $J$; the price is $b=0$.
Finite-model check (6 signs, 48 θ-cells, exact cell integrals, random $J_\theta$ per cell, 400 sets): no violation of Bound 1. The full
inequality held even with $A=2$, by a factor at least 594 (`checks_r1_r5.txt`, C2).

---

## R5 (twisted products on a window) — PROVED; (a) with $3.21$, (b) with $C=8c_0^{-1}+3$

Write $W=\{k_0,\dots,k_0+N-1\}$ and $c=k_0+\frac{N-1}2$.

**(a)** For $N=1$, $S^\phi_W=(p)$ and $d^\phi_W=0$. Let $N\ge2$, and let $1\le d\le d^\phi_W$ with $u_1,\dots,u_d\in\mathbb C^W$ orthonormal in
$\mathbf 1_{[0,p/2)}(S^\phi_W)$. For $t\in\mathbb T$ put $P_j(\omega,t)=\sum_ku_{j,k}\xi_k(\omega)e((k-c)t)$ and $K(\omega,t)=\sum_j|P_j|^2$. Then
$K(\omega,\phi(\omega))=\sum_j|\sum_ku_{j,k}\eta_k|^2$, which is measurable, and $\int_XK(\omega,\phi(\omega))\,dP=\sum_j\langle S^\phi_Wu_j,u_j\rangle<\frac{dp}2$.
- *Fixed $t$:* the vectors $(u_{j,k}e(kt))_k$ are orthonormal, so Lemma 10.2(a) gives $P\{K(\cdot,t)<\frac34d\}\le2e^{-c_0d}$.
- *Uniformity in $t$:* by Bessel's inequality, $K\le\lVert(\xi_ke((k-c)t))_k\rVert^2=N$ and $\sum_j|\partial_tP_j|^2\le4\pi^2\sum_k(k-c)^2=4\pi^2\frac{N(N^2-1)}{12}$. Hence
  $|\partial_tK|\le2\sqrt K\sqrt{\sum_j|\partial_tP_j|^2}\le L_N:=\frac{2\pi}{\sqrt3}N\sqrt{N^2-1}$ (numerically the largest ratio was $0.49$; C5).
- *Net:* take $n=\lceil4L_N/d\rceil$ equally spaced points $t_i$. If $K(\omega,t_i)\ge\frac34d$ for all $i$, then $K(\omega,t)\ge\frac34d-\frac{L_N}{2n}\ge\frac58d$ for
  all $t$, in particular at $t=\phi(\omega)$. So $P\{K(\cdot,\phi)<\frac58d\}\le2ne^{-c_0d}$.

The trace argument then gives $\frac{dp}2>\frac58d(p-2ne^{-c_0d})$, that is, $e^{c_0d}<\frac{10n}p$. Since $n\le4L_N+1<14.52N^2+1$, we get $10n\le147.7N^2$ for $N\ge2$, and
$$d^\phi_W<c_0^{-1}\Bigl(\log\tfrac6p+2\log N+3.21\Bigr)\qquad(\text{stated: }4.2).$$
The window hypothesis is used only through $\sum_k(k-c)^2$, that is, the spread of the frequencies.

**(b)** Let $\lVert f\rVert=1$, $\kappa=\frac1{20}$, $b'=b/\kappa$, $H=\mathbb C^W\oplus\mathbb C$, and
$\Psi(c,\beta)=(\sum_kc_k\eta_k-\beta b')|_X$, $\widetilde S=\Psi^*\Psi$. Since $|\eta_k|=1$ and $|b'|\le1$, $\lVert\Psi(c,\beta)\rVert_{L^2(X)}\le\sqrt p(\sum|c_k|+|\beta|)$, so
$\lVert\widetilde S\rVert\le(N+1)p$. This replaces the bound $\lVert\widetilde S\rVert\le2$ of Thm 1.6, which fails for twisted sets; the remark after the paper's
Problem 11.4 points at exactly this. Let $\widetilde V=\mathbf 1_{[0,p/2)}(\widetilde S)H$. As in the paper's proof, $\dim\widetilde V\le d+1$ with $d=d^\phi_W$: the space
$\{c:(c,0)\in\widetilde V\}$ has dimension at most $d$. Let $x(\gamma)=((a_ke(k\gamma))_k,\kappa)$. The substitution $\theta=\phi(\omega)+\gamma$ for each ω, and
Tonelli, give
$$\int_E|f-b|^2=\int_G\langle\widetilde Sx(\gamma),x(\gamma)\rangle d\gamma,\qquad\int_0^1\langle\widetilde Sx,x\rangle=\int_X\int_{\mathbb T}|f(\omega,\theta)-b(\omega)|^2\ge p(1-\kappa)^2$$
(Lemma 2.1(a) holds for every ω). With $F=\operatorname{dist}(x,\widetilde V)^2$, the sandwich $\frac p2F\le\langle\widetilde Sx,x\rangle\le\frac p2(1+\kappa^2)+(N+1)pF$
gives $\int_0^1F\ge\frac{0.40125}{N+1}$. Lemma 10.1 (with $\dim\widetilde V\le d+1$ and $g/A\le\frac12$) then gives
$$\int_E|f-b|^2\ge\frac p2\Bigl(\frac gA\Bigr)^{2d+3}\frac{0.40125}{N+1}\ge\frac p{5(N+1)}\Bigl(\frac gA\Bigr)^{2d+3}.$$
*Constants.* Let $\ell_p=\log\frac6p$, $\ell_N=\log(N+1)$, $\ell_g=\log\frac{2A}g\ge\log4$, so $\ell_p+\ell_N\ge\log12$. Then
$\log(5(N+1))+\log\frac1p<\ell_p+\ell_N\le0.722(\ell_p+\ell_N)\ell_g$. Next, $3.21\le1.292(\ell_p+\ell_N)$, so by (a)
$2c_0^{-1}(\ell_p+2\ell_N+3.21)\le6.59c_0^{-1}(\ell_p+\ell_N)$, and $3\ell_g\le1.21(\ell_p+\ell_N)\ell_g$. In total,
$\log\frac{\lVert f\rVert^2}{\int_E|f-b|^2}\le(6.59c_0^{-1}+1.93)(\ell_p+\ell_N)\ell_g\le(8c_0^{-1}+3)(\ell_p+\ell_N)\ell_g$. **As stated.** $\square$

---

## R3 (few arcs) — PROVED, with $m(I)\ge\frac\nu{4s}$ and $8As$

Lemma P (in R4) applies directly to $E$: it gives $X\times I\subset E$ a.e. with $P(X)>\frac\nu2$ and $m(I)=\frac\nu{4s}\ge\frac\nu{5s}$. Thm 1.6 then gives
$\lVert f\rVert^2\le\exp(C_{11}\log\frac{12}\nu\log\frac{8As}\nu)\int_E|f-b|^2$, which implies the stated $10As$. Random tests (2836 sets) and adversarial
rotated arcs found no failure (C3, `r3_adversarial.txt`). Note the order: R4 rests on the first half of R3.

---

## R6 (the $\log N$ is necessary) — PROVED, as stated

Let $\beta_i=\frac12(1-\xi_{k_i})\in\{0,1\}$, so that $k_j\phi=\frac12\sum_i\beta_iM^{j-i}$. For $i<j$ the term is an integer, since $M$ is even. The term $i=j$ is
$\frac12\beta_j$, and $e(\frac12\beta_j)=\xi_{k_j}$. The terms $i>j$ sum to $r_j=\frac12\sum_{i>j}\beta_iM^{j-i}\in[0,\frac1{2(M-1)})$. Hence
$\eta_{k_j}=\xi_{k_j}^2e(r_j)=e(r_j)$ for every ω. With $X=\Omega$ (so $p=1$), take $c$ supported on $\{k_j\}\subset[M,M^d]$ with $\sum_jc_j=0$. Then
$\langle S^\phi_Wc,c\rangle=\mathbb E|\sum c_j(e(r_j)-1)|^2\le\lVert c\rVert^2\,d\,\pi^2/(M-1)^2<\frac12\lVert c\rVert^2$ when $M-1>\pi\sqrt{2d}$, using
$|e(r)-1|\le2\pi r$. This is a $(d-1)$-dimensional space, so by min-max $d^\phi_W\ge d-1$. Choose $M\le\pi\sqrt{2d}+4$; then $\log N\le d\log M=(\frac12+o(1))d\log d$, so
$d-1\ge(2-o(1))\log N/\log\log N$, and R5(a) cannot hold with $o(\log N/\log\log N)$ in place of $2\log N$. Exact rational check of $r_j$ and eigenvalue count for
$d=2,\dots,8$: $S^\phi_W$ is the identity plus the $d\times d$ block, and that block has exactly $d-1$ eigenvalues below $\frac12$ (`r6_twist.txt`).

## R7 (no product subsets) — PROVED, as stated

Suppose $\mu((Y\times H)\setminus E)=0$ with $P(Y)m(H)>0$. Then for a.e. $\omega\in Y$, $m(H\setminus E_\omega)=0$, so $\omega\in X$ and $m(H\setminus(G+\phi(\omega)))=0$. The
function $\psi(t)=m(H\setminus(G+t))$ is continuous, so $Z=\{\psi=0\}$ is closed and $\phi(\omega)\in Z$ for a.e. $\omega\in Y$. If $m(Z)=0$, then
$\phi_*(P|_X)\ll m$ gives $P(X\cap\phi^{-1}Z)=0<P(Y)$, a contradiction; so $m(Z)>0$. Let $c(u)=\int_Z\mathbf 1_H(u+t)\,dt$. It is continuous with
$\int c=m(H)m(Z)>0$, so $c>0$ on an open arc $U$. Moreover
$0=\int_Z\int\mathbf 1_H(\theta)(1-\mathbf 1_G(\theta-t))\,d\theta\,dt=\int c(u)(1-\mathbf 1_G(u))\,du$. Hence $m(U\setminus G)=0$, so $G\cap U$ is dense in $U$, and $G\supset U$
because $G$ is closed. This contradicts the empty interior of $G$. $\square$ (The hypothesis $m(G)>0$ is not needed.)

## R8 (bounded VC dimension) — PARTLY PROVED; DISCREPANCY for $\mu_0<1$

**Construction (natural).** Take $\mathrm{PG}(2,q)$ with $n=q^2+q+1$ points and $n$ lines, incidence matrix $N$. Partition $\Omega$ into events $Y_i$ with $P=\frac1n$;
this is possible because $\sum_k2^{-k}\frac{1+\xi_k}2$ is uniform. Choose disjoint $H_j\subset\mathbb T$ with $m(H_j)=\frac{\mu_0}n$, and let
$E=\bigcup_{x_i\notin\ell_j}Y_i\times H_j$.
- *Measure:* $\mu(E)=n(n-q-1)\frac{\mu_0}{n^2}=\mu_0(1-\frac{q+1}{n})$. ✓
- *Products:* let $Y\times H\subset E$ a.e. with positive measure. Then $H\subset\bigcup H_j$ a.e. Put $y_i=nP(Y\cap Y_i)$ and $h_j=\frac n{\mu_0}m(H\cap H_j)$, both in $[0,1]$.
  Then $y^{\mathsf T}Nh=0$. Write $y=\bar y\mathbf 1+y'$ and $h=\bar h\mathbf 1+h'$. Since $N^{\mathsf T}N=qI+J$, $\lVert N|_{\mathbf 1^\perp}\rVert=\sqrt q$, and
  $\lVert y'\rVert^2\le n\bar y(1-\bar y)$, $\lVert h'\rVert^2\le n\bar h(1-\bar h)$. Hence $(q+1)^2\bar y\bar h\le q(1-\bar y)(1-\bar h)$, and
  $$P(Y)m(H)=\mu_0\bar y\bar h\le\frac{\mu_0q}{(q+1+\sqrt q)^2}\le\frac{\mu_0q}{(q+1)^2}.\ ✓$$
  Exhaustive check: for $q=2,3$ the true maxima are $4/49$ and $12/169$ (times $\mu_0$), below both bounds; see `r8_projective.txt`.
- *VC dimensions:* the ω-sections are blown-up complements of pencils, never empty: VC dimension 2. ✓ The θ-sections are blown-up complements of
  lines $P\setminus\ell$, **plus $\emptyset$ for $\theta\notin\bigcup H_j$, which occurs when $\mu_0<1$.** The family $\{P\setminus\ell\}$ has VC dimension 2. But
  $\{P\setminus\ell\}\cup\{\emptyset\}$ shatters every non-collinear triple $\{a,b,c\}$:
  - the pattern $\emptyset$ comes from the empty section;
  - $\{a\}$ comes from the line $bc$;
  - $\{a,b\}$ comes from a line through $c$ avoiding $a,b$;
  - $\{a,b,c\}$ comes from one of the $(q-1)^2>0$ lines missing all three.

  So the θ-family has **VC dimension 3** for every prime power $q$ when $\mu_0<1$. The exact value 3 (no 4-point set is shattered) is computed for
  $q=2,3,4,5$ in `r8_projective.txt`.
  Scaling in ω instead moves the empty section to the ω-family. More generally, any null section misses some non-collinear triple of classes, so the same happens.

**What is proved.**
- For $\mu_0=1$, R8 holds exactly as stated.
- For $0<\mu_0\le\frac{q+1}{q^2}$, R8 also holds with a different construction (new here): the *incidence* blow-up, with $Y_i$ of probability $\frac1n$ and
  disjoint $H_j$ of measure $\frac cn$, $c=\frac{\mu_0q^2}{q+1}\le1$, and $E=\bigcup_{x_i\in\ell_j}Y_i\times H_j$. Then
  - $\mu(E)=\frac{c(q+1)}n=\mu_0\frac{q^2}n$;
  - the sections are lines (plus $\emptyset$) and pencils, and these families have VC dimension 2 even with $\emptyset$ (a shattered triple would need to be collinear, and then
    $\{a,b\}$ without $c$ fails);
  - for a product inside $E$, let $I$ and $J$ be the point and line classes it meets in positive measure. Every pair in $I\times J$ is incident, so
    $|I|\le1$ or $|J|\le1$; hence $|I||J|\le q+1$, and $P(Y)m(H)\le\frac{c(q+1)}{n^2}=\frac{\mu_0q^2}{n^2}\le\frac{\mu_0q}{(q+1)^2}$, since
    $n^2-q(q+1)^2=q^4+q^3+q^2+q+1>0$.
- For $\frac{q+1}{q^2}<\mu_0<1$: **not reconstructed.** Reweighting the classes of the non-incidence blow-up (partitions, so no empty sections) works only near
  $\mu_0=1$ and, for $q=2,3$, for small $\mu_0$ (`r8_weights.txt`; analytic two-parameter family, which fails for $q\ge4$). A straight path between the two
  regimes violates the product bound (`r8_path.txt`).
- If empty (or null) sections are excluded from the families, the natural construction gives R8 for every $\mu_0\in(0,1]$.

---

## Discrepancies with the statements (for the coordinator)
1. **R8:** "both families have VC dimension 2" is false for the natural construction when $\mu_0<1$: the empty θ-section, or ω-section if one scales in ω,
   raises that family's VC dimension to 3. The statement is correct for $\mu_0=1$; for $\mu_0\le(q+1)/q^2$ via the incidence construction; and for all $\mu_0$ if empty sections
   are excluded. The intermediate range is open as far as this reconstruction goes.
2. **R1(d):** the meaning of "piecewise threshold set with $K$ pieces in θ" had to be supplied (above).
3. **Constants, all valid and some improvable:** R1(c) $16A\to4A$; R1(d) $32AK\to8AK$; R3 $\frac\nu{5s}\to\frac\nu{4s}$ and $10As\to8As$; R4 $20AN\to8AN$; R5(a)
   $4.2\to3.21$; R5(b) also holds with $\lVert\widetilde S\rVert\le(N+1)p$, giving the factor $\frac p{5(N+1)}$.
4. **R4** needs $b=0$; the proof does not extend to random constants, since $|f-b|^2$ is not band-limited. **R2** has no $4^{-s}$ loss, but needs $b=0$.

**Verdicts:** R1–R7 VALID (independent reconstruction; I had no access to the constructor's proofs, so agreement of method is not assessed). R8 VALID only for
$\mu_0=1$ (and for $\mu_0\le\frac{q+1}{q^2}$ by the construction above); for other $\mu_0<1$ INVALID as stated under the pointwise definition of VC dimension, or
VALID if empty sections are discarded.

Numerics (evidence only): `code_blind_D/{r8_projective,r8_weights,r8_path,r6_twist,checks_r1_r5,r3_adversarial}.py` with `.txt` outputs.
