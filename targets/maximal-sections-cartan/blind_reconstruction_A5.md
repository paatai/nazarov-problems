Curated by Paata Ivanisvili

# Blind reconstruction of part A5 ($\mathbb R^{26}$, $F_4$-invariant bodies): own proofs

22 December 2026. Start 13:36 PT, main claim proved 13:58 PT, first version 14:03 PT, final version 14:16 PT. **Level 1: the hints file was not opened.** Statements: `blind_statements_A5.md` (md5 c09f909f49203615bc16358058bab668). Read besides: `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` (cited as [A], [A2], [A3]). Code: `code_blind_A5/` (`verify.py 8`, `verify.py 4`: all exact steps, a few seconds; outputs `verify_8.out`, `verify_4.out`).
*Disclosures.* Before I had read the rule against it, I listed the file names of the target folder once (names only, nothing was opened). The statements file refers in Statement 2 to `blind_statements_A4.md`, which my task forbids; I asked for permission and had no answer when this file was finished, so I did not open it. Two web searches were made after the proofs were written (14:11 PT); they showed no text from this repository.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| 1 ($\mathbb R^{26}$: $P_K$, $M_K$ constant $\Rightarrow$ ball) | **VALID**, own proof (computer-assisted: exact rational arithmetic); proved in a stronger form: constancy near one orbit is enough | Theorem 1, Sections 1–6 |
| 2 (section formula for $\mathbb O$) | **own version proved** for all four $\mathbb F$; the wording of A4, Statement 2 could not be compared, because `blind_statements_A4.md` is on my forbidden list | Proposition 2 |
| 3 (formulas for $A_K(q)$ and $P_K-A_K$ at $q$) | **VALID**, with $U=\frac5{2048}C_W$ ($C_W$: constant of Weyl's integration formula) | Section 3 |
| 4 (groups with an orbit of codimension $\le1$) | **VALID**; the case $d=14$ is proved here too, so part A4 is not used | Section 7 |

> **Theorem 1.** Let $m\in\{4,8\}$, $d=3m+2$, and let $K\subset\mathbb R^d$ be a convex body that is invariant under $G=Sp(3)$, respectively $F_4$. Suppose that $P_K$ and $M_K$ are constant in a neighbourhood of the orbit $\{u\in S^{d-1}:F(u)=0\}$. Then $K$ is a ball.

It follows from an inequality without any assumption on $P_K,M_K$:

> **Theorem 1′.** For *every* invariant convex body $K$ let $N(u)=\max_{|t|\le t_0}\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))-A_K(u)$ ($t_0>0$ small). Near $\{F=0\}$ this is an even function of $s=F(u)$ with an expansion $N=\sum_{j=1}^{m/2}[N]_{2j}s^{2j}+o(s^m)$, and
> $$-\ell_m(N)\le\tfrac9{10}\,(P_K-A_K)(q),\qquad-\ell_8(N)=8[N]_2-16[N]_4+\tfrac{64}5[N]_6-\tfrac{128}{35}[N]_8,\quad-\ell_4(N)=4[N]_2-\tfrac83[N]_4 .$$

**The idea.** $c_2-c_1=(P_K-A_K)(q)$, and the exact relation $\ell_m(P_K-A_K)=0$ says $c_2-c_1=-\ell_m(N)$. The Taylor coefficients of $N$ are rational functions of integrals over the boundary arc in the Weyl chamber. If the first two coefficients $x,y$ of the position of the maximal section are *frozen*, then $-\ell_m(N)$ is one integral $\int z^m(\mathcal B\,\delta-\Gamma)$ over the arc, where $\delta$ is the derivative of $\frac12|x|^2$ along the arc (up to a factor), $\Gamma\ge0$, and $(P_K-A_K)(q)$ is an integral of $\delta^2$. So one pointwise inequality $\mathcal B^2\le C\,\Gamma$ between explicit polynomials is enough. It holds for $|x|\le0.205$, $|y|\le1.2$ (unit: the smallest $\xi$ on the arc), and a reflection argument shows that $x,y$ always lie in this range.

## 1. Notation, known facts, the section formula

$m=2k$; $\mathbb F=\mathbb R,\mathbb C,\mathbb H,\mathbb O$ for $m=1,2,4,8$ ($k=\frac m2$). $D$, $q,q',u_\varepsilon=\cos\varepsilon\,q+\sin\varepsilon\,q'$, $D^+=\{\xi>\sqrt3|\eta|\}$, $\pi=\xi(\xi^2-3\eta^2)$ as in [A3, Section 2]. $X=\xi$, $Y=\sqrt3\,\eta$, $z=X^2-Y^2$, $\tau=Y/X\in[-1,1]$. $F(u_\varepsilon)=\pm\sin3\varepsilon$; $s=\sin3\varepsilon$. $\ell_m(s^{2j})=(-\frac m2)_j/(\frac12)_j$.

Facts used, for all four $m$: (C1)–(C3) of [A]; Weyl's formula $\int_{\mathbb R^d}g\,dx=C_W\int_{D^+}g\,\pi^m\,d\xi d\eta$ and $\int_{\partial K}g\,d\mathcal H^{d-1}=C_W\int_{\partial K\cap D^+}g\,\pi^mds$ for invariant $g\ge0$ (from (C2): the density $r^{d-1}\cos^m3y\,dr\,dy=\pi^m\,r\,dr\,dy$); and Lemma 15 of [A3]: $K\cap\overline{D^+}=\{\eta_-\le\eta\le\eta_+,\sqrt3|\eta|\le\xi\le\xi(\eta)\}$ with $\xi(\cdot)$ concave, $|\xi'|\le1/\sqrt3$, $z=0$ exactly at the ends, normals in $\overline{D^+}$, $N_\eta/N_\xi=-\xi'$, $d\eta=N_\xi ds$. Its proof uses only that $\max_g\langle g\cdot x,N\rangle$ is attained for $g\cdot x$ in the chamber of $N$; this is true for each $G$ (a critical point $g\cdot x$ is orthogonal to the tangent space of $GN$ at $N$, so for regular $N\in D$ it lies in $D$, and among the points $wx$, $w\in W$, the one in the chamber of $N$ gives the maximum; for singular $N$ by continuity).

> **Proposition 2 (section formula).** Let $x=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)$, $\lambda_1>\lambda_2>\lambda_3$, $u=\operatorname{diag}(u_1,u_2,u_3)$, and let $\chi$ be continuous. For $\mathbb F=\mathbb R,\mathbb C,\mathbb H,\mathbb O$
> $$\int_G\chi(\langle x,g\cdot u\rangle)\,dg=\frac{\Gamma(\frac{3m}2)}{\Gamma(\frac m2)^3}\prod_{i<j}(\lambda_i-\lambda_j)^{1-m}\int_{\lambda_2}^{\lambda_1}\!\!\int_{\lambda_3}^{\lambda_2}(\mu_1-\mu_2)\prod_{i,j}|\lambda_i-\mu_j|^{\frac m2-1}\,\Big[c_m\int_{-1}^1\chi(L)(1-\omega^2)^{\frac m2-1}d\omega\Big]d\mu_2d\mu_1,\tag{1.1}$$
> $L=\frac{u_1+u_2}2(\mu_1+\mu_2)+\frac{u_1-u_2}2(\mu_1-\mu_2)\,\omega+u_3(\operatorname{tr}x-\mu_1-\mu_2)$, $c_m^{-1}=\int_{-1}^1(1-\omega^2)^{\frac m2-1}d\omega$. For $\operatorname{tr}x=\operatorname{tr}u=0$, $u_1>u_2$, the law (1.1) has the density
> $$p_t(x,u)=\frac{2c_m}{u_1-u_2}\,\frac{\Gamma(\frac{3m}2)}{\Gamma(\frac m2)^3}\prod_{i<j}(\lambda_i-\lambda_j)^{1-m}\int_{\lambda_2}^{\lambda_1}\!\!\int_{\lambda_3}^{\lambda_2}\prod_{i,j}|\lambda_i-\mu_j|^{\frac m2-1}\Big(1-\frac{(2t+3u_3(\mu_1+\mu_2))^2}{(u_1-u_2)^2(\mu_1-\mu_2)^2}\Big)_+^{\frac m2-1}d\mu_2d\mu_1\tag{1.1′}$$
> ($m=1$: with the indicator function of the domain). For $u=q$, $t=0$ the double integral is a product: $p_0(x,q)=\sqrt2\,c_m\frac{\Gamma(3m/2)}{\Gamma(m/2)^3}\prod(\lambda_i-\lambda_j)^{1-m}\int_{\lambda_2}^{\lambda_1}\prod_i|\lambda_i-\mu|^{\frac m2-1}d\mu\int_{\lambda_3}^{\lambda_2}\prod_i|\lambda_i-\mu|^{\frac m2-1}d\mu$. For an invariant convex body $K$: $\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))=C_W\int_{K\cap D^+}\pi^m\,p_t(x,u)\,d\xi d\eta$, $|u|=1$, with this $p_t$.

*Proof.* Let $h=g\cdot x$, $g$ Haar distributed; the left side is the mean of $\chi(\langle h,u\rangle)=\chi(\sum u_ih_{ii})$. The proof uses only: $G$ acts by automorphisms of the Jordan algebra and transitively on the set $\mathcal P$ of primitive idempotents; the stabilizer $G_3$ of $e_3=\operatorname{diag}(0,0,1)$ acts orthogonally on the entries $(h_{13},h_{23})\in\mathbb F^2=\mathbb R^{2m}$, transitively on spheres, and on $(\frac{h_{11}-h_{22}}2,h_{12})\in\mathbb R\oplus\mathbb F=\mathbb R^{m+1}$, transitively on spheres (for $\mathbb O$: $G_3=Spin(9)$ with its representations of dimension $16$ and $9$).

*(a) The diagonal of a random idempotent.* Let $p$ be uniformly distributed on $\mathcal P$ and $w=(p_{11},p_{22},p_{33})$. Then $w$ has the density $\frac{\Gamma(3m/2)}{\Gamma(m/2)^3}(w_1w_2w_3)^{\frac m2-1}$ on the simplex $w_i\ge0,\sum w_i=1$. Indeed, up to a null set every $p\in\mathcal P$ is $p=\frac1n\,(v_i\bar v_j)$, $v=(a,b,1)$, $a,b\in\mathbb F$, $n=1+|a|^2+|b|^2$ (from $p^\#=0$; for $\mathbb O$ no associativity problem occurs, since two elements generate an associative algebra). The invariant measure is the Riemannian volume of the metric $\operatorname{tr}(dp\circ dp)$. In the chart $(a,b)$ the group $G_3$ acts linearly and transitively on spheres, so the density has to be computed only at $a=R>0$, $b=0$. For the variation $a=R+\alpha$: $dp_{11}=-dp_{33}=\frac{2R\,\mathrm{Re}\,\alpha}{n^2}$, $dp_{13}=\frac\alpha n-\frac{2R^2\mathrm{Re}\,\alpha}{n^2}$, so $|dp|^2=\frac{2|\alpha|^2}{n^2}$. For $b=\beta$: $dp_{12}=\frac{R\bar\beta}n$, $dp_{23}=\frac\beta n$, so $|dp|^2=\frac{2|\beta|^2}n$; the two variations are orthogonal. Hence the density is const$\,\cdot n^{-m-\frac m2}$. With $w_1=\frac{|a|^2}n$, $w_2=\frac{|b|^2}n$, $w_3=\frac1n$ and $d|a|^2d|b|^2=w_3^{-3}dw_1dw_2$ the claim follows.

*(b) The block.* Let $h=\sum\lambda_iP_i$, $P_i=g\cdot e_i$, $w_i=\langle P_i,e_3\rangle=\langle e_i,g^{-1}\cdot e_3\rangle$; so $w$ has the law (a). Let $\mu_1\ge\mu_2$ be defined by $\mu_1+\mu_2=h_{11}+h_{22}$, $\mu_1\mu_2=h_{11}h_{22}-|h_{12}|^2$. Then $h_{33}=\sum\lambda_iw_i$, and $h_{11}h_{22}-|h_{12}|^2=(h^\#)_{33}$ with the equivariant map $h^\#=h^2-(\operatorname{tr}h)h+\frac12((\operatorname{tr}h)^2-\operatorname{tr}h^2)1=\sum_i\lambda_j\lambda_lP_i$ ($\{i,j,l\}=\{1,2,3\}$). So $(\mu-\mu_1)(\mu-\mu_2)=\sum_iw_i\prod_{j\ne i}(\mu-\lambda_j)$, that is, $w_i=\prod_j(\lambda_i-\mu_j)/\prod_{j\ne i}(\lambda_i-\lambda_j)$. This is a bijection between the simplex and $\{\lambda_1\ge\mu_1\ge\lambda_2\ge\mu_2\ge\lambda_3\}$ with $dw_1dw_2=\frac{\mu_1-\mu_2}{\prod_{i<j}(\lambda_i-\lambda_j)}d\mu_1d\mu_2$, and $w_1w_2w_3=\prod|\lambda_i-\mu_j|/\prod_{i<j}(\lambda_i-\lambda_j)^2$. This gives the density of $(\mu_1,\mu_2)$ in (1.1).

*(c)* The law of $h$ is $G_3$-invariant, and $G_3$ preserves $\mu_1,\mu_2$. The vector $(\frac{h_{11}-h_{22}}2,h_{12})$ has the length $\frac{\mu_1-\mu_2}2$. So, given $\mu_1,\mu_2$, it is uniformly distributed on a sphere in $\mathbb R^{m+1}$, and $\omega=\frac{h_{11}-h_{22}}{\mu_1-\mu_2}$ has the density $c_m(1-\omega^2)^{\frac m2-1}$. Insert $h_{11},h_{22},h_{33}$ in $\langle h,u\rangle$; (1.1′) is the density of $L$ with $\omega$ as the variable, $L=-\frac32u_3(\mu_1+\mu_2)+\frac{u_1-u_2}2(\mu_1-\mu_2)\omega$. The last statement is Fubini's theorem and Weyl's formula. ∎
(For $\mathbb R,\mathbb C,\mathbb H$ this is the classical law of the eigenvalues of a corner; for all $m$ it is the case $N=3$ of the combinatorial formula for multivariate Bessel functions, see Section 9.)

**Coordinates.** For $x=\xi q+\eta q'\in D^+$ put $A=X-Y=\sqrt2(\lambda_1-\lambda_2)$, $B=X+Y=\sqrt2(\lambda_2-\lambda_3)$, $r_1=\sqrt2(\mu_1-\lambda_2)\in[0,A]$, $r_2=\sqrt2(\lambda_2-\mu_2)\in[0,B]$, $\rho=r_1+r_2$, $S=2\sqrt2\lambda_2=\frac43Y$, $Q_1=[(A-r_1)r_1(B+r_1)]^{k-1}$, $Q_2=[(A+r_2)r_2(B-r_2)]^{k-1}$, $\mathcal D=\frac{(3k-1)!}{(k-1)!^3}(AB(A+B))^{1-2k}$. The probability density of $(r_1,r_2)$ is $\mathcal D\,Q_1Q_2\,\rho$; mean values with respect to it are denoted by $\mathbb E$. We use the image $\frac{\cos\varepsilon}{\sqrt2}(1,-1,0)+\frac{\sin\varepsilon}{\sqrt6}(-1,-1,2)$ of $u_\varepsilon$ under $W$. With $E=\sqrt3\tan\varepsilon$, $V=E(S+r_1-r_2)$, formula (1.1) says that
$$\langle h,u_\varepsilon\rangle=\tfrac{\cos\varepsilon}2\,(\rho\,\omega-V).\tag{1.2}$$
Let $a(\varepsilon,t)=\mathrm{vol}_{d-1}(K\cap(u_\varepsilon^\perp+tu_\varepsilon))$, $T=\frac{2t}{\cos\varepsilon}$. By (1.2) $p_t(x,u_\varepsilon)=\frac{2c_m}{\cos\varepsilon}\Omega(E,T;x)$ and
$$\cos\varepsilon\;a(\varepsilon,t)=2c_mC_W\int_{K\cap D^+}\pi^m\,\Omega\,d\xi d\eta,\qquad\Omega=\mathcal D\int_0^A\!\!\int_0^BQ_1Q_2\Big(1-\frac{(T+V)^2}{\rho^2}\Big)_+^{k-1}dr_2dr_1 .\tag{1.3}$$

## 2. The expansion at $q$ up to the order $m$

**Lemma 3.** Let $\epsilon=|E|+|T|$. For $x\in D^+$
$$X^{m-1}\Omega=\sum_{i+j\le m-2,\ i+j\text{ even}}R_{ij}(X,Y)\,T^iE^j+\frac{c^*}z\,(T+ES)^m+X^{m-1}\,\mathrm{rem},\tag{2.1}$$
$R_{ij}$ homogeneous polynomials of degree $m-2-i$ in $X,Y$ with the parity of $j$ in $Y$, $c^*=\frac{165}{128}$ for $m=8$ and $\frac58$ for $m=4$. For fixed $x$, $\mathrm{rem}=o(\epsilon^m)$; for $|x|\le C_0$, $\pi^m|\mathrm{rem}|\le C\epsilon^m$ with $C=C(C_0)$.

*Proof.* Write $\Omega=\Omega_1-\Omega_2$, where $\Omega_1$ is the integral (1.3) without the sign $(\cdot)_+$ and $\Omega_2$ is the same integral over $\{|T+V|>\rho\}$. All integrals converge absolutely, as $Q_1Q_2\le C(r_1r_2)^{k-1}$. $\Omega_1$ is a polynomial of degree $m-2$ in $(E,T)$. Its coefficients are integrals of $Q_1Q_2(S+r_1-r_2)^j\rho^{-2h}$, $i+j=2h$. They are rational functions: in the expansion of $Q_2(r_2)(S+r_1-r_2)^j$ in powers of $\rho$ at $r_2=-r_1$ the coefficient of $\rho^l$ has zeros of order $\ge k-1-l$ at $r_1=0,A,-B$, because $Q_2(-r_1)=\pm Q_1(r_1)$; so all poles are cancelled by $Q_1$. A logarithm occurs only for $l=2h-1$, and it disappears after a partial integration, if the antiderivative of its coefficient vanishes at $0,A,-B$. Then $\mathcal D^{-1}\Omega_1$ has polynomial coefficients in $A,B$ of degree $6k-4-i$. The vanishing of the three values and the formulas for $R_{ij}$ are polynomial identities of degree at most $6k-4-i$ or $2(2k-1)+2k-2-i$ in one variable $\tau$ (homogeneity); `verify.py`, Step 1, proves them by exact evaluation at more points. Step 9 confirms all coefficients independently: $p_t(x,u_\varepsilon)$ satisfies $\Delta_xp=\partial_t^2p$ and $\Delta_up=|x|^2\partial_t^2p$, and the resulting identities ($32$ for $m=8$, $8$ for $m=4$) between the coefficients are all true; they determine all $R_{ij}$ and $c^*$ from $R_{00}$ and $R_{11}$.
$\Omega_2$: on $\{\rho<|T+V|\}$ we have $|T+V|\le C\epsilon$, $\rho\le C\epsilon$. As $Q_1Q_2\le(4X^2AB\,r_1r_2)^{k-1}$, $|\Omega_2|\le\mathcal D(4X^2z)^{k-1}(C\epsilon)^{2k-2}\int_{\rho\le C\epsilon}(r_1r_2)^{k-1}\rho^{2-2k}dr\le\frac{C'\epsilon^{2k}}{z^kX}$, and $\pi^m=X^{2k}z^{2k}$. For fixed $x$ let $V_0=T+ES$ and $r=|V_0|r'$. Since $T+V=V_0+E(r_1-r_2)$ and $Q_1Q_2=(AB)^{2k-2}(r_1r_2)^{k-1}(1+O(\rho))$, we get $\Omega_2=\mathcal D(AB)^{2k-2}V_0^{2k}\big[\int_{\rho'<1}(r_1'r_2')^{k-1}(1-\rho'^{-2})^{k-1}dr'+O(\epsilon)\big]$, and the integral is $\frac{(k-1)!^2}{(2k-1)!}\cdot\frac{(-1)^{k-1}}{2k}$. ∎

For fixed $\eta$ we have $2\xi d\xi=dz$ and $\pi^m\Omega=\xi z^m\cdot X^{m-1}\Omega$. So, by dominated convergence, with $\alpha_{ij}=\int z^mA_{ij}(z,Y)\,dY$ (integral over the arc, $z=z(Y)$),
$$\cos\varepsilon\;a(\varepsilon,t)=\frac{2c_mC_W}{\sqrt3}\Big[\sum_{i+j\le m}\alpha_{ij}T^iE^j+o(\epsilon^m)\Big],\quad z^mA_{ij}=\int_0^z\tfrac12\zeta^mR_{ij}\big(\sqrt{\zeta+Y^2},Y\big)d\zeta,\quad A_{ij}=\tfrac{c^*}{2m}\tbinom mi\big(\tfrac43Y\big)^j\ (i+j=m).\tag{2.2}$$
The $A_{ij}$ are polynomials in $z,Y$ (homogeneous of degree $m-i$ in lengths). For $i\ge1$ all coefficients of $A_{ij}$ have the sign $(-1)^{(i+j)/2}$ (Step 4). In particular $\alpha_{20}<0$. For $m=8$: $A_{20}=-\frac z{17920}(2105z^2+3762zY^2+1760Y^4)$, $A_{11}=-\frac{zY}{40320}(2895z^2+4356zY^2+1760Y^4)$. For $m=4$: $A_{20}=-\frac z8$, $A_{11}=-\frac{zY}6$.

## 3. $P_K-A_K$ at $q$; Statement 3

Let $f^{(\varepsilon)}(x)=\int_G|\langle x,g\cdot u_\varepsilon\rangle|dg$, $f_*=f^{(0)}$. By (1.2) $f_*(x)=\frac12\mathbb E[\rho|\omega|]=\frac{c_m}{2k}X\phi(\tau)$ with $X\phi(\tau)=\mathbb E\rho$; $\phi$ is an even polynomial of degree $m$ (Step 2) and
$$\phi''=\tfrac1{11088}(4209-1779\tau^2+435\tau^4-49\tau^6)\ (m=8),\qquad\phi''=\tfrac1{30}(11-3\tau^2)\ (m=4).\tag{3.1}$$
$\phi''$ decreases in $\tau^2$ on $[0,1]$. Put $e(\sigma,\tau)=\int_0^1(1-h)\phi''(\tau+h(\sigma-\tau))dh$, so $\phi(\sigma)-\phi(\tau)-\phi'(\tau)(\sigma-\tau)=e(\sigma,\tau)(\sigma-\tau)^2$ and $e\ge e_0:=\frac12\phi''(1)$ on $[-1,1]^2$; $e_0=\frac8{63}$ for $m=8$, $e_0=\frac2{15}$ for $m=4$.

**Lemma 4.** With $\delta=3X\frac{dX}{dY}+Y$ and $\sigma=-3\frac{dX}{dY}\in[-1,1]$, for every invariant convex body
$$(P_K-A_K)(q)=\frac{2c_mC_W}{\sqrt3}\cdot\frac1{4m}\int X^{m-2}z^m\,e(\sigma,\tau)\,\delta^2\,dY .\tag{3.2}$$
*Proof.* As in [A3, Proposition 16] (Cauchy's formula, divergence theorem, averaging over $G$) $(P_K-A_K)(q)=\frac12\int_{\partial K}[f_*(N)-\langle N,\nabla f_*(x)\rangle]d\mathcal H^{d-1}$. For $f=\xi\varphi(\eta/\xi)$ the bracket is $N_\xi[\varphi(\sigma')-\varphi(\tau')-\varphi'(\tau')(\sigma'-\tau')]$, $\sigma'=N_\eta/N_\xi$, $\tau'=\eta/\xi$. Here $\sqrt3\sigma'=\sigma$, $\sqrt3\tau'=\tau$, $\sigma-\tau=-\delta/X$, $N_\xi ds=d\eta=dY/\sqrt3$. ∎

**Statement 3.** Let $m=8$, $c_8=\frac{35}{32}$, $U=\frac5{2048}C_W$. By (2.2) $A_K(q)=\frac{35}{16}C_W\int z^8A_{00}d\eta$ with $A_{00}=\frac z{14336}(539z^3+5024z^2\eta^2+15840z\eta^4+16896\eta^6)$ (Step 7); this is the first formula. In (3.2) $\delta=\sqrt3(\frac{z'}2+4\eta)$ ($'=d/d\eta$), so $(P_K-A_K)(q)=84\,U\int\xi^6z^8\,e\,(\frac{z'}2+4\eta)^2d\eta$. Since $\frac z{z+\eta^2}=\frac{1-\tau^2}{1-\frac23\tau^2}$, the second formula follows from
$$6\,e(\sigma,\tau)\,\big(1-\tfrac23\tau^2\big)\ge1-\tau^2\qquad(|\sigma|,|\tau|\le1).$$
Let $\tau\ge0$. Then $|\tau+h(\sigma-\tau)|\le\tau+h(1-\tau)$ for $|\sigma|\le1$, so $e(\sigma,\tau)\ge e(1,\tau)$, and $6e(1,\tau)(1-\frac23\tau^2)-(1-\tau^2)$ is a polynomial without zeros in $[0,1]$, positive at $0$ (Step 7, Sturm). ∎

## 4. The relation $\ell_m(P_K-A_K)=0$

For an even function with $f=\sum_{j\le k}f_js^{2j}+o(s^m)$ let $\ell_m(f)=\sum f_j\ell_m(s^{2j})$.
**Lemma 5.** For every invariant convex body $K$ the functions $P_K(u_\varepsilon)$, $A_K(u_\varepsilon)$ have such expansions, and $\ell_m(P_K-A_K)=0$. ([A, Theorem 2] for smooth $K$, [A2, Lemma 8] for constant $P_K,M_K$; here a direct proof.)

*Proof.* $A_K(u_\varepsilon)$: (2.2) with $T=0$. For $P_K$: by (1.2) $f^{(\varepsilon)}(x)=\frac{\cos\varepsilon}2\mathbb E[\rho\,g(V/\rho)]$, where $g(b)=\int|\omega-b|c_m(1-\omega^2)^{k-1}d\omega$ is an even polynomial of degree $2k$ for $|b|\le1$ and $g(b)=|b|$ for $|b|\ge1$. If we replace $g$ by the polynomial everywhere, the error is at most $C\mathcal D\int_{\rho<|V|}Q_1Q_2\rho^{2-2k}|V|^{2k}dr$, $|V|\le C|E|$ for $|x|=1$. Let $A\le B$ (so $B\ge X\ge c$). Then $Q_1Q_2\rho^{2-2k}\le C\big[\frac{r_1r_2}{\rho^2}A(A+r_2)\big]^{k-1}\le C'A^{2k-2}$ and $\mathcal D\le CA^{1-2k}$, and the domain has measure $\le CA|E|$; so the error is $\le C|E|^{2k+1}$ uniformly in $\overline{D^+}\cap S^{d-1}$. Hence $P_K(u_\varepsilon)=\frac12\int_{\partial K}f^{(\varepsilon)}(N)$ has the expansion obtained by integrating the coefficients.
The coefficients of $f^{(\varepsilon)}$ and of $p_0(x,u_\varepsilon)=\frac{2c_m}{\cos\varepsilon}\Omega(E,0;x)$ are explicit, and Step 8 shows: $\ell_m(f^{(\cdot)}(x))=\kappa\,\xi$ on $\overline{D^+}$ and $\ell_m(p_0(x,u_\cdot))=\frac\kappa2\Delta\xi=\frac{\kappa m}2\,\frac{3X^2-Y^2}{Xz}$ on $D^+$, with the same constant $\kappa$ ($\frac{28160}{177147}$ for $m=8$, $\frac{160}{729}$ for $m=4$). So $\ell_m(P_K)=\frac\kappa2\int_{\partial K}f_1(N)\,d\mathcal H^{d-1}$ and $\ell_m(A_K)=\frac\kappa2\int_K\Delta f_1\,dx$, where $f_1$ is the invariant function with $f_1=\xi$ on $\overline{D^+}$. These numbers are equal by the divergence theorem, since $\nabla f_1(x)=q$ and $\langle N,q\rangle=f_1(N)$ for $x\in\partial K\cap D^+$ ([A, (6.1), (6.2)]; the singular set of $f_1$ has codimension $m+1$). ∎

## 5. The shape of the arc

By the reflection $\eta\mapsto-\eta$ (that is, $x\mapsto-x$) and a dilatation we may assume $|Y_-|=1\le Y_+$ for the ends $Y_\pm=\sqrt3\eta_\pm$. $X(Y)$ is concave with $|\frac{dX}{dY}|\le\frac13$ and $X(-1)=1$, $X(Y_+)=Y_+$. So $1\le X\le\frac{4+Y}3$, $Y_+\le2$, and
$$z\le\tfrac89(2-Y)(1+Y)\le2,\qquad-\tfrac{8+20Y}9\le\frac{dz}{dY}\le\tfrac{8-16Y}9,\qquad\tau=\tfrac YX\text{ increases with }Y .\tag{5.1}$$
Let $w=z^m|A_{20}|$. For $m=8$ this is $\frac1{17920}z^9X^4r(\tau^2)$, $r(u)=2105-448u+103u^2$, decreasing on $[0,1]$; for $m=4$ it is $\frac18z^5$.

**Lemma 6.** $\int_{Y>0}w\,Y\,dY\le\frac23\int w\,dY$ and $\int_{Y<0}w\,|Y|\,dY\le\frac23\int w\,dY$.

*Proof ($m=8$).* *First inequality:* we show $\int w\,(Y^+-\frac23)dY\le0$. For $0<v\le Y_+-\frac23$ ($\le\frac43$) compare $Y_1=\frac23+v$ with $Y_2=\frac23-v\in[-\frac23,\frac23]$. By (5.1) $z(Y_1)\le z(Y_2)-\frac{16}{27}v$; $X(Y_1)\le X(Y_2)+\frac23v\le(1+\frac23v)X(Y_2)$. Moreover $|\tau(Y_2)|\le\tau(Y_1)$: this is clear for $Y_2\ge0$; for $Y_2<0$ it means $(v-\frac23)X(Y_1)\le(v+\frac23)X(Y_2)$, which follows from $(v-\frac23)\frac{2v}3\le\frac{16}{27}<\frac43\le\frac43X(Y_2)$. So $r$ is smaller at $Y_1$, and with $z_1=z(Y_1)$
$$\frac{w(Y_1)}{w(Y_2)}\le\Big(1+\frac{16v}{27z_1}\Big)^{-9}\Big(1+\frac{2v}3\Big)^4 .$$
As $z_1\le2$ and $(1+\frac{8v}{27})^{9/4}\ge1+\frac{2v}3$, this is $\le1$. If $v>\frac23$, then $Y_1>\frac43$, $z_1\le\frac{112}{81}$, and the ratio is at most $(1+\frac{3v}7)^{-9}(1+\frac{2v}3)^4$, which decreases in $v$ and is $<0.46$ at $v=\frac23$; so $v\,w(Y_1)\le\frac43\cdot0.46\,w(Y_2)<\frac23w(Y_2)$. The pair contributes $v(w(Y_1)-w(Y_2))\le0$ if $v\le\frac23$ and $v\,w(Y_1)-\frac23w(Y_2)\le0$ if $v>\frac23$. At the other points $Y^+-\frac23\le0$.
*Second inequality:* for $0<v\le\frac13$ compare $Y_1=-\frac23-v$, $Y_2=-\frac23+v$. By (5.1) $z(Y_1)\le z(Y_2)-\frac{32}{27}v$, $X(Y_1)\le(1+\frac23v)X(Y_2)$, $|\tau(Y_1)|\ge|\tau(Y_2)|$, so again $w(Y_1)\le w(Y_2)$, and $\int_{Y<0}w(|Y|-\frac23)\le0$.
*$m=4$:* the same comparison with $w=\frac18z^5$; $w(Y_1)\le w(Y_2)$ is clear, and for $v>\frac23$: $v\,w(Y_1)\le\frac43(\frac79)^5w(Y_2)<\frac23w(Y_2)$. ∎

## 6. The main inequality

**6.1 The expansion of $N$.** Let $c_0=-\alpha_{20}>0$, $x=\frac{\alpha_{11}}{2c_0}$, $p_4(\tau)=\sum_{i=1}^4\alpha_{i,4-i}\tau^i$, $p_6(\tau)=\sum_{i=1}^6\alpha_{i,6-i}\tau^i$, $p_8(\tau)=\sum_{i=1}^8\alpha_{i,8-i}\tau^i$, and $y=\frac{p_4'(x)}{2c_0}$. By (2.2), up to the factor $2c_mC_W/\sqrt3$,
$$\cos\varepsilon\,[a(\varepsilon,t)-a(\varepsilon,0)]=E^2[c_0x^2-c_0(\tau-x)^2]+E^4p_4(\tau)+E^6p_6(\tau)+E^8p_8(\tau)+o(\epsilon^m),\quad T=E\tau$$
(for $m=4$ only the first two terms). For small $|E|,|T|$ and $|T|\ge C|E|$ this is negative; so the maximum over $|t|\le t_0$ is attained for $|\tau|\le C$, and $\cos\varepsilon\,N=\nu_1E^2+\nu_2E^4+\nu_3E^6+\nu_4E^8+o(E^m)$ with
$$\nu_1=\alpha_{11}x-c_0x^2,\quad\nu_2=p_4(x),\quad\nu_3=p_6(x)+p_4'(x)\,y-c_0y^2,\quad\nu_4=p_8(x)+p_6'(x)\,y+\tfrac12p_4''(x)\,y^2 .$$
Since $s^2=3E^2(1-\frac{E^2}9)^2(1+\frac{E^2}3)^{-3}$ and $\frac1{\cos\varepsilon}=(1+\frac{E^2}3)^{1/2}$, we get $-\ell_m(N)=\sum_j(-1)^{j+1}\lambda_j\nu_j$ with $\lambda=(\frac{788992}{688905},\frac{20992}{25515},\frac{512}{1701},\frac{128}{2835})$ for $m=8$, $\lambda=(\frac{224}{243},\frac8{27})$ for $m=4$ (Step 3).

**6.2 Odd coefficients.** For odd $i$ there is a polynomial $B_{ij}(z,Y)$, even in $Y$, with $\alpha_{ij}=\int z^mB_{ij}\,\delta\,dY$ for all arcs. Indeed $\frac{dz}{dY}=\frac23(\delta-4Y)$, so for a polynomial $b(z,Y)$ divisible by $z$: $0=\int\frac{d}{dY}b\,dY=\int[\frac23b_z\delta-\frac83Yb_z+b_Y]dY$, and $\frac83Yb_z-b_Y=z^mA_{ij}$ can be solved recursively, beginning with the highest power of $Y$ (Step 4). All coefficients of $B_{ij}$ have the sign $(-1)^{(i+j)/2}$. For $m=8$: $B_{11}=-\frac z{16128}(321z^2+462zY^2+176Y^4)$; for $m=4$: $B_{11}=-\frac z{24}$.

**6.3 A priori bounds.** *In units of $\min X$ (so in the normalization of Section 5): $|x|\le\frac{772}{3789}<0.205$, $|y|<1.2$ for $m=8$; $|x|\le\frac49<0.45$ for $m=4$.* By Lemma 6, for every function $h$ on the arc with $0\le h\le\bar h$: $|\int wYh\,dY|\le\bar h\max(\int_{Y>0}wY,\int_{Y<0}w|Y|)\le\frac23\bar h\int w=\frac23\bar hc_0$. Note $X\ge1$. Comparing coefficients of the polynomials in $(z,Y^2)$, $X^2=z+Y^2$, we get (Step 5) for $m=8$: $\frac{|A_{11}|}{|YA_{20}|}\le\frac{772}{1263}$, $\frac{|A_{13}|}{|YA_{20}|}\le1.487$, $\frac{|A_{22}|}{|A_{20}|}\le\frac{22}9$, $\frac{X^2|A_{31}|}{|YA_{20}|}\le3.345$, $\frac{X^2|A_{40}|}{|A_{20}|}\le1.427$. So $|x|=\frac{|\alpha_{11}|}{2c_0}\le\frac12\cdot\frac23\cdot\frac{772}{1263}$, and $|y|\le\frac1{2c_0}(|\alpha_{13}|+2|\alpha_{22}x|+3|\alpha_{31}|x^2+4|\alpha_{40}x^3|)\le1.157$. For $m=4$: $\frac{|A_{11}|}{|YA_{20}|}=\frac43$.

**6.4 One pointwise inequality.** Insert $\alpha_{ij}=\int z^mB_{ij}\delta$ ($i$ odd), $\alpha_{ij}=\int z^mA_{ij}$ ($i$ even) into $\sum(-1)^{j+1}\lambda_j\nu_j$, with the *numbers* $x,y$ fixed. The result is linear in the $\alpha_{ij}$:
$$-\ell_m(N)=\int z^m\big[\mathcal B\,\delta-\Gamma\big]dY,\qquad-\mathcal B=x\,b_0-y\,(b_1-xy\,b_2),\qquad\Gamma=x^2g_0-2xy\,g_1+y^2g_2,\tag{6.1}$$
where $b_i,g_i$ are polynomials in $(z,Y^2,x^2)$ with nonnegative coefficients, for $m=8$:
$b_0=\lambda_1|B_{11}|+\lambda_2(B_{13}+B_{31}x^2)+\lambda_3(|B_{15}|+|B_{33}|x^2+|B_{51}|x^4)+\lambda_4(B_{17}+B_{35}x^2+B_{53}x^4+B_{71}x^6)$,
$b_1=\lambda_3(B_{13}+3B_{31}x^2)+\lambda_4(|B_{15}|+3|B_{33}|x^2+5|B_{51}|x^4)$, $\ b_2=3\lambda_4B_{31}$,
$g_0=\lambda_1|A_{20}|+\lambda_2(A_{22}+A_{40}x^2)+\lambda_3(|A_{24}|+|A_{42}|x^2+|A_{60}|x^4)+\lambda_4(A_{26}+A_{44}x^2+A_{62}x^4+A_{80}x^6)$,
$g_1=\lambda_3(A_{22}+2A_{40}x^2)+\lambda_4(|A_{24}|+2|A_{42}|x^2+3|A_{60}|x^4)$, $\ g_2=\lambda_3|A_{20}|+\lambda_4(A_{22}+6A_{40}x^2)$;
for $m=4$: $b_0=\lambda_1|B_{11}|+\lambda_2(B_{13}+B_{31}x^2)$, $g_0=\lambda_1|A_{20}|+\lambda_2(A_{22}+A_{40}x^2)$, and no $y$.

**Lemma 7 (exact arithmetic, Step 6).** For $|\tau|<1$, $|x|\le0.205\,X$, $|y|\le1.2\,X$ ($m=4$: $|x|\le0.45\,X$, $y=0$), $(x,y)\ne0$: $\ \Gamma>0$ and $m\,\mathcal B^2\le\frac9{10}\,X^{m-2}e_0\,\Gamma$.

*Proof.* Both sides are homogeneous of the same degree in the lengths $X,Y,x,y$; let $X=1$, $z=1-\tau^2$. Put $p=xy$, $|p|\le0.246$, and consider $\frac9{10}e_0\Gamma-m\mathcal B^2$ as a quadratic form in $(x,y)$ whose coefficients depend on the parameters $(\tau^2,x^2,p)$: $M_{11}=\frac9{10}e_0g_0-mb_0^2$, $M_{22}=\frac9{10}e_0g_2-m(b_1-pb_2)^2$, $M_{12}=-\frac9{10}e_0g_1+mb_0(b_1-pb_2)$. $g_1,g_2,b_1,b_2$ are divisible by $z$, so $M_{22}=z\bar M_{22}$, $M_{12}=z\bar M_{12}$. The program proves $M_{11}>0$, $\bar M_{22}>0$, $M_{11}\bar M_{22}>z\bar M_{12}^2$ on $2400$ cells in $(\tau^2,x^2)$, for all $|p|\le0.246$. The polynomials $b_i,g_i$ have nonnegative coefficients in $(z,\tau^2,x^2)$, so their bounds on a cell are values at corners; all numbers are rational. (The margin is large: $M_{11}\bar M_{22}-z\bar M_{12}^2\ge0.3\,M_{11}\bar M_{22}$.) So the form is positive definite, and $\Gamma>0$. ∎

**6.5 Proof of Theorem 1′.** If $x=y=0$, then $-\ell_m(N)=0$. Otherwise, by 6.3 and $X\ge\min X$, Lemma 7 holds at every point of the arc with $z>0$, and (up to the common factor $2c_mC_W/\sqrt3$), by (6.1) and (3.2),
$$-\ell_m(N)\le\int z^m\frac{\mathcal B^2}{4\Gamma}\,\delta^2\,dY\le\frac9{10}\cdot\frac1{4m}\int z^mX^{m-2}e_0\,\delta^2\,dY\le\frac9{10}(P_K-A_K)(q).\qquad∎$$

**6.6 Proof of Theorem 1.** Let $P_K=c_2$, $M_K=c_1$ near $\{F=0\}$. Since $-q\in Gq$, $a(0,\cdot)$ is even; $a(0,\cdot)^{1/(d-1)}$ is concave (Brunn–Minkowski) and $\alpha_{20}<0$, so $t=0$ is the only maximum point. So $c_1=A_K(q)$, and for small $\varepsilon$ the maximum of $a(\varepsilon,\cdot)$ is attained in $|t|\le t_0$: $A_K(u_\varepsilon)=c_1-N(u_\varepsilon)$. Lemma 5 gives $0=\ell_m(c_2-c_1+N)=c_2-c_1+\ell_m(N)$, and $c_2-c_1=(P_K-A_K)(q)$. By Theorem 1′ $(P_K-A_K)(q)\le\frac9{10}(P_K-A_K)(q)$. As $P_K\ge A_K$, both sides are $0$. By (3.2), $e\ge e_0>0$, $\delta=0$ almost everywhere on the arc. $\delta$ is a multiple of the derivative of $\xi^2+\eta^2$. So $|x|$ is constant on $\partial K$, and $K$ is a ball. ∎

Statement 1 is the case $m=8$ of Theorem 1.

## 7. Statement 4

Let $K$ be as in the statement, with centroid $0$, and $\Gamma\subset O(d)$ its symmetry group. By the proof of Corollary 4 of [A] (Münzner, Cartan) $K$ is a ball, or, up to an isometry, $d\in\{5,8,14,26\}$ and $K$ is $G$-invariant. For $d=8$ use [A3, Theorem 11], for $d=14$ and $d=26$ Theorem 1, for $d=5$ and $K$ close to a ball in the Hausdorff metric [A2, Theorem 5]. ∎ (Part A4 is not used.)

## 8. Tests (no part of the proofs)

`test.py`, `test.out`.
1. *Octonions.* $4\cdot10^5$ random elements $h$ of the orbit $F_4\cdot\operatorname{diag}(1.1,0.2,-1.3)$ (products of random rotations in $SO(3)$ and random elements of $Spin(8)$; trace, second invariant and determinant are constant up to $10^{-14}$). For three directions $u$ and six functions $\chi$ the sample means agree with (1.1) within $2$ standard errors. (A first run with only $10$ random factors gave deviations up to $3$ standard errors. Runs with $8,10,\dots,18$ factors showed that this is the incomplete mixing of the random walk: from $12$ factors on the deviations are below $2$.) The diagonal of a random idempotent has the moments of the law in (a).
2. *Expansion (2.1)* against two-dimensional quadrature at $x$ with $X=1.1$, $Y=0.35$: for $E=T=0.1$ the error is $1.3\cdot10^{-7}$ without the term of order $m=8$ and $5\cdot10^{-10}$ with it.
3. *Theorem 1′.* $3000$ random arcs (among them polygons with few edges) and the triangle: the quotient $-\ell_m(N)/(P_K-A_K)(q)$ is at most $0.364$ for $m=8$ and $0.386$ for $m=4$; a local maximization gives $0.365$ and $0.388$ (proved bound: $0.9$). The largest values of $|x|,|y|$ in units of $\min X$ are $0.167$, $0.099$ (bounds $0.204$, $1.16$). The formulas for $\nu_j$ agree with a numerical maximization; the error decays like $E^{m}$.

## 9. Remarks and literature

1. Constancy of $P_K$ and $M_K$ is needed only near one orbit of directions (as in [A3] for $m=2$).
2. The constant $\frac9{10}$ is not optimal. Near the ball the quotient of the two sides of Theorem 1′ is $\frac{m+2}{3m+4}$ for the mode $F$ ($0.357$ for $m=8$), as in [A].
3. The method needs $m$ even: for $m=1$ the section function is not local. So $d=5$ stays open for bodies that are not close to a ball.
4. *Second-order information is not enough for $m=8$.* The identity for the second derivative at $q$, which is sufficient for $m=2$, has a kernel that changes its sign at $|\tau|\approx0.5$. The combination $\ell_8$ of the derivatives up to order $8$ has a positive kernel.
5. *Literature (after the proofs, two short searches).* The formula (1.1) is known: the law of $(\mu_1,\mu_2)$ is the top step of the $\beta$-corners process with $\beta=m$, and the mean of $e^{i\langle h,u\rangle}$ is the combinatorial formula for Bessel functions (V. Gorin, A. Marcus, *Crystallization of random matrix orbits*, IMRN 2020, (8), (9), (20); C. Cuenca, arXiv:1807.06134, Prop. 3.3); for the octonionic ensemble see P. Forrester, arXiv:1610.08081. The proof in Section 1 is self-contained. On Theorem 1 and Theorem 1′ nothing was found; Bonnesen's question (constant $P_K$ and $M_K$) is listed as open in the survey of Ryabogin, Yaskin and Zvavitch, Question 10. This is a short search, not a systematic one.

## 10. What a second reader should attack first

(i) Lemma 3: the term of order $m$ and the domination near the walls. (ii) Lemma 5: the uniform error for normals on the walls. (iii) Lemma 6, the pairs with $v>\frac23$. (iv) (6.1) for fixed $x,y$, and that $\Gamma$ contains the mixed term with the right sign. (v) `verify.py`, Steps 1, 5, 6.
