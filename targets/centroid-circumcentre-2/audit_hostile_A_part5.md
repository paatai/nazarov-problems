Curated by Paata Ivanisvili

# Hostile audit of `constructor_A_part5.md` (N121, Theorem 11: the centroid and the circumcentre relative to the mean width)

**Object:** `constructor_A_part5.md`, md5 c853ab3f54dcb1a8fcd78a91828120cb. Started 22 December 2026, 10:11 PT; first version with the verdict saved 10:23 PT; final 10:25 PT. I opened no `blind_*` file of this part. The files of `centroid-circumcentre-3` were opened only after the verdict had been saved.

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem 11 (a)**: d ≥ 20, every convex body: \|g−o\| < ((d−1)/(2(d+1)γ_d))·w̄(K) | **VALID**, by hand |
| **Theorem 11 (b)**: the same for d ≥ 4 if diam K = 2R | **VALID**; for d = 4 it uses the bound \|g−o\| < c_4R, which rests on a computation (remark R1) |
| **Theorem 11 (c)**: the constant is optimal in both classes, every d ≥ 2 | **VALID** |

No fatal, major or minor error. Three remarks on wording (Section 5).

## 2. The proof, line by line

| Place | What was checked | Result |
|---|---|---|
| Section 2 | V is linear, monotone, V(segment) = length, V(plane convex set) = half of the perimeter; so V is the first intrinsic volume and does not depend on the surrounding dimension | correct |
| Lemma 6 | ∫_H⟨w,u⟩dσ = (γ_d/2)⟨w,p⟩, ∫_H\|⟨w,u⟩\|dσ = (γ_d/2)\|w\|; the factor ½ in (2.1) | correct |
| Setting | NB ⊂ Q; ±(1−η)p = N(±p) ∈ Q; 0 ≤ η < 1 | correct |
| Lemma 7 | min(AΛ,B′(1−Λ)) ≤ AB′/(A+B′); the equality case gives a segment | correct |
| Lemma 8 (i) | AB′ ≥ ⟨Nu,u⟩; concavity and symmetry in the eigenvalues; extreme points of {0 ≤ ν_i ≤ .88, Σν_i = 1}; the ellipse; the 16-gon has half perimeter 2.11266… | correct |
| Lemma 8 (ii) | both index sets are nonempty; Σ_{J_±}λ_j ≤ ½(1+η); (2.2); \|x−x′\|² = 2(1−η)δ+η²; f(0) = 0, f concave, f ≥ 0 on [0,1] for η ≤ ¼; both cases of the last step | correct |
| (3.1), (3.2) | Minkowski–Radon; Theorem `t:go` (c) of the sheet | correct |
| Lemma 9 | the four points form a trapezoid; also in the degenerate case v ∥ p half of the perimeter is the length of the segment | correct |
| (3.3) | identity | correct |
| Lemma 10 | s_* from \|z\| ≤ 1; s_* ≤ 1−(d−1)y needs (3.2); weights λ_j′ = λ_j(1−c_j) with sum 1 and mean −(1−η)p; Minkowski's inequality in L²(λ′) | correct |
| Section 4 | the four cases cover all (η,t) with 0 ≤ η < 1, 0 < t < 1; φ is concave on (0,.12] (second derivative < −3.9+2); f(1) ≥ .2120 for η ≤ .12; φ(η)/√η decreases; in (iv) Σ² ≥ (a+G)²+4aG√(1−s²) because (G−a)² ≥ 0 | correct |
| Section 5 | s ≤ s_* from the contact point −p; Δ²; both squarings (both sides are positive); the left side of (5.1) decreases for d ≥ 4; d ≥ 5 at the end point; d = 4 with c_4 < .68965 | correct |
| Section 6 | the limit cone, 2d/(d+1)−1 = (d−1)/(d+1); w̄(K_ε) → 2γ_d although the centroid does not converge to the midpoint of the limit segment (the centroid is not continuous at degenerate bodies; this is why the needles win) | correct |

**Every numerical estimate** of Sections 2, 4 and 5 was verified in ball arithmetic by an own program (`code_audit_A_part5/constants.py`, 26 checks, all passed). The smallest margins: .2115/2−2/19 = 4.9·10⁻⁴, φ(.055)−.2115 = 4.5·10⁻⁵, .45·.234−2/19 = 3.7·10⁻⁵, φ(.055)/√.055−.902 = 3.3·10⁻⁵, f(1)(.12)−.2120 = 6.6·10⁻⁵. They are small but they are not used together: each one is a separate strict inequality. The bound d ≥ 20 comes from 2/(d−1) < ½φ(.055).

**The constant γ_d** is the mean width of a segment of length 1, that is ∫|⟨e,u⟩|dσ(u) = Γ(d/2)/(√π·Γ((d+1)/2)); it is 2/π for d = 2 and ½ for d = 3. The mean width is the mean of w_K(u) (not of h_K(u)), as on the sheet. Consistent everywhere.

## 3. Own tests (no proof uses them)

* `lemma_tests.py`: Lemmas 7–10 for 40000 random contact sets and bodies, d = 2, 3, with exact values of V: no violation (largest defect 2·10⁻⁸, rounding of √η at needles).
* `revolution.cpp`: local search over bodies of revolution about the direction g−o for 12 dimensions between 2 and 60: the quotient 2G/V(K) tends to 1 at needles and never exceeds 1 for d ≥ 3; for d = 2 it reaches 1.0042 (in accordance with Remark 3 of the text). In a first version r^{d−1} underflowed for d = 60 and gave a wrong value 1.034; with the profile divided by its maximum this disappeared.

## 4. Relation to the second author

`centroid-circumcentre-3/constructor_A2.md` (Theorem 5) has the same constant for d ≥ 4 and diam K = 2R, and for all bodies if d ≥ d_0 with a d_0 that is not estimated. Part 5 gives d_0 = 20. The optimality is the same example.

## 5. Remarks (wording)

* **R1.** Header, "complete proofs below, by hand": part (b) for d = 4 uses Theorem `t:anti` of the sheet, whose proof for 3 ≤ d < 100 contains a computation in interval arithmetic. Part (a) and part (b) for d ≥ 5 are by hand.
* **R2.** Section 7, 2.: the statement on d ≥ 14 (d ≥ 10) is not proved and must not go on the sheet.
* **R3 (credit).** Section 10: the known inequality V(K) ≥ 2R, with equality only for segments, is due to J. Linhart, Arch. Math. (Basel) 29 (1977), 558–560. Give the reference. Lemma 8 is a stability version of it. A stability theorem with constants that depend on the dimension is known: K. J. Böröczky, D. Hug, *A reverse Minkowski-type inequality*, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, arXiv:1909.00782, Theorem 1.4 (read). Lemma 8 is elementary and has numerical constants that do not depend on the dimension; the proof here needs this.

## 6. Known and new

Searches on 22 December 2026, 10:19–10:23 PT (web, arXiv, Crossref): no result on the centroid and the circumcentre relative to the mean width. **Theorem 11: new as far as I can tell.** Open: general bodies for 3 ≤ d ≤ 19, and the constant for d = 2 (it is larger than the one of the formula).

## 7. Wording that I accept for the sheet

The theorem of Section 12 of the text. In the list of open problems: "relative to the mean width, for general bodies if 2 ≤ d ≤ 19".
