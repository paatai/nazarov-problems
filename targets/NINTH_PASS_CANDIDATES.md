Curated by Paata Ivanisvili

# Ninth-pass candidates (planning note, 2026-12-21; started 06:05 PT, written 06:20 PT)

## Scope

Up to five precise sub-questions whose proof would be a new partial result, for a constructor launched by about 07:00 PT
(4–5 h, then hostile audit and blind, about 2 h) or for the second wave (about 12:00 PT). Target grade A, or a well-scoped B
with an A fallback. Evaluated first: the two candidates the eighth pass deferred (N225 long-range positivity; N196 lemma O2);
then angles opened by results recorded since 05:00 PT; then the red and half pool.

## Pool

Recorded since 05:00 PT (PROGRESS.md, 05:04–06:17 PT): N225 white-noise positivity VERIFIED (`whitenoise-variance-lower`,
Theorem A: $\operatorname{Var}N_\star(\Lambda_R)\ge cR^d$ at every level for $q*W$, $\beta>d$, no sign condition; Corollary B:
$\sigma^2>0$); N196 tricosm and hexacosm VERIFIED (`fiid-matchings`, constructor D: Theorems A, B, B″, Corollary F, Lemma T*);
constructor results under audit: `plane-wave-level`, `rm-lower-tail`, `rm-upper-tail`; constructor E (two-ended groups) under
blind.

Excluded as instructed: the in-flight folders `plane-wave-level`, `rm-lower-tail`, `rm-upper-tail`, fiid-matchings constructor E,
`trig-variance-lower`, `trig-lower-tail`, `trig-upper-tail`, `algebraic-variance`, `kostlan-variance-limit` (none of them was
opened; their content is known only from PROGRESS.md); the famous list of `FOURTH_PASS_CANDIDATES.md`; AI-claim-only items
(`catalog/recheck/LOG.md`, list in `SIXTH_PASS_CANDIDATES.md`); constant-only questions; earlier rejections without a new angle;
everything already verified.

## Sources read

- `targets/ROLES.md`; `targets/EIGHTH_PASS_CANDIDATES.md` (in full); top of `STATE.md`; PROGRESS.md 05:04–06:17 PT;
  `problems.yaml` (statuses; the 74 red or partial entries not attacked in this run were scanned).
- N225: `problems/N225-…/problem.tex` (in full); `targets/whitenoise-variance-lower/AUDIT.md` (in full), `constructor_A.md`
  version 2 (§§1–9, 12, 14), `audit_hostile_A.md` and `blind_reconstruction_A.md` (hypotheses, uses of $q\in L^1$, literature
  verdicts on P3).
- N196: `problems/N196-…/problem.tex` lines 30–209; `targets/fiid-matchings/constructor_D.md` (§4.5 Lemma T*, §§6.4–6.5 with the
  statement of O2), `AUDIT.md` and `audit_hostile_D.md` (searched for O2 only). Not opened: `constructor_E.md`,
  `audit_hostile_E.md`, `blind_statements_E*.md`, `blind_reconstruction_E.md`, `code_*_E`.
- N095: `problems/N095-…/problem.tex` lines 1–120 and 296–320; `targets/kostlan-lower-tail/constructor_A.md` (§6 finite-range
  decomposition, §13 assembly, headings of the rest).
- Literature checks (third-party page texts kept in `/tmp/ninth/web`, outside the repository):
  1. Beliaev–McAuley–Muirhead, arXiv:2303.07823 (BMM25), §1.2.1 and Corollary 2: for long-range fields the lower bounds quoted
     are planar only (BMM22: $\operatorname{Var}\ge cR^{4-\alpha}L(R)$ for regularly varying covariance of index $\alpha\in(0,2)$,
     at levels where the derivative of the mean-count constant is non-zero; Nazarov–Sodin-type $R^\eta$ bounds); Corollary 2
     gives the upper bound $R^{2d-\alpha}L(R)$ in every dimension.
  2. McAuley, arXiv:2601.04002 (Jan. 2026), §1: the order $R^{2d-\alpha}$ is recorded two-sided only under a non-degeneracy
     condition "which should hold for generic $\ell$", from the planar works.
  3. Search for variance lower bounds of component counts for long-range fields in $d\ge3$: nothing found.
  4. Real algebraic ensembles: Gayet–Welschinger, arXiv:1005.3228 (rarefaction of maximal curves), Ancona, arXiv:2009.11951
     (maximal hypersurfaces), a sub-Gaussian version for maximal curves, Gayet–Welschinger arXiv:1303.3035 (expected Betti
     numbers). All concern many components or means; no lower tail (few components) at speed $d^{m/2}$ beyond Kostlan was found.
  5. FIID matchings: Bowen–Kun–Sabok arXiv:2106.01988 (Theorem 1.4, bipartite case; "we expect that this holds for amenable
     one-ended Cayley graphs"), Csóka–Lippner (non-amenable), Weilacher (abelian), arXiv:2401.13866 (free $\mathbb Z^n$ actions,
     standard generators), arXiv:2310.20047 (Baire measurable, non-amenable). Nothing on non-bipartite Cayley graphs of
     crystallographic groups with non-trivial holonomy.

## Honest summary

Both deferred candidates are now in reach. N225 long range: the verified proof uses $q\in L^1$ only through the plane-wave bump
$\psi_j=q*\varphi_j$. Taking the bump to be a derivative, $\varphi_j=P(\partial)h_j$, moves the derivative onto the kernel,
$\psi_j=(P(\partial)q)*h_j$, and $P(\partial)q$ is integrable for symbol-type kernels; the rest of the proof uses only $q\in H^3$.
This gives grade A for every symbol-type kernel with $d/2<\beta\le d$, including the Cauchy covariances $(1+|x|^2)^{-\alpha/2}$,
$0<\alpha<d$. N196 O2: the hexacosm sub-case (an element $(w,2)$ with $w\notin(I+\rho)\mathbb Z^2$) is Corollary F on helical
columns (A); the case where all even generators have $|h|\ge4$ needs eight-phase transition systems with multi-bridge gadgets (B).
New angles: the Bergman-kernel white-noise representation makes the verified Kostlan lower tail (N095 item (8)) transplantable to
every real algebraic ensemble (A/B); the tricosm/hexacosm machinery extends to all finite-order mapping tori
$\mathbb Z^n\rtimes_\rho\mathbb Z$ (A); the ball version of N225 item (3) is a small A. The red pool gave no new angle.

## Difficulty

- Rank 1: A. One new lemma (derivative bump); the rest is an audit of where $q\in L^1$ enters the verified proof.
- Rank 2: (a) A; (b) B (new gadgets and possibly a chained Lemma T*).
- Rank 3: A/B. The stochastic part transplants; the load is in citing Bergman-kernel bounds uniform on $\mathbb RX$ with the real
  structure.
- Rank 4: A. Bookkeeping generalization of constructor D's Theorems A and B.
- Rank 5: A, small.

## Ranked list

| Rank | Problem | Sub-question | Grade | Expected disk move |
|---|---|---|---|---|
| 1 | N225 | long-range $q*W$: $\operatorname{Var}N_\star(\Lambda_R)\ge cR^d$ for symbol-type kernels with $d/2<\beta\le d$ (non-integrable covariance), every level, LS and ES | A | half → half, stronger (first long-range lower bound in $d\ge3$; in $d=2$ at the levels and kernels BMM22 does not cover) |
| 2 | N196 | lemma O2: (a) hexacosm, $S\ni(w,2)$, $w\notin(I+\rho)\mathbb Z^2$ [A]; (b) all even elements of $S$ have $\lvert h\rvert\ge4$, e.g. tricosm $\{(e_1t^3)^{\pm1},(t^4)^{\pm1}\}$ [B] | A/B | half → half, stronger; (a)+(b): every Cayley graph of all ten closed flat 3-manifold groups |
| 3 | N095(b) | lower tail at speed $d^{m/2}$ for every real algebraic (Kodaira) ensemble | A/B | half → half, stronger |
| 4 | N196 | finite-order mapping tori $\mathbb Z^n\rtimes_\rho\mathbb Z$ with $\det(I-\rho)$ odd: analogues of (5)(a)–(b) | A | half → half, stronger |
| 5 | N225 | ball version (Sodin's Q2 as stated) of item (3) and of rank 1 | A (small) | half → half (removes the condition in §12) |

## 1. N225 — volume-order lower bound for long-range white-noise fields

**Sub-question (Theorem LR).** Let $d\ge2$, $F=q*W$ with $W$ white noise on $\mathbb R^d$. Assume
- (H′) $q\in C^3$ real, $q\not\equiv0$, $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le3$, some $\beta>d/2$;
- (D) there are $\omega\neq0$ and an integer $k\ge1$ such that $\tilde q:=(\omega\cdot\nabla)^{2k}q$ satisfies
  $|\partial^\alpha\tilde q(x)|\le A'(1+|x|)^{-\beta'}$ for $|\alpha|\le3$, some $\beta'>d$, and $\widehat{\tilde q}(\omega)\neq0$
  (equivalently $\hat q(\omega)\ne0$; $\hat q$ is continuous off the origin).

Then for every $\ell\in\mathbb R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c>0$, $R_0$ with
$\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$ for $R\ge R_0$.

*Corollary LR.* (D) holds for some $\omega$ when $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta-|\alpha|}$ for $|\alpha|\le2k+3$ with
$2k>d-\beta$ (Leibniz; $\hat q\not\equiv0$ is continuous off $0$). Examples: $q=(1+|x|^2)^{-\beta/2}$, $d/2<\beta\le d$; and
$q=\mathcal F^{-1}[\hat K^{1/2}]$ for the Cauchy covariances $K(x)=(1+|x|^2)^{-\alpha/2}$, $0<\alpha<d$ (symbol class with
$\beta=(d+\alpha)/2$, from the expansion of $\hat K$ at $0$; to be checked), for which $K\notin L^1$. With BMM25 Corollary 2
(under its hypotheses): $cR^d\le\operatorname{Var}N_\star\le CR^{2d-\alpha}$.

**Why open.** Sheet N225: line 66 (Q2: order $\operatorname{vol}B(R)$ "under assumptions similar to those of Theorem 1"), line 81
("What remains: … Q2 beyond short-range fields"), lines 200–206 ("For white-noise fields $q*W$, volume-order variance when the
kernel decays more slowly ($\beta\le d$), where the covariance need not be integrable"). The verified constructor_A §12 does not
claim $\beta\le d$; `audit_hostile_A.md` line 31 lists long-range fields as not claimed. Checks 1–3: in $d\ge3$ no lower bound
at any level; in $d=2$, BMM22's $R^{4-\alpha}$ is stronger where it applies, but it needs $\mu_\star'(\ell)\neq0$ (it fails for LS
at $\ell=0$: $\mu_{\mathrm{LS}}$ is even) and their kernel class (not sign-changing or oscillating kernels). New as far as we can
tell for $d\ge3$ at every level and for $d=2$ at the nodal level.

**Route.**
1. *Derivative bump (the only new lemma).* With $\omega,k$ from (D), $c_\omega:=(-1)^k|\omega|^{-4k}$. Let $\vartheta\in
   C_c^\infty$ live in the open box $Q_0$ of side $L$, $\vartheta=1$ at distance $\ge1$ from $\partial Q_0$, with
   $|\partial^\gamma\vartheta|\le C_\gamma$ uniformly in $L$. Put $h_j:=\vartheta(\cdot-c_j)\cos(\omega\cdot(\cdot-c_j))$ and
   $\varphi_j:=a_Lc_\omega(\omega\cdot\nabla)^{2k}h_j$, normalized in $L^2$; $a_L\asymp L^{-d/2}$ because
   $c_\omega(\omega\cdot\nabla)^{2k}h_j=h_j+O(1)$ on the layer of width 1. The $\varphi_j$ have disjoint supports, so they are
   orthonormal. Then $\psi_j:=q*\varphi_j=a_Lc_\omega\,\tilde q*h_j$ and $c_\omega\widehat{\tilde q}(\omega)=\hat q(\omega)$, so
   Lemma 9.1(a)–(e) of constructor_A hold with $q,\beta$ replaced by $\tilde q,\beta'$ and the indicator window by $\vartheta$
   (core: distance $\ge w+1$ from $\partial Q_j$).
2. *Audit of the other uses of $q\in L^1$* (to be re-derived from the text, not trusted): Lemma 4.1(a) (choice of $\omega$: now
   in (D)); Lemma 4.2(b),(d) (bounds on $\partial^\alpha\psi_j$: now through $\|\partial^\alpha\tilde q\|_1$); Lemma 8.1 (gain via the
   Gaussian support theorem: needs only $q\in L^2$, since $\hat q\ne0$ on a set of positive measure); Lemma 9.1 and terms
   (I)–(V) of Proposition 9.2 (all through $\psi_j$, step 1). Regularity and non-degeneracy (Lemma 4.1(b)(c)), the decomposition
   $F=Y+\sum_j\xi_j\psi_j$ (Lemma 4.3), the tangency count (§5) and the accounting with BMM25 Lemmas 2 and 12 (§§6–7) use only
   $q\in H^3$ and $|\hat q|^2>0$ on an open set. The variance bound goes through the first-order Hoeffding projection on the
   independent pieces $\xi_j$, so no mixing, and hence no decay of $K$, is needed.
3. Corollary LR and the Cauchy example.
4. *Stretch (B, only after 1–3):* oscillating long-range kernels, with $(\omega\cdot\nabla)^{2k}$ replaced by a real
   constant-coefficient $P(\partial)$ with $P(i\omega)\ne0$ and $P(\partial)q$ decaying faster than $|x|^{-d}$, e.g. $P=(\Delta+1)^k$
   for spectral densities with a power singularity $\bigl||\xi|-1\bigr|^{-2s}$, $s<1/2$, on the unit sphere and $\omega$ off it.

**Risks.** (i) An $L^1$ use hidden in a constant, e.g. in the path events (V) on $\partial\Lambda_R$; (V) uses only $|\psi|$ on
$\partial\Lambda_R$, now bounded through $\tilde q$; step 2 is the check. (ii) The window layer in the core estimate: the
relative error is controlled by the tail of $\tilde q$ ($\beta'>d$), as before. (iii) The symbol estimates for the Cauchy
example. (iv) $N_\star\in L^2$ and the Kac–Rice inputs are local and unaffected by the decay of $K$; the constructor confirms this
from the text. **A fallback:** Theorem LR for the explicit family $q=(1+|x|^2)^{-\beta/2}$, $d/2<\beta\le d$ (symbol class by direct
computation).

**Grade A. Disk move:** N225 stays half, stronger: the "$\beta\le d$" item of What remains gets its lower half at every level,
and $R^d\lesssim\operatorname{Var}\lesssim R^{2d-\alpha}$ for Cauchy-type fields. **Dependencies:** none (the verified target is
read-only).

## 2. N196 — lemma O2 (generating sets of the tricosm and hexacosm groups not yet covered)

**Sub-question (a) [A].** Hexacosm group $\Gamma=\mathbb Z^2\rtimes_\rho\mathbb Z$,
$\rho=\bigl(\begin{smallmatrix}1&-1\\1&0\end{smallmatrix}\bigr)$. Every finite symmetric generating set $S$ containing an element
$c=(w,2)$ with $w\notin(I+\rho)\mathbb Z^2$ is Borel-matchable (definition of sheet item (5)), hence $\mathrm{Cay}(\Gamma,S)$ has
an FIID perfect matching. With Corollary F: in both groups, every $S$ containing an element of $t$-exponent $\pm2$ is
Borel-matchable. This settles the hexacosm example $\{(e_1t^3)^{\pm1},(e_1t^2)^{\pm1}\}$ of (5)(d) ($e_1\notin(I+\rho)\mathbb Z^2$,
a sublattice of index $\det(I+\rho)=3$).

**Sub-question (b) [B].** The rest of (5)(d): every $S$ with no translation, no element of $t$-exponent $\pm1$ or $\pm2$, and
odd elements generating a subgroup of infinite index (then some even $c\in S$ has $|h(c)|\ge4$). First target: the tricosm example
$\{(e_1t^3)^{\pm1},(t^4)^{\pm1}\}$; then $|h(c)|=4$ in general; then $|h(c)|=2m$.

**Why open.** Sheet N196 lines 130–137 ((5)(b): hexacosm only for $w\in(I+\rho)\mathbb Z^2$; (5)(d): the two examples) and
193–195 (still open); constructor_D §6.5 states O2 as the missing lemma; the eighth pass deferred it. Check 5: nothing on
non-bipartite Cayley graphs of crystallographic groups with holonomy.

**Route (a).** Repeat the $t^2$-column proof behind Corollary F with the helical columns $g\langle c\rangle$. The needed structure
survives: $c(v,0)=(\rho^2v,0)c$, as for $t^2$; $c^3=t^6$ because $I+\rho^2+\rho^4=0$; for $s=(v,m)\in S$ one has
$gc^js=g\,s_j\,c^j$ with $s_j=((I-\rho^m)W_j+\rho^{2j}v,m)$, $W_j=\sum_{i<j}\rho^{2i}w$, which is 3-periodic in $j$, so
cross-edge offsets along a column are periodic exactly as for $t^2$-columns. Four phases
$R_c^{(r)}=\{\{g,gc\}:h(g)-r\equiv0,1\ (\mathrm{mod}\ 4)\}$; transition systems for every ordered pair, with bridges at positions
in $3\mathbb Z$; Lemma T*, I1 (CJMST, asymptotic separation index $\le1$ for polynomial growth) and §3.2 of constructor_D
conclude. The check: every step of the $t^2$ proof that used $W_j=0$.

**Route (b).** (b1) For $|h(c)|=4$: eight phases $R_c^{(r)}=\{\{g,gc\}:h(g)-r\in\{0,\dots,3\}\ (\mathrm{mod}\ 8)\}$; adjacent phases
differ on one height class mod 4. For adjacent pairs, the planner's parity check: a single $a^{\pm1}$-bridge ($a=e_1t^3$) fails
parity, while a gadget of four $a$-edges through three passive bridges (one in each other height class) is parity-consistent
(offset $3+$ three odd bridge lengths $\equiv0$ mod 2) and matches $2\cdot4$ holes with 4 edges, as (H2*)(b) of Lemma T* requires.
(b2) Non-adjacent pairs: either multi-class gadgets, or a chained Lemma T* in which a transition $p\to q$ is a chain of adjacent
transitions placed in disjoint bands of the buffer (the route suggested in constructor_D §6.5). **A fallback:** (a) alone.

**Risks.** (a): a step of the $t^2$ proof that uses $t$-edges or $W_j=0$ in an essential way; then build the transition systems
for the helical columns directly (offsets depend on $j$ mod 3 only). (b): transitions between phases that differ on three of the
four height classes leave a single passive class for bridges; this is where (b2) is needed.

**Grade:** (a) A, (b) B. **Disk move:** N196 stays half, stronger. (a) closes the hexacosm example and the whole $t$-exponent-$\pm2$
case; (a)+(b) close (5)(d), so with (4)(a) every Cayley graph of every closed flat 3-manifold group has an FIID perfect matching.
**Dependencies:** none. The constructor reads `fiid-matchings/constructor_D.md` (verified) and must not open `constructor_E.md`,
`audit_hostile_E.md`, `blind_statements_E*.md`, `blind_reconstruction_E.md` or `code_*_E`; a new folder avoids collisions.

## 3. N095(b) — lower tail for real algebraic (Kodaira) ensembles

**Sub-question.** Let $X$ be a smooth real projective manifold of complex dimension $m\ge1$ with $\mathbb RX\ne\emptyset$,
$(L,h)$ a real Hermitian holomorphic line bundle with positive curvature $\omega_h$, and $s_d$ the standard Gaussian vector of
$\mathbb RH^0(X,L^d)$ for the $L^2$ product of $h^d$ and $\omega_h^m/m!$. Let $N_d$ be the number of connected components of
$Z(s_d)\cap\mathbb RX$. Prove: for every $\varepsilon>0$,
$\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\le Ce^{-c\,d^{m/2}}$, where $\mathbb EN_d\sim\nu_{BF}\operatorname{vol}(\mathbb RX)d^{m/2}$
(Nazarov–Sodin local limits; normalization of $\operatorname{vol}$ and $\nu_{BF}$ as in item (8)). Kostlan ($X=\mathbb{CP}^m$,
$L=\mathcal O(1)$) is item (8).

**Why open.** Sheet N095 lines 92–95 (part (b): the tame parametric ensembles of NS16 that are not eigenfunction ensembles, "e.g."
Kostlan) and 113–114; only Kostlan is recorded (item (8), line 184); still-open list lines 302–309. Check 4: the rarefaction
literature bounds many components (maximal curves and hypersurfaces) or means; nothing on few components at speed $d^{m/2}$.

**Route.** Transplant `kostlan-lower-tail` §§6–12.
- §6′ finite-range decomposition: $s_d(x)=W(P_d(\cdot,x))$ with $W$ the real white noise on the conjugation-invariant $L^2$
  sections and $P_d$ the real Bergman kernel; cut off at distance $R_0/\sqrt d$. Balls centred on $\mathbb RX$ are invariant under
  the conjugation, so separated cells are independent.
- §7′ remainder bounds uniform in $d$: off-diagonal decay $|\nabla^kP_d(x,y)|\le C_kd^{m+k/2}e^{-c\sqrt d\,\mathrm{dist}(x,y)}$
  (Ma–Marinescu, *Holomorphic Morse inequalities and Bergman kernels*, Thm. 4.2.9 type), and the near-diagonal expansion (ibid.
  Thms. 4.1.21/4.1.24; Dai–Liu–Ma): the scaled covariance tends to the Bargmann–Fock kernel in $C^k$ on compacts, uniformly in the
  base point on $\mathbb RX$. Exact theorem numbers to be pinned by the constructor.
- §§8–12: cells in normal-coordinate charts of $\mathbb RX$ at scale $d^{-1/2}$ (finitely many colour classes), stability lemma,
  Hoeffding over cells, few bad cells, cell means from the local limit; no antipodal factor.

**Risks.** Uniformity of both kernel expansions in the base point with the real structure; the $C^3$ control of the remainder
needed by the stability lemma. **A fallback:** multi-projective Kostlan ensembles (bihomogeneous polynomials on
$\mathbb{CP}^{m_1}\times\mathbb{CP}^{m_2}$, $\mathcal O(d,d)$): the covariance is a product of Kostlan kernels, so the explicit chart
bounds of §6 apply factor by factor.

**Grade A/B. Disk move:** N095 stays half, stronger (part (b) beyond Kostlan). **Dependencies:** none. `algebraic-variance` (in
flight) shares only Bergman-kernel citations; the constructor should not read it.

## 4. N196 — finite-order mapping tori

**Sub-question.** Let $\rho\in GL_n(\mathbb Z)$, $n\ge2$, have finite order $k\ge2$, no eigenvalue 1 and $\det(I-\rho)$ odd
(exactly the case $\dim_{\mathbb F_2}H_1(\Gamma_\rho;\mathbb F_2)=1$ left open by (4)(a), since
$H_1(\Gamma_\rho)=\mathbb Z\oplus\mathbb Z^n/(\rho-I)\mathbb Z^n$). Let $\Gamma_\rho=\mathbb Z^n\rtimes_\rho\mathbb Z$ with $t,h$,
odd/even elements and translations as in (5). Prove: (i) if $S$ contains an element $a$ with $h(a)=\pm1$ and a translation, then
$S$ is Borel-matchable; (ii) (stretch) the same when $S$ contains $a$ with $h(a)=\pm1$ and an even element outside $\langle a\rangle$;
(iii) record that (5)(c) holds verbatim. Examples: companion matrices of $\Phi_5,\Phi_{10},\Phi_{12}$ ($n=4$), $\Phi_7,\Phi_9$ ($n=6$),
block sums such as $\Phi_3\oplus\Phi_6$; $n=2$ gives back the tricosm and hexacosm groups.

**Why open.** Sheet N196 line 74 ("even virtually abelian groups are not covered"), (4)(a) and (5) cover only
$\dim H_1(\cdot;\mathbb F_2)\ge2$ and the two 3-dimensional cases; check 5. These groups are one-ended, amenable, non-abelian and
non-bipartite for such $S$.

**Route.** (1) $a=(w,\pm1)$ gives $a^k=t^{\pm k}$, central, because $\sum_{j<k}\rho^j=0$ ($\rho-I$ is invertible over $\mathbb Q$
and $(\rho-I)\sum_{j<k}\rho^j=\rho^k-I=0$). (2) For a translation $e$, the $e$-neighbour of position $j$ of a column lies at
position $j$ of the column shifted by $\rho^je$, periodic in $j$ mod $k$. A transition between the two phases of a column puts its
hole at a position of fixed parity, so use positions in $k\mathbb Z$ (offset $e$) for one direction and positions in
$j_1+k\mathbb Z$, $j_1$ of the other parity (offset $\rho^{j_1}e$), for the other; Lemma T* allows a separate transition system
for each ordered pair, so no condition such as $\rho^{k/2}=-I$ is needed. (3) Lemma T*, I1 (polynomial growth) and §3.2 of
constructor_D unchanged. **Risk:** steps of constructor D specific to $n=2$ (choice of the paired column sets, the explicit
$\rho$); the constructor lists them first. **A fallback:** (i) for $S=\{t^{\pm1},e^{\pm1}\}$ ($e$ a cyclic vector, the analogue of
(5)(a)) and the companion matrices of $\Phi_5$ and $\Phi_{12}$.

**Grade A. Disk move:** N196 stays half, stronger (an infinite family of Bieberbach groups in every odd dimension $n+1\ge5$;
$n$ is even because $\varphi(k)$ is even for $k\ge3$).
**Dependencies:** none; shares Lemma T* with rank 2 (same constructor after (a), or a separate folder).

## 5. N225 — balls (Q2 as stated by Sodin)

**Sub-question.** Under the hypotheses of the verified item (3) (and of Theorem LR if rank 1 is done):
$\operatorname{Var}N_\star(B(R);F)\ge cR^d$, where $N_\star(B(R))$ counts the components contained in the open ball $B(R)$.

**Why open.** Q2 (sheet lines 64–66) is stated for balls; the verified Theorem A is for boxes $\Lambda_R$; constructor_A §12
treats balls only conditionally on ball versions of BMM25 Lemmas 2 and 12, and `audit_hostile_A.md` line 31 did not rate it.

**Route.** The stratification of $\overline{B(R)}$ is {open ball, sphere}. (12_B): if a $C^2$ path $g_t$ has no critical point at
level $\ell$ in the open ball and $g_t|_{\partial B}$ has none at level $\ell$, the count is constant (isotopy along a vector field
tangent to the sphere near it). (2_B): crossing one non-degenerate critical point of $g_t|_{\partial B(R)}$ at level $\ell$ with
$\nabla g_t\ne0$ changes $N_\star$ by at most one (half-space Morse model). The box around $Q_j$ in Lemma 5.4 stays a box inside
$B(R)$; only the outer boundary changes, and the path events (V) on $\partial B(R)$ come from Kac–Rice for critical points of the
restriction to the sphere. **Risk:** none beyond the two Morse lemmas. **Grade A (small). Disk move:** N225 stays half; Q2's lower
half for balls for the classes of item (3) and rank 1. Can be the last section of rank 1.

## Rejected

- N225, lower tail or concentration of $N_\star$ for long-range fields: overlaps the in-flight `rm-lower-tail` (its Proposition D is
  about the sharpness of $\beta>m$).
- N225, the super-volume bound $R^{2d-\alpha}$ in $d\ge3$ where $\mu_\star'(\ell)\ne0$: needs differentiability and non-vanishing of
  $\mu_\star$ in $d\ge3$, known only in the plane; research-level.
- N225, a limit $\operatorname{Var}/R^d\to\sigma^2>0$ for long-range fields: no variance limit is known for $K\notin L^1$ (BMM25
  Theorem 3 needs $K\in L^1$), and the variance should be super-volume at generic levels.
- N225, random plane wave (Q5, order of the variance): unchanged since the eighth pass; `plane-wave-level` in flight.
- N095(b), upper tail for real algebraic ensembles: item (10)'s face recursion uses restrictions of Kostlan's ensemble to great
  subspheres, with no analogue on a general $\mathbb RX$; B/C.
- N095(b), Kostlan or real algebraic ensembles at levels $\ell\ne0$: would transplant the in-flight `rm-lower-tail` every-level
  argument; wait for its verdict.
- N196, two-ended groups with $|\Delta|$ even: constructor E in flight.
- N196, $BS(1,2)$ with $\{a^{\pm1},t^{\pm1}\}$: unchanged; the eighth-pass rejection stands.
- N196, all virtually abelian groups, or mapping tori with $\rho$ of infinite order: I1 is not available beyond polynomial growth,
  and general holonomy has no column structure; research-level.
- Red pool (74 red or partial entries never attacked in this run): famous (FOURTH_PASS list), AI-claim-only, constant-like, or
  rejected earlier (e.g. N063, N073, N093, N193, N227) with no new angle from today's verified results.

## Notes for the coordinator

1. **Launch order.** At about 07:00 PT: rank 1 (new folder, e.g. `targets/whitenoise-longrange/`; derivative bump first, then the
   list of $L^1$ uses; rank 5 as its last section if time permits) and rank 2(a) (new folder, e.g. `targets/fiid-o2/`, so that the
   E files stay out of reach; (b) time-boxed after (a) is written). Second wave (about 12:00 PT): rank 3
   (`targets/kodaira-lower-tail/`) and rank 4 (`targets/fiid-mapping-tori/`), or rank 4 by the rank 2 constructor if (a) is done
   early. Rank 5 separately only if rank 1's constructor does not reach it.
2. **Shared lemmas.** Ranks 1 and 5: the derivative bump and the ball Morse lemmas. Ranks 2 and 4: Lemma T*, I1 and §3.2 of
   `fiid-matchings/constructor_D.md` (verified, read-only), plus the remark that each ordered pair of phases may use its own
   positions and offsets. Rank 3: `kostlan-lower-tail` §§8–12 (verified) with §§6–7 replaced by Bergman-kernel bounds.
3. **Dependencies on in-flight work:** none. Rank 3 meets `algebraic-variance` only in citations; forward its audited Bergman
   citations later if useful, but do not make rank 3 wait for them.
4. **Blinds.** Rank 1: give the statement of Theorem LR and the derivative bump, and ask level by level whether BMM22 covers any
   case in $d=2$. Rank 2: the definitions of (5) and the statement of Lemma T* suffice.
5. **Expected disk moves:** N225, N196 and N095 all stay half, each stronger; rank 2(a)+(b) would settle (5)(d) completely.
6. Third-party page texts consulted for this note are in `/tmp/ninth/web`; no file of an in-flight folder was read.
