STATUS: IN PROGRESS (2026-12-07 14:45 UTC). Duty 1 derivations and comparisons recorded; §§2–10 read line by line (notes
below, to be finalised); quote checked against `data/pdf/P030.txt`; build, code rerun, literature pending.

Interim findings so far: (1) §2, sentence after (2.1): "C_K = 4C" should be "C_K = 8C" (the two differences in (1.2) are
summed, each is ≤ 4C|x−x′|/|x−y|²). (2) `STATUS.md` says "non-concentric pairs of discs"; the paper (correctly) says concentric.

# Paper audit 1 — paper/weak-boundedness

Audited version: `main.tex` md5 15089015a82c6b89efa5f02d0744bd23, `main.pdf` md5 9e7a60430b19309e4f2dc08c666b14aa
(working-tree versions of 2026-12-07 14:23; the md5 of `main.tex` agrees with `STATUS.md`).

## Duty 1. Blind checks of items 1, 3, 4, 5, 6 of "Statements beyond the verified list"

Procedure: for each item I read only the statement (plus the definitions it needs), derived it on paper, and only then read the
written proof. For Lemmas 5.8 and 6.1 the proof follows the statement directly in the source and was visible in the same read;
for those two the derivation below was nevertheless done step by step independently.

### Item 3 — Proposition 8.2 in the form 1 + ½ n^{1/4}

Own derivation (before reading the proof). Everything lives on the finite space of n signs, so all variables are bounded and
θ_m = E[θ_n | F_m] ∈ [0,1]. Put R_l := E[Σ_{l<i≤n} λ_i d_i | F_l], so |R_l| ≤ 1, R_n = 0, and, since u_i := λ_i d_i is
F_{i-1}-measurable, u_i = R_{i-1} − E[R_i | F_{i-1}]. Then
E Σ λ_i θ_{i-1} d_i = E Σ θ_{i-1}(R_{i-1} − R_i) = θ_0 R_0 + E Σ_{i<n} (θ_i − θ_{i-1}) R_i = θ_0 R_0 + E Σ_i Δθ_i ΔR_i,
with ΔR_i := R_i − E[R_i | F_{i-1}] (the predictable part is orthogonal to Δθ_i = s_i d_i). Cauchy–Schwarz:
(E Σ Δθ_i²)^{1/2} = (Var θ_n)^{1/2} ≤ 1/2, and
E Σ_i (ΔR_i)² = Σ_i (E R_i² − E(R_{i-1} − u_i)²) = E R_n² − R_0² + 2E Σ R_{i-1}u_i − E Σ u_i² ≤ 2 E Σ |u_i|
≤ 2√n (E Σ u_i²)^{1/2} ≤ 2√n (E Σ d_i²)^{1/2} ≤ √n,
using R_n = 0, |R| ≤ 1, |u_i| ≤ |d_i| and E Σ d_i² = Var θ_n ≤ 1/4. Hence |E Σ λ_i θ_{i-1} d_i| ≤ |θ_0 R_0| + ½ n^{1/4} ≤ 1 + ½ n^{1/4}.
No sign condition on d_i is needed. (Comparison with the written proof: see below.)

### Item 4 — Lemma 5.7 (Offset) and (5.5)

Own derivation. With r = |t − u|, R = |x − y| = (r² + 4η²)^{1/2}, 0 ≤ R − r ≤ 2η. Smooth part: the i-th term of
K_β(x,y) − K_1(t,u) is ≤ 2^{Mi}·2·‖g′‖·2^{Mi}·2η and vanishes unless r < (15/8)2^{−Mi}; integrating over u gives
≤ 15‖g′‖η Σ_{i≤n} 2^{Mi} ≤ 15·(64/63)‖g′‖ 2^{−Mn} ≤ 15.3‖g′‖2^{−Mn}. Truncation mismatch r ≤ ε < R: it needs an active scale,
so ε ≥ (5/8)2^{−Mn} ≫ η; the u-set has measure ≤ 8η²/ε and the integrand is ≤ 7.5/ε, total ≤ 60η²/ε² ≤ 153.6·2^{−2Mn} ≤ 2^{−Mn}
(as 2^{Mn} ≥ 2^{18}). So δ_β = (16‖g′‖ + 1)2^{−Mn} holds, in both variables by the symmetry D(t,u) = D(u,t). The reduction (5.4)
follows by splitting into the four layer pairs; same-layer pairs are exact by Lemma 5.6(c), and the opposite-layer errors are
≤ δ min(‖f_F^σ‖₁, ‖f_E^τ‖₁), whose sum is ≤ δ min(μ_β(E), μ_β(F)).
(5.5): g′ = ω(· − 3/4) − ω(· − 7/4), two translates with disjoint supports, so ‖g′‖ = ‖ω‖ ≤ 8, δ_β ≤ 129·2^{−Mn}, and
129·2^{−Mn} ≤ 2^{−28} iff Mn ≥ 28 + log₂129 = 35.01, so Mn ≥ 36 suffices. A normalised rescaled standard bump on (−1/8, 1/8) has
sup ≈ 6.63 ≤ 8.
Comparison: the written proof is the same argument with the same constants (15.3, 60·64/25, 2^{18}). Verdict below.

### Item 5 — Lemmas 5.6, 5.8, 6.1

Lemma 5.6 (own derivation before reading the proof). A term (β, i) needs (5/8)2^{−Mi} < |x − y| < (15/8)2^{−Mi} ≤ 15/512 and
min(|s_β(x)|, |s_β(y)|) < 1/4, so both |s_β| < 1/4 + 15/512 = 143/512 < 9/32; parallel lines ≥ 2 apart make these strips
disjoint and locally finite; 2^M ≥ 64 > 3 leaves at most one scale. Size ≤ 2·2^{Mi} < (15/4)/|x − y|; gradient
|∇φ_i| ≤ (‖ζ′‖ + c_Λ + 2π)2^{Mi}, |∇Θ| ≤ ‖g′‖, so |∇_x K| + |∇_y K| ≤ 2(15/8)²(‖ζ′‖ + c_Λ + 2π + 2‖g′‖)/|x − y|² ≤ C/|x − y|²
with C = 8(…), and 15/4 ≤ 16π ≤ C covers the size bound. (b), (c) as stated (on a layer ζ(±η) = 1 and
2^{Mi}Θ(2^{Mi}(x − y)) = κ_i(t − u)). The written proof agrees. Note: any mutual distance > 9/16 + 2η would do; 2 is what
Lemma 5.8 uses.
Lemma 5.8. The first identity uses only 5.6(b) and the hypothesis on ν; bounded E meets finitely many strips, so the sum is
finite. Growth: each block has mass ≤ 1 and a disc meets each layer in a segment of length ≤ 2r, so μ_β(B) ≤ min(4r, 1); for
r < 1/2 the disc meets at most one block (layers of distinct blocks are ≥ 2 − η − η′ ≥ 1 apart); for r ≥ 1/2 the m met lines lie
in a strip of width 2r + 1/4 with gaps ≥ 2, so m ≤ r + 9/8 ≤ 4r (r ≥ 3/8 suffices). Agrees with the written proof.
Lemma 6.1. Lines Y_k = 10k² differ by 40k + 40 ≥ 160; spine points have |s_{β_k}| ≥ 1 and are > 1 from the other lines
(39k − 41 > 1 for k ≥ 5, 40k + 41); the U_k gaps are 39k + 36 ≥ 153. Growth: μ₀(B ∩ U_k) ≤ min(4r,1) + min(2r,k); r < 1 gives
≤ 6r; r ≥ 1 gives Σ_{j<m}(1 + k_j) ≤ Σ(39k_j + 36)/36 ≤ 2r/36 and total ≤ r/18 + 1 + 2r ≤ 4r. Also M_k ≥ 12 (2^{11} < 3600)
and Mn = M_k k ≥ 36, as (5.5) needs. Agrees.

### Item 6 — Lemma 2.1(b), (d) (Remark 2.2 pending)

(b): (⇒) take A′ = aA, using μ(AQ) ≤ μ(AaQ) and A(aQ) = (Aa)Q; (⇐) take A = A′, using μ(A′Q) ≤ μ(A′aQ). Same for balls.
(d): pairings scale by c², measures by c. Both trivially correct and the written proofs agree.

### Item 1 — Proposition 11.1 (own analysis before reading the proof)

Traces on ℝ² × {0}: an axis-parallel cube with centre (c′, c″) and side ℓ has trace c′ + [−ℓ/2, ℓ/2]² if |c″|_∞ ≤ ℓ/2 and ∅
otherwise; its λ-dilate has trace c′ + [−λℓ/2, λℓ/2]² whenever the trace of Q̃ is non-empty. So (W1) and (W2)_a hold or fail
for μ̃ exactly as for μ, with the same (A, C). A ball of centre (c′, c″) and radius r has trace the disc D(c′, (r² − h²)^{1/2}),
h = |c″|, and its λ-dilate has trace D(c′, (λ²r² − h²)^{1/2}) ⊇ λD: concentric, but in general strictly larger than the dilate.
Hence (W3) holds for μ̃ iff it holds for μ (same (A, C), using μ̃(AB̃) ≥ μ(A·trace)), failure of (W4)_a transfers (balls centred
in the plane), but validity of (W4)_a would require bounds for all concentric pairs (D′, D) with radius ratio in [a, ∞), which
the proofs for S and R′ do not provide. So exactly the 3 × 3 non-implications with hypothesis (W1), (W2)_a or (W3) transfer
(witnesses E1, S′, R and the (W3)-part of S), and (W4)_a ⇒ (W1), (W2)_a, (W3) do not. The kernel off the plane is irrelevant for
the pairings, but the proposition requires K̃ to satisfy (2.1) on ℝ^N; this is checked below against the formulas.
