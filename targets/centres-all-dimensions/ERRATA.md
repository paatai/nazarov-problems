Curated by Paata Ivanisvili

# Corrections to `constructor_A.md`, Sections 6 and 7 (from the hostile audit `audit_hostile_T67_BO2.md`)

The text itself is not changed, so that the md5 sum of the audited version stays. No theorem is false; only F5 fills a gap of a proof.

- **F1 (6.3, proof of Lemma 6.2).** Read "S_j ≥ 1 (φ ≤ .38 and .17cos²(.38) > .146 > .1035)" instead of the numbers with .37.
- **F2 (6.3, end of the proof).** Replace "n|q| ≥ (d−2)ζ+t ≥ 8.6; so φ ≥ .885√(2ε)" by: "n|q| ≥ (d−2)ζ+t ≥ d−2−γ_d+1−ε ≥ 8.741−ε. Since √(1−t²) = √(2ε)·√(1−ε/2) and √(1−ε/2)/(8.741−ε) ≤ .1144+10⁻⁵ for 0 ≤ ε ≤ .055 (it decreases), the angle between q and v is at most .1145√(2ε); so φ ≥ .885√(2ε)." The next inequality .1035s/(1+s) ≥ .225ε is then true with .240 instead of .225.
- *F3 (6.2, description of the program).* The difference of the two sides of (6.5) is α²+(1−1/n)β² plus a bilinear function (first term of the maximum) or β² plus a bilinear function (second term). The certificates of the constructor were found and checked in double precision with a margin of 10⁻⁹. The auditor made an independent set of certificates (828 rectangles for d = 10, 182 for d = 11) and verified it in exact integer and interval arithmetic (`code_audit_T67_BO2/verify_T6.cpp`). So the statement (6.6) is proved without floating point arithmetic.
- *F4 (6.5, a numerical remark on the open case d = 9).* The linear programming bound gives (6.6) for d = 9 only for .53 ≤ t ≤ .85, not for all t ≥ .52.
- **F5 (Section 7, *Diameter*: diam L = 1; a step is missing).** The numbers in the text give only 1.0055 for two points of opposite arcs. Insert: "On the arcs R′(y) = −y/√(1−y²) ≤ −T/√(1−T²) < −1.47. Let (x,y) and (−x′,y′) be points of the two arcs, y ≤ y′, δ = y′−y ≤ .17. Then x+x′ = R(y)+R(y′) ≤ 2R(T)−1.47δ ≤ .991−1.47δ, and the square of the distance is at most (.991−1.47δ)²+δ². This is a convex function of δ; it is .991² for δ = 0 and < .58 for δ = .17. So the distance is ≤ .991. Two points of the same arc have a distance < .53, and a point of an arc is not farther from the corner on its own side than from the other corner."
- *F6 (Section 7, "As in the proof of Theorem 4(d)").* Add: "Here f is Lipschitz too: at a point of a level curve {f = t} with the outer normal u, |∇f| = 1/(h_L(u)−h_{I₀}(u)), and in the interior of L only normals occur for which h_L(u)−h_{I₀}(u) is at least 1−2a (diameter) or 1−a (circumradius)." In 4(d) itself the error O(ε²) should be O(ε); the limit does not change.

The blind reconstruction (`blind_reconstruction_T67_BO2.md`) proves Theorem 7 with two polygons and exact rational arithmetic; F5 and F6 are not needed there.

# Corrections to Sections 8 and 9 (from the hostile audit `audit_hostile_A9.md`)

There is no gap and no false statement. The auditor's proposals:

- *G1 (Section 8, Conventions).* "Let P ⊂ K∩∂B be a finite set and λ_p > 0 (p ∈ P) numbers with Σλ_p = 1, Σλ_p p = 0." The step "N ⊥ P" needs positive weights.
- *G3 (Lemma 9.1, approximation).* Take smooth K_i with K ⊂ K_i ⊂ (1+1/i)B, K_i → K, and u_i = ½((1+1/i)²−|x|²) ≥ 0 on K_i; p̄ ∈ K_i; the surface measures together with the normals converge weakly.
- **G4 (Section 9.3, (9.4) for t = 0).** D is not defined for t = 0: read A instead of max(A,D). On the boxes that contain t = 0 only A is used; the same boxes are verified. In closed form the left side at t = 0 is ½(1+√(1+c²)), and it exceeds the right side of (9.5) by at least .018.
- *G5 (Proposition 9.2).* V_κ = θ(1−κy)(1+κt) ≥ 0. So the two terms cross at most once (x* = ∞ is allowed); this is used in the formula for ψ′.
- *G6 (Remark 9.5.1).* The numbers 1.159 and 1.207 are for d = 8 and c = 1; for d → ∞ the difference seems to disappear (numerical observation).
- **G7 (Section 9.3, Verification).** The sentence on the monotonicity of the integrands is not correct for κθcosφ+√(…). Read: "Each integrand is a maximum of sums of terms that are monotone in φ; on a cell each term is replaced by its smaller end value, and the parameters by their worst values in the box." Independent programs with outward rounding (the auditor's and the integrator's) confirm both inequalities.
- *G2, G8, G9* are optional remarks. G2 (|s−o| ≤ 𝓔̂_d R) is already on the sheet (Theorem H(a)).

The paper `centres-circumcentre-high-dimensions` has G4, G5 and G7; G1 and G3 are not needed there, because Theorem 8 is proved as in the blind reconstruction and the divergence inequality is used for all convex bodies.

# Corrections to Section 11 (from the hostile audit `audit_hostile_T10_DO2.md`)

There is no gap and no wrong statement. All points are cosmetic; the complete texts are in Section 4 of the audit.

- *A-1 (Section 11.4).* Rounding: each lower bound is a sum of at most 10⁴ terms of absolute value ≤ 1; so the rounding error is below 10⁻¹⁰, and the required excess is 10⁻⁷. The auditor's own program with directed rounding (`code_audit_T10_DO2/t10_interval/`) verifies the inequality, too.
- *A-2 (H_κ(s) for R_κ² ≤ 0).* Then both bounds are replaced by t/2.
- *A-3 (t = 0).* Then θ = m = 0, and one puts y = h = 0.
- *A-4 (Lemma 11.1, "first for smooth K").* The approximation by smooth bodies is given in Section 1.1 of the audit. The comment in `code/thm10_check.cpp` quotes "(10.7)" for the inequality of Section 11.4.
