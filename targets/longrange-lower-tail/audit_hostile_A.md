Curated by Paata Ivanisvili

# N095, long-range white-noise fields: hostile audit A of `constructor_A.md`

Audited file: `targets/longrange-lower-tail/constructor_A.md`, md5 at start `2069a995f42957003d5d82785736f7ad`, 843 lines
(recorded 08:59 PT, Mon Dec 21 2026); md5 at end `2069a995f42957003d5d82785736f7ad`, 843 lines (09:39 PT), unchanged. Code audited: `targets/longrange-lower-tail/code_A/` (`tilesum.py`, `tilesum_output.txt`).
Own code: `targets/longrange-lower-tail/code_audit_A/`.

Reading record: `targets/ROLES.md`; the N095 sheet; `targets/rm-lower-tail/` (coordinator verdict VERIFIED): `AUDIT.md`,
`constructor_A.md`, `audit_hostile_A.md`; `targets/ns09-lower-tail/constructor_A.md` and `targets/ns09-lower-tail/audit_hostile_A.md`.
Not opened: `targets/longrange-lower-tail/blind_statements_A.md`, any `blind_reconstruction_*` file, any `code_blind_*` directory,
`targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`. Third-party sources in `/tmp` only. No git write command was run.

## Verdict

**VALID WITH FIXES.** The mathematics holds: Theorem 1 (upper bound at speed $\Psi_\beta$, every $m\ge1$, every level, every
bounded open convex $S\ni0$), Theorem 2 (excursion sets), Theorem 3 (converse without logarithm), Corollary 4 (exact speed), Theorem 5
(spectral version) and Proposition 10.2 are proved. I found no gap in the isoperimetric transfer, the tile-sum lemma, the witness lemmas,
the Kac–Rice/Sard argument or the shift. The required fixes are:
- one false literature statement, in §0, §11 and the proposed credit (F1);
- one citation gap: positivity of $\nu^+(\ell)$ for $m=1$ cites results stated for $m\ge2$ (F2);
- one dimension qualifier in §10 and the proposed "Still open" text (F3);
- one level qualifier for the FFM26 persistence comparison (F4);
- wording of the proposed credit (F5).

None of these changes a theorem. The novelty claim survives once it is restricted to fields with a spectral singularity at the origin, which
is exactly what the constructor's theorems are about. Exponential lower tails were already known for some non-integrable *oscillating*
covariances: Pri26 for monochromatic waves, BDFZ20 for $m=1$ with a bounded spectral density.

## 1. Per-claim table

Notation: "rm-A" is `targets/rm-lower-tail/constructor_A.md`. Line numbers refer to `constructor_A.md` (md5 2069a995…).

| id | claim | verdict | notes |
|---|---|---|---|
| T1(a), $m\ge2$ | $0<\nu(\ell)<\infty$, $\nu=\lim=\sup$ | VALID | rm-A Theorem C(a). Its ingredients are rm-A Lemma 3.2 ("no decay is needed here", l.156), Lemma 3.3, Lemma 6.1, Proposition 8.1 ("Assume (W1$_m$), (W3)", l.416) and Proposition 8.2. I re-read their proofs: none uses (W2$_m$) or integrability of $q$ or $k$. They use NS16 App. C.1 for $(\rho4)$ (from absolute continuity of $\rho$) and NS16 Lemma 11 (any continuous stationary field). §4 below has details. |
| T1(a), $m=1$ | same | VALID | §2.3 (l.155–163). Zeros are simple (Lemma 2.1). Superadditivity is dimension-free. Finiteness uses the Kac–Rice inequality (Lemma 8.2) with $F(x)\perp F'(x)$. Positivity: $(F(0),F(1))$ is non-degenerate because $k=q*\tilde q\in C_0$. |
| L-W (§3) | witness counts: persistence, stability, finiteness, lower semicontinuity, recovery | VALID | Recovery (Lemma 3.4): a component contained in $U$ is open in $Z(g)\cap U$ (resp. $\{g\ge0\}\cap U$) via the positive-distance argument. Every excursion component contains a point with $g>0$, by the hypothesis of Lemma 3.4 ($\nabla g\ne0$ at zeros in $U$); for $g=F-\ell$ this holds a.s. (Lemma 2.1). |
| L-A, L-I (§4) | white-noise approximation; isoperimetry in $\R^n$, $n\to\infty$ at fixed $R$ | VALID | Morrey with $p=2m$ and $P_n\to I$ strongly give $\sup_K|F_n^\perp|\to0$ in probability. The quantifier order ($T,M,\mu,s$, then $R$, then $n$) is correct, and so is the exact identity $F=f_x+q*\Phi_y+F_n^\perp$ when $\xi_{\le n}=x+y$. No Cameron–Martin space of $F|_K$ is used. |
| L-B (§5) | Lemma 5.1 (Schur/Young); Lemma 5.2 (i),(ii); Remark 5.3(b) (sharpness) | VALID | The majorant needs $|w-z|\le2\rho_T$, as stated. The near/far split at $L$ and the polar bound give $\Psi^\sharp_\beta(L)=(1+L)^{m-\beta}$, resp. $\log(2+L)$. Sharpness holds with $\Phi=\mathbf 1_{B(0,L)}$. My own code confirms both directions numerically, including the $\log^2$ at $\beta=m$ (§6). |
| T1(b) (§6) | speed $\Psi_\beta$ | VALID | Steps 1–7 checked. Step 5 bookkeeping: $\Psi^\sharp_\beta(R)^2\Psi_\beta(R)\le4^mR^m$. At $\beta=m$ the far term $C_1s/\log R\le C_1s$ needs $\log R\ge1$, which is absorbed in $R_2$. |
| T2 (§7) | excursion sets, $0<\nu^+(\ell)\le\nu(\ell)$ | VALID WITH FIX F2 | Lemma 7.1 ($N^+\le N$) is correct. The sign choice $\lambda>(|\ell|+1)/\min(a_0,|b_0|)$ works at every level, and the remark on rm-A's opposite sign for $\ell<0$ is right. **But** for $m=1$ the cited rm-A Proposition 8.1 and Lemma 3.2(a) are stated in rm-A's setting "$m\ge2$" (rm-A l.44). Fix F2 gives a three-line $m=1$ argument. |
| L8.1 | one-direction Cameron–Martin inequality | VALID | Independence of $F^\perp|_K$ and $\xi$ follows from joint Gaussianity and finite-dimensional laws; then Cauchy–Schwarz. |
| L8.2 (ledger L-KR) | Kac–Rice inequality for non-degenerate zeros | VALID | The area formula gives (a). In (b), the regression, continuity in $y$, bounded convergence and Fatou are correct. No Bulinskaya argument for $Y_O$ is needed. |
| L8.3 (ledger L-S) | Sard for the Gauss map; highest points are non-degenerate zeros | VALID | The Gauss map of a $C^2$ hypersurface is $C^1$ between $(m-1)$-manifolds, so Sard applies. The determinant factorization is right, and $Dn(p)$ is the Hessian block divided by $|\nabla G|$. There are countably many components. |
| L8.4 | shift $h_R=q*\mathbf 1_{B(0,2R')}$ | VALID | (i) uses only $q>0$. (ii) follows from the divergence theorem, with distance $\ge R'$ to $\partial B(0,2R')$. Cost $\|\Phi\|^2\asymp H^2\Psi_\beta(R)$. Checked numerically against the capacity (§6). |
| T3 (§8.5) | converse $\ge\frac14e^{-C\Psi_\beta}$, every $\ell$, every $\kappa>0$ | VALID | Lemma 8.1 is applied to a Borel $E$ defined through $\tilde N=\lim_kS^{1/k}_{RS}$, with Markov for $\E N(F+h-\ell;RS)$. The Kac–Rice integrand is $O(e^{-cH^2})$ uniformly, because $h\ge H$ and $|\nabla h|+\|\nabla^2h\|=O(H/R)$. Lemma 2.1 is applied to $F+h$. |
| C4 | exact speed | VALID | — |
| T5 (§9) | spectral densities | VALID | The normalization $e^{i\lambda\cdot x}$ is stated in Theorem 5 (l.102–103), and $\hat q=\sqrt p$ gives the same finite-dimensional laws. Both conditions on $p$ are invariant under $\lambda\mapsto c\lambda$ up to constants, so the normalization is immaterial for the statement. For (W1$_m$), $p\le A|\lambda|^{-2m-7}$ gives $\int|\lambda|^6p<\infty$. |
| P10.2 | persistence $\ge\frac14e^{-C\Psi_\beta\log R}$, every $\ell$ | VALID; not new | At $\ell=0$ it follows from FFM26 Theorem 5 (`t:bounds`, any SGF) and $\operatorname{cap}(B(T))\le\|\Phi\|^2$. FFM26's "General levels" remark covers fixed $\ell$. For $q_\beta$, $\ell=0$, $m\ge2$ it is the sharpness statement of (11). No novelty should be claimed (the constructor claims none). |
| R10.1 | BMW19 nodal lower concentration | VALID as a conditional statement | It is conditional on rm-A Remark 8.5(a). That remark passed rm-A's hostile audit but was "Not recorded" by the coordinator (rm-A `AUDIT.md` l.153). Its argument uses no decay. I checked the outer-boundary bijection only in outline. **Do not add** the optional credits sentence of §13 unless the coordinator records rm-A Remark 8.5(a). |
| §10 comparisons | gap of one $\log R$; FFM26 | VALID WITH FIXES F3, F4 | "(11) gives …" is used for $m=1$, where (11) is not stated. FFM26 proves the persistence order only at level $0$ on balls. |
| LIT (§0, §11) | "no lower-tail bound at any speed … non-integrable covariance … in print" | **FALSE AS STATED** (F1) | Pri26 Theorems 1.6 and 1.8: monochromatic waves, covariance $J_0(|x|)$, exponential at speed $R$, sharp. BDFZ20 Proposition 1.3: $m=1$, any bounded continuous spectral density. For spectral singularity at the origin it is NEW AS FAR AS WE CAN TELL (§5). |
| Numerics (§14) | tile-sum ratios | VALID (reproduced) | The rerun is identical to `code_A/tilesum_output.txt`. Independent checks are in §6; check 4 tests the example in F1. |
| §13 sheet text | item, credit, Still open | VALID WITH FIXES F1, F3–F5 | My accepted version is in §7. |

**The constructor's §12 attack list, item by item.**
1. *Isoperimetric transfer and quantifier order.* Sound. Every threshold ($2\mu\to\mu\to\mu/2+\mu/2$) closes. $A_n$ is open. The identity
   $F=f_x+q*\Phi_y+F_n^\perp$ is exact. No Cameron–Martin space of a restriction is used.
2. *Lemma 5.2.* Sound. The $2\rho_T$ majorant, the averaging step and the polar bound (with $\log(1+L)$ at $\beta=m$) are right, and so is
   Step 5's count. It is sharp; the numerics bracket the best constant between $0.96I^2$ and $1.78I^2$ ($m=1$).
3. *Witness lemmas, especially recovery.* Sound (Lemma 3.4, under its regular-zero hypothesis).
4. *Theorem 1(a) via rm-A without decay.* Sound for $m\ge2$ (§4 of this audit). The $m=1$ argument in §2.3 is sound.
5. *Theorem 3.* Kac–Rice, Sard and the shift are sound.
6. *No logarithmic gap.* Correctly limited to kernels with the lower bound, or to spectral lower bounds. $\{N=0\}$ is correctly left open.
7. *Theorem 2.* The sign choice is correct at every level, but positivity for $m=1$ needs F2.
8. *Theorem 5.* The normalizations are consistent and immaterial for the statement. Its lower bound is Lemma 9.2's spectral bump.

**Checked only in outline, or not re-checked.**
- The outer-boundary bijection of rm-A Remark 8.5(a) (R6): outline only.
- Journal data of the existing bibitems: not re-checked.
- BMR20 Corollary 1.6 and RV19: not re-downloaded; taken as quoted on the sheet and in McA26.
- FFM26 proofs: not checked. Only the statements and remarks were read.

## 2. Required fixes

All fixes are local. None changes a statement of Theorems 1–5 or Proposition 10.2.

**F1 (literature verdict; §0 row LIT, §11 first paragraph, proposed credit sentence 1).** The claim "No lower-tail bound at any speed …
for the number of nodal or excursion components of a stationary Gaussian field with non-integrable covariance was found in print" is false:
- *Pri26* (arXiv:2012.10302, Theorem 1.6 = `thmrpw`): for a stationary field on $\R^2$ whose spectral measure $\nu$ is an atomless
  probability measure on $\mathbb S^1$,
  $\P(|N_R(F_\nu)/\pi R^2-c_{NS}(\nu)|>\epsilon)\le Ae^{-a_\nu\epsilon^{16}/\omega_\nu(1/R)}$, which is speed $R$ for a bounded density. The covariance
  of the random plane wave is $J_0(|x|)=O(|x|^{-1/2})$, not integrable on $\R^2$. Theorem 1.8 (`thmlowerbound`) gives the matching
  $\P(N_R/\pi R^2\le\kappa)\ge e^{-C_\kappa R}$ for positive densities with $\sqrt\psi\in C^5$. This item is already on the sheet ("Previous results",
  eigenfunction bullet).
- *BDFZ20* (arXiv:1709.06760, Proposition 1.3 = `t:lower`): $m=1$, absolutely continuous paths, bounded continuous spectral density with
  $\int\lambda^2p<\infty$; then $\P(N_X([0,T])-\alpha T\le-\eta T)\le Ce^{-c(\eta)T}$. The class contains non-integrable covariances. For
  example, $p(\lambda)=1/\log(e/(1-|\lambda|))$ on $(-1,1)$ is continuous with compact support, and its covariance is of order $1/(t\log t)$ with
  oscillation, which is not integrable (checked numerically, §6, check 4). The sheet already says "the lower tail holds under much weaker
  assumptions".

Both concern covariances without a spectral singularity at the origin. Replace the first sentence of §11 by:
> **Verdict: NEW AS FAR AS WE CAN TELL for spectral singularity at the origin.** No lower-tail bound at any speed for the number of nodal
> or excursion components of a stationary Gaussian field with a spectral singularity at the origin (for instance a positive covariance
> $\asymp\lvert x\rvert^{-\alpha}$, $0<\alpha<m$, as for $q_\beta*W$) was found in print, and no statement identifying the speed $R^\alpha$. For
> non-integrable *oscillating* covariances (bounded spectral density near the origin, or spectral measure on a sphere) exponential lower
> tails at the volume speed, resp. at speed $R$, were known: BDFZ20, Proposition 1.3 ($m=1$, bounded continuous spectral density), resp.
> Pri26, Theorems 1.6 and 1.8 (planar monochromatic waves, e.g. covariance $J_0(\lvert x\rvert)$; sharp).

Replace the LIT row's claim by "no lower-tail bound at any speed for component counts of fields with a spectral singularity at the origin was
found in print (for oscillating non-integrable covariances: Pri26, BDFZ20 Proposition 1.3)". Replace the first sentence of the proposed credit
as in §7 below.

**F2 (Theorem 2, positivity of $\nu^+(\ell)$ for $m=1$; l.414).** rm-A Proposition 8.1 and Lemma 3.2(a) are stated in rm-A's setting $m\ge2$
(rm-A l.44, "**Setting.** $m\ge2$"). Insert after "*Positivity at every level.*":
> For $m=1$: $(F(-1),F(0),F(1))$ is a non-degenerate Gaussian vector, since for $(a,b,c)\ne0$,
> $\operatorname{Var}(aF(-1)+bF(0)+cF(1))=\int\lvert ae^{-2\pi i\lambda}+b+ce^{2\pi i\lambda}\rvert^2\lvert\hat q(\lambda)\rvert^2d\lambda>0$: a non-zero
> trigonometric polynomial vanishes only on a discrete set, and $\lvert\hat q\rvert^2d\lambda\ne0$ is absolutely continuous. So
> $\P\{F(0)>\ell+1,\ F(\pm1)<\ell-1\}>0$, and on this event the component of $\{F\ge\ell\}$ containing $0$ lies in $(-1,1)\subset\Lambda_3$; hence
> $\nu^+(\ell)>0$. For $m\ge2$:

Then continue with the existing text "By rm-A Proposition 8.1 …".

**F3 (dimension qualifier for item (11); l.660 and the proposed "Still open" text, l.797–799).** Item (11) is stated for $m\ge2$ only.
- In §10, replace "for which item (11) gives the bound $2e^{-c\operatorname{vol}(RS)}$" by "for which item (11) ($m\ge2$) and Remark 6.2
  (every $m\ge1$) give a bound $2e^{-c\operatorname{vol}(RS)}$". Remark 6.2 runs §6 with $q_{\rm near}=q$, which is valid for $m=1$.
- In the "Still open" text, replace "it is $R^m$ for the Bargmann--Fock kernel, which satisfies the hypotheses of (N), by (11)" by "for
  $m\ge2$ it is $R^m$ for the Bargmann--Fock kernel, which satisfies the hypotheses of (N), by (11)".
- Replace "by (N) and (11);" by "by (N) and, for $m\ge2$, (11) (for $m=1$, by (N) and \cite[Theorem~5]{FFM26});". FFM26 Theorem 5
  (`t:bounds`) holds for every SGF on $\R^d$ at level $0$, and Lemma 8.4's shift gives $\operatorname{cap}(B(T))\lesssim\Psi_\beta(T)$.

The full accepted text is in §7.

**F4 (level of the FFM26 persistence asymptotics; §0 C4, §10 l.619–620 and l.627–628, proposed credit l.783).** FFM26 Theorem 1, Theorem 3
and Example 2(1) are proved for persistence above level $0$ on balls $B(T)$. General fixed levels and general domains appear only in remarks:
"Although for simplicity we consider only persistence above the mean level ($\ell=0$), the results hold in general …", and the
"General levels" and "General domains" paragraphs of §1.5. For $\ell\ge0$ and every bounded convex $S\ni0$, the lower bound
$-\log\P\{F>\ell\text{ on }RS\}\gtrsim R^{2\beta-m}\log R$ follows from level $0$ on $B(0,r_SR)$ by monotonicity. So:
- In C4 and §10, after "costs one more factor $\log R$", add "for $\ell\ge0$ (FFM26 state it for $\ell=0$ on balls; monotonicity in $\ell$
  and in the domain)".
- In the proposed credit, replace "For $\frac m2<\beta<m$ the persistence event $\{F>\ell\text{ on }RS\}$ costs one more factor $\log R$
  \cite[Example~2]{FFM26}" by "For $\frac m2<\beta<m$ and $\ell\ge0$ the persistence event $\{F>\ell\text{ on }RS\}$ costs one more factor
  $\log R$ \cite[Theorem~3 and Example~2]{FFM26}". The latter is the citation already used in the (11) credit: Example 2(1) is the case
  $K(x)\sim\gamma^{-1}|x|^{-\alpha}$, $\mu_{s.c.}=0$, of Theorem 3 (`t: univ pro`).

**F5 (credit wording, proposed credit l.778–780).**
- "with witnesses of nodal components on unit tiles" → "with witnesses of nodal components in cubes of a fixed side". Step 1 uses
  tiles of side $T$, chosen from $\nu(\ell)=\sup_t$.
- "no decay of correlations is used" → "no decorrelation, mixing or independence estimate is used". The decay of $q$, which governs the
  correlations, is used, in Lemma 5.2.
- Credit the scheme: "The upper bound is the lower-deviation step of \cite{NS09} (Gaussian isoperimetry, as in the shorter proofs of (13)
  and (15)), applied to the coordinates of the white noise in an orthonormal basis". This is the terminology the sheet already uses for
  (13) and (15).

The corrected credit is in §7.

## 3. Optional remarks

**R1 (constants; not chased).**
- In Step 5 at $\beta=m$, the far term $C_1s/\log R\le C_1s$ needs $R\ge e$. This is absorbed in $R_2$.
- In Lemma 8.4(i) at $\beta=m$, $c_\theta$ must also cover $R'$ near $2$, where $\log R'$ is small. This is harmless because $\theta(R')/\log R'$ is
  continuous and positive on $[2,\infty)$.
- No other slip affects a statement.

**R2 (relation to ns09-A).**
- Theorem 1 is an instance of the scale-dependent abstract statement discussed in ns09-A (its hostile audit, R9), with constant
  $C(\Omega)\asymp R^{2(m-\beta)}$ ($\log^2R$ at $\beta=m$).
- The uniformity in the tile that ns09-A needs is supplied here by stationarity (Lemma 3.6(b)), and §§3–6 re-prove every step. I found
  no statement taken from ns09-A without proof.
- ns09-A is not verified, so the sheet must not cite it. The proposed text does not.

**R3 (the speed is the capacity order).**
- The Interpretation in §10 and Remark 9.3(c) are consistent with my numerics. For $m=1$, the shift of Lemma 8.4 costs between $1.4$ and $2.6$
  times the dual lower bound $1/\mathcal E(\nu_{\rm unif})$ on $\operatorname{cap}(B(0,R))$, for every $R\in[10,3000]$ and
  $\beta\in\{0.6,0.75,0.9,1\}$ (§6).
- So the converse shift is within a constant of optimal, and the lower-tail speed is the capacity order, without FFM26's $\log$.

**R4 (Theorem 5 and the marginal case).** Theorem 5 excludes $\beta=m$. Remark 9.3(b) explains why: the dyadic route loses powers of $\log R$.
For $q_m$ the spectral density is $\asymp\log^2(1/|\lambda|)$ near $0$; this is FFM26's "marginal singularity", their (e:alphad), with exponent $2$.
That case is covered in physical space by Theorems 1 and 3, but not for general spectral densities. This is a gap in scope, not an error. I did
not add it to "Still open".

**R5 (the §10 "Interpretation" parity remark).** "At $\ell=0$, $N(F;U)$ is an even functional of $F$, so its first chaos vanishes" is correct.
So is the conclusion that the lower tail is not governed by a variance heuristic. No change needed.

**R6 (R10.1).**
- The outer-boundary bijection behind rm-A Remark 8.5(a) checks out in outline. A nodal domain $\Omega\subset B(R)$ has a unique outer
  boundary component $\Gamma\subset\bar B(R)$. A.s. $Z(F)$ is transversal to $\partial B(R)$, so $\Gamma\subset B(R)$.
- Conversely, each compact $\Gamma\subset B(R)$ bounds a region contained in $B(R)$ (Jordan–Brouwer, $m\ge2$, convexity of the ball). That
  region contains the nodal domain adjacent to $\Gamma$ from inside.
- The argument uses only (W1$_m$) and (W3). But the coordinator did not record Remark 8.5. I recommend leaving the optional BMW19
  sentence of §13 off the sheet until the coordinator records it.

**R7 (related work not in the constructor's list; none affects the verdict).**
- Feldheim–Feldheim–Priya, arXiv:2303.14808 (FFLP23), $m=1$, zeros, compactly supported spectral measure:
  - Theorem 2 (undercrowding) is about $N\le(B/\pi\pm\epsilon)T$, with $B$ the spectral gap. For $B=0$ it gives only $\P(N\le\epsilon T)\ge e^{-cT}$.
  - Proposition 1.1 (`prop:lb`): if the spectral density is unbounded at some $X>0$, then $\P(N(T)/T\approx X/\pi)\ge e^{-cT}$ for *every*
    $c>0$. This is a sub-exponential lower bound for a singularity away from the origin.
  - Their conjecture `conj: exp conc` asks for exponential concentration for every bounded spectral density with an exponential
    moment.
  - Consistent with (N); nothing for a singularity at the origin.
- Chiarini–Muirhead–Nitzschner, *Minimal surfaces and disconnection in strongly correlated percolation models*, arXiv:2612.04062.
  Disconnection events for strongly correlated level-set percolation, at capacity-type speed. A different event, no component counts.
- Hegde, *Critical point holes in smooth Gaussian fields*, arXiv:2612.12353: $-\log p_R=R^{\mathfrak h+o(1)}$, $\mathfrak h=\min\{d,d+2-\beta\}$ (in
  its parametrization), for the probability of no critical points in $B(R)$. A different event; sub-volume speed for long-range fields is
  consistent with (N).

**R8 (the sign-changing example in §10).** For $q=\partial_1q_\beta$ the range is $m-1<\beta\le m$ intersected with $(\frac m2,m]$. For $m=1$
this is $(\frac12,1]$, and the volume speed comes from Remark 6.2, not from (11) (F3).

**R9 (capacity of $RS$; the proof behind the credit phrase in §7).** $\operatorname{cap}_f(RS)\asymp\Psi_\beta(R)$ for $q$ as in Theorem 3.
- Upper bound: Lemma 8.4's shift gives $\le\|\Phi\|^2\lesssim\Psi_\beta(R)$, since $\|q*\Phi\|_H\le\|\Phi\|_2$.
- Lower bound, for every $q$ in (H$_\beta$): take $\nu$ uniform on $B(0,r_SR)\subset RS$. For $h\in H$ with $h\ge1$ on $\operatorname{spt}\nu$,
  $1\le\int h\,d\nu=\langle h,\int k_x\,d\nu(x)\rangle_H\le\|h\|_H\,\mathcal E(\nu)^{1/2}$.
- Moreover $|k(x)|\le C(1+|x|)^{m-2\beta}$ ($\beta<m$), resp. $C(1+|x|)^{-m}\log(2+|x|)$ ($\beta=m$). So $\mathcal E(\nu)\lesssim R^{m-2\beta}$,
  resp. $R^{-m}\log^2R$.

So the credit phrase "costing $\asymp\Psi_\beta(R)$, the order of the capacity of $RS$ in the sense of FFM26" is correct.

## 4. Imports from rm-A and ns09-A

rm-A (`targets/rm-lower-tail/constructor_A.md`) has coordinator verdict VERIFIED. Its setting is $m\ge2$ (l.44). Integrability of $q$
or of $k=q*\tilde q$ enters rm-A only through (W2$_m$), which is used in its §7 (Borell–TIS row sums) and nowhere in the results imported here.

| import | where used | stated hypotheses in rm-A | uses decay / integrability? | verdict |
|---|---|---|---|---|
| Lemma 3.1 (smooth version of $k*W$; Kolmogorov–Chentsov) | §2.1, Lemma 4.1(a) | $k\in C^{j+1}$, $\partial^\alpha k\in L^2$ (l.131) | no | OK, dimension-free proof |
| Lemma 3.2(a) ($(\rho1)$–$(\rho4)$, $\nu>0$) | T1(a) $m\ge2$; T2 positivity | (W1$_m$), (W3), "no decay is needed here" (l.156) | no ($(\rho4)$ from NS16 App. C.1, absolute continuity of $\rho$) | OK for $m\ge2$; **not available for $m=1$** (F2) |
| Lemma 3.2(b) ($\Sigma>0$, density bound) | §2.2, Lemma 2.1 | (W1$_m$), (W3) | no (only $q\in L^2$, $q\not\equiv0$) | OK; the proof is valid for $m=1$ as well |
| Lemma 3.3 (Bulinskaya, every level) | Lemma 2.1 (repeated, with a level function) | (W1$_m$), (W3) (l.180) | no | OK; re-proved in §2 for $\varphi\in C^2$ |
| Lemma 3.4 (Morrey, $p=2m$) | Lemma 4.1(c), Prop. 10.2 | deterministic (l.201) | no | OK; for $m=1$ the elementary 1D inequality is used |
| Lemma 6.1 (superadditivity) | T1(a), Lemma 3.6(a) | (W1$_m$), (W3) (l.305) | no (stationarity) | OK; dimension-free |
| Proposition 8.1 (positivity) | T1(a) $m\ge2$; T2 | (W1$_m$), (W3) (l.416) | no (NS16 Lemma 11 holds for every continuous stationary field) | OK for $m\ge2$; **$m=1$: F2** |
| Proposition 8.2 (finiteness) | T1(a) $m\ge2$ | (W1$_m$), (W3) (l.435) | no ($C^{2,2}$ norm of $k$ and $\det\Sigma>0$ only) | OK |
| Theorem C(a) | T1(a) $m\ge2$ | stated with (W2$_m$), marked "(a) uses only (W1$_m$) and (W3)" | no (the four results above) | OK |
| Proposition D (sharpness of $\beta>m$) | §10 comparison only; sheet item (11) | $m\ge2$, $q_\beta$, level $0$ (l.84) | no | OK as a citation; its $m\ge2$ restriction is the reason for F3 |
| Remark 8.5(a) (nodal domains = nodal components a.s.) | R10.1 only | (W1$_m$), (W3) | no | conditional, correctly tagged (R6) |

**ns09-A.** I read only `targets/ns09-lower-tail/constructor_A.md` and its `audit_hostile_A.md`. The constructor uses its *ideas*: witnesses,
isoperimetry on coordinates, and the scale-dependent constant of its R9. It does not use any statement of it. Every step is re-proved in
§§3–6 (Lemmas 3.1–3.6, 4.1–4.3, 5.1–5.2), and I checked each. ns09's R9 concerns uniformity of the per-tile mean, which here is
Lemma 3.6(b) (stationarity). **Nothing is taken from ns09-A without proof.**

## 5. Literature and credit

**Question.** Was any lower-tail bound, at any speed, known for component counts of fields with non-integrable covariance?

**Answer.**
- **KNOWN for oscillating covariances**, which have no spectral singularity at the origin:
  - Pri26 (arXiv:2012.10302), Theorem 1.6: two-sided, speed $1/\omega_\nu(1/R)$, which is $\ge cR$ for a bounded density on $\mathbb S^1$; random
    plane wave covariance $J_0(|x|)$. Theorem 1.8: sharp at speed $R$.
  - BDFZ20 (arXiv:1709.06760), Proposition 1.3: $m=1$, bounded continuous spectral density, speed $T$, a class with non-integrable
    oscillating covariances (example in F1).
  - FFLP23 (arXiv:2303.14808), Proposition 1.1: only *lower* bounds on probabilities, sub-exponential for densities unbounded at $X>0$.
- **NEW AS FAR AS WE CAN TELL** for fields with a spectral singularity at the origin. These include the positive covariances
  $\asymp|x|^{-\alpha}$, $0<\alpha<m$, and the white-noise fields of (H$_\beta$), $\frac m2<\beta\le m$.
  - No lower-tail bound at any speed was found, and no statement of the speed $R^\alpha$.
  - The general-field bounds give nothing here: BMR20 Corollary 1.6 is polynomial $s^{2d-\alpha+\delta}$, void for $\alpha\le2d$; RV19 is the
    planar analogue; McA26 needs covariance decay faster than every power for super-polynomial bounds.
  - FFM26 treats persistence only.

**Sources read for exact statements** (in /tmp/lraud):
- FFM26 (2605.20587): Theorems 1, 3, 5; Example 2; §1.5 "General levels" and "General domains"; the open question (e:alphad).
- BDFZ20 (1709.06760): Theorem 1.1 and Remark 1.2 (Gaussian and Cauchy covariances); Proposition 1.3.
- Pri26 (2012.10302): Theorems 1.6, 1.8; Remark 1.7.
- FFLP23 (2303.14808): Theorems 1, 2; Proposition 1.1; Conjectures.
- NS16 (1507.02017): Lemma 11 (`gauss-funct-anal`, dimension-free); Appendix C; normalization $e^{2\pi i\lambda\cdot x}$.
- McA26 (2601.04002v2): §1, the recollection of RV19 and BMR20.
- MM25 (2501.14707): CLT only.
- Hegde (2612.12353): critical-point holes.
- BMR20 Corollary 1.6 and RV19 are as quoted on the sheet ((11) credit, checked in the rm-A pass); not re-downloaded.
- Muirhead–Severo (2206.10723/10724), Sznitman (1802.05255) and Chiarini–Muirhead–Nitzschner (2612.04062): abstracts only. Connection,
  disconnection and macroscopic-hole events; no component counts.

**Searches done** (Mon Dec 21 2026; hit totals in parentheses; all titles inspected, relevant abstracts read). These add to the
constructor's list in §11, which I also re-ran in part.

*arXiv API*, conjunctions of `abs:` terms:
- `long memory`&`zeros`&`Gaussian`&`deviation` (0); `long-range dependent`&`zeros`&`Gaussian` (20); `spectral singularity`&`Gaussian` (10).
- `nodal`&`spectral singularity` (1); `number of zeros`&`long-range` (7); `number of zeroes`&`stationary`&`concentration` (0).
- `excursion`&`components`&`long-range`&`Gaussian` (0); `nodal components`&`concentration` (3: Pri26, RV19, Rozenshein).
- `level set`&`number of components`&`deviation` (0); `Riesz`&`Gaussian`&`nodal` (0); `zero crossings`&`long range dependence` (1).
- `GFF`&`clusters`&`large deviation` (1); `level-set percolation`&`number of clusters` (0); `lower tail`&`zeros`&`stationary`&`Gaussian` (2).
- `nodal domains`&`large deviation` (0); `excursion sets`&`large deviations`&`Gaussian` (5); `Betti numbers`&`large deviations`&`Gaussian` (0).
- `GFF`&`number of`&`clusters` (9); `sign clusters`&`GFF` (13); `lower tail`&`GFF`&`clusters` (0).

*arXiv API*, author searches:
- `au:Feldheim`&`Gaussian` (13, including FFLP23).
- `au:Severo`&`Gaussian` (9).
- `au:Muirhead`&`Gaussian` (30, including Chiarini–Muirhead–Nitzschner 2612.04062, Li–Muirhead 2605.20700, Feng–Muirhead 2605.22146).

*Open scholarly citation index* (forward citations), works citing (titles inspected): FFM26 (13, including 2612.04062 and 2612.12353), McA26 (2), MM25 (7), BMR20 (23),
Feldheim–Feldheim–Nitzan persistence (21), Sznitman 1802.05255 (30).

*Web search*, three queries: lower tail of nodal/excursion component counts with long-range or non-integrable covariance; long-memory
undercrowding of zeros; capacity speed for excursion components. Nothing beyond the above.

**Credit relative to item (11) and Proposition D.**
- *(11) and Proposition D:* for $\beta>m$ the speed is $R^m$ ($m\ge2$). For $q_\beta$, $\frac m2<\beta\le m$, they give
  $\P\{N=0\}\ge\frac14e^{-CR^{2\beta-m}\log R}$, resp. $\frac14e^{-CR^m/\log R}$, which shows that $R^m$ fails.
- *New in (N), as far as we can tell:*
  1. the upper bound at speed $\Psi_\beta$ for every $q$ in (H$_\beta$), at every level, every $S$, every $m\ge1$; before, no bound at any
     speed was known for these fields;
  2. the converse at every level and every $\kappa>0$ *without* the logarithm, hence the exact speed. The logarithm of (11)'s sharpness
     statement belongs to persistence (FFM26, for $\ell\ge0$);
  3. excursion sets;
  4. the spectral version.
- *Not new:*
  - Proposition 10.2 (FFM26 Theorem 5 at level $0$ plus their general-level remark; for $q_\beta$, $\ell=0$, $m\ge2$ it is (11)).
  - The one-direction Cameron–Martin device (as in (11)).
  - Gaussian isoperimetry on coordinates, i.e. the lower-deviation step of NS09, as in the shorter proofs of (13) and (15).
  - Witnesses (earlier items); Kac–Rice and Sard (classical).

## 6. Numerics

All runs used `nice -n 10` and `OMP_NUM_THREADS=2` (and the same limit for the BLAS thread variables), and took seconds. No `__pycache__` was written
(`PYTHONDONTWRITEBYTECODE=1`).

**Rerun of the constructor's code.** `code_A/tilesum.py` took 4.5 s. Its output is **identical** to `code_A/tilesum_output.txt` (diff without
timing lines). Its $m=2$ ratios agree with my independent `tilesum2d_check.py` to within 2%. For example, at $\beta=2$:
- constructor: $0.7605, 0.7528, 0.7628, 0.7797$ at $L=8,16,32,64$;
- mine: $0.748, 0.746, 0.759, 0.778$.

The difference comes from the grids and from closed versus half-open tiles.

**Independent check 1: `code_audit_A/tilesum_check.py`** ($m=1$, unit tiles, grid $1/16$; output `tilesum_check_output.txt`). It tests both
directions of Lemma 5.2(ii) and Remark 5.3(b). For
$C^*(L)=\sup_\Phi\sum_j\sup_{\text{tile }j}|q_{\rm near}*\Phi|^2/\|\Phi\|^2$ it computes:
- the box lower bound $S_{\rm box}$ ($\Phi=\mathbf 1_{B(0,L)}$);
- a lower bound $S_{\rm asc}$ from monotone ascent over $\Phi$ (power iteration on the max-of-quadratics functional, from two starts);
- the Lemma 5.1 upper bound $U=\|\kappa^\sharp\|_1^2$, with the exact sliding-max majorant over $|w-z|\le1$.

Results, all divided by $I(L)^2$, $I(L)=\int_{|x|<L}|q|$, for $\beta\in\{0.6,0.75,0.9,1\}$ and $L\in\{10,30,100,300,1000\}$:
- $S_{\rm box}/I^2\in[0.76,0.89]$;
- $S_{\rm asc}/I^2\in[0.96,0.995]$;
- $U/I^2\in[1.05,1.78]$, decreasing in $L$.

So $0.96\,I(L)^2\le C^*(L)\le1.78\,I(L)^2$. The upper bound of Lemma 5.2(ii) holds in order, uniformly in $L$, and is sharp, including the
$\log^2$ at $\beta=m=1$, where $I(L)/\log(2+L)\to2$. The worst case found by ascent is essentially the box: $S_{\rm asc}/S_{\rm box}\le1.3$.

Negative controls:
- **NC1** (no near/far split): with the full $q_\beta$ and $\Phi=\mathbf 1_{B(0,L')}$, the ratio grows without bound: $175\to1580$ ($\beta=0.75$),
  $66\to220$ ($\beta=1$), for $L'=30\to1000$. With $q_{\rm near}$ at fixed $L=30$ it saturates below $U(30)$: $148<202$, resp. $67<104$.
  The split in Lemma 5.2 is necessary.
- **NC2** (wrong power): $S_{\rm box}/\Psi^\sharp_\beta(L)$, not squared, drifts upward: $26\to214$ ($\beta=0.75$), $12\to30$ ($\beta=1$).
- **NC3/NC4** (short range: $q_{1.5}$; sign-changing $q_{0.75}'$): $C^*(L)$ stays bounded, $S_{\rm asc}\le26.1$ and $\le0.96$, for $L=10\to1000$.
  This is the volume speed.

**Independent check 2: `code_audit_A/tilesum2d_check.py`** ($m=2$, grid $1/8$; output `tilesum2d_check_output.txt`). For
$\beta\in\{1.25,1.5,1.75,2\}$ and $L\in\{8,16,32,64\}$: $S_{\rm box}/I^2\in[0.61,0.78]$ and $U/I^2\in[1.42,6.05]$ (decreasing in $L$). This is
bounded above and below, including $\beta=m=2$.

**Independent check 3: `code_audit_A/capacity_check.py`** ($m=1$, $q_\beta=(1+x^2)^{-\beta/2}$; output `capacity_check_output.txt`). It
brackets the capacity $\operatorname{cap}(B(0,R))=\min\{\|\Phi\|^2:q*\Phi\ge1\text{ on }[-R,R]\}$:
- $c_{\rm up}=4R/\theta^2$ is the cost of Lemma 8.4's shift, with $\theta=\min_{[-R,R]}q*\mathbf 1_{B(0,2R)}=Q(3R)+Q(R)$ and $Q(y)=y\,{}_2F_1(\frac12,\frac\beta2;\frac32;-y^2)$.
- $c_{\rm low}=1/\mathcal E(\nu_{\rm unif})$ is the weak-duality lower bound, with
  $\mathcal E=(\pi R)^{-1}\int_0^\infty(\sin u/u)^2|\hat q_\beta(u/R)|^2du$ and
  $\hat q_\beta(\lambda)=\frac{2\sqrt\pi}{\Gamma(\beta/2)}(|\lambda|/2)^{(\beta-1)/2}K_{(\beta-1)/2}(|\lambda|)$ (sanity check at $\beta=2$: $\pi e^{-|\lambda|}$, exact).

Results for $R\in\{10,\dots,3000\}$:
- $c_{\rm up}/c_{\rm low}\in[1.44,2.57]$ for $\beta\in\{0.6,0.75,0.9,1\}$, and in $[1.58,1.97]$ for the control $\beta=1.5$.
- Both are $\asymp\Psi_\beta(R)$; for $\beta=1.5$ both are $\asymp R$. The ratios to $\Psi_\beta$ converge slowly near $\beta=m$, as the
  constructor notes for $I(L)$; the bracket $c_{\rm up}/c_{\rm low}$ is stable.
- Lemma 8.4(i): $\min_{[-R,R]}h_R\ge\int_{-R}^Rq$ holds, with ratio $\ge1.003$.
- Lemma 8.4(ii): $(|h_R'|+|h_R''|)R^\beta$ is bounded ($\le0.96$).
- Covariance asymptotics: $k(t)t^{2\beta-1}$ converges. At $\beta=0.6$ it is $17.73$ at $t=10^4$, approaching
  $2B(2\beta-1,1-\beta)+B(1-\beta,1-\beta)\approx17.90$. At $\beta=1$, $k(t)t/\log t$ takes the values $5.17,4.60,4.40,4.30$, consistent with the limit $4$.
- Negative control (wrong speed $\Psi_\beta\log R$): the normalized shift cost decays, $0.055\to0.009$ ($\beta=0.75$).

**Independent check 4: `code_audit_A/bdfz_example_check.py`** (the example in F1; output `bdfz_example_check_output.txt`). For
$p(\lambda)=1/\log(e/(1-|\lambda|))$ on $(-1,1)$, put $x=1-\lambda$ and $f(x)=1/\log(e/x)$. Integration by parts gives
$r(t)=(2/t)\,\mathrm{Im}[e^{it}K(t)]$ with $K(t)=\int_0^1f'(x)e^{-itx}dx$; the part on $[0,1/t]$ is computed through $x=e^{-s}$.
- The formula agrees with direct quadrature of $2\int_0^1\cos(t\lambda)p(\lambda)d\lambda$ to 6–7 digits at $t=3,10,30,100$.
- $2|K(t)|\log t=1.15,1.43,1.64,1.71,1.76,1.80,1.82$ at $t=10,\dots,10^7$. It increases slowly to $2$, as $|K(t)|\log t=1+O(1/\log t)$
  predicts. So $|r|$ has envelope $\sim2/(t\log t)$, which is not integrable.
- Control: $p=(1-|\lambda|)_+$ has $r(t)=2(1-\cos t)/t^2$, and envelope$\cdot t\log t$ tends to $0$ ($0.92\to0.004$).

A first version applied the oscillatory quadrature rule to $p$ itself and lost accuracy for $t\ge10^5$; the output file is from the
version above.

**Conclusion.** The numerics support Lemma 5.2 (both directions), Lemma 8.4 and the claim that the speed is the capacity order. They are
sanity checks only. As the constructor says, the lower-tail events themselves are out of reach of Monte Carlo.

## 7. LaTeX I would accept

This text is in the sheet's style, with the item number left as (N). Compared with the constructor's §13 it:
- adds the Answer-box clause and the proof in brief, which the constructor did not propose;
- defines $N^+$ and $\nu^+$;
- states the spectral normalization;
- applies F1 and F3–F5.

The optional BMW19 sentence is **not** included (R6). No new bibitem is needed. All keys used are on the sheet: NS09, NS16, BMR20, RV19,
McA26, Pri26, BDFZ20, FFM26. I checked their arXiv numbers against the downloaded sources (2605.20587, 2012.10302, 1709.06760,
1507.02017, 2601.04002), and the FFM26 title against its source. Journal data of the existing bibitems were not re-checked.

*Answer box: insert after "among them the Bargmann--Fock field on $\R^m$, for which this speed is optimal;":*

```latex
for long-range kernels, $|\partial^\alpha q|\le A(1+|x|)^{-\beta}$ ($|\alpha|\le3$) with $\frac m2<\beta\le m$, the lower tail holds in every
dimension $m\ge1$ and at every level at the speed $R^{2\beta-m}$ ($R^m/\log^2R$ for $\beta=m$), which is the exact speed when moreover
$q\ge a(1+|x|)^{-\beta}$, for instance for $q=(1+|x|^2)^{-\beta/2}$;
```

*New item, after (15):*

```latex
\item[(N)] \emph{Long-range fields: the speed of the lower tail.} Let $m\ge1$, let $W$ be white noise on $\R^m$ and $F=q*W$, where
$q\in C^3(\R^m)$ is real, $q\not\equiv0$, and $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for all $x$ and $|\alpha|\le3$, for some $A<\infty$
and $\frac m2<\beta\le m$; so (W1$_m$) and (W3) of (11) hold, but neither $q$ nor the covariance of $F$ need be integrable. Define $S$,
$N(F-\ell;U)$, $N_S(R;F-\ell)$ and $\nu(\ell)$ as in (11) (also for $m=1$), and let $N^+(F-\ell;U)$ be the number of components of
$\{F\ge\ell\}$ contained in $U$. Then $\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)$ exists, equals the supremum over
$t$, and $0<\nu(\ell)<\infty$; the same holds for $\nu^+(\ell)$, defined with $N^+$ in place of $N$, and $\nu^+(\ell)\le\nu(\ell)$. Put
$\Psi_\beta(R)=R^{2\beta-m}$ for $\beta<m$ and $\Psi_m(R)=R^m/\log^2R$. For every $\ell\in\R$ and every $\kappa<\nu(\ell)$ there are $c>0$ and
$R_0<\infty$ (depending on $\kappa,\ell,q,S$) with
\[
\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le\tfrac12e^{-c\Psi_\beta(R)}\qquad(R\ge R_0),
\]
and the same holds for $N^+(F-\ell;RS)$ and every $\kappa<\nu^+(\ell)$. If moreover $q(x)\ge a(1+|x|)^{-\beta}$ for some $a>0$ (for example
$q=(1+|x|^2)^{-\beta/2}$), then for every $\ell$ and every $\kappa>0$ there are $C,R_0<\infty$ with
$\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ge\frac14e^{-C\Psi_\beta(R)}$ for $R\ge R_0$. Hence for these kernels and $0<\kappa<\nu(\ell)$ the
lower tail has speed exactly $R^{2\beta-m}$ ($\frac m2<\beta<m$; $2\beta-m$ is the decay exponent of the covariance) and $R^m/\log^2R$
($\beta=m$), at every level. The same two-sided statement, with speed $R^{2\beta-m}$, $\frac m2<\beta<m$, holds for every centred stationary
Gaussian field on $\R^m$ with covariance $\int e^{i\lambda\cdot x}p(\lambda)\,d\lambda$, where $p\not\equiv0$ satisfies $p(\lambda)\le A|\lambda|^{2\beta-2m}$
for $0<|\lambda|\le1$, $p(\lambda)\le A|\lambda|^{-2m-7}$ for $|\lambda|\ge1$, and $p(\lambda)\ge a|\lambda|^{2\beta-2m}$ near $0$ (the upper bound
needs only the two upper bounds on $p$).
```

*Proofs in brief: insert after the paragraph for (15):*

```latex
(N): the lower-deviation step of \cite{NS09}, run on the coordinates of the white noise. Expanding $W$ in an orthonormal basis $(e_i)$
of $L^2(\R^m)$, $F$ is the limit, uniformly on compact sets in probability, of $f_y=\sum_{i\le n}y_i\,q*e_i$ with $y\in\R^n$ standard
Gaussian. Truncated counts of stable components in cubes of a fixed side survive perturbations that are small in sup norm on the cube,
and the mean bound from $\nu(\ell)=\sup_tt^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)$ and stationarity gives a set of vectors $y$ of probability
bounded below on which the truncated count exceeds $\kappa'\operatorname{vol}(RS)$, for a fixed $\kappa'\in(\kappa,\nu(\ell))$. A perturbation $q*\Phi$ with $\|\Phi\|_2\le r$ is split
at distance $R$: the far part is at most $CR^{m/2-\beta}r$ in sup norm, and by a Schur test the sum over cubes of
$\sup|(q\mathbf 1_{\{|x|\le R\}})*\Phi|^2$ is at most $C\Psi^\sharp_\beta(R)^2r^2$, $\Psi^\sharp_\beta(R)=R^{m-\beta}$ ($\log R$ for $\beta=m$), which is
sharp (take $\Phi=\mathbf 1_{B(0,R)}$ and $q=(1+|x|^2)^{-\beta/2}$). For $r=s\Psi_\beta(R)^{1/2}$ the perturbation is therefore not small on at most
$Cs^2R^m$ cubes, and Gaussian isoperimetry in $\R^n$, $n\to\infty$ at fixed $R$, gives $e^{-cs^2\Psi_\beta(R)}$; no decorrelation estimate is
used. Excursion sets: the same with stable components of $\{F\ge\ell\}$, and $\nu^+(\ell)>0$ by the positive-probability approximation of
a bump \cite[Lemma~11]{NS16} (for $m=1$, by the non-degeneracy of $(F(-1),F(0),F(1))$). The converse: the Cameron--Martin shift
$h=t\,q*\mathbf 1_{B(0,2R')}$, $R'=R\max_{\bar S}|x|$, satisfies $h\ge H$ and $|\nabla h|+\|\nabla^2h\|=O(H/R)$ on $RS$ for a suitable $t$, at cost
$\|t\mathbf 1_{B(0,2R')}\|_2^2\asymp H^2\Psi_\beta(R)$ (here $q\ge a(1+|x|)^{-\beta}$ is used). By a one-direction Cameron--Martin inequality it
suffices that $\E N(F+h-\ell;RS)\le\frac12\kappa\operatorname{vol}(RS)$, which holds for large $H$ by a Kac--Rice bound for the non-degenerate zeros
of $(G,\partial_{w_2}G,\dots,\partial_{w_m}G)$, $G=F+h-\ell$: for almost every orthonormal frame $(w_1,\dots,w_m)$ the highest point in the
direction $w_1$ of each component of $Z(G)$ is such a zero (Sard's theorem for the Gauss map). The spectral version splits the spectrum
at $|\lambda|=1/R$ instead, and shifts by the low-frequency bump $\int_{|\lambda|<\epsilon}\cos(\lambda\cdot x)p(\lambda)\,d\lambda$, $\epsilon\asymp1/R$.
```

*Credits: insert after the paragraph for (15):*

```latex
(N) is new as far as we can tell for fields with a spectral singularity at the origin, such as $q*W$ with $q$ as in (N) or covariances
$\asymp|x|^{-\alpha}$, $0<\alpha<m$: no lower-tail bound at any speed was found for them. For general fields with covariance $O(|x|^{-\alpha})$
the earlier lower-tail bounds are polynomial of order $R^{2m-\alpha+\delta}$ \cite[Corollary~1.6]{BMR20}, \cite{RV19}, void for $\alpha\le2m$,
and \cite{McA26} needs fast covariance decay. The exponential lower tails known for non-integrable covariances concern oscillating ones,
without a spectral singularity at the origin: the planar monochromatic wave (covariance $J_0(|x|)$ for the random plane wave), at
speed $R$, which is sharp \cite{Pri26}, and for $m=1$ under a bounded continuous spectral density \cite[Proposition~1.3]{BDFZ20}. The upper
bound is the lower-deviation step of \cite{NS09} (Gaussian isoperimetry), applied to the coordinates of the white noise in an orthonormal
basis, with witnesses of nodal components in cubes of a fixed side; no decorrelation, mixing or independence estimate is used (the mean
per cube comes from stationarity), and the decay of $q$ enters only through $\|q\mathbf 1_{\{|x|>R\}}\|_2\lesssim R^{m/2-\beta}$ and
$\sum_{\text{unit cubes }Q}\sup_Q|(q\mathbf 1_{\{|x|\le R\}})*\Phi|^2\lesssim R^{2(m-\beta)}\|\Phi\|_2^2$ ($\log^2R$ for $\beta=m$), which is sharp. The lower
bound is a Cameron--Martin shift of bounded height on $RS$, costing $\asymp\Psi_\beta(R)$, the order of the capacity of $RS$ in the sense of
\cite{FFM26}, followed by a Kac--Rice bound for the shifted field. For $\frac m2<\beta<m$ and $\ell\ge0$ the persistence event
$\{F>\ell\text{ on }RS\}$ costs one more factor $\log R$ \cite[Theorem~3 and Example~2]{FFM26}: the logarithm in the sharpness statement of
(11) belongs to persistence, not to the lower tail.
```

*"Still open": replace the clause "the lower tail for long-range fields ($\beta\le m$ in (W2$_m$), where speed $R^m$ can fail, by (11)): the
correct speed, which for the kernels $(1+|x|^2)^{-\beta/2}$, $\frac m2<\beta<m$, is at most $R^{2\beta-m}\log R$ by (11) (and $R^m/\log R$ for
$\beta=m$);" by:*

```latex
for long-range fields, the speed of the lower tail for kernels as in (N) without the lower bound $q\ge a(1+|x|)^{-\beta}$ and whose spectral
density is not comparable to $|\lambda|^{2\beta-2m}$ near $0$ (by (N) it is at least $\Psi_\beta(R)$; for $m\ge2$ it is $R^m$ for the
Bargmann--Fock kernel, which satisfies the hypotheses of (N), by (11)), and the order of $-\log\P\{N_S(R;F)=0\}$, which for
$(1+|x|^2)^{-\beta/2}$ lies between $R^{2\beta-m}$ and
$R^{2\beta-m}\log R$ ($\frac m2<\beta<m$), resp. between $R^m/\log^2R$ and $R^m/\log R$ ($\beta=m$), by (N) and, for $m\ge2$, (11) (for $m=1$, by
(N) and \cite[Theorem~5]{FFM26});
```

*Audit record: append to the list:* `item (N): \texttt{targets/longrange-lower-tail/AUDIT.md}`.

*"Previous results" (optional, for consistency with F1):* no change needed. The eigenfunction bullet already cites Pri26, and the $m=1$
bullet already says that the BDFZ20 lower tail "holds under much weaker assumptions".

## 8. Progress log (PT)

- 08:59 PT: started; md5 of `constructor_A.md` recorded (2069a995f42957003d5d82785736f7ad, 843 lines). Read ROLES.md, the
  constructor file, the N095 sheet and `targets/rm-lower-tail/AUDIT.md` (coordinator verdict VERIFIED).
- 09:00–09:18 PT: line-by-line check of §§1–10. Read rm-A (Lemmas 3.1–3.4, Theorem C(a), Propositions 8.1, 8.2, D, Remark 8.5) and its
  hostile audit, and ns09-A constructor and audit. Downloaded to /tmp/lraud: NS16, BDFZ20, Pri26, FFM26, FFLP23, MM25, McA26, a 2026
  preprint by Hegde. arXiv API, open citation-index and web searches (§5). md5 unchanged at 09:18.
- 09:18–09:24 PT: wrote and ran `code_audit_A/tilesum_check.py`, `tilesum2d_check.py`, `capacity_check.py`; reran `code_A/tilesum.py`
  (identical output).
- 09:29 PT: md5 unchanged. Wrote Verdict, §1 (per-claim table), §2 (required fixes F1–F5).
- 09:31 PT: md5 unchanged. Wrote §3 (remarks R1–R8) and §4 (imports). Re-read FFLP23 Theorems 1, 2, Proposition 1.1 and Conjectures.
- 09:32–09:34 PT: wrote §5 (literature and credit) and §6 (numerics).
- 09:34–09:38 PT: wrote §7 (LaTeX I would accept). Corrected my own draft of the "Still open" text: the marginal case is
  $p\asymp\log^2(1/|\lambda|)$, not a power, so I dropped that clause (R4). Added R9 (capacity of $RS$, two-sided), the §12 item-by-item
  outcome, and the list of items checked only in outline.
- 09:38–09:39 PT: wrote and ran `code_audit_A/bdfz_example_check.py` (§6, check 4), which confirms the example in F1. Checked the
  BDFZ20 Proposition 1.3 hypotheses against the source. Removed two vendor names from §5, §6 and this log. Final md5 of `constructor_A.md`:
  `2069a995f42957003d5d82785736f7ad`, 843 lines, unchanged since the start. No `__pycache__` in `code_audit_A/`. Finished.
