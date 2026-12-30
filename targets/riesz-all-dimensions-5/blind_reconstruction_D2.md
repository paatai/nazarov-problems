Curated by Paata Ivanisvili

# N050, statements D2 (part 2, integer dimension): blind reconstruction

Start time (America/Los_Angeles): Wed Dec 30 03:54:59 AM PST 2026. End time: Wed Dec 30 04:21:21 AM PST 2026

Files read: blind_inputs/n050_D2_blind_statements.md (md5 a308d9cac818da15f9522105f61f7ae4), briefs/CHECK_BRIEF.md, my own report n041_D_blind_reconstruction.md ("Part 1", md5 9b39e108fd276dc68b9bf80bbe5246d0); literature: arXiv:1612.08052 (allowed). No other file on N041, N045, N050 was opened. No hints were asked for (level 1). The preprint named in the statement file as "not to be used" was neither opened nor used.

## Status table

| Statement | Verdict | Level | Remarks | Where |
|---|---|---|---|---|
| Lemma 1.1 | PROVED | 1 | also with the finiteness of T(1) in place of the growth bound | Section 1 |
| Theorem 6 | PROVED | 1 | c_* depends only on n, d, C_0 | Section 2 |
| Theorem 5 (a), (b) | PROVED | 1 | uses the two allowed theorems (Reifenberg for measures; Azzam-Tolsa) | Sections 3-5 |

# 0. Conventions

"Part 1" is my report n041_D_blind_reconstruction.md. Its Section 0 uses only $s>1$; we use it with $s=n$: the functions $h$ (mass of balls around the base point $0\in\operatorname{supp}\nu$), $\theta(r)=h(r)r^{-n}$, $g(r)=h(r)r^{1-n}$, $\gamma(r)=h(r)r^{-n-1}$, $P(r)=\int_0^rg\frac{dt}t$, $T(r)=\int_r^\infty\gamma\frac{dt}t$, the formulas (0.1)–(0.9), the functionals $I_\rho$, dilations $\nu^\lambda$, and Lemmas 0.1, 0.2. These numbers refer to Part 1; numbers of this report are written as (1.1), (2.1), ...

For $\nu$ as in Theorem 6 and every base point $x\in\operatorname{supp}\nu$ we get from (G2), (L), with $C_0'=C_0^2$, $c_1'=c_1C_0^{-2}$:

(G2') $\nu(B(x,r))\le C_0'\,\nu(B(y,r))$ for $x,y\in\operatorname{supp}\nu$; (L') $\nu(B(x,r'))\ge c_1'(\frac{r'}r)^{n-1+k_1}\nu(B(x,r))$ for $r<r'$.

$C,c>0$ are *admissible* constants: they depend only on $n,d,C_0,k_1,c_1$. $\mathcal R$ is the class of all reflectionless $\nu\ne0$ with (G2'), (L') for all radii and $T(1)<\infty$. If $\nu(B(x,r))\le\Lambda r^n$, then $T(1)\le\Lambda$. By (L') $g(t)\le\frac1{c_1'}(\frac tr)^{k_1}g(r)$ for $t<r$, so

(1.1) $P(r)\le C\,g(r)$ for all $r>0$; in particular (G1') of Part 1 holds.

$\mathcal R$ is invariant under translations that move a point of the support to $0$, dilations and multiplication by constants. (G2') and (L') pass to weak limits with the same constants (for (L'): $\nu(B(0,r))\le\liminf\nu_j(B(0,r_+))$ for $r_+>r$, $\nu(B(0,r'))\ge\limsup\nu_j(B(0,r'))$; let $r_+\downarrow r$).

# 1. Lemma 1.1

By (1.1) only the far field can violate the upper growth bound. In Part 1 (non-integer $s$) the tidal matrix forced the support into a subspace of dimension $<s+1$. For $s=n$ the dimension $n+1$ is possible, and there $h(r)\approx r^{n+1}$ is the borderline case. It is excluded because on an $(n+1)$-dimensional subspace $W$ the kernel $K$ is the gradient of the fundamental solution: the tangential divergence of the field is at least $c\cdot$density, while the field is constant on the support.

**Lemma 1.2.** *There is an admissible $C_9\ge2$, and for every $M\ge1$ there is $\epsilon(M)>0$ (depending on $M$ and $n,d,C_0,k_1,c_1$), such that for $\nu\in\mathcal R$ and $r>0$ with $\gamma(r)\le\epsilon(M)T(r)$: $\gamma(r')\le C_9\,\gamma(r)$ for all $r\le r'\le Mr$.*

Proof. Let $C_9=2\cdot3^dC_0'D$. If the claim fails for some $M$, there are $\nu_j\in\mathcal R$ with (after dilation) $r=1$, $h_j(1)=1$, $T_j(1)\ge j$ and $r_j'\in[1,M]$, $\gamma_j(r_j')>C_9$. By (1.1) $P_j(1)\le C$. The proof of Lemma 1.3 of Part 1 holds for $s=n$ and gives, for a subsequence, a weak limit $\nu\ne0$ with (G2'), $0\in\operatorname{supp}\nu\subset\ker(I-(n+1)\mathsf P)$, $\mathsf P\ge0$, $\operatorname{tr}\mathsf P=1$; the dimension of this kernel is at most $n+1$. We may assume $r_j'\to r'$. Then $\limsup h_j(r_j')\le h_\nu(r'+\epsilon)$ for all $\epsilon>0$, so by (0.2), (0.9)
$$C_9\,r'^{\,n+1}\le h_\nu(r')\le3^dC_0'\,r'^{\,n+1}h_\nu(1)\le3^dC_0'D\,r'^{\,n+1},$$
a contradiction. $\square$

**Lemma 1.3 (the far field is almost linear).** *There are admissible $\epsilon_4>0$, $C$ such that for $\nu\in\mathcal R$, $r>0$ with $\gamma(r)\le\epsilon_4T(r)$: $\displaystyle\int_r^\infty\gamma(t)\,\frac rt\,\frac{dt}t\le C\,\gamma(r)$.*

Proof. Let $M_3=C_9^4$, $\epsilon_3=\min(1,\epsilon(M_3))$, $t_i=M_3^ir$, $K=C_9\log M_3$ and $q=\gamma(r)/T(r)\le\epsilon_4:=\frac{\epsilon_3}{4KC_9}$. Let $i_*\ge0$ be the largest $i$ with $2KC_9^i\gamma(r)\le\frac{\epsilon_3}2T(r)$. We show by induction for $0\le i\le i_*$: $\gamma(t_i)\le C_9^i\gamma(r)$ and $T(t_i)\ge\frac12T(r)$. This is true for $i=0$. If it is true up to $i\leq i_*$, then $\gamma(t_i)\le\frac{\epsilon_3}{4K}T(r)\le\epsilon_3T(t_i)$, so by Lemma 1.2 $\gamma(t)\le C_9\gamma(t_i)\le C_9^{i+1}\gamma(r)$ for $t\in[t_i,t_{i+1}]$; and $T(r)-T(t_{i+1})\le\sum_{l\le i}K\,C_9^l\gamma(r)\le2KC_9^{i}\gamma(r)\le\frac12T(r)$. So the claim holds for $i+1$ (even for $i=i_*$). As $C_9^i=(t_i/r)^{1/4}$, we have $\gamma(t)\le C(\frac tr)^{1/4}\gamma(r)$ for $r\le t\le t_*:=t_{i_*+1}$, and by the choice of $i_*$, $(t_*/r)^{1/4}=C_9^{i_*+1}\ge\frac cq$. Hence
$$\int_r^\infty\gamma(t)\frac rt\frac{dt}t\le C\gamma(r)\int_r^\infty\Big(\frac tr\Big)^{-3/4}\frac{dt}t+\frac r{t_*}T(r)\le C\gamma(r)+Cq^4\,\frac{\gamma(r)}q\le C\gamma(r).\qquad\square$$

**Lemma 1.4.** *There are admissible $M_2>1$, $\epsilon_0\in(0,1)$ such that for $\nu\in\mathcal R$, $r>0$: if $\gamma(r)\le\epsilon_0T(r)$, then $\gamma(M_2r)\le\frac12\gamma(r)$.*

Proof. *Step 1 (a sequence with $\gamma\approx1$ on long intervals).* Suppose that the lemma is false. For $j\ge2$ let $\varepsilon_j>0$ be so small that $2C_9\varepsilon_j\le\epsilon(j^2)$ and $4C_9\varepsilon_j\log j^2\le1$, $\varepsilon_j\le\frac1j$. There are $\tilde\nu_j\in\mathcal R$ with $h_j(1)=1$, $1=\gamma_j(1)\le\varepsilon_jT_j(1)$ and $\gamma_j(j^2)>\frac12$. By Lemma 1.2 $\gamma_j\le C_9$ on $[1,j^2]$, so $T_j(t)\ge T_j(1)-C_9\log j^2\ge\frac12T_j(1)$ and $\gamma_j(t)\le2C_9\varepsilon_jT_j(t)\le\epsilon(j^2)T_j(t)$ for $1\le t\le j^2$. Lemma 1.2 at $t$ gives $\frac12<\gamma_j(j^2)\le C_9\gamma_j(t)$. So the dilated measures $\nu_j=\tilde\nu_j^{\,j}$ (dilation by $\lambda=j$) satisfy
$$c\le\gamma_j(t)\le C\ \text{ for }\tfrac1j\le t\le j,\qquad h_j(1)=1,\qquad T_j:=T_j(1)\to\infty .$$

*Step 2 (the limit).* As in Lemma 1.2, after passing to a subsequence $\nu_j\to\nu\ne0$ weakly, $\mathsf P_j\to\mathsf P$, $0\in\operatorname{supp}\nu\subset W:=\ker(I-(n+1)\mathsf P)$, where for $|y|>2$
$$\mathsf A_j=\int_{|y|>2}DK(y)\,d\nu_j=\alpha_j(I-(n+1)\mathsf P_j),\quad\operatorname{tr}\mathsf P_j=1,\ \mathsf P_j\ge0,\quad\alpha_j=\int_{|y|>2}|y|^{-n-1}d\nu_j,\ \frac{\alpha_j}{T_j}\to n+1 .$$
By (0.9) $ct^{n+1}\le h_\nu(t)\le Ct^{n+1}$ for all $t>0$. With (0.2) this gives $\dim W\ge n+1$; since $\operatorname{tr}\mathsf P=1$, $\dim W=n+1$ and $\mathsf P=\frac1{n+1}P_W$, $P_W$ the orthogonal projection. As $\nu(B(x,t))\le Ct^{n+1}$ for all balls, $\nu=f\,\mathcal L^{n+1}|_W$ with a bounded function $f\ge0$, and $\nu(U(0,1))>0$.
Let $W_j$ be spanned by the eigenvectors of $\mathsf P_j$ for its $n+1$ largest eigenvalues; $W_j\to W$. After rotations that tend to $I$ we may assume $W_j=W$. Then $\mathsf A_j$ maps $W$ to $W$ and $W^\perp$ to $W^\perp$; let $\mathsf B_j=\mathsf A_j|_W$.

*Step 3 (the far field).* For $|x|\le1$ let $G_j(x)=\int_{|y|>2}(K(x-y)-K(-y))d\nu_j(y)=\mathsf A_jx+E_j(x)$. $E_j$ is smooth, $E_j(0)=0$, $DE_j(0)=0$, and for $m\ge2$ $|D^mE_j|\le C_m\int_{|y|>2}|y|^{-n-2}d\nu_j\le C_m\int_1^\infty\gamma_j(t)\frac1t\frac{dt}t\le C_m$ on $B(0,1)$ by Lemma 1.3 (with $r=1$, $\gamma_j(1)/T_j\to0$). So we may assume $E_j\to E_\infty$ in $C^1(B(0,1))$. Moreover the trace over $W$ of the derivative of $K$ is
$$\operatorname{div}_WK(z)=\frac{n+1}{|z|^{n+1}}-(n+1)\frac{|P_Wz|^2}{|z|^{n+3}}=(n+1)\frac{|z-P_Wz|^2}{|z|^{n+3}}\ge0,\qquad\text{so}\qquad\operatorname{div}_WG_j=\operatorname{tr}\mathsf B_j+\operatorname{div}_WE_j\ge0 .\tag{1.2}$$

*Step 4 (the limit equation).* Let $X:\mathbb R^d\to W$ be Lipschitz with support in $B(0,1)$. By (0.8) with $\rho=1$, $P_W\mathsf A_jx=\mathsf B_jP_Wx$ and $c_j:=P_Wc_1(\nu_j)$,
$$\frac12\iint_{B(0,2)^2}K(x-y)\cdot(X(x)-X(y))d\nu_jd\nu_j+\int X\cdot\big[\mathsf B_jP_Wx+P_WE_j(x)-c_j\big]d\nu_j=0 .\tag{1.3}$$
By (0.5), (1.1) the part $|x-y|<\delta$ of the first integral is at most $C_X\delta^{k_1}$, and $\nu(\partial B(0,2))=0$; so the first integral converges to the same expression for $\nu$, which by antisymmetry is $\int X\cdot V_0\,d\nu$, $V_0(x)=\int_{W\cap B(0,2)}K(x-y)f(y)dy$ ($|K(z)|=|z|^{-n}$ is locally integrable on $W$).
*$|\mathsf B_j|+|c_j|$ is bounded.* Otherwise divide (1.3) by $m_j=|\mathsf B_j|+|c_j|\to\infty$ (for a subsequence) and let $(\mathsf B_j,c_j)/m_j\to(\mathsf B',c')\ne0$. We get $\int X\cdot(\mathsf B'x-c')d\nu=0$ for all $X$, so $\mathsf B'x=c'$ on $\operatorname{supp}\nu\cap U(0,1)$. As $0\in\operatorname{supp}\nu$, $c'=0$; and as $\nu\ll\mathcal L^{n+1}|_W$, $\nu(U(0,1))>0$, the kernel of $\mathsf B'$ is not a proper subspace of $W$, so $\mathsf B'=0$, a contradiction.
So we may assume $\mathsf B_j\to\mathsf B$, $c_j\to c$. In the limit $\int X\cdot\mathcal V\,d\nu=0$ for all $X$, that is
$$\mathcal V(x):=V_0(x)+\mathsf Bx+P_WE_\infty(x)-c=0\quad\text{for almost every }x\in S:=\{x\in W\cap U(0,1):f(x)>0\},\quad\mathcal L^{n+1}(S)>0 .$$

*Step 5 (contradiction).* On $W\cong\mathbb R^{n+1}$, $K(z)=z|z|^{-(n+1)}$ is a multiple of the gradient of the fundamental solution, $\operatorname{div}K=\omega\delta_0$, $\omega=\mathcal H^n(S^n)>0$. As $f$ is bounded, $V_0\in W^{1,p}_{loc}$ for all $p<\infty$ (Calderón–Zygmund) and $\operatorname{div}V_0=\omega f$ on $W\cap U(0,2)$. By (1.2) $\operatorname{tr}\mathsf B+\operatorname{div}_WE_\infty\ge0$. So $\operatorname{div}\mathcal V\ge\omega f$ almost everywhere on $W\cap U(0,1)$. But the weak derivative of a Sobolev function vanishes almost everywhere on the set where the function vanishes; so $D\mathcal V=0$ and $0=\operatorname{div}\mathcal V\ge\omega f>0$ almost everywhere on $S$, a contradiction. $\square$

**Lemma 1.1 (proved).** *For $\nu\in\mathcal R$, in particular for $\nu$ as in Theorem 6, there are admissible $k_2\in(0,1)$, $C$ with $h(r')\le C(\frac{r'}r)^{n+1-k_2}h(r)$ for $0<r<r'$, and*

(1.4) $T(r)\le C\,\gamma(r)$ *for all $r>0$.*

Proof. Let $K=K_{M_2}$ be the constant of (0.3) and $\epsilon_1=\frac{\epsilon_0}{4K}$. Suppose that $\gamma(r)\le\epsilon_1T(r)$ for some $r$, and let $r_i=M_2^ir$. By induction $\gamma(r_i)\le2^{-i}\gamma(r)$ and $T(r_i)\ge\frac12T(r)$ for all $i\ge0$: if this holds up to $i$, then $\gamma(r_i)\le\epsilon_1T(r)\le\epsilon_0T(r_i)$, so $\gamma(r_{i+1})\le\frac12\gamma(r_i)$ by Lemma 1.4, and by (0.3) $T(r)-T(r_{i+1})\le\sum_{l\le i}K\gamma(r_l)\le2K\epsilon_1T(r)\le\frac12T(r)$. But $T(r_i)\to0$ and $T(r)>0$, a contradiction. So $T(r)<\epsilon_1^{-1}\gamma(r)$ for all $r$, which is (1.4). As $-rT'(r)=\gamma(r)\ge\epsilon_1T(r)$, $r^{k_2}T(r)$ is non-increasing for $k_2=\epsilon_1$, and as in 1.6 of Part 1, $\gamma(r')\le C\,T(\frac{r'}2)\le C(\frac r{r'})^{k_2}T(r)\le C(\frac r{r'})^{k_2}\gamma(r)$ for $r'\ge2r$; for $r<r'<2r$ use doubling. All constants are admissible, and $\Lambda$ does not enter. $\square$

# 2. Theorem 6

*Idea.* By (G2) the density $\theta$ is, up to constants, the same function at every point. So a weak limit of *translates* $\nu(x_j+\cdot)$, $x_j\in\operatorname{supp}\nu$, has the same density function as $\nu$. If $\nu$ lives on a subspace of dimension $>n$ and has bounded density, it has holes of arbitrary size, and translating points where larger and larger balls of the complement touch the support we get a limit in a half-space. A reflectionless measure with bounded density in a half-space, whose support contains a boundary point, lies in the boundary hyperplane (Lemma 2.3). So we can go down to a subspace of dimension $n$ without changing $\theta$; there $\theta$ is constant up to a factor.

**2.1. Compactness. Lemma 2.1.** *Let $\nu_j\in\mathcal R$, $0\in\operatorname{supp}\nu_j$, $h_j(1)=1$. A subsequence converges weakly to some $\nu\in\mathcal R$ with $0\in\operatorname{supp}\nu$ and (0.9).* Proof: as Lemma 2.1 of Part 1. By (1.1), (1.4), (L') and Lemma 1.1: $P_j\le Cg_j$, $T_j\le C\gamma_j$, $h_j(t)\le Ct^{n-1+k_1}$ for $t\le1$, $h_j(t)\le Ct^{n+1-k_2}$ for $t\ge1$; so the integrals in (U1), (U2) are at most $C\delta^{k_1}$, $CR^{-k_2}$. $\square$

**2.2. Lemma 2.2** (Lemma 2.2 of Part 1). *Let $\nu\in\mathcal R$ with base point $0$, $\phi(x)=\min(1,2(1-|x|)_+)$, $\phi_r=\phi(\frac\cdot r)/\int\phi(\frac\cdot r)d\nu$. Then for $0<r<r'$*

(2.1) $\displaystyle\int_{2r<|y|\le2r'}\frac y{|y|^{n+1}}\,d\nu(y)=I_r(\phi_r)-I_{r'}(\phi_{r'}),\qquad|I_r(\phi_r)|\le C\,\theta(r).$

The proof there uses only (0.7), $P\le Cg$ and $T\le C\gamma$. We also need the behaviour under dilations: by the homogeneity of $K$

(2.2) $\displaystyle I^\nu_{\rho\lambda}(\phi_{\rho\lambda})=\theta(\lambda)\,\frac{I^{\nu^\lambda}_\rho(\phi(\frac\cdot\rho))}{\int\phi(\frac\cdot\rho)\,d\nu^\lambda}\qquad(\rho,\lambda>0,\ \nu^\lambda(E)=\nu(\lambda E)/h(\lambda)).$

**2.3. Rigidity in a half-space. Lemma 2.3.** *Let $\nu\in\mathcal R$, $\sup_{r>0}\theta(r)<\infty$, $0\in\operatorname{supp}\nu\subset\{y:y\cdot e\ge0\}$ with a unit vector $e$. Then $\operatorname{supp}\nu\subset\{y:y\cdot e=0\}$.*

Proof. Let $\Theta=\sup\theta$. By (2.1), for $0<r<r'$

(2.3) $\displaystyle0\le\int_{2r<|y|\le2r'}\frac{y\cdot e}{|y|^{n+1}}d\nu=e\cdot I_r(\phi_r)-e\cdot I_{r'}(\phi_{r'})\le C\Theta,$

so $\mathcal F:=\int_{y\ne0}\frac{y\cdot e}{|y|^{n+1}}d\nu<\infty$. We show: *there are $r_i\to0$ and $r_i'\to\infty$ with $e\cdot I_{r_i}(\phi_{r_i})\to0$ and $e\cdot I_{r_i'}(\phi_{r_i'})\to0$.* Then $\mathcal F=0$ by (2.3), so $y\cdot e=0$ for $\nu$-almost all $y$, which is the claim ($\nu(\{0\})=0$).

We construct $r_i$; the construction of $r_i'$ is the same with $\lambda\to\infty$. If $\liminf_{\lambda\to0}\theta(\lambda)=0$, take $r_i$ with $\theta(r_i)\to0$ and use (2.1). Otherwise $\theta(\lambda)\ge c_0>0$ for small $\lambda$. By Lemma 2.1 there are $\lambda_i\to0$ with $\nu^{\lambda_i}\to\nu_0\in\mathcal R$ weakly. For $0<a<b$
$$\int_{a<|y|<b}\frac{y\cdot e}{|y|^{n+1}}\,d\nu^{\lambda_i}(y)=\frac1{\theta(\lambda_i)}\int_{a\lambda_i<|z|<b\lambda_i}\frac{z\cdot e}{|z|^{n+1}}\,d\nu(z)\to0,$$
because $\mathcal F<\infty$ and $\theta(\lambda_i)\ge c_0$. So $\operatorname{supp}\nu_0\subset e^\perp=\{y\cdot e=0\}$. Choose $\rho\in[1,2]$ with $\nu_0(\partial B(0,2\rho))=0$. By the proof of Lemma 0.2, $I_\rho^{\nu^{\lambda_i}}(\phi(\frac\cdot\rho))\to I_\rho^{\nu_0}(\phi(\frac\cdot\rho))$, and $e\cdot I_\rho^{\nu_0}(\phi(\frac\cdot\rho))=0$, since $e\cdot K(x-y)=e\cdot K(-y)=0$ for $x,y\in e^\perp$. The denominator in (2.2) is at least $\nu^{\lambda_i}(B(0,\frac12))\ge c$. So by (2.2) $|e\cdot I^\nu_{\rho\lambda_i}(\phi_{\rho\lambda_i})|\le C\,\Theta\,|e\cdot I_\rho^{\nu^{\lambda_i}}(\phi(\tfrac\cdot\rho))|\to0$. Take $r_i=\rho\lambda_i$. $\square$

**2.4. Limits of translates. Lemma 2.4.** *Let $\nu\in\mathcal R$, $\theta\le\Theta<\infty$, $x_j\in\operatorname{supp}\nu$. A subsequence of the translates $\nu(x_j+\cdot)$ converges weakly to some $\nu'\in\mathcal R$, $0\in\operatorname{supp}\nu'$, and $(C_0'D)^{-1}\theta_\nu(r)\le\theta_{\nu'}(r)\le C_0'D\,\theta_\nu(r)$ for all $r>0$.*

Proof. By (G2') the masses $\nu(B(x_j,r))$ and $h_\nu(r)$ agree up to the factor $C_0'$. So Lemma 2.1 applies to the measures $\nu(x_j+\cdot)/\nu(B(x_j,1))$, and the factors stay in a compact subset of $(0,\infty)$. The estimate for $\theta_{\nu'}$ is (0.9). $\square$

**2.5. Reduction to dimension $n$. Lemma 2.5.** *Let $\nu\in\mathcal R$, $\theta_\nu\le\Theta<\infty$. There is $\nu^*\in\mathcal R$, $0\in\operatorname{supp}\nu^*$, whose support lies in an $n$-dimensional subspace, with $C^{-1}\theta_\nu\le\theta_{\nu^*}\le C\theta_\nu$, $C=(C_0'D)^{d-n}$; and $\nu^*$ is the weak limit of a sequence of translates $\nu(x_j+\cdot)$, $x_j\in\operatorname{supp}\nu$.*

Proof. Let $0\in\operatorname{supp}\nu\subset E$, $E$ a subspace of dimension $m>n$. We find such a limit $\nu'$ of translates whose support lies in an $(m-1)$-dimensional subspace of $E$. *There are holes of arbitrary size:* otherwise there is $\varrho>0$ such that every point of $E$ has a distance $<\varrho$ from $\operatorname{supp}\nu$, and as in 2.5(1) of Part 1, $\Theta R^n\ge h(R)\ge c(\frac R\varrho)^mh(\frac\varrho2)$ for $R\ge10\varrho$, which is false for large $R$. So there are $z_j\in E$ with $\rho_j=\operatorname{dist}(z_j,\operatorname{supp}\nu)\to\infty$. Let $x_j\in\operatorname{supp}\nu$, $|x_j-z_j|=\rho_j$, $e_j=\frac{x_j-z_j}{\rho_j}\in E$. For $y\in\operatorname{supp}\nu(x_j+\cdot)$ we have $|y+\rho_je_j|\ge\rho_j$, that is $y\cdot e_j\ge-\frac{|y|^2}{2\rho_j}$. By Lemma 2.4 we may assume $\nu(x_j+\cdot)\to\nu'\in\mathcal R$, $e_j\to e\in E$. Every point of $\operatorname{supp}\nu'$ is a limit of points of $\operatorname{supp}\nu(x_j+\cdot)$, so $\operatorname{supp}\nu'\subset E\cap\{y\cdot e\ge0\}$, $0\in\operatorname{supp}\nu'$, and $\theta_{\nu'}\le C\Theta$. By Lemma 2.3 $\operatorname{supp}\nu'\subset E\cap e^\perp$.
Start with $E=\mathbb R^d$ and repeat this $d-n$ times. *A limit of translates of a limit of translates of $\nu$ is a limit of translates of $\nu$:* if $\nu(x_j+\cdot)\to\nu'$ and $x\in\operatorname{supp}\nu'$, choose $y_j\in\operatorname{supp}\nu(x_j+\cdot)$, $y_j\to x$; then $\nu(x_j+y_j+\cdot)\to\nu'(x+\cdot)$. The weak topology is metrizable on the set of measures with $\nu(B(0,R))\le C_R$ for all $R$, and a diagonal argument applies. $\square$

**2.6. Dimension $n$. Lemma 2.6.** *Let $\nu\in\mathcal R$, $\theta_\nu\le\Theta<\infty$, $0\in\operatorname{supp}\nu\subset E$, $\dim E=n$. Then $\operatorname{supp}\nu=E$ and $C^{-1}\theta_\nu(r')\le\theta_\nu(r)\le C\,\theta_\nu(r')$ for all $r,r'>0$, with $C=C(n,C_0)$.*

Proof. By (0.2) with $m=n$, $\theta(r')\le C\theta(r)$ for $r<r'$ $(*)$. *There are no holes:* suppose $z\in E\setminus\operatorname{supp}\nu$, $\rho_0=\operatorname{dist}(z,\operatorname{supp}\nu)$, $x_0\in\operatorname{supp}\nu$, $|x_0-z|=\rho_0$, $e=\frac{x_0-z}{\rho_0}$. Take $x_0$ as the base point. By $(*)$ and (G2') $c\,\theta(\rho_0)\le\theta(r)\le C\Theta$ for $r\le\rho_0$. So the dilates $\nu^r$, $r\to0$, satisfy $\theta_{\nu^r}(t)=\frac{\theta(rt)}{\theta(r)}\le C'$ for all $t>0$, with $C'$ independent of $r$. A weak limit $\nu_0\in\mathcal R$ along a sequence $r\to0$ has bounded density, contains $0$ in its support, and $\operatorname{supp}\nu_0\subset E\cap\{y\cdot e\ge0\}$ since $y\cdot e\ge-\frac{r|y|^2}{2\rho_0}$ on $\operatorname{supp}\nu^r$. By Lemma 2.3 $\operatorname{supp}\nu_0$ lies in the $(n-1)$-dimensional space $E\cap e^\perp$. By (0.2) $h_{\nu_0}(t)\le Ct^{n-1}h_{\nu_0}(1)$ for $t\ge1$, and by (L') $h_{\nu_0}(t)\ge c_1't^{n-1+k_1}h_{\nu_0}(1)$. For large $t$ this is a contradiction.
So $\operatorname{supp}\nu=E$. For $r<r'$ the ball $B(0,r')\cap E$ contains $c(\frac{r'}r)^n$ disjoint balls of radius $r$ with centres in $E=\operatorname{supp}\nu$, so $h(r')\ge c(\frac{r'}r)^nh(r)$, that is $\theta(r)\le C\theta(r')$. With $(*)$ this is the claim. $\square$

**2.7. Theorem 6 (proved).** *Let $\nu\ne0$ be reflectionless, $\nu(B(x,r))\le\Lambda r^n$ for all balls, with (G2), (L), $r_0=\infty$. Then $D(r)\ge c_*\sup_{t>0}D(t)$ for all $r>0$, where $c_*>0$ depends only on $n,d,C_0$ (in particular it is admissible).*

Proof. $\nu\in\mathcal R$ and $\theta_\nu\le\Lambda$. Let $\nu^*$ be as in Lemma 2.5. By Lemma 2.6 $\theta_{\nu^*}(r)\ge c\,\theta_{\nu^*}(t)$ for all $r,t>0$, so $\theta_\nu(r)\ge c\,\theta_\nu(t)$. As $C_0^{-1}\theta_\nu\le D\le C_0\theta_\nu$, the claim follows. $\square$

*Remark.* The same proof works for non-integer $s$ (with Part 1, Proposition 3 in place of Lemma 1.1): one reaches a subspace of dimension $\lceil s\rceil$, then $\lfloor s\rfloor$, and a measure with bounded density cannot live there. This is a second proof of Theorem 1 of Part 1.

**2.8. Planes. Lemma 2.7.** *Let $\nu\in\mathcal R$ have bounded density and $\operatorname{supp}\nu\subset L$, $L$ a subspace of dimension $n$. Then $\nu=c\,\mathcal L^n|_L$ with a constant $c>0$.*

Proof. By Lemma 2.6 $\nu=f\mathcal L^n|_L$, $c_1\le f\le c_2$ with constants $c_1,c_2>0$. Identify $L=\mathbb R^n$. Let $\mathbf R_i$ be the principal value operator with the kernel $K_i(x-y)$ on $\mathbb R^n$, a multiple of the $i$-th Riesz transform. *(i) If $u\in L^2(\mathbb R^n)$ has support in $B(0,\rho)$ and $\int u=0$, then $\int f\,\mathbf R_iu\,dx=0$.* The integral converges absolutely, since $|\mathbf R_iu(y)|\le C_u|y|^{-n-1}$ for $|y|\ge2\rho$, and it depends continuously on $u\in L^2(B(0,\rho))$, $\int u=0$. So it is enough to take $u=\varphi f$ with $\varphi$ Lipschitz, $\operatorname{supp}\varphi\subset B(0,\rho)$, $\int\varphi f=0$; these $u$ are dense. By antisymmetry
$$\int_{|y|\le2\rho}f\,\mathbf R_iu\,dy=-\frac12\iint_{B(0,2\rho)^2}K_i(x-y)(\varphi(x)-\varphi(y))f(x)f(y)\,dxdy,\quad\int_{|y|>2\rho}f\,\mathbf R_iu\,dy=-\int u(x)\!\int_{|y|>2\rho}(K_i(x-y)-K_i(-y))f(y)\,dydx,$$
and the sum is $-e_i\cdot I^\nu_\rho(\varphi)=0$. *(ii)* Let $G$ be a Schwartz function with $\hat G\in C_c^\infty(\mathbb R^n\setminus\{0\})$. Then $G=\sum_i\mathbf R_iH_i$ with Schwartz functions $H_i$, $\hat H_i\in C_c^\infty(\mathbb R^n\setminus\{0\})$. By (i) and the usual estimate for molecules, $\|\mathbf R_iv\|_{L^1}\le C\|(1+|x|)^{n+1}v\|_{L^2}$ if $\int v=0$, applied to the difference of $H_i$ and $\chi(\frac\cdot\rho)H_i-c_\rho\chi$ ($\chi$ a cut-off, $c_\rho\to0$ rapidly), we get $\int f\,\mathbf R_iH_i=0$, so $\int fG\,dx=0$. Hence $\operatorname{supp}\hat f\subset\{0\}$, $f$ is a polynomial, and as it is bounded, it is constant. $\square$

**Corollary 2.8 (flat balls).** *Let $\nu\in\mathcal R$ have bounded density, $A\ge1$, $\epsilon>0$. There are $y\in\operatorname{supp}\nu$ and an $n$-plane $L_y$ with $\int_{B(y,2A)}\operatorname{dist}(u,L_y)^2d\nu(u)\le\epsilon^2h_\nu(1)$.*

Proof. By Lemmas 2.5 and 2.7 there are $x_j\in\operatorname{supp}\nu$ with $\nu(x_j+\cdot)\to c\,\mathcal L^n|_L$ weakly. So $\int_{B(0,2A)}\operatorname{dist}(u,L)^2d\nu(x_j+u)\to0$. $\square$

# 3. Theorem 5: preparations

*Plan.* Near almost every point and at small scales with non-negligible density, $\mu$ is close to a reflectionless measure, which by Corollary 2.8 has flat balls. In a flat ball flatness improves from scale to scale, up to an error given by the oscillation of $F=R\mu$ in a norm of order $-\frac12$ (Section 4); these errors are square summable at most points (Lemma 3.3). So at most points of the flat ball $\sum_k\beta(z,2^{-k})^2$ is small, and the quantitative Reifenberg theorem shows that the density cannot become small at smaller scales. By (G2) this holds at all points.

**3.0. Setting.** $\mu\neq 0$ is a finite measure with (G2), (L) for radii $\le r_0$ and bounded $R_\mu$, with norm $N_0$; we write $D_x(r)=\mu(B(x,r))r^{-n}$. (G2') and (L') hold for radii $\le r_0$, and $\mu(B(x,2r))\le D\,\mu(B(x,r))$ for $x\in\operatorname{supp}\mu$, $2r\le r_0$ ($D$ is the doubling constant of Part 1).

**Lemma 3.1.** *There is $\Lambda<\infty$ with $\mu(B(x,r))\le\Lambda r^n$ for all $x\in\mathbb R^d$, $r>0$.*

Proof. Let $x\in\operatorname{supp}\mu$, $r\le r_0$. By (L') there is $\epsilon\in(0,1)$, depending only on $n,k_1,c_1'$, with $\mu(B(x,\epsilon r))\le\frac12\mu(B(x,r))$. So there is $y\in\operatorname{supp}\mu$ with $\epsilon r<|x-y|\le r$. Let $B_1=B(x,\frac{\epsilon r}8)$, $B_2=B(y,\frac{\epsilon r}8)$. For $u\in B_2$, $v\in B_1$ we have $K(u-v)\cdot\frac{y-x}{|y-x|}\ge\frac c{r^n}$. So for small $\varepsilon'$, $|R_{\varepsilon'}(\mathbf 1_{B_1}\mu)|\ge\frac{c\,\mu(B_1)}{r^n}$ on $B_2$, and the $L^2$ bound gives $\mu(B_2)\frac{c^2\mu(B_1)^2}{r^{2n}}\le N_0^2\mu(B_1)$. By (G2') and doubling $\mu(B(x,r))^2\le C\mu(B_1)\mu(B_2)\le CN_0^2r^{2n}$. For $r>r_0$ use $\mu(\mathbb R^d)<\infty$, for $x\notin\operatorname{supp}\mu$ double the radius. $\square$

**3.1. The function $F$.** As in 3.1 of Part 1 ($f=1\in L^2(\mu)$) there is $F\in L^2(\mu;\mathbb R^d)$, a weak limit of $R_{\varepsilon_j}\mu$, such that for all Lipschitz fields $X:\mathbb R^d\to\mathbb R^d$ with compact support

(3.1) $\displaystyle\int F\cdot X\,d\mu=\frac12\iint K(x-y)\cdot(X(x)-X(y))\,d\mu(x)d\mu(y).$

We call $x\in\operatorname{supp}\mu$ a *Lebesgue point* if $\mu(B(x,r))^{-1}\int_{B(x,r)}|F-F(x)|^2d\mu\to0$ for $r\to0$; $\mu$-almost every point is one.

**Lemma 3.2 (flat balls of $\mu$).** *Let $x$ be a Lebesgue point, $r_i\to0$, $D_x(r_i)\ge a_0>0$. There is an admissible $c_6>0$ such that for all $A\ge1$, $\epsilon\in(0,1)$ there are a constant $C_x$ and, for infinitely many $i$, points $y_i\in\operatorname{supp}\mu$, $|y_i-x|\le C_xr_i$, and $n$-planes $L_i$ with*
$$\int_{B(y_i,Ar_i)}\operatorname{dist}(u,L_i)^2d\mu\le\epsilon^2r_i^2\mu(B(y_i,r_i)),\quad\int_{B(y_i,Ar_i)}|F-F(x)|^2d\mu\le\epsilon^2\mu(B(y_i,r_i)),\quad D_{y_i}(t)\ge c_6a_0\ (r_i\le t\le Ar_i).$$

Proof. Let $\nu_i(E)=\mu(x+r_iE)/\mu(B(x,r_i))$. By Lemma 3.1 $\nu_i(B(z,t))\le\frac\Lambda{a_0}t^n$ for all balls, and (G2'), (L') hold for radii $\le r_0/r_i$. As in Lemma 0.1 a subsequence converges weakly to a measure $\nu$ with (G2'), (L') for all radii, $0\in\operatorname{supp}\nu$, (0.9). For Lipschitz $\phi$ with $\operatorname{supp}\phi\subset B(0,\rho)$, $\int\phi\,d\nu_i=0$ and $v\in\mathbb R^d$, (3.1) for $X=\phi(\frac{\cdot-x}{r_i})v$ gives
$$|v\cdot I^{\nu_i}_\rho(\phi)|=\frac{r_i^n}{\mu(B(x,r_i))^2}\Big|\int(F-F(x))\cdot X\,d\mu\Big|\le\frac{|v|\,\|\phi\|_\infty}{a_0\,\mu(B(x,r_i))}\int_{B(x,\rho r_i)}|F-F(x)|\,d\mu\to0 .$$
So Lemma 0.2 applies ((U1), (U2) follow from $\nu_i(B(z,t))\le\frac\Lambda{a_0}t^n$) and $\nu\in\mathcal R$ has bounded density. By Theorem 6 $\theta_\nu(t)\ge c\,\theta_\nu(1)\ge c$ for all $t>0$. Let $\epsilon'>0$ be small and let $y$, $L_y$ be given by Corollary 2.8 for $\nu,A,\epsilon'$. Choose $\bar y_i\in\operatorname{supp}\nu_i$, $\bar y_i\to y$, and put $y_i=x+r_i\bar y_i$, $L_i=x+r_iL_y$. By weak convergence $\int_{B(\bar y_i,A)}\operatorname{dist}(u,L_y)^2d\nu_i\le2\epsilon'^2h_\nu(1)\le2D\epsilon'^2$ for large $i$, and $\nu_i(B(\bar y_i,1))\ge\frac1{C_0'}$; this is the first estimate if $2DC_0'\epsilon'^2\le\epsilon^2$. The second one holds for large $i$ because $x$ is a Lebesgue point and $\mu$ is doubling. By (0.9), $\nu_i(B(\bar y_i,t))\ge\frac1{C_0'}\nu_i(B(0,t))\ge c\,t^n$ for $1\le t\le A$ and large $i$ (first for $t=2^m$, then by monotonicity), which is the third estimate. $\square$

**3.2. The oscillation of $F$ in a negative norm.** For a Lipschitz field $X$ let $\mathscr E(X)=\iint\frac{|X(u)-X(v)|^2}{|u-v|^{n+1}}d\mu(u)d\mu(v)$. For $z\in\operatorname{supp}\mu$, $t>0$ let
$$o(z,t)=\sup\Big\{\frac1{\mu(B(z,t))}\Big|\int F\cdot X\,d\mu\Big|:\ X\text{ Lipschitz},\ \operatorname{supp}X\subset B(z,t),\ \int X\,d\mu=0,\ \mathscr E(X)\le\frac{\mu(B(z,t))}t\Big\}.$$
(A field with $|X|\le1$ and Lipschitz constant $\frac1t$ has $\mathscr E(X)\le C\Lambda\frac{\mu(B(z,t))}t$, so this is the natural normalization.)

**Lemma 3.3 (square summability).** *Let $y\in\operatorname{supp}\mu$, $\rho>0$, $0<t_-\le t_+\le\frac{r_0}4$, $\kappa>0$ and $D_x(t)\ge\kappa$ for all $x\in\operatorname{supp}\mu$, $t_-\le t\le2t_+$. Let $t_k=2^{-k}t_+$. There are Borel functions $\bar o_k\ge o(\cdot,t_k)$ on $\operatorname{supp}\mu\cap B(y,\rho)$ ($k\ge0$, $t_k\ge t_-$) such that for every $c\in\mathbb R^d$*
$$\int_{B(y,\rho)}\sum_k\bar o_k(z)^2d\mu(z)\le C_\kappa\int_{B(y,\rho+4t_+)}|F-c|^2d\mu,$$
*where $C_\kappa$ depends only on $\kappa$ and admissible constants.*

Proof. For a ball $B'=B(x',t')$, $x'\in\operatorname{supp}\mu$, with $D_{x'}(t')\ge\kappa$ and a Lipschitz field $X$, with $\mathscr E_{B'}$ the integral over $B'\times B'$ and $\langle X\rangle_{B'}$ the mean value,

(3.2) $\displaystyle\int_{B'}|X-\langle X\rangle_{B'}|^2d\mu\le\frac1{\mu(B')}\iint_{B'\times B'}|X(u)-X(v)|^2d\mu d\mu\le\frac{(2t')^{n+1}}{\mu(B')}\mathscr E_{B'}(X)\le\frac{Ct'}\kappa\,\mathscr E_{B'}(X).$

For each $k$ let $\mathcal X_k$ be a maximal $t_k$-separated subset of $\operatorname{supp}\mu\cap B(y,\rho)$. For $Q=(k,x)$, $x\in\mathcal X_k$, let $B_Q=B(x,2t_k)$ and let $X_Q$ be a field as in the definition of $o(x,2t_k)$ with $|\int F\cdot X_Qd\mu|\ge\frac12o(x,2t_k)\mu(B_Q)$. By (3.2) $\int|X_Q|^2d\mu\le\frac C\kappa\mu(B_Q)$. Let $Q'=(k+p,x')$, $p\ge0$, $B_{Q'}\cap B_Q\ne\emptyset$; write $Q'\sim_pQ$. As $\int X_{Q'}d\mu=0$, (3.2) gives
$$\Big|\int X_Q\cdot X_{Q'}d\mu\Big|=\Big|\int_{B_{Q'}}(X_Q-\langle X_Q\rangle_{B_{Q'}})\cdot X_{Q'}d\mu\Big|\le C_\kappa\big(t_{k+p}\,\mathscr E_{B_{Q'}}(X_Q)\big)^{1/2}\mu(B_{Q'})^{1/2}.$$
For fixed $Q$, $p$ the sets $B_{Q'}\times B_{Q'}$ have bounded overlap, so $\sum_{Q'\sim_pQ}\mathscr E_{B_{Q'}}(X_Q)\le C\mathscr E(X_Q)\le C\frac{\mu(B_Q)}{t_k}$. Hence for finitely many numbers $a_Q$
$$\Big\|\sum_Q\frac{a_QX_Q}{\mu(B_Q)^{1/2}}\Big\|^2_{L^2(\mu)}\le C_\kappa\sum_{p\ge0}\sum_Q|a_Q|\Big(\sum_{Q'\sim_pQ}|a_{Q'}|^2\Big)^{\frac12}\Big(\frac{t_{k+p}}{\mu(B_Q)}\sum_{Q'\sim_pQ}\mathscr E_{B_{Q'}}(X_Q)\Big)^{\frac12}\le C_\kappa\sum_{p\ge0}2^{-p/2}\sum_Q|a_Q|\Big(\sum_{Q'\sim_pQ}|a_{Q'}|^2\Big)^{\frac12}\le C_\kappa\sum_Q|a_Q|^2,$$
because every $Q'$ belongs to at most $C$ indices $Q$ with $Q'\sim_pQ$. By duality, applied to $(F-c)\mathbf 1_{B(y,\rho+4t_+)}$, and as $\int F\cdot X_Q=\int(F-c)\cdot X_Q$,
$$\sum_Qo(x,2t_k)^2\mu(B_Q)\le4\sum_Q\frac{|\int F\cdot X_Qd\mu|^2}{\mu(B_Q)}\le C_\kappa\int_{B(y,\rho+4t_+)}|F-c|^2d\mu .$$
For $z\in\operatorname{supp}\mu\cap B(y,\rho)$ there is $x\in\mathcal X_k$ with $|x-z|\le t_k$. Then $B(z,t_k)\subset B(x,2t_k)$, the masses are comparable, and $\frac1{\sqrt2}X$ is admissible for $o(x,2t_k)$ if $X$ is admissible for $o(z,t_k)$ [$\mathscr E(X)\le\frac{\mu(B(z,t_k))}{t_k}\le2\,\frac{\mu(B(x,2t_k))}{2t_k}$]. So $o(z,t_k)\le C\,o(x,2t_k)$. Let $\bar o_k(z)$ be $C$ times the maximum of $o(x,2t_k)$ over $x\in\mathcal X_k$, $|x-z|\le t_k$. $\square$

# 4. Improvement of flatness

For $z\in\operatorname{supp}\mu$ and $0<t\le\frac{r_0}4$ let
$$\beta(z,t)^2=\inf_L\frac1{\mu(B(z,t))}\int_{B(z,t)}\frac{\operatorname{dist}(u,L)^2}{t^2}\,d\mu(u)\le1\quad(L\text{ affine }n\text{-planes}),$$
$\beta(z,t)=1$ for $t>\frac{r_0}4$, and $\delta(z,t)=\sup_{i\ge0}2^{-i/2}\beta(z,2^it)\in(0,1]$. We note

(4.1) $\delta(z,t)\ge(2t/r_0)^{1/2}$ for $t\le\frac{r_0}4$; $\quad\delta(z,\frac t2)=\max\big(\beta(z,\tfrac t2),\,2^{-1/2}\delta(z,t)\big)$.

**Proposition 4.1.** *Let $\Lambda,\kappa>0$, $\eta\in(0,1)$. There is $\epsilon_F\in(0,1)$, depending only on $\Lambda,\kappa,\eta$ and $n,d,C_0,k_1,c_1$, such that for every $\mu$ as in 3.0 with the constant $\Lambda$ in Lemma 3.1, every $F$ with (3.1), every $z\in\operatorname{supp}\mu$ and $0<t\le\frac{r_0}4$ with $D_z(t)\ge\kappa$ and $\delta(z,t)\le\epsilon_F$:*
$$\beta(z,\tfrac t2)\le\eta\,\delta(z,t)+\epsilon_F^{-1}\max_{0\le i\le1/\epsilon_F}o(z,2^it).$$

The proof takes the rest of this section. Suppose that the proposition is false for some $\Lambda,\kappa,\eta$. Then for every $j\in\mathbb N$ there are $\mu_j,F_j,r_{0,j},z_j,t_j$ with $D_{z_j}(t_j)\ge\kappa$, $\delta_j:=\delta(z_j,t_j)\le\frac1j$ and

(4.2) $\beta(z_j,\frac{t_j}2)>\eta\,\delta_j+j\,\max_{0\le i\le j}o_j(z_j,2^it_j)$.

As $\beta(z_j,\frac{t_j}2)\le C\beta(z_j,t_j)\le C\delta_j$, we get $o_j(z_j,2^it_j)\le\frac Cj\delta_j$ for $0\le i\le j$.

**4.1. Normalization.** Let $\nu_j(E)=\mu_j(z_j+t_jE)/\mu_j(B(z_j,t_j))$. Then $\nu_j(B(0,1))=1$; $\nu_j(B(x,r))\le\frac\Lambda\kappa r^n$ for all balls; (G2'), (L') hold for radii $\le r_{0,j}/t_j$, and $r_{0,j}/t_j\ge2\delta_j^{-2}\to\infty$ by (4.1). In this section $C$ may depend on $\Lambda,\kappa$, and $C_\rho$ also on $\rho$. For Lipschitz fields $Y$ with compact support let
$$\mathcal B_j(Y)=\frac12\iint K(x-y)\cdot(Y(x)-Y(y))\,d\nu_jd\nu_j,\qquad\mathscr E_j(Y)=\iint\frac{|Y(x)-Y(y)|^2}{|x-y|^{n+1}}d\nu_jd\nu_j .$$
(3.1) for $X=Y(\frac{\cdot-z_j}{t_j})$ and the definition of $o_j$ (homogeneity in $X$) give, with $m=\mu_j(B(z_j,t_j))$: $\mathcal B_j(Y)=\frac{t_j^n}{m^2}\int F_j\cdot X\,d\mu_j$, $\mathscr E(X)=\frac{m^2}{t_j^{n+1}}\mathscr E_j(Y)$, and hence for $\operatorname{supp}Y\subset B(0,2^i)$, $\int Y\,d\nu_j=0$, $0\le i\le j$,

(4.3) $\displaystyle|\mathcal B_j(Y)|\le o_j(z_j,2^it_j)\Big(\frac{t_j^n}m\,2^i\,\nu_j(B(0,2^i))\,\mathscr E_j(Y)\Big)^{1/2}\le\frac{C_i}j\,\delta_j\,\mathscr E_j(Y)^{1/2}.$

**4.2. The limit measure.** After passing to a subsequence $\nu_j\to\nu\ne0$ weakly, $0\in\operatorname{supp}\nu$, with (G2'), (L') for all radii and $\nu(B(x,r))\le\frac\Lambda\kappa r^n$. *$\nu\in\mathcal R$:* (U1), (U2) are clear from the growth bound; if $\phi_j$ are Lipschitz functions with common compact support, bounded Lipschitz constants and $\int\phi_jd\nu_j=0$, then $\mathcal B_j(\phi_jv)=v\cdot I_\rho^{\nu_j}(\phi_j)$ (0.3 of Part 1), $\mathscr E_j(\phi_jv)\le C_\rho$, and (4.3) shows that this tends to $0$; so Lemma 0.2 applies. *$\nu=c_0\mathcal L^n|_L$ for a linear $n$-plane $L$, $c\le c_0\le C$:* for fixed $i$, $\beta_{\nu_j}(0,2^i)\le2^{i/2}\delta_j\to0$, so $\operatorname{supp}\nu\cap U(0,2^i)$ lies in an $n$-plane; by (0.2) and (L') $\operatorname{supp}\nu\cap U(0,1)$ lies in no $(n-1)$-plane, so this $n$-plane is the same for all $i$. Now use Lemma 2.7.

**4.3. The planes.** *(i) Non-degeneracy.* There is $c_3>0$ such that for $s\le r_{0,j}/t_j$ and every affine $(n-1)$-plane $V$, $\nu_j(\{u\in B(0,s):\operatorname{dist}(u,V)<c_3s\})\le\frac14\nu_j(B(0,s))$: the part of the support in this set is covered by $Cc_3^{-(n-1)}$ balls of radius $c_3s$ with centres in the support, so by (L') its mass is at most $Cc_3^{-(n-1)}c_3^{\,n-1+k_1}\nu_j(B(0,s))=Cc_3^{k_1}\nu_j(B(0,s))$.

*(ii) Comparison of planes.* *If $L',L''$ are $n$-planes with $\int_{B(0,s)}(\operatorname{dist}(u,L')^2+\operatorname{dist}(u,L'')^2)d\nu_j\le\tau^2s^2\nu_j(B(0,s))$, $\tau\le C'$ (a fixed constant), $s\le r_{0,j}/t_j$, then $\operatorname{dist}(u,L')\le\operatorname{dist}(u,L'')+C\tau(s+|u|)$ for all $u\in\mathbb R^d$.* On a subset of $B(0,s)$ of mass $\ge\frac34\nu_j(B(0,s))$ both distances are at most $2\tau s$. Let $\pi$ be the orthogonal projection to $L''$ and $\ell:L''\to\mathbb R^d$ the affine map $\ell(p)=p-\pi_{L'}(p)$, $|\ell(p)|=\operatorname{dist}(p,L')$. On that set $|\ell(\pi u)|\le4\tau s$. If $\mathsf m=\max\{|\ell(p)|:p\in L'',|p|\le3s\}$ were larger than $C\tau s$ with a large $C$, then for some coordinate $\ell_a$ of $\ell$ the set $\{p\in L'',|p|\le3s,|\ell_a(p)|\le4\tau s\}$ would be empty or contained in the $\frac{c_3s}2$-neighbourhood of an $(n-1)$-plane, and (for $\tau\le\frac{c_3}4$) our set of mass $\ge\frac34\nu_j(B(0,s))$ in its $c_3s$-neighbourhood, in contradiction to (i). So $|\ell(p)|\le C\tau(s+|p|)$, and $\operatorname{dist}(u,L')\le|u-\pi u|+|\ell(\pi u)|$. For $\tau\ge\frac{c_3}4$ the claim is trivial, because $L'$ and $L''$ meet $B(0,Cs)$.

*(iii)* Let $L_j$ be an optimal plane for $\beta_{\nu_j}(0,1)$; $L_j\to L$, since every limit plane contains $\operatorname{supp}\nu\cap U(0,1)$. After rotations that tend to $I$ and with coordinates $x=(x',x'')\in\mathbb R^n\times\mathbb R^{d-n}$, $L=\mathbb R^n\times\{0\}$, $L_j=\mathbb R^n\times\{b_j\}$, $b_j\to0$. *Then for all $i\ge0$*

(4.4) $\displaystyle\int_{B(0,2^i)}|x''-b_j|^2\,d\nu_j\le C\,2^{i(n+3)}\,\delta_j^2.$

Let first $2^i\le N_j:=\frac{r_{0,j}}{4t_j}$ and let $L_{j,l}$ be optimal planes for $\beta_{\nu_j}(0,2^l)\le2^{l/2}\delta_j$, $l\le i$, $L_{j,0}=L_j$. By (ii) with $s=2^l$, $\tau=C\min(1,2^{l/2}\delta_j)$ (recall $\beta\le1$), $\operatorname{dist}(u,L_{j,l})\le\operatorname{dist}(u,L_{j,l+1})+C2^{l/2}\delta_j(2^l+|u|)$. Summing over $l<i$ we get $\operatorname{dist}(u,L_j)\le\operatorname{dist}(u,L_{j,i})+C2^{3i/2}\delta_j$ for $|u|\le2^i$, and (4.4) follows from $\int_{B(0,2^i)}\operatorname{dist}(u,L_{j,i})^2d\nu_j\le2^{2i}\,2^i\delta_j^2\,\nu_j(B(0,2^i))$. If $2^i>N_j$, then $\delta_j^2\ge\frac{2t_j}{r_{0,j}}=\frac1{2N_j}\ge2^{-i-1}$ by (4.1), and $|x''-b_j|\le2^{i+1}$ on $B(0,2^i)$; so the left side is at most $C2^{2i+in}\le C2^{i(n+3)}\delta_j^2$.

By (4.4), Cauchy–Schwarz and summation over dyadic shells, for $\rho\ge1$

(4.5) $\displaystyle\int_{|y|>\rho}\frac{|y''-b_j|}{|y|^{n+2}}\,d\nu_j(y)\le C\rho^{-1/2}\,\delta_j.$

**4.4. Energy estimate.** *For every $\rho=2^i\ge1$ there is $C_\rho$ with, for large $j$,*

(4.6) $\displaystyle\iint_{B(0,\rho)^2}\frac{|x''-y''|^2}{|x-y|^{n+1}}\,d\nu_jd\nu_j\le C_\rho\,\delta_j^2.$

Proof. Let $\psi$ be Lipschitz, $\psi=1$ on $B(0,\rho)$, $\psi=0$ off $B(0,2\rho)$, $0\le\psi\le1$, $|\nabla\psi|\le\frac1\rho$; $\bar b=\int\psi^2x''d\nu_j/\int\psi^2d\nu_j$, $\mathsf a(x)=x''-\bar b$ and $Y=\psi^2\mathsf a$, a Lipschitz field with values in $L^\perp$ and $\int Yd\nu_j=0$. By (4.4) $|\bar b-b_j|\le C_\rho\delta_j$, so (4.4) and (4.5) hold with $\mathsf a$ in place of $x''-b_j$ and constants $C_\rho$. The pointwise identity
$$(\mathsf a(x)-\mathsf a(y))\cdot(\psi(x)^2\mathsf a(x)-\psi(y)^2\mathsf a(y))=|\psi(x)\mathsf a(x)-\psi(y)\mathsf a(y)|^2-(\psi(x)-\psi(y))^2\,\mathsf a(x)\cdot\mathsf a(y)$$
and $K(x-y)\cdot(Y(x)-Y(y))=\frac{(\mathsf a(x)-\mathsf a(y))\cdot(Y(x)-Y(y))}{|x-y|^{n+1}}$ give, with $B'=B(0,4\rho)$,
$$\frac12\iint_{B'\times B'}\frac{|\psi\mathsf a(x)-\psi\mathsf a(y)|^2}{|x-y|^{n+1}}=\mathcal B_j(Y)-\mathsf F+\frac12\iint_{B'\times B'}\frac{(\psi(x)-\psi(y))^2\mathsf a(x)\cdot\mathsf a(y)}{|x-y|^{n+1}},\quad\mathsf F=\int\psi(x)^2\mathsf a(x)\cdot\int_{|y|>4\rho}\frac{\mathsf a(x)-\mathsf a(y)}{|x-y|^{n+1}}d\nu_j(y)d\nu_j(x).$$
The last double integral is at most $\frac{1}{\rho^2}\iint_{B'\times B'}|x-y|^{1-n}|\mathsf a(x)|^2\le C_\rho\delta_j^2$. In $\mathsf F$ the term with $\mathsf a(x)$ is at most $\frac C\rho\int\psi^2|\mathsf a|^2d\nu_j\le C_\rho\delta_j^2$; in the term with $\mathsf a(y)$ we may subtract $|y|^{-n-1}$ from $|x-y|^{-n-1}$, because $\int\psi^2\mathsf a\,d\nu_j=0$; the difference is at most $C\rho|y|^{-n-2}$, and by (4.5) this term is at most $C_\rho\delta_j\int\psi^2|\mathsf a|d\nu_j\le C_\rho\delta_j^2$. The pairs with one point off $B'$ contribute at most $C_\rho\delta_j^2$ to $\mathscr E_j(\psi\mathsf a)$. So
$$\mathscr E_j(\psi\mathsf a)\le2|\mathcal B_j(Y)|+C_\rho\delta_j^2,\qquad\mathscr E_j(Y)\le2\mathscr E_j(\psi\mathsf a)+C_\rho\delta_j^2,$$
the second because $|Y(x)-Y(y)|\le|\psi\mathsf a(x)-\psi\mathsf a(y)|+|\psi(x)-\psi(y)||\psi\mathsf a(y)|$. With (4.3), $|\mathcal B_j(Y)|\le C_\rho\delta_j\mathscr E_j(Y)^{1/2}$; so $\mathscr E_j(\psi\mathsf a)\le C_\rho\delta_j(\mathscr E_j(\psi\mathsf a)+\delta_j^2)^{1/2}+C_\rho\delta_j^2$, and (4.6) follows. $\square$

**4.5. The limit of the normalized heights.** Let $\mathsf a_j(x)=\delta_j^{-1}(x''-b_j)$. By (4.4) $\int_{B(0,2^i)}|\mathsf a_j|^2d\nu_j\le C2^{i(n+3)}$. After passing to a subsequence $\mathsf a_j\nu_j\to c_0\,\mathfrak a\,\mathcal L^n|_L$ weakly with $\mathfrak a\in L^2_{loc}(\mathbb R^n;\mathbb R^{d-n})$ [for $\varphi\in C_c$, $|\int\varphi\mathsf a_jd\nu_j|\le C(\int\varphi^2d\nu_j)^{1/2}$], and

(4.7) $\displaystyle\int_{B(0,2^i)}|\mathfrak a|^2dx\le C\,2^{i(n+3)}\qquad(i\ge0).$

**4.6. The equation for $\mathfrak a$.** For $\varphi\in C_c^\infty(\mathbb R^n)$ let $\mathsf L\varphi(x)=\mathrm{p.v.}\!\int_{\mathbb R^n}\frac{\varphi(x)-\varphi(y)}{|x-y|^{n+1}}dy$, a multiple of $(-\Delta)^{1/2}\varphi$; if $\int\varphi=0$, then $|\mathsf L\varphi(x)|\le C_\varphi(1+|x|)^{-n-2}$. *Claim:*

(4.8) $\displaystyle\int_{\mathbb R^n}\mathfrak a\;\mathsf L\varphi\,dx=0$ *for all $\varphi\in C_c^\infty(\mathbb R^n)$ with $\int\varphi=0$* (absolutely convergent by (4.7)).

Proof. Let $v\in\{0\}\times\mathbb R^{d-n}$ be a unit vector. Extend $\varphi$ to a Lipschitz function on $\mathbb R^d$ with compact support that does not depend on $x''$ near $L$, let $\phi_0\ge0$ be Lipschitz with compact support, $\phi_0(0)>0$, and $\varphi_j=\varphi-t_j\phi_0$, $t_j=\int\varphi\,d\nu_j/\int\phi_0d\nu_j\to0$. All supports lie in some $B(0,\rho)$. By (4.3) $\delta_j^{-1}\mathcal B_j(\varphi_jv)\to0$. On the other hand, as $\int\varphi_jd\nu_j=0$, with $\mathsf a_j^v=\mathsf a_j\cdot v$ and $B'=B(0,2\rho)$
$$\delta_j^{-1}\mathcal B_j(\varphi_jv)=\frac12\iint_{B'\times B'}\frac{(\mathsf a_j^v(x)-\mathsf a_j^v(y))(\varphi_j(x)-\varphi_j(y))}{|x-y|^{n+1}}+\int\varphi_j(x)\int_{|y|>2\rho}\Big[\frac{\mathsf a_j^v(x)}{|x-y|^{n+1}}-\mathsf a_j^v(y)\Big(\frac1{|x-y|^{n+1}}-\frac1{|y|^{n+1}}\Big)\Big].$$
In the first integral the part $|x-y|<\tau$ is at most $C_\rho\tau^{1/2}$ by Cauchy–Schwarz and (4.6); in the second one the part $|y|>R$ is at most $C_\rho(R^{-1}+R^{-1/2})$ by (4.4), (4.5). The remaining parts have bounded kernels with compact support that are continuous off a null set of the limit measure, and they are linear in $\mathsf a_j\nu_j$; since $(\mathsf a_j\nu_j)\otimes\nu_j\to c_0^2\,\mathfrak a(x)\,dxdy$ weakly (with locally bounded variations) and $\varphi_j\to\varphi$ uniformly, they converge to the corresponding integrals for $\mathfrak a$. So the same expression with $c_0^2\mathfrak a^v(x)dxdy$ and $\varphi$ is $0$ (the integrals over $|x-y|<\tau$ and $|y|>R$ being small in the limit also); by symmetrization it is $c_0^2\int\mathfrak a^v\,\mathsf L\varphi\,dx$. $\square$

**4.7. $\mathfrak a$ is affine.** Let $G$ be a Schwartz function on $\mathbb R^n$ with $\hat G\in C_c^\infty(\mathbb R^n\setminus\{0\})$. Then $G=\mathsf L\varphi$ with a Schwartz function $\varphi$, $\hat\varphi=\frac{\hat G}{c|\xi|}$, $\int\varphi=0$. (4.8) holds for $\varphi$: approximate $\varphi$ by $\chi(\frac\cdot\rho)\varphi-c_\rho\chi$ with $c_\rho\to0$ rapidly; for $w$ with $\int w=0$, $\sup_x(1+|x|)^{n+2}|\mathsf Lw(x)|$ is bounded by a Schwartz seminorm of $w$, which tends to $0$ for the difference, and $\int|\mathfrak a|(1+|x|)^{-n-2}dx<\infty$ by (4.7). So $\int\mathfrak a\,G\,dx=0$ for all these $G$, $\operatorname{supp}\hat{\mathfrak a}\subset\{0\}$, and $\mathfrak a$ is a polynomial. By (4.7) $\int_{B(0,R)}|\mathfrak a|^2\le CR^{n+3}$, so its degree is at most $1$.

**4.8. End of the proof of Proposition 4.1.** Extend $\mathfrak a$ to $\mathbb R^d$ by $\mathfrak a(x)=\mathfrak a(x')$ (affine), and let $w_j=\mathsf a_j-\mathfrak a$. Then $w_j\nu_j\to0$ weakly, and by (4.6) $\iint_{B(0,1)^2}\frac{|w_j(x)-w_j(y)|^2}{|x-y|^{n+1}}d\nu_jd\nu_j\le C$. *Claim: $\int_{B(0,1/2)}|w_j|^2d\nu_j\to0$.* Let $0<\tau<\frac14$, $\omega\in C_c(U(0,1))$, $0\le\omega\le1$, $\omega=1$ on $B(0,\frac12)$, and for $x\in\operatorname{supp}\nu_j\cap B(0,\frac12)$
$$w_j^\tau(x)=\frac{\int\omega(\frac{x-y}\tau)w_j(y)d\nu_j(y)}{\int\omega(\frac{x-y}\tau)d\nu_j(y)}.$$
As $\nu_j\to c_0\mathcal L^n|_L$ and the points of $\operatorname{supp}\nu_j\cap B(0,\frac12)$ converge uniformly to $L$, the denominators are at least $c\tau^n$ for $j\ge j(\tau)$, with $c$ independent of $\tau$; the numerators tend to $0$ uniformly in $x$, because the functions $\omega(\frac{x-\cdot}\tau)$ form a compact set in $C_c$. So $w_j^\tau\to0$ uniformly, and by Cauchy–Schwarz
$$\int_{B(0,1/2)}|w_j-w_j^\tau|^2d\nu_j\le\frac1{c\tau^n}\iint_{B(0,1)^2,\,|x-y|<\tau}|w_j(x)-w_j(y)|^2d\nu_jd\nu_j\le\frac{\tau^{n+1}}{c\,\tau^n}\,C=C\tau .$$
Let $j\to\infty$ and then $\tau\to0$. This proves the claim.

The set $L_j'=\{x''=b_j+\delta_j\mathfrak a(x')\}$ is an $n$-plane, $\operatorname{dist}(x,L_j')\le|x''-b_j-\delta_j\mathfrak a(x')|=\delta_j|w_j(x)|$. So
$$\beta(z_j,\tfrac{t_j}2)^2=\beta_{\nu_j}(0,\tfrac12)^2\le\frac{4\,\delta_j^2}{\nu_j(B(0,\frac12))}\int_{B(0,1/2)}|w_j|^2d\nu_j=o(\delta_j^2),$$
which contradicts (4.2). $\square$

**4.9. Iteration.** *Let $\epsilon_F$ be the number of Proposition 4.1 for $\eta=2^{-1/2}$, $i_0=\lfloor1/\epsilon_F\rfloor$, $o^*(z,t)=\max_{0\le i\le i_0}o(z,2^it)$. Let $z\in\operatorname{supp}\mu$, $t_k=2^{-k}t_0$, $0\le k\le k_*\leq\infty$, $D_z(t_k)\ge\kappa$ for these $k$, $\delta(z,t_0)\le\frac{\epsilon_F}4$ and $S^2:=\sum_{k\le k_*}o^*(z,t_k)^2\le\frac{\epsilon_F^4}{256}$. Then $\delta(z,t_k)\le\epsilon_F$ for $k\le k_*$ and*

(4.9) $\displaystyle\sum_{0\le k\le k_*}\beta(z,t_k)^2\le C\big(\delta(z,t_0)^2+\epsilon_F^{-2}S^2\big).$

Proof. Put $\delta_k=\delta(z,t_k)$. If $\delta_k\le\epsilon_F$, (4.1) and Proposition 4.1 give $\delta_{k+1}\le2^{-1/2}\delta_k+\epsilon_F^{-1}o^*(z,t_k)$. So by induction $\delta_k\le2^{-k/2}\delta_0+\epsilon_F^{-1}\sum_{l<k}2^{-(k-1-l)/2}o^*(z,t_l)\le\delta_0+2\epsilon_F^{-1}S\le\epsilon_F$, and Young's inequality for the convolution gives (4.9), as $\beta(z,t_k)\le\delta_k$. $\square$

# 5. Proof of Theorem 5

We use two published theorems.

*[ENV]* N. Edelen, A. Naber, D. Valtorta, Quantitative Reifenberg theorem for measures, arXiv:1612.08052, Corollary 2.13, part U, with their truncation parameter equal to $0$: *let $\sigma\ge0$ be a Borel-regular measure supported in the unit ball $B_1$ of $\mathbb R^d$, $\mathcal C\supset\operatorname{spt}\sigma$ closed, $r_x\in(0,1]$ for $x\in\mathcal C$, $M,\Gamma\ge0$ and $\sigma\{z\in B_1:\int_{r_z}^2\beta^n_{\sigma,2}(z,r)^2\frac{dr}r>M\}\le\Gamma$, where $\beta^n_{\sigma,2}(z,r)^2=\inf_Lr^{-n-2}\int_{B_r(z)}\operatorname{dist}(u,L)^2d\sigma$. If $\sigma(B_{r_x}(x))\le b\,r_x^n$, then $\sigma(B_1)\le c(d)(b+M)+\Gamma$.*

*[AT]* J. Azzam, X. Tolsa, GAFA 25 (2015), Theorem 1.1, as quoted in the statement file.

**5.1. The main step. Proposition 5.1.** *Let $\mu$ be as in 3.0, $x$ a Lebesgue point, $r_i\to0$, $D_x(r_i)\ge a_0>0$. There are $\kappa>0$ and $C_x$ such that for infinitely many $i$ there are $y_i\in\operatorname{supp}\mu$, $|y_i-x|\le C_xr_i$, and a Borel set $G_i\subset\operatorname{supp}\mu\cap B(y_i,r_i)$ with $\mu(G_i)\ge\frac12\mu(B(y_i,r_i))$, $D_{y_i}(r)\ge\kappa$ for all $0<r\le r_i$, and $\sum_{k\ge0}\beta(z,2^{-k}r_i)^2<\infty$ for all $z\in G_i$.*

Proof. *Choice of the constants.* $C,c$ depend on $\Lambda$ and admissible constants. Let $c_6$ be the constant of Lemma 3.2, and
1. $\kappa=c_7a_0$ with a small $c_7\leq c_6/C_0'$, to be fixed below, depending on $\Lambda$ and admissible constants;
2. $\epsilon_F,i_0$ from 4.9 for this $\kappa$; $\epsilon_1\in(0,1)$ small, depending on $\kappa,\epsilon_F$; 3. $A\ge2^{i_0+4}$ large, depending on $\epsilon_F,\epsilon_1$; 4. $\epsilon$ small, depending on all these.

Take $i$ large and $y=y_i$, $L_i$ from Lemma 3.2 for $A,\epsilon$; let $R=r_i$, $AR\le\frac{r_0}8$. By (G2') $D_z(t)\ge\frac{c_6a_0}{C_0'}\ge\kappa$ for $z\in\operatorname{supp}\mu$, $R\le t\le AR$. Let
$$r_*=\inf\{r\in(0,R]:D_y(t)\ge C_0'\kappa\text{ for all }t\in[r,R]\}\in[0,R]$$
($C_0'\kappa\le c_6a_0$). Then $D_z(t)\ge\kappa$ for all $z\in\operatorname{supp}\mu$ and $r_*<t\le AR$; and if $r_*>0$, then by doubling and (G2')

(5.1) $\mu(B(z,2r_*))\le C\kappa\,r_*^n$ for all $z\in\operatorname{supp}\mu$.

*Flatness at the first scale.* Let $z\in\operatorname{supp}\mu\cap B(y,R)$. For $2^{m+1}\le A$, $B(z,2^mR)\subset B(y,AR)$, so by Lemma 3.2 $\beta(z,2^mR)^2\le\frac{\epsilon^2R^2\mu(B(y,R))}{2^{2m}R^2\mu(B(z,2^mR))}\le C\epsilon^2$; for $2^{m+1}>A$ use $\beta\le1$ and $2^{-m/2}\le2A^{-1/2}$. So

(5.2) $\delta(z,R)\le C\epsilon+2A^{-1/2}\le\frac{\epsilon_F}4$.

*The good set.* The scales $2^{-k}R$ that occur below are $>r_*$. Apply Lemma 3.3 with $\rho=R$, $t_+=2^{i_0}R$, $t_-$ the smallest number $2^{-k}t_+>r_*$ (any $t_->0$ if $r_*=0$, and then $t_-\to0$), and the constant vector $F(x)$: as $R+4t_+\le AR$, Lemma 3.2 gives
$$\int_{B(y,R)}\sum_{k:\,2^{-k}t_+>r_*}\bar o_k(z)^2d\mu(z)\le C_\kappa\int_{B(y,AR)}|F-F(x)|^2d\mu\le C_\kappa\,\epsilon^2\mu(B(y,R)).$$
Let $G$ be the set of all $z\in\operatorname{supp}\mu\cap B(y,R)$ with $(i_0+1)\sum_k\bar o_k(z)^2\le\epsilon_1^2$. By Chebyshev's inequality $\mu(G)\ge\frac12\mu(B(y,R))$ if $\epsilon$ is small. For $z\in G$, $\sum_{k\ge0,\,2^{-k}R>r_*}o^*(z,2^{-k}R)^2\le\epsilon_1^2\le\frac{\epsilon_F^4}{256}$. By (5.2) and 4.9 (with $t_0=R$), for all $z\in G$

(5.3) $\displaystyle\sum_{k\ge0,\ 2^{-k}R>r_*}\beta(z,2^{-k}R)^2\le M_0:=C(\epsilon^2+A^{-1}+\epsilon_F^{-2}\epsilon_1^2).$

*$r_*=0$.* Suppose $r_*>0$. Let $\sigma(E)=(2R)^{-n}\mu(G\cap(y+2RE))$, a measure supported in $B_{1/2}\subset B_1$, let $\mathcal C$ be the closure of $\frac1{2R}(G-y)$ and $r_\xi=\frac{r_*}R\le1$ for $\xi\in\mathcal C$ (this corresponds to the radius $2r_*$ for $\mu$). By (5.1) $\sigma(B_{r_\xi}(\xi))\le b\,r_\xi^n$ with $b=C\kappa$. If $\xi=\frac{z-y}{2R}$, $z\in G$, and $t=2Rr$, then by Lemma 3.1
$$\beta^n_{\sigma,2}(\xi,r)^2\le\inf_Lt^{-n-2}\int_{B(z,t)}\operatorname{dist}(u,L)^2d\mu\le\Lambda\,\beta(z,t)^2 .$$
For $2r_*\le t\le R$ choose $k$ with $2^{-k-1}R<t\le2^{-k}R$; then $2^{-k}R>r_*$ and $\beta(z,t)^2\le C\beta(z,2^{-k}R)^2$. For $R\le t\le4R$, $\beta(z,t)^2\le C\epsilon^2$. So $\int_{r_\xi}^2\beta^n_{\sigma,2}(\xi,r)^2\frac{dr}r\le C(M_0+\epsilon^2)=:M$ for all these $\xi$, and [ENV] with $\Gamma=0$ gives
$$\frac{\mu(G)}{(2R)^n}=\sigma(B_1)\le c(d)(b+M)\le C_{12}\big(c_7a_0+M_0+\epsilon^2\big).$$
On the other hand $\mu(G)\ge\frac12\mu(B(y,R))\ge\frac12c_6a_0R^n$. If $c_7$ is so small that $2^nC_{12}c_7\le\frac{c_6}8$, and then $\epsilon_1$, $A^{-1}$, $\epsilon$ are so small that $2^nC_{12}(M_0+\epsilon^2)\le\frac{c_6a_0}8$, this is a contradiction. So $r_*=0$, that is $D_y(r)\ge C_0'\kappa\ge\kappa$ for $0<r\le R$, and by (5.3) $\sum_{k\ge0}\beta(z,2^{-k}R)^2<\infty$ for $z\in G$. $\square$

**5.2. Theorem 5 (proved).** *(a) Let $\mu$ be a finite measure with (G2), (L) for some $r_0>0$, let $R_\mu$ be bounded and $\limsup_{r\to0}D(r)>0$. Then $\liminf_{r\to0}D(r)>0$ and $\mu$ is $n$-rectifiable. (b) If $0<\mathcal H^n(E)<\infty$, $\mu=\mathcal H^n|_E$ satisfies (G2), (L), and $R_\mu$ is bounded, then $E$ is $n$-rectifiable up to a set of $\mathcal H^n$-measure $0$.*

Proof. *(a), the lower density.* $a:=\limsup_{r\to0}D(r)\in(0,\infty)$ by Lemma 3.1. Let $x$ be a Lebesgue point and $r_i\to0$ with $D(r_i)\ge\frac a2$, so $D_x(r_i)\ge\frac a{2C_0}$. Proposition 5.1 gives $y\in\operatorname{supp}\mu$, $R>0$, $\kappa>0$ with $D_y(r)\ge\kappa$ for $0<r\le R$. By (G2) $D(r)\ge\kappa/C_0$ for these $r$.

*(a), rectifiability.* Let $\mathcal G$ be the set of all $z\in\operatorname{supp}\mu$ with $\sum_{k\ge0}\beta(z,2^{-k})^2<\infty$; as $\beta(z,t)\le C\beta(z,t')$ for $\frac{t'}2\le t\le t'\leq \frac{r_0}{4}$, dyadic sequences with another starting value give the same set. *$\mu(\operatorname{supp}\mu\setminus\mathcal G)=0$:* otherwise there is a Lebesgue point $x$ of $F$ that is also a point of density of the complement of $\mathcal G$, that is $\mu(\mathcal G\cap B(x,r))/\mu(B(x,r))\to0$ for $r\to0$. By the first part $D_x(r)\ge a_0>0$ for small $r$. Apply Proposition 5.1 with $r_i=2^{-i}$: for infinitely many $i$, $G_i\subset\mathcal G\cap B(x,(C_x+1)r_i)$ and $\mu(G_i)\ge\frac12\mu(B(y_i,r_i))\ge c_x\mu(B(x,(C_x+1)r_i))$ with $c_x>0$ independent of $i$, a contradiction.
So for $\mu$-almost every $z$, $\int_0^1\inf_L\frac1{r^n}\int_{B(z,r)}\frac{\operatorname{dist}(u,L)^2}{r^2}d\mu(u)\frac{dr}r\le C+C\Lambda\sum_k\beta(z,2^{-k})^2<\infty$, and $0<\limsup_{r\to0}r^{-n}\mu(B(z,r))\le\Lambda$. By [AT] $\mu$ is $n$-rectifiable. (Absolute continuity with respect to $\mathcal H^n$ also follows directly from Lemma 3.1.)

*(b)* For $\mathcal H^n$-almost every $x\in E$ we have $\limsup_{r\to0}r^{-n}\mathcal H^n(E\cap B(x,r))\ge c(n)>0$ (a standard density theorem), and almost every $x\in E$ lies in $\operatorname{supp}\mu$. So $\limsup D>0$ and (a) applies: $\mathcal H^n$-almost all of $E$ is covered by countably many Lipschitz images of $\mathbb R^n$. $\square$

# 6. Remarks

1. *Main ideas.* (a) Lemma 1.1: the borderline case $h(r)\approx r^{n+1}$ lives on an $(n+1)$-dimensional subspace, where $K$ is the gradient of the fundamental solution; positivity of the tangential divergence for *all* far masses, (1.2), and Lemma 1.3 (the far field is linear up to a bounded smooth error, even if its size tends to $\infty$) allow the passage to the limit. (b) Theorem 6: by (G2) translates keep the density function; rigidity of measures with bounded density in half-spaces (Lemma 2.3). No regularity theory is needed. (c) Theorem 5: flat balls exist by Theorem 6; flatness improves by compactness (the limit equation is $(-\Delta)^{1/2}\mathfrak a=0$); the error is the oscillation of $R\mu$ in a norm of order $-\frac12$, which is square summable; it controls $\sum\beta^2$ at most points of a flat ball, and [ENV] turns this into a lower bound for the density.

2. *More than asked.* $c_*$ in Theorem 6 depends only on $n,d,C_0$. Lemma 1.1 holds for all $\nu\in\mathcal R$, that is with $\int_1^\infty h(t)t^{-n-2}dt<\infty$ in place of $\nu(B(x,r))\le\Lambda r^n$. By Lemma 2.7 the translates of every measure as in Theorem 6 have $c\,\mathcal L^n|_L$ as a weak limit.

3. *Order of the constants.* Section 1: $C_9$; $\epsilon(M)$ for each $M$; $M_3,\epsilon_3,\epsilon_4$ (Lemma 1.3); $M_2,\epsilon_0$ (Lemma 1.4, by contradiction, with $\varepsilon_j$ chosen after $j$); $\epsilon_1=k_2$. Section 5: $\Lambda$, $c_6$, $C_{12}$; $c_7$; $\kappa=c_7a_0$; $\epsilon_F$, $i_0$; $\epsilon_1$; $A$; $\epsilon$; then $i$ (the scale $R=r_i$).

4. *Points on which the validity depends most.* (i) Lemma 1.4: boundedness of $\mathsf B_j,c_j$ and the sign in (1.2); the choice of $W_j$ as an invariant subspace of $\mathsf A_j$ (no term with $x-P_Wx$, which would be multiplied by a large matrix). (ii) Lemma 2.3: both ends $r\to0$, $r'\to\infty$, in the two cases $\liminf\theta=0$ and $\liminf\theta>0$. (iii) Lemma 2.5: the weak limit is one of translates, not of dilates, so (G2) keeps $\theta$. (iv) Lemma 3.3: Poincaré's inequality (3.2) needs the lower density bound at the scales used; it is available down to the stopping scale $r_*$. (v) (4.4) at all scales, also beyond $r_0$ (this is why $\beta=1$ there); the cancellation $\int\psi^2\mathsf a\,d\nu_j=0$ in $\mathsf F$. (vi) In 5.1 the constant $c_7$ is fixed before $\epsilon_F$, and $C_{12}$ does not depend on $\kappa$.

5. *Used without proof.* Weak compactness; Lebesgue points and density points for doubling measures; Calderón–Zygmund theory; $Dv=0$ almost everywhere on $\{v=0\}$ for Sobolev functions; elementary facts on Riesz transforms and $(-\Delta)^{1/2}$ (molecules, multipliers); upper densities of $\mathcal H^n|_E$; [ENV], Corollary 2.13 U; [AT], Theorem 1.1. From Part 1: Section 0, the proof of Lemma 1.3, the proofs of Lemmas 2.1, 2.2, formula (3.1). The excluded theorem on AD-regular measures was not used.

6. *Not checked:* novelty and literature. The wording of [ENV], Corollary 2.13, was compared with the arXiv version; [AT] is quoted from the statement file. No numerical experiments.
