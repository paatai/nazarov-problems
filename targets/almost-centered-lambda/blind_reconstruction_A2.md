Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): the distribution function of a superharmonic function

**Read for this task:** only the message with the three statements. The files `constructor_A2.md` and `audit_hostile_A2.md` of this target were not opened.
**Times (PT):** 22 December 2026; proof found between 01:41 and 01:55, this version with complete proofs on file at 01:57. No literature search before that.

**Statements** ($n\ge3$, $p_0=\frac n{n-2}$, $m=n-2$).
*Theorem S.* If $f\ge0$ is superharmonic on $\mathbb R^n$, then $t\mapsto t^{p_0}|\{f>t\}|$ is non-increasing on $(0,\infty)$.
*Corollary S1.* $\Omega\subset\mathbb R^n$ bounded, open, smooth boundary, $h$ its equilibrium potential. Then $\int_{\partial\Omega}\frac{dS}{|\partial_\nu h|}\ge\frac n{n-2}|\Omega|$, with equality for balls.
*Corollary S2.* $K$ centrally symmetric convex body, $0\le f\in L^1_{\rm loc}$, $M_0^Kf=f$ a.e. Then $t\mapsto t^{p_0}|\{f>t\}|$ is non-increasing.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem S | **VALID**, complete proof | Section 3 |
| Corollary S1 | **VALID**, complete proof (proved first; Theorem S follows from it) | Sections 1, 2 |
| Corollary S2 | **VALID**, complete proof | Section 4 |

**Route.** Let $\sigma$ be the torsion function of $\Omega$ ($\Delta\sigma=-2n$ in $\Omega$, $\sigma=0$ on $\partial\Omega$) and $w=h^{-2/(n-2)}$ outside $\Omega$. For the ball of radius $\rho$ about $0$, $\sigma=\rho^2-|y|^2$ and $w=|z|^2/\rho^2$. A two-point maximum principle gives $\sigma(y)(w(z)-1)\le|y-z|^2$ for all $y\in\Omega$, $z\notin\Omega$, with equality for balls when $y,z$ are inverse points. Letting $y,z$ tend to the same boundary point we get the *pointwise* bound $|\partial_\nu\sigma|\le\frac{2(n-2)}{|\partial_\nu h|}$ on $\partial\Omega$, which is stronger than S1: integrate it and use $\int_{\partial\Omega}|\partial_\nu\sigma|=2n|\Omega|$. S1 for the level sets of $h$ is the differential form of Theorem S for equilibrium potentials, and these are the extremal case.

## 1. A two-point inequality

Let $\Omega$ be bounded and open with smooth boundary, $h$ its equilibrium potential, $G$ the unbounded component of $\mathbb R^n\setminus\overline\Omega$. (In the bounded components of $\mathbb R^n\setminus\overline\Omega$ we have $h\equiv1$.) In $G$: $0<h<1$; $h$ and $\sigma$ are smooth up to the boundary; $\sigma>0$ in $\Omega$. Let $w=h^{-2/m}$ on $\overline G$; so $w>1$ in $G$, $w=1$ on $\partial G$. From $\Delta h=0$
$$\Delta w=\frac n2\,\frac{|\nabla w|^2}w\quad\text{in }G. \tag{1}$$

**Proposition 1.** $\displaystyle R(y,z):=\frac{\sigma(y)\,(w(z)-1)}{|y-z|^2}\le1$ for all $y\in\Omega$, $z\in G$.

*Proof.* Let $R_0=\sup R$ and suppose $R_0>1$. Take $y_k\in\Omega$, $z_k\in G$ with $R(y_k,z_k)\to R_0$ and $y_k\to y\in\overline\Omega$, and $z_k\to z\in\overline G$ or $|z_k|\to\infty$. Since $w(z)\le C(1+|z|^2)$, $\sigma=0$ on $\partial\Omega$ and $w=1$ on $\partial G$, the limit of $R$ is $0$ if $y\in\partial\Omega$ and $z\ne y$ (or $z=\infty$), and if $y\in\Omega$, $z\in\partial G$. So there are three cases.

*Case A: $y\in\Omega$, $z\in G$.* Then $\ell=\log\sigma(y)+\log(w(z)-1)-\log|y-z|^2$ has a local maximum at $(y,z)$. Put $v=y-z$, $d=|v|$. The first derivatives vanish: $\nabla\sigma=\frac{2\sigma}{d^2}v$, $\nabla w=-\frac{2(w-1)}{d^2}v$. With $\Delta\log|v|^2=\frac{2n-4}{d^2}$ and (1),
$$\Delta_y\ell=-\frac{2n}\sigma-\frac4{d^2}-\frac{2n-4}{d^2}=-\frac{2n}\sigma-\frac{2n}{d^2},\qquad
\Delta_z\ell=\frac{2n(w-1)}{w\,d^2}-\frac4{d^2}-\frac{2n-4}{d^2}=-\frac{2n}{w\,d^2}.$$
The mixed derivatives are $\partial_{y_i}\partial_{z_j}\ell=\frac{2\delta_{ij}}{d^2}-\frac{4v_iv_j}{d^4}$. Choose an orthonormal basis $e_1=\frac vd,e_2,\dots,e_n$, and let $Oe_1=-e_1$, $Oe_i=e_i$ for $i\ge2$. Then $\sum_i\partial_{y;e_i}\partial_{z;Oe_i}\ell=\frac2{d^2}+(n-1)\frac2{d^2}=\frac{2n}{d^2}$. The Hessian of $\ell$ is $\le0$; applied to the vectors $(\sqrt\alpha\,e_i,\sqrt\gamma\,Oe_i)$, $\alpha,\gamma>0$, and summed over $i$ this gives
$$-2n\alpha\Bigl(\frac1\sigma+\frac1{d^2}\Bigr)-\frac{2n\gamma}{w\,d^2}+\frac{4n\sqrt{\alpha\gamma}}{d^2}\le0,\qquad\text{i.e.}\qquad 2\sqrt{\alpha\gamma}\le\alpha\Bigl(1+\frac{d^2}\sigma\Bigr)+\frac\gamma w\quad\text{for all }\alpha,\gamma>0 .$$
Hence $\bigl(1+\frac{d^2}\sigma\bigr)\frac1w\ge1$, that is $d^2\ge\sigma(w-1)$ and $R_0=R(y,z)\le1$. Contradiction.

*Case B: $y\in\Omega$, $|z_k|\to\infty$.* Put $\zeta=z/|z|^2$ and let $\hat h(\zeta)=|\zeta|^{-m}h(\zeta/|\zeta|^2)$ be the Kelvin transform; it is harmonic near $\zeta=0$ and $\hat h(0)>0$. Then $\hat w=\hat h^{-2/m}=|\zeta|^2w$ satisfies (1), and
$$R=\frac{\sigma(y)\,(\hat w(\zeta)-|\zeta|^2)}{1-2y\cdot\zeta+|y|^2|\zeta|^2}$$
is smooth near $\zeta=0$. Its logarithm $\hat\ell$ has a local maximum at $(y,0)$. So $\nabla\sigma(y)=0$, $\nabla\hat w(0)=-2\hat w(0)y$, and at $(y,0)$
$$\Delta_y\hat\ell=-\frac{2n}\sigma,\qquad \Delta_\zeta\hat\ell=\frac{\Delta\hat w-2n}{\hat w}-\frac{|\nabla\hat w|^2}{\hat w^2}-2n|y|^2+4|y|^2=-\frac{2n}{\hat w},\qquad \partial_{y_i}\partial_{\zeta_j}\hat\ell=2\delta_{ij},$$
because $\Delta\hat w=\frac n2|\nabla\hat w|^2/\hat w=2n|y|^2\hat w$. With the vectors $(\sqrt\alpha e_i,\sqrt\gamma e_i)$: $2\sqrt{\alpha\gamma}\le\frac\alpha\sigma+\frac\gamma{\hat w}$ for all $\alpha,\gamma>0$, so $\sigma\hat w\le1$. But $R_0=\sigma(y)\hat w(0)$. Contradiction.

*Case C: $y=z=:x\in\partial\Omega\cap\partial G$.* Let $\nu$ be the outer normal, $A=|\partial_\nu\sigma|$, $B=\partial_\nu w=\frac2m|\partial_\nu h|$; both are positive on $\partial\Omega\cap\partial G$. Let $d_1,d_2$ be the distances of $y_k,z_k$ to $\partial\Omega$. Then $|y_k-z_k|\ge d_1+d_2$, since the segment meets $\partial\Omega$, and $\sigma(y_k)\le(A(x)+o(1))d_1$, $w(z_k)-1\le(B(x)+o(1))d_2$. So $R_0\le A(x)B(x)\max\frac{d_1d_2}{(d_1+d_2)^2}=\frac14A(x)B(x)$. On the other hand let $H$ be the sum of the principal curvatures of $\partial\Omega$ at $x$. As $\sigma=0$ and $w=1$ on the boundary, $\sigma_{\nu\nu}=-2n+HA$ and $w_{\nu\nu}=\frac n2B^2-HB$. Hence, for small $\delta>0$,
$$\sigma(x-\delta\nu)=A\delta\Bigl[1+\frac\delta2\Bigl(H-\frac{2n}A\Bigr)+O(\delta^2)\Bigr],\qquad w(x+\delta\nu)-1=B\delta\Bigl[1+\frac\delta2\Bigl(\frac n2B-H\Bigr)+O(\delta^2)\Bigr],$$
$$R(x-\delta\nu,x+\delta\nu)=\frac{AB}4\Bigl[1+\frac{n\delta}A\Bigl(\frac{AB}4-1\Bigr)+O(\delta^2)\Bigr].$$
Letting $\delta\to0$ we get $\frac{AB}4\le R_0$, so $R_0=\frac{AB}4>1$; but then the bracket is $>1$ for small $\delta$, and $R>R_0$ at some point. Contradiction. ∎

**Corollary 2 (pointwise form of S1).** On $\partial\Omega$: $\ |\partial_\nu\sigma|\cdot|\partial_\nu h|\le2(n-2)$.
*Proof.* On $\partial\Omega\cap\partial G$ let $\delta\to0$ in $R(x-\delta\nu,x+\delta\nu)\le1$: $\frac14|\partial_\nu\sigma|\cdot\frac2m|\partial_\nu h|\le1$. On the rest of $\partial\Omega$ we have $\partial_\nu h=0$. ∎

## 2. Proof of Corollary S1

$\int_{\partial\Omega}|\partial_\nu\sigma|\,dS=-\int_\Omega\Delta\sigma=2n|\Omega|$. By Corollary 2, $|\partial_\nu\sigma|\le2(n-2)/|\partial_\nu h|$. (If $\partial_\nu h=0$ on a part of $\partial\Omega$, i.e. if $\Omega$ has holes, the left side of S1 is $+\infty$.) So $\int_{\partial\Omega}\frac{dS}{|\partial_\nu h|}\ge\frac{2n|\Omega|}{2(n-2)}$. For a ball of radius $\rho$, $h=(\rho/|x|)^{n-2}$, $|\partial_\nu h|=\frac{n-2}\rho$ and $\int\frac{dS}{|\partial_\nu h|}=\frac{\rho|\partial B_\rho|}{n-2}=\frac n{n-2}|B_\rho|$. ∎

## 3. Proof of Theorem S

**Step 1: equilibrium potentials.** Let $\Omega$, $h$ be as above, $N(t)=|\{h>t\}|$, $0<t<1$. We show that $D(t)=t^{p_0}N(t)$ is non-increasing on $(0,1)$. The function $h$ is harmonic, hence real analytic, in $G$; by Sard's theorem almost every $t\in(0,1)$ is a regular value. For such $t$ the set $\Omega_t=\{h>t\}$ is bounded and open with smooth boundary $\{h=t\}\subset G$, and its equilibrium potential is $\min(h/t,1)$. So S1 gives
$$t\int_{\{h=t\}}\frac{dS}{|\nabla h|}\ge p_0N(t).$$
By the coarea formula $N(t_1)-N(t_2)\ge\int_{t_1}^{t_2}\int_{\{h=t\}}\frac{dS}{|\nabla h|}dt$ for $t_1<t_2$. As $N$ is monotone, the measure $-dN$ is at least $\frac{p_0}tN\,dt$, and $dD=p_0t^{p_0-1}N\,dt+t^{p_0}dN\le0$. Since $N(t)\ge|\Omega|$ for $t<1$, letting $t_2\to1$ we get
$$|\{h>\theta\}|\ge\theta^{-p_0}|\Omega|\qquad(0<\theta<1). \tag{2}$$

**Step 2: general $f$.** Let $f\ge0$ be superharmonic (lower semicontinuous, not $\equiv\infty$) and $0<s<t$. The set $E=\{f>t\}$ is open. Let $F\subset E$ be compact and choose a bounded open $\Omega$ with smooth boundary, $F\subset\Omega\subset\overline\Omega\subset E$. The function $f-th$ is superharmonic in $\mathbb R^n\setminus\overline\Omega$, its lower limits at $\partial\Omega$ are $\ge0$ because $f>t$ on $\overline\Omega$, and at infinity they are $\ge0$ because $h\to0$. By the minimum principle $f\ge th$ on $\mathbb R^n$ (on $\overline\Omega$, $h=1$). So $\{f>s\}\supset\{h>s/t\}$, and (2) gives $|\{f>s\}|\ge(t/s)^{p_0}|\Omega|\ge(t/s)^{p_0}|F|$. Take the supremum over $F$: $s^{p_0}|\{f>s\}|\ge t^{p_0}|\{f>t\}|$ (also when the measures are infinite). ∎

## 4. Proof of Corollary S2

$M_0^Kf=f$ a.e. gives $\frac1{|rK|}\int_{x+rK}f\le f(x)$ for a.e. $x$ and all rational $r>0$. Let $0\le\eta\in C_c^\infty$. Since $K=-K$, $\int f\,(A_r\eta-\eta)=\int(A_rf-f)\,\eta\le0$, $A_r$ being the average over $x+rK$. By Taylor's formula $r^{-2}(A_r\eta-\eta)\to\frac12\sum_{i,j}q_{ij}\partial_{ij}\eta$ uniformly with supports in a fixed compact set, where $q_{ij}=\frac1{|K|}\int_Ky_iy_j\,dy$ is positive definite. So $\sum q_{ij}\partial_{ij}f\le0$ in the sense of distributions. With $\tilde f(\xi)=f(q^{1/2}\xi)$ this is $\Delta\tilde f\le0$. Hence $\tilde f$ is a.e. equal to a superharmonic function, which is $\ge0$ (it is the limit of the means of $\tilde f\ge0$ over small balls). As $|\{f>t\}|=(\det q)^{1/2}|\{\tilde f>t\}|$, Theorem S gives the claim. ∎ (Only $f\ge A_rf$ for a sequence $r\to0$ is used.)

## 5. Remarks

1. Case B gives $\max_\Omega\sigma\le c^2$, where $c$ is the capacity radius ($h\sim(c/|z|)^{n-2}$ at infinity).
2. For $t\to0$, $t^{p_0}|\{h>t\}|\to|B|c^n$. So Theorem S contains the isocapacitary inequality $|\Omega|\le|B|c^n$ and shows that it holds along the whole family of level sets.
3. The usual proof of the isocapacitary inequality (Cauchy–Schwarz and the isoperimetric inequality on the level sets) gives $-N'(t)\ge|\{h=t\}|^2/\operatorname{cap}$. This does not give S1: a ball with many extremely thin needles has bounded perimeter and volume but arbitrarily large capacity.
4. Theorem S is a statement about $f\ge0$ on the whole space; non-negativity at infinity is used in Step 2.

## 6. Tests

`code_blind_A/theorem_S_checks.py` with log ($n=3$; not part of the proofs).
* $R(y,z)$ for 59 random ellipsoids (closed forms, $1.2\cdot10^6$ pairs): maximum 0.996; for the ball 1.000000.
* Two disjoint balls at the same potential (image charges; five configurations): $\max R\le0.992$, $\max\frac12|\partial_\nu\sigma||\partial_\nu h|$ between 0.908 and 0.9995 (the last for radii 1 and 0.1), left side of S1 divided by the right side between 1.16 and 617.
* S1 for 200 000 random ellipsoids: smallest quotient 1.00003.
* Theorem S for $f=\sum m_i/|x-y_i|$, 12 random charge distributions, 14 levels each: $t^3|\{f>t\}|$ never increases by more than 0.21 of the Monte Carlo error.

## 7. Literature

Searched on 22 December 2026 from 02:00 PT, after the proofs were on file (01:57 PT); arXiv (11 queries), web (3 queries). No result from a web copy of this repository was opened or seen.
* *Limit case, known:* the isocapacitary inequality of Poincaré, Faber and Szegő (Pólya–Szegő 1951).
* *The plane, known:* for holomorphic $f$ on the disc the area of $f(r\mathbb D)$ divided by $r^2$ is non-decreasing (area version of Schwarz's lemma: Burckel, Marshall, Minda, Poggi-Corradini, Ransford, Conform. Geom. Dyn. 12 (2008), 133–152); for quasiregular maps and the conformal capacity in $\mathbb R^n$: Betsakos, Proc. Amer. Math. Soc. 139 (2011), no. 4, 1397 ff., DOI 10.1090/S0002-9939-2010-10604-4. There the flux through the level sets is normalized, and Cauchy–Schwarz with the isoperimetric inequality suffices; for the Newtonian capacity it does not (Remark 3).
* *Level sets of capacitary potentials:* Agostiniani–Mazzieri, *Monotonicity formulas in potential theory*, Calc. Var. PDE 59 (2020), DOI 10.1007/s00526-019-1665-2: monotonicity of $t^{-\beta(n-1)/(n-2)}\int_{\{u=t\}}|\nabla u|^{\beta+1}$ for $\beta\ge\frac{n-2}{n-1}$. S1 concerns the exponent $\beta=-2$ and the volume; it is not covered.
* A machine-written search summary attributes the monotonicity of $|\Omega_t|/\operatorname{cap}(\Omega_t)^{n/(n-2)}$ to that paper and to a note of J. L. Jauregui on the capacity–volume inequality. This is wrong: I looked at both texts; the note proves only the isocapacitary inequality.

**Verdict.** Theorem S, Corollary S1, the pointwise bound of Corollary 2 and Proposition 1 were not found: new as far as I can tell. This was a short check; before a claim of novelty the literature on symmetrization of potentials should be searched more thoroughly.
