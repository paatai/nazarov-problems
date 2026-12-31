Curated by Paata Ivanisvili

# Corrections to `constructor_A.md` (from the hostile audit `audit_hostile_A.md`)

No proof changes. F1 to F4 concern remarks, K1 to K3 are cosmetic. The complete replacement texts are in Section 3 of the audit. The file `constructor_A.md` is the audited version and was not edited.

- **F1 (Section 5, last bullet).** The reason given for the asymptotics of h*_d is wrong: Corollary 3 (c) alone gives only (1/√2)(1−(3/2+√2)/d). Read: "By Corollary 3 (b), h*_d ≥ (1/√2)(1−4/d)+O(d⁻²); by Theorem 2, h*_d ≤ Δ_d, so the formula of the sheet gives h*_d = (1/√2)(1−4/d)+O(d^(−3/2))."
- **F2 (Conjecture, second half; last line of Section 11).** "h*_d = h_{m,d} with m = max{1, ⌊(d−1)/2⌋}" is contradicted by numbers for d = 11, 13, 15, where m = 4, 5, 6 gives larger values than ⌊(d−1)/2⌋ = 5, 6, 7. Read: "Δ_d = h*_d for every d ≥ 2" as the conjecture, and as a numerical remark: the maximum over m is attained for m = 1 (d ≤ 4), 2 (d = 5, 6), 3 (d = 7, 8), 4 (d = 10, 11), 5 (d = 12, 13); for d = 9 the values for m = 3 and m = 4 are nearly equal. Some values of the table in Section 5 for m ≥ 3 can be raised (table in F2 of the audit).
- **F3 (Section 6, after Lemma 5; ledger L5).** "Only the heights s_j enter" holds for C = 1, and over the full simplex for every C. Over a proper face and for C ≠ 1 the shape of the contact simplex enters, too.
- **F4 (Section 11, sentence after the theorem).** "Numerically this is so" says too much. The experiments cover regular contact simplices, tilts up to 0.4 and special families of bodies. Also h*_4 = c_4/2 is numerical.
- *K1 (Section 11).* T ≢ 0, and K is named in the theorem.
- *K2 (Section 3).* After "upper semicontinuous version": T² ≤ q_m remains true, because q_m is continuous.
- *K3 (Lemma 5).* The points p_0, …, p_n are affinely independent with 0 in the relative interior of their hull.

Theorem K of the sheet uses the texts of F1, F2, F4 and K1. Lemma 5 and Sections 6 to 8 are not on the sheet.

# Corrections to Part 2 (from the hostile audit `../centres-all-dimensions/audit_hostile_T10_DO2.md`)

There is no gap and no wrong theorem. The complete texts are in Section 4 of the audit.

- **B-1 (side remarks; no theorem depends on them).** *Part 1, Section 5:* the sentence "(A rigorous bound h_{2,4} < 0.3447 is a by-product of the certificates of Part 2.)" is wrong; the certificates of Part 2 give only h_{2,4} ≤ .3592. *Part 2, Section 7:* read "For d = 4 it says Δ_4 = h*_4, and numerically h*_4 = h_{1,4} = c_4/2 (h_{2,4} = .3433)."
- *B-2 (table in Section 5).* The bound is the maximum of (M_i+ρ_i)/(2(1+b_{i−1}))^{1/2} and, if e_d < 1, of (d/(d+2))^{1/2}/(2(1+e_d))^{1/2}. For d = 24, 28, 40, 44, 48 the second number is the larger one.
- *B-3 (Section 5).* The shift τI is not necessary: all 3610 matrices in the two files are exactly positive definite.
- *B-4 (definition of the cone B_δ).* The monomials m_i contain only u and h, because x is fixed when the sum over j is taken.

# Corrections to Part 3 (from the hostile audit `audit_hostile_part3.md`)

There is no gap in Theorem 13, Corollary 14 and Lemmas 15 to 18. The complete texts are in Section 6 of the audit.

- **C-1 (proposed text for the sheet).** "Isolated maxima" says more than Theorem 13. It is justified by Theorem 13′ of the audit. The sheet does not use this wording.
- *C-2 (improvement).* The logarithm in (5.7) is not necessary; the audit has a replacement with much better constants, which matters only for an explicit ε_0.
- **C-3 (Remark 1 of Section 6).** "It gives nothing for d ≥ 5" is wrong; a corrected remark is in the audit. No theorem depends on it.
- *C-4 (Section 2).* "The proof works for every d ≥ 3" needs an extra word for d = 3 (there ε = .612 is larger than c_3 = .597); read "for every d ≥ 4".
- *C-5 (Lemma 16 (b)).* The zero is .6981, not .6982; the numbers after it are right.
- *C-6 (Lemma 18).* Ball's theorem without symmetry: for 1/t = 1/r+1/s one has t(x+y) = (t/r)(rx)+(t/s)(sy), so his one-dimensional lemma applies.

# Corrections to Part 4 (from the hostile audit `audit_hostile_part4.md` and the blind reconstruction `blind_reconstruction_part4.md`)

There is no gap in Theorem 19 and in Lemmas 20 to 28 (hostile audit). Theorem 19 and Lemmas 20, 23, 27, 28 are also proved in the blind reconstruction. The complete texts are in Section 7 of the audit. The file `constructor_A_part4.md` is the audited version and was not edited.

- **P4-1 (Section 6, documentation).** The Gram matrices are not stored (about 270 MB). `code/store3.cpp` generates them from `cells_part4.txt`, and every generated matrix is verified; the proof is the verified run. The auditor's exact verification (`code_audit_part4/own_verify_p4.py`) is a second proof of Proposition 26.
- **W (Lemma 28: its title, and the row "L27, L28" of the ledger; found by the blind reader, Section 4 of his report). Dated correction, 30 December 2026, 16:40 PT.** "From five to four contact points" is wrong as it stands. Read: **"from five contact points to four points of the body".** The four points Φ(p_j) with 0 in their convex hull are points of K' = Φ(K) inside the unit ball. They are not contact points. The same short form is in the table of the hostile audit and in the title of Statement 5 for the blind reader.
  - *How the lemma may be used.* A theorem on four contact points is not enough for the case of five contact points. One has to bound the centroid of the convex bodies in the unit ball that contain the four points p_j' = Φ(p_j) inside the ball, and one has to use where these points are: |p_j'|² = 1−a(1−⟨p_j,v⟩)²/(1+a)². The condition "0 is in the convex hull of four points of K'" alone says nothing. It is true for every convex body that contains 0, and for these bodies |g(K')|/diam K' can be close to 4/5 (a small thin cone in ℝ⁴ with 0 near its apex). So the last paragraph of Section 4 of the blind report is right as an implication, but a bound |g| < (c_4/2)·diam K cannot be true for all bodies that are named there.
  - *Sharper remark (integrator).* If five contact points are necessary, then a > 0, because for a = 0 the point 0 is on the boundary of the convex hull and so in the convex hull of at most four contact points. If a > 0, then all four points (those with μ_j > 0) lie inside the ball, K' meets the unit sphere at most in v, and the unit ball is not the smallest ball that contains K'. So 0 is not the circumcentre of K'. *Proof.* For |x| ≤ 1 and s = ⟨x,v⟩ we have 1−|Φ(x)|² = (1−|x|²)/(1+a) + a(1−s)²/(1+a)², and this is 0 only for x = v. Suppose p_j = v and μ_j > 0. Then (−av−μ_jv)/(1−μ_j) = −((a+μ_j)/(1−μ_j))v is in the convex hull of the other points, and (a+μ_j)/(1−μ_j) > a. This contradicts the choice of a. If the unit ball were the smallest ball that contains K', then 0 would be in the convex hull of K' ∩ ∂B ⊂ {v}. ∎ (Test: 4000 random sets of five contact points, no exception.)
  - *Where the file uses the lemma (checked line by line, 30 December 2026).* The statement of Lemma 28, its proof and the sentence after it ("four points p_j' in the unit ball with 0 in their convex hull") have the right form. The proof of Theorem 19 does not use Lemma 28. It begins with contact points of K itself, and Lemma 20 is stated for points of K in the plane E. Lemma 27 is for contact points only, because its proof uses |p_j| = 1. For points of the ball the right side becomes m_i+m_l−2⟨r_i,r_l⟩, where m_i is the mean of |p_j|² over the group i. The numerical remark at the end of Section 7 speaks of certificates that use four contact points; for a body that needs five contact points they have to use four points of the ball.
- *P4-2 (Section 6, item 1).* Rump's criterion is applied to the factorization of the library, under the standard error analysis; the exact verification of the audit does not need it.
- *P4-3 (Lemma 25).* The letter f is used for the function and for the unit vector: read f(ω_f) with ω_f = f.
- *P4-4 (end of Section 5, χ_0 > 119.2°).* For ξ_2 = .02 the cosine is ≥ .4848 (not .4849); it is larger than cos 62°.
- *P4-5 (Section 2).* One contact point is impossible; if o is on a side of the triangle, its end points are antipodal. So otherwise o is in the interior and the triangle is acute.
- *P4-6 (Section 6).* The inclusion of Q can be checked at the four corners of a cell only.
- *P4-7 (Lemma 28).* a ≤ 1, and for a = 0 the map is the identity.
