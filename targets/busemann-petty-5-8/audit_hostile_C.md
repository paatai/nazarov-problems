# Hostile audit C (third pass) — `constructor_C.md` (crossing lemma, Theorem C1 and consequences)

Curated by Paata Ivanisvili

Date: 2026-12-10, 09:42–10:20 UTC. Role: hostile auditor (`targets/ROLES.md`). No git writes; nothing edited outside this file
and `code_hostile_C/`. `blind_reconstruction_C.md`, `blind_statements_C.md` and `code_blind_C/` were not read.

Files audited (md5):
- `constructor_C.md` 9e42653e5ec472d2c628d9be8f7613eb (414 lines)
- `constructor_B.md` 37ccde3defcd05c975cd1e2879c9eec7 (cited results: (0.1), L2.0, P1.2, P2.1, C3.3, R3.4, R3.5, T4.1)
- `paper/busemann-petty-5/main.tex` d532c4f5f21ad5882051fa22880051ee (Paper 95 version 2)
- `AUDIT.md` 5def37b09dfab9d8a2df8703a47cef4a, `NOTE.md` aca658b2ba22b66e8c736cb726dce25c
- `code_C/`: bp6.py b7c7abbd…, bp6conv.py 59339fed…, continuation_mu1.py 15a9160b…, refine_check.py e3f25ba5…, search_conv.py 5c3d316b…,
  polish_best.py c2d9dfa5…, test_signchanges.py e28c9635…, test_rolle.py 9e2d2563…, test_endtoend.py 09c1c4f2…, test_bp6.py 1ebf6f50…,
  test_bp6conv.py 2605f333…
- Auditor's code and outputs: `code_hostile_C/` (md5s in §8).

---

## 0. Overall verdict

**VALID WITH FIXES. Every fix is MINOR or TRIVIAL. There is no fatal, serious or moderate finding.**

- **Theorem C1 is correct as stated, with no hidden smoothness.** For even $n=2k+2\ge4$, a (BP5) body of revolution with
  $R=Z=1$ and $S^-_Q(\rho-1)<\infty$ is $B^n$. The proof uses exactly three inputs:
  - the integral identity (0.1), which holds for every origin-symmetric convex body of revolution solving (BP5) (B (0.1),
    Paper 95 Lemma 3.1; verified in pass 2);
  - continuity of $\rho$;
  - convexity, through Lemma 1.1 and only in the direction $S^-(\rho_M-\rho_N)\le S^-(h_M-h_N)$ (§2.1, remark R1).
- **Lemma 1.1 (crossing lemma) is correct**, including the infinite case, tangencies, shared vertices and coinciding arcs. Its
  only defect is a loose citation for the monotonicity of the support-point map (F1). Exact rational tests found 0 mismatches,
  on 11 488 pairs of polygons (4 500 of them doubly symmetric, for the quadrant version) and on 4 500 doubly symmetric polygons
  against the unit disc.
- **Corollaries 4.1–4.3 follow.** In particular Cor. 4.2: every (BP5) body of revolution in an even dimension $n\ge4$ whose
  meridian support function (in the normal angle) or radial function is real-analytic on $[0,\pi/2]$ is an ellipsoid.
  - This makes B's T4.1(c) unconditional.
  - It removes the moment condition from Paper 95 v2 Theorem E(c) and from its Theorem `thm:analytic`(b) (main.tex l. 160 and
    613–619; see also the comment at l. 627).
  - It reproves Paper 95 Thm C(d) for $n=4$.
- **Props. 4.4–4.5, Remark 4.6, §5 and §8 are correct.** One summary sentence claims slightly more than Prop. 4.4 proves (F2);
  the extra claim is true, and a proof is supplied below.
- **Numerics: every rerun reproduces the stored output.** The five test scripts reproduce byte for byte; the continuation,
  refinement, random starts and polish reproduce to every printed digit. Minor bookkeeping issues: F4–F6.
- **Problem N112 remains OPEN.** C1 does not cover (BP5) bodies of revolution in even dimensions that cross their ellipsoid
  infinitely often, odd dimensions, or bodies that are not of revolution.

## 1. Per-claim verdicts

| # | claim (`constructor_C.md`) | verdict | severity | fix |
|---|---|---|---|---|
| L1.1 | crossing lemma $S^-_{\rm cyc}(h_M-h_N)=S^-_{\rm cyc}(\rho_M-\rho_N)$ | VALID WITH FIXES | MINOR (citation) | F1 |
| L1.2 | quadrant version against the unit disc | VALID | — | optional F8 |
| L2.1 | $J_k=\beta_ks^{2k-1}(u-1)$, $J_k(0)=J_k(1)=0$, sign correspondences, regularity | VALID | — | — |
| L2.2 | Rolle step (i), (ii) | VALID | — | — |
| C1 | finitely many crossings ⟹ $K=B^n$ ($R=Z=1$), even $n\ge4$, no smoothness | VALID | — | — |
| C4.1 | unnormalized form (crossings of $\partial E_{R,Z}$) | VALID | — | — |
| C4.2 | analytic $h$ or $\rho$ on $[0,\pi/2]$ ⟹ ellipsoid, every even $n$ | VALID | — | — |
| C4.3 | M₆ (and (3.1)) under finiteness | VALID | — | — |
| P4.4 | $r_e\ne1$ ⟹ definite signs at both ends | VALID as stated; Summary item 3 claims more than (a)–(c) | MINOR | F2 |
| P4.5 | interior accumulation: $h-1=o(\lvert\alpha-\alpha^*\rvert^k)$; reflected accumulation of $\rho-1$ | VALID | TRIVIAL (wording) | F3 |
| R4.6 | ℝ⁴ and C^∞ | VALID | — | — |
| §5 | odd $n$ [failed]; first route [proved modulo Karlin]; other negative bullets | VALID as reported | — | optional F7 |
| §6 | numerics | VALID WITH FIXES | TRIVIAL | F4, F5, F6 |
| §7 | ledger | VALID WITH FIXES | TRIVIAL | follow F2 |
| §8 | Lemma N₆ ⟹ M₆; analyticity on the open arc suffices | VALID | — | — |

## 2. Detailed audit

### 2.1 Lemma 1.1 (crossing lemma) — VALID WITH FIXES (MINOR)

**Step 1, line by line.**
1. $h_L=\max(h_M,h_N)$ for $L=\mathrm{conv}(M\cup N)$, and $0\in\mathrm{int}\,L$. ✓
2. If $S^-_{\rm cyc}(h_M-h_N)\ge2q$, choose one point in each of the $2q$ maximal runs of a witness set. This gives strictly
   counterclockwise $u_1,\dots,u_{2q}$ with alternating signs. ✓
3. For odd $j$, $h_L(u_j)=h_M(u_j)$, so a support point $x_j$ of $M$ at $u_j$ lies on $\partial L$ and $u_j\in N(L,x_j)$. The
   same holds for even $j$ with $N$. ✓
4. For odd $j$, $x_j\notin N$ (strict inequality). Next, $\rho_M(\theta_j)=|x_j|$: here $x_j\in\partial M$ and the boundary
   point on each ray is unique. Then $\rho_N(\theta_j)<|x_j|$, because $N$ is closed and star-shaped, so
   $\rho_N(\theta_j)\ge|x_j|$ would put $x_j$ in $N$. ✓
5. $\rho_M-\rho_N$ has opposite signs at $\theta_j$ and $\theta_{j+1}$, so $x_j\ne x_{j+1}$, including $x_{2q}\ne x_1$ and the case
   $q=1$. ✓
6. Monotonicity of the support-point map (the normal turns monotonically, with total turn $2\pi$). The statement is correct; the
   citation is not precise (F1).
7. Lifts satisfy $\tilde\theta_1\le\dots\le\tilde\theta_{2q}\le\tilde\theta_1+2\pi$. With step 5 all these inequalities are
   strict, so the $\theta_j$ are strictly cyclically ordered and $\rho_M-\rho_N$ alternates on them: $S^-_{\rm cyc}\ge2q$. The
   case $S^-=\infty$ follows by letting $q\to\infty$. ✓

*Additional fact (auditor).* For $q\ge2$ all $x_j$ are pairwise distinct, not only consecutive ones.
- If $x_i=x_j$ with $i\ne j$, then $i,j$ have the same parity by step 4; say both are odd.
- The normal cone $N(L,x_i)$ is a closed arc of length $<\pi$ containing $u_i$ and $u_j$. It therefore contains one of the two
  arcs between them, and each of these arcs contains some $u_l$ with $l$ even.
- Then $h_N(u_l)=h_L(u_l)=\langle x_i,u_l\rangle\le h_M(u_l)<h_N(u_l)$, a contradiction.

This is verified exactly in test E2 below, and it is used in the replacement argument of F1.

**Step 2 (polarity).**
- $M^\circ$ is a convex body with $0\in\mathrm{int}\,M^\circ$, $\rho_{M^\circ}=1/h_M$ (Schneider (1.52)), and
  $h_{M^\circ}=1/\rho_{M^{\circ\circ}}=1/\rho_M$, because $M^{\circ\circ}=M$ for a convex body $M$ with $0\in M$. ✓
- Step 1 for the pair $(N^\circ,M^\circ)$ reads $S^-(h_{N^\circ}-h_{M^\circ})\le S^-(\rho_{N^\circ}-\rho_{M^\circ})$.
  - On the left, $h_{N^\circ}-h_{M^\circ}=1/\rho_N-1/\rho_M$ has the sign of $\rho_M-\rho_N$.
  - On the right, $\rho_{N^\circ}-\rho_{M^\circ}=1/h_N-1/h_M$ has the sign of $h_M-h_N$.
  - Hence $S^-(\rho_M-\rho_N)\le S^-(h_M-h_N)$. ✓

**Remark R1 (where convexity enters; no fix needed).** Step 1 holds verbatim for star bodies $M,N$ (with $h_M:=h_{\mathrm{conv}M}$).
A maximizer $x_j$ of $\langle\cdot,u_j\rangle$ on $M$ is the outermost point of $M$ on its ray, because $\langle x_j,u_j\rangle>0$.
Step 2 fails for star bodies, since $h_{M^\circ}=1/\rho_{\mathrm{conv}M}\ne1/\rho_M$.
- Example: a disc of radius $\frac{11}{10}$ with a thin notch reaching radius $\frac9{10}$ has $S^-(h-1)=0$ but
  $S^-_{\rm cyc}(\rho-1)=2$.
- Theorem C1 uses exactly the Step-2 direction $S^-(\rho-1)\le S^-(h-1)$.
- This is consistent with Remark (c) after C1 and with the non-convex least-squares minimizers of §6.2, which have
  $S^-(\rho-1)>S^-(h-1)$.

**Counterexample hunt.** Everything was done in exact rational arithmetic (`code_hostile_C/exact_crossing.py`). For
polygons, on each cone of the common breakpoint fan, $h_M-h_N$ and $\rho_M-\rho_N$ have the sign of a linear form. So the
counts are exact, including at tangencies and zeros.

| test | pairs | result | histogram of $S^-_{\rm cyc}$ (or $S^-_Q$) |
|---|---|---|---|
| E1, random lattice polygons (many coincidences) | 4000 | 0 mismatches | {0:723, 2:1977, 4:1182, 6:116, 8:2} |
| E1′, structured degenerate pairs (shared vertices or edges, added or removed vertex, affine image, translate, rotation, identical) | 1488 | 0 mismatches, 0 Step-1 failures | — |
| E1b, near-circular polygons (6–25 vertices) | 1500 | 0 mismatches, 0 Step-1 failures | max 14 |
| E2, the Step-1 mechanism itself (items below) | 3277 pairs with a nonempty witness set | 0 failures | — |
| E3, doubly symmetric pairs, quadrant | 3000 | 0 mismatches; $S^-_{\rm cyc}=4S^-_Q$ always | $S^-_Q$: {0:2296, 1:614, 2:90} |
| E3b, near-circular doubly symmetric pairs | 1500 | 0 mismatches; $S^-_{\rm cyc}=4S^-_Q$ always | max 5 |
| hand cases | 5 | square vs rotated square 8=8; square vs diamond touching at vertices 0=0; squares sharing two edges 0=0; vertex on edge 0=0; triangle vs −triangle 6=6 | — |

E2 checks four things for every witness set: $x_j\notin$ the other body; the predicted sign of $\rho_M-\rho_N$ at
$\theta_j$; all $x_j$ pairwise distinct; and strict cyclic order of the $\theta_j$.

**F1 (MINOR, citation).** Schneider Thm 1.7.4 is the identity $\partial h_L=F(L,\cdot)$ (subdifferential of the support function
equals the support set). The cyclic monotonicity of the support-point map in the plane is a consequence, but it is not what
that theorem states. Replace the sentence "Equivalently, the curvature measure … Thm 1.7.4" by a reference to a precise planar
statement, or by this argument.
> The $x_j$ are pairwise distinct (the additional fact above). Put $P=\mathrm{conv}\{x_1,\dots,x_{2q}\}\subset L$. Since
> $\langle x_j,u_j\rangle=h_L(u_j)\ge h_P(u_j)$, each $x_j\in\partial P$ with $u_j\in N(P,x_j)$. Points of the closed convex
> curve $\partial L$ occur along it, i.e. in polar angle about $0\in\mathrm{int}\,L$, in the same cyclic order as along the
> boundary of their convex hull $P$. Along the boundary of a convex polygon the normal cones of successive boundary points are
> successive arcs with the same orientation. Hence the $\theta_j$ are in the strict counterclockwise order of the $u_j$.
> ($P$ has interior points when $q\ge2$: relative-interior points of a segment of $\partial L$ share one normal, so at most
> three of the $x_j$ lie on one segment.)

### 2.2 Lemma 1.2 (quadrant version) — VALID

- ($\ge$) Mirror images of a witness set in $Q$ give equal values on both sides of each axis, so no change is created there. ✓
- ($\le$) Pass to the reflection orbit, which does not decrease the count. An axis point with nonzero value is replaced by
  $a\pm\varepsilon$. In the symmetric set no change occurs across an axis, so the count is $4\times$ the count in $Q$. ✓
- With $N=B^2$, $h_N=\rho_N=1$, and Lemma 1.1 gives the claim.
- The argument never uses that $N$ is a disc; any doubly symmetric convex $N$ with $0$ in its interior works (exact tests E3,
  E3b).
- *Exact test against the disc* (`code_hostile_C/exact_disc.py`). $M$ is a doubly symmetric rational polygon with $R=Z=1$. On
  each fan cone, $h_M-1$ and $\rho_M-1$ have the sign of a rational quadratic in the cone parameter. Simple roots, double roots
  (tangencies) and roots at breakpoints are all resolved exactly.

  | family | polygons | mismatches | histogram of $S^-_Q(h-1)$ |
  |---|---|---|---|
  | D1, vertices inside, on or outside the circle (on-circle points from Pythagorean triples) | 1500 | 0 | {0:515, 2:856, 4:128, 6:1} |
  | D2, edges tangent to the circle at rational points | 1500 | 0 | {1:18, 2:1050, 3:5, 4:403, 6:24} |
  | D3, near-circular | 1500 | 0 | {0:16, 1:8, 2:525, 3:15, 4:723, 5:4, 6:204, 8:5} |

  - Validation against floating-point sampling at 20 000 directions: 150 of 150 polygons agree, for both $h$ and $\rho$.
  - Hand cases: unit square 0/0; diamond 0/0; inscribed polygon with vertices on the circle (touching zeros) 0/0; one vertex
    out and one in 2/2.

### 2.3 Lemma 2.1 — VALID

- **(a)**
  - Ball identity: $\int_0^s(s^2-z^2)^{k-1}dz=s^{2k-1}\int_0^1(1-w^2)^{k-1}dw=\beta_ks^{2k-1}$, with
    $\beta_k=\int_0^{\pi/2}\cos^{2k-1}=\frac{(2k-2)!!}{(2k-1)!!}$. ✓
  - With $R=Z=1$, $C'=\beta_kR^{n-1}Z=\beta_k$, so $J_k=\beta_ks^{2k-1}(1/H-1)$. ✓
  - $J_k(0)=0$. $J_k(1)=\beta_k(1/R-1)=0$, because $H(1)=h(\frac\pi2)=R$ is the support value at the equatorial normal. ✓
- **(b)** Signs and orientation.
  - $\mathrm{sign}\,J_k=\mathrm{sign}(1-H)$ and $s=\sin\alpha$ is increasing.
  - $\mathrm{sign}\,f=\mathrm{sign}(\rho^{n-1}-1)=\mathrm{sign}(\rho-1)$ and $z=\cos\psi$ is decreasing.
  - $S^-$ ignores a global sign and monotone reparametrization. ✓
  - "Same unit disc": $Z=1$ enters through $C'$. With $Z\ne1$ the support side would compare $h$ with the constant $Z$ while the
    radial side compares $\rho$ with $1$, and Lemma 1.2 would not apply. Remark (b) after C1 states this correctly. ✓
- **(c)** Regularity.
  - $J_j=\sum_i\binom{j-1}{i}(-1)^is^{2(j-1-i)}\int_0^sfz^{2i}$. The boundary terms cancel, since $(s^2-z^2)^{j-1}=0$ at $z=s$
    for $j\ge2$.
  - $\binom{j-1}{i}(j-1-i)=(j-1)\binom{j-2}{i}$ gives $J_j'=2s(j-1)J_{j-1}$. ✓
  - In $t=s^2$, $J_j$ is in fact $C^1[0,1]$.
  - $f\in C[0,1]$ because $\rho$ is continuous and positive. No positivity of $g$ is used. ✓
- *Exact check.* `code_hostile_C/exact_rolle.py` verifies $J_j'=2s(j-1)J_{j-1}$ as polynomial identities for $k\le4$ (0 failures).

### 2.4 Lemma 2.2 (Rolle step) — VALID

- The mean value theorem applies on each $[0,t_1]$, $[t_i,t_{i+1}]$ and $[t_{m+1},1]$, since $\varphi\in C[0,1]\cap C^1(0,1)$.
- The sign assignments are right: $\varphi(0)=0$ for the first interval, and $\varphi(1)=0$ for the last interval in (ii).
- The resulting $m+1$ (or $m+2$) alternating values give $m$ (or $m+1$) sign changes. ✓
- $m=0$ is covered; $\varphi\not\equiv0$ is needed only to pick $t_1$ when $m=0$. ✓
- *Exact check* (`exact_rolle.py`): for random rational polynomials $f$ with $J_k(1)=0$, $k=1,\dots,4$, the inequality and
  every link of the chain were tested.
  - 1434 cases with $J_k\not\equiv0$, in three families: random coefficients; 1–9 prescribed roots; roots clustered near 1.
  - $S^-_{(0,1)}$ was computed exactly from square-free factorizations and exact real-root counts.
  - Result: 0 violations of $S^-(f)\ge S^-(J_k)+1$ and 0 violations of the intermediate links.
  - Equality $S^-(f)=S^-(J_k)+1$ held in 1241 of the 1434 cases. The argument therefore has no slack, and the single extra sign
    change comes from $J_k(1)=0$, i.e. from $R=1$. This is consistent with §5, "Comparison with other ellipsoids".

### 2.5 Theorem C1 — VALID

- **$J_k\not\equiv0$ when $K\ne B^n$.** If $J_k\equiv0$, then $H\equiv1$ on $(0,1)$. So $h\equiv1$ on $Q$, hence on $S^1$ by
  symmetry and continuity. Since $h_K=h_M$ on the meridian plane and $K$ is rotation invariant, $h_K\equiv1$ and $K=B^n$. ✓
- **The chain, $k\ge2$.** In the variable $t$:
  - $J_k(0)=J_k(1)=0$, so Lemma 2.2(ii) gives $S^-(J_{k-1})=S^-(dJ_k/dt)\ge m+1$.
  - For $j=k-1,\dots,2$: $J_j(0)=0$, and $J_j\not\equiv0$ since it has a sign change. Lemma 2.2(i) gives
    $S^-(J_{j-1})\ge m+1$.
  - Finally Lemma 2.2(i) in $s$, with $J_1\in C^1[0,1]$, $J_1(0)=0$ and $J_1'=f$, gives $S^-(f)\ge m+1$. ✓
- **The chain, $k=1$.** Lemma 2.2(ii) applies to $J_1$ in $s$ directly. ✓
- **$m=0$.** Not excluded, and also contradictory: Rolle (ii) still produces one sign change. ✓
- **Contradiction.** $S^-(f)=S^-_Q(\rho-1)=m$. ✓
- **No hidden assumptions.** Used: (0.1); $GL(n)$-invariance (Remark 3.5 of B), so $TK$ is again an origin-symmetric convex body
  of revolution solving (BP5); continuity of $\rho$; Lemma 1.2. Not used: strict convexity, $C^k$ regularity, analyticity,
  positivity of curvature.
- **Edge cases and consistency.**
  - $n=2$ ($k=0$) is excluded. There Radon curves are non-elliptic solutions, and indeed there is no Rolle gain.
  - $n=4$: consistent with Paper 95 Thm C.
  - Consistent with ANRY21 (near the ball, all $n\ge3$).
  - Consistent with B's T3.2: the $(k-1)$-parameter families of formal jets at the two ends are formal objects. C1 shows that
    none is realized by a body with finitely many crossings, and this does not contradict T3.2.

### 2.6 Corollary 4.1 — VALID

- $T=\mathrm{diag}(R^{-1},Z^{-1})$ on the meridian plane maps $E_{R,Z}$ to $B^2$.
- Radial side: $\rho_{TK}(Tv/|Tv|)=|Tv|\rho_K(v)$ and $\rho_{TE}\equiv1$, so $\rho_{TK}-1$ at $Tv/|Tv|$ has the sign of
  $(\rho_K-\rho_E)(v)$.
- Support side: with $T=T^{\mathsf T}$, $h_{TK}(v)-1=h_K(Tv)-h_E(Tv)=|Tv|\,(h_K-h_E)(Tv/|Tv|)$.
- $v\mapsto Tv/|Tv|$ is an increasing homeomorphism of $Q$, so both counts transfer. ✓

### 2.7 Corollary 4.2 — VALID

- **Support side.** "Real-analytic in the normal angle on $[0,\pi/2]$" means analytic on a neighbourhood of the closed interval.
  - The 1-homogeneous extension of $h$ is analytic on a neighbourhood of the closed quadrant minus $0$.
  - $v\mapsto Tv$ is linear and $v\mapsto Tv/|Tv|$ is an analytic diffeomorphism of the circle. So $h_{TK}(e^{i\alpha})-1$ is
    analytic near $[0,\pi/2]$.
  - Either it vanishes identically, and $TK=B$, or it has finitely many zeros on the compact interval, so $S^-_Q<\infty$. ✓
- **Radial side.** Identical, via $\rho_{TK}(Tv/|Tv|)=|Tv|\rho_K(v)$. ✓
- **Consistency.**
  - Paper 95 v2 Thm C(d) (main.tex l. 128) assumes the radial function of $M$ is real-analytic. That is the radial case of
    Cor. 4.2 for $n=4$. ✓
  - B's T4.1(c) is "[conditional on (3.1)] analytic ⟹ ellipsoid" under exactly the support-side hypothesis of Cor. 4.2, which
    therefore makes it unconditional. ✓
  - Paper 95 v2 Theorem E(c) (l. 160) and Theorem `thm:analytic` (l. 613–619) assume $h$ real-analytic on a neighbourhood
    of $[0,\frac\pi2]$ and conclude "$K=E_{R,Z}$ iff $\mu_j(K)=\mu_j(E_{R,Z})$, $j<k$". By Cor. 4.2 the moment condition always
    holds. The comment at l. 627 says what would be needed, and Cor. 4.2 supplies it. The same applies to the remark at l. 786.

### 2.8 Corollary 4.3 — VALID

Immediate from C1: $K=B^6$, so $\mu_1=1$ and $r_e=1$. For general even $n$, (3.1) holds because $K$ is the ball. ✓

### 2.9 Proposition 4.4 — VALID; Summary item 3 overstated (F2, MINOR)

- **(a)** From B's P2.1 (no smoothness), $h-1=\frac{r_e-1}2\beta^2+o(\beta^2)$. ✓
- **(b)**
  - A corner at $(1,0)$ would force $h(\frac\pi2-\beta)=\cos\beta$ near 0, hence $r_e=0$. But $r_e>0$: for $n=6$,
    $r_e=2(\mu_1/\mu_2-1)$ with $\mu_2=\int g(1-z^2)<\mu_1$. ✓
  - Strict convexity (B P2.1(a)) makes $x(u)$ single-valued and continuous.
  - With $e_1$ the only normal at $(1,0)$, the monotone degree-one support-point map is not constant on either side of $e_1$.
    So the directions $x(u)/|x(u)|$ fill a punctured neighbourhood of the equatorial direction. ✓
  - The case $\sigma=-1$ by polarity: $h_{M^\circ}\ge\rho_{M^\circ}=1/h>1$, so $\rho_M=1/h_{M^\circ}<1$. ✓
- **(c)** $J_k(s)$ for small $s$ involves only $f$ on $(0,s)$, where $f$ has the strict sign $\sigma$ by (b). ✓
- **F2.** Summary item 3 states that "$h-1$ and $\rho-1$ have definite signs near both ends", but (a)–(c) give $\rho-1$ only near
  the equatorial direction. The missing statement is true. Add:
  > **(d)** $\rho-1$ has sign $-\sigma$ on $(0,\delta)$, near the polar direction.
  > *Proof.* By (c), $h-1$ has sign $-\sigma$ on a punctured neighbourhood of the polar normal $e_2$. If $-\sigma=-1$, argue by
  > polarity as in (b): $\rho_{M^\circ}=1/h>1$, so $h_{M^\circ}>1$ and $\rho_M<1$ there. If $-\sigma=+1$, a corner of
  > $\partial M$ at $(0,1)$ would give $h(\alpha)=\cos\alpha\le1$ near $0$, which is impossible. So $e_2$ is the only normal at
  > $(0,1)$. By strict convexity (B P2.1(a)) and monotonicity, $x(u)\to(0,1)$, $x(u)\ne(0,1)$ for $u\ne e_2$, and the directions
  > $x(u)/|x(u)|$ fill a punctured neighbourhood of the polar direction. There $\rho=|x(u)|\ge\langle x(u),u\rangle=h(u)>1$. ∎

  Alternatively, restrict the Summary to "$h-1$ near both ends and $\rho-1$ near the equator". §8 uses only (a) and (c), so
  nothing downstream changes.

### 2.10 Proposition 4.5 — VALID (F3, TRIVIAL)

- **(a)**
  - Zeros of $h-1$ accumulate at $\alpha^*$, since one lies between any two alternating witnesses.
  - $h\in C^k$ on $(0,\pi)$. I checked that $h(\alpha)=H(\sin\alpha)$ is $C^k$ across $\frac\pi2$, because its odd
    $\beta$-derivatives at $\beta=\frac\pi2-\alpha=0$ vanish; the proof needs only interior points.
  - Repeated Rolle gives $h^{(j)}(\alpha^*)=0$ for $j\le k$, and Taylor gives $h-1=o(|\alpha-\alpha^*|^k)$.
  - The support point is $h\nu+h'\nu'=\nu(\alpha^*)$, a point of the unit circle at polar angle $\alpha^*$ with the same normal,
    i.e. a tangency. ✓
- **(b)**
  - Subtracting the ball case from B's Euler form gives $(k-1)!(g(s)-1)=2\beta_k\,s\,\frac{d^k}{dt^k}[t^{k-1/2}(u-1)]$. ✓
  - $t^{k-1/2}(u-1)$ is $C^k$ near $t^*\in(0,1)$, and its sign changes accumulate at $t^*$.
  - The local mean value argument carries the accumulation through $k$ derivatives, to $g-1$ at $s^*=\sin\alpha^*$, i.e. to
    $\rho-1$ at $\psi=\frac\pi2-\alpha^*$. ✓
- **F3.** "the set is paired with its reflection" (l. 255) and "paired by the reflection" (l. 414) suggest a two-way
  correspondence. Only "$h$-accumulation at $\alpha^*$ ⟹ $\rho$-accumulation at $\frac\pi2-\alpha^*$" is proved, as the next
  sentence of the text admits. Suggested wording: "and through (1.1) its reflection $\frac\pi2-\alpha^*$ is an accumulation
  point of the crossings of $\rho-1$".

### 2.11 Remark 4.6 — VALID

- By C1/Cor. 4.1, a non-ellipsoidal C^∞ solution in ℝ⁴ crosses $E_{R,Z}$ infinitely often. ✓
- For $n=6$ with $r_e=1$ (i.e. $r_e=Z^2/R$ normalized), B's Cor. 3.3 (proved equivalence) gives infinite-order contact for
  meridians that are C^∞ near the ends. ✓

### 2.12 §5 — VALID as reported

- **Odd $n$ [failed].**
  - The algebra of the 2×2 minor is right: $(t_1-\tau_1)(t_2-\tau_2)-(t_1-\tau_2)(t_2-\tau_1)=(\tau_2-\tau_1)(t_2-t_1)$.
  - The kernel $(t-\tau)_+^{-1/2}$ has minors of both signs, so it is not sign-regular of order 2.
  - The obstruction is genuine, not an artifact of the TP test: the half-order Abel integral is not variation-diminishing on
    $(0,1)$. For $\psi=1$ on $(0,a)$, $-c$ on $(a,b)$, $0$ on $(b,1)$ (one sign change), $I^{1/2}\psi$ has two sign changes on
    $(0,1)$ for $(a,b,c)=(\frac13,\frac23,\frac7{10})$, $(\frac12,\frac34,\frac9{10})$, $(\frac14,\frac12,\frac35)$.
    `code_hostile_C/abel_half_step.py` checks this with a closed form, cross-checked by quadrature to 12 digits.
  - Optional F7: add this example to §5.
- **First route.**
  - $\phi(t)=(1-e^{-2t})_+^{k-1}$ has Laplace transform $(k-1)!\,2^{k-1}/\prod_{j=0}^{k-1}(\lambda+2j)$. ✓
  - $J_2=(\mu_1-1)(s^2-1)$ for $s\ge1$, using $J_2(1)=0$. ✓
  - The sign bookkeeping at $s=1$ via Prop. 4.4(a) is right.
  - The Karlin reference was not checked against the book; the route is superseded and not used.
- **Other bullets.** These are accurate descriptions of what was not done.

### 2.13 §6 Numerics — VALID WITH FIXES (TRIVIAL); reruns in §3

- **F4 (TRIVIAL).** §6.3 says "The three lowest-defect starts were polished". The stored `polish_best_N12_s1.txt` polished trials
  5, 16 and 14. In the final 26-start file the three lowest are trials 5, 20 and 24 (defects $2.81\cdot10^{-4}$,
  $7.73\cdot10^{-4}$, $9.38\cdot10^{-4}$), so the polish evidently ran on an earlier, partial file. I reran the polish on trials
  5, 20 and 24: all three converge to the ball (defect $5.6\cdot10^{-16}$, $6.7\cdot10^{-16}$, $1.3\cdot10^{-15}$;
  $|c|<10^{-3}$, $\mu_1=1.00000$), so the conclusion stands. Fix: say "the three lowest-defect starts available when the polish
  was run (trials 5, 16, 14)", or store the new polish (`code_hostile_C/reruns/polish_best_N12_s1_final26_top3.txt`).
- **F5 (TRIVIAL).**
  - `refine_check.py` has no stored output in `code_C/`; my rerun reproduces every quoted value.
  - The rerun also shows that at $m=1.05$ the runs with $M=16,24,32$ land on worse branches, with eps $=0.024$, $0.31$ and $0.46$.
    Only $M=16$ is mentioned (the asterisk).
  - So "stable under refinement" at $m=1.05$ (radial class) rests on $M=8,12$, together with the convex class at $N=12,20$.
  - Fix: store the output, and add "for $M\ge16$ the solver lands on worse branches" next to the asterisk.
- **F6 (TRIVIAL, rounding).**
  - "$|\mu_1-1|\le0.026$": the file gives $0.0263$.
  - "attained near $\psi\approx0.1$–$0.2$": the file gives $0.085$–$0.222$.
  - "eps $1\cdot10^{-15}$" at $m=1$: $1.6\cdot10^{-15}$.

### 2.14 §8 — VALID

- **Lemma N₆ ⟹ M₆.**
  - Prop. 4.4(a),(c) exclude accumulation of the sign changes of $h-1$ at the ends.
  - The contrapositive of Prop. 4.5(b), with Lemma N₆, excludes interior accumulation.
  - Compactness (§1) then gives $S^-_Q(h-1)<\infty$, and C1 contradicts $\mu_1\ne1$. ✓
- **Sufficient condition.** Analyticity of $\partial M$ on the open arc makes $\rho$ analytic on $(0,\pi/2)$, because a
  star-shaped convex curve is transversal to the rays from an interior point. Its zeros cannot accumulate inside unless
  $\rho\equiv1$. ✓
- Note: Zamfirescu's theorem (§5 below) shows that Lemma N₆ cannot follow from convexity alone. Any proof must use the
  equation.

## 3. Numerics: reruns

Copies of `code_C/` were run in `/tmp/hostileC_rerun/` with `nice -n 10`, one thread
(`OMP/OPENBLAS/MKL_NUM_THREADS=1`), at most two processes at a time, with time limits.

| script | wall time | comparison with stored output |
|---|---|---|
| `test_bp6.py` | 0.3 s | byte-identical to `test_bp6.txt` |
| `test_bp6conv.py` | 4.2 s | byte-identical |
| `test_rolle.py` | 32 s | byte-identical |
| `test_signchanges.py` | 66 s | byte-identical (includes the first-route checks (V), (V′)) |
| `test_endtoend.py` | 4 min 3 s | byte-identical (0 mismatches, 0 Rolle and 0 end-to-end violations; same histograms) |
| `continuation_mu1.py 16` | 3 min 44 s | JSON identical (952 numbers, max difference 0). Every entry of the §6.2 table is reproduced (eps 2.94, 4.56e-2, 1.176e-2, 5.54e-3, 1.6e-15, 5.28e-3, 2.39e-2, 0.3215, 0.819), and the minimal curvature ranges over −0.882 … −16722 |
| `refine_check.py 1.05 0.95` | 31 s | no stored file (F5). Reproduced: $m=0.95$: eps 0.011790, 0.011769, 0.011764, 0.011750, 0.011749 ($M$ = 8, 12, 16, 24, 32) and min curvature −0.825 … −5.434; $m=1.05$: 1.0930e-2 and 1.0720e-2 at $M$ = 8, 12 |
| `polish_best.py 12 1 3` on the final 26-start file | 5 min 41 s | trials 5, 20, 24 → ball (F4). Trial 5 is line-identical to the stored polish |
| `search_conv.py rand 12 2 1` | 6 min 39 s | trials 0 and 1 identical to the stored lines and minimizer coefficients (difference 0), apart from wall time |

Also checked from the stored files:
- N = 12 / N = 20 continuation tables: all quoted values present.
- 26 random starts at amplitudes 0.3–1.5, polished defects in $[2.81\cdot10^{-4},8.25\cdot10^{-3}]$, $\max|\mu_1-1|=0.0263$.

One observation, not an error: at $m=0.95$ the minimal curvature of the constrained minimizer keeps decreasing under refinement
(−0.8 → −5.4), while eps converges. The minimizers become more strongly non-convex, consistent with Remark R1.

## 4. Auditor's code (`code_hostile_C/`)

Run commands, from `code_hostile_C/`, with `nice -n 10`, single thread:

| command | time | output | what it checks |
|---|---|---|---|
| `python3 exact_crossing.py` | 29 s | `exact_crossing.txt` | exact tests E1, E1′, E1b, E2, E3, E3b and hand cases (§2.1, §2.2) |
| `python3 exact_disc.py` | 16 s | `exact_disc.txt` | exact tests D1–D3 against the unit disc, with floating-point validation (§2.2) |
| `python3 exact_rolle.py` | 96 s | `exact_rolle.txt` | exact Rolle chain for $k\le4$ (§2.4) |
| `python3 abel_half_step.py` | 0.3 s | `abel_half_step.txt` | odd-$n$ half-step counterexample (§2.12) |

`reruns/` holds the outputs of the reruns in §3 that have no byte-identical stored counterpart.

## 5. Novelty

Searches, 2026-12-10:
- Web and literature searches on: sign changes of $h_M-h_N$ and $\rho_M-\rho_N$; crossings of convex curves and common tangents;
  polarity and projective duality of crossings; Bonnesen; Sturm–Hurwitz-type arguments; intersection bodies of revolution
  together with sign changes; (BP5) for bodies of revolution, analytic, in even dimensions.
- A citation-index search of all 9 works citing ANRY21, checked by title and abstract: MSY 2025 (Invent. Math.); Yaskin 2024
  (J. Funct. Anal.); Reuter 2024 (Trans. AMS); Morales-Amaya–Jerónimo-Castro–Verdusco-Hernández 2022 (Adv. Geom.); Mustafaev
  2022/2023; Martini–Mustafaev–Zarbaliev 2024; Langharst–Manui–Zvavitch 2026 (arXiv:2601.20117); Lin–Xing 2026
  (arXiv:2605.25666).
- Full texts were not read for every hit.

| item | label | evidence |
|---|---|---|
| Lemma 1.1 (crossing lemma) | NEW AS FAR AS WE CAN TELL (elementary, classical in flavour; possibly folklore) | No statement of the counting equality was found. Under polarity it says: for two convex bodies with a common interior point, the transversal boundary crossings are as many as the order-switching common support lines. Closest literature: the support-curve duality of Dobbins–Holmsen–Hubard (*Realization spaces of arrangements of convex bodies*, arXiv:1412.0371; *Regular systems of paths and families of convex sets in convex position*, Trans. AMS, doi 10.1090/tran/6437), where common supporting tangents correspond bijectively to intersections of support curves, i.e. zeros of $h_M-h_N$; and projective duality of conics and ovals (intersections ↔ common tangents of the duals). Neither states the equality of sign-change counts. |
| Lemma 1.2 | NEW AS FAR AS WE CAN TELL (immediate from 1.1) | — |
| Lemma 2.1 | KNOWN IN SUBSTANCE | a rewriting of B (0.1) / Paper 95 Lemma 3.1 |
| Lemma 2.2 (Rolle step) | KNOWN | Rolle's theorem; classical sign-change counting for derivatives and integrals (variation-diminishing theory, e.g. Karlin; Pólya–Szegő, Part V) |
| Theorem C1, Cor. 4.1 | NEW AS FAR AS WE CAN TELL | no result on (BP5) bodies of revolution beyond ANRY21 (local, near the ball) and this project's Paper 95; MSY 2025 states (BP5) is open for $n\ge3$ |
| Cor. 4.2 (analytic ⟹ ellipsoid, every even $n$) | NEW AS FAR AS WE CAN TELL for $n\ge6$; for $n=4$ a new proof of Paper 95 Thm C(d) | as above. The analytic case of (BP5) for bodies of revolution in even dimensions is, as far as we can tell, not in the literature. |
| Cor. 4.3, Props. 4.4–4.5 | NEW AS FAR AS WE CAN TELL | — |
| Sturm-type arguments in the intersection-body literature | not found in this form | Gardner, *Intersection bodies and the Busemann–Petty problem*, Trans. AMS 1994 (bodies of revolution), Alfonseca–Kim 2015 (Canad. J. Math., local convexity of intersection bodies of revolution), Alfonseca arXiv:1303.3813 (flat top condition in ℝ⁴, ℝ⁶) and Koldobsky's Fourier-analytic method contain neither a crossing lemma nor a Rolle chain of this kind, as far as the abstracts and searched passages show |

Related context for the open part: T. Zamfirescu, *Intersections of tangent convex curves*, J. Austral. Math. Soc. (1981). For
a residual set of pairs of internally tangent convex curves, the curves cut each other infinitely often near the tangency point.
So the oscillation scenario of Props. 4.4–4.5 is generic among convex curves, and finiteness of crossings (Lemma N₆) must come
from the equation, not from convexity.

## 6. Fixes (exact)

- **F1 (MINOR, L1.1).** Replace the Schneider Thm 1.7.4 sentence by a precise planar reference or by the argument in §2.1. It
  is short: pairwise distinctness of the $x_j$, the polygon $P=\mathrm{conv}\{x_j\}$, and boundary order equals normal-cone order.
- **F2 (MINOR, P4.4 and Summary item 3).** Add part (d), "$\rho-1$ has sign $-\sigma$ near the polar direction", with the proof in
  §2.9. Or restrict Summary item 3 to what (a)–(c) prove. Update ledger row P4.4 accordingly.
- **F3 (TRIVIAL, P4.5, l. 255 and l. 414).** Replace "paired with its reflection" by "its reflection $\frac\pi2-\alpha^*$ is an
  accumulation point of the crossings of $\rho-1$ (the converse is not proved)".
- **F4 (TRIVIAL, §6.3).** Correct "the three lowest-defect starts" (it was trials 5, 16 and 14 of a partial file), or cite the
  rerun on trials 5, 20 and 24.
- **F5 (TRIVIAL, §6.2).** Store the `refine_check.py` output, and mention the worse branches at $m=1.05$ for $M\ge16$.
- **F6 (TRIVIAL, §6).** Rounding: $|\mu_1-1|\le0.027$ (0.0263); $\psi\approx0.09$–$0.22$; eps $1.6\cdot10^{-15}$ at $m=1$.
- **F7 (optional, §5).** Add the explicit half-step counterexample (`abel_half_step.py`).
- **F8 (optional, L1.2).** State that Lemma 1.2 holds for any doubly symmetric convex $N$ with $0$ in its interior.

## 7. For the coordinator

1. **Promotion.** This audit finds no gap in C1 or in Cors. 4.1–4.3. They imply that every (BP5) body of revolution in every
   even dimension with a real-analytic meridian is an ellipsoid. Before promoting them to a paper, compare with the independent
   blind reconstruction that is running in parallel; it was not read here.
2. **Paper 95 v2 would need an update.** By Cor. 4.2 the following become unconditional for all even $n$:
   - Theorem E(c) and Theorem `thm:analytic`(b) (main.tex l. 160, 613–619), where the moment condition is now automatic;
   - the comment at l. 627;
   - the remark at l. 786 ("with Lemma M₆ … every solution in ℝ⁶ with real-analytic support function is an ellipsoid").

   Thm C(d) for $n=4$ gets a second proof. Decide between a version 3 and a new note.
3. **Novelty labels** (§5). The crossing lemma is elementary and could be folklore in projective-duality form. A specialist in
   planar convexity should be asked before it is called new; C1 does not depend on its novelty.
4. **Next target.** Lemma N₆ (interior non-oscillation) for $n=6$, and for general even $n$ the analogous statement plus
   finiteness at the ends. Zamfirescu's genericity theorem shows that it needs input from (BP5) itself.
5. **Odd $n$ needs a different idea.** The half-order step is false for general data (§2.12).
6. **Status.** N112 remains OPEN.

## 8. md5 of auditor files

The audited inputs were rechecked at the end of the audit, and their md5s are unchanged from the header.

| file (in `code_hostile_C/`) | md5 |
|---|---|
| `exact_crossing.py` | efc66a94d8833200af706dc03ffdbf49 |
| `exact_crossing.txt` | 3ffbe4fc89da1e005fbf830a89f46c2a |
| `exact_disc.py` | e5779e31a85932b7f9cf6677b088448c |
| `exact_disc.txt` | 62aa2bf0b9fea470768f17fb574e368c |
| `exact_rolle.py` | 72469c3e96dad364bc7f385e9a2f0a0a |
| `exact_rolle.txt` | a5931594d94a1882f681a6d5ba50b608 |
| `abel_half_step.py` | 973ba2fba48a663143b7b87ed5e985ba |
| `abel_half_step.txt` | b4efb4c871d87ffac1855329146492f6 |
| `reruns/continuation_mu1_M16_rerun.txt` | d2cbfc0e46721d7ba69f2007b2618a43 |
| `reruns/polish_best_N12_s1_final26_top3.txt` | 7b1eacfcdef4365c60d35bbecd875343 |
| `reruns/refine_check_rerun.txt` | 5a297eb51d35ef719ac73250e3035cff |
| `reruns/search_conv_rand_N12_s1_trials01_rerun.txt` | c753d50f1e0350ae89cf2f806e57524e |
