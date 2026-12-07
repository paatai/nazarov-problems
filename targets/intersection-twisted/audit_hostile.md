STATUS (2026-12-07 20:12 UTC): hostile audit (with literature check) of `constructor_A.md` v2 (status line 19:36 UTC) and of the
matching rows of `NOTE.md` v2 — COMPLETE (v1). No fatal error. Every [proved] claim survives: Lemma 1, Theorem A, Props 4.1–4.2,
Theorems B–D are VALID (modulo the cited theorems); Lemma 2.2 and Remark 3.1 are VALID WITH FIXES (minor). §6.5(c)–(d), tagged
[conditional], is INVALID AS TAGGED: its hypothesis is false and its constants are wrong at leading order, so it must be downgraded
to [heuristic]. Literature: Lemma 1 is known in substance (an index-misprinted general version in Wei–Wang–Lu 2015; verbatim as a
step of Lin 2026); the scalar periodic case is an immediate corollary of Lin 2026 + MSY; the GL-twisted case and Theorems B–D were
not found in the literature.

# Hostile audit — constructor A (N107: twisted fixed and periodic points of the intersection body operator)

**Audited.** `constructor_A.md` v2 (19:36 UTC): every claim tagged [proved] or [conditional], plus the [numerical] statements of
§7 insofar as they are quoted as support. Also the rows C0–C10 and the novelty remarks of `NOTE.md` v2, and the scripts in
`code_A/` (read; the first-step output of `orbit_axi.py` was reproduced independently, §3.2). Own code: `code_audit/` (two
single-threaded scripts with their outputs, 32 KB). Third-party sources were read in /tmp only.

**Conventions.** $n\ge3$ unless stated. A star body is a compact set, star-shaped with respect to $0$, with positive continuous
radial function; this is MSY's definition (arXiv source of 2408.08171, §1: "The set $K$ is called a star body if $\rho_K$ is
positive and continuous") and does not include origin symmetry. A centred ellipsoid is $AB_n$, $A\in GL(n)$.
$\beta(K)=|IK|/|K|^{n-1}$.

## 1. Verdict table

| claim in `constructor_A.md` | verdict | fixes (all minor unless stated) |
|---|---|---|
| Lemma 2.1 and consequences (§2.1) | VALID | — |
| Lemma 2.2 (§2.3) | VALID WITH FIXES | F1 (constant for $n=2$), F2 (Borel extension) |
| Corollary 2.3, Lemma 2.4 | VALID | — |
| **Lemma 1** (one-step inequality, equality case) | VALID | novelty wording (F5) |
| Lemma 2 (a),(b),(c) | VALID | — |
| (R1)–(R3) (§2.5) | VALID | — |
| **Theorem A** (all periods, all $T\in GL(n)$) | VALID modulo MSY Thm 1.1 | novelty wording (F5, F6) |
| Remark 3.1 (Borel sets) | VALID WITH FIXES, modulo MSY Rem. 1.4 | F2, F3 |
| Proposition 4.1 (rotation twists, $n\ge2$, MSY-free) | VALID | — |
| Proposition 4.2 and consequences (i)–(iii) | VALID modulo MSY | — |
| §4.4 (linearization with twist) | VALID | — |
| **Theorem B** (convex bodies: global attraction) | VALID modulo MSY (convex case), Busemann, John, Blaschke | optional F9 |
| **Theorem C** (dichotomy) | VALID modulo MSY + FNRZ Thm 1 | — |
| Lemma 6.1 (three-step smoothing) | VALID modulo (S1)–(S4) | — |
| **Theorem D** (converge or $d_{BM}\to\infty$) | VALID modulo MSY + FNRZ Thm 1 + (S1)–(S4) | — |
| §6.4 (spike example) | VALID | — |
| §6.5(a),(b) (sections, $d_{BM}$ lower bounds) | VALID | — |
| §6.5(c) (leading-order model) | INVALID AS TAGGED (not fatal: nothing else depends on it) | F7: hypothesis false, constants wrong at leading order; retag [heuristic] |
| §6.5(d) (no stability of Lemma 1; lingering) | NOT ESTABLISHED (heuristic) | F7 |
| §7 numerics | evidence only; the first step of §7.2(c) is reproduced (§3.2) | F8 (two wording errors) |
| `NOTE.md` ledger C0–C9 | consistent with the above | F5, F6 (novelty text in C1, §1, §3.4, §5) |
| `NOTE.md` C10 and §5 bullet on approximate 2-cycles | INVALID AS TAGGED | F7 |

## 2. Detailed checks

### 2.1 Preliminaries (§2)

*Lemma 2.1.* Recomputed. $AK\cap u^\perp=A(K\cap H)$ with $H=A^{-1}u^\perp=(A^tu)^\perp$. For a prism $P=E+[0,1]\nu$ over
$E\subset H$, $AP$ is a prism over $AE$ whose height along the unit normal $\nu'=A^{-t}\nu/|A^{-t}\nu|$ of $AH$ is
$\langle A\nu,\nu'\rangle=1/|A^{-t}\nu|$. Hence $|AE|_{n-1}=|\det A|\,|E|_{n-1}\,|A^{-t}\nu|=|\det A|\,|E|_{n-1}/|A^tu|$, i.e.
$\rho_{I(AK)}(u)=|\det A|\,\rho_{IK}(A^tu)=|\det A|\,\rho_{A^{-t}IK}(u)$. Consequences: $I^2(AK)=|\det A|^{n-1}I(A^{-t}IK)
=|\det A|^{n-2}A\,I^2K$, and by induction $I^m(AK)=c\,A^{(-t)^m}I^mK$. $IK$ is an origin-symmetric star body for every star body
$K$: $\rho_{IK}\ge\frac{|S^{n-2}|}{n-1}(\min\rho_K)^{n-1}$, and continuity follows from uniform continuity of $\rho_K^{n-1}$ and local
continuity of an orthonormal frame of $u^\perp$. Numerically confirmed (§3.1): pointwise relative error $4\cdot10^{-16}$ for a smooth
body, $8\cdot10^{-7}$ for a Lipschitz one.

*Lemma 2.2.* The coarea formula $d\theta=(1-t^2)^{(n-3)/2}dt\,dw$ for $\theta=tu+\sqrt{1-t^2}w$ is correct, and
$|tu+\sqrt{1-t^2}w-w|\le\sqrt2|t|$. Write the integrand of $G_\varepsilon(u)-\int_{u^\perp}g$ as
$(1-t^2)^{\frac{n-3}2}\int[g(tu+\sqrt{1-t^2}w)-g(w)]\,dw+((1-t^2)^{\frac{n-3}2}-1)\int g$. The first term is at most
$\sup_{|t|<\varepsilon}(1-t^2)^{\frac{n-3}2}\cdot|S^{n-2}|\,\omega_g(2\varepsilon)$. The prefactor is $\le1$ for $n\ge3$. For
$n=2$ it equals $(1-\varepsilon^2)^{-1/2}>1$, so the displayed bound is off by this factor there. This is harmless (the factor
tends to $1$) but should be corrected (F1). The symmetric-kernel/Fubini step and the limit are fine: both sides converge
uniformly.
The extension to Borel functions: $\mu_1=\mu_2$ as Borel measures on $S^{n-1}\times S^{n-1}$ follows correctly from Riesz and
Stone–Weierstrass. "The iterated integrals being computed by Tonelli" is not the right justification, since $\mu_1$ is not a product
measure. What is needed is that the iterated-integral functional $F\mapsto\int\int_{S^{n-1}\cap u^\perp}F(u,\theta)\,d\theta\,du$
(measurability of the inner integral included) agrees with $\int F\,d\mu_1$ for bounded Borel $F$. This follows from the monotone
class theorem, because both agree on $C(S^{n-1}\times S^{n-1})$ (F2). It is used only in Remark 3.1.

*Corollary 2.3.* $\tilde V_1(K,IL)=\frac1{n(n-1)}\int\rho_K^{n-1}\mathcal R_0(\rho_L^{n-1})$. The normalization is right and the
symmetry follows from Lemma 2.2. *Lemma 2.4.* Hölder's inequality with $p=\frac n{n-1}$, $q=n$; equality iff $\rho_L^n\propto\rho_K^n$
a.e., hence everywhere by continuity. Correct.

*Lemma 1.* Corollary 2.3 with $(K,L)\to(IK,K)$ gives $|IK|=\tilde V_1(IK,IK)=\tilde V_1(K,I^2K)$, and Lemma 2.4 applies to the
star bodies $K,I^2K$. The equality case ($I^2K=cK$) and the equivalence with $\beta(K)\le\beta(IK)$ (division by
$|K|^{n-1}|IK|^{n-1}>0$) are correct. Neither symmetry nor convexity of $K$ is used. Confirmed numerically on 14 bodies, including
non-symmetric, non-convex, Lipschitz and Hölder-$\frac12$ ones (§3.1): the margin $1-|IK|^3/(|K|^2|I^2K|)$ is between $0.009$ and
$0.19$, against quadrature errors of $\le2\cdot10^{-4}$.

*Lemma 2.* (a) $|I(AK)|=|\det A|^n|\det A|^{-1}|IK|$, so both numerator and denominator scale by $|\det A|^{n-1}$. (b) Monotonicity
of $I$, $I(bK)=b^{n-1}IK$, the symmetric roles, and the infimum over $(a,b,T)$ are all fine. (c) is fine. Correct.

*Non-symmetric bodies and "centred".* MSY Thm 1.1 is stated for star bodies in the above sense (no symmetry). In Theorem A every
solution $K=T^{-1}I^mK$ is automatically origin-symmetric, and Lemma 1 does not need symmetry. "Centred ellipsoid" means
origin-centred, and that is what MSY prove. No issue.

### 2.2 Reductions (§2.5)
Checked:
* the congruence rule $IK'=|\det A|^{-1}A^tTA\,K'$ for $K'=A^{-1}K$;
* the normal form $A^tTA=\bigoplus_jr_j\mathrm{Rot}(-\varphi_j)\oplus I$ (with $r_j\cos\varphi_j=1$, $r_j\sin\varphi_j=a_j$) and
  $N^{-t}N=\bigoplus_j\mathrm{Rot}(-2\varphi_j)\oplus I$;
* the use of $-T$ when $K$ is symmetric;
* (R3): $I^4K=c^{(n-1)^2+1}R^2K$.

Correct.

### 2.3 Theorem A (§3)
The proof uses finitely many applications of Lemma 1, $\beta(K_0)\le\dots\le\beta(K_m)$, and one application of Lemma 2(a),
$\beta(K_m)=\beta(TK_0)=\beta(K_0)$. No bound on $\beta$ and no compactness is needed. Equality in the first link gives
$I^2K=cK$; MSY Thm 1.1 (hypotheses: $n\ge3$, $K$ a star body, $c>0$) then gives a centred ellipsoid. The converse
$I^2(AB_n)=\omega_{n-1}^n|\det A|^{n-2}AB_n$ is correct. The parity of $m$ plays no role. $n\ge3$ enters only through MSY.
Hostile attempts that do not break it: $\det T<0$ (only $|\det|$ enters); $m=1$, $T=-\mathrm{Id}$ (then $IK=K$, Cor. 1.2 of MSY);
$T$ of infinite order modulo scalars (irrelevant, since the chain has length $m$).
Note: this is exactly the FNRZ question (periodic points of $I$ in $S_d$, i.e. $I^mL=TL$). FNRZ's Corollary is its local version.

### 2.4 Remark 3.1 (Borel sets)
* Positivity and finiteness of $|I^jK|$ are correct: $\int\rho_{IK}=\frac{|S^{n-2}|}{n-1}\int\rho_K^{n-1}>0$ by Lemma 2.2 with
  $f\equiv1$, Hölder gives the lower bound, and $\rho_{IK}\le\frac{|S^{n-2}|}{n-1}\|\rho_K\|_\infty^{n-1}$.
* Hölder's equality case gives $\rho_{I^2K}=c\rho_K$ a.e.
* Lemma 2(a) carries over.

One line is missing (F3): for the hypothesis "$I^mK=TK$ up to a null set" to propagate along the chain, one needs $\rho_{IK}$ to
depend only on the a.e.-class of $\rho_K$. This is true. If $\rho_K$ changes on a null set $N$, then by Lemma 2.2 with $f\equiv1$,
$g=\mathbf 1_N$, we have $\mathcal H^{n-2}(N\cap u^\perp)=0$ for a.e. $u$; so $\rho_{IK}$ changes only on a null set, and by induction
so do all later iterates.
MSY Remark 1.4 is stated for star-shaped bounded Borel sets, equation and conclusion up to null sets (MSY source §1). With F2 and
F3 the remark is VALID.

### 2.5 Proposition 4.1
First, $|IK|=\tilde V_1(K,I^2K)=c\,\tilde V_1(K,RK)\le c|K|$. Second, $c|K|=\tilde V_1(RK,I^2K)=\tilde V_1(IK,I(RK))=
\tilde V_1(IK,R\,IK)\le|IK|$ (Corollary 2.3 with $(K,L)\to(IK,RK)$, and $I(RK)=R\,IK$). So both dual-Minkowski inequalities are
equalities; hence $RK=\lambda K$ with $|RK|=|K|$, so $RK=K$, and likewise $R\,IK=IK$. Only Lemmas 1, 2.4 and Corollary 2.3 are
used, valid for $n\ge2$. Correct.

### 2.6 Proposition 4.2
* $VB_n=B_n\iff V\in O(n)$.
* By Theorem A every solution is $AB_n$, and $I^m(AB_n)=TAB_n\iff c_m(A)^{-1}(A^{(-t)^m})^{-1}TA\in O(n)$.
* Scaling: from $I^m(sAB_n)=s^{(n-1)^m}c_m(A)A^{(-t)^m}B_n$ one gets $c_m(sA)=s^{(n-1)^m-1}c_m(A)$ ($m$ even, since
  $(sA)^{(-t)^m}=sA$) and $c_m(sA)=s^{(n-1)^m+1}c_m(A)$ ($m$ odd, since $(sA)^{-t}=s^{-1}A^{-t}$). In both cases
  $c_m(sA)(sA)^{(-t)^m}V(sA)^{-1}=s^{(n-1)^m-1}c_m(A)A^{(-t)^m}VA^{-1}$, and $(n-1)^m-1\ge1$ for $n\ge3$, so every $\lambda>0$ is
  reached.
* Consequence (i): $T\sim\lambda V$.
* Consequence (ii): $T^{-t}=\lambda^{-1}AVA^t$, so $T^{-t}T=AV^2A^{-1}$. In the example, $T^{-t}=T^t$, the cosquare is
  $T^tT=\begin{pmatrix}1&2\\2&5\end{pmatrix}\oplus1$, and its eigenvalues are $3\pm2\sqrt2$.
* Consequence (iii): with $D=\mathrm{diag}(r_j^{-1/2},r_j^{-1/2},\dots,1,\dots)$, $D^tND=\bigoplus\mathrm{Rot}(-\varphi_j)\oplus I$.
  The negative definite case uses $-V'\in O(n)$.

Correct.

### 2.7 §4.4
The linearization of $\omega_{n-1}^{-1}I$ at $B_n$ has multiplier $(n-1)P^{(n)}_{2l}(0)$ on $\mathcal H_{2l}$. This is $-1$ for
$l=1$ and $3/(n+1)$ for $l=2$, so the multiplier of $I^2$ on $\mathcal H_{\ge4}$ is $\le9/(n+1)^2$. The twist composes with the
unitary map $\varphi\mapsto\varphi\circ R$. Correct (and not needed).

### 2.8 Theorem B (§5)
* Busemann's theorem (GT Thm 8.1.10) needs an origin-symmetric convex body. This holds for all $K_j$, and for $j\ge j_0$ in the
  general clause.
* Step 1: monotone (Lemma 1 + Lemma 2(a)) and bounded (Lemma 2(b) with $d_{BM}\le\sqrt n$).
* Step 2: uses convexity of $C'$ in $C'+\delta C'=(1+\delta)C'$; this gives $d_{BM}\le(1+\delta)^2$.
* Step 3:
  * the Blaschke limit $L$ satisfies $B_n\subseteq L\subseteq\sqrt nB_n$, so it is a convex star body;
  * $\beta(L)=\lim\beta(L_{j_k})$ by Lemma 2(b);
  * $IL_{j_k}=|\det T_{j_k}|T_{j_k}^{-t}K_{j_k+1}$ and Lemma 2(c) give $\beta(IL)=\beta_\infty$;
  * so $I^2L=cL$ by Lemma 1, $L$ is an ellipsoid by MSY (convex case suffices), and submultiplicativity of $d_{BM}$ gives the
    contradiction.
* FNRZ is not used.

The argument is a LaSalle invariance principle, with Lyapunov function $\beta$ and orbit precompact in $\mathcal S_n$ by John +
Blaschke. No gap found.

### 2.9 Theorem C (§6.1)
* $\beta(I^{j_k}K)\to\beta(L)$ by Lemma 2(b); by monotonicity the whole sequence converges, so no upper bound on $\beta$ is needed.
* Lemma 2(c) gives $\beta(IL)=\beta(L)$; Lemma 1 and MSY then make $L$ an ellipsoid.
* FNRZ Thm 1 is applied to $I^{j_k}K$, $j_k\ge1$. The published version (p. 2630) is "$I^mL\to B_d$ in $S_d$ … for all $L$
  sufficiently close to $B_d$ in the Banach–Mazur distance", where $S_d$ is the set of classes of origin-symmetric star-shaped
  bodies modulo $GL(d)$. Its hypotheses hold.
* Exclusivity is clear.

Correct.

### 2.10 Lemma 6.1 (§6.2)
* (S1): $|\lambda_{2m}|=|S^{n-2}|\prod_{i\le m}\frac{2i-1}{n+2i-3}=|S^{n-2}||P^{(n)}_{2m}(0)|\asymp m^{-(n-2)/2}$, a gain of
  $\frac{n-2}2$ Sobolev orders per transform.
* Exponent chain:
  * $\rho_1\in H^{(n-2)/2}\subseteq H^{1/2}$ ($n\ge3$);
  * $f_1=\rho_1^{n-1}\in H^{1/2}$ by (S2), the power being Lipschitz on the range;
  * $\rho_2\in H^{(n-1)/2}\subseteq H^1$ ($n\ge3$);
  * $f_2\in H^1$ by (S3), the range being bounded away from $0$ and $\infty$;
  * $\rho_3\in H^{n/2}\subset C^{0,\alpha}$ for $\alpha<\frac12$ by (S4).
* Lower bounds $\rho_{k+1}\ge c_1(\min\rho_k)^{n-1}$, with constants depending only on $(n,M,\alpha)$.

(S1)–(S4) are standard. Correct.

### 2.11 Theorem D
* $I^3(T_kK_{j_k})=c_kT_k^{-t}K_{j_k+3}$ (3 is odd).
* Arzelà–Ascoli; the uniform limit is $\ge c>0$, so it is a star body.
* Uniform convergence with a positive lower bound gives $d_{BM}\to1$.
* Theorem C.

Correct.

### 2.12 §6.4 and §6.5(a),(b)
§6.4 exponents: $h^n\varepsilon^{n-1}=1$, $h\sin\varepsilon\asymp\varepsilon^{1/n}$, $\varepsilon^{n-2}h^{n-1}=\varepsilon^{-1/n}$,
$t\lesssim\varepsilon^{1-1/n}$. The containments $K_\varepsilon\subseteq B_n\cup Z(h\sin\varepsilon,h)$ and
$IK_\varepsilon\subseteq\omega_{n-1}B_n\cup D(R,R\sin\varepsilon)$ hold, and the standing assumptions $r,t<\frac13$, $\ell,R>2$ of
(b) hold for small $\varepsilon$. §6.5(a): section areas recomputed. §6.5(b): the midpoint argument is correct, including the sign
normalization $q\mapsto-q$ (which uses the symmetry of $E$) and the characterization
$d_{BM}(K,B_n)=\inf\{s:E\subseteq K\subseteq sE\}$. Correct.

### 2.13 §6.5(c)–(d): the leading-order model is wrong at leading order
**What (c) assumes.** As $r\to0$ with $V=r^{n-1}\ell$ fixed, the corrections change radial functions "by a factor $1+o(1)$
outside a set of directions carrying volume $o(1)$". In the model this justifies
$\omega_{n-1}^{-1}I(B_n\cup Z(r,\ell))\approx B_n\cup D(\kappa r^{n-2}\ell,r^{n-1})$ and the analogous disc$\to$cylinder rule.

**Exact thin-limit profile.** For $u$ near the equator put $\tau=\ell|u_n|/(r|u'|)$. In coordinates
$(a,b)\in\mathbb R\times\mathbb R^{n-2}$ on $u^\perp$, the cylinder reads $a^2u_n^2+|b|^2\le r^2$, $|a||u'|\le\ell$. Integrating the
$a$-length $2\min(\sqrt{r^2-|b|^2}/|u_n|,\ell/|u'|)$ over $|b|\le r$, and using the layer-cake formula, gives
$$\rho_{IZ}(u)/\omega_{n-1}=r^{n-2}\ell\,G(\tau),\qquad G=F/\tau,\qquad
F(\tau)=\tfrac{\omega_{n-2}}{\omega_{n-1}}\textstyle\int_{-\min(\tau,1)}^{\min(\tau,1)}(1-s^2)^{\frac{n-2}2}ds .$$
For $n=3$: $G(\tau)=\frac2\pi(\arcsin\tau+\tau\sqrt{1-\tau^2})/\tau$ for $\tau<1$, and $G=1/\tau$ for $\tau\ge1$.
The model uses $\min(\kappa,1/\tau)$, $\kappa=G(0)$. The two agree only for $\tau\ge1$ and at $\tau=0$. For $0<\tau<1$ — the
"truncation" regime, where $u^\perp$ leaves $Z$ through its end caps — $G/\min(\kappa,1/\tau)$ dips to $0.885$ ($n=3$),
$0.852$ ($n=4$), $0.836$ ($n=5$). This regime is scale-invariant in $\tau$. As $r\to0$ at fixed $V$ it carries a fixed share of
$|IZ|$: $77.5\%$ for $n=3$, $91.0\%$ for $n=4$, $96.8\%$ for $n=5$ (§3.2). So the hypothesis of (c) is false. §6.5(a) does not
suggest it either, since (a) only covers the two endpoint regimes.

**Consequences.**
1. **The first step from an exact $B_n\cup Z(r,\ell)$ has a different constant.** As $r\to0$ at fixed $V$,
   $E_1\to2\frac{|S^{n-2}|}{|S^{n-1}|}\big(\frac{\omega_n}{2\omega_{n-1}}\big)^{n-1}\big(\int_0^\infty G^n\big)E_0^{n-1}$.
   For $n=3$ this is $E_1/E_0^2\to\frac49\int_0^\infty G^3=0.98626$, not $\frac{32}{3\pi^2}=1.08076$ (ratio $0.913$).
   A direct computation with the exact section areas of the union, without any thin-limit approximation (§3.2), confirms this.
   Here $\ell=E_0/(1.5r^2)$ with target $E_0=0.925$; the actual $E_0$ is slightly smaller at the two largest $r$:

   | $r$ | actual $E_0$ | $E_1$ | model $\frac{32}{3\pi^2}E_0^2$ | exact leading order $0.98626\,E_0^2$ |
   |---|---|---|---|---|
   | 0.1 | 0.9100 | 1.32403 | 0.89505 | 0.81679 |
   | 0.03 | 0.9237 | 0.98967 | 0.92203 | 0.84141 |
   | 0.01 | 0.9249 | 0.89079 | 0.92442 | 0.84359 |
   | 0.003 | 0.9250 | 0.85760 | 0.92470 | 0.84384 |
   | 0.001 | 0.9250 | 0.84840 | 0.92472 | 0.84386 |
   | 0.0003 | 0.9250 | 0.84522 | 0.92472 | 0.84387 |

   The $r=0.1$ and $r=0.03$ rows reproduce, to within 0.2%, the values in §7.2(c) obtained with `code_A/` ($E_1=1.32$ against a
   predicted 0.90, and $E_1=0.991$ against a predicted 0.923). This independently confirms that code at step 1. But the model's
   error does not "improve as $r\to0$" (§7.2(c)). It changes sign between $r=0.03$ and $r=0.01$, and tends to $-8.7\%$
   ($0.84387/0.92472-1$).
2. **The cylinder/disc family is not invariant even at leading order.** The pancake $\omega_{n-1}^{-1}IZ$ has radius $r\ell G(\tau)$
   at height $r^2F(\tau)$ ($n=3$). This radius falls from $\kappa r\ell$ at the equator to $r\ell$ at the rim of its flat top (a
   factor $\kappa=4/\pi$), over heights that carry most of its volume. A uniform disc has constant radius. After one step the shape
   has changed, and the constant of the next step depends on it. Hence the following are not leading-order statements:
   * $V'=\kappa^{n(n-1)}V^{(n-1)^2}$;
   * $V^*=\kappa^{-(n-1)/(n-2)}$;
   * $E^*=3\pi^2/32\approx0.925$;
   * $\beta(K_r)\to\beta(B_n)(1+E^*)^{-(n-2)}\approx3.85$;
   * "volumes are modelled to relative error $o(1)$".

   The model's internal algebra is correct ($r'/\ell'=r/\ell$ and the $V$-recursion check out); the error is in its input.
3. **What survives is heuristic.** At leading order $E_{j+1}=c_jE_j^{n-1}$, with profile-dependent $c_j$ bounded above and below.
   A shooting argument in $V$ should then give orbits that linger in the thin regime for many steps. That requires an analysis of
   the needle$\leftrightarrow$pancake profile dynamics, which is not done. (d)(i) would follow from (d)(ii) by pigeonhole: $\beta$ is
   monotone and bounded by $\beta(B_n)$, so $N$ lingering steps contain one with increment $\le\beta(B_n)/N$. But (d)(ii) is not
   proved. The numerics of §7.2(c) show lingering (about 8 steps). They do not confirm the model's constants.

Verdict: §6.5(c)–(d) and `NOTE.md` C10 / §5 ("approximate 2-cycles … numerically confirmed") are INVALID AS TAGGED. They should
be [heuristic] (F7). Nothing in Theorems A–D or Lemma 6.1 depends on §6.5(c)–(d).

### 2.14 §7 numerics
These are evidence only and not used in any proof. Two wording errors (F8):
1. §0 and §7.2(c) say orbits linger "at Banach–Mazur distance about 8–33". But $D_j$ is defined as an *upper* bound for
   $d_{BM}(I^jK,B_3)$, so it cannot show that an orbit stays far from $B_3$. A lower bound is needed, e.g. §6.5(b1)/(b2). For the
   initial body of the $r=0.03$ run ($\ell=685$), (b1) gives $d_{BM}\ge\min(\ell/2,1/(3r))=11.1$, against $D_0=33$. Lower bounds
   along the orbit were not computed.
2. The sentence "the model is qualitatively right and improves as $r\to0$" is false as stated (§2.13, item 1).

The §7.1 table was not rerun. My own test set (§3.1) supersedes it.

## 3. Independent numerics (evidence only; `code_audit/`)

### 3.1 `lemma1_check.py` (output `lemma1_check_output.txt`, 77 s single-threaded)
**Method.**
* $n=3$, with $\rho_{IK}(u)=\frac12\int_{S^2\cap u^\perp}\rho_K^2$.
* Quadrature: nested great-circle trapezoid, $M=160$, with no interpolation, on a randomly rotated Gauss–Legendre $36\times72$
  grid.
* Bodies: the ball; a random ellipsoid; 6 random non-symmetric $\exp(\text{cubic polynomial})$ bodies; 4 unions of 3–6 off-centre
  balls (non-convex, non-symmetric, Lipschitz); a Hölder-$\frac12$ non-symmetric body; a spiky non-symmetric body.

**Results.**
* **Lemma 1:** $|IK|^3/(|K|^2|I^2K|)\in[0.809,0.991]$ for all 12 non-ellipsoids, and $1-10^{-15}$ for the ball and the ellipsoid.
* **Lutwak's identity** $|IK|=\tilde V_1(K,I^2K)$: relative residual $\le3\cdot10^{-13}$ for the smooth bodies, $\le6\cdot10^{-5}$
  for the unions of balls, $2\cdot10^{-4}$ for the Hölder body.
* **Grid independence.** A rerun on the coarse grid ($24\times48$, $M=96$; output `lemma1_check_output_coarse.txt`, 22 s)
  reproduces every ratio to within $1\cdot10^{-3}$, and to within $5\cdot10^{-8}$ for the smooth bodies.
* **Lemma 2.1 and GL-invariance** ($\mathrm{cond}(A)<3$): pointwise error $4\cdot10^{-16}$, $8\cdot10^{-7}$ and $1\cdot10^{-4}$, and
  $|\beta(AK)-\beta(K)|/\beta(K)=1.5\cdot10^{-14}$, $6\cdot10^{-7}$ and $7.5\cdot10^{-4}$, for the smooth, Lipschitz and Hölder
  bodies respectively. The last value is quadrature-limited: $\beta(K)$ of the Hölder body itself changes by $1\cdot10^{-3}$
  (relative) between the two grids.
* **Chain** ($16\times32$, $M=64$):

  | body | $\beta(K)$ | $\beta(IK)$ | $\beta(I^2K)$ |
  |---|---|---|---|
  | exp-poly | 6.2226 | 7.3990 | 7.4005 |
  | union of 4 balls | 5.9640 | 7.3738 | 7.3888 |
  | spiky | 6.0562 | 7.3350 | 7.3733 |

  All are nondecreasing and below $\beta(B_3)=3\pi^2/4=7.40220$.

### 3.2 `cyl_model_check.py` (output `cyl_model_check_output.txt`, 2 s)
* **Thin-limit constants.**

  | $n$ | $\int_0^\infty G^n$ | model $\int\min(\kappa,1/\tau)^n$ | first-step constant, exact | first-step constant, model | $\min G/\text{model}$ | share of $\lvert IZ\rvert$ with $\tau<1$ |
  |---|---|---|---|---|---|---|
  | 3 | 2.21908 | 2.43171 | 0.98626 | 1.08076 | 0.885 | 0.775 |
  | 4 | 3.72064 | 4.5 | 0.96824 | 1.17105 | 0.852 | 0.910 |
  | 5 | 7.84028 | 10.38258 | 0.95152 | 1.26006 | 0.836 | 0.968 |

* **Direct $n=3$ first step** for $B_3\cup Z(r,E_0/(1.5r^2))$, with exact union section areas (1D quadrature) and a graded colatitude
  grid. The $E_0=0.925$ values are in §2.13. At $E_0=0.6$, $E_1/E_0^2=2.009$, $1.267$, $1.073$, $1.011$, $0.994$, $0.989$ for
  $r=0.1,\dots,0.0003$, tending to $0.98626$.
* **Profile of $IZ$:** at heights $r^2\cdot(0,0.25,0.50,0.72,0.88,0.96,1)$ the radius is
  $r\ell\cdot(1.273,1.265,1.238,1.192,1.127,1.070,1.000)$, while the model keeps $1.273\,r\ell$ throughout.

## 4. Literature check

### 4.1 Sources read
Full text unless noted.

**Classical dual Brunn–Minkowski theory**
* **Lutwak**, *Intersection bodies and dual mixed volumes*, Adv. Math. 71 (1988) 232–261 (lossy text extraction). (4.2), Lemma
  (8.9), and Thm (10.1): Busemann–Petty for $K\in\mathcal I_n$, proved with exactly the pair (8.9)+(4.2). §§11–12 discuss
  Petty–Schneider characterizations. There is no statement of $|IK|^n\le|K|^{n-1}|I^2K|$ and nothing on iterations.
* **Zhang**, *Centered bodies and dual mixed volumes*, Trans. AMS 345 (1994) 777–801 (introduces $I_i$; Thm 2.13, Cor. 2.18–2.21).
  No statement about $I^2$.
* **Grinberg–Zhang**, *Convolutions, transforms, and convex bodies*, Proc. LMS 78 (1999). Cor. 9.8: $I_1L=cL\Rightarrow$ ball, and
  "the problem of generalizing Corollary 9.8 to arbitrary order … remains open". No class reduction for $I$.

**Radial Blaschke–Minkowski homomorphisms**
* **Schuster**, *Volume inequalities and additive maps of convex bodies*, Mathematika 53 (2006) 211–234. Radial
  Blaschke–Minkowski homomorphisms $\Psi$ ($I$ is one), the adjointness $\tilde W_i(K,\Psi_jL)=\tilde W_j(L,\Psi_iK)$ (his (7.3)),
  and dual Minkowski / Brunn–Minkowski / Aleksandrov–Fenchel inequalities for $V(\Psi\,\cdot)$. No statement about $\Psi^2$.
* **Wei–Wang–Lu**, *Inequalities for radial Blaschke–Minkowski homomorphisms*, Ann. Polon. Math. 113 (2015) 243–252,
  doi:10.4064/ap113-3-2, §4 "Monotonicity inequalities", **Theorem 4.2** (details in §4.2 below).
* Other follow-ups searched (Filomat 2018, Open Math. 2020, J. Inequal. Appl. 2014, Bull. Belg. Math. Soc. 2014, Appl. Comput. Math.
  2020, Proc. AMS 2013, Czech. Math. J. 2021): no other $\Psi^2$ statement.

**Recent work on fixed and periodic points**
* **Lin**, arXiv:2611.23812 (Nov 2026, unrefereed): Thm 1.2, (1.6), Lemma 7.1 and Remark 7.2 (details in §4.2).
* **MSY**, arXiv:2408.08171 v4 source / Invent. Math. 241 (2025) 509–558. §1: "Theorem 1.1 provides a partial answer" on periodic
  points; Remark 1.4; the closing remarks on $\Pi^2K$ (Schneider's observation for Petty's conjecture). No monotone functional
  along $I$-iterates and no global convergence.
* **FNRZ**, arXiv:1003.4056 and Adv. Math. 226 (2011) 2629–2642: $S_d$ is taken modulo $GL$; the Question, Thm 1, and the
  Corollary (the local twisted case).
* **Spektor**, arXiv:2607.09412 (July 2026, i.e. before Lin): "$I^mK=cK$ for $m\ge3$ remains open" (§1, §6.2).
* **Lin–Xiong**, arXiv:2510.26381: $I_i^2K=cK\Rightarrow$ ball for $1\le i\le n-2$. Its "periodic" refers only to $I_i^2$.

**Projection-body analogue and other partial precedents**
* **Saroglou–Zvavitch**, J. Funct. Anal. 2016 (arXiv:1511.03381). Thm 1.1 is the local convergence of $\Pi^m$; Thm 1.3 is proved
  from Schneider's $P(K)\ge P(\Pi K)$, with equality iff $K$ is homothetic to $\Pi^2K$, together with convergence. This is the
  projection-body twin of Lemma 1 and of the template "monotone affine-invariant functional + equality case + convergence". They
  cite FNRZ but state no $I$-analogue.
* **Schneider's class reduction**: Schneider 1987; Schneider's book, 2nd ed., pp. 570–571 (as quoted by Saroglou–Zvavitch and by
  MSY); Lutwak's $\Pi_i$ versions.
* **Projection-side iteration papers**: Ortega-Moreno–Schuster arXiv:2104.11552, Prop. 1 (Minkowski valuations); Ortega-Moreno
  arXiv:2112.03729; Berg–Schuster arXiv:1908.01634; Ivaki arXiv:1911.04534; Brauner–Ortega-Moreno arXiv:2302.11973.
* **Alfonseca–Kim**, Canad. J. Math. 2015 (arXiv:1304.3359), Thm 2 (= Kim's thesis Thm 9.3): origin-symmetric convex bodies of
  revolution in $\mathbb R^n$, $n\ge N(\varepsilon)$, have $d_{BM}(I^2K,B_n)\le1+\varepsilon$.
* **Koldobsky–Yaskin–Zymonopoulou** (arXiv:1006.1546) and the Oberwolfach report 2024/58: nothing relevant.

**Citing works.** The citation lists of MSY and FNRZ (OpenAlex) contain no global-convergence or periodic-reduction result.

**Not accessible.** Gardner, *Geometric Tomography* (2nd ed., Ch. 8 notes and Ch. 9); Koldobsky, *Fourier Analysis in Convex
Geometry*; Lutwak's Handbook chapter (1993). These were checked only through the quotations of Problems 8.6/8.7 and Open Problem
12.8 in MSY, Lin–Xiong and FNRZ. Since the inequality is natural, there is a low-to-moderate risk that one of them states Lemma 1
explicitly.

### 4.2 Findings

**Lemma 1 — partly known (known in substance).**
* **Wei–Wang–Lu 2015, Thm 4.2.** This is a class-reduction ("monotonicity") inequality for $\Psi_i$, and $I=\Psi_0$ for the
  generating measure $\mu_{S^{n-2}}$ (their (3.10)).
  * *As printed:* $\tilde W_{n-i-1}(\Psi_iK)/\tilde W_{n-i-1}(K)^i\le\tilde W_{n-i-1}(\Psi_i^2K)/\tilde W_{n-i-1}(\Psi_iK)^i$, for
    $i=0,\dots,n-2$.
  * *Why this is a misprint:* the printed form is not scale-invariant for $i=0$ (it would say
    $\int\rho_{\Psi K}\le\int\rho_{\Psi^2K}$, false for small dilates). Also, their proof uses (3.1) as
    $\tilde W_{n-i-1}(Q,\Psi_iK)=\tilde W_{n-i-1}(K,\Psi_iQ)$, which (3.1) gives only when $i=(n-1)/2$.
  * *Corrected form:* index $\tilde W_i$, exponents $n-i$ and $n-i-1$. The same two-line proof (adjointness with $Q=\Psi_iK$, then
    dual Minkowski (2.9)) is then correct.
  * *Case $i=0$, $\Psi=I$:* exactly $|IK|^n\le|K|^{n-1}|I^2K|$, with equality iff $K$ and $I^2K$ are dilates.
* **Lin 2026, Lemma 7.1, step 2, inequality (7.3), at $m=n-1$.** Here $A$ is the probability hyperplane-Radon average,
  $f=\rho_K^{n-1}$, $p=\frac n{n-1}$, $q=n$, and $g\propto\rho_{I^2K}$ by (2.4)/(1.6). The inequality is literally
  $|IK|\propto\int fg\le\|f\|_p\|g\|_{p'}$, i.e. Lemma 1; step 3 gives its equality case.
* It is the exact dual of Schneider's projection-body class reduction.
* Its ingredients are the pair used by Lutwak in his 1988 Thm 10.1.

Lemma 1 should not be presented as new.

**Monotonicity of $\beta$ along iterates — known in substance.**
* Along $I^2$-orbits, $\beta(I^2K)\ge\beta(K)$ with equality iff $I^2K=cK$: this is explicit in Lin's Thm 1.2 at $m=n-1$, via
  (1.6) and $\mathcal E_{n-1}\propto\beta^{1/n}$.
* Along $I$-orbits: the corrected WWL Theorem 4.2.
* The openness blocks' remark "no functional is known to be monotone along $I$-iterations" was therefore false on literature
  grounds too.

**Theorem A, scalar periodic case ($I^mK=cK$) — known in substance.** It follows immediately from Lin's Thm 1.2 at $m=n-1$ plus
MSY: $I^{2m}K=c'K$ makes $K$ a periodic point of $I^2$, hence $I^2K=c''K$, hence an ellipsoid. Lin does not state this for $I$.
MSY (2024/25) and Spektor (July 2026) regarded it as open; both wrote before Lin's preprint.

**Theorem A, GL-twisted case — new as far as we can tell, but short.** This is FNRZ's question in $S_d$, whose local version is
FNRZ's Corollary. It is not stated anywhere I found. It is a three-line corollary of Lin's Thm 1.2 at $m=n-1$, plus the
GL-invariance of $\beta$ (Lemma 2.1), plus MSY:
* $m$ odd: $I^{2m}K=c\,T^{-t}TK$;
* $m$ even: $I^mK=TK$;
* in both cases $\beta$ is equal at both ends of an $I^2$-chain, so $I^2K=cK$.

Equivalently it follows from the corrected WWL inequality plus Lemma 2.1 plus MSY. Constructor A's own proof (one-step Lemma 1)
is self-contained and correct.

**Propositions 4.1, 4.2 — new as far as we can tell** (elementary).

**Theorem B — new as far as we can tell.** Partial precedents:
* FNRZ Thm 1 and Spektor (local);
* Alfonseca–Kim (bodies of revolution in high dimension: one $I^2$-step lands near the ball, after which FNRZ applies);
* the Saroglou–Zvavitch template; the argument itself is a standard LaSalle invariance argument.

**Theorems C, D and Lemma 6.1 — new as far as we can tell.** The Funk–Hecke/Sobolev smoothing is standard; compare MSY App. A and
Lin §3 for the regularity of solutions.

**§6.4–§6.5 — not found** (and heuristic in part, §2.13).

| item | literature status |
|---|---|
| Lemma 1 (one-step inequality + equality) | KNOWN IN SUBSTANCE / partly known: WWL 2015 Thm 4.2 ($i=0$, index misprint); Lin 2026 (7.3) at $m=n-1$; dual of Schneider's class reduction |
| Theorem A, scalar periodic case | KNOWN IN SUBSTANCE: immediate from Lin 2026 Thm 1.2 ($m=n-1$) + MSY, not stated there |
| Theorem A, GL-twisted case (FNRZ's question) | NEW AS FAR AS WE CAN TELL; a short corollary of Lin 2026 + Lemma 2.1 + MSY |
| Props 4.1, 4.2 | NEW AS FAR AS WE CAN TELL (elementary) |
| Theorem B | NEW AS FAR AS WE CAN TELL (precedents: FNRZ, Alfonseca–Kim, Saroglou–Zvavitch template) |
| Theorems C, D, Lemma 6.1 | NEW AS FAR AS WE CAN TELL |

## 5. Required fixes
* **F1** (Lemma 2.2). Multiply the first error term by $\sup_{|t|<\varepsilon}(1-t^2)^{(n-3)/2}$ (equal to $1$ for $n\ge3$, and to
  $(1-\varepsilon^2)^{-1/2}$ for $n=2$).
* **F2** (Lemma 2.2 extension; Remark 3.1). Replace "computed by Tonelli" by: "both sides are finite measures agreeing on
  $C(S^{n-1}\times S^{n-1})$; by the monotone class theorem the iterated-integral formula for $\mu_1$ (and its image under the
  swap) holds for all bounded Borel $F\ge0$, hence for $F=f\otimes g$".
* **F3** (Remark 3.1). Add: "$\rho_{IK}$ depends only on the a.e.-class of $\rho_K$, since for a null set $N$,
  $\mathcal H^{n-2}(N\cap u^\perp)=0$ for a.e. $u$ (Lemma 2.2 with $f\equiv1$, $g=\mathbf 1_N$); hence the chain of Theorem A
  applies to equalities up to null sets".
* **F4** (none needed for Theorem A, Props 4.1–4.2, Theorems B–D, Lemma 6.1, §6.4, §6.5(a)(b)).
* **F5** (novelty of Lemma 1 and of the monotonicity). In `constructor_A.md` §0 and `NOTE.md` C1, §1, §5, replace "explicit
  statement likely known — literature check pending" and similar by citations:
  * Wei–Wang–Lu, Ann. Polon. Math. 113 (2015), Thm 4.2 at $i=0$, noting the index misprint;
  * Lin, arXiv:2611.23812, Lemma 7.1, (7.3) at $m=n-1$;
  * the dual of Schneider's class reduction $P(K)\ge P(\Pi K)$ (Schneider's book, pp. 570–571; cf. Saroglou–Zvavitch 2016).

  State that the openness blocks' "no monotone functional is known" was already false in the literature.
* **F6** (novelty of Theorem A). In `constructor_A.md` §0 (last paragraph) and `NOTE.md` §3.4, add that the GL-twisted case also
  follows in three lines from Lin's Thm 1.2 at $m=n-1$ plus Lemma 2.1 (GL-invariance of $\beta=\mathcal E_{n-1}^n\cdot$const) plus
  MSY; so Theorem A is new as an explicit statement and answers FNRZ's question modulo MSY, by a short argument. Remove "Not
  covered there: the GL-twisted case (needs GL-invariance)", or qualify it as "not stated there".
* **F7** (§6.5(c)–(d), `NOTE.md` §5 bullet and C10). Retag as [heuristic]; keep the lingering itself as [numerical]. State that
  the hypothesis of (c) is false: the truncation regime $0<\tau<1$, where the exact profile $G(\tau)=F(\tau)/\tau$ differs from
  $\min(\kappa,1/\tau)$ by up to 11.5% ($n=3$), carries 77.5% of $|IZ|$ ($n=3$) for every $r$. Replace the model constants by the
  exact first step $E_1\simeq\frac49(\int_0^\infty G^3)E_0^2\approx0.986E_0^2$ ($n=3$). State that the cylinder/disc family is not
  invariant ($I(B\cup Z)$ is a disc with a bulging rim), and delete or mark as model-only $V^*$, $E^*\approx0.925$,
  $\beta\to3.85$ and "volumes modelled to relative error $o(1)$". Remove "numerically confirmed in §7.2(c)" from `NOTE.md` §5.
* **F8** (§0, §7.2(c)). Replace "at Banach–Mazur distance about 8–33" by "with $D_j$ (an upper bound for $d_{BM}$) between 7.7 and
  33; a lower bound, e.g. $d_{BM}(K_0,B_3)\ge11.1$ from §6.5(b1), was computed only for the initial body". Replace "the model is
  qualitatively right and improves as $r\to0$" by "as $r\to0$, $E_1/E_0^2\to0.986$ (exact leading order), not $32/(3\pi^2)=1.081$;
  the agreement near $r=0.01$–$0.03$ is coincidental".
* **F9** (optional, Theorem B). Remark that the proof is a LaSalle invariance argument, and cite Saroglou–Zvavitch (projection-body
  analogue) and Alfonseca–Kim (bodies of revolution) as related work.

## 6. What was not checked
* MSY Thm 1.1 / Remark 1.4 and FNRZ Thm 1 were taken as stated in the published versions; they were not re-audited.
* Gardner's *Geometric Tomography*, Koldobsky's book and Lutwak's 1993 Handbook chapter were not accessible (§4.1).
* The §7.2 orbit runs of `code_A/` were not rerun beyond the first step of the cylinder runs.
