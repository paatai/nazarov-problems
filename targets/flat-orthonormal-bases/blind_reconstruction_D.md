Curated by Paata Ivanisvili

# Blind reconstruction D (level 1): bases that are orthonormal on an interval and bounded inside it, for every finite set of frequencies

Work started at 01:52 PT, Tuesday 22 December 2026, from `blind_statements_D.md` alone. Final version: 02:25 PT. Disclosure in Section 9.

## 1. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem U | **PROVED** (true as stated, no extra hypothesis) | Sections 2–6 |
| Corollary | **PROVED** | Section 6 |

Outside standard linear algebra the proof uses one deep theorem, the theorem of Carleson and Hunt on maximal partial Fourier integrals in $L^2(\mathbb R)$, and the statement (Abs), for which a short proof is given in the Appendix.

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

**Theorem (Carleson–Hunt, $p=2$).** There is a constant $C_H$ such that for every $f\in L^2(\mathbb R)$ the function $\mathcal Cf(\tau)=\sup_{\xi>0}\bigl|\int_{-\xi}^{\xi}\hat f(y)e^{2\pi i\tau y}dy\bigr|$, where $\hat f(y)=\int f(\tau)e^{-2\pi i\tau y}d\tau$, satisfies $\|\mathcal Cf\|_{L^2(\mathbb R)}\le C_H\|f\|_{L^2(\mathbb R)}$. (L. Grafakos, *Modern Fourier Analysis*, 3rd ed., Graduate Texts in Math. 250, Springer 2014, Theorem 6.2.1 (b), which has all $1<p<\infty$. For Fourier series: L. Carleson, Acta Math. 116 (1966), 135–157; R. A. Hunt, *On the convergence of Fourier series*, in: Orthogonal Expansions and their Continuous Analogues, Southern Illinois Univ. Press 1968, 235–255.)

**Lemma 3.** *Let $g\in L^2(0,T)$ and $g^*(t)=\sup_{0\le x\le T}\bigl|\int_x^Tg(y)e^{-ity}dy\bigr|$. Then $\int_{\mathbb R}g^*(t)^2dt\le C_1\int_0^T|g|^2$ with the absolute constant $C_1=8\pi C_H^2$.*

*Proof.* Extend $g$ by $0$ and let $f\in L^2(\mathbb R)$ with $\hat f=g$. As $g=0$ outside $(0,T)$, $\mathcal Cf(\tau)=\sup_{0\le x\le T}\bigl|\int_0^xg(y)e^{2\pi i\tau y}dy\bigr|$. With $t=-2\pi\tau$ and Plancherel's theorem, $\int_{\mathbb R}\sup_x\bigl|\int_0^xg(y)e^{-ity}dy\bigr|^2dt\le2\pi C_H^2\int|g|^2$. Finally $\int_x^T=\int_0^T-\int_0^x$, so $g^*\le2\sup_x\bigl|\int_0^x\dots\bigr|$. $\square$

**Lemma 4.** $\displaystyle\int_{\mathbb R}\bigl(G_0(t)+G_T(t)\bigr)dt\le4C_1N .$

*Proof.* Let $T_i=2^{-i}T$, $i\ge0$, and $g_i=e_01_{(T_{i+1},T)}$. If $T_{i+1}<x\le T_i$, then $x|\alpha_t(x)|^2\le T_i\,g_i^*(t)^2$. So $G_0\le\sum_iT_i(g_i^*)^2$, and by Lemma 3
$$\int_{\mathbb R}G_0\le C_1\sum_iT_i\int_{T_{i+1}}^T|e_0(y)|^2dy=C_1\int_0^T|e_0(y)|^2\Bigl(\sum_{i:\,T_i<2y}T_i\Bigr)dy\le4C_1\int_0^Ty\,|e_0(y)|^2dy .$$
The substitution $y\mapsto T-y$ gives in the same way $\int G_T\le4C_1\int_0^T(T-y)|e_T(y)|^2dy$. Now use Lemma 1. $\square$

$G_0$ and $G_T$ are suprema of continuous functions of $t$, hence lower semicontinuous. So they are Borel functions, and the sums in Section 6 are Borel functions of $\eta$: for a continuous bounded $\varphi$ the function $\sum_l|u_l(0)|^2\varphi(t_l)=\langle\varphi(A_\eta)e_0,e_0\rangle$ is continuous in $\eta$, and $G_0$ is an increasing limit of such $\varphi$.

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

**Cases that can be done by hand.** $N=1$: after a reflection $|u(x)|^2=2\sigma e^{-2\sigma x}/(1-e^{-2\sigma T})$, $\sigma=|\operatorname{Im}\zeta|$ (or $\frac1T$ if $\sigma=0$), and $d\,|u|^2\le\frac12$ because $ye^{-y}\le\frac12(1-e^{-2y})$ for $y\ge0$. One real frequency of multiplicity $N$: the Legendre functions on $J$ satisfy even $|u|^2\le C\,T^{-1/2}d(x)^{-1/2}$. A necessary condition for Theorem U is $K(x,x)=\sup\{|f(x)|^2:f\in H,\|f\|=1\}\le C_U^2N/d(x)$. It is always satisfied, with constant 1: for $\delta=d(x)$ and the kernel $K_\delta$ of $H$ on $(0,\delta)$ we have $\int_0^\delta K_\delta(y,y)dy=N$, so $K_\delta(y_0,y_0)\le N/\delta$ for some $y_0\in(0,\delta)$; the translate of $(0,\delta)$ that moves $y_0$ to $x$ lies in $J$, hence $K(x,x)\le K_\delta(y_0,y_0)$. So the claim cannot be refuted by looking at one point $x$.

**Numerical test of (3)** (`code_blind_D/`, floating point; the identity of Lemma 1, the relation (1), the representation of Section 3 and Lemma 5 were first confirmed on five examples, `test_identities.py`). For $\eta\in\{0,\frac12,1\}^2$ the average $S=\frac1N\sum_l\sup_Jd\,|u_l|^2$ was computed:

| Case | range of $S$ (all $\eta$) |
|---|---|
| one real frequency, multiplicity $N=1,\dots,160$ | 0.25–0.64 |
| $\zeta=i\sigma$, multiplicity 40, $T=1$, $\sigma=1,\dots,1000$ | 0.50–0.98 |
| $\zeta=\frac i2$, multiplicity $N$, long $J$ ($T=6N$), $N=10,20,40,80,160$ | 0.71, 0.83, 0.93, 1.01, 1.06 |
| $\pm i\sigma$; 5 clusters of multiplicity 8 with distances 1–200 | 0.37–0.67 |
| 60 equally spaced real frequencies, distance $q\,\frac{2\pi}T$, $0.02\le q\le5$ | 0.45–0.77 |
| 40–60 random complex frequencies, $\lvert\operatorname{Im}\zeta\rvert\le10,\dots,3000$, $T=1$ | 0.49–0.92 |
| $\pm1000i$ (10 each); $0$ (20 times) and $\pm300i$ (10 each), $T=1$ | 0.71–0.72; 0.40–0.65 |
| lacunary imaginary frequencies $\pm i2^j$ | 0.33–0.60 |
| very short $J$ ($\lvert\zeta\rvert T\le2\cdot10^{-4}$), $N=40$ | 0.43–0.56, the values for polynomials |
| very long $J$: real, resp. complex frequencies, $T=400$ | 0.48–0.51, resp. 0.82–0.84 |
| maximum of the mean over $\eta$, search over $Z$, $N=1,2,3,4,6$ | at most 0.77 |

No sign of growth. In the third line the increments decrease (0.12, 0.10, 0.08, 0.06); heuristically $S\to1.22$ for $T=6N$, and $S\to1.37$ for $T\ge8N$ (`long_interval_limit.py`): the eigenfunction with eigenvalue $t$ is close to a multiple of $e^{itx}$ for $x<N/(t^2+\frac14)$ and small beyond this point, and 1.37 is the overshoot of the Fresnel integral at the edge.

**The choice of the basis matters.** For $\zeta=\frac i2$ with multiplicity $N$ on a long interval the orthonormal basis of the chain $H(Z_1)\subset H(Z_2)\subset\dots$ consists of Laguerre functions. For it the same average is 1.03, 1.32, 1.67, 2.12, 2.67 for $N=10,\dots,160$; it grows like $N^{1/3}$, because of the turning point $x\approx4j$. So (3) fails for the most obvious basis, while it holds for the eigenvectors of $A_\eta$ with a suitable $\eta$ (numerically for all nine $\eta$).

## 8. Literature (searched from 02:07 PT on, after the proofs were on file)

* The pointwise inequality $|f(x)|^2\le\frac{N}{d(x)}\int_J|f|^2$, $f\in H(Z)$, is known: P. Borwein, T. Erdélyi, *Nikolskii-type inequalities for shift invariant function spaces*, Proc. Amer. Math. Soc. 134 (2006), 3243–3246; quoted as Lemma 12.5 in T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), 433–464 (arXiv:1602.02315).
* Lemma 5 is known: B. Simon, T. Wolff, Comm. Pure Appl. Math. 39 (1986), 75–90; its analogue for unitary operators is Aleksandrov's disintegration theorem for Clark measures.
* If $J$ is a half-line $(0,\infty)$ and all $\operatorname{Im}\zeta>0$, then the Fourier transform maps $H(Z)$ onto a model space $H^2\ominus BH^2$ of the half-plane with a finite Blaschke product $B$, and the bases of Section 3 correspond to the orthonormal bases of D. N. Clark, *One dimensional perturbations of restricted shifts*, J. Analyse Math. 25 (1972), 169–191.
* I found no such construction for a bounded interval and no earlier version of Theorem U.

## 9. Disclosure

Before the proofs above were on file I opened in this folder only `blind_statements_D.md`. Earlier in the night, while working on another problem, I had seen two lines of a status file that mention problem N187 ("Theorem 5, all finite sets of frequencies", "weighted form"); they contain no mathematics. The files `blind_hints_D.md`, the sheet N187, the two papers named in the task and all other files of this folder were not opened, also not later. The first version, with all proofs, was saved at 02:00 PT. Later changes in Sections 2–6 and in the Appendix: in Section 4 the theorem of Carleson and Hunt is quoted for the line (the first version quoted it for Fourier series and passed to the line by Riemann sums), and the remark on measurability was extended. Sections 7 and 8 were completed after 02:07 PT. No search result came from a copy of this repository. (Abs) was used as given; the Appendix makes the report independent of it.

## Appendix. A proof of (Abs)

Let $b_j=\sup_X|f_j|$ and $\frac1N\sum b_j^2\le M^2$, $M>0$. Call $j$ *bad* if $b_j>2M$. There are fewer than $N/4$ bad indices. For a bad $j$ let $p_j$ be the power of $2$ with $\frac{b_j^2}{4M^2}\le p_j<\frac{b_j^2}{2M^2}$; so $p_j\ge2$ and $\sum_{bad}p_j<\frac N2$. Since more than $\frac{3N}4$ indices are good, we can form disjoint blocks: each contains one bad $f_j$ and $p_j-1$ good functions. Consider a block with the bad function $f$ and the good functions $h_1,\dots,h_{p-1}$, $p=2^s$. Let $W$ be the orthogonal $p\times p$ matrix whose first column is $p^{-1/2}(1,\dots,1)^T$ and whose other columns are the Haar vectors: for $1\le i\le s$ there are $2^{s-i}$ of them with entries $\pm2^{-i/2}$ on disjoint sets of $2^i$ rows and $0$ elsewhere. The $p$ functions with coefficient vectors the rows of $W$ are an orthonormal basis of the span of the block, and each of them is at most $p^{-1/2}b_j+2M\sum_{i\ge1}2^{-i/2}\le2M+2M(\sqrt2+1)<8M$ in modulus. The good functions outside the blocks are kept. $\square$
