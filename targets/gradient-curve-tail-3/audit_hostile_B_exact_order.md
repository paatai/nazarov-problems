Curated by Paata Ivanisvili

# Hostile audit of the second proof of the sharp bound for N064 (`exact_order_B.md`)

Audited file: `exact_order_B.md`, md5 451f73d581b0ae6a60275b39f67a4652 (checked before and after the reading). Read after the constructor's proof, completely, every step recomputed; then a second pass through the delicate steps. It uses `blind_reconstruction_A.md` ("part A", md5 1324b93fd9fab9d062e2cfe7db307999), which I had checked as third reader on 21 December 2026 and read again now. The `cross_check_*` files were not opened before this verdict. Script: `code_audit_A/sharp_check.py`.

## 1. Verdict
| Claim | Verdict |
|---|---|
| Lemmas B1, B2 (covering by energy; \|F\| close to 1 at good points) | VALID |
| Lemmas B3–B6 (rational model in discs of radius √log R; rough points) | VALID |
| Section 6, Lemmas B7, B8 (many local maxima; Fatou's theorem) | VALID |
| Propositions B9 (packing inequality) and B10 (cost) | VALID |
| **Theorem E:** P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}), R ≥ R_0; Corollary F | **VALID** |

**Overall: VALID, complete, no fix needed.** It is a full proof (with part A) of the same theorem and can take the place of the blind reconstruction. Its author states that no constructor or audit file was opened, only the introduction and Theorem D of the paper; the content agrees with this, because the key steps are different (Section 3).

## 2. The steps, recomputed
- **Section 1.** Part A, Section 4 and Lemma 3, use only KT = R²/64, T ≤ R², K ≥ log R: correct for K = R^{1/2}L^{−1/4}. For 2^j > L⁶ Proposition 4 of part A gives exp(−R^{3/2}L²). Good points: |{Mg > δ}|, |{M(1/g) > 1/a}| ≤ ℓ_j/64 each; δ/a = 192²K_jT/ℓ_j² ≤ C2^j(1+j)⁴, so C(1+j) dyadic values of |∇U|, not C log R. Correct.
- **Lemma B1.** Caccioppoli's inequality for ψ = log(1+|F|) ≥ 0, subharmonic off the zeros: ∫(χφ)²|∇ψ|² ≤ 4∫ψ²|∇(χφ)|². Pseudohyperbolic distance (2/3+1/3)/(1+2/9) = 9/11, hence 9ε_1A_0. Correct. The tiny squares cost ≤ R^{−1/6}Σ(1+n_λ).
- **Lemma B2.** With l = 3·10⁴δ: slow part of the arc ≤ 1.7·10⁴δ, fast part ≤ l/4; contradiction. Correct.
- **Lemma B3.** log M_{32r} ≤ CL and N ≤ CR², so |G'| ≤ CR² on D(0,8r); the Taylor remainder of degree 100L on D(0,4r) is CR²2^{−100L} ≤ R^{−60}. Uniform in the centre q. F̃ has ≤ 2N+100L zeros and ≤ 2N poles. Correct.
- **Lemma B4.** Truncation makes ψ constant near the zeros and poles of F̃, so the integration by parts is legitimate; ∫_{D(0,3r)}|z−c|^{−1}dA ≤ 6πr. No logarithm. Correct.
- **Lemmas B5, B6.** Correct: the number of rough discs of each dyadic size is ≤ C(N+L); the sum over the sizes is geometric.
- **Section 6.** (6.1): −1−|F̃| ∈ (−2.223,−1.818), variation ≤ 0.025. The projection I_p has length ≥ c_1ϱ/(1+j); this uses both maximal function bounds. For fine x_a, x_c in two consecutive troughs and x_b between them, U_θ(x_b,g(x_b)) exceeds the maximum over the two vertical sides by 1.5ε−2δϱ−2M_1²δ²−δR^{1/20}−… > 0 for ε = δ^{1/2}, δ ≤ R^{−2/5}; on the horizontal sides ∂₂U_θ points inwards. So there is an interior local maximum for every such pair. The order of the constants (C_2, then C_1) is correct. By Sard's theorem one β makes all critical points nondegenerate, for all i at the same time.
- **Fatou's theorem on attracting cycles (Lemma B7).** Q = σ∘σ is rational of degree d² ≥ 4 and Q'(z_*) = |S'(z_*)|² < 1 (recomputed). The immediate basin of every attracting fixed point contains a critical point c of Q (Milnor, Theorem 8.6), and c or σ(c) is a critical point of S in the same basin. Immediate basins of different fixed points are disjoint, S has ≤ 2d−2 critical points on the sphere. So the bound is 2d−2. This is Proposition 1 of Khavinson–Neumann, checked there; the present proof is shorter and complete, and it needs only strict attraction.
- **Degree.** The finite poles of S_θ are the distinct zeros of P, all simple; at infinity the order is m_θ−1 > deg T. So d ≤ N+201L. The function cos(ke^{−iθ}z) with k = √L/100 is ≤ R^{1/50} in the disc, so 201L Taylor terms suffice. The perturbation costs O(L) in the degree and creates ≍ √L maxima per unit length of ridge: this is where √log R comes from.
- **Proposition B9.** |𝒮_q| ≤ C(1+j)²(N_q+L)/√L; summation over q with bounded overlap. Correct.
- **Union bound over scales (Proposition B10).** Part A, Proposition 4, with discs of radius w = 32√L: 400w² ≤ K̂ holds as K̂ ≥ C_0L². The case E ⊂ D(x_i,3ϱ_i') with ϱ_i' = w is excluded by S ≥ C_0L². The covariance bound (5.2) of part A was recomputed: exponent −(1/2−1/12−1/576)|d|² ≤ −|d|²/4, row sums ≤ ¼. Correct.
- **Section 9.** K_jS_j ≥ c2^j(1+j)^{−4}R^{3/2}L^{1/4}, and 2^j(1+j)^{−4} is bounded from below; ≤ C log log R values of j. Correct.

**Slow and fast parts.** The proof does not need the long gradient curve theorem of the source: it works with the initial arc of length R, which lies in D̄(0,R).

**Special cases tried.** f = e^{αz²/2+pz} (F̃ constant: no zeros or poles, all points smooth); f = z^n (one pole; a critical circle; the bound then only says N+L ≥ c·length·√L); multiple zeros; a ridge of length comparable to r.

**Numerics (evidence only).** On a ridge of length 12 with k = 6 the perturbation creates 11 local maxima (k·length/2π = 11.5). Attracting fixed points of random rational functions: within the bound 2n−2.

## 3. Comparison of the two proofs
| | constructor | second proof |
|---|---|---|
| perturbation | one monomial ((ζ−z*)/2s)^q, q ≍ log R, of f'/f | the wave ε cos(kz), k ≍ √log R, added to log f |
| what is counted | all solutions of r(ζ) = ζ̄ (at most 5n−5) | attracting fixed points only (at most 2d−2) |
| several passes along one ridge | excluded by a flux argument | not needed: U is injective on the curve, so Lemma 1 of part A bounds the total length of all passes |
| regularity of the ridge | Beurling's projection theorem, zero-free discs | energy of log\|F̃\|, Besicovitch covering |
| clusters of zeros, depth | smoothed potential V, Poisson–Jensen formula integrated along the curve | Taylor coefficients of index < ϱ²/16 at separated centres |

Common: the time law and the Cauchy–Schwarz inequality, the rational approximation of f'/f of degree O(log R) in discs of radius √log R, and the circle of ideas of Khavinson, Świątek and Neumann. The common parts were checked separately in each proof.

## 4. Conclusion for the record
Two complete proofs of P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}) by different arguments. With Theorem D of the paper, **Question 12.2 is answered as printed**; only the constants in the exponent are not determined. Status: solved.

## 5. Addendum (22 December 2026, 00:41 PT, after the verdict): fixes of wording
I have now read `cross_check_of_B.md` (by the author of the other proof): the same verdict, VALID, and five points of wording, W1–W5. I checked them. One of them I had missed:
- **W1 (part A, Lemma 1).** The proof compares ∂₂U at two points (x,y), (x',y') of the disc D_0 along a path with a corner, and the corner (x',y) can lie outside D_0, where nothing is assumed. *Fix:* take the corner (x,y') if |x| < |x'| (coordinates from the centre of D_0); one of the two corners always lies in D_0, and both paths give the same bound. Or integrate along the straight segment, which lies in D_0. The constant does not change.

The others are short additions: **W2** (Section 2) use the non-random number S = R^{11/10}/(4(1+j)²) in Proposition 4 of part A; **W3** one β serves all smooth i, as in Section 2 above; **W4** P has no zero in X×Y, because F̃ has no pole in D(p,ϱ); **W5** (Corollary F) P{ℓ_z > 2} < 1, because P{ℓ_0 ≤ 2} is the mean area of {z ∈ [0,1]² : ℓ_z ≤ 2}.

So the exact form of my verdict is: **VALID WITH FIXES, all of them wording (W1–W5).** The words "no fix needed" in Section 1 are to be read with this addendum.
