Curated by Paata Ivanisvili

# N150 (P038-Q1): one method for both Beurling–Malliavin theorems

Constructor A. Started 23:05 PT, 21 December 2026, as a continuation of N151 (same source, same method). Time and md5 of the final version: see `MAIN_READY.txt`.

**Status: PROVED.** Question of the source: find an approach to the admissibility problem that suits both the positive majorants of Theorem BM1 and the majorants $\chi_{\mathbb R\setminus\Lambda}$, $\Lambda$ discrete, of the hard half of Theorem BM2; in the literature BM2 always passes
through BM1 or the multiplier theorem. Here both classes, and their products $e^{-\Omega}\chi_{\mathbb R\setminus\Lambda}$, are treated by the two steps used for N151: (1) an explicit sum of logarithmic caps on dyadic cells of regularized size, whose Hilbert transform is controlled from below;
(2) a one-sided test, with $f=e^{F+ihF}$. In particular the hard half of BM2 (Theorem 1) gets a direct real-variable proof that uses neither BM1 nor the multiplier theorem. The condition has the same form in both classes: *the maximal heavy cells form a short family*. For positive
majorants this condition is also necessary (Theorem 3), which gives a description of full admissibility directly in terms of $\Omega$. **Not claimed:** the statements of Theorems 1 and 2 are classical (Beurling–Malliavin); the easy half of BM2 is not treated (only a remark); the necessity
part of Theorem 3 uses classical facts about zeros and logarithmic integrals of band-limited functions; the equivalence "multipliers exist iff there is a suitable one-sided majorant" is due to Koosis.

**[R1]** denotes the report `targets/beurling-malliavin-real-variable/constructor_A.md` (md5 4c347a17a64c7c11d5eeb56123bdc0cb). Its Section 3 (facts on $H$ and $h$, Lemmas 1, 2, Theorem C) and some formulas of Section 4 are used below; the statements are repeated here.

---

## 1. Claims

**Notation** (as in [R1]). $dP=\frac{dx}{\pi(1+x^2)}$; $P_\varepsilon(s)=\frac\varepsilon{\pi(s^2+\varepsilon^2)}$; $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$, the spectrum of $f\in L^2(\mathbb R)$ is $\operatorname{supp}\hat f$. If the spectrum is compact, $f$ is a.e. equal to a $C^\infty$ function, and this
representative is always meant. $H$ is the Hilbert transform on $L^2$, $Hf(x)=\frac1\pi\mathrm{p.v.}\int\frac{f(t)}{x-t}dt$, and $hf(x)=\frac1\pi\mathrm{p.v.}\int f(t)\big(\frac1{x-t}+\frac t{1+t^2}\big)dt$ for $f\in L^1(P)\cap L^2_{loc}$. For $\Omega\ge0$: $\omega=e^{-\Omega}$,
$\omega_\varepsilon=e^{-P_\varepsilon*\Omega}$, $L(\Omega)=\int\Omega\,dP$, $E(k)=\iint\big(\frac{k(x)-k(y)}{x-y}\big)^2dx\,dy$. A function $\omega\ge0$ on $\mathbb R$ is *$\sigma$-admissible* if there is $f\in L^2$, $f\ne0$, with spectrum in $[0,\sigma]$ and $|f|\le\omega$ a.e., and *fully admissible* if this holds for every $\sigma>0$.

*Multisets.* $\Lambda$ is a locally finite multiset of real numbers; $\#(\Lambda\cap I)$ counts multiplicities; $n_\Lambda$ is a right-continuous nondecreasing step function whose jump at $\lambda$ is the multiplicity of $\lambda$; $dn_\Lambda=\sum_{\lambda\in\Lambda}\delta_\lambda$. "$f$ vanishes on $\Lambda$" means: at every
$\lambda\in\Lambda$, $f$ vanishes to order at least the multiplicity of $\lambda$.

*Short families, density.* A countable family of pairwise disjoint bounded intervals $I$ is *short* if $\sum\frac{|I|^2}{1+\operatorname{dist}(0,I)^2}<\infty$, otherwise *long*. The (exterior) Beurling–Malliavin density $D^*(\Lambda)\in[0,\infty]$ is the supremum of the $d\ge0$ for which there is a long family with
$\#(\Lambda\cap I)\ge d|I|$ for all its members. (In the notation of [MNH, §3.3], $\mathrm{BM}(\Lambda)=\frac12D^*(\Lambda)$, and $\psi\in PW_{2\pi r}$ has spectrum in $[-r,r]$, of length $2r$; e.g. $D^*(\mathbb Z)=1$.)

*Cells.* Blocks are $J=[2^j,2^{j+1})$ and $J=[-2^{j+1},-2^j)$, $j\ge0$; cells of $J$ are the intervals obtained by repeated halving ($J$ included).

> **Theorem 1 (hard half of BM2).** Let $D^*(\Lambda)<\sigma<\infty$ and $M\ge1$. There is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ and $|f(x)|\le C(1+|x|)^{-M}$, that vanishes on $\Lambda$.
>
> **Theorem 2 (both classes together).** Let $D^*(\Lambda)<\sigma<\infty$, $M\ge1$, and let $\Omega\ge0$ be measurable with $L(\Omega)<\infty$.
> (a) If $\Omega$ is Lipschitz, there is $f$ as in Theorem 1 with, in addition, $|f(x)|\le(1+|x|)^{-M}e^{-\Omega(x)}$ on $\mathbb R$. So $e^{-\Omega}\chi_{\mathbb R\setminus\Lambda}$ is $\sigma$-admissible for every $\sigma>D^*(\Lambda)$.
> (b) If $E(\Omega/x)<\infty$ and $1\le q<\infty$, there is $f$ as in Theorem 1 with, in addition, $\int|f|^p\omega^{-p}dx<\infty$ for $1\le p\le q$ and $|f|\le C_\varepsilon\omega_\varepsilon$ a.e. for every $\varepsilon>0$.
> ($\Lambda=\emptyset$ gives Theorem BM1 and the energy theorem; $\Omega=0$ gives Theorem 1.)
>
> **Theorem 3 (criterion for positive majorants).** For a bounded interval $I$ and a bounded measurable $g:I\to[0,\infty)$ let
> $$m_I(g)=\inf\Big\{\mu(\bar I):\ \mu\ge0\text{ a measure on }\bar I,\ \int_{\bar I}\log\frac{4|I|}{|x-t|}\,d\mu(t)\ge g(x)\ \text{for a.e. }x\in I\Big\}.$$
> Let $\Omega\ge0$, $L(\Omega)<\infty$, and let $\Omega^\flat$ be the function equal to $\int_n^{n+1}\Omega$ on $[n,n+1)$, $n\in\mathbb Z$. For $\delta>0$ let $\mathcal A_\delta$ be the family of the maximal cells $c$ of blocks with $|c|\ge1$ and $m_c(\Omega^\flat)\ge\delta|c|$. The following are equivalent:
> (1) $\omega_\varepsilon$ is fully admissible for some $\varepsilon>0$; (2) $\omega_\varepsilon$ is fully admissible for every $\varepsilon>0$; (3) for every $\delta>0$ the family $\mathcal A_\delta$ is short.
> If, moreover, $\Omega$ satisfies the local regularity condition
> (LR) there are $\alpha\ge1$, $b\ge0$, $l>0$ such that every $x\in\mathbb R$ lies in an interval $J_x$ of length $l$ with $\Omega(x)\le\alpha\,\Omega(y)+b$ for a.e. $y\in J_x$,
> then (1)–(3) are equivalent to: (4) $\omega=e^{-\Omega}$ is fully admissible.

The two steps are the following theorems.

> **Theorem 4 (test with prescribed zeros).** Let $u\ge0$, $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$, $\eta\ge0$, and suppose that $hu(x)+\eta x-\pi n_\Lambda(x)$ coincides a.e. with a nondecreasing function. Let $\sigma>\eta/\pi$, $M\ge1$. There is $f\in L^2(\mathbb R)$, $|f|>0$ a.e., with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$, such that
> (a) for every $\varepsilon>0$: $|f(x)|\le C_\varepsilon(1+|x|)^{-M}e^{-P_\varepsilon*u(x)}$ a.e.; (b) $\int|f|^pe^{p\theta u}(1+|x|)^Mdx<\infty$ for all $p\ge1$, $\theta\in[0,1]$ with $p\theta<1$.
>
> **Theorem 5 (majorant for prescribed zeros).** Let $D^*(\Lambda)<\sigma'<\infty$. There is an explicit $u\ge0$ in $L^1(P)\cap L^2_{loc}(\mathbb R)$ such that $hu(x)+\pi\sigma'x-\pi n_\Lambda(x)$ coincides a.e. with a nondecreasing function.

**Tools.** Theorems 1, 2, 4, 5 and the implications (3)⇒(2) and (3)⇒(4) of Theorem 3 use only the tools of [R1, Section 1] ($L^2$ theory of $H$, Vitali's covering lemma, elementary real analysis). The implications (1)⇒(3), (4)⇒(1) use the classical facts (F) of Section 8.3.
$C,C',c$ are absolute positive constants unless a dependence is shown.

## 2. Claim ledger

| # | Claim | Status | Where |
|---|---|---|---|
| 1 | Theorem 4 | [proved], given [R1, Theorem C and its proof] | 4 |
| 2 | Lemma 1 (kernel), Lemma 2 (scale function) | [proved] | 5 |
| 3 | Theorem 5 | [proved] | 6 |
| 4 | Theorem 1 | [proved] from 4 and 5 | 7 |
| 5 | Theorem 2 | [proved] from 4, 5 and [R1, Theorem B] | 7 |
| 6 | Theorem 3, (3)⇒(2), (3)⇒(4) | [proved] | 8.2 |
| 7 | Theorem 3, (1)⇒(3), (4)⇒(1) | [proved], given the classical facts (F) | 8.3 |
| 8 | Remark on the easy half of BM2 | [sketch], known | 8.4 |
| 9 | Sanity checks of Theorem 4 (periodic model) and of $S/(\pi d)$ in Section 6 | [numerical], not used | 4, 6 |

## 3. What is used from [R1]

For $\phi\in C_c^\infty(\mathbb R)$, $|D|\phi:=(H\phi)'$; $\big||D|\phi(x)\big|\le C_\phi(1+x^2)^{-1}$.

**(3.1)** ([R1, (H2)]) Let $u\in L^1(P)\cap L^2_{loc}$. If $\mu$ is a positive Radon measure, $\eta\in\mathbb R$ and $\int u|D|\phi\,dx=\int\phi\,d\mu-\eta\int\phi\,dx$ for all $\phi\in C_c^\infty$, then $hu+\eta x$ coincides a.e. with a nondecreasing function with derivative $\mu$; the converse also holds.

**(3.2)** ([R1, (H6)]) $\Phi(x)=\chi(x)\log\frac4{|x|}$, $\chi\in C_c^\infty(-2,2)$ even, $0\le\chi\le1$, $\chi=1$ on $[-1,1]$; there is $\rho$ with $\big(H(\Phi_r*m)\big)'=\pi m-\rho_r*m$ for bounded $m$ with compact support, $\Phi_r=\Phi(\cdot/r)$, $\rho_r=\frac1r\rho(\cdot/r)$, $|\rho(x)|\le C(1+x^2)^{-1}$; $\rho=-H(g_1+g_2)$ with $g_1+g_2\in C^\infty$, all derivatives in $L^2$, and
$\rho(x)=\frac1\pi\int\frac{\Phi(t)}{(x-t)^2}dt$ for $|x|\ge3$.

**(3.3)** ([R1, Lemma 1]) If $hu+\eta x$ is a.e. nondecreasing with derivative $\mu$, then $u(x)\ge P_\varepsilon*u(x)-\eta\varepsilon+\frac1\pi\int_0^\varepsilon\mu((x-r,x+r))\frac{dr}r$ at every Lebesgue point of $u$, $\varepsilon>0$.

**(3.4)** ([R1, Theorem B and (4.11)]) If $\Omega\ge0$, $\int_{|x|\ge1}\Omega x^{-2}<\infty$ and either $\Omega$ is Lipschitz or $E(\Omega/x)<\infty$, then for every $\eta_1>0$ there is a continuous $\Omega_1\ge0$ in $L^1(P)$ with $(h\Omega_1)'\ge-\eta_1$ a.e. that majorizes the averages of $\Omega$ over the cells of a partition $\mathcal L$ of $\{x<-2^N\}\cup\{x\ge2^N\}$ into arbitrarily small cells
(precise statement in [R1]).

**(3.5)** ([R1, (4.4)–(4.7)]) Let $\mathcal A$ be a family of disjoint intervals $c$ with centres $x_c$, finitely many longer than any given number, and $\ell(x)=\max_c|c|\big(1+\frac{|x-x_c|}{|c|}\big)^{-3/2}$. Then $\ell$ is $\frac32$-Lipschitz, $\int\ell\le4\sum|c|^2$, and $\int_{\mathbb R}\frac{\ell(t)}{\ell(t)^2+(x-t)^2}dt\le C$ for all $x$. If $\mathcal A$ consists of cells $c$ of a block $J$ with
$|c|\le2^{-6}|J|$, and $\tau$ is the family of maximal cells $a$ of $J$ with $|a|\le4\inf_a\ell$, then $\tau$ is a finite partition of $J$, every $c\in\mathcal A$ is contained in some $a\in\tau$, $|a|\le2^{-4}|J|$, $\sum_{a\in\tau}|a|^2\le16\sum_c|c|^2$ and $\sum_{a\in\tau}\frac{|a|^2}{|a|^2+(x-x_a)^2}\le C$ for all $x\in\mathbb R$.

## 4. Proof of Theorem 4

The proof is that of [R1, Theorem C]; we list the changes. Let $\mu$ be the derivative of $hu+\eta x$. By hypothesis $\mu=\pi\,dn_\Lambda+\mu^\sharp$ with $\mu^\sharp\ge0$. With $A_0,K$ and $\gamma_K=\log(x^2+K^2)$ as there, $u_0=u+A_0\gamma_K$ and
$$\mu_0=\pi\,dn_\Lambda+\mu',\qquad\mu'=\mu^\sharp+\Big(\pi\sigma-\eta-\frac{2A_0K}{x^2+K^2}\Big)dx\ge0,$$
$hu_0+\pi\sigma x$ is a.e. equal to $\varphi=\pi n_\Lambda+\varphi'$ with $\varphi'$ nondecreasing, right-continuous, with derivative $\mu'$. Define now
$$n(x)=n_\Lambda(x)+\lfloor\varphi'(x)/\pi\rfloor,\qquad s=\varphi-\pi n-\tfrac\pi2=\varphi'-\pi\lfloor\varphi'/\pi\rfloor-\tfrac\pi2\in[-\tfrac\pi2,\tfrac\pi2),\qquad F=-u_0-hs,\quad f=e^{F+ihF}.$$
* $n$ is integer valued, so $hF=\pi\sigma x-\pi n-\frac\pi2-c$ as in [R1, (3.9)], and [R1, Step 4] (spectrum in $[0,\sigma]$) is unchanged.
* For all but countably many $r$, $s(x+r)-s(x-r)\le\mu'((x-r,x+r))$. So [R1, Step 2] gives
$$-hs(x)\le\frac1\pi\int_0^1\min\{\pi,\mu'((x-r,x+r))\}\frac{dr}r+C_3\log(2+|x|)\quad\text{a.e.}\tag{4.1}$$
 Since $\mu'\le\mu_0$, [R1, (3.11)] holds as well, and Steps 3 and 5 of [R1] (parts (a) and (b)) are unchanged.
* *Zeros.* By (3.3) for $u_0$ (with $\pi\sigma$, $\mu_0$, $\varepsilon=1$), $P_1*u_0\ge0$ and (4.1), for a.e. $x$
$$F(x)\le\pi\sigma-\frac1\pi\int_0^1\big(\pi\,dn_\Lambda+\mu'\big)((x-r,x+r))\frac{dr}r+\frac1\pi\int_0^1\min\{\pi,\mu'((x-r,x+r))\}\frac{dr}r+C_3\log(2+|x|)\le\pi\sigma+C_3\log(2+|x|)-\int_0^1\#\big(\Lambda\cap(x-r,x+r)\big)\frac{dr}r .$$
 If $\lambda\in\Lambda$ has multiplicity $k$ and $|x-\lambda|<1$, the last integral is $\ge k\log\frac1{|x-\lambda|}$. So $|f(x)|\le C_\lambda|x-\lambda|^k$ for a.e. $x$ near $\lambda$, hence for all such $x$ by continuity, and $f$ vanishes at $\lambda$ to order $\ge k$. ∎

*Numerical illustration* (not used; `code_A/check_test_periodic.py`): in the periodic model ($T=64$, $\sigma T=64$, $u$ a sum of 0–34 periodic logarithmic singularities, some of them clustered, some prescribed as zeros) the function $f$ had relative energy $<10^{-6}$ outside the band $[0,\sigma]$ (discretization error), vanished at the prescribed points,
and $\max(F+P_\varepsilon*u)\le1.6$ for $\varepsilon=1,0.3,0.1,0.03$.

## 5. The kernel and the scale function

**Lemma 1.** (i) $\rho\in C^\infty$, $\int\rho=\pi$, $|\rho'(x)|\le C(1+|x|)^{-3}$. (ii) For $r>0$, $y\in\mathbb R$: $|\rho_r(y)|\le\frac{Cr}{r^2+y^2}$, $|\partial_y\rho_r(y)|\le\frac{Cr}{(r+|y|)^3}$, $|\partial_r\rho_r(y)|\le\frac C{r^2+y^2}$. (iii) For $\phi\in C_c^\infty$, $t\in\mathbb R$, $r>0$: $\int\Phi\big(\frac{x-t}r\big)|D|\phi(x)\,dx=\pi\phi(t)-\int\rho_r(x-t)\phi(x)\,dx$.

*Proof.* (i) $\rho=-H(g_1+g_2)$ and all its derivatives are in $L^2$, so $\rho\in C^\infty$ with bounded derivatives; for $|x|\ge3$, $\rho'(x)=-\frac2\pi\int\frac{\Phi(t)}{(x-t)^3}dt=O(|x|^{-3})$. Let $\psi$ be a mollifier. By (3.2), $(H(\Phi*\psi))'=\pi\psi-\rho*\psi$; $H(\Phi*\psi)(x)\to0$ as $|x|\to\infty$, so integration gives $\int\rho=\pi$.
(ii) follows from (i), since $\partial_r\rho_r(y)=-r^{-2}(\rho(z)+z\rho'(z))$, $z=y/r$. (iii) By (3.2) and $\int v|D|\phi=-\int hv\,\phi'$ for $v=\Phi_r*m$, $\int(\Phi_r*m)|D|\phi=\int(\pi m-\rho_r*m)\phi$. Take $m=\psi_\tau(\cdot-t)$, $\tau\to0$. ∎

**Lemma 2 (scale function).** Let $0<\varepsilon_1\le\frac1{16}$, $0\le\theta\le\frac{\varepsilon_1}4$, and let $\mathcal C$ be a countable family of bounded intervals $c$ with centres $x_c\ne0$, $|c|\le\theta|x_c|$ and $\Sigma=\sum_c|c|^2x_c^{-2}<\infty$. Put
$$A_c(x)=2|c|\Big(1+\varepsilon_1\frac{|x-x_c|}{|c|}\Big)^{-3/2},\quad B_c(x)=\min\Big\{1,\frac{x^2}{x_c^2}\Big\}\text{ if }xx_c>0,\ B_c(x)=0\text{ if }xx_c\le0,\quad\ell_*=\sup_cA_cB_c,\quad\ell=\max\{1,\ell_*\}$$
($\ell_*=0$ if $\mathcal C=\emptyset$), and $\delta=35\varepsilon_1^{-3/2}\Sigma$. Then
(ℓ1) $1\le\ell(x)\le\max\{1,2\theta|x|\}$ and $|\ell(x)-\ell(t)|\le4\varepsilon_1|x-t|$;
(ℓ2) $\int\ell_*(x)x^{-2}dx\le\delta$;
(ℓ3) $\int_{|x-t|>K\ell(x)}\frac{\ell(t)}{(x-t)^2}dt\le C(K^{-2/5}+\delta)$ for $x\in\mathbb R$, $K\ge1$;
(ℓ4) $\ell\ge|c|$ on $\{|x-x_c|\le\frac32|c|\}$ for every $c\in\mathcal C$.

*Proof.* (ℓ1) $A_cB_c(x)\le2\theta|x_c|\min\{1,x^2/x_c^2\}\le2\theta|x|$. On $\{xx_c>0\}$: $|A_c'|\le3\varepsilon_1$, $0\le A_c\le2|c|$, $0\le B_c\le1$, $|B_c'|\le2/|x_c|$; $A_cB_c$ is continuous, hence Lipschitz with constant $3\varepsilon_1+4|c|/|x_c|\le3\varepsilon_1+4\theta\le4\varepsilon_1$.
(ℓ2) $\ell_*\le\sum_cA_cB_c$. On $\{|x|\ge\frac12|x_c|\}$: $\int A_cx^{-2}\le\frac4{x_c^2}\int A_c=\frac{32|c|^2}{\varepsilon_1x_c^2}$. On $\{0<|x|<\frac12|x_c|\}$: $|x-x_c|\ge\frac12|x_c|$, so $A_c\le2|c|\big(\frac{2|c|}{\varepsilon_1|x_c|}\big)^{3/2}$, and $\int B_cx^{-2}=\frac1{2|x_c|}$ there; the product is $\le2^{3/2}\varepsilon_1^{-3/2}\frac{|c|^2}{x_c^2}$. Sum over $c$.
(ℓ3) Since $\ell\le1+\ell_*$ and $\int_{|x-t|>K\ell(x)}(x-t)^{-2}dt\le\frac2K$, consider $\ell_*$. If $xt\le0$, or $|t|>2|x|$, or $|t|<\frac12|x|$, then $|x-t|\ge\frac12|t|$, and by (ℓ2) this part is $\le4\delta$. Let $xt>0$, $\frac12|x|\le|t|\le2|x|$, $D=|x-t|>K\ell(x)$. Choose $c$ with $A_cB_c(t)\ge\frac12\ell_*(t)$. Then $B_c(x)\ge\frac14B_c(t)$. With $\lambda=\frac12A_c(t)=|c|Y^{-3/2}$,
$Y=1+\varepsilon_1\frac{|t-x_c|}{|c|}$, and $\lambda\le|c|$,
$$\tfrac12A_c(x)\ge|c|\Big(Y+\frac{\varepsilon_1D}{|c|}\Big)^{-3/2}\ge2^{-3/2}\min\{\lambda,|c|^{5/2}D^{-3/2}\}\ge2^{-3/2}\min\{\lambda,\lambda^{5/2}D^{-3/2}\},$$
so $A_c(x)\ge\frac18\min\{A_c(t),A_c(t)^{5/2}D^{-3/2}\}$, and since $B_c(t)\le1$, $\ell(x)\ge A_cB_c(x)\ge\frac1{32}\min\{y,y^{5/2}D^{-3/2}\}$ with $y=A_cB_c(t)$. As $\ell(x)<D$, this gives $\ell_*(t)\le2y\le64\,\ell(x)^{2/5}D^{3/5}$. So this part is $\le128\,\ell(x)^{2/5}\int_{K\ell(x)}^\infty D^{-7/5}dD=320K^{-2/5}$.
(ℓ4) There $xx_c>0$, $A_c\ge2|c|(1+\frac3{32})^{-3/2}$ and $B_c\ge(1-\frac32\theta)^2\ge(1-\frac3{128})^2$; the product is $\ge1.6|c|$. ∎

## 6. Proof of Theorem 5

Choose $d>0$ and $\varepsilon>0$ with $D^*(\Lambda)<d$ and $d+2\varepsilon\le\sigma'$. Let $L\ge8$ be a number that depends only on $d$ and $\varepsilon$ and is fixed after (6.6); put $K=L^4$, $\varepsilon_1=L^{-6}$, so that $\varepsilon_1KL=L^{-1}$.

**Step 1 (heavy cells are short).** Call a cell $I$ of a block *heavy* if $\#(\Lambda\cap I)>d|I|$. For $N\ge0$ let $\mathcal C_N$ be the family of the maximal heavy cells of all blocks $J$ with $|J|\ge2^N$. Its members are disjoint and $\#(\Lambda\cap c)\ge d|c|$. Since $d>D^*(\Lambda)$, $\mathcal C_0$ is not long, i.e. it is short. If $c\subseteq J$, then
$1\le|J|\le\operatorname{dist}(0,c)\le|x_c|$, so $|c|^2x_c^{-2}\le2|c|^2/(1+\operatorname{dist}(0,c)^2)$ and
$$\Sigma_N:=\sum_{c\in\mathcal C_N}\frac{|c|^2}{x_c^2}\to0\qquad(N\to\infty).$$
Fix $N$ such that $2^N\ge4L$, $\theta:=\Sigma_N^{1/2}\le\min\{\frac{\varepsilon_1}4,\frac1{8L}\}$ and $\delta:=35\varepsilon_1^{-3/2}\Sigma_N\le L^{-2}$. Then $|c|\le\theta|x_c|$ for $c\in\mathcal C_N$. Let $\ell$ be the function of Lemma 2 for $\mathcal C=\mathcal C_N$.

**Step 2 (regularized cells).** For a block $J$ with $|J|\ge2^N$ let $\tau_J$ be the family of maximal cells $a$ of $J$ with $|a|\le4\inf_a\ell$, and $\tau=\bigcup_J\tau_J$. As $\ell\ge1$, $\tau_J$ is a finite partition of $J$. By (ℓ1) $4\inf_J\ell\le4\max\{1,2\theta|J|\}<|J|$, so $a\ne J$, and the parent $\hat a\subseteq J$ satisfies $2|a|=|\hat a|>4\inf_{\hat a}\ell$. By (ℓ1),
$$\tfrac14|a|\le\ell\le\tfrac12|a|+4\varepsilon_1\cdot2|a|\le|a|\quad\text{on }a\in\tau.\tag{6.1}$$
*Moreover*
$$\#(\Lambda\cap a)\le d|a|\qquad(a\in\tau).\tag{6.2}$$
Let $\lambda\in\Lambda\cap a$, $a\in\tau_J$. Cells $I\ni\lambda$ with $d|I|<1$ are heavy, so $\lambda$ lies in a maximal heavy cell $c\in\mathcal C_N$, $c\subseteq J$; $|c|\le\theta|x_c|\le2\theta|J|<|J|$, so $c$ has a parent $\hat c\subseteq J$, which lies in $\{|x-x_c|\le\frac32|c|\}$. By (ℓ4) $4\inf_{\hat c}\ell\ge4|c|>|\hat c|$. So $\hat c$ is contained in a member of $\tau_J$, which must be $a$ (both contain $\lambda$). Thus $a\supsetneq c$, and $a$ is not heavy by maximality of $c$.

**Step 3 (definition of $u$).** Let $\nu$ be the positive measure
$$\nu=d\,dx\ \text{ on }[-2^N,2^N),\qquad\nu=\sum_{\lambda\in\Lambda\cap a}\delta_\lambda+\Big(d-\frac{\#(\Lambda\cap a)}{|a|}\Big)dx\ \text{ on }a\in\tau .$$
It is positive by (6.2), $\nu(a)=d|a|$ for $a\in\tau$, and $\nu\ge\sum_{\lambda\in\Lambda\setminus\Lambda_0}\delta_\lambda$, $\Lambda_0:=\Lambda\cap[-2^N,2^N)$ (a finite multiset). Let $r(t)=L\ell(t)$ and
$$u_1(x)=\int_{\mathbb R}\Phi\Big(\frac{x-t}{r(t)}\Big)d\nu(t)\ge0,\qquad S(x)=\int_{\mathbb R}\rho_{r(t)}(x-t)\,d\nu(t).\tag{6.3}$$
*Comparison.* If $w\ge0$ and $\sup_aw\le B\inf_aw$ for every $a\in\tau$ that meets a set $W$, then
$$\int_Ww\,d\nu\le Bd\int_{W'}w\,dt,\qquad W'=W\cup\bigcup\{a\in\tau:a\cap W\ne\emptyset\}.\tag{6.4}$$

**Step 4 (the neutralizing charges have density $\approx\pi d$).** *Claim:* $\int|\rho_{r(t)}(x-t)|d\nu(t)<\infty$ and
$$|S(x)-\pi d|\le C_6\frac dL\qquad(x\in\mathbb R),\tag{6.5}$$
with an absolute constant $C_6$. Fix $x$ and put $\ell_x=\ell(x)$, $r=L\ell_x$, $R=KL\ell_x=Kr$, $N_x=\{t:|x-t|\le R\}$.

(i) For $t\in N_x$, $|\ell(t)-\ell_x|\le4\varepsilon_1R=\frac4L\ell_x\le\frac12\ell_x$. So $a\in\tau$ with $a\cap N_x\ne\emptyset$ has $|a|\le4\cdot\frac32\ell_x\le r$.
(ii) Let $a\in\tau$, $a\not\subset N_x$, and let $D_{\min},D_{\max}$ be the minimum and maximum of $|x-t|$ over $\bar a$. Then $D_{\max}>KL\ell_x$ and $|a|\le4\inf_a\ell\le4\ell_x+16\varepsilon_1D_{\min}$, so $D_{\max}\le D_{\min}+|a|\le2D_{\min}+\frac4{KL}D_{\max}$ and $D_{\max}\le3D_{\min}$.

Since $\int\rho_r=\pi$,
$$S(x)-\pi d=\underbrace{\int_{N_x}[\rho_{r(t)}-\rho_r](x-t)d\nu(t)}_{T_1}+\underbrace{\int_{N_x^c}\rho_{r(t)}(x-t)d\nu(t)}_{T_2}-\underbrace{\int_{N_x^c}\rho_r(x-t)d\nu(t)}_{T_3}+\underbrace{\int_{\mathbb R}\rho_r(x-t)(d\nu(t)-d\,dt)}_{T_4}.$$

* $T_1$: by (i), $|r(t)-r|\le\frac4Lr\le\frac12r$ on $N_x$; by Lemma 1(ii) the integrand is $\le\frac CL\frac r{r^2+(x-t)^2}$. By (i) this function varies on cells meeting $N_x$ at most by an absolute factor. So $|T_1|\le\frac{Cd}L\int\frac{r\,dt}{r^2+(x-t)^2}=\frac{C'd}L$.
* $T_2$: $|\rho_{r(t)}(x-t)|\le\frac{CL\ell(t)}{(x-t)^2}$. By (6.1) and (ii) this function varies on cells not contained in $N_x$ at most by the factor $36C$, and these cells lie in $\{|x-t|\ge R/3\}$. By (6.4) and (ℓ3) with $KL/3$ in place of $K$, $|T_2|\le CLd\big((KL)^{-2/5}+\delta\big)\le CLd(L^{-2}+L^{-2})=\frac{C'd}L$.
* $T_3$: in the same way $|T_3|\le Crd\int_{|x-t|\ge R/3}\frac{dt}{(x-t)^2}\le\frac{Cd}K\le\frac{Cd}L$.
* $T_4$: on $[-2^N,2^N)$ the measure $\nu-d\,dt$ vanishes, and $(\nu-d\,dt)(a)=0$ for $a\in\tau$. If $a\cap N_x\ne\emptyset$, then by Lemma 1(ii) and (i), with $t_a\in a$,
$$\Big|\int_a\rho_r(x-t)(d\nu-d\,dt)\Big|=\Big|\int_a[\rho_r(x-t)-\rho_r(x-t_a)](d\nu-d\,dt)\Big|\le2d|a|\cdot|a|\sup_{t\in a}\frac{Cr}{(r+|x-t|)^3}\le C'd\,\ell_x\int_a\frac{r\,dt}{(r+|x-t|)^3};$$
 the sum over these cells is $\le Cd\,\ell_x/r=Cd/L$. The other cells contribute at most $\int_{N_x^c}|\rho_r(x-t)|(d\nu+d\,dt)\le\frac{Cd}L$, as for $T_3$.

This proves (6.5); the same bounds, with absolute values, give the convergence. Now fix
$$L=\max\{8,C_6d/(\pi\varepsilon)\},\quad\text{so that }S\le\pi(d+\varepsilon)\text{ on }\mathbb R.\tag{6.6}$$

**Step 5 (integrability).** For $|t|\ge4L$: $r(t)\le\max\{L,2\theta L|t|\}\le\frac14|t|$, so $\Phi\big(\frac{x-t}{r(t)}\big)\ne0$ only for $|x|\ge\frac12|t|$, and $\int\Phi\big(\frac{x-t}{r(t)}\big)dP(x)\le\frac{C r(t)}{t^2}$; for $|t|<4L$ it is $\le Cr(t)$. Since $2^N\ge4L$, the part $|t|<4L$ of $\nu$ is $d\,dt$. By (6.1), (6.4) (on $a\subset J$, $t^2$ varies by a factor $\le4$)
and (ℓ2),
$$\int u_1dP\le CL\,d\int_{|t|<4L}\ell(t)dt+CL\int_{|t|\ge4L}\frac{\ell(t)}{t^2}d\nu(t)\le C_L+CLd\int_{|t|\ge4L}\frac{1+\ell_*(t)}{t^2}dt<\infty .$$
If $|x|\le T$ and $\Phi\big(\frac{x-t}{r(t)}\big)\ne0$, then $|t|\le T+2r(t)\le T+2L+\frac12|t|$, so $|t|\le2T+4L$; on $[-T,T]$ $u_1$ is therefore a finite sum of functions $\Phi(\frac{x-\lambda}{r(\lambda)})$ plus a bounded function, and $u_1\in L^2_{loc}$.

**Step 6 (conclusion).** Let $\phi\in C_c^\infty$. By Lemma 1(iii) and Fubini's theorem (justified by $u_1\in L^1(P)$, $\big||D|\phi\big|\le C_\phi(1+x^2)^{-1}$, and by the absolute convergence in Step 4), $\int u_1|D|\phi=\pi\int\phi\,d\nu-\int\phi S\,dx$. For the finite multiset $\Lambda_0$ put $u_2=\sum_{\lambda\in\Lambda_0}\Phi\big(\frac{x-\lambda}{R_0}\big)$ with $R_0$ so large that
$S_2:=\sum_{\lambda\in\Lambda_0}\rho_{R_0}(x-\lambda)\le\pi\varepsilon$; then $\int u_2|D|\phi=\pi\sum_{\Lambda_0}\phi(\lambda)-\int\phi S_2$. Let $u=u_1+u_2\ge0$ and $\eta=\pi(d+2\varepsilon)\le\pi\sigma'$. Then
$$\int u|D|\phi\,dx+\eta\int\phi\,dx=\int\phi\,d\mu,\qquad\mu=\pi\nu+\pi\sum_{\lambda\in\Lambda_0}\delta_\lambda+(\eta-S-S_2)dx\ \ge\ \pi\,dn_\Lambda .$$
By (3.1), $hu+\eta x$ is a.e. nondecreasing with derivative $\mu$, and so is $hu+\eta x-\pi n_\Lambda$. Adding $(\pi\sigma'-\eta)x$ gives Theorem 5. ∎

*Numerical illustration* (not used; `code_A/check_density.py`): for a random $\Lambda$ with clusters on a window of length $2^{15}$ and $L=8$, $S/(\pi d)$ was in $[0.65,1.31]$, $[0.81,1.12]$, $[0.90,1.02]$ for $\varepsilon_1=0.01,0.003,0.001$.

## 7. Proofs of Theorems 1 and 2

**Theorem 1.** Choose $\sigma'\in(D^*(\Lambda),\sigma)$, let $u$ be the function of Theorem 5 and $f$ that of Theorem 4 with $\eta=\pi\sigma'$. By (a) with $\varepsilon=1$ and $u\ge0$, $|f|\le C(1+|x|)^{-M}$. ∎

**Theorem 2.** Choose $\sigma'\in(D^*(\Lambda),\sigma)$ and $\eta_2>0$ with $\pi\sigma'+\eta_2<\pi\sigma$. Let $u_\Lambda$ be the function of Theorem 5 and $\Omega_1$ a majorant from (3.4) with $(h\Omega_1)'\ge-\eta_1$. For $A\ge1$ with $A\eta_1\le\eta_2$ put $u=u_\Lambda+A\Omega_1$. Then $hu+(\pi\sigma'+\eta_2)x-\pi n_\Lambda$ is a.e. nondecreasing, and Theorem 4 applies with $\eta=\pi\sigma'+\eta_2$.
Let $f$ be the resulting function; it vanishes on $\Lambda$ and $|f|\le C(1+|x|)^{-M'}$, where $M'$ is at our disposal.
(a) Take $A=1$ and the cells of $\mathcal L$ of length $\le\frac12$. As in [R1, 4.4]: with $L_0$ the Lipschitz constant, $\Omega\le\Omega_1+B$ on $\mathbb R$, and $\Omega-P_1*\Omega\le\frac{2L_0}\pi\log(2+|x|)+C_\Omega$. Since $u\ge\Omega_1$, Theorem 4(a) with $\varepsilon=1$ and $M'=M+1+\frac{2L_0}\pi$ gives $|f|\le C(1+|x|)^{-M'}e^{-P_1*\Omega_1}\le C'(1+|x|)^{-M}e^{-\Omega}$; divide by $C'$.
(b) Take $A=2q+1$ and $\Omega_1$, $\mathcal L$ as in [R1, 4.3]. The argument there uses only $u\ge A\Omega_1$, Theorem 4(a), (b) and the properties of $\Omega_1$ and $\mathcal L$, and gives both claims. ∎

## 8. The criterion for positive majorants

### 8.1. Properties of $m_I$

(m1) $m_I(g)\le m_I(\tilde g)$ if $g\le\tilde g$ a.e.; $m_I(\alpha g)=\alpha m_I(g)$, $\alpha\ge0$; $m_I(g)\le\sup g/\log4$ (the kernel is $\ge\log4$).
(m2) $\frac1{|I|}\int_Ig\le C\,m_I(g)$, since $\sup_{t\in\bar I}\frac1{|I|}\int_I\log\frac{4|I|}{|x-t|}dx\le\log4+1+\log2$.
(m3) If $I'$ is a half of $I$, then $m_{I'}(g)\le2m_I(g)$. *Proof.* Let $\mu$ be admissible for $I$. For $t\in\bar I\setminus I'$ let $t^*\in\bar I'$ be the reflection of $t$ in the common endpoint of the halves, for $t\in I'$ let $t^*=t$; then $|x-t^*|\le|x-t|$ for $x\in I'$. So $\log\frac{4|I|}{|x-t|}\le\log2+\log\frac{4|I'|}{|x-t^*|}\le2\log\frac{4|I'|}{|x-t^*|}$, and twice the image of $\mu$ under $t\mapsto t^*$ is admissible for $I'$. ∎

### 8.2. Proof of (3)⇒(2) and (3)⇒(4)

**Claim.** Assume (3). For every $\delta>0$ there are $\Omega_1\ge0$ in $L^1(P)\cap L^2_{loc}$ and $B<\infty$ with $(h\Omega_1)'\ge-C_9\delta$ and $\Omega^\flat\le\Omega_1+B$ a.e. on $\mathbb R$; $C_9$ is absolute.

*Proof.* For a block $J$ let $\mathcal A_J=\{c\in\mathcal A_\delta:c\subseteq J\}$ and $s_J=|J|^{-2}\sum_{c\in\mathcal A_J}|c|^2$. Since $\operatorname{dist}(0,c)\le2|J|$, (3) gives $\sum_Js_J<\infty$. Fix $N$ with $\sum_{|J|\ge2^N}s_J\le2^{-12}$ and consider only blocks with $|J|\ge2^N$; so $|c|\le2^{-6}|J|$ for $c\in\mathcal A_J$. If $\mathcal A_J\ne\emptyset$, let $\ell_J,\tau_J$ be as in (3.5) for
$\mathcal A=\mathcal A_J$, and let $\tau_J^+$ be the set of $a\in\tau_J$ that contain some $c\in\mathcal A_J$ (so $|a|\ge1$). As in [R1, (4.8)], $m_a(\Omega^\flat)\le4\delta|a|$ for $a\in\tau_J^+$: if $a\supsetneq c$, then $m_a(\Omega^\flat)<\delta|a|$ by maximality; if $a=c$, then $c\ne J$, the parent satisfies $m_{\hat c}(\Omega^\flat)<\delta|\hat c|$, and (m3) applies. So there is a measure $\mu_a$ on $\bar a$ with $\mu_a(\bar a)\le5\delta|a|$ and
$\int\log\frac{4|a|}{|x-t|}d\mu_a(t)\ge\Omega^\flat(x)$ for a.e. $x\in a$. Put
$$F_a(x)=\int\Phi\Big(\frac{x-t}{|a|}\Big)d\mu_a(t),\qquad\Omega_1=\sum_J\sum_{a\in\tau_J^+}F_a .$$
Since $\Phi\ge0$ and $\Phi(\frac{x-t}{|a|})=\log\frac{4|a|}{|x-t|}$ for $x,t\in\bar a$, $\Omega_1\ge\Omega^\flat$ a.e. on the cells $a\in\tau_J^+$. A unit interval $[n,n+1)\subseteq J$ that is not contained in a cell of $\mathcal A_J$ is not $\delta$-heavy, so by (m2) $\Omega^\flat\le C\delta$ on it. As $\Omega^\flat$ is bounded on $[-2^N,2^N]$, $\Omega^\flat\le\Omega_1+B$ a.e.
$F_a\in L^2$ (a convolution of $\Phi(\cdot/|a|)\in L^2$ with a finite measure), $F_a=0$ at distance $\ge2|a|$ from $a$, $2|a|\le|J|/8$, and $\int F_a\le C\delta|a|^2$; so by (3.5) $\int\sum_{a\in\tau_J^+}F_a\,dP\le C|J|^{-2}\delta\sum_{a\in\tau_J}|a|^2\le C\delta s_J$, the sum over $J$ is locally finite, and $\Omega_1\in L^1(P)\cap L^2_{loc}$. By Lemma 1(iii), for $0\le\phi\in C_c^\infty$,
$$\int F_a|D|\phi\ge-\int\phi(x)\int|\rho_{|a|}(x-t)|d\mu_a(t)\,dx\ge-C\delta\int\phi(x)\frac{|a|^2}{|a|^2+(x-x_a)^2}dx .$$
Sum over $a\in\tau_J^+$: by (3.5) the sum of the last fractions is $\le C$ for all $x$, and it is $\le C|J|^{-2}\sum|a|^2\le Cs_J$ if $\operatorname{dist}(x,J)\ge|J|/4$. For given $x$ at most two blocks have $\operatorname{dist}(x,J)<|J|/4$. Hence $\int\Omega_1|D|\phi\ge-C_9\delta\int\phi$, i.e. $(h\Omega_1)'\ge-C_9\delta$ by (3.1). ∎

**(3)⇒(2).** Let $\varepsilon,\sigma>0$. If $|t-t'|\le1$, then $P_\varepsilon(x-t)\le C_\varepsilon P_\varepsilon(x-t')$, $C_\varepsilon=2+2\varepsilon^{-2}$; so $P_\varepsilon*\Omega\le C_\varepsilon P_\varepsilon*\Omega^\flat$. Take $\delta$ with $C_\varepsilon C_9\delta<\pi\sigma$, $\Omega_1$ from the claim, $u=C_\varepsilon\Omega_1$. Theorem 4 with $\Lambda=\emptyset$ gives $f\ne0$ with spectrum in $[0,\sigma]$ and
$|f|\le Ce^{-P_\varepsilon*u}\le C'e^{-C_\varepsilon P_\varepsilon*\Omega^\flat}\le C'\omega_\varepsilon$.

**(3)⇒(4) under (LR).** We may assume $l\le1$ (shrink $J_x$). Then $\Omega(x)\le\frac\alpha l\int_{|y-x|\le1}\Omega\,dy+b$, and $\int_{|y-x|\le1}\Omega\,dy\le\int_{|y-x|\le2}\Omega^\flat dy\le C\,P_1*\Omega^\flat(x)$. So $\Omega\le A\,P_1*\Omega^\flat+b$ with $A=A(\alpha,l)$. For $\sigma>0$ take $\delta$ with $AC_9\delta<\pi\sigma$ and $u=A\Omega_1$. Theorem 4(a) with $\varepsilon=1$ gives $|f|\le Ce^{-P_1*u}\le C'e^{-AP_1*\Omega^\flat}\le C''e^{-\Omega}$.

### 8.3. Proof of (4)⇒(1) and (1)⇒(3)

**Classical facts (F).** Let $f\in L^2$, $f\ne0$, have spectrum in $[0,\sigma]$. (F1) $v:=-\log|f|\in L^1(P)\cap L^2_{loc}$, and $hv+\pi\sigma x$ coincides a.e. with a nondecreasing function. (F2) $f_1(x):=\int\hat f(\xi)e^{2\pi i(x+i)\xi}d\xi$, the value at $x+i$ of the entire extension of $f$, satisfies $|f_1|\le e^{P_1*\log|f|}$, and $f_1\ne0$ has spectrum in $[0,\sigma]$.
(F1): $f$ is entire, so $\log|f|\in L^2_{loc}$; $\log|f|\in L^1(P)$ is the theorem on the logarithmic integral; and by [BeH, Theorem 2.1] for $\Theta=e^{2\pi i\sigma z}$, $2\pi\sigma x=2h\log|f|+\arg I+2\pi k$ with a meromorphic inner function $I$ ($\arg I$ is nondecreasing) and a nondecreasing integer valued $k$. (F2): $\log|f(x+i)|\le P_1*\log|f|(x)$ for functions of $H^2$.

**(4)⇒(1), with $\varepsilon=1$.** If $|f|\le e^{-\Omega}$, then $|f_1|\le e^{-P_1*\Omega}=\omega_1$ by (F2).

**(1)⇒(3).** Let $\omega_\varepsilon$ be fully admissible and $\delta>0$. Put $c_\varepsilon=P_\varepsilon(1)$; then $P_\varepsilon*\Omega\ge c_\varepsilon\Omega^\flat$ on $\mathbb R$. Let $\sigma>0$ be so small that $C_7\pi\sigma\le\frac12c_\varepsilon\delta$ with $C_7$ from (8.2). Let $f\ne0$ have spectrum in $[0,\sigma]$ and $|f|\le\omega_\varepsilon$, $v=-\log|f|$. So
$$v\ge c_\varepsilon\Omega^\flat\ge0\ \text{ a.e.}\tag{8.1}$$
Let $\mu\ge0$ be the derivative of $hv+\eta x$, $\eta=\pi\sigma$.

*Step 1: for every interval $c$ with centre $x_c$ and length $r$,*
$$m_c(v)\le C_7\big(P_r*v(x_c)+\eta r\big)\tag{8.2}$$
($m_c$ is defined for unbounded $g$ by the same formula). The proof of [R1, Lemma 1] gives, before the use of Fatou's lemma, $v*\psi_\tau-P_r*v*\psi_\tau=(G_r*\mu)*\psi_\tau-\eta r$, $G_r(s)=\frac1{2\pi}\log(1+\frac{r^2}{s^2})$; $G_r*\mu\in L^1_{loc}$ because $\int\frac{d\mu(t)}{1+t^2}<\infty$ ([R1, (3.3)] for $\phi=(1+t^2)^{-1}$, allowed by the cut-off argument there). Let $\tau\to0$:
$v=P_r*v+G_r*\mu-\eta r$ a.e. On $c$ we estimate: $P_r*v\le C\,P_r*v(x_c)$, since $v\ge0$. If $t\notin3c$ and $x\in c$, then $G_r(x-t)\le\frac{r^2}{2\pi(x-t)^2}\le C\,r\,P_r(x_c-t)$, so this part of $G_r*\mu$ is $\le C\,r\,P_r*\mu(x_c)$. If $t\in3c$, let $t^*\in\bar c$ be $t$ or its reflection in the nearer endpoint of $c$; $|x-t^*|\le|x-t|\le2r$ and
$G_r(x-t)\le\frac1\pi\log\frac{4r}{|x-t|}\le\frac1\pi\log\frac{4r}{|x-t^*|}$; so this part is majorized by the logarithmic potential of a measure on $\bar c$ of mass $\frac1\pi\mu(3c)\le C\,r\,P_r*\mu(x_c)$. By (m1) constants $\kappa$ cost mass $\kappa/\log4$. Altogether $m_c(v)\le C(P_r*v(x_c)+r\,P_r*\mu(x_c))$. Finally [R1, (3.3)] for $\phi=P_r(x_c-\cdot)$ (cut-off argument) and
$|D|P_r(s)=-\partial_rP_r(s)=\frac{r^2-s^2}{\pi(s^2+r^2)^2}\le\frac1rP_r(s)$ give $P_r*\mu(x_c)=\eta+\int v(t)\,|D|P_r(x_c-t)dt\le\eta+\frac1rP_r*v(x_c)$. This proves (8.2).

*Step 2.* Let $c\in\mathcal A_\delta$, $r=|c|$. By (8.1), (m1) and (8.2), $c_\varepsilon\delta r\le c_\varepsilon m_c(\Omega^\flat)\le m_c(v)\le C_7P_r*v(x_c)+\frac12c_\varepsilon\delta r$. So, with $c_8=\frac{\pi c_\varepsilon\delta}{2C_7}$,
$$\int v(x)\frac{|c|^2}{|c|^2+(x-x_c)^2}dx\ge c_8|c|^2\qquad(c\in\mathcal A_\delta).\tag{8.3}$$

*Step 3 (selection).* Let $\mathcal A_J=\{c\in\mathcal A_\delta:c\subseteq J\}$, a finite family. *There is $\mathcal A_J'\subseteq\mathcal A_J$ with*
$$\sum_{c\in\mathcal A_J}|c|^2\le\tfrac73\sum_{c\in\mathcal A'_J}|c|^2,\qquad\sum_{c\in\mathcal A'_J}\frac{|c|^2}{|c|^2+(x-x_c)^2}\le C\quad(x\in\mathbb R).\tag{8.4}$$
Go through $\mathcal A_J$ in the order of nonincreasing length and reject $c$ if $|c|<\frac14\ell_{c'}(x_c)$ for some $c'$ already selected, $\ell_{c'}(x)=|c'|(1+\frac{|x-x_{c'}|}{|c'|})^{-3/2}$; otherwise select it. Let $\ell'$ be the maximum of $\ell_{c'}$ over the selected $c'$; it is $\frac32$-Lipschitz and $\int\ell'\le4\sum_{\mathcal A'_J}|c|^2$. If $c$ is rejected, then $\ell'\ge4|c|-\frac34|c|\ge3|c|$ on $c$, so
$|c|^2\le\frac13\int_c\ell'$; summing over the disjoint rejected cells gives the first inequality. If $c$ is selected, then $\ell_{c'}(x_c)\le4|c|$ for all selected $c'$ (for later $c'$ because $\ell_{c'}\le|c'|\le|c|$), so $\frac12|c|\le\ell'\le5|c|$ on $c$, and $\frac{|c|^2}{|c|^2+(x-x_c)^2}\le C\int_c\frac{\ell'(t)dt}{\ell'(t)^2+(x-t)^2}$. By (3.5) the sum over $c$ is $\le C$.

*Step 4 (summation).* Sum (8.3) over $\mathcal A_J'$. If $\operatorname{dist}(x,J)\le|J|$, then $|x|\le3|J|$, and we use (8.4); otherwise $(x-x_c)^2\ge c(x^2+|J|^2)$. So
$$c_8\sum_{\mathcal A'_J}|c|^2\le C\int_{|x|\le3|J|}v\,dx+C\Big(\sum_{\mathcal A'_J}|c|^2\Big)\int\frac{v(x)}{x^2+|J|^2}dx .$$
The last integral tends to $0$ as $|J|\to\infty$ (dominated convergence, $v\in L^1(P)$). So for all but finitely many blocks $\sum_{\mathcal A_J}|c|^2\le C(c_8)\int_{|x|\le3|J|}v\,dx$, and
$$\sum_J|J|^{-2}\sum_{c\in\mathcal A_J}|c|^2\le C+C(c_8)\int v(x)\sum_{|J|\ge\max(1,|x|/3)}|J|^{-2}dx\le C+C'\int\frac{v(x)}{1+x^2}dx<\infty .$$
Since $\operatorname{dist}(0,c)\ge|J|$ for $c\subseteq J$, $\mathcal A_\delta$ is short. This holds for every $\delta>0$. ∎

### 8.4. Remarks

1. *The known sufficient conditions are contained in Theorem 3.* By (m1) $m_c(\Omega^\flat)\le\sup_c\Omega^\flat/\log4$; so if the maximal cells with $\sup_c\Omega^\flat\ge\delta|c|$ are short for every $\delta$ (Nazarov's condition; true for Lipschitz $\Omega$ with $L(\Omega)<\infty$, by $(\sup_c\Omega)^2\lesssim\int\Omega$, and for Vasilyev's classes), then (3) holds. By [R1, Lemma 4]
$m_c(\Omega^\flat)\le C\big(\frac1{|c|}\int_c\Omega+e_c\big)$, $e_c^2\le\frac12\iint_{c\times c}\big(\frac{\Omega(x)-\Omega(y)}{x-y}\big)^2$, which gives the energy theorem. The condition is additive: if $\Omega_a$, $\Omega_b$ satisfy (3), so does $\Omega_a+\Omega_b$ (by the theorem, or since $m_c$ is subadditive).
2. *A simple necessary condition.* If $g\ge\kappa$ on a subset of $c$ of measure $\beta|c|$, then $m_c(g)\ge\kappa/(C+\log\frac1\beta)$ (average the inequality over this subset). So a spike of $\Omega$ of height $\kappa$ and width $\beta|c|$ costs a cell $c$ with $|c|\approx\frac{\kappa}{\delta\log(1/\beta)}$.
3. *Zeros (known half of BM2; sketch).* Let $f\ne0$ have spectrum in $[0,\sigma]$ and vanish on $\Lambda$, $v=-\log|f|$. By (F1) and the jumps of $k$, the derivative of $hv+\pi\sigma x$ is $\ge\pi dn_\Lambda$. If $\#(\Lambda\cap I)\ge d|I|$ with $d>\sigma$, a smooth bump $\phi_I$, equal to $1$ on $I$ and supported in $(1+\kappa)I$, gives $c|I|\le\int v|D|\phi_I\le\frac C{|I|}\int|v|\frac{|I|^2}{|I|^2+(x-x_I)^2}$,
 i.e. (8.3) with $|v|$, and Steps 3, 4 show that such intervals form a short family. So for both classes admissibility is equivalent, up to the usual $\varepsilon$, to the shortness of the family of maximal heavy cells, and both directions have the same proof.

## 9. How the result bears on the question of the sheet

* *Question* ([MNH, §3.3, p. 729]): "It would be interesting to find an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2." The sheet makes this precise: a single method for both classes, in particular a proof of the hard half of BM2 that does not pass through BM1 or the multiplier theorem. **Answer: yes**, Theorems 1, 2, 4, 5.
* *The common scheme.*

| | positive majorant $e^{-\Omega}$ | zeros on $\Lambda$ |
|---|---|---|
| heavy cell $c$, length $\lvert c\rvert$ | $m_c(\Omega^\flat)\ge\delta\lvert c\rvert$ | $\#(\Lambda\cap c)>d\lvert c\rvert$ |
| condition | maximal heavy cells are short, for every $\delta>0$ | maximal heavy cells are short, for every $d>\sigma$ |
| $u$ | $\sum_a\int\Phi((x-t)/\lvert a\rvert)d\mu_a(t)$ | $\int\Phi((x-t)/(L\ell(t)))d\nu(t)$, $\nu\ge dn_\Lambda$ far from $0$, $\nu(a)=d\lvert a\rvert$ |
| lower bound | $(hu)'\ge-C\delta$ | $(hu)'\ge\pi dn_\Lambda-\pi(d+\varepsilon)$ |
| test | Theorem 4, $\Lambda=\emptyset$ | Theorem 4 |

* *What stays open* (not part of the question): sharp constants or densities for a fixed $\sigma$ in the class of positive majorants (Theorem 3 concerns full admissibility); the same scheme for model spaces $K_\Theta$.

## 10. Literature

*Read*: [MNH] §§0–1, 3.1–3.5; [BeH] §§1–2; [MP] §§1, 5 and the statement there that BM1 is a step in the proof of BM2; Koosis, Ann. Sci. École Norm. Sup. (4) 16 (1983), 375–407, introduction and §3; A. Bergman, arXiv:2509.21229v4; the sheet N150 and the block on N150 in `catalog/recheck/sweep2_E2.md` (which records the reading of Krasichkov-Ternovskii 1989 and Khabibullin 1994: both use the multiplier theorem). *Searched* (21 December 2026): web searches for proofs of the completeness theorem without the
multiplier theorem, and for criteria of full admissibility; nothing found beyond the works listed. (Baranov, Belov and Ulanovskii, arXiv:1509.01030, derive the gap theorem for separated sequences from BM2; the book of Olevskii and Ulanovskii, AMS 2016, has a one-page section on BM2 without a proof, according to its table of contents and references.)

* *Known and credited.* BM1, BM2: Beurling–Malliavin 1962, 1967. The formula for $f$: [MNH]; prescribing zeros through integer jumps of the phase is standard (e.g. [BeH, Theorem 2.1], [MP]). For the *uniform* upper density Bergman constructs functions with prescribed zeros directly, without the multiplier theorem (arXiv:2509.21229, Theorem 2); the Beurling–Malliavin density is not treated there. The equivalence of full admissibility with the existence of a one-sided majorant
 (for weights with a minimal local regularity) is due to Koosis (Ann. Sci. ENS 1983, Théorème of §3; *The Logarithmic Integral II*, Section XI.E). In Remark 2 after his theorem he writes that one would like a condition "qui se rapporterait directement au comportement de $W$"; Theorem 3 is such a condition. [MNH, §3.4] say of the description of full admissibility by the "level behavior" of $\omega$ that it is hardly possible in reasonable terms.
* *Verdict.* Theorem 1: KNOWN statement; direct proof without BM1 or the multiplier theorem NEW AS FAR AS WE CAN TELL. Theorem 2: KNOWN in substance (it follows from BM2 and the multiplier theorem); the common proof is NEW AS FAR AS WE CAN TELL. Theorem 3: NEW AS FAR AS WE CAN TELL. Theorem 5 and Lemma 2 (caps of variable scale): NEW AS FAR AS WE CAN TELL.

## 11. Steps an auditor should attack hardest

1. Section 6, Step 2: every point of $\Lambda$ in a far block lies in a cell $a\in\tau$ that is *not* heavy; this uses (ℓ4) for the parent of a maximal heavy cell.
2. Section 6, Step 4: the four terms; the order of the choices $L\to K,\varepsilon_1\to N$; the use of (ℓ3) with $KL/3$; the exact neutrality $\nu(a)=d|a|$.
3. Lemma 2, (ℓ3), and (ℓ2) near the origin (role of the factor $B_c$).
4. Section 6, Step 5: $u_1\in L^1(P)$ (compact support of $\Phi$ is essential; Poisson-type tails would not be integrable).
5. Section 4: the count of the zeros through (3.3) and (4.1).
6. Section 8.3, Step 1: the estimate (8.2), in particular the reflection and $P_r*\mu(x_c)\le\eta+\frac1rP_r*v(x_c)$.
7. Section 8.3, Steps 3–4: selection and absorption.
8. Section 8.2: unit intervals outside the heavy cells; choice of $\mu_a$ with mass $\le5\delta|a|$.

## 12. Proposed text for the sheet

```latex
\noindent\textbf{Answer (yes).} Both classes of majorants, and their products $e^{-\Omega}\chi_{\R\setminus\Lambda}$, are treated by one real-variable method: a sum $u$ of logarithmic caps on dyadic cells of
regularized size, whose Hilbert transform is controlled from below, and a one-sided test in the spirit of \cite{MNH}. In particular the hard half of BM2 has a proof that uses neither BM1 nor the multiplier theorem.

Call a family of disjoint bounded intervals \emph{short} if $\sum|I|^2/(1+{\rm dist}(0,I)^2)<\infty$, and let $D^*(\Lambda)$ be the exterior Beurling--Malliavin density
($=2\,{\rm BM}(\Lambda)$ in the notation of \cite{MNH}): the supremum of $d$ for which some family that is not short has $\#(\Lambda\cap I)\ge d|I|$ for all its members.

\emph{Theorem 1.} If $\sigma>D^*(\Lambda)$, there is $f\in L^2(\R)$, $f\ne0$, with spectrum in $[0,\sigma]$ that vanishes on $\Lambda$ (with multiplicities).
\emph{Theorem 2.} If, in addition, $\Omega\ge0$ is Lipschitz and $L(\Omega)<\infty$, then $f$ can be chosen with $|f|\le e^{-\Omega}$; if $L(\Omega)<\infty$ and $E(\Omega/x)<\infty$, then $f$ can be chosen with
$\int|f|^p\omega^{-p}<\infty$ for $1\le p\le q$ and $|f|\le C_\varepsilon\omega_\varepsilon$ for every $\varepsilon>0$.
\emph{Theorem 3.} Let $\Omega\ge0$, $L(\Omega)<\infty$. The majorants $\omega_\varepsilon$ are fully admissible (for one, equivalently for every $\varepsilon>0$) if and only if for every $\delta>0$ the maximal dyadic cells $c$, $|c|\ge1$, with $m_c\ge\delta|c|$
form a short family; here $m_c$ is the least mass of a measure on $c$ whose logarithmic potential $\int\log\frac{4|c|}{|x-t|}d\mu(t)$ majorizes on $c$ the averages of $\Omega$ over unit intervals. Under a mild local regularity of $\Omega$ the same holds for $\omega$ itself.

\emph{Proof in brief.} (Zeros.) Fix $d$ with $D^*(\Lambda)<d<\sigma$. The maximal dyadic cells with more than $d|c|$ points of $\Lambda$ are short. Let $\ell$ be a slowly varying function that is at least $|c|$ near each of them; it can be chosen with $\int\ell/(1+x^2)<\infty$. In a partition into cells $a$ of size
comparable to $\ell$ every cell has at most $d|a|$ points; add to $dn_\Lambda$ a positive density so that every cell has mass exactly $d|a|$, and call the result $\nu$. Put $u(x)=\int\Phi\big(\frac{x-t}{L\ell(t)}\big)d\nu(t)$, where $\Phi\ge0$ has compact support and a logarithmic singularity at $0$ and
$(H\Phi)'=\pi\delta_0-\rho$. Then $u\in L^1(P)$ and $(hu)'=\pi\nu-S$, where the density $S$ of the neutralizing charges is $\pi d+O(d/L)$, because $\ell$ varies slowly and $\nu$ is neutral on small cells. So $(hu)'\ge\pi\,dn_\Lambda-\pi(d+\varepsilon)$. In the formula $f=e^{F+ihF}$, $F=-u-A_0\log(x^2+K^2)-h(s)$, one takes for $s$ the saw-tooth
of the phase after subtraction of $\pi n_\Lambda$; the one-sided test shows that $f$ has spectrum in $[0,\sigma]$ and vanishes on $\Lambda$. (Positive majorants.) See problem N151; for Theorem~2 add the two functions $u$. (Necessity in Theorem~3.) If $|f|\le\omega_\varepsilon$ has spectrum in $[0,\sigma]$, then $v=-\log|f|$ satisfies $(hv)'\ge-\pi\sigma$, and on every heavy cell
$\int v\,\frac{|c|^2}{|c|^2+(x-x_c)^2}dx\ge c\,|c|^2$ if $\sigma$ is small; a selection of cells and summation against $dP$ give shortness. $\square$

\emph{Credit.} The theorems BM1 and BM2 are due to Beurling and Malliavin. The formula for $f$ is from \cite{MNH}. That full admissibility is equivalent to the existence of a one-sided majorant is due to Koosis (1983), who asked for a condition expressed directly by the weight; Theorem~3 is such a condition.
Theorem~3 and the direct proof of the hard half of BM2 are new as far as we can tell.
```

New bibliography entries: `\bibitem{Koo83} P.~Koosis, \emph{Fonctions enti\`eres de type exponentiel comme multiplicateurs. Un exemple et une condition n\'ecessaire et suffisante}, Ann.\ Sci.\ \'Ecole Norm.\ Sup.\ (4) \textbf{16} (1983), no.~3, 375--407; DOI 10.24033/asens.1453.`

## References

[MNH] J. Mashreghi, F. L. Nazarov, V. P. Havin, Beurling–Malliavin multiplier theorem: the seventh proof, St. Petersburg Math. J. 17 (2006), 699–744.
[MP] N. Makarov, A. Poltoratski, Beurling–Malliavin theory for Toeplitz kernels, Invent. Math. 180 (2010), 443–480; arXiv:math/0702497.
[BeH] Yu. Belov, V. Havin, The Beurling–Malliavin multiplier theorem and its analogs for the de Branges spaces, arXiv:1309.7130.
[BM2] A. Beurling, P. Malliavin, On the closure of characters and the zeros of entire functions, Acta Math. 118 (1967), 79–93.

## Errata after the audit (22 December 2026, 00:49 PT)

The text above is unchanged (its md5 was 79b88e7bccd9a26f580f83c854483ab9). The audit found no mathematical error; the fixes F1–F6 of `audit_hostile_A.md` concern credit and wording.

* **E1 (F1, the question of a direct proof is older).** Add to the literature: R. M. Redheffer, *Completeness of sets of complex exponentials*, Adv. Math. 24 (1977), 1–62, calls the multiplier theorem "indispensable for final determination of the completeness interval" and writes after Theorem 78 (two sequences with $\sum|1/\lambda_n-1/\mu_n|<\infty$ have the same completeness interval; it follows from BM2 and implies it) that an elementary proof "would solve the completeness problem with no advanced analysis at all. This makes it appear doubtful that an elementary proof of Theorem 78 will be found." B. N. Khabibullin, *Completeness of systems of exponentials and uniqueness sets* (Russian), 3rd ed., Ufa, 2011, pp. 40–41: all known proofs of the theorem on the radius of completeness use the multiplier theorem, none without it is known, and Redheffer had posed the problem of an elementary direct proof. Theorem 1 is a direct proof of the hard half without the multiplier theorem, for real $\Lambda$.
* **E2 (F2, dual criteria).** B. N. Khabibullin, arXiv:1104.2683, and B. N. Khabibullin, G. R. Talipova, F. B. Khabibullin, St. Petersburg Math. J. 26 (2015), 319–340, describe by duality the zero sets of functions of exponential type $\le\sigma$ that are bounded on $\mathbb R$, and announce (§6, without proof) that the theorem on the radius of completeness follows; B. N. Khabibullin, F. B. Khabibullin, Lobachevskii J. Math. 42 (2021), 800–810 (arXiv:2012.12660), has a dual criterion with a majorant and zeros together. In the header, "in the literature BM2 always passes through BM1 or the multiplier theorem" must read "in all proofs that we found BM2 passes through BM1 or the multiplier theorem".
* **E3 (F3, closest known step).** The first step of the usual proofs, the "little multiplier theorem" (P. Koosis, *The Logarithmic Integral II*, X.B.2; [MP, §4]; A. Poltoratski, CBMS 121, p. 99), gives for $\sigma>D^*(\Lambda)$ a function of the Cartwright class that vanishes on $\Lambda$. Theorem 5 is its one-sided form with $u\ge0$. Intervals on which $n_\Lambda(x)-dx$, corrected by tent functions, has mean zero occur in J.-P. Kahane, Sém. Bourbaki 1961/62, exp. 225, §5, and in [MP, §4.2–4.3].
* **E4 (F4, Koosis).** Condition (LR) is condition (0.2) of P. Koosis, Ann. Sci. École Norm. Sup. (4) 16 (1983), 375–407, and condition (4) of his paper in Pacific J. Math. 95 (1981), 105–123. His criterion of 1983 (§3) is for even weights and already contains a short family of intervals: a smooth majorant for which the derivative of the Hilbert transform is bounded above off a short family, with small mean excess on its members. That full admissibility is equivalent to the existence of a one-sided (superharmonic) majorant is in Ann. Inst. Fourier 33 (1983), no. 1, 67–107, and in *The Logarithmic Integral II*, XI.B.3. New in Theorem 3: the intervals are found from the weight itself, one dyadic cell at a time.
* **E5 (F5, cells).** The regularization of the sizes of the cells comes from [MNH, §2.7] (Nazarov) and I. Vasilyev, Anal. PDE 17 (2024), 3355–3369.
* **E6 (F6, wording).** [MNH] do not write out the definition of $\mathrm{BM}(\Lambda)$ (p. 728); with their normalization $\mathrm{BM}(\Lambda)=\frac12D^*(\Lambda)$. The proposed sheet text is superseded by the sheet `problems/N150-*/problem.tex`.
* **Status.** Theorems 1–5: hostile audit and blind reconstruction (level 1), all VALID. The audit record is `AUDIT.md`.
