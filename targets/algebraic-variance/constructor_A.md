Curated by Paata Ivanisvili

# algebraic-variance — Constructor A (problem N094), version 2

**STATUS: PROVED** — verified: the hostile audit (`audit_hostile_A.md`) found no gap, and the level-1 blind reconstruction
(`blind_reconstruction_A.md`) proved the main claims independently; coordinator verdict at the end of `AUDIT.md`. Recorded as N094 sheet
item (5).

*Summary.* Let $X$ be a smooth real projective manifold of complex dimension $m\ge2$ with real locus $\mathbb RX\neq\emptyset$, let
$(L,h)$ be a real Hermitian holomorphic line bundle of positive curvature, let $s_d$ be the standard Gaussian vector of
$\mathbb RH^0(X,L^d)$ for the $L^2$ product built from $h^d$ and the curvature volume form, and let $N_d$ be the number of connected
components of $Z(s_d)\cap\mathbb RX$. We prove $\operatorname{Var}N_d\le C\,d^{m/2}$ for every $d\ge1$ (Theorem A) and
$\operatorname{Var}N_d\ge c\,d^{m/2}$ for every $d\ge d_0$ (Theorem B). The constants $C,c,d_0$ depend only on $(X,c_X,L,c_L,h)$, and no
hypothesis beyond those of the target is used. With the Gayet–Welschinger bounds $\mathbb EN_d\asymp d^{m/2}$ this gives
$\operatorname{Var}N_d\asymp d^{m/2}\asymp\mathbb EN_d$ (Corollary C), and the same for the number of nodal domains of $\mathbb RX$
(Corollary D). Theorem A is the proof of `targets/kostlan-variance/` (BV/heat-flow pivotal identity, jump bound, two-point Kac–Rice
bound with the second-eigenvalue time-integral lemma), with every explicit Kostlan computation replaced by Bergman-kernel asymptotics.
One- and two-point non-degeneracy uniform in $d$ come from the Dai–Liu–Ma near-diagonal expansion (a jet-Gram lemma near the
diagonal, Bargmann–Fock compactness in the middle range) and from the Ma–Marinescu exponential decay (far range). Finiteness of $N$
for each $d$ comes from Hardt's triviality theorem instead of Milnor's bound. Theorem B is the blind-reconstruction route of
`targets/kostlan-variance-lower/` (exact decomposition into independent peak-section bumps, first-order Hoeffding projections
conditional on the background, one bump near a level-0 local minimum creating or destroying one oval), with Bergman peak sections in
place of $(c\cdot x)^n$. There is no antipodal symmetry here, so on the regular discriminant the level-0 critical point is a single
point and $N$ jumps by at most $1$ (exactly $\pm1$ at Morse index $0$ or $m$). The constants are not effective (compactness and
continuity arguments). For $(\mathbb CP^m,\mathcal O(1),h_{FS})$ the theorems give $\operatorname{Var}N\asymp n^{m/2}$ for Kostlan
hypersurfaces of $\mathbb RP^m$. For $m=2$ the sphere count of the N094 sheet satisfies
$\operatorname{Var}N(\mathbb S^2)=4\operatorname{Var}N(\mathbb RP^2)$ exactly; for $m\ge3$ the two counts differ by the number of
components with connected preimage, which can be $\ge2$, and the two orders are proved independently. Literature verdict: **NEW AS
FAR AS WE CAN TELL** (§11).

## Version 2 changes

Version 1: md5 `f789808215eae37a95c488364170568b`, 883 lines (final 06:36 PT), the file audited in `audit_hostile_A.md`. Version 2 applies
the audit's required fixes (§4 there) and optional remarks (§5 there). F1–F3 change constants only. No theorem statement is changed.
- **F1** (Prop. 5.1(a); §6 "Local frames", definition of $\Theta$; Cor. 6.2′(a); proof of Theorem A). The threshold is now $C_1/d\le\frac1{2m}$, and
  Prop. 5.1(a) proves $\Theta\in[\frac12,2]$ from it. Version 1 derived this from $C_1/d\le\frac12$, which is not enough for $m\ge2$.
- **F2** (Prop. 5.1(b)). (I4) is applied with $k=a+b$ to each entry, instead of $k=2$.
- **F3** ((I4) in §2; §1; Lemma 3.3(c)–(d); (3.4) and the integral bound after it; Prop. 5.1(b) and its far range; the far integral in the
  proof of Theorem A; (E2)).
  - The decay is now stated with the distance $d_X$ of $X$, as in [MM15], and the false comparability parenthesis is removed.
  - A new paragraph "Distances on $\mathbb RX$" in §2 adds three facts: (DX1) $d_X=\rho_g$ below the injectivity radius; (DX2) $\rho_g\le K\,d_X$
    within each component; (DX3) $d_X\ge\delta_0>0$ across components.
  - The decay bounds now carry $e^{-c_*\hat\rho_d}$, with $c_*:=C'/K$ and $\hat\rho_d$ equal to $\rho_d$ within a component and to
    $\sqrt d\,\delta_0$ across components. Cross-component terms are absorbed because $e^{-c_*\delta_0\sqrt d}$ beats every polynomial factor.
- **F4, F5** (§12; also (I5), Cor. C and §14). §12 now notes that the sheet text was recorded as item (5) from audit §9, and quotes the
  recorded block verbatim. The file's own citations add the journal number [GW16, Theorem 1.1], and §14 completes the data of GW16 and
  MM15 as checked in the audit (and adds the issue numbers of Let19 and DLM06 from the audit's bibliography entries).
- **R1** ((I4)): cites the holomorphic case of [MM15] directly.
- **R2** ((I3)): names DLM's arXiv "Theorem 3.18′" and notes that only uniform $o(1)$ errors are used.
- **R3** (§1; §6 "Local frames"): the parallel-frame fact is stated for unit sections of $\mathbb RL^d$ over open subsets of $\mathbb RX$, so it
  covers the frames of §6.
- **R4** (§8, Kac–Rice tools): "smooth paths" replaces "real-analytic paths".
- **R5** ((I6)): the unused Tarski–Seidenberg sentence is dropped, and the BCR theorem numbers (confirmed in the audit) are no longer
  flagged as from memory.
- **R6** (§6): $\mathbb RX$ may be disconnected even when $X$ is connected.
- **R7** (remark after Prop. 5.1): the threshold $d\ge d_1$ cannot be removed.
- **R8** (§0; also §13): the numerics row points to `code_audit_A/` (audit §6).
- Also: the title, STATUS line and §0 record the verification; §11 adds the audit's novelty nuance; §13 points to the audit's answers;
  §15 logs version 2.

**Version 2.1** (after the auditor's confirmation of version 2, `audit_hostile_A.md`, "Confirmation of version 2 (07:57 PT)"; version 2:
md5 `520bddfafb85680702f0340a81119d59`, 958 lines). Two bookkeeping edits; no statement changed. §12 labels its quote "as recorded in commit
`fd7630c6`" and notes that commit `a41c495f` corrected the remark (for odd $n$ the identity holds in every dimension). §10, K4: for odd $n$,
$N(f_n)=2N_n-1$ almost surely for every $m\ge2$, so K4 holds along odd $n$ and remains open for even $n\ge4$. §15 logs version 2.1.

---

## 0. Claim ledger

| Label | Claim | Tag |
|---|---|---|
| Thm A | $\operatorname{Var}N_d\le C\,d^{m/2}$ for all $d\ge1$ | [proved] §7 |
| Thm B | $\operatorname{Var}N_d\ge c\,d^{m/2}$ for $d\ge d_0$ | [proved] §8 |
| Cor C | $\operatorname{Var}N_d\asymp d^{m/2}\asymp\mathbb EN_d$ | [proved], using the cited theorems (I5) of Gayet–Welschinger |
| Cor D | Theorems A, B hold for the number of components of $\mathbb RX\setminus Z(s_d)$ | [proved] §9 |
| Lemma 4.1 | $\sup_\xi N(\xi)<\infty$ for each $d$; $N$ is Borel | [proved] (Hardt) |
| Prop 5.1 | one- and two-point non-degeneracy, uniform in $d$ | [proved] (inputs (I3), (I4)) |
| Lemma 5.2 | jet-Gram lemma near the diagonal | [proved] |
| Lemmas 6.1–6.5 | discriminant: structure, area formula, null singular part, jumps $\le1$ | [proved] |
| Thm P | pivotal identity $\operatorname{Var}N=\int_0^1\Phi'$ in the general setting | [proved] (transplant of [KV] Thm B / N096) |
| Prop 7.2 | two-point Kac–Rice formula with non-identity one-point covariance | [proved] |
| K1 | Kostlan hypersurfaces of $\mathbb RP^m$: $\operatorname{Var}N\asymp n^{m/2}$ | [proved] (special case) |
| K2 | $m=2$: $\operatorname{Var}N(\mathbb S^2)=4\operatorname{Var}N(\mathbb RP^2)$ | [proved] |
| K3 | $m\ge3$: two components with connected preimage in $\mathbb S^m$ occur with positive probability ($n=4$) | [proved] |
| K4 | $m\ge3$: an exact relation between $\operatorname{Var}N(\mathbb S^m)$ and $\operatorname{Var}N(\mathbb RP^m)$ | [open] (not needed) |
| — | numerics | none by the constructor (no `code_A/`); independent evidence in `code_audit_A/` (audit §6): the limit $\det\hat S/\rho^{10}\to\frac1{12}$ of Lemma 5.2 for $m=2$, the middle and far range scan, and K1–K2 in 2400 Kostlan samples |

Every cited theorem is stated with its hypotheses in §2; the hypotheses are checked where the theorem is used. Theorems A, B, Corollaries
C, D and K1–K3 are verified (hostile audit and level-1 blind reconstruction; `AUDIT.md`).

---

## 1. Setting, normalization, notation

**Data.** $(X,c_X)$ is a smooth complex projective manifold of dimension $m\ge2$ with an anti-holomorphic involution, and
$\mathbb RX:=\operatorname{Fix}(c_X)\neq\emptyset$, a closed real-analytic submanifold of real dimension $m$. $(L,c_L)$ is an ample
holomorphic line bundle with a compatible real structure ($c_L$ fibrewise antilinear, covering $c_X$) and $h$ is a real Hermitian
metric ($c_L^*h=\bar h$) whose Chern curvature $R^L$ is positive.

**Normalization.** $\omega:=\frac i2R^L$, a Kähler form; $g:=\omega(\cdot,J\cdot)$; $dV_X:=\omega^m/m!$. (This is the convention of
[Let19]; [MM07, MM15, GW] use $\frac i{2\pi}R^L$. Replacing $\omega$ by $\lambda\omega$ multiplies $dV_X$, hence the $L^2$ product, by a
constant; this multiplies $s_d$ by a deterministic constant and does not change the law of $Z(s_d)$. It rescales $g$ by $\lambda$, which
changes only constants. So "the curvature volume form" may be read in either convention.) Since $c_X^*\omega=-\omega$, $c_X$ is a
$g$-isometry, so $\mathbb RX$ is totally geodesic. We keep the letter $g$ for the restriction to $\mathbb RX$, with geodesic distance
$\rho_g$ and volume $dV_g$; $\rho_g(x,y)=+\infty$ when $x,y$ lie in different components of $\mathbb RX$. The distance $d_X$ of $(X,g)$ enters
only through the decay estimate (I4); see "Distances on $\mathbb RX$" in §2.

**Rescaled metric.** $g_d:=d\,g$ on $\mathbb RX$, with distance $\rho_d=\sqrt d\,\rho_g$ and volume $dV_d=d^{m/2}dV_g$; so
$\operatorname{Vol}_{g_d}(\mathbb RX)=d^{m/2}\operatorname{Vol}_g(\mathbb RX)$. *Kostlan check:* for $(\mathbb CP^m,\mathcal O(1),h_{FS})$ with
the standard conjugation, $g$ on $\mathbb RP^m$ is the quotient of the round metric of the unit sphere ([Let19, §1, paragraph "The
Kostlan–Shub–Smale polynomials"]), so $(\mathbb RP^m,g_d)$ is the quotient of $\mathbb S^m(\sqrt d)$, which is the normalization of [KV].

**Sections.** $\mathbb RH^0(X,L^d):=\{s\in H^0(X,L^d):c_{L^d}\circ s=s\circ c_X\}$ has real dimension $D=D_d:=\dim_{\mathbb C}H^0(X,L^d)$ and
the Euclidean product $\langle s,t\rangle:=\int_Xh^d(s,t)\,dV_X$ [Let19, §2.1]. Fix an orthonormal basis $S_1,\dots,S_D$, put
$s_\xi:=\sum_j\xi_jS_j$ for $\xi\in\mathbb R^D$, and $s_d:=s_X$ with $X\sim N(0,I_D)$. For $x\in\mathbb RX$, $\mathbb RL^d_x$ denotes the
fixed line of $c_{L^d}$ in $L^d_x$; $h^d$ is real on it, and real sections take values in it along $\mathbb RX$.

**The count.** $N(\xi):=b_0\big(Z(s_\xi)\cap\mathbb RX\big)$ for every $\xi\in\mathbb R^D$ (finite by Lemma 4.1; $N(0)=b_0(\mathbb RX)$), and
$N_d:=N(X)$.

**Bergman kernel.** $E_d(x,y):=\sum_jS_j(x)\otimes S_j(y)^*$. For $x,y\in\mathbb RX$ it maps $\mathbb RL^d_y$ to $\mathbb RL^d_x$; $|E_d(x,y)|$
is its norm and $E_d(x,x)=\sum_j|S_j(x)|^2_{h^d}$. Put $c_d:=(d/\pi)^{m/2}$ and
$$\hat K(x,y):=\frac{|E_d(x,y)|}{\sqrt{E_d(x,x)E_d(y,y)}}\in[0,1].$$

**Real unit frames are parallel along $\mathbb RX$.** *If $\zeta$ is a section of $\mathbb RL^d$ over an open subset $U\subset\mathbb RX$ with
$|\zeta|_{h^d}=1$, then $\nabla_v\zeta=0$ for every $v\in TU$ ($\nabla$ the Chern connection).* Indeed, near each point of $U$, $\zeta$ is the restriction
of a real local section of $L^d$ (extend it smoothly to a section $\sigma$ near $U$ and take $\frac12(\sigma+c_{L^d}\circ\sigma\circ c_X)$). The Chern connection is real
[Let19, Lemma 3.4], so $\nabla_v\zeta(x)\in\mathbb RL^d_x$ for real $v$ [Let19, Rem. 3.3]; hence $\nabla_v\zeta=\lambda\zeta(x)$ with
$\lambda=h^d(\nabla_v\zeta,\zeta)\in\mathbb R$, and metric compatibility gives $0=v|\zeta|^2=2\lambda$. $\square$ This covers the real normal frames $\zeta_x$ of
(I2) and the frames $\zeta_\alpha$ of §6; on a connected open set two unit sections of $\mathbb RL^d$ differ by a constant sign. Consequently, for a real section $s$
and $f:=\langle s,\zeta\rangle$ on $\mathbb RX$, the covariant derivatives of $s$ in real directions are $\nabla^ks=(\nabla^{LC})^kf\otimes\zeta$, with
$\nabla^{LC}$ the Levi-Civita connection of $(\mathbb RX,g)$. All jets below are jets of such real functions; replacing $\zeta$ by $-\zeta$ changes
their sign.

**Normalized local field.** For $x\in\mathbb RX$ fix a $g$-orthonormal basis of $T_x\mathbb RX\cong\mathbb R^m$ and a unit vector
$\zeta^0_x\in\mathbb RL^d_x$. Put $E_x(u):=\exp_x(u/\sqrt d)$ for $u\in\mathbb R^m$, $|u|\le R_1$; this is the exponential map of
$(\mathbb RX,g_d)$ at $x$ in a $g_d$-orthonormal basis. Let $\zeta_x$ be the real normal frame of (I2) with $\zeta_x(x)=\zeta^0_x$. For a real
section $s$ put
$$[s]_x(u):=c_d^{-1}\big\langle s(E_xu),\zeta_x(E_xu)\big\rangle_{h^d},\qquad F_x:=[s_d]_x .$$
$F_x$ is a centred Gaussian field whose covariance $k_{d,x}(u,v):=c_d^{-2}E_d(u/\sqrt d,v/\sqrt d)$ is the Bergman kernel read in the real
normal trivialization (I2) (by (I1)). The *normalized 1-jet* is $\tilde U(x):=(F_x(0),\nabla F_x(0))\in\mathbb R^{m+1}$. Other choices replace it
by $\operatorname{diag}(\pm1,O)\tilde U(x)$ with $O\in O(m)$; by the parallel-frame fact, $\tilde U(x)$ is $c_d^{-1}$ times the value and the
$g_d$-gradient of $\langle s_d,\zeta\rangle$ at $x$ for any real unit frame $\zeta$.

**Two-point quantities.** For $x,y\in\mathbb RX$: $A_x:=\operatorname{Cov}\tilde U(x)$, $B(x,y):=\operatorname{Cov}(\tilde U(x),\tilde U(y))$,
$\Sigma_1(x,y):=\begin{pmatrix}A_x&B\\B^T&A_y\end{pmatrix}$ (the covariance of $(\tilde U(x),\tilde U(y))$),
$C(x,y):=A_x^{-1/2}BA_y^{-1/2}$, $\hat S(x,y):=I-C^TC$, with eigenvalues $0\le\hat\sigma_1\le\dots\le\hat\sigma_{m+1}\le1$ (since $\Sigma_1\ge0$). These
eigenvalues are $1$ minus the squared canonical correlations of $\tilde U(x)$ and $\tilde U(y)$; they do not change if $\tilde U(x)$ and $\tilde U(y)$
are replaced by $P\tilde U(x)$ and $Q\tilde U(y)$ with $P,Q$ invertible. Equivalently they are the roots of $\det(S_y-\sigma A_y)=0$, where
$S_y:=A_y-B^TA_x^{-1}B=\operatorname{Cov}(\tilde U(y)\mid\tilde U(x))$. Also $\det\Sigma_1=\det A_x\det A_y\det\hat S$, and $\hat\sigma_1\ge\det\hat S$.

---

## 2. Inputs from the literature, with hypotheses

Standing hypotheses of every input: those of §1 (in [Let19] with $\mathcal E$ the trivial real line bundle, rank $r=1\le m-1$).

**(I1) Covariance = Bergman kernel** [Let19, Prop. 2.6]. *For every $d$ and every standard Gaussian $s_d$ in $\mathbb RH^0$:
$\mathbb E[s_d(x)\otimes s_d(y)^*]=E_d(x,y)$ for $x,y\in X$.* By differentiation of the finite sum $E_d=\sum_jS_j\otimes S_j^*$, the covariances of
derivatives of $s_d$ are the corresponding derivatives of $E_d$.

**(I2) Real normal charts and trivializations** [Let19, §3.1]. Fix $R_X>0$ with $2R_X$ smaller than the injectivity radius of $(X,g)$. *For
$x\in\mathbb RX$, $\exp_x$ maps $B_{T_x\mathbb RX}(0,2R_X)$ diffeomorphically onto $B_{\mathbb RX}(x,2R_X)$ and agrees there with the exponential
map of $(\mathbb RX,g)$. Parallel transport for the Chern connection of $L^d$ along the radial geodesics $t\mapsto\exp_x(tz)$ of a unit vector
$\zeta^0\in\mathbb RL^d_x$ defines a unitary frame $\zeta_x$ of $L^d$ on $B_X(x,2R_X)$ which is real, so $\zeta_x(y)\in\mathbb RL^d_y$ for
$y\in\mathbb RX$.* In this trivialization $E_d(z,w)$ ($z,w\in B_{T_xX}(0,2R_X)$) denotes the number with
$E_d(\exp_xz,\exp_xw)\zeta_x(\exp_xw)=E_d(z,w)\,\zeta_x(\exp_xz)$; it is real for $z,w\in T_x\mathbb RX$.

**(I3) Near-diagonal expansion** [DLM06, Thm 4.18′] (in arXiv:math/0404494v2 the hand-labelled "Theorem 3.18′" following Theorem 3.18), in the form of [Let19, Thm 3.5] (proved there as a
weak form of [MM07, Thm 4.2.1] with $\mathcal F_1=0$). *There is $C'>0$ such that for every $p\in\mathbb N$ there is $C_p$ with: for all
$k\in\{0,\dots,p\}$, all $d\ge1$, all $x\in\mathbb RX$ and all $z,w\in B_{T_xX}(0,R_X)$,*
$$\Big\|D^k_{(z,w)}\Big(E_d(z,w)-\Big(\frac d\pi\Big)^m\frac{\exp\big(-\frac d2(\|z\|^2+\|w\|^2-2\langle z,w\rangle)\big)}{\sqrt{\varkappa(z)\varkappa(w)}}\Big)\Big\|
\le C_pd^{m+\frac p2-1}\big(1+\sqrt d(\|z\|+\|w\|)\big)^{2m+6+p}e^{-C'\sqrt d\|z-w\|}+O(d^{-\infty}),$$
*where $\varkappa$ is the density of $dV_X$ in the chart $\exp_x$, $\varkappa(z)=1+O(\|z\|^2)$ uniformly in $x$, and the constants and the
$O(d^{-\infty})$ term do not depend on $x,z,w,d$.* For $z,w$ real, $\|z\|^2+\|w\|^2-2\langle z,w\rangle=\|z-w\|^2$. Only the fact that the errors of
Lemma 3.1 below tend to $0$ uniformly in $x$ is used later; the rate $1/d$ is not needed.

**(I4) Exponential decay** [MM15], in the form of [Let19, Thm 3.9] but with the distance of $X$. [MM15, Thm 0.1] assumes a complete manifold
with bounded geometry and $iR^L(\cdot,J\cdot)>\varepsilon g^{TX}$; both hold for compact Kähler $X$ with $g^{TX}=g$. The case of the orthogonal
projection onto $H^0(X,L^p)$ is the theorem of the subsection "Theorem 0.1 in the holomorphic case" of [MM15] (Theorem 3.1 in arXiv:1310.3776,
whose sections are numbered from $0$; cited as "thm. 5" in [Let19]): for Kähler $g^{TX}$ the operator $\sqrt2(\bar\partial+\bar\partial^*)$ is a Dirac
operator whose kernel is $H^0$ for $p$ large. *There are $C'>0$ and $d_{MM}$ such that for every $k$ there is $C_k$ with*
$$\|E_d(x,y)\|_{\mathcal C^k}\le C_kd^{m+k/2}e^{-C'\sqrt d\,d_X(x,y)}\qquad(d\ge d_{MM},\ x,y\in\mathbb RX),$$
*where $d_X$ is the Riemannian distance of $(X,g)$.* Here $\|\cdot\|_{\mathcal C^k}$ is the maximum of the norms (from $h^d$ and $g$) of the derivatives
of order $\le k$ in both variables, in real directions, for the Chern connection and the Levi-Civita connection of $(\mathbb RX,g)$; this is at most
the norm of [MM15], since the Levi-Civita connection of $\mathbb RX$ is the restriction of that of $X$. [Let19, Thm 3.9] writes the geodesic
distance $\rho_g$ of $\mathbb RX$ in place of $d_X$. That reading is correct up to the constant in the exponent for points of one component
((DX2) below), but not for points of different components, where $\rho_g=+\infty$; we use only the form above.

**Distances on $\mathbb RX$.** Let $\iota_X>0$ be the injectivity radius of $(X,g)$ (so $2R_X<\iota_X$ in (I2)).
- (DX1) *If $x,y\in\mathbb RX$ and $d_X(x,y)<\iota_X$, then $x,y$ lie in the same component of $\mathbb RX$ and $d_X(x,y)=\rho_g(x,y)$.* The minimizing
  geodesic $\gamma$ of $X$ from $x$ to $y$ is unique; $c_X\circ\gamma$ is a geodesic from $x$ to $y$ of the same length, so $c_X\circ\gamma=\gamma$ and
  $\gamma\subset\operatorname{Fix}(c_X)=\mathbb RX$. Hence $\rho_g(x,y)\le\operatorname{length}(\gamma)=d_X(x,y)\le\rho_g(x,y)$. So every statement in
  charts of $g$-radius $<\iota_X$ (all of §3 and §5) is the same for both distances.
- (DX2) *There is $K\ge1$ with $\rho_g(x,y)\le K\,d_X(x,y)$ whenever $x,y$ lie in the same component of $\mathbb RX$.* If $d_X(x,y)<\iota_X$ use (DX1);
  otherwise $\rho_g(x,y)\le\operatorname{diam}_{\rho_g}(\text{component})\le(\operatorname{diam}_{\rho_g}(\text{component})/\iota_X)\,d_X(x,y)$. So
  $K:=\max\{1,\ \max_{\text{components}}\operatorname{diam}_{\rho_g}/\iota_X\}$ works (finitely many compact components).
- (DX3) *$\delta_0:=\inf\{d_X(x,y):x,y\text{ in different components of }\mathbb RX\}\ge\iota_X>0$*, by (DX1). (If $\mathbb RX$ is connected there are no
  such pairs.)

Put $c_*:=C'/K\le C'$, and for $x,y\in\mathbb RX$ let $\hat\rho_d(x,y):=\rho_d(x,y)$ if $x,y$ lie in the same component of $\mathbb RX$ and
$\hat\rho_d(x,y):=\sqrt d\,\delta_0$ otherwise. By (DX2) and (DX3),
$$e^{-C'\sqrt d\,d_X(x,y)}\le e^{-c_*\hat\rho_d(x,y)}\qquad(x,y\in\mathbb RX).\tag{2.1}$$
For cross-component pairs the right side is $e^{-c_*\delta_0\sqrt d}$, which is smaller than every negative power of $d$. Below it is only ever
multiplied by polynomially many factors: at most $Cd^{m/2}$ sites, and volumes $\operatorname{Vol}_{g_d}(\mathbb RX)=d^{m/2}\operatorname{Vol}_g(\mathbb RX)$.

**(I5) Expected number of components.** [GW16, Theorem 1.1] (journal numbering, J. Eur. Math. Soc. 18 (2016); Theorem 1 in arXiv:1207.1579,
which writes $b_i$ for the Morse numbers): *if $X$ is a smooth real projective
manifold of dimension $n>0$ and $(L,h)$ a real Hermitian line bundle of positive curvature, then
$\limsup_{d\to\infty}d^{-n/2}\mathbb E(m_i)\le\frac1{\sqrt\pi}e_{\mathbb R}(i,n-1-i)\operatorname{Vol}_h(\mathbb RX)$*, where $m_i$ is the $i$-th Morse
number of $Z(s_d)\cap\mathbb RX$ (the infimum over Morse functions of the number of critical points of index $i$). Since $b_0\le m_0$, this
gives $\mathbb EN_d\le C\,d^{m/2}$ for $d\ge d_0$, hence for all $d\ge1$ by Lemma 4.1. [GW14, Corollary 1.0.3] (arXiv:1303.3035; Corollary
1.3 in J. London Math. Soc. 90 (2014)): *under the same hypotheses, $\liminf_{d\to\infty}d^{-n/2}\mathbb E(b_i)\ge c_n\operatorname{Vol}_h(\mathbb RX)$
with $c_n>0$ depending only on $n$, for every $i\in\{0,\dots,n-1\}$.* With $i=0$ and $\mathbb RX\neq\emptyset$: $\mathbb EN_d\ge c\,d^{m/2}$ for
$d\ge d_0$. (Both papers use the Gaussian measure of the $L^2$ product with a volume form of their choice; by the scaling remark in §1 the
law of $Z(s_d)$ is the same.)

**(I6) Real algebraic geometry** [BCR98]. Hardt's triviality theorem [BCR98, Thm 9.3.2]: *for a continuous semialgebraic map
$f:S\to\mathbb R^k$ there is a finite partition of $\mathbb R^k$ into semialgebraic sets $B_l$ over each of which $f$ is semialgebraically
trivial* (so the fibres over $B_l$ are all homeomorphic). A semialgebraic set has finitely many connected components [BCR98, Thm 2.4.4].
$\mathbb RP^n$ is semialgebraically homeomorphic to a real algebraic subset of a Euclidean space, via $[y]\mapsto yy^T/|y|^2$ [BCR98, Thm 3.4.4].
(These theorem numbers were confirmed in the audit, §2 (I6).)
Kodaira's embedding theorem: $L^k$ is very ample for all $k\ge k_0$.

**(I7) Verified results of this repository.**
- **[KV]** `targets/kostlan-variance/constructor_A.md`, which passed hostile audit and blind reconstruction
  (`targets/kostlan-variance/AUDIT.md`). Used: Lemma 3.5′.E (Ehresmann with boundary), Lemma 3.5′.G (gluing), the model facts (M1)–(M3)
  and the case analysis ($\alpha$)–($\delta$) of Step 4 of Lemma 3.5′ (local topology in a Morse ball, valid in every dimension), Lemma 3.6
  and §4 (the N096 BV/heat-flow argument, which uses only the properties listed in Theorem P below), Lemma 5.1 (Gaussian disintegration
  on a kernel) and Lemma 5.4′ (a linear-algebra bound).
- **[KVL-B]** `targets/kostlan-variance-lower/blind_reconstruction_A.md`, the second proof in the verified record of N094 item (1)(b)
  (`targets/kostlan-variance-lower/AUDIT.md`). Used: Steps 2–8 and Lemma D, with the replacements listed in §8, and the Kac–Rice tools
  stated there (from [AW09]).

---

## 3. Rescaled charts and peak sections

Throughout, "for $d\ge d_*$" means for $d$ larger than a threshold depending only on the data and on the displayed parameters.

**Lemma 3.1 (charts).** For every $k\in\mathbb N$ and $R_1\ge1$ there are $C_{k,R_1}$ and $d_{k,R_1}$ such that for $d\ge d_{k,R_1}$ and every
$x\in\mathbb RX$:
- (a) $\|k_{d,x}-k_{BF}\|_{\mathcal C^k(\bar B(0,R_1)^2)}\le C_{k,R_1}/d$, where $k_{BF}(u,v):=e^{-|u-v|^2/2}$ (chart derivatives in $u,v\in\mathbb R^m$);
- (b) $E_x^*g_d=(\delta_{ij}+\epsilon_{ij}(u))$ on $\bar B(0,R_1)$ with $\|\epsilon_{ij}\|_{\mathcal C^k}\le C_{k,R_1}/d$. Hence
  $(1-C/d)|\eta|\le|dE_x(u)\eta|_{g_d}\le(1+C/d)|\eta|$; $E_x$ is a diffeomorphism onto $\bar B_{g_d}(x,R_1)$ with $\rho_d(x,E_xu)=|u|$; for
  $|u|,|v|\le R_1/3$, $(1+C/d)^{-1}|u-v|\le\rho_d(E_xu,E_xv)\le(1+C/d)|u-v|$; $E_x(B(u,s))\supset B_{g_d}(E_xu,s/2)$ for $|u|\le R_1/3$,
  $s\le1$; and the density of $dV_d$ in the chart is $1+O(1/d)$.

*Proof.* (a) Apply (I3) with $p=k$ (separately for each order $k$, as in [Let19, Cor. 3.7]) at $z=u/\sqrt d$, $w=v/\sqrt d$, which lie in
$B(0,R_X)$ once $d\ge(R_1/R_X)^2$. Since $\partial_u=d^{-1/2}\partial_z$, multiplying by $c_d^{-2}=(\pi/d)^m$ turns the right side of (I3) into
$C_k\pi^md^{-1}(1+2R_1)^{2m+6+k}+O(d^{-\infty})$. In the main term, $c_d^{-2}(d/\pi)^me^{-d\|z-w\|^2/2}=e^{-|u-v|^2/2}$, and
$\varkappa(u/\sqrt d)^{-1/2}=1+O(|u|^2/d)$ with $u$-derivatives of order $j\ge1$ bounded by $C_jd^{-1}$ (for $j=1$ it is
$d^{-1/2}\cdot O(|u|/\sqrt d)$; for $j\ge2$ it is $O(d^{-j/2})$), uniformly in $x$. (b) In $g$-normal coordinates $z$ at $x$,
$g_{ij}(z)=\delta_{ij}+O(|z|^2)$ with all derivatives bounded uniformly in $x$ (compactness). With $u=\sqrt dz$,
$(E_x^*g_d)_{ij}(u)=g_{ij}(u/\sqrt d)$, whose $\beta$-th $u$-derivative is $d^{-|\beta|/2}(\partial^\beta g_{ij})(u/\sqrt d)=O(1/d)$. The metric
statements follow as in [KVL-B] Lemma A(b): a $g_d$-minimizing geodesic between points of $B_{g_d}(x,R_1/3)$ has length
$\le\frac23R_1(1+C/d)$ and stays in $B_{g_d}(x,R_1)$, so it can be pulled back. $\square$ [proved]

**Lemma 3.2 (chart derivatives versus covariant derivatives).** For a real section $s$ and $y\in\mathbb RX$ put
$\|s\|_{a,(y)}:=c_d^{-1}\sum_{k\le a}d^{-k/2}|\nabla^ks(y)|_{h^d,g}$ (real directions). For every $a,R_1$ there is $C$ such that for
$d\ge d_{a,R_1}$, $x\in\mathbb RX$, $|u|\le R_1$:
$\ C^{-1}\|s\|_{a,(E_xu)}\le\sum_{|\alpha|\le a}|\partial^\alpha_u[s]_x(u)|\le C\|s\|_{a,(E_xu)}$.

*Proof.* By the parallel-frame fact (§1), $\nabla^ks=(\nabla^{LC})^kf\otimes\zeta_x$ with $f=\langle s,\zeta_x\rangle$ along $\mathbb RX$. In the chart
$E_x$, the Christoffel symbols of $E_x^*g_d$ are $O(1/d)$ with all derivatives (Lemma 3.1(b)), so the $g_d$-covariant derivatives of $f\circ E_x$
of order $\le a$ are the chart derivatives plus combinations of lower chart derivatives with coefficients $O(1/d)$, and conversely. Finally
$|\nabla^k_{g_d}f|_{g_d}=d^{-k/2}|\nabla^k_gf|_g$. $\square$ [proved]

**Lemma 3.3 (peak sections).** For $q\in\mathbb RX$ and a unit $\zeta^0_q\in\mathbb RL^d_q$ put $Y(q):=(\langle S_j(q),\zeta^0_q\rangle)_{j\le D}$, so that
$|Y(q)|^2=E_d(q,q)$, and $\hat Y(q):=Y(q)/|Y(q)|$, $\varphi_q:=s_{\hat Y(q)}=E_d(\cdot,q)\zeta^0_q/\sqrt{E_d(q,q)}$. For $d\ge d_*$:
- (a) $E_d(q,q)=c_d^2(1+O(1/d))$ uniformly in $q$;
- (b) $[\varphi_q]_q(u)=k_{d,q}(u,0)/\sqrt{k_{d,q}(0,0)}$, so $\|[\varphi_q]_q-e^{-|u|^2/2}\|_{\mathcal C^k(\bar B(0,R_1))}\le C_{k,R_1}/d$;
- (c) for every $a$: $\|\varphi_q\|_{a,(y)}\le C_ae^{-c_*\hat\rho_d(y,q)}$ for all $y\in\mathbb RX$, with $c_*=C'/K$ and $\hat\rho_d$ as in (2.1); and
  $|\partial^\alpha_u[\varphi_q]_x(u)|\le C_{a,R_1}e^{-c_*\hat\rho_d(x,q)}$ for $|\alpha|\le a$, $|u|\le R_1$;
- (d) $\langle\hat Y(p),\hat Y(q)\rangle=\pm\hat K(p,q)$ and $\hat K(p,q)\le Ce^{-c_*\hat\rho_d(p,q)}$.

*Proof.* (a) is (a) of Lemma 3.1 at $u=v=0$. (b) $\langle\varphi_q(y),\zeta_q(y)\rangle=\langle E_d(y,q)\zeta^0_q,\zeta_q(y)\rangle/|Y(q)|$, which in the
trivialization at $q$ is $E_d(u/\sqrt d,0)/\sqrt{E_d(0,0)}$; divide by $c_d$. (c) $\nabla^k_y\varphi_q(y)=(\nabla^k_yE_d)(y,q)\zeta^0_q/\sqrt{E_d(q,q)}$,
so by (I4), (2.1) and (a), $c_d^{-1}d^{-k/2}|\nabla^k\varphi_q(y)|\le\sqrt2\,C_kd^{m}e^{-C'\sqrt d\,d_X(y,q)}/c_d^2\le\sqrt2\,\pi^mC_ke^{-c_*\hat\rho_d(y,q)}$. The
chart bound follows from Lemma 3.2 and $\hat\rho_d(E_xu,q)\ge\hat\rho_d(x,q)-R_1(1+C/d)$ ($E_xu$ lies in the component of $x$; within one component
this is the triangle inequality, and across components $\hat\rho_d(E_xu,q)=\hat\rho_d(x,q)=\sqrt d\,\delta_0$).
(d) $\langle\hat Y(p),\hat Y(q)\rangle=\langle E_d(p,q)\zeta^0_q,\zeta^0_p\rangle/|Y(p)||Y(q)|$; use (I4) with $k=0$, (2.1) and (a). $\square$ [proved]

**Packing (3.4).** There are $c_V,C_V,s_0>0$ with $c_Vs^m\le\operatorname{Vol}_{g_d}(B_{g_d}(y,s))$ for $s\le s_0\sqrt d$ and
$\operatorname{Vol}_{g_d}(B_{g_d}(y,s))\le C_Vs^m$ for all $s>0$, uniformly in $y$ and $d$ (scale the corresponding facts for the compact
manifold $(\mathbb RX,g)$). Let $1\le R\le s_0\sqrt d$ and let $p_1,\dots,p_k$ be pairwise $R$-separated for $\rho_d$ (points of different components
are separated automatically). The balls $B(p_j,R/2)$ are disjoint, so $\#\{j:\rho_d(x,p_j)<l\}\le C(1+l/R)^m$ for all $x$ and $l\ge0$, and
$k\le C\,d^{m/2}$. With Lemma 3.3(c)–(d), for every $a$ and $R\ge R_a$, and for $d\ge d_a(R)$:
$$\textstyle\sum_j\|\varphi_{p_j}\|_{a,(y)}\le C_a,\qquad \sum_{j:\rho_d(p_j,x)\ge R}\|[\varphi_{p_j}]_x\|_{\mathcal C^a(\bar B(0,8))}\le C_ae^{-c_*R/2},\qquad
\sum_{j\ne i}\hat K(p_i,p_j)\le Ce^{-c_*R/2}.\tag{3.4}$$
For the sites in the component of the base point ($y$, $x$ or $p_i$), sum the bounds of Lemma 3.3 over the shells $\{l\le\rho_d<l+1\}$. The sites
in other components contribute at most $C_a\,k\,e^{-c_*\delta_0\sqrt d}\le C_ad^{m/2}e^{-c_*\delta_0\sqrt d}$ (by (2.1)). This is bounded in $d$, so the
first bound holds for all $d\ge d_*$; it is at most $e^{-c_*R/2}$ once $d\ge d_a(R)$, which gives the other two. Likewise
$\int_{\mathbb RX}c_d^{-1}|\varphi_q(y)|\,dV_d(y)\le C$ for every $q$ and $d\ge d_*$. On the component of $q$, sum the bound of Lemma 3.3(c) over the shells
$\{l\le\rho_d(y,q)<l+1\}$, of volume $\le C_V(l+1)^m$. The other components contribute at most
$Ce^{-c_*\delta_0\sqrt d}\operatorname{Vol}_{g_d}(\mathbb RX)\le Cd^{m/2}e^{-c_*\delta_0\sqrt d}\le C$. [proved]

---

## 4. A priori finiteness (replaces Milnor's bound)

**Lemma 4.1.** For every $d\ge1$: $M_d:=\sup_{\xi\in\mathbb R^D}N(\xi)<\infty$, and $\xi\mapsto N(\xi)$ is Borel (constant on each set of a finite
semialgebraic partition of $\mathbb R^D$).

*Proof.* If $D=0$ there is nothing to prove. By (I6) choose $j\ge1$ with $L^{jd}$ very ample, let $T_1,\dots,T_{D'}$ be an orthonormal basis of
$\mathbb RH^0(X,L^{jd})$ (it is also a complex basis of $H^0(X,L^{jd})$) and $\iota=[T_1:\dots:T_{D'}]:X\to\mathbb CP^{D'-1}$ the Kodaira
embedding. Since the $T_i$ are real, $\iota\circ c_X=\overline{\iota}$. Hence the projective variety $\iota(X)$ is invariant under conjugation,
its homogeneous ideal is generated by real polynomials, and $V:=\iota(X)\cap\mathbb RP^{D'-1}$ is a real algebraic set. Moreover
$V=\iota(\mathbb RX)$: if $\iota(x)$ is real then $\iota(c_Xx)=\overline{\iota(x)}=\iota(x)$, so $c_Xx=x$ by injectivity. For $s\in\mathbb RH^0(X,L^d)$,
$s^j\in\mathbb RH^0(X,L^{jd})$, so $s^j=\sum_ia_i(s)T_i$ with $a_i(s)=\langle s^j,T_i\rangle$ a polynomial in the coordinates $\xi$ of $s$. Since
$Z(s)\cap\mathbb RX=Z(s^j)\cap\mathbb RX$, $\iota$ maps $Z(s_\xi)\cap\mathbb RX$ homeomorphically onto $V\cap\{[y]:\sum_ia_i(\xi)y_i=0\}$. Realize
$\mathbb RP^{D'-1}$ as the real algebraic set $\{P=yy^T/|y|^2\}\subset\operatorname{Sym}(D')$ (I6); there the condition reads $a(\xi)^TPa(\xi)=0$. So
$\mathcal F:=\{(\xi,P):P\in V,\ a(\xi)^TPa(\xi)=0\}$ is real algebraic, and its fibre over $\xi$ under the projection is homeomorphic to
$Z(s_\xi)\cap\mathbb RX$. By Hardt's theorem (I6) there is a finite semialgebraic partition $\mathbb R^D=\bigcup_lB_l$ with homeomorphic fibres
over each $B_l$; each fibre, a compact semialgebraic set, has finitely many components. Hence $N$ is constant on each $B_l$, takes finitely
many values, and is Borel. $\square$ [proved]

Consequently $N_d$ is a bounded random variable and $\operatorname{Var}N_d\le M_d^2<\infty$ for every $d$. Only finiteness for each fixed $d$ is
used below.

---

## 5. Uniform one- and two-point non-degeneracy

**Lemma 5.3 (Bargmann–Fock).** Let $F$ be the centred Gaussian field on $\mathbb R^m$ with covariance $k_{BF}(u,v)=e^{-|u-v|^2/2}$. Then:
(i) for $v\neq0$ the law of $(F(0),\nabla F(0),F(v),\nabla F(v))$ is non-degenerate; (ii) for a unit vector $e$, with $\partial_1:=\partial_e$ and
$\partial_\perp$ the derivatives in an orthonormal basis of $e^\perp$, the law of
$(F,\partial_1F,\partial_\perp F,\partial_1\partial_\perp F,\partial_1^2F,\partial_1^3F)(0)\in\mathbb R^{2m+2}$ is non-degenerate; (iii) the law of the 2-jet
$(F,\nabla F,\nabla^2F)(0)$ is non-degenerate.

*Proof.* $k_{BF}(u,v)=\int e^{i\langle\lambda,u-v\rangle}d\mu(\lambda)$ with $\mu=N(0,I_m)$, whose support is $\mathbb R^m$. A real combination
$\sum_\alpha c_\alpha\partial^\alpha F(0)+\sum_\beta c'_\beta\partial^\beta F(v)$ has variance
$\int|\sum_\alpha c_\alpha(i\lambda)^\alpha+e^{i\langle\lambda,v\rangle}\sum_\beta c'_\beta(i\lambda)^\beta|^2d\mu$, so it vanishes a.s. only if the
continuous integrand vanishes on $\mathbb R^m$. (i) $a+ib\cdot\lambda+(c+id\cdot\lambda)e^{i\langle\lambda,v\rangle}\equiv0$. Write $\lambda=t\hat v+w$ with
$w\perp v$. For fixed $w$ this is $P(t)+Q(t)e^{it|v|}=0$ with $P,Q$ affine in $t$; if $Q\not\equiv0$, the periodic non-constant function
$e^{it|v|}$ would equal the rational function $-P/Q$ off one point, which is impossible. So $Q\equiv0$ for every $w$, i.e. $c=0$ and $d=0$;
then $P\equiv0$ gives $a=0$, $b=0$. (ii) $a_0+i(a_1\lambda_1+a_\perp\cdot\lambda_\perp)-\lambda_1(b_\perp\cdot\lambda_\perp)-b_2\lambda_1^2-ib_3\lambda_1^3\equiv0$
forces all coefficients to vanish, since the monomials $1,\lambda_j,\lambda_1\lambda_j\ (j\ge2),\lambda_1^2,\lambda_1^3$ are distinct. (iii) Likewise with
the monomials of degree $\le2$. $\square$ [proved]

**Lemma 5.2 (jet-Gram lemma).** There are $d_2$, $r_0\in(0,1]$, $c_0>0$ such that for $d\ge d_2$, $x\in\mathbb RX$ and $y=E_x(\rho e)$ with $|e|=1$,
$0<\rho\le r_0$ (so $\rho=\rho_d(x,y)$):
$$\det\hat S(x,y)\ge c_0\,\rho^{2m+6},\qquad\hat\sigma_2(x,y)\ge c_0\,\rho^2 .$$

*Proof.* Work in the chart at $x$ with $F:=F_x$, rotate coordinates so that $e=e_1$, and write $\partial_1=\partial_e$,
$\partial_\perp=(\partial_2,\dots,\partial_m)$. Put $U_0:=(F,\partial_1F,\partial_\perp F)(0)$ and $U'_\rho:=(F,\partial_1F,\partial_\perp F)(\rho e)$. Define the
divided differences
$$\varphi_\perp:=\frac{\partial_\perp F(\rho e)-\partial_\perp F(0)}\rho=\int_0^1\partial_1\partial_\perp F(s\rho e)\,ds,\qquad
\varphi_2:=\frac{2\big(F(\rho e)-F(0)-\rho\,\partial_1F(0)\big)}{\rho^2}=2\int_0^1(1-s)\,\partial_1^2F(s\rho e)\,ds,$$
$$\varphi_3:=-\frac{12}{\rho^3}\Big(F(\rho e)-F(0)-\frac\rho2\big(\partial_1F(0)+\partial_1F(\rho e)\big)\Big)=6\int_0^1s(1-s)\,\partial_1^3F(s\rho e)\,ds$$
(the last identity is the trapezoid rule with remainder, $h(1)-h(0)-\frac12(h'(0)+h'(1))=-\frac12\int_0^1s(1-s)h'''(s)ds$ for
$h(s)=F(s\rho e)$). Put $\Upsilon_\rho:=(\varphi_\perp,\varphi_2,\varphi_3)\in\mathbb R^{m+1}$, extended to $\rho=0$ by
$\Upsilon_0:=(\partial_1\partial_\perp F,\partial_1^2F,\partial_1^3F)(0)$. Solving,
$$\partial_\perp F(\rho e)=\partial_\perp F(0)+\rho\varphi_\perp,\quad F(\rho e)=F(0)+\rho\,\partial_1F(0)+\tfrac{\rho^2}2\varphi_2,\quad
\partial_1F(\rho e)=\partial_1F(0)+\rho\varphi_2+\tfrac{\rho^2}6\varphi_3 .$$
So $(U_0,U'_\rho)=T_\rho(U_0,\Upsilon_\rho)$ with $T_\rho=\begin{pmatrix}I&0\\ \ast&\Lambda_\rho\end{pmatrix}$, where $\Lambda_\rho$ (rows $F,\partial_1,\partial_\perp$;
columns $\varphi_2,\varphi_3,\varphi_\perp$) is lower triangular with diagonal $(\rho^2/2,\rho^2/6,\rho,\dots,\rho)$. Hence $\det T_\rho=\rho^{m+3}/12$ and
$$\det\operatorname{Cov}(U_0,U'_\rho)=12^{-2}\rho^{2m+6}\det G_d(\rho),\qquad G_d(\rho):=\operatorname{Cov}(U_0,\Upsilon_\rho).$$
The entries of $G_d(\rho)$ are integrals over $s,s'\in[0,1]$ of chart derivatives of $k_{d,x}$ of order $\le3$ in each variable, at points of
$\bar B(0,1)^2$; their $\rho$-derivatives involve derivatives of order $\le4$ in each variable. By Lemma 3.1(a) (with $k=8$, $R_1=8$):
$\|G_d(\rho)-G_d(0)\|\le C_4\rho$ for $0\le\rho\le1$, $\|G_d(\rho)\|\le C_G$, and $\|G_d(0)-G_{BF}(0)\|\le C/d$, where
$G_{BF}(0)$ is the covariance of the vector of Lemma 5.3(ii). Let $\lambda_0:=\lambda_{\min}(G_{BF}(0))>0$ (Lemma 5.3(ii); it does not depend on
$e$, by rotation invariance of $k_{BF}$). For $d\ge d_2$, $\lambda_{\min}(G_d(0))\ge\lambda_0/2$, so with $r_0:=\min(1,\lambda_0/(4C_4))$:
$\lambda_{\min}(G_d(\rho))\ge\lambda_0/4$ and $\det G_d(\rho)\ge(\lambda_0/4)^{2m+2}$ for $\rho\le r_0$.

Now $(F(\rho e),\nabla F(\rho e))=L\,\tilde U(y)$ with $L=\operatorname{diag}(\pm1,dE_x(\rho e)^T)$, $|\det L|\in[\frac12,2]$ (Lemma 3.1(b); $\zeta_x$ is a real
unit frame at $y$), and $U_0$ is $\tilde U(x)$ up to a rotation. So $\det\Sigma_1(x,y)\ge\frac14\cdot12^{-2}\rho^{2m+6}(\lambda_0/4)^{2m+2}$, and
$\det\hat S=\det\Sigma_1/(\det A_x\det A_y)$ with $A_x,A_y\le2I$ (Prop. 5.1(a) below, whose proof does not use this lemma). This proves the
first bound.

For $\hat\sigma_2$, use the invariance in §1: $\hat\sigma_1\le\hat\sigma_2\le\dots$ are the roots of $\det(S'-\sigma A')=0$ with
$S':=\operatorname{Cov}(U'_\rho\mid U_0)$, $A':=\operatorname{Cov}(U'_\rho)\le2I$. By Courant–Fischer for this pencil,
$\hat\sigma_2\ge\min\{a^TS'a/a^TA'a:\ a\in W_0\setminus0\}$ with the hyperplane $W_0:=\{a=(a_F,a_1,a_\perp):a_F=0\}$. For $a\in W_0$,
$a\cdot U'_\rho=(\text{a linear function of }U_0)+\rho\,b\cdot\Upsilon_\rho$ with $b:=(a_\perp,a_1,a_1\rho/6)$, $|b|\ge|a|$. So
$a^TS'a=\rho^2\,b^T\operatorname{Cov}(\Upsilon_\rho\mid U_0)\,b\ge\rho^2\frac{\lambda_0}4|a|^2$: the conditional covariance is a Schur complement of
$G_d(\rho)$, so its smallest eigenvalue is at least $\lambda_{\min}(G_d(\rho))$. Hence $\hat\sigma_2\ge\rho^2\lambda_0/8$. $\square$ [proved]

**Proposition 5.1 (uniform non-degeneracy).** There are $d_1$, $C_1$ and $c_1>0$ such that for $d\ge d_1$ and $x\neq y$ in $\mathbb RX$, with
$\rho:=\rho_d(x,y)\in(0,\infty]$ ($\rho=\infty$ for points of different components) and $\hat\rho:=\hat\rho_d(x,y)$ as in (2.1):
- (a) $\|A_x-I\|\le C_1/d\le\frac1{2m}$; in particular $\frac12I\le A_x\le2I$, and $\det\operatorname{Cov}(\nabla F_x(0)\mid F_x(0))\in[\frac12,2]$;
- (b) $\|B(x,y)\|+\|C(x,y)\|+\hat K(x,y)\le C_1e^{-c_*\hat\rho}$;
- (c) $\hat\sigma_2(x,y)\ge c_1\min(\rho,1)^2$;
- (d) $\det\hat S(x,y)\ge c_1\min(\rho,1)^{2m+6}$; in particular $\Sigma_1(x,y)>0$ (full rank $2m+2$ of the pair of 1-jets).

*Proof.* (a) The entries of $A_x$ are chart derivatives of $k_{d,x}$ at $(0,0)$ of order $\le1$ in each variable; for $k_{BF}$ they give
$I_{m+1}$. Apply Lemma 3.1(a), and take $d_1\ge2mC_1$. Then the eigenvalues of $A_x$ lie in $[1-\frac1{2m},1+\frac1{2m}]\subset[\frac12,2]$. The
inverse of the Schur complement $S:=\operatorname{Cov}(\nabla F_x(0)\mid F_x(0))$ is the $\nabla\nabla$ block of $A_x^{-1}$, a compression of $A_x^{-1}$. So the
eigenvalues of $S^{-1}$ lie in $[(1+\frac1{2m})^{-1},(1-\frac1{2m})^{-1}]$, and those of the $m\times m$ matrix $S$ in $[1-\frac1{2m},1+\frac1{2m}]$. Hence
$\det S\in[(1-\frac1{2m})^m,(1+\frac1{2m})^m]\subset[\frac12,e^{1/2}]\subset[\frac12,2]$, by Bernoulli's inequality and $1+t\le e^t$. (b) The entries of $B(x,y)$
are $c_d^{-2}d^{-(a+b)/2}$ times derivatives of $E_d$ of order $a\le1$ in $x$ and $b\le1$ in $y$, applied to unit real vectors. (I4) with $k=a+b$,
applied to each entry, bounds it by $c_d^{-2}d^{-(a+b)/2}C_{a+b}d^{m+(a+b)/2}e^{-C'\sqrt d\,d_X(x,y)}\le\pi^mC_{a+b}e^{-c_*\hat\rho}$, by (2.1). Then use (a)
for $C$, and note that $\hat K(x,y)=|B_{11}|/\sqrt{(A_x)_{11}(A_y)_{11}}\le2|B_{11}|$.

*Far range.* Let $R_0\ge1$ be such that $C_1e^{-c_*R_0}\le\frac12$, and take $d_1\ge(R_0/\delta_0)^2$. If $\hat\rho\ge R_0$, then $\|C\|\le\frac12$, so
$\hat S\ge\frac34I$, which gives (c) and (d) there. This covers every pair of points in different components, where $\hat\rho=\sqrt d\,\delta_0\ge R_0$.
Otherwise $x,y$ lie in one component and $\rho=\hat\rho<R_0$.

*Middle range* $r_0\le\rho\le R_0$ ($r_0$ from Lemma 5.2). Then $y=E_x(v)$ with $|v|=\rho$. The covariance $G_d(v)$ of
$(F_x(0),\nabla F_x(0),F_x(v),\nabla F_x(v))$ consists of derivatives of $k_{d,x}$ of order $\le1$ in each variable, so by Lemma 3.1(a) (with
$R_1=R_0+1$) it is within $C/d$ of the Bargmann–Fock matrix $G_{BF}(v)$. The latter is positive definite for $v\neq0$ (Lemma 5.3(i)),
continuous, and depends only on $|v|$, so $c_{mid}:=\min_{r_0\le|v|\le R_0}\det G_{BF}(v)>0$ and $\det G_d(v)\ge c_{mid}/2$ for $d$ large. As in
Lemma 5.2, $\det\Sigma_1(x,y)\ge\frac14\det G_d(v)$, and with $\det A_x,\det A_y\le2^{m+1}$, $\det\hat S\ge2^{-2m-5}c_{mid}$; also
$\hat\sigma_2\ge\hat\sigma_1\ge\det\hat S$.

*Near range* $\rho\le r_0$: Lemma 5.2. Combining the three ranges gives (c) and (d). $\square$ [proved]

*Remark.* (d) is the analogue of [KVL-B] Lemma C, uniformly down to the diagonal; (c) is the analogue of [KV] Lemmas 6.2–6.3. Near the
diagonal $\hat\sigma_1$ is much smaller than $\rho^2$ (for Kostlan it is $\asymp\rho^6$, [KV] after Lemma 5.4′), so the time integral must use
$\hat\sigma_2$ (Lemma 7.4); (d) is used only for the full rank in Lemma 6.3 and in §8.

*Remark (the threshold $d_1$ cannot be removed).* Take $X=\mathbb CP^1\times\mathbb CP^1$ with the standard real structure, $L=\mathcal O(1,2)$ and $d=2$, so
$L^d=\mathcal O(2,4)$ and $\mathbb RX=\mathbb RP^1\times\mathbb RP^1$ is a torus. On a coordinate circle $\mathbb RP^1\times\{t\}$ every real section restricts to a
binary quadric in the first pair of variables, an element of a 3-dimensional space. For $p\ne q$ on that circle, the values and derivatives along the
circle at $p$ and $q$ are four linear forms on that space, hence linearly dependent, and $\Sigma_1(p,q)$ is singular. The audit's numerics (§6
there) find $\det\hat S\equiv0$ along this direction for $d=2$. So Prop. 5.1 genuinely needs $d\ge d_1$, and the use of Lemma 4.1 for $d<d_1$ in the
proof of Theorem A is not a formality.

---

## 6. The discriminant and the pivotal identity ($d\ge d_1$)

Throughout this section $d\ge d_1$ (Prop. 5.1), so $E_d(x,x)>0$ and $A_x>0$ for every $x\in\mathbb RX$. From here on (§§6–8) we assume $X$ connected; for disconnected $X$
the restrictions of $s_d$ to distinct $c_X$-invariant components are independent (the $L^2$ product is orthogonal across components), $N_d$ is the
sum of the counts over the invariant components that meet $\mathbb RX$, and the variances add. ($\mathbb RX$ may still be disconnected when $X$ is
connected, e.g. for a real cubic surface with $\mathbb RX=\mathbb RP^2\sqcup\mathbb S^2$; this is why (I4) is used with $d_X$ and (2.1).)

**Local frames.** Cover $\mathbb RX$ by finitely many connected open sets $O_\alpha$ carrying a smooth $g_d$-orthonormal frame $(e_1,\dots,e_m)$ of
$T\mathbb RX$ and a unit section $\zeta_\alpha$ of $\mathbb RL^d$ over $O_\alpha$ (a normalized local trivialization of the real line bundle $\mathbb RL^d$; it is
parallel along $\mathbb RX$ by §1). On $O_\alpha$ put
$f_\xi:=c_d^{-1}\langle s_\xi,\zeta_\alpha\rangle$, $U_\xi(x):=(f_\xi(x),e_1f_\xi(x),\dots,e_mf_\xi(x))=M(x)\xi$ (so $M(x)\in\mathbb R^{(m+1)\times D}$ has rows
$c_d^{-1}Y(x),c_d^{-1}e_1Y(x),\dots$ with $Y(x)=(\langle S_j(x),\zeta_\alpha(x)\rangle)_j$), and let $H_\xi(x)$ be the $g_d$-Riemannian Hessian of $f_\xi$ in the
frame. By the parallel-frame fact (§1) $U_X(x)$ is $\tilde U(x)$ up to $\operatorname{diag}(\pm1,O)$, so $M(x)M(x)^T$ is conjugate to $A_x$, and
$\Theta(x):=\det\operatorname{Cov}(\nabla f_X(x)\mid f_X(x))$ equals $\det\operatorname{Cov}(\nabla F_x(0)\mid F_x(0))\in[\frac12,2]$ (Prop. 5.1(a)) and does not
depend on the frame. The following do not depend on the frames
either, because real unit frames are unique up to sign on connected sets and the Hessian at a critical point is tensorial:
$C_0(\xi):=\{x\in\mathbb RX:s_\xi(x)=0,\ \nabla s_\xi(x)=0\}=\{x:U_\xi(x)=0\}$, $L_x:=\ker M(x)=\{\xi:x\in C_0(\xi)\}$, and $|\det H_\xi(x)|$ for $\xi\in L_x$.

**Discriminant.** $\Delta:=\{\xi:C_0(\xi)\ne\emptyset\}$; $\Delta_{reg}:=\{\xi\in\Delta:\ C_0(\xi)=\{p\}$ is a single point and $H_\xi(p)$ is non-degenerate$\}$;
$\Delta_{sing}:=\Delta\setminus\Delta_{reg}$; $\Delta_{deg}:=\{\xi:\exists p\in C_0(\xi),\ \det H_\xi(p)=0\}$. For $\xi\notin\Delta$, $Z(s_\xi)\cap\mathbb RX$ is a smooth
closed hypersurface of $\mathbb RX$.

**Lemma 6.1 (regular part).** (a) $\Delta$ is closed and Lebesgue-null. (b) Let $\xi_0\in\Delta_{reg}$, $C_0(\xi_0)=\{p_0\}$, and fix a frame near $p_0$.
There are an open $\mathcal U\ni\xi_0$ and a smooth $p:\mathcal U\to\mathbb RX$ with $p(\xi_0)=p_0$ such that $p(\xi)$ is a non-degenerate critical
point of $f_\xi$, $c(\xi):=f_\xi(p(\xi))$ satisfies $\nabla c(\xi)=c_d^{-1}Y(p(\xi))\neq0$, and $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$. Hence
$\Delta_{reg}$ is relatively open in $\Delta$ and is a smooth hypersurface with unit normal $\nu(\xi):=\hat Y(p(\xi))=Y(p(\xi))/|Y(p(\xi))|$
(defined up to the sign of the frame), and $\Delta_{sing}$ is closed. Shrinking $\mathcal U$, $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$ with $W$ a ball
in $\mathbb R^{D-1}$ and $c(\Psi(\kappa,w))=\kappa$, so $\mathcal U_\pm:=\{\pm c>0\}\cap\mathcal U$ are connected.

*Proof.* As [KV] Lemma 3.1. (a) $W:=\{(p,\xi)\in\mathbb RX\times\mathbb R^D:\xi\in L_p\}$ is closed and $\Delta$ is its projection along the compact factor, hence
closed. $M(p)$ has rank $m+1$ for every $p$ (Prop. 5.1(a)), so $W$ is a smooth vector bundle of rank $D-m-1$ over $\mathbb RX$, a $(D-1)$-manifold,
whose smooth image $\Delta$ is Lebesgue-null. (b) Apply the implicit function theorem to $G(p,\xi)=\nabla f_\xi(p)$ (in a chart) at $(p_0,\xi_0)$, where
$\partial_pG=H_{\xi_0}(p_0)$ is invertible. The chain rule gives $\partial_\xi c=\partial_\xi f_\xi(p)+\nabla f_\xi(p)\,\partial_\xi p=c_d^{-1}Y(p(\xi))$, and
$|Y(p)|^2=E_d(p,p)>0$. By compactness of $\mathbb RX$ and continuity, for $\xi$ near $\xi_0$ every point of $C_0(\xi)$ lies in a prescribed
neighbourhood of $p_0$ (a limit of level-0 critical points of $f_{\xi_j}$, $\xi_j\to\xi_0$, lies in $C_0(\xi_0)=\{p_0\}$); there $p(\xi)$ is the only critical
point of $f_\xi$, so $C_0(\xi)\subset\{p(\xi)\}$, with equality iff $c(\xi)=0$. The straightening $\Psi$ exists since $\nabla c\ne0$. $\square$ [proved]

**Lemma 6.2 (area formula).** For every Borel $g:\mathbb RX\times\mathbb R^D\to[0,\infty]$,
$$\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\int_{\mathbb RX}\int_{L_p}g(p,\xi)\,\frac{|\det H_\xi(p)|}{\Theta(p)^{1/2}}\,dH^{D-m-1}(\xi)\,dV_d(p).\tag{★}$$

*Proof.* On a chart domain $O\subset O_\alpha$ take a smooth orthonormal frame $(b_1,\dots,b_{D-m-1})$ of $L_p$ (Gram–Schmidt applied to the projections of fixed
vectors) and put $F(p,z):=\sum_jz_jb_j(p)$, so that $F^{-1}(\xi)\cong C_0(\xi)\cap O$ and $F(p,\cdot)$ is an isometry onto $L_p$. By the area formula
[Fed69, 3.2.3, 3.2.46] it suffices to show $J_F=|\det H_\xi(p)|\,\Theta(p)^{-1/2}$ at $\xi=F(p,z)$. For $v\in T_p\mathbb RX$ let $w_v:=\partial_vF(p,z)$.
Differentiating $M(p)F(p,z)=0$ gives $M(p)w_v=-(\partial_vM)(p)\xi=-(\partial_vf_\xi(p),\partial_v\nabla f_\xi(p))=-(0,H_\xi(p)v)$, because $f_\xi(p)=0$ and
$\nabla f_\xi(p)=0$ (the connection term multiplies $\nabla f_\xi(p)$). Split $w_v=w_v^\perp+w_v^\parallel$ with $w_v^\parallel\in L_p$ and
$w_v^\perp\in L_p^\perp=\operatorname{Im}M^T$; then $w_v^\perp=M^T(MM^T)^{-1}Mw_v=-M^T(MM^T)^{-1}(0,Hv)$. In an orthonormal basis adapted to
$L_p^\perp\oplus L_p$ and in the basis $(e_1,\dots,e_m,\partial_{z_1},\dots)$,
$DF=\begin{pmatrix}Q&0\\P&I\end{pmatrix}$ with $Qv=w_v^\perp$, so $\det(DF^TDF)=\det(Q^TQ)$ (Schur complement). Now
$|w_v^\perp|^2=(0,Hv)^T(MM^T)^{-1}(0,Hv)=(Hv)^T\Gamma(Hv)$ with $\Gamma:=((MM^T)^{-1})_{\nabla\nabla}=\operatorname{Cov}(\nabla f_X(p)\mid f_X(p))^{-1}$
(the block of an inverse covariance is the inverse of the Schur complement). Hence $Q^TQ=H\Gamma H$ and $J_F=|\det H|\det\Gamma^{1/2}=|\det H|\Theta(p)^{-1/2}$.
Sum over a countable Borel partition of $\mathbb RX$ subordinate to such domains. $\square$ [proved] (For Kostlan, $\Theta\equiv1$ and (★) is [KV] Lemma 3.2.)

**Corollary 6.2′.** (a) $H^{D-1}(\Delta\cap B_R)\le C_dR^{D-1}$. (b) $\Delta_{deg}$ is $H^{D-1}$-null. (c) If $Z\subset\mathbb RX$ is Borel and $V_d(Z)=0$, then
$\{\xi\in\Delta:C_0(\xi)\cap Z\ne\emptyset\}$ is $H^{D-1}$-null.
*Proof.* (a) $g=\mathbf 1_{B_R}(\xi)$ in (★); on $\Delta$, $\#C_0\ge1$; $|\det H_\xi(p)|\le C_d|\xi|^m$ and $\Theta\ge\frac12$ (Prop. 5.1(a)). (b) $g=\mathbf 1\{\det H_\xi(p)=0\}$.
(c) $g=\mathbf 1_Z(p)$. $\square$ [proved]

**Lemma 6.3 (singular part is null).** $H^{D-1}(\Delta_{sing})=0$.

*Proof.* If $\xi\in\Delta\setminus\Delta_{deg}$ and $C_0(\xi)$ is a single point, then $\xi\in\Delta_{reg}$. Hence
$\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(W_2)$ with $W_2:=\{(p,q,\xi):p\ne q,\ \xi\in L_p\cap L_q\}$. The Gram matrix of the $2(m+1)$ rows of
$\binom{M(p)}{M(q)}$ is conjugate to $\Sigma_1(p,q)$, which is positive definite for $p\ne q$ by Prop. 5.1(d). So $W_2$ is a smooth vector bundle of
rank $D-2m-2$ over the $2m$-manifold $\{(p,q)\in\mathbb RX^2:p\ne q\}$ (in particular $D\ge2m+2$), a $(D-2)$-manifold. Its image under the smooth map
$\pi_3$ has $\sigma$-finite $H^{D-2}$-measure, hence $H^{D-1}$-measure zero. Combine with Cor. 6.2′(b). $\square$ [proved]

(Kostlan needed a separate treatment of the countably many radii where $\det S$ vanishes ([KV] Lemma 3.4′); here Prop. 5.1(d) gives full rank at every
pair of distinct points for $d\ge d_1$.)

**Lemma 6.4 (constancy and jump).**
- (a) $N$ is locally constant on $\mathbb R^D\setminus\Delta$.
- (b) Let $\xi_0\in\Delta_{reg}$, $C_0(\xi_0)=\{p_0\}$, with $\mathcal U,c,\mathcal U_\pm$ as in Lemma 6.1 for a frame $\zeta$ near $p_0$, and let $k$ be the Morse index of
  $H_{\xi_0}(p_0)$. Then $N\equiv N_\pm$ on $\mathcal U_\pm$ and $J(\xi_0):=N_+-N_-\in\{-1,0,1\}$. If $k=0$ then $N_-=N_++1$; if $k=m$ then $N_+=N_-+1$.
  Replacing $\zeta$ by $-\zeta$ replaces $(\nu,J,k)$ by $(-\nu,-J,m-k)$, so $J\nu$ is well defined.

*Proof.* (a) As [KV] Lemma 3.5′(a): for a ball $B\subset\mathbb R^D\setminus\Delta$, $\{(x,\xi)\in\mathbb RX\times B:s_\xi(x)=0\}$ is a smooth manifold (in a local frame,
$\partial_\xi f_\xi(x)=c_d^{-1}Y(x)\ne0$), and its projection to $B$ is a proper submersion ($\nabla f_\xi\ne0$ on the zero set). Ehresmann's theorem
trivializes it over the contractible $B$.

(b) Constancy on $\mathcal U_\pm$ follows from (a). Let $\nu_0:=\hat Y(p_0)$ (frame $\zeta$), $k_0:=s_{\nu_0}$ (the peak section at $p_0$) and
$f_\kappa:=s_{\xi_0+\kappa\nu_0}=s_{\xi_0}+\kappa k_0$. Since $c(\xi_0+\kappa\nu_0)=c_d^{-1}|Y(p_0)|\kappa+o(\kappa)$, $N_\pm=N(f_{\pm\kappa})$ for small $\kappa>0$.

*Step 1 (local model).* $\langle k_0(p_0),\zeta(p_0)\rangle=\langle\hat Y(p_0),Y(p_0)\rangle=|Y(p_0)|>0$. On a neighbourhood $O$ of $p_0$ where
$\langle k_0,\zeta\rangle\ge\frac12|Y(p_0)|$, $Z(f_\kappa)\cap O=\{g=-\kappa\}$ with $g:=\langle s_{\xi_0},\zeta\rangle/\langle k_0,\zeta\rangle$. At $p_0$, $g$ has a non-degenerate
critical point with $g(p_0)=0$ and $\operatorname{Hess}g(p_0)=c_d\,H_{\xi_0}(p_0)/|Y(p_0)|$, of index $k$. By the Morse lemma there is a chart $\phi$ near
$p_0$ with $\phi(p_0)=0$ and $g\circ\phi^{-1}=Q(y):=-|y'|^2+|y''|^2$, $y=(y',y'')\in\mathbb R^k\times\mathbb R^{m-k}$. Take $\delta>0$ with $\bar B_\delta$ in the chart
image and $E_+:=\phi^{-1}(\bar B_\delta)\subset O$. The model facts (M1)–(M3) of [KV] Step 1 (transversality of $\{Q=c\}$ to $S_\delta$ for $|c|<\delta^2$, the
trivialization of the ports $\Sigma_c=S^{k-1}(r'_c)\times S^{m-k-1}(r''_c)$, and $I_c:=\{Q=c\}\cap\bar B_\delta\cong D^k\times S^{m-k-1}$ for $c>0$,
$\cong S^{k-1}\times D^{m-k}$ for $c<0$) are statements about $Q$ alone and hold verbatim. There is no second ball: $C_0(\xi_0)$ is one point.

*Step 2 (outside).* $M':=\mathbb RX\setminus\operatorname{int}E_+$ is a compact manifold with boundary $\partial E_+$. There is $\kappa_0\in(0,\delta^2/2)$ such that
for $|\kappa|<\kappa_0$, $\nabla f_\kappa\ne0$ on $Z(f_\kappa)\cap M'$ (otherwise a limit point would lie in $C_0(\xi_0)\cap M'=\emptyset$), and $Z(f_\kappa)\pitchfork\partial M'$
by (M1). So $\mathcal Z:=\{(x,\kappa)\in M'\times(-\kappa_0,\kappa_0):f_\kappa(x)=0\}$ is a smooth manifold with boundary, the projection to $\kappa$ is proper,
and it and its restriction to $\partial\mathcal Z$ are submersions. [KV] Lemma 3.5′.E (Ehresmann with boundary) gives diffeomorphisms of pairs
$\Theta_\kappa:(W_0,\partial W_0)\to(W_\kappa,\partial W_\kappa)$, $W_\kappa:=Z(f_\kappa)\cap M'$, which carry each port $\sigma$ to its model continuation $\sigma(\kappa)$
(the labelling argument of [KV] Step 2, verbatim with one ball).

*Step 3 (count).* For $0<|\kappa|<\kappa_0$, $Z(f_\kappa)=W_\kappa\cup I_\kappa$ with $I_\kappa:=Z(f_\kappa)\cap E_+$, the model $I_{-\kappa}$. By [KV] Lemma 3.5′.G (gluing),
$N(f_\kappa)=b_0(\mathcal G_\kappa)$ for the bipartite incidence graph $\mathcal G_\kappa$, whose $W$-side is independent of $\kappa$ (Step 2) and whose ball side depends only
on $\operatorname{sign}\kappa$ and $k$.

*Step 4 (one ball changes $b_0$ by at most $1$).* This is [KV] Step 4, cases ($\alpha$)–($\delta$), applied once. In case ($\alpha$), $k=0$: $g\ge0$ near $p_0$, so
$\{g=-\kappa\}\cap E_+$ is a small sphere for $\kappa<0$ and empty for $\kappa>0$, and there are no ports; hence $N(f_{-\kappa})=N(f_\kappa)+1$, i.e. $N_-=N_++1$. For
$k=m$ the signs are reversed. In cases ($\beta$)–($\delta$) the change is at most $1$. The sign rule: $-\zeta$ changes $Y,\nu_0,c$ and $H$ to their negatives,
so the sides are swapped and $k\mapsto m-k$. $\square$ [proved]

**Lemma 6.5 (BV structure).** $N\in BV_{loc}(\mathbb R^D)\cap L^\infty$, $DN=J\nu\,H^{D-1}\llcorner\Delta_{reg}$, and $|DN|(B_R)\le H^{D-1}(\Delta\cap B_R)\le C_dR^{D-1}$.

*Proof.* [KV] Lemma 3.6 (= N096 Lemma 3.6) verbatim, with $M_d$ (Lemma 4.1) in place of $M_{n,m}$ and $|J|\le1$. That proof uses only: $N$ Borel and bounded,
locally constant off the closed Lebesgue-null set $\Delta$ (Lemmas 4.1, 6.1(a), 6.4(a)); the boxes $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$ with $N\equiv N_\pm$ on
$\mathcal U_\pm$ and unit normal $\nu$ (Lemmas 6.1(b), 6.4(b)); $\Delta_{sing}$ closed and $H^{D-1}$-null (Lemmas 6.1(b), 6.3); and Cor. 6.2′(a). $\square$ [proved]

**Theorem P (pivotal identity).** Let $d\ge d_1$, let $X,\tilde X$ be independent $N(0,I_D)$, $X^t:=tX+\sqrt{1-t^2}\,\tilde X$, $\gamma_t$ the density of
$(X,X^t)$ ($0\le t<1$) and $\Phi(t):=\mathbb E[N(X)N(X^t)]$. Then $\Phi\in C([0,1])\cap C^1((0,1))$,
$$\Phi'(t)=\iint_{\Delta_{reg}\times\Delta_{reg}}J(\xi)J(\eta)\,\langle\nu(\xi),\nu(\eta)\rangle\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta)\quad(0<t<1),\qquad
\operatorname{Var}N_d=\int_0^1\Phi'(t)\,dt,$$
and $|\langle\nu(\xi),\nu(\eta)\rangle|=\hat K(p(\xi),p(\eta))$.

*Proof.* [KV] §4 (= N096 §4) verbatim with $M_d$ in place of $M_{n,m}$: continuity of $\Phi$ (dominated convergence, $\Delta$ Lebesgue-null and closed);
the heat identity $\partial_t\gamma_t=\sum_i\partial_{\xi_i}\partial_{\eta_i}\gamma_t$ with Gaussian bounds; two integrations by parts with Lemma 6.5; Mehler's formula for
$\Phi(1)-\Phi(0)=\operatorname{Var}N$. None of these steps uses the dimension or the specific ensemble. The last identity is Lemma 3.3(d). $\square$
[proved]

---

## 7. Two-point bound and proof of Theorem A

**Lemma 7.1** ([KV] Lemma 5.1 = N096 Lemma 5.1, Gaussian disintegration on a kernel). Let $W\sim N(0,\Gamma)$ on $\mathbb R^a$ with $\Gamma>0$ and density
$\gamma_W$, $T:\mathbb R^a\to\mathbb R^b$ linear and onto, $\varphi\ge0$ Borel. Then
$\int_{\ker T}\varphi\gamma_W\,dH^{a-b}=\sqrt{\det TT^*}\,p_{TW}(0)\,\mathbb E[\varphi(W)\mid TW=0]$ (regression version). [proved in N096; coarea formula]

**Proposition 7.2 (two-point formula).** Let $d\ge d_1$ and $0<t<1$. Then
$$\iint_{\Delta_{reg}^2}\hat K(p(\xi),p(\eta))\,\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1}=\iint_{\mathbb RX^2}\hat K(p,q)\,p_t(p,q)\,dV_d(p)\,dV_d(q),$$
$$p_t(p,q):=\frac{(2\pi)^{-(m+1)}}{\sqrt{\Theta(p)\Theta(q)}}\prod_{i=1}^{m+1}\big(1-t^2+t^2\hat\sigma_i(p,q)\big)^{-1/2}\,
\mathbb E\big[|\det H_X(p)|\,|\det H_{X^t}(q)|\ \big|\ U_X(p)=0,\ U_{X^t}(q)=0\big]\quad(p\ne q).$$

*Proof.* On $\Delta_{reg}$, $C_0(\xi)=\{p(\xi)\}$, and $\Delta_{sing}$ is null (Lemma 6.3); so the left side is the integral over $\Delta^2$ of
$\sum_{p\in C_0(\xi)}\sum_{q\in C_0(\eta)}\hat K(p,q)\gamma_t(\xi,\eta)$. Apply (★) in $\xi$ and then in $\eta$ (Tonelli), on a Borel partition of $\mathbb RX$
into frame domains. Then apply Lemma 7.1 with $W=(X,X^t)$, $\Gamma=\begin{pmatrix}I&tI\\tI&I\end{pmatrix}>0$, $T=M(p)\oplus M(q)$ (onto, by Prop. 5.1(a)),
$\ker T=L_p\times L_q$, $\det TT^*=\det(M(p)M(p)^T)\det(M(q)M(q)^T)=\det A_p\det A_q$, and $TW=(U_X(p),U_{X^t}(q))$ with covariance
$\Sigma_t=\begin{pmatrix}A_p&tB\\tB^T&A_q\end{pmatrix}$ (in the chosen frames). By the Schur complement,
$\det\Sigma_t=\det A_p\det A_q\det(I-t^2C^TC)=\det A_p\det A_q\prod_i(1-t^2+t^2\hat\sigma_i)$, so
$\sqrt{\det TT^*}\,p_{TW}(0)=(2\pi)^{-(m+1)}\prod_i(1-t^2+t^2\hat\sigma_i)^{-1/2}$. $\Sigma_t>0$ for $t<1$ because $\|C\|\le1$. $\square$ [proved]

**Lemma 7.3 (Hessian factor).** For $d\ge d_1$ (enlarging $d_1$), $p\ne q$ and $t\in(0,1)$, the conditional expectation in $p_t$ is at most
$c^H_m:=(m!)^2(2m-1)!!\,4^m$.

*Proof.* [KV] Lemma 5.3′ with the variance bound $4$ in place of $3$. In $g_d$-normal coordinates at $p$ the Christoffel symbols vanish at the centre, so
$H_X(p)(e_a,e_b)=\pm\partial_a\partial_bF_p(0)$ (the frame $\zeta_\alpha$ is $\pm\zeta_p$ near $p$). Its variance is
$\partial_{u_a}\partial_{u_b}\partial_{v_a}\partial_{v_b}k_{d,p}(0,0)$, which by Lemma 3.1(a) is within $C/d$ of the Bargmann–Fock value $3$ ($a=b$) or $1$
($a\ne b$), hence $\le4$. Conditioning a centred Gaussian vector on a linear constraint at $0$ keeps it centred and does not increase variances, and
$X^t\sim N(0,I_D)$. $\square$ [proved]

**Lemma 7.4 (time integral)** ([KV] Lemma 5.4′, verbatim with $S=\hat S=I-C^TC$). If $0\le\hat\sigma_1\le\hat\sigma_2\le\dots\le\hat\sigma_{m+1}\le1$ and
$\hat\sigma_2>0$, then for $m\ge2$, $\int_0^1\prod_{i=1}^{m+1}(1-t^2+t^2\hat\sigma_i)^{-1/2}dt\le C^{(1)}_m\,\hat\sigma_2^{-(m-1)/2}$, with $C^{(1)}_m$ as in [KV].
(The proof there uses only $\det\Sigma_t=\prod_i(1-t^2+t^2\sigma_i)$ for $A=I$; here the same product appears after the normalization of Prop. 7.2.) [proved]

**Theorem A.** There is $C$, depending only on $(X,c_X,L,c_L,h)$, such that $\operatorname{Var}N_d\le C\,d^{m/2}$ for all $d\ge1$.

**Proof of Theorem A.** Let $d\ge d_1$. By Theorem P, $|J|\le1$ and Prop. 7.2,
$$\operatorname{Var}N_d=\int_0^1\Phi'(t)\,dt\le\int_0^1\iint_{\Delta_{reg}^2}\hat K(p(\xi),p(\eta))\gamma_t\,dH^{D-1}dH^{D-1}dt=\int_0^1\iint_{\mathbb RX^2}\hat K\,p_t\,dV_d\,dV_d\,dt .$$
By $\Theta\ge\frac12$ (Prop. 5.1(a), with the threshold $C_1/d\le\frac1{2m}$), Lemma 7.3, Tonelli, Lemma 7.4 and Prop. 5.1(c) (the diagonal is null in
$\mathbb RX^2$):
$$\operatorname{Var}N_d\le2(2\pi)^{-(m+1)}c^H_mC^{(1)}_m\iint\hat K(p,q)\,\hat\sigma_2(p,q)^{-\frac{m-1}2}dV_d\,dV_d\le C\iint_{\mathbb RX^2}\hat K(p,q)\min(\rho_d(p,q),1)^{1-m}\,dV_d(p)\,dV_d(q).$$
Fix $p$. On $\{\rho_d<1\}$ use $\hat K\le1$ and dyadic shells: $\int_{B_{g_d}(p,1)}\rho_d^{1-m}dV_d\le\sum_{k\ge0}2^{(k+1)(m-1)}C_V2^{-km}\le2^mC_V$. On the rest of the
component of $p$, where $\rho_d\ge1$, use $\hat K\le C_1e^{-c_*\rho_d}$ (Prop. 5.1(b)) and unit shells: $\sum_{l\ge1}C_1e^{-c_*l}C_V(l+1)^m\le C$. On the other
components $\min(\rho_d,1)=1$ and $\hat K\le C_1e^{-c_*\delta_0\sqrt d}$ (Prop. 5.1(b), (2.1)), so they contribute at most
$C_1e^{-c_*\delta_0\sqrt d}\operatorname{Vol}_{g_d}(\mathbb RX)\le C$. Hence $\operatorname{Var}N_d\le C\operatorname{Vol}_{g_d}(\mathbb RX)=C\operatorname{Vol}_g(\mathbb RX)\,d^{m/2}$. For $1\le d<d_1$, $\operatorname{Var}N_d\le M_d^2<\infty$ (Lemma 4.1), and
there are finitely many such $d$. $\blacksquare$ [proved]

---

## 8. Theorem B: the lower bound

**Theorem B.** There are $c>0$ and $d_0$, depending only on $(X,c_X,L,c_L,h)$, such that $\operatorname{Var}N_d\ge c\,d^{m/2}$ for all $d\ge d_0$.

**Mechanism.** Pick $k\asymp d^{m/2}$ sites, pairwise $R$-separated for $\rho_d$. Split the Gaussian coefficient vector exactly as
$X=X_1+\delta\sum_j\zeta_j\hat Y(p_j)$: a non-degenerate Gaussian background $X_1$ plus small independent bumps $\delta\zeta_j\varphi_{p_j}$ (Bergman peak
sections). Then $\operatorname{Var}N\ge\mathbb E\operatorname{Var}(N\mid X_1)\ge\sum_i\operatorname{Var}(\mathbb E[N\mid X_1,\zeta_i]\mid X_1)$. With probability $\asymp\delta$
the background has, near $p_i$, a non-degenerate local minimum (in the frame $\zeta_{p_i}$) with value in a window of width $\asymp\delta$; moving $\zeta_i$
across a threshold then creates or destroys one small oval, which changes $N$ by exactly $\pm1$ with the sign of the move. Everything else that can happen
along the move costs $O(\delta^2)$ (two-point Kac–Rice bound with Prop. 5.1(d)) or a factor $e^{-c_*R/2}$. This is [KVL-B] §4 with three changes: no
antipodal copy (the jump is $\pm1$, not $\pm2$), Bergman peak sections and charts (§3) in place of $(q\cdot x)^n$ and the spherical exponential map, and a
transversality argument (Claim 8.1) in place of semialgebraicity of $\Delta$. All constants below depend only on the data; "$d$ large" means
$d\ge\max(d_1,\dots)$ with thresholds depending on the displayed parameters.

**Kac–Rice tools.** As in [KVL-B] §3 (KR): the fields below are, conditionally on finitely many auxiliary variables, Gaussian in $X_1$ with smooth
paths on finite-dimensional manifolds (with boundary) built from $\mathbb RX$, with non-degenerate one-point laws whose densities are bounded on
compacts. (The paths need not be real-analytic, since $h$ is only $\mathcal C^\infty$; [AW09] needs $\mathcal C^2$ paths of the fields, i.e. $\mathcal C^3$ of $f$.)
Then a.s. there are no degenerate zeros, and the Rice formula holds with marks [AW09, Prop. 6.5, Thms 6.2–6.4] (applied in charts and local frames).

### Step 1 (sites)
Let $R\ge R_0$ and $d\ge d_0(R)$ (so $R\le s_0\sqrt d$ and (3.4) applies). Let $p_1,\dots,p_k\in\mathbb RX$ be a maximal family with $\rho_d(p_i,p_j)\ge R$ for
$i\ne j$. The balls $B_{g_d}(p_j,R)$ cover $\mathbb RX$, so $kC_VR^m\ge d^{m/2}\operatorname{Vol}_g(\mathbb RX)$, i.e. $k\ge c'R^{-m}d^{m/2}$ with
$c':=\operatorname{Vol}_g(\mathbb RX)/C_V$. For each site fix $\zeta^0_{p_j}$ and put $\varphi_j:=\varphi_{p_j}=s_{\hat Y(p_j)}$ (Lemma 3.3).

### Step 2 (exact decomposition)
$\mathbf Y:=[\hat Y(p_1)\cdots\hat Y(p_k)]\in\mathbb R^{D\times k}$, $\mathbf Y^T\mathbf Y=G$ with $G_{ii}=1$, $|G_{ij}|=\hat K(p_i,p_j)$ (Lemma 3.3(d)), so
$\|\mathbf Y\mathbf Y^T\|=\|G\|\le1+\max_i\sum_{j\ne i}\hat K(p_i,p_j)\le\frac54$ for $R\ge R_0$, by (3.4). For $\delta\in(0,\frac12]$, $\Gamma_1:=I-\delta^2\mathbf Y\mathbf Y^T\ge\frac12I$.
Let $X_1\sim N(0,\Gamma_1)$, $\zeta\sim N(0,I_k)$, $\zeta'_1,\dots,\zeta'_k$ i.i.d. $N(0,1)$, all independent. Then $X:=X_1+\delta\mathbf Y\zeta\sim N(0,I_D)$ and
$s_X=s_{X_1}+\delta\sum_j\zeta_j\varphi_j$. **Property (P):** for linear $T:\mathbb R^D\to\mathbb R^a$, $\frac12TT^T\le\operatorname{Cov}(TX_1)\le TT^T$. Hence
$\operatorname{Cov}\tilde U_{X_1}(x)\ge\frac12A_x\ge\frac14I$, entries of $H_{X_1}(x)$ have variance $\le4$ (Lemma 7.3),
$\det\operatorname{Cov}(\tilde U_{X_1}(x),\tilde U_{X_1}(y))\ge2^{-2m-2}\det\Sigma_1(x,y)$, and $X_1$ has a density.

### Step 3 (variance reduction)
$N=N(X)$ is bounded (Lemma 4.1). Verbatim [KVL-B] Step 3 (law of total variance and first-order Hoeffding projections conditional on $X_1$):
$$\operatorname{Var}N\ \ge\ \tfrac12\sum_{i=1}^k\mathbb E\big[(\mathbb E[D_i\mid\mathcal H_i])^2\big],\qquad\mathcal H_i:=\sigma(X_1,\zeta_i,\zeta'_i),\quad D_i:=N(X)-N(X^{(i)}),\tag{8.0}$$
with $X^{(i)}:=X+\delta(\zeta'_i-\zeta_i)\hat Y(p_i)\sim N(0,I_D)$.

### Step 4 (the path and its jumps)
Fix $i$. Put $\xi(t):=X+t\delta(\zeta'_i-\zeta_i)\hat Y(p_i)$, $t\in[0,1]$, $g_t:=s_{\xi(t)}=s_{X_1}+\mu_t$ with
$\mu_t:=\delta\sum_{j\ne i}\zeta_j\varphi_j+\delta z_t\varphi_i$, $z_t:=\zeta_i+t(\zeta'_i-\zeta_i)$, and $M_{tot}:=\#\{(t,x)\in[0,1]\times\mathbb RX:x\in C_0(g_t)\}$.

**Claim 8.1.** Almost surely $\xi(\cdot)$ meets $\Delta$ at finitely many times $t_1<\dots<t_l$, each $\xi(t_k)\in\Delta_{reg}$, $M_{tot}=l$, and $|D_i|\le l=M_{tot}$.

*Proof.* Condition on $(\zeta,\zeta'_i)$; then $X$ has a density and $w:=\delta(\zeta'_i-\zeta_i)\hat Y(p_i)\ne0$ a.s. Let $Z_i:=\{x\in\mathbb RX:E_d(x,p_i)=0\}=Z(\varphi_i)\cap\mathbb RX$. On
each component of $\mathbb RX$, $Z_i$ is locally the zero set of $\varphi_i/e$ for a local holomorphic frame $e$, a function whose restriction to $\mathbb RX$ is
real-analytic and not identically $0$: a holomorphic section vanishing on a non-empty open subset of the totally real $m$-dimensional submanifold
$\mathbb RX$ vanishes near it (power series), hence on the connected $X$, while $\varphi_i(p_i)\ne0$. So $V_d(Z_i)=0$, and $S:=\Delta_{sing}\cup\{\xi\in\Delta:C_0(\xi)\cap Z_i\neq\emptyset\}$ is $H^{D-1}$-null (Lemma 6.3, Cor. 6.2′(c)). With $\pi$ the orthogonal
projection onto $w^\perp$, the starting points whose line $\xi+\mathbb Rw$ meets $S$ form $\pi^{-1}(\pi(S))$, which is Lebesgue-null because
$H^{D-1}(\pi(S))\le H^{D-1}(S)=0$. So a.s. the line avoids $S$. Then at every $t$ with $\xi(t)\in\Delta$ we have $\xi(t)\in\Delta_{reg}$ and $p(\xi(t))\notin Z_i$, so
$\langle w,\nu(\xi(t))\rangle=\pm\delta(\zeta'_i-\zeta_i)\hat K(p_i,p(\xi(t)))\ne0$: in the box of Lemma 6.1(b), $t\mapsto c(\xi(t))$ has non-zero derivative, so the crossing
is transversal and isolated. The set $\{t\in[0,1]:\xi(t)\in\Delta\}$ is closed and discrete, hence finite. At each $t_k$ the path passes from $\mathcal U_\mp$ to $\mathcal U_\pm$,
and the jump of $N(\xi(\cdot))$ is $\pm J(\xi(t_k))$, of modulus $\le1$ (Lemma 6.4(b)); between crossings $N(\xi(\cdot))$ is constant (Lemma 6.4(a)). Finally
$C_0(g_{t_k})$ is one point and $C_0(g_t)=\emptyset$ for the other $t$. $\square$ [proved]

### Step 5 (the events)
Constants $\lambda\in(0,1]$, $\Lambda\ge1$ are fixed in Lemma D′; $r:=\lambda/(4\Lambda)$. For the site $i$ put $F:=[s_{X_1}]_{p_i}$ and $\Phi:=[\varphi_i]_{p_i}$ on $\bar B(0,4)$
(normal chart and real normal frame at $p_i$). By Lemma 3.3(b), for $d$ large, $\Phi>0$ on $\bar B(0,4)$ and $\Phi\ge\frac12$ on $B(0,1)$; let
$C_\Phi:=\sup_d\|\Phi\|_{\mathcal C^3(\bar B(0,4))}<\infty$ and $\kappa_0:=3C_\Phi+1$. Note $[g_t]_{p_i}=F+\Psi_t$ with $\Psi_t:=[\mu_t]_{p_i}$. (The letters
$F,\Phi,\Psi_t$ follow [KVL-B]; in this section they have no relation to $F_x$ of §1, $\Phi(t)$ of Theorem P or the map $\Psi$ of Lemma 6.1.)
- $T_i^0:=\{\|\nabla^3F\|_{L^\infty(B(0,3))}\le\Lambda\}\cap\{\exists v\in B(0,1):\nabla F(v)=0,\ \nabla^2F(v)\ge\lambda I,\ |F(v)|\le\delta\Phi(v)\}$, an event of $X_1$. On $T_i^0$
  the set of such $v$ is finite (Lemma D′, (D3)); $v^*$ is its lexicographically smallest element and $\tau^*:=-F(v^*)/(\delta\Phi(v^*))\in[-1,1]$.
- $S_i:=\{|\zeta_i|,|\zeta'_i|\le3\}\cap\big(\{\zeta_i\le\tau^*-1,\ \zeta'_i\ge\tau^*+1\}\cup\{\zeta'_i\le\tau^*-1,\ \zeta_i\ge\tau^*+1\}\big)$; $T_i:=T_i^0\cap S_i\in\mathcal H_i$;
  $\sigma:=\operatorname{sign}(\zeta'_i-\zeta_i)$. As in [KVL-B]: $P(S_i\mid X_1)\ge c_S:=2P(Z\in[2,3])^2$ on $T_i^0$, so $P(T_i)\ge c_SP(T_i^0)$.
- $L_i:=\{\sum_{j\ne i}|\zeta_j|\,\|[\varphi_j]_{p_i}\|_{\mathcal C^3(\bar B(0,3))}>\frac14\}$, independent of $\mathcal H_i$. Every $j\ne i$ has $\rho_d(p_j,p_i)\ge R$, so by (3.4) and
  Markov, $P(L_i)\le4C_3e^{-c_*R/2}$ (8.1), with $C_3$ the constant of (3.4) for $a=3$.
- On $T_i^0$, $M_{out}:=\#\{(t,x)\in[0,1]\times\mathbb RX:\ x\in C_0(g_t),\ x\notin E_{p_i}(B(v^*,r))\}$; $M_{out}:=0$ off $T_i^0$.

**Lemma D′ (local positive probability).** There are $\lambda,\Lambda,c_T,\delta_D>0$ and $d_D$ such that for all $\delta\in(0,\delta_D]$, $d\ge d_D$, $R\ge R_0$, every
admissible configuration of sites and every $i$: $P(T_i^0)\ge c_T\,\delta$.

*Proof.* [KVL-B] Lemma D, (D0)–(D3), verbatim with $\lambda:=\frac12$ and the following inputs. (D0) The 2-jet covariance
$\Sigma_2(v):=\operatorname{Cov}(F(v),\nabla F(v),\nabla^2F(v))$ (chart derivatives) satisfies $|\Sigma_2(v)-\Sigma_2^{BF}|\le C/d+C\delta^2$ for $|v|\le1$: the covariance of $F$
is $k_{d,p_i}-\delta^2\sum_j[\varphi_j]_{p_i}\otimes[\varphi_j]_{p_i}$; Lemma 3.1(a) handles the first term, and Lemma 3.3(c) with (3.4) gives
$\sum_j\|[\varphi_j]_{p_i}\|^2_{\mathcal C^2(\bar B(0,1))}\le C$. The Bargmann–Fock 2-jet law and the compactness argument producing $c_H,p_{min},p_{max}$
concern $\Sigma_2^{BF}$ only. (D1) Rice formula for the zeros of $\nabla F$ in $B(0,1)$ with the mark $\mathbf 1\{\nabla^2F>\lambda I,|F|<\delta\Phi\}$:
$\mathbb EY_\circ\ge|B(0,1)|\delta\lambda^mc_Hp_{min}=:c_Y\delta$. (D2) With $s:=\lfloor m/2\rfloor+1$, the conditional moment bounds come from uniform bounds on chart
derivatives of order $\le2(3+s)$ of the covariance of $F$ on $\bar B(0,3)^2$: Lemma 3.1(a) with $k=2(3+s)$, and Lemma 3.3(c) with $a=3+s$ and (3.4).
(D3) is deterministic: on $\{\|\nabla^3F\|\le\Lambda\}$, two such critical points are $\ge2\lambda/\Lambda$ apart. Then $\Lambda:=\max(1,2C_{D2}/c_Y)$, with $C_{D2}$ the constant of (D2) (called $C'$
in [KVL-B]), and $c_T:=c_Y/(2Y_{max})$ as there. $\square$ [proved]

### Step 6 (deterministic local analysis on $T_i\cap L_i^c$)
Assume $\delta\le\delta_6:=\min\{\lambda/(4\kappa_0),\ \lambda^2/(16\Lambda\kappa_0),\ \lambda/(8\kappa_0^2)\}$. On $T_i\cap L_i^c$, $\|\Psi_t\|_{\mathcal C^3(\bar B(0,3))}\le\delta(3C_\Phi+\frac14)\le\delta\kappa_0$
for $t\in[0,1]$. Put $G_t:=F+\Psi_t$. Items (a)–(c) of [KVL-B] Step 6 hold verbatim (they concern $G_t$ on $\bar B(v^*,r)$ only): $G_t$ has a unique critical
point $v_t$ in $B(v^*,r)$, a non-degenerate minimum, smooth in $t$; $c(t):=G_t(v_t)$ has $c'(t)=\delta(\zeta'_i-\zeta_i)\Phi(v_t)$, strictly monotone in the direction
$\sigma$; and there is exactly one $t^*\in(0,1)$ with $c(t^*)=0$. (d) Since $E_{p_i}$ is a diffeomorphism onto its image and $\zeta_{p_i}$ is a real unit frame, for every
$t$: $C_0(g_t)\cap E_{p_i}(B(v^*,r))=\{E_{p_i}(v_{t^*})\}$ if $t=t^*$ and $=\emptyset$ otherwise.

**Consequences.** On $T_i\cap L_i^c$: (i) $M_{tot}=1+M_{out}$; (ii) if $M_{out}=0$ then $D_i=\sigma$.

*Proof of (ii).* If $M_{out}=0$, then $C_0(g_t)=\emptyset$ for $t\ne t^*$, $C_0(g_{t^*})=\{p_0\}$ with $p_0:=E_{p_i}(v_{t^*})$, and the Hessian of $g_{t^*}$ at $p_0$ in the frame
$\zeta:=\zeta_{p_i}$ is positive definite (at a critical point the chart Hessian represents the Riemannian one). So $\xi(t^*)\in\Delta_{reg}$ with Morse index $0$ for
$\zeta$. Lemma 6.1(b) with this frame gives, near $\xi_0=\xi(t^*)$, $p(\xi(t))=E_{p_i}(v_t)$ (local uniqueness) and $c(\xi(t))=G_t(v_t)=c(t)$. If $\sigma=+1$, then
$\xi(t)\in\mathcal U_-$ just before $t^*$ and $\in\mathcal U_+$ just after; by Lemma 6.4(b) (index $0$: $N_-=N_++1$) and Lemma 6.4(a) (constancy on $[0,t^*)$ and
$(t^*,1]$), $D_i=N(\xi(0))-N(\xi(1))=N_--N_+=1$. If $\sigma=-1$, $D_i=-1$. $\square$ [proved]

### Step 7 (error estimates)
**(E1)** $\mathbb E[M_{out}\mathbf 1_{T_i}]\le C_{E1}\delta^2$, with $C_{E1}$ depending only on the data (through $r$).

*Proof.* [KVL-B] (E1) verbatim with these replacements. Condition on $\zeta_{all}:=(\zeta,\zeta'_i)$. Domain
$\mathcal D:=\{(v,t,x)\in\bar B(0,1)\times[0,1]\times\mathbb RX:\rho_d(E_{p_i}v,x)\ge r/2\}$ and field $\Xi(v,t,x):=(\nabla F(v),U_{g_t}(x))\in\mathbb R^{2m+1}$ (local frames at $x$). Now
$(F(v),\Xi)=L_v(\tilde U_{X_1}(E_{p_i}v),U_{X_1}(x))+(0,0,U_{\mu_t}(x))$ with $|\det L_v|\ge\frac12$ (Lemma 3.1(b)), so by (P) and Prop. 5.1(a),(d),
$\det\operatorname{Cov}(F(v),\Xi)\ge\frac14\cdot2^{-2m-2}\cdot2^{-2m-2}c_1\min(r/2,1)^{2m+6}=:c_J(r)>0$ on $\mathcal D$. If $x\in C_0(g_t)$ and $x\notin E_{p_i}(B(v^*,r))$, then
$\rho_d(E_{p_i}v^*,x)\ge r/2$ (Lemma 3.1(b)), so $(v^*,t,x)$ is a zero of $\Xi$ in $\mathcal D$ with mark $\mathbf 1\{|F(v^*)|\le\delta\Phi(v^*)\}=1$. At a zero the Jacobian of $\Xi$
has $|\det|=|\det\nabla^2F(v)|\cdot\delta|\zeta'_i-\zeta_i|\,c_d^{-1}|\varphi_i(x)|\cdot|\det H_{g_t}(x)|$. The Rice formula with marks, $p_J\le(2\pi)^{-m-1}c_J(r)^{-1/2}$
for $J:=(F(v),\nabla F(v),U_{X_1}(x))$, bounded conditional Hessian moments (Lemma 3.1(a), Lemma 7.3) with conditional means bounded by
$C(r)(1+\|\mu_t\|_{2,(x)})$, the bound $\|\mu_t\|_{2,(x)}\le\delta(\sum_j|\zeta_j|\|\varphi_j\|_{2,(x)}+|\zeta'_i|\|\varphi_i\|_{2,(x)})$ with coefficients summing to $\le C$
((3.4); Lemma 3.2 converts chart jets to $\|\cdot\|_{2,(x)}$), and $\int_{\mathbb RX}c_d^{-1}|\varphi_i|dV_d\le C$ (§3, after (3.4)) give
$\mathbb E[M_{out}\mathbf 1_{T_i}]\le C(r)\cdot2\delta\cdot\delta\cdot|B(0,1)|\cdot C^2=:C_{E1}\delta^2$. $\square$ [proved]

**(E2)** $\mathbb E[M_{tot}\mathbf 1_{L_i}]\le C_{E2}\,\delta\,P(L_i)^{1/2}$, with $C_{E2}$ depending only on the data.

*Proof.* [KVL-B] (E2) verbatim: the Rice formula for $(t,x)\mapsto U_{g_t}(x)$ on $[0,1]\times\mathbb RX$ (the density of $U_{X_1}(x)$ is $\le(2\pi)^{-(m+1)/2}4^{(m+1)/2}$ by
(P), and the conditional mean of $H_{X_1}(x)$ given $U_{X_1}(x)=-U_{\mu_t}(x)$ is bounded by $C\|\mu_t\|_{2,(x)}$) gives $\mathbb E[M_{tot}\mid\zeta_{all}]\le\delta W_i$ with
$W_i:=C|\zeta'_i-\zeta_i|\int_{\mathbb RX}c_d^{-1}|\varphi_i(x)|(1+\sup_t\|\mu_t\|_{2,(x)})^mdV_d(x)$ and $\mathbb EW_i^2\le C$. The last bound follows from Minkowski's
integral inequality, the uniform moment bounds for $\sup_t\|\mu_t\|_{2,(x)}$ (coefficients summing to $\le C$ by (3.4)), and $\int_{\mathbb RX}c_d^{-1}|\varphi_i|dV_d\le C$ (§3,
after (3.4)). In that integral, the components of $\mathbb RX$ other than that of $p_i$ contribute $O(d^{m/2}e^{-c_*\delta_0\sqrt d})=O(1)$ by Lemma 3.3(c) and (2.1). As $L_i$ is $\zeta_{all}$-measurable,
$\mathbb E[M_{tot}\mathbf 1_{L_i}]\le\delta P(L_i)^{1/2}(\mathbb EW_i^2)^{1/2}$. $\square$ [proved]

### Step 8 (conclusion; order of constants)
On $T_i$ (Claim 8.1: $|D_i|\le M_{tot}$ a.s.; Step 6):
- on $L_i^c\cap\{M_{out}=0\}$: $D_i-\sigma=0$;
- on $L_i^c\cap\{M_{out}\ge1\}$: $|D_i-\sigma|\le1+M_{tot}=2+M_{out}\le3M_{out}$;
- on $L_i$: $|D_i-\sigma|\le1+M_{tot}$.

Since $P(L_i\mid\mathcal H_i)=P(L_i)$ and $\sigma$ is $\mathcal H_i$-measurable: $|\mathbb E[D_i\mid\mathcal H_i]-\sigma|\le P(L_i)+Q_i$ on $T_i$, with
$Q_i:=3\,\mathbb E[M_{out}\mid\mathcal H_i]+\mathbb E[M_{tot}\mathbf 1_{L_i}\mid\mathcal H_i]$. Let $T'_i:=T_i\cap\{Q_i\le\frac14\}$. If $P(L_i)\le\frac18$, then
$|\mathbb E[D_i\mid\mathcal H_i]|\ge1-\frac18-\frac14\ge\frac12$ on $T'_i$, and by Markov, (E1) and (E2),
$$P(T_i\setminus T'_i)\le4\,\mathbb E[Q_i\mathbf 1_{T_i}]\le12\,C_{E1}\delta^2+4\,C_{E2}\,\delta\,P(L_i)^{1/2}.$$
**Choice of constants, in this order:** $\lambda,\Lambda,c_T,\delta_D,d_D$ (Lemma D′); $r=\lambda/(4\Lambda)$; $\kappa_0,\delta_6$ (Step 6); $C_{E1}=C_{E1}(r)$ (E1); $c_S$ (Step 5);
$\delta:=\min\{\frac12,\delta_D,\delta_6,c_Sc_T/(48C_{E1})\}$; $C_{E2}$ (E2); then $R\ge R_0$ with $4C_3e^{-c_*R/2}\le\min\{\frac18,(c_Sc_T/(16C_{E2}))^2\}$; finally $d_0$ above all
thresholds ($d_1$; $d_D$; Lemmas 3.1–3.3 for the finitely many $k,a$ used and $R_1\le8$; $d_0(R)$ of Step 1). None of $C_{E1},c_T,C_{E2},C_3$ depends on $R$, $k$ or
$\delta\le\delta_D$, and the bound (8.1) does not depend on $\delta$: no circularity. Then $12C_{E1}\delta^2\le\frac14c_Sc_T\delta$ and
$4C_{E2}\delta P(L_i)^{1/2}\le\frac14c_Sc_T\delta$, so $P(T_i\setminus T'_i)\le\frac12c_Sc_T\delta\le\frac12P(T_i)$ and $P(T'_i)\ge\frac12c_Sc_T\delta$. By (8.0),
$$\operatorname{Var}N_d\ \ge\ \tfrac12\sum_{i=1}^k\tfrac14P(T'_i)\ \ge\ \tfrac1{16}c_Sc_T\,\delta\,k\ \ge\ \tfrac1{16}c_Sc_T\,\delta\,c'R^{-m}\,d^{m/2}=:c\,d^{m/2}\qquad(d\ge d_0).\qquad\blacksquare$$
[proved]

**Checks.**
- *No antipodal symmetry.* Sites are separated in $\rho_d$; two-point bounds (Prop. 5.1(d)) are used for $\rho_d\ge r/2$; the level-0 critical point on $\Delta_{reg}$ is a
  single point, and the jump at a Morse-index-$0$ crossing is exactly $\pm1$ (Lemma 6.4(b)).
- *Uniformity in $d$.* Every local constant comes from Lemma 3.1 (kernel in charts $\mathcal C^k$-close to Bargmann–Fock, error $O(1/d)$), Lemma 3.3 and
  (3.4) (peak sections and their decay), Prop. 5.1 (one- and two-point non-degeneracy), and Lemma 7.3 (Hessian variances). $k\ge c'R^{-m}d^{m/2}$ with $R$
  independent of $d$.
- *Level symmetry.* As in [KVL-B]: the sign of the effect of the bump ($+\sigma$ at a level-0 minimum, $-\sigma$ at a maximum) depends on $X_1$, and (8.0)
  squares after conditioning on $X_1$.
- *Quantifiers.* data $\to(\lambda,\Lambda,c_T)\to r\to\delta\to R\to d_0$; constants not effective (compactness in (D0), Prop. 5.1 middle range).

---

## 9. Corollaries

**Corollary C (order of the variance).** There are $0<c\le C$ and $d_0$ with
$c\,d^{m/2}\le\operatorname{Var}N_d\le C\,d^{m/2}$ and $c\,d^{m/2}\le\mathbb EN_d\le C\,d^{m/2}$ for $d\ge d_0$. Hence $\operatorname{Var}N_d\asymp d^{m/2}\asymp\mathbb EN_d$.

*Proof.* Theorems A and B for the variance. For the mean: $\mathbb EN_d\le\mathbb Em_0\le C\,d^{m/2}$ for $d$ large by [GW16, Theorem 1.1] ($i=0$; Theorem 1
on arXiv), and
$\mathbb EN_d\ge c_m\operatorname{Vol}_h(\mathbb RX)d^{m/2}/2$ for $d$ large by [GW14, Corollary 1.0.3] ($i=0$); see (I5) for the hypotheses, which are those of §1.
$\square$ [proved, using (I5)]

(Gayet–Welschinger state these bounds as $\limsup$ and $\liminf$; we do not claim that $d^{-m/2}\mathbb EN_d$ or $d^{-m/2}\operatorname{Var}N_d$ converges.)

**Corollary D (nodal domains).** Let $\Omega_d$ be the number of connected components of $\mathbb RX\setminus Z(s_d)$, and
$\beta:=\dim H_{m-1}(\mathbb RX;\mathbb Z/2)$. For $d\ge d_1$, almost surely
$$\Omega_d=b_0(\mathbb RX)+N_d-\operatorname{rank}\big(i_*:H_{m-1}(Z(s_d)\cap\mathbb RX;\mathbb Z/2)\to H_{m-1}(\mathbb RX;\mathbb Z/2)\big)\in\big[b_0(\mathbb RX)+N_d-\beta,\ b_0(\mathbb RX)+N_d\big].$$
Consequently $\operatorname{Var}\Omega_d\le C\,d^{m/2}$ for all $d\ge1$ and $\operatorname{Var}\Omega_d\ge c\,d^{m/2}$ for $d\ge d_0$.

*Proof.* For $d\ge d_1$, a.s. $X\notin\Delta$ (Lemma 6.1(a)), so $Z:=Z(s_d)\cap\mathbb RX$ is a smooth closed hypersurface of the closed manifold $M:=\mathbb RX$. Let $N(Z)$ be a closed
tubular neighbourhood and $W:=M\setminus\operatorname{int}N(Z)$, a compact $m$-manifold with boundary, homotopy equivalent to $M\setminus Z$. Each component of $W$ has
top relative homology $\mathbb Z/2$, so $\Omega_d=b_0(W)=\dim H_m(W,\partial W;\mathbb Z/2)=\dim H_m(M,N(Z);\mathbb Z/2)=\dim H_m(M,Z;\mathbb Z/2)$ (excision and
homotopy invariance). In the exact sequence $0=H_m(Z)\to H_m(M)\to H_m(M,Z)\to H_{m-1}(Z)\xrightarrow{i_*}H_{m-1}(M)$ (coefficients $\mathbb Z/2$),
$\dim H_m(M)=b_0(M)$ and $\dim H_{m-1}(Z)=b_0(Z)=N_d$, which gives the formula; $0\le\operatorname{rank}i_*\le\beta$. So $\Omega_d-N_d$ takes values in an interval of
length $\beta$, $\operatorname{Var}(\Omega_d-N_d)\le\beta^2/4$, and $|\sqrt{\operatorname{Var}\Omega_d}-\sqrt{\operatorname{Var}N_d}|\le\beta/2$; apply Theorems A and B. For
$d<d_1$, $\Omega$ is bounded on $\mathbb R^D$ by the argument of Lemma 4.1 applied to the semialgebraic family of complements
$\{P\in V:a(\xi)^TPa(\xi)\neq0\}$, so $\operatorname{Var}\Omega_d<\infty$. $\square$ [proved]

*Checks.* For $\mathbb S^m$, $i_*=0$ and $\Omega=N+1$ (the sheet's item (2)). For $\mathbb RP^2$ with one pseudo-line, $\Omega=1+1-1=1$; with one oval, $\Omega=2$.

---

## 10. Comparison with Kostlan's ensemble on $\mathbb S^m$

**Specialization.** Take $X=\mathbb CP^m$ with the standard conjugation and $L=\mathcal O(1)$ with the metric dual to the standard metric of the tautological
bundle, and $d=n$. By [Let19, §1, paragraph "The Kostlan–Shub–Smale polynomials"], $\mathbb RH^0(X,L^n)$ is the space of real homogeneous polynomials of
degree $n$ in $m+1$ variables, an orthonormal basis is $\big(\sqrt{(n+m)!/(\pi^mn!)}\sqrt{n!/\alpha!}\,x^\alpha\big)_{|\alpha|=n}$ (the $L^2$ product is a
multiple of the Bombieri product), and the induced metric on $\mathbb RP^m$ is the quotient of the round metric of the unit sphere. So $s_n$ is a constant
multiple of Kostlan's polynomial $P_n=\sum_\alpha a_\alpha\sqrt{n!/\alpha!}\,x^\alpha$, and the sheet's $f_n=P_n|_{\mathbb S^m}$ satisfies $Z(f_n)=\pi^{-1}(Z(P_n))$ for the
double cover $\pi:\mathbb S^m\to\mathbb RP^m$. Write $N_n:=N(Z(P_n)\cap\mathbb RP^m)$ and $N(f_n)$ for the count on $\mathbb S^m$.

**K1** [proved]. Theorems A and B give $\operatorname{Var}N_n\asymp n^{m/2}$ for every $m\ge2$, and Corollary D gives the same for the nodal domains of $\mathbb RP^m$.
In fact $\Omega(\mathbb RP^m)=N_n+1-\mathbf 1\{n\text{ odd}\}$ a.s.: in Corollary D, $H_{m-1}(\mathbb RP^m;\mathbb Z/2)=\mathbb Z/2$; two closed hypersurfaces with non-zero
classes intersect (the square of the hyperplane class is non-zero for $m\ge2$), so at most one component has a non-zero class, and the class of $Z(P_n)$ is
$n$ times the hyperplane class. So $\operatorname{Var}\Omega(\mathbb RP^m)=\operatorname{Var}N_n$.

**The relation between the two counts.** For $P_n\notin\Delta$, each component $C$ of $Z(P_n)\subset\mathbb RP^m$ has $\pi^{-1}(C)$ connected if $\pi_1(C)\to\pi_1(\mathbb RP^m)=\mathbb Z/2$
is onto (i.e. $C$ contains a loop that is not contractible in $\mathbb RP^m$), and two components exchanged by the antipodal map otherwise. Hence
$$N(f_n)=2N_n-N_{self},\qquad0\le N_{self}\le N_n,$$
where $N_{self}$ is the number of components of the first kind.

**K2** ($m=2$) [proved]. A component of a smooth real plane curve is an oval (two-sided, contractible in $\mathbb RP^2$, preimage two circles) or a pseudo-line
(one-sided, preimage one circle). Two pseudo-lines meet (their $\mathbb Z/2$ intersection number is $1$), so there is at most one, and there is one iff $n$ is
odd (the class of the curve in $H_1(\mathbb RP^2;\mathbb Z/2)$ is $n$ times the class of a line, and ovals have class $0$). So $N_{self}=\mathbf 1\{n\text{ odd}\}$ a.s.,
$N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$, and
$$\operatorname{Var}N(f_n)=4\operatorname{Var}N_n\qquad(m=2,\ n\ge1).$$
So for $m=2$ the sheet's item (1) and Theorems A–B for $\mathbb RP^2$ are equivalent up to the factor $4$.

**K3** ($m\ge3$) [proved]. Let $0<\varepsilon<1$, $z=(x_0,x_1)$, $w=(x_2,\dots,x_m)$, $Q_1:=|w|^2-\varepsilon|z|^2$, $Q_2:=|z|^2-\varepsilon|w|^2$, $P:=Q_1Q_2$ ($n=4$).
On $Z(Q_1)\cap Z(Q_2)$ we get $(1-\varepsilon^2)|z|^2=0$, so $z=0=w$: the zero sets are disjoint in $\mathbb RP^m$. Each $Z(Q_k)$ is smooth ($\nabla Q_k\ne0$ off $0$), so
$P\notin\Delta$ ($\nabla P=Q_2\nabla Q_1\ne0$ on $Z(Q_1)$). The preimage of $Z(Q_1)$ in $\mathbb S^m$ is $\{|z|^2=\frac1{1+\varepsilon},\ |w|^2=\frac\varepsilon{1+\varepsilon}\}\cong S^1\times S^{m-2}$,
connected; likewise for $Q_2$. So $N(P)=2$ on $\mathbb RP^m$, $N_{self}(P)=2$ and $N(P|_{\mathbb S^m})=2$. Both counts are locally constant off the discriminant
(Lemma 6.4(a) and [KV] Lemma 3.5′(a)) and Kostlan's law has a positive density on the coefficient space, so $P(N_{self}=2)>0$ for $n=4$. Multiplying by
$|x|^{n-4}$ (same zero set on $\mathbb S^m$, still smooth) gives the same for every even $n\ge4$. Hence for $m\ge3$, $N_{self}$ is not a.s. constant, and there is
no identity $N(f_n)=2N_n-\text{const}$.

**K4** ($m\ge3$) [open, not needed]. An exact relation between $\operatorname{Var}N(f_n)$ and $\operatorname{Var}N_n$. A component with connected preimage meets every
hyperplane $H$ (a non-contractible loop has intersection number $1$ with $H$), so $N_{self}\le b_0(Z(P_n)\cap H)$, and $Z(P_n)\cap H$ is a Kostlan hypersurface of
$H\cong\mathbb RP^{m-1}$. This bounds $\mathbb EN_{self}^2$ only by $O(n^{m-1})$, which is not $o(n^{m/2})$, so it does not transfer the order from one count to the
other. Both orders hold independently: on $\mathbb S^m$ by the sheet's item (1) ([KV], [KVL-B]), on $\mathbb RP^m$ by Theorems A and B.

*Odd $n$ (version 2.1).* For odd $n$, $N(f_n)=2N_n-1$ almost surely in every dimension $m\ge2$: exactly one component of $Z(P_n)$ has connected
preimage. (The class of $Z(P_n)$ in $H_{m-1}(\mathbb RP^m;\mathbb Z/2)$ is $n$ times the hyperplane class, hence non-zero, so some component $O$ has
non-zero class; $O$ has connected preimage, since otherwise its inclusion would factor through $\mathbb S^m$. Any other component with connected
preimage would contain a loop that is non-contractible in $\mathbb RP^m$, and such a loop meets $O$ (mod-2 intersection number $1$).) This was
verified with N094 item (6) (`targets/kostlan-variance-limit/AUDIT.md`) and checked independently by the auditor (`audit_hostile_A.md`,
"Confirmation of version 2"). So the exact relation that K4 asks for holds along odd $n$, with $\operatorname{Var}N(f_n)=4\operatorname{Var}N_n$.
K4 remains open for even $n\ge4$.

---

## 11. Literature check — verdict: **NEW AS FAR AS WE CAN TELL** (agreed in audit §7)

**Verdict.** We found no bound of the order $d^{m/2}$, upper or lower, for $\operatorname{Var}N_d$, and no variance bound with a power saving over $d^m$, for the
number of components of random real algebraic hypersurfaces in a general real projective manifold, including Kostlan hypersurfaces of $\mathbb RP^m$. The
order $d^{m/2}$ for $\mathbb S^m$ (Kostlan) is the repository's own N094 item (1).

**Nuance (audit §7).** For Kostlan curves in $\mathbb RP^2$, Theorems A–B (sheet item (5)) are equivalent to item (1) through K2,
$\operatorname{Var}N(f_n)=4\operatorname{Var}N_n$. For Kostlan hypersurfaces of $\mathbb RP^m$ with $m\ge3$ the statement is new, but its proof is that of (1)
without the antipodal pair. What is new is the general $(X,L,h)$: the uniform two-point non-degeneracy of the rescaled Bergman kernel down to the
diagonal (Prop. 5.1), and the transplant of both proofs. The audit's own searches (audit §7) found no further relevant result.

**What is known (papers read, at least the statements).**
- Expectation: Gayet–Welschinger [GW16] (upper bounds for expected Morse numbers, arXiv:1207.1579) and [GW14] (lower bounds for expected Betti numbers,
  arXiv:1303.3035); see also their surveys arXiv:1107.2288 ("What is the total Betti number of a random real hypersurface?") and arXiv:1307.5287
  ("Expected topology of random real algebraic submanifolds"). Fyodorov–Lerario–Lundberg, arXiv:1404.5349 (J. Geom. Phys. 2015), and Lerario–Lundberg,
  arXiv:1212.3823 ("Statistics on Hilbert's sixteenth problem"): expected numbers of components for Kostlan and related ensembles. All are first-moment
  results.
- Variance of volume and linear statistics: Letendre [Let19] (arXiv:1608.05658; asymptotics of order $d^{r-n/2}$ for the variance of linear statistics of
  $Z(s_d)$ in codimension $r\le n-1$), Letendre–Puchol (arXiv:1707.09771, Indiana Univ. Math. J. 2019). The corollary of [Let19] on connected
  components (Cor. 1.10 in the arXiv version) states $P(Z_d\cap U=\emptyset)=O(d^{-n/2})$ for open $U\subset\mathbb RX$: a hole probability, not a count variance.
- Moments and limit theorems for local quantities: Ancona–Letendre, arXiv:2307.10659 (finiteness of moments for zeros); Ancona–Gass–Letendre–Stecconi,
  arXiv:2501.10226 (cumulants of nodal volume and of the number of critical points, including Kostlan scaling limits); Stecconi–Todino,
  arXiv:2607.09946 (variance of nodal volume of random waves). These concern volumes and critical points, which are local functionals.
- Topology of real algebraic zero sets: Ancona, arXiv:1806.10481 (real Riemann surfaces), arXiv:2009.11951 (rarefaction of maximal hypersurfaces),
  arXiv:2109.13538 (complete intersections), arXiv:2205.06617 (prescribed components); Ancona–Cao, arXiv:2610.24134 (asymptotic total Betti numbers of big
  classes); Diatta–Lerario, arXiv:1812.10137; Kişisel–Bayraktar, arXiv:2604.18350 (nests and large components of random real algebraic curves); Lerario,
  arXiv:2411.04705 (survey); Subag, arXiv:2303.11924 (concentration for zero sets of large polynomial systems). None bounds $\operatorname{Var}N_d$.
- Component counts, variance: Nazarov–Sodin [NS20] (arXiv:2006.07730): $\operatorname{Var}N\ge L^\sigma$ for isometry-invariant ensembles on $\mathbb S^2$ with
  decay (and spherical harmonics); Priya, arXiv:2012.10302 (concentration for Laplace eigenfunctions); Beliaev–McAuley–Muirhead [BMM24, BMM25] and McAuley,
  arXiv:2601.04002 (Euclidean stationary fields on growing domains); Muirhead–Wigman, arXiv:2406.09659 (giant component on the sphere); Hirsch–Lachièze-Rey,
  arXiv:2411.11429; Cheng–Liu–Shao–Xu, arXiv:2610.37240 (Euclidean). None treats a general real projective manifold.
- Kostlan tails: Azaïs–Dalmao–De Castro, arXiv:2606.17665 and arXiv:2611.09459 (critical points of the Kostlan field); Aguirre–Nguyen–Wang,
  arXiv:2402.08773 (real roots, $m=1$). Not component counts in $m\ge2$.

**Searches run** (arXiv API at `https://export.arxiv.org/api/query`, sorted by submission date, about 05:35–05:50 PT; web searches at about 05:50
and about 06:05 PT; the number of results requested in parentheses):
- `abs:"real algebraic" AND abs:random AND abs:variance` (40); `abs:"random real algebraic"` (60);
- `au:Ancona` (30); `au:Gayet` (40); `au:Welschinger` (30); `au:Ancona AND au:Michele` (40); `au:Letendre` (40); `au:Lerario` (60);
- `abs:Kostlan AND abs:components` (40); `abs:"Bergman kernel" AND abs:"connected components"` (40); `abs:"nodal domains" AND abs:fluctuations` (40);
  one `all:"connected component..."` query;
- `id_list` lookups: 2109.13538, 1806.10481, 2205.06617, 2307.10659, 2610.24134, 2604.18350, 2009.11951, 2607.09946, 2606.17665, 2611.09459, 2610.37240,
  2601.04002, 2411.11429, 2406.09659, 2501.10226, 1812.10137, 2006.07730, and title/author lookups for the Dai–Liu–Ma and Ma–Marinescu papers;
- four web searches at about 05:50 PT on: variance of the number of connected components / random real algebraic geometry / Bergman kernel, 2025–2026 (two
  searches); "variance" with "Betti numbers" and "random real algebraic", Kostlan, nodal component fluctuations (two searches). Their exact query strings were
  not recorded. Web syntheses that attributed a variance of $b_0$ of order $d^{n/2}$ to Letendre or to other authors were checked against the papers
  and discarded (no such statement exists in the papers read);
- two web searches at about 06:05 PT with exact strings: "variance number of connected components random real algebraic hypersurface real projective manifold line bundle
  d^{n/2} 2026"; "\"Betti numbers\" random real algebraic hypersurfaces variance lower bound Bergman kernel 2025". New hit: Basu et al., J. London Math. Soc.
  2022 (arrangements; expectation only).

**Credit.** The upper bound follows the route of Beliaev–McAuley–Muirhead [BMM25] through the N096 finite-dimensional identity, as for the sheet's item (1).
The lower bound uses the blinking-circles mechanism of [NS20] in the form of [KVL-B]. The Bergman inputs are Dai–Liu–Ma [DLM06] and Ma–Marinescu [MM07, MM15],
in the form collected by Letendre [Let19, §3]. New here: the uniform two-point non-degeneracy of the rescaled Bergman kernel down to the diagonal (Prop. 5.1),
the transplant of both N094 proofs to $(X,L)$ (one singular point on $\Delta_{reg}$, jumps $\le1$, Hardt in place of Milnor, transversality in place of
semialgebraicity of $\Delta$), the nodal-domain formula of Corollary D, and the $\mathbb S^m$ versus $\mathbb RP^m$ comparison of §10.

---

## 12. Sheet text (recorded as N094 item (5))

Version 1 proposed a sheet text here, as a new item (4). The audit accepted it with two corrections and gave the accepted text in audit §9:
F4, cite [GW16, Theorem 1.1] in the journal numbering and complete the bibliographic data of GW16 and MM15; F5, number the item (5), since N094
already has an item (4). The coordinator recorded that text as N094 item (5), with the matching bullets in "Proof in brief", "Novelty and
credit" and "What remains", and with the additions listed under "Records" in the coordinator verdict of `AUDIT.md`. The version-1 proposal is
superseded and is not repeated here. The block of item (5) as recorded in commit `fd7630c6`, quoted verbatim from
`problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` (lines 146–160 at that commit):

```latex
\smallskip
\noindent Let $X$ be a smooth real projective manifold of complex dimension $m\ge2$ with real locus $\R X\neq\emptyset$, let $(L,h)$ be a
real Hermitian holomorphic line bundle of positive curvature, let $s_d$ be the standard Gaussian vector of $\R H^0(X,L^d)$ for the $L^2$
product defined by $h^d$ and the curvature volume form, and let $N_d$ be the number of connected components of $Z(s_d)\cap\R X$. For
$(\mathbb CP^m,\mathcal O(1),h_{FS})$ these are Kostlan's hypersurfaces of $\R P^m$, with $d=n$.
\begin{itemize}
\item[(5)] \emph{Real algebraic manifolds.} $\operatorname{Var}N_d\le C\,d^{m/2}$ for every $d\ge1$, and $\operatorname{Var}N_d\ge c\,d^{m/2}$
for every $d\ge d_0$, with constants $C,c>0$ and $d_0$ that depend on $(X,L,h)$ and are not effective. Hence
$\operatorname{Var}N_d\asymp d^{m/2}\asymp\E N_d$. The same holds for the number of components of $\R X\setminus Z(s_d)$.
\end{itemize}
Here $\E N_d\asymp d^{m/2}$ is due to Gayet and Welschinger \cite[Theorem~1.1]{GW16}, \cite[Corollary~1.3]{GW14}. For Kostlan's ensemble
with $m=2$, $N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$ almost surely, where $N_n$ counts the components in $\R P^2$, so
$\operatorname{Var}N(f_n)=4\operatorname{Var}N_n$ and (5) is equivalent to (1) in that case. For $m\ge3$ no such identity holds (two
components with connected preimage in $\mathbb S^m$ occur with positive probability for every even $n\ge4$), and (1) and (5) are proved
independently.
```

Commit `a41c495f`, which recorded item (6), later corrected the last sentence of this remark, since for odd $n$ the identity holds in every
dimension (see K4 in §10), and rewrote the real-algebraic bullet of "What remains".

---

## 13. Where an auditor should attack

(Version 1 list, kept as written. The audit answered every item in its §8 and found each correct; for item 8, GW16 is Theorem 1.1 in the
journal numbering (F4). The audit also found defects outside the list: F1–F3, fixed in version 2 (see "Version 2 changes"), and F5, a sheet
matter. Independent numerics for item 1 (the constant of Lemma 5.2), for the middle and far ranges of Prop. 5.1 and for K1–K2 of §10:
`code_audit_A/`, audit §6.)

1. **Lemma 3.1(a) and Lemma 5.2.** The conversion of (I3) to $\mathcal C^k$ bounds in rescaled charts (applied for each order $k\le8$ separately), and the claim
   that the covariance of $F_x$ is exactly the kernel of (I3) in the real normal trivialization. The near-diagonal bound $\det\hat S\ge c\rho^{2m+6}$ rests on
   $\|G_d(\rho)-G_d(0)\|\le C_4\rho$ with constants uniform in $x$ and $d$.
2. **The parallel-frame fact (§1) and Lemma 3.2.** Used to identify $\tilde U(x)$ with chart jets of $F_x$ and to make every jet quantity frame-independent.
3. **Lemma 6.2.** The Jacobian $|\det H|\,\Theta^{-1/2}$ with non-identity one-point covariance, and its cancellation against $\sqrt{\det TT^*}$ in Prop. 7.2.
4. **Theorem P and Lemma 6.5.** That N096/[KV] §4 uses only the properties listed in the proof of Lemma 6.5.
5. **Claim 8.1.** Transversality in place of semialgebraicity: the null set $Z_i=\{E_d(\cdot,p_i)=0\}\cap\mathbb RX$, Cor. 6.2′(c), and the projection argument.
6. **Lemma 4.1.** The fibre identification through $s\mapsto s^j$ and the affine model of $\mathbb RP^{D'-1}$ (only finiteness for each $d$ is used).
7. **Lemma D′ (D0).** Closeness of the 2-jet covariance of the background to Bargmann–Fock including the $\delta^2$ correction, uniformly over sites.
8. **(I5).** Theorem numbering in [GW14] (arXiv: Cor. 1.0.3; journal: Cor. 1.3) and the passage from Morse numbers to $b_0$ in [GW16].
9. **§10 K3.** The example and the openness of $\{N_{self}=2\}$ off the discriminant.

---

## 14. References

- [AW09] J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley, 2009.
- [BCR98] J. Bochnak, M. Coste, M.-F. Roy, *Real Algebraic Geometry*, Springer, 1998.
- [BMM24], [BMM25], [NS16], [NS20], [McA26]: as in the N094 sheet.
- [DLM06] X. Dai, K. Liu, X. Ma, On the asymptotic expansion of Bergman kernel, J. Differential Geom. 72 (2006), no. 1, 1–41; arXiv:math/0404494.
- [Fed69] H. Federer, *Geometric Measure Theory*, Springer, 1969.
- [GW14] D. Gayet, J.-Y. Welschinger, Lower estimates for the expected Betti numbers of random real hypersurfaces, J. London Math. Soc. (2) 90 (2014),
  105–120; arXiv:1303.3035.
- [GW16] D. Gayet, J.-Y. Welschinger, Betti numbers of random real hypersurfaces and determinants of random symmetric matrices, J. Eur. Math. Soc. 18 (2016),
  no. 4, 733–772; arXiv:1207.1579 (Theorem 1.1 of the journal version is Theorem 1 of the arXiv version).
- [KV] `targets/kostlan-variance/constructor_A.md` and `targets/kostlan-variance/AUDIT.md` (this repository).
- [KVL-B] `targets/kostlan-variance-lower/blind_reconstruction_A.md` and `targets/kostlan-variance-lower/AUDIT.md` (this repository).
- [Let19] T. Letendre, Variance of the volume of random real algebraic submanifolds, Trans. Amer. Math. Soc. 371 (2019), no. 6, 4129–4192; arXiv:1608.05658.
- [MM07] X. Ma, G. Marinescu, *Holomorphic Morse Inequalities and Bergman Kernels*, Progress in Math. 254, Birkhäuser, 2007.
- [MM15] X. Ma, G. Marinescu, Exponential estimate for the asymptotics of Bergman kernels, Math. Ann. 362 (2015), no. 3–4, 1327–1347; arXiv:1310.3776
  (the holomorphic case of Theorem 0.1 is Theorem 3.1 of the arXiv version).
- N096: the BV/heat-flow identity, as used in [KV] §4.

Third-party sources were kept in `/tmp` only.

---

## 15. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 05:35:39 — first time check; arXiv API searches (§11) under way until about 05:50; four web searches at about 05:50.
- 05:50:22 — reading the exact statements of (I1)–(I5) in the sources (Letendre §§2–3, Dai–Liu–Ma Thm 3.18′/4.18′, Ma–Marinescu Thm 0.1, Gayet–Welschinger).
- 05:58:08 — statements and numbering checked; general-case proofs checked against [KV] and [KVL-B].
- about 06:05 — two further web searches with recorded strings (§11).
- 06:09:15 — writing started (target folder created).
- 06:14:47–06:21:43 — §§0–7 written; [KV] §§2–5 reread for the transplanted statements.
- 06:26:37 — §§8–9 written; [KVL-B] §§1–4 reread; arXiv metadata for §11 re-fetched; four abstracts reread for the verdict.
- 06:29:57 — §§10–15 written; Letendre's theorem and section numbering checked against the source.
- 06:36:13 — full proofread: (I3) rechecked against [Let19, Thm 3.5]; formula for $\hat K$ in Prop. 5.1(b) and the middle-range constant corrected;
  §8 constants renamed ($C_{E1},C_{E2},C_{D2},c_J(r)$) to avoid clashes with Prop. 5.1 and (I3)–(I4); statement of Theorem A added in §7; analyticity
  argument in Claim 8.1 stated in a holomorphic frame; search times in §11 corrected. File final.

Version 2:
- 07:34:42 — version 2 started: audit §§4–9, the coordinator verdict in `AUDIT.md` and sheet item (5) read; [MM15] (arXiv source) rechecked
  for the distance in Thm 0.1 and the number of the holomorphic-case theorem.
- 07:38:48 — header, "Version 2 changes", §0 and §§1–2 edited (F3 in (I4) and "Distances on $\mathbb RX$"; R1, R2, R3, R5; F4 in (I5)).
- 07:43:25 — §3 (Lemma 3.3, (3.4)), Prop. 5.1 and the new remark, §6, Cor. 6.2′, the proof of Theorem A, §8 and Cor. C edited (F1–F4, R4,
  R6, R7); sheet confirmed unchanged since its commit of 07:33:37.
- 07:47:03 — §§11–14 edited (audit nuance; §12 replaced by the note and the verbatim quote of sheet lines 146–160, compared line by line by
  script; §13 note; bibliography data); leftover version-1 phrases checked; list of changes checked against the text. File final.

Version 2.1:
- 08:04:14 — after the auditor's confirmation of version 2 (07:57 PT): the sheet diff between commits `fd7630c6` and `a41c495f` checked;
  §12 quote labelled with commit `fd7630c6` and the correction by `a41c495f` noted; K4 note on odd $n$ added; Version 2.1 note added. File final.

