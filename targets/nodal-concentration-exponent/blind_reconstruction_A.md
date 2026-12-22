Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the exponent of $\varepsilon$ in the concentration of the number of nodal components

Started 2026-12-22, 02:30 PT. First version saved 02:48 PT, completed 03:22 PT (simulation, sources, clarifications; no step of a proof was changed). Input: `blind_statements_A.md` (md5 106b948dd366440c957967209cd9dba5) and my own earlier report `targets/nodal-small-components-clt/blind_reconstruction_A.md` (below: **[R1]**). `blind_hints_A.md` was not opened.

## Verdict table

| claim | verdict | where |
|---|---|---|
| Theorem 1: $\mathbb P\{\lvert N(f_n)/n^2-a\rvert>\varepsilon\}\le2\exp(-c\varepsilon n/\log^{5/2}(1/\varepsilon))$ for $n\ge n_0(\varepsilon)$ | VALID, proved | §§2–5 |
| Theorem 2: $\mathbb P\{N(f_n)/n^2<a-\varepsilon\}\ge\exp(-C\varepsilon n)$ for $n\ge n_0(\varepsilon)$ | VALID, proved | §1 |
| Corollary 3: $p_*=1$ | VALID, proved | §6 |

No correction is needed. The order of the quantifiers is essential: $c,C$ are absolute, $n_0$ depends on $\varepsilon$ (see §7).

**Route.** *Theorem 2:* add an independent Gaussian field that is large on the band $\{|\mathrm{latitude}|<\alpha\}$, $\alpha\asymp\varepsilon$, and lives in a subspace of dimension $\asymp\alpha^2n$; it looks locally like one plane wave and destroys most nodal domains of the band; the entropy is $O(\alpha n)$. *Theorem 1:* let $\mu$ be the law of $f_n$ conditioned on a deviation event $A$, $H=-\log\mathbb P(A)$ its relative entropy. It is enough to show $|\mathbb E_\mu N-\mathbb E N|\le C\log^{5/2}(1/\varepsilon)\,nH+\frac\varepsilon4n^2$. Realise $\mu$ by the Föllmer drift $u_t$, $\mathbb E\int_0^1\|u_t\|^2dt=2H$. Split $N$ by the diameter $2^j/n$ of the components, $2^j\le C/\varepsilon$: the $j$-th local functional has size $\lesssim2^{-j}$ and depends on $\asymp2^j$ angular modes, so every scale contributes equally to the second derivative of the heat flow of $N$. The first derivative and the second chaos vanish at time $0$ (invariance and homogeneity), and the third derivative is small in Hilbert–Schmidt norm ($O_\varepsilon(n^{5/2})=o(n^3)$ for its square), because the correlation of $f_n$ at distance $\beta$ is $O((n\sin\beta)^{-1/2})$ and its third power has integral $O(n^{-3/2})$. So the drift acts only to second order, and the gain is linear in $H$.

## 0. Conventions

$c,C>0$ are absolute constants that may change; $C(\varepsilon)$ depends on $\varepsilon$. $\ell=\log(1/\varepsilon)$, $\varepsilon\le\varepsilon_0$. "$n\ge n_0(\varepsilon)$" is assumed throughout. $V_n$, $\langle f,h\rangle=\frac{2n+1}{4\pi}\int fh\,d\sigma$, $k_x=P_n(\langle x,\cdot\rangle)$, $\gamma$ = standard Gaussian measure of $V_n$ = law of $f_n$ as in [R1, §0]. $N(f)$ is defined for every $f\in V_n$ for which $0$ is a regular value.

*Local coordinates.* For $x\in\mathbb S^2$ with an oriented orthonormal frame, $\hat f^x(u)=f(\exp_x(u/n))$, $u\in\mathbb R^2$; $e^x_m$, $|m|\le n$, is the orthonormal basis of [R1, §1], $c^x_m(f)=\langle f,e^x_m\rangle$; $H^K_x$ = real span of $e^x_m$, $|m|\le K$; $P^K_x$ = orthogonal projection to $H^K_x$, of rank $2K+1$. $\mathbb A_x$ = average over all $x$ with frame ($SO(3)$ with Haar measure; $=\frac1{4\pi}\int d\sigma$ for frame-independent functions). $B_r=\{|u|<r\}$.

(0.1) By irreducibility of $V_n$: $\mathbb A_xP^K_x=\frac{2K+1}{2n+1}I$; for the projection to $\mathrm{span}(\mathrm{Re}\,e_m^x,\mathrm{Im}\,e_m^x)$ the average is $\frac{2}{2n+1}I$ ($m\ne0$); for fixed $q\in\mathbb R^2$ and $z=\exp_x(q/n)$, $\mathbb A_x\,k_z\otimes k_z=\frac1{2n+1}I$.

(0.2) [R1, Lemma 3] For $1\le R\le\sqrt n$ and complex $u\in\mathbb C^2$, $|u|\le R$: $|e^x_m(\exp_x(u/n))|\le\frac{(CR)^{|m|}e^{CR}}{|m|!}$. In particular there is $C_1$ such that for $|m|\ge C_1R$ this function and its derivatives of order $\le2$ are $\le e^{-|m|}$ on $B_R$.

(0.3) For fixed $R$ and $n\ge n_0(R)$ the derivatives of order $\le4$ of $\hat f^x_n$ on $B_R$ have variances $\le C$ (they converge to those of the random plane wave $g$; [R1, Lemma 3], whose proof gives derivatives of every order).

(0.4) *Deterministic facts for regular $f\in V_n$.* The number of nodal domains is $N(f)+1$. Every nodal domain has area $\ge c/n^2$ (Faber–Krahn on $\mathbb S^2$). Hence $N(f)\le Cn^2$, and every nodal component $\gamma$ has $\mathcal H^1(\gamma)\ge c/n$ (both sides of $\gamma$ contain a nodal domain; isoperimetric inequality). $\mathcal H^1\{f=0\}\le2\pi n$, because a great circle meets $\{f=0\}$ in at most $2n$ points or lies in it. A component of diameter $\ge r/n$ has length $\ge2r/n$, so there are at most $\pi n^2/r$ of them.

## 1. Proof of Theorem 2

**1.1 Local functional.** For $f\in V_n$ let $\Omega_x$ be the nodal domain of $x$ and $F^R_x(f)=\frac{\mathbf 1[n\,\mathrm{diam}\,\Omega_x\le R]}{n^2\sigma(\Omega_x)}\le C$. Then
$$0\le N(f)+1-n^2\int F_x^R(f)\,d\sigma(x)=\#\{\Omega:n\,\mathrm{diam}\,\Omega>R\}\le\frac{\pi n^2}R+CR^2+1 .\tag{1.1}$$
[Fix $x_0$ off the nodal set. For a nodal domain $\Omega\not\ni x_0$ let $\gamma_\Omega$ be the component of $\partial\Omega$ that separates $\Omega$ from $x_0$; $\Omega\mapsto\gamma_\Omega$ is injective. If $n\,\mathrm{diam}\,\gamma_\Omega\ge R$, use (0.4). If not, either $\Omega$ is on the small side of $\gamma_\Omega$ and $n\,\mathrm{diam}\,\Omega\le R$, or $x_0$ is on the small side; the curves of the last kind are nested in the disc of radius $R/n$ about $x_0$, so there are at most $CR^2$.]
In the plane let $F^R(U)=\mathbf 1[\mathrm{diam}\,\Omega_0(U)\le R]/\mathrm{area}\,\Omega_0(U)$, $\Omega_0(U)$ the component of $\{U\ne0\}$ containing $0$, for solutions of $\Delta U+U=0$; again $F^R\le C$. $F^R$ is continuous in $C^1(\bar B_{R+2})$ at every $U$ with $U(0)\ne0$, no singular zero in $\bar B_{R+2}$ and $\mathrm{diam}\,\Omega_0(U)\ne R$. For $U=g+\xi$ with $\xi$ Gaussian and independent of $g$ these exceptions have probability $0$ (the last one by the non-degeneracy of $(U(p),U(q),\partial_\tau U(p),\partial_\tau U(q))$, [R1, Lemma 6]). So
$$\bar a_R:=4\pi\,\mathbb EF^R(g)=\lim_n\int\mathbb EF^R_x(f_n)d\sigma(x),\qquad a-\frac CR\le\bar a_R\le a.\tag{1.2}$$

**1.2 The tilt.** Let $Y_n^m$, $|m|\le n$, be the standard basis with respect to the north pole, $W=\mathrm{span}\{Y_n^m:|m|\ge n\cos\alpha\}$, $\dim W\le\alpha^2n+2$, $P_W$ the projection, and
$$b=\frac{A^2}\alpha,\qquad\xi\sim N(0,bP_W)\ \text{independent of }f_n,\qquad\nu=\text{law of }f_n+\xi .$$
$A\ge1$ is an absolute constant and $0<\alpha\le\alpha_0$.

*Local limit of $\xi$.* Let $x$ have latitude $l$, let the first axis of the frame point to the east, $e_\psi=(\cos\psi,\sin\psi)$. For fixed $u,v\in\mathbb R^2$ consider the complex measure $\mathfrak m_n=\sum_mY_m(\exp_x\frac un)\overline{Y_m(\exp_x\frac vn)}\,\delta_{m/n}$ on $[-1,1]$, $Y_m$ the normalised basis functions. Its total variation is $\le1$, and by Mehler–Heine
$$\int e^{its}d\mathfrak m_n(s)=P_n\big(\cos d(\mathrm{Rot}_{t/n}\exp_x\tfrac un,\exp_x\tfrac vn)\big)\to J_0(|u-v+t\cos l\,e_0|)=\frac1{2\pi}\int_0^{2\pi}e^{i\langle u-v,e_\psi\rangle}e^{it\cos l\cos\psi}d\psi .$$
So $\mathfrak m_n$ converges weakly to the image of $\frac1{2\pi}e^{i\langle u-v,e_\psi\rangle}d\psi$ under $\psi\mapsto\cos l\cos\psi$. For $u=v$ the limit has no atoms; by Cauchy–Schwarz the variation of $\mathfrak m_n$ near $\pm\cos\alpha$ is uniformly small. Hence the covariance $b\,\mathfrak m_n(\{|s|\ge\cos\alpha\})$ of $\hat\xi^x$ converges to
$$\frac b{2\pi}\int_{S_l}e^{i\langle u-v,e_\psi\rangle}d\psi,\qquad S_l=\{\psi:|\cos\psi|\ge\cos\alpha/\cos l\} .$$
As $P_W\le I$, derivatives of $\hat\xi^x$ have variances $\le Cb$, so $\hat\xi^x\to\xi_l$ in law in $C^1$ on compact sets, $\xi_l$ the Gaussian field with this covariance. $\xi_l=0$ if $|l|>\alpha$.

*Few small domains in the band.* **Claim.** For every $\eta>0$, $\kappa\in(0,\frac12)$ there are $A$, $\alpha_0$ such that $\mathbb E\frac1{\mathrm{area}\,\Omega_0(g+\xi_l)}\le\eta$ for $\alpha\le\alpha_0$, $|l|\le(1-\kappa)\alpha$.
*Proof.* $S_l$ consists of two arcs of half-length $\alpha_l=\arccos\frac{\cos\alpha}{\cos l}$ around $0$ and $\pi$, $c\sqrt\kappa\,\alpha\le\alpha_l\le\alpha$. So $\xi_l(y)=\mathrm{Re}(e^{iy_1}\zeta(y))$ with $\zeta(y)=\int_{|\psi|\le\alpha_l}e^{i(y_1(\cos\psi-1)+y_2\sin\psi)}dw(\psi)$, $w$ complex white noise of intensity $\frac{2b}\pi$. $Z=\zeta(0)$ is complex Gaussian with $\mathbb E|Z|^2=\frac{4b\alpha_l}\pi\in[c\sqrt\kappa A^2,CA^2]$, and $\zeta-Z$ has $C^1(B_{R_0})$ norm $O(R_0A\alpha)$ times a variable with Gaussian tails. Let $R_0\ge10$, $A_0\ge1$ and suppose $|Z|\ge2A_0$, $\|g\|_{C^1(B_{R_0})}+\|e^{iy_1}(\zeta-Z)\|_{C^1(B_{R_0})}\le\frac{A_0}{10}$. Then $U=g+\xi_l=|Z|\cos(y_1+\phi)+E$ with $\|E\|_{C^1(B_{R_0})}\le\frac{|Z|}{20}$. Say $U(0)>0$. Let $s_0$, $|s_0|\le2$, be the point nearest to $0$ with $\cos(s_0+\phi)=1$. On the segment from $0$ to $(s_0,0)$: where $\cos(y_1+\phi)\ge\frac1{10}$, $U>0$; where $|\cos(y_1+\phi)|<\frac1{10}$, $U$ increases towards $s_0$, starting from $U(0)>0$. So the segment lies in $\Omega_0$, and so does $\{|y_1-s_0|\le1,|y_2|\le R_0/2\}$. Hence $\mathrm{area}\,\Omega_0\ge2R_0$. Since always $1/\mathrm{area}\,\Omega_0\le C$, the expectation is at most $\frac1{2R_0}+C\,\mathbb P(\text{exception})$. Choose $R_0$, then $A_0$, then $A$, then $\alpha_0$. ∎

**1.3 Expectation.** By (1.1), dominated convergence and (1.2), for fixed $\alpha,R$:
$$\limsup_n\frac{\mathbb EN(f_n+\xi)}{n^2}\le\int\mathbb EF^R(g+\xi_{l(x)})d\sigma(x)+\frac CR\le a-\int_{|l|<\alpha}\Big(\frac{\bar a_R}{4\pi}-\mathbb EF^R(g+\xi_l)\Big)d\sigma+\frac CR .$$
Here $\bar a_R\ge a/2$ for $R\ge C$. Use the claim with $\eta=\frac a{32\pi}$ for $|l|\le(1-\kappa)\alpha$ and the bound $C$ for the rest of the band, whose area is $\le C\kappa\alpha$; with $\kappa$ a small absolute constant the integral is $\ge c_2\alpha$, $c_2>0$ absolute. Put $\alpha=4\varepsilon/c_2$ and $R=C'/\varepsilon$. Then $\mathbb E_\nu N\le(a-3\varepsilon)n^2$ for $n\ge n_0(\varepsilon)$.

**1.4 Change of measure.** Let $\mathcal S=\{N<(a-\varepsilon)n^2\}$. As $N\ge0$, Markov's inequality gives $\nu(\mathcal S)\ge1-\frac{a-3\varepsilon}{a-\varepsilon}\ge\frac{2\varepsilon}a$. With $\mathfrak d=\dim W$,
$$\frac{d\gamma}{d\nu}(f)=(1+b)^{\mathfrak d/2}\exp\Big(-\frac{b\,\chi}2\Big),\qquad\chi=\frac{\|P_Wf\|^2}{1+b},$$
and $\chi$ has the $\chi^2_{\mathfrak d}$ law under $\nu$, so $\nu(\chi>2\mathfrak d+C\log\frac a\varepsilon)\le\frac\varepsilon a$. Hence
$$\mathbb P(f_n\in\mathcal S)\ge\frac\varepsilon a\exp\Big(-\frac{A^2}{2\alpha}\big(2\alpha^2n+4+C\log\tfrac a\varepsilon\big)\Big)\ge\exp(-2A^2\alpha n)=\exp(-C\varepsilon n)\qquad(n\ge n_0(\varepsilon)).\qquad∎$$

## 2. Entropy tools

$\mu$ is a probability measure on $V_n$ with bounded density $\phi=d\mu/d\gamma$; $H=H(\mu|\gamma)=\int\phi\log\phi\,d\gamma$.

**2.1 Föllmer process.** Let $\mathbb W$ be Wiener measure on $C([0,1];V_n)$, $X$ the canonical process, $d\mathbb P_\mu=\phi(X_1)d\mathbb W$, $\phi_t(v)=\mathbb E\phi(v+\sqrt{1-t}\,G)$ with $G\sim\gamma$, $u_t=\nabla\log\phi_t(X_t)$. Under $\mathbb P_\mu$: $X_1\sim\mu$, $B_t=X_t-\int_0^tu_sds$ is a standard Brownian motion for the filtration $(\mathcal F_t)$ of $X$, and
$$\mathbb E\int_0^1\|u_t\|^2dt=2H .\tag{2.1}$$
[Girsanov; $\log\phi_t(X_t)=\int_0^t\langle u,dB\rangle+\frac12\int_0^t\|u\|^2$, $\phi_t\le\|\phi\|_\infty$ gives integrability by localisation, and $\mathbb E\log\phi_t(X_t)\uparrow H$.] All expectations $\mathbb E$ below that involve $X,B,u$ are with respect to $\mathbb P_\mu$.

**2.2 Marginals.** For the orthogonal projection $P$ to a subspace $E$ let $\gamma_E$ be its standard Gaussian measure. Then $H(P_*\mu|\gamma_E)\le\frac12\mathbb E\int_0^1\|Pu_t\|^2dt$.
[For bounded continuous $\psi$ on $E$ let $\psi_t=\log\mathbb Ee^{\psi(\cdot+\sqrt{1-t}G_E)}$, so $\partial_t\psi_t+\frac12\Delta\psi_t+\frac12|\nabla\psi_t|^2=0$. By Itô's formula the drift of $\psi_t(PX_t)$ is $\langle\nabla\psi_t,Pu_t\rangle-\frac12|\nabla\psi_t|^2\le\frac12\|Pu_t\|^2$. So $\int\psi\,d(P_*\mu)\le\log\int e^\psi d\gamma_E+\frac12\mathbb E\int\|Pu\|^2$; take the supremum over $\psi$.]
Consequently, if $\mathbb A_xP_x=\varkappa I$ for a family of projections, then
$$\mathbb A_x\,H\big((P_x)_*\mu\,|\,\gamma\big)\le\varkappa H.\tag{2.2}$$

**2.3 Consequences.** By $\mathbb E_\mu\psi\le\frac1\theta(H(\mu|\gamma)+\log\mathbb E_\gamma e^{\theta\psi})$, $\theta>0$ (Gibbs variational principle):
(i) *Rare events.* If the event $\mathcal E_x$ depends on $P_x^Kf$ only and $\gamma(\mathcal E_x)\le p<1$ for all $x$, then (take $\psi=\mathbf 1_{\mathcal E_x}$, $e^\theta=p^{-1/2}$)
$$\mathbb A_x\,\mu(\mathcal E_x)\le\frac2{\log(1/p)}\Big(\frac{2K+1}{2n+1}H+\sqrt p\Big).\tag{2.3}$$
(ii) $\mathbb E_\mu\|f\|^2\le4H+2\log2\,(2n+1)$, and $\mathbb A_x\mathbb E_\mu|c^x_m|^2=\frac{\mathbb E_\mu\|f\|^2}{2n+1}$ for each $m$ by (0.1). So this is $\le C$ if $H\le n$.
(iii) Let $0<\tau_0<1$ and $Y=X_{1-\tau_0}+B_1-B_{1-\tau_0}$. The law of $X_{1-\tau_0}$ has density $\phi_{1-\tau_0}\le\|\phi\|_\infty$ and relative entropy $\le H$ with respect to $N(0,(1-\tau_0)I)$; adding the independent increment is a Markov kernel that maps $N(0,(1-\tau_0)I)$ to $\gamma$. So the law of $Y$ has bounded density and relative entropy $\le H$ with respect to $\gamma$, and (2.2), (2.3) hold for it.

## 3. The local functionals

**3.1 Definition.** Let $\kappa(r)=(1-r)_+$, $\bar\kappa(r)=\min(1,(2-r)_+)$, $\kappa_n=n^2\int\kappa(n\,d(x,y))d\sigma(x)\to\frac\pi3$. A nodal component $\gamma$ is of *class* $0$ if $n\,\mathrm{diam}\,\gamma<2$ and of class $j\ge1$ if $2^j\le n\,\mathrm{diam}\,\gamma<2^{j+1}$. Let $Z_j(f)$ be the union of the components of class $j$, $Z=\{f=0\}$, $\gamma_y$ the component of $y\in Z$, and
$$F_j(f;x)=\frac1{\kappa_n}\int_{Z_j(f)}\kappa(n\,d(x,y))\frac{d\mathcal H^1(y)}{\mathcal H^1(\gamma_y)},\qquad\mathcal L(f;x)=n\int_Z\bar\kappa(n\,d(x,y))\,d\mathcal H^1(y).$$
The number of components of class $j$ is $n^2\int F_j(f;x)d\sigma(x)$. Since $n\mathcal H^1(\gamma)\ge c2^j$ in class $j$, by (0.4)
$$F_j\le C2^{-j}\mathcal L,\qquad\sum_jF_j\le C\mathcal L,\qquad0\le N(f)-n^2\int\sum_{j<J}F_j\,d\sigma\le\pi n^22^{-J}.\tag{3.1}$$
Let $\chi=1$ on $[0,1]$, $0$ on $[2,\infty)$, linear between, and for $\Lambda\ge1$
$$\Phi_j(f;x)=F_j(f;x)\,\chi\big(\mathcal L(f;x)/\Lambda\big),\qquad0\le\Phi_j\le C_0\Lambda2^{-j},\qquad0\le F_j-\Phi_j\le F_j\mathbf 1[\mathcal L>\Lambda].\tag{3.2}$$
$\Phi_j(f;x)$ depends only on $\hat f^x$ in $B_{R_j}$, $R_j=2^{j+1}+4$; put $\Phi_j(f;x)=0$ if $\hat f^x$ has a singular zero in $\bar B_{R_j}$. $\Phi_j$ is frame-independent, $\Phi_j(f\circ Q^{-1};Qx)=\Phi_j(f;x)$ for $Q\in SO(3)$, and $\Phi_j(tf;x)=\Phi_j(f;x)$ for $t>0$.

**3.2 Lemma (nodal length).** If $\mu$ has bounded density and $H=H(\mu|\gamma)$, then $\mathbb E_\mu\mathbb A_x\big[\mathcal L\,\mathbf 1(\mathcal L>\Lambda)\big]\le C\big(\frac Hn+e^{-c\Lambda}\big)$.

*Proof.* (α) *Deterministic bound.* Let $q_1,q_2,q_3\in B_1$ be fixed non-collinear points, $U=\hat f^x$, and $M_x=\sup|U|$ over the complex ball $\{u\in\mathbb C^2:|u|\le8\}$. For every $y\in\bar B_2$ and every unit vector $t$ some $i$ satisfies $y\ne q_i$ and $|\sin\angle(t,y-q_i)|\ge c$ (compactness). With $\ell_{q,\theta}$ the line through $q$ in direction $\theta$, the area formula for $y\mapsto\arg(y-q_i)$ gives $\mathcal H^1(\{U=0\}\cap B_2)\le C\sum_i\int_0^\pi\#(\{U=0\}\cap B_2\cap\ell_{q_i,\theta})d\theta$. The function $s\mapsto U(q_i+se^{i\theta})$ is holomorphic for $|s|\le5$ and bounded by $M_x$; by Jensen's formula it has at most $C\log\frac{M_x}{|U(q_i)|}$ zeros in $|s|\le3$. So
$$\mathcal L(f;x)\le C\sum_{i=1}^3\log\frac{M_x}{|U(q_i)|}\le C_3\mathcal Y_x,\qquad\mathcal Y_x=\sum_{|m|\le n}A_m+\sum_{i=1}^3D_i,\quad A_m=\log(1+w_m|c^x_m|),\ D_i=\log^+\frac1{|U(q_i)|},$$
where $w_m=\frac{C^{|m|+1}}{|m|!}$, $M_x\le\sum w_m|c_m^x|$ by (0.2), and $\log(1+\sum a_m)\le\sum\log(1+a_m)$.
(β) Let $\Lambda'=\Lambda/C_3$, $\lambda_m=\frac{\Lambda'}{12}2^{-|m|}$, $\lambda_D=\frac{\Lambda'}{12}$. As $\sum_m\lambda_m+3\lambda_D\le\frac{\Lambda'}2$, $\mathcal L\mathbf 1(\mathcal L>\Lambda)\le2C_3(\mathcal Y_x-\frac{\Lambda'}2)_+\le2C_3\big[\sum_m(A_m-\lambda_m)_++\sum_i(D_i-\lambda_D)_+\big]$.
(γ) $A_m$ depends on a projection of $f$ of rank $\le2$, $D_i$ on one of rank $1$. By (0.1), (2.2) the averages over $x$ of the relative entropies $h_{x,m},h_{x,i}$ of these marginals are $\le\frac{2H}{2n+1}$. Apply the variational principle with $\theta_m=2^{|m|}$: since $\theta_m\lambda_m=\frac{\Lambda'}{12}$ and $\sup_m2^{|m|}w_m<\infty$,
$$\mathbb E_\mu(A_m-\lambda_m)_+\le2^{-|m|}\big(h_{x,m}+e^{-\Lambda'/12}\,\mathbb E_\gamma e^{2^{|m|}w_m|c_m|}\big)\le2^{-|m|}\big(h_{x,m}+Ce^{-\Lambda'/12}\big),$$
and with $\theta=\frac12$: $\mathbb E_\mu(D_i-\lambda_D)_+\le2(h_{x,i}+e^{-\Lambda'/24}\,\mathbb E|N(0,1)|^{-1/2})$. Average over $x$ and sum. ∎

**3.3 Lemma (stability).** Let $0<\delta\le\delta_0$, $\Lambda\ge1$, $f,h\in V_n$, $U=\hat f^x$, $V=\hat h^x$, $R=R_j$. Assume $\|U-V\|_{C^2(\bar B_R)}\le\delta^4$ and
(S0) $\|U\|_{C^2(\bar B_R)}\le\delta^{-1/16}$; (S1) $|U|>\delta$ or $|\nabla U|>\delta$ at each point of $\bar B_R$; (S3) there are no $p\ne q$ in $\bar B_{R-1}$ with $U(p)=U(q)=0$, $\partial_\tau U(p)=\partial_{\tau'}U(q)=0$ ($\tau,\tau'$ orthogonal at $p$, $q$ to the geodesic $pq$) and $|d_n(p,q)-2^i|\le\delta$ for some $i\in\{j,j+1\}$, $i\ge1$.
Then $|\Phi_j(f;x)-\Phi_j(h;x)|\le C\delta^{1/4}$.

*Proof.* As in [R1, Lemma 5]: with $U_t=(1-t)U+tV$ we have $|\nabla U_t|\ge\frac\delta2$ on $\{U_t=0\}$, and the flow of $X_t=-(V-U)\nabla U_t/|\nabla U_t|^2$ carries $\{U=0\}\cap B_{R-1/2}$ into $\{V=0\}$ with displacement $\le2\delta^3$; the backward flow is the inverse. On $\{U_t=0\}$, $|DX_t|\le\frac{|\nabla(V-U)|}{|\nabla U_t|}+\frac{C|V-U||D^2U_t|}{|\nabla U_t|^2}\le\delta^{3/2}$, so lengths of arcs change by factors $1+O(\delta^{3/2})$. By (S3) and the first variation formula no closed component in $B_{R-1}$ has diameter within $\delta$ of $2^j$ or $2^{j+1}$, so classes are preserved; components of class $j$ that meet $B_1$ lie in $B_{2^{j+1}+1}$, for $U$ and for $V$.
*Length of $\{U=0\}\cap B_3$:* in a square of side $s=c\delta^{17/16}$ that contains a zero $y_0$ of $U$ the direction of $\nabla U$ varies by less than $\frac1{10}$, so the nodal set in the square is a graph with slope $\le\frac15$ over a segment; its length is $\le2s$. Hence $\mathcal H^1(\{U=0\}\cap B_3)\le Cs^{-1}\le C\delta^{-17/16}$.
As $\kappa,\bar\kappa$ are Lipschitz and $n\mathcal H^1(\gamma)\ge c$, both $|F_j(f;x)-F_j(h;x)|$ and $|\mathcal L(f;x)-\mathcal L(h;x)|$ are $\le C\delta^{3/2}\delta^{-17/16}=C\delta^{7/16}$. If $\chi(\mathcal L/\Lambda)=0$ for both functions, both $\Phi_j$ vanish. Otherwise both values of $\mathcal L$ are $\le3\Lambda$, hence both values of $F_j$ are $\le C\Lambda$. So in every case $|\Phi_j(f;x)-\Phi_j(h;x)|\le C\delta^{7/16}$. ∎

**3.4 Parameters.** From now on
$$\delta=\varepsilon^{100},\quad\Lambda=C_2\ell,\quad\frac{C_4}\varepsilon\le2^J\le\frac{2C_4}\varepsilon,\quad K_j=\lceil C_1(2^j+\ell)\rceil\ (0\le j<J).$$
$C_1,C_2,C_4$ are large absolute constants. Say that $x$ is *$j$-unstable* for $f$ if $U=\widehat{P^{K_j}_xf}^x$ violates (S0), (S1) or (S3) on $B_{R_j}$; this depends on $P_x^{K_j}f$ only.

**Lemma.** $\gamma(x\text{ is }j\text{-unstable})\le\varepsilon^{40}$ for $j<J$.
*Proof.* By (0.2), $\widehat{P^{K_j}_xf_n}^x$ differs from $\hat f^x_n$ on $B_{R_j}$, with derivatives of order $\le2$, by $\sum_{|m|>K_j}|c_m|e^{-|m|}$. The vectors $(g(y),\nabla g(y))$ and $(g(p),g(q),\partial_\tau g(p),\partial_\tau g(q))$, $\tau\perp p-q$, $|p-q|\ge1$, have covariance matrices $\ge c$: for the second one by [R1, Lemma 6] for each $|p-q|>0$, and for $|p-q|\to\infty$ the matrix tends to $\mathrm{diag}(1,1,\frac12,\frac12)$. So for $\varepsilon\le\varepsilon_0$, $n\ge n_0(\varepsilon)$ the corresponding vectors for $U=\widehat{P^{K_j}_xf_n}^x$ have densities $\le C$. (S0): by Sobolev's inequality in unit discs and (0.3) the probability of failure is $\le CR_j^2\delta$ (sixteenth moments). (S1): a $\delta$-net has $CR_j^2\delta^{-2}$ points, each contributes $C\delta(\delta^{15/16})^2$; total $CR_j^2\delta^{7/8}$. (S3): the pairs are covered by $CR_j^2\delta^{-2}\cdot2^j\delta^{-1}$ balls of radius $\delta$, each contributes $C(\delta^{15/16})^4$; total $CR_j^3\delta^{3/4}$. Since $R_j\le C/\varepsilon$, everything is $\le C\varepsilon^{-3}\varepsilon^{75}$. ∎

**3.5 Proposition.** Let $\hat N(f)=n^2\int\sum_{j<J}\hat F_j(f;x)\,d\sigma(x)$, $\hat F_j(f;x)=\Phi_j(P^{K_j}_xf;x)$. If $\mu$ has bounded density and $H=H(\mu|\gamma)\le n$, then for $n\ge n_0(\varepsilon)$
$$\mathbb E_\mu|N-\hat N|\le\frac\varepsilon{20}n^2+C\ell\,nH .$$
*Proof.* By (3.1), (3.2), $|N-\hat N|\le\pi n^22^{-J}+Cn^2\int\mathcal L\mathbf 1(\mathcal L>\Lambda)d\sigma+n^2\int\sum_{j<J}|\Phi_j(f;x)-\Phi_j(P_x^{K_j}f;x)|d\sigma$. The first term is $\le\frac\varepsilon{100}n^2$; by 3.2 the second has $\mu$-mean $\le C(nH+n^2\varepsilon^{2})$. For the third: if $x$ is not $j$-unstable for $f$ and $T_x^j:=\sum_{|m|>K_j}|c_m^x|e^{-|m|}\le\delta^4$, then by 3.3 (with $P_x^{K_j}f$ in the role of $f$, and $f$ in the role of $h$) the difference is $\le C\delta^{1/4}$; otherwise it is $\le C_0\Lambda2^{-j}$. By (2.3) with $p=\varepsilon^{40}$, $\mathbb A_x\mu(x\ j\text{-unstable})\le\frac1{20\ell}\big(\frac{2K_j+1}{2n+1}H+\varepsilon^{20}\big)$. By 2.3(ii), $\mathbb A_x\mu(T^j_x>\delta^4)\le\delta^{-8}\,\mathbb A_x\mathbb E_\mu(T_x^j)^2\le C\varepsilon^{-800}e^{-2K_j}\le\varepsilon^{20}$. So the third term has mean
$$\le Cn^2\sum_{j<J}\Big[\delta^{1/4}+\Lambda2^{-j}\Big(\frac{K_jH}{\ell n}+\varepsilon^{20}\Big)\Big]\le C\frac\Lambda\ell(J+\ell)\,nH+\varepsilon^{10}n^2\le C\ell\,nH+\varepsilon^{10}n^2.\qquad∎$$

## 4. The heat flow of $\hat N$

$\hat F_j(\cdot;x)$ is a function of $P_x^{K_j}f$ with $0\le\hat F_j\le b_j:=C_0\Lambda2^{-j}$. Let $D_j=2K_j+1$ and
$$Q=\sum_{j<J}b_jD_j\le C\Lambda\sum_{j<J}2^{-j}(2^j+\ell)\le C\Lambda(J+\ell)\le C\ell^2.\tag{4.1}$$
For $0\le t<1$, $\tau=1-t$, let $\hat N_t(v)=\mathbb E\hat N(v+\sqrt\tau G)$, $G\sim\gamma$. It is smooth and $\partial_t\hat N_t+\frac12\Delta\hat N_t=0$. $\|\cdot\|_{HS}$ is the Hilbert–Schmidt norm of multilinear forms on $V_n$.

**Lemma.** For all $v,h,u\in V_n$:
(4.2) $|D^2\hat N_t(v)[h,u]|\le\frac{CQn}\tau\|h\|\|u\|$;
(4.3) $\|D^3\hat N_t(v)[u,\cdot,\cdot]\|_{HS}\le\frac{CQn}{\tau^{3/2}}\|u\|$;
(4.4) $\|D^3\hat N_t(v)\|_{HS}^2\le C(\varepsilon,\tau_0)\,n^{5/2}$ if $\tau\ge\tau_0$;
(4.5) $\nabla\hat N_0(0)=0$ and $D^2\hat N_0(0)=0$.

*Proof.* For bounded $\Phi$ and $q\ge1$, $D^q\,\mathbb E\Phi(v+\sqrt\tau G)[h_1,\dots,h_q]=\tau^{-q/2}\mathbb E[\Phi(v+\sqrt\tau G){:}\langle G,h_1\rangle\cdots\langle G,h_q\rangle{:}]$, and if $\Phi$ depends on $P_xf$ only, $h_i$ may be replaced by $P_xh_i$. Write $P_x=P_x^{K_j}$; $\int P_xd\sigma(x)=\frac{4\pi D_j}{2n+1}I$.
(4.2): the summand $j$ is at most $n^2\frac{\sqrt2b_j}\tau\int\|P_xh\|\|P_xu\|d\sigma\le n^2\frac{\sqrt2b_j}\tau\frac{4\pi D_j}{2n+1}\|h\|\|u\|$ by Cauchy–Schwarz.
(4.3): let $S$ be a symmetric form (operator) with $\|S\|_{HS}=1$. The $L^2$ norm of ${:}\langle G,a\rangle\langle G,SG\rangle{:}$ is $\le\sqrt6\|a\|\|S\|_{HS}$. So the pairing of $D^3\hat N_t(v)[u,\cdot,\cdot]$ with $S$ is at most $\sum_jn^2\frac{\sqrt6b_j}{\tau^{3/2}}\int\|P_xu\|\|P_xSP_x\|_{HS}d\sigma$, and $\int\|P_xSP_x\|^2_{HS}d\sigma\le\int\mathrm{tr}(S^2P_x)d\sigma=\frac{4\pi D_j}{2n+1}$ because $\|P_xSP_x\|_{HS}\le\|SP_x\|_{HS}$. Cauchy–Schwarz gives the factor $\frac{4\pi D_j}{2n+1}\|u\|$.
(4.4): $D^3\hat N_t(v)=n^2\sum_j\int T_x^jd\sigma(x)$ with $T_x^j\in\mathrm{Sym}^3(H_x^{K_j})$, $\|T_x^j\|_{HS}\le\sqrt6b_j\tau^{-3/2}$. With $K=K_{J-1}\le C\ell/\varepsilon$, $|\langle T_x^i,T_y^j\rangle|\le\|T_x^i\|\|T_y^j\|\,\|P_x^KP_y^K\|^3$, and by [R1, (1.3)] $\|P_x^KP_y^K\|\le\min(1,C(\varepsilon)(n\sin d(x,y))^{-1/2})$. So the square is $\le C(\varepsilon,\tau_0)n^4\iint\min(1,(n\sin d)^{-3/2})d\sigma d\sigma\le C(\varepsilon,\tau_0)n^{5/2}$.
(4.5): $\hat N$ is $SO(3)$-invariant (see §3.1), so $\nabla\hat N_0(0)$ is an invariant vector of $V_n$, hence $0$, and $D^2\hat N_0(0)$ is an invariant symmetric form, hence $\varrho\langle\cdot,\cdot\rangle$ with $(2n+1)\varrho=\mathbb E[\hat N(G)(\|G\|^2-(2n+1))]=0$, because $\hat N(tf)=\hat N(f)$ for $t>0$ and $\|G\|$ is independent of $G/\|G\|$. ∎

## 5. Proof of Theorem 1

**5.1 Proposition.** Let $\mu$ have bounded density with respect to $\gamma$ and $H=H(\mu|\gamma)\le\varepsilon n$. For $n\ge n_0(\varepsilon)$: $|\mathbb E_\mu N-\mathbb E_\gamma N|\le C\ell^{5/2}nH+\frac\varepsilon4n^2$.

*Proof.* Use the process of 2.1 and put $\tau_0=\varepsilon^{900}$, $t_0=1-\tau_0$.

*Step 1: up to time $t_0$.* By Itô's formula and the heat equation, for $t\le t_0$ and with (4.5),
$$D^2\hat N_t(X_t)=\int_0^tD^3\hat N_s(X_s)[dB_s]+\int_0^tD^3\hat N_s(X_s)[u_s]ds,\qquad\nabla\hat N_t(X_t)=\int_0^tD^2\hat N_s(X_s)dB_s+\int_0^tD^2\hat N_s(X_s)u_sds .$$
By (4.4), (4.3), Cauchy–Schwarz and (2.1), with $\tau=1-t$,
$$\mathbb E\|D^2\hat N_t(X_t)\|_{HS}^2\le2C(\varepsilon)n^{5/2}+2C^2Q^2n^2\int_0^t\frac{ds}{(1-s)^3}\cdot2H\le C(\varepsilon)n^{5/2}+\frac{CQ^2n^2H}{\tau^2},$$
and then by (4.2)
$$\mathbb E\|\nabla\hat N_t(X_t)\|^2\le2\int_0^t\mathbb E\|D^2\hat N_s(X_s)\|_{HS}^2ds+2C^2Q^2n^2\int_0^t\frac{ds}{(1-s)^2}\cdot2H\le C(\varepsilon)n^{5/2}+\frac{CQ^2n^2H}\tau .$$
Finally $d\hat N_t(X_t)=\langle\nabla\hat N_t(X_t),dB_t\rangle+\langle\nabla\hat N_t(X_t),u_t\rangle dt$ and $\hat N_0(0)=\mathbb E_\gamma\hat N$, so
$$|\mathbb E\hat N_{t_0}(X_{t_0})-\mathbb E_\gamma\hat N|\le\Big(\int_0^{t_0}\mathbb E\|\nabla\hat N_t(X_t)\|^2dt\Big)^{1/2}(2H)^{1/2}\le CQ\,nH\sqrt{\log(1/\tau_0)}+C(\varepsilon)n^{5/4}H^{1/2}.$$
With (4.1), $\log(1/\tau_0)=900\ell$ and $H\le\varepsilon n$ this is $\le C\ell^{5/2}nH+C(\varepsilon)n^{7/4}$.

*Step 2: from $t_0$ to $1$.* Let $Y=X_{t_0}+B_1-B_{t_0}$, $w=\int_{t_0}^1u_tdt=X_1-Y$. As $B_1-B_{t_0}$ is independent of $\mathcal F_{t_0}$, $\mathbb E\hat N(Y)=\mathbb E\hat N_{t_0}(X_{t_0})$. So
$$|\mathbb E\hat N(X_1)-\mathbb E\hat N_{t_0}(X_{t_0})|\le4\pi n^2\sum_{j<J}\mathbb E\,\mathbb A_x|\hat F_j(Y+w;x)-\hat F_j(Y;x)| .$$
By (0.3) and Cauchy–Schwarz, $\|\widehat{P_x^{K_j}w}^x\|_{C^2(\bar B_{R_j})}\le C\|P_x^{K_j}w\|$. If this is $\le\delta^4$ and $x$ is not $j$-unstable for $Y$, the difference is $\le C\delta^{1/4}$ by 3.3; otherwise it is $\le b_j$. By 2.3(iii) and (2.3), $\mathbb A_x\mathbb P(x\ j\text{-unstable for }Y)\le\frac1{20\ell}(\frac{2K_j+1}{2n+1}H+\varepsilon^{20})$. By (0.1) and $\mathbb E\|w\|^2\le\tau_0\cdot2H$, $\mathbb A_x\mathbb P(C\|P_x^{K_j}w\|>\delta^4)\le C\delta^{-8}\frac{K_j}n\tau_0H\le C\varepsilon^{-800}\varepsilon^{900}\ell\le\varepsilon^{20}$. As in 3.5 the sum is $\le C\ell nH+\varepsilon^{10}n^2$.

*Step 3.* Add Steps 1, 2 and Proposition 3.5 for $\mu$ and for $\gamma$ (where $H=0$):
$$|\mathbb E_\mu N-\mathbb E_\gamma N|\le C\ell^{5/2}nH+\tfrac\varepsilon{10}n^2+2\varepsilon^{10}n^2+C(\varepsilon)n^{7/4}\le C\ell^{5/2}nH+\tfrac\varepsilon4n^2 .\qquad∎$$

**5.2 End of the proof.** Let $A$ be one of the events $\{N>(a+\varepsilon)n^2\}$, $\{N<(a-\varepsilon)n^2\}$, $\gamma(A)>0$, $\mu=\gamma(\cdot|A)$. Its density $\mathbf 1_A/\gamma(A)$ is bounded and $H(\mu|\gamma)=\log\frac1{\gamma(A)}=:H$. If $H>\varepsilon n$ there is nothing to prove. Otherwise, for $n\ge n_0(\varepsilon)$ with $|\mathbb E_\gamma N-an^2|\le\frac\varepsilon4n^2$,
$$\varepsilon n^2\le|\mathbb E_\mu N-an^2|\le\tfrac\varepsilon4n^2+C\ell^{5/2}nH+\tfrac\varepsilon4n^2,\qquad\text{so}\qquad H\ge\frac{\varepsilon n}{2C\ell^{5/2}} .$$
Thus $\gamma(A)=e^{-H}\le\exp\big(-\frac{c\,\varepsilon n}{\log^{5/2}(1/\varepsilon)}\big)$; add the two events. ∎

## 6. Proof of Corollary 3

*$p>1$ has the property.* Let $c,\varepsilon_0<1$ be as in Theorem 1. The function $\varepsilon^{1-p}\log^{-5/2}(1/\varepsilon)$ is positive and continuous on $(0,\varepsilon_0]$ and tends to $\infty$ at $0$; let $c_0>0$ be smaller than $c$ times its minimum and than $c\,\varepsilon_0\log^{-5/2}(1/\varepsilon_0)$. For $\varepsilon\le\varepsilon_0$, $n\ge n_0(\varepsilon)$ the probability is $\le2e^{-c_0\varepsilon^pn}$; for $\varepsilon\in(\varepsilon_0,1)$ it is at most the probability for $\varepsilon_0$, which is $\le2e^{-c_0n}\le2e^{-c_0\varepsilon^pn}$ for $n\ge n_0(\varepsilon_0)$. The finitely many remaining $n$ are absorbed by $C(\varepsilon)$.
*$p<1$ does not have it.* Otherwise by Theorem 2 $e^{-C\varepsilon n}\le C(\varepsilon)e^{-c_0\varepsilon^pn}$ for all $n\ge n_0(\varepsilon)$, so $c_0\varepsilon^p\le C\varepsilon$ for all $\varepsilon\le\varepsilon_0$, which is false for small $\varepsilon$. Hence $p_*=1$. ∎

## 7. Uniformity, special cases, tests

* **Search for counterexamples.** I looked for a tilt of $f_n$ that changes $N$ by $\varepsilon n^2$ at entropy $o(\varepsilon n)$ (up to logarithms). *Shift by a fixed $h$* (entropy $\frac12\|h\|^2$): locally one adds a wave of amplitude $\hat h^x$, the change of the mean is of second order in the amplitude, and $n^2\mathbb A_x\hat h^x(0)^2\approx\frac n2\|h\|^2$. *Rescaling $f\mapsto tf$:* $N$ does not change. *Change of the variances of the coefficients by a factor $1+\eta$ on a subspace of positive proportion:* entropy $\asymp\eta^2n$; a first-order effect $\asymp\eta n^2$ would give the exponent $2$ in $\varepsilon$, but the first-order effect is the pairing with the second chaos of $N$, which vanishes ((4.5)). So the cancellation of the second chaos is exactly what makes the exponent $1$ possible; for a functional without it the exponent is $2$: for example the length of $\{f_n=1\}$ changes to first order under $f\mapsto(1+\eta)f$, at entropy $\asymp\eta^2n$. (This item is heuristic and is not used in the proof.)
* **Uniformity in $n$.** The proof needs $n\ge n_0(\varepsilon)$ in four places: $\mathbb E N/n^2\to a$ without a rate, the comparison with the plane on discs of radius $C/\varepsilon$, $K_j\le n^{1/5}$, and the term $C(\varepsilon)n^{7/4}$ in 5.1. The statement claims no more.
* **Where the logarithms come from.** $\ell^{5/2}=\Lambda\cdot(J+\ell)\cdot\sqrt{\log(1/\tau_0)}$: the cut-off of the local nodal length, the number of diameter scales, and the time integral $\int_{\tau_0}^1d\tau/\tau$.
* **Simulation of the tilt of §1** (`code_blind_A/tilt_check.cpp`, `tilt_check.out`; grid step $0.3$ in the scaled variable; the same $f_n$ with and without tilt; one standard deviation). Let $\Delta=\frac{\mathbb EN(f_n)-\mathbb EN(f_n+\xi)}{n^2}$ and let $H=\frac12\dim W(b-\log(1+b))$ be the entropy of the tilt. Theorem 1 requires that $\Delta n/H$ stays bounded up to logarithms, Theorem 2 that it stays bounded below for $A$ fixed and $\alpha\to0$.
  - $A=4$, $\alpha=0.1,0.2,0.3,0.4$: $\Delta n/H=0.0057,0.0061,0.0063,0.0063$ for $n=120$ and $0.0058,0.0066,0.0066,0.0065$ for $n=240$ (errors $\le0.0003$). So $\Delta$ and $H/n$ are both proportional to $\alpha$.
  - $n=60$, $\alpha=0.6$, $A=8,4,2,1.5,1,0.7,0.5$: $\Delta n/H=0.0017,\ 0.0061,\ 0.019,\ 0.028,\ 0.041,\ 0.051(4),\ 0.065(10)$; for $\alpha=1$: $0.0012,\ 0.0044,\ 0.014,\ 0.020,\ 0.029,\ 0.035(4),\ 0.037(10)$. A first-order effect (no cancellation of the second chaos) would make $\Delta n/H$ grow like $A^{-2}$ as $A\to0$, i.e. by a factor $4$ from $A=1$ to $A=0.5$; the observed factors are $1.6\pm0.3$ and $1.3\pm0.4$. This is the regime where a violation of the exponent $1$ would show up, and there is none.

## 8. Sources and literature (searched after the proofs were saved at 02:48 PT)

**Imported facts.** Faber–Krahn and isoperimetric inequalities, Girsanov and Itô formulas, the Gibbs variational principle, Jensen's formula, Mehler–Heine asymptotics, and [R1]. The Föllmer drift and 2.2 are in J. Lehec, *Representation formula for the entropy and functional inequalities*, Ann. Inst. H. Poincaré Probab. Stat. 49 (2013) (arXiv:1006.3028): Theorem 2 (existence of the drift, $H=\frac12\mathbb E\|U\|^2$), Proposition 1 ($H\le\frac12\mathbb E\|U\|^2$ for every drift), Theorem 16 ($\sum c_iP_i=\mathrm{id}$ implies $H(\mu|\gamma)\ge\sum c_iH(\mu_i|\gamma_i)$), read. The last inequality is due to E. Carlen and D. Cordero-Erausquin (arXiv:0710.0870).

**What was known.** F. Nazarov, M. Sodin, Amer. J. Math. 131 (2009), 1337–1357 (arXiv:0706.2409), Theorem 1.1 and Remark 1.2 (read): concentration with $c(\varepsilon)\gtrsim\varepsilon^{15}$, "it would be nice to reduce the power 15 of $\varepsilon$ to something more reasonable", and $\mathbb P\{N(f)<\kappa n^2\}\ge e^{-C(\kappa)n}$. For arithmetic random waves on $\mathbb T^d$, Y. Rozenshein (arXiv:1604.00638, Theorem 1.3) has $c(\varepsilon)\gtrsim\varepsilon^{(d+2)^2-1}$, again $15$ for $d=2$; L. Priya (arXiv:2012.10302) has $\varepsilon^{16}$ in balls. In four searches I found no better power of $\varepsilon$ and no lower bound of the type of Theorem 2; this is not a proof of novelty. No search result came from a copy of this repository.
