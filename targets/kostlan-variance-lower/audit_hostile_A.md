Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `kostlan-variance-lower`, problem N094, lower bound)

**Version audited:** `targets/kostlan-variance-lower/constructor_A.md`, md5 `9687cdbf863a8bdb32bb76748b78cacd`, 737 lines, and its code
`targets/kostlan-variance-lower/code_A/` (`bigbump_s2.py`, `capcount_s2.py` and their four output files). Line numbers below refer to this version.

**Files read for this audit:** `targets/ROLES.md`; the target file (all of it, twice); `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`;
KV = `targets/kostlan-variance/constructor_A.md` (§2, Lemma 3.5′ with 3.5′.E and 3.5′.G) and `targets/kostlan-variance/AUDIT.md`;
KLT = `targets/kostlan-lower-tail/constructor_A.md` (Cor. 7.3, Lemma 8.4, §9.2, Lemma 10.2, Lemma 11.1). Not opened (independence):
`blind_statements_A.md`, any `blind_reconstruction*` file, any `code_blind*` directory, `targets/SEVENTH_PASS_CANDIDATES.md`.
Third-party sources (NS20, BMM24, HLR24, McA26 and the papers listed in item 8) were read in `/tmp` only.

## Status
**FINAL** (started 03:32 PST, final save 04:15 PST, Mon Dec 21, 2026). Overall: Theorems 1 and 2 VALID; Theorem 3 and Proposition 4 VALID WITH
FIX F2; four minor fixes (F1–F4), none affecting the proof of Theorem 1; novelty: NEW AS FAR AS WE CAN TELL.

---

## Verdicts

| # | Item | Verdict |
|---|---|---|
| 1 | Theorem 3 (accounting inequality), Lemma 5.2 vs KV Lemma 3.5′ and KV AUDIT.md, Lemma 5.3, bookkeeping outside $B$ | **VALID WITH FIXES** (F2) |
| 2 | Lemma 5.1 (components meeting a ball) | **VALID** |
| 3 | Corollary 6.3 (genericity), with Lemmas 6.1–6.2 | **VALID** |
| 4 | §7, Lemmas 7.1–7.5 (Kac–Rice bounds, radially steep bump) | **VALID WITH FIXES** (F4: ledger row only; the lemmas and their proofs are correct) |
| 5 | §8, Lemmas 8.1–8.3 (chart, bump, local mean count), exact KLT hypotheses | **VALID WITH FIXES** (F1: restatement of KLT 9.2(c) only) |
| 6 | §9: parameters, terms (I)–(IV), quantifier order, no $c$-dependence, (IV) for $h_\xi\overset d=f_n$ | **VALID** |
| 7 | §§3–4: Gram bound with antipodes, decomposition, independence, Hoeffding, Lemma 4.2 | **VALID** |
| 8 | Novelty and credit; §10 overclaim check | **NEW AS FAR AS WE CAN TELL**; credit accurate; one overclaim in §1 Remarks (F3) |

**Overall verdict.**
- **Theorem 1: VALID.** The chain Theorem 1 ⇐ Lemmas 3.1, 3.2, 4.1, 4.2 + Theorem 2 has no gap.
- **Theorem 2: VALID.** It uses Theorem 3 only on $M=\mathbb S^m$ with $\iota(x)=-x$, where Lemma 5.2 applies verbatim, plus Corollary 6.3, Lemmas 7.2–7.5, 8.1–8.3.
- **Theorem 3: VALID WITH FIX F2** (a citation repair in the general-$(M,\iota)$ clause; the bound and its proof are unchanged).
- **Proposition 4: VALID WITH FIX F2** (it is stated in the setting of Theorem 3).
- None of the four fixes affects the proof of Theorem 1 (F1 strengthens a restated hypothesis that is satisfied where it is used; F2–F4 touch a
  clause, remarks and a ledger row that the proof does not use). The constants $c_m,n_0(m)$ are ineffective (R1).

## Required fixes (all minor, fully specified)

- **F1 (§2, "Counts", item (c), line 129).** The restatement of KLT 9.2(c) reads "if $u\in C^1(\bar U)$, $|u|+|\nabla u|>0$ on $\bar U$ …". KLT 9.2(c) is
  stated and proved for $u\in C^2$. Replace "$u\in C^1(\bar U)$" by "$u\in C^2$ on a neighbourhood of $\bar U$". No consequence: 9.2(c) is used only
  in Lemma 8.3, with $u=F_{BF}\in C^\infty$ and $v=h_n$ (only $\sup_{\bar U}|v-u|$ small is needed of $v$, as in KLT).
- **F2 (proof of Theorem 3(a), lines 281–284).** In the symmetric case on a general closed $M$ with a fixed-point-free isometric involution $\iota$, the
  proof invokes Lemma 5.2, whose symmetric clause is stated only for $M=\mathbb S^m$, $\iota(x)=-x$ (line 246). Replace "Lemma 5.2 applied to
  $\varphi_0=\gamma_{s_i}$, $k=k_*$" by "the non-symmetric clause of Lemma 5.2 (any closed $M$; $C_0=\{x:Z(s_i,x)=0\}$, finite by (G-ii)) applied to
  $\varphi_0=\gamma_{s_i}$, $k=k_*$". It gives exactly the bound used, $|N(\gamma_{s_i+\kappa})-N(\gamma_{s_i-\kappa})|\le\#\{x:Z(s_i,x)=0\}$; the
  sentence about pairs $\pm p$ may stay as a remark. (Alternative: state the symmetric clause of Lemma 5.2 for any closed $M$ with a fixed-point-free
  isometric involution; the proof is unchanged.) Theorems 1–2 are unaffected.
- **F3 (§1, Remarks (1)–(3), lines 99–103).** Remark (1) says the $m=1$ analogue "gives $\operatorname{Var}\ge c\sqrt n$", but §10.1 and ledger row
  R10.1 tag it "conditional … sketch, not claimed". Reword: "(1) … the same scheme, with Rolle's theorem replacing Lemma 5.1 and jump $4$ instead of
  $2$, *would give* $\operatorname{Var}\ge c\sqrt n$ (sketch, not claimed; §10.1), matching the known order [Dal15]." In Remark (2) replace "gives" by
  "would give … (sketch, not claimed; §10.2)". In Remark (3) replace "fails at step (i) and at step (iii)" by "fails at step (i) (rank obstruction,
  §10.3) and, heuristically, at step (iii)", matching the tag of §10.3.
- **F4 (§0, ledger row L7.4, line 36).** The row says the Lemma 7.3 integral over $B(0,R)$ is $\le C_m(1+R^{m-1})$ "when $TR^{m+2}e^{-R^2/2}\le1$".
  That is the wrong hypothesis. Lemma 7.4 (line 387) assumes $T\ge1$ and the *lower* bound $T\ge e^{R^2/2-1}R^{-(m+2)}$, and with only the ledger's
  upper bound the claim is false: for $T=1$ the integral is of order $R^m$ (numerically $I(1,R)/R^m\to3.14,\ 4.19,\ 4.93$, the unit-ball volumes,
  for $m=2,3,4$; Table C). Replace by "when $T\ge1$ and $T\ge e^{R^2/2-1}R^{-(m+2)}$ (constant $C(m,\lambda)$)". §9 uses the correct statement (both
  halves of (9.1) are available there), so the proof is unaffected.

## Recommendations (not required for validity)

- **R1 (constants).** $c_m=\kappa_m\,P(\xi\in[t_1,t_1+1])$ and $t_1\approx e^{R_*^2/2}$ are ineffective, and by the method astronomically small/large.
  A rough extrapolation of Table B ($m=2$): the near-field and boundary terms (II)+(III) are about $11$–$13$ per unit of cap radius, while the gain
  (IV) is at most about $0.11R'^2$ even after the Nazarov–Sodin limit is reached (two caps at the measured density $0.0174$ per unit area), so the
  bound of the proof turns negative only for $R'$ of order $10^2$.
  The sheet should say "ineffective constants" and quote none.
- **R2 (§11, observation (1)).** The remark that $n=400$ shows smaller losses than $n=900$ "by 2–3 standard errors" is present in the constructor's raw
  data, but is not reproduced by an independent exact sampler (Table A: $n=400$ and $n=900$ agree within $0.8$ s.e. for $y\ge10^4$; my $n=400$ values at
  $y=10^8,10^{16}$ are $2.1$ and $2.3$ combined s.e. more negative than the constructor's). It is probably a fluctuation or a grid effect. It is not
  load-bearing; suggest deleting the sentence or adding "(not reproduced in audit A)".
- **R3 (§12, verdict).** Splitting a Gaussian vector by a covariance inequality and the first-order Hoeffding projection are elementary and
  classical. For the sheet, claim novelty for Theorem 1 and for the big-bump lemma (Theorem 2, with Theorem 3 + Proposition 4 as the general
  criterion), and describe the decomposition as an elementary reduction rather than as a separate new result.

---

## Item-by-item report

### Item 1. Theorem 3, Lemma 5.2 (transplant of KV Lemma 3.5′(b)), Lemma 5.3, bookkeeping outside $B$ — VALID WITH FIXES (F2)

*Lemma 5.2 (lines 246–267) versus KV Lemma 3.5′(b) and KV AUDIT.md.* KV's proof uses, and only uses:
- (1) at each singular zero $p$, the Morse model for $g=\varphi_0/k$. This needs exactly $k(p)\ne0$, $\varphi_0(p)=0$, $\nabla\varphi_0(p)=0$ and a non-degenerate Hessian. The computation $\nabla g(p)=0$, $\operatorname{Hess}g(p)=\operatorname{Hess}\varphi_0(p)/k(p)$ (lines 255–257) is right, and $Z(\varphi_\kappa)=\{g=-\kappa\}$ near $p$. With equal parities, $g$ is even and the balls at $\pm p$ carry the same model.
- (2) on $M'=M\setminus\bigcup\operatorname{int}E_i^\pm$: $C^1$ convergence $\varphi_\kappa\to\varphi_0$ and compactness give $\nabla\varphi_\kappa\ne0$ on $Z(\varphi_\kappa)\cap M'$ for small $|\kappa|$. Transversality to $\partial M'$ is the model fact (M1). KV 3.5′.E (Ehresmann for a proper submersion with boundary) needs only that $(x,\kappa)\mapsto\varphi_\kappa(x)$ is smooth with $0$ a regular value on $M'\times I$ and on $\partial M'\times I$. Neither polynomiality nor rotation invariance enters.
- (3) the gluing statement KV 3.5′.G, which is about $b_0$ of a graph whose $W$-side is fixed and whose ball parts depend only on $\operatorname{sign}\kappa$.
- (4) the one-ball switching cases (α)–(δ), which allow the rest of the graph to be arbitrary. So switching the $2q$ (resp. $q$) balls one at a time gives $|\Delta N|\le2q$ (resp. $q$). Several pairs at the same time are therefore covered.

Nothing in (1)–(4) uses $\mathbb S^m$ beyond compactness; the non-symmetric clause on any closed $M$ is justified. KV AUDIT.md records Lemma 3.5′
as VALID and KV as VERIFIED (coordinator verdict 2026-12-21 00:20 PT). The transplant changes only $k_0\mapsto k$ and one pair of balls $\mapsto q$
pairs (or $q$ balls).

*Lemma 5.3 (lines 269–274).* Correct. $\mathcal Z$ is a smooth hypersurface; $\pi|_{\mathcal Z}$ is proper ($M$ compact) and a submersion ($\nabla_xu_s\ne0$);
Ehresmann over an interval.

*Theorem 3(a) (lines 276–284).*
- The set of $s$ at which $\gamma_s$ has a singular zero is closed and misses $\partial I$ by (G-i), so the end intervals extend.
- By (G-ii) the singular times in $I^\circ$ are finite.
- The path is affine, $\gamma_{s_i+\kappa}=\gamma_{s_i}+\kappa k_*$ with $k_*=(1-\chi)k$. The hypotheses of Lemma 5.2 at $s_i$ are exactly (G-ii).
- Summing the jumps gives $|N(h_t)-N(g)|\le\#Z^{-1}(0)$.

The only defect is the citation in the general-involution case (F2). There the
non-symmetric clause already gives the same bound, because $\#C_0=2q$.

*Theorem 3(b)–(c) (lines 286–291), bookkeeping outside $B$.* With $O=M\setminus B$:
- Every component of $Z(g)$ is either contained in $O$ or meets $B$, so $N(g)=N(g;O)+\#\mathrm{meet}(g;B)$.
- $\bar O\subset M\setminus B^\circ$, where $\chi=0$, so $g=h_{s_0}$ on $\bar O$. Locality (KLT 9.2(a), purely topological, valid on any closed $M$; $0$ is a regular value of both functions by (G-i)) gives $N(g;O)=N(h_{s_0};O)$.
- Superadditivity for the disjoint open sets $O,B^\circ$ gives $N(h_{s_0})\ge N(h_{s_0};O)+N(h_{s_0};B^\circ)$.
- Components of $Z(h_{s_0})$ that meet both $B$ and $O$ are simply dropped, which is the right direction.
- (c): a component meeting $B$ meets some ball, and Lemma 5.1 is applied per ball (its hypotheses hold by (G-i)).

Correct.

*Numerical check (Table B).* The inequality of Theorem 3 was tested on $3000$ exact Kostlan samples on $\mathbb S^2$ ($n=400,900$) at three values of
$t$ each, with **lower bounds** for every positive term:
- $|N(h_t)-N(g)|$ in place of $\#Z^{-1}(0)$;
- critical points by gradient winding numbers;
- boundary zeros by sign changes.

There were no violations, and the minimum slack was $36$.

### Item 2. Lemma 5.1 — VALID

Lines 204–244.
- Step (1): a component of $Z(g)$ meeting $B$ contains a component of $Z(g)\cap B$. Step (2) is the same argument on $\partial B$.
- Step (3): locality makes $K$ a component of $Z(g)$, hence a compact connected smooth hypersurface in $B^\circ$. By Jordan–Brouwer, $\bar D_K\subset B^\circ$, since $\mathbb R^m\setminus B^\circ$ is connected, unbounded and disjoint from $K$.
- The inner collar lies in $D_K$, and $V_K\subset D_K$ (connected, avoids $K$, meets $D_K$), so $\bar V_K$ is compact in $B^\circ$ with $\partial V_K\subset Z(g)$. The maximum of $|g|$ on $\bar V_K$ is an interior extremum $p_K$.
- Injectivity: all three cases are checked (nested either way, or disjoint interiors). The key point in the nested case is that the inner collar of $K$ meets $E_{K'}$ because $\bar D_{K'}$ is at positive distance from $K$.
- Step (4): for $m=2$ the count is finite. For $m\ge3$, a point $o\in\partial B\setminus Z(g)$ exists because $Z(g)\cap\partial B$ is a hypersurface of $\partial B$. Stereographic projection lands in $\mathbb R^{m-1}$ with $m-1\ge2$, which is exactly what the bounded/unbounded form of Jordan–Brouwer needs.

### Item 3. Corollary 6.3 — VALID

- Lemmas 6.1 and 6.2 (lines 299–314): the Taylor/volume/Markov arguments are correct. In Lemma 6.2 the set $\{v_0+\sigma e+w\}$ has volume $\asymp\epsilon^{1/2}(\epsilon/A)^{d-1}A^{-1/2}$ against $\mathbb E\operatorname{Leb}\{|W|\le2\epsilon\}\lesssim\epsilon^d$, which gives $O(\epsilon^{1/2})$.
- Corollary 6.3 (lines 316–332): $\operatorname{Cov}Z(s,x)=\operatorname{Cov}(\phi(x),\nabla\phi(x))\ge\frac34I_{m+1}$ by (3.1), uniformly in $s$ (the shift is deterministic), and $Z$ has $C^2$ paths.
- At a zero of $Z$, $\det D_{(s,x)}Z=a(1-\chi)K_c\cdot\det\operatorname{Hess}\gamma_s$: block triangular, and the connection term multiplies $\nabla\gamma_s=0$.
- Hence zeros in the degenerate set $\{(1-\chi)K_c=0\}$ are degenerate zeros of $Z$ and are excluded a.s. by Lemma 6.2. That set is the inner caps, plus the equator $c^\perp$, where $K_c=\nabla K_c=0$ for $n\ge2$ and $Z(s,x)=(\phi,\nabla\phi)(x)$ does not depend on $s$.
- Finiteness: non-degenerate zeros are isolated, and the zero set is compact and avoids $\partial I\times\mathbb S^m$ by (a).
- (a) and (c) follow from Lemmas 6.1 and 6.2 with the sub-blocks of (3.1). Fubini handles the random $s_0=\xi$, and $P(\xi=t)=0$.

### Item 4. §7, Lemmas 7.1–7.5 — VALID WITH FIXES (F4, ledger only)

- *Kac–Rice form (lines 337–342):* this is the Rice formula for Gaussian fields with non-degenerate one-point laws, $C^1$ paths and no degenerate zeros. A non-zero mean is allowed. Facts (R) and (D) are correct.
- *Lemma 7.1:* Laplace expansion along the rows $e_i$, $i\in S$, with sign $+1$. The entries of $H'=Q^THQ$ have variance $\le m^2\Lambda$. Hölder.
- *Lemma 7.2:* the block Jacobian $\partial_sG\cdot\det\partial_v^2G$ at a zero is correct, as is the chart-to-intrinsic conversion ($p_W=p_{(\gamma,\nabla\gamma)}/|\det D\Phi_\alpha|$, $|\det D\Phi_\alpha|dv=dV$). The regression bound $|(\mathcal Ry)_{ab}|\le\sqrt{\Lambda/\lambda}|y|$ holds, conditional variances are $\le\Lambda$, and the crude Lemma 7.1 applies. The constant depends only on $(m,\lambda,\Lambda)$ because the integrand is intrinsic.
- *Lemma 7.3:* Kac–Rice for $\nabla(F+\mu)$; the density bound (D); and $|\lambda_l(\nabla^2\mu-\mathcal R\nabla\mu)|\le|\lambda_l(\nabla^2\mu)|+m\sqrt{\Lambda/\lambda}|\nabla\mu|$ by Weyl. The product form is correct.
- *Lemma 7.4 (lines 387–411):* every inequality was re-derived.
  - Formulas: $\nabla\varrho_n=-\varrho_nu/q$ and $\nabla^2\varrho_n=(\varrho_n/q)[(1+2/n)uu^T/q-I]$. Hence $|\nabla b|\in[b|u|/2,b|u|]$ for $q\le2$ (from $n\ge R^2$), tangential eigenvalues $-b/q$, and radial modulus $\le b(1+2|u|^2)$.
  - $|u|\le1$: $(1+4T)^m(8\pi e/(\lambda T^2))^{m/2}\le C$ since $T\ge1$.
  - $P_2$: $Y'=T\varrho_n(1-\rho^2/q)\le-Y\rho/4$ on $[2,R]$, which gives $4R^{m-1}\sqrt{4\pi/\lambda}$.
  - $P_1$: the part $\rho\le\rho_1$ is $\le1$. For the rest, $R^2-\rho_1^2\le2+2(m+2)\log R+2\log Y_1$ uses exactly the lower bound on $T$; the $+2$ covers $\rho_1=1$.
  - Numerically (Table C), both at the smallest admissible $T=e^{R^2/2-1}R^{-(m+2)}$ and at the (9.1) endpoint $T=e^{R^2/2}R^{-(m+2)}$, $I(T,R)/R^{m-1}$ stays bounded for $R\le128$ and $m=2,3,4$. For $T=1$, by contrast, $I(1,R)/R^m\to\omega_m$, so the integral is of volume order. This is the content of F4.
- *Lemma 7.5:* $\operatorname{Hess}_{S_r}G=P\nabla^2GP-r^{-1}\partial_\nu G\,I$ is correct (check: $G=x_1$ on the unit sphere). Regression for the conditional mean, then Lemma 7.1. For $m=2$, the one-dimensional Rice formula, with Lemma 6.1 ($d=1<d'=2$) excluding double zeros, and $\mathbb E[|\partial_\tau G|\mid G=0]\le|\partial_\tau\mu|+\lambda^{-1}|\mu|+\lambda^{-1/2}$.

### Item 5. §8, Lemmas 8.1–8.3 — VALID WITH FIXES (F1)

- *Lemma 8.1 (lines 432–448):*
  - The RKHS formula for $r_n$ is right.
  - $\ell_n(z)=n\log(1+z/n)$ is holomorphic on $|z|<n$, with $|\ell_n(z)-z|\le8R^4/n$ on $|z|\le2R^2\le n/4$. Cauchy estimates on $|z|\le R^2$ give $C^6$ convergence.
  - Limit: $I_{m+1}-a^2e^{-|u|^2}ww^T$ with eigenvalues $\ge1-a^2(1+|u|^2)e^{-|u|^2}\ge\frac34$.
  - Independent finite-$n$ check: $\operatorname{Cov}(F,\nabla F)(u)=\operatorname{diag}(1,\psi_c^*g_n(u))-a^2\varrho_n^2ww^T$ with $w=(1,-u/q)$, because $\operatorname{Cov}(f_n,\nabla f_n)=I$ in $g_n$-frames (F1). This converges to the same limit uniformly on $|u|\le R$.
- *Lemma 8.2 (lines 450–470):* all bounds were re-derived.
  - (b): $\sqrt n\sin\theta\cos^{n-1}\theta\le2ye^{-y^2/2}$ when $\cos\delta\ge\frac12$, and $(n-1)\sin^2\cos^{n-2}+\cos^n\le(1+4y^2)e^{-y^2/2}$. On $\delta\ge\pi/3$, $\le2\sqrt n2^{-n}$ and $\le4n2^{-n}$.
  - (c): the gnomonic metric eigenvalues lie in $[q^{-2},1]$.
  - (d): $\arctan x\ge x-x^3/3$.
- *Lemma 8.3 (lines 472–481):* KLT inputs with their exact hypotheses.
  - KLT Lemma 8.4: chart invariance of $N(\cdot;U)$.
  - KLT Lemma 11.1(a): $f_n\circ\psi_c\overset d=h_n$, independent of $c$.
  - KLT Lemma 11.1(b): a coupling with $h_n\to F_{BF}$ in $C^2(\bar B(0,R))$ a.s.
  - KLT Lemma 10.2 (or Lemma 6.1): $F_{BF}$ has no singular zero on $\bar B(0,R)$ a.s.
  - KLT 9.2(c): $u=F_{BF}\in C^\infty$, $|u|+|\nabla u|>0$ on the compact $\bar B(0,R)$, and $\sup|h_n-F_{BF}|\to0$. This is the only place 9.2(c) is used; hence F1 is harmless.
  - Then Fatou, and [NS16, Thm 1]: $L^1$ convergence gives convergence of means, and $\nu>0$ for Bargmann–Fock.

### Item 6. §9 — VALID

- *Parameters, (9.1) (lines 495–498).*
  - Existence and uniqueness of $R'\ge\sqrt{m+2}$ on the decreasing branch, by the choice of $t_1$.
  - For $t\in[t_1,t_1+1]$: $TR'^{m+2}e^{-R'^2/2}\le1$; $T\ge\frac{t_1}{t_1+1}R'^{-(m+2)}e^{R'^2/2}$ with $\frac{t_1}{t_1+1}\ge\frac23\ge e^{-1}$; and $T\ge t_1/2\ge1$.
  - $R'\ge\sqrt{2\log(a(t_1+1))}\to\infty$.
  - The hypotheses of Lemma 7.4 ($\lambda=\frac12$, $R=R'\ge2$, $n\ge(R'+2)^4\ge R'^2$, both bounds on $T$) hold.
- *(I) (lines 504–514).* Lemma 7.2 applies with $(\lambda,\Lambda)=(\frac34,3)$ by (3.1).
  - On $\operatorname{supp}(1-\chi)\cap\{\delta\le\pi/3\}$: $y\ge R'-1/R'$, and $(1+y^2)e^{-y^2/2}$ is decreasing, so $at(1+y^2)e^{-y^2/2}\le eat(1+R'^2)e^{-R'^2/2}\le2eR'^{-m}$ by the upper half of (9.1). The bracket is therefore $\le C(1+|\xi|)$.
  - $\int a|K_c|\,dV\le CaR'^{m-2}e^{-R'^2/2}\le CR'^{-4}/t$, with $dV\le y^{m-1}dy\,d\omega$ ($\sin x\le x$).
  - $\mathbb E|t-\xi|(1+|\xi|)^m\le Ct$, so this part is $\le CR'^{-4}$.
  - On $\{\delta\ge\pi/3\}$, $\chi=0$ once $n\ge(R'+1)^2$. The contribution is $\le C(t_1)n^{m/2}2^{-n}\le R'^{-4}$ for $n\ge n_4(t_1)$, uniformly in $t\le t_1+1$. So $(\mathrm I)\le C$.
- *(II) (lines 516–520).* Antipodal symmetry maps critical points in $C(-c,\cdot)$ to those in $C(c,\cdot)$. Lemma 8.1 on $B(0,R'+2)$ gives $(\lambda,\Lambda)=(\frac12,4)$.
  - On $B(0,R')$: $\tilde\mu=T\varrho_n$, and Lemma 7.4 gives $\le C(1+R'^{m-1})$.
  - On the annulus: $|\tilde\mu|+|\nabla\tilde\mu|+\|\nabla^2\tilde\mu\|\le C(1+|\xi|)$ by Lemma 8.2(a) and $at(R'+1)^2e^{-R'^2/2}\le(R'+1)^2R'^{-(m+2)}$; the annulus volume is $\le CR'^{m-1}$.
- *(III) (lines 522–523).* On $S_{R'+1}$, $\chi_0(1)=0$, so $\tilde\mu=a\xi\varrho_n$. Lemma 7.5 with $r=R'+1\ge1$ applies, and its hypotheses follow from Lemma 8.1. Critical points of $g|_{\partial B}$, and zeros on $\partial B$, are diffeomorphism-invariant, so the chart count equals $\beta$. Total $\le CR'^{m-1}$.
- *(IV) (lines 525–527).* $h_\xi=\phi+a\xi K_c$ with $\xi\perp\phi$ has covariance operator $(I-a^2|K_c\rangle\langle K_c|)+a^2|K_c\rangle\langle K_c|=I$, i.e. $h_\xi\overset d=f_n$. $N(\cdot;B^\circ)$ is a functional of the field, so $(\mathrm{IV})=\mathbb EN(f_n;B^\circ)$. The two caps are disjoint and antipodal images of each other, and Lemma 8.3 is applied at radius $R'+1$ with $\eta=\nu/2$, giving $\ge\nu\omega_m(R'+1)^m$.
- *Conclusion (lines 529–532).* $C_1(1+R'^{m-1})-\nu\omega_mR'^m\le2C_1R'^{m-1}-(2C_1+1)R'^{m-1}=-R'^{m-1}\le-1$, using $R'\ge(2C_1+1)/(\nu\omega_m)$ and $R'\ge1$. Correct.
- *Quantifier order.* $m\to$ ($\nu$; the constants of Lemmas 7.2–7.5 at $(\frac34,3)$ and $(\frac12,4)$; the cutoff constant of Lemma 8.2(c)) $\to C_1\to R_*\to t_1$ (with $R'(t_1)\ge R_*$) $\to R'\to n_0=\max\{n_3(R'),n_4(t_1),n_1(R'+1,\nu/2)\}$. $C_1$ does not depend on $R',t,n$. Every bound is uniform in $t\in[t_1,t_1+1]$.
- *No $c$-dependence.* The law of $\phi\circ\psi_c$ (Lemma 8.1), Lemma 8.2 and Lemma 8.3 are all independent of $c$.
- Expectations: every term is integrable (Kac–Rice bounds; $N\le$ Milnor bound), so linearity is legitimate.

### Item 7. §§3–4 — VALID

- *Lemma 3.1:* a packing in $\mathbb{RP}^m$, one representative per antipodal class. This is essential, since $K_{-c}=\pm K_c$ would put entries $\pm1$ in $G$.
  - Shell counts $\le C_m(\ell+2)^m$, and the far range is $\le C_mn^{m/2}e^{-n\pi^2/32}\le\frac12$.
  - $\cos\delta\le e^{-\delta^2/2}$ on $[0,\pi/2]$; the Schur test gives $\|G\|\le2$.
- *Lemma 3.2:* $T=AA^*$, $G=A^*A$, so $\|T\|=\|G\|$. Covariances add, giving the law of $f_n$ and of $f^{(j)}$; $\operatorname{Cov}f^{(j)}\ge\frac34I$.
- *(3.1):* follows from F1–F2 and $\operatorname{Cov}f^{(j)}\le I$.
- *Lemma 4.1:* the standard orthogonality argument. *Lemma 4.2:* trivial.
- *Proof of Theorem 1:* $N\in L^2$ by the Milnor bound (KV F4). $\mathbb E[N\mid\xi_j]=\Psi_j(\xi_j)$ by independence and Fubini. $N(f^{(j)}+atK_{c_j})$ is a.s. defined for each $t$, by Lemma 6.1 with (3.1). Theorem 2 is applied to the law of $f^{(j)}$, which is exactly its hypothesis.

### Item 8. Novelty and credit — NEW AS FAR AS WE CAN TELL; credit accurate; overclaim fixed by F3

*Searches done in this audit (03:45–03:47 and 03:59–04:00 PST).*
- Five general web searches on: variance of the number of components of Kostlan hypersurfaces; fluctuations of Betti numbers of random real algebraic hypersurfaces; lower bounds for the variance of nodal-domain counts; variance of the number of ovals/components of random real algebraic curves; limit theorems for Kostlan zero sets.
- A public citation index: all works citing [NS20] (14) and all citing [BMM24] (18), screened by title.
- Full text, or the relevant parts, of:
  - [BMM24] (positivity proof and Thm 1.3), [NS20], [HLR24], [McA26];
  - arXiv:2501.10226 (cumulants of zeros, critical points and nodal volumes of smooth Gaussian fields; it has no component counts, despite a search summary claiming otherwise);
  - arXiv:2607.09946 (variance of the nodal *volume*);
  - arXiv:2507.06255 (heuristic, physics-style study of Betti numbers of random fields);
  - arXiv:2511.02784 (nodal counts of random-matrix eigenvectors);
  - a 2025 habilitation survey on random real algebraic geometry (searched for variance and fluctuation results on $b_0$; none found).

**No power-order lower bound for $\operatorname{Var}N$ (or for $\operatorname{Var}b_0$) of Kostlan's ensemble, or of any compact-manifold ensemble with $m\ge3$,
was found.**

*Credit check (§12, lines 643–670).*
- **[BMM24], Thm 1.3, verified in the source:** for $q*W$ on $\mathbb R^d$ with $\int q>0$ and the decay assumption, the variance is of volume order at *every* level, including the nodal level. So the Bargmann–Fock analogue (§10.2) is known, as §10.2 and Remark (2) say. The positivity proof conditions on the white-noise average over a box, which shifts the level — hence $\int q>0$. The constructor credits the core mechanism to [BMM24], which is fair and necessary: the Kostlan proof is a manifold/RKHS adaptation in which the level shift is replaced by a kernel bump.
- **[HLR24]:** extends the positivity to Betti numbers under $\int q\ne0$. Verified.
- **[NS20]:** $\operatorname{Var}\ge L^\sigma$ on $\mathbb S^2$ under power decay of correlations up to antipodal distance. It does not apply to Kostlan as stated (no antipodal decay), and gives a small power. Verified.
- **[McA26]:** quotes positivity from BMM22/BMM24/HLR24. Verified.
- **[BMM22]:** first chaos at non-zero levels, vanishing at the nodal level by $f\mapsto-f$. Consistent with BMM24's own account.
- The arXiv identifiers of the "other questions" papers in §12 were not all re-checked; they are not load-bearing.

*§10 overclaim check.*
- §10.1, §10.2 and §10.4 are honestly tagged (sketch / conditional / conjectural).
- §10.3 is tagged "proved: the rank obstruction; heuristic: the rest". The rank computation is correct ($\operatorname{tr}T=J$, $\operatorname{rank}T\le d_\ell$, so $a^2\le d_\ell/J$), but it rules out only decompositions of exactly that form.
- The only overclaims are in the §1 Remarks, which state as results what §10 tags as sketches. Fixed by F3.

---

## Numerics (evidence only; independent code in `code_audit_A/`, at most 2 cores, `nice -n 10`)

*Sampler.* `bigbump_audit_s2.py` is an exact Kostlan sampler on $\mathbb S^2$ in polar coordinates about $c$: modes $\cos^{n-l}\theta\sin^l\theta\cos\mu\phi$ with
weights $\binom nl2^{-l}\binom l{(l+\mu)/2}$, dropping only modes with $\mu>7\sqrt n$. It is independent of the constructor's code.
- The $(l,\mu)=(0,0)$ mode is $f(c)K_c$, so the rest is exactly $f$ conditioned on $f(c)=0$.
- Counting uses the piecewise-linear interpolant on a triangulated latitude–longitude mesh with poles; $N=\#$sign components $-1$.
- `check_sampler_exact.py`: $\max|\operatorname{Var}-1|\le2\cdot10^{-12}$ on every ring, and $\max|\operatorname{Cov}-(x\cdot y)^n|\le4\cdot10^{-15}$, for $n=40,400,900$.

**Table A.** Paired $\Phi(y)-\mathbb EN$, mean (s.e.), where $\Phi(y)=\mathbb E[N(f_n)\mid f_n(c)=y]$:

| $y$ | $n=400$, $M=2000$ | $n=900$, $M=1000$ |
|---|---|---|
| $2$ | $-0.070\ (0.041)$ | $-0.169\ (0.058)$ |
| $4$ | $-0.115\ (0.047)$ | $-0.235\ (0.065)$ |
| $10^2$ | $-0.398\ (0.061)$ | $-0.566\ (0.089)$ |
| $10^4$ | $-0.836\ (0.076)$ | $-0.922\ (0.108)$ |
| $10^8$ | $-2.123\ (0.097)$ | $-2.038\ (0.137)$ |
| $10^{16}$ | $-4.850\ (0.123)$ | $-4.697\ (0.177)$ |

$\mathbb EN(f_n)=89.15\ (0.28)$ for $n=400$ and $196.98\ (0.57)$ for $n=900$.

**Table B.** The accounting inequality of Theorem 3, in the exact set-up of Theorem 2: $a=\frac12$, $s_0=\xi$, $R'$ from (9.1) with $m=2$, and $B$ the two caps of chart radius $R'+1$ (snapped to a grid ring). The positive terms are replaced by lower bounds.

| $n$ | $T=at$ | cap radius | $\Psi(t)-\mathbb EN$ | $P(N(h_t)\ne N(g))$ | gain $\mathbb EN(h_\xi;B^\circ)$ | $\mathbb E\#\mathrm{Crit}(g;B^\circ)$ | $\mathbb E\#(Z(g)\cap\partial B)$ | violations / min slack |
|---|---|---|---|---|---|---|---|---|
| 400 | $10^2$ | 5.49 | $-0.398\ (0.060)$ | 0.0015 | 1.54 | 45.6 | 21.2 | 0 / 36 |
| 400 | $10^4$ | 6.80 | $-0.836\ (0.076)$ | 0 | 2.62 | 58.6 | 25.9 | 0 / 38 |
| 400 | $10^8$ | 8.15 | $-2.123\ (0.097)$ | 0 | 4.05 | 59.0 | 30.1 | 0 / 46 |
| 900 | $10^2$ | 5.72 | $-0.569\ (0.089)$ | 0 | 1.81 | 52.9 | 22.4 | 0 / 40 |
| 900 | $10^4$ | 6.65 | $-0.922\ (0.108)$ | 0 | 2.65 | 58.5 | 25.9 | 0 / 48 |
| 900 | $10^8$ | 8.22 | $-2.038\ (0.137)$ | 0.001 | 4.33 | 68.8 | 31.4 | 0 / 64 |

Readings:
- The inequality holds in all $9000$ checks.
- The path term is almost always $0$, consistent with (I) $=o(1)$.
- $\Psi(t)\le\mathbb EN-1$ already at $T=10^8$, by $11.6$ s.e. ($n=400$) and $7.6$ s.e. ($n=900$).
- For caps of this size, (II)+(III) dwarf the gain, so the proof's bound is far from sharp. This supports R1, not a gap: Theorem 2 is asymptotic in $R'$.

**Table C.** Lemma 7.4 by radial quadrature (`lemma74_check.py`; exact $\varrho_n$ with $n=R^4$, $\lambda=\frac12$). Two choices of $T$:
- $T_{(9.1)}=\max(1,e^{R^2/2}R^{-(m+2)})$, the equality case of the upper half of (9.1);
- $T_{\min}=\max(1,e^{R^2/2-1}R^{-(m+2)})$, the smallest $T$ allowed by Lemma 7.4.

| $m$ | $I(T_{(9.1)},R)/R^{m-1}$, $R=4,8,16,32,64,128$ | $I(T_{\min},R)/R^{m-1}$, same $R$ | $I(1,R)/R^m$, same $R$ |
|---|---|---|---|
| 2 | 44.5, 34.5, 29.4, 27.0, 25.6, 24.8 | 48.3, 34.9, 29.7, 27.2, 25.7, 24.8 | 5.581, 3.752, 3.294, 3.180, 3.151, 3.144 |
| 3 | 83.3, 138.6, 136.1, 129.7, 124.6, 121.3 | 32.6, 135.4, 135.8, 129.8, 124.7, 121.4 | 7.791, 4.640, 4.245, 4.196, 4.190, 4.189 |
| 4 | 36.3, 479.3, 562.8, 562.4, 548.4, 537.0 | 36.3, 452.6, 557.2, 561.3, 548.3, 537.1 | 9.074, 5.194, 4.951, 4.936, 4.935, 4.935 |

The last column tends to the unit-ball volume $\omega_m=\pi,\ 4\pi/3,\ \pi^2/2$.

*Spot-check of `code_A/`.* Every entry of both §11 tables, and the $n=1600$ ratios quoted in §11, agree with the raw files `bigbump_output*.txt` and `capcount_output*.txt`.
My Table A agrees with the constructor's first table within $2.3$ combined s.e. at every common $(n,y)$; the largest deviations are at $n=400$,
$y=10^8,10^{16}$ (see R2).

---

## Proposed sheet text (one paragraph)

**Lower bound, $m\ge2$.** For Kostlan's ensemble on $\mathbb S^m$, $m\ge2$, $\operatorname{Var}N(f_n)\ge c_m\,n^{m/2}$ for $n\ge n_0(m)$ (ineffective
constants); with the upper bound (1), $\operatorname{Var}N(f_n)\asymp n^{m/2}$, and the same holds for the number of nodal domains ($=N(f_n)+1$).

The proof (`targets/kostlan-variance-lower/constructor_A.md`; hostile audit A: valid with minor fixes) has three steps:
- write $f_n=g+\frac12\sum_j\xi_jK_{c_j}$ with independent kernel bumps at $\asymp n^{m/2}$ separated centres;
- apply the first-order Hoeffding bound;
- show that one bump of large height kills on average at least one more component than it creates, uniformly in the centre. This uses a deterministic accounting inequality, first-moment Kac–Rice bounds and the Nazarov–Sodin local mean count.

The mechanism — a large local perturbation removes a volume-proportional number of components at boundary-order cost — is that of the positivity
proof of Beliaev–McAuley–Muirhead [BMM24, Thm 1.3] for $q*W$ with $\int q>0$, which already covers the Bargmann–Fock limit. The Kostlan result is
new as far as we can tell.

Open:
- the existence of $\lim n^{-m/2}\operatorname{Var}N(f_n)$, and a CLT;
- explicit constants;
- the order of $\operatorname{Var}N$ for random spherical harmonics and random plane waves (only $\operatorname{Var}\ge n^\sigma$ on $\mathbb S^2$ is known [NS20]; step (i) of the present scheme fails there, §10.3);
- positivity at the nodal level for $q*W$ without $\int q\ne0$ (§10.4 is a conjectural route).

---

## Progress log (Pacific time, from `TZ=America/Los_Angeles date`; earlier times converted from the session record and file times)
- 03:32: start; read ROLES.md, the target file (md5 checked), the problem file, KV §2 and Lemma 3.5′, KV AUDIT.md, KLT §§7–11.
- 03:44: sources of NS20, BMM24, HLR24, McA26 downloaded to `/tmp`. 03:45–03:47: three web searches and the citation-index lists.
- 03:48–03:58: independent sampler and checks written (`code_audit_A/`); Monte Carlo runs $n=400$ ($M=2000$) and $n=900$ ($M=1000$) finished
  03:56 and 03:57; Lemma 7.4 quadrature 03:58.
- 03:59–04:00: two more web searches; full-text checks for item 8.
- 04:01: first substantive save (verdict table, fixes F1–F4).
- 04:03–04:10: target file re-read with line numbers; raw outputs of `code_A/` re-checked; search log reconstructed from the session record.
- 04:13: second save (item-by-item report, numerics, sheet text).
- 04:14: Lemma 7.4 quadrature re-run with an extra column at the smallest admissible $T$ (Table C).
- 04:15: final consistency pass; status FINAL.

---

## Confirmation of version 2

**Verdict: CONFIRMED** (04:23 PST, Mon Dec 21, 2026). Version 2 of `constructor_A.md` (md5 `e4199606101f4d6bf190cbd00ff74e1d`, 747 lines) applies
F1–F4 and R1–R3 as specified above, and nothing else changed. The verdicts of this audit carry over to version 2 unchanged.

Version 2 is already committed (commit `44955991`, identical to the working tree). I therefore compared it with version 1 at commit `db759f1d`
(md5 `9687cdbf…`, 737 lines); the diff has 8 hunks, 25 insertions and 15 deletions.
- **F1:** §2 "Counts" (c) now reads "$u\in C^2$ on a neighbourhood of $\bar U$".
- **F2 (first option):** Theorem 3(a) now cites the non-symmetric clause of Lemma 5.2 (any closed $M$; $C_0=\{x:Z(s_i,x)=0\}$, finite by (G-ii)).
  The sentence on pairs $\pm p$ is kept as a parenthetical remark.
- **F3:** Remarks (1)–(2) now say "would give … (sketch, not claimed; §10.1 / §10.2)". Remark (3) now says "fails at step (i) (rank obstruction,
  §10.3) and, heuristically, at step (iii)".
- **F4:** ledger row L7.4 now states $T\ge1$ and $T\ge e^{R^2/2-1}R^{-(m+2)}$ (constant $C(m,\lambda)$).
- **R1:** "ineffective constants $c_m,n_0(m)$" appears in the STATUS line and in the §12 verdict.
- **R2:** §11 observation (1) now carries "not reproduced in audit A".
- **R3:** the §12 verdict claims novelty for Theorem 1 and the big-bump lemma only, and describes the decomposition and the Hoeffding projection as
  an elementary reduction.
- **Other changes:** only a version-2 note under the STATUS line (lines 5–11) listing these fixes. It contains no mathematics, and no statement,
  proof, constant or reference changed otherwise.
