Curated by Paata Ivanisvili

# Hostile reading of `constructor_A_sharp.md`, and comparison with `exact_order_B.md`

December 22, 2026, 00:18–00:42 PT. Reader: the author of `blind_reconstruction_A.md` ("part A") and `exact_order_B.md` ("part B"). My two files were finished and frozen before I opened the constructor's files:

| File | md5 | last change (PT) |
|---|---|---|
| `exact_order_B.md` | 451f73d581b0ae6a60275b39f67a4652 | 00:10:31 |
| `blind_reconstruction_A.md` | 1324b93fd9fab9d062e2cfe7db307999 | 23:06:05 (Dec 21) |
| `constructor_A_sharp.md`, called A♯ here | 56709cb0397b53fc9f67c06cf9056f55 | 00:12:22 |
| `constructor_A.md`, called [A] here | bed636c5d45917800ca5bbdae63d96ca | 23:10:34 (Dec 21) |

I read A♯ completely, twice, and [A] completely, because A♯ quotes it. No audit file and no code of the constructor was opened. ℒ = log R.

*Version.* The verdicts are for md5 56709cb0… . At 00:41 PT, when my verdicts and remarks were already written, the recorder appended the section "Errata after the audit" (F1–F5); the file now has md5 06b0ced5cd685e0f07f0d6d10b3f906c. I checked that its first 42791 bytes are exactly the version that I read, and I read the errata (end of Section 3).

## 1. Verdict

**The proof in A♯ is correct. I found no gap and no wrong constant that matters.** Theorem 1 of A♯ is the same statement as Theorem E of part B. Section 3 lists remarks; none of them changes a step.

| Item | Verdict | What I re-derived |
|---|---|---|
| [A] Lemma 1, ∣∇V∣² ≤ 4(b−V) | VALID | derivative of ξ_k, index shift, Jensen; true constant 1/log(4/3) = 3.48 |
| [A] Lemma 2, ≤ 120s_0² zeros | VALID | tail (4/3)e^{−2} < ½; D(z_1,es) ⊂ D(z_0,17.5s_0); ½e²·5.5² = 111.8 |
| [A] Lemma 3, Vitali | VALID | only ϱ ≥ 10 and Lemma 2 are used |
| [A] Lemma 4, deep curve ⇒ b−V ≥ c_1M/log M | VALID | capacity ≥ 1/8, P_0 = log 72, p_0 = log(33/24), boundary values, splitting at k_0 |
| [A] Lemma 5, rational potentials | VALID | degrees 2δ, 4δ, 6δ; coarea; ≤ Cδ³ arcs; variation of a maximum |
| [A] Lemma 6, genericity | VALID | Hessian diag(−½,−3/2), J = (3/2)st + cubic terms |
| [A] Lemma 7, length ≤ C(n+log R) | VALID | Harnack, ∣v(u)−u∣ ≤ η, U injective on the curve |
| [A] Lemmas 8, 9, 10; §8 Case 2 | VALID | also for M_1 = R^{3/5}, b = 2ℒ, as A♯ needs |
| A♯ Lemma 1, good event | VALID | 2.1 below |
| A♯ §4, slow parameters, (4.1), ∣E_3∣ ≥ R/4 | VALID | ∣F∣ ≤ R^{0.7}, ∣F_1∣ ≤ 4R^{0.8}, complement of E_2 ≤ 13R^{0.92} |
| A♯ Lemma 2, length in a disc of radius t | VALID | convexity gives −R³ at radius t ≥ R^{−10}; n ≤ 2R³; ηδ³/κ ≤ CR^{−38} |
| A♯ Lemma 3, harmonic measure | VALID | 2.2 below |
| A♯ Lemma 4, zero-free discs | VALID | 2.3 below |
| A♯ Lemma 5, regularity | VALID | (a) 24ρ_oϑ^{−2} = 1.5R^{0.003}; error for L' is O(R^{−0.047}); (b) loss Cℒ^{−3/2}·5ℒ → 0 |
| A♯ (5.1) and Lemma 6, the curve follows the ridge | VALID | ODE for e^{−iα}X, invariant cone; length ≤ 2.2R^{−0.097} against ½R^{−0.015} |
| A♯ Lemma 7, single passes | VALID | 2.4 below |
| A♯ Lemma 8, counting of passes | VALID | 2.5 below |
| A♯ Lemma 9, length ≤ C_*s if there are few zeros | VALID | 2.6 below |
| A♯ Lemma 10, all discs | VALID | 2.7 below |
| A♯ Lemma 11, cost of a profile ϱ | VALID | S_0 ≤ 4T, n ≤ 4T/(C_0ℒ), entropy ≤ 8n, gain T/100 |
| A♯ Lemma 12, Poisson–Jensen | VALID | (1−λ)/λ = ½log(4t/ϱ) ≤ ½log 9; Poisson kernel ≥ 1/3 at half of the radius |
| A♯ Lemma 13, comparison | VALID | 2.7 below |
| A♯ §8 and Corollary 2 | VALID | 2.8 below |
| (KN), (BP) | statements VALID | 2.5 and 2.2 below |

## 2. The points that a hostile reader should attack

**2.1. Lemma 1.** With b = 2ℒ, e^{2b} = R⁴, so (E3) fails with probability ≤ CR⁶e^{−R⁴/4}. For (E5), Case 2 of [A] needs b ≤ m with 64m = c_1M_1/log M_1, which holds since b = 2ℒ ≤ c_2M_1/log M_1. Lemma 8 of [A] gives the exponent m·R/ℒ ≍ R^{1.6}/ℒ² ≥ R^{1.55}. Only (E1)–(E4) are used in Case 2, so there is no circle.

**2.2. Lemma 3 and Beurling's theorem.** *The theorem.* The statement quoted in A♯ (any z, not only z = 0) agrees with the lecture notes of C. Bishop that follow the book, and with an independent source: D. Betsakos, *Geometric theorems and problems for harmonic measure*, Rocky Mountain J. Math. 31 (2001), Theorem 2.1 (there the projection is on the negative radius and the point is ∣z∣; this is the same after a rotation). I also checked the proof, which is short. Let u = ω(·,E,D∖E) = ∫g(·,ζ)dμ(ζ), g the Green function of the unit disc D, μ ≥ 0 on E. For given moduli the pseudohyperbolic distance is largest for opposite arguments and smallest for equal ones, so g(−∣z∣,∣ζ∣) ≤ g(z,ζ) ≤ g(∣z∣,∣ζ∣). Put W(z) = ∫g(z,∣ζ∣)dμ(ζ). Then W(∣ζ_0∣) ≥ u(ζ_0) = 1 at every regular ζ_0 ∈ E; the other points of E form a polar set, and its image under the contraction ζ ↦ ∣ζ∣ is polar. By the maximum principle W ≥ ω(·,E*,D∖E*), and u(z) ≥ W(−∣z∣) ≥ ω(−∣z∣,E*,D∖E*).
 *The gaps.* A radius u ∈ (v,2v) outside E'* is reached for the first time by a point of the fast set F before the exit from D(x_0,2v). As σ ↦ ∣x(σ)−x_0∣ is 1-Lipschitz, the measure of these u is ≤ ∣F ∩ (σ_0−C_2vℒ, σ_0+C_2vℒ)∣ ≤ 2C_2η_0vℒ, by the definition of E_1 (C_2vℒ ≤ ℒ²). Exit probability (4/π)arctan(ϑ/ρ_o)^{1/2} and hitting density ϑ^{1/2}/(πu^{1/2}(u+ϑ)): correct (square root map). The dyadic sum converges at both ends.

**2.3. Lemma 4.** Number of annuli: (ℒ/2000 − log 8)/(K_5log 2) − 1 ≥ ℒ/(1500K_5) − 1, since 1/(2000 log 2) = 1/1386. Lemma 3 is applicable: 8ρ_o = 4ϑ_out ≤ ½R^{−1/2000}. On E' both ∣L−x̄_0∣ ≤ ρ_o+ε_1 and all factors ∣x−b_j∣/ϑ_out ≤ 1. Exponent of R at the end: ≤ 10^{−4}+10^{−4}−(1+ω)/2000 ≈ −8·10^{−4} < 0. K_5 is chosen first (through 1−ω), then κ_3; K of §6 does not enter. So the order of the constants is correct.

**2.4. Lemma 7.** The flux of X through a vertical section between two disjoint passes satisfies Φ' = 2Δ, since div X = 2 and the passes are trajectories. Between the passes ∣Re(e^{−iα_1}X)∣ ≤ 2R^{−0.1}+6R^{−0.06}+18R^{−0.037} ≤ R^{−0.036}: the first-order term along the ridge is only (1−∣L'∣)ξ. So Φ' ≥ 2R^{0.036}∣Φ∣ and Δ ≤ exp(−R^{0.015}) somewhere in the middle third. The curve must run at least 2ϑ−⅔ϑ ≥ ϑ along one graph before it can reach the other pass; by Cauchy–Schwarz U drops by ≥ ϑ²/τ_0 ≥ R^{−2.04}. The contradiction does not depend on the orientation of the two passes. This lemma is correct and is, with Lemma 8, the heart of A♯.

**2.5. Lemma 8.** *Phases.* The two lines form an angle in [51.05°,128.95°], so ∣ζ^+−ζ^−∣ ≤ 8sa/sin 50° = 10.45sa ≤ 11sa. For the better z* the change of qφ differs between q = m and q = 2m by K_8/11 = 19.09 > 6π = 18.85, so one of them gives ≥ 3π whatever α does. *Sizes.* R^{−0.1} (slowness) ≪ R^{−0.08} ≤ c_*∣h∣ ≤ R^{−0.0729} (perturbation), Y ≤ R^{−0.072}, R^{0.003}Y² ≤ R^{−0.141}. *Winding.* i(1+∣L'∣)y has no real part, so the signs of Re 𝒩 on σ = σ_1, σ_2 come from c_*∣h∣cos Ψ only, and the signs of Im 𝒩 on y = ±Y from 2y. The boundary passes the quadrants 4, 3, 2, 1: winding number −1. No pole of r lies in the rectangles by (5.1). *Degree.* The polynomial part has degree exactly q ≥ m > N_h, so 2 ≤ deg r ≤ n+2m ≤ 3m. *Distinctness.* Equal solutions give ∣x(σ)−x(σ')∣ ≤ 2Y ≤ R^{−0.03} and by Lemma 7 ∣σ−σ'∣ ≤ 4Y < R^{−0.02}. So J ≤ 4·15m.
 *The theorem (KN).* I read the paper. Theorem 1 is quoted correctly. For the case used here the bound can be checked in a few lines. Let r be regular (no solution with ∣r'∣ = 1), of degree d, with a pole of order q ≥ 2 at ∞; let n_± be the numbers of solutions with ∣r'∣ < 1 and ∣r'∣ > 1. The winding number of ζ−conj r(ζ) is −q on a large circle and +k around a finite pole of order k; so −q = n_+−n_−+(d−q), n_− = n_++d. The attracting fixed points of conj∘r, including ∞, are at most 2d−2 (Lemma B7 of part B), so n_+ ≤ 2d−3 and the total is ≤ 5d−6.
 *Non-regular r.* The last step of [KN], from regular to arbitrary r, is terse there: a solution of index 0 can disappear for r−c (example conj(z+z²)−z at 0), so one has to compare c and −c. A♯ does not need this step. The solutions of Lemma 8 are found by non-zero winding numbers, so they persist when r is replaced by r−c with a small c for which r−c is regular (almost every c, by Sard's theorem).

**2.6. Lemma 9.** *Regularity of all parameters of the component I* holds, because the length of Γ_0 in D(z',s') is ≤ Cℒ^{3/2} and D(x(σ),2R^{−1/2000}) ⊂ D̄(z_0,Ks). *At least one complete piece per component:* diam x(I') ≥ 0.4s' > 2ϑ'. So #components ≤ #complete pieces ≤ 100m. *Iteration:* s_j = (3K_8/m)^js, s_{11} ≥ cℒ^{−31} ≥ ℒ^{−40}; the number of discs times the radius is (200m)^{12}(3K_8/m)^{12}s = (600K_8)^{12}s, so the factor m cancels exactly; this is the point of the lemma. *Far points:* t ≤ dℒ^{−8}, L' varies by O(ℒ^{−2}) in D(x_0,t); two arcs over the same ξ are at distance ≤ 3ε_1 and are one arc by Lemma 7. ∣E_2∖E_1∣ = 0 by Lebesgue's theorem. *Near points:* κ_3ℒ discs, each with length ≤ Csℒ^{−2}·2ℒ; the sum is ≤ Cs. There is no room here, and none is needed.

**2.7. Lemmas 10 and 13.** *Lemma 10.* For s_p < t the disc D̄(p,2Ks_p) contains more than κ_3ℒ zeros, by monotonicity in s; with ν = n/ℒ the sum Σ_j2^{−j}min(4^j,ν) is ≤ C min(ν,√ν). For t ≥ √ℒ use the first line at scale √ℒ and the Cauchy–Schwarz inequality for Σn_i^{1/2}. *Lemma 13.* The three ranges of t give Cℒ^{−3/2}ϱ²+C, C(ℒ+√ℒϱ)+ℒ^{−17}Cϱ², C(ϱ²+ϱ·ϱ)+ℒ^{−16}Cϱ²; all are ≤ Cϱ² since ϱ(a) ≥ ½ℒ^{3/2}. Both Vitali coverings use discs contained in G on which ϱ ≥ ½ϱ_i. The hypotheses of (3.3) and of Lemma 10 hold, since ϱ ≤ 2R and a ∈ D(0,2R²).

**2.8. Section 8.** (a) (R/2)² ≤ 2Mτ_0 and P{τ_0 ≥ t} = e^{−2t} give e^{−R²/(4M)} = exp(−¼R^{3/2}ℒ^{1/4}). (b) n(D̄(w,4)) ≥ c_3R forces ϱ(w)² ≥ c_4R and ∫ϱ² ≥ cR². (c) ϱ² ≥ c_1M/log M ≥ ℒ³ on Γ^m, G is connected, and ∫_Gϱ² ≥ cℒ^{1/2}·M·R/4 ≍ R^{3/2}ℒ^{1/4}; the factor R^C is harmless.

## 3. Remarks for the text of A♯ (editorial)

1. *Dependence on [A].* The status line names Lemmas 1, 2, 4, 8, 9 and §8, Case 2 of [A]. Indirectly Lemmas 3, 5, 6, 7, 10 are used as well (Case 2, Lemma 2, Lemma 1). So A♯ needs all lemmas of [A], and the text should say so.
2. *(KN).* Add the sentence of 2.5 on regular r; then only the regular case of [KN] is used.
3. *(BP).* Add the second source or the short proof of 2.2.
4. *Lemma 3.* E' may contain the point x(σ_1) of the circle ∣x−x_0∣ = ρ_o; one point does not matter.
5. *Lemma 8.* The proof gives J ≤ 60m; the statement has 100m. Lemma 9 uses 100m. Both are correct.
6. *Size of R_0.* K = 4e^{9600} and terms such as ℒR^{−1/2000} make R_0 enormous. This is allowed by the statement, but it should be said once.

*The errata F1–F5.* All five are correct. F4, F3 and F5 agree with my remarks 1, 2 and 3. F1 (centres in D(0,3R²)): the proofs do work there, since (E3), (E4) hold on D(0,R³) and ∣L∣ ≤ 5R^{2.01}+126R²+3R²+1 ≤ R³. I had passed this point as trivial, because the discs in question matter only if they meet Γ_0 ⊂ Q(0,R²/2) ⊂ D(0,0.71R²), and then their centres lie in D(0,R²+1). F2 is a change of reference.

## 4. Comparison of the two proofs

**4.1. Common skeleton.** Time costs R²/M. Depth M costs M × (area + zeros). A new packing statement says that the deep region around a slow curve of length R has area + zeros ≥ cR√ℒ. So M = R^{1/2}ℒ^{−1/4}. In both proofs the packing comes from the same mechanism: a tiny perturbation of f'/f with about √ℒ oscillations per unit length costs only O(ℒ) in the degree, and complex dynamics bounds the number of solutions of z̄ = r(z) by a multiple of the degree.

**4.2. Common ingredients: could one of them hide a common error?**

| Ingredient | A♯ | mine | Assessment |
|---|---|---|---|
| P{τ_0 > t} = e^{−2t} | (E2), §8(a) | event E_2 | Proved in the paper, Theorem B(a); derived by me earlier from Theorem 1.2 of Nazarov–Sodin–Volberg and Liouville's theorem (`gradient-curve-tail-2/blind_reconstruction_A.md`, (F2)). P ≤ Ce^{−ct} would be enough. No risk. |
| length² ≤ time × drop of U | §8(a), Lemma 7 | part A, Section 4 | One line. No risk. |
| ∇U = conj(f'/f) − z, Hessian −1±∣F∣ | everywhere | everywhere | One line. No risk. |
| f'/f = rational function of degree N+O(ℒ) up to R^{−c} | Lemma 8, Step 1 | Lemma B3 | Taylor polynomial of the zero-free factor. Two different computations (Harnack; Poisson–Jensen). No risk. |
| Fatou's theorem: an immediate basin contains a critical point | inside (KN) | Lemma B7 | The only deep common ingredient. Textbook theorem (Milnor, Theorem 8.6). |
| Gaussian density by Gershgorin's theorem, union over connected lattice sets | [A] (F5), (F6), Lemma 11 | (5.2), Propositions 4 and B10 | Elementary. A♯ uses only ξ_0 at 10-separated points, I use Taylor coefficients at several centres. |
| Theorem D of the paper | Corollary 2 only | two-sided statement only | Not used for either upper bound. |

 *Conclusion.* A common error in the upper bound would have to sit in Fatou's theorem or in the law of τ_0. The first is a textbook theorem. The second follows in a few lines from Theorem 1.2 of Nazarov–Sodin–Volberg and Liouville's theorem, was derived separately in the paper and in my earlier report, and agrees with a Monte Carlo test (Section 5, item 6). I see no danger there. One caution: both of us had read the paper with Theorem D before finding the sharp upper bound, so the two proofs are independent of each other, but not of the knowledge of the expected order. The claim "exact order" depends in addition on Theorem D in both files. I read its proof tonight (Section "Winding gradient curves" of the paper). Its scales are those of both upper bounds: distance of the turns g = 2√(log L), drift v = (gL)^{−1/2}, cost of the depth (√g/π)L^{3/2}, cost of the time ≤ 6√g·L^{3/2}. I found no gap, but I did not recompute its numerical constants.

**4.3. What is different.** These steps share no argument, so they confirm each other.

| Step | A♯ | mine |
|---|---|---|
| Localization | long gradient curve theorem of Nazarov–Sodin–Volberg (E1); the part below −R^{3/5} removed by [A] | initial arc of length R; dyadic levels −2^jK, losses (1+j)^C paid by 2^j |
| Slowness | ∣∇U∣ ≤ R^{−0.1} off a set of measure R^{0.7} | ∣∇U∣ ≤ δ = CK_j/ℓ_j and 1/∣∇U∣ ≤ C/a, both by maximal functions |
| ∣F∣ ≈ 1 on the curve | harmonic measure of the curve (Beurling), zero-free discs of radius R^{−0.001} | covering by Caccioppoli energy (B1); otherwise ∇U is bi-Lipschitz and the arc is short (B2) |
| Several passes | Lemma 7: two passes are never closer than R^{−0.03} (flux) | not needed: U is injective on the curve and maps {∣∇U∣ ≤ δ}, in a disc of radius ϱ where F is almost constant, to a set of measure ≤ 126ϱδ (part A, Lemma 1) |
| Perturbation | c_*((ζ−z*)/2s)^q, four choices | ε cos(kz), ε = δ^{1/2}, k = √ℒ/100, two directions |
| What is counted | all solutions, by winding numbers, ≤ 5d−5 | local maxima = attracting fixed points, ≤ 2d−2 |
| Packing | few zeros ⇒ length ≤ Cs, 12 scales; then stopping radii, length ≤ C(t²+tn^{1/2})/√ℒ | linear in N at once: length ≤ C(1+j)²(N+ℒ)/√ℒ in a disc of radius √ℒ (Dirichlet energy, smooth and rough points) |
| Cost of depth | smoothed potential V, ϱ = (b−V)^{1/2}, ∫_Gϱ², Lemma 13 | two-constants theorem at the crowding radius, Taylor coefficients at several centres |

**4.4. Lemmas of part A that my proof of Theorem E uses.**

| Used in part B | From part A | Proved in full there? |
|---|---|---|
| Sections 1, 2, 4, 8 | good event 𝒢, (0.1), P(𝒢^c) ≤ CR²e^{−R²} | yes, Section 0 |
| tiny squares, (5.1), length of I_p | Lemma 1 (near-critical values) and its proof | yes, Section 1 |
| proof of Lemma B1 | (2.1) and Step 2 (Schwarz–Pick) of the proof of Lemma 2 | yes, Section 2 |
| Section 1 | Lemma 2: through (4.2), only for 2^j > ℒ⁶, and through the proof of Lemma 3 | yes, Section 2 |
| Section 1 | Lemma 3; choice of the level j, (4.1), (4.2) | yes, Sections 3 and 4 |
| Sections 1 and 2; proof of B10 | Proposition 4 with (5.1), (5.2), (5.3) | yes, Section 5 |

 So all lemmas of part A enter, each one is proved in full in `blind_reconstruction_A.md`, and **nothing from the constructor's part A is used.** Quoted without proof in part A: the law of τ_0 (source: see 4.2) and textbook theorems (Jensen and Poisson–Jensen, Harnack, Schwarz–Pick, Frostman, two constants). Part B adds the theorems of Besicovitch, Sard, Fatou, Borel–Carathéodory, Poincaré and the maximal inequality. The new hypotheses of part B (K = R^{1/2}ℒ^{−1/4}, Λ = ℤ[i]∩D(0,2R)) are compatible with these lemmas: Section 4 and Lemma 3 of part A need only KT = R²/64, T ≤ R², K ≥ ℒ. I read both of my files again for this comparison and found no error; they are unchanged.

## 5. Numerical checks (evidence only; one process, about two minutes)

1. Lemma 8, geometry: sup ∣ζ^+−ζ^−∣/(sa) = 6.7 over 4·10⁵ random chords (claimed ≤ 11). The best of the four phase changes, minimized over all possible changes of α, is ≥ 6.5π (needed 3π).
2. Lemma 3: walk on spheres in the slit disc gives the exit probability 0.389 at ϑ/ρ_o = 0.1; the formula gives 0.390. The hitting density has total mass 1.
3. Straight ridge r_0(ζ) = ζ perturbed by c((ζ−3i)/2)^q, q = 12, 24, 40, 60: there are 2, 4, 8, 12 solutions of r(ζ) = ζ̄ near [−1,1], equal to the number of passages of the phase.
4. [A] Lemma 1: in 2·10⁴ random samples ∣∇V∣²/(½log(ρ*/ρ)) ≤ 2.63 (bound 3.48).
5. conj(z+z²)−z−c has 0 zeros near 0 for c = −0.01 and 2 for c = 0.01 (the remark on index 0 in 2.5).
6. Law of τ_0 (`gradient-curve-tail-2/code_blind_A/sanity_checks.py`, run again tonight, 6000 trajectories): P{τ_0 > ½} = 0.362 ± 0.006 (e^{−1} = 0.368), P{τ_0 > 1} = 0.133 ± 0.004 (0.135), P{τ_0 > 2} = 0.0185 ± 0.0017 (0.0183).

## 6. Not checked

The constructor's code; the novelty searches; the book of Garnett and Marshall itself (statement taken from the two sources in 2.2, proof re-derived); the numerical constants of Theorem D.
