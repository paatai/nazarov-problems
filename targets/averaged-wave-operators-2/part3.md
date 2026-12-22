## 11. Corollaries, examples, and the case of rank two

**11.1. Theorem A, the cycle.** (c) ⟹ (d) is Lemma 4.1; the proof of (c) ⟹ (a) in Section 4 uses only the conclusion of Lemma 4.1, so it proves (d) ⟹ (a); (a) ⟹ (b) is trivial; (b) ⟹ (c) is proved in Sections 5 and 6. ∎

**11.2. Proof of Corollary A′.** We may assume that $\mathcal H_i$ is a reducing subspace of the multiplication by $z$ on $L^2(\mu_i;\ell^2)$ and extend $X$ by zero. Let $\mu_1'$, $\mu_2'$ be the restrictions of $\mu_1$, $\mu_2$ to the complement of the set in the definition of $\mu_{12}$. Then $\mu_1',\mu_2',\mu_{12}$ are mutually singular, and $\mu_i$ is equivalent to $\mu_i'+\mu_{12}$. The multiplication with the square root of a density is a unitary map that commutes with the multiplication by $z$. So it is enough to consider matrix entries, that is, bounded operators $X:L^2(\nu_1)\to L^2(\nu_2)$ with $\nu_1\in\{\mu_1',\mu_{12}\}$, $\nu_2\in\{\mu_2',\mu_{12}\}$. If $\nu_1\perp\nu_2$, every weak limit point $Y$ of the averages of $U_2^{\pm n}XU_1^{\mp n}$ satisfies $YU_1=U_2Y$, hence $Y=0$, so the averages tend to $0$. If $\nu_1=\nu_2=\mu_{12}$, use Theorem A. Conversely, if $\mu_{12}\ne0$ does not satisfy (c), then $L^2(\mu_{12})$ is unitarily equivalent to reducing subspaces of $U_1$ and of $U_2$, and Theorem A (b) ⟹ (c) gives an operator between these subspaces; extend it by zero. ∎

**11.3. Proof of Corollary A″.** (i) *Clusters.* Let $\varepsilon\in(0,1)$, $c\ge1$, and let $q\ge3$ be an integer with $2^{-q}\cdot4\pi\le\varepsilon$, $2^{q}\ge c$. For large $N$ let $2^n\le N<2^{n+1}$. The probability that $\xi_j\ne0$ for some $j$ with $n-q<j\le n+q$ is at most $\sum_{n-q<j\le n+q}\eta_j$, which tends to $0$. If all these $\xi_j$ vanish, the point $2\pi\sum\xi_j2^{-j}$ belongs to one of the closed intervals of length $2\pi2^{-n-q}\le\varepsilon/N$ whose left end points are the numbers $2\pi m2^{-(n-q)}$, $m\in\mathbb Z$. The mutual distances of these intervals are at least $2\pi2^{-(n-q)}-2\pi2^{-n-q}\ge\pi2^{q-n}\ge c/N$. So (d) holds. The measure has no atoms, since $\sup_{\omega}\prod_jP(\xi_j=\omega_j)=\prod(1-\eta_j)=0$ and a point has at most two binary expansions; it is singular, because by Theorem A measures with an absolutely continuous part do not satisfy (d) (or by Kakutani's theorem).
(ii) Let $R_r(x)=\mu(B(x,2r))/\mu(B(x,r))$ for $x\in\operatorname{supp}\mu$, $0<r\le1$. *For $t\ge1$, $\mu\{R_r>t\}\le\frac{11}t\mu(\mathbb T)$.* Let $\mathcal D_r$ be the partition of $\mathbb T$ into half-open arcs of length $\frac{2\pi}{M}$, $M=\lceil4\pi/r\rceil$; their length is between $\frac25r$ and $\frac12r$. If $x\in I\in\mathcal D_r$, then $I\subset B(x,r)$ and $B(x,2r)\subset I^*$, the union of $I$ and the $5$ neighbouring arcs on each side. If $R_r(x)>t$, then $\mu(I)\le\mu(B(x,r))<\frac1t\mu(I^*)$. So $\mu\{R_r>t\}\le\sum_{\mu(I)<\mu(I^*)/t}\mu(I)\le\frac1t\sum_I\mu(I^*)\le\frac{11}t\mu(\mathbb T)$. Hence $\int\log R_r\,d\mu=\int_0^\infty\mu\{\log R_r>s\}ds$ with $\mu\{\log R_r>s\}\le11e^{-s}\mu(\mathbb T)$, and by (c) the integrand tends to $0$ for every $s>0$; so $\int\log R_r\,d\mu\to0$ as $r\to0$. For $r=2^{-n}$, $\log\frac{\mu(B(x,1))}{\mu(B(x,2^{-n}))}=\sum_{i=1}^{n}\log R_{2^{-i}}(x)$; integrate, divide by $n$. ($\int\log\frac1{\mu(B(x,1))}d\mu$ is finite, since $\mu(B(x,1))$ is bounded from below on $\operatorname{supp}\mu$.) If the $\liminf$ in the corollary is larger than $a>0$ on a set of positive measure, then by Fatou's lemma $\liminf\frac1n\int\log\frac1{\mu(B(x,2^{-n}))}d\mu>0$ (the functions are bounded from below by $-\frac1n\log^+\mu(\mathbb T)$), so (c) fails; now use Theorem A. ∎

**11.4. Rank two, the model case.** Let $\mu$ be singular without atoms, $X$ bounded on $L^2(\mu)$ and $XU-UX$ the integral operator with the kernel $k(x,y)=v_1(x)u_1(y)-v_2(x)u_2(y)$, $u_i,v_i\in L^2(\mu)$ different from $0$ almost everywhere. By a theorem of Kapustin (2010, Theorem 6.1) $u_1v_1=u_2v_2$ almost everywhere. Let $\gamma=u_1/v_2=u_2/v_1$. Then $\gamma(x)k(x,y)=u_2(x)u_1(y)-u_1(x)u_2(y)$ is antisymmetric. Let $E$ be a set on which $u_i,v_i,\gamma$ are bounded, and $\varphi,\psi\in C^1(\mathbb T)$. For $f(y)=e^{iy/2}\varphi(y)\mathbf 1_E(y)$ and $\overline{h(x)}=e^{ix/2}\gamma(x)\psi(x)\mathbf 1_E(x)$ the formula of Section 3 gives, since $G_N$ is even,
$$(D_N(X)f,h)=-\frac12\iint_{E\times E}\gamma(x)k(x,y)\,G_N(x-y)\bigl(\varphi(y)\psi(x)-\varphi(x)\psi(y)\bigr)d\mu d\mu .$$
The integrand is at most $C_E\,|x-y||G_N(x-y)|\le C_E$ and tends to $0$ for $x\ne y$. So $(D_N(X)f,h)\to0$, and such $f$, $h$ span dense subspaces. (The formula for the kernel of $D_N(X)$ depends only on the commutator, see 10.1.) The general case of two singular unitary operators and rank at most two is Theorem 1 of Bessonov. This shows where rank three is different: there $k$ is not antisymmetric up to a multiplier.

## 12. Match with the sheet, and what stays open

*The verbatim question* is "what can be said about $Z$ if it almost intertwines two singular unitary operators?". The sheet lists three precise open items after the earlier passes.

* **(a)** "Does every unitary operator with a nontrivial singular continuous part admit an $X$ as in the first statement of Part B?" — Answered in the negative, with a necessary and sufficient condition on the spectral measure, if "rank three" is replaced by "finite rank". For the operators that satisfy (c) there is no such $X$ of any rank, not even without a condition on the commutator. For the others there is one of rank at most five.
* **(b)** "Can both averaged wave operators exist and be different?" — Yes.
* **(c)** testing conditions for $r\ge2$: not touched.

*What stays open.* The smallest rank: does every measure that violates (c) admit an example of rank three (or four)? In the construction of Theorem A for an arbitrary measure the masses of neighbouring intervals are not comparable, and this forces the supports of $a$ and $b$ on one scale to be disjoint; then two correcting pairs are needed. Is there an example of rank three or four in Theorem B?

*Consequences for the text of the sheet.* Together with the earlier results: for singular $U$ on $L^2(\mu)$ the three possibilities "the averages of the past and of the future are asymptotically equal", "exactly one of them converges", "both converge, to different limits" all occur for commutators of finite rank, and the first one is forced for all $X$ exactly by (c).

## 13. Literature

*Read:* R. V. Bessonov, arXiv:1106.5203 (complete); R. Bessonov, V. Kapustin, arXiv:1504.03820 (introduction, theorem, lemma); the review of V. V. Kapustin, Funct. Anal. Appl. 46 (2012), 100–109 (for every unitary operator with a nontrivial singular continuous part there is a unitary perturbation of rank two for which the Abel means have no weak limit). This theorem does not contradict Theorem A: it concerns the convergence of one average, not the difference. C. Liaw, E. Saksman, S. Treil, arXiv:2608.22563 (abstract, introduction: mutual singularity for general perturbations; nothing on wave operators).
*Searched, 22 December 2026:* arXiv listings: "averaged wave operators" (1: Bessonov), "wave operators" with "singular spectrum" (2, unrelated), authors Kapustin (0 since 2020), Poltoratski, A. B. Aleksandrov, Bessonov, Frymark (0), Liaw, Treil since 2024; zbMATH: Kapustin since 2016 (nothing on this subject after 2016); DataCite (Zenodo, arXiv, other repositories): six queries, no hit; two web searches. No text on Kapustin's conjecture after Bessonov–Kapustin was found.

| Claim | Verdict |
|---|---|
| Theorem A, Corollaries A′, A″ | NEW AS FAR AS WE CAN TELL |
| Theorem B | NEW AS FAR AS WE CAN TELL |
| rank $\le2$ | KNOWN: Bessonov 2012, Theorem 1 |

*Credits for the tools.* The question and the averages: Kapustin, Bessonov. Hilbert's inequality for separated points: Montgomery and Vaughan. Almost orthogonality: Cotlar, Knapp and Stein. The use of a large field of the preceding scale to cancel $T1$ is new here as far as we know; the sparse sequence of scales was used in the earlier passes (`targets/singular-almost-intertwiners/`). The proof of Lemma 9.1 is the standard proof of the $T1$ theorem in the simplest case $T1=0$, $T^{\mathsf t}=-T$. The renewal theorem is used as for self-similar sets with incommensurable ratios (Lalley).

## 14. The steps an auditor should attack hardest

1. Lemma 5.1: that a failure of (c) gives intervals that split with a fixed constant (the claim about arcs $I$ with $|I|\le3s_j/q$), and the removal of the light arcs.
2. Lemma 5.2: the normalization $|u_J|,|v_J|\le(s/\mu(J))^{1/2}$ makes the norm independent of the masses.
3. Lemma 5.3 (F4): the choice of the signs; the good set is taken in $B_J$, where $\alpha_j=\beta_j=0$.
4. Lemma 6.1 (b): the order of the limits (first $j\to\infty$, then $i\to\infty$); $Tf+Sf=h(f-\Lambda f)+\varrho$.
5. Section 6.3: the expansion of the kernel (6.5), in particular that $b_{(t)}\cdot a_{(t)}=0$ and that the same stage gives exactly $S_m$ and $S_m'$.
6. Lemma 8.1: the five terms, in particular (2) for even $\ell$, where $\hat g$ can be as large as $2/\delta$ (only in the case $j=\ell$).
7. Section 8.4: the terms with $\ell\le|u|$, and that words of even length are compared.
8. Section 10.2: the renewal theorem (the distribution of $\xi_r$ is not arithmetic), and the sign of $c$: the odd levels contribute only $O(\delta)$.
