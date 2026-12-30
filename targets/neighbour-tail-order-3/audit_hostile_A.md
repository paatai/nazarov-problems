Curated by Paata Ivanisvili

# N066, neighbour-tail-order-3: hostile audit of constructor_A.md (version 9a558745ec701703ac7cf18a360610b1)

Started 30 December 2026, 01:23 PT; finished 01:34 PT. Frozen copy: `n066_A3_audit_version.md` (same md5). I read constructor_A.md, blind_statements_A.md, MAIN_READY.txt, [Up] = `targets/neighbour-tail-upper/constructor_A.md`, the quoted parts of [AT] and of [NSV] (arXiv text). I did not open any blind reconstruction.

**Overall verdict: VALID WITH FIXES.** No fatal issue. Every step was derived again. Two small fixes (I1: hypothesis in (G4); I2: status of [Up]) and four cosmetic remarks. Question 12.4 stays open, as the text says.

## 1. Verdict per claim

| Claim | Verdict |
|---|---|
| Lemmas 0–4 | VALID |
| Theorem A (price of near-connections inside D(s,D), jointly for m cells) | VALID |
| Lemma 5 (irregular cells) | VALID |
| Lemma 6 (critical points in a cell, all exponential moments) | VALID |
| Theorem B (exp(−cN^{7/5}) for N_z^{D,K}) | VALID; uses [Up, Theorem 1], see I2 |
| Theorem C (no regularity, Ce^{−AN}) | VALID WITH FIX I1; the constant c_0 comes from [Up], see I2 |
| Corollaries 1, 2 | VALID; Corollary 1 uses [Up, Theorem 1], see I2 |
| blind_statements_A.md | agrees with constructor_A.md; (U) and (V) are correct as stated there |

## 2. Table: step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| Definitions | J_F = \|F''−conj(ζ)F'\|²−\|F\|² is the Jacobian of G_F; at a critical point J_F = \|F\|²(\|b\|²−1); U_{f_w}(ζ) = U_f(w+ζ); almost every cell is regular for some K | correct |
| Compactness, Section 4 | (R1) is closed, (R2), (R3) are conditions on a compact disc inside D(0,4D), convergence with two derivatives; R(D,K)+small ball in R(D,2K) | correct |
| Lemma 0 | (a) d\|z−a\|²/dt = −2+O(\|z−a\|); (b) eigenvalues 1±\|b\|, gap from (R3); (c)–(f), also for limits | correct |
| Single crossing of J_δ | drop c_*ρ_1^{1/2} of U against the oscillation C_*ρ_1 on J_δ | correct |
| Lemma 1 | number of visits; S_{i−1} = aS_i; \|u(z)\| <= Ce^{−2S}; Gronwall exponent −2S+BLaS <= −3S/2; p ≠ q; a depends on κ, B, L only | correct |
| Lemma 2 | B does not depend on κ; ω' = 2ω−(Im h∘γ)'; e^{−2r}ω -> 0 at q because the unstable eigenvalue is > 2; signs; error B\|Δ\|·\|\|g\|\| | correct; formula tested numerically: 16 cases, relative error <= 5·10^{−6} |
| Lemma 3 | order of negation (n = j, c_1 = 1/j, S_1 = j, κ_j arbitrary); limit path stops at the first saddle; dominated convergence; integration by parts; Γ is an arc, so Lavrentiev applies | correct |
| Lemma 4 | flux of a component <= 2πe^{−2T}; J_0 is admissible; J_0 is tangent to J_δ | correct |
| Section 7, Step 1 | 𝒢_S(u) is closed: times <= κS, \|q−p\| >= 8ρ, one crossing; so it is measurable, and outer probability is needed only for the event of the theorem | correct |
| Step 2 | cov X = M/2; t = M^{−1}X is independent of f_⊥; density of t <= (3/2π)^{m/2}e^{−\|t\|²/2}; a_jj <= e^{8D²} | correct |
| Step 3 | see Section 4, (P1) | correct |
| Step 4 | pigeonhole over L values of S; base <= 1 needed and stated | correct |
| (8.1)–(8.3) | phase e^{−i Im(ζ conj w)}; coefficient of x²; Gershgorin for arbitrary points with distances >= R_0; [AT, l:size](ii) | correct |
| Lemma 5 | (R1) for K large; net of C_DK² points; area of the annulus; (C_DM⁴K^{−1})^{m''}; c_D = 1/(4ℓ_D) does not depend on K | correct |
| Lemma 6 | least singular value >= cκ/M; degree ±1; P'/P has degree d since P has simple zeros; d^{−0.06d} in (b), d^{−0.16d} in (c); sum in (d) finite for every β | correct |
| Theorem B | Y = N^{2/5} is allowed (1 <= Y <= c_0N); s_k are different saddles, at most C_* per regular cell; \|s_k−z\| <= N² (position statement in the proof of [Up, Theorem 1]); entropy (CN⁴)^m is small against e^{−cTm} | correct; NY = N^{7/5} and NT = c_0N^{7/5} |
| Theorem C | see Section 4, (P4) | correct |
| Corollaries 1, 2 | division by P >= e^{−AN}; C_i <= e^{N_i} | correct |

## 3. Issues

**I1 (to be fixed, small). (G4), the size of R_1.** The bracket b_2 in Step 3 of [AT, t:chains] comes from Lemma l:slow there, which needs ε = 64(log R_1)/R_1 <= 1/2. This holds from R_1 = 867 on, not from R_1 = 101 on. Theorem C uses only large R_1, so nothing changes. *New first sentence of (G4):* "Let R_1 be an odd integer >= 101 with 64(log R_1)/R_1 <= 1/2." In the last line add: "With b_1, b_2 <= 1 one can take κ(R_1) = min_i log(1/b_i)/100 − 5 − log 2; here log b_1 = −λ_0e^{−4}(log R_1)²+O(log R_1), and log b_2 <= C R_1 − c R_1 log R_1."

**I2 (to be fixed, status). [Up] has no audit file in the repository.** Theorem B, the constant c_0 in Theorem C and Corollary 1 depend on [Up, Theorem 1]. *Add to the ledger:* "[Up, Theorem 1] and Theorem 4(a) are not audited separately; they were checked line by line in the hostile audit of this text." I did this check. Ω_1–Ω_4: (F2)–(F5) agree with Lemmas 4.1, 4.2, Theorems 4.3, 1.4 of [NSV]; Blaschke factor 12/35 < 1/e; with ϱ = √N/20 we have 18ϱ² = 0.045N <= N/16 and 3ϱ² <= N/8; M = C_1N^{1/3}Y^{2/3} lies in [log²ϱ, ϱ²] for Y <= c_0N and gives the exponent NY. Travel time: |w−e| >= 3r_0/8, the part below the level −M has diameter <= r_0/8, so r_0/4 <= (2Mt)^{1/2}. The exceptional event does not depend on the choice of the s_k. Both statements are correct. If the target goes on a sheet, the position statement "all s_k lie within distance N² of z" should be part of Theorem 1 there.

**I3 (cosmetic). Section 1, D-short.** If (s,e) has no admissible arc, it is D-short by definition. This is harmless: in a regular cell a strongly T-thin pair with T >= T_* has an admissible arc (Lemma 4), and in Theorem C such pairs only enlarge the event. *Add after the definition:* "(If there is no admissible arc, (s,e) is D-short; for regular cells and T >= T_* this does not happen for strongly T-thin pairs.)"

**I4 (cosmetic). Notation.** R(D,K) is the set of regular functions (Sections 1, 4–7) and also a distance (Section 7, Step 2; Section 9). Write R_0(D,K) or L(D,K) for the distance. B is a Lipschitz constant in Lemma 1 and the constant of Lemma 2; say once "B is the larger one".

**I5 (cosmetic). Section 7, Step 3.** Say that Φ_j is defined on Q by continuation of the label α_j from t°, and that the offset of the connection of F_j^t is the same number because σ(F_j^t) meets J_δ(F_j^t) only once. The text says this very briefly.

**I6 (cosmetic). Lemma 5.** Add "for K <= K_0(D) enlarge C_D".

## 4. The points that decide the validity (own derivations)

**(P1) Joint estimate for m cells.** Let Q ⊂ ℝ^m be a cube and Φ ∈ C¹(Q,ℝ^m) such that ∂_jΦ_j has a constant sign, |∂_jΦ_j| >= 2b and Σ_{i≠j}|∂_iΦ_j| <= b on Q. For t, t' ∈ Q choose j with |t_j−t'_j| = |t−t'|_∞. The mean value theorem on the segment gives |Φ_j(t)−Φ_j(t')| >= 2b|t−t'|_∞ − b|t−t'|_∞. So {|Φ|_∞ <= ε} lies in a cube of side 2ε/b. No independence between cells is needed, only that the influence of the other cells is small against the constant b. Here b = c_3/4 and ε = e^{−S/2}. The diagonal bound holds at one point t° by Lemma 3; it survives on a cube of side η' = ce^{−BκS}, because |Δ''| <= Be^{BκS}. The number of cubes costs (C/η')^m = (Ce^{BκS})^m. With Bκ = 1/4 the result is (Ce^{−S/4})^m. The label vectors cost only C^m, since a regular cell has boundedly many saddles.

**(P2) Why one scale S is enough.** A path that waits near saddles for the times τ_1, …, τ_{i−1} loses e^{B(τ_1+…+τ_{i−1})} in the dependence on f, and a waiting time τ_i > S at the next saddle shows that the path is e^{−2S}-close to its stable manifold. With the thresholds S_j = a^{L+1−j}T the first index with τ_i > S_i has τ_1+…+τ_{i−1} <= LaS_i. So the loss e^{BLaS} is smaller than any given power of the gain. The last visit has τ = ∞, so such an index exists. The number of visits is bounded because U drops by a fixed amount between two visits; this uses the bound D for the path.

**(P3) The first variation is never zero.** Let γ go from the saddle q to the saddle p ≠ q, and suppose that ∫e^{−2r}d Im h(γ(r)) = 0 for h = g/F and all g. With h = (ζ−q)³P the boundary terms vanish (at q since |γ−q|³ = O(e^{(6+c)r})), and the finite measure ν = image of e^{−2r}(γ−q)³dr satisfies ∫P dν = 0 for all polynomials P. The closure of γ is a Jordan arc, because U decreases strictly along γ. An arc does not separate the plane, so polynomials are dense in its continuous functions, and ν = 0, which is false. For a closed loop the argument would fail; this is the degenerate case of [Up, Section 7]. It cannot occur exactly, but it can be approached if D or K grows, so c_1 must depend on D, K. The compactness of the set of regular fields turns "≠ 0" into ">= c_1".

**(P4) Theorem C, order of the constants.** A, θ → R_1 with κ(R_1) >= A+1 (this is (V)) → at most Ce^{5N} connected families 𝒰 and at most R_1²N unit cells → β = (A+8)/θ, C_β → θ' → K with C_DK^{−c_D} small (c_D does not depend on K) → the distance and the constants of Theorem A → N_0. The union bounds cost e^{(5+R_1² log 2)N}, a fixed power of e^N; the gain is e^{−c''Tm} with m >= c'N and T → ∞. So (V) is needed only to have e^{O(N)} choices; no uniformity in A is used.

**Attempts to refute.** (1) Fields with symmetries that have saddle connections in many cells at once: they have codimension m in the coordinates t_j, no contradiction. (2) m = 1: the offset has a bounded density, so e^{−cT} is the right form. (3) Theorem B against the known lower bound exp(−CN^{7/5}): compatible.

## 5. Relation to the question; novelty and credit

(1) *The question.* [NSV, Question 12.4] asks for the order of decay of P{N_z > N}. The text does not answer it and says so. The known bounds exp(−CN^{7/5}) <= P{N_z >= N} <= Ce^{−cN} do not change. New is that near-connections inside a disc of fixed radius cost e^{−cT} each, jointly. So if e^{−cN} is the right order, then for every fixed D most of the N saddles have only near-connections that leave D(s,D). Open: near-connections of unbounded length, and any superlinear bound for −log P{N_z >= N}.

(2) *Novelty and credit.* A short web search (30 December 2026) found no result on the tail of N_z besides the source and this project, and no joint estimate for near saddle connections of a Gaussian field. The variation formula is of Melnikov type (credited to `paper/gef-basins`), the count of solutions of conj(z) = r(z) is by Khavinson and Neumann, the density of polynomials on an arc is due to Lavrentiev. These credits are given.

**Not checked:** the proofs in [NSV] and in [AT] outside of Steps 2, 3 of t:chains and Lemma l:size; the journal pages of Khavinson–Neumann. No constant was optimized.
