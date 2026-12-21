Curated by Paata Ivanisvili

# Eleventh-pass candidates (planning note, 2026-12-21; started 09:10 PT, finished 09:31 PT)

## Scope

Up to four precise sub-questions whose proof would be a new partial result, for constructors launched at about 09:55 PT
(about 3.5 h, then hostile audit and blind reconstruction, about 2 h; everything recordable before 17:30 PT). Target grade A, or a
well-scoped B with an A fallback. Evaluated first: the results verified since 07:50 PT (N225 item (8), N196 item (7), N095 item (15),
N094 items (5)–(6), the `ns09-lower-tail` audit, the N092 second check); then a real attempt outside the random-nodal block
(N196, N180, N162, N067, N047, N191, N100/N051/N052, N125, N141).

## Pool

**Evaluated first** (from `PROGRESS.md` after 07:50 PT and the sheets):

- N095 item (15) (`kodaira-lower-tail`): lower tail at speed d^{m/2} for real sections of L^d on every real projective manifold. The
  sheet's "Still open" list names "the upper tail at speed d^{m/2} for the real algebraic ensembles of (15)"; no upper tail at any
  exponential speed is recorded for them. This gives candidate 1.
- N094 items (5)–(6) (`algebraic-variance`, `kostlan-variance-limit`): Var N_d ≍ d^{m/2} for real algebraic ensembles, and
  n^{−m/2} Var N → 2|S^m|σ²_BF(m) for Kostlan. The sheet's "What remains" names "for real algebraic manifolds: the existence of
  lim_d d^{−m/2} Var N_d"; for Kostlan's hypersurfaces of ℝP^m it is known only for m = 2 and along odd degrees for m ≥ 3. This gives
  candidate 2.
- N225 item (8): Var ≥ cR^d at every level for long-range q∗W. The sheet's "What remains" asks for the order R^{2d−α} (covariance
  ~ |x|^{−α}), a lower bound known only in the plane (BMM22). The Cameron–Martin level-shift argument gives it in every d ≥ 3 for
  α < 2 at the levels where ν_⋆ has a sign-definite Dini derivative. This gives candidate 3 (novelty risk: BMM22 call the extension
  expected).
- N196 item (7): the natural next steps (the n ≥ 4 analogues of the t^{±2} statements of (5)(b), BS(1,2)) are discussed in Rejected 5–6.
- `ns09-lower-tail` (AUDIT.md only): the summable Cameron–Martin criterion and its converse are being revised in that folder; any
  follow-up (an unconditional converse) would overlap it (Rejected 4).
- N092 second check: single clusters and exponential concentration are the in-flight `potential-clusters`; nothing left to propose.

**Outside the block.** I read the "Our progress" and "Still open/What remains" parts of the sheets of N196, N047, N180, N067, N162,
N191, N125 and N141, and the relevant verified files of N180 (`nonsmooth-decay/constructor_B.md` §§2, 6, 8), N196
(`fiid-matchings/constructor_D.md` §6.5) and N162 (`leja-complex`, by search). None gives a grade-A 3.5 h target; the best one
(N180, the Dini threshold) is written out in Rejected 1 as a reserve.

## Sources read

**Repository.**
- `targets/ROLES.md` (in full), `targets/TENTH_PASS_CANDIDATES.md` (in full), the top of `STATE.md` (summary and in-flight list),
  `PROGRESS.md` from 07:50 PT to 09:04 PT, and `problems.yaml` (structure; ids).
- Sheets: N095 (items (8)–(15) and "Still open"), N094 ("What remains" and item (6) credit), N225 (item (8), its novelty paragraph,
  "What remains"), N196, N047, N180, N067, N162, N191, N125, N141 ("Our progress", "Still open").
- `targets/whitenoise-variance-lower/constructor_A.md` and `targets/rm-lower-tail/constructor_A.md` (lemma statements only, by
  search), `targets/whitenoise-longrange/constructor_A.md` (Theorem LR and hypotheses (H′), (D)).
- `targets/kostlan-upper-tail/constructor_A.md` v2 (md5 677e13fc…, 686 lines): summary, ledger, §3.10, §4 (Lemma K), §5 (Lemma N),
  the uses of [KL] 6.1–6.4 and 7.4, §12 headings.
- `targets/kodaira-lower-tail/constructor_A.md` (md5 0c10262f…, 1221 lines): ledger rows 2–3, §6′ (white noise, finite range),
  §7′ (local limit, decay of G_r); `blind_reconstruction_A.md` lines 498–520 and `AUDIT.md` lines 55–70 (literature on tails).
- `targets/kostlan-variance-limit/constructor_A.md` v2.1 (md5 bb7a445a…, 820 lines): summary, §§1–10 headings, §3 (rotation
  reduction), §8 (rotations R_u), §10 (antipodal bookkeeping), §11 (CLT, missing lemma B1).
- `targets/algebraic-variance/constructor_A.md` (md5 f971948f…, 978 lines): outline (§§3–8) and the frame facts of §1.
- `targets/FOURTH_PASS_CANDIDATES.md` and `targets/SIXTH_PASS_CANDIDATES.md` by search (famous and AI-claimed lists).
- None of the in-flight folders (`bandlimited-variance`, `bandlimited-lower-tail`, `potential-clusters`, `longrange-lower-tail`,
  `fiid-o2`) was opened.

**Literature** (searches of Dec. 21, 2026, 09:12–09:18 PT, web search; the arXiv API queries returned empty files, so the arXiv
pages were reached through the web search; copies in `/tmp/eleventh/`, outside the repository):
- [GW11] Gayet–Welschinger, *Exponential rarefaction of real curves with many components*, Publ. Math. IHÉS 113 (2011),
  arXiv:1005.3228. Thm 2 (m = 1): P{N_d ≥ ε(d)√d} ≤ Cd^{3/2}e^{−Dε(d)²}; Thm 1: maximal-type curves on surfaces. Not exponential
  in d at a fixed level above the mean.
- [Anc24] Ancona, *Exponential rarefaction of maximal real algebraic hypersurfaces*, arXiv:2009.11951 (J. Eur. Math. Soc. 2024).
  Thm 1.2: b_*(ℝZ_s) ≥ ad^m has probability O(d^{−∞}); Thm 1.3: near-maximal, O(e^{−c√d log d}), O(e^{−cd}) for analytic h. These
  concern counts of order d^m (Harnack scale), not (ν+ε)d^{m/2}.
- [Anc21] Ancona, *Random sections of line bundles over real Riemann surfaces*, arXiv:1806.10481 (IMRN 2021). Thm 1.1 (m = 1):
  P{|#Z − E#Z| > c(d)√d} = O(c(d)^{−k}d^{−(1+α)/2}), polynomial; it calls an exponential bound for real-analytic h "a work in
  progress" (line 50 of the copy). No publication of it was found (consistent with the `kodaira-lower-tail` blind).
- [LP] Letendre–Puchol, *Variance of the volume of random real algebraic submanifolds II*, arXiv:1707.09771 (and Letendre,
  Trans. AMS 2019): variance asymptotics d^{r−n/2} for linear statistics of the *volume*; nothing on component counts.
- [McA26] McAuley, arXiv:2601.04002 v2 (Feb. 2026): Euclidean LLN/CLT; line 356 of the copy: the covariance formula "may offer a
  route to establishing limit theorems for ensembles of Gaussian fields on manifolds" (anticipation only, already credited in N094 (6)).
- [BMM24] Beliaev–McAuley–Muirhead, arXiv:2205.09085 (Ann. Probab. 2024): Euclidean CLT, σ² > 0; nothing on manifolds.
- [BMM22] Beliaev–McAuley–Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, arXiv:1908.10708
  (Prob. Math. Phys. 2022), searched 09:22–09:25 PT: Thm 2.7 (planar) Var ≥ cR²g(1/R) at levels with a non-zero one-sided Dini
  derivative; line 513: the method "in principle works equally well for Gaussian fields in higher dimensions or on manifolds".
- [BMM25] Beliaev–McAuley–Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields*,
  arXiv:2303.07823: Corollary 2 (every d): Var ≤ cR^{2d−β}L(R) for regularly varying K of index β ∈ (0,d); line 131: outside the
  short-range case the known bounds "apply only to planar fields"; line 141 restates the planar R^{4−β}L(R) lower bound, β ∈ (0,2).
  Search phrases: "variance number of excursion set components long range correlations lower bound higher dimensions regularly
  varying covariance"; "Beliaev McAuley Muirhead fluctuations excursion sets planar Gaussian fields Theorem 2.7 Dini derivative".
- Expectation-only sources: Gayet–Welschinger arXiv:1303.3035 and 1307.5287, Lerario–Lundberg arXiv:1212.3823, Fyodorov–Lerario–
  Lundberg arXiv:1404.5349, Gayet arXiv:2104.05276 (survey; its "large deviations" paragraph lists only [GW11], [Anc24]).

Search phrases: "exponential concentration number of connected components random real algebraic hypersurface upper tail real
projective manifold"; "large deviations upper tail number of nodal components Kostlan polynomials exponential speed sqrt(d) real
algebraic sections line bundle"; "variance number of connected components random real algebraic hypersurfaces limit d^{n/2}
Bargmann-Fock real projective manifold"; "number of connected components random real algebraic hypersurfaces variance asymptotics
real projective manifold Bergman kernel nodal components limit theorem"; "arXiv 2601.04002 McAuley law of large numbers central
limit theorem".

No source was found that proves (i) an upper tail exponential in a power of d for N_d at level (ν_BF+ε)vol d^{m/2} on a real
projective manifold other than Kostlan's (item (10) of the sheet is ours), or (ii) the existence of lim d^{−m/2} Var N_d for any real
algebraic ensemble other than Kostlan's (item (6) is ours).

## Honest summary

Three candidates, not four. Ranks 1 and 2 transplant verified proofs from Kostlan's ensemble to the real algebraic ensembles of
N095 (15) and N094 (5), using Bergman-kernel inputs that `kodaira-lower-tail` and `algebraic-variance` have already set up and that
passed audit:
- rank 1: the upper tail of `kostlan-upper-tail` (N095 (10)) on every real projective manifold; with (15) it gives two-sided
  concentration at speed √d for every real algebraic ensemble;
- rank 2: the variance limit of `kostlan-variance-limit` (N094 (6)) on every real projective manifold, which also settles the even
  degrees for Kostlan's hypersurfaces of ℝP^m, m ≥ 3;
- rank 3: a short Cameron–Martin argument giving Var ≍ R^{2d−α} for long-range white-noise fields in d ≥ 3 (α < 2), at an uncountable
  set of levels (N225 "What remains").

Novelty risk: ranks 1–2 are natural transplants and a specialist may call them routine; rank 3 extends a planar result whose
authors say the method should work in higher dimensions. All three are named as open on our own sheets, and the literature
searches found no written proof. Outside the nodal block I found no grade-A target; the best reserve is the N180 Dini threshold
(Rejected 1), grade B with no A fallback. I do not pad the list with it.

## Difficulty

- **Rank 1:** medium. The new inputs are one lemma (Lemma K_X: complexified Bergman kernel in centred holomorphic charts) and the
  replacement of Gaussian by exponential off-diagonal decay in the packing sums. Everything else is §§3–12 of the Kostlan file
  with §§6′–7′ of `kodaira-lower-tail` in place of [KL] 6.1–6.4, 7.3–7.4. m = 2 first (§§3–11), then §12 for m ≥ 3.
- **Rank 2:** medium to heavy. The local part of the Kostlan proof (§§4–7) is unchanged. The global part (§3 reduction, §8 local
  convergence) loses rotation invariance and must be made uniform in the base point, with the bounds of `algebraic-variance`
  §§5–7 for domination. The fallback (ℝP^m, all degrees) keeps rotation invariance and is short.
- **Rank 3:** short. One Cameron–Martin identity, a uniform sandwich for the mean, and a Morse-event sensitivity bound built from
  the verified lemmas of `whitenoise-variance-lower`. About 3–4 pages.

None depends on an in-flight folder.

## Ranked list

| Rank | Problem | Sub-question | Grade | Expected sheet change |
|---|---|---|---|---|
| 1 | N095(b) (half) | Upper tail e^{−c√d} for N_d on every real projective manifold, m ≥ 2 (large components: e^{−cd} for m = 2); two-sided concentration with (15) | A (m = 2), A/B (m ≥ 3) | N095 half, stronger: new item (16) |
| 2 | N094 (half) | lim d^{−m/2} Var N_d = vol_g(ℝX)σ²_BF(m) on every real projective manifold; even degrees of Kostlan on ℝP^m | A/B (fallback A) | N094 half, stronger: new item (7) |
| 3 | N225 (half) | Var N_⋆(R,ℓ) ≥ cR^{2d−α} for long-range q∗W, d ≥ 3, α < 2, at every level with a sign-definite Dini derivative of ν_⋆ (uncountably many) | A (novelty risk medium) | N225 half, stronger: new item (9) |

## 1. N095(b) — the upper tail for real algebraic ensembles

**Setting** (exactly that of N095 item (15)).
- X is a smooth real projective manifold of complex dimension m, ℝX ≠ ∅; (L,h) is a real Hermitian holomorphic line bundle with
  positive curvature; ω = (i/2π)R^h and **g** = πg_ω (on ℝP^m with Fubini–Study this is the round metric of S^m/±1).
- s_d is the standard Gaussian vector of ℝH^0(X,L^d) for the L² product of h^d and ω^m/m!.
- N_d is the number of connected components of Z(s_d) ∩ ℝX; N_d^{≥δ} counts those of **g**-diameter ≥ δd^{−1/2}; Ñ_d is the count on
  the double cover X̃ of item (15). V_d := vol_**g**(ℝX)d^{m/2}, and E N_d = (ν_BF + o(1))V_d [NS16, Theorem 3].

**Sub-question (Theorem U_X).** Let m ≥ 2. For every ε > 0 and δ ∈ (0,1] there are c, C > 0, depending on (X,L,h,ε,δ), such that
for all d ≥ 1:
- (a) P{N_d > (ν_BF + ε)V_d} ≤ C e^{−c√d};
- (b) P{N_d^{≥δ} > (ν_BF + ε)V_d} ≤ C e^{−c d^{s_m}}, with s_2 = 1 and s_m = m/(2(m−1)) for m ≥ 3;
- (c) the same for Ñ_d with 2V_d in place of V_d;
- (d) consequently, with item (15): P{|N_d − ν_BF V_d| > εV_d} ≤ C e^{−c√d}, two-sided concentration at speed √d on every real
  projective manifold (Kostlan's item (10) is X = ℂP^m, L = O(1));
- (e) *optional, m = 1:* P{N_d > (1/π + ε) length_**g**(ℝX)√d} ≤ C e^{−c√d} for real zeros on a real curve (credit check needed:
  [GW11], [Anc21]; BDFZ20 and NZ24/ANW25 treat other ensembles).

The core is m = 2, parts (a) and (b). Parts (a)–(c) for m ≥ 3 are the extension.

**Why new.**
- *The sheet.* N095 has the lower tail (15) for these ensembles and the upper tail (10) only for Kostlan. Its "Still open" list
  names the upper tail at speed d^{m/2} for (15); no upper tail at any speed is recorded.
- *Literature.* The searches above found only rarefaction of near-maximal hypersurfaces at the Harnack scale d^m ([GW11], [Anc24],
  Bayraktar–Karaca arXiv:2212.02343 as cited by the `kodaira-lower-tail` blind) and polynomial deviation bounds for m = 1 ([Anc21],
  Ancona–Letendre, Ancona–Gass–Letendre–Stecconi arXiv:2501.10226). Nothing at the level (ν_BF+ε)d^{m/2}, for any m ≥ 2.
- *Honest assessment.* A transplant; the Bergman inputs are standard. The statement is new as far as we can tell.

**Route.** Rerun `targets/kostlan-upper-tail/constructor_A.md` v2 with these substitutions:
- *Fields and finite range.* Replace [KL] Lemmas 6.1–6.4, 7.3, 7.4 by `targets/kodaira-lower-tail/constructor_A.md` §6′ (white noise
  s_d(x) = W(P_d(·,x)); F_r independent on 4r/√d-separated sets; s_d = F_r + G_r) and §7′ (uniform C^{3,3} local limit on ℝX with
  error O(d^{−1/2}); Var ∂^αG_r ≤ C_Ae^{−cr}; cross-covariance of G_r ≤ C_Ke^{−c_K√d·d_X}). The O(m+1)-invariance of [KL] 6.4 is
  replaced by uniformity in the base point.
- *Lemma K_X (new; replaces Lemma K, §4).* For real centres c, c′ ∈ ℝX, holomorphic normal charts ψ_c with a holomorphic frame
  normalized at c, f_c(w) := d^{−m/2}⟨s_d, e_c^d⟩(ψ_c(w/√d)) and |w|, |w′| ≤ ρ:
  |E f_c(w)\overline{f_{c′}(w′)}| + |E f_c(w)f_{c′}(w′)| ≤ C e^{Cρ²}e^{−c√d·d_X(c,c′)} for d ≥ d_0(ρ).
  Sources: the near-diagonal expansion of the Bergman kernel at points of X, real or not (Dai–Liu–Ma 2006 Thm 4.18′; Ma–Marinescu's
  book Thm 4.1.24, as cited in (15)); the off-diagonal estimate |P_d(z,z′)| ≤ Cd^m e^{−c√d·d_X(z,z′)} (Ma–Marinescu 2015, cited in
  (15)); the real structure for the pseudo-covariance (E s(z)s(z′) is the kernel at (z, c_X z′)).
- *Lemma N_X (replaces Lemma N, §5).* Same statements (N1)–(N3), with e^{−nδ²/8} replaced by e^{−c√d·δ} in the packing sums (5.2):
  for D/√d-separated centres, Σ_k k^{m−1}e^{−cDk} → 0 as D → ∞, so the Gershgorin and Borell–TIS steps survive.
- *Unchanged or re-centred:* Proposition E_K (§6; Jensen on the complex disc of the chart around a short real arc), Proposition J_K
  and J_K^mix (§7), Corollary 8.2′ and Lemmas 10.1′, 10.2′ (§8), the decomposition and Lemmas 9.7, 9.8 (§9), Theorem A₊ (§10) and
  Theorem B′_K (§11); [CB] Lemma T (`targets/nodal-concentration-bf/constructor_B.md`, deterministic). Cells: images of cubes of side
  s/√d under a fixed finite atlas, as in (15).
- *Means.* The Kostlan file takes means from the global NS16 asymptotics plus a frame bound; here NS16 Theorem 3 as cited in (15).
- *m ≥ 3 (§12).* The face recursion runs over pieces of great k-spheres, on which f is the k-dimensional Kostlan ensemble. Replace
  them by k-dimensional coordinate faces in holomorphic normal charts; only Lemmas K_X, N_X restricted to the face, Jensen and
  Lemma T_k (§12.2, deterministic, refined Bézout for Taylor polynomials) are used there.

**Risks.**
- A step of the Kostlan file may use the Gaussian decay e^{−nδ²} at distances ≫ n^{−1/2} in a way that exponential decay
  e^{−c√d·δ} does not support (check every use of (5.2), [KL] 7.4 and B_3 of §9). If so, fallback (ii) below.
- §12 may use the identification "restriction = Kostlan on S^k" beyond the local lemmas (for instance to quote a k-dimensional
  result). Then the extension m ≥ 3 is grade B; the core m = 2 is unaffected.
- Odd d with ℝL non-trivial: use charts with real unit frames (parallel along ℝX, sign ambiguity only), as in (15).

**A fallback:** (i) m = 2, parts (a) and (b) only. (ii) If the decay step fails for general smooth h: real-analytic h, where the
Bergman kernel has Gaussian-type off-diagonal decay up to a fixed distance (the constructor must cite a precise source; this note
did not check one). Both are grade A.

**Grade A for m = 2, A/B for m ≥ 3. Sheet change:** N095 half, stronger: new item (16), "Part (b): the upper tail for real
algebraic ensembles", and in "Still open" the speed d^{m/2} stays open for (15) (as for Kostlan). **Files transplanted:**
`kostlan-upper-tail/constructor_A.md` (Lemmas K, N, Propositions E_K, J_K, §§8–12, Theorems A₊, B′_K, C, B″, Lemma T_k),
`kodaira-lower-tail/constructor_A.md` (§§6′–7′), `nodal-concentration-bf/constructor_B.md` (Lemma T). **Dependencies:** none in flight.

## 2. N094 — the variance limit for real algebraic ensembles

**Setting.** X, L, h, **g**, s_d and N_d as in rank 1, m ≥ 2. σ²_BF(m) > 0 is the Bargmann–Fock constant of [BMM24, Thm 1.2]
(variance per unit volume of the cube for the field with covariance e^{−|x−y|²/2}), as in N094 item (6); with **g**, the local
limit of s_d at scale d^{−1/2} is exactly this field.

**Sub-question (Theorem V_X).**
- (a) lim_{d→∞} d^{−m/2} Var N_d = vol_**g**(ℝX) σ²_BF(m) ∈ (0,∞).
- (b) The same limit for the number of components of ℝX ∖ Z(s_d) (by the deterministic comparison used for item (5)).
- (c) *Corollary.* For Kostlan's hypersurfaces of ℝP^m (X = ℂP^m, L = O(1), Fubini–Study) and every m ≥ 3, the limit
  vol(ℝP^m)σ²_BF(m) along all degrees; item (6) has it only along odd degrees.
- (d) *Optional:* lim d^{−m/2} Var Ñ_d = 4 vol_**g**(ℝX) σ²_BF(m) on the double cover (the deck involution in place of x ↦ −x;
  for Kostlan this is 2|S^m|σ²_BF(m), item (6)).

**Why new.**
- *The sheet.* N094 "What remains": "For real algebraic manifolds: the existence of lim_d d^{−m/2} Var N_d and a central limit
  theorem … along even d it would follow if the number of components of Z(f_d) ⊂ S^m invariant under x ↦ −x had variance
  o(d^{m/2})". Item (5) gives only the order d^{m/2}; item (6) only Kostlan.
- *Literature.* [LP] and Letendre (2019) treat the volume; [McA26] §2.5 anticipates manifold limit theorems without proof;
  [BMM24] is Euclidean; Gayet–Welschinger and Lerario–Lundberg give expectations. Nothing on Var N_d for X ≠ ℂP^m.
- *Honest assessment.* The jump-localization and Palm-uniqueness parts are verified for Kostlan and are local. The new work is the
  loss of rotation invariance.

**Route.** Rerun `targets/kostlan-variance-limit/constructor_A.md` v2.1 (Theorem A, §§3–9):
- *§3 (signed two-point formula).* The finite-n identity Var N = ∫_0^1 Φ′ and the discriminant structure are already written for
  real algebraic ensembles in `targets/algebraic-variance/constructor_A.md` §6 (the discriminant and the pivotal identity; Δ_reg,
  the map p(ξ), real unit frames parallel along ℝX). The rotation reduction of §3 (F5) is replaced by an integral over the base
  point p ∈ ℝX; the limit integrand (Palm BF fields) does not depend on p.
- *§§4–7 (local graphs, localisation, Palm regularity Lemma 6.1, at most one unbounded component of the Palm BF field via Severo's
  theorem and Cameron–Martin).* Local or Bargmann–Fock level: unchanged. On ℝX there is no antipodal copy: off the diagonal,
  |P_d(x,y)| ≤ Cd^m e^{−c√d·d_X(x,y)}, so the jump equals the local jump in a ball of radius R (factor 1, not 2) on the good event.
- *§8 (local convergence).* The rotations R_u are replaced by the uniform near-diagonal Bergman expansion (Dai–Liu–Ma Thm 4.18′;
  Ma–Marinescu Thm 4.1.24) in the rescaled charts of `algebraic-variance` §3, or the uniform C^{3,3} local limit of
  `kodaira-lower-tail` §7′; convergence of the conditioned (Palm) local fields uniformly in p ∈ ℝX.
- *§9 (dominated convergence).* The n-uniform bounds of `kostlan-variance` §§6–7 are replaced by `algebraic-variance` §5 (uniform
  one- and two-point non-degeneracy) and §7 (two-point bound, which gives Var N_d ≤ Cd^{m/2}); far pairs (distance ≫ d^{−1/2})
  are handled by the same two-point bound.

**Risks.**
- Uniformity in p of the Palm convergence (§8) and of the domination (§9). Both come from uniform Bergman asymptotics, but the
  constructor must state the exact uniform form used.
- The good event of §9: on a general ℝX the local jump must still determine the global jump; check that §9.1 uses only the ball
  B(p,R) and the uniqueness of the unbounded component of the limit field, not the topology of S^m.
- Odd d with ℝL non-trivial: N_d is defined through real unit frames (sign ambiguity only), as in (5) and (15).

**A fallback (grade A):** part (c) alone. Run §§3–9 for the count N_{ℝP^m} on ℝP^m directly, keeping rotation invariance: the
singular points form antipodal pairs on S^m, i.e. single points of ℝP^m, so the factor 2 of §5 becomes 1 and Proposition C (the
self-antipodal bookkeeping, which fails for even n, m ≥ 3) is not needed.

**Grade A/B; fallback A. Sheet change:** N094 half, stronger: new item (7), the variance limit on every real projective manifold
(and the even degrees of item (6)'s ℝP^m statement); "What remains" keeps only the CLT and effective constants for real algebraic
manifolds. **Files transplanted:** `kostlan-variance-limit/constructor_A.md` (Theorem A; §§3–9, Lemma 6.1, §7), `algebraic-variance/
constructor_A.md` (§§3, 5–7), `kodaira-lower-tail/constructor_A.md` (§7′). **Dependencies:** none in flight.

## 3. N225 — super-volume variance for long-range white-noise fields in dimensions d ≥ 3

**Setting.** d ≥ 3, F = q∗W on ℝ^d with q real, q ∈ C³, |∂^αq(x)| ≤ A(1+|x|)^{−β} for |α| ≤ 3, β > d/2 (the hypothesis (H′) of
N225 item (8)), q ≢ 0. K = q∗q̃ with q̃(x) = q(−x), so K(x−y) = E F(x)F(y). For ℓ ∈ ℝ and ⋆ ∈ {LS, ES}, N_⋆(R,ℓ)
counts the components of {F = ℓ} (resp. {F ≥ ℓ}) contained in the open cube (−R/2,R/2)^d, and ν_⋆(ℓ) := lim_t t^{−d}E N_⋆(t,ℓ) = sup_t t^{−d}E N_⋆(t,ℓ) (superadditivity; no decay needed,
as in `rm-lower-tail` Lemma 6.1). Low-frequency hypothesis (LF): for a fixed bump ψ ≥ 0, ∫ψ = 1, ψ_T := T^{−d}ψ(·/T),
σ_T² := ∫∫ψ_T(x)ψ_T(y)K(x−y)dxdy satisfies σ_T² ≥ c_0T^{−α_K} for T ≥ 1 with some α_K ∈ (0,2), and for some λ ≠ 0 and all |x| ≤ T,
|(K∗ψ_T)(x) − λσ_T²| ≤ Cσ_T²|x|/T and |∇(K∗ψ_T)(x)| ≤ Cσ_T²/T. Example: q = (1+|x|²)^{−β/2} with d/2 < β < d/2 + 1, where
K(x) ~ c|x|^{d−2β}, α_K = 2β − d. More generally, (LF) holds, with c_0T^{−α_K}L(T), when K is regularly varying of index α_K ∈ (0,2).

**Sub-question (Theorem S).**
- (a) At every level ℓ where ν_⋆ has a sign-definite one-sided Dini derivative (for instance D⁺ν_⋆(ℓ) < 0, or D₊ν_⋆(ℓ) > 0), there
  are c > 0 and R_0 with Var N_⋆(R,ℓ) ≥ cR^{2d−α_K} for R ≥ R_0 (cR^{2d−α_K}L(R) in the regularly varying case).
- (b) Such levels exist; in fact {ℓ : D⁺ν_⋆(ℓ) < 0} is uncountable, because ν_⋆ is continuous, positive somewhere and tends to 0 as
  ℓ → +∞ (by Zygmund's lemma, a continuous function with D⁺ ≥ 0 off a countable set is non-decreasing).
- (c) If K is regularly varying of index α_K ∈ (0,2), then with [BMM25, Corollary 2] (Var ≤ cR^{2d−α_K}L(R)): Var N_⋆ ≍
  R^{2d−α_K}L(R) at these levels. This is the order of the variance asked for in N225 "What remains" ("for long-range white-noise
  fields, the order of the variance"), for α_K < 2 and these levels.

**Why new, and the novelty risk.**
- *The sheet.* Item (8) gives R^d at every level; "What remains" asks for the order R^{2d−α}, known as a lower bound only in the plane
  ([BMM22, Thm 2.7] with [BMM18, Cor. 1.19], isotropic kernels with a spectral singularity, levels |ℓ| > √2/χ). The novelty paragraph
  of (8) records that McAuley's survey [McA26, §1.1] states the two-sided bound in every dimension, citing only the planar [BMM22].
- *Literature.* BMM22 (arXiv:1908.10708, Prob. Math. Phys. 2022) is planar; the end of its §2 says the method "in principle works equally well
  for Gaussian fields in higher dimensions or on manifolds" (line 513 of the copy). BMM25 (arXiv:2303.07823) has only the upper
  bound in d ≥ 3 (Corollary 2). No written d ≥ 3 lower bound of super-volume order was found.
- *Honest assessment.* New as written in d ≥ 3, but a referee may call it expected (BMM22 said so). Its value for the sheet: it
  settles the order of the variance for α_K < 2 at a large set of levels, in every dimension, with no isotropy.

**Route** (short; no transplant of a long file):
- *Cameron–Martin identity.* Y := ⟨W, q̃∗ψ_T⟩, T = κR; then Cov(F(x),Y) = (K∗ψ_T)(x), Var Y = σ_T², and for every s ∈ ℝ and
  Φ ∈ L², E Φ(F + sh) − EΦ(F) = E[(Φ−EΦ)(e^{sY/σ_T²−s²/(2σ_T²)} − 1)] ≤ √Var Φ·√(e^{s²/σ_T²}−1), with h := K∗ψ_T/σ_T². No smoothness
  of Φ is needed. Take Φ = N_⋆(R,ℓ), s = σ_T.
- *Level shift.* On the cube, h = λ + g with ‖g‖_{C¹} ≤ C/κ. The Morse-event sensitivity bound E|N_⋆(F + u) − N_⋆(F + u′)| ≤
  CR^d‖u − u′‖_{C¹} for deterministic C¹ perturbations (one surgery changes N_⋆ by at most one; Kac–Rice for the
  1-parameter family, in the bulk and on the faces) reduces F + σ_T h to the level ℓ − λσ_T, up to O(R^dσ_T/κ). Inputs: Lemmas 5.1–5.4
  and 7.1–7.2 of `targets/whitenoise-variance-lower/constructor_A.md` (tangency lemma, components meeting a box, multi-point jump
  lemma, tangency points) and the genericity Lemmas 6.1–6.3; Lemma 3.3 of `rm-lower-tail` (Bulinskaya, uniform in the level).
- *Sandwich, uniform in the level.* E N_⋆(R,ℓ) = R^dν_⋆(ℓ) − O(R^{d−1}), uniformly for ℓ in compacts (superadditivity gives ≤;
  components of a cube of side mR not inside one subcube meet the subcube faces, counted by Kac–Rice on the faces, which gives ≥).
- *Conclusion.* √Var N_⋆(R,ℓ) ≥ c[R^d|ν_⋆(ℓ−λσ_T) − ν_⋆(ℓ)| − CR^dσ_T/κ − CR^{d−1}] ≥ c′R^dσ_T, by the Dini condition (for all small
  shifts of the right sign), κ large, and R^{d−1} = o(R^dσ_T), which is exactly α_K < 2.
- *Positivity and continuity of ν_⋆.* Continuity from the uniform sandwich and the continuity of ℓ ↦ E N_⋆(R,ℓ); ν_⋆ → 0 as ℓ → +∞
  by counting critical points above ℓ. Positivity: Proposition 8.1 of `rm-lower-tail` (NS16 barrier) gives ν_LS(ℓ) > 0 at every
  level under (W1_m), (W3) only, and both hold under (H′). For ⋆ = ES the constructor adapts it, or states (a) for LS only.

**Risks.**
- α_K ≥ 2 (possible only in d ≥ 3) is not reached: the boundary term R^{d−1} beats R^dσ_R. Not claimed.
- The sensitivity bound must count every change of N_⋆ along the path u ↦ F + u (bulk and boundary strata); the multi-point jump
  lemma of `whitenoise-variance-lower` does this for one bump, and the constructor must state the path version.
- (LF) must be checked for the example (an elementary Abelian/Tauberian computation for K ~ c|x|^{d−2β}).

**A fallback (grade A):** the example class q = (1+|x|²)^{−β/2}, d/2 < β < d/2 + 1, at the levels of (b), cubes only.

**Grade A (short), novelty risk medium. Sheet change:** N225 half, stronger: new item (9), the super-volume lower bound in d ≥ 3
and the order R^{2d−α_K} at these levels for α_K < 2; "What remains" narrows to α_K ≥ 2 and the remaining levels. **Files
transplanted:** `whitenoise-variance-lower/constructor_A.md` (Lemmas 5.1–5.4, 6.1–6.3, 7.1–7.2), `rm-lower-tail/constructor_A.md`
(Lemmas 3.3, 6.1, Proposition 8.1), `whitenoise-longrange/constructor_A.md` (setting (H′)). **Dependencies:** none in flight; it does
not touch `longrange-lower-tail` (lower tails, not variance).

## Rejected

1. **N180, the Dini threshold (outside the block; reserve, grade B, no A fallback).** Statement: A bounded self-adjoint, γ < 1,
   𝒢 ∈ C¹, 𝒢(0) = 0, sup‖D𝒢‖ ≤ γ, and D𝒢 has a modulus ω on bounded sets with ∫_0 ω(r) dr/r < ∞ (Dini); then every bounded weak
   solution of (Ax)′ = −x + 𝒢(x) is locally Lipschitz. Sheet item (vii) needs a Hölder modulus; example (v) has ω(r) ≍ (log 1/r)^{−1/2};
   the sheet lists "the weakest modulus of continuity of D𝒢 that forces Lipschitz solutions" as open, and
   `nonsmooth-decay/constructor_B.md` §8 conjectures the sharp square-Dini condition ∫ω² dr/r < ∞ (B6). Why not launched: the
   verified proof of (vii) (Theorem B2, frozen multipliers in L^p, then β > 1/p) gives nothing for logarithmic moduli, as §8 says;
   a Dini proof needs a new scale-by-scale argument (one factor 1 + Cω(2^{−k}) per dyadic time scale), which is not written
   anywhere in the repository. No literature search was done for it.
2. **N162, the separated Key Lemma on two circles (outside the block).** `leja-complex` shows the separated Key Lemma fails on the
   disc and needs exponent ≥ L on the centre plus L circles; two circles are "untouched". But no single Möbius map straightens two
   circles (NOTE (e)), the real Key Lemma of Andrievskii–Nazarov is a multi-scale induction that would have to be redone for two
   components, and no lemma-level route exists in the files. Grade C in 3.5 h.
3. **N225, the long-range variance for α_K ≥ 2 (d ≥ 3), or at every level.** In the level-shift argument of rank 3 the boundary
   term R^{d−1} of the sandwich dominates R^dσ_R when α_K ≥ 2, and levels where ν_⋆ has zero Dini derivatives are not reached
   without differentiability of ν_⋆. Rank 3 takes the part that the argument reaches. The rest needs a new idea. Grade C.
4. **`ns09-lower-tail` follow-ups** (an unconditional converse: no bounded spectral density ⇒ no volume speed): overlaps the revision
   now running in that folder.
5. **N196, n ≥ 4 analogues of the t^{±2} statements of (5)(b)** (Theorems D′, D″, Corollary D‴ of `fiid-matchings/constructor_D.md`
   for ℤⁿ ⋊_ρ ℤ with det(I − ρ) odd). Open on the sheet. Deferred: item (7) needed groups of four cosets for Φ₁₂, so the four-phase
   t² argument must be redone with groups of four; and the method overlaps the in-flight `fiid-o2` (exponent-±2 elements c = (w,2) in
   n = 2). Launch after `fiid-o2` reports. Grade B.
6. **N196, BS(1,2) with {a^{±1}, t^{±1}}** (smallest uncovered example). Non-bipartite (relator of length 5). The cosets of ⟨a⟩ are
   lines arranged in the 3-regular Bass–Serre tree; a matching with finitely many t-edges per line would select a point of each
   ⟨a⟩-coset measurably, which is impossible for a measure-preserving free ℤ-action. A new idea is needed. Grade C.
7. **N067(b), the order of P⁰{M > m}.** M ≥ N forces ≳ N/2 ascending separatrices into one maximum, most of length ≳ √N; turning
   this into e^{−cN^κ} needs a many-curve version of the NSV long-curve theorem. Grade C.
8. **N047 on spheres, 1 ≤ s < m−1:** the stereographic reduction of item (F) leads to the planar maximum principle for s < m−1 in
   ℝ^m, which is the open problem itself.
9. **N191, an explicit pair (e.g. a = 1/8, b = 8^{−(1+√5)/2}):** needs lim inf E(a^n) < ∞ along a single rotation orbit; the
   transversality method of item (7) is almost-everywhere only. Grade C.
10. **N100/N051/N052:** the missing lemma (s-reflectionless measures with ν(B(x,r)) ≤ Cr^s vanish, non-integer s) is
    research-level. **N125** (range 2 ≤ l < εn) and **N141** (FD-Q3, N142): no tool from this run applies.
11. **Kostlan or real algebraic upper tail at the full speed d^{m/2}:** needs Lemma U_K (open, as for Bargmann–Fock).
12. **CLT for real algebraic ensembles:** needs the missing lemma B1 of `kostlan-variance-limit` §11. Not 3.5 h.
13. **Not opened, not proposed:** famous problems (fourth-pass list), the AI-claimed problems (N032, N038, N063, N086, N122, N169,
    N186, N197, N200, N201, N213), and the in-flight folders.

## Notes for the coordinator

1. **Launch order.** Rank 1 first (core m = 2; the constructor reads `kostlan-upper-tail` §§3–11 and `kodaira-lower-tail` §§6′–7′
   before writing). Rank 2 second, with the explicit instruction to secure fallback (c) (ℝP^m, all degrees) before the general X.
   Rank 3 is short and cheap. Launch it if a slot is free, with the instruction to state the novelty caveat (BMM22 end of §2, McA26
   §1.1) in the write-up. If capacity is short, launch only rank 1.
2. **Overlap flags.** No candidate touches the in-flight folders. The three use different files and can run in parallel. Rank 2
   overlaps nothing in `bandlimited-variance` (Laplace band-limited ensembles, not Bergman kernels). Rank 3 is a variance lower bound
   for long-range fields. `longrange-lower-tail` (lower tails of the count) is a different statement, but the coordinator should
   confirm that the two write-ups do not share a target folder.
3. **Blind reconstructions.** Rank 1: rebuild Lemma K_X and the decay replacement in (5.2), then Theorem A₊ for m = 2 at level 2 if
   needed. Rank 2: rebuild the base-point uniformity of §8 and the factor 1 in the localisation. Rank 3: rebuild the Cameron–Martin
   bound and the final inequality from the statement alone (it is half a page), then the sensitivity bound.
4. **Literature findings to act on regardless of launches.**
   - (i) BMM22 (arXiv:1908.10708), end of §2: "in principle works equally well for Gaussian fields in higher dimensions or on manifolds".
     The N225 novelty paragraph for (8) cites BMM22 and BMM25 but not this remark. It does not change (8), which is a different
     statement, but any d ≥ 3 super-volume claim (rank 3) must quote it.
   - (ii) [McA26] line 356 is the exact place where manifold limit theorems are anticipated; N094 (6) credits §2.5, which is
     consistent.
   - No source found changes any recorded status. [Anc21] is already cited on N095.
5. **Expected sheet changes.** N095 half, stronger (new item (16)); N094 half, stronger (new item (7)); N225 half, stronger (new item
   (9)). No disk colour changes.
