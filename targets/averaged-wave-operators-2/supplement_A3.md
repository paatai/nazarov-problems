Curated by Paata Ivanisvili

# Second supplement to `constructor_A.md` (N013): Theorem A with rank three

Role: constructor A. 22 December 2026, begun 06:30 PT. The main file is not changed. Sections 5.2–6 of the main file (the construction of rank at most five) are replaced here by a different and more elementary construction of rank at most three; only Lemma 5.1 (the splitting lemma) and Section 5.1 are used from there. Conventions: Section 3 of the main file.

> **Theorem A₃.** For a finite Borel measure $\mu\ne0$ on $\mathbb T$ the conditions (a), (c), (d) of Theorem A are equivalent to
> (b₃) $D_N(X)\to0$ in the weak operator topology for every bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le3$.

> **Corollary.** Let $\mu$ be singular without atoms. If $\mu$ satisfies (c), then $D_N(X)\to0$ weakly for every bounded $X$. If $\mu$ does not satisfy (c), then for every integer $r\ge3$ there is a bounded $X$ with $\operatorname{rank}(XU-UX)=r$ for which $D_N(X)$ does not tend weakly to $0$; for $r\le2$ there is none (Bessonov).

So the condition (c) decides item (a) of the sheet in its original form, with rank exactly three. In Corollary A′ and Corollary A″ (ii) "$\le5$" can be replaced by "$\le3$", with the same proofs.

**Status:** PROVED (constructor's claim, not audited).

**Idea.** Let $V=(I-2(\cdot,1)1)U$, a unitary perturbation of $U$ of rank one, and let $\nu$ be its spectral measure for the vector $1$ (the dual Clark measure). *If $T$ is bounded and $\operatorname{rank}(TV-VT)\le1$, then $\operatorname{rank}(TU-UT)\le3$.* On $L^2(\nu)$ we take a one-sided Cauchy operator $T$ with the kernel $\frac{i\beta(z)\alpha(w)}{1-e^{i(z-w)}}$, $\alpha,\beta\ge0$ with disjoint supports. Three things make this simple. (1) The places where $\mu$ is concentrated are negligible for $\nu$, because $\operatorname{Re}G_\mu\operatorname{Re}G_\nu\le1$ for the Herglotz functions. So operators that live near such places tend strongly to zero without any cancellation of $T1$, and they can be added. (2) There is an exact formula: $-\operatorname{Im}(D_N(X)1,1)$ is, up to $O(1/N)$, the integral of $\frac2N\beta(z)\alpha(w)(|P_N(w,z)|^2+|P_{N+1}(w,z)|^2)$, where $4P_N(w,z)$ is, up to a unimodular factor, the kernel of $U^N$ in $L^2(\nu)$. Everything is positive. (3) $|P_N|^2$ is estimated from below by writing the Hilbert–Schmidt norm of the commutator of $U^N$ with a function of $V$ once in $L^2(\nu)$ and once in $L^2(\mu)$.

## R1. The dual measure

Let $\mu$ be a probability measure on $\mathbb T$ without atoms (we may normalize). $x,y$ denote points for $\mu$, $w,z$ points for $\nu$; $e_n(x)=e^{inx}$, $c_n=\int e_nd\mu$. Let
$$V=(I-2(\cdot,1)1)\,U=U-2(\cdot,e_{-1})1 .$$
$V$ is unitary, and $U=(I-2(\cdot,1)1)V$. The closed span of $\{V^n1\}_{n\in\mathbb Z}$ contains $1$ and is invariant for $V^{\pm1}$, hence for $U^{\pm1}$; so it is $L^2(\mu)$. Let $\nu$ be the spectral measure of $V$ and $1$, a probability measure on $\mathbb T$, $M$ the multiplication by $e^{iw}$ on $L^2(\nu)$, and $\Phi:L^2(\nu)\to L^2(\mu)$ the unitary operator with $\Phi1=1$, $\Phi M=V\Phi$. Then
$$\Phi^*U\Phi=(I-2(\cdot,1)1)M=M+2(\cdot,\Phi^*e_{-1})1 . \tag{R1.1}$$
So $(\mu,U,\Phi)$ and $(\nu,M,\Phi^*)$ play symmetric roles. For $u\in C^2(\mathbb T)$ let
$$C_u(w)=\int\bigl(u(x)-u(w)\bigr)\cot\tfrac{x-w}2\,d\mu(x),\qquad C_n=C_{e_n}.$$

**Lemma 1.** (a) $\Phi^*u=\int u\,d\mu-iC_u$ $\nu$-almost everywhere, $u\in C^2(\mathbb T)$. (b) If $u\in L^\infty(\mu)$ vanishes outside a closed set $B$, then $(\Phi^*u)(w)=2\int\frac{u(x)}{1-e^{i(w-x)}}d\mu(x)$ for $\nu$-almost all $w\notin B$. (c) With $G_\mu(\zeta)=\int\frac{e^{ix}+\zeta}{e^{ix}-\zeta}d\mu(x)$, $|\zeta|<1$, we have $G_\mu G_\nu=1$. (d) The same holds with $(\mu,\Phi^*)$ and $(\nu,\Phi)$ exchanged.

*Proof.* (a) Let $a_n=\Phi^*e_n$. By (R1.1) $a_{n+1}=\Phi^*Ue_n=e^{iw}a_n+2(e_n,e_{-1})1=e^{iw}a_n+2c_{n+1}$, $n\in\mathbb Z$, and $a_0=1$. Let $b_n=c_n-iC_n$. From
$$(e^{ix}-e^{iw})\cot\tfrac{x-w}2=i(e^{ix}+e^{iw})$$
we get $C_{n+1}(w)-e^{iw}C_n(w)=\int e^{inx}\,i(e^{ix}+e^{iw})d\mu(x)=ic_{n+1}+ie^{iw}c_n$ for all $w\in\mathbb T$, that is
$$C_{n+1}(w)=e^{iw}\bigl(C_n(w)+ic_n\bigr)+ic_{n+1}. \tag{R1.2}$$
So $b_{n+1}=c_{n+1}-ie^{iw}C_n+e^{iw}c_n+c_{n+1}=e^{iw}b_n+2c_{n+1}$, and $b_0=1$. Hence $a_n=b_n$ for all $n\in\mathbb Z$. For $u\in C^2$ sum the Fourier series; $|C_n|\le2|n|$.
(b) For $u\in C^2$ that vanishes near $w$ (a) gives $\int u(x)(1-i\cot\frac{x-w}2)d\mu(x)=2\int\frac{u(x)}{1-e^{i(w-x)}}d\mu(x)$, since $\frac2{1-e^{i\theta}}=1+i\cot\frac\theta2$. In general approximate $u$ in $L^2(\mu)$ by functions $u_n\in C^2$ that vanish outside the $\frac1n$-neighbourhood of $B$.
(c) If $(V-\zeta)g=1$, then $(U-\zeta)g=(1+2(Ug,1))1$, so $g=\kappa(U-\zeta)^{-1}1$ with $\kappa=1+2\kappa(U(U-\zeta)^{-1}1,1)=1+\kappa(G_\mu(\zeta)+1)$, that is $\kappa=-1/G_\mu(\zeta)$. Hence $G_\nu(\zeta)=1+2\zeta(g,1)=1+\kappa(G_\mu(\zeta)-1)=1/G_\mu(\zeta)$. (d) is the symmetry. ∎

**Kernels.** For $w\ne z$ and $n\ge0$ let
$$P_n(w,z)=\frac{C_n(w)-C_n(z)}{4\sin\frac{w-z}2},\qquad|P_n(w,z)|=|P_n(z,w)| .$$

**Lemma 2.** (a) For $n\ge1$, $\Phi^*U^n\Phi=M^n+{}$the integral operator on $L^2(\nu)$ with a continuous kernel $\kappa_n(z,w)$ ($z$: variable of the image), and $|\kappa_n(z,w)|=4|P_n(w,z)|$ for $w\ne z$. In particular $|P_1|=\frac12$.
(b) For $w\in\mathbb T$ and $n\ge1$ let $v_w(x)=\sum_{j=1}^ne^{ijx+i(n-j)w}$, so $|v_w(x)|=\bigl|\frac{e^{inx}-e^{inw}}{e^{ix}-e^{iw}}\bigr|\le\min\bigl(n,\frac\pi{|x-w|}\bigr)$. Then $|P_n(w,z)|=\frac12|(\Phi^*\overline{v_w})(z)|$ for $\nu$-almost all $z\ne w$; hence $\int_{z\ne w}|P_n(w,z)|^2d\nu(z)\le\frac14\int|v_w|^2d\mu$.
(c) Let $\varphi\in C^\infty(\mathbb T)$ be real, $\tilde C_\varphi(x)=\int(\varphi(w)-\varphi(x))\cot\frac{w-x}2d\nu(w)$ and $k_\varphi(x,y)=\frac{\tilde C_\varphi(x)-\tilde C_\varphi(y)}{\sin\frac{x-y}2}$. Then
$$16\iint_{w\ne z}|P_n(w,z)|^2|\varphi(w)-\varphi(z)|^2d\nu d\nu=\iint|e^{inx}-e^{iny}|^2\,|k_\varphi(x,y)|^2d\mu d\mu . \tag{R1.3}$$
Moreover $k_{1-\varphi}=-k_\varphi$, and if $x,y\notin\operatorname{supp}\varphi$, then $|k_\varphi(x,y)|=\bigl|\int\frac{\varphi(w)\,d\nu(w)}{\sin\frac{w-x}2\sin\frac{w-y}2}\bigr|$.

*Proof.* (a) Let $\mathcal W_n=\Phi^*U^n\Phi$. By (R1.1) $\mathcal W_n=M\mathcal W_{n-1}+2(\mathcal W_{n-1}\cdot,\Phi^*e_{-1})1=M\mathcal W_{n-1}+2(\cdot,a_{-n})1$, so $\mathcal W_n=M^n+2\sum_{j=1}^n(\cdot,a_{-j})e_{n-j}$ and $\kappa_n(z,w)=2\sum_{j=1}^ne^{i(n-j)z}\overline{a_{-j}(w)}$. Since $C_{-j}=\overline{C_j}$, $\overline{a_{-j}}=c_j+iC_j$, and by (R1.2) $\overline{a_{-j}(w)}=i(C_j-ic_j)(w)=ie^{iw}(C_{j-1}(w)+ic_{j-1})$. *Claim:* $\kappa_n(z,w)=e^{i(w-z)/2}\frac{C_n(w)-C_n(z)}{\sin\frac{w-z}2}$. For $n=0$ both sides are $0$. By (R1.2)
$$C_n(w)-C_n(z)-e^{iz}\bigl(C_{n-1}(w)-C_{n-1}(z)\bigr)=(e^{iw}-e^{iz})\bigl(C_{n-1}(w)+ic_{n-1}\bigr),$$
and $e^{i(w-z)/2}(e^{iw}-e^{iz})/\sin\frac{w-z}2=2ie^{iw}$; so the right-hand sides satisfy the same recursion $\kappa_n=e^{iz}\kappa_{n-1}+2\overline{a_{-n}(w)}$. For $n=1$: $\overline{a_{-1}(w)}=ie^{iw}\cdot i=-e^{iw}$, $|\kappa_1|=2$.
(b) $\kappa_n(w,z)=2\sum_je^{i(n-j)w}\overline{a_{-j}(z)}=2\,\overline{(\Phi^*\overline{v_w})(z)}$. Use $|e^{ix}-e^{iw}|\ge\frac2\pi|x-w|$.
(c) The kernel of $[\mathcal W_n,\varphi]$ on $L^2(\nu)$ is $\kappa_n(z,w)(\varphi(w)-\varphi(z))$, so the left-hand side is its squared Hilbert–Schmidt norm. This commutator is unitarily equivalent to $[U^n,\Phi\varphi\Phi^*]$ on $L^2(\mu)$. By (a) with exchanged roles $\Phi M^n\Phi^*=V^n$ is, for $n\ge0$ and by passage to adjoints for all $n\in\mathbb Z$, the sum of $U^n$ and of the integral operator with the kernel $e^{i(y-x)/2}\frac{\tilde C_{e_n}(y)-\tilde C_{e_n}(x)}{\sin\frac{y-x}2}$. Summing the Fourier series of $\varphi$ we see that $\Phi\varphi\Phi^*$ is the sum of the multiplication by $\varphi(x)$ and of an integral operator whose kernel has the absolute value $|k_\varphi|$. This gives (R1.3). $\tilde C_1=0$ gives $k_{1-\varphi}=-k_\varphi$. The last formula follows from $\cot a-\cot b=\frac{\sin(b-a)}{\sin a\sin b}$. ∎

**The operators.** For bounded functions $\alpha,\beta\ge0$ on $\mathbb T$ whose closed supports are disjoint let $T_{\alpha,\beta}$ be the integral operator on $L^2(\nu)$ with the bounded kernel $\frac{i\beta(z)\alpha(w)}{1-e^{i(z-w)}}$, $X_{\alpha,\beta}=\Phi T_{\alpha,\beta}\Phi^*$ and
$$\Pi_n(\alpha,\beta)=\iint\beta(z)\alpha(w)\,|P_n(w,z)|^2d\nu(w)d\nu(z)\ge0 .$$

**Lemma 3.** (a) $T_{\alpha,\beta}M-MT_{\alpha,\beta}=i(\cdot,\alpha e_{-1})\beta$. (b) If $T$ is bounded on $L^2(\nu)$ and $\operatorname{rank}(TM-MT)\le1$, then $X=\Phi T\Phi^*$ satisfies $\operatorname{rank}(XU-UX)\le3$. (c) For $N\ge1$
$$-\operatorname{Im}(D_N(X_{\alpha,\beta})1,1)=\frac2N\bigl(\Pi_N+\Pi_{N+1}-\Pi_1\bigr)(\alpha,\beta),\qquad\Pi_1(\alpha,\beta)=\frac14\int\alpha\,d\nu\int\beta\,d\nu .$$

*Proof.* (a) $\frac{i(e^{iw}-e^{iz})}{1-e^{i(z-w)}}=ie^{iw}$. (b) $\Phi^*(XU-UX)\Phi=(TM-MT)+(TR-RT)$ with $R=2(\cdot,\Phi^*e_{-1})1$ of rank one, by (R1.1). (c) Since $\Phi^*U^{\mp n}1=a_{\mp n}$, $(D_N(X)1,1)=\frac1N\sum_{n=1}^N\bigl((Ta_{-n},a_{-n})-(Ta_n,a_n)\bigr)$. The kernel of $T$ is $\frac12\beta(z)\alpha(w)(\cot\frac{w-z}2+i)$. Fix $n$ and write $c=c_n$, $C=C_n(w)$, $C'=C_n(z)$, $\vartheta=w-z$. As $a_n=c-iC_n$ and $a_{-n}=\bar c-i\overline{C_n}$,
$$a_{-n}(w)\overline{a_{-n}(z)}-a_n(w)\overline{a_n(z)}=-2\operatorname{Im}\bigl(\bar c(C+C')\bigr)-2i\operatorname{Im}(C\overline{C'}).$$
So $-\operatorname{Im}(D_N(X)1,1)=\frac1N\sum_{n=1}^N\iint\beta\alpha\bigl[\cot\frac\vartheta2\operatorname{Im}(C\overline{C'})+\operatorname{Im}(\bar c(C+C'))\bigr]d\nu d\nu$. By (R1.2) $C_{n+1}(w)=e^{iw}(C+ic)+ic_{n+1}$ and $C_{n-1}(w)=e^{-iw}(C-ic)-ic_{n-1}$, hence
$$|C_{n+1}(w)-C_{n+1}(z)|^2-|C_{n-1}(w)-C_{n-1}(z)|^2=|e^{i\vartheta}(C+ic)-(C'+ic)|^2-|e^{-i\vartheta}(C-ic)-(C'-ic)|^2$$
$$=4(1-\cos\vartheta)\operatorname{Im}\bigl(\bar c(C+C')\bigr)+4\sin\vartheta\operatorname{Im}(C\overline{C'}).$$
(Use $|C+ic|^2-|C-ic|^2=4\operatorname{Im}(\bar cC)$.) Division by $8\sin^2\frac\vartheta2$ shows that the bracket is $2(|P_{n+1}|^2-|P_{n-1}|^2)$. The sum telescopes, and $P_0=0$. $\Pi_1$: Lemma 2 (a). ∎

*Poisson integrals.* For $x\in\mathbb T$ and $0<r\le\frac12$ let $\mathcal P_\mu(x,r)=\int\frac r{r^2+|x-y|^2}d\mu(y)$ and $\mathfrak m(x,r)=|G_\mu((1-r)e^{ix})|$. Since $\frac15(r^2+|x-y|^2)\le|e^{iy}-(1-r)e^{ix}|^2\le r^2+|x-y|^2$, we have $\mathcal P_\mu\le\operatorname{Re}G_\mu((1-r)e^{ix})\le10\mathcal P_\mu$, and the same holds for $\nu$. As $G_\nu=1/G_\mu$, $\operatorname{Re}G_\nu=\operatorname{Re}G_\mu/|G_\mu|^2$, so
$$\mathcal P_\mu(x,r)\le\mathfrak m(x,r),\qquad\mathcal P_\nu(x,r)\le\frac1{\mathfrak m(x,r)},\qquad\mathcal P_\mu(x,r)\,\mathcal P_\nu(x,r)\le1. \tag{R1.4}$$
Moreover $\nu(\bar B(x,r))\le2r\mathcal P_\nu(x,r)$, $\int_{|w-x|\ge r}\frac{d\nu(w)}{|w-x|^2}\le\frac2r\mathcal P_\nu(x,r)$, and $\mathcal P_\nu(x,Lr)\le L\mathcal P_\nu(x,r)$ for $L\ge1$; the same for $\mu$. (R1.5)

## R2. The local estimate

From now on $\mu$ is singular without atoms, $\mu(\mathbb T)=1$, and (c) fails; Section 5.1 of the main file reduces the general case to this one (if $\mu$ has an absolutely continuous part, there is an example of rank one). Let $\eta,\delta,s_j,A_j,\mathcal J_j,A_J,B_J$ be as in Lemma 5.1 of the main file: $\mathcal J_j$ is a finite family of closed arcs $J$ of length $s_j\to0$ with mutual distances at least $s_j$, $\mu(J)\ge A_js_j$, $A_j\to\infty$, $\sum_{J\in\mathcal J_j}\mu(J)\ge\delta$, and $J$ contains an arc $A_J$ and a Borel set $B_J$ with $\operatorname{dist}(A_J,B_J)\ge\eta s_j$, $\mu(A_J),\mu(B_J)\ge\eta\mu(J)$.

$C,c>0$ denote constants that depend only on $\eta$ and $\delta$. We write $s=s_j$, $N=N_j=\lfloor1/s_j\rfloor$, so $\frac12\le Ns\le1$; $x_J$ is the centre of $J$, $\zeta_J=(1-s)e^{ix_J}$, $\rho_J=\mu(J)/s$ and $\mathfrak m_J=\mathfrak m(x_J,s)=|G_\mu(\zeta_J)|$. Let $K\ge1$, and later $\varepsilon_1\in(0,1)$, $L_1\ge6$, be constants. We consider the conditions
$$\text{(R2.1)}\ \ \int\frac{s^2}{s^2+|x-x_J|^2}d\mu(x)\le K\mu(J),\qquad\text{(R2.2)}\ \ \int_{|x-x_J|\ge L_1s}\frac{s^2}{|x-x_J|^2}d\mu(x)\le\varepsilon_1\mu(J).$$
*Few arcs violate them:* the points $x_J$ have mutual distances at least $2s$, so $\sum_J\frac{s^2}{s^2+|x-x_J|^2}\le C$ and $\sum_J\mathbf 1_{\{|x-x_J|\ge L_1s\}}\frac{s^2}{|x-x_J|^2}\le\frac C{L_1}$ for all $x$. Hence the arcs that violate (R2.1) have total measure at most $C/K$, those that violate (R2.2) at most $C/(\varepsilon_1L_1)$. We fix $K$ such that the first number is at most $\delta/8$. $\varepsilon_1$ will be chosen in Section R3 (depending on $\eta,\delta$ only), and then $L_1$ such that the second number is at most $\delta/8$.

If (R2.1) holds, then $\frac45\rho_J\le\mathcal P_\mu(x_J,s)\le K\rho_J$, so by (R1.4) and $\operatorname{Re}G_\nu=\operatorname{Re}G_\mu/|G_\mu|^2$
$$\mathfrak m_J\ge\tfrac45\rho_J,\qquad\frac{2\rho_J}{25\,\mathfrak m_J^2}\le\mathcal P_\nu(x_J,s)\le\frac{10K\rho_J}{\mathfrak m_J^2}. \tag{R2.3}$$

**Lemma 4.** Let $j$ be large and let $J\in\mathcal J_j$ satisfy (R2.1). There is $\varphi_J\in C^\infty(\mathbb T)$, $0\le\varphi_J\le1$, $\varphi_J=0$ outside $B(x_J,3s)$, $|\varphi_J'|\le C/s$, with
$$\Lambda_J:=\iint_{w\ne z}|P_N(w,z)|^2|\varphi_J(w)-\varphi_J(z)|^2d\nu d\nu\ \ge\ c\,(\rho_J/\mathfrak m_J)^2 .$$

*Proof.* For $x\in A_J$, $y\in B_J$ we have $\eta s\le|x-y|\le s$, so $\frac\eta2\le N|x-y|\le1$ and $|e^{iNx}-e^{iNy}|\ge\frac\eta\pi$. By (R1.3)
$$16\Lambda_J\ge\frac{\eta^2}{\pi^2}\iint_{A_J\times B_J}|k_{\varphi_J}(x,y)|^2d\mu(x)d\mu(y). \tag{R2.4}$$
Let $K_1\ge1$ and put $b=\frac2{25K_1^2}$. All functions $\varphi$ below are smooth, have values in $[0,1]$, vanish outside $B(x_J,3s)$ and satisfy $|\varphi'|\le C/s$; $\varphi_J$ is one of them.

*Case 1: $\mathfrak m_J\ge K_1\rho_J$.* Let $\varphi=1$ if $\operatorname{dist}(w,A_J)\le\frac{\eta s}4$ and $\varphi=0$ if $\operatorname{dist}(w,A_J)\ge\frac{\eta s}2$. Let $x\in A_J$. Since $\frac{e^{iw}+e^{ix}}{e^{iw}-e^{ix}}=-i\cot\frac{w-x}2$,
$$i\tilde C_\varphi(x)=\int(1-\varphi(w))\frac{e^{iw}+e^{ix}}{e^{iw}-e^{ix}}d\nu(w)=G_\nu(\zeta_J)-\int\varphi\,\frac{e^{iw}+\zeta_J}{e^{iw}-\zeta_J}d\nu+\int(1-\varphi)\frac{2e^{iw}(e^{ix}-\zeta_J)}{(e^{iw}-e^{ix})(e^{iw}-\zeta_J)}d\nu .$$
The second term is at most $\frac2s\nu(B(x_J,s))\le4\mathcal P_\nu(x_J,s)$. In the third one $|e^{ix}-\zeta_J|\le2s$, and $|w-x|\ge\frac{\eta s}4$ gives $|e^{iw}-e^{ix}|\,|e^{iw}-\zeta_J|\ge c\,(s^2+|w-x_J|^2)$; so it is at most $C\mathcal P_\nu(x_J,s)$. For $y\in B_J$ we have $\varphi(y)=0$ and $|w-y|\ge\frac{\eta s}2$ on $\operatorname{supp}\varphi$, so $|\tilde C_\varphi(y)|\le\frac4{\eta s}\nu(B(x_J,s))\le C\mathcal P_\nu(x_J,s)$. As $|G_\nu(\zeta_J)|=1/\mathfrak m_J$, (R2.3) gives $|\tilde C_\varphi(x)-\tilde C_\varphi(y)|\ge\frac1{\mathfrak m_J}-\frac{C\rho_J}{\mathfrak m_J^2}\ge\frac1{2\mathfrak m_J}$ if $K_1$ is large; *we fix such a $K_1$, depending on $\eta,\delta$.* Since $|\sin\frac{x-y}2|\le\frac s2$, $|k_\varphi(x,y)|\ge\frac1{s\mathfrak m_J}$ and $16\Lambda_J\ge\frac{\eta^2}{\pi^2}\cdot\frac{\eta^2\mu(J)^2}{s^2\mathfrak m_J^2}$.

*Case 2: $\mathfrak m_J<K_1\rho_J$ and $\int_{|w-x_J|\ge2s}\frac s{s^2+|w-x_J|^2}d\nu(w)\ge\frac b{2\rho_J}$.* Let $\varphi=1-\varphi_\infty$, $\varphi_\infty=0$ for $|w-x_J|\le s$, $\varphi_\infty=1$ for $|w-x_J|\ge2s$, $0\le\varphi_\infty\le1$. Let $x,y\in J$. If $|w-x_J|\ge s$, then $0<\sin\frac{w-x}2\sin\frac{w-y}2\le\frac14|w-x||w-y|\le|w-x_J|^2$. By Lemma 2 (c)
$$|k_\varphi(x,y)|=|k_{\varphi_\infty}(x,y)|\ge\int_{|w-x_J|\ge2s}\frac{d\nu(w)}{|w-x_J|^2}\ge\frac b{2s\rho_J} .$$
So $16\Lambda_J\ge\frac{\eta^2}{\pi^2}\eta^2\mu(J)^2\frac{b^2}{4s^2\rho_J^2}=c\ge c'(\rho_J/\mathfrak m_J)^2$, by (R2.3).

*Case 3: $\mathfrak m_J<K_1\rho_J$ and the integral in Case 2 is less than $\frac b{2\rho_J}$.* By (R2.3) $\mathcal P_\nu(x_J,s)\ge\frac b{\rho_J}$, so $\nu(B(x_J,2s))\ge s\cdot\frac b{2\rho_J}$. Let $\varepsilon=\frac{\eta b}{126}$. We divide $B(x_J,2s)$ into at most $5/\varepsilon$ arcs of length at most $\varepsilon s$. Let $S$ be one with the largest $\nu$-measure, $\nu(S)\ge\frac{\varepsilon bs}{10\rho_J}$, $x_S$ its centre and $S^*=B(x_S,2\varepsilon s)$. *Then $\mu(A_J\cap S^*)\le\frac12\mu(A_J)$ and $\mu(B_J\cap S^*)\le\frac12\mu(B_J)$.* Otherwise $\mu(S^*)\ge\frac\eta2s\rho_J$, $\mathcal P_\mu(x_S,\varepsilon s)\ge\frac{\mu(S^*)}{5\varepsilon s}\ge\frac{\eta\rho_J}{10\varepsilon}$ and $\mathcal P_\nu(x_S,\varepsilon s)\ge\frac{4\nu(S)}{5\varepsilon s}\ge\frac{2b}{25\rho_J}$, and the product is $\frac{\eta b}{125\varepsilon}>1$, in contradiction to (R1.4). Let $\varphi=1$ on $S$, $\varphi=0$ outside $B(x_S,\varepsilon s)$, $0\le\varphi\le1$. For $x\in A_J\setminus S^*$, $y\in B_J\setminus S^*$ the product $\sin\frac{w-x}2\sin\frac{w-y}2$ has a constant sign for $w\in B(x_S,\varepsilon s)$, and its absolute value is at most $\frac14(3s)^2$. By Lemma 2 (c) $|k_\varphi(x,y)|\ge\frac{4\nu(S)}{9s^2}\ge\frac c{s\rho_J}$, and (R2.4) gives $\Lambda_J\ge c\,\mu(J)^2(s\rho_J)^{-2}=c$. ∎

## R3. The local operators

**Lemma 5.** The constants $\varepsilon_1$ and $L_1$ can be chosen such that for all large $j$ and all $J\in\mathcal J_j$ with (R2.1), (R2.2) there are $r_J\in[2L_1s,\frac12)$ and functions $\alpha_J,\beta_J\ge0$ with the following properties. Each of them is a constant multiple of the indicator function of a finite union of closed arcs, their supports are disjoint and contained in $\bar B(x_J,r_J)$, and
(i) $\int\alpha_J^2d\nu+\int\beta_J^2d\nu\le Cr_J$; (ii) the Hilbert–Schmidt norm of $T_{\alpha_J,\beta_J}$ is at most $C$; (iii) $\frac2N\Pi_N(\alpha_J,\beta_J)\ge c\,\mu(J)$; (iv) $\mu(B(x_J,50r_J))\le C\mu(J)$; (v) either $r_J=2L_1s$ or $r_J\,\mathfrak m(x_J,r_J)\le C\mu(J)$. Moreover $\max_Jr_J\to0$ as $j\to\infty$.

*Proof.* Let $S_J=\bar B(x_J,3s)$. *Upper bounds.* For $w\in S_J$, $|v_w(x)|^2\le\min(s^{-2},\pi^2|x-w|^{-2})\le\frac C{s^2+|x-x_J|^2}$. By Lemma 2 (b), (R2.1), (R1.5) and (R2.3)
$$\int_{z\ne w}|P_N(w,z)|^2d\nu(z)\le\frac{C\rho_J}s\ (w\in S_J),\qquad\nu(S_J)\le18s\,\mathcal P_\nu(x_J,s)\le\frac{Cs\rho_J}{\mathfrak m_J^2}. \tag{R3.1}$$
So the pairs with $w\in S_J$ and $|w-z|<\varepsilon_2s$ contribute to $\Lambda_J$ at most $C\varepsilon_2^2(\rho_J/\mathfrak m_J)^2$. $\Lambda_J$ is at most twice the integral over the pairs with $w\in S_J$. By Lemma 4 we can fix $\varepsilon_2\in(0,1)$ and $c_1>0$, depending on $\eta,\delta$, such that
$$\int_{S_J}d\nu(w)\int_{|z-w|\ge\varepsilon_2s}|P_N(w,z)|^2d\nu(z)\ge c_1(\rho_J/\mathfrak m_J)^2 . \tag{R3.2}$$

*Distant points.* For $r\ge2L_1s$ let $F(r)=\int_{S_J}d\nu(w)\int_{|z-x_J|>r}|P_N(w,z)|^2d\nu(z)$. *There are $C_3$, depending on $\eta,\delta$, and $C(L_1)$ with*
$$F(r)\le C_3\Bigl(\frac{\rho_J}{\mathfrak m_J}\Bigr)^2\Bigl[\varepsilon_1+\frac{C(L_1)\,\mu(J)}{r\,\mathfrak m(x_J,r)}\Bigr]\qquad(2L_1s\le r\le\tfrac12). \tag{R3.3}$$
Indeed, for $w\in S_J$ let $\overline{v_w}=v'+v''$, $v'=\overline{v_w}\mathbf 1_{B(x_J,L_1s)}$. By (R2.2) $\int|\Phi^*v''|^2d\nu=\int|v''|^2d\mu\le C\varepsilon_1\mu(J)/s^2$. For $|z-x_J|\ge2L_1s$, by Lemma 1 (b), $|v_w|\le1/s$ and (R2.1), $|(\Phi^*v')(z)|\le\frac C{|z-x_J|}\cdot\frac{\mu(B(x_J,L_1s))}s\le\frac{C(L_1)\rho_J}{|z-x_J|}$, and $\int_{|z-x_J|>r}\frac{d\nu(z)}{|z-x_J|^2}\le\frac2{r\mathfrak m(x_J,r)}$ by (R1.4), (R1.5). Multiply by $\nu(S_J)\le Cs\rho_J/\mathfrak m_J^2$.
We fix $\varepsilon_1$ with $C_3\varepsilon_1\le c_1/8$ and then $L_1$. From now on $C,c$ may depend on $L_1$, that is on $\eta$ and $\delta$.

*Case I: at least half of the left-hand side of (R3.2) comes from $|z-x_J|\le2L_1s$.* Let $r_J=2L_1s$. We divide $\bar B(x_J,r_J)$ into at most $C$ closed arcs of length at most $\varepsilon_2s/4$. There are two of them, $Q_J$ and $Q'_J$, with $\operatorname{dist}(Q_J,Q_J')\ge\frac12\varepsilon_2s$ and $\int_{Q_J}d\nu(w)\int_{Q_J'}d\nu(z)|P_N(w,z)|^2\ge c(\rho_J/\mathfrak m_J)^2$. Let $\alpha_J=\mathfrak m_J\rho_J^{-1/2}\mathbf 1_{Q_J}$, $\beta_J=\mathfrak m_J\rho_J^{-1/2}\mathbf 1_{Q'_J}$. (i): $\nu(\bar B(x_J,r_J))\le2r_J\cdot2L_1\mathcal P_\nu(x_J,s)\le Cs\rho_J/\mathfrak m_J^2$. (ii): the norm is at most $\frac C{\varepsilon_2s}\|\alpha_J\|\|\beta_J\|\le C$. (iii): $\frac2N\ge2s$, and $\Pi_N(\alpha_J,\beta_J)\ge\mathfrak m_J^2\rho_J^{-1}\cdot c(\rho_J/\mathfrak m_J)^2=c\rho_J$. (iv) follows from (R2.1).

*Case II: $F(2L_1s)\ge\frac12c_1(\rho_J/\mathfrak m_J)^2$.* $F$ is non-increasing and continuous from the right, and $F(r)=0$ for $r>\pi$. Let $r_J=\sup\{r\ge2L_1s:F(r)\ge\frac12F(2L_1s)\}$. Then $r_J>2L_1s$, and $F(r_J)\le\frac12F(2L_1s)$. For $2L_1s\le r<r_J$, $r\le\frac12$, (R3.3) gives $\frac{c_1}4\le\frac{c_1}8+\frac{C\mu(J)}{r\mathfrak m(x_J,r)}$, so
$$r\,\mathfrak m(x_J,r)\le C_4\mu(J)\qquad(2L_1s\le r\le\min(r_J,\tfrac12)), \tag{R3.4}$$
by continuity also at the right end. Since $\mathfrak m(x_J,r)\ge\mathcal P_\mu(x_J,r)\ge\frac r{r^2+\pi^2}\ge\frac r{11}$, we get $\min(r_J,\frac12)^2\le11C_4\mu(J)$, which tends to $0$ uniformly in $J$, because $\mu$ has no atoms. So $r_J<\frac12$ for large $j$ and $\max_Jr_J\to0$. (v) holds, and $\mu(B(x_J,50r_J))\le2501\,r_J\mathcal P_\mu(x_J,r_J)\le C\mu(J)$, which is (iv). Next, *$\mathfrak m_J\le C\rho_J$.* For $\zeta=(1-2L_1s)e^{ix_J}$ we have $|e^{iy}-\zeta_J|\le2|e^{iy}-\zeta|$, so
$$|G_\mu(\zeta_J)-G_\mu(\zeta)|\le\int\frac{2|\zeta_J-\zeta|}{|e^{iy}-\zeta_J||e^{iy}-\zeta|}d\mu(y)\le\int\frac{8L_1s}{|e^{iy}-\zeta_J|^2}d\mu(y)\le C\rho_J$$
by (R2.1), and $|G_\mu(\zeta)|\le C\rho_J$ by (R3.4) with $r=2L_1s$. Let
$$\alpha_J=r_J^{1/2}\,\mathfrak m_J\,\mu(J)^{-1/2}\,\mathbf 1_{S_J},\qquad\beta_J=r_J^{-1/2}\mu(J)^{1/2}\,\mathbf 1_{\{2L_1s\le|z-x_J|\le r_J\}} .$$
(i): $\int\alpha_J^2d\nu\le r_J\mathfrak m_J^2\mu(J)^{-1}\cdot Cs\rho_J\mathfrak m_J^{-2}=Cr_J$. As $\mathcal P_\mu(x_J,r_J)\ge\frac{\mu(J)}{2r_J}$, (R1.4) and (R1.5) give $\nu(\bar B(x_J,r_J))\le\frac{4r_J^2}{\mu(J)}$ and $\int\beta_J^2d\nu\le4r_J$. (ii): $|z-w|\ge\frac12|z-x_J|$ on the supports, so the square of the norm is at most
$$C\int\alpha_J^2d\nu\cdot\frac{\mu(J)}{r_J}\int_{|z-x_J|\ge2L_1s}\frac{d\nu(z)}{|z-x_J|^2}\le C\mu(J)\cdot\frac2{2L_1s\,\mathcal P_\mu(x_J,2L_1s)}\le C,$$
since $\mathcal P_\mu(x_J,2L_1s)\ge\frac{\mu(J)}{4L_1s}$. (iii): $\Pi_N(\alpha_J,\beta_J)=\mathfrak m_J\,(F(2L_1s)-F(r_J)+\dots)\ge\mathfrak m_J\cdot\frac12F(2L_1s)\ge c\,\rho_J^2/\mathfrak m_J\ge c\rho_J$, where the dots stand for the non-negative contribution of $|z-x_J|=2L_1s$; and $\frac2N\ge2s$. ∎

## R4. One scale

**Lemma 6.** Let $\mathcal J$ be a finite family of arcs as in Lemma 5 for which the arcs $B(x_J,10r_J)$ are pairwise disjoint, $\alpha=\sum_{J\in\mathcal J}\alpha_J$, $\beta=\sum_{J\in\mathcal J}\beta_J$. Then $\|T_{\alpha,\beta}\|\le C_0$ with a constant $C_0$ that depends only on $\eta$ and $\delta$.

*Proof.* Let $B_J=\bar B(x_J,r_J)$, $f,g\in L^2(\nu)$, $f_J=\|f\mathbf 1_{B_J}\|$, $g_J=\|g\mathbf 1_{B_J}\|$, $F_J=\int\alpha_Jf\,d\nu$, $G_J=\int\beta_J\bar g\,d\nu$. By Lemma 5 (i) $\int\alpha_J|f|d\nu\le Cr_J^{1/2}f_J$, $\int\beta_J|g|d\nu\le Cr_J^{1/2}g_J$, and $\|\alpha\|^2+\|\beta\|^2\le C\sum r_J\le C$. The kernel of $T_{\alpha,\beta}$ is $\frac12\beta(z)\alpha(w)(\cot\frac{w-z}2+i)$; the part with $i$ has a norm at most $C$. By Lemma 5 (ii) the operators $T_{\alpha_J,\beta_J}$ contribute at most $C\sum f_Jg_J\le C\|f\|\|g\|$ to $(T_{\alpha,\beta}f,g)$. It remains to estimate
$$\Sigma=\sum_{J\ne J'}\iint\beta_J(z)\overline{g(z)}\,\alpha_{J'}(w)f(w)\,\tfrac12\cot\tfrac{w-z}2\,d\nu(w)d\nu(z).$$
Let $\tilde f=\sum_JF_J(2r_J)^{-1}\mathbf 1_{B_J}$ and $\tilde g=\sum_JG_J(2r_J)^{-1}\mathbf 1_{B_J}$, functions in $L^2(\mathbb T,dx)$ with $\|\tilde f\|\le C\|f\|$, $\|\tilde g\|\le C\|g\|$. The principal value $\iint\tilde g(z)\tilde f(w)\frac12\cot\frac{w-z}2dwdz$ is at most $\pi\|\tilde f\|\|\tilde g\|$, since the conjugation operator has norm one in $L^2(\mathbb T)$; in it the contribution of $B_J\times B_J$ is $0$ by antisymmetry. If $J\ne J'$, then $|x_J-x_{J'}|\ge10(r_J+r_{J'})$, and the oscillation of $\cot\frac{w-z}2$ on $B_{J'}\times B_J$ is at most $C\frac{r_J+r_{J'}}{|x_J-x_{J'}|^2}$. So
$$|\Sigma|\le C\|f\|\|g\|+C\sum_{J\ne J'}\frac{(r_J+r_{J'})\,r_J^{1/2}r_{J'}^{1/2}}{|x_J-x_{J'}|^2}\,g_Jf_{J'} .$$
Consider the terms with $r_J\le r_{J'}$; the others are treated in the same way. Let $g^\sharp=\sum_Jr_J^{-1/2}g_J\mathbf 1_{B_J}$, $\|g^\sharp\|^2_{L^2(dx)}=2\sum g_J^2$, and let $\mathcal M$ be the maximal operator of Hardy and Littlewood. For fixed $J'$
$$\sum_{J\ne J',\,r_J\le r_{J'}}\frac{r_J^{1/2}g_J}{|x_J-x_{J'}|^2}\le C\int_{|x-x_{J'}|\ge5r_{J'}}\frac{g^\sharp(x)}{|x-x_{J'}|^2}dx\le\frac C{r_{J'}}\inf_{B_{J'}}\mathcal Mg^\sharp .$$
Hence these terms give at most $C\sum_{J'}f_{J'}r_{J'}^{1/2}\inf_{B_{J'}}\mathcal Mg^\sharp\le C\sum_{J'}f_{J'}\bigl(\int_{B_{J'}}(\mathcal Mg^\sharp)^2dx\bigr)^{1/2}\le C\|f\|\|g^\sharp\|\le C\|f\|\|g\|$. ∎

## R5. End of the proof

**R5.1. $\nu\perp\mu$.** As $\mu$ is singular, $\frac1r\mu(B(x,r))\to\infty$ for $\mu$-almost all $x$. By (R1.4), (R1.5) and $\mathcal P_\mu(x,r)\ge\frac{\mu(B(x,r))}{2r}$, $\frac{\nu(B(x,r))}{\mu(B(x,r))}\le\frac{2r}{\mathcal P_\mu(x,r)\,\mu(B(x,r))}\le\frac{4r^2}{\mu(B(x,r))^2}\to0$ for $\mu$-almost all $x$. So $\nu\perp\mu$ by the differentiation theorem. Let $Z$ be a Borel set with $\mu(Z)=0$ and $\nu(\mathbb T\setminus Z)=0$.

**R5.2. One stage.** Let $\Sigma\subset\mathbb T$ be closed with $\mu(\Sigma)=0$, and let $d>0$ be so small that $\mu\{\operatorname{dist}(\cdot,\Sigma)\le3d\}\le\frac\delta8$. *For every large $j$ there is a family $\mathcal J_j^0\subset\mathcal J_j$ such that $\alpha^{(j)}=\sum_{J\in\mathcal J_j^0}\alpha_J$, $\beta^{(j)}=\sum_{J\in\mathcal J_j^0}\beta_J$ and $\mathcal G_j=\bigcup_{J\in\mathcal J_j^0}\bar B(x_J,r_J)$ satisfy*
$$\|T_{\alpha^{(j)},\beta^{(j)}}\|\le C_0,\qquad\frac2{N_j}\Pi_{N_j}(\alpha^{(j)},\beta^{(j)})\ge4c_*,\qquad\operatorname{dist}(\mathcal G_j,\Sigma)\ge d, \tag{R5.1}$$
*with a number $c_*>0$ that depends only on $\eta,\delta$, and $\nu(\mathcal G_j)+\|\alpha^{(j)}\|_{L^2(\nu)}+\|\beta^{(j)}\|_{L^2(\nu)}\to0$ as $j\to\infty$.* (R5.2)
Let $r_j^*=\max_Jr_J\to0$. There are $\Lambda_j\to\infty$ such that $E_j=\{x:\mathcal P_\mu(x,r)\ge\Lambda_j\text{ for }0<r\le r_j^*\}$ satisfies $\mu(\mathbb T\setminus E_j)\to0$, because $\mathcal P_\mu(x,r)\to\infty$ $\mu$-almost everywhere as $r\to0$. We remove from $\mathcal J_j$ the arcs that violate (R2.1) or (R2.2), those that do not meet $E_j$, and those that meet $\{\operatorname{dist}(\cdot,\Sigma)\le2d\}$ (for $s_j\le d$ they are contained in $\{\operatorname{dist}(\cdot,\Sigma)\le3d\}$). For large $j$ the remaining arcs have total measure at least $\frac\delta2$. From them we choose, in the order of decreasing $r_J$, a maximal family $\mathcal J_j^0$ with pairwise disjoint $B(x_J,10r_J)$. Every remaining arc $J$ is contained in $B(x_{J'},20r_{J'}+s_j)\subset B(x_{J'},50r_{J'})$ for some $J'\in\mathcal J_j^0$. So Lemma 5 (iv) gives $\sum_{J\in\mathcal J_j^0}\mu(J)\ge c\delta$. Lemma 6 gives the first part of (R5.1). Since all functions are non-negative, $\Pi_N(\alpha^{(j)},\beta^{(j)})\ge\sum_J\Pi_N(\alpha_J,\beta_J)$, and Lemma 5 (iii) gives the second part. The third is clear if $r_j^*+s_j\le d$. Let $x\in J\cap E_j$. Since $s_j\le r_J$, $\mathcal P_\mu(x_J,r_J)\ge\frac13\mathcal P_\mu(x,r_J)\ge\frac13\Lambda_j$. So by Lemma 5 (v) and $\mu(J)\ge A_js_j$ we have $r_J\le C\mu(J)/\min(A_j,\Lambda_j)$, and $\sum_{J\in\mathcal J_j^0}r_J\to0$. By Lemma 5 (i) $\|\alpha^{(j)}\|^2+\|\beta^{(j)}\|^2\le C\sum r_J$, and by (R1.4), (R1.5) $\nu(\bar B(x_J,r_J))\le\frac{2r_J}{\mathcal P_\mu(x_J,r_J)}\le\frac{6r_J}{\Lambda_j}$. This gives (R5.2).

**R5.3. The stages.** We choose one after the other $j_1<j_2<\dots$ and compact sets $K_m\subset Z\cap\mathcal G_{j_m}$ and put $\alpha_m=\alpha^{(j_m)}\mathbf 1_{K_m}$, $\beta_m=\beta^{(j_m)}\mathbf 1_{K_m}$, $T_m=T_{\alpha_m,\beta_m}$, $N_m=N_{j_m}$, $\Sigma_m=K_1\cup\dots\cup K_m$. So $\Sigma_m$ is closed and $\mu(\Sigma_m)=0$. If the stages before $m$ are chosen, we use R5.2 with $\Sigma=\Sigma_{m-1}$ and a suitable $d=d_m$, and take $j_m$ large and then $K_m$ large such that
(1) $\frac2{N_m}\Pi_{N_m}(\alpha_m,\beta_m)\ge2c_*$;
(2) $\|\alpha_m\|+\|\beta_m\|\le2^{-m}$, and the Hilbert–Schmidt norms of $T_{\alpha_m,\beta_l}$ and $T_{\alpha_l,\beta_m}$, $l<m$, are at most $4^{-m}$;
(3) $\|T_mT_l^*\|+\|T_m^*T_l\|\le16^{-m}$ for $l<m$;
(4) $|(D_N(\Phi T_m\Phi^*)1,1)|\le2^{-m}$ for $1\le N\le N_{m-1}$, and $N_m\ge2^m$, $N_m>N_{m-1}$.
*This is possible.* (1): $\nu(\mathbb T\setminus Z)=0$, inner regularity and monotone convergence. (2): the norms are at most $\frac C{d_m}\|\alpha_m\|\|\beta_l\|$ and $\frac C{d_m}\|\alpha_l\|\|\beta_m\|$; use (R5.2). (3), (4): $T_m=\mathbf 1_{K_m}T_{\alpha^{(j_m)},\beta^{(j_m)}}\mathbf 1_{K_m}$, so $\|T_m\|\le C_0$ and $\|T_mf\|+\|T_m^*f\|\le2C_0\|\mathbf 1_{\mathcal G_{j_m}}f\|$, which tends to $0$ as $j_m\to\infty$ for every $f\in L^2(\nu)$, uniformly in the choice of $K_m$ and uniformly for $f$ in a compact set; the operators $T_l$ are compact.

**R5.4. The operator.** Let $\alpha^{[M]}=\sum_{m\le M}\alpha_m$, $\beta^{[M]}=\sum_{m\le M}\beta_m$, $T^{(M)}=T_{\alpha^{[M]},\beta^{[M]}}=\sum_{m\le M}T_m+\sum_{l\ne m;\,l,m\le M}T_{\alpha_l,\beta_m}$. (The closed supports of $\alpha^{[M]}$ and $\beta^{[M]}$ are disjoint.) By (3), $\|T_m\|\le C_0$ and the lemma of Cotlar and Stein the first sum converges strongly to a bounded operator as $M\to\infty$; by (2) the second one converges in the Hilbert–Schmidt norm. So $T^{(M)}\to T$ strongly. By (2) $\alpha^{[M]}\to\alpha$, $\beta^{[M]}\to\beta$ in $L^2(\nu)$, and Lemma 3 (a) gives $TM-MT=i(\cdot,\alpha e_{-1})\beta$. *Let $X=\Phi T\Phi^*$.* By Lemma 3 (b) $\operatorname{rank}(XU-UX)\le3$.

*The averages.* Let $N=N_m$ and $X^{(m)}=\Phi T^{(m)}\Phi^*$. By Lemma 3 (c), positivity and (1)
$$-\operatorname{Im}(D_N(X^{(m)})1,1)\ge\frac2N\Pi_N(\alpha_m,\beta_m)-\frac2N\Pi_1(\alpha^{[m]},\beta^{[m]})\ge2c_*-\frac1{2N_m}.$$
$X-X^{(m)}$ is the sum of the operators $\Phi T_l\Phi^*$, $l>m$, and of operators with the sum of Hilbert–Schmidt norms at most $\sum_{l>m}2l4^{-l}$. By (4) $|(D_{N_m}(\Phi T_l\Phi^*)1,1)|\le2^{-l}$ for $l>m$. Hence $\liminf_{m\to\infty}-\operatorname{Im}(D_{N_m}(X)1,1)\ge2c_*>0$, and $D_N(X)$ does not tend weakly to $0$. So (b₃) implies (c). Since (c) ⟹ (d) ⟹ (a) is proved in Section 4 of the main file and (a) ⟹ (b₃) is trivial, Theorem A₃ is proved. ∎

*Proof of the Corollary.* By Bessonov's theorem the rank of $XU-UX$ is exactly three for the operator just constructed, and there is no example of rank $\le2$. For $r>3$ add a Hilbert–Schmidt operator as in Remark 6.2 of the main file; by (3.3) the averages do not change in the limit. ∎

## R6. Numerical check

`code_A/check_dual.py`, output `check_dual.txt` (evidence only). Part 1: on random discrete measures the operator $\Phi$ is unitary, $G_\mu G_\nu=1$, $XU-UX$ has exactly three singular values different from zero, and the formulas (R1.3) and Lemma 3 (c) hold up to rounding. Part 2: measures that consist of pairs of atoms at distance about $s$, where the masses of neighbouring pairs differ by factors up to $10^8$, with and without additional light atoms. For all arcs with (R2.1), $K=10$, the best pair of atoms $w,z$ of $\nu$ near $J$, with $\int\alpha_J^2d\nu=\int\beta_J^2d\nu=|w-z|$, gives $\frac2N\Pi_N(\alpha_J,\beta_J)\ge0.047\,\mu(J)$ in all runs; the one-scale operators have norms less than $2$, and $-\operatorname{Im}(D_N(X)1,1)$ is at least $0.11$ times the measure of the arcs that were used.

## R7. The steps an auditor should attack hardest

1. Lemma 1 (a): the formula for $\Phi^*$ on smooth functions, for all $n\in\mathbb Z$; Lemma 3 (b): the count of the rank ($1+1+1$).
2. Lemma 3 (c): the telescoping identity and the signs; that $\alpha,\beta\ge0$ gives a sum without cancellation.
3. (R1.3): the two expressions of one Hilbert–Schmidt norm.
4. Lemma 4, Case 3: that $\mu$ and $\nu$ cannot both have a natural amount of mass in one arc of length $\varepsilon s$, by $\mathcal P_\mu\mathcal P_\nu\le1$.
5. Lemma 5, Case II: the definition of $r_J$ by the median, (R3.3), and that $\mu(B(x_J,50r_J))\le C\mu(J)$. The order of the choice of the constants is $\eta,\delta;\ K;\ K_1,b,\varepsilon;\ \varepsilon_2,c_1,C_3;\ \varepsilon_1;\ L_1$.
6. Lemma 6: arcs of very different radii $r_J$ (maximal function).
7. R5.2: $\sum r_J\to0$ and $\nu(\mathcal G_j)\to0$; this replaces the cancellation conditions $T1=0$, $T^{\mathsf t}1=0$ of the main file.

## R8. Consequences

* *Item (a) of the sheet, in its original form.* "Does every unitary operator with a nontrivial singular continuous part admit an $X$ as in the first statement of Part B?", that is with a commutator of rank three. **No**; those which do not are exactly the operators whose singular continuous spectral type satisfies (c), and for them there is no $X$ of any rank, not even without a condition on the commutator.
* The rank three is optimal for every singular $\mu$ (Bessonov). So the question about the smallest rank in Section 12 of the main file is settled.
* The proof uses from the main file only: Section 3, Section 4 for (c) ⟹ (a), Section 5.1 with Lemma 5.1, and Remark 6.2.

| # | Claim | Tag |
|---|---|---|
| R1 | Theorem A₃ | [proved], R1–R5 with Sections 4 and 5.1 of the main file |
| R2 | Corollary (ranks $r\ge3$; no example for $r\le2$) | [proved]; $r\le2$ known (Bessonov) |
| R3 | Corollaries A′ and A″ with $3$ in place of $5$ | [proved], same proofs as in Section 11 |
| R4 | Checks | [numerical], R6 |

*Credits.* The dual measure and the unitary operator $\Phi$ are standard (Clark, Aleksandrov; Aronszajn, Donoghue). The identity $G_\mu G_\nu=1$ is classical. The use of an operator with a commutator of rank one for a perturbation of $U$, the formula of Lemma 3 (c) and the comparison (R1.3) are new here as far as we know. Verdict for Theorem A₃: NEW AS FAR AS WE CAN TELL (searches: Section 13 of the main file and `supplement_B3.md`, S8).

## R9. Proposed text for the sheet (replaces S10 of `supplement_B3.md`)

```latex
\medskip\noindent\textbf{C. For which spectral measures does the conjecture hold, and can the
past and the future differ?}
For a finite measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $z$ on $L^2(\mu)$ and
\[
W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n .
\]
\textbf{Criterion.} The following are equivalent:
(a)~$W_N^-(X)-W_N^+(X)\to0$ weakly for every bounded $X$ on $L^2(\mu)$;
(b)~the same for all bounded $X$ with $\operatorname{rank}(XU-UX)\le3$;
(c)~$\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$.
For two unitary operators $U_1,U_2$ the same holds with the common part of their spectral types in
place of $\mu$. The number $3$ is optimal: for singular $\mu$ and rank at most two the difference
always tends to zero, by Bessonov's theorem. There are singular measures without atoms with (c),
for example the law of $2\pi\sum_j\xi_j2^{-j}$ with independent $\xi_j\in\{0,1\}$,
$P(\xi_j=1)\to0$, $\sum_jP(\xi_j=1)=\infty$. A singular measure with
$\liminf_{r\to0}\log\mu(B(x,r))/\log r>0$ on a set of positive measure violates (c). So
Kapustin's conjecture holds for some singular continuous spectral types and fails for others, and
(c) decides which case occurs.

\textbf{Two different averaged wave operators.} There is a singular probability measure $\mu$ on
$\mathbb T$ without atoms such that for every $r\ge3$ there is a bounded $X$ on $L^2(\mu)$ with
$\operatorname{rank}(XU-UX)=r$ and
\[
W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad\text{weakly as }N\to\infty .
\]
For $r\le2$ this is impossible, by Bessonov's theorem.

\emph{Open.} Testing conditions for commutators of rank $r\ge2$.
```
