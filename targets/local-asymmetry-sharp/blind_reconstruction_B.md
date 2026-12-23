Curated by Paata Ivanisvili

# Blind reconstruction B (target `local-asymmetry-sharp`): claims B1–B4 of `blind_statements_B.md`

**Independence note.** Level 1. Repository files opened: `targets/ROLES.md`, `blind_statements_B.md`, `constructor_A.md`, the sheets N081 and N083 (`problem.tex`). Papers opened (text in /tmp, for hypotheses and numbering): Nazarov–Polterovich–Sodin (NPS), arXiv:math/0402412v2; Nazarov–Sodin (NS04),
arXiv:math/0410341; for B4 also the texts listed in §5. *Not opened:* `audit_hostile_A.md`, `audit_hostile_B.md`, `blind_statements_A.md`, `blind_reconstruction_A.md`, `AUDIT.md`, `code_audit_*`, `code_blind_A`, `STATE.md`, `PROGRESS.md`, any other folder of `targets/` (including `quasisymmetry-scale/`, which was allowed but not needed), the git
history. A directory listing showed file names only. The sheet N081 contains a four-line summary of a "second proof" of its theorem; the routes to B1 and B3 below were fixed before the sheets were opened and do not use it. The literature search for B4 started after the proofs of B1–B3 had been found; the paper of Balister et al. (§5.1) was found after §§4.1–4.3 had been saved.

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| **B1** measurable coefficients in the plane, order $1/\log(3+\beta)$ | **VALID** (complete proof; it gives every sector, not only the half plane) | §2 |
| **B2** small zero-order term | **VALID** (deduced from B1; the symmetry of $A$ is not needed) | §3 |
| **B3** $\log^2$ on larger discs | **VALID** (complete proof from Steps 1–4 of `constructor_A.md` §7) | §4 |
| **B4** literature | **VALID, with one addition**: B1–B3 were not found in print, but the geometric lemma behind the $\log^2$ in B3 is known on the square grid (energy of "optimal channel networks", Balister et al., PNAS 2018, Theorem 4) and must be cited | §5 |

**The routes in short.**
*B1.* No area is transported globally by a quasiconformal map. Growth is measured by the largest doubling exponent $\mathcal N(r)$ over all discs well inside $\{|z|<r\}$; this is monotone in $r$ by definition. If $\mathcal N$ at most doubles between $t$ and $R$, then on every circle $|z|=r\in(t,R)$ the argument of
the quasiregular map $w$ increases by at least $c\,\mathcal N(R)$ along some arc. A local estimate (Lemma 2.6) says that this increase, as far as it takes place in the sector, costs area *linearly*. The quasiconformal change of variables is used only inside single small discs, where it turns $1/\log(1/x)$ into
$(1/\log(1/x))^K$; this is still $\ge cx$, so nothing is lost when the discs are added up.
*B3.* The growth steps of `constructor_A.md` make the wavelength cells into a forest (each cell points to a cell with larger growth exponent). With $f(Q)$ the number of cells below $Q$, duality (Cauchy–Schwarz) gives $\sum\mathsf a_Q\ge c(\sum\sqrt{f(Q)})^2/(K^2\log\lambda)$, and a purely geometric lemma shows
$\sum\sqrt{f(Q)}\ge cK^2\log K$ for *every* such forest.

---

## 1. Conventions and imported facts

$D(x,r)$ is the open disc, $\mathbb D=D(0,1)$, $M_h(x,r)=\max_{|z-x|\le r}|h|$, $M_h(r)=M_h(0,r)$, $|E|$ is Lebesgue measure. $C,c>0$ are constants that may change; an index lists what they depend on. For $w\neq0$, "$|\arg w|<\gamma$" means that some value of the argument lies in $(-\gamma,\gamma)$.
For a function $w$ on a plane domain, $E_\gamma=E_\gamma(w)=\{w\ne0,\ |\arg w|<\gamma\}$. A map $w\in W^{1,2}_{loc}(U)$, continuous, is *$K$-quasiregular* if $|Dw|^2\le KJ_w$ a.e. (operator norm); a $K$-quasiconformal (qc) map is an injective one, considered as a homeomorphism onto its image.

- **(Q1) Factorization.** If $U$ is a disc with centre $x$ and $w$ is $K$-quasiregular in $U$, there are a $K$-qc homeomorphism $\chi:U\to\mathbb D$ onto, $\chi(x)=0$, and a holomorphic $G$ on $\mathbb D$ with $w=G\circ\chi$. (Measurable Riemann mapping theorem for the Beltrami coefficient of $w$, extended by $0$; Stoilow
  factorization; Riemann mapping theorem.) So a nonconstant $w$ is open and discrete, has isolated zeros with multiplicities, and preserves orientation.
- **(Q2) Mori's theorem.** If $\chi:\mathbb D\to\mathbb D$ is $K$-qc and onto with $\chi(0)=0$, then $|\chi(z)-\chi(z')|\le16|z-z'|^{1/K}$. The inverse is also $K$-qc and satisfies the same bound; in particular $\chi$ extends to a homeomorphism of $\overline{\mathbb D}$, and $|\chi(z)|\ge(|z|/16)^K$.
- **(Q3)** A $K$-qc $\chi$ satisfies $\int_Eg(\chi)J_\chi\,dA=\int_{\chi(E)}g\,dA$ for Borel $g\ge0$ and measurable $E$ (Lusin's condition (N) and a.e. differentiability).
- **(Q4) Area distortion** (Astala; for our purpose any exponent would do, so Bojarski's theorem is enough). For $\chi$ as in (Q2): $|\chi(E)|\le C_K|E|^{1/K}$ for measurable $E\subset\mathbb D$.
- **(Q5) Koebe.** If $\psi$ is conformal on $\mathbb D$, then $\psi(\mathbb D)\supset D(\psi(0),\frac14|\psi'(0)|)$ and $|\psi'(0)|\frac{|\xi|}{(1+|\xi|)^2}\le|\psi(\xi)-\psi(0)|\le|\psi'(0)|\frac{|\xi|}{(1-|\xi|)^2}$.
- **(H)** From `constructor_A.md` §4 (allowed as proved; own short proofs, with some absolute constant in place of $160$, are in the Appendix). For a holomorphic $f\not\equiv0$ near $\{|\xi|\le r\}$ without zeros on $|\xi|=r$ write $f=e^{h_r}\prod_{|\xi_j|<r}(\xi-\xi_j)$, $n(r)$ the number of zeros in $r\mathbb D$, $\Omega(r)=2\pi n(r)+\operatorname{osc}_{|\xi|=r}\operatorname{Im}h_r$,
  $\omega(r)$ the largest increment of $\arg f$ along arcs of $\{|\xi|=r\}$ traversed counterclockwise (full circle included). Then (O1) $\Omega$ is nondecreasing; (O2) $\frac12\Omega\le\omega\le\Omega$; (Lemma 5 there) if $f$ is holomorphic near $\{|\xi|\le\frac12\}$, then $\Omega(r)\le160\log\frac{M_f(1/2)}{M_f(1/8)}$ for $r\le\frac14$.

We also use: for a real harmonic $h$ on a disc of radius $\delta$, $|\nabla h|\le\frac2\delta\sup|h|$ at the centre; $\int_E|\xi-a|^{-1}dA\le2\sqrt{\pi|E|}$.

---

## 2. Claim B1

**Theorem 2.1.** Let $K\ge1$, $0<\gamma\le\frac\pi4$. There is $c=c(K,\gamma)>0$ such that every nonconstant $K$-quasiregular $w$ on $\{|z|<\frac34\}$ with $w(0)=0$ satisfies, with $u=\operatorname{Re}w$,
$$|\{|z|<\tfrac14:\ w\ne0,\ |\arg w|<2\gamma\}|\ \ge\ \frac c{\log(3+\beta)},\qquad\beta=\log\frac{\sup_{|z|<3/4}|u|}{\sup_{|z|<1/8}|u|}\in[0,\infty].$$

**B1 follows** ($\gamma=\frac\pi4$, $\{|\arg w|<\frac\pi2\}=\{u>0\}$). Let $A,u$ be as in B1. The field $P=A\nabla u\in L^2_{loc}$ is divergence free in $\mathcal D'(\mathbb D)$, so (mollify) there is a real $v\in W^{1,2}_{loc}(\mathbb D)$ with $\nabla v=(-P_2,P_1)$. For $w=u+iv$:
$J_w=u_xP_1+u_yP_2=A\nabla u\cdot\nabla u\ge\Lambda^{-1}|\nabla u|^2$ and $|Dw|^2\le|\nabla u|^2+|A\nabla u|^2\le(1+\Lambda^2)|\nabla u|^2\le KJ_w$ with $K=\Lambda(1+\Lambda^2)$. So $w$ is $K$-quasiregular (it has a continuous representative; symmetry of $A$ is not used). Subtract a constant from $v$ to get $w(0)=0$. $w$ is not constant on $\{|z|<\frac34\}$: by (Q1) on $\mathbb D$, $w=G\circ\chi$, and if $w$ were constant on an open set, then $G$, hence $w$ and $u$, would be constant on $\mathbb D$.
Conversely, the real part of a $K$-quasiregular $w$ solves $\operatorname{div}(A\nabla u)=0$ with the symmetric matrix $A=J_w(Dw)^{-1}(Dw)^{-T}$ where $J_w>0$, $A=\mathrm{Id}$ elsewhere (there $Dw=0$ a.e.): $A\nabla u=J_w(Dw)^{-1}e_1=(v_y,-v_x)$, and the eigenvalues of $A$ lie in $[K^{-1},K]$. So the two forms of B1 are equivalent. Note that only the equation in
$\{|z|<\frac34\}$ is used.

*The denominator of $\beta$ is positive:* if $u=0$ on $\{|z|<\frac18\}$, then with $w=G\circ\chi$ the real part of $G$ vanishes on an open set, so $G$ and $w$ are constant.

### 2.1 Two lemmas on doubling

Fix $K$ and put $A_K=2\cdot320^K$ (written $A$ in this section; no confusion with the matrix), $q'=(16A)^{-K}$, $C_0=\frac{0.05}{0.95^2}\cdot\frac{(1+q')^2}{q'}$.

**Lemma 2.2.** Let $f$ be a $K$-qc homeomorphism of $D(x,A\rho)$ onto a bounded domain $W$, $\xi_0=f(x)$. There is $s>0$ with
$$D(\xi_0,s)\subset f(D(x,\rho)),\qquad f(\overline{D(x,2\rho)})\subset\overline{D(\xi_0,C_0s)},\qquad D(\xi_0,4C_0s)\subset W .$$
*Proof.* $W$ is simply connected; let $\psi:\mathbb D\to W$ be conformal, $\psi(0)=\xi_0$. Then $\zeta(z)=\psi^{-1}(f(x+A\rho z))$ is a $K$-qc map of $\mathbb D$ onto $\mathbb D$ fixing $0$. By (Q2), $|\zeta(z)|\le16(2/A)^{1/K}=\frac1{20}$ for $|z|\le2/A$, and $|\zeta(z)|\ge q'$ for $|z|=1/A$, so $\zeta(\{|z|<1/A\})\supset q'\mathbb D$.
By (Q5) the claim holds with $s=|\psi'(0)|\frac{q'}{(1+q')^2}$, because $C_0s=|\psi'(0)|\frac{0.05}{0.95^2}$ and $4C_0s<0.23|\psi'(0)|<\frac14|\psi'(0)|$. $\square$

**Lemma 2.3.** Let $D(\xi_0,4C_0s)\subset\mathbb D$, and on $D(\xi_0,4C_0s)$ let $G=e^H\prod_{j=1}^nb_{\xi_j}$, $b_a(\xi)=\frac{\xi-a}{1-\bar a\xi}$, $\xi_j\in\mathbb D$, $H$ holomorphic. Let $Q$ be the oscillation of $\operatorname{Re}H$, or that of $\operatorname{Im}H$, over $D(\xi_0,4C_0s)$. Then
$\log\frac{M_G(\xi_0,C_0s)}{M_G(\xi_0,s)}\le Q+C_K n$.

*Proof.* In the second case $|\nabla\operatorname{Re}H|=|\nabla\operatorname{Im}H|\le\frac2{3C_0s}\cdot\frac Q2$ on $D(\xi_0,C_0s)$, so $\operatorname{Re}H$ oscillates by at most $\frac23Q$ there. The pole $1/\bar\xi_j$ of $b_{\xi_j}$ lies outside $\mathbb D$, at distance $d\ge4C_0s$ from $\xi_0$; so $|1-\bar\xi_j\xi|$ varies on
$D(\xi_0,C_0s)$ at most by the factor $\frac{d+C_0s}{d-C_0s}\le\frac53$. For the polynomial $P=\prod(\xi-\xi_j)$ the maximum principle for $P(\xi)(\xi-\xi_0)^{-n}$ near $\infty$ gives $M_P(\xi_0,C_0s)\le C_0^nM_P(\xi_0,s)$. Combine: the claim holds with $C_K=\log(\frac53C_0)$. $\square$

### 2.2 The growth function

Let $w$ be as in Theorem 2.1. For $0<r\le\frac34$ call $D(x,\rho)$ *$r$-admissible* if $D(x,A\rho)\subset\{|z|<r\}$, and put
$$N(x,\rho)=\log\frac{M_w(x,2\rho)}{M_w(x,\rho)}\ge0,\qquad\mathcal N(r)=\sup\{N(x,\rho):D(x,\rho)\ r\text{-admissible}\}.$$
$\mathcal N$ is nondecreasing by definition. For a circle $\{|z|=r\}$ without zeros of $w$ let $\omega_w(r)$ be the largest increment of $\arg w$ along an arc of it, traversed counterclockwise, the full circle included.

**Lemma 2.4.** (i) $\mathcal N(r)\ge c_1(K)>0$ for all $r\in(0,\frac34]$. (ii) $\mathcal N(\frac14)\le C_2(K)(1+\beta)$. (iii) If $0<t\le r<\frac34$ and $w$ has no zeros on $\{|z|=r\}$, then $\omega_w(r)\ge\max(2\pi,\ c_3(K)\,\mathcal N(t))$.

*Proof.* (i) Let $k=\lceil5K\rceil$, $\rho=r/(2^{k+1}A)$, $r_2=2^k\rho$, and $w=G\circ\chi$ on $\{|z|<r_2\}$ by (Q1), so $G(0)=0$ and $|G|\le M_w(r_2)$. By Schwarz' lemma $|w(z)|\le|\chi(z)|M_w(r_2)$, and by (Q2) $|\chi(z)|\le16\cdot2^{-k/K}\le\frac12$ for $|z|\le\rho$. So $\sum_{i<k}N(0,2^i\rho)\ge\log2$, and all these discs are $r$-admissible. Take
$c_1=\frac{\log2}k$.

(ii) We may assume $m_1:=\sup_{|z|<3/4}|u|<\infty$. *Control of $w$ by $u$.* Let $w=G\circ\chi$ on $\{|z|<\frac34\}$. Then $G(0)=0$, $|\operatorname{Re}G|\le m_1$, and the Borel–Carathéodory inequality gives $|G(\xi)|\le\frac{2|\xi|}{1-|\xi|}m_1$. By (Q2) for $\chi^{-1}$, $1-|\chi(z)|\ge48^{-K}$ for $|z|\le\frac12$. Hence
$m_2:=M_w(\frac12)\le2\cdot48^Km_1$. Since $M_w(\frac18)\ge\sup_{|z|<1/8}|u|$, the number $L:=\log\frac{m_2}{M_w(1/8)}$ satisfies $L\le\beta+C_K$.

*Zeros and oscillation.* Now let $w=G\circ\chi$ on $\{|z|<\frac12\}$, so $|G|\le m_2$ on $\mathbb D$. By (Q2), $\chi(\{|z|\le\frac14\})\subset\{|\xi|\le q\}$ with $q=1-32^{-K}$. Put $q_1=\frac{1+q}2$, let $\xi_1,\dots,\xi_n$ be the zeros of $G$ in $\{|\xi|<q_1\}$ and $\mathcal B_1=\prod b_{\xi_j}$. By the maximum principle $|G/\mathcal B_1|\le m_2$ on $\mathbb D$, and
$G/\mathcal B_1=e^H$ on $\{|\xi|<q_1\}$. There is $\xi^*$, $|\xi^*|\le q$, with $|G(\xi^*)|=M_w(\frac18)$. As $|b_{\xi_j}(\xi^*)|\le\frac{q+q_1}{1+qq_1}<1$, $n\le C_KL$. The function $p=\log m_2-\operatorname{Re}H\ge0$ is harmonic on $\{|\xi|<q_1\}$ and $p(\xi^*)\le L$, so by Harnack $p\le C_KL$ on $\{|\xi|<q\}$: the oscillation of
$\operatorname{Re}H$ there is $\le C_KL$. If $D(x,\rho)$ is $\frac14$-admissible, Lemma 2.2 for $f=\chi|_{D(x,A\rho)}$ gives $D(\xi_0,4C_0s)\subset\chi(\{|z|<\frac14\})\subset\{|\xi|<q\}$ and $N(x,\rho)\le\log\frac{M_G(\xi_0,C_0s)}{M_G(\xi_0,s)}$, and Lemma 2.3 gives $N(x,\rho)\le C_KL\le C_2(1+\beta)$.

(iii) Let $w=G\circ\chi$ on $\{|z|<r\}$. As $w$ is continuous on $\{|z|\le r\}$ and $\chi$ extends to a homeomorphism of the closed discs, $G$ is continuous on $\overline{\mathbb D}$ and has no zeros on the unit circle. So it has finitely many zeros, $n$ say, $n\ge1$ because $w(0)=0$, and $G=\mathcal Be^H$ with the finite Blaschke product $\mathcal B$ of these zeros and $H$
holomorphic in $\mathbb D$, continuous on $\overline{\mathbb D}$. Let $Q=\operatorname{osc}_{|\xi|=1}\operatorname{Im}H=\operatorname{osc}_{\mathbb D}\operatorname{Im}H$. When $z$ runs once counterclockwise through $\{|z|=r\}$, $\chi(z)$ runs once counterclockwise through the unit circle, and $\arg\mathcal B(\chi(z))$ increases, by $2\pi n$ in total.
The full circle gives $\omega_w(r)\ge2\pi n\ge2\pi$. The arc from a minimum point to a maximum point of $\operatorname{Im}H\circ\chi$ gives $\omega_w(r)\ge Q$. On the other hand, let $D(x,\rho)$ be $t$-admissible. By Lemma 2.2 for $f=\chi|_{D(x,A\rho)}$ (its image lies in $\mathbb D$) and Lemma 2.3, $N(x,\rho)\le Q+C_Kn\le C_K'\,\omega_w(r)$. Take the supremum. $\square$

*Remark.* The point of (iii) is that no quantity is compared on two different circles: $\chi$, $\mathcal B$, $H$ depend on $r$. The naive extension of the monotone function $\Omega(r)$ of the holomorphic case fails, because near a zero a quasicircle may spiral, and then $\operatorname{osc}\arg(\chi(z)-\chi(z_j))$ is not bounded.

### 2.3 The local estimate

**Lemma 2.5 (holomorphic, sectors, centre not a zero).** Let $0<\gamma\le\frac\pi4$, let $G$ be holomorphic near $\overline{D(\xi_0,\frac12)}$, $G(\xi_0)\ne0$, $|\arg G(\xi_0)|<\gamma$, $L=\log\frac{M_G(\xi_0,1/2)}{M_G(\xi_0,1/8)}$, $S=E_{2\gamma}(G)$. Let $\Omega(r)$ be the function of (H) for $G(\xi_0+\cdot)$ and $r_0\in(\frac1{16},\frac1{15})$ a radius without zeros on $|\xi-\xi_0|=r_0$. Then
either $D(\xi_0,r_0)\subset S$, or $\Omega(r_0)\ge\gamma$ and $|S\cap D(\xi_0,\frac14)|\ge c_\gamma\bigl(1+\log(160L/\Omega(r_0))\bigr)^{-1}$, where $160L\ge\Omega(r_0)$.

*Proof.* Let $\xi_0=0$ and suppose $D(0,r_0)\not\subset S$. Put $T=\bigcup_{l\in\mathbb Z}(2\pi l-2\gamma,2\pi l+2\gamma)$.

*Claim.* For every $r\in[r_0,\frac14]$ without zeros on $|\xi|=r$: $\Omega(r)\ge\gamma$ and $\int_{\{|\xi|=r\}\cap S}|\nabla\arg G|\,|d\xi|\ge\frac{\gamma}{4\pi}\Omega(r)$.
(a) If $n(r)\ge1$ or $\Omega(r)\ge4\pi$, then $\omega(r)\ge\max(2\pi n(r),\frac12\Omega(r))\ge2\pi$. The image of a suitable arc under a branch of $\arg G$ contains an interval of length $2\pi m$, $m=\lfloor\omega(r)/2\pi\rfloor\ge\omega(r)/4\pi\ge\Omega(r)/8\pi$, which meets $T$ in measure $4\gamma m\ge\frac{\gamma}{2\pi}\Omega(r)$. Since $|\alpha(X)|\le\int_X|\alpha'|$ for a $C^1$ function
$\alpha$ and measurable $X$, the claim follows; clearly $\Omega(r)\ge2\pi>\gamma$. (b) If $n(r)=0$ and $\Omega(r)<4\pi$, then $G=e^h$ near $\{|\xi|\le r\}$ with $|\operatorname{Im}h(0)|<\gamma$. By the mean value property $\operatorname{Im}h$ takes the value $\operatorname{Im}h(0)$ on $\{|\xi|=r\}$. At a point of $D(0,r_0)\setminus S$ we have $|\operatorname{Im}h|\ge2\gamma$, so by the
maximum principle $|\operatorname{Im}h|\ge2\gamma$ somewhere on $\{|\xi|=r\}$. So $\operatorname{Im}h$ takes on this circle all values of $[\gamma,2\gamma)$ or all values of $(-2\gamma,-\gamma]$. Hence $\Omega(r)=\operatorname{osc}\operatorname{Im}h\ge\gamma$ and the integral is $\ge\gamma\ge\frac\gamma{4\pi}\Omega(r)$.

*One annulus.* Let $r_0\le t<R\le\frac14$, no zeros on the two circles, $\Omega(R)\le2\Omega(t)$, $\delta=\frac{R-t}2$, $S'=S\cap\{t<|\xi|<R-\delta\}$. By the claim and (O1), $\int_{S'}|\nabla\arg G|\,dA\ge\delta\frac\gamma{4\pi}\Omega(t)\ge\frac{\gamma\delta}{8\pi}\Omega(R)$. On $\{|\xi|<R-\delta\}$, $|\nabla\arg G|\le\frac{\Omega(R)}\delta+\sum_{|\xi_j|<R}|\xi-\xi_j|^{-1}$ with at most
$\frac{\Omega(R)}{2\pi}$ terms. So $\frac{\gamma\delta}{8\pi}\le\frac{|S'|}\delta+\sqrt{|S'|/\pi}$, that is, $|S'|\ge c_\gamma\delta^2$.

*Summation.* Choose $r_1\in(\frac15,\frac14)$ without zeros on $|\xi|=r_1$. Split $(r_0,r_1)$ into at most $2+\log_2(\Omega(r_1)/\Omega(r_0))$ intervals on each of which $\Omega$ varies at most by the factor $2$ (possible by (O1)). The squares of their lengths have sum $\ge(r_1-r_0)^2/(2+\log_2(\Omega(r_1)/\Omega(r_0)))$ by Cauchy–Schwarz, and $\Omega(r_0)\le\Omega(r_1)\le160L$ by (H). $\square$

**Lemma 2.6 (area is at least linear in the argument variation inside the sector).** Let $0<\gamma\le\frac\pi4$, $B=1600^K$, and let $w\not\equiv\mathrm{const}$ be $K$-quasiregular in $D(x,B\rho)$ and continuous on the closure; $\mathsf M=\log\frac{M_w(x,B\rho)}{M_w(x,\rho/B)}$. Then
$$\int_{D(x,\rho)\cap E_\gamma(w)}|\nabla\arg w|\,dA\ \le\ C_4(K,\gamma)\,\mathsf M\,\rho^{-1}\,|E_{2\gamma}(w)\cap D(x,B\rho)| .$$

*Proof.* By scaling $x=0$, $\rho=1$. Let $V$ be the left side and $\mathsf a=|E_{2\gamma}(w)\cap D(0,B)|$. Assume $V>0$. By (Q1) $w=G\circ\chi$ with $\chi:D(0,B)\to\mathbb D$, $\chi(0)=0$; (Q2) reads
$$|\chi(z)-\chi(z')|\le16\Bigl(\frac{|z-z'|}B\Bigr)^{1/K},\qquad\frac{|z-z'|}B\le16|\chi(z)-\chi(z')|^{1/K}.\tag{2.1}$$
So $|\chi|\le\frac1{100}$ on $\overline{D(0,1)}\supset\overline{D(0,1/B)}$. As $V>0$ there is $y\in D(0,1)\cap E_\gamma(w)$. Let $\xi_0=\chi(y)$; then $|\xi_0|\le\frac1{100}$, $|\arg G(\xi_0)|<\gamma$, $\overline{D(\xi_0,\frac12)}\subset\mathbb D$, $D(\xi_0,\frac18)\supset\chi(\overline{D(0,1/B)})$. So the number $L$ of Lemma 2.5 is $\le\mathsf M$, and $\Omega(r_0)\le160\mathsf M$.

*Step 1: $V\le C_K\Omega(r_0)$.* On $D(\xi_0,r_0)$, $G=e^h\prod_{j\le n}(\xi-\xi_j)$ with $2\pi n+\operatorname{osc}\operatorname{Im}h=\Omega(r_0)$; and $\chi(D(0,1))\subset D(\xi_0,\frac1{50})$, where $|\nabla\operatorname{Im}h|\le\frac{2}{1/16-1/50}\cdot\frac12\operatorname{osc}\operatorname{Im}h\le24\,\Omega(r_0)$. By the chain rule $|\nabla\arg w|\le|D\chi|\,|\nabla\arg G|\circ\chi$ a.e. on
$\{w\ne0\}$, so
$$V\le24\,\Omega(r_0)\int_{D(0,1)}|D\chi|\,dA+\sum_{j\le n}\int_{D(0,1)}\frac{|D\chi|}{|\chi-\xi_j|}\,dA .$$
The first integral is $\le(\pi\int|D\chi|^2)^{1/2}\le(\pi K|\chi(D(0,1))|)^{1/2}\le C_K$. For the second put $\varepsilon=\frac1{2K}$. By Cauchy–Schwarz its square is at most
$$\int_{D(0,1)}\frac{KJ_\chi}{|\chi-\xi_j|^{2-2\varepsilon}}dA\cdot\int_{D(0,1)}\frac{dA}{|\chi-\xi_j|^{2\varepsilon}}\ \le\ K\int_{|\xi-\xi_j|<2}\frac{dA(\xi)}{|\xi-\xi_j|^{2-2\varepsilon}}\cdot\int_{D(0,1)}\frac{16B\,dA(z)}{|z-z_j|}\ \le\ C_K,$$
where $z_j=\chi^{-1}(\xi_j)$, by (Q3) and since (2.1) gives $|\chi(z)-\xi_j|^{2\varepsilon}\ge\bigl(\frac{|z-z_j|}{16B}\bigr)^{2\varepsilon K}=\frac{|z-z_j|}{16B}$. As $n\le\Omega(r_0)/2\pi$, Step 1 follows.

*Step 2: conclusion.* Let $S=E_{2\gamma}(G)\subset\mathbb D$. By Lemma 2.5, either $|S|\ge\pi/256$ or $|S|\ge c_\gamma(1+\log\frac{160\mathsf M}{\Omega(r_0)})^{-1}$. Put $\tau=\mathsf M/V$. By Step 1, $\Omega(r_0)\ge V/C_K$ and $\tau\ge c_K$; so in both cases $|S|\ge c(1+\log^+(C_K\tau))^{-1}$. By (Q4), $|S|=|\chi(\chi^{-1}(S))|\le C_K(\mathsf a/B^2)^{1/K}$. Hence
$$\mathsf a\ \ge\ c\,|S|^K\ \ge\ c\,\bigl(1+\log^+(C_K\tau)\bigr)^{-K}\ \ge\ \frac{c(K,\gamma)}\tau=c(K,\gamma)\frac V{\mathsf M},$$
because $(1+\log^+(C_K\tau))^K\le C\tau$ for $\tau\ge c_K$. $\square$

### 2.4 End of the proof

**Lemma 2.7 (one annulus).** Let $\frac18\le t<R\le\frac14$ and $\mathcal N(R)\le2\mathcal N(t)<\infty$. Then $|E_{2\gamma}(w)\cap\{t<|z|<R\}|\ge c_5(K,\gamma)(R-t)^2$.

*Proof.* Let $\rho=\frac{R-t}{4AB}$, $m=\frac{t+R}2$, $J=(m-\frac\rho2,m+\frac\rho2)$. Let $\{x_i\}$ be a maximal $\frac\rho2$-separated subset of $\{|z|=m\}$. The discs $D(x_i,\rho)$ cover $\{|z|\in J\}$; the discs $D(x_i,B\rho)$ lie in $\{t<|z|<R\}$ and each point is in at most $C_K$ of them.

*From below.* For almost every $r\in J$ the circle $|z|=r$ contains no zero and $\theta\mapsto w(re^{i\theta})$ is absolutely continuous ($w\in W^{1,2}_{loc}$ is continuous). By Lemma 2.4(iii) there is an arc of this circle whose image under a branch of $\arg w$ contains an interval of length $2\pi k$, with an integer $k\ge1$, $k\ge c_K\mathcal N(t)$. This interval meets $\bigcup_l(2\pi l-\gamma,2\pi l+\gamma)$ in
measure $2\gamma k$, so $\int_{\{|z|=r\}\cap E_\gamma}|\nabla\arg w|\,|dz|\ge2\gamma k\ge c\,\mathcal N(t)$. Integrate over $J$: $\int_{\{|z|\in J\}\cap E_\gamma}|\nabla\arg w|\,dA\ge c\rho\,\mathcal N(t)$.

*From above.* The number $\mathsf M_i=\log\frac{M_w(x_i,B\rho)}{M_w(x_i,\rho/B)}$ is at most the sum of the $N(x_i,2^k\rho/B)$, $0\le k<\lceil2\log_2B\rceil$. These discs are $R$-admissible: $A2^k\rho/B<AB\rho=\frac{R-t}4$. So $\mathsf M_i\le C_K\mathcal N(R)$. By Lemma 2.6 and the bounded overlap,
$$\int_{\{|z|\in J\}\cap E_\gamma}|\nabla\arg w|\,dA\le\sum_iC_4\mathsf M_i\rho^{-1}|E_{2\gamma}\cap D(x_i,B\rho)|\le C\,\mathcal N(R)\,\rho^{-1}\,|E_{2\gamma}\cap\{t<|z|<R\}| .$$
Compare: $|E_{2\gamma}\cap\{t<|z|<R\}|\ge c\rho^2\,\mathcal N(t)/\mathcal N(R)\ge\frac c2\rho^2$. $\square$

*Proof of Theorem 2.1.* If $\beta=\infty$ there is nothing to prove; if $\beta<\infty$, then $0<c_1\le\mathcal N(\frac18)\le\mathcal N(\frac14)<\infty$ by Lemma 2.4. Let $k=\lceil\log_2(\mathcal N(\frac14)/\mathcal N(\frac18))\rceil\ge0$; by Lemma 2.4(i),(ii), $k+1\le2+\log_2\frac{C_2(1+\beta)}{c_1}\le C_{K}\log(3+\beta)$. Put $t_{-1}=\frac18$ and $t_j=\sup\{r\in[\frac18,\frac14]:\mathcal N(r)\le2^j\mathcal N(\frac18)\}$ for $0\le j\le k$, so $t_k=\frac14$. If $t_{j-1}<t<R<t_j$, then
$\mathcal N(R)\le2^j\mathcal N(\frac18)\le2\mathcal N(t)$. By Lemma 2.7 (let $t\downarrow t_{j-1}$, $R\uparrow t_j$) the part of $E_{2\gamma}$ in $\{t_{j-1}<|z|<t_j\}$ has area $\ge c_5(t_j-t_{j-1})^2$. Sum over $j=0,\dots,k$ and use Cauchy–Schwarz: the total is $\ge c_5\frac{(1/8)^2}{k+1}\ge\frac{c}{\log(3+\beta)}$. $\square$

*Every sector.* For $\theta\in\mathbb R$ the function $e^{-i\theta}w$ has the same $\mathcal N$. So the proof gives $|\{|z|<\frac14:\ |\arg w-\theta|<2\gamma\}|\ge\frac{c(K,\gamma)}{\log(3+\beta)}$ with the same $\beta$ (defined by $u=\operatorname{Re}w$).

**Verdict B1: VALID.** (Sharpness for harmonic functions is NPS Theorem 6.1, as the claim says.)

---

## 3. Claim B2

**Theorem 3.1.** Let $A$ be as in B1 (symmetric or not), $\|q\|_\infty\le\varepsilon(\Lambda):=\frac2{3\Lambda}$, and let $F\in W^{1,2}_{loc}(\mathbb D)$, $F\not\equiv0$, be a real continuous weak solution of $\operatorname{div}(A\nabla F)+qF=0$ with $F(0)=0$. Then
$|\{|z|<\frac14:F>0\}|\ge\frac{c(\Lambda)}{\log(3+\beta)}$, $\beta=\log\frac{\sup_{|z|<3/4}|F|}{\sup_{|z|<1/8}|F|}$.

**Lemma 3.2 (positive solution).** Under these assumptions on $A,q$ there is $\varphi$ with $\varphi-1\in W^{1,2}_0(\mathbb D)$, $\frac12\le\varphi\le\frac32$ and $\operatorname{div}(A\nabla\varphi)+q\varphi=0$ weakly in $\mathbb D$.

*Proof.* For $h\in L^\infty(\mathbb D)$ let $\psi=Th\in W_0^{1,2}(\mathbb D)$ be the solution of $\int A\nabla\psi\cdot\nabla\eta=\int h\eta$ for all $\eta\in W_0^{1,2}(\mathbb D)$ (Lax–Milgram; no symmetry needed). *Claim:* $\|Th\|_\infty\le\frac\Lambda2\|h\|_\infty$. Let $|h|\le1$, $k\ge0$, $\eta=(\psi-k)^+$,
$\mu(k)=|\{\psi>k\}|$, $I(k)=\int\eta=\int_k^\infty\mu$. Testing with $\eta$, $\Lambda^{-1}\int|\nabla\eta|^2\le\int h\eta\le I(k)$. By the Sobolev (isoperimetric) inequality $\|\eta\|_2\le\frac1{2\sqrt\pi}\|\nabla\eta\|_1$ and Cauchy–Schwarz, $\|\eta\|_2^2\le\frac{\mu(k)}{4\pi}\|\nabla\eta\|_2^2\le\frac{\Lambda}{4\pi}\mu(k)I(k)$, so
$I(k)^2\le\mu(k)\|\eta\|_2^2\le\frac\Lambda{4\pi}\mu(k)^2I(k)$. Since $I'=-\mu$ a.e., as long as $I>0$ we get $-(\sqrt I)'\ge\sqrt{\pi/\Lambda}$. As $\sqrt{I(0)}\le\sqrt{\Lambda/4\pi}\,\pi$, $I$ vanishes for $k\ge\frac\Lambda2$, i.e. $\psi\le\frac\Lambda2$. Apply this also to $-\psi$.
So $h\mapsto T(qh)$ has norm $\le\frac13$ on $L^\infty$; $\varphi=\sum_{j\ge0}(Tq)^j1$ satisfies $\varphi=1+T(q\varphi)$ and $|\varphi-1|\le\frac{1/3}{1-1/3}=\frac12$. $\square$

*Proof of Theorem 3.1, symmetric $A$.* Let $u=F/\varphi\in W^{1,2}_{loc}\cap L^\infty_{loc}$. For $\eta\in C_c^\infty(\mathbb D)$ the functions $\varphi\eta$ and $F\eta$ are bounded, in $W^{1,2}$ and compactly supported, hence admissible, and $\varphi^2\nabla u=\varphi\nabla F-F\nabla\varphi$. So
$$\int\varphi^2A\nabla u\cdot\nabla\eta=\int A\nabla F\cdot\nabla(\varphi\eta)-\int A\nabla\varphi\cdot\nabla(F\eta)+\int\eta\,(A\nabla\varphi\cdot\nabla F-A\nabla F\cdot\nabla\varphi)=\int qF\varphi\eta-\int q\varphi F\eta+0=0 .$$
Thus $\operatorname{div}(\varphi^2A\nabla u)=0$, and $\varphi^2A$ satisfies the hypotheses of B1 with $4\Lambda$. By §2, $u$ has a continuous representative; $\frac23|F|\le|u|\le2|F|$ a.e., hence everywhere by continuity. So $u(0)=0$; $u$ is not constant (else $u\equiv0$, $F\equiv0$); $\{u>0\}=\{F>0\}$ up to a null set; and the exponent
$\beta$ of $u$ is at most $\beta_F+\log3$. B1 gives the claim. $\square$

*General $A$.* Let $\varphi$ be as in Lemma 3.2 for $A$, $\varphi^*$ the same for $A^T$, and $u=F/\varphi$. The same computation (now $A\nabla\varphi\cdot\nabla\varphi^*=A^T\nabla\varphi^*\cdot\nabla\varphi$ is used) shows that both
$X=\varphi^*A\nabla\varphi-\varphi A^T\nabla\varphi^*$ and $\varphi^*A\nabla F-FA^T\nabla\varphi^*=\varphi\varphi^*A\nabla u+uX$ are divergence free. The functions $\varphi,\varphi^*$ solve equations with bounded right-hand side, so by Caccioppoli's inequality, the Sobolev–Poincaré inequality and Gehring's lemma
(Meyers' estimate) $\nabla\varphi,\nabla\varphi^*\in L^p(\{|z|<\frac78\})$ with $p=p(\Lambda)>2$ and norm $\le C(\Lambda)$. So $X=\mathsf J\nabla\omega$ on $\{|z|<\frac78\}$, $\mathsf J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, with $\omega(0)=0$ and $|\omega|\le C(\Lambda)$ by Morrey. As $\operatorname{div}(\mathsf J\nabla\omega)=0=\operatorname{div}(\mathsf J\nabla u)$ and $\mathsf J^T=-\mathsf J$,
$\operatorname{div}(uX)=\nabla u\cdot\mathsf J\nabla\omega=-\nabla\omega\cdot\mathsf J\nabla u=-\operatorname{div}(\omega\mathsf J\nabla u)$. So $\operatorname{div}(A'\nabla u)=0$ in $\{|z|<\frac78\}$ with $A'=\varphi\varphi^*A-\omega\mathsf J$; $A'\xi\cdot\xi=\varphi\varphi^*A\xi\cdot\xi\ge\frac1{4\Lambda}|\xi|^2$ and $|A'\xi|\le C(\Lambda)|\xi|$.
Theorem 2.1 only needs the equation in $\{|z|<\frac34\}$, and it does not need symmetry. *$u$ does not vanish identically on any open set:* the same construction works in $\{|z|<R\}$ for every $R<1$ (with constants that also depend on $R$), so $u$ is the real part of a quasiregular map in each of these discs; if $u=0$ on an open set, then $u=0$ on
$\mathbb D$ and $F\equiv0$. Conclude as in the symmetric case. $\square$

**Verdict B2: VALID**, with $\varepsilon(\Lambda)=\frac2{3\Lambda}$, and the word "symmetric" can be dropped. (Smallness of $q$ is used only for the existence of a positive solution bounded above and below.)

---

## 4. Claim B3

**Theorem 4.0 (B3).** Let $(S,g)$ be a compact connected surface without boundary with a $C^\infty$ metric. There are $\lambda_0\ge3$ and $b>0$, depending only on $g$, such that for $\lambda\ge\lambda_0$, every real $f\not\equiv0$ with $\Delta_gf+\lambda f=0$ and every metric disc $D=B(x,R)$ with $\lambda^{-1/2}\le R<\operatorname{inj}(S)$ and $\{f>0\}\cap\frac12D\ne\varnothing$,
$$\operatorname{ratio}(f,D)\ \ge\ \frac b{\log\lambda}\bigl(1+\log^2\min(R\sqrt\lambda,\log\lambda)\bigr).$$
Consequently there is an absolute $b'>0$ such that for $c\ge1$ and $n\ge n_0(c)$ every nonzero $f\in\mathcal H_n$ (spherical harmonics of degree $n$ on $\mathbb S^2$) has $\operatorname{ratio}(f,B(x,\frac cn))\ge b'(1+\log^2c)/\log(n(n+1))$ at each of its zeros $x$.

### 4.1 What is used from `constructor_A.md`

$h:=\lambda^{-1/2}$, $\sigma=\frac h4$. Constants $c,C$ in this section depend only on $g$. (F3) $\operatorname{Area}B(p,r)\ge cr^2$ for $r\le\operatorname{diam}S$, $\operatorname{Area}B(p,r)\le Cr^2$ for all $r>0$. (F4) Every disc $B(y,6h)$ contains a zero of $f$. (Theorem 3 there) $\operatorname{ratio}(f,D)\ge a/\log\lambda$, $a=a(g)>0$, for all discs $D$ as in Theorem 4.0.
(§7, Steps 1–4; I re-checked them line by line, including the radii) $S$ is partitioned into cells $Q\subset\overline{B(y_Q,\sigma)}$, where $\{y_Q\}$ is $\sigma$-separated. For every *nodal* cell (one that contains a zero) there are a zero $p(Q)\in Q$ and numbers $\mathsf a_Q>0$, $\ell(Q)\in[0,H]$, $H=C\log\lambda$, and there are absolute $\mathsf a_*,c_0>0$ with:
- (S1) if $\mathsf a_Q\le\mathsf a_*$, there is a nodal cell $Q^+$ with $\ell(Q^+)-\ell(Q)\ge\frac{c_0}{4\mathsf a_Q}$ and $d(p(Q),p(Q^+))\le h$ [(7.5) there];
- (S2) for every set $\mathcal Q$ of nodal cells, $\operatorname{Area}(\{f>0\}\cap\bigcup_{\mathcal Q}B(p(Q),\sigma))\ge c\,h^2\sum_{Q\in\mathcal Q}\mathsf a_Q$ [(7.6) there].

Two counts: (4.1) for $y\in S$, $\rho\ge1$, at most $C\rho^2$ nodal cells have $p(Q)\in B(y,\rho h)$ (the discs $B(y_Q,\frac\sigma2)$ are disjoint and lie in $B(y,\rho h+2\sigma)$). (4.2) if $K\ge64$ and $R=Kh<\operatorname{inj}(S)$, then at least $cK^2$ nodal cells have $p(Q)\in B(x,\frac R4)$: take a maximal $14h$-separated
set $\{y_i\}$ in $B(x,\frac R8)$, it has $\ge cK^2$ points; the cell of a zero in $B(y_i,6h)$ has $d(p(Q),y_i)\le6h+2\sigma<7h$, so these cells are different, and $\frac R8+7h\le\frac R4$.

### 4.2 The forest

Let $K\ge64$, $R=Kh<\operatorname{inj}(S)$, $D=B(x,R)$, $\mathcal Q=\{Q\text{ nodal}:p(Q)\in B(x,\frac R2)\}$, $\mathcal Q_{\mathrm{in}}=\{Q\text{ nodal}:p(Q)\in B(x,\frac R4)\}$, and **assume $\mathsf a_Q\le\mathsf a_*$ for all $Q\in\mathcal Q$.** For $Q\in\mathcal Q$ put $Q_0=Q$, $Q_{i+1}=Q_i^+$ as long as $Q_i\in\mathcal Q$. Since $\ell$ increases strictly, no cell is repeated; $\mathcal Q$ is finite; so
there is a last index $m=m(Q)$ with $Q_0,\dots,Q_m\in\mathcal Q$, and then $Q_{m+1}\notin\mathcal Q$ (it is still a nodal cell). Call $P(Q)=\{Q_0,\dots,Q_m\}$ the path of $Q$ and
$$\mathfrak f(Q')=\#\{Q\in\mathcal Q:Q'\in P(Q)\}\ge1,\qquad b(Q')=\ell(Q'^+)-\ell(Q')\ \ge\ \frac{c_0}{4\mathsf a_{Q'}}\qquad(Q'\in\mathcal Q).$$
If $Q'$ and $Q'^+$ are in $\mathcal Q$, then $\mathfrak f(Q'^+)\ge\mathfrak f(Q')+1$: $\mathfrak f$ increases along paths.

**Lemma 4.1 (duality).** $\displaystyle\sum_{Q\in\mathcal Q}\mathsf a_Q\ \ge\ \frac{c}{K^2\log\lambda}\Bigl(\sum_{Q\in\mathcal Q}\sqrt{\mathfrak f(Q)}\Bigr)^2.$

*Proof.* $\sum_{Q'\in\mathcal Q}b(Q')\mathfrak f(Q')=\sum_{Q\in\mathcal Q}\sum_{Q'\in P(Q)}b(Q')=\sum_{Q\in\mathcal Q}(\ell(Q_{m+1})-\ell(Q_0))\le H\,\#\mathcal Q\le C\log\lambda\cdot K^2$ by (4.1). By Cauchy–Schwarz $(\sum\sqrt{\mathfrak f})^2\le\sum b\,\mathfrak f\cdot\sum b^{-1}$, and $b^{-1}\le\frac4{c_0}\mathsf a_Q$. $\square$

**Lemma 4.2 (every such forest has large $\sum\sqrt{\mathfrak f}$).** $\displaystyle\sum_{Q\in\mathcal Q}\sqrt{\mathfrak f(Q)}\ \ge\ c\,K^2\log K.$

*Proof.* Let $\rho=2^j$ with $4\le\rho\le\frac K8$; the number of such $j$ is $\ge c\log K$ since $K\ge64$. Let $Q\in\mathcal Q_{\mathrm{in}}$. Let $e_\rho=e_\rho(Q)$ be the largest $i$ such that $d(p(Q_{i'}),p(Q))<\rho h$ for all $0\le i'\le i$. Since $B(p(Q),\rho h)\subset B(x,\frac R2)$, the path cannot leave $\mathcal Q$ before it leaves this ball; so $e_\rho$ is finite,
$Q_0,\dots,Q_{e_\rho}\in P(Q)$ and $d(p(Q_{e_\rho+1}),p(Q))\ge\rho h$. The steps have length $\le h$, so for $\rho\ge4$ (with $e_{\rho/2}$ defined in the same way)
$$e_\rho-e_{\rho/2}\ \ge\ \tfrac\rho2-1\ \ge\ \tfrac\rho4.\tag{4.3}$$
Put $\phi_\rho(Q)=\mathfrak f(Q_{e_\rho})$; then $\mathfrak f(Q_i)\le\phi_\rho(Q)$ for $i\le e_\rho$. For each $j$ at least one of the following holds:
(α) $\phi_\rho(Q)\le\rho^2$ for at least half of the $Q\in\mathcal Q_{\mathrm{in}}$; (β) $\phi_\rho(Q)>\rho^2$ for at least half of the $Q\in\mathcal Q_{\mathrm{in}}$. Let $\mathcal J_\alpha$, $\mathcal J_\beta$ be the corresponding sets of $j$.

*Scales of type (α).* Counting pairs $(Q,Q')$ with $Q'\in P(Q)$, and using that for fixed $Q$ the index intervals $(e_{\rho/2},e_\rho]$ of different dyadic $\rho$ are disjoint,
$$\sum_{Q'\in\mathcal Q}\sqrt{\mathfrak f(Q')}=\sum_{Q\in\mathcal Q}\sum_{Q'\in P(Q)}\frac1{\sqrt{\mathfrak f(Q')}}\ \ge\ \sum_{j\in\mathcal J_\alpha}\ \sum_{\substack{Q\in\mathcal Q_{\mathrm{in}}\\\phi_\rho(Q)\le\rho^2}}\ \sum_{i=e_{\rho/2}+1}^{e_\rho}\frac1{\sqrt{\mathfrak f(Q_i)}}\ \ge\ \sum_{j\in\mathcal J_\alpha}\frac{\#\mathcal Q_{\mathrm{in}}}2\cdot\frac\rho4\cdot\frac1\rho\ \ge\ c\,K^2\,\#\mathcal J_\alpha .$$

*Scales of type (β).* Let $j\in\mathcal J_\beta$, and let $\mathcal T$ be a maximal subset of $\{Q\in\mathcal Q_{\mathrm{in}}:\phi_\rho(Q)>\rho^2\}$ whose points $p(Q)$ have pairwise distances $\ge4\rho h$. By (4.1), (4.2), $\#\mathcal T\cdot C(4\rho)^2\ge\frac12\#\mathcal Q_{\mathrm{in}}$, so $\#\mathcal T\ge cK^2/\rho^2$. For $Q\in\mathcal T$ look at the cells $Q_{e_\rho+k}$, $0\le k\le\rho$. Their points
$p$ have distance $<\rho h+kh\le2\rho h$ from $p(Q)$, and $\frac R4+2\rho h\le\frac R2$, so (by induction on $k$) they all exist and lie in $\mathcal Q$. They are different, and $\mathfrak f(Q_{e_\rho+k})\ge\phi_\rho(Q)>\rho^2$. For different $Q\in\mathcal T$ the balls $B(p(Q),2\rho h)$ are disjoint, so the cells are different too. Hence
$$\#\{Q'\in\mathcal Q:\sqrt{\mathfrak f(Q')}>\rho\}\ \ge\ \rho\,\#\mathcal T\ \ge\ c\,\frac{K^2}\rho\qquad(\rho=2^j,\ j\in\mathcal J_\beta).$$
Therefore $\sum_{\mathcal Q}\sqrt{\mathfrak f}=\int_0^\infty\#\{\sqrt{\mathfrak f}>\tau\}d\tau\ge\sum_{j\in\mathcal J_\beta}\int_{2^{j-1}}^{2^j}\#\{\sqrt{\mathfrak f}>2^j\}d\tau\ge\sum_{j\in\mathcal J_\beta}2^{j-1}\cdot cK^22^{-j}=\frac c2K^2\,\#\mathcal J_\beta$.

Since $\#\mathcal J_\alpha+\#\mathcal J_\beta\ge c\log K$, one of the two bounds gives the claim. $\square$

### 4.3 Proof of B3

*Step 1: $64\le K\le(\log\lambda)^{1/3}$, $R=Kh$* (then $R<\operatorname{inj}(S)$ for $\lambda\ge\lambda_0$). *Claim: $\operatorname{Area}(\{f>0\}\cap D)\ge b_1\frac{\log^2K}{\log\lambda}R^2$, $b_1=b_1(g)>0$.* If $\mathsf a_Q>\mathsf a_*$ for some $Q\in\mathcal Q$, then by (S2) for this one cell (note $B(p(Q),\sigma)\subset B(x,\frac R2+\sigma)\subset D$) the area is $\ge ch^2\mathsf a_*=\frac{c\,\mathsf a_*}{K^2}R^2\ge c\,\mathsf a_*(\log\lambda)^{-2/3}R^2$, and
$(\log\lambda)^{-2/3}\ge c\frac{(\log\log\lambda)^2}{\log\lambda}\ge c\frac{\log^2K}{\log\lambda}$. Otherwise Lemmas 4.1 and 4.2 give $\sum_{\mathcal Q}\mathsf a_Q\ge c\frac{(K^2\log K)^2}{K^2\log\lambda}=c\frac{K^2\log^2K}{\log\lambda}$, and (S2) gives the claim, because the discs $B(p(Q),\sigma)$, $Q\in\mathcal Q$, lie in $B(x,\frac R2+\sigma)\subset D$ and $h^2K^2=R^2$.

*Step 2: all discs.* Let $D=B(x,R)$ be as in Theorem 4.0, $K=R\sqrt\lambda\ge1$, $M=\min(K,\log\lambda)$. If $K<64$, Theorem 3 of `constructor_A.md` gives ratio $\ge\frac a{\log\lambda}\ge\frac a{1+\log^264}\cdot\frac{1+\log^2M}{\log\lambda}$. Let $K\ge64$, $K_*=\min(K,(\log\lambda)^{1/3})$, which is $\ge64$ for $\lambda\ge\lambda_0$, and $R_*=K_*h\le R$.
If $R_*>\frac R2$ use Step 1 in $B(x,R_*)\subset D$. If $R_*\le\frac R2$, take a maximal $2R_*$-separated set in $B(x,\frac R2)$; the discs of radius $R_*$ about its points are disjoint, lie in $D$, and their number is $\ge cR^2/R_*^2$; use Step 1 in each. In all cases $\operatorname{Area}(\{f>0\}\cap D)\ge c\frac{\log^2K_*}{\log\lambda}R^2$. Finally
$\log K_*\ge\frac13\log M$ and $\log K_*\ge1$ give $\log^2K_*\ge\frac1{18}(1+\log^2M)$. With (F3) this is Theorem 4.0. $\square$

*The sphere.* Let $c\ge1$, $\lambda=n(n+1)$, $f\in\mathcal H_n\setminus\{0\}$, $f(x)=0$, $R=\frac cn$. For $n\ge n_0(c)$: $\lambda\ge\lambda_0(\mathbb S^2)$, $R<\pi=\operatorname{inj}(\mathbb S^2)$ and $\log\lambda\ge2c$. Moreover $1\le c\le R\sqrt\lambda=c\sqrt{1+1/n}\le2c$, so $\min(R\sqrt\lambda,\log\lambda)\ge c$. The set $\{f>0\}$ meets $B(x,\frac R2)$: otherwise $f\le0$ there, so
$\Delta f=-\lambda f\ge0$, and $f$ has an interior maximum at $x$, so $f\equiv0$ near $x$ and hence everywhere. So Theorem 4.0 gives ratio $\ge\frac{b(\mathbb S^2)}{\log\lambda}(1+\log^2c)$, and $b(\mathbb S^2)$ is an absolute constant. $\square$

**Verdict B3: VALID.**

*Remark (what the method cannot give).* Lemma 4.2 is sharp for forests: for the hierarchical ("H-shaped") tree the $\asymp K^22^{-j}$ cells of level $j$, $1\le2^j\le K$, have $\mathfrak f\asymp4^j$, so $\sum\sqrt{\mathfrak f}\asymp K^2\log K$. With increments $b\asymp\frac{H}{2^j\log K}$ on level $j$ all paths have total increment
$\lesssim H$ and $\sum1/b\asymp K^2\log^2K/H$; these increments are compatible with (S1) if $K\log K\le c\log\lambda$. So for one disc in this range the square of the logarithm is the limit of an argument that uses only (S1), (S2), the density of zeros and $\ell\le C\log\lambda$. The true order in $K$ stays open (between $\log^2K$ and $K$, by item (D) of
the N083 sheet).

### 4.4 A second proof of Lemma 4.2 (the recursion of Balister et al. 2018, Theorem 4)

Let $K\le(\log\lambda)^{1/3}$, which is all that is needed in §4.3, and let $\lambda_0$ be so large that $(\log\lambda)^{1/3}\lambda^{-1/2}$ is small compared with the radius of the isothermal charts [(F1) of `constructor_A.md`]; then $D$ lies in such a chart centred at $x$, in which metric and Euclidean distances in $D$ differ at most by the factor $\sqrt2$. If $K\le C(g)$, use
$\sum\sqrt{\mathfrak f}\ge\#\mathcal Q\ge cK^2$. Let $K$ be larger; squares are half open. For a coordinate square $\mathfrak B\subset B(x,\frac R2)$ and $p(Q')\in\mathfrak B$ let $A^{\mathfrak B}(Q')$ be the number of cells $Q$ with
$p(Q)\in\mathfrak B$ whose path passes through $Q'$ before it leaves $\mathfrak B$ for the first time, and $E(\mathfrak B)=\sum_{p(Q')\in\mathfrak B}\sqrt{A^{\mathfrak B}(Q')}$. Let $\mathfrak B$ have side $3\rho h$, $\rho\ge\rho_0$, and divide it into nine squares $\mathfrak B_i$ of side $\rho h$, $\mathfrak B_5$ being the middle one. If $p(Q')\in\mathfrak B_i$, then
$A^{\mathfrak B}(Q')\ge A^{\mathfrak B_i}(Q')+a(Q')$, where $a(Q')$ is the number of $Q$ with $p(Q)\in\mathfrak B_5$ whose path passes through $Q'$ after its first exit from $\mathfrak B_5$ and before its first exit from $\mathfrak B$; no $Q$ is counted twice, since a path visits $Q'$ at most once. By (4.1) $A^{\mathfrak B}\le C\rho^2$, so
$\sqrt{A^{\mathfrak B}(Q')}\ge\sqrt{A^{\mathfrak B_i}(Q')}+\frac{a(Q')}{2\sqrt{A^{\mathfrak B_i}(Q')+a(Q')}}\ge\sqrt{A^{\mathfrak B_i}(Q')}+\frac{c\,a(Q')}\rho$. Each of the $\ge c\rho^2$ paths that start in $\mathfrak B_5$ (density of zeros) needs $\ge c\rho$ steps between the two exits, so $\sum a(Q')\ge c\rho^3$ and
$$E(\mathfrak B)\ \ge\ \sum_{i=1}^9E(\mathfrak B_i)+c\rho^2 .$$
Iterate from side $\rho_0h$ to side $3^s\rho_0h\asymp Kh$: each of the $s\ge c\log K$ steps contributes $\ge cK^2$ in total. As $\mathfrak f\ge A^{\mathfrak B}$, Lemma 4.2 follows. $\square$

---

## 5. Claim B4 (literature)

**Verdict: VALID with one addition.** I found none of B1, B2, B3 in print. But one ingredient of B3 is known and should be credited: Lemma 4.2 for the square grid.

### 5.1 Which ingredients are known

- **Order $1/\log\beta$ for harmonic functions, and its sharpness.** NPS v2, Theorem 2.2 ($u\ne0$ harmonic in $\mathbb D$, $u(0)=0$ $\Rightarrow$ $\operatorname{Area}\{u>0\}\ge c_0/\log\beta^*(\mathbb D,u)$, $\beta^*=\max(\beta,3)$), Theorem 2.3 (analytic $f$, $f(0)=0$, $f\ne0$ on $\mathbb T$), Theorem 6.1 (sharpness). The variation of the
  argument on circles and the summation over annuli in which it at most doubles are from NPS §2. *Sectors for analytic functions:* NS04, Theorem 1.5. [read]
- **Real solutions as real parts of quasiregular maps.** $u=\operatorname{Re}(G\circ\chi)$ for measurable $A$: Bers–Nirenberg (1954), Bojarski (1957), Alessandrini (1992), Alessandrini–Magnanini, SIAM J. Math. Anal. 25 (1994), 1259–1268; textbook form: Astala–Iwaniec–Martin (AIM), Corollary 5.5.3, in the form quoted as Lemma 2.2 in Y. Zhu, Math. in Engineering 7 (2025), 1–12 [read].
  *Nonsymmetric* $A$: Alessandrini–Nesi (2009); Alessandrini, J. Math. Anal. Appl. 386 (2012), 669–676, arXiv:1004.4527 [read].
- **Removing a zero-order term by a positive solution.** NPS Lemmas 3.3, 3.4 ($A=\mathrm{Id}$); for symmetric $A$ and bounded $q$: Alessandrini, Forum Math. 10 (1998) (quoted from the 2012 paper, (1.5)–(1.6)); for nonsymmetric $A$ and general lower-order terms: two positive multipliers, Alessandrini 2012, Proposition 2.7. The general form of B2 in §3 is close to that proposition; there the remaining first-order
  term is absorbed into an exponential factor $e^s$ (Theorem 3.1 there), here into the antisymmetric part of the matrix.
- **What the quasiconformal change of variables gives.** The proof of NPS Lemma 3.9 (Mori, (3.7); Astala, (3.8)) gives $\operatorname{Area}\{F>0\}\ge c(\log\beta^*)^{-K}$ for every $K$, not only for $K$ near $1$. This is the only bound for $K$-quasiregular maps that I could trace; its exponent is what B1 improves to $1$.
- **Growth estimates for these equations** (doubling, three spheres, propagation of smallness): Alessandrini–Escauriaza (2008), Alessandrini–Rondi–Rosset–Vessella (2009) (both quoted from the 2012 paper, concluding remark), Zhu 2025 (Theorems 1.1, 1.2). No statement on the area of $\{u>0\}$ there.
- **Lemma 4.2 on the grid.** P. Balister, J. Balogh, E. Bertuzzo, B. Bollobás, G. Caldarelli, A. Maritan, R. Mastrandrea, R. Morris, A. Rinaldo, *River landscapes and optimal channel networks*, Proc. Natl. Acad. Sci. USA 115 (2018), 6548–6553, **Theorem 4** [read]: the minimum over the spanning trees $T$ of the grid $[n]^d$ (edges between points at
  $\ell_\infty$-distance $1$, root at a corner) of $\sum_vA_v(T)^\gamma$, $A_v$ = size of the subtree at $v$, is $\Theta(n^d\log n)$ for $\gamma=1-\frac1d$; the proof of the lower bound treats forests rooted at the boundary. For $d=2$, $\gamma=\frac12$ this is Lemma 4.2 for the grid. For $\gamma\ne\frac12$, $d=2$: Colaiori, Flammini, Maritan, Banavar, Phys. Rev. E 55 (1997),
  1298, arXiv:cond-mat/9610004, §4 [read]. The continuous counterpart is the critical exponent $1-\frac1d$ for irrigating Lebesgue measure in branched transport (Xia; Devillanova–Solimini; quoted from theses of Bernot and Santambrogio). I found this only after §4 had been written; their recursion gives a shorter proof, see §4.4.
- **Discs of fixed radius.** Donnelly–Fefferman and Nadirashvili (real-analytic metrics); for smooth surfaces quasi-symmetry is announced by Logunov and Nazarov (for the whole surface: "work in progress" in lecture slides of A. Logunov, 2021 [read]; at a fixed scale according to the sheet N081; no text seen). On discs of a *fixed* radius such a result would be stronger than
  B3, which gives $c(\log\log\lambda)^2/\log\lambda$ there; it does not concern radii tending to $0$.

### 5.2 New as far as I can tell

(a) Theorem 2.1 and B1 for $K>1$, i.e. for measurable coefficients (Lemma 2.6 and the use of the monotone quantity $\mathcal N$ are the new points). (b) B2 for $A\ne\mathrm{Id}$. (c) B3: the combination of the growth steps of `constructor_A.md` with the duality of Lemma 4.1 and a forest lemma.

### 5.3 Searches (21 December 2026)

OpenAlex: all 52 works citing NPS (titles; abstracts of the seven closest). The closest is arXiv:2609.11444 (2026): harmonic functions in dimension $\ge3$, order $(\log\mathcal N)^{1-n}$; it says "No result for general variable-coefficient equations is asserted here" [read in part]. arXiv API, 27 queries combining quasiregular / quasiconformal / measurable coefficients / divergence form with
nodal / doubling / sign / positivity set / asymmetry / area / argument, and eigenfunctions with quasi-symmetry / wavelength / sign: nothing relevant. Nine web searches (area of the positivity set for measurable coefficients; sectors for quasiregular maps; asymmetry on discs larger than the wavelength; representation of solutions and numbering in AIM; optimal channel networks; branched transport). One automatic summary said that NPS treat bounded
measurable coefficients "via quasiconformal reduction"; this is not so: in NPS v2 the only equations are $\Delta_gf+\lambda f=0$ and $\Delta F+qF=0$ with small $q$. Alessandrini–Magnanini 1994, Alessandrini–Nesi 2009, Bers–Nirenberg and Bojarski were not opened (cited through the papers above). Absence from these searches is not a proof of novelty.

---

## 6. Imported results: hypotheses and numbering

| used | source and version | hypotheses, and where they hold |
|---|---|---|
| (Q1) | AIM (Princeton 2009), Theorem 5.5.1 and Corollary 5.5.3 (numbers as quoted in arXiv:1806.00758, arXiv:1211.2884 and Zhu 2025; I did not have the full book) with the measurable Riemann mapping theorem, §5.3 there | $w\in W^{1,2}_{loc}$ $K$-quasiregular on a disc; no other hypothesis |
| (Q2) | Mori, as quoted in NPS v2, (3.7) | $K$-qc homeomorphism of $\mathbb D$ onto $\mathbb D$ fixing $0$; used only for such maps (after a similarity) |
| (Q3) | AIM Theorem 3.1.2 (read in the publisher's preview: $f^{-1}$ is $K$-qc, null sets are preserved, $J>0$ a.e.) and the change of variables for Sobolev homeomorphisms with condition (N) | same maps |
| (Q4) | Astala, Acta Math. 173 (1994), 37–60, as quoted in NPS v2, (3.8) | same maps; measurable $E\subset\mathbb D$ |
| (Q5) | Koebe, AIM Theorem 2.10.5 (one-quarter theorem) and the classical growth theorem | $\psi$ conformal in $\mathbb D$ |
| (H) | `constructor_A.md` §4, (O1), (O2), Lemma 5 | holomorphic near the closed disc of radius $\frac12$; in Lemma 2.6, $\overline{D(\xi_0,\frac12)}\subset\mathbb D$ |
| §3, general $A$ | Meyers, Theorems 1 and 2 (1963), as quoted in Alessandrini 2012, Lemmas 2.1 and 2.3, for nonsymmetric $A$ | $A$ bounded measurable elliptic, bounded right-hand side |
| §4 | `constructor_A.md`: Theorem 3, (F1), (F3), (F4), (7.5), (7.6) | $\lambda\ge\lambda_0(g)$ |

## 7. Numerics (evidence only)

- `code_blind_B/forest_check.py` computes $\sum\sqrt{\mathfrak f}/(K^2\log K)$ on the $K\times K$ grid for straight lines, a hierarchical tree, an invasion tree and uniform spanning forests with wired boundary, $16\le K\le1024$. The ratio lies between $0.70$ and $2.5$; for the hierarchical tree it is nearly constant ($1.18$ to $1.30$), in agreement with
  Lemma 4.2 and with its sharpness.
- `code_blind_B/qr_area_check.py` computes $\beta$ and the area of $\{|z|<\frac14,\operatorname{Re}w>0\}$ for $w=G\circ\chi-G(\chi(0))$, where $G(\zeta)=E(L\zeta)$ with the double-exponential function $E$ of NPS §6.1 (positivity set in a half strip of width $\asymp1/L$) and nine choices of $\chi$ (vertical and radial stretches, a spiral), $1\le K\le4$, $L=4,8,16,32$
  ($\beta$ up to $10^{16}$). The product area$\,\cdot\log(3+\beta)$ lies between $0.026$ and $1.5$; for every $\chi$ its value at $L=32$ is larger than at $L=8$, in agreement with B1. A bound of order $(\log\beta)^{-K}$ would allow a decrease by a factor $4^{K-1}$.

## 8. Corrections and remarks for the statements

1. B2: "symmetric" can be dropped (§3).
2. B1: the bound holds for every sector of values of $w=u+iv$; the equation is needed only in $\{|z|<\frac34\}$. The words "up to lower-order factors" in the last bracket of B1 are not needed: for $\beta\ge3$ the change of variables gives the bound $c(\log\beta)^{-K}$ (Astala's exponent is attained in the area distortion theorem).
3. B3/B4: cite Balister et al. 2018, Theorem 4, for the forest lemma (or for the grid case of it).
4. B3: for one disc with $K\log K\le c\log\lambda$ the exponent $2$ is the best that the argument (growth steps, density of zeros, $\ell\le C\log\lambda$) can give; see the remark at the end of §4.3.
5. Not claimed, only a hint: B2 applies to eigenfunctions of metrics that are only bounded and measurable in local charts, on discs of radius $\le c\lambda^{-1/2}$. So the $1/\log\lambda$ bound of N081 should extend to rough metrics for which the doubling exponents are at most a power of $\lambda$ (the density of zeros at the wavelength scale needs no smoothness).

---

## Appendix. Short proofs of the facts (H)

*(O1)* If no zero has modulus in $[r,r']$, then $h_r=h_{r'}$ up to a constant, and the oscillation of $\operatorname{Im}h$ over $\{|\xi|=r\}$ equals that over the disc, which grows with $r$. If exactly $m$ zeros $\zeta_i$ have moduli in $(r,r')$ and all of these moduli equal $r_1$, then $h_r=h_{r'}+\sum_i\log(\xi-\zeta_i)$ (up to a constant) on $r_1\mathbb D$, which lies in a
half plane with $\zeta_i$ on its boundary line; so each $\arg(\xi-\zeta_i)$ oscillates by at most $\pi$ and $\Omega(r)\le2\pi(n(r')-m)+\operatorname{osc}_{|\xi|=r'}\operatorname{Im}h_{r'}+\pi m\le\Omega(r')$. The general case is a finite chain of these two.

*(O2)* For $|\xi_j|<r$, $\theta\mapsto\arg(re^{i\theta}-\xi_j)$ increases, by $2\pi$ in total. So $\Delta_L\operatorname{Im}h_r\le\Delta_L\arg f\le\Delta_L\operatorname{Im}h_r+2\pi n(r)$ for every arc $L$; hence $\omega\le\Omega$. The full circle gives $\omega\ge2\pi n(r)$ and the arc from a minimum to a maximum point of $\operatorname{Im}h_r$ gives $\omega\ge\operatorname{osc}\operatorname{Im}h_r$; so $\omega\ge\frac12\Omega$.

*(Growth bounds $\Omega$.)* Let $f\not\equiv0$ be holomorphic near $\{|\xi|\le\frac12\}$, $L=\log\frac{M_f(1/2)}{M_f(1/8)}$, let $\xi_1,\dots,\xi_N$ be the zeros in $\{|\xi|<\frac38\}$, $B_j=\frac{2(\xi-\xi_j)}{1-4\bar\xi_j\xi}$, and $f=e^H\prod B_j$ on $\{|\xi|<\frac38\}$. As in the proof of Lemma 2.4(ii) (maximum principle, $|B_j|\le\frac{16}{19}$ on $\{|\xi|\le\frac18\}$, Harnack),
$N\le CL$ and $\log M_f(\frac12)-\operatorname{Re}H\in[0,CL]$ on $\{|\xi|\le\frac5{16}\}$; so $|\nabla\operatorname{Im}H|=|\nabla\operatorname{Re}H|\le CL$ on $\{|\xi|\le\frac14\}$. Let $r\le\frac14$. On $\{|\xi|\le r\}$, up to a constant, $h_r=H+\sum_{|\xi_j|<r}\log\frac2{1-4\bar\xi_j\xi}+\sum_{r<|\xi_j|<3/8}\log B_j$. As $|4\bar\xi_j\xi|\le\frac38$ and, for $|\xi_j|>r$, $r\mathbb D$ lies in a
half plane bounded by a line through $\xi_j$, the imaginary part of each term of the sums oscillates by at most $2\pi$. So $\Omega(r)\le C(L+N)\le CL$. $\square$

Internal check: two fresh readers, who were given only this report and `constructor_A.md` (one for §§1–3 and the Appendix, one for §4), found no gap; their wording fixes are included.

Last revision: 15:15 PT, 21 December 2026.
