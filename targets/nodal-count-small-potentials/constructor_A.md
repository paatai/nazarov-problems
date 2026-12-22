Curated by Paata Ivanisvili

# Nodal domains of eigenfunctions of $-\Delta+V$ on the round sphere for an open cone of small potentials (N092, reading (ii))

Constructor A. Written 21 December 2026, 21:16–21:36 PT.

**Status: PROVED (audit and blind reconstruction pending).** For an explicit family of polynomial potentials, for all potentials in a $C^2$-neighbourhood of each of them, and for all positive multiples of these (so for arbitrarily small potentials), a positive proportion of the eigenfunctions of $-\Delta+V$ on $\mathbb S^2$ have at most $\delta\lambda$ nodal domains, where $\delta>0$ is prescribed. With $\delta=a/2$, $a$ the Nazarov–Sodin constant, this shows that $N(\varphi_j)=(a+o(1))\lambda_j$ fails along every subsequence of density one. This is a negative answer to reading (ii) of N092 for perturbation by a small potential.
**Not claimed:** anything about perturbations of the metric (Remark 9.1 is a sketch), about all or almost all $V$, about more than a positive proportion of the cluster, about Gaussian combinations (reading (i)), or about values of constants.

Changes against the outline in the second-sweep report: the Bohr–Sommerfeld input is not needed any more (exact averaging in the eigenvalue equation and a commutator argument replace it), Poincaré–Hopf is replaced by an elementary count on one transversal segment, Faber–Krahn by Lévy's isoperimetric inequality, and the potential is explicit.

---

## 1. Claims

Notation. $\mathbb S^2\subset\mathbb R^3$ is the round unit sphere, $\sigma$ its area measure, $\Delta\le0$. For real $V\in C^\infty(\mathbb S^2)$ and $n>\|V\|_\infty$ the interval $I_n=[n(n+1)-\|V\|_\infty,\,n(n+1)+\|V\|_\infty]$ contains exactly $2n+1$ eigenvalues of $-\Delta+V$ (min–max), the *$n$-th cluster*; for such an eigenvalue $\lambda$ we call $\mu=\lambda-n(n+1)\in[-\|V\|_\infty,\|V\|_\infty]$ its *shift*. For real $\varphi\not\equiv0$: $D(\varphi)$ is the number of connected components of $\{\varphi\neq0\}$, $N(\varphi)$ the number of components of $Z(\varphi)=\{\varphi=0\}$.

For $d_1<d_2<d_3$ and $\varepsilon\in\mathbb R$: $V_\varepsilon(x)=d_1x_1^2+d_2x_2^2+d_3x_3^2+\varepsilon x_1^4$ on $\mathbb S^2$.

> **Theorem 1.** Let $d_1<d_2<d_3$ and $\delta>0$. There is $\varepsilon_0>0$ such that for every $\varepsilon$ with $0<|\varepsilon|<\varepsilon_0$ there are $c>0$ and a $C^2$-neighbourhood $\mathcal U$ of $V_\varepsilon$ in $C^\infty(\mathbb S^2;\mathbb R)$ such that: for every $V\in\mathcal U$ and $t>0$ there is $n_0(V,t)$ such that for $n\ge n_0$ at least $c(2n+1)$ of the eigenvalues of $-\Delta+tV$ in the $n$-th cluster (counted with multiplicity) have the property that $D(\varphi)\le\delta n^2$ for **every** real eigenfunction $\varphi\not\equiv0$ of this eigenvalue.
>
> **Corollary 2.** Let $a>0$ be the constant with $N(f_n)/n^2\to a$ in probability for Gaussian spherical harmonics [NS09, Theorem 1.1]. There is a non-empty $C^2$-open set $\mathcal V\subset C^\infty(\mathbb S^2;\mathbb R)$ with $t\mathcal V\subset\mathcal V$ for $t>0$ such that for $V\in\mathcal V$ and every real orthonormal eigenbasis $(\varphi_j)$ of $-\Delta+V$, ordered by $\lambda_1\le\lambda_2\le\dots$, $\liminf_{J\to\infty}\frac1J\#\{j\le J:N(\varphi_j)\le\frac{2a}3\lambda_j\}>0$.

The proof gives more: **Theorem A** (Section 7) treats every $V$ whose average over great circles satisfies three explicit conditions (Definition 5.1).

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemma 4.1–4.4 (averaged equation, Egorov, operator $Q$) | [proved] |
| Prop. 4.5, Lemmas 5.2, 5.3 (semiclassical measure, projected density) | [proved] |
| Prop. 6.2, Cor. 6.3 (two-wave form with smooth amplitudes) | [proved] |
| Lemma 7.1–7.3, Theorem A (count of nodal domains) | [proved] |
| Lemma 8.1 (distribution of the shifts) | [proved]; known (Weinstein 1977) |
| Lemmas 8.2, 8.3 (explicit potentials, stability) | [proved]; the identities (8.2), (8.3) also checked numerically to $10^{-15}$, resp. $10^{-6}$ |
| Theorem 1, Corollary 2 | [proved] |
| Remark 9.1 (metrics) | [sketch, not claimed] |
| Nodal counts for $V_\varepsilon$, $n\le160$ | [numerical], not used |

---

## 3. Tools that are cited

Semiclassical calculus on a compact manifold $M$ (here $M=\mathbb S^2$), in the notation of

[DZ] S. Dyatlov, M. Zworski, *Mathematical Theory of Scattering Resonances*, GSM 200, AMS 2019, Appendix E (numbering of version 1.0, 19 August 2022, of the authors' file).

$\Psi^k_\hbar(M)$ are the semiclassical pseudodifferential operators of order $k$, $\sigma_\hbar$ the principal symbol, $\Psi^{\rm comp}_\hbar(M)$ those with wave front set $WF_\hbar$ compact in $T^*M$ (Definition E.28), $H^s_\hbar$ the semiclassical Sobolev spaces, $\bar T^*M$ the fibre-compactified cotangent bundle. All operators below are considered for the sequence $\hbar=\hbar_n=1/(n+\frac12)$. We use:

- (T1) $\sigma_\hbar:\Psi^k_\hbar\to S^k$ is onto with kernel $\hbar\Psi^{k-1}_\hbar$ (Prop. E.16); $\sigma_\hbar(AB)=\sigma_\hbar(A)\sigma_\hbar(B)$, $\sigma_\hbar(\hbar^{-1}[A,B])=\frac1i\{\sigma_\hbar(A),\sigma_\hbar(B)\}$, $\sigma_\hbar(A^*)=\overline{\sigma_\hbar(A)}$ (Prop. E.17); $H_pg=\{p,g\}$.
- (T2) $A\in\Psi^k_\hbar$ is bounded $H^s_\hbar\to H^{s-k}_\hbar$ uniformly in $\hbar$ (Prop. E.22); $A\in\Psi^{\rm comp}_\hbar$ is bounded $H^{-N}_\hbar\to H^N_\hbar$ for all $N$.
- (T3) $WF_\hbar(\mathrm{Op}_\hbar(a))\subset$ ess-supp $a$; $WF_\hbar(A+B)\subset WF_\hbar(A)\cup WF_\hbar(B)$, $WF_\hbar(AB)\subset WF_\hbar(A)\cap WF_\hbar(B)$; $WF_\hbar(A)=\emptyset\iff A=O(\hbar^\infty)_{\Psi^{-\infty}}$ ((E.2.2)–(E.2.6)).
- (T4) Elliptic parametrix (Prop. E.32): if $WF_\hbar(A)\subset \mathrm{ell}_\hbar(B)$, then $A=Q'B+O(\hbar^\infty)_{\Psi^{-\infty}}$ with $WF_\hbar(Q')\subset WF_\hbar(A)$. Elliptic estimate (Thm. E.33): if $WF_\hbar(A)\subset\mathrm{ell}_\hbar(P)$, $A\in\Psi^0_\hbar$, $P\in\Psi^k_\hbar$, then $\|Au\|_{H^s_\hbar}\le C\|Pu\|_{H^{s-k}_\hbar}+O(\hbar^\infty)\|u\|_{H^{-N}_\hbar}$.
- (T5) Every sequence $u_j$ bounded in $L^2$, $\hbar_j\to0$, has a subsequence with a semiclassical measure $m$: $\langle A u_j,u_j\rangle\to\int\sigma_\hbar(A)\,dm$ for all $A\in\Psi^{\rm comp}_\hbar$ (Def. E.41, Thm. E.42). If $Pu_j=o(1)$ then $m\{\sigma_\hbar(P)\neq0\}=0$ (Thm. E.43). If $P=P^*$ and $Pu_j=o(\hbar_j)$ then $\int H_{\sigma_\hbar(P)}a\,dm=0$ for $a\in C_c^\infty(T^*M)$ (Thm. E.44).
- (T6) For $f\in C^\infty_c(\mathbb R)$: $f(-\hbar^2\Delta)\in\Psi_\hbar^{-\infty}$ with $\sigma_\hbar=f(|\xi|^2)$ (M. Zworski, *Semiclassical Analysis*, GSM 138, Theorem 14.9 with $V=0$). Moreover $WF_\hbar(f(-\hbar^2\Delta))\subset\{|\xi|^2\in\operatorname{supp}f\}$: if $f_1\in C_c^\infty$ is $1$ on $\operatorname{supp}f$, then $(I-f_1(-\hbar^2\Delta))f(-\hbar^2\Delta)=0$, and $I-f_1(-\hbar^2\Delta)$ is elliptic where $f_1(|\xi|^2)\ne1$ and at fibre infinity; use (T4). The same holds if $f=f_\hbar$ has an expansion $\sum_j\hbar^{2j}f_j$ in $C_c^\infty$ with supports in a fixed compact set.
- (T7) Quantization in a chart: for real $b$, $\overline{\mathrm{Op}_\hbar(b)u}=\mathrm{Op}_\hbar(b^\flat)\bar u$, $b^\flat(x,\xi)=b(x,-\xi)$ ((E.2.15)).
- (T8) Isoperimetric inequality on $\mathbb S^2$ (P. Lévy, E. Schmidt; see R. Osserman, Bull. Amer. Math. Soc. 84 (1978) 1182–1238): an open set $E$ with smooth boundary satisfies $\mathrm{length}(\partial E)^2\ge\sigma(E)(4\pi-\sigma(E))$.

*Uniformity.* Some operators below depend on a parameter $\mu$ in a compact interval; their symbols are smooth in $\mu$, all symbol seminorms are bounded uniformly in $\mu$, and the constants in (T1)–(T4) are then uniform in $\mu$ as long as the ellipticity constants are.

*Geometry of $T^*\mathbb S^2$.* We identify $T^*_x\mathbb S^2$ with $\{\xi\in\mathbb R^3:\xi\cdot x=0\}$. For $\xi\neq0$ put $\hat\xi=\xi/|\xi|$ and
$$\omega(x,\xi)=x\times\hat\xi\in\mathbb S^2 .$$
The Hamiltonian flow of $|\xi|$ on $T^*\mathbb S^2\setminus0$ is $G_s(x,\xi)=(x\cos s+\hat\xi\sin s,\ |\xi|(\hat\xi\cos s-x\sin s))$; it is $2\pi$-periodic and $\omega\circ G_s=\omega$. The fibre of $\omega:\{|\xi|=1\}\to\mathbb S^2$ over $\omega_0$ is one orbit of $G_s$, the great circle orthogonal to $\omega_0$ with one orientation.
For $V\in C^\infty(\mathbb S^2)$ let
$$\bar V(\omega)=\frac1{2\pi}\int_0^{2\pi}V(u\cos s+v\sin s)\,ds,\qquad (u,v,\omega)\text{ a positively oriented orthonormal basis}.$$
This does not depend on $(u,v)$; $\bar V$ is even; $\bar V(R\omega_0)=\frac1{2\pi}\int V(R(u_0\cos s+v_0\sin s))ds$ for $R\in SO(3)$, so $\bar V\in C^\infty(\mathbb S^2)$ and $\|\bar V\|_{C^k}\le C_k\|V\|_{C^k}$. Taking $u=x$, $v=\hat\xi$: $\frac1{2\pi}\int_0^{2\pi}V(\pi G_s(x,\xi))ds=\bar V(\omega(x,\xi))$, $\pi(x,\xi)=x$.

**Lemma 3.1 (brackets).** For $f,g\in C^\infty(\mathbb S^2)$, on $T^*\mathbb S^2\setminus0$: $\{f\circ\omega,g\circ\omega\}=|\xi|^{-1}\,\big[\nabla g\cdot(\nabla f\times\omega)\big]\circ\omega$ and $\{|\xi|,f\circ\omega\}=0$.

*Proof.* For $b\in\mathbb R^3$ let $\ell_b(x,\xi)=b\cdot(x\times\xi)=\xi\cdot(b\times x)$. Its Hamiltonian flow is the rotation about $b$, $\dot x=b\times x$, $\dot\xi=b\times\xi$. Hence $\{\ell_b,\ell_{b'}\}=\frac{d}{dt}b'\cdot(x\times\xi)=b'\cdot(b\times(x\times\xi))$ and $\{\ell_b,|\xi|\}=0$. Since $\omega_k=\ell_{e_k}/|\xi|$, $\{\omega_k,\omega_l\}=|\xi|^{-1}e_l\cdot(e_k\times\omega)$. Extend $f,g$ to be homogeneous of degree $0$; the chain rule gives $\{f\circ\omega,g\circ\omega\}=\sum_{k,l}\partial_kf\,\partial_lg\{\omega_k,\omega_l\}=|\xi|^{-1}\nabla g\cdot(\nabla f\times\omega)$. The second statement is $\omega\circ G_s=\omega$. $\square$

---

## 4. The averaged equation

Fix a real $V\in C^\infty(\mathbb S^2)$ (it plays the role of $tV$ in Theorem 1). Constants $C$ depend on $V$ only, unless stated. Let $A=(-\Delta+\frac14)^{1/2}$; $A=m+\frac12$ on the space $\mathcal H_m$ of spherical harmonics of degree $m$. Let $\varphi$ be an eigenfunction in the $n$-th cluster, $n>\|V\|_\infty$: $-\Delta\varphi+V\varphi=\lambda\varphi$, $\|\varphi\|_{L^2}=1$, $\mu=\lambda-n(n+1)$, and $\hbar=1/(n+\frac12)$. Put $G=(\hbar A+1)^{-1}$, $\|G\|\le1$, and
$$\mathcal W(s)=e^{-isA}(V-\mu)e^{isA},\qquad \|\mathcal W(s)\|\le2\|V\|_\infty,\qquad \varphi(s)=e^{-is(A-\hbar^{-1})}\varphi .$$

**Lemma 4.1.** (i) $(A-\hbar^{-1})\varphi=-\hbar G(V-\mu)\varphi$. (ii) $\varphi(s)=\varphi+i\hbar\int_0^sG\mathcal W(r)\varphi(r)\,dr$. (iii) $\int_0^{2\pi}\mathcal W(s)\varphi(s)\,ds=0$. (iv) For every $K\ge1$, with $\Delta_k=\{0<s_1<\dots<s_k<2\pi\}$,
$$\sum_{k=1}^K(i\hbar)^{k-1}\int_{\Delta_k}\mathcal W(s_k)G\,\mathcal W(s_{k-1})G\cdots G\,\mathcal W(s_1)\varphi\,ds=O(\hbar^K)\quad\text{in }L^2 .$$

*Proof.* (i) $n(n+1)=\hbar^{-2}-\frac14$, so $(A^2-\hbar^{-2})\varphi=-(V-\mu)\varphi$; apply $(A+\hbar^{-1})^{-1}=\hbar G$. (ii) By (i), $\frac{d}{ds}\varphi(s)=-ie^{-is(A-\hbar^{-1})}(A-\hbar^{-1})\varphi=i\hbar e^{-is(A-\hbar^{-1})}G(V-\mu)\varphi=i\hbar G\mathcal W(s)\varphi(s)$, because $G$ commutes with $A$. (iii) The spectrum of $A-\hbar^{-1}=A-n-\frac12$ consists of integers, so $\varphi(2\pi)=\varphi$, and (ii) with $s=2\pi$ gives $G\int_0^{2\pi}\mathcal W\varphi(s)ds=0$; $G$ is injective. (iv) Insert (ii) into (iii) and iterate; the remainder after $K$ steps is $(i\hbar)^K$ times an integral over $\Delta_{K+1}$ of a product of $K+1$ factors $\mathcal W$, applied to $\varphi(s_1)$, $\|\varphi(s_1)\|=1$. $\square$

*Cut-offs.* Let $\chi_0,\chi_1,\chi_2,\dots\in C_c^\infty((\frac1{16},16);[0,1])$ with $\chi_0=1$ on $[\frac14,4]$ and $\chi_{k+1}=1$ in a neighbourhood of $\operatorname{supp}\chi_k$. $\mathcal X_k=\chi_k(-\hbar^2\Delta)\in\Psi^{\rm comp}_\hbar$ by (T6). These operators commute with $A$ and $G$, and $\mathcal X_{k+1}\mathcal X_k=\mathcal X_k$. By (T6), $G\mathcal X_k\in\Psi^{\rm comp}_\hbar$, $\sigma_\hbar(G\mathcal X_k)=\chi_k(|\xi|^2)/(1+|\xi|)$, since $(\hbar A+1)^{-1}\chi_k(-\hbar^2\Delta)=f_\hbar(-\hbar^2\Delta)$ with $f_\hbar(r)=\chi_k(r)(1+(r+\hbar^2/4)^{1/2})^{-1}$.

Let
$$P_1=\hbar^2(-\Delta+V-\lambda)\in\Psi^2_\hbar,\qquad P_1\varphi=0,\qquad P_1=P_1^*,\qquad\sigma_\hbar(P_1)=|\xi|^2-1 ,$$
because $\hbar^2\lambda=1+O(\hbar^2)$. $P_1$ is elliptic off $\{|\xi|=1\}$, also at fibre infinity.

**Lemma 4.2.** $(I-\mathcal X_0)\varphi=O(\hbar^\infty)$ in $H^s_\hbar$ for every $s$.
*Proof.* $WF_\hbar(I-\mathcal X_0)\subset\{|\xi|^2\notin(\frac14,4)\}\cup\partial\bar T^*\mathbb S^2\subset\mathrm{ell}_\hbar(P_1)$; use the elliptic estimate (T4) with $P=P_1$. $\square$

**Lemma 4.3 (Egorov to all orders).** Let $B\in\Psi^{\rm comp}_\hbar(\mathbb S^2)$, $WF_\hbar(B)\subset\{\frac1{16}<|\xi|^2<16\}$, and $K\in\mathbb N$. There are $B_s\in\Psi^{\rm comp}_\hbar$, $s\in[0,2\pi]$, with symbols smooth in $s$, such that $\sup_s\|e^{-isA}Be^{isA}-B_s\|_{L^2\to L^2}=O(\hbar^K)$, $\sigma_\hbar(B_s)=\sigma_\hbar(B)\circ G_{-s}$, $WF_\hbar(B_s)\subset G_s(WF_\hbar(B))$.

*Proof.* Let $\chi_\flat,\chi_\sharp\in C_c^\infty((0,\infty))$, $\chi_\flat=1$ near $\{|\xi|^2:(x,\xi)\in WF_\hbar(B)\}$ and $\chi_\sharp=1$ near $\operatorname{supp}\chi_\flat$. $A_\sharp=\hbar A\chi_\sharp(-\hbar^2\Delta)\in\Psi^{\rm comp}_\hbar$ is self-adjoint with $\sigma_\hbar(A_\sharp)=p_\sharp=|\xi|\chi_\sharp(|\xi|^2)$. Since $e^{isA}\chi_\flat(-\hbar^2\Delta)=e^{isA_\sharp/\hbar}\chi_\flat(-\hbar^2\Delta)$ and $B=\chi_\flat(-\hbar^2\Delta)B\chi_\flat(-\hbar^2\Delta)+O(\hbar^\infty)$, it suffices to treat $B(s)=e^{-isA_\sharp/\hbar}Be^{isA_\sharp/\hbar}$. Let $b=\sigma_\hbar(B)$ and $B^{(0)}_s=\mathrm{Op}_\hbar(b\circ G_{-s})$; near the supports $H_{p_\sharp}=H_{|\xi|}$. By (T1), $\frac{i}{\hbar}[A_\sharp,B_s^{(0)}]$ has principal symbol $H_{|\xi|}(b\circ G_{-s})=-\partial_s(b\circ G_{-s})$, so $E_s:=\partial_sB^{(0)}_s+\frac i\hbar[A_\sharp,B^{(0)}_s]\in\hbar\Psi^{\rm comp}_\hbar$, $WF_\hbar(E_s)\subset G_s(WF_\hbar(B))$. Hence
$$B^{(0)}_s-B(s)=e^{-isA_\sharp/\hbar}(B^{(0)}_0-B)e^{isA_\sharp/\hbar}+\int_0^se^{-i(s-r)A_\sharp/\hbar}E_re^{i(s-r)A_\sharp/\hbar}dr ,\tag{4.1}$$
where $B^{(0)}_0-B\in\hbar\Psi^{\rm comp}_\hbar$. So $B(s)=B^{(0)}_s+O(\hbar)$ in norm, and the error is $\hbar$ times a superposition of conjugated operators of the same kind. Applying the same step to them, $K$ times in all, gives $B_s=B^{(0)}_s+\hbar B^{(1)}_s+\dots+\hbar^{K-1}B^{(K-1)}_s$ with $B^{(k)}_s\in\Psi^{\rm comp}_\hbar$. $\square$

**Lemma 4.4 (the operator $Q$).** For every $K\ge1$ there is $Q=Q_{\hbar,\mu}\in\Psi^{\rm comp}_\hbar(\mathbb S^2)$, with symbol smooth in $\mu\in[-\|V\|_\infty,\|V\|_\infty]$ and bounded uniformly in $\mu$, such that $\|Q\varphi\|_{L^2}\le C_K\hbar^K$ for all $\varphi$ as above (with shift $\mu$), and
$$\sigma_\hbar(Q)=\bar V(\omega(x,\xi))-\mu\qquad\text{on }\{\tfrac14\le|\xi|^2\le4\}.$$

*Proof.* Let $W_k=\mathcal X_{2k}(V-\mu)\mathcal X_{2k-1}\in\Psi^{\rm comp}_\hbar$, $W_k(s)=e^{-isA}W_ke^{isA}$. We have $\varphi=\mathcal X_0\varphi+O(\hbar^\infty)$ (Lemma 4.2), $\mathcal X_{2k-1}\mathcal X_{2k-2}=\mathcal X_{2k-2}$, and $(I-\mathcal X_{2k})(V-\mu)\mathcal X_{2k-1}=O(\hbar^\infty)_{\Psi^{-\infty}}$, because the wave front sets of $I-\mathcal X_{2k}$ and $\mathcal X_{2k-1}$ are disjoint. The operators $\mathcal X_k$ commute with $e^{isA}$ and $G$. Therefore in Lemma 4.1(iv) we may replace $\mathcal W(s_k)G\cdots G\mathcal W(s_1)\varphi$ by $W_k(s_k)\,(G\mathcal X_{2k-1})\,W_{k-1}(s_{k-1})\cdots(G\mathcal X_3)\,W_1(s_1)\varphi$ with an error $O(\hbar^\infty)$, uniformly in $s$. Replace every $W_k(s)$ by the operator $(W_k)_s$ of Lemma 4.3 (error $O(\hbar^K)$ in norm) and define $Q$ as $\frac1{2\pi}$ times the resulting sum over $k\le K$. Integrals over $s$ of families with uniformly bounded symbols are in $\Psi^{\rm comp}_\hbar$. The term $k=1$ has the principal symbol $\frac1{2\pi}\int_0^{2\pi}(\chi_2\chi_1)(|\xi|^2)(V(\pi G_{-s}(x,\xi))-\mu)ds$, which equals $\bar V\circ\omega-\mu$ where $\chi_1=\chi_2=1$; the other terms are $O(\hbar)$. $\square$

From now on $K=6$ is fixed. Let $V_{\rm av}=\frac1{2\pi}\int_0^{2\pi}e^{-isA}Ve^{isA}ds$: a bounded self-adjoint operator that commutes with $A$. By Lemma 4.3, $V_{\rm av}\mathcal X_0=V_\flat+O(\hbar^K)_{L^2\to L^2}$ with $V_\flat\in\Psi^{\rm comp}_\hbar$, $\sigma_\hbar(V_\flat)=(\bar V\circ\omega)\chi_0(|\xi|^2)$. By Lemma 4.1(ii),(iii),
$$2\pi(V_{\rm av}-\mu)\varphi=-i\hbar R\varphi+O(\hbar^2),\qquad R=\int_{0<r<s<2\pi}\mathcal W(s)G\mathcal W(r)\,dr\,ds .\tag{4.2}$$
In particular $\|(V_{\rm av}-\mu)\varphi\|\le C\hbar$, with $C$ depending on $\|V\|_\infty$ only.

**Proposition 4.5 (semiclassical measures).** Let $\varphi_j$ be real eigenfunctions, $\|\varphi_j\|=1$, in the clusters $n_j\to\infty$, with shifts $\mu_j\to\mu$, and suppose that $(\varphi_j)$ has the semiclassical measure $m$ (with $\hbar_j=1/(n_j+\frac12)$). Then
1. $m$ is a probability measure on $\Lambda_\mu=\{(x,\xi):|\xi|=1,\ \bar V(\omega(x,\xi))=\mu\}$;
2. $m$ is invariant under $G_s$;
3. $\int\{\bar V\circ\omega,a\}\,dm=0$ for all $a\in C_c^\infty(T^*\mathbb S^2\setminus0)$;
4. $m$ is invariant under $(x,\xi)\mapsto(x,-\xi)$.

*Proof.* 1. $P_1\varphi_j=0$ and $Q_{\hbar_j,\mu}\varphi_j=Q_{\hbar_j,\mu_j}\varphi_j+O(|\mu_j-\mu|)=o(1)$, so (T5) gives the support property; $1=\|\mathcal X_0\varphi_j\|^2+o(1)\to\int\chi_0(|\xi|^2)^2dm=m(\Lambda_\mu)$.
2. (T5) for the self-adjoint $P_1$: $\int H_{|\xi|^2}a\,dm=0$, and $H_{|\xi|^2}=2|\xi|H_{|\xi|}=2H_{|\xi|}$ on $\{|\xi|=1\}$.
3. By 1. only the values of $a$ near $\{|\xi|=1\}$ matter, so let $a$ be real with $\operatorname{supp}a\subset\{\frac14<|\xi|^2<4\}$, and $B=\mathrm{Op}_\hbar(a)$. We drop the index $j$. Since $V_{\rm av}$ is self-adjoint, (4.2) gives
$$\langle[V_{\rm av},B]\varphi,\varphi\rangle=\langle B\varphi,V_{\rm av}\varphi\rangle-\langle BV_{\rm av}\varphi,\varphi\rangle=\frac{i\hbar}{2\pi}\langle(R^*B+BR)\varphi,\varphi\rangle+O(\hbar^2).$$
Now $R+R^*=\int_{[0,2\pi]^2}\mathcal W(s)G\mathcal W(r)dr\,ds=(2\pi)^2(V_{\rm av}-\mu)G(V_{\rm av}-\mu)$, hence by (4.2) $(R+R^*)\varphi=O(\hbar)$. And $R^*B+BR=[R^*,B]+B(R+R^*)$. Finally $[R^*,B]\varphi=O(\hbar)$: as in the proof of Lemma 4.4, $R^*\mathcal X_0=R_\flat+O(\hbar)$ with $R_\flat\in\Psi^{\rm comp}_\hbar$, while $B=\mathcal X_0B+O(\hbar^\infty)$, $\varphi=\mathcal X_0\varphi+O(\hbar^\infty)$, so $[R^*,B]\varphi=[R_\flat,B]\varphi+O(\hbar)=O(\hbar)$. Therefore $\hbar^{-1}\langle[V_{\rm av},B]\varphi,\varphi\rangle\to0$. On the other hand $[V_{\rm av},B]=[V_\flat,B]+O(\hbar^K)$ because $V_{\rm av}$ commutes with $\mathcal X_0$ and $B=\mathcal X_0B+O(\hbar^\infty)=B\mathcal X_0+O(\hbar^\infty)$; so by (T1), (T5) the limit is $\frac1i\int\{\bar V\circ\omega,a\}dm$.
4. For real $a$, $\langle\mathrm{Op}_\hbar(a)\varphi_j,\varphi_j\rangle$ has the limit $\int a\,dm\in\mathbb R$, and its complex conjugate is $\langle\mathrm{Op}_\hbar(a^\flat)\varphi_j,\varphi_j\rangle$ by (T7) (use quantizations built from charts with real cut-offs). $\square$

---

## 5. Good triples and the projected density

For $x\in\mathbb S^2$ let $C_x=\{\omega\in\mathbb S^2:\omega\cdot x=0\}$. The map $\xi\mapsto x\times\xi$ is a bijection from the unit covectors at $x$ to $C_x$, with inverse $\omega\mapsto\omega\times x$; it sends $-\xi$ to $-\omega$. For $\omega\in C_x$ the vector $\tau=\omega\times x$ is a unit tangent vector of $C_x$ at $\omega$; $\partial_\tau$ is the derivative along $C_x$.

**Definition 5.1.** Let $b\in C^\infty(\mathbb S^2)$ be real and even, $J\subset\mathbb R$ a compact interval of positive length, $K\subset\mathbb S^2$ compact. $(b,J,K)$ is *good* if for all $\mu\in J$ and $x\in K$
- (g1) $\nabla b\neq0$ on $\{b=\mu\}$, and $\{b=\mu\}=\gamma\cup(-\gamma)$ with a connected closed curve $\gamma$, $\gamma\cap(-\gamma)=\emptyset$ (so $\{b=\mu\}\ne\emptyset$);
- (g2) $C_x\cap\{b=\mu\}$ consists of exactly four points $\pm\omega_1,\pm\omega_2$, and $\partial_\tau b\neq0$ at these points;
- (g3) $|\partial_\tau b(\omega_1)|\neq|\partial_\tau b(\omega_2)|$.

**Lemma 5.2.** Let (g1) hold for $b=\bar V$ and one $\mu$. Then every measure $m$ with the properties 1–4 of Proposition 4.5 is equal to
$$m_\mu=\frac1{2T}\int_{\{\bar V=\mu\}}\Big(\frac1{2\pi}\int_0^{2\pi}\delta_{G_s(z_\omega)}ds\Big)\frac{d\ell(\omega)}{|\nabla\bar V(\omega)|},\qquad T=\int_\gamma\frac{d\ell}{|\nabla\bar V|},$$
$z_\omega$ any point with $|\xi|=1$, $\omega(z_\omega)=\omega$, $d\ell$ arc length. So under the assumptions of Proposition 4.5 and (g1), the whole sequence $(\varphi_j)$ has the semiclassical measure $m_\mu$.

*Proof.* Let $\bar m=\omega_*m$, a probability measure on $\{\bar V=\mu\}$. By 2. and since each fibre of $\omega$ is one periodic orbit of $G_s$, $m=\int(\frac1{2\pi}\int\delta_{G_s(z_\omega)}ds)d\bar m(\omega)$. Apply 3. to $a=(g\circ\omega)\chi(|\xi|)$, $g\in C^\infty(\mathbb S^2)$, $\chi=1$ near $1$; by Lemma 3.1, $\int\nabla g\cdot Y\,d\bar m=0$ for all $g$, $Y=\nabla\bar V\times\omega$. So $\bar m$ is invariant under the flow of the vector field $Y$, which is tangent to the level sets of $\bar V$, and on $\{\bar V=\mu\}$ has the length $|\nabla\bar V|\neq0$. On the closed curve $\gamma$ this flow is periodic with a single orbit; its only invariant probability measure is $\nu_\gamma=T^{-1}d\ell/|\nabla\bar V|$. The same holds for $-\gamma$, and $\nu_{-\gamma}=(-1)_*\nu_\gamma$ because $\bar V$ is even. So $\bar m=\alpha\nu_\gamma+(1-\alpha)\nu_{-\gamma}$. Since $\omega(x,-\xi)=-\omega(x,\xi)$, 4. gives $(-1)_*\bar m=\bar m$; as $\gamma\cap(-\gamma)=\emptyset$, $\alpha=\frac12$. The last statement follows because every subsequence of $(\varphi_j)$ has a further subsequence with a semiclassical measure (T5), which is $m_\mu$ by Proposition 4.5. $\square$

**Lemma 5.3 (projected density).** Let (g1) hold for $b=\bar V$ and $\mu$, and let $\omega_0\in C_{x_0}$, $\bar V(\omega_0)=\mu$, $\partial_\tau\bar V(\omega_0)\neq0$; $\xi_0=\omega_0\times x_0$. Near $(x_0,\xi_0)$, $\Lambda_\mu$ is the graph of a smooth covector field $x\mapsto\xi(x)$, and the part of $m_\mu$ on this sheet projects to the measure $\rho\,d\sigma$ with
$$\rho(x)=\frac{1}{4\pi T}\cdot\frac1{|\partial_\tau\bar V(\omega(x))|},\qquad\omega(x)=x\times\xi(x).$$

*Proof.* The graph property: at fixed $x$ let $\xi$ rotate in $T_x^*$; then $\omega=x\times\hat\xi$ runs through $C_x$ with unit speed, so $\bar V\circ\omega$ has the angular derivative $\pm\partial_\tau\bar V(\omega_0)\neq0$; use the implicit function theorem. Parametrize $\Lambda_\mu$ near $(x_0,\xi_0)$ by $(s,r)\mapsto G_s(z_{\omega(r)})$, where $r\mapsto\omega(r)$ solves $\dot\omega=Y(\omega)$, so $dr=d\ell/|\nabla\bar V|$ and $m_\mu=\frac1{4\pi T}ds\,dr$. Let $x(s,r)$ be the projection. $\partial_sx=\xi$ is a unit vector orthogonal to $\omega(r)$. Differentiating $x\cdot\omega(r)=0$ gives $\omega\cdot\partial_rx=-x\cdot\dot\omega$. As $(\xi,\omega)$ is an orthonormal basis of $T_x\mathbb S^2$, the Jacobian is $|\omega\cdot\partial_rx|=|x\cdot(\nabla\bar V\times\omega)|=|\nabla\bar V\cdot(\omega\times x)|=|\partial_\tau\bar V(\omega)|$. $\square$

---

## 6. Eigenfunctions near points of $K$: two waves with smooth amplitudes

In this section $(\bar V,J,K)$ satisfies (g1), (g2); $\mu_j\in J$, $\mu_j\to\mu$ (so $\mu\in J$), $\varphi_j$ are real eigenfunctions as in Proposition 4.5, and $x_0\in K$. Write $p=|\xi|$ and $q=\bar V\circ\omega$ on $T^*\mathbb S^2\setminus0$.

**Lemma 6.1.** There are $r_0\in(0,\frac14)$, an open disc $\mathcal O_1\ni x_0$ in a chart, and disjoint open sets $N_1,N_2,N_{-1},N_{-2}\subset T^*\mathcal O_1\setminus0$, $N_{-i}=\{(x,-\xi):(x,\xi)\in N_i\}$, such that
$$N_1\cup N_2\cup N_{-1}\cup N_{-2}=\{(x,\xi):x\in\mathcal O_1,\ |p-1|<r_0,\ |q-\mu|<r_0\},$$
and $(x,\xi)\mapsto(x,p,q)$ is a diffeomorphism of each $N_i$ onto $\mathcal O_1\times(1-r_0,1+r_0)\times(\mu-r_0,\mu+r_0)$ (smooth up to the closure). For $|\mu'-\mu|<r_0$ let $\xi_i(x;\mu')$ be the point of $N_i$ over $x$ with $p=1$, $q=\mu'$. Then $\xi_i(\cdot;\mu')=d_xS_i(\cdot;\mu')$ with a real function $S_i\in C^\infty(\mathcal O_1\times(\mu-r_0,\mu+r_0))$.

*Proof.* Take a smooth orthonormal frame $(e_1(x),e_2(x))$ near $x_0$ and polar coordinates $\xi=p(\cos\theta\,e_1+\sin\theta\,e_2)$. Then $q=v(x,\theta)$ is smooth, $v(x,\theta+\pi)=v(x,\theta)$, and by (g2) $v(x_0,\cdot)=\mu$ at exactly four points $\theta_1,\theta_2,\theta_1+\pi,\theta_2+\pi$ (mod $2\pi$), where $\partial_\theta v\neq0$. By compactness, for small $r_0$ and $\mathcal O_1$ the set $\{\theta:|v(x,\theta)-\mu|<r_0\}$ consists, for every $x\in\mathcal O_1$, of four intervals around these points, on each of which $v(x,\cdot)$ is a diffeomorphism onto $(\mu-r_0,\mu+r_0)$. This gives the sets $N_{\pm i}$. By Lemma 3.1, $\{p,q\}=0$; $dp,dq$ are linearly independent on $N_i$; so the surface $\{p=1,q=\mu'\}\cap N_i$ has the tangent space spanned by $H_p,H_q$ and is Lagrangian. A covector field whose graph is Lagrangian is closed, so on the disc $\mathcal O_1$ it is exact; normalize $S_i(x_0;\mu')=0$. $\square$

**Proposition 6.2 (regularity of the amplitudes).** Let $i\in\{\pm1,\pm2\}$ and $B\in\Psi^{\rm comp}_\hbar(\mathbb S^2)$ with $WF_\hbar(B)$ a compact subset of $N_i$, and with Schwartz kernel supported in a compact subset of $\mathcal O_1\times\mathcal O_1$. Put $a_j=e^{-iS_i(\cdot;\mu_j)/\hbar_j}B\varphi_j\in C_c^\infty(\mathcal O_1)$. In the coordinates of the chart, $\|\partial^\alpha a_j\|_{L^2}\le C$ for $|\alpha|\le6$ and all large $j$.

*Proof.* We omit $j$ in $\hbar_j$. Let $\psi_1\in C_c^\infty(\mathcal O_1)$, $\psi_1=1$ near the projection of the support of the kernels in question, and let $L_k=\psi_1\circ(\hbar D_{x_k}-\partial_{x_k}S_i(x;\mu_j))\circ\psi_1\in\Psi^1_\hbar$, $D=-i\partial$, $k=1,2$. For $u\in C_c^\infty$ supported where $\psi_1=1$, $e^{-iS_i/\hbar}(\hbar D_{x_k}-\partial_kS_i)u=\hbar D_{x_k}(e^{-iS_i/\hbar}u)$. So it is enough to show:

> $(*)_l$ For every $B$ as in the proposition and all $k_1,\dots,k_l\in\{1,2\}$: $\|L_{k_1}\cdots L_{k_l}B\varphi_j\|_{L^2}=O(\hbar^l)$, $0\le l\le6$.

$(*)_0$ is clear. The function $\xi_k-\partial_kS_i(x;\mu_j)$ on $N_i$, written in the coordinates $(x,p,q)$, is smooth and vanishes for $(p,q)=(1,\mu_j)$. By Taylor's formula along the segment from $(1,\mu_j)$ to $(p,q)$ (the image of $N_i$ is a product with convex factors), for $|\mu_j-\mu|<r_0$,
$$\xi_k-\partial_kS_i(x;\mu_j)=(p-1)\,g_k+(q-\mu_j)\,g'_k\qquad\text{on }N_i,$$
with $g_k,g_k'$ smooth on $N_i$, bounded with all derivatives on compact subsets, uniformly in $j$. Let $b=\sigma_\hbar(B)$ and $C_k=\mathrm{Op}_\hbar(bg_k/(p+1))$, $C_k'=\mathrm{Op}_\hbar(bg_k')$, both in $\Psi^{\rm comp}_\hbar$ with wave front set in $\operatorname{supp}b\subset WF_\hbar(B)$. Since $\sigma_\hbar(P_1)=p^2-1$ and $\sigma_\hbar(Q)=q-\mu_j$ on $N_i$ (here $Q=Q_{\hbar_j,\mu_j}$), the operator $L_kB-C_kP_1-C_k'Q$ has principal symbol $0$; by (T1) and (T3) it equals $\hbar E_k$ with $E_k\in\Psi_\hbar^{\rm comp}$, $WF_\hbar(E_k)\subset WF_\hbar(B)$. By $P_1\varphi_j=0$ and Lemma 4.4,
$$L_kB\varphi_j=\hbar E_k\varphi_j+C_k'(Q\varphi_j),\qquad\|Q\varphi_j\|_{L^2}=O(\hbar^6).$$
Suppose $(*)_{l-1}$, $l\le6$. Then $L_{k_1}\cdots L_{k_l}B\varphi_j=\hbar L_{k_1}\cdots L_{k_{l-1}}E_{k_l}\varphi_j+L_{k_1}\cdots L_{k_{l-1}}C'_{k_l}(Q\varphi_j)$. The first term is $O(\hbar\cdot\hbar^{l-1})$ by $(*)_{l-1}$ (cut off the kernel of $E_{k_l}$, which changes it by $O(\hbar^\infty)$). In the second, $L_{k_1}\cdots L_{k_{l-1}}C'_{k_l}\in\Psi^{\rm comp}_\hbar$ is bounded on $L^2$, so it is $O(\hbar^6)$. This proves $(*)_l$. $\square$

**Corollary 6.3.** There is an open disc $\mathcal O\ni x_0$, $\bar{\mathcal O}\subset\mathcal O_1$, and there are complex functions $a_{1,j},a_{2,j}\in C^\infty(\bar{\mathcal O})$, bounded in $C^2(\bar{\mathcal O})$ uniformly in $j$, such that on $\mathcal O$, with $S_i=S_i(\cdot;\mu_j)$,
$$\varphi_j=2\,\mathrm{Re}\big(e^{iS_1/\hbar_j}a_{1,j}+e^{iS_2/\hbar_j}a_{2,j}\big)+r_j,\qquad\max_{|\alpha|\le2}\sup_{\mathcal O}|(\hbar_j\partial)^\alpha r_j|=O(\hbar_j),\tag{6.1}$$
$$|a_{i,j}|^2\to\rho_i\ \text{uniformly on }\mathcal O,\qquad\rho_i(x)=\frac1{4\pi T}\frac1{|\partial_\tau\bar V(\omega_i(x))|},\quad \omega_i(x)=x\times\xi_i(x;\mu).\tag{6.2}$$

*Proof.* Choose a disc $\mathcal O$ with $\bar{\mathcal O}\subset\mathcal O_1$, $\psi_1\in C_c^\infty(\mathcal O_1)$ real with $\psi_1=1$ near $\bar{\mathcal O}$, and real $b_i\in C_c^\infty(N_i)$, $i=1,2$, with $b_i=1$ on $\{(x,\xi)\in N_i:x\in\operatorname{supp}\psi_2,|p-1|\le\frac{r_0}2,|q-\mu|\le\frac{r_0}2\}$, where $\psi_2\in C_c^\infty(\{\psi_1=1\}^\circ)$ is $1$ on $\bar{\mathcal O}$; $b_{-i}(x,\xi)=b_i(x,-\xi)$. Let $B_i=\psi_1\mathrm{Op}_\hbar(b_i)\psi_1$, $\mathrm{Op}_\hbar$ the standard quantization in the chart. By (T7), $B_{-i}\varphi_j=\overline{B_i\varphi_j}$. Put $a_{i,j}=e^{-iS_i/\hbar_j}B_i\varphi_j$, $i=1,2$. By Proposition 6.2 they are bounded in $H^6$ with supports in a fixed compact set, hence bounded in $C^2$ and relatively compact in $C^2$ (Sobolev embedding in dimension $2$).

*Remainder.* $\mathcal R=\psi_2(I-\sum_{\pm i}B_{\pm i})\in\Psi^0_\hbar$, and $r_j=\mathcal R\varphi_j$ on $\mathcal O$. By the choice of $b_i$ and Lemma 6.1, $WF_\hbar(\mathcal R)\subset\{|p-1|\ge\frac{r_0}2\}\cup\{|q-\mu|\ge\frac{r_0}2\}\cup\partial\bar T^*\mathbb S^2$. Let $\mathcal Y=y(-\hbar^2\Delta)$ with $y\in C_c^\infty$, $y(p^2)=1$ for $|p-1|\le\frac{r_0}4$ and $y(p^2)=0$ for $|p-1|\ge\frac{r_0}3$. $WF_\hbar(\mathcal R(I-\mathcal Y))\subset\mathrm{ell}_\hbar(P_1)$, so $\mathcal R(I-\mathcal Y)\varphi_j=O(\hbar^\infty)$ in every $H^s_\hbar$ by (T4). $WF_\hbar(\mathcal R\mathcal Y)$ is a compact subset of $\{|p-1|\le\frac{r_0}3,|q-\mu|\ge\frac{r_0}2\}$, where $|\sigma_\hbar(Q)|=|q-\mu_j|\ge\frac{r_0}4$ for large $j$; by (T4), $\mathcal R\mathcal Y=C''Q+O(\hbar^\infty)$, $C''\in\Psi^{\rm comp}_\hbar$, and $\mathcal R\mathcal Y\varphi_j=C''(Q\varphi_j)+O(\hbar^\infty)=O(\hbar^6)$ in every $H^s_\hbar$. The Sobolev inequality $\sup|(\hbar\partial)^\alpha u|\le C\hbar^{-1}\|u\|_{H^4_\hbar}$, $|\alpha|\le2$, gives (6.1).

*Amplitudes.* By Lemma 5.2 $(\varphi_j)$ has the semiclassical measure $m_\mu$. For $\psi\in C_c^\infty(\mathcal O)$, $\int\psi|a_{i,j}|^2d\sigma=\langle B_i^*\psi B_i\varphi_j,\varphi_j\rangle\to\int\psi\,b_i^2\psi_1^4\,dm_\mu=\int\psi\rho_i\,d\sigma$, because on $\Lambda_\mu$ over $\operatorname{supp}\psi$ the function $b_i$ is $1$ on the sheet in $N_i$ and $0$ on the three others, and by Lemma 5.3. Since $(|a_{i,j}|^2)_j$ is relatively compact in $C^0(\bar{\mathcal O})$, (6.2) follows. $\square$

---

## 7. Counting nodal domains

**Lemma 7.1 (the zero set is transversal to a fixed direction field).** In addition to the assumptions of Section 6 let (g3) hold, and let $\rho_1(x_0)>\rho_2(x_0)$ (otherwise exchange the indices). There are an open disc $\mathcal O'\ni x_0$, a smooth unit vector field $e$ on $\mathcal O'$, constants $c,C>0$ and $j_0$ such that for $j\ge j_0$ and $x\in\mathcal O'$
$$|\varphi_j|+|\hbar_j\nabla\varphi_j|+|\hbar_j^2\nabla^2\varphi_j|\le C;\qquad \varphi_j(x)=0\ \Rightarrow\ |\hbar_j\partial_e\varphi_j(x)|\ge c .$$

*Proof.* Choose $\mathcal O'$ with $\bar{\mathcal O'}\subset\mathcal O$ and $\rho_1-\rho_2\ge c_0>0$ on $\mathcal O'$, and let $e(x)$ be a smooth unit vector field orthogonal to $\xi_2(x;\mu)$. The first estimate follows from (6.1) and the $C^2$-bounds for $a_{i,j}$, $S_i$. Since $\omega_1(x)\neq\pm\omega_2(x)$, $\xi_1(x;\mu)$ and $\xi_2(x;\mu)$ are linearly independent and $|\xi_1(x;\mu)\cdot e(x)|\ge c_1>0$ on $\mathcal O'$. Put $z_i=e^{iS_i/\hbar_j}a_{i,j}$. By (6.1), $\varphi_j=2\mathrm{Re}(z_1+z_2)+O(\hbar_j)$ and
$$\hbar_j\partial_e\varphi_j=2\,\mathrm{Re}\big(i(\partial_eS_1)z_1+i(\partial_eS_2)z_2\big)+O(\hbar_j)=-2(\xi_1(x;\mu)\cdot e)\,\mathrm{Im}\,z_1+o(1),$$
because $\partial_eS_i(x;\mu_j)=\xi_i(x;\mu_j)\cdot e\to\xi_i(x;\mu)\cdot e$ uniformly, which is $0$ for $i=2$. If $\varphi_j(x)=0$, then $|\mathrm{Re}\,z_1|\le|z_2|+O(\hbar_j)$, so $(\mathrm{Im}\,z_1)^2\ge|z_1|^2-(|z_2|+O(\hbar_j))^2=\rho_1-\rho_2+o(1)\ge c_0/2$ for large $j$. $\square$

**Lemma 7.2 (count on a transversal segment).** Let $\mathcal O',e,c,C,j_0$ be as in Lemma 7.1 and $x_1\in\mathcal O'$. There are a neighbourhood $\mathcal D$ of $x_1$ and $C'$ such that for $j\ge j_0$ at most $C'/\hbar_j$ nodal domains of $\varphi_j$ meet $\mathcal D$.

*Proof.* Let $(u,v)\in[-r,r]^2$ be coordinates near $x_1=(0,0)$ with $\partial_v=e$ (flow of $e$ from a transversal curve), with image in $\mathcal O'$. With a constant $C_1$ depending on $C$ and the coordinates, $|\hbar\partial_u\varphi|,|\hbar\partial_v\varphi|,|\hbar^2\partial_v^2\varphi|\le C_1$ there ($\hbar=\hbar_j$, $\varphi=\varphi_j$), and $|\hbar\partial_v\varphi|\ge c$ at the zeros. Let $L=\max(1,C_1/c)$, $r_1=r/(16L)$, $\mathcal D=\{|u|<r_1,|v|<\frac r4\}$ and $I=\{(r_1,v):|v|\le r\}$.

(a) *Zero curves.* Through a zero $(u_0,z)$ passes a $C^1$ curve $v=g(u)$ of zeros with $|g'|=|\partial_u\varphi/\partial_v\varphi|\le L$. If $|u_0|\le r_1$ and $|z|<\frac r2$, it extends over $|u|\le r_1$, with $|g(u)-z|\le2Lr_1=\frac r8$, so $|g|<\frac{5r}8$.

(b) *Every nodal domain $\Omega$ that meets $\mathcal D$ meets $I$.* Let $(u_0,v_0)\in\Omega\cap\mathcal D$. Case 1: $\varphi(u_0,\cdot)$ has a zero at distance less than $\frac r4$ from $v_0$. Let $z$ be the nearest one, say $z<v_0$ (the other case is the same with the reflected coordinate $v$). Then $|z|<\frac r2$; let $g$ be the zero curve from (a). For $0<s<\min(c\hbar/C_1,\frac r8)$ we have $\varphi(u,g(u)+s)\neq0$ for all $|u|\le r_1$, since $|\partial_v\varphi|\ge c/\hbar$ at $s=0$ and $|\partial_v^2\varphi|\le C_1/\hbar^2$. If also $z+s<v_0$, the path from $(u_0,v_0)$ vertically to $(u_0,z+s)$ and then along $(u,g(u)+s)$ to $(r_1,g(r_1)+s)\in I$ avoids the zero set, so it lies in $\Omega$. Case 2: no such zero. Then the horizontal segment from $(u_0,v_0)$ to $(r_1,v_0)\in I$ contains no zero: a zero $(u_1,v_0)$ would give, by (a), a zero $(u_0,g(u_0))$ with $|g(u_0)-v_0|\le\frac r8$. So the segment lies in $\Omega$.

(c) *Count.* Two consecutive zeros $v'<v''$ of $\varphi(r_1,\cdot)$ on $[-r,r]$ have derivatives of opposite sign, both of modulus $\ge c/\hbar$, so $2c/\hbar\le(v''-v')C_1/\hbar^2$. Hence $\varphi$ has at most $rC_1/(c\hbar)+1$ zeros on $I$, and $I\cap\{\varphi\neq0\}$ has at most $rC_1/(c\hbar)+2$ components. Each component lies in one nodal domain, and by (b) every nodal domain that meets $\mathcal D$ contains at least one of them. $\square$

**Lemma 7.3 (area).** Let $V$ be real and smooth, $\varphi$ a real eigenfunction of $-\Delta+V$ with eigenvalue $\lambda$, and $\Lambda=\lambda+\|V\|_\infty>0$. A nodal domain $\Omega$ of $\varphi$ with $\sigma(\Omega)\le2\pi$ has $\sigma(\Omega)\ge\pi/(2\Lambda)$.

*Proof.* Let $\varphi>0$ on $\Omega$. Since $\sigma(\Omega)\le2\pi$, $\Omega\neq\mathbb S^2$ and $\varphi=0$ on $\partial\Omega\ne\emptyset$. For $t>0$ the function $(\varphi-t)_+1_\Omega$ is Lipschitz with compact support in $\Omega$, so $\int_{\Omega\cap\{\varphi>t\}}|\nabla\varphi|^2=\int_\Omega(\lambda-V)\varphi(\varphi-t)_+\le\Lambda\int_\Omega\varphi^2$. Let $t\downarrow0$: $\int_\Omega|\nabla\varphi|^2\le\Lambda\int_\Omega\varphi^2$. For almost every $t>0$, $\Omega_t=\{x\in\Omega:\varphi^2>t\}$ has a smooth compact boundary in $\Omega$, and by (T8), as $\sigma(\Omega_t)\le2\pi$, $\mathrm{length}(\partial\Omega_t)\ge(2\pi\sigma(\Omega_t))^{1/2}\ge(2\pi/\sigma(\Omega))^{1/2}\sigma(\Omega_t)$. By the coarea formula
$$\Big(\frac{2\pi}{\sigma(\Omega)}\Big)^{1/2}\int_\Omega\varphi^2=\Big(\frac{2\pi}{\sigma(\Omega)}\Big)^{1/2}\int_0^\infty\sigma(\Omega_t)dt\le\int_\Omega|\nabla(\varphi^2)|\le2\|\varphi\|_{L^2(\Omega)}\|\nabla\varphi\|_{L^2(\Omega)}\le2\Lambda^{1/2}\int_\Omega\varphi^2 .\qquad\square$$

**Theorem A.** Let $V\in C^\infty(\mathbb S^2)$ be real and let $(\bar V,J,K)$ be good. Then
$$\limsup_{n\to\infty}\ \sup\Big\{\frac{D(\varphi)}{n^2}:\ \varphi\not\equiv0\text{ a real eigenfunction of }-\Delta+V\text{ in the $n$-th cluster with shift }\mu\in J\Big\}\le\frac2\pi\,\sigma(\mathbb S^2\setminus K).$$
(The supremum over the empty set is $0$.)

*Proof.* Take $n_j\to\infty$ and real eigenfunctions $\varphi_j$, $\|\varphi_j\|=1$, with shifts $\mu_j\in J$ such that $D(\varphi_j)/n_j^2$ tends to the left side. Pass to a subsequence with $\mu_j\to\mu\in J$. Every $x_1\in K$ has a neighbourhood $\mathcal D$ as in Lemma 7.2 (apply Lemmas 7.1, 7.2 with $x_0=x_1$); finitely many of them cover $K$, so at most $C_K/\hbar_j=O(n_j)$ nodal domains meet $K$. The others are disjoint subsets of $\mathbb S^2\setminus K$; at most one of them has area larger than $2\pi$, and by Lemma 7.3 the number of the rest is at most $\frac2\pi(n_j(n_j+1)+2\|V\|_\infty)\,\sigma(\mathbb S^2\setminus K)$. Divide by $n_j^2$. $\square$

*Remark (degenerate nodal sets).* No assumption is made that $0$ is a regular value. In $K$ this follows from Lemma 7.1 for large $n$; outside $K$ only the areas of the nodal domains are used. Multiple eigenvalues are no problem either: the statements hold for every real eigenfunction. *Uniformity in the energy* is contained in the compactness argument: $\mu_j$ may vary in $J$, and $Q$, $S_i$, $N_i$ depend smoothly on $\mu_j$.

---

## 8. The number of eigenvalues; explicit potentials; proof of Theorem 1

**Lemma 8.1 (distribution of the shifts; A. Weinstein, Duke Math. J. 44 (1977) 883–892).** Let $V\in C^\infty(\mathbb S^2)$ be real, $\mu_{n,1},\dots,\mu_{n,2n+1}$ the shifts of the $n$-th cluster, and $J$ a compact interval with $\sigma\{\bar V=\mu\}=0$ for its endpoints. Then $\frac1{2n+1}\#\{k:\mu_{n,k}\in J\}\to\frac1{4\pi}\sigma\{\bar V\in J\}$.

*Proof.* (We include a proof, because it needs only Section 4.) Let $\varphi_{n,k}$ be an orthonormal eigenbasis of the $n$-th cluster, $f$ a polynomial, $F=f(V_{\rm av})$, $\|F\|\le\max_{|t|\le\|V\|_\infty}|f(t)|$. By (4.2), $F\varphi_{n,k}=f(\mu_{n,k})\varphi_{n,k}+O(\hbar)$ uniformly in $k$, so $\sum_kf(\mu_{n,k})=\sum_k\langle F\varphi_{n,k},\varphi_{n,k}\rangle+O(1)$. Let $\Pi_n$ be the orthogonal projection onto $\mathcal H_n$. By Lemma 4.1(i), and since $|A-\hbar^{-1}|\ge1$ on $\mathcal H_n^\perp$, $\|(I-\Pi_n)\varphi_{n,k}\|\le2\|V\|_\infty\hbar$. So $\sum_kf(\mu_{n,k})=\mathrm{tr}(FT_n)+O(1)$ with $T_nu=\sum_k\langle u,\Pi_n\varphi_{n,k}\rangle\Pi_n\varphi_{n,k}$ on $\mathcal H_n$. Here $0\le T_n\le I$ (it is $\Pi_n$ times the projection onto the cluster times $\Pi_n$) and $\mathrm{tr}\,T_n=\sum_k\|\Pi_n\varphi_{n,k}\|^2=2n+1-O(\hbar)$, so $|\mathrm{tr}(F(\Pi_n-T_n))|\le\|F\|\,\mathrm{tr}(\Pi_n-T_n)=O(\hbar)$ (note that $F$ commutes with $\Pi_n$). Thus $\sum_kf(\mu_{n,k})=\mathrm{tr}(\Pi_nF)+O(1)$.

Let $Y_n\in\mathcal H_n$ be the normalized multiple of $(x_1+ix_2)^n$. $SO(3)$ acts irreducibly on the complex space $\mathcal H_n$, so by Schur's lemma $\frac1{2n+1}\mathrm{tr}(\Pi_nF)=\int_{SO(3)}\langle F\,gY_n,gY_n\rangle dg$, $gY=Y\circ g^{-1}$. The sequence $gY_n$ has the semiclassical measure $m_g=$ uniform measure on the orbit $\{|\xi|=1,\omega=ge_3\}$: every semiclassical measure of $Y_n$ is a $G_s$-invariant probability measure on $\{|\xi|=1\}$ (Proposition 4.5, items 1 and 2, for $V=0$), and $(\hbar D_\phi-1)Y_n=O(\hbar)$, where $D_\phi=\frac1i\partial_\phi$ is the rotation derivative about $e_3$, $\sigma_\hbar(\hbar D_\phi)=e_3\cdot(x\times\xi)$, so it lives on $\{\omega_3=1\}$; the general case follows by rotation. By Lemma 4.3, $F\mathcal X_0=F_\flat+O(\hbar)$, $F_\flat\in\Psi^{\rm comp}_\hbar$ with principal symbol $f(\bar V\circ\omega)$ near $\{|\xi|=1\}$. So $\langle FgY_n,gY_n\rangle\to f(\bar V(ge_3))$ for every $g$, and by dominated convergence $\frac1{2n+1}\sum_kf(\mu_{n,k})\to\int f(\bar V(ge_3))dg=\frac1{4\pi}\int f(\bar V)d\sigma$. All measures live on $[-\|V\|_\infty,\|V\|_\infty]$, so this is weak convergence, and the claim follows since the limit measure has no mass at the endpoints of $J$. $\square$

**Lemma 8.2 (stability).** Let $(b_0,J,K)$ be good. There is $\eta>0$ such that $(b,J,K)$ is good for every real even $b\in C^\infty(\mathbb S^2)$ with $\|b-b_0\|_{C^1}<\eta$. If only (g1), (g2) hold for $(b_0,J,K)$, then (g1), (g2) hold for these $b$. If $(b,J,K)$ is good and $t>0$, then $(tb,tJ,K)$ is good.

*Proof.* The last statement is clear. (g1): choose a compact interval $J^+$ with $J\subset\mathrm{int}\,J^+$ and $\nabla b_0\neq0$ on $\{b_0\in J^+\}$. Following the flow of $\nabla b_0/|\nabla b_0|^2$ from $\{b_0=\mu_0\}=\gamma\cup(-\gamma)$, $\mu_0\in J$, we get $\{b_0\in J^+\}=\mathcal A\cup(-\mathcal A)$, disjoint, and curves $t\mapsto c_\theta(t)\in\mathcal A$, $t\in J^+$, $\theta\in\gamma$, with $b_0(c_\theta(t))=t$, which cover $\mathcal A$ simply. (Every point of $\{b_0\in J^+\}$ is reached, since the flow is defined as long as $b_0\in J^+$.) If $\|b-b_0\|_{C^1}$ is small, $\frac d{dt}b(c_\theta(t))\ge\frac12$, $\{b=\mu\}\subset\{b_0\in J^+\}$ for $\mu\in J$, and $b(c_\theta(\cdot))-\mu$ changes sign on $J^+$. So $\{b=\mu\}\cap\mathcal A$ is the image of $\gamma$ under a continuous injective map, a connected closed curve on which $\nabla b\ne0$, and $\{b=\mu\}\cap(-\mathcal A)$ is its antipodal image.
(g2): for $x\in K$ parametrize $C_x$ by arc length $\theta$. By (g2) and compactness of $K\times J$ there are $\eta_1,c>0$ such that $|\partial_\theta b_0|\ge c$ at all points of $C_x$ with $|b_0-\mu|\le\eta_1$, $x\in K,\mu\in J$. For fixed $(x,\mu)$ the set $\{|b_0-\mu|<\eta_1\}\cap C_x$ consists of open arcs on which $b_0-\mu$ is strictly monotone from $\mp\eta_1$ to $\pm\eta_1$, so each contains one zero of $b_0-\mu$: there are four arcs. If $\|b-b_0\|_{C^1}<\min(\eta_1/2,c/2)$, then $b-\mu$ has no zero outside the arcs, is strictly monotone on each arc and changes sign there: exactly four zeros, simple, and symmetric because $b$ is even. They are within $c^{-1}\|b-b_0\|_{C^0}$ of the zeros of $b_0-\mu$.
(g3): $\big||\partial_\tau b_0(\omega_1)|-|\partial_\tau b_0(\omega_2)|\big|$ is continuous and positive on $K\times J$, so bounded below; by the last sentence and $b_0\in C^2$, the corresponding quantity for $b$ differs from it by $O(\|b-b_0\|_{C^1})$. $\square$

**Lemma 8.3 (the explicit potentials).** Let $d_1<d_2<d_3$, $\mathsf D=\mathrm{diag}(d_1,d_2,d_3)$, $q_{\mathsf D}(x)=x\cdot\mathsf Dx$,
$$P(x)=d_1-2d_1x_1^2+x_1^2q_{\mathsf D}(x)-\tfrac12(\mathrm{tr}\,\mathsf D-q_{\mathsf D}(x))(1-x_1^2),\qquad \mathcal Z=\{x\in\mathbb S^2:x_1x_2x_3P(x)=0\}.$$
$\mathcal Z$ is closed and $\sigma(\mathcal Z)=0$. For every compact $K\subset\mathbb S^2\setminus\mathcal Z$ there are a compact interval $J$ of positive length and $\varepsilon_0>0$ such that $(\bar V_\varepsilon,J,K)$ is good for $0<|\varepsilon|<\varepsilon_0$.

*Proof.* *Average.* For an orthonormal basis $(u,v,\omega)$: $\frac1{2\pi}\int(u\cos s+v\sin s)(u\cos s+v\sin s)^Tds=\frac12(I-\omega\omega^T)$, and $x_1=u_1\cos s+v_1\sin s$ has amplitude $(u_1^2+v_1^2)^{1/2}=(1-\omega_1^2)^{1/2}$. So
$$\bar V_\varepsilon(\omega)=b_0(\omega)+\varepsilon w(\omega),\qquad b_0=\tfrac12(\mathrm{tr}\,\mathsf D-q_{\mathsf D}(\omega)),\quad w=\tfrac38(1-\omega_1^2)^2 .\tag{8.1}$$

*$\mathcal Z$.* $x_1x_2x_3P(x)$ is real-analytic on the connected surface $\mathbb S^2$ and not identically zero, because $P(e_2)=d_1-\frac12(d_1+d_3)\neq0$ and $x_1x_2x_3\not\equiv0$. So its zero set is closed and null.

*Restriction to great circles.* Let $x\in\mathbb S^2\setminus\mathcal Z$, and let $\kappa_1\le\kappa_2$ be the eigenvalues of the quadratic form $q_{\mathsf D}$ on the plane $x^\perp$, with orthonormal eigenvectors $u,v$, $v=x\times u$. So $\mathsf Du=\kappa_1u+c_1x$, $\mathsf Dv=\kappa_2v+c_2x$. Interlacing: $d_1\le\kappa_1\le d_2\le\kappa_2\le d_3$. (α) *$\kappa_1<d_2<\kappa_2$:* if $\kappa_i=d_2$ with eigenvector $y\in\{u,v\}$ and constant $c'\in\{c_1,c_2\}$, the second component of $\mathsf Dy=d_2y+c'x$ gives $c'x_2=0$, so $c'=0$, $y=\pm e_2$, and $y\perp x$ gives $x_2=0$, a contradiction. (β) *$u_1\neq0$, $v_1\neq0$:* if $y\in\{u,v\}$ has $y_1=0$, the first component of $\mathsf Dy=\kappa y+c'x$ gives $c'x_1=0$, so $c'=0$ and $y$ is an eigenvector of $\mathsf D$ orthogonal to $e_1$, $y=\pm e_2$ or $\pm e_3$, which gives $x_2=0$ or $x_3=0$. (γ) *$u_1^2\neq v_1^2$:* the vector $e_1'=e_1-x_1x\in x^\perp$ has the coordinates $(u_1,v_1)$ in the basis $(u,v)$; so $q_{\mathsf D}(e_1')=\kappa_1u_1^2+\kappa_2v_1^2$, and also $q_{\mathsf D}(e_1')=d_1-2d_1x_1^2+x_1^2q_{\mathsf D}(x)$; $u_1^2+v_1^2=1-x_1^2$; $\kappa_1+\kappa_2=\mathrm{tr}\,\mathsf D-q_{\mathsf D}(x)$. Hence
$$P(x)=\tfrac12(\kappa_1-\kappa_2)(u_1^2-v_1^2),\tag{8.2}$$
and $P(x)\neq0$.

On $C_x$ write $\omega=u\cos s+v\sin s$. Then $b_0=\mathsf A+\mathsf B\cos2s$ with $\mathsf A=\frac12\mathrm{tr}\,\mathsf D-\frac14(\kappa_1+\kappa_2)$, $\mathsf B=\frac14(\kappa_2-\kappa_1)>0$; its maximum on $C_x$ is $\frac12(\mathrm{tr}\,\mathsf D-\kappa_1)$, its minimum $\frac12(\mathrm{tr}\,\mathsf D-\kappa_2)$. Let $\beta_i=\frac12(\mathrm{tr}\,\mathsf D-d_i)$, $\beta_1>\beta_2>\beta_3$. By (α), $\min_{C_x}b_0<\beta_2<\max_{C_x}b_0\le\beta_1$.

*Choice of $J$.* By compactness of $K$ there is $\eta_1>0$ with $\max_{C_x}b_0\ge\beta_2+2\eta_1$ for all $x\in K$. Let $J=[\beta_2+\frac{\eta_1}2,\beta_2+\eta_1]\subset(\beta_2,\beta_1)$.

*(g1), (g2) for $\varepsilon=0$.* The critical points of $b_0$ on $\mathbb S^2$ are $\pm e_i$ with values $\beta_i$, so $\mu\in J$ is a regular value. With $q'=\mathrm{tr}\,\mathsf D-2\mu\in(d_1,d_2)$, $\{b_0=\mu\}$ is $\{q_{\mathsf D}(\omega)=q'\}=\{(q'-d_1)\omega_1^2=(d_2-q')\omega_2^2+(d_3-q')\omega_3^2\}$: the intersection of $\mathbb S^2$ with an elliptic cone around the $\omega_1$-axis, i.e. two disjoint antipodal closed curves in $\omega_1>0$ and $\omega_1<0$. For $x\in K$, $b_0=\mu$ on $C_x$ exactly for $s=\pm s_*$ mod $\pi$, where $\cos2s_*=(\mu-\mathsf A)/\mathsf B\in(-1,1)$, $s_*=s_*(x,\mu)\in(0,\frac\pi2)$, and $\partial_sb_0=\mp2\mathsf B\sin2s_*\neq0$. By Lemma 8.2, (g1) and (g2) hold for $\bar V_\varepsilon$ if $|\varepsilon|\le\varepsilon_1$.

*(g3).* Let $s_1,s_2$ be the solutions of $\bar V_\varepsilon=\mu$ on $C_x$ near $s_*$ and $-s_*$; they are smooth functions of $(x,\mu,\varepsilon)$ near $K\times J\times[-\varepsilon_1,\varepsilon_1]$ ($u,v$ are smooth in $x$ up to a common sign, because $\kappa_1<\kappa_2$; decrease $\varepsilon_1$ if necessary). At $s_1$ the derivative of $\bar V_\varepsilon$ in $s$ is negative, at $s_2$ positive, so $\big||\partial_\tau\bar V_\varepsilon(\omega_1)|-|\partial_\tau\bar V_\varepsilon(\omega_2)|\big|=|g|$ with $g(x,\mu,\varepsilon)=\bar V_\varepsilon'(s_1)+\bar V_\varepsilon'(s_2)$, $'=\partial_s$. We have $g(x,\mu,0)=0$. From $b_0(s_i)+\varepsilon w(s_i)=\mu$: $\partial_\varepsilon s_i=-w(s_i)/b_0'(s_i)$ at $\varepsilon=0$. With $b_0'(\pm s_*)=\mp2\mathsf B\sin2s_*$, $b_0''(\pm s_*)=-4\mathsf B\cos2s_*$,
$$\partial_\varepsilon g(x,\mu,0)=w'(s_*)+w'(-s_*)-2\cot(2s_*)\,[w(s_*)-w(-s_*)].$$
Only the odd part of $w|_{C_x}$ in $s$ contributes. As $w$ is an even polynomial of degree $4$, this part is $\beta\sin2s+q\sin4s$, and the expression equals $\beta[4\cos2s_*-4\cot(2s_*)\sin2s_*]+q[8\cos4s_*-4\cot(2s_*)\sin4s_*]=0+8q(2c^2-1-c^2)$, $c=\cos2s_*$. So
$$\partial_\varepsilon g(x,\mu,0)=-8\,q(x)\sin^2(2s_*(x,\mu)),\qquad q(x)=\tfrac3{16}u_1v_1(u_1^2-v_1^2),\tag{8.3}$$
where $q$ comes from $\frac38\omega_1^4=\frac38(u_1\cos s+v_1\sin s)^4$ with $\cos^3s\sin s=\frac14\sin2s+\frac18\sin4s$, $\cos s\sin^3s=\frac14\sin2s-\frac18\sin4s$. By (β), (γ), $q\neq0$ on $K$; so $|\partial_\varepsilon g(x,\mu,0)|\ge c_4>0$ on $K\times J$. Since $\partial_\varepsilon^2g$ is bounded on $K\times J\times[-\varepsilon_1,\varepsilon_1]$, $|g|\ge\frac12c_4|\varepsilon|>0$ for $0<|\varepsilon|<\varepsilon_0$. $\square$

**Proof of Theorem 1.** Order of choice: $d$ and $\delta$ are given. (1) Choose a compact $K\subset\mathbb S^2\setminus\mathcal Z$ with $\frac2\pi\sigma(\mathbb S^2\setminus K)\le\frac\delta2$, for instance $K=\{|x_1x_2x_3P(x)|\ge\eta_0\}$ with small $\eta_0$. (2) Lemma 8.3 gives $J$ and $\varepsilon_0$, which depend on $d,\delta$ only. (3) Fix $0<|\varepsilon|<\varepsilon_0$. By Lemma 8.2 and $\|\bar V-\bar V_\varepsilon\|_{C^1}\le C\|V-V_\varepsilon\|_{C^1}$ there is a $C^1$-neighbourhood, hence a $C^2$-neighbourhood, $\mathcal U$ of $V_\varepsilon$ in $C^\infty(\mathbb S^2;\mathbb R)$ such that $(\bar V,J,K)$ is good for $V\in\mathcal U$. (4) Let $J^-$ be a compact interval of positive length in the interior of $J$. $\{\bar V_\varepsilon\in\mathrm{int}\,J^-\}$ is open and not empty; make $\mathcal U$ smaller, so that $\{\bar V_\varepsilon\in J^-\}\subset\{\bar V\in J\}$ for $V\in\mathcal U$, and put $c=\frac1{8\pi}\sigma\{\bar V_\varepsilon\in J^-\}>0$.

Let $V\in\mathcal U$, $t>0$. $(t\bar V,tJ,K)$ is good, and $t\bar V$ is the average of $tV$. By Theorem A for the potential $tV$ and the interval $tJ$ there is $n_1$ such that $D(\varphi)\le\delta n^2$ for every real eigenfunction $\varphi\not\equiv0$ of $-\Delta+tV$ in a cluster $n\ge n_1$ with shift in $tJ$. The endpoints of $tJ$ are regular values of $t\bar V$ by (g1), so Lemma 8.1 applies: the proportion of shifts in $tJ$ tends to $\frac1{4\pi}\sigma\{t\bar V\in tJ\}=\frac1{4\pi}\sigma\{\bar V\in J\}\ge2c$, and is at least $c$ for $n\ge n_2$. Take $n_0=\max(n_1,n_2)$. $\square$

**Proof of Corollary 2.** For every real $\varphi\not\equiv0$, $\varphi$ an eigenfunction that changes sign, $N(\varphi)\le D(\varphi)-1$: near a zero of order $k$ the nodal set consists of $2k$ arcs ending there ($k\ge1$; S. Y. Cheng, Comment. Math. Helv. 51 (1976) 43–55), so $Z(\varphi)$ is a finite graph with all degrees even and at least $2$ (after inserting vertices on closed curves), hence with at least as many edges as vertices, and Euler's formula for a graph with $N$ components on $\mathbb S^2$ gives $D=1+N+(\#\text{edges}-\#\text{vertices})\ge1+N$. Fix $d_1<d_2<d_3$, $\delta=a/2$, and let $\mathcal V$ be the union, over $0<|\varepsilon|<\varepsilon_0$ and $t>0$, of the sets $t\,\mathcal U^\circ_\varepsilon$, $\mathcal U_\varepsilon^\circ$ an open $C^2$-ball around $V_\varepsilon$ contained in the neighbourhood of Theorem 1. $\mathcal V$ is open, not empty, and $t\mathcal V\subset\mathcal V$. Let $V=tV'\in\mathcal V$. For $n\ge n_0$ at least $c(2n+1)$ of the basis functions in the $n$-th cluster satisfy $N(\varphi_j)<D(\varphi_j)\le\frac a2n^2\le\frac{2a}3\lambda_j$ (for large $n$, as $\lambda_j\ge n(n+1)-\|V\|_\infty$). The clusters exhaust the spectrum in increasing order, the $n$-th one has $2n+1$ elements, so the lower density is at least $c$. $\square$

---

## 9. Remarks

**9.1 (metrics; not claimed).** The same mechanism should work for metrics close to the round one: near a triaxial ellipsoid the geodesic flow is close to an integrable, isoenergetically nondegenerate one, KAM tori fill all but a small part of phase space and carry quasimodes (Y. Colin de Verdière, Invent. Math. 43 (1977) 15–52; G. Popov, Ann. Henri Poincaré 1 (2000) 249–279), and for most of them the local form is again a sum of two plane waves with different amplitudes. To pass from quasimodes to eigenfunctions one needs a non-resonance argument, which I can only see for almost every member of a family, hence for generic metrics in an open set and along a sequence of energies. The uniform KAM estimates and this argument are not written out; so nothing is claimed for metrics.

**9.2 (no subsequence behaves like a random wave).** If $\bar V$ is not constant, the semiclassical measures of $-\Delta+V$ live on level sets $\{\bar V\circ\omega=\mu\}$ (Proposition 4.5; F. Macià, G. Rivière, CMP 345 (2016) 1019–1054), so none of them is the Liouville measure. This is why reading (ii) cannot be proved by local weak limits; it does not by itself give a statement about $N(\varphi)$.

**9.3 (genericity).** $\mathcal V$ is open and contains potentials arbitrarily close to $0$ in $C^\infty$. So a statement that holds for generic small $V$ (for a residual subset of a neighbourhood of $0$) must hold for some $V\in\mathcal V$; reading (ii) does not.

**9.4 (numerics, not used).** For $V=x_2^2+2x_3^2-2x_1^4$ and energies slightly above the saddle value of $\bar V$, the eigenfunctions of $\Pi_nV\Pi_n$ have $D/n^2=0.034$–$0.050$ for $n=40$ and $0.017$–$0.026$ for $n=80$ (60 grid points per $2\pi/n$), against about $0.06$ for random spherical harmonics. The channels at the avoided crossings are narrow for this potential, which is even in each coordinate, so counts at finite $n$ depend on the grid (at $n=160$ with 40 points: $0.027$–$0.034$, not resolved). For a random even quartic potential without symmetries the mean values were $0.012$, $0.0064$, $0.0032$ at $n=40,80,160$.

---

## 10. Match with the sheet (N092)

Verbatim source: "It is tempting to expect that Theorem 5.7 models what is happening when $M$ is the two-dimensional sphere $\mathbb S^2$ endowed with a generic Riemannian metric $g$ that is sufficiently close … to the constant one. Instead of perturbing the 'round metric' on the sphere $\mathbb S^2$, one can add a small potential $V$ to the Laplacian on the sphere. The question remains just as hard." Reading (ii) of the sheet: "Prove $N(\varphi_j)=(a+o(1))\lambda_j$ along a density-one subsequence of $j$", for $-\Delta+V$ with a small generic $V$ or for a generic metric.

- *Answered (negatively):* reading (ii) for "a small potential $V$": it fails for a non-empty open cone of potentials, in particular for generic members of it.
- *Not affected:* reading (i) (random combinations), where the sheet has positive results also for these $V$: a Gaussian combination of the cluster has $(a+o(1))\lambda$ components although a positive proportion of the individual eigenfunctions have far fewer. There is no contradiction, because the eigenbasis of a cluster is a special basis.
- *Open:* reading (ii) for metrics; reading (ii) for potentials outside $\mathcal V$ (for instance: does it fail for every $V$ with $\bar V$ non-constant?).

## 11. Novelty

Searches (21 December 2026): arXiv listings and API for nodal domain / nodal component / quantum ergodicity / perturbed sphere; web searches "eigenfunctions of Schrödinger operator on sphere averaged potential nodal domains", "nodal count of perturbed integrable systems", "KAM quasimodes nodal domains", "generic metric sphere individual eigenfunctions number of nodal domains"; MathOverflow; citing works of Macià–Rivière (27), Gomes (2) and Aiba–Suzuki (8). No theorem on the number of nodal domains of eigenfunctions of $-\Delta+V$ on $\mathbb S^2$, or of any near-integrable non-separable system, was found.
- *Known ingredients:* averaging and clusters (Weinstein 1977; Guillemin, Adv. Math. 42 (1981) 248–282; Colin de Verdière, Comment. Math. Helv. 54 (1979) 508–522; Colin de Verdière–Vũ Ngọc, Ann. Sci. ENS 36 (2003), Theorem 3.2); invariance of semiclassical measures under the averaged flow (Macià–Rivière 2016); regularity under operators characteristic on a Lagrangian manifold (standard).
- *Known heuristically:* that the number of nodal domains of non-separable near-integrable systems is much smaller than for chaotic ones (H. Aiba, T. Suzuki, Phys. Rev. E 72 (2005) 066214, numerics for a quartic oscillator; A. Monastra, U. Smilansky, S. Gnutzmann, J. Phys. A 36 (2003) 1845–1853).
- *New as far as we can tell:* Theorem A, Theorem 1 and Corollary 2, in particular the mechanism "two waves of different amplitude have no closed nodal curves" used to refute the random-wave count for individual eigenfunctions of small perturbations of $-\Delta$ on $\mathbb S^2$.

## 12. Steps an auditor should attack hardest

1. Lemma 4.1(iii) and Proposition 4.5(3): the order-$\hbar$ term in the averaged equation is not self-adjoint; the argument uses $R+R^*=(2\pi)^2(V_{\rm av}-\mu)G(V_{\rm av}-\mu)$.
2. Proposition 6.2: that $L_kB=C_kP_1+C'_kQ+\hbar E_k$ with $WF_\hbar(E_k)\subset WF_\hbar(B)$ and that six steps are allowed because $Q\varphi=O(\hbar^6)$.
3. Lemma 5.2: uniqueness of the measure (one curve up to the antipodal map, real eigenfunctions), and Lemma 5.3: the Jacobian.
4. Lemma 7.2(b): that every nodal domain which meets $\mathcal D$ reaches $I$.
5. Lemma 8.3: formula (8.3) and the claim that $\mathcal Z$ is a null set; the uniformity of $\varepsilon_0$ in $(x,\mu)\in K\times J$.
6. The order of the choices in the proof of Theorem 1 and the independence of $c$ of $t$.

## 13. Proposed sheet text (LaTeX, for N092)

```latex
\textbf{Reading (ii) fails for an open cone of small potentials.} For $d_1<d_2<d_3$ and real $\varepsilon$ let
$V_\varepsilon=d_1x_1^2+d_2x_2^2+d_3x_3^2+\varepsilon x_1^4$ on $\mathbb S^2$. For every $\delta>0$ there is $\varepsilon_0>0$ such that for
$0<|\varepsilon|<\varepsilon_0$ there are $c>0$ and a $C^2$-neighbourhood $\mathcal U$ of $V_\varepsilon$ with the following property: for all
$V\in\mathcal U$, $t>0$ and $n\ge n_0(V,t)$, at least $c(2n+1)$ of the $2n+1$ eigenvalues of $-\Delta+tV$ near $n(n+1)$ are such that every
real eigenfunction has at most $\delta n^2$ nodal domains. With $\delta=a/2$: for these arbitrarily small potentials the relation
$N(\varphi_j)=(a+o(1))\lambda_j$ fails along every subsequence of density one. Reading (i) is not affected; reading (ii) for perturbations of
the metric remains open.

\emph{Proof in brief.} Averaging over the closed geodesics shows that eigenfunctions with eigenvalue $n(n+1)+\mu$ are microlocally
concentrated on $\{\bar V=\mu\}$, $\bar V$ the mean of $V$ over great circles, and that near most points they are, on the scale $1/n$, sums of two
plane waves whose amplitudes are smooth and proportional to $|\partial_\tau\bar V|^{-1/2}$ at two points of the great circle dual to $x$.
For $\mu$ slightly above the saddle value of $\bar V$ this holds for all $x$ outside a set of small area. For a quadratic form the two
amplitudes are equal; the quartic term makes them different at almost every point. A sum $A_1\cos(\xi_1\cdot y+\theta_1)+A_2\cos(\xi_2\cdot y+\theta_2)$
with $A_1\ne A_2$ and linearly independent $\xi_1,\xi_2$ has no closed nodal curve, which leaves $O(n)$ nodal domains there; the remaining small area
carries at most $\frac2\pi\cdot\mathrm{area}\cdot n^2$ of them by the isoperimetric inequality.

\emph{Credit.} Averaging: Weinstein, Guillemin, Colin de Verdi\`ere; semiclassical measures: Maci\`a--Rivi\`ere. That nodal counts of nearly
integrable non-separable systems are small was observed numerically by Aiba and Suzuki. The theorem on nodal domains is new as far as we can tell.
```

Bibliography entries for the sheet (checked in Crossref on 21 December 2026): A. Weinstein, Duke Math. J. 44 (1977), 883–892; V. Guillemin, Adv. Math. 42 (1981), 248–282; Y. Colin de Verdière, Comment. Math. Helv. 54 (1979), 508–522; Y. Colin de Verdière, S. Vũ Ngọc, Ann. Sci. École Norm. Sup. (4) 36 (2003), 1–55, DOI 10.1016/S0012-9593(03)00002-8; F. Macià, G. Rivière, Comm. Math. Phys. 345 (2016), 1019–1054, DOI 10.1007/s00220-015-2504-8; H. Aiba, T. Suzuki, Phys. Rev. E 72 (2005), 066214, DOI 10.1103/PhysRevE.72.066214.

---

## Errata after the audit

Added on 21 December 2026, 22:45 PT, by the recorder. The theorems and the proofs are unchanged; the corrections concern credit, the reading of the question, one remark and one notation (hostile audit A, F1–F5). The text above is left as it was when it was audited.

- **E1 (credit; Sections 7, 11, 13).** That a sum of two non-parallel plane waves with different amplitudes has no closed nodal line is known: P. Kurlberg, I. Wigman, *Variation of the Nazarov–Sodin constant for random plane waves and arithmetic random waves*, Adv. Math. 330 (2018), 516–552, Lemma 6.1 and Figure 2 (they conclude that the Nazarov–Sodin constant of a spectral measure with four atoms is 0). In Section 11 replace "in particular the mechanism 'two waves of different amplitude have no closed nodal curves' used to refute the random-wave count" by "this known fact is used here for individual eigenfunctions".
- **E2 (the question; Section 10).** Later versions of the question by M. Sodin: *Lectures on random nodal portraits*, Proc. Sympos. Pure Math. 91 (2016), 395–422, §4.3, Question 8 (is limsup N(f_λ) = ∞ for generic metrics close to the round one, or for small potentials?); slides, Les Diablerets, February 2020 (joint work with F. Nazarov), Question 4: "Do they (or at least some portion of them) behave similarly to random spherical harmonics?". They confirm that individual eigenfunctions are meant. Corollary 2 does not decide the version "at least some portion of them", because c is only positive, and it does not decide Question 8.
- **E3 (Remark 9.4).** The counts given there are too low for eigenfunctions that are odd in a coordinate (exact crossings of nodal lines on the coordinate planes) and are not resolved at n = 160. Use the table in Section 4 of `audit_hostile_A.md`.
- **E4 (credit; Lemma 5.2, Remark 9.2).** Lemma 5.2 is, up to the weights ½, Proposition 4.2 of Macià–Rivière (Comm. Math. Phys. 345 (2016)). That paper proves the invariance under the averaged flow; that the measures of eigenfunctions are carried by level sets of the average follows from the averaging method (Weinstein, Guillemin) and is proved here in Proposition 4.5(1).
- **E5 (notation; Proposition 6.2, Corollary 6.3).** The letter ψ₁ is used for two different cut-offs. In Proposition 6.2 it must be equal to 1 near the supports of the kernels, so in the application near supp ψ₁ of Corollary 6.3.
- **Remark.** Only the C¹-distance of V to V_ε is used, so a C¹-neighbourhood is enough in Theorem 1 (Lemma 8.2; also blind reconstruction A, Theorem 1⁺, where moreover c depends on d₁, d₂, d₃, δ only).
