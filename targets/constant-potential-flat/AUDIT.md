Curated by Paata Ivanisvili

# AUDIT — target `constant-potential-flat` (N051, N052(b); 21–22 December 2026, PT)

Problems: N051 (flatness of AD-regular reflectionless measures for the `n`-Riesz transform) and N052, part (b) (Jaye–Nazarov 2019, Question 1.2(b)).

## Verdict (22 December 2026, 00:03 PT): VERIFIED — partial
Both questions are answered for `n = d-1`: every `(d-1)`-AD-regular measure on `R^d`, `d >= 2`, that is reflectionless for the `(d-1)`-Riesz transform is `c H^{d-1}` on a hyperplane. For `2 <= n <= d-2` the answer is yes for measures with one blow-down close to an `n`-plane; the general case is open. N051 and N052 stay partial.

| Statement | Hostile audit A (21 December, 23:09 PT) | Blind reconstruction A (level 1; 21 December, version of 23:46 PT) |
|---|---|---|
| Theorem 1 (codimension one: AD-regular reflectionless measures are flat) | VALID | VALID, own complete proof |
| Theorem 2 (one flat blow-down is enough, every `1 <= n < d`) | VALID | VALID, own complete proof |
| Theorem 3 (stationary potential whose infimum over the support is attained; no lower mass bound) | VALID | VALID, own complete proof (Almgren's frequency function) |
| Proposition 4 (Lipschitz stationary potential, unique up to constants) | VALID | VALID, own complete proof |
| Lemmas 2.1–2.6, 3.1, 3.2, 4.1, 5.1 and Corollary 2.5 of `constructor_A.md` | VALID | not shown to him; he proves what he needs independently |
| `d = 2` without the assumption on the infimum and without a lower mass bound, by the holomorphic function `(u_x - i u_y)^2` | correct (Section 4, item 5) | proved (Section 7.1) |

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | 1a49dee919d4feaf073ec4914068af4d | audited version 38a108a5d72ac70d57974ecd64f45e66 (22:51 PT); after that only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | b788d3655260a7b3d028cd628df54658 | finished 21 December 2026, 23:09 PT |
| `blind_statements_A.md` | a097c7e099abce1b48e74f6f8d6d3444 | level 1: definitions and statements only |
| `blind_reconstruction_A.md` | 71f21cd24cbeeb1fb0df4247ee0e3d44 | final, 21 December 2026, 23:46 PT |

No proof depends on a computation. The tests mentioned in the audit and below are not part of the proofs and are not stored here.

## The checks
- **Hostile audit A.** Every lemma checked line by line; the definition of "reflectionless" was compared with arXiv:1507.08329 (Section 2.3), arXiv:1307.1156 and arXiv:1409.8556. Tested against parallel and crossing hyperplanes, half-hyperplanes, one-sided supports, cones, two-valued harmonic functions and one-phase free boundary solutions. No mathematical fix; three fixes of wording and credit and one caution.
- **Blind reconstruction A.** All four statements proved from the statements alone; no correction needed. Only the end of the route is different; see below.
- **Third reading.** Section "Third reading of the second proof" below. The reader is the recorder; he also wrote the hostile audit (and the first check of N046). So he is independent of the author of the second proof, but not of the audit.

## How the two proofs differ
1. *Theorem 2:* the same idea (heights divided by the flatness, energy estimate, affine limit); the second proof treats measures on an `n`-plane directly, by bounded truncations and a Liouville theorem for `(-Delta)^{1/2}`, while the first regards them as measures on a hyperplane of `R^{n+1}` and uses their potential.
2. *Theorem 1:* the first proof shows that `u` is affine in a component of the complement where the slope is maximal, and then follows the distance of `u` to the functions `c + m|x.e - a|` from scale to scale; the second extends `|grad u|^2` as a subharmonic function across the support outside a closed set `S` with `H^{d-1}(S) = 0`, applies the strong maximum principle there, and follows the flatness of the support from scale to scale.
3. *Theorem 3:* Weiss's monotonicity formula in the first proof, Almgren's frequency function in the second. Neither proof uses uniform rectifiability.

## Third reading of the second proof (22 December 2026, finished 00:15 PT)
Object: `blind_reconstruction_A.md`, md5 71f21cd24cbeeb1fb0df4247ee0e3d44. The four steps named by its author as the ones to check first, each with the lemmas it uses. **No gap and no error.**

| Step | What was checked | Result |
|---|---|---|
| Lemma 1.6, first part (with 1.2, 1.3) | (1.2) and (1.3) do not depend on the set `E`; all error terms of Lemma 1.2 at a point of the support; the sign in Lemma 1.3 (`e` points to the centre of the ball); `e` is parallel to `L`; the shell has mass `>= c_0 s^n/2` because its centre lies in the support, and the slab has mass `<= C eta s^n` because the density on `L` is bounded; every shell contributes at least `eta c_0/4`, so the integral diverges | correct |
| Lemma 2.3 (with 1.4, 1.5, 2.1, 2.2, Corollary 2.4) | the claim includes `s = r`; this is no conflict with `E <= sup`, because after normalization the supremum is reached only at scales that tend to infinity. Weak limit in `L^2_loc`; the averages `h_j^rho` (error `C_R rho`, denominators bounded below near `L`); strong convergence; order of the limits `j -> infty`, `rho -> 0`, `N -> infty`; tail `N^{-1/2}`; growth `R^{n+3/2}`, which is below `R^{n+2}`, so the limit is affine; the iteration in Corollary 2.4 | correct |
| Lemma 4.1 (e)–(g) (and (a)–(d)) | (e) `N` steps of length at most `1.1\|y-q\|/N` with an error `kappa(s_N) -> 0` that is uniform in the centre; (f) the foot point, it suffices that `kappa < m_1/(1+m_1)`; (g) `v^+` and `v^-` are subharmonic, both rescalings converge uniformly, also in the strip `\|z.e\| <= kappa(s)`; the factor `s^{1-d}`; both limits are `m int chi` over the hyperplane, so the two densities agree almost everywhere | correct |
| Section 5, Step 2 (with Step 1, Lemmas 4.2, 4.3) | `s_j` is an infimum, which gives both inequalities of (5.1); `eps_2`, `delta_0`, `eps` belong to the class and do not depend on `j`; `F` is invariant under rescaling and the points `y_j'` tend to `0` inside a fixed ball; `C^1` convergence gives `\|grad v_infty(0)\|^2 = M > 0`, so `0` is a regular point of the limit; `F_infty <= M` off its singular set by continuity. So no slope is lost between the scales `rho_j` and `s_j`, however large `s_j/rho_j` is | correct |

Details that the text leaves to the reader, all routine: (i) in Lemma 2.3, `rho -> 0` needs that the limit `h` has finite energy on `B_N x B_N`; this follows from the strong convergence and Fatou's lemma; (ii) there `chi >= 0`; (iii) in Lemma 4.1(g) the quotient of the two limits may be formed because both densities are positive almost everywhere, by the lower bound `c > 0`.
Sections 3 (Proposition 4) and 6 (Theorem 3) were read again line by line as well: correct.
Tests by computer: independence of `E` in (1.2), (1.3) and the identity between the normal component of (1.2) and the form in the heights (discrete measures, exact rational arithmetic, `(d,n) = (2,1), (3,1), (4,3), (5,3), (6,5)`); the algebraic identity in Lemma 2.2; the flux identity in Lemma 4.1(g) for `d = 2, 3, 4`; the touching-ball inequality; `Delta F = 2|D^2 f|^2`. All agree.

## Fixes required by the audit (its Section 6)
| No. | Fix | Where it is done |
|---|---|---|
| F1 | coordinate functions are harmonic on the support only up to an additive constant (tests with integral zero, renormalized at infinity) | sheets N051 and N052; errata of `constructor_A.md` |
| F2 | credit: the improvement of flatness and the case of measures on an `n`-plane are, for reflectionless measures, contained in the unrefereed preprint DOI 10.83295/x64v-efgw (Proposition 6.3, Theorem 6.4, Lemma 3.3) | sheets; errata |
| F3 | credit: Theorem 3 is known in substance if `u` is constant on the support (Tavares–Terracini 2012, Lemma 6.1) | sheet N052; errata |
| F4 (caution) | items (1), (3), (4)(a) of the sheet N052 are not contained in the new theorems | they stay on the sheet; item (2) and the flatness statements in (4)(b) are marked as contained for AD-regular measures; errata |

## Known and new
- *Theorem 1:* known for `d = 2` (Jaye–Nazarov 2014). New for `d >= 3` as far as we can tell; Tolsa (arXiv:2512.14534; ICM 2026, Question 4.10) and Chen–Liu–Liu (arXiv:2609.32179) state this case as open. With Proposition 3.1 of arXiv:1507.08329 it gives another proof of the theorem of Nazarov, Tolsa and Volberg (2014), which is not used in the proof.
- *Theorem 2:* the statement is new as far as we can tell, the mechanism is not (F2).
- *Theorem 3:* known for `u` constant on the support (F3); the version with the infimum is a small extension.
- *Contained now, for AD-regular measures:* the earlier results of this project for supports that bound a UR domain or lie in a half-space (`n = d-1`), and for supports within bounded distance of an `n`-plane.

## Relation to N046 (David–Semmes problem in higher codimension, solved in a preprint of 2026)
The implication is known in one direction only. If all `n`-AD-regular reflectionless measures are flat, the David–Semmes theorem follows (arXiv:1507.08329, Proposition 3.1). Conversely, the theorem gives for such a measure uniform rectifiability (the truncated Riesz transforms are bounded by Lemma 7.1 of arXiv:1409.8556, then `T(1)`): flat tangent measures almost everywhere, and in every ball `B(x,R)` a ball `B(y,r)`, `r >= c(eps)R`, in which the support is close to an `n`-plane. The centre `y` depends on `R`; closeness to a plane at large scales around one fixed point, which Theorem 2 needs, does not follow. This is stated on both sheets.

## Remarks of the recorder that are not in the two reports
1. The paragraph on both sheets about the consequences of the David–Semmes theorem uses standard facts (bilateral weak geometric lemma: David–Semmes 1993, Part I, Theorem 2.4). Its example: the cone over a smooth compact `(n-1)`-dimensional submanifold of the sphere is a finite union of bilipschitz images of cones in `R^n`, hence uniformly rectifiable, and its flatness `E(0,R)` at the vertex does not depend on `R`.
2. For AD-regular measures Theorem 2 contains Theorems 1.1–1.3 of Chen–Liu–Liu: if `v` is the height over the plane and `A = iint |v(x)-v(y)|^2 |x-y|^{-n-1} dmu dmu < infty`, then `E(x_0,R)^2 <= C R^{-2n-2} iint_{B(x_0,R)^2} |v(x)-v(y)|^2 dmu dmu <= C R^{-n-1} A -> 0`; if `mu` is flat outside a ball, then `E(x_0,R)^2 <= C R^{-n-2}`.
3. For `d = 2` the constancy of `(u_x - i u_y)^2` is Lemma 9.2 of arXiv:1307.1156 in other words: there `C^2 = 2 kappa C` for the renormalized Cauchy transform `C` with the constant value `kappa` on the support, that is `(C - kappa)^2 = kappa^2`, and `u_x - i u_y = C - kappa`.

## Open
- N051 and N052(b) for `2 <= n <= d-2` (`d >= 4`), for measures without a blow-down close to an `n`-plane.
- Measures with `mu(B(x,r)) <= C r^n` but without a lower bound, for all `2 <= n <= d-1` (Question 4.10 of Tolsa). Theorem 3 is a statement about potentials; that reflectionless measures of this kind have such potentials is not claimed.
- N052(a) for non-integer `s` in `(1,d-1)` is not touched by this target.

## Recorded
Sheets N051 and N052 (`problem.tex`, `problem.pdf`), status partial on both; one dated line each in `catalog/openness/B_riesz.md` (P091-Q1; P092-Q2/P104-Q1).
First recorded at 00:04 PT, before the third reading in the form above was requested; the third reading changed no statement. Revised at 00:15 PT: the second proof is shorter (about 32,000 against 36,000 characters; for the end of Theorem 1 about 4,900 against 7,500), so the sheets now follow it for measures on a plane and for the end of Theorem 1. The last three steps are written out in full on the sheet N051; the first proof of this part is described there in one paragraph.
