STATUS: RE-REVIEW ROUND 1 FINAL (2026-12-07 15:15 UTC). Round-1 verdict: PASS (paper may be marked final; no remaining
required changes; two optional cosmetic items O-rr1 and O-rr2). See "Re-review (round 1)" at the end. The original audit
below (2026-12-07 14:53 UTC) had verdict PASS WITH MINOR REVISIONS: one required change (R1, a wrong constant in §2 that
affects no result) and nine optional ones. All five blind-checked items are VALID.

# Paper audit 1 — paper/weak-boundedness

Audited version: `main.tex` md5 15089015a82c6b89efa5f02d0744bd23 (887 lines; agrees with the md5 recorded in `STATUS.md`) and
`main.pdf` md5 9e7a60430b19309e4f2dc08c666b14aa (21 pages), working-tree versions of 2026-12-07 14:23 UTC; `STATUS.md` md5
22af36585ff3dddac00252b54000106a. Scratch work is in `/tmp/wb_audit1/`. My own check code is `code_audit1/check_prop82.py`
(3.5 KB, single-threaded). I did not open `AUDIT_paper_2.md`. Line numbers below refer to `main.tex`.

## Duty 1. Blind checks of items 1, 3, 4, 5, 6 of "Statements beyond the verified list"

Procedure: for each item I read only the statement and the definitions it needs, derived it, and only then read the written
proof. For Lemmas 5.8 and 6.1 the proof follows the statement directly in the source and was visible in the same read; for
these two I still did the derivation below step by step on my own before comparing.

### Item 3 — Proposition 8.2 in the form 1 + ½ n^{1/4}: VALID

Own derivation. Everything lives on the finite space of n signs. Since θ_n ∈ [0,1] and (θ_m) is a martingale,
θ_m = E[θ_n | F_m] ∈ [0,1]. Put R_l := E[Σ_{l<i≤n} λ_i d_i | F_l], so |R_l| ≤ 1 and R_n = 0. Since u_i := λ_i d_i is
F_{i−1}-measurable, u_i = R_{i−1} − E[R_i | F_{i−1}]. Then
E Σ λ_i θ_{i−1} d_i = θ_0 R_0 + E Σ_i Δθ_i ΔR_i, with Δθ_i = s_i d_i and ΔR_i := R_i − E[R_i | F_{i−1}]
(the predictable part of R_i − R_{i−1} is orthogonal to Δθ_i). By Cauchy–Schwarz, (E Σ Δθ_i²)^{1/2} = (Var θ_n)^{1/2} ≤ 1/2, and
E Σ_i (ΔR_i)² = E R_n² − R_0² + 2E Σ R_{i−1}u_i − E Σ u_i² ≤ 2E Σ |u_i| ≤ 2√n (E Σ d_i²)^{1/2} ≤ √n.
Hence |E Σ λ_i θ_{i−1} d_i| ≤ 1 + ½ n^{1/4}. No sign condition on d_i is needed.

Comparison. The written proof (lines 682–692) is the same argument. It applies Cauchy–Schwarz to the full increments
ΔR_m = R_m − R_{m−1}, using E[s_m d_m R_{m−1}] = 0 and E[R_{m−1}ΔR_m] = −E[R_{m−1}λ_m d_m]; this gives the same bound √n.
All steps are correct, including E Σ d_m² = E(θ_n − θ_0)² ≤ 1/4 (θ_0 constant, θ_n ∈ [0,1]).

Independent numerical check (`code_audit1/check_prop82.py`, 2 s). For a fixed predictable d, the supremum over predictable λ
under |λ_i| ≤ 1 and constraint (a) is a linear program, which I solved exactly for n = 4, 6, 8, 10, 12 and ten families of d
(constant, "bold" and "half-bold" play, stopped walks, random). The largest ratio of the optimum to 1 + ½n^{1/4} is 0.29.
This is evidence, not a proof, since the outer choice of d is heuristic.

### Item 4 — Lemma 5.7 (offset) and (5.5): VALID

Own derivation. Write r = |t − u| and R = |x − y| = (r² + 4η²)^{1/2}, so 0 ≤ R − r ≤ 2η.
- Smooth part. The i-th term of K_β(x,y) − K_1(t,u) is at most 2^{Mi}·2‖g′‖·2^{Mi}·2η and vanishes unless r < (15/8)2^{−Mi}.
  Integrating over u gives at most 15‖g′‖η Σ_{i≤n} 2^{Mi} ≤ 15·(64/63)‖g′‖2^{−Mn} ≤ 15.3‖g′‖2^{−Mn}.
- Truncation mismatch (r ≤ ε < R). This needs an active scale, so ε ≥ (5/8)2^{−Mn} ≫ η. The set of such u has measure at
  most 8η²/ε and the integrand is at most 7.5/ε, so the total is at most 60η²/ε² ≤ 153.6·2^{−2Mn} ≤ 2^{−Mn} (as 2^{Mn} ≥ 2^{18}).
- So δ_β = (16‖g′‖ + 1)2^{−Mn}, in both variables by the symmetry D(t,u) = D(u,t).
- The reduction (5.4) follows by splitting into the four layer pairs. Same-layer pairs are exact by Lemma 5.6(c). The
  opposite-layer errors are at most δ min(‖f_F^σ‖₁, ‖f_E^τ‖₁), and these sum to at most δ min(μ_β(E), μ_β(F)).
- (5.5). g′ = ω(· − 3/4) − ω(· − 7/4) is a pair of translates with disjoint supports, so ‖g′‖ = ‖ω‖ ≤ 8 and δ_β ≤ 129·2^{−Mn}.
  Moreover 129·2^{−Mn} ≤ 2^{−28} iff Mn ≥ 28 + log₂129 = 35.01. All examples have Mn ≥ 36: in S and S′, M_k ≥ 12 and k ≥ 3; in
  R and R′, M_n n ≥ 24·2^{10}. A normalised standard bump rescaled to (−1/8, 1/8) has sup ≈ 6.63 ≤ 8 (the paper's code uses
  one with sup 6.90).

Comparison. The written proof (line 449) is the same argument with the same constants (15.3, 60·64/25, 2^{18}). It has one
typo; see O2.

### Item 5 — Lemmas 5.6, 5.8, 6.1: VALID

- Lemma 5.6 (derived before reading the proof).
  - A term (β, i) needs (5/8)2^{−Mi} < |x − y| < (15/8)2^{−Mi} ≤ 15/512 and min(|s_β(x)|, |s_β(y)|) < 1/4. So both |s_β| are
    below 1/4 + 15/512 = 143/512 < 9/32.
  - Parallel lines at least 2 apart make these strips disjoint and locally finite, and 2^M ≥ 64 > 3 leaves at most one scale.
  - Size: at most 2·2^{Mi} < (15/4)/|x − y|.
  - Gradient: |∇φ_i| ≤ (‖ζ′‖ + c_Λ + 2π)2^{Mi} and |∇Θ| ≤ ‖g′‖. So |∇_x K| + |∇_y K| ≤ 2(15/8)²(‖ζ′‖ + c_Λ + 2π + 2‖g′‖)/|x − y|²,
    which is at most C/|x − y|² with C = 8(…); and 15/4 ≤ 16π ≤ C covers the size bound.
  - (b) and (c) hold as stated, since ζ(±η) = 1 on a layer and 2^{Mi}Θ(2^{Mi}(x − y)) = κ_i(t − u).
  - The written proof agrees. Any mutual line distance above 9/16 + 2η would do here; the value 2 is what Lemma 5.8 uses.
- Lemma 5.8.
  - The first identity uses only Lemma 5.6(b) and the hypothesis on ν. A bounded E meets finitely many strips, so the sum is
    finite.
  - Growth: each block has mass at most 1, and a disc meets each layer in a segment of length at most 2r; so
    μ_β(B) ≤ min(4r, 1).
  - For r < 1/2 the disc meets at most one block, since layers of distinct blocks are at least 2 − η − η′ ≥ 1 apart.
  - For r ≥ 1/2, the m lines met lie in a strip of width 2r + 1/4 with gaps of at least 2. So m ≤ r + 9/8 ≤ 4r (r ≥ 3/8
    suffices).
  - The written proof agrees.
- Lemma 6.1.
  - The lines Y_k = 10k² differ by 40k + 40 ≥ 160.
  - Spine points have |s_{β_k}| ≥ 1 and are more than 1 away from the other lines (39k − 41 > 1 for k ≥ 5, and 40k + 41).
  - The gaps between the U_k are 39k + 36 ≥ 153.
  - Growth: μ₀(B ∩ U_k) ≤ min(4r, 1) + min(2r, k). For r < 1 this gives at most 6r. For r ≥ 1 the sum is at most
    Σ_{j<m}(1 + k_j) ≤ Σ(39k_j + 36)/36 ≤ 2r/36, and the total is at most r/18 + 1 + 2r ≤ 4r.
  - M_k ≥ 12 (since 2^{11} < 3600), so M_k k ≥ 36, as (5.5) needs.
  - The written proof agrees.
- Line spacings used with Lemma 5.8: S′ uses k/(√2η_{k+2}), R uses 20n + 10 and R′ uses n/(√2η_{n+1}); all are at least 2.

### Item 6 — Remark 2.2 and Lemma 2.1(b), (d): VALID (optional wording O6, and O3 for strictness)

Lemma 2.1(b): (⇒) take A′ = aA, using μ(AQ) ≤ μ(AaQ) and A(aQ) = (Aa)Q; (⇐) take A = A′, using μ(A′Q) ≤ μ(A′aQ); the same
works for balls. Lemma 2.1(d): pairings scale by c² and measures by c. Both are correct, and the written proofs agree.

Remark 2.2 (lines 178–180), checked claim by claim:
- The NTV conventions are stated correctly. Cubes come from [0,1)^N by dilations and shifts (`P030.txt` line 91), B(x,r) is
  open (line 71), and the balls of the weak boundedness conditions are not specified ("One can also replace cubes by balls").
- **Failing conditions.** In every example the witnesses contain or miss the relevant segments, up to segment endpoints on
  faces, which are μ-null:
  - E1: Q_k, aQ_k, B_k, aB_k. For aQ_k this is strict: η_k ≤ 2^{−j_0−4} < (a−1)/2, line 302.
  - S: Q_k and aQ_k.
  - S′: B_k and aB_k.
  - R: Q_n. R′: B_n.

  So the open and half-open versions give the same left-hand sides, and the right-hand sides can only decrease. The single
  exception is Proposition 6.5 (line 560): "η_k ≤ (a−1)/2" allows equality, which would put the upper layer on the top face of
  aQ_k. Taking k larger fixes this; see O3.
- **Holding conditions.** The claim is true, and I checked it two ways.
  - Open cubes and open balls follow from the closed case by inner approximation, with no knowledge of the examples. Take
    closed concentric Q_δ ↑ Q°. Then aQ_δ ↑ (aQ)°, AQ_δ ⊂ AQ° and A·aQ_δ ⊂ A·(aQ)°, and dominated convergence for the bounded
    truncated integrands transfers the bounds with the same (A, C).
  - Half-open cubes do not follow this way, because the inner approximants dilate to the open cube. They do follow from the
    specific proofs, which I re-ran for half-open sets:
    - the case analysis of Proposition 9.3, with half-open V and V_a;
    - the crossing bound of Lemma 7.1, where C^± become half-open intervals with the same endpoints;
    - the chord inclusions (1), (2) of Proposition 10.1 and the inclusions B̄(q,ℓ) ⊂ 3Q and B̄(q,2R) ⊂ 3B, which still hold
      strictly.
  - The list "only the following facts are used" is therefore not literally exhaustive: elementary metric inclusions and
    chord formulas are also used. They hold verbatim for the open and half-open versions, so this is a wording point (O6).
- **Theorem 1.2.** Hyperplanes and spheres are μ-null for d > N − 1. Correct: cover by (R/δ)^{N−1} balls of radius δ, whose
  total mass is at most (R/δ)^{N−1}δ^d → 0.
- **Orientation.** "Axis-parallelism is used in Example S′" is correct: a 45° square with a side between the layers breaks
  (W1). "Examples E1 and S do not depend on the orientation of the cubes" is correct if read as "remain valid when cubes of all
  orientations are admitted":
  - In E1, the conditions that hold, hold for all sets.
  - In S, the conditions that hold concern balls.
  - In both, the failing conditions are witnessed by axis-parallel squares.

  R′ (balls only) would also qualify; R is not claimed. A clarifying sentence is suggested in O6.

### Item 1 — Proposition 11.1 (N ≥ 3, d = 1, by embedding): VALID

Own analysis (before reading the proof).
- **Cubes.** An axis-parallel cube with centre (c′, c″) and side ℓ has trace c′ + [−ℓ/2, ℓ/2]² if |c″|_∞ ≤ ℓ/2, and ∅
  otherwise. When the trace is non-empty, the λ-dilate has trace c′ + [−λℓ/2, λℓ/2]². So (W1) and (W2)_a hold or fail for μ̃
  exactly as for μ, with the same (A, C).
- **Balls.** A ball of centre (c′, c″) and radius r has trace D(c′, (r² − h²)^{1/2}) with h = |c″|. Its λ-dilate has trace
  D(c′, (λ²r² − h²)^{1/2}) ⊇ λD. This is concentric with D but strictly larger than λD for 0 < h < r: the radius ratio exceeds
  a, since (a²r² − h²) − a²(r² − h²) = (a² − 1)h². Hence:
  - (W3) holds for μ̃ iff it holds for μ, with the same (A, C), using μ(A·D) ≤ μ̃(AB̃).
  - Failure of (W3) and (W4)_a transfers, using balls centred in the plane.
  - Validity of (W4)_a does not transfer: it would need bounds for all concentric pairs with radius ratio in [a, ∞), which the
    proofs for S and R′ do not provide.
- **Which implications survive.** Exactly the 3 × 3 non-implications with hypothesis (W1), (W2)_a or (W3) transfer. The
  witnesses are E1 (four), S′ (four), R (W2a ⇏ W1) and the (W3) part of S (W3 ⇏ W1, W3 ⇏ W2a); their union is the nine listed.
  The three with hypothesis (W4)_a would need S and R′ with (W4)_a valid in ℝ^N, so they are correctly not claimed.
- **Kernel.** K̃ uses Ψ(Z) = Z₁h(|Z|) and Θ(Z) = g(|Z|), with φ evaluated at the first two coordinates. It satisfies (2.1),
  is antisymmetric or symmetric, and is C^∞ off the diagonal, by the proofs of Lemmas 4.1 and 5.6 with slabs and spherical
  shells in place of strips and annuli. The pairings are only evaluated on the plane, where K̃ = K.

Comparison. The written proof (lines 847–855) and the remark after it (line 858) say exactly this, including that the trace of
a dilated ball is not the dilate of the trace and that the three (W4)_a-implications are left open (also listed in Question
11.3). The wording "pair of concentric discs" in the paper is correct. `STATUS.md` line 62 says "non-concentric", which is
wrong; this is not a paper issue (O9).

## Duty 2. Verified core as written (Theorems 1.1–1.2, §§2–10)

I read Theorems 1.1 and 1.2 and all proofs in §§2–10 line by line and recomputed every numerical constant. The only error is
the one in R1.

- **§2.** Lemma 2.1 is correct. Line 176 is wrong: (1.2) bounds the *sum* of the two differences, each of which is at most
  4C|x − x′|/|x − y|², so (2.1) gives C_K = 8C, not 4C. The constant is free and no result depends on it, but the sentence is
  false as written (R1).
- **§3, Theorem 1.2.** All constants are correct:
  - Lemma 3.1: C₂ = 6N√N·2^{3N−2}/v_N and C₀ = 2^{N−1}C₂/(1 − 2^{−(d−N+1)});
  - the partition of aQ ∖ Q into 2N sets F_{m,±}, giving 4NC_KC₀;
  - the ball case with 2C_KC₀;
  - the explicit constants in line 138, which match the proof (line 215).

  Only the size condition is used, as stated. For N = 1 all four conditions are equivalent (cubes are balls).
- **§4, Example E1.**
  - the lacunary fourth moment (12k² − 6k − 24(k − 2)₊)/16 ≤ 3k²/4 and ∫|F_k| ≥ (k/6)^{1/2};
  - the constants 4/0.96 ≤ 4.2 and 4.2/48 ≤ 0.1;
  - N_a, the error bound ℰ*, the "room to spare" η_k < (a − 1)/2, and antisymmetry for (W1) and (W3).
- **§5.**
  - Lemma 5.2: error 2π2^{−M} and the factor 2/π;
  - the periodisation identity;
  - Lemma 5.4: (a) 28.1|J|, (b) 4·min‖·‖₁ per scale, (c) 12.2ℓ;
  - Lemmas 5.6–5.8 as in Duty 1.
- **§6, Example S.**
  - Lemma 6.2's exact identity Σ E[θ_{i−1}D_i] = E|S|/4 (i.e. E[θD] = ½E[D]), E|S_k| ≥ (k/2)^{1/2}, and the error constants
    0.044 and 0.075;
  - 40.2 and 48.4;
  - Lemma 6.4's 6k^{3/2}2^{−12k};
  - Proposition 6.5: (W1) and (W2)_a fail; (W3) holds with A = 3 and (W4)_a with A = 3a.
- **§7, Example S′.**
  - the crossing bound 4η_k;
  - Proposition 7.2's 0.44, 0.43, 28.2 and 40.4.
- **§8.**
  - Lemma 8.1: d = 1/(16√n), r = ⌊16√n⌋ ≥ 512, stopping at 4√n, and θ_m ∈ (0,1); (a) holds with rd ≤ 1.
  - Lemma 8.1(b): x·clip(x) ≥ x² − x⁴/4 (the minimum 1 − 2/√3 + 2/(3√3) > 0 is right), E X⁴ = 3 − 2/r, Doob's inequality
    (checked against [Du] Thm 4.4.2) with γ = 4/√n, p^{1/2} ≤ (2e^{−8})^{1/2} = 0.0259, 0.099, 3.99, and
    (1/(256n))(n/2)(0.099)(3.99) = 7.715·10⁻⁴ ≥ 7.7·10⁻⁴.
  - Proposition 8.2 as in Duty 1. Remark 8.3 is labelled heuristic.
- **§9, Example R.**
  - Lemma 9.1: 2^{10−M} and 6.609 ≤ 6.7, and the 1/16 error used in Remark 8.3;
  - Lemma 9.2: 31.7115 ≤ 31.8 and 18.659 ≤ 18.7;
  - Proposition 9.3: (W2)_a with A = a via cases A, B1, B2 (B2 uses n₀(a)) and C, with 44, 30.9, 62.7, C_a and the threshold
    6.4a/(a − 1); (W1) fails.
- **§10, Example R′.** Proposition 10.1 with A = 3a: 15n, 3.2a·r_*, the chord inclusions (1) and (2), 105, and
  123.7 ≤ 123.8.
- **Match with the verified arguments.**
  - The paper follows `targets/weak-boundedness/constructor_A.md` §§4–6 with the post-audit fixes of `AUDIT.md` applied:
    R-1 ((W2)_a with A = a), R-2 (the finitely many n < n₀(a), now case B2) and R-3 (only Lemma 5.4(b), (c) are used for the
    Λ-kernel; (a) is replaced by Lemma 9.2).
  - The optional points of `AUDIT.md` are also implemented: axis-parallel cubes declared (lines 85, 94), the line spacing in
    S′, and the heuristic label.
  - Two routes differ from constructor_A, and I verified both directly: Lemma 6.2 is now an exact computation, and
    Proposition 10.1 uses the inclusion route with A = 3a.
- **Code rerun.** `code/check_constants.py`, copied to `/tmp/wb_audit1/` and run single-threaded (OMP/BLAS threads = 1,
  `taskset -c 0`), finishes in 3.9 s. Its output is byte-identical to `code/check_constants.txt` and ends "All checks passed."

## Duty 3. Wording vs status

- **Abstract and §1.3.** The claims (twelve non-implications in ℝ², d = 1, every a > 1; equivalences for d > N − 1;
  N = 1) match Theorems 1.1 and 1.2 and their proofs. The kernels are described correctly as smooth CZ kernels of dimension 1.
  The remark that all four conditions hold with A = a for L²-bounded operators is correct.
- **Tables 1 and 2.** All 12 entries and the hold/fail pattern of each example are correct.
- **Scope.**
  - Proposition 11.1 is stated precisely: nine implications, N ≥ 3, d = 1. The three remaining ones are named as open (line
    858, Question 11.3).
  - Remark 8.3 is labelled "heuristic" and says what is not proved.
  - (W4)_a in S and R′ is proved with A = 3a and is presented that way.
  - Rotated cubes are discussed only in Remark 2.2 and after Lemma 7.1.
- **Novelty.** Stated only as "The examples below are new as far as we can tell", with the literature caveat "We have not
  found a comparison of the four definitions in the literature". Theorem 1.2 is presented as elementary.
- **Questions 11.2–11.4.** They are open questions, not claims. In Question 11.3, "0 < d < 1 in ℝ²" is a special case of
  "non-integer d" (O7).
- No overclaiming found.

## Duty 4. Citations and quotations

- **NTV quotation (lines 56–66).** Verbatim, up to OCR, against `data/pdf/P030.txt` lines 687–709. Its location is correct:
  §0.3.3 "A priori boundedness" (which begins at line 602, p. 164), last paragraphs before §0.4, pp. 166–167. The p. 155 quote
  "alternative definitions (not equivalent) that would also work" is at lines 216–217, right after Theorem 0.3 (cited as
  Theorem 0.3, correct).
- **"This is the definition of [NTV, §0]" (line 79).** NTV (lines 119–127) bound the two differences *separately* by
  C|s − s₀|^α/|t − s₀|^{d+α}, for some α > 0. The paper sums them and takes α ∈ (0, 1]. The kernel class is the same (α > 1
  forces K = 0, and the constants change by at most a factor 2), so this is fine up to the constant. Suggested precision in O1.
- **[To01].** Downloaded to /tmp (arXiv math/0006039). Definition 1.2 (weak boundedness) bounds ⟨T_εχ_Q, χ_Q⟩ by Cμ(ρQ) for all
  cubes Q, uniformly in ε; its cubes are closed, axis-parallel and centred on supp μ. So "cubes in Tolsa's T(1) theorem" is correct.
- **[HM].** Downloaded to /tmp (arXiv 0911.4387, published J. Geom. Anal. 22 (2012)). §2.7 is |⟨Tχ_B, χ_B⟩| ≤ Aμ(ΛB) for all
  balls. So "balls in the work of Hytönen and Martikainen" is correct.
- **[Du] §4.4.** Checked against the 5th edition (author's PDF, in /tmp). §4.4 is "Doob's Inequality, Convergence in L^p,
  p > 1", and Theorem 4.4.2 (λP(max X_m⁺ ≥ λ) ≤ E X_n⁺ for submartingales) is what Lemma 8.1 uses with X_m = e^{γW_m}.
- **[Zy, Chapter V].** Vol. I, Chapter V "Special trigonometric series" contains §6 "Lacunary series" (p. 202), so the
  citation is correct. "Chapter V, §6" would be more precise (O8).
- **Bibliographic data.** Checked on Crossref for [NTV03] (Acta Math. 190 (2003) no. 2, 151–239), [NTV97] (IMRN 1997 no. 15,
  starting p. 703), [To01] (Adv. Math. 164 (2001) no. 1, 57–116), [HM] (JGA 22 (2012) no. 4, 1071–1107) and [To14] (Progress
  in Mathematics, Cham 2014). All DOIs resolve to the cited works. Durrett 5th ed. (CUP 2019) and Zygmund 3rd ed. (CUP 2002)
  are correct.
- Third-party sources were downloaded only to `/tmp/wb_audit1/lit/`.

## Duty 5. Build and writing rules

- **Build.** Three pdflatex passes on a copy in `/tmp/wb_audit1/build/` all exit 0. `main.log` contains no warnings, no
  undefined references or citations, and no overfull or underfull boxes.
- **Committed PDF vs source.** The fresh build has 21 pages and the same size (489963 bytes) as the committed `main.pdf`.
  `pdftotext -layout` output is identical, and the files differ in only 66 bytes (timestamps and ID). The PDF matches the
  source.
- **Metadata.** `pdfinfo`: Title is the paper title; Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 40). It renders exactly so on the title page
  and in the running heads.
- **Last line before the bibliography.** "This work was done with Grok Bot and Cursor agents." (line 875, under
  "Acknowledgments").
- **Names.** I grepped `main.tex` and the PDF text, case-insensitively, for company, lab, product and agent names. The only
  hits are in the required acknowledgment line, plus "Cambridge Mathematical Library" in [Zy], a false positive for the
  pattern "mathematica". There are no other names, e-mail domains or URLs besides the DOIs.

## Verdict: PASS WITH MINOR REVISIONS

The main results (Theorem 1.1, Theorem 1.2, Proposition 11.1) and all constants are correct as written. The five items
beyond the verified list are VALID (items 1, 3, 4, 5, 6). The build and writing rules pass. One false sentence about a free
constant must be fixed.

Required:
- **R1** (§2, line 176). Replace
  "Then \eqref{eq:CZ} holds with $d=1$, $\alpha=1$ and $C_K=4C$: ... the mean value theorem gives
  $|K(x,y)-K(x',y)|\le4C|x-x'|/|x-y|^2$, and in the same way $|K(y,x)-K(y,x')|\le4C|x-x'|/|x-y|^2$."
  by
  "Then \eqref{eq:CZ} holds with $d=1$, $\alpha=1$ and $C_K=8C$: if $|x-y|\ge2|x-x'|$, every point $z$ of the segment $[x,x']$
  satisfies $|z-y|\ge|x-y|-|x-x'|\ge|x-y|/2$, and the mean value theorem gives $|K(x,y)-K(x',y)|\le4C|x-x'|/|x-y|^2$ and, in
  the same way, $|K(y,x)-K(y,x')|\le4C|x-x'|/|x-y|^2$; so the sum in \eqref{eq:CZ} is at most $8C|x-x'|/|x-y|^2$."
  The alternative is to state (1.2) with two separate bounds, as in NTV, and keep 4C. Then line 79 is literally right, and the
  constants 4NC_KC₀ and 2C_KC₀ of Theorem 1.2 are unaffected, since they use only the size bound.

Optional:
- **O1** (line 79). "This is the definition of \cite[\S0]{NTV}." → "Up to the value of the constant, this is the definition of
  \cite[\S0]{NTV}, where the two differences are bounded separately and $\alpha>0$." (Not needed if R1's alternative is
  used.)
- **O2** (line 449, Lemma 5.7 proof). Typo: `[\Lambda_ic_i(t)+\Lambda_ic_i(u)]` → `[\Lambda_i(t)c_i(t)+\Lambda_i(u)c_i(u)]`.
  Use the paper's notation for the coefficient evaluated at t and u; the bound only uses |Λ_ic_i| ≤ 1.
- **O3** (line 560, Proposition 6.5). For Remark 2.2's "room to spare", make the choice strict: "so large that
  $\eta_k<(a-1)/2$" and "because $Y_k+\eta_k<Y_k-\frac12+\frac a2$". E1 already does this (line 302).
- **O4** (line 716, Example R). "If $E$ and $F$ meet only one layer of $\beta_n$" → "If $E\cup F$ meets only one layer of
  $\beta_n$". If E and F meet different single layers, the error need not vanish.
- **O5** (line 600, Lemma 7.1). The square is written [α, α+ℓ] × [Y′_k + β, Y′_k + β + ℓ], which reuses α (the Hölder
  exponent) and β (blocks). Suggest $[\xi,\xi+\ell]\times[Y_k'+\upsilon,Y_k'+\upsilon+\ell]$ or similar.
- **O6** (lines 179, Remark 2.2).
  - Replace "only the following facts are used:" by "besides elementary inclusions such as $\overline B(q,\ell)\subset3Q$ for
    $q\in Q$ and chord-length formulas, which hold verbatim for the open and half-open versions, only the following facts are
    used:".
  - Optionally add: "For open cubes and open balls the conditions that hold also follow from the closed case by approximating
    from inside with concentric closed cubes or balls."
  - Replace "Examples E1 and S do not depend on the orientation of the cubes." by "If cubes of all orientations are admitted,
    Examples E1, S and R$'$ remain valid without change: the conditions claimed to hold concern all sets (E1) or balls (S,
    R$'$), and the failing cube conditions of E1 and S are witnessed by axis-parallel squares."
- **O7** (line 867, Question 11.3). "Open cases include $0<d<1$ in $\R^2$, non-integer $d$, integers $2\le d\le N-1$" →
  "Open cases include all $d\in(0,N-1]\setminus\{1\}$ (for instance $0<d<1$ in $\R^2$)", with the rest of the sentence
  unchanged; the current list overlaps, since $0<d<1$ is non-integer.
- **O8** (line 262). `\cite[Chapter~V]{Zy}` → `\cite[Chapter~V, \S6]{Zy}`.
- **O9** (not the paper; `STATUS.md` line 62). "non-concentric pairs of discs" → "concentric pairs of discs with radius ratio
  larger than $a$". The paper (line 858) is correct.

## Re-review (round 1)

Re-reviewed version: `main.tex` md5 d464b230f47a65187f6424ba10cedcc8 (891 lines) and `main.pdf` md5
63a98649e7447f90a0d3a5a531172aae (21 pages), as recorded in `REVISIONS.md`. Checked by diffing against the pre-revision
source `/tmp/wb_main_before_rev.tex`, whose md5 15089015… is the version audited above. Line numbers in this section refer to
the new `main.tex`.

**Scope of the diff.** The diff has exactly 16 hunks, at old lines 56, 58, 62, 79, 92, 176, 179, 262, 449, 560, 600, 602, 616,
716, 867 and 871. Every hunk is one of the changes listed in `REVISIONS.md`. Nothing else changed: in particular not the
title, author line, metadata, statements of results, tables or bibliography.

### (1) My R1 and O1–O9

- **R1 (line 180): resolved correctly.** Put D = |x−y| and L = |x−x′| ≤ D/2. The segment z_s, 0 ≤ s ≤ L, stays at distance
  at least D − s ≥ D/2 from y, so K is smooth along it. Integrating |∇_xK(z_s,y)| ≤ C/(D−s)² gives
  |K(x,y) − K(x′,y)| ≤ C∫₀^L (D−s)^{−2} ds = CL/(D(D−L)) ≤ 2CL/D². The same bound holds for the second difference, using
  |∇_yK(y,z_s)| ≤ C/|y−z_s|². So the sum in (1.2) is at most 4CL/D², and the size bound C/D ≤ 4C/D. Hence C_K = 4C is now
  correct. (Two nits, no change needed: the final addition 2C + 2C is left to the reader, and z_s presupposes x′ ≠ x, where the
  claim is trivial.)
- **O1 (lines 79–82): applied.** The sentence is accurate: a kernel satisfying NTV's condition with α > 1 also satisfies it
  with α = 1, at constant 2^{1−α}C, so the classes agree up to the constant. Moving T_ε to a display changes nothing
  mathematically.
- **O2 (line 453): applied.** [Λ_i(t)c_i(t) + Λ_i(u)c_i(u)] matches φ_i(x) = ζ(s(x))Λ_i(t(x))c_i(t(x)) (Definition 5.5) and
  ζ(±η) = 1.
- **O3 (line 564): applied.** η_k < (a−1)/2 and Y_k + η_k < Y_k − ½ + a/2 (strict).
- **O4 (line 720): applied.** "If E ∪ F meets only one layer of β_n, then err_n = 0" is correct by Lemma 5.6(c).
- **O5 (lines 604–606): applied, and the formulas are right.** I re-derived u_σ = max(√2ξ + ση, √2υ − ση) and
  v_σ = min(√2(ξ+ℓ) + ση, √2(υ+ℓ) − ση) from p_k + te + σηe^⊥ = ((t − ση)/√2, Y′_k + (t + ση)/√2). However, I rendered the
  page, and in print υ (upsilon) is nearly indistinguishable from the italic v of v_σ in the same display. That letter was my
  own suggestion. This is cosmetic, not an error; see O-rr1 below.
- **O6 (line 183): applied.**
  - Lemmas 6.3 (chord) and 6.4 (normaliser), and the inclusions in the proof of Proposition 10.1, are the right references.
  - The cited inclusions hold verbatim for the open and half-open versions: for open B, q ∈ B gives B̄(q,2R) ⊂ B(z,3R), and
    chords of open discs are open intervals of the same length.
  - The new orientation sentence is accurate: R′ claims only ball conditions, and the failing cube conditions of E1 and S
    are witnessed by axis-parallel squares.
- **O7 (line 871): applied.** "all d ∈ (0, N−1] ∖ {1}" gives (0,1) for N = 2. Together with the three d = 1 implications for
  N ≥ 3, it is exactly the open range.
- **O8 (line 266): applied.** [Zy, Chapter V, §6].
- **O9 (`STATUS.md` line 62): applied.** It now reads "concentric pairs of discs with radius ratio larger than a".

### (2) Audit 2's changes

- **Audit 2 R1, sign in the proof of Proposition 7.2 (line 620): correct, and consistent with the rest of the proof.**
  - Since c_k = p_k − R_k e^⊥, we have p_k + te ± η_k e^⊥ − c_k = te + (R_k ± η_k)e^⊥, so the squared distance is
    t² + (R_k ± η_k)².
  - For the lower sign "−" this is at most R_k² when |t| ≤ ½, because t² ≤ ¼ < ½ − η_k² = 2R_kη_k − η_k². For "+" it
    exceeds R_k².
  - By Definition 5.5 (lines 417–419), the "−" layer is L⁻ = {p + te − ηe^⊥}, which carries w⁻ = 1_{G_k}. So "lower sign"
    now means the lower layer, inside B_k.
  - This is consistent with everything that follows:
    - "B_k contains the lower layer … and misses the upper one" and f^{β′_k}_{B_k} = 1_{G_k};
    - the aB_k condition (a²−1)R_k² ≥ ¾ + η_k², which is the "+" layer computation with 2R_kη_k = ½;
    - c_k lying on the −e^⊥ side, towards β′_{k−2}, at distance (k−2)/(√2η_k);
    - Example R′ (line 815), which refers back to this proof and needs f_{B_n} = w⁻ = θ.
  - With the old ∓, "the lower sign" was the "+" layer, which lies outside B_k; that contradicted the next sentence. This was
    a genuine slip, and I missed it in round 1.
- **Audit 2 R3, NTV's Λ in the quotation (lines 56, 58, 62, 96): correct.**
  - I rendered pp. 166–167 of the journal scan (`data/pdf/P030.pdf`, PDF pages 16–17, 300 dpi; images in
    `/tmp/wb_audit1/rr1/`). NTV print "Λ⩾1, C<∞ such that |⟨Tχ_Q, χ_Q⟩| ⩽ Cμ(ΛQ)" and
    "|⟨Tχ_{Q′}, χ_Q⟩| ⩽ Cμ(ΛQ), |⟨Tχ_Q, χ_{Q′}⟩| ⩽ Cμ(ΛQ′)."
  - The restored quotation now agrees with the scan word for word, including the paragraph break and the final period. The
    only difference is ⩽ versus ≤, which is typographic.
  - The OCR text renders Λ as "A". My round-1 check compared the quotation with the OCR only, so I missed this.
  - The note at line 96, "A (denoted Λ in [NTV])", is accurate, and the OCR note in `STATUS.md` (lines 7–8) is updated.
- **Audit 2 O3, Question 11.4 (line 875): correct.** Proposition 8.2's hypotheses are exactly the constraints used in §8
  (Lemma 8.1), so "the martingale quantity of §8 is at most 1 + ½n^{1/4} under the constraints used there" is accurate. The
  question remains a question.
- **Audit 2 O5:** merged into Remark 2.2 (see O6 above).
- **Audit 2 O1, O2 (not applied):** optional. The stated constants (48.4 in Proposition 6.5; 4NC_KC₀ and 2C_KC₀ in Theorem 1.2)
  are valid as written; I verified them in round 1.
- None of these changes introduces an error.

### (3) Build, PDF, writing rules

- **Build.** Three pdflatex passes on a fresh copy in `/tmp/wb_audit1/build_rr1/` all exit 0. `main.log` has no warnings, no
  undefined references and no overfull or underfull boxes; the only "rerun" lines are rerunfilecheck info messages.
- **Committed PDF vs source.** The rebuild has 21 pages and the same size (491536 bytes) as the committed `main.pdf`.
  `pdftotext -layout` output is identical, and the files differ in only 66 bytes (timestamps and ID). So the committed PDF
  matches the source.
- **Metadata.** `pdfinfo` gives the paper title, Author "Curated by Paata Ivanisvili", and empty Creator and Producer.
- **Author line and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 40) is unchanged, and the
  name appears on the title page and all 10 running heads. "This work was done with Grok Bot and Cursor agents." (line 879) is
  unchanged and is still the last line before the bibliography.
- **Names.** The only company, product or agent names in `main.tex` and in the PDF text are in that acknowledgment line.

### Verdict (round 1): PASS — the paper may be marked final

There are no remaining required changes.

Optional:
- **O-rr1** (lines 604–606, proof of Lemma 7.1). For legibility, replace υ, which prints like the v of v_σ: write
  $Q=[\xi_1,\xi_1+\ell]\times[Y_k'+\xi_2,Y_k'+\xi_2+\ell]$ and, in the display, $\sqrt2\xi_1+\sigma\eta,\ \sqrt2\xi_2-\sigma\eta$
  and $\sqrt2(\xi_1+\ell)+\sigma\eta,\ \sqrt2(\xi_2+\ell)-\sigma\eta$.
- **O-rr2** (line 180). Optionally end the sentence with "; so the sum in \eqref{eq:CZ} is at most $4C|x-x'|/|x-y|^2$."
