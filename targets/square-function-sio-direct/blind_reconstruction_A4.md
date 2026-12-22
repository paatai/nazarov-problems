Curated by Paata Ivanisvili

# Blind reconstruction of `square-function-sio-direct`, part 4 (duality s ↔ d−s for positive pairs)

- Level 1. Statements: `blind_statements_A4.md`, md5 `70a56e4a031aa2e41f7602a94f088ff7`. This is the only file of the target folder that I opened. It does not refer to `targets/riesz-null-forms-integer/blind_statements_A.md`, so I did not open that file either. No hints file was used. *Disclosure:* a status listing at the start of my work showed the names of some other files of the folder; I opened none of them. Earlier I had audited the target `riesz-square-function`; nothing from it is used here.
- Time: Tuesday 22 December 2026. Start 06:18 PT; the proofs of Sections 1-6 were written down at 06:27 PT; literature search from 06:33 PT.

## Verdict

| Claim | Verdict |
|---|---|
| Theorem 1 (existence of the kernel of order $s$, (A1), (A2), (A3)$_d$, formula for the multipliers) | **VALID**, complete proof in Sections 1-5 |
| Corollary 2 | **VALID**, given the black boxes (N1) and (N2); (N3) is not needed (Section 6) |

No correction of the statements is necessary. Section 7 contains a special case that can be checked by hand: an explicit positive kernel of order $3$ for every $d\ge5$, made of monomials.

**The kernel.** Put $x=0$ and $F(y,z)=B(|y|^2,|z|^2,|y-z|^2)$, a function on $\mathbb R^{2d}$. The new kernel is the Fourier transform of $F$ in both variables:
$$B^*(|\eta|^2,|\zeta|^2,|\eta-\zeta|^2)=\widehat F(\eta,-\zeta)=\iint F(y,z)\,e^{-2\pi i(y\cdot\eta-z\cdot\zeta)}\,dy\,dz .$$
This is a Fourier transform of a tempered distribution; Lemma 3 shows that it is a continuous function away from $\eta=0$, $\zeta=0$, $\eta=\zeta$. The constant factor in the formula for the multipliers is $\pi^{d-2s}$ with this normalization.

## 0. Conventions and textbook facts

$\widehat f(\xi)=\int f(y)e^{-2\pi iy\cdot\xi}dy$, extended to tempered distributions. $1<\kappa<d-1$, $s=d-\kappa$; so $1<s<d-1$ and $d\ge3$. $B$ is the given kernel of order $\kappa$. $C$ denotes constants that may change from line to line.

(T1) *Homogeneous distributions* (Stein, Singular Integrals and Differentiability Properties of Functions, Chapter III). Let $Y$ be a spherical harmonic of degree $l\ge0$, $\alpha\in\mathbb C$, $0<\operatorname{Re}\alpha<d$. The Fourier transform of the locally integrable function $|y|^{-(d-\alpha)}Y(y/|y|)$ is the locally integrable function
$$ i^{-l}\,\pi^{d/2-\alpha}\,\frac{\Gamma(\frac{l+\alpha}2)}{\Gamma(\frac{l+d-\alpha}2)}\;|\xi|^{-\alpha}\,Y(\xi/|\xi|).$$
*Proof.* Let $Y(y)$ also denote the solid harmonic $|y|^lY(y/|y|)$. By Hecke's identity $(Y(y)e^{-\pi t|y|^2})^\wedge=i^{-l}t^{-l-d/2}Y(\xi)e^{-\pi|\xi|^2/t}$ for $t>0$. Multiply by $t^{(l+d-\alpha)/2-1}$ and integrate over $t>0$ (after pairing with a Schwartz function everything converges absolutely, because $0<\operatorname{Re}\alpha<d$). The left side becomes the transform of $\Gamma(\frac{l+d-\alpha}2)\pi^{-(l+d-\alpha)/2}|y|^{-(l+d-\alpha)}Y(y)$ and the right side $i^{-l}\Gamma(\frac{l+\alpha}2)\pi^{-(l+\alpha)/2}|\xi|^{-(l+\alpha)}Y(\xi)$. $\square$

With $\alpha=s-i\tau$, so that $d-\alpha=\kappa+i\tau$:
$$\bigl(|y|^{-\kappa-i\tau}Y_{lm}\bigr)^\wedge=\gamma_l(\tau)\,|\xi|^{-s+i\tau}Y_{lm},\qquad \gamma_l(\tau)=i^{-l}\pi^{d/2-s+i\tau}\,\frac{\Gamma(\frac{l+s-i\tau}2)}{\Gamma(\frac{l+\kappa+i\tau}2)} .\tag{0.1}$$
Since $|\Gamma(\bar w)|=|\Gamma(w)|$,
$$|\gamma_l(\tau)|^2=\pi^{d-2s}\,\Bigl|\Gamma\bigl(\tfrac{l+s+i\tau}2\bigr)\Bigr|^2\Bigl|\Gamma\bigl(\tfrac{l+\kappa+i\tau}2\bigr)\Bigr|^{-2},\tag{0.2}$$
which is even in $\tau$. The case $l=1$, $\tau=0$, applied to the components of $K_\kappa(u)=|u|^{-\kappa}\,u/|u|$, gives
$$\widehat{K_\kappa}=-i\,c\,K_s,\qquad c=\pi^{d/2-s}\,\Gamma\bigl(\tfrac{1+s}2\bigr)/\Gamma\bigl(\tfrac{1+\kappa}2\bigr)>0 .\tag{0.3}$$

(T2) *Funk-Hecke.* If $\int_{S^{d-1}}|k(\omega\cdot e)|d\omega<\infty$, then $\int_{S^{d-1}}k(\omega\cdot\omega')Y(\omega)d\omega=\lambda_lY(\omega')$ for every spherical harmonic $Y$ of degree $l$, where $\lambda_l$ depends only on $k$ and $l$, is real for real $k$, and $|\lambda_l|\le\int_{S^{d-1}}|k(\omega\cdot e)|d\omega$. (Averaging $Y$ over the rotations that fix $\omega'$ replaces $Y(\omega)$ by $Y(\omega')Z_l(\omega\cdot\omega')$ with the zonal harmonic normalized by $Z_l(1)=1$; so $\lambda_l=\int k(\omega\cdot e)Z_l(\omega\cdot e)d\omega$, and $|Z_l|\le1$.)

(T3) *Stirling.* For fixed real $\sigma$: $|\Gamma(\sigma+iT)|=\sqrt{2\pi}\,|T|^{\sigma-1/2}e^{-\pi|T|/2}(1+o(1))$ as $|T|\to\infty$.

**Size function.** For $u,v\in\mathbb R^d$ let $M(u,v)$, $m(u,v)$ be the largest and the smallest of $|u|,|v|,|u-v|$. The three subspaces $\{y=0\}$, $\{z=0\}$, $\{y=z\}$ of $\mathbb R^{2d}$ are called the *diagonals*; $\Omega$ is the complement of their union. (A2) for $B$ says $|F|\le C\,M^{-\kappa-1}m^{1-\kappa}$ on $\Omega$.

## 1. Derivative bounds for a combination of monomials

This is the only place where the hypothesis on the monomials is used.

**Lemma 1.** For all multi-indices $\alpha,\beta$ there is a constant $C$ such that
(i) $|\partial_y^\alpha\partial_z^\beta F(y,z)|\le C|y|^{1-\kappa-|\alpha|}|z|^{-\kappa-1-|\beta|}$ for $0<|y|\le|z|/2$;
(ii) the function $G(w,z)=F(z+w,z)$ satisfies the same bounds with $w$ in place of $y$, for $0<|w|\le|z|/2$.
Moreover $F$ is $C^\infty$ on $\Omega$ and homogeneous of degree $-2\kappa$.

*Proof.* The last sentence is clear. Write $B=\sum_{j=1}^JA_jP^{a_j}Q^{b_j}R^{c_j}$. Since $B$ is homogeneous of degree $-\kappa$ on $\mathcal T$, we may keep only the terms with $a_j+b_j+c_j=-\kappa$ (the sum of the terms of any other degree is $0$, because $\sum_ht^hB_h=t^{-\kappa}B$ for all $t>0$). So
$$F(y,z)=\sum_jA_j|y|^{2a_j}|z|^{2b_j}|y-z|^{2c_j}.$$

(i) For $|y|<|z|$ the function $|y-z|^{2c_j}$ is $C^\infty$ in $(y,z)$, also at $y=0$. Let $k_j\ge0$ be the smallest integer with $2a_j+k_j\ge1-\kappa$. By Taylor's formula with integral remainder in $y$ at $y=0$ (applied on the segment from $0$ to $y$, which stays in $|y|<|z|$),
$$|y-z|^{2c_j}=\sum_{k<k_j}T_{jk}(y,z)+\sum_{|\gamma|=k_j}y^\gamma g_{j\gamma}(y,z),\tag{1.1}$$
where $T_{jk}$ is a homogeneous polynomial of degree $k$ in $y$ with coefficients that are smooth functions of $z\ne0$ (the first sum is empty if $k_j=0$), and $g_{j\gamma}$ is $C^\infty$ on $\{|y|<|z|\}$ and homogeneous of degree $2c_j-k_j$ in $(y,z)$.

*The Taylor polynomials cancel.* Put $H_\delta(y,z)=\sum A_j|y|^{2a_j}|z|^{2b_j}T_{jk}(y,z)$, where the sum is over all pairs $(j,k)$ with $k<k_j$ and $2a_j+k=\delta$. There are finitely many $\delta$, all of them are $<1-\kappa$, and $H_\delta$ is homogeneous of degree $\delta$ in $y$. Fix $z$ with $|z|=1$ and a unit vector $\omega$. For $0<t\le\frac12$ and $y=t\omega$ we have $m(y,z)=t$ and $M(y,z)\ge1$, so (A2) gives $|F(t\omega,z)|\le Ct^{1-\kappa}$. The remainder terms of (1.1) contribute $O(t^{2a_j+k_j})=O(t^{1-\kappa})$. Hence $\sum_\delta t^\delta H_\delta(\omega,z)=O(t^{1-\kappa})$ as $t\to0$. This is a finite sum of different powers with exponents $<1-\kappa$, so all $H_\delta(\omega,z)$ vanish. By homogeneity in $y$ and in $(y,z)$, $H_\delta\equiv0$.

*Conclusion.* So for $0<|y|<|z|$
$$F(y,z)=\sum_j\sum_{|\gamma|=k_j}A_j\;\bigl(|y|^{2a_j}y^\gamma\bigr)\;\bigl(|z|^{2b_j}g_{j\gamma}(y,z)\bigr).$$
Let $\delta_j=2a_j+k_j\ge1-\kappa$. The first factor is smooth for $y\ne0$ and homogeneous of degree $\delta_j$ in $y$. The second is smooth on $\{|y|<|z|\}$ and homogeneous of degree $2b_j+2c_j-k_j=-2\kappa-\delta_j$ in $(y,z)$. The set $\{|z|=1,|y|\le\frac12\}$ is a compact subset of $\{|y|<|z|\}$. So on $\{|y|\le|z|/2\}$ the derivatives of order $(\alpha'',\beta)$ of the second factor are at most $C|z|^{-2\kappa-\delta_j-|\alpha''|-|\beta|}$. By the product rule the derivative $\partial_y^\alpha\partial_z^\beta$ of each term is at most
$$C\sum_{\alpha'+\alpha''=\alpha}|y|^{\delta_j-|\alpha'|}|z|^{-2\kappa-\delta_j-|\alpha''|-|\beta|}\le C|y|^{\delta_j-|\alpha|}|z|^{-2\kappa-\delta_j-|\beta|}\le C|y|^{1-\kappa-|\alpha|}|z|^{-\kappa-1-|\beta|},$$
because $|y|\le|z|$, first with the exponent $|\alpha''|\ge0$, then with the exponent $\delta_j-(1-\kappa)\ge0$.

(ii) $G(w,-z)=B(|w-z|^2,|z|^2,|w|^2)=\sum_jA_j|w|^{2c_j}|z|^{2b_j}|w-z|^{2a_j}$, and (A2) gives $|G(w,-z)|\le CM(w,z)^{-\kappa-1}m(w,z)^{1-\kappa}$. The proof of (i) used only these two facts, so it applies with $(a_j,c_j)$ interchanged. $\square$

## 2. The Fourier transform of a function with such bounds

For $u,v\in\mathbb R^d$, $v\ne0$, let $W(u,v)=\min\{|u|^{-s-1}|v|^{1-s},\,|v|^{-2s}\}$ (the second term if $u=0$).

**Lemma 2.** Let $f$ be a $C^\infty$ function on $\{y\ne0,z\ne0\}\subset\mathbb R^{2d}$ with $f=0$ for $|y|>|z|/4$ and
$$|\partial_y^\alpha\partial_z^\beta f(y,z)|\le C_{\alpha\beta}|y|^{1-\kappa-|\alpha|}|z|^{-\kappa-1-|\beta|}\quad\text{for all }\alpha,\beta .$$
Then $f$ is locally integrable and tempered. Its Fourier transform is a locally integrable function that is continuous on $\{\zeta\ne0\}$ and satisfies $|\widehat f(\eta,\zeta)|\le C\,W(\eta,\zeta)$ there.

*Proof.* Since $d+1-\kappa>0$ and $2d-2\kappa>0$,
$$\int_{|z|\le\Lambda}\int_{|y|\le|z|}|y|^{1-\kappa}|z|^{-\kappa-1}dy\,dz=C\int_{|z|\le\Lambda}|z|^{d-2\kappa}dz=C\Lambda^{2d-2\kappa}<\infty,$$
so $f$ is locally integrable and tempered. Let $\psi\in C_c^\infty(\frac12,2)$, $\psi\ge0$, $\sum_{k\in\mathbb Z}\psi(2^{-k}t)=1$ for $t>0$, and $f_{jk}(y,z)=\psi(2^{-j}|y|)\psi(2^{-k}|z|)f(y,z)$. If $f_{jk}\ne0$, then $2^{j-1}<2^{k+1}/4$, so $j\le k$. The partial sums of $\sum_{j\le k}f_{jk}=f$ are dominated by $|f|$, so the series converges in $\mathcal S'$. Put
$$\phi_{jk}(y,z)=2^{-j(1-\kappa)+k(\kappa+1)}\,\psi(|y|)\psi(|z|)\,f(2^jy,2^kz).$$
These functions are supported in the fixed compact set $\{\frac12\le|y|,|z|\le2\}$. By hypothesis each derivative of $\phi_{jk}$ is bounded uniformly in $j,k$ (a derivative of order $(\alpha,\beta)$ of $f(2^jy,2^kz)$ produces the factor $2^{j|\alpha|+k|\beta|}$, which is compensated by the bound). Integration by parts gives, for every $N$, $|\widehat{\phi_{jk}}(\eta,\zeta)|\le C_N(1+|\eta|)^{-N}(1+|\zeta|)^{-N}$, uniformly in $j,k$. Since $f_{jk}(y,z)=2^{j(1-\kappa)-k(\kappa+1)}\phi_{jk}(2^{-j}y,2^{-k}z)$ and $d-\kappa=s$,
$$\widehat{f_{jk}}(\eta,\zeta)=2^{j(s+1)+k(s-1)}\,\widehat{\phi_{jk}}(2^j\eta,2^k\zeta).$$
Fix $N>2s$. We use $\sum_{k\in\mathbb Z}2^{kh}(1+2^kt)^{-N}\le C_{h}t^{-h}$ for $t>0$, $0<h<N$. Here $s+1>0$, $s-1>0$ and $s+1<2s$. Then
$$\sum_{j\le k}|\widehat{f_{jk}}(\eta,\zeta)|\le C\sum_j\frac{2^{j(s+1)}}{(1+2^j|\eta|)^N}\sum_k\frac{2^{k(s-1)}}{(1+2^k|\zeta|)^N}\le C|\eta|^{-s-1}|\zeta|^{1-s}\qquad(\eta\ne0),$$
$$\sum_{j\le k}|\widehat{f_{jk}}(\eta,\zeta)|\le C\sum_k\frac{2^{k(s-1)}}{(1+2^k|\zeta|)^N}\sum_{j\le k}2^{j(s+1)}\le C\sum_k\frac{2^{2ks}}{(1+2^k|\zeta|)^N}\le C|\zeta|^{-2s}.$$
So $\sum|\widehat{f_{jk}}|\le CW$. On $\{|\zeta|\ge\epsilon\}$ the terms are at most $C2^{j(s+1)+k(s-1)}(1+2^k\epsilon)^{-N}$, which is summable over $j\le k$; so the series converges uniformly there and its sum is continuous on $\{\zeta\ne0\}$. The function $W$ is locally integrable with integrals over balls of radius $\Lambda$ bounded by $C\Lambda^{2d-2s}$: on $\{|\eta|\le|\zeta|\}$ the integral over $\eta$ is $C|\zeta|^{d-2s}$; on $\{|\zeta|<|\eta|\}$ the integral over $\zeta$ is $C|\eta|^{-s-1}|\eta|^{d+1-s}=C|\eta|^{d-2s}$; and $2d-2s>0$. By dominated convergence $\sum\widehat{f_{jk}}$ converges in $\mathcal S'$ to the function that is the pointwise sum. The Fourier transform is continuous on $\mathcal S'$, so this function is $\widehat f$. $\square$

**Lemma 3.** $F$ is locally integrable and tempered. $\widehat F$ is a locally integrable function which is continuous where $\eta\ne0$, $\zeta\ne0$, $\eta+\zeta\ne0$. There
$$|\widehat F(\eta,\zeta)|\le C\,M^{-s-1}m^{1-s},\qquad M,m=\text{the largest and the smallest of }|\eta|,|\zeta|,|\eta+\zeta| .\tag{2.1}$$

*Proof.* Let $\theta\in C^\infty([0,\infty))$ with $0\le\theta\le1$, $\theta=1$ on $[0,\frac18]$ and $\theta=0$ on $[\frac14,\infty)$. Put $\chi_1(y,z)=\theta(|y|/|z|)$ ($=0$ for $z=0$, $y\neq0$), $\chi_2(y,z)=\chi_1(z,y)$, $\chi_3(y,z)=\theta(|y-z|/|z|)$ ($=0$ for $z=0$, $y\neq0$). These functions are $C^\infty$ on $\mathbb R^{2d}\setminus\{0\}$ and homogeneous of degree $0$. Their supports are disjoint, because $|y-z|\le|z|/4$ implies $\frac34|z|\le|y|\le\frac54|z|$. Let $\chi_0=1-\chi_1-\chi_2-\chi_3$. It vanishes near the diagonals. Let $F_i=\chi_iF$.

*$F_0$* is $C^\infty$ on $\mathbb R^{2d}\setminus\{0\}$ and homogeneous of degree $-2\kappa$, where $0<2\kappa<2d$. With $\phi(v)=\psi(|v|)F_0(v)\in C_c^\infty(\mathbb R^{2d}\setminus\{0\})$ we have $F_0=\sum_k2^{-2\kappa k}\phi(2^{-k}\cdot)$ and $\widehat{F_0}(\xi)=\sum_k2^{2sk}\widehat\phi(2^k\xi)$. As before the series converges locally uniformly on $\xi\ne0$ and in $\mathcal S'$, and $|\widehat{F_0}(\xi)|\le C|\xi|^{-2s}$, which is locally integrable on $\mathbb R^{2d}$. Moreover $|(\eta,\zeta)|\ge M/2$ and $M^{-2s}=M^{-s-1}M^{1-s}\le M^{-s-1}m^{1-s}$, because $s>1$.

*$F_1$* satisfies the hypotheses of Lemma 2: use Lemma 1(i), the product rule and $|\partial_y^\alpha\partial_z^\beta\chi_1|\le C|(y,z)|^{-|\alpha|-|\beta|}\le C|y|^{-|\alpha|}|z|^{-|\beta|}$. So $|\widehat{F_1}(\eta,\zeta)|\le CW(\eta,\zeta)$.

*$F_2$*: since $B(P,Q,R)=B(Q,P,R)$, we have $F_2(y,z)=F_1(z,y)$, so $|\widehat{F_2}(\eta,\zeta)|\le CW(\zeta,\eta)$.

*$F_3$*: the function $f(w,z)=F_3(z+w,z)=\theta(|w|/|z|)\,G(w,z)$ satisfies the hypotheses of Lemma 2 by Lemma 1(ii). Substituting $y=z+w$ we get $y\cdot\eta+z\cdot\zeta=w\cdot\eta+z\cdot(\eta+\zeta)$, so $\widehat{F_3}(\eta,\zeta)=\widehat f(\eta,\eta+\zeta)$ and $|\widehat{F_3}(\eta,\zeta)|\le CW(\eta,\eta+\zeta)$.

*The bound.* Let $u,v$ be two of the three vectors $\eta,\zeta,\eta+\zeta$. By the triangle inequality $M\le2\max(|u|,|v|)$. If $|u|\ge|v|$, then $W(u,v)\le|u|^{-s-1}|v|^{1-s}\le CM^{-s-1}m^{1-s}$. If $|u|<|v|$, then $W(u,v)\le|v|^{-2s}\le CM^{-2s}\le CM^{-s-1}m^{1-s}$. This proves (2.1). $\square$

## 3. The kernel $B^*$ and (A2)

For $\eta,\zeta\in\mathbb R^d$ with $\eta\ne0$, $\zeta\ne0$, $\eta\ne\zeta$ let $F^*(\eta,\zeta)=\widehat F(\eta,-\zeta)$ (the continuous representative of Lemma 3).

- *$F^*$ is a function on $\mathcal T$.* For $T\in O(d)$ we have $F(Ty,Tz)=F(y,z)$, so $F^*(T\eta,T\zeta)=F^*(\eta,\zeta)$. Two pairs with the same $|\eta|,|\zeta|,|\eta-\zeta|$ have the same Gram matrix, so an element of $O(d)$ maps one to the other. Hence $F^*(\eta,\zeta)=B^*(|\eta|^2,|\zeta|^2,|\eta-\zeta|^2)$ with a function $B^*$ on $\mathcal T$ (every triple of $\mathcal T$ occurs, because $d\ge2$).
- *$B^*$ is continuous on $\mathcal T$*, including the degenerate triangles: $B^*(P,Q,R)=F^*(\sqrt P\,e_1,\sqrt Q(\cos\vartheta\,e_1+\sin\vartheta\,e_2))$ with $\cos\vartheta=\frac{P+Q-R}{2\sqrt{PQ}}$, $\sin\vartheta=\sqrt{1-\cos^2\vartheta}$, and these are continuous functions on $\mathcal T$.
- *$B^*$ is real and symmetric.* $F$ is real and $F(-y,-z)=F(y,z)$, so $\widehat F$ is real and even. From $F(z,y)=F(y,z)$ we get $F^*(\zeta,\eta)=\widehat F(\zeta,-\eta)=\widehat F(-\eta,\zeta)=\widehat F(\eta,-\zeta)=F^*(\eta,\zeta)$.
- *$B^*$ is homogeneous of degree $-s$*, because $F$ is homogeneous of degree $-2\kappa$ on $\mathbb R^{2d}$, so $\widehat F$ is homogeneous of degree $-2d+2\kappa=-2s$.
- *(A2) for the order $s$* is (2.1) with $-\zeta$ in place of $\zeta$.

So $B^*$ is a kernel of order $s$ with (A2). Nothing is claimed or used about $B^*$ being a combination of monomials.

## 4. (A1) for $B^*$

Let $F^{(1)}=F$, $F^{(2)}(y,z)=B(|y|^2,|y-z|^2,|z|^2)$, $F^{(3)}(y,z)=B(|z|^2,|y-z|^2,|y|^2)$. With $x=0$, (A1) for $B$ reads
$$F^{(1)}+F^{(2)}+F^{(3)}=c_B\,p,\qquad p(y,z)=K_\kappa(y)\cdot K_\kappa(z)+K_\kappa(y)\cdot K_\kappa(y-z)+K_\kappa(z)\cdot K_\kappa(z-y),\tag{4.1}$$
an identity between locally integrable tempered functions. We take Fourier transforms at $(\eta,-\zeta)$.

*Left side.* $F^{(2)}(y,z)=F(-y,z-y)$. With $u=-y$, $v=z-y$ we have $y\cdot\eta+z\cdot\zeta=-u\cdot(\eta+\zeta)+v\cdot\zeta$, so $\widehat{F^{(2)}}(\eta,\zeta)=\widehat F(-\eta-\zeta,\zeta)$ and
$$\widehat{F^{(2)}}(\eta,-\zeta)=\widehat F(\zeta-\eta,-\zeta)=F^*(\zeta-\eta,\zeta)=B^*(|\eta-\zeta|^2,|\zeta|^2,|\eta|^2).$$
$F^{(3)}(y,z)=F^{(2)}(z,y)$, so $\widehat{F^{(3)}}(\eta,-\zeta)=\widehat{F^{(2)}}(-\zeta,\eta)=\widehat F(\zeta-\eta,\eta)=\widehat F(\eta-\zeta,-\eta)=B^*(|\eta-\zeta|^2,|\eta|^2,|\zeta|^2)$.
With $P=|\eta|^2$, $Q=|\zeta|^2$, $R=|\eta-\zeta|^2$ and the symmetry of $B^*$ the left side of (4.1) becomes $B^*(P,Q,R)+B^*(Q,R,P)+B^*(P,R,Q)$.

*Right side.* Since $0<\kappa<d$, $K_\kappa$ is locally integrable and tempered, and each term of $p$ is, after a linear change of variables, a sum of $d$ tensor products of components of $K_\kappa$. By (0.3):
- $K_\kappa(y)\cdot K_\kappa(z)$ has at $(\eta,-\zeta)$ the transform $(-ic)^2K_s(\eta)\cdot K_s(-\zeta)=c^2K_s(\eta)\cdot K_s(\zeta)$.
- For $K_\kappa(y)\cdot K_\kappa(y-z)$ put $w=y-z$; $y\cdot\eta+z\cdot\zeta=y\cdot(\eta+\zeta)-w\cdot\zeta$. The transform at $(\eta,\zeta)$ is $\widehat{K_\kappa}(\eta+\zeta)\cdot\widehat{K_\kappa}(-\zeta)$, and at $(\eta,-\zeta)$ it is $-c^2K_s(\eta-\zeta)\cdot K_s(\zeta)=c^2K_s(\zeta-\eta)\cdot K_s(\zeta)$.
- By the symmetry $y\leftrightarrow z$ the third term gives $c^2K_s(\eta-\zeta)\cdot K_s(\eta)$.

The sum is $c^2p_s(P,Q,R)$ (points $0,\eta,\zeta$). So
$$B^*(P,Q,R)+B^*(P,R,Q)+B^*(Q,R,P)=c_B\,c^2\,p_s(P,Q,R)\tag{4.2}$$
almost everywhere, and everywhere on $\mathcal T$ by continuity. This is (A1) with $c_{B^*}=c_Bc^2>0$. $\square$

## 5. (A3)$_d$ for $B^*$ and the multipliers

**Lemma 4** (every kernel with (A2) has multipliers). Let $1<\sigma<d$ and let $A$ be a kernel of order $\sigma$ with (A2). There are continuous real even functions $a_l$, $l\ge0$, with $\sup_{l,\tau}|a_l(\tau)|<\infty$ and the following property. Let $x\in\mathbb R^d$ and let $\rho$ be a measurable complex function with
$$\int|\rho(y)|^2|y-x|^{d-2\sigma}dy<\infty\quad\text{and}\quad\int|\rho(y)||y-x|^{-\sigma}dy<\infty .\tag{5.1}$$
Then $\iint|A(|x-y|^2,|x-z|^2,|y-z|^2)||\rho(y)\rho(z)|dy\,dz<\infty$ and
$$\iint A(|x-y|^2,|x-z|^2,|y-z|^2)\rho(y)\overline{\rho(z)}\,dy\,dz=\sum_{l,m}\int_{\mathbb R}a_l(\tau)\Bigl|\int|y-x|^{-\sigma-i\tau}Y_{lm}\bigl(\tfrac{y-x}{|y-x|}\bigr)\rho(y)dy\Bigr|^2d\tau\tag{5.2}$$
with absolute convergence. *Uniqueness:* let $a_l'$ be continuous, even and of at most polynomial growth. If (5.2) with $a'_l$ holds for $x=0$ and all $\rho(y)=\varphi(|y|)Y_{lm}(y/|y|)$ with real $\varphi\in C_c^\infty(0,\infty)$, then $a_l'=a_l$ for all $l$.

(5.1) holds for bounded $\rho$ with compact support and for Schwartz functions, because $2d-2\sigma>0$ and $d-\sigma>0$.

*Proof.* Let $x=0$, $y=e^t\omega$, $z=e^{t'}\omega'$ with $\omega,\omega'\in S^{d-1}$. By homogeneity
$$A(|y|^2,|z|^2,|y-z|^2)=e^{-\sigma(t+t')}\,\beta(t-t',\omega\cdot\omega'),\qquad\beta(t,\omega\cdot e)=e^{\sigma t}A(e^{2t},1,|e^t\omega-e|^2),$$
and $\beta(-t,\cdot)=\beta(t,\cdot)$ by the symmetry of $A$. Let $g(t,\omega)=e^{(d-\sigma)t}\rho(e^t\omega)$. Since $dy=e^{dt}dt\,d\omega$, the left side of (5.2) is $\iint\beta(t-t',\omega\cdot\omega')g(t,\omega)\overline{g(t',\omega')}$, the first condition in (5.1) says $g\in L^2(\mathbb R\times S^{d-1})$, the second says $g\in L^1$, and the inner integral in (5.2) is $\widehat{g_{lm}}(\tau)=\int e^{-i\tau t}g_{lm}(t)dt$ with $g_{lm}(t)=\int_{S^{d-1}}g(t,\omega)Y_{lm}(\omega)d\omega$.

*$\beta$ is integrable.* Let $\|\beta\|=\int_{\mathbb R}\int_{S^{d-1}}|\beta(t,\omega\cdot e)|d\omega\,dt$. By the evenness in $t$ it is twice the integral over $t<0$, that is, over $v=e^t\omega$ with $|v|<1$; $dt\,d\omega=|v|^{-d}dv$. There $M\ge1$ and $m=\min(|v|,|v-e|)$, so
$$\|\beta\|\le C\int_{|v|<1}|v|^{\sigma-d}\bigl(|v|^{1-\sigma}+|v-e|^{1-\sigma}\bigr)dv<\infty,$$
because $1-d>-d$, $\sigma-d>-d$, $1-\sigma>-d$ and the singularities $v=0$, $v=e$ are different. By the Schur test the integral operator with the kernel $|\beta|$ is bounded on $L^2(\mathbb R\times S^{d-1})$. This gives the absolute convergence on the left side.

*Diagonalization.* By (T2), for almost every $t$, $\int_{S^{d-1}}\beta(t,\omega\cdot\omega')Y_{lm}(\omega)d\omega=\lambda_l(t)Y_{lm}(\omega')$ with $\lambda_l$ real and even and $\int|\lambda_l|dt\le\|\beta\|$. Let $a_l(\tau)=\frac1{2\pi}\int\lambda_l(t)e^{-i\tau t}dt$. This is continuous, real, even and bounded by $\|\beta\|/2\pi$. Expanding $g$ in the orthonormal basis $Y_{lm}$ and using Plancherel's theorem in $t$ for the convolution with $\lambda_l$, the form is $\sum_{l,m}\int a_l(\tau)|\widehat{g_{lm}}(\tau)|^2d\tau$, and it converges absolutely because $\sum_{l,m}\int|\widehat{g_{lm}}|^2d\tau=2\pi\|g\|_2^2$.

*Uniqueness.* For $\rho=\varphi(|y|)Y_{lm}$ the only nonzero coefficient is $g_{lm}(t)=h(t):=e^{(d-\sigma)t}\varphi(e^t)$, and $h$ runs through all real functions in $C_c^\infty(\mathbb R)$. So $\int(a_l-a_l')|\widehat h|^2d\tau=0$ for all such $h$. Let $\tau_0\in\mathbb R$, $h_0\in C_c^\infty(\mathbb R)$ real, $h_0\not\equiv0$, and $h_\epsilon(t)=\epsilon^{1/2}h_0(\epsilon t)\cos(\tau_0t)$. As $\epsilon\to0$, the measures $|\widehat{h_\epsilon}|^2d\tau$ converge, also against continuous functions of polynomial growth, to $c_0(\delta_{\tau_0}+\delta_{-\tau_0})$ with $c_0>0$ (if $\tau_0=0$: to a positive multiple of $\delta_0$), because $\widehat{h_0}$ is a Schwartz function. Since $a_l-a_l'$ is even, $(a_l-a_l')(\tau_0)=0$. $\square$

**The multipliers $b_l$ of the hypothesis** are those of Lemma 4 for $A=B$, $\sigma=\kappa$: both families are continuous, even and bounded and satisfy (5.2) for real $\rho\in C_c^\infty(\mathbb R^d\setminus\{0\})$. So (A3)$_d$ for $B$ holds for all $\rho$ with (5.1), in particular for complex Schwartz functions.

**Conclusion.** Let $b_l^*$ be the multipliers of $B^*$ given by Lemma 4 with $\sigma=s$; they exist by Section 3. Let $\rho\in C_c^\infty(\mathbb R^d)$ be real. The function $\Phi(\eta,\zeta)=\rho(\eta)\rho(-\zeta)$ has the transform $\widehat\rho(y)\widehat\rho(-z)=\widehat\rho(y)\overline{\widehat\rho(z)}$. By the definition of $\widehat F$ and Lemma 3
$$\iint B^*(|\eta|^2,|\zeta|^2,|\eta-\zeta|^2)\rho(\eta)\rho(\zeta)d\eta d\zeta=\iint\widehat F(\eta,\zeta)\Phi(\eta,\zeta)d\eta d\zeta=\iint F(y,z)\widehat\rho(y)\overline{\widehat\rho(z)}dy\,dz .$$
By (5.2) for $B$ and the Schwartz function $\widehat\rho$ the right side is $\sum_{l,m}\int b_l(\tau)\bigl|\int|y|^{-\kappa-i\tau}Y_{lm}(y/|y|)\widehat\rho(y)dy\bigr|^2d\tau$. By (0.1) and $\int u\,\widehat\rho=\int\widehat u\,\rho$ the inner integral is $\gamma_l(\tau)\int|\xi|^{-s+i\tau}Y_{lm}(\xi/|\xi|)\rho(\xi)d\xi$, and since $\rho$ and $Y_{lm}$ are real, its absolute value is $|\gamma_l(\tau)|\,\bigl|\int|\xi|^{-s-i\tau}Y_{lm}(\xi/|\xi|)\rho(\xi)d\xi\bigr|$. So for all real $\rho\in C_c^\infty(\mathbb R^d)$ the form of $B^*$ is given by (5.2) with the continuous even functions $|\gamma_l|^2b_l$, which have at most polynomial growth by (T3). By the uniqueness in Lemma 4
$$b_l^*(\tau)=|\gamma_l(\tau)|^2\,b_l(\tau)=\pi^{d-2s}\,\Bigl|\Gamma\bigl(\tfrac{l+s+i\tau}2\bigr)\Bigr|^2\Bigl|\Gamma\bigl(\tfrac{l+\kappa+i\tau}2\bigr)\Bigr|^{-2}b_l(\tau)\qquad(l\ge0,\ \tau\in\mathbb R).\tag{5.3}$$

*(A3)$_d$ for $B^*$.* The identity holds for all bounded real $\rho$ with compact support and all $x$ by Lemma 4 (translate $x$ to $0$); the $b_l^*$ are continuous, even and bounded. *Lower bounds.* $l+s>0$ and $l+\kappa>0$, so $|\gamma_l|^2$ is continuous and positive, and by (T3) $|\gamma_l(\tau)|^2\sim\pi^{d-2s}|\tau/2|^{s-\kappa}$ as $|\tau|\to\infty$. So $|\gamma_l(\tau)|^2\ge c_l'(1+|\tau|)^{-|s-\kappa|}$ with $c_l'>0$, and
$$b_l^*(\tau)\ge c_l'c_l\,\tau^2(1+|\tau|)^{-N_l-|s-\kappa|}\quad(l\ge0),\qquad b_1^*(\tau)\ge c_1'c_1(1+|\tau|)^{-N_1-|s-\kappa|}.$$
Together with Sections 3 and 4 this shows that $(s,d)$ is positive, with the kernel $B^*$ and the multipliers (5.3). **Theorem 1 is proved.** $\square$

(The boundedness of $b_l^*$ comes from (A2) for $B^*$, not from (5.3): for $s>\kappa$ the factor $|\gamma_l|^2$ is unbounded. As a by-product, $b_l(\tau)=O(|\tau|^{\kappa-s})$ in this case.)

## 6. Corollary 2

Let $s>1$ be real and $d$ an integer with $0<d-s\le13$; then $d\ge2$. Put
$$d'=d+14,\qquad s'=d'-13=d+1,\qquad j=s'-s=1+(d-s).$$
- $d'\ge16$ and $1<13<d'-1$. By (N1) the pair $(13,d')$ is positive with a kernel that is a finite combination of monomials. By Theorem 1 with $\kappa=13$ the pair $(s',d')=(d'-13,d')$ is positive.
- $j$ is real, $1<j\le14=d'-d$, and $s'-j=s>1$. By (N2) the pair $(s'-j,d)=(s,d)$ is positive. $\square$

(N3) is not needed: the argument covers $0<d-s\le3$ too. The same proof shows: if there is a kernel of order $\kappa$ as in (N1) for all large $d$, then $(s,d)$ is positive for all real $s>1$ and integers $d$ with $0<d-s\le\kappa$.

## 7. A special case that can be checked by hand: $\kappa=3$, every $d\ge5$

This section is not needed for the claims. It shows that the hypothesis of Theorem 1 can be satisfied, and it tests the theorem against (N3).

Let $S=2PQ+2PR+2QR-P^2-Q^2-R^2=4PQ-(P+Q-R)^2$ ($16$ times the square of the area, so $S\ge0$ on $\mathcal T$) and
$$B_3(P,Q,R)=\frac{(P+Q)\,S}{4P^2Q^2R^2}-\frac1{PQR}.$$

**Claim.** For every integer $d\ge5$ the pair $(3,d)$ is positive with the kernel $B_3$. With $s=d-3$ its multipliers are
$$b_l(\tau)=\frac{(s^2-1)\,\pi^{d/2-1}\,\Gamma(\frac d2-2)}{64}\;\Bigl|\frac{\Gamma(\frac{l-1+i\tau}2)}{\Gamma(\frac{l+d+1+i\tau}2)}\Bigr|^2\;\tau^2\bigl(\tau^2+l^2+(d-2)l+1\bigr).\tag{7.2}$$

*Proof.* (A1): $\frac{2(P+Q+R)S}{4P^2Q^2R^2}-\frac3{PQR}=\frac{(P+Q+R)S-6PQR}{2P^2Q^2R^2}$, and the numerator is $(P+Q-R)R^2+(P+R-Q)Q^2+(Q+R-P)P^2$. So the cyclic sum is $p_3$.

(A2): $S\le4PQ$, and by symmetry $S\le4\min(PQ,PR,QR)=4PQR/\max(P,Q,R)$. Since $P+Q\le2\max(P,Q,R)$, the first term of $B_3$ lies in $[0,\frac2{PQR}]$, so $|B_3|\le\frac1{PQR}$. The middle side of a triangle is at least $M/2$, so $\frac1{PQR}\le4M^{-4}\mathfrak m^{-2}$.

*Multipliers.* Expanding,
$$4B_3=\Bigl(\frac1P+\frac1Q-\frac P{Q^2}-\frac Q{P^2}\Bigr)\frac1{R^2}+2\Bigl(\frac1{P^2}+\frac1{Q^2}\Bigr)\frac1R-\Bigl(\frac1{PQ^2}+\frac1{P^2Q}\Bigr).\tag{7.1}$$
By the proof of Lemma 4, for a kernel $A$ of order $\sigma$ with (A2) and a spherical harmonic $Y$ of degree $l$,
$$2\pi a_l(\tau)\,Y(e)=\int_{\mathbb R^d}A(|v|^2,1,|v-e|^2)\,|v|^{\sigma-d-w}\,Y(v/|v|)\,dv,\qquad w=i\tau,$$
and the integral converges absolutely and is analytic for $|\operatorname{Re}w|<1$. For a single monomial $P^aQ^bR^c$, $a+b+c=-\sigma$, $-\frac d2<c<0$, the integral converges for $2a+2c+\sigma<\operatorname{Re}w<2a+\sigma$ and equals $L_{a,b,c}(w)Y(e)$ with
$$L_{a,b,c}(w)=\pi^{d/2}\,\frac{\Gamma(c+\frac d2)}{\Gamma(-c)}\cdot\frac{\Gamma(\frac{l+\sigma+2a-w}2)\,\Gamma(\frac{l+\sigma+2b+w}2)}{\Gamma(\frac{l+d-\sigma-2a+w}2)\,\Gamma(\frac{l+d-\sigma-2b-w}2)}\tag{7.3}$$
(write $|v-e|^{2c}$ and $|v|^{2a+\sigma-d-w}Y(v/|v|)$ as superpositions of Gaussians $e^{-\pi t'|v-e|^2}$ and $Y(v)e^{-\pi t|v|^2}$; the integral over $v$ is explicit, and the integrals over $t,t'$ are a Beta and a Gamma integral).

*Summation.* Split the integral of each monomial into the parts over $|v|<1$ and $|v|>1$. The first converges for $\operatorname{Re}w<2a+\sigma$ and has a meromorphic continuation to $\mathbb C$ (expand $|v-e|^{2c}$ in homogeneous polynomials at $v=0$); the second converges for $\operatorname{Re}w>2a+2c+\sigma$ and has one too (use $v\mapsto v/|v|^2$). The sum of the two continuations is $L_{a,b,c}$ for $c<0$, and it is $0$ for $c=0$ (for $l=0$ it is $|S^{d-1}|(\frac1\mu-\frac1\mu)$ with $\mu=2a+\sigma-w$; for $l\ge1$ both parts vanish). For a finite sum of monomials with (A2) the continuations of the inner parts add up to the inner part of the sum for $\operatorname{Re}w<1$, by uniqueness of the continuation, and those of the outer parts to the outer part for $\operatorname{Re}w>-1$. So for $|\operatorname{Re}w|<1$ the integral for the sum is the sum of the functions $L_{a,b,c}$ over the monomials with $c<0$.

Apply this to (7.1) with $\sigma=3$, $s=d-3$, $w=i\tau$, $A=\frac{l+i\tau}2$. Since $\Gamma(\frac d2-1)=\frac{s-1}2\Gamma(\frac d2-2)$ and interchanging $a,b$ gives the complex conjugate,
$$b_l(\tau)=\frac{\pi^{d/2-1}\Gamma(\frac d2-2)}4\Bigl|\frac{\Gamma(A-\frac12)}{\Gamma(A+\frac s2+2)}\Bigr|^2\operatorname{Re}E,$$
$$E=(A-\tfrac12)(\bar A-\tfrac12)(\bar A+\tfrac12)(\bar A+\tfrac s2+1)(A+\tfrac s2)(A+\tfrac s2+1)-(A+\tfrac32)(A+\tfrac12)(A-\tfrac12)(\bar A+\tfrac s2-1)(\bar A+\tfrac s2)(\bar A+\tfrac s2+1)$$
$$\qquad+(s-1)(\bar A+\tfrac12)(\bar A-\tfrac12)(A+\tfrac s2)(A+\tfrac s2+1).$$
Expanding, $\operatorname{Re}E=\frac{s^2-1}{16}\,\tau^2(\tau^2+l^2+(s+1)l+1)$ (`example_order3.py`, exact). This is (7.2).

(A3)$_d$: $s=d-3\ge2$, so the constant in (7.2) is positive. For $l\ne1$ the factor $|\Gamma(\frac{l-1+i\tau}2)|^2$ is finite and positive for all real $\tau$. For $l=1$, $\tau^2|\Gamma(\frac{i\tau}2)|^2=\frac{2\pi\tau}{\sinh(\pi\tau/2)}$, which is positive also at $\tau=0$. By (T3) the squared quotient is comparable to $|\tau|^{-d-2}$ for large $|\tau|$. So $b_l(\tau)\ge c_l\tau^2(1+|\tau|)^{-N}$ and $b_1(\tau)\ge c_1(1+|\tau|)^{-N}$. $\square$

*Consequence and test.* By Theorem 1 with $\kappa=3$, $(d-3,d)$ is positive for every integer $d\ge5$. As in Section 6, with $d'=d+4$, $s'=d+1$ and $j=1+(d-s)$, (N2) then gives that $(s,d)$ is positive for all real $s>1$ and integers $d$ with $0<d-s\le3$. This is (N3), so Theorem 1 is consistent with this black box, and (N3) follows from Theorem 1 and (N2).

## 8. Numerical checks (`code_blind_A4/`)

$B^*$ was computed in two independent ways: from the multipliers (5.3), as a sum over $l$ and an integral over $\tau$; and, if all exponents lie in $(-\frac d2,0)$, from the convolution formula: the double Fourier transform of $P^aQ^bR^c$ is a constant times $\int|k|^{-2c-d}|k-\eta|^{-2a-d}|k-\zeta|^{-2b-d}dk$.

- *Null forms* (cyclic sum $0$) at the triangle $(P,Q,R)=(0.3,1,2.1)$, for $(\kappa,d)=(5,7)$, $(3.6,6)$, $(4.2,6)$: both ways agree to about 12 digits. The cyclic sum of $B^*$, computed from the multipliers, is $0$ up to $2\cdot10^{-14}$. This tests (A1) and (5.3) together.
- *The kernel $B_3$*, $d=5,6,8$: (7.2) agrees with the sum of the functions (7.3) to $10^{-12}$; the cyclic sum of $B_3^*$ agrees with $c^2p_{d-3}$, with $c$ from (0.3), to 9 digits.
- *(A2)* for $B_3^*$, $d=5$, $s=2$: $B_3^*M^{s+1}\mathfrak m^{s-1}$ stays between $-2.8$ and $3.8$ when the shortest side goes from $10^{-1}$ to $10^{-4}$, for five directions and both kinds of diagonals.

## 9. Special cases and remarks

1. *Self-dual case $s=\kappa=d/2$.* The factor in (5.3) is $1$, so $B^*$ and $B$ have the same quadratic form by (5.2), and $B^*=B$. This agrees with the star-triangle relation, which maps $P^aQ^bR^c$ to $P^bQ^aR^c$ in this case.
2. *Involution.* $\widehat{F^*}(y,-z)=F(-y,-z)=F(y,z)$, so $(B^*)^*=B$; the factors in (5.3) for $\kappa\to s$ and $s\to\kappa$ are inverse to each other.
3. *Where the hypotheses enter.* $\kappa<d-1$ gives $s>1$; this is used for the first estimate in Lemma 2 and for $M^{-2s}\le M^{-s-1}m^{1-s}$. The condition $\kappa>1$ is part of the definition of a positive pair. The two halves of (A2) are exchanged: the decay $M^{-\kappa-1}$ of $B$ becomes the singularity $\mathfrak m^{1-s}$ of $B^*$, and the singularity $\mathfrak m^{1-\kappa}$ becomes the decay $M^{-s-1}$.
4. *Monomials.* They are used only in Lemma 1. Theorem 1 and its proof hold for every kernel $B$ of order $\kappa$ with (A1), (A2), (A3)$_d$ for which $F$ is smooth on $\Omega$ and has the bounds of Lemma 1. For a kernel that is only continuous, I do not claim that $B^*$ has pointwise values.
5. *Dependence on $d$.* $B^*$ depends on $d$, and (A3) is proved for this $d$ only. Corollary 2 uses only the positivity of the pair $(s',d')$, so this does no harm.

## 10. Literature (searched after the proofs were written)

- *Known ingredients.* The Fourier transform of $|y|^{-\kappa-i\tau}Y_{lm}$, and the fact that the Fourier transform of a translation invariant three-point kernel is again a three-point kernel (star integrals, star-triangle relation; standard in the theory of Feynman integrals). Positivity of quadratic forms with Riesz transforms by the Mellin transform and spherical harmonics occurs in Cordoba-Cordoba-Fontelos (J. Math. Pures Appl. 2006) and Balodis-Cordoba (Adv. Math. 2007).
- *Background.* For $s>1$ the symmetrization $p_s$ changes sign, and there is no nonnegative pointwise analogue of the Menger curvature (Farag, Publ. Mat. 43 (1999)); for $0<s<1$ it is positive (Prat, Int. Math. Res. Not. 2004).
- *Verdict.* I found no earlier statement of the duality $s\leftrightarrow d-s$ for kernels with (A1), (A2), (A3)$_d$, and none of Corollary 2. This was a short search on the web (three queries), not a complete one. No result showed text from a copy of this repository.

## 11. Files

- `code_blind_A4/dual_lib.py`: multipliers, $B^*$ from the multipliers, star integrals.
- `code_blind_A4/check_dual.py`, `check_dual.txt`: Section 8.
- `code_blind_A4/example_order3.py`, `example_order3.txt`: (A1), (7.1) and $\operatorname{Re}E$ of Section 7, exact.
