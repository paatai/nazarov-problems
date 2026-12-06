# Blind reconstruction 2 — Nazarov Q11, claims (4) and (5)

- Role: blind reconstructor, **level 1** (only the original hypotheses and the claimed conclusions were given).
- Phase 1 below was written **before** opening any file in `targets/nazarov-q11/`. Sources read for Phase 1:
  `targets/ROLES.md` and `catalog/papers/W001.md`, block W001-Q11.
- Numerics: one sanity script in `/tmp` (not in the repository). Evidence only; no proof below depends on it.

---

## Phase 1 — independent reconstruction

### 0. Setting, notation, standard facts

$\mathbb T$ is the unit circle, $m$ normalized Lebesgue measure, $e_n(z)=z^n$, $\hat h(n)=\int h\,\bar e_n\,dm$ for $h\in L^1$, and
$\operatorname{spec}h=\{n:\hat h(n)\ne0\}$. For $A\subset\mathbb Z$ write $B:=\mathbb Z\setminus A$.

$P(A)$: for all $f,g\in L^1(\mathbb T)$ with $\operatorname{spec}f\subset A$, $\operatorname{spec}g\subset B$ and $f\bar g\in L^1$, one has $\int f\bar g\,dm=0$.

W001-Q11 asks exactly whether $P(A)$ holds for every $A$: given disjoint spectra take $A=\operatorname{spec}f$; and $|f||g|\in L^1\iff f\bar g\in L^1$.

Standard facts used (Duren, *Theory of $H^p$ Spaces*):

- **(H1)** If $\varphi\in L^1$ and $\operatorname{spec}\varphi\subset\mathbb Z_{\ge0}$, then $\Phi(\zeta)=\sum_{n\ge0}\hat\varphi(n)\zeta^n$ (its Poisson integral) lies in $H^1$, has nontangential limit $\varphi$ a.e., and $\Phi(0)=\hat\varphi(0)=\int\varphi\,dm$.
- **(H2)** The Smirnov class $N^+$ is an algebra and contains $H^p$ for every $p>0$ (§2.5).
- **(H3)** Smirnov's theorem: if $\Theta\in N^+$ and its boundary function is in $L^p$ ($p>0$), then $\Theta\in H^p$ (Thm 2.11). (The Nevanlinna class $N$ would not do: $\exp\frac{1+\zeta}{1-\zeta}\in N$ is unimodular on $\mathbb T$ but is in no $H^p$.)
- **(H4)** If $\varphi\in L^1$ and $p$ is a trigonometric polynomial, then $\int\varphi\,\bar p\,dm=\sum_n\hat\varphi(n)\overline{\hat p(n)}$ (a finite sum).
- **(H5)** $\sup_{r<1}\int_0^{2\pi}|1-re^{it}|^{-s}dt<\infty$ iff $s<1$. Hence $(1-\zeta^2)^{-1/2}\in H^p$ for every $p<2$ (its two singularities are at different points).

### 1. Three elementary lemmas

**Lemma 1.1 (symmetries).** $P(A)\iff P(\mathbb Z\setminus A)\iff P(-A)\iff P(A+k)$ for every $k\in\mathbb Z$.

*Proof.* Use the maps $(f,g)\mapsto(g,f)$ (note $\int g\bar f=\overline{\int f\bar g}$), $(f,g)\mapsto(f(\bar z),g(\bar z))$ (spectra are negated and $m$ is invariant), and $(f,g)\mapsto(e_kf,e_kg)$ (spectra shift by $k$ and $f\bar g$ is unchanged). ∎

**Lemma 1.2 (finite modifications).** If $A\triangle A'$ is finite, then $P(A)\iff P(A')$.

*Proof.* Since every one-point change can be undone by another one-point change, it suffices to show that failure of $P(A)$ implies failure of $P(A')$ whenever $A'$ is obtained from $A$ by changing one point. Let $(f,g)$ be a counterexample for $A$.
*Adding* $m\in B$: put $g'=g-\hat g(m)e_m$. Then $\operatorname{spec}g'\subset B\setminus\{m\}$ and $f\bar g'=f\bar g-\overline{\hat g(m)}f\bar e_m\in L^1$. Also $\int f\bar g'=\int f\bar g-\overline{\hat g(m)}\hat f(m)=\int f\bar g\ne0$, because $\hat f(m)=0$.
*Removing* $m\in A$: put $f'=f-\hat f(m)e_m$. Then $\int f'\bar g=\int f\bar g-\hat f(m)\overline{\hat g(m)}=\int f\bar g\ne0$, because $\hat g(m)=0$. ∎

**Lemma 1.3 (vector cut lemma).** Let $\varphi_1,\dots,\varphi_k,\psi_1,\dots,\psi_k\in L^1(\mathbb T)$ with $\operatorname{spec}\varphi_j\subset\mathbb Z_{\ge0}$ and $\operatorname{spec}\psi_j\subset\mathbb Z_{\ge1}$, and suppose that the **sum** $\sum_j\varphi_j\psi_j$ is in $L^1$. The individual products are not assumed integrable. Then $\int\sum_j\varphi_j\psi_j\,dm=0$.

*Proof.* By (H1) there are $\Phi_j,\Psi_j\in H^1$ with boundary values $\varphi_j,\psi_j$ and $\Psi_j(0)=\hat\psi_j(0)=0$. Then $\Theta:=\sum_j\Phi_j\Psi_j\in N^+$ by (H2), and its boundary function $\sum_j\varphi_j\psi_j$ is in $L^1$. By (H3), $\Theta\in H^1$, so $\int\Theta^*dm=\Theta(0)=0$. ∎

The case $k=1$ is the standard "one cut" case recorded in W001-Q11. The case $k>1$ is what claim (5) needs.

### 2. Claim (4)

#### 2.1 The trigonometric system in $L^2(w)$ and hereditary completeness

A weight $w$ is **admissible** if it is measurable, $0<w<\infty$ a.e., and $w,\,w^{-1}\in L^1(\mathbb T)$. Write $\langle h,k\rangle_w=\int h\bar k\,w\,dm$.

**Lemma 2.1.** Let $w$ be admissible.
(i) $L^2(w)\subset L^1$ and $L^2(1/w)\subset L^1$. The map $h\mapsto hw$ is unitary from $L^2(w)$ onto $L^2(1/w)$.
(ii) If $f\in L^2(w)$ and $u\in L^2(1/w)$, then $f\bar u\in L^1$ and $|\int f\bar u|\le\|f\|_{L^2(w)}\|u\|_{L^2(1/w)}$.
(iii) $e_n,\ e_n/w\in L^2(w)$; $\langle e_m,e_n/w\rangle_w=\delta_{mn}$; $\langle h,e_n/w\rangle_w=\hat h(n)$ and $\langle h,e_n\rangle_w=\widehat{hw}(n)$.
(iv) $\{e_n\}_{n\in\mathbb Z}$ is complete in $L^2(w)$. Hence it is complete and minimal there, with unique biorthogonal system $\{e_n/w\}$.

*Proof.* (i)–(ii) follow from Cauchy–Schwarz, e.g. $\int|h|\le\|h\|_{L^2(w)}(\int w^{-1})^{1/2}$ and $\int|h|w\le\|h\|_{L^2(w)}(\int w)^{1/2}$. Moreover $\int|e_n/w|^2w=\int w^{-1}<\infty$. (iv) If $h\perp e_n$ for all $n$, then $hw\in L^1$ has all Fourier coefficients zero, so $hw=0$ and therefore $h=0$. ∎

**Definition (standard).** Let $(x_n)_{n\in I}$ be complete and minimal in a Hilbert space $H$, with biorthogonal system $(y_n)$. For $J\subset I$ put $X_J=\overline{\operatorname{span}}\{x_n:n\in J\}$ and $Y_J=\overline{\operatorname{span}}\{y_n:n\in J\}$. The system $(x_n)$ is **hereditarily complete** (a *strong M-basis*) if every $x\in H$ lies in
$\overline{\operatorname{span}}\{\langle x,y_n\rangle x_n:n\in I\}=X_{\sigma(x)}$, where $\sigma(x):=\{n:\langle x,y_n\rangle\ne0\}$.

**Lemma 2.2.** (i) $X_J\subset Y_{I\setminus J}^\perp=\{x:\sigma(x)\subset J\}$.
(ii) The orthogonal complement of the mixed system $\{x_n\}_{n\in J}\cup\{y_n\}_{n\in I\setminus J}$ is $X_J^\perp\cap Y_{I\setminus J}^\perp=Y_{I\setminus J}^\perp\ominus X_J$. So the mixed system is complete iff $Y_{I\setminus J}^\perp=X_J$.
(iii) $(x_n)$ is hereditarily complete iff the mixed system is complete for **every** partition $I=J\sqcup(I\setminus J)$.

*Proof.* (i) holds because $\langle x_m,y_n\rangle=0$ for $m\ne n$. (ii) holds because $X_J$ is a closed subspace of $Y_{I\setminus J}^\perp$.
(iii) "$\Leftarrow$": take $J=\sigma(x)$; then $x\in Y_{I\setminus J}^\perp=X_J$. "$\Rightarrow$": if $x\in Y_{I\setminus J}^\perp$, then $\sigma(x)\subset J$, so $x\in X_{\sigma(x)}\subset X_J$; together with (i) this gives equality, and (ii) applies. ∎

For $\{e_n\}$ in $L^2(w)$ we have $\sigma(h)=\operatorname{spec}h$ by Lemma 2.1(iii). Write $E_J(w):=\overline{\operatorname{span}}_{L^2(w)}\{e_n:n\in J\}$. The precise form of "hereditary completeness" is then:

> $\{e_n\}$ is hereditarily complete in $L^2(w)$ $\iff$ every $h\in L^2(w)$ lies in $E_{\operatorname{spec}h}(w)$, the closed span of the terms $\hat h(n)e_n$ of its own Fourier series
> $\iff$ for every partition $\mathbb Z=A\sqcup B$, the system $\{e_n\}_{n\in A}\cup\{w^{-1}e_n\}_{n\in B}$ is complete in $L^2(w)$.

#### 2.2 Theorem A (one partition, one weight)

**Theorem A.** Let $w$ be admissible and $A\subset\mathbb Z$, $B=\mathbb Z\setminus A$. The following are equivalent.
- (a) $\{e_n\}_{n\in A}\cup\{w^{-1}e_n\}_{n\in B}$ is complete in $L^2(w)$.
- (b) Every $h\in L^2(w)$ with $\operatorname{spec}h\subset A$ lies in $E_A(w)$.
- (c) The only $h\in L^2(w)$ with $\operatorname{spec}h\subset A$ and $\operatorname{spec}(hw)\subset B$ is $h=0$.
- (d) $\int f\bar u\,dm=0$ whenever $f\in L^2(w)$, $u\in L^2(1/w)$, $\operatorname{spec}f\subset A$ and $\operatorname{spec}u\subset B$.

*Proof.* (a)$\iff$(b): this is Lemma 2.2(ii), because $Y_B^\perp=\{h:\hat h=0\text{ on }B\}=\{h:\operatorname{spec}h\subset A\}$.
(a)$\iff$(c): by Lemma 2.1(iii), the orthogonal complement of the mixed system is $\{h:\widehat{hw}=0\text{ on }A,\ \hat h=0\text{ on }B\}$.
(b)$\Rightarrow$(d): choose trigonometric polynomials $p_k\to f$ in $L^2(w)$ with $\operatorname{spec}p_k\subset A$. By (H4), $\int p_k\bar u=0$. By Lemma 2.1(ii), $|\int(f-p_k)\bar u|\le\|f-p_k\|_{L^2(w)}\|u\|_{L^2(1/w)}\to0$.
(d)$\Rightarrow$(c): take $f=h$ and $u=hw\in L^2(1/w)$. Then $0=\int h\,\overline{hw}=\|h\|^2_{L^2(w)}$. ∎

#### 2.3 Theorem B (the equivalence in claim (4))

**Theorem B.** $P(A)$ holds iff (a)–(d) of Theorem A hold for $A$ and **every** admissible weight $w$.

*Proof.* "$\Rightarrow$": by Lemma 2.1(i)–(ii), condition (d) is a special case of $P(A)$.
"$\Leftarrow$": let $f,g$ be as in $P(A)$ and set $w:=(1+|g|)/(1+|f|)$. This weight is admissible and puts $f\in L^2(w)$, $g\in L^2(1/w)$:
- $\int w\le\int(1+|g|)$;
- $\int w^{-1}\le\int(1+|f|)$;
- $\int|f|^2w\le\int|f|(1+|g|)$, because $|f|^2/(1+|f|)\le|f|$;
- $\int|g|^2w^{-1}\le\int|g|(1+|f|)$.

Then (d) with $u=g$ gives $\int f\bar g=0$. ∎

**Corollary B′.**
(1) The answer to W001-Q11 is "yes" iff $\{e_n\}$ is hereditarily complete in $L^2(w)$ for every admissible $w$. (Use Theorem B for all $A$ together with Lemma 2.2(iii).)
(2) For one fixed admissible $w$: hereditary completeness in $L^2(w)$ holds iff $\int f\bar u=0$ for all disjoint-spectra pairs $f\in L^2(w)$, $u\in L^2(1/w)$.
(3) $\{(f,g)\in L^1\times L^1:\ f\bar g\in L^1\}=\bigcup_{w\text{ admissible}}L^2(w)\times L^2(1/w)$.

The naive choice $w=|g|/|f|$ is not admissible in general; for instance it degenerates where $f$ or $g$ vanishes. The weight above avoids this.

#### 2.4 Theorem C (the universal statement fails)

Let $A_0:=\{0,2,4,\dots\}\cup\{-1,-3,-5,\dots\}=2\mathbb Z_{\ge0}\cup(2\mathbb Z_{<0}+1)$.

Let $b(\zeta)=(1-\zeta^2)^{-1/2}=\sum_{k\ge0}\beta_k\zeta^{2k}$ (principal branch, since $\operatorname{Re}(1-\zeta^2)>0$ on $\mathbb D$), where $\beta_k=\binom{2k}{k}4^{-k}>0$. Put
$$a(\zeta)=e^{i\pi/4}(1+\zeta)\,b(\zeta),\qquad c(\zeta)=e^{-i\pi/4}\,b(\zeta),$$
$$f(z)=a(z^2)+\bar z\,\overline{a(z^2)},\qquad g(z)=z\,c(z^2)+\bar z^{2}\,\overline{c(z^2)}\qquad(z\in\mathbb T).$$

**Theorem C.**
(i) $f,g\in L^p(\mathbb T)$ for every $p<2$.
(ii) $\operatorname{spec}f=A_0$ and $\operatorname{spec}g=\{1,5,9,\dots\}\cup\{-2,-6,-10,\dots\}\subset\mathbb Z\setminus A_0$.
(iii) $f\bar g=-1$ a.e. on $\mathbb T$.

Consequently $|f||g|=1\in L^1$, the spectra are disjoint, and $\int f\bar g\,dm=-1\ne0$. So **$P(A_0)$ fails, and W001-Q11 has a negative answer.**

*Proof.* (i) By (H5), $a,c\in H^p$ for every $p<2$. Since $z\mapsto z^2$ preserves $m$, $\int|a(z^2)|^pdm(z)=\int|a|^pdm$, and the same holds for $c$.

(ii) We have $a(z^2)=e^{i\pi/4}\sum_k\beta_k(z^{4k}+z^{4k+2})$ and $\bar z\overline{a(z^2)}=e^{-i\pi/4}\sum_k\beta_k(\bar z^{4k+1}+\bar z^{4k+3})$. Likewise $zc(z^2)=e^{-i\pi/4}\sum_k\beta_kz^{4k+1}$ and $\bar z^2\overline{c(z^2)}=e^{i\pi/4}\sum_k\beta_k\bar z^{4k+2}$. These are Fourier series of $L^1$ functions: by (H1), for $\varphi\in H^1$ the coefficients of $\varphi(z^2)$ are $\hat\varphi(j)$ at $2j$ and $0$ at odd $n$. Every $\beta_k$ is nonzero.

(iii) In $\mathbb D$: $ac=(1+\zeta)b^2=\frac1{1-\zeta}$ and $a^2=i(1+\zeta)^2b^2=i\frac{1+\zeta}{1-\zeta}$. All functions involved are continuous up to $\mathbb T\setminus\{\pm1\}$, so these identities hold there. For $\zeta\in\mathbb T\setminus\{\pm1\}$ we have $c=1/((1-\zeta)a)$ and $|a|^2=|1+\zeta|/|1-\zeta|$, hence
$$a\bar c=\frac{a}{\bar a\,\overline{(1-\zeta)}}=\frac{a^2}{|a|^2\,\overline{(1-\zeta)}}=\frac{i(1+\zeta)}{|1+\zeta|\,|1-\zeta|}.$$
Now let $z\in\mathbb T\setminus\{\pm1,\pm i\}$ and $\zeta=z^2$. Expanding the product and using $\bar z^2=\bar\zeta$ and $\bar z\zeta=z$,
$$f\bar g=(a+\bar z\bar a)(\bar z\bar c+\zeta c)=2\operatorname{Re}(\zeta ac)+2\operatorname{Re}(\bar z\,a\bar c).$$
- $2\operatorname{Re}\frac{\zeta}{1-\zeta}=\frac{2\operatorname{Re}\zeta-2}{|1-\zeta|^2}=-1$.
- $\bar z\,a\bar c=i\,\frac{\bar z+z}{|1+\zeta||1-\zeta|}\in i\mathbb R$, because $\bar z(1+z^2)=2\operatorname{Re}z$.

Hence $f\bar g=-1$. ∎

*Mechanism.* Write $f=\alpha(z^2)+\bar z\overline{\beta(z^2)}$ and $g=z\gamma(z^2)+\bar z^2\overline{\delta(z^2)}$ with $\alpha,\beta,\gamma,\delta\in H^1$ (here $\alpha=\beta=a$ and $\gamma=\delta=c$). Then
$$f\bar g=\big[\zeta\alpha\delta+\overline{\zeta\beta\gamma}\big]+\bar z\big[\alpha\bar\gamma+\zeta\bar\beta\delta\big].$$
The even part has the form $U+\bar V$ with $U,V\in\zeta H^{1/2}$: one analytic and one anti-analytic piece, coming from the two residue classes that are cut in **opposite** directions. Its mean need not vanish, e.g. $U=V=\zeta/(1-\zeta)$ gives $U+\bar V\equiv-1$. The choice of $a$ makes the odd part vanish identically.

*Numerical sanity check (evidence only).* On $2\cdot10^5$ random boundary points, $\max|f\bar g+1|\approx1.6\cdot10^{-6}$ (rounding near the singular points). Computing the Fourier coefficients of $f$ by FFT on $N$ points, the mass on $\mathbb Z\setminus A_0$ at $|n|\le50$ is $0.68\,N^{-1/2}$ for $N=2^{14},\dots,2^{22}$, which is aliasing from the $|t|^{-1/2}$ singularities. The computed mean of $f\bar g$ is $-1.000000000004$.

#### 2.5 Corollary D (an explicit weight for which hereditary completeness fails)

Let $w:=|g|=1/|f|$ (a.e.). Then $w,\,w^{-1}\in L^1$, so $w$ is admissible. Also $f\in L^2(w)$ since $\int|f|^2w=\int|f|$, and $g\in L^2(1/w)$ since $\int|g|^2/w=\int|g|$. Condition (d) of Theorem A fails for $(A_0,w)$, so:
- $f\notin E_{A_0}(w)=E_{\operatorname{spec}f}(w)$, i.e. $f$ is not in the closed span of its own Fourier terms;
- the mixed system $\{e_n\}_{A_0}\cup\{w^{-1}e_n\}_{\mathbb Z\setminus A_0}$ is incomplete, and $h:=f-P_{E_{A_0}(w)}f\ne0$ satisfies $\operatorname{spec}h\subset A_0$ and $\operatorname{spec}(hw)\subset\mathbb Z\setminus A_0$;
- **$\{e^{int}\}$ is not hereditarily complete in $L^2(w)$.**

*Consistency check.* Near $z=1$ one has $w(e^{is})\asymp s^{-1/2}$ for $s>0$ and $w\asymp|s|^{1/2}$ for $s<0$. So $\langle w\rangle_I\langle w^{-1}\rangle_I\asymp|I|^{-1}$ on $I=(-\delta,\delta)$ and $w\notin A_2$. This is as it must be: for $w\in A_2$ the Fejér means satisfy $|\sigma_Nh|\le Mh\in L^2(w)$ and $\operatorname{spec}\sigma_Nh\subset\operatorname{spec}h$, which gives hereditary completeness.

**Remark (where else $P$ fails).** By Lemmas 1.1–1.2, $P(A)$ fails for every $A$ with $A\triangle A_0$ finite, and also for $\mathbb Z\setminus A_0$, $-A_0$ and $A_0+k$.

More generally, let $A$ be eventually $q$-periodic with $q$ even and end patterns $S_\pm$ (see §3). Suppose some residue $r\in S_+\setminus S_-$ has $r+q/2\in S_-\setminus S_+$. Then $P(A)$ fails. Indeed, $f_1(z)=z^rf(z^{q/2})$ and $g_1(z)=z^rg(z^{q/2})$ satisfy $f_1\bar g_1\equiv-1$. Their spectra lie in the classes $r$ (at $+\infty$) and $r+q/2$ (at $-\infty$) for $f_1$, and $r+q/2$ (at $+\infty$) and $r$ (at $-\infty$) for $g_1$. So they are compatible with $A$ outside a finite window; then apply Lemma 1.2. For $q=2$, every non-nested pattern pair is $\{S_+,S_-\}=\{\{0\},\{1\}\}$, which gives a full dichotomy together with Theorem E: **an eventually 2-periodic $A$ satisfies $P(A)$ iff its end patterns are nested.**

### 3. Claim (5)

**Definition.** $A$ is *eventually periodic* if there are $q\ge1$ and $N\ge0$ such that $n\in A\iff n+q\in A$ for $n\ge N$, and $n\in A\iff n-q\in A$ for $n\le-N$. (Different periods at the two ends can be replaced by their lcm.) For each residue $r$ mod $q$, membership of $r+kq$ in $A$ is then constant for large $k>0$, and separately for large $-k>0$. The *end patterns* are
$S_+=\{r:\ r+kq\in A\text{ for all large }k\}$ and $S_-=\{r:\ r-kq\in A\text{ for all large }k\}$, both subsets of $\mathbb Z/q$.
The patterns are *nested* if $S_+\subseteq S_-$ or $S_-\subseteq S_+$.
"Finitely many cuts" means eventually $1$-periodic, which is always nested; e.g. $A=\{n\ge N\}$ has $S_+=\{0\}$, $S_-=\varnothing$.

**Theorem E.** If $A$ is eventually periodic with nested end patterns, then $P(A)$ holds.

*Proof.* Since $S_\pm(-A)=-S_\mp(A)$, Lemma 1.1 lets us assume $S_+\subseteq S_-$. Fix $f,g$ as in $P(A)$.

*Residue projections.* Let $\omega=e^{2\pi i/q}$ and, for $h\in L^1$, $h_r:=\frac1q\sum_{j=0}^{q-1}\omega^{-jr}h(\omega^j\,\cdot)$. Then $h_r\in L^1$, $\widehat{h_r}(n)=\hat h(n)\mathbf 1_{n\equiv r}$, and $h(\omega^jz)=\sum_r\omega^{jr}h_r(z)$ a.e.

*Averaged product.* Put $\Phi(z):=\frac1q\sum_j(f\bar g)(\omega^jz)$. Then $\Phi\in L^1$ and $\int\Phi=\int f\bar g$. Expanding $(f\bar g)(\omega^jz)=\sum_{r,s}\omega^{j(r-s)}f_r\bar g_s$ and averaging over $j$ gives $\Phi=\sum_rf_r\bar g_r$ a.e.

**Caution.** The individual products $f_r\bar g_r$ need not be integrable. Example: $q=2$, $A=\mathbb Z_{<0}$, $f=\bar z\,\overline{(1-z)^{-0.6}}$, $g=(1+z)^{-0.6}$. Here $f\bar g\in L^1$, but $4f_0\bar g_0=\bar z\,\overline{(\varphi\psi+\varphi S\psi-S\varphi\,\psi-S\varphi S\psi)}$ with $\varphi=(1-z)^{-0.6}$, $\psi=(1+z)^{-0.6}$, $S\varphi=\varphi(-z)$. This contains $(1-z)^{-1.2}$ near $z=1$, so $f_0\bar g_0\notin L^1$. Only the sum $\Phi$ may be used.

*Classes.* Choose $M\ge\max(N,1)+q$ such that every residue $r$ falls into one of three types:
- **Type I** ($r\in S_+$, hence $r\in S_-$): $(r+q\mathbb Z)\cap B\subset(-M,M)$. Then $g_r$ is a trigonometric polynomial, $f_r\bar g_r\in L^1$, and $\int f_r\bar g_r=\sum\widehat{f_r}(n)\overline{\widehat{g_r}(n)}=0$ by (H4), because $\operatorname{spec}f_r\subset A$ and $\operatorname{spec}g_r\subset B$.
- **Type III** ($r\notin S_-$, hence $r\notin S_+$): $(r+q\mathbb Z)\cap A\subset(-M,M)$. Symmetrically, $f_r$ is a trigonometric polynomial and $\int f_r\bar g_r=0$.
- **Type II** ($r\in S_-\setminus S_+$): $(r+q\mathbb Z)\cap A\cap[M,\infty)=\varnothing$ and $(r+q\mathbb Z)\cap B\cap(-\infty,-M]=\varnothing$. Split
  $p_r=\sum_{|n|<M}\widehat{f_r}(n)e_n$, $f_r^-=f_r-p_r$, $q_r=\sum_{|n|<M}\widehat{g_r}(n)e_n$, $g_r^+=g_r-q_r$.
  These are in $L^1$, with $\operatorname{spec}f_r^-\subset(-\infty,-M]$ and $\operatorname{spec}g_r^+\subset[M,\infty)$. Then
  $f_r\bar g_r=p_r\bar g_r+f_r^-\bar q_r+f_r^-\overline{g_r^+}$, and the first two terms are in $L^1$ with integral $0$ by (H4).

Nestedness is used exactly here: there is no fourth type ($A$ at $+\infty$, $B$ at $-\infty$).

*Conclusion.* $\Psi:=\sum_{r\in\mathrm{II}}f_r^-\overline{g_r^+}$ equals $\Phi$ minus a finite sum of $L^1$ functions with zero integral. So $\Psi\in L^1$ and $\int f\bar g=\int\Psi$. Apply Lemma 1.3 to $\bar\Psi=\sum_{r\in\mathrm{II}}\overline{f_r^-}\,g_r^+$ with $\varphi_r=\overline{f_r^-}$ (spectrum in $[M,\infty)$) and $\psi_r=g_r^+$ (spectrum in $[M,\infty)\subset\mathbb Z_{\ge1}$). This gives $\int\bar\Psi=0$, hence $\int f\bar g=0$. If there is no type-II class, then $\Psi=0$. ∎

**Corollary.** If $A$ has finitely many cuts (e.g. $A=\{n\ge N\}$, or any finite modification of a half-line, a finite set, or a cofinite set), then $P(A)$ holds.

**Sharpness.** Without nestedness, some classes are cut "$A$ at $-\infty$" and others "$A$ at $+\infty$". Then $\Psi$ splits into an $\overline{N^+}$ part plus an $N^+$ part, and Lemma 1.3 no longer applies. Theorem C ($q=2$, $S_+=\{0\}$, $S_-=\{1\}$) shows the failure is real, so the hypothesis cannot be dropped. Non-nested patterns with $q\ge3$ that are not covered by the half-period remark of §2.5 are **not settled** here.

### 4. Phase-1 conclusions (before reading any target file)

- **Claim (4): fully reconstructed.**
  - (4-i) "$P(A)$ for all $A$" is false: Theorem C gives an explicit pair with $f\bar g\equiv-1$. Novelty was not checked here.
  - (4-ii) The equivalence with hereditary completeness: Theorems A and B, Corollary B′. Corollary D gives an explicit admissible weight $w=|g|$ for which $\{e^{int}\}$ is not hereditarily complete.
- **Claim (5): fully reconstructed** (Theorem E). It is sharp for $q=2$.
- Points that a written proof must get right, to be checked in Phase 2:
  - (α) admissibility of the weight in Theorem B;
  - (β) minimality, which needs $w^{-1}\in L^1$, before hereditary completeness even makes sense;
  - (γ) in (5), residue-class products are **not** individually integrable;
  - (δ) nestedness must be taken with respect to a common period;
  - (ε) the passage from $N^+$ to $H^1$ needs Smirnov's theorem; $N\cap L^1\not\subset H^1$.

---

## Phase 2 — comparison (done only after Phase 1 above was written)

Files read:
- `constructor_A.md`: 48635 bytes, mtime 08:50:59 UTC, md5 `0d714963b801ac35adc7a8e16af10b6f`. This is the same version as the
  one audited in `audit_hostile.md`. Sections read in detail: §0, §1, §4 (equivalence), §5 (invariances), §6 (positive theorem);
  §2, §7–§9 skimmed.
- `audit_hostile.md`: 34986 bytes, md5 `fb47a92fb17d14c326c0106a5caba3b5`.

### Claim (4-i): the universal statement fails

- Constructor's Theorem 1 uses the same set as mine: $A_\star=A_0$. It uses the same structure as my "Mechanism" paragraph, with
  $\alpha=\beta=\gamma=\delta=\Phi=(1+\zeta)^{-1/2}$ and $\zeta=z^2$. I re-derived Theorem 1(b),(c) from my identity
  $$f\bar g=\big[\zeta\alpha\delta+\overline{\zeta\beta\gamma}\big]+\bar z\big[\alpha\bar\gamma+\zeta\bar\beta\delta\big].$$
  - The even part is $2\operatorname{Re}\frac{\zeta}{1+\zeta}=1$.
  - The odd part is $|\Phi|^2(z+\bar z)=\operatorname{sgn}\cos t$, whose mean is $0$.
  - Hence $f\bar g=1+\operatorname{sgn}\cos t$ and $\int f\bar g=1$. The spectra are $A_\star$ and $\mathbb Z\setminus A_\star$,
    since every coefficient $c_k\ne0$. This **agrees** with Theorem 1.
- My pair (Theorem C) is different. Its symbol $a=e^{i\pi/4}((1+\zeta)/(1-\zeta))^{1/2}$ is singular at both $\zeta=\pm1$, and the
  odd part vanishes identically. This gives $f\bar g\equiv-1$ on the same $A_\star$, with $\operatorname{spec}g\subsetneq\mathbb Z\setminus A_\star$.
  - So $f\bar g\equiv$ const is already possible at period $2$ (use $-g$ to get $\equiv1$).
  - This does not contradict ledger item F1, which declares only the *pure-power* period-2 ansatz [failed]. But the audit's
    sentence "For $N=2$ the analogue is Theorem 1, where $f\bar g$ … is not $\equiv1$" should be read as a statement about the
    family of Theorem G only. Optional remark for the note.
- Theorem G ($N\ge3$) and Cor 2.8 are outside claims (4)–(5) and were not re-derived.
- **Verdict (4-i): VALID** (independent counterexample; agrees with constructor Thm 1).

### Claim (4-ii): equivalence with hereditary completeness

- Prop E is my Theorem A (b) together with Theorem B. The arguments match:
  - the same weight $w=(1+|g|)/(1+|f|)$ with the same four integrability bounds;
  - the same separating functional $\Lambda(h)=\int h\bar g$;
  - the same witness $f=h$, $g=hw$ for $h\in L^2_A(w)\ominus E_A(w)$.
- Cor E1 matches my Lemma 2.1(iv), Lemma 2.2 and Corollary B′(1). Minimality via $1/w\in L^1$ is stated, which covers point (β).
  Completeness is proved by density of $C(\mathbb T)$ in $L^2(w\,dm)$ instead of my $hw\in L^1$ argument; both are correct.
- The constructor takes "every mixed system is complete" as the definition, and the audit cites the literature for its
  equivalence with Markus' definition. My Lemma 2.2(iii) proves that equivalence directly, so nothing rests on the citation.
- Cor E2 (weight $w=|\cos t|^{\frac12\operatorname{sgn}\cos t}$): I checked the four integrands $w$, $w^{-1}$, $|f|^2w$ and
  $|g|^2/w$ from Thm 1(d). All are integrable. The distance bound $\operatorname{dist}(f,E_{A_\star}(w))\ge\|g\|_{L^2(1/w)}^{-1}$
  is correct. My Corollary D gives a second explicit weight, $w=|g|=1/|f|$. Both weights fail $A_2$, as they must.
- Point (α) is satisfied: the naive weight $|g|/|f|$ is not used.
- **Verdict (4-ii): VALID.**

### Claim (5): nested end patterns imply $P(A)$

- Theorem N is my Theorem E. The mechanism is identical:
  - the twisted diagonal $T_0$ (my $\Phi$) is the only object assumed integrable;
  - the "both" and "neither" classes drop out;
  - nestedness kills one of the two Hardy parts;
  - Smirnov's theorem (via (F5), $V\in H^{1/2}\subset N^+$) gives $V\in H^1$ and $V(0)=0$.
- The constructor first passes to the normal form $A^{nf}$, using Lemma I(iv) (finite modifications). I keep the finite parts as
  trigonometric polynomials instead. The two routes are equivalent; my Lemma 1.2 is Lemma I(iv).
- Checklist:
  - (γ): products of individual classes are never assumed integrable. My counterexample in §3 shows that such an assumption would
    be a real gap.
  - (δ): one common period $N$ is used.
  - (ε): $N^+$ is used, not $N$.
- Cor N1 covers finitely many cuts ($N=1$), periodic $A$, and $2\mathbb Z_{\ge0}\cup\mathbb Z_{<0}$. This agrees with my Corollary.
- My $q=2$ dichotomy and half-period remark coincide with Cor F1(b) and F1(a); Theorem F is a further generalisation that I did
  not reconstruct.
- **Verdict (5): VALID.**

### Comparison with the hostile audit

- The audit rates claims (4) and (5) VALID with no fatal error. I agree.
- Its fixes F-1–F-4 concern NOTE wording, the branch statement and a heuristic tag. None of them affects the proofs of (4) or (5).
- I concur with F-1: the branch matters. In my Theorem C the branch question is removed by defining $a$ and $c$ through the
  positive Taylor coefficients $\beta_k$.
- F-3 (vanishing at $0$ must come from an $H^1_0$ factor) is consistent with my Lemma 1.3, which puts $\psi_j\in H^1_0$.
- I found no gap in the audited sections that the audit missed.

### Final verdicts (level 1)

| Claim | Verdict | Basis |
|---|---|---|
| (4-i) "$P(A)$ for all $A$" fails | **VALID** | Independent explicit counterexample ($f\bar g\equiv-1$ on $A_\star$); agrees with Thm 1 ($f\bar g=1+\operatorname{sgn}\cos t$). |
| (4-ii) $\forall A\,P(A)$ $\iff$ $\{e^{int}\}$ is hereditarily complete in every $L^2(w)$, $w,w^{-1}\in L^1$ (and the per-$A$ form) | **VALID** | Theorems A and B, Cor B′; same proof as Prop E / Cor E1; Cor E2 checked. |
| (5) eventually periodic $A$ with nested end patterns (in particular finitely many cuts) $\Rightarrow P(A)$ | **VALID** | Theorem E; same mechanism as Thm N; nestedness is sharp for $q=2$. |
