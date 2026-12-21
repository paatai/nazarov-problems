Curated by Paata Ivanisvili

**STATUS: PARTIAL** — Theorem A (existence and identification of $\lim_n n^{-m/2}\operatorname{Var}N(f_n)$) is PROVED for every $m\ge2$ and VERIFIED (coordinator verdict 07:50 PT). The hostile audit A found it VALID WITH FIXES, and all fixes are applied in this version 2; the level-1 blind reconstruction A proved H1–H4 independently. It is recorded as item (6) of the N094 sheet in commit a41c495f. Theorem B (CLT with normalisation $n^{m/4}$) is NOT proved; §11 names a first missing lemma.

*Summary.* For Kostlan's ensemble $f_n$ on $\mathbb S^m$, $m\ge2$, we prove
$$\lim_{n\to\infty}n^{-m/2}\operatorname{Var}N(f_n)=2\,|\mathbb S^m|\,\sigma^2_{BF}(m)\in(0,\infty).$$
Here $|\mathbb S^m|$ is the volume of the unit sphere and $\sigma^2_{BF}(m)=\lim_{R\to\infty}\operatorname{Var}N_{BF}(\Lambda_R)/\operatorname{vol}(\Lambda_R)$ is the Bargmann–Fock (BF) nodal-count constant. It is the constant of [BMM24, Thm 1.2] and of [McA26, Theorem 2.3(1)] (arXiv v2 numbering), and it is positive by [BMM24, Thm 1.3]. This confirms the planner's guess $2\operatorname{vol}(\mathbb S^m)\sigma^2_{BF}$. The proof is the planner's Route 2, made exact:
- The finite-$n$ identity $\operatorname{Var}N=\int_0^1\Phi'$ of `targets/kostlan-variance` is rewritten as a signed two-point Kac–Rice integral whose weights are the jumps of $N$ at the two singular points.
- On a "good" event, the jump at a singular point equals twice a jump computed inside a ball of fixed radius $R$ around it. The factor $2$ is the antipodal copy.
- The Palm (conditioned) local fields converge to Palm BF fields.
- Dominated convergence uses the $n$-uniform bounds of `targets/kostlan-variance` §6–7.

The good event fails with probability tending to $0$ as $R\to\infty$, because a Palm BF field has at most one unbounded nodal component almost surely. This is transferred from Severo's uniqueness theorem [Sev23] (valid for BF in every dimension) by Cameron–Martin and a small-value/flow stability argument. The argument is the same for every $m\ge2$ and never uses a finite-range approximation; Gaussian tails enter only through Cameron–Martin and Gaussian decay bounds.

Planner checks:
- The identity $N(\mathbb S^m)=2N(\mathbb{RP}^m)-N_{self}$ holds.
- $N_{self}\in\{0,1\}$ holds for $m=2$ (where $N_{self}=n\bmod 2$) and for odd $n$ (where $N_{self}=1$). It is false for $m\ge3$ and even $n\ge4$: Clifford-type tori occur with positive probability.
- BMM24's $\sigma^2$ is the variance per unit volume of the cube $[-R,R]^d$, the same constant as McAuley's.

Literature verdict: NEW AS FAR AS WE CAN TELL (§12). The hostile audit agrees, provided McAuley's anticipation [McA26, §2.5] is credited; §12 credits it.

## Version 2.1

Version 2: md5 `c2660cdbc0559f4609b5d50d929d9036`, 809 lines, commit 0e3a5a2e. The auditor confirmed it with remarks at 08:18 PT (section "Confirmation of version 2" of `audit_hostile_A.md`, md5 `6c47e50e75ce75cdc2bfd78aa5807c35`, commit e61a56d6). Version 2.1 makes only the two editorial edits suggested there:
- C1 (§10, second proof of $N_{self}=1$ for odd $n$): the reason why the involution flips exactly one edge is now given in the file (the centre of the tree; the involution preserves distances).
- C2 (Lemma 6.1(iii), last clause): the radii in $\{r_1\}\cup\{R_k\}$ are now explicitly those in $(0,\pi\sqrt n/2)$, the range where (iii) is stated. §9.1 uses $r_1$ and $R=R_k$ with $r_1<R$ and $R+1<\pi\sqrt n/2$, so it reads as before.

Nothing else is changed.

## Version 2 changes

Version 1: md5 `1d47310c84c5f0ef27ff705b5cb6e9a4`, 676 lines, commit a74c0575. Version 2 applies the required fixes F1–F5 and the optional remarks R1–R8 of the hostile audit `audit_hostile_A.md` (md5 `622287a2d8818a89b18ec596a3ac95fb`, §§7–8).

No theorem statement is changed: Theorem A, Corollaries A.1–A.3, Proposition C and the target Theorem B read as in version 1. The only changed statement is Lemma 6.1(iii) (F1). Its new form is what the proof gives, and it is all that is used.

| Change | Where |
|---|---|
| STATUS line: the verification is recorded; "a first missing lemma" (F4) | header |
| literature verdict: the audit's agreement and the McAuley credit | header |
| tags: the audit's verdicts; Thm B row "A first missing lemma (B1)" (F4); §9.4 row (R6) | §0 |
| "[McA26, Theorem 2.3] (arXiv v2 numbering)" (F5(d)) | summary, §1, §2.2, §9.3, §11 |
| $c(\xi_0+\kappa Y(p_0))=\kappa+o(\kappa)$ is a consequence of [KV, Lemma 3.1(b)], not part of it (R5) | §2.1 |
| $Z_n=\emptyset$ for $n\ge3$, with a short proof (R3) | §2.1 |
| [BMM24]: Ann. Probab. 52 (2024), no. 3, 882–922 (R8) | §2.3, §15 |
| [Sev23]: IMRN 2024, no. 11, 9002–9009 (F5(e)); Lemma 2.4 is stated for product-measurable sets (F3) | §2.4, §15 |
| the avoidance set $\mathcal Z$ is kept, and noted to be empty (R3) | §4 |
| general $x$ (R2) | §5, proof of Lemma 5.3 |
| item (iii) for each fixed $r$, with a remark on the false uniform version (F1) | §6, Lemma 6.1 |
| in (i)(b), the $\Sigma_\rho$ step is noted vacuous (R3) and the bullet "near $\pm p_0$" is removed (R4) | §6, Lemma 6.1 |
| balls instead of cubes; $\mathcal O\subset C^3(\mathbb R^m)$; local constancy by Lemma 4.2's argument (F2(a)) | §7 preamble |
| Lusin–Souslin and joint measurability before Step 1 (F3); Bulinskaya on spheres in Steps 1–2 (F2(a)) | §7, Lemma 7.2 |
| $r_4:=\max(r_2(1,u),r_3)$, fixed before $\kappa_2\le1$ (R1) | §7, Lemma 7.3 |
| the audit's BF Monte Carlo as an independent check (R6) | §9.4 |
| $Q_{1/2}Q_2$ is numerically more robust than $Q_1Q_4$ (R7); the audit's tree proof of $N_{self}=1$ | §10 |
| heading; "Expected to follow by the method of Theorem A (not written)"; (B3) rewritten; (B4) cites [McA26, §5.3]; the opinion is marked (F4) | §11 |
| credit for [McA26, §2.5] (F5(c)); the audit's additional works and searches | §12 |
| the proposed text is replaced by a note and verbatim quotes of the recorded blocks of a41c495f, checked by script (F5) | §13 |
| the audit's verdict on each attack point | §14 |
| references updated; the audit file added | §15 |
| version-2 entries | §16 |

F3 is applied with $C^3(\mathbb R^m)$ in place of $C^1(\mathbb R^m)$. $C^3$ is the topology of §4, so Lemma 4.2 applies verbatim to the paths used in the §7 preamble; the measure-theoretic content of F3 is unchanged.

---

## 0. Claim ledger

| # | Claim | Tag |
|---|---|---|
| Thm A | $\lim n^{-m/2}\operatorname{Var}N(f_n)=2\lvert\mathbb S^m\rvert\sigma^2_{BF}(m)$, every $m\ge2$ | [proved; VERIFIED — hostile audit A: VALID WITH FIXES (F1–F3, applied in v2); blind reconstruction A, level 1; recorded as N094 item (6)] |
| Cor A.1 | the limit is $>0$; for every $c<2\lvert\mathbb S^m\rvert\sigma^2_{BF}$, $\operatorname{Var}N(f_n)\ge c\,n^{m/2}$ for $n\ge n_0(c,m)$ | [proved, from Thm A and [BMM24, Thm 1.3]; audit: VALID] |
| Cor A.2 | same limit for the number of nodal domains | [proved, from Thm A and `kostlan-variance` §8.1; audit: VALID] |
| Cor A.3 | for $m=2$ (all $n$), and along odd $n$ (all $m$): $n^{-m/2}\operatorname{Var}N_{\mathbb{RP}^m}(f_n)\to\operatorname{vol}(\mathbb{RP}^m)\,\sigma^2_{BF}$ | [proved, from Thm A and Prop C; audit: VALID] |
| Prop 3.1, Cor 3.2 | signed two-point formula for $\Phi'(t)$ with jump weights $j_p$; reduction to one point with an $n$-uniform majorant | [proved; audit: VALID] |
| Lemmas 4.0–4.6 | gluing; local graphs stable along admissible paths; resolved local graphs $\Gamma^\pm$; stability under $C^2$ limits; Borel measurability | [proved; audit: VALID] |
| Lemma 5.2 | localisation on the sphere: $j_p(\xi)=2\,\mathsf j_R(g)$ on $\mathsf{Good}_R$ | [proved; audit: VALID] |
| Lemma 5.3 | localisation in BF: McAuley's $d_0\Phi_\infty=\mathsf j_R$ on $\mathsf{Good}_R$ | [proved; audit: VALID (R2, applied)] |
| Lemmas 6.1–6.2 | Palm regularity on the sphere and in BF (Bulinskaya) | [proved; audit: Lemma 6.1 VALID WITH FIX (F1: item (iii) now for each fixed $r$), Lemma 6.2 VALID] |
| §7 preamble, Lemmas 7.1–7.3 | Borel measurability of $N_\infty$; small values; transfer of [Sev23] to the Palm BF fields; compactly supported resolutions | [proved; audit: preamble VALID WITH FIX (F2, applied), Lemma 7.1 VALID, Lemma 7.2 VALID WITH FIX (F3, applied), Lemma 7.3 VALID (R1, applied)] |
| Prop 7.4 | Palm BF: $\mathsf{Good}_R$ holds for all large $R$, a.s. (via [Sev23]) | [proved; audit: VALID] |
| Lemmas 8.1–8.2 | local convergence of kernels; Palm local fields converge in law in $C^3$ | [proved; audit: VALID] |
| Prop C(a) | $N(\mathbb S^m)=2N(\mathbb{RP}^m)-N_{self}$ | [proved — elementary; audit: VALID] |
| Prop C(b) | $n$ odd: $N_{self}=1$; $m=2$: $N_{self}=n\bmod2$ | [proved; audit: VALID, with a second proof for odd $n$] |
| Prop C(c) | planner's "$N_{self}\in\{0,1\}$" for $m\ge3$, $n$ even $\ge4$ | [failed — false with positive probability; explicit examples; audit: VALID (R7)] |
| Thm B | CLT: $(N-\mathbb EN)/n^{m/4}\Rightarrow N(0,2\lvert\mathbb S^m\rvert\sigma^2_{BF})$ | [failed — not proved; open. A first missing lemma (B1), §11] |
| §9.4 | implied numerical values of $\sigma^2_{BF}(2)$, $\sigma^2_{BF}(3)$ | [numerical — evidence only; for $m=2$ the audit's independent BF Monte Carlo agrees to within 3–6%] |

No step of any proof depends on numerics. No constant is optimised (owner directive).

---

## 1. Statements

**Setting.** $f_n(u)=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}\xi_\alpha u^\alpha$ on $\mathbb S^m\subset\mathbb R^{m+1}$, with $\xi_\alpha$ i.i.d. $N(0,1)$, so that
$\mathbb Ef_n(u)f_n(v)=(u\cdot v)^n$. $N(f_n)$ is the number of connected components of $Z(f_n)$; a.s. $Z(f_n)$ is a smooth closed hypersurface.
$F$ is the BF field on $\mathbb R^m$, $\mathbb EF(x)F(y)=e^{-|x-y|^2/2}$. $N_{BF}(\Lambda_R)$ is the number of components of $Z(F)$
contained in the cube $\Lambda_R$ (meeting $\Lambda_R$ but not $\partial\Lambda_R$), and
$$\sigma^2_{BF}(m):=\lim_{R\to\infty}\frac{\operatorname{Var}N_{BF}(\Lambda_R)}{\operatorname{vol}(\Lambda_R)} .$$
The limit exists and does not depend on the normalisation of the cube: [BMM24, Thm 1.2] use $\Lambda_R=[-R,R]^m$ and divide by
$\operatorname{Vol}(\Lambda_R)$; [McA26, Theorem 2.3(1)] (arXiv v2 numbering) uses $\Lambda_R=[-R/2,R/2]^m$ and divides by $R^m=\operatorname{vol}(\Lambda_R)$. Both are the same functional (the
component count, level $0$) of the same field, so the two limits coincide.

**Theorem A.** For every $m\ge2$,
$$\lim_{n\to\infty}n^{-m/2}\operatorname{Var}N(f_n)=2\,|\mathbb S^m|\,\sigma^2_{BF}(m),$$
and $\sigma^2_{BF}(m)=\int_{\mathbb R^m}e^{-|x|^2/2}\int_0^1\mu^t_{x,0}\big(d_x\Phi_\infty\,d_0^t\Phi_\infty\big)\,dt\,dx$ with McAuley's notation
(§2.2), $\Phi$ being the nodal component count.

**Corollary A.1.** $\sigma^2_{BF}(m)>0$ [BMM24, Thm 1.3]. Hence for every $c<2|\mathbb S^m|\sigma^2_{BF}(m)$ there is $n_0$ with
$\operatorname{Var}N(f_n)\ge c\,n^{m/2}$ for $n\ge n_0$. (A second proof of item (1)(b) of the N094 sheet, with the asymptotic constant identified; $n_0$ is not effective.)

**Corollary A.2.** The number of nodal domains $N(f_n)+1$ (a.s., `kostlan-variance` §8.1) has the same variance, hence the same limit.

**Corollary A.3.** Let $N_{\mathbb{RP}^m}(f_n)$ be the number of components of $Z(f_n)/\pm$ in $\mathbb{RP}^m$. If $m=2$, then
$n^{-1}\operatorname{Var}N_{\mathbb{RP}^2}(f_n)\to2\pi\sigma^2_{BF}(2)=\operatorname{vol}(\mathbb{RP}^2)\sigma^2_{BF}(2)$. For every $m\ge2$, along odd $n$,
$n^{-m/2}\operatorname{Var}N_{\mathbb{RP}^m}(f_n)\to\frac{|\mathbb S^m|}2\sigma^2_{BF}(m)=\operatorname{vol}(\mathbb{RP}^m)\sigma^2_{BF}(m)$.
*Proof.* By Prop C(b) $N_{self}$ is deterministic in these cases, so $\operatorname{Var}N(f_n)=4\operatorname{Var}N_{\mathbb{RP}^m}(f_n)$ by Prop C(a). $\square$

**Proposition C (antipodal bookkeeping).** Let $n\ge1$ and let $f$ be a real homogeneous polynomial of degree $n$ with $0$ a regular value of $f|_{\mathbb S^m}$.
Let $N_{self}$ be the number of components $C$ of $Z:=Z(f)\cap\mathbb S^m$ with $C=-C$. Then:
- (a) $N(\mathbb S^m)=2N(\mathbb{RP}^m)-N_{self}$.
- (b) If $n$ is odd, $N_{self}=1$. If $m=2$ and $n$ is even, $N_{self}=0$. So for $m=2$, $N_{self}=n\bmod2$.
- (c) For every $m\ge3$ and every even $n\ge4$, $\mathbb P(N_{self}(f_n)\ge2)>0$. So the planner's claim $N_{self}\in\{0,1\}$ fails.

**Theorem B (target; NOT proved).** $\big(N(f_n)-\mathbb EN(f_n)\big)/n^{m/4}\Rightarrow N\big(0,2|\mathbb S^m|\sigma^2_{BF}(m)\big)$. See §11.

---

## 2. Inputs, stated with their hypotheses

### 2.1 From `targets/kostlan-variance/constructor_A.md` (cited as [KV]; hostile audit and blind reconstruction recorded in `targets/kostlan-variance/AUDIT.md`)
Notation [KV §2]:
- $\mathbf M=\mathbb S^m(\sqrt n)\subset\mathbb R^{m+1}$; $K(x,y)=(x\cdot y/n)^n=\cos^n(d(x,y)/\sqrt n)$; $Y=(Y_\alpha)$ with $\sum_\alpha Y_\alpha(x)Y_\alpha(y)=K(x,y)$.
- $f_\xi=\langle\xi,Y\rangle$, $\xi\in\mathbb R^D$; $X\sim N(0,I_D)$, so $N(f_n)=N(X)$.
- $U_\xi(p)=(f_\xi(p),\nabla f_\xi(p))=M(p)\xi$; $C_0(\xi)=\{U_\xi=0\}$; $L_p=\ker M(p)$; $H_\xi(p)$ the Riemannian Hessian.
- $\Delta$ and $\Delta_{reg}=\{\xi\in\Delta: C_0(\xi)=\{\pm p\},\ H_\xi(p)\text{ non-degenerate}\}$.
- $X^t=tX+\bar t\tilde X$ with $\bar t=\sqrt{1-t^2}$; $\gamma_t$ the density of $(X,X^t)$; $\Phi(t)=\mathbb E[N(X)N(X^t)]$.
- $B(p,q)=\operatorname{Cov}(U_X(p),U_X(q))$, $S=I-B^TB$, $\Sigma_t=\begin{pmatrix}I&tB\\tB^T&I\end{pmatrix}$.
- $Z_n\subset(0,\pi\sqrt n)$ is the zero set of $s_n=\det S$, which is countable and closed in $(0,\pi\sqrt n)$ [KV, Lemma 6.4].
- In fact $Z_n=\emptyset$ for $n\ge3$ (K-F2 of `targets/kostlan-variance/AUDIT.md`). Let $q\ne\pm p$. Any two distinct points of $\mathbb{RP}^m$ lie in one affine chart, and there polynomials of degree $\le3$ take arbitrary values and gradients at two distinct points: with the points at $0$ and $e_1$, use $a+\alpha\cdot x+x_1^2(c_1+c_2x_1)+x_1\,\delta\cdot(x_2,\dots,x_m)$. Homogenising with the chart coordinate, the 1-jets at $p$ and $q$ of forms of degree $n\ge3$ are jointly onto. So $(U_X(p),U_X(q))$ is non-degenerate, i.e. $S(p,q)=I-B^TB$ is invertible. We keep the sets $Z_n$ below; this is harmless (R3).

Facts used:
- **F1** $\operatorname{Cov}U_X(p)=I_{m+1}$, $|Y(p)|=1$.
- **F3** $f_\xi(-x)=(-1)^nf_\xi(x)$, $Y(-x)=(-1)^nY(x)$, $U_\xi(-p)=(-1)^nU_\xi(p)$, $H_\xi(-p)=(-1)^nH_\xi(p)$ in transported frames.
- **F5** For $R\in O(m+1)$ there is an orthogonal $\varrho(R)$ with $f_\xi\circ R^{-1}=f_{\varrho(R)\xi}$, $N\circ\varrho(R)=N$, and $X$ is $\varrho$-invariant.
- **Lemma 3.1(b)** For $\xi_0\in\Delta_{reg}$ with $C_0(\xi_0)=\{\pm p_0\}$, $\Delta_{reg}$ is near $\xi_0$ a smooth hypersurface $\{c=0\}$. Here $c(\xi):=f_\xi(p(\xi))$, with $p(\xi)$ the non-degenerate critical point near $p_0$, and $\nabla c(\xi)=Y(p(\xi))$, a unit vector. Consequently $c(\xi_0+\kappa Y(p_0))=\kappa+o(\kappa)$; this is a consequence of the lemma, not part of its statement (R5).
- **(★)** [KV, Lemma 3.2] For Borel $g\ge0$: $\int\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\int_{\mathbf M}\int_{L_p}g(p,\xi)|\det H_\xi(p)|\,dH^{D-m-1}(\xi)\,dV(p)$.
- **Lemma 3.4′** $H^{D-1}(\Delta_{sing})=0$ for $n\ge3$.
- **Lemma 3.5′** $N$ is locally constant off $\Delta$. At $\xi_0\in\Delta_{reg}$, $N\equiv N_\pm$ on the two sides, with $J(\xi_0)=N_+-N_-$ and $|J|\le2$, where $+$ is the side into which $Y(p(\xi_0))$ points.
- **Lemma 3.5′.E** (Ehresmann with boundary): a proper $\pi:\mathcal Z\to I$ with $\pi,\pi|_{\partial\mathcal Z}$ submersions has a flow moving fibres to fibres and preserving $\partial\mathcal Z$. The proof given there works verbatim in class $C^3$: the constructed vector field is then $C^2$, so its flow is unique.
- **Lemma 3.5′.G** (gluing).
- **Theorem B of [KV]** (we call it **KV-B**): for $n\ge3$ and $0<t<1$,
$\Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)K(p(\xi),p(\eta))\gamma_t\,dH^{D-1}dH^{D-1}$ and $\operatorname{Var}N=\int_0^1\Phi'$.
- **Lemma 5.1** (Gaussian disintegration on $\ker T$).
- **Prop. 5.2** ($\frac14$ two-point formula with $p_t$).
- **Lemma 5.3′** The conditional Hessian factor in $p_t$ is $\le c^H_m$, and every conditional Hessian entry has variance $\le3$.
- **Lemma 5.4′** $\int_0^1(\det\Sigma_t)^{-1/2}dt\le C^{(1)}_m\sigma_2^{-(m-1)/2}$. Its proof gives the pointwise bounds $(\det\Sigma_t)^{-1/2}\le(4/3)^{(m+1)/2}$ for $t\le\frac12$ and $(\det\Sigma_t)^{-1/2}\le(1-t^2)^{-1/2}(\sigma_2/4)^{-m/2}$ for $t\ge\frac12$.
- **Lemmas 6.2–6.3** For $n\ge3$ and $0<\rho\le\pi\sqrt n/2$: $\sigma_2(S)\ge\min(\rho^2/6,c_*)$.
- **Lemma 6.4** $\sigma_2(S(\rho))>0$ on $(0,\pi\sqrt n)$, so $\operatorname{rank}S\ge m$, with equality exactly on $Z_n$.
- **§7** $\iint|K|\int_0^1 p_t\,dt\,dV\,dV\le C_mn^{m/2}$; pointwise, $\int_0^1|K(p,q)|p_t(p,q)dt\le C_m'|K(p,q)|(1+\rho'^{1-m})$ with $\rho'=\min(\rho,\pi\sqrt n-\rho)$.

### 2.2 McAuley [McA26] (arXiv:2601.04002; numbering of v2, 25 Feb 2026; in v1 the variance/CLT theorem is Thm 2.5 and stabilisation is Lemma 3.11)
- **Assumption Basic.** $d\ge2$; $f$ stationary Gaussian on $\mathbb R^d$, $\mathbb Ef=0$, $\operatorname{Var}f(0)=1$; $f\in C^4$ a.s.; $\sup_{|\alpha|\le2}|\partial^\alpha K(x)|\to0$; the support of the spectral measure contains an open set.
- **Assumption CovDecay-Int.** $\tilde K(x)=\sup_{|y-x|\le1}|K(y)|$ is integrable. BF satisfies both.
- **Notation.** $f^t=tf+\sqrt{1-t^2}\tilde f$; $A^t_{x,y}=\{f(x)=f^t(y)=0,\nabla f(x)=0,\nabla f^t(y)=0\}$ (interior strata, level $0$); $\phi^t_{x,y}$ is the density of $(f(x),f^t(y),\nabla f(x),\nabla f^t(y))$ at $0$.
- **Pivotal measure.** $\mu^t_{x,y}(H)=\mathbb E\big[|\det\nabla^2f(x)||\det\nabla^2f^t(y)|H(f,f^t)\,\big|\,A^t_{x,y}\big]\phi^t_{x,y}$, with conditioning by Gaussian regression [McA26, (3.3)].
- **Morse functions.** $\mathrm{Morse}_x(D,\mathcal F,0)$: $C^2$ stratified Morse functions on $D$ whose unique stratified critical point at level $0$ is $x$.
- **Topological derivative.** $d_x\Phi(D,g)=\lim_{\epsilon\downarrow0}\lim_{\delta\downarrow0}\big(\Phi(D,g+\rho_{\delta,\epsilon,x})-\Phi(D,g-\rho_{\delta,\epsilon,x})\big)$, where $\rho_{\delta,\epsilon,x}=\delta\rho(\epsilon^{-1}(\cdot-x))$ and $\rho\ge0$ is smooth, compactly supported, with $\rho(0)>0$.
- **Lemma 3.1.** Under Basic, for distinct $x,y$ and $t\in[0,1)$, conditionally on $A^t_{x,y}$: a.s. $f\in\mathrm{Morse}_x(D_1)$ and $f^t\in\mathrm{Morse}_y(D_2)$, for any regular affine stratified $D_1,D_2$ (e.g. cubes). The proof uses the non-degeneracy of values, gradients and Hessians of $(f,\tilde f)$ at distinct points [BMM25, Lemma 13].
- **Lemma 3.9.** For a bounded excursion/level-set functional, $|d_x\Phi|\le3\sup|\varphi|$; for the component count $\varphi\equiv1$, so $|d_x\Phi|\le3$.
- **Lemma 4.4 (stabilisation).** Let $g\in C^2(\mathbb R^d)$ have a non-degenerate critical point $x$ at level $\ell$ and no other critical point at level $\ell$, and let $\Phi$ be an excursion/level-set functional. Then there are $R_0$ and $d_x\Phi_\infty(g)$ with $d_x\Phi(\Lambda_R,g)=d_x\Phi_\infty(g)$ for all $R\ge R_0$ such that $g\in\mathrm{Morse}_x(\Lambda_R)$.
- **Theorem 2.3(1)** (arXiv v2 numbering). Under Basic and CovDecay-Int, $\operatorname{Var}[\Phi(\Lambda_R,f)]/R^d\to\sigma^2:=\int K(x)\int_0^1\mu^t_{x,0}(d_x\Phi_\infty d_0^t\Phi_\infty)\,dt\,dx$, where $\Lambda_R=[-R/2,R/2]^d$.

### 2.3 Beliaev–McAuley–Muirhead [BMM24] (Ann. Probab. 52 (2024), no. 3, 882–922; arXiv:2205.09085, v2 Oct 2025 has the same numbering)
- **Assumption 1.1.** $f=q*W$ with: $q\ne0$ Hermitian; $\partial^\alpha q\in L^1\cap C$ for $|\alpha|\le4$ and $K=q*q\in C^{10}$; $\max_{|\alpha|\le2}|\partial^\alpha q(x)|\le c|x|^{-\beta}$ for $|x|\ge1$ with $\beta>9d$.
- **Thm 1.2.** Under Assumption 1.1, with $N_{LS}(R,\ell)$ the number of components of $\{f=\ell\}$ contained in $\Lambda_R=[-R,R]^d$: $\operatorname{Var}N_{LS}/\operatorname{Vol}(\Lambda_R)\to\sigma^2$, and the CLT holds.
- **Thm 1.3.** If moreover $\int q>0$, then $\sigma>0$.
- BF: $q(x)=(2/\pi)^{m/4}e^{-|x|^2}$, since $q*q=e^{-|x|^2/2}$; $\int q>0$.

### 2.4 Severo [Sev23] (Int. Math. Res. Not. IMRN 2024, no. 11, 9002–9009; arXiv:2208.04340)
- **Assumptions.** I: $\kappa\in C^8$. II: $(f(0),\nabla f(0))$ is non-degenerate. III: $\hat\kappa$ has uniformly positive density near $0$. BF satisfies I–III [Sev23, Remark 1.3].
- **Cor. 1.2.** Under I–III, for every $\ell$, a.s. $\{f=\ell\}$ has at most one unbounded component.
- **Lemma 2.4 (Cameron–Martin).** For $h$ in the Cameron–Martin space $H$ of $f$ and $E\subset\mathbb R^{\mathbb R^d}$ measurable for the product $\sigma$-algebra: $\mathbb P[f\in E]>0\iff\mathbb P[f+h\in E]>0$. Every $\kappa(\cdot-x)$ lies in $H$, by the definition of $H$ in [Sev23, §2]. (In the arXiv source, Remark 2.3 shares the theorem counter, so the Cameron–Martin lemma is Lemma 2.4.)

### 2.5 Standard tools
- **Bulinskaya** [AT07, Lemma 11.2.10], as used in [McA26]: let $T$ be a compact subset of a $C^1$ manifold of dimension $d'$, and $\varphi:T\to\mathbb R^{d'+1}$ a.s. $C^1$ with the densities of $\varphi(x)$ bounded uniformly in $x\in T$. Then a.s. $\varphi$ has no zero on $T$.
- **Skorokhod representation; Borell–TIS; Arzelà–Ascoli; Sobolev embedding $W^{j,2}(B_{A+1})\hookrightarrow C^{3,\gamma}(\bar B_A)$ for $j>3+\gamma+m/2$.**
- **Gaussian regression.** For a Gaussian vector $(Y,V)$ with $\operatorname{Cov}V>0$, $Y-\operatorname{Cov}(Y,V)\operatorname{Cov}(V)^{-1}V$ is independent of $V$. This regression version is the conditional law given $V=0$ used in [KV, Lemma 5.1] and [McA26, (3.3)].
- **"$\bar t$-trick".** Let $W$ be independent of $(Y_1,Y_2)$, of the same dimension as $Y_2$, with $\operatorname{Cov}W>0$, and let $\bar t>0$. Then $\operatorname{rank}\operatorname{Cov}(Y_1,tY_2+\bar tW)=\operatorname{rank}\operatorname{Cov}(Y_1)+\dim W$, because the conditional covariance of $tY_2+\bar tW$ given $Y_1$ is $\ge\bar t^2\operatorname{Cov}W>0$. In particular $(Y_1,tY_2+\bar tW)$ is non-degenerate iff $Y_1$ is.

---

## 3. Signed two-point formula and reduction

**Definition 3.0.** For $p\in\mathbf M$ and $\xi\in L_p$ put
$$j_p(\xi):=\mathbf 1_{\Delta_{reg}}(\xi)\lim_{\kappa\downarrow0}\big[N(\xi+\kappa Y(p))-N(\xi-\kappa Y(p))\big].$$
For $\xi\in\Delta_{reg}$ the limit exists and is attained for all small $\kappa>0$ [KV, Lemmas 3.1(b), 3.5′(b)]. Moreover $j_{p(\xi)}(\xi)=J(\xi)$, and $j_{-p}=(-1)^nj_p$ since $Y(-p)=(-1)^nY(p)$. In particular $|j_p|\le2$. The map $(p,\xi)\mapsto j_p(\xi)$ is Borel: it is a pointwise limit of Borel functions times an indicator of a Borel set ($N$ is Borel, being locally constant off the closed null set $\Delta$).

**Proposition 3.1 (signed two-point formula).** For $n\ge3$ and $0<t<1$,
$$\Phi'(t)=\frac14\iint_{\mathbf M^2}K(p,q)\,\varpi_t(p,q)\,dV(p)\,dV(q),$$
$$\varpi_t(p,q):=(2\pi)^{-(m+1)}(\det\Sigma_t(p,q))^{-1/2}\,\mathbb E\Big[j_p(X)\,j_q(X^t)\,|\det H_X(p)|\,|\det H_{X^t}(q)|\ \Big|\ U_X(p)=0,\ U_{X^t}(q)=0\Big],$$
and $|\varpi_t|\le4p_t$ with $p_t$ as in [KV, Prop. 5.2].

*Proof.* Let $\xi,\eta\in\Delta_{reg}$ with $C_0(\xi)=\{\pm p\}$ and $C_0(\eta)=\{\pm q\}$. By F3, $K(-p,q)=(-1)^nK(p,q)$, and $j_{-p}=(-1)^nj_p$. So $j_{p'}(\xi)j_{q'}(\eta)K(p',q')$ takes the same value $J(\xi)J(\eta)K(p(\xi),p(\eta))$ for all four $(p',q')\in C_0(\xi)\times C_0(\eta)$. Hence
$$J(\xi)J(\eta)K(p(\xi),p(\eta))=\frac14\sum_{p'\in C_0(\xi)}\sum_{q'\in C_0(\eta)}j_{p'}(\xi)j_{q'}(\eta)K(p',q').$$
Put $\mathcal G(p,\xi,q,\eta):=j_p(\xi)j_q(\eta)K(p,q)\gamma_t(\xi,\eta)$ and split $\mathcal G=\mathcal G^+-\mathcal G^-$. Insert the identity above into KV-B ($\Delta_{sing}$ is $H^{D-1}$-null by Lemma 3.4′, and $j=0$ off $\Delta_{reg}$). Apply (★) in $\xi$, then in $\eta$, to $\mathcal G^\pm$ (Tonelli). Both resulting integrals are finite, since they are dominated by the absolute integral of [KV, Prop. 5.2], so we may subtract:
$$\Phi'(t)=\frac14\iint_{\mathbf M^2}K(p,q)\int_{L_p\times L_q}j_p(\xi)j_q(\eta)|\det H_\xi(p)||\det H_\eta(q)|\gamma_t(\xi,\eta)\,dH\,dH\,dV(p)dV(q).$$
Apply [KV, Lemma 5.1] to the positive and negative parts of the inner integrand, with $W=(X,X^t)$, $T=M(p)\oplus M(q)$ (onto by F1), $TT^*=I$ and $TW=(U_X(p),U_{X^t}(q))$ of covariance $\Sigma_t$. Then subtract. $|\varpi_t|\le4p_t$ because $|j|\le2$. $\square$

**Corollary 3.2 (reduction to one point).** Fix $p_0\in\mathbf M$ and an orthonormal frame there; let $E:=\exp_{p_0}$ and, for $q=E(u)$, use at $q$ the frame parallel-transported along the geodesic. For $n\ge3$,
$$n^{-m/2}\operatorname{Var}N(f_n)=\frac{|\mathbb S^m|}2\int_{|u|<\pi\sqrt n/2}\Psi_n(u)\,J_n(u)\,du,\qquad \Psi_n(u):=\int_0^1K(p_0,E(u))\,\varpi_t(p_0,E(u))\,dt,$$
with $J_n(u)=\big(\sqrt n\sin(|u|/\sqrt n)/|u|\big)^{m-1}\in(0,1]$. Moreover $|\Psi_n(u)J_n(u)|\le C_m e^{-|u|^2/2}(1+|u|^{1-m})$ for all $n\ge3$ and $|u|<\pi\sqrt n/2$.

*Proof.*
- *Rotation invariance.* For $R\in SO(m+1)$: $Y(Rp)=\varrho(R)Y(p)$, because $\varrho(R)^TY(x)=Y(R^{-1}x)$ by F5. Hence $j_{Rp}(\varrho(R)\xi)=j_p(\xi)$, as $N\circ\varrho(R)=N$. Also $U_{\varrho(R)\xi}(Rp)=U_\xi(p)$ and $|\det H|$ are preserved in transported frames, and $(X,X^t)$ is $\varrho\otimes\varrho$-invariant. So $\varpi_t(Rp,Rq)=\varpi_t(p,q)$, and $\iint_{\mathbf M^2}K\varpi_t=\operatorname{Vol}(\mathbf M)\int_{\mathbf M}K(p_0,q)\varpi_t(p_0,q)dV(q)$.
- *Fubini in $(t,q)$.* Justified by $\int_0^1\int|K|4p_t<\infty$ ([KV] §7). With $\operatorname{Vol}(\mathbf M)=|\mathbb S^m|n^{m/2}$ this gives $n^{-m/2}\operatorname{Var}N=\frac{|\mathbb S^m|}4\int_{\mathbf M}\Psi_n\,dV$, where $\Psi_n$ is regarded as a function of $q$.
- *Antipodal symmetry.* $K(p_0,-q)=(-1)^nK(p_0,q)$ and $j_{-q}=(-1)^nj_q$. Moreover $\{U_{X^t}(-q)=0\}=\{U_{X^t}(q)=0\}$, $|\det H_{X^t}(-q)|=|\det H_{X^t}(q)|$, and $\det\Sigma_t(p_0,-q)=\det\Sigma_t(p_0,q)$ (F3). So $q\mapsto K\varpi_t(p_0,q)$ is invariant under $q\mapsto-q$. The equator is null, so $\int_{\mathbf M}=2\int_{\{d(p_0,q)<\pi\sqrt n/2\}}$.
- *Polar coordinates.* $dV(E(u))=J_n(u)\,du$.
- *Domination.* By [KV] §7, $\int_0^1|K|4p_t\,dt\le C|K|(1+\rho'^{1-m})$. Here $|K(p_0,E(u))|=\cos^n(|u|/\sqrt n)\le e^{-|u|^2/2}$ on $|u|\le\pi\sqrt n/2$, and $\rho'=|u|$ there.

$\square$

---

## 4. Local graphs

Fix once and for all $r_1\in[\frac12,1]\setminus\mathcal Z$ and radii $R_k\in[k,k+1]\setminus\mathcal Z$ ($k\ge2$), where $\mathcal Z:=\bigcup_{n\ge3}Z_n$ is countable. In fact $\mathcal Z=\emptyset$ (§2.1, R3), so the avoidance is vacuous; it is kept so that nothing below depends on that remark. $B_r$ is the open Euclidean ball in $\mathbb R^m$, $A_R:=\bar B_R\setminus B_{r_1}$. All functions below are $C^3$ (our fields are $C^\infty$; $C^3$ is the topology).

**Definition 4.1.** $h\in C^3(\bar B_R)$ is *$R$-admissible* if $(h,\nabla h)\ne0$ on $\bar B_R$, and $0$ is a regular value of $h|_{\partial B_{r_1}}$ and of $h|_{\partial B_R}$. Its *local graph* $\Gamma(h;R)$ has:
- *inner vertices* $\pi_0(Z(h)\cap\bar B_{r_1})$;
- *outer vertices* $\pi_0(Z(h)\cap A_R)$;
- one *edge* per component of $Z(h)\cap\partial B_{r_1}$, joining the inner and outer vertex that contain it;
- a *mark* on every outer vertex meeting $\partial B_R$.

$a(h;R)$ is the number of components of $\Gamma$ without a marked vertex; $c(h;R)$ is the number of components containing both an inner and a marked vertex.

**Lemma 4.0 (gluing, general form).** Let $Z=W_1\cup\dots\cup W_k$ be compact, each $W_i$ closed with finitely many components, and each $W_i\cap W_j$ ($i\ne j$) with finitely many components. Let $\mathcal G$ be the multigraph with vertices $\bigsqcup_i\pi_0(W_i)$ and one edge per component of each $W_i\cap W_j$, joining the pieces containing it. Then the components of $Z$ are exactly the unions of the pieces of the components of $\mathcal G$; in particular $b_0(Z)=b_0(\mathcal G)$.
*Proof.* Verbatim the proof of [KV, Lemma 3.5′.G]. It uses only that distinct components of one $W_i$ are disjoint, and that a point in pieces $P\subset W_i$, $P'\subset W_j$ lies in a component $\sigma$ of $W_i\cap W_j$ with $\sigma\subset P\cap P'$ (as $\sigma$ is connected). $\square$

So components of $Z(h)\cap\bar B_R$ correspond to components of $\Gamma(h;R)$. Such a component meets $\partial B_R$ iff it contains a mark, and meets $\bar B_{r_1}$ iff it contains an inner vertex.

**Lemma 4.2 (stability along admissible paths).** Let $(x,s)\mapsto h_s(x)$ be $C^3$ near $\bar B_R\times[0,1]$, with every $h_s$ $R$-admissible. Then $\Gamma(h_0;R)\cong\Gamma(h_1;R)$ by an isomorphism preserving vertex types and marks. Admissibility is open in $C^1(\bar B_R)$. Hence $\Gamma(h';R)\cong\Gamma(h;R)$ for $h'$ $C^1$-close to an admissible $h$ (linear path).

*Proof.* By openness and compactness the family stays admissible for $s\in J:=(-\epsilon,1+\epsilon)$. Since $\nabla_xh_s\ne0$ on zeros, and the tangential gradients are $\ne0$ on zeros on the spheres,
$$\mathcal Z_I:=\{(x,s)\in\bar B_{r_1}\times J:h_s(x)=0\},\qquad \mathcal Z_A:=\{(x,s)\in A_R\times J:h_s(x)=0\}$$
are $C^3$ manifolds with boundaries $\mathcal Z_\Sigma:=\mathcal Z\cap(\partial B_{r_1}\times J)$ and $\mathcal Z_\Sigma\sqcup\mathcal Z_\partial$, where $\mathcal Z_\partial:=\mathcal Z\cap(\partial B_R\times J)$. The projection to $J$ is proper, and it and its restriction to the boundary are submersions.

Lemma 3.5′.E gives flows $\Theta^I,\Theta^A$ carrying the $s=0$ fibres onto the $s=1$ fibres and preserving boundaries. A trajectory is connected, so $\Theta^A$ maps $\mathcal Z_\Sigma$-points into $\mathcal Z_\Sigma$ and $\mathcal Z_\partial$-points into $\mathcal Z_\partial$; thus marks are preserved. $\mathcal Z_\Sigma\to J$ is a proper submersion of a closed manifold, hence a trivial fibration. Each component $\sigma$ of $Z(h_0)\cap\partial B_{r_1}$ therefore lies in a unique component $\Gamma_\sigma\cong\sigma\times J$ of $\mathcal Z_\Sigma$, whose $s=1$ slice $\sigma(1)$ is connected. Both flows map $\sigma$ into $\Gamma_\sigma\cap\{s=1\}=\sigma(1)$. So the bijections of inner vertices, outer vertices and edges $\sigma\mapsto\sigma(1)$ respect incidences. $\square$

**Definition 4.3 ($R$-regular; small positive perturbations).** Let $R\ge2$. $g\in C^3(\bar B_{R+1})$ is *$R$-regular* if:
- (i) $g(0)=0$, $\nabla g(0)=0$, and $D^2g(0)$ is invertible;
- (ii) $(g,\nabla g)\ne0$ on $\bar B_{R+1}\setminus\{0\}$;
- (iii) $0$ is a regular value of $g|_{\partial B_{r_1}}$ and $g|_{\partial B_R}$.

For such $g$ let $\lambda_0$ be the smallest singular value of $D^2g(0)$. A *parameter triple* $(\delta,M_2,\mu)$ consists of:
- $\delta\in(0,\frac18]$ with $\|D^2g(x)-D^2g(0)\|\le\lambda_0/8$ on $\bar B_\delta$;
- $M_2\ge\|D^2g\|_{L^\infty(B_\delta)}+\lambda_0/4$;
- $0<\mu\le\min\{|g|+|\nabla g|\text{ on }\delta\le|x|\le R+1\}\wedge\min\{|g|+|\nabla_{tan}g|\text{ on }\partial B_{r_1}\cup\partial B_R\}$.

Put
$$\mathcal P_R(g;\delta,M_2,\mu):=\Big\{p\in C^3(\bar B_{R+1}):\ \|D^2p\|_{L^\infty(B_\delta)}\le\tfrac{\lambda_0}8,\ \ p(0)>\tfrac{2M_2}{\lambda_0^2}|\nabla p(0)|^2,\ \ \|p\|_{C^1(\bar B_{R+1})}<\tfrac\mu2\Big\},$$
with $\|p\|_{C^1}:=\sup|p|+\sup|\nabla p|$. This set is convex (the middle condition is the strict epigraph of a convex function). It contains $\kappa\hat\rho$ for every small $\kappa>0$, whenever $\hat\rho\in C^3$ with $\hat\rho(0)>0$ and $\nabla\hat\rho(0)=0$.

**Lemma 4.4 (resolved local graphs).** Let $g$ be $R$-regular and $p\in\mathcal P_R(g;\cdot)$. Then $g\pm p$ is $R$-admissible and has no level-$0$ critical point in $\bar B_{R+1}$. Moreover $\Gamma(g+p;R)$, and likewise $\Gamma(g-p;R)$, does not depend (up to isomorphism) on $p$, or on the parameter triple.

*Proof.* On $\bar B_\delta$, $\|D^2(g\pm p)(x)-D^2g(0)\|\le\lambda_0/4$, so $|\nabla(g\pm p)(x)-\nabla(g\pm p)(y)|\ge\frac{\lambda_0}2|x-y|$. Thus $g\pm p$ has at most one critical point $x_*$ in $\bar B_\delta$. It satisfies $|x_*|\le2|\nabla p(0)|/\lambda_0$, because $|\nabla(g\pm p)(x_*)-\nabla(g\pm p)(0)|=|\nabla p(0)|$. Taylor's formula at $x_*$ gives
$$\pm(g\pm p)(x_*)\ \ge\ p(0)-\tfrac12M_2|x_*|^2\ \ge\ p(0)-\tfrac{2M_2}{\lambda_0^2}|\nabla p(0)|^2\ >\ 0.$$
On $\delta\le|x|\le R+1$ and on the two spheres, the relevant quantities are $\ge\mu-\|p\|_{C^1}>\mu/2$. So $g\pm p$ is admissible and has no level-$0$ critical point. Two perturbations in one convex set are joined by a segment of admissible functions, so Lemma 4.2 applies. Two parameter triples are compared through a common small $\kappa\hat\rho$ lying in both sets. $\square$

**Definition 4.5.** For $R$-regular $g$ put:
- $\Gamma^\pm(g;R):=\Gamma(g\pm p;R)$ for any $p\in\mathcal P_R(g;\cdot)$;
- $a^\pm:=a(\Gamma^\pm)$, $c^\pm:=c(\Gamma^\pm)$;
- $\mathsf j_R(g):=a^+-a^-$ and $\mathsf{Good}_R(g):=\{c^+\le1\text{ and }c^-\le1\}$.

For $g$ not $R$-regular set $\mathsf j_R(g):=0$ and $\mathsf{Good}_R(g):=$ false.

**Lemma 4.6 (stability under $C^2$ convergence; measurability).** Let $g$ be $R$-regular, and let $g_k\to g$ in $C^2(\bar B_{R+1})$ with $g_k\in C^3$, $g_k(0)=0$, $\nabla g_k(0)=0$. Then for large $k$, $g_k$ is $R$-regular and $\Gamma^\pm(g_k;R)\cong\Gamma^\pm(g;R)$; in particular $\mathsf j_R(g_k)=\mathsf j_R(g)$ and $\mathsf{Good}_R(g_k)=\mathsf{Good}_R(g)$. The set $\mathcal G_R$ of $R$-regular functions is Borel in $C^3(\bar B_{R+1})$, and $\mathsf j_R$, $\mathbf 1_{\mathsf{Good}_R}$ are Borel.

*Proof.* Choose for $g$ a triple with the stronger condition $\|D^2g(x)-D^2g(0)\|\le\lambda_0/16$ on $\bar B_\delta$.
- For large $k$: $D^2g_k(0)$ is invertible with $\lambda_0(g_k)\to\lambda_0$, and $\|D^2g_k(x)-D^2g_k(0)\|\le\lambda_0/16+2\|D^2(g_k-g)\|_\infty\le\lambda_0(g_k)/8$ on $\bar B_\delta$.
- Hence $\nabla g_k$ is injective on $\bar B_\delta$, with its zero at $0$.
- On $\delta\le|x|\le R+1$ and on the spheres, $|g_k|+|\nabla g_k|\ge\mu-\|g_k-g\|_{C^1}>\mu/2$.

So $g_k$ is $R$-regular with triple $(\delta,M_2+1,\mu/2)$. Fix a radial $\hat\rho\in C^\infty_c(B_{1/2})$ with $\hat\rho(0)=1$, and $\kappa>0$ so small that $p:=\kappa\hat\rho$ lies in $\mathcal P_R(g;\delta,M_2,\mu)$ and in $\mathcal P_R(g_k;\delta,M_2+1,\mu/2)$ for all large $k$; the margins above allow this. Then $\Gamma^\pm(g_k)=\Gamma(g_k\pm p)$ and $\Gamma^\pm(g)=\Gamma(g\pm p)$. Moreover $g_k\pm p\to g\pm p$ in $C^1$ with $g\pm p$ admissible, so Lemma 4.2 applies.

Borel: $\mathcal G_R=\{g(0)=0,\nabla g(0)=0\}\cap\{\det D^2g(0)\ne0\}\cap\bigcap_{i\in\mathbb N}\{(g,\nabla g)\ne0\text{ on }i^{-1}\le|x|\le R+1\}\cap\{\text{(iii)}\}$, a countable intersection of open and closed sets. On $\mathcal G_R$, $\mathsf j_R$ and $\mathbf 1_{\mathsf{Good}_R}$ are locally constant by the first part. $\square$

---

## 5. Localisation

**Lemma 5.2 (sphere).** Let $n\ge3$, $\xi\in\Delta_{reg}$, $p\in C_0(\xi)$, and $R\in\{R_k\}$ with $R+1<\pi\sqrt n/2$. Let $g:=f_\xi\circ\exp_p$ on $\bar B_{R+1}$, in an orthonormal frame at $p$. If $0$ is a regular value of $g|_{\partial B_{r_1}}$ and $g|_{\partial B_R}$, then $g$ is $R$-regular, and
$$\mathsf{Good}_R(g)\ \Longrightarrow\ j_p(\xi)=2\,\mathsf j_R(g).$$

*Proof.*
- *$R$-regularity.* $g(0)=0$ and $\nabla g(0)=0$. $D^2g(0)=H_\xi(p)$ is invertible: these are normal coordinates. $\exp_p$ maps $\bar B_{R+1}$ diffeomorphically onto a cap not containing $-p$, and $C_0(\xi)=\{\pm p\}$.
- *Set-up.* Put $k:=K(p,\cdot)$ and $b:=k\circ\exp_p$, so $b(v)=\cos^n(|v|/\sqrt n)$, $b(0)=1$, $\nabla b(0)=0$. Let $f_s:=f_\xi+sk=f_{\xi+sY(p)}$; then $j_p(\xi)=N(f_\kappa)-N(f_{-\kappa})$ for all small $\kappa>0$.
- *Regions.* $E_\pm:=\exp_{\pm p}(\bar B_R)$ (with $\exp_{-p}(v)=-\exp_p(v)$), $I_\pm:=\exp_{\pm p}(\bar B_{r_1})$, $A_\pm:=E_\pm\setminus\operatorname{int}I_\pm$, $O:=\mathbf M\setminus\operatorname{int}(E_+\cup E_-)$. These are disjoint up to boundaries, as $R<\pi\sqrt n/2$.

*Step 1 (outside the inner balls).* At $s=0$:
- $f_0=f_\xi$ has no level-$0$ critical point on $A_\pm\cup O$, as $C_0=\{\pm p\}\subset\operatorname{int}I_\pm$;
- $Z(f_0)$ is transverse to $\partial I_+$ and $\partial E_+$ by hypothesis, and to $\partial I_-$, $\partial E_-$ by F3.

These conditions are open, so they hold for $|s|\le\kappa_1$. Ehresmann (Lemma 3.5′.E), applied separately on $A_+$, $A_-$, $O$, together with the trivial fibrations of the zero sets on the four spheres (as in Lemma 4.2), gives canonical bijections, compatible with all incidences, between the corresponding sets for $s=\kappa$ and $s=-\kappa$:
- $\pi_0(Z(f_s)\cap A_\pm)$;
- $\pi_0(Z(f_s)\cap O)$;
- the components of $Z(f_s)$ on $\partial I_\pm$ and $\partial E_\pm$.

*Step 2 (inner balls).* Shrink $\kappa_1$ so that $\kappa b\in\mathcal P_R(g;\cdot)$ for $0<\kappa\le\kappa_1$. Then $Z(f_{\pm\kappa})\cap I_+$ is $\exp_p(Z(g\pm\kappa b)\cap\bar B_{r_1})$. The local graph at $p$ of $f_{\pm\kappa}$, built from $I_+,A_+,\partial I_+$ with marks "meets $\partial E_+$", is $\Gamma(g\pm\kappa b;R)=\Gamma^\pm(g;R)$. The antipodal map preserves $Z(f_{\pm\kappa})$ ($f_{\pm\kappa}$ has parity $(-1)^n$) and maps $E_+,I_+,A_+$ to $E_-,I_-,A_-$. So the local graph at $-p$ is isomorphic to that at $p$, and $\mathsf{Good}_R$ holds at $-p$ iff at $p$.

*Step 3 (global graph and contraction).* By Lemma 4.0 with the pieces $Z\cap I_\pm$, $Z\cap A_\pm$, $Z\cap O$, $N(f_{\pm\kappa})=b_0(\mathcal G^\pm)$. Here $\mathcal G^\pm$ is formed by the two local graphs, the $O$-vertices, and the $\partial E_\pm$-edges, each joining an $A_\pm$-vertex (marked) to an $O$-vertex.
- A component of a local graph without marks has no edge leaving the local graph, so it is a whole component of $\mathcal G^\pm$. There are $a^\pm$ of them at $p$ and $a^\pm$ at $-p$.
- Delete these, and contract every remaining (marked) local component to one vertex. Call the result $\mathcal Q^\pm$. Then $b_0(\mathcal G^\pm)=2a^\pm+b_0(\mathcal Q^\pm)$.

*Step 4 ($\mathcal Q^+\cong\mathcal Q^-$ on $\mathsf{Good}_R$).* Work at $p$; $-p$ is symmetric.
- By Step 1, the outer vertices, the $\partial I_+$-edges with their outer ends, the marks and the $\partial E_+$-edges are identified between the two signs. Only the inner vertices, and the inner ends of $\partial I_+$-edges, may differ.
- Let $T$ be the set of marked outer vertices carrying at least one $\partial I_+$-edge; $T$ is sign-independent. Any $v\in T$ lies in a marked local component containing an inner vertex.
- On $\mathsf{Good}_R$ there is at most one such component for each sign. So for each sign it is the component containing all of $T$, and it exists iff $T\ne\emptyset$.
- Marked outer vertices without $\partial I_+$-edges are isolated in the local graph; these singletons are sign-independent.

Hence $\mathcal Q^\pm$ is the following sign-independent graph, so $\mathcal Q^+\cong\mathcal Q^-$:
- vertices: the $O$-vertices, the marked edge-free outer vertices, and (if $T\ne\emptyset$) one vertex $v_*$;
- edges: the $\partial E_\pm$-edges, each attached at its $O$-end, and at its outer end to the singleton or to $v_*$.

Therefore $j_p(\xi)=N(f_\kappa)-N(f_{-\kappa})=2(a^+-a^-)=2\mathsf j_R(g)$. $\square$

**Lemma 5.3 (BF; McAuley's derivative).** Let $g\in C^3(\mathbb R^m)$ have a non-degenerate critical point at $x$ at level $0$ and no other level-$0$ critical point. Assume $g\in\mathrm{Morse}_x(\Lambda_L,\mathcal F_L,0)$ for all integers $L\ge L_0$, and that $\tilde g:=g(x+\cdot)|_{\bar B_{R+1}}$ is $R$-regular. Then $\mathsf{Good}_R(\tilde g)\Rightarrow d_x\Phi_\infty(g)=\mathsf j_R(\tilde g)$, where $\Phi$ is the nodal component count. Moreover $|d_x\Phi_\infty(g)|\le3$.

*Proof.* We write the proof for $x=0$. For general $x$, the same proof applies verbatim around $x$, with $L$ chosen so that $\Lambda_L\supset x+\bar B_{R+1}$ (R2); only $x\in\{0,u\}$ is used (§9.1). By [McA26, Lemma 4.4] choose an integer $L\ge\max(R_0,L_0)$ with $\Lambda_L\supset\bar B_{R+1}$; then $d_0\Phi(\Lambda_L,g)=d_0\Phi_\infty(g)$.
- For $\epsilon$ small, $\operatorname{supp}\rho_{\delta,\epsilon,0}\subset B_{1/4}$. For $\delta$ then small, $\rho_{\delta,\epsilon,0}\in\mathcal P_R(\tilde g;\cdot)$, because:
  - $\|D^2\rho_{\delta,\epsilon}\|=\delta\epsilon^{-2}\|D^2\rho\|$;
  - $\|\rho_{\delta,\epsilon}\|_{C^1}\le\delta(\|\rho\|_\infty+\epsilon^{-1}\|\nabla\rho\|_\infty)$;
  - $\delta\rho(0)>2M_2\lambda_0^{-2}\delta^2\epsilon^{-2}|\nabla\rho(0)|^2$ for small $\delta$.
- $Z(g\pm\rho_{\delta,\epsilon})=Z(g)$ outside $B_{1/4}$, and the functions are stratified-regular on $\Lambda_L$.
- Apply Lemma 4.0 to the pieces $Z\cap\bar B_{r_1}$, $Z\cap A_R$, $Z\cap(\Lambda_L\setminus B_R)$. Each piece and each pairwise intersection is a compact manifold with corners and has finitely many components.
- $\Phi(\Lambda_L,g\pm\rho)$ counts the components of the global graph containing no $O$-vertex that meets $\partial\Lambda_L$.
- The $O$-part and the $A$-part are now literally equal for both signs, so Steps 3–4 of Lemma 5.2 apply with $O:=\Lambda_L\setminus B_R$ and the extra $\partial\Lambda_L$-marks on $O$-vertices, which are sign-independent. Unmarked local components lie in $B_R$ and are counted.

On $\mathsf{Good}_R$ this gives $\Phi(\Lambda_L,g+\rho)-\Phi(\Lambda_L,g-\rho)=a^+-a^-$ for all small $\epsilon,\delta$. The bound is [McA26, Lemma 3.9]. $\square$

---

## 6. Palm regularity

**Sphere Palm vectors.** Fix $n\ge3$, $t\in[0,1)$, $p_0$, and $q\notin\{\pm p_0\}$. $(X^c,X^{t,c})$ is the regression version of $(X,X^t)$ given $(U_X(p_0),U_{X^t}(q))=0$. The conditioning vector is non-degenerate: its covariance is $\Sigma_t\ge(1-t)I$, since $\|B\|\le1$ by Cauchy–Schwarz and F1.

**Lemma 6.1.**
- (i) Almost surely, $X^c\in\Delta_{reg}$ with $C_0(X^c)=\{\pm p_0\}$;
- (ii) almost surely, $X^{t,c}\in\Delta_{reg}$ with $C_0(X^{t,c})=\{\pm q\}$;
- (iii) for each fixed $r\in(0,\pi\sqrt n/2)$, almost surely $Z(f_{X^c})\pitchfork\partial B(p_0,r)$ and $Z(f_{X^{t,c}})\pitchfork\partial B(q,r)$; in particular, almost surely this holds simultaneously for all $r\in\{r_1\}\cup\{R_k\}$ that lie in $(0,\pi\sqrt n/2)$.

*Remark (F1).* Version 1 stated (iii) almost surely for all $r$ at once. That uniform version is false with positive probability, for every $m\ge2$ and $n\ge4$ (audit §3.4). The law of $X^c$ is a non-degenerate Gaussian on $\{\xi:U_\xi(p_0)=0\}$. This space contains $f=|x'|^2(|x'|^2-ax_0^2)x_0^{n-4}$ (with $p_0=\sqrt n\,e_0$, $x=(x_0,x')$, $a>0$ small), whose zero set contains a regular oval at constant distance from $p_0$. For every $\xi$ near $f$ in that space, $Z(f_\xi)$ has a component $C$ near the oval, inside $B(p_0,\pi\sqrt n/2)\setminus\{p_0\}$. At a maximum point of $d(p_0,\cdot)|_C$, $C$ is tangent to a sphere $\partial B(p_0,r)$. Only the fixed radii $r_1,R_k$ are used (§9.1, through Lemma 5.2).

*Proof.* (i) Since $U_{X^c}(p_0)=0$, we need: (a) $H_{X^c}(p_0)$ is non-degenerate; (b) $f_{X^c}$ has no level-$0$ critical point $q'\ne\pm p_0$.

(a) The vector $(H_X(p_0),U_X(p_0))$ is non-degenerate for $n\ge2$: the 2-jets at a point of degree-$n$ polynomials are onto. Together with $U_{X^t}(q)=tU_X(q)+\bar tU_{\tilde X}(q)$ and the $\bar t$-trick, the conditional Hessian is a non-degenerate Gaussian matrix, so it is a.s. invertible.

(b) Let $q'$ satisfy $\rho':=d(p_0,q')\in(0,\pi\sqrt n)$, i.e. $q'\ne\pm p_0$. The conditional covariance of $U_X(q')$ given $(U_X(p_0),U_{X^t}(q))$ has rank $\operatorname{rank}(U_X(q'),U_X(p_0))-(m+1)=\operatorname{rank}S(p_0,q')$, by the $\bar t$-trick. This rank is $m+1$ off $Z_n$ and $m$ on $Z_n$ [KV, Lemma 6.4].
- Cover $\mathbf M\setminus(\{\pm p_0\}\cup\bigcup_{\rho\in Z_n}\Sigma_\rho)$, where $\Sigma_\rho:=\{d(p_0,\cdot)=\rho\}$, by countably many compacts. On each, the $(m+1)$-dimensional conditional density of $U_{X^c}$ is bounded, and Bulinskaya applies (dimension $m<m+1$).
- On each $\Sigma_\rho$, $\rho\in Z_n$ (countably many): $U_{X^c}(q')$ lies a.s., simultaneously for all $q'$ by continuity, in the $m$-dimensional range $V(q')$ of the conditional covariance. $V(q')$ has constant rank and is smooth on $\Sigma_\rho$. In local smooth orthonormal frames of $V$, Bulinskaya applies to an $\mathbb R^m$-valued field on the $(m-1)$-manifold $\Sigma_\rho$. This step is vacuous, since $Z_n=\emptyset$ (§2.1, R3).

These cover $\mathbf M\setminus\{\pm p_0\}$, so no separate argument near $\pm p_0$ is needed (R4).

(ii) is symmetric. Exchange the roles of $X$ and $X^t$, using $(X,X^t)\overset d=(X^t,X)$.

(iii) Fix $r$. Since $r\notin Z_n=\emptyset$, on the $(m-1)$-sphere $\partial B(p_0,r)$ the $\mathbb R^m$-valued field $(f,\nabla_{tan}f)$ of $X^c$ is a compression of a non-degenerate $(m+1)$-dimensional Gaussian vector; apply Bulinskaya. The sphere around $q$ is symmetric. The last assertion follows because the set of radii is countable. (Without §2.1's remark the argument applies to every $r\notin Z_n$, which covers $r_1$ and the $R_k$.) $\square$

**BF Palm pair.** Let $t\in[0,1)$ and $u\in\mathbb R^m\setminus\{0\}$. Let $F,\tilde F$ be independent BF fields, $F^t=tF+\bar t\tilde F$, and $V:=(F(0),\nabla F(0),F^t(u),\nabla F^t(u))$. Its covariance is $\Sigma^{BF}_t(u)=\begin{pmatrix}I&tB\\tB^T&I\end{pmatrix}\ge(1-t)I$. Put
$$(G,G^t):=(F,F^t)-\operatorname{Cov}((F,F^t)(\cdot),V)\,\Sigma^{BF}_t(u)^{-1}V,\qquad h:=G^t(u+\cdot),\qquad W:=|\det D^2G(0)|\,|\det D^2G^t(u)|.$$
$(G,G^t)$ is independent of $V$ and is the conditioned pair entering $\mu^t_{0,u}$.

**Lemma 6.2.** Almost surely:
- $G,G^t$ are $C^\infty$; $G(0)=0$, $\nabla G(0)=0$, $D^2G(0)$ is invertible;
- $G$ has no level-$0$ critical point in $\mathbb R^m\setminus\{0\}$;
- $Z(G)\pitchfork\partial B_r$ for each fixed $r>0$ (hence for all $r\in\{r_1,R_k\}$);
- $G\in\mathrm{Morse}_0(\Lambda_L)$ for all integers $L$.

The same holds for $G^t$ at $u$. Hence $G|_{\bar B_{R_k+1}}$ and $h|_{\bar B_{R_k+1}}$ are $R_k$-regular for all $k$, a.s.

*Proof.* For $x\ne0$, $(G(x),\nabla G(x))$ is non-degenerate. Indeed, by the $\bar t$-trick it suffices that $((F,\nabla F)(x),(F,\nabla F)(0))$ is non-degenerate, which holds by [BMM25, Lemma 13]; this also covers $x=u$. $(D^2G(0))$ is non-degenerate likewise. Then apply Bulinskaya on compacts of $\mathbb R^m\setminus\{0\}$ and on spheres. The last item is [McA26, Lemma 3.1] for each $L$. $\square$

---

## 7. At most one unbounded component for the Palm BF fields

$N_\infty(\psi)$ is the number of unbounded components of $Z(\psi)$.

*Measurability.* $C^3(\mathbb R^m)$ carries the topology of uniform convergence on compacts of derivatives of order $\le3$; it is a Polish space. Let $\mathcal O\subset C^3(\mathbb R^m)$ be the set of $\psi$ such that $0$ is a regular value of $\psi$ and of $\psi|_{\partial B_s}$ for every $s\in\mathbb N$ (F2(a): balls replace the cubes of version 1). $\mathcal O$ is a $G_\delta$ set. The fields to which $N_\infty$ is applied below lie in it a.s.: $F+\kappa b$; $G+\kappa b$, and $G+\kappa b+c\cdot v$ for a.e. $v$ ($\kappa\ne0$); $G\pm\kappa\rho$; and their analogues at $u$. This follows from Bulinskaya on compacts and on the spheres $\partial B_s$, as in Lemma 6.2, and from Lemma 7.3(i) for $G\pm\kappa\rho$. For integers $1\le s<r<r'$ let $K_{s,r,r'}(\psi)$ be the number of classes of components of $Z(\psi)\cap\bar B_r$ meeting $\bar B_s$ and $\partial B_r$, two components being equivalent when they are joined in $Z(\psi)\cap\bar B_{r'}$.
- On $\mathcal O$, $K_{s,r,r'}$ is locally constant. Let $\psi\in\mathcal O$, and let $\psi'\in C^3$ be $C^1$-close to $\psi$ on $\bar B_{r'}$. Along the linear path from $\psi$ to $\psi'$, a $C^3$ family, $0$ stays a regular value on $\bar B_{r'}$ and on $\partial B_s,\partial B_r,\partial B_{r'}$, since these conditions are open in $C^1$. Apply [KV, Lemma 3.5′.E] on the three pieces $\bar B_s$, $\bar B_r\setminus B_s$ and $\bar B_{r'}\setminus B_r$, together with the trivial fibrations of the zero sets on the three spheres. This gives bijections between the components of the zero sets on the pieces and on the spheres, compatible with incidences. By Lemma 4.0 these determine the components of $Z\cap\bar B_r$ and of $Z\cap\bar B_{r'}$, the inclusions between them, and which of them meet $\bar B_s$ and $\partial B_r$. This is exactly Lemma 4.2's argument. So $K_{s,r,r'}(\psi')=K_{s,r,r'}(\psi)$, and $K_{s,r,r'}$ is Borel on $\mathcal O$.
- As $r'\to\infty$, $K_{s,r,r'}$ decreases to the number of components of $Z(\psi)$ containing a crossing from $\bar B_s$ to $\partial B_r$, since a path is compact.
- As $r\to\infty$ this number is eventually equal to the number of unbounded components meeting $\bar B_s$. Only finitely many components meet $\bar B_s$; the bounded ones stop reaching $\partial B_r$, and each unbounded one contains such a crossing.
- Letting $s\to\infty$ gives $N_\infty$.

So $N_\infty$ is Borel on $\mathcal O$. The event used below is $E:=\{\psi\in\mathcal O:N_\infty(\psi)\ge2\}$. Let $b:=e^{-|\cdot|^2/2}$, $b_u:=b(\cdot-u)$, $A_r:=\{r\le|x|\le r+1\}$ and $\eta_r:=e^{-r^2/16}$.

**Lemma 7.1 (small values).** Let $\psi$ be a random $C^2$ field on a closed unit cube $Q\subset\mathbb R^m$ such that:
- (a) $(\psi(x),\nabla\psi(x))$ has a density bounded by $C_1$ for each $x\in Q$;
- (b) $\mathbb P(\|\psi\|_{C^2(Q)}>M)\le C_2e^{-M^2/C_2}$ for $M>0$.

Then $\mathbb P(\exists x\in Q:|\psi(x)|\le\eta,|\nabla\psi(x)|\le\eta)\le C_3\eta^{1/2}$ for $0<\eta\le1$, with $C_3=C_3(m,C_1,C_2)$.

*Proof.* Let $M\ge1$ and $\varepsilon:=\eta/(\sqrt mM)$. On $\{\|\psi\|_{C^2}\le M\}$, a bad $x$ has a grid point $y\in\varepsilon\mathbb Z^m\cap Q$ with $|x-y|\le\sqrt m\varepsilon$, and there $|\nabla\psi(y)|\le2\eta$ and $|\psi(y)|\le3\eta$. There are at most $(2\sqrt mM/\eta)^m$ grid points, each bad with probability $\le C(m)C_1\eta^{m+1}$. So the probability is $\le C(m)C_1M^m\eta+C_2e^{-M^2/C_2}$. Take $M=\eta^{-1/(2m)}$. $\square$

**Lemma 7.2 (transfer of uniqueness).** For every $\kappa\ne0$, a.s. $N_\infty(G+\kappa b)\le1$ and $N_\infty(G^t+\kappa b_u)\le1$.

*Proof.* Write $F=G+c\cdot V$ with $c(x):=\operatorname{Cov}(F(x),V)\Sigma^{-1}$. Each entry of $c$ and $\nabla c$ is bounded by $C(1+|x|)^3e^{-\min(|x|,|x-u|)^2/2}$.

*Measurability (F3).* $E\subset\mathcal O$ is Borel in $C^3(\mathbb R^m)$. The inclusion $C^3(\mathbb R^m)\hookrightarrow C(\mathbb R^m)$ is continuous and injective, so by Lusin–Souslin $E$ is Borel in $C(\mathbb R^m)$. The Borel $\sigma$-algebra of $C(\mathbb R^m)$ is the trace of the product $\sigma$-algebra of $\mathbb R^{\mathbb R^m}$, so $E=\mathbf E\cap C(\mathbb R^m)$ with $\mathbf E$ product-measurable. Since $F$ and $F+\kappa b$ have continuous paths, $\mathbb P(F\in E)=\mathbb P(F\in\mathbf E)$ and $\mathbb P(F+\kappa b\in E)=\mathbb P(F+\kappa b\in\mathbf E)$, and [Sev23, Lemma 2.4] applies to $\mathbf E$. The map $(g,v)\mapsto g+\kappa b+c\cdot v$ is continuous from $C^3(\mathbb R^m)\times\mathbb R^{2m+2}$ to $C^3(\mathbb R^m)$. Hence $\{(\omega,v):G(\omega)+\kappa b+c\cdot v\in E\}$, and likewise the set with $\mathcal O\setminus E$ in place of $E$, is jointly measurable, which justifies the Fubini steps 2 and 4.

*Step 1.* $\mathbb P(F\in E)=0$ by [Sev23, Cor. 1.2]. Since $\kappa b=\kappa K(\cdot-0)\in H$, [Sev23, Lemma 2.4] gives $\mathbb P(F+\kappa b\in E)=0$. As $F+\kappa b\in\mathcal O$ a.s. (Bulinskaya on compacts and on the spheres $\partial B_s$), $N_\infty(F+\kappa b)\le1$ a.s.

*Step 2.* $V$ is independent of $G$, with law equivalent to Lebesgue measure. So Fubini gives $\mathbb P(G+\kappa b+c\cdot v\in E)=0$ for Lebesgue-a.e. $v$. For a.e. $v$, also $G+\kappa b+c\cdot v\in\mathcal O$ a.s.: its value at $0$ is $\kappa+v_1$ ($v_1$ the $F(0)$-coordinate), and Bulinskaya applies on compacts of $\mathbb R^m\setminus\{0\}$ and on the spheres $\partial B_s$, as in Lemma 6.2. Hence for a.e. $v$, a.s. $N_\infty(G+\kappa b+c\cdot v)\le1$.

*Step 3 (stability in $v$).* Almost surely:
- (α) $G+\kappa b$ has no level-$0$ critical point. Off $0$ this is Lemma 6.2's argument, as the mean is irrelevant for Bulinskaya; at $0$ the value is $\kappa\ne0$.
- (β) There is $r_3$ such that for all integers $r\ge r_3$ no $x\in A_r$ has $|G(x)|\le\eta_r$ and $|\nabla G(x)|\le\eta_r$.

For (β): Lemma 7.1 applies to unit cubes in $\{|x|\ge r_0\}$. There $\operatorname{Cov}(G,\nabla G)(x)\ge\frac12I$, since the regression correction decays. Also $\|G\|_{C^2(Q)}\le\|F\|_{C^2(Q)}+|V|\|c\|_{C^2}$ has uniform Gaussian tails by Borell–TIS and stationarity. $A_r$ meets $\le C_mr^{m-1}$ cubes, and $\sum_rr^{m-1}\eta_r^{1/2}<\infty$; Borel–Cantelli.

Choose $r_2=r_2(\kappa,u)$ with $|\kappa'b|+|\kappa'\nabla b|+|c\cdot v|+|\nabla(c\cdot v)|\le\eta_r/4$ on $A_r$ for all $r\ge r_2$, $|v|\le1$ and $|\kappa'|\le|\kappa|$ (the range of $\kappa'$ is used in Lemma 7.3). Put $r_4:=\max(r_2,r_3)$ and $H_s:=G+\kappa b+s\,c\cdot v$, $s\in[0,1]$.
- At a zero of $H_s$ in $A_r$, $r\ge r_4$: $|G|<\eta_r$, so $|\nabla G|>\eta_r$ and $|\nabla H_s|\ge\eta_r/2$. Hence $|\partial_sH_s|/|\nabla H_s|\le\frac12$.
- On $\bar B_{r_4}$, $|G+\kappa b|+|\nabla(G+\kappa b)|\ge\mu'>0$ by (α). So for $|v|<v_0(\omega)$, $|\nabla H_s|\ge\mu'/2$ at zeros, with speed $\le1$.

The $C^1$ vector field $(-\partial_sH_s\nabla H_s/|\nabla H_s|^2,\,1)$ on the manifold $\{H_s(x)=0\}$ is bounded. Its flow gives a homeomorphism $Z(H_0)\to Z(H_1)$ moving points by $\le1$, so $N_\infty(G+\kappa b+c\cdot v)=N_\infty(G+\kappa b)$ for $|v|<v_0$.

*Step 4.* By Fubini on $\Omega\times B_1$, applied to the jointly measurable set of the measurability paragraph, a.s. some $v$ with $|v|<v_0(\omega)$ lies in the full-measure set of Step 2. So $N_\infty(G+\kappa b)\le1$. The case $G^t$ is identical, with $F^t$ and $b_u$. $\square$

**Lemma 7.3 (compactly supported resolutions).** Fix a radial $\rho\in C^\infty_c(B_{1/4})$ with $0\le\rho\le1$ and $\rho(0)=1$, and put $\kappa_j:=2^{-j}$. Almost surely there is $\kappa_2(\omega)>0$ such that for $0<\kappa<\kappa_2$:
- (i) $G\pm\kappa\rho$ has no level-$0$ critical point in $\mathbb R^m$;
- (ii) $\Gamma(G\pm\kappa\rho;R)\cong\Gamma^\pm(G;R)$ for every $R\ge2$ with $G|_{\bar B_{R+1}}$ $R$-regular;
- (iii) $N_\infty(G\pm\kappa\rho)=N_\infty(G\pm\kappa b)$.

Consequently, a.s. $N_\infty(G\pm\kappa_j\rho)\le1$ for every $j$ with $\kappa_j<\kappa_2$. The same holds for $h$ (equivalently for $G^t$ at $u$).

*Proof.* Let $(\delta,M_2)$ be as in Definition 4.3 for $G$ at $0$, and $\mu_c:=\min_{\delta\le|x|\le1/4}(|G|+|\nabla G|)>0$. Put $r_4:=\max(r_2(1,u),r_3)$, with $r_2,r_3$ from Lemma 7.2. Since $r_2(1,u)$ serves every $|\kappa'|\le1$, $r_4$ does not depend on $\kappa$. It is fixed first, and $\kappa_2$ is then chosen with $\kappa_2\le1$ (R1).

(i) For $\kappa<\min(\lambda_0/(8\|D^2\rho\|_\infty),\mu_c/(2\|\rho\|_{C^1}))$, the near-$0$ argument of Lemma 4.4 applies, since $\nabla\rho(0)=0$. This handles $\bar B_{1/4}$; outside it, $G\pm\kappa\rho=G$.

(ii) Join $\kappa$ to some $\kappa'<\kappa$ with $\kappa'\rho\in\mathcal P_R(G;\cdot)$. Along the segment every $G\pm\kappa_s\rho$ is $R$-admissible, by (i) and because the spheres lie outside $B_{1/4}$. Apply Lemma 4.2.

(iii) Use the path $H_s:=G\pm\kappa[(1-s)b+s\rho]$.
- On $B_\delta$: $\nabla b(0)=\nabla\rho(0)=0$ gives $|\nabla H_s(x)|\ge\frac{\lambda_0}2|x|$ for small $\kappa$. Also $H_s(0)=\pm\kappa$, and $|\rho-b|(x)\le C|x|^2$, so the speed is $\le C\kappa\delta/\lambda_0$.
- On $\delta\le|x|\le r_4$: compactness, as in Lemma 7.2. Here $|G|+|\nabla G|$ has a positive minimum, which fixes how small $\kappa_2$ must be.
- On $|x|\ge r_4$ (where $\rho=0$): Lemma 7.2(β), with $|\kappa(1-s)|\le1$.

The flow argument of Lemma 7.2 applies, and the "Consequently" follows from Lemma 7.2 for the countably many $\kappa_j$. $\square$

**Proposition 7.4.** Almost surely $\mathsf{Good}_{R_k}(G)$ and $\mathsf{Good}_{R_k}(h)$ hold for all large $k$.

*Proof.* Fix $j$ with $\kappa_j<\kappa_2(\omega)$, and put $H^\pm:=G\pm\kappa_j\rho$. By Lemma 7.3(ii), $c^\pm(G;R_k)=c(H^\pm;R_k)$. $H^\pm$ is regular, so its zero set is a closed hypersurface whose components are open in it.
- Finitely many components $C_1,\dots,C_a$ meet $\bar B_{r_1}$, and at most one of them, say $C_1$, is unbounded (Lemma 7.3). The bounded ones lie in some $B_{R'}$.
- $C_1$ is a connected manifold, hence path-connected and locally path-connected. Covering the compact set $C_1\cap\bar B_{r_1}$ by finitely many small connected charts of $C_1$, and joining them to a base point by paths, shows that for $R\ge R''$ all of $C_1\cap\bar B_{r_1}$ lies in one component of $C_1\cap\bar B_R$.
- For $R\ge\max(R',R'')$, a component of $Z(H^\pm)\cap\bar B_R$ meeting $\bar B_{r_1}$ and $\partial B_R$ lies in an unbounded $C_i$, so in $C_1$. It is therefore that one component.

So $c(H^\pm;R)\le1$. The same holds for $h$. $\square$

*Remarks.*
- (1) **Gaussian tails.** Nothing here uses finite range. Gaussian tails enter only through Cameron–Martin (Step 1) and the decay of $b$ and of the regression coefficients (Step 3).
- (2) **The case $m=2$.** For $m=2$ one could instead use that all nodal components of planar BF are bounded a.s. ([Ale96], [BG17], as recalled in [Sev23, §1]); the transfer is unchanged. The proof above does not distinguish $m=2$ from $m\ge3$.

---

## 8. Local convergence

**Lemma 8.1.** Fix $u\in\mathbb R^m$, $A>0$, $k\in\mathbb N$, and put $q=\exp_{p_0}(u)$, with the frame at $q$ parallel-transported along the geodesic. Then, in $C^k(\bar B_A\times\bar B_A)$,
$$K(\exp_{p_0}v,\exp_{p_0}v')\to e^{-|v-v'|^2/2}\quad\text{and}\quad K(\exp_{p_0}v,\exp_qw)\to e^{-|v-u-w|^2/2}.$$

*Proof.* On $\mathbf M$, $x\cdot y/n=1-|x-y|^2/(2n)$, so $K=\varphi_n(|x-y|^2)$ with $\varphi_n(z)=(1-z/2n)^n\to e^{-z/2}$ in $C^k$ on compacts.

Write $p_0=\sqrt ne_0$. Then $\exp_{p_0}v=\sqrt ne_0+\hat E_n(v)$ with
$$\hat E_n(v)=\big(-|v|^2n^{-1/2}c(|v|^2/n),\ v\,s(|v|^2/n)\big),\qquad c(z)=\frac{1-\cos\sqrt z}{z},\quad s(z)=\frac{\sin\sqrt z}{\sqrt z},$$
where $c,s$ are entire. So $\hat E_n(v)\to(0,v)$ in $C^k$.

Let $R_u$ be the rotation by the angle $|u|/\sqrt n$ in $\operatorname{span}(e_0,\hat u)$. It maps $p_0$ to $q$ and the frame at $p_0$ to the transported frame at $q$, so $\exp_qw=R_u\exp_{p_0}w$. Hence $\exp_qw-\sqrt ne_0=\hat E_n(u)+R_u\hat E_n(w)\to(0,u+w)$, since $R_u\to I$. Compose. $\square$

**Lemma 8.2.** Fix $t\in[0,1)$, $u\ne0$, $A>0$, and put $q=\exp_{p_0}(u)$ (frames as above). Let $g_n:=f_{X^c}\circ\exp_{p_0}$ and $h_n:=f_{X^{t,c}}\circ\exp_q$ on $\bar B_A$. As $n\to\infty$:
- $(g_n,h_n)\to(G,h)$ in law in $C^3(\bar B_A)^2$;
- $\Sigma^{(n)}_t(p_0,q)\to\Sigma^{BF}_t(u)$;
- $W_n:=|\det D^2g_n(0)||\det D^2h_n(0)|$ satisfies $\sup_n\mathbb EW_n^2<\infty$.

*Proof.* The unconditioned pair $(f_X\circ\exp_{p_0},f_{X^t}\circ\exp_q)$ has covariance kernels $k^{00}_n(v,v')$, $k^{00}_n(w,w')$ (rotation invariance) and $t\,k^u_n(v,w)$. By Lemma 8.1 these converge in every $C^k$ to those of $(F,F^t(u+\cdot))$. Coordinate gradients and Hessians at $0$ are Riemannian ones, by normal coordinates. Hence:
- $\Sigma^{(n)}_t\to\Sigma^{BF}_t(u)$, which is invertible;
- the regression formulas converge, and the covariance kernels of $(g_n,h_n)$ converge in $C^{2j}$ to those of $(G,h)$, for $j=4+\lceil m/2\rceil$.

Tightness: $\mathbb E\|g_n\|^2_{W^{j,2}(B_{A+1})}=\sum_{|\alpha|\le j}\int\partial^\alpha_v\partial^\alpha_{v'}C_n|_{v=v'}$ is bounded. Bounded sets of $W^{j,2}(B_{A+1})$ are relatively compact in $C^3(\bar B_A)$ (Sobolev, then Arzelà–Ascoli), and similarly for $h_n$. Finite-dimensional distributions converge, since these are Gaussian vectors with converging covariances. Finally, the Hessian entries have conditional variance $\le3$ [KV, Lemma 5.3′], so $\mathbb EW_n^2\le C_m$. $\square$

---

## 9. Proof of Theorem A

**9.1 Pointwise limit of $\varpi_t$.** Fix $u\ne0$, $t\in(0,1)$, and $q=\exp_{p_0}(u)$. Let
$$\mathcal E_n:=\mathbb E\big[j_{p_0}(X^c)\,j_q(X^{t,c})\,W_n\big],\qquad \mathcal E_\infty:=\mathbb E\big[d_0\Phi_\infty(G)\,d_u\Phi_\infty(G^t)\,W\big],$$
so that $\varpi_t(p_0,q)=(2\pi)^{-(m+1)}(\det\Sigma^{(n)}_t)^{-1/2}\mathcal E_n$ and $\mu^t_{0,u}(d_0\Phi_\infty d^t_u\Phi_\infty)=(2\pi)^{-(m+1)}(\det\Sigma^{BF}_t)^{-1/2}\mathcal E_\infty$. Here $\mathcal E_\infty$ is well defined by Lemma 6.2 and [McA26, Lemma 4.4], and $|d\Phi_\infty|\le3$.

Fix $R=R_k$, and let $n$ be large with $R+1<\pi\sqrt n/2$. Put $\mathsf{Good}_n:=\mathsf{Good}_R(g_n)\cap\mathsf{Good}_R(h_n)$ and $\mathsf{Good}:=\mathsf{Good}_R(G)\cap\mathsf{Good}_R(h)$.
- By Lemmas 6.1 and 5.2 (applied at $p_0$ and at $q$), a.s. on $\mathsf{Good}_n$: $j_{p_0}(X^c)j_q(X^{t,c})=4\,\mathsf j_R(g_n)\mathsf j_R(h_n)$, and there $|\mathsf j_R|\le1$ since $|j|\le2$. As $|j|\le2$ everywhere,
$$\big|\mathcal E_n-4\,\mathbb E[\mathsf j_R(g_n)\mathsf j_R(h_n)W_n\mathbf 1_{\mathsf{Good}_n}]\big|\le4\,\mathbb E[W_n\mathbf 1_{\mathsf{Good}_n^c}].$$
- By Lemmas 6.2 and 5.3, a.s. on $\mathsf{Good}$: $d_0\Phi_\infty(G)d_u\Phi_\infty(G^t)=\mathsf j_R(G)\mathsf j_R(h)$. So
$$|\mathcal E_\infty-\mathbb E[\mathsf j_R(G)\mathsf j_R(h)W\mathbf 1_{\mathsf{Good}}]|\le9\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c}].$$
- All expectations in these two displays are expectations of Borel functionals of $(g_n,h_n)$, resp. $(G,h)$, on $C^3(\bar B_{R+1})^2$ (Lemma 4.6), since $W_n$, $W$ are functions of the $2$-jets at $0$.
- By Lemma 8.2 and Skorokhod, realise the pairs so that $(g_n,h_n)\to(G,h)$ a.s. in $C^3$. The properties $g_n(0)=0$, $\nabla g_n(0)=0$ and Lemma 6.2 hold a.s., being properties of the laws. By Lemma 4.6, a.s. for large $n$: $\mathsf j_R(g_n)=\mathsf j_R(G)$, $\mathsf j_R(h_n)=\mathsf j_R(h)$, and $\mathbf 1_{\mathsf{Good}_n}=\mathbf 1_{\mathsf{Good}}$. Also $W_n\to W$ a.s.
- Uniform integrability ($\sup\mathbb EW_n^2<\infty$) gives $\mathbb E[\mathsf j_R\mathsf j_RW_n\mathbf 1_{\mathsf{Good}_n}]\to\mathbb E[\mathsf j_R\mathsf j_RW\mathbf 1_{\mathsf{Good}}]$ and $\mathbb E[W_n\mathbf 1_{\mathsf{Good}_n^c}]\to\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$.

Hence $\limsup_n|\mathcal E_n-4\mathcal E_\infty|\le40\,\mathbb E[W\mathbf 1_{\mathsf{Good}_{R_k}^c}]$ for every $k$. By Prop. 7.4 and dominated convergence ($W\in L^1$), the right side tends to $0$ as $k\to\infty$. So $\mathcal E_n\to4\mathcal E_\infty$. With $\Sigma^{(n)}_t\to\Sigma^{BF}_t$ and $K(p_0,q)\to e^{-|u|^2/2}$,
$$K(p_0,q)\varpi_t(p_0,q)\ \longrightarrow\ 4\,e^{-|u|^2/2}\mu^t_{0,u}\big(d_0\Phi_\infty d^t_u\Phi_\infty\big).$$

**9.2 Domination in $t$, then in $u$.**
- *In $t$.* For $|u|<\pi\sqrt n/2$, $|K\varpi_t|\le4(2\pi)^{-(m+1)}c^H_m(\det\Sigma^{(n)}_t)^{-1/2}\le C\,D_u(t)$, where
$$D_u(t):=(4/3)^{(m+1)/2}\mathbf 1_{t<1/2}+(1-t^2)^{-1/2}\big(\min(|u|^2/6,c_*)/4\big)^{-m/2}\mathbf 1_{t\ge1/2},$$
by the proof of [KV, Lemma 5.4′] and [KV, Lemmas 6.2–6.3]. $D_u$ is integrable on $[0,1)$ and independent of $n$. So $\Psi_n(u)\to\Psi_\infty(u):=4e^{-|u|^2/2}\int_0^1\mu^t_{0,u}(d_0\Phi_\infty d^t_u\Phi_\infty)dt$.
- *In $u$.* $J_n\to1$, $\mathbf 1_{|u|<\pi\sqrt n/2}\to1$, and Corollary 3.2 supplies the integrable majorant $C_me^{-|u|^2/2}(1+|u|^{1-m})$. Hence
$$\lim_nn^{-m/2}\operatorname{Var}N(f_n)=\frac{|\mathbb S^m|}2\int_{\mathbb R^m}\Psi_\infty=2|\mathbb S^m|\int_{\mathbb R^m}e^{-|u|^2/2}\int_0^1\mu^t_{0,u}\big(d_0\Phi_\infty d_u^t\Phi_\infty\big)dt\,du.$$

**9.3 Identification.** Since $(F,F^t)\overset d=(F^t,F)$, exchanging the two fields maps $A^t_{0,u}$ to $A^t_{u,0}$ and swaps the determinants. So
$$\mu^t_{0,u}(d_0\Phi_\infty(f)\,d_u\Phi_\infty(f^t))=\mu^t_{u,0}(d_u\Phi_\infty(f)\,d_0\Phi_\infty(f^t)).$$
The last integral is therefore $\int e^{-|x|^2/2}\int_0^1\mu^t_{x,0}(d_x\Phi_\infty d^t_0\Phi_\infty)\,dt\,dx=\sigma^2$ of [McA26, Theorem 2.3(1)] (arXiv v2 numbering), and BF satisfies its hypotheses (§2.2). As explained in §1, $\sigma^2=\sigma^2_{BF}(m)$ of [BMM24, Thm 1.2]. Positivity is [BMM24, Thm 1.3]. This proves Theorem A and Corollaries A.1–A.3. $\blacksquare$

**9.4 Consistency with existing numerics** [numerical — evidence only]. The N094 sheet reports Monte Carlo values $\operatorname{Var}N/n\approx0.35$–$0.40$ on $\mathbb S^2$ ($16\le n\le1600$) and $\operatorname{Var}N/n^{3/2}\approx0.013$–$0.015$ on $\mathbb S^3$ ($16\le n\le400$). Through Theorem A these correspond to $\sigma^2_{BF}(2)\approx(0.35\text{–}0.40)/(8\pi)\approx0.014$–$0.016$ and $\sigma^2_{BF}(3)\approx(0.013\text{–}0.015)/(4\pi^2)\approx3.3$–$3.8\cdot10^{-4}$. These are predictions for the BF constants; no step of the proof uses them.

*Independent check for $m=2$ (R6; audit §5, scripts in `code_audit_A/`).* Version 1 ran no BF simulation; the hostile audit did.
- Planar BF, extrapolated in the box side: $\sigma^2_{BF}(2)\approx0.0149$–$0.0151$, i.e. $8\pi\sigma^2_{BF}(2)\approx0.375\pm0.006$ (statistical error), or $0.38\pm0.02$ including the grid factor.
- Kostlan on $\mathbb S^2$, $n=100$–$200$: $\operatorname{Var}N/n\approx0.385$–$0.387$ at grid step $0.1$, and $0.401$–$0.408$ at grid step $0.05$.
- The two sides agree to within 3–6%, a gap of 1.3–1.4 standard errors. A missing or extra factor $2$ (predicting about $0.19$ or $0.75$) is excluded.

This is numerical evidence only.

*Heuristic cross-check.* The formula matches the guess "$N(\mathbb S^m)\approx2N(\mathbb{RP}^m)$ with $N(\mathbb{RP}^m)$ BF-like on volume $\frac12|\mathbb S^m|n^{m/2}$". That guess gives $4\cdot\frac12|\mathbb S^m|n^{m/2}\sigma^2_{BF}$, and Cor. A.3 makes it exact for $m=2$ and odd $n$.

---

## 10. Antipodal bookkeeping (Proposition C)

*Proof of (a).* The antipodal map permutes the components of $Z$. Orbits have size $2$ (non-self-antipodal pairs) or $1$ (self-antipodal $C=-C$), and the components of $Z/\pm\subset\mathbb{RP}^m$ are in bijection with orbits. So $N(\mathbb S^m)=2(N(\mathbb{RP}^m)-N_{self})+N_{self}$. $\square$

*Proof of (b).*
- *Normals.* $(\nabla f)(-y)=(-1)^{n+1}\nabla f(y)$, while the antipodal map pushes the vector $\nabla f(y)$ at $y$ to $-\nabla f(y)$ at $-y$. So the normal field $\nabla f$ is antipodally equivariant up to the sign $(-1)^n$.
- *$n$ even.* $\nabla f$ descends, and every component $D$ of $Z/\pm$ is two-sided.
- *$n$ odd.* For a self-antipodal $C$, follow $\nabla f$ along a path in $C$ from $y$ to $-y$; it comes back reversed in $\mathbb{RP}^m$. So $D=C/\pm$ is one-sided. Conversely, a one-sided $D$ has a connected preimage. Hence for $n$ odd, $N_{self}$ equals the number of one-sided components.
- *Homology.* Let $a$ generate $H^1(\mathbb{RP}^m;\mathbb Z/2)$; then $a^2\ne0$ for $m\ge2$, and $H_{m-1}(\mathbb{RP}^m;\mathbb Z/2)=\mathbb Z/2$ is generated by the hyperplane class, which is Poincaré dual to $a$. A connected closed hypersurface $D$ is one-sided iff $[D]\ne0$:
  - if $[D]\ne0$, then $[D]\cdot[D]=a^2\ne0$, whereas a two-sided $D$ can be pushed off itself, giving $[D]\cdot[D]=0$;
  - if $[D]=0$, then $D$ separates (a loop crossing $D$ once would pair to $1$ with $[D]$), and a separating hypersurface is two-sided.

  Also $\sum_D[D]=[Z/\pm]=n\cdot[\text{hyperplane}]$, as $Z/\pm$ is the zero set of a transverse section of $\mathcal O(n)$, whose $w_1$ is $n\,a$.
- *At most one one-sided component.* Two disjoint one-sided components $D,D'$ would have $[D]\cdot[D']=a^2\ne0$, impossible for disjoint cycles. So there is at most one.
- *Conclusion for $n$ odd.* The number of one-sided components is $\equiv n\pmod 2$, so for $n$ odd it equals $1$, and $N_{self}=1$.
- *$m=2$, $n$ even.* A self-antipodal $C$ gives a circle $D$ containing a loop that is non-contractible in $\mathbb{RP}^2$, namely $D$ itself. Such a circle is one-sided, which is impossible for $n$ even. So $N_{self}=0$. $\square$

*Second proof of $N_{self}=1$ for odd $n$ (audit §3.9).* The graph whose vertices are the nodal domains and whose edges are the nodal components is a tree: it is connected, with $N+1$ vertices (Cor A.2) and $N$ edges. For odd $n$, $f(-x)=-f(x)$, so the antipodal map is an involution of this tree that fixes no vertex. Such an involution flips exactly one edge, and the flipped edges are exactly the self-antipodal components.
- *At least one.* The centre of a tree (its vertices of least eccentricity) is a single vertex or the two ends of an edge, and every automorphism preserves it. No vertex is fixed, so the centre is an edge $\{u,v\}$, and the involution swaps $u$ and $v$.
- *At most one.* Suppose two distinct edges $e=\{u,v\}$ and $e'$ are flipped, and say $e'$ lies in the component of $v$ after removing $e$. Then $d(u,e')=d(v,e')+1$ for the graph distance $d$. But the involution preserves $d$, swaps $u$ and $v$, and maps $e'$ to itself, so $d(u,e')=d(v,e')$.

*Proof of (c).* Let $m\ge3$, $x=(x_1,\dots,x_{m+1})$ and $x''=(x_3,\dots,x_{m+1})$, and put
$$Q_c(x):=x_1^2+x_2^2-c|x''|^2,\qquad f_*:=Q_1Q_4\,|x|^{n-4}\quad(n\ \text{even}\ \ge4).$$
- *The zero set.* On $\mathbb S^m$, $Z(f_*)=T_1\sqcup T_4$ with $T_c=\{x_1^2+x_2^2=c|x''|^2\}\cong S^1\times S^{m-2}$. Each $T_c$ is connected for $m\ge3$ and self-antipodal, and $T_1\cap T_4=\emptyset$.
- *Regularity.* $0$ is a regular value of $Q_c|_{\mathbb S^m}$: its critical points on the sphere have values $1$ or $-c$. And $Q_4\ne0$ on $T_1$, $Q_1\ne0$ on $T_4$. So $0$ is a regular value of $f_*|_{\mathbb S^m}$ and $N_{self}(f_*)=2$.
- *Openness.* For $\xi$ near the coefficient vector of $f_*$, the Ehresmann argument ([KV, Lemma 3.5′.E], applied to the linear path from $f_*$ to $f_\xi$, along which $0$ stays a regular value) gives a small isotopy carrying $Z(f_*)$ to $Z(f_\xi)$. The perturbed components $T_c'$ are $C^0$-close to $T_c$, and $Z(f_\xi)$ is antipodally symmetric, so $-T_c'$ is the component close to $-T_c=T_c$, i.e. $T_c'$. So $N_{self}\ge2$ on an open set.
- *Positive probability.* The coefficients of the Kostlan vector have a positive Gaussian density, so $\mathbb P(N_{self}(f_n)\ge2)>0$.

More factors $Q_{c_1}\cdots Q_{c_k}$ give $N_{self}=k$ at degree $2k$. $\square$

*Remark (R7; audit §5).* The example $Q_1Q_4$ is numerically fragile: the middle domain of $f_*$ has normalised depth $0.056$. The pair $Q_{1/2}Q_2$ (depth $0.125$) is more robust. The proof applies to it verbatim: $T_{1/2}\cap T_2=\emptyset$, $Q_2=-1$ on $T_{1/2}$ and $Q_{1/2}=\frac12$ on $T_2$. The proof of (c) is unaffected. In 5100 pure Kostlan samples on $\mathbb S^3$ ($n=4,6,8$) the audit found $N_{self}\in\{0,1\}$; this is consistent with the expectation $N_{self}=O(1)$ below, and does not bear on $\mathbb P(N_{self}\ge2)>0$.

*Consequence for Route 1.* The identity (a) holds, but $N_{self}$ is not deterministic for $m\ge3$ and even $n$. The RP$^m$ route would need $\operatorname{Var}N_{self}=o(n^{m/2})$, which we did not prove; we expect $N_{self}=O(1)$ in probability, because of the giant component in $m\ge3$ [DRRV23], [MW24], but this is not proved here. The proof of Theorem A above works on $\mathbb S^m$ directly and never uses $N_{self}$.

---

## 11. Theorem B (CLT): assessment and a first missing lemma

**Status: [failed — not proved].** We did not attempt a full proof; what follows is an assessment.

*Natural route.* McAuley's quasi-association proof of [McA26, Theorem 2.3(2)] (arXiv v2 numbering), transplanted to the sphere with blocks of rescaled size $r$, $1\ll r\ll\sqrt n$. Its steps are:
- partition $\mathbf M$ into antipodally symmetric pairs of cells (blocks), needed because $|K(p,-p)|=1$;
- approximate $N$ by the sum of block counts $N_Q$ (components contained in a block);
- control covariances between distant blocks by a pivotal (quasi-association) bound;
- run the characteristic-function argument with a third-moment bound.

What is already available: the interior part of the pivotal formula (this file and [KV]).

Expected to follow by the method of Theorem A (not written): the block-variance asymptotics. A block has fixed rescaled size $r$, so $n\to\infty$ would be handled by Lemma 8.2, stability of $N_Q$ at regular fields, and uniform moment bounds for critical points; then $r\to\infty$ by [McA26, Theorem 2.3(1)] (arXiv v2 numbering).

Plausible, not checked in detail: third moments of critical-point counts in caps, uniformly in $n$, from [AGLS25] (cumulants for critical points, Kostlan included).

Missing:
- **(B1) A first missing lemma: stratified BV structure for block counts.** For a geodesic cell $Q\subset\mathbf M$ with piecewise smooth boundary, and $N_Q(\xi):=\#\{$components of $Z(f_\xi)$ contained in $\operatorname{int}Q\}$:
  - $N_Q\in BV_{loc}(\mathbb R^D)$, with jump set the stratified discriminant $\Delta_Q=\Delta\cup\Delta_{\partial Q}$ (level-$0$ critical points of $f_\xi$ in $\operatorname{int}Q$, and of $f_\xi|_F$ on each boundary stratum $F$);
  - the singular part of $\Delta_Q$ is $H^{D-1}$-null;
  - the jumps are bounded;
  - (★) holds on each boundary stratum with Jacobian $|\det H_{\xi|F}|$.

  With (B1), the heat-flow identity of [KV, §4] gives $\operatorname{Cov}(\phi(N_{Q_1}),\psi(N_{Q_2}))$ for Lipschitz $\phi,\psi$ as a stratified two-point integral. Its absolute value is bounded by $\|\phi\|_{Lip}\|\psi\|_{Lip}\iint_{Q_1\times Q_2}|K|\,p^{strat}_t$ (quasi-association). What is proved toward (B1): the interior stratum (this file and [KV]). Missing are the boundary strata — the analogue of [KV, Lemmas 3.1–3.6] for $f_\xi|_F$ — and an $n$-uniform two-point non-degeneracy for pairs of boundary points (the analogue of [KV, §6] for $(f,\nabla_Ff)$).
- **(B2) Quasi-association bound.** Needed with $n$-uniform constants and Gaussian decay. We expect it to follow from (B1) and bounds of the type of [KV, Lemmas 6.2–6.3].
- **(B3) Additivity.** One needs $\operatorname{Var}\big(N-\sum_QN_Q\big)=o(n^{m/2})$ in the joint limit $n\to\infty$, $r\to\infty$, $r\ll\sqrt n$. The difference is the number of components of $Z$ meeting $\bigcup_Q\partial Q$; it is not a local functional. Besides (B1)–(B2), (B3) needs truncated arm-event bounds under the Palm measures, as in [McA26, §4.3]. At the nodal level, McAuley's quantitative additivity gives at best an $O(R^{-\epsilon})$ relative error in $d=2$, where the nodal level is critical. It is not known to apply for $d\ge3$: the non-critical arm decay is recorded only for levels $|\ell|>\ell_c$, and $\ell_c>0$ for BF in $d\ge3$ [DRRV23].
- **(B4) Characteristic functions.** Newman's argument for quasi-associated arrays, as in [McA26, §5.3] (arXiv v2); we expect it to be routine once (B1)–(B3) hold.

*Alternative route.* The BMM24 Penrose martingale on $\mathbb{RP}^m$. It needs:
- a white-noise representation $f_n=q_n*W$ on $\mathbb S^m$ with $q_n$ of Gaussian decay uniformly in $n$ in rescaled units;
- uniform stabilisation under resampling;
- a conditional-variance law of large numbers.

Each step parallels [BMM24, §3–4]. None is written, and the $N_{self}$ issue (Prop C(c)) adds a term for $m\ge3$.

*Evidence that the CLT is true.* The normalisation $n^{m/4}$ is now justified (Theorem A, with positive limit). [BMM24] and [McA26] prove the BF CLT. Kostlan is locally BF, with $n$-uniform Gaussian decay away from antipodes. In the constructor's opinion, the obstruction is technical (stratified discriminants, and arm-event bounds for (B3)), not conceptual. For $m=2$ nothing simplifies in (B1).

---

## 12. Literature

**Verdict for Theorem A: NEW AS FAR AS WE CAN TELL.** We found no statement of $\lim n^{-m/2}\operatorname{Var}N(f_n)$, or of any asymptotic (rather than order-of-magnitude) variance formula for the number of nodal components of Kostlan polynomials, in any dimension. Theorem B remains open as far as we can tell. The hostile audit's independent searches (audit §6) reached the same verdict.

**Credit (F5(c)).** McAuley anticipated limit theorems on manifolds: in [McA26, §2.5] (Discussion, paragraph "Further extensions") he points to the covariance formula of [BMR20] as a route to them. Theorem A carries this out for the variance of the component count of Kostlan's ensemble, by a different route: it uses the finite-dimensional identity of [KV] instead of [BMR20]. What is new is the execution:
- the localisation of the sphere jump, with its antipodal factor $2$;
- the transfer of Severo's uniqueness theorem to the Palm BF fields;
- the identification of the limit with McAuley's formula.

Closest known results:
- **[Dal15] (arXiv:1504.05355); [AADL17] (arXiv:1703.08163); [AADL18] (arXiv:1801.06331, arXiv:1808.02967); [AL19] (arXiv:1911.12182); [AGLS25] (arXiv:2501.10226).** Variance asymptotics and CLTs for the number of real roots, or the nodal volume / critical points of Kostlan(-type) fields. These are *local* functionals, handled by Kac–Rice/Hermite methods; none treats the component count.
- **[BMM24] (arXiv:2205.09085, v2 Oct 2025); [BMM25] (arXiv:2303.07823); [McA26] (arXiv:2601.04002, v2 Feb 2026).** Variance asymptotics and CLT for component counts of *stationary Euclidean* fields, including BF. McAuley anticipates limit theorems on manifolds via [BMR20] ([McA26, §2.5]; credited above). No sphere/Kostlan result.
- **[NS20] (arXiv:2006.07730).** Lower bound $\operatorname{Var}N\ge L^{\sigma}$ for regular ensembles; Kostlan is not covered as stated (see the N094 sheet).
- **[GW14], [GW16], [LL15] (arXiv:1404.5349), [NS16] (arXiv:1507.02017), [Wig21] (arXiv:1903.00538).** Expectations only.
- **[KB26] (arXiv:2604.18350).** Large components and nests of Kostlan curves; expectations only.
- **[Sev23] (arXiv:2208.04340); [DRRV23]; [MW24] (arXiv:2406.09659).** Uniqueness/existence of unbounded/giant components (used here as input, or as context for $N_{self}$).
- **[McA24] (arXiv:2403.03033); [MM25] (arXiv:2501.14707).** CLTs for the unbounded excursion component / GFF clusters; different functionals.
- **[ADD26] (arXiv:2606.17665); arXiv:2611.09459 (2026).** Tail bounds for the Kostlan–Shub–Smale field and spherical spin-glass complexity; not about components.
- **Found by the hostile audit (audit §6; not re-read here).** All are Euclidean, lattice or local:
  - arXiv:2610.37240: CLTs for the unbounded excursion component (Euclidean);
  - a functional CLT for topological functionals of Gaussian critical points (Ann. Appl. Probab. 2026; Euclidean);
  - arXiv:2610.04452: a lattice model;
  - arXiv:2512.17076: chaos-level cancellations for uniform random waves, including Betti numbers;
  - arXiv:2606.15630: excursion volume fluctuations;
  - arXiv:2607.09946: nodal volume variance;
  - arXiv:2603.04588: common zeros;
  - arXiv:1608.05658: variance of the volume of random real algebraic submanifolds.

**Searches done (Dec 21, 2026).**

*arXiv API, sorted by date.* Some queries in the last batches returned HTTP 429 (rate limit). The web searches below cover the same ground.
- abs:"central limit theorem" AND abs:"connected components" AND abs:Gaussian
- abs:Kostlan AND abs:variance
- abs:Kostlan AND abs:"central limit"
- abs:"number of connected components" AND abs:variance
- abs:"nodal domains" AND abs:"central limit"
- abs:"real algebraic" AND abs:"central limit"
- abs:"Betti numbers" AND abs:"central limit" AND abs:Gaussian
- abs:"excursion set" AND abs:components AND abs:manifold
- cat:math.PR AND abs:"connected components" AND abs:"central limit"
- cat:math.PR AND abs:"number of components" AND abs:variance
- cat:math.PR AND abs:Kostlan
- cat:math.PR AND abs:"nodal" AND abs:"variance" AND abs:"sphere"
- cat:math.PR AND abs:"excursion" AND abs:"manifold" AND abs:"components"
- cat:math.PR AND abs:"uniqueness" AND abs:"unbounded component" AND abs:"Gaussian"
- au:Severo; au:Severo AND ti:Gaussian; ti:"Uniqueness of unbounded component"
- au:Vanneuville AND au:Rivera; au:Duminil AND au:Rodriguez AND ti:nodal
- au:McAuley AND cat:math.PR; au:Muirhead AND cat:math.PR; abs:"Bargmann-Fock" AND abs:"central limit"; abs:"nodal domains" AND abs:"variance" AND cat:math.PR; abs:"random real algebraic" AND abs:"variance"
- An id_list lookup of the 17 candidate identifiers collected from these searches (rate-limited; titles recovered from the search outputs).

*Web searches.*
- "variance number of connected components Kostlan random polynomial sphere asymptotic limit Bargmann-Fock constant 2025 2026"
- "central limit theorem number of connected components random real algebraic hypersurface Kostlan degree n n^{m/2}"
- "Ancona Letendre zeros of real random polynomials variance Betti numbers real algebraic submanifolds"
- "Gass Stecconi Kostlan polynomials nodal components variance central limit theorem 2024 2025 2026"
- "nodal domains/nodal components variance asymptotic sphere Kostlan Bargmann-Fock limit n^{m/2} 2026 arXiv"
- "arXiv 2604.18350 On Nests and Large Components of Random Real Algebraic Curves"

*Searches by the hostile audit (audit §6).* 34 arXiv API queries in two batches, lookups of the works citing [BMM24], [BMM25] and [McA26], four web searches, and a check of the journal data of [BMM24], [BMM25] and [Sev23].

*Sources read in full (in `/tmp`).*
- [BMM24] TeX source (Assumption 1.1, Thms 1.2, 1.3, §3);
- [McA26] TeX source (§2, §3.1–3.3, §4.2, §5.1 variance proof);
- [Sev23] TeX source (§1, §2);
- [NS20] and [DRRV23] sources, as background.

---

## 13. Sheet text: recorded as N094 item (6)

The sheet text proposed here in version 1 (labelled (4)) is withdrawn (F5). The result was recorded as item (6) of the N094 sheet in commit a41c495f, from the text of audit §9 with the coordinator's changes. Compared with audit §9, the recorded blocks differ as follows:
- spelling: "normalized" (item (6)), "localization" (novelty bullet) and "normalization" ("What remains");
- the remark after item (5) is reworded: "(see (6)); for even $n\ge4$ it fails, since …" replaces "(see (6)), but not for even $n\ge4$: …";
- the proof-in-brief bullet ends with a sentence on the blind reconstruction.

The same commit also updates the sheet's header and status lines, the numerics paragraph, the audit-record list and the [BMM24] and [Sev23] bibitems; these are not quoted here.

The blocks below are quoted verbatim from `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` as committed in a41c495f (md5 `5ead493f7cd7ae85c941d5c71d9a2397`, 389 lines). A script compared each block with the stated line range of `git show a41c495f:<path>`; all five are byte-identical.

**(a) Item (6)** (lines 163–173):

```latex
\smallskip
\noindent For Kostlan's ensemble $f_n$ on $\mathbb S^m$, $m\ge2$, the normalized variance in (1) converges:
\begin{itemize}
\item[(6)] \emph{Variance asymptotics.} $\lim_{n\to\infty}n^{-m/2}\operatorname{Var}N(f_n)=2|\mathbb S^m|\,\sigma^2_{BF}(m)$, where
$|\mathbb S^m|$ is the volume of the unit sphere and $\sigma^2_{BF}(m)>0$ is the limiting variance per unit volume of the number of nodal
components contained in a cube for the Bargmann--Fock field on $\R^m$, the stationary Gaussian field with covariance $e^{-|x|^2/2}$
\cite[Theorems~1.2--1.3]{BMM24}, \cite[Theorem~2.3]{McA26} (arXiv v2 numbering). The same limit holds for the number of nodal domains.
Let $N_n$ be the number of components of $Z(f_n)$ in $\R P^m$, as in (5) with $X=\mathbb CP^m$ and $d=n$. If $m=2$, or if $n$ is odd,
then $N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$ almost surely, so $\operatorname{Var}N_n=\frac14\operatorname{Var}N(f_n)$ and
$n^{-m/2}\operatorname{Var}N_n\to\frac12|\mathbb S^m|\,\sigma^2_{BF}(m)$, for $m=2$ along all $n$ and for $m\ge3$ along odd $n$.
\end{itemize}
```

**(b) The remark after item (5), as corrected** (lines 157–161):

```latex
Here $\E N_d\asymp d^{m/2}$ is due to Gayet and Welschinger \cite[Theorem~1.1]{GW16}, \cite[Corollary~1.3]{GW14}. For Kostlan's ensemble
with $m=2$, $N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$ almost surely, where $N_n$ counts the components in $\R P^2$, so
$\operatorname{Var}N(f_n)=4\operatorname{Var}N_n$ and (5) is equivalent to (1) in that case. For $m\ge3$ the same identity holds for odd
$n$ (see (6)); for even $n\ge4$ it fails, since two components with connected preimage in $\mathbb S^m$ then occur with positive
probability. For $m\ge3$, (1) and (5) are proved independently.
```

**(c) "Proof in brief", the bullet for (6)** (lines 244–256):

```latex
\item \emph{The limit} (6). The variance identity behind (1) is rewritten as a signed two-point Kac--Rice integral; its weight at a pair
of points is the product of the jumps of $N$ for two zero sets conditioned to be singular at these points. On an event of probability
close to $1$, the jump equals twice the jump of the number of components of the zero set in a ball of fixed radius $R$, in the scale
$n^{-1/2}$, around the singular point; the factor $2$ comes from the antipodal singular point. In the scale $n^{-1/2}$ the conditioned
fields converge to Bargmann--Fock fields conditioned to have singular zeros at two points, and the two-point bounds behind (1), uniform
in $n$, give dominated convergence. The probability of the good event tends to $1$ as $R\to\infty$ because a conditioned Bargmann--Fock
field has at most one unbounded nodal component almost surely; this follows from Severo's uniqueness theorem \cite{Sev23} by the
Cameron--Martin theorem and a stability argument. The limit is McAuley's formula for $\sigma^2_{BF}(m)$ \cite[Theorem~2.3]{McA26},
which is positive by \cite[Theorem~1.3]{BMM24}. For $\R P^m$, the antipodal map permutes the components of $Z(f_n)$, and a
homology computation in $\R P^m$ shows that the number of self-antipodal components is $n\bmod2$ if $m=2$ and $1$ if $n$ is odd. Our
blind reconstruction gives a second proof along the same lines, with its own transfer of the uniqueness of the unbounded component;
for odd $n$ it uses the tree of nodal domains and nodal components, on which the antipodal map acts as an involution that fixes no
vertex and therefore reverses exactly one edge.
```

**(d) "Novelty and credit", the bullet for (6)** (lines 308–314):

```latex
\item Item (6): we found no asymptotic formula for the variance of the number of nodal components of Kostlan's ensemble, in any
dimension, in the literature (searches of Dec.~21, 2026); the Euclidean results \cite{BMM24,BMM25,McA26} concern stationary fields on
$\R^m$. McAuley \cite[\S2.5]{McA26} anticipated limit theorems on manifolds through the covariance formula of \cite{BMR20} (see
above); we use instead the finite-dimensional identity behind (1). New are the localization of the jumps on the sphere, with the
antipodal factor $2$, and the transfer of Severo's uniqueness theorem to the conditioned Bargmann--Fock field. Through the identity
$N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$, (6) also gives the first limit of $d^{-m/2}\operatorname{Var}N_d$ on a real projective
manifold that we know of (Kostlan's hypersurfaces of $\R P^m$; along odd $n$ if $m\ge3$).
```

**(e) "What remains"** (lines 317–328):

```latex
\noindent\emph{What remains.}
\begin{itemize}
\item A central limit theorem for Kostlan's ensemble, with the normalization $n^{m/4}$ that (6) shows to be the right one; effective
constants in (1)(b).
\item Lower bounds for long-range ensembles: the order of $\operatorname{Var}N$ for spherical harmonics (only $L^\sigma$ is known
\cite{NS20}; the first step of the proof of (1)(b), the decomposition into many independent bumps, fails there).
\item For trigonometric polynomials: sharpening the upper bounds of (3), i.e.\ removing $(\log L)^m$ (cube) and closing
$L^{(3m-1)/2}$ versus $L^m$ (ball); effective constants in (4).
\item For real algebraic manifolds: the existence of $\lim_d d^{-m/2}\operatorname{Var}N_d$ and a central limit theorem; effective
constants. For Kostlan's hypersurfaces of $\R P^m$ the limit follows from (6) when $m=2$, and along odd $d$ when $m\ge3$; along even
$d$ it would follow if the number of components of $Z(f_d)\subset\mathbb S^m$ invariant under $x\mapsto-x$ had variance $o(d^{m/2})$.
\end{itemize}
```

---

## 14. Attack points of version 1, with the audit's verdicts

Version 1 listed the points below for the auditor. The hostile audit checked each of them (audit §3); its verdict is added in brackets. The one false statement it found, the quantifier in Lemma 6.1(iii) (F1), was not on this list.

1. **Lemma 5.2, Steps 3–4.** [VALID, audit §3.3]
   - The contraction argument: that marked components without inner vertices are singletons, and that $T$ is sign-independent.
   - That on $\mathsf{Good}_R$ the quotient graphs coincide, including when $T=\emptyset$.
   - The use of exact antipodal symmetry for the factor $2$.
2. **Lemma 4.4/4.6.** The convex set $\mathcal P_R$ and the choice of parameter triples: whether every resolution used (sphere $\kappa b$, McAuley's $\rho_{\delta,\epsilon}$, the compact bump $\kappa\rho$) really lies in a common class, so that all local graphs agree. [VALID, audit §3.2]
3. **Lemma 7.2.**
   - The order of quantifiers in Fubini (a.e. $v$, then stability in $v$). [VALID]
   - Measurability of $\{N_\infty\ge2\}$ (§7, preamble: the limits $r'\to\infty$, $r\to\infty$, $s\to\infty$, and local constancy of $K_{s,r,r'}$ on $\mathcal O$). [VALID WITH FIXES: F2, cubes need Ehresmann with corners, and F3, the measurability sentence for [Sev23, Lemma 2.4] and for Fubini; both applied in v2]
   - The bounded-displacement flow on the non-compact manifold $\{H_s=0\}$. [VALID]
   - Whether Severo's Cor. 1.2 applies verbatim to $F$ (BF satisfies I–III by [Sev23, Remark 1.3]). [VALID, audit §1]
4. **Lemma 7.3(iii).** The near-$0$ speed bound uses $\nabla\rho(0)=\nabla b(0)=0$ and $\rho(0)=b(0)$. [VALID; R1 applied, audit §3.5]
5. **§9.1.** The Skorokhod step: the functionals are Borel and locally constant on $\mathcal G_R$; all a.s. properties used on the Skorokhod space are properties of the laws. [VALID, audit §3.7]
6. **§9.2.** The $t$-domination near $t=1$ uses only $\sigma_2$ and the factor $(1-t^2)^{-1/2}$, uniformly in $n$; the $u$-domination is the [KV] §7 bound. [VALID, audit §3.7]
7. **§9.3.** Identification with McAuley's $\sigma^2$ through the exchange symmetry, and with BMM24's constant (the same functional, cubes of different parametrisation). [VALID, audit §3.7; the factor $2|\mathbb S^m|$ was recomputed independently, audit §2]
8. **Lemma 6.1(i)(b).** Bulinskaya on the rank-$m$ spheres $\Sigma_\rho$, $\rho\in Z_n$, through a smooth frame of the range bundle. [VALID, audit §3.4; the step is vacuous since $Z_n=\emptyset$ (R3)]
9. **Prop. C(b).** The homological facts: one-sided iff $[D]\ne0$ (via $a^2\ne0$ and separation); $[Z/\pm]=n\cdot$hyperplane class. [VALID, audit §3.9, with a second proof for odd $n$ (§10)]

---

## 15. References

- [AT07] R. J. Adler, J. E. Taylor, *Random Fields and Geometry*, Springer 2007 (Lemma 11.2.10).
- [AADL17] D. Armentano, J.-M. Azaïs, F. Dalmao, J. R. León, *On the asymptotic variance of the number of real roots of random polynomial systems*, arXiv:1703.08163.
- [AADL18] D. Armentano, J.-M. Azaïs, F. Dalmao, J. R. León, CLTs for the number of real roots / zero-set volume of Kostlan–Shub–Smale systems, arXiv:1801.06331, arXiv:1808.02967.
- [ADD26] J.-M. Azaïs, F. Dalmao, Y. De Castro, *Non-asymptotic tail bounds for the KSS field: tensor PCA and spherical k-spin complexity*, arXiv:2606.17665.
- [AGLS25] M. Ancona, L. Gass, T. Letendre, M. Stecconi, *Zeros and critical points of Gaussian fields: cumulants asymptotics and limit theorems*, arXiv:2501.10226.
- [AL19] M. Ancona, T. Letendre, *Roots of Kostlan polynomials: moments, strong LLN and CLT*, arXiv:1911.12182.
- [Ale96] K. S. Alexander, *Boundedness of level lines for two-dimensional random fields*, Ann. Probab. 24 (1996).
- [BG17] V. Beffara, D. Gayet, *Percolation of random nodal lines*, Publ. Math. IHÉS 126 (2017).
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*, Ann. Probab. 52 (2024), no. 3, 882–922, DOI 10.1214/23-AOP1672; arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025); arXiv:2303.07823.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. 48 (2020); arXiv:1811.08169.
- [Dal15] F. Dalmao, *Asymptotic variance and CLT for the number of real roots of Kostlan–Shub–Smale random polynomials*, C. R. Math. Acad. Sci. Paris 353 (2015); arXiv:1504.05355.
- [DRRV23] H. Duminil-Copin, A. Rivera, P.-F. Rodriguez, H. Vanneuville, *Existence of an unbounded nodal hypersurface for smooth Gaussian fields in dimension $d\ge3$*, Ann. Probab. 51 (2023).
- [GW14], [GW16] D. Gayet, J.-Y. Welschinger, lower/upper bounds for expected Betti numbers of random real hypersurfaces (J. London Math. Soc. 2014; J. Eur. Math. Soc. 2016).
- [KB26] A. Ü. Ö. Kişisel, T. Bayraktar, *On nests and large components of random real algebraic curves*, arXiv:2604.18350.
- [KV] `targets/kostlan-variance/constructor_A.md` (this repository); its audit record, including the remark K-F2, is `targets/kostlan-variance/AUDIT.md`.
- [audit] `targets/kostlan-variance-limit/audit_hostile_A.md` (md5 `622287a2d8818a89b18ec596a3ac95fb`), the hostile audit of version 1. "audit §k" refers to its sections.
- [LL15] A. Lerario, E. Lundberg, *On the number of connected components of random algebraic hypersurfaces*, J. Geom. Phys. (2015); arXiv:1404.5349.
- [McA24] M. McAuley, *Three central limit theorems for the unbounded excursion component of a Gaussian field*, arXiv:2403.03033.
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002 (v2, 25 Feb 2026). Theorem, lemma and section numbers in this file are those of v2; v1 numbers the variance/CLT theorem 2.5.
- [MM25] M. McAuley, S. Muirhead, *Limit theorems for the number of sign and level-set clusters of the Gaussian free field*, arXiv:2501.14707.
- [MW24] S. Muirhead, I. Wigman, *The giant component of excursion sets of spherical Gaussian ensembles: existence, uniqueness, and volume concentration*, arXiv:2406.09659.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016); arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020); arXiv:2006.07730.
- [Sev23] F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, Int. Math. Res. Not. IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262; arXiv:2208.04340.
- [Wig21] I. Wigman, *On the expected Betti numbers of the nodal set of random fields*, Anal. PDE 14 (2021), 1797–1816; arXiv:1903.00538.

---

## 16. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)
- 06:04 — folder created; preliminary checkpoint written (route chosen; uniqueness input located in [Sev23]).
- 06:23 — citation numbers checked against the sources (BMM24 Thms 1.2/1.3; McAuley v2 Thm 2.3, Lemmas 3.1, 3.9, 4.4; Severo Cor. 1.2).
- 06:34 — full write-up started (this file); Theorem A closed in the design; Theorem B assessed only.
- 06:47 — write-up complete. Proofread done: Severo's Cameron–Martin lemma is Lemma 2.4 of the arXiv source (Remark 2.3 shares the counter); the measurability argument for $\{N_\infty\ge2\}$ was added; reference details were checked against the local bibliographies. Status: PARTIAL (Theorem A proved for all $m\ge2$, audit pending; Theorem B not proved).
- 07:53 — version 2 started, after the coordinator's verdict (07:50: Theorem A VERIFIED; recorded as N094 item (6) in commit a41c495f). Read `audit_hostile_A.md` (VALID WITH FIXES) and the committed sheet blocks.
- 08:06 — version 2 written: F1–F5 and R1–R8 applied (see "Version 2 changes"). Checked by script that the five quoted sheet blocks of §13 are byte-identical to lines 163–173, 157–161, 244–256, 308–314 and 317–328 of the sheet at a41c495f, and that every statement other than Lemma 6.1 is unchanged from version 1. Status: PARTIAL (Theorem A verified; Theorem B not proved).
- 08:26 — version 2.1, after the auditor's confirmation of version 2 with remarks (08:18 PT): the editorial edits C1 (§10) and C2 (Lemma 6.1(iii)) applied, nothing else changed (see "Version 2.1"). Checked by script against version 2 that the only changed statement is Lemma 6.1, by the inserted words "that lie in $(0,\pi\sqrt n/2)$", and that the five quoted sheet blocks of §13 are still byte-identical to the sheet at a41c495f. Status: PARTIAL (Theorem A verified; Theorem B not proved).
