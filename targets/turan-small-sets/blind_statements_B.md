# Blind reconstruction B — statements only (target turan-small-sets, problem N234, second pass)

Allowed reading: the final paper `paper/turan-small-sets/main.tex` (22 pp.; Problem Q, the class E_n of exponential sums, Λ(P) (spread), n(P),
and its verified tools, which you may cite within their exact hypotheses: Lemma NT (Nazarov's Turán lemma), Theorem A, Lemma F (factorisation),
Corollary K, Lemma W (for polynomials), Lemma PP, Lemma `hilbert`, Lemma `onecluster`, Proposition P10, Theorems C, D), `NOTE.md` §§1–3, and
published literature (Jensen's formula, Harnack's inequality, Bernstein–Walsh, complex Gaussians). Forbidden: `constructor_A.md`,
`constructor_B.md`, `code_A/`, `code_B/`, every audit file, the blind files of earlier passes, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Lemma G).** Let u = (u_j)_{j<m} be i.i.d. standard complex Gaussians, X = Σ a_j ū_j, Y = Σ b_j ū_j. If ‖b‖ ≥ K‖a‖ with K > 0, then
P(|Y| ≥ (K/10)|X|) ≥ 0.98.

**R2 (Theorem VW, vector Lemma W).** Let h = (h_0, …, h_{m−1}) ≢ 0 with each h_j ∈ E_s having all frequencies in [0, Λ] (no relation between the
frequency sets of different h_j; m arbitrary). For K > 0 and 0 < θ ≤ 1/4 put T = θ/K and W_i = [iT, (i+1)T], 0 ≤ i < ⌊1/T⌋; call W_i irregular if
‖h′(τ)‖ > K‖h(τ)‖ for some τ ∈ W_i. Then the number of irregular periods is at most C_V(s + Λ + 1)/θ with C_V absolute (independent of m, K, θ).

**R3 (Theorem P, progressions of clusters).** Let P(t) = Σ_{j<m} e^{ijDt} h_j(t), D > 0, h_j ∈ E_s with frequencies in [0, Λ], n = n(P) ≥ 2,
m − 1 ≤ κ′(n − 1), E ⊂ I = [0, 1] measurable with |E| ≤ x. Let D_1 = 128πC_V(s + Λ + 1). (a) If D ≥ D_1 and u_1 = max{√(8x), ((16πκ′ + 1/8)x)^{1/3}} ≤ ½,
then sup_I|P| ≤ √8 · m · (2A_N)^{s−1} e^{7.2u_1(n−1)} sup_{I∖E}|P| (A_N the constant of Lemma NT). (b) If D < D_1, Theorem A applies with
spread ≤ (m − 1)D_1 + Λ.

**R4 (Corollary Q-prog).** Problem Q holds for dense progressions of clusters (Λ = κs, n ≥ c_d·ms) with s ≤ φ(n) = o(n), for every D > 0, with
B(x) = O(x^{1/3}) and ε_n = log(√8 n/c_d) + φ(n) log(2A_N). In particular it holds in the paper's open configuration s ≍ m ≍ √n for every D > 0,
covering the window s/x ≪ D ≪ e^{Cs} of §`sec:open`.

**R5 (Theorem G and Corollary G, groups at arbitrary positions).** Let P = Σ_{g=1}^k e^{iω_g t} h_g(t), h_g ≢ 0 in E_s with frequencies in [0, w],
ω_{g+1} − ω_g ≥ γ, n = n(P) ≥ 2, Λ(P) ≤ κ″(n − 1)γ. If γ ≥ γ_1 = 3840πC_V(s + w + 1) and u_3 = max{√(8x), (120πκ″x)^{1/3}} ≤ ½, then
sup_I|P| ≤ 2.6 n (2A_N)^{s−1} e^{7.2u_3(n−1)} sup_{I∖E}|P|; hence Problem Q holds on such classes with s = o(n) (including the paper's "cluster
centres at arbitrary positions with comparable gaps").

Levels: Level 1 = R1, R2 for a common frequency set (∪_j of the frequency sets has at most s elements), R3, R4; Level 2 = R1–R5 in full
(R2 for arbitrary frequency sets). Exact constants are not required; absolute constants of the same form suffice.
