COORDINATOR STATUS (2026-12-09 07:08 PT): VERIFIED (hostile A + blind A): Lemma 2.1, Theorem A (second-order uniqueness for polynomials), Theorem B (finite-dimensional local uniqueness, K_2 = ±K_1 + x), Corollary C, Theorem 6.2 (partners of bodies of revolution), Prop. 6.1. Not claimed: Prop. 6.4(b), Theorem D. N109 PARTIAL (modest); Lemma U open.
STATUS (2026-12-09, first pass done): note-writer + constructor A (`constructor_A.md`, `code_A/`). Literature status of N109: STILL OPEN
(checked December 2026). No claim audited yet. Ledger entries are unaudited until `AUDIT.md` records a hostile audit and a blind reconstruction,
both VALID. Smallest missing lemma: Lemma U (B12).

# Target bonnesen-klee-uniqueness — do $M_K$ and $P_K$ determine a convex body in odd dimensions? (N109)

Curated by Paata Ivanisvili

Claim tags: [proved] (pointer to a written proof; "unaudited" until AUDIT.md has a hostile audit and a blind reconstruction, both VALID),
[conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim, with locations)
- F. Nazarov, D. Ryabogin, A. Zvavitch (NRZ13), *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*,
  Mathematika 59 (2013), no. 1, 213–221, DOI 10.1112/S0025579312001027, arXiv:1112.3976 (local TeX `data/src/P073/NRZMBall2.tex`), §1, p. 2:
  "In 1929 T. Bonnesen asked whether *every* convex body $K\subset\mathbb R^3$ is uniquely defined by $P_K$ and $M_K$, (see [BF], page 51)."
  Theorem 2: "If $d\ge4$ is even, there exist two essentially different convex bodies of revolution $K_1,K_2\subset\mathbb R^d$ such that
  $A_{K_1}\equiv A_{K_2}$, $M_{K_1}\equiv M_{K_2}$, and $P_{K_1}\equiv P_{K_2}$." "Theorem 2 answers the analogue of the question of Bonnesen in
  even dimensions."
- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin (ANRY23), *Analysis and geometry near the unit ball: proofs, counterexamples, and open
  questions*, in: Harmonic Analysis and Convexity, Adv. Anal. Geom. 9, De Gruyter, Berlin 2023, 445–468, DOI 10.1515/9783110775389-011 (local
  text `data/pdf/P137.txt`; preprint pages). §6, p. 19: "This answers negatively an old question of Bonnesen and Klee in even dimensions. The
  case of odd dimensions still remains open as far as we know." §7, p. 22: "Problem 2. (Bonnesen [BF, page 51]). Do there exist two convex
  bodies $K_1,K_2\subset\mathbb R^3$ such that $M_{K_1}\equiv M_{K_2}$ and $P_{K_1}\equiv P_{K_2}$ but $K_1$ cannot be obtained from $K_2$ by a
  rigid motion?" … "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
- [BF] = T. Bonnesen, W. Fenchel, *Theorie der konvexen Körper* (1934), English transl. BCS Associates 1987, p. 51. Bonnesen's original:
  T. Bonnesen, *Om Minkowskis uligheder for konvekse legemer*, Mat. Tidsskr. B (1926) 74–80 (as cited in GRYZ12).
- R. J. Gardner, *Geometric Tomography*, 2nd ed., Encyclopedia Math. Appl. 58, CUP 2006 (Gar06), Problem 8.9(i) (determination by the
  cross-section body $CK$, $\rho_{CK}=M_K$, and the projection body $\Pi K$, $h_{\Pi K}=P_K$) and 8.9(ii) (Bonnesen's constant problem = N110).
  We did not see the book's text of Problem 8.9; its content is as described in Gardner's update (Gar26: *Corrections and Update*, Version 3.0,
  Sept. 14, 2026, p. 37: "Nazarov, Ryabogin, and Zvavitch provide a strong negative answer to part (i) of this problem when $n\ge4$ is even, by
  constructing non-congruent coaxial bodies of revolution $K$ and $L$ with $\Pi K=\Pi L$, $CK=CL$, and $IK=IL$. Parts (ii) and (iii) appear to
  be open.") and in GRYZ12 (p. 277: "Bonnesen's question (see [3, p. 24] and [7, Problem 8.9(ii)]) is one of the oldest open problems in convex
  geometry"; [3] = Croft–Falconer–Guy, *Unsolved Problems in Geometry*).
- Catalogue: `catalog/papers/P073.md` (P073-Q1), `catalog/papers/P137.md` (P137-Q2, P137-Q9); openness block `catalog/openness/D_convex.md`
  ("P073-Q1 / P137-Q2 / P137-Q9"). Companion target: `targets/bonnesen-constant-sections/` (N110, VERIFIED partial results, used below).

## 2. Definitions and precise statement
Convex body = compact convex set with interior points. For $u\in S^{d-1}$: $A_K(u,t)=\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$, $M_K(u)=\max_tA_K(u,t)$
(maximal section, "inner section function"), $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$ (projection, "brightness function"), $A_K(u)=A_K(u,0)$.
$M_K,P_K$ are even, translation invariant, $M_{-K}=M_K$, $P_{-K}=P_K$, and $M_{gK}=M_K\circ g^{-1}$, $P_{gK}=P_K\circ g^{-1}$ for $g\in O(d)$.
So the natural conclusion is "$K_2=gK_1+a$ with $g\in O(d)$"; since the pair $(M,P)$ never distinguishes $K$ from $-K+a$, the strongest
possible local conclusion is **$K_2=\pm K_1+a$** (see §4, remark on symmetries).

- **(U)** Let $d\ge3$ be odd (main case $d=3$). If convex bodies $K_1,K_2\subset\mathbb R^d$ satisfy $M_{K_1}\equiv M_{K_2}$ and
  $P_{K_1}\equiv P_{K_2}$ on $S^{d-1}$, is $K_2$ an isometric image of $K_1$? Stronger version (odd-dimensional analogue of NRZ13 Thm 2): is
  there a non-congruent pair with in addition $A_{K_1}\equiv A_{K_2}$ (for some choice of origins)?
- **(U-loc)** The same for $K_1,K_2$ close to the unit ball $B$ (open per ANRY23 §7); natural norms: $\|h_{K_i}-1\|_{C^m}\le\varepsilon$.
- Notation on $S^2$ (as in N110): $h_K=1+f$; $C_u=S^2\cap u^\perp$; $\partial_uf(\theta)=\langle\nabla f(\theta),u\rangle$ for $\theta\in C_u$;
  $Rf(u)=\int_{C_u}f$; $T(f)(u)=\int_{C_u}(\partial_\tau f)^2$; $H_k$ = spherical harmonics of degree $k$; $f=f_e+f_o$ even/odd parts;
  $B(\varphi,\chi)(u)=\int_{C_u}\partial_u\varphi\,\partial_u\chi-\frac1{2\pi}\int_{C_u}\partial_u\varphi\int_{C_u}\partial_u\chi$, $V_\varphi=B(\varphi,\varphi)$;
  $\beta_{k,l}=2\pi kl\,[P_{k+l-2}(0)-P_{k-1}(0)P_{l-1}(0)]$ (N110, (B3)).

## 3. Known results (exact hypotheses, citations)
- **K1 (origin-symmetric bodies).** Each of $P_K$ (Aleksandrov's projection theorem, Gar06 Thm 3.3.6) and $A_K$ (Funk's section theorem,
  Gar06 Cor. 7.2.7) determines an origin-symmetric convex body among origin-symmetric ones; for such $K$, $M_K=A_K$ (Brunn). (NRZ13 §1.)
  Without symmetry both fail separately: $P_K$ determines only the even part of $S_K$ ($P_K=C[S_K]$, $\ker C$ = odd measures, Gar06 Thm C.2.4).
- **K2 ($d=2$).** $CK=\Pi K$ in the plane (Makai–Martini; Gar06 Thm 8.3.5, as cited in GRYZ12), so $M_K\equiv P_K$; all bodies of constant width
  $w$ have $M_K\equiv P_K\equiv w$: non-congruent pairs (disc / Reuleaux triangle). (NRZ13 §1; BF.)
- **K3 (even $d\ge4$).** NRZ13 Thm 2 (quoted above): coaxial bodies of revolution near the ball with equal $A,M,P$; exposition ANRY23 §6. Mechanism:
  $f_\pm=f_o\pm\varepsilon(\varphi(\xi)-\varphi(-\xi))+\varepsilon\psi$; the unordered pairs $\{h(u),h(-u)\}$ and $\{\rho(u),\rho(-u)\}$ coincide, which gives
  $P_{K_1}=P_{K_2}$ (Goodey–Schneider–Weil, Bull. LMS 29 (1997) 82–88) and $A_{K_1}=A_{K_2}$; for $M$ the section volume of a body of revolution is
  $v_{d-2}\sqrt{1+s^2}\int(f^2-L^2)^{(d-2)/2}$ (NRZ13 Lemma 1, (3)), and for even $d$ the exponent $p=(d-2)/2$ is an integer, so finitely many
  moments $\int f_\pm^{2j}\xi^l$ ($j\le p$, $l\le2(p-j)$) must match; the moment map is odd in $\varphi$ and Borsuk–Ulam gives $\varphi\ne0$ (NRZ13 Lemma 3).
- **K4 (why $d$ odd matters).** For odd $d$ the exponent $(d-2)/2$ is a half-integer: the section volume is not a polynomial in the slope and offset,
  infinitely many moment conditions would have to match, and the finite-dimensional Borsuk–Ulam step has no analogue. (The catalogue remark
  "an even number of free moment parameters" in `problem.tex` is an imprecise paraphrase of this.) The pair-swapping construction itself
  works in every dimension for $A$ and $P$: Ryabogin–Yaskin, Proc. AMS 141 (2013) 2869–2874, arXiv:1201.0544, Cor. 2.3 ("There are noncongruent
  convex bodies $K$ and $L$ in $\mathbb R^n$ such that $\mathrm{vol}_{n-1}(K|\xi^\perp)=\mathrm{vol}_{n-1}(L|\xi^\perp)$ and
  $\mathrm{vol}_{n-1}(K\cap\xi^\perp)=\mathrm{vol}_{n-1}(L\cap\xi^\perp)$"), building on Gardner–Volčič (Adv. Math. 108 (1994)) and GSW. So in $d=3$ only
  $M$ resists. Constructor A adds a second, structural reason specific to $d=3$ (ledger B10): matching $(M,P)$ of a body of revolution forces
  revolution in $d\ge4$ but leaves a "horizontal constant-width" freedom in $d=3$.
- **K5 (Klee's problems, $M_K$ alone).** Gardner–Ryabogin–Yaskin–Zvavitch (GRYZ12), J. Differential Geom. 91 (2012) 261–279: "two infinitely smooth
  convex bodies of revolution about the $x_n$-axis in $\mathbb R^n$, $n\ge3$, one origin symmetric and the other not centrally symmetric, with
  the same inner section function. Moreover, the pair of bodies can be arbitrarily close to the unit ball." (Gar06 Problem 8.8(i).)
  NRZ13 Thm 1 ($d=4$) and NRZ14 (J. Amer. Math. Soc. 27 (2014) 43–68, all $d\ge3$): non-ball (asymmetric) bodies of revolution with $M_K$ constant.
  So $M_K$ alone does not determine $K$, even near the ball; neither does $P_K$ alone (K1).
- **K6 (constant case, N110).** Bonnesen's constant problem ($M_K,P_K$ constant ⟹ ball?) is open (Gar06 Problem 8.9(ii); RYZ12 Question 10). The
  equal-constant case is known (Nazarov, via RYZ12). Verified in our companion target N110 (`targets/bonnesen-constant-sections/AUDIT.md`):
  mirror hyperplane ⟹ $M_K(u_0)=P_K(u_0)$ (Thm 2); defect $P_K-M_K=\frac12V_f+O(\|f\|^3_{C^2})$ with absolute constant (Prop. 4.4 / blind R3);
  $V_\varphi\equiv0\iff\varphi\in H_0\oplus H_1$ for $\varphi\in C^1$ (Lemma 4.6); (B1)–(B5) and polynomial rigidity (Thm 5.1); finite-dimensional
  local theorem (Thm 6.1). We use these with citations.
- **K7 (related uniqueness results).** Stephen, J. Math. Anal. Appl. 2016 (convex intersection body does not determine $K$); Ryabogin–Yaskin 2013
  Thm 2.4 (non-congruent bodies with equal intrinsic volumes of all sections). None treats $(M_K,P_K)$ in odd dimensions.
- **K8 (citing works checked, OpenAlex, 2026-12-09).** NRZ13 (8 citing works), ANRY23 (2), GRYZ12 (14): no result on (U) in odd dimensions.
  Closest: arXiv:2608.29505 (2026, simultaneous section/projection *comparisons*), arXiv:2605.00299 (2026, constant non-central sections).

## 4. Case split
(a) $d=2$: false (K2). (b) Even $d\ge4$: false (K3). (c) $d$ odd, $K_1$ origin-symmetric: open globally; near the ball at second order $K_2$ must
be symmetric too (ledger B9, from N110 Lemma 4.6). (d) $d$ odd, $K_1$ with a mirror hyperplane: $K_2$ has a planar "equator" orthogonal to
the mirror normal (B8). (e) $K_1$ a body of revolution: $K_2$ is a body of revolution if $d\ge4$, and in $d=3$ up to an explicit
"horizontal constant-width" freedom (B10); within bodies of revolution the problem is one-dimensional, open. (f) Near the ball, $d=3$:
first order sees only even parts; second order is the exact equation $V_{\varphi_2}=V_{\varphi_1}$ for the odd parts (no constants); solved for
spherical polynomials (B3); finite-dimensional local uniqueness (B5); general smooth bodies need Lemma U (B12). (g) General bodies far from the
ball in $d=3$: open. (h) The stronger version with $A$ as well: open in odd $d$; not attacked.

*Remark on symmetries.* If $K_2=gK_1+a$ with $g\in O(3)$ and $(M,P)$ agree, then $g$ preserves $(M_{K_1},P_{K_1})$. Near the ball at second
order the symmetry group of $(M_K,P_K)$ is $\{\pm I\}\cdot\mathrm{Sym}(K)$ (from B3), so "$K_2=\pm K_1+a$" is the right local conclusion.

## 5. Forbidden / false routes
- NRZ13 moment matching with bodies of revolution in $d=3$: the half-integer exponent (K4). Within bodies of revolution, matching a body of
  revolution forces the partner to be "revolution + horizontal constant width" (B10), so the "ears and cap" picture would have to be redone
  with a genuinely non-polynomial (infinite-moment) matching.
- Pair swapping (GV/GSW/RY) gives equal $A$ and $P$ in every dimension but says nothing about $M$.
- First-order perturbation theory at the ball: $P$ sees $f_e$ (cosine/Funk transform), $M$ sees the same; both are blind to $f_o$.
- Treating the second-order equation "modulo constants": for the uniqueness problem it is the exact equation $V_{\varphi_1}=V_{\varphi_2}$.
- Hoping that symmetric or localized first-order odd parts give non-uniqueness: if $\varphi_1$ is odd and $V_{\varphi_1}\equiv0$ (e.g. $K_1$
  symmetric to first order) then $\varphi_2\in H_1$ (N110 Lemma 4.6).
- Unique factorization of binary forms is not needed: polarization $V_\varphi-V_\psi=B(\varphi-\psi,\varphi+\psi)$ reduces second-order uniqueness
  to "no zero divisors", i.e. to the integral-domain property of $\mathbb C[x_1,x_2,x_3]/(x_1^2+x_2^2+x_3^2)$.

## 6. Claims ledger (constructor A, first pass; proofs in `constructor_A.md`; all unaudited)
Notation: $\mathcal P_L=\bigoplus_{k\le L}H_k$, $\mathcal O_L=\bigoplus_{3\le k\le L\text{ odd}}H_k$. Novelty: N = new as far as we can tell, K = known.

| # | Claim | Tag | Where | Novelty |
|---|---|---|---|---|
| B1 | For odd $k=2a+1,l=2b+1$: $\beta_{k,l}=2\pi kl(-1)^{a+b}4^{-a-b}[\binom{2a+2b}{a+b}-\binom{2a}a\binom{2b}b]$; $\ne0$ iff $k,l\ge3$; sign $(-1)^{(k+l-2)/2}$ | [proved]; exact check $k,l\le41$ | §2 | N (elementary) |
| B2 | $\iota(\Phi)(s,t)=\Phi(s^2-t^2,i(s^2+t^2),2st)$: $H_L^{\mathbb C}\cong\mathrm{Bin}_{2L}$, $\iota(\mathrm{proj}_{k+l}(\Phi\Psi))=\iota\Phi\,\iota\Psi$, reality $F(-\bar t,\bar s)=(-1)^L\bar F$ | [proved]; exact check | §3.3 | K (Majorana) |
| B3 | Theorem A: odd spherical polynomials with $V_\varphi\equiv V_\psi$ ⟹ $\psi=\pm\varphi$ mod $H_1$ (no zero divisors of $B$; descending induction needs only B1) | [proved] | §3.2, Cor. 3.4 | N |
| B4 | Second-order system for pairs: $\varphi_{1,e}=\varphi_{2,e}$ and $V_{\varphi_{1,o}}\equiv V_{\varphi_{2,o}}$ | [proved] | Prop. 3.1 | routine |
| B5 | Theorem B: $h_{K_i}-1\in\mathcal P_L$, $\|h_{K_i}-1\|_{L^2}<\varepsilon_L$, equal $M,P$ ⟹ $K_2=\pm K_1+x$ | [proved] | §4 | N |
| B6 | Corollary C: real-analytic families in $\mathcal P_L$ ⟹ one fixed sign | [proved] | §4 | N |
| B7 | Theorem D: all-order formal uniqueness of smooth families | [conditional on Lemma R] (polynomial Taylor coefficients); [conditional on Lemmas R, U] in general | §5 | N |
| B8 | $K_1$ has a mirror with normal $u_0$ ⟹ any partner $K_2$ has $M_{K_2}(u_0)=P_{K_2}(u_0)$ and a planar equator $\perp u_0$ | [proved] | Prop. 6.1 | N (from N110) |
| B9 | $\int_{S^2}V_\varphi=\sum\lambda_k\|\varphi_k\|^2$, $\lambda_k=\pi k(k+1)-2\pi k^2P_{k-1}(0)^2\ge\frac58\pi k(k+1)$ ($k\ge2$); symmetric $K_1$ ⟹ at second order the partner is symmetric | [proved]; numerical check | Prop. 6.5 | N |
| B10 | $K_1$ of revolution: $d\ge4$ ⟹ $K_2$ of revolution; $d=3$ ⟹ $h_{K_2}$ = zonal + odd 1-homogeneous $q(x_h)$, top/bottom faces of constant width; revolution iff $q$ linear (e.g. $K_2$ strictly convex) | [proved] | Thm 6.2 | N |
| B11 | Zonal odd $\varphi$, $C^1$ odd $\psi$, $V_\psi\equiv V_\varphi$ ⟹ $\psi$ zonal mod $H_1$; ⟹ $\psi=\pm\varphi$ mod $H_1$ if analytic near the equator | [proved] | Prop. 6.4 | N |
| B12 | Lemma U: smooth odd $a,b$, $B(a,b)\equiv0$ ⟹ $a\in H_1$ or $b\in H_1$ (= second-order uniqueness in $C^\infty$); also Lemma U′ (one polynomial factor) | [open] | §5, §7 | — |
| B13 | Near zero divisors: $\|B(a,b)\|_{L^2}=2.9\cdot10^{-6}$ for $a,b\in\mathcal O_{17}$, $\|\nabla a\|=\|\nabla b\|=1$, $\|V_a\|,\|V_b\|\approx1$; $\kappa_L$ decays fast | [numerical] | §7.1 | — |
| B14 | No coercive bound for $B$; $b\mapsto B(a,b)$ never elliptic (heuristic symbol $|\xi|^{1/2}(\partial_ua-m_u)$); zonal disjoint-support zero divisors impossible | [failed] / [heuristic] / [proved] | §7.2–7.3 | — |
| B15 | Remark 6.3: $K_Z+D_0$ vs $K_Z+D$ ($D$ horizontal of constant width) agree for all horizontal $u$, differ otherwise if $K_Z$ is symmetric; a $d=3$-only route | [proved] / [open] | §6.2 | N |

Next steps (priority): (1) decide whether the near zero divisors of B13 converge (after alignment by rotations) to an exact smooth zero divisor;
if so, try to continue the second-order non-uniqueness to all orders (the odd second-order terms are free, Prop. 3.1(iii)). (2) Otherwise attack
Lemma U′ as a global injectivity question for the non-elliptic operator $b\mapsto B(a,b)$. (3) Lemma R (smoothness of $P_K-M_K$ in $C^m$).
(4) The one-variable $d=3$ route of Remark 6.3.
