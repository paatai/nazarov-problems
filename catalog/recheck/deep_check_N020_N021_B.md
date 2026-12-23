Curated by Paata Ivanisvili

# Second independent line-by-line reading: M. Pavlov, "Entropy packing and the separated Orlicz bump conjecture" (N020, N021)

Reader B. Started 22 December 2026, 01:05 PT. Verdict written before the first reading (`deep_check_N020_N021_A.md`) or any file in `targets/separated-bumps/` was opened. The two sheets were read, because they are named in the task; they contain our own shorter proof of the same theorem, and nothing from it is used here.

## 1. Verdict

**Theorem 1.1 is completely proved: VALID, no gap. N020 and N021 are answered in full by it.** The proof is complete for all Young functions $A,B$ with $\overline B\in B_p$, $\overline A\in B_{p'}$ (no doubling, no regularity), all $1<p<\infty$, all $\omega$-Calderón–Zygmund operators with Dini $\omega$. No repair is needed. Two short remarks connect the theorem with the exact wording of N020 (Section 3, A and C); both are proved here.

| Problem | Verdict | Source |
|---|---|---|
| N020 (separated bump conjecture, $p=2$, $\Phi$ convex increasing, $\int_1^\infty dt/\Phi<\infty$) | **SOLVED** (preprint) | Theorem 1.1 with $p=2$, $A(s)=B(s)=\Phi(s^2)$ |
| N021 (Theorem 3.1 of Nazarov–Reznikov–Volberg without the condition on $\varepsilon$) | **SOLVED** (preprint) | the same |

**Source.** M. Pavlov, *Entropy packing and the separated Orlicz bump conjecture*, preprint, version 1.0, 12 pages, Zenodo, DOI 10.5281/zenodo.25449018. File `Separated_Orlicz_Bumps.pdf`, 511592 bytes, md5 `302e912ceac094b52ba45046be1fdd6c` (equal to the checksum shown by Zenodo). All 12 pages were read, in the text layer and as images.

**Theorem 1.1 (verbatim).** "Let $1<p<\infty$. Assume (1) and (2). Then every Calderón–Zygmund operator $T$ in the usual class admitting pointwise sparse domination by $L^1$ averages satisfies $\|T(f\sigma)\|_{L^p(w)}\le C\|f\|_{L^p(\sigma)}$. The constant depends only on the exponent, dimension, operator, the bump functions and the two bump characteristics." Here

$$K_\sigma=\sup_R\langle w\rangle_R^{1/p}\|\sigma^{1/p'}\|_{B,R}<\infty,\ \overline B\in B_p\quad(1),\qquad K_w=\sup_R\|w^{1/p}\|_{A,R}\langle\sigma\rangle_R^{1/p'}<\infty,\ \overline A\in B_{p'}\quad(2),$$

over all cubes; weights are positive almost everywhere and locally integrable; $\Psi\in B_r$ means $\int_1^\infty\Psi(t)t^{-r-1}dt<\infty$.

## 2. Table of the proof

Notation of the paper: $q=p-1$, $\Phi(t)=B(t^{1/p'})$, $\gamma(t)=\Phi(t)/t$, $G=\int_0^\infty\gamma(2^L)^{-q}dL$, $d\mu=\sigma dx$, $u_R=\langle\sigma\rangle_R$, $\lambda_R=\|\sigma\|_{\Phi,R}$, $\hat\rho_R=\lambda_R/u_R$.

| Item | Verdict | What I checked |
|---|---|---|
| §2.1 normalization $B_0=B+s^{p'}$ | VALID | $\int_t^{2t}\overline B(r)r^{-p-1}dr\ge2^{-p-1}\overline B(t)t^{-p}$ gives $\overline B(t)=o(t^p)$; with $t=s^{p'-1}$, $(p'-1)p=p'$, Young's inequality gives $B(s)\ge s^{p'}/2$ for large $s$. Norms change by the factor $1+2C_B$; $\overline{B_0}\le\overline B$. |
| (6), (7) | VALID | $\Phi(\sigma/\lambda)=B(\sigma^{1/p'}/\lambda^{1/p'})$, so $\lambda_R=\|\sigma^{1/p'}\|_{B,R}^{p'}$; $\Phi(t)\ge t$ gives $\lambda_R\ge u_R>0$; $\lambda_R<\infty$ because $\langle w\rangle_R>0$. $\int_R\gamma(\sigma/\lambda_R)\sigma=\lambda_R\int_R\Phi(\sigma/\lambda_R)\le\lambda_R\lvert R\rvert$. |
| (8) $\gamma(2^{L-h})\le2^{h/p}\gamma(2^L)$ | VALID | $B(2^{L/p'})\ge2^{h/p'}B(2^{(L-h)/p'})$ and $1-1/p'=1/p$. |
| Lemma 2.1 ($G<\infty$) | VALID | $G=\frac{p'}{\log2}\int_1^\infty\beta^{-q}\frac{ds}s$, $\beta=B(s)/s^{p'}$. $t_n=2B(s_n)/s_n$, $\overline B(t_n)\ge s_nt_n-B(s_n)=B(s_n)$, so $\int_{t_n}^{2t_n}\overline Bt^{-p-1}\ge2^{-2p-1}\beta(s_n)^{-q}$ (used: $p'(p-1)=p$). In a group $t_n\in[2^h,2^{h+1})$: $\beta(s_n)\ge\frac12 2^{(l-n)(p'-1)}\beta(s_l)$, and $(p'-1)q=1$ gives a geometric series. Overlap 2. No doubling is used. |
| Lemma 2.2 (window) | VALID | Two bad sets of mass $\le\mu(R)/16$ each. $s=\log_2(\sigma/\ell)>-4$, $a<v<a+2$; $n=\lfloor s\rfloor$: $0\le(s-v)-(n-a-2)<3$, so $\gamma(2^{n-a-2})\le2^{3/p}2^{a+5}$. $\lfloor\log_2\ell+s\rfloor-\lfloor\log_2\ell\rfloor-n\in\{0,1\}$. |
| (10) | VALID | $n\in K_a$, $n-a-2\ge1$: $\gamma\le2^{1/p}C_02^a$ on $[n-a-3,n-a-2]\subset[0,\infty)$; at most $a+7$ other $n$. Tonelli with $\sum_{a:\,g\le C_12^a}2^{-qa}\le C_pg^{-q}$, $g\ge1$. |
| §3.2 stretches, levels, ranks, (11) | VALID | $u_R\le2u_P$ in the stretch (otherwise $R$ lies in a smaller principal cube). Rank-$(j+1)$ cubes lie in the proper $S$-descendants of rank-$j$ cubes, so (3) halves the volume. $\mu(E_P)\le2\ell_{P,m}\cdot2^{1-j}\lvert P\rvert=2^{2-m-j}\mu(P)$. |
| (12), (13) | VALID | (12) is Lemma 2.2 with $\ell=\ell_{P,m}$. On a principal chain $\log_2\ell_{P,m}$ grows by more than 1 per step, so its integer part takes each value at most once: at most $2\lvert K_a\rvert$ members $P\ni x$ have $Y(x)\in I_P$. |
| Theorem 3.1, case $\varepsilon>e^{-4}$ | VALID | $\sum\mu(E_P)\le\frac87\cdot2M_a\mu(Q)\le\frac{16}7e^2\sqrt\varepsilon M_a\mu(Q)$. |
| Step 1, (15) | VALID | $\mu(E_P\cap\{Y=b\})\le\sqrt\varepsilon\,\mu(P\cap\{Y=b\})$ and (13). |
| Step 2, (16) | VALID | $r>\sqrt\varepsilon$, $e_P\le\varepsilon\le e^{-4}$: $D(r\Vert e_P)\ge2r-r$, because $(1-r)\log(1-r)\ge-r$. |
| Step 3, (17), (18) | VALID | A carrier $R$ of $P$ that meets a principal child $P'$ cannot lie in $P'$ (its owner would be $\subseteq P'$), so $P'\subset R\subset E_P$. Hence $\{P'\}\cup\{\text{remainder}\cap E_P,\text{remainder}\setminus E_P\}$ refines $\{E_P,P\setminus E_P\}$ and conditional entropy drops. In the forest $\{P\subseteq R_0\}$ every nonmaximal member is a child of a member, so the sum telescopes. |
| Step 4, (19)–(22) (restart) | VALID | (20): the next roots are disjoint and more than half of each lies in $\{Y\notin I\}$, of mass $\le\mu(R_0)/8$ in $R_0$. Sum over generations $\le\frac43\mu(Q)$. A carrier that satisfies (19) lies in a next root, so assigned non-root carriers satisfy the opposite inequality; $1-\frac12-\frac18=\frac38$. |
| Step 5 | VALID | Ownership: $R\subsetneq R_0$ carriers imply $P(R)\subsetneq R_0$. High part: for each root, all $P\subseteq R_0$ are charged with the full $E_P$ and the alphabet of the root; bound $\mu(R_0)\log(2M_a+1)$. The same $P$ may be charged by several roots; this is paid by (21). Low part: every carrier belongs to one root only, so the sum is at most (15). Total: $\bigl(\frac43+\frac{32}9\log(2M_a+1)+\frac{16}3\sqrt\varepsilon M_a\bigr)\mu(Q)$. |
| (23), (24) | VALID | $K_\sigma^p=\sup\langle w\rangle_R\lambda_R^q$ since $p/p'=q$. (24): Lemma 2.2 with $\ell=u_P/2$, the argument of (13), and (10). |
| (25), (26) | VALID | $H_i=u_{P_i}a_{P_i}$; if $H_i>2^{-n/2}M$ then $a_{P_i}>2^{n/2}$; Hölder with $a_i^{1/p}H_i\cdot a_i^{-1/p}$ and $p'/p=1/q$. Hölder with weights $(1+m)^{-2}$: the exponent of $1+m$ is $2(p+1)-2=2p$. $N^{p+1}\le(p+1)\sum_{k\le N}k^p$. |
| §4.2, (27)–(30) | VALID | Short ranks: $\ell^pw(P)\le2^{-pm}u_P^{p-q}\lvert P\rvert\hat\rho_P^{-q}=2^{-pm}\pi_P$. Long ranks: $k=j+D$; $w(U\cap R)\le w(R)$ gives the first bound, $D$ applications of (3) and $\hat\rho\ge1$ the second. $D$ depends on $m,k,p$ only, so for fixed $(m,k)$ the rank $j$ is the same for all $P$ and Theorem 3.1 applies. |
| §4.3, (31)–(34) | VALID | $m+j=k-\lceil(p+4)\log_2(1+k)\rceil-2$, so $\sqrt\varepsilon\le C2^{-k/2}(1+k)^{(p+4)/2}$; fewer than $k$ values of $m$. (32): at most $1+D/q$ terms plus a geometric series. (33): $k^p(1+k)^{-(p+4)}\le(1+k)^{-4}$, $\log(1+G)\le G$. |
| Theorem 1.2 | VALID | (34), scaling, and: $Q\notin S$ is treated by the maximal cubes of $S$ in $Q$; infinite $S$ by finite subfamilies (they inherit (3)) and monotone convergence. The constant is $C_p(1+G)$, independent of $S$, $Q$, $\sigma$, $w$. |
| §5, sparse to strongly sparse | VALID | Layers $1,\dots,N$ below $P$ have nonincreasing volumes with sum $\le\eta^{-1}\lvert P\rvert$; so layer $N$ has volume $\le\frac12\lvert P\rvert$ if $N\ge2/\eta$. |
| §5, testing theorem | VALID (imported) | Statement compared with the sources and re-proved for finite families in Section 5 below. |
| §5, infinite families, density, operators | VALID | Finite exhaustion, each $S^{(n)}$ decomposed separately into $N$ classes; bound independent of $n$. $f_M\to f$ in $L^p(\sigma)$. Sparse families depend on $f$, the constants $C_T,\eta$ do not. |
| Theorem 1.1 | **VALID** | $\|T(\cdot\,\sigma)\|\le C(K_\sigma+K_w)$ with $C=C(p,d,T,A,B)$. |

## 3. Match with the questions

**N020, verbatim:** "suppose (5) holds for all intervals (cubes), and suppose $\Phi$ satisfies integrability condition (4), then any Calderón–Zygmund operator is bounded from $L^2(u)$ into $L^2(v)$ in the sense (1)" [Nazarov–Reznikov–Volberg, §1.2; source text of arXiv:1306.2653v4 compared]. There $u,v$ are "positive almost everywhere"; (1) is $\|T(fu)\|_{L^2(v)}\le C\|f\|_{L^2(u)}$ for $f\in C_0^\infty$; (4): "$\Phi$ is convex increasing function such that $\int_1^\infty dt/\Phi(t)<\infty$"; (5): $\|u\|_{L^\Phi_I}\langle v\rangle_I\le C$ and $\langle u\rangle_I\|v\|_{L^\Phi_I}\le C$.

Take $p=2$, $\sigma=u$, $w=v$, $A(s)=B(s)=\Phi(s^2)$. Then $\|\sigma^{1/2}\|_{B,R}^2=\|u\|_{L^\Phi_R}$, so (5) says $K_\sigma^2,K_w^2\le C$. The remaining points:

- **A. (4) implies $\overline B\in B_2$ for every $\Phi$ (no doubling).** The preprint does not state this. Proof. We may assume $\Phi(0)=0$: if $0<\Phi(0)<1$, then $(\Phi-\Phi(0))/(1-\Phi(0))$ defines the same norms; if $\Phi(0)=1$, use $\Phi-1$, which does not increase them; if $\Phi(0)>1$, all norms are infinite. This does not change the convergence of the integral at infinity, and only that is used. $\Phi(t)/t$ is nondecreasing and, since the integral converges, unbounded. So $B(s)/s=s\cdot\Phi(s^2)/s^2$ is nondecreasing and tends to $\infty$. Put $s(t)=\sup\{s:B(s)\le st\}<\infty$. For $s>s(t)$ we have $st-B(s)<0$, hence $\overline B(t)\le t\,s(t)$, and $s(t)=\lvert\{s>0:B(s)/s\le t\}\rvert$. Fix $s_0\ge1$ with $\Phi(s_0^2)>0$. By Tonelli
$$\int_1^\infty\frac{\overline B(t)}{t^3}dt\le\int_1^\infty\frac{s(t)}{t^2}dt=\int_0^\infty\min\Bigl\{1,\frac s{B(s)}\Bigr\}ds\le s_0+\int_{s_0}^\infty\frac{s\,ds}{\Phi(s^2)}=s_0+\frac12\int_{s_0^2}^\infty\frac{dt}{\Phi(t)}<\infty .\qquad\square$$
- **B. Local integrability and infinite averages.** The preprint assumes that weights are locally integrable. In N020 this follows from (5): $\langle v\rangle_I>0$, so $\|u\|_{L^\Phi_I}<\infty$, and $\Phi(t)\ge c(t-t_0)$ with some $c>0$ gives $\langle u\rangle_I<\infty$. In the same way $\langle v\rangle_I<\infty$. So for positive weights no product $0\cdot\infty$ occurs. (If one also admits weights that vanish on sets of positive measure, with $0\cdot\infty=0$, the proof still works: cubes $R$ with $\sigma(R)w(R)=0$ contribute nothing to $\int(\mathcal A_{S,Q}\sigma)^pdw$ and can be deleted from $S$; for the other cubes $0<\lambda_R<\infty$.)
- **C. The meaning of $T(fu)$.** In the preprint $T(f\sigma)$ is first defined for $f\sigma\in L^\infty_c$ and then extended by density. For $f\in C_0^\infty$ and $u\in L^1_{\rm loc}$ the usual definition is by the weak type $(1,1)$ bound. Both agree: $f_M=f1_{\{u\le M\}}$ gives $f_Mu\to fu$ in $L^1$, so $T(f_Mu)\to T(fu)$ in measure and almost everywhere along a subsequence, and Fatou's lemma gives $\|T(fu)\|_{L^2(v)}\le\liminf\|T(f_Mu)\|_{L^2(v)}\le C\|f\|_{L^2(u)}$.
- **D. Operators.** Standard kernels (Hölder smoothness) and Dini kernels are covered.

So nothing of N020 stays open. The theorem also contains Conjecture 1 of Cruz-Uribe, Reznikov and Volberg word for word (their $u,v$ correspond to $w,\sigma^{1-p}$).

**N021, verbatim:** "the last condition in the statement of the theorem is actually an important restriction. This is the restriction one would wish to get rid of. Or to prove that it is actually needed." The condition is $\int^\infty\varepsilon(t)dt/t<\infty$ in Theorem 3.1. The conclusion of Theorem 3.1 is (1), its bump hypothesis is (5), and $\Phi$ satisfies (4). By N020 the conclusion holds for every such $\Phi$; $\Phi_0$, $\varepsilon$ and the regularity of $\Phi$ are not needed. Answer: the restriction can be removed.

*Not contained in the preprint:* the weak type inequality from one bump condition (Theorem 3.2 of the source without $\varepsilon$, Conjecture 2 of Cruz-Uribe, Reznikov and Volberg). It is not part of N020 or N021. It follows from Theorem 1.2, applied to $(w,\sigma,p',A)$, and the weak type testing theorem of Lacey, Sawyer and Uriarte-Tuero (Theorem 1.8 in arXiv:0911.3437).

## 4. The five weakest points, and why they hold

1. **The restart argument and double counting (Theorem 3.1, Steps 4 and 5).** One principal cube $P$ can lie in many nested roots, and its information $\mu(P)\mathsf I_P(Z_I;1_{E_P})$ is used once for every such root, each time with another alphabet. This is legitimate: for each root the telescoping sum is bounded by $\mu(R_0)\log(2M_a+1)$, whatever happens inside, and the masses of the roots form a geometric series. The low-information part must not be repeated, and it is not: there every carrier is counted once, with its own alphabet $I_P$.
2. **Refinement in (17).** Everything depends on the fact that a principal child of $P$ is contained in $E_P$ or disjoint from it. This would be false for a union of cubes that do not belong to the stretch of $P$. It holds because the owner of a carrier is the smallest principal cube that contains it.
3. **Uniform rank in Section 4.2.** Theorem 3.1 needs one rank $j$ and one level $m$ for all $P$ at the same time. The shift $D$ in (27) depends only on $(m,k)$, so $j=k-D$ is the same for all $P$. The price of the shift is the factor $2^{-D}$ against $k^p(1+m)^{2p}$ and against the number of ratio classes; (27) is chosen so that $\sum2^{-D}(1+D)^2k^p(1+m)^{2p}<\infty$. The estimate at the borderline is exactly where earlier methods lost a logarithm; here the loss is $\log(1+M_a)\lesssim1+a+\log(1+G)$, and only $\lesssim1+D$ classes $a$ matter.
4. **Irregular Young functions.** $\gamma$ need not be monotone and $B$ need not be doubling. Only (8) and Lemma 2.1 are used. In Lemma 2.1 the passage from $\overline B\in B_p$ to $G<\infty$ is proved without doubling; the grouping of the $n$ with $t_n$ in one dyadic interval is necessary (for $B$ linear on long intervals many $t_n$ are comparable), and it is done correctly.
5. **Too strong a conclusion?** Li's strengthening of the conjecture (a smaller quotient of norms in place of the Orlicz norm) is false (Y. Wu, arXiv:2612.24322). Does the proof also "prove" this? No. It uses Lemma 2.2: at least $7/8$ of the mass of $R$ lies in a window of $2M_a$ dyadic levels that is determined by $u_R$ and $a$. For Li's quotient $\langle\sigma\rangle_R^{1/p}/\|\sigma^{1/p}\|_{\overline B,R}$ this fails already for bounded quotients: let half of the mass of $\sigma$ have density comparable with $u_R$ and let the other half be concentrated at an arbitrary height; the first half alone keeps the quotient bounded. So the proof stops at the right place. The proof is also consistent with the necessity of the integral condition (Treil and Volberg, Section 9 of arXiv:1408.0385): $G=\infty$ makes (24) empty.

## 5. Imported theorems

- **Sparse domination.** A. K. Lerner, New York J. Math. 22 (2016), 341–349, Theorem 3.1: $\omega$-Calderón–Zygmund operators ($L^2$ bounded, size and smoothness conditions, $\omega$ increasing, subadditive, $\omega(0)=0$, Dini), $f\in L^1$ with compact support, $\lvert Tf\rvert\le c_n(\|T\|_{2\to2}+C_K+\|\omega\|_{\rm Dini})\mathcal A_S\lvert f\rvert$ a.e., $S$ is $\frac1{2\cdot3^n}$-sparse. Remark 4.3 passes to $3^n$ dyadic grids. The hypotheses are those of §1.3 of the preprint. (Passage to grids: every $Q\in S$ lies in a grid cube $R$ with $\lvert R\rvert\le c_n\lvert Q\rvert$; at most $c_n/\eta$ cubes $Q$ share the same $R$, since the sets $E_Q$ are disjoint.) Compared with arXiv:1512.07247; I also read the short proof.
- **Testing theorem.** Quoted from T. S. Hänninen, T. P. Hytönen and K. Li, Potential Anal. 45 (2016), Section 1 (Theorem 1.2 of the arXiv version, due to Lacey, Sawyer and Uriarte-Tuero, Theorem 1.11 of their preprint): for $1<p\le q<\infty$ and two locally finite measures the norm of $f\mapsto\sum_Q\lambda_Q\int_Qf\,d\sigma\,1_Q$ is comparable with $\mathfrak T+\mathfrak T^*$. Compared with arXiv:1412.2593 and arXiv:0911.3437. For complete certainty (arbitrary nested grids, constants) I re-proved the case that is needed:

*Claim.* Let $S$ be a finite family of cubes, any two of them nested or disjoint, $\lambda_R\ge0$, $1<p<\infty$. Then $\sum_{R\in S}\lambda_R\int_Rf\sigma\int_Rgw\le C_p(\mathfrak T+\mathfrak T^*)\|f\|_{L^p(\sigma)}\|g\|_{L^{p'}(w)}$ for $f,g\ge0$.

*Proof.* Write $E^\sigma_Rf=\sigma(R)^{-1}\int_Rf\sigma$. Let $\mathcal F\subset S$ be the principal cubes of $(f,\sigma)$: the maximal cubes of $S$, and with $F$ the maximal $R\subsetneq F$ with $E_R^\sigma f>2E_F^\sigma f$. Let $\pi_{\mathcal F}(R)$ be the smallest member of $\mathcal F$ that contains $R$; then $E_R^\sigma f\le2E^\sigma_{\pi_{\mathcal F}(R)}f$. The averages double along chains, so $\sum_F(E_F^\sigma f)^p\sigma(F)\le C_p\|\sup_{R\ni x}E_R^\sigma f\|_{L^p(\sigma)}^p\le C_p\|f\|^p_{L^p(\sigma)}$. Define $\mathcal G$ in the same way for $(g,w)$. Consider the $R$ with $\pi_{\mathcal G}(R)\subseteq\pi_{\mathcal F}(R)$; the others are symmetric and give $\mathfrak T^*$. For $F\in\mathcal F$ let $S_F$ be the set of these $R$ with $\pi_{\mathcal F}(R)=F$, and $h_F=\sum_{R\in S_F}\lambda_R\sigma(R)1_R$. A child $F'$ of $F$ in $\mathcal F$ is disjoint from $R\in S_F$ or strictly inside $R$. So $h_F$ is constant on $F'$ and $\int h_Fgw=\int h_Fg_Fw$, where $g_F=g$ on $F$ minus its children, $g_F=E_{F'}^wg$ on the children $F'$ that lie in some $R\in S_F$, and $g_F=0$ on the other children. Hence the sum is at most $\sum_F2E_F^\sigma f\,\mathfrak T\sigma(F)^{1/p}\|g_F\|_{L^{p'}(w)}$. By Hölder it remains to see that $\sum_F\|g_F\|_{L^{p'}(w)}^{p'}\le C_p\|g\|^{p'}$. The parts outside the children are disjoint. If $F'$ is a child of $F$ inside $R\in S_F$, put $G'=\pi_{\mathcal G}(F')$. Then $E_{F'}^wg\le2E_{G'}^wg$ and $F'\subseteq G'\subseteq\pi_{\mathcal G}(R)\subseteq F$. For fixed $G'$ these $F'$ overlap at most twice: if $F_1'\subsetneq F_2'$ are two of them, then $G'\subseteq{\rm parent}(F_1')\subseteq F_2'\subseteq G'$, so $F_2'=G'$. Hence the sum is at most $C\|g\|^{p'}+2\cdot2^{p'}\sum_{G'}(E_{G'}^wg)^{p'}w(G')\le C_p\|g\|^{p'}$. $\square$

- **Entropy.** Only elementary facts: $0\le\mathsf H\le\log n$, nonnegativity of relative entropy, concavity of entropy.

## 6. Small remarks on the text (no effect on the proof)

- (4) $\Rightarrow\overline B\in B_2$ for $B(s)=\Phi(s^2)$ is not mentioned (proved in Section 3, A).
- $T(f\sigma)$ for general $f\in L^p(\sigma)$ is defined by density (Section 3, C).
- In (17) and (16) cells and bins of mass zero have to be omitted; the preprint says so for bins.
- Section 1.1 calls Young functions "increasing". Functions that vanish near $0$ are allowed; after the normalization $B(s)\ge s^{p'}$ this plays no role.
- The dependence of the constant on $K_\sigma,K_w$ is linear.

## 7. Numerical control (not used as an argument)

Own programs, one process at a time.

- **All displayed inequalities.** Random strongly sparse trees in dimension one, up to several hundred cubes, among them long chains and trees with rare, very dense, small cubes; $p\in\{1.3,2,4\}$; $\gamma(2^L)$ equal to $(1+L)^{1.5/q}$, to a borderline function with $\log\log$, to two powers of $2^L$, and to the function of a $B$ that is linear on very long intervals ($\gamma$ not monotone, $B$ not doubling). For every tree all objects of the proof were built (owners, levels, ranks, ratio classes, alphabets, roots, entropies). Tested with the explicit constants of Section 2: (3), (7), Lemma 2.2, the bound before (12), (12), (13), (16)–(18), (21), (22), the ownership claim of Step 5, (14) in its explicit form, (24), and (34) with the extremal $w$ allowed by the bump condition. Result: no violation in 182 trees (two runs of the final program), with 8696 carriers that are not roots and 121 restarts. The left side of (14) was at most $0.7\%$ of the explicit bound; the largest difference left minus right in (17) was $2\cdot10^{-14}$. In an earlier version two test functions overflowed; its runs are not counted.
- **Lemma 2.1 and Section 3, A,** for $p=1.5,2,3$ and four functions $B$: a log bump, two that are linear on very long intervals, and $e^{s^{p'}}-1$. Both inequalities hold: $G\le C_p\int_1^\infty\overline B(t)t^{-p-1}dt$ with the constant from the proof, $2^{4p+2}p'$ (observed quotient at most $11$), and $\int_1^\infty\overline B(t)t^{-p-1}dt\le\frac1{p-1}\int_0^\infty\min\{1,s/B(s)\}^{p-1}ds$.
- **Attempt to refute Theorem 1.2.** Chains $S=\{[0,2^{-k}):k\le N\}$, $\sigma$ constant on each $[2^{-k-1},2^{-k})$, extremal $w$, the borderline $\log\log$ bump; hill climbing over $\sigma$. Largest value found of $\int(\mathcal A_{S,Q}\sigma)^pdw\,/\,((1+G)\sigma(Q))$:

| $N$ | 10 | 20 | 40 | 80 | 160 |
|---|---|---|---|---|---|
| $p=1.5$ | 2.83 | 3.15 | 3.60 | 3.70 | 3.74 |
| $p=2$ | 4.29 | 4.87 | 5.35 | 5.47 | 5.53 |
| $p=3$ | 18.5 | 22.1 | 24.4 | 24.6 | 24.7 |

  The values level off, as the theorem predicts. (For large $N$ the search is short; the numbers are lower bounds for the suprema.)

## 8. Date, versions, reception

- Zenodo record 25449018: created 2026-12-20, 11:30 UTC (03:30 PT); version 1.0 is the only version; DataCite registration at the same minute; no later version, no erratum and no withdrawal on 22 December 2026, 01:06 PT. The PDF was produced on 16 December 2026 (08:24 UTC). One author, affiliation University of Plovdiv. Unrefereed. The preprint contains no statement about automated assistance.
- Earlier work: Y. Zhou, arXiv:2610.35949 (v1 of 24 October, v2 of 8 November 2026, no v3), quoted by the author as "Zhou studied the separated problem in $L^2$". Zhou proves the theorem for $p=2$ and a class of doubling $\Phi$, and in his Section 8 he proves the maximal estimate and the Carleson embedding for general $\Phi$ and states that he "outline[s] the remaining changes". So the first complete written proof for all $\Phi$ and all $p$ that I could find is Pavlov's.
- Searches on 22 December 2026, 01:10–01:20 PT: Zenodo (six phrases), DataCite titles, arXiv (ten queries), HAL (five queries), Crossref, MathOverflow, two web searches. No objection, no comment, no other complete proof. (OpenAlex could not be used, its daily budget was exhausted. A Zenodo record of 4 December 2026 with "separated-bump" in the title, on fractional commutators, was deleted by Zenodo; it does not concern Calderón–Zygmund operators.) Nobody has cited the preprint yet; it is two days old.

## 9. Proposed text for the sheets (applied at 01:29 PT)

N020: "Literature status: SOLVED (preprint): the conjecture is true; Pavlov [Pa, Theorem 1.1], for all Young functions and all $1<p<\infty$." Our progress: "found already solved in the literature [Pa]; the proof was checked independently twice by this project", followed by the credits for Zhou and the two things that stay on the sheet (shorter proof; weak type inequality, "not stated in these preprints"). N021: the same with "the restriction can be removed; case $p=2$". In the item on Pavlov's theorem the sentence on the pending second reading is replaced by "The proof was checked independently twice by this project, line by line, and no gap was found".

Bibliography entry (unchanged): M. Pavlov, *Entropy packing and the separated Orlicz bump conjecture*, unrefereed preprint, version 1.0 (public since 20 December 2026), Zenodo, DOI 10.5281/zenodo.25449018.

One correction of wording in the prepared index entries: the weak type inequality was called "new as far as we can tell". It is not stated in the literature as far as we can tell, but it follows in one line from Pavlov's Theorem 1.2 (public one day before our proof) and Theorem 1.8 of Lacey, Sawyer and Uriarte-Tuero. The entries now say this.

## 10. Comparison with the first reading (opened at 01:26 PT, after the first version of this report was saved at 01:25 PT, md5 `0b6c0f074e2d05d4e1fec08d06d60cbc`)

The verdicts agree in every row: no gap, no repair. The first reader is the author of a second proof with a similar idea and asked for a neutral second reader. Differences in content:

- The first report states that $\overline B\in B_2$ is equivalent to $\int^\infty dt/\Phi<\infty$, without proof. The direction that N020 needs is proved here in Section 3, A, without doubling. (The converse follows from Lemma 2.1.)
- Not discussed in the first report: local integrability and infinite averages (3, B), the meaning of $T(fu)$ (3, C), the test against Li's false conjecture (4, item 5).
- The first report uses the testing theorem as published. Here it is also proved for finite families (Section 5).
- Search: both found the same facts. The first report could use OpenAlex in part, this one could not.

## 11. Conclusion

Both readings are positive and independent. By the status rule of 21 December 2026 (two independent complete readings without a gap, no objection known) **N020 and N021 are SOLVED (preprint)**. The proof uses no formalization and no computation. If a serious objection becomes known, the status goes back.
