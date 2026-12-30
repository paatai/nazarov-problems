Curated by Paata Ivanisvili

# N017 (p = 2), hostile audit of constructor_S.md (Part I) and constructor_S2.md (Part II)

Texts: `targets/two-weight-general-kernels/constructor_S.md`, md5 cc35427a79524fd69be50a4b9f8eaa2e, and `constructor_S2.md`, md5 42724b53e945be54d2a3b4ede9f43da9 (both checked). Started Tuesday 29 December 2026, 21:38 PT. I have not opened any n017_blind* file. I audited the N013 text before (`n013_audit_hostile_2.md`), so I know the method.

**FINAL, Tuesday 29 December 2026, 21:51 PT.** No check is unfinished.

## Verdict table
| Claim | Verdict |
|---|---|
| Part I, Theorem 1 (matrix measures in ℝⁿ, A₂ without hole; constant independent of b and sup\|k\|) | **VALID** |
| Part I, Corollary 2 ((H) for pairs without common point masses; doubling measures have no point masses) | **VALID** |
| Part II, (10.1)-(10.5), Lemma 9, Lemma 10 | **VALID** (two cosmetic remarks) |
| Part II, Theorem 3 and Corollary 4 ((H) for all pairs, common point masses allowed) | **VALID WITH FIXES**: one gap, the choice of L in 12.1; complete text of the fix in issue 1 |
| Theorem (cond) (a), (b), (c) of the sheet, p = 2, all pairs σ, w | **unconditional**, after the fix; no other unrefereed result is used |

## Part I, step table (every formula derived again by hand)
| Step | What I checked | Result |
|---|---|---|
| Finiteness | Hilbert-Schmidt norm ∫∫\|k\|²tr(dw dσ); cubes of side b, boundedly many partners | correct |
| (1.1), (1.2) | trace monotonicity; v(x) = σ(E)^{1/2}v′(x) for ψ depending on x | correct |
| (1.3) | \|x′−y\| ≥ ¾\|y−c_J\| on J; order n+1 | correct |
| (1.4) | only D_y k and D_x^{n+1}k used; distance of the segment [y,y′] from B(c_J,R/4) ≥ 5R/8; interpolation with h = ¼Rt^{1/(n+1)}; θ = 1/(2(n+1)) gives (ℓ/R)^{n+1/2} and η = 1/(2(n+1)²) | correct; **no mixed derivative is used** |
| 2.1-2.3 | distance K₀ to Q₀^c ≥ L/8; cubes of generation ≥ κ ≥ 4 that meet K₀ lie in Q₀; probability ≤ 8·2^iL^{−1}(ℓ(J)+2D) also for i = 1, 2, where the spacing exceeds the range of ω | correct |
| (3.2) | full A₂ (no hole); Σℓ(A)^{−2n} ≤ 2ℓ(A(y))^{−2n} | correct |
| Lemma 1 | 2ⁿ children, weight 4^{−n}: factor 2^{−n} on both sides | correct, constant 1 |
| Lemma 2 | needs a tail exponent > 2n; here 2n+1 | correct |
| Lemma 3, (3.7) | as in N013 | correct |
| Lemma 4 | θ_{P,C}(x) Borel; Σ_Cm̂_C ≤ Σ_t2^{−n(i−t)}σ̂(P)+2^{−ni}m̂_P ≤ 3m̂_P | correct |
| (4.2), (4.3) | γ = 1/(4n+2): (n+1)(1−γ)−nγ = n+½ exactly; (n+½)(1−γ)−nγ ≥ n | correct |
| Lemma 5 | exponent 2(n+½) = 2n+1 | correct |
| Lemma 6 | i₀ depends on n, κ, m only; centres of cubes C ⊂ E are at distance ≥ R from c_J; \|c_C−c_Ĉ\| ≤ √n2^{−i}ℓ(P) | correct |
| Propositions 7, 8 | (5.2); order: (5.1) first for all P₀, then Lemma 3; (5.3): (n+1)(1−γ) ≥ 1; G* of side 8·2^qR contains J∪B_{J,q} | correct |
| Section 6 | far pairs: 2^{−(n+1)q}·2^{nq}; near pairs by global tests; absorption, ‖T‖ < ∞ | correct |
| Section 7 | hole removed by dyadic subcubes, Σ_j2^{jn}2^{−2jn}; the diagonal has measure Σσ({t})w({t}); closed or half-open cubes both work | correct |

## Part II, step table (line by line)
| Step | What I checked | Result |
|---|---|---|
| (10.1), (10.2) | monotone convergence for cubes shrinking to t; holds for every t, also t ∉ D | correct |
| (10.3) | (w_tσ_{t′})(w_{t′}σ_t) ≤ C₁²𝒜_h⁴\|t−t′\|^{4n}; M = (K/C₁)^{1/(2n)}; two points in J would give 4√nℓ(J) ≤ √nℓ(J) | correct |
| (10.4) | diagonal X = Σσ_tw_t ≤ σ(G)w(G) < ∞, each term ≤ X₀ < X/3, so a greedy choice gives both parts ≥ X/3; (a₁b₂)(a₂b₁) = (a₁b₁)(a₂b₂) ≥ X²/9 | correct |
| Lemma 9, (10.5) | min ≤ (4/M²)max for t, t′ ∈ D(y), so a largest smaller s exists; N_s(y) ≥ m−1; \|s−t\| ≥ (M²/2)ℓ_s ≥ 2\|y−s\|; ℓ_s^{2n}𝒜_h²/w_s = σ_s/K; the N_t(y) are different, Σ2^{−N_t} ≤ 2 | correct |
| (11.1), ‖T̃‖ < ∞ | T−T̃ lives on 0 < \|x−y\| < h(x) | correct (0 ≤ χ₀ ≤ 1 should be said) |
| Lemma 10 | \|x−y\| < θm implies \|x−y\| < r(y)/2; cubes of 𝒮(y) have side ≥ r(y)/(4√n), so boundedly many also if t is at the boundary of J; y = t separately; Hardy condition from (10.1) and 𝒜_h | correct |
| 12.1, tree | partition, refinement, at most one new singleton per J°, ≤ 2·2^{ni} descendants | correct |
| 12.1, choice of L | "L larger than all ℓ_t, t ∈ D∩K₀ (these are bounded)": K₀ depends on L | **gap, repaired: issue 1** |
| (12.2), (12.3) | third set in (12.3): one t; σ(P)w_t ≤ C𝒜_h²ℓ_t^{2n}, Σ_{ℓ(A)>ℓ_t}(ℓ(P)/ℓ(A))^{2n} ≤ C(ℓ(P)/ℓ_t)^{2n} | correct |
| 12.3 | on supp k̃ \|x−y\| ≥ \|x−y\|_h/3; (12.4): \|x−y\| ≥ 1.5√nℓ(J) > h(x) on J°; (b): \|x−y′\|_h ≥ ½\|x−c_I\|_h | correct |
| 13.1 | the number ν(P) of children cancels in Lemmas 1, 2; Σ_Cm̂_C ≤ 2Σ2^{−n(i−t)}σ̂(P)+2·2^{−ni}m̂_P | correct |
| 13.2 | only w(J°) occurs; Σ_{J⊂S}w(J°) ≤ w{x ∈ S: h < ℓ(S)}; (10.4) for G* | correct |
| 13.3 | P°∖P[Q]°: separation by goodness or by the height h(x) ≥ ℓ(P)/2 ≥ R; discretization exact at singletons; new singletons at level i lie in a C′° of level i−1; k̃ = k on C°×I | correct |
| 13.4 | top node X₀ is Q₀′ or Q₀′∖{t}; near pairs (11.1); far pairs by (10.1) | correct |

## Issues
**1 (to be fixed; Part II, 12.1).** The sentence "L is also larger than all ℓ_t, t ∈ D∩K₀ (these are bounded, because σ_tw_t ≤ σ(K₀)w(K₀))" is circular, since K₀ = [−L/4,L/4)ⁿ depends on L; for a given L it may fail. *Text of the fix:* "There are arbitrarily large L = 2^{M₀} with ℓ_t < L for all t ∈ D∩K₀(L); only such L are used, and this is enough in 2.1. Indeed, let L be given and suppose that ℓ_t ≥ L for some t ∈ D∩K₀(L). Take the power L′ of 2 with ℓ_t < L′ ≤ 2ℓ_t, so L′ > L. If ℓ_{t′} ≥ L′ for some t′ ∈ D∩K₀(L′), then t′ ≠ t, and K₀(L′), a cube of side L′/2, contains two points of D with ℓ ≥ L′/2. This contradicts (10.3)."

## Question (5): does Theorem (cond) follow without any other unrefereed result? YES.
**(H) against Theorem 1/3.** The sheet's k_{a,b} = χ(|x−y|/a)χ(b/|x−y|)k is bounded by C₀a^{−n}, vanishes for |x−y| ≥ b and is in 𝒦(C(n,C₀,χ)) uniformly in a, b. Vector kernels: apply the theorem to each component; |T_i(p1_Q)| ≤ |T(p1_Q)|, the same for T′; the norms add up with a factor √m. Real polynomials are enough: for a real component and p = p₁+ip₂ the squares of the norms add. Closed cubes: all grids have null boundaries. The sheet's 𝒜 (sum of square roots, with holes) is comparable with 𝒜_h. So Theorem 3 is (H), with the tests for the same a, b.

**The deductions** (I read the full proofs, not only the sheet):
* *(a)* (H) and 𝒜 ≤ C𝓑₀: `two-weight-t1-corollaries/constructor_A.md`, Prop. 5.1. Steps 1-4 there use only ‖T_{a,b}1_Q‖ ≤ 𝓑₀σ(Q)^{1/2} and its transpose, so N may be replaced by 𝓑₀, as the sheet says.
* *(b)* (H), 𝓑₁ ≤ C(𝒜+𝒯) (Prop. 6.1 there, with the Hardy operator, Lemma 3.3, proved there) and 𝒜 ≤ C𝒯 (`two-weight-tests-2/constructor_A.md`, Theorem 1, n = 1).
* *(c)* (H), 𝓑_n(τ) ≤ C_ε(𝒜+𝒯)+ε‖T_τ‖ for doubling measures (Prop. 7.3, Lemmas 7.1, 7.2 there; absorption for fixed a, b) and, for Stein elliptic k, A₂^{1/2} ≤ C𝒯 (`two-weight-tests-2`, Theorem 3).

**All external results used, directly or indirectly**
| Result | Where | Refereed / classical |
|---|---|---|
| Taylor's formula; equivalence of norms on finite-dimensional spaces; Cramer's rule; spectral calculus of matrices | Part I | classical |
| Hardy's inequality with two measures (Muckenhoupt, Studia Math. 44 (1972)) | Part II, Lemma 10 | refereed; also proved in `two-weight-t1-corollaries`, Lemma 3.3(2), (3): the proof there works for r = \|y−t\| in ℝⁿ with 4^{−j} replaced by 4^{−nj} |
| Arzelà-Ascoli; weak compactness of measures; Hahn-Banach and Riesz; uniqueness of the Fourier transform (entire functions) | `two-weight-tests-2`, Lemmas 1, 6 | classical |
| Doob's inequality (dyadic, proved there) | `two-weight-t1-corollaries`, Lemma 3.3 | classical |
| [LSVW, Theorem 3.1] | formerly (H) | **no longer used** |
| [LSVW, Lemma 2.1], [S26, Lemma 3] | cited on the sheet "as in" | **credits only**: complete proofs are in `two-weight-tests-2`, Section 4 (Lemma 5 and "End of the proof") and Sections 2, 3 |

Both files have a hostile audit and a blind reconstruction on record (AUDIT.md: VALID). I read their proofs once for hidden citations, not as a new audit.

*Example for issue 1 (the condition can fail for arbitrarily large L although 𝒜_h < ∞).* n = 1, t_j = 16q^{j−1/2}, σ({t_j}) = w({t_j}) = 8q^j, j ≥ 1, q large: 𝒜_h² ≈ 1 (computed for 4 and 8 atoms), ℓ_{t_j} ≈ q^j, and every L with 4t_j < L ≤ ℓ_{t_j} is bad. So "L large" is not enough; L must be chosen as in the fix.

**2 (cosmetic; Section 11).** Say "0 ≤ χ₀ ≤ 1"; it is used for |k−k̃| ≤ |k|1_{0<|x−y|<h(x)}.
**3 (cosmetic; Lemma 10).** Muckenhoupt's inequality is used for measures with atoms and strict inequalities. Add: "The dyadic proof (`two-weight-t1-corollaries`, Lemma 3.3) applies to |x−t|, |y−t| in place of |x|, |y|." Then no reference is needed.
**4 (integration).** The proposed sheet text changes (H) only. Also to be changed: the status paragraph at the top ("Conditional on Theorem 3.1 ..."), the first lines of "Our progress", the title "[conditional on (H); p = 2]" of Theorem (cond), the paragraph after Theorem (uncond) ("conditional on (H)"), the "Consequence for p = 2, conditional on (H)" after Theorem (locA), "the conditional proof of (c)" in the credits, and "Theorem (cond) depends on a preprint that is not refereed" under the open problems.

## The points that decide the validity (own derivation)
**(a) The window for the weight.** In m̂_P the weight (ℓ(P)/ℓ(A))^b must satisfy b ≥ 2n for (3.2) (A₂ gives the kernel (ℓ+|y−c|)^{−2n} and nothing better) and b < β for Lemma 2, where β is the exponent of the tail in Lemma 5. A Taylor remainder of order d+1 gives (ℓ(J)/R)^{d+1}R^{−n}, so β = 2[(d+1)(1−γ)−nγ]. For d = n, β = 2n+2−(4n+2)γ > 2n iff γ < 1/(2n+1). For d = n−1, β = 2n−(4n)γ < 2n for every γ > 0. So for this method degree n is exactly what is needed, and b = 2n, γ = 1/(4n+2), β = 2n+1 is consistent.
**(b) (1.4) without mixed derivatives.** For F = k(·,y)−k(·,y′): sup|F| ≤ CtR^{−n} (one y-derivative) and |D^{n+1}F| ≤ CR^{−2n−1} (x-derivatives, each term alone). Landau-Kolmogorov interpolation gives |D^iF(c_J)| ≤ CR^{−n−i}t^{1/(n+1)}; the geometric mean with (1.3) keeps ℓ(J)^{n+1/2}, which still gives 2^{−nm} in (4.3), and any η > 0 is enough in Lemma 6.
**(c) The lifted A₂ condition.** With ℓ_t^{2n} = σ_tw_t/(K𝒜_h²) the atom of w at t, seen from σ_t at the distance ℓ_t, satisfies A₂ with constant K. (10.4) and (12.3) say that this holds for all cubes; only one t with ℓ_t ≥ ℓ(P) can lie in P, by (10.3). What is removed is supported in |y−t| < ℓ_t, and (10.5) shows that at a point y where several of these regions overlap the contributions decay geometrically: each inner atom s costs ℓ_s^{2n}/|s−t|^{2n} with Σ_sσ_s|s−t|^{−2n} ≤ C₁𝒜_h²/w_t, that is, a factor C₂/K.

## Numerical control (`n017_audit_code/`)
`part1_check.py`: exponents exact for n = 1,...,8; (1.4) for n = 1 on 1/(y−x)+N^{−2}sin(Nx)sin(Ny): the ratio stays ≤ 0.07 for N = 10,...,10⁴, while the same ratio with t in place of t^{1/8} grows from 0.3 to 19.
`part2_check.py` (n = 1, 1/(x−y), 33 configurations with up to three nested common atoms and dust that saturates (10.2), K = 64): separation ≥ 14.6 (needed 8); Lemma 9: norm ≤ 0.78𝒜 (bound 2); (10.4) ≤ 65 and (12.3) ≤ 85, that is, of the size of K; ‖T‖/(𝒜_h+𝓑+𝓑*) ≤ 0.38.

## Uniformity (attack point 3)
"k bounded" and "k = 0 for |x−y| ≥ b" are used only to know ‖T‖ < ∞ (‖T̃‖ < ∞), which is needed for the absorption 2δ_κ^{1/2}‖T‖ ≤ ½‖T‖ and for absolute convergence of the integrals. I followed the constants through all steps: γ, η, κ, K, M depend on n only, C on n, r, C₀. Nothing depends on b, sup|k|, L, M or the grids.

## Does this answer the question of the sheet?
It removes the condition from the main theorem for p = 2: for every non-degenerate k ∈ 𝒦(C₀) the tests on polynomials of degree ≤ n characterize boundedness (a), on the line the tests on intervals (b), for doubling measures and Stein elliptic k the tests on cubes (c). Still open on the sheet: p ≠ 2; tests on indicators for general non-degenerate kernels, n ≥ 2 and arbitrary measures; degenerate kernels.

## Credits
The statement (H) is Theorem 3.1 of Li, Shen, Volberg and Wick (arXiv:2612.32079, unrefereed), and so are the idea of polynomial tests with cancellation of order n and the scheme without energy conditions; both texts say so. The proof here is independent of theirs: averages g_P and Lemmas 1-4 instead of regular cubes; near common point masses the kernel is cut at the distance ℓ_t, whereas they remove the largest atom from each cube (their w°). For r = 1 the *theorem* is therefore not new, the *proof* is, as far as I can tell. Matrix measures in ℝⁿ: I found nothing in the searches made for N013 (29 December 2026, not exhaustive); no separate search was made for ℝⁿ. The device 3.3 is due to Culiuc and Treil, random grids to Nazarov, Treil and Volberg; both are credited.

## Not checked
The unconditional theorems of the sheet were read for hidden citations only (they have their own audits); the preprint's own proof of its Theorem 3.1; p ≠ 2.
