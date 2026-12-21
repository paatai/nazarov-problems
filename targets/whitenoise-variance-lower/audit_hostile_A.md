**STATUS: FINAL** — **Theorem A: VALID WITH FIXES** (one minor required fix, F1: the §3 measurability remark cites [BMM25, Lemma 1] for $C^1$ functions, but BMM25 prove that lemma only through their Lemma 12, which needs $C^2$; exact replacement text in §2). **Corollary B: VALID WITH FIXES** (only F1, inherited from Theorem A; conditional on [BMM25, Theorem 3] as published, as the constructor says). **Side claim (§14: for $\int q>0$, BMM24's positivity threshold $\beta>5d/2$ is lowered to $\beta>d$): VALID** as a comparison (wording: R3). No fatal error found. Novelty: the case $\int q=0$ is NEW AS FAR AS WE CAN TELL. For $\int q\ne0$ the conclusion was already known for $\beta>9d$ (BMM24, under its Assumption 1.1) and, in $d=2$, for a subclass of fields at some levels (BMM22); it is new in the other cases. Audited file: `constructor_A.md`, md5 851696daf78b007649309c815c1cd8fc, 634 lines (checked at the start and again at the end).

# Hostile audit A — target `whitenoise-variance-lower` (N225, Question 2)

Curated by Paata Ivanisvili

## Status log (Pacific time, from `TZ=America/Los_Angeles date`)

- 04:25 start. md5 of `constructor_A.md` checked: 851696daf78b007649309c815c1cd8fc (634 lines), as in the task. Read `targets/ROLES.md`,
  `blind_statements_A.md` (allowed), and the whole of `constructor_A.md`. Not read: `blind_reconstruction_A.md`, `code_blind_A/`.
- 04:50 interim save. Verification of §§3–10 done against the sources (BMM25, BMM24, BMM22, BMM20, HLR24, McAuley 2026, McAuley–Muirhead 2025,
  all downloaded to /tmp only). Novelty searches done. Read `AUDIT.md` (coordinator's tracker) and `code_A/wn_mc.py`.
- 05:00 independent numerics `code_audit_A/audit_numerics.py` run (seed 20261222, 130 s, 2 threads, `nice -n 10`); output
  `code_audit_A/audit_numerics_results.json` (12 KB).
- 05:04 `code_A/wn_mc.py` re-run from a copy in /tmp: its output is identical to `code_A/wn_mc_results.json` apart from the run time.
- 05:08 final write-up. md5 of `constructor_A.md` re-checked (unchanged). Second pass over Lemma 5.4, Proposition 5.5, Corollary 6.3,
  Proposition 9.2 and Corollary B against the source texts of BMM25 (Lemmas 1, 2, 12 and their proofs; Assumption 1; Theorem 3) and BMM24
  (Theorem 1.3, Remark 1.4, closing remark).
- 05:13 final save; STATUS set to FINAL. No company names in this file or in `code_audit_A/`. No git write commands were run.

---

## 1. Verdicts

| Claim | Verdict | Required fixes |
|---|---|---|
| **Theorem A.** $d\ge2$, $q\in C^3$, $q\not\equiv0$, $(\mathrm H_\beta)$ for $\lvert\alpha\rvert\le3$ with $\beta>d$, no condition on $\int q$. Then $\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$ for $R\ge R_0$, every $\ell$, LS and ES, components contained in $(-R,R)^d$ | VALID WITH FIXES | F1 |
| **Corollary B.** With $(\mathrm H_\beta)$ for $\lvert\alpha\rvert\le4$: $\sigma^2>0$ in [BMM25, Theorem 3] | VALID WITH FIXES, conditional on [BMM25, Theorem 3] as published | F1 (inherited) |
| **Side claim (§14, Remark (1)).** For $\int q>0$ the threshold $5d/2$ of BMM24's positivity argument becomes $\beta>d$ | VALID (as a comparison; see R3) | none |

Not claimed by the constructor and not rated here: balls (§12, explicitly conditional), long-range fields, $\beta\le d$.

---

## 2. Required fixes

**F1 (minor; scope of a citation; §3 "Measurability", lines 121–123).** The remark applies [BMM25, Lemma 1] to $u\in C^1(\Lambda_R)$.
BMM25 state Lemma 1 for $g\in C^1(U)$, but its proof (BMM25, proof of Lemma 1) applies their Lemma 12 to $g+t(g'-g)$, and Lemma 12
is stated and proved for $g,h\in C^2(U)$. So the published proof does not cover the $C^1$ case as cited. The citation is also missing from the list
of inputs in the STATUS line and §2. Every field in the paper is $C^2$, so Lemma 12 suffices. Replace the sentence
"*Measurability.* The set $\mathrm{Reg}$ of $u\in C^1(\Lambda_R)$ that are $\ell$-regular on $\Lambda_R$ is open (lower semicontinuity of
$\Theta_u(x):=|\nabla_{F_x}u(x)|+|u(x)-\ell|$, see the proof of Lemma 5.4), and $N_\star(\Lambda_R;\cdot)$ is locally constant on $\mathrm{Reg}$ by
[BMM25, Lemma 1], hence Borel on $\mathrm{Reg}$." by:

> *Measurability.* Fix a bounded open $U_R\supset\Lambda_R$ and let $\mathrm{Reg}$ be the set of $u\in C^2(\overline{U_R})$ that are $\ell$-regular on
> $\Lambda_R$, with the norm $\|u\|_{C^1}:=\sup_{U_R}|u|+\sup_{U_R}|\nabla u|$. $\mathrm{Reg}$ is open (lower semicontinuity of
> $\Theta_u(x):=|\nabla_{F_x}u(x)|+|u(x)-\ell|$, see the proof of Lemma 5.4), and $N_\star(\Lambda_R;\cdot)$ is locally constant on $\mathrm{Reg}$: if
> $\Theta_u\ge\varepsilon$ on $\Lambda_R$ and $\|u'-u\|_{C^1}<\varepsilon/2$, then $u+\theta(u'-u)$ is $\ell$-regular on $\Lambda_R$ for every $\theta\in[0,1]$, and
> [BMM25, Lemma 12] gives $N_\star(\Lambda_R;u')=N_\star(\Lambda_R;u)$. (This is [BMM25, Lemma 1]; BMM25 state it for $C^1$ functions but prove it
> through their Lemma 12, which needs $C^2$; all fields here are $C^2$.) Hence $N_\star(\Lambda_R;\cdot)$ is Borel on $\mathrm{Reg}$, and likewise
> $N_\star(B;\cdot)$ on the set of $u\in C^2(\overline{U_R})$ that are $\ell$-regular on a closed box $B\subset\Lambda_R$.

No other text needs to change. After F1, BMM25 Lemma 1 is no longer used, which matches the inputs listed in the STATUS line and the ledger.
The last clause also covers $N_\star(B^\circ;\cdot)$ and $N_\star(Q^\circ;\cdot)$, which Proposition 9.2 and Lemma 8.1 use.

---

## 3. Optional recommendations (not needed for validity)

- **R1** (proof of Theorem A, line 485). "$P^\perp$ the projection onto $\{\varphi_j\}^\perp$" should read "$P^\perp$ the orthogonal projection of
  $L^2(\mathbb R^d)$ onto $\operatorname{span}\{\varphi_j:j\in J_R\}^\perp$". Then $F=Y+\sum_{j\in J_R}\xi_j\psi_j$ with $Y$ independent of $(\xi_j)_{j\in J_R}$.
- **R2** (Lemma 5.4 and the proof of Proposition 5.5). The number of points is called $q$, which clashes with the kernel $q$. Rename it, e.g. to
  $n$ ($x_1,\dots,x_n$, $a\in\mathbb R^{n+1}$, bound $\le n$).
- **R3** (side claim; Remark (1), lines 64–66, and §14, lines 575–578). Say that BMM24's $5d/2$ is about positivity of $\sigma$ *as defined by their
  formula (e:sigma)*, in the remark after the proof of their Theorem 1.3. Their Theorem 1.3 itself is stated under Assumption 1.1 ($\beta>9d$),
  and (e:sigma) is identified with $\lim\operatorname{Var}N/R^d$ only there. Suggested wording: "BMM24 prove $\sigma>0$ for $\beta>9d$ when $\int q>0$; their argument
  gives positivity of the expression (e:sigma) for $\beta>5d/2$, and their closing remark suggests volume-order variance for all $\beta>d$.
  Theorem A proves the variance lower bound for all $\beta>d$ and any $\int q$. Corollary B gives $\sigma^2>0$ in BMM25's sense under
  $C^4$ decay."
- **R4** (§14, item (5) of "New here"). Note that in $d=2$, BMM22 (Theorem 2.7, Corollaries 2.12 and 2.14, using BMM20 and the one-arm bounds they
  cite) already give $\operatorname{Var}N_\star\ge cR^2$ for some fields with $\int q\ne0$ under polynomial decay, at certain level ranges. Those fields are
  isotropic and positively correlated, with spectral density positive at $0$. So in the plane the new part of "$\beta>d$" is: $\int q=0$, the
  remaining levels (including LS at $\ell=0$), and fields outside BMM22's assumptions.
- **R5** (Proposition 9.2, "Taking expectations (Fubini, conditionally on $\xi$)"). Spell this out. Apply the a.s. inequality for each fixed $s_0\ne t$ and take
  $\mathbb E$ over $\Phi$. Bound the middle terms by the explicit $s_0$-dependent bounds of Lemmas 7.1–7.2, then integrate in $s_0$ against
  $N(0,1)$. The measurability of $s_0\mapsto\mathbb EN_\star(\Lambda_R;\Phi+s_0\psi)$ and $s_0\mapsto\mathbb EN_\star(B^\circ;\Phi+s_0\psi)$ follows from §3
  (with F1) and joint measurability.
- **R6** (overview, lines 7–8). "contained in $[-R,R]^d$" should read "contained in the open cube $(-R,R)^d$". This is the convention
  $N_\star(B;u):=N_\star(B^\circ;u)$ of §1, and it agrees with BMM25's "intersect $B$ but not its boundary".
- **R7** (Corollary 6.3(a)). The statement could add "$h_{s_0}$ is $\ell$-regular on $B$". The proof already covers it (Lemma 6.1 on every stratum of
  $\Lambda$ and of $B$, for each $u\in\{h_{s_0},h_t,g\}$), and the measurability of $N_\star(B^\circ;h_{s_0})$ uses it.

---

## 4. Verification notes, section by section

Everything below was checked line by line. "OK" means no error was found after an explicit attempt to break the step.

**§3 (notation, facts, Kac–Rice).**
- $|f|_2\le(1+2d)\max_{|\alpha|\le2}|\partial^\alpha f|$ and $\tau(r)\le|S^{d-1}|r^{d-\beta}/(\beta-d)$: OK.
- Strata, stratified critical points and non-degeneracy agree with BMM25 §2.1 (source line 506). BMM25's "$\nabla_{F'}g(y)\not\to0$ as $y\to x$" equals
  $P_{T_{F'}}\nabla g(x)\ne0$ for $C^1$ $g$, and vertices are non-degenerate by BMM25's convention. "Strongly non-degenerate" is the constructor's own
  strengthening at vertices, and it is used consistently: Lemma 5.4 assumes it, and Corollary 6.3($b_2$) supplies it.
- (R), (D): OK. The Kac–Rice statement matches [AW09, Thm 6.2]: $C^1$ paths, non-degenerate $Z(x)$, no degenerate zeros a.s.
- Measurability: F1.

**§4.**
- Lemma 4.1:
  - (b): the Kolmogorov–Chentsov step and the Bochner-integral identity give $C^2$ paths with $\partial^\alpha F=W(\partial^\alpha q(x-\cdot))$. This uses
    $(\mathrm H_\beta)$ for $|\alpha|\le3$.
  - (c): $\langle q,\partial_aq\rangle=0$ holds for every real $q$, symmetric or not. Positive definiteness: $|\hat q|^2>0$ on an open set. Upper bound $\Lambda_0$: OK.
- Pieces: for $R\ge4L$, each coordinate has $2\lfloor (R-L)/(2L)\rfloor+1\ge R/L-2\ge R/(2L)$ admissible indices. OK.
- Lemma 4.2(d): $|V|^2\le a_L^2(\|q\|_1^2+\sum_i\|\partial_iq\|_1^2)$, so $\operatorname{Cov}(F^{(j)},\nabla F^{(j)})\ge(\lambda_0-|V|^2)I\ge\frac{\lambda_0}2I$. Uniform in $j$, $R$. OK.
- Lemma 4.3 (Bessel) and Lemma 4.4: OK.

**§5 (deterministic topology).**
- Lemma 5.1: OK for both counts.
  - The maximiser $p$ of $v\cdot x$ on $C$ has $u(p)=\ell$. For ES this uses the ball argument.
  - Then the implicit function theorem, the disc or half-ball inside $C$, and Lagrange's rule. For $k=1$ it is trivial.
- Lemma 5.2:
  - (a) is injective.
  - (b): a component $Z\subset f$ is a compact component of $X\cap f$ and gets a tangency point by Lemma 5.1. Here $O=f$, and $\ell$ is a regular value of $u|_f$ by
    $\ell$-regularity. Otherwise $Z$ contains a component of $X\cap\bar f'$; injective. For edges: vertex values $\ne\ell$, since vertices are stratified
    critical points by convention and $u$ is $\ell$-regular. The zeros are simple and finite. ES: at most $\#\text{zeros}/2+1$ intervals.
  - (c): exactly $(d-k)!$ chains reach a $k$-face. Vertices need no separate term.
  - Numerically confirmed in $d=2$ (§6, D).
- Lemma 5.3:
  - (a): OK.
  - (b): components equal quasi-components in the compact Hausdorff $Y=X\cap\bar O$ ($X$ closed, $\bar O$ compact). The clopen $V\subset X\cap O$ is
    clopen in $X$. OK.
  - (c): OK; it needs $u=u'$ on $\bar O=\Lambda\setminus B^\circ$.
- BMM25 Lemmas 2 and 12 (source lines 520 and 1354, proofs at lines 1371 and 1383):
  - The paraphrases are faithful.
  - The boundary case of the proof of Lemma 2 takes a small box $B'$ with $x$ in its interior and asks that $g$ have no level-$\ell$
    stratified critical point in $B'$. At $x$ this is $\nabla g(x)\ne0$. BMM25's non-degeneracy gives this at non-vertex boundary points but not at vertices.
  - The constructor's note under Lemma 2 is therefore correct, and strong non-degeneracy closes exactly this gap.
  - BMM25's interior-case proof has its own "strictly speaking" step (Lemma 12 on the non-box $B'\setminus V$). The constructor depends on BMM25 as
    published and tags Lemma 5.4 accordingly in the ledger. Acceptable.
- Lemma 5.4:
  - Claim 1. After shrinking, $N_i$ meets only $f_i$ and the higher strata whose closures contain $x_i$. On those strata
    $|P_{T_{f'}}\nabla g|\ge c>0$ near $x_i$, by strong non-degeneracy, which is needed at vertices. The implicit function theorem gives a unique critical
    point $y(a_i)$ of $(g+a_ik)|_{f_i}$ with $c'(a_i)=k(y(a_i))$ (envelope). The vertex value is $\ell+a_ik(x_i)$. Compactness handles the rest. OK.
  - Claim 2. $A_\epsilon$ is convex; Lemma 12 applies. OK.
  - Claim 3. $u_\theta$ is affine in $\theta$ with increment $\kappa'\sigma_i(\rho'-\rho_i)|k|\in C^2$, because $|k|=\sigma_ik$ on $V_i$. On $\{\rho'=1\}$,
    $u_\theta=g+\kappa'k$, whose only critical point there has value $\ne\ell$. On the compact complement $\Theta_{g_a}\ge\varepsilon$, and
    $\|u_\theta-g_a\|_{C^1}=O(\kappa')$ with constants fixed before $\kappa'\to0$. BMM25 Lemma 2 applies to $(g_a,x_i)$: $x_i$ is then the only level-$\ell$
    critical point, it is strongly non-degenerate because $g_a=g$ on $N_i$, and $h_W\in C^2_c(W)$ with $h_W(x_i)>0$. OK.
  - Conclusion. There are $q$ flips, and each passes between two sets $A_\epsilon$ through $b\pm\kappa'e_i$. The $a_0$-flip stays inside one $A_\epsilon$. OK.
- Proposition 5.5:
  - (1): Lemma 12 on closed subintervals free of event times. $s_0$ is not an event time by ($b_4$). Lemma 5.4 applies at each event time with $B=\Lambda$, $g=\gamma_{s_i}$,
    $k=k_*$; its hypotheses are exactly (ii). $\gamma_{s_i\pm\kappa}=\gamma_{s_i}\pm\kappa k_*$.
  - (2): Lemma 5.3(c) with $u=h_{s_0}$, $u'=g$.
  - OK.

**§6 (genericity).**
- Lemma 6.1: by Markov on $\operatorname{Leb}\{|Y|\le\epsilon\}$, exponent $n'-n$. OK.
- Lemma 6.2: the slab of volume $\gtrsim(\epsilon/A)^{n-1+1/(1+\gamma)}$ against $\mathbb E\lesssim\epsilon^n$ gives exponent $\gamma/(1+\gamma)$. OK.
- Corollary 6.3. All densities are bounded through principal submatrices of $\operatorname{Cov}(\Phi,\nabla\Phi)\ge\lambda I$; means are irrelevant.
  - (a): Lemma 6.1 with $n'=m+1$.
  - ($b_1$): $D_{(s,x)}Z_f$ is block-triangular at a zero, so $k_*(x)\ne0$ and $\det\nabla_f^2\gamma_s(x)\ne0$.
  - ($b_2$): for each coordinate $e\perp T_f$, Lemma 6.1 applies to $(s,x)\mapsto(\gamma_s-\ell,\nabla_f\gamma_s,\partial_e\gamma_s)$ with $n'=m+2>m+1$. Every higher stratum $f'$
    with $x\in\bar f'$ contains such a coordinate direction, so $P_{T_{f'}}\nabla\gamma_s(x)\ne0$, also at vertices ($m=0$). This is the strong
    non-degeneracy used twice above.
  - ($b_3$), ($b_4$): OK.
  - ($b_5$): a limit inside $f$ contradicts the isolation of non-degenerate zeros. A limit in a lower stratum $f''$ gives $\nabla_f\gamma_s(x)=0$, which contradicts
    ($b_2$) for the pair $f''\subset\bar f$. OK.

**§7 (Kac–Rice).**
- Lemma 7.1:
  - $T=(g-\ell,\partial_2g,\dots,\partial_kg)$ in coordinates with $e_1=v$ has $C^{1,\gamma}$ paths, since $\mu\in C^3$ and $\Phi\in C^{2,\gamma}$.
  - At a zero the first row of $DT$ is $(\partial_1g,0,\dots,0)$, so $\det DT=\partial_1g\det H$.
  - The density bound via (D) gives the exponent $(\mu-\ell)^2+|P\nabla_V\mu|^2$. Conditional means via (R).
  - OK.
- Lemma 7.2: Kac–Rice in $(s,x)$. The covariance is constant in $s$ and $\ge\lambda I$. At zeros $|\det DZ_f|=|k_*||\det\nabla_f^2\gamma_s|$. The vertex bound uses
  that $s\mapsto\gamma_s(v)$ is affine. OK.

**§8 (gain), Lemma 8.1.**
- The Cameron–Martin space of $F|_D$ is $\{(q*\phi)|_D:\phi\in L^2\}$, because $\mathbb E[F(x)W(\phi)]=(q*\phi)(x)$ and $W$ is an isometry. The annihilator
  argument holds, since $\hat\nu$ is entire for compactly supported $\nu$, and Hahn–Banach applies.
- [Bog98, Thm 3.6.1] applies: centred Gaussian measure on the separable Banach space $C(D)$.
- The local constructions for LS and ES are correct.
- $\lfloor L/2\rfloor\ge L/4$ for $L\ge4$.
- OK. It needs only $q\in L^1\cap L^2$, $q\not\equiv0$ and continuous paths, and it makes no use of NS16.

**§9 (bump, parameters, key estimate).**
- Lemma 9.1:
  - (a): with $\hat q(\omega)=\int q(z)e^{-i\omega\cdot z}dz$ one has $\int q(x-y)\cos(\omega\cdot(y-c))dy=|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)$.
  - (c): $|x-y|\ge w'+r(y)$, and the layer-volume derivative is $\le2dL^{d-1}$.
  - (d): three regimes, all $o(L)$.
  - (e): $|\prod_i\sin(\omega_iL)/\omega_i|\le L^{d-1}\sqrt d/|\omega|$.
  - OK. Numerically confirmed (§6, A): the core error depends on $w$, not on $L$.
- Parameter order: $\omega,v\to c_*\to M\to w\to w'\to L\to R_0$, with no circularity.
  - $w$ depends neither on $M$ nor on $L$, because the relative core error is $C_dA\tau(w)/|\hat q(\omega)|$, independent of $t$.
  - $w'$ depends only on $M$.
  - $\chi$: $\chi=1$ on $Q^+$, $\chi=0$ off $B^\circ$, and its derivative bounds are uniform in $c$, $L$, $w'$.
- Proposition 9.2:
  - $\Phi=F^{(j)}$ satisfies Corollary 6.3 and Lemmas 7.1–7.2 with $(\lambda_0/2,\Lambda_0)$. $B\subset\Lambda_{R/2+w'+1}\subset\Lambda_R^\circ$.
  - **(I)**:
    - On $Q^-$, $\mu=t\psi=M_t(\cos u+e_0)$ etc., with $|e_0|+|e_1|+\|e_2\|\le\varepsilon_\omega$.
    - $|\mu|_2\le M_t(\frac98+|\omega|+|\omega|^2)$ and $1+|\mu-\ell|+|\mu|_2\le1+|\ell|+C_\omega(M+1)$, since $C_\omega\ge2(\frac98+|\omega|+|\omega|^2)$.
    - If $|\cos u|\ge\frac12$: $|\mu-\ell|\ge M_t(\frac12-\frac18)-\frac{M_t}8=\frac{M_t}4\ge\kappa_\omega M_t$.
    - If $|\cos u|<\frac12$ (then $\omega\ne0$): $P$, the projection onto $v^\perp$, fixes $\omega$ because $v\perp\omega$, and
      $|P\nabla\mu|\ge M_t(\frac{\sqrt3}2|\omega|-\frac{|\omega|}4)\ge\frac{M_t|\omega|}2\ge\kappa_\omega M_t$.
    - If $\omega=0$: $\cos\theta_0=\pm1$.
    - The bound $\frac{c_*}4|Q^-|$ holds for every value of $\xi$. OK.
  - **(II)**: the volume bound $d(2w+2w'+2)(L+2w'+2)^{d-1}$ and $|\mu|_2\le C'_\chi(t+|\xi|)|\psi|_2$. OK.
  - **(III)**: $g=F$ on $\partial B$, and tangencies on a face depend only on $g$ restricted to that face. OK.
  - **(IV)**:
    - $\operatorname{supp}k_*\subset\{\operatorname{dist}(x,Q)>w'\}$, because the sup-distance from $Q^+$ is $\le$ the Euclidean distance.
    - $|t\psi|_2\le1$ there by step 5. For **every** $s\in I$, $|s|\le t+|\xi|$, so $|\mu_s|_2\le C'_\chi(2+|\xi|/t)$.
    - $\mathbb E_\xi[|t-\xi|(1+|\ell|+|\xi|/t)^d]\le C_\ell t$ because $t\ge t_1\ge M\ge1$.
    - With Lemma 9.1(c),(d) this is $o(L^d)$ in all three regimes $\beta\gtrless d+1$. OK.
  - **(V)**: on $\partial\Lambda_R$, $\chi=0$ and $\operatorname{dist}(x,Q)\ge R/2$, so $|k_*|\le a_LAL^d(1+R/2)^{-\beta}$. Faces of dimension $1..d-1$ have total measure
    $\le C_dR^{d-1}$; vertices are handled by Lemma 7.2. The term tends to $0$ as $R\to\infty$ for fixed $L$. OK.
  - Conclusion: $\frac{c_*}4L^d\cdot2+1-c_*L^d=1-\frac{c_*}2L^d\le-1$ once $\frac{c_*}4L^d\ge1$; the constructor even asks for $\ge2$. OK.
- Proof of Theorem A:
  - $\mathbb EN(R)<\infty$, and $\mathbb E[N(R)\mid\xi_j]=\Psi_j(\xi_j)$ by independence and §3.
  - Lemma 4.3 with $Y$ independent of $(\xi_j)_{j\in J_R}$; see R1.
  - Lemma 4.4 applies, because Proposition 9.2 holds for **all** $t\in[t_1,t_1+1]$.
  - $c=(2L)^{-d}p(t_1)$, uniform in $R\ge R_0$. OK.

**§10 (Corollary B).**
- BMM25 Assumption 1 (source lines 99–105):
  - $C^3$ paths come from $(\mathrm H_\beta)$ for $|\alpha|\le4$ (Lemma 4.1(b) with one more derivative).
  - $|\partial^\alpha K(x)|\to0$ for $|\alpha|\le2$.
  - The support of the spectral measure contains the open set $\{\hat q\ne0\}$.
- BMM25 Theorem 3 (source line 359) needs only Assumption 1 and $K\in L^1$; here $\|K\|_1\le\|q\|_1^2$.
- Box convention: BMM25's $\Lambda_R=[-R/2,R/2]^d$ (source line 289), and its count is of components "which intersect $B$ but not its boundary". This is the same
  convention as Theorem A. So $\sigma^2(2R)^d+o(R^d)\ge cR^d$ gives $\sigma^2\ge2^{-d}c>0$. OK.

**§§11–14.**
- The pitfalls text is consistent with the proofs.
- §12 is correctly marked conditional.
- §13's numbers are reproduced exactly by a re-run and match an independent implementation (§6, C1).
- §14's citations were checked against the sources (nuances in R3, R4).

---

## 5. Hostile attacks that failed

1. *"The bumped field has $\asymp L^d$ critical points, so the internal cost is of the order of the gain."* Correct, but irrelevant. The proof never
   counts critical points inside $Q$: Lemma 5.2 counts level-$\ell$ **tangency** points (Lemma 5.1). Numerically, in §6, B, the critical-point density of
   $F+M\cos(\omega_1x_1+\theta)$ levels off at $0.250\pm0.0006$ per unit area (the hand value is $0.248$), while the tangency density falls from $0.15$ to below $10^{-4}$ and matches
   the exact Kac–Rice value.
2. *"Changes inside $Q$ escape the path-event count because $k_*=0$ there."* Intended. In the region $\chi=1$ no path events can occur ($b_1$ forces
   $k_*\ne0$), and everything inside $B$ is charged to $\#\mathrm{meet}_\star(g;B)$ through Lemma 5.3(c). That term is bounded by (I)–(III).
3. *"Vertex events: BMM25 declare vertices non-degenerate, but their Lemma 2 proof needs $\nabla g\ne0$."* Handled. Strong non-degeneracy is assumed
   in Lemma 5.4 and proved a.s. in Corollary 6.3($b_2$) by Lemma 6.1 with $n'=m+2$.
4. *"Events at $s=s_0$ or $s=t$, or accumulating at lower strata."* Excluded by ($b_4$) and ($b_5$).
5. *"The parameters are circular: $w$ must depend on $M$."* No. The relative error of Lemma 9.1(a) does not depend on $t$, so step 4 fixes $w$
   before $M$ matters. $w'$ depends only on $M$, and $L$ comes after both.
6. *"Uniformity in $j$ and $R$."* Lemma 4.2(d) is uniform, and every Kac–Rice constant depends only on $(d,\lambda_0/2,\Lambda_0)$. The terms (I)–(IV) are
   translation-invariant. (V) uses only $\operatorname{dist}(\partial\Lambda_R,Q_j)\ge R/2$.
7. *"Odd or non-symmetric $q$, or $\int q=0$."* The proof never uses symmetry. Lemma 4.1(c) holds for every real $q$, and $\theta_0$ is arbitrary. $\omega\ne0$ is
   forced when $\int q=0$, and $v\perp\omega$ exists because $d\ge2$. Numerics with the odd kernel $q_2=\partial_1e^{-|x|^2/2}$ confirm the mechanism (§6, C).
8. *"The gain needs NS16 or a level-dependent LLN."* No. The Gaussian support theorem plus superadditivity give $c_*L^d$ at every level for both
   counts.
9. *"Corollary B mixes box conventions, or needs more than $C^3$."* Checked against the source: $[-R/2,R/2]^d$, the open-box count, Assumption 1 and $K\in L^1$
   only.
10. *"Lemma 5.2's recursion double-counts or misses components at vertices."* No. The map is injective at each step, there are $(d-k)!$ chains, and the edge
    bound absorbs vertices. Checked numerically on 1200 random boxes (§6, D).

---

## 6. Numerics (evidence only; not used in any verdict)

Code: `code_audit_A/audit_numerics.py`. Output: `code_audit_A/audit_numerics_results.json`. Seed 20261222, 130 s, at most 2 threads,
`nice -n 10`.
- Setting: $d=2$, white noise on a torus grid ($W(\text{cell})=hZ$), $F=\mathcal F^{-1}[\hat q\,\mathcal F Z]/h$ with the analytic $\hat q$, and spectral derivatives.
- Counting: my own marching squares (saddle cells resolved by the centre value) and my own connectivity code.
- Kernels:
  - $q_1=\Delta e^{-|x|^2/2}$, the constructor's kernel: $\int q_1=0$, $\hat q_1=-2\pi|\lambda|^2e^{-|\lambda|^2/2}$.
  - $q_2=\partial_1e^{-|x|^2/2}$, odd: $\int q_2=0$, $\hat q_2=2\pi i\lambda_1e^{-|\lambda|^2/2}$.

**A. Lemma 9.1(a)–(b)** (deterministic, $h=0.1$). The table gives the maximum over the core $\{r\ge w\}$ of $|\psi-a_L|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)|_2/(a_L|\hat q(\omega)|)$.
The kernels are $q_1$ with $\omega=(\sqrt2,0)$, $\theta_0=\pi$, and $q_2$ with $\omega=(1,0)$, $\theta_0=\pi/2$:

| kernel, $L$ | $w=1$ | $w=2$ | $w=3$ | $w=4$ | $w=5$ | $w=6$ |
|---|---|---|---|---|---|---|
| $q_1$, 8 | 1.25 | 0.36 | 0.14 | – | – | – |
| $q_1$, 16 | 1.06 | 0.40 | 0.11 | 7.4e-3 | 1.4e-4 | 8.8e-7 |
| $q_1$, 32 | 0.82 | 0.15 | 0.051 | 4.8e-3 | 1.2e-4 | 8.6e-7 |
| $q_2$, 8 | 0.64 | 0.18 | 0.025 | – | – | – |
| $q_2$, 16 | 0.86 | 0.33 | 0.039 | 1.6e-3 | 2.2e-5 | 1.1e-7 |
| $q_2$, 32 | 0.78 | 0.30 | 0.058 | 3.0e-3 | 4.8e-5 | 2.7e-7 |

The error depends on $w$, not on $L$. This is the point of step 4: below $\varepsilon_\omega=1/8$ from $w\approx4$ on, for all $L$.
Outside $Q$, $|\psi|_2/(a_L|\hat q|)$ at distance $\ge w'=4$ is $\le0.014$, and at $w'=6$ it is $\le2.3\cdot10^{-6}$, for both kernels and all $L$.

**B. Term (I) mechanism** (torus $40\times40$, $h=0.1$, $q_1$, $\omega_1=2\pi\cdot9/40\approx1.414$, $v=e_2$, 150 samples). The field is
$g=F+M\cos(\omega_1x_1+\theta)$ with random $\theta$. The table gives counts per unit area. "KR" is the exact Kac–Rice density, computed from the
discrete spectral moments and averaged over the phase.

| $M$ | tangency $\ell=0$ (sim ± s.e. / KR) | tangency $\ell=1$ (sim / KR) | critical points |
|---|---|---|---|
| 0 | 0.1518 ± 0.0008 / 0.1520 | 0.1514 / 0.1514 | 0.366 |
| 2 | 0.1071 ± 0.0009 / 0.1068 | 0.1099 / 0.1106 | 0.334 |
| 4 | 0.0373 ± 0.0006 / 0.0375 | 0.0436 / 0.0437 | 0.284 |
| 6 | 0.0069 ± 0.0003 / 0.0068 | 0.0095 / 0.0096 | 0.260 |
| 8 | 6.7e-4 ± 0.8e-4 / 6.5e-4 | 1.3e-3 / 1.2e-3 | 0.253 |
| 10 | 3e-5 ± 2e-5 / 3e-5 | 1.0e-4 / 0.9e-4 | 0.251 |
| 12 | 0 / 1e-6 | 0 / 3e-6 | 0.250 |

The tangency density decays like $e^{-cM^2}$, as Lemma 7.1 and term (I) predict. The critical-point density tends to
$(\omega_1/\pi)\cdot\pi^{-1}\sqrt{\mathbb E\lambda_2^4/\mathbb E\lambda_2^2}=0.248$ and does not vanish (pitfall 2 in the constructor's §11).

**C. Kernel $q_2$** (odd, $\int q_2=0$; $h=0.2$, 4000 samples per $R$). $\widehat{\operatorname{Var}}N/(2R)^2$ ± s.e.:

| $R$ | ES $\ell=0$ | LS $\ell=0$ | ES $\ell=0.5$ | LS $\ell=0.5$ |
|---|---|---|---|---|
| 5 | 0.00200 ± 0.00008 | 0.00363 ± 0.00011 | 0.00709 ± 0.00020 | 0.00724 ± 0.00020 |
| 10 | 0.00301 ± 0.00008 | 0.00504 ± 0.00012 | 0.01144 ± 0.00026 | 0.01147 ± 0.00026 |
| 20 | 0.00368 ± 0.00009 | 0.00599 ± 0.00014 | 0.01353 ± 0.00030 | 0.01345 ± 0.00030 |
| 30 | 0.00409 ± 0.00009 | 0.00654 ± 0.00015 | 0.01402 ± 0.00032 | 0.01381 ± 0.00031 |

The paired drop test of Proposition 9.2 uses $R=30$, $Q=[-12,12]^2$, $\omega=(1,0)$, $t_1=M/(a_L|\hat q_2(\omega)|)$ and 1500 samples:

| count | $\mathbb EN(R)$ | gain $\mathbb EN_\star(Q^\circ;F)$ | drop $\mathbb EN(R)-\Psi(t_1)$, $M=3/6/9$ (s.e. $\le0.1$) |
|---|---|---|---|
| ES, $\ell=0$ | 13.94 | 1.76 | 2.03 / 2.53 / 2.63 |
| LS, $\ell=0$ | 27.03 | 3.48 | 3.96 / 4.93 / 5.09 |
| ES, $\ell=0.5$ | 62.82 | 7.55 | 10.90 / 12.85 / 13.51 |
| LS, $\ell=0.5$ | 64.29 | 7.80 | 10.90 / 13.04 / 13.68 |

The required drop $\ge1$ holds with a wide margin, for a kernel outside the constructor's own numerics.

**C1. Cross-check of `code_A`** (separate code; $q_1$, $R=20$, $h=0.2$, 3000 samples). Means and $\widehat{\operatorname{Var}}/(2R)^2$, with `code_A` in brackets:
- ES(0): $7.735\pm0.055$ [7.773], $0.00568\pm0.00016$ [0.00587];
- LS(0): $14.957\pm0.064$ [15.074], $0.00776\pm0.00020$ [0.00808];
- ES(1): $46.309\pm0.106$ [46.317], $0.02126\pm0.00054$ [0.02133].

These agree within about 1.5 combined standard errors. In addition, re-running `code_A/wn_mc.py` (from a copy in /tmp) reproduces
`code_A/wn_mc_results.json` exactly.

**D. Lemma 5.2(c) in $d=2$.** 1200 random boxes: sides 3, 6, 10; $\ell\in\{0,1\}$; fields $F$ and $F+6\cos(\omega_1x_1+\theta)$.
The inequality $b_0(X\cap B)\le\#\mathrm{Tan}_{e_2}(g;B^\circ)+\sum_{\text{edges}}(\#\text{zeros}+1)$ was never violated. The maximum of LHS − RHS is $-5$ for
both LS and ES.

---

## 7. Novelty

**Searches done (December 2026).**
- arXiv API, newest first; every hit from mid-2024 on was screened.
  - Keyword queries: "excursion"+"components"+"variance"; "component count"+"Gaussian"; "nodal domains"+"variance";
    "level set"+"components"+"variance"; "excursion set"+"central limit theorem"; "number of components"+"Gaussian field"; "limiting variance"+"Gaussian
    field"; "white noise"+"excursion"+"components"; "nodal"+"variance"+"positive"; "connected components"+"excursion"+"fluctuations";
    "Betti"+"Gaussian field"+"variance"; "excursion sets" (math.PR); "nodal set"+"components" (math.PR); "Question 1"+"Beliaev".
  - Author queries in math.PR: Muirhead, McAuley, Beliaev, Lachièze-Rey, Vanneuville, Severo, Stecconi, Gass, Sodin, Nazarov, Rivera,
    Wigman, Kurlberg, Priya.
- About five web searches on positivity of the limiting variance of component counts when $\int q=0$, or when the spectral density vanishes at $0$, and
  on BMM25's Question 1.
- Two web-search summaries were wrong and were rejected after reading the sources:
  - The claim that arXiv:2403.03033 proves positivity without $\int q>0$. That paper is about the volume, surface area and Euler characteristic of the
    *unbounded* component, and its positivity theorem assumes $q\ge0$, which implies $\int q>0$.
  - The claim that a thesis shows sub-volume nodal-domain variance when the spectral density vanishes at $0$. The source does not support it.
- Read in full or in the relevant parts: BMM24, BMM25, BMM22, BMM20 (arXiv:1905.09759), HLR24 (arXiv:2411.11429), McAuley 2026 (arXiv:2601.04002),
  McAuley–Muirhead 2025 (arXiv:2501.14707). Abstracts only: Beliaev–Hegde 2026 (arXiv:2606.15630; about excursion *volumes*), Cheng–Liu–Shao–Xu 2026
  (arXiv:2610.37240; functionals of the unbounded component), Gass 2025 (arXiv:2501.07356; local functionals).

**Findings.**
- **BMM24.**
  - Theorem 1.3: $\sigma_\star(\ell)>0$ if $\int q>0$, under Assumption 1.1 ($\beta>9d$, decay for $|\alpha|\le4$, plus their regularity conditions).
  - Remark 1.4: they "do not expect this condition to be necessary".
  - Closing remark: the positivity proof needs only $\beta>5d/2$ "taking (e:sigma) as the definition of $\sigma$", and would need only $\beta>d$ given higher moment
    bounds. This "suggests" volume-order variance for all $\beta>d$.
- **BMM25.** Question 1 ("Is $\sigma^2$ strictly positive in general?") is open there. Positivity is known "only for a restricted class [bmm22, bmm23]".
- **BMM22** (planar). Theorem 2.7 and Corollaries 2.12 and 2.14 give $\operatorname{Var}\ge cR^2$.
  - Assumptions: Assumption 2.5 (spectral density bounded below near $0$, i.e. $\int q\ne0$ for $q*W$), plus Assumption 2.6 or 2.13 (isotropy, positivity
    conditions, polynomial decay, one-arm decay).
  - Levels: only where the mean-count constant has non-zero (Dini) derivative. For LS this excludes $|\ell|\le2/\chi$, so the nodal level is not covered.
- **HLR24:** requires $\int q\ne0$, very fast decay ($\eta>255d^2$) and high smoothness.
- **McAuley 2026:** takes positivity from BMM22, BMM24 and HLR24.
- **McAuley–Muirhead 2025**, Proposition 5.1: the discrete GFF prototype of the "independent pieces plus big local bump" scheme. The constructor credits it.
- None of these covers $\int q=0$.

**Verdict on novelty.**
- **Theorem A and Corollary B for $\int q=0$: NEW AS FAR AS WE CAN TELL.**
- For $\int q\ne0$ (the sign does not matter, since $q*W$ and $(-q)*W$ have the same law):
  - KNOWN for $\beta>9d$ under BMM24's Assumption 1.1 (BMM24, Theorem 1.3).
  - PARTIALLY KNOWN in $d=2$ for BMM22's subclass at BMM22's level ranges (BMM22, Corollaries 2.12, 2.14).
  - Otherwise new as far as we can tell: $d\ge3$ with $d<\beta\le9d$; all levels in $d=2$; fields outside BMM22's and BMM24's assumptions; $C^3$ kernels.
- Method:
  - The Hoeffding projection plus a local bump is BMM24's idea, which the constructor credits.
  - New as far as we can tell: the plane-wave bump, the tangency count that makes the bump's internal cost $e^{-cM^2}$ per unit volume, and the
    box accounting inequality with the multi-point jump lemma.
- Remark on `blind_statements_A.md` (P3, second half: "none in the range $d<\beta\le5d/2$ even when $\int q>0$"). This is too strong in $d=2$ because of
  BMM22. The constructor's text does not make this claim.

---

## 8. Sources (third-party files kept in /tmp only)

- BMM25 = arXiv:2303.07823 (source `/tmp/audit_wn/bmm25/BMM_VarianceFormula.tex`): Assumption 1 (lines 99–105), $\Lambda_R$ (line 289), Theorem 3
  (line 359), Question 1 (line 379), non-degeneracy (line 506), Lemmas 1, 2 (lines 512, 520), Lemma 12 (line 1354), proofs of Lemmas 1, 2 (lines
  1371, 1383).
- BMM24 = arXiv:2205.09085 (source `/tmp/audit_wn/bmm24/BMM_CLT.tex`): Theorem 1.3 (line 180), Remark 1.4 (line 191), (e:sigma) (line 882), closing
  remark after the proof of Theorem 1.3 (line 1084).
- BMM22 = arXiv:1908.10708 (web text): Assumptions 2.1, 2.5, 2.6, 2.13; Theorem 2.7; Corollaries 2.12, 2.14.
- BMM20 = arXiv:1905.09759; HLR24 = arXiv:2411.11429; McAuley 2026 = arXiv:2601.04002; McAuley–Muirhead 2025 = arXiv:2501.14707 (Proposition 5.1).

---

## Confirmation of version 2

**CONFIRMED** (05:32 PT, Mon Dec 21, 2026). Version 2 of `constructor_A.md` (md5 0f985615a36696a93ce033090cf1ae96, 655 lines, commit c84a4d0d) applies exactly
F1 and R1–R7. It was compared with version 1 (md5 851696daf78b007649309c815c1cd8fc, from `git show b5c00055`) by a line diff (43 insertions, 22 deletions),
a word diff, and exact string matching of my fix texts after whitespace normalisation. Every one of the 15 changed spans belongs to a fix:
- **F1:** my §2 text, verbatim, replaces exactly the version 1 sentence.
- **R1, R3 (both places), R6:** verbatim. **R7:** the statement adds "and $h_{s_0}$ is $\ell$-regular on $B$".
- **R2:** all eight uses of $q$ as the point count in Lemma 5.4 are now $r$; none is left.
- **R4, R5:** edits 3 and 4 below.

Two small edits are not in the constructor's list, and both are acceptable:
- a version line under the STATUS line, stamped 05:19 PT, before the 05:22 PT commit (the STATUS line itself is unchanged);
- in the proof of Corollary 6.3(a), the parenthetical "(of $\Lambda$ and of $B$, which covers $h_{s_0}$ on $B$)". It states in the proof what R7 says the proof already does.

The four reported edits are all acceptable:
1. **R1 follow-up sentence.** It is the second sentence of my R1, and it is correct. The $\varphi_j$ are orthonormal, so $F=Y+\sum_{j\in J_R}\xi_j\psi_j$, and
   $Y$ and $(\xi_j)_{j\in J_R}$ are jointly Gaussian and uncorrelated, hence independent.
2. **$r$ instead of $n$, and "(r+1)" in §15 item 1.** In the same proof, $n$ already indexes the sequence $x_n$ (lower-semicontinuity step). The letter $r$
   has no other use in Lemma 5.4, Proposition 5.5 or §15 item 1.
3. **BMM20 cited inline by its arXiv number.** arXiv:1905.09759 is the right paper: Beliaev–McAuley–Muirhead, "Smoothness and monotonicity of the excursion
   set density of planar Gaussian fields", Electron. J. Probab. 25 (2020). This was checked against its source and against the bibliographies of BMM24 and
   BMM25. A §16 entry would be optional. The BMM22 note matches my novelty finding, rechecked against the BMM22 source:
   - $d=2$;
   - LS is covered only for $|\ell|>2/\chi$ with $\chi\ge1$ (Corollary 2.14), so the added clause "which do not include the nodal level for LS" is correct;
   - the spectral density is bounded below near $0$ (Assumption 2.5);
   - the fields are isotropic (Assumption 2.13), and BMM22's arm-decay conditions are verified for positively correlated fields.
4. **R5.** The expanded text is correct, adds no new claim, and leaves (I)–(V) unchanged. The text from "**(I) Core:**" to the end of the proof of
   Proposition 9.2 is identical to version 1, and so are Lemma 5.3 and Proposition 5.5.
   - The finiteness statement follows from Lemma 5.3(a) with $O_2=\emptyset$ and from the argument already used for $\mathbb EN(R)<\infty$ in the proof of Theorem A.
   - The convention "$\xi$ for $s_0$" matches how (I), (II), (IV) and (V) are written.
   - The (III) step uses $g=h_{s_0}$ off $B^\circ$ (Proposition 5.5).
   - Integrating the expected counts in $s_0$ uses only the standard joint measurability of zero counts, which version 1 already used.
   - "Five" middle terms counts $\#\mathcal E$ as (IV) plus (V), as in version 1.

No discrepancies remain. Verdicts for version 2: **Theorem A VALID; Corollary B VALID**, conditional on [BMM25, Theorem 3] as published; **side claim VALID**.

Outside this check (not a discrepancy; no new version needed): Claim 3 of Lemma 5.4 uses $(k,k')$ for the integer pair of [BMM25, Lemma 2] next to the
function $k$. This is unchanged from version 1 and only notational.
