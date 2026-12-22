Curated by Paata Ivanisvili

# Blind reconstruction d3-C: Hypothesis Sph(p,3) with arbitrary coefficients (N159(b), N160, N219)

Started 01:51 PT, Tuesday 22 December 2026. Early version (skeleton), saved while working.

## 0. Verdicts (preliminary)

| Claim | Verdict | Where |
|---|---|---|
| D3(a): Sph(p,3), 1 ≤ p < 4/3, arbitrary h | NOT RECONSTRUCTED so far (work in progress) | – |
| D3(b): weak type of the cone multiplier, 1 < p < 4/3 | depends on (a) | – |
| D3(c): endpoint local smoothing, 4 < q < ∞ | depends on (a) (in the form with the gain 2^{-εℓ}) | – |
| D3(d): the ranges p < 3/2, q > 3 under (LS)_3, (RS)_3 | depends on the conditional version of (a) | – |

## 1. Reading and disclosures

Read: the common rules file, `blind_statements_d3.md`, `blind_statements_A.md`, `blind_statements_B.md`, `constructor_A.md`, `constructor_B.md`. No other file of the target folder was opened. The git status shown at the start of this session listed names of other files of the folder (among them a `blind_reconstruction_d3_B.md` and a file in `code_blind_d3_B/`); none of them was opened.

**Levels.** Sections 2–4 are the level 1 result (state of 03:00 PT, saved before any hint was read). `blind_hints_d3.md` was opened at 03:01 PT, Tuesday 22 December 2026; Sections 5 ff. are level 2.

## 2. Reductions: everything follows from one discrete inequality

**(DI)$_p$.** For $P=(y,r)\in\mathbb R^3\times[1,\infty)$ let $F_P$ be the function of `constructor_A.md` (d = 3, s = 1): $\hat F_P(\xi)=r|\xi|^{-1}\chi(|\xi|)e(-\langle y,\xi\rangle-r|\xi|)$. (DI)$_p$: there is $C=C(p,\chi)$ with $\|\sum_{P\in\mathcal P}c_PF_P\|_p^p\le C\sum_{P\in\mathcal P}|c_P|^pr_P^2$ for every finite 1-separated $\mathcal P\subset\mathbb R^3\times[1,\infty)$ and all complex $c_P$.

**Proposition 2.1.** (i) If (DI)$_p$ holds for all $1<p<4/3$, then D3(a), (b), (c) hold. (ii) If (DI)$_p$ holds for all $1<p<3/2$, then the three statements of D3(d) hold.

*Proof.* (a) For $p=1$: $\|\psi*\sigma_r\|_1\le Cr^2$. For $1<p<4/3$ the proofs of Lemma 9.1 and Theorem S in `constructor_A.md` (Section 9) use Theorem D only for the 1-separated sets $\{(z+w-n/a_1,n'+\tau)\}$ with arbitrary coefficients; with (DI)$_p$ in place of Theorem D they give Sph(p,3) for arbitrary $h$ (the product structure was used there only because Theorem D needs it for $d=3$). The double integral converges absolutely at every point (Hölder, $p'>2d/(d-1)$; see erratum F2 there). (b) [HNS2, Corollary 1.3] holds for $d\ge2$: if Sph($p_1$,3) holds for some $p_1>1$, then $\rho_\lambda(D)$ maps $L^p(\mathbb R^4)$ to $L^{p,\infty}(\mathbb R^4)$ for $1<p<p_1$, $\lambda=3(\frac1p-\frac12)-\frac12$. Given $p<4/3$ take $p_1\in(p,4/3)$. (c) Lemma 12.1 in `constructor_A.md` holds for $d=3$: its proof interpolates Sph($p_2$,3), $p_2\in(p,4/3)$, with the bound (10.3) there, which holds for $d\ge2$; so for $h(y,r)$ constant on the dyadic cubes of side $2^\ell$, $r\ge2^\ell$, one has the inequality of Sph(p,3) with the gain $2^{-\varepsilon\ell}$. With it, the proof of Theorem 5 in `constructor_B.md` (Section 12; it uses only Lemma 12.1 there, i.e. Proposition 9.1(a), and standard facts) gives (c) for $q=p'$, $4<q<\infty$, $\sigma=3(\frac12-\frac1q)-\frac12$. (ii) is the same with 3/2, 3 in place of 4/3, 4. $\square$

So D3 is equivalent, as far as these methods go, to (DI)$_p$ for arbitrary separated sets in $\mathbb R^3\times[1,\infty)$. For product sets with product coefficients (DI)$_p$ is Theorem D(II) of `constructor_A.md`.

## 3. What is missing for d = 3 in the constructors' proof

I checked which parts of the two proofs use the product structure for $d=3$. The local decomposition (Proposition 4.1 of A, Proposition 5.1 of B), the local estimates, the $L^1$ part, the small-λ part and the summation over $j,u$ work for arbitrary separated sets in $d=3$. The product structure is used only in the estimate of the *far pairs* in the $L^2$ norm of the removed parts $G_i$, $1\le i\le k$: Proposition 5.1 of A (Section 7 there), Proposition 7.2 of B. For arbitrary sets one needs, for every level $\lambda\ge\Lambda$ (notation of A, Section 8.2),
$$\big|\{|G_i|\ge\lambda\}\big|\le C_\delta U^{\delta}\lambda^{-2}EM\qquad(U\approx\lambda^{p_*},\ E=\lambda^{2-p_*}),\tag{3.1}$$
and both constructors obtain it from $\|G_i\|_2^2\le CU^\delta EM$ by Chebyshev's inequality. *Remark.* If, for some fixed $c>0$, every $P\in\mathcal S_L$ has at most $CuV^{1-c}$ partners $P'\in\mathcal S_L$ with $|P-P'|\approx V$ and $||\Delta y|-|\Delta r||\le V^c$ ($1\le V\le L$), and at most $CuL^2t^{-1-c}$ partners $P'\in\mathcal S_t$ with $||\Delta y|-|\Delta r||\le t^c$ ($t\le L/128$), then the estimates (5.5), (5.6) of A hold (split the kernel at $||\Delta y|-|\Delta r||=V^c$, resp. $t^c$, and count as in Section 6 of A), and (DI)$_p$, $p<4/3$, follows for these sets from the constructors' proof. The sets that remain are those with many near-tangent partners at many scales: light-ray-like sets, and sets with complete bipartite tangencies (two families of spheres, every one of the first tangent to every one of the second).

## 4. The $L^2$ route cannot work for arbitrary sets in d = 3, even with the masks

The following shows more than the remark in Section 12.4 of A (which concerns the absolute kernel): the *actual* $L^2$ norm of the removed part can be too large, for every choice of the parameters of the iteration that depends only on $U$.

**Proposition 4.1.** There are absolute $\sigma\in(0,1)$, $c,C'>0$ such that the following holds. Let $D\ge10$, $E\ge1$, $\theta_0\in S^2$, $s=C'D^2$, $N\in\mathbb N$, $L\ge2Ns$. There are $w_1,\dots,w_N\in\theta_0^\perp\subset\mathbb R^3$ with $|w_{k+1}-w_k|\le\sigma\sqrt s$ such that for $P_k=(ks\theta_0+w_k,\ L+ks)$:
(a) every ball of radius $H\in[1,L]$ contains at most $1+2H/s$ of the $P_k$; so $\mathcal S=\{P_k\}\subset\mathbb R^3\times[L,2L)$ has density $u=1$;
(b) for every $\theta\in\Theta_D$, every $H\ge H_0$ (the $H_0\ge100$ of the construction) and every ball $\mathcal B$ of radius $H$ in the coordinates $L_{D,\theta}$, the measure $\nu_\theta$ of the first step of Proposition 5.1 of B (scale $D_1=D$, $Z_0=1$, $a_P=1$) satisfies $\nu_\theta(\mathcal B)\le EH$. Hence no index is dense, the first mask is $m_1=0$, and the first removed part is the whole sum $\sum_kF_{P_k}$;
(c) $\|\sum_{k=1}^NF_{P_k}\|_2^2\ge cL^2N\big(1+D^{-2}\log N\big)$.
So if $D=D_1=U^{M}$ and $\log N\ge C_0U^{2M+\delta}E$, then $\|G_1\|_2^2>U^\delta EM$ for this set ($M\le CNL^2$), for every constant in the $L^2$ bound that depends on $\delta$ only.

*Proof.* Put $w_k=\sum_{j\le k}\xi_j$, $\xi_j$ independent and uniform on the circle $\{|\xi|=\sigma\sqrt s\}$ in $\theta_0^\perp$. (a), (b) hold for every realization; (c) will hold on average.
(a) $|P_k-P_j|\ge|k-j|s$.
(b) Let $V=(k-j)s>0$, $\delta=w_k-w_j$; $|\delta|\le\sigma V/\sqrt s\le V/8$ if $C'$ is large. With $g=\langle\theta_0,\theta\rangle$ the components of $L_{D,\theta}(P_k-P_j)$ are $b=V(1+g)+\langle\delta,\theta\rangle$, $a=(Vg+\langle\delta,\theta\rangle)/D^2$. If $g\ge-\frac12$ then $b\ge V/4$; if $g<-\frac12$ then $|a|\ge V/(4D^2)$. So $|L_{D,\theta}(P_k-P_j)|\ge V/(4D^2)$ always, and a ball of radius $H$ contains at most $1+8HD^2/s$ of the points $L_{D,\theta}P_k$. Each unit cube contains at most one $P_k$, so the masses are $\alpha_{\mathcal C,n}\le C(1+|n|)^{-9}$, and $\nu_\theta(\mathcal B)\le\sum_{j\ge0}C(2^jH)^{-8}\#\{k:|L_{D,\theta}P_k-x|\le2^{j+2}H\}+C\#\{k:|L_{D,\theta}P_k-x|\le2H\}\le C(1+HD^2/s)\le CH/C'+C\le EH$ for $H\ge H_0$, if $C'$ and $H_0$ are large.
(c) For $P=P_j$, $P'=P_k$, $j<k$, the isometry (2.3)–(2.4) of A and Archimedes' theorem give, with $k_\chi(v)=\int|\chi(\rho)|^2e(\rho v)d\rho$ and $\mathcal K(v)=\int_{-\infty}^vk_\chi$,
$$\langle F_{P_j},F_{P_k}\rangle=r_jr_k\int_{S^2}k_\chi(V+\langle\Delta y,\omega\rangle)d\omega=\frac{2\pi r_jr_k}{|\Delta y|}\big[\mathcal K(V+|\Delta y|)-\mathcal K(V-|\Delta y|)\big].$$
Here $\Delta y=Vs_*\theta_0+\delta$ with $s_*=1$, $|\Delta y|=V+\mathsf h$, $\mathsf h=|\delta|^2/(V+|\Delta y|)$. As $\int k_\chi=|\chi(0)|^2=0$ and $\mathrm{Re}\,k_\chi$ is even, $\mathcal K(V+|\Delta y|)=O(V^{-10})$ and $\mathrm{Re}\,\mathcal K(-\mathsf h)=-J(\mathsf h)$, $J(\mathsf h)=\int_0^{\mathsf h}\mathrm{Re}\,k_\chi=\int|\chi(\rho)|^2\frac{\sin(2\pi\rho\mathsf h)}{2\pi\rho}d\rho$. So
$$\mathrm{Re}\langle F_{P_j},F_{P_k}\rangle=\frac{2\pi r_jr_k}{|\Delta y|}\big(J(\mathsf h)+O(V^{-10})\big).$$
$J$ is bounded and Lipschitz, and $J(v)\ge c_1v$ for $0\le v\le v_1$ (supp χ ⊂ (c₀,C₀)). With $m=k-j$, $\mathsf h=\frac{\sigma^2}2X_m(1+O(\sigma^2/s))$, $X_m=|\sum_{i\le m}\xi_i/|\xi_i||^2/m$, $\mathbf EX_m=1$ and $\mathbf P(X_m>t)\le4e^{-t/4}$ for all $m\ge1$. Hence $\mathbf EJ(\mathsf h)\ge\frac{c_1\sigma^2}4-C e^{-c/\sigma^2}\ge c_2>0$ for all $m\ge1$, if $\sigma$ is a small absolute constant. Therefore
$$\mathbf E\Big\|\sum_kF_{P_k}\Big\|_2^2\ge\sum_k\|F_{P_k}\|_2^2+2\sum_{j<k}\frac{2\pi r_jr_k}{|\Delta y|}\big(c_2-O((k-j)^{-10}s^{-10})\big)\ge cL^2N+c'L^2\sum_{j<k}\frac1{(k-j)s}\ge cL^2N\Big(1+\frac{\log N}{C'D^2}\Big),$$
where $\|F_P\|_2^2=4\pi r^2\int|\chi|^2$. Choose a realization which is at least the mean. $\square$

*Remarks.* 1. For the exact light ray ($w_k=0$) the leading terms $\mathrm{Re}\,\mathcal K(0)=0$ vanish and there is no logarithm; the small transverse walk makes $\mathsf h\approx\sigma^2/2$ on *all* scales. 2. The example does not contradict (DI)$_p$: at the points where $m$ of these spheres coincide the function is of size $\le Cm$, and these points have measure $\le CNL^2/(m^2s)$, which is $\le CM\lambda^{-2}$ for $\lambda=m$; so the logarithm comes from adding all heights in the $L^2$ norm. 3. Letting the mask scale depend on $L$ ($D\ge(\log L)^{1/2}$) removes the logarithm, but then the local estimates (Lemma 3.2 of A) lose a power $(\log L)^{\varepsilon}$, which cannot be summed over the scales $L$.

**Consequence.** For arbitrary sets in $d=3$ the $L^2$ estimates of Lemma 8.1 of A and of Proposition 8.1(e) of B are false, for every choice of parameters depending on $U$ only. A proof of (DI)$_p$ in $d=3$ must bound the level sets of the removed part, (3.1), without its $L^2$ norm (or use a decomposition with a number of levels that grows with $L$). In addition, for one scale the density $u$ alone only bounds the far pairs at distance $\approx V$ by $CuL^2$ per point and dyadic $V$, which can exceed $U^\delta EL^2$; so some incidence information about light-ray-like structures at the scales $V\ge X$ is needed as well.

**Ideas that were not completed (level 1).** (i) At a given level $\lambda$ one may run the decomposition again on the removed part with a larger parameter $U'$; the retained parts then have an $L^1$ gain that grows with $U'$, which handles sparse light rays (of any length) at the scale $D(U')^2\approx s$ where they become dense, and the $L^2$ cost of light-ray-like far pairs with borderline density in one cap at scale $D'$ is only $\approx A'L^2/D'^2$ per point and scale. (ii) Far pairs in many directions at many scales would have to be excluded by an incidence estimate for near-tangent spheres (light-ray tubes and complete bipartite families are the extremal cases). I did not find a proof of this incidence estimate for arbitrary sets with density $u$, nor a complete argument combining (i) and (ii).
