Curated by Paata Ivanisvili

# Hostile audit A — target `large-spaces-4` (problems N141, N142)

22 December 2026, final version 07:26 PT. Audited: `constructor_A.md`, md5 d276c16303c727d5fe1ee88ef47ed539. No `blind_*` file was opened. Status word of the report: PARTIAL; it claims no answer to N141, N142 or FD-Q3, and gives none.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1(a) (L(K) bounded if ln(em) ≤ exp(c_0/√ε)) | **VALID** |
| Theorem 1(b) (L(K) ≤ 1 + Cε^{1/8} if ln(em) ≤ exp(c_0ε^{−1/4})) | **VALID** |
| Theorem 2 (signs not from a bounded list, d(K) = L(K) = 1) | **VALID** |
| Proposition 3, first statement (martingale) | **VALID** |
| Proposition 3, second statement (L(K) ≤ 16M²/c²) | **VALID**; known, even with 4M²/c² (Section 2, point 5) |

No mathematical fix is needed. There is one important remark (Section 3): the proof of Theorem 1 gives much more than the report says. **The strengthening is mine and has been checked by nobody else.** It contains Theorem 1 and applies to infinite systems:

> **Theorem S.** *(S1)* If d(K) ≥ 1−ε, ε ≤ ε_0, then L(K) ≤ (1+Cε^{1/8})(ln(em))^{C√ε} for every m. *(S2)* If (D) holds with the constant 1−ε for a Banach space, then the Theorem on the sheets holds with the exponent γ = C√ε (there γ > 2+4log₂(1/c) > 2). *(S3)* If (D) holds with every constant c < 1, in particular if X is finitely C-large for every C > 1, then the coefficient problem is solvable for all Σa_j² ≤ 1 with ‖F‖ ≤ 1+δ, for every δ > 0. (With ‖F‖ ≤ 8 this follows from the sections principle on the sheet N142; new is only the constant.)

## 2. The points of attack

**(1) Hidden dependence on m.** None. The dimension enters only through the reduction to a_j² ≥ 1/(2m) (in (b): ≥ t²/(2m)) and through the number of scales after which the a²-mass of the failing set is smaller than min a_j². All costs are geometric or faster sums. Checked again: Lemma 3.1; the concavity of g_j(t)−t²/(θ²a_j²) with its corners, also for r' = 0; the bounds 9η²δ ≤ δ/4 and 9r²η²δ/θ² ≤ δ/4 in Lemma 3.2; the number of steps ≤ 2Φ_0^{−1/2} and the cost 6rΦ_0^{1/4} in Lemma 3.3; the start with 4w; X ≥ e^{1/(30η)}; in (b) the inequality ln(2m/t²) ≤ 2e^{y/15} < 3e^{y/15}. The constant c_0 of (b) (η ≤ 1/144) is the smaller one and serves for both parts.

**(2) Normalizations.** d(K) and L(K) are those of the sheets. (Sheet: a, b with positive entries, inf and sup; report: a, b ≥ 0, min and max. Both quantities are continuous on the closed positive part of the sphere if d(K) > 0, so there is no difference.) L(K) ≥ 1/d(K) and d(K) ≤ 1 ≤ L(K) hold as stated.

**(3) The iteration and κ = ln 2/ln(3/2).** Correct, but wasteful: in the second phase the threshold is halved at each scale, although Lemma 3.3 allows r' = (1−6η)r. See Section 3. The remark after the proof ("κ as close to 1 as we like") is true, but κ can be replaced by a multiple of √ε.

**(4) Theorem 2.** The existence theorem is quoted correctly. P. Erdős and A. Hajnal, Definition 13.2 and Theorem 13.3 (k ≥ 3), Corollary 13.4: in an "s-circuitless" k-uniform system any t ≤ s edges cover at least 1+(k−1)t points. The edges of a Berge cycle of length t ≥ 2 cover at most t(k−1) points, so there is none of length ≤ s, also none of length 2. In the proof n ≥ 4/ε² > 4. The rest is right: |W| < 4n/ε²; the incidence graph is a forest; each vertex of W gets its sign once; partial sums stay ≤ max b_j; h_K is computed on the generating vectors s^c c; all τ^i are constant on one edge because there are at most 2^N colours. d(K) = L(K) = 1 is immediate.

**(5) Is Proposition 3 independent of the sheet?** Logically yes: the proof uses only the separation theorem and a random walk, no theorem of the sheet. (The infimum over Q is finite only for x = τb, b ≥ 0; σ_τ ≥ 1 since a_j ≤ 1; ν is bounded because the finitely many t_τ are positive; N(D_k) < 2+2/Λ ≤ 3; the lower bound c²t_k uses 4/Λ² ≤ c².) But the second statement gives no new class and no better constant. Put [x]² = inf(2M² sup_k E N(W_k)² − Σ_k E N(W_{k+1}−W_k)²) over finite martingales with W_0 = x (Pisier's renorming). Then M N ≤ [·] ≤ √2 M N and [(x+y)/2]² + N((x−y)/2)² ≤ ([x]²+[y]²)/2. The choice of signs with the largest [Σ±a_je_j], as in the proof of (iv) on the sheet N141, gives L(K) ≤ 4M²/c². New in Proposition 3 is only the form of the witness: a walk on the vectors (±a_j) with a drift that stays bounded in N, and a martingale bounded pointwise.

**(6) Section 7 of the report.** The facts in item 3 are right: M = (1+q^m)(1−qP)^{−1}, and P^m = −1 forces an index at which y_j and (Py)_j have opposite signs, so R = (1+q)/(1+q^m). Ball's Theorem 2′ is quoted correctly. The rest is marked as heuristic or numerical. The sentence that the known arguments "lose a factor > 1 at each scale" stays true, but the factor is 1+O(√ε).

## 3. A stronger form of Theorem 1 (found in this audit; not checked by anybody else)

**Setting.** X is a real or complex Banach space, J finite or countable, x_j ∈ X*, Σ_j|x_j(f)|² ≤ ‖f‖² for all f. *Mass* of a set of indices: Σa_j² over the set. For η > 0 let (P_η) be the property: for every finite nonempty B ⊂ J and b_j > 0 (j ∈ B) with Σ_B b_j² = 1, b_j = 0 for j ∉ B, there is f ∈ X with ‖f‖ ≤ 1 and Σ_j(|x_j(f)|−b_j)² ≤ η².

*(D) with the constant 1−ε implies (P_η) with η = 2√ε.* Approximate b in ℓ² by a positive unit sequence with an error ≤ ε. By Bessel's inequality some f, ‖f‖ ≤ 1, has Σb_j|x_j(f)| ≥ 1−2ε, so Σ(|x_j(f)|−b_j)² ≤ 2−2(1−2ε) = 4ε. (For bodies with d(K) ≥ 1−ε: η = √(2ε), Lemma 3.1 of the report.)

**Lemma S1 (one step).** Let (P_η) hold, 0 < η < 1/6. Let a_j > 0, Σa_j² < ∞, z_j scalars, u_j(F) = z_j+x_j(F). Let ρ > 0, ρ' = (1−6η)ρ, θ = ρ−ρ' = 6ηρ, φ(s) = min{1, ((ρ−s)_+/θ)²}, Φ(F) = Σ_ja_j²φ(|u_j(F)|/a_j). If B is a finite nonempty set of indices with |u_j(F)| < ρ'a_j and w is its mass, then there is h ∈ X with ‖h‖ ≤ 3ρw^{1/2} and Φ(F+h) ≤ Φ(F)−w/2.

*Proof.* Take f from (P_η) for b_j = a_jw^{−1/2} on B, and h = 3ρw^{1/2}f. It is enough to bound the mean of Φ(F+h) and Φ(F−h).
*In B:* φ(|u_j(F)|/a_j) = 1. If |x_j(f)| ≥ (2/3)b_j, then |x_j(h)| ≥ 2ρa_j, so |u_j(F±h)| ≥ ρa_j and φ = 0 there. For the other j ∈ B we have b_j < 3||x_j(f)|−b_j|, so their mass is ≤ 9η²w ≤ w/4. So the terms in B sum to at most w/4 at F±h, and to w at F.
*Outside B:* the function G(s) = φ(s/a_j)−s²/(θa_j)² is concave and nonincreasing on [0,∞) (slope −2s/(θa_j)² for s < ρ'a_j; constant slope −2ρ/(θ²a_j) for ρ'a_j < s < ρa_j; then again −2s/(θa_j)²). Hence G(|u|) is a concave function of the real or complex number u, and the mean of φ(|u±p|/a_j) is at most φ(|u|/a_j)+|p|²/(θa_j)². The terms outside B increase in the mean at most by Σ_{j∉B}|x_j(h)|²/θ² ≤ 9ρ²wη²/(6ηρ)² = w/4. ∎

**Lemma S2 (one stage).** In the same situation let 0 < V ≤ 1 and let the mass of {j: |u_j(F)| < ρa_j} be ≤ V. Then there is F' with ‖F'−F‖ ≤ 6ρV^{1/4} such that the mass of {j: |u_j(F')| < ρ'a_j} is ≤ V^{3/2}.
*Proof.* Φ(F) ≤ V. As long as the mass of {|u_j| < ρ'a_j} is > V^{3/2}, choose a finite part B with mass w_i > V^{3/2} and apply Lemma S1. Then Σw_i ≤ 2V, there are at most 2V^{−1/2} steps, and Σ3ρw_i^{1/2} ≤ 3ρ(2V^{−1/2}·2V)^{1/2} = 6ρV^{1/4}. ∎

**Iteration.** Let (P_{η_i}) hold, 0 < η_i < 1/6, i = 0, 1, …; ρ_0 > 0, ρ_{i+1} = (1−6η_i)ρ_i; 0 < V_0 ≤ 1/e, V_{i+1} = V_i^{3/2}. If the mass of {|u_j(F_0)| < ρ_0a_j} is ≤ V_0, Lemma S2 gives F_1, F_2, … with

(I) mass{j: |u_j(F_i)| < ρ_ia_j} ≤ V_i, ‖F_{i+1}−F_i‖ ≤ 6ρ_iV_i^{1/4}.

Since (3/2)^k ≥ 1+k/2, V_{i+k} ≤ V_i^{1+k/2} ≤ V_ie^{−k/2}. So F = lim F_i exists and ‖F−F_i‖ ≤ 6ρ_iV_i^{1/4}Σ_ke^{−k/8} ≤ 54ρ_iV_i^{1/4}. If V_i < a_j², then |u_j(F_i)| ≥ ρ_ia_j.

**Theorem S.** There are absolute constants ε_0 ∈ (0,1) and C with the following properties.

*(S1)* Let 0 < ε ≤ ε_0, m ≥ 1, K ⊂ B_2^m compact, convex, symmetric, d(K) ≥ 1−ε. Then L(K) ≤ (1+Cε^{1/8})(ln(em))^{C√ε}.

*(S2)* Let (D) hold with the constant 1−ε, 0 < ε ≤ ε_0. If 0 < a_j ≤ 1 and Σa_j²(ln(e/a_j))^{C√ε} ≤ 1, then for arbitrary scalars z_j there is F ∈ X with |z_j+x_j(F)| ≥ a_j for all j and ‖F‖ ≤ C.

*(S3)* Let (D) hold with every constant c < 1. Then for all a_j ≥ 0 with Σa_j² ≤ 1 and every δ > 0 there is F ∈ X with |x_j(F)| ≥ a_j for all j and ‖F‖ ≤ 1+δ.

*Proof of (S1).* X = span K with the gauge of K, x_j the coordinates, z = 0, η = √(2ε) ≤ 1/144, all η_i = η. Let a ≥ 0, |a|_2 = 1, t = η^{1/8}, a'_j = (1+t²)^{−1/2}max(a_j, tm^{−1/2}); so |a'|_2 ≤ 1, a'_j² ≥ t²/(2m), a ≤ (1+t²)^{1/2}a'. Let F_0 = f from (P_η) for b = a'/|a'|_2. If |x_j(F_0)| < (1−η^{1/2})a'_j, then the error at j is > η^{1/2}a'_j; so with ρ_0 = 1−η^{1/2} the failing mass is ≤ η²/η = η =: V_0. Let I ≥ 0 be the least integer with V_I = η^{(3/2)^I} < t²/(2m). Then no index fails for F_I at the level ρ_I, and ‖F_I‖ ≤ 1+54η^{1/4}. So L(K) ≤ (1+t²)^{1/2}(1+54η^{1/4})(1−η^{1/2})^{−1}(1−6η)^{−I}. If I ≥ 1, then (3/2)^{I−1} ≤ ln(2m/t²)/ln(1/η) = 1/4+ln(2m)/ln(1/η) ≤ ln(em), so I ≤ 1+ln ln(em)/ln(3/2), and (1−6η)^{−I} ≤ (1+Cη)(ln(em))^{16η}. ∎

*Proof of (S2).* η = 2√ε ≤ 1/144, all η_i = η. *Step 1.* Let A_j > 0, ΣA_j² ≤ 1/e. Start with F_0 = 0, ρ_0 = 1, V_0 = 1/e. For fixed j let i be the least integer with V_i < A_j² and 54V_i^{1/4} ≤ A_j/2; both hold if (3/2)^i > 4ln(108/A_j), so (3/2)^i ≤ 6ln(108/A_j) ≤ 29ln(e/A_j). Then |z_j+x_j(F)| ≥ ρ_iA_j−54ρ_iV_i^{1/4} ≥ ρ_iA_j/2, and ρ_i = (1−6η)^i ≥ ((3/2)^i)^{−16η}. So |z_j+x_j(F)| ≥ (1/3)A_j(ln(e/A_j))^{−16η} for all j, and ‖F‖ ≤ 54. *Step 2.* Put A_j = e^{−1/2}a_j(ln(e/a_j))^{16η}, γ = 32η. Then ΣA_j² ≤ 1/e and ln(e/A_j) ≤ (3/2)ln(e/a_j), so (1/3)A_j(ln(e/A_j))^{−16η} ≥ a_j/6. Apply Step 1 to A_j and to the shifts z_j/6 and multiply by 6: ‖F‖ ≤ 324, γ = 64√ε. ∎

*Proof of (S3).* (P_η) holds for every η > 0. Let 0 < τ ≤ 1/8. Replacing a_j by (1+τ)^{−1}max(a_j, τ2^{−j}) we may assume a_j > 0, at the cost of a factor 1+τ. Let S_0 be a finite nonempty set whose complement has mass ≤ τ⁴, b = the normalized restriction of a to S_0, F_0 = f from (P_{τ³}). An index j ∈ S_0 with |x_j(F_0)| < (1−τ)a_j has an error > τa_j. So with ρ_0 = 1−τ the failing mass is ≤ τ⁴+τ⁶/τ² = 2τ⁴ =: V_0 < 1/e. Take η_i = 2^{−i−4}τ; then ρ_i ≥ (1−τ)² for all i. ‖F‖ ≤ 1+54V_0^{1/4} ≤ 1+65τ. For fixed j take i with V_i < a_j² and 54V_i^{1/4} ≤ τa_j; then |x_j(F)| ≥ ρ_i(1−τ)a_j ≥ (1−3τ)a_j. Divide by 1−3τ and let τ be small. ∎

**Consequences.**
- (S1) contains Theorem 1: (ln(em))^{C√ε} ≤ e^C if ln(em) ≤ exp(ε^{−1/2}), and ≤ exp(Cε^{1/4}) if ln(em) ≤ exp(ε^{−1/4}). For larger m it is far better: for ln ln(em) = 1000 and ε = 10^{−6} the logarithm of the m-dependent factor is 21 in place of 1669.
- (S2), N142: finite C_0-largeness with C_0 ≤ 1+ε gives (D) with 1/C_0 ≥ 1−ε.
- (S3), N142: *if X is finitely C-large for every C > 1, then X is C-large for every C > 1.* That X is large in this case is contained in item (iv) of the sheet N142, although the sheet does not say so: if (D) holds with every c < 1, take f_n with Σb_j|x_j(f_n)| → 1 for a finitely supported unit vector b ≥ 0; then (|x_j(f_n)|)_j → b in ℓ², and a subsequence of the coefficient vectors converges to some v in the closure of the coefficient body with |v_j| = b_j for all j. So all finite sections of the closure are 1-large, and (iv) gives the constant 8. New in (S3) is only 1+δ. Completeness is needed: the space of finite linear combinations with the L² norm (item (v) on the sheet N142) satisfies (D) with every c < 1 and is not large.
- FD-Q3, (ML), N141 and N142 stay open. For fixed c_1 < 1 the bound still tends to ∞ with m, but the exponent of ln m tends to 0 as c_1 → 1. The last sentence in the item "N141" of Section 6 of the report ("it does not give a positive answer for any class of infinite systems") is true for Theorem 1 as stated, not for its proof.

## 4. Numerical tests (`code_audit_A/`, own code; evidence only)

- `one_step.py`: 4000 random cases of Lemma 3.2 with an adversarial choice of the error (coordinates just above the threshold are pushed below it at the smallest cost). The mean of Φ is always at most Φ−δ/2−0.25δ. Full runs up to m = 10⁶ with both schedules of thresholds. (For such m at most three scales occur, so the difference between the schedules cannot be seen there.)
- `geometric_schedule.py`: the same for Lemma S1 with the exact ratio 1−6η, real and complex scalars, finite part B of the failing set: margin again 0.25δ. Table of the two bounds for large ln ln(em).
- `no_loss.py`: the iterations of (S2) and (S3) with an adversary.
- `small_bodies.py`: polytopes in dimensions 2, 3, 4; d(K) by numerical minimization over b, and L(K) by linear programs over all sign patterns with a search over a: L ≥ 1/d and d ≤ 1 ≤ L in all cases, L−1 ≤ 0.4√ε. No conflict with the normalizations.
- `signs_and_martingale.py`: the sign rule of Lemma 4.1 on a hypergraph with 192 edges (n = 16, ε = 1/2): discrepancy ≤ 0.73, allowed 2 (three of 300 weight vectors were skipped, because this random hypergraph has cycles longer than 6 but shorter than the proof needs). One sign vector (N = 1): odd cycles give ε = 2^{−1/2}, the Fano plane 0.67. The walk of Proposition 3 for two ellipsoids with L(K) > 2/c: N(W) ≤ 2.6, N(D) ≤ 1.7, ΣE N(ΔW)² = 3.1 and 3.2, required 0.78 and 0.80.

## 5. Literature and novelty

Searches of 22 December 2026 (four web searches on the subject, four for the quoted sources; keyword searches in the texts of Nazarov's paper and of Verreault's survey of plank theorems, arXiv:2203.05540; Ambrus, arXiv:2201.08823, which gives the symmetrized inequality, as the report says): nothing on coefficient bodies with a dual constant close to 1, on lists of sign patterns, or on random walks as witnesses.
- Theorem 1: new as far as I can tell; superseded by Theorem S. Theorem S: (S1) and (S2) new as far as I can tell; in (S3) only the constant. The scheme (repairing the failing indices with summable costs) is that of de Leeuw, Kahane and Katznelson and of the Theorem on the sheet; new is the truncated functional with a loss of only 1−6η per stage.
- Theorem 2: new as far as I can tell. The hypergraphs are due to Erdős and Hajnal (also Lovász).
- Proposition 3: the witness is new as far as I can tell; the class and the bound of order M²/c² are known (Pisier's renorming and Bang's argument).

## 6. What is worth recording

1. **Theorem S in place of Theorem 1**, after an independent check of Section 3. It is stronger, has one formula instead of three ranges, and (S2) says something about infinite systems, that is, about N141 and N142 themselves. Without that check: Theorem 1 as claimed (fallback text). The limiting case (S3) deserves one sentence with the reference to item (iv) of N142.
2. **Theorem 2**, in a few lines: it closes a natural way to attack FD-Q3.
3. **Proposition 3**: one sentence in the paragraph "Open", without claiming the class or the constant.
4. (ML) as the smallest open case, in half a sentence.

**Exact wording.** `code_audit_A/N141_text.tex` and `code_audit_A/N142_text.tex` (recommended), `code_audit_A/N141_text_fallback.tex` (only Theorem 1, Theorem 2 and Proposition 3; then nothing new on N142). `code_audit_A/apply_texts.py` inserts them into copies of the sheets; both versions compile without warnings (N141 13 pages, N142 7 pages; fallback N141 12 pages).

## 7. Required fixes

None in the proofs. Additions to `constructor_A.md` as errata (or in `AUDIT.md`):
- A1. After the remark on κ: with r' = (1−6η)r at every scale the same proof gives (S1); then the bound in (a) and both ranges follow. (Mine; to be checked.)
- A2. Proposition 3, second statement: known with the constant 4M²/c² by Pisier's renorming and the argument of item (iv) on the sheet N141.
- A3. Reference for Theorem 2: Erdős and Hajnal, Definition 13.2, Theorem 13.3 and Corollary 13.4.
