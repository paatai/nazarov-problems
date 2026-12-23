Curated by Paata Ivanisvili

# Audit record: `reflectionless-higher-codimension` (N051; N052, part (b); 2 <= n <= d-1)

Part 1: `constructor_A.md` (Theorems 1-7). Parts 2 and 3: `constructor_A2.md`, `constructor_A3.md` (Theorems 8-12, Proposition 13), see the second half of this file.

Target: is every n-AD-regular measure on R^d that is reflectionless for the n-Riesz transform a multiple of H^n on an n-plane? The case n = d-1 and further classes in higher codimension are in `targets/constant-potential-flat/AUDIT.md`. This target adds statements on the boundary modulo 2 of the support.

## Verdict (22 December 2026, 04:24 PT): VERIFIED — partial
The general case 2 <= n <= d-2 is open. N051 and N052 stay partial.

Notation: Σ = support, S = singular set (closed), u = potential. "Good pairs": d <= 11 or min(n,d-n) <= 3, and a few more.

| Statement | Hostile audit A (22 December, 03:53 PT) | Blind reconstruction A (level 1; 22 December, final version of 04:07 PT) |
|---|---|---|
| Theorem 1: u is subharmonic on every (n+1)-plane; if equality holds at one point off Σ, then μ is flat (all pairs) | VALID | VALID, own complete proof |
| Theorem 2: H^n(A) <= C M(Y) if A is a bounded Borel subset of Σ minus S and ∂Y = ∂[A] (all pairs) | VALID | VALID, own complete proof |
| Theorem 3: flat if {u+q > 0} is not connected on an (n+1)-plane (all pairs) | VALID | VALID, own complete proof |
| Theorem 4 (d = n+2): (i) points touched by a ball of the complement are regular; (ii) half-space theorem | VALID; the half-space part of (ii) is not new (F4) | VALID, own complete proof |
| Theorem 5 (good pairs): flat if u has an affine minorant on Σ; constant potential, cones, pinching | VALID; contained in the second part of `constant-potential-flat` (F1) | VALID, own complete proof by a different route |
| Theorem 6 (good pairs): flat if ∂[Σ] has locally finite mass; otherwise H^{n-1}(S∩B(x,r)) = infinity for all x in S, r > 0 | VALID WITH FIXES (F2: one definition) | VALID, own complete proof, shorter; μ(S) = 0 and porosity for all pairs |
| Theorem 7 (good pairs): components of Σ, of {u <= c} and of S are unbounded; descent inside S | VALID | VALID, own complete proof; H^1(S∩B(x,r)) >= r |

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | f3e1193f4bb7ba8812ba954b2bc41eb6 | audited version 155356b7b1629b2feb2654d17df8f5ab; after that only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | aeda554aed9857c67d5e91bd66410f3a | final; Section 8, item 2 was added at 03:58 PT, nothing else after 03:53 PT |
| `blind_statements_A.md` | 8ec464d61303c1550ce2b56650b7b4de | level 1: definitions and statements only |
| `blind_reconstruction_A.md` | 3b515c8de2fe4e03f2dd819b9acf6901 | final version, 04:07 PT; no correction of the statements was necessary |
| `code_audit_A/`, `code_blind_A/`, `code_A/` | | numerical checks; no proof depends on them |

## Black boxes
- Codimension one, and "one flat blow-down is enough": `targets/constant-potential-flat` (verified), `paper/flat-reflectionless-measures`, Theorems 1 and 3.
- Positivity of the quadratic form for good pairs: `targets/riesz-square-function`, Theorem 2', (5.4), (5.5), Lemma 6.1 (verified).
- Classical: Fleming 1966 (flat chains over a finite group, rectifiability of chains of finite mass), White 1999, Alt–Caffarelli–Friedman 1984 with the case of equality of Caffarelli–Karp–Shahgholian 2000.
No circular use: none of these uses the present target.

## How the two proofs differ
1. *Theorem 2.* The same idea (area-minimizing filling, mollified potential, first variation). First proof: Egorov's theorem and a separated set of points. Second proof: Fatou's lemma and Fubini's theorem.
2. *Theorems 1, 3, 4.* The same ideas. In Theorem 4(i) the second proof shows that every blow-up is flat; the first one uses one flat blow-up.
3. *Theorem 5.* First proof: the blow-downs are cones; the potential of a cone vanishes on its support; measures with constant potential are flat by the exact identity for the quadratic form; then "one flat blow-down is enough". Second proof: one exact inequality at the point x, with logarithmic cut-offs. It gives u(y) = u(x)+l.(y-x) on Σ at once, so the hypothesis holds at every point of Σ. For cones it uses a point of the unit sphere where u is minimal.
4. *μ(S) = 0.* First proof: average of the identity over Σ (good pairs). Second proof: for good pairs, touching paraboloids and Theorem 5; for all pairs, touching balls and descent of the dimension of the containing subspace.
5. *Theorem 6.* First proof: infinitely many disjoint pieces of Σ near a singular point; blow-up at a boundary point, where u would be constant on S. Second proof: if ∂[Σ] is 0 or an (n-1)-plane, then u takes only finitely many values on Σ, so Theorem 5 applies; then the same blow-up. The second proof is shorter; the sheet N051 follows it.
6. *Theorem 7.* First part the same. Second part: the second proof uses finitely many level sets below the minimum of u on S; the bound for H^1 follows from the unboundedness of the components of S.

## Third reading of the second proof (22 December 2026, 04:17–04:24 PT)
Object: `blind_reconstruction_A.md`, version of the table above, all sections. The reader is the recorder, who also wrote the hostile audit. **No gap and no error.**

| Step | What was checked | Result |
|---|---|---|
| 1.2–1.5 | the renormalized transform V(x,δ), its bound and scaling; potentials of translation invariant measures (Lemma 1.2); no holes in the graph near regular points | correct |
| 2 | trace formula; mean value inequality for the truncated integrals; equality case | correct |
| 3 | first variation with the swept-out chain; lower density of the minimizer; Fatou and Fubini; Lemma 3.1 for Borel sets without boundary | correct |
| 4, 5 | base point on the boundary of the component; strong convergence of the gradients; half-space case; diagonal argument for blow-downs of blow-downs | correct |
| 6.1–6.2 | kernel bounds; identity (6.3), compared with (7.4) of `constructor_A.md`; formula (6.4) for the scale functional J; error terms of the logarithmic cut-offs | correct |
| 6.3–6.4 | Lemma 6.2: scaling of (6.8); Σ_0 is orthogonal to l; J = 0 for the limiting cones (integration along rays, (1.6)); passage to the exact inequality | correct |
| 6.5–6.6 | local version; cones; pinching (affine potential for uniform measures) | correct |
| 7.1–7.3 | touching paraboloids; convergence of the chains; slices of [Σ] by u vanish; finitely many levels; exclusion of ∂[Σ] = [V]; finite mass; covering argument | correct |
| 7.4 | descent of the dimension of the containing subspace | correct; the same method is in Nazarov–Tolsa–Volberg (Acta Math. 213 (2014); Section 10 of arXiv:1212.5229) and in the preprint DOI 10.83295/x64v-efgw, Lemma 2.4 (both read) |
| 8 | clopen sets around bounded components; singular points of a limit are limits of singular points; descent inside S | correct |

## Fixes required by the audit (its Section 7)
| No. | Fix | Where it is done |
|---|---|---|
| F1 | overlap with the second part of `constant-potential-flat` | errata 1; on the sheets every result is stated once, in the stronger form |
| F2 | definition of the mass of ∂[Σ] in a ball | errata 2; sheet N051, before Theorem 4 |
| F3 | credit Beckenbach–Radó, Choe, Harvey–Lawson | errata 3; sheet N051 (Theorem 3) |
| F4 | half-space part of Theorem 4(ii) not new | errata 4; not on the sheets as a new result |
| F5 | μ(S) = 0 and porosity not new | errata 5; not claimed as new on the sheets |
| F6 | unions of torus orbits are excluded for all pairs | errata 6 |
| F7 | references | errata 7 |
| F8 | sheet text | errata 8; sheets N051, N052 |

All fixes are applied.

## Known and new
- *Known:* subharmonicity of the potentials on minimal submanifolds; μ(S) = 0; for Lipschitz graphs with finite H^{1/2} energy and density in a_infinity + L^2 flatness is due to Chen–Liu–Liu (arXiv:2609.32179, Theorem 1.2), for all pairs.
- *New as far as we can tell:* Theorem 2 (quantitative form), Theorem 3, Theorem 4(i), Theorem 6(a),(b),(c) in the range not covered by `constant-potential-flat`, Theorem 7. Correction (`audit_hostile_A2.md`, Section 10): flatness for Lipschitz graphs, bi-Lipschitz images of R^n and Lipschitz submanifolds follows already from Theorem D(e) of `constant-potential-flat/constructor_A2.md` (no boundary modulo 2). The examples are stated here for the first time; new in Theorem 6(b) is that the boundary is only assumed to have locally finite mass.

## Open
- 2 <= n <= d-2. For good pairs only measures with S not empty and H^{n-1}(S∩B(x,r)) = infinity for all x in S, r > 0 are left. For the other pairs (all with d >= 12) flatness is not known even if Σ is a Lipschitz graph, unless one blow-down is close to an n-plane or C_0/c_0 is close to 1.

## Remarks with one check only
1. Pairs that are not good: Theorems 6 and 7 hold for every pair (n,d) for which "u attains its minimum on Σ implies flat" is true (`blind_reconstruction_A.md`, 7.4; the case of Theorem 6(b) also in `audit_hostile_A.md`, Section 8, item 1). The sheet N051 states this as a remark on the proof, under "What remains open". *Update (22 December 2026, 23:18 PT):* checked since then: Section 8 of `paper/reflectionless-higher-codimension`, correct according to both paper audits.
2. Good pairs: H^{n-1} in Theorem 6(a) can be replaced by the integral-geometric measure I^{n-1} (`audit_hostile_A.md`, Section 8, item 2). Not on the sheets.
3. Good pairs: for bounded slopes l an error eps|y-x| is allowed in the hypothesis of Theorem 5 (`blind_reconstruction_A.md`, 10.1). All pairs: for cones the mean of u - u(0) over the measure on the unit sphere is 0 (same file, 10.2). Not on the sheets.

## Recorded
Recorded at 04:24 PT. Sheets N051 and N052 (Theorem 4 on both; the outline of the proof on N051 follows the second proof for Theorem 6 and for μ(S) = 0), status partial on both; on both sheets the reference to Proposition 8.5 of Jaye–Nazarov (2014) now has the condition that the Cauchy transform is bounded on L^2(μ); one dated line each in `catalog/openness/B_riesz.md` (P091-Q1; P092-Q2/P104-Q1).

---

# Parts 2 and 3: the singular set (`constructor_A2.md`, `constructor_A3.md`; 22 December 2026, PT)

## Verdict (22 December 2026, 04:51 PT): VERIFIED — partial
The general case 2 <= n <= d-2 stays open. N051 and N052 stay partial.

| Statement | Hostile audit (22 December, 04:41 PT) | Blind reconstruction (level 1; 22 December, final version of 04:41 PT) |
|---|---|---|
| Theorem 8 (good pairs): dim_H(S∩B(x,r)) >= n-1+α for x in S; upper Minkowski dimension <= n-α'; criterion at infinity | VALID | VALID, own complete proof, shorter |
| Theorem 9 (good pairs): Σ is one C^1 graph in B(x,c dist(x,S)) | VALID | VALID, own complete proof |
| Theorem 10 (good pairs): if a measure is not flat, there is one with a line in S on which u is linear with the smallest slope | VALID | VALID, own complete proof |
| Theorem 11 (all pairs): b μ(A) <= ∫_Y \|∇u\| dH^n if ∂Y = ∂[A] and H^n(spt Y∩Σ) = 0 | VALID | VALID, own complete proof, shorter; also in a more general form |
| Theorem 12 (good pairs): if S is invariant under a linear space W of translations along which u is affine, then u is constant along W and dim W <= n-2; Λ > λ_0 | VALID | VALID, own complete proof; ξ = 0 for all pairs |
| Proposition 13 (good pairs): slopes of u on S at typical points | VALID; known general facts, applied to S | VALID, own complete proof |

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A2.md` | 5a130abf40dcb313fb4053147b4c9cbf | audited version b8f1f851d4c02a179701dba4ddfb341c; after that only the section "Errata after the audit" was added |
| `constructor_A3.md` | bf7083f3473bd26e261346e047b244c6 | audited version 621bfc91257bb77307db801daf049e15; after that only the section "Errata after the audit" was added |
| `audit_hostile_A2.md` | ac9154d05a49ae8b9eb8226025a2ecde | parts 2 and 3; final, 04:41 PT; its Section 10 corrects the audit of part 1 |
| `blind_statements_A2.md`, `blind_statements_A3.md` | f0595527cb33a290e104120588591f0f, 7a79605872a9ff5c934f0aca40ded157 | level 1: definitions and statements only |
| `blind_reconstruction_A2.md` | 336421e2729f75ee770f61780a81d327 | parts 2 and 3; final version, 04:41 PT; no correction of the statements was necessary |
| `code_audit_A2/`, `code_blind_A2/` | | numerical checks; no proof depends on them |

## Black boxes
Part 1 (Theorems 5, 6, 7, Lemmas 3.3–3.5, 4.3, 7.6, 9.9, Proposition 9.1); Fleming 1966 and Allard 1972 (compactness); monotonicity formula for area-minimizing chains; Eilenberg's inequality (Federer 2.10.25); existence of doubling measures (Luukkainen–Saksman 1998; only in Proposition 13). No circular use.

## How the two proofs differ
1. *Theorem 8.* First proof of (b): the number of separated points is supermultiplicative; at suitable scales a limit measure would have a singular set of finite H^{n-1} measure. Second proof: balls are cut out of Σ, and the mass of the boundary modulo 2 is lower semicontinuous. The second proof is shorter; the sheet N051 follows it. (a): the same Cantor construction; for the Minkowski dimension cubes of Σ (first proof) or neighbourhoods of S (second proof).
2. *Theorem 9.* The same proof.
3. *Theorem 10.* The same idea. In the second proof descents of slope close to λ_0 are found without a blow-down, and the chains of points are replaced by curves in S parametrized by arc length.
4. *Theorem 11.* First proof: blow-ups of the minimizing chain M at boundary points are cones, and the slice of the cone by the unit sphere is projected to the tangent plane. Second proof: u is regularized by one additional dimension, and M is sliced by the distance from the tangent plane; no monotonicity formula and no varifolds are needed. The sheet N051 follows the second proof.
5. *Theorem 12.* ξ = 0 and (b): the same ideas. dim W <= n-2: the first proof finds a connected set in a cross-section of S; the second one shows that u(S) would be a null set, although it contains a half-line.
6. *Proposition 13.* The same proof (points of density).

## Third reading of the second proof (22 December 2026, 04:46–04:49 PT)
Object: `blind_reconstruction_A2.md`, version of the table above, all sections. The reader is the recorder, who also wrote the hostile audit. **No gap and no error.**

| Step | What was checked | Result |
|---|---|---|
| Lemma 1.1, 2.1 | the radii s_z; the removed mass tends to 0; the closure of the rest consists of regular points; mass of its boundary; lower semicontinuity; contradiction to Theorem 6(a) | correct |
| 2.2, 2.3 | number of points at half the radius; distances of the balls; measure of small sets; the inequality for neighbourhoods of S and its iteration | correct |
| 2.4, 3 | contraposition with 2ε and 2^{n-1}K; projections to V; compactness in Theorem 9 | correct |
| Lemma 4.1, Prop. 4.2, 4.3, 4.4 | minimum of u+λ\|y\| over S; curves as limits of polygons; equality in the triangle inequality; translations along the half-line; (1.4) with \|l\| <= L | correct |
| 5.1, 5.2 | μ as a measure on R^{d+1}; C^2 convergence at height 1; the lower bound (5.4); first variation; the limits on A and on Y | correct |
| Lemma 5.1, 5.4 | coarea formula for the distance from the tangent plane; boundary of the truncated chain; the images of dimension n+1 and of the lateral boundary vanish; mass of the slices; Fubini with the sharp density of A; order of the limits | correct |
| 6.1–6.4 | remarks; 6.3 (no condition on spt Y) follows from the same proof | correct |
| 9.1–9.4 | level sets with null singular part are cycles; finitely many values; u(S) would be a null set; semicontinuity of the Lipschitz constant; invariance in both directions after the limit | correct |
| 10 | the sets F_{a,ρ} are closed; density for a doubling measure; both one-sided slopes; blow-ups | correct |

## Fixes required by the audit
| No. | Fix | Where it is done |
|---|---|---|
| G1 | credit for the method of Theorem 8: Fraser–Howroyd–Käenmäki–Yu 2019, Balka–Orgoványi–Rutar (arXiv:2412.20594), David 2004 | errata 1 of `constructor_A2.md`; sheet N051, "Novelty and credit" (the outline there follows the second proof, which does not use this method) |
| G2 | proof for sets V of dimension at most n-1 and for planes that depend on the scale | errata 2; sheet N051, Theorem 5(i) |
| G3 | hypotheses and meaning of the weight in Theorem 11 | errata 3; sheet N051, Theorem 5(iv) |
| G4 | Theorem 10: direct statement instead of an "equivalence" | errata 4; sheet N051, "What remains open" |
| G5 | references for the blow-up at the boundary | errata 5 |
| G6 | closed and open balls in 3.4 | errata 6 |
| G7 | superseded statements | errata 7 |
| H1 | ξ = 0 follows from Theorem D(d) of `constant-potential-flat/constructor_A2.md` | errata 1 of `constructor_A3.md`; sheet N051 |
| H2 | credit for Proposition 13: Ambrosio–Gigli–Savaré 2014, Cheeger 1999 | errata 2; Proposition 13 is not on the sheets |
| H3 | Theorem 12(b): direct statement | errata 3; not on the sheets |
| H4 | notation | errata 4 |
| H5 | sheet text for n = 2 | errata 5; sheet N051, Theorem 5(iii) |
| H6 | references for doubling measures | errata 6 |

All fixes are applied.

## Known and new
- *Known:* the method of the first proof of Theorem 8 for single compact sets; the case n = d-1 of Theorem 11 (divergence theorem); Proposition 13 as a statement on Lipschitz functions and doubling measures; that Riesz potentials are p-plurisubharmonic (Harvey–Lawson, Indiana Univ. Math. J. 63 (2014), Section 10 of arXiv:1303.0437; additional credit for Theorem 1).
- *New as far as we can tell:* Theorems 8–12 as statements on reflectionless measures.

## Open
- 2 <= n <= d-2 in general. For good pairs only measures with S not empty and dim_H(S∩B(x,r)) >= n-1+α for all x in S, r > 0 are left; it would be enough to exclude an extremal measure as in Theorem 10. For the other pairs (all with d >= 12) only Theorems 1–4 and 11 and Theorems A–C of `constant-potential-flat` are known.

## Recorded
Recorded at 04:51 PT. Sheet N051 (Theorem 5; Theorem 10 under "What remains open"), sheet N052 (Theorem 4(ii), "What remains open"), status partial on both; one dated line each in `catalog/openness/B_riesz.md` (P091-Q1; P092-Q2/P104-Q1). Theorem 12(b) and Proposition 13 are not on the sheets.

## Remarks with one check only
1. Theorem 11 without the condition on spt Y: b μ(A minus Y) <= ∫ of |∇u| over Y minus Σ, for all rectifiable n-chains Y with compact support and ∂Y = ∂[A] (`blind_reconstruction_A2.md`, 6.3; read by the recorder, correct). It is on the sheet N051 as a remark on the proof. *Update (22 December 2026, 23:18 PT):* checked since then: Theorem 2(ii) of `paper/reflectionless-higher-codimension`, for every Y; both paper audits found the proof complete and correct.
2. In Theorem 12(a) the conclusion ξ = 0 holds for all pairs 2 <= n <= d-1 (`blind_reconstruction_A2.md`, 11.5; read by the recorder, correct). On the sheet N051 as a remark on the proof.
3. Good pairs: from every singular point of every measure starts a curve in S along which u decreases with slope at least λ_0 with respect to arc length (`blind_reconstruction_A2.md`, Proposition 4.2; read by the recorder, correct). In an extremal measure of Theorem 10 the set of points of S where u = -λ_0 y.e is invariant under translations by te, t >= 0 (same file, 6.2). Not on the sheets. *Update (22 December 2026, 23:18 PT):* the first sentence has been checked since then: Theorem 4(iii) of the same paper, complete and correct according to both paper audits. Nothing has changed for the second sentence and for item 2.
