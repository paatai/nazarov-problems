# Hostile audit A — target `kostlan-variance-limit` (N094: limit of $n^{-m/2}\operatorname{Var}N(f_n)$ for Kostlan on $\mathbb S^m$)

Curated by Paata Ivanisvili.

**Audited file:** `targets/kostlan-variance-limit/constructor_A.md` (md5 1d47310c84c5f0ef27ff705b5cb6e9a4, 676 lines; unchanged during the audit). No code accompanies it.
**Role:** hostile auditor (`targets/ROLES.md`). No `blind_*` file, no `code_blind_A/` and no `AUDIT.md` of this target was opened. Dependencies read: `targets/kostlan-variance/` (constructor and `AUDIT.md`), `targets/kostlan-variance-lower/AUDIT.md`, the N094 and N096 sheets.
**Code:** `targets/kostlan-variance-limit/code_audit_A/` (Python 3 with numpy/scipy; every script writes JSON). Third-party sources only in `/tmp`.

Below, "[KV]" is `targets/kostlan-variance/constructor_A.md`, "K-F1, …" are the fixes of its `AUDIT.md`, and section/lemma numbers without a prefix refer to the audited file.

---

## 0. Summary and verdicts

**Theorem A is proved, after three local repairs (F1–F3).** None of them touches the architecture:
- F1 corrects a quantifier in a regularity lemma;
- F2 replaces cubes by balls in a measurability argument (or cites a stratified isotopy lemma);
- F3 adds one sentence of measure theory before Cameron–Martin.

The constant $2|\mathbb S^m|\sigma^2_{BF}(m)$ was recomputed independently (§2). An independent Monte Carlo of the planar Bargmann–Fock (BF) field, which the constructor did not have, agrees with the Kostlan Monte Carlo on $\mathbb S^2$ through this constant to within 3–6%, a gap of 1.3–1.4 standard errors (§5). A missing or extra factor $2$ is excluded.

Corollaries A.1–A.3 and Proposition C are valid. §11 does not claim Theorem B, but it overstates what is available in four places (F4). Novelty: **NEW AS FAR AS WE CAN TELL** (§6), provided McAuley's anticipation [McA26, §2.5] is credited. F5 corrects the proposed sheet text; §9 gives the text I accept. Its item number is **(6)**: while this audit ran, items (4) (trigonometric lower bound) and (5) (real algebraic manifolds) were added to the sheet. The remark after the new item (5) needs a one-line consistency edit, because Prop C(b) gives the sphere–projective identity for odd $n$ in every dimension (§3.9, F5(h)).

| Claim | Verdict | Where |
|---|---|---|
| Theorem A | VALID WITH FIXES (F1–F3) | §3 |
| Cor A.1 (positivity) | VALID | §3.8 |
| Cor A.2 (nodal domains) | VALID | §3.8 |
| Cor A.3 ($\mathbb{RP}^m$: $m=2$ all $n$; odd $n$ all $m$) | VALID (wording on the sheet: F5) | §3.8 |
| Def 3.0, Prop 3.1 | VALID | §3.1 |
| Cor 3.2 | VALID | §3.1 |
| Lemma 4.0 | VALID | §3.2 |
| Lemma 4.2 | VALID | §3.2 |
| Lemma 4.4 | VALID | §3.2 |
| Lemma 4.6 | VALID | §3.2 |
| Lemma 5.2 | VALID | §3.3 |
| Lemma 5.3 | VALID (R2) | §3.3 |
| Lemma 6.1 | VALID WITH FIX (F1: item (iii) is false as quantified; the fixed-radius version is true and is all that is used) | §3.4 |
| Lemma 6.2 | VALID | §3.4 |
| §7 preamble (Borel measurability of $N_\infty$) | VALID WITH FIX (F2: local constancy on cubes needs Ehresmann with corners) | §3.5 |
| Lemma 7.1 | VALID | §3.5 |
| Lemma 7.2 | VALID WITH FIX (F3: measurability sentence for [Sev23, Lemma 2.4] and for Fubini) | §3.5 |
| Lemma 7.3 | VALID (R1: fix $r_4$ before $\kappa_2$) | §3.5 |
| Prop 7.4 | VALID | §3.5 |
| Lemma 8.1 | VALID | §3.6 |
| Lemma 8.2 | VALID | §3.6 |
| §9.1–9.3 | VALID | §3.7 |
| Prop C(a) | VALID | §3.9 |
| Prop C(b) | VALID | §3.9 |
| Prop C(c) | VALID (R7) | §3.9 |
| §11 (Theorem B, explicitly not proved) | no false claim of a proof; four overstatements to fix (F4) | §4 |
| §12 novelty | NEW AS FAR AS WE CAN TELL (agree); add the McAuley credit (F5) | §6 |
| §13 proposed sheet text | VALID WITH FIXES (F5) | §9 |

---

## 1. Published inputs, checked against the sources

TeX sources were downloaded to `/tmp` (arXiv e-prints). Version histories were read from the arXiv abstract pages, and journal data from Crossref.

**[BMM24] arXiv:2205.09085.** v1 18 May 2022; v2 7 Oct 2025 ("Published version"). Ann. Probab. 52 (2024), no. 3, 882–922, DOI 10.1214/23-AOP1672. The theorem counter is shared within §1.
- Assumption 1.1 as quoted in constructor §2.3: $q\ne0$ Hermitian; $\partial^\alpha q\in L^1\cap C$ for $|\alpha|\le4$ and $K=q*q\in C^{10}$; $\max_{|\alpha|\le2}|\partial^\alpha q|\le c|x|^{-\beta}$ for $|x|\ge1$, $\beta>9d$. Correct.
- Theorem 1.2: $N_{LS}(R,\ell)$ counts the components of $\{f=\ell\}$ contained in $\Lambda_R=[-R,R]^d$, i.e. meeting $\Lambda_R$ but not $\partial\Lambda_R$. It gives $\operatorname{Var}/\operatorname{Vol}(\Lambda_R)\to\sigma^2$ and the CLT. Correct.
- Theorem 1.3: $\int q>0\Rightarrow\sigma>0$. Correct. The paper states that BF satisfies Assumption 1.1.
- BF kernel: $q=(2/\pi)^{m/4}e^{-|x|^2}$ gives $q*q=e^{-|x|^2/2}$. Checked: $\int e^{-|y|^2-|x-y|^2}dy=(\pi/2)^{m/2}e^{-|x|^2/2}$.

**[McA26] arXiv:2601.04002.** v1 7 Jan 2026; v2 25 Feb 2026. Both versions were downloaded and their theorem counters emulated.
- v2: the Assumptions are unnumbered (`\newtheorem*`). Definition 2.1, Theorem 2.2 (LLN), Theorem 2.3 (variance and CLT), Lemma 3.1 (`l:conditioned_field_morse`), Lemma 3.9 (`l:exc_lipschitz`), Prop 4.1 (additivity), Lemma 4.4 (`l:stabilisation`). All as quoted.
- v1: the Assumptions are numbered; the variance/CLT theorem is Theorem 2.5 and stabilisation is Lemma 3.11. This matches the constructor's v1 note.
- Faithfully quoted: Assumptions Basic and CovDecay-Int, the pivotal measure, $\mathrm{Morse}_x$, the topological derivative (bump $\rho\ge0$, $\rho(0)>0$, no condition on $\nabla\rho(0)$), Lemma 3.1, Lemma 3.9 ($|d_x\Phi|\le3\sup|\varphi|$), Lemma 4.4 and Theorem 2.3(1).
- The remark that the covariance formula of [BMR20] on manifolds "may offer a route to establishing limit theorems for ensembles of Gaussian fields on manifolds with suitable stationary local limits" (constructor §12) is accurate. It is in v2, §2.5 "Discussion", paragraph "Further extensions". The N094 sheet already quotes it.
- Used in F4: Prop 4.1 gives only $o(R^d)$ for bounded level-set functionals. The rate $O(ar^{-1}R^d)$ is for the Euler characteristic. The quantitative version (Prop. "Quantitative additivity", §4.3) needs arm-decay assumptions: ArmDecay-Crit gives $O(R^{-\epsilon})$, and ArmDecay-NonCrit gives $O(ar^{-1}+a^{-\beta/(2d+2)})$. Newman's characteristic-function argument is in §5.3, not §4.

**[Sev23] arXiv:2208.04340.** v1 8 Aug 2022; v2 28 Aug 2023 ("assumptions relaxed"). Int. Math. Res. Not. IMRN 2024, no. 11, 9002–9009, DOI 10.1093/imrn/rnad262 (online 13 Nov 2023). The constructor's "IMRN 2023" is the online year (F5).
- Assumptions I ($\kappa\in C^8$), II ($(f(0),\nabla f(0))$ non-degenerate) and III ($\hat\kappa$ has a uniformly positive density near $0$). Theorem 1.1 and Corollary 1.2 cover the level sets $\{f=\ell\}$ for every $\ell$. Remark 1.3 says that III holds if $\kappa\in L^1$ and $\int\kappa>0$, so BF qualifies. Correct.
- The standing hypothesis "stationary, ergodic" of the introduction holds for BF, whose spectral measure is absolutely continuous.
- Counter: Lemma 2.1, Lemma 2.2, Remark 2.3, Lemma 2.4 (Cameron–Martin), Lemma 2.5. So Cameron–Martin is Lemma 2.4, as claimed.
- Lemma 2.4 is stated for measurable $E\subset\mathbb R^{\mathbb R^d}$ (product $\sigma$-algebra). $H$ is the completion of $\operatorname{span}\{\kappa(\cdot-x)\}$, so $\kappa(\cdot-x)\in H$. See F3.

**Cube normalisations.** [BMM24] divides $\operatorname{Var}N(\Lambda_R)$, $\Lambda_R=[-R,R]^d$, by $(2R)^d$. [McA26] divides $\operatorname{Var}\Phi([-R/2,R/2]^d)$ by $R^d$. With $R'=2R$ these are the same sequence, and both papers count the components meeting the box but not its boundary. So $\sigma^2_{BMM}=\sigma^2_{McA}$. Correct.

**Facts quoted from [KV] (constructor §2.1).** Each item was compared with [KV] and its `AUDIT.md` (verdict VERIFIED; fixes K-F1 to K-F4 do not touch these statements). All match:
- the notation of [KV §2]; F1, F3, F5; Lemma 3.1(b); (★) = Lemma 3.2;
- Lemmas 3.4′ and 3.5′ (including $|J|\le2$ and the orientation of the $+$ side); Lemmas 3.5′.E and 3.5′.G;
- Theorem B (KV-B, $n\ge3$); Lemma 5.1; Prop 5.2; Lemma 5.3′ (the variance bound $3$ is in its proof); Lemma 5.4′ (the two pointwise bounds are in its proof);
- Lemmas 6.2–6.4; §7 (both bounds).

Two harmless imprecisions:
- "$c(\xi_0+\kappa Y(p_0))=\kappa+o(\kappa)$" is not stated verbatim in KV Lemma 3.1(b). It follows from $\nabla c(\xi_0)=Y(p_0)$ and $|Y(p_0)|=1$, and KV uses it in the proof of Lemma 3.5′ (R5).
- "$Z_n$ countable and closed" means closed in $(0,\pi\sqrt n)$. KV's audit (K-F2) notes that in fact $Z_n=\emptyset$ for $n\ge3$ (R3).

---

## 2. The factor $2|\mathbb S^m|$, recomputed independently

- KV-B and Prop 3.1: $\operatorname{Var}N=\int_0^1\Phi'=\frac14\int_0^1\iint_{\mathbf M^2}K\varpi_t$. The $\frac14$ removes the fourfold count of $(\pm p)\times(\pm q)$.
- Rotation invariance gives $\frac14\operatorname{Vol}(\mathbf M)\int_{\mathbf M}\Psi_n\,dV$, with $\operatorname{Vol}(\mathbf M)=|\mathbb S^m|n^{m/2}$.
- $q\mapsto K\varpi_t(p_0,q)$ is antipodally invariant, because both $K$ and $j_q$ pick up $(-1)^n$. So $\int_{\mathbf M}=2\int_{\text{hemisphere}}$, and $n^{-m/2}\operatorname{Var}N=\frac{|\mathbb S^m|}2\int\Psi_nJ_n\,du$.
- Limit of the integrand:
  - $K\to e^{-|u|^2/2}$;
  - $(2\pi)^{-(m+1)}(\det\Sigma^{(n)}_t)^{-1/2}\to\phi^t_{0,u}$, because $\operatorname{Cov}U_X(p)=I_{m+1}$ (F1) matches $\operatorname{Cov}(F(0),\nabla F(0))=I_{m+1}$ for $K=e^{-|x|^2/2}$ (since $-\nabla^2K(0)=I$);
  - the weight is $j_{p_0}j_q=4\,\mathsf j\,\mathsf j$, the $4$ being $2\times2$ from the antipodal copies at $p_0$ and at $q$.

  So $\Psi_\infty=4e^{-|u|^2/2}\int_0^1\mu^t_{0,u}(\cdots)dt$.
- Total: $\frac{|\mathbb S^m|}2\cdot4\cdot\sigma^2=2|\mathbb S^m|\sigma^2$.
- Sign conventions: $j_p=N(\xi+\kappa Y(p))-N(\xi-\kappa Y(p))$ adds a positive bump $K(p,\cdot)$ at the singular point; McAuley's $d_x\Phi$ is $\Phi(g+\rho)-\Phi(g-\rho)$ with $\rho\ge0$, $\rho(0)>0$. These have the same orientation, and the product of the two jumps does not depend on orientation anyway.
- Exchange symmetry $\mu^t_{0,u}(d_0\Phi_\infty(f)d_u\Phi_\infty(f^t))=\mu^t_{u,0}(d_u\Phi_\infty(f)d_0\Phi_\infty(f^t))$: the swap $(f,f^t)\overset d=(f^t,f)$ maps $A^t_{0,u}$ to $A^t_{u,0}$ and exchanges the two determinants. Correct; stationarity gives the same identity.
- Heuristic cross-check: $N(\mathbb S^m)\approx2N(\mathbb{RP}^m)$ and $\operatorname{Var}N(\mathbb{RP}^m)\approx\frac12|\mathbb S^m|n^{m/2}\sigma^2$ give $4\cdot\frac12|\mathbb S^m|n^{m/2}\sigma^2$. This is consistent, and exact for $m=2$ by Cor A.3.

**Verdict: the constant $2|\mathbb S^m|\sigma^2_{BF}(m)$ is correct.** Numerical evidence: §5.

---

## 3. Line-by-line verdicts

### 3.1 §3: Definition 3.0, Proposition 3.1, Corollary 3.2 — VALID
- **Def 3.0.** Near $\xi\in\Delta_{reg}\cap L_p$ the discriminant is the hypersurface $\{c=0\}$: $C_0$ is upper semicontinuous by compactness, and the critical point near $\pm p$ is unique by non-degeneracy. By $c(\xi\pm\kappa Y(p))=\pm\kappa+o(\kappa)$, with sign $(-1)^n$ at the antipode, the points $\xi\pm\kappa Y(p)$ lie on the two sides, where $N$ is locally constant. So $j_p$ is well defined, $j_{-p}=(-1)^nj_p$, and $j_p$ is Borel.
- **Prop 3.1.**
  - The product $j_{p'}(\xi)j_{q'}(\eta)K(p',q')$ is invariant under $p'\mapsto-p'$ and $q'\mapsto-q'$ separately: each flip contributes $(-1)^n$ twice. Hence the factor $\frac14$.
  - Tonelli is applied to the positive and negative parts separately; each is dominated by the absolute integrand of [KV, Prop 5.2], so the subtraction is legitimate.
  - [KV, Lemma 5.1] applies with $T=M(p)\oplus M(q)$: $TT^*=I_{2(m+1)}$ by F1, and $\operatorname{Cov}(TW)=\Sigma_t$.
  - $|\varpi_t|\le4p_t$ follows from $|j|\le2$.
- **Cor 3.2.**
  - Rotation equivariance: F5, $\varrho(R)^TY(x)=Y(R^{-1}x)$. Fubini is justified by [KV §7].
  - Antipodal invariance: $K$ and $j$ flip together; the conditioning event and $\det\Sigma_t$ are invariant by F3.
  - Polar coordinates: Jacobian $J_n=(\sqrt n\sin(|u|/\sqrt n)/|u|)^{m-1}$, and $\cos\theta\le e^{-\theta^2/2}$ on $[0,\pi/2]$.
  - The majorant $C_me^{-|u|^2/2}(1+|u|^{1-m})$ is the [KV §7] bound with $\rho'=|u|$.

### 3.2 §4: local graphs — VALID
- **Lemma 4.0** is KV's gluing lemma. In each application, the pieces and their pairwise intersections are compact manifolds with boundary or corners, so they have finitely many components; checked in Lemmas 4.2, 5.2 and 5.3.
- **Lemma 4.2.**
  - $\mathcal Z_I$ and $\mathcal Z_A$ are $C^3$ manifolds with boundary, since the tangential gradients on the two spheres are non-zero. The projection to $J$ is proper and is a submersion on the interior and on the boundary.
  - [KV, Lemma 3.5′.E] holds in class $C^3$ (the constructor's remark in §2.1 is right): the constructed vector field is $C^2$, so its flow is unique.
  - Marks are preserved, because a trajectory is connected and stays in the boundary stratum where it starts.
  - The edge bijection through the trivial fibration of $\mathcal Z_\Sigma$ is correct. Openness of $R$-admissibility in $C^1$ is clear.
- **Lemma 4.4** (re-derived).
  - On $\bar B_\delta$, $\|D^2(g\pm p)-D^2g(0)\|\le\lambda_0/8+\lambda_0/8$. So $\nabla(g\pm p)$ is injective there, with $|\nabla h(x)-\nabla h(y)|\ge\frac{\lambda_0}2|x-y|$ (even $\frac34\lambda_0$).
  - The unique critical point $x_*$ satisfies $|x_*|\le2|\nabla p(0)|/\lambda_0$.
  - Taylor's formula at $x_*$ gives $\pm(g\pm p)(x_*)\ge p(0)-\frac12M_2|x_*|^2>0$ by the middle constraint of $\mathcal P_R$. This uses $\|D^2(g\pm p)\|\le M_2$ on $B_\delta$, which holds because $M_2\ge\|D^2g\|+\lambda_0/4$. So there is no level-$0$ critical point in $\bar B_\delta$. Outside $B_\delta$, admissibility holds with margin $\mu/2$.
  - $\mathcal P_R$ is convex: the middle constraint is the strict epigraph of the convex map $p\mapsto(2M_2/\lambda_0^2)|\nabla p(0)|^2$, and the other two are norm balls.
  - $\kappa\hat\rho$ lies in the classes of any two triples for small $\kappa$, so all resolutions in the union of two classes have the same local graph.
- **Lemma 4.6.**
  - A triple for $g$ transfers to nearby $g'$ as $(\delta,M_2+1,\mu/2)$.
  - $\mathcal G_R$ is a countable intersection of open and closed sets.
  - $\mathsf j_R$ and $\mathbf 1_{\mathsf{Good}_R}$ are locally constant on $\mathcal G_R$, hence Borel.

### 3.3 §5: localisation — VALID
- **Lemma 5.2.** Each of the four points listed in constructor §14.1 was re-derived.
  - *Marked components without inner vertices.* Every edge of a local graph is a $\partial I$-edge, joining an inner and an outer vertex. So an outer vertex without an edge is an isolated vertex.
  - *Marked vertices of a c-component.* A marked outer vertex in a component containing an inner vertex carries an edge, so it lies in $T$. Conversely, every vertex of $T$ lies in a c-component.
  - *$T$ is sign-independent*, because Step 1 identifies the outer vertices, and which of them carry $\partial I$-edges, between the two signs. So on $\mathsf{Good}_R$ (at most one c-component per sign) the marked vertices of the c-component are exactly $T$ for both signs, and all other marked vertices are isolated.
  - *Contraction.* Unmarked local components are whole components of $\mathcal G^\pm$, since they carry no $\partial E$-edge. Hence $b_0(\mathcal G^\pm)=2a^\pm+b_0(\mathcal Q^\pm)$, where $\mathcal Q^\pm$ is built from:
    - the $O$-vertices;
    - the isolated marked outer vertices;
    - one vertex $v_*$ for the c-component (if $T\ne\emptyset$);
    - the $\partial E$-edges.

    On $\mathsf{Good}_R$, $\mathcal Q^+\cong\mathcal Q^-$. The case $T=\emptyset$, with no c-component for either sign, is included.
  - *Factor 2.* $f_{\pm\kappa}=f_\xi\pm\kappa\langle Y(p),\cdot\rangle$ has parity $(-1)^n$, since $Y(-p)=(-1)^nY(p)$. So the antipodal map carries the local graph at $p$ to that at $-p$, and $\mathsf{Good}_R$ holds at both or at neither.

  Hence $j_p=2(a^+-a^-)=2\mathsf j_R(g)$ on $\mathsf{Good}_R$.
- **Lemma 5.3.**
  - [McA26, Lemma 4.4] gives $L$ with $d_0\Phi(\Lambda_L,g)=d_0\Phi_\infty(g)$.
  - McAuley's bump $\rho_{\delta,\varepsilon}$ lies in $\mathcal P_R$ for $\varepsilon$, then $\delta$, small. No condition on $\nabla\rho(0)$ is needed: $\delta\rho(0)>(2M_2/\lambda_0^2)\delta^2\varepsilon^{-2}|\nabla\rho(0)|^2$ for small $\delta$.
  - The zero set changes only in $B_{1/4}$. The components not meeting $\partial\Lambda_L$ are the unmarked local components, plus the components of the contracted graph without a $\partial\Lambda_L$-mark. The latter are sign-independent on $\mathsf{Good}_R$, by Step 4 of Lemma 5.2. So $d_0\Phi_\infty=a^+-a^-=\mathsf j_R$.
  - $|d_x\Phi_\infty|\le3$ by [McA26, Lemma 3.9].
  - "Take $x=0$": see R2.

### 3.4 §6: Palm regularity
- **Conditioning vector.** $\Sigma_t\ge(1-t)I$, since $\|B\|\le1$ by Cauchy–Schwarz and F1. Correct.
- **Lemma 6.1(i)–(ii): VALID.**
  - (a) The 2-jets of degree-$n$ forms at a point are onto for $n\ge2$ (affine chart). With $U_{X^t}(q)=tU_X(q)+\bar tU_{\tilde X}(q)$ and the $\bar t$-trick, the conditional Hessian is a non-degenerate Gaussian matrix.
  - (b) The rank of the conditional covariance of $U_X(q')$ is $\operatorname{rank}S(p_0,q')$, by the $\bar t$-trick and F1. Bulinskaya is applied on compacts off $\{\pm p_0\}\cup\bigcup\Sigma_\rho$, and on each $\Sigma_\rho$ through a local frame of the range bundle. By K-F2, $Z_n=\emptyset$ for $n\ge3$, so the $\Sigma_\rho$ step is vacuous (R3). The bullet "near $\pm p_0$" is implied by the compact cover (R4).
  - (ii) follows by the symmetry $(X,X^t)\overset d=(X^t,X)$.
- **Lemma 6.1(iii): false as quantified (F1).** The statement reads "Almost surely: … for every $r\in(0,\pi\sqrt n/2)\setminus Z_n$, $Z(f_{X^c})\pitchfork\partial B(p_0,r)$". Its proof (Bulinskaya on *one* sphere) gives transversality for each fixed $r$, a.s. The uniform version fails with positive probability, for every $m\ge2$ and $n\ge4$:
  - *Support of the conditional law.* Since $\bar t>0$ and $\tilde X$ is independent of $X$, the only linear functionals of $X$ with zero conditional variance given $(U_X(p_0),U_{X^t}(q))$ are those of $U_X(p_0)$. So the law of $X^c$ is a non-degenerate Gaussian on the linear space $\{\xi:U_\xi(p_0)=0\}$.
  - *An example in that space.* Take $p_0=e_0$, $x=(x_0,x')$ and small $a>0$, and put $f=|x'|^2(|x'|^2-ax_0^2)\,x_0^{n-4}$. Then $U_f(p_0)=0$, and in the open hemisphere $\{x_0>0\}$ the zero set $Z(f)$ contains the oval $\{|x'|^2=ax_0^2\}$, on which $d(p_0,\cdot)$ is constant. The oval is regular: there $|x'|^2x_0^{n-4}\ne0$, and the critical values of the quadratic form $|x'|^2-ax_0^2$ on the sphere are $1$ and $-a$.
  - *The tangency.* $f$ changes sign transversally across the oval, and $f\ne0$ on the boundary of a thin tube around it. So for every $\xi$ in a neighbourhood of $f$ in that space, $Z(f_\xi)$ has a component $C$ in the tube, a graph over the oval, with $C\subset B(p_0,\pi\sqrt n/2)\setminus\{p_0\}$. At a maximum point of $d(p_0,\cdot)|_C$, the component $C$ is tangent to $\partial B(p_0,r)$ with $r\in(0,\pi\sqrt n/2)$. Here $r\notin Z_n=\emptyset$, and in any case $Z_n$ is countable. What $Z(f_\xi)$ does elsewhere is irrelevant.

  The neighbourhood has positive probability. Only the fixed radii $r\in\{r_1\}\cup\{R_k\}$ are used (in §9.1, through Lemma 5.2), and Lemma 6.2 already has the correct form ("for each fixed $r>0$"). So F1 is a wording fix.
- **Lemma 6.2: VALID.**
  - For $x\ne0$, $(G(x),\nabla G(x))$ is non-degenerate, by [BMM25, Lemma 13] (values and gradients at two distinct points) and the $\bar t$-trick for the conditioning on $(F^t,\nabla F^t)(u)$.
  - The Hessian at $0$ is non-degenerate likewise.
  - Bulinskaya applies on compacts and on fixed spheres.
  - $\mathrm{Morse}_0(\Lambda_L)$ holds by [McA26, Lemma 3.1] for each integer $L$; for $G^t$ at $u$, by the same lemma with the roles exchanged.

### 3.5 §7: at most one unbounded component for the Palm BF fields
- **Preamble: VALID WITH FIX (F2).** $\mathcal O$ is a $G_\delta$ set in $C^1(\mathbb R^m)$ with the topology of $C^1$ convergence on compacts. The fields lie in $\mathcal O$ a.s., by Bulinskaya on the countably many faces. The three limits were re-derived:
  - $K_{s,r,r'}$ is non-increasing in $r'$. It stabilises, because $Z\cap\Lambda_r$ has finitely many components and joining paths are compact.
  - As $r\to\infty$, the bounded components among the finitely many meeting $\Lambda_s$ stop reaching $\partial\Lambda_r$. Each unbounded component contains a crossing.
  - As $s\to\infty$ the count increases to $N_\infty$.

  The gap is the first bullet, "a $C^1$-small perturbation moves $Z\cap\Lambda_{r'}$ by an isotopy respecting all faces (stratified Ehresmann, as in [KV, Lemma 3.5′.E])". [KV, Lemma 3.5′.E] treats manifolds with smooth boundary. Here $Z\cap\Lambda_{r'}$, cut by $\partial\Lambda_s$ and $\partial\Lambda_r$, is a manifold with corners, and the isotopy must respect every face stratum. The statement is true: it is an Ehresmann/Thom first-isotopy lemma for a proper map whose restriction to every corner stratum is a submersion. But it is neither proved nor cited. F2 gives two repairs; the simplest replaces cubes by balls, after which Lemma 4.2's argument applies verbatim.
- **Lemma 7.1: VALID.** The grid argument was re-derived. A bad point has a grid point within $\sqrt m\varepsilon$ where $|\nabla\psi|\le2\eta$ and $|\psi|\le3\eta$. There are $(2\sqrt mM/\eta)^m$ grid points, each bad with probability $\le C(m)C_1\eta^{m+1}$. Taking $M=\eta^{-1/(2m)}$ gives the bound.
- **Lemma 7.2: VALID WITH FIX (F3).** Checked step by step.
  - *Step 1.* [Sev23, Cor. 1.2] applies verbatim to BF (§1). $\kappa b=\kappa K(\cdot-0)$ lies in the Cameron–Martin space. [Sev23, Lemma 2.4] is stated for sets measurable in the product $\sigma$-algebra of $\mathbb R^{\mathbb R^m}$, while $E$ is defined inside $C^1$; the sentence that bridges this is missing (F3).
  - *Step 2.* $V$ is independent of $G$, and its law is equivalent to Lebesgue measure. $G+\kappa b+c\cdot v\in\mathcal O$ a.s. for a.e. $v$: the value at $0$ is $\kappa+v_1\ne0$, and Bulinskaya applies elsewhere, the mean being irrelevant. Fubini needs joint measurability of $(g,v)\mapsto\mathbf 1_E(g+\kappa b+c\cdot v)$, which F3 also supplies.
  - *Step 3.* The order of quantifiers is right: for a.e. $\omega$, every $|v|<v_0(\omega)$ works.
    - At a zero of $H_s$ in $A_r$, $r\ge r_4$: $|G|\le\eta_r/2$, so (β) gives $|\nabla G|>\eta_r$. Then $|\nabla H_s|\ge\eta_r/2$ and $|\partial_sH_s|\le\eta_r/4$.
    - On $\bar B_{r_4}$, compactness and (α) give the bounds.
    - The field $(-\partial_sH_s\nabla H_s/|\nabla H_s|^2,1)$ is smooth and bounded on the closed submanifold $\{H_s(x)=0\}\subset\mathbb R^m\times[0,1]$. So its time-$1$ flow exists and moves points by at most $1$. A homeomorphism with bounded displacement maps bounded components to bounded components, and unbounded to unbounded.
    - In (β), $\operatorname{Cov}(G,\nabla G)(x)\ge\frac12I$ for $|x|\ge r_0$, because the regression correction decays like $e^{-\min(|x|,|x-u|)^2/2}$ times a polynomial. The Borel–Cantelli sum $\sum_rr^{m-1}e^{-r^2/32}$ is finite.
  - *Step 4.* Fubini on $\Omega\times B_1$ requires the jointly measurable version of the Step 2 set (F3).
- **Lemma 7.3: VALID (R1).**
  - (i) is the near-$0$ argument of Lemma 4.4 with $\nabla\rho(0)=0$.
  - (ii) follows from Lemma 4.2 along a segment.
  - (iii): near $0$, $|\nabla H_s(x)|\ge\frac{\lambda_0}2|x|$ and $|\partial_sH_s|\le C\kappa|x|^2$, so the speed is at most $C\kappa\delta/\lambda_0$; also $H_s(0)=\pm\kappa\ne0$. The far region is Lemma 7.2(β).
  - As written, $r_4=\max(r_2(\kappa,u),r_3)$ depends on $\kappa$, while $\kappa_2$ is chosen after the compactness bound on $\delta\le|x|\le r_4$. This is circular only on its face: take $r_4:=\max(r_2(1,u),r_3)$ (legitimate, since $r_2$ was chosen for all $|\kappa'|\le|\kappa|$), then $\kappa_2\le1$ (R1).
- **Prop 7.4: VALID.**
  - Finitely many components of the regular zero set $Z(H^\pm)$ meet $\bar B_{r_1}$, and at most one of them is unbounded.
  - The path-connectedness argument for $C_1\cap\bar B_{r_1}$ is correct.
  - For $R\ge\max(R',R'')$ there is at most one c-component, and Lemma 7.3(ii) transfers this to $G$.
- **Remarks (1)–(2) of §7** are correct. For $m=2$ every component of planar BF is bounded a.s. ([Ale96], [BG17], recalled in [Sev23, §1]).

### 3.6 §8: local convergence — VALID
- **Lemma 8.1.**
  - On $\mathbf M$, $x\cdot y/n=1-|x-y|^2/(2n)$.
  - The expansion of $\exp_{p_0}$ is correct: $(1-\cos\sqrt z)/z$ and $\sin\sqrt z/\sqrt z$ are entire.
  - The rotation $R_u$ in $\operatorname{span}(e_0,\hat u)$ is the parallel transport along that great circle, so $\exp_q(w)=R_u\exp_{p_0}(w)$ in the transported frame.
- **Lemma 8.2.**
  - Tightness in $C^3$ follows from Sobolev bounds, and the finite-dimensional distributions converge.
  - In normal coordinates the Hessian at the centre is the Riemannian one.
  - $\sup_n\mathbb EW_n^2<\infty$, because the conditional Hessian entries have variance at most $3$.

### 3.7 §9: proof of Theorem A — VALID
- **9.1.**
  - The error bookkeeping is right: $|\mathcal E_n-4\mathcal E_\infty|$ is at most $4\mathbb E[W_n\mathbf 1_{\mathsf{Good}_n^c}]$, plus the convergent middle term, plus $4\cdot9\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$. In the limit this gives the constant $40$.
  - The Skorokhod step is sound: both displays are expectations of Borel functionals of the laws of $(g_n,h_n)$ and $(G,h)$ (Lemma 4.6; $W_n,W$ depend on the 2-jets). All almost-sure properties used on the new space are properties of the laws.
  - $\mathsf j_R$ and $\mathbf 1_{\mathsf{Good}_R}$ are locally constant on $\mathcal G_R\ni(G,h)$, so they eventually agree. Uniform integrability holds.
  - Prop 7.4 makes the error vanish as $k\to\infty$.
- **9.2.**
  - The $t$-majorant $D_u(t)$ is uniform in $n$ for fixed $u\ne0$. It comes from $|K\varpi_t|\le4(2\pi)^{-(m+1)}c^H_m(\det\Sigma^{(n)}_t)^{-1/2}$ and the [KV] eigenvalue bounds with $\sigma_2\ge\min(|u|^2/6,c_*)$, and is integrable in $t$.
  - The $u$-majorant is Cor 3.2, and $J_n\to1$.
- **9.3.** The exchange symmetry (§2) and the cube normalisation (§1) identify the limit with $\sigma^2$ of [McA26, Thm 2.3(1)] and of [BMM24, Thm 1.2]. BF satisfies Basic and CovDecay-Int.

### 3.8 Corollaries — VALID
- **A.1:** [BMM24, Thm 1.3] with $\int q>0$.
- **A.2:** a.s. the number of nodal domains equals $N+1$ on $\mathbb S^m$ (N094 sheet item (2)), so the variance is the same.
- **A.3:** follows from Prop C(a)–(b). $N=2N_{\mathbb{RP}^m}-N_{self}$, with $N_{self}$ deterministic in the stated cases, so $\operatorname{Var}N_{\mathbb{RP}^m}=\frac14\operatorname{Var}N$; and $\operatorname{vol}(\mathbb{RP}^m)=\frac12|\mathbb S^m|$. The limit statement for odd $n$ is along the odd subsequence (wording: F5).

### 3.9 Proposition C — VALID
- **(a)** Orbit counting. Correct.
- **(b)** Each step re-derived:
  - $(\nabla f)(-y)=(-1)^{n+1}\nabla f(y)$, and $d(-\mathrm{id})=-\mathrm{id}$. So $\nabla f$ descends for $n$ even and is reversed along self-antipodal components for $n$ odd.
  - A one-sided $D$ has a connected preimage; otherwise $\nabla f$ on one sheet descends.
  - $[D]\ne0\Leftrightarrow$ one-sided, via $a^2\ne0$ for $m\ge2$, push-off, and separation.
  - $\sum[D]=w_1(\mathcal O(n))^{PD}=n\,[\text{hyperplane}]$.
  - There is at most one one-sided component, since $a^2\ne0$.
  - For $m=2$, $n$ even: $D=C/\pm$ with connected preimage is a non-contractible loop, hence $[D]\ne0$, a contradiction.

  Hence $N_{self}=n\bmod2$ for $m=2$, and $N_{self}=1$ for odd $n$. Numerically, the parity $N\equiv n\pmod2$ on $\mathbb S^2$ held in every sample (§5).

  Independent check of $N_{self}=1$ for odd $n$, in every dimension. The graph of nodal domains and nodal components on $\mathbb S^m$ is a tree (Cor A.2). For odd $n$ the antipodal map is an involution of this tree that changes the sign of every domain, so it fixes no vertex. Hence it flips exactly one edge. It flips at least one: the centre of the tree is invariant and is not a vertex, so it is an edge. It flips at most one: if it flipped two edges $e=\{u,v\}$ and $e'$, with $e'$ closer to $v$ than to $u$, then $d(u,e')=d(v,e')+1$, while the involution preserves distances and swaps $u$ and $v$. The flipped edges are exactly the self-antipodal components.

  So $N(f_n)=2N_{\mathbb{RP}^m}(f_n)-1$ almost surely for odd $n$ and every $m\ge2$. The sheet's new item (5) says "For $m\ge3$ no such identity holds (two components with connected preimage in $\mathbb S^m$ occur with positive probability for every even $n\ge4$)". The example is right, and agrees with (c), but the identity does hold for odd $n$. The remark should be restricted to even $n$ (F5(h)).
- **(c)**
  - $Q_c$ restricted to $\mathbb S^m$ has critical values $1$ and $-c$.
  - $T_c\cong S^1\times S^{m-2}$ is connected for $m\ge3$ and self-antipodal.
  - On $T_1$, $Q_4=-3|x''|^2\ne0$. So $0$ is a regular value of $f_*$ and $N_{self}(f_*)=2$.
  - Openness: by an isotopy along the linear path, plus antipodal symmetry.
  - The Kostlan coefficients have a positive density.

  Numerically confirmed on a Hopf grid of $\mathbb S^3$ (§5). The neighbourhood is small for $Q_1Q_4$ but larger for $Q_{1/2}Q_2$ (R7). In pure Kostlan samples on $\mathbb S^3$ ($n=4,6,8$, 5100 samples) $N_{self}$ took only the values $0$ and $1$, with $N_{self}=1$ in 89%, 97% and 99.8% of samples. This is consistent with the constructor's expectation that $N_{self}=O(1)$; the positive probability of $N_{self}\ge2$ is not in doubt.

---

## 4. §11 (Theorem B): overclaim check

§11 is marked "[failed — not proved]" and says "We did not attempt a full proof". The claim ledger and the proposed sheet text claim nothing about a CLT. So **Theorem B is not overclaimed as a result**. The assessment, however, presents unproved statements as available or as reductions. These must be reworded (F4):

1. "*What is already available:* the block-variance asymptotics … This is easier than Theorem A, but not written out here." A statement that is not written cannot be listed as available. It should read: "expected to follow by the method of Theorem A (not written)".
2. **(B3)** "$\operatorname{Var}(N-\sum_QN_Q)\le Cn^{m/2}/r$ … so (B3) also reduces to (B1)–(B2)" is unsupported, and the rate is doubtful.
   - In the Euclidean model, [McA26, Prop 4.1] gives only $o(R^d)$ for bounded level-set functionals; the rate $O(ar^{-1}R^d)$ is for the Euler characteristic, which is exactly additive.
   - Quantitative additivity [McA26, §4.3] needs arm-decay hypotheses. At the planar nodal level, which is critical ($\ell=\ell_c=0$), ArmDecay-Crit gives only $O(R^{-\epsilon})$ relative error, not $O(1/r)$. For $m\ge3$, McAuley records ArmDecay-NonCrit only for $|\ell|>\ell_c$, which excludes $\ell=0$ (since $\ell_c>0$ for BF in $d\ge3$, [DRRV23]).
   - The difference $N-\sum_QN_Q$ (components meeting $\bigcup\partial Q$) is not a local functional. Its control needs truncated arm-event bounds under the Palm measures, not only the stratified pivotal formula (B1)–(B2).
3. **(B4)** "Newman's argument … as in [McA26, §4]": it is [McA26, §5.3] (v2).
4. "The obstruction is technical (stratified discriminants), not conceptual" is an opinion and should be marked as such. Given item 2, "Smallest missing lemma (B1)" (§11 heading, claim ledger, status line) should become "a first missing lemma (B1)".

Items 2 and 4 matter for the sheet: its "What remains" must not suggest that a CLT is one lemma away. The text in §9 does not.

---

## 5. Numerics (evidence only)

All scripts are in `code_audit_A/`. Each prints JSON and was run single-threaded under `nice -n 10`.

**Validation** (`sanity_tests.py` → `sanity_tests.json`):
- The Kostlan $\mathbb S^2$ sampler has $\operatorname{Var}f\approx1$ (mean absolute deviation $0.055$ over 400 samples) and covariance $0.878$ against the exact $0.912$ at one test pair.
- Small degrees give the parity pattern $N\in\{1\},\{0,2\},\{1,3\},\{0,2,4,6\},\{1,3,5,7\}$ for $n=1,\dots,5$.
- The BF circulant embedding has minimum eigenvalue $-1.3\cdot10^{-13}$ and covariance $0.603$ against the exact $0.607$ at distance $1$.
- Nodal counting in a box returns $2$ for two ovals and $2$ for an annulus.

**Method.**
- *BF on $\mathbb R^2$* (`bf_variance.py`): circulant embedding on a periodic torus with a margin of $8$ correlation lengths around the box. The script counts nodal components contained in the open box, using the bijection with nodal domains that do not touch the box boundary. Sign clusters use 4-connectivity, plus the checkerboard diagonal decided by the bilinear saddle value.
- *Kostlan on $\mathbb S^2$* (`kostlan_s2_variance.py`): exact sampling through $f=\sum_c\sqrt{\binom nc}\cos^c\theta\sin^{n-c}\theta\,S_c(\varphi)$ on a latitude–longitude grid with step $h$ in the scale $n^{-1/2}$, with pole nodes. $N=\#\text{domains}-1$.

**Planar BF**, grid step $0.1$ (correlation length $1$):

| side $L$ | samples | $\operatorname{Var}/L^2$ | s.e. | mean$/L^2$ |
|---|---|---|---|---|
| 16 | 4000 | 0.01054 | 0.00025 | 0.01164 |
| 32 | 4000 | 0.01262 | 0.00028 | 0.01410 |
| 48 | 4000 | 0.01356 | 0.00031 | 0.01511 |
| 64 | 4000 | 0.01357 | 0.00030 | 0.01553 |
| 96 | 2000 | 0.01437 | 0.00046 | 0.01604 |
| 128 | 2000 | 0.01463 | 0.00047 | 0.01631 |

**Extrapolation** (`fit_bf.py` → `fit_bf.json`). The box loses components near its boundary, so $\operatorname{Var}/L^2$ increases like $a-b/L$. Weighted fits give (statistical errors only):

| sides used | $\sigma^2_{BF}(2)\approx a$ | $8\pi a$ | $\chi^2$/dof |
|---|---|---|---|
| 16–128 | $0.01491\pm0.00024$ | $0.375\pm0.006$ | 1.4/4 |
| 32–128 | $0.01505\pm0.00040$ | $0.378\pm0.010$ | 1.2/3 |
| 48–128 | $0.01510\pm0.00062$ | $0.380\pm0.016$ | 1.2/2 |

**Grid sensitivity** (step $0.05$ against step $0.1$, same side):

| side | $\operatorname{Var}/L^2$ at step 0.05 | at step 0.1 | ratio | ratio of means |
|---|---|---|---|---|
| 32 | $0.01313\pm0.00039$ | $0.01262\pm0.00028$ | $1.04\pm0.04$ | 1.001 |
| 64 | $0.01351\pm0.00041$ | $0.01357\pm0.00030$ | $0.996\pm0.037$ | 1.002 |

Combined, the ratio is $1.02\pm0.03$: no grid effect on the BF variance is resolved at step $0.1$.

**Kostlan on $\mathbb S^2$**:

| $n$ | step | samples | $\operatorname{Var}N/n$ | s.e. | $\mathbb EN/n$ | parity violations |
|---|---|---|---|---|---|---|
| 25 | 0.1 | 4000 | 0.349 | 0.008 | 0.275 | 0 |
| 50 | 0.1 | 4000 | 0.354 | 0.008 | 0.260 | 0 |
| 100 | 0.1 | 4000 | 0.387 | 0.009 | 0.2385 | 0 |
| 200 | 0.1 | 4000 | 0.385 | 0.009 | 0.2278 | 0 |
| 100 | 0.05 | 2000 | 0.408 | 0.013 | 0.2414 | 0 |
| 200 | 0.05 | 2000 | 0.401 | 0.012 | 0.2273 | 0 |

**Reading.** Theorem A predicts $\operatorname{Var}N/n\to8\pi\sigma^2_{BF}(2)$.
- *BF side.* $8\pi\sigma^2_{BF}(2)\approx0.375\pm0.006$ (statistical); fits that drop the small boxes give $0.378$–$0.380$. With the grid factor $1.02\pm0.03$, this is $0.38\pm0.02$ in all.
- *Kostlan side.* $0.385$–$0.387$ at step $0.1$ and $0.401$–$0.408$ at step $0.05$, for $n=100$–$200$. The plateau in $n$ (from $n=100$ to $200$) is flat within errors.
- *Comparison at step $0.1$.* Kostlan gives $0.386\pm0.006$ and BF $0.375\pm0.006$: a gap of $1.3$ standard errors.
- *Comparison at step $0.05$.* Kostlan gives $0.404\pm0.009$ and the grid-corrected BF value is $0.383\pm0.013$: a gap of $1.4$ standard errors.
- *Conclusion.* The agreement is to within 3–6%, which is the accuracy of these finite-$n$, finite-box and finite-grid estimates. A factor-$2$ error (predicting about $0.19$ or $0.75$) is excluded.
- The step-$0.1$ values match the sheet's $0.35$–$0.40$; the step-$0.05$ values are slightly above it. The constructor's §9.4 predicted $\sigma^2_{BF}(2)\approx0.014$–$0.016$ from the sheet's values; the BF Monte Carlo is now an independent check (R6).
- The means are consistent too: $\mathbb EN/(4\pi n)$ decreases to about $0.018$ at $n=200$, while the box-corrected BF density is about $0.017$.

**Prop C(c) on $\mathbb S^3$** (`clifford_s3.py`, `clifford_s3_deeper.py`):
- *Grid.* Hopf coordinates with $28\times72\times72$ nodes; the antipodal map is an exact index shift. Clusters use $(6,26)$ digital topology; $N$ is the number of adjacent domain pairs, and the domain graph is checked to be a tree.
- *The example.* $f_*=Q_1Q_4|x|^{n-4}$ has $N=2$ and $N_{self}=2$ for $n=4,6$, at three random rotations each.
- *Perturbations of $f_*$.* With a perturbation $\varepsilon\cdot$(Kostlan field) added to $f_*/\max|f_*|$, at random rotations and with 20 trials per entry, $N_{self}\ge2$ survives:
  - in 100% of trials at $\varepsilon=0.005$ and $0.01$ (both $n=4$ and $n=6$);
  - in 95% / 90% at $\varepsilon=0.02$ ($n=4$ / $6$);
  - in 5% / 0% at $\varepsilon=0.05$;
  - never for $\varepsilon\ge0.1$.
- *A deeper example.* $Q_{1/2}Q_2|x|^{n-4}$ has normalised middle-domain extremum $-0.125$, against $-0.056$ for $Q_1Q_4$. It survives in 100% of trials at $\varepsilon=0.02$ and in 65% at $\varepsilon=0.05$ (both $n=4$ and $n=6$), and never at $\varepsilon\ge0.1$.
- *Pure Kostlan.* $N_{self}\in\{0,1\}$ in all 5100 samples (§3.9). The domain graph was a tree in every sample, consistent with Cor A.2 (#domains $=N+1$).

---

## 6. Literature and novelty

**Verdict: NEW AS FAR AS WE CAN TELL** (agreeing with constructor §12). I found no statement of $\lim n^{-m/2}\operatorname{Var}N(f_n)$, and no asymptotic (rather than order-of-magnitude) variance formula for the number of nodal components of Kostlan's ensemble, in any dimension. The result is the expected transfer of the Euclidean theory. McAuley explicitly anticipated limit theorems on manifolds [McA26, §2.5], via [BMR20]; this must be credited (the sheet's credit list already quotes it). The route differs: it uses the finite-dimensional identity of [KV] instead of [BMR20]. What is new is the execution:
- the localisation of the sphere jump, with its antipodal factor $2$;
- the transfer of Severo's uniqueness theorem to the Palm BF fields;
- the identification with McAuley's formula.

**Closest works found (abstracts or sources read):**
- [BMM24], [BMM25], [McA26]: Euclidean stationary fields only.
- arXiv:2610.37240: CLTs for the unbounded excursion component, Euclidean.
- The AAP 2026 functional CLT for topological functionals of Gaussian critical points: Euclidean.
- arXiv:2610.04452: lattice model.
- arXiv:2512.17076: chaos-level cancellations for uniform random waves, including Betti numbers; not variance asymptotics of component counts of Kostlan.
- arXiv:2606.15630: excursion volume fluctuations, a local functional.
- arXiv:2607.09946: nodal volume variance, local.
- arXiv:2603.04588: common zeros, local.
- arXiv:2604.18350 [KB26]: Kostlan curves, expectations only.

The constructor's other identifiers were all found by title in these searches, and the titles agree with its §12 descriptions: [Dal15], [AADL17], [AADL18] (two papers), [AL19], [AGLS25], [ADD26], arXiv:2611.09459, [McA24], [MM25] and [MW24]. The searches also returned arXiv:1608.05658, on the variance of the volume of random real algebraic submanifolds, another local functional.

**Searches done (Dec 21, 2026).**
- *arXiv API, batch 1 (18 queries):*
  - abs:Kostlan AND abs:variance; abs:Kostlan AND abs:components; abs:Kostlan AND abs:"central limit";
  - abs:"nodal components" AND abs:variance; abs:"number of connected components" AND abs:variance AND abs:Gaussian; abs:"connected components" AND abs:"central limit" AND abs:Gaussian;
  - abs:"random real algebraic" AND abs:variance; abs:"Bargmann-Fock" AND abs:variance; abs:"Bargmann-Fock" AND abs:"central limit";
  - abs:excursion AND abs:manifold AND abs:"central limit"; abs:"nodal domains" AND abs:variance AND abs:sphere; abs:"Betti numbers" AND abs:variance AND abs:random AND abs:algebraic;
  - au:McAuley_M; au:Muirhead_S (both malformed; redone in batch 2); abs:"quasi-association" AND abs:Gaussian;
  - abs:"real algebraic hypersurfaces" AND abs:"number of components"; abs:"spherical harmonics" AND abs:"nodal domains" AND abs:variance; abs:"random polynomials" AND abs:nodal AND abs:variance AND abs:components.
- *arXiv API, batch 2 (16 queries):*
  - au:McAuley AND cat:math.PR; au:Muirhead AND cat:math.PR; au:Beliaev AND cat:math.PR; au:Wigman AND cat:math.PR;
  - au:Letendre; au:Ancona AND cat:math.PR; au:Stecconi; au:Lerario AND cat:math.PR; au:Vanneuville; au:Rivera AND cat:math.PR;
  - abs:Kostlan (all, by date); abs:"component count" AND abs:Gaussian; abs:"nodal set" AND abs:"Betti numbers" AND abs:variance;
  - abs:nodal AND abs:components AND abs:sphere AND abs:variance; abs:"excursion set components" AND abs:variance; abs:Kostlan AND abs:"Bargmann-Fock".
- *OpenAlex citing works:* of [BMM24] (18 works), [McA26] (2) and [BMM25] (5); every title was checked.
- *Web searches (4):*
  - Kostlan variance / Bargmann–Fock limit, 2026;
  - CLT for nodal components of Kostlan, 2026;
  - published numerical estimates of the BF component variance (none found);
  - limit theorems on manifolds with stationary local limits, 2026.
- *Crossref:* journal data for [BMM24], [BMM25], [Sev23].

---

## 7. Required fixes

**F1 (Lemma 6.1(iii)).** Replace "Almost surely: … (iii) for every $r\in(0,\pi\sqrt n/2)\setminus Z_n$, …" by:
"(iii) for each fixed $r\in(0,\pi\sqrt n/2)$, almost surely $Z(f_{X^c})\pitchfork\partial B(p_0,r)$ and $Z(f_{X^{t,c}})\pitchfork\partial B(q,r)$; in particular, almost surely this holds simultaneously for all $r\in\{r_1\}\cup\{R_k\}$."
The proof is unchanged. The uniform statement is false with positive probability (§3.4).

**F2 (§7, measurability).** Choose one of:
- (a) Replace the cubes $\Lambda_s$ by the balls $\bar B_s$ throughout the preamble. Define $\mathcal O$ by "$0$ is a regular value of $\psi$ and of $\psi|_{\partial B_s}$ for all $s\in\mathbb N$". Local constancy of $K_{s,r,r'}$ then follows from [KV, Lemma 3.5′.E] on the three pieces $\bar B_s$, $\bar B_r\setminus B_s$ and $\bar B_{r'}\setminus B_r$, plus the trivial fibrations on the spheres, glued by Lemma 4.0; this is exactly Lemma 4.2's argument. Lemma 7.2, Step 2 ("$\in\mathcal O$ a.s.") then uses Bulinskaya on spheres, as in Lemma 6.2.
- (b) Keep the cubes and cite an Ehresmann/Thom first-isotopy lemma for proper maps that are submersions on every corner stratum.

**F3 (Lemma 7.2, Steps 1, 2 and 4).** Add before Step 1:
"$E\subset\mathcal O$ is Borel in $C^1(\mathbb R^m)$. The inclusion $C^1(\mathbb R^m)\hookrightarrow C(\mathbb R^m)$ is continuous and injective, so by Lusin–Souslin $E$ is Borel in $C(\mathbb R^m)$. The Borel $\sigma$-algebra of $C(\mathbb R^m)$ is the trace of the product $\sigma$-algebra of $\mathbb R^{\mathbb R^m}$, so $E=\mathbf E\cap C(\mathbb R^m)$ with $\mathbf E$ product-measurable. Since $F$ and $F+\kappa b$ have continuous paths, $\mathbb P(F+\kappa b\in E)=\mathbb P(F+\kappa b\in\mathbf E)$, and [Sev23, Lemma 2.4] applies to $\mathbf E$. The map $(g,v)\mapsto g+\kappa b+c\cdot v$ is continuous from $C^1\times\mathbb R^{2m+2}$ to $C^1$. Hence $\{(\omega,v):G(\omega)+\kappa b+c\cdot v\in E\}$ is jointly measurable, which justifies the Fubini steps 2 and 4."

**F4 (§11 wording; no mathematical claim is withdrawn, because none is made).**
1. "What is already available: the block-variance asymptotics …" becomes "Expected to follow by the method of Theorem A (not written): the block-variance asymptotics …".
2. In (B3), delete "$\le Cn^{m/2}/r$" and "so (B3) also reduces to (B1)–(B2)". Say instead that (B3) needs, besides (B1)–(B2), truncated arm-event bounds under the Palm measures, as in [McA26, §4.3]. Say also that at the nodal level McAuley's quantitative additivity gives at best $O(R^{-\epsilon})$ relative error in $d=2$ (critical) and is not known to apply for $d\ge3$.
3. "[McA26, §4]" for Newman's argument becomes "[McA26, §5.3]".
4. Mark "The obstruction is technical …, not conceptual" as the constructor's opinion. Replace "Smallest missing lemma (B1)" by "A first missing lemma (B1)", in the §11 heading, the claim ledger and the status line.

**F5 (proposed sheet text, constructor §13).**
- (a) Items (4) and (5) on the N094 sheet are now the trigonometric lower bound and the real algebraic manifolds (sheet md5 393856b3d3dbf84c4c8048aac497d649, 350 lines, as of 07:33 PT). Use the next free label, currently **(6)**.
- (b) Write "along odd $n$" for the $\mathbb{RP}^m$ limit when $m\ge3$; a limit "for odd $n$" is ambiguous.
- (c) Credit McAuley's anticipation [McA26, §2.5] in the novelty sentence.
- (d) Write "[McA26, Theorem 2.3] (arXiv v2 numbering)", since v1 numbers it Theorem 2.5.
- (e) The [Sev23] bibitem is IMRN 2024, no. 11, 9002–9009.
- (f) Add a "Proof in brief" bullet and a "Novelty and credit" bullet, following the sheet's format.
- (g) Update the header summary line, the section status line, "What remains" and the audit-record line.
- (h) Consistency with the new item (5):
  - restrict its remark "For $m\ge3$ no such identity holds" to even $n$, since Prop C(b) gives $N(f_n)=2N_n-1$ for odd $n$ in every dimension (§3.9);
  - in "What remains", narrow the bullet on real algebraic manifolds accordingly: the limit for Kostlan's $\mathbb{RP}^m$ follows from (6) when $m=2$, and along odd $n$ when $m\ge3$.

Text in §9.

---

## 8. Optional remarks

- **R1 (Lemma 7.3).** Fix $r_4:=\max(r_2(1,u),r_3)$, independent of $\kappa$, before choosing $\kappa_2\le1$.
- **R2 (Lemma 5.3).** "Take $x=0$": for general $x$, choose $\Lambda_L\supset x+\bar B_{R+1}$. Only $x\in\{0,u\}$ is used.
- **R3.** By K-F2, $Z_n=\emptyset$ for $n\ge3$. So the avoidance set $\mathcal Z$ in §4 and the $\Sigma_\rho$ step of Lemma 6.1(i)(b) can be dropped. Keeping them is harmless.
- **R4 (Lemma 6.1(i)(b)).** The bullet "near $\pm p_0$" is implied by the compact cover of $\mathbf M\setminus\{\pm p_0\}$.
- **R5 (§2.1).** $c(\xi_0+\kappa Y(p_0))=\kappa+o(\kappa)$ is a consequence of [KV, Lemma 3.1(b)], not a statement of it.
- **R6 (§9.4).** "No BF simulation was run": the audit's BF Monte Carlo (§5) now gives an independent check. The sheet may quote it (§9).
- **R7 (Prop C(c)).** $Q_1Q_4$ is numerically fragile: its middle domain has normalised depth $0.056$. $Q_{1/2}Q_2$ (depth $0.125$) is more robust. The proof is unaffected.
- **R8 (references).** [BMM24] is Ann. Probab. 52 (2024), no. 3, 882–922 (Crossref); the sheet's bibitem could carry the volume and pages.

---

## 9. Sheet text I would accept

These are edits to `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`. They apply once the coordinator's audit record for this target is complete; the blind reconstruction is the coordinator's business. Line numbers refer to the sheet as of 07:33 PT on Dec 21, 2026 (md5 393856b3d3dbf84c4c8048aac497d649, 350 lines), which already contains items (4) and (5). The sheet writes `\R P^m` and calls $N_n$ the number of components in $\mathbb{RP}^m$; the text below follows it.

**(i) New item, inside the `quote` of "Our progress".** Insert after the remark that follows item (5), which ends "(1) and (5) are proved independently." (line 160, also after the edit (ii)), and before `\end{quote}` (line 161), so that the labels stay in order.

```latex
\smallskip
\noindent For Kostlan's ensemble $f_n$ on $\mathbb S^m$, $m\ge2$, the normalised variance in (1) converges:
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

**(ii) Consistency edit of the remark after item (5)** (lines 158–160, F5(h)). Replace "For $m\ge3$ no such identity holds (two components with connected preimage in $\mathbb S^m$ occur with positive probability for every even $n\ge4$), and (1) and (5) are proved independently." by:

```latex
For $m\ge3$ the same identity holds for odd $n$ (see (6)), but not for even $n\ge4$: two components with connected preimage in
$\mathbb S^m$ then occur with positive probability. For $m\ge3$, (1) and (5) are proved independently.
```

**(iii) "Proof in brief".** Add as the last bullet, after the bullet on real algebraic manifolds and before `\end{itemize}` (line 231):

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
homology computation in $\R P^m$ shows that the number of self-antipodal components is $n\bmod2$ if $m=2$ and $1$ if $n$ is odd.
```

**(iv) "Novelty and credit".** Add as the last bullet, after the bullet "Item (5): …" and before `\end{itemize}` (line 282):

```latex
\item Item (6): we found no asymptotic formula for the variance of the number of nodal components of Kostlan's ensemble, in any
dimension, in the literature (searches of Dec.~21, 2026); the Euclidean results \cite{BMM24,BMM25,McA26} concern stationary fields on
$\R^m$. McAuley \cite[\S2.5]{McA26} anticipated limit theorems on manifolds through the covariance formula of \cite{BMR20} (see
above); we use instead the finite-dimensional identity behind (1). New are the localisation of the jumps on the sphere, with the
antipodal factor $2$, and the transfer of Severo's uniqueness theorem to the conditioned Bargmann--Fock field. Through the identity
$N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$, (6) also gives the first limit of $d^{-m/2}\operatorname{Var}N_d$ on a real projective
manifold that we know of (Kostlan's hypersurfaces of $\R P^m$; along odd $n$ if $m\ge3$).
```

**(v) "What remains".**
- Replace the first bullet (lines 286–287) by:

```latex
\item A central limit theorem for Kostlan's ensemble, with the normalisation $n^{m/4}$ that (6) shows to be the right one; effective
constants in (1)(b).
```

- Replace the bullet on real algebraic manifolds (lines 292–294) by:

```latex
\item For real algebraic manifolds: the existence of $\lim_d d^{-m/2}\operatorname{Var}N_d$ and a central limit theorem; effective
constants. For Kostlan's hypersurfaces of $\R P^m$ the limit follows from (6) when $m=2$, and along odd $d$ when $m\ge3$; along even
$d$ it would follow if the number of components of $Z(f_d)\subset\mathbb S^m$ invariant under $x\mapsto-x$ had variance $o(d^{m/2})$.
```

  This replaces "for $m\ge3$, an exact relation between $\operatorname{Var}N(f_n)$ on $\mathbb S^m$ and $\operatorname{Var}N_n$ on $\R P^m$ for Kostlan's ensemble", which (6) settles for odd $n$. The conditional statement for even $d$ is Cauchy–Schwarz applied to $\operatorname{Var}N(f_d)=4\operatorname{Var}N_d-4\operatorname{Cov}(N_d,N_{self})+\operatorname{Var}N_{self}$, with $\operatorname{Var}N_d=O(d^{m/2})$ by (5).

**(vi) Numerics (optional).** Append to the numerics paragraph (lines 297–301):

```latex
For the Bargmann--Fock field on $\R^2$, Monte Carlo in boxes of side up to $128$ gives $\sigma^2_{BF}(2)\approx0.0145$--$0.016$, so
$2|\mathbb S^2|\sigma^2_{BF}(2)=8\pi\sigma^2_{BF}(2)\approx0.36$--$0.40$, consistent with the values of $\operatorname{Var}N/n$ on
$\mathbb S^2$ above.
```

**(vii) Audit records.** In line 311, replace the final "." by ";" and add the line

```latex
\item item (6): \texttt{targets/kostlan-variance-limit/AUDIT.md}.
```

**(viii) Status lines.**
- In the header "Our progress" (lines 37–39), replace "$c_mn^{m/2}\le\operatorname{Var}N(f_n)\le C_m n^{m/2}$ for all $m\ge2$ and large $n$, so $\operatorname{Var}N(f_n)\asymp L^m$, the natural guess up to constants" (the source breaks the line after "natural") by "$\operatorname{Var}N(f_n)\sim2|\mathbb S^m|\sigma^2_{BF}(m)\,n^{m/2}$ for all $m\ge2$, with $\sigma^2_{BF}(m)>0$ the Bargmann--Fock constant, which confirms the natural guess $\operatorname{Var}N\asymp L^m$ with an asymptotic formula".
- In the section status line (lines 107–108), replace "(the order of the variance for Kostlan's ensemble and on every real projective manifold; …)" by "(the order and an asymptotic formula of the variance for Kostlan's ensemble, and its order on every real projective manifold; …)".
- The literature status stays PARTIALLY SOLVED: the problem concerns all tame ensembles, and spherical harmonics and trigonometric polynomials remain open. The disclosure sentence stays as it is.

**(ix) Bibliography.** Add:

```latex
\bibitem{Sev23} F.~Severo, \emph{Uniqueness of unbounded component for level sets of smooth Gaussian fields}, Int.\ Math.\ Res.\ Not.\
IMRN \textbf{2024}, no.~11, 9002--9009; arXiv:2208.04340.
```

Optionally, complete [BMM24] to "Ann. Probab. **52** (2024), no. 3, 882--922" (R8).

---

## Progress log (PT, from `TZ=America/Los_Angeles date`)
- 06:52 — started; read ROLES.md, constructor_A.md, `targets/kostlan-variance/` (constructor, AUDIT.md), `targets/kostlan-variance-lower/AUDIT.md`, the N094 and N096 sheets; arXiv sources of BMM24, McAuley 2601.04002 and Severo 2208.04340 fetched to /tmp.
- 07:08 — citations checked (including McAuley v1 numbering and arXiv version histories); factor $2|\mathbb S^m|$ recomputed; first line-by-line pass of §§3–10; verdict table saved.
- 07:26 — numerics: BF sides 16–96, Kostlan $\mathbb S^2$, $\mathbb S^3$ Prop C(c) runs done; literature searches done; journal data checked (Crossref); full write-up of §§3–9.
- 07:46 — BF side 128 and the step-$0.05$ runs (BF sides 32 and 64; Kostlan $n=100$, $200$) done; extrapolation fits (`fit_bf.json`); constructor_A.md re-checked unchanged. The N094 sheet gained items (4) and (5) during the audit (md5 393856b3…, 350 lines): the label is now (6), §9 was rewritten for that sheet, and a consistency edit of the item-(5) remark was added (F5(h), §3.9).

---

## Confirmation of version 2 (08:18 PT)

**Object.** `constructor_A.md` version 2: md5 `c2660cdbc0559f4609b5d50d929d9036`, 809 lines, commit 0e3a5a2e, re-checked unchanged before writing. Version 1 (md5 `1d47310c84c5f0ef27ff705b5cb6e9a4`, commit a74c0575) was extracted with `git show` for the comparison. I read the "Version 2 changes" table, mapped every hunk of the version 1 → version 2 diff to its rows (no hunk falls outside the listed locations), and re-read every changed passage in context. The text above this section is unchanged; its md5 is the `622287a2…` cited in v2 §15, so v2's "audit §k" references stay valid. New evidence in `code_audit_A/`: `check_v2.py` → `check_v2.json` (points 4 and 6) and `zn_empty_check.py` → `zn_empty_check.json` (point 5).

**Verdict: CONFIRMED WITH REMARKS.** F1–F5 (with F5(h)) and R1–R8 are applied correctly. No statement other than Lemma 6.1 changed, and Lemma 6.1 changed exactly as F1 required. Sheet item (6) is unaffected. Remarks C1 and C2 at the end are editorial and optional; no new version is needed.

**1. F1, Lemma 6.1(iii): VALID.**
- (iii) now holds almost surely for each fixed $r\in(0,\pi\sqrt n/2)$, hence simultaneously for any countable set of such radii.
- The proof applies Bulinskaya on the fixed $(m-1)$-sphere to $(f,\nabla_{tan}f)$, whose law is non-degenerate because $S(p_0,q')$ is invertible. The parenthesis covers every $r\notin Z_n$ without §2.1.
- The rank count also holds at $q'=q$. $U_{X^t}(q)=tU_X(q)+\bar tU_{\tilde X}(q)$ is an observation with independent non-degenerate noise, so conditioning on it does not lower the rank of the conditional covariance of $U_X(q')$ given $U_X(p_0)$.
- (iii) is used only in §9.1, through Lemma 5.2. Its hypothesis is transversality at $r_1$ and at one fixed $R=R_k$, with $n$ large enough that $R+1<\pi\sqrt n/2$ (v2 line 486). Nothing needs all $r$ at once.
- The Remark (F1) states the counterexample of §3.4 above correctly.

**2. F2, §7 preamble with balls: VALID; the corner and boundary bookkeeping is right.**
- $\mathcal O\subset C^3(\mathbb R^m)$ is a $G_\delta$ set. The listed fields lie in it a.s., by Bulinskaya as in Lemma 6.2 and, for $G\pm\kappa\rho$, by Lemma 7.3(i).
- The pieces $\bar B_s$, $\bar B_r\setminus B_s$ and $\bar B_{r'}\setminus B_r$ are compact manifolds whose boundary components $\partial B_s,\partial B_r,\partial B_{r'}$ are pairwise disjoint, so no corners occur.
- Along the linear $C^3$ path, $0$ stays a regular value on $\bar B_{r'}$ and on the three spheres, since both conditions are open in $C^1$ on compacts. On each piece the zero sets therefore form a proper $C^3$ family with $\pi$ and $\pi|_\partial$ submersions. [KV, Lemma 3.5′.E] gives a flow preserving each boundary sphere separately, and on the spheres the zero sets fibre trivially.
- Each sphere bounds only its two neighbouring pieces ($\partial B_{r'}$ only one), and $\bar B_s\cap(\bar B_{r'}\setminus B_r)=\emptyset$. Lemma 4.0 therefore applies to $Z\cap\bar B_r$ (two pieces) and to $Z\cap\bar B_{r'}$ (three pieces). It determines the components, the inclusions, and which components meet $\bar B_s$ and $\partial B_r$.
- The three limits are correct. In $r'$ the limit is monotone and holds because paths are compact. In $r$ the sequence is eventually constant, because only finitely many components meet $\bar B_s$. In $s$ it is monotone. So $N_\infty$ is Borel on $\mathcal O$.
- Cubes remain in §7 only in Lemma 7.1 and its use for (β) in Lemma 7.2, which are probability estimates with no topology.

**3. F3 on $C^3$: consistent with the path regularity of the fields.**
- $C^3(\mathbb R^m)$ is Polish and $E$ is Borel in it (point 2). Lusin–Souslin through the continuous injection $C^3\hookrightarrow C$, the trace of the product $\sigma$-algebra on $C(\mathbb R^m)$, and continuity of paths give $\mathbb P(F\in E)=\mathbb P(F\in\mathbf E)$, and likewise for $F+\kappa b$. [Sev23, Lemma 2.4] then applies to $\mathbf E$.
- Every field entering §7 has $C^\infty$ paths a.s.: $F$; $G=F-c\cdot V$ with $c\in C^\infty$ (Lemma 6.2); and the shifts $\kappa b$, $\kappa b_u$, $c\cdot v$ and $\kappa\rho$ with $\rho\in C^\infty_c(B_{1/4})$. So each is a random element of $C^3(\mathbb R^m)$.
- $(g,v)\mapsto g+\kappa b+c\cdot v$ is continuous from $C^3\times\mathbb R^{2m+2}$ to $C^3$. This gives the joint measurability for steps 2 and 4 of Lemma 7.2, also with $\mathcal O\setminus E$.
- $C^3$ is the better class. The linear paths of point 2 are then $C^3$ families and the Ehresmann field is $C^2$, as Lemma 4.2 needs. On $C^1$, as in §§3.5 and 7 above, local constancy would have needed an extra smoothing step.

**4. F4 and F5: applied.**
- §11. Only the interior part of the pivotal formula is called available. The block-variance asymptotics are "Expected to follow by the method of Theorem A (not written)". (B3) is rewritten: the boundary count is non-local, arm-event bounds as in [McA26, §4.3] are needed, and there is a $d\ge3$ caveat citing [DRRV23]. (B4) cites [McA26, §5.3], and the CLT assessment is marked as the constructor's opinion. No "smallest missing lemma" claim remains.
- Citations. McA26 numbers are labelled arXiv v2 throughout. [Sev23] is cited as Lemma 2.4 and Cor. 1.2. BMM24 has its volume, issue, pages and DOI (R8), and [DRRV23] is listed. §12 credits McAuley's anticipation of limit theorems on manifolds ([McA26, §2.5]).
- §13. The five quoted blocks (a)–(e) are byte-identical to lines 163–173, 157–161, 244–256, 308–314 and 317–328 of the sheet at a41c495f (`check_v2.json`: 5 blocks, all identical). That sheet has md5 `5ead493f7cd7ae85c941d5c71d9a2397` and 389 lines, the same as the current working tree.
- I also compared the recorded sheet with my §9 proposals:
  - item (6) differs from (i) only in the spelling "normalized";
  - the item-(5) remark is reworded with the content of (ii);
  - the bullet of (iii) is followed by a sentence on the blind reconstruction;
  - (iv) and the first bullet of (v) differ only in the spellings "localization" and "normalization";
  - the numerics paragraph contains the sentence of (vi), reflowed;
  - the audit-record line (vii) and the Sev23 bibitem (ix) are identical;
  - the BMM24 bibitem is completed (R8);
  - the header and status lines (viii) state the asymptotic formula.

**5. R1–R8 and §2.1: applied; the proof that $Z_n=\emptyset$ is correct.**
- R1–R8 are each applied as recommended:
  - R1 (Lemma 7.3): $r_4$ is fixed before $\kappa_2\le1$, and $r_2(1,u)$ serves all $|\kappa'|\le1$;
  - R2: Lemma 5.3 for general $x$;
  - R3: §§2.1, 4 and 6;
  - R4: the bullet "near $\pm p_0$" is removed;
  - R5 (§2.1): the consequence of Lemma 3.1(b), with $\nabla c=Y(p(\xi))$ derived correctly;
  - R6: §9.4;
  - R7: §10, $Q_{1/2}Q_2$;
  - R8: the BMM24 citation.
- §2.1. Two distinct points of $\mathbb{RP}^m$ lie in one affine chart, and after an affine change they are $0$ and $e_1$. The cubic family with $2(m+1)$ parameters has a block-triangular jet map with determinant $\det\begin{pmatrix}1&1\\2&3\end{pmatrix}=1$. Homogenising with the chart coordinate (degree $3\le n$) and the radial projection give a triangular isomorphism onto the spherical 1-jets. The Kostlan law has full support on forms of degree $n$. Hence $(U_X(p),U_X(q))$ is non-degenerate, and $S=I-B^TB$ is invertible (Schur complement).
- Numerical cross-check (`zn_empty_check.json`, evidence only). The jet determinant is $1$ for $m=2,\dots,6$. For $m\in\{2,3,4\}$ and $n\in\{3,4,5,6,8,12\}$, $\lambda_{min}(S)>0$ at all 4000 grid angles in $[0.02,\pi-0.02]$. There is no interior dip: on $[0.1,\pi-0.1]$ the minimum, at least $2.6\cdot10^{-7}$, is attained at the end points, and $\lambda_{min}(S)$ decays like $\theta^6$ and $(\pi-\theta)^6$ towards $0$ and $\pi$.

**6. Statements and sheet item (6): unchanged.**
- `check_v2.json`: both versions have the same 26 labelled statements, and only Lemma 6.1 differs. In (i)–(ii) the quantifier moved into each item with the same content; (iii) changed as F1 required, and the new form is weaker and suffices.
- Outside the statements, every hunk is a citation form, one of F1–F5 or R1–R8, or new text listed in the table.
- Theorem A, Corollaries A.1–A.3, Proposition C and Theorem B are word-for-word as in version 1, and the sheet has not changed since a41c495f. So N094 item (6) is unaffected: the limit $2|\mathbb S^m|\sigma^2_{BF}(m)$ for every $m\ge2$, the same limit for nodal domains, the $\mathbb{RP}^m$ statement for $m=2$ or odd $n$, and the corrected item-(5) remark.

**Remarks (editorial, optional).**
- **C1 (§10, second proof of $N_{self}=1$).** "Such an involution flips exactly one edge" is stated with a pointer to §3.9 above, where the two-line reason is given: the centre of the tree is invariant and is not a vertex, so it is a flipped edge, and two flipped edges would contradict distance preservation. Copying that reason would make the file self-contained. Nothing depends on it, since the homology proof of Proposition C(b) stands alone.
- **C2 (Lemma 6.1(iii), last clause).** "Simultaneously for all $r\in\{r_1\}\cup\{R_k\}$" tacitly means the radii below $\pi\sqrt n/2$, since (iii) is stated only for those. §9.1 fixes $R=R_k$ and takes $n$ with $R+1<\pi\sqrt n/2$, so the use is correct as written.
