Curated by Paata Ivanisvili

# The weighted form of N187 up to a double logarithm — constructor A3

Written 00:03–00:05 PT, 22 December 2026, including a second reading (no change of the claim). This file continues `constructor_A.md` ("part A") and `constructor_A2.md` ("part A2"); both are unchanged.

**Status: PARTIAL for the first form of the question on the sheet (inner product given by a weight); the claim below is PROVED, not yet audited.** Part A2 answers the question for a general inner product. Here the inner product is $\int v\bar u\,w\,dx$ with $C^{-1}\mathbf 1_I\le w\le C\mathbf 1_{3I}$, as in the main formulation of the sheet. We prove it for all frequency sets with a loss of $(\log\log N)^4$, with one explicit weight for all sets of $N$ points. *Not claimed:* a bound independent of $N$.

## 1. Claim

> **Conventions.** $I=[0,1]$, $3I=[-1,2]$, $I_2=[-\frac12,\frac32]$. $\Xi$ is a multiset of $N\ge1$ real numbers with multiplicities $m(\xi)$, $H(\Xi)=\operatorname{span}_{\mathbb C}\{x^\varrho e^{i\xi x}:\xi\in\Xi,\ 0\le\varrho<m(\xi)\}$. $\|\cdot\|_w$ and $\langle\cdot,\cdot\rangle_w$ are the norm and inner product of $L^2(w\,dx)$.
>
> **Theorem 9.** There is an absolute constant $C$ such that for every $N\ge1$ there is a weight $w_N$, depending only on $N$, with $e^{-2}\mathbf 1_I\le w_N\le\mathbf 1_{3I}$, and for every multiset $\Xi$ of $N$ real numbers the space $H(\Xi)$ has a basis $u_1,\dots,u_N$, orthonormal in $L^2(w_N)$, with
> $$\sup_{x\in I}|u_j(x)|\le C\,(1+\log(1+\log N))^4\qquad(1\le j\le N).$$
> One can take $w_N=e^{-\varphi}\mathbf 1_{3I}$, $\varphi(x)=2e^{-2A}\cosh(2A(x-\frac12))$, $A=\log(C_0N)$ with a suitable absolute constant $C_0$.

**Claim ledger.** Theorem 9 [proved; uses Theorems 1, 2 and §7 of part A and Theorem 6 of part A2]. Removal of the double logarithm [open]. The heuristic remarks in §6 [not proved, not used].

**Idea.** Split $\Xi$ by Theorem 6 into fine groups $c$ with $n_c$ points and hulls of total length $\lesssim N$. The components $v_c$ of $v$ are controlled on $I$ by $v$ on $I_2$, where $w_N\ge e^{-2}$. The weight is analytic in a strip of width $\sim1/\log N$, so shifting the line of integration shows that two fine groups at distance $\ge C\log N\,(n_c+n_{c'}+\log N)$ are orthogonal in $L^2(w_N)$ up to $N^{-20}$. The intervals of radius $C\log N(n_c+\log N)$ about the fine groups have total length $\lesssim N\log^2N$; the connected components of their union define coarse groups, which are orthogonal up to $N^{-18}$. In a coarse group of $n$ points in an interval of length $L$ part A gives a basis with sup norm $\lesssim(1+\log(1+L/n))^4$; the average over all groups is $\lesssim(\log\log N)^4$ by concavity, and absorption finishes.

**Facts from the earlier parts.**

(B1) (Part A2, Theorem 6 with $\varepsilon=\frac12$, $J=I$.) $\Xi$ is a union of groups $\Xi_c$ $(c=1,\dots,r)$, $\max\Xi_c<\min\Xi_{c+1}$, with $\sum_c\operatorname{diam}\Xi_c\le2C_6N$ and $\sum_c\|v_c\|^2_{L^2(I)}\le C_6\|v\|^2_{L^2(I_2)}$ for $v=\sum_cv_c\in H(\Xi)$, $v_c\in H(\Xi_c)$. $C_6\ge1$.

(B2) (Part A, Theorem 1, with the bound for the constant from part A2, (A1).) If $\dim\mathcal H=n$, $|a_y|\le1$ and $\sum_y|\langle v,a_y\rangle|^2\le B|v|^2$, $B\ge1$, then there is an orthonormal basis with $|\langle v_j,a_y\rangle|\le C(1+\log B)^4n^{-1/2}$.

(B3) (Part A, §7, affinely transplanted from $3I$ to $I_2$ by $x'=\frac12+\frac32(x-\frac12)$.) If $\Xi'$ has $n$ points and $\operatorname{diam}\Xi'\le Kn$, $K\ge1$, there are finitely many vectors $a_y\in(H(\Xi'),L^2(I_2))$ with norm $\le1$, $\sum_y|\langle f,a_y\rangle|^2\le C(K+1)\|f\|^2_{L^2(I_2)}$ and $\sup_I|f|\le2\max\{\|f\|_{L^2(I_2)},3n^{1/2}\max_y|\langle f,a_y\rangle|\}$ for $f\in H(\Xi')$. *Check of the constant:* $f'(x')=(\frac23)^{1/2}f(x)$ is an isometry onto $H(\frac23\Xi')\subset L^2(3I)$, $\operatorname{diam}\frac23\Xi'\le Kn$, and for $x\in I$ the point $x'$ has distance $d(x')\ge\frac32\cdot\frac12=\frac34$ from the end points of $3I$, so $|f(x)|\le(\frac32)^{1/2}\frac43\max\{\dots\}\le2\max\{\dots\}$.

(B4) (Absorption, part A, Theorem 2.)

(B5) (Part A, Lemma 6.1.) $|f(x)|^2\le\frac n\delta\int_{x-\delta}^{x+\delta}|f|^2$ for $f\in H(\Xi')$, $\#\Xi'=n$.

(B6) (Turán's lemma, for multisets by a limit as in part A, §6.) $\sup_{J'}|f|\le(4e|J'|/|J|)^{n-1}\sup_J|f|$ for $f\in H(\Xi')$ and bounded intervals $J\subset J'$.

$C,c$ are absolute constants that may change from line to line; $C_1',C_2',\dots$ and $C_0$ are fixed absolute constants $\ge1$. The order of choice is $C_1'$, $C_2'$, $C_3'$ (Lemmas 2.1, 2.2), then $C_4'$ (§3), then $C_0$, which must be larger than finitely many explicit expressions in the other constants.

## 2. The weight and the cross terms

Let $A=\log(C_0N)\ge1$, $\varphi(x)=2e^{-2A}\cosh(2A(x-\frac12))$, $w_0=e^{-\varphi}$ on $\mathbb R$ and $w=w_0\mathbf 1_{3I}$. Write $s=|x-\frac12|$. Then

(2.1) $\varphi\le2e^{-2A}\cosh(2A)=1+e^{-4A}\le2$ for $s\le1$, i.e. on $I_2$. So $e^{-2}\mathbf 1_{I_2}\le w\le\mathbf 1_{3I}$.

(2.2) $\varphi(x)\ge e^{-2A}e^{2As}=C_0N\,e^{2A(s-3/2)}\ge C_0N(1+2(s-\tfrac32))$ for $s\ge\frac32$.

(2.3) $w_0$ is the restriction of an entire function, and for $|t|\le\frac\pi{6A}$: $|w_0(x+it)|=\exp(-\varphi(x)\cos(2At))\le e^{-\varphi(x)/2}$, because $\cosh(u+iv)$ has real part $\cosh u\cos v$ and $\cos(2At)\ge\cos\frac\pi3=\frac12$.

**Lemma 2.1.** *(a)* If $\#\Xi'=n$ and $v\in H(\Xi')$, then $|v(x)|\le2\sqrt n\,(8e(1+|x-\tfrac12|))^{n-1}\|v\|_{L^2(I)}$ for all $x\in\mathbb R$. *(b)* Let $g(z)=\sum_\sigma p_\sigma(z)e^{i\sigma z}$ be a finite sum with real $\sigma\le0$ and polynomials $p_\sigma$, $g\not\equiv0$. If $|g(t)|\le M(\Gamma(1+|t-\frac12|))^{k}$ for $t\in\mathbb R$ with $M>0$, $\Gamma\ge1$, $k\ge0$, then $|g(x-i\tau)|\le M(C_1'\Gamma(1+|x-\frac12|))^{k}$ for $x\in\mathbb R$, $0<\tau\le1$.

*Proof.* (a) Let $J=[\frac14,\frac34]$. By (B5) with $\delta=\frac14$, $\sup_J|v|\le2\sqrt n\|v\|_{L^2(I)}$. If $s=|x-\frac12|\ge\frac14$, the smallest interval $J'$ that contains $J$ and $x$ has length $s+\frac14$, and (B6) gives $|v(x)|\le(8e(s+\frac14))^{n-1}\sup_J|v|$.

(b) Let $m$ be larger than all degrees of the $p_\sigma$. The function $g_1(z)=g(z)(z-i)^{-m}$ is bounded and holomorphic in $\{\mathrm{Im}\,z<0\}$ and continuous on the closure, because $|e^{i\sigma z}|=e^{\sigma|\mathrm{Im}\,z|}\le1$ there. So $\log|g_1(x-i\tau)|\le\frac\tau\pi\int\frac{\log|g_1(t)|}{(x-t)^2+\tau^2}dt$. The function $\log|z-i|$ is harmonic in $\{\mathrm{Im}\,z<1\}$ and grows logarithmically, so it equals its Poisson integral, and the same inequality holds for $g$. Since $1+|t-\frac12|\le(1+|x-\frac12|)(1+|t-x|)$ and, for $0<\tau\le1$, $\frac\tau\pi\int\frac{\log(1+|t-x|)}{(x-t)^2+\tau^2}dt=\frac1\pi\int\frac{\log(1+\tau|r|)}{1+r^2}dr\le\frac1\pi\int\frac{\log(1+|r|)}{1+r^2}dr=:\log C_1'$, the assertion follows. $\square$

**Lemma 2.2 (cross terms).** Let $\Xi',\Xi''$ have $n'$ and $n''$ points, $n'+n''\le N$, and $D:=\min\Xi''-\max\Xi'>0$. Let $v\in H(\Xi')$, $u\in H(\Xi'')$. If $C_0$ is large enough, then
$$\Bigl|\int_{3I}v\bar u\,w\,dx\Bigr|\le\Bigl(C_2'^{\,n'+n''}e^{-\pi D/(6A)}+e^{-C_0N/8}\Bigr)\|v\|_{L^2(I)}\|u\|_{L^2(I)} .$$

*Proof.* We may assume $\|v\|_{L^2(I)}=\|u\|_{L^2(I)}=1$. Let $\mu'=\max\Xi'$, $\mu''=\min\Xi''$, $g(z)=e^{-i\mu'z}v(z)$, $h(z)=e^{i\mu''z}\overline{u(\bar z)}$. If $u=\sum p_\xi(z)e^{i\xi z}$, then $\overline{u(\bar z)}=\sum\overline{p_\xi(\bar z)}e^{-i\xi z}$, so both $g$ and $h$ are sums as in Lemma 2.1(b), with exponents $\xi-\mu'\le0$ $(\xi\in\Xi')$ and $\mu''-\xi\le0$ $(\xi\in\Xi'')$. On $\mathbb R$, $v\bar u=e^{-iDx}gh$, $|g|=|v|$ and $|h|=|u|$.

*The integral over $\mathbb R$.* Let $\tau=\frac\pi{6A}\le1$ and $\Phi(z)=w_0(z)e^{-iDz}g(z)h(z)$, an entire function. In the strip $-\tau\le\mathrm{Im}\,z\le0$ the functions $g,h$ grow at most polynomially, $|e^{-iDz}|\le1$, and $|w_0|\le e^{-\varphi/2}$ by (2.3). So by Cauchy's theorem $\int_{\mathbb R}w_0v\bar u\,dx=\int_{\mathbb R}\Phi(x)dx=\int_{\mathbb R}\Phi(x-i\tau)dx$. Here $|e^{-iD(x-i\tau)}|=e^{-D\tau}$. By Lemma 2.1(a) and (b) with $\Gamma=8e$,
$$|g(x-i\tau)h(x-i\tau)|\le4\sqrt{n'n''}\,(\Gamma_1(1+s))^{n'+n''-2},\qquad\Gamma_1=8eC_1'.$$
For $s\le\frac32$ the right-hand side is at most $4\sqrt{n'n''}(\frac52\Gamma_1)^{n'+n''}$. For $s\ge\frac32$ we have $\log(1+s)\le\log\frac52+\frac25(s-\frac32)$, so $(n'+n'')\log(\Gamma_1(1+s))\le N\log(\tfrac52\Gamma_1)\,(1+2(s-\tfrac32))$, and by (2.2) this is at most $\frac14\varphi(x)$ if $C_0\ge4\log(\frac52\Gamma_1)$. Hence
$$\Bigl|\int_{\mathbb R}w_0v\bar u\Bigr|\le e^{-D\tau}4\sqrt{n'n''}\Bigl[3(\tfrac52\Gamma_1)^{n'+n''}+2\int_{3/2}^\infty e^{-\varphi/4}ds\Bigr]\le C_2'^{\,n'+n''}e^{-\pi D/(6A)} .$$

*The part outside $3I$.* In the same way, by Lemma 2.1(a) and (2.2),
$$\int_{\mathbb R\setminus3I}w_0|v||u|\,dx\le8\sqrt{n'n''}\int_{3/2}^\infty e^{-\varphi+\varphi/4}ds\le8N\int_0^\infty e^{-\frac34C_0N(1+2r)}dr\le e^{-C_0N/8}$$
for $C_0$ large. Subtract. $\square$

## 3. Coarse groups

Let $\Xi$ be a multiset of $N$ points and let $\Xi_c$ be its fine groups from (B1), $n_c=\#\Xi_c$, $L_c=\operatorname{diam}\Xi_c$. By (2.1), for $v\in H(\Xi)$
$$\sum_c\|v_c\|^2_{L^2(I)}\le C_6\|v\|^2_{L^2(I_2)}\le e^2C_6\|v\|_w^2 .\tag{3.1}$$
Put $C_4'=2\log C_2'+20$, $r_c=C_4'A(n_c+A)$ and $\mathcal B_c=(\min\Xi_c-r_c,\max\Xi_c+r_c)$. Let $\mathcal O_1,\dots,\mathcal O_q$ be the connected components of $\bigcup_c\mathcal B_c$ and $G_j=\Xi\cap\mathcal O_j$. Each $G_j$ is a union of fine groups. Put $\nu_j=\#G_j$ and $\ell_j=\operatorname{diam}G_j$. Then
$$\sum_j\ell_j\le\sum_j|\mathcal O_j|\le\sum_c(L_c+2r_c)\le2C_6N+2C_4'(AN+A^2N)\le CA^2N .\tag{3.2}$$

**Lemma 3.1.** If $C_0$ is large enough, then $|\langle v,u\rangle_w|\le(C_0N)^{-18}\|v\|_w\|u\|_w$ for $v\in H(G_j)$, $u\in H(G_{j'})$, $j\ne j'$.

*Proof.* Let $\Xi_c\subset G_j$, $\Xi_{c'}\subset G_{j'}$. The intervals $\mathcal B_c$ and $\mathcal B_{c'}$ are disjoint, so the distance $D$ of the hulls of $\Xi_c$ and $\Xi_{c'}$ is at least $r_c+r_{c'}=C_4'A(n_c+n_{c'}+2A)$. Since $\frac\pi6>\frac12$, Lemma 2.2 (applied to the pair in the right order; complex conjugation exchanges the roles of $v$ and $u$) gives
$$|\langle v_c,u_{c'}\rangle_w|\le\bigl(e^{(n_c+n_{c'})(\log C_2'-C_4'/2)}e^{-C_4'A}+e^{-C_0N/8}\bigr)\|v_c\|_{L^2(I)}\|u_{c'}\|_{L^2(I)}\le2(C_0N)^{-20}\|v_c\|_{L^2(I)}\|u_{c'}\|_{L^2(I)},$$
because $C_4'/2\ge\log C_2'$, $C_4'\ge20$, $e^A=C_0N$, and $e^{-t/8}\le t^{-20}$ for $t=C_0N\ge1200$. There are at most $N$ fine groups. Sum over $c,c'$, use the Cauchy–Schwarz inequality and (3.1) for $v$ and for $u$:
$$|\langle v,u\rangle_w|\le2(C_0N)^{-20}\sum_c\|v_c\|_{L^2(I)}\sum_{c'}\|u_{c'}\|_{L^2(I)}\le2(C_0N)^{-20}Ne^2C_6\|v\|_w\|u\|_w ,$$
which is at most $(C_0N)^{-18}\|v\|_w\|u\|_w$ if $C_0\ge2e^2C_6$. $\square$

## 4. Bases of the coarse groups

**Lemma 4.1.** $H(G_j)$ has a basis $(f_{j,l})_{l\le\nu_j}$, orthonormal in $L^2(w)$, with $\sup_I|f_{j,l}|\le C(1+\log K_j)^4$, $K_j=\max(1,\ell_j/\nu_j)$.

*Proof.* Take the vectors $a_y$ of (B3) for $\Xi'=G_j$, $K=K_j$, and let $b_y\in(H(G_j),\langle\cdot,\cdot\rangle_w)$ be the vectors with $\langle f,b_y\rangle_w=e^{-1}\langle f,a_y\rangle_{L^2(I_2)}$ for $f\in H(G_j)$. By (2.1) $\|f\|_{L^2(I_2)}\le e\|f\|_w$, so $\|b_y\|_w\le1$ and $\sum_y|\langle f,b_y\rangle_w|^2\le e^{-2}C(K_j+1)\|f\|^2_{L^2(I_2)}\le C(K_j+1)\|f\|_w^2$. (B2) gives an orthonormal basis with $|\langle f_{j,l},a_y\rangle_{L^2(I_2)}|=e|\langle f_{j,l},b_y\rangle_w|\le C(1+\log K_j)^4\nu_j^{-1/2}$, and (B3) with $\|f_{j,l}\|_{L^2(I_2)}\le e$ gives the assertion. $\square$

## 5. Proof of Theorem 9

Let $(f_a)_{a\le N}$ be the union of the bases $(f_{j,l})$. It is a basis of $H(\Xi)=\bigoplus_jH(G_j)$. The matrix $\Gamma$ with entries $\Gamma_{ab}=\langle f_b,f_a\rangle_w$ is Hermitian, $\Gamma=1+\Delta$, where by Lemma 3.1 $|\Delta_{ab}|\le(C_0N)^{-18}$, so $\|\Delta\|\le N(C_0N)^{-18}\le(C_0N)^{-17}\le\frac12$. Put $M=\Gamma^{-1/2}$ and $\tilde u_a=\sum_bM_{ba}f_b$. Then $\langle\tilde u_a,\tilde u_{a'}\rangle_w=\sum_{b,b'}M_{ba}\overline{M_{b'a'}}\Gamma_{b'b}=(M^*\Gamma M)_{a'a}=\delta_{aa'}$. Since $|(1+t)^{-1/2}-1|\le|t|$ for $|t|\le\frac12$, $|(M-1)_{ba}|\le\|M-1\|\le(C_0N)^{-17}$. By (B5) with $\delta=\frac12$ and (2.1), $\sup_I|f_b|^2\le2N\|f_b\|^2_{L^2(I_2)}\le2e^2N$. So
$$\sup_I|\tilde u_a-f_a|\le N(C_0N)^{-17}(2e^2N)^{1/2}\le1 .\tag{5.1}$$

*Average.* The function $\psi(t)=(8+\log(1+t))^8$ is increasing and concave on $[0,\infty)$, because $\psi''(t)=8(8+\log(1+t))^6(1+t)^{-2}\,(7-8-\log(1+t))<0$. Since $1+\log K_j\le8+\log(1+\ell_j/\nu_j)$, Lemma 4.1, Jensen's inequality and (3.2) give
$$\frac1N\sum_a\sup_I|f_a|^2\le C\sum_j\frac{\nu_j}N\psi\Bigl(\frac{\ell_j}{\nu_j}\Bigr)\le C\psi\Bigl(\frac1N\sum_j\ell_j\Bigr)\le C(8+\log(1+CA^2))^8\le C'(1+\log(1+\log N))^8,$$
as $A=\log C_0+\log N$. With (5.1), $\frac1N\sum_a\sup_I|\tilde u_a|^2\le2C'(1+\log(1+\log N))^8+2$. By absorption (B4), applied to $(H(\Xi),\langle\cdot,\cdot\rangle_w)$ and $X=I$, there is an orthonormal basis $u_1,\dots,u_N$ with $\sup_I|u_j|\le C(1+\log(1+\log N))^4$. By (2.1) $w_N=w$ satisfies $e^{-2}\mathbf 1_I\le w_N\le\mathbf 1_{3I}$, and it depends only on $N$. $\square$

## 6. Sanity checks and what stays open

- $N=1$: $A=\log C_0$, one group, $u_1=e^{i\xi x}/\|1\|_w$. The bound is an absolute constant.
- *Where the double logarithm comes from.* Only from (3.2): the coarse groups have average relative length $\frac1N\sum\ell_j\lesssim\log^2N$, and Lemma 4.1 costs $(1+\log K_j)^4$. If all fine groups are far from each other ($D_{cc'}\ge r_c+r_{c'}$ for all pairs, so that $G_j$ are the fine groups), then $\sum\ell_j\le2C_6N$ and the constant is absolute.
- *Numerics* (`code_A2/weight_angle.py`, not used). Cosine of the smallest angle between $\mathcal P_{n-1}$ and $e^{iDx}\mathcal P_{n-1}$, $D=4\cdot2n$: in $L^2(3I)$ it is $0.20,0.35,0.63,0.91,0.999$ for $n=4,8,16,32,64$ (no uniform angle), in $L^2(w_{2n})$ with $A=\log8n$ it is $6\cdot10^{-3},2\cdot10^{-3},2\cdot10^{-4},1\cdot10^{-5},8\cdot10^{-8}$.
- *Open:* a bound independent of $N$ for a weight. Heuristics (not proved): near the end points of the support of $w$, at depth $d$, a group of $n$ frequencies reaches local frequencies $\sim n/\sqrt d$. If $w=e^{-\varphi}$ and $\tau_k$ is the length on which $\varphi$ grows from $2^k$ to $2^{k+1}$, then $\sum\tau_k\lesssim1$ and groups of size $2^k$ decouple from the others only at relative distances $\gtrsim\tau_k^{-1/2}$. If $\sim\log N$ dyadic sizes carry equal mass, most $\tau_k$ are $\lesssim1/\log N$, and for these sizes every weight acts like a sharp cut-off on the relative distances between $1$ and $\sqrt{\log N}$. For a sharp cut-off the coupling decays only like $1/D$, and the sup norms of the resulting sums $\sum_j c_je^{i\xi_jx}/(\xi_j-\xi)$ over $x\in I$ are bounded only on average over $\xi$; this is an estimate of the type of Carleson's maximal theorem. So a proof without loss seems to need either such an estimate or bases that mix different groups in a better way than Lemma 4.1. We found no evidence against a uniform bound.

## 7. Match with the sheet

The sheet (N187, "Precise restatement") asks for a weight $w$ with $C^{-1}\mathbf 1_I\le w\le C\mathbf 1_{3I}$ and an orthonormal basis of $H$ in $L^2(w)$ bounded by $C$ on $I$. Theorem 9 gives this with $C$ replaced by $C(1+\log(1+\log N))^4$, for all multisets, with a weight that depends only on $N$. Together with part A2: the parenthetical form (general inner product) holds with an absolute constant; the weighted form holds with constant $C(K)k$ for frequencies in $k$ intervals of total length $\le KN$, and with the double logarithm in general. Same normalization ($e^{i\xi x}$, $I=[0,1]$).

## 8. Literature and novelty

As in parts A and A2; the source (F. Nazarov, R. Oberlin, C. Thiele, Math. Res. Lett. 17 (2010), 529–545) states only the well separated case and the case $\operatorname{diam}\Xi\le C_\varepsilon N^{1-\varepsilon}$. Analytic weights with double exponential decay and shifts of the contour are standard tools; we did not find them used for this question.

## 9. Steps an auditor should attack hardest

1. Lemma 2.1(b): the Poisson majorization for $g$ of polynomial growth in the lower half-plane, and that the bound has no factor depending on $\tau$.
2. Lemma 2.2: the sign of the shift ($v$ to the left of $u$, shift downwards, all exponents of $g$ and $h$ non-positive), and the comparison of the growth $(n'+n'')\log(\Gamma_1(1+s))$ with $\varphi/4$ for $s\ge\frac32$.
3. (3.1): the components $v_c$ are estimated on $I$ only, by $\|v\|_w$; no estimate of $\|v_c\|_w$ by $\|v\|_w$ is used (it could be exponentially bad inside a coarse group).
4. Lemma 3.1: the intervals $\mathcal B_c,\mathcal B_{c'}$ of fine groups in different coarse groups are disjoint, also when the groups are not neighbours.
5. §5: concavity of $\psi$ and the use of (3.2).
6. The order of the choice of constants: $C_1',C_2'$ do not depend on $C_0$.

## 10. Proposed sheet text (LaTeX)

```latex
\textbf{Weighted form, up to a double logarithm (constructor, audit pending).}
For every $N$ there is a weight $w_N$, depending only on $N$, with $e^{-2}\mathbf 1_I\le w_N\le\mathbf 1_{3I}$, such that
for every multiset $\Xi$ of $N$ real frequencies $H(\Xi)$ has an orthonormal basis in $L^2(w_N)$ that is bounded on $I$ by
$C(1+\log(1+\log N))^4$. One can take $w_N(x)=\exp(-2e^{-2A}\cosh(2A(x-\frac12)))\mathbf 1_{3I}(x)$, $A=\log(C_0N)$.
Still open: a constant independent of $N$ in the weighted form. (For a general inner product between
$C^{-1}\|\cdot\|^2_{L^2(I)}$ and $C\|\cdot\|^2_{L^2(3I)}$ there is no loss.)
```

## 11. Errata after the audit (22 December 2026, 02:20 PT; wording and credits; no statement and no proof is changed)

The hostile audit (`audit_hostile_A3.md`) and the blind reconstruction (`blind_reconstruction_C.md`, Section 2, own complete proof) found Theorem 9 correct as stated. It is superseded by Theorem U of `blind_reconstruction_C.md`, Section 1: the weight $\mathbf 1_{3I}$ works for all frequency sets with an absolute constant.

**F1 ("Status", §7, §10).** The source does not mention weights; it asks for "a perturbation of the inner product of $H$". So the weighted form is a refinement made in this project, not the main formulation of the question. The text of §10 is not used on the sheet.

**F2 (§8, credits).** The credits of Theorem 1 of part A and of Theorem 6 of part A2 (errata sections of the two files) belong to Theorem 9 too. For weights with double exponential decay that are analytic in a strip see H. Takahasi, M. Mori, *Double exponential formulas for numerical integration*, Publ. Res. Inst. Math. Sci. 9 (1974), 721–741.

**F3 (exponent).** With $C_1(B)=C(1+\log B)^{1/2}$ from `blind_reconstruction_A.md` the exponent $4$ in Theorem 9 can be replaced by $\frac12$.

**§6, last remark.** The question of a bound independent of $N$ is answered by Theorem U. As expected there, the proof uses the theorem of Carleson and Hunt; but it does not use groups of frequencies.
