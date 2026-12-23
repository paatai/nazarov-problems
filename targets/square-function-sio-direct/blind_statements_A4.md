Curated by Paata Ivanisvili

# Blind statements for `square-function-sio-direct`, part 4 (duality s ↔ d−s for positive pairs; constructor A, `constructor_A4.md`): statements only

**Setting.** $d\ge2$ an integer, $1<s<d$ real, $K_s(u)=u|u|^{-s-1}$ on $\mathbb R^d\setminus\{0\}$. $\mathcal T$: the set of triples $(P,Q,R)=(|x-y|^2,|x-z|^2,|y-z|^2)$ of three distinct points $x,y,z$ of the plane. $M$, $\mathfrak m$: the largest and the smallest of $|x-y|,|x-z|,|y-z|$.
$p_s(P,Q,R)=K_s(x-y)\cdot K_s(x-z)+K_s(y-x)\cdot K_s(y-z)+K_s(z-x)\cdot K_s(z-y)$.
A *kernel of order $s$* is a real continuous function $B(P,Q,R)=B(Q,P,R)$ on $\mathcal T$, homogeneous of degree $-s$ in $(P,Q,R)$. $(s,d)$ is *positive* if there is a kernel of order $s$ with
(A1) $B(P,Q,R)+B(P,R,Q)+B(Q,R,P)=c_Bp_s(P,Q,R)$, $c_B>0$; (A2) $|B|\le CM^{-s-1}\mathfrak m^{1-s}$;
(A3)$_d$ for all bounded real $\rho$ with compact support in $\mathbb R^d$ and all $x$, $\iint B(|x-y|^2,|x-z|^2,|y-z|^2)\rho(y)\rho(z)dydz=\sum_{l,m}\int_{\mathbb R}b_l(\tau)\big|\int|y-x|^{-s-i\tau}Y_{lm}(\tfrac{y-x}{|y-x|})\rho(y)dy\big|^2d\tau$ (absolutely convergent), $(Y_{lm})_m$ an orthonormal basis of the real spherical harmonics of degree $l$, with continuous bounded even $b_l$ and constants $c_l,N_l>0$ such that $b_l(\tau)\ge c_l\tau^2(1+|\tau|)^{-N_l}$ for all $l$ and $b_1(\tau)\ge c_1(1+|\tau|)^{-N_1}$.

**Theorem 1.** Let $1<\kappa<d-1$ and $s=d-\kappa$. Suppose that $(\kappa,d)$ is positive with a kernel $B$ that is a finite linear combination of monomials $P^aQ^bR^c$ ($a,b,c$ real). Then $(s,d)$ is positive. More precisely, there is a kernel of order $s$ with (A1), (A2), (A3)$_d$ whose multipliers are $\big|\Gamma(\frac{l+s+i\tau}2)\big|^2\big|\Gamma(\frac{l+\kappa+i\tau}2)\big|^{-2}\,b_l(\tau)$ up to a positive constant factor that does not depend on $l$ and $\tau$.

**Corollary 2.** $(s,d)$ is positive for all real $s>1$ and all integers $d$ with $0<d-s\le13$.

**What may be used as a black box.** From `targets/riesz-null-forms-integer/constructor_A.md` (verified): (N1) there is a kernel of order $13$ which is a finite linear combination of monomials with integer exponents and satisfies (A1), (A2) and (A3)$_d$ for every integer $d\ge15$ (Propositions 2.5, 4.1, Lemma 2.1); (N2) if $(s',d')$ is positive, $d<d'$ is an integer, $j$ is real, $1\le j\le d'-d$ and $s'-j>1$, then $(s'-j,d)$ is positive (Theorem 3(ii)); (N3) $(s,d)$ is positive if $1<s<d$ and $d-s\le3$. Textbook facts: Fourier transform of homogeneous distributions, Funk–Hecke formula, Stirling's formula.

**Rules for a reconstruction.** Theorem 1 is the main point: say which kernel of order $s$ is used, and prove (A1), (A2), (A3)$_d$ for it; do not assume that the new kernel is a combination of monomials. A numerical test of (A1) for one null form is welcome but does not replace a proof.
