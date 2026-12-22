Curated by Paata Ivanisvili

# Blind reconstruction D (level 1): bases that are orthonormal on an interval and bounded inside it, for every finite set of frequencies

Work started at 01:52 PT, Tuesday 22 December 2026, from `blind_statements_D.md` alone. Disclosure in Section 9.

## 1. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem U | **PROVED** (true as stated, no extra hypothesis) | Sections 2–6 |
| Corollary | **PROVED** | Section 6 |

Outside standard linear algebra the proof uses one deep theorem, the Carleson–Hunt theorem for Fourier series in $L^2$, and the statement (Abs), for which a short proof is given in the Appendix.

**Idea.** $H(Z)$ is invariant under $D=-i\frac d{dx}$. In $L^2(J)$ the operator $D$ on $H(Z)$ differs from its adjoint only by two operators of rank one, which come from the end points. So simple corrections of $D$ are self-adjoint on $H(Z)$ and have exact orthonormal bases of eigenvectors $u_l$ with real eigenvalues $t_l$. The equation for $u_l$ is of first order: $e^{-it_lx}u_l$ is a constant plus partial Fourier integrals, at the frequency $t_l$, of the two reproducing kernels $e_0,e_T$ of the end points. An exact identity bounds $\int x|e_0|^2$ and $\int(T-x)|e_T|^2$ by $N$. Averaging over the two coupling constants turns the sum over the eigenvalues into an integral over $\mathbb R$, where the theorem of Carleson and Hunt applies.

## 2. The operator $D$ and an identity for $N$

**Reduction.** Both sides are invariant under translations: $x^re^{i\zeta x}$, $r<m(\zeta)$, span a translation invariant space. So let $J=(0,T)$, $H=H(Z)$ with the inner product $\langle f,g\rangle=\int_0^Tf\bar g$. The elements of $H$ are entire functions; they are linearly independent on $J$ if they are linearly independent on $\mathbb R$, so $\dim H=N$. Let $Df=-if'$. Since $D(x^re^{i\zeta x})=\zeta x^re^{i\zeta x}-ir\,x^{r-1}e^{i\zeta x}$, $D$ maps $H$ into $H$.

Let $e_0,e_T\in H$ represent the evaluations at the end points: $f(0)=\langle f,e_0\rangle$, $f(T)=\langle f,e_T\rangle$ for $f\in H$. They are not $0$. Put $P_0f=\langle f,e_0\rangle e_0$, $P_Tf=\langle f,e_T\rangle e_T$. Integration by parts gives $\langle Df,g\rangle-\langle f,Dg\rangle=-i\int_0^T(f\bar g)'=-i\bigl(f(T)\overline{g(T)}-f(0)\overline{g(0)}\bigr)$, that is,
$$D-D^*=i\,(P_0-P_T)\qquad\text{on }H .\tag{1}$$

**Lemma 1.** $\displaystyle\int_0^Tx\,|e_0(x)|^2dx+\int_0^T(T-x)\,|e_T(x)|^2dx=N .$

*Proof.* Let $f_1,\dots,f_N$ be an orthonormal basis of $H$, $K(x,y)=\sum_jf_j(x)\overline{f_j(y)}$ and $k(x)=K(x,x)$. An operator $B$ on $H$ has the kernel $B(x,y)=\sum_j(Bf_j)(x)\overline{f_j(y)}$; the kernel of $B^*$ is $\overline{B(y,x)}$, and that of $P_0$ is $e_0(x)\overline{e_0(y)}$. Since $f_j'=iDf_j$, $k'(x)=\sum_j\bigl(f_j'\bar f_j+f_j\bar f_j'\bigr)(x)=i\bigl(D(x,x)-\overline{D(x,x)}\bigr)$, and this is $i$ times the kernel of $D-D^*$ on the diagonal. By (1)
$$k'(x)=-|e_0(x)|^2+|e_T(x)|^2 .$$
Hence $N=\int_0^Tk=Tk(T)-\int_0^Txk'(x)dx=Tk(T)+\int_0^Tx|e_0|^2-\int_0^Tx|e_T|^2$. As $e_T=K(\cdot,T)$, $k(T)=e_T(T)=\|e_T\|^2=\int_0^T|e_T|^2$. $\square$

## 3. Orthonormal bases of eigenvectors

For real $\eta_1,\eta_2$ let
$$A_\eta=D-\tfrac i2(P_0-P_T)+\eta_1P_0+\eta_2P_T .$$
By (1), $D-\frac i2(P_0-P_T)=\frac12(D+D^*)$. So $A_\eta$ is self-adjoint on $H$. Let $u_1,\dots,u_N$ be an orthonormal basis of $H$ with $A_\eta u_l=t_lu_l$, $t_l\in\mathbb R$. It is orthonormal in $L^2(J)$.

Let $u=u_l$, $t=t_l$. Then $Du-tu=p\,e_0+q\,e_T$ with
$$p=\bigl(\tfrac i2-\eta_1\bigr)u(0),\qquad q=-\bigl(\tfrac i2+\eta_2\bigr)u(T),\tag{2}$$
that is, $(e^{-itx}u)'=i\,e^{-itx}(p\,e_0+q\,e_T)$. With
$$\alpha_t(x)=\int_x^Te^{-ity}e_0(y)\,dy,\qquad\beta_t(x)=\int_0^xe^{-ity}e_T(y)\,dy$$
it follows that $c:=e^{-itx}u(x)+ip\,\alpha_t(x)-iq\,\beta_t(x)$ does not depend on $x$.

Let $d(x)=\min(x,T-x)$ and
$$G_0(t)=\sup_{0<x<T}x\,|\alpha_t(x)|^2,\qquad G_T(t)=\sup_{0<x<T}(T-x)\,|\beta_t(x)|^2 .$$

**Lemma 2.** $\displaystyle\sup_{x\in J}d(x)|u(x)|^2\le9+21\,|p|^2G_0(t)+21\,|q|^2G_T(t).$

*Proof.* For $\frac T4<x<\frac{3T}4$ we have $|\alpha_t(x)|^2\le\frac4TG_0(t)$ and $|\beta_t(x)|^2\le\frac4TG_T(t)$. We take the mean of $|c|^2\le3(|u(x)|^2+|p|^2|\alpha_t(x)|^2+|q|^2|\beta_t(x)|^2)$ over this interval of length $\frac T2$. As $\|u\|=1$, $|c|^2\le\frac6T+\frac{12}T|p|^2G_0+\frac{12}T|q|^2G_T$. For every $x\in J$, $d(x)|u(x)|^2\le3\bigl(\frac T2|c|^2+|p|^2x|\alpha_t(x)|^2+|q|^2(T-x)|\beta_t(x)|^2\bigr)$, because $d(x)\le\min(\frac T2,x,T-x)$. $\square$

## 4. The maximal functions

**Theorem (Carleson–Hunt; $p=2$).** There is $C_H$ such that for all $f\in L^2(0,2\pi)$, $\bigl\|\sup_n|S_nf|\bigr\|_{L^2}\le C_H\|f\|_{L^2}$, where $S_nf(t)=\sum_{|j|\le n}\hat f(j)e^{ijt}$. (L. Carleson, Acta Math. 116 (1966); R. A. Hunt, 1968.)

**Lemma 3.** *There is an absolute constant $C_1$ such that for every bounded piecewise continuous $g$ on $[0,T]$ and $g^*(t)=\sup_{0\le x\le T}\bigl|\int_x^Tg(y)e^{-ity}dy\bigr|$ we have $\int_{\mathbb R}g^*(t)^2dt\le C_1\int_0^T|g|^2$.*

*Proof.* Let $c_0,\dots,c_M\in\mathbb C$ and $f(t)=\sum_{j=0}^Mc_je^{-ijt}$. The function $e^{iMt}f$ has only the frequencies $M-j\in[0,M]$, and $\sum_{j=m}^Mc_je^{-ijt}=e^{-iMt}S_{M-m}(e^{iMt}f)(t)$. So by the theorem $\int_{-\pi}^\pi\max_{0\le m\le M}\bigl|\sum_{j=m}^Mc_je^{-ijt}\bigr|^2dt\le2\pi C_H^2\sum|c_j|^2$. Take $\epsilon=T/M$, $c_j=\epsilon g(j\epsilon)$ and $t=\epsilon s$:
$$\int_{-\pi/\epsilon}^{\pi/\epsilon}\max_m\Bigl|\sum_{j=m}^M\epsilon\,g(j\epsilon)e^{-ij\epsilon s}\Bigr|^2ds\le2\pi C_H^2\,\epsilon\sum_{j=0}^M|g(j\epsilon)|^2 .$$
Let $M\to\infty$. The right side tends to $2\pi C_H^2\int_0^T|g|^2$. For fixed $s$ and $x$ the sum with $m=\lceil x/\epsilon\rceil$ is a Riemann sum and tends to $\int_x^Tg(y)e^{-isy}dy$; so $g^*(s)\le\liminf\max_m|\dots|$. Fatou's lemma gives the claim with $C_1=2\pi C_H^2$. $\square$

**Lemma 4.** $\displaystyle\int_{\mathbb R}\bigl(G_0(t)+G_T(t)\bigr)dt\le4C_1N .$

*Proof.* Let $T_i=2^{-i}T$, $i\ge0$, and $g_i=e_01_{(T_{i+1},T)}$. If $T_{i+1}<x\le T_i$, then $x|\alpha_t(x)|^2\le T_i\,g_i^*(t)^2$. So $G_0\le\sum_iT_i(g_i^*)^2$, and by Lemma 3
$$\int_{\mathbb R}G_0\le C_1\sum_iT_i\int_{T_{i+1}}^T|e_0(y)|^2dy=C_1\int_0^T|e_0(y)|^2\Bigl(\sum_{i:\,T_i<2y}T_i\Bigr)dy\le4C_1\int_0^Ty\,|e_0(y)|^2dy .$$
The substitution $y\mapsto T-y$ gives in the same way $\int G_T\le4C_1\int_0^T(T-y)|e_T(y)|^2dy$. Now use Lemma 1. $\square$

($G_0,G_T$ are suprema of continuous functions of $t$, hence Borel functions.)

## 5. Averaging over the coupling constants

**Lemma 5.** *Let $A$ be a self-adjoint operator on a finite-dimensional space $H$, $e\in H\setminus\{0\}$, and for $\eta\in\mathbb R$ let $u_l^\eta$ be an orthonormal basis of eigenvectors of $A+\eta\langle\cdot,e\rangle e$ with eigenvalues $t_l^\eta$. Then for every Borel function $g\ge0$ on $\mathbb R$*
$$\int_{\mathbb R}\ \sum_l|\langle u_l^\eta,e\rangle|^2\,g(t_l^\eta)\,d\eta=\int_{\mathbb R}g(t)\,dt .$$

*Proof* (known as spectral averaging). Let $\mu_\eta=\sum_l|\langle u_l^\eta,e\rangle|^2\delta_{t_l^\eta}$ be the spectral measure of $e$; it does not depend on the choice of the basis and is weakly continuous in $\eta$. For $\operatorname{Im}z>0$ let $F_\eta(z)=\langle(A+\eta\langle\cdot,e\rangle e-z)^{-1}e,e\rangle=\int\frac{d\mu_\eta(s)}{s-z}$ and $F=F_0$. The resolvent identity gives $F_\eta=F-\eta FF_\eta$, so $F_\eta=\frac1{\eta+1/F}$. Since $\operatorname{Im}F(z)=\operatorname{Im}z\,\|(A-z)^{-1}e\|^2>0$, we can write $-1/F=a+ib$ with $b>0$, and $\operatorname{Im}F_\eta=\frac b{(\eta-a)^2+b^2}$. Hence $\int_{\mathbb R}\operatorname{Im}F_\eta(z)d\eta=\pi$. As $\operatorname{Im}F_\eta(z)=\int\frac{\operatorname{Im}z}{|s-z|^2}d\mu_\eta(s)$, the measure $\nu=\int_{\mathbb R}\mu_\eta\,d\eta$ has the Poisson integral $\frac1\pi\int\frac{\operatorname{Im}z}{|s-z|^2}d\nu(s)=1$ for all $z$ in the upper half-plane. Letting $\operatorname{Im}z\to0$ we see that $\nu$ is Lebesgue measure. $\square$

## 6. Proof of Theorem U and of the Corollary

Fix $\eta_2\in[0,1]$. Lemma 5 with $A=A_{(0,\eta_2)}$, $e=e_0$, $g=G_0$ gives, since $\langle u_l,e_0\rangle=u_l(0)$, $\int_0^1\sum_l|u_l(0)|^2G_0(t_l)\,d\eta_1\le\int_{\mathbb R}G_0$. In the same way, for fixed $\eta_1\in[0,1]$, $\int_0^1\sum_l|u_l(T)|^2G_T(t_l)\,d\eta_2\le\int_{\mathbb R}G_T$. ($G_0$ and $G_T$ do not depend on $\eta$.) By (2), $|p_l|^2\le\frac54|u_l(0)|^2$ and $|q_l|^2\le\frac54|u_l(T)|^2$ for $\eta\in[0,1]^2$. With Lemma 4,
$$\int_{[0,1]^2}\sum_l\bigl(|p_l|^2G_0(t_l)+|q_l|^2G_T(t_l)\bigr)\,d\eta\le\tfrac54\int_{\mathbb R}(G_0+G_T)\,dt\le5C_1N .$$
So there is $\eta\in[0,1]^2$ for which the sum is at most $5C_1N$. For the orthonormal basis $u_1,\dots,u_N$ that belongs to this $\eta$, Lemma 2 gives
$$\frac1N\sum_{l=1}^N\ \sup_{x\in J}d(x)\,|u_l(x)|^2\le M^2:=9+105\,C_1 .\tag{3}$$
Apply (Abs) to the set $X=J$ and the space $\{d^{1/2}f:f\in H\}$ of bounded functions on $J$ with the inner product $\langle d^{1/2}f,d^{1/2}g\rangle:=\int_Jf\bar g$; the functions $d^{1/2}u_l$ are an orthonormal basis of it. We get an orthonormal basis $d^{1/2}v_1,\dots,d^{1/2}v_N$ with $\sup_J d^{1/2}|v_j|\le8M$. So $v_1,\dots,v_N\in H$ is orthonormal in $L^2(J)$ and $|v_j(x)|\le C_U\,d(x)^{-1/2}$ with $C_U=8\,(9+105\,C_1)^{1/2}$, an absolute constant. This is Theorem U. $\square$

**Corollary.** Take $J=(-1,2)$ and $Z=\Xi$. For $x\in[0,1]$ we have $d(x)\ge1$, so $|u_j(x)|\le C_U$. $\square$

## 7. Attempts to refute

*To be completed (numerical tests of (3)).*

## 8. Literature

*Not searched yet.*

## 9. Disclosure

Before the proofs above were on file I opened in this folder only `blind_statements_D.md`. Earlier in the night, while working on another problem, I had seen two lines of a status file that mention problem N187 ("Theorem 5, all finite sets of frequencies", "weighted form"); they contain no mathematics. The files `blind_hints_D.md`, the sheet N187 and the two papers named in the task were not opened.

## Appendix. A proof of (Abs)

Let $b_j=\sup_X|f_j|$ and $\frac1N\sum b_j^2\le M^2$, $M>0$. Call $j$ *bad* if $b_j>2M$. There are fewer than $N/4$ bad indices. For a bad $j$ let $p_j$ be the power of $2$ with $\frac{b_j^2}{4M^2}\le p_j<\frac{b_j^2}{2M^2}$; so $p_j\ge2$ and $\sum_{bad}p_j<\frac N2$. Since more than $\frac{3N}4$ indices are good, we can form disjoint blocks: each contains one bad $f_j$ and $p_j-1$ good functions. Consider a block with the bad function $f$ and the good functions $h_1,\dots,h_{p-1}$, $p=2^s$. Let $W$ be the orthogonal $p\times p$ matrix whose first column is $p^{-1/2}(1,\dots,1)^T$ and whose other columns are the Haar vectors: for $1\le i\le s$ there are $2^{s-i}$ of them with entries $\pm2^{-i/2}$ on disjoint sets of $2^i$ rows and $0$ elsewhere. The $p$ functions with coefficient vectors the rows of $W$ are an orthonormal basis of the span of the block, and each of them is at most $p^{-1/2}b_j+2M\sum_{i\ge1}2^{-i/2}\le2M+2M(\sqrt2+1)<8M$ in modulus. The good functions outside the blocks are kept. $\square$
