Curated by Paata Ivanisvili

# The set of boundary points near which a harmonic function changes sign: finite $(d-2)$-measure under the square Dini condition, quadratic dependence of the dimension on the Lipschitz constant

- **Problem.** Follow-up to N099 (catalog P132-Q1); converse direction to `targets/boundary-sign-change-lipschitz` (constructor report of the same day). There: for every modulus $\omega$ with $\int_0^1\omega^2\frac{dr}r=\infty$ there is a $C^{1,\omega}$ domain and a harmonic $h$ with bounded doubling index, zero on the boundary, such that the set $\mathcal Z(h)$ of boundary points near which $h$ changes sign is not of $\sigma$-finite $\mathcal H^{d-2}$ measure; and for every small $\tau$ a domain with Lipschitz constant $\tau$ with $\dim\mathcal Z(h)\ge d-2+c\tau^2$. Here both statements are shown to be sharp.
- **Time (PT).** Tuesday 22 December 2026, 03:45–TIME_END.
- **STATUS: PROVED (constructor's proof, not yet audited).** One external theorem is used for the measure bound: the discrete rectifiable Reifenberg theorem of Naber and Valtorta [NV, Theorem 3.4]; for rectifiability also [AT, Corollary 1.3].
- **Not claimed.** Dependence of the constants on the doubling index; anything about points with infinite doubling index; variable coefficients.

## Claims

> **Setting.** $d\ge3$, $y=(y',y_d)$, $\Omega\subset\mathbb R^d$ a domain with
> $$\Omega\cap B_1=\{y\in B_1:y_d>f(y')\},\qquad f:\{|y'|<1\}\to\mathbb R\ \text{Lipschitz},\ f(0)=0 .$$
> $h\in C(\overline\Omega)$, $h\not\equiv0$, is harmonic in $\Omega$ and $h=0$ on $\partial\Omega\cap B_1$. $H_h(p,r)=\int_{B(p,r)\cap\Omega}h^2$, $N_h(p,r)=\log\frac{H_h(p,2r)}{H_h(p,r)}$,
> $$\mathcal Z(h)=\{p\in\partial\Omega\cap B_{1/4}:\ h\text{ has a zero in }\Omega\cap B(p,r)\text{ for every }r>0\}.$$
> $\mathcal N(E,t)$ is the least number of balls of radius $t$ that cover $E$. We say that $\Omega$ is *square Dini* if $f\in C^1$ and
> $$|\nabla f(x')-\nabla f(y')|\le\omega(|x'-y'|),\quad\omega\ \text{nondecreasing},\quad\int_0^1\omega(r)^2\,\frac{dr}r<\infty .$$
>
> **Theorem 1.** Let $\Omega$ be square Dini and suppose that $S(h):=\sup\{N_h(p,r):p\in\partial\Omega\cap B_{1/4},0<r<\frac1{16}\}<\infty$. Then there is $C<\infty$ with
> $$\mathcal N(\mathcal Z(h)\cap B_{1/8},t)\le C\,t^{-(d-2)}\qquad(0<t<1).$$
> In particular $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})<\infty$. Moreover $\mathcal Z(h)\cap B_{1/8}$ is $(d-2)$-rectifiable.
>
> **Theorem 2.** Let $\Omega$ be square Dini, $h$ arbitrary. Let $\mathcal B(h)$ be the set of $p\in\partial\Omega\cap B_{1/4}$ with $\sup_{0<r<1/16}N_h(p,r)=\infty$. Then $\mathcal Z(h)\setminus\mathcal B(h)$ is a countable union of sets of finite $\mathcal H^{d-2}$ measure, and it is $(d-2)$-rectifiable.
>
> **Theorem 3.** For every $\Lambda<\infty$ there are $\tau_\Lambda>0$ and $C_\Lambda<\infty$, depending only on $d$ and $\Lambda$, such that: if $\operatorname{Lip}f\le\tau\le\tau_\Lambda$ and $N_h(p,r_0)\le\Lambda$ for all $p\in\partial\Omega\cap B_{1/4}$ and one $r_0\in(0,2^{-10}]$, then
> $$\overline{\dim}_M\bigl(\mathcal Z(h)\cap B_{1/8}\bigr)\le d-2+C_\Lambda\,\tau^2 .$$

**Corollary 4 (with the companion report).** Let $\omega$ be a modulus of continuity ($\omega$ nondecreasing, $\omega(r)/r$ nonincreasing, $\omega(0+)=0$). The following are equivalent: (a) $\int_0^1\omega^2\frac{dr}r<\infty$; (b) $\mathcal H^{d-2}(\mathcal Z(h)\cap B_{1/8})<\infty$ for all $\Omega$ with modulus $\omega$ and all $h$ with $S(h)<\infty$; (c) the same with "$\sigma$-finite". (The examples of the companion report are scaled so that the exceptional set lies in $B_{1/8}$.) And the order $\tau^2$ in Theorem 3 is optimal.

(*Remarks.* $S(h)<\infty$ is automatic if $\omega(r)\le\frac{c_d}{\log(1/r)}$ for small $r$, by `targets/boundary-doubling-modulus`. For Dini domains the finiteness of the measure is known [KZ1]; that theorem concerns the larger set $\{h=0,\nabla h=0\}$, for which the Dini condition is sharp [KZ2].)

## 0. Idea

At a point $p$ of $\mathcal Z(h)$ with finite doubling index the function $h$ is, at small scales, close to homogeneous harmonic polynomials $P_{p,r}$ of one degree $m\ge2$, odd with respect to the tangent plane. The distance $D(p,r)$ to these polynomials satisfies a linear recursion with the flatness $\theta(r)$ of the boundary as forcing term; so $D(p,\cdot)$ is square summable over dyadic scales if $\theta$ is. (The polynomials themselves may turn; this is a first order effect and it is not summable.) If $q$ is a second point of the same degree at distance $\le r$, then comparison of the homogeneous parts of degree $m-1$ of $P_{p,r}(q-p+\cdot)$ and $P_{q,r}$ gives $|(q-p)\cdot\nabla P_{p,r}|\lesssim D$, so $q$ is within $C\,D\,r$ of a $(d-2)$-plane that depends only on $p$ and $r$. This is a bound for Jones' $\beta$-numbers, and the Reifenberg type theorem of Naber and Valtorta bounds the number of points of degree $m$. Points whose degree drops below $m$ at some scale are treated by induction on $m$. In Theorem 3 $\theta=\tau$ at all scales; then the Reifenberg theorem can be applied to blocks of $\approx\tau^{-2}$ scales, with a loss of a constant factor in each block.
