Curated by Paata Ivanisvili

# Hostile audit A: small nodal components of random spherical harmonics, variance and central limit theorem (N088, local part)

Audit of 22 December 2026, 01:00–02:20 PT.
Audited text: `targets/nodal-small-components-clt/constructor_A.md`, md5 `eaa2fe8ebb028fcdac57694df817c58f`. No `blind_*` or `code_blind_*` file was opened. Code: `code_audit_A/` (no verdict depends on it).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 3.1–3.3, 3.5, Corollary 3.4 (modes at a point; correlations at two points, also near the antipode) | VALID |
| Lemmas 4.1–4.3, Corollary 4.4 (bounded local functional, stability) | VALID |
| Proposition 5.1 (chaoses of order $\ge6$; fourth chaos; orders 2 and odd) | VALID |
| Lemmas 6.1, 6.2 ($b_\rho$ exists; sphere against plane; interchange $T\to0$, $m\to\infty$) | VALID |
| Lemma 7.1 (CLT for $h_n$) | VALID; known |
| **Theorem 1 (a)–(d)** | **VALID** (F1: the range of $n$ in (d)) |
| $b_\rho\ne0$ | not proved in the target. **Proved here for all $\rho$ slightly above $2j$** (Section 4, Proposition N; mine, needs a second reader). For other $\rho$: numerical |
| Proposed sheet text | VALID WITH FIXES (F1–F3) |
| Novelty | new as far as I can tell (Section 6) |

So for $\rho\in(2j,2j+\delta)$ Theorem 1 holds without the condition $b_\rho\ne0$, if Proposition N is confirmed.

## 2. Fixes

**F1 (Theorem 1(d), sheet).** Add "for $n\ge n_1(\rho)$". For small $n$ the variance can vanish: for $n=2$ the nodal set always consists of two ovals, so $N_\rho(f_2)=2$ if $\rho\ge2\pi$, and the normalized variable is not defined.

**F2 (credit).** That a local count of random spherical harmonics is asymptotically fully correlated with $h_n$ (the "sample trispectrum") and therefore satisfies a central limit theorem is known for the nodal length (Marinucci, Rossi, Wigman 2020, cited) *and for the number of critical points*: V. Cammarota, D. Marinucci, *On the correlation of critical points and angular trispectrum for random spherical harmonics*, J. Theoret. Probab. 35 (2022), 2269–2303, arXiv:1907.05810. This is the closest known statement to Theorem 1(b), (d). Add it in Section 10 (ii) and on the sheet.

**F3 (9.1 and sheet, numbers).** The regression coefficients at $n=20,40$ in the table of 9.1 are not approximations of $b_\rho$. First, they have the form $b_\rho(\log n+c_1)/(\log n+c_2)$ with $c_2=2.67$, and $|b_\rho|$ is about three times larger for $\rho\ge6$ (Section 5). Second, the code adds $0.9$ of a grid step to every diameter, which is about $0.15$ too much; the columns $\rho=5.2$, $5.5$ belong to $\rho\approx5.05$, $5.35$ (the mean counts at $n=40$ are $\frac16$ and $\frac35$ of $4\pi\nu_\rho(0)n^2$). The sign is not affected. On the sheet replace "Monte Carlo ($n=20,40$) gives $b_\rho<0$ for all tested $\rho$" by the wording in Section 8.

*Cosmetic:* (F4) Say that the constants $C_\rho$ of Sections 4 and 6 are bounded for $\rho$ in bounded subsets of $(2j,\infty)$; this is so, and it is used in Section 4 below. (F5) Lemma 7.1: the rate for $q=4$ in Marinucci–Wigman is $O(1/\log n)$ (total variation, their Proposition 3.4); it would not improve Theorem 1(d), where $R_n$ gives $1/\sqrt{\log n}$.

## 3. What was checked

**3.1 Modes.** Lemma 3.2 rederived (generators of the rotations, signs, $\alpha_k$); (3.3) rederived. Lemma 3.3(b): both inductions. The constant in one step is $\frac{8K}{D}+\frac{2(K+1)}{\alpha_{k+1}\sin\theta}\le\frac{16K}D$ because $\alpha_{k+1}\ge\nu/2$. Everything is expressed by $D=\nu\sin\theta$, and the only place where the two poles could differ is $t_{11}=\lambda_0+\frac{1-\cos\theta}{\nu\sin\theta}\lambda_1$; the second term is at most $\frac2D|\lambda_1|$ up to the antipode. So the antipode is not special, and the case $m^2>c_0D$ is covered by trivial bounds. Numerically (`check_modes.py`, $n=9,60,400$, $K\le12$): (3.3) and (3.2) hold to $10^{-10}$, $\max|t_{kl}-\varpi_{k-l}|D^{3/2}K^{-2}\le1.55$, near the antipode as well. Szegő's Theorem 8.21.13 has the range $cn^{-1}\le\theta\le\pi-cn^{-1}$, and $D\ge1$ is contained in it. Corollary 3.4 is the usual contraction argument; it needs only $\tau\le\|\mathcal T\|_{HS}$.

**3.2 Local functional.** $\int\psi_x=N_\rho$ (weights of integral 1); at most $C$ curves by Faber–Krahn; the domains $\Omega_\gamma$ are different for nested curves. Lemma 4.3: the four bad events have probabilities $\varepsilon$, $(Q/\beta)^2\beta^3=\varepsilon^{1/5}$, $\eta^{-3}(Q\eta)^4=\varepsilon^{2/5}$ with the given exponents; (3) is of codimension 4 in a 4-dimensional set of thickness $\eta$, and $\rho_n>4$ keeps $a,b$ apart; at a pair that realizes the diameter both tangents are orthogonal to the geodesic. (2) and (3) are imposed on $F$ only, and the gap $\eta>4\varepsilon^{3/4}$ gives the bijection in both directions. $f_{\le K}$ is a spherical harmonic of the same degree, so Lemma 4.1(b) applies to it.

**3.3 Why the orders 2, 3, 5 vanish.** Odd orders: $\psi_x(-u)=\psi_x(u)$. Order 2: $J_2N$ is a quadratic form that commutes with $SO(3)$ on the irreducible space $\mathcal H_n$, so it is $\beta(|f|^2-2n-1)$, and $\beta=0$ because $N$ is a function of $f/|f|$. Exact for every $n$. In the plane this becomes $\sum_k\sigma_k^{(\infty)}=0$, by passage to the limit with the majorant (6.1); so the $T^2$ term vanishes.

**3.4 The fourth chaos.** *All* fourth-order functionals with derivatives are included, since $J_4\psi_x$ is expanded in all modes with $\sum|A_k|(1+|k|)^6\le CS$. The mechanism is right: up to $O(m^2D^{-3})$ the correlation of $a_k(x)$ and $a_l(y)$ depends only on $k-l$ modulo 4, so all modes are asymptotically multiples of $\omega$ and $\overline\omega$, and each fourth-order functional is at large distances a multiple of $:\!f^4\!:$ up to resonance-free terms. Count: $\frac1{24}\cdot\frac6{16}\cdot(24b)^2=9b^2$; $\int\frac4{\pi^2D^2}dy=\frac{16}\pi\log n+O(1)$ (the neighbourhoods of $x$ and of $-x$ contribute equally); $4\pi\cdot9\cdot\frac{16}\pi=576$. This agrees with $\operatorname{Var}\int H_4\sim24^2\frac{\log n}{n^2}$ (Marinucci–Wigman, Lemma 3.2). *Exact test* (`check_modes.py`): for $\psi=f^4$-, $|\nabla f|^4$- and $f^2|\nabla f|^2$-type functionals ($b=1,1,\frac13$) the exact variance of the fourth chaos was computed for $n=25,50,100,200$; the increments from $n$ to $2n$ divided by $576b^2\log2$ are $0.84,0.91,0.95$; $0.90,0.94,0.96$; $0.84,0.91,0.95$, with an error of order $(\log n)/n$. Step 4 ($\psi^\circ=\psi-bH_4$) is a clean way to get $J_4N-bh_n=O(n)$.

**3.5 Orders $\ge6$.** With $\Delta_i$ (modes between $2^{i-1}$ and $2^i$): $\|\int J_{\ge6}\Delta_i\|\le Cn4^i\epsilon_{2^{i-1}}$, summable. The interchange of the infinite sums is Minkowski's inequality in $L^2$. No logarithm appears, as claimed.

**3.6 Section 6.** (6.2): the hypergeometric formula and the factor $c_{n,k}$ rederived. (6.3) compares distances on $X_n$ and in the plane, $\rho_n-\rho=O(1/n)<\eta$. In Lemma 6.2 the order of the limits is correct: for given $T$ one takes $m=100\log\frac1{|T|}$, so the truncation error is $O(T^6)$, the $T^2$ term is $O(T^22^{-m/10})$ and the Taylor remainder is $O((T^2m)^3)$. The coefficient $\frac38=\frac6{16}$ is right; the uniform integrability question does not arise, since $\psi$ is bounded and only $L^2$ norms of Wick products are used.

**3.7 Section 7.** Contractions of order 1 and 3 by Schur's lemma, order 2 by $\operatorname{tr}\mathcal M^4\le\|\mathcal M\|^2\operatorname{tr}\mathcal M^2$; correct. The citation (Nourdin–Peccati, Theorem 5.2.6 and (5.2.6); bounds for the Wasserstein distance are included there) is right.

**3.8 Comparison with the independent sketch** `targets/nodal-variance-lower/audit_hostile_C.md`, Section 3 (Proposition M). The constant there is $b_4(\rho)=64\,[T^4]\nu_\rho$, so $b_4=24b_\rho$ and $b_4^2=576b_\rho^2$: the two results agree. Proposition M was meanwhile confirmed by a second reader (`second_reading_proposition_M.md`), so the leading term of the variance has two independent proofs. The target gives more (error $O(n^2)$, the approximation by $h_n$, the CLT), and its proof is shorter. The telescoping over dyadic numbers of modes replaces the truncation at $\log n$ modes.

## 4. Supplement: $b_\rho<0$ for all $\rho$ slightly above $2j$ (mine; needs a second reader)

> **Proposition N.** There is $\delta>0$ such that $b_\rho<0$ for all $\rho\in(2j,2j+\delta)$. If $\rho=2j+D$ and $D\downarrow0$, then
> $$b_\rho=-\big(\tfrac7{48}+o(1)\big)K_D^2\,\nu_\rho(0),\qquad K_D\sim\frac{\log(1/D)}{\log\log(1/D)} .$$

*Credit.* That the sign near $2j$ should follow from the number of modes that are forced to be small is a lead in `audit_hostile_C.md`, Section 3 (heuristic value $\frac{2p^2-4p+1}{32}K^2$; with $p=\frac23$ and $\frac32K_D$ modes this is the value above) and in the constructor's `SKETCH.md`, item 5. The proof is mine.

*Idea.* A component of diameter $\le2j+D$ encloses an area $\ge\pi j^2$ (Faber–Krahn), so it is almost a circle. Expand $g$ at the maximum of $|g|$ inside: $a_1=0$, and the modes $a_k$ with $k\lesssim K$ ($k$ even) and $k\lesssim K/2$ ($k$ odd) must be tiny compared with $a_0$. The fourth-order response to a wave is a fourth-order polynomial in the modes; if $V_e$, $V_o$ are the numbers of real dimensions that are frozen, its mean is $-2(V_e^2+2V_eV_o-V_o^2)<0$. The work is to show that the modes near the threshold do not matter.

### 4.1 Notation and Kac–Rice formula

$C,c$ are absolute constants, $D$ is small. $J_1(j)>0$. For $k\ge2$ let $\kappa_k=J_k(j)/J_1(j)$, $\delta_k=J_k'(j)/J_k(j)$. Then $\kappa_k>0$ is decreasing, $\kappa_k\asymp(j/2)^k/k!$, so $\log\frac1{\kappa_k}=k\log k-c_*k+O(\log k)$ with $c_*=1+\log\frac j2$; and $0<\delta_k\le k/j$, because $\delta_k=\frac kj-\frac{J_{k+1}(j)}{J_k(j)}$ and the last quotient is less than $\frac12$ for $k\ge2$. Let $K=K_D=\min\{k:\kappa_k\le D\}$; so $\log\frac1D=K\log K+O(K)$.

At the origin, $g=a_0J_0(r)+\sum_{k\ge1}2\operatorname{Re}(a_ke^{ik\theta})J_k(r)$ with independent $a_0\sim N(0,1)$ (real) and complex $a_k$ of density $\pi^{-1}e^{-|a|^2}$. The wave $\cos(y_1+\varphi)$ has the coefficients $w_k=\operatorname{Re}(e^{i\varphi}i^k)$.

Let $F$ be a real solution of $\Delta F=-F$ in the plane with coefficients $b=(b_0,b_1,b_2,\dots)$, $b_1=0$, that is, $\nabla F(0)=0$. Put $W(b)=\frac14\big|b_0^2-|b_2|^2\big|=|\det\nabla^2F(0)|$. Put $\Phi(b)=1/m$ if there is a closed nodal curve $\gamma$ of $F$ with $\operatorname{diam}\gamma\le\rho$, $0\in\Omega:=\operatorname{int}\gamma$, $|F(0)|=\max_\Omega|F|$, and the maximum is attained at exactly $m<\infty$ points; $\Phi(b)=0$ otherwise. If $\rho<2\sqrt2j$, then $F\ne0$ in $\Omega$: at a zero in $\Omega$ the function $F$ would change its sign, so $\Omega$ would contain two disjoint nodal domains, each of area $\ge\pi j^2$ by Faber–Krahn, but $|\Omega|\le\pi\rho^2/4<2\pi j^2$. So $\Omega$ is the nodal domain of $0$, and $\gamma$ is unique.

For $|T|\le1$, with $b_k=a_k+Tw_k$ $(k\ne1)$, $b_1=0$:
$$\nu_\rho(T)=\frac1\pi\,\mathbb E_\varphi\big\{e^{-T^2w_1^2}\,\mathbb E\,[W\Phi(b)]\big\}. \tag{N1}$$
*Proof.* Let $G=g+T\cos(y_1+\varphi)$. Almost surely all critical points are nondegenerate, so inside every closed nodal curve $\gamma$ of diameter $\le\rho$ the maximum of $|G|$ is attained at finitely many points, all critical, and the numbers $\Phi$ at these points add up to 1. So $\nu_\rho(T)$ is the mean of $\sum_{p:\nabla G(p)=0}\Phi(G(p+\cdot))$ per unit area (curves near the boundary of a disc of radius $R$ are $O(R)$ in number by Faber–Krahn). The Kac–Rice formula with the bounded Borel mark $\Phi$ (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorem 6.4, and a monotone class argument) gives $\mathbb E[|\det\nabla^2G(0)|\Phi\,|\,\nabla G(0)=0]$ times the density of $\nabla G(0)$ at $0$, averaged over $\varphi$. Here $\nabla G(0)=(\operatorname{Re}b_1,-\operatorname{Im}b_1)$, $b_1=a_1+Tw_1$, has the density $\pi^{-1}e^{-T^2w_1^2}$ at $0$, and $b_1$ is independent of the other $b_k$. $\square$

For a finite set $I\subset\{2,3,\dots\}$ with even part $\mathcal E$ and odd part $\mathcal O$ let $V_e=1+2|\mathcal E|$, $V_o=2+2|\mathcal O|$,
$$P_I=a_0+2\sum_{k\in\mathcal E}(-1)^{k/2}\operatorname{Re}a_k,\qquad R_I=-2\sum_{k\in\mathcal O}(-1)^{(k-1)/2}\operatorname{Re}a_k ,$$
$$X_I=(P_I^4-6V_eP_I^2+3V_e^2)+(R_I^4-6V_oR_I^2+3V_o^2)+2(P_I^2-V_e)(R_I^2-V_o).$$
($V_o$ is larger by 2 than the variance of $R_I$: the mode $k=1$ is frozen at $0$.) Write $X_M$ for $I=\{2,\dots,M\}$; from now on $M=K^4$.

**Lemma N1.** $\nu_\rho(0)=\frac1\pi\mathbb E[W\Phi(a)]$ and $b_\rho=\frac1{24\pi}\mathbb E[W\Phi(a)X_M]+O(e^{-10K^2\log K})$ (with $a_1=0$).

The proof is in 4.4.

### 4.2 Geometry

**Lemma N2.** Let $\rho=2j+D$, $D$ small, $\Phi(b)>0$, $u_k=b_k/b_0$, and replace $F$ by $F/b_0$, so $F(0)=1=\max_\Omega F$. Let $H$ be the support function of $\operatorname{conv}\Omega$ with respect to $0$ and $\hat H_k$ its Fourier coefficients. Then
(i) $B(0,\frac13)\subset\Omega$, hence $|u_k|J_k(\frac13)\le1$ for $k\ge2$;
(ii) $|\hat H_k|\le CD$ for even $k\ne0$, $|\hat H_k|\le C\sqrt D$ for odd $|k|\ge3$, and $\operatorname{conv}\Omega\subset B(\alpha,j+C\sqrt D)$ for some $\alpha\in\mathbb R^2$;
(iii) $|u_k|J_k(\frac14)\le CD^{1/4}$ for $k\ge2$.

*Proof.* (i) $F+\frac{|x|^2}4$ is subharmonic in $\Omega$, since $\Delta F=-F\ge-1$. Let $d=\operatorname{dist}(0,\partial\Omega)<1$ and let $\Omega'$ be the component of $\Omega\cap B(0,1)$ that contains $0$. By the maximum principle $1=F(0)\le\frac14+h$, where $h$ is the harmonic measure of $\partial B(0,1)$ in $\Omega'$ at $0$. The complement of $\Omega$ is connected and unbounded, so it contains a continuum in $\overline{B(0,1)}$ that joins a point at distance $d$ to the unit circle. By Beurling's projection theorem $h\le\frac4\pi\arctan\sqrt d$. So $\arctan\sqrt d\ge\frac{3\pi}{16}$, $d>\frac13$. The $k$-th Fourier coefficient of $F$ on $|x|=\frac13$ is $u_kJ_k(\frac13)$.

(ii) Let $R=j+\frac D2$, $H=H_e+H_o$ (even and odd part). The width of $\operatorname{conv}\Omega$ in direction $\phi$ is $2H_e(\phi)\in[0,2R]$. Put $p=R-H_e\in[0,R]$; then $H_e^2\le R^2-Rp$. By Faber–Krahn and the area formula
$$\pi j^2\le|\Omega|\le|\operatorname{conv}\Omega|=\tfrac12\int(H^2-H'^2)\le\pi R^2-\tfrac R2\int p-\tfrac12\int p'^2-\tfrac12\int(H_o'^2-H_o^2),$$
and $\frac12\int(H_o'^2-H_o^2)=\pi\sum_{k\text{ odd}}(k^2-1)|\hat H_k|^2$. So $\int p$, $\int p'^2$ and $\sum_{k\text{ odd}}(k^2-1)|\hat H_k|^2$ are at most $C(R^2-j^2)\le CD$. This gives the bounds for $\hat H_k$; and with $\alpha$ defined by $\alpha\cdot e_\phi=2\operatorname{Re}(\hat H_1e^{i\phi})$ we get $H\le R+\alpha\cdot e_\phi+\sum_{|k|\ge3\text{ odd}}|\hat H_k|\le R+\alpha\cdot e_\phi+C\sqrt D$.

(iii) Let $B_+=B(\alpha,R_+)$, $R_+=j+C\sqrt D$, be the disc of (ii), $\phi_1$ its first normalized Dirichlet eigenfunction. Its eigenvalues satisfy $\lambda_1\ge1-C\sqrt D$, $\lambda_2\ge2$. $F\mathbf 1_\Omega\in H^1_0(B_+)$ has $\int|\nabla F|^2=\int F^2$. Write $F\mathbf 1_\Omega=c_1\phi_1+h$ with $h\perp\phi_1$; then $c_1^2+\|h\|^2\ge\lambda_1c_1^2+2\|h\|^2$, so $\|h\|^2\le C\sqrt Dc_1^2\le C\sqrt D$ (as $0\le F\le1$). Since $c_1\phi_1=\tilde cJ_0(\sqrt{\lambda_1}|x-\alpha|)$ with $|\tilde c|\le C$, the solution $F-\tilde cJ_0(|x-\alpha|)$ of the Helmholtz equation has $L^2(B(0,\frac13))$ norm $\le CD^{1/4}$, so its $C^2(B(0,\frac14))$ norm is $\le CD^{1/4}$. At $0$: $|\tilde cJ_0(|\alpha|)-1|\le CD^{1/4}$ and $|\tilde cJ_1(|\alpha|)|\le CD^{1/4}$. As $0\in B_+$, $|\alpha|\le2.5$, where $J_1(t)\ge ct$; so $|\alpha|\le CD^{1/4}$, $|\tilde c-1|\le CD^{1/4}$ and $|F-J_0(|x|)|\le CD^{1/4}$ on $B(0,\frac14)$. Take Fourier coefficients on $|x|=\frac14$. $\square$

### 4.3 The perturbative regime

Let $\mathcal G$ be the set of all $b$ with $|b_k|\le2K^2$ for $0\le k\le K^4$ and $|b_k|\le k+1$ for $k>K^4$. For $b=a+Tw$, $|T|\le1$: $\mathbb P(b\notin\mathcal G)\le e^{-K^3}$. For $u=(u_k)_{k\ge2}$ let
$$x(\phi)=\sum_{k\text{ even}}2\operatorname{Re}(\kappa_ku_ke^{ik\phi}),\quad y(\phi)=\sum_{k\text{ odd}}2\operatorname{Re}(\kappa_ku_ke^{ik\phi}),\quad y_1(\phi)=\sum_{k\text{ odd}}2\operatorname{Re}(\delta_k\kappa_ku_ke^{ik\phi}),$$
$$\mathfrak D(u)=\max_\phi\big[2x+q_u\big],\qquad q_u=\tfrac1jy^2+2yy_1+\tfrac1jy'^2 .$$
$\mathfrak D$ is homogeneous: if the even $u_k$ are multiplied by $\lambda$ and the odd ones by $\sqrt\lambda$, then $\mathfrak D$ is multiplied by $\lambda$.

**Lemma N3.** Let $b\in\mathcal G$, $b_1=0$, $|b_0|\ge D^8$, $u_k=b_k/b_0$.
(a) If $\Phi(b)>0$, then
$$\kappa_k|u_k|\le CK^{10}D\ (k\ge2\text{ even}),\qquad\kappa_k|u_k|\le C\sqrt D\ (k\ge3\text{ odd}). \tag{N2}$$
(b) If (N2) holds with some constant $C'$, then (for small $D$, depending on $C'$) $0$ is the only critical point of $F$ in $B(0,3)$, $\{F=0\}\cap B(0,3)$ is one closed curve $\gamma$ around $0$, $|F|$ has its maximum over $\operatorname{int}\gamma$ at $0$, and $\operatorname{diam}\gamma=2j+\mathfrak D(u)+O(K^{15}D^{3/2})$. In particular $\Phi(b)=\mathbf 1\{\operatorname{diam}\gamma\le\rho\}$.

*Proof.* Let $F$ be normalized, $F=J_0+v$. *Tail:* since $|u_k|\le D^{-8}(2K^2+k+1)$ and $D^{-8}=e^{8K\log K+O(K)}$, the modes $k>20K$ contribute at most $D^2$ to $v$ in $C^5(B(0,4))$, because $J_k(4)\le2^k/k!$.
*Expansion.* Let $\|v\|_A$ be the $C^4$ norm of $v$ on the annulus $A=\{|r-j|\le1/K\}$. There $|\nabla^i(J_k(r)e^{ik\theta})|\le Ck^i\kappa_k$ for $k\le20K$, $i\le4$. Suppose that $\sup_{B(0,4)}|v|\le D^{1/5}$. Then $F$ has in $B(0,3)$ exactly one nodal curve $\gamma$, $C^2$-close to $|x|=j$ and strictly convex, and $\nabla F\ne0$ on $B(0,3)\setminus\{0\}$, since $|J_1(r)|\ge cr$ on $[0,3]$, $\nabla v(0)=0$. The value $H(\phi)$ is $x\cdot e_\phi$ at the point near $je_\phi$ where $F=0$ and the derivative of $F$ orthogonal to $e_\phi$ vanishes. Expanding these two equations to second order (with $J_0''(j)=J_1(j)/j$) we get
$$H(\phi)=j+\frac{v}{J_1(j)}+\frac1{J_1(j)^2}\Big[\frac{v^2}{2j}+v\,\partial_rv+\frac j2(\partial_\perp v)^2\Big]+O(\|v\|_A^3)\quad\text{at }je_\phi . \tag{N3}$$
*(a)* By Lemma N2(iii), $\sup_{B(0,4)}|v|\le\sum_{k\le20K}CD^{1/4}J_k(4)/J_k(\frac14)+D^2\le C^KD^{1/4}\le D^{1/5}$. By (N3), $\hat H_k=\kappa_ku_k+O(\|v\|_A^2)$ for $k\ge2$. With Lemma N2(ii), $\kappa_k|u_k|\le C\sqrt D+C\|v\|_A^2$. Start with $\|v\|_A\le CD^{1/5}$: $\kappa_k|u_k|\le CD^{2/5}$, so $\|v\|_A\le CK^5D^{2/5}+D^2$; then $\kappa_k|u_k|\le C\sqrt D$ for all $k\ge2$, so $\|v\|_A\le CK^5\sqrt D$; and for even $k$, $\kappa_k|u_k|\le CD+CK^{10}D$.
*(b)* By (N2), $\sup_{B(0,4)}|v|\le\sum_{k\le20K}CK^{10}\sqrt DJ_k(4)/\kappa_k+D^2\le C^K\sqrt D\le D^{1/5}$, so (N3) holds, and $\|v\|_A\le CK^5\sqrt D$, $\|v_e\|_A\le CK^{15}D$, where $v=v_e+v_o$ is the decomposition into even and odd modes. $H(\phi+\pi)$ is the value for $v(-\cdot)=v_e-v_o$. So in the width $H(\phi)+H(\phi+\pi)$ the linear terms in $v_o$ and the products $v_ev_o$ cancel, and it equals $2j+2x(\phi)+q_u(\phi)+O(\|v_e\|_A^2+\|v\|_A^3)$. (At $r=j$: $v_o/J_1(j)=y$, $\partial_rv_o/J_1(j)=y_1$, $\partial_\perp v_o/J_1(j)=y'/j$.) The diameter is the maximum of the width. $\square$

*The mean of $q_u$.* $\overline{q_u}=\sum_{k\text{ odd}}2\kappa_k^2|u_k|^2\big(\frac{1+k^2}j+2\delta_k\big)$, a positive definite form. So for $u$ supported on a set $I$ of at most $K$ indices, $\mathfrak D(u)\le s$ implies
$$\kappa_k|u_k|\le\sqrt s\ (k\text{ odd}),\qquad|q_u|\le CKs,\qquad\kappa_k|u_k|\le CKs\ (k\text{ even}). \tag{N4}$$
Indeed $\overline{q_u}\le\mathfrak D(u)$ as $x$ has mean $0$; $|q_u|\le C(\sum k\kappa_k|u_k|)^2\le CK\overline{q_u}$; and $2x\le s+CKs$ with mean $0$ gives $\int|x|\le CKs$.

### 4.4 Small probabilities; proof of Lemma N1

Let $\mathcal E=\{k\ge2\text{ even}:\kappa_k\ge K^{-80}D\}$, $\mathcal O=\{k\ge3\text{ odd}:\kappa_k\ge K^{-80}\sqrt D\}$, $I=\mathcal E\cup\mathcal O$, $k_e=\max\mathcal E$, $k_o=\max\mathcal O$. From the asymptotics of $\kappa_k$: $k_e=K+O(1)$ and $2(k_o\log k_o-c_*k_o)=K\log K-c_*K+O(\log K)$, so
$$k_o=\tfrac K2+O\big(\tfrac K{\log K}\big),\qquad|\mathcal E|=\tfrac K2+O(1),\qquad|\mathcal O|=\tfrac K4+O\big(\tfrac K{\log K}\big). \tag{N5}$$
Put $\Pi=\prod_{k\in\mathcal E}\min(1,\frac D{\kappa_k})^2\prod_{k\in\mathcal O}\min(1,\frac{\sqrt D}{\kappa_k})^2$. Only $O(1)$ of the minima are equal to $1$, and removing them changes $\Pi$ by a factor $K^{O(1)}$. Since $\kappa_k<1$, $\Pi\ge D^{2|\mathcal E|+|\mathcal O|}\ge e^{-1.3K^2\log K}$.

*(A) Lower bound.* $\mathbb E[W\Phi(a)]\ge c^KK^{-40|I|}\Pi$. Take $a_0\in[1,2]$, $|a_k|\le\min(1,K^{-20}D/\kappa_k)$ on $\mathcal E$, $|a_k|\le\min(1,K^{-20}\sqrt D/\kappa_k)$ on $\mathcal O$, and the other $a_k$ as in $\mathcal G$. Then (N2) holds, $|x|\le\frac D8$, $|q_u|\le\frac D8$, so $\Phi=1$ by Lemma N3(b), and $W\ge c$. Use $\mathbb P(|a_k|\le t)\ge t^2/2$ for $t\le1$. So $\mathbb E[W\Phi]\ge e^{-1.4K^2\log K}$.

*(B) $|b_0|<D^8$.* By Lemma N2(i), $|b_k|\le|b_0|/J_k(\frac13)$. The density of $b_0$ is at most 1 and $\mathbb P(|b_k|\le t)\le t^2$. With the modes $2\le k\le8K$,
$$\mathbb P(\Phi(b)>0,|b_0|<D^8)\le2D^{8(16K-1)}\prod_{k\le8K}J_k(\tfrac13)^{-2}\le e^{-128K^2\log K+64K^2\log K+O(K^2)}\le e^{-63K^2\log K}.$$

*(C) $D^8\le|a_0|\le K^{-40}$.* By (N2), $\mathbb P(\Phi(a)>0,a\in\mathcal G,D^8\le|a_0|\le K^{-40})\le\int_{|t|\le K^{-40}}\prod_{\mathcal E}\big(\frac{CK^{10}Dt}{\kappa_k}\big)^2\prod_{\mathcal O}\big(\frac{C\sqrt Dt}{\kappa_k}\big)^2dt\le C^KK^{(-80+20)|I|+O(1)}\Pi\le K^{-9K}\,\mathbb E[W\Phi(a)]$, by (A) and $|I|\ge\frac K2$.

*Proof of Lemma N1.* The first formula is (N1) for $T=0$. Let $\hat G(T)$ be the right side of (N1) with $w_k$ replaced by $0$ for $k>M=K^4$, and $G(T)=\mathbb E_\varphi\mathbb E\psi_0(g+Tw_{\le M})$ as in the proof of Lemma 6.2 of the target. There it is shown that $|\nu_\rho(T)-G(T)|\le C2^{-M/3}$ for $|T|\le1$ and $[T^4]G=\frac38(b_\rho+O(2^{-M/20}))$, with constants that are bounded for $\rho\in(2j,2j+1]$ (F4). *Claim:*
$$|\nu_\rho(T)-\hat G(T)|\le e^{-30K^2\log K}\qquad(-1\le T\le1). \tag{N6}$$
Given the claim, $\Delta=G-\hat G$ is entire (Cameron–Martin), $|\Delta|\le C$ for complex $|T|\le M^{-1/2}$, and $|\Delta|\le2e^{-30K^2\log K}$ on the real diameter of this disc. By the two-constants theorem in the two half-discs, $|\Delta|\le C(2e^{-30K^2\log K})^{0.4}$ for $|T|\le\frac12M^{-1/2}$ (the harmonic measure of the diameter is at least $1-\frac2\pi\arctan\frac43>0.4$ there), so $|[T^4]\Delta|\le CM^2e^{-12K^2\log K}$. By Cameron–Martin, $\hat G(T)=\frac1\pi\mathbb E_\varphi\mathbb E[W\Phi(a)e^{T\ell-T^2\sigma^2/2}]$ with $\ell=\cos\varphi\,P+\sin\varphi\,R$, $\sigma^2=\cos^2\!\varphi\,V_e+\sin^2\!\varphi\,V_o$, where $P,R,V_e,V_o$ belong to $\{2,\dots,M\}$ (the factor $e^{-T^2w_1^2}$ gives the share of $k=1$ in $V_o$). The mean over $\varphi$ of $\ell^4-6\sigma^2\ell^2+3\sigma^4$ is $\frac38X_M$. So $[T^4]\hat G=\frac1\pi\cdot\frac1{24}\cdot\frac38\mathbb E[W\Phi X_M]$, and $b_\rho=\frac83[T^4]G+\dots$ gives the lemma.

*Proof of the claim.* Let $b=a+Tw$ and let $b'$ be the truncated version; they differ only in the modes $k>K^4$, by at most $1$. The events $b\notin\mathcal G$, $b'\notin\mathcal G$ and those in (B) contribute at most $e^{-31K^2\log K}$ (Cauchy–Schwarz with $W$). Otherwise $\Phi(b)>0$ implies the statements of Lemma N3 for $b$, and $F'/b_0-F/b_0$ is at most $e^{-K^4}$ in $C^4(B(0,3.5))$, so by the implicit function theorem $b'$ has a curve $\gamma'$ with $|\operatorname{diam}\gamma'-\operatorname{diam}\gamma|\le t:=e^{-K^4/2}$, and Lemma N3(b) applies to $b'$. So $\Phi(b')=\Phi(b)$ unless $|\operatorname{diam}\gamma-\rho|\le t$; the same with $b,b'$ exchanged. It remains to bound the probability of $\mathcal A=\{b\in\mathcal G,|b_0|\ge D^8,\text{(N2)},|\operatorname{diam}\gamma-\rho|\le t\}$. For $1\le\lambda\le1+K^{-10}$ let $S_\lambda b$ arise from $b$ by multiplying $b_k$, $2\le k\le20K$, by $\lambda$ ($k$ even) or $\sqrt\lambda$ ($k$ odd). By (N3), which may be differentiated in $\lambda$, $\frac{d}{d\lambda}$ of the width of the curve of $S_\lambda b$ in direction $\phi$ is $\lambda^{-1}(\text{width}-2j)+O(K^{15}D^{3/2})$. So $\operatorname{diam}\gamma(S_\lambda b)$, a maximum over $\phi$, increases at a rate at least $\frac D2$ as long as it is $\ge2j+\frac34D$, and $\{\lambda:S_\lambda b\in\mathcal A\}$ lies in an interval of length $4t/D$. On $\mathcal A$ the map $S_\lambda$ changes the Gaussian density and the volume by bounded factors, because $\sum_{k\le20K}K^{-10}(2K^2+1)^2\le1$. So $\mathbb P(\mathcal A)\le C\,\mathbb P(S_\lambda b\in\mathcal A)$ for each $\lambda$, and by averaging over $\lambda$, $\mathbb P(\mathcal A)\le CK^{10}t/D\le e^{-K^3}$. $\square$

### 4.5 The homogeneous model

For $s>0$ let $Z(s)=\mathbb E\big[a_0^2\mathbf 1\{\mathfrak D(a_I/a_0)\le s\}\big]$, where $a_I=(a_k)_{k\in I}$ (the other modes are put to $0$ in $\mathfrak D$), and let $\langle\cdot\rangle$ be the mean for the probability density proportional to $a_0^2e^{-a_0^2/2-\sum_I|a_k|^2}\mathbf 1\{\mathfrak D(a_I/a_0)\le D\}$ in the variables $(a_0,a_I)$.

**Lemma N4.** $\mathbb E[W\Phi(a)]=\frac14Z(D)(1+O(K^{-5}))$ and $\mathbb E[W\Phi(a)X_M]=\frac14Z(D)\big(\langle X_I\rangle+O(K^{-5})\big)$.

*Proof.* Given $(a_0,a_I)$, the other modes $k\le M$ are independent Gaussians, and $\mathbb E(z+\xi)^4-6V(z+\xi)^2+3V^2=z^4-6(V-\tau)z^2+3(V-\tau)^2$ for $\xi\sim N(0,\tau)$. So $\mathbb E[X_M|a_0,a_I]=X_I$, and it is enough to compare $W\Phi$ with $\frac14a_0^2\mathbf 1\{\mathfrak D(a_I/a_0)\le D\}$ after multiplication by $Y=1$ or $Y=X_M$.
*Good set* $\mathcal G\cap\{|a_0|\ge K^{-40}\}$: here $|Y|\le CK^{24}$ and $|u_k|\le K^{43}$ for $k\le K^4$, so the modes outside $I$ satisfy $\sum_{k\notin I\text{ even}}\kappa_k|u_k|\le CK^{-37}D$, $\sum_{k\notin I\text{ odd}}k\kappa_k|u_k|\le CK^{-36}\sqrt D$. If $\Phi(a)>0$, then (N2) and Lemma N3 give $\mathfrak D(a_I/a_0)\le(1+\eta)D$ with $\eta=K^{-33}$. If $\mathfrak D(a_I/a_0)\le(1-\eta)D$, then (N4) and the bounds for the other modes give (N2), and Lemma N3(b) gives $\Phi(a)=1$. Also $W=\frac14a_0^2(1+O(K^{C}D^2))$ in both cases. So the difference on the good set is at most $CK^{24}\big(Z((1+\eta)D)-Z((1-\eta)D)+K^CD^2Z((1+\eta)D)\big)$. Substituting $a_k\mapsto\lambda a_k$ on $\mathcal E$ and $a_k\mapsto\sqrt\lambda a_k$ on $\mathcal O$ we see
$$\frac{d\log Z(s)}{d\log s}=2|\mathcal E|+|\mathcal O|-\Big(2\sum_{\mathcal E}+\sum_{\mathcal O}\Big)\mathbb E_s|a_k|^2\le2K, \tag{N7}$$
where $\mathbb E_s$ is the mean for the density above with $s$ in place of $D$. So the difference is at most $CK^{24}\cdot K\eta Z(D)\le K^{-7}Z(D)$.
*Complement:* $a\notin\mathcal G$ contributes $\le e^{-K^3/3}$; $|a_0|<D^8$ contributes $\le e^{-31K^2\log K}$ to the first quantity by (B); $D^8\le|a_0|\le K^{-40}$ contributes $\le K^{-8K}\mathbb E[W\Phi]$ by (C). For the model, $|a_0|\le K^{-40}$ is treated as in (C), with (N4) in place of (N2). And $Z(D)$ has the lower bound (A). $\square$

*Exact law.* In the coordinates $u_k=a_k/a_0$ the density is $|a_0|^{2+2|I|}\exp(-\frac{a_0^2}2(1+2\sum_I|u_k|^2))\mathbf 1\{\mathfrak D(u)\le D\}$. So $\mathcal Q:=a_0^2+2S$, $S:=\sum_I|a_k|^2$, is independent of $u$ and has the $\chi^2$ law with $V=3+2|I|=V_e+V_o$ degrees of freedom:
$$\langle\mathcal Q\rangle=V,\qquad\langle\mathcal Q^2\rangle=V^2+2V. \tag{N8}$$

### 4.6 The modes near the threshold

Let $\mathcal T\subset I$ consist of the $k\in\mathcal E$ with $\kappa_k<K^{10}D$ and the $k\in\mathcal O$ with $\kappa_k<K^{10}\sqrt D$. As $\kappa_k/\kappa_{k+2}\asymp k^2$, $|\mathcal T|\le C$. For $k\in I\setminus\mathcal T$, (N4) gives $|a_k|\le CK^{-9}|a_0|$ on the support of the model law.

**Lemma N5.** $\langle S^2\rangle\le C(1+\varepsilon_KK)^2$ with $\varepsilon_K=C\frac{\log\log K}{\log K}$.

*Proof. Step 1: reduction to volumes.* Let $U=\{u\in\mathbb C^I:\mathfrak D(u)\le D\}$, $U^\circ=\{u\in U:|u_k|\le K^{-2}\ (k\in\mathcal T)\}$. We shall show
$$|U^\circ|\ge e^{-\varepsilon_KK}|U| . \tag{N9}$$
For $|a_0|\le K$ we have $S\le1+\sum_{\mathcal T}|a_k|^2$ on $U$ and $S\le2$ on $U^\circ$. So the probability of $\{S\ge r+1,|a_0|\le K\}$ is at most $e^{-r}|U|/(e^{-2}|U^\circ|)\le e^{2+\varepsilon_KK-r}$ (the factors $|a_0|^{2+2|I|}e^{-a_0^2/2}$ integrate to the same number). For $|a_0|>K$ use $S\le\mathcal Q/2$ and (N8).

*Step 2: coordinates.* Put $x_k=\kappa_ku_k/D$ ($k\in\mathcal E$), $z_k=\kappa_ku_k/\sqrt D$ ($k\in\mathcal O$). Then $U$ becomes $\{(x,z):2x(\phi)+q_z(\phi)\le1\ \forall\phi\}$, where $x(\phi)=\sum_{\mathcal E}2\operatorname{Re}(x_ke^{ik\phi})$ and $q_z$ is $q$ with $y=\sum_{\mathcal O}2\operatorname{Re}(z_ke^{ik\phi})$ etc. For $|u_k|\le K^{-2}$ it is enough that $|x_k|\le K^{-82}$ or $|z_k|\le K^{-82}$. For a continuous function $\beta$ on the circle let
$$A[\beta]=\big|\{x\in\mathbb C^{\mathcal E}:2x(\phi)\le\beta(\phi)\ \forall\phi\}\big| .$$
$A$ is increasing, invariant under rotations of $\beta$ and under addition of a trigonometric polynomial with frequencies in $\pm\mathcal E$, and log-concave (Brunn–Minkowski). $A[t]=t_+^{2|\mathcal E|}A[1]$ for constants $t$, because $x$ has mean $0$. Averaging over rotations, $A[\beta]\le A[\overline\beta]$, $\overline\beta$ the mean of $\beta$. Hence, with $n_e=2|\mathcal E|$,
$$|U|=\int A[1-q_z]\,dz\le A[1]\int(1-\overline{q_z})_+^{n_e}\,dz . \tag{N10}$$

*Step 3: lower bound.* Let $\mathcal T_e,\mathcal T_o$ be the even and odd part of $\mathcal T$, $\mathcal E'=\mathcal E\setminus\mathcal T_e$, and $A'$ the functional $A$ for $\mathcal E'$. Write $q_z=\overline{q_z}+q'+q''$, where $q'$ has the frequencies in $\pm\mathcal E'$ and $q''$ the other nonzero (even) frequencies: those in $\pm\mathcal T_e$ and those beyond $k_e$. If $|x_k|\le K^{-82}$ for $k\in\mathcal T_e$, then the part of $x$ in $\mathcal T_e$ is at most $CK^{-82}$. So for $|z_k|\le K^{-82}$ $(k\in\mathcal T_o)$ the section of $U^\circ$ at $z$ has a volume at least $cK^{-164|\mathcal T_e|}A'[1-\overline{q_z}-\|q''\|_\infty-CK^{-82}]$ (the polynomial $q'$ is removed by a translation). Let $\mathcal Z$ be the set of $z$ with $|z_k|\le K^{-82}$ on $\mathcal T_o$, $\overline{q_z}\le\frac12$, $\|q''\|_\infty\le C_0/\log K$. As $A'[1]\ge cA[1]$ (integrate over $x_k$, $k\in\mathcal T_e$; $|x_k|\le1$ if $2x\le1$, and $A'[\beta]\le A'[\overline\beta]$), we get $|U^\circ|\ge cK^{-C}(1-\frac C{\log K})^{n_e}A[1]\int_{\mathcal Z}(1-\overline{q_z})^{n_e}dz$. By (N10), $|U^\circ|/|U|\ge e^{-CK/\log K}\,\mathbb P^\sharp(\mathcal Z)$, where $\mathbb P^\sharp$ has the density proportional to $(1-\overline{q_z})_+^{n_e}$.

*Step 4: $\mathbb P^\sharp(\mathcal Z)$.* Let $\zeta_k=z_k(2\frac{1+k^2}j+4\delta_k)^{1/2}$, so $\overline{q_z}=|\zeta|^2$ and $k|z_k|\le C|\zeta_k|$, $\delta_k|z_k|\le C|\zeta_k|$. Under $\mathbb P^\sharp$, $\zeta=\sqrt\tau\,G/|G|$ with a standard complex Gaussian vector $G\in\mathbb C^{\mathcal O}$ and an independent $\tau$ with the law Beta$(|\mathcal O|,n_e+1)$, whose mean is less than $\frac13$ by (N5); so $\mathbb P(\tau\le\frac12)\ge\frac13$ by Markov's inequality. Let $\mathcal O^>=\{k\in\mathcal O:k>k_e-k_o\}$. By (N5), $|\mathcal O^>|\le CK/\log K$. With probability at least $cK^{-C}(c/\log^2K)^{|\mathcal O^>|}\ge e^{-CK\log\log K/\log K}$ we have $|G_k|\le K^{-82}$ on $\mathcal T_o$ and $|G_k|\le\frac1{\log K}$ on $\mathcal O^>$. Condition on this. The other $G_k$ are still independent standard Gaussians, so with probability at least $\frac34$, $|G|^2\ge\frac14|\mathcal O|$ and $\sum|G_k|^4\le C|\mathcal O|$; then $|z_k|\le|\zeta_k|\le2|\mathcal O|^{-1/2}|G_k|$. Given the moduli, the phases of the $G_k$ are independent and uniform. The frequencies of $q''$:
– *$m\in\mathcal T_e$.* As $m>k_o$, a difference $k-l$ of elements of $\mathcal O$ cannot be equal to $m$; so the coefficient is $\sum_{k+l=m}c_{kl}z_kz_l$ with $k,l\in\mathcal O$, $|c_{kl}|\le Ckl$. Its mean square over the phases is at most $C\sum_{k+l=m}|\zeta_k|^2|\zeta_l|^2\le C\sum|\zeta_k|^4\le C/K$. So all these coefficients are at most $K^{-1/3}$ with probability $1-o(1)$.
– *$m>k_e$.* Here $k+l=m$ and $k,l\le k_o$ force $k,l>k_e-k_o$, so only $k,l\in\mathcal O^>$ contribute. So this part of $q$ is the projection to the frequencies $|m|>k_e$ of $\frac1jy_>^2+2y_>y_{1>}+\frac1jy_>'^2$, where $y_>$ etc. contain only the frequencies in $\pm\mathcal O^>$. Their coefficients are at most $C|\zeta_k|\le\frac C{\sqrt K\log K}$, so the sum of the squares is at most $C(\log K)^{-3}$. By the Salem–Zygmund inequality $y_>,y_{1>},y'_>$ are at most $C\sqrt{\log K}(\log K)^{-3/2}=\frac C{\log K}$ in the sup norm with probability $1-o(1)$. The projection costs a factor $C\log K$ (Dirichlet kernel). Altogether this part is at most $\frac C{\log K}$.
So $\mathbb P^\sharp(\mathcal Z)\ge e^{-CK\log\log K/\log K}$, which proves (N9). $\square$

### 4.7 Conclusion

On the support of the model law $P_I=a_0+P'$ with $P'^2+R_I^2\le C(S+K^{-10}\mathcal Q)$, because $|\mathcal T|\le C$ and the other modes are at most $CK^{-9}|a_0|$. By (N8) and Lemma N5, in $L^2$ of the model law: $\|\mathcal Q-V\|=\sqrt{2V}$, $\|S\|=o(K)$, $\|a_0P'\|^2\le C\|\mathcal Q\|\,(\|S\|+1)=o(K^2)$. Hence $\|P_I^2-V\|=o(K)$, $\|R_I^2\|=o(K)$, and
$$\langle X_I\rangle=\big\langle(P_I^2+R_I^2)^2-(6V_e+2V_o)P_I^2-(6V_o+2V_e)R_I^2\big\rangle+3V_e^2+3V_o^2+2V_eV_o=-2\big(V_e^2+2V_eV_o-V_o^2\big)+o(K^2).$$
(As a check: $\langle P_I^2+R_I^2\rangle=\langle\mathcal Q\rangle=V$ exactly, because the model law is invariant under rotations $a_k\mapsto e^{ik\alpha}a_k$. So the same computation for the coefficient of $T^2$ gives $0$, as it must.) By (N5), $V_e=K(1+o(1))$, $V_o=\frac K2(1+o(1))$, so $\langle X_I\rangle=-(\frac72+o(1))K^2$. By Lemmas N1 and N4, $\nu_\rho(0)=\frac{Z(D)}{4\pi}(1+o(1))\ge e^{-1.5K^2\log K}$ and $b_\rho=\frac{Z(D)}{96\pi}\big(\langle X_I\rangle+o(1)\big)+O(e^{-10K^2\log K})=-(\frac7{48}+o(1))K^2\nu_\rho(0)$. $\square$

**Remark (a softer variant of 4.6, which still gives some $\rho$).** If only one $\rho$ is wanted, Lemma N5 can be replaced by an average over $D$. Fix $I$ for a window $D\in[D_1,D_1e^L]$, $L=\log^3K$, with the thresholds taken at $D_1$; Lemma N4 holds for all $D$ in the window. By (N7), $\int(2\sum_{\mathcal E}+\sum_{\mathcal O})\mathbb E_s|a_k|^2\,d\log s=(2|\mathcal E|+|\mathcal O|)L-\log\frac{Z(D_1e^L)}{Z(D_1)}$. The lower bound (A) and the upper bound from (N4) for $Z$ agree up to factors $K^{O(K)}$, and only $O(\log^2K)$ modes change their status in the window, so the right side is $O(K\log K)$. Hence for most $D$ in the window (on the logarithmic scale) $\sum_I\mathbb E_D|a_k|^2\le K/\log K$. For such a $D$ go over to the set $I$ that belongs to $D$; the proof of Lemma N4 also works for $Y=|a_k|^2$, so the second moments change by $O(K^{-5})$ only. So $\langle S\rangle\le2K/\log K$, and $S\le\mathcal Q/2$ with (N8) gives $\langle S^2\rangle\le V\langle S\rangle+e^{-cK}=o(K^2)$. Then 4.7 applies. This uses nothing about $q_u$ except the homogeneity and (N4), and it shows $b_\rho<0$ for some $\rho$ in every interval $(2j,2j+\delta)$.

## 5. Numerics (`code_audit_A/`, results in `outputs.txt`)

| File | Test | Result |
|---|---|---|
| `check_modes.py` | (3.2), (3.3), Lemma 3.3(b), Proposition 5.1(b) for three explicit functionals | see 3.1 and 3.4 |
| `palm_b_rho.py` | $\nu_\rho(0)$ and $b_\rho$ in the plane by (N1), $b_\rho=\frac1{24\pi}\mathbb E[W\Phi X_m]$, $2.4\cdot10^7$ samples, $m\le10$ | table below |
| `near_threshold.py` | expansion of the width in Lemma N3(b); simulation of the model law for small $D$ | error of the expansion $8\cdot10^{-4}$, $7\cdot10^{-6}$, $2\cdot10^{-8}$ for $D\approx10^{-2},10^{-3},10^{-4}$; $\langle X\rangle$ in the second table |

Values of $b_\rho$ (statistical error of the last digits in brackets; $m=7$; the values for $m=7,\dots,10$ agree within the errors):

| $\rho$ | 5.0 | 5.2 | 5.5 | 6 | 6.5 | 7 |
|---|---|---|---|---|---|---|
| $10^3\nu_\rho(0)$ | 0.0124 | 0.174 | 0.821 | 2.07 | 2.80 | 3.10 |
| $10^4b_\rho$ | $-0.37(4)$ | $-3.54(12)$ | $-13.3(2)$ | $-29.3(4)$ | $-37.9(4)$ | $-41.3(5)$ |
| $24b_\rho/\nu_\rho(0)$ | $-71$ | $-49$ | $-39$ | $-34$ | $-32$ | $-32$ |

*Test of (N1):* the coefficient of $T^2$ must vanish, that is, $\mathbb E[W\Phi(P^2+R^2-V_e-V_o)]=0$ in the limit $m\to\infty$. The simulation gives $-0.11(10)$, $-0.06(6)$, $-0.04(5)$, $0.00(5)$ for $\rho=5.5,6,6.5,7$ (relative to $\mathbb E[W\Phi]$, $m=7$); without the share of the mode $k=1$ in $V_o$ it would be $2$.

So numerically $b_\rho\ne0$ for these $\rho$ beyond any doubt. The values agree with $b_4/24=-26(6)$, $-41(7)$ $(\times10^{-4})$ for $\rho=6,8$, obtained by a different method in `audit_hostile_C.md`. The regression coefficients of the target at $n=20,40$ are about three times smaller. There is no contradiction: $\mathbb E[N_\rho h_n]$ and $\mathbb Eh_n^2$ are both of the form $n^2(\text{const}\cdot\log n+\text{const})$, and the quotient of their *increments* from $n=20$ to $n=40$ (each divided by $n(n+1)$, with the target's data) gives $b_\rho=-29(13)$, $-48(20)$, $-51(20)$ $(\times10^{-4})$ for $\rho=6,7,10$, in agreement with the table. This is also a test of the constant in Theorem 1(b).

Model law of 4.5 for small $D$ (statistical errors about 1 per cent). $V_e$, $V_o$ are here the effective numbers $1+2\sum(1-\langle|a_k|^2\rangle)$ over even $k$ and $2+2\sum(1-\langle|a_k|^2\rangle)$ over odd $k\ge3$:

| $D=\rho-2j$ | $10^{-1}$ | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-12}$ |
|---|---|---|---|---|---|---|---|
| $V_e$, $V_o$ | 5.0, 4.2 | 6.6, 5.4 | 7.5, 6.0 | 9.0, 6.8 | 11.0, 8.1 | 13.0, 9.7 | 16.9, 11.9 |
| $\langle X\rangle=24b_\rho/\nu_\rho(0)$ | $-77$ | $-144$ | $-190$ | $-279$ | $-431$ | $-609$ | $-1042$ |
| $-2(V_e^2+2V_eV_o-V_o^2)$ | $-97$ | $-172$ | $-221$ | $-312$ | $-465$ | $-652$ | $-1095$ |

At every $D$ at most two or three modes are neither frozen nor free, and $\langle|a_k|^2\rangle\le1.01$ for all $k$. For $\rho=5.0$, $5.2$ the model gives $-64$, $-41$ (its error is of relative order $D$), the direct computation $-71(8)$, $-49(2)$. This supports Proposition N. (The ratio $V_o/V_e$ tends to $\frac12$ only logarithmically.)

## 6. Literature and novelty

*Checked in the sources:* Marinucci–Wigman, arXiv:1209.1841 (Theorem 1.1, Lemmas 3.2, 3.3, Proposition 3.4: variance $\sim576\,n^{-2}\log n$ of $\int H_4(f_n)$, CLT with rate $O(1/\log n)$ in total variation); Marinucci–Rossi–Wigman 2020 and Cammarota–Marinucci 2022 (abstracts: $L^2$-equivalence of the nodal length, resp. full asymptotic correlation of the number of critical points, with $\int H_4(f_n)$, and the CLT); Gass, arXiv:2501.07356v3 (local functionals of finitely many derivatives at a point; no components); Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076 (the second chaos vanishes for invariant 0-homogeneous functionals, including component counts and Betti numbers; no variance asymptotics for them; this covers the argument for $J_2N=0$ and is cited in the target); Gass–Peccati–Stecconi, arXiv:2606.07842v3 (observables dominated by the second chaos; nodal domains only in a remark on pictures); Grotto, arXiv:2606.06489; Maini, arXiv:2610.37113; Stecconi–Todino, arXiv:2607.09946v3 (nodal volume). Nourdin–Peccati–Rossi 2019 treat the nodal length and the phase singularities of the plane wave, Todino 2020 the nodal length of random spherical harmonics in shrinking domains; Cammarota–Marinucci–Wigman 2016 and Cammarota–Marinucci 2018 the Euler characteristic of excursion sets, which is dominated by the second chaos at generic levels; Beliaev–McAuley–Muirhead (Ann. Probab. 52 (2024), no. 3, 882–922) need integrable correlations; Nazarov–Sodin 2020 has $\operatorname{Var}N(f_n)\ge cn^\sigma$ for all components. Eighteen arXiv queries (nodal components, nodal domains, variance, central limit theorem, chaos, trispectrum, random waves, local functionals, long-range dependence), 22 December 2026: no variance asymptotics and no limit theorem for a number of nodal components of random waves or random spherical harmonics, local or global.

*Verdict.* Theorem 1 is new as far as I can tell. The scheme (the second chaos vanishes, the fourth one is asymptotically a multiple of $\int H_4(f_n)$) is that of the results on nodal length and critical points; what is new is that it works for a functional that is not a function of finitely many derivatives at a point, with the sharp error $O(n^2)$. The tools for this, the recurrences for the correlations of the modes and the telescoping over the number of modes, are simple and seem to be new as well. Proposition N is new.

## 7. Which part of N088 is answered

N088 asks for the number $N(f_n)$ of *all* components: (a) $\operatorname{Var}N(f_n)\sim bn^2$, (b) asymptotic normality. **Neither is answered.** The theorem settles the local version, components of diameter $\le\rho/n$ with $\rho$ fixed: the analogue of (b) is true and the analogue of (a) is false whenever $b_\rho\ne0$, because the variance is then of the order $n^2\log n$. The constants depend on $\rho$, and the number of the other components (at most $Cn^2/\rho$, with fluctuations that are not controlled) is not small compared with $n\sqrt{\log n}$. So one cannot let $\rho\to\infty$. The status of N088 stays "open", with a partial result.

*Relation to what is on the sheets now* (state of 01:46 PT): N088 and N096 have $c_\rho n^2\le\operatorname{Var}N_\rho(f_n)\le C_\rho n^2\log n$ (Theorem C of `targets/nodal-variance-lower`), and N096 says "We do not decide here whether the logarithm is needed". Together with Theorem 1: the exact order is $n^2\log n$ if $b_\rho\ne0$ and $n^2$ if $b_\rho=0$. With Proposition N the logarithm is needed for $\rho$ slightly above $2j$. Nothing is claimed for the plane (N225).

## 8. Wording that I accept

(The LaTeX text was compiled in a scratch copy of the sheet: no overfull line, no undefined reference.)

**N088.** In the paragraph "Bounds for the variance" replace the text from "Let $\rho>2j$, where …" to "… is true up to at most a factor $\log n$." by "For the components of diameter $O(1/n)$ see the theorem below." and add after this paragraph:

```latex
\medskip\noindent\textbf{Theorem (components of bounded size).} Let $j=2.404\ldots$ be the first positive zero of $J_0$, let $\rho>2j$ be fixed,
and let $N_\rho(f_n)$ be the number of components of $\{f_n=0\}$ of diameter at most $\rho/n$. (For $\rho<2j$ and large $n$ there are no such
components.) Put $h_n=n(n+1)\int_{\mathbb S^2}(f_n^4-6f_n^2+3)\,d\sigma$. Let $g$ be the random plane wave (covariance $J_0(|x-y|)$), $\varphi$ an
independent uniform phase, and $\nu_\rho(T)$ the mean number per unit area of the components of diameter at most $\rho$ of the zero set of
$g(y)+T\cos(y_1+\varphi)$. Then the limit $b_\rho=\frac83\lim_{T\to0}T^{-4}(\nu_\rho(T)-\nu_\rho(0))$ exists, and for all $n\ge2$
\[
N_\rho(f_n)=\E N_\rho(f_n)+b_\rho h_n+R_n,\quad \E R_n^2\le C_\rho n^2,\qquad
\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O_\rho(n^2).
\]
If $b_\rho\ne0$, then $N_\rho(f_n)$ is asymptotically normal as $n\to\infty$; the Wasserstein distance of the normalized variable to the
normal law is $O_\rho((\log n)^{-1/2})$ for $n\ge n_1(\rho)$.

\noindent So, if $b_\rho\ne0$, the analogue of (b) holds for the components of size $O(1/n)$, while the analogue of (a) fails by a factor $\log n$.
In all cases $\operatorname{Var}N_\rho(f_n)\ge c_\rho n^2$ for large $n$ (problem N096).
%%% VERSION 1 (as long as Proposition N has no second reader):
That $b_\rho\ne0$ is not proved; in simulations of the random plane wave $b_\rho<0$ for all $\rho$ that were tested, for instance
$b_{5.5}\approx-1.3\cdot10^{-3}$, $b_6\approx-2.9\cdot10^{-3}$, $b_7\approx-4.1\cdot10^{-3}$.
%%% VERSION 2 (after a positive check of Proposition N):
Moreover $b_\rho<0$ for all $\rho$ in an interval $(2j,2j+\delta)$, so for these $\rho$ the variance has the exact order $n^2\log n$ and the
central limit theorem holds. In simulations of the random plane wave $b_\rho<0$ also for the larger $\rho$ that were tested, for instance
$b_{5.5}\approx-1.3\cdot10^{-3}$, $b_6\approx-2.9\cdot10^{-3}$, $b_7\approx-4.1\cdot10^{-3}$.
%%% END
Nothing follows for the number $N(f_n)$ of all components: the constants depend on $\rho$, and the large components are not controlled.

\noindent\emph{Proof in brief.} $N_\rho(f_n)$ is the integral of a bounded local functional. Expand $f_n$ at a point in Fourier--Bessel type
modes $a_k$. The conditional mean of the functional given the modes with $|k|\le K$ has chaos components of order $q$ with correlations at most
$(CK/\sqrt D)^q$ at distance $D/n$, and the dependence on the higher modes is exponentially small in $K$. Summation over $K=1,2,4,\dots$ shows
that the orders $q\ge6$ contribute $O(n^2)$ to the variance. The order $2$ and the odd orders vanish by invariance. At distance $D/n$ the
correlation of $a_k$ and $a_l$ depends, up to $O(D^{-3/2})$, only on $k-l$ modulo $4$; so the component of order $4$ is $b_\rho h_n+O(n)$ in
$L^2$, and $h_n$ satisfies a central limit theorem \cite{MW14}.
%%% only with VERSION 2:
For $\rho$ close to $2j$ a component of diameter at most $\rho$ is almost a circle (Faber--Krahn), so about $K_\rho$ modes at its centre are
forced to be small, where $K_\rho\to\infty$ as $\rho\to2j$; this gives $b_\rho\sim-\frac7{48}K_\rho^2\,\nu_\rho(0)<0$.
%%% END

\noindent\emph{Credit.} The variance and the central limit theorem for $h_n$ are due to Marinucci and Wigman \cite{MW14}. That a geometric
functional of $f_n$ is asymptotically a multiple of $h_n$ was known for the nodal length \cite{MRW20} and for the number of critical points
\cite{CM22}; the vanishing of the second chaos for invariant functionals is in \cite{GMPPS25}. The theorem is new as far as we can tell.
```

**N096**, idea of the proof of Theorem 2, upper bound: replace "We do not decide here whether the logarithm is needed." by "More precisely, $\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O_\rho(n^2)$ with an explicit constant $b_\rho$ (problem N088)." With Proposition N add: "$b_\rho\ne0$ if $\rho$ is slightly larger than $2j$."

References to add: `MW14` D. Marinucci, I. Wigman, *On nonlinear functionals of random spherical eigenfunctions*, Comm. Math. Phys. 327 (2014), no. 3, 849–872, arXiv:1209.1841. `MRW20` D. Marinucci, M. Rossi, I. Wigman, *The asymptotic equivalence of the sample trispectrum and the nodal length for random spherical harmonics*, Ann. Inst. Henri Poincaré Probab. Stat. 56 (2020), no. 1, 374–390, arXiv:1705.05747. `CM22` V. Cammarota, D. Marinucci, *On the correlation of critical points and angular trispectrum for random spherical harmonics*, J. Theoret. Probab. 35 (2022), no. 4, 2269–2303, arXiv:1907.05810. `GMPPS25` L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, *Universal cancellations in uniform random waves*, arXiv:2512.17076 (2025). In `BMM24` add "52, no. 3, 882–922".

The first sentence of "Our progress" ("No progress on (a) and (b) themselves.") stays correct.

## 9. Times

Start 01:00 PT; final version 02:20 PT. No git command that writes was used.
