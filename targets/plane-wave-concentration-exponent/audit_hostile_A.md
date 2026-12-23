Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N225, item (1): the optimal power of $\varepsilon$ in the exponential concentration of $N(R)$)

Tuesday 22 December 2026. Early version 03:58 PT; full report 04:15 PT (two complete readings).

**Audited file:** `constructor_A.md`, md5 24a40f92a803c3733c156f41523bb26a. **Statements:** `blind_statements_A.md`, md5 224d1624bad95a7d46a20289a85baef3 (they agree with Section 1 of the file). Quoted files: [E] = `targets/nodal-concentration-exponent/constructor_A.md`, md5 479e412e8611cf9109a8bc2b212df520 (verified, with its `AUDIT.md`); [C] = `targets/nodal-variance-cubic/constructor_A.md`, md5 fa2e4d29c29f57fd793d3e44d8055570 (verified). I did not open `blind_hints_A.md`, `SKETCH.md`, `MAIN_READY.txt`, and no blind reconstruction existed when I wrote this.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 ($\le2\exp(-c\,\varepsilon R/\log^{5/2}(1/\varepsilon))$, $R\ge R_0(\varepsilon)$) | **VALID**, given [E], [C] |
| Theorem 2 ($\mathbb P\{N(R)/(\pi R^2)<\kappa-\varepsilon\}\ge e^{-C\varepsilon R}$, $R\ge R_0(\varepsilon)$) | **VALID**, given [C]; a complete proof of half a page, without [C], is in Section 6 (S1) |
| Corollary 3 ($p_*=1$) | **VALID** |
| Theorem 4 (change of the mean under relative entropy $\eta R$) | **VALID**, given [E], [C] |
| Novelty | new as far as I can tell (Section 7) |

No gap was found. There are three editorial corrections (F1–F3 in Section 5); none of them changes a statement or a constant that matters.

## 2. The six points of attack

**(1) Cameron–Martin space, order of the entropy budget, boundary layer.**
- $\mathcal H$ is right: with $\phi(\vartheta+\pi)=\overline{\phi(\vartheta)}$ the functions are real, the kernel is $\int e^{i(x-y)\cdot\xi}\frac{d\vartheta}{2\pi}=J_0(|x-y|)$, and $\overline{a_k}=(-1)^ka_{-k}$, $\mathbb E_Pa_k\overline{a_l}=\delta_{kl}$, so $\operatorname{Re}a_k,\operatorname{Im}a_k$ ($k\ge1$) are independent with variance $\frac12$ and $\Pi_x\Pi_x^*=I_d$.
- Lemma 3.1 is the statement that $D(R)$ sees $\asymp R$ parameters. It is true with a constant that does not depend on $k$: $\operatorname{avg}_x|a_k(x)|^2$ is the quadratic form of the convolution with $\frac{2J_1(s)}s$, $s=2R'|\sin\frac\alpha2|$, applied to $e^{-ik\vartheta}\phi$. Its norm is at most $\int|\frac{2J_1(s)}s|\frac{d\alpha}{2\pi}\le C\int\min(1,(R|\alpha|)^{-3/2})d\alpha\le\frac CR$. This is a complete proof, so the Agmon–Hörmander inequality need not be quoted. Numerically $R\max_m\operatorname{avg}_{D(R)}J_m^2=0.647,\,0.641,\,0.637$ for $R=20,60,180$.
- The order $\eta R$ is right from both sides: Theorem 2 shows that a relative deviation $\varepsilon$ costs at most $C\varepsilon R$.
- The points $x+p$ with $|p|\le4L$ leave $D(R)$, but stay in $D(R+4L)\subset D(2R)$, for which Lemma 3.1 has the same constant. The boundary layer enters only in Lemma 5.2, with the deterministic bound $C\log L_1\cdot RL_1\le\eta R^2$.

**(2) No compactness, infinitely many coordinates.**
- The reduction $Q\to Q_m$ is correct: $dQ_m/dP$ is a martingale bounded by $\|dQ/dP\|_\infty$; it converges in $L^1$, hence in $L^2(P)$, and the relative entropy does not increase. Bounded density is used only here (and for the finiteness of means), and conditional laws have it.
- Itô's formula needs no infinite-dimensional theorem: for fixed $x$, $F_t(\Pi_xX_t)$ is a smooth function of the $d$-dimensional semimartingale $\Pi_xX_t$; average over $x$ with Fubini's theorem for stochastic integrals (all coefficients are bounded, because $\sigma_t\ge s_0>0$). The same for the first two derivatives, tested against fixed elements.
- Since $F$ is real analytic, the $\sigma$-algebras of $F$ and of $F|_{D(R)}$ coincide up to null sets; so nothing is lost by using the relative entropy on the whole plane.

**(3) Theorem 4: count, powers of the logarithm, order of the quantifiers.**
- I derived Proposition 3.4 again. $\int_0^1y_1$ is controlled by $y_2(0)$ and by $\int(1-r)^2\|\nabla^3M_r\|^2dr$, and $\|\nabla^3M_r\|^2\le6M^2\tau_3\sigma_r^{-3}$; this gives exactly one logarithm $\ell_0$. The drift terms give $M^2d^2\eta/D$. These estimates use only the upper bound for $\operatorname{avg}\Pi_x^*\Pi_x$.
- *Hessian at time $0$* (new here). $A$ is symmetric and commutes with $a_k\mapsto e^{ik\alpha}a_k$, hence is $\alpha_kI$ on each plane. The operator is the convolution with $\kappa_{R'}\widehat A$ on $L^2(\mathbb T;\mathbb C)$; it preserves the real form $\phi(\vartheta+\pi)=\overline{\phi(\vartheta)}$ and has the same Hilbert–Schmidt norm there. $\widehat A(0)=\operatorname{tr}A=\varpi$, $|\alpha_k|\le\sqrt2M$, $|\widehat A(\alpha)-\widehat A(0)|\le CK^3M\alpha^2$ and $\int_0^\pi\min(1,(R\alpha)^{-3})\alpha^4d\alpha\le CR^{-3}$: correct. Test for random $\alpha_k$, $R=20,60,180$, $K=3,6,12$: $\|\cdot\|_{HS}^2\le0.54\,(\varpi^2/R+K^6/R^3)$, and for trace $0$ at most $0.018\,K^6\max|\alpha_k|^2/R^3$.
- Section 4: every replacement is correct, see Section 3 below. With $Md\le C(\ell+\ell^2/L)$ and at most $C\ell$ values of $L$ the sum is $C\ell^{5/2}\eta$.
- *The condition $R\ge R_1(\eta)$ cannot be dropped.* For fixed $R$ and $\eta\to0$ the best $Q$ changes the mean by $\sim(2\eta R\operatorname{Var}N(R))^{1/2}\gg\eta\log^{5/2}(1/\eta)R^2$. So the order of the quantifiers in the statement is the right one, and the proof uses it consistently ($\eta$ fixed first, then $L,K,M$, then $R$).

**(4) From Theorem 4 to the tail bound.** $Q=P(\cdot|\mathcal A)$ has a density $\le e^{\eta R}$ and $H(Q|P)=\log\frac1{P(\mathcal A)}$. $\log\frac1\eta\le C\log\frac1\varepsilon$, so $c_1$ can be chosen absolute. The centring is by the theorem of Nazarov and Sodin; in fact $|\mathbb EN(R)-\kappa\pi R^2|\le\sqrt2R$ (sandwich for $N$ and for the number of components meeting the disc, and Kac–Rice on the circle). Two events give the factor $2$.

**(5) The lower bound.** Correct; details in Section 3. The only delicate part is the transition region, where nothing better than $\theta_x\le C\log\varrho$ is available; it is made harmless by $|\mathsf T|\le32WR/A$, $A=C_6\log\frac1\varepsilon$. Components that touch $\partial D(R)$ are not counted in $N(R)$, and components near $\partial D(R)$ cost $C\log(2\varrho)\varrho R=o(R^2)$. The order of the constants $C_0\to C_2\to C_5\to C_6\to\varepsilon\to R$ is consistent. The bound concerns the *lower* tail only, as stated.

**(6) Literature.** See Section 7. Theorem 1 does not contradict anything I know: Priya's bound ($\varepsilon^{16}$, all $R>0$) and item (1) of the sheet ($\varepsilon^{3+\gamma}$, all $R\ge1$) are weaker for $R\ge R_0(\varepsilon)$, but they hold for all $R$.

## 3. Line-by-line checks

*Section 3.* Lemma 3.1, both inequalities (duality; only $\operatorname{avg}\Pi_x^*\Pi_x\le\frac dDI$ is used). Lemma 3.2(a), third bound: $\theta=\frac12\log\frac1p$ gives $\log(1+\sqrt p)\le\sqrt p$. (b): for $k=0$ use the single real coordinate $a_0$. Lemma 3.3: $\|t_{xy}\|\le CK|x-y|^{-1/2}$ is trivial for $|x-y|\le C'K^2$, and for larger distances the entries are $J_{k-l}(|x-y|)$ up to phases; $D\tau_3\le C(K^4/R+K^3R^{-1/2})\le CK^3R^{-1/2}$ if $K^2\le R$.

*Section 4.* (i) $E^{x+p}_k$ on a line through $x+p$ is $J_k(t)e^{ik\theta}$, also for $t<0$, and is entire in $t$; $|J_k(t)|\le e^{|\operatorname{Im}t|}$ and $\le e^{|\operatorname{Im}t|}(|t|/2)^{|k|}/|k|!$. With $|t|\le16L$ and $(8L)^{|k|}/|k|!\le4^{-|k|}$ for $|k|\ge CL$ the bound for $S_j^2$ follows, and $\mathbb E_Q\operatorname{avg}S_j^2\le CL^2$. The straight grid lines are exact here. (ii) [E, Lemma 4.2]: the factors $\eta^{\kappa_1L}L^2$ are as in [E]. (iii) (4.1), [E, Lemmas 4.3, 4.4]: the same with Lemma 3.2(b); at most twice the average over $D(R+4L)$. (iv) [E, Lemma 4.5]: $\hat\psi$ of the truncated field is homogeneous of degree $0$ in $2m+1$ independent standard Gaussians, so its correlation with $\sum_{|k|\le m}(|a_k|^2-1)$ vanishes; the error is $C2^{-m/12}\sqrt{m}\to0$. So $\sum_{|k|\le K}\hat\sigma_k=-\sum_{|k|>K}\hat\sigma_k$, as claimed. (v) $F_*$ is invariant under $a_k\mapsto e^{ik\alpha}a_k$ because $\hat\psi_x$ and the law of $F'_{>K}$ are. (vi) The two extra error terms are at most $\eta$ for $R\ge C\ell^6\eta^{-4}$.

*Section 5.* Lemma 5.1: Crofton, Jensen on the chord with centre $c=z+p$, $|p|<1$; $\log^+s\le s^2$; $\int e^{\theta\log^-|z|}d\gamma_1\le1+\int|z|^{-1/2}d\gamma_1$. Lemma 5.2: I went through all cases (curve inside or outside $D(R)$, small or large, near or far from the circle); each curve contributes at most $1$ to the difference and is counted in one of the two numbers. The length of a closed curve is at least twice its diameter.

*Section 6.* Cost: $\frac12(\operatorname{tr}\Gamma-\log\det(1+\Gamma))\le\frac12\operatorname{tr}\Gamma=\mathfrak m\,\#\{l:|c_l|\le W\}\le C_0(\frac{2W}\pi+\frac{AR}W)$; $\frac{AR}W$ is constant in $R$. (6.1). (6.2): the prefactor $\frac{4\pi}{\vartheta_0}\cdot\frac{2\vartheta_0}{4\pi^2}=\frac2\pi$ is right, $b_0=2C_0/\pi$. (6.3): $|\Phi'|\ge\lambda-R\vartheta_0-R\vartheta_0^2\ge\frac\lambda2$; every further derivative of $1/\Phi'$ costs at most $\frac R{\lambda^2}$ or $\frac1\lambda\le\frac1{\vartheta_0\lambda}$. (6.4), (6.5): the sums over $l$ have spacing $\pi/\vartheta_0$ and are $O((\vartheta_0W+1)q^{2N})\to0$. Kac–Rice: the Jacobian of $(F',\partial_1F')$ on $\{F'=\partial_1F'=0\}$ is $-\partial_2F'\,\partial_1^2F'$; conditional second moments, given that linear functionals vanish, are at most the unconditional ones. Classes (a)–(e) exhaust all curves in $D(R)$. $\mathbb E\theta_0(F)\le\kappa$. Final sum: $3.9-0.1-0.1-0.1=3.6\ge3$, and $3\kappa C_2=2\pi$.

*Numerical test of Step 2* ($R=10^4$, $W=3000$, $A=10$, 57 packets, `code_audit_A/check_plane.txt`): $\operatorname{Var}B/b_0=1.0000$ for $|x_2|\le0.6W$, $0.9998$ at $0.8W=(1-\frac2A)W$, for $x_1=0,\,0.5R,\,0.95R$; at most $3\cdot10^{-5}$ at $1.2W$ and $<10^{-6}$ at $1.4W$, for $x_1=0,\,0.5R$; $\operatorname{Cov}(B,\partial_1B)\approx0$; $\mathbb E|\partial_2B|^2$ and $\mathbb E|\partial_1^2B+B|^2$ below $b_0\vartheta_0^2$ and $b_0\vartheta_0^4$.

*Corollary 3.* For $p>1$: $\inf_{0<\varepsilon\le\varepsilon_0}\varepsilon^{1-p}\log^{-5/2}(1/\varepsilon)>0$; small $R$ are absorbed in $C(\varepsilon)$, large $\varepsilon$ by monotonicity. For the converse let $R\to\infty$ first, then $\varepsilon\to0$.

*Quotations.* [C, Lemma 3.2, Corollary 3.3] ($n=\infty$ included), [C, Lemma 4.2] (at most $Cr^2$ curves in a disc), [C, Lemma 4.3(a), (b), (d)], [C, Lemma 4.4] (the second field $u'$ is an arbitrary random solution on the same probability space, so $F+B$ is allowed), [C, Corollary 4.5] and its proof; [E, (3.2)–(3.5), Lemmas 3.1–3.3, 4.1–4.5, (6.1), Corollary 3]: all are there in the form used. "[S, …]" (`nodal-small-components-clt`) is announced but not used.

## 4. Attempts to break the statements

- *Scaling* $F\to(1+s)F$: does not change $N$; consistent with $\varpi=0$.
- *Anisotropic change of the spectral density* of relative size $s$: entropy $\sim s^2R$, change of the mean $\sim s^2R^2$ (the first-order term is a multiple of the mean of the change by rotation invariance, and the multiple is $0$ by scaling invariance). Consistent with Theorem 4; a first-order effect would have contradicted it.
- *Shift* by $s\,J_0(|x|)$, $s^2\sim\eta R$: dominates only for $|x|\lesssim\eta R$, area $(\eta R)^2$.
- *Shift by one wave packet* or by a flat-topped plane wave in a strip: changes $\sim\eta R^2$. So the linear order in $\eta$ is attained, and Theorem 4 is sharp up to the logarithm.
- *Simulation* ($R=360$, strip $W=90$, `simulate_disc.txt`, `simple_shift.txt`): the change of the law of Section 6 with $C_0=2,6,18$ has relative entropy $0.24R,\,0.78R,\,2.4R$ (below the bound of Step 1) and removes $0.42,\,0.75,\,0.94$ of $\kappa\cdot4WR$ components. In the local limit $F+\sqrt{b_0}(g\cos x_1+g'\sin x_1)$ the density of closed curves, divided by $\kappa$ and multiplied by $C_0$, stays below $1.4$ (`simulate_local.txt`), as in the bound $C_4/C_0$.

## 5. Corrections (editorial)

- **F1** (proof of Theorem 4). Proposition 4.1 is applied with $\eta'=C_1\eta$ and then needs $L\le2/\eta'$, but $L_1$ was chosen in $[\frac1\eta,\frac2\eta)$. Use $\eta'$ (with $C_1\ge1$) instead of $\eta$ in all of Sections 4 and 5, also in the definition of $L_1$. Nothing else changes.
- **F2** (Section 6). (6.3) is stated for $x\in D(R)$, but (6.4) uses the balls $B(x,r)$, which may leave $D(R)$. The proof of (6.3) works for $|x|\le R+r+1$.
- **F3**. In the status paragraph "see 8.1" should be "see 7.1". The announced source "[S, …]" is not used. In Step 3 class (b) is not needed: a curve that meets $\partial\mathsf S$ and is not contained in $\mathsf S$ meets $\mathsf T$, so it is in class (c) or (d).

*Effective form (checked by me only).* All conditions on $R$ in the proof of Theorem 4 follow from $R\ge C\ell^6\eta^{-4}$, and $|\mathbb EN(R)-\kappa\pi R^2|\le\sqrt2R$. So Theorem 1 holds for $R\ge\varepsilon^{-5}$, $0<\varepsilon\le\varepsilon_0$.

## 6. Simplifications

**S1. A complete short proof of Theorem 2, with a deterministic shift.** It does not use [C], the packets, (6.2)–(6.5), the length bound or the logarithm in $A$. For a solution $u$ and a closed disc let $n(x,r;u)$ be the number of components of $\{u=0\}\cap\bar D(x,r)$. $j$ is the first zero of $J_0$. In this proof $A\ge1$ (amplitude) and $\delta\in(0,1)$ are absolute constants, $0<\varepsilon\le\kappa/8$, $W=\frac{4\varepsilon}\kappa R\le\frac R2$, $r=\frac4\varepsilon$.

*Shift.* Let $G\in C_c^\infty(\mathbb R)$ be even, $0\le G\le1$, $G=1$ on $[-1,1]$, $G=0$ outside $[-1-\delta,1+\delta]$, $\hat G(\tau)=\frac1{2\pi}\int G(s)e^{-is\tau}ds$; let $c_0\in C_c^\infty(-1,1)$ be real and even with $c_0=1$ near $0$, and
$$h(x)=A\operatorname{Re}\int W\hat G(W\vartheta)c_0(\vartheta)e^{ix\cdot\xi(\vartheta)}d\vartheta .$$
Then $h\in\mathcal H$ and $\|h\|^2=\pi A^2\int|W\hat G(W\vartheta)c_0(\vartheta)|^2d\vartheta\le\frac{A^2W}2\int G^2\le2A^2W$. Since $\int W\hat G(W\vartheta)e^{ix_2\vartheta}d\vartheta=G(x_2/W)$, $|x\cdot\xi(\vartheta)-x_1-x_2\vartheta|\le2R\vartheta^2$ for $|x|\le2R$, $|\vartheta|\le1$, and $R/W^2\to0$, we get for $R\to\infty$ and fixed $\varepsilon$, uniformly on $D(2R)$ and with all derivatives,
$$h(x)=A\cos(x_1)\,G(x_2/W)+o(1).\tag{a}$$
*It suffices to bound a mean.* Suppose that $\mathbb EN(R;F+h)\le(\kappa-2\varepsilon)\pi R^2$. By Markov's inequality $\mathcal A=\{N(R)<(\kappa-\varepsilon)\pi R^2\}$ has $\mathbb P\{F+h\in\mathcal A\}\ge\frac\varepsilon\kappa$. By the Cameron–Martin formula $\mathbb P\{F\in\mathcal A\}=\mathbb E\,\mathbf 1_{\mathcal A}(F+h)e^{-X-\|h\|^2/2}$ with $X\sim N(0,\|h\|^2)$. With $t^2=2\log\frac{2\kappa}\varepsilon$ we have $\mathbb P\{X>t\|h\|\}\le\frac\varepsilon{2\kappa}$, so
$$\mathbb P\{F\in\mathcal A\}\ge\frac\varepsilon{2\kappa}e^{-t\|h\|-\|h\|^2/2}\ge\Big(\frac\varepsilon{2\kappa}\Big)^2e^{-\|h\|^2}\ge e^{-C\varepsilon R}\qquad(R\ge R_0(\varepsilon)).$$
*Components in the strip* $\mathsf S=\{x\in D(R):|x_2|\le W\}$. At the highest point of a closed curve $\gamma\subset\mathsf S$ of $\{u=0\}$, $u=F+h$, we have $u=\partial_1u=0$. $F(x),\partial_1F(x),\partial_2F(x)$ are independent with variances $1,\frac12,\frac12$. By the Kac–Rice formula the mean number of such points is
$$\int_{\mathsf S}\frac{e^{-h^2/2-(\partial_1h)^2}}{\sqrt2\,\pi}\,\mathbb E\big[|\partial_2u|\,|\partial_1^2u|\ \big|\ u=\partial_1u=0\big]dx\le C(1+A^2)e^{-A^2/2}|\mathsf S|$$
for $R\ge R_0(\varepsilon)$, because $\frac{h^2}2+(\partial_1h)^2\ge\frac{A^2}2-o(1)$ on $\mathsf S$ by (a).
*The other components.* Every other component $\gamma\subset D(R)$ of $\{u=0\}$ has a point $z_\gamma\in D(R)\setminus\mathsf S$ and contributes at least $1$ to $n(x,r;u)$ for all $x\in D(z_\gamma,r)$. So their number is at most $\frac1{\pi r^2}\int_En(x,r;u)dx$, $E=(D(R)\setminus\mathsf S)+D(r)$. A component of $\{u=0\}\cap\bar D(x,r)$ is a closed curve in the open disc (at most $r^2/j^2$ of them, by Faber–Krahn) or an arc with two end points on the circle. By Kac–Rice on the circle
$$\mathbb En(x,r;F)\le\mathbb EN(r;F)+\tfrac r{\sqrt2}\le\kappa\pi r^2+r,\qquad\mathbb En(x,r;F+h)\le C(1+A)r^2\quad(|x|\le R+r);$$
$\mathbb EN(r;F)\le\kappa\pi r^2$ follows by averaging over translates. If $x\in E$ and $|x_2|\ge(1+2\delta)W$, then $h=o(1)$ near $\bar D(x,r)$ by (a), and $\mathbb En(x,r;F+h)=\mathbb En(0,r;F)+o(1)$ uniformly: along any sequence $n$ converges almost surely, and the numbers of zeros on the circle converge almost surely and in mean, hence in $L^1$. The rest of $E$ has an area of at most $8\delta WR+o(R^2)$.
*Sum.* $|\mathsf S|\ge3WR$ and $\kappa WR=4\varepsilon R^2$, so
$$\mathbb EN(R;F+h)\le\kappa\pi R^2-\big(\kappa-C(1+A^2)e^{-A^2/2}\big)|\mathsf S|+\frac{\pi R^2}r+C(1+A)\delta WR+o(R^2)\le\kappa\pi R^2-9\varepsilon R^2+o(R^2),$$
if first $A$ is chosen with $C(1+A^2)e^{-A^2/2}\le\frac\kappa{10}$ and then $\delta$ with $C(1+A)\delta\le\frac\kappa5$: $4(2.7-0.2)-\frac\pi4>9$. Since $9>2\pi$, this is less than $(\kappa-2\varepsilon)\pi R^2$ for $R\ge R_0(\varepsilon)$. $\square$

(Test of (a) with a transition of width $W/3$ on both sides: $\sup|h/A-\cos(x_1)G|=0.060,\,0.008,\,0.0008$ for $R/W^2=1.1\cdot10^{-2},\,1.1\cdot10^{-3},\,1.1\cdot10^{-4}$. In the disc $R=360$ with $W=90$ and $A^2=8$: $\frac12\|h\|^2=0.91R$, and $0.90$ of $\kappa\cdot4WR$ components disappear, `simple_shift.txt`.)

**S2.** Lemma 3.1 has the one-line proof of Section 2, (1).

**S3.** As in [E, S1] one can take $F_*(a)=\hat\psi_x^L(\Pi_x^*a)$, without the average over the high modes. Then $F_*(ta)=F_*(a)$, so $\varpi=0$ exactly, the replacement of [E, Lemma 4.5] is not needed, and $y_2(0)\le CK^6M^2/R^3$.

## 7. Literature and novelty

(Of the papers below I read the quoted statements and their surroundings in the arXiv versions, not the complete papers.)

- L. Priya, *Concentration for nodal component count of Gaussian Laplace eigenfunctions*, Ann. Inst. H. Poincaré Probab. Stat. 62 (2026), arXiv:2012.10302. Theorem 1.6: $\le Ae^{-a\varepsilon^{16}R}$ for the random plane wave, all $\varepsilon,R>0$. Theorem 1.8: for every *small enough* $\kappa'$, $\mathbb P\{N(R)/(\pi R^2)\le\kappa'\}\ge e^{-C(\kappa')R}$, all $R>0$. So the lower bound there is for counts near $0$ and says nothing as the deviation tends to $0$. The paper also contains the inequality $\|h\|^2_{L^2(B(R))}\le CR\|h\|^2_{\mathcal H}$, which is Lemma 3.1 for $k=0$; it deserves a citation.
- A. Rivera, H. Vanneuville, *Quasi-independence for nodal lines*, arXiv:1711.05009, Theorem 1.4: lower concentration for planar fields with covariance $O(|x|^{-\alpha})$, $\alpha>4$. D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, arXiv:1811.08169, Corollary 1.6: lower concentration through mixing. For the plane wave the covariance decays like $|x|^{-1/2}$; the first theorem does not apply and the second bound is empty.
- F. Nazarov, M. Sodin (sphere, $\varepsilon^{15}$). A preprint of 2026 on quasi-association (arXiv:2601.04002) works under an assumption (its Assumption 2.1(4)) that the support of the spectral measure contains an open set; this excludes the plane wave.
- In this project: `paper/nodal-concentration` (sphere, $\varepsilon^{3+\gamma}$), `paper/nodal-concentration-exponent` (sphere, exponent $1$), N225 item (1) (plane wave, $\varepsilon^{3+\gamma}$, all $R\ge1$). The present result is the planar counterpart of the second one; the upper bound is a transfer of its method, with two new points (averages over a disc, Hessian at time $0$). The lower bound uses another geometry.
- *Searches (04:02–04:07 PT):* five web searches (optimal exponent for the plane wave; entropy or drift methods for nodal counts; the three names on the sheet; preprints of 2026; lower bounds with a definite power), one arXiv listing (abstracts with *nodal*, *random* and *concentration/deviation*, 20 hits), and the searches recorded in `catalog/recheck/sweep2_C2.md`. No earlier upper bound with a power below $3$ and no lower bound $e^{-C\varepsilon^pR}$ was found. *Not available:* a second arXiv listing timed out, the citation index answered that the daily limit is used up. I did not open the book of Hörmander or the paper of Agmon and Hörmander; they are not needed (S2).

## 8. What may be claimed

Accepted wording for the sheet:

> Let $N(R)$ be the number of components of $\{F=0\}$ contained in the disc of radius $R$, and $\kappa=\lim\mathbb EN(R)/(\pi R^2)$. There are absolute $c,C,\varepsilon_0>0$ such that for $0<\varepsilon\le\varepsilon_0$ and $R\ge R_0(\varepsilon)$
> $$\mathbb P\Big\{\Big|\frac{N(R)}{\pi R^2}-\kappa\Big|>\varepsilon\Big\}\le2\exp\Big(-\frac{c\,\varepsilon R}{\log^{5/2}(1/\varepsilon)}\Big),\qquad\mathbb P\Big\{\frac{N(R)}{\pi R^2}<\kappa-\varepsilon\Big\}\ge e^{-C\varepsilon R}.$$
> So the optimal power of $\varepsilon$ is $1$, up to the logarithm. The lower bound is for the lower tail; nothing is claimed about a lower bound for $\mathbb P\{N(R)/(\pi R^2)>\kappa+\varepsilon\}$.

*Not to be claimed:* the bound without the logarithm; uniformity in $R\ge1$ (for $R<R_0(\varepsilon)$ item (1) of the sheet, with $\varepsilon^{3+\gamma}$ and centred at a median, remains the best bound); sharpness for the upper tail; anything about the variance.

*Status of N225.* The power of $\varepsilon$ belongs to item (1), a partial result of this project around Question 2; it is not itself one of the source questions. Question 2 at the nodal level (the order of $\operatorname{Var}N(R)$, between $cR$ and $CR^{5/2}$) and Question 5 (no unbounded nodal line) stay open; Question 6 was solved in the literature before. N225 stays **partial**. The items on levels $\ell\ne0$ ((5)–(7), powers $3+\gamma$ and $8$) are not touched: the proof here uses the invariance of the count under $F\mapsto tF$ and the evenness in $F$, which hold only at the level $0$.

*Sentences that become outdated:* the head and the remark after item (2) of the sheet N225 (power $3+\gamma$); `paper/nodal-concentration-exponent/main.tex`, open problem (4) ("We have not treated the random plane wave …"); `targets/nodal-concentration-exponent/AUDIT.md` (power for N225).

## 9. Files

`code_audit_A/`: `check_plane.py`, `check_plane.txt` (Lemma 3.1, Hessian at time $0$, packets); `simulate_strip.py`, `simulate_local.txt`, `simulate_disc.txt` (change of the law of Section 6); `simple_shift.py`, `simple_shift.txt` (S1). The computations are evidence only; no step of the proof uses them.
