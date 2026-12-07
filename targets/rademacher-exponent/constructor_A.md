STATUS (2026-12-07 23:55 UTC, constructor A): COMPLETE (sections 0–6). Main claim: kappa*<=4 (Theorem A) [proved, audit pending];
missing lemma DL (section 4.4) for kappa*<=3. No code was needed (code_A/ not created).

# Constructor A — rademacher-exponent (N080 / P090-Q2)

Curated by Paata Ivanisvili

Mechanism A: bookkeeping of the logarithmic losses in the NNS proof, then replace the most expensive step. Tags as in `NOTE.md`
(**[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**, **[heuristic]**). "NNS" = Nazarov–Nishry–Sodin, St. Petersburg
Math. J. 25 (2014) 467–494, arXiv:1301.0529; section/lemma numbers refer to the TeX in `data/src/P090/`.

## 0. Summary of results

- **Theorem A [proved, audit pending].** There is an absolute constant $C$ such that for every $f\in L^2_{\tt RF}$, every random
  constant $b\in L^\infty(\Omega)$ with $\|b\|_\infty<\frac1{20}\|f\|_2$ and every measurable $E\subset Q$ with $\mu(E)>0$,
  $$\int_Q|f|^2\,d\mu\le\exp\Bigl(C\log^4\frac2{\mu(E)}\Bigr)\int_E|f-b|^2\,d\mu .$$
  Hence $\kappa^*\le4$, $\mu\{|f-b|<e^{-\lambda}\|f\|_2\}\le2e^{-c\lambda^{1/4}}$ and $\int_Q|\log|f-b||^p\,d\mu\le(Cp)^{4p}$ for
  $\|f\|_2=1$, $\|b\|_\infty<\frac1{20}$, $p\ge1$ (improving NNS Theorems 1.1, 2.1 and Corollaries 1.2, 2.2: $6\to4$).
- **The new ingredient (Lemma 2.2, dimension lemma) [proved].** For $T_E$ = compression of $1_E$ to $L^2_{\tt RF}$, the spectral
  subspace for $[0,\frac{\mu(E)}2)$ has dimension $<c_0^{-1}\log\frac{6}{\mu(E)}$ (NNS: $\lesssim\log^2\frac2{\mu(E)}$). Proof: a
  trace argument plus the lower tail of Rademacher quadratic forms (Hanson–Wright). Sharp up to the constant (Lemma 2.5).
- **Towards 3.** Everything else in the NNS scheme costs $\exp(O(\log^2\frac1\mu))$ per spreading step; the remaining loss is the
  number of steps per doubling of $\mu(E)$, which is $\asymp n\asymp\log\frac1\mu$. Missing lemma (DL, §4.4):
  $D(\mu)\le\exp(A\log^2\frac2\mu)\,D(2\mu)$; DL $\Rightarrow\kappa^*\le3$. We show the AP condition $(C_\tau)$ can be relaxed
  polynomially (Lemma 4.1 [proved]), that the naive relaxation of the choice of $\tau$ is false (§4.2 [failed]), that one step
  gains $\frac18\mu$ on single-scale sets (Lemma 4.3 [proved]), and that single-scale spreading steps cannot give DL on
  Cantor-type sets (§4.3 [heuristic]).
- **Lower bound.** Nothing new beyond the observation (F1) that functions with $\le C\log\frac1\mu$ frequencies obey exponent 2
  (§2.3 [proved]); any example with $\kappa>2$ must live in the $O(\log\frac1\mu)$-dimensional bad subspace and use infinitely
  many (or $\gg\log\frac1\mu$) frequencies.

## 1. Exponent budget of the NNS proof (re-derived)

Notation (NNS §2.1): $\Delta_s(E)=\mu((E+s)\setminus E)$; $D(\mu)$ = best constant in
$\|f\|_2^2\le D\int_E|f-b|^2$ over $\mu(E)\ge\mu$, $f\in L^2_{\tt RF}$, random constants $\|b\|_\infty<\frac1{20}\|f\|_2$; $D$ is
non-increasing. $T_E:=P_{\tt RF}M_{1_E}|_{L^2_{\tt RF}}$, so $\langle T_Eg,g\rangle=\int_E|g|^2$, $0\le T_E\le I$,
$T_E=\mu(E)I+A_E$ with $A_E(k,\ell)=\langle1_E,\phi_k\bar\phi_\ell\rangle$ for $k\ne\ell$, $A_E(k,k)=0$.

| step (NNS) | role | loss | with $n\asymp\log^2$ (NNS) | with $n\asymp\log$ (here) |
|---|---|---|---|---|
| §2.9–2.10 bad subspace | $\dim V_{E,b}\le n$ | $n=C'p^2\mu^{-1/p}$ | $\log^2$ | $\log$ (Lemma 2.2) |
| §2.11 small shifts | $f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa)$ | $\varkappa^2=\frac{4(n+1)}\mu\int_E\lvert f-b\rvert^2$ | poly | poly |
| App. A approx. spectrum | $n$ frequencies | $(Cn)^{4n}$ | $e^{\log^2\log\log}$ | $e^{\log\log\log}$ |
| App. B local approx. | error $M^n\Phi$ | $\lVert\Phi\rVert\le(Cn)^{2n}\varkappa$, $M\approx\frac{n}{\Delta}$ | | |
| App. C spreading | Turán on white intervals | $(Cn^3/\Delta^2)^{2n+1}$ | $e^{\log^3}$ | $e^{\log^2}$ |
| §2.12 choice of $\tau$ | $(C_\tau)$ by union bound | gain $\Delta/2=\frac\mu{4n}$ | | |
| §2.15 iteration | $\int_\mu^1\frac{n^2\log(1/x)}{x}dx$ | | $\log^6$ | $\log^4$ |

So $\log D(\mu)\asymp\sum_{\text{steps}}n\log\frac{n}{\Delta}$ with $\Delta\asymp\mu/n$, i.e.
$\log D(\mu)\lesssim\int_\mu^1\frac{n(x)^2\log(1/x)}{x}\,dx$ [proved for the NNS parameters in NNS §2.15; re-proved for ours in
§3.6]. The two factors $n$ are: the Turán/approximation exponent ($\approx n$ frequencies) and the number of steps per doubling
($\mu\mapsto\mu(1+\frac1{4n})$). The two remaining logarithms are $\log\frac n\Delta\approx\log\frac1\mu$ per step and the
$\log\frac1\mu$ doublings. With $n\asymp p^2\mu^{-1/p}$, $p\asymp\log\frac1\mu$: $2\cdot2+1+1=6$. The cheapest place to gain is the
dimension count, because NNS count eigenvalues of $A_E$ of **both** signs via the Hilbert–Schmidt norm, whereas only eigenvalues of
$T_E$ **below** $\frac\mu2$ matter, and the HS norm can be $\gtrsim\mu\log\frac1\mu$ because of one large positive eigenvalue
(NOTE §5).

## 2. The dimension lemma

### 2.1 Lower tail of Rademacher quadratic forms

**Theorem (Hanson–Wright inequality; Rudelson–Vershynin, Electron. Commun. Probab. 18 (2013), no. 82, Theorem 1.1).** Let
$X=(X_1,\dots,X_N)\in\mathbb R^N$ have independent components with $\mathbb EX_i=0$ and $\|X_i\|_{\psi_2}\le K$, and let $A$ be a
real $N\times N$ matrix. Then for every $t\ge0$
$$\mathbb P\{|X^{\mathsf T}AX-\mathbb EX^{\mathsf T}AX|>t\}\le2\exp\Bigl[-c\min\Bigl(\frac{t^2}{K^4\|A\|_{HS}^2},\frac{t}{K^2\|A\|}\Bigr)\Bigr],$$
with an absolute constant $c>0$. For Rademacher $X_i=\xi_i$, $K=\|\xi_1\|_{\psi_2}$ is an absolute constant.

**Lemma 2.1 [proved].** There is an absolute $c_0>0$ with the following property. Let $f_1,\dots,f_d\in L^2_{\tt RF}$ be
orthonormal and $K:=\sum_{j=1}^d|f_j|^2$ on $Q$. Then $\mu\{K\le\frac34d\}\le2e^{-c_0d}$.

*Proof.* Write $f_j=\sum_ka^j_k\phi_k$; orthonormality in $L^2_{\tt RF}$ means $\sum_ka^j_k\overline{a^{j'}_k}=\delta_{jj'}$. Let
$S_N$ be the partial-sum projection onto $\mathrm{span}\{\phi_k:|k|\le N\}$ and $K_N:=\sum_j|S_Nf_j|^2$.

*Finite $N$.* Fix $\theta\in\mathbb T$. With $B_{jk}:=a^j_ke(k\theta)$ ($1\le j\le d$, $k\in\mathbb Z$) the rows of $B$ are
orthonormal in $\ell^2(\mathbb Z)$, so $H:=B^{\mathsf T}\bar B$, $H_{k\ell}=\sum_ja^j_k\overline{a^j_\ell}e((k-\ell)\theta)$, is the
complex conjugate of the orthogonal projection $B^*B$ onto the row space; thus $H$ is an orthogonal projection of rank $d$:
$H^*=H$, $\|H\|=1$, $\|H\|_{HS}^2=\mathrm{tr}H=d$. Let $H_N=(H_{k\ell})_{|k|,|\ell|\le N}$ and $A_N:=\mathrm{Re}\,H_N$ (entrywise).
For $x\in\mathbb R^{2N+1}$,
$$\sum_j\Bigl|\sum_{|k|\le N}B_{jk}x_k\Bigr|^2=\sum_{k,\ell}H_{k\ell}x_kx_\ell=x^{\mathsf T}A_Nx,$$
because $\mathrm{Im}\,H_N$ is antisymmetric ($H_N$ is Hermitian). Hence $K_N(\cdot,\theta)=\xi^{\mathsf T}A_N\xi$ with
$\xi=(\xi_k)_{|k|\le N}$. Moreover $A_N$ is real symmetric, $\|A_N\|\le\|H_N\|\le\|H\|=1$ (for real unit $x$,
$x^{\mathsf T}A_Nx=x^*H_Nx$), $\|A_N\|_{HS}^2\le\|H_N\|_{HS}^2\le\|H\|_{HS}^2=d$, and
$\mathbb E\,\xi^{\mathsf T}A_N\xi=\mathrm{tr}A_N=\sum_j\sum_{|k|\le N}|a^j_k|^2=:d_N\le d$, independent of $\theta$. By Hanson–Wright, for
$0\le t\le d$ (so that $\min(t^2/(K^4d),t/K^2)\ge t^2/(K_1d)$ with $K_1=\max(K^4,K^2)$),
$$\mathcal P\{K_N(\cdot,\theta)\le d_N-t\}\le2\exp\bigl(-c\,t^2/(K_1d)\bigr)\qquad\text{for every }\theta,$$
and integrating over $\theta$ gives the same bound for $\mu\{K_N\le d_N-t\}$.

*Limit.* $S_Nf_j\to f_j$ in $L^2(Q)$, hence $K_N\to K$ in $L^1(Q)$ and in measure, and $d_N\to d$. For $\eta>0$,
$\{K\le\frac34d\}\subset\{K_N\le\frac34d+\eta\}\cup\{|K-K_N|>\eta\}$, so with $t_N=d_N-\frac34d-\eta$ (which is in $[0,d]$ for
large $N$ and small $\eta$)
$$\mu\{K\le\tfrac34d\}\le\liminf_{N\to\infty}2\exp\bigl(-c\,t_N^2/(K_1d)\bigr)=2\exp\bigl(-c(\tfrac d4-\eta)^2/(K_1d)\bigr).$$
Let $\eta\downarrow0$: the bound is $2e^{-c_0d}$ with $c_0=c/(16K_1)$. $\square$

*Remark.* Talagrand's convex-distance inequality applied to the convex 1-Lipschitz map $x\mapsto\|B^{(N)}x\|$ gives the same
conclusion with another absolute constant. The exponential rate is sharp up to the value of $c_0$: the projection onto
$\mathrm{span}\{(e_{2j-1}-e_{2j})/\sqrt2\}_{j\le d}$ gives $\xi^{\mathsf T}H\xi=2\,\mathrm{Bin}(d,\frac12)$ and
$\mathcal P(\xi^{\mathsf T}H\xi\le\frac34d)=e^{-(0.0316+o(1))d}$; and no bound of the form $\mathcal P(\xi^{\mathsf T}H\xi\le\epsilon d)\le e^{-c(\epsilon)d}$
with $c(\epsilon)\to\infty$ can hold, since the same example has $\mathcal P(\xi^{\mathsf T}H\xi=0)=2^{-d}$.

### 2.2 Few eigenvalues of $T_E$ below $\mu(E)/2$

**Lemma 2.2 (dimension lemma) [proved].** Let $E\subset Q$ be measurable with $\nu:=\mu(E)>0$, and let $W\subset L^2_{\tt RF}$ be a
finite-dimensional subspace such that $\int_E|g|^2<\frac\nu2\|g\|_2^2$ for every $g\in W\setminus\{0\}$. Then
$\dim W<c_0^{-1}\log\frac6\nu$. Consequently the spectral subspace $W_E:=\mathbf 1_{[0,\nu/2)}(T_E)L^2_{\tt RF}$ satisfies
$\dim W_E<c_0^{-1}\log\frac6\nu$, and $\int_E|g|^2\ge\frac\nu2\|g\|_2^2$ for all $g\in L^2_{\tt RF}\ominus W_E$.

*Proof.* Let $d=\dim W$ and $f_1,\dots,f_d$ an orthonormal basis of $W$; $K=\sum_j|f_j|^2$. Then
$\int_EK\,d\mu=\sum_j\int_E|f_j|^2<\frac{\nu d}2$. On the other hand $K\ge0$ and Lemma 2.1 give
$$\int_EK\,d\mu\ \ge\ \tfrac34d\;\mu\bigl(E\cap\{K>\tfrac34d\}\bigr)\ \ge\ \tfrac34d\,\bigl(\nu-2e^{-c_0d}\bigr).$$
So $\frac34(\nu-2e^{-c_0d})<\frac\nu2$, i.e. $2e^{-c_0d}>\frac\nu3$, i.e. $d<c_0^{-1}\log\frac6\nu$.
For $W_E$: every finite-dimensional subspace $W\subset W_E$ satisfies the hypothesis, because for $0\ne g\in W_E$ the spectral
measure $\sigma_g$ of $T_E$ is a nonzero measure on $[0,\frac\nu2)$ and $\langle T_Eg,g\rangle=\int\lambda\,d\sigma_g<\frac\nu2\sigma_g([0,\frac\nu2))=\frac\nu2\|g\|^2$.
Hence $\dim W_E<c_0^{-1}\log\frac6\nu$. For $g\perp W_E$, $\sigma_g$ lives on $[\frac\nu2,1]$, so
$\int_E|g|^2=\langle T_Eg,g\rangle\ge\frac\nu2\|g\|^2$. $\square$

**Corollary 2.3 (replaces NNS §2.10) [proved].** Let $E\subset Q$ be measurable with $\nu=\mu(E)>0$ and $b\in L^2(\Omega)$. Put
$U_{E,b}=\mathrm{span}\{P_{\tt RF}(1_Eb)\}$ and $V_{E,b}=W_E+U_{E,b}$. Then $\dim V_{E,b}\le d(\nu):=\lfloor c_0^{-1}\log\frac6\nu\rfloor+1$
and for every $g\in L^2_{\tt RF}\ominus V_{E,b}$ and every $c\in\mathbb C$:
$\int_Q|g|^2\,d\mu\le\frac2\nu\int_E|g-cb|^2\,d\mu$.

*Proof.* $\langle g,1_Ecb\rangle=\bar c\langle g,P_{\tt RF}(1_Eb)\rangle=0$, so
$\int_E|g-cb|^2=\int_E|g|^2+|c|^2\int_E|b|^2\ge\int_E|g|^2\ge\frac\nu2\|g\|^2$ by Lemma 2.2. $\square$

Comparison: NNS §2.10 give $\dim V_{E,b}\le[C'p^2\nu^{-1/p}]$ for every $p\ge1$, i.e. $\asymp\log^2\frac2\nu$ at best.

### 2.3 Two side remarks

**Lemma 2.4 ((F1): few frequencies obey exponent 2) [proved].** If $f\in L^2_{\tt RF}$ has at most $N$ nonzero coefficients and
$b$ is a random constant with $\|b\|_\infty<\frac1{20}\|f\|_2$, then for every $E$ with $\mu=\mu(E)>0$:
$\int_E|f-b|^2\ge\frac9{10}(\mu/A)^{2N+1}\|f\|_2^2$, $A$ the constant of Nazarov's $L^2$ Turán lemma (Lemma 3.3 of St. Petersburg
Math. J. 5 (1994); NOTE §3.4). In particular $(\mathrm{DI}_2)$ holds on $\{f:\#\mathrm{supp}\,\hat f\le C\log\frac2{\mu(E)}\}$.

*Proof.* For each $\omega$, $p_\omega(\theta)=f(\omega,\theta)-b(\omega)$ is an exponential polynomial of order $\le N+1$ with purely
imaginary exponents; $\int_0^1|p_\omega|^2\ge(\|f\|_2-|b(\omega)|)^2\ge\frac9{10}\|f\|_2^2$. Lemma 3.3 with $I=[0,1)$, $e=E_\omega$
gives $\int_{E_\omega}|p_\omega|^2\ge(m(E_\omega)/A)^{2N+1}\int_0^1|p_\omega|^2$ (trivial if $m(E_\omega)=0$). Integrate in $\omega$
and use Jensen for the convex $x\mapsto x^{2N+1}$: $\mathbb E\,m(E_\omega)^{2N+1}\ge\mu^{2N+1}$. $\square$

**Lemma 2.5 (Lemma 2.2 is sharp up to constants) [proved].** For $N\ge1$ let $X_N=\{\xi_1=\dots=\xi_N=1\}$, $T=[0,\frac12)$,
$E=X_N\times T$, $\nu=2^{-N-1}$. Then $\dim W_E\ge\frac N3-C\log(N+1)\ge c\log\frac1\nu-C'$.

*Proof.* For $g=\sum_{k=1}^Na_k\phi_k$, $g=p(\theta):=\sum_ka_ke(k\theta)$ on $X_N$, so $\int_E|g|^2=2^{-N}\int_T|p|^2$ and
$\frac\nu2\|g\|^2=2^{-N}\frac14\|a\|^2$. So $\dim W_E\ge\#\{\lambda<\frac14\}$ for the eigenvalues $\lambda$ of the $N\times N$
Toeplitz matrix $G=(\hat 1_T(j-k))_{j,k=1}^N$ (min-max on the subspace $\mathrm{span}\{\phi_1,\dots,\phi_N\}$). Here
$\mathrm{tr}\,G=\frac N2$ and $|\hat1_T(m)|^2=\frac1{\pi^2m^2}$ for odd $m$, $0$ for even $m\ne0$, so
$\mathrm{tr}\,G^2=\sum_{j,k}|\hat1_T(j-k)|^2=\frac N4+2\sum_{m\ \rm odd,\,0<m<N}\frac{N-m}{\pi^2m^2}\ge\frac N2-\frac{2N}{\pi^2}\sum_{m\ge N}\frac1{m^2}-\frac2{\pi^2}\sum_{m<N}\frac1m\ge\frac N2-C\log(N+1)$.
Hence $\sum_i\lambda_i(1-\lambda_i)=\mathrm{tr}G-\mathrm{tr}G^2\le C\log(N+1)$, so
$\#\{\lambda\in[\frac14,\frac34]\}\le\frac{16}3C\log(N+1)$, while $\#\{\lambda>\frac34\}\le\frac43\mathrm{tr}G=\frac{2N}3$. Therefore
$\#\{\lambda<\frac14\}\ge N-\frac{2N}3-\frac{16}3C\log(N+1)$. $\square$

So no further gain is possible in the dimension count: the bad subspace genuinely has dimension $\asymp\log\frac1\mu$ for some sets.

## 3. Proof of Theorem A ($\kappa^*\le4$)

The scheme is that of NNS §2.7–2.15; only the bad-subspace step (§2.10), the definition of $n$, the long-sections estimate and
the final summation change. Lemmas 2.1–2.3 of NNS (approximate spectrum, local approximation, spreading; Appendices A–C) are
stated and proved there for **arbitrary** $n\in\mathbb N$, $\tau>0$, $\varkappa>0$ and are used verbatim.

### 3.1 Parameters
$c_0$ is the constant of Lemma 2.1, $d(\nu)=\lfloor c_0^{-1}\log\frac6\nu\rfloor+1$ (Corollary 2.3). Put
$$C_2:=\max(c_0^{-1}+1,\ 2000),\qquad n(\nu):=\Bigl\lceil C_2\log\frac{12}{\nu}\Bigr\rceil\quad(0<\nu\le1).$$
- (P1) $n(\nu)\ge d(\nu/2)$: $C_2\log\frac{12}\nu\ge c_0^{-1}\log\frac{12}{\nu}+\log\frac{12}\nu\ge c_0^{-1}\log\frac{12}\nu+1$.
- (P2) $n(\nu)\ge80e\log\frac{n(\nu)}{2\nu}$ for $0<\nu<\frac9{10}$. Check: $L:=\log\frac{12}\nu\ge\log\frac{40}3>2.59$ and
  $C_2L\le n\le C_2L+1\le1.0002\,C_2L$, so $\log\frac n{2\nu}\le\log(1.0002C_2)+\log L+L$; the function
  $C_2L-80e(L+\log(1.0002C_2)+\log L)$ is increasing in $C_2\ge2000$ and in $L\ge2.59$ and equals $>2700$ at $(2000,2.59)$.
- (P3) $2\le n(\nu)\le2C_2\log\frac{12}\nu$, and $n(\cdot)$ is non-increasing.

### 3.2 Large sets (NNS §2.8; re-checked)
If $\mu(E)\ge\frac9{10}$ then $\int_E|f-b|^2\ge\langle T_Ef,f\rangle-2|\langle f,1_Eb\rangle|\ge(\mu(E)-\|A_E\|_{HS})\|f\|^2-2\|b\|_\infty\|f\|^2\ge(0.9-0.3-0.1)\|f\|^2$,
using $\|A_E\|_{HS}^2\le\mu(E)-\mu(E)^2\le0.09$. So $D(\nu)\le2$ for $\nu\ge\frac9{10}$.

### 3.3 Small shifts (NNS §2.11, with Corollary 2.3)
**Lemma 3.1 [proved].** Let $\mu=\mu(E)\in(0,1)$, $b\in L^\infty(\Omega)$, $n=n(\mu)$, and let $\tau>0$ satisfy
$(C_\tau)$: $\mu(\bigcap_{k=0}^n(E-kt))\ge\frac12\mu$ for all $t\in(0,\tau]$. Then for every $t\in(0,\tau]$ there is a unit
vector $(\alpha_k)_{k=0}^n\in\mathbb C^{n+1}$ with $\|\sum_k\alpha_kf_{kt}\|_2^2\le\frac{4(n+1)}\mu\int_E|f-b|^2$. Hence
$f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa,L^2(\Omega))$ for every $\varkappa^2>\frac{4(n+1)}{\mu}\int_E|f-b|^2$.

*Proof.* $E'=\bigcap_{k\le n}(E-kt)$ has $\mu(E')\ge\frac\mu2$, so by Corollary 2.3 and (P1),
$\dim V_{E',b}\le d(\mu(E'))\le d(\mu/2)\le n$. The map $(\alpha_k)\mapsto P_{V_{E',b}}\sum_k\alpha_kf_{kt}$, $\mathbb C^{n+1}\to V_{E',b}$, has
a nonzero kernel; normalize. Each $f_{kt}=\sum_ja_je(jkt)\phi_j\in L^2_{\tt RF}$, so $g=\sum_k\alpha_kf_{kt}\perp V_{E',b}$ and
Corollary 2.3 (with $c=\sum_k\alpha_k$), Cauchy–Schwarz and $E'\subset E-kt$ give
$\|g\|^2\le\frac{2}{\mu(E')}\int_{E'}|\sum_k\alpha_k(f_{kt}-b)|^2\le\frac4\mu\sum_{k=0}^n\int_{E-kt}|f_{kt}-b|^2=\frac{4(n+1)}\mu\int_E|f-b|^2$
(the last equality: substitute $\theta\mapsto\theta-kt$; $b$ does not depend on $\theta$). $\square$

(The strict inequality in the definition of $\mathrm{Exp}_{\tt loc}$ is why $\varkappa^2$ is taken slightly larger; letting it
decrease to the bound at the end is harmless because all later estimates are continuous in $\varkappa$.)

### 3.4 Spreading (source: NNS Lemma 2.3, proof in Appendix C)
**NNS Lemma 2.3.** *Suppose $g\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa,L^2(\Omega))$ and $E\subset Q$ has positive measure. There
exists $\widetilde E\supset E$ with $\mu(\widetilde E)\ge\mu(E)+\frac12\Delta_{n\tau}(E)$ such that for each $b\in L^2(\Omega)$,*
$$\int_{\widetilde E}|g-b|^2\,d\mu\le\Bigl(\frac{C_6n^3}{\Delta_{n\tau}^2(E)}\Bigr)^{2n+1}\Bigl(\int_E|g-b|^2\,d\mu+\varkappa^2\Bigr).$$
Hypotheses used in its proof: NNS Lemma 2.1 ($\mathrm{Exp}_{\tt loc}\Rightarrow$ approximate spectrum $\Lambda_g$ of $n$ points with
loss $(Cn)^{4n}$), NNS Lemma 2.2 (local approximation on intervals of length $M\tau$, $\frac1{M\tau}\in\mathbb N$, error
$M^n\Phi$, $\|\Phi\|_2\le(Cn)^{2n}\varkappa$), Nazarov's $L^2$ Turán lemma for $p^J-b$ (order $\le n+1$) on $\omega$-white
intervals, and the choice $\gamma=\Delta/8$, $M\in[\frac{8n}\Delta,\frac{16n}\Delta]$ (or $M=\frac1\tau$). Nothing depends on how
$n$ was produced. (Implicitly $\Delta_{n\tau}(E)>0$.)

### 3.5 One step under $(C_E)$
**Lemma 3.2 [proved].** Let $0<\mu=\mu(E)<\frac9{10}$, $n=n(\mu)$, and suppose $\max_t\Delta_t(E)\ge\frac\mu{2n}$. Then there
is $\widetilde E\supset E$ with $\mu(\widetilde E)\ge\mu+\frac{\mu}{4n}$ and
$\int_{\widetilde E}|f-b|^2\le L_1(\mu)\int_E|f-b|^2$, where
$L_1(\mu):=\bigl(\frac{4C_6n^5}{\mu^2}\bigr)^{2n+1}\bigl(1+\frac{4(n+1)}\mu\bigr)$ and $\log L_1(\mu)\le C_7\log^2\frac{12}\mu$.

*Proof.* $s\mapsto\Delta_s(E)=\mu(E)-\langle1_E,1_{E+s}\rangle$ is continuous with $\Delta_0=0$; let $s_0>0$ be the least $s$ with
$\Delta_s(E)=\frac\mu{2n}$ and $\tau=s_0/n$. For $t\in(0,\tau]$ and $1\le k\le n$ we have $kt\le s_0$, hence
$\Delta_{kt}(E)\le\frac\mu{2n}$, and (NNS §2.12) $\mu(\bigcap_{k=0}^n(E-kt))\ge\mu-\sum_{k=1}^n\mu(E\setminus(E-kt))=\mu-\sum_{k=1}^n\Delta_{kt}(E)\ge\frac\mu2$.
So Lemma 3.1 applies; NNS Lemma 2.3 with $\Delta_{n\tau}(E)=\frac\mu{2n}$ gives the set $\widetilde E$ and the constant
$(4C_6n^5/\mu^2)^{2n+1}(1+\frac{4(n+1)}\mu)$ (after letting $\varkappa^2\downarrow\frac{4(n+1)}\mu\int_E|f-b|^2$). Finally, by (P3),
$\log L_1\le(4C_2\log\frac{12}\mu+1)\bigl(\log(4C_6)+5\log(2C_2\log\frac{12}\mu)+2\log\frac1\mu\bigr)+\log\frac{4n+5}{\mu}\le C_7\log^2\frac{12}\mu$. $\square$

### 3.6 Long sections (NNS §2.13–2.14 with the new $n$)
**Lemma 3.3 (sub-Gaussian bound) [proved].** For $f\in L^2_{\tt RF}$ and measurable $F\subset Q$ with $\mu(F)\le\epsilon\le e^{-1}$:
$\int_F|f|^2\le2e\,\epsilon\log\frac1\epsilon\,\|f\|_2^2$.

*Proof.* Khintchine in Bonami's hypercontractive form ($\|\sum u_k\xi_k\|_q\le\sqrt{q-1}\|u\|_2\le\sqrt q\|u\|_2$ for real $u$, $q\ge2$) and Minkowski in
$L^{q/2}$ for $|\sum c_k\xi_k|^2=(\sum\mathrm{Re}\,c_k\xi_k)^2+(\sum\mathrm{Im}\,c_k\xi_k)^2$ give
$\|f(\cdot,\theta)\|_{L^q(\Omega)}^2\le q\|f\|_2^2$ for every $\theta$, hence $\|f\|_{L^q(Q)}^2\le q\|f\|_2^2$. Hölder with exponent
$s=\log\frac1\epsilon\ge1$: $\int_F|f|^2\le\mu(F)^{1-\frac1s}\|f\|_{2s}^2\le\epsilon^{1-\frac1s}\,2s\|f\|_2^2=2e\,\epsilon\log\frac1\epsilon\|f\|_2^2$. $\square$

**Lemma 3.4 [proved].** Let $0<\mu=\mu(E)<\frac9{10}$, $n=n(\mu)$, and suppose $\Delta_t(E)<\frac\mu{2n}$ for all $t$. Then
$\int_Q|f|^2\le\frac3\mu\int_E|f-b|^2$.

*Proof.* NNS §2.13 (unchanged; only $n\ge2$ is used): $\Omega_1:=\{m(E_\omega)>1-\frac1n\}$ satisfies
$\frac\mu2<\mathcal P(\Omega_1)\le\frac n{n-1}\mu\le2\mu$. Let $F=\{(\omega,\theta):\omega\in\Omega_1,\theta\notin E_\omega\}$, so
$\mu(F)\le\frac1n\mathcal P(\Omega_1)\le\frac{2\mu}n=:\epsilon\le e^{-1}$ (as $n\ge C_2\log\frac{40}3>5000$). As in NNS §2.14,
$\int_E|f-b|^2\ge(\mathrm I)-2\int_F|f|^2-2\int_F|b|^2$ with $(\mathrm I)=\int_{\Omega_1}\int_{\mathbb T}|f-b|^2\ge(1-\frac1{20})^2\|f\|^2\mathcal P(\Omega_1)\ge\frac9{20}\mu\|f\|^2$
(for each $\omega$, $\|f(\omega,\cdot)\|_{L^2(\mathbb T)}=\|f\|_2$). Next $2\int_F|b|^2\le\frac{4\mu}n\cdot\frac{\|f\|^2}{400}\le\frac\mu{100}\|f\|^2$, and by
Lemma 3.3 and (P2), $2\int_F|f|^2\le4e\frac{2\mu}n\log\frac n{2\mu}\|f\|^2\le\frac\mu{10}\|f\|^2$. Total:
$\int_E|f-b|^2\ge(0.45-0.1-0.01)\mu\|f\|^2\ge\frac\mu3\|f\|^2$. $\square$

### 3.7 The recursion
Let $\psi(x)=x+\frac{x}{4n(x)}$ (non-decreasing, $x<\psi(x)\le\frac54x$) and
$\widetilde L(\nu):=\max\bigl(\frac3\nu,\sup_{\nu\le x<9/10}L_1(x)\bigr)$, so $\log\widetilde L(\nu)\le C_8\log^2\frac{12}\nu$ (each
$L_1(x)$ obeys the bound of Lemma 3.2, which is decreasing in $x$).

**Claim.** For $0<\nu<\frac9{10}$: $D(\nu)\le\widetilde L(\nu)\,D(\min(\psi(\nu),\frac9{10}))$.
*Proof.* Let $\mu(E)=x\ge\nu$, $f$, $b$ admissible. If $x\ge\frac9{10}$ the ratio $\|f\|^2/\int_E|f-b|^2$ is $\le2$. Otherwise either
Lemma 3.4 applies (ratio $\le\frac3x\le\widetilde L(\nu)$) or Lemma 3.2 gives $\widetilde E$ with
$\mu(\widetilde E)\ge\psi(x)\ge\psi(\nu)$ and ratio $\le L_1(x)D(\mu(\widetilde E))\le\widetilde L(\nu)D(\min(\psi(\nu),\frac9{10}))$. Since
$D\ge1$ and $\widetilde L\ge1$ the three cases combine. $\square$

Iterate: $\mu_0=\nu$, $\mu_{k+1}=\psi(\mu_k)$, $s$ = first index with $\mu_s\ge\frac9{10}$ (finite, since $\mu_{k+1}\ge\mu_k(1+\frac1{4n(\nu)})$). Then
$$\log D(\nu)\le\log2+C_8\sum_{k<s}\log^2\frac{12}{\mu_k}.$$
For $k<s$: $1=\frac{4n(\mu_k)}{\mu_k}(\mu_{k+1}-\mu_k)$, and for $x\in[\mu_k,\mu_{k+1}]$ we have $x\le\frac54\mu_k$ and
$\log\frac{12}{\mu_k}\le\log\frac{12}x+\log\frac54\le2\log\frac{12}x$ (as $x\le\frac54\cdot\frac9{10}<1.13$ gives $\log\frac{12}x>2$). With
(P3), $\log^2\frac{12}{\mu_k}\le\frac{8C_2\log^3(12/\mu_k)}{\mu_k}(\mu_{k+1}-\mu_k)\le80C_2\int_{\mu_k}^{\mu_{k+1}}\frac{\log^3(12/x)}{x}dx$. Summing,
$$\sum_{k<s}\log^2\frac{12}{\mu_k}\le80C_2\int_\nu^{1.13}\frac{\log^3(12/x)}{x}\,dx\le20C_2\log^4\frac{12}\nu .$$
Hence $\log D(\nu)\le\log2+20C_2C_8\log^4\frac{12}\nu\le C\log^4\frac2\nu$ (as $\log\frac{12}\nu\le(1+\frac{\log6}{\log2})\log\frac2\nu$).
With $b=0$ this is $(\mathrm{DI}_4)$. $\blacksquare$

### 3.8 Corollaries [proved, given Theorem A]
For $\|f\|_2=1$, $\|b\|_\infty<\frac1{20}$, $0<t<1$: $E=\{|f-b|<t\}$ gives
$1\le e^{C\log^4(2/\mu(E))}t^2\mu(E)$, so $\mu\{|f-b|<t\}\le2\exp(-(\frac{2\log(1/t)}C)^{1/4})$. Then
$\int_{\{|f-b|<1\}}\log^p\frac1{|f-b|}\le\int_0^\infty p\lambda^{p-1}2e^{-c\lambda^{1/4}}d\lambda=2c^{-4p}\,p\,\Gamma(4p)\cdot4\le(Cp)^{4p}$,
and $\int_{\{|f-b|\ge1\}}\log^p|f-b|\le\int|f-b|^{2}\cdot\sup_{u\ge1}\frac{\log^pu}{u^2}\le(Cp)^{p}$. So
$\int_Q|\log|f-b||^p\,d\mu\le(Cp)^{4p}$; NNS Theorem 1.3 (Kahane's question) and the zero-counting applications go through
unchanged with the better exponent.

## 4. Towards $\kappa^*\le3$: what is left, and the missing lemma

After §3 every spreading step costs $\exp(O(\log^2\frac1\mu))$ and gains only $\frac{\mu}{4n}$, $n\asymp\log\frac1\mu$; so one doubling
of $\mu(E)$ costs $\exp(O(\log^3\frac1\mu))$ and the $\log\frac1\mu$ doublings give $\log^4$. The gain $\frac\mu{4n}$ is forced by
the union bound used to verify $(C_\tau)$.

### 4.1 $(C_\tau)$ can be relaxed polynomially
**Lemma 4.1 [proved].** Let $A\ge1$, $0<\mu=\mu(E)<1$, $n\ge n_A(\mu):=\lceil AC_2\log\frac{12}\mu\rceil$, and suppose
$\mu(\bigcap_{k=0}^n(E-kt))\ge\frac12\mu^A$ for all $t\in(0,\tau]$. Then $f\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa)$ for every
$\varkappa^2>\frac{4(n+1)}{\mu^A}\int_E|f-b|^2$, and if $\Delta:=\Delta_{n\tau}(E)\ge\mu^{A}$ the set $\widetilde E$ of NNS Lemma 2.3
satisfies $\mu(\widetilde E)\ge\mu+\frac\Delta2$ and $\int_{\widetilde E}|f-b|^2\le\exp(C_AA^2\log^2\frac{12}\mu)\int_E|f-b|^2$.

*Proof.* $\dim V_{E',b}\le d(\frac12\mu^A)\le c_0^{-1}(\log12+A\log\frac1\mu)+1\le AC_2\log\frac{12}\mu\le n$; then the proof of
Lemma 3.1 verbatim (with $\mu(E')\ge\frac12\mu^A$). NNS Lemma 2.3 gives the constant
$(C_6n^3\Delta^{-2})^{2n+1}(1+4(n+1)\mu^{-A})$, whose logarithm is $\le C_AA^2\log^2\frac{12}\mu$ when $n\le2AC_2\log\frac{12}\mu$
and $\Delta\ge\mu^A$ (for larger admissible $n$ use $n=n_A(\mu)$). $\square$

So the AP condition only has to hold with a polynomially small proportion; the length of the progression may be any fixed
multiple of $\log\frac1\mu$. What is needed is a $\tau$ for which progressions of step $t\le\tau$ are not too rare **and** the
gain $\Delta_{n\tau}(E)$ (or the actual gain $\mu(W\cap E^c)$ of the white intervals) is a constant fraction of $\mu$.

### 4.2 The naive choice of $\tau$ fails [failed]
One would like: "if $\Delta_s(E)\le\eta\mu$ for all $s\le n\tau$ ($\eta$ a small constant) then
$\mu(\bigcap_{k\le n}(E-kt))\ge\frac12\mu^A$ for $t\le\tau$" (in the random model, a progression of length $n$ survives holes of
density $\eta$ with probability $\approx(1-\eta)^n=\mu^{O(\eta C_2)}$). This is false:

**Example 4.2 [proved].** Let $n\ge9$, $\eta\in(\frac4n,\frac12]$, $q\in\mathbb N$, $G=\{\theta\in\mathbb T:\{q\theta\}\ge\frac\eta2\}$,
$\Omega_1$ an event of probability $\pi$, $E=\Omega_1\times G$, so $\mu=\pi(1-\frac\eta2)$. Then (a) $\Delta_s(E)\le\frac{\pi\eta}2\le\eta\mu$
for **all** $s$; (b) $\bigcap_{k=0}^n(E-kt)=\emptyset$ whenever $\{qt\}\in[\frac2n,\frac\eta2)$; in particular every $\tau$ for
which the relaxed condition of Lemma 4.1 holds satisfies $\tau<\frac2{nq}$.
*Proof.* (a) $(G+s)\setminus G\subset\mathbb T\setminus G$, which has measure $\frac\eta2$; and $1-\frac\eta2\ge\frac12$. (b) With
$\alpha=\{qt\}$ and $x_0=\{q\theta\}$, $\theta+kt\in G$ iff $\{x_0+k\alpha\}\ge\frac\eta2$. The real progression $x_0+k\alpha$,
$0\le k\le n$, has step $\alpha<\frac\eta2$ and spans $[x_0,x_0+n\alpha]\supset[x_0,x_0+2]\supset[j,j+\frac\eta2)$ with
$j=\lceil x_0\rceil$; an interval of length $\frac\eta2>\alpha$ inside the span contains a point of the progression, whose
fractional part lies in $[0,\frac\eta2)$. $\square$

For $\eta=\frac5n$ these sets are not "long sections" in the NNS sense ($m(E_\omega)=1-\frac{5}{2n}<1-\frac1n$), every spreading
step gains $\le\frac12\sup_s\Delta_s(E)\le\frac{5\mu}{2n}$ in the NNS bound, and the relaxed $(C_\tau)$ does not help. (Here two
steps suffice: filling the holes produces $\Omega_1\times\mathbb T$, for which the ratio is $\le\frac{1.2}{\pi}$.) So "every
step gains $c\mu$" is false for single-scale steps; any improvement must account for several steps at once.

### 4.3 Cantor-type sets defeat single-scale steps [heuristic]
Take $E=\Omega_1\times G$, $G=\bigcap_{j=1}^JG_j$, $G_j=\{\theta:\{q_j\theta\}\ge\epsilon\}$, $q_j\mid q_{j+1}$,
$q_{j+1}/q_j$ astronomically large, $m(G)\approx(1-\epsilon)^J$, with $\frac{K\log n}n\le\epsilon\le\frac12$. For a step at
scale $\tau$: if $n\tau\gg q_J^{-1}$ then for all but a small proportion of $t\in(\frac\tau2,\tau)$ the $(n+1)$-progressions are
killed by the level-$J$ holes (as in Example 4.2, plus equidistribution of $\{kq_Jt\}$ for typical $t$), so the relaxed $(C_\tau)$
forces $n\tau\lesssim q_J^{-1}$; then the white intervals have length $M\tau\lesssim\frac{q_J^{-1}}{\epsilon\mu}\ll q_{J-1}^{-1}$
and the step fills (at most) the level-$J$ holes: $\mu(\widetilde E)\lesssim(1-\epsilon)^{-1}\mu(E)$. Reaching
$\Omega_1\times\mathbb T$ takes $\approx\epsilon^{-1}\log\frac1{m(G)}$ steps, each costing at least
$M^{2n}\ge\exp(2n\log\frac1{\epsilon\mu})$ (the local-approximation error of NNS Lemma 2.2). With $\epsilon\asymp\frac{\log n}n$,
$m(G)=\sqrt\mu$: total $\exp(c\,n^2\log^2\frac1\mu/\log n)=\exp(c\log^4\frac1\mu/\log\log\frac1\mu)$.
*Conclusion (heuristic):* the NNS step (one shift scale $\tau$, white intervals at scale $\approx n\tau/\Delta$) cannot by
itself give $\kappa<4$ up to $\log\log$ factors; a proof of $\kappa^*\le3$ needs a step that spreads across many scales at once,
or a per-step cost $\exp(O(n))$ rather than $\exp(O(n\log\frac1\mu))$ on dense white intervals. This does **not** suggest that
such $E$ are extremal for the inequality itself (for these sets the true loss is unknown).

### 4.4 The missing lemma
**Lemma DL (doubling at cost $e^{O(\log^2)}$) [open].** There are absolute $A,c>0$ such that for every $E$ with
$\mu=\mu(E)\le\frac9{10}$ and all admissible $f,b$ there is $\widetilde E\supset E$ with $\mu(\widetilde E)\ge\min((1+c)\mu,\frac9{10})$
and $\int_{\widetilde E}|f-b|^2\le\exp(A\log^2\frac2\mu)\int_E|f-b|^2$ (or, alternatively, $\|f\|^2\le\frac C\mu\int_E|f-b|^2$).

- **DL $\Rightarrow\kappa^*\le3$ [proved].** $D(\mu)\le e^{A\log^2(2/\mu)}D((1+c)\mu)$; iterating $\le\frac{\log(1/\mu)}{\log(1+c)}+1$
  times gives $\log D(\mu)\le\frac{A}{\log(1+c)}\log^3\frac2\mu+O(\log^2\frac2\mu)$. Weaker version: a gain $\ge\mu n^{-\alpha}$ per
  step at cost $e^{O(\log^2)}$ gives $\kappa^*\le3+\alpha$ (same summation as §3.7 with $n^{1+\alpha}$ in place of $n^2$).
- **Evidence for DL.** (i) It holds with $\widetilde E=Q$ for $f$ with $\le C\log\frac2\mu$ frequencies (Lemma 2.4). (ii) It holds
  for *single-scale* sets (Lemma 4.3 below), in one step. (iii) For Gaussian coefficients the analogous statement holds trivially
  (polynomial loss, NOTE §3.5). (iv) The extremal example of NNS §4 satisfies even polynomial-cost doubling: replacing the arc
  $T_N$ by the concentric arc of double length multiplies $\int_{E}|f_N|^2$ by at most $2^{4N+1}=\mu(E_N)^{-O(1)}$ (for arcs
  $[-s,s]$, $s\le\frac18$: $\int_0^{2s}\sin^{4N}2\pi\theta\,d\theta=2\int_0^s\sin^{4N}4\pi u\,du\le2^{4N+1}\int_0^s\sin^{4N}2\pi u\,du$
  since $\sin4\pi u\le2\sin2\pi u$), and once $s\ge\frac18$ or the arc is $\mathbb T$ the remaining ratios are $e^{O(N)}$ [proved].
- **Evidence against the current tools:** §4.2–§4.3; DL needs a genuinely multi-scale spreading lemma.

**Lemma 4.3 (single-scale sets) [proved].** Suppose there is $\ell\in(0,\frac14]$ such that for a.e. $\omega$, $E_\omega$ is a finite
union of closed arcs of lengths in $[\ell,2\ell]$ with mutual gaps $\ge\ell$, and $0<\mu=\mu(E)<\frac9{10}$. Then there is
$\widetilde E\supset E$ with $\mu(\widetilde E)\ge\frac98\mu$ and $\int_{\widetilde E}|f-b|^2\le\exp(C\log^2\frac{12}\mu)\int_E|f-b|^2$.
*Proof.* $n=n(\mu)$, $\tau=\frac\ell{2n}$. For $t\le\tau$, each arc $I$ of $E_\omega$ contains $\{x:[x,x+nt]\subset I\}$, of measure
$|I|-nt\ge\frac{|I|}2$, so $(C_\tau)$ holds. For each arc $I=[a,a+L]$ the interval $(a+L,a+L+\frac\ell2]$ lies in
$(E_\omega+\frac\ell2)\setminus E_\omega$ (the gap after $I$ is $\ge\ell$), and these intervals are disjoint; with $N_\omega$ arcs,
$m(E_\omega)\le2\ell N_\omega$, hence $\Delta_{n\tau}(E)=\Delta_{\ell/2}(E)\ge\mathbb E\,N_\omega\frac\ell2\ge\frac\mu4$. Lemma 3.1 and
NNS Lemma 2.3 give $\mu(\widetilde E)\ge\mu+\frac\mu8$ and the constant $(16C_6n^3\mu^{-2})^{2n+1}(1+\frac{4(n+1)}\mu)$. $\square$

(Single-scale structure is not preserved by the step, which is why Lemma 4.3 does not iterate.)

### 4.5 What $\kappa^*=2$ would need [heuristic]
A polynomial-cost doubling $D(\mu)\le(2/\mu)^AD(2\mu)$ would give $\log D(\mu)\le A\sum_j\log\frac{2}{2^j\mu}\approx\frac A{2\log2}\log^2\frac1\mu$,
i.e. $\kappa^*=2$, and it is consistent with the extremal example (item (iv) above). Inside the NNS scheme each step costs at least
$(C/\gamma)^{2n+1}M^{2n}$ with $\gamma\approx\Delta\lesssim\mu$, i.e. $e^{\Omega(n\log(1/\mu))}$ with $n\asymp\log\frac1\mu$ (and
$n\gtrsim\log\frac1\mu$ is forced by Lemma 2.5). So $\kappa^*=2$ is out of reach of Turán-type arguments at density $\approx\mu$; it
would need spreading only into regions where $E$ has density $\ge c$ (Turán loss $C^n=\mu^{-O(1)}$) together with an
approximation error $M^{O(n)}$ with $M=O(1)$, or an argument specific to Rademacher signs.

## 5. Lower bound; spectral form of the $b=0$ problem
No improvement of $\kappa^*\ge2$. For $b=0$ the problem is spectral: $\inf_{f\ne0}\int_E|f|^2/\|f\|^2=\lambda_{\min}(E):=\min\operatorname{spec}T_E$,
and (DI$_\kappa$) says $\lambda_{\min}(E)\ge\exp(-C\log^\kappa\frac2{\mu(E)})$. Since $W_E$ is a spectral subspace of the
self-adjoint $T_E$, for $f=f_1+f_2$ with $f_1\in W_E$, $f_2\perp W_E$ the cross terms vanish and
$\int_E|f|^2=\langle T_Ef_1,f_1\rangle+\langle T_Ef_2,f_2\rangle\ge\frac\mu2\|f_2\|^2$ [proved]. So a near-extremal $f$
($\int_E|f|^2\le\delta\|f\|^2$) lies within $\sqrt{2\delta/\mu}\,\|f\|$ of $W_E$ ($\dim W_E<c_0^{-1}\log\frac6\mu$, Lemma 2.2), and
by Lemma 2.4 it cannot have $\le\frac{c\log(1/\delta)}{\log(2/\mu)}$ frequencies [proved]. Any example beating $\kappa=2$ must therefore
use $\gg\log\frac1\mu$ frequencies; the natural candidates are the bottom eigenvectors of $T_E$ for multi-scale (Cantor-type)
$E$ as in §4.3. We have not computed their eigenvalues (a truncated computation of $\lambda_{\min}(T_E)$ over frequencies
$|k|\le K$ and finitely many signs is a possible numerical experiment for a later role).

## 6. Notes for killer / auditor / blind reconstruction
- Crucial new lemma: Lemma 2.1 (Hanson–Wright lower tail, uniform in $\theta$, passage to infinite series) and Lemma 2.2 (trace
  argument). Check: $\int_EK\ge\frac34d\,(\mu(E)-\mu\{K\le\frac34d\})$ needs only $K\ge0$; $\mathrm{tr}A_N=d_N$ independent of
  $\theta$; $\|A_N\|_{HS}^2\le d$.
- Theorem A uses NNS Lemmas 2.1–2.3 (Appendices A–C) as black boxes; they are stated for arbitrary $n,\tau,\varkappa$. Please check
  that no hidden relation between $n$ and $\mu(E)$ is used there (I found none: Appendix C uses only $\Delta=\Delta_{n\tau}(E)$,
  $\gamma=\Delta/8$, $M\in[\frac{8n}\Delta,\frac{16n}\Delta]$ or $M=\frac1\tau$).
- Long sections (Lemma 3.4) is where $n\gtrsim\log\frac n\mu$ is needed; (P2) is a numerical check with $C_2\ge2000$.
- The summation in §3.7 replaces NNS's $p^5\mu^{-2/p}\log\frac p\mu$ by $\int_\mu^1\frac{n(x)^2\log(12/x)}{x}dx$ with $n(x)\asymp\log\frac{12}x$.
- Novelty: the openness check (NOTE §3.6) found no improvement of 6 in print; the literature agent should still check whether
  $\kappa\le4$ (or the dimension lemma) appears in later work citing NNS.
