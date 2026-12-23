Curated by Paata Ivanisvili

**STATUS: PROVED (claimed; audit pending).** Constructor A, target `natural-upper-tail-bf` (N095). Started Monday 21 December 2026, 13:32 PT; core estimate (§§1–10) written 13:49 PT; complete report 14:22 PT.

# The upper tail of the nodal count of the Bargmann–Fock field at speed $R^2$

**Summary.** Let $F$ be the Bargmann–Fock field on $\mathbb R^m$, $m\ge2$ (covariance $e^{-|x-y|^2/2}$). We prove
$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}$ for every bounded open convex $S\ni0$ and every $\varepsilon>0$ (Theorem 3). For $m=2$ this is the speed of
the volume; it is exact (Theorem 6) and matches the speed of the known lower tail. The new ingredient is the *core estimate* (Theorem 2): the numbers of components whose "peak" lies in the unit cells of a
finite family have joint tails $C^{|\mathcal C|}\exp(-c(\sum_a\kappa_a)^{2/m})$; for $m=2$ this is the statement (OBT) of `targets/nodal-concentration-bf/constructor_B.md` §10
(Theorem 1), without any separation of the cells. Mechanism: each bounded component $\Gamma$ of $Z(F)$ has a peak $x_\Gamma$ (a critical point inside $\Gamma$ with $F(x_\Gamma)\neq0$);
$n$ peaks in a small ball force many of them to have tiny values (Taylor polynomials and Bézout); a combinatorial averaging lemma selects $k\asymp r^2$ peaks whose tiny values beat
the singularity of the joint density of $(F,\nabla F)$ at clustering points; the Kac–Rice inequality is applied to these $k$ peaks only, jointly in many separated boxes of variable size.

Further results: a one-box tail (Theorem 4), all levels and all spectral densities between two Gaussians (Theorem 5), two-sided concentration at the speed of the volume for $m=2$ (Corollary 8), and, for components of diameter $\ge\delta$, the upper tail at speed $R^{2m/(m-1)}$ for
$m\ge3$, which for $m=3$ is the speed of the volume (Theorem 7). For all components in dimension $m\ge3$ the speed $R^m$ remains open (§18).

*Inputs.* Theorems 1–6 are proved here from textbook theorems (§1.5) and the Nazarov–Sodin theorem (only to identify the constant $\nu$). Theorem 7 also uses the joint exponential moments of zeros on segments from [RM] = `targets/rm-upper-tail/constructor_A.md`, Proposition 4.1 (audited). Corollary 8 combines Theorem 5 with the lower tail of item (16) of the N095 sheet.

*Not claimed.* The speed $R^m$ for all components when $m\ge3$; optimality of the speed $R^2$ when $m\ge3$; any field whose spectral density is not between two Gaussians; explicit constants.

*The brief.* Its plan was correct in its main line; the changes are listed in §13. One of its statements, that the existing bulk files have volume speed except for the truncated sum, is false for $m\ge3$ (§13, item 5).

## 0. Statements

For a real function $u$ on $\mathbb R^m$, $Z(u)=\{x\in\mathbb R^m:u(x)=0\}$; "component" means connected component; $N(u;A)$ is the number of components of $Z(u)$ contained in $A$;
$N_S(R;F)=N(F;RS)$. $\nu=\nu(m)$ is the Nazarov–Sodin constant of $F$: $\nu=\lim_{t\to\infty}t^{-m}\mathbb EN(F;(0,t)^m)$. $\mathbb P^*,\mathbb E^*$ are outer probability and outer expectation
(monotone and countably subadditive); they are used for events defined through the peaks of §2, whose measurability is not checked. $\Lambda(c,L)=c+[-\frac L2,\frac L2]^m$, $Q_a=a+[0,1)^m$
($a\in\mathbb Z^m$), $N^*(A)$ = number of peaks in $A$ (Definition 2.2); $N(F;A)\le N^*(A)$ for bounded convex $A$.

> **Theorem 1 ($m=2$; (OBT)).** For every $L\ge1$ there are $D_{\rm O},C_{\rm O},c_{\rm O}$ such that for every finite $\mathcal C\subset\mathbb R^2$ with pairwise distances $\ge D_{\rm O}$ and all integers
> $k_c\ge1$: $\ \mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \forall c\in\mathcal C\}\le\prod_{c\in\mathcal C}C_{\rm O}e^{-c_{\rm O}k_c}$. Consequently, for every bounded open convex $S\subset\mathbb R^2$ with $0\in S$ and
> every $\varepsilon>0$ there are $C,c,R_0$ with $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}$ for $R\ge R_0$.

> **Theorem 2 (core estimate, $m\ge2$).** (i) For every $\eta>0$ there are $M\in\mathbb N$, $c>0$ depending only on $m,\eta$ such that for every finite nonempty $\mathcal C\subset\mathbb Z^m$
> $$\mathbb P^*\Big\{\sum_{a\in\mathcal C}N^*(Q_a)\mathbf 1\{N^*(Q_a)\ge M\}\ge\eta|\mathcal C|\Big\}\le\exp\big(-c\,(\eta|\mathcal C|)^{2/m}\big).$$
> (ii) There are $C,c>0$ depending only on $m$ such that for every finite nonempty $\mathcal C\subset\mathbb Z^m$ and all integers $\kappa_a\ge1$
> $$\mathbb P^*\{N^*(Q_a)\ge\kappa_a\ \forall a\in\mathcal C\}\le C^{|\mathcal C|}\exp\Big(-c\Big(\sum_{a\in\mathcal C}\kappa_a\Big)^{2/m}\Big).$$

> **Theorem 3 ($m\ge2$).** For every bounded open convex $S\subset\mathbb R^m$ with $0\in S$ and every $\varepsilon>0$ there are $C,c>0$, $R_0$ with
> $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}$ for $R\ge R_0$. (More precisely the bound is $e^{-cR^m}+\exp(-cR^2)$, the first term coming from the bulk.)

> **Theorem 4 (one box, $m\ge2$).** There are $C,c>0$ with $\mathbb P^*\{N^*(B(0,1))\ge\kappa\}\le C\exp(-c\,\kappa^{2/m}\log\kappa)$ for all integers $\kappa\ge2$. (By stationarity and a covering by unit balls the same holds, with other constants, for every unit cell $Q_a$.)

> **Theorem 5 (extensions).** Theorems 2–4, and Theorem 1 for $m=2$, hold for the components of $\{F_\varrho=\ell\}$, where $\ell\in\mathbb R$ and $F_\varrho$ is the centred stationary Gaussian field on $\mathbb R^m$ with a
> spectral density $\varrho(\xi)=\varrho(-\xi)$ satisfying $c_\varrho e^{-a|\xi|^2}\le\varrho(\xi)\le C_\varrho e^{-b|\xi|^2}$ a.e. ($0<b\le a$, $0<c_\varrho\le C_\varrho$); constants also depend on $\ell,a,b,c_\varrho,C_\varrho$, and $\nu$ is
> $\nu(\varrho,\ell)=\lim_{t\to\infty}t^{-m}\mathbb EN(F_\varrho-\ell;(0,t)^m)$ (the limit exists).

> **Theorem 6 (the volume speed cannot be exceeded).** For every $m\ge2$, $\varepsilon>0$ and $S$ as in Theorem 3 there are $C,R_0$ with $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\ge\frac14e^{-CR^m}$ for $R\ge R_0$. So for $m=2$ the speed $R^2$ of the upper tail is exact for
> every $\varepsilon>0$.

> **Theorem 7 (components of diameter $\ge\delta$, $m\ge3$).** Let $N^{\ge\delta}_S(R;F)$ be the number of components of $Z(F)$ contained in $RS$ with diameter $\ge\delta$. For every $m\ge3$, $\delta\in(0,1]$, $\varepsilon>0$ and $S$ as in Theorem 3 there are $C,c,R_0$ with
> $\mathbb P^*\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le C\exp(-cR^{2m/(m-1)})$ for $R\ge R_0$. **For $m=3$ this is the speed of the volume, $R^3$.**

> **Corollary 8 (two-sided concentration at the speed of the volume, $m=2$).** Let $m=2$, let $\varrho$ be as in Theorem 5 (for example the Bargmann–Fock field) and $\ell\in\mathbb R$. For every $\varepsilon>0$ and $S$ as in Theorem 3, $\mathbb P\{|N_S(R;F_\varrho-\ell)-\nu(\varrho,\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^2}$ for
> $R\ge R_0$. (Upper tail: Theorem 5. Lower tail: item (16) of the N095 sheet with $\kappa=\nu(\varrho,\ell)-\varepsilon$. Its hypotheses: the Cameron–Martin condition is Lemma 11.2 and (M6) below; the moments $\int|\xi|^{2+2\alpha}\varrho$ are finite and $\varrho>0$ a.e., so the spectral measure is not supported on a hyperplane; and by (M7) the
> limit $\nu(\varrho,\ell)$ equals the supremum by which $\nu(\ell)$ is defined in (16). For the Bargmann–Fock field and $\ell=0$ see also Theorem 1.1 of `paper/nodal-concentration-bf`.)

**Order of the constants** (used throughout). $A_0=2^{20}e$, $b_0=4(m+1)$; $a_0=a_0(m)\in(0,1)$ (Lemma 6.1); $\kappa_0=a_0/(64(m+1))$; $C_1,\dots$ and $L=L(m)$ (separation, Lemma 7.4), $C_L=(6L+3)^{2m}$:
all depend only on $m$. Then $C_0$ (load threshold), large depending on $m$ (and on $\eta$ in Theorem 2(i)); $\lambda_0=\log(C_0^{1/m}/(9A_0))$, $c_6=a_0\lambda_0C_0^{-1/m}/144$; $M_0=C_0m^m$, $M=\lceil M_0\rceil$. No
constant chosen before $C_0$ depends on $C_0$.

## 1. The field

**1.1 Notation.** $|\cdot|$ is the Euclidean (Hermitian) norm on $\mathbb R^m$, $\mathbb C^m$; $z\cdot w=\sum_jz_jw_j$ (bilinear). $B(x,\rho)$, $B^\circ(x,\rho)$: closed and open balls of $\mathbb R^m$.
For $z\in\mathbb C^m$ we write $z=a+ib$, $a=\operatorname{Re}z$, $b=\operatorname{Im}z$. $dz$ is Lebesgue measure on $\mathbb C^m\cong\mathbb R^{2m}$. Constants $C,c>0$ without index depend only on $m$ and may change.

**1.2 Series and complexification.** Let $(a_\alpha)_{\alpha\in\mathbb N_0^m}$ be independent $N(0,1)$ variables, $\varphi_\alpha(z)=e^{-z\cdot z/2}z^\alpha/\sqrt{\alpha!}$ and $F(z)=\sum_\alpha a_\alpha\varphi_\alpha(z)$. With
$S_0^2:=\sum_\alpha a_\alpha^22^{-|\alpha|}$ ($\mathbb ES_0^2=2^m$, so $S_0<\infty$ a.s.), Cauchy–Schwarz and $\sum_\alpha2^{|\alpha|}|z^\alpha|^2/\alpha!=e^{2|z|^2}$ give $\sum_\alpha|a_\alpha z^\alpha|/\sqrt{\alpha!}\le S_0e^{|z|^2}$. So a.s. the series
converges locally uniformly on $\mathbb C^m$, $F$ is entire, real on $\mathbb R^m$, and since $|e^{-z\cdot z/2}|=e^{-|a|^2/2+|b|^2/2}$,
$$|F(a+ib)|\le S_0\,e^{|a|^2/2+3|b|^2/2}.\tag{1.1}$$
For $x,y\in\mathbb R^m$, $\mathbb EF(x)F(y)=e^{-(|x|^2+|y|^2)/2+x\cdot y}=e^{-|x-y|^2/2}$: $F|_{\mathbb R^m}$ is the Bargmann–Fock field; we use this version. In the same way
$\mathbb EF(z)F(w)=e^{-(z-w)\cdot(z-w)/2}$ and $\mathbb EF(z)\overline{F(w)}=e^{-(z-\bar w)\cdot(z-\bar w)/2}$. For $z=a+ib$, $w=c+id$ the real parts of $(z-w)\cdot(z-w)$ and $(z-\bar w)\cdot(z-\bar w)$ are $|a-c|^2-|b\mp d|^2$, so
$$|\mathbb EF(z)F(w)|,\ |\mathbb EF(z)\overline{F(w)}|\ \le\ e^{-|a-c|^2/2+|b|^2+|d|^2}.\tag{1.2}$$
The law of $(F(z))_{z\in\mathbb C^m}$ is invariant under $z\mapsto z+h$, $h\in\mathbb R^m$ (the covariances depend on $z-w$, $z-\bar w$ only). The restriction of $F$ to a $k$-dimensional affine subspace of
$\mathbb R^m$, in Euclidean coordinates, is the Bargmann–Fock field on $\mathbb R^k$.

**1.3 The Cameron–Martin space.** $H=\{\sum_\alpha c_\alpha\varphi_\alpha:c\in\ell^2\text{ real}\}$, $\|\sum c_\alpha\varphi_\alpha\|_H=|c|_{\ell^2}$; this is the reproducing kernel space of $K(x,y)=e^{-|x-y|^2/2}$ and the Cameron–Martin space of $F$.
Its elements are $h=e^{-z\cdot z/2}p$, $p$ entire. Facts:
- (H1) $\langle f,g\rangle_H=\pi^{-m}\int_{\mathbb C^m}f(z)\overline{g(z)}e^{-2|\operatorname{Im}z|^2}dz$. Indeed the monomials are orthogonal in $L^2(\pi^{-m}e^{-|z|^2}dz)$ with $\|z^\alpha\|^2=\alpha!$, and $|e^{-z\cdot z/2}|^2e^{-2|b|^2}=e^{-|a|^2-|b|^2}=e^{-|z|^2}$.
- (H2) If $h=e^{-z\cdot z/2}p$ then $|p(z)|\le\|h\|_He^{|z|^2/2}$ (Cauchy–Schwarz) and $|h(z)|e^{-|\operatorname{Im}z|^2}=|p(z)|e^{-|z|^2/2}$.
- (H3) Translations by real vectors are isometries of $H$ onto $H$ ($K$ is translation invariant).
- (H4) For $x\in\mathbb R^m$ the functionals $u_{x,0}(f)=f(x)$, $u_{x,j}(f)=\partial_jf(x)$ ($1\le j\le m$) are bounded on $H$, with Riesz representers $k_{x,0}(z)=e^{-(x-z)\cdot(x-z)/2}$ and $k_{x,j}(z)=\partial_{x_j}k_{x,0}(z)=(z_j-x_j)k_{x,0}(z)$. As $u(F)=\sum a_\alpha u(\varphi_\alpha)$ a.s. (locally uniform convergence), the covariance matrix of $(u_1(F),\dots,u_n(F))$, for functionals $u_i$ of this kind with representers $v_i$, is the Gram matrix $(\langle v_i,v_j\rangle_H)$.

**1.4 Regularity.** **Lemma 1.1.** Almost surely (R1) $\nabla F(x)\ne0$ for every $x\in\mathbb R^m$ with $F(x)=0$; (R2) $\det D^2F(x)\ne0$ for every $x\in\mathbb R^m$ with $\nabla F(x)=0$. (R1) holds for all $m\ge1$, hence also for the restriction of
$F$ to each member of a given countable family of affine subspaces of dimension $\ge1$.
*Proof.* (R1) Let $\varphi_0(x)=e^{-|x|^2/2}$ and $F=F_1+\mathsf a\varphi_0$ with $\mathsf a\sim N(0,1)$ independent of $F_1$ (separate the term $\alpha=0$). $T:=-F_1/\varphi_0\in C^\infty(\mathbb R^m)$. If $F(x)=0$ then $T(x)=\mathsf a$, and
$\nabla F(x)=-\nabla(T\varphi_0)(x)+\mathsf a\nabla\varphi_0(x)=-\varphi_0(x)\nabla T(x)$. By Sard's theorem, for fixed $F_1$ almost every $\mathsf a$ is a regular value of $T$; use Fubini. (R2) On $U=B^\circ(0,1)$ let $\varphi_j(x)=x_je^{-|x|^2/2}$ ($1\le j\le m$) and
$F=F_2+\sum_j\mathsf a_j\varphi_j$, $\mathsf a=(\mathsf a_1,\dots,\mathsf a_m)$ standard normal and independent of $F_2$. The matrix $D(x)=(\partial_i\varphi_j(x))=e^{-|x|^2/2}(I-xx^{\mathsf T})$ is invertible on $U$; put $T=-D^{-1}\nabla F_2\in C^\infty(U;\mathbb R^m)$. Then
$\nabla F=D(\mathsf a-T)$ on $U$; so $\nabla F(x)=0$ iff $T(x)=\mathsf a$, and at such $x$, $D^2F(x)=-D(x)DT(x)$. By Sard, for almost every $\mathsf a$ this is invertible at every solution in $U$. By stationarity the same holds
in $q+U$, $q\in\mathbb Q^m$. $\square$

Let $\Omega_*$ be the almost sure event that $S_0<\infty$, (R1) and (R2) hold. On $\Omega_*$ critical points are isolated, so there are finitely many in every bounded set.

**1.5 Textbook theorems used.**
- *(Sard)*; *(area formula)* for $C^1$ maps between open sets of $\mathbb R^n$ (Federer, *Geometric Measure Theory*, 3.2.3).
- *(Jordan–Brouwer)* A compact connected hypersurface $\Gamma\subset\mathbb R^m$ (a $C^\infty$ submanifold of dimension $m-1$, $m\ge2$) separates $\mathbb R^m$ into exactly two components, one bounded and one unbounded, and $\Gamma$ is the boundary of both (Guillemin–Pollack, *Differential Topology*, Ch. 2 §5; Lima, Amer. Math. Monthly 95 (1988), 39–42).
- *(Bézout; Milnor, Proc. AMS 15 (1964), 275–280, Lemma 1)* If $f_1,\dots,f_m$ are real polynomials on $\mathbb R^m$ whose gradients are linearly independent at every common real zero, the number of common real zeros is at most $\prod\deg f_i$.
- *(Borell–TIS; Adler–Taylor, Random Fields and Geometry, Thm 2.1.1)* If $(X_t)_{t\in T}$ is a countable centred Gaussian family with $\Upsilon=\sup X_t<\infty$ a.s. and $\operatorname{Var}X_t\le\sigma^2$, then $\mathbb E\Upsilon<\infty$ and $\mathbb P\{\Upsilon-\mathbb E\Upsilon>u\}\le e^{-u^2/(2\sigma^2)}$ for $u>0$.
- *(Gaussian isoperimetry; Borell, Sudakov–Tsirelson; Bogachev, Gaussian Measures, Thm 4.3.3)* If $\gamma$ is a centred Radon Gaussian measure on a locally convex space $E$ (here $E=C^2(\mathbb R^m)$, a separable Fréchet space, on which every Borel probability measure is Radon) with closed Cameron–Martin unit ball $B_H$, and $A\subset E$ is Borel with $\gamma(A)\ge\frac12$, then $\gamma_*(A+\varrho B_H)\ge\Phi(\varrho)\ge1-e^{-\varrho^2/2}$ for $\varrho\ge0$ ($\gamma_*$ inner measure, $\Phi$ the normal distribution function). The Cameron–Martin space of the law of $F$ on $C^2(\mathbb R^m)$ is $H$, because $F=\sum a_\alpha\varphi_\alpha$ in $C^2(\mathbb R^m)$ and $c\mapsto\sum c_\alpha\varphi_\alpha$ is injective on $\ell^2$.
- *(NS)* Nazarov–Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), 205–278, Theorem 1: for the field $F$ (spectral density $(2\pi)^{-m/2}e^{-|\xi|^2/2}$; conditions (ρ1)–(ρ3) are obvious) $N_S(R;F)/\operatorname{vol}(RS)\to\nu$ in $L^1$. Used only to identify $\nu$.
- *(Determinants)* For $v_1,\dots,v_n,w_1,\dots,w_n$ in a real Hilbert space, $|\det(\langle v_i,w_j\rangle)|^2\le\det(\langle v_i,v_j\rangle)\det(\langle w_i,w_j\rangle)$ (Cauchy–Schwarz in the $n$-th exterior power) and $\det(\langle w_i,w_j\rangle)\le\prod\|w_i\|^2$ (Hadamard).

*Which locations were looked up.* Milnor's Lemma 1 and Lima's article were checked online on 21 December 2026. The locations in Bogachev and Adler–Taylor are those used in audited files of this repository. The locations in Federer and Guillemin–Pollack are quoted from memory; the statements are standard.

## 2. Peaks

**Lemma 2.1.** Let $m\ge2$, $u\in C^\infty(\mathbb R^m)$ with $\nabla u\ne0$ on $Z(u)$, and let $\Gamma$ be a bounded component of $Z(u)$. Then $\Gamma$ is a compact connected hypersurface; let $D_\Gamma,E_\Gamma$ be the bounded and the unbounded component of
$\mathbb R^m\setminus\Gamma$. There is exactly one component $\Omega_\Gamma$ of $\mathbb R^m\setminus Z(u)$ with $\Omega_\Gamma\subset D_\Gamma$ and $\overline{\Omega_\Gamma}\cap\Gamma\ne\varnothing$; moreover $\Gamma\subset\overline{\Omega_\Gamma}\subset D_\Gamma\cup\Gamma\subset\operatorname{conv}\Gamma$. The map $\Gamma\mapsto\Omega_\Gamma$ is injective. Every
maximum point $x$ of $|u|$ on the compact set $\overline{\Omega_\Gamma}$ lies in $\Omega_\Gamma$ and satisfies $\nabla u(x)=0$, $u(x)\ne0$.
*Proof.* $Z(u)$ is a closed $C^\infty$ hypersurface; its components are relatively open and closed in $Z(u)$, so $\Gamma$ is a compact connected hypersurface, at positive distance from $Z(u)\setminus\Gamma$. For small $\epsilon>0$ the map
$(p,t)\mapsto p+t\nabla u(p)/|\nabla u(p)|$ is a diffeomorphism of $\Gamma\times(-\epsilon,\epsilon)$ onto a neighbourhood $A$ of $\Gamma$ with $A\cap Z(u)=\Gamma$ (tubular neighbourhood). The images $A^\pm$ of $\pm t>0$ are connected and disjoint from $Z(u)$, and $A\setminus\Gamma=A^+\cup A^-$. Since
$\Gamma=\partial D_\Gamma=\partial E_\Gamma$, both $D_\Gamma$ and $E_\Gamma$ meet $A\setminus\Gamma$, and each of $A^\pm$ lies in one of them; so exactly one of $A^\pm$, call it $A^{\rm in}$, lies in $D_\Gamma$. A component $\Omega\subset D_\Gamma$ of $\mathbb R^m\setminus Z(u)$ whose closure meets $\Gamma$ meets
$A\cap D_\Gamma=A^{\rm in}$, hence is the component $\Omega_\Gamma$ containing $A^{\rm in}$; and $\Omega_\Gamma$, being connected and disjoint from $\Gamma$, lies in $D_\Gamma$, while $\Gamma\subset\overline{A^{\rm in}}\subset\overline{\Omega_\Gamma}\subset\overline{D_\Gamma}=D_\Gamma\cup\Gamma$. If $x\notin\operatorname{conv}\Gamma$, an open half-space containing $x$
misses $\Gamma$; it is connected and unbounded, so $x\in E_\Gamma$. Hence $D_\Gamma\subset\operatorname{conv}\Gamma$.
*Injectivity.* We first note:
$$\text{if }\Gamma\ne\Gamma'\text{ are bounded components and }\Gamma'\subset D_\Gamma,\text{ then }\Gamma\subset E_{\Gamma'}\text{ and }\Omega_\Gamma\subset E_{\Gamma'}.\tag{2.1}$$
Indeed $E_\Gamma\cup\Gamma=\overline{E_\Gamma}$ is connected, unbounded and disjoint from $\Gamma'$, so it lies in $E_{\Gamma'}$; and $\Omega_\Gamma$ is connected, disjoint from $\Gamma'$, and its closure contains $\Gamma\subset E_{\Gamma'}$ (open), so $\Omega_\Gamma$ meets $E_{\Gamma'}$ and lies in it. Now suppose
$\Omega_\Gamma=\Omega_{\Gamma'}$, $\Gamma\ne\Gamma'$. Then $\Gamma'\subset\overline{\Omega_{\Gamma'}}=\overline{\Omega_\Gamma}\subset D_\Gamma\cup\Gamma$, so $\Gamma'\subset D_\Gamma$, and (2.1) gives $\Omega_\Gamma\subset E_{\Gamma'}$, while $\Omega_{\Gamma'}\subset D_{\Gamma'}$: a contradiction.
*Maximum.* If $y\in\partial\Omega_\Gamma$ had $u(y)\ne0$, a ball around $y$ in $\mathbb R^m\setminus Z(u)$ would meet $\Omega_\Gamma$ and so be contained in it, a contradiction; so $u=0$ on $\partial\Omega_\Gamma$, whereas $u\neq0$ in $\Omega_\Gamma$. $\square$

**Definition 2.2.** On $\Omega_*$ choose for every bounded component $\Gamma$ of $Z(F)$ one maximum point $x_\Gamma$ of $|F|$ on $\overline{\Omega_\Gamma}$, the *peak* of $\Gamma$ (say the lexicographically smallest). $Y=Y(F)$ is the set of all peaks,
$N^*(A)=\#(Y\cap A)$.

Consequences, on $\Omega_*$: (P1) $\Gamma\mapsto x_\Gamma$ is injective, every peak is a nondegenerate critical point of $F$ with $F\ne0$, and *distinct peaks lie in distinct components of* $\mathbb R^m\setminus Z(F)$; (P2) if $\Gamma\subset A$ and $A$ is convex then $x_\Gamma\in A$; so $N(F;A)\le N^*(A)$
for bounded convex $A$ (all components contained in $A$ are then bounded); (P3) $Y$ has finitely many points in every bounded set.

## 3. Deterministic counting

**Lemma 3.1.** Let $p$ be a real polynomial on $\mathbb R^m$ of degree $\le D$ ($D\ge0$) and $B^\circ=B^\circ(c,\rho)$. Then $\{x\in B^\circ:p(x)>0\}$ has at most $(D+1)^m$ components.
*Proof.* Let $\phi(x)=p(x)(\rho^2-|x-c|^2)$, of degree $\le D+2$, and let $V_1,\dots,V_k$ be distinct components. $V_i$ is open and $\phi>0$ on it. If $y\in\partial V_i$, then $y\in\overline{B^\circ}$, $p(y)\ge0$; and $p(y)>0$, $|y-c|<\rho$ is impossible (a ball around $y$ in the set
would lie in $V_i$); so $\phi(y)=0$. Pick $y_i\in V_i$, $\delta=\min_i\phi(y_i)>0$, $\rho_1=|c|+\rho$. For $|v|<\delta/(2\rho_1+1)$ the function $\phi_v(x)=\phi(x)+v\cdot x$ satisfies $\phi_v(y_i)\geq\delta-|v|\rho_1>|v|\rho_1\ge\max_{\partial V_i}\phi_v$, so $\phi_v$ has a critical point in each
$V_i$. By Sard applied to $\nabla\phi$, choose such $v$ with $-v$ a regular value of $\nabla\phi$: then all real zeros of the system $\partial_j\phi+v_j=0$ ($1\le j\le m$, degrees $\le D+1$) are nondegenerate, and by Milnor's lemma there are at most $(D+1)^m$ of them. $\square$

**Lemma 3.2 (tall peaks).** On $\Omega_*$, let $B^\circ$ be an open ball, $P$ a real polynomial of degree $\le D$ with $|F-P|\le\tau$ on $B^\circ$. At most $2(D+1)^m$ peaks $y\in B^\circ$ satisfy $|F(y)|>2\tau$.
*Proof.* Let $y$ be such a peak and $\sigma=\operatorname{sgn}F(y)$. Then $\sigma P(y)>\tau$; let $V_y$ be the component of $\{x\in B^\circ:\sigma P(x)-\tau>0\}$ containing $y$. On $V_y$, $\sigma F\ge\sigma P-\tau>0$; $V_y$ is connected, so it lies in the component of $\mathbb R^m\setminus Z(F)$ containing $y$. By (P1)
the $V_y$ are pairwise disjoint. For each of the two signs there are at most $(D+1)^m$ of them by Lemma 3.1. $\square$

**Lemma 3.3 (pairs).** On $\Omega_*$, if $y\ne y'$ are peaks and $\|D^2F\|_{\rm op}\le K$ on the segment $[y,y']$, then $|F(y)|\le\frac K2|y-y'|^2$.
*Proof.* $y,y'$ lie in different components of $\{F\ne0\}$, so $F(w)=0$ for some $w\in[y,y']$. Taylor's formula at $y$, where $\nabla F=0$: $0=F(w)=F(y)+\frac12(w-y)^{\mathsf T}D^2F(\zeta)(w-y)$. $\square$

## 4. Growth

For $u\in\mathbb Z^m$ let $\xi_u=\sup\{|F(z)|e^{-2|\operatorname{Im}z|^2}:\operatorname{Re}z\in u+[0,1]^m\}$. By (1.1) $\xi_0\le e^{m/2}S_0$, so by stationarity $m_\xi:=\mathbb E\xi_u=\mathbb E\xi_0\le(2e)^{m/2}$; $\xi_u$ is a random variable (a supremum over a countable dense set). For $c\in\mathbb R^m$,
$w>0$ let $\mathsf M(c,w)=\max\{\xi_u:(u+[0,1]^m)\cap B(c,w)\ne\varnothing\}$. Then
$$|F(z)|\le\mathsf M(c,w)\,e^{2|\operatorname{Im}z|^2}\qquad\text{whenever }|\operatorname{Re}z-c|\le w.\tag{4.1}$$

**Lemma 4.1 (joint tails of suprema).** Let $\sigma_\xi^2=\sum_{u\in\mathbb Z^m}\exp(-\frac12(|u|-\sqrt m)_+^2)<\infty$. For every finite $U\subset\mathbb Z^m$ and numbers $t_u\ge2m_\xi$: $\mathbb P\{\xi_u>t_u\ \forall u\in U\}\le\exp(-\sum_{u\in U}t_u^2/(8\sigma_\xi^2))$.
*Proof.* Let $T=(\sum t_u^2)^{1/2}$, $\beta_u=t_u/T$. $\Upsilon=\sum_U\beta_u\xi_u$ is the supremum of the countable centred Gaussian family $\sum_U\beta_uX_u$, $X_u=\operatorname{Re}(e^{i\psi_u}F(z_u))e^{-2|\operatorname{Im}z_u|^2}$, $\psi_u\in\mathbb Q$, $z_u$ in a countable dense subset of
$\{\operatorname{Re}z\in u+[0,1]^m\}$. From $\mathbb E[\operatorname{Re}P\operatorname{Re}Q]=\frac12\operatorname{Re}(\mathbb EPQ+\mathbb EP\bar Q)$ and (1.2), $|\operatorname{Cov}(X_u,X_{u'})|\le e^{-|\operatorname{Re}z_u-\operatorname{Re}z_{u'}|^2/2}\le e^{-(|u-u'|-\sqrt m)_+^2/2}$; by Schur's test every member has variance $\le\sigma_\xi^2$ (as
$|\beta|=1$). $\mathbb E\Upsilon=m_\xi\sum\beta_u\le\sum t_u^2/(2T)=T/2$. On the event, $\Upsilon>\sum\beta_ut_u=T$, so by Borell–TIS its probability is $\le e^{-(T/2)^2/(2\sigma_\xi^2)}$. $\square$

**Lemma 4.2.** Let $x\in\mathbb R^m$, $s>0$ and suppose $|F(z)|\le M_*e^{2|\operatorname{Im}z|^2}$ whenever $|\operatorname{Re}z-x|\le s$. (a) If $T$ is the Taylor polynomial of $F$ at $x$ of degree $\le D$ and $0<\rho\le s/2$, then $|F-T|\le2M_*e^{2s^2}(\rho/s)^{D+1}$ on $B(x,\rho)$. (b) If $s\geq1$, then $\|D^2F(x)\|_{\rm op}\le2e^2M_*$.
*Proof.* For a real unit vector $e$, $g(\zeta)=F(x+\zeta e)$ is entire and $|g|\le M_*e^{2s^2}$ on $|\zeta|\leq s$. By Cauchy its Taylor coefficients satisfy $|g_j|\le M_*e^{2s^2}s^{-j}$; so for $|t|\le\rho$, $|g(t)-\sum_{j\le D}g_jt^j|\le M_*e^{2s^2}\sum_{j>D}(\rho/s)^j\le2M_*e^{2s^2}(\rho/s)^{D+1}$, which is
(a). For (b) use the radius $1$: $|e^{\mathsf T}D^2F(x)e|=|g''(0)|\le2M_*e^2$. $\square$

## 5. At least half of the peaks in a ball have small values

**Lemma 5.1.** On $\Omega_*$ let $r\ge1$, $B=B(c,r)$, let $Y'\subset Y\cap B$ be a set of peaks with $\mathcal K=|Y'|\ge r^{2m}$, and suppose $|F(z)|\le M_*e^{2|\operatorname{Im}z|^2}$ whenever $|\operatorname{Re}z-c|\le3\mathcal K^{1/(2m)}$. Put $G(y)=\log(M_*/|F(y)|)$, $y\in Y'$. Then $G\ge0$, and:
> **(H)** for all $x\in Y'$, $\rho>0$: if $n:=\#(Y'\cap B^\circ(x,\rho))\ge2$ and $\lambda:=\log\frac{n^{1/m}}{A_0\rho^2}\ge1$, then $G(y)\ge\frac18n^{1/m}\lambda$ for at least $n/2$ of the points $y\in Y'\cap B^\circ(x,\rho)$. ($A_0=2^{20}e$.)

*Proof.* $G\ge0$ is the hypothesis at $z=y$ real. Note $r\le\mathcal K^{1/(2m)}$, $\mathcal K\ge1$.
*Case $n\ge4$.* Let $D=\lfloor(n/4)^{1/m}\rfloor-1\ge0$. As $\lfloor t\rfloor\ge t/2$ for $t\ge1$ and $4^{1/m}\le2$: $\frac14n^{1/m}\le D+1\le n^{1/m}$, and $2(D+1)^m\le n/2$. Let $s=\frac12(D+1)^{1/2}\le\frac12\mathcal K^{1/(2m)}$. By $\lambda\ge1$, $\rho^2\le n^{1/m}/(eA_0)\le4(D+1)/(eA_0)\le(D+1)/16$, so $\rho\le s/2$. If
$|\operatorname{Re}z-x|\le s$ then $|\operatorname{Re}z-c|\le r+s\le3\mathcal K^{1/(2m)}$. Lemma 4.2(a) gives $|F-T|\le\tau:=2M_*e^{(D+1)/2}(4\rho^2/(D+1))^{(D+1)/2}$ on $B^\circ(x,\rho)$. By Lemma 3.2 at least $n-2(D+1)^m\ge n/2$ of the points $y\in Y'\cap B^\circ(x,\rho)$ have $|F(y)|\le2\tau$, i.e.
$$G(y)\ge\tfrac{D+1}2\log\tfrac{D+1}{4e\rho^2}-\log4\ge\tfrac{n^{1/m}}8\log\tfrac{n^{1/m}}{16e\rho^2}-\log4=\tfrac{n^{1/m}}8(\lambda+16\log2)-\log4\ge\tfrac{n^{1/m}}8\lambda .$$
(The middle inequality uses $D+1\ge n^{1/m}/4$ and that the logarithms are positive.)
*Case $n\in\{2,3\}$.* Every $y\in Y'\cap B^\circ(x,\rho)$ has another $y'$ in this set, $|y-y'|<2\rho$, $[y,y']\subset B$. On $B$, $\|D^2F\|_{\rm op}\le2e^2M_*$ by Lemma 4.2(b) ($r+1\le3\mathcal K^{1/(2m)}$). Lemma 3.3: $|F(y)|\le4e^2M_*\rho^2$, so $G(y)\ge\log\frac1{4e^2\rho^2}$. As $n^{1/m}\le\sqrt3<2$,
$\log\rho^{-2}\ge\lambda+\log(A_0/2)$; so $G(y)\ge\lambda+\log(A_0/(8e^2))\ge\lambda\ge\frac18n^{1/m}\lambda$. $\square$

*Remark.* (H) holds for every subset $Y'$ of $Y\cap B$ with $|Y'|\ge r^{2m}$ (the growth hypothesis being required with $\mathcal K=|Y'|$). This is used in Step 1 of Proposition 8.2 and in §10.

## 6. The averaging lemma

For $r>0$ put $\ell_r(x,y)=\log(1+3r/|x-y|)$, $x\neq y$.

**Lemma 6.1.** There is $a_0=a_0(m)\in(0,1)$ such that the following holds for $m\ge2$. Let $Y'\subset B(c,r)$ be finite, $\mathcal K=|Y'|\ge2$, let $G:Y'\to[0,\infty)$ satisfy (H), and assume $\lambda_B:=\log\frac{\mathcal K^{1/m}}{9A_0r^2}\ge1$. Then
$$\operatorname{avg}G\ \ge\ a_0\,\mathcal K^{1/m}\max(\lambda_B,\ \operatorname{avg}\ell_r),\tag{6.1}$$
where $\operatorname{avg}G=\mathcal K^{-1}\sum_{Y'}G$ and $\operatorname{avg}\ell_r$ is the average over ordered pairs $(x,y)\in Y'\times Y'$, $x\ne y$.

*Proof.* Let $\rho_t=3r2^{-t}$, $n_t(x)=\#(Y'\cap B^\circ(x,\rho_t))\ge1$, $\eta_t(x)=\frac{n_t(x)-1}{\mathcal K-1}\in[0,1]$, $g(t)=\operatorname{avg}_x\eta_t(x)$, $t=0,1,2,\dots$; $\lambda_t(x)=\log\frac{n_t(x)^{1/m}}{A_0\rho_t^2}$. As $|x-y|\le2r<\rho_0$: $n_0=\mathcal K$, $g(0)=1$, $\lambda_0(x)=\lambda_B$. Let $s=\operatorname{avg}G/\mathcal K^{1/m}$.

*Step 1.* Let $C_{\rm cov}$ be such that a ball of radius $\rho$ in $\mathbb R^m$ is covered by $C_{\rm cov}$ sets of diameter $<\rho$. For $y\in Y'$, $\rho>0$: $\sum_{x\in Y'\cap B^\circ(y,\rho)}\frac1{\#(Y'\cap B^\circ(x,\rho))}\le C_{\rm cov}$, because for $x$ in one of these sets $\Delta$, $\Delta\subset B^\circ(x,\rho)$, so the
$x\in\Delta$ contribute at most 1. Hence, by (H), for every $t$
$$\sum_yG(y)\ge\frac1{C_{\rm cov}}\sum_yG(y)\!\!\sum_{x:|x-y|<\rho_t}\!\!\frac1{n_t(x)}=\frac1{C_{\rm cov}}\sum_x\frac1{n_t(x)}\!\!\sum_{y:|x-y|<\rho_t}\!\!G(y)\ge\frac1{16C_{\rm cov}}\sum_xn_t(x)^{1/m}\lambda_t(x)\mathbf 1\{n_t(x)\ge2,\lambda_t(x)\ge1\}.\tag{6.2}$$
For $t=0$: $s\ge\lambda_B/(16C_{\rm cov})$; in particular $s\ge1/(16C_{\rm cov})$.

*Step 2.* Let $\gamma=m/4$. If $t\ge1$ and $\eta_t(x)\ge e^{-\gamma t}$, then $n_t(x)\ge2$, $n_t(x)=1+\eta_t(x)(\mathcal K-1)\ge\eta_t(x)\mathcal K\ge e^{-\gamma t}\mathcal K$, and $\lambda_t(x)\ge\lambda_B+(\log4-\frac14)t\ge\lambda_B+t\ge1$. So (6.2) gives
$$\operatorname{avg}\big[\eta_t^{1/m}\mathbf 1\{\eta_t\ge e^{-\gamma t}\}\big]\le w_t:=\frac{16C_{\rm cov}\,s}{\lambda_B+t}\qquad(t\ge1).\tag{6.3}$$

*Step 3.* $\max_x\eta_{t+1}(x)\le g(t)^{1/2}$: if $n_{t+1}(x)=n'$, each of the $n'$ points $y\in Y'\cap B^\circ(x,\rho_{t+1})$ has $B^\circ(y,\rho_t)\supset B^\circ(x,\rho_{t+1})$, so $n_t(y)\ge n'$ and $g(t)\ge\frac{n'}{\mathcal K}\cdot\frac{n'-1}{\mathcal K-1}\ge\eta_{t+1}(x)^2$. Put
$\theta=\frac{m-1}{2m}\in(0,\frac12)$. Splitting according to $\eta_{t+1}<e^{-\gamma(t+1)}$ or not, and writing $\eta=\eta^{1-1/m}\eta^{1/m}$ in the second case,
$$g(t+1)\le e^{-\gamma(t+1)}+g(t)^\theta w_{t+1}\qquad(t\ge0).\tag{6.4}$$

*Step 4.* Let $p=\frac1{1-\theta}=\frac{2m}{m+1}$, so $p\theta+1=p$; **$p>1$ because $m\ge2$**. (Define $w_0$ by the formula in (6.3).) We claim $g(t)\le A(w_t^p+e^{-\gamma t})$ for all $t\ge0$, $A=A(m)\geq1$. This holds for $t=0$. If it holds for $t$, then by $(a+b)^\theta\le a^\theta+b^\theta$, $w_t\le2w_{t+1}$ (as
$\lambda_B\ge1$) and Young's inequality $e^{-\gamma\theta t}w_{t+1}\le\theta e^{-\gamma t}+(1-\theta)w_{t+1}^p$,
$$g(t+1)\le e^{-\gamma(t+1)}+A^\theta\big(w_t^{p\theta}+e^{-\gamma\theta t}\big)w_{t+1}\le e^{-\gamma(t+1)}\big(1+A^\theta e^\gamma\big)+A^\theta\big(2^{p\theta}+1\big)w_{t+1}^p,$$
and since $\theta<1$ we may fix $A$ with $1+A^\theta e^\gamma\le A$, $A^\theta(2^{p\theta}+1)\le A$. This proves the claim.

*Step 5.* As $g\le1$, $w_t\le16C_{\rm cov}s/t$ and $\min(1,u+v)\le\min(1,u)+v$ for $u,v\ge0$: $\sum_{t\ge1}g(t)\le\sum_{t\ge1}\min(1,A(16C_{\rm cov}s/t)^p)+A\sum_te^{-\gamma t}\le C(1+s)\le C's$ (here $p>1$ is used; the last step by Step 1). Finally, for $x\ne y$ in $Y'$ let $\mathsf t=\#\{t\ge1:|x-y|<\rho_t\}$; then $|x-y|\ge\rho_{\mathsf t+1}$, so
$\ell_r(x,y)\le\log(1+2^{\mathsf t+1})\le(\mathsf t+2)\log2$. Averaging, $\operatorname{avg}\ell_r\le2+\sum_{t\ge1}g(t)\le C''s$. Together with Step 1 this is (6.1). $\square$

**Corollary 6.2 (selection).** In the situation of Lemma 6.1 let $k\in\mathbb N$ with $b_0k\le a_0\mathcal K^{1/m}$ ($b_0=4(m+1)$). There is $S\subset Y'$, $|S|=k$, with
$$\sum_{x\in S}G(x)-b_0\sum_{\{x,y\}\subset S}\ell_r(x,y)\ \ge\ \tfrac{a_0}2\,k\,\mathcal K^{1/m}\lambda_B .$$
*Proof.* $k\le\mathcal K$. For a uniformly random $k$-subset $S$ the expectation of the left side is $k\operatorname{avg}G-b_0\binom k2\operatorname{avg}\ell_r\ge k\operatorname{avg}G-\frac{b_0k^2}2\cdot\frac{\operatorname{avg}G}{a_0\mathcal K^{1/m}}\ge\frac k2\operatorname{avg}G\ge\frac k2a_0\mathcal K^{1/m}\lambda_B$. $\square$

## 7. Densities

**Lemma 7.1 (one box).** There is $C_1=C_1(m)$ such that for all distinct $x_1,\dots,x_k\in\mathbb R^m$ and $r>0$ the Gaussian vector $(F(x_a),\nabla F(x_a))_{a\le k}\in\mathbb R^{(m+1)k}$ is nondegenerate and its density is everywhere at most
$$C_1^{k^2}\Big(1+\frac k{r^2}\Big)^{(m+1)k^2}\exp\Big(2(m+1)\sum_{a<b}\ell_r(x_a,x_b)\Big).$$
*Proof.* For $a<b$ let $d_{ab}=|x_a-x_b|$, $e_{ab}=(x_b-x_a)/d_{ab}$. For $1\le b\le k$ put
$$h_{b,0}(x)=e^{-|x-x_b|^2/2}\prod_{a<b}\Big(1+\frac{(x-x_b)\cdot e_{ab}}{d_{ab}}\Big)^2,\qquad h_{b,j}(x)=(x-x_b)_jh_{b,0}(x)\quad(1\le j\le m).$$
These are translates of functions $e^{-|x|^2/2}p$ with polynomials $p$, so they lie in $H$. The factor with index $a$ vanishes at $x_a$; being squared, it makes $h_{b,j}$ and $\nabla h_{b,j}$ vanish at $x_a$ for $a<b$. At $x_b$: $h_{b,0}=1$, $h_{b,j}=0$, $\partial_ih_{b,j}=\delta_{ij}$. So the matrix of the
$n=(m+1)k$ functionals $u_{x_a,i}$ on the $n$ functions $h_{b,j}$, ordered in blocks, is block triangular with diagonal blocks $\begin{pmatrix}1&0\\ *&I_m\end{pmatrix}$: its determinant is 1. By (H4) and (Determinants), $\det\operatorname{Cov}\ge\prod_{b,j}\|h_{b,j}\|_H^{-2}$.
*Norms.* By (H3), (H1), $\|h_{b,j}\|_H^2=\pi^{-m}\int|p|^2e^{-|z|^2}dz$ with $|p(z)|\le(1+|z|)\prod_{a<b}(1+|z|/d_{ab})^2$. Since $1+|z|/d\le(1+3r/d)\max(1,|z|/3r)$ (clear if $|z|\le3r$; if $|z|>3r$ then $1+\frac{|z|}d\le\frac{|z|}{3r}+\frac{|z|}{3r}\cdot\frac{3r}d$),
$$\|h_{b,j}\|_H^2\le I_k\exp\Big(4\sum_{a<b}\ell_r(x_a,x_b)\Big),\qquad I_k=\pi^{-m}\int(1+|z|)^2\max(1,|z|/3r)^{4k}e^{-|z|^2}dz.$$
Using $(1+t)^2\le2+2t^2$, $\max(1,t)^{4k}\le1+t^{4k}$ and $\pi^{-m}\int|z|^{2q}e^{-|z|^2}dz=\frac{(q+m-1)!}{(m-1)!}$: $I_k\le2+2m+4(9r^2)^{-2k}(2k+m)!\le2+2m+4(2k+m)^m\big(\frac{2k}{9r^2}\big)^{2k}\le C^k(1+k/r^2)^{2k}$. The density is at most
$(2\pi)^{-n/2}(\det\operatorname{Cov})^{-1/2}\le\prod_{b,j}\|h_{b,j}\|_H\le(C^k(1+k/r^2)^{2k})^{(m+1)k/2}\exp(2(m+1)\sum_{a<b}\ell_r(x_a,x_b))$. $\square$

**Lemma 7.2 (exponential sums on discs; a Turán-type lemma).** Let $\mu_1,\dots,\mu_n\in\mathbb C$, $|\mu_i|\le\Lambda$, and let $P$ be a solution of $\prod_{i=1}^n(\frac d{d\tau}-\mu_i)P=0$ on $\mathbb C$. For $0<s\le|\tau|$: $|P(\tau)|\le n\big(\frac{|\tau|}s\big)^{n-1}e^{\Lambda(s+|\tau|)}\max_{|\zeta|\le s}|P(\zeta)|$.
*Proof.* $P(\tau)=\mu^*(e^{\tau\,\cdot})$, where $\mu^*$ is a linear functional on entire functions $\phi$ which depends only on the values $\phi^{(l)}(\mu)$, $l<$ multiplicity of $\mu$ in the list (as $\tau^le^{\mu\tau}=\partial_X^le^{\tau X}|_{X=\mu}$). Let $\mathcal Q_j(X)=\prod_{i\le j}(X-\mu_i)$, $0\le j<n$. The Newton–Hermite
interpolation polynomial $\sum_{j<n}\phi[\mu_1,\dots,\mu_{j+1}]\mathcal Q_j$ of $\phi$ has the same data as $\phi$, so $\mu^*(\phi)=\sum_{j<n}\phi[\mu_1,\dots,\mu_{j+1}]\mu^*(\mathcal Q_j)$. For $\phi=e^{\tau\,\cdot}$ the Hermite–Genocchi formula gives $|\phi[\mu_1,\dots,\mu_{j+1}]|\le\frac{|\tau|^j}{j!}e^{\Lambda|\tau|}$. Moreover
$\mu^*(X^l)=P^{(l)}(0)$, and $|P^{(l)}(0)|\le l!\,s^{-l}m_s$, $m_s=\max_{|\zeta|\le s}|P|$; hence $|\mu^*(\mathcal Q_j)|\le\sum_{l\le j}\binom jl\Lambda^{j-l}l!\,s^{-l}m_s=j!\,s^{-j}m_s\sum_{l\le j}\frac{(\Lambda s)^{j-l}}{(j-l)!}\le j!\,s^{-j}e^{\Lambda s}m_s$. Sum over $j<n$, using $|\tau|/s\ge1$. $\square$

**Lemma 7.3 (decay).** For every $A_1\ge1$ there is $C_2=C_2(A_1)$ such that: if $c\in\mathbb R^m$, $r>0$, $S\subset B(c,2r)$ is finite with $|S|\le A_1r^2$, and $h\in H_S:=\operatorname{span}\{k_{x,j}:x\in S,0\le j\le m\}$, $\|h\|_H=1$, then
$$|h(z)|e^{-|\operatorname{Im}z|^2}\le\exp\big(C_2r^2-\tfrac14|z-c|^2\big)\qquad(z\in\mathbb C^m).$$
*Proof.* By (H3) we may take $c=0$. By (H4), $h=e^{-z\cdot z/2}p$, $p(z)=\sum_{x\in S}(\alpha_x+\beta_x\cdot z)e^{x\cdot z}$ with $\alpha_x\in\mathbb R$, $\beta_x\in\mathbb R^m$. By (H2) the left side is $|p(z)|e^{-|z|^2/2}$ and $|p(z)|\le e^{|z|^2/2}$. If $|z|\le r$ the claim holds with $C_2\ge\frac14$. Let $|z|=t>r$, $z=t\zeta$, $P(\tau)=p(\tau\zeta)$.
$P$ is annihilated by $\prod_{x\in S}(\frac d{d\tau}-x\cdot\zeta)^2$, $|x\cdot\zeta|\le2r$, of order $n=2|S|\le2A_1r^2$. Lemma 7.2 with $s=r$, $\Lambda=2r$, and $\max_{|\tau|\le r}|P|\le e^{r^2/2}$ give, with $y=t/r\ge1$ and $n\le e^n$,
$$|p(z)|\le\exp\big(r^2\big[2A_1+2A_1\log y+2+2y+\tfrac12\big]\big)\le\exp\big(C_2r^2+\tfrac14r^2y^2\big),\qquad C_2:=\sup_{y\ge1}\big[2A_1+2A_1\log y+\tfrac52+2y-\tfrac{y^2}4\big]<\infty .$$
Multiply by $e^{-t^2/2}$. $\square$

**Lemma 7.4 (separated boxes are almost independent).** There is $L=L(m)\ge4$ with the following property. Let $c_i\in\mathbb R^m$, $r_i\ge1$ ($1\le i\le q$) satisfy $|c_i-c_j|\ge L(r_i+r_j)$ for $i\ne j$, and let $S_i\subset B(c_i,2r_i)$ with $1\le|S_i|\le2r_i^2$. Then the density of $(F,\nabla F)$ at the
points of $\bigcup_iS_i$ is at most $\prod_i2^{(m+1)|S_i|/2}\mathcal D_i$, where $\mathcal D_i$ is the maximum of the density of $(F,\nabla F)$ at the points of $S_i$.
*Proof.* The sets $S_i$ are disjoint. By Lemma 7.1 the representers $v_{i,1},\dots,v_{i,n_i}$ ($n_i=(m+1)|S_i|$) attached to $S_i$ form a basis of $H_i:=H_{S_i}$; let $(e_{i,a})_a$ be an orthonormal basis of $H_i$ and $v_{i,\cdot}=T_ie_{i,\cdot}$. Then
$\det\operatorname{Gram}(v_{i,\cdot})=(\det T_i)^2$ and $\det\operatorname{Gram}((v_{i,a})_{i,a})=\prod_i(\det T_i)^2\det(I+E)$, where $I+E=\operatorname{Gram}((e_{i,a})_{i,a})$ and $E$ is symmetric with zero diagonal blocks. For $i\ne j$ and unit vectors $h\in H_i$, $h'\in H_j$, by (H1), Lemma 7.3 ($A_1=2$) and
$|z-c_i|^2+|z-c_j|^2=2|z-\frac{c_i+c_j}2|^2+\frac12|c_i-c_j|^2$,
$$|\langle h,h'\rangle_H|\le\pi^{-m}e^{C_2(r_i^2+r_j^2)}\int e^{-\frac14(|z-c_i|^2+|z-c_j|^2)}dz=2^me^{C_2(r_i^2+r_j^2)-\frac18|c_i-c_j|^2}\le2^me^{-|c_i-c_j|^2/16}$$
if $L^2\ge16C_2$, because $C_2(r_i^2+r_j^2)\le C_2L^{-2}|c_i-c_j|^2$. So the block $E_{ij}$ has norm $\le2^me^{-|c_i-c_j|^2/16}$. The $c_i$ have pairwise distances $\ge2L$, so at most $(2n+3)^m$ of them lie at distance in $[2Ln,2L(n+1))$ from $c_i$, $n\ge1$. By Schur's test for block matrices
$\|E\|\le\max_i\sum_{j\ne i}\|E_{ij}\|\le2^m\sum_{n\ge1}(2n+3)^me^{-L^2n^2/4}\le\frac12$ for $L=L(m)$ large. So the eigenvalues of $I+E$ are $\ge\frac12$ and $\det(I+E)\ge\prod_i2^{-n_i}$. The maximal density is $(2\pi)^{-n/2}(\det\operatorname{Gram})^{-1/2}$, and the claim follows. $\square$

Fix $L$ from now on.

## 8. Kac–Rice for the selected peaks

**Lemma 8.1 (Kac–Rice inequality).** Let $n\ge1$, let $\mathcal U\subset(\mathbb R^m)^n$ be open with $x_a\ne x_b$ ($a\ne b$) for all $x=(x_1,\dots,x_n)\in\mathcal U$, let $\mathcal V\subset\mathcal U\times\mathbb R^n$ be open with sections $\mathcal V_x$, and $J>0$. Let $\mathcal D(x)$ be the maximum of the density
of $(F(x_a),\nabla F(x_a))_{a\le n}$ (finite by Lemma 7.1, and continuous in $x\in\mathcal U$, being $(2\pi)^{-(m+1)n/2}$ times a power of a Gram determinant; $x\mapsto|\mathcal V_x|$ is measurable by Tonelli's theorem). Let $\mathcal N$ be the number of $x\in\mathcal U$ such that $\nabla F(x_a)=0$ and $\det D^2F(x_a)\ne0$ for all $a$, $(x,(F(x_a))_a)\in\mathcal V$ and $\prod_a|\det D^2F(x_a)|<J$. Then
$$\mathbb P^*\{\mathcal N\ge1\}\le\mathbb E^*\mathcal N\le J\int_{\mathcal U}\mathcal D(x)\,|\mathcal V_x|\,dx .$$
*Proof.* Let $\Phi(x)=(\nabla F(x_a))_a:\mathcal U\to\mathbb R^{mn}$, so $|\det D\Phi(x)|=\prod_a|\det D^2F(x_a)|$, and let $\mathcal O=\{x\in\mathcal U:(x,(F(x_a))_a)\in\mathcal V,\ 0<|\det D\Phi(x)|<J\}$, a (random) open set. For $v\in\mathbb R^{mn}$ let $\mathcal N_v=\#(\mathcal O\cap\Phi^{-1}(v))$; $\mathcal N=\mathcal N_0$. If
$x^1,\dots,x^l\in\mathcal O\cap\Phi^{-1}(0)$ are distinct, disjoint neighbourhoods of them in $\mathcal O$ are mapped by $\Phi$ diffeomorphically onto neighbourhoods of $0$; so $\mathcal N\le\liminf_{v\to0}\mathcal N_v$. By the area formula, with $\mathsf B_\epsilon=\{v:|v|<\epsilon\}$,
$$\mathcal N\le\liminf_{\epsilon\to0}\frac1{|\mathsf B_\epsilon|}\int_{\mathsf B_\epsilon}\mathcal N_v\,dv=\liminf_{\epsilon\to0}\frac1{|\mathsf B_\epsilon|}\int_{\mathcal O}\mathbf 1\{|\Phi|<\epsilon\}|\det D\Phi|\,dx\le\liminf_{\epsilon\to0}\frac J{|\mathsf B_\epsilon|}\int_{\mathcal U}\mathbf 1\{|\Phi(x)|<\epsilon,\ (F(x_a))_a\in\mathcal V_x\}\,dx .$$
The right side (along $\epsilon=1/i$) is a random variable; by Fatou and Tonelli its expectation is at most $\liminf_\epsilon\frac J{|\mathsf B_\epsilon|}\int_{\mathcal U}\mathbb P\{|\Phi(x)|<\epsilon,(F(x_a))_a\in\mathcal V_x\}dx\le J\int_{\mathcal U}\mathcal D(x)|\mathcal V_x|dx$. $\square$

**Families of boxes.** Let $C_0\ge1$. We consider families $(c_i,r_i,\mathcal K_i)_{1\le i\le q}$, $q\geq1$, with
$$(\mathfrak F)\qquad c_i\in\mathbb R^m,\ r_i\ge1,\ \mathcal K_i\in\mathbb N,\quad C_0r_i^{2m}\le\mathcal K_i<C_0(3r_i)^{2m},\quad|c_i-c_j|\ge L(r_i+r_j)\ (i\ne j).$$

**Proposition 8.2.** There is $C_*=C_*(m)$ such that for every $C_0\ge C_*$ we have $\lambda_0:=\log\frac{C_0^{1/m}}{9A_0}\ge1$, and for every family with $(\mathfrak F)$
$$\mathbb P^*\{N^*(B(c_i,r_i))\ge\mathcal K_i\ \ \forall i\le q\}\le\prod_{i=1}^q2\exp\big(-c_6\mathcal K_i^{2/m}\big),\qquad c_6:=\frac{a_0\lambda_0}{144\,C_0^{1/m}} .$$
*Proof.* Put $B_i=B(c_i,r_i)$, $k_i=\lceil r_i^2\rceil\le2r_i^2$, $\mathsf Y_i=\frac{a_0}2r_i^2\mathcal K_i^{1/m}\lambda_0$, $M_i=\exp(\kappa_0\mathcal K_i^{1/m})$ with $\kappa_0=\frac{a_0}{64(m+1)}$, $w_i=3\mathcal K_i^{1/(2m)}$, $\mathsf M_i=\mathsf M(c_i,w_i)$ (§4). By $(\mathfrak F)$, $\frac19(\mathcal K_i/C_0)^{1/m}<r_i^2\le(\mathcal K_i/C_0)^{1/m}$; with
$\lambda_0\le C_0^{1/m}$, $a_0\le1$:
$$\mathsf Y_i\ge\tfrac{a_0}2\lambda_0C_0^{1/m}r_i^4,\qquad\mathsf Y_i\ge8c_6\mathcal K_i^{2/m},\qquad\mathsf Y_i\le\mathcal K_i^{2/m}.\tag{8.1}$$

*Step 1 (moderate suprema).* For $\varnothing\ne I\subset\{1,\dots,q\}$: $\ \mathbb P^*\big(\bigcap_{i\in I}\{N^*(B_i)\ge\mathcal K_i,\ \mathsf M_i\le M_i\}\big)\le\prod_{i\in I}e^{-\mathsf Y_i/4}$.
On this event (and $\Omega_*$) choose $Y_i\subset Y\cap B_i$ with $|Y_i|=\mathcal K_i$. By (4.1) and Lemma 5.1 with $M_*=M_i$ ($\mathcal K_i\ge r_i^{2m}$), $G_i(y)=\log(M_i/|F(y)|)$ is $\ge0$ on $Y_i$ and satisfies (H). Also $\lambda_{B_i}=\log(\mathcal K_i^{1/m}/(9A_0r_i^2))\ge\lambda_0\ge1$, and
$b_0k_i\le2b_0r_i^2\le a_0\mathcal K_i^{1/m}$ if $C_0^{1/m}\ge2b_0/a_0$; and $\mathcal K_i\ge C_0\ge(9eA_0)^m\ge2$. By Corollary 6.2 there are distinct $x_{i,1},\dots,x_{i,k_i}\in Y_i$ with $\sum_aG_i(x_{i,a})\ge\mathsf Y_i+b_0\sum_{a<b}\ell_{r_i}(x_{i,a},x_{i,b})$. The tuple $x=(x_{i,a})_{i\in I,a\le k_i}$ is counted by $\mathcal N$ of Lemma 8.1 for
- $\mathcal U$ = the set of tuples of distinct points with $x_{i,a}\in B^\circ(c_i,2r_i)$;
- $\mathcal V$ = the set of $(x,y)$, $x\in\mathcal U$, with $0<|y_{i,a}|<2M_i$ and $\sum_a\log\frac{2M_i}{|y_{i,a}|}>\mathsf Y_i+b_0\sum_{a<b}\ell_{r_i}(x_{i,a},x_{i,b})$ for all $i\in I$ (an open set);
- $J=2\prod_I(2e^2M_i)^{mk_i}$: indeed $|\det D^2F(x_{i,a})|\le\|D^2F(x_{i,a})\|_{\rm op}^m\le(2e^2M_i)^m$ by Lemma 4.2(b) and $r_i+1\le w_i$.

With $g=\log(2M_i/|y|)$, $\int\mathbf 1\{0<|y_a|<2M_i,\sum_ag_a>u\}dy=(4M_i)^{k_i}\int_{(0,\infty)^{k_i}}\mathbf 1\{\sum g_a>u\}e^{-\sum g_a}dg\le(4M_i)^{k_i}e^{-u/2}2^{k_i}$ ($u\ge0$). By Lemmas 7.4 and 7.1 (with $k_i/r_i^2\le2$), $\mathcal D(x)\le\prod_IC^{k_i^2}\exp(2(m+1)\sum_{a<b}\ell_{r_i}(x_{i,a},x_{i,b}))$. **As
$b_0/2=2(m+1)$, the interaction terms cancel**, and Lemma 8.1 gives the bound
$$2\prod_I\Big[C^{k_i^2}\,(Cr_i^m)^{k_i}\,M_i^{(m+1)k_i}\,e^{-\mathsf Y_i/2}\Big]\le\prod_I\exp\Big((C_3+1)r_i^4+2(m+1)\kappa_0r_i^2\mathcal K_i^{1/m}-\tfrac12\mathsf Y_i\Big),\qquad C_3=C_3(m).$$
Here $2(m+1)\kappa_0r_i^2\mathcal K_i^{1/m}=\frac{a_0}{32}r_i^2\mathcal K_i^{1/m}\le\frac1{16}\mathsf Y_i$ (as $\lambda_0\ge1$), and $(C_3+1)r_i^4\le\frac1{16}\mathsf Y_i$ by (8.1) if $\frac{a_0}2\lambda_0C_0^{1/m}\ge16(C_3+1)$. This proves Step 1.

*Step 2 (large suprema).* For $I\subset\{1,\dots,q\}$: $\ \mathbb P\{\mathsf M_i>M_i\ \forall i\in I\}\le\prod_{i\in I}e^{-\mathsf Y_i}$. (The balls $B(c_i,w_i)$ may overlap, since $w_i/r_i$ depends on $C_0$ while $L$ does not.)
Let $U_i=\{u\in\mathbb Z^m:(u+[0,1]^m)\cap B(c_i,w_i)\ne\varnothing\}$; $|U_i|\le C\mathcal K_i^{1/2}$. On the event there are $u_i\in U_i$ with $\xi_{u_i}>M_i$. Fix a choice $(u_i)_{i\in I}$, let $U=\{u_i\}$, and for $u\in U$ let $I_u=\{i\in I:u_i=u\}$ and $i(u)\in I_u$ an index with maximal $\mathcal K_i$. For $i\in I_u$, $|c_i-u|\le w_{i(u)}+\sqrt m$, and
the $c_i$ are 2-separated, so $|I_u|\le C\mathcal K_{i(u)}^{1/2}$. By (8.1), $\mathsf Y_i+\log|U_i|\le C\mathcal K_i\le C\mathcal K_{i(u)}$ for $i\in I_u$. Hence $\sum_{i\in I_u}(\mathsf Y_i+\log|U_i|)\le C_4\mathcal K_{i(u)}^{3/2}\le M_{i(u)}^2/(8\sigma_\xi^2)$, provided $C_0$ is so large that for all $\mathcal K\ge C_0$
$$e^{\kappa_0\mathcal K^{1/m}}\ge2m_\xi\quad\text{and}\quad e^{2\kappa_0\mathcal K^{1/m}}\ge8\sigma_\xi^2C_4\mathcal K^{3/2}.\tag{8.2}$$
By Lemma 4.1, $\mathbb P\{\xi_{u_i}>M_i\,\forall i\in I\}\le\mathbb P\{\xi_u>M_{i(u)}\,\forall u\in U\}\le\prod_{u\in U}e^{-M_{i(u)}^2/(8\sigma_\xi^2)}\le\prod_{i\in I}e^{-\mathsf Y_i}|U_i|^{-1}$. Sum over the $\prod_I|U_i|$ choices.

*Step 3.* Splitting according to the set $I$ of indices with $\mathsf M_i\le M_i$ and using $\min(x,y)\le\sqrt{xy}$, the probability in question is at most $\sum_I\min\big(\prod_{i\in I}e^{-\mathsf Y_i/4},\prod_{i\notin I}e^{-\mathsf Y_i}\big)\le\sum_I\prod_ie^{-\mathsf Y_i/8}=2^q\prod_ie^{-\mathsf Y_i/8}$. Use (8.1). $\square$

## 9. Big boxes, the union bound, and Theorems 1 (first part) and 2

**9.1 Selected boxes.** Let $\mathcal C\subset\mathbb Z^m$ be finite and nonempty and $C_0\ge C_*$. We work on $\Omega_*$. Let $Y_{\mathcal C}=Y\cap\bigcup_{a\in\mathcal C}Q_a$ (a finite set), $\operatorname{load}(A)=\#(Y_{\mathcal C}\cap A)\le N^*(A)$, and let $c_a$ be the centre of $Q_a$, so $Q_a\subset B(c_a,\sqrt m)$. Let
$\mathcal R=\{\sqrt m\,3^j:j\ge0\}$ and $M_0:=C_0m^m$. A cell $a\in\mathcal C$ is *loaded* if $N^*(Q_a)\ge M_0$. For a loaded cell put
$$r_a=\max\{r\in\mathcal R:\operatorname{load}(B(c_a,r))\ge C_0r^{2m}\},$$
which exists because $r=\sqrt m$ is admissible and the load is bounded by $|Y_{\mathcal C}|$. Order the loaded cells by decreasing $r_a$ (ties broken by the lexicographic order) and select greedily: $a$ is selected if $|c_a-c_{a'}|\ge L(r_a+r_{a'})$ for all previously selected $a'$. Let $X_a=\operatorname{load}(B(c_a,r_a))$ if $a$ is selected, and $X_a=0$ for
all other $a\in\mathcal C$.

(9.1) $\displaystyle\sum_{a\in\mathcal C}N^*(Q_a)\mathbf 1\{N^*(Q_a)\ge M_0\}\le C_L\sum_{a\in\mathcal C}X_a$, $\ C_L=(6L+3)^{2m}$. *Proof.* For a loaded $a$ there is a selected $a'$ with $r_{a'}\ge r_a$ and $|c_a-c_{a'}|\le2Lr_{a'}$ (itself, if selected). So $Q_a\subset B(c_{a'},2Lr_{a'}+\sqrt m)\subset B(c_{a'},(2L+1)r_{a'})$. Let $r$ be the smallest
element of $\mathcal R$ with $r\ge(2L+1)r_{a'}$; then $r_{a'}<r<3(2L+1)r_{a'}$, and by maximality of $r_{a'}$, $\operatorname{load}(B(c_{a'},r))<C_0r^{2m}\le C_LC_0r_{a'}^{2m}\le C_LX_{a'}$. Attach each loaded $a$ to one such $a'$ and sum over $a'$ (the $Q_a$ are disjoint).

(9.2) For $\mathcal B\subset\mathcal C$ and integers $\mathcal K_a\ge1$ ($a\in\mathcal B$): $\ \mathbb P^*\{X_a=\mathcal K_a\ \forall a\in\mathcal B\}\le\prod_{a\in\mathcal B}2e^{-c_6\mathcal K_a^{2/m}}\mathbf 1\{\mathcal K_a\ge M_0\}$. *Proof.* Suppose $X_a=\mathcal K_a\ge1$. Then $a$ is selected and $\mathcal K_a\ge\operatorname{load}(Q_a)\geq M_0$. By maximality of $r_a$,
$\mathcal K_a\le\operatorname{load}(B(c_a,3r_a))<C_0(3r_a)^{2m}$, and $\mathcal K_a\ge C_0r_a^{2m}$; as $\mathcal R$ is geometric with ratio 3, **$r_a$ is determined by $\mathcal K_a$**. So on the event the family $(c_a,r_a,\mathcal K_a)_{a\in\mathcal B}$ is a fixed family with $(\mathfrak F)$, and $N^*(B(c_a,r_a))\ge\mathcal K_a$; apply Proposition 8.2. (If the fixed family violates $(\mathfrak F)$, the event is empty.)

**Lemma 9.1.** Let $\varepsilon_0=\varepsilon_0(C_0)=2\sum_{\mathcal K\ge M_0}\mathcal K\exp(-\frac34c_6\mathcal K^{2/m})$. Then $\varepsilon_0(C_0)\to0$ as $C_0\to\infty$, and for every $x>0$ with $\varepsilon_0|\mathcal C|\le x/2$: $\ \mathbb P^*\{\sum_{a\in\mathcal C}X_a\ge x\}\le\exp(-\frac{c_6}8x^{2/m})$.
*Proof.* Let $\vartheta=2/m\in(0,1]$, $\theta=\frac{c_6}4x^{\vartheta-1}$. For $\mathcal K\ge1$, $\theta\min(\mathcal K,x)\le\frac{c_6}4\min(\mathcal K,x)^\vartheta\le\frac{c_6}4\mathcal K^\vartheta$ (as $\min(\mathcal K,x)^{1-\vartheta}\le x^{1-\vartheta}$), and $e^t-1\le te^t$; so
$e^{\theta\min(X_a,x)}\le1+\sum_{\mathcal K\ge1}\mathbf 1\{X_a=\mathcal K\}\,\theta\mathcal K\,e^{\frac{c_6}4\mathcal K^\vartheta}$. Expand the product over $a\in\mathcal C$, use the subadditivity of $\mathbb E^*$ and (9.2):
$$\mathbb E^*\prod_{a\in\mathcal C}e^{\theta\min(X_a,x)}\le\sum_{\mathcal B\subset\mathcal C}\ \sum_{(\mathcal K_a)\in\mathbb N^{\mathcal B}}\ \prod_{a\in\mathcal B}\theta\mathcal K_ae^{\frac{c_6}4\mathcal K_a^\vartheta}2e^{-c_6\mathcal K_a^\vartheta}\mathbf 1\{\mathcal K_a\ge M_0\}=(1+\theta\varepsilon_0)^{|\mathcal C|}\le e^{\theta\varepsilon_0|\mathcal C|}\le e^{\theta x/2}.$$
If $\sum X_a\ge x$ then $\sum\min(X_a,x)\ge x$. So the probability is $\le e^{-\theta x+\theta x/2}=e^{-\theta x/2}=\exp(-\frac{c_6}8x^\vartheta)$. *Smallness of $\varepsilon_0$:* let $\Theta=\frac34c_6C_0^{2/m}=\frac{a_0}{192}\lambda_0C_0^{1/m}$. For $\Theta\ge1$ and $\mathcal K\ge M_0\ge C_0$, $\frac34c_6\mathcal K^{2/m}=\Theta(\mathcal K/C_0)^{2/m}\ge\frac\Theta2+\frac12(\mathcal K/C_0)^{2/m}$, so
$\varepsilon_0\le2e^{-\Theta/2}\sum_{\mathcal K\ge1}\mathcal Ke^{-\frac12(\mathcal K/C_0)^{2/m}}\le CC_0^2e^{-\Theta/2}\to0$. $\square$

**9.2 Proof of Theorem 2.** (i) Given $\eta$, take $C_0\ge C_*$ with $\varepsilon_0(C_0)\le\eta/(2C_L)$, $M=\lceil M_0\rceil$, and $x=\eta|\mathcal C|/C_L$. By (9.1) the event is contained in $\{\sum X_a\ge x\}$, and Lemma 9.1 gives the bound $\exp(-\frac{c_6}8C_L^{-2/m}(\eta|\mathcal C|)^{2/m})$.
(ii) Fix $C_0=C_0(m)\ge C_*$ with $\varepsilon_0(C_0)\le1/(2C_L)$. Let $\mathcal C'=\{a\in\mathcal C:\kappa_a\ge M_0\}$, $\mathsf K'=\sum_{\mathcal C'}\kappa_a$. If $\mathcal C'\ne\varnothing$, apply 9.1 to the family $\mathcal C'$ instead of $\mathcal C$: on the event all cells of $\mathcal C'$ are loaded, so by (9.1) $\sum_{\mathcal C'}X_a\ge x:=\mathsf K'/C_L$, and $\varepsilon_0|\mathcal C'|\le\varepsilon_0\mathsf K'\le x/2$.
Lemma 9.1: $\mathbb P^*\le\exp(-c\,\mathsf K'^{2/m})$, $c=\frac{c_6}8C_L^{-2/m}$; this also holds if $\mathcal C'=\varnothing$. Since $t\mapsto t^{2/m}$ is subadditive, $(\sum_{\mathcal C}\kappa_a)^{2/m}\le\mathsf K'^{2/m}+(M_0|\mathcal C|)^{2/m}\le\mathsf K'^{2/m}+M_0|\mathcal C|$. So the claim holds with $C=e^{cM_0}$. $\square$

**9.3 Proof of (OBT) (Theorem 1, first part).** Let $m=2$, $L\ge1$ (the side of the boxes; in this paragraph the separation constant of §7 plays no role), $D_{\rm O}=\sqrt2(L+2)$, and let $\mathcal C$ be $D_{\rm O}$-separated. $A_c:=\{a\in\mathbb Z^2:Q_a\cap\Lambda(c,L)\ne\varnothing\}\subset c+[-\frac L2-1,\frac L2]^2$ has at most $(L+2)^2$ elements, and the sets $A_c$ are pairwise
disjoint because $|c-c'|_\infty\ge L+2$ for $c\ne c'$. By (P2), $N(F;\Lambda(c,L))\le N^*(\Lambda(c,L))\le\sum_{a\in A_c}N^*(Q_a)$; so on the event in question there are $a_c\in A_c$ with $N^*(Q_{a_c})\ge\kappa_c:=\lceil k_c/(L+2)^2\rceil$ for all $c$. (The counts in the closed squares are random variables: $N(F;\Lambda(c,L))$ is the decreasing limit of the counts in the open squares of side $L+\frac1i$; see §11.1.) Theorem 2(ii) with $m=2$ and a union bound over the choices:
$\mathbb P\{\dots\}\le\prod_c(L+2)^2Ce^{-c'\kappa_c}\le\prod_cC_{\rm O}e^{-c_{\rm O}k_c}$. $\square$

*The second part of Theorem 1* now follows from `targets/nodal-concentration-bf/constructor_B.md`, Theorem 10.2 ((OBT) ⇒ target (U); audited). It is also the case $m=2$ of Theorem 3, whose proof in §11 is independent of that file.

## 10. One box: proof of Theorem 4

Let $B=B(0,1)$, $r=1$, $\mathcal K=\kappa$; we may assume $\kappa\ge\kappa_1$, $\kappa_1=\kappa_1(m)$ large. Then $\lambda_B=\log(\kappa^{1/m}/(9A_0))\ge\frac1{2m}\log\kappa$. Let $k=\lfloor c_7\kappa^{1/m}\rfloor$ with $c_7\in(0,a_0/b_0]$ chosen below, $\kappa_1$ so large that $k\ge\frac{c_7}2\kappa^{1/m}\geq1$; $M_*=\exp(\kappa^{1/m})$, $\mathsf Y=\frac{a_0}2k\kappa^{1/m}\lambda_B$.
On $\{N^*(B)\ge\kappa,\ \mathsf M(0,3\kappa^{1/(2m)})\le M_*\}\cap\Omega_*$ choose $\kappa$ peaks in $B$; Lemma 5.1 and Corollary 6.2 give distinct peaks $x_1,\dots,x_k$ among them with $\sum_a\log(M_*/|F(x_a)|)\ge\mathsf Y+b_0\sum_{a<b}\ell_1(x_a,x_b)$. Apply Lemma 8.1 as in Step 1 of Proposition 8.2, with $\mathcal U$ = distinct points of $B^\circ(0,2)$ and Lemma 7.1 with
$r=1$: the probability of this event is at most
$$2\,(2e^2M_*)^{mk}\,C^k\,C_1^{k^2}(1+k)^{(m+1)k^2}\,(8M_*)^k\,e^{-\mathsf Y/2}\le2\exp\Big(C_5k^2\log(2+k)+(m+1)k\kappa^{1/m}-\tfrac{a_0}4k\kappa^{1/m}\lambda_B\Big).$$
As $k\le c_7\kappa^{1/m}$ and $\log(2+k)\le2\log\kappa\le4m\lambda_B$, the first term is $\le4mC_5c_7k\kappa^{1/m}\lambda_B\le\frac{a_0}{16}k\kappa^{1/m}\lambda_B$ for $c_7:=\min(a_0/b_0,a_0/(64mC_5))$; the second is $\le\frac{a_0}{16}k\kappa^{1/m}\lambda_B$ for $\kappa_1$ large, since $\lambda_B\to\infty$. So the probability is $\le2\exp(-\frac{a_0}8k\kappa^{1/m}\lambda_B)\le2\exp(-c\kappa^{2/m}\log\kappa)$.
By Lemma 4.1 (one cell at a time) $\mathbb P\{\mathsf M(0,3\kappa^{1/(2m)})>M_*\}\le C\kappa^{1/2}\exp(-e^{2\kappa^{1/m}}/(8\sigma_\xi^2))$, which is smaller for $\kappa_1$ large. $\square$

## 11. The bulk: proof of Theorem 3

§§11.1–11.7 are self-contained (Gaussian isoperimetry); they use neither the planar proof cited in §9.3 nor `targets/rm-upper-tail/`. §11.8 (Theorem 7) uses one statement of the latter file, its Proposition 4.1. Let $m\ge2$.

**11.1 Stability of components.** For $k\ge1$, $f\in C^1(\mathbb R^k)$, $K\subset\mathbb R^k$ and $\mu>0$ we say that $f$ is *$\mu$-regular on $K$* if $\max(|f|,|\nabla f|)\ge3\mu$ on $K$.

**Lemma 11.1.** Let $K\subset\mathbb R^k$ be compact, $0<\beta\le1$, $K_\beta=\{d(\cdot,K)\le\beta\}$, $f,g\in C^2(\mathbb R^k)$, $\mu>0$, $|f-g|<\beta\mu$ and $|\nabla f-\nabla g|<\mu$ on $K_\beta$, and let $g$ be $\mu$-regular on $K_\beta$. Then there is an injective map from the set of components of $Z(f)$
contained in $K$ into the set of components of $Z(g)$ contained in $\{d(\cdot,K)<\beta\}$.
*Proof.* Let $f_t=g+t(f-g)$, $0\le t\le1$; on $K_\beta$, $\max(|f_t|,|\nabla f_t|)\ge2\mu$. Let $\chi\in C_c^\infty((-\mu,\mu))$, $0\le\chi\le1$, $\chi=1$ on $[-\frac\mu2,\frac\mu2]$, $O=\operatorname{int}K_\beta$, and $v_t=-\chi(f_t)(f-g)\nabla f_t/|\nabla f_t|^2$ on $O$ ($:=0$ where $|f_t|\ge\mu$). As $|\nabla f_t|\ge2\mu$
where $|f_t|<\mu$, $v$ is $C^1$ in $(t,x)$ and $|v_t|\le\beta/2$. For $x\in K$ the solution of $\dot x=v_t(x)$, $x(1)=x$, followed back to $t=0$, moves by at most $\beta/2$; so it exists and stays in $\{d(\cdot,K)\le\beta/2\}\subset O$. Let $\varphi(x)=x(0)$; $\varphi$ is continuous and injective on $K$. Along solutions $q(t)=f_t(x(t))$ satisfies
$\dot q=(f-g)(x(t))(1-\chi(q))$, so $q\equiv0$ if $q$ vanishes at one time. Hence $\varphi(K\cap Z(f))\subset Z(g)$, and forward solutions starting on $Z(g)$ end on $Z(f)$.
Let $\Gamma\subset K$ be a component of $Z(f)$. $A=\varphi(\Gamma)$ is compact, connected and contained in $Z(g)\cap\{d(\cdot,K)\le\beta/2\}$; let $\Gamma'$ be the component of $Z(g)$ containing it. $A$ is relatively open in $\Gamma'$: let $y=\varphi(x)$, $x\in\Gamma$. By continuous dependence the forward solutions starting (at $t=0$) in a neighbourhood $W$ of $y$ exist up to
$t=1$ in $O$; let $\psi:W\to O$ be the (continuous) time-one map, $\psi(y)=x$. As $\nabla g(y)\ne0$, $Z(g)$ is locally connected near $y$; let $W'\subset W\cap Z(g)$ be a connected relatively open neighbourhood of $y$ in $Z(g)$. $\psi(W')\subset Z(f)$ is connected and contains $x$, so $\psi(W')\subset\Gamma\subset K$, and going back, $W'=\varphi(\psi(W'))\subset A$. So $A$ is open and
closed in $\Gamma'$, i.e. $\varphi(\Gamma)=\Gamma'$. The map $\Gamma\mapsto\varphi(\Gamma)$ is injective because $\varphi$ is. $\square$

*Measurability.* Let $\mathcal R_k=\{f\in C^2(\mathbb R^k):|f|+|\nabla f|>0\text{ on }\mathbb R^k\}$, a Borel subset of the separable Fréchet space $C^2(\mathbb R^k)$ (a countable intersection of open sets, one for each ball). For bounded open $U$, $f\mapsto N(f;U)$ is lower semicontinuous on $\mathcal R_k$: if $\Gamma_1,\dots,\Gamma_n\subset U$ are components of $Z(f)$ (they
are compact), apply Lemma 11.1 with $K=\bigcup\Gamma_i$, small $\beta$ with $K_\beta\subset U$, and $\mu$ with $\max(|f|,|\nabla f|)\ge4\mu$ on $K_\beta$: every $g$ close to $f$ in $C^1(K_\beta)$ is $\mu$-regular on $K_\beta$ and has $N(g;U)\ge n$. So the counts $N(F;U)$, and those of the restrictions of $F$ to affine subspaces, are random variables (Lemma 1.1).

**11.2 Lemma 11.2.** There is $C_6=C_6(m)$ with $\sum_{u\in\mathbb Z^m}\sup_{u+[0,1]^m}(|h|+|\nabla h|)^2\le C_6\|h\|_H^2$ for all $h\in H$.
*Proof.* $h$ is entire, so $|h|^2$ is subharmonic on $\mathbb C^m\cong\mathbb R^{2m}$; with Cauchy's estimate for $\nabla h$ on polydiscs of radius $1/(2\sqrt m)$, $|h(x)|^2+|\nabla h(x)|^2\le C\sup_{|z-x|\le1/2}|h(z)|^2\le C\int_{|z-x|<1}|h|^2dz$ for $x\in\mathbb R^m$. So the sum is at most $C\int_{|\operatorname{Im}z|<1}|h|^2dz\le Ce^2\int|h|^2e^{-2|\operatorname{Im}z|^2}dz=C\|h\|_H^2$ by (H1)
(each $z$ is used by at most $4^m$ cells). $\square$

**11.3 Tiles.** Let $s\in\mathbb N$, $s\ge6$; for $j\in\mathbb Z^m$ let $Q_{(j)}=sj+[0,s)^m$, $\bar Q_{(j)}$ its closure, $Q^\circ_{(j)}$ its interior, $Q^1_{(j)}=\{d(\cdot,\bar Q_{(j)})<1\}$ (open, convex), $\bar Q^1_{(j)}$ its closure. For a face $\sigma$ of $\bar Q_{(j)}$ with $1\le\dim\sigma\le m-1$ let $\operatorname{aff}\sigma$ be its affine hull, $\sigma^\circ$ its relative interior, and
$\sigma^1=\{x\in\operatorname{aff}\sigma:d(x,\sigma)<1\}$. $f|_\sigma$ denotes the restriction of $f$ to $\operatorname{aff}\sigma\cong\mathbb R^{\dim\sigma}$. Put
$$a_j(f)=N(f;Q^\circ_{(j)}),\quad a_j^1(f)=N(f;Q^1_{(j)}),\quad b_j(f)=1+\sum_\sigma N(f|_\sigma;\sigma^\circ),\quad b^1_j(f)=1+\sum_\sigma N(f|_\sigma;\sigma^1)$$
(sums over the faces of $\bar Q_{(j)}$ of dimensions $1,\dots,m-1$). We say that $f$ is *$\mu$-good at $j$* if $f$ is $\mu$-regular on $\bar Q^1_{(j)}$ and every $f|_\sigma$ is $\mu$-regular on $\overline{\sigma^1}$.

**Lemma 11.3 (decomposition).** Almost surely, for every bounded open convex $S'\subset\mathbb R^m$, with $J'=\{j:\bar Q_{(j)}\cap S'\ne\varnothing\}$ and every $M\geq1$,
$$N(F;S')\le\sum_{j\in J'}\min(a_j(F),M)+\sum_{j\in J'}\min(b_j(F),M)+\sum_{j\in J'}(N^*(Q_{(j)})-M)_+.\tag{11.1}$$
*Proof.* We work on $\Omega_*$, assuming also that $F\ne0$ at all points of $\mathbb Z^m$ and (R1) for the restrictions $F|_\sigma$. A component $\Gamma\subset S'$ of $Z(F)$ has $x_\Gamma\in S'$ by (P2); assign it to the $j\in J'$ with $x_\Gamma\in Q_{(j)}$, and let $N_j$ be the number of components assigned to $j$. Then $N_j\le N^*(Q_{(j)})$ and $N_j\le a_j+b_j'$, where $b_j'$ counts the
$\Gamma$ assigned to $j$ with $\Gamma\not\subset Q^\circ_{(j)}$. We show $b_j'\le b_j(F)$ below. Then: if $a_j\le M$ and $b_j\le M$, $N_j\le\min(a_j,M)+\min(b_j,M)$; otherwise $N_j\le N^*(Q_{(j)})\le M+(N^*(Q_{(j)})-M)_+\le\min(a_j,M)+\min(b_j,M)+(N^*(Q_{(j)})-M)_+$. Sum over $j$.
*(1) Components $\Gamma$ meeting $\partial Q_{(j)}$.* Let $\sigma$ be a face of $\bar Q_{(j)}$ of minimal dimension met by $\Gamma$, $1\le\dim\sigma\le m-1$ ($F\ne0$ at the vertices). By minimality $\Gamma$ does not meet the relative boundary of $\sigma$. Take $x\in\Gamma\cap\sigma=\Gamma\cap\sigma^\circ$ and let $\Gamma_x$ be the component of $Z(F|_\sigma)$ containing $x$. $\Gamma_x\subset Z(F)$ is connected and
meets $\Gamma$, so $\Gamma_x\subset\Gamma$; if $\Gamma_x\not\subset\sigma^\circ$, then $\Gamma_x$ (connected) meets the relative boundary of $\sigma$, a contradiction. So $\Gamma_x$ is counted by $N(F|_\sigma;\sigma^\circ)$; $\Gamma\mapsto(\sigma,\Gamma_x)$ is injective. So there are at most $b_j(F)-1$ such $\Gamma$.
*(2) Components assigned to $j$, not contained in $Q^\circ_{(j)}$ and not meeting $\partial Q_{(j)}$.* Such a $\Gamma$ is disjoint from $\bar Q_{(j)}$. $\bar Q_{(j)}$ is connected and contains $x_\Gamma\in\Omega_\Gamma\subset D_\Gamma$, so $\bar Q_{(j)}\subset D_\Gamma$. There is at most one such $\Gamma$: let $\Gamma'\ne\Gamma$ be another. If $\Gamma'\subset D_\Gamma$, then $x_\Gamma\in\Omega_\Gamma\subset E_{\Gamma'}$ by (2.1), contradicting
$x_\Gamma\in\bar Q_{(j)}\subset D_{\Gamma'}$; likewise $\Gamma\subset D_{\Gamma'}$ is impossible. So $\Gamma'\subset E_\Gamma$ and $\Gamma\subset E_{\Gamma'}$; then $D_\Gamma$ is connected, disjoint from $\Gamma'$, and its closure meets the open set $E_{\Gamma'}$, so $D_\Gamma\subset E_{\Gamma'}$, contradicting $\bar Q_{(j)}\subset D_\Gamma\cap D_{\Gamma'}$. Hence $b_j'\le b_j(F)$. $\square$

**11.4 Means and the law of large numbers.** (a) By (NS) with the cube and stationarity, $t^{-m}\mathbb EN(F;(0,t)^m)\to\nu$; so $\mathbb Ea^1_0(F)\le\mathbb EN(F;(-1,s+1)^m)\le(\nu+\eta)s^m$ for $s\ge s_0(\eta)$.
(b) $\mathbb Eb_0^1(F)\le C_7s^{m-1}$, $C_7=C_7(m)$. Indeed for $\dim\sigma=1$ the mean number of zeros of $F$ on a segment of length $s+2$ is $(s+2)/\pi$ (Rice). For $2\le k=\dim\sigma\le m-1$, $F|_\sigma$ is the Bargmann–Fock field on $\mathbb R^k$, $N(F|_\sigma;\sigma^1)$ is at most the number of its peaks in the convex set $\sigma^1$, which is covered by at most $(s+4)^k$ unit cells, and
$\mathbb E^*N^*(Q_a)\le\sum_{\kappa\ge1}Ce^{-c\kappa^{2/k}}<\infty$ for every unit cell $Q_a$ of $\mathbb R^k$ by Theorem 2(ii) in dimension $k$ (one cell).
(c) *Mixing.* Let $\Psi$ be a bounded Borel function on $C^2(\mathbb R^m)$ and $c(j)=\operatorname{Cov}(\Psi(F),\Psi(F(\cdot+sj)))$. Then $c(j)\to0$ as $|j|\to\infty$: approximate $\Psi(F)$ in $L^2$ by bounded continuous functions of finitely many values $F(x_1),\dots,F(x_n)$ (these values generate the $\sigma$-field); for such functions the claim holds because
$(F(x_i))_i,(F(x_i+sj))_i$ converge jointly in law to two independent copies. Hence, for finite $J_n\subset\mathbb Z^m$ with $|J_n|\to\infty$, $\operatorname{Var}\big(|J_n|^{-1}\sum_{j\in J_n}\Psi(F(\cdot+sj))\big)\le|J_n|^{-2}\sum_{j,j'\in J_n}|c(j-j')|\to0$.

**11.5 Proof of Theorem 3.** Let $\varepsilon>0$, $\eta=\varepsilon/10$. Choose in this order:
1. $s\ge6$ with $\mathbb Ea^1_0(F)\le(\nu+\eta)s^m$ and $C_7s^{m-1}\le\frac\eta{16}s^m$ (11.4(a), (b)).
2. $M=s^mM_\eta$, with $M_\eta$ the number $M$ of Theorem 2(i) for $\eta$.
3. $\delta=\eta s^m/(4M)$.
4. $\mu>0$ with $\mathbb P\{F\text{ is not }\mu\text{-good at }0\}\le\delta/8$. This is possible: as $\mu\downarrow0$ these events decrease to the event that $F$ and $\nabla F$ have a common zero in the compact set $\bar Q_{(0)}^1$, or that some $F|_\sigma$ and its gradient have a common zero in $\overline{\sigma^1}$ (compactness), which has probability 0 by Lemma 1.1.
5. $R_0$ large (below).

Let $S'=RS$, $J=J'$ as in Lemma 11.3. If $B(0,d_S)\subset S$, then $\bigcup_{j\in J}\bar Q_{(j)}\subset RS+B(0,\sqrt ms)\subset(R+\sqrt ms/d_S)S$ (convexity), so
$$\operatorname{vol}(RS)\le s^m|J|\le\Big(1+\frac{\sqrt ms}{d_SR}\Big)^m\operatorname{vol}(RS).\tag{11.2}$$

*The typical event.* Let $\mathcal A\subset C^2(\mathbb R^m)$ be the set of all $f\in\mathcal R_m$ with $f|_\sigma\in\mathcal R_{\dim\sigma}$ for all faces $\sigma$ of all tiles, and
$$\#\{j\in J:f\text{ is not }\mu\text{-good at }j\}\le\delta|J|,\qquad\sum_{j\in J}\min(a_j^1(f),M)\le(\nu+2\eta)s^m|J|,\qquad\sum_{j\in J}b_j^1(f)\le\eta s^m|J|.$$
$\mathcal A$ is a Borel set (§11.1, *Measurability*). By stationarity and Markov, the first condition fails with probability $\le\frac18$ and the third with probability $\le\frac1{16}$. The second fails with probability $\to0$ as $R\to\infty$ by 11.4(c) and Chebyshev, since $\mathbb E\min(a^1_j(F),M)\le(\nu+\eta)s^m$. So $\mathbb P\{F\in\mathcal A\}\ge\frac12$ for $R\ge R_0$.

*Isoperimetry.* Let $\varrho^2=\delta\mu^2|J|/(2^mC_6)$. By the Gaussian isoperimetric inequality on $C^2(\mathbb R^m)$, outside an event of outer probability $\le e^{-\varrho^2/2}$ we have $F=g+h$ with $g\in\mathcal A$, $h\in H$, $\|h\|_H\le\varrho$. Fix such a realisation, on which moreover Lemma 11.3 holds. Let $J_1$ be the set of $j\in J$ with
$\sup_{\bar Q^1_{(j)}}(|h|+|\nabla h|)\ge\mu$. For each $j\in J_1$ some unit cell $u+[0,1]^m$ meeting $\bar Q^1_{(j)}$ has $\sup(|h|+|\nabla h|)\ge\mu$, and a unit cell meets $\bar Q^1_{(j)}$ for at most $2^m$ indices $j$ (as $s\ge6$). By Lemma 11.2, $\mu^2|J_1|\le2^mC_6\varrho^2$, i.e. $|J_1|\le\delta|J|$. If $j\in J\setminus J_1$ and $g$ is $\mu$-good at $j$, then
Lemma 11.1 with $\beta=1$, first for $f=F$, $K=\bar Q_{(j)}$, then for the restrictions to $\operatorname{aff}\sigma$ and $K=\sigma$ (the gradient of $h|_\sigma$ is a projection of $\nabla h$), gives $a_j(F)\le a_j^1(g)$ and $b_j(F)\le b_j^1(g)$. The other indices $j\in J$ number at most $2\delta|J|$. Therefore
$$\sum_{j\in J}\min(a_j(F),M)+\sum_{j\in J}\min(b_j(F),M)\le(\nu+2\eta)s^m|J|+\eta s^m|J|+4\delta M|J|=(\nu+4\eta)s^m|J|.\tag{11.3}$$

*Tails.* $Q_{(j)}$ is the disjoint union of $s^m$ unit cells $Q_a$, so $(N^*(Q_{(j)})-M)_+\le\sum_{Q_a\subset Q_{(j)}}(N^*(Q_a)-M_\eta)_+$. By Theorem 2(i) applied to the $s^m|J|$ cells contained in $\bigcup_JQ_{(j)}$: $\ \sum_{j\in J}(N^*(Q_{(j)})-M)_+\le\eta s^m|J|$ outside an event of outer probability $\le\exp(-c(\eta s^m|J|)^{2/m})$.

*Conclusion.* Outside these two events, (11.1), (11.3) and (11.2) give $N_S(R;F)\le(\nu+5\eta)s^m|J|\le(\nu+6\eta)\operatorname{vol}(RS)<(\nu+\varepsilon)\operatorname{vol}(RS)$ for $R\ge R_0$. Since $s^m|J|\ge\operatorname{vol}(S)R^m$, the exceptional probability is at most $e^{-c'R^m}+e^{-c'R^2}\le Ce^{-c'R^2}$, $c'>0$ depending on $m,\varepsilon,S$. $\square$

**11.6 Proof of Theorem 6.** Let $\kappa>0$ with $(\kappa/2\pi)^m\ge2(\nu+\varepsilon)$, $u(x)=\sum_{i=1}^m\cos(\kappa x_i)-(m-\frac12)$, and for $n\in\mathbb Z^m$ let $p_n=\frac{2\pi}\kappa n$, $P_n=p_n+[-\frac\pi{2\kappa},\frac\pi{2\kappa}]^m$ (disjoint cubes). Then $u(p_n)=\frac12$, and $u\le-\frac12$ on $\partial P_n$, because there one of
the cosines vanishes. Let $\mathsf A>0$ with $\mathbb P\{\sup_{P_0}|F|\ge\mathsf A/8\}\le\frac18$. As $\int\cos(\kappa y_i)e^{-|x-y|^2/2}dy=(2\pi)^{m/2}e^{-\kappa^2/2}\cos(\kappa x_i)$, the bounded function
$\mathsf w(y)=\mathsf A(2\pi)^{-m/2}\big(e^{\kappa^2/2}\sum_i\cos(\kappa y_i)-(m-\frac12)\big)$ satisfies $\int\mathsf w(y)K(x,y)dy=\mathsf Au(x)$. Let $h_R(x)=\int_{RS+B(0,d)}\mathsf w(y)K(x,y)dy$. Then $h_R\in H$, $\|h_R\|_H^2=\iint\mathsf w(y)\mathsf w(y')K(y,y')dydy'\le C'R^m$ ($R\ge1$), and for
$d=d(\kappa,m)$ large $|h_R-\mathsf Au|\le\|\mathsf w\|_\infty\int_{|y|>d}e^{-|y|^2/2}dy\le\mathsf A/8$ on $RS$. If $P_n\subset RS$ and $\sup_{P_n}|F|<\mathsf A/8$, then $f=F+h_R$ is $>0$ at $p_n$ and $<0$ on $\partial P_n$; so $f$ has a zero in $\operatorname{int}P_n$, and the component of $Z(f)$ through it does not meet $\partial P_n$, i.e. lies in
$\operatorname{int}P_n$. The number $T_R$ of $n$ with $P_n\subset RS$ satisfies $T_R/\operatorname{vol}(RS)\to(\kappa/2\pi)^m$. By Markov, with probability $\ge\frac12$ at most $\frac14T_R$ of these $n$ have $\sup_{P_n}|F|\ge\mathsf A/8$, and then $N_S(R;f)\ge\frac34T_R>(\nu+\varepsilon)\operatorname{vol}(RS)$ for $R\ge R_0$. With
$\mathcal E=\{N_S(R;\cdot)>(\nu+\varepsilon)\operatorname{vol}(RS)\}$ and $\hat h\sim N(0,\|h_R\|_H^2)$ the linear functional attached to $h_R$, the Cameron–Martin formula and Cauchy–Schwarz give
$\frac12\le\mathbb P\{F+h_R\in\mathcal E\}=\mathbb E[\mathbf 1_{\mathcal E}(F)e^{\hat h-\|h_R\|^2/2}]\le\mathbb P\{F\in\mathcal E\}^{1/2}e^{\|h_R\|_H^2/2}$, so $\mathbb P\{F\in\mathcal E\}\ge\frac14e^{-\|h_R\|_H^2}\ge\frac14e^{-C'R^m}$. $\square$

**11.7 The core estimate on faces.** Let $m\ge3$, $2\le k\le m-1$, $N_0\in\mathbb N$, $\ell_0=1/N_0$. A $k$-face is $\tau=v+\sum_{i\in I}[0,\ell_0]e_i$, $v\in\ell_0\mathbb Z^m$, $|I|=k$; $\tau^\circ$ is its relative interior, $\operatorname{aff}\tau\cong\mathbb R^k$. $F|_\tau$, the restriction of $F$ to $\operatorname{aff}\tau$, is a Bargmann–Fock
field on $\mathbb R^k$; let $N^*_\tau$ be the number of peaks of $F|_\tau$ in the half-open face $v+\sum_I[0,\ell_0)e_i$.

**Proposition 11.4.** For every $\eta>0$ there are $M,P_1,c$ depending on $m,\ell_0,\eta$ such that for every finite nonempty set $\mathcal T$ of $k$-faces
$$\mathbb P^*\Big\{\sum_{\tau\in\mathcal T}N^*_\tau\mathbf 1\{N^*_\tau\ge M\}\ge\eta|\mathcal T|\Big\}\le P_1\exp\big(-c(\eta|\mathcal T|)^{2/k}\big).$$
*Proof.* *Classes.* Let $p=p(m)\in\mathbb N$ with $\sum_{0\ne n\in\mathbb Z^{m-k}}e^{-p^2|n|^2/2}\le\frac12$. Put $\tau,\tau'$ in the same class if they have the same $I$ and their transversal coordinates $(v_i)_{i\notin I}\in\ell_0\mathbb Z^{m-k}$ agree mod $p$; there are $P_1=\binom mk(pN_0)^{m-k}$ classes. The faces of one class lie in parallel planes
$E_j=\{(x,t_j):x\in\mathbb R^k\}$ (coordinates in $I$ first), with distinct $t_j\in\mathbb R^{m-k}$ whose differences lie in $p\mathbb Z^{m-k}$. *Decoupling of parallel planes.* $\mathbb EF(x,t_i)F(y,t_j)=e^{-|x-y|^2/2}A_{ij}$, $A_{ij}=e^{-|t_i-t_j|^2/2}$, and $A-\frac12I\ge0$ by the choice of $p$. By the Schur product theorem
$e^{-|x-y|^2/2}(A-\frac12I)_{ij}$ is a covariance, so
$$(F(\cdot,t_j))_j\overset d=\big(2^{-1/2}F_j+F_j'\big)_j,\qquad F_j\ \text{independent Bargmann–Fock fields on }\mathbb R^k,\quad(F'_j)_j\ \text{Gaussian, independent of }(F_j)_j.\tag{11.4}$$
*The argument of §§4–9 for one class,* in dimension $k$, for all planes simultaneously. Boxes are now $B_i\subset E_{j(i)}$, balls of $\mathbb R^k$ with centre $c_i$ and radius $r_i$; in $(\mathfrak F)$ (with $k$ in place of $m$) the separation $|c_i-c_{i'}|\ge L(k)(r_i+r_{i'})$ is required only if $j(i)=j(i')$. Lemmas 5.1, 6.1 and Corollary 6.2 are applied in each plane separately.
(1) *Suprema:* the variables $\xi_{u,j}=\sup\{|F(z,t_j)|e^{-2|\operatorname{Im}z|^2}:\operatorname{Re}z\in u+[0,1]^k\}$, $u\in\mathbb Z^k$, satisfy Lemma 4.1 for arbitrary distinct pairs $(u,j)$ with $\frac32\sigma_\xi^2$ in place of $\sigma_\xi^2$, since the covariances in its proof get the additional factor $A_{jj'}$ and $\sum_{j'}A_{jj'}\le\frac32$.
(2) *Densities:* the density of the vector $(F(x_a,t_{j_a}),\nabla_xF(x_a,t_{j_a}))_a$ is, by (11.4), at most the maximum of the density of $2^{-1/2}(F_{j_a}(x_a),\nabla F_{j_a}(x_a))_a$ (adding an independent vector does not increase the maximum of a density), which is a product over the planes; in each plane Lemmas 7.1 and 7.4 apply. The factor $2^{-1/2}$ costs $2^{(k+1)/2}$ for each point. This and the $\frac32$ in (1) only change $C_3$, (8.2) and $C_*(k)$. (3) Lemma 8.1 holds
with $\Phi=(\nabla_xF(x_a,t_{j_a}))_a$ (points with the same $j_a$ being distinct), same proof. (4) So Proposition 8.2 holds, with the bound $\prod_i2\exp(-c_6\mathcal K_i^{2/k})$; in its Step 2 the cells are pairs $(u,j)$, and the boxes using the same pair lie in the same plane, hence have 2-separated centres. (5) In §9.1 replace the cells $Q_a$ by the half-open faces of the class (each lies in
the ball $B(c_\tau,\sqrt k)$ of its plane, and they are disjoint) and make the selection in each plane separately; (9.1), (9.2) and Lemma 9.1 hold with $\mathcal C$ = the set $\mathcal T'$ of faces of the class that belong to $\mathcal T$.
*Conclusion.* If the event occurs, then for some class $\sum_{\tau\in\mathcal T'}N^*_\tau\mathbf 1\{N_\tau^*\ge M\}\ge\eta|\mathcal T|/P_1$. Take $C_0$ with $\varepsilon_0(C_0)\le\eta/(2P_1C_L)$, $M=\lceil C_0k^k\rceil$, and apply Lemma 9.1 with $x=\eta|\mathcal T|/(P_1C_L)$ ($\varepsilon_0|\mathcal T'|\le\varepsilon_0|\mathcal T|\le x/2$). Sum over the classes. $\square$

**11.8 Proof of Theorem 7.** Fix $N_0$ with $\ell_0\sqrt m<\delta$. "Face" means a face of the complex of 11.7, of dimension between $1$ and $m-1$. Put $N_\tau=N(F|_\tau;\tau^\circ)$ (for $\dim\tau=1$: the number of zeros of $F$ in $\tau^\circ$). Tiles are as in 11.3; $\mathcal T_j$ is the set of faces contained in $\bar Q_{(j)}$, $n_s=|\mathcal T_0|$;
$S'=RS$, $J=J'$; $\mathcal T_\partial$ is the set of faces contained in $\bigcup_{j\in J}\partial Q_{(j)}$, so $|\mathcal T_\partial|\le C(\ell_0)s^{m-1}|J|$.
*Decomposition.* Almost surely
$$N^{\ge\delta}_S(R;F)\le\sum_{j\in J}\min(a_j(F),M)+\sum_{j\in J}\sum_{\tau\in\mathcal T_j}(N_\tau-M/n_s)_++\sum_{\tau\in\mathcal T_\partial}\min(N_\tau,M_1)+\sum_{\tau\in\mathcal T_\partial}(N_\tau-M_1)_+ .\tag{11.5}$$
Indeed, let $\Gamma\subset RS$ be a component of diameter $\ge\delta$. If $\Gamma$ meets $\bigcup_J\partial Q_{(j)}$, take a face $\tau\in\mathcal T_\partial$ of minimal dimension met by $\Gamma$ ($F\ne0$ at the vertices); as in Lemma 11.3(1), $\Gamma$ contains a component of $Z(F|_\tau)$ contained in $\tau^\circ$. So these $\Gamma$ number at most $\sum_{\mathcal T_\partial}N_\tau$. Otherwise
$\Gamma\subset Q^\circ_{(j)}$ for one $j\in J$; as $\operatorname{diam}\Gamma>\ell_0\sqrt m$, $\Gamma$ is not contained in an open $m$-cube of the complex, so it meets a face in $\mathcal T_j$, and in the same way the number of these $\Gamma$ is at most $\min(a_j(F),\sum_{\mathcal T_j}N_\tau)\le\min(a_j(F),M)+(\sum_{\mathcal T_j}N_\tau-M)_+$.
*Tails.* Each face belongs to at most $2^m$ of the $\mathcal T_j$. For $2\le k\le m-1$ and $\dim\tau=k$, $N_\tau\le N^*_\tau$, and Proposition 11.4 (applied to the $k$-faces of $\bigcup_J\mathcal T_j$, at most $n_s|J|$ of them) shows: for every $\eta'>0$ and $M_1\ge M_1(\eta',\ell_0,m)$, $\sum(N_\tau-M_1)_+\le\eta'n_s|J|$ outside an event of outer probability
$\le C\exp(-c|J|^{2/k})$. For $k=1$ the same holds with $\exp(-c|J|)$: by `targets/rm-upper-tail/constructor_A.md`, Proposition 4.1 (audited), $\mathbb E\exp(\theta\sum_{e\in E}N_e)\le C^{|E|}$ for all finite sets $E$ of edges of our complex (its parameter, the maximal number of midpoints in a closed unit cube, is here $(2N_0+1)^m$, because the midpoints are distinct points of $\frac1{2N_0}\mathbb Z^m$; $\theta,C$ depend on $m,\ell_0$), so $\mathbb E\exp(\theta\sum_{E}(N_e-M_1)_+)\le\sum_{E'\subset E}e^{-\theta M_1|E'|}C^{|E'|}=(1+Ce^{-\theta M_1})^{|E|}$; use Chebyshev.
*Truncated terms.* Let $\eta=\varepsilon/10$. As in 11.4, $\mathbb E\sum_{\mathcal T_\partial}N(F|_\tau;\tau^1)\le C(\ell_0)s^{m-1}|J|$; choose $s$ with $\mathbb Ea_0^1(F)\le(\nu+\eta)s^m$ and this mean $\le\frac\eta{16}s^m|J|$; then $\eta'=\eta s^m/(2^{m+1}mn_s)$, $M_1$ as above, $M=n_sM_1$; $\delta'=\eta s^m/(2(M+n_sM_1))$; $\mu$ such that $F$ is $\mu$-regular on
$\bar Q^1_{(0)}$ and all $F|_\tau$, $\tau\in\mathcal T_0$, are $\mu$-regular on $\overline{\tau^1}$ with probability $\ge1-\delta'/8$. The isoperimetric argument of 11.5, with $\delta'$ in place of $\delta$, with "good at $j$" referring to $\bar Q^1_{(j)}$ and to all $\tau\in\mathcal T_j$, and with the third condition in the definition of $\mathcal A$ replaced by $\sum_{\mathcal T_\partial}N(f|_\tau;\tau^1)\le\eta s^m|J|$, gives: outside
an event of outer probability $\le e^{-c|J|}$, the first and third sums in (11.5) are together at most $(\nu+2\eta)s^m|J|+\eta s^m|J|+2\delta'|J|(M+n_sM_1)=(\nu+4\eta)s^m|J|$. The second and fourth sums are at most $(2^m+1)(m-1)\eta'n_s|J|\le\eta s^m|J|$ outside the tail events. So $N_S^{\ge\delta}(R;F)\le(\nu+5\eta)s^m|J|\le(\nu+\varepsilon)\operatorname{vol}(RS)$ for large
$R$, outside events of total outer probability $\le Ce^{-cR^m}+C\sum_{k=2}^{m-1}\exp(-cR^{2m/k})\le C'\exp(-c'R^{2m/(m-1)})$ (as $\frac{2m}{m-1}\le m$ for $m\ge3$). $\square$

## 12. Extensions: proof of Theorem 5

Let $\varrho,a,b,\ell$ be as in Theorem 5, $m\ge2$, and $f:=F_\varrho-\ell$, where $\mathbb EF_\varrho(x)F_\varrho(y)=\int e^{i(x-y)\cdot\xi}\varrho(\xi)d\xi$. In this section constants may depend on $m,\ell,a,b,c_\varrho,C_\varrho$. For $t>0$ let $F^{(t)}(x)=F(x/\sqrt{2t})$, $F$ the Bargmann–Fock field; its
spectral density is $g_t(\xi)=(t/\pi)^{m/2}e^{-t|\xi|^2}$. So $c'g_a\le\varrho\le C'g_b$ a.e., with $c'=c_\varrho(\pi/a)^{m/2}$, $C'=C_\varrho(\pi/b)^{m/2}$. We list the changes; everything not mentioned is unchanged, with $F$ replaced by $f$ (peaks are defined for the components of $Z(f)=\{F_\varrho=\ell\}$; §§2, 3 are
statements about any $C^\infty$ function with the properties (R1), (R2)).

- **(M1) Decomposition.** $F_\varrho\overset d=\sqrt{c'}F^{(a)}+F'$ with $F'$ an independent stationary Gaussian field with spectral density $\varrho-c'g_a\ge0$. Lemma 1.1 holds for $f$: in its proof condition on $F'$ and write $f=\sqrt{c'}F^{(a)}+(F'-\ell)$, using the terms $\varphi_0(x/\sqrt{2a})$, $\varphi_j(x/\sqrt{2a})$ of the series of
  $F^{(a)}$ (for (R2) on $|x|<\sqrt{2a}$, then stationarity). The restriction of $F_\varrho$ to a coordinate plane of dimension $k$ has the spectral density $\int\varrho(\xi',\xi'')d\xi''$, which lies between constant multiples of $e^{-a|\xi'|^2}$ and $e^{-b|\xi'|^2}$: *the class is stable under restriction*.
- **(M2) Complexification, growth.** $\mathbb E|\partial^\alpha F_\varrho(0)|^2=\int\xi^{2\alpha}\varrho\le C'\int\xi^{2\alpha}g_b=C'\prod_i(2\alpha_i-1)!!\,(2b)^{-|\alpha|}\le C'\alpha!\,b^{-|\alpha|}$. So $S_0^2:=\sum_\alpha(b/2)^{|\alpha|}(\partial^\alpha F_\varrho(0))^2/\alpha!$ has mean $\le2^mC'$, the Taylor series of $F_\varrho$ converges on $\mathbb C^m$
  (to $F_\varrho$ on $\mathbb R^m$: the Taylor series of $x\mapsto e^{ix\cdot\xi}$ converges in $L^2(\varrho)$, locally uniformly in $x$), and $|F_\varrho(z)|\le S_0\big(\sum_\alpha(2/b)^{|\alpha|}|z^\alpha|^2/\alpha!\big)^{1/2}=S_0e^{|z|^2/b}$. With $\mathsf a:=2/b$ put $\xi_u=\sup\{|F_\varrho(z)|e^{-\mathsf a|\operatorname{Im}z|^2}:\operatorname{Re}z\in u+[0,1]^m\}$; $m_\xi=\mathbb E\xi_0<\infty$. By
  the spectral representation, for finite sums $\mathbb E|\sum_jw_jF_\varrho(z_j)|^2=\int|\sum_jw_je^{iz_j\cdot\xi}|^2\varrho(\xi)d\xi\le C'\,\mathbb E|\sum_jw_jF^{(b)}(z_j)|^2$ ($w_j\in\mathbb C$, $z_j\in\mathbb C^m$), and by (1.2) $|\mathbb EF^{(b)}(z)\overline{F^{(b)}(w)}|\le\exp(-\frac{|\operatorname{Re}z-\operatorname{Re}w|^2}{4b}+\frac{|\operatorname{Im}z|^2+|\operatorname{Im}w|^2}{2b})$. As
  $\mathsf a\ge\frac1{2b}$, the variance bound in the proof of Lemma 4.1 holds with $\sigma_\xi^2=C'\sum_ue^{-(|u|-\sqrt m)_+^2/(4b)}$, and Lemma 4.1 holds for $F_\varrho$.
- **(M3) Level.** $|f(z)|\le(\mathsf M(c,w)+|\ell|)e^{\mathsf a|\operatorname{Im}z|^2}$ for $|\operatorname{Re}z-c|\le w$. Lemma 4.2 holds for $f$ with $e^{\mathsf as^2}$ in place of $e^{2s^2}$ and $\|D^2f(x)\|_{\rm op}\le2e^{\mathsf a}M_*$. In Lemma 5.1 take $s^2=\frac{D+1}{2\mathsf a}$ and assume the growth bound for $|\operatorname{Re}z-c|\le w_{\mathcal K}:=3\max(1,\mathsf a^{-1/2})\mathcal K^{1/(2m)}$; then
  (H) holds with a constant $A_0=A_0(\mathsf a)$. In Proposition 8.2 and §10 the events $\{\mathsf M_i\le M_i\}$ are replaced by $\{\mathsf M_i+|\ell|\le M_i\}$; on the complement $\mathsf M_i>M_i-|\ell|\ge M_i/2$ for $C_0$ (resp. $\kappa_1$) large, which only changes (8.2).
- **(M4) Densities.** If $X=X_0+X_1$ with independent summands and $X_0$ has a density bounded by $\mathcal D$, so has $X$. By (M1) the density of $(f(x_j),\nabla f(x_j))_j$ is at most that of $(\sqrt{c'}F^{(a)},\sqrt{c'}\nabla F^{(a)})$ at the same points (a constant shift does not change the maximum), i.e. at most $C^k$ times that of $(F,\nabla F)$ at the points
  $x_j'=x_j/\sqrt{2a}$. With $r'=r/\sqrt{2a}$, $\ell_{r'}(x_i',x_j')=\ell_r(x_i,x_j)$, so Lemma 7.1 holds with $1+2ak/r^2$ in place of $1+k/r^2$; Lemma 7.4 holds with the same proof ($|S_i|\le2r_i^2=4ar_i'^2$, so $A_1=\max(1,4a)$; the centres $c_i'$ have distances $\ge L(r_i'+r_j')\ge2L/\sqrt{2a}$), with $L=L(m,a)$.
- **(M5) Core.** With (M1)–(M4), Proposition 8.2, §9 and §10 hold with the same proofs; $A_0,\sigma_\xi,w_i,L,C_L,C_*$ now depend also on $\ell,a,b,c_\varrho,C_\varrho$ and are still fixed before $C_0$ ($a_0$ in Lemma 6.1 does not depend on $A_0$). This gives Theorem 2, (OBT) for $m=2$, and Theorem 4 for $f$.
- **(M6) Cameron–Martin norm.** The Cameron–Martin space of $F_\varrho$ is $H_\varrho=\{h=\int e^{ix\cdot\xi}\hat h(\xi)d\xi:\hat h(-\xi)=\overline{\hat h(\xi)},\ \|h\|^2_{H_\varrho}=\int|\hat h|^2/\varrho<\infty\}$, and $\|h\|_{H_\varrho}^2\ge C'^{-1}\int|\hat h|^2/g_b=C'^{-1}\|h\|^2_{H_{g_b}}$. As $\|h\|_{H_{g_b}}=\|h(\sqrt{2b}\,\cdot)\|_H$, Lemma 11.2 holds for $H_\varrho$ (under
  $x\mapsto x/\sqrt{2b}$ each unit cell is mapped into boundedly many unit cells, each of which is used boundedly often).
- **(M7) Bulk.** $\mathsf g(t)=\mathbb EN(f;(0,t)^m)\le(t+1)^m\sup_a\mathbb E^*N^*(Q_a)<\infty$ (Theorem 2(ii) for $f$ and one cell), and $\mathsf g(t)\ge\lfloor t/s\rfloor^m\mathsf g(s)$ for $t\geq s$ because disjoint translates of $(0,s)^m$ fit into $(0,t)^m$ (stationarity). Hence $\liminf t^{-m}\mathsf g(t)\ge\sup_ss^{-m}\mathsf g(s)$: the limit $\nu(\varrho,\ell)$ exists and is finite, and 11.4(a) holds with it. 11.4(b): for
  $\dim\sigma=1$ the mean number of $\ell$-crossings on a segment is finite and proportional to its length (Rice), for $\dim\sigma\ge2$ use (M1) (stability under restriction) and Theorem 2(ii) in dimension $\dim\sigma$. 11.4(c): the covariance of $F_\varrho$ tends to 0 at infinity by the Riemann–Lebesgue lemma. In 11.5 the isoperimetric inequality is applied to the law of $F_\varrho$, with Cameron–Martin space $H_\varrho$, and to the set $\{\phi:\phi-\ell\in\mathcal A\}$; a.s. $F_\varrho\ne\ell$ on $\mathbb Z^m$. The rest of §11.1–11.5 is unchanged. $\square$

*Remark.* For $F$ and $\ell=0$, (M7) also proves the existence of $\nu$ without (NS).

## 13. What was changed with respect to `targets/NATURAL_SPEED_BRIEF.md`

1. **Averaging lemma (brief (4.1)): correct**, with the bookkeeping of Lemma 6.1 (open balls, $\rho_t=3r2^{-t}$, threshold $e^{-\gamma t}$, $\gamma=m/4$). Clusters at arbitrarily small distances and $n_t\in\{2,3\}$ are covered because (H) includes the pair bound (Lemma 3.3) for every scale. The induction needs $p\theta+1=p$ and $w_t\le2w_{t+1}$, i.e. $\lambda_B\ge1$.
2. **Kergin–window lemma: not needed for $q=2$, replaced.** The brief's interpolation argument is replaced by a direct proof that the spans $H_{S_i}$ of the evaluation functionals of separated boxes are almost orthogonal in $H$ (Lemmas 7.3, 7.4). The only analytic input is a one-variable Turán-type inequality for exponential sums on discs (Lemma 7.2), whose constant does not depend on
   the positions of the nodes. This even removes the factor $e^{Ck_ir_i^2}$ from the brief's (5.1), and no conjugation is needed.
3. **Large suprema.** The brief's weighted Lipschitz functional $(\sum_i\theta_i\mathsf M_i^2)^{1/2}$ is replaced by a choice of one unit cell $u_i$ for each box and joint tails over *distinct cells* (Step 2 of Proposition 8.2). This handles the overlap of the balls $B(c_i,w_i)$, whose radius depends on $C_0$. The exponent $2|\operatorname{Im}z|^2$ (true growth $|\operatorname{Im}z|^2$)
   makes $\xi_u$ finite, with an explicit bound for its mean.
4. **Union bound.** The radius of a selected box is a function of its load, so the union is over cells and loads only; for $m\ge3$ the dyadic pigeonholing is replaced by the exponential-moment computation of Lemma 9.1, valid for every $m\ge2$; no residue classes and no separation of the given cells are needed.
5. **Bulk: a statement of the brief is false for $m\ge3$.** §0 of the brief says that in the existing files every term except the truncated sum runs at the speed of the volume. This is true for $m=2$ ([CB] Theorem 10.2). For $m\ge3$ it is not: in [RM] §5 the face terms (E1$_k$), $2\le k\le m-1$, run only at speed $R^{m/k}$, and $R^{m/(m-1)}\ll R^2$. So the core
   estimate together with [RM] would *not* give speed $R^2$ (for $m=3$: only $R^{3/2}$). The analogous face terms of `kostlan-upper-tail/constructor_A.md` (§12.7) and `bandlimited-upper-tail/constructor_A.md` (§13) have the same exponents $1/k$. The decomposition in §8 of the brief avoids this, because the face counts are truncated together with the cell counts; it is carried out in full in §11, with a
   stability lemma proved by a flow, mixing instead of truncated fields, and the count of components that surround a tile (Lemma 11.3(2)).
6. **One box:** $k\asymp\kappa^{1/m}$ points (not $r^2$) give the factor $\log\kappa$ (§10).

*The six suspicious places of §10 of the brief.* (1) (4.1): correct, Lemma 6.1. (2) Kergin–window lemma: not used, and **not checked here**; a constructor who needs it for $q=1$ cannot rely on this file. (3) (5.1) for $q=1$, conjugation: does not occur for $q=2$; not checked. (4) Order of the constants: §0; the point to watch is that $L$ is fixed before $C_0$ while the radius $w_i$ of
the growth hypothesis depends on $C_0$, see item 3. (5) Kac–Rice off the diagonal: Lemma 8.1, with nondegeneracy from Lemma 7.1. (6) Bulk files: item 5.

## 14. For the auditor: the steps to attack first

1. **Lemma 6.1**, Steps 2–5: the truncation $\eta_t\ge e^{-\gamma t}$, the interpolation $\eta\le(\max\eta)^{1-1/m}\eta^{1/m}$, the induction, and $p=\frac{2m}{m+1}>1$. Numerical test on nested clusters with the critical profile in `code_A/checks.py` (4), (4b) [numerical].
2. **Proposition 8.2, Step 1**, with Lemma 8.1 and Lemmas 7.3–7.4: the exact cancellation of $\sum\ell_{r_i}$ between the density bound (exponent $2(m+1)$) and the volume of the set of values (exponent $b_0/2$), the size of $\mathcal D(x)$ for many boxes, and the independence of $L$ from $C_0$.
3. **§9.1 and Lemma 9.1**: (9.2) (is the family $(c_a,r_a,\mathcal K_a)$ determined by the loads? are the selected boxes separated as in $(\mathfrak F)$?), and $\varepsilon_0(C_0)\to0$ although $c_6\to0$ as $C_0\to\infty$.
Further places: Lemma 11.3(2) (at most one surrounding component with peak in the tile), Lemma 11.1, the decoupling (11.4) of parallel planes and the list (1)–(5) in Proposition 11.4 (used only for Theorem 7), and (M2), (M4) in §12.

*Numerical checks* [numerical; evidence only] ($m=2$; `code_A/checks.py`, `code_A/checks_exact.py`, outputs `checks.out`, `checks_exact.out`).
(1) Lemma 7.1: for 25 configurations of $k\le12$ points (uniform, collinear, clustered at distance $10^{-6}$, in pairs at distance $10^{-9}$, multi-scale; one sample each) $-\frac12\log\det\operatorname{Cov}\le6\sum\ell_r$, so the lemma holds with room.
(2) Lemma 7.2: in three runs of 400 random examples, among them nearly confluent ones, the largest ratio of the left to the right side was $0.997$ (the archived run, the only one with a fixed seed, gives $0.962$).
(3) Lemma 7.4: two boxes with $r_1=2$, $r_2=1$ and $4+2$ points at distance $L(r_1+r_2)$, one sample for each of ten parameter pairs: the smallest eigenvalue of $I+E$ is at least $0.68$ for $L=1.5$ and at least $0.9999$ for $L\ge2$.
(4) Lemma 6.1: only the implication (6.2) $\Rightarrow$ (6.1) is tested, with $A_0$ replaced by $1$ and the constants $1/(16C_{\rm cov})$, $a_0$ dropped. The ratio of the two sides is between $1.0$ and $2.6$ for ten configurations of 1500 points. Two more strongly contracted hierarchical configurations of the first run gave no information, because their points coincided in double
precision; they were removed from `checks.py`, and six configurations of this type (contraction $2^{-14}$ to $2^{-300}$ per generation, 700 points) were run in exact integer arithmetic instead: ratio between $1.7$ and $8.2$. (4b) For nested clusters with the critical profile the ratio decreases to a positive limit as the number of scales grows to $10^6$ (for $m=2$: $0.560$, limit
$2/\zeta(\frac43)\approx0.555$).

*Internal checks.* Two separate line-by-line readings commissioned by the constructor (§§0–10; §§11–12 with Corollary 8) found no fatal error; their remarks, all minor, are incorporated. They do not replace the hostile audit and the blind reconstruction of `targets/ROLES.md`. The proofs of the three repository results that are quoted ([CB] Theorem 10.2, [RM] Proposition 4.1, sheet item
(16)) were not rechecked, only their statements.

## 15. Literature

Two web searches on 21 December 2026 ("exponential concentration, upper tail, number of nodal components, Bargmann–Fock field, 2026" and "exponential moments, tail bound, overcrowding, number of critical points, stationary Gaussian field, 2025–2026"); the results were read in excerpts only. The remaining information is taken from the literature sections of
`targets/nodal-concentration-bf/constructor_B.md` §2 and `targets/rm-upper-tail/constructor_A.md` §8. A full literature check has not been made.
- McAuley, arXiv:2601.04002v2: laws of large numbers, CLT and super-polynomial concentration for component counts; no exponential bound.
- Beliaev–Muirhead–Rivera (arXiv:1811.08169) and Rivera–Vanneuville: lower tails. Lakshmi Priya, arXiv:2012.10302: exponential concentration for Laplace eigenfunctions only.
- Beliaev–McAuley–Muirhead, arXiv:2205.09085, 2303.07823: third moments of critical point counts, CLT, variance. Gass–Stecconi, arXiv:2305.17586 and Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226: finiteness of all moments and cumulant asymptotics for critical points, without growth rate in the order.
- Hegde, arXiv:2612.12353: holes in the set of critical points (a lower-tail statement).

No exponential upper tail at the speed of the volume for the nodal component count of a planar non-eigenfunction field was found. Verdict: Theorems 1–7 are NEW AS FAR AS WE CAN TELL (the shift argument for Theorem 6 is standard). Ingredients that are classical in spirit: low-degree approximation plus Bézout (Kostlan rarefaction literature, cited in [CB] §2), Turán-type inequalities for exponential
sums, products of linear factors as test functions for Gaussian densities at clustering points (compare Gass–Stecconi, Ancona–Letendre), Gaussian isoperimetry for nodal counts (Nazarov–Sodin 2009; Rozenshein; Priya).

## 16. Claim ledger

| # | claim | tag | where |
|---|---|---|---|
| 1 | Peaks: injectivity, distinct nodal domains, (2.1) | [proved] | Lemma 2.1 |
| 2 | At most $2(D+1)^m$ tall peaks; pair bound | [proved] | Lemmas 3.1–3.3 |
| 3 | Joint tails of complex suprema over arbitrary distinct unit cells | [proved] | Lemma 4.1 |
| 4 | (H): at least half of $n$ peaks in a ball of radius $\rho$ have $\log(M_*/\lvert F\rvert)\ge\frac18n^{1/m}\log\frac{n^{1/m}}{A_0\rho^2}$ | [proved] | Lemma 5.1 |
| 5 | Averaging lemma and selection of $k$ peaks | [proved] | Lemma 6.1, Cor. 6.2 |
| 6 | Density of $(F,\nabla F)$ at $k$ points; almost independence of separated boxes | [proved] | Lemmas 7.1–7.4 |
| 7 | Kac–Rice inequality; joint tails for separated boxes of variable size | [proved] | Lemma 8.1, Prop. 8.2 |
| 8 | **Theorem 2** (core estimate and joint tails, $m\ge2$) | [proved] | §9 |
| 9 | **Theorem 1**: (OBT), $m=2$, and the upper tail at speed $R^2$ (volume speed) | [proved] | §9.3; [CB] Thm 10.2, or independently §11 |
| 10 | **Theorem 3**: upper tail at speed $R^2$ in every dimension $m\ge2$ | [proved] | §11 |
| 11 | **Theorem 4**: one-box tail $C\exp(-c\kappa^{2/m}\log\kappa)$ | [proved] | §10 |
| 12 | **Theorem 5**: all levels; spectral densities between two Gaussians | [proved] | §12 |
| 13 | **Theorem 6**: lower bound $\frac14e^{-CR^m}$ for the upper tail, every $\varepsilon>0$; so the speed $R^2$ is exact for $m=2$ | [proved] | §11.6 |
| 14 | **Theorem 7**: components of diameter $\ge\delta$, speed $R^{2m/(m-1)}$, $m\ge3$ (volume speed for $m=3$) | [proved] | §§11.7, 11.8; edges: [RM] Prop. 4.1 |
| 15 | **Corollary 8**: two-sided concentration at volume speed, $m=2$, all levels | [proved], given sheet item (16) | §0 |
| 16 | Upper tail at the speed $R^m$ for all components, $m\ge3$ | open | §18 |
| 17 | Numerical checks of Lemmas 6.1, 7.1, 7.2, 7.4 (`code_A/`) | [numerical] | §14; evidence only |

"[proved]" means: complete proof in this file, not yet audited. [CB] = `targets/nodal-concentration-bf/constructor_B.md`; [RM] = `targets/rm-upper-tail/constructor_A.md`.

## 17. Proposed text for the N095 sheet

*New item (next free number; written here as (25)):*

```latex
\item[(25)] \emph{The upper tail for the Bargmann--Fock field at speed $R^2$.} Let $m\ge2$, let $F$ be a centred stationary Gaussian field on $\R^m$ with
a spectral density $p(\xi)=p(-\xi)$ satisfying $c_0e^{-a|\xi|^2}\le p(\xi)\le C_0e^{-b|\xi|^2}$ for some $a\ge b>0$, $C_0\ge c_0>0$ (for example the
Bargmann--Fock field), let $\ell\in\R$ and $\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;(0,t)^m)$ (the limit exists). For every bounded open convex set
$S\ni0$ and every $\varepsilon>0$ there are $C,c,R_0>0$ with
\[
\P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}\qquad(R\ge R_0).
\]
For $m=2$ this is the speed of the volume. Together with the lower tail in (16) it gives, for $m=2$, every $\ell$ and every $\varepsilon>0$,
\[
\P\Big\{\Big|\frac{N_S(R;F-\ell)}{\operatorname{vol}(RS)}-\nu(\ell)\Big|>\varepsilon\Big\}\le Ce^{-cR^2},
\]
which answers part (a) of the Problem for these planar fields. For the Bargmann--Fock field and $\ell=0$ the speed $R^2$ of the upper tail is exact for $m=2$: for
every $m\ge2$ and every $\varepsilon>0$ the probability above is at least $\frac14e^{-CR^m}$ for large $R$. The proof gives joint tails for local counts: there
are $C,c>0$ such that, if $N^*_a$ is the number of bounded components of $\{F=\ell\}$ whose peak (a point where $|F-\ell|$ is maximal on the closure of the domain adjacent to the
component from inside) lies in $a+[0,1)^m$, then for every finite $\mathcal C\subset\Z^m$ and all integers $\kappa_a\ge1$
\[
\P\{N^*_a\ge\kappa_a\ \forall a\in\mathcal C\}\le C^{|\mathcal C|}\exp\Big(-c\Big(\sum_{a\in\mathcal C}\kappa_a\Big)^{2/m}\Big),
\]
and $\P\{N^*_a\ge\kappa\}\le C\exp(-c\kappa^{2/m}\log\kappa)$ for a single cell. For $m=2$ this contains the joint exponential tail bound left open in (7).
Finally, for the Bargmann--Fock field, $m\ge3$ and $\delta\in(0,1]$, the components of diameter at least $\delta$ satisfy
\[
\P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le C\exp(-cR^{2m/(m-1)})\qquad(R\ge R_0),
\]
which for $m=3$ is the speed of the volume and improves the exponent $m/(m-1)$ of (12) for this field.
```

*Proof in brief (for the sheet):*

```latex
(25): every bounded component of $\{F=0\}$ has a \emph{peak}, a critical point $x$ inside it, and different peaks lie in different nodal domains. If a ball of radius $\rho$
contains $n$ peaks, compare $F$ there with its Taylor polynomial of degree $D\asymp n^{1/m}$: by a B\'ezout bound at most $n/2$ of the peaks can have $|F|$ larger than twice the error, so at
least half of the peaks have $\log(1/|F|)\ge c\,n^{1/m}\log(n^{1/m}/(C\rho^2))$. Applying this at all dyadic scales, a combinatorial averaging argument (it needs $m\ge2$)
selects, among $\mathcal K\ge C_0r^{2m}$ peaks in a ball of radius $r\ge1$, a set $S$ of $k\asymp r^2$ peaks such that $\sum_S\log(1/|F|)$ exceeds
$C\sum_{\{x,y\}\subset S}\log(1+3r/|x-y|)$ by at least $c\,r^2\mathcal K^{1/m}\log C_0$. The density of $(F,\nabla F)$ at $k$ points is at most
$\exp(2(m+1)\sum\log(1+3r/|x-y|)+Ck^2)$ (test functions: a Gaussian times squares of linear factors), so the Kac--Rice inequality for these $k$ peaks, whose values are confined to a set of
tiny volume, gives probability at most $\exp(-c\mathcal K^{2/m})$. For many separated balls of different radii the evaluation functionals of different balls are almost
orthogonal in the Cameron--Martin space, by a Tur\'an-type inequality for exponential sums, so the bounds multiply. A Vitali selection of maximal overloaded balls and a union bound give the joint
tails and $\P\{\sum_a(N^*_a-M)_+\ge\eta|\mathcal C|\}\le\exp(-c(\eta|\mathcal C|)^{2/m})$. The truncated counts are treated at the speed of the volume by Gaussian
isoperimetry and the stability of nodal components; components crossing the boundary of a tile are counted by the zero sets on its faces, at most one component surrounding a
tile has its peak in the tile, and the excess over the truncation is bounded by the number of peaks in the tile. Lower bound: a Cameron--Martin shift by a large multiple of
$\sum\cos(\kappa x_i)-(m-\frac12)$.
```

*Credit (for the sheet):*

```latex
(25) is new as far as we can tell (two web searches and the literature records of (5)--(7) and (12); no full literature check). Low-degree approximation combined with a B\'ezout bound is the mechanism of the
rarefaction results \cite{GW11,DL22,Anc20}; Gaussian isoperimetry with the stability of nodal components goes back to \cite{NS09} (see also \cite{Roz,Pri26}). The new points are the use of a selected
set of $k\asymp r^2$ peaks in the Kac--Rice inequality, the averaging argument that selects them, and the almost orthogonality of the evaluation functionals of separated balls.
```

*Changes to "Still open":* delete the first clause (the upper tail at speed $R^2$ for the Bargmann–Fock field, Lemma U in the form of (OBT)) and replace it by: "the upper tail at speed $R^2$ for planar fields whose spectral density is not between two Gaussians (for instance
$q*W$ with $q$ analytic in a tube, or merely smooth); in dimensions $m\ge3$ the upper tail at speed $R^m$ (known for the Bargmann–Fock field by (25): $R^2$, and $R^{2m/(m-1)}$ for components of diameter at least $\delta$)". *Answer box:* "for the Bargmann–Fock field in the plane the count concentrates at the speed $R^2$ in both directions, at every
level, and this speed is optimal". *Progress label for (25):* "claimed, audit pending".

## 18. Dimension $m\ge3$: what limits the speed

*This section is a discussion* [heuristic]; *nothing in it is used above.* In Proposition 8.2 a ball of radius $r$ with $\mathcal K\approx C_0r^{2m}$ peaks costs only $\exp(-c\mathcal K^{2/m})$, because only $k\asymp r^2\asymp\mathcal K^{1/m}$ peaks are used, each with $\log(1/|F|)\gtrsim\mathcal K^{1/m}$. The restriction on $k$ comes from the test functions of Lemma 7.1
(one linear factor for each earlier point, hence degree $2k$ and a loss $e^{Ck^2}$), which is what collinear points really cost. For points in general position polynomials of degree $\asymp k^{1/m}$ suffice, and one could take $k\asymp\mathcal K$; this would give $\exp(-c\mathcal K^{1+1/m}\log\mathcal K)$ for a unit cell, which is also what one expects to be the truth.
For peaks concentrated near a line, or near another algebraic set $V$ of small degree, the bound (H) should improve instead: the number of components of $\{P>\tau\}$, $\deg P\le D$, that meet $V$ is governed by the Hilbert function of $V$ and not by $D^m$. A quantitative version of this dichotomy (stable under errors of size $e^{-CD\log D}$, and at all
scales, as in Lemma 6.1) is the missing step for the speed $R^m$. If the load of a large ball is not concentrated in very few cells, one can use peaks from many separated unit cells and gain more; so the critical configurations are single unit cells with at least about $R^2$ peaks. The smallest concrete missing statement is therefore the one-cell bound

> **(OC$_m$)** [open for $m\ge3$] $\ \mathbb P^*\{N^*(Q_0)\ge\kappa\}\le Ce^{-c\kappa}$ for all $\kappa\ge1$, together with its joint form for separated cells.

The joint form is sufficient (this implication is proved): by Lemma H$'$ of [CB] §7 (applied to residue classes of cells) it gives $\sum_{a\in\mathcal C}(N^*(Q_a)-M)_+\le\eta|\mathcal C|$ outside an event of outer probability $\le Ce^{-c\eta|\mathcal C|}$, which is all that is used of Theorem 2(i) in §11.5; then §11.5 gives Theorem 3 with $e^{-cR^m}$. For $m=2$ (OC$_m$) is contained in Theorems 2(ii) and 4. For faces of dimension $k=2$ it holds by the same theorems, which is why Theorem 7 reaches the
volume speed for $m=3$.

