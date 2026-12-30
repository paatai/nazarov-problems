Curated by Paata Ivanisvili

# N121: hostile audit of centres-all-dimensions/constructor_A.md (Theorems 1–4) and of HIGHER_1.md, version 3, Part A (d = 3)

g = c(K), b = c(∂K), s Steiner point, i an incentre, o circumcentre. All dates: 30 December 2026, Pacific time. Started 00:51; Part 1 finished 00:57 (additions 01:23), Part 2 01:49, Part 3 02:21, Parts 4 and 5 02:57.

| Part | Object | Verdict |
|---|---|---|
| 1 | Theorem 1: s,b, mean width, d ≥ 5, constant (d−2)/(2dγ_d) | **VALID** |
| 2 | Theorem 2: s,b, mean width, d = 4, constant 3π/16 | **VALID** (computer-assisted; confirmed by an independent program) |
| 3 | Theorem 3: s,i relative to R and D: (a) two-sided bounds, all d ≥ 3; (b) exact suprema, 3 ≤ d ≤ 7 | **VALID** (the numerical step also by hand). Lemma 3.1 proves Durocher's Conjecture 4.23 (2006): credit text in Part 3, issue 1 |
| 4 | HIGHER_1.md, version 3, Theorem A: s,b, mean width, d = 3, constant ⅓ | **VALID** (computer-assisted; confirmed by an independent program) |
| 5 | Theorem 4: (a) s,Y; (b) s,o; (c) b,o; (d) d → ∞ | (a), (b), (c) **VALID**; (d) **VALID WITH A SMALL FIX** (an error term O(ε²) must be O(ε); text in Part 5, issue 1) |
| 6 | table of the ten pairs and four sizes, d ≥ 3 | settled/open: d = 3: 30/10; d = 4–7: 29/11; d = 8–11: 27/13; d ≥ 12: 28/12 |

Versions: Part 1 was made with md5 f9355ca021095b1c34d166513419b003, Part 2 with 210f01a83d02651a7319c37bd56b54f2, Part 3 with 85a3d84f85a0d7c4b728606bafe0049c, Part 5 with 110c46b3469b8ddb76b5571d6a56e3fc. By diff every version contains the audited sections of the earlier ones without a change in the mathematics.

# PART 1: Theorem 1 (d ≥ 5)

## Verdict
**Theorem 1: VALID.** For every d ≥ 5 and every convex body K ⊂ ℝ^d, |s(K)−c(∂K)| < ((d−2)/(2dγ_d))·w̄(K), and the constant is best possible. For d = 5 the constant is 4/5. No computer is needed; the numbers for d = 5 are a pocket calculator check, and I confirmed them with intervals. No fatal issue, nothing that has to be repaired.

## Issues (all cosmetic)
1. 1.6, d = 5, Case 1: 1+f+f²+f³ ≥ 3.7646 follows from f⁴ ≥ 0.8483 (f ≥ 0.9597), not from the rounded f ≥ 0.9596. *Text:* "f ≥ 0.9597, and D(h)/ϱ_m ≥ 0.2(0.6·3.7646−0.2367) > 0.404". (With 0.9596 the sum is ≥ 3.7640 and the result is still > 0.404.)
2. 1.3: say that both signs are needed. *Text after (1.2):* "Here κ′ > 0 and c_* > 0; the first one makes the weight in 𝒜 positive, the second one is used when (1.4) is inserted."
3. The introduction to Theorem 1 refers to "Section 2" for d = 4; this section did not exist in the audited version. (Settled: it is in the later version.)
4. Lemma 1.1 needs a credit. *Text after the lemma:* "This is Theorem t:more (a) of the sheet for a lowest point p; we give a direct proof. For d = 2, 3 compare Gy. v. Sz.-Nagy, Schwerpunkt von konvexen Kurven und von konvexen Flächen, Portugaliae Math. 8 (1949), 17–22; for the centroid of K the analogous inequality is due to Minkowski and Radon."

## Line by line
| Step | What I checked | Result |
|---|---|---|
| (0.1), (Q1)–(Q5) | normalisations; (Q2) used in ℝ^d for \|∂K^y\|^{1/n}, in ℝ^n for p^{1/(n−1)}; (Q3), (Q4) in ℝ^n | correct |
| Lemma 1.1 | p+(y/W)(K−p) ⊂ K_{≤y}; surface of K_{≤y} = part of ∂K plus the cut; ⟨p,e⟩ = −h_K(G)/\|G\|, W\|G\| = h_K(G)+h_K(−G) | correct; equality for cones with the apex p (simplices at facet normals, 40 digits) |
| 1.2, (1.1) | χ_± ≥ 0, nonincreasing; ∫₀^∞(t−κ)tφ = 1/d | correct |
| 1.3, (1.2) | Chebyshev with ∫tφ = √(2/π)∫φ; −G′ has the law of G′; ∫₀^∞φE\|tu+G′\| = ½E\|G\|; c_*, D_*, κ′ | correct |
| 1.4, (1.3)–(1.5) | signs of τ; D(h) ≥ 0 and increasing in f; (1.5) also for a ≠ 0 | correct |
| (1.6), (1.7) | Q ≤ ϱ_m/n; T−hⁿ/T^{n−1}+1−T ≥ 1−h for h ≤ T; monotone in \|∂K^h\| | correct |
| (1.8), (1.9) | weights c₁, c; 𝒯(α) derived again | correct (against a one-dimensional integral: 10⁻¹⁷) |
| (1.10)–(1.12) | c_*+D_* = C_*; T ≤ 1 gives ϱ_m ≤ ϱ̄; ξ/(1−ϱ̄(0.6−ξ)) increases with ξ; h = 0.6ϱ_m < T, h < 1 | correct |
| d ≥ 6 | 𝔞/c ≤ d/n² ≤ 0.24; ℓ(0.6) < 1, so the power n−1 ≥ 4 may be replaced by 4; (0.534n−0.155)/(n+1) increases | correct for all d ≥ 6 |
| d = 5 | both cases, from the definitions | D(h)/ϱ_m ≥ 0.4046 > 0.3172 and ≥ 0.2831 > 0.1521 |
| sharpness | cones: s → u/2, c(∂K_ε) → u/d, w̄ → γ_d | correct |

## Decisive points, own derivation
**(a) Lemma 1.1.** Let e = −G/|G| and let p be a lowest point of K in the direction e, W the width. The homothetic copy p+(y/W)(K−p) lies in K below the height y; by monotonicity its surface area (y/W)^nS is at most |{x ∈ ∂K: height ≤ y}|+v_e(y). So |{height > y}| ≤ S(1−(y/W)^n)+v_e(y), and integration over 0 < y < W gives ⟨b−p,e⟩ ≤ W(1−1/d)+Q. This holds for every direction, so it may be averaged over G′. The averaged inequality bounds the upper side χ₊ by nχ₋; this use of the lemma is the new idea.
**(b) Why d = 5 works.** For d = 5 κ = 0.752 < √(2/π) = 0.798, so near the apex the weight t−κ has the wrong sign; the proof of Theorem B in HIGHER_1 stops there. By Chebyshev's inequality only Δ = 0.0459 times ∫φχ₊ is lost. By (a) this costs 4Δ in κ, 9 % of the factor of β−1/d and D_*Q ≤ 0.061ϱ_m. After this c₁ = 1.284 is still larger than C_*/n = 0.288, so T > 1.37ϱ_m, and the cut at 0.6ϱ_m gives the contradiction.
**(c) Case distinction in 𝔞.** (1.10) contains 𝔞 twice: a large 𝔞 makes ℓ, ϱ̄ and A larger (worse), but it also lowers the admissible D(h)/ϱ_m to (C_*/n−𝔞)/c_*. One case would not be enough: with 𝔞 ≤ 0.28815 alone D(h)/ϱ_m ≥ 0.283 does not contradict 0.317. With the cut at 0.15 both cases have a reserve.

## Tests (folder n121_d5_audit_code; floating point except the first)
- `theorem1_intervals.py`: all numbers with intervals from the definitions; 6 ≤ d < 400 also directly, no exception. For d = 4 the hypotheses of 1.6 fail for h = 0.3ϱ_m, 0.45ϱ_m, 0.6ϱ_m, 0.8ϱ_m (C_*/n = 0.457, c₁ = 0.727): the method as it stands does not give d = 4.
- `theorem1_examples.py`: 5119 sheared bodies {|x′−ya| ≤ r(y)} in d = 5, 6, 8, many of them thin: (1.2), (1.4)–(1.9) and the theorem in both directions, no violation (the only negative values, ≥ −4·10⁻⁴ in (1.9), are the error of the quadrature); Lemma 1.1 for 83581 polytopes in ℝ⁵.
- Search over concave profiles in audit 3 (d = 5): largest quotient/constant 0.995, reached by thin cones.

## Closing paragraphs
**Bearing on the sheet.** The entry s(K), c(∂K) relative to the mean width is now settled for all d ≥ 5, and for d = 2 (other constant) and d = 3 (HIGHER_1.md, version 3). For d = 4 see Part 2. For d ≥ 6 the text is a second, shorter proof of Theorem B of HIGHER_1.md; both use the cut of the surface below a small height, but the treatment of the apex side is different.

**Novelty and credit.** In the searches for audits 2 and 3 and in one more search (30 December 2026) I found no earlier result on this pair relative to the mean width in dimension ≥ 3. **Lemma 1.1 is not new in this project:** it is Theorem t:more (a) of the sheet for a lowest point p (there with the additional term −dist(p,∂K) and another proof), and Sz.-Nagy (Portugaliae Math. 8 (1949), 17–22) proved for d = 2, 3 the consequence that c(∂K) lies between w/(2d) and (2d−1)w/(2d). For the centroid of K the analogous inequality h_K(G) ≤ d·h_K(−G)+(d+1)⟨c(K),G⟩ is due to Minkowski and Radon. New is the use for all directions at once (issue 4).

# PART 2: Theorem 2 (d = 4)

Started 01:33 PT, finished 01:49 PT. Audited: constructor_A.md md5 210f01a83d02651a7319c37bd56b54f2, Section 2; thm2_region1.cpp e47a3e41…, thm2_region2.cpp fc67412b…, ivl.hpp d92cdc25…, nu_table.h c16a5c70…, nu_table.py 6446e0b8….

## Verdict
**Theorem 2: VALID (computer-assisted).** |s(K)−c(∂K)| < (3π/16)·w̄(K) for every convex body K ⊂ ℝ⁴, best possible (thin cones). The reduction has no gap, the programs prove exactly the final inequality on the whole region, and **an independent program of mine proves the same inequality** (other nodes, other arithmetic, own tables).

## Issues (all cosmetic)
1. The constants have closed forms, which makes them easy to check. *Text for the beginning of the proof:* "With q = √(2π) we have κ = q/4, Δ = 2/q−q/4, E|G| = 3q/4, hence κ′ = q−6/q, c_* = 2−4/π, C_* = 5−4/π−3π/4, κ′E|G| = (3π−9)/2 and κ′√(π/2) = π−3."
2. 2.3, region II: for T = 1 the number P is not defined. *Text:* "(For T = 1 any P may be taken; P occurs only in the product (1−T)P.)"
3. thm2_region2.cpp prints "yes" or "NO" for the case T ≤ ϱ/2, but "NO" would not change the exit code. *Line:* `return t.bad!=0||!(a>(Iv(CBIG_UP)/Iv(3)).b);`
4. nu_table.py speaks of a program thm2_boxes.cpp; it should name thm2_region1.cpp and thm2_region2.cpp.
5. The remark on d = 3 (minimum 0.188) is not a part of the proof; I checked only C_*/2 = 0.727 and that κ′ < 0 for d = 3.

## Line by line
| Step | What I checked | Result |
|---|---|---|
| constants, (2.1) | κ′ > 0, c_* > 0; 𝒢 ≥ 0; from (1.2) and β = ∫F³−Q | correct |
| (a) | \|K\| ≤ ⅓∫pϱ, S ≥ ∫p, p = p_mσ² | correct |
| (b) | F³ = 1/(1+(S−\|∂K^h\|)/\|∂K^h\|); polygon through some of the points; smaller nodes are allowed because F does not increase | correct |
| (c) | mean over the direction of G′ for fixed \|G′\|; M ≥ 0 by x = p₀; density (2.2) derived again (∫R⁵e^{−R²/2} = 8, ∫R⁴e^{−R²/2} = 3√(π/2)) and compared with the definition by quadrature (9 to 12 digits); Jensen | correct |
| Lemma 2.1 | ∫₀¹q = 0, one change of sign, m(s) = 1/\|σ′\| nondecreasing; jumps of σ at the ends and plateaus | correct |
| 2.2 | iteration for A; T ≤ ϱ/2: 0.46491 > 0.45686 | correct |
| 2.3, covering | ϱ ≤ 0.1 is region I (all T); 0.06 ≤ ϱ ≤ 2: T < 0.03 implies T < ϱ/2, T ≥ 0.03 is region II; P ≥ ⅓, in region I P ≥ (1−H)²/3 | complete |
| ivl.hpp | rounding to nearest, then outward by 2.3·10⁻¹⁶ relative (at least 0.78 units in the last place, needed: 0.5); √, ∛, arctan by 10⁻¹⁴ | correct |
| nu_table.h | all 24 m_j rounded down, all c_j up, c_* down, C_* up, κ′ down (checked with 120 bits, distances 10⁻¹⁵); the file is reproduced by nu_table.py | correct |
| region programs, `tighten` | consequences of concavity (region II also monotonicity, σ(xT) ≥ x) with a margin 10⁻¹³ on the safe side; the line P ≥ ⅓ if σ(H) < 1−H | correct |
| `eval` | T/ϱ ≤ T₁/ϱ₀; upper envelopes by admissible lines (any crossing point t is allowed); ∫σ², ∫σ³; Π from below, Y_A from above, 1/(1−z) at the right end; r̄: every r with Gr(r) ≤ 0, bilinear in (T,P), so corners suffice; region I: 𝒢/ϱ with −¼[Y/(ϱ(Π+Y))+η_K]; negative bound for 𝒯 gives A = 1 | correct |
| recursion | both halves are always treated; a box is dropped only if it is empty; undefined values are never accepted; start grids cover all ϱ, T, P, σ(·) | correct |
| runs | unchanged programs on my machine: region I 102822 boxes, region II 2190796 boxes, NOT verified 0 | as stated |

## Decisive points
**(a) Why only ϱ and σ remain.** In (2.1) Q ≤ (ϱ/3)r bounds the right side, 𝒜 ≥ ∫M dν depends only on ϱσ, and 𝒢 depends on A only from above; A is bounded by 𝒯(|a|) ≤ 𝒜 ≤ C_*Q−c_*𝒢. So every quantity of the body except ϱ and σ is eliminated with the right sign.
**(b) Region I is uniform for ϱ → 0.** With nodes h_i = ϱη_i the inequality divided by ϱ has finite limits: (1−h_K)f_K³−1 ≥ −[Y/(Π+Y)+h_K], and Y = O(ϱ). ϱ = 0 is included in the first box (ϱ₀ = 0).
**(c) Reserve.** My minimisation over concave σ gives a margin ≥ 0.108 (at ϱ ≈ 0.8–1; a coarse family, so the stated 0.09 is plausible). Rounding is therefore no danger.

## Own programs (folder n121_d5_audit_code)
- `theorem2_own.cpp`: **independent interval proof of (2.3)**, written from the text. Rounding mode upward; ν with 36 own cells from the closed forms; own table for the inverse of 𝒯; region S (0 < ϱ ≤ 0.1, nodes ϱ·(0, 0.2, 0.6, 1.2, 2.4)): PROVED, 122511 boxes; region L (0.08 ≤ ϱ ≤ 2, T ≥ 0.04, nodes T·(0, 0.07, 0.22, 0.5, 1)): PROVED, 2232116 boxes, 0 failures; T ≤ ϱ/2: 0.46484 > 0.45686. 20 seconds on one core.
- `theorem2_own_test.cpp`: my box bounds against direct values for random concave σ: 120000 tests, no violation (smallest distance 5·10⁻⁵). The same test for the interval routines of the constructor: 120000 tests, no violation (4·10⁻⁵).
- `theorem2_table_check.py` (table and constants with intervals), `theorem2_minimum.py` (minimisation), `theorem2_examples.py`: 2166 sheared bodies in ℝ⁴, all steps of the reduction and the theorem in both directions, no violation.

# PART 3: Theorem 3 (s(K) and an incentre, relative to R and to the diameter)
Audited: n121_all_dims_audit_version_3.md, md5 85a3d84f85a0d7c4b728606bafe0049c, Section 3; programs `thm3_check.py` (md5 2621ed7b065658c0e91bf260210af86d), `thm3_test.py` (md5 c4ef3a8b8a7b8a72e0431509225c6f35). Started 30 December 2026, 02:10 PT, finished 02:21 PT.

## Verdict
| Statement | Verdict |
|---|---|
| Lemma 3.1: \|s(K)−z\| ≤ E_m R(K), ≤ E′_m diam K for every z ∈ K, sharp, all m ≥ 2 | **VALID** (no computer; for m = 3 this proves a conjecture of Durocher, see issue 1) |
| Theorem 3 (a): two-sided bounds for all d ≥ 3 | **VALID** (no computer) |
| Theorem 3 (b): exact suprema E_{d−1}, E′_{d−1} for 3 ≤ d ≤ 7, not attained | **VALID** (one inequality in one variable; proved again by my own interval program, and in a second way without cells, see "Shorter check of (3.3)") |

## Issues (credit and cosmetics; no gap)
1. **Credit, important.** Durocher proved for m = 3 only the lower bound: Theorem 4.22 of his thesis says that the constant is at least (405+51√17)/512, and Conjecture 4.23 says that this is the exact value; Section 9.1 of the thesis lists the question as open (known upper bound: 2). I found no later proof (short search, 30 December 2026). So Lemma 3.1 proves this conjecture and gives the exact value in every dimension. Text for the bracket after the table: "(For m=2 the first inequality of Lemma 3.1 is the theorem of Durocher and Kirkpatrick [DK06]. For m=3 Durocher [Dur06, Theorem 4.22] proved that the best constant is at least E_3, and he conjectured that it is E_3 [Dur06, Conjecture 4.23]; Lemma 3.1 proves this, and it gives the best constant in every dimension. As m→∞, E_m→2 and E'_m→1, because E_m(α)→1+cosα and E'_m(α)→cosα for fixed α>0.)" The sentence "the upper bounds and the results for the diameter are new" can stay.
2. In `thm3_check.py` the bracket B̂ = S_d m(q₁)−1−q₀ is multiplied by the upper bound of E_d−E_{d−1}. This is right only for B̂ ≥ 0. For B̂ < 0 (for instance d = 3, q ≈ 0.14, where the minimum is) the printed number is not a lower bound, but there the left side of (3.3) is positive at once. Text to add in "Check of (3.3)" after "(S_dm(q₁)−1−q₀).": "If S_dm(q₁)−1−q₀≤0, then S_dm(q)−1−q≤0 in the whole cell and the left side of (3.3) is positive (at q=0 because S_d<2π); so only the cells with a positive bracket matter, and there the program uses the upper bound of E_d−E_{d−1}." The printed table is right: my lower bounds are larger in all ten cases.
3. Steinhagen's theorem needs a reference: P. Steinhagen, *Über die größte Kugel in einer konvexen Punktmenge*, Abh. Math. Sem. Univ. Hamburg 1 (1922), 15–26. The constants S_d in the text are right.
4. "the largest value of the right side for 3≤d≤7 is 0.22; for the diameter 0.16": better "the right side is less than 0.22, for the diameter less than 0.16" (the values are 0.2129 and 0.1524, both for d = 3).
5. Remark 2: W is close to 2r only for bodies that are thin in one direction. Text: "for bodies that are thin in one direction only (as K_ε), W is close to 2r, the loss is r/π+o(r) and the gain is r; so |s(K)−i(K)|≤E_{d−1}R(K)−(1−1/π−o(1))r near the flat extremal bodies."
6. `thm3_check.py` prints the numbers but does not test them. Add as the last line of the loop over the sizes: `assert worst>1e-9 and tail.lower()>0 and slope.lower()>0` (this also covers the conversions to floating point numbers, whose error is about 10⁻¹⁶).

## Decisive points, own derivation
**(a) Lemma 3.1, relative to R.** Let R = 1, K ⊂ B(0,1), K a body of revolution with axis ℝe (the mean over the rotations contains the mean of z, because every rotated copy contains the rotated z), z = −τe, ρ = sin α = h_K(f) for f ⊥ e. Let Z = {|y| ≤ 1, |y−(y·e)e| ≤ ρ}, u = cosθ e+sinθ f. For θ < π/2 the maximum of y·u over Z is 1 (θ ≤ α) or cos(θ−α) (θ > α), and the same is h_{C_α}(u). For θ > π/2 the point p with p·f = ρ has |p_e| ≤ cos α, so h_K(u) ≥ cosα cosθ+ρ sinθ = h_{C_α}(u), and h_K(u) ≥ −τcosθ. So h_K(u)u_e ≤ h_{K_τ}(u)u_e for all u; this holds for −1 ≤ τ < 0, too, since e ∈ C_α gives h_{C_α}(u) ≥ cosθ ≥ |τ|cosθ for θ < π/2. From τ to 1 the number s(K_τ)·e loses at most m(1−τ)∫_{u_e<0}u_e²dσ = (1−τ)/2, because ∫u_e²dσ = 1/m. So s(K_τ)·e+τ ≤ s(K_1)·e+1−(1−τ)/2. The rim point and −e have the same value of h where cos(θ−α) = −cosθ, that is θ = (π+α)/2. This gives E_m(α).

**(b) Lemma 3.1, relative to the diameter.** The width of the mean body in every direction is a mean of widths of K, so it is ≤ 1; the largest width of a convex body is its diameter. 2ρ is such a width, so α ≤ π/6. The set conv({0} ∪ C_α) is the sector {|y| ≤ 1, angle(y,e) ≤ α}; its diameter is max(1, 2 sin α) = 1.

**(c) Lemma 3.3.** With G = G''+gν: h_K(G) ≤ h_{K₀}(G'')+gt pointwise, and E[h_K(G)|G''] ≥ h_K(G'') by Jensen. Multiply the first by G·e' where this is > 0, the second where it is < 0: D' ≤ s(K₀)·e'+E[Zt], Z = g(G·e')₊. Since EZ = 0, E(Z+q)₋ = E(Z+q)₊−q; so for −a ≤ t ≤ b: E[(Z+q)t] ≤ (a+b)E(Z+q)₊−aq, and a ≥ r. Z is 0 with probability ½ and ±|G₁G₂| with probability ¼ each; (q−x)₊ = max(x,q)−x gives m(q) = ¾q+¼E max(|G₁G₂|,q), m(0) = ¼·(2/π) = 1/(2π).

**(d) Reduction.** D√(1+q²) = D'+qσ ≤ (E_{d−1}−r)+S_d r m(q)−rq. If D ≥ E_{d−1}, then r ≤ E_d−D ≤ E_d−E_{d−1} by Corollary 3.2 in ℝ^d. If the bracket B(q) = S_d m(q)−1−q is ≤ 0, then q = 0, and S_d < 2π gives D < E_{d−1}; if B(q) > 0, r may be replaced by E_d−E_{d−1}. This is (3.2), and (3.3) says that it is impossible. If D' = 0: D = σ ≤ h_K(ν) = W−h_K(−ν) ≤ W−r.

**(e) The numbers E_m, E′_m.** E_m′(α)/c_m = cos^m(α/2)−sinα∫_α^{(π+α)/2}sin^{m−2}: the terms with the limits of the integrals give ½(1+cosα)cos^{m−2}(α/2) = cos^m(α/2). E′_m′(α)/c_m = cos^{m−1}α−sinα∫_α^{α+π/2}sin^{m−2} is decreasing for α ≤ π/4 (the integral increases, since its derivative is cos^{m−2}α−sin^{m−2}α ≥ 0). So E′_m is concave on [0,π/6]; its maximum is at π/6 for m ≤ 5 and at α = 0.51422 for m = 6, 0.50200 for m = 7. For m = 3 with t = sin(α/2): E_3(α) = 1+t(1−t)²(1+t), maximum at 4t²+t = 1. All closed forms of the table are right.

## Line by line
| Place | Step | Result |
|---|---|---|
| definitions, table | c_m, E_m(α), E′_m(α), special values, limits m → ∞ | correct; own formulas and intervals agree to 9 digits |
| Lemma 3.1 (R) | s = m∫h_K u dσ = mean of support points; averaging about ℝe; z ↦ (z·e)e; the point p; h_K u_e ≤ h_{K_τ}u_e; monotone in τ; support points of K_1 | correct, see (a); K_1 contains the segment [−e,e], so R(K_1) = 1 and equality holds |
| Lemma 3.1 (D) | widths of the averaged body, α ≤ π/6, diameter of K_0 | correct, see (b) |
| Corollary 3.2 | z−re ∈ K | correct |
| 3.2, upper bounds | E_d < 2, E′_d < 1 | correct; the maxima are attained (compact interval) |
| 3.2, lower bounds | K_ε in a slab of width 2ε; continuity of s, R, diam; s of a flat body | correct; every m = d−1 ≥ 2 |
| Lemma 3.3 | both inequalities for h_K(G), signs, σ = Et, E(Z+q)₋, a ≥ r, law of Z | correct, see (c); no condition on W |
| (3.1) | D′+qσ = D√(1+q²); K₀ ⊃ ball of radius r, R(K₀) ≤ R(K), diam K₀ ≤ diam K; Corollary 3.2 in dimension d−1; Steinhagen W ≤ S_d r | correct |
| (3.2), case B(q) ≤ 0, case D′ = 0 | S_d < 2π for d ≤ 7 (S_7 = 5.2915) | correct, see (d) |
| (3.3), formula for m | E max(X,q) = (2/π)qK₁(q)+qP(X<q), P(X<q) = (2/π)∫₀^qK₀ | correct ((xK₁)′ = −xK₀) |
| `J`, `cm`, `ER`, `ED` | recursion for ∫sin^n; E_m with 1 = c_m∫₀^π sin^{m−2} | correct |
| `maxenc` | grid of 20 000 cells, slope ≤ 1 because c_m < 1 for m ≤ 7 (c_7 = 15/16) | correct; lengths 4.0·10⁻⁵, 1.3·10⁻⁵ |
| `m_upper` | series of K₀ integrated term by term, rest < 10⁻²⁰, K₁ in ball arithmetic | correct |
| main loop | cells [k/1024,(k+1)/1024] cover [0,8]; first term at q₀, m at q₁ | correct up to issue 2 |
| q ≥ 8 | m(q) ≤ q+1/(2π), √(1+q²)−1 ≥ q−1; value at 8 and slope positive | correct |
| Remark 1 | (3.3) fails for d = 8; S_9 = 6, S_10 = 6.351 > 2π | correct (my lower ends: −0.0016 and −0.0005 near q = 0.09) |

## Shorter check of (3.3) (optional text, can replace the paragraph "Check of (3.3)")
"*Check of (3.3).* Let X=|G₁G₂|, q₀=0.11 and μ=¾+¼P(X<q₀). Here P(X<q)=(2/π)∫₀^qK₀, and the power series of K₀ gives P(X<q₀)<0.23298, so μ<0.80825. We have m(0)=1/(2π), and m'(q)=¾+¼P(X<q) is increasing and ≤1. So m(q)≤1/(2π)+μq for q≤q₀, and m(q)≤1/(2π)+q−(1−μ)q₀ for q≥q₀. For 0<A<E the minimum of E(√(1+q²)−1)−Aq over q≥0 is −N(E,A), where N(E,A)=E−√(E²−A²). Let E=E_{d−1}, Δ=E_d−E_{d−1} and b=Δ(1−S_d/(2π)). Then the left side of (3.3) is at least l₁=b−N(E,Δ(μS_d−1)) for q≤q₀, and at least l₂=b+q₀(1−μ)ΔS_d−N(E,Δ(S_d−1)) for q≥q₀. The same holds with E'. The values (rounded down) are:

| d | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| R: l₁, l₂ | .0278, .0245 | .0136, .0112 | .0076, .0065 | .0025, .0019 | .00014, .00018 |
| diameter: l₁, l₂ | .0171, .0123 | .0075, .0049 | .0041, .0031 | .0014, .0011 | .00027, .00043 |

So (3.3) holds."
The numbers are positive even if E_{d−1} is rounded down and Δ is rounded to five digits in the bad direction, so a pocket calculator is enough once the maxima E_m, E′_m are known to six digits. For d ≤ 5 the estimate m′ ≤ 1 alone is enough.

## Own programs (folder n121_d5_audit_code)
- `theorem3_own.py` (interval arithmetic of another library, 15 s): encloses the maxima by the sign of the derivative (subdivision of the whole interval of α); m(q) from a series that is integrated twice, no Bessel function; lower bound of the left side of (3.3) by convexity (chord of m, tangent of √(1+q²)) on 200 cells of [0,2]; tangent for q ≥ 2. Result: **(3.3) PROVED for d = 3,…,7 and both sizes**; minima (R; diameter): .0286, .0143, .0083, .0031, .0006; .0174, .0079, .0045, .0017, .0005, all larger than the numbers in the text. For d = 8 not proved, as it must be. The case D′ = 0: largest values 0.2129 and 0.1524.
- `theorem3_byhand.py`: the numbers of the shorter check, with intervals.
- `theorem3_examples.py` (no proof): E_m(α), E′_m(α) from the integral of h_K for m = 2,…,7 (agree); m(q) against a simulation of E(Z+q)₊ (agree); 6000 polytopes in ℝ³ (random, flat, near the extremal bodies) with exact Steiner points of K and of the projection K₀: no violation of Lemma 3.1, Corollary 3.2 (smallest margin 0.069), Lemma 3.3 (0.027, about 140 000 cases with random ν, q and balls), Theorem 3. The largest quotients are 1.1121 < 1.1153 and 0.5893 < 0.5922.

# PART 4: HIGHER_1.md, version 3, Part A (d = 3: |s(K)−c(∂K)| < w̄(K)/3)
Audited: n121_HIGHER_1_audit_version_3.md, md5 ece8fbcb26feeb6bd1ee303f00ad5d7a, Sections 0.4 and 2–3; program `cert_N121_d3_sb_iv.cpp`, md5 409aefb51e5de90b919705446b1ee068, with its output file (md5 23fb09cf…). Started 30 December 2026, 02:21 PT, finished 02:57 PT. (Sections 0–2 are the text of audit 3 except for sentences on the state of the computation; I have derived everything again.)

## Verdict
| Object | Verdict |
|---|---|
| Reduction (2.1)–(2.16), Proposition 4 | **VALID** |
| Small m by hand (2.8, 2.9), conclusion 2.10 | **VALID** |
| Section 3: Lemmas 5–7, closed forms, cover, arithmetic | **VALID** |
| `LBI` = lower bound of the four numbers 𝓗(ζ,μ) of (2.15) | **correct**, line by line and by an independent evaluation |
| Cover of 𝒟, including T → 0 and T → 1 | **complete** |
| Statement (C) | **PROVED** (author's run: 17 parts, 743945 boxes, 0 open; five parts repeated by me; second program with other arithmetic, see HIGHER_1_repair.md) |
| **Theorem A (d = 3)** | **VALID (computer-assisted)** |

**Issues:** none in the mathematics. Only the sentences that call d = 4, 5 open and the status line are outdated; the exact texts are B1–B4 in `HIGHER_1_repair.md`.

## The reduction, own derivation
1. *(2.1).* z := s_u−w̄/3 = ∫h_K(v)(3v_u−2/3)dσ. With v = sin χ u+cos χ ω, t = tan χ, h_K(v) = cos χ·max_y(b_ω(y)+ty) and dσ = ½cos χ dχdω: z = E_ω∫G_ω(t)k(t)dt, k = (3/2)t(1+t²)^{−5/2}−⅓(1+t²)^{−2}. A concave function f on [0,1] has the maximum f(0)+∫(f′)⁺; so z = −(π/6)φ(0)+E_ω∫₀¹Ẽ(b_ω′), Ẽ(β) = ∫(t+β)⁺k dt, Ẽ(0) = ½−1/6 = ⅓, Ẽ′ = ½(1+β²)^{−3/2}−(1/6)[π/2+arctan β+β/(1+β²)] = e′. Correct.
2. *(2.4), (I).* On ∂K 1 = λ|ν′|+h_{C_λ}(ν)+ε(ν). In S(c−z) = ∫₀¹|∂K^y|dy−z|∂K|−|K| the first term gives λ∫(y−z)p dy by the co-area formula, the second ≥ (⅓−z)F_{C_λ}(0) by K^y ⊃ (1−y)K+yp₁ (this needs z ≤ ⅓ or λ = 1), the third ≥ ε₀|K|−J. In J: ε/|ν′| = ε̃(τ) with 0 ≤ ε̃′ ≤ ε₀, |τ°| = τ°+2(τ°)⁻, (τ°)⁻ ≤ r/(1−y) (supporting plane at p₁), ∫r = 2v, ∫τ° = v′; the terms with v(0) cancel. With v ≤ πφ², p = 2πφ: S(c−z) ≥ 2π𝒜_λ. So c ≤ z implies 𝒜_λ ≤ 0.
3. *Four numbers.* (2.9): Sc = ∫L > S/6 because L(y) > ½(1−y)²S; φ(0) ≥ 0 and max e < 0.055841; w̄ ≥ (π/2)m; w̄ ≥ ½√(1+a²); w̄/3 = s_u−z < 1−z. Hence 1/6 < z < ⅓+0.055841, m < 5/π < 1.6, a < √24 < 4.9.
4. *Multiplier.* Add σ(ζ−z) and replace z by (2.1) and a/2 by (2.13): −σE∫[e(b_ω′)+ξc_ωb_ω′]+σ(π/6)φ(0)+½σξa+σ(ζ−⅓). All bounds are affine in ζ, so ζ ∈ {z₁,z₂} is enough; ρ, (z−y)⁺, ε̃(a) increase with z and a, so z₂, a₂ may be inserted there.
5. *[0,T̂].* Partial summation: Λ(T̂)μ+σθμ−∫φ′(σθ+Λ), then g = σq−σθ−Λ with ∫₀^yg ≥ 0 and φ′ ≥ 0 non-increasing on [0,T] (Lemma 1); on (T,T̂] the loss is ≤ m₂Δ·sup g⁺. b_ω′ ≥ −s(y,ω) gives 𝖤(q+ξc_ω,s).
6. *[T̂,1].* φ = φ_lin+η̄, φ² ≤ φ_lin²+m₂(1+(1−y)/V)η̄; Lemma 3 (slopes below −πm₂/V are paid by max η_ω); Lemma 2 (hat functions; −α+cx ≥ −(α⁺)²/(4cx) with c = λV/6). η̄′(T̂+) ≤ Dm₂/V in both cases. The sum is exactly (2.15); it is concave in μ = φ(T̂) ∈ [μ₁,m₂], so the two end values are enough.
7. *m ≤ 10⁻⁵.* All constants recalculated: J₀ < 0.0504, R < 0.595, ψ < 95.2m, 1/24−9.1m ≥ 0.031; I₂ = 1/18+31π/1152 = 0.140095; first bracket 0.05148; 10.946 < 10.95; 180+52+4.93 < 240. The ranges m ≤ 10⁻⁵ (by hand) and m ≥ 10⁻⁶ (program) overlap.

## `LBI` and its functions, line by line (line numbers of the source)
| Lines | Content | Check |
|---|---|---|
| 79–95 | intervals; `out` widens by 2.3·10⁻¹⁶\|x\| (one operation has the error ≤ 1.11·10⁻¹⁶\|x\|, the subtraction in `out` once more the same: 2.3 > 2.22), `wide` by 2·10⁻¹⁵ for sqrt, atan, log, sin, cos; ∞, NaN, division by an interval with 0 → `bad` | correct |
| 96–99 | π, E₀, ⅓, e, e′ as intervals | correct |
| 102–108 | table u_i ≥ E⁺(n_i): tangent at c₁, e′(c₁)+q ≥ 0 ≥ e′(c₂)+q verified with intervals; first part e(β₁)+qβ₁; last node ≤ π/6 with ⅔ | correct; if a verification fails the program stops |
| 109–111 | chord between two nodes (E⁺ is convex), both ends of an interval; outside of the table → `bad` | correct; this also enforces q+ξ ≤ π/6 and −κ₀+ξ ≤ π/6 of (H3), (H4) |
| 112 | lower bound e(c)+qc of E⁺ | valid for every c ≥ β₁ |
| 114–119 | cos, sin at πj/8 (monotone parts exchanged, value 1 at π/2 covered by the widening), w = mean position of cos in the cell; s = max(0, πm₂/(1−y_k)−a₁c, …−a₂c) at the smaller cosine | correct, Lemma 7; used at y_{k+1} (line 148), where s is largest |
| 120–122 | mean of 𝖤 over a cell: trapezoid in y, chord in c, if all q ≥ −E₀ and e(−s)−qs ≤ E⁺(q) at the smallest q; otherwise the maximum of the four values of (3.2) | correct (Lemma 7; the exceptional interval W of Lemma 6 costs < 6·10⁻¹⁵, the chord gains > 10⁻⁷ there) |
| 125–127 | all conditions on the box, σ > 0, 0 < λ ≤ 1, λ = 1 or z₂ ≤ `1./3` (< ⅓); base point; nodes from 0 to T̂, not decreasing | complete; NaN is rejected |
| 129–130 | ε₀, ε̂ (0 only if a₂ ≤ lower end of the threshold; the formula is ≥ 0 always), Δ, μ₁ (both cases) | correct |
| 131–134 | ∫(z₂−x)⁺, ∫ρ̂, and their integrals | correct (derivatives recalculated; continuous at z₂) |
| 135–136 | r₀, 2r₂, r₁ = ∫ρ̂(1−y)/V+2r₂ | correct for T̂ < z₂ and T̂ ≥ z₂ |
| 137–138 | κ₀, κ₁, θ may be made smaller by 10⁻¹²; ξ, κ ≥ 0; θ+ξ ≤ π/6 | allowed: every value with (H3) is admissible |
| 139–146 | Λ, ∫Λ; y_s in ordinary arithmetic; L_s = upper end of max{Λ(y_s), mean of Λ over [y_s,T̂]}; q = max(θ+f/σ, −κ₁) | correct for every y_s (Lemma 5: Λ is convex) |
| 147–149 | I and J, (3.3) | correct; q is convex and not increasing in every cell |
| 150 | third term: 𝓁 = λ+½m₂(1+4z₂)+ε̂z₂ ≥ \|ℓ\|; max of q at the ends of [T₁,T₂]; Λ(y) ≥ Λ(T₂)−𝓁(T₂−T₁) | correct |
| 151 | L₀, α⁺, D·3m₂(α⁺)²/(2λV²) with D = 1/T₁ in case B | correct |
| 152–153 | constant, linear and quadratic coefficient in μ; values at μ₁ (lower end) and m₂ | agrees with (2.15) term by term |
| 155 | `bad` → rejection | correct |

(μ₁ is used through its lower end `mu.a` ≤ μ₁; that is allowed, because (2.15) only needs a number ≤ φ(T̂).)

## Cover of the parameter set
- *Start grid* (lines 184–187): m from 10⁻⁶ to 1.6 (17 parts, they abut; 1.6 and 4.9 are rounded up, 10⁻⁶ and 1/6 down); a from 0 to 4.9; T from 0 to 1; z from 1/6 to ⅓+0.05585 with a node at `1./3` (so boxes with λ < 1 exist up to ⅓). For m < 10⁻³ nodes are added inside of the ranges, never removed. Full product grids, closed boxes.
- *Division* (181): both closed halves are kept. *Left out* (172, 173): only with (E1), (E2) (and for z₁ ≥ ⅓+0.05585, which does not occur); own check of the constants: 15² = 225 > 203, 21.7 > 20, 3.3 > 3.29, T < ½.
- *Not left out and not accepted:* counted as open (171, 178); then the last line is "NOT PROVED". The emergency exit can only add open boxes.
- **T → 0.** The boxes [0,T₂] belong to case A with the base point T̂ = T₂ > 0. Nothing is divided by T. T = 0 is contained: μ ≥ m(1−T₂) holds for T = 0, too. For small m the nodes 1.5m, 2.55m, … resolve the scale T ~ m.
- **T → 1.** The boxes [T₁,1] belong to case B with the base point T̂ = T₁ < 1; V = 1−T₁ > 0 is fixed for a box, and T = 1 is contained. No limit T₁ → 1 is needed: in my run (no division in T there) all accepted boxes with T₂ = 1 have T₁ = 1−0.92⁴³ = 0.97227…, V ≈ 0.0277.
- *a = 0* (then 𝐚/a is an arbitrary unit vector, (2.13) holds with 0 = 0), *z at the ends*, *m = 1.6*: contained in closed boxes.

## Own programs for Part 4 (folder n121_d5_audit_code; floating point tests, except the last item)
- `d3_library.cpp`: the unchanged program (md5 409aefb5…) as a library, so that the tests call the original function `LBI`.
- **`d3_random_boxes.py` (random boxes).** For a random box and random or searched parameters the four numbers 𝓗(ζ,μ) are computed directly from the definition (2.15): numerical integration of ρ̂, ℓ, Λ; q as the derivative of the least concave majorant (convex hull) cut off at −κ₁; 𝖤(q,s) by Newton's method; 160 directions, about 520 heights. No closed form, table or cell bound of Section 3 is used. The boxes: T₁ = 0, T₂ = 1 (V down to 10⁻⁶), T near 0, T near 1, middle; m from 10⁻⁶ to 1.6; a = 0 and a ~ √m; z near ⅓ and general. Result of 5 runs with 40164 boxes (19515 left out by (E1), (E2); 16319 accepted, of these 2908 with T₁ = 0 and 2406 with T₂ = 1): `LBI` ≤ min 𝓗 always, up to the relative accuracy 10⁻⁷ of my integration (0 violations), 𝓗 > 0 for each of the 16319 accepted boxes (smallest value 0.0011·m₂²); the median of `LBI`/min 𝓗 is 0.995. So `LBI` computes the right quantity and loses little.
- **`d3_cover_points.py` (cover).** 5016 points of 𝒟 (corners, T = 0, T = 1, T within 10⁻¹² of the ends, random) in the list of all 3289530 boxes of my run: every point is in a box; the boxes that were left out contradict (2.9) or (2.17); for the accepted boxes 𝓗 > 0 by the direct evaluation (smallest value 0.00161·m₂²). Failures: 0.
- `n121_audit3_code/test_h1_chain.py` with the library above (so with `LBI` in the place of the search version): 2214 random polytopes, 1824 random boxes around their four numbers (253 with T₂ = 1): 𝒜_λ−`LBI` ≥ 0.028·m² always, S(c−z)−2π𝒜_λ ≥ 0.09·m², formula (2.1) holds up to the grid error 0.002. This tests the whole chain from the body to `LBI`.
- `centres-all-dimensions/code/check_N121_d3_sb_boxes.cpp` (interval arithmetic, own table, own cells): Statement (C) confirmed for the list of my run (all boxes; 729232 accepted, 𝓗 ≥ 0.00104·m₂²). The list comes from `cert_N121_d3_sb_iv_log.cpp`; it differs from the author's program only in the log and in one line of the search (a box with T₂ = 1 is not divided in T); its earlier name was `cert_N121_d3_sb_iv.cpp`, md5 bb353195….

# PART 5: Theorem 4 (the pairs s,Y; s,o; b,o and the trivial bounds)
Audited: constructor_A.md, md5 110c46b3469b8ddb76b5571d6a56e3fc (30 December, 02:15 PT), Section 4 (lines 232–274). By diff this version differs from md5 85a3d84f… (Part 3) only by the insertion of Section 4; so the verdicts of Parts 1–3 hold for it. No program belongs to Section 4. Started 02:36 PT, finished 02:57 PT. (I have not opened the blind reconstruction.)

## Verdict
| Statement | Verdict |
|---|---|
| (a) \|s−Y\| ≤ E_dR, E′_dD for Y ∈ K | **VALID** (it is Lemma 3.1) |
| (b) \|s−o\| ≤ σ_dR, σ_dj_dD, σ_dw̄/(2γ_d) | **VALID**; a much better constant follows from Lemma 3.1, see improvement A |
| (b) \|s−o\| ≤ 0.91·w̄/(2γ_d) for all d | **VALID** |
| Lemma 4.1 and (c) \|b−o\| ≤ β_dR, β_dj_dD | **VALID** |
| (d) limits for d → ∞ | **VALID WITH A SMALL FIX**: one error term is wrong (issue 1), the conclusion is not affected |

## Issues
1. **(d), area of ∂K_ε: the error is O(ε), not O(ε²).** In all examples z is a boundary point of L. Then f > 0 on the faces of L that contain z, and the set {(y,w) : y ∈ ∂L, |w| ≤ εf(y)} is a part of ∂K_ε of dimension d−1 with the area ε^kω_k∫_{∂L}f^k. (Simplest case: m = 1, L a segment, z an end: K_ε is a thin cone and this part is its base.) Its share in the area is of order ε. It tends to 0, so b(K_ε) → (g_{k−1},0) is right. Text for "because the part of ∂K_ε over A⊂L has the area … g_k→z, since f has its only maximum at z.": "because the part of ∂K_ε over the interior of L has the area element ε^{k−1}kω_kf^{k−1}√(1+ε²|∇f|²)dy, and the part over ∂L, {(y,w): y∈∂L, |w|≤εf(y)}, has the area ε^kω_k∫_{∂L}f^k=O(ε^k). In polar coordinates about z one has f=1−r/ρ on each ray, so ∫f^k r^{m−1}dr=ρ^mB(m,k+1) and ∫f^k r^m dr=ρ^{m+1}B(m+1,k+1); hence |g_k−z|≤(m/(m+k+1))·diam L, and g_k→z for k→∞." (This also replaces "f has its only maximum at z" by an explicit bound.)
2. **(c) should also state the mean width.** Remark 1 says that every entry of the table has an answer. For b, o relative to the mean width and 3 ≤ d ≤ 11 the answer is not stated anywhere. It follows from Linhart's inequality: add to (c) ", |b−o|≤β_dw̄/(2γ_d)" and to the proof ", and Jung's and Linhart's inequalities give the other two bounds". (For d ≥ 12 the exact constant (d−2)/(2dγ_d) is known.)
3. (d) for X = g relative to R: the example is missing in the proof (for D it is in (iii)). Add to (iii): "For g and o thin cones give |g−o|/R→(d−1)/(d+1)."
4. Lemma 4.1 refers to "the paper" for polytopes. A short complete proof for polytopes, so that the section can be read alone: "Let P be a polytope with the facets F, x∈F, κ_F=⟨x−p,ν_F⟩≥0, φ(x)=h_P(v)−⟨x,v⟩≥0. The divergence theorem in F for the tangential part of φ(x)(x−p) gives ∫_F[(d−1)φ−⟨x−p,v⟩+κ_F⟨v,ν_F⟩]=Σ_G∫_Gφ⟨x−p,μ_{F,G}⟩, where G runs through the facets of F and μ_{F,G} is the outer conormal. If F and F' meet in G with the angle ϑ∈(0,π) between ν_F and ν_{F'}, then μ_{F,G}+μ_{F',G}=tan(ϑ/2)(ν_F+ν_{F'}), so the sum of the right sides over all F is ≥0. Divide by S. The general case follows by approximation, since both sides are continuous in K."

## Improvement A (optional, one line; recommended)
In the proof of Lemma 3.1 (R) take z = o = 0, that is τ = 0 (allowed, because o ∈ K): s·e ≤ s(conv(C_α∪{0}))·e = E′_d(α) for some α ∈ [0,π/2]. So with Ê_d := max_{0≤α≤π/2}E′_d(α)
 |s−o| ≤ Ê_dR, |s−o| ≤ Ê_dj_dD, |s−o| ≤ Ê_dw̄/(2γ_d), Ê_d < 1.
Values: Ê_3 = (3+√5)/8 = 0.65451 (instead of σ_3 = 0.8927), Ê_4 = 0.6985 (0.9244), Ê_5 = 0.7313 (0.9418), Ê_6 = 0.7567 (0.9527), Ê_7 = 0.7770 (0.9602), Ê_30 = 0.9117 (0.9915); for d ≥ 6 the maximum point is below π/6, so Ê_d = E′_d. For d = 3: E′_3(α) = 3/8+(cos 2α+2 sin 2α)/8. For 3 ≤ d ≤ 29 this is also better than 0.91 for the mean width. Text for (b): "(b) |s−o|≤Ê_dR, |s−o|≤Ê_dj_dD, |s−o|≤Ê_dw̄/(2γ_d), where Ê_d=max_{0≤α≤π/2}E'_d(α)<1; moreover |s−o|≤0.91·w̄/(2γ_d) for all d." and for the first part of its proof: "Let o=0, R=1 and let e be the direction of s. As 0∈K, the proof of Lemma 3.1 (R) can be used with z=0, τ=0; it gives s·e≤s(conv(C_α∪{0}))·e=E'_d(α) for an α∈[0,π/2]."

## Own derivation of each step
**(a)** g, b, i ∈ K, so Lemma 3.1 with m = d and z = Y. The remark that the trivial bounds are 2R and D is right (both points lie in K).

**(b), σ_d.** s·v = E⟨y(u),v⟩. For u_v < 0 write y = y_vv+y′, u = u_vv+u′. From 0 ∈ K: 0 ≤ h_K(u) = y_vu_v+⟨y′,u′⟩, so for y_v > 0 y_v²u_v² ≤ (1−y_v²)(1−u_v²), that is y_v² ≤ 1−u_v². For u_v > 0 y_v ≤ 1. The mean is ≤ ½+½E√(1−u_v²). √(1−u_v²) is the square root of a Beta((d−1)/2,½) variable; its mean is Γ(d/2)²/(Γ((d−1)/2)Γ((d+1)/2)), for d = 3 π/4. That 0 = o ∈ K is the well-known property of the circumcentre. Jung and Linhart are used in the right direction.

**(b), 0.91.** M := w̄/(2γ_d) = E h_K(G)/√(2/π) = √(π/2)E h_K(G), and M ≥ R = 1 by Linhart. H(x) = E h_K(xv+G′) is convex, ≥ 0 (0 ∈ K), |H′| ≤ 1 (K ⊂ B(0,1)), |s| = E∂_vh_K(G) = E H′(x), M ≥ √(π/2)H(0) by Jensen, since Ex = 0. With η = 1−|s| = E(1−H′(x)) ≥ φ(X)∫_{−X}^0(1−H′) = φ(X)(X−H(0)+H(−X)): H(0) ≥ X−η/φ(X). For X = 3/2: φ = 0.129518 > 0.1295, 1/0.1295 = 7.7221 < 7.723. If η ≥ 0.09, |s| ≤ 0.91 ≤ 0.91M. If η < 0.09, M ≥ 1.2533·(1.5−7.723η) with 1.5−7.723η > 0.80; (1−η)/(1.5−7.723η) increases in η (the numerator of its derivative is 7.723−1.5 > 0), and at η = 0.09 the bound for |s|/M is 0.91/(1.25·0.80493) = 0.90443 < 0.91. The dimension does not enter anywhere. Correct for all d ≥ 2.

**(c), Lemma 4.1.** Own proof: for x ∈ ∂K smooth put φ = h_K(v)−⟨x,v⟩, κ = ⟨x−p,ν⟩. div_{∂K}(φ(x−p)) = (d−1)φ−⟨v−⟨v,ν⟩ν,x−p⟩ = (d−1)φ−⟨v,x−p⟩+κ⟨v,ν⟩, and ∫_{∂K}div_{∂K}Y dS = ∫H⟨Y,ν⟩dS. So ∫[(d−1)φ−⟨x−p,v⟩+κ⟨v,ν⟩]dS = ∫φκH dS ≥ 0. Dividing by S gives (d−1)(h_K(v)−⟨b,v⟩)−⟨b−p,v⟩+(1/S)∫κ⟨v,ν⟩ ≥ 0, which is the lemma. The signs are right. In general: smooth bodies containing K approximate K, and ∫f(x,ν)dS is continuous for continuous f (weak continuity of the support measures).
*With p = o:* p = 0 ∈ K is allowed for the circumcentre; ⟨p,v⟩ = 0; h_K(v) ≤ 1; κ = ⟨x,ν⟩ = h_K(ν), and 0 ≤ h_K(ν) ≤ 1 because 0 ∈ K ⊂ B(0,1). So the last term is at most (1/S)∫_{⟨v,ν⟩>0}⟨v,ν⟩dS. This integral is the (d−1)-volume of the projection on v^⊥, and 2|P_vK| = ∫|⟨v,ν⟩|dS ≤ S. So the last term is ≤ ½ and d|b| ≤ d−½. **Correct.** (In my tests with d = 3 the last term is at most 0.25.)

**(d).** Upper estimates: trivial bounds, and j_d ↑ 1/√2. *Section of K_ε over y:* (1−t)(x,0)+t(z,εw), y = (1−t)x+tz; t is largest if x is the far end of the chord from z through y: f(y) = 1−|y−z|/ρ_y. Volume of the sections: ω_kε^kf^k. Area: issue 1. *(i), (ii):* for fixed m and α: |s−z| = E_m(α) (R = 1), E′_m(α) (D = 1), and g_k, g_{k−1} → z; so for each m, α the lower limit of Λ_d over d = m+k → ∞ is ≥ E_m(α) (≥ E′_m(α)); then m → ∞ and α → 0 give 2 and 1. For i Theorem 3 (a) gives Λ_d ≥ E_{d−1} → 2 and E′_{d−1} → 1. *(iii)* Thin cone of height 1: o → ½, b → (d−1)/d (lateral area ∝ y^{d−2}dy), R → ½: ratio 1−2/d. Simplex with circumradius 1: edge √(2(m+1)/m) by Jung's equality case. *(iv)* s·e = E_d(α)−1 → cos α. For D: the support point of K_ε is (z,εu″/|u″|) as soon as ε|u″| > max_i⟨z_i−z,u′⟩; |u′|² has the mean m/(m+k) → 0. o(K_ε) lies in ℝ^m×{0} by the symmetry in ℝ^k. Explicit form of η(ε): Σ_i|q−z_i|² = (m+1)(1+|q|²) ≤ (m+1)(1+ε)², so |q|² ≤ 2ε+ε². The order of the limits (k → ∞, ε → 0, m → ∞) is right, because the bounds for o and diam do not depend on k.

## Tests (n121_d5_audit_code/theorem4_examples.py; floating point, no proof)
4000 polytopes in ℝ³ (random, flat, cones, prisms, near conv({0}∪C_α)) with exact s, b, w̄ and nearly exact o. Lemma 4.1 with p = o and with random p ∈ K, 6 directions each: smallest margin 0.0035·R, no violation. Largest values: |s−o|/R 0.312 (bound σ_3 = 0.8927, with improvement A 0.6545), |b−o|/R 0.412 (bound 5/6), 2γ_3|s−o|/w̄ 0.228 (bound 0.91), last term of Lemma 4.1 with p = o 0.249 (bound ½), |P_vK|/S 0.4997 (bound ½), 2γ_3R/w̄ 0.9996 (Linhart, bound 1); o ∈ K in all cases. So the bounds in (b), (c) are far from sharp for d = 3, as Remark 3 says. The values of Ê_d were computed from the formula for E′_d(α).

# PART 6: State of the table of the sheet for d ≥ 3 (after all audits)
g = c(K), b = c(∂K), s Steiner point, i incentre, o circumcentre. An entry is *settled* if a sharp constant is proved. Constants: D_d as in the sheet, c_d from (e:cd), γ_d mean width of a unit segment.

| Pair | width | diameter | mean width | circumradius |
|---|---|---|---|---|
| g, b | D_d | D_d | D_d/γ_d | 2D_d |
| g, i | (d−1)/d | (d−1)/d | (d−1)/(dγ_d) | 2(d−1)/d |
| b, i | (d−1)/d | (d−1)/d | (d−1)/(dγ_d) | 2(d−1)/d |
| i, o | 1 | √((d−1)/(2d)) | 1/(2γ_d) | 1 |
| g, o | (d−1)/d | d = 3: c₃/2; **open d ≥ 4** | (d−1)/(2(d+1)γ_d), now also d = 3 (½; HIGHER_2, Thm A) | c_d |
| b, o | (2d−3)/(2d−2) | **open** | d ≥ 12: (d−2)/(2dγ_d) (HIGHER_2, Thm B); **open 3 ≤ d ≤ 11** (d = 3: larger than ⅓) | **open** |
| s, g | (d−1)/d | **open** | (d−1)/(2(d+1)γ_d) | **open** |
| s, b | (2d−3)/(2d−2) | **open** | **(d−2)/(2dγ_d), now for all d ≥ 3**: d = 3 (HIGHER_1, version 3, Thm A), d = 4 (Theorem 2), d ≥ 5 (Theorem 1), d ≥ 6 also HIGHER_1, Thm B | **open** |
| s, i | 1 | **3 ≤ d ≤ 7: E′_{d−1}** (constructor_A.md, Theorem 3); **open d ≥ 8** (*) | 1/(2γ_d) | **3 ≤ d ≤ 7: E_{d−1}** (Theorem 3); **open d ≥ 8** (*) |
| s, o | 1 | **open** | **open** | **open** |

(*) E_2 = 1.11533, E_3 = (405+51√17)/512, E_4 = 1.26987, E_5 = 1.32542, E_6 = 1.37173; E′_2 = √3/4+1/(2π), E′_3 = (7+2√3)/16, E′_4 = √3/4+5/(6π), E′_5 = (111+44√3)/256, E′_6 = 0.75672 (Part 3). For d ≥ 8 the constant lies in [E_{d−1},E_d], [E′_{d−1},E′_d].

By dimension (40 entries each):
- **d = 3:** 30 settled. All four sizes: g,b; g,i; b,i; i,o; g,o; s,i. Open (10): b,o: D, w̄, R; s,g: D, R; s,b: D, R; s,o: D, w̄, R.
- **d = 4:** 29 settled. All four sizes: g,b; g,i; b,i; i,o; s,i. Open (11): g,o: D; b,o: D, w̄, R; s,g: D, R; s,b: D, R; s,o: D, w̄, R.
- **d = 5, 6, 7:** the same 29 settled and 11 open entries as for d = 4.
- **8 ≤ d ≤ 11:** 27 settled, 13 open (the 11 above and s,i: D, R).
- **d ≥ 12:** 28 settled (also b,o: w̄), 12 open.

*The question about the trivial bound* (Theorem 4, Part 5): for all open entries relative to D and R the trivial bound is not approached in any fixed dimension, but it is the limit for d → ∞; the same holds for b,o relative to the mean width (with the line that issue 2 of Part 5 asks for); for s,o relative to the mean width the ratio stays ≤ 0.91 of the trivial bound in all dimensions.

The directional width is settled for all pairs and all d.

*Comparison with STATE.md of the constructor* (still the version of 29 December, 23:49 PT, md5 5c783049692a0223bda7d88c9467ac98): it is outdated in two rows. Row s,b: "d = 4, 5 open" for the mean width is settled by Theorems 1 and 2. Row s,i: "open" for D and R is settled for 3 ≤ d ≤ 7 by Theorem 3. All other entries agree. *Integrator's file open.tex, item (3):* "Steiner point and boundary centroid for d = 4, 5" has to be deleted; Steiner point and incentre relative to D and R are open only for d ≥ 8. *Sheet, item (3) of the open part:* the same two changes, and "at least 1.2017… if d ≥ 4" becomes the exact values for 4 ≤ d ≤ 7.

**Versions.** Audited in Parts 1–3 and 5: constructor_A.md, versions f9355ca0… (Theorem 1), 210f01a8… (Theorem 2), 85a3d84f… (Theorem 3), 110c46b3469b8ddb76b5571d6a56e3fc (Theorem 4); each version only adds a section to the one before (diff; between the first two versions one remark on tests was changed, too), so all verdicts hold for the last one. Part 4: HIGHER_1.md, version 3, md5 ece8fbcb26feeb6bd1ee303f00ad5d7a. What still changes in that text because of d = 4, 5, and the second program: `targets/centres-all-dimensions/HIGHER_1_repair.md`.
