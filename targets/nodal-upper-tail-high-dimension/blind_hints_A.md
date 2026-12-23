Curated by Paata Ivanisvili

# Level 2 hints for the blind reconstruction (N095, `blind_statements_A.md`): definitions and statements of the intermediate results

No proofs and no reasons are given here.

## 1. Evaluation maps

$\mathcal L_t$ = trigonometric polynomials on $\mathbb T^M$ of degree at most $t$ in each variable, with the $L^2$ norm for the normalized measure. For a finite $Y\subset\mathbb T^M$, $N_Y(t,\eta)$ = number of singular values $\ge\eta$ of $\mathcal L_t\to\ell^2(Y)$, $g\mapsto g|_Y$.

**H1.** For even $t\ge2$: $N_Y(\frac32t,\sqrt2(t+1)^{M/2}\eta^2)\le4(3+2\log t)^MN_Y(t,\eta)$.

$\mathcal P_t$ = algebraic polynomials on $\mathbb R^M$ of degree at most $t$ in each variable, $\|p\|=\|p(\cos\theta)\|_{L^2(\mathbb T^M)}$; $N_X(t,\eta)$ as before for finite $X\subset(-1,1)^M$.

**H2.** For even $t\ge2$: $N_X(\frac32t,2^{2M+1}t^{5M/2}\eta^2)\le2^{M+2}(3+2\log t)^MN_X(t,\eta)$.

**H3.** Let $t=2^ls$, $T=3^ls$. If all $|X|$ singular values of $\mathcal P_T\to\ell^2(X)$ are $\ge e^{-A}$, then $N_X(t,e^{-A_0})\ge|X|[2^{M+2}(3+2\log T)^M]^{-l}$, $A_0=2^{-l}A+\frac{5M}2\log T+2M+1$.

**H4.** If $N_X(t,\eta)\ge k\ge1$, there are $X'\subset X$, $|X'|=k$, and $\ell_x\in\mathcal P_t$ ($x\in X'$) with $\ell_x(x')=\delta_{xx'}$ on $X'$ and $\|\ell_x\|\le|X|^{1/2}/\eta$.

## 2. From peaks to points

Heights: a peak $y$ of $u$ belongs to the class $h$ if $e^{-2h}\le|u(y)|\le e^{-h}$. $\chi(x)=4\rho^2-|x|^2$, $\varphi=\chi u$, $\delta=\frac38\rho e^{-2h}$.

**H5.** For at least half (in measure) of the $\xi$ with $|\xi|\le\delta$, at least half of the nodal components in $B(2\rho)$ that belong to peaks of class $h$ in $\bar B(\rho)$ contain a point $x$ with $\nabla\varphi(x)=\xi$, $|\det D^2\varphi(x)|\ge\frac14(\delta/2\rho)^m$, $\chi(x)\ge\frac32\rho^2$, $0<|u(x)|\le e^{-h}$.

**H6.** For points $x\ne x'$ as in H5 (same $\xi$), $L_x(z)=\det\big(\int_0^1D^2\varphi(x+s(z-x))ds\big)/\det D^2\varphi(x)$ satisfies $L_x(x')=0$, $L_x(x)=1$.

**H7.** Let $|u|\le e^{C_gh}$ on $\{z\in\mathbb C^m:|z|_\infty\le4\rho+1\}$, $1\le\rho\le h$, with $\mathcal K\le h^{C_g}$ peaks of class $h$ in $\bar B(\rho)$. For every $l$ and large $h$, for the $\xi$ in H5 there are $k\ge c(l)\mathcal K(1+\log h)^{-ml}$ of the points $x$ and polynomials $\ell_x\in\mathcal P_t$, $t\le C(\frac23)^lh$, $\|\ell_x\|\le\exp(C2^{-l}h+C\log h)$, with $\ell_x(x'/4\rho)=\delta_{xx'}$ for these points; $C$ does not depend on $l$.

## 3. Probability

**H8.** Let $r_h=(ah)^{1/q}$ with a small constant $a$ ($q=2$ for $F$ and (K), $q=1$ for (T), (S)); for the ensembles $h\le\kappa_1L^q$. For balls of radius $r_h+1$ (natural units) whose centres have distances $\ge L_1r_h$, and integers $\mathcal K_i\ge1$, the probability that the $i$-th ball contains at least $\mathcal K_i$ peaks of class $h$ for every $i$, while the local $L^2$ norms of the field are at most $e^{\kappa_0h}$, is at most $\prod_i\exp(-ch\mathcal K_i(1+\log h)^{-p})$.

**H9.** For every $\eta>0$ there is $h_0$ such that the number of the peaks with $|f-\ell|\le e^{-h_0}$ (and $\ge e^{-\kappa_1L^q}$ for the ensembles) in the cells of $\mathcal C$ is at most $\eta|\mathcal C|$ outside an event of probability $Ce^{-|\mathcal C|}$. Classes $h=2^jh_0$ with densities $\eta h^{-1/2}$.

**H10.** For the ensembles the number of the peaks with $|f-\ell|<e^{-\kappa_1L^q}$ is at most $\eta L^m$ outside an event of probability $Ce^{-cL^m}$. ($\mathbb S^m\subset\mathbb R^{m+1}$, $\mathbb T^m\subset\mathbb R^{2m}$; H6 for a system of $M$ polynomial equations in $\mathbb R^M$ of degree $O(L^q)$.)

## 4. The strip fields (Claim E) and the lower bound in Claim C

**H11.** For the fields of Claim E take $\rho_h=A_4\sqrt h$ with a large constant $A_4$ in the place of $r_h$ and of $\rho$ in H5–H8, and trigonometric polynomials $\ell_x\in\mathcal L_t$, $t\le C(\frac23)^l\rho_hh$, with $\ell_x(x'/4\rho_h)=\delta_{xx'}$ on $\mathbb T^m$ in the place of the algebraic ones (H1 instead of H2). H7 holds for them with the same bound for the norms. The functions $e^{-(z-x)\cdot(z-x)}\lambda(z)^2$, $\lambda(z)=\ell_x(z/4\rho_h)$, times $1$ or a linear factor, have norms at most $e^{\epsilon h}$ in the Cameron–Martin space.

**H12.** Let $B_0=B(0,r_0)\subset U$, $r_0\le1$, and let $d$ be large. There are $\epsilon\in(0,1)$, a function $P$ and $h\in H$ (the Cameron–Martin space) with: $|h-\ell-\epsilon P|\le\epsilon/8$ on $B_0$; $N(G;B_0)\ge cd^m$ whenever $|G-P|<\frac12$ on $B_0$ and $0$ is a regular value of $G$; $\|h\|^2\le Cd^m$; $\mathbb P\{\sup_{B_0}|F|\le\epsilon/8\}\ge\exp(-Cd^{m+1}\log d)$. For the field of Section 1: $P(x)=\sum_iT_d(\sqrt m\,x_i/r_0)-m+\frac12$ with the Chebyshev polynomial of even degree $d$, $\epsilon=C^{-d}(d!)^{-1/2}$. For the fields of Claim E: $P(x)=\sum_i\cos(dx_i)-m+\frac12$, $\epsilon=e^{-Cd}$.
