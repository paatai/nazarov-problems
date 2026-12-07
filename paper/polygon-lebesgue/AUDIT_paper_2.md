# Paper audit 2 — `paper/polygon-lebesgue/` (independent)

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Audited version: `main.tex` md5 53a871c29da705fddd0ffb13862d63a1 (945 lines), `main.pdf` md5 5b7a63464e81863e5b5f6cfe1c710917 (20 pp.).
Started 2026-12-07 06:00 UTC.

## Status of this report
IN PROGRESS. Sections are filled as the audit proceeds.

## Summary
(pending)

## FINAL VERDICT
(pending)

## Part 2(a). Own derivation of Proposition 4.1 for arbitrary phases and windows (written BEFORE reading the proof in §4)

Read so far: §1–§3 and the statement of Proposition 4.1 (lines 1–308). Notation as in the paper: F_N(τ) = |sin πNτ / sin πτ|,
x_k = {kp/q} (k ∈ K_q), |b_k| = |w_k| ∈ [1/(2π|k|), min(1/(4|k|), 1/(2π|k|) + 1/(2q))], L = log q + 2, (S_c): ‖dp/q‖ ≥ c/|d| for 0<|d|<q.

**Step 0 (windows reduce to phases).** E_{M,M′}(t − x_k) = e(M(t − x_k)) D_{N−1}(t − x_k), so P(t) = e(Mt) Σ_k b′_k D_{N−1}(t − x_k) with
b′_k = b_k e(−Mx_k), |b′_k| = |b_k|. Hence the window [M, M′] is the window [0, N−1] with other unimodular phases; the statement for
arbitrary phases on [0, N−1] implies the one for all windows. Only |E_{M,M′}| = F_N enters, except in the weak-type step, which is
valid for complex coefficients (Lemma 2.3(b)).

**Step 1 (trivial regime).** c ≤ ‖p/q‖ ≤ 1/2, so log(1/c) ≥ log 2, and log L ≥ log(2 + log 2) > 0.98: the factor
(log L + log(1/c)) is ≥ 1.67, so every O(L + log N) error is admissible. If log(1/c) ≥ L the claim is trivial: ‖P‖₁ ≤ Λ_q(1 + log N)
≤ L(1 + log N)/2 and 0 ≤ T_q(N) ≤ (4/π³)·log q·log N, so |‖P‖₁ − T_q(N)| ≤ C L (L + log N) ≤ C (L + log N) log(1/c).
So assume log(1/c) < L. Also q = 2 is trivial (one peak, ‖P‖₁ = (1/4)‖F_N‖₁ = (1/π²)log N + O(1), T_2(N) = O(log N)); assume q ≥ 3,
so L² > 8.

**Step 2 (windows).** ρ_k = c/(|k|L²) ≤ 1/16, I_k = [x_k − ρ_k, x_k + ρ_k]. Dyadic blocks B_m = {k ∈ K_q : 2^m ≤ |k| < 2^{m+1}}:
two indices of B_m differ by less than 2^{m+2} < q·(something) and by (S_c) their points are c/2^{m+2}-separated. For j ≠ k:
‖x_j − x_k‖ ≥ c/|j − k| ≥ c/(|j| + |k|).

*Points inside a window.* If j ≠ k and ‖x_j − x_k‖ ≤ 2ρ_k, then |j − k| ≥ |k|L²/2, so |j| ≥ |k|(L²/2 − 1). An arc of length 4ρ_k
contains at most 4ρ_k·2^{m+2}/c + 1 points of B_m, so
Σ_{j ≠ k, ‖x_j − x_k‖ ≤ 2ρ_k} |b_j| ≤ Σ_{m ≤ log₂q} (4/(|k|L²) + 2^{−m−2}·1[2^{m+1} > |k|(L²/2 − 1)]) ≤ C/(|k|L).   (W)

*Disjoint "good" windows.* Call j bad if x_j ∈ 2I_k for some k ≠ j with |k| ≤ |j| (|k| = |j| is impossible: ‖2jp/q‖ ≥ c/(2|j|) >
2ρ_j). If |j| ≥ |k| and I_j ∩ I_k ≠ ∅ then ‖x_j − x_k‖ ≤ ρ_j + ρ_k ≤ 2ρ_k, so j is bad: the good windows are pairwise disjoint.
By (W), Σ_{bad j} |b_j| ≤ Σ_k C/(|k|L) ≤ C.

**Step 3 (main term).** By Lemma 2.2 (ρ_k ≤ 1/2): |b_k|∫_{I_k} F_N(t − x_k) dt = |w_k|((4/π²)log⁺(Nρ_k) + O(1)). With
|w_k| = 1/(2π|k|) + O(1/q), Λ_q ≤ L/2, X = Nc/L², K = ⌊q/2⌋ (each |k| < q/2 occurs twice in K_q, |k| = q/2 once):
Σ_k |w_k|∫_{I_k}F_N(t − x_k) = (4/π³) Σ_{k ≤ K} k^{−1} log⁺(X/k) + O(L + log N).
For X > 1, K′ = min(K, X): Σ_{k ≤ K′} k^{−1}log(X/k) = log X log K′ − ½log²K′ + O(1 + log X) (monotone pieces of u ↦ log(X/u)/u),
which is ½log²X if K′ = X and ½(log²X − log²(X/K)) if K′ = K. Hence the main term is (2/π³)(log²X − (log⁺(X/K))²) + O(L + log N).
Since 0 ≤ log N − log X = log(L²/c) = O(log L + log(1/c)) and |log(q/K) − log 2| ≤ 1, comparing with T_q(N) costs
O((min(log N, L) + 1)(log L + log(1/c))) + O((log L + log(1/c))²), and the last term is ≤ C L (log L + log(1/c)) because log(1/c) < L.
Bad windows: Σ_{bad k}|b_k|∫F_N ≤ C(1 + log N).

**Step 4 (interaction).** On I_k write P = b_k E_{M,M′}(· − x_k) + R_k. Then Σ_k ∫_{I_k}|R_k| ≤ Σ_k Σ_{j ≠ k}|b_j|∫_{I_k}F_N(t − x_j)dt.
(i) Pairs with ‖x_j − x_k‖ ≤ 2ρ_k: ∫_{I_k}F_N(· − x_j) ≤ 1 + log N, and by (W) the sum is ≤ (1 + log N)Σ_k C/(|k|L) ≤ C(1 + log N).
(ii) Pairs with ‖x_j − x_k‖ > 2ρ_k: on I_k, ‖t − x_j‖ ≥ ‖x_j − x_k‖/2, so ∫_{I_k}F_N(· − x_j) ≤ 2ρ_k/‖x_j − x_k‖ and the term is
≤ (1/(2L²))·c/(|j||k|‖x_j − x_k‖). For j ∈ B_a, k ∈ B_b with b ≤ a, Lemma 2.4(b) (separation c/2^{a+2}, nearest distance
≥ c/(2^{a+1} + 2^{b+1})) gives Σ_{j ∈ B_a} 1/‖x_j − x_k‖ ≤ (2(2^{a+1} + 2^{b+1}) + 2^{a+3}(a+1)log 2)/c, hence
Σ_{k ∈ B_b}Σ_{j ∈ B_a} c/(|j||k|‖x_j − x_k‖) ≤ C(a + 1); for b > a sum first over k ∈ B_b with j fixed: ≤ C(b + 1). Summing over
a, b ≤ log₂ q: Σ_{j≠k} c/(|j||k|‖x_j − x_k‖) ≤ C log³q, so (ii) ≤ C L. (The order of summation matters: summing over j first
for all blocks produces a spurious q/L² from the nearest point.)
So Σ_k ∫_{I_k}|R_k| ≤ C(L + log N).

**Step 5 (off the windows).** U = ∪_k I_k. For t ∉ U and each block B_m, t is at distance ≥ c/(2^{m+1}L²) from every point of
B_m, so by Lemma 2.4(b) Σ_{k ∈ B_m}|b_k|F_N(t − x_k) ≤ (1/(2^{m+3}))Σ 1/‖t − x_k‖ ≤ L²/(2c) + (m + 1)/c, and
Y := sup_{T∖U}|P| ≤ C L³/c. Layer cake with Lemma 2.3(b) (B = Λ_q ∈ [1/(2π), L/2]):
∫_{T∖U}|P| ≤ ∫_0^Y min(1, 15B/y)dy ≤ 15B(1 + log⁺(Y/(15B))) ≤ C L(log L + log(1/c)).

**Step 6 (conclusion).** Upper bound: ‖P‖₁ ≤ Σ_{all k}∫_{I_k}|P| + ∫_{T∖U}|P| (overlaps only help).
Lower bound: ‖P‖₁ ≥ Σ_{good k}∫_{I_k}|P| ≥ Σ_{good k}(|b_k|∫_{I_k}F_N(· − x_k) − ∫_{I_k}|R_k|). Steps 3–5 give
|‖P‖₁ − T_q(N)| ≤ C(log N + L)(log L + log(1/c)). Only |b_k| and the separation entered, apart from Lemma 2.3(b).

*Peak structure / factor 2.* The k-th peak is kept only on a window of radius ≍ c/|k| (up to the L² loss), so it contributes
(4/π²)|w_k| log(N/|k|) instead of (4/π²)|w_k| log N; Σ_{k ≤ q/2} (1/k)log(N/k) ≈ ½log²N for q ≈ N, while the triangle inequality
gives Σ(1/k)log N ≈ log q log N: the factor 2. The tails 1/‖t − x_k‖ beyond the windows are controlled collectively by Lemma 2.3(b).

**Verdict on statement 1 of STATUS.md (Proposition 4.1, arbitrary phases |b_k| = |w_k| and windows [M, M′]), own derivation:
the statement is true.** (Comparison with the paper's proof: below.)

**Comparison with the paper's proof (lines 323–449), read after the derivation above.** Same architecture (windows of radius
≍ c/(|k|L²), interaction via a double sum over dyadic blocks, sup bound O(L³/c) off the windows, layer cake with Lemma 2.3(b)).
Differences: the paper uses Y = 8L²/c, open windows U_k, and the partition V_k = {κ(t) = k} where κ(t) is the index of largest |k|
among the windows containing t (the *small* window wins; the loss is E_U), whereas I discarded the "bad" indices (the *large* window
wins). Both are correct. Every constant was rechecked: (4.1) and δ_j; (4.2) needs L² ≥ 4 (true, L ≥ 2); |k′| > 15|k| on overlaps;
Lemma 4.3 (16(1 + (j+1)log 2) ≤ 27.1(j+1), Σ_{m ≤ J₁} m² ≤ J₁³, factor 2 from symmetry gives 54.2 ≤ 55 — the doubling is implicit
in the text but the constant 55 accounts for it); Lemma 4.4 (count 2^{j+4−i}/(cY) + 1, log(3·2^{j+1−i}) ≤ m + 3,
Σ_j Σ_{m ≤ j}(m + 3) ≤ 4J₁³, Σ_m 2^{−m−1}(m + 3) = 2.5); Lemma 4.5 (case k ∈ Π(k′): V_k ∩ U_{k′} = ∅ and ‖t − x_{k′}‖ < 3ρ_k,
integral log(3|k′|/|k|); numerics 22.7L + 3.7L ≤ 27L and 5.6L ≤ 6L with J₁ ≤ 1.45L, J₁³ ≤ 3.05L³); Lemma 4.6 (η_j, Z₀ ≤ 6.35L³/c
≤ 6.6L³/c, monotonicity of x(1 + log⁺(Z₀/x))); Lemma 4.7 (all cases q = 2, X < ⌈q/2⌉, X ≥ ⌈q/2⌉; 1 < q/(2K′) ≤ 2); the passage
X = N/Y → N (log Y ≤ 5log L + log(1/c); (log⁺u)² − (log⁺v)² ≤ 2log⁺u·log(u/v)). The proof uses |b_k| only, and E_{M,M′} only
through |E| ≤ min(N, 1/(2‖τ‖)), Lemma 2.2 and Lemma 2.3(b) (complex coefficients). **Statement 1 (Proposition 4.1 for arbitrary
phases and windows): VALID.**

## Part 2(b). Own derivations for §7 (written from the statements only, BEFORE reading the proofs at lines 684–815)

Read for this part: the statements at lines 667–683, 688–690, 702–708, 713–720, 736–741, 750–754, 763–768, 780–785, 793–799 and
the definitions of §6 (β_Γ, B_Γ, ε_Γ).

**Lemma 7.1 (shifted exact formula).** pj/q + θ = (pj + j₀)/q + β₀/q; with r = pj + j₀ and r mod q ≤ q − 1, ((r mod q) + β₀)/q < 1,
so {pj/q + θ} = {r/q} + β₀/q. Lemma 3.1(a) with r = pj + j₀ and e(−kpj/q) = e(−jx_k) gives
f_{p/q,θ,N} = (w₀ + β₀/q)D_N + Σ_k w_k e(−kj₀/q) D_N(· − x_k). The new phases have |b_k| = |w_k|. **VALID.**

**Lemma 7.2 (reduction with carries).** γ = α − p/q, |γj| < 1/q for 0 ≤ j ≤ N; u_j = {pj/q + θ} = (r_j + β₀)/q with
r_j = (pj + j₀) mod q. Then {αj + θ} = u_j + γj − 1[j ∈ P₊] + 1[j ∈ P₋], P₊ = {u_j + γj ≥ 1}, P₋ = {u_j + γj < 0}.
j ∈ P₊ forces γ > 0, r_j = q − 1 (a single residue class of j mod q, as p is invertible) and γj ≥ (1 − β₀)/q, i.e. j ≥ j*:
P₊ is a set of consecutive terms of an arithmetic progression with difference q. j ∈ P₋ forces γ < 0, r_j = 0 and
|γ|j > β₀/q: again consecutive terms of a progression. At most one of P± is nonempty. With Lemma 2.1(c),(d):
‖f_{α,θ,N} − f_{p/q,θ,N}‖₁ ≤ (1/(qN))·2N(1 + log(N + 1)) + (1 + log(N + 1)) ≤ 3(1 + log(N + 1)) ≤ 4(1 + log(N + 1)).
(q = 1 included: u_j = {θ}.) For θ = 0, P₊ = ∅ and P₋ = {j > 0 : q | j} (Lemma 3.2). **VALID.**

**Theorem 7.3.** For convergents, |α − p_n/q_n|N < N/(q_nq_{n+1}) < 1/q_n. Lemma 7.2, then Lemma 7.1 with |w₀ + β₀/q| < 1, then
Proposition 4.1 with M = 0, M′ = N, phases b_k = w_k e(−kj₀/q) and c = 1/(A_n + 2) (Lemma 2.6); T_q(N + 1) − T_q(N) = O(1) and
L ≤ log N + 2 give the same error as in Theorem 1.3, with constants independent of θ. **VALID** (given Proposition 4.1 with phases).

**Lemma 7.4.** (iv) From Lemma 7.1: ‖f‖₁ ≤ (1 + Λ_q)(1 + log(N + 1)) ≤ (2 + log q)(1 + log(N + 1)); q = 1: f = {θ}D_N.
(ii) Dirichlet: 1 ≤ q′ ≤ N with |q′α − p′| ≤ 1/(N + 1), so |α − p′/q′|N < 1/q′ (reduce to lowest terms; the inequality survives).
Then f = f_{p′/q′} + γΣ_j j e(j·) ∓ Σ_{P±} e(j·), and: f_{p′/q′} = (w₀ + β₀/q′)D_N + Σ_k b_k D_N(· − x_k) has weak type
15(1 + Λ_{q′})/y by Lemma 2.3(b) (the points 0, x_k are distinct); |γΣ j e(jt)| ≤ |γ|(N|D_N| + Σ_{u<N}|D_u|) ≤ 1/‖t‖, weak type
2/y; a progression sum has |·| ≤ 1/(2‖q′t‖), weak type 1/y. Hence |{|f| > y}| ≤ C₂ log N/y for N ≥ 3. (i) From (ii) and |f| ≤ N + 1
by the layer cake, or from Lemma 7.2 + (iv) with q′ ≤ N. (iii) E = {|f| > y₀}, y₀ = C₂ log N·e^{√log N}: |E| ≤ e^{−√log N} and
∫_{T∖E}|f| ≤ ∫₀^{y₀} min(1, C₂log N/y)dy = C₂ log N(1 + √log N) ≤ 2C₂ log^{3/2}N for N ≥ 3 (log 3 > 1). **VALID.**

**Lemma 7.5.** The number of integers in an open interval of length ℓ lies in (ℓ − 1, ℓ + 1), so J ∈ (ℓ − 2, ℓ) with
ℓ = λ(b_Γ − a_Γ) ≥ 5, hence J ≥ 4. Substituting m = m₀ + j: β_Γ(τ) = e(m₀τ)Σ_{j ≤ J}({α_Γ j + θ_Γ} − ½)e(jτ), which is the
formula; the norm difference is ≤ ½‖D_J‖₁. (i), (ii), (iii) from Lemma 7.4(i), (iv), (iii) with N = J, using log J = log λ + O_W(1)
and e^{−√log J} ≤ C_W e^{−√log λ} (√x − √(x − c) ≤ c/√x). **VALID.**

**Lemma 7.6 (shear).** Second identity: translation invariance in t for each s. First: put u = t + α″s, δ = α′ − α″; the inner
integral is ∫_{−1/2}^{1/2}1_E(u + δs)ds = |δ|^{−1}∫_{I}1_E over an interval I of length |δ|, which is ≤ ⌈|δ|⌉|E|/|δ| ≤ (1 + 1/|δ|)|E|.
**VALID.**

**Lemma 7.7 (no interaction).** Upper bound: triangle inequality. Lower bound: A_i = {(t,s): t + α_i s ∈ E_i},
A′_i = A_i ∖ ∪_{j≠i}A_j (disjoint). ∬|H| ≥ Σ_i∬_{A′_i}(|G_i| − Σ_{j≠i}|G_j|), G_i(t,s) = g_i(t + α_i s);
∬_{A′_i}|G_i| ≥ ∫_{E_i}|g_i| − Σ_{j≠i}(1 + 1/|α_i − α_j|)|E_j|‖g_i‖₁ and ∬_{A′_i}|G_j| ≤ (1 + 1/|α_i − α_j|)|E_i|‖g_j‖₁ by
Lemma 7.6; relabelling, the two error sums coincide, which gives exactly the factor 2 of the statement. **VALID.**

**Corollary 7.8.** Theorem 6.7 with M_λ ≤ C_W log²λ from Lemma 7.5(i) (small λ trivial). **VALID** (given Theorem 6.7, which I
checked for general polygons, see Part 1).

**Theorem 7.9 / Theorem 1.6.** Corollary 7.8 + Lemma 6.5 give L_λ = (2s/π³)log²λ + ∬|Σ_Γ ε_Γ B_Γ| + O(log λ log log λ). Rational
sides: ∬|B_Γ| = ‖β_Γ‖₁ ≤ C log λ (Lemma 7.5(ii)), removed at cost O(log λ). Irrational sides have pairwise distinct slopes (no
parallel sides), so Lemma 7.7 with ω = ε_Γ, θ = λν_Γ, g = β_Γ, E = E_Γ (Lemma 7.5(iii)) gives
∬|Σ_irr| = Σ_irr‖β_Γ‖₁ + O(log^{3/2}λ) + O(e^{−√log λ}log²λ) = Σ_irr‖β_Γ‖₁ + O(log^{3/2}λ). For the second part,
‖β_Γ‖₁ = ‖f_{α_Γ,θ_Γ(λ),J(λ)}‖₁ + O(log λ), and Theorem 7.3 — uniform in θ, which is essential because θ_Γ moves with λ — with
Lemma 5.1 gives (2/π³)log²J + o(log²J), and log J = log λ + O(1); bounded type: O(log λ log log λ). Theorem 1.6 follows.
**VALID.**

## Part 2(c). Own derivation of Remark 7.10

(The remark contains its own short argument; I derived it independently.) By Theorem 7.9 and the second part of it for the other
irrational sides, L_λ/log²λ = (2/π³)(s + s′ − 1) + ‖β_{Γ₁}‖₁/log²λ + o(1). J(λ) = #(Z ∩ (λa, λb)) − 1 satisfies
λ(b − a) − 2 ≤ J ≤ λ(b − a); at each λ at most one integer crosses each endpoint, so J changes by at most 2 at a time and every
integer interval [T, T + 2] (T large) is hit. For n in the subsequence with n large, a_{n+1} ≥ q_n^ε gives q_{n+1} > q_n^{1+ε}
> q_n^{1+ε/2} + 2 and q_{n+1} > q_n + 2. Choose λ_n with J ∈ [q_n, q_n + 2] and λ′_n with J ∈ [q_n^{1+ε/2}, q_n^{1+ε/2} + 2]; both lie
in [q_n, q_{n+1}). Theorem 7.3 (uniform in θ) and log A_n = o(log q_n) give ‖f‖₁/log²J → 2/π³ along λ_n and
→ (2/π³)(1 − (ε/(2 + ε))²) along λ′_n, since log(J/q_n)/log J → (ε/2)/(1 + ε/2). With log J = log λ + O(1), the two limits of
L_λ/log²λ differ. (The exponent 1 + ε/2 rather than 1 + ε leaves room for the +2.) **VALID.**
