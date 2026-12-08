# Blind reconstruction B (level 1) — target semi-one-sided, claims S1–S5

Role: blind reconstructor B, **level 1** (statements only). Read: `targets/ROLES.md`, `blind_statements_B.md`, `NOTE.md` §§1–5,
`paper/semi-one-sided/main.tex` (cited as [P]). Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6,
any audit file, `AUDIT.md`, `blind_reconstruction.md`. No git write command was run. Code: `code_blindB/` (single-threaded, small).

**STATUS (2026-12-08, v2 final, 10:55 UTC): COMPLETE. S1 VALID, S2 VALID, S3 VALID, S4 VALID, S5 VALID (elementary). All proofs
below are independent and complete; they give much stronger constants than claimed. S3 for q = 1 and S4 also follow from a classical
route (Paley–Wiener + two-constants theorem + averaging over a circle), with every C > 22.27 (numerically evaluated constant), and every
C > 512/π² ≈ 51.9 without numerics.**

## Verdict table

| Claim | Verdict | Key idea of this reconstruction |
|---|---|---|
| S1 (combs) | **VALID** | Residue classes mod $M$ map the comb onto a half circle (Lemma 2). The arc lemma then gives $\lvert B(0)\rvert\le\sqrt2\,(2e)^n\rho^{1/4}$, stronger than $\sqrt2\cdot51200^n\rho^{1/32}$; independent of $M$ and of the head pattern. |
| S2 (arcs) | **VALID** | Arc lemma (Theorem 1): average $h$ over $\le2^n$ small rotations with an explicit measure $\mu$ whose multiplier vanishes at the $n$ head positions; cost $1/\lvert\hat\mu(N)\rvert\le(e/\ell)^n$; Jensen on the shrunken arc. $\lvert B(0)\rvert\le\sqrt2\,(e/\ell)^n\rho^{\ell/2}$, stronger than the claim. |
| S3 (Q5, $q$ intervals) | **VALID** | [P, Lemma 2.6] and the proof of [P, Prop. 8.1(c)] use (L\*) only for $F\supset\mathbb T\setminus\pi(\omega E)$; for $E$ a union of $\le q$ intervals this $F$ contains an arc of length $\ge1/(2q)$. Every $C>128\,q\log(2eq)$ works ($q=1$: $C>216.7$; about 50 after optimizing parameters). |
| S4 (radial majorant) | **VALID** | $E=[x_0-\frac a2,x_0+\frac a2]$ gives $\alpha^{(1)}_f(a)\le2\int_{a/2}^\infty\Phi^2$, so S4 is a case of S3 with $q=1$. Also classical (§6). |
| S5 (weight method) | **VALID (elementary)** | Test functions $z^Nk_w$ with $\lvert k_w\rvert^2$ = Poisson kernel, concentrated at points of the dense open set $\operatorname{int}(\mathbb T\setminus F)$; continuity of $\Phi$ and the mean value property. It concerns continuous weights only and says nothing about (L\*) for nowhere dense $F$. |

**Answers to the specific questions.**
- *Constants.* S1: $\sqrt2(2e)^n\rho^{1/4}$. S2: $\sqrt2(e/\ell)^n\rho^{\ell/2}$, more generally $\sqrt2(e\pi/\Delta)^n\rho^{\ell-\Delta/2\pi}$ for $0<\Delta\le\pi$, $\Delta<2\pi\ell$. S3: $C>128q\log(2eq)$. S4 and S3 with $q=1$: $C>22.27$ (classical route). All thresholds claimed in S1–S4 are implied.
- *Weights.* The primal proof needs no weight (subharmonicity on the shrunken arc). Its dual form is an explicit holomorphic weight $g=\hat\mu(N)^{-1}\sum_sc_se^{iN\varphi_s}g_0(e^{-i\varphi_s}\zeta)$, a combination of $\le2^n$ rotated outer functions, with $\lvert g\rvert\le\lvert\hat\mu(N)\rvert^{-1}\rho^{\nu}$ off the arc, $\lvert g\rvert\le\lvert\hat\mu(N)\rvert^{-1}\rho^{-(1-\nu)}$ on it ($\nu=\ell/2$), $g(0)=1$, $\hat g(N-k_j)=0$. For the comb the weight is $g(z^M)$ (§2.1). These weights are discontinuous on $\mathbb T$, so S5 does not apply to them.
- *Head removal without a logarithm.* The operator $T_\mu h(z)=\sum_sc_sh(e^{i\varphi_s}z)$ multiplies $\hat h(k)$ by $\hat\mu(k)$; $\hat\mu(k_j)=0$, $\lVert\mu\rVert\le1$, and smallness on an arc survives small rotations *exactly*, so the only cost is $1/\lvert\hat\mu(N)\rvert\le(e/\ell)^n$, with no dependence on $\rho$.
- *Reduction to Q5.* Only the sets $F\supset\mathbb T\setminus\pi(\omega E)$ occur ($\pi:\mathbb R\to\mathbb T$, $\omega\in[\frac1{4a},\frac1{2a}]$, $E$ the concentration set of $f$; modulation by $\lambda$ does not change $E$), and (L\*) is monotone in $F$.
- *Classical route.* Yes for S3 with $q=1$ and for S4: $\hat f_E$ has exponential type $\pi a$ when $E$ is one interval, and the two-constants theorem in the two half-planes, averaged over a circle of radius $\kappa b$, controls an exceptional set $\Sigma$ of measure $b$ *at any position* (Proposition 7). This does not extend to general $E$ (type $\pi\operatorname{diam}E$) nor, as far as I can see, to $q\ge2$.

---

## 0. Notation and the classical tools used (exact statements)

$H^2=H^2(\mathbb D)$; $\mathbb T=\mathbb R/\mathbb Z\cong$ unit circle via $s\mapsto e^{2\pi is}$; $m$ = normalized Lebesgue measure; the length of an arc is
its $m$-measure. Standing hypotheses (from the task): $n\ge1$, $0\le k_1<\dots<k_n<N$,
$$h=\sum_{j=1}^na_jz^{k_j}+z^NB,\qquad B\in H^2,\qquad\lVert h\rVert_2\le1,\qquad\int_F\lvert h\rvert^2\,dm\le\rho^2\le1,$$
and the quantity to bound is $c_N(h)=B(0)=\hat h(N)$. Put $m_j:=N-k_j$ (distinct positive integers).

**(T1) Subharmonicity / Jensen.** If $0\not\equiv u\in H^2$, then $\log\lvert u\rvert\in L^1(\mathbb T)$ and $\log\lvert u(0)\rvert\le\int_{\mathbb T}\log\lvert u\rvert\,dm=:\log G(u)$
(Garnett, *Bounded Analytic Functions*, Ch. II). Jensen's inequality for the concave $\log$: $\int\log v\,d\nu\le\log\int v\,d\nu$ for a
probability measure $\nu$ and $v\ge0$.

**(T2) Lemma J.** If $u\in L^2(\mathbb T)$, $\lVert u\rVert_2\le1$, $S\subset\mathbb T$ measurable with $\lvert S\rvert=\nu\in(0,1)$ and $\int_S\lvert u\rvert^2\le\rho^2$, then
$G(u)\le\rho^\nu e^{H(\nu)/2}\le\sqrt2\,\rho^\nu$, $H(\nu)=-\nu\log\nu-(1-\nu)\log(1-\nu)\le\log2$.
*Proof.* Jensen on $S$ and on $\mathbb T\setminus S$ with the normalized measures: $\int\log\lvert u\rvert^2\le\nu\log\frac{\rho^2}\nu+(1-\nu)\log\frac1{1-\nu}=2\nu\log\rho+H(\nu)$. ∎
(For $\nu=\frac12$ this is [P, Lemma 2.4].)

**(T3) Rotation operators.** For a finite atomic complex measure $\mu=\sum_sc_s\delta_{\varphi_s}$ on $\mathbb R$ put $(T_\mu h)(z)=\sum_sc_sh(e^{i\varphi_s}z)$ and
$\hat\mu(k)=\sum_sc_se^{ik\varphi_s}$. Then $\widehat{T_\mu h}(k)=\hat\mu(k)\hat h(k)$ for all $k\ge0$; $\lvert\hat\mu(k)\rvert\le\lVert\mu\rVert:=\sum_s\lvert c_s\rvert$, so
$\lVert T_\mu h\rVert_2\le\lVert\mu\rVert\,\lVert h\rVert_2$; for measurable $S\subset\mathbb T$, by Minkowski, $\lVert T_\mu h\rVert_{L^2(S)}\le\sum_s\lvert c_s\rvert\,\lVert h\rVert_{L^2(e^{i\varphi_s}S)}$;
$T_{\mu*\nu}=T_\mu T_\nu$ and $\widehat{\mu*\nu}=\hat\mu\hat\nu$.

**(T4) Residue classes.** For $M\ge1$ and $h\in H^2$: $h(z)=\sum_{r=0}^{M-1}z^rh_r(z^M)$ with $h_r(w)=\sum_{k\ge0}\hat h(r+kM)w^k$,
$\lVert h\rVert_2^2=\sum_r\lVert h_r\rVert_2^2$, and $z^rh_r(z^M)=M^{-1}\sum_{\zeta^M=1}\zeta^{-r}h(\zeta z)$. The map $z\mapsto z^M$ pushes $m$ forward to $m$.

**(T5) Paley–Wiener and the half-plane two-constants bound.** If $\psi\in L^2(\mathbb R)$ vanishes outside $[-\frac a2,\frac a2]$ and
$\varphi(\xi)=\int\psi(x)e^{-2\pi i\xi x}dx$, then $\varphi$ is entire, $\psi_\pm(\xi):=e^{\pm\pi ia\xi}\varphi(\xi)\in H^2(\mathbb C_\pm)$, $\lvert\psi_\pm\rvert=\lvert\varphi\rvert$ on $\mathbb R$, and
$\lvert\varphi(\xi)\rvert=e^{\pi a\lvert\operatorname{Im}\xi\rvert}\lvert\psi_\pm(\xi)\rvert$ on $\mathbb C_\pm$. For $0\not\equiv u\in H^2(\mathbb C_\pm)$ and $\xi\in\mathbb C_\pm$:
$\log\lvert u(\xi)\rvert\le\int_{\mathbb R}P_\xi(s)\log\lvert u(s)\rvert\,ds$, $P_\xi(s)=\lvert\operatorname{Im}\xi\rvert/(\pi\lvert s-\xi\rvert^2)$ (canonical factorization, Garnett Ch. II).
$\log\lvert\varphi\rvert$ is subharmonic on $\mathbb C$.

**(T6) The reduction of [P].** [P, Lemma 2.6] (`lem:reduction`, Nazarov's random periodization with constants), [P, Lemma 2.3]
(`lem:conclude`) and the proof of [P, Prop. 8.1(c)]. I re-derived them; see §3.

## 1. The annihilating measure

**Lemma 1.** Let $m_1,\dots,m_n$ be distinct positive integers, $k_j=N-m_j$, $0<\Delta\le\pi$. Put $\varepsilon_j=\min(\pi/m_j,\Delta/n)$,
$\mu_j=\frac12(\delta_0-e^{-ik_j\varepsilon_j}\delta_{\varepsilon_j})$, $\mu=\mu_1*\dots*\mu_n$. Then $\mu$ has at most $2^n$ atoms, all in $[0,\Delta]$;
$\lVert\mu\rVert\le1$; $\hat\mu(k_j)=0$ for every $j$; $\lvert\hat\mu(k)\rvert\le1$ for every $k$; and
$$\frac1{\lvert\hat\mu(N)\rvert}\le\prod_{j:\,m_j<\pi n/\Delta}\frac{\pi n}{\Delta m_j}\le\Bigl(\frac{e\pi}\Delta\Bigr)^n .$$

*Proof.* $\hat\mu_j(k)=\frac12(1-e^{i(k-k_j)\varepsilon_j})$ vanishes at $k=k_j$, and $\lvert\hat\mu_j(N)\rvert=\lvert\sin(m_j\varepsilon_j/2)\rvert$. The atoms of $\mu$ are the sums
$\sum_{j\in S}\varepsilon_j\in[0,\sum_j\varepsilon_j]\subset[0,\Delta]$, and $\lVert\mu\rVert\le\prod_j\lVert\mu_j\rVert=1$. If $\pi/m_j\le\Delta/n$, then $\varepsilon_j=\pi/m_j$ and
$\lvert\hat\mu_j(N)\rvert=1$. Otherwise $m_j<X:=\pi n/\Delta$, $\varepsilon_j=\Delta/n$, $0<m_j\varepsilon_j/2<\pi/2$, and $\sin x\ge2x/\pi$ gives $\lvert\hat\mu_j(N)\rvert\ge m_j/X$.
The $m_j<X$ are $s\le n$ distinct positive integers, so $\prod X/m_j\le X^s/s!\le X^n/n!$ (each extra factor $X/i\ge1$ because
$i\le n\le X$, as $\Delta\le\pi$), and $X^n/n!\le(eX/n)^n=(e\pi/\Delta)^n$ since $n!\ge(n/e)^n$. ∎

*Remarks.* (i) Head terms at distance $m_j\ge\pi n/\Delta$ from the target cost exactly $1$. For the lacunary head $m_j=2^j$ at most $\log_2X$ terms
have $m_j<X:=\pi n/\Delta$, so the cost is at most $X^{\log_2X}$. (ii) Lemma 1 is an explicit form of the dual of Turán's lemma for exponential sums with integer
frequencies on an arc; no Turán lemma (and no Hahn–Banach) is needed.

## 2. The arc lemma (S2) and the comb (S1)

**Theorem 1 (arc lemma).** Let $\lvert I\setminus F\rvert=0$ for an open arc $I$ of length $\ell\in(0,1]$. Under the standing hypotheses
$$\lvert B(0)\rvert\le\sqrt2\,(e/\ell)^n\rho^{\ell/2},$$
and more generally $\lvert B(0)\rvert\le\sqrt2\,(e\pi/\Delta)^n\rho^{\ell-\Delta/(2\pi)}$ for every $0<\Delta\le\pi$ with $\Delta<2\pi\ell$.

*Proof.* Write $I=\{e^{it}:t_0<t<t_0+2\pi\ell\}$ and $I'=\{e^{it}:t_0<t<t_0+2\pi\ell-\Delta\}$, an arc of length $\nu=\ell-\Delta/(2\pi)$; then
$e^{i\varphi}I'\subset I$ for $\varphi\in[0,\Delta]$. Take $\mu$ from Lemma 1 ($\mu=\delta_0$ if $n=0$) and $\tilde h=T_\mu h$. By (T3) and Lemma 1, $\hat{\tilde h}(k_j)=\hat\mu(k_j)a_j=0$ and
$\hat{\tilde h}(k)=0$ for the other $k<N$; so $\tilde h=z^N\tilde B$ with $\tilde B\in H^2$, $\tilde B(0)=\hat\mu(N)B(0)$, $\lVert\tilde B\rVert_2=\lVert\tilde h\rVert_2\le\lVert h\rVert_2\le1$ and
$\lvert\tilde B\rvert=\lvert\tilde h\rvert$ on $\mathbb T$. By (T3), $\lVert\tilde B\rVert_{L^2(I')}\le\sum_s\lvert c_s\rvert\,\lVert h\rVert_{L^2(e^{i\varphi_s}I')}\le\lVert\mu\rVert\,\lVert h\rVert_{L^2(I)}\le\rho$. By (T1) and Lemma J with $S=I'$,
$\lvert\tilde B(0)\rvert\le G(\tilde B)\le\sqrt2\rho^\nu$ (if $\tilde B\equiv0$, then $B(0)=0$). Divide by $\lvert\hat\mu(N)\rvert\ge(\Delta/(e\pi))^n$. For $\Delta=\pi\ell\le\pi$: $\nu=\ell/2$,
$e\pi/\Delta=e/\ell$. ∎

**Lemma 2 (comb → half circle).** Let $\lvert A_{M,\alpha}\setminus F\rvert=0$, $r_0\equiv N\pmod M$ with $0\le r_0<M$, and $N'=(N-r_0)/M$. Then $h_{r_0}$ from
(T4) satisfies $\lVert h_{r_0}\rVert_2\le1$, $\int_{A_{1,\alpha}}\lvert h_{r_0}\rvert^2\le\rho^2$, $\hat h_{r_0}(N')=B(0)$, and its nonzero coefficients below $N'$ sit at the positions
$(k_j-r_0)/M$ with $k_j\equiv r_0\pmod M$ (at most $n$ of them).

*Proof.* $A:=A_{M,\alpha}=\{z:z^M\in A_{1,\alpha}\}$, because $\cos2\pi(Ms-\alpha)=\operatorname{Re}(e^{-2\pi i\alpha}e^{2\pi iMs})$; and $\zeta A=A$ for $\zeta^M=1$. By (T4) and
Cauchy–Schwarz, $\lvert h_{r_0}(z^M)\rvert^2=\lvert M^{-1}\sum_\zeta\zeta^{-r_0}h(\zeta z)\rvert^2\le M^{-1}\sum_\zeta\lvert h(\zeta z)\rvert^2$; integrating over $A$ and using $\zeta A=A$,
$\int_A\lvert h_{r_0}(z^M)\rvert^2dm\le\int_A\lvert h\rvert^2\le\int_F\lvert h\rvert^2\le\rho^2$, and the left side equals $\int_{A_{1,\alpha}}\lvert h_{r_0}\rvert^2dm$. Position $k=r_0+k'M$ of $h$ is
position $k'$ of $h_{r_0}$, and $k'<N'$ iff $k<N$. ∎

**Corollary 3 (S1, stronger form).** Under the hypotheses of S1, for every $M\ge1$, $\alpha\in\mathbb R$ and every head pattern,
$$\lvert B(0)\rvert\le\sqrt2\,(2e)^n\rho^{1/4}\le\sqrt2\cdot51200^n\rho^{1/32}.$$
*Proof.* Theorem 1 with $\ell=\frac12$ applied to $h_{r_0}$, $F'=A_{1,\alpha}$ (an open arc of length $\frac12$) and its $n'\le n$ head terms (for $n'=0$, Lemma J
with $\nu=\frac12$ gives $\sqrt2\rho^{1/2}$). Then $(2e)^{n'}\le(2e)^n$, $2e<51200$, and $\rho^{1/4}\le\rho^{1/32}$ since $\rho\le1$. ∎

**Corollary 4 (S2).** If $F$ contains an arc of length $\ell\in(0,1]$ and $m=\lceil6/\ell^2\rceil$, then
$\lvert B(0)\rvert\le\sqrt2(e/\ell)^n\rho^{\ell/2}\le\sqrt2(100\cdot8^{m^2})^n\rho^{1/(8m)}$.
*Proof.* Theorem 1; $m\ge6/\ell^2\ge6/\ell$ gives $e/\ell\le em/6<100\cdot8^{m^2}$ and $\frac1{8m}\le\frac{\ell^2}{48}<\frac\ell2$, so $\rho^{\ell/2}\le\rho^{1/(8m)}$. ∎

### 2.1 How the head is removed, and the holomorphic weight behind the proof

*No logarithm per term.* The head is annihilated by the multiplier $\hat\mu$, which vanishes at $k_1,\dots,k_n$; the price $1/\lvert\hat\mu(N)\rvert\le(e/\ell)^n$
does not depend on $\rho$. The mechanism is that smallness on an arc survives small rotations exactly ($e^{i\varphi}I'\subset I$ for
$\varphi\in[0,\Delta]$), so the annihilating operator never interacts with the smallness information. In Nazarov's step [P, Lemma 5.1] the
annihilator is a derivative, it hits the outer factor $e^{\mathcal H[\log\max(\lvert h\rvert,\beta)]}$, and $\lVert\Phi_r\varphi\rVert_{L^1}\asymp\log(1/G)$ appears once per term.

*Dual (weight) form, arc.* Let $g_0$ be the outer function with $\lvert g_0\rvert=\rho^{-(1-\nu)}$ on $I'$ and $\lvert g_0\rvert=\rho^\nu$ on
$\mathbb T\setminus I'$, normalized by $g_0(0)=1$ (the mean of $\log\lvert g_0\rvert$ is $0$). Put
$$g(\zeta)=\hat\mu(N)^{-1}\sum_sc_se^{iN\varphi_s}g_0(e^{-i\varphi_s}\zeta).$$
Then $g\in H^\infty$ and $\hat g(k)=\hat g_0(k)\hat\mu(N-k)/\hat\mu(N)$, so $g(0)=1$ and $\hat g(m_j)=\hat g_0(m_j)\hat\mu(k_j)/\hat\mu(N)=0$. Hence
$B(0)=\int_{\mathbb T}\bar\zeta^Nh(\zeta)g(\zeta)\,dm(\zeta)$ for every admissible $h$ (the head pairs with $\hat g(m_j)=0$, the block with $g(0)=1$). Boundary values:
$\lvert g\rvert\le\lvert\hat\mu(N)\rvert^{-1}\rho^\nu$ on $\mathbb T\setminus I$ (there every rotated copy is small, since $e^{-i\varphi_s}\zeta\in I'$ forces $\zeta\in I$), and
$\lvert g\rvert\le\lvert\hat\mu(N)\rvert^{-1}\rho^{-(1-\nu)}$ on $I$. With Cauchy–Schwarz this gives $\lvert B(0)\rvert\le\lvert\hat\mu(N)\rvert^{-1}(\sqrt\ell+\sqrt{1-\ell})\rho^\nu\le\sqrt2(e/\ell)^n\rho^{\ell/2}$, the
same bound as the primal proof.

*Dual form, comb.* If $g$ is the arc weight for $h_{r_0}$ (Lemma 2), then $G(z):=g(z^M)$ satisfies $B(0)=\int_{\mathbb T}\bar z^Nh(z)G(z)\,dm(z)$: indeed
$\int\bar w^{N'}h_{r_0}(w)g(w)\,dm(w)=\int\bar z^N\,z^{r_0}h_{r_0}(z^M)\,g(z^M)\,dm(z)$, and the other residue classes of $h$ are orthogonal to $\bar z^N g(z^M)$, whose
frequencies are $\equiv-r_0\pmod M$. So the comb weight is a holomorphic function of $z^M$ whose modulus is $\le\lvert\hat\mu(N')\rvert^{-1}\rho^{1/4}$ off the comb and
$\le\lvert\hat\mu(N')\rvert^{-1}\rho^{-3/4}$ on it. All these weights have discontinuous modulus (outer functions with step boundary data); they are not
continuous on $\overline{\mathbb D}$.

## 3. S3: the reduction and which sets $F$ occur

**What is used from [P] (re-derived).** [P, Lemma 2.6] with $\Lambda=0$ and $u=u_3=\frac14$: if $\lVert f\rVert_2=1$, $\lvert E\rvert\le a$, $\Sigma_{\rm far}\subset\mathbb R_-$ and
$\delta_E+\int_{\mathbb R_-\setminus\Sigma_{\rm far}}\lvert\hat f\rvert^2\le\delta\le\frac12$, $\delta>0$, then there are $\omega\in[\frac1{4a},\frac1{2a}]$, the set $F=\{g=0\}$ with
$g(t)=\omega^{-1/2}\sum_kf_E((t+k)/\omega)$, and $h=\sum_{m\in\mathcal M}c_mz^{D+m}+z^DB$ with $\lVert h\rVert_2\le1$, $\int_F\lvert h\rvert^2\le\frac53\delta$, $\#\mathcal M\le16a\lvert\Sigma_{\rm far}\rvert$ and
$\lvert\hat f_E(0)\rvert\le2\sqrt{9.6\,a}\,\lvert B(0)\rvert$. I checked each step: $\hat g(m)=\omega^{1/2}\hat f_E(m\omega)$; $\{g\ne0\}\subset\pi(\omega E)$ has measure $\le\omega a\le\frac12$;
the three Markov events (probabilities $<u$, $\le u$, $\le u_3$, with $\mathbb E\lVert g\rVert^2\le2.375$, $\mathbb EX\le4\delta$ by [P, (2.1)], $\mathbb E\#\mathcal M'\le4a\lvert\Sigma_{\rm far}\rvert$ via
$\sum_{x/2<m<x}1/m\le1$); $p=-(g-p)$ on $F$; the shift by $D$; $\omega\ge1/(4a)$.

**Which $F$ occur.** Since $g$ vanishes off $\pi(\omega E)$, $F\supset F_0:=\mathbb T\setminus\pi(\omega E)$, and $\int_{F_0}\lvert h\rvert^2\le\int_F\lvert h\rvert^2$; so (L\*) is needed only for
the sets $F_0$ (any bound proved for $h$ small on $F_0$ applies). In the proof of [P, Prop. 8.1(c)] the function is modulated,
$f^{(\lambda)}=e^{-2\pi i\lambda x}f$, which does not change $E$. If $E$ is a union of $\le q$ intervals with $\lvert E\rvert\le a$, then $\pi(\omega E)$ is a union of $\le q$ arcs of
total length $\le\frac12$ and $F_0$ is a union of $\le q$ arcs of total length $\ge\frac12$; one of them has length $\ge\frac1{2q}$ (for $q=1$, $F_0$ is one arc of
length $\ge\frac12$ and contains a half circle $A_{1,\alpha}$). For general measurable $E$, $F_0$ can be any measurable set of measure $\ge\frac12$
(e.g. nowhere dense), which is why (L\*) is open in general.

**Theorem 5 (S3 with explicit constants).** Let $f\in L^2(\mathbb R)$, $q\ge1$, and $e^{Ca_kb_k}(\alpha^{(q)}_f(a_k)+\beta_f(b_k))\to0$ for some $a_k,b_k\to\infty$ and some
$C>128\,q\log(2eq)$. Then $f\equiv0$. Both thresholds in S3 ($1024\log51200\approx1.11\cdot10^4$ for $q=1$; $6144q^2\log(100\cdot8^{576q^4})$ in general) exceed
$128q\log(2eq)$, so **S3 is VALID**.

*Proof.* Normalize $\lVert f\rVert_2=1$ (the hypothesis is 2-homogeneous). Choose $E_k$ ($\le q$ intervals, $\lvert E_k\rvert\le a_k$) with
$\int_{\mathbb R\setminus E_k}\lvert f\rvert^2\le\alpha^{(q)}_f(a_k)+e^{-2Ca_kb_k}$, and $\Sigma_k\subset\mathbb R_-$, $\lvert\Sigma_k\rvert\le b_k$, with $\int_{\mathbb R_-\setminus\Sigma_k}\lvert\hat f\rvert^2=\beta_f(b_k)$ ([P, Lemma 2.1(iii)]).
Put $\delta_k=\alpha^{(q)}_f(a_k)+\beta_f(b_k)+2e^{-2Ca_kb_k}$; then $\delta_k>0$, and $\delta_k\le\frac12$, $\log\delta_k\le-Ca_kb_k$ for large $k$. Fix $\lambda\in\mathbb R$ and apply
[P, Lemma 2.6] to $f^{(\lambda)}$ with $E=E_k$, $\Lambda=0$, and $\Sigma_{\rm far}=(\Sigma_k-\lambda)\cup[-\lambda,0)$ if $\lambda\ge0$, $(\Sigma_k+\lvert\lambda\rvert)\cap\mathbb R_-$ if $\lambda<0$. Then
$\lvert\Sigma_{\rm far}\rvert\le b_k+\lvert\lambda\rvert$, and the smallness integral is $\le\beta_f(b_k)$ (a point $\xi<0$ outside $\Sigma_{\rm far}$ has $\xi+\lambda\in\mathbb R_-\setminus\Sigma_k$). The set $F$ contains
an arc of length $\ge\frac1{2q}$, and Theorem 1 with $\ell=\frac1{2q}$, $n=\#\mathcal M\le16a_k(b_k+\lvert\lambda\rvert)$ (for $n=0$, Lemma J), gives
$\lvert B(0)\rvert\le\sqrt2(2eq)^{16a_k(b_k+\lvert\lambda\rvert)}(\frac53\delta_k)^{1/(8q)}$. Hence
$$\log\lvert\hat f_{E_k}(\lambda)\rvert\le O(1)+\tfrac12\log a_k+16\log(2eq)\,a_k\lvert\lambda\rvert+\Bigl(16\log(2eq)-\frac C{8q}\Bigr)a_kb_k\longrightarrow-\infty .$$
Since $\lVert f-f_{E_k}\rVert_2^2\le\delta_k\to0$, [P, Lemma 2.3] ($\hat f_{E_k}\to\hat f$ in $L^2$, a subsequence a.e.) gives $f\equiv0$. ∎

*Sharper parameters.* With general $u\to0$, $u_3\to1$ in [P, Lemma 2.6] ($\#\mathcal M\le4a\lvert\Sigma_{\rm far}\rvert/u_3$, and $\rho^2=\frac53\delta$ independently of $u$) and the
general $\Delta$ of Theorem 1, the threshold becomes $C>8\log(e\pi/\Delta)/(\ell-\Delta/2\pi)$; for $q=1$ ($\ell=\frac12$) the minimum over $\Delta=x\pi$ is
$16\min_x(1-\log x)/(1-x)\approx50.3$ at $x\approx0.32$. Not needed for the verdict.

## 4. S4

If $\lvert f(x)\rvert\le\Phi(\lvert x-x_0\rvert)$ with $\Phi\ge0$ non-increasing (finite-valued, hence bounded, so $f\in L^2$ as soon as $\int_{a/2}^\infty\Phi^2<\infty$), then
$E_a=[x_0-\frac a2,x_0+\frac a2]$ is one interval of length $a$ and $\int_{\mathbb R\setminus E_a}\lvert f\rvert^2\le\int_{\lvert x-x_0\rvert>a/2}\Phi(\lvert x-x_0\rvert)^2dx=2\int_{a/2}^\infty\Phi^2$, so
$\alpha^{(1)}_f(a)\le2\int_{a/2}^\infty\Phi^2$. The hypothesis of S4 therefore implies that of S3 with $q=1$ and the same $C$. Since
$1024\log51200=11103.7<1.12\cdot10^4$, **S4 follows from S3 (VALID)**; by Theorem 5 every $C>128\log(2e)\approx216.7$ suffices, and by §6 every
$C>22.27$.

## 5. S5

**Proposition 6.** Let $F\subset\mathbb T$ with $\lvert F\rvert\ge\frac12$ (part of "admissible in (L\*)") and $\operatorname{int}(\mathbb T\setminus F)$ dense; fix $n$, $N$, the head positions
and $\rho\in(0,1]$ (the range in (L\*)); let $\Phi\in C(\overline{\mathbb D})$ be holomorphic in $\mathbb D$. Then for every $r_0\in[0,1)$,
$$\sup_h e^{\sup_{\lvert z\rvert\le r_0}\operatorname{Re}\Phi}\,\lVert e^{-\Phi}h\rVert_2\ \ge\ e^{\operatorname{Re}\Phi(0)-\min_{\mathbb T}\operatorname{Re}\Phi}\ \ge1 .$$
*Proof.* Let $m_0=\min_{\mathbb T}\operatorname{Re}\Phi$, attained at $\zeta_1$, and $\varepsilon>0$. By continuity there is an open arc $V\ni\zeta_1$ with $\operatorname{Re}\Phi<m_0+\varepsilon$ on $V$; by
density $V\cap\operatorname{int}(\mathbb T\setminus F)$ contains an open arc $U$; pick $\zeta_0\in U$. For $w=r\zeta_0$ let $k_w(z)=(1-r^2)^{1/2}/(1-\bar wz)$ and $h_r=z^Nk_w$. Then
$\lVert h_r\rVert_2=1$, all coefficients of $h_r$ below $N$ vanish (admissible with all $a_j=0$), $\lvert h_r\rvert^2=P_w$ on $\mathbb T$, and $\int_F\lvert h_r\rvert^2\le\int_{\mathbb T\setminus U}P_w\to0$ as $r\to1$; so $h_r$
is admissible for $r$ close to $1$ (here $\rho>0$ is used). As $e^{-2\operatorname{Re}\Phi}$ is continuous on $\mathbb T$, $\lVert e^{-\Phi}h_r\rVert_2^2=\int e^{-2\operatorname{Re}\Phi}P_w\,dm\to e^{-2\operatorname{Re}\Phi(\zeta_0)}\ge e^{-2(m_0+\varepsilon)}$.
Finally $\sup_{\lvert z\rvert\le r_0}\operatorname{Re}\Phi\ge\operatorname{Re}\Phi(0)=\int_{\mathbb T}\operatorname{Re}\Phi\,dm\ge m_0$. Let $\varepsilon\to0$. ∎

*Scope.* Neither $\lvert F\rvert\ge\frac12$ nor the head plays a role; only continuity of $\Phi$ is used. For a discontinuous weight the
quantity can be small for *every* $F$: let $\Phi$ be holomorphic in $\mathbb D$ with boundary values $\operatorname{Re}\Phi=\log\frac1\rho\cdot\chi_{\mathbb T\setminus F}$ (Schwarz integral).
Then $e^{\operatorname{Re}\Phi(0)}=\rho^{-\lvert\mathbb T\setminus F\rvert}$ and $\lVert e^{-\Phi}h\rVert_2^2=\rho^2\int_{\mathbb T\setminus F}\lvert h\rvert^2+\int_F\lvert h\rvert^2\le2\rho^2$, so for $r_0=0$ the quantity is at most
$\sqrt2\rho^{1-\lvert\mathbb T\setminus F\rvert}\le\sqrt2\rho^{1/2}$ for every admissible $h$ (the two-constants theorem). The weights of §2.1 are also discontinuous.
So S5 is a true but narrow statement about one method (continuous, e.g. polynomial, weights); it is not evidence
against (L\*) for nowhere dense $F$. The rotation method of §2 fails there for a different reason: the intersection of $F$ with its
$\le2^n$ rotates by the atoms of $\mu$ can be null, and for large rotations (needed for heads near the target) nothing can be said.

## 6. Classical route for S3 with $q=1$ and S4

**Proposition 7 (half-line Remez inequality for Paley–Wiener functions).** Let $\varphi=\hat\psi$ with $\psi\in L^2(\mathbb R)$ supported in an interval of length $a$,
$\lVert\varphi\rVert_{L^2(\mathbb R)}\le1$, $\Sigma\subset\mathbb R_-$ with $\lvert\Sigma\rvert\le b$, and $\int_{\mathbb R_-\setminus\Sigma}\lvert\varphi\rvert^2\le\delta\le1$. Let
$$K_1(\sigma)=\frac1{\pi^2\sigma}\log\Bigl\lvert\frac{1+\sigma}{1-\sigma}\Bigr\rvert\quad(K_1(0)=2/\pi^2),$$
an even probability density on $\mathbb R$, and $K_1^*$ its decreasing rearrangement. Then for all $\lambda\in\mathbb R$ and $R>0$
$$\log\lvert\varphi(\lambda)\rvert\le2aR+\log\frac2{\sqrt{\pi R}}+\frac{\bar\omega}2\log\delta,\qquad\bar\omega:=\Bigl(\int_{-\infty}^{-\lambda/R}K_1-\int_0^{b/R}K_1^*\Bigr)^+.$$

*Proof.* Translating $\psi$ changes neither $\lvert\varphi\rvert$ on $\mathbb R$ nor $\lvert\varphi(\lambda)\rvert$, so let $\operatorname{supp}\psi\subset[-\frac a2,\frac a2]$; assume $\varphi\not\equiv0$. Let $G=\mathbb R_-\setminus\Sigma$. For
$\xi\in\mathbb C_\pm$, $y=\lvert\operatorname{Im}\xi\rvert$, (T5) gives $\log\lvert\varphi(\xi)\rvert\le\pi ay+\int P_\xi\log\lvert\varphi\rvert$. Jensen's inequality for the probability measures
$P_\xi\chi_G/\omega_G$ and $P_\xi\chi_{\mathbb R\setminus G}/(1-\omega_G)$, $\omega_G=\int_GP_\xi$, with $P_\xi\le1/(\pi y)$, $\int_G\lvert\varphi\rvert^2\le\delta$, $\int_{\mathbb R}\lvert\varphi\rvert^2\le1$, gives
$2\int P_\xi\log\lvert\varphi\rvert\le\omega_G\log\delta-\log(\pi y)+H(\omega_G)$, $H\le\log2$. Average over $\xi=\lambda+Re^{it}$ (subharmonicity of $\log\lvert\varphi\rvert$), using
$\frac1{2\pi}\int_0^{2\pi}\lvert\sin t\rvert dt=\frac2\pi$ and $\frac1{2\pi}\int_0^{2\pi}\log\lvert\sin t\rvert dt=-\log2$:
$\log\lvert\varphi(\lambda)\rvert\le2aR+\frac{\tilde\omega}2\log\delta+\log\frac2{\sqrt{\pi R}}$ with $\tilde\omega=\frac1{2\pi}\int\omega_G(\lambda+Re^{it})dt=\int_GR^{-1}K_1(\frac{s-\lambda}R)ds$, where
$$K_1(\sigma)=\frac1{2\pi}\int_0^{2\pi}\frac{\lvert\sin t\rvert\,dt}{\pi\lvert\sigma-e^{it}\rvert^2}=\frac1{\pi^2}\int_{-1}^1\frac{du}{\sigma^2+1-2\sigma u}=\frac1{\pi^2\sigma}\log\Bigl\lvert\frac{1+\sigma}{1-\sigma}\Bigr\rvert .$$
Finally $\tilde\omega\ge\int_{\mathbb R_-}R^{-1}K_1(\frac{s-\lambda}R)ds-\int_\Sigma R^{-1}K_1(\frac{s-\lambda}R)ds\ge\int_{-\infty}^{-\lambda/R}K_1-\int_0^{b/R}K_1^*$ (Hardy–Littlewood), $\tilde\omega\ge0$, and
$\log\delta\le0$. ($\int_{\mathbb R}K_1=\frac2{\pi^2}\int_0^\infty\frac1x\log\lvert\frac{1+x}{1-x}\rvert dx=\frac2{\pi^2}\cdot\frac{\pi^2}2=1$.) ∎

**Corollary 8 (S3 for $q=1$ and S4, classically).** Let $T(\varepsilon)=\int_0^\varepsilon K_1^*$ and $C_{\rm cl}=\inf_{\kappa>0}4\kappa/(\frac12-T(1/\kappa))$ (over $\kappa$ with positive denominator). If
$e^{Ca_kb_k}(\alpha^{(1)}_f(a_k)+\beta_f(b_k))\to0$ with $C>C_{\rm cl}$, then $f\equiv0$. Numerically $C_{\rm cl}=22.263$ (at $\kappa\approx1.185$). Without any numerics:
$\lVert K_1\rVert_2^2=\frac2{\pi^4}\bigl(\int_0^\infty\frac{4x^2}{\sinh^2x}dx+\int_0^\infty4x^2\operatorname{sech}^2x\,dx\bigr)=\frac2{\pi^4}(\frac{2\pi^2}3+\frac{\pi^2}3)=\frac2{\pi^2}$ (substitute
$\sigma=\tanh x$, resp. $\sigma=\coth x$), so Hölder gives $T(\varepsilon)\le(2\varepsilon)^{1/2}/\pi$; with $\kappa=32/\pi^2$, $T(1/\kappa)\le\frac14$ and every $C>512/\pi^2\approx51.9$ works.

*Proof.* As in Theorem 5, with $E_k$ one interval and $\varphi=\hat f_{E_k}$: by [P, (2.1)] $\int_{\mathbb R_-\setminus\Sigma_k}\lvert\varphi\rvert^2\le\delta_k':=2\beta_f(b_k)+2\int_{\mathbb R\setminus E_k}\lvert f\rvert^2$, and
$\log\delta_k'\le-Ca_kb_k+O(1)$. For fixed $\lambda$ take $R=\kappa b_k$; then $\int_{-\infty}^{-\lambda/R}K_1\to\frac12$ and Proposition 7 gives
$\log\lvert\hat f_{E_k}(\lambda)\rvert\le\bigl(2\kappa-\frac C2(\frac12-T(\frac1\kappa)-o(1))\bigr)a_kb_k+O(\log b_k)\to-\infty$ when $C>4\kappa/(\frac12-T(1/\kappa))$. Then [P, Lemma 2.3]. ∎

*Why this is the classical route, and its limits.* No periodization, head or Turán-type lemma is needed, because $\hat f_E$ has exponential type
$\pi a$ when $E$ is one interval. The naive version "Paley–Wiener + Remez inequality on an interval $J\supset\Sigma$" only handles $\Sigma$ within
distance $O(b)$ of the origin (loss $e^{Ca\lvert J\rvert}$); the averaged harmonic-measure density $K_1\in\bigcap_{p<\infty}L^p$ handles an exceptional set of
measure $b$ at any position at the fixed cost $e^{2\kappa ab}$. For general $E$ the type is $\pi\operatorname{diam}E$, and for $E$ a union of $q\ge2$ intervals
$\hat f_E=\sum_ie^{-2\pi ic_i\xi}\varphi_i(\xi)$ carries phases with unrelated centres $c_i$, so this argument gives nothing; I found no classical route for
$q\ge2$, where the periodization of §3 is used. Novelty consequence: S3 for $q=1$ and S4 are classical in method; I did not find
Proposition 7 stated in this form (no literature search was done; that is the literature role).

## 7. Numerics (evidence only; `code_blindB/`)

- `rotation_check.py` → `rotation_check.out`: for lacunary ($m_j=2^j$, $n\le10$), dense ($m_j=1..n$) and random heads ($N=5000$), and
  $\ell\in\{0.05,0.2,0.5,1\}$: the atoms of $\mu$ lie in $[0,\Delta]$, $\lVert\mu\rVert\le1$, $\max_j\lvert\hat\mu(k_j)\rvert\le10^{-14}$, the head of $T_\mu h$ vanishes to machine
  precision, $(T_\mu h)\hat{}(N)/(\hat\mu(N)\hat h(N))=1$, $\lVert T_\mu h\rVert_{L^2(I')}\le\lVert h\rVert_{L^2(I)}$, and $1/\lvert\hat\mu(N)\rvert$ is far below $(e\pi/\Delta)^n$ (e.g. lacunary
  $n=10$, $\ell=\frac12$: $37$ vs $2.3\cdot10^7$; dense $n=10$: $4.6\cdot10^4$ vs $2.3\cdot10^7$).
- `extremal_arc.py` → `extremal_arc.out`: exact $V=\sup\lvert B(0)\rvert$ (convex duality for two ellipsoid constraints; $B$ truncated to degree
  $D\in\{512,1536\}$, values stable to $\le3\%$). Half circle: $V$ is below $\sqrt2(2e)^n\rho^{1/4}$ in all 96 cases, by factors $3\cdot10^{-1}$ to $3\cdot10^{-6}$.
  The lacunary head saturates ($V/\rho^{1/4}\approx0.60$–$0.94$ for $n\ge3$): high-frequency anti-analytic terms are expensive to cancel on an arc.
  The dense head is the harder pattern ($V/\rho^{1/4}$ up to 18 at $\rho=10^{-6}$, $n=6,7$). Log-slopes of $V$ in $\rho$: $0.501$ for $n=0$ (Jensen exponent
  $\ell=\frac12$), $0.28$–$0.31$ for lacunary $n=4$ (Theorem 1 guarantees $\ge\frac14$). Arcs $\ell=0.1,0.25$: ratios $\le1.3\cdot10^{-5}$.
- `classical_route.py` → `classical_route.out`: closed form of $K_1$ matches quadrature to 10 digits; $\int K_1=1$; $T(\varepsilon)$ via the antiderivative
  $\int_0^xK_1=\pi^{-2}\operatorname{Re}[\operatorname{Li}_2(x)-\operatorname{Li}_2(-x)]$; $C_{\rm cl}=22.263$; $\lVert K_1\rVert_2^2=0.2026423=2/\pi^2$.

## 8. Comparison with the claims, flags, and what is not claimed

- I could not compare with the written proofs (forbidden reading). Relative to the claimed constants, the reconstruction is stronger:
  S1 $51200^n\rho^{1/32}\to(2e)^n\rho^{1/4}$; S2 $(100\cdot8^{m^2})^n\rho^{1/(8m)}\to(e/\ell)^n\rho^{\ell/2}$; S3 $1.1\cdot10^4\to216.7$ (periodization) and $22.27$ (classical,
  $q=1$); general $q$: $6144q^2\log(100\cdot8^{576q^4})\to128q\log(2eq)$. The verdicts rest on the proofs above, not on the written
  proofs; whether those are correct as written is for the coordinator and the auditors to check.
- The arc lemma proves (L\*) for every $F$ that contains an arc (or a comb), with $C=e/\ell$, $\vartheta=\ell/2$, and hence Q5 for concentration
  sets that are unions of boundedly many intervals. It does not touch (L\*) for general $F$, which is what Q5 needs: for general $E$ the
  occurring $F_0=\mathbb T\setminus\pi(\omega E)$ is an arbitrary set of measure $\ge\frac12$. Q5 remains open.
- [P, Remark 8.3] (one step loses a logarithm, $\lvert\hat h(1)\rvert\asymp\rho^{1/2}\log\frac1\rho$ on a half circle) is consistent with Theorem 1: the exponent there is
  $\ell/2=\frac14<\frac12$.
- Novelty (not searched): S3 for $q=1$ and S4 are reachable by the classical route of §6. Annihilation by an averaging measure is the dual
  of Turán's lemma and is classical in spirit; whether (L\*) for arcs is stated in the literature should be checked by the literature role.
