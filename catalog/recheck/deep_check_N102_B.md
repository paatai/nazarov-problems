Curated by Paata Ivanisvili

# N102 (Milman's question on $\psi_2$-directions): second complete reading of arXiv:2605.10939v1

Tuesday 22 December 2026, times in Pacific time. Started 07:34; first version 07:44; final version 07:46. Rules: `RULES_DEEP2.md`.

## 1. Verdict

**SOLVED (preprint). The proof of Theorem 1.1 is complete and correct: VALID WITH FIXES.** All fixes are small (range of a quoted formula, locators, one inaccurate remark, details for small $n$); none changes a statement or a constant's universality. Theorem 1.1 and the theorem of Klartag and Lehec answer the question of N102: there is a universal $C$ such that every isotropic convex body has a unit vector $\theta$ with $\|\langle\cdot,\theta\rangle\|_{\psi_2}\le C$, even at least $9n/10$ orthonormal ones.
In Section 5 (R2) I also derive the two estimates that carry the analytic weight, Proposition 2.4 and the volume bound for the sets $B_p\cap F$, from published theorems only, without the small-ball theorem and without the formula (5.2) that the preprint quotes.

**Independence.** I did not open `deep_check_N102_A.md`, the sweep files, `catalog/openness/`, or `targets/`. I read `catalog/papers/P025.md` (the question) and the entry N102 in `problems.yaml` (there is no folder `problems/N102-*`); the entry names the preprint, the slicing theorem and arXiv:2608.10241, but no details of a check.

## 2. Source

B. Letwin, D. Mikulincer, *Dimension-free Gaussian tail estimates for linear functionals on convex bodies*, arXiv:2605.10939v1 (11 May 2026), 18 pages. TeX archive md5 87c52391443e32a187ad179742ec33b9, PDF md5 0e98f2f6dd84133715411512811defe8. I read the complete TeX file. v1 is the only version today; no erratum, withdrawal or comment. Not refereed; the web page of the second author lists it as a preprint. The source contains no statement about automated assistance.

## 3. Match with the question

*Question* (Bobkov–Nazarov 2003, p. 4; $K$ isotropic, volume 1, $f_\theta(x)=\langle x,\theta\rangle$): "… how to determine whether or not, for some unit vector $\theta$, or moreover, for most of them, we have a stronger inequality $\|f_\theta\|_{\psi_2}\le C_2$ (1.1) … it turns out non-trivial to see in general whether the inequality (1.1) holds true for at least one vector $\theta$ with a universal $C_2$ (a question posed and propagandized over the years by V. D. Milman)."

*Theorem 1.1:* "Let $K\subset\mathbb R^n$ be a centered convex body of volume one. There exists an orthonormal set of vectors $\Theta\subset S^{n-1}$ with size $|\Theta|\ge9n/10$, and absolute constants $C,c>0$ such that, if $X$ is a random vector uniformly distributed on $K$, then for all $\theta\in\Theta$ one has
$$c\sqrt p\,(\mathbb E|\langle X,\theta\rangle|^2)^{1/2}\le(\mathbb E|\langle X,\theta\rangle|^p)^{1/p}\le C\sqrt p\,(\mathbb E|\langle X,\theta\rangle|^2)^{1/2}\tag{1.1}$$
where the upper bound holds for all $p\ge1$ while the lower bound only holds for $1\le p\le n$."

| | Question | Theorem |
|---|---|---|
| Bodies | isotropic, volume 1, every $n$ | centered, volume 1, every $n$ (more general) |
| Directions | at least one | at least $9n/10$ orthonormal |
| Inequality | $\|f_\theta\|_{\psi_2}\le C_2$ | $\|f_\theta\|_{\psi_2}\le C\|f_\theta\|_2$ by $\|Y\|_{\psi_2}\simeq\sup_{p\ge1}\|Y\|_p/\sqrt p$ |
| Constant | universal | universal; for isotropic $K$ one has $\|f_\theta\|_2=L_K\le C$ (Klartag–Lehec 2025), so $C_2$ is universal |

"For most $\theta$": the source itself shows that this fails (cross-polytope: a typical $\theta$ has $\|f_\theta\|_{\psi_2}\ge c\sqrt{\log n}$). So nothing of the question stays open. For general log-concave measures the statement is false (one-sided exponential law); the theorem is about convex bodies, and the only step that needs a body is $p>n$.

## 4. Table of the proof

The paper uses the slicing theorem as a black box. It does **not** use the thin-shell estimate, the KLS conjecture, or stochastic localization directly.

| Statement | Verdict | What I checked |
|---|---|---|
| (2.2) $\psi_2$-norm, moments, tails | VALID | standard; universal constants |
| $Z_p(K)$, $\Psi_2(K)$, $T$-covariance (§2.2, 2.3) | VALID | $\Psi_2(K)^\circ=\bigcap\sqrt p\,Z_p(K)^\circ$; $Z_p(TK)=TZ_p(K)$ for $\det T=1$ |
| Lemma 2.1 (isotropic position) | VALID | $\det T=1$, $\operatorname{Cov}(TX)=(\det\Sigma)^{1/n}\mathrm{Id}$, $\langle TX,u\rangle=\langle X,Tu\rangle$ since $T$ is symmetric |
| Lemma 2.2: $\|\cdot\|_q\le C\frac qp\|\cdot\|_p$ | VALID | [GPV11, (2.8)] states exactly this for convex bodies of volume 1; follows from Borell's lemma for the symmetric set $\{|x|\le t\}$, no centering needed |
| Lemma 2.3 ($G_{-q}\simeq\sqrt n\,W_{-q}$, $0<q\le n/2$) | VALID | polar integration recomputed; Gamma ratio for all $s=q/2$, not only $s<1$: R3 |
| Proposition 2.4 ($W_{-p}(Z_p(K))\simeq W_{-2p}(Z_p(K))\simeq\sqrt p\,L_K$) | VALID WITH FIXES | Bizeul's Theorem 1 ($\mathbb P(|X-y|^2\le\varepsilon n)\le\varepsilon^{c_0n}$ for $\varepsilon<c_0$, every $y$) is used correctly with $\varepsilon^2$, the layer-cake computation is right ($q\le\beta n/2$); the quoted comparison (5.2) of [GPV11] is stated there for $p\le n/2$, and in its source for integers: R1. Second proof: R2 |
| Proposition 2.5 (Gaussian correlation) | VALID | Royen's Theorem 1 is about multivariate gamma laws; the form used here is Theorem 1 of Latała–Matlak: R4 |
| Lemma 3.1: $\gamma_n(A_p)\ge e^{-C'p}$ | VALID | $\xi=N_p(Y)^{-p}$, $\mathbb E\xi=a_p^{-p}$, $\mathbb E\xi^2=b_p^{-2p}\le\alpha^{2p}(\mathbb E\xi)^2$, Paley–Zygmund $\ge\frac14\alpha^{-2p}$; $\{\xi\ge\frac12a_p^{-p}\}=\{N_p\le2^{1/p}a_p\}$. $\mathbb E\xi^2<\infty$ since $2p<n$ |
| Lemma 3.2: $\gamma_n(A)\ge e^{-2C'c_0n}$ | VALID | $\sum_{p\in\mathcal D}p\le2\max\mathcal D$; the $A_p$ are closed, convex, symmetric |
| Lemma 3.3 (good points in every $F$, $\dim F=d\ge\beta n$) | VALID | $\gamma_F(A\cap F)\ge\gamma_n(A)$ by Prékopa–Leindler; $|A\cap F|\ge(2\pi)^{d/2}\gamma_F(A\cap F)$, so $\mathrm{vrad}_F(A\cap F)\ge c\sqrt d\,e^{-2C'c_0/\beta}$; $\mathrm{vrad}_F(B_p\cap F)\le C\varepsilon\sqrt n$ for $p\le d$; $|\mathcal D|(C_\beta\varepsilon)^{\beta n}<1$ for all $n$ if $C_\beta\varepsilon\le e^{-1/\beta}$. The quoted (3.15) of [GSTV15] reads: $|Z_q(\mu)|^{1/n}\ge c_2\sqrt{q/n}\,L_\mu^{-1}$, $1\le q\le n$, $\mu$ isotropic log-concave, $L_\mu$ with $\sup f_\mu$; it is applied correctly to the law of $P_FX/L_K$. Direct proof: R2 |
| Remark after Lemma 3.3 | **FALSE as written, harmless** | R6 |
| Lemma 3.4 (orthogonal family, any invertible $T$) | VALID | $\dim F_j=n-j>n/10$ for $j\le m-1<9n/10$; $1\in\mathcal D$ gives $\varepsilon\sqrt n\le|y_i|\le C\sqrt n$; the constants do not depend on $T$ |
| Lemma 3.5 (all $1\le q\le n$) | VALID | $p=2^{\lfloor\log_2q\rfloor}$; for $q>c_0n$ the ratio $q/p_0\le2/c_0$ |
| Proposition 3.6 ($p>n$) | VALID | recomputed: $\mathbb P(X_\theta\ge0)\ge2^{-n}$ from $m\ge-R$, $\mathbb P(X_\theta\ge R/2)\ge4^{-n}$, $R\le8\|X_\theta\|_n$ |
| Proof of Theorem 1.1, (1.1) | VALID | $a_i=Tv_i$ orthogonal, homogeneity; case $c_0n<1$: R5 |
| Tail form (1.2) | VALID | R5 |
| Section 4 (no full basis by the greedy method) | VALID | exponential law, cone; not needed |

*Universality.* The order of choice is: constants of Proposition 2.4 → $C_0$, $C'$ (Lemma 3.1; they stay valid if $c_0$ is decreased) → $c_0\le\frac1{10}$ → the lower bound for $\mathrm{vrad}_F(A\cap F)$ with $\beta=\frac1{10}$ → $\varepsilon$. There is no circle, and no constant depends on $n$, $K$, $T$, $F$ or $p$.

*Shorter path to the question itself.* For one direction the sets $B_p$ and the subspaces are not needed: Lemma 3.2 gives $|A|\ge(2\pi)^{n/2}\gamma_n(A)$, so $\mathrm{vrad}(A)\ge c\sqrt n$ and there is $y\in A$ with $|y|\ge c\sqrt n$. Then $\theta=y/|y|$ satisfies $\|\langle\cdot,\theta\rangle\|_p\le C\sqrt p\,L_K$ for $p\in\mathcal D$, and Lemma 2.2 and Proposition 3.6 give all $p\ge1$.

## 5. Repairs and independent derivations, in full

**R1 (formula (5.2) of [GPV11]).** The preprint quotes $I_{-q}(K)\simeq\sqrt{n/q}\,W_{-q}(Z_q(K))$ "for every $q$ with $1\le q<n$". [GPV11, (5.2)] states it for $1\le p\le n/2$, and the source [Paouris12b, Proposition 5.4, (49)] for **integers** $k<n$. The proof of Theorem 1.1 uses it only for $q=p$ and $q=2p$ with $p\in\mathcal D$, a power of 2, $2p\le n/2$. So it is covered. For real $p$ (stated in Proposition 2.4, not needed): with $k=\lfloor p\rfloor$ one has $Z_k\subset Z_p\subset Z_{k+1}\subset CZ_k$, and $W_{-q}$ decreases in $q$; so the estimates for $k$, $k+1$ (and $2k$, $2k+2$) give those for $p$. Or see R2.

**R2 (Proposition 2.4 and the volume of $B_p\cap F$ from published theorems).** Used:
(a) slicing [KL25, Theorem 1.2 and (5), (6)]: $L_K\le C$, and an isotropic log-concave density $g$ on $\mathbb R^k$ satisfies $g(0)^{1/k}\ge(2\pi e)^{-1/2}$ and $g(0)^{1/k}\le C$, so $\|g\|_\infty^{1/k}\le eC$, because $\|g\|_\infty\le e^kg(0)$ (Fradelizi, Arch. Math. 1997);
(b) Lutwak–Zhang 1997, Theorem B: $|D||\Gamma_p^*D|\le\omega_d^2$ for star bodies $D\subset\mathbb R^d$ and $1\le p\le\infty$, where $\|x\|_{\Gamma_p^*D}^p=\frac1{c_{d,p}|D|}\int_D|\langle x,y\rangle|^pdy$ and $\Gamma_p^*B_2^d=B_2^d$;
(c) the Bourgain–Milman inequality $\mathrm{vrad}(Z)\,\mathrm{vrad}(Z^\circ)\ge c$ for symmetric convex bodies (Invent. Math. 1987);
(d) [Paouris12b, Proposition 3.7]: $|Z_k(g)|^{1/k}\le Cg(0)^{-1/k}$ for centered log-concave densities $g$ on $\mathbb R^k$. (I rederived (d): with Ball's body $K'=K_{k+1}(g)$ and the monotonicity of $q\mapsto\big(\frac1{h(0)\Gamma(q)}\int_0^\infty r^{q-1}h\,dr\big)^{1/q}$ for log-concave $h$ on $[0,\infty)$ one gets $g(0)|K'|\le C^k$ and $Z_k(g)\subset C\,\mathrm{conv}(K'\cup-K')$, and $|\mathrm{conv}(K'\cup-K')|\le2^k|K'|$ by Rogers–Shephard, as $0\in K'$.)

*Lemma A.* Let $\nu$ be a probability measure on $\mathbb R^d$ with density $\le M$, $1\le p\le d$, and let $D=Z_p(\nu)^\circ=\{y:\int|\langle x,y\rangle|^pd\nu(x)\le1\}$ be bounded with interior points. Then $\mathrm{vrad}(D)\le CM^{1/d}/\sqrt p$.

*Proof.* Let $B=\Gamma_p^*D$. Average the inequality that defines $D$ over $y\in D$: $\int\|x\|_B^pd\nu(x)\le1/c_{d,p}$. Among the densities $\le M$ the integral of $\|x\|_B^p$ is smallest for $M\mathbf 1_{rB}$, $M|B|r^d=1$, and then it is $\frac d{d+p}r^p$. So $r^p\le\frac{d+p}{d\,c_{d,p}}=\big(\frac{d+p}d\big)^2/m_p$, where $c_{d,p}=\frac d{d+p}m_p$ and $m_p=\int_{S^{d-1}}|u_1|^pd\sigma=\frac{\Gamma(d/2)\Gamma((p+1)/2)}{\sqrt\pi\,\Gamma((d+p)/2)}$. As $\Gamma(\frac{d+p}2)\le\Gamma(\frac d2)(\frac{d+p}2)^{p/2}$, we get $m_p^{1/p}\ge c\sqrt{p/d}$ for $1\le p\le d$, so $r\le C\sqrt{d/p}$. By (b) $|D|\le\omega_d^2/|B|=\omega_d^2Mr^d$, that is $\mathrm{vrad}(D)\le\omega_d^{1/d}M^{1/d}r\le CM^{1/d}/\sqrt p$. $\square$ (Tested numerically: Gaussian measures up to $d=1000$, the square, the product of two one-sided exponential laws.)

*Volume of $B_p\cap F$.* Let $\nu_F$ be the law of $P_FX/L_K$; it is isotropic and log-concave on $F$, $\dim F=d$, so by (a) its density is at most $C^d$. We have $B_p\cap F=\varepsilon\sqrt{np}\,Z_p(\nu_F)^\circ$, and Lemma A gives $\mathrm{vrad}_F(B_p\cap F)\le C\varepsilon\sqrt n$ for $1\le p\le d$. This replaces (3.15) of [GSTV15] and the Blaschke–Santaló inequality in the proof of Lemma 3.3.

*Proposition 2.4, lower bounds, all real $1\le p\le n/2$.* $W_{-q}(Z)$ decreases in $q$, and $W_{-n}(Z)=1/\mathrm{vrad}(Z^\circ)$. By Lemma A with $d=n$, $M=1$ and by $L_K\le C$
$$W_{-p}(Z_p(K))\ge W_{-2p}(Z_p(K))\ge W_{-n}(Z_p(K))=1/\mathrm{vrad}(Z_p(K)^\circ)\ge c\sqrt p\ge c'\sqrt p\,L_K .$$

*Upper bounds.* Let $1\le k\le n$ be an integer. As $P_FZ_k(K)=L_KZ_k(\nu_F)$ for $F\in G_{n,k}$,
$$\int_{S^{n-1}}h_{Z_k(K)}^{-k}d\sigma=\int_{G_{n,k}}\int_{S_F}h_{P_FZ_k(K)}^{-k}d\sigma_F\,d\mu(F)=L_K^{-k}\int_{G_{n,k}}\mathrm{vrad}\big(Z_k(\nu_F)^\circ\big)^kd\mu(F).$$
By (d) and (a) $|Z_k(\nu_F)|^{1/k}\le C$, that is $\mathrm{vrad}(Z_k(\nu_F))\le C\sqrt k$, and by (c) $\mathrm{vrad}(Z_k(\nu_F)^\circ)\ge c/\sqrt k$. So $W_{-k}(Z_k(K))\le C\sqrt k\,L_K$. For real $p$ let $k=\lfloor p\rfloor$; as $Z_p(K)\subset CZ_k(K)$, $W_{-2p}(Z_p(K))\le W_{-p}(Z_p(K))\le W_{-k}(Z_p(K))\le C\,W_{-k}(Z_k(K))\le C\sqrt p\,L_K$. $\square$

This is Proposition 2.4 in the full range $1\le p\le n/2$. No small-ball theorem and no negative moments of $|X|$ are used, and $c_0=\frac1{10}$ is allowed in the whole proof of Theorem 1.1.

**R3 (Lemma 2.3).** The factor is $\sqrt2\,\big(\Gamma(x+s)/\Gamma(x)\big)^{1/(2s)}$, $s=\frac q2$, $x=\frac{n-q}2\ge\frac n4$, $x+s=\frac n2$. From $\log t-\frac1t<\psi(t)<\log t$ for the digamma function, $(xe^{-1/x})^s\le\Gamma(x+s)/\Gamma(x)\le(x+s)^s$ for all $s>0$; so the factor is between $c\sqrt n$ and $\sqrt n$. (Wendel's inequality is for $0<s<1$ and would have to be iterated.)

**R4 (Gaussian correlation).** Royen's Theorem 1 with $2\alpha=1$ gives $\mathbb P(|X_i|\le t_i,\ i\le n)\ge\mathbb P(|X_i|\le t_i,\ i\le n_1)\,\mathbb P(|X_i|\le t_i,\ i>n_1)$ for Gaussian vectors with non-singular correlation matrix, and by continuity for all centered Gaussian vectors. A closed symmetric convex set is a decreasing limit of finite intersections of slabs $\{|\langle x,v_i\rangle|\le t_i\}$; this gives $\gamma_n(A\cap B)\ge\gamma_n(A)\gamma_n(B)$. Written out in Latała–Matlak, Theorems 1 and 2. Induction gives finite families.

**R5 (small $n$; tails).** If $c_0n<1$, take any orthonormal basis: for $1\le p\le n<1/c_0$ Lemma 2.2 gives $c\|X_\theta\|_2\le\|X_\theta\|_1\le\|X_\theta\|_p\le(C/c_0)\|X_\theta\|_2$, and $1\le\sqrt p\le c_0^{-1/2}$; Proposition 3.6 covers $p>n$. *Lower tail in (1.2):* let $\|X_\theta\|_p\ge c\sqrt p\,\|X_\theta\|_2$ ($p\le n$, $c\le1$) and $t\ge1$, $p=4t^2/c^2\le n$. Then $\frac12\|X_\theta\|_p\ge t\|X_\theta\|_2\ge t\,\mathbb E|X_\theta|$, and by Paley–Zygmund and Lemma 2.2 $\mathbb P(|X_\theta|\ge\frac12\|X_\theta\|_p)\ge\frac14(\|X_\theta\|_p/\|X_\theta\|_{2p})^{2p}\ge\frac14(2C)^{-2p}\ge e^{-C't^2}$. This is the range $1\le t\le c'\sqrt n$.

**R6 (remark after Lemma 3.3).** It says that for $F=\mathbb R^n$ "the terms end up canceling each other", so that slicing is needed only for proper subspaces. But for $F=\mathbb R^n$ one has $L_{\mu_F}=L_K$, and the displayed bound is $\mathrm{vrad}(Z_p(K))\ge c\sqrt p\,L_K/L_K=c\sqrt p$, while the proof needs $c'\sqrt p\,L_K$. So $L_K\le C$ is used for $F=\mathbb R^n$ too (and also in Proposition 2.4). The remark is not used.

**R7 (locators).** [Ball88] has no "Theorem 1" on this; the concavity of $f^{1/(n-1)}$ is Brunn's theorem (in that paper only a remark in Section 5; its Lemma 2 gives log-concavity). In the 2018 edition of Vershynin's book sub-gaussian properties are in Section 2.5, not 2.6.

## 6. The weakest points, and why they hold

1. *Scales $p$ close to $n$.* The estimate $\gamma_n(A_p)\ge e^{-C'p}$ needs $W_{-2p}(Z_p(K))\simeq W_{-p}(Z_p(K))$ up to $p=cn$. For general symmetric bodies such a regularity fails (ellipsoids). Here it follows from the slicing theorem (R2).
2. *Intersection of $\log n$ sets.* Any loss of a constant factor in the sets per step would be fatal. The Gaussian correlation inequality has no loss, and $\sum_{p\in\mathcal D}p\le2c_0n$ keeps the total at $e^{-Cn}$.
3. *Removing the small sets $B_p$ in every subspace of dimension $\ge n/10$.* This needs an upper bound for $|Z_p(K)^\circ\cap F|$ for every $F$, so slicing for all marginals of $K$, and $p\le\dim F$. Both hold.
4. *Orthogonality in the original position.* The vectors are orthogonal after the map $T$. The construction only uses that $F_j$ has dimension $n-j$, so no constant depends on $T$.
5. *$p>n$.* This is the only step that needs a convex body and not only a log-concave measure; it is elementary.

*Attempts to refute.* Exact even moments of $X$ uniform on the cross-polytope and on the regular simplex, $n=16,\dots,16384$, all even $p\le n$: for flat directions ($\theta_i=\pm n^{-1/2}$; for the simplex in barycentric coordinates with equal numbers of both signs) $\|X_\theta\|_p/(\sqrt p\,\|X_\theta\|_2)$ stays in $[0.45,0.71]$ (cross-polytope) and $[0.50,0.71]$ (simplex); for $\theta=e_1$ in the cross-polytope it grows like $0.18\sqrt n$. Flat orthogonal families exist (Hadamard matrices), so the theorem is consistent with both extremal examples. The cone of Section 4 has only one bad axis. No contradiction with the known $\sqrt{\log n}$ for typical directions, because $\Theta$ is chosen.

## 7. Provenance and reception

Two named authors, one an established researcher in the field. No disclosure of automated assistance. Citations found today: arXiv:2608.10241 (A. Giannopoulos, M. Pafis, N. Tziotziou, 10 August 2026) and arXiv:2609.27757 (A. Hmadi, D.-M. Liakopoulos, 15 August 2026). The first one says that Letwin and Mikulincer "answered Milman's question affirmatively", and gives in Theorem 1.1 a variant: $|\Psi_2(K)|^{1/n}\le C|Z_2(K)|^{1/n}$. I read this proof: it uses Proposition 2.4 and Lemma 3.1 of the preprint, the Gaussian correlation inequality and the Blaschke–Santaló inequality; it is correct, but it is not independent of the preprint. I found no objection.
Published among the sources that matter: Klartag–Lehec (Geom. Funct. Anal. 2025), Royen 2014 with the exposition of Latała–Matlak (Lecture Notes in Math. 2169, 2017), Paouris (Trans. Amer. Math. Soc. 2012), Giannopoulos–Paouris–Valettas (Contemp. Math. 2011), Giannopoulos et al. (Trans. Amer. Math. Soc. 2015), Lutwak–Zhang (J. Differential Geom. 1997). Bizeul's small-ball theorem (arXiv:2501.06854) is listed in the preprint as "to appear" in Ann. Probab.; by R2 it is not needed.

## 8. Proposed text for the sheet

> **Solved (preprint; proof checked independently twice by this project).** Letwin and Mikulincer [LM26, Theorem 1.1]: for every centered convex body $K\subset\mathbb R^n$ of volume one there is an orthonormal set $\Theta$, $|\Theta|\ge9n/10$, with $\|\langle\cdot,\theta\rangle\|_{\psi_2}\le C\|\langle\cdot,\theta\rangle\|_2$ for all $\theta\in\Theta$, $C$ universal; also $\|\langle\cdot,\theta\rangle\|_p\ge c\sqrt p\,\|\langle\cdot,\theta\rangle\|_2$ for $1\le p\le n$. For isotropic $K$, $\|\langle\cdot,\theta\rangle\|_2=L_K\le C$ by the slicing theorem [KL25], so (1.1) holds for at least one (even $9n/10$ orthonormal) $\theta$ with a universal constant. It does not hold for most $\theta$ (cross-polytope, Bobkov–Nazarov 2003). A variant of the proof is in [GPT26, Theorem 1.1]. Open: a full orthonormal basis of such directions for isotropic $K$ (conjecture in [LM26]; with $C\sqrt{\log n}$ in [GPT26]).

- [LM26] B. Letwin, D. Mikulincer, *Dimension-free Gaussian tail estimates for linear functionals on convex bodies*, arXiv:2605.10939v1 (11 May 2026).
- [KL25] B. Klartag, J. Lehec, *Affirmative resolution of Bourgain's slicing problem using Guan's bound*, Geom. Funct. Anal. **35** (2025), 1147–1168, doi 10.1007/s00039-025-00718-w.
- [GPT26] A. Giannopoulos, M. Pafis, N. Tziotziou, *Geometry of the subgaussian body of an isotropic convex body*, arXiv:2608.10241 (10 August 2026).

## 9. Comparison with the first report

Not done: the task says not to open `deep_check_N102_A.md`. The comparison (step 7 of the rules) is left to the coordinator.
