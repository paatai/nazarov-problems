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
| `blind_reconstruction_A.md` | 71f21cd24cbeeb1fb0df4247ee0e3d44 | version of 21 December 2026, 23:46 PT |

No proof depends on a computation. The numerical tests mentioned in the audit are not part of the proofs and are not stored here.

## The checks
- **Hostile audit A.** Every lemma checked line by line; the definition of "reflectionless" was compared with arXiv:1507.08329 (Section 2.3), arXiv:1307.1156 and arXiv:1409.8556. Tested against parallel and crossing hyperplanes, half-hyperplanes, one-sided supports, cones, two-valued harmonic functions and one-phase free boundary solutions. No mathematical fix; three fixes of wording and credit and one caution.
- **Blind reconstruction A.** All four statements proved from the statements alone; no correction needed. The end of the proof of Theorem 1 differs: `|grad u|^2` is extended as a subharmonic function across the regular points of the support, the other points form a closed set of `H^{d-1}`-measure zero with connected complement, and the strong maximum principle replaces the discussion of the component where the slope is maximal.
- **Recorder.** The recorder is the author of the hostile audit (and of the first check of N046), so this is not a third independent check. He read the proofs of the blind reconstruction line by line and found no error.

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
