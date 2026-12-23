Curated by Paata Ivanisvili

# Blind reconstruction d3-C: Hypothesis Sph(p,3) with arbitrary coefficients (N159(b), N160, N219)

Started 01:51 PT, Tuesday 22 December 2026. Level 1 version saved at 03:00 PT; hints opened at 03:01 PT; first complete proof saved at 04:06 PT; proofread version 04:21 PT.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| (DI)$_p$: $\lVert\sum c_PF_P\rVert_p^p\le C_p\sum\lvert c_P\rvert^pr_P^2$ for all finite 1-separated $\mathcal P\subset\mathbb R^3\times[1,\infty)$, all $c_P$, $1<p<4/3$ | VALID, proved (level 2) | Sections 5–10, Theorem 10.1 |
| D3(a): Sph($p$,3) for $1\le p<4/3$ and arbitrary $h$ | VALID, proved from (DI)$_p$ and A, Section 9 | Section 10 |
| D3(b): $(1-\lvert\xi\rvert^2/\tau^2)_+^\lambda$ of weak type $(p,p)$ on $\mathbb R^4$, $1<p<4/3$, $\lambda=3(\frac1p-\frac12)-\frac12$ | VALID, from (a) and [HNS2, Corollary 1.3] | Section 10 |
| D3(c): endpoint local smoothing, $4<q<\infty$, $\sigma=3(\frac12-\frac1q)-\frac12$ | VALID, from Theorem 10.1 (with the gain $u_0^{-\kappa_p}$) and B, Section 12 | Section 10 |
| D3(d): $p<3/2$, $q>3$ under (LS)$_3$, (RS)$_3$ | VALID as a conditional statement | Section 11 |
| The $L^2$ bound of A, Lemma 8.1 / B, Proposition 7.2 for arbitrary sets, $d=3$ | FALSE (level 1); replaced by $L^1$ small $+$ $L^2$ | Section 4; Proposition 5.1 |

A = `constructor_A.md`, B = `constructor_B.md`. Both are used as black boxes, as allowed; the places are listed in Section 13.

**The idea.** The removed part $G_i$ of the constructors' decomposition is not small enough in $L^2$ because spheres which are almost internally tangent add up near the common normal direction. I delete from each sphere $P$ small caps around such directions. The deletion is made in phase space, for whole planks of parameters, along a ladder of distance scales $H_j$ from $X_i$ to $L$, and once more for tangencies between different radius scales. After it the $L^2$ norm is controlled by the $L^2$ norms over cubes of side $X_i$ (Section 8) and the scalar products of different radius scales are negligible (Section 9). What is deleted is small in $L^1$, because on average a sphere has near-tangencies in at most the proportion $H^{-1/200}$ of all directions; this is an incidence lemma for the light cone in $\mathbb R^4$, proved by counting quadruples in two ways (Section 6), with a simpler second moment argument for very different radii (Section 7).

## 1. Reading and disclosures

Read: the common rules file, `blind_statements_d3.md`, `blind_statements_A.md`, `blind_statements_B.md`, `constructor_A.md`, `constructor_B.md`, and from 03:01 PT on `blind_hints_d3.md` (level 2). No other file of the target folder was opened. The git status shown at the start of this session listed names of other files of the folder (among them a `blind_reconstruction_d3_B.md` and a file in `code_blind_d3_B/`), and a listing of `/tmp` at 02:10 PT showed names of folders of other work; none of these was opened. The hints say in substance: (1) the $L^2$ estimate is false for arbitrary sets, a part must be given up which is small in $L^1$ with a power gain; (2) on average over $P$ the contacts at distance $\ge H^{1-4\gamma}$ occupy at most the proportion $H^{-c}$ of the directions, to be proved by counting quadruples of partners; (3) the deletion can be made cell by cell in phase space along a ladder $H_{j-1}\approx H_j^{1-\gamma}$. All proofs in Sections 5–11 (statements of the lemmas, planks, cutoffs, exponents, the treatment of different radius scales) were worked out here from these three sentences.

**Levels.** Sections 2–4 are the level 1 result (state of 03:00 PT, saved before any hint was read; since then only the wording of the proof of Proposition 2.1 (c) and two notations were changed). `blind_hints_d3.md` was opened at 03:01 PT, Tuesday 22 December 2026; Sections 5 ff. are level 2.

---

# Level 1 (state of 03:00 PT)

## 2. Reductions: everything follows from one discrete inequality

**(DI)$_p$.** For $P=(y,r)\in\mathbb R^3\times[1,\infty)$ let $F_P$ be the function of `constructor_A.md` (d = 3, s = 1): $\hat F_P(\xi)=r|\xi|^{-1}\chi(|\xi|)e(-\langle y,\xi\rangle-r|\xi|)$. (DI)$_p$: there is $C=C(p,\chi)$ with $\|\sum_{P\in\mathcal P}c_PF_P\|_p^p\le C\sum_{P\in\mathcal P}|c_P|^pr_P^2$ for every finite 1-separated $\mathcal P\subset\mathbb R^3\times[1,\infty)$ and all complex $c_P$.

**Proposition 2.1.** (i) If (DI)$_p$ holds for all $1<p<4/3$, then D3(a), (b), (c) hold. (ii) If (DI)$_p$ holds for all $1<p<3/2$, then the three statements of D3(d) hold.

*Proof.* (a) For $p=1$: $\|\psi*\sigma_r\|_1\le Cr^2$. For $1<p<4/3$ the proofs of Lemma 9.1 and Theorem S in `constructor_A.md` (Section 9) use Theorem D only for the 1-separated sets $\{(z+w-n/a_1,n'+\tau)\}$ with arbitrary coefficients; with (DI)$_p$ in place of Theorem D they give Sph(p,3) for arbitrary $h$ (the product structure was used there only because Theorem D needs it for $d=3$). The double integral converges absolutely at every point (Hölder, $p'>2d/(d-1)$; see erratum F2 there). (b) [HNS2, Corollary 1.3] holds for $d\ge2$: if Sph($p_1$,3) holds for some $p_1>1$, then $\rho_\lambda(D)$ maps $L^p(\mathbb R^4)$ to $L^{p,\infty}(\mathbb R^4)$ for $1<p<p_1$, $\lambda=3(\frac1p-\frac12)-\frac12$. Given $p<4/3$ take $p_1\in(p,4/3)$. (c) Lemma 12.1 in `constructor_A.md` holds for $d=3$: its proof interpolates Sph($p_2$,3), $p_2\in(p,4/3)$, with the bound (10.3) there, which holds for $d\ge2$; so for $h(y,r)$ constant on the dyadic cubes of side $2^\ell$, $r\ge2^\ell$, one has the inequality of Sph(p,3) with the gain $2^{-\varepsilon\ell}$. With it, the proof of Theorem 5 in `constructor_B.md` (Section 12; it uses only Lemma 12.1 there, i.e. Proposition 9.1(a), and standard facts) gives (c) for $q=p'$, $4<q<\infty$, $\sigma=3(\frac12-\frac1q)-\frac12$. (In (10.3) of A the function $\psi$ has compact support; this suffices, because a multiplier $\chi^\sharp\in C_c^\infty(\mathbb R^3\setminus0)$ can be written as $(\chi^\sharp/\hat\psi)\hat\psi$ with such a radial $\psi$, $\hat\psi\ne0$ on $\operatorname{supp}\chi^\sharp$. A proof of (c) without this interpolation is given in Section 10.) (ii) is the same with 3/2, 3 in place of 4/3, 4. $\square$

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
So if $D=D_1=U^{m_0}$ and $\log N\ge C_0U^{2m_0+\delta}E$, then $\|G_1\|_2^2>U^\delta EM$ for this set ($M\le CNL^2$), for every constant in the $L^2$ bound that depends on $\delta$ only.

*Proof.* Put $w_k=\sum_{j\le k}\xi_j$, $\xi_j$ independent and uniform on the circle $\{|\xi|=\sigma\sqrt s\}$ in $\theta_0^\perp$. (a), (b) hold for every realization; (c) will hold on average.
(a) $|P_k-P_j|\ge|k-j|s$.
(b) Let $V=(k-j)s>0$, $\delta=w_k-w_j$; $|\delta|\le\sigma V/\sqrt s\le V/8$ if $C'$ is large. With $g=\langle\theta_0,\theta\rangle$ the components of $L_{D,\theta}(P_k-P_j)$ are $b=V(1+g)+\langle\delta,\theta\rangle$, $a=(Vg+\langle\delta,\theta\rangle)/D^2$. If $g\ge-\frac12$ then $b\ge V/4$; if $g<-\frac12$ then $|a|\ge V/(4D^2)$. So $|L_{D,\theta}(P_k-P_j)|\ge V/(4D^2)$ always, and a ball of radius $H$ contains at most $1+8HD^2/s$ of the points $L_{D,\theta}P_k$. Each unit cube contains at most one $P_k$, so the masses are $\alpha_{\mathcal C,n}\le C(1+|n|)^{-9}$, and $\nu_\theta(\mathcal B)\le\sum_{j\ge0}C(2^jH)^{-8}\#\{k:|L_{D,\theta}P_k-x|\le2^{j+2}H\}+C\#\{k:|L_{D,\theta}P_k-x|\le2H\}\le C(1+HD^2/s)\le CH/C'+C\le EH$ for $H\ge H_0$, if $C'$ and $H_0$ are large.
(c) For $P=P_j$, $P'=P_k$, $j<k$, the isometry (2.3)–(2.4) of A and Archimedes' theorem give, with $k_\chi(v)=\int|\chi(\rho)|^2e(\rho v)d\rho$ and $\mathcal K(v)=\int_{-\infty}^vk_\chi$,
$$\langle F_{P_j},F_{P_k}\rangle=r_jr_k\int_{S^2}k_\chi(V+\langle\Delta y,\omega\rangle)d\omega=\frac{2\pi r_jr_k}{|\Delta y|}\big[\mathcal K(V+|\Delta y|)-\mathcal K(V-|\Delta y|)\big].$$
Here $\Delta y=V\theta_0+\delta$, $|\Delta y|=V+\mathsf h$, $\mathsf h=|\delta|^2/(V+|\Delta y|)$. As $\int k_\chi=|\chi(0)|^2=0$ and $\mathrm{Re}\,k_\chi$ is even, $\mathcal K(V+|\Delta y|)=O(V^{-10})$ and $\mathrm{Re}\,\mathcal K(-\mathsf h)=-J(\mathsf h)$, $J(\mathsf h)=\int_0^{\mathsf h}\mathrm{Re}\,k_\chi=\int|\chi(\rho)|^2\frac{\sin(2\pi\rho\mathsf h)}{2\pi\rho}d\rho$. So
$$\mathrm{Re}\langle F_{P_j},F_{P_k}\rangle=\frac{2\pi r_jr_k}{|\Delta y|}\big(J(\mathsf h)+O(V^{-10})\big).$$
$J$ is bounded and Lipschitz, and $J(v)\ge c_1v$ for $0\le v\le v_1$ (supp χ ⊂ (c₀,C₀)). With $m=k-j$, $\mathsf h=\frac{\sigma^2}2X_m(1+O(\sigma^2/s))$, $X_m=|\sum_{i\le m}\xi_i/|\xi_i||^2/m$, $\mathbf EX_m=1$ and $\mathbf P(X_m>t)\le4e^{-t/4}$ for all $m\ge1$. Hence $\mathbf EJ(\mathsf h)\ge\frac{c_1\sigma^2}4-C e^{-c/\sigma^2}\ge c_2>0$ for all $m\ge1$, if $\sigma$ is a small absolute constant. Therefore
$$\mathbf E\Big\|\sum_kF_{P_k}\Big\|_2^2\ge\sum_k\|F_{P_k}\|_2^2+2\sum_{j<k}\frac{2\pi r_jr_k}{|\Delta y|}\big(c_2-O((k-j)^{-10}s^{-10})\big)\ge cL^2N+c'L^2\sum_{j<k}\frac1{(k-j)s}\ge cL^2N\Big(1+\frac{\log N}{C'D^2}\Big),$$
where $\|F_P\|_2^2=4\pi r^2\int|\chi|^2$. Choose a realization which is at least the mean. $\square$

*Remarks.* 1. For the exact light ray ($w_k=0$) the leading terms $\mathrm{Re}\,\mathcal K(0)=0$ vanish and there is no logarithm; the small transverse walk makes $\mathsf h\approx\sigma^2/2$ on *all* scales. 2. The example does not contradict (DI)$_p$: at the points where $m$ of these spheres coincide the function is of size $\le Cm$, and these points have measure $\le CNL^2/(m^2s)$, which is $\le CM\lambda^{-2}$ for $\lambda=m$; so the logarithm comes from adding all heights in the $L^2$ norm. 3. Letting the mask scale depend on $L$ ($D\ge(\log L)^{1/2}$) removes the logarithm, but then the local estimates (Lemma 3.2 of A) lose a power $(\log L)^{\varepsilon}$, which cannot be summed over the scales $L$.

**Consequence.** For arbitrary sets in $d=3$ the $L^2$ estimates of Lemma 8.1 of A and of Proposition 8.1(e) of B are false, for every choice of parameters depending on $U$ only. A proof of (DI)$_p$ in $d=3$ must bound the level sets of the removed part, (3.1), without its $L^2$ norm (or use a decomposition with a number of levels that grows with $L$). In addition, for one scale the density $u$ alone only bounds the far pairs at distance $\approx V$ by $CuL^2$ per point and dyadic $V$, which can exceed $U^\delta EL^2$; so some incidence information about light-ray-like structures at the scales $V\ge X$ is needed as well.

**Ideas that were not completed (level 1).** (i) At a given level $\lambda$ one may run the decomposition again on the removed part with a larger parameter $U'$; the retained parts then have an $L^1$ gain that grows with $U'$, which handles sparse light rays (of any length) at the scale $D(U')^2\approx s$ where they become dense, and the $L^2$ cost of light-ray-like far pairs with borderline density in one cap at scale $D'$ is only $\approx A'L^2/D'^2$ per point and scale. (ii) Far pairs in many directions at many scales would have to be excluded by an incidence estimate for near-tangent spheres (light-ray tubes and complete bipartite families are the extremal cases). I did not find a proof of this incidence estimate for arbitrary sets with density $u$, nor a complete argument combining (i) and (ii).

---

# Level 2: proof of (DI)$_p$ for arbitrary separated sets

## 5. Set-up, exponents, packets

**5.1 What has to be proved.** Notation of `constructor_A.md` (quoted as A) with $d=3$, $s=1$, $q=4$, $p_*=4/3$, $\kappa=1/2$; $e(x)=e^{2\pi ix}$, $S=S^2$, $\pi_\omega(P)=r+\langle y,\omega\rangle$ for $P=(y,r)$. Let $\mathcal P\subset\mathbb R^3\times[1,\infty)$ be an arbitrary finite 1-separated set, $\Gamma:\mathcal P\to(0,\infty)$ arbitrary and $|c_P|\le\Gamma(P)$ (for (DI)$_p$: $\Gamma=|c|$). For $j\in\mathbb Z$, $u\in\{1,2,4,\dots\}$ let $S_L=S_{L,j,u}$, $W_L$, $M_L=L^2W_L$, $M=\sum_LM_L$ be as in A, 5.1. These definitions and (5.1)–(5.4) of A do not use any product structure; I use

(5.1) if a ball of radius $R\in[1,L]$ meets $S_L$, it contains at most $2uR$ points of $S_L$; for $R\ge L$: $\#\{(y,r)\in S_L:|y-y_0|\le R\}\le CuL(R/L)^3$; $\#S_L\le W_L$.

Let $1\le E\le U$, $2u\le U$, $U$ dyadic, $k\ge1$, $0<\varepsilon<1/4$, $|a_P|\le1$. In A, 8.1, the sum $\sum_{L\ge L_0}\sum_{P\in S_L}a_PF_P$ is written as $G_0+G_1+\dots+G_k$, $G_i=\sum_{L\ge L_0}\sum_{P\in S_L}\mathcal Vg^{(i)}_P$, $g_P^{(i)}=a_Pr_P(A_P^{(i-1)}-A_P^{(i)})\varphi(t-\pi_\omega(P))$ for $i\ge1$. The product structure is used in A only in Proposition 5.1, and Proposition 5.1 only in Lemma 8.1 ($\|G_i\|_2^2\le CU^{3\varepsilon}EM$), which is false in general by Section 4. It is replaced by:

**Proposition 5.1.** There are an absolute constant $B\ge10$ and $C_9=C_9(k)$ such that the following holds, when A, Proposition 4.1 is used with this $B$ and with suitable translates of the dyadic grids, and $L_0$ is a suitable power of two $\le U^{C_9}$. For $1\le i\le k$ there is a decomposition $G_i=G_i^{\rm del}+G_i^\flat$ with
$$\|G_i^{\rm del}\|_{L^1(\mathbb R^3)}\le CU^{-1}M,\qquad\|G_i^\flat\|_{L^2(\mathbb R^3)}^2\le CU^{3\varepsilon}EM .$$
$C$ depends on $\chi,k,\varepsilon$ only.

Sections 5–9 prove this. Section 10 deduces (DI)$_p$.

**5.2 Exponents.** Fix once and for all
$$c=\tfrac1{200},\quad\eta=\tfrac c{100},\quad\gamma=\tfrac\eta{20},\quad c'=\tfrac\eta8,\quad\varepsilon_2=\tfrac{c'}{100},\quad\varepsilon_1=\tfrac{\varepsilon_2}{100}.$$
$H$ denotes powers of two, $K=K(H)=H^{\varepsilon_1}$, $\delta=\delta(H)=KH^{-1/2}$, $M_1=K^{20}$. "$H$ is large" means $H\ge H_0$ with an absolute $H_0$. Let $B$ be an integer with $B\ge10/\varepsilon_1$, $2^B\ge H_0$. In A, (4.1), $X_i=(UD_i)^B$; so for all $H\ge X_i$:

(5.2) $H\ge H_0$, $\ u\le U\le H^{\varepsilon_1/10}$, $\ D_i\le H^{\varepsilon_1/10}$.

(In A, Proposition 4.1, the integer $B\ge10$ is arbitrary; the constants there depend on $B$, which is now absolute.) Constants in the *geometric* statements (Sections 6, 7) are absolute. Constants $C$ in the *analytic* statements may depend on $\chi,k,\varepsilon$; they occur only as factors, never in a condition "$H$ is large". $c_4>0$ denotes small constants of the same kind, which may change from line to line.

**5.3 Packets.** $\partial^\alpha_\omega$ denotes products of $|\alpha|$ rotation fields $\omega_a\partial_b-\omega_b\partial_a$ on $S$. A function $G(\omega,t)=g(\omega,t-\pi_\omega(P))$ on $S\times\mathbb R$ is a *packet at $P$ of order $D\ge1$* if $g(\omega,\cdot)$ has frequencies in $[c_0/2,2C_0]$ and $|\partial_\omega^\alpha g(\omega,x)|\le C_{\alpha,N}D^{|\alpha|}(1+|x|)^{-N}$ for all $\alpha,N$, with fixed constants $C_{\alpha,N}$. If $|\partial^\alpha a(\omega)|\le C_\alpha D^{|\alpha|}$ then $aG$ is a packet of order $D$ again. For packets $G,G'$ at $P,P'$ of order $\le D$ put $\Delta=P'-P=(\Delta y,\Delta r)$, $h(\omega)=\pi_\omega(\Delta)=\Delta r+\langle\Delta y,\omega\rangle$. By Plancherel in $t$

(5.3) $\langle G,G'\rangle=\iint b(\omega,\rho)e(\rho h(\omega))\,d\omega\,d\rho$, $\ b=\hat g\,\overline{\hat g'}$, $\ \operatorname{supp}b\subset\{c_0/2\le\rho\le2C_0\}$, $\ |\partial_\omega^\alpha\partial_\rho^lb|\le C_{\alpha,l}D^{|\alpha|}$.

The gradient of $h$ on $S$ at $\omega$ is $(\Delta y)_{\perp\omega}=\Delta y-\langle\Delta y,\omega\rangle\omega$; the derivatives of $h$ of order $\ge2$ are $O(|\Delta y|)$. Put $\mathsf h=\mathsf h(P,P')=||\Delta y|-|\Delta r||$ and, if $\Delta y\ne0\ne\Delta r$, $\omega_0=\omega_0(P,P')=-\operatorname{sgn}(\Delta r)\Delta y/|\Delta y|$ (both symmetric in $P,P'$): the direction in which the two spheres $|x-y|=r$, $|x-y'|=r'$ are (nearly) internally tangent.

**Lemma 5.2 (kernel).** Let $|\Delta|\ge1$ and let $G,G'$ be packets at $P,P'$ of order $\le C|\Delta|^{1/2}$.
(i) $|\langle G,G'\rangle|\le C_N|\Delta|^{-1}(1+\mathsf h)^{-N}$ for every $N$.
(ii) If $\Delta y\neq0\neq\Delta r$, $1\le K'\le|\Delta|^{1/2}$, and $G$ or $G'$ vanishes for $|\omega-\omega_0|\le K'|\Delta|^{-1/2}$, then $|\langle G,G'\rangle|\le C_N|\Delta|^{-1}(K'+\mathsf h)^{-N}$.

*Proof.* Let $R=|\Delta y|$. If $R\le|\Delta r|/2$ then $|h|\ge|\Delta r|/2\ge|\Delta|/3$ on $S$, and integrations by parts in $\rho$ give $O(|\Delta|^{-N'})$ for every $N'$; since $K'+\mathsf h\le2|\Delta|$, both claims follow. Let $R>|\Delta r|/2$, so $|\Delta|/3\le R\le|\Delta|$. Take a smooth partition of unity $1=\vartheta_++\vartheta_-+\vartheta_0$ on $S$ (a rotate of a fixed one), $\vartheta_\pm$ supported in $|\omega\mp\Delta y/R|\le1/2$ and equal to 1 for $|\omega\mp\Delta y/R|\le1/4$. On $\operatorname{supp}\vartheta_0$ we have $|\nabla h|\ge R/5$; each integration by parts in $\omega$ gains $CR^{-1}(1+|\Delta|^{1/2})\le CR^{-1/2}$. So this part is $O(R^{-N'})$. In the part with $\vartheta_\pm$ put $\nu=\pm\Delta y/R$ and $\omega=(1-|v|^2/2)\nu+(1-|v|^2/4)^{1/2}v$, $v\perp\nu$. Then $\langle\nu,\omega\rangle=1-|v|^2/2$, $|\omega-\nu|=|v|$, the Jacobian is smooth, and the part equals
$$\iint b_\pm(v,\rho)\,e(\rho(\Delta r\pm R))\,e(\mp\rho R|v|^2/2)\,dv\,d\rho ,\qquad|\partial_v^\alpha\partial_\rho^lb_\pm|\le C|\Delta|^{|\alpha|/2}\le C'R^{|\alpha|/2}.$$
Insert $1=\sum_{m\ge0}\lambda_m(v)$, $\lambda_0$ supported in $|v|\le2R^{-1/2}$, $\lambda_m$ ($m\ge1$) in $|v|\approx2^mR^{-1/2}$ with derivatives of order $l$ bounded by $C_l(2^{-m}R^{1/2})^{l}$. For $m\ge1$ the gradient in $v$ of the phase is $\approx2^mR^{1/2}$ and its second derivatives are $O(R)$; so each integration by parts in $v$ gains $C2^{-m}$. The factor $e(\rho(\Delta r\pm R))$ allows $N'$ integrations by parts in $\rho$ with gain $(1+|\Delta r\pm R|)^{-N'}$ and cost $(1+R|v|^2)^{N'}\le C2^{2mN'}$. So the term with $\lambda_m$ is at most $C(2^mR^{-1/2})^22^{-mN''}2^{2mN'}(1+|\Delta r\pm R|)^{-N'}$. With $N''=2N'+N+3$ the sum over $m$ is $\le CR^{-1}(1+|\Delta r\pm R|)^{-N'}$, and $|\Delta r\pm R|\ge\mathsf h$. This is (i). For (ii): for the sign with $\pm=-\operatorname{sgn}(\Delta r)$ we have $\nu=\omega_0$, $|\Delta r\pm R|=\mathsf h$ and $b_\pm(v,\rho)=0$ for $|v|\le K'|\Delta|^{-1/2}$. So only the $m$ with $2^{m+1}\ge K'(R/|\Delta|)^{1/2}\ge K'/2$ occur, and the sum is $\le CR^{-1}K'^{-N}(1+\mathsf h)^{-N'}$. For the other sign $|\Delta r\pm R|=|\Delta r|+R\ge|\Delta|$. $\square$

**5.4 Caps.** For large $H$ let $\Theta(H)$ be a maximal $\delta$-separated subset of $S$, $\delta=\delta(H)$, and $\chi_\tau$, $\tau\in\Theta(H)$, smooth functions with $0\le\chi_\tau\le1$, $\operatorname{supp}\chi_\tau\subset\{|\omega-\omega_\tau|\le2\delta\}$ (I write $\omega_\tau$ for the point $\tau$), $\sum_\tau\chi_\tau^2=1$, $|\partial^\alpha\chi_\tau|\le C_\alpha\delta^{-|\alpha|}$. The caps have bounded overlap; for $\mathcal Z\subset S$ the number of $\tau$ with $\omega_\tau\in\mathcal Z$ is at most $C\delta^{-2}|\{\omega:\operatorname{dist}(\omega,\mathcal Z)\le\delta\}|$; $\#\Theta(H)\le C\delta^{-2}\le CH$. I shall often use Archimedes' theorem: $\langle\omega,\nu\rangle$ is uniformly distributed on $[-1,1]$.

Two points $P,P'\in\mathbb R^4$ *interact at $\tau\in\Theta(H)$* if $|(\Delta y)_{\perp\omega_\tau}|\le K^3H^{1/2}$ and $|\pi_{\omega_\tau}(\Delta)|\le K^5$. Let $\mathsf k_\tau(P,P')$ be the supremum of $|\langle\chi_\tau G,\chi_\tau G'\rangle|$ over all packets $G$ at $P$, $G'$ at $P'$ of order $\le C\delta^{-1}$ (with the fixed constants).

**Lemma 5.3.** Let $H$ be large, and $|\Delta|\le4H$ or $|\Delta r|\le H$.
(i) $\mathsf k_\tau(P,P')\le C\delta^2$. If $P,P'$ do not interact at $\tau$, then $\mathsf k_\tau(P,P')\le C_NH^{-N}(1+|\Delta|/H)^{-N}$ for every $N$.
(ii) If $|\Delta|\ge1$, then $P,P'$ interact at no more than $CK^5\delta^{-2}|\Delta|^{-1}$ of the $\tau\in\Theta(H)$; if $|\Delta r|\le H$ and $|\Delta|>4H$, at none.
(iii) Let $X_i\le H\le L$, $P\in S_L$, $\mathcal A\subset S_L\setminus\{P\}$, and either $\mathcal A\subset\{|P'-P|\le4H\}$ or $H=L$. Then $\sum_{P'\in\mathcal A}\sum_{\tau\in\Theta(H)}\mathsf k_\tau(P,P')\le CuK^5\log H\le CK^6$.

*Proof.* In (5.3) $b$ is replaced by $b_\tau=\chi_\tau^2b$, supported in a cap of area $\le C\delta^2$, $|\partial_\omega^\alpha\partial_\rho^lb_\tau|\le C\delta^{-|\alpha|}$. This gives the first bound in (i). Let $v=|(\Delta y)_{\perp\omega_\tau}|$. On the cap $|(\Delta y)_{\perp\omega}-(\Delta y)_{\perp\omega_\tau}|\le4\delta|\Delta y|$.

(A) *If $v\ge16\delta|\Delta y|$*, then $v/2\le|\nabla h|\le2v$ on the cap; in a variable $\omega'$ with $\omega\approx\omega_\tau+\delta\omega'$ the phase has gradient $\ge c_4\delta v$, higher derivatives $O(\delta^2|\Delta y|)=O(\delta v)$, and the amplitude has bounded derivatives; so $\mathsf k_\tau\le C_N\delta^2(1+\delta v)^{-N}$. (B) *If $|h|\ge h_0$ on the cap*, integrations by parts in $\rho$ give $\mathsf k_\tau\le C_N\delta^2(1+h_0)^{-N}$.

Let $|\Delta|\le4H$ and suppose that $P,P'$ do not interact at $\tau$. If $v>K^3H^{1/2}$, then $16\delta|\Delta y|\le64KH^{1/2}\le v$, and (A) with $\delta v\ge K^4$ gives $\mathsf k_\tau\le C_NK^{-4N}$. If $v\le K^3H^{1/2}$ and $|h(\omega_\tau)|>K^5$, then on the cap $|h(\omega)-h(\omega_\tau)|\le3\delta(K^3H^{1/2}+4\delta|\Delta y|)\le3K^4+48K^2\le K^5/2$, so (B) with $h_0=K^5/2$ applies. As $K=H^{\varepsilon_1}$ and $N$ is arbitrary, (i) follows for $|\Delta|\le4H$. The same computation shows: if $P,P'$ interact at $\tau$, then $|h|\le2K^5$ on the cap of $\tau$. Since $h(\omega)=\Delta r+|\Delta y|\langle\omega,\Delta y/|\Delta y|\rangle$, the set $\{|h|\le2K^5\}$ has measure $\le CK^5/|\Delta y|\le CK^5/|\Delta|$ if $|\Delta y|\ge|\Delta r|/2$; if $|\Delta y|<|\Delta r|/2$ it is empty unless $|\Delta|\le6K^5$, and then the bound is trivial. By bounded overlap (ii) follows for $|\Delta|\le4H$.

Let now $|\Delta r|\le H$ and $|\Delta|>4H$. Then $|\Delta y|\ge\frac34|\Delta|>3H$. Interaction at $\tau$ would give $|\langle\Delta y,\omega_\tau\rangle|\le H+K^5$, $|\Delta y|\le H+K^5+K^3H^{1/2}<2H$, a contradiction. If $v\ge16\delta|\Delta y|$, (A) gives $\mathsf k_\tau\le C_N(\delta^2|\Delta y|)^{-N}\le C_N(K^2|\Delta|/H)^{-N}$. If $v<16\delta|\Delta y|$, then $|\langle\Delta y,\omega\rangle|\ge|\Delta y|/2$ on the cap, so $|h|\ge|\Delta y|/2-H\ge|\Delta y|/6$ there and (B) applies. Both bounds are $\le C_NH^{-N'}(|\Delta|/H)^{-N'}$ with $N'\to\infty$ as $N\to\infty$.

(iii) If $H=L$ then $|\Delta r|\le L$ for $P,P'\in S_L$. By (5.1), $S_L$ has at most $Cu2^m$ points with $2^m\le|\Delta|<2^{m+1}$ if $2^m\le4H$. So by (i), (ii) the interacting pairs contribute at most $\sum_{P'}CK^5|\Delta|^{-1}\le CuK^5\log H$. The other pairs contribute at most $C_NH\cdot H^{-N}\sum_{P'}(1+|\Delta|/H)^{-N}\le C_NuH^{2-N}$, where for $H=L$ the second part of (5.1) is used. Finally $u\log H\le CK$ by (5.2). $\square$

**Lemma 5.4 ($L^1$ norm of a cap piece).** Let $P=(y_0,r)$, $r\ge1$, $r^{-1/2}\le\delta\le1/100$, and let $G$ be a packet at $P$ of order $\le C\delta^{-1}$ which vanishes for $|\omega-\theta|>2\delta$, $\theta\in S$. Then $\|\mathcal VG\|_{L^1(\mathbb R^3)}\le Cr\delta^2$.

*Proof.* Let $x=y_0+\sigma\nu$, $\sigma\geq0$, $\nu\in S$. By the definition of $\mathcal V$, $\mathcal VG(x)=\iint\rho\,\hat g(\omega,\rho)e(\rho(\sigma\langle\nu,\omega\rangle-r))\,d\omega\,d\rho$. For $\sigma\le r/2$ the $\rho$-derivative of the phase is $\ge r/2$, so $|\mathcal VG|\le C\delta^2r^{-4}$, and this region contributes $\le C\delta^2r^{-1}$. For $\sigma>r/2$ put $\alpha=\min(|\nu-\theta|,|\nu+\theta|)$. I claim

(5.4) $|\mathcal VG(y_0+\sigma\nu)|\le C\sigma^{-1}(1+\alpha/\delta)^{-4}(1+|\sigma-r|)^{-4}$.

Then $\int\!\!\int|\mathcal VG|\sigma^2d\sigma d\nu\le C\int(1+\alpha/\delta)^{-4}d\nu\int_{r/2}^\infty\sigma(1+|\sigma-r|)^{-4}d\sigma\le C\delta^2r$. Note $\sigma\delta^2\ge1/2$.

*$\alpha\ge8\delta$.* For $|\omega-\theta|\le2\delta$ we have $\frac34\alpha\le\min(|\nu-\omega|,|\nu+\omega|)\le\frac54\alpha$, so $|\nu_{\perp\omega}|\ge\alpha/2$. With $\omega\approx\theta+\delta\omega'$ the phase $\rho\sigma\langle\nu,\omega\rangle$ has gradient $\ge c_4\mu$, $\mu=\sigma\alpha\delta\ge4$, and higher derivatives $O(\sigma\delta^2)=O(\mu)$. So integrations by parts in $\omega$ give a factor $C_N\mu^{-N}$. Further $\langle\nu,\omega\rangle=\pm(1-|\nu\mp\omega|^2/2)$, hence $|\sigma\langle\nu,\omega\rangle-r|\ge|\sigma-r|-\sigma\alpha^2$ in both cases. If $|\sigma-r|\ge2\sigma\alpha^2$, additional integrations by parts in $\rho$ give the factor $C(1+|\sigma-r|)^{-4}$. If $|\sigma-r|<2\sigma\alpha^2$, then $1+|\sigma-r|\le1+4\sigma\alpha^2\cdot\sigma\delta^2\le5\mu^2$. So $|\mathcal VG|\le C\delta^2\mu^{-4}(1+|\sigma-r|)^{-4}$ in both cases, and $\mu^{-4}=(\sigma\delta^2)^{-4}(\alpha/\delta)^{-4}\le8(\sigma\delta^2)^{-1}(\alpha/\delta)^{-4}$. This is (5.4).

*$\alpha=|\nu+\theta|<8\delta$.* Then $\langle\nu,\omega\rangle\le-1/2$, the $\rho$-derivative of the phase is $\ge r+\sigma/2$ in absolute value, and $|\mathcal VG|\le C\delta^2(\sigma+r)^{-9}$.

*$\alpha=|\nu-\theta|<8\delta$.* Use the coordinates $v\perp\nu$ of the proof of Lemma 5.2. The amplitude $\tilde b(v,\rho)$ is supported in $|v|\le10\delta$, $|\partial_v^\beta\partial_\rho^l\tilde b|\le C\delta^{-|\beta|}$. With $v=\delta v'$, $\lambda=\rho\sigma\delta^2\ge c_4$,
$$\mathcal VG=\int e(\rho(\sigma-r))\,\delta^2\Bigl[\int\tilde b(\delta v',\rho)e(-\lambda|v'|^2/2)dv'\Bigr]d\rho,\qquad[\dots]=(i\lambda)^{-1}\int F[\tilde b(\delta\,\cdot,\rho)](\zeta)e(|\zeta|^2/(2\lambda))d\zeta .$$
So $[\dots]$ and its $\rho$-derivatives are $O((\sigma\delta^2)^{-1})$, and four integrations by parts in $\rho$ give $|\mathcal VG|\le C\sigma^{-1}(1+|\sigma-r|)^{-4}$. $\square$

**5.5 Products of cutoffs.** If $0\le\psi_l\le1$, $|\partial^\alpha\psi_l|\le C_\alpha D_l^{|\alpha|}$ ($1\le l\le m$) and $D_{l+1}\ge1.3D_l$, then $|\partial^\alpha\prod_l\psi_l|\le C'_\alpha D_m^{|\alpha|}$ with $C'_\alpha$ independent of $m$: by Leibniz' rule the left side is at most $C\sum_{l_1,\dots,l_{|\alpha|}}\prod_iD_{l_i}=C(\sum_lD_l)^{|\alpha|}$, because factors without derivatives are $\le1$ and at most $|\alpha|$ factors carry derivatives.

## 6. Counting contacts at comparable scales

In this section all constants are absolute. For $x=(x',x_4)$, $\tilde x\in\mathbb R^3\times\mathbb R$ let $\langle x,\tilde x\rangle_L=\langle x',\tilde x'\rangle-x_4\tilde x_4$, $Q_L(x)=\langle x,x\rangle_L$, and $n(\omega)=(\omega,-1)$. Then $Q_L(n(\omega))=0$ and $\langle x,n(\omega)\rangle_L=\pi_\omega(x)$.

**Lemma 6.1 (contacts).** Let $H$ be large and let $A,B$ be finite subsets of a cube of side $C_0H$ in $\mathbb R^4$ such that $A$ is 1-separated, $\#(A\cap\mathbf B)\le H^\eta R$ for every ball $\mathbf B$ of radius $R\ge1$, and $\#B\le H^{1+\eta}$. Let $\Theta\subset S$ be $H^{-1/2}$-separated. For $P\in A$, $Y\in B$, $\tau\in\Theta$ write $P\sim_\tau Y$ if, with $\Delta=Y-P$,
$$|\Delta|\ge H^{1-\eta},\qquad|(\Delta y)_{\perp\omega_\tau}|\le H^{1/2+\eta},\qquad|\pi_{\omega_\tau}(\Delta)|\le H^{\eta},$$
and let $b(P)=\#\{\tau\in\Theta:P\sim_\tau Y\text{ for some }Y\in B\}$. Then $\sum_{P\in A}b(P)\le H^{1-c}(\#A+\#B)$.

*Proof.* *Step 0: elementary facts.* If $P\sim_\tau Y$ let $a=\langle\Delta y,\omega_\tau\rangle$. Then $\Delta r=-a+O(H^\eta)$, so

(6.1) $\Delta=a\,n(\omega_\tau)+O(H^{1/2+\eta})$, $\ \tfrac12H^{1-\eta}\le|a|\le CH$, $\quad$ (6.2) $Q_L(\Delta)=|(\Delta y)_{\perp\omega_\tau}|^2+a^2-(\Delta r)^2=O(H^{1+2\eta})$.

By (6.1), $\omega_\tau$ has distance $\le CH^{-1/2+2\eta}$ from $\omega_0(P,Y)=-\operatorname{sgn}(\Delta r)\Delta y/|\Delta y|$. So for given $P,Y$ there are at most $CH^{4\eta}$ such $\tau$. Moreover $\#\Theta\le CH$, and for $\rho>0$ at most $CH(\rho+H^{-1/2})$ points of $\Theta$ lie in a band $\{\omega\in S:|\langle\omega,\nu\rangle-s|\le\rho\}$, at most $C(1+H\rho^2)$ in a ball of radius $\rho$.

*Step 1: many common partners.* Call $P$ *rich* if $b(P)\ge H^{1-c}$; let $A_r$ be the set of rich points and $m=\#A_r$. Suppose $m\ge1$. For $P\in A_r$ choose for each contacted $\tau$ one $Y$ with $P\sim_\tau Y$. The set $\Gamma(P)\subset B$ of the chosen $Y$ has $\#\Gamma(P)\ge c_4H^{-4\eta}b(P)\ge c_4H^{1-c-4\eta}$, and there is an injective map $Y\mapsto\tau(P,Y)$ from $\Gamma(P)$ to $\Theta$ with $P\sim_{\tau(P,Y)}Y$. In particular

(6.3) if $A_r\ne\emptyset$, then $\#B\ge H^{1-2c}$.

By the Cauchy–Schwarz inequality
$$\sum_{P,X\in A_r}\#(\Gamma(P)\cap\Gamma(X))=\sum_{Y\in B}\#\{P\in A_r:Y\in\Gamma(P)\}^2\ge\frac{(\sum_{P\in A_r}\#\Gamma(P))^2}{\#B}\ge c_4m^2H^{1-2c-9\eta}.$$
So there is $P\in A_r$ with $\sum_{X\in A_r}\#(\Gamma(P)\cap\Gamma(X))\ge c_4mH^{1-2c-9\eta}$. As each term is $\le\#\Theta\le CH$, the set $\mathcal X$ of those $X\in A_r$ with $\#(\Gamma(P)\cap\Gamma(X))\ge H^{1-3c}$ satisfies $\#\mathcal X\ge mH^{-3c}$. Fix this $P$. For $X\in\mathcal X$ put $x=X-P$. For $Y\in\Gamma(P)\cap\Gamma(X)$ put $v=v_Y=Y-P$, $\omega_Y=\omega_{\tau(P,Y)}$; the directions $\omega_Y$ are different for different $Y$. By (6.2) for $(P,Y)$ and $(X,Y)$, $Q_L(v)$ and $Q_L(v-x)$ are $O(H^{1+2\eta})$, hence

(6.4) $2\langle x,v_Y\rangle_L=Q_L(x)+O(H^{1+2\eta})$ for all $Y\in\Gamma(P)\cap\Gamma(X)$.

*Step 2: no $X\in\mathcal X$ has $H^{4c}\le|x|\le H^{1-4c}$.* By (6.1) $\langle x,v_Y\rangle_L=a_Y\pi_{\omega_Y}(x)+O(|x|H^{1/2+\eta})$ with $|a_Y|\ge\frac12H^{1-\eta}$. With (6.4), $|Q_L(x)|\le|x|^2$ and $\hat x=x/|x|$ we get for $H^{4c}\le|x|\le H^{1-4c}$
$$|\pi_{\omega_Y}(\hat x)|\le CH^{-1+\eta}\bigl(|x|+H^{1/2+\eta}+H^{1+2\eta}|x|^{-1}\bigr)\le CH^{-4c+3\eta}=:w .$$
Here $\pi_\omega(\hat x)=\hat x_4+\langle\hat x',\omega\rangle$. If $|\hat x'|\ge1/4$, the set of $\omega$ with $|\pi_\omega(\hat x)|\le w$ is a band $\{|\langle\omega,\nu\rangle-s|\le4w\}$; otherwise it is empty. So $\#(\Gamma(P)\cap\Gamma(X))\le CH^{1-4c+3\eta}<H^{1-3c}$, a contradiction.

*Step 3: the $X\in\mathcal X$ with $|x|>H^{1-4c}$.* Let $n_0=\#(\Gamma(P)\cap\Gamma(X))\ge H^{1-3c}$. Consider quadruples $(Y_1,\dots,Y_4)\in(\Gamma(P)\cap\Gamma(X))^4$, $\omega_i=\omega_{Y_i}$. Call it *good* if $|\omega_2-\omega_1|\ge H^{-2c}$, $\operatorname{dist}(\omega_3,\ell)\ge H^{-4c}$, $\operatorname{dist}(\omega_4,\Pi)\ge H^{-4c}$, where $\ell$ is the line through $\omega_1,\omega_2$ and $\Pi$ the plane through $\omega_1,\omega_2,\omega_3$. Given $Y_1$, at most $CH^{1-4c}$ of the $Y_2$ violate the first condition; given $Y_1,Y_2$, at most $CH^{1-4c}$ of the $Y_3$ violate the second one (the $H^{-4c}$-neighbourhood of $\ell$ lies in that of a plane containing $\ell$, and this cuts $S$ in a band); the same holds for $Y_4$. As $CH^{1-4c}\le n_0/8$, at least $n_0^4/2\ge\frac12H^{4-12c}$ quadruples are good. Goodness depends on $P$ and the quadruple only, not on $X$.

For a good quadruple let $v_i=Y_i-P=a_in(\omega_i)+O(H^{1/2+\eta})$. The determinant of the matrix with rows $n(\omega_i)=(\omega_i,-1)$ is $\pm\det(\omega_2-\omega_1,\omega_3-\omega_1,\omega_4-\omega_1)$, of absolute value $|\omega_2-\omega_1|\operatorname{dist}(\omega_3,\ell)\operatorname{dist}(\omega_4,\Pi)\ge H^{-10c}$. Hence
$$|\det(v_1,\dots,v_4)|\ge(\tfrac12H^{1-\eta})^4H^{-10c}-CH^{7/2+\eta}\ge H^{4-11c},$$
because $4\eta<c$ and $11c<1/2-\eta$. By Cramer's rule the inverse of the matrix with rows $v_i$ has norm $\le CH^3/H^{4-11c}=CH^{-1+11c}$. Let $\mathsf a\in\mathbb R^4$ be the solution of $2\langle\mathsf a,v_i\rangle_L=1$, $i=1,\dots,4$. It depends only on $P$ and the quadruple, and $|\mathsf a|\le CH^{-1+11c}$. Let $X\in\mathcal X$, $|x|>H^{1-4c}$, and let the quadruple be a good one in $(\Gamma(P)\cap\Gamma(X))^4$. Put $\mathsf q=Q_L(x)$. By (6.4) $2\langle x-\mathsf q\mathsf a,v_i\rangle_L=O(H^{1+2\eta})$, so
$$x=\mathsf q\mathsf a+z,\qquad|z|\le CH^{11c+2\eta}\le H^{12c}.$$
Therefore $|\mathsf q||\mathsf a|\ge|x|-|z|\ge\frac12H^{1-4c}$ and $|\mathsf q|\ge c_4H^{2-15c}$. Insert $x$ in $\mathsf q=Q_L(x)=\mathsf q^2Q_L(\mathsf a)+2\mathsf q\langle\mathsf a,z\rangle_L+Q_L(z)$ and divide by $\mathsf q$:
$$1=\mathsf qQ_L(\mathsf a)+O(H^{-1+23c})+O(H^{24c-2+15c})=\mathsf qQ_L(\mathsf a)+O(H^{-1+23c}).$$
So $Q_L(\mathsf a)\ne0$, and, since $|\mathsf q|\le CH^2$, $\mathsf q=Q_L(\mathsf a)^{-1}+O(H^{1+23c})$, $x=Q_L(\mathsf a)^{-1}\mathsf a+O(H^{34c})$. Hence, for a given quadruple, all these $X$ lie in one ball of radius $CH^{34c}$, which contains at most $H^{35c}$ points of $A$.

Count the pairs (good quadruple, $X$) in two ways. The number of quadruples is at most $(\#\Gamma(P))^4\le CH^4$. So $\#\{X\in\mathcal X:|x|>H^{1-4c}\}\cdot\frac12H^{4-12c}\le CH^{4+35c}$, that is, there are at most $CH^{47c}$ such $X$.

*Step 4: conclusion.* The ball $|x|\le H^{4c}$ contains at most $H^{4c+\eta}$ points of $A$. Therefore $mH^{-3c}\le\#\mathcal X\le CH^{47c}$ and $m\le H^{51c}$. Finally
$$\sum_{P\in A}b(P)\le H^{1-c}\#A+m\cdot CH\le H^{1-c}\#A+CH^{1+51c}\mathbf 1_{\{A_r\neq\emptyset\}}\le H^{1-c}\#A+CH^{53c}\#B$$
by (6.3), and $53c<1-c$. $\square$

*Remarks.* 1. The lemma says: on average over $P$ the contacts with $B$ at distance $\ge H^{1-\eta}$ occupy at most the proportion $H^{-c}$ of the $\approx H$ directions. Without averaging this is false: a point $P$ and $H$ points $Y$ on its light cone. The four-point argument shows that not many points $P$ can have this property. 2. Only the size of $B$ is used, not its density.

## 7. Contacts with other radius scales

Constants are absolute. $L,L',t$ are radius scales (powers of two), $\delta=\delta(L)=L^{\varepsilon_1-1/2}$, $K=L^{\varepsilon_1}$, $M_1=K^{20}$, $\Theta=\Theta(L)$, $\#\Theta\le C\delta^{-2}\le CL$. All sets $S_L$ belong to the same $j,u$, and $u\le L^{\varepsilon_1/10}$.

For $\Delta=Y-P$ with $\Delta y\ne0\ne\Delta r$ we have by definition of $\omega_0,\mathsf h$

(7.1) $\Delta=a\,n(\omega_0(P,Y))+(0,\beta)$, $\ |a|=|\Delta y|$, $|\beta|=\mathsf h(P,Y)$, $\ |Q_L(\Delta)|=\mathsf h(P,Y)(|\Delta y|+|\Delta r|)$.

**Lemma 7.1 (much larger spheres).** Let $L$ be large, let $A\subset S_L$ be contained in a cube of side $C_0L$, and let $\mathcal Y$ be a finite subset of $\bigcup\{S_{L'}:L'\ge L^{1/(1-c')}\}$. For $P\in A$ let $b^*(P)$ be the number of $\tau\in\Theta$ for which there is $Y\in\mathcal Y$ with
$$\mathsf h(P,Y)\le L^{2\varepsilon_2},\qquad|\omega_0(P,Y)-\omega_\tau|\le4\delta .$$
Then $\sum_{P\in A}b^*(P)\le L^{1-\varepsilon_2/3}(\#A+\#\mathcal Y)$.

*Proof.* A pair $(P,Y)$ serves at most $C$ caps $\tau$. So there are $\Gamma(P)\subset\mathcal Y$ and injective maps $Y\mapsto\tau(P,Y)$ on $\Gamma(P)$ with $\#\Gamma(P)\ge c_4b^*(P)$ and the above relation for $\tau=\tau(P,Y)$. Let $\mathcal E=\sum_{P\in A}\#\Gamma(P)$. By Cauchy–Schwarz $\mathcal E^2\le\#\mathcal Y\sum_{P,X\in A}\#(\Gamma(P)\cap\Gamma(X))$.
Let $P,X\in A$, $x=X-P$, $d=|x|\ge L^{4\varepsilon_2}$, and $Y\in\Gamma(P)\cap\Gamma(X)$, $Y\in S_{L'}$, $v=Y-P$. Since $L'$ is much larger than $L$, $L'/2\le|\Delta r|\le2L'$ and $L'/3\le|\Delta y|\le3L'$ for the pairs $(P,Y)$, $(X,Y)$. By (7.1) $Q_L(v)$ and $Q_L(v-x)$ are $O(L^{2\varepsilon_2}L')$, so $2\langle x,v\rangle_L=Q_L(x)+O(L^{2\varepsilon_2}L')$; and $\langle x,v\rangle_L=a\pi_{\omega_0(P,Y)}(x)+O(L^{2\varepsilon_2}d)$, $|a|\ge L'/3$. With $\hat x=x/d$, $d\le CL$ and $L/L'\le L^{-c'}=L^{-100\varepsilon_2}$,
$$|\pi_{\omega_0(P,Y)}(\hat x)|\le C\Bigl(\frac d{L'}+\frac{L^{2\varepsilon_2}}d+\frac{L^{2\varepsilon_2}}{L'}\Bigr)\le CL^{-2\varepsilon_2},\qquad|\pi_{\omega_{\tau(P,Y)}}(\hat x)|\le CL^{-2\varepsilon_2}.$$
As in Step 2 of Lemma 6.1 the $\omega_\tau$ with this property lie in a band of width $CL^{-2\varepsilon_2}$, or there are none; so $\#(\Gamma(P)\cap\Gamma(X))\le CL^{1-2\varepsilon_2}$. For given $P$ there are at most $2uL^{4\varepsilon_2}$ points $X\in A$ with $|x|<L^{4\varepsilon_2}$, and for them $\#(\Gamma(P)\cap\Gamma(X))\le\#\Theta\le CL$. Hence
$$\mathcal E^2\le C\#\mathcal Y\bigl(\#A\cdot uL^{1+4\varepsilon_2}+(\#A)^2L^{1-2\varepsilon_2}\bigr).$$
If $\#\mathcal Y\le L^{1+\varepsilon_2}$, then $\mathcal E\le C(\#A\,\#\mathcal Y)^{1/2}(uL^{1+4\varepsilon_2})^{1/2}+C\#A\,L^{1-\varepsilon_2/2}$, which suffices. If $\#\mathcal Y>L^{1+\varepsilon_2}$, use $\#A\le CuL$: $\mathcal E\le\#A\cdot CL\le CuL^2\le CuL^{1-\varepsilon_2}\#\mathcal Y$. $\square$

**Planks.** For $\tau\in\Theta(H)$ let $\Lambda_\tau(P)=((y)_{\perp\omega_\tau},\pi_{\omega_\tau}(P))\in\omega_\tau^\perp\times\mathbb R\cong\mathbb R^3$. Partition $\mathbb R^3$ into translates of a half-open box with sides $M_1H^{1/2},M_1H^{1/2},M_1$ ($M_1=K(H)^{20}$), the $\omega_\tau^\perp$-sides first. The preimages of these boxes under $\Lambda_\tau$ are called *$\tau$-planks*. For $P,P_1$ in one $\tau$-plank we have with $z_1\perp\omega_\tau$

(7.2) $P_1-P=a_1n(\omega_\tau)+(z_1,\beta_1)$, $\ |z_1|\le2M_1H^{1/2}$, $\ |\beta_1|\le M_1$, $\ |a_1|\le|r_1-r|+M_1$.

**Lemma 7.2.** Let $L$ be large, $\tau\in\Theta(L)$, and let $P,P_1\in S_L$ lie in one $\tau$-plank of the scale $H=L$.
(i) *(near scales)* Let $L^{1-c'}\le t\le L/128$, $Y\in S_t$, $\mathsf h(P_1,Y)\le t^{\varepsilon_2}$, $|\omega_0(P_1,Y)-\omega_\tau|\le4t^{\varepsilon_2}L^{-1/2}$. Then $P\sim_\tau Y$ in the sense of Lemma 6.1 with $H=L$, and $|P-Y|\le CL$.
(ii) *(far scales)* Let $L'\ge L^{1/(1-c')}$, $Y\in S_{L'}$, $\mathsf h(P_1,Y)\le L^{\varepsilon_2}$, $|\omega_0(P_1,Y)-\omega_\tau|\le3\delta$. Then $\mathsf h(P,Y)\le L^{2\varepsilon_2}$ and $|\omega_0(P,Y)-\omega_\tau|\le4\delta$.

*Proof.* Write $\omega_0=\omega_0(P_1,Y)$, $Y-P_1=a\,n(\omega_0)+(0,\beta)$ by (7.1), and $P_1-P$ as in (7.2) with $H=L$, $|a_1|\le L+M_1\le2L$.

(i) $|a|\le3L$, $|\beta|\le L^{\varepsilon_2}$. The component of $(Y-P_1)_y=a\omega_0$ orthogonal to $\omega_\tau$ is at most $3L\cdot4L^{\varepsilon_2-1/2}$, and $\pi_{\omega_\tau}(Y-P_1)=-a|\omega_0-\omega_\tau|^2/2+\beta=O(L^{2\varepsilon_2})$. With (7.2): $|((Y-P)_y)_{\perp\omega_\tau}|\le12L^{1/2+\varepsilon_2}+2M_1L^{1/2}\le L^{1/2+\eta}$, $|\pi_{\omega_\tau}(Y-P)|\le CL^{2\varepsilon_2}+M_1\le L^\eta$, since $20\varepsilon_1<2\varepsilon_2<\eta$. Finally $|Y-P|\ge r_P-r_Y\ge L-2t\ge L/2$.

(ii) Now $L'/3\le|a|\le3L'$, $|\beta|\le L^{\varepsilon_2}$. Put $x_1=P_1-P$, $v_1=Y-P_1$. Then $|Q_L(v_1)|\le CL^{\varepsilon_2}L'$, $Q_L(x_1)=|z_1|^2+2a_1\beta_1-\beta_1^2=O(M_1^2L)$, and $\langle v_1,x_1\rangle_L=a\pi_{\omega_0}(x_1)+O(L^{\varepsilon_2}L)$ with
$$\pi_{\omega_0}(x_1)=-\tfrac12a_1|\omega_\tau-\omega_0|^2+\langle z_1,\omega_0-\omega_\tau\rangle+\beta_1=O(L\delta^2+M_1L^{1/2}\delta+M_1)=O(M_1K).$$
Since $M_1K=L^{21\varepsilon_1}\le L^{\varepsilon_2}$ and $M_1^2L\le L^{1+\varepsilon_2}\le L'$, we get $Q_L(Y-P)=O(L^{\varepsilon_2}L')$, and by (7.1) $\mathsf h(P,Y)=O(L^{\varepsilon_2})\le L^{2\varepsilon_2}$. The $y$-component of $Y-P$ is $a\omega_0+a_1\omega_\tau+z_1$ with $|a_1|+|z_1|\le3L\le9L^{-c'}|a|$. Its component orthogonal to $\omega_\tau$ is $\le3\delta|a|+2M_1L^{1/2}\le(3\delta+6M_1L^{-1/2-c'})|a|\le3.1\delta|a|$, its length is $\ge0.99|a|$, and its component along $\omega_\tau$ has the sign of $a$. As $r_Y>r_P$ and $r_Y>r_{P_1}$, $\omega_0(P,Y)$ is the negative of its direction, as for $P_1$. So $|\omega_0(P,Y)-\omega_\tau|\le4\delta$. $\square$

## 8. One radius scale: planks, ladder, deletion

**8.1 Grids and packets.** Fix a radius scale $L\ge L_0$ ($L_0$ is chosen in 9.2; $L_0\ge X_k^2$, $L_0\geq Z_k$) and $S_L=S_{L,j,u}$. Let $w$ be uniformly distributed in $[-L,0)^4$, $\mathcal D^w_H=\mathcal D_H+w$ ($\mathcal D_H$: the dyadic cubes of side $H$ in $\mathbb R^4$, half-open, nested). For $H\le L$ the translate is uniformly distributed modulo $H$, so

(8.1) for $P,P'\in\mathbb R^4$ and $H\le L$ the probability that $P,P'$ lie in different cubes of $\mathcal D_H^w$ is $\le2|P-P'|/H$.

Apply A, Proposition 4.1 to the 1-separated set $S_L-w$ (the radii stay $\ge1$) and the coefficients $a_Pr_P/(2L)$; let $A'^{(i)}_{P-w}$ be the functions obtained and $A_P^{(i)}(\omega,t)=A'^{(i)}_{P-w}(\omega,t-\pi_\omega(w))$. As $\pi_\omega(P)=\pi_\omega(P-w)+\pi_\omega(w)$, translation in $t$ by $\pi_\omega(w)$ shows that (a), (b), (c) of that proposition hold for $S_L$ and $A_P^{(i)}$ with $\mathcal D^w$ in place of $\mathcal D$, with constants independent of $w$. By (c) the functions
$$G_P=G_P^{(i)}=\frac{a_Pr_P}{2L}\bigl(A_P^{(i-1)}-A_P^{(i)}\bigr)\varphi(t-\pi_\omega(P)),\qquad P\in S_L,\ 1\le i\le k,$$
are packets at $P$ of order $D_i$, with fixed constants (independent of $w,L$), and $g_P^{(i)}=2LG_P^{(i)}$. By (b)

(8.2) $\sum_{Q\in\mathcal D^w_{X_i}}\|\sum_{P\in S_L\cap Q}G^{(i)}_P\|_{L^2(S\times\mathbb R)}^2\le CU^{3\varepsilon}E\,\#S_L.$

**8.2 The ladder.** Fix $i$. Let $H_J=L$; if $H_j>X_i$ is defined, let $H_{j-1}$ be the least power of two $\ge H_j^{1-\gamma}$ if this number is $>X_i$, and otherwise let $H_{j-1}=X_i$ be the last member; number the sequence so that the last member is $H_0=X_i$. Since $X_i\ge2^B$, $B\ge2/\gamma$, we have

(8.3) $H_j^{1-\gamma}\le H_{j-1}\le H_j/2$, $1\le j\le J$; $H_0=X_i$, $H_J=L$.

Put $K_j=K(H_j)$, $\delta_j=\delta(H_j)=H_j^{\varepsilon_1-1/2}$, $\Theta_j=\Theta(H_j)$. For each $j$ and $\tau\in\Theta_j$ fix a partition of $\mathbb R^4$ into $\tau$-planks of the scale $H_j$ (Section 7), with a translation vector uniformly distributed in the box; all these vectors (for all $i,j,\tau$) and $w$ are independent. $T_\tau(P)$ is the $\tau$-plank containing $P$. $Q_j(P)$ is the cube of $\mathcal D^w_{H_j}$ containing $P$ if $j<J$, and $Q_J(P)=\mathbb R^4$.

*Bad planks.* For $1\le j\le J$, $\tau\in\Theta_j$ and $P\in S_L$ the plank $T_\tau(P)$ is *bad for $P$* if

(B1) the set $T_\tau(P)\cap Q_j(P)\cap S_L$ contains two points of distance $\ge H_j^{1-4\gamma}$,

or if $j=J$ and one of the conditions (B2), (B3) of Section 9 holds (they depend only on $T_\tau(P)$). This depends only on the set $T_\tau(P)\cap Q_j(P)$, not on $P$ in it. Otherwise it is *good*. Put
$$\psi_P^{(j)}=\sum_{\tau\in\Theta_j:\,T_\tau(P)\text{ good}}\chi_\tau^2,\qquad\Psi_P^{(j)}=\prod_{l=1}^j\psi_P^{(l)},\qquad\Psi_P=\Psi_P^{(J)},\qquad\Psi_P^{(0)}=1 .$$
These functions of $\omega$ have values in $[0,1]$. By 5.5, (8.3) and (5.2), $\Psi_P^{(j)}$ has derivatives $O(\delta_j^{-|\alpha|})$, and $\Psi_P^{(j)}G_P$ is a packet at $P$ of order $C\delta_j^{-1}$, $0\le j\le J$ (with $\delta_0^{-1}$ replaced by $D_i$ for $j=0$; note $D_i\le\delta_1^{-1}$), with constants independent of $J,L,w$ and of all translations.

**Lemma 8.1 ($L^2$).** For $0\le j\le J$ let $F_Q^{(j)}=\sum_{P\in S_L\cap Q}\Psi_P^{(j)}G_P$, where $Q\in\mathcal D^w_{H_j}$ if $j<J$, and $Q=\mathbb R^4$ if $j=J$. For every value of the translations
$$\sum_Q\|F_Q^{(j)}\|_2^2\le\sum_{Q'\in\mathcal D^w_{H_{j-1}}}\|F_{Q'}^{(j-1)}\|_2^2+\mathcal R_j,\qquad 1\le j\le J,$$
where $\mathcal R_j\ge0$ is a random variable with expectation $\le CH_j^{-\varepsilon_1}\#S_L$.

*Proof.* Write $H=H_j$, $K=K_j$, $\Theta=\Theta_j$, $G'_P=\Psi_P^{(j-1)}G_P$. For fixed $Q$ we have $F_Q^{(j)}=\sum_{\tau\in\Theta}\chi_\tau^2f_\tau$, $f_\tau=\sum_{T\text{ good}}f_T$, $f_T=\sum_{P\in S_L\cap Q\cap T}G'_P$, $T$ running over the $\tau$-planks. By the Cauchy–Schwarz inequality and $\sum\chi_\tau^2=1$, $\|F_Q^{(j)}\|^2\le\sum_\tau\|\chi_\tau f_\tau\|^2$. Next

(8.4) $\|\chi_\tau f_\tau\|^2\le\sum_{T\text{ good}}\|\chi_\tau f_T\|^2+\sum'|\langle\chi_\tau G'_P,\chi_\tau G'_{P'}\rangle|$,

$\sum'$ over the pairs $P,P'\in S_L\cap Q$ with $T_\tau(P)\ne T_\tau(P')$. For a good $T$ split $f_T=\sum_{Q'}f_{T,Q'}$ according to the cubes $Q'\in\mathcal D^w_{H_{j-1}}$. Two points of $S_L\cap Q\cap T$ have distance $<H^{1-4\gamma}$. So

(8.5) $\|\chi_\tau f_T\|^2\le\sum_{Q'}\|\chi_\tau f_{T,Q'}\|^2+\sum''|\langle\chi_\tau G'_P,\chi_\tau G'_{P'}\rangle|$,

$\sum''$ over the pairs $P,P'\in S_L\cap Q\cap T$ with $|P-P'|<H^{1-4\gamma}$ in different cubes $Q'$. Finally, for each $Q'$, with $F_{Q'}=F_{Q'}^{(j-1)}=\sum_{P\in S_L\cap Q'}G'_P$ and adding the bad planks,

(8.6) $\sum_{T\text{ good}}\|\chi_\tau f_{T,Q'}\|^2\le\sum_{T}\|\chi_\tau f_{T,Q'}\|^2\le\|\chi_\tau F_{Q'}\|^2+\sum'|\langle\chi_\tau G'_P,\chi_\tau G'_{P'}\rangle|$,

$\sum'$ over $P,P'\in S_L\cap Q'$ with $T_\tau(P)\ne T_\tau(P')$. (For $j<J$ the $Q'\subset Q$ form a partition of $Q$; for $j=J$ they form a partition of $\mathbb R^4$.) Since $\sum_\tau\|\chi_\tau F_{Q'}\|^2=\|F_{Q'}\|^2$, the asserted inequality holds with
$$\mathcal R_j=\sum_{P\in S_L}\sum_{P'\in\mathcal A(P)}\sum_{\tau\in\Theta}\mathsf k_\tau(P,P')\bigl(2\cdot\mathbf 1[T_\tau(P)\ne T_\tau(P')]+\mathbf 1[|P-P'|<H^{1-4\gamma},\,Q_{j-1}(P)\ne Q_{j-1}(P')]\bigr),$$
$\mathcal A(P)=\{P'\in S_L:P'\ne P\}$ if $j=J$, and $\mathcal A(P)=\{P'\in S_L:P'\neq P,|P'-P|\le2H\}$ if $j<J$. ($G'_P$ is a packet of order $\le C\delta^{-1}$, so $|\langle\chi_\tau G'_P,\chi_\tau G'_{P'}\rangle|\le\mathsf k_\tau(P,P')$; here $Q_{j-1}(P)$ denotes the cube of $\mathcal D^w_{H_{j-1}}$.) The numbers $\mathsf k_\tau(P,P')$ are not random. If $P,P'$ interact at $\tau$, then $|(\Delta y)_{\perp\omega_\tau}|\le K^3H^{1/2}$, $|\pi_{\omega_\tau}(\Delta)|\le K^5$, and therefore the probability of $T_\tau(P)\ne T_\tau(P')$ is at most $2K^3H^{1/2}/(M_1H^{1/2})+K^5/M_1\le3K^{-15}$. The pairs which do not interact contribute at most $C\#S_L$ times $H^{-1}$, by Lemma 5.3 (i) as in the proof of (iii). By (8.1), (8.3), for $|P-P'|<H^{1-4\gamma}$ the probability of $Q_{j-1}(P)\ne Q_{j-1}(P')$ is at most $2H^{1-4\gamma}/H^{1-\gamma}=2H^{-3\gamma}$. With Lemma 5.3 (iii) the expectation of $\mathcal R_j$ is at most
$$C\#S_L\bigl(K^6K^{-15}+H^{-1}+K^6H^{-3\gamma}\bigr)\le CH^{-\varepsilon_1}\#S_L,$$
since $7\varepsilon_1<3\gamma$ (indeed $\varepsilon_1=\gamma/4000$). $\square$

**Lemma 8.2 (cost of (B1)).** For every value of the translations
$$\sum_{P\in S_L}\sum_{j=1}^J\delta_j^2\,\#\{\tau\in\Theta_j:T_\tau(P)\text{ is bad for $P$ by (B1)}\}\le CX_i^{-c/2}\#S_L .$$

*Proof.* Let $H=H_j$ and let $T=T_\tau(P)$ be bad by (B1): there are $P_1,P_2\in T\cap Q_j(P)\cap S_L$ with $|P_1-P_2|\ge H^{1-4\gamma}$. Then $|P_l-P|\ge\frac12H^{1-4\gamma}\ge H^{1-\eta}$ for $l=1$ or $l=2$ (as $4\gamma<\eta$), and by (7.2) $|((P_l-P)_y)_{\perp\omega_\tau}|\le2M_1H^{1/2}\le H^{1/2+\eta}$, $|\pi_{\omega_\tau}(P_l-P)|\le M_1\le H^\eta$. So $P\sim_\tau P_l$ in the sense of Lemma 6.1, with $\Theta=\Theta_j$ (which is $H^{-1/2}$-separated). If $j<J$ we apply Lemma 6.1 to $A=B=S_L\cap Q$ for each $Q\in\mathcal D^w_{H}$: $A$ has at most $2u\cdot2H\le H^{1+\eta}$ points and satisfies the density hypothesis, by (5.1) and (5.2). If $j=J$, $H=L$, then $|P_l-P|\le4L$ by (7.2), and we apply it to $A=S_L\cap Q$, $B=S_L\cap Q^*$ for the $Q\in\mathcal D^w_L$, where $Q^*$ is the concentric cube of side $9L$; again $\#B\le CuL\le L^{1+\eta}$, and the $Q^*$ have bounded overlap. In all cases $\sum_{P\in S_L}\#\{\tau\in\Theta_j:\dots\}\le CH_j^{1-c}\#S_L$. Multiply by $\delta_j^2=H_j^{2\varepsilon_1-1}$ and sum over $j$: $\sum_jH_j^{-c+2\varepsilon_1}\le CX_i^{-c/2}$ by (8.3). $\square$

## 9. All radius scales; proof of Proposition 5.1

**9.1 The conditions (B2), (B3).** Split the powers of two $L\ge L_0$ into 7 classes according to $\log_2L$ mod 7; two different members of a class have ratio $\ge128$. Let $t<L$ belong to one class. The pair is *near* if $t\ge L^{1-c'}$, and *far* if $t<L^{1-c'}$. For given $L$ let $\mathcal N(L)$ be the union of the $S_t$, $t\ge L_0$ in the class of $L$, $L^{1-c'}\le t<L$, and $\mathcal F(L)$ the union of the $S_{L'}$, $L'$ in the class of $L$, $L'>L^{1/(1-c')}$. The two conditions announced in 8.2 for $j=J$, $\tau\in\Theta_J=\Theta(L)$, $T=T_\tau(P)$, $P\in S_L$, are:

(B2) there are $P_1\in T\cap S_L$ and $Y\in S_t\subset\mathcal N(L)$ with $\mathsf h(P_1,Y)\le t^{\varepsilon_2}$, $|\omega_0(P_1,Y)-\omega_\tau|\le4t^{\varepsilon_2}L^{-1/2}$;

(B3) there are $P_1\in T\cap S_L$ and $Y\in\mathcal F(L)$ with $\mathsf h(P_1,Y)\le L^{\varepsilon_2}$, $|\omega_0(P_1,Y)-\omega_\tau|\le3\delta(L)$.

So for a near pair of scales the planks of the *larger* spheres are deleted, for a far pair those of the *smaller* spheres. In both cases the tolerance is a power of the smaller scale.

**Lemma 9.1 (cost of (B2), (B3)).** For all values of the translations
$$\sum_{L\ge L_0}L^2\delta(L)^2\sum_{P\in S_L}\#\{\tau\in\Theta(L):T_\tau(P)\text{ is bad for $P$ by (B2) or (B3)}\}\le CL_0^{-\varepsilon_2/8}M .$$

*Proof.* Note $L^2\delta(L)^2=L^{1+2\varepsilon_1}$. *(B2).* By Lemma 7.2 (i) $P\sim_\tau Y$ for some $Y\in\mathcal N(L)$ with $|P-Y|\le CL$, in the sense of Lemma 6.1 with $H=L$. For $Q\in\mathcal D_L$ let $A=S_L\cap Q$ and $B=\mathcal N(L)\cap Q^*$, $Q^*$ the concentric cube of side $CL$. By (5.1) for the scale $t$, $\#B\le\sum_tCut(L/t)^3\le CuL^{1+2c'}\le L^{1+\eta}$. So Lemma 6.1 gives at most $L^{1-c}(\#A+\#B)$ pairs $(P,\tau)$ with $P\in A$. Sum over $Q$ (bounded overlap of the $Q^*$):
$$L^{1+2\varepsilon_1}\cdot CL^{1-c}\Bigl(\#S_L+\sum_t\#S_t\Bigr)\le CL^{-c+2\varepsilon_1+2c'}\Bigl(M_L+\sum_{L^{1-c'}\le t<L}M_t\Bigr),$$
because $L^2\le L^{2c'}t^2$. The exponent is $\le-c/2$. Summing over $L\ge L_0$ first, each $M_t$ receives $\sum_{L\ge t}L^{-c/2}\le Ct^{-c/2}$; total $\le CL_0^{-c/2}M$.

*(B3).* By Lemma 7.2 (ii) the pair $(P,Y)$ has $\mathsf h(P,Y)\le L^{2\varepsilon_2}$, $|\omega_0(P,Y)-\omega_\tau|\le4\delta(L)$. For $Q\in\mathcal D_L$ let $A=S_L\cap Q$ and let $\mathcal Y_Q$ be the set of the $Y\in\mathcal F(L)$ with $\mathsf h(P,Y)\le L^{2\varepsilon_2}$ for at least one $P\in A$. By Lemma 7.1 there are at most $L^{1-\varepsilon_2/3}(\#A+\#\mathcal Y_Q)$ pairs $(P,\tau)$ with $P\in A$. If $Y=(y_Y,r_Y)\in\mathcal Y_Q\cap S_{L'}$ and $P=(y,r)\in A$ is as above, then $||y-y_Y|-r_Y|\le r+L^{2\varepsilon_2}\le3L$; hence $Q\subset\{(y',r'):||y'-y_Y|-r_Y|\le5L,\ |r'|\le4L\}$, a set of volume $\le CL'^2L^2$. So $Y$ belongs to at most $C(L'/L)^2$ of the sets $\mathcal Y_Q$, and $\sum_QL^2\#\mathcal Y_Q\le C\sum_{L'}L'^2\#S_{L'}\le CM$. Therefore the contribution of $L$ is at most
$$L^{1+2\varepsilon_1}\cdot L^{1-\varepsilon_2/3}\sum_Q(\#A+\#\mathcal Y_Q)\le CL^{-\varepsilon_2/3+2\varepsilon_1}(M_L+M)\le CL^{-\varepsilon_2/4}M .$$
Sum over the powers of two $L\ge L_0$. $\square$

**Lemma 9.2 (different scales).** Let $t<L$ be in one class, $t\ge L_0$, $P\in S_L$, $Y\in S_t$. For every $N$, $|\langle\Psi_PG_P,\Psi_YG_Y\rangle|\le C_NL^{-1}(t^{\varepsilon_2}+\mathsf h(P,Y))^{-N}$.

*Proof.* Here $|\Delta|\ge|\Delta r|\ge L-2t\ge\frac{63}{64}L$. The packets have orders $C\delta(L)^{-1}$, $C\delta(t)^{-1}$, both $\le C|\Delta|^{1/2}$. If $\mathsf h\ge t^{\varepsilon_2}$, use Lemma 5.2 (i). Let $\mathsf h<t^{\varepsilon_2}=:K'$; then $\Delta y\ne0\neq\Delta r$ and $\omega_0=\omega_0(P,Y)$ is defined. I show that one of $\Psi_P,\Psi_Y$ vanishes for $|\omega-\omega_0|\le K'|\Delta|^{-1/2}$; then Lemma 5.2 (ii) gives the claim.

*Near pair.* Let $|\omega-\omega_0|\le K'|\Delta|^{-1/2}\le1.01K'L^{-1/2}$ and $\chi_\tau(\omega)\ne0$, $\tau\in\Theta(L)$. Then $|\omega_\tau-\omega_0|\le2\delta(L)+1.01K'L^{-1/2}\le4K'L^{-1/2}$, since $\delta(L)=L^{\varepsilon_1}L^{-1/2}$ and $L^{\varepsilon_1}\le L^{(1-c')\varepsilon_2}\le t^{\varepsilon_2}=K'$. So $T_\tau(P)$ is bad by (B2) (with $P_1=P$), and $\tau$ does not occur in $\psi_P^{(J)}$. Hence $\Psi_P(\omega)=0$.

*Far pair.* Now $Y\in S_t$ is the point with the smaller scale and $P\in\mathcal F(t)$. Let $|\omega-\omega_0|\le K'|\Delta|^{-1/2}\le1.01t^{\varepsilon_2}L^{-1/2}$ and $\chi_\tau(\omega)\ne0$, $\tau\in\Theta(t)$. As $L^{-1/2}\le t^{-1/2-c'/2}$ and $c'/2>\varepsilon_2$, we get $|\omega_\tau-\omega_0|\le2\delta(t)+1.01t^{-1/2}\le3\delta(t)$. So $T_\tau(Y)$ is bad for $Y$ by (B3), and $\Psi_Y(\omega)=0$. $\square$

**9.2 Choice of $L_0$ and of the translations.** Let $L_0$ be the least power of two with $L_0\ge X_k^2$, $L_0\ge(C_8Z_k)^{C_3}$, $L_0\ge U^{2\kappa+2}$ ($C_3,C_8$ from A, (8.1); the last two conditions are those of A which are used for $G_0$). As $B$ is absolute, $L_0\le U^{C_9}$, $C_9=C_9(k)$. For fixed $L$, by Lemma 8.1 and (8.3) the expectation of $\sum_{i=1}^k\sum_{j=1}^{J}\mathcal R_j^{(i)}$ is at most $C\sum_i X_i^{-\varepsilon_1}\#S_L$. So for each $L$ there are values of $w$ and of all plank translations for which this sum is $\le C\#S_L$; we fix them. ($w$ is the same for all $i$, so $A_P^{(0)},\dots,A_P^{(k)}$ are fixed.) Iterating Lemma 8.1 from $j=J$ to $j=1$ and using (8.2),

(9.1) $\|\sum_{P\in S_L}\Psi_PG_P^{(i)}\|_2^2\le CU^{3\varepsilon}E\,\#S_L$ for $1\le i\le k$, $L\ge L_0$ ($\Psi_P=\Psi_P^{[i]}$ depends on $i$).

**9.3 End of the proof of Proposition 5.1.** Put $G_i^\flat=\sum_{L\ge L_0}\sum_{P\in S_L}\mathcal V[2L\Psi_PG_P^{(i)}]$, $G_i^{\rm del}=\sum_{L\ge L_0}\sum_{P\in S_L}\mathcal V[2L(1-\Psi_P)G_P^{(i)}]$; the sum is $G_i$.

*$L^2$ bound.* $\mathcal V$ is an isometry. By Cauchy–Schwarz over the 7 classes and (9.1),
$$\|G_i^\flat\|_2^2\le7\Bigl(\sum_{L\ge L_0}4L^2\cdot CU^{3\varepsilon}E\#S_L+2\sum_{t<L}\sum_{P\in S_L}\sum_{Y\in S_t}4Lt\,|\langle\Psi_PG_P,\Psi_YG_Y\rangle|\Bigr),$$
$t<L$ in one class. The first sum is $\le CU^{3\varepsilon}EM$. For the second fix $P\in S_L$ and $t$. If $\mathsf h(P,Y)\le2^mt$, $m\ge0$, then $||y_Y-y_P|-r_P|\le(2^m+2)t$. If $2^mt\le L$ this shell is covered by $C(L/(2^mt))^2$ balls of radius $3\cdot2^mt$, and by (5.1) each of them contains at most $Cut2^{3m}$ of the $y_Y$, $Y\in S_t$ (counted with multiplicity); if $2^mt>L$ one ball of radius $C2^mt$ suffices. So there are at most $CuL^2t^{-1}2^{3m}$ such $Y$. With Lemma 9.2 for $N\ge4/\varepsilon_2+4$,
$$\sum_{Y\in S_t}4Lt|\langle\cdot,\cdot\rangle|\le Ct\Bigl(uL^2t^{-1}t^{-\varepsilon_2N}+\sum_{m\ge1}uL^2t^{-1}2^{3m}(2^{m-1}t)^{-N}\Bigr)\le CuL^2t^{-4}.$$
Sum over $t\ge L_0\ge U\ge u$ and over $P$: the second sum is $\le C\sum_LL^2\#S_L\le CM$.

*$L^1$ bound.* We have $1-\Psi_P=\sum_{j=1}^J\Psi_P^{(j-1)}(1-\psi_P^{(j)})$ and $1-\psi_P^{(j)}=\sum\chi_\tau^2$ over the $\tau\in\Theta_j$ for which $T_\tau(P)$ is bad for $P$. The function $\chi_\tau^2\Psi_P^{(j-1)}G_P$ is a packet at $P$ of order $C\delta_j^{-1}$ supported in $|\omega-\omega_\tau|\le2\delta_j$, and $r_P^{-1/2}\le L^{-1/2}\le\delta_j\le1/100$. By Lemma 5.4 its image under $2L\mathcal V$ has $L^1$ norm $\le CL^2\delta_j^2$. Hence by Lemmas 8.2 and 9.1
$$\|G_i^{\rm del}\|_1\le C\sum_{L\ge L_0}L^2\sum_{P\in S_L}\sum_{j=1}^J\delta_j^2\#\{\tau\in\Theta_j:T_\tau(P)\text{ bad for }P\}\le C\bigl(X_i^{-c/2}+L_0^{-\varepsilon_2/8}\bigr)M .$$
Since $X_i\ge U^B$, $L_0\ge U^{2B}$ and $B\ge10/\varepsilon_1$, this is $\le CU^{-1}M$. $\square$

## 10. The discrete inequality for $1<p<4/3$ and D3(a), (b), (c)

**Theorem 10.1.** Let $1<p<4/3$. There are $\kappa_p>0$ and $C$, depending on $p,\chi$, with the following property. Let $\mathcal P\subset\mathbb R^3\times[1,\infty)$ be finite and 1-separated, $\Gamma:\mathcal P\to(0,\infty)$, $|c_P|\le\Gamma(P)$, $u_0\ge1$, and suppose that every $P\in E^i_L$ lies in a ball $\mathbf B$ of radius $\in[1,L]$ with $\#(\mathbf B\cap\bigcup_{|i'-i|\le3}E_L^{i'})\ge u_0\operatorname{rad}(\mathbf B)$, where $E_L^i=\{P\in\mathcal P:L\le r_P<2L,\ 2^i\le\Gamma(P)<2^{i+1}\}$. Then
$$\Bigl\|\sum_{P\in\mathcal P}c_PF_P\Bigr\|_{L^p(\mathbb R^3)}\le Cu_0^{-\kappa_p}\Bigl(\sum_{P\in\mathcal P}\Gamma(P)^pr_P^2\Bigr)^{1/p}.$$
For $u_0=1$ the condition is void (take $\operatorname{rad}\mathbf B=1$); with $\Gamma=|c|$ on the set where $c_P\neq0$ this is (DI)$_p$ for arbitrary finite 1-separated sets.

*Proof.* I follow A, Section 8, with $d=3$ and arbitrary $\mathcal P$. In A, Proposition 8.3, the estimate (8.2) is proved with (5.3) and Lemma 2.2 of A only; it holds here. For (8.3) let $\lambda\ge\Lambda=(2u)^{1/p_*}$, $U$ the least power of two $\ge\lambda^{p_*}$, $E=\lambda^{2-p_*}$, $\varepsilon$ (a hundredth of the $\delta$ of A, 8.2) and $k$ as there; then $2u\le U$, $1\le E\le U$. Take $B$, $L_0\le U^{C_9}$ and the functions $A_P^{(i)}$ from Proposition 5.1. The part of $G$ with $L<L_0$ is treated as in A (by Lemma 3.3 there, which holds for arbitrary 1-separated sets and $d=3$). Further $\|G_0\|_1\le CU^\varepsilon(m_k+U^{-\kappa})M$ by the proof of A, Lemma 8.2, which uses A, Proposition 4.1 (a), (c) and Lemma 2.4 and is not affected by the translation of the grid. For $1\le i\le k$, by Chebyshev's inequality, Proposition 5.1 and $\lambda^{-2}E=\lambda^{-p_*}$,
$$\Bigl|\Bigl\{|G_i|\ge\frac{\lambda}{k+3}\Bigr\}\Bigr|\le\frac{C\|G_i^{\rm del}\|_1}{\lambda}+\frac{C\|G_i^\flat\|_2^2}{\lambda^2}\le\frac{CM}{\lambda U}+\frac{CU^{3\varepsilon}EM}{\lambda^2}\le CU^{3\varepsilon}\lambda^{-p_*}M,$$
because $U\ge\lambda^{p_*}$ and $\lambda\ge1$. So A, Proposition 8.3 holds for $d=3$ and arbitrary $\mathcal P$. The summation in A, 8.3 uses only this proposition and (5.4) of A. It gives, for each $u$, $\|\sum_j2^jG_{j,u}\|_p\le Cu^{1/p_*-(1-\delta)/p}(\sum\Gamma(P)^pr_P^2)^{1/p}$ with a negative exponent $-\kappa_p$ of $u$. By hypothesis $S_{L,j,u}=\emptyset$ for $2u\le u_0$. Sum over the other $u$. $\square$

**D3(a).** For $p=1$: $\|\psi*\sigma_r\|_1\le Cr^2$. Let $1<p<4/3$. Theorem 10.1 with $u_0=1$ is A, Theorem D for $d=3$ without product structure. In A, Section 9, Theorem D is applied (proof of Lemma 9.1) for fixed $n,w,\tau$ to the 1-separated sets $\{(z+w-n/a_1,n'+\tau)\}$ and to the coefficients $h(z+w,n'+\tau)c^\pm_n(n'+\tau)$; this is the only place where the form of $h$ matters. So Lemma 9.1 and the proof of Theorem S there hold for $d=3$ and arbitrary $h$. (Absolute convergence and general $h$: erratum F2 in A.) $\square$

**D3(b).** Heo–Nazarov–Seeger [HNS2, Corollary 1.3], as quoted in A, 12.2: for $d\ge2$, if Hypothesis Sph($p_1,d$) holds for some $p_1>1$, then for $1<p<p_1$ and $\lambda=d(\frac1p-\frac12)-\frac12$ the multiplier $\rho_\lambda=(1-|\xi|^2/\tau^2)_+^\lambda$ maps $L^p(\mathbb R^{d+1})$ to $L^{p,\infty}(\mathbb R^{d+1})$. Given $p\in(1,4/3)$ take $p_1\in(p,4/3)$ and use (a). (Their $\psi=\psi_\circ*\psi_\circ$ is radial with a zero of high order of $\hat\psi$ at 0, so (a) applies to it.) $\square$

**D3(c).** Let $1<p<4/3$, $q=p'$. The proof of Theorem 5 in `constructor_B.md` (Section 12 there) is valid for $d=3$ as soon as Proposition 9.1 there is known for arbitrary $h$; the latter rests on Corollary 8.3, and this on Theorem 8.2 there. In these three proofs the assumption of product structure for $d=3$ is used only because Theorem 8.2 was available only under it: Corollary 8.3 needs that the set $\{\mathsf b>0\}$ is admissible, Proposition 9.1 that $\mathsf b$ is. So it suffices to have Theorem 8.2 of `constructor_B.md` for $d=3$ and arbitrary $\mathcal P$, $\mathsf b=\Gamma$. This is Theorem 10.1, except that there $F_P$ is replaced by $\check\chi*\sigma_r(\cdot-y)$. By (9.2) of A, for $P=(y,r)$, $r\ge1$,
$$(\check\chi*\sigma_r)(\cdot-y)=\sum_\pm\sum_{n\in\mathbb Z^3}c_n^\pm(r)F^\pm_{(y-n/a_1,r)},\qquad|c_n^\pm(r)|\le C_N(1+|n|)^{-N},$$
where $F^-$ is the function $F$ of A for a cutoff $\tilde\chi\in C_c^\infty((0,\infty))$ with $\tilde\chi(|\cdot|)=1$ on $\operatorname{supp}\chi$, and $F^+$ its complex conjugate. For fixed $n$ the points $(y-n/a_1,r)$ form a translate of $\mathcal P$; the coefficients are at most $C_N(1+|n|)^{-N}\Gamma(P)$; and the density condition is invariant under translations in $y$. So Theorem 10.1 for $F^\pm$ and summation over $n$ give it for $\check\chi*\sigma_r$. Hence Theorem 8.2, Corollary 8.3, Proposition 9.1, Lemma 12.1 and Theorem 5 of `constructor_B.md` hold for $d=3$ without structural assumption, for $p_\sharp=4/3$. Theorem 5 is
$$\Bigl(\int_1^2\|e^{it\sqrt{-\Delta}}f\|_{L^q(\mathbb R^3)}^qdt\Bigr)^{1/q}\le C\|(I-\Delta)^{\alpha/2}f\|_{L^q(\mathbb R^3)},\qquad\alpha=1-\tfrac3q=3\bigl(\tfrac12-\tfrac1q\bigr)-\tfrac12,\quad4<q<\infty.\qquad\square$$
(This replaces the interpolation used in Proposition 2.1 (c).)

## 11. The conditional range $1<p<3/2$: D3(d)

Assume (LS)$_3$ and (RS)$_3$ of `constructor_B.md` (quoted as B). Now $q=3$, $p_*=q'=3/2$, $\kappa=1/(q-2)=1$; again $(2-p_*)\kappa=p_*-1$.

**Theorem 11.1.** Under (LS)$_3$ and (RS)$_3$, Theorem 10.1 holds for $1<p<3/2$.

*Proof.* The changes are the following.

(1) *One range of radii.* For finite 1-separated $\mathcal Q\subset\mathbb R^3\times[L,2L)$: $\|\sum_{P\in\mathcal Q}a_PF_P\|_{3/2}\le C_\varepsilon L^\varepsilon(L^2\sum|a_P|^{3/2})^{2/3}$. This is B, Proposition 4.2, (S$_{q_c}$), for the smoothing $\check\chi*\sigma_r$. For $F_P$ it is the same proof (Step 6 in B, Section 4): the adjoint of $(a_P)\mapsto\sum a_PF_P$ is $g\mapsto r\,e^{\pm2\pi ir|D|}m(D)g(y)$ with $m(\xi)=|\xi|^{-1}\chi(|\xi|)$, up to conjugations; this is one of the terms treated there.

(2) *The local decomposition.* For each $L\ge L_0$ apply B, Proposition 5.1 with $q=3$ (allowed by B, Proposition 4.2), $\varsigma=\kappa=1$, the profile $\varphi$ ($\hat\varphi=\chi\in C_c^\infty((c_0,C_0))$), a parameter $\varepsilon$ in place of $\delta$, and the integer $B$ of 5.2, to the set $S_L-w$ and the coefficients $a_Pr_P/(2L)$. It gives amplitudes $\mathbf b_i(P,\omega)\in[0,1]$ with $\mathbf b_0=1$, $|\partial_\omega^\alpha\mathbf b_i|\le CD_i^{|\alpha|}$, and numbers $D_i=(UZ_{i-1})^{M}$, $X_i=K_d(UD_i)^B$, $Z_i=K_dD_i^2K_dX_i$. Put
$$G_P^{(i)}=\frac{a_Pr_P}{2L}\bigl(\mathbf b_{i-1}-\mathbf b_i\bigr)(P,\omega)\varphi(t-\pi_\omega(P))\quad(1\le i\le k),\qquad G_P^{(0)}=\frac{a_Pr_P}{2L}\mathbf b_k(P,\omega)\varphi(t-\pi_\omega(P)).$$
As in 8.1 a translation in $t$ by $\pi_\omega(w)$ shows that (5.1), (5.2) of B hold with the grids $\mathcal D^w$: with $\mu_k=E^{-\kappa(1-(2/3)^k)}$,
$$\sum_{Q\in\mathcal D^w_{Z_k}}\Bigl\|\sum_{P\in S_L\cap Q}G_P^{(0)}\Bigr\|_{L^1(S\times\mathbb R)}\le CU^\varepsilon\mu_k\#S_L,\qquad\sum_{Q\in\mathcal D^w_{X_i}}\Bigl\|\sum_{P\in S_L\cap Q}G_P^{(i)}\Bigr\|_{L^2(S\times\mathbb R)}^2\le CU^\varepsilon E\#S_L .$$
The second inequality is (8.2). The $G^{(i)}_P$, $i\ge1$, are packets at $P$ of order $D_i$ with fixed constants.

(3) *Sections 5–9 apply without change.* They use only: the $G_P^{(i)}$ are packets of order $D_i$; (8.2); (5.1); and (5.2), i.e. $X_i\ge(UD_i)^B$, $2u\le U$. None of the statements there involves $q$. So Proposition 5.1 holds for $G_i=\sum_{L\ge L_0}\sum_{P\in S_L}\mathcal V[2LG_P^{(i)}]$, $1\le i\le k$, with $L_0\le U^{C_9}$, $C_9=C_9(k)$.

(4) *The part $G_0$.* A, Lemma 2.4 applies to $\sum_{P\in S_L\cap Q}G_P^{(0)}$, $Q\in\mathcal D^w_{Z_k}$, because $|\partial_\omega^\alpha\mathbf b_k|\le CD_k^{|\alpha|}$ and $D_k\le Z_k$. As in A, Lemma 8.2, $\|G_0\|_1\le C(U^\varepsilon\mu_k+L_0^{-1/2})M\le CU^{\varepsilon}(\mu_k+U^{-\kappa})M$.

(5) *Conclusion.* The proof of Theorem 10.1 now works word for word with $p_*=3/2$, $E=\lambda^{1/2}$, $\lambda^{-1}E^{-1}=\lambda^{-3/2}=\lambda^{-2}E$; the small radii $L<L_0$ are treated with (1). $\square$

**D3(d).** With Theorem 11.1 in place of Theorem 10.1 the deductions of (a), (b), (c) in Section 10 give: Sph($p$,3) for $1\le p<3/2$; the weak type bound for $1<p<3/2$ ([HNS2, Corollary 1.3] with $p_1\in(p,3/2)$); and local smoothing with $\sigma=1-3/q$ for $q=p'$, $3<q<\infty$ (`constructor_B.md`, Section 12, with $p_\sharp=3/2$; $\alpha=1-3/q>0$). $\square$

## 12. Attempts to refute; what the deletion does in the critical examples

**12.1 Light rays.** $P_n=(ns\theta,L+ns)$, $1\le n\le N$, $Ns\le L$, $c_P=1$. All tangencies are at the one direction $-\theta$. At angle $\alpha$ from it about $\min(N,1+(\alpha^2s)^{-1})$ of the spheres overlap, so
$$\Bigl\|\sum_nF_{P_n}\Bigr\|_p^p\le CNL^2\int_0^{\pi}\bigl(1+(\alpha^2s)^{-1}\bigr)^{p-1}\alpha\,d\alpha ,$$
and the integral is finite for $p<2$. So a light ray is no obstruction for $p<3/2$. In Section 8 each of these spheres loses at the level $j$ only $O(K_j^{C})$ caps near $-\theta$, the proportion $H_j^{-1+C\varepsilon_1}$ of its area.

**12.2 Random walks along a light ray** (Section 4). They destroy the $L^2$ bound, by a logarithm of the length. The tangencies are again near one direction, and the same $O(K_j^C)$ caps are deleted at each level. After the deletion the logarithm disappears: two points at a distance in $[H_j^{1-4\gamma},H_j]$ which interact at a cap $\tau$ lie in one $\tau$-plank of the level $j$ (up to the rare cut pairs), and such planks are deleted.

**12.3 Complete bipartite tangencies: circle and hyperbola.** Let $\mathbb R^4=\Pi_1\oplus\Pi_2$ be orthogonal for $Q_L$, $\Pi_1$ spacelike, $\Pi_2$ of signature $(1,1)$; $A\subset\{x\in\Pi_1:Q_L(x)=\varrho^2\}$, $B\subset\{x\in\Pi_2:Q_L(x)=-\varrho^2\}$. Then $Q_L(x-x')=0$ for all $x\in A$, $x'\in B$: every sphere of $A$ is tangent to every sphere of $B$. With $\varrho\approx H$ both sets may have $\approx H$ points at distances $\ge1$. But for $P\in A$ the directions of tangency with $B$ lie on a curve in $S^2$, so they meet at most $CH^{1/2}$ of the $\approx H$ caps: the proportion is $H^{-1/2}$, and the $L^1$ cost of the deletion is small. (In the proof of Lemma 6.1 the quadruples of directions are then coplanar, i.e. the determinants vanish; the lemma uses that $\ge H^{1-c}$ caps cannot be covered by a neighbourhood of a plane section.) That a point $P$ with contacts in *most* directions is possible is shown by $B$ = $H$ points on the light cone of $P$; Lemma 6.1 says that only $H^{51c}$ points $P$ can have this property for a set $B$ of $H^{1+\eta}$ points.

**12.4 Products and sets with structure at many scales.** For $\mathcal P=Y\times\mathcal R$ (Cantor-type sets with density $u\approx1$ at all scales, lattices of null vectors) no special argument is needed; Lemma 6.1 holds for all sets.

**12.5 The end of the range.** Sph($p,d$) implies $\|\hat K\|_\infty\le C\|K\|_p$ for radial $K$ with $\hat K$ supported in a fixed annulus, and this is false for $p\ge\frac{2d}{d+1}$ (take $K(x)=|x|^{-(d-1)/2}\cos(2\pi|x|)a(|x|)$ with slowly varying $a$, smoothly cut off in frequency; the condition is $d/p>(d+1)/2$). For $d=3$ this is $p<3/2$, so the conditional range in D3(d) is the largest possible one, and the statements are consistent with the known necessary condition.

**12.6 Numerical tests** (folder `code_blind_d3_C/`).
* `refute_mc.py`, `refute_mc_output.txt`: Monte Carlo values of $\|\sum c_PF_P\|_p^p/\sum\|c_PF_P\|_p^p$ for $p=1.2,\,1.3,\,1.45$, $c_P=1$ and random signs, $N=8,32,128,512$ steps (up to 12800 spheres), for: light rays (steps 1 and 4), random walks along a ray (transverse step 0.7 and 1.4), null walks (random null directions), bundles of parallel rays, circle and hyperbola, Cantor products on one and on three axes, planar null lattices. All ratios lie between 0.11 and 0.95. The maximum over the families decreases slowly with $N$ (for $p=1.45$: 0.950, 0.941, 0.939, 0.940). For single families the ratio decreases or is constant, with one exception: circle and hyperbola with parameter 10, where it first increases and then levels off (for $p=1.45$, $c_P=1$: 0.637, 0.630, 0.717, 0.692).
* `refute_power.py`, `refute_power_output.txt`: maximization over the coefficients $c_P$ (nonlinear power method on random sample points) for the same families, $N=16,64,256$, $p=1.3,1.45$. On the sample used for the optimization the ratios are at most 1.03, 1.10, 1.50 for $N=16,64,256$; the same coefficients on fresh samples give 0.97–1.02, 0.98–1.07, 0.90–1.20. So most of the growth is overfitting to the sample; a slow growth cannot be excluded by such a test.
* `check_obstruction.py`: the mean of $J(\mathsf h)$ in Section 4 is constant (0.024 for $\sigma=0.3$, 0.039 for $\sigma=0.5$) for lags from 16 to $2^{20}$, and the $L^2$ ratio of the random walk is 1.084, 1.116, 1.133 for $N=100,1000,4000$, against 1.000 for the exact ray.
* `check_lemmas.py`, `check_lemmas_output.txt`: (1) Lemma 5.4: $\|\mathcal VG\|_1/(r\delta^2)=7.65,\,6.52,\,6.29,\,6.25$ for $\delta\sqrt r=1,2,4,8$, the same for $r=10^3,10^4,10^5$. (2) Lemma 5.2 (ii): for $|\Delta y|=V+h$, $V=10^3$, $h=0$, and an amplitude vanishing for $|\omega-\omega_0|\le K'V^{-1/2}$, $V|\langle G,G'\rangle|=0.09,\ 6\cdot10^{-4},\ 5\cdot10^{-6},\ 5\cdot10^{-8}$ for $K'=1,2,3,4$, against $0.51$ without the cut. (A first version of this test used an amplitude which vanishes only at the point $\omega_0$; then the decay is only $K'^{-2}$. So the hypothesis of vanishing on the whole cap is really needed.)

* `check_exponents.py`, `check_exponents_output.txt`: exact verification (rational arithmetic) of all inequalities between the exponents of 5.2 which are used in Sections 5–9.

The tests of the inequality itself are only consistency checks; the range of $N$ is too small to see effects of the size $\log N$ in $L^p$.

## 13. Imported facts, literature, disclosures

**13.1 From `constructor_A.md`:** Lemma 2.2 and (2.3), (2.4) (packets, isometry), Lemma 2.4 ($L^1$ on $S\times\mathbb R$), Lemmas 3.2, 3.3 (local estimates, from Bourgain–Demeter, Ann. of Math. 182 (2015), Theorem 1.2), Proposition 4.1 (local decomposition, arbitrary integer $B\ge10$, arbitrary finite 1-separated sets in $\mathbb R^{d+1}$), 5.1 with (5.1)–(5.4), Lemma 8.2, Proposition 8.3 except Lemma 8.1, the summation 8.3, Section 9 (Lemma 9.1, Theorem S), the quotation in 12.2. **Not used:** Proposition 5.1, Lemma 8.1, Sections 6, 7.
**From `constructor_B.md`:** (LS)$_3$, (RS)$_3$ as hypotheses; Propositions 4.2, 5.1 (Section 11); Corollary 8.3, Proposition 9.1, Lemma 12.1 and the proof of Theorem 5 (for (c)). **Not used:** Propositions 7.1, 7.2, Lemma M.
**From the literature:** [HNS2, Corollary 1.3] (Y. Heo, F. Nazarov, A. Seeger, *On radial and conical Fourier multipliers*, arXiv:1001.2789v1). I compared the quotation with the source at 04:14 PT: Corollary 1.3 there reads as quoted, for $d\ge2$; Hypothesis Sph($p,d$) is the inequality with $\int_1^\infty dr$ for $\psi=\psi_\circ*\psi_\circ$, $\psi_\circ$ radial, smooth, supported in a small ball, $\hat\psi_\circ$ vanishing of high order ($100d$) at 0.

**13.2 Where the ideas come from.** The three sentences of `blind_hints_d3.md` (see Section 1) were known to me from 03:01 PT on. Everything before (Sections 2–4) was found without them. Before the proofs were written down (04:06 PT) I knew the literature only through the two constructor files. At 04:18 PT I made a short search of titles and abstracts on arXiv (radial Fourier multipliers, endpoint local smoothing, cone multipliers). The closest earlier result for $d=3$ is L. Cladek, *Radial Fourier multipliers in $\mathbb R^3$ and $\mathbb R^4$*, arXiv:1610.03201 (abstract read only): restricted strong type for compactly supported radial multipliers of $\mathbb R^3$, $1<p<13/12$, with bounds for multiple intersections of annuli that control numbers of tangencies. I found no paper with D3(a)–(d). No text of the public copy of this repository was seen.

## 14. What to check first

1. Lemma 6.1, Step 3: the point $x$ is determined up to $O(H^{34c})$ by four partners in general position (this uses $Q_L(x)=\mathsf q$ a second time), and Step 1 (a common partner set of size $\ge H^{1-3c}$ for many $X$ and *one* $P$).
2. Lemma 8.1: the constant in front of the main term is 1 at each of the $J\approx\log\log L$ levels. This is due to $\sum\chi_\tau^2=1$ and to the use of $\chi_\tau^2$ in $\psi_P^{(j)}$. The errors are bounded by numbers which do not depend on the random translations; so the expectation may be taken although $A_P^{(i)}$ and the cutoffs of the lower levels depend on $w$.
3. The order of the deletions: the cutoffs of the lower levels are smooth at the coarser scales $\delta_l>\delta_j$, $l<j$; therefore they do not disturb the estimates at the level $j$.
4. Section 9: for a far pair of scales the tolerance must be a power of the smaller scale $t$, because the error is summed over all $L>t^{1/(1-c')}$; the sum over $Y\in S_t$ for fixed $P\in S_L$ gives $CuL^2t^{-\varepsilon_2N}$, which is charged to $M_L$. All larger scales $L'$ are treated together in Lemma 7.1; otherwise the $L^1$ cost would be multiplied by the number of scales $L'$, which is not bounded by a power of $t$.
5. Constants: exponents (5.2) $\to$ $H_0$ (absolute) $\to$ $B$ (absolute) $\to$ $k,\varepsilon$ $\to$ $L_0\le U^{C_9}$ and $C$. No condition of the form "$H$ large" involves $\chi,k,\varepsilon$.
