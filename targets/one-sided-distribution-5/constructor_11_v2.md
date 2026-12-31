Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_11.md`, md5 3562d0d04cabade42d543139051c8050, with the corrections F4, F5, F6, F7 (b), (c) of the hostile audit (`audit_hostile_811.md`). The audited version is kept unchanged.)*

# N130: near a cut-and-project set the bound holds up to logarithms, for arbitrary clusters and arbitrary distribution of the mass

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, eleventh text. It combines `constructor_10.md` = [C10] (cut-and-project sets) with `constructor_9.md` = [C9] (full cells). [C6] = `constructor_6.md`, [C3] = `constructor_3.md` (audited: valid).

**Status: Theorem Y1 and Corollary Y2 PROVED (Sections 2-4). State of the checks: `AUDIT.md`, Section 11.**
New compared with [C10]: cells may be full; only the mass of the dyadic blocks counts. New tool: a Remez inequality for polynomials on boxes of a lattice (Lemma 1).

## 1. Claims

Notation, the lattices Gamma, Gamma* in R x R^r, the windows W_1, W_2, the sets Lambda_1, Lambda_2 and lambda_0 are those of [C10], Section 1 (r >= 1; g = (x_g,z_g); g -> x_g is injective on Gamma and on Gamma*).

> **Theorem Y1.** Let sigma >= 1 and let Gamma, W_1, W_2 be given. There are c > 0, C (depending on sigma, Gamma, W_1, W_2), and for every sufficiently large M a number r_*(M) >= M^4, such that the following holds. Let r_0 >= r_*(M), let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2 X <= e^{M/200}, and suppose that
> 1. dist(x, Lambda_1) <= sigma M/|x| for x in E, and dist(x, Lambda_2) <= sigma M/|x| for x in Sigma, if |x| >= r_0;
> 2. |E cap [-2D,-D]| <= cM and |Sigma cap [-2D,-D]| <= cM for all D >= r_0.
>
> Then there are R <= C r_0 and a smooth function a (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/17 with (E cap (-2R,0), Sigma cap (-2R,0)).

> **Corollary Y2.** Let sigma, Gamma, W_1, W_2 be as above, with log r_*(M) <= M^{1/2} for all large M. Let f in L^2(R), f not 0, ||f|| <= 1. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0), log_2 X <= e^{M/200}, for which f has the level M and 1. holds with r_0 = r_*(M), we have
>   (1+|E|)(1+|Sigma|) >= M/(log^5 M log r_*(M)).
> In particular the bound is M/log^7 M if r_*(M) is at most a power of M.

*Meaning.* For sets near a lattice ([C9]) or near a cut-and-project set with fixed compact windows the bound wanted in N130 holds up to logarithms, whatever the clusters and the distribution of the mass are. For r >= 1 even condition 2. can be dropped (Theorem T1 in `audit_hostile_811.md`, Section 3.3; hostile auditor, read by the integrator): a function of the internal variable and its Fourier transform cannot both live on fixed compact sets when M -> infinity. Combs over a quasicrystal with a Gaussian window are near sets of this kind only for windows of the radius about (M/pi)^{1/2}; they are not covered.
*The condition on X.* It says that the norms of f and f^ on (-infinity,-X) are at most e^{-M}, where X is at most doubly exponential in M; heavier tails are not covered by the proofs below. The condition can be dropped: `audit_hostile_811.md`, Section 8.3 and Theorem T1 in Section 3.3 (hostile auditor; read by the integrator). r_*(M) comes only from the equidistribution of Gamma in long boxes, see (2.2) and (3.1) of [C10]. It is a power of M if the forms are badly approximable in a power sense, for example (by Schmidt's subspace theorem) if a basis of Gamma has algebraic entries [this remark is not used].

## 2. Two lemmas on lattices

$C_r,c_r>0$ depend only on $r$ and may change from line to line.

**Lemma 1 (Remez inequality on a box of integers).** *Let $p\ge1$, $N_0,\dots,N_r\ge\max(p^2,6p)$, $\mathfrak B=\prod_i\{0,1,\dots,N_i-1\}$, $\mathcal G\subset\mathfrak B$ with $\#(\mathfrak B\setminus\mathcal G)\le2^{-r-1}\#\mathfrak B$, $\Theta\ge1$, $m\in\mathbb Z^{r+1}$ with $|m_i|\le\Theta N_i$. There are numbers $\tau(n)$, $n\in\mathcal G$, with $|\tau(n)|\le\frac{(C\Theta)^{(r+1)p}}{\#\mathfrak B}$, $C$ absolute, such that $P(m)=\sum_{n\in\mathcal G}\tau(n)P(n)$ for all polynomials $P$ on $\mathbb R^{r+1}$ that have a degree $<p$ in each variable.*

*Proof.* Induction on the number of the variables. *One variable* ($r=0$): $\#\mathcal G\ge\frac12N_0$. Let $z_1<\dots<z_g$ be the elements of $\mathcal G$, $q=\lfloor\frac gp\rfloor\ge\frac{N_0}{3p}$, $x_j^t=z_{(j-1)q+t}$. As in [C9], Proposition 1, $|x_i^t-x_j^t|\ge|i-j|q$ and $|m_0-x_j^t|\le2\Theta N_0$, so the Lagrange polynomials satisfy $\sum_j|\ell_j^t(m_0)|\le\frac{(2\cdot2\Theta N_0/q)^{p-1}}{(p-1)!}\le(C\Theta)^p$.
Average over $1\le t\le q$: $|\tau|\le\frac{(C\Theta)^p}q\le\frac{(C\Theta)^p}{N_0}$ with a larger $C$.
*Induction step.* Write $n=(n',n_r)$. Let $\mathcal G'$ be the set of the $n'$ for which at least $\frac12N_r$ of the points $(n',n_r)$ belong to $\mathcal G$. The proportion of the other $n'$ is at most $2\cdot2^{-r-1}=2^{-r}$. For $n'\in\mathcal G'$ the case of one variable gives $P(n',m_r)=\sum_{n_r}\tau_{n'}(n_r)P(n',n_r)$ with $(n',n_r)\in\mathcal G$. By the induction hypothesis $P(m',m_r)=\sum_{n'\in\mathcal G'}\tau'(n')P(n',m_r)$. Multiply. ∎

**Lemma 2 (boxes of $\Gamma$).** *Let $\eta_1\in(0,1]$. There is $c_1>0$ (depending on $\eta_1,\Gamma,W_1$), and for every $p$ there is $D_*(p)$ such that for $D\ge D_*(p)$ and every $g_0\in\Gamma$ with $z_{g_0}\in W_1$ there are $h_0\in\Gamma$, a basis $e_0,\dots,e_r$ of $\Gamma$ and integers $N_i\ge p^2$ with*
$$\mathfrak B(g_0)=\Bigl\{h_0+\sum n_ie_i:0\le n_i<N_i\Bigr\}\subset\{g\in\Gamma:z_g\in W_1,\ x_{g_0}-\eta_1D\le x_g\le x_{g_0}\},\tag{2.1}$$
*$\prod N_i\ge c_1D$, and $g_0=h_0+\sum m_ie_i$ with $|m_i|\le C_rN_i$.*

*Proof.* Let $\mathfrak K=[-\eta_1D,0]\times(W_1-z_{g_0})$, a convex body that contains 0. By John's theorem there are a centre $\mathbf c$ and an ellipsoid $\mathfrak E$ symmetric about 0 with $\mathbf c+\mathfrak E\subset\mathfrak K\subset\mathbf c+(r+1)\mathfrak E$; $\mathfrak E$ does not depend on $g_0$. Let $\|\cdot\|$ be the norm with the unit ball $\mathfrak E$ and $\mu_0\le\dots\le\mu_r$ the successive minima of $\mathfrak E$ for $\Gamma$. There is a basis $e_0,\dots,e_r$ of $\Gamma$ with $\|e_i\|\le C_r\mu_i$ and
$|m_i|\le\frac{C_r}{\mu_i}\|\sum m_je_j\|$ for all integers $m_j$ (a reduced basis; standard in the geometry of numbers). By Minkowski's second theorem $\prod\mu_i\le C_r\frac{\operatorname{covol}\Gamma}{|\mathfrak E|}\le\frac{C}{D}$.
Let $N_i=\lfloor\frac{c_r}{\mu_i}\rfloor$ with a small $c_r$, and let $h_0\in\Gamma$ with $\|h_0+\frac12\sum N_ie_i-\mathbf c-g_0\|\le\sum\|e_i\|$. If all $\mu_i$ are small, all points of $\mathfrak B(g_0)$ have a distance $\le1$ from $\mathbf c+g_0$ in this norm; this is (2.1). Moreover $\|g_0-h_0\|\le r+3$, so $|m_i|\le\frac{C_r}{\mu_i}\le C_rN_i$, and $\prod N_i\ge c_1D$.
It remains to see that $\mu_r\to0$ for $D\to\infty$. (2.2) Let $\epsilon>0$. There are infinitely many $g\in\Gamma$ with $|z_g|\le\epsilon$. They span $\mathbb R^{1+r}$: otherwise there were $g'\in\Gamma^*$, $g'\ne0$, with $\langle g,g'\rangle=0$ for all of them, hence $|x_g||x_{g'}|=|z_g\cdot z_{g'}|\le\epsilon|z_{g'}|$; as $x_{g'}\ne0$, all $x_g$ would be bounded, and there were only finitely many. For given $\epsilon'>0$ choose $\epsilon$ small and $r+1$ linearly independent $g$ of this kind; for large $D$ they lie in $\epsilon'\mathfrak E$. ∎

## 3. Full cells

(In both applications of this section in Section 4 the sets $\mathcal H_D,\mathcal Q_D$ and the numbers $\eta_1,c_*$ are taken with $2\sigma$ in place of $\sigma$.)
Constants. $\delta',S_1,k,n,\Lambda',C_3,c_*(\sigma),\varrho_2$ as in [C10], Section 2. Let $A_r\ge1$ depend only on $r$ and be so large that the bound in Lemma 1 with the $C_r$ of Lemma 2 for $\Theta$ is $\frac{e^{A_rp}}{\#\mathfrak B}$. Let
$$\epsilon_1=\frac{10^{-4}}{A_r},\quad p=\lceil\epsilon_1M\rceil,\quad T_0=4+2A_r+\epsilon_1^{-1},\quad\eta_1=\eta_1(\sigma)=\frac{\epsilon_1e^{-T_0}}{10^5\sigma^2},\quad\gamma_1=2^{-r-1}c_1 ,$$
$c_1$ from Lemma 2 for this $\eta_1$ (the smaller one of the two values for $(\Gamma,W_1)$ and $(\Gamma^*,W_2)$). $r_*(M)$ is the maximum of the number in [C10] and of $D_*(p)$, for both schemes. $\mathcal J_D=\{g\in\Gamma:z_g\in W_1,-4D\le x_g\le-\frac D2\}$; $\mathcal Q_D$ is the set of the $g\in\mathcal J_D$ with $|G_g|\le\frac{c_*M}D$, $\mathcal H_D=\mathcal J_D\setminus\mathcal Q_D$ (full cells). Proposition 3 of [C10] and the proof of Proposition 5 of [C6] use only 1. for the $g\in\mathcal Q_D$; so
$$\sum_{D\ge4r_0}\ \sum_{g\in\mathcal Q_D}\|X_Da_E(g,\cdot)\|^2_{L^2(-1,\infty)}\le e^{-1.5M}.\tag{3.1}$$

**Proposition 3.** *Let 1. hold, $D_0\ge2600\sigma r_0$ a power of 2, and $\#\mathcal H_D\le\gamma_1D$ for all $D\ge D_0$. For $D\ge D_0$ and $g_0\in\mathcal H_D$, $-2D<x_{g_0}\le-D$, there are functions $L_{g_0}$ with lags $|u|\le\frac{S_1}D$ such that*
$$\text{(a)}\ \sum_D\sum_{g_0}\|L_{g_0}\|^2\le e^{3A_rp},\qquad\text{(b)}\ \sum_D\sum_{g_0}\|a_E(g_0,\cdot)-L_{g_0}\|^2_{L^2(-1,\infty)}\le e^{-1.2M}.$$

*Proof.* Let $\mathfrak B=\mathfrak B(g_0)$ and $\mathcal G=\mathfrak B\setminus\mathcal H_D$. $\mathfrak B\subset\mathcal J_D$ by (2.1), and $\#(\mathfrak B\setminus\mathcal G)\le\gamma_1D\le2^{-r-1}\#\mathfrak B$. Let $\tau$ be the numbers of Lemma 1 for the point $g_0$, in the coordinates $n_i$, and $L_{g_0}=\sum_{g\in\mathcal G}\tau(g)(a_E-X_Da_E)(g,\cdot)$. For functions $\zeta_g\in L^2$
$$\sum_{g_0}\Bigl\|\sum_{g\in\mathcal G}\tau(g)\zeta_g\Bigr\|^2\le\sum_{g_0}\sum_{\mathcal G}|\tau|^2\sum_{g\in\mathcal Q_D}\|\zeta_g\|^2\le\#\mathcal J_D\,\frac{e^{2A_rp}}{c_1D}\sum_{g\in\mathcal Q_D}\|\zeta_g\|^2\le Ce^{2A_rp}\sum_{g\in\mathcal Q_D}\|\zeta_g\|^2 .\tag{3.2}$$
This gives (a). For (b) let $y\ge Y_4=\frac D{1300\sigma}\ge2r_0$, and let $H_y$ be as in Lemma 1 of [C10]. For $\xi=x_{g'}+v$ in its support and $g\in\mathfrak B$ we have by (1.1) of [C10] $e(x_g\xi)=e(x_{g_0}\xi)\,e(\omega_\xi(g-g_0))$ with the linear form $\omega_\xi(h)=x_hv-z_h\cdot z_{g'}$, and
$$2\pi|\omega_\xi(g-g_0)|\le2\pi\Bigl(\eta_1D\,\frac{2\sigma M}{Y_4}+\varrho_2\operatorname{diam}W_1\Bigr)\le2\pi\cdot2600\,\sigma^2\eta_1M+C\le pe^{-T_0}$$
for large $M$. So $\int H_y(\xi)e(x_g\xi)d\xi$ differs from a polynomial $P_y$ in $g-g_0$ of total degree $<p$ by at most $2e^{-(T_0-1)p}\|H_y\|_{L^1}$, and without error for $g=g_0$. In the coordinates $n_i$ it is a polynomial of degree $<p$ in each variable, so Lemma 1 gives $P_y(g_0)=\sum_{\mathcal G}\tau(g)P_y(g)$. As $\sum_{\mathcal G}|\tau|\le e^{A_rp}$,
$$\Bigl|a(g_0,y)-\sum_{\mathcal G}\tau(g)a(g,y)\Bigr|\le\Bigl|\rho(g_0,y)-\sum_{\mathcal G}\tau(g)\rho(g,y)\Bigr|+2e^{A_rp-(T_0-1)p}\|H_y\|_{L^1} .$$
The square of the last term, summed over the at most $CD$ points $g_0$ and integrated over $y\ge Y_4$, is at most $C_M\,e^{2A_rp-2(T_0-1)p}\le C_Me^{-2M}$ by $\|H_y\|_{L^1}^2\le\frac{C_M}{Y_4}\|H_y\|^2$ and $(T_0-1)p\ge M+2A_rp$. There are at most $\log_2X+C\le e^{M/90}$ numbers $D$ with $\mathcal H_D\ne\emptyset$. From here on the proof is that of Proposition 1(b) in [C9], with (3.1), (3.2) in place of (2.1), (2.2) there, and $e^{3A_rp}$ in place of $e^{5p}$; note $3A_rp\le3\cdot10^{-4}M+3A_r$. ∎

## 4. End of the proofs

*Proof of Theorem Y1.* This is the proof of Theorem Z in [C9], Sections 3 and 4, with the points $x_g$, $z_g\in W_1$, in place of $-\nu$, Proposition 3 in place of Proposition 1 there, and with the changes for the cells of $\Lambda_1$ (disjoint intervals with distances $\ge\frac{\lambda_0}2$, almost orthogonality, the boundary point $P$ in place of $-D_0+\frac12$) described in `constructor_10_v2.md`, Section 4. The constants: let $D_0$ be the least power of 2 with $D_0\ge5200\sigma r_0$. In both applications of Proposition 3 the constants for $2\sigma$ in place of $\sigma$ are used (1. for $\sigma$ implies 1. for $2\sigma$), and $c=\frac1{100}c_*(2\sigma)\gamma_1$. By 2. $\#\mathcal H_D\cdot\frac{c_*(2\sigma)M}D\le5cM$, so $\#\mathcal H_D\le\gamma_1D$ for $D\ge D_0$; for the second application, to $(\Sigma,E')$ with $M_1=0.58M$, $2\sigma$ and the scheme $(\Gamma^*,W_2;\Gamma,W_1)$, the number of full cells is at most $\frac{5c}{0.58\,c_*(2\sigma)}D\le\gamma_1D$.
As in [C9], (4.1), $f=e^{B}f_2+g+G$ with $B\le4A_rp\le0.0005M$, where $f_2$ has the norm $\le1$ and the level $m=\frac M3$ with sets $E',\Sigma'$ that satisfy $NL(m,R)$, $R=4D_0$, $\hat g$ is small on $(-\infty,\frac12)$ and $G$ is small on $(-\infty,\frac12)$. Steps 3-5 of [C9], Section 4, do not use the base and give the theorem. ∎

*Proof of Corollary Y2.* Suppose that for a sequence $M\to\infty$ the product is smaller than $\frac M{\log^5M\log r_*(M)}$. Then $|E|,|\Sigma|\le cM$, and Theorem Y1 with $r_0=r_*(M)$ gives $F_M\to f$ with the level $M'=\frac M{17}$ and sets $E_0,\Sigma_0\subset(-2R,0)$, $R\le Cr_*(M)$. Now use Theorem 1 of `one-sided-distribution-3`, condition (T1), as in `constructor_7.md`, Section 9, with $a_1=1+|E_0|$, $b_1=|\Sigma_0|+\log M$, $J=6+2\log_2r_*(M)$: $J\log(2+M')\le CM^{1/2}\log M\le c_0M'$, and
$J\,a_1b_1\log^2(2+M')\le C\log r_*(M)\cdot\frac{M(1+\log M)}{\log^5M\log r_*(M)}\log^2M\le\frac{CM}{\log^2M}\le c_0M'$. Moreover $b_1\to\infty$ and $\frac{M'}{b_1}\to\infty$. So $f=0$, a contradiction. ∎

## 5. Claim ledger, points for an auditor

| Claim | Status |
|---|---|
| Lemmas 1, 2 | [proved]; Lemma 2 uses John's theorem, Minkowski's second theorem and the existence of a reduced basis |
| Proposition 3 | [proved] from Lemmas 1, 2, Lemma 1 and Proposition 3 of [C10] and Section 2 of [C9] |
| Theorem Y1 | [proved] from Proposition 3 and the proofs in [C9], [C10] |
| Corollary Y2 | [proved] from Theorem Y1 and Theorem 1 of `one-sided-distribution-3` (hence N134) |

Points to check first: (i) Lemma 1, the proportions in the induction. (ii) Lemma 2: the reduced basis and $\mu_r\to0$; the ellipsoid does not depend on $g_0$. (iii) (3.2): the sum over all full cells $g_0$. (iv) The order of the constants: $A_r$, $\epsilon_1$, $T_0$, $\eta_1$, $c_1$, $\gamma_1$, $c$; $M$ large depending on $\Gamma,W_1,W_2$.

*Novelty.* No literature search was made for this text, so I claim no novelty.
