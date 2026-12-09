# Hostile audit of constructor A — bonnesen-klee-uniqueness (N109)

Curated by Paata Ivanisvili

Object audited: `constructor_A.md` (first pass; md5 b3f864829468b610f596976f19561105, last commit touching it b5c9fe2c), its code
`code_A/`, and ledger entries B1–B15 of `NOTE.md` (md5 ed970157e6eada39c00ce52ac78f1c4b). Verified inputs from N110 were taken from
`targets/bonnesen-constant-sections/AUDIT.md` (coordinator's verdict) and that target's `constructor_A.md` §4–§6, used with their
recorded fixes (m1: the $C^2$ bounds on $\rho$ in the $C^3$ setting).
Scratch code and outputs: `code_hostile_A/` (single thread, `nice -n 10`; nothing was written to `code_A/`).

## Verdicts at a glance

| Item | Claim(s) | Verdict |
|---|---|---|
| 1 | Lemma 1.1 (parity facts); Lemma 2.1 ($\beta_{k,l}$: closed form, zero set, sign) | **VALID** |
| 2 | §3: Prop. 3.1, Lemma 3.2, **Theorem A**, Prop. 3.3 (binary-form model), Cor. 3.4 (descending induction) | **VALID** |
| 3 | §4: **Theorem B** (finite-dimensional local uniqueness), Corollary C (one sign for analytic families) | **VALID** (cosmetic constants, m6) |
| 4 | §5: Theorem D, Lemmas R, U, U′ | **Correctly labelled conditional.** Conditional statement VALID WITH FIXES (m1) |
| 5a | Prop. 6.1 (mirror ⟹ $M_{K_2}(u_0)=P_{K_2}(u_0)$, planar equator) | **VALID** |
| 5b | Theorem 6.2 (bodies of revolution: (a) $d\ge4$; (b) $d=3$, odd decoration $q$, constant-width faces, "revolution iff $q$ linear", strictly convex case) | **VALID** |
| 5c | Remark 6.3 ($K_Z+D_0$ vs $K_Z+D$) | **VALID** (wording, m4) |
| 5d | Prop. 6.4 (zonal first-order data) | (a) **VALID**; (b) **INVALID as stated** (gap S1), **VALID WITH FIXES** after the hypothesis change in S1 |
| 5e | Prop. 6.5 (integrated identity, symmetric $K_1$) | **VALID** |
| 6 | §7: numerics (near zero divisors), heuristics, failed routes | **Labels correct**; numerics reproduced independently; one overstated inference (m2), notation clash (m3) |
| 7 | Novelty | Theorem A, Theorem B, Corollary C, Theorem 6.2, Prop. 6.4–6.5: **NEW AS FAR AS WE CAN TELL**; B2 KNOWN (as the constructor says); B8 folklore-level |

## Issues, ranked

**Fatal.** None found. Theorem A, Theorem B, Corollary C and Theorem 6.2 survive a line-by-line check.

**Serious.**
- **S1 (Prop. 6.4(b); ledger B11: the hypothesis "analytic near the equator" is insufficient).** The proof gives this. If $A=g'-\tilde g'$ and
  $B'=g'+\tilde g'$ are $C^\infty$ near $0$ and both have a non-zero Taylor coefficient of positive order, a contradiction follows.
  Hence one of them has all positive-order Taylor coefficients zero at $0$. If $g,\tilde g$ are only real-analytic *near $0$*, this
  makes $A$ (or $B'$) constant only on a neighbourhood $(-\delta,\delta)$, not on $[-1,1]$. The concluding step "So $A$ or $B'$ is
  constant, i.e. $\tilde g=\pm g+cx$" therefore does not follow.
  - The missing case is exactly the case the constructor calls open two lines later: "$A$ constant near $0$ but not globally" is a
    flat case ($A-A(0)$ is flat at $0$).
  - The "more generally" sentence of (b) is correct, but only if "constant" means constant on $[-1,1]$. The analytic-near-$0$ claim
    is not a special case of it.
  - **Fix (fully specified):** replace "real-analytic near $0$ (i.e. $\varphi,\psi$ analytic near the equator $C_e$)" by
    "real-analytic on $(-1,1)$ (i.e. $\varphi,\psi$ real-analytic on $S^2\setminus\{\pm e\}$; e.g. real-analytic on $S^2$)". Then
    the vanishing of all positive-order Taylor coefficients makes $A$ (or $B'$) constant on $(-1,1)$, hence on $[-1,1]$, and the
    proof is complete. Change ledger B11 and §0 accordingly ("if analytic on $S^2\setminus\{\pm e\}$").
  - Exploratory numerics [numerical]: the stated version was tested for counterexamples (see §5d). None was found, so S1 is a gap,
    not a disproof.
  - Ranked serious because a [proved] ledger entry overclaims and its missing case is open. The repair is a one-line restriction of
    the hypothesis.

**Minor** (each fix fully specified).
- **m1 (Theorem D; Lemma U regularity class).** Lemma U and Lemma U′ are stated for $C^\infty$ functions. In Theorem D the families
  lie in $C^\infty((-\varepsilon_0,\varepsilon_0);C^m(S^2))$, so the leading coefficients $a^*,b^*$ are only $C^m$. This is the same
  point as N110 audit m2(a). Fix: either assume the families are smooth into every $C^m$ (i.e. into $C^\infty(S^2)$), or state
  Lemmas U, U′ for $C^m$ (indeed $C^1$) functions. Also say explicitly that only injectivity of $R$ on even continuous functions is
  used in the $P$-order count, not "$R^{-1}$ exists on $C^\infty_{\rm even}$" (the coefficients are $C^m$).
- **m2 (§7.1 "Interpretation", §7.3 first bullet, NOTE B14).** "No estimate … holds uniformly in $L$; so Lemma U cannot be proved
  by compactness plus polynomial approximation" is an extrapolation from [numerical] data on $L\le17$. Rephrase as "numerically,
  no … appears to hold".
  - Remark: for $\|B(a,b)\|_{L^2(S^2)}$ with gradient normalization, non-uniformity is actually elementary (localization). Take odd
    bumps $a,b$ of radius $r$ at $\pm p$ and $\pm q$ with $p\ne\pm q$, normalized so that $\|\nabla a\|=\|\nabla b\|=1$ (scale
    invariance in two dimensions). The supports are disjoint, so $B(a,b)=-\frac1{2\pi}Da\,Db$. Here $|Da|,|Db|=O(1)$ on bands of
    width $O(r)$ around $p^\perp$ and $q^\perp$, which meet in area $O(r^2)$. Hence $\|B(a,b)\|_{L^2}=O(r)\to0$.
  - For the quantity that matters in Theorem B (sup norm, $L^2$-normalized $a,b$), localization gives nothing, and only the
    numerics speak: after $L^2$-normalization the $L=17$ pair gives $\max|B|/(\|a\|\|b\|)\approx9\cdot10^{-5}$. So the content of
    §7.1 is the *rate*, and the text should say so.
- **m3 (notation).** $\kappa_L$ denotes the sup-norm, $L^2$-normalized minimum in Theorem B step (6). In §7.1 it denotes
  $L^2(S^2)$-norm minima with two normalizations, and NOTE B13 mixes them. Use distinct symbols.
- **m4 (Remark 6.3, last sentence).** "a one-variable problem in $d=3$" is imprecise. $K'_Z+D$ is not rotation invariant, so
  $M_{K'_Z+D},P_{K'_Z+D}$ are functions on $S^2$: the unknown (the profile of $K'_Z$) is one-variable, but the equations are
  two-variable, an overdetermined system. Rephrase.
- **m5 (NOTE §4, remark on symmetries).**
  - "Near the ball at second order the symmetry group of $(M_K,P_K)$ is $\{\pm I\}\cdot\mathrm{Sym}(K)$" is proved only for spherical
    polynomials (it uses Theorem A).
  - It concerns the second-order data $(f_e,V_{f_o})$, and $\mathrm{Sym}(K)$ should read $\mathrm{Sym}(f\bmod H_1)$ (symmetry up to
    translation).
  - Add these qualifiers. The derivation itself is correct: (B1) holds for all of $O(3)$, and $\varphi\circ(-I)=-\varphi$ for odd $\varphi$.
- **m6 (Theorem B step (5), constants).** With $\|e_1+e_2\|\le2\eta$, the first term is $\le2C_2\eta\|e_1-e_2\|$. The points of the
  second term have norm $\le\sqrt2\eta$, giving $\le2C_0\eta^2\|e_1-e_2\|$. The operator norms are from $(\mathcal P_L,L^2)$ into
  $(C(S^2),\|\cdot\|_\infty)$. These are factor-of-2 slips absorbed into $C_4$, with no effect on the argument.
- **m7 (Prop. 3.1, provenance).** The $O(\varepsilon^3)$ defect formula in the $C^3$ setting is N110 Prop. 4.4 *with N110 audit fix m1*
  (the $C^2$ bounds on $\rho$). Cite the fix. Theorem B does not need it: it uses only the finite-dimensional smoothness of N110
  Thm 6.1 step (2).

## 1. Lemma 1.1 and Lemma 2.1 — VALID

- **Lemma 1.1.**
  - Parity on $C_u$, re-derived from $\nabla F(-x)=\mp\nabla F(x)$ for even/odd 0-homogeneous $F$ and $\tau(-\theta)=-\tau(\theta)$:
    $\partial_u(\text{even})$ and $\partial_\tau(\text{odd})$ are odd; $\partial_u(\text{odd})$ and $\partial_\tau(\text{even})$ are
    even. Hence (ii), (iii) and "$D$ kills even".
  - $\mu_k=2\pi P_k'(0)=2\pi kP_{k-1}(0)$, from the zonal harmonic at $u=e$ and $(x^2-1)P_k'=k(xP_k-P_{k-1})$ at $x=0$. For even $k$,
    $\mu_k=0$, which is consistent.
  - (iv): $\partial_u\langle a,\cdot\rangle=\langle a,u\rangle$ on $C_u$. (v) is standard.
- **Lemma 2.1.**
  - The closed form follows from $P_{2m}(0)=(-1)^m\binom{2m}m4^{-m}$.
  - The Vandermonde terms $i=a$ and $i=a-1$ give non-vanishing iff $a,b\ge1$, with sign $(-1)^{a+b}$.
  - Mixed parity gives $0$; even $k,l$ gives $2\pi klP_{k+l-2}(0)\neq0$.
  - Exact rational check of all claims for all $1\le k,l\le121$, any parity, plus the six listed values (`beta_exact.py/.out`). The
    constructor's sympy check reran with identical output.

## 2. Section 3 — VALID

- **Proof of Theorem A (§3.2)** does not need the binary-form model. Polarization gives $V_\varphi-V_\psi=B(\varphi-\psi,\varphi+\psi)$.
  By (B2), $B(a_i,b_j)\in\mathcal P_{i+j}$, so only the pair of top degrees $(k,l)$ reaches degree $k+l$. By (B3),
  $\mathrm{proj}_{k+l}B(a,b)=\beta_{k,l}\mathrm{proj}_{k+l}(a_kb_l)$. This is non-zero: $\beta_{k,l}\ne0$ (Lemma 2.1, odd
  $k,l\ge3$), and $\mathrm{proj}_{k+l}(a_kb_l)\ne0$ (Lemma 3.2: $|x|^2$ is prime in $\mathbb C[x]$, and a harmonic multiple of
  $|x|^2$ is Fischer-orthogonal to itself).
  - The $H_1$ components are invisible ($B(\ell,\cdot)=0$).
  - Since $a,b$ are odd, all remaining degrees are odd $\ge3$, so the exceptional zeros $\beta_{1,l}=0$ never enter.
  - Independent check (`indep_B_checks.py/.out`). Harmonics are built as $\mathrm{Re}\sum c_j(z_j\cdot x)^k$ with null $z_j$,
    gradients are exact, and projections use the reproducing kernel. For $(7,5),(9,7),(3,9),(11,9)$, $\mathrm{proj}_{k+l}B$ agrees
    with $\beta_{k,l}\mathrm{proj}_{k+l}(a_kb_l)$ to relative error $\le2.3\cdot10^{-13}$, and components above $k+l$ are at
    relative size $\le4\cdot10^{-13}$. Mixed parity gives $B\equiv0$ (absolute size $\le10^{-11}$); even–even $(4,2)$ also matches.
- **Prop. 3.3 (binary-form model): exact.**
  - (a) is a one-line identity.
  - (b) Every null vector is some $n(s,t)$: solve $2s^2=x_1-ix_2$, $-2t^2=x_1+ix_2$, and fix the sign of $t$ by $2st=x_3$. Vanishing
    on the irreducible cone gives $|x|^2\mid\Phi$; with $\dim H_L=2L+1=\dim\mathrm{Bin}_{2L}$, $\iota$ is a bijection.
  - (c) $\iota$ is a substitution, hence a ring homomorphism $\mathbb C[x]\to\mathbb C[s,t]$, killing $|x|^2$. There is no
    normalization constant.
  - The top spherical component of $\varphi\chi$ ($\varphi\in H_k$, $\chi\in H_l$) is the restriction of the Fischer harmonic part,
    because the Fischer decomposition $\Phi X=h_{k+l}+|x|^2h_{k+l-2}+\dots$ restricts to the spherical-harmonic decomposition.
  - So $\iota$ is a graded algebra isomorphism from ($\bigoplus H_L$, Cartan product) $\cong\mathbb C[x]/(|x|^2)$ onto
    $\mathbb C[s,t]_{\rm even}$.
  - (d) re-derived: $n(-\bar t,\bar s)=-\overline{n(s,t)}$, and the converse via $\iota(\bar\Phi)=\iota(\Phi)$. (e) re-derived: the
    leading coefficient of $P_L$ is $(2L-1)!!/L!$.
- **Cor. 3.4 (descending induction).**
  - Top degree: $\beta_L F_L^2=\beta_L G_L^2$ with $\beta_L>0$, so $L=L'$ and $(G_L-F_L)(G_L+F_L)=0$ in the domain $\mathbb C[s,t]$.
    Hence $G_L=\pm F_L$, and since $\iota$ is injective and both forms are real, $\psi_L=\pm\varphi_L$ as *real* harmonics. The only
    units that can appear are $\pm1$, so the real structure causes no trouble.
  - **Cross terms are not an issue.** The induction is *not* run on the degree-$(2L-2j)$ components of $V_\varphi$, where many pairs
    $(k,l)$ and lower components of top products would mix. After the sign is fixed ($\psi_L=\varphi_L$), it looks only at the
    *top* degree $L+m$ of $B(\varphi-\psi,\varphi+\psi)$.
  - That degree receives only $(a_m,b_L)$, with $b_L=2\varphi_L$; lower components of $B(a_m,b_L)$ sit in degrees $<L+m$. Hence
    $2\beta_{L,m}F_L(F_m-G_m)=0$, so $F_m=G_m$, which contradicts the choice of $m$.
  - The sign is chosen once, at the top, and never needs to propagate. The $H_1$ ambiguity is exactly the kernel of $B(\cdot,\cdot)$.
- **Prop. 3.1.** Correct, given N110 Prop. 4.4 with its m1 fix (m7). (iii) uses Lemma 1.1(ii) and the bijectivity of $R$ on
  $C^\infty_{\rm even}$. The odd second-order terms are indeed free.
- **Symmetry remark after Theorem A.** Correct for odd spherical polynomials. Equivariance (B1) holds for all $g\in O(3)$, by the
  computation $\partial_u(\varphi\circ g^{-1})(\theta)=\partial_{g^{-1}u}\varphi(g^{-1}\theta)$.

## 3. Section 4 — VALID

- **(0) Normalization.** Translations remove the $H_1$ part, which is orthogonal, so norms do not increase. $H_0$ is correctly *not*
  normalized, because $M,P$ are not scale invariant.
- **(1) Regularity.** $D(f)=P_{K_f}-M_{K_f}$ is jointly $C^\infty$ in $(f,u)$ on $\{\|f\|<\delta_0\}\times S^2$ (N110 Thm 6.1 step
  (2), audited VALID). With $S^2$ compact, $f\mapsto D(f)\in C(S^2)$ is Fréchet-$C^\infty$, and its 2-jet at $0$ is $\frac12V_f$.
  Boundedness of $D^3E$ on the compact ball $\{\|f\|\le\delta_0/2\}$ gives the bounds on $DE$ and $D^2E$. No cubic-remainder
  constant is needed beyond this; only smoothness in finite dimensions is used.
- **(2) Evenness of $E$ in $o$.** Holds as functions of $u$ (not $u\mapsto-u$): $M_{-K}(u)=M_K(u)$, $P_{-K}(u)=P_K(u)$, and
  $h_{-K}(u)=1+e(u)-o(u)$.
- **(3) $(\star)$.** $Q(x)-Q(y)=\tilde Q(x-y,x+y)$. $R$ is invertible on $\mathcal E_L$ (multipliers $2\pi P_k(0)\ne0$, $k$ even).
  $\tilde Q_P$ is bounded $\mathcal P_L\times\mathcal P_L\to L^2$, and $\|e_1+e_2\|\le2\eta$.
- **(4) Sign choice.** With $o=\frac b2+(s-\frac12)a$ on $[o_2,o_1]$, we get $\|o\|\le\frac12(\|a\|+\|b\|)\le\|b\|$.
- **(5).** The decomposition is exact. For the third term, $DF(o)[a]=\int_0^1D^2F(so)[o,a]\,ds$ with $DF(0)=0$, all points of norm
  $\le\sqrt2\eta<\delta_0/2$, and the mean value inequality in the Banach space $C(S^2)$. The constants need the factor-2 fixes of m6.
- **(6).** $\kappa_L>0$ by Theorem A (continuity on a compact set). $\|B(a,b)\|_\infty\ge\kappa_L\|a\|\|b\|$ by bilinearity.
  Then $\|a\|\|b\|=0$, so $a=0$ (as $\|a\|\le\|b\|$), $o_1=o_2$, and $e_1=e_2$ by $(\star)$.
- **The $\pm$ ambiguity.** The proof is *not* a sequential-compactness argument, so an alternating-sign sequence cannot break it. The
  sign is fixed pair by pair, and all constants ($\delta_0,C_0,C_1,C_2,C_4,\kappa_L$) depend only on $L$. Remark (ii) correctly
  explains why an absolute $O(\|f\|^3)$ bound would not suffice.
- **Corollary C.** $g_\pm(\varepsilon)$ are analytic $\mathcal P_L$-valued, and $K_2=\sigma K_1+x$ gives $g_\sigma=0$. A real-analytic
  vector-valued function that is not identically zero has isolated zeros (take a non-zero component), and two countable sets
  cannot cover an interval. Correct.

## 4. Section 5 — correctly labelled conditional

- **Labels.** Theorem D is tagged [conditional on Lemma R] in the polynomial-coefficient case and [conditional on Lemmas R and U] in
  general. Lemma R, U and U′ are tagged [open].
- **Conditional proof** checked:
  - $P$-order count: $\mathrm{ord}(e_1-e_2)\ge\alpha+\beta$, using injectivity of $R$ coefficientwise.
  - $M$-orders: $\ge\alpha+\beta+1$, $\ge\alpha+\beta+2$ and $\ge\alpha+\beta+1$. Lemma R's $C^\infty$ property gives $D^3E$ bounded
    near $0$ by continuity at $0$.
  - Leading term: $\frac12\varepsilon^{\alpha+\beta}B(a^*,b^*)$, using continuity of $B$ on $C^1\times C^1$.
  - The analytic case follows from uniqueness of Taylor series.
  - Only fix: m1.

## 5. Section 6

### 5a. Prop. 6.1 — VALID
N110 Thm 2 (mirror ⟹ $M_{K_1}(u_0)=P_{K_1}(u_0)$) combined with N110 Thm 1 Steps 1–2, which are pointwise in $u$. The strictly
convex "shadow boundary $=\partial S$" remark is correct.

### 5b. Theorem 6.2 — VALID
- **(a), $d\ge4$.**
  - $\{v,w,e\}^\perp\ne0$, which gives $x(v)-x(w)\in\mathrm{span}\{v,w,e\}$.
  - The Step 5 algebra, run on the projections to $e^\perp$, needs $\pi v\notin\mathrm{span}\{\pi v_1,\pi v_2\}$. The exceptional set
    $\mathrm{span}\{v_1,v_2,e\}\cap S^{d-1}$ is null for $d\ge4$.
  - Then $\nabla h'\in\mathrm{span}\{v,e\}$ a.e. Every skew $A$ with $Ae=0$ has $Av\perp v,e$, and Fubini along the measure-preserving
    flow $e^{sA}$, plus continuity, gives $SO(d-1)$-invariance.
- **(b), $d=3$.**
  - $\partial_\chi h=\sin\phi\,\tau(\chi)$ a.e. Measurability of $\tau$ is handled correctly: $\tau$ agrees a.e. with
    $\partial_\chi h/\sin\phi$.
  - The meridian computation was re-derived in full. On $C_u$, $h=p_0+c|\sin|+c'\sin$ with $c=\frac12(T(\arg w)+T(\arg(-w)))$.
    $\mathcal A(p)=\frac12\int(p^2-p'^2)$ holds for every planar convex body (Lipschitz $p$). Also $\mathcal A(\sin)=\mathcal A(|\sin|)=0$,
    $\tilde{\mathcal A}(\sin,\cdot)=0$ on the relevant functions, $\tilde{\mathcal A}(\sin,|\sin|)=0$, and
    $|\sin|''=-|\sin|+2\delta_0+2\delta_\pi$. Hence $P_{K_2}(u)=\mathcal A(p_0)+2c(h(e)+h(-e))$, and $c$ is constant.
  - Faces: $h_{F(\pm e)}(y)=h'(\pm e;y)$ (Schneider Thm 1.7.2). The zonal part contributes $r_\pm|y|$ by $SO(2)$-invariance and
    homogeneity, with $r_\pm\ge0$. Both faces carry the *same* odd part $q$, so they have constant widths $2r_\pm$ and are parallel
    bodies of one another.
  - "Revolution iff $q$ linear": an odd, rotation-invariant function on $e^\perp$ vanishes, since rotation by $\pi$ is $y\mapsto-y$.
    The non-parallel-axis case forces $SO(3)$-invariance, so $K_1$ is a ball (N110 Cor. 2.1). Disc or point faces correspond to
    linear $q$ via even and odd parts. Strict convexity makes $F(e)$ a point, hence $q$ is linear.
  - Note: (b) uses $M,P$ only on horizontal directions. The remaining data are unused, which is why only a necessary condition results.
- **Consistency with NRZ13.** In even $d\ge4$ the NRZ13 pair consists of coaxial bodies of revolution, exactly what (a) predicts for
  any partner of a body of revolution. Since NRZ13's reduced one-dimensional problem has non-unique solutions, (a) cannot be upgraded
  to uniqueness by parity-blind arguments, and the theorem does not claim this. No contradiction. In $d=3$ the strictly convex
  smooth bodies of NRZ type are covered by "strictly convex ⟹ revolution".

### 5c. Remark 6.3 — VALID (m4)
- **Horizontal $u$.** The projections are $K_Z|u^\perp$ plus a segment of length $w$ (constant width). The double normal of $D$ lies
  in a plane $u^\perp+tu$, and the section through it projects onto everything, so $M=P$ for both bodies.
- **Non-horizontal $u$, centrally symmetric $K_Z$.** The mixed areas coincide (even surface measure; equal even parts
  $\frac w2|y_h|$), so $P_{K_2}-P_{K_1}=|\langle u,e\rangle|(\mathrm{area}\,D-\mathrm{area}\,D_0)<0$ (Barbier plus the
  isoperimetric inequality). For a Reuleaux triangle this is $-w^2(\frac{\sqrt3}2-\frac\pi4)|\langle u,e\rangle|$.

### 5d. Prop. 6.4 — (a) VALID; (b) see S1
- **(a).** For horizontal $u$, the reflection in $u^\perp$ fixes zonal $\varphi$, so $\nabla\varphi\perp u$ on $C_u$ and $V_\varphi(u)=0$.
  Hence $\partial_u\psi$ is constant on $C_u$, so $\psi=Z(\phi)+\sin\phi\,T(\chi)$ with $T$ continuous. Near the pole,
  $\psi-Z=Q(v_h)$ in the smooth chart $v\mapsto v_h$, so $Q$ is $C^1$ at $0$, and a 1-homogeneous function differentiable at $0$
  is linear. Correct.
- **(b).** $V_\varphi(u)=2\pi s^2\mathrm{Var}(g'(\rho X))$, and the expansion
  $\mathrm{Cov}=a_pb_q(c_{p+q}-c_pc_q)\rho^{2(p+q)}+O(\rho^{2(p+q)+2})$ is correct for $C^\infty$ germs. The gap is the final step;
  see S1.
- **Exploratory numerics on the flat case [numerical]** (`zonal_zero_divisor*.py`, `zonal_ratio_scan.py`):
  - Setup. Zonal $a,b$ with $\alpha=g_a'$, $\beta=g_b'$ give exactly $B(a,b)(u)=2\pi s^2\mathrm{Cov}(\alpha(\rho X),\beta(\rho X))$.
    A counterexample to the stated (b) would be $\alpha$ constant on $(-\rho_0,\rho_0)$, $\beta$ a polynomial, and
    $\mathrm{Cov}\equiv0$. For $\rho>\rho_0$ this is a degenerate Volterra equation for $\tilde\alpha=\alpha-\alpha(0)$, and a
    solution can start only at a zero $\rho_0$ of $D=\beta-m_\beta$.
  - Local exponent: $\tilde\alpha\sim(y-\rho_0)^\gamma$ with $\gamma=(1.5r-1)/(1-r)$, where $r=m_\beta'(\rho_0)/\beta'(\rho_0)$.
    Continuity of $\tilde\alpha$ (needed for $\psi\in C^1$) requires $r\in(\frac23,1)$.
  - Random scan: 20000 even polynomials $\beta$ for each degree $6,8,10,12,16$ (about 36000 zeros of $D$ in $(0,1)$). In at least
    99.8% of zeros $r\in(0,\frac23)$; at the largest zero the median is $r\approx0.15$ ($\gamma\approx-0.9$). The share with
    $r\in(\frac23,1)$ is $0.0000$ to four decimals for every degree. A targeted search (`zonal_zero_divisor2.py`, degree $\le10$,
    $\rho_0\in(0.3,0.85)$ the largest zero, $r\in(0.72,0.9)$) found none.
  - Forcing $r=0.85$ by linear constraints creates a second zero of $D$ next to $\rho_0$ (first script); the resulting least-squares
    "solutions" do not converge and are not uncorrelated (independent quadrature: $|\mathrm{corr}|$ up to $0.5$).
  - Conclusion: this mechanism does not produce a $C^1$ counterexample. S1 remains a gap, consistent with the constructor's
    statement that the flat zonal case is open.

### 5e. Prop. 6.5 — VALID
- The Liouville symmetry gives $\int\!\!\int(\partial_u\varphi)^2=\pi\|\nabla\varphi\|^2$, and the $D$-part is diagonal.
- $\lambda_3=\frac{15}2\pi$ and $\lambda_5=\frac{735}{32}\pi$ hold exactly. The bound $\lambda_k\ge\frac58\pi k(k+1)$ uses
  $P_{2j}(0)^2\le1/(\pi j)$; exact check for $2\le k\le401$: the minimum ratio is $5/8$, at $k=3$ (`beta_exact.out`).
- (b) follows from N110 Lemma 4.6.

## 6. Section 7 — labels correct
- B13 is tagged [numerical]; the §7.2 symbol computation is tagged [heuristic, not a proof]; the §7.3 zonal disjoint-support
  statement is [proved, negative]. That proof was re-checked: Laurent series of $J(r)$ for $r>\cos\rho'$, then vanishing moments
  force $g'=0$.
- **Numerics reproduced independently** (`indep_B_checks.out`). The saved pairs were re-evaluated using only the basis *values* of
  the constructor's `real_sh`. Normal derivatives were computed by FFT along great circles, not by their derivative formula, and
  $Da$ was cross-checked against $\sum\mu_ka_k(u)$ ($10^{-14}$).

  | Pair | max\|B\| (200 random u) | rms·√(4π) | Constructor's ‖B‖_{L²} |
  |---|---|---|---|
  | $L=17$ | $2.40\cdot10^{-6}$ | $2.94\cdot10^{-6}$ | $2.889\cdot10^{-6}$ |
  | $L=15$ | $9.8\cdot10^{-6}$ | — | — |
  | $L=13$ | $3.8\cdot10^{-5}$ | — | — |

  - For all three pairs: $\|\nabla a\|=\|\nabla b\|=1$ exactly, $\|a\|=0.155$ and $\|b\|=0.170$ at $L=17$, $a,b$ far from parallel
    ($|\cos\angle|\le0.22$), and the mean of $V_a,V_b$ is about $0.2$, consistent with Prop. 6.5.
  - These are genuine near zero divisors. The labels and caveats ("upper bounds", "local search") are accurate, apart from the
    inference flagged in m2.
- Failed routes in §7.3 are labelled [failed]. Pair swapping and NRZ13 moment matching are correctly described as controlling
  $A,P$ but not $M$.

## 7. Novelty

**Searches (2026-12-09).**
- OpenAlex citing works: NRZ13 (W1983971644, 8), ANRY23 (W4383878099, 2), GRYZ12 (W2154798647, 14), NRZ14 (W2048951881, 13). Titles
  read, and abstracts of the possibly relevant ones: Stephen–Yaskin, *Stability results for sections of convex bodies*, TAMS 2017
  (stability of Makai–Martini–Ódor); Zvavitch, arXiv:2608.29505 (simultaneous section/projection *comparisons*); Morales-Amaya,
  arXiv:2407.12310; Stephen, JMAA 2016; Zhang, JDE 2018 (congruent sections/projections); RYZ12.
- OpenAlex full-text searches: "inner section function brightness function", "maximal sections projections uniqueness convex body",
  "Bonnesen problem sections projections convex", "cross-section body projection body uniqueness", "second order perturbation convex
  body near ball sections projections uniqueness".
- arXiv API searches: abstract contains "maximal section" AND projection; "inner section"; Bonnesen AND section.
- Gardner's *Corrections and Update* v3.0 (Sept. 2026) on Problem 8.9 (as quoted in `NOTE.md`): odd dimensions not addressed.

**Findings.**
- None of these works treats Bonnesen's $(M_K,P_K)$ question in odd dimensions, any local or second-order version of it, or partners
  of bodies of revolution. ANRY23 §7 states explicitly that the answer is unknown "even in a small neighborhood of the unit ball".

| Result | Assessment |
|---|---|
| B1 (Lemma 2.1) | Elementary from Legendre values at $0$; new as stated, no independent interest |
| B2 (binary-form model) | **KNOWN** (Majorana; $\mathbb C[x]/(|x|^2)$ a domain; Cartan product), as the constructor says |
| B3 Theorem A | **NEW AS FAR AS WE CAN TELL**. A short extension of N110 Thm 5.1 (polarization plus $\beta_{k,l}\ne0$ for $k\ne l$); modest depth |
| B5 Theorem B | **NEW AS FAR AS WE CAN TELL**. As far as we can tell the first uniqueness result for the pair problem near the ball, but only for bodies with finitely many harmonics and with $\varepsilon_L$ non-uniform in $L$ (numerically $\kappa_L$ decays fast) |
| B6 Corollary C | New; immediate from Theorem B |
| B7 Theorem D | Conditional; new as a conditional statement |
| B8 Prop. 6.1 | Folklore-level: an immediate consequence of the standard mirror observation (N110 Thm 2) |
| B9 Prop. 6.5 | New, elementary |
| B10 Theorem 6.2 | **NEW AS FAR AS WE CAN TELL**; elementary (mirror observation plus N110 Thm 1 Steps 2–5). Not in NRZ13, ANRY23, GRYZ12, NRZ14, RYZ12 or Gardner's update. The $d=3$ "horizontal constant-width" freedom (with Remark 6.3) is a genuine structural observation |
| B11 Prop. 6.4 | New, with the S1 fix |
| B13–B15 | Numerical / negative / open; correctly not claimed as results |

## 8. Files in `code_hostile_A/`

| File | Content |
|---|---|
| `beta_exact.py` / `.out` | exact rational check of Lemma 2.1 ($k,l\le121$, all parities) and of the $\lambda_k$ claims of Prop. 6.5 |
| `indep_B_checks.py` / `.out` | independent implementation of $B$ (null-vector harmonics, exact gradients, kernel projections); (B2)–(B3) for mixed degrees and parities; re-evaluation of the saved pairs $L=13,15,17$ with FFT normal derivatives |
| `zonal_zero_divisor.py` / `.out` | first exploratory test of the flat zonal case (S1); shows the design artifact (forced ratio ⟹ double zero of $D$) |
| `zonal_zero_divisor2.py` / `.out` | improved test (largest zero of $D$, fixed amplitude, convergence in $N$): no admissible $\beta$ found |
| `zonal_ratio_scan.py` / `.out` | distribution of the local exponent at zeros of $D$ for random even polynomials (degrees 6–16) |
