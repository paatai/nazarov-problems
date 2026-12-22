Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A3.md`, target `nodal-variance-general`

Tuesday 22 December 2026, times in Pacific time. Statements file: md5 66d3802d8baf58ba4ec2e7c8ef63e3c4 (named in `MAIN_READY_A3.txt`). First version.

## 1. Verdicts

| Claim | Verdict | What the proof below uses |
|---|---|---|
| 1 (condition (B)) | **VALID** | nothing |
| 2 (every level) | **VALID** | nothing; own proof for every $\ell$, the case $\ell=0$ (Fact 1) included |
| 3 (Theorem 13) | **VALID** | Fact 3 and Fact 4. Claim 2 and Facts 1, 2 are **not** needed for (a)–(c); in (d) Claim 2 for $\ell=0$ is needed only for the definition of $\sigma^2(F)$ |
| 4 (Corollary 14) | **VALID** | Claim 3 |

No correction of a statement is necessary. The dependence of Claim 3 on Claim 2, which the statements file announces, can be removed (Section 5.4).

**What I read.** Only the statements file and `MAIN_READY_A3.txt`; the latter names claims and lemma numbers, no proofs. At 04:47 PT, before I had read the rule against it, I listed the file names of the target folder once (names and times, no contents). Earlier today, for other tasks, I had read parts of the sheets N096, N225 and N088 and I am the writer of `paper/nodal-count-variance-upper`; this includes a summary of a proof for the random plane wave that starts from the Ornstein–Uhlenbeck semigroup and the derivative of the count. I had seen nothing of this target.

## 2. Conventions

$|A|$ is the volume of $A$, $Q=[0,1)^m$, $B(x,r)$ an open ball. $C$ denotes constants that do not depend on $R$. $X\ge Y$ for symmetric matrices is the order of quadratic forms. As $\mu$ is symmetric, (O) holds with $O\cup(-O)$ in place of $O$; I assume $O=-O$.

*Spectral representation.* $\mathcal H$ is isometric to the real space $L^2_h(\mu)$ of all $a\in L^2(\mu)$ with $a(-\xi)=\overline{a(\xi)}$, by $h_a(q)=\int a(\xi)e^{-iq\cdot\xi}d\mu$. The function $K(x-\cdot)$ belongs to $e_x(\xi)=e^{ix\cdot\xi}$. $I_q(g)$, $g\in L_h^2(\mu^{\otimes q})$ symmetric, is the multiple Wiener integral, $\mathbb E I_q(g)^2=q!\|g\|^2$, and $F(x)=I_1(e_x)$. $W_q$ is the projection onto the chaos of order $q$. The translation by $x$ acts on kernels by multiplication with $e_x^{\otimes q}$. $D$ is the derivative with values in $\mathcal H$, $\delta$ its adjoint; $\delta D=q$ on the chaos of order $q$, $D W_q=W_{q-1}D$, and $\mathbb E|\delta u|^2\le q\,\mathbb E\|u\|^2$ if $u$ has values in the chaos of order $q-1$.

*Two points.* For $H\in C^1$ let $U_H(x)=(H(x),\nabla H(x))$.

**(2.1)** *Under (O), for every $r>0$ there is $c_r>0$ with $\operatorname{Cov}(U_F(0),U_F(x))\ge c_r$ for all $|x|\ge r$.* Proof: $F=F_1+F_2$ in law with independent fields, where $F_2$ has the spectral measure $\varepsilon_0\mathbf 1_Od\xi$. So the covariance is at least the one for $F_2$. This is non-degenerate for $x\ne0$: otherwise $(\alpha+i\beta\cdot\xi)+(\alpha'+i\beta'\cdot\xi)e^{ix\cdot\xi}=0$ on $O$, hence on $\mathbb R^m$, and all coefficients are $0$. It is continuous in $x$ and tends to $\operatorname{diag}(\operatorname{Cov}U_{F_2},\operatorname{Cov}U_{F_2})>0$ as $|x|\to\infty$ (Riemann–Lebesgue).

## 3. Claim 1

**(a), first criterion.** Let $S=\sum_z\sup_{Q_z}\rho$, $Q_z=z+[0,1]^m$. Let $h=h_a$ and $h=\sum_zh_z$, $h_z(q)=\int_{Q_z}a\,e^{-iq\cdot\xi}\rho\,d\xi$. Up to the factor $e^{-iq\cdot z}$ the function $h_z$ has its Fourier transform in $[0,1]^m$, so for sets $\mathcal P$ with mutual distances $\ge1$ (Plancherel–Pólya)
$$\sum_{p\in\mathcal P}\sup_{|q-p|\le1}|h_z(q)|^2\le C\int|h_z|^2dx=C(2\pi)^m\int_{Q_z}|a|^2\rho^2d\xi\le C'\sup_{Q_z}\rho\int_{Q_z}|a|^2\rho\,d\xi .$$
By the triangle inequality in $\ell^2(\mathcal P;L^\infty)$ and the Cauchy–Schwarz inequality the square root of the sum for $h$ is at most $\sum_z(C'\sup_{Q_z}\rho)^{1/2}(\int_{Q_z}|a|^2\rho)^{1/2}\le(C'S)^{1/2}\|h\|$.

**(a), second criterion.** Let $k^*(x)=\sup_{|y-x|\le1}|K(y)|$ be integrable. Let $\mathcal P$ be finite, $|q_p-p|\le1$, $c_p\in\mathbb R$. Then
$$\Big(\sum_pc_ph(q_p)\Big)^2\le\|h\|^2\sum_{p,p'}c_pc_{p'}K(q_p-q_{p'})\le\|h\|^2\Big(\sup_p\sum_{p'}|K(q_p-q_{p'})|\Big)\sum_pc_p^2 .$$
$|K(q_p-q_{p'})|$ is at most $C$ times the integral of $k^*$ over $B(q_p-q_{p'},1)$, and these balls have bounded overlap for fixed $p$. So the supremum is at most $C\int k^*$. Take the supremum over $(c_p)$ with $\sum c_p^2\le1$ and over $q_p$.

**(b)** *Bounded density.* For $v\in[0,1]^m$ (B) with $\mathcal P=v+\mathbb Z^m$ gives $\sum_{p\in\mathbb Z^m}|h(p+v)|^2\le B_F\|h\|^2$. Integration over $v$ gives $\int_{\mathbb R^m}|h|^2dx\le B_F\|h\|^2$ for all $h\in\mathcal H$. For $h=h_a$ this says that the measure $a\mu$ has a square integrable Fourier transform; so $a\mu$ has a density in $L^2$, and $(2\pi)^m\|a\mu\|_{L^2(d\xi)}^2\le B_F\int|a|^2d\mu$. With $a=\mathbf 1_A$, $A=-A$, we see that $\mu=\rho\,d\xi$ and $\int_A\rho^2d\xi\le C'\int_A\rho\,d\xi$. Hence $\rho\le C'$ almost everywhere.

*Square integrability.* $K\in\mathcal H$ (with $\zeta=F(0)$), $\|K\|^2=K(0)$. For every $v\in[0,1]^m$ (B) gives $\sum_{p\in\mathbb Z^m}\sup_{|q-p-v|\le1}|K(q)|^2\le B_FK(0)$. Integrate over $v$.

*Derivatives.* As the paths are $C^3$, the derivatives of order $\le3$ are Gaussian and are limits in $L^2(\mathbb P)$ of difference quotients; so $\int|\xi|^6d\mu<\infty$. Then $\partial^\alpha K$ is the Fourier transform of the integrable function $(i\xi)^\alpha\rho$ for $|\alpha|\le6$, and it tends to $0$ by the Riemann–Lebesgue lemma. $\square$

## 4. Claim 4 (from Claim 3)

Let $p\in X$ be a point at which the third and the fourth hypothesis hold.

*Paths.* The functions $\mathbb EF_{L,p}(v)F_{L,p}(w)$ have bounded derivatives of order $\le4$ in each variable for $|v|,|w|\le1$, and they converge to $k_p(v-w)$. So $\mathbb E|\Delta F_p|^2$ is bounded for the normalized difference quotients $\Delta$ of order $4$, that is, $\int|\xi|^8d\mu_p<\infty$. By Kolmogorov's criterion $F_p$ has $C^3$ paths.

*(O)* is the fourth hypothesis.

*(B).* As in Section 3, (B) with the constant $B$ is equivalent to: for all finite $\{p_1,\dots,p_n\}$ with mutual distances $\ge1$ and all $q_j$ with $|q_j-p_j|\le1$ the matrix $(k_p(q_i-q_j))_{i,j}$ has norm at most $B$. Divide $\{p_j\}$ into $C_m$ sets with mutual distances $\ge4$. In each of them $|q_i-q_j|\ge2$, so $L\,d(E_pq_i,E_pq_j)\ge1$ for large $L$, because $L\,d(E_pv,E_pw)\to|v-w|$. The second hypothesis with the points $E_pq_j$ as centres gives $\sum_j|h(E_pq_j)|^2\le B_L\|h\|^2$ on the reproducing kernel space of $f_L$; so $(\mathbb EF_{L,p}(q_i)F_{L,p}(q_j))_{i,j}$ has norm at most $B_L$ (for sections the frame changes only signs, which do not matter). Let $L\to\infty$: each of the $C_m$ blocks of $(k_p(q_i-q_j))$ has norm at most $\sup_LB_L$. The Cauchy–Schwarz inequality for the $C_m$ sets gives (B) with $B_{F_p}\le C_m\sup_LB_L$.

So $F_p$ satisfies all hypotheses of Claim 3, and Claim 3(d) is the assertion. $\square$

## 5. Claim 3

Let (B) and (O) hold; $\mu=\rho\,d\xi$ with $\rho$ bounded. By Claim 1(b) and (O) Fact 3 applies. $\hat1_R(\xi)=\int_{\Lambda_R}e^{ix\cdot\xi}dx$ and $k_R=R^{-m}|\hat1_R|^2$. Then $k_R\ge0$ is even, $\int k_R=(2\pi)^m$, and $\int_{|\lambda|>\varepsilon}k_R\to0$ for every $\varepsilon>0$. So $V_R=R^m\int k_R\rho\le(2\pi)^m\|\rho\|_\infty R^m$.

### 5.1 The semigroup

For $0<s<1$ let $F^{(s)}=sF+(1-s^2)^{1/2}F'$ and $P_sX=\mathbb E[X(F^{(s)})\,|\,F]$, so $P_s=\sum_qs^qW_q$. Two fields $F^{(s)}$ that are built with independent copies $F'$, $F''$ have the joint law of $(F,F^t)$, $t=s^2$. So $\mathbb E(P_sN_R)^2=\mathbb E[N_R(F)N_R(F^{s^2})]$, and by Fact 3 (iv)
$$\operatorname{Var}P_sN_R=\int_0^{s^2}\Psi(t)\,dt,\qquad\mathbb E|N_R-P_sN_R|^2\le\sum_{q\ge1}(1-s^{2q})\,\mathbb E|W_qN_R|^2=\int_{s^2}^1\Psi(t)\,dt .\tag{5.1}$$

### 5.2 The derivative of $P_sN_R$

For $x$ in an open face of dimension $\ge1$ let $U_x(H)=(H(x),\nabla_xH(x))$. Given $F$, the vector $U_x(F^{(s)})$ is Gaussian with mean $sU_x(F)$ and covariance $(1-s^2)\operatorname{Cov}U_x(F)>0$. Let $q_x(F)$ be its conditional density at $(\ell,0)$ and
$$m_{R,s}(x)=q_x(F)\,\mathbb E\big[\sigma_x(F^{(s)})\,|\det\nabla_x^2F^{(s)}(x)|\ \big|\ U_x(F^{(s)})=(\ell,0),\ F\big],$$
and let $\bar m_s(x)$ be the same expression without the factor $\sigma_x$. Then
$$|m_{R,s}(x)|\le\bar m_s(x)\le C_s(1+|F(x)|+|\nabla F(x)|+|D^2F(x)|)^m,\qquad\sup_x\mathbb E\,\bar m_s(x)^2\le C_s,\tag{5.2}$$
with $C_s$ bounded on $[0,s_1]$ for every $s_1<1$. As two copies of $F^{(s)}$ are independent given $F$, we have for $t=s^2$ (disintegration of the density $\varphi_t$)
$$\mathbb E[\bar m_s(x)\bar m_s(y)]=I_t(x,y),\qquad\mathbb E[m_{R,s}(x)m_{R,s}(y)]=\varphi_t(x,y)\,\mathbb E\big[\sigma_x(F)\sigma_y(F^t)|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\,\big|\,\mathcal A_{x,y}\big].\tag{5.3}$$

**Lemma 5.1.** $DP_sN_R=s\int_{\Lambda_R}K(x-\cdot)\,m_{R,s}(x)\,dv(x)$, a Bochner integral in $\mathcal H$.

*Proof.* $P_sN_R$ is in the domain of $D$, because $\sum_qq\,s^{2q}\,\mathbb E|W_qN_R|^2<\infty$. Let $h\in\mathcal H$; then $h\in C^3$. By the Cameron–Martin theorem $(P_sN_R)(F+ah)=\mathbb E[N_R(F^{(s)})\exp(a\kappa\zeta'-\frac12a^2\kappa^2\|h\|^2)\,|\,F]$, $\kappa=s(1-s^2)^{-1/2}$, where $\zeta'$ is the variable of $F'$ that belongs to $h$. So this is differentiable in $a$, and the derivative at $a=0$ is $\langle DP_sN_R,h\rangle$ (Mehler's formula). We compute it. Fix $F=f\in C^3$ outside a null set, let $G=F^{(s)}$ given $F=f$, a Gaussian field with mean $sf$ and covariance $(1-s^2)K$, and $G_b=G+bsh$.

For an open face $\Phi$ of dimension $k\ge1$ consider the map $(x,b)\mapsto(G_b(x)-\ell,\nabla_xG_b(x))$ from $\Phi\times(0,a)$ to $\mathbb R^{k+1}$. It is $C^2$. At a zero its Jacobian determinant has the modulus $|s\,h(x)|\,|\det\nabla_x^2G_b(x)|$, because $\nabla_xG_b(x)=0$. By Bulinskaya's lemma and (2.1), almost surely: this determinant is not $0$ at the zeros; there are finitely many zeros on all faces together; no two of them have the same $b$; at a zero the gradients along the faces of higher dimension are not $0$; and no zero occurs at a time $b$ at which $G_b=\ell$ at a vertex. By Fact 3 (i), (ii) $b\mapsto N_R(G_b)$ is constant between the times of the zeros (a passage at a vertex has no effect). At a zero $(x,b)$ it jumps by $\operatorname{sgn}(h(x))\sigma_x(G_b)$: near $x$ Fact 3 (ii) applies to $\chi h$ with a cut-off $\chi$ that is $1$ near $x$, and away from $x$ the function $G_b$ has no critical point with value $\ell$ along a face, so the difference between $h$ and $\chi h$ does not matter by Fact 3 (i). The Kac–Rice formula with marks gives
$$\mathbb E[N_R(G_a)-N_R(G)]=\int_0^a\!\!\int_{\Lambda_R}s\,h(x)\,M_b(x)\,dv(x)\,db,\qquad M_b(x)=q_{x,b}\,\mathbb E\big[\sigma_x(G_b)|\det\nabla_x^2G_b(x)|\,\big|\,U_x(G_b)=(\ell,0)\big],$$
with the density $q_{x,b}$ of $U_x(G_b)$ at $(\ell,0)$. Under the condition $U_x(G_b)=(\ell,0)$ the field $G_b$ has the law of $G^x+b\,r_x$, where $G^x$ is $G$ under the condition $U_x(G)=(\ell,0)$ and $r_x$ is a fixed $C^3$ function that vanishes at $x$ together with its gradient along the face. For almost all $x$ the field $G^x$ almost surely satisfies the hypotheses of Fact 3 (ii) at $x$ and has no other critical point with value $\ell$ (Bulinskaya's lemma and (2.1)); then $\sigma_x(G^x+br_x)=\sigma_x(G^x)$ for small $b$ by Fact 3 (i). By dominated convergence $M_b(x)\to M_0(x)=m_{R,s}(x)$ as $b\downarrow0$, boundedly in $x$. So the derivative at $a=0$ is $s\int h\,m_{R,s}dv=\langle s\int K(x-\cdot)m_{R,s}(x)dv(x),h\rangle$. This holds for all $h$ in a countable dense set. $\square$

### 5.3 Use of (B)

Let $(Q_a)$ be a partition of $\Lambda_R$ into cubes with diameter $\le\frac12$ and side $\ge c$. For every function $g$ on $\Lambda_R$
$$\Big\|\int_{\Lambda_R}K(x-\cdot)g(x)\,dv(x)\Big\|^2\le C\,B_F\sum_a\Big(\int_{Q_a}|g|\,dv\Big)^2 .\tag{5.4}$$
Indeed, for $\|h\|\le1$ we have $|\int hg\,dv|\le\sum_a\sup_{Q_a}|h|\int_{Q_a}|g|dv$, and $\sum_a\sup_{Q_a}|h|^2\le CB_F$ by (B), applied to $C$ families of centres with mutual distances $\ge1$.

Let $t=s^2$. By (5.3) $\Psi(t)=\mathbb E\|\int K(x-\cdot)m_{R,s}\,dv\|^2$. With (5.4), (5.2) and (5.3)
$$0\le\Psi(t)\le CB_F\sum_a\iint_{Q_a\times Q_a}I_t(x,y)\,dv(x)dv(y).\tag{5.5}$$
(This is Fact 2(a) under (B); so Fact 2 is not needed.) The pairs in the interior contribute at most $R^m\int_{|u|\le1}\hat I_t(u)du$. If one of the points lies on a face of dimension $<m$, integrate first over the other point and over $t$, with Fact 3 (v) and $I_t(x,y)=I_t(y,x)$; this gives at most $CR^{m-1}$. So
$$\int_{s^2}^1\Psi(t)\,dt\le\varepsilon(s)R^m+CR^{m-1},\qquad\varepsilon(s)=C\int_{s^2}^1\int_{|u|\le1}\hat I_t(u)\,du\,dt\to0\quad(s\uparrow1),\tag{5.6}$$
by Fact 3 (vi), where $C$ does not depend on $s$.

### 5.4 The jump in the whole space

This section replaces the condition $\mathsf{Good}_\varrho$. (That the jump at a critical point is the same for all sufficiently large boxes is also Lemma 3, "asymptotic topological stabilisation", of the paper that is quoted in Fact 3. The statements file does not list it, so I prove what is needed.) Let $\mathcal R$ be the set of all $g\in C^3(\mathbb R^m)$ with $g(0)=0$, $\nabla g(0)=0$, $\det D^2g(0)\ne0$ and no other singular zero. By (2.1) and Bulinskaya's lemma $G^\ell\in\mathcal R$ almost surely. Fix $\beta\in C_c^\infty(B(0,1))$, $0\le\beta\le1$, $\beta=1$ on $B(0,\frac12)$, and $\beta_r=\beta(\cdot/r)$. For $g\in\mathcal R$ take a small $r$ and then a small $\delta>0$ and put $g^\pm=g\pm\delta\beta_r$. By the Morse lemma $g^\pm$ has no singular zero, and $\{g^\pm=0\}\cap\bar B(0,r)$ and $\{g^\pm\ge0\}\cap\bar B(0,r)$ have at most two components. Let $n^\pm(g)$ be the number of the **bounded** components of $\{g^\pm=0\}$ (LS), respectively of $\{g^\pm\ge0\}$ (ES), that meet $\bar B(0,r)$, let
$$\sigma^\infty(g)=n^+(g)-n^-(g)\in\{-2,\dots,2\},$$
and let $\varrho(g)<\infty$ be the smallest radius $\ge2r$ such that all these bounded components lie in $\bar B(0,\varrho(g))$.

**Lemma 5.2.** *Let $x$ be an interior point of $\Lambda_R$, $g=f(x+\cdot)-\ell\in\mathcal R$, let $f$ satisfy the hypotheses of Fact 3 (ii) at $x$ and have no other critical point with value $\ell$ along a face. If $\varrho(g)<\operatorname{dist}(x,\partial\Lambda_R)$, then $\sigma_x(f)=\sigma^\infty(g)$.*

*Proof.* $\sigma_x(f)=N_R(f^+)-N_R(f^-)$ with $f^\pm=f\pm\delta\beta_r(\cdot-x)$. A component of the level set or excursion set of $f^+$ that does not meet $\bar B(x,r)$ is also a component for $f^-$, and conversely, because the two sets agree outside $B(x,r)$ and components are isolated from each other (the level is regular). So $\sigma_x(f)$ is the difference of the numbers of the components that meet $\bar B(x,r)$ and are contained in the interior of $\Lambda_R$. An unbounded component is never contained in $\Lambda_R$, and by assumption the bounded ones among them are. $\square$

Here $r$ and $\delta$ are fixed by $g$ near $0$ and do not depend on $R$. This is allowed: if $r'<r$ and $\delta'$ are other admissible values, then along the segment from $\delta\beta_r$ to $\delta'\beta_{r'}$ the functions $f+\cdot$ have no critical point with value $\ell$ along a face, so $N_R$ does not change (Fact 3 (i)). For the same reason $\sigma^\infty(G^\ell)$ does not depend on $r$, $\delta$, $\beta$ (compare in a large cube). Let
$$m_{\infty,s}(x)=q_x(F)\,\mathbb E\big[\sigma^\infty(F^{(s)}(x+\cdot)-\ell)\,|\det D^2F^{(s)}(x)|\ \big|\ U_{F^{(s)}}(x)=(\ell,0),\ F\big],\qquad x\in\mathbb R^m .$$
This is a stationary process, $|m_{\infty,s}|\le2\bar m_s$, and it depends only on $F$, $s$, $\ell$, $\star$.

**Lemma 5.3.** *For every $s<1$ there is a bounded function $\eta_s$ with $\eta_s(d)\to0$ as $d\to\infty$ such that $\mathbb E|m_{R,s}(x)-m_{\infty,s}(x)|^2\le\eta_s(\operatorname{dist}(x,\partial\Lambda_R))$ for almost all interior $x$ of $\Lambda_R$ and all $R$.*

*Proof.* Let $d=\operatorname{dist}(x,\partial\Lambda_R)$, and let $F_1,F_2$ be two copies of $F^{(s)}$ that are independent given $F$. By Lemma 5.2 $|m_{R,s}(x)-m_{\infty,s}(x)|\le3\,q_x\,\mathbb E[\mathbf 1\{\varrho\ge d\}|\det|\,|\,\dots]$. As in (5.3) the mean of the square is at most
$$9\,\varphi_{s^2}(x,x)\,\mathbb E\big[\mathbf 1\{\varrho(F_1(x+\cdot)-\ell)\ge d\}|\det D^2F_1(x)||\det D^2F_2(x)|\,\big|\,U_{F_1}(x)=U_{F_2}(x)=(\ell,0)\big],$$
and by symmetry and $2ab\le a^2+b^2$ (with the indicator of both events) at most $C_s\mathbb E[\mathbf 1\{\varrho(F_1(x+\cdot)-\ell)\ge d\}|\det D^2F_1(x)|^2\,|\dots]$. Now $F_2=s^2F_1+(1-s^4)^{1/2}F_3$ with a field $F_3$ that is independent of $F_1$. So, given $U_{F_1}(x)=(\ell,0)$, the condition $U_{F_2}(x)=(\ell,0)$ concerns only $F_3$. Hence $F_1(x+\cdot)-\ell$ has under both conditions the law of $G^\ell$, and the bound is $\eta_s(d)=C_s\,\mathbb E[\mathbf 1\{\varrho(G^\ell)\ge d\}|\det D^2G^\ell(0)|^2]$. It tends to $0$, because $\varrho(G^\ell)<\infty$ almost surely. $\square$

### 5.5 The chaos components

Let $m_{\infty,s}(0)=\sum_{k\ge0}I_k(g_k)$, $g_k=g_k^{(s)}$, and
$$c:=g_0=\mathbb E\,m_{\infty,s}(0)=p_{U_F(0)}(\ell,0)\ \mathbb E\big[\sigma^\infty(G^\ell)\,|\det D^2G^\ell(0)|\big].\tag{5.7}$$
The last equality holds because $F^{(s)}$ has the law of $F$; so $c$ does not depend on $s$. Let
$$Y_{1}=s\,c\int_{\Lambda_R}F\,dx,\qquad Y_{q}=\frac sq\,I_q\big(\hat1_R(\xi_1+\dots+\xi_q)\operatorname{Sym}(g_{q-1}\otimes1)\big)\quad(q\ge2).$$

**Lemma 5.4.** $\sum_{q\ge1}\mathbb E|W_q(P_sN_R)-Y_q|^2=o(R^m)$ as $R\to\infty$, for every fixed $s<1$.

*Proof.* Let $u=DP_sN_R-s\int_{\Lambda_R}K(x-\cdot)m_{\infty,s}(x)\,dx$. By Lemma 5.1, (5.4), (5.2) and Lemma 5.3, $\mathbb E\|u\|^2\le C\int_{\Lambda_R}\eta_s(\operatorname{dist}(x,\partial\Lambda_R))dx+C_sR^{m-1}=o(R^m)$; the last term comes from the faces of dimension $<m$. For $q\ge1$ we have $W_qP_sN_R=\frac1q\delta(W_{q-1}DP_sN_R)$. The process $W_{q-1}m_{\infty,s}(x)$ has the kernel $e_x^{\otimes(q-1)}g_{q-1}$, and $\delta(K(x-\cdot)I_{q-1}(f))=I_q(\operatorname{Sym}(f\otimes e_x))$. Integration over $x\in\Lambda_R$ gives $\frac1q\delta(W_{q-1}(DP_sN_R-u))=Y_q$. So $W_qP_sN_R-Y_q=\frac1q\delta(W_{q-1}u)$, with second moment at most $\frac1q\mathbb E\|W_{q-1}u\|^2$. Sum over $q$. $\square$

### 5.6 Variances of the components of order $\ge2$

For $q\ge2$ and symmetric $g\in L_h^2(\mu^{\otimes(q-1)})$ let $A_R(g)=q!\int k_R(\xi_1+\dots+\xi_q)|\operatorname{Sym}(g\otimes1)|^2d\mu^{\otimes q}$. So $R^{-m}\mathbb E Y_q^2=\frac{s^2}{q^2}A_R(g_{q-1})$.

**Lemma 5.5.** *(i) $A_R(g)\le q!\,(2\pi)^m\|\rho\|_\infty\|g\|^2$. (ii) $\lim_{R\to\infty}A_R(g)$ exists.*

*Proof.* (i) The symmetrization does not increase the norm with the symmetric weight $k_R(\sum\xi_i)$. Then integrate first over $\xi_q$: $\int k_R(\eta+\xi_q)\rho(\xi_q)d\xi_q\le(2\pi)^m\|\rho\|_\infty$. (ii) By (i) it is enough to consider a dense set, so let $g$ be continuous with compact support. Expand $\operatorname{Sym}(g\otimes1)=\frac1q\sum_jg(\xi^{(j)})$, $\xi^{(j)}=(\xi_i)_{i\ne j}$. The terms with equal indices are $\int|g(\eta)|^2(k_R*\rho)(-\sum\eta_i)\,d\mu^{\otimes(q-1)}(\eta)$. The image of $|g|^2d\mu^{\otimes(q-1)}$ under $\eta\mapsto\sum\eta_i$ has a bounded density with compact support, because $\rho$ is bounded and $q-1\ge1$; and $k_R*\rho\to(2\pi)^m\rho$ in $L^2$. So these terms converge. The terms with different indices $j\ne l$ are $\int k_R(\lambda)\Theta(\lambda)d\lambda$ with
$$\Theta(\lambda)=\int g(\eta)\,\overline{g(\eta')}\,\rho\big(\lambda-\textstyle\sum\eta_i\big)\,d\mu^{\otimes(q-1)}(\eta),$$
where $\eta'$ arises from $\eta$ if one variable is replaced by $\lambda-\sum\eta_i$. $\Theta$ is bounded and continuous, because $g$ is continuous and translations are continuous in $L^1$. So these terms tend to $(2\pi)^m\Theta(0)$. $\square$

By (i) $R^{-m}\mathbb EY_q^2\le\frac{s^2}q(2\pi)^m\|\rho\|_\infty\mathbb E|W_{q-1}m_{\infty,s}(0)|^2$, which is summable over $q$. So with (ii) and Lemma 5.4
$$\lim_{R\to\infty}R^{-m}\sum_{q\ge2}\mathbb E|W_qP_sN_R|^2=:\tau_s^2\quad\text{exists for every }s<1.\tag{5.8}$$

### 5.7 Proof of (a)

By Lemma 5.4 with $s=\frac12$ and $W_1P_sN_R=sW_1N_R$ we have $W_1N_R=c\int_{\Lambda_R}F\,dx+o(R^{m/2})$ in $L^2$. As $V_R\le CR^m$, $\mathbb E|W_1N_R|^2=c^2V_R+o(R^m)$. By (5.1) and (5.6)
$$0\le\sum_{q\ge2}\mathbb E|W_qN_R|^2-\sum_{q\ge2}\mathbb E|W_qP_sN_R|^2\le\varepsilon(s)R^m+CR^{m-1}.$$
With (5.8) the upper and the lower limit of $R^{-m}\sum_{q\ge2}\mathbb E|W_qN_R|^2$ differ by at most $\varepsilon(s)$ for every $s<1$. So the limit exists; it is $\sigma_o^2=\lim_{s\uparrow1}\tau_s^2$. This proves the formula for $\operatorname{Var}N_R$. By construction $c$ and $\sigma_o^2$ depend only on the law of $F$, on $\ell$ and on $\star$. The lower bound is Fact 4: by (O) $\mu$ is not singular, and the count in the open cube $(-\frac R2,\frac R2)^m$ is $N_R$. $\square$

### 5.8 Proof of (b)

It is enough to show that every sequence $R_n\to\infty$ has a subsequence along which the assertion holds. As $R^{-m}V_R$ is bounded, we may assume $R_n^{-m}V_{R_n}\to v$. By (a) $R_n^{-m}\operatorname{Var}N_{R_n}\to c^2v+\sigma_o^2$, which is positive. We show that $T_n=R_n^{-m/2}(N_{R_n}-\mathbb EN_{R_n})$ converges in law to $\mathcal N(0,c^2v+\sigma_o^2)$.

Fix $s<1$, $J\ge2$, $\kappa>0$. For $2\le q\le J$ choose symmetric continuous $\tilde g_{q-1}$ with compact support in $L_h^2(\mu^{\otimes(q-1)})$ such that $q!\|g_{q-1}-\tilde g_{q-1}\|^2\le\kappa/J$, and a large $M$. Let
$$Z_n=R_n^{-m/2}Y_1+\sum_{q=2}^JI_q(f_{q,n}),\qquad f_{q,n}=\frac sqR_n^{-m/2}\,\hat1_{R_n}(\xi_1+\dots+\xi_q)\operatorname{Sym}\big(\tilde g_{q-1}\otimes\mathbf 1_{B(0,M)}\big).$$
If $\tilde g_{q-1}=0$ outside $\{|\xi_i|\le M/(2q)\}$, then the replacement of $1$ by $\mathbf 1_{B(0,M)}$ changes the kernel only where $|\sum\xi_i|\ge M/2$; so its effect tends to $0$ as $n\to\infty$. With (5.1), (5.6), Lemma 5.4, Lemma 5.5 (i) and the bound for the tail of the sum over $q$
$$\limsup_{n\to\infty}\mathbb E|T_n-Z_n|^2\le C\,\varepsilon(s)+C_s\big(\kappa+\tfrac1J\big).\tag{5.9}$$

*The law of $Z_n$.* For $1\le r\le q-1$ the contraction $f_{q,n}\otimes_rf_{q,n}$ is, up to a constant, bounded by $\varkappa_n(\alpha+\alpha')$ on a bounded set of variables, where $\alpha$, $\alpha'$ are the sums of the remaining $q-r\ge1$ variables of the two factors and
$$\varkappa_n(b)=R_n^{-m}\int_{\mathbb R^m}|\hat1_{R_n}(w)||\hat1_{R_n}(b-w)|\,dw .$$
Here we used that the sum of the $r\ge1$ contracted variables has a bounded density. We have $\varkappa_n\le(2\pi)^m$ by the Cauchy–Schwarz inequality, and $\varkappa_n(b)\to0$ for $b\ne0$: one of $|w|$, $|b-w|$ is at least $|b|/2$, and $\int_{|w|\ge|b|/2}k_{R_n}\to0$. As $\alpha$ and $\alpha'$ have bounded densities, $\|f_{q,n}\otimes_rf_{q,n}\|\to0$ by dominated convergence. By Lemma 5.5 (ii) (with the cut-off, which has no effect in the limit) $\mathbb EI_q(f_{q,n})^2$ converges. So by the theorems of Nualart–Peccati and Peccati–Tudor the vector $(R_n^{-m/2}Y_1,I_2(f_{2,n}),\dots,I_J(f_{J,n}))$ converges in law to independent centred normal variables with the limiting variances (the first component is Gaussian with variance $s^2c^2R_n^{-m}V_{R_n}\to s^2c^2v$). Hence $Z_n$ converges in law to a centred normal variable.

Let $s\uparrow1$ and, for each $s$, $\kappa\to0$, $J\to\infty$. By (5.9) $T_n$ converges in law to a centred normal variable whose variance is the limit of the variances of $T_n$. $\square$

### 5.9 Proof of (c)

If $\star=\mathrm{LS}$ and $\ell=0$, then $\sigma^\infty(-g)=-\sigma^\infty(g)$, because $\{-g\pm\delta\beta_r=0\}=\{g\mp\delta\beta_r=0\}$; and $-G^0$ has the law of $G^0$. So $c=0$ by (5.7). If $c=0$, (a) gives $R^{-m}\operatorname{Var}N_R\to\sigma_o^2$, and $\sigma_o^2>0$ by the lower bound in (a). If $\rho$ has the limit $\rho(0)$ at $0$, then $R^{-m}V_R=\int k_R\rho\to(2\pi)^m\rho(0)$, because $\rho$ is bounded and $k_R$ concentrates at $0$. $\square$

### 5.10 Proof of (d)

Let $\star=\mathrm{LS}$, $\ell=0$; so $c=0$.

*The marks.* Let $g\in\mathcal R$. For $\varrho>\varrho(g)$ the number $a_\varrho^\pm(g)$ is the number of the components of $\{g^\pm=0\}$ that meet $\bar B(0,r)$ and lie in the open ball $B_\varrho$, because a component of $\{g^\pm=0\}\cap\bar B_\varrho$ that does not meet $\partial B_\varrho$ is a component of $\{g^\pm=0\}$. So $a_\varrho^\pm(g)=n^\pm(g)$, and $\mathsf j_\varrho(g)=\sigma^\infty(g)$ for all $\varrho>\varrho(g)$ for which $\mathsf j_\varrho(g)$ is defined. By Fact 1 (or Section 6) it is defined for large $\varrho_k$; so $\mathsf j_\infty=\sigma^\infty$ almost surely for $G^0$. The law of $F$ under $U_F(0)=0$, $U_{F^t}(u)=0$ is absolutely continuous with respect to the law of $G^0$ (for $u=0$ they are equal; for $u\ne0$ the additional condition has a bounded density given $F$); so the same holds in the definition of $\varpi_t$. As in (5.3)
$$\varpi_t(u)=\mathbb E[m_{\infty,s}(0)\,m_{\infty,s}(u)],\qquad t=s^2,\ 0<s<1.\tag{5.10}$$

*Spectral measure.* Let $S_s$ be the spectral measure of the stationary process $m_{\infty,s}$; its total mass is $\mathbb Em_{\infty,s}(0)^2\le C_s$. The part of order $k\ge1$ of $m_{\infty,s}$ contributes to $S_s$ the image of $k!|g_k|^2\rho^{\otimes k}d\xi$ under $\xi\mapsto\sum\xi_i$, which is absolutely continuous, and the part of order $0$ is $c=0$. So $S_s$ has a density in $L^1$, which we also denote by $S_s$.

*The inner limit.* Let $\rho_b$ be the inverse Fourier transform of $K\chi(\cdot/b)$, $\rho_b=\rho*(b^m\check\chi(b\,\cdot))$ with a Schwartz function $\check\chi$ of integral $1$. So $\|\rho_b\|_\infty\le C\|\rho\|_\infty$ and $\rho_b\to\rho$ almost everywhere as $b\to\infty$. By (5.10) and Fubini's theorem
$$\int_{\mathbb R^m}K(u)\chi(u/b)\varpi_t(u)\,du=(2\pi)^m\int\rho_b(\lambda)S_s(\lambda)\,d\lambda\ \longrightarrow\ (2\pi)^m\int\rho(\lambda)S_s(\lambda)\,d\lambda\qquad(b\to\infty),$$
boundedly for $t\le s_1^2<1$. So the limit $b\to\infty$ of the integral over $t\in(0,s_1^2)$ exists; it is $(2\pi)^m\int_0^{s_1^2}\int\rho S_{\sqrt t}\,d\lambda\,dt$.

*The variance.* By (5.3), (5.4) and Lemma 5.3, as in the proof of Lemma 5.4,
$$R^{-m}\Psi(s^2)=R^{-m}\,\mathbb E\Big\|\int_{\Lambda_R}K(x-\cdot)m_{\infty,s}(x)dx\Big\|^2+o(1)=\int(k_R*\rho)(\lambda)S_s(\lambda)\,d\lambda+o(1)\longrightarrow(2\pi)^m\int\rho(\lambda)S_s(\lambda)\,d\lambda,$$
because $k_R*\rho$ is bounded and tends to $(2\pi)^m\rho$ in measure on bounded sets. For $s\le s_1<1$ the left side is bounded by (5.5) and (5.2). So by (5.1) $\lim_RR^{-m}\operatorname{Var}P_{s_1}N_R$ is the same number as the limit $b\to\infty$ above. By (5.1) and (5.6) it differs from $\lim_RR^{-m}\operatorname{Var}N_R$ by at most $\varepsilon(s_1)$. Let $s_1\uparrow1$. $\square$

## 6. Claim 2

Let only (O) hold. Write $H=F-\ell$ and $E_f=\{f\ge0\}$ for $f\in C^3(\mathbb R^m)$. $G^\ell$ is $H$ under the condition $U_H(0)=0$, and $G^\ell\in\mathcal R$ almost surely.

### 6.0 Reduction

Let $g\in\mathcal R$ and $g^-=g-\delta\beta_r$ as in Section 5.4. By the Morse lemma $\{g^-=0\}\cap\bar B(0,r)$ is connected or empty unless $D^2g(0)$ has exactly one positive eigenvalue (index $m-1$). In this case $E_{g^-}\cap\bar B(0,r)$ has exactly two components $P_1$, $P_2$, and $\{g^-=0\}\cap\bar B(0,r)$ consists of two sheets $\Sigma_i\subset P_i$. Let $\mathcal E$ be the set of the $g\in\mathcal R$ of index $m-1$ for which $P_1$ and $P_2$ lie in two different unbounded components of $E_{g^-}$.

**(6.1)** *If $g\in\mathcal R\setminus\mathcal E$, then $b_\varrho^-(g)\le1$ for all large $\varrho$ for which $g$ is $\varrho$-regular.* Proof: Let the index be $m-1$, and let $\gamma_i\supset\Sigma_i$ be the component of $\{g^-=0\}$. If $\gamma_1=\gamma_2$, a path in $\gamma_1$ joins the two sheets inside a ball, so $b_\varrho^-\le1$ for large $\varrho$. If $\gamma_1\ne\gamma_2$ and $\gamma_1$ is bounded, it does not meet $\partial B_\varrho$ for large $\varrho$, and again $b_\varrho^-\le1$. Suppose that $\gamma_1\ne\gamma_2$ are both unbounded. $\gamma_1$ is a connected, properly embedded hypersurface; so $\mathbb R^m\setminus\gamma_1$ has two components, and $g^->0$ near $\gamma_1$ on one of them, $g^-<0$ near $\gamma_1$ on the other one, $\Omega_-$. The set $\{g^-<0\}\cap B(0,r)$ is connected and has both sheets in its closure. So it lies in $\Omega_-$, and $\Sigma_2$, $\gamma_2$ and $P_2$ lie in $\Omega_-$. A path in $E_{g^-}$ that starts in $\Omega_-$ cannot reach $\gamma_1$, because $g^-<0$ on $\Omega_-$ near $\gamma_1$. So the components of $E_{g^-}$ that contain $P_1\cup\gamma_1$ and $P_2\cup\gamma_2$ are different. They are unbounded, and $g\in\mathcal E$.

We have $b_\varrho^+(g)=b_\varrho^-(-g)$, and $-G^\ell$ has the law of $G^{-\ell}$, because $-F$ has the law of $F$. So Claim 2 follows from

> **(6.2)** $\mathbb P(G^\ell\in\mathcal E)=0$ for every $\ell\in\mathbb R$.

*Idea.* If (6.2) fails, then with positive density there are saddles of $H$ with a small positive value at which a slight lowering cuts an unbounded component of $E_H$ into two unbounded parts. A Burton–Keane count shows that these saddles are arranged along bi-infinite chains. Cutting one of them (a Cameron–Martin shift by a small Schwartz function) gives a half-infinite chain, which has a first link; this contradicts the mass transport principle.

### 6.1 Tools

*(T1) A local shift.* Choose an even $\hat\psi\in C_c^\infty(O)$, $\hat\psi\ge0$, $\int\hat\psi=1$, and $\psi(x)=\int e^{ix\cdot\xi}\hat\psi(\xi)d\xi$. $\psi$ is a real, even Schwartz function, $\psi(0)=1$, $\nabla\psi(0)=0$, $|\psi|\le1$. By (O) $\mathbf 1_Od\xi=w\,d\mu$ with $0\le w\le1/\varepsilon_0$; so $\psi\in\mathcal H$. Fix $r_1>0$ with $\psi\ge\frac34$ on $B(0,2r_1)$.

*(T2) At infinity.* Let $k=2m+1$. *Almost surely there is $c_H>0$ with $|H(x)|+|\nabla H(x)|\ge c_H|x|^{-k}$ for all large $|x|$, and the same for $G^\ell$.* Proof: Let $z\in\mathbb Z^m$, $\eta=|z|^{-k}$. If the left side is at most $\eta$ at a point of $z+Q$ and $|\nabla H|+|D^2H|\le|z|$ near this cube, then $|H|+|\nabla H|\le C\eta$ at a point of a net with $C(|z|/\eta)^m$ points. The density of $U_H$ (for $G^\ell$ use (2.1)) is bounded, so the probability is at most $C(|z|/\eta)^m\eta^{m+1}=C|z|^{m-k}$, which is summable over $z$. The other event has a summable probability by Gaussian tails.

*(T3) Stability.* *Let $f_a=f_0+w_a$, $0\le a\le1$, where $f_0\in C^2$ and $w_a$ is $C^1$ in $a$ with values in $C^2$. Suppose that no $f_a$ has a singular zero, and that for large $|x|$ and all $a$ we have $|f_a|+|\nabla f_a|\ge c|x|^{-k}$ and $|\dot w_a|\le C|x|^{-2k-1}$. Then there is a homeomorphism $\Theta$ of $\mathbb R^m$ with $\sup|\Theta(x)-x|<\infty$ and $\Theta(E_{f_0})=E_{f_1}$. If $A$ is a component of $E_{f_0}$, then $\Theta(A)\setminus A\subset\{|f_1|\le\int_0^1|\dot w_a|da\}$.* Proof: Let $\Theta_a$ be the flow of $-\chi(f_a/\omega)\,\dot w_a\nabla f_a/|\nabla f_a|^2$ with a cut-off $\chi\in C_c^\infty(-1,1)$, $\chi=1$ near $0$, and a smooth $\omega>0$, $\omega=c'|x|^{-k}$ for large $|x|$, so small that $|\nabla f_a|\ge c''(1+|x|)^{-k}$ where $|f_a|\le\omega$. The field is $C^1$ and bounded, and along its trajectories $f_a$ stays $0$ if it is $0$ at $a=0$. So $\Theta_a$ maps $\{f_0=0\}$ onto $\{f_a=0\}$ and preserves the sign. Let $\zeta\in\Theta_1(A)\setminus A$. If $f_a(\zeta)\ge0$ for all $a$, then $a\mapsto\Theta_a^{-1}(\zeta)$ is a path in $E_{f_0}$ from $\zeta$ to a point of $A$, a contradiction. So $f_a(\zeta)<0\le f_1(\zeta)$ for some $a$.

*(T4) Good saddles.* Fix $\theta\in(0,1)$. For $f\in C^3$ let $\mathcal S_\theta(f)$ be the set of the critical points $x$ of index $m-1$ such that all eigenvalues of $D^2f(x)$ have a modulus $>\theta$, $|D^2f(x)|<1/\theta$, and $|D^3f|<1/\theta$ on $\bar B(x,1)$. Let $\mathcal S_\theta'(f)\supset\mathcal S_\theta(f)$ be defined in the same way with $\theta/2$ and $\bar B(x,\frac12)$. There are $r\le r_1/4$ and $\delta_0>0$, which depend only on $\theta$, $m$, $\beta$ and $\psi$, such that for $0<\delta\le\delta_0$ and $x\in\mathcal S'_\theta(f)$ the following elementary facts hold (Taylor's formula and the Morse lemma): 

- $x$ is the only critical point of $f$ in $\bar B(x,2r)$, and $|\nabla f(y)|\ge\frac\theta4|y-x|$ there;
- let $w=-\delta\,[c_1\beta(\frac{\cdot-x}r)+c_2\beta(\frac{\cdot-x'}r)+c_3\psi]$ with $c_1,c_2,c_3\in[0,4]$ and $|x'-x|\le\frac r8$; then $f+w$ has exactly one critical point in $B(x,2r)$, it lies in $B(x,\frac r4)$, and the critical value is $f(x)+w(x)+O(\delta^2)$. (On $B(x,\frac{3r}8)$ $w$ is a constant minus $c_3\delta\psi$; on the rest of $B(x,2r)$ $|\nabla f|\ge\frac{3\theta r}{32}$ is larger than $|\nabla w|\le C\delta/r$.)
- For $0<f(x)<2\delta$ let
$$f^x=f-3\delta\,\beta\big(\tfrac{\cdot-x}r\big),\qquad\text{"$f$ closed at $x$"}.$$
Then $E_f\cap\bar B(x,r)$ is connected, $E_{f^x}\cap\bar B(x,r)$ has exactly two components $P_1(x)$, $P_2(x)$, both meet $\partial B(x,r)$, and $E_f\cap\partial B(x,r)=E_{f^x}\cap\partial B(x,r)$.

For $\delta\le\delta_0$ let $\mathcal O(f)=\{x\in\mathcal S_\theta(f):0<f(x)<\delta\}$ and $\mathcal O'(f)=\{x\in\mathcal S'_\theta(f):0<f(x)<2\delta\}$. The balls $B(x,r)$, $x\in\mathcal O'(f)$, are disjoint; so $f$ can be closed at several points. If $x\in\mathcal O'(f)$ lies in the component $A$ of $E_f$, then closing $f$ at $x$ replaces $A$ by at most two components, those that contain $P_1(x)$ and $P_2(x)$; indeed a path in $A$ from any point of $A\setminus B(x,r)$ to $x$ first reaches $\partial B(x,r)$ in $P_1(x)\cup P_2(x)$. We say that $x\in\mathcal O'(f)$ is

- a **bridge** if these are two different unbounded components,
- a **cut point** if they are different and exactly one of them is bounded; this one is denoted by $D(x)$.

Let $\mathcal B(f)$ be the set of the bridges in $\mathcal O(f)$ and $\mathcal C(f)$ the set of the cut points in $\mathcal O'(f)$.

### 6.2 If (6.2) fails, there are bridges

Let $\mathbb P(G^\ell\in\mathcal E)>0$. Choose $\theta$ so small that $\lambda:=p_{U_H(0)}(0)\,\mathbb E[\mathbf 1\{G^\ell\in\mathcal E,\,0\in\mathcal S_\theta(G^\ell)\}|\det D^2G^\ell(0)|]>0$.

**Lemma 6.1.** *There is $\delta_1>0$ with $\mathbb E\#(\mathcal B(H)\cap Q)\ge\frac12\lambda\delta$ for $\delta\le\delta_1$.*

*Proof.* By the Kac–Rice formula the left side is $\int_0^\delta p_{U_H(0)}(b,0)\,\mathbb E[\mathbf 1\{0\in\mathcal B(H)\}|\det D^2H(0)|\,|\,U_H(0)=(b,0)]\,db$. Under this condition $H$ has the law of $G^\ell+bK/K(0)=(G^\ell+b\varphi)+b\psi$, $\varphi=K/K(0)-\psi$. $\varphi$ belongs to $\mathcal H$ and vanishes at $0$ together with its gradient; so it is in the Cameron–Martin space of $G^\ell$, and the law of $G^\ell+b\varphi$ tends to the law of $G^\ell$ in total variation as $b\to0$. As $|\det D^2H(0)|$ is uniformly integrable under these conditions, it is enough (Fatou's lemma) to show: if $G^\ell\in\mathcal E$ and $0\in\mathcal S_\theta(G^\ell)$, then $0\in\mathcal B(G^\ell+b\psi)$ for all small $b>0$ (how small may depend on the realization). $0$ is a critical point of $G^\ell+b\psi$ with the value $b\in(0,\delta)$, and it is in $\mathcal S_\theta$ for small $b$, because this condition is open. $G^\ell$ has no singular zero outside $B(0,r)$; so by (T2) and compactness the same holds for $G^\ell+ab\psi$, $0\le a\le1$, if $b$ is small, with the bound at infinity needed in (T3). In $B(0,r)$ the functions $G^\ell+ab\psi-3\delta\beta_r$ have only one critical point, with a value close to $-3\delta$. So (T3) applies to them, and $E$ closed at $0$ has the same structure for $G^\ell$ and for $G^\ell+b\psi$. For $G^\ell$ the parts $P_1(0),P_2(0)$ are in two different unbounded components, since $G^\ell\in\mathcal E$ (lowering by $\delta'\beta_r$ gives the same structure for all $\delta'\in(0,3\delta]$). $\square$

### 6.3 Bridges form bi-infinite chains

**Lemma 6.2.** *Almost surely the following holds for every component $C$ of $E_H$ with $\mathcal B(C):=\mathcal B(H)\cap C\ne\varnothing$. There is an enumeration $\mathcal B(C)=\{e_i:i\in\mathbb Z\}$ such that, if $H$ is closed at all points of $\mathcal B(C)$, $C$ is replaced by bounded components $v_i$, $i\in\mathbb Z$, where $v_{i-1}$ and $v_i$ contain the two parts $P_1(e_i)$, $P_2(e_i)$. If $H$ is closed at $e_0$ and $e_i$ only, $i\ge1$, then one of the resulting components is bounded and consists of $v_0,\dots,v_{i-1}$ and the necks at $e_1,\dots,e_{i-1}$.*

*Proof.* *Finite trees.* Let $n\in\mathbb N$, $\Lambda=[-n,n]^m$, and close $H$ at all points of $\mathcal B(C)\cap\Lambda$. If two bridges are closed one after the other, the second one still has its two parts in different components. So $C$ splits into $|\mathcal B(C)\cap\Lambda|+1$ components, which are the vertices of a finite tree $T_C$ with the bridges in $\Lambda$ as edges. A leaf of $T_C$ is one side of a single bridge, so it is unbounded. Every unbounded vertex of $T_C$ (if $T_C$ has an edge) comes within distance $1$ of $\Lambda$, and so it meets $\partial\Lambda'$, $\Lambda'=[-n-1,n+1]^m$, where $H$ was not changed. Different vertices contain different components of $E_H\cap\partial\Lambda'$. The number $Y_n$ of these components is at most the number of the critical points of $H$ along the faces of $\partial\Lambda'$ (vertices included), so $\mathbb EY_n\le Cn^{m-1}$. Hence all trees $T_C$ together have at most $Y_n$ leaves and at most $Y_n$ unbounded vertices. In a finite tree with an edge the sum of the degrees $\ne2$ is at most $4$ times the number of leaves. Call a vertex *special* if it is unbounded or its degree is not $2$. The sum of the degrees of all special vertices is at most $6Y_n$. So for $j\in\mathbb N$ all but $6jY_n$ of the bridges $x\in\Lambda$ have the property that on each side of $x$ the first $j$ vertices are not special.

*Infinite volume.* Say that a bridge $x\in\mathcal B(C)$ has the property $\mathcal A_j$ if on each side of $x$ there are at least $j$ bridges $y$ of $C$ such that the part of $C$ between $x$ and $y$ is bounded, that is: if $H$ is closed at $x$ and $y$, the component that contains one part of $x$ and one part of $y$ is bounded. A bridge in $\Lambda$ with the property at the end of the last paragraph has the property $\mathcal A_j$. So $\mathbb E\#\{x\in\mathcal B(H)\cap\Lambda:\text{not }\mathcal A_j\}\le6j\,\mathbb EY_n\le Cjn^{m-1}$; by stationarity the left side is $(2n)^m$ times the density of these bridges. So almost surely all bridges have the property $\mathcal A_j$ for all $j$.

*Order.* Let $x\in\mathcal B(C)$, let $R_x$ be one of the two components into which $C$ splits if $H$ is closed at $x$, and for $y\in\mathcal B(C)\cap R_x$ let $D_y$ be the part of $R_x$ between $x$ and $y$. Let $\mathcal Z$ be the set of those $y$ with bounded $D_y$; it is infinite. If $y,z\in\mathcal Z$ and $z\notin D_y$, then $D_y\subset D_z$, because $D_y$ is connected, contains the part next to $x$ and does not reach $z$. If $z\in D_y$, then the far side of $z$ in $R_x$, which is unbounded, must contain $y$; so $y\notin D_z$ and $D_z\subset D_y$. So $\mathcal Z$ is ordered by the inclusion of the bounded sets $D_y$, each of which contains finitely many bridges. We get $\mathcal Z=\{z_1,z_2,\dots\}$ with $D_{z_1}\subset D_{z_2}\subset\cdots$ and $z_i\to\infty$. A path in $R_x$ from the part next to $x$ to a point outside $\bigcup D_{z_i}$ would pass near all $z_i$; so $R_x=\bigcup_iD_{z_i}$. If $y\in\mathcal B(C)\cap R_x$, then $y\in D_{z_i}$ for some $i$, the far side of $y$ contains $z_i$ because it is unbounded, and so $D_y\subset D_{z_i}$ is bounded. Hence $\mathcal Z=\mathcal B(C)\cap R_x$. Put $e_0=x$, $e_i=z_i$ on one side and $e_{-i}$ on the other side. $\square$

### 6.4 Mass transport

If $X$ is a point process and $T(\zeta,x)\ge0$ a measurable function of $\zeta\in\mathbb R^m$, $x\in X$ and $H$, both defined from $H$ in a translation-invariant way, then
$$\mathbb E\sum_{x\in X\cap Q}\int_{\mathbb R^m}T(\zeta,x)\,d\zeta=\mathbb E\int_Q\sum_{x\in X}T(\zeta,x)\,d\zeta,\tag{6.3}$$
as one sees by dividing $\mathbb R^m$ into the cubes $z+Q$ and using stationarity.

**(6.4)** *Cut points.* Let $X=\mathcal C(H)$ and $T(\zeta,x)=\mathbf 1\{\zeta\in D(x)\}/|D(x)|$. The left side of (6.3) is $\mathbb E\#(\mathcal C(H)\cap Q)<\infty$. So almost surely $\sum_{x\in\mathcal C(H):\,\zeta\in D(x)}|D(x)|^{-1}<\infty$ for almost every $\zeta\in\mathbb R^m$.

**(6.5)** *Growth along the chains.* For $e=e_i\in\mathcal B(H)$ and $I\in\mathbb N$ let $S_I(e)=\sum_{i-I\le j\le i+I-1}|v_j|$. Let $X=\mathcal B(H)$ and $T(\zeta,e)=1$ if $\zeta$ lies in one of the $2I$ sets $v_j$ of this sum. A point $\zeta\in v_j$ contributes to $2I$ bridges. So $\mathbb E\sum_{e\in\mathcal B(H)\cap Q}S_I(e)\le2I$. For $\Lambda_0>0$ let $\mathcal U$ be the property of $e$ that $S_{2^k}(e)\le\Lambda_02^k$ for infinitely many $k$. By Fatou's lemma and Markov's inequality $\mathbb E\#\{e\in\mathcal B(H)\cap Q:\text{not }\mathcal U\}\le2/\Lambda_0$.

### 6.5 The contradiction

Suppose that (6.2) fails, and let $\theta$, $\lambda$, $r$ be as above. We now fix $\delta$. For $e\in\mathcal O(H)\cap B(0,r_1)$ let $\mathcal K(e)$ be the event that for some $a\in[0,1]$ the function $H-4a\delta\psi$ has a singular zero $x$ with $|x-e|\ge r$. By the Kac–Rice formula for the triples $(e,x,a)$, (2.1) and $|x-e|\ge r$
$$\mathbb E\#\{e\in\mathcal O(H)\cap B(0,r_1):\mathcal K(e)\}\le C_\theta\,|B(0,r_1)|\cdot\delta\cdot4\delta\int|\psi|\,dx .$$
(The factor $\delta$ comes from the condition $H(e)\in(0,\delta)$, and $4\delta|\psi(x)|$ is the derivative in $a$ at the point $x$.) Choose $\delta\le\min(\delta_0,\delta_1)$ so small that this is at most $\frac18\lambda\delta|B(0,r_1)|$, and $\Lambda_0=16/(\lambda\delta)$. With Lemma 6.1 and (6.5) the mean number of the $e\in\mathcal B(H)\cap B(0,r_1)$ with $\mathcal U$ and without $\mathcal K(e)$ is at least $(\frac12-\frac18-\frac18)\lambda\delta|B(0,r_1)|>0$. So with positive probability there is such an $e$. We fix such a realization, for which also the almost sure statements above hold, put $e_0=e$, and consider
$$H'=H-4\delta\psi .$$

*(i) $E_{H'}$ is $E_H$ closed at $e_0$.* Let $f_a=H-(1-a)3\delta\beta(\frac{\cdot-e_0}r)-4a\delta\psi$. Outside $B(e_0,r)$ $f_a=H-4a\delta\psi$ has no singular zero, because $\mathcal K(e_0)$ does not occur. In $B(e_0,r)$ it has one critical point, with the value $H(e_0)-(1-a)3\delta-4a\delta\psi(e_0)+O(\delta^2)\le\delta-3\delta+O(\delta^2)<0$, since $4\psi\ge3$ there. So (T3) applies (with (T2) at infinity): there is a homeomorphism with bounded displacement that maps $E_{H^{e_0}}$ onto $E_{H'}$. By Lemma 6.2 the side of $e_0$ with $e_1,e_2,\dots$ is an unbounded component $C_1$ of $E_{H^{e_0}}$; let $C_1'$ be its image.

*(ii) The points $e_i$ become cut points.* Let $i\ge i_0$ with a large $i_0$. As $|e_i|\to\infty$ and $\psi$ is a Schwartz function, $H'$ has a critical point $e_i'$ close to $e_i$, and $e_i'\in\mathcal O'(H')$: the conditions on $D^2$ and $D^3$ hold because $e_i\in\mathcal S_\theta(H)$ and $\bar B(e_i',\frac12)\subset\bar B(e_i,1)$; $H'(e_i')<2\delta$; and $H'(e_i')>0$, because the critical value of $H-4a\delta\psi$ near $e_i$ is positive for $a=0$ and never $0$. Now let $f_a$ be the linear interpolation between $f_0=H$ closed at $e_0$ and $e_i$ and $f_1=H'$ closed at $e_i'$. As in (i), and because the critical value near $e_i$ is at most $\delta-3\delta+4\delta\sup_{B(e_i,2r)}|\psi|+O(\delta^2)<0$, no $f_a$ has a singular zero. So (T3) gives a homeomorphism $\Theta_i$ with bounded displacement from $E_{f_0}$ onto $E_{f_1}$. By Lemma 6.2 closing $e_i$ splits $C_1$ into an unbounded component and the bounded component $W_i$ that consists of $v_0,\dots,v_{i-1}$ and the necks at $e_1,\dots,e_{i-1}$. $\Theta_i$ moves points near $e_i$ only a little, because $\psi$ is small there and $e_i'$ is close to $e_i$; so the two parts of $H'$ at $e_i'$ lie in the images of these two components. So $e_i'\in\mathcal C(H')$ and $D(e_i')=\Theta_i(W_i)$.

*(iii) Volumes.* By (T3) $|D(e_i')|\le|W_i|+M$ with $M=|\{|H|\le8\delta|\psi|\}|+3|B(0,2r)|$, which does not depend on $i$; $M<\infty$ almost surely, because $\mathbb E|\{|H|\le8\delta|\psi|\}|\le C\delta\int|\psi|$. Moreover $|W_i|\le S_i(e_0)+i|B(0,r)|$. By $\mathcal U$ there are infinitely many $k$ with $|D(e_i')|\le(\Lambda_0+C)2^k+M$ for all $i_0\le i\le2^k$. For such $k$ the sum of $|D(e_i')|^{-1}$ over $2^{k-1}<i\le2^k$ is at least a constant $c>0$. So
$$\sum_{i\ge i_0}|D(e_i')|^{-1}=\infty .$$

*(iv) Conclusion.* Let $i>i_0$. In the interpolation of (ii) the critical point near $e_{i_0}$ moves from $e_{i_0}\in W_i$ to $e'_{i_0}$, and its value stays positive. As in the proof of (T3), it stays in the image of $W_i$; so $e'_{i_0}\in D(e_i')$. A small ball about $e'_{i_0}$ in $\{H'>0\}\cap B(e'_{i_0},r)$ does not meet the balls $B(e_i',r)$ and is contained in all $D(e_i')$, $i>i_0$. So for all $\zeta$ in this ball the sum in (6.4), formed for $H'$, is infinite. We have shown that this happens with positive probability. But $4\delta\psi\in\mathcal H$, so the law of $H'$ is absolutely continuous with respect to the law of $H$, and by (6.4) the event has probability $0$. This contradiction proves (6.2) and Claim 2. $\square$

## 7. Addition: $-c$ is the derivative of the mean density (not claimed in the file)

`MAIN_READY_A3.txt` mentions this as an expectation. It follows from Claim 2 at every level. For $\ell\in\mathbb R$ let $c(\ell)$ be the number (5.7); it is defined if (O) holds. Let $\nu_\star(\ell)=\lim_{R\to\infty}R^{-m}\mathbb EN_R$; the limit exists, because $N_R$ is at least the sum of the counts in disjoint subcubes, and $\mathbb EN_R\le CR^m$.

**Proposition 7.1.** *Let $F$ have $C^3$ paths and satisfy (O). Then $\nu_\star\in C^1(\mathbb R)$ and $\nu_\star'(\ell)=-c(\ell)$ for every $\ell$. So the limit in the last part of Claim 3(c) is $\sigma_o^2+(2\pi)^m\rho(0)\,\nu_\star'(\ell)^2$.*

*Proof.* *Step 1.* Let $a>0$. The count of $F+a$ at the level $\ell$ is the count of $F$ at the level $\ell-a$. The argument with the Kac–Rice formula in the proof of Lemma 5.1, for $G=F$ and $h=1$, gives
$$\mathbb E[N_R(F+a)-N_R(F)]=\int_0^a\!\!\int_{\Lambda_R}p_{U_x(F)}(\ell-b,0)\,\mathbb E\big[\sigma_x(F+b)|\det\nabla_x^2F(x)|\,\big|\,U_x(F)=(\ell-b,0)\big]dv(x)\,db .$$
For interior $x$ the field $F(x+\cdot)+b-\ell$ has under this condition the law of $G^{\ell-b}$. By Lemma 5.2 the integrand is bounded and tends to $c(\ell-b)$ as $\operatorname{dist}(x,\partial\Lambda_R)\to\infty$. Divide by $R^m$ and let $R\to\infty$: $\nu_\star(\ell-a)-\nu_\star(\ell)=\int_0^ac(\ell-b)\,db$. It remains to show that $c$ is continuous.

*Step 2.* *If $g\in\mathcal R\cap\mathsf{Good}_\varrho$, then $\sigma^\infty(g)$ is determined by $g|_{\bar B_\varrho}$.* For LS it is $\mathsf j_\varrho(g)$ (Section 5.10). For ES let $k$ be the index of $D^2g(0)$. If $k=m$, then $\sigma^\infty(g)=1$: a small component appears. If $k\le m-2$, then $E_{g^\pm}\cap\bar B(0,r)$ are connected and agree near $\partial B(0,r)$, so $\sigma^\infty(g)=0$. Let $k=m-1$, with $P_i$, $\Sigma_i$ as in Section 6.0. If $\Sigma_1$, $\Sigma_2$ lie in one component of $\{g^-=0\}\cap\bar B_\varrho$, then $P_1$, $P_2$ lie in one component of $E_{g^-}$ (follow this component on its positive side), and $\sigma^\infty(g)=0$. Otherwise one of the two components, say $\gamma_1\supset\Sigma_1$, does not meet $\partial B_\varrho$, because $b_\varrho^-(g)\le1$. So $\gamma_1$ is a compact component of $\{g^-=0\}$. As in the proof of (6.1), $P_1$ and $P_2$ lie in different components of $E_{g^-}$ on the two sides of $\gamma_1$, and the one on the bounded side of $\gamma_1$ is bounded. In $E_{g^+}$ they are joined, so the number of bounded components drops by one, and $\sigma^\infty(g)=-1$.

*Step 3.* Let $\varrho_k\to\infty$ and $c_k(\ell)=p_{U_F(0)}(\ell,0)\,\mathbb E[\sigma^\infty(G^\ell)\mathbf 1\{G^\ell\in\mathsf{Good}_{\varrho_k}\}|\det D^2G^\ell(0)|]$, $\omega_k(\ell)=\mathbb E[\mathbf 1\{G^\ell\notin\mathsf{Good}_{\varrho_k}\}|\det D^2G^\ell(0)|]$. We have $G^{\ell'}=G^\ell-(\ell'-\ell)(1-K/K(0))$. Almost surely $G^\ell$ is $\varrho_k$-regular, and then $\mathbf 1\{\cdot\in\mathsf{Good}_{\varrho_k}\}$ and, by Step 2, $\sigma^\infty$ on this set do not change if $\ell$ is changed a little. So $c_k$ and $\omega_k$ are continuous. The sequence $\omega_k(\ell)$ does not increase in $k$, and it tends to $0$ **for every** $\ell$ by Claim 2. By Dini's theorem it tends to $0$ uniformly on compact sets. As $|c-c_k|\le C\omega_k$, $c$ is continuous. $\square$

## 8. Remarks

1. *Dependence.* The proof of Claim 3 (a)–(c) uses neither Claim 2 nor Facts 1 and 2. The reason is Section 5.4: the count is about components contained in a cube, and in the limit only bounded components are counted. So the jump at a critical point has a limit without any information on the number of unbounded components. If a check finds a gap in Theorem 3 of [I], Claim 3 (a)–(c) is not affected, and Section 6 gives an independent proof of that theorem at every level.
2. *Fact 3.* After the proofs were written I compared it with the arXiv version 2 of the paper: Assumption 1, Lemmas 1 and 2, Theorem 2, Propositions 2 and 3, Remark 7 and formula (3) agree with Fact 3. Lemma 3 there is the stabilisation used in Section 5.4; with it the limit of the jumps needs no new topological argument at all.
3. *Positivity* rests on Fact 4 only.
4. In (c) it is enough that $R^{-m}V_R$ converges, for example if $0$ is a Lebesgue point of $\rho$ for the kernels $k_R$.
