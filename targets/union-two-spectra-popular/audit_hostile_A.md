Curated by Paata Ivanisvili

# N132, "Sidon text" (older_texts/n132_sidon_text.md, Theorems U, X, W, Z): hostile audit

Started: Tue Dec 29 11:08:37 PM PST 2026. Finished: Tue Dec 29 11:26:56 PM PST 2026.

**Target:** `older_texts/n132_sidon_text.md`, md5 d6a5e069fdca520859d32d2fce4aed82, 479 lines, read completely. Compared with: sheet N132 (md5 2f9b34ab50059cff4ccab8851dc3c1ad), `paper/zygmund-union`, `zygmund-union-large-sets`, `zygmund-union-few-scales`, `sidon-spectra-uniform`, `targets/union-two-spectra-3/constructor_A.md` ("T3"). I did not open any other report on this target. The text itself contains remarks of earlier readers; I derived everything again without relying on them.

**The file name is misleading.** The text contains nothing on Sidon sets of harmonic analysis: no theorem of Rider, Pisier, Bourgain or Rodríguez-Piazza is quoted, and there is no passage from exponential integrability or L^p growth to small values of |f|. These points of the task do not occur. The text proves four theorems on unions A∪B of two sets with R(A), R(B) ≤ R. (The project's theorem on Sidon spectra is item (xiii) of the sheet; it is another result and is not touched here.) Classical facts used: Jensen's formula, the orientation theorem of Hakimi (= Hall's theorem with Q places for each vertex), Schur's test, Bézout's theorem; all hypotheses are satisfied (finite graphs, finite sets).

## 1. Verdicts

| statement | verdict |
|---|---|
| Tools: Lemma P, (F1)–(F4), Lemma J (T3), Lemma 2.1–2.3 (P1), Steps 1–3 (P2) | VALID |
| Theorem U (popular pairs = sparse graph) | VALID (Q ≥ 1) |
| Theorem X (thin pairs, one side for each piece), Corollaries 1–4, remark on p sets | VALID; one sentence of comparison to be corrected (issue 1) |
| Theorem W (potentials), corollary on chains, "Together" | VALID |
| Key Lemma, (P), Theorem Z (a), (b), (c), consequences 1–4 | VALID (R ≥ 1); one constant in a comparison to be corrected (issue 2) |
| (Z1), (Z2), (Z3): stated without proof | VALID; proofs added in Section 5 |
| Section 8: example "W is not contained in Z", glued pair, N ≤ 20R | VALID WITH FIX (issue 3, harmless) |
| Section 9, numbers 1, 2 | VALID (number 1 with the wording of issue 4) |
| Section 9, number 3 | not a theorem; it is marked as an observation, correctly |

No gap and no wrong theorem was found. **Novelty in one line:** new relative to the sheet and, as far as a short search shows, new in the literature; Theorem Z (c) contains items (iii), (xvi) (two spectra) and (ii) (two translates), Theorem W is independent of it. The question of the sheet stays open.

## 2. The claims (A, B ⊂ ℤ disjoint, R(A), R(B) ≤ R; ν_r = number of representations r = a−b)

- **U.** If outside of 𝒫 ⊂ A×B every r has ≤ K representations and #(𝒫∩(A′×B′)) ≤ Q(#A′+#B′) for all finite A′, B′, then C(E,A∪B) ≤ F_{R,K,Q}(μ(E)) for all E of positive measure.
- **X.** The same if A∪B is divided into J pieces C_j (each in A or in B) and for each j the condition of U holds between C_j and the later pieces of the other set, only for the r on one side σ_j of 0. F depends on R, K, Q, J.
- **W.** The same if outside of 𝒬 every r has ≤ K representations and on 𝒬 the function 1_{a>b} has the form p(a)−q(b). Case: chains of blocks, large multiplicities only between neighbouring blocks, any number of blocks. F depends on R, K.
- **Z.** E(𝓡,K,ε): Σ_{r∈𝓡, K≤ν_r≤n/K}ν_r(A′,B′)² ≤ εn² for all finite A′, B′, n = max(#A′,#B′). (a) E(ℤ,K,ε_0(R,m)) for one K gives C ≤ F(R,m,K) for μ(E) ≥ m. (b) one side of 0, up to D_0 dyadic intervals, with ε(K) → 0: all E, F depends on R, D_0, ε(·). (c) the same for J pieces.

## 3. Step table

| step | what I checked | result |
|---|---|---|
| Lemma P | c = min{(m−m′)/(2N), m′κ}; the sets E_k keep measure ≥ m′; one W for all shifts; largest k with \|a_k\| ≥ (N+1)^{−1/2}ρ^k; ≤ ⌈1/c⌉ iterations; the class is closed under finite subsets | ok; F_0 depends on J, R, N, m, m′, c_0 only |
| (F1)–(F4) | Σ\|ρ\|² = 1/N; \|g+½\|² ≤ ½F+¼X² multiplied out | ok |
| Lemma J | D = 0: Jensen, log⁺\|H\| ≤ \|H\|; Step 1: factor e^{−4π}, measure ≥ 5m′/8−η_n, lower and upper bound of the Poisson kernel; Step 2: factor ≤ e^{4π} on the removed interval; induction (D,m′,B) → (D−1,m′/2,e^{4π}B) | ok; intervals may depend on n; uniform, since it is proved for arbitrary sequences |
| U (a)–(e) | overlap ≤ R of two classes; 2J labels: τ = 2J²R/N; s ≤ 1+2τ, also the case s > 1; η = κ²/(256Q) | ok |
| X (1)–(5), Steps 1, 2 | classes with x_r ≥ η or y_r ≥ η; 4ηQ′+(3/2)η ≤ 6ηQ′; order: n → ∞, then η′ → 0 | ok |
| X, remark on p sets | choice η_0 > … > η_p; at most p−1 negative frequencies remain | ok |
| W (1)–(3) | see point C | ok; order: n → ∞, then L → ∞ |
| Key Lemma | see point A; own random test of G² ≤ 2Z+4(2u+1)Y (6276 cases): quotient ≤ 0.29 | ok |
| Z (a) | 2‖v‖ ≤ κ/4; the labels outside 𝓕 have w_r < η | ok |
| Z (b), (c) | ‖G_S‖² ≤ 2(1+2R/n) ≤ 6; order: n, g, η, k, u; the exceptional intervals may depend on k and on n | ok |
| consequences 1–4 | dyadic sums 8Q/K; negation in 3 (ii); ν² ≤ 2ν(ν−1) in 4 | ok |
| (E1)–(E3), chains | algebra; brute force p ≤ 13 (maxima 1, 2, 4); integer chains (p,L) = (31,5), (67,5), (43,6), (61,8) | ok |
| end points | μ(E) = 1 trivial; empty pieces, J = 1, 𝒫 = ∅, K = 0, one-point sets | ok |

## 4. The three points that decide the validity (own derivation)

**A. Key Lemma: ε_0 does not depend on K.** For a label r the inner sum is ≤ Σω(P), ω = 2^{−(i+j)/2}, over the pairs P ∈ C_i×D_j with this label; s = i+j, o = i−j.
Blocks with |i−j| ≤ 2u and ν ≥ k: if ν ≤ n/k, then n ≤ 2(2^ip_i+2^jq_j) and 2^{−(i+j)/2}2^i ≤ 2^u; the hypothesis gives the ℓ²(r) norm ≤ 2(4u+1)2^uε^{1/2}. If ν > n/k, a block has at most 4k³R² such labels, and w_r < η gives ≤ 8(4u+1)k³R²η for the sum of the squares.
All other pairs: G² = ΣΣω(P)ω(P′) over pairs with the same label and with many pairs (T ≥ h) for their s.
– If |o+o′| > 2u, say i+i′ > j+j′+2u, then ωω′ ≤ 4·2^{−u}ρ_dρ_{d′}, and c−c′ = d−d′ ≠ 0 has ≤ R solutions (c,c′). Sum over all r: ≤ 4R2^{−u}.
– P = P′, |o| > u: Σ_s2^{−s}T^s ≤ G²/h.
– If |o+o′| ≤ 2u: for given s, s′, o there are ≤ 2u+1 values o′ (parity), so ≤ (2u+1)(Σ_s2^{−s/2}‖t^s‖_2)² with ‖t^s‖_2² ≤ kT^s+Σ_{|o|>2u}t(t−1) ≤ (k/h)(T^s)²+Y^s. With h = 8(2u+1)k this is ≤ ¼G²+2(2u+1)Y.
So G² ≤ 2Z+4(2u+1)Y with Σ_rZ ≤ 4R2^{−u}, Σ_rY ≤ 25R4^{−u}. Few pairs (T < h): ≤ 2(g+1)h/N+18h²2^{−g}.
Order of choice for a given σ: u = u(R,σ); ε_0 = ε_0(R,σ,u); then k = K; then h, g, η, N. K enters only in terms that are multiplied by η, 1/N or 2^{−g}. So ε_0 = ε_0(R,m), as claimed.

**B. Localization (X and Z, Step 1).** Let x_{r_0} ≥ θ² and S = {c: c−r_0 ∈ D}. For r ≠ r_0 the condition c−r_0, c−r ∈ D leaves at most R elements c, since the difference of the two is fixed and R(D) ≤ R. So the at most 2⌈2/η⌉ other labels with w_r ≥ η carry together ≤ 2⌈2/η⌉R/n. The labels with w_r < η are small in L² by A. So H = ρ(S)+t·e_{r_0}+(frequencies > 0) is small on E: ∫_E|H| ≤ τ → 0. e_{−r_0}H has no negative frequency and the constant term t, so |t| ≤ e^B(τ/m)^m → 0; H−t·e_{r_0} has none and the constant term ρ(S), so ρ(S) → 0. This contradicts ρ(S) ≥ θ². G_S is small on E for *every* S, because ∫_E|G_S| ≤ (n^{−1}Σ∫|P_Sγ_i|²)^{1/2}(n^{−1}Σ∫_E|β_i|²)^{1/2}; this is the new idea, and it is correct.

**C. Gauge (W).** Multiplying the coefficients at a by e^{iεp(a)} and at b by e^{iεq(b)} changes Σ|f_i|² and Σ|h_i|² only by O((R/n)^{1/2}) in L², because R(A), R(B) ≤ R bounds the number of terms for each frequency. So |e^{iε}X+Y| ≤ ½+small for each ε, and the best ε gives |X|+|Y| ≤ ½+small. On E, X+Y ≈ −½; hence X, Y ≈ real and ≤ 0 there, and Z = ½+X+Ȳ ≈ ½+X+Y ≈ 0 on E. X has only positive, Y only negative frequencies; so Z has no negative frequency and the constant term ½: against Jensen's formula. The error depends on ε, so finitely many ε are used; the loss is O(L^{−2}). Correct.

## 5. Issues, with the complete text of each fix

No fatal issue.

**1 (to be fixed, a false comparison).** Section 1, Corollary 1: "for 𝒫 = ∅ it is Theorem 1(a) of T3". Theorem 1(a) of T3 also allows large multiplicities at the k < 0 in D dyadic intervals; X with 𝒫 = ∅ gives only D = 0. *It is really not contained in X:* in the chain of Section 8 take N_i = Σ_{j<i}(T+10^jΛ) with T so large that all |r| of neighbouring blocks lie in one interval [2^s,2^{s+1}). N_i−N_{i′} still determines i and i′, so R(A), R(B) ≤ 6 and T3 applies with D = 1. But let L = 2J. By the window argument of Section 8 every partition into J pieces has a j for which, on each side of 0, at least M³/(2J²) pairs of (C_j∩block i)×(D_j∩block i±1) have only ≤ 16p² labels. If (C_j,D_j) were thin on one side, then M³/(2J²)−16Kp² ≤ #𝒫∩(C′×D′) ≤ 2QM², which is false for large p.
*Fix:* "For 𝒫 = ∅ it is Theorem 1(a) of T3 with D = 0. The case D ≥ 1 is contained in Theorem Z (b), not in Theorem X." In the first paragraph of "Theorem X" replace "contains both, and more" by "contains Theorem U and the case D = 0 of Theorem 1(a) of T3, and more".

**2 (to be fixed, a constant).** Section 6, consequence 2: "Theorem 1 of T3 for two sets (ε(K) = 0 for K > R)" is correct for its special case (a) only. *Fix:* "Theorem 1 of T3 for Λ ⊂ A∪B: with the 2J pieces Λ^{(1)}∩A, Λ^{(1)}∩B, Λ^{(2)}∩A, … every (C_j,D_j) satisfies the condition of (b) on one side, with JD dyadic intervals and ε(K) = 0 for K > JR."

**3 (to be fixed, harmless).** Section 8, proof for (c): "ν_r ≤ M" (twice) holds only for the pairs with a common value. *Fix:* "ν_r ≤ M+4 (at most one pair for each common value, and at most 4 pairs with different values by (E3))" and "so ν_r ≤ M+4 ≤ n/K for large p".

**4 (cosmetic).** Section 9, number 1: after ψ is replaced by a polynomial, g = −½ is no longer exact. *Fix:* "Replace ψ by its Fejér mean of a degree < K. Then ∫g = 0; |g| ≤ ½ stays true, because the values of the mean lie in [−q_0/(1−q_0),1] and |ā+ta| is a convex function of t; and g = −½ holds on E_1∩{Kx ∈ I_0} up to an L² error that tends to 0 as K → ∞."

**5 (cosmetic).** Add "R, Q ≥ 1" to Theorems U, X, Z. In "Limits" add "for p²θ ≥ 1+16R/θ²". In (Z1) add "R(C), R(D) ≤ R"; in (Z3) add "D_j also contains the elements of A′ or B′ in the other set".

**6 (cosmetic).** The file uses, only in remarks, things that it does not contain: the statement (S), Theorem V with its Lemma 2, "Example over F_q" (Section 3). Delete these remarks or add the texts. The file name should not contain "sidon".

**7 (cosmetic, a claim of novelty).** Section 3, "What is new": the pairs of (x) for a B_4-set {r_v} are covered by Theorem 1 of T3 with D = 0, too, without growth: for r_v > 0 no k < 0 has large multiplicity; for both signs take the pieces A_{−−}, B_−, A_{+−}, B_+, A_{++} (signs of r_u, r_v) in this order. *Fix:* add "(These pairs are also a case of Theorem 1 of T3. U is needed for sparse graphs with long paths a_1 < b_1 < a_2 < b_2 < …)". An example of this kind with R = 1 is in Section 7 of this report.

## 6. Proofs of (Z1)–(Z3), which the text states without proof

**(Z1).** Let C′ ⊂ C, D′ ⊂ D be finite, D′_i = D′∩D^i, ν_r = Σ_iν_r^i, n = max(#C′,#D′), n_i = max(#C′,#D′_i) ≤ n, r ∈ 𝓡, K ≤ ν_r ≤ n/K. The i with ν_r^i < M contribute less than qM ≤ K/2 ≤ ν_r/2 to ν_r. So ν_r² ≤ 4(Σ_{i: ν_r^i≥M}ν_r^i)² ≤ 4qΣ_{i: ν_r^i≥M}(ν_r^i)². For fixed i the r with M ≤ ν_r^i ≤ n_i/M give ≤ εn². There are at most 4M³R² labels with ν_r^i ≥ M, ν_r^i > n_i/M (count in the Key Lemma), and ν_r^i ≤ ν_r ≤ n/K for them; they give ≤ 4M³R²n²/K². Sum over i: 4q²(ε+4M³R²/K²)n². ∎
**(Z2).** Suppose it is false. Then for every n there are sets as in (Z2) with δ = 1/n and families γ_1,…,γ_n as in the proof of (c). There take k = K fixed and ε = 1/n in Ψ. If n → ∞, then g → ∞, η → 0, u → ∞ in this order, then Ψ → 0. The rest of the proof is unchanged. ∎
**(Z3).** As in (c), ρ(C_j) → 0 for all j (D_j contains the elements of A′ or B′ in the other set). Let β_i = P_{A′∪B′}γ_i, t = ρ(A′)+ρ(B′) → 1; then n^{−1}Σ∫_E|β_i|² → 0. Step A of Theorem U for the restriction of ρ gives o(1) ≥ tκ−2τ−2‖v‖ with κ = κ(m/2), ‖v‖ ≤ κ/8, τ → 0: a contradiction. ∎

## 7. Comparison with the sheet: is it really stronger?

Yes, for two spectra. *Contained in the new theorems:* (xvi) for Λ ⊂ A∪B is a case of Z (c), see issue 2. Items (iii), (ii) and the pairs of (x) in (xv) are themselves cases of (xvi) (own remark, easy to check; it could be said on the sheet): (iii) with the pieces {b < φ(b)}, Λ_1, {b > φ(b)} and D = 0; (ii) with D = 1, because between two translates only one label has more than R representations; for (x) with r_v > 0 no k < 0 has large multiplicity.
*Not contained:* (ii) and (xvi) for three or more spectra, (xi), (xiii), (xiv), (xvii).

**No item of the sheet contains U, X, Z or W (own example, two B_2-sets).** Let z = (s,t) ∈ {1,…,V}², x_1(z) random in [1,H], r_i(v) random in [100^iH, 2·100^iH] (i < L, v ≤ V), H = (LV²)^6, and x_{i+1}(z) = x_i(z)+r_i(s) for odd i, = x_i(z)+r_i(t) for even i. Let A (B) be the set of all x_i(z) with odd (even) i. For most choices the only coincidences are the forced ones. Then R(A) = R(B) = 1, the labels ±r_i(v) have exactly V representations, all other labels at most 1, and the popular pairs form disjoint paths (test for (V,L) = (4,6), (6,6), (8,5): so it is). So U applies with R = K = Q = 1, and W, too.
– (xvi) with given J, D, R′ fails for L ≥ (J+1)(J²D+1) and large V: let c_i(z) be the number of the piece of x_i(z). Among J+1 consecutive i there is one with c_i(z) ≥ c_{i+1}(z), and then −r_i is a negative label between the two pieces (or in one piece). By the pigeonhole principle some label at one such i has ≥ V/J³ > R′ representations for one pair of pieces. This happens in J²D+1 disjoint windows, at different dyadic scales.
– (xi), (xv), (xiii) fail already for the first block: it has V² elements in [1,H], but s+Σ_{d,D}(N) has at most (C_D log H)^d there, and λ_q ≥ V/(2e) for q = log(50H), so λ_q/q is not bounded.
– (xvii) applies, but only for μ(E) > 1/3.
So for μ(E) ≤ 1/3 the new theorems give a bound for pairs of B_2-sets that no item of the sheet covers.

*Explicit?* U, X, W, Z (a), and Z (b), (c) with D_0 = 0 use only Jensen's formula and Lemma P; their bounds can be written down. With D_0 ≥ 1 Lemma J is proved by contradiction, so F is not explicit. The text claims nothing else.

## 8. Does the text answer the question of the sheet?

No, and it does not claim it. The question asks for a bound in terms of R and μ(E) for **all** pairs A, B with R(A), R(B) ≤ R. The new theorems need a hypothesis on the pairs with large multiplicity. What is left (consequence 3, correct): families of pairs that contain, for every K, pieces A′, B′ with Σ_{K≤ν_r≤n/K}ν_r² ≥ c n² ("grids"), on both sides of 0 and at unboundedly many scales, and that are not chains with popular pairs only between neighbouring blocks. The smallest open case (two B_2-sets, μ(E) ≤ 1/2) stays open.

## 9. Novelty and credit

- *Search (29 December 2026, 23:20 PT; arXiv and general web search):* unions of two sets with bounded R; Mikheev's theorem with constants; Λ(p)-sets and local norms. Read or searched: Hare 1988, Theorem A (constant depends on E); Demange's survey 2006, Theorem 2.12 (the same, after Mikheev); Neuwirth's text on uniformizable Λ(2)-sets; Kovrizhkin, arXiv math/0212129, and Saucedo–Tikhonov, arXiv 2603.21950 (one spectrum with bounded R). None has a union with a constant that depends on μ(E) only. So U, X, W, Z seem to be new. The two new ideas are the localization to one label and the change of gauge.
- *Credit that a paper must give:* A. Zygmund and F. Nazarov for the expansion argument behind Lemma P (the text says so); Hakimi (J. Franklin Inst. 279 (1965)) or P. Hall for the orientation; Jensen's formula for spectra on one side is classical. Lemma J with dyadic intervals and the averaged matrix ρ are from the fourth paper of the project (`zygmund-union-few-scales`).
- For the sheet I suggest two new items: Theorem Z (c) with (a), and Theorem W with its corollary; U and X as special cases.

## 10. What I did not check

- The copies from `notes_I.md` and `report.md`: these files are not in the repository and I did not find them. The 11 copies from the repository agree word for word with their sources (own script).
- Theorem V and "Theorem V is contained in Z": V is not in the text. If its Lemma 2 gives the quoted bound for e_K, the conclusion follows from consequence 1.
- Proposition B of T3 (used only in remarks), and the reports of the earlier readers on their own programs.
