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
