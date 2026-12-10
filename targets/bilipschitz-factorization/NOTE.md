STATUS (2026-12-10 05:30 PT): second pass VERIFIED (hostile B + blind B): the local scale factor of the NPS map is bounded below uniformly in N (no derivative bound), so the one-sided Lipschitz bound fails for the NPS construction (Problem prob:lip negative). N082 PARTIAL (stronger). See AUDIT.md.

# NOTE — N082 = P034-Q2: bi-Lipschitz (or $C^1$) factorization $F=\varphi\,(U\circ h)$ for $\Delta F+qF=0$

Status of the problem: **STILL OPEN** (openness re-checked Dec 8, 2026; see §0). The variant (Q2-NPS) (is the NPS map
itself uniformly bi-Lipschitz?) is **false** by constructor A, Corollary 5.1 (unaudited; modulo standard cited facts).
Files: `constructor_A.md` (first attack), `code_A/` (numerics of constructor A).

## 0. Openness re-check (Dec 8, 2026)
The openness block (`catalog/openness/C2_nodal.md`, "### P034-Q2", searches of Dec 6, 2026) found no bi-Lipschitz/$C^1$ version.
New searches (Dec 8, 2026):
- arXiv API, newest first: `all:"local asymmetry"` (34 hits, none relevant), `all:quasiconformal AND all:Schrodinger` (0),
  `all:"nodal" AND all:"quasiconformal"` (4: 2505.04774, 2404.06980, 2401.00441, 1804.00017; none about bi-Lipschitz factorization),
  `all:asymmetry AND all:eigenfunctions` (39, none relevant), `all:Beltrami AND all:eigenfunctions` (246, newest 8 scanned, none relevant),
  `all:"bi-Lipschitz" AND all:"Beltrami"` (2, irrelevant), `au:Sodin` (newest 8, none relevant).
- Web search (3 queries) on bi-Lipschitz factorization / removal of $\sqrt{\log\log\lambda}$: nothing new. One search engine's
  auto-generated summary claimed the qc map "is bi-Lipschitz when the perturbation is small"; the cited pages (arXiv 2602.07128,
  LMNN Invent. Math. 2025, arXiv 2505.04774) were read and contain **no such statement** (they use only the qc factorization).
- Related but different: Mateu–Orobitg–Verdera, "Extra cancellation of even Calderón–Zygmund operators and quasiconformal mappings",
  J. Math. Pures Appl. 91 (2009), arXiv:0802.1185: $\mu=\sum_j\mu_j\chi_{\Omega_j}$ with $\mu_j\in\mathrm{Lip}(\varepsilon,\Omega_j)$,
  $\partial\Omega_j\in C^{1+\varepsilon}$ gives a bi-Lipschitz qc map; they remark that characterizing the $\mu$ that give bi-Lipschitz
  maps "is hopeless". Not applicable here (no interface structure near clustered critical points, and no uniformity).

## 1. Source (verbatim)
F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005)
879–910, arXiv:math/0402412 (v2). Section 7.1 "Quasi-conformal or $C^1$-smooth?", p. 30 of the arXiv v2 PDF
(`data/src/P034/main.tex`, lines 1579–1598):

> The link between harmonic functions and Laplace-Beltrami eigenfunctions on surfaces given in Lemma 3.4 above plays a crucial role
> in the present paper. Recall that the lemma states that, for any solution $F$ to the Schrödinger equation $\Delta F+qF=0$ in the
> disc $\mathbb D$ with small smooth potential $q$, there exist a harmonic function $U\colon\mathbb D\to\mathbb R$, a positive function
> $\varphi$, and a quasi-conformal homeomorphism $h$ of $\mathbb D$ such that $F=\varphi\cdot(U\circ h)$. It remains unclear to us
> whether $h$ can be chosen to be $C^1$-smooth (or Lipschitz) with controlled differential:
> $$\|dh\|,\ \|dh^{-1}\|\le C(\|q\|).$$
> Such a result would immediately remove the double logarithm in the area estimates presented in Theorems 1.4 and 3.2. The refined
> estimates would be sharp in view of Theorem 1.5.

Context in the paper (verified in the TeX): Section 3 assumes $\|q\|:=\max_{\mathbb D}|q|<\varepsilon_0$ (line 669).
Lemma 3.3 (line 691): there is a positive solution $\varphi$ with $1-c_1\|q\|\le\varphi\le1$ (Neumann series of Green potentials,
$\varphi=\psi/\|\psi\|$). Lemma 3.4 (lines 723–776, p. 13): for every nonzero solution $F$ there are a $K$-qc homeomorphism
$h:\mathbb D\to\mathbb D$, $h(0)=0$, and a harmonic $U$ with $F=\varphi\,(U\circ h)$, $K\le1+c_2\|q\|$. Proof: $u=F/\varphi$ solves
$\operatorname{div}(\varphi^2\nabla u)=0$; with the stream function $v$ ($\varphi^2u_x=v_y$, $\varphi^2u_y=-v_x$), $w=u+iv$ solves
$w_{\bar z}=\mu w_z$,
$$\mu=\frac{1-\varphi^2}{1+\varphi^2}\cdot\frac{u_x+iu_y}{u_x-iu_y}=m\,\frac{\overline{u_z}}{u_z},\qquad m:=\frac{1-\varphi^2}{1+\varphi^2}\in[0,c\|q\|],$$
and $h$ is the normalized solution of the Beltrami equation, $W=w\circ h^{-1}$ analytic, $U=\operatorname{Re}W$.
We call this $h$ the **NPS map** $h_{\rm NPS}$.

## 2. Precise statements to attack
Notation. $\mathbb D$ unit disc, $r\mathbb D=\{|z|<r\}$. $q\in C^\infty(\overline{\mathbb D})$ real, $\|q\|=\|q\|_{L^\infty(\mathbb D)}$.
$F\not\equiv0$ real, $\Delta F+qF=0$ in $\mathbb D$. *Admissible factorization*: $(\varphi,U,h)$ with $\varphi>0$ a solution of the
same equation, $U$ harmonic in $h(\mathbb D)$, $h$ a homeomorphism of $\mathbb D$ onto a domain, $F=\varphi\,(U\circ h)$.
A map is $L$-bi-Lipschitz on $E$ if $L^{-1}|z_1-z_2|\le|h(z_1)-h(z_2)|\le L|z_1-z_2|$ for $z_1,z_2\in E$.

Ambiguities and the interpretation fixed here.
(a) "$h$ of $\mathbb D$": in Lemma 3.4, $h$ maps $\mathbb D$ onto $\mathbb D$ with $h(0)=0$.
(b) The norms $\|dh\|,\|dh^{-1}\|$ are taken on all of $\mathbb D$ in the text, but $F$ is only assumed to solve the equation in
$\mathbb D$, so boundary behaviour can be wild; for the application only an interior statement is needed (see below).
(c) "$\varphi$ positive": in Lemma 3.4 it is the solution of Lemma 3.3; we allow any positive solution with $|\varphi-1|\le C\|q\|$.
(d) "$C^1$ (or Lipschitz)": we attack the bi-Lipschitz version (weaker, and sufficient for the application).

**Main statement (Q2-int).** There are $\varepsilon_0>0$ and $L<\infty$ such that for every $q$ with $\|q\|\le\varepsilon_0$ and every
nonzero solution $F$ there is an admissible factorization with $h:\mathbb D\to\mathbb D$ a homeomorphism, $h(0)=0$, $h$ $K$-qc with
$K\le1+C\|q\|$, $|\varphi-1|\le C\|q\|$, and $h$ $L$-bi-Lipschitz on $\frac12\mathbb D$. (Strong form: $L=L(\|q\|)\to1$ as $\|q\|\to0$.)

Why (Q2-int) suffices for the application (to be re-checked by the auditor): with $F(0)=0$,
$\operatorname{Area}(\{F>0\}\cap\frac12\mathbb D)\ge L^{-2}\operatorname{Area}(\{U>0\}\cap h(\frac12\mathbb D))$, and
$h(\frac12\mathbb D)\supset\rho\,\mathbb D$ with $\rho=\rho(K)>0$ by Mori's inequality; Theorem 2.2 applied to $U(\rho\,\cdot)$ and
the doubling comparison in the proof of Lemma 3.9 give $\ge c/\log\beta^*(F)$, i.e. Theorem 3.2 and Theorem 1.4 without
$\sqrt{\log\log}$.

Variants. (Q2-glob): bi-Lipschitz on all of $\mathbb D$ (the literal text). (Q2-NPS): is $h_{\rm NPS}$ itself $L$-bi-Lipschitz on
$\frac12\mathbb D$? (Q2-$C^1$): $h\in C^1(\frac12\mathbb D)$ with $\|dh\|,\|dh^{-1}\|\le C$. (Q2-weak): $\varphi$ only required
positive with $c\le\varphi\le C$ (no equation) — still suffices for the application.

## 3. Known results (exact constants; verified in the TeX unless marked)
- Lemma 3.3: $1-c_1\|q\|\le\varphi\le1$; Lemma 3.4: $K\le1+c_2\|q\|$, $h(\mathbb D)=\mathbb D$, $h(0)=0$.
- Mori (as quoted, eq. (3.7)): $\frac1{16}|z_1-z_2|^K\le|h(z_1)-h(z_2)|\le16|z_1-z_2|^{1/K}$; Astala: $\operatorname{Area}h(E)\le c_3\operatorname{Area}(E)^{1/K}$.
- Lemma 3.9: $\operatorname{Area}\{F>0\}\ge c_4(\log\beta^*(F))^{-1-c_2\|q\|}$; Theorem 3.2 (rescaling): $\ge c/(\log\beta^*\sqrt{\log\log\beta^*})$,
  $\beta^*(F)=\max(\sup_{D\subset\mathbb D}\beta(D,F),3)$.
- Theorem 2.2 (harmonic $u$, $u(0)=0$): $\operatorname{Area}\{u>0\}\ge c_0/\log\beta^*(\mathbb D,u)$; Theorem 1.5: $1/\log\lambda$ is sharp on $\mathbb S^2$.
- Nothing beyond the qc factorization is known for P034-Q2 (openness block + §0). Later works (LMNN, Invent. Math. 241 (2025);
  Logunov–Malinnikova review arXiv:1908.01639) use the same qc factorization; the review: "The extra factor of log log λ is the
  price payed for using quasiconformal mappings."
- General Beltrami facts used as benchmarks: $\mu\in C^\alpha$ ⇒ $h\in C^{1,\alpha}$ (Schauder); $\mu\in L^\infty$, $\|\mu\|_\infty\le k$
  ⇒ only Hölder; radial stretch $z|z|^{\alpha}$ has $\mu=\frac{\alpha}{2+\alpha}\frac{z}{\bar z}$ and is not bi-Lipschitz at $0$.

## 4. Case split / sub-questions (tractability)
- S1 (structure, easy): describe **all** admissible factorizations. Result (constructor A, Thm 1): for every admissible $h$,
  $\mu_h=\kappa\,\overline{u_z}/u_z$ a.e. with $\kappa=(1-c)/(1+\bar c)$, where $c$ ranges over complex functions with $|c-1|$ small
  and $\operatorname{Re}\partial_z(c\,\overline{u_z})=0$ (NPS: $c=\varphi^2$). The phase $\overline{u_z}/u_z$ is forced.
- S2 (one critical point of order $k$, homogeneous model, easy): exact solution, bi-Lipschitz uniformly in $k$.
- S3 (no critical points, oscillating zero-free $u_z$, model $u_z=e^{\lambda z}$): exact plane-wave solution, bi-Lipschitz uniformly in $|\lambda|$.
- S4 (constant amplitude $\kappa$; Teichmüller/flat-structure maps for polynomial $u_z=G$): is the solution of
  $h_{\bar z}=\kappa\frac{\overline G}{G}h_z$ bi-Lipschitz with a constant depending only on $|\kappa|$ ("Lemma T")? **No** (constructor A,
  Thm 5). First order: residue formula for $B(\overline G/G)$, and for $G_N=(w^N-1)/(w-1)$ (zeros on a ring, one gap at $1$)
  $B(\overline{G_N}/G_N)(1)=1-H_N\sim-\log N$; holomorphic dependence on $\kappa$ turns this into the nonlinear statement.
- S5 (the real NPS coefficient $m\,\overline{u_z}/u_z$): a blow-up at a point with $\varphi\ne1$ reduces it to S4, so (Q2-NPS) is false
  (constructor A, Cor 5.1), already for $q\equiv\lambda\ne0$ and any positive $\varphi$. Done (unaudited).
- S6 (negative direction for (Q2-int)): mechanism found: inside the ring, $u\approx-\log|1-w|$ over $\approx\log N$ scales, and the
  forced phase is the resonant radial-stretch mode about the gap point. The concentric two-level values telescope (no accumulation)
  but non-concentric configurations accumulate. To disprove (Q2-int) one must defeat **every** admissible amplitude, not only $c=\varphi^2$.
- S7 ((Q2-glob), boundary): likely false for $h_{\rm NPS}$ when $F$ is wild near $\partial\mathbb D$; not needed.
- S8 (smallest open test case for (Q2-int)): $q\equiv\lambda$, $u$ containing rescaled rings with a gap at many points/scales. A constant
  holomorphic correction $A$ in $c=\varphi^2+\overline Ae^{-\bar s}$ removes the obstruction at one point; is there a choice handling all of them
  with a uniform bi-Lipschitz bound? (constructor A §7, including an exact weighted-divergence reformulation of admissibility.)

## 5. Forbidden / false routes
- Using only $\|\mu\|_\infty\le c\|q\|$: false (radial stretch). Any proof must use the phase $\overline{u_z}/u_z$ (negative winding
  $e^{-2ik\theta}$ at a critical point of order $k$; only the angular mode $e^{2i\theta}$ about a point is resonant for the Beurling transform).
- Modulus / angular-dilatation inequalities (Reich–Walczak, Lehto type) alone: they lose a factor $1+O(|\mu|^2)$ per scale, i.e. a
  power-law error over many scales; insufficient for bi-Lipschitz (they are not sharp at second order even for the exact model S2).
- $C^1$ for $h_{\rm NPS}$: false at critical points of order $\ge2$ where $\varphi\ne1$ (any $C^1$ admissible $h$ has conformal
  differential there; constructor A, Prop. 2.2), so $C^1$ needs $\kappa\to0$ at such points.
- Global holomorphic interpolation of the amplitude (choose $c=\varphi^2+\overline{Ae^{-s}}$, $A$ holomorphic, to kill $\kappa$ at all
  critical points): unbounded cost for clustered critical points (interpolating $\bar z$ at $N$ points of a circle of radius $\delta$
  needs $|A|\sim2^{N}\delta$ on the circle of radius $2\delta$).
- Area-distortion / Hölder (Astala, Mori) bounds: these are exactly what gives the $\sqrt{\log\log}$ loss.
- Double-precision evaluation of the residue formula of constructor A with many/clustered zeros: catastrophic cancellation; use
  high precision (`code_A/scan_mp.py`).
- Random-configuration numerics for $B(\overline G/G)$: they stay bounded ($\le2.2$) and miss the bad configurations; use adversarial
  optimization (`code_A/adversarial2.py`), which finds the ring with a gap.
- Any proof of (Q2-int) through $h_{\rm NPS}$, or through a uniform bound for constant-amplitude maps (Lemma T): both false
  (constructor A, Thm 5, Cor 5.1).
- Disproving (Q2-int) by a single-point blow-up: impossible, since at any one point the amplitude can be made to vanish
  (constructor A §7).

## 6. Claims ledger
**Coordinator's verdict (2026-12-08 12:38 PT; `AUDIT.md`):** VERIFIED (hostile + blind): Theorem 1, Theorem 3, Proposition 3.4, Proposition 4.3
(with Theorem 4), Corollary 5.1 (with φ bounded above and below: the NPS map is not uniformly bi-Lipschitz). Hostile only: Corollary 2.3, Theorem 5.
**N082 PARTIAL (modest).** (Q2-int) open; (Q2-Lip) for the NPS map open (it would suffice for the application). The tags below are constructor A's.

Tags: [proved, unaudited] = full written proof exists (pointer), not yet audited; [numerical]; [conditional on X]; [failed]; [to prove].
| # | Claim | Tag | Where |
|---|---|---|---|
| C1 | Structure theorem S1 (all admissible $\mu_h$ are $\kappa\,\overline{u_z}/u_z$ with the constraint on $c$) | [proved, unaudited] | constructor_A §1 Thm 1 |
| C2 | Explicit sub-family $c=\varphi^2+\overline{A}\,\overline{e^{-s}}$ ($A$ holomorphic, $u_z=e^sG$) | [proved, unaudited] | constructor_A §1 Cor 1.3 |
| C3 | Rigidity: $h$ admissible, differentiable at a critical point of order $k\ge2$ with invertible differential ⇒ $Dh$ conformal there | [proved, unaudited] | constructor_A §2 Prop 2.2 |
| C4 | Exact model S2: $\mu=b(\bar z/z)^k$ ⇒ $h=(z^{k+1}+b\bar z^{k+1})^{1/(k+1)}$, $\frac{1+|b|}{1-|b|}$-bi-Lipschitz, uniform in $k$ | [proved, unaudited] | constructor_A §3 Thm 3 |
| C5 | Exact model S3 (plane wave) uniform bi-Lipschitz | [proved, unaudited] | constructor_A §3 Prop 3.4 |
| C6 | Residue formula for $B(\overline G/G)$, $G$ polynomial, exact for every disc containing the zeros; Hermite closed form | [proved, unaudited] | constructor_A §4 Thm 4, Cor 4.2 |
| C7 | Exact values: two levels $-(\bar a/a)^{N+M+1}\frac{M}{(N+1)(N+M+1)}$ (telescoping); ring with a gap $B(\overline{G_N}/G_N)(1)=1-H_N$ | [proved, unaudited] | constructor_A §4 Prop 4.3 |
| C8 | Ring with a gap is the maximizer of $\lvert B(\overline G/G)(z_0)\rvert$ over $n$ simple zeros, value $H_{n+1}-1$ ($n\le24$) | [numerical] | constructor_A §6 |
| C9 | Lemma T (uniform bi-Lipschitz for constant-$\kappa$ maps, all polynomial $G$) | [failed]: false, constructor_A Thm 5 (proved, unaudited, modulo cited F7, F8) | constructor_A §5 |
| C10 | Route "Lemma T + slowly varying amplitude ⇒ (Q2-NPS) ⇒ (Q2-int)" | [failed] (Lemma T false) | constructor_A §5 |
| C11 | (Q2-int) | [to prove] | — |
| C12 | (Q2-NPS) is false: for $q\equiv\lambda\ne0$ small and any positive $\varphi$, $\sup_F$ bi-Lipschitz constant of $h_{\rm NPS}$ on $\frac12\mathbb D$ is $\infty$ | [proved, unaudited, modulo cited F6–F8] | constructor_A §5 Cor 5.1 |
| C13 | Admissible amplitudes with $\lvert c-1\rvert\le\varepsilon$ ⟺ fields $E$ with $\operatorname{div}E=\nabla\log\varphi\cdot\nabla u$, $\lvert E\rvert\le\frac\varepsilon2\lvert\nabla u\rvert$ | [proved, unaudited] | constructor_A §7 |
