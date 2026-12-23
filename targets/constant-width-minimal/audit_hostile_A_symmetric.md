Curated by Paata Ivanisvili

# Hostile audit of the second result: symmetric bodies of constant width (N122)

Audited file: `constructor_A_symmetric.md`. I read the version of 04:02 PT, md5 1b48024574c14996c36fb5b28410dbd9, line by line. The present version, md5 b3c0be1e170db1d49ec039e90f866b55 (04:05 PT, the one named in `MAIN_READY_symmetric.txt`), differs only in two lines without mathematics (one row of the ledger, one time in the literature section); the audit is valid for it. Statements: `blind_statements_A_symmetric.md`, md5 6a0a03b31769a6e64ba6649408f62775. This report: 22 December 2026, first version 04:14 PT, final 04:15 PT. No blind file on this result was opened before the verdict was saved.

## 1. Verdicts

| claim | verdict | fixes needed |
|---|---|---|
| Theorem 5 (a): Φ_G(K) ≥ Φ_G(M_n) for every n, every G and every G-invariant K of constant width 2 | **VALID** | none |
| Lemma 7: Vol K = e^{n+o(n)} ∏n_b! Φ_G(K), uniformly in K | **VALID** | none |
| Theorem 5 (b): Vol K ≥ e^{−o(n)} Vol M_n if k_n (log n)/n → 0 | **VALID** | none |
| Theorem 5 (c): the class with the symmetries of a regular simplex has the rate r_0 | **VALID** | none; a simplification is suggested |
| r_0 = 0.89071… and r(M_n) → r_0 | **VALID** | none |
| Novelty | **NEW AS FAR AS WE CAN TELL** (Section 6) | |
| Match with N122 | partial progress, for n → ∞ and symmetric bodies only; nothing for a fixed n (Section 7) | |

## 2. Theorem 5 (a), line by line

*Step 1.*
- A maximizer X ∈ K∩C exists: K has interior points, so it has a point with different coordinates in every block, and G moves it to C; E → −∞ at the boundary of C, on the bounded set K∩C.
- ⟨N,x−X⟩ ≤ 0 for all x ∈ K (not only for x ∈ K∩C), because X + t(x−X) ∈ K∩C for small t. So X is *the* point of K with normal w. ⟨N,X⟩ = n−k > 0 gives N ≠ 0.
- The only place where constant width is used: Z = X − 2w ∈ K, and Z is the unique point of K with normal −w.
- Order of Z: τX ∈ K gives (X_i−X_j)(w_i−w_j) ≥ 0. τZ ∈ K gives (Z_i−Z_j)(w_i−w_j) ≤ 0. If w_i = w_j, then τZ has the same support value, so τZ = Z by uniqueness. The case of equality is therefore covered, and P = −Z is nondecreasing in each block.
- (4.3): Z and rev Z belong to K, so |Z − rev Z| ≤ 2. Invariance is used for transpositions and for this one reversal.

*Step 2 (choice of the comparison point).* **Q need not be in K, and the text does not claim it.** What is used: |Q − Z| ≤ 2 for the single point Z. Since X − Z = 2w, this gives ⟨Q,w⟩ ≤ ⟨X,w⟩. Then E(Q) ≤ E(X) + ⟨N,Q−X⟩ ≤ E(X), because E is concave on the convex set C. Completeness of K is not needed.

*Step 3.* Recomputed with my own notation.
- |a_j−a_i| ≤ s_j−s_i for i < j follows from the monotonicity of P in the upper and in the lower half; equal s_j have equal a_j, so A is well defined on {s_j} and extends to R with constant 1. For odd blocks the middle index enters with s_0 = σ_0 = 0.
- Gaps of Q: Δσ ∓ ΔA, positive because |ΔA| ≤ |Δα| < Δσ. Product of a pair of gaps: (Δσ)²−(ΔA)² ≥ (Δσ)²−(Δα)². The middle gap 2σ_1 of an even block is unchanged. The number of gaps is n_b − 1 in both cases.
- P_{up}+Q_{up} = (s+σ)+(A(s)−A(α)), P_{lo}+Q_{lo} = −(s+σ)+(A(s)−A(α)); the sum of the squares is 2(s+σ)²+2(A(s)−A(α))² ≤ 2(s+σ)²+2(s−α)² = 4s²+4s(σ−α)+2σ²+2α². Since σ−α = −y_{lo}, one gets |P+Q|² ≤ |y|²+4|s|²+4|s||y_−|.
- |P−rev P|² = 8|s|² ≤ 4. So |P+Q|² ≤ |y|²+2+2√2|y_−| = |y_+|²+(|y_−|+√2)² ≤ 4. Here the definition of M_n appears exactly.
- Blocks of size 1: only the middle index; the estimate (A(0)−A(α_0))² ≤ α_0² holds.

*Degenerate cases.* If all n_b = 1, both sides are 1. If all blocks have size 2, both sides are equal for every K (w and −w are exchanged by G); the numerics show it.

## 3. Lemma 7 and Theorem 5 (b)

*Upper bound.* For x ∈ K∩C, ⟨N,x⟩ ≤ ⟨N,X⟩ = n−k says Σ(gap_i/G_i) ≤ n−k. The coordinates (first coordinate of each block, gaps) have determinant 1. So Vol(K∩C) ≤ (2R')^k (n−k)^{n−k}/(n−k)! ∏G_i. Correct.

*Lower bound.*
- Σ_b(X^b_{n_b}−X^b_1) ≤ √(2k) R' ≤ c√k. The intervals I_J and [X_i,X_i+τ] of one block are ordered like the indices and have disjoint interiors; the last index has free space to the right.
- Vol T: the number of assignments is ∏_b n_b!/∏_J m!. The arithmetic–geometric inequality is used in the direction ℓ_J^m ≥ m^m∏G_i, and m^m/m! ≥ e^m/(e√m).
- Count: s ≤ m(k + c√k/η) ≤ 2c²m²k/ε. Then s(1+log(c√k/η)) ≤ C(m,ε)·k(1+log k) = o(n). This is where k_n log n = o(n) is needed.
- Distance: for y ∈ T the ordered vector y* has exactly the coordinates with indices i ∈ J in I_J, so |y*−X|² ≤ mηΣℓ_J + sη² ≤ 3ε. K is G-invariant, so T ⊂ K+√(3ε)Bⁿ ⊂ (1+√(3ε)/ρ)K.
- *Uniformity in K.* All bounds contain only n, k_n, ρ, R', m, ε. The body K enters through Φ_G(K) alone. The order of the limits (n → ∞ for fixed m, ε; then ε → 0, m → ∞) is correct.

*(b).* The centre of the smallest ball is fixed by G, so the translation keeps invariance and all gaps. ρ = 2−√2, R' = √2 hold for K (Jung's theorem) and for M_n (direct). Then Vol K ≥ e^{n−o(n)}∏n_b!Φ_G(K) ≥ e^{n−o(n)}∏n_b!Φ_G(M_n) ≥ e^{−o(n)}Vol M_n.

*The rate of M_n.* The two extremal problems (largest value of f(a,b) = (a^{2/3}+b^{2/3})^{3/2} on A; least hypotenuse s of a triangle containing A) are dual: Hölder's inequality with exponents 3 and 3/2, and a separating line, since f is concave (exponent 2/3 < 1). The maximum is attained inside the quadrant (f at the ends of A is √2 and 2−√2), so the line has positive coefficients. The lower bound for Vol M_n by one type of orthants gives log r_0. All correct. Numerically r_0 = s/2 = 0.8907115850, which is also the root of the polynomial of the source.

## 4. Theorem 5 (c)

- E is invariant under translations by e = (1,…,1), so N ∈ H, and X, Z are support points of K in H with opposite normals. Q may leave H; only ⟨P+Q,w⟩ ≤ |P+Q| is used. So the comparison body is M_{n+1} itself, not its projection. Correct.
- K' = K+[−1,1]e/√(n+1) has the same gaps as K, volume 2Vol_n(K), and satisfies Lemma 7 with ρ = 2−√2, R' = √3. κ_{n+1}/κ_n is of order n^{−1/2}. Correct.
- The full group S_{n+1} is used (transpositions). The text does not claim more. (For the rotation group alone the ordering of Z is not clear.)
- *Suggestion.* The upper bound for U_n need not be cited: Φ(U_n) = Φ(M_{n+1}), because the projection to H changes no gap; Lemma 7 for U_n+[−1,1]e/√(n+1) then gives r(U_n) → r_0. The citation (Theorem 1.4 and the remark after it) is also correct.

## 5. Computations (evidence only; `code_audit_A/`)

- `check_sym_a.py`: 30,000 random triples (blocks, P, y) with 2 ≤ n ≤ 11 and up to 4 blocks: |P+Q|² ≤ 4 always, and the value 4 is reached; E(Q) ≥ E(y) always. Φ_G(K) ≥ Φ_G(M_n) for seven families of symmetric bodies, n = 2,…,5.
- `check_sym_b.py`: r_0; the maximizer of the gap product on M_n for n ≤ 3000 has |x_+| → 1.0719, |x_−| → 0.2743, the extremal point (a,b) of r_0; (eⁿn!Φ(M_n)/κ_n)^{1/n} = 0.9019, 0.8949 for n = 1000, 3000; exact values (Vol M_n/κ_n)^{1/n} = 0.8934, 0.8916, 0.8910 for n = 100, 300, 1000.
- `check_sym_c.py`: Lemma 7 for another family of symmetric bodies whose rates are known exactly (0.9950, 0.9798, 0.9539, 0.9428): the gap functional gives 0.9966, 0.9814, 0.9555, 0.9443 at n = 10⁴.
- `check_sym_matrices.py`: the number in Remark 3 of Section 7 (0.912) is confirmed. The remark is not a claim.

## 6. What the authors of the two papers prove and ask; literature

- arXiv:2405.18501v2 (IMRN 2025, rnaf020): M_n has constant width 2 (Claim 3), r(M_n) ≤ ½(n+1)^{1/n}s, ½s = 0.89071… (Remark 1). No statement on optimality and no lower bound except Schramm's.
- arXiv:2406.18428v2 (SIGMA 21 (2025), 109): U_n, Theorem 1.4 (r(U_n) < 0.891 for large n; the remark after it allows every constant above 0.89071…). **Question 1.3:** "Is U_n the minimizer of the volume among all bodies of constant width in Eⁿ having symmetries of a regular simplex?" They also recall that Danzer conjectured that a minimizer has the symmetry group of a regular simplex.
- Fixed dimension (unrefereed, 2026): yes for n = 3 (Hexagon 2612.02994v1, Theorem 1); no for every n ≥ 4 (Hexagon 2610.00650v2, Theorem 1.1 and Theorem A.1). The description in the audited file is correct.
- None of these texts, and none of the texts found in the search for the first result, has a lower bound for symmetric bodies as n → ∞. Additional searches at 04:06–04:10 PT: web (symmetric bodies, Question 1.3), the page of this question on aixiv.online, full texts of the four Hexagon papers on simplex symmetry ("asymptotic", "exponential", "every dimension").

**Verdict: NEW AS FAR AS WE CAN TELL**, for (a), (b) and (c). The bodies M_n, U_n and the upper bound are due to the authors above.

*Observation for the sheet (immediate from Theorems 1 and 5 (c)).* If for infinitely many n some minimizer had the symmetries of a regular simplex, as Danzer conjectured in general, then r_∞ = r_0. For n = 3 the conjecture is false (Liu; the Meissner tetrahedra do not have this symmetry).

## 7. What may be claimed for N122

- Partial progress. For S_n-invariant bodies, for bodies invariant under permutations inside o(n/log n) blocks, and for bodies with the symmetries of a regular simplex, the exponential rate is exactly 0.89071…. Question 1.3 of the second paper has the answer "yes" on the exponential scale.
- Nothing follows for general bodies: r_∞ is only known to lie in [0.7919…, 0.89071…].
- Nothing follows for a fixed n, neither for M_n nor for U_n. The exact inequality (a) concerns the functional Φ_G, not the volume; the sheet must say so.
- *Accepted wording:* Section 10 of the audited file.

## 8. Recommended changes (none concerns a proof)

1. Section 6 (c): mention Φ(U_n) = Φ(M_{n+1}), which makes the upper bound self-contained.
2. Section 7, item 2: add the reference to Danzer's conjecture (second paper, p. 3).
