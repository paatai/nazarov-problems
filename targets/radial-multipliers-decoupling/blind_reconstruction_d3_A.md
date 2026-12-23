Curated by Paata Ivanisvili

# Reconstruction of `blind_statements_d3.md`: dimension three, arbitrary coefficients (N160, N159(b), N219)

**Role:** reconstructor at level 2 (statements and hints; the hints were opened at once, as the task allowed). **Started** 00:59 PT, `blind_hints_d3.md` opened 01:00 PT, Tuesday 22 December 2026; end: last line.
**Files read:** `blind_statements_d3.md`, `blind_hints_d3.md`, `blind_statements_A.md`, `constructor_A.md`, `constructor_B.md` (called [A], [B]; [B] is my own text). **Not opened before this file was closed:** `blind_reconstruction_A.md`, `audit_hostile_d3_A.md`, `AUDIT.md`, the sheets.
**Independence:** not blind in the strict sense. I am the author of `sph_d3_notes.md` (closed 00:54 PT), which contains the counterexample to the $L^2$ step, the reduction to level sets, the idea to remove discs of radius $V^{-1/2}$, and the statement (Inc) without proof; so hint 1 was known to me. Hints 2 (four partners in general position, count quadruples in two ways) and 3 (deletion in phase space, cell by cell, along a ladder of scales $H_{j-1}\approx H_j^{1-\gamma}$) were *not* in my notes; I read them before I had a proof, and both are used (Section 2; Section 5). The proofs are my own. *(This paragraph was corrected at 01:35 PT; the first version understated the role of hint 3. Nothing else was changed after 01:23 PT.)*

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Discrete form, $d=3$, arbitrary separated $\mathcal P$, $1<p<\frac43$ | **VALID** (complete proof) | Theorem 7.2 |
| (a) $\mathrm{Sph}(p,3)$, $1\le p<\frac43$ | **VALID** | Section 8 |
| (b) weak-type endpoint for the cone in $\mathbb R^4$, $1<p<\frac43$ | **VALID**, given Heo–Nazarov–Seeger II, Cor. 1.3 | Section 8 |
| (c) endpoint local smoothing in $\mathbb R^{3+1}$, $4<q<\infty$ | **VALID** | Section 8 |
| (d) the same for $p<\frac32$, $q>3$ under (LS)$_3$, (RS)$_3$ | **VALID** (conditional, as stated) | Sections 7, 8 |
| Counting lemma (hint 2; (Inc) of my notes) | **VALID** | Lemmas 2.3, 2.4 |

**Route.** Local part (scales up to a power of the level): unchanged from [B]. Global part (new): for spheres $P,P'$ at distance $\asymp H$ only directions within $H^{-1/2}$ of one contact direction matter. By a double count of quadruples, on average over $P$ the contacts at distance $\ge H^{1-4\gamma}$ occupy only $H^{1-\beta}$ of the $\asymp H$ caps of radius $H^{-1/2}$. These caps are deleted; this costs $H^{-\beta}$ in $L^1$. In a tight frame of wave packets at scale $H$ the deletion is a contraction, and afterwards each packet meets only one subcube of side $\approx H^{1-\gamma}$; so passing from scale $H^{1-\gamma}$ to $H$ costs only an additive error $H^{-\gamma/2}$ in $L^2$. The same count, with four large spheres touching a small one, removes the interaction of different shells. No absolute values of scalar products near contacts are summed, so there is no logarithm.

---

## 1. Conventions

$d=3$. Parameters $P=(y,r)\in\mathbb R^3\times\mathbb R$; *separated*: mutual distances $\ge1$. $\pi_\omega(P)=r+\langle y,\omega\rangle$, $\omega\in S^2$; $e(x)=e^{2\pi ix}$. Functions $G(\omega,t)$ on $S^2\times\mathbb R$; $\hat G(\omega,\rho)=\int G(\omega,t)e(-\rho t)dt$; $\|G\|$ is the norm of $L^2(S^2\times\mathbb R,d\sigma\,dt)$. $\mathcal D_H$: dyadic cubes of $\mathbb R^4$ of side $H$ (half open), $\mathcal D_H^v=\mathcal D_H+v$. $\#$ = cardinality. Constants $C,c>0$ depend only on the profile, on displayed parameters and on the roughness constants below, *never* on the point sets, on $u$, $U$, on the scales or their number.
$$\beta'=\tfrac1{50},\qquad\gamma=\tfrac1{2000},\qquad\beta=\tfrac1{100}\ (\le\beta'-12\gamma).$$

**Contacts.** For $\Delta=(\Delta y,\Delta r)$ with $\Delta y\ne0\ne\Delta r$ let $\mathsf h(\Delta)=\big||\Delta y|-|\Delta r|\big|$ and $\mathsf e(\Delta)=-\mathrm{sgn}(\Delta r)\frac{\Delta y}{|\Delta y|}\in S^2$. Then $|\pi_{\mathsf e(\Delta)}(\Delta)|=\mathsf h(\Delta)$ and $|\pi_{-\mathsf e(\Delta)}(\Delta)|=|\Delta y|+|\Delta r|$.

**Profile.** $\phi$ is a Schwartz function on $\mathbb R$ with $\mathrm{supp}\,\hat\phi\subset I_0=[c_0,C_0]\subset(0,\infty)$; $\iota\in C_c^\infty((\frac{c_0}2,2C_0))$, $0\le\iota\le1$, $\iota=1$ on $I_0$. For a function $\mathbf a$ on $S^2$ put $g_{P,\mathbf a}(\omega,t)=\mathbf a(\omega)\phi(t-\pi_\omega(P))$.

**Roughness.** $\mathbf a$ has *roughness* $K\ge1$ (with constants $C_j$) if all products of $j$ infinitesimal rotations applied to $\mathbf a$ are $\le C_jK^j$, $j=0,1,2,\dots$. If $|\mathbf a_i|\le1$ and $\mathbf a_i$ has roughness $K_i$ with constants $C_j$ independent of $i$, then $\prod_{i\le n}\mathbf a_i$ has roughness $\sum K_i$ with constants *independent of $n$*: by Leibniz' rule a $j$-th derivative is a sum over all assignments of the $j$ derivatives to the factors, a term is $\le C'_j\prod K_i^{j_i}$ ($\sum j_i=j$), and the sum over the assignments of $\prod K_i^{j_i}$ is $(\sum K_i)^j$.

**Isometry.** For $G$ with frequencies $\rho$ in $[\frac{c_0}2,2C_0]$ let $(\mathcal VG)^\wedge(\rho\omega)=\rho^{-1}\hat G(\omega,\rho)$, a function on $\mathbb R^3$. By Plancherel $\|\mathcal VG\|_{L^2(\mathbb R^3)}=\|G\|$, and
$$\mathcal Vg_{P,\mathbf a}(x)=\int_0^\infty\rho\hat\phi(\rho)e(-\rho r)\int_{S^2}\mathbf a(\omega)e(\rho\langle x-y,\omega\rangle)\,d\sigma(\omega)\,d\rho .\tag{1.1}$$

---

## 2. Counting contacts

For $X=(x,x_0)\in\mathbb R^4$ let $\mathsf q(X)=|x|^2-x_0^2$, with bilinear form $\langle X,Y\rangle_{\mathsf q}$.

**Lemma 2.1 (four contacts).** There are absolute $c_3,C$ such that the following holds. Let $0<\delta_1\le1\le\epsilon$, $\varrho>0$, $\epsilon\le c_3\delta_1\varrho$, $P_1,\dots,P_4\in\mathbb R^4$, and let $\mathcal S$ be a separated subset of a cube of side $H$ such that for every $P\in\mathcal S$ the vectors $\Delta_i=P_i-P$ satisfy
$$|\Delta y_i|\ge\varrho,\qquad\mathsf h(\Delta_i)\le\epsilon\quad(1\le i\le4),\qquad\big|\det\big((\mathsf e(\Delta_i),1)\big)_{i\le4}\big|\ge\delta_1 .$$
Then $\#\mathcal S\le C\big(1+\frac H{\delta_1\varrho}\big)^4\big(\frac\epsilon{\delta_1}\big)^4$.

*Proof.* Let $P,\tilde P\in\mathcal S$, $X=\tilde P-P=(x,x_0)$, $s_i=|\Delta y_i|$, $e_i=\mathsf e(\Delta_i)$, $\sigma_i=\mathrm{sgn}(\Delta r_i)$. Then $\Delta y_i=-\sigma_is_ie_i$ and $|\Delta r_i-\sigma_is_i|=\mathsf h(\Delta_i)\le\epsilon$. Hence $\langle\Delta_i,X\rangle_{\mathsf q}=-\sigma_is_i\langle e_i,x\rangle-\Delta r_ix_0=-\sigma_is_i\pi_{e_i}(X)+O(\epsilon|X|)$. Also $|\mathsf q(\Delta_i)|\le\epsilon(2s_i+\epsilon)$ and, as $\tilde P\in\mathcal S$, $|\mathsf q(\Delta_i-X)|\le\epsilon(2s_i+2|X|+\epsilon)$. From $\mathsf q(\Delta_i-X)=\mathsf q(\Delta_i)-2\langle\Delta_i,X\rangle_{\mathsf q}+\mathsf q(X)$ we get $2s_i|\pi_{e_i}(X)|\le|X|^2+C\epsilon|X|+C\epsilon s_i+C\epsilon^2$, so (since $s_i\ge\varrho\ge\epsilon$)
$$|\pi_{e_i}(X)|\le\frac{|X|^2}{2\varrho}+\frac{C\epsilon|X|}\varrho+C\epsilon .$$
The matrix with rows $(e_i,1)$ maps $X$ to $(\pi_{e_i}(X))_i$; its entries are $\le1$ and $|\det|\ge\delta_1$, so $|X|\le C\delta_1^{-1}\max_i|\pi_{e_i}(X)|$. If $|X|\le c_3\delta_1\varrho$ with $c_3$ small, the first two terms are absorbed and $|X|\le C\epsilon/\delta_1$. So a subset of $\mathcal S$ of diameter $\le c_3\delta_1\varrho$ has at most $C(\epsilon/\delta_1)^4$ points; cover the cube by $C(1+H/(\delta_1\varrho))^4$ such sets. $\square$

**Lemma 2.2 (spread directions).** There are absolute $C_4,c>0$: if $0<\tau\le\delta<1$ and $\Xi\subset S^2$ is $\tau$-separated with $n_*=\#\Xi\ge C_4\delta\tau^{-2}$, then at least $(n_*/2)^4$ quadruples in $\Xi^4$ satisfy $|\det((e_i,1))_{i\le4}|\ge\frac12\delta^4$.

*Proof.* A set $Y\subset S^2$ contains at most $C\tau^{-2}\sigma(\{\mathrm{dist}(\cdot,Y)\le\tau\})$ points of $\Xi$. For a cap of radius $\delta$ and for $\{e:\mathrm{dist}(e,\Pi)\le\delta\}$, $\Pi$ a plane, this is $\le C\delta\tau^{-2}\le n_*/8$ (the $\sigma$-measure of $\{\mathrm{dist}(e,\Pi)\le2\delta\}$ is $\le8\pi\delta$ by Archimedes). Choose $e_1$ arbitrarily, $e_2$ with $|e_2-e_1|>\delta$, $e_3$ with $|e_3-e_1|,|e_3-e_2|>\delta$, and $e_4$ at distance $>\delta$ from the plane of $e_1,e_2,e_3$: at least $n_*\cdot\frac78n_*\cdot\frac34n_*\cdot\frac78n_*\ge(n_*/2)^4$ choices. The determinant is $\pm\det(e_2-e_1,e_3-e_1,e_4-e_1)$, of modulus $2\,\mathrm{area}(e_1e_2e_3)\,\mathrm{dist}(e_4,\Pi)$; a triangle inscribed in a circle of radius $\le1$ with sides $>\delta$ has area $\ge\delta^3/4$. $\square$

For a finite set $A\subset S^2$ and $\tau>0$ let $\mathsf N_\tau(A)$ be the least number of balls of radius $\tau$ that cover $A$. If $\Xi\subset A$ is a maximal $\tau$-separated subset, then $\mathsf N_\tau(A)\le\#\Xi\le C\tau^{-2}$.

**Lemma 2.3 (contacts inside one shell).** There is an absolute $C$ such that for every separated $\mathcal C$ in a cube of side $H\ge1$ with $n=\#\mathcal C\le H^{1+2\gamma}$ the following holds. For $P\in\mathcal C$ let $\mathcal C_P=\{P_1\in\mathcal C:|P_1-P|\ge H^{1-4\gamma},\ \mathsf h(P_1-P)\le H^{8\gamma}\}$, $\tau_0=H^{-\frac12+6\gamma}$ and $N(P)=\mathsf N_{\tau_0}(\{\mathsf e(P_1-P):P_1\in\mathcal C_P\})$. Then
$$\sum_{P\in\mathcal C}N(P)\le CH^{1-\beta'}n .$$

*Proof.* For $H\le C$ this is trivial; let $H$ be large. Points with $N(P)<H^{1-\beta'}$ contribute at most $H^{1-\beta'}n$. Let $\mathcal C^*$ be the set of the other points. For $P\in\mathcal C^*$ choose a maximal $\tau_0$-separated set $\Xi_P$ of directions $\mathsf e(P_1-P)$, $P_1\in\mathcal C_P$, and one $P_1$ for each direction; $\#\Xi_P\ge H^{1-\beta'}$. Put $\delta=C_4^{-1}H^{-\beta'}$; then $\delta\ge\tau_0$ and $C_4\delta\tau_0^{-2}=H^{1-\beta'-12\gamma}\le\#\Xi_P$. By Lemma 2.2 there are at least $(\frac12H^{1-\beta'})^4$ quadruples $(P_1,\dots,P_4)\in\mathcal C_P^4$ whose directions have determinant $\ge\delta_1:=\frac12\delta^4$.
Conversely, let $(P_1,\dots,P_4)\in\mathcal C^4$ be given. For $P_i\in\mathcal C_P$, $|\Delta_i|\le2|\Delta y_i|+\mathsf h(\Delta_i)$, so $|\Delta y_i|\ge\frac13H^{1-4\gamma}=:\varrho$. Lemma 2.1 with $\epsilon=H^{8\gamma}$ ($\le c_3\delta_1\varrho$, as $4\beta'+12\gamma<1$) shows that at most $C(\delta^{-4}H^{4\gamma})^4(H^{8\gamma}\delta^{-4})^4\le CH^{48\gamma+32\beta'}$ points $P$ belong to this quadruple. Therefore $\#\mathcal C^*\cdot\frac1{16}H^{4-4\beta'}\le Cn^4H^{48\gamma+32\beta'}$, and as $N(P)\le C\tau_0^{-2}\le CH$ and $n^3\le H^{3+6\gamma}$,
$$\sum_{P\in\mathcal C^*}N(P)\le CH\cdot n\cdot n^3H^{-4+48\gamma+36\beta'}\le Cn\,H^{54\gamma+36\beta'}\le CnH^{1-\beta'},$$
because $54\gamma+37\beta'<1$. $\square$

**Lemma 2.4 (contacts of small spheres with large ones).** Let $t\ge1$, let $\mathcal Z$ be a separated set in a cube of side $t$ with $n=\#\mathcal Z\le t^{1+2\gamma}$, and $\mathcal A\subset\mathbb R^4$ finite such that $|\Delta y|\ge t$ for $\Delta=P-P'$ whenever $P\in\mathcal A$, $P'\in\mathcal Z$ and $\mathsf h(\Delta)\le t^{8\gamma}$. Put $\tau_0=t^{-\frac12+6\gamma}$, $N(P')=\mathsf N_{\tau_0}(\{\mathsf e(P-P'):P\in\mathcal A,\mathsf h(P-P')\le t^{8\gamma}\})$. Then with an absolute $C$
$$\sum_{P'\in\mathcal Z}N(P')\le Ct^{1-\beta'}(n+\#\mathcal A).$$

*Proof.* Let $t$ be large, $A=\#\mathcal A$. If $A\ge t^{1+3\beta'}$, the left side is $\le Ct\,n\le Ct^{2+2\gamma}\le Ct^{1-\beta'}A$. Let $A<t^{1+3\beta'}$. Points with $N(P')<t^{1-\beta'}$ contribute $\le t^{1-\beta'}n$. Let $\mathcal Z^*$ be the set of the others. As before each $P'\in\mathcal Z^*$ belongs to at least $(\frac12t^{1-\beta'})^4$ quadruples in $\mathcal A^4$ with determinant $\ge\frac12\delta^4$, $\delta=C_4^{-1}t^{-\beta'}$, and by Lemma 2.1 with $H=\varrho=t$, $\epsilon=t^{8\gamma}$ a quadruple belongs to at most $C\delta^{-32}t^{32\gamma}$ points $P'\in\mathcal Z$. So $\#\mathcal Z^*\le CA^4t^{-4+36\beta'+32\gamma}$ and
$$\sum_{P'\in\mathcal Z^*}N(P')\le Ct\,\#\mathcal Z^*\le CA\cdot A^3t^{-3+36\beta'+32\gamma}\le CA\,t^{45\beta'+32\gamma}\le CAt^{1-\beta'},$$
because $46\beta'+32\gamma<1$. $\square$

*(Why caps and not points are counted: four light cones with vertices in general position meet in $O(1)$ points, but the light cones with vertices on a circle all pass through a hyperbola. In that example the contact directions of a point fill a curve, i.e. only $H^{1/2}$ caps.)*

---

## 3. Wave packets at scale $H$

Let $H\ge100$, $D=H^{1/2}$, $P_0\in\mathbb R^4$ (the *base point*). $\Theta$: a maximal $D^{-1}$-separated subset of $S^2$, $\#\Theta\le CH$; $\lambda_\theta\ge0$ ($\theta\in\Theta$) smooth, supported in $|\omega-\theta|\le2/D$, of roughness $D$, with $\sum_\theta\lambda_\theta^2=1$. For $\omega$ near $\theta$ write $\omega=\omega_\theta(v)=\theta\sqrt{1-|v|^2/D^2}+v/D$, $v\in\theta^\perp\cong\mathbb R^2$; $d\sigma=D^{-2}\langle\omega,\theta\rangle^{-1}dv$. For $P=(y,r)$, $P_0=(y_0,r_0)$ put
$$\kappa_\theta(P)=\Big(\pi_\theta(P-P_0),\ \tfrac1D(y-y_0)_{\perp\theta}\Big)\in\mathbb R\times\theta^\perp\cong\mathbb R^3,\qquad a_\theta(P)=D^{-2}\langle y-y_0,\theta\rangle .$$
Then, with $\kappa_D(v)=D^2(1-\sqrt{1-|v|^2/D^2})$ (all derivatives bounded on $|v|\le3$ uniformly in $D\ge10$),
$$\pi_{\omega_\theta(v)}(P-P_0)=\langle\kappa_\theta(P),(1,v)\rangle-a_\theta(P)\kappa_D(v).\tag{3.1}$$
Let $\ell_0=16C_0$, $\mathsf K=\ell_0^{-1}\mathbb Z^3$. For $\theta\in\Theta$, $\kappa\in\mathsf K$ define $w_{\theta\kappa}$ by
$$\hat w_{\theta\kappa}(\omega,\rho)=\ell_0^{-3/2}D\rho\,\langle\omega,\theta\rangle^{1/2}\lambda_\theta(\omega)\iota(\rho)\,e\big(-\rho[\pi_\omega(P_0)+\langle\kappa,(1,v)\rangle]\big),\quad\omega=\omega_\theta(v),\qquad c_{\theta\kappa}(G)=\langle G,w_{\theta\kappa}\rangle .$$

**Lemma 3.1 (tight frame).** (i) $\sum_{\theta,\kappa}|c_{\theta\kappa}(G)|^2=\int\!\!\int\iota^2|\hat G|^2\le\|G\|^2$; hence $\|\sum c_{\theta\kappa}w_{\theta\kappa}\|\le(\sum|c_{\theta\kappa}|^2)^{1/2}$ for all sequences. (ii) If $G$ has frequencies in $I_0$, then $\sum_\kappa c_{\theta\kappa}(G)w_{\theta\kappa}=\lambda_\theta^2G$ for every $\theta$.

*Proof.* Substitute $\zeta=\rho v$, $d\sigma\,d\rho=D^{-2}\langle\omega,\theta\rangle^{-1}\rho^{-2}d\zeta\,d\rho$. Then $c_{\theta\kappa}(G)=\int A_\theta(\rho,\zeta)\,\ell_0^{-3/2}e(\langle\kappa,(\rho,\zeta)\rangle)d\rho\,d\zeta$ with $A_\theta=D^{-1}\rho^{-1}\langle\omega,\theta\rangle^{-1/2}\lambda_\theta\iota\,\hat G(\omega,\rho)e(\rho\pi_\omega(P_0))$. $A_\theta$ is supported in $\frac{c_0}2\le\rho\le2C_0$, $|\zeta|\le4C_0$, inside a cube of side $\ell_0$, for which $\{\ell_0^{-3/2}e(-\langle\kappa,\cdot\rangle)\}_{\kappa\in\mathsf K}$ is an orthonormal basis. So $\sum_\kappa|c_{\theta\kappa}(G)|^2=\|A_\theta\|_2^2=\int\!\!\int\lambda_\theta^2\iota^2|\hat G|^2d\sigma d\rho$, and $\sum_\kappa c_{\theta\kappa}(G)\hat w_{\theta\kappa}=D\rho\langle\omega,\theta\rangle^{1/2}\lambda_\theta\iota\,e(-\rho\pi_\omega(P_0))A_\theta=\lambda_\theta^2\iota^2\hat G$. Sum over $\theta$; the second part of (i) is duality. $\square$

**Lemma 3.2 (packets).** Let $|P-P_0|\le4H$ and let $\mathbf a$ have roughness $D$. Then $|c_{\theta\kappa}(g_{P,\mathbf a})|\le C_ND^{-1}(1+|\kappa-\kappa_\theta(P)|)^{-N}$ for all $N$.

*Proof.* $\hat g_{P,\mathbf a}(\omega,\rho)=\mathbf a(\omega)\hat\phi(\rho)e(-\rho\pi_\omega(P))$. By (3.1) $c_{\theta\kappa}(g_{P,\mathbf a})=D^{-1}\int\Phi(\rho,\zeta)e(\langle\kappa-\kappa_\theta(P),(\rho,\zeta)\rangle)d\rho d\zeta$, $\Phi=\ell_0^{-3/2}\rho^{-1}\langle\omega,\theta\rangle^{-1/2}\lambda_\theta\mathbf a\hat\phi(\rho)e(\rho a_\theta(P)\kappa_D(\zeta/\rho))$. As $|a_\theta(P)|\le4$, and $v$-derivatives of $\lambda_\theta\mathbf a$ are bounded, $\Phi$ has bounded support and bounded derivatives. Integrate by parts. $\square$

**Lemma 3.3 (trivial bound).** Let $\mathcal C$ be a finite set in a cube of side $H\ge2$ with $\#(\mathcal C\cap\mathcal B)\le u\varrho$ for all balls $\mathcal B$ of radius $\varrho\in[1,4H]$, and $|G_P(\omega,t)|\le(1+|t-\pi_\omega(P)|)^{-4}$ for $P\in\mathcal C$. Then $\|\sum_{P\in\mathcal C}G_P\|^2\le Cu\log(2H)\#\mathcal C$.

*Proof.* $|\langle G_P,G_{P'}\rangle|\le C\int_{S^2}(1+|\Delta r+\langle\Delta y,\omega\rangle|)^{-4}d\sigma=2\pi C\int_{-1}^1(1+|\Delta r+|\Delta y|\tau|)^{-4}d\tau\le C(1+|\Delta|)^{-1}$, $\Delta=P-P'$. The row sums are $\le C\sum_{V\le4H\text{ dyadic}}uV\cdot V^{-1}$. $\square$

**Lemma 3.4 (deletion).** Let $\mathcal C$, $H\ge100$, $u$ be as in Lemma 3.3, $P_0$ the centre of the cube, $R\ge1$, and for $\theta\in\Theta$ let $\mathfrak b_\theta:\mathbb R^3\to[0,1]$ be Lipschitz with constant $1/R$. Put $\mathbf m(P,\omega)=\sum_\theta\lambda_\theta(\omega)^2\mathfrak b_\theta(\kappa_\theta(P))$; this is a function with values in $[0,1]$ and roughness $D$ in $\omega$. If $|a_P|\le1$ and the $\mathbf a_P$ have roughness $D$, then
$$\Big\|\sum_{P\in\mathcal C}a_Pg_{P,\mathbf m(P,\cdot)\mathbf a_P}\Big\|\le\Big(\sum_{\theta,\kappa}\mathfrak b_\theta(\kappa)^2\Big|c_{\theta\kappa}\Big(\sum_{P\in\mathcal C}a_Pg_{P,\mathbf a_P}\Big)\Big|^2\Big)^{1/2}+CR^{-1}\big(u\log(2H)\,\#\mathcal C\big)^{1/2}.$$

*Proof.* Let $\mathrm{Op}\,G=\sum_{\theta\kappa}\mathfrak b_\theta(\kappa)c_{\theta\kappa}(G)w_{\theta\kappa}$. By Lemma 3.1(i) $\|\mathrm{Op}\,G\|\le(\sum\mathfrak b_\theta(\kappa)^2|c_{\theta\kappa}(G)|^2)^{1/2}$. By Lemma 3.1(ii), for $g=g_{P,\mathbf a_P}$, $\mathrm{Op}\,g=\mathbf m(P,\cdot)g+E_P$, $E_P=\sum_{\theta\kappa}(\mathfrak b_\theta(\kappa)-\mathfrak b_\theta(\kappa_\theta(P)))c_{\theta\kappa}(g)w_{\theta\kappa}$. We have $w_{\theta\kappa}(\omega,t)=D\langle\omega,\theta\rangle^{1/2}\lambda_\theta(\omega)\phi_4(t-\pi_\omega(P_0)-\langle\kappa,(1,v)\rangle)$ with a fixed Schwartz function $\phi_4$, and for $t=\pi_\omega(P)+x$ the argument is $x-\langle\kappa-\kappa_\theta(P),(1,v)\rangle-a_\theta(P)\kappa_D(v)=x+O(1+|\kappa-\kappa_\theta(P)|)$. With Lemma 3.2 and the Lipschitz condition, $|E_P(\omega,\pi_\omega(P)+x)|\le\sum_\theta\lambda_\theta(\omega)\sum_\kappa CR^{-1}(1+|\kappa-\kappa_\theta(P)|)^{-10}(1+|x|)^{-4}\le CR^{-1}(1+|x|)^{-4}$. Apply Lemma 3.3 to $\sum a_PE_P$. $\square$

**In particular** (as $\mathfrak b_\theta\le1$, Lemma 3.1(i)) deletion costs nothing in $L^2$ except the additive error.

---

## 4. Three analytic lemmas

**Lemma 4.1 (scalar products).** Let $\Delta=P_1-P_2$, $V=|\Delta|\ge1$, and let $\mathbf a_1,\mathbf a_2$ have roughness $V^{1/2}$. Then for every $N$
$$|\langle g_{P_1,\mathbf a_1},g_{P_2,\mathbf a_2}\rangle|\le C_NV^{-1}(1+\mathsf h(\Delta))^{-N}.$$
If in addition $\mathbf a_1\overline{\mathbf a_2}=0$ on $\{|\omega-\mathsf e(\Delta)|\le\alpha\}$ for some $\alpha\in[V^{-1/2},2]$, the right side may be multiplied by $(\alpha V^{1/2})^{-N}$.

*Proof.* The scalar product is $\int_{S^2}\mathbf a(\omega)\Psi(f(\omega))d\sigma$, $\mathbf a=\mathbf a_1\overline{\mathbf a_2}$, $f(\omega)=\pi_\omega(\Delta)$, $\Psi(x)=\int\phi(s)\overline{\phi(s+x)}ds$. $\hat\Psi$ has compact support in $\mathbb R\setminus0$, so $\Psi=\Psi_N^{(N)}$ with Schwartz functions $\Psi_N$. If $|\Delta y|\le V/4$, then $|f|\ge V/2$ and everything is $O(V^{-3N})$, while $\mathsf h\le V$, $\alpha V^{1/2}\le2V^{1/2}$. Let $|\Delta y|>V/4$, $\nu=\Delta y/|\Delta y|$. Use a smooth partition of unity on $S^2$: pieces $\chi_0^\pm$ on $|\omega\mp\nu|\le2V^{-1/2}$ and $\chi_i^\pm$ ($i\ge1$) on $|\omega\mp\nu|\asymp2^iV^{-1/2}\lesssim1$, of roughness $C2^{-i}V^{1/2}$. On the support of $\chi_i^\pm$, $i\ge1$, $|\nabla f|\ge c2^iV^{1/2}$, and the vector field $|\nabla f|^{-2}\nabla f$ has size $\le C2^{-i}V^{-1/2}$ and derivatives which cost $C2^{-i}V^{1/2}$ each. Integrating by parts $5N$ times (each time $\Psi_{k}$ is integrated once, and the amplitude is differentiated at the cost $\le CV^{1/2}$) we obtain
$$\Big|\int\mathbf a\chi_i^\pm\Psi(f)\Big|\le C_N2^{-5iN}\cdot2^{2i}V^{-1}\sup_{\mathrm{supp}\chi_i^\pm}(1+|f|)^{-N}\qquad(i\ge0).$$
On $\mathrm{supp}\,\chi_i^\pm$, $|f(\omega)-f(\pm\nu)|=\frac12|\Delta y||\omega\mp\nu|^2\le C2^{2i}$, so $(1+|f|)^{-1}\le C2^{2i}(1+|f(\pm\nu)|)^{-1}$. One of the points $\pm\nu$ is $\mathsf e(\Delta)$, where $|f|=\mathsf h(\Delta)$; at the other one $|f|\ge V$. Summing over $i$ gives the first claim. For the second one, near $\mathsf e(\Delta)$ only $i$ with $2^{i+1}V^{-1/2}\ge\alpha$ occur, and near $-\mathsf e(\Delta)$ use $|f|\ge V$ and $V^{-3N}\le C(\alpha V^{1/2})^{-N}(1+\mathsf h)^{-N}V^{-N}$ (with $3N$ in place of $N$). $\square$

**Lemma 4.2 ($L^1$ in physical space).** Let $P=(y,r)$, $r\ge1$, $1\le D^2\le4r$, and let $\mathbf a$ have roughness $D$ and support in a cap of radius $2/D$. Then $\|r\,\mathcal Vg_{P,\mathbf a}\|_{L^1(\mathbb R^3)}\le Cr^2D^{-2}$. If $\mathbf a$ has roughness $2r^{1/2}$ (no condition on the support), the norm is $\le Cr^2$.

*Proof.* Let $K=\max(10,r^{1/2})$ and take the functions $\lambda_\sigma$ of Section 3 with $K$ in place of $D$: $\mathbf a=\sum_\sigma\mathbf a\lambda_\sigma^2$, with at most $C(1+K^2/D^2)\le Cr/D^2$ (resp. $Cr$) non-zero terms (for $r\le100$ all numbers are $\asymp1$). For one $\sigma$ write $\xi=\rho\omega=\xi_1\sigma+K^{-1}\zeta$, $\zeta\perp\sigma$. On the support $\xi_1\asymp1$, $|\zeta|\le C$, and $r(|\xi|-\xi_1)=\frac r{K^2}\frac{|\zeta|^2}{|\xi|+\xi_1}$. So the Fourier transform of $r\mathcal Vg_{P,\mathbf a\lambda_\sigma^2}$, which is $r\rho^{-1}\mathbf a\lambda_\sigma^2\hat\phi(\rho)e(-\rho r-\langle y,\xi\rangle)$, equals $r\,e(-r\xi_1-\langle y,\xi\rangle)\Phi(\xi_1,\zeta)$ with $\Phi$ of bounded support and with bounded derivatives. Hence $r\mathcal Vg_{P,\mathbf a\lambda_\sigma^2}(x)=rK^{-2}\check\Phi(\langle x-y,\sigma\rangle-r,K^{-1}(x-y)_{\perp\sigma})$, with $L^1$ norm $\le Cr$. $\square$

**Lemma 4.3 (comparison).** Let $K_{P,\mathbf a}(x)=\mathbf a(\frac{x-y}{|x-y|})\phi(|x-y|-r)$, $r\ge1$, $\mathbf a$ of roughness $K$. There is an absolute $J_0$ with $\|K_{P,\mathbf a}-i\,r\,\mathcal Vg_{P,\mathbf a}\|_{L^1(\mathbb R^3)}\le CK^{J_0}r$.

*Proof.* Let $x-y=\sigma\nu$, $|\nu|=1$. For $\sigma\ge r/2$ and $\rho\sigma\ge1$ stationary phase ([A, Lemma 2.1] with $s=1$) gives $\int_{S^2}\mathbf a(\omega)e(\lambda\langle\nu,\omega\rangle)d\sigma=\sum_\pm e(\pm\lambda)\beta_\pm(\lambda)$, $\beta_\pm(\lambda)=\mp i\lambda^{-1}\mathbf a(\pm\nu)+\mathrm{rem}_\pm$, $|\partial^j\mathrm{rem}_\pm|\le CK^{J_0}\lambda^{-2-j}$. Insert this into (1.1) and integrate by parts in $\rho$: the main term with $+$ is $-i\frac r\sigma\mathbf a(\nu)\phi(\sigma-r)$; the remainder is $\le CK^{J_0}r\sigma^{-2}(1+|\sigma-r|)^{-9}$; the terms with $-$ have phase $-\rho(\sigma+r)$ and are $\le CK^{J_0}(\sigma+r)^{-9}$. As $|\frac r\sigma-1|\le2|\sigma-r|/r$, multiplication by $i$ gives $K_{P,\mathbf a}$ up to an error of $L^1$ norm $\le CK^{J_0}r$. For $\sigma<r/2$ (or $\rho\sigma<1$, i.e. bounded $\sigma$ and $r$) integrate by parts in $\rho$ with the phase $\rho(\sigma\langle\nu,\omega\rangle-r)$; both functions are $O(r^{-9})$. $\square$

If $\hat\phi$ is supported in $-I_0$, the complex conjugates satisfy the same statement; so sums of $K_{P,\mathbf a}$ with such a profile are complex conjugates of sums of the type considered here.

---

## 5. One shell

**Scales.** Let $X<L$ be dyadic, $X\ge X_*$ (a large absolute constant). Put $H_0=X$ and $H_j=\min(L,\text{largest dyadic number}\le H_{j-1}^{1+\gamma})$, until $H_J=L$. Then $H_j\ge4H_{j-1}$ for $j<J$, $H_J\ge2H_{J-1}$, and $H_{j-1}\ge H_j^{1-\gamma}$. For $v\in\mathbb R^4$ a point $P$ is *good* if for every $1\le j\le J$ its distance from the boundary of the cube of $\mathcal D^v_{H_{j-1}}$ containing it is $\ge H_j^{1-4\gamma}$. For $v$ uniformly distributed in $[0,L)^4$ the probability that $P$ is not good is at most $\sum_j8H_j^{1-4\gamma}/H_{j-1}\le CX^{-3\gamma}$.

**Density condition** (with $u\ge1$): $\mathcal P\subset\mathbb R^3\times[L,2L)$ is finite, separated, and
$$\#(\mathcal P\cap\mathcal B)\le2u\varrho\quad\text{for every ball }\mathcal B\text{ of radius }\varrho\in[1,L]\text{ which meets }\mathcal P.\tag{5.1}$$
Covering by smaller balls we get $\#(\mathcal P\cap\mathcal B)\le Cu\varrho$ for all balls of radius $\varrho\in[1,40L]$.

**Proposition 5.1 (ladder).** Let $\mathcal P$ satisfy (5.1) with $u\le X^{\gamma/2}$ and consist of good points. Let $|a_P|\le1$, and let $\mathbf a_P$, $|\mathbf a_P|\le1$, have roughness $X^{1/2}$. There are $\mathbf m_P:S^2\to[0,1]$ of roughness $L^{1/2}$ (with absolute constants) such that
$$\text{(i)}\ \sum_{P\in\mathcal P}\|r_P\mathcal Vg_{P,(1-\mathbf m_P)\mathbf a_P}\|_{L^1(\mathbb R^3)}\le CX^{-\beta}L^2\#\mathcal P,$$
$$\text{(ii)}\ \Big(\sum_{Q\in\mathcal D_L^v}\Big\|\sum_{P\in\mathcal P\cap Q}a_Pg_{P,\mathbf m_P\mathbf a_P}\Big\|^2\Big)^{1/2}\le\Big(\sum_{Q\in\mathcal D_X^v}\Big\|\sum_{P\in\mathcal P\cap Q}a_Pg_{P,\mathbf a_P}\Big\|^2\Big)^{1/2}+CX^{-\gamma/2}(\#\mathcal P)^{1/2}.$$

*Proof.* We define $\mathbf a_P^{(0)}=\mathbf a_P$, $\mathbf a_P^{(j)}=\mathbf m_j(P,\cdot)\mathbf a_P^{(j-1)}$, $\mathbf m_P=\prod_{j\le J}\mathbf m_j(P,\cdot)$. Fix $j$, $H=H_j$, $D=H^{1/2}$, $R=H^\gamma$, $Q\in\mathcal D_H^v$, $\mathcal C=\mathcal P\cap Q$, and use Section 3 with the centre of $Q$ as base point. The *subcubes* are the cubes $Q'\in\mathcal D^v_{H_{j-1}}$, $Q'\subset Q$. For $\theta\in\Theta$ let
$$\mathcal R_\theta=\{\kappa\in\mathbb R^3:\text{there are }P,P'\in\mathcal C\text{ in different subcubes with }|\kappa-\kappa_\theta(P)|\le R,\ |\kappa-\kappa_\theta(P')|\le R\},$$
$\mathfrak b_\theta(\kappa)=\min(1,\mathrm{dist}(\kappa,\mathcal R_\theta)/R)$ ($=1$ if $\mathcal R_\theta=\emptyset$), and $\mathbf m_j(P,\omega)=\sum_\theta\lambda_\theta(\omega)^2\mathfrak b_\theta(\kappa_\theta(P))$. By Section 1 all $\mathbf a_P^{(j)}$ have roughness $C(X^{1/2}+\sum_{i\le j}H_i^{1/2})\le C'H_j^{1/2}$, with constants independent of $j$.

*(ii)* Write $g_{Q'}=\sum_{P\in\mathcal P\cap Q'}a_Pg_{P,\mathbf a_P^{(j-1)}}$. Let $\mathfrak b_\theta(\kappa)>0$. Then $\kappa\notin\mathcal R_\theta$, so all $P\in\mathcal C$ with $|\kappa-\kappa_\theta(P)|\le R$ lie in one subcube $Q'_{\theta\kappa}$, and $c_{\theta\kappa}(\sum_{Q'}g_{Q'})=c_{\theta\kappa}(g_{Q'_{\theta\kappa}})+e_{\theta\kappa}$, where $e_{\theta\kappa}$ collects points with $|\kappa-\kappa_\theta(P)|>R$. By Lemma 3.2 and Cauchy–Schwarz
$$\sum_{\theta,\kappa}|e_{\theta\kappa}|^2\le\#\mathcal C\sum_{P\in\mathcal C}\sum_\theta\sum_{|\kappa-\kappa_\theta(P)|>R}C_ND^{-2}(1+|\kappa-\kappa_\theta(P)|)^{-2N}\le C_NR^{-N}(\#\mathcal C)^2\le CH^{-1}\#\mathcal C,$$
since $\#\mathcal C\le CuH\le H^2$ and $N$ may be taken $\ge3/\gamma$. By Lemma 3.1(i) $\sum_{\theta,\kappa}|c_{\theta\kappa}(g_{Q'_{\theta\kappa}})|^2\le\sum_{Q'}\sum_{\theta,\kappa}|c_{\theta\kappa}(g_{Q'})|^2\le\sum_{Q'}\|g_{Q'}\|^2$. With Lemma 3.4 (density constant $Cu\le CH^{\gamma/2}$, $R^{-1}(u\log(2H))^{1/2}\le CH^{-\gamma/2}$)
$$\Big\|\sum_{P\in\mathcal C}a_Pg_{P,\mathbf a_P^{(j)}}\Big\|\le\Big(\sum_{Q'\subset Q}\|g_{Q'}\|^2\Big)^{1/2}+CH_j^{-\gamma/2}(\#\mathcal C)^{1/2}.$$
Take the $\ell^2$ norm over $Q\in\mathcal D_{H_j}^v$ (Minkowski) and iterate over $j$; $\sum_jH_j^{-\gamma/2}\le CX^{-\gamma/2}$.

*(i)* $(1-\mathbf m_P)\mathbf a_P=\sum_j(1-\mathbf m_j(P,\cdot))\mathbf a_P^{(j-1)}$ and $1-\mathbf m_j(P,\cdot)=\sum_{\theta\in\Theta_P}\lambda_\theta^2(1-\mathfrak b_\theta(\kappa_\theta(P)))$, $\Theta_P=\{\theta:\mathfrak b_\theta(\kappa_\theta(P))<1\}$. By Lemma 4.2 ($D^2=H_j\le L\le r_P$) each $\theta\in\Theta_P$ contributes at most $CL^2/H_j$. So it suffices to show
$$\sum_{P\in\mathcal C}\#\Theta_P\le CH_j^{1-\beta}\#\mathcal C .\tag{5.2}$$
Let $\theta\in\Theta_P$. There is $\kappa\in\mathcal R_\theta$ with $|\kappa-\kappa_\theta(P)|<R$, and two points of $\mathcal C$ in different subcubes with $\kappa_\theta$ within $R$ of $\kappa$; at least one of them, $P_1$, is not in the subcube of $P$. As $P$ is good, $|P_1-P|\ge H^{1-4\gamma}$. For $\Delta=P_1-P$ we have $|\kappa_\theta(P_1)-\kappa_\theta(P)|\le2R$, i.e. $|\Delta r+\langle\Delta y,\theta\rangle|\le2R$, $|\Delta y_{\perp\theta}|\le2RH^{1/2}$. Hence $|\Delta|\le2|\Delta y|+2R$, $|\Delta y|\ge\frac13H^{1-4\gamma}$, $0\le|\Delta y|-|\langle\Delta y,\theta\rangle|\le|\Delta y_{\perp\theta}|^2/|\Delta y|\le12H^{6\gamma}$, so $\mathsf h(\Delta)\le12H^{6\gamma}+2H^\gamma\le H^{8\gamma}$; the numbers $\Delta r$ and $\langle\Delta y,\theta\rangle$ have opposite signs, so $|\theta-\mathsf e(\Delta)|\le2|\Delta y_{\perp\theta}|/|\Delta y|\le12H^{-\frac12+5\gamma}\le\tau_0=H^{-\frac12+6\gamma}$. In the notation of Lemma 2.3, $P_1\in\mathcal C_P$ and $\Theta_P$ is covered by $N(P)$ balls of radius $2\tau_0$, each containing at most $C(\tau_0D)^2=CH^{12\gamma}$ points of $\Theta$. Since $\#\mathcal C\le CuH\le H^{1+2\gamma}$, Lemma 2.3 gives $\sum_{\mathcal C}\#\Theta_P\le CH^{12\gamma}H^{1-\beta'}\#\mathcal C\le CH^{1-\beta}\#\mathcal C$. Finally $\sum_jH_j^{-\beta}\le CX^{-\beta}$. $\square$

---

## 6. Several shells

**Proposition 6.1.** Let $\mathfrak S$ be a finite set of dyadic numbers $\ge L_0$ ($L_0\ge X_*$), different elements having ratio $\ge2^{10}$. For $L\in\mathfrak S$ let $\mathcal P_L\subset\mathbb R^3\times[L,2L)$ satisfy (5.1), $u\le L_0^{\gamma/2}$, and let $v_L\in\mathbb R^4$, $|a_P|\le1$, $|\mathbf a_P|\le1$, $\mathbf a_P$ of roughness $L^{1/2}$ ($P\in\mathcal P_L$). Put $M=\sum_LL^2\#\mathcal P_L$ and $a'_P=a_Pr_P/(2L)$. There are $\mathbf m_P^\sharp:S^2\to[0,1]$ of roughness $L^{1/2}$ with
$$\text{(i)}\ \sum_L\sum_{P\in\mathcal P_L}\|r_P\mathcal Vg_{P,(1-\mathbf m^\sharp_P)\mathbf a_P}\|_{L^1(\mathbb R^3)}\le CL_0^{-\beta}M,$$
$$\text{(ii)}\ \Big\|\sum_L\sum_{P\in\mathcal P_L}a_Pr_P\mathcal Vg_{P,\mathbf m^\sharp_P\mathbf a_P}\Big\|_{L^2(\mathbb R^3)}^2\le C\sum_LL^2\sum_{Q\in\mathcal D_L^{v_L}}\Big\|\sum_{P\in\mathcal P_L\cap Q}a'_Pg_{P,\mathbf a_P}\Big\|^2+CL_0^{-\gamma/2}M .$$

*Proof.* **Definition.** Let $t\in\mathfrak S$, $D=t^{1/2}$, $R=t^\gamma$, $\mathcal A_t=\bigcup_{L\in\mathfrak S,L>t}\mathcal P_L$; let $Q\in\mathcal D_t^{v_t}$, $\mathcal C=\mathcal P_t\cap Q$, and use Section 3 with $H=t$ and the centre of $Q$ as base point. For $\theta\in\Theta$ let $\mathcal K_\theta$ be the set of all $\kappa_\theta(P')$, $P'\in\mathcal C$, for which there is $P\in\mathcal A_t$ with $\mathsf h(P-P')\le R$ and $|\theta-\mathsf e(P-P')|\le Rt^{-1/2}$. Put $\mathfrak b_\theta(\kappa)=\min(1,\mathrm{dist}(\kappa,\mathcal K_\theta)/R)$, $\mathbf m^\sharp_{P'}=\sum_\theta\lambda_\theta^2\mathfrak b_\theta(\kappa_\theta(P'))$.
For $P=(Y,r)\in\mathcal P_L$, $L>t$, $P'=(z,\rho)\in\mathcal P_t$, $\Delta=P-P'$: $\Delta r=r-\rho\in[\frac{9L}{10},2L]$; so $\mathsf e(\Delta)=\frac{z-Y}{|z-Y|}$, and $|\Delta y|\ge L/2\ge t$ if $\mathsf h(\Delta)\le t$.

**(6.1)** *If $P\in\mathcal A_t$, $P'\in\mathcal C$, $\mathsf h(P-P')\le R$, then $\mathbf m^\sharp_{P'}(\omega)=0$ for $|\omega-\mathsf e(P-P')|\le\frac12Rt^{-1/2}$.* Indeed, if $\lambda_\theta(\omega)\ne0$, then $|\theta-\mathsf e(P-P')|\le(\frac R2+2)t^{-1/2}\le Rt^{-1/2}$, so $\kappa_\theta(P')\in\mathcal K_\theta$.

**(6.2)** *$\|\sum_{P'\in\mathcal C}a'_{P'}g_{P',\mathbf m^\sharp_{P'}\mathbf a_{P'}}\|\le\|\sum_{P'\in\mathcal C}a'_{P'}g_{P',\mathbf a_{P'}}\|+Ct^{-\gamma/2}(\#\mathcal C)^{1/2}$* by Lemmas 3.4 and 3.1(i).

**Cost.** Let $\mathfrak b_\theta(\kappa_\theta(P'))<1$. There are $P''\in\mathcal C$ and $P\in\mathcal P_L\subset\mathcal A_t$ with $|\kappa_\theta(P'')-\kappa_\theta(P')|<R$, $\mathsf h(\Delta'')\le R$, $|\theta-e''|\le Rt^{-1/2}$, where $\Delta''=P-P''$, $e''=\mathsf e(\Delta'')$. Let $X=P''-P'=(x,x_0)$; so $|X|\le2t$, $|\pi_\theta(X)|\le R$, $|x_{\perp\theta}|\le Rt^{1/2}$, hence $|x_{\perp e''}|\le|x_{\perp\theta}|+2|x||\theta-e''|\le CRt^{1/2}$ and $\pi_{e''}(X)=\pi_\theta(X)+\langle x_{\perp\theta},e''-\theta\rangle-\frac12\langle x,\theta\rangle|e''-\theta|^2=O(R^2)$. For $\Delta'=P-P'=\Delta''+X$ and $s=|\Delta''_y|\ge L/2$: $\Delta'_y=-se''+x$, $|\Delta'_y|=s-\langle x,e''\rangle+O(R^2t/L)$, $\Delta'_r=\Delta''_r+x_0$, so $\Delta'_r-|\Delta'_y|=(\Delta''_r-s)+\pi_{e''}(X)+O(R^2)=O(R^2)$, and $|\mathsf e(\Delta')-e''|\le C|x_{\perp e''}|/L\le CRt^{-1/2}$. So $\mathsf h(P-P')\le t^{8\gamma}$ and $|\theta-\mathsf e(P-P')|\le t^{-\frac12+6\gamma}=\tau_0$. In the notation of Lemma 2.4 with $\mathcal Z=\mathcal C$ and $\mathcal A=\mathcal A_Q:=\{P\in\mathcal A_t:\mathsf h(P-P')\le t^{8\gamma}\text{ for some }P'\in\mathcal C\}$, the number of these $\theta$ is $\le Ct^{12\gamma}N(P')$. By Lemma 4.2 each of them contributes at most $Ct^2/t$ to (i). By Lemma 2.4 ($\#\mathcal C\le Cut\le t^{1+2\gamma}$) the contribution of $t$ to (i) is at most
$$\sum_{Q}Ct\cdot t^{12\gamma}\cdot t^{1-\beta'}(\#(\mathcal P_t\cap Q)+\#\mathcal A_Q)\le Ct^{2-\beta}\Big(\#\mathcal P_t+\sum_{L>t}C\frac{L^2}{t^2}\#\mathcal P_L\Big)\le Ct^{-\beta}M .$$
Here we used that $P=(Y,r)\in\mathcal P_L$ belongs to $\mathcal A_Q$ for at most $CL^2/t^2$ cubes $Q$: the projection of $Q$ to $\mathbb R^3$, a cube of side $t$, lies in the shell $||Y-z|-r|\le5t$ of volume $\le CL^2t$, and at most 3 of the cubes over one projection meet $\{t\le\rho<2t\}$. Sum over $t\in\mathfrak S$, $t\ge L_0$. This is (i).

**(ii)** Let $G_L=\sum_{P\in\mathcal P_L}a_Pr_P\mathcal Vg_{P,\mathbf m^\sharp_P\mathbf a_P}=\sum_QG_{L,Q}$, $Q\in\mathcal D_L^{v_L}$. Write $g_P$ for $g_{P,\mathbf m^\sharp_P\mathbf a_P}$; $\mathcal V$ is an isometry.
*Same shell.* For a given $Q$ at most $C$ cubes $Q'$ have distance $\le40L$ from $Q$; these pairs contribute $\le C\sum_Q\|G_{L,Q}\|^2$, and by (6.2) $\|G_{L,Q}\|\le2L(\|\sum_{\mathcal P_L\cap Q}a'_Pg_{P,\mathbf a_P}\|+CL^{-\gamma/2}(\#\mathcal P_L\cap Q)^{1/2})$. If $V\le|P-P'|<2V$, $V\ge40L$, then $|\Delta r|\le L$, $\mathsf h(\Delta)\ge V/2$, and by Lemma 4.1 $|\langle g_P,g_{P'}\rangle|\le C_NV^{-N}$; for fixed $P$ there are at most $CuL(V/L)^3$ such $P'$ (cover by balls of radius $L$ and use (5.1) for those that meet $\mathcal P_L$). So these pairs contribute $\le CL^{-1}\cdot L^2\#\mathcal P_L$.
*Different shells.* Let $P\in\mathcal P_L$, $P'\in\mathcal P_t$, $t<L$, $\Delta=P-P'$, $V=|\Delta|\ge L/2$. The amplitudes have roughness $L^{1/2}\le CV^{1/2}$. If $\mathsf h(\Delta)\le R=t^\gamma$, then by (6.1) the product of the amplitudes vanishes for $|\omega-\mathsf e(\Delta)|\le\alpha:=\frac12Rt^{-1/2}$, and $\alpha V^{1/2}\ge R$; if $\mathsf h(\Delta)>R$, use half of the decay in $\mathsf h$. By Lemma 4.1 in all cases
$$r_Pr_{P'}|\langle g_P,g_{P'}\rangle|\le C_N\,Lt\,V^{-1}\,t^{-\gamma N}(1+\mathsf h(\Delta))^{-N}.\tag{6.3}$$
Fix $P=(Y,r)$ and sum over $P'=(z,\rho)\in\mathcal P_t$. A cube of side $t$ times $[t,2t)$ contains at most $Cut$ points of $\mathcal P_t$. The points with $||Y-z|-r|\le5t$ number at most $CuL^2/t$ and contribute $\le CuL^2t^{-\gamma N}$. The points with $||Y-z|-r|\asymp2^it$, $2^i\ge5$, $|Y-z|\le10L$, number at most $CuL^22^i/t$, and $\mathsf h\ge c2^it$; they contribute $\le CuL^22^i(2^it)^{-N}t^{-\gamma N}$. The points with $|Y-z|\asymp2^iL$, $2^i\ge10$, number at most $Cut(2^iL/t)^3$, with $\mathsf h\ge c2^iL$; they contribute $\le CuL^2t^{-\gamma N}2^{-i}$. With $N=4/\gamma$ the sum is $\le Ct^{-1}L^2$. Summing over $t\ge L_0$ and over $P$: $\sum_{t<L}|\langle G_t,G_L\rangle|\le CL_0^{-1}M$. $\square$

---

## 7. Level sets and the discrete inequality for $d=3$

Let $q>2$ be such that (L$_q$) and (S$_q$) of [B, Section 4] hold for $d=3$, and $p_\sharp=q'$. By [B, Prop. 4.1] $q=4$, $p_\sharp=\frac43$ is allowed (input: decoupling); by [B, Prop. 4.2] $q=3$, $p_\sharp=\frac32$ is allowed under (LS)$_3$, (RS)$_3$. *Data:* $\mathcal P\subset\mathbb R^3\times[1,\infty)$ an **arbitrary** finite separated set, $\mathsf b:\mathcal P\to(0,\infty)$ arbitrary, $|c_P|\le\mathsf b(P)$; $E^i_L,\widetilde E^i_L,W^i_L,M^i,\mathcal S_L^{i,u}$ as in [B, Section 8] (there the product structure is assumed for $d=3$ only because of [B, Prop. 7.2]). By [B, (8.1)] $\mathcal S_L^{i,u}$ satisfies (5.1).

**Proposition 7.1.** [B, Proposition 8.1] holds for $d=3$ for these data: if $|a_P|\le1$, $G=\sum_L\sum_{P\in\mathcal S_L^{i,u}}a_PF_P$, $M=M^i$, $\Lambda=(2u)^{1/p_\sharp}$, then $|\{|G|\ge\lambda\}|\le C_\delta u^{-1+\delta}(1+\lambda^{-1})M$ for $\lambda<\Lambda$ and $\le C_\delta\lambda^{-p_\sharp(1-\delta)}M$ for $\lambda\ge\Lambda$.

*Proof.* For $\lambda<\Lambda$ the proof in [B] applies word for word. Let $\lambda\ge\Lambda$, and let $U$, $E=\lambda^{2-p_\sharp}$, $\delta'=\delta/4$, $k$ be as there: $2u\le\lambda^{p_\sharp}\le U<2\lambda^{p_\sharp}$, $1\le E\le U$, $\lambda^{-1}E^{-\varsigma}=\lambda^{-2}E=\lambda^{-p_\sharp}$. Let $B$ be an absolute integer with $B\ge4/\gamma$, $B\beta\ge2$, $3\gamma B\ge2$, $2^B\ge X_*$; let $D_i,X_i,Z_i$ ($i\le k$) be the scales of [B, Prop. 5.1] for this $B$ and $\delta'$, and $L_0=U^{\Gamma'}$ dyadic with $\Gamma'$ so large (depending on $q,k,\delta$) that the conditions in [B] and $L_0\ge X_k^6$, $L_0\ge U(CD_k)^{J_0}$ hold ($J_0$ from Lemma 4.3). Then $X_i\ge(UD_i)^B$ gives $X_i^{1/2}\ge D_i$, $u\le X_i^{\gamma/2}$, $X_i^{-\beta},X_i^{-3\gamma},L_0^{-\beta}\le U^{-1}$. Write $\mathcal S_L=\mathcal S_L^{i_0,u}$ ($i_0$ the index fixed in the statement).

*Radii $<L_0$:* step (a) in [B].
*Bad points.* For each $L\ge L_0$ consider the $k$ ladders from $X_1,\dots,X_k$ to $L$. By Section 5 there is $v_L$ such that the set $\mathcal S_L^{\rm b}$ of points of $\mathcal S_L$ which are not good for at least one ladder has at most $C_kX_1^{-3\gamma}\#\mathcal S_L\le C_kU^{-1}\#\mathcal S_L$ elements. As $\|F_P\|_1\le CL^2$, $\|\sum_L\sum_{\mathcal S_L^{\rm b}}a_PF_P\|_1\le C_kU^{-1}M$, and $\lambda^{-1}U^{-1}\le\lambda^{-p_\sharp}$. Put $\mathcal S_L^{\rm g}=\mathcal S_L\setminus\mathcal S_L^{\rm b}$.
*Local decomposition.* Steps (b), (c), (d) in [B] for $\mathcal S_L^{\rm g}$, with the cubes of $\mathcal D^{v_L}$: [B, Prop. 5.1] holds for every finite separated set, and for translated grids, since a translation $P\mapsto P-v$ changes $\mathcal H_{\mathcal C}$ only by $t\mapsto t+\pi_\omega(v)$ and maps masks to masks. So $\sum_{L\ge L_0}\sum_{\mathcal S_L^{\rm g}}a_PF_P$ is, up to functions which satisfy the required bound, $\sum_{i=1}^kG_i$, $G_i=\sum_{L\ge L_0}\sum_{P\in\mathcal S_L^{\rm g}}a_PK_{P,\mathbf a_P}$, $\mathbf a_P=(\mathbf b_{i-1}-\mathbf b_i)(P,\cdot)\in[0,1]$, of roughness $D_i\le X_i^{1/2}$ (constants depending on $k$), with
$$\sum_{Q\in\mathcal D^{v_L}_{X_i}}\Big\|\sum_{P\in\mathcal S_L^{\rm g}\cap Q}a_P\mathbf a_P(\omega)\phi(t-\pi_\omega P)\Big\|^2\le CU^{\delta'}E\,\#\mathcal S_L .\tag{7.1}$$
*Global part.* Here $\phi$ has frequencies of both signs: $\phi=\phi_++\phi_-$. As $\mathbf a_P$ and $a_P$ do not depend on $t$, the function with $\phi_\pm$ in (7.1) is the projection to $\pm\rho>0$, so (7.1) holds for $\phi_\pm$. We treat $\phi_+$; $\phi_-$ follows by complex conjugation. By Lemma 4.3 we may replace $K_{P,\mathbf a_P}$ (profile $\phi_+$) by $i\,r_P\mathcal Vg_{P,\mathbf a_P}$; the error has $L^1$ norm $\le C(CD_i)^{J_0}L_0^{-1}M\le CU^{-1}M$. In (7.1) we may replace $a_P$ by $a'_P=a_Pr_P/(2L)$: in a cube $Q$ of side $X_i$ the factor $r_P/(2L)$ varies by at most $CX_i/L$, and the error is at most $C(X_i/L)^2(\#(\mathcal S_L\cap Q))^2$, in total $\le CL_0^{-1}X_i^6\#\mathcal S_L\le C\#\mathcal S_L$. Split the scales $L\ge L_0$ into 10 classes modulo 10 of $\log_2L$. For one class apply first Proposition 5.1 to each $\mathcal S_L^{\rm g}$ with $X=X_i$, coefficients $a'_P$ and amplitudes $\mathbf a_P$, and then Proposition 6.1 to $\mathcal P_L=\mathcal S_L^{\rm g}$ with the amplitudes $\mathbf m_P\mathbf a_P$ (roughness $CL^{1/2}$). The result is a decomposition of the sum into $G^\flat+G^\sharp$,
$$\|G^\sharp\|_{L^1}\le C(X_i^{-\beta}+L_0^{-\beta})M\le CU^{-1}M,\qquad\|G^\flat\|_{L^2}^2\le C\sum_LL^2(U^{\delta'}E+1)\#\mathcal S_L+CM\le CU^{\delta'}EM .$$
Hence $|\{|G_i|\ge\frac\lambda{8k}\}|\le C_k(\lambda^{-1}U^{-1}+\lambda^{-2}U^{\delta'}E)M\le C_kU^{\delta'}\lambda^{-p_\sharp}M$. This is what step (e) in [B] needs. $\square$

**Theorem 7.2.** Let $d=3$, $1<p<p_\sharp$. [B, Theorem 8.2, Corollary 8.3 and Proposition 9.1] hold for $d=3$ without any product hypothesis. In particular, for every finite separated $\mathcal P\subset\mathbb R^3\times[1,\infty)$ and all $c_P\in\mathbb C$, $\ \|\sum_{P\in\mathcal P}c_PF_P\|_p^p\le C_p\sum_{P=(y,r)\in\mathcal P}|c_P|^pr^2$.

*Proof.* The proof of [B, Theorem 8.2] uses only [B, Prop. 8.1] and (8.3); replace the former by Proposition 7.1. The product hypothesis in Corollary 8.3 and Proposition 9.1 serves only to apply Theorem 8.2 (in the exhaustion argument of Corollary 8.3 use finite unions of blocks). The last statement is Theorem 8.2 with $u_0=1$ and $\mathsf b(P)=|c_P|$ (omit points with $c_P=0$). $\square$

---

## 8. Proof of Theorem D3

$p_\sharp=\frac43$, or $p_\sharp=\frac32$ under (LS)$_3$ and (RS)$_3$.

**(a)** For $p=1$: $\|\psi*\sigma_r\|_1\le Cr^2$. Let $1<p<p_\sharp$. By Theorem 7.2, [B, (9.1)] holds for $d=3$ and arbitrary $h$: $\|\mathcal T^{\check\chi_k}h\|_p\le C2^{-3k/p'}\mathcal N(h)$, $k\in\mathbb Z$ ($\chi_k=\chi(2^{-k}\cdot)$, $\chi=1$ on $\frac12\le|\xi|\le2$). Let $\psi$ be radial and Schwartz with $\partial^\alpha\hat\psi(0)=0$ for $|\alpha|<3$, and $\psi=\sum_k\psi^{(k)}*\check\chi_k$ as in Step 3 of [B, Prop. 9.1]. Now $\|\psi^{(k)}\|_1\le C2^{3k}$ for $k\le0$ and $\le C_N2^{-Nk}$ for $k>0$, so $\|\mathcal T^\psi h\|_p\le C\big(\sum_{k\le0}2^{3k-3k/p'}+\sum_{k>0}2^{-k}\big)\mathcal N(h)\le C\mathcal N(h)$, since $3-\frac3{p'}=\frac3p>0$. (This is the scaling argument of [A, Theorem S].) Apply it to $h\mathbf 1_{r\ge1}$.

**(b)** The function $\psi=\psi_\circ*\psi_\circ$ of Heo–Nazarov–Seeger is admissible in (a). Their Corollary 1.3 (*On radial and conical Fourier multipliers*, J. Geom. Anal. 21 (2011)) is stated for $d\ge2$: $\mathrm{Sph}(p_1,d)$ implies the weak type $(p,p)$ of $\rho_\lambda$, $\lambda=d(\frac1p-\frac12)-\frac12$, for $1<p<p_1$. Take $p<p_1<p_\sharp$.

**(c)** [B, Section 12] proves the estimate for $q=p'$, $1<p<p_\sharp$, from [B, Prop. 9.1(a)] for the functions $h(y,\varrho)=\mathbf 1_{[R/2,4R]}(\varrho)\int_R^{2R}\kappa_r(\varrho)G(y,r)dr$, which are not products. I went through that section again with $d=3$: the kernel bounds use only (3.4) ($s=1$); the remainder is admissible because $\frac{d-1}p\ge s$; the powers of $2^k$ add up to $\frac3p-2=1-\frac3q=\sigma$; the duality and the choice of the cubes $W(Q,t)$ do not depend on $d$. So Theorem 7.2 gives (c) for $q>p_\sharp'$, i.e. $q>4$, respectively $q>3$.

**(d)** is contained in (a)–(c) with $p_\sharp=\frac32$: the exponent $q$ enters the global part (Sections 2–6) nowhere; it enters only through (L$_q$), (S$_q$) in the local part and through $E$ in (7.1). $\square$

---

## 9. Checks

**Examples (by hand).**
* *Random walk along a light ray* (`sph_d3_notes.md`, Proposition 2; density $\le2$, but $\|\sum F_P\|_2^2\ge(c\log N-C)L^2N$). All contact directions at distance $\asymp V$ lie within $CV^{-1/2}$ of $-\theta$, so $N(P)\le C$ in Lemma 2.3. The ladder deletes discs around $-\theta$ whose largest radius is about $X^{-1/2+5\gamma}$; this costs $X^{-1+10\gamma}$ in $L^1$ and removes the logarithm. There is no contradiction with that proposition, because the decomposition is $L^1+L^2$.
* *Circle and hyperbola* $\{(H\cos\alpha,H\sin\alpha,0;0)\}$, $\{(0,0,z;(H^2+z^2)^{1/2})\}$ (this is the picture of tangent families, Dupin cyclides, up to Lorentz maps): all $\asymp H^2$ pairs are in contact, the directions of one point fill an arc, $N(P)\asymp H^{1/2}$, any four of them are coplanar and the determinant in Lemma 2.1 vanishes. Deletion costs $H^{-1/2}$.
* *One point with $H$ points on its light cone in general position:* $N(P)\asymp H$ for this point; it alone contributes $H$, which is $\le H^{1-\beta'}n$. For the $H$ other points $N\le$ the number of their mutual contacts, which Lemma 2.3 controls.
* *Few points* ($n\le H^{1-\beta'}$): $N(P)\le n$, trivial. *$n=1$, empty scales, $L=X$:* trivial.
* *$p\ge p_c=\frac32$:* the claims fail there; the only place where $p<p_\sharp$ is used is [B, Theorem 8.2].

**Numerics** (evidence only; $\hat\phi(\rho)=e^{-((\rho-0.5)/0.1)^2}$). (1) For the random walk, $\|\sum_{n\le N}g_{P_n,1}\|^2/\sum\|g_{P_n,1}\|^2$ restricted to $|\omega+\theta|<\frac12$, and the part of it outside the disc $|\omega+\theta|<\frac18$:

| $N$ | 250 | 1000 | 4000 |
|---|---|---|---|
| all | 0.70 | 0.87 | 1.15 |
| outside the disc | 0.38 | 0.39 | 0.40 |

So the logarithm sits in the contact discs, and each dyadic annulus $N^{-1/2}\lesssim|\omega+\theta|\lesssim1$ carries about the same amount ($0.16$–$0.22$). (2) Lemma 2.1: for four random light-like partners of one point at distances $\asymp H$ (determinant $>0.05$, $\epsilon=3$; 40 samples) the number of integer points in contact with all four has median $3217,\,4581,\,4548$ for $H=10^2,10^3,10^4$: no growth in $H$.

## 10. What an auditor should attack

1. Proposition 5.1(ii): that for a non-deleted packet only one subcube contributes, and that the constant in front of $\sum\|g_{Q'}\|^2$ is exactly 1 (no loss per step, although the number of steps is unbounded).
2. The uniformity in $j$ of the roughness constants (Section 1: product of arbitrarily many masks with values in $[0,1]$).
3. (5.2): from "deleted" to "contact at distance $\ge H^{1-4\gamma}$"; the role of the good points.
4. Lemma 2.1: the quadratic term $|X|^2/\varrho$; Lemma 2.3 for sets with few points ($n\ll H$).
5. Proposition 6.1: (6.1) and (6.3), i.e. that the *large* sphere has amplitude of roughness $L^{1/2}$ only, while the hole in the amplitude of the small sphere has radius $\asymp t^{-1/2+\gamma}\gg L^{-1/2}$; and the case distinction $A\ge t^{1+3\beta'}$ in Lemma 2.4.
6. Section 7: that $B$ is absolute (so the choice $\delta\to k\to L_0$ is not circular).

**Literature.** No search was made before the proof was written. The inputs are the published theorem of Bourgain–Demeter (through [B]), for (b) the corollary of Heo–Nazarov–Seeger, and for (d) the two hypotheses.

**Closed** 01:23 PT, Tuesday 22 December 2026.
