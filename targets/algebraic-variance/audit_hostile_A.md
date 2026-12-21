Curated by Paata Ivanisvili

# algebraic-variance — Hostile audit A (problem N094, proposed new item)

**Audited file:** `targets/algebraic-variance/constructor_A.md`, md5 `f789808215eae37a95c488364170568b`, 883 lines (checked 06:45 PT).
**Auditor's code:** `targets/algebraic-variance/code_audit_A/` (three scripts and their outputs; evidence only).
**Third-party sources:** fetched to `/tmp/algvar_audit/` only (arXiv 1608.05658 Letendre, math/0404494 Dai–Liu–Ma, 1310.3776 Ma–Marinescu,
1303.3035 and 1207.1579 Gayet–Welschinger; the journal versions of the two Gayet–Welschinger papers were read from author-hosted copies).

**Status:** final.

## 0. Verdict in brief

Both theorems hold. I found no gap in any proof. There are five required fixes:
- F1 (a determinant range in Prop. 5.1(a));
- F2 (the order of derivatives when (I4) is applied in Prop. 5.1(b));
- F3 (the distance in (I4), which is wrong for pairs of points on different components of $\mathbb RX$);
- F4 (theorem numbers and page ranges in the proposed bibliography);
- F5 (the item number: the N094 sheet already has an item (4), so this one becomes item (5)).

F1–F3 are local repairs that change constants only, and F4–F5 concern the sheet text. Every property of the Kostlan setting used by the transplanted proofs has a
valid replacement (§3 below). The independent numerics agree with Lemma 5.2 to four digits, including the predicted limiting constant (§6). The novelty
verdict "new as far as we can tell" stands, with one nuance for Kostlan curves in $\mathbb RP^2$ (§7).

| Claim | Verdict |
|---|---|
| Theorem A ($\operatorname{Var}N_d\le Cd^{m/2}$, $d\ge1$) | VALID WITH FIXES (F1, F2, F3; constants only) |
| Theorem B ($\operatorname{Var}N_d\ge cd^{m/2}$, $d\ge d_0$) | VALID WITH FIXES (F3; constants only) |
| Corollary C ($\operatorname{Var}N_d\asymp d^{m/2}\asymp\mathbb EN_d$) | VALID WITH FIXES (F4: cite [GW16, Thm 1.1] in the journal numbering) |
| Corollary D (nodal domains) | VALID |
| Lemma 4.1 (Hardt) | VALID |
| Prop. 5.1 (uniform non-degeneracy) | VALID WITH FIXES (F1, F2, F3) |
| Lemma 5.2 (jet-Gram, near diagonal) | VALID (numerically confirmed, §6) |
| Lemmas 6.1–6.5 | VALID (6.2′(a) inherits the constant of F1) |
| Theorem P (pivotal identity) | VALID |
| Prop. 7.2 (two-point formula) | VALID |
| Claim 8.1 (transversality replacing semialgebraicity) | VALID |
| Lemma D′ | VALID |
| K1, K2, K3 (Kostlan comparison) | VALID (K1, K2 confirmed on 2400 samples, §6) |
| §11 novelty verdict | AGREE, with a nuance for $m=2$ Kostlan (§7) |
| §12 sheet text | ACCEPT WITH FIXES F4, F5 (accepted text in §9) |

## 1. Scope and method

I read the whole constructor file. I reread the transplanted proofs and their audit records: [KV] = `targets/kostlan-variance/constructor_A.md`
§§2–7 and `AUDIT.md`; [KVL-B] = `targets/kostlan-variance-lower/blind_reconstruction_A.md` §§1–4 and `AUDIT.md`; `targets/trig-variance/AUDIT.md`;
the N094 sheet (working-tree version, 293 lines, 07:16 PT) and the N096 sheet. Each input (I1)–(I6) was checked against its source text: statement,
hypotheses, normalization, and uniformity in the base point and in the derivative order. Each lemma was checked line by line, with particular
attention to every place where the Kostlan proofs used antipodal symmetry, polynomial structure, the exact kernel $(x\cdot y)^n$, isotropy or exact
stationarity $A_x=I$. As the brief asks, I did not chase constants; only their existence was checked.

## 2. Verdict per item, with notes

### §1 Setting and normalization — VALID
- The normalization $\omega=\frac i2R^L$, $dV_X=\omega^m/m!$, $E_d(x,x)\sim(d/\pi)^m$ is Letendre's ([Let19, §2], checked). Rescaling $\omega$ multiplies $s_d$
  by a deterministic constant and does not change the law of $Z(s_d)$. GW14 and GW16 allow any (normalized) volume form, so their expectation
  results apply to this ensemble (checked in both papers).
- $c_X$ is an isometry of $g$, so $\mathbb RX$ is totally geodesic. Consequently the distance of $X$ and the intrinsic distance $\rho_g$ agree below the
  injectivity radius of $X$, which is what F3 uses.
- Parallel-frame fact: correct (the Chern connection is real, [Let19, Lemma 3.4, Rem. 3.3]). Remark R3: the frames $\zeta_\alpha$ of §6 are unit sections of
  $\mathbb RL^d$ over open subsets of $\mathbb RX$. On connected sets they are $\pm\zeta_x$, so the fact applies to them too; one sentence would make this explicit.

### §2 Inputs — checked against the sources
- **(I1)** = [Let19, Prop. 2.6]: VALID (the covariance is the Bergman kernel of the $L^2$ product built from $h^d$ and $dV_X$).
- **(I2)** = [Let19, §3.1, Rem. 3.3, Lemma 3.4]: VALID.
- **(I3)** = [Let19, Thm 3.5] = [DLM06, Thm 4.18′]: VALID. It is uniform in the base point $x$ for each derivative order (the constants depend on the
  order; only orders $\le8$ are used). In the arXiv text (math/0404494) the statement is the hand-labelled "Theorem 3.18′" following Theorem 3.18, as
  the constructor says. DLM write the leading term with
  $\kappa^{-1}(Z')$, Letendre with $\kappa^{-1/2}(z)\kappa^{-1/2}(w)$; this is a convention, and the difference is absorbed in the errors. Only an $o(1)$ error in
  the rescaled charts is used anywhere (Lemma 3.1 and its uses), so the $1/d$ rate is not needed (R2).
- **(I4)** = [Let19, Thm 3.9] from [MM15]: VALID WITH FIX F3.
  - [MM15, Thm 0.1] (arXiv 1310.3776, l. 206) assumes $(X,g^{TX})$ complete with bounded geometry and $\sqrt{-1}R^L(\cdot,J\cdot)>\varepsilon g^{TX}$. It is
    stated with the Riemannian distance $d(x,x')$ of $(X,g^{TX})$ and with the $\mathcal C^k$ seminorm summing all derivatives of order $\le k$, which matches
    the use.
  - It concerns the Bergman projection of the spin$^c$ Dirac operator. The holomorphic case is the unlabelled theorem of [MM15, §4.1] (Theorem 4.1 in the
    arXiv numbering; Letendre cites it as "thm. 5"), proved exactly by the constructor's remark: for Kähler $g^{TX}$, $D_p=\sqrt2(\bar\partial+\bar\partial^*)$
    and $\operatorname{Ker}D_p=H^0$ for $p$ large ([MM07, (6.1.8)]). R1: cite §4.1 directly.
  - Letendre's Thm 3.9 restates "the first part of [MM15, thm. 5]" restricted to $M=\mathbb RX$, but writes the decay with the geodesic distance
    $\rho_g$ of $(M,g)$. The constructor's parenthesis ("the distance of $X$ and $\rho_g$ are comparable") is true on each component of $\mathbb RX$ but
    false across components. There $\rho_g=+\infty$, and the bound read literally would force $E_d(x,y)=0$, which is false in general. A connected $X$
    can have a disconnected $\mathbb RX$ (e.g. a real cubic surface with $\mathbb RX=\mathbb RP^2\sqcup S^2$), and §§6–8 assume only that $X$ is
    connected. See F3.
- **(I5)**: VALID.
  - [GW16, Theorem 1] (arXiv 1207.1579: definition of $b_i$ at ll. 199–203, theorem at l. 206) is stated for $b_i$ := the infimum over Morse functions
    of the number of index-$i$ critical points, i.e. the Morse numbers. The journal version (J. Eur. Math. Soc. 18 (2016), no. 4, 733–772) numbers it
    **Theorem 1.1** and writes $m_i$ (its (1.1)). $b_0\le m_0$ by Morse
    theory, so $\mathbb EN_d\le Cd^{m/2}$ for $d\ge d_0$, and for all $d$ by Lemma 4.1.
  - [GW14]: Corollary 1.0.3 in arXiv 1303.3035, and **Corollary 1.3** in
    J. London Math. Soc. (2) 90 (2014), 105–120 (checked in the published version). Both state $\liminf d^{-n/2}\mathbb E(b_i)\ge c_n\operatorname{Vol}_h(\mathbb RX)$
    for real Betti numbers. The constant is $\exp(-2e^{70n})$ in the preprint and $\exp(-e^{5n+69})$ in the journal; only positivity is used. Any volume
    form is allowed. The constructor's numbering is right for GW14; for GW16 the sheet must use the journal number (F4).
- **(I6)**: VALID. The BCR numbers were checked against independent citing works: Hardt's semialgebraic triviality is [BCR98, Thm 9.3.2]; finitely
  many semialgebraically connected components is [BCR98, Thm 2.4.4]; $\mathbb RP^n$ is an affine real algebraic variety by [BCR98, Thm 3.4.4]. The
  Tarski–Seidenberg sentence is never used (Lemma 4.1 applies Hardt to a real algebraic set); R5.

### §3 Rescaled charts and peak sections
- **Lemma 3.1** VALID. The constants are uniform in $x$ by (I3), and only $o(1)$ errors are used downstream.
- **Lemma 3.2** VALID.
- **Lemma 3.3** VALID WITH FIX F3 for (c), (d) on pairs in different components. On a component, $\rho_g\le K\,d_X$, so (c), (d) hold with $c_*=C'/K$
  instead of $C'$; this is immaterial.
- **Packing (3.4)** VALID WITH FIX F3. The packing count uses $\rho_d$ within a component. Pairs in different components contribute at most
  $Cd^{m/2}e^{-C'\sqrt d\,\delta_0}$ in total ($\delta_0>0$ is the least $d_X$-distance between components of $\mathbb RX$). This is below
  $e^{-c_*R/2}$ once $d\ge d_0(R)$, which is how (3.4) is used.

### §4 Lemma 4.1 (finiteness and measurability) — VALID
- $L^{jd}$ is very ample for $jd\ge k_0$. An orthonormal real basis of $\mathbb RH^0(X,L^{jd})$ is a complex basis of $H^0$, so the Kodaira embedding commutes
  with conjugation and $V=\iota(X)\cap\mathbb RP^{D'-1}$ is real algebraic.
- $s^j$ is real. At $x\in\mathbb RX$, $s^j(x)=0$ iff $\sum_ia_i(\xi)t_i(x)=0$, so $\iota$ maps $Z(s_\xi)\cap\mathbb RX$ homeomorphically onto $V\cap H_{a(\xi)}$.
- In the model $\{P=yy^T/|y|^2\}$ the condition is $a^TPa=0$, so $F$ is real algebraic. Hardt (Thm 9.3.2) gives finitely many semialgebraic pieces with
  homeomorphic fibres, each with finitely many components (Thm 2.4.4). Hence $N$ is bounded and Borel.
- Only finiteness for each fixed $d$ is used, which is exactly what replaces Milnor's bound.

### §5 Two-point non-degeneracy
- **Lemma 5.3** (Bargmann–Fock facts) VALID.
- **Lemma 5.2** VALID. I rechecked the divided-difference identity $\det\operatorname{Cov}(U_0,U'_\rho)=12^{-2}\rho^{2m+6}\det G_d(\rho)$. The bound
  $\|G_d(\rho)-G_d(0)\|\le C_4\rho$ is uniform by Lemma 3.1(a) with $k\le8$. The Courant–Fischer step for $\hat\sigma_2$ (the pencil $S'$ versus
  $A'\le2I$) is correct. The numerics in §6 reproduce the predicted limit
  $\det\hat S/\rho^{10}\to\det G_{BF}(0)/144=1/12$ for $m=2$, and $\hat\sigma_2/\rho^2\to1$.
- **Prop. 5.1** VALID WITH FIXES:
  - F1: in (a), $\|A_x-I\|\le\frac12$ does not give $\det\operatorname{Cov}(\nabla F_x(0)\mid F_x(0))\in[\frac12,2]$ for $m\ge2$ (only $[2^{-m},(3/2)^m]$).
  - F2: in (b), "(I4) with $k=2$" gives an extra factor $d^{(2-a-b)/2}$ on the entries with $a+b<2$; apply (I4) with $k=a+b$ per entry.
  - F3: the far range for points in different components needs $d_X$, see above.
  - The middle range is correct: $\det\Sigma_1\ge\frac14\det G_d(v)$ via the chart transition $I+O(1/d)$ and the frame sign, and $\hat\sigma_1\ge\det\hat S$
    because all $\hat\sigma_i\le1$. The numerics in §6 show that some threshold $d_1$ is genuinely needed: for $\mathcal O(2,4)$ on
    $\mathbb CP^1\times\mathbb CP^1$, $\det\hat S\equiv0$ along a coordinate direction.

### §6 Discriminant and pivotal identity
- **Lemma 6.1** VALID: $W$ is a vector bundle of rank $D-m-1$ by Prop. 5.1(a); implicit function theorem; $\nabla c=c_d^{-1}Y(p)\ne0$; compactness for
  $C_0(\xi)\subset\{p(\xi)\}$.
- **Lemma 6.2** VALID: $J_F=|\det H|\det\Gamma^{1/2}$ with $\Gamma$ the inverse Schur complement. For Kostlan $\Theta\equiv1$, and the non-identity one-point
  covariance is handled correctly.
- **Cor. 6.2′** VALID (in (a), "$\Theta\ge\frac12$" becomes $\Theta\ge c_m$ under F1).
- **Lemma 6.3** VALID: full rank $2m+2$ at every pair of distinct points by Prop. 5.1(d), so $W_2$ is a $(D-2)$-manifold.
- **Lemma 6.4** VALID: one Morse ball, cases $(\alpha)$–$(\delta)$ of [KV] Step 4 applied once, $|J|\le1$, and index 0 gives $N_-=N_++1$; the sign rule
  makes $J\nu$ well defined. This is the trig-variance situation (one ball, jump $\le1$), not the Kostlan antipodal pair.
- **Lemma 6.5** VALID: the list of properties used by [KV] Lemma 3.6 (= N096 Lemma 3.6) is complete; I checked it against [KV] §3.
- **Theorem P** VALID: [KV] §4 uses no polynomial or spherical structure, only boundedness of $N$, the BV structure, the heat identity and Mehler.
  $|\langle\nu(\xi),\nu(\eta)\rangle|=\hat K$ by Lemma 3.3(d).
- §6 reduces to connected $X$. That is fine, but $\mathbb RX$ may still be disconnected (R6, F3).

### §7 Proof of Theorem A
- **Lemma 7.1** VALID (coarea, proved in N096).
- **Prop. 7.2** VALID. I recomputed the constant:
  $\sqrt{\det TT^*}\,p_{TW}(0)=(2\pi)^{-(m+1)}\prod_i(1-t^2+t^2\hat\sigma_i)^{-1/2}$, since $\det\Sigma_t=\det A_p\det A_q\det(I-t^2C^TC)$.
- **Lemmas 7.3, 7.4** VALID; the time integral uses only $\hat\sigma_2$.
- **Theorem A** VALID WITH FIXES. It inherits F1–F3, with no change to the argument. $d<d_1$ is handled by Lemma 4.1, which is needed (§6, torus with $d=2$).

### §8 Proof of Theorem B — VALID WITH FIX F3
- **Steps 1–8**: the exact decomposition $X=X_1+\delta\sum\zeta_j\hat Y(p_j)$ ($\|G\|\le\frac54$ from (3.4), $\Gamma_1\ge\frac12I$), the Hoeffding projection, the level-0 local
  minimum event and the chart-only Step 6 all transplant [KVL-B] faithfully. No antipodal sites are needed.
- **Claim 8.1** VALID. The null set $Z_i=\{E_d(\cdot,p_i)=0\}\cap\mathbb RX$ is null because, in a holomorphic frame, the coefficient is holomorphic and not
  identically zero, and $\mathbb RX$ is totally real of maximal dimension. Cor. 6.2′(c) and the projection argument replace the semialgebraicity of
  $\Delta$ used in [KVL-B] Claim 4.1.
- **Lemma D′** VALID: the 2-jet covariance of the background is within $C/d+C\delta^2$ of Bargmann–Fock for $|v|\le1$, uniformly over admissible
  site configurations, by Lemma 3.1(a) and (3.4).
- **(E1), (E2)** VALID. R4: "real-analytic paths" should read "smooth paths", since $h$ is only $\mathcal C^\infty$; only $\mathcal C^3$ is used.

### §9 Corollaries — C: VALID WITH FIX F4 (numbering only); D: VALID
The $\mathbb Z/2$ exact-sequence formula for nodal domains was checked. On $\mathbb RP^2$ it gives $\Omega=N_n+1-\mathbf 1\{n\text{ odd}\}$, confirmed on
samples in §6.

### §10 Kostlan comparison
- **K1** VALID.
- **K2** VALID. The tree/Brouwer argument gives the same conclusion independently: for odd $n$ the antipodal involution of the domain tree inverts exactly
  one edge; for even $n$ it fixes exactly one vertex.
- **K3** VALID ($S^1\times S^{m-2}$ is connected for $m\ge3$; multiply by $|x|^{n-4}$ for even $n\ge4$).
- **K4** is open and not used.

## 3. Kostlan properties used by the transplanted proofs, and their replacements

| Property used in [KV] / [KVL-B] / trig-variance | Where used | Replacement in constructor_A | Status |
|---|---|---|---|
| Antipodal symmetry $f(-u)=(-1)^nf(u)$ | jump $\le2$ (an antipodal pair of singular points on $\Delta_{reg}$); the near-antipodal region of the 2-point integral ($\lvert(x\cdot y)^n\rvert=1$ at $y=-x$); the antipodal copy of each bump in [KVL-B] (jump $\pm2$) | Lemma 6.4: one singular point, jump $\le1$ (trig-variance version); far range by decay (I4); bumps with jump $\pm1$ | valid (with F3 for cross-component pairs) |
| Milnor's bound $N\le C_mn^m$ (polynomials) | $N\in L^\infty$ in the BV lemma and continuity of $\Phi$ | Lemma 4.1 (Hardt), finiteness for each fixed $d$ | valid |
| Explicit kernel $(x\cdot y)^n$, closed formulas for $\hat S,\hat\sigma_i$ | [KV] §§5–6, [KVL-B] Lemma C | Prop. 5.1 from (I3)/(I4): jet-Gram near the diagonal, Bargmann–Fock and compactness in the middle, decay far away | valid (F1, F2, F3) |
| Exact one-point stationarity $A_x=I$ | Jacobian in (★), constants in Prop. 7.2 | $\Theta(p)$ in (★); $A_x=I+O(1/d)$ | valid (F1) |
| Isotropy (kernel depends only on the angle) | reduction of the 2-point integral to one variable | uniform-in-$x$ bounds plus shell/packing estimates on $(\mathbb RX,g_d)$ | valid |
| Non-degeneracy for every $n\ge3$ | Theorem A for all $n$ | $d\ge d_1$ (not effective); $d<d_1$ by Lemma 4.1 | valid; the threshold is necessary (§6) |
| Semialgebraic $\Delta$ ([KVL-B] Claim 4.1) | transversality of the bump path | Claim 8.1 (null $Z_i$, Cor. 6.2′(c)) | valid |
| Peak sections $(c\cdot x)^n$ | bumps | Bergman peak sections $\varphi_q$ (Lemma 3.3) | valid (F3) |
| $\mathbb EN\asymp n^{m/2}$ (Kostlan) | Corollary C | [GW16, Thm 1.1], [GW14, Cor. 1.3] | valid (F4) |
| Nodal domains: $V=N+1$ on $\mathbb S^m$ (Alexander duality) | item (2) analogue | Corollary D ($\mathbb Z/2$ homology of $\mathbb RX$) | valid |
| N096 identity | Theorem P | identical; uses no ensemble structure | valid |

## 4. Required fixes

- **F1 (Prop. 5.1(a); §6 definition of $\Theta$; Cor. 6.2′(a); the "$\Theta\ge\frac12$" in the proof of Theorem A).** Replace
  "$\|A_x-I\|\le C_1/d\le\frac12$ … $\in[\frac12,2]$" by "$C_1/d\le\frac1{2m}$". Then the Schur complement $\operatorname{Cov}(\nabla F_x(0)\mid F_x(0))$ has
  its eigenvalues in $[1-\frac1{2m},1+\frac1{2m}]$: its inverse is a compression of $A_x^{-1}$, whose eigenvalues lie in
  $[(1+\frac1{2m})^{-1},(1-\frac1{2m})^{-1}]$. So its determinant lies in $[\frac12,e^{1/2}]\subset[\frac12,2]$ by Bernoulli's inequality, and
  $\frac12I\le A_x\le2I$ still holds. Alternatively, state $\Theta\in[2^{-m},(3/2)^m]$ and carry that constant. Only two-sided bounds are used.
- **F2 (Prop. 5.1(b)).** Replace "(I4) with $k=2$ bounds them by $Ce^{-C'\rho}$" by "(I4) with $k=a+b$, applied to each entry, bounds them by
  $Ce^{-C'\rho}$". The entries are $c_d^{-2}d^{-(a+b)/2}\nabla^a\nabla^bE_d$, and the $\mathcal C^k$ bound carries $d^{m+k/2}$.
- **F3 ((I4), Lemma 3.3(c)–(d), (3.4), far range of Prop. 5.1, the far integral of Theorem A, (E2)).**
  - State (I4) with the distance $d_X$ of $(X,g)$ between points of $\mathbb RX$, as in [MM15, Thm 0.1]; delete the parenthesis on comparability.
  - Add: $d_X=\rho_g$ below the injectivity radius of $X$ ($\mathbb RX$ is totally geodesic), so all chart statements are unchanged.
  - Add: $\rho_g\le K\,d_X$ on each component, so the decay holds with $c_*=C'/K$ there.
  - Add: across components, $d_X\ge\delta_0>0$, which gives a factor $e^{-C'\sqrt d\,\delta_0}$. This factor beats every polynomial factor (at most
    $Cd^{m/2}$ sites, volumes at most $Cd^{m/2}$). So the far range of Prop. 5.1 holds for cross-component pairs once $d_1$ is large, (3.4) holds for
    $d\ge d_0(R)$, and the far integral in Theorem A gains at most $Cd^me^{-C'\sqrt d\,\delta_0}\le C$.
- **F4 (sheet text and bibliography).** Cite "\cite[Theorem~1.1]{GW16}" (the journal numbering; it is "Theorem 1" in arXiv:1207.1579). Complete the
  bibitems: GW16, J. Eur. Math. Soc. **18** (2016), no. 4, 733–772; MM15, Math. Ann. **362** (2015), no. 3–4, 1327–1347. "[GW14, Corollary 1.3]" is
  correct for the journal and needs no change. (Issue and page data checked against the published headers and Letendre's bibliography.)
- **F5 (item number).** The N094 sheet already has items (1)–(4) (working tree, 07:16 PT; item (4) is the trigonometric lower bound). The proposal
  becomes **item (5)**. In the text, "(1) and (4) are proved independently" becomes "(1) and (5) …". The audit-record line and the summary in the sheet
  header must name item (5).

## 5. Optional remarks

- **R1.** For (I4), cite the holomorphic-case theorem of [MM15, §4.1] (number 4.1 in the arXiv text) instead of Thm 0.1 plus Kodaira vanishing. The
  content is the same.
- **R2.** For (I3), mention that DLM's arXiv statement is "Theorem 3.18′" and that only an $o(1)$ error is used.
- **R3.** Extend the parallel-frame fact explicitly to unit sections of $\mathbb RL^d$ over connected open subsets of $\mathbb RX$ (they equal $\pm\zeta_x$).
- **R4.** In the Kac–Rice tools of §8, replace "real-analytic paths" by "smooth paths".
- **R5.** Drop the unused Tarski–Seidenberg sentence in (I6).
- **R6.** In §6, after reducing to connected $X$, add "($\mathbb RX$ may still be disconnected)".
- **R7.** A sentence noting that the threshold $d\ge d_1$ cannot be removed: for $\mathcal O(2,4)$ on $\mathbb CP^1\times\mathbb CP^1$ the restriction to a
  coordinate circle lies in the 3-dimensional space of binary quadrics, so the two-point 1-jets are dependent (§6). This shows that Lemma 4.1's role for
  small $d$ is not cosmetic.
- **R8.** The constructor's "no code" status can now point to `code_audit_A/` for the numerical evidence.

## 6. Independent numerics (evidence only)

All runs used `nice -n 10` and one core; outputs are in `code_audit_A/`, each under 13 kB.

**(N1) Near-diagonal two-point non-degeneracy** (`two_point_nondeg.py`, 80-digit arithmetic, output `results_two_point.txt`). Covariances were built
directly from the ambient kernels in rescaled units, for $m=2$:
- Kostlan on $\mathbb RP^2$ from $(x\cdot y)^n$;
- $\mathcal O(d,2d)$ on $\mathbb CP^1\times\mathbb CP^1$ (real locus a torus; kernel $\cos^d(\theta_1-\phi_1)\cos^{2d}(\theta_2-\phi_2)$, each factor
  rescaled by its own degree; several directions);
- the Bargmann–Fock limit.

The table gives $\det\hat S/\rho^{10}$ ($2m+6=10$) and, in brackets, $\hat\sigma_2/\rho^2$:

| $\rho$ | BF | Kostlan $n=3$ | $n=10$ | $n=100$ | $n=10^5$ | torus $d=2$, dir. $0°$ | torus $d=5$, $0°$ / $45°$ | torus $d=1000$, $0°$ / $45°$ |
|---|---|---|---|---|---|---|---|---|
| $10^{-3}$ | 0.083333 (1.000) | 0.00823 (0.667) | 0.0486 (0.900) | 0.0792 (0.990) | 0.08333 (1.000) | $0$ (degenerate) | 0.0320 / 0.0515 | 0.0830 / 0.0831 |
| $10^{-1}$ | 0.0821 (0.995) | 0.00817 (0.665) | 0.0480 (0.896) | 0.0781 (0.985) | 0.0821 (0.995) | $0$ | 0.0316 / 0.0509 | 0.0818 / 0.0819 |
| $1$ | 0.0200 (0.632) | 0.00399 (0.507) | 0.0143 (0.600) | 0.0194 (0.629) | 0.0200 (0.632) | $0$ | 0.0106 / 0.0148 | 0.0200 / 0.0200 |

- The Bargmann–Fock limit $1/12$ equals $\det G_{BF}(0)/144$ with $\det G_{BF}(0)=12$, computed independently from Gaussian moments. This is exactly the
  constant structure of Lemma 5.2.
- For Kostlan, $\hat\sigma_2/\rho^2\to1-1/n$ and $\hat\sigma_1/\rho^6\to1/24$ (BF).
- The values stay bounded away from $0$ for every computed $n\ge3$, and for the torus for every computed $d\ge5$ and direction.
- For the torus with $d=2$ the jets are dependent along the coordinate direction at every distance (binary quadrics, a 3-dimensional space), so a threshold
  $d_1$ is necessary.

**(N2) Middle and far range** (`scan_far_range.py`, output `results_far_range.txt`). The minimum of $\det\hat S$ over pairs at rescaled distance
$\ge r_0$ (all separations in $\mathbb RP^2$, resp. the torus) is:
- for $r_0=0.5$: $7.2\cdot10^{-6}$ (Kostlan $n=3$) to $4\cdot10^{-4}$ ($n=1000$, grid-limited); $1.1\cdot10^{-5}$ to $8.3\cdot10^{-5}$ (torus,
  $3\le d\le50$);
- for $r_0=2$: $\ge0.48$ in all cases with $n\ge3$, $d\ge3$;
- the torus with $d=2$ gives $0$.

The minimum sits at or near the inner edge $\rho\approx r_0$, as expected from Prop. 5.1(d).

**(N3) K1/K2 on samples** (`k2_samples.py`, output `results_k2.txt`). Kostlan polynomials on $\mathbb S^2$ were sampled on an antipodally symmetric
latitude–longitude grid ($240\times480$). Nodal domains were labelled with a union-find, and the domain adjacency tree was built (its edges are the
zero-set components). 300 samples were taken for each $n\in\{4,5,8,9,14,15,24,25\}$, 2400 in all, and the following held in every sample:
- the tree check $\#\text{edges}=\#\text{domains}-1$;
- the antipodal map acts consistently on domains;
- the number of self-antipodal components is $\mathbf 1\{n\text{ odd}\}$ (K2);
- the number of self-antipodal domains is $\mathbf 1\{n\text{ even}\}$;
- $\Omega(\mathbb RP^2)=N_n+1-\mathbf 1\{n\text{ odd}\}$ (K1).

The empirical $\operatorname{Var}N_n$ was $0.248, 0.337, 0.624, 0.777, 1.249, 1.115, 1.962, 2.217$ (same order of $n$). Through
$\operatorname{Var}N(f_n)=4\operatorname{Var}N_n$ this gives $\operatorname{Var}N(f_n)/n\approx0.33$ and $0.35$ at $n=24,25$, consistent with the
sheet's "$\operatorname{Var}N/n\approx0.35$–$0.40$ on $\mathbb S^2$".

## 7. Literature check and novelty verdict

**Verdict: AGREE — new as far as we can tell.** I found no bound of order $d^{m/2}$, upper or lower, for $\operatorname{Var}N_d$, and no variance bound for
$N_d$ with any power saving over $d^m$, for random real algebraic hypersurfaces of a real projective manifold of dimension $m\ge2$. Nuance: for Kostlan
curves in $\mathbb RP^2$, item (5) is equivalent to item (1) through K2 ($\operatorname{Var}N(f_n)=4\operatorname{Var}N_n$). For Kostlan in $\mathbb RP^m$,
$m\ge3$, it is new as a statement, and its proof is the same as (1) without the antipodal pair. The novelty is the general $(X,L,h)$: the uniform two-point
non-degeneracy of the rescaled Bergman kernel down to the diagonal, and the transplant of both proofs. The credit paragraph of §11 (BMM25 route, NS20
blinking circles in the form of [KVL-B], DLM/MM inputs via [Let19, §3]) is accurate.

**What the literature contains (read at least at the level of statements):**
- Expectation only: GW14, GW16, Fyodorov–Lerario–Lundberg (1404.5349), Lerario–Lundberg (1212.3823), Kişisel–Bayraktar (2604.18350; expected numbers of
  long components and nests; a lower bound for a separation probability).
- Variance of volume and linear statistics (local functionals): Letendre (1608.05658), Letendre–Puchol (1707.09771).
- Local functionals and moments: Ancona–Letendre (2307.10659), Ancona–Gass–Letendre–Stecconi (2501.10226), Stecconi–Todino (2607.09946).
- Components of nodal and excursion sets on Euclidean space or the sphere, but not on general real algebraic manifolds:
  - counts and their fluctuations: NS20 (2006.07730), BMM (1908.10708, 2205.09085, 2303.07823), McAuley (2601.04002), Priya (2012.10302);
  - the giant component: Muirhead–Wigman (2406.09659);
  - limit theorems for other topological functionals: Hirsch–Lachièze-Rey (2411.11429), Cheng–Liu–Shao–Xu (2610.37240), Beliaev–Hegde
    (2606.15630, "Excursion Fluctuations and Spectral Universality in Gaussian Fields").
- Big line bundles: Ancona–Cao (2610.24134; an invariant from asymptotic total Betti numbers; in the real case, existence of hypersurfaces with large
  total Betti numbers).
- Complex zeros, not real components: Bayraktar–Bojnik (2611.31280).

**Searches** (all times PT; counts are the totals reported by the server):
1. 07:08 — arXiv `id_list` for the 26 identifiers cited in constructor §11 (including the 2026 preprints 2601.04002, 2604.18350, 2606.17665,
   2607.09946, 2610.24134, 2610.37240, 2611.09459). All exist, with titles and authors matching the constructor's descriptions.
2. 07:09–07:11 — arXiv API, sorted by date:
   - `abs:"connected components" AND abs:variance AND abs:"real algebraic"` (0);
   - `abs:"number of connected components" AND abs:variance AND abs:random` (6);
   - `abs:"Betti numbers" AND abs:variance AND abs:random` (9);
   - `abs:"nodal domains" AND abs:variance` (1);
   - `abs:"real projective manifold"` (15);
   - `abs:Kostlan AND abs:variance` (7);
   - `abs:"Bergman kernel" AND abs:nodal` (1);
   - `abs:"random real hypersurfaces"` (4);
   - `abs:"random real algebraic" AND abs:components` (4);
   - `abs:"line bundle" AND abs:"connected components" AND abs:random` (1);
   - `abs:"nodal components" AND abs:variance` (1);
   - `abs:"fluctuations" AND abs:"number of nodal"` (4);
   - `abs:"Kostlan" AND abs:"nodal"` (4);
   - `abs:"real algebraic" AND abs:"central limit theorem" AND abs:random` (1);
   - author queries, as "total, number of most recent entries scanned":
     - `au:Gayet` (27, all), `au:Welschinger` (36, all), `au:Stecconi` (26, all), `au:Wigman` (60, all), `au:Kisisel` (15, all), `au:Puchol` (13, all),
       `au:Sarnak AND abs:nodal` (4, all), `au:Lachieze_Rey` (1);
     - `au:Letendre` (257, 40; mostly a namesake in another field), `au:Lerario` (91, 60), `au:Sodin` (104, 40), `au:McAuley` (382, 30),
       `au:Muirhead` (150, 40), `au:Beliaev` (56, 40), `au:Belyaev` (1418, 10), `au:Diatta` (49, 20), `au:Rivera_A` (59, 30), `au:Bayraktar` (355, 40);
     - `au:Ancona_M`, `au:Gass_L` and `au:Nazarov_F AND abs:nodal` gave 0 (wrong name format; redone in item 3).

     Each list was filtered by the keywords variance / fluctuation / concentration / central limit / Betti / components / nodal domain.
3. 07:11–07:12 — arXiv API:
   - `au:Letendre_T` (0), `au:Ancona` (126, 40 scanned), `au:Gass` (77, 30 scanned), `au:Nazarov AND abs:nodal` (5), `au:Rivera AND abs:Gaussian` (29);
   - `abs:"real algebraic" AND abs:"nodal" AND abs:random` (2);
   - `abs:"Betti numbers" AND abs:"random real"` (5);
   - `abs:"real locus" AND abs:random AND abs:components` (0);
   - `abs:"Bargmann-Fock" AND abs:components AND abs:variance` (1);
   - `abs:"number of components" AND abs:"real algebraic"` (1);
   - `abs:"Kostlan" AND abs:"components"` (10);
   - `abs:"random real" AND abs:"variance"` (10).
4. 07:12–07:15 — citation lists from a public citation-graph service: works citing GW16 (67), GW14 (60), NS20 (14), BMM22 (17) and BMM25 (3),
   filtered by title keywords. The one unfamiliar hit, arXiv:2511.02784 (Alon–Mikulincer–Urschel, nodal counts for orthogonally invariant matrix
   ensembles), is unrelated. The list for Letendre (TAMS 2019) was rate-limited. So were all queries to a second open bibliographic database, which
   returned only the work identifiers of GW14 and GW16.
5. 07:15–07:16 — web searches:
   - "variance of the number of connected components of random real algebraic hypersurfaces real projective manifold";
   - "Kostlan random polynomials variance number of nodal components real projective space order d^{n/2} 2026";
   - "fluctuations number of components zero set random real sections ample line bundle Bergman kernel variance lower bound";
   - "Gayet Welschinger "Lower estimates for the expected Betti numbers of random real hypersurfaces" J. London Math. Soc. 90 (2014) 105-120 Corollary".

   One search summary claimed a variance of order $d^{n/2}$ for the component count of curves with a central limit theorem "by Dalmao and
   Ancona–Letendre". Its cited source was Letendre–Puchol (1707.09771, volumes and linear statistics). The Dalmao and Ancona–Letendre results concern real
   zeros in dimension one, where components are points. Discarded.
6. 07:00 — three web searches for the BCR theorem numbers (§2, (I6)).

## 8. Answers to the constructor's attack list (§13)

1. Lemma 3.1(a)/5.2: the conversion is per order $k\le8$ with uniform constants. The covariance of $F_x$ is exactly the (I3) kernel read in the real normal
   trivialization ((I1)+(I2)). Lemma 5.2's constant is confirmed numerically.
2. Parallel-frame fact / Lemma 3.2: correct (R3).
3. Lemma 6.2 and Prop. 7.2: the Jacobian and its cancellation against $\sqrt{\det TT^*}$ are correct (recomputed).
4. Theorem P / Lemma 6.5: complete list; correct.
5. Claim 8.1: correct.
6. Lemma 4.1: correct.
7. Lemma D′ (D0): correct.
8. (I5): GW14 is Cor. 1.0.3 (arXiv) / Cor. 1.3 (journal), both confirmed. GW16 is Theorem 1 (arXiv) / **Theorem 1.1** (journal), see F4. The Morse
   number to $b_0$ step is correct.
9. K3: correct.

Additional defects found outside the list: F1, F2, F3, F5.

## 9. Sheet text I would accept (N094, new item (5))

To be inserted in "Our progress" after item (4), with matching bullets in "Proof in brief", "Novelty and credit" and "What remains". Status label for
the item until its blind reconstruction is in: "claimed, audit pending".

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

% Proof in brief, new bullet:
\item \emph{Real algebraic manifolds} (item (5)). Both proofs of (1) carry over, with the Bergman kernel of $(L^d,h^d)$ in place of
$(x\cdot y)^n$. In normal charts of radius $R\,d^{-1/2}$ and real normal trivializations, the normalized Bergman kernel is
$C^k$-close to the Bargmann--Fock kernel $e^{-|u-v|^2/2}$ (Dai--Liu--Ma) and decays like $e^{-c\sqrt d\,\mathrm{dist}_X}$, with the
distance of $X$ (Ma--Marinescu). The two-point non-degeneracy of $(s_d,\nabla s_d)$, uniform in $d\ge d_1$, follows: near the diagonal
from a divided-difference computation at the Bargmann--Fock limit, in the middle range from Bargmann--Fock non-degeneracy and
compactness, and far away from the decay. There is no antipodal symmetry, so the regular part of the discriminant has one singular
zero and the jump is at most $1$. Finiteness of $N_d$ for each $d$, in particular for $d<d_1$, comes from Hardt's triviality
theorem. For the lower bound, the bumps are the Bergman peak sections at the sites, and one bump near a non-degenerate level-zero
local minimum of the background creates or removes exactly one oval.

% Novelty and credit, new bullet:
\item Item (5): we found no bound of the order $d^{m/2}$, upper or lower, for $\operatorname{Var}N_d$ on a real projective manifold,
including Kostlan's hypersurfaces of $\R P^m$, in the literature (searches of Dec.~21, 2026). Known results concern the expectation
\cite{GW14,GW16} and the variance of the volume and of linear statistics of $Z(s_d)$ \cite{Let19}. The Bergman inputs are
\cite{DLM06,MM15}, in the form collected in \cite[Section~3]{Let19}. New are the two-point non-degeneracy of the rescaled Bergman
kernel uniformly down to the diagonal, and the transplant of both proofs of (1).

% What remains, new bullet:
\item For real algebraic manifolds: the existence of $\lim_d d^{-m/2}\operatorname{Var}N_d$ and a central limit theorem; effective
constants; for $m\ge3$, an exact relation between the counts on $\mathbb S^m$ and on $\R P^m$ for Kostlan's ensemble.

% Header summary ("Our progress:" line), append:
% ...; for random real algebraic hypersurfaces of a real projective manifold of dimension $m\ge2$ (Kostlan's hypersurfaces of
% $\R P^m$ included), $\operatorname{Var}N_d\asymp d^{m/2}$ (item (5)).

% Audit record, to be appended: item (5): \texttt{targets/algebraic-variance/AUDIT.md}.

% New bibliography entries:
\bibitem{GW14} D.~Gayet, J.-Y.~Welschinger, \emph{Lower estimates for the expected Betti numbers of random real hypersurfaces},
J.\ London Math.\ Soc.\ (2) \textbf{90} (2014), 105--120; arXiv:1303.3035.
\bibitem{GW16} D.~Gayet, J.-Y.~Welschinger, \emph{Betti numbers of random real hypersurfaces and determinants of random symmetric
matrices}, J.\ Eur.\ Math.\ Soc.\ \textbf{18} (2016), no.~4, 733--772; arXiv:1207.1579.
\bibitem{Let19} T.~Letendre, \emph{Variance of the volume of random real algebraic submanifolds}, Trans.\ Amer.\ Math.\ Soc.\
\textbf{371} (2019), no.~6, 4129--4192; arXiv:1608.05658.
\bibitem{DLM06} X.~Dai, K.~Liu, X.~Ma, \emph{On the asymptotic expansion of Bergman kernel}, J.\ Differential Geom.\ \textbf{72}
(2006), no.~1, 1--41; arXiv:math/0404494.
\bibitem{MM15} X.~Ma, G.~Marinescu, \emph{Exponential estimate for the asymptotics of Bergman kernels}, Math.\ Ann.\ \textbf{362}
(2015), no.~3--4, 1327--1347; arXiv:1310.3776.
```

Optional addition to the sheet's "Numerics" paragraph: "In 2400 samples of Kostlan's ensemble on $\mathbb S^2$ ($4\le n\le25$) the identity
$N(f_n)=2N_n-\mathbf 1\{n\text{ odd}\}$ held in every sample."

## 10. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 06:45:13 — start; md5 and line count of the audited file confirmed; role file read.
- 06:45:31 — constructor file read in full (883 lines); skeleton written.
- 06:46–07:00 — transplanted sources and audit records read; third-party sources fetched to `/tmp/algvar_audit/`; (I1)–(I6) checked; interim results
  saved at 07:01.
- 07:03 — `two_point_nondeg.py` run (0.4 s); 07:05 — `scan_far_range.py` run (2 min); 07:08 — `k2_samples.py` run (2 min, 2400 samples).
- 07:08–07:16 — literature searches (§7); journal numbering of GW14/GW16 checked; N094 sheet (working tree) and N096 sheet read; item (4) of N094 found
  to be taken (F5).
- 07:19 — §§6–7 of the constructor reread for the uses of $\Theta$ and the distance; full audit written.
- 07:20–07:29 — every number, citation and attribution in this file rechecked against the code outputs, the saved search results, the source texts and
  the constructor's wording; corrections made (search counts, line numbers, Gram bound $\frac54$, Lemma D′ error term, one search-summary source).
  File final.
