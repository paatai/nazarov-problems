Curated by Paata Ivanisvili

# algebraic-upper-tail (N095(b), upper tail on real algebraic manifolds) — Constructor A

**STATUS: PROVED** — Theorem U\_X (a)–(d) for every $m\ge2$, and (e) for $m=1$.

**Summary.** For random real sections $s_d$ of $L^d$ over a real projective manifold of dimension $m\ge2$ (setting of item (15)), the number $N_d$ of
components of the real zero set satisfies $\mathbb P\{N_d>(\nu_{BF}+\varepsilon)V_d\}\le Ce^{-c\sqrt d}$, and the count $N^{\ge\delta}_d$ of components of diameter
$\ge\delta d^{-1/2}$ satisfies the same bound at speed $d$ for $m=2$ (the natural speed $d^{m/2}$) and $d^{m/(2(m-1))}$ for $m\ge3$; the same holds on the double cover,
and with item (15) $N_d$ concentrates at speed $\sqrt d$ in both directions. For $m=1$ the number of real zeros has the upper tail at speed $\sqrt d$, so
with item (15) it concentrates at the optimal speed $\sqrt d$. The proof is the verified Kostlan proof [KU] with one new analytic input: Lemma K\_X, the
exponential off-diagonal decay of the complexified kernel in real holomorphic charts whose frames are normalised to second order at a real centre,
derived from Ma–Marinescu's Theorem 0.1 (with $k=0$) applied at complex points near $\mathbb RX$. Every use of Gaussian decay in [KU] (13 uses, table
5.5) is a sum over a $d^{-1/2}$-separated family and survives exponential decay (Lemma N\_X). The sphere's symmetries are replaced by cells that cover
$\mathbb RX$ chart by chart, with seams and $O(d^{(m-1)/2})$ boundary cells absorbed deterministically, by the one-cell estimates and the mean of item (15),
and, for $m\ge3$, by a.s. transversality on affine slices of the charts (Lemma 3.4). Not claimed: the natural speed $d^{m/2}$ for (a) when $m\ge2$, and for (b)
when $m\ge3$ (the latter conditional on an algebraic Lemma U, 13.10). Literature (§15): **NEW AS FAR AS WE CAN TELL**; no new probabilistic method.

**Checkpoint log (PT).**
- 09:54 — §§0–5 written: statement, cited theorems, setting, Lemma K_X (proved), Lemma N_X (proved), list of all uses of Gaussian decay in the Kostlan file.
- 10:00 — §§6–13 written: (a), (b) for $m=2$ (Theorems A\_X, B′\_X), (c), (d); $m\ge3$ (Theorems C\_X, B″\_X), with the four places where [KU] §12 used
  the Kostlan restriction and their replacements.
- 10:04 — §14 written: (e), $m=1$ at speed $\sqrt d$ (Theorem E\_X). Literature searches finished; §§15–17, ledger and final status in progress.
- 10:08 — §§15–17, claim ledger and status written: complete version (STATUS: PROVED for (a)–(e)). Next: a numerical check of Lemma K\_X (§18).
- 10:12 — §18 (numerical check of Lemma K\_X) written; proofreading pass done. Final version.

## Claim ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | Real holomorphic atlas, metric comparison, cells: $\mathbb RX=\bigsqcup_iD_i$, $|J|\asymp d^{m/2}$, $|J_\partial|\le C_{\rm at}(\sqrt d/s)^{m-1}$, packing of cells (Lemmas 3.1–3.3) | [proved] | §3 |
| 2 | Lemma 3.4: a.s. 0 is a regular value of $f^{[i]}$ restricted to each fixed affine plane of a chart (replaces "the restriction is Kostlan's ensemble on $\mathbb S^k$") | [proved] | §3, 13.9 |
| 3 | **Lemma K\_X**: $|\mathbb EP_{i,v}(w)\overline{P_{i',v'}(w')}|$, $|\mathbb EP_{i,v}(w)P_{i',v'}(w')|\le C_Ke^{\Lambda\rho^2}e^{-c_0\sqrt d\,d_X(c,c')}$ for complex $|w|,|w'|\le\rho$; only input MM15 Theorem 0.1 with $k=0$ | [proved] | §2 (K1), §4 |
| 4 | **Lemma N\_X** (N1)–(N3), packing (5.1)\_X, exponential sums (5.2)\_X, Remark 5.3\_X | [proved] | §5 |
| 5 | The complete list of uses of off-diagonal decay in [KU] (13 uses) and how each is handled; each needs only $\sum_t(1+t)^{m+1}\phi(t)<\infty$ over $d^{-1/2}$-separated families | [proved] | 5.5 |
| 6 | Proposition E\_X: joint exponential moments of zero counts on short chart arcs, for every admissible family | [proved] | §6 |
| 7 | Lemma 6.1\_X: cell-edge and seam arcs cover all cell boundaries and seams; $O(|J|)$ arcs; admissible | [proved] | §6 |
| 8 | Proposition J\_X ($m=2$): joint stretched-exponential tails of box counts in separated charts | [proved] | §7 |
| 9 | Decomposition (9.1)\_X–(9.3)\_X, means (Lemma 9.4\_X), joint near-critical points (Lemma 9.7\_X), few bad cells (Lemma 9.8\_X) | [proved] | §9 |
| 10 | **Theorem A\_X** = (a), $m=2$: $\mathbb P\{N_d>(\nu+\varepsilon)V_d\}\le Ce^{-c\sqrt d}$ | [proved] | §10 |
| 11 | **Theorem B′\_X** = (b), $m=2$: $\mathbb P^*\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}\le Ce^{-cd}$ (natural speed) | [proved] | §11 |
| 12 | Lemma 12.1\_X, Corollary 12.2\_X = (c) (double cover, same speeds) and (d) (two-sided at speed $\sqrt d$, with item (15)), every $m\ge2$ | [proved] | §12 |
| 13 | Proposition J\_X^mix, Lemma 13.1 (face recursion in chart coordinates), boundary family (13.1)–(13.4), means 13.6 | [proved] | §13 |
| 14 | **Theorem C\_X** = (a) for every $m\ge2$, speed $\sqrt d$ | [proved] | 13.7 |
| 15 | **Theorem B″\_X** = (b) for $m\ge3$, speed $d^{m/(2(m-1))}$ | [proved] | 13.8 |
| 16 | The four places where [KU] §12 used "the restriction is Kostlan's ensemble on $\mathbb S^k$", and their replacements; no other use | [proved] | 13.9 |
| 17 | (b) for $m\ge3$ at the natural speed $d^{m/2}$ | [conditional on Lemma U\_X^{(k)}, $2\le k\le m-1$ (13.10), which is not proved] | 13.10 |
| 18 | **Theorem E\_X** = (e), $m=1$: $\mathbb P\{N_d>(\frac1\pi+\varepsilon)\ell\sqrt d\}\le Ce^{-c\sqrt d}$; with item (15), two-sided at the optimal speed $\sqrt d$ | [proved] | §14 |
| 19 | On $\mathbb CP^1$ with three toric metrics (one Fubini–Study), $50\le d\le800$: the normalised diagonal $\max_{|w|=\rho}\mathbb E|P_v(w)|^2$ ($\rho\le3$) varies by $<4\%$ in $d$, the unnormalised one grows like $e^{c\sqrt d}$, and the off-diagonal maximum $G$ ($\rho=2$) decreases in $d$, with $G\le e^{-2\sqrt d\,d_{\mathbb RX}}$ at every computed point with $\sqrt d\,d_{\mathbb RX}\ge9$ | [numerical] | §18, `code_A/` |

Literature verdict (§15): NEW AS FAR AS WE CAN TELL (for $m\ge2$ outside Kostlan's ensemble, and for $m=1$ on general real curves; for Kostlan with $m=1$,
ANW25 has the two-sided bound up to a logarithm on windows).

# Part I. Target, readings, cited theorems

## 0. Target

**Setting (S)** (item (15) of the N095 sheet; kodaira-lower-tail §0.1). $X$ is a smooth complex projective manifold of complex dimension $m$ with an
antiholomorphic involution $c_X$ and real locus $\mathbb RX=\mathrm{Fix}(c_X)\ne\varnothing$; $L\to X$ is a holomorphic line bundle with an antiholomorphic
involutive lift $c_L$ (fibrewise antilinear over $c_X$); $h$ is a Hermitian metric on $L$ with $h(c_La,c_Lb)=\overline{h(a,b)}$, whose curvature form
$\omega=\frac i{2\pi}R^h$ is positive. $g_\omega=\omega(\cdot,J\cdot)$ is the Kähler metric, $\mathbf g:=\pi g_\omega$, $d_X$ the distance of $\mathbf g$ on $X$, $d_{\mathbb RX}$ the
intrinsic distance of $\mathbf g|_{\mathbb RX}$ on $\mathbb RX$ ($d_{\mathbb RX}\ge d_X$), $\operatorname{vol}=\operatorname{vol}_{\mathbf g}$ on $\mathbb RX$. $H^0(X,L^d)$ carries the $L^2$ product
$\langle s,t\rangle=\int_Xh^d(s,t)\,dv_X$, $dv_X=\omega^m/m!$; $\mathbb RH^0(X,L^d)=\{s:c_L\circ s\circ c_X=s\}$; $s_d=\sum_j\xi_jS_j$ with $(S_j)_{j\le n_d}$ a real orthonormal basis of
$\mathbb RH^0(X,L^d)$ and $\xi_j$ i.i.d. $N(0,1)$. (Another constant normalisation of $dv_X$ multiplies $s_d$ by a deterministic constant and changes no zero set.)
$N_d$ = number of components of $Z_d:=Z(s_d)\cap\mathbb RX$; $N^{\ge\delta}_d$ = number of those of $\mathbf g$-diameter $\ge\delta d^{-1/2}$. Diameters are taken in the
intrinsic distance $d_{\mathbb RX}$; the count with $d_X$-diameters is smaller, so every upper bound below holds for both. $\tilde X$ is the double cover of
kodaira-lower-tail §12″ (unit vectors of $\mathbb RL$, metric $p^*\mathbf g$), $\tilde N_d$ (resp. $\tilde N^{\ge\delta}_d$) the number of components (of diameter $\ge\delta d^{-1/2}$) of
the lift $p^{-1}(Z_d)$. $\nu=\nu_{BF}$ is the Nazarov–Sodin constant of the Bargmann–Fock field on $\mathbb R^m$ (covariance $e^{-|x-y|^2/2}$),
$V_d:=\operatorname{vol}(\mathbb RX)d^{m/2}$.

> **Theorem U\_X (target).** Let $m\ge2$. For every $\varepsilon>0$, $\delta\in(0,1]$ there are $c>0$, $C<\infty$ such that for all $d\ge1$:
> (a) $\mathbb P\{N_d>(\nu+\varepsilon)V_d\}\le Ce^{-c\sqrt d}$;
> (b) $\mathbb P\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}\le Ce^{-cd^{s_m}}$, $s_2=1$, $s_m=\frac m{2(m-1)}$ for $m\ge3$;
> (c) (a) and (b) for $\tilde N_d$, $\tilde N^{\ge\delta}_d$ with $2V_d$ in place of $V_d$;
> (d) with item (15): $\mathbb P\{|N_d-\nu V_d|>\varepsilon V_d\}\le Ce^{-c\sqrt d}$.
> (e) (optional) $m=1$.

Probabilities of events defined by $N^{\ge\delta}$ are outer probabilities (measurability is not checked, as in [KU] §11); every bound below is by inclusion
in measurable events. $N_d$ is a random variable for $d\ge d_1$ ([KoL] Lemma 10.3′(c)).

**Abbreviations.** [KU] = `targets/kostlan-upper-tail/constructor_A.md` (version 2; verified); [KoL] = `targets/kodaira-lower-tail/constructor_A.md`
(verified as item (15)); [KL] = `targets/kostlan-lower-tail/` (cited through [KU] and [KoL] only); [CB] = `targets/nodal-concentration-bf/constructor_B.md`;
MM15 = X. Ma, G. Marinescu, *Exponential estimate for the asymptotics of Bergman kernels*, Math. Ann. 362 (2015), arXiv:1310.3776; DLM06 = X. Dai,
K. Liu, X. Ma, *On the asymptotic expansion of Bergman kernel*, J. Differential Geom. 72 (2006); MM07 = Ma–Marinescu, *Holomorphic Morse inequalities
and Bergman kernels*, Progr. Math. 254 (2007); NS16 = F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected
components of zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016).

## 1. Readings (09:05–09:45 PT)

`targets/ROLES.md`; `targets/ELEVENTH_PASS_CANDIDATES.md` (§1 and the coordinator notes: plan only); the N095 sheet, items (10), (15), "Still open";
[KU] in full with its `AUDIT.md`; [KoL] §§0–2, 4, 6′–12″ with its `AUDIT.md`; [CB] §§1, 4–7. Third-party sources read from `/tmp` only (MM15 source,
arXiv:1310.3776, read at its Theorem 0.1 and §3.1; web copies of GW11, Anc21, Anc24, Ancona's habilitation, Bayraktar–Karaca, AGLS25, ANW25,
arXiv:2604.18350 and Gayet's lecture notes; §15).

**The plan's idea, checked.** The only property of Kostlan's ensemble used by [KU] beyond local (one-chart, bounded-window) estimates is the
off-diagonal decay of its complexified kernel in centred charts ([KU] Lemma K). Ma–Marinescu's off-diagonal estimate holds at **all** points of $X$,
including complex points near $\mathbb RX$, so after normalising the holomorphic frame to second order at a real centre it gives the same statement with
the Gaussian factor $e^{-n\delta^2/8}$ replaced by $e^{-c_0\sqrt d\,d_X}$ (Lemma K\_X, §4). Every use of the decay in [KU] is a sum over a
$d^{-1/2}$-separated family, which exponential decay also controls (§5, table 5.5). What changes besides: the atlas (the sphere had centred charts at
every point, rotation invariance and a global mean), the cell structure (cells must cover $\mathbb RX$; there is no antipodal symmetry), the global mean
(from [KoL] Corollary A″), the one-cell estimates (from [KoL] §§7′–10′, which replace rotation invariance), and the a.s. regularity on lower-dimensional
slices for $m\ge3$ (§13).

## 2. Cited theorems (exact hypotheses)

**(K1) MM15, Theorem 0.1, holomorphic form (the theorem of §3.1, numbered Theorem 3.1 in arXiv:1310.3776 by its section counter, §0 being the
introduction).** *Hypotheses:* $(X,J,g^{TX})$ a complete Hermitian manifold; $(L,h^L)$, $(E,h^E)$ holomorphic Hermitian bundles with Chern connections;
$R^L,R^E,J,g^{TX}$ of bounded geometry (they and all their derivatives bounded in $g^{TX}$, positive injectivity radius); and, for some $\varepsilon>0$,
$\sqrt{-1}R^L(\cdot,J\cdot)>\varepsilon g^{TX}(\cdot,\cdot)$ (MM15 (0.6)). *Conclusion:* there are $\boldsymbol c>0$, $p_0$ and, for every $k$, $C_k$, such that for $p\ge p_0$ and all
$x,x'\in X$, $|P_p(x,x')|_{\mathcal C^k}\le C_kp^{n+k/2}\exp(-\boldsymbol c\sqrt p\,d(x,x'))$ (MM15 (0.7)), where $n=\dim_{\mathbb C}X$, $d$ is the distance of $g^{TX}$, and $P_p$
is the Schwartz kernel, with respect to $dv_X$ of $g^{TX}$, of the orthogonal projection onto $H^0_{(2)}(X,L^p\otimes E)$.
*Use here:* $X$ compact (complete, bounded geometry), $E=\mathbb C$, $g^{TX}=g_\omega$, $k=0$. Since $\sqrt{-1}R^L(u,Ju)=2\pi\omega(u,Ju)=2\pi g_\omega(u,u)$, (0.6) holds with
$\varepsilon=\pi$. $H^0_{(2)}=H^0(X,L^d)$, and with $(S_j)$ as in §0 (a real orthonormal basis is a complex orthonormal basis, [KoL] Lemma 4.1(c)),
$P_d(x,x')=\sum_jS_j(x)\otimes S_j(x')^*\in L^d_x\otimes(L^d_{x'})^*$, whose pointwise norm is the operator norm $|P_d(x,x')|$. Since $d_{g_\omega}=d_X/\sqrt\pi$:
$$|P_d(x,x')|\le C_{\rm MM}\,d^m\,e^{-c_0\sqrt d\,d_X(x,x')}\qquad(d\ge p_0,\ x,x'\in X),\qquad c_0:=\boldsymbol c/\sqrt\pi.\tag{K1}$$
(Checked in the source: Theorem 0.1 at lines 206–226, the holomorphic theorem at lines 937–946 of `main.tex`.)

**(K2), (K3) DLM06** (Theorem 4.18′ near-diagonal expansion, uniform in the base point; Theorem 0.3 diagonal $P_p(x,x)=p^n+O(p^{n-1})$; cf. MM07
Thms 4.1.24, 4.2.1). Used here **only through** the verified one-chart results of [KoL] listed next; hypotheses as quoted in [KoL] §2.

**From [KoL] (verified, item (15)); atlas hypotheses of [KoL] §8′ hold for the atlas of §3 below.** For $d\ge d_1$:
- [KoL] Lemma 4.1: (c) real orthonormal bases are complex orthonormal bases and the kernel is real in real frames; (e) $\mathbb RL$ is trivial over balls
  of $\mathbb RX$ of radius $\iota_0$ (contractible).
- [KoL] Lemma 6.1 (white-noise representation): $s_d=F_r+G_r$ on $\mathbb RX$; $F_r$ has finite range: its restrictions to sets $E_a$ with pairwise
  $d_X(E_a,E_b)>4r/\sqrt d$ are independent (6.1(e)).
- [KoL] Lemma 7.2: $\operatorname{Var}\partial^\alpha G^{[i]}(u)\le C_Ae^{-cr}$ ($|\alpha|\le3$, $u\in\sqrt d[-1,1]^m$); [KoL] Lemma 7.4 (constants renamed $C_G,c_G$ here, to
  avoid a clash with Lemma K\_X): the covariance of the field $H(x,a)=d^{-m/2}h^d(G_r(x),a)$ on $\mathcal S_d=\{(x,a):a\in\mathbb RL^d_x,|a|=1\}$ satisfies
  $|K_H((x,a),(y,b))|\le C_Ge^{-c_G\sqrt d\,d_X(x,y)}$ ($d\ge d_3$, $r\ge1$).
- [KoL] Corollary 7.1′(a) and Lemma 8.1′(a): at $u_0\in\sqrt d[-1,1]^m$, $(f^{[i]}(u_0),\nabla f^{[i]}(u_0))=\epsilon\,(f^{(x)}(0),L^{\mathsf T}\nabla f^{(x)}(0))$ with $\epsilon=\pm1$, $L=D(\cdot)$ of
  the normal-chart transition, and $\mathbb E(f^{(x)}(0),\nabla f^{(x)}(0))^{\otimes2}$ is within $\frac12$ of $I_{m+1}$; hence (Corollary 8.2′) $\operatorname{Cov}(f^{[i]}(u),\nabla f^{[i]}(u))\ge\frac12\operatorname{diag}(1,L^{\mathsf T}L)\ge\frac12\lambda_-^2I$ and $\operatorname{Var}f^{[i]}(u)\in[\frac12,\frac32]$.
- [KoL] Lemma 10.1′ (suprema of $\partial^\alpha g$, $g\in\{f,F_r,G_r\}$ on cubes of side $\le s$ in $\sqrt d[-1,1]^m$, with the factor $e^{-cr}$ for $G_r$), Lemma 10.2′
  (uniform Bulinskaya on such cubes: its proof uses only Corollary 8.2′ at the points of the cube and Lemma 10.1′(c) on it), Lemma 10.3′ (a.s.
  transversality on $\mathbb RX$, measurability), Lemma 8.4′ (component counts are chart-invariant).
- [KoL] Corollary A″ (mean, via NS16 Theorem 3 on $\tilde X$): $\mathbb EN_d=(\nu+o(1))V_d$.
- [KoL] item (15) on the sheet (Theorem A′): $\mathbb P\{N_d<(\nu-\varepsilon)V_d\}\le Ce^{-cd^{m/2}}$, and the same for $\tilde N_d$ with $2V_d$.

**From [KU] (verified):** the deterministic or law-free parts — [CB] Lemma T and [KU] Lemma T\_k (12.2), [CB] Lemma H and [KU] Lemma H\_a (12.5), the
proof mechanisms of Proposition E\_K, J\_K, J\_K^mix, Lemma 9.7, 9.8, Theorems A₊, B′\_K, C, B″ — are re-run below with the inputs replaced.
**From [KL] (through [KU], [KoL]):** Lemma 9.1 (stability), 9.2(a) (counts in closed sets), 9.5 (Borell–TIS for few bad cells), 9.6 (volume near the
boundary of a convex set). **Standard:** Jensen's formula; Borell–TIS; Cauchy estimates and sub-mean-value inequality for $|F|^2$, $F$ holomorphic on a
polydisc; Hoeffding; Schur's test; Weyl's inequality; parametric transversality (Guillemin–Pollack, *Differential Topology*, Ch. 2 §3).

# Part II. The proof for $m=2$ (§§3–9 are written for general $m\ge2$ where nothing changes)

## 3. Setting: real holomorphic atlas, normalised frames, chart fields, cells

**Lemma 3.1 (real holomorphic atlas) [proved; standard].** There are $I\in\mathbb N$ and, for $i\le I$: an open $c_X$-invariant $W_i\subset X$, a biholomorphism
$Z_i:W_i\to T_4:=(-4,4)^m+i(-2,2)^m$ with $Z_i\circ c_X=\overline{Z_i}$, and a nowhere vanishing holomorphic section $E_i$ of $L$ over $W_i$ with $c_L\circ E_i\circ c_X=E_i$, such
that, with $\kappa_i:=Z_i^{-1}|_{(-4,4)^m}$, $\kappa_i$ is a diffeomorphism of $(-4,4)^m$ onto the open set $W_i\cap\mathbb RX$ of $\mathbb RX$, and $\mathbb RX=\bigcup_i\kappa_i((-\frac12,\frac12)^m)$.
*Proof.* Let $x_0\in\mathbb RX$ and ζ a holomorphic chart centred at $x_0$. $T_{x_0}\mathbb RX$ is totally real of dimension $m$, so $d\zeta(x_0)T_{x_0}\mathbb RX$ spans $\mathbb C^m$ over $\mathbb C$; after
composing ζ with $A\in GL_m(\mathbb C)$ we may assume $d\zeta(x_0)T_{x_0}\mathbb RX=\mathbb R^m$. Put $\zeta'=\frac12(\zeta+\overline{\zeta\circ c_X})$: holomorphic ($c_X$ is antiholomorphic),
$\zeta'\circ c_X=\overline{\zeta'}$, and $d\zeta'(x_0)v=\operatorname{Re}d\zeta(x_0)v=d\zeta(x_0)v$ for $v\in T_{x_0}\mathbb RX$; $d\zeta'(x_0)$ is $\mathbb C$-linear and injective on $T_{x_0}\mathbb RX$, which spans
$T_{x_0}X$ over $\mathbb C$, so it is invertible and ζ′ is a chart near $x_0$. Let $E'$ be a holomorphic frame near $x_0$; $c_L\circ E'\circ c_X$ is holomorphic, and one of
$E'+c_L\circ E'\circ c_X$, $iE'+c_L\circ(iE')\circ c_X$ is nonzero at $x_0$ (otherwise $E'(x_0)=0$); call it $2E$. For small $\tau>0$ put $W=\zeta'^{-1}(\tau T_4)$, $Z=\zeta'/\tau$.
If $Z(x)\in\mathbb R^m$ then $Z(c_Xx)=\overline{Z(x)}=Z(x)$, so $x\in\mathbb RX$; conversely $Z(\mathbb RX\cap W)\subset\mathbb R^m$. Hence $Z$ restricts to a homeomorphism of $W\cap\mathbb RX$ onto
$(-4,4)^m$, and $Z^{-1}((-\frac12,\frac12)^m)$ is an open neighbourhood of $x_0$ in $\mathbb RX$. Compactness of $\mathbb RX$ finishes. $\square$

**Atlas constants** (depending only on $(X,L,h)$ and the atlas). $\lambda_-\le1\le\lambda_+$ bound the singular values of $D\kappa_i(a):(\mathbb R^m,|\cdot|)\to(T\mathbb RX,\mathbf g)$
for $a\in[-3,3]^m$. $\Lambda_Z\ge1$: $d_X(Z_i^{-1}z,Z_i^{-1}z')\le\Lambda_Z|z-z'|$ on $\bar T:=[-3,3]^m+i[-1,1]^m$ (convex; image of the segment). $\psi_i:=-\log|E_i\circ Z_i^{-1}|_h^2$ on $T_4$
(smooth, real, $\psi_i(\bar z)=\psi_i(z)$); $\Lambda\ge1$ bounds the operator norm of the real Hessian of $\psi_i$ on $\bar T$.

**Lemma 3.2 (metric comparison) [proved].** (a) $d_{\mathbb RX}(\kappa_i(a),\kappa_i(b))\le\lambda_+|a-b|$ for $a,b\in[-3,3]^m$. (b) There is $\lambda_*\in(0,\lambda_-]$ with
$d_X(\kappa_i(a),\kappa_i(b))\ge\lambda_*|a-b|$ for $a,b\in[-2,2]^m$. (c) For $x\in\mathbb RX$, $\rho>0$: $\operatorname{vol}\{y\in\mathbb RX:d_X(x,y)\le\rho\}\le A_0\rho^m$, $A_0:=I\lambda_+^m\omega_m(2/\lambda_*)^m$; and for
$\rho\le\lambda_+$: $\operatorname{vol}\{y\in\mathbb RX:d_X(x,y)<\rho\}\ge\omega_m(\lambda_-/\lambda_+)^m\rho^m$ ($\omega_m$ = volume of the unit ball of $\mathbb R^m$).
*Proof.* (a) The image of the segment has length $\le\lambda_+|a-b|$. (b) Embed $X\subset\mathbb R^K$ smoothly; on compact $X$ the Euclidean metric is $\le C^2\mathbf g$, so
$|x-y|_{\mathbb R^K}\le Cd_X(x,y)$. $\kappa_i|_{[-2,2]^m}$ is a $C^1$ injective immersion of a compact convex set, hence $|\kappa_i(a)-\kappa_i(b)|_{\mathbb R^K}\ge c|a-b|$ (near the diagonal by the lower
bound on $D\kappa_i$ and uniform continuity of $D\kappa_i$; away from it by compactness and injectivity). (c) The points $a\in[-\frac12,\frac12]^m$ with $d_X(\kappa_i(a),x)\le\rho$ are
pairwise within $2\rho/\lambda_*$ by (b), so they lie in a ball of radius $2\rho/\lambda_*$, whose image has volume $\le\lambda_+^m\omega_m(2\rho/\lambda_*)^m$; sum over $i$. Lower bound:
$x=\kappa_i(a)$ with $a\in[-\frac12,\frac12]^m$; $\kappa_i(B(a,\rho/\lambda_+))\subset\{d_X(\cdot,x)<\rho\}$ by (a), and has volume $\ge\lambda_-^m\omega_m(\rho/\lambda_+)^m$. $\square$

**Normalised frames and chart fields.** For $v\in[-2,2]^m$ let $H_{i,v}(z):=\psi_i(v)+2\sum_l\partial_{z_l}\psi_i(v)(z_l-v_l)$ (holomorphic, affine). From $\psi_i(\bar z)=\psi_i(z)$,
$\partial_{z_l}\psi_i(v)=\partial_{\bar z_l}\psi_i(v)=\overline{\partial_{z_l}\psi_i(v)}$ for real $v$, so the coefficients are real, and $\operatorname{Re}H_{i,v}$ is the first-order Taylor polynomial of $\psi_i$
at $v$. Hence $\psi_{i,v}:=\psi_i-\operatorname{Re}H_{i,v}$ has the Hessian of $\psi_i$ and vanishes to second order at $v$: for $z\in\bar T$ with $|z-v|\le1$,
$$|\psi_{i,v}(z)|\le\tfrac\Lambda2|z-v|^2,\qquad|\nabla\psi_{i,v}(z)|\le\Lambda|z-v|.\tag{3.1}$$
Write $s_d=F_i\cdot E_i^{\otimes d}$ on $W_i$ ($F_i$ holomorphic on $T_4$, real on $(-4,4)^m$, $F_i(\bar z)=\overline{F_i(z)}$) and define the **chart field**
$$P_{i,v}(w):=d^{-m/2}F_i(v+w/\sqrt d)\,e^{-dH_{i,v}(v+w/\sqrt d)/2},\qquad w\in\mathbb C^m,\ |w|\le\sqrt d.\tag{3.2}$$
$P_{i,v}$ is a centred Gaussian holomorphic function, real on $\mathbb R^m$, with $P_{i,v}(\bar w)=\overline{P_{i,v}(w)}$; its **centre** is $c=\kappa_i(v)\in\mathbb RX$. The atlas-chart field of
[KoL] is $f^{[i]}(u)=d^{-m/2}h^d(s_d,\varepsilon_i^{\otimes d})(\kappa_i(u/\sqrt d))$, $u\in\sqrt d(-4,4)^m$, with the real unit frame $\varepsilon_i=E_i/|E_i|_h$ on $W_i\cap\mathbb RX$; since
$h^d(F_iE_i^d,E_i^d/|E_i|^d)=F_i|E_i|^d=F_ie^{-d\psi_i/2}$,
$$f^{[i]}(\sqrt dv+y)=\varrho_{i,v}(y)\,P_{i,v}(y),\quad\varrho_{i,v}(y):=e^{-d\psi_{i,v}(v+y/\sqrt d)/2},\quad y\in\mathbb R^m,\ |y|\le\sqrt d,\tag{3.3}$$
and by (3.1): $e^{-\Lambda|y|^2/4}\le\varrho_{i,v}(y)\le e^{\Lambda|y|^2/4}$, $|\nabla\varrho_{i,v}(y)|\le\frac\Lambda2|y|\varrho_{i,v}(y)$. In particular $Z(f^{[i]}(\sqrt dv+\cdot))=Z(P_{i,v})\cap\mathbb R^m$ near 0, and
$f^{[i]}(\sqrt dv)=P_{i,v}(0)$. For a set $E\subset\mathbb R^m$ we write $N(P_{i,v};E)$ for the number of components of $Z(f^{[i]}(\sqrt dv+\cdot))$ contained in $E$.
The **[KoL] atlas hypotheses** ($\kappa_i$ smooth embeddings of $(-3,3)^m$, $\mathbb RX=\bigcup\kappa_i((-1,1)^m)$, real unit sections $\varepsilon_i$ over $\kappa_i((-3,3)^m)$) hold, so all
[KoL] results quoted in §2 apply to $f^{[i]}$.

**Cells.** Fix $s\ge16$. For $i\le I$ put $D_i:=\kappa_i([-\frac12,\frac12]^m)\setminus\bigcup_{i'<i}\kappa_{i'}((-\frac12,\frac12)^m)$ (compact; $\mathbb RX=\bigsqcup_iD_i$) and $K_i:=\kappa_i^{-1}(D_i)\subset[-\frac12,\frac12]^m$.
Cubes $Q_{i,k}:=s(k+[0,1]^m)$, $k\in\mathbb Z^m$; the cell index set is
$$J:=\{(i,k):Q_{i,k}\cap\sqrt dK_i\ne\varnothing\}=J_{\rm int}\sqcup J_\partial,\qquad J_{\rm int}:=\{(i,k):Q_{i,k}\subset\sqrt d\operatorname{int}K_i\}.$$
For $j=(i,k)\in J$: $C_j=\kappa_i(Q_j/\sqrt d)$, $\operatorname{int}C_j=\kappa_i(\operatorname{int}Q_j/\sqrt d)$ (open in $\mathbb RX$; $\partial C_j=\kappa_i(\partial Q_j/\sqrt d)$), $u_j$ = centre of $Q_j$, $v_j=u_j/\sqrt d$,
$K_j:=Q_j-u_j=[-\frac s2,\frac s2]^m$, $f_j:=f^{[i]}(u_j+\cdot)$, $\psi_j(y):=\kappa_i((u_j+y)/\sqrt d)$, $R_s:=\sqrt ms/2+3$ (so $K_j^{+3}\subset\bar B(0,R_s)$). For $d\ge d_{\rm cell}(s):=(4\sqrt m(s+R_s))^2$:
$v_j\in[-\frac34,\frac34]^m$ and $u_j+K_j^{+3}\subset\sqrt d[-1,1]^m$. The **seams** are $\Sigma_i:=\kappa_i(\partial[-\frac12,\frac12]^m)$.

**Lemma 3.3 (cell bookkeeping) [proved].** For $d\ge d_{\rm cell}(s)$:
(a) the sets $\operatorname{int}C_j$, $j\in J_{\rm int}$, are pairwise disjoint; (b) $\operatorname{vol}(C_j)\in[v_{\min},v_{\max}]d^{-m/2}$ with $v_{\min}=\lambda_-^ms^m$, $v_{\max}=\lambda_+^ms^m$;
(c) $\operatorname{diam}_{d_{\mathbb RX}}C_j\le\lambda_+\sqrt m\,s/\sqrt d$; (d) for $x\in\mathbb RX$, $t\ge0$: $\#\{j\in J:d_X(C_j,x)\le t/\sqrt d\}\le A_1(t/s+\lambda_+\sqrt m)^m$ and
$\#\{k\in J:d_X(C_j,C_k)\le t/\sqrt d\}\le A_1(t/s+2\lambda_+\sqrt m)^m$, $A_1:=IA_0\lambda_-^{-m}$; (e) $|J_\partial|\le C_{\rm at}(\sqrt d/s)^{m-1}$ and
$\frac{\operatorname{vol}(\mathbb RX)}{2v_{\max}}d^{m/2}\le|J_{\rm int}|\le|J|\le\frac{2\operatorname{vol}(\mathbb RX)}{v_{\min}}d^{m/2}$ for $d\ge d_\partial(s)$; in particular $v_{\min}|J|\le2V_d$ and $|J_\partial|\le C_{\rm at}'\,(s/\sqrt d)\,|J|$.
*Proof.* (a) Different $k$ in one chart: disjoint interiors. Charts $i\ne i'$: $C_j\subset D_i$ for $j\in J_{\rm int}$ of chart $i$ (as $Q_j\subset\sqrt dK_i$), and the $D_i$ are disjoint.
(b), (c): singular values of $D\kappa_i$ and Lemma 3.2(a). (d) A cell with $d_X(C_j,x)\le t/\sqrt d$ lies in $\{d_X(\cdot,x)\le(t+\lambda_+\sqrt ms)/\sqrt d\}$ (by (c)), whose volume is
$\le A_0(t+\lambda_+\sqrt ms)^md^{-m/2}$ (Lemma 3.2(c)); in one chart the cells have disjoint interiors and volume $\ge v_{\min}d^{-m/2}$; sum over the $I$ charts. Second
claim: replace $x$ by a point of $C_j$ and $t$ by $t+\lambda_+\sqrt ms$. (e) A cube of $J_\partial$ meets $\sqrt d\,\partial K_i$, and $\partial K_i\subset\partial[-\frac12,\frac12]^m\cup\bigcup_{i'<i}\phi_{ii'}(F_{ii'})$,
$F_{ii'}:=\partial[-\frac12,\frac12]^m\cap\kappa_{i'}^{-1}(\kappa_i([-\frac12,\frac12]^m))$ (compact), $\phi_{ii'}=\kappa_i^{-1}\circ\kappa_{i'}$ (smooth near $F_{ii'}$, hence Lipschitz on it, say with
constant $\Lambda_{\rm tr}$). Covering $\partial[-\frac12,\frac12]^m$ by $\le2m(\sqrt d/s+1)^{m-1}$ cubes of side $s/\sqrt d$, each piece of $\partial K_i$ is covered by $\le I\cdot2m(\sqrt d/s+1)^{m-1}$ sets of
diameter $\le\Lambda_{\rm tr}\sqrt m\,s/\sqrt d$, each meeting $\le(\Lambda_{\rm tr}\sqrt m+2)^m$ cubes $Q_{i,k}/\sqrt d$. Lower bound on $|J_{\rm int}|$: the cells of $J_{\rm int}$ cover $\mathbb RX$ up to the
$\kappa_i$-images of the $\sqrt m s/\sqrt d$-neighbourhoods of $\partial K_i$, whose volume is $O(s/\sqrt d)$ by the same covering; with (b). Upper bound: $|J|\le|J_{\rm int}|+|J_\partial|$ and
$v_{\min}|J_{\rm int}|d^{-m/2}\le\operatorname{vol}(\mathbb RX)$ by (a), (b). $\square$

**Lemma 3.4 (a.s. regularity on slices) [proved; the argument of [KoL] Lemma 10.3′(a)].** Let $d\ge d_1$, $i\le I$, $\Pi\subset\mathbb R^m$ an affine plane of dimension
$k\in\{1,\dots,m\}$, $U=\Pi\cap\sqrt d(-4,4)^m$. A.s. $0$ is a regular value of $f^{[i]}|_U$. Consequently, a.s. simultaneously for all countably many planes used
below, $\nabla_\Pi P_{i,v}\ne0$ on $Z(P_{i,v})\cap(\Pi-\sqrt dv)$ near 0, and $f^{[i]}$ vanishes at none of countably many prescribed points.
*Proof.* $f^{[i]}(y)=\sum_j\xi_j\varphi_j(y)$ with smooth $\varphi_j(y)=d^{-m/2}h^d(S_j,\varepsilon_i^d)(\kappa_i(y/\sqrt d))$, and $\sum_j\varphi_j(y)^2=\operatorname{Var}f^{[i]}(y)\ge\frac12$ (§2). So
$\Phi(\xi,y)=\sum_j\xi_j\varphi_j(y)$ on $\mathbb R^{n_d}\times U$ has $\partial_\xi\Phi\ne0$ everywhere; 0 is a regular value of Φ, and by the parametric transversality theorem, for
Lebesgue-a.e. ξ, 0 is a regular value of $\Phi(\xi,\cdot)$. The law of ξ is absolutely continuous. At a zero, $\nabla P=\nabla f^{[i]}/\varrho$ by (3.3). Points: $\operatorname{Var}f^{[i]}(y)>0$. $\square$

## 4. Lemma K\_X: the complexified kernel in normalised real charts [proved; new]

> **Lemma K\_X.** Let $i,i'\le I$, $v,v'\in[-2,2]^m$, $c=\kappa_i(v)$, $c'=\kappa_{i'}(v')$, $\rho\ge0$, $d\ge d_K(\rho):=\max(p_0,\rho^2)$, and $w,w'\in\mathbb C^m$ with $|w|,|w'|\le\rho$. Then
> $$\max\bigl(|\mathbb E\,P_{i,v}(w)\overline{P_{i',v'}(w')}|,\ |\mathbb E\,P_{i,v}(w)P_{i',v'}(w')|\bigr)\le C_K\,e^{\Lambda\rho^2}\,e^{-c_0\sqrt d\,d_X(c,c')},$$
> with $c_0=\boldsymbol c/\sqrt\pi$ from (K1) and $C_K=C_{\rm MM}e^{2(c_0\Lambda_Z)^2/\Lambda}$, independent of $i,i',v,v',w,w',d$.

*Proof.* Put $z=v+w/\sqrt d$, $z'=v'+w'/\sqrt d$; $z,z'\in\bar T$ since $|w|/\sqrt d\le1$. Let $x=Z_i^{-1}(z)$, $x'=Z_{i'}^{-1}(z')$ — points of $X$, in general not of $\mathbb RX$.
Write $S_j=F_{i,j}E_i^d$ on $W_i$. By (3.2) and $\mathbb E\xi_j\xi_l=\delta_{jl}$,
$$\mathbb E\,P_{i,v}(w)\overline{P_{i',v'}(w')}=d^{-m}e^{-dH_{i,v}(z)/2}\,\overline{e^{-dH_{i',v'}(z')/2}}\,\textstyle\sum_jF_{i,j}(z)\overline{F_{i',j}(z')}.$$
On the other hand $P_d(x,x')=\sum_jS_j(x)\otimes S_j(x')^*=\bigl(\sum_jF_{i,j}(z)\overline{F_{i',j}(z')}\bigr)E_i^d(x)\otimes E_{i'}^d(x')^*$, and the norm of $E_i^d(x)\otimes E_{i'}^d(x')^*$ is
$|E_i(x)|_h^d|E_{i'}(x')|_h^d=e^{-d\psi_i(z)/2-d\psi_{i'}(z')/2}$. With $|e^{-dH/2}|=e^{-d\operatorname{Re}H/2}$:
$$|\mathbb E\,P_{i,v}(w)\overline{P_{i',v'}(w')}|=d^{-m}|P_d(x,x')|\,e^{d\psi_{i,v}(z)/2+d\psi_{i',v'}(z')/2}\le C_{\rm MM}\,e^{\Lambda\rho^2/2}\,e^{-c_0\sqrt d\,d_X(x,x')},$$
by (K1) and (3.1) ($d|\psi_{i,v}(z)|\le\frac\Lambda2|w|^2$). Since $d_X(x,c)\le\Lambda_Z|w|/\sqrt d$ and likewise for $x'$, $d_X(x,x')\ge d_X(c,c')-2\Lambda_Z\rho/\sqrt d$, and
$2c_0\Lambda_Z\rho\le\frac\Lambda2\rho^2+2(c_0\Lambda_Z)^2/\Lambda$. This gives the bound for the covariance. For the pseudo-covariance use $P_{i',v'}(w')=\overline{P_{i',v'}(\bar w')}$ and
$|\bar w'|=|w'|$. $\square$

*Remarks.* (1) Only (K1) with $k=0$ is used; no near-diagonal expansion enters Lemma K\_X. (2) The normalisation $H_{i,v}$ is what makes the bound
uniform: with an arbitrary holomorphic frame the factor $e^{d\psi(z)/2}$ is $e^{O(\sqrt d|w|)}$, not $e^{O(|w|^2)}$. (3) Compared with [KU] Lemma K: the factor
$e^{6\rho^2}e^{-n\delta^2/8}$ becomes $e^{\Lambda\rho^2}e^{-c_0\sqrt d\,d_X}$; Gaussian decay at the scale $n^{-1/2}$ becomes exponential decay at the scale $d^{-1/2}$.

## 5. Lemma N\_X and the uses of off-diagonal decay [proved; new]

**(5.1)\_X Packing.** If $c_1,\dots,c_N\in\mathbb RX$ have pairwise $d_X(c_k,c_l)\ge2/\sqrt d$ and $d\ge\lambda_+^{-2}$, then for all $x\in\mathbb RX$, $t\ge0$:
$\#\{k:d_X(c_k,x)\le t/\sqrt d\}\le A_p(1+t)^m$, $A_p:=A_0\omega_m^{-1}(\lambda_+/\lambda_-)^m$.
*Proof.* The sets $\{y\in\mathbb RX:d_X(y,c_k)<1/\sqrt d\}$ are disjoint, have volume $\ge\omega_m(\lambda_-/\lambda_+)^md^{-m/2}$ and lie in $\{d_X(\cdot,x)\le(t+1)/\sqrt d\}$ for the
counted $k$ (Lemma 3.2(c)). $\square$

**(5.2)\_X Exponential sums.** Under the hypotheses of (5.1)\_X, if moreover $d_X(c_k,c_l)\ge D/\sqrt d$ ($D\ge2$) for $k\ne l$, then
$\max_k\sum_{l\ne k}e^{-c_0\sqrt d\,d_X(c_k,c_l)}\le\varepsilon_X(D):=\sum_{t\ge\lfloor D\rfloor}A_p(2+t)^me^{-c_0t}$, and $\varepsilon_X(D)\to0$ as $D\to\infty$.
*Proof.* Group $l$ by $t=\lfloor\sqrt d\,d_X(c_k,c_l)\rfloor\ge\lfloor D\rfloor$ and use (5.1)\_X with $t+1$. $\square$

Let $D(0,\rho)\subset\mathbb C^m$ be the closed polydisc of polyradius $(\rho,\dots,\rho)$ and $\Psi^*_{i,v}(\rho):=\max_{D(0,\rho)}|P_{i,v}|$.

> **Lemma N\_X.** Let $\rho\ge1$. Put $d_{N1}(\rho):=\max(p_0,m(\rho+1)^2,\lambda_+^{-2})$,
> $m_*(\rho)^2:=(\rho+1)^{2m}C_Ke^{\Lambda m(\rho+1)^2}$, $\sigma_N(\rho)^2:=C_Ke^{\Lambda m\rho^2}(1+\varepsilon_X(2))$.
> **(N1)** For $d\ge d_{N1}(\rho)$ and all $i$, $v\in[-2,2]^m$: $\mathbb E\,\Psi^*_{i,v}(\rho)^2\le m_*(\rho)^2$.
> **(N2)** For $d\ge d_{N1}(\rho)$, charts $(i_j,v_j)_{j\in S}$ ($v_j\in[-2,2]^m$) with centres pairwise $d_X\ge2/\sqrt d$, and $t_j\ge2m_*(\rho)$:
> $\mathbb P(\bigcap_S\{\Psi^*_j(\rho)>t_j\})\le\prod_Se^{-t_j^2/(8\sigma_N(\rho)^2)}$.
> **(N3)** There are $D_N(\rho)\ge2$, $d_N(\rho)$ and $\lambda_1(\rho)>0$ such that for $d\ge d_N(\rho)$, charts $(i_j,v_j)_{j\in S}$ with $v_j\in[-\frac34,\frac34]^m$ and centres pairwise
> $d_X\ge D_N/\sqrt d$, and real $y_j\in\bar B(0,\rho)$: the Gaussian vector $(P_j(y_j),\nabla P_j(y_j))_{j\in S}\in\mathbb R^{(m+1)|S|}$ has covariance with smallest eigenvalue
> $\ge\lambda_1/2$, hence density $\le(\pi\lambda_1)^{-(m+1)|S|/2}$.

*Proof.* (N1) For $w\in D(0,\rho)$ the closed unit polydisc $D(w,1)\subset D(0,\rho+1)\subset\{|w'|\le\sqrt m(\rho+1)\le\sqrt d\}$, where $P=P_{i,v}$ is holomorphic; $|P|^2$ is
plurisubharmonic, so $|P(w)|^2\le\pi^{-m}\int_{D(0,\rho+1)}|P|^2d\lambda$. Take the supremum over $w$, then expectations, and use Lemma K\_X ($c=c'$, radius $\sqrt m(\rho+1)$):
$\mathbb E\Psi^{*2}\le\pi^{-m}(\pi(\rho+1)^2)^mC_Ke^{\Lambda m(\rho+1)^2}$.
(N2) As [KU] Lemma N (N2): $(\sum_S\Psi^{*2}_j)^{1/2}$ is the supremum of the centred Gaussian process $Y=\sum_j\beta_j\operatorname{Re}(e^{i\phi_j}P_j(w_j))$ over $\beta$ in the unit sphere,
phases $\phi_j$ and $w_j\in D(0,\rho)$ (a countable dense set suffices). Its mean supremum is $\le(\sum_j\mathbb E\Psi_j^{*2})^{1/2}\le m_*\sqrt{|S|}\le\frac12|t|$ ($|t|^2=\sum t_j^2$). Its
variance is $\le\sum_{j,k}|\beta_j||\beta_k|\sup|\operatorname{Cov}|$, and $|\operatorname{Cov}(\operatorname{Re}a,\operatorname{Re}b)|\le\max(|\mathbb Ea\bar b|,|\mathbb Eab|)\le C_Ke^{\Lambda m\rho^2}e^{-c_0\sqrt d\,d_X(c_j,c_k)}$ (Lemma K\_X, $|w_j|\le\sqrt m\rho$);
by Schur's test and (5.2)\_X ($D=2$) the variance is $\le\sigma_N^2$. Borell–TIS: $\mathbb P\{\sup Y\ge|t|\}\le e^{-(|t|/2)^2/(2\sigma_N^2)}=\prod_je^{-t_j^2/(8\sigma_N^2)}$.
(N3) *Diagonal blocks.* With $u=\sqrt dv_j+y_j\in\sqrt d[-1,1]^m$ (for $d\ge(4\rho)^2$), (3.3) gives $(P,\nabla P)(y)=\Lambda_y(f^{[i]}(u),\nabla f^{[i]}(u))$ with
$\Lambda_y^{-1}=\begin{pmatrix}\varrho&0\\\nabla\varrho&\varrho I\end{pmatrix}$, $\|\Lambda_y^{-1}\|\le\varrho+|\nabla\varrho|\le e^{\Lambda\rho^2/4}(1+\Lambda\rho)$. By [KoL] Corollary 8.2′ (§2),
$\operatorname{Cov}(f^{[i]}(u),\nabla f^{[i]}(u))\ge\frac12\lambda_-^2I$ for $d\ge d_1$; hence the block is $\ge\lambda_1(\rho):=\frac12\lambda_-^2e^{-\Lambda\rho^2/2}(1+\Lambda\rho)^{-2}$.
*Off-diagonal blocks.* Writing $P_j=\sum_l\xi_la_l$, $P_k=\sum_l\xi_lb_l$ (finite sums, $a_l,b_l$ holomorphic), $G(w,w'):=\mathbb E\,P_j(w)P_k(w')=\sum_la_l(w)b_l(w')$ is
holomorphic in $(w,w')$ on $D(y_j,1)\times D(y_k,1)$, and $|G|\le C_Ke^{\Lambda(\rho+\sqrt m)^2}e^{-c_0\sqrt d\,d_X(c_j,c_k)}$ there (Lemma K\_X with radius $\rho+\sqrt m$, $d\ge(\rho+\sqrt m)^2$). Cauchy's
estimates on unit polydiscs bound $|\partial^a_w\partial^b_{w'}G(y_j,y_k)|$ ($|a|,|b|\le1$) by the same quantity; for real points these are the entries of the
$(m+1)\times(m+1)$ block $\operatorname{Cov}((P_j,\nabla P_j)(y_j),(P_k,\nabla P_k)(y_k))$. Schur's test and (5.2)\_X bound the off-diagonal part in operator norm by
$(m+1)C_Ke^{\Lambda(\rho+\sqrt m)^2}\varepsilon_X(D)\le\lambda_1/2$ once $D\ge D_N(\rho)$. Weyl's inequality gives the eigenvalue bound, and the density bound follows.
$d_N(\rho):=\max(d_1,d_{N1}(\rho+\sqrt m),(4\rho)^2)$. $\square$

**Remark 5.3\_X (near-critical points transfer).** If $|y|\le\rho$, $|f^{[i]}(\sqrt dv+y)|\le\mu$ and $|\nabla f^{[i]}(\sqrt dv+y)|\le\mu$, then by (3.3)
$|P_{i,v}(y)|\le e^{\Lambda\rho^2/4}\mu$ and $|\nabla P_{i,v}(y)|\le e^{\Lambda\rho^2/4}(1+\frac\Lambda2\rho)\mu$. So $\mathrm{Crit}_\mu(f^{[i]}(\sqrt dv+\cdot);E)\subset\mathrm{Crit}_{\kappa(\rho)\mu}(P_{i,v};E)$ for
$E\subset\bar B(0,\rho)$, $\kappa(\rho):=e^{\Lambda\rho^2/4}(1+\Lambda\rho)$. ($\mathrm{Crit}_\mu(u;E)=\{x\in E:|u(x)|\le\mu,|\nabla u(x)|\le\mu\}$.)

**5.4 What replaced rotation invariance.** [KU] used $O(m+1)$-invariance in three places: the law of $P_{c,O}$ is the same for all charts ((N1)); the
diagonal blocks of (N3); the one-cell estimates of [KU] §8. Here these are replaced, respectively, by Lemma K\_X on the diagonal ($c=c'$), by [KoL]
Corollary 8.2′ with the frame change (3.3), and by [KoL] §§7′–10′ (uniform in the base point because DLM06 Theorem 4.18′ is).

**5.5 Every use of the off-diagonal decay in [KU], and how it is handled here.**

| # | Use in [KU] | What it needs | Here |
|---|---|---|---|
| 1 | Lemma K itself | $|\operatorname{Cov}|\le C(\rho)\,\phi(\sqrt n\delta)$ with $\sum_t(1+t)^{m+1}\phi(t)<\infty$ | Lemma K\_X, $\phi(t)=e^{-c_0t}$ |
| 2 | (5.1) packing (projective angle, sphere volumes) | polynomial growth of separated points | (5.1)\_X (chart volumes, Lemma 3.2) |
| 3 | (5.2) $\varepsilon_m(D)=\sum_{t\ge D}A(2+t)^me^{-t^2/8}\to0$ | summability and tail $\to0$ | (5.2)\_X, $\varepsilon_X(D)\to0$ |
| 4 | (N2) variance proxy $\sigma_N^2$ (Schur) | row sums bounded | via (5.2)\_X, $D=2$ |
| 5 | (N3) off-diagonal blocks small (Schur + Weyl) | row sums $\to0$ as separation $D\to\infty$ | via (5.2)\_X |
| 6 | Proposition E\_K, first factor: $\sigma_E^2=\sup_e\sum_{e'}e^{6}e^{-\delta^2n/8}$ over an admissible family | row sums with weights $(2+t)^{m+1}$ | §6: $C_Ke^{\Lambda}\sum_tA(2+t)^{m+1}e^{-c_0t}$ |
| 7 | Proposition E\_K, second factor: $\cos^n\delta\le e^{-n\delta^2/2}$, $D_E$ with row sums $\le\frac12$ | row sums $\to0$ | §6: Lemma K\_X ($\rho=0$), $D_E$ with row sums $\le\frac14$ |
| 8 | Proposition J\_K, J\_K^mix (through (N2), (N3)) | as 4, 5 | §7, §13 |
| 9 | Lemma 9.7 (through Remark 5.3, (N2), (N3)) | as 4, 5 | §9 |
| 10 | Lemma 9.8, $B_3$: [KL] Lemma 7.4 $|\mathbb EG_rG_r|\le3e^{-n\delta^2/(2\pi^2)}$, $\sigma_H^2$ row sums | row sums bounded uniformly in $s$, $r$ | [KoL] Lemma 7.4: $C_Ge^{-c_G\sqrt d\,d_X}$; §9 |
| 11 | Lemma 9.8, $B_1$, and (E2): finite range of $F_r$ | exact independence (no decay) | [KoL] Lemma 6.1(e) |
| 12 | §8 one-cell: $\operatorname{Var}\partial^\beta G_r\le C_me^{-r^2/32}$ (decay in $r$, not off-diagonal) | $\to0$ as $r\to\infty$ | [KoL] Lemma 7.2: $C_Ae^{-cr}$ |
| 13 | §11 (iii), §12.7 (E1$_k$), §12.8 (iii′): Proposition E\_K for other admissible families | as 6, 7 | §§11, 13 |

There is no other use: the remaining steps of [KU] are deterministic (Lemma T, T\_k, H, H\_a, the stability lemma, the decomposition), one-cell, or use only
the finite range of $F_r$. In each use the decay is summed against a polynomial count of $d^{-1/2}$-separated points, so any decay with
$\sum_t(1+t)^{m+1}\phi(t)<\infty$ suffices, and the sums are uniform in $d$. Where [KU] needs "row sums $\to0$" (uses 5, 7), the separation $D$ is a constant
chosen once; the Gaussian decay never entered through its rate.

## 6. Proposition E\_X: joint exponential moments of zeros on short chart arcs [proved; [KU] Proposition E\_K with Lemma K\_X]

An **arc** is a quadruple $e=(i_e,v_e,b_e,\ell_e)$ with $v_e\in[-1,1]^m$, $b_e\in\mathbb R^m$ a unit vector, $0<\ell_e\le1$; its point set is
$\kappa_{i_e}(\{v_e+\tau b_e/\sqrt d:|\tau|\le\ell_e/2\})\subset\mathbb RX$, its centre $c_e=\kappa_{i_e}(v_e)$, and $\#(Z_d\cap e)$ is the number of $\tau\in[-\frac{\ell_e}2,\frac{\ell_e}2]$ with
$s_d(\kappa_{i_e}(v_e+\tau b_e/\sqrt d))=0$. A finite indexed family $\mathcal E$ (repetitions allowed) is **$A$-admissible** if $\#\{e\in\mathcal E:d_X(c_e,x)\le t/\sqrt d\}\le A(1+t)^{m+1}$
for all $x\in\mathbb RX$, $t\ge0$. Sub-families of $A$-admissible families are $A$-admissible.

> **Proposition E\_X.** For $A\ge1$ there are $\theta_{\rm E}(A)>0$, $C_{\rm E}(A)\ge1$ such that for $d\ge d_{\rm E}:=\max(d_1,d_{N1}(2))$ and every $A$-admissible $\mathcal E$:
> $$\mathbb E\exp\Big(\theta_{\rm E}\sum_{e\in\mathcal E}\#(Z_d\cap e)\Big)\le C_{\rm E}^{|\mathcal E|}.$$
> In particular $\mathbb E\#(Z_d\cap e)\le C_0:=\log C_{\rm E}(1)/\theta_{\rm E}(1)$ for every arc.

*Proof.* Let $N=|\mathcal E|$ and $\phi_e(\zeta):=P_{i_e,v_e}(\zeta b_e)$, $\zeta\in\mathbb C$, $|\zeta|\le\sqrt d$ (holomorphic). By (3.3), the zeros counted by $\#(Z_d\cap e)$ are the real zeros of
$\phi_e$ in $[-\frac12,\frac12]$ ($\varrho>0$). $\phi_e(0)=f^{[i_e]}(\sqrt dv_e)$ has variance $\sigma_e^2\in[\frac12,\frac32]$ (§2), so a.s. $\phi_e(0)\ne0$ for all $e$. Jensen's formula ([CB] (B6),
radius 2) gives a.s. $\#(Z_d\cap e)\le\log_2(\Psi^*_e/|\phi_e(0)|)$, $\Psi^*_e:=\max_{|\zeta|\le2}|\phi_e|$. With $a=\theta/\log2$ and Cauchy–Schwarz,
$\mathbb Ee^{\theta\sum\#(Z_d\cap e)}\le(\mathbb E\prod_e(\Psi^*_e)^{2a})^{1/2}(\mathbb E\prod_e|\phi_e(0)|^{-2a})^{1/2}$.
*First factor.* $\zeta b_e\in D(0,2)$ for $|\zeta|\le2$, so $\Psi^*_e\le\Psi^*_{i_e,v_e}(2)$ and $\mathbb E(\Psi^*_e)^2\le\bar m^2:=m_*(2)^2$ by (N1). $\Phi:=(\sum_e(\Psi^*_e)^2)^{1/2}$ is the supremum of
the countable centred Gaussian family $\sum_e\beta_e\operatorname{Re}(e^{i\varphi_e}\phi_e(\zeta_e))$ (rational $\beta\ge0$, $|\beta|\le1$, rational $|\zeta_e|\le2$ and phases). By Lemma K\_X ($\rho=2$) and Schur,
each member has variance at most
$$\sigma_{\rm E}^2:=C_Ke^{4\Lambda}\sup_e\sum_{e'}e^{-c_0\sqrt d\,d_X(c_e,c_{e'})}\le C_Ke^{4\Lambda}\sum_{t\ge0}A(2+t)^{m+1}e^{-c_0t}<\infty$$
(group $e'$ by $\lfloor\sqrt d\,d_X(c_e,c_{e'})\rfloor=t$, admissibility at $x=c_e$). $\mathbb E\Phi\le\sqrt N\bar m$. With $Y=(\Phi-\mathbb E\Phi)_+$: $\Phi^2/N\le2\bar m^2+2Y^2/N\le2\bar m^2e^{Y^2/(N\bar m^2)}$;
Borell–TIS gives $\mathbb P\{Y>u\}\le e^{-u^2/(2\sigma_{\rm E}^2)}$, hence $\mathbb Ee^{\lambda Y^2}\le2$ for $\lambda\le1/(4\sigma_{\rm E}^2)$; by AM–GM $\prod_e(\Psi^*_e)^{2a}\le(\Phi^2/N)^{aN}$. So for
$a\le\bar m^2/(4\sigma_{\rm E}^2)$ the first expectation is $\le2(2\bar m^2)^{aN}\le A_{\rm E}^N$, $A_{\rm E}:=2(2\bar m^2)^a$.
*Second factor.* Let $D_{\rm E}\ge2$ with $C_K\sum_{t\ge\lfloor D_{\rm E}\rfloor}A(2+t)^{m+1}e^{-c_0t}\le\frac14$. Joining $e\ne e'$ when $d_X(c_e,c_{e'})<D_{\rm E}/\sqrt d$ gives a graph of maximal degree
$<A(1+D_{\rm E})^{m+1}$; greedy colouring gives $P\le A(1+D_{\rm E})^{m+1}$ classes, each $D_{\rm E}$-separated. By Hölder over the classes it suffices to bound
$\mathbb E\prod_{e\in{\rm class}}|\phi_e(0)|^{-2aP}$. In a class, $(\phi_e(0))$ has variances in $[\frac12,\frac32]$ and covariances of modulus $\le C_Ke^{-c_0\sqrt d\,d_X(c_e,c_{e'})}$ (Lemma K\_X, $\rho=0$),
so off-diagonal row sums are $\le\frac14$; by Gershgorin every principal submatrix has $\lambda_{\min}\ge\frac14$, and every sub-vector indexed by $S$ has density $\le(\pi/2)^{-|S|/2}$.
With $|t|^{-b}\le1+|t|^{-b}1_{|t|<1}$, $b=2aP\le\frac12$, and expanding: $\mathbb E\prod_{i\le l}|\phi_{e_i}(0)|^{-b}\le(1+2(\pi/2)^{-1/2}/(1-b))^l\le5^l$. So the second factor is $\le5^N$.
Take $\theta_{\rm E}=\log2\cdot\min(\bar m^2/(4\sigma_{\rm E}^2),1/(4P))$, $C_{\rm E}=2\sqrt{5A_{\rm E}}$. The last claim is Jensen's inequality. $\square$

**Lemma 6.1\_X (the coarse arcs; $m=2$) [proved; new, elementary].** Let $m=2$, $s\ge16$, $d\ge d_{\rm cell}(s)$. Let $\mathcal E_{\rm cell}$ consist of the arcs obtained by
dividing each of the 4 edges of each $Q_j$, $j\in J$, into $\lceil s\rceil$ equal segments (arc $(i,\text{midpoint}/\sqrt d,\text{direction},s/\lceil s\rceil)$), and $\mathcal E_{\rm seam}$ of the arcs
obtained by dividing each of the 4 edges of $\sqrt d[-\frac12,\frac12]^2$, in each chart $i$, into $\lceil\sqrt d\rceil$ equal segments (length $\sqrt d/\lceil\sqrt d\rceil\in[\frac12,1]$).
$\mathcal E_{\rm co}:=\mathcal E_{\rm cell}\sqcup\mathcal E_{\rm seam}$ covers $\bigcup_J\partial C_j\cup\bigcup_i\Sigma_i$; $|\mathcal E_{\rm co}|\le4(s+1)|J|+4I(\sqrt d+1)$; and $\mathcal E_{\rm co}$ is $A_*$-admissible, with $A_*$
depending only on the atlas.
*Proof.* Admissibility. Fix $x$, $t$. (Cells.) An arc of $Q_j$ has $c_e\in C_j$; by Lemma 3.3(d), at most $A_1(t+\lambda_+\sqrt2)^2\le A_1(1+\lambda_+\sqrt2)^2(1+t)^2$ cells contribute arcs with
$d_X(c_e,x)\le t/\sqrt d$. On one edge of one cell, the rescaled chart midpoints are on a line at spacing $s/\lceil s\rceil\ge\frac{16}{17}$; those with $d_X(c_e,x)\le t/\sqrt d$ are pairwise
within $2t/\lambda_*$ in rescaled chart coordinates (Lemma 3.2(b)), so there are $\le\frac{17}{16}\cdot\frac{2t}{\lambda_*}+1$ of them. (Seams.) Per chart and edge, spacing $\ge\frac12$, so
$\le\frac{4t}{\lambda_*}+1$ midpoints. Total $\le4A_1(1+\lambda_+\sqrt2)^2(1+t)^2(\frac{3t}{\lambda_*}+1)+4I(\frac{4t}{\lambda_*}+1)\le A_*(1+t)^3$. $\square$

## 7. Proposition J\_X: joint stretched-exponential tails of box counts ($m=2$) [proved; [KU] Proposition J\_K with Lemma N\_X]

> **Proposition J\_X.** Let $m=2$, $R\ge1$. There are $D_J(R)$, $C_J(R)$, $d_J(R)$ such that, with $c_J=(\log2)/32$: for $d\ge d_J$, every finite family of charts
> $(i_j,v_j)_{j\in S}$ with $v_j\in[-\frac34,\frac34]^2$ and centres pairwise $d_X\ge D_J/\sqrt d$, all compact convex $E_j\subset\bar B(0,R)\subset\mathbb R^2$ and all integers $k_j\ge1$,
> $$\mathbb P\{N(P_j;E_j)\ge k_j\ \forall j\in S\}\le\prod_{j\in S}C_Je^{-c_J\sqrt{k_j}},\qquad P_j=P_{i_j,v_j}.$$
> One chart: $\mathbb EN(P_{i,v};E)\le C_1(R):=\sum_{k\ge1}C_Je^{-c_J\sqrt k}$.

*Proof.* The proof of [KU] Proposition J\_K, Steps 0–4, with these changes. *A.s. regularity:* by [KoL] Lemma 10.3′(a) (or Lemma 3.4, $k=m$), a.s. $\nabla P_j\ne0$ on
$Z(P_j)\cap\bar B(0,R+2)$. Put $\rho_J=2R+3$, $\Psi^*_j=\Psi^*_{i_j,v_j}(\rho_J)$; $P_j$ is holomorphic on $\{|w|<\sqrt d\}\supset D(0,\rho_J)$ for $d>2\rho_J^2$.
*Step 1.* $P_j$ is not a polynomial, but it is holomorphic on a neighbourhood of the closed polydisc $D(0,2R)$, so its Taylor series at 0 converges to it absolutely
on $[-R,R]^2$, and Cauchy's estimates $|\partial^\alpha P_j(0)|\le\alpha!\,\Psi^*_j(2R)^{-|\alpha|}$ give, exactly as in [KU],
$|P_j(x)-T_{d_j}(x)|\le\Psi^*_j\sum_{k\ge d_j}(k+1)2^{-k}=2(d_j+2)2^{-d_j}\Psi^*_j=:\tau_j$ on $[-R,R]^2$. [CB] Lemma T(ii) (applied to $u=P_j|_{\mathbb R^2}$ on a neighbourhood of $E_j$, with
$\nabla u\ne0$ on $Z(u)$) gives the local extremum $x\in E_j$ with $0<|P_j(x)|\le4(d_j+2)2^{-d_j}\Psi^*_j$, a.s. on $\{N(P_j;E_j)\ge k_j\}$.
*Step 2* is unchanged (Cauchy on unit polydiscs inside $D(0,\rho_J)$, [CB] Lemma C). *Step 3:* (α) from (N2) with $\rho=\rho_J$ (needs $t_j\ge2m_*(\rho_J)$, true for $k_j\ge k_0(R)$,
and separation $\ge2/\sqrt d$); (γ) from (N3) with $\rho=R+1$ ($v_j\in[-\frac34,\frac34]^2$, separation $D_N(R+1)$), density $\le(\pi\lambda_1)^{-3|G|/2}$, $\lambda_1=\lambda_1(R+1)$, and
$g_j=64(R+2)^2(\pi\lambda_1)^{-3/2}\eta_jK_j^2=C(R)(d_j+2)2^{-d_j/4}$. *Step 4* unchanged. $D_J:=\max(2,D_N(R+1))$, $d_J:=\max(d_N(R+1),d_{N1}(\rho_J),2\rho_J^2+1)$. $\square$

## 8. One-cell estimates [proved; [KoL] §§7′–10′]

For $j\in J$ and $d\ge d_{\rm cell}(s)$, $u_j+K_j^{+3}\subset\sqrt d[-1,1]^m$ lies in the closed cube $u_j+[-\frac s2-3,\frac s2+3]^m$ of side $s+6\le2s$. [KoL] Lemma 10.1′ holds for every
closed cube of side $\le s'$ in $\sqrt d[-1,1]^m$ (its last sentence), and the proof of [KoL] Lemma 10.2′ ([KL] Lemma 10.2: tiles of side $\le\mu$, densities from [KoL]
Corollary 8.2′ at the tile centres, [KoL] Lemma 10.1′(c)) uses nothing about $Q_j$ but this. Applied with side $s'=2s$, for $d\ge\max(d_{\rm cell}(s),d_2(r,1))$:
- **(8.1)** $\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}+\mathbb P\{\sup_{K_j^{+2}}|\nabla G_{r,j}|\ge\mu\}\le C'\mu^{-p}(2s)^me^{-cpr/2}$ and $(\mathbb E\sup_{K_j^{+2}}G_{r,j}^2)^{1/2}\le C'(2s)^{1/2}e^{-cr/2}$ ($p=2m$);
- **(8.2)** for every $\varepsilon'>0$ there is $\mu_*(\varepsilon',2s)>0$ with $\mathbb P\{\mathrm{Crit}_\mu(f_j;K_j^{+2})\ne\varnothing\}\le\varepsilon'$ for $\mu\le\mu_*$;
here $f_j=f^{[i]}(u_j+\cdot)$, $F_{r,j}=F^{[i]}(u_j+\cdot)$, $G_{r,j}=G^{[i]}(u_j+\cdot)$, $f_j=F_{r,j}+G_{r,j}$ ([KoL] Lemma 6.1(d)), all $C^3$ a.s.

## 9. The decomposition ($m=2$ where stated) [proved; [KU] §9 with new bookkeeping]

Fix $s\ge16$, $r\ge1$, $\mu\in(0,1]$, $M\in\mathbb N$, $d\ge\max(d_{\rm cell}(s),d_\partial(s),d_2(r,1),d_3)$. As in [KU]:
$$\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})=\varnothing\}\cap\{\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing\}\cap\{\sup_{K_j^{+2}}|G_{r,j}|<\mu\},$$
$$\tilde Y_j=N(F_{r,j};K_j^{+1}),\quad\tilde X_j=\min(\tilde Y_j,M)\,1[\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing],\quad S_j=N(f_j;K_j^{+2}).$$
$\tilde X_j\in[0,M]$ is a random variable ([CB] (B11)) and a function of $F_r|_{\psi_j(K_j^{+2})}$ (through $F^{[i]}$ and the fixed frame $\varepsilon_i$).

**(9.1)\_X Global decomposition ($m=2$).** A.s.
$$N_d\le\sum_{j\in J}N(s_d;\operatorname{int}C_j)+\sum_{e\in\mathcal E_{\rm co}}\#(Z_d\cap e),$$
and the same with $N^{\ge\delta}$ in place of $N$ in the first term and on the left.
*Proof.* Let $B:=\bigcup_i\Sigma_i\cup\bigcup_J\partial C_j$, covered by the arcs of $\mathcal E_{\rm co}$ (Lemma 6.1\_X). Components of $Z_d$ meeting $B$ are disjoint and each contains a point
of $Z_d\cap B$; there are $\le\sum_{\mathcal E_{\rm co}}\#(Z_d\cap e)$ such points (a.s. finite: each $\phi_e$ is a.s. a holomorphic function with $\phi_e(0)\ne0$). Let Γ be a component missing $B$.
Let $i$ be minimal with $\Gamma\cap\kappa_i([-\frac12,\frac12]^m)\ne\varnothing$ ($i$ exists since the $\kappa_i((-\frac12,\frac12)^m)$ cover $\mathbb RX$). As $\Gamma\cap\Sigma_i=\varnothing$, Γ is the disjoint union of the
relatively open sets $\Gamma\cap\kappa_i((-\frac12,\frac12)^m)$ (nonempty) and $\Gamma\setminus\kappa_i([-\frac12,\frac12]^m)$; Γ is connected, so $\Gamma\subset\kappa_i((-\frac12,\frac12)^m)$; by minimality of $i$,
$\Gamma\subset D_i$, i.e. $U:=\sqrt d\kappa_i^{-1}(\Gamma)\subset\sqrt dK_i$, connected. Take $p\in U$ and $k$ with $p\in Q_{i,k}$; then $(i,k)\in J$. Since Γ misses $\partial C_{(i,k)}$, $U$ misses $\partial Q_{i,k}$, so
$p\in\operatorname{int}Q_{i,k}$ and, $U$ being connected, $U\subset\operatorname{int}Q_{i,k}$, i.e. $\Gamma\subset\operatorname{int}C_{(i,k)}$; Γ is then counted in $N(s_d;\operatorname{int}C_{(i,k)})$. Distinct Γ are distinct components. $\square$

*(For $m\ge3$ the boundary term is replaced in §13.)*

**(9.2)\_X Stability, per cell.** $N(s_d;\operatorname{int}C_j)=N(f_j;\operatorname{int}K_j)\le N(f_j;K_j)$ ([KoL] Lemma 8.4′ with $Y=\psi_j$ on $V=\operatorname{int}K_j^{+1}$, $U=\operatorname{int}K_j$), and
$N(f_j;K_j)\le\tilde Y_j\le S_j$ on $\mathrm{Good}_j$; $\tilde Y_j\le S_j$ on $\{\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing,\sup_{K_j^{+2}}|G_{r,j}|<\mu\}$. *Proof:* [KU] (9.2), verbatim ([KL] 9.1 in $\mathbb R^m$).
**(9.3)\_X** $N(f_j;K_j)\le\tilde X_j+(S_j-M)_++M\,1[\mathrm{Good}_j^c]$. *Proof:* [KU] (9.3), verbatim.

**Lemma 9.4\_X (means; $m=2$).** There is $C_{\rm fr}$ (depending only on the atlas) such that for $d\ge d_{\rm fr}(s)$: for $j\in J_{\rm int}$,
$$\mathbb E\tilde X_j\le\mathbb EN(s_d;\operatorname{int}C_j)+4(s+1)C_0+C_{\rm fr}(s+1)+M\,\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\},$$
and $\mathbb E\tilde X_j\le M$ for $j\in J_\partial$.
*Proof.* [KU] Lemma 9.4 with these changes. $\hat C_j:=\psi_j(\operatorname{int}K_j^{+3})$ (open in $\mathbb RX$) and $S_j\le N(f_j;\operatorname{int}K_j^{+3})=N(s_d;\hat C_j)$ ([KoL] Lemma 8.4′). A component
contained in $\hat C_j$ lies in $\operatorname{int}C_j$, or meets $\partial C_j=\psi_j(\partial K_j)$ — covered by the $4\lceil s\rceil$ arcs of $\mathcal E_{\rm cell}$ from $Q_j$, so $\mathbb E\#(Z_d\cap\partial C_j)\le4(s+1)C_0$
(Proposition E\_X) — or lies in $\psi_j(W_j)$, $W_j=\{0<\operatorname{dist}(\cdot,K_j)<3\}$. *Frame:* the closed unit squares $U_l$ ($l\in\mathbb Z^2$) meeting $W_j$ lie in
$N_j=\{\operatorname{dist}(\cdot,\partial K_j)\le3+\sqrt2\}$, which lies between two concentric squares of sides $s\pm2(3+\sqrt2)$, so their number is $\le8(3+\sqrt2)s$; every unit lattice edge meeting
$W_j$ is an edge of one of them. A unit edge σ gives the arc $(i,(u_j+\text{mid}\,\sigma)/\sqrt d,\text{dir}\,\sigma,1)$ (centre in $[-1,1]^m$), so $\mathbb E\#(Z(f_j)\cap\sigma)\le C_0$. For $U_l$ with centre
$u_l$: $N(f_j;\operatorname{int}U_l)\le N(P_{i,(u_j+u_l)/\sqrt d};[-\frac12,\frac12]^2)$, and $(u_j+u_l)/\sqrt d\in[-\frac34,\frac34]^2$ for $d\ge d_{\rm fr}(s)$; its mean is $\le C_1(\sqrt2)$ (Proposition J\_X, one
chart). So $\mathbb EN(f_j;W_j)\le8(3+\sqrt2)s(C_1(\sqrt2)+4C_0)\le C_{\rm fr}(s+1)$. The rest is [KU] Lemma 9.4 verbatim. For $j\in J_\partial$, $\tilde X_j\le M$. $\square$

**(9.5)\_X, (9.6)\_X** are [KU] (9.5), (9.6) verbatim (bad cells $B_1,B_2,B_3$ counted over all $j\in J$).

**Lemma 9.7\_X (joint near-critical points).** Let $\rho\ge1$, $q\in(0,1)$. There are $\mu_c(q,\rho)>0$, $D_c(\rho)\ge2$, $d_c(\rho)$ such that for $d\ge d_c$, $\mu\le\mu_c$, charts
$(i_j,v_j)_{j\in S}$ with $v_j\in[-\frac34,\frac34]^m$ and centres pairwise $d_X\ge D_c/\sqrt d$, and compact $E_j\subset\bar B(0,\rho)$:
$\mathbb P(\bigcap_S\{\mathrm{Crit}_\mu(f^{[i_j]}(\sqrt dv_j+\cdot);E_j)\ne\varnothing\})\le q^{|S|}$.
*Proof.* [KU] Lemma 9.7 verbatim with Remark 5.3\_X ($\kappa(\rho)$), (N2)\_X at $\rho+2$ and (N3)\_X at $\rho+1$ ($\lambda_1$ for $\lambda_0$):
$g=(2(\rho+2)/h)^m(4\mu')^{m+1}(\pi\lambda_1)^{-(m+1)/2}$. $D_c=\max(2,D_N(\rho+1))$, $d_c=\max(d_N(\rho+1),d_{N1}(\rho+2))$. $\square$

**Lemma 9.8\_X (few bad cells).** Let $\bar\delta\in(0,1]$, $\rho=R_s$. Split $J$ into $P_c\le1+A_1(D_c(\rho)/s+2\lambda_+\sqrt m)^m$ classes with $d_X(C_j,C_k)\ge D_c(\rho)/\sqrt d$ inside a class,
and into $P\le1+A_1((4r+4\lambda_+)/s+2\lambda_+\sqrt m)^m$ classes with $d_X(C_j,C_k)>(4r+4\lambda_+)/\sqrt d$ inside a class (Lemma 3.3(d), greedy). Suppose $2\mu\le\mu_c(\bar\delta/(e^2P_c),\rho)$, the right side
of (9.6) is $\le\bar\delta/2$ for all $j$, and $\mu\sqrt{\bar\delta}\ge2m_H$, $m_H:=\max_j(\mathbb E\sup_{K_j^{+2}}G_{r,j}^2)^{1/2}$. Then for $d\ge d_c(\rho)$:
$\mathbb P\{B_1\ge\bar\delta|J|\}\le e^{-\bar\delta^2|J|/(2P)}$, $\mathbb P\{B_2\ge\bar\delta|J|\}\le P_ce^{-\bar\delta|J|/P_c}$, $\mathbb P\{B_3\ge\bar\delta|J|\}\le e^{-\mu^2\bar\delta|J|/(8\sigma_*^2)}$, with
$\sigma_*^2:=C_Ge^{4c_G\lambda_+}\sum_{t\ge0}A_1(t+1+2\lambda_+\sqrt m)^me^{-c_Gt}$ (independent of $s\ge16$, $d$, $r$).
*Proof.* $B_1$: $\psi_j(K_j^{+2})\subset\{d_X(\cdot,C_j)\le2\lambda_+/\sqrt d\}$ (Lemma 3.2(a)), so inside a class of the second kind these sets are $>4r/\sqrt d$ apart and the indicators
(functions of $F_r$ on them; the sets are compact and closures of their interiors, so the derivatives of $F_r$ on them are functions of $F_r$ on them) are
independent ([KoL] Lemma 6.1(e)); means $\le\bar\delta/2$ by (9.6); Hoeffding. $B_2$: Lemma 9.7\_X with $E_j=K_j^{+2}\subset\bar B(0,\rho)$ and centres
$c_j=\kappa_i(v_j)\in C_j$; then [KU] verbatim. $B_3$: [KL] 9.5 for the field $H$ on $\mathcal S_d$ with $E_j=\mathcal S_d|_{\psi_j(K_j^{+2})}$ ($\sup_{E_j}|H|=\sup_{K_j^{+2}}|G_{r,j}|$), threshold μ, fraction $\bar\delta$;
row sums $\sum_k\sup_{E_j\times E_k}|K_H|\le C_G\sum_ke^{-c_G(\sqrt d\,d_X(C_j,C_k)-4\lambda_+)_+}\le\sigma_*^2$ by [KoL] Lemma 7.4 and Lemma 3.3(d) (group by $t=\lfloor\sqrt d\,d_X(C_j,C_k)\rfloor$). $\square$

## 10. Theorem A\_X: the upper tail for $m=2$ at speed $\sqrt d$ [proved]

> **Theorem A\_X.** Let $m=2$. For every $\varepsilon>0$ there are $c>0$, $C<\infty$ such that for all $d\ge1$: $\mathbb P\{N_d>(\nu+\varepsilon)V_d\}\le Ce^{-c\sqrt d}$.

*Proof.* [KU] §10 with the following parameters and changes. Let $0<\varepsilon\le1$, $\eta=\varepsilon/15$. Choose in this order:
- (n1) $d_1(\eta)$ with $\mathbb EN_d\le(\nu+\eta)V_d$ for $d\ge d_1(\eta)$ ([KoL] Corollary A″).
- (s) $s\ge16$ with **(s1)** $10(s+1)\log C_{\rm E}(A_*)\le\theta_{\rm E}(A_*)\eta v_{\min}$ and **(s2)** $4(s+1)C_0+C_{\rm fr}(s+1)\le\eta v_{\min}$, $v_{\min}=\lambda_-^2s^2$ (possible since $v_{\min}/s\to\infty$;
  $A_*$, $C_0$, $C_{\rm fr}$ depend only on the atlas). $R_s=s/\sqrt2+3$, $D_J=D_J(R_s)$, $C_J=C_J(R_s)$, $P_1=1+\lfloor A_1(D_J/s+2\sqrt2\lambda_+)^2\rfloor$.
- (M) $M\ge\max(\eta v_{\min},M_0(C_J,c_J,\eta v_{\min},P_1))$ ([CB] Lemma H); $\bar\delta=\eta v_{\min}/(3M)$.
- (μ) $\mu\in(0,1]$ with $2\mu\le\mu_c(\bar\delta/(e^2P_c),R_s)$ and $2\mu\le\mu_*(\bar\delta/4,2s)$ ((8.2)).
- (r) $r\ge1$ with $C'\mu^{-p}(2s)^2e^{-cpr/2}\le\min(\bar\delta/4,\eta v_{\min}/M)$ and $C'(2s)^{1/2}e^{-cr/2}\le\mu\sqrt{\bar\delta}/2$ ((8.1)); then $P$ as in Lemma 9.8\_X.
- (n0) $d_0\ge\max(d_1(\eta),d_{\rm cell}(s),d_\partial(s),d_{\rm E},d_J(R_s),d_J(\sqrt2),d_c(R_s),d_{\rm fr}(s),d_2(r,1),d_3)$ such that for $d\ge d_0$: $|J|\ge P_1/(\eta v_{\min})$,
  $M|J_\partial|\le\eta v_{\min}|J|$ and $4I(\sqrt d+1)\le(s+1)|J|$ (Lemma 3.3(e): $|J|\asymp d$, $|J_\partial|=O(\sqrt d)$).

Let $d\ge d_0$. *Deterministic step.* By (9.1)\_X–(9.3)\_X,
$$N_d\le\sum_J\tilde X_j+\sum_J(S_j-M)_++M(B_1+B_2+B_3)+\sum_{\mathcal E_{\rm co}}\#(Z_d\cap e).\tag{10.1}$$
*Means.* The sets $\operatorname{int}C_j$, $j\in J_{\rm int}$, are disjoint open subsets of $\mathbb RX$ (Lemma 3.3(a)), so $\sum_{J_{\rm int}}N(s_d;\operatorname{int}C_j)\le N_d$ ([KL] 9.2(b) on $\mathbb RX$). By
Lemma 9.4\_X, (s2), (r), (n0) and (n1): $\sum_J\mathbb E\tilde X_j\le\mathbb EN_d+2\eta v_{\min}|J|+M|J_\partial|\le(\nu+\eta)V_d+3\eta v_{\min}|J|$.
*Six exceptional events* (as in [KU] §10): (E1) $\sum_{\mathcal E_{\rm co}}\#(Z_d\cap e)>\eta v_{\min}|J|$: Proposition E\_X with Lemma 6.1\_X ($|\mathcal E_{\rm co}|\le5(s+1)|J|$) and Chebyshev give
$\le e^{-\theta_{\rm E}\eta v_{\min}|J|/2}$ by (s1). (E2) $\sum_J\tilde X_j\ge\sum_J\mathbb E\tilde X_j+\eta v_{\min}|J|$: independence inside the classes of the second kind of Lemma 9.8\_X, Hoeffding:
$\le e^{-2(\eta v_{\min})^2|J|/(PM^2)}$. (E3) $\sum_J(S_j-M)_+\ge\eta v_{\min}|J|$: colour $J$ into $\le P_1$ classes with $d_X(C_j,C_k)\ge D_J/\sqrt d$ (Lemma 3.3(d)); Proposition J\_X with
$E_j=K_j^{+2}\subset\bar B(0,R_s)$, charts $(i_j,v_j)$, $v_j\in[-\frac34,\frac34]^2$, centres in $C_j$, gives the hypothesis of [CB] Lemma H, which gives $\le P_1\exp(-\frac{c_J}8\sqrt{\eta v_{\min}|J|/P_1})$.
(E4)–(E6) $B_i\ge\bar\delta|J|$: Lemma 9.8\_X: $\le e^{-c|J|}$.
*Conclusion.* Outside (E1)–(E6), by (10.1): $N_d\le(\nu+\eta)V_d+3\eta v_{\min}|J|+\eta v_{\min}|J|+\eta v_{\min}|J|+3M\bar\delta|J|+\eta v_{\min}|J|=(\nu+\eta)V_d+7\eta v_{\min}|J|\le(\nu+15\eta)V_d$,
using $v_{\min}|J|\le2V_d$ (Lemma 3.3(e)). The probability of the union is $\le Ce^{-c\sqrt{|J|}}\le C'e^{-c'\sqrt d}$; the events are measurable. For $d<d_0$ enlarge $C$. $\blacksquare$

*Remark 10.2\_X.* As in [KU]: only (E3) runs at speed $\sqrt{|J|}$; all other events at speed $|J|\asymp d$. The boundary cells and seams cost only
$O(\sqrt d)$ of the $\asymp d$ cells and arcs, and are absorbed deterministically ((n0)).

## 11. Theorem B′\_X: large components for $m=2$ at speed $d$ [proved; [KU] §11]

> **Theorem B′\_X.** Let $m=2$. For every $\varepsilon>0$, $\delta\in(0,1]$ there are $c>0$, $C<\infty$ with $\mathbb P\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}\le Ce^{-cd}$ for all $d\ge1$
> (outer probability). Here ν is the constant of all components.

*Proof.* As Theorem A\_X, with [KU] §11's changes and $h:=\delta/(2\lambda_+)$. (i) (9.1)\_X holds for $N^{\ge\delta}$; and $N^{\ge\delta}(s_d;\operatorname{int}C_j)\le N^{\ge\delta}(f_j;K_j)$, where on the right
components of Euclidean diameter $\ge\delta/\lambda_+=2h$ are counted: by Lemma 3.2(a), $d_{\mathbb RX}(\psi_j(a),\psi_j(b))\le\lambda_+|a-b|/\sqrt d$. (ii) $\mathcal G_j$ = edges of $h\mathbb Z^2$ meeting $K_j^{+2}$
($|\mathcal G_j|\le n_h:=2(2R_s/h+3)^2$), $S^{(\delta)}_j=\sum_{\mathcal G_j}\#(Z(f_j)\cap\sigma)$; a connected set of diameter $\ge2h$ meets an edge; so $N^{\ge\delta}(f_j;K_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M1[\mathrm{Good}_j^c]$
as in [KU] §11(ii). (iii) Each σ gives the arc $(i,(u_j+\text{mid}\,\sigma)/\sqrt d,\text{dir}\,\sigma,h)$ ($h\le\frac12$); its centre is within $3\lambda_+/\sqrt d$ of $C_j$, so (Lemma 3.3(d)) the family
$\mathcal E^{(\delta)}=(\text{arcs of }\mathcal G_j)_{j\in J}$ is $A^{(\delta)}$-admissible with $A^{(\delta)}=25\lambda_+^2A_1n_h$. Then [KU] §11(iii) verbatim, with Proposition E\_X:
$\mathbb P\{\sum_J(S^{(\delta)}_j-M)_+>\eta v_{\min}|J|\}\le e^{-\theta_1\eta v_{\min}|J|/2}$ once $e^{-\theta_1M}C_1'^{\,n_h}\le\theta_1\eta v_{\min}/2$. This replaces (E3); all six probabilities are now
$\le Ce^{-c|J|}\le Ce^{-c'd}$, and outside them $N^{\ge\delta}_d\le(\nu+15\eta)V_d$. $\blacksquare$

## 12. Parts (c) and (d) [proved]

**Lemma 12.1\_X (double cover).** Let $\iota_0>0$ be at most half the injectivity radius of $(\mathbb RX,\mathbf g)$. Then a.s. $N_d\le\tilde N_d\le2N_d$, and for
$d>(\delta/\iota_0)^2$, $\tilde N^{\ge\delta}_d\le2N^{\ge\delta}_d$.
*Proof.* A component γ of $Z_d$ has preimage $p^{-1}(\gamma)$, a two-sheeted covering of γ, with one or two components ([KoL] §12″ Step 3); so $\tilde N_d\le2N_d$. Let
$\tilde\gamma\subset p^{-1}(\gamma)$ be a component of diameter $\ge\delta/\sqrt d$. If $\operatorname{diam}\gamma\ge\iota_0$ then $\operatorname{diam}\gamma>\delta/\sqrt d$. Otherwise fix $a\in\gamma$; $\gamma\subset B_{\mathbb RX}(a,\iota_0)\subset B:=B_{\mathbb RX}(a,2\iota_0)$,
which is contractible ($2\iota_0\le$ injectivity radius), so $\mathbb RL|_B$ is trivial and $p^{-1}(B)=B^+\sqcup B^-$ with $p|_{B^\pm}$ homeomorphisms; the connected set $\tilde\gamma$ lies in one sheet $B^\sigma$.
For $\tilde a,\tilde b\in\tilde\gamma$, a minimising geodesic of $\mathbb RX$ from $p(\tilde a)$ to $p(\tilde b)$ has length $\le\operatorname{diam}\gamma<\iota_0$, so it stays within $\iota_0$ of $p(\tilde a)$, hence in $B$; its
lift to $B^\sigma$ joins $\tilde a$ to $\tilde b$ and has the same length ($p$ is a local isometry). So
$\operatorname{diam}\tilde\gamma\le\operatorname{diam}\gamma$. Either way γ is counted by $N^{\ge\delta}_d$, and it has at most two preimage components. $\square$

> **Corollary 12.2\_X ((c) and (d)).** Let $m\ge2$ and $\varepsilon>0$, $\delta\in(0,1]$. (c) $\mathbb P\{\tilde N_d>(\nu+\varepsilon)2V_d\}\le\mathbb P\{N_d>(\nu+\varepsilon)V_d\}$ and, for
> $d>(\delta/\iota_0)^2$, $\mathbb P\{\tilde N^{\ge\delta}_d>(\nu+\varepsilon)2V_d\}\le\mathbb P\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}$; so (a), (b) for $N$ imply (a), (b) for $\tilde N$ with the same speeds.
> (d) $\mathbb P\{|N_d-\nu V_d|>\varepsilon V_d\}\le Ce^{-c\sqrt d}$, and, with [KoL] Corollary A″, $\mathbb P\{|N_d-\mathbb EN_d|>\varepsilon\mathbb EN_d\}\le Ce^{-c\sqrt d}$.

*Proof.* (c) Lemma 12.1\_X. (d) The upper deviation is Theorem A\_X ($m=2$) or Theorem C\_X ($m\ge3$, §13); the lower deviation is item (15),
$\mathbb P\{N_d<(\nu-\varepsilon)V_d\}\le Ce^{-cd^{m/2}}$. The second form follows since $\mathbb EN_d/V_d\to\nu>0$ (NS16; $\nu>0$). $\square$

*Remark 12.3\_X.* For (c) the bound $\tilde N_d\le2N_d$ suffices; the identity $\tilde N_d=2N_d-N_{\rm tw}$ of [KoL] §12″ is not needed. The double-cover form of
(d) follows in the same way from the double-cover form of item (15).

# Part III. Dimensions $m\ge3$

## 13. Theorem C\_X ((a) for every $m$) and Theorem B″\_X ((b) at speed $d^{m/(2(m-1))}$) [proved; [KU] §12 with the inputs of Part II]

**13.1 What is dimension-free.** Lemma K\_X, Lemma N\_X, Remark 5.3\_X, Proposition E\_X, §8, the definitions of §9 with (9.2)–(9.6), Lemmas 9.7\_X, 9.8\_X,
Lemma 12.1\_X and the events (E2), (E4)–(E6) of §10 are written for general $m\ge2$. Four places use $m=2$ — Lemma 6.1\_X and (9.1)\_X (boundaries are unions
of arcs), Proposition J\_X (planar Lemma T), and the frame of Lemma 9.4\_X — exactly as in [KU] 12.1.

**13.2 Lemma T\_k** ([KU] 12.2; deterministic; Jordan–Brouwer separation and Fulton, *Intersection Theory*, Example 8.4.6) is used verbatim.

**13.3 $k$-charts; Proposition J\_X^mix.** For $1\le k\le m$, a *$k$-chart* is $(i,v,O)$ with $v\in[-\frac34,\frac34]^m$ and $O:\mathbb R^k\to\mathbb R^m$ a coordinate embedding
($Oe_l=e_{\pi(l)}$, π injective); $P_{i,v,O}(w):=P_{i,v}(Ow)$, $w\in\mathbb C^k$, with centre $\kappa_i(v)$; $N(P_{i,v,O};E)$ is the number of components of $Z(f^{[i]}(\sqrt dv+O\cdot))\subset\mathbb R^k$
contained in $E$. Since $O$ maps the polydisc $D(0,\rho)\subset\mathbb C^k$ into $D(0,\rho)\subset\mathbb C^m$, $\Psi^*_{i,v,O}(\rho)\le\Psi^*_{i,v}(\rho)$ and (N1), (N2) hold verbatim; in (N3),
$(P_{i,v,O}(y),\nabla_yP_{i,v,O}(y))$ is a sub-vector of $(P_{i,v}(Oy),\nabla P_{i,v}(Oy))$, so the joint covariance is a principal submatrix of that of (N3) and its smallest eigenvalue
is $\ge\lambda_1/2$ (Cauchy interlacing). By Lemma 3.4 (the plane $\sqrt dv+O\mathbb R^k$), a.s. $\nabla_yP_{i,v,O}\ne0$ on $Z(P_{i,v,O})\cap\mathbb R^k$ near 0.

> **Proposition J\_X^mix.** Let $R\ge1$. There are $D_J(R)$, $C_J(R)$, $d_J(R)$ (depending also on $m$ and the atlas) such that, with $c_J=(\log2)/32$: for $d\ge d_J$, every family of
> $k_a$-charts $(i_a,v_a,O_a)_{a\in S}$, $2\le k_a\le m$, with centres pairwise $d_X\ge D_J/\sqrt d$, all compact convex $E_a\subset\bar B(0,R)\subset\mathbb R^{k_a}$ and integers $\kappa_a\ge1$:
> $\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \forall a\}\le\prod_aC_Je^{-c_J\kappa_a^{1/k_a}}$. One chart: $\mathbb EN(P_{i,v,O};E)\le C_1(R):=\max_{2\le k\le m}\sum_{\kappa\ge1}C_Je^{-c_J\kappa^{1/k}}$.

*Proof.* [KU] 12.3, Steps 1–4, with the inputs above; in Step 1 the Taylor series of the holomorphic $P_a$ converges on $[-R,R]^k$ (as in §7), with the bound
$|P_a-T_{d_a}|\le\Psi^*_a\sum_{l\ge d_a}(l+1)^{k-1}2^{-l}$ there; Lemma T\_k(ii) needs $\nabla u\ne0$ on $Z(u)$ for $u=P_a|_{\mathbb R^k}$ near $E_a$, given by Lemma 3.4. $\square$

**13.4 Pieces in chart coordinates; the face recursion.** For a chart $i$ and a closed $l$-dimensional cube $\Phi'\subset\sqrt d[-1,1]^m$ in an affine $l$-plane $\Pi'$ ($1\le l\le m-1$), let
$N^\circ_i(\Phi')$ be the number of components of $Z(f^{[i]}|_{\Pi'})$ contained in $\operatorname{relint}\Phi'$ ($l\ge2$), resp. $\#(Z(f^{[i]})\cap\operatorname{relint}\Phi')$ ($l=1$). If $\Phi'$ is axis-parallel with centre
$u'$, side $\le1$, then with $v=u'/\sqrt d$, $O$ the coordinate embedding onto the direction of $\Pi'$ and $E=O^{-1}(\Phi'-u')\subset\bar B(0,\sqrt m/2)$:
$N^\circ_i(\Phi')\le N(P_{i,v,O};E)$ for $l\ge2$ ((3.3), $\varrho>0$), and for $l=1$, $N^\circ_i(\Phi')\le\#(Z_d\cap e)$ for the arc $e=(i,v,Oe_1,\text{side})$.

**Lemma 13.1 (recursion, chart coordinates).** Let Φ be a closed $k$-cube ($1\le k\le m-1$) in an affine $k$-plane, $\Phi\subset\sqrt d[-1,1]^m$, with $f^{[i]}\ne0$ at the vertices of Φ. Then
$$\#\{\text{components of }Z(f^{[i]})\cap\Phi\}\le\sum_{\Phi'\text{ face of }\Phi,\ \dim\Phi'\ge1}(k-\dim\Phi')!\,N^\circ_i(\Phi').$$
*Proof.* [KU] Lemma 12.1, verbatim in the affine planes of the chart: a component Λ of $Z(f^{[i]})\cap\Phi$ either lies in $\operatorname{relint}\Phi$, and is then a component of $Z(f^{[i]}|_\Pi)$
contained in $\operatorname{relint}\Phi$ ([KL] 9.2(a) in Π), or meets a facet $\Phi'$ and contains a component of $Z(f^{[i]})\cap\Phi'$; distinct Λ are disjoint; induct on $k$. $\square$

**The boundary family ($m\ge3$).** (Cells) for $j=(i,k)\in J$ subdivide each of the $2m$ facets of $Q_j$ into $\lceil s\rceil^{m-1}$ closed $(m-1)$-cubes of side $s/\lceil s\rceil\in[\frac{16}{17},1]$
(lattice cubes of $(s/\lceil s\rceil)\mathbb Z^m$); (seams) for each chart $i$ subdivide each facet of $\sqrt d[-\frac12,\frac12]^m$ into $\lceil\sqrt d\rceil^{m-1}$ closed $(m-1)$-cubes of side
$\sqrt d/\lceil\sqrt d\rceil\in[\frac12,1]$. $\mathcal G$ is the indexed family of triples $G=(i,\Phi,\Phi')$, Φ one of these subcubes (in chart $i$), $\Phi'$ a face of Φ with $\dim\Phi'\ge1$;
$N^\circ(G):=N^\circ_i(\Phi')$; $\mathcal G^{(k)}$: $\dim\Phi'=k$; $\mathcal G(j)$: those from $Q_j$; $c_G:=\kappa_i(u_{\Phi'}/\sqrt d)$.
- **(13.1)** A.s. $N_d\le\sum_JN(s_d;\operatorname{int}C_j)+(m-1)!\sum_{G\in\mathcal G}N^\circ(G)$, and the same with $N^{\ge\delta}$ in the first term and on the left.
- **(13.2)** $|\mathcal G(j)|\le2m3^{m-1}(s+1)^{m-1}$; the seam part has $\le2mI3^{m-1}(\sqrt d+1)^{m-1}$ elements; so $|\mathcal G^{(k)}|\le3m3^{m-1}(s+1)^{m-1}|J|$ for $d\ge d_{\mathcal G}(s)$.
- **(13.3)** Every $G\in\mathcal G^{(k)}$ gives the $k$-chart $(i,u_{\Phi'}/\sqrt d,O_G)$ (with $u_{\Phi'}/\sqrt d\in[-\frac34,\frac34]^m$ for $d\ge d_{\rm cell}(s)$) and $E_G\subset\bar B(0,\sqrt m/2)$ as in 13.4.
- **(13.4)** For $x\in\mathbb RX$, $t\ge0$: $\#\{G\in\mathcal G:d_X(c_G,x)\le t/\sqrt d\}\le A_{\mathcal G}(1+t)^m$, $A_{\mathcal G}$ depending only on $m$ and the atlas. So $\mathcal G^{(1)}$ (arcs) is $A_{\mathcal G}$-admissible.

*Proofs.* (13.1): A.s. $f^{[i]}$ vanishes at none of the countably many vertices (Lemma 3.4). A component of $Z_d$ meeting $B=\bigcup_i\Sigma_i\cup\bigcup_J\partial C_j$ meets some $\kappa_i(\Phi/\sqrt d)$,
hence contains a component of $Z_d\cap\kappa_i(\Phi/\sqrt d)$ (injectively, by disjointness); these correspond under $y\mapsto\kappa_i(y/\sqrt d)$ to the components of $Z(f^{[i]})\cap\Phi$; apply Lemma 13.1
($(m-1-\dim\Phi')!\le(m-1)!$). Components missing $B$: as in (9.1)\_X. (13.2): $\lceil s\rceil\le s+1$; an $(m-1)$-cube has $\le3^{m-1}$ faces; $|J|\asymp d^{m/2}$ (Lemma 3.3(e)). (13.3): §13.4.
(13.4): in chart $i$, the centres $u_{\Phi'}$ lie in the half-lattice $\frac{s}{2\lceil s\rceil}\mathbb Z^m$ (spacing $\ge\frac8{17}$), resp. $-\frac{\sqrt d}2\mathbf1+\frac{\sqrt d}{2\lceil\sqrt d\rceil}\mathbb Z^m$ (spacing $\ge\frac14$); a lattice
face is determined by its centre, and lies in $\le C_m$ indexed triples (a facet subcube belongs to at most two cells). Centres with $d_X(c_G,x)\le t/\sqrt d$ are pairwise within
$2t/\lambda_*$ in rescaled chart coordinates (Lemma 3.2(b)), so per chart and lattice there are $\le C_m(1+t/\lambda_*)^m$ of them. $\square$

**13.5 Lemma H\_a** ([KU] 12.5; law-free) is used verbatim.

**13.6 Lemma 9.4\_X for $m\ge3$.** There is $C'_{\rm fr}$ (depending on $m$ and the atlas) with, for $j\in J_{\rm int}$ and $d\ge d_{\rm fr}(s)$:
$\mathbb E\tilde X_j\le\mathbb EN(s_d;\operatorname{int}C_j)+C'_{\rm fr}(s+1)^{m-1}+M\,\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}$; and $\mathbb E\tilde X_j\le M$ for $j\in J_\partial$.
*Proof.* [KU] 12.6 with: (1) the components contained in $\hat C_j$ that meet $\partial C_j$ number $\le(m-1)!\sum_{\mathcal G(j)}N^\circ(G)$, and $\mathbb EN^\circ(G)\le C_2:=\max(C_0,C_1(\sqrt m))$
(Proposition E\_X, Proposition J\_X^mix, (13.3)). (2) The frame: the closed unit cubes $U_l$ meeting $W_j$ lie between the concentric cubes of sides $s\pm2(3+\sqrt m)$, so
$|\mathcal U|\le(s+2a)^m-(s-2a)^m\le C_m(s+1)^{m-1}$ ($a=3+\sqrt m$); $N(f_j;W_j)\le\sum_{\mathcal U}N(f_j;\operatorname{int}U_l)+(m-1)!\sum_{U_l\in\mathcal U}\sum_{\Phi'}N^\circ_i(u_j+\Phi')$ by Lemma 13.1; each $U_l$
re-centred at its centre is $[-\frac12,\frac12]^m$ in the chart $(i,(u_j+u_l)/\sqrt d)$, each face $\Phi'$ a $k$-piece as in 13.4 with centre $(u_j+u_{\Phi'})/\sqrt d\in[-\frac34,\frac34]^m$; all means
$\le C_2$. $\square$

**13.7 Theorem C\_X.**
> **Theorem C\_X.** Let $m\ge2$. For every $\varepsilon>0$ there are $c>0$, $C<\infty$ with $\mathbb P\{N_d>(\nu+\varepsilon)V_d\}\le Ce^{-c\sqrt d}$ for all $d\ge1$. (For $m=2$ this is Theorem A\_X.)

*Proof.* The proof of Theorem A\_X ($\eta=\varepsilon/15$) with [KU] 12.7's changes. (1) (13.1) replaces (9.1)\_X; the last term of (10.1) becomes $(m-1)!\sum_{\mathcal G}N^\circ(G)$.
(2) 13.6 replaces Lemma 9.4\_X; (s2) becomes $C'_{\rm fr}(s+1)^{m-1}\le\eta v_{\min}$ ($v_{\min}=\lambda_-^ms^m$). (3) (E1) is replaced by (E1$_k$): $\sum_{\mathcal G^{(k)}}N^\circ(G)>x:=\eta v_{\min}|J|/((m-1)(m-1)!)$,
$k=1,\dots,m-1$. For $k=1$: Proposition E\_X ($A_{\mathcal G}$-admissible) and Chebyshev give $\le e^{-\theta_{\rm E}x/2}$ under **(s1$_m$)** $6m3^{m-1}(s+1)^{m-1}\log C_{\rm E}(A_{\mathcal G})\le\theta_{\rm E}(A_{\mathcal G})\eta v_{\min}/((m-1)(m-1)!)$.
For $k\ge2$: colour $\mathcal G^{(k)}$ into $P_{\mathcal G}\le1+A_{\mathcal G}(1+D_J(\sqrt m))^m$ classes with $d_X(c_G,c_{G'})\ge D_J(\sqrt m)/\sqrt d$ ((13.4), greedy); Proposition J\_X^mix ($R=\sqrt m$) gives the
hypothesis of Lemma H$_{1/k}$ for $\tilde N_G:=N(P_{c_G};E_G)\ge N^\circ(G)$, and Lemma H$_{1/k}$(ii) gives $\le P_{\mathcal G}\exp(-\frac{c_J}8(x/P_{\mathcal G})^{1/k})$ under **(s1$_m'$)**
$6m3^{m-1}P_{\mathcal G}C''(s+1)^{m-1}\le\eta v_{\min}/((m-1)(m-1)!)$ and $x\ge P_{\mathcal G}$. (4) (E3): Proposition J\_X^mix ($k_a=m$, $E_j=K_j^{+2}\subset\bar B(0,R_s)$, $R_s=\sqrt ms/2+3$) and Lemma
H$_{1/m}$(i): $\le P_1\exp(-\frac{c_J}8(\eta v_{\min}|J|/P_1)^{1/m})$, $P_1=1+\lfloor A_1(D_J(R_s)/s+2\lambda_+\sqrt m)^m\rfloor$. (5) $(2s)^m$ in (r); $d_0$ also $\ge d_{\mathcal G}(s)$, $d_J(\sqrt m)$.
(E2), (E4)–(E6), the means and the conclusion are unchanged: outside all events $N_d\le(\nu+\eta)V_d+6\eta v_{\min}|J|+(m-1)(m-1)!x=(\nu+\eta)V_d+7\eta v_{\min}|J|\le(\nu+15\eta)V_d$.
The slowest probability is (E3), $\exp(-c|J|^{1/m})$, and $|J|\asymp d^{m/2}$. $\blacksquare$

**13.8 Theorem B″\_X.**
> **Theorem B″\_X.** Let $m\ge3$, $\varepsilon>0$, $\delta\in(0,1]$. There are $c>0$, $C<\infty$ with $\mathbb P\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}\le C\exp(-c\,d^{m/(2(m-1))})$ for all $d\ge1$.

*Proof.* [KU] 12.8 with these changes. $h:=\delta/(2\lambda_+\sqrt m)$: a component counted by $N^{\ge\delta}(s_d;\operatorname{int}C_j)$ has rescaled chart diameter $\ge\delta/\lambda_+>h\sqrt m$ (Lemma 3.2(a)),
so it meets $H_h=\{y:y_l\in h\mathbb Z\text{ for some }l\}$ (in $f_j$-coordinates). $\mathcal G^\delta_j$: pairs (Φ, $\Phi'$), Φ a closed $(m-1)$-cube of the lattice $h\mathbb Z^m$ meeting $K_j^{+2}$, $\Phi'$ a face
with $\dim\Phi'\ge1$; $|\mathcal G^\delta_j|\le n_h:=C_m(R_s/h+2)^m$; $S^{(\delta)}_j:=(m-1)!\sum_{\mathcal G^\delta_j}N^\circ_i(u_j+\Phi')$; Lemma 13.1 gives $N^{\ge\delta}(f_j;K_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M1[\mathrm{Good}_j^c]$.
Each piece, re-centred at the centre of $\Phi'$ (a translation in chart $i$), is a $k$-piece with $E\subset\bar B(0,\sqrt m)$ and centre within $3\lambda_+/\sqrt d$ of $C_j$. Split $J$ into $P'$ classes with
$d_X(C_j,C_k)\ge(D_J(\sqrt m)+6\lambda_+)/\sqrt d$ (Lemma 3.3(d)); pieces of distinct cells of a class have centres $D_J(\sqrt m)/\sqrt d$ apart, and a family of arcs with one arc per cell of a class is
$5^m\lambda_+^mA_1$-admissible. [KU] 12.8 (iii′) verbatim (Proposition E\_X and Proposition J\_X^mix in place of E\_K, J\_K^mix) gives
$\mathbb P\{S^{(\delta)}_j\ge\kappa_j\ \forall j\in B\}\le\prod_BC_he^{-c_h\kappa_j^{1/(m-1)}}$ inside a class, and Lemma H$_{1/(m-1)}$(i) replaces (E3). The slowest events are this one and
(E1$_{m-1}$), at speed $|J|^{1/(m-1)}\asymp d^{m/(2(m-1))}$. $\blacksquare$

**13.9 Where [KU] §12 used "the restriction is Kostlan's ensemble on $\mathbb S^k$", and what replaces it.**
1. [KU] 12.3: a.s. $f|_{\mathbb S_{c,O}}$ has no singular zero ([KL] Lemma 10.2 in dimension $k$). This is the only probabilistic use. Replaced by Lemma 3.4
   (parametric transversality on each fixed affine plane of an atlas chart; it uses only that $\mathbb RH^0(X,L^d)$ has no base point on $\mathbb RX$). [proved]
2. [KU] 12.4: $N^\circ(G)$ defined through $Z(f|_{\mathbb S_G})$ on great spheres, chart invariance on $\mathbb S_G\cong\mathbb S^k$ ([KL] 8.4), and [KL] 9.2(a) on $\mathbb S_G$ in Lemma 12.1 —
   topological uses. Here every piece is flat in atlas-chart coordinates, $N^\circ$ is defined there, and Lemma 13.1 is applied in affine planes; no sphere structure is
   needed. [proved]
3. [KU] (12.3): re-centring by the projective map $T$ of [KL] 8.1(a), needed because centred charts are gnomonic and faces must become convex sets in great
   spheres through the new centre. Here re-centring is a translation $v\mapsto v+u/\sqrt d$ inside one atlas chart, and $P_{i,v}$ is defined for every real $v\in[-2,2]^m$. [proved]
4. [KU] 12.10 "Why this is the right lemma (1)": the reduction of Lemma U\_K^{(k)} to the $k$-dimensional Kostlan ensemble. A remark, used in no proof. Its analogue
   here concerns restrictions of $s_d$ to $k$-dimensional slices of atlas charts, which are not an ensemble of the same type; see 13.10.
Beyond these four places, [KU] §12 uses only local lemmas (Lemma N for $k$-charts, Proposition E\_K, J\_K^mix) and law-free tools, all re-proved above.

**13.10 The missing lemma for (b) at full speed, $m\ge3$ [open].** *Lemma U\_X^{(k)}*: for $2\le k\le m-1$, $R\ge1$ there are $D,C,c,d_*$ such that for $d\ge d_*$, every family of $k$-charts
with centres pairwise $d_X\ge D/\sqrt d$, compact convex $E_a\subset\bar B(0,R)$ and integers $\kappa_a\ge1$: $\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \forall a\}\le\prod_aCe^{-c\kappa_a}$. *Claim [conditional on
Lemma U\_X^{(k)}, $2\le k\le m-1$]:* Theorem B″\_X holds at speed $d^{m/2}$ — [KU] 12.10's proof verbatim (Lemma H$_1$ for (E3) and (E1$_k$)). As in [KU], the same lemma with
$k=2$ would give (a) at speed $d$ for $m=2$.

# Part IV. The case $m=1$, literature, attack points, sheet text

## 14. Part (e): $m=1$ at speed $\sqrt d$ [proved; written as changes to §§9–11]

Let $m=1$: $X$ is a real algebraic curve, $\mathbb RX$ a finite union of circles, $N_d=\#Z_d$, $\nu=1/\pi$, $V_d=\ell\sqrt d$ with $\ell=\operatorname{length}_{\mathbf g}(\mathbb RX)$.
Lemmas 3.1–3.4, K\_X, N\_X, Proposition E\_X, §8, Lemmas 9.7\_X, 9.8\_X hold for $m=1$ with the same proofs (none uses $m\ge2$).

> **Theorem E\_X.** Let $m=1$. For every $\varepsilon>0$ there are $c>0$, $C<\infty$ with $\mathbb P\{N_d>(\frac1\pi+\varepsilon)\ell\sqrt d\}\le Ce^{-c\sqrt d}$ for all $d\ge1$. With item (15)
> ([KoL] Theorem A′ for $m=1$, its claim 11): $\mathbb P\{|N_d-\frac1\pi\ell\sqrt d|>\varepsilon\sqrt d\}\le Ce^{-c\sqrt d}$. The speed $\sqrt d$ of this two-sided bound is optimal (the
> minimal number of real zeros has probability $\ge e^{-C''\sqrt d}$, [KoL] claim 11).

*Proof.* Cells as in §3 ($m=1$): $K_i\subset[-\frac12,\frac12]$ has at most $2I$ boundary points ($\partial K_i\subset\{\pm\frac12\}\cup\bigcup_{i'<i}\phi_{ii'}(\{\pm\frac12\})$); a cell of $J_\partial$ in chart $i$
contains a point of $\sqrt d\,\partial K_i$, and each point lies in at most two cells, so $|J_\partial|\le4I^2$; and $|J|\asymp\sqrt d/s$.
*Decomposition.* A.s. $s_d$ has no zero at the countably many points $\kappa_i(\partial Q_j/\sqrt d)$; every zero lies in some $D_i$, hence in some $C_j$, $j\in J$. So
$N_d\le\sum_JN(f_j;K_j)$, where $N(f_j;K_j)=\#(Z(f_j)\cap K_j)$, and $\sum_{J_{\rm int}}\#(Z_d\cap\operatorname{int}C_j)\le N_d$ (disjointness). There is no boundary term.
*Stability ($m=1$).* If $\mathrm{Crit}_{2\mu}(f_j;K_j^{+2})=\varnothing$ and $|G_{r,j}|<\mu$ on $K_j^{+2}$, then each zero $x\in K_j$ of $f_j$ lies in a component $I_x$ of $\{|f_j|<2\mu\}$ on which $|f_j'|>2\mu$; so
$f_j$ is strictly monotone on $I_x$, $I_x$ has length $<2$ and endpoints where $f_j=\pm2\mu$ with opposite signs; $F_{r,j}=f_j-G_{r,j}$ changes sign on $\bar I_x\subset K_j^{+1}$; distinct $x$ give
disjoint $I_x$. Hence $N(f_j;K_j)\le\tilde Y_j:=\#(Z(F_{r,j})\cap K_j^{+1})$, and symmetrically $\tilde Y_j\le S_j:=\#(Z(f_j)\cap K_j^{+2})$ when $\mathrm{Crit}_\mu(F_{r,j};K_j^{+2})=\varnothing$ and $|G_{r,j}|<\mu$
on $K_j^{+2}$. (This is [KL] 9.1 in dimension one.) With $\tilde X_j$, $\mathrm{Good}_j$ as in §9, (9.3)\_X holds verbatim.
*Means.* $\tilde X_j\le S_j$ unless $\sup_{K_j^{+2}}|G_{r,j}|\ge\mu$, and $S_j\le\#(Z_d\cap\operatorname{int}C_j)+\#(Z(f_j)\cap(K_j^{+2}\setminus\operatorname{int}K_j))$; the second set is covered by 4 arcs of length $\le1$, so
$\mathbb E\tilde X_j\le\mathbb E\#(Z_d\cap\operatorname{int}C_j)+4C_0+M\,\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}$ for $j\in J_{\rm int}$, and $\le M$ for $j\in J_\partial$. The mean $\mathbb EN_d=(\frac1\pi+o(1))\ell\sqrt d$ is
GW16 Theorem 1.1 ($n=1$), as quoted in [KoL] Corollary A″ and Remark 12.4″(a).
*Truncation tails at speed $|J|$.* $K_j^{+2}$ is covered by $n_s:=\lceil s\rceil+5$ arcs of length $\le1$ with centres within $3\lambda_+/\sqrt d$ of $C_j$; by Lemma 3.3(d) the family of all
of them ($j\in J$) is $A^{(s)}$-admissible, $A^{(s)}$ depending only on $s$ and the atlas (as in §11(iii)). §11(iii) verbatim (Proposition E\_X, expansion of $\prod_j(1+e^{\theta(S_j-M)})$) gives
$\mathbb P\{\sum_J(S_j-M)_+>\eta v_{\min}|J|\}\le e^{-\theta_1\eta v_{\min}|J|/2}$ for $M$ large.
*Assembly.* §10 with $\eta=\varepsilon/13$, $v_{\min}=\lambda_-s$, (s2) replaced by $4C_0\le\eta v_{\min}$, no (s1), no (E1), (E3) replaced as above, (E2) and (E4)–(E6) unchanged (Lemmas 9.7\_X,
9.8\_X for $m=1$). The means give $\sum_J\mathbb E\tilde X_j\le(\frac1\pi+\eta)\ell\sqrt d+3\eta v_{\min}|J|$ as in §10. Outside five events of probability $\le Ce^{-c|J|}$:
$N_d\le(\frac1\pi+\eta)\ell\sqrt d+6\eta v_{\min}|J|\le(\frac1\pi+13\eta)\ell\sqrt d$ ($v_{\min}|J|\le2V_d$ for large $d$). $|J|\asymp\sqrt d$. The two-sided form adds [KoL] Theorem A′ ($m=1$). $\blacksquare$

*Remark 14.1.* For $m=1$ neither Lemma T nor Proposition J is needed: zeros on arcs have joint exponential moments (Proposition E\_X), which is why the upper
tail runs at the full speed $d^{m/2}=\sqrt d$. For $m\ge2$ the cell counts $S_j$ are counts of components, and only stretched-exponential joint tails are available
(Proposition J\_X), whence speed $\sqrt d$ instead of $d^{m/2}$.

## 15. Literature: is the upper tail at the level of the mean in print?

**Question.** Is any bound $\mathbb P\{N_d>(\nu_{BF}+\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}\}\to0$ at an exponential or stretched-exponential rate in print, for real
algebraic manifolds (any $m$), or for real curves ($m=1$)?

**Verdict: NEW AS FAR AS WE CAN TELL**, for every $m\ge2$ and every $(X,L,h)$ other than Kostlan's ensemble (for $X=\mathbb CP^m$ with the Fubini–Study
metric, (a)–(c) are item (10), verified in [KU]); no new probabilistic method is claimed (the mechanism is [KU]'s). For $m=1$ (Theorem E\_X): new as far as
we can tell for general real curves; for Kostlan polynomials ($X=\mathbb CP^1$) ANW25 Theorem 2.9 already gives the two-sided bound at speed
$\sqrt n/\log^{D_2}n$ on windows $[-C_E\sqrt n,C_E\sqrt n]$, also for non-Gaussian coefficients; Theorem E\_X removes the logarithm and the window in
the Gaussian case only.

**Searches done (10:00–10:04 PT, and before §0).** A bibliographic-database API, query "exponential rarefaction of real curves with many components"
(rate-limited: no data). arXiv API, `abs:"real algebraic" AND abs:concentration` (empty response). Eight web searches: upper tails and exponential concentration for
the number of components of random real algebraic hypersurfaces; Gayet–Welschinger rarefaction and concentration near the mean; work of Ancona,
Gass, Letendre, Stecconi and of Bayraktar, Karaca; the cumulant paper AGLS25 and its concentration corollary; the follow-up announced in Anc21
Remark 1.2; "number of connected components" with deviation, Nazarov–Sodin and real projective manifold; Aguirre–Nguyen–Wang for Kostlan
polynomials; large deviations for real zeros of random sections on real Riemann surfaces. Every hit relevant to the question was opened (copies in
`/tmp/algup/`). What each gives at the level $(\nu+\varepsilon)V_d$:

- **GW11** (Gayet–Welschinger, *Exponential rarefaction of real curves with many components*, Publ. Math. IHÉS 113 (2011), arXiv:1005.3228).
  Theorem 1 ($m=2$): $\mu(\mathcal M^{a(d)}_d)\le Cd^6e^{-Dd/a(d)}$, $\mathcal M^a_d=\{b_0(\mathbb RC_\sigma)\ge g(C_\sigma)+1-ad\}$, $g(C_\sigma)\asymp d^2$; to reach a level $\asymp d$ one
  needs $a(d)\asymp d$, and then the bound is $Cd^6e^{-D'}$: vacuous. Theorem 2 ($m=1$): $\mu\{\#\text{real zeros}\ge\sqrt d\,\epsilon(d)\}\le Cd^{3/2}e^{-D\epsilon(d)^2}$: vacuous for
  bounded $\epsilon(d)$. Their closing questions ask "How to improve Theorem 1 to get decays till this expectation, as in Theorem 2? What happens for
  values below this expectation?" Item (15) answers the second; Theorems A\_X, B′\_X answer the first for $m=2$, at the level of the mean.
- **Anc24** (Ancona, *Exponential rarefaction of maximal real algebraic hypersurfaces*, J. Eur. Math. Soc. 26 (2024), arXiv:2009.11951; [Anc20] on
  the sheet), Theorem 1.3, and **AncHDR** (habilitation memoir, 2025), Theorem 1.5.1: $b_*(\mathbb RZ_s)\ge b_*(Z_s)-ad^{n-1}$ has probability $O(e^{-c\sqrt{d\log d}})$
  ($O(e^{-cd})$ for real analytic metrics); Anc24 Theorem 1.2 and AncHDR Theorem 3.1.1: $b_*(\mathbb RZ_s)\ge ad^n$ ($a<v(L)$), resp. $\ge(1-\epsilon)b_*(Z_s)$, has probability
  $O(d^{-\infty})$. Levels $\asymp d^n\gg d^{n/2}$. The same holds for DL22 (as quoted in AncHDR §1.5.1)
  and for **BK** (Bayraktar–Karaca, arXiv:2212.02343, C. R. Math., Theorem 1.1: $\mathrm{Prob}_n(M^a_n)\le Cn^2e^{-n^2}$ for maximal curves, sub-Gaussian coefficients).
- **Anc21** (Ancona, IMRN 2021, arXiv:1806.10481), Theorem 1.1 ($m=1$): $\mu\{|\#Z_s-\mathbb E\#Z_s|>c(d)\sqrt d\}=O(c(d)^{-k}d^{-(1+\alpha)/2})$ for every $k$ — faster
  than every power, not exponential. Remark 1.2: an exponential bound for real analytic metrics "is a work in progress". The searches found no later
  paper with such a bound; Ancona's 2025 habilitation (Ch. 1 and the open questions of Ch. 6) states none.
- **AGLS25** (arXiv:2501.10226) Corollary 1.11 and AncHDR Corollary 1.5.7: concentration of the *volume* of the zero set (and of critical points) at
  polynomial rates (AGLS25: $O(R^{-pd})$ for each $p$). Not component counts, not exponential.
- **ANW25** (Aguirre–Nguyen–Wang, Electron. J. Probab. 30 (2025), arXiv:2402.08773): Theorem 2.9 above (Kostlan, $m=1$, windows, $\log$ loss);
  Theorem 2.4 (from GW11 and Gayet–Welschinger's Betti-number paper): $\mathbb P(N_{\mathbb R}\ge\tau\sqrt n)\le Cn^{3/2}e^{-D\tau^2}$, effective only for $\tau\gg\sqrt{\log n}$.
- **arXiv:2604.18350** (*On nests and large components of random real algebraic curves*, 2026): expected numbers of large components and nests of
  Kostlan plane curves; no tail bound for $N_d$.
- Complex zeros: Drewitz–Liu–Marinescu (arXiv:2109.09156, 2407.15106) and the hole-probability papers arXiv:2402.11672, 2406.19114 treat the
  *complex* zeros on Riemann surfaces (speed $p^2$); not real zeros. Gayet's lecture notes (Grenoble 2018–19), Theorem 3.2.14, restate GW11.
- NS16 (as recorded on the sheet, §1.6.3) state that exponential concentration was not proved for their ensembles other than spherical harmonics.

**Credit.** The mean is NS16 Theorem 3 (via [KoL] Corollary A″); the lower tail is item (15); the mechanism is [KU] (item (10)); the kernel input is
MM15 Theorem 0.1. What is new here: Lemma K\_X, Lemma N\_X and the bookkeeping that replaces the sphere's symmetries (cells covering $\mathbb RX$
with seams, boundary cells absorbed deterministically, Lemma 3.4 on slices).

## 16. Steps an auditor should attack hardest

1. **Lemma K\_X, the weight at complex points (§4).** The bound $e^{\Lambda\rho^2}$ for $|w|\le\rho$ complex rests on $\psi_{i,v}$ vanishing to second order at the real
   centre after subtracting the real-coefficient affine holomorphic function $H_{i,v}$ (3.1): check that $d\,|\psi_{i,v}(v+w/\sqrt d)|\le\frac\Lambda2|w|^2$ uniformly in $v\in[-2,2]^m$, $i$, $d$, and that
   $|\mathbb EP(w)\overline{P(w')}|$ equals $d^{-m}|P_d(x,x')|$ times the two weight factors exactly (no stray $|E_i|$ factor). The second bound, for $\mathbb EP(w)P(w')$, uses the real
   structure ($\mathbb EP(w)P(w')=\mathbb EP(w)\overline{P(\bar w')}$, $H_{i,v}$ with real coefficients); check it.
2. **MM15 at complex points.** (K1) is a global estimate on $X$; we apply it at points $Z_i^{-1}(v+w/\sqrt d)\notin\mathbb RX$. Check the hypotheses (§2) and that
   $d_X(Z_i^{-1}(z),Z_{i'}^{-1}(z'))\ge d_X(c,c')-2\Lambda_Z\rho/\sqrt d$ is used with the right sign (it costs $e^{2c_0\Lambda_Z\rho}$, absorbed by AM–GM into $e^{\Lambda\rho^2/2}$ and $C_K$).
3. **(N3)\_X uniformity (§5).** The joint non-degeneracy of $(f,\nabla f)$ at $d^{-1/2}$-separated points needs the diagonal blocks bounded below
   uniformly ([KoL] Corollary 8.2′) and the off-diagonal blocks summable (5.2)\_X; check the Schur-test constants and that $D_N$ does not depend on the family.
4. **Covering and seams, (9.1)\_X and Lemma 6.1\_X.** Every component either meets $B=\bigcup\Sigma_i\cup\bigcup\partial C_j$ or lies in a single $\operatorname{int}C_j$; the arcs
   $\mathcal E_{\rm co}$ must cover $B$ (including seams $\Sigma_i$ inside other charts) with $|\mathcal E_{\rm co}|=O(|J|)$, and be an admissible family for Proposition E\_X.
5. **$|J_\partial|=O(d^{(m-1)/2})$ (Lemma 3.3(e)) and its absorption ((n0)).** $\partial K_i$ lies in finitely many images of cube faces under transition maps; $M$ is
   fixed before $d$, so $M|J_\partial|\le\eta v_{\min}|J|$ for large $d$. Check that nothing else in §10 is summed over $J_\partial$ with a $d$-dependent weight.
6. **Lemma 3.4 (slices, $m\ge3$).** A.s. transversality of $s_d$ restricted to every coordinate $k$-face slice of every cell, used where [KU] §12 used
   "the restriction is Kostlan's ensemble on $\mathbb S^k$" (13.9). Check the surjectivity of the 1-jet evaluation used for parametric transversality.
7. **Proposition J\_X and J\_X^mix.** Lemma T is applied to the holomorphic chart field on polydiscs of fixed radius; check that $P_{i,v}$ is holomorphic on the
   needed polydisc for all $v\in[-\frac34,\frac34]^m$ and that the moment bounds use only Lemma K\_X (no rotation invariance).
8. **Lemma 9.8\_X, finite range.** $\tilde X_j$ is a function of $F_r$ on $\psi_j(K_j^{+2})$ (compact, closure of its interior); classes of the second kind are
   $>4r/\sqrt d$ apart in $d_X$; check that [KoL] Lemma 6.1(e) gives independence for $d_X$- (not $d_{\mathbb RX}$-) separation.
9. **One-cell inputs on enlarged cubes.** [KoL] Lemmas 10.1′, 10.2′ are applied (§8) with side $2s\ge s+6$ to the cube $u_j+[-\frac s2-3,\frac s2+3]^m\supset u_j+K_j^{+3}$;
   check that their constants are allowed to depend on the side, and the inclusion in $\sqrt d[-1,1]^m$ for $d\ge d_{\rm cell}(s)$.
10. **The mean.** (n1) uses $\mathbb EN_d\le(\nu+\eta)V_d$ for $N_d$ itself ([KoL] Corollary A″, via NS16 Theorem 3 on $\tilde X$); a factor-2 slip between $N_d$ and
    $\tilde N_d$ would break (a). Lemma 12.1\_X: the diameter comparison for lifts needs $d>(\delta/\iota_0)^2$.
11. **$m=1$ (§14).** The stability argument by monotonicity, and that zeros at cell endpoints have probability 0.
12. **Outer probabilities** for $N^{\ge\delta}$ (as in [KU] §11): every bound is by inclusion in measurable events.

## 17. Proposed text for the N095 sheet

```latex
\item[(N)] \emph{Part (b): the upper tail for real algebraic ensembles.} Let $X$, $(L,h)$, $\mathbf g$, $s_d$, $N_d$, $\tilde X$ and
$\tilde N_d$ be as in (15), let $V_d=\operatorname{vol}_{\mathbf g}(\mathbb RX)\,d^{m/2}$, and let $N^{\ge\delta}_d$ (resp.\ $\tilde N^{\ge\delta}_d$) be the
number of components of $Z(s_d)\cap\mathbb RX$ (resp.\ of its preimage in $\tilde X$) of $\mathbf g$-diameter at least $\delta d^{-1/2}$. For every
$m\ge2$, $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that for all $d\ge1$
\[
\P\{N_d>(\nu_{BF}+\varepsilon)V_d\}\le Ce^{-c\sqrt d},\qquad\P\{N^{\ge\delta}_d>(\nu_{BF}+\varepsilon)V_d\}\le Ce^{-cd^{s_m}},
\]
with $s_2=1$ (the natural speed $d^{m/2}$ when $m=2$) and $s_m=m/(2(m-1))$ for $m\ge3$; the same bounds hold for $\tilde N_d$ and
$\tilde N^{\ge\delta}_d$ with $2V_d$ in place of $V_d$. For $m=1$ (real zeros on a real curve, $\nu_{BF}=1/\pi$),
$\P\{N_d>(\frac1\pi+\varepsilon)\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d\}\le Ce^{-c\sqrt d}$, at the natural speed. With (15),
$\P\{|N_d-\nu_{BF}V_d|>\varepsilon V_d\}\le Ce^{-c\sqrt d}$ for every $m\ge1$: $N_d$ concentrates at speed $\sqrt d$ in both directions, and for
$m=1$ this speed is optimal by (15). For $X=\mathbb CP^m$ with the Fubini--Study metric and $m\ge2$, the bounds for $\tilde N_d$ and
$\tilde N^{\ge\delta}_d$ are those of (10). The proof is
that of (10), with the Gaussian off-diagonal decay of Kostlan's kernel replaced by the exponential decay of the Bergman kernel
\cite[Theorem~0.1]{MM15}, applied at complex points near $\mathbb RX$ after normalising a real holomorphic frame to second order at a real
centre; every use of the decay in (10) is a sum over a $d^{-1/2}$-separated family, which exponential decay controls equally well. The mean
and the local estimates are those of (15); the cells cover $\mathbb RX$ chart by chart, and the $O(d^{(m-1)/2})$ cells on chart boundaries
are absorbed deterministically.
```

In "Still open", replace "the upper tail at speed $d^{m/2}$ for the real algebraic ensembles of (15);" by:

```latex
the upper tail at speed $d^{m/2}$ for the real algebraic ensembles of (15) when $m\ge2$ (proved in (N) for $N^{\ge\delta}_d$ when $m=2$;
for $m\ge3$ it would follow for $N^{\ge\delta}_d$ from exponential joint tails for the component counts of the restrictions of $s_d$ to the
coordinate $k$-faces of separated cells of size $O(d^{-1/2})$ in real holomorphic charts, $2\le k\le m-1$, an algebraic analogue of Lemma~U);
```

## 18. Numerical check of Lemma K\_X [numerical]

`code_A/kernel_check.py` (output `code_A/kernel_check_output.txt`; 15 s on one core). $X=\mathbb CP^1$, $L=\mathcal O(1)$, $|E|_h^2=e^{-\phi(|z|^2)}$ in the affine chart with
$\phi(t)=\log(1+t)+a\,t/(1+t)$, $a\in\{0,\frac12,-\frac12\}$ ($a=0$: Fubini–Study, i.e. Kostlan; $a\ne0$: real, positively curved, not Fubini–Study, since
$q=\phi'+t\phi''=(1+t)^{-2}(1+a\frac{1-t}{1+t})>0$ for $|a|<1$). The monomials are orthogonal, so the kernel is an explicit sum over $k\le d$ with norms computed by quadrature
(error $\le6\cdot10^{-12}$ in $\log n_k$ against the exact Fubini–Study norms). $d\in\{50,100,200,400,800\}$. Findings:
- $\mathbb E|P_v(0)|^2=1+O(1/d)$ (1.0012–1.0014 at $d=800$): the normalisation of §3 is the one of [KoL].
- Diagonal at $v=1$: $\max_{|w|=\rho}\mathbb E|P_v(w)|^2$ varies by less than 4% over $d\in[50,800]$ for $\rho=1,2,3$ (for Fubini–Study it is $\approx e^{\rho^2/2}$: 1.65, 7.4, 89),
  as Lemma K\_X predicts; with the unnormalised weight $e^{-d\phi(v^2)/2}$ in place of $e^{-dH_v/2}$ the same maximum grows over $d\in[50,800]$ by factors $10^7$–$10^{11}$
  ($\rho=1$) and $10^{20}$–$10^{34}$ ($\rho=3$) — the $e^{O(\sqrt d|w|)}$ of Remark (2) in §4 (for Fubini–Study and $\rho=1$ the factor is $e^{21.2}=e^{\sqrt{800}-\sqrt{50}}$).
- Off-diagonal, $v=0.3$, $v'\in\{0.5,0.8,1.3\}$, $\rho=2$: $G=\max_{|w|=|w'|=2}|\mathbb EP_v(w)\overline{P_{v'}(w')}|$ (the maximum over the polydisc is attained on the torus) decreases in
  $d$ in all nine cases. For $v'\in\{0.8,1.3\}$, $-\log G/(\sqrt d\,d_{\mathbb RX}(v,v'))$ increases with $d$ and reaches 2.2–7.2 at $d=800$ ($G$ down to $10^{-9}$–$10^{-60}$); at every
  computed point with $\sqrt d\,d_{\mathbb RX}\ge9$ it is $\ge2.2$. For $v'=0.5$ ($\sqrt d\,d_{\mathbb RX}\le5.7$, not yet large against $\Lambda\rho^2$) $G$ falls from 7–105 to 3–6. Consistent with the
  factor $C_Ke^{\Lambda\rho^2}e^{-c_0\sqrt d\,d_X}$ (for these real analytic metrics the actual decay is faster).

This checks the normalisation and the form of Lemma K\_X in a family of examples; it is not evidence for any probabilistic step.
