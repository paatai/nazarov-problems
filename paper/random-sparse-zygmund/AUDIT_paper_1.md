# Paper audit 1 — paper/random-sparse-zygmund

Referee 1 of 2. Audited version: `main.tex` md5 dd0aff8aa49100e1576c927e55e6ede6, `main.pdf` md5 833c457e98e5a2fceef65ac7f7ee3800
(17 pp.). Started 2026-12-07 08:24 UTC. Scratch work in `/tmp/audit1/` and `code_audit1/`.

Order of work, as required: I read `targets/ROLES.md`, `STATUS.md`, `NOTE.md`, `AUDIT.md`, the statements of §1 and the verified
preliminaries §§2–5 (Lemmas 2.1–2.6, the proofs of Theorems 1.3, 1.4, Proposition 1.5, Lemma 5.1, Theorem 1.6, Corollary 1.7). I then
wrote Part I below (independent derivations of items 1, 3, 4 of `STATUS.md`) **before** opening §§6–8 of `main.tex`. Part II compares
with the paper's proofs; Part III is the line-by-line check of the rest; Part IV citations; Part V build and metadata; Part VI verdict.

---------------------------------------------------------------------------------------------------------------------------------

## Part I. Independent derivations (written before reading §§6–8)

Notation as in the paper: δ = N/n ≤ n^{p−1}; π_t ≤ δ^t (Lemma 2.5); Λ'_ρ the classes of A_n mod D (Lemma 2.1); P(D,y,J) a
D-segment of J terms; Lemma 2.4 = cluster lemma ((a) windows ⟹ clusters, (b) cluster + Schur bound, (c) tail sum).

### I.3 Theorem 1.8(b) for k ≥ 2 (item 3)

Claim. Fix j ∈ {1,2}, k ∈ ℕ, m ∈ (0,1]. W.h.p., C(E, A_n) ≤ 2/c_{s_j}(m) for all E ∈ 𝒮_j(k) with μ(E) ≥ m, s_j = ⌊j/(1−p)⌋.

Derivation. Since s_j + 1 > j/(1−p), the number β_j := (1−p)(s_j+1) − j is > 0. Put θ_j = β_j/(2s_j), G_n = ⌊n^{θ_j}⌋ + 1 and
L_n = s_j(G_n − 1) + 1.

*Event Z_j (clusters of size ≤ s_j).* Let Z_j be the event that no D-segment of L_n terms contains s_j + 1 points of A_n, with D = 1
only if j = 1 and all D ∈ ℕ if j = 2. A violating configuration is fixed by its smallest point (≤ n choices), D (≤ n − 1 choices,
only for j = 2; for D ≥ n a D-segment meets [n] in ≤ 1 point) and s_j further points among L_n − 1 positions, so by Lemma 2.5(i)
P(Z_j^c) ≤ n^j L_n^{s_j} δ^{s_j+1} ≤ (s_j G_n)^{s_j} n^{j−(1−p)(s_j+1)} ≤ (2s_j)^{s_j} n^{−β_j/2} → 0.
On Z_j: for every class Λ' of A_n mod D (D = 1 if j = 1), every window of length L_n contains ≤ s_j points of Λ' (Lemma 2.1), so by
Lemma 2.4(a) (with s = s_j, W = L_n, s_j(G_n − 1) ≤ L_n − 1) every G_n-cluster of Λ' has ≤ s_j points.

*Tail sums.* Fix any ε ∈ (0, 1−p) and take the event Ω_n of Lemma 5.1 (P(Ω_n^c) ≤ n^{1+p−sε} → 0, s = ⌊(1+p)/ε⌋+1,
W = ⌊n^{1−p−ε}⌋). On Ω_n every window of length W has ≤ s points of every class Λ', and diam Λ' ≤ n − 1, so Lemma 2.4(c) gives
Σ_{ν'∈Λ', |ν'−ν| ≥ G_n} |ν'−ν|^{−1} ≤ σ_n := 2s/G_n + 2s(1 + log n)/W → 0.

*Conclusion.* Let n_1(j,k,m) be such that kσ_n/π ≤ c_{s_j}(m)/2 for n ≥ n_1. On Ω_n ∩ Z_j, for n ≥ n_1, Lemma 2.4(b) (cluster size
s_j, tail σ_n) gives ∫_F|g|² ≥ (c_{s_j}(m) − kσ_n/π)‖g‖² ≥ ½c_{s_j}(m)‖g‖² for every class Λ', every g ∈ L²_{Λ'} and every F ∈ 𝒜_k with
μ(F) ≥ m; Lemma 2.1 turns this into C(F^{(D)}, A_n) ≤ 2/c_{s_j}(m) for all D (j = 2), resp. C(F, A_n) ≤ 2/c_{s_1}(m) (j = 1, no
classes needed). P(Ω_n ∩ Z_j) → 1. ∎

Remarks. (i) The event Ω_n ∩ Z_j does not depend on k or m; only the threshold n_1 does. (ii) Nothing changes for k = 1: the k ≥ 2
case is the same argument, the only k-dependence being kσ_n/π (Schur test with |χ̂_F(r)| ≤ k/(π|r|), Lemma 2.2). (iii) For
j/(1−p) ∉ ℤ, s_j = ℓ_j, so 2/c_{s_j}(m) = 4·28^{2ℓ_j−2}m^{−(2ℓ_j−1)}, matching the "In particular" display (lower bound from
Theorem 1.8(a), whose sets lie in 𝒮_j(1) ⊂ 𝒮_j(k)). **Verdict of my derivation: the statement is true.**

### I.4 Theorem 1.9(b), uniformly over all dilates D ∈ ℕ (item 4)

Claim. 𝓔 totally bounded for d(E,E') = μ(E△E'), m₀ = inf_𝓔 μ > 0. W.h.p., C(E^{(D)}, A_n) ≤ 4/c_{s₂}(m₀/2) for all E ∈ 𝓔, D ∈ ℕ.

Derivation. Put c = c_{s₂}(m₀/2), fix q ∈ (2, 2/p), r = q/(q−2). Fix η ∈ (0,1) and let
θ = min{m₀/2, (c/(4C_q(η)²))^r}, C_q(η) = 2K(q)/η as in Theorem 1.9(a).
(1) Total boundedness gives E_1,…,E_M with every E ∈ 𝓔 at distance < θ/2 from some E_i; regularity of Lebesgue measure gives
finite unions of arcs F_i with μ(E_i△F_i) < θ/2. Let k = max_i (number of arcs of F_i). Then every E ∈ 𝓔 has an i with
μ(E△F_i) < θ, hence μ(F_i) ≥ m₀ − θ ≥ m₀/2.
(2) Since x ↦ Dx preserves μ and preimages commute with set operations, (E△F_i)^{(D)} = E^{(D)}△F_i^{(D)} has measure μ(E△F_i) < θ
for **every** D.
(3) Let Ω' be the event of Theorem 1.8(b) (item 3) for j = 2, this k and m = m₀/2, and Ω'' = {Λ_q(A_n) ≤ C_q(η)} (Theorem 1.9(a);
P(Ω'') ≥ 1 − η for n ≥ n₀(η)). On Ω' ∩ Ω'', for f ∈ L²_{A_n}, E ∈ 𝓔, D ∈ ℕ and the corresponding i, Hölder gives
∫_{E^{(D)}}|f|² ≥ ∫_{F_i^{(D)}}|f|² − ∫_{(F_i∖E)^{(D)}}|f|² ≥ (c/2)‖f‖² − ‖f‖_q² θ^{1/r} ≥ (c/2 − C_q(η)²θ^{1/r})‖f‖² ≥ (c/4)‖f‖².
(4) The target event T_n = {C(E^{(D)},A_n) ≤ 4/c ∀E ∈ 𝓔, D ∈ ℕ} does not depend on η and contains Ω'∩Ω''. Hence
liminf_n P(T_n) ≥ 1 − η for every η, i.e. P(T_n) → 1. The case 𝓔 = {E} gives the "in particular". ∎

Remarks. (i) The uniformity in D costs nothing beyond item 3 for j = 2 with k ≥ 2 arcs: steps (2) and the Λ(q) bound are
D-independent. (ii) This is where Theorem 1.8(b) for k ≥ 2 is needed (item 4 depends on item 3). (iii) The exponent s₂ (rather than
s₁) is forced by uniformity over D; for D = 1 alone the same argument gives 4/c_{s₁}(m₀/2). **Verdict of my derivation: true.**

### I.1 Theorem 1.10 with Lemmas 8.1–8.3 (item 1)

Claim. 0 < ε ≤ (1−p)/2, 2 < q < 2/p, t = ⌈4/ε⌉, c_*(m) = min({m} ∪ {exp(−B(1,ρ)m^{−3}) : 1 ≤ ρ ≤ 2t−1}). For every η there are n₀,
κ'_η, a_η > 0 with: for n ≥ n₀, with probability ≥ 1 − η, C(F^{(D)},A_n) ≤ 4/c_*(m) for all m, D and F ∈ 𝒜_k, μ(F) ≥ m,
k ≤ κ'_η(m,n); and κ'_η(m,n) ≥ a_η(m) n^{(3(1−p)−ε)/2} for n ≥ n₁(m,η).

Ingredients (my own proofs of the three lemmas, statements as listed in `STATUS.md`).
* (L⁴) If R(Λ) ≤ ρ and g ∈ L²_Λ, then ‖g‖₄⁴ = Σ_r |a_r|², a_r = Σ_{λ−λ'=r} c_λ c̄_{λ'}, a_0 = ‖g‖², and by Cauchy–Schwarz
  Σ_{r≠0}|a_r|² ≤ Σ_{r≠0} N_Λ(r) Σ_{λ−λ'=r}|c_λ|²|c_{λ'}|² ≤ ρ‖g‖⁴; so ‖g‖₄⁴ ≤ (1+ρ)‖g‖⁴.
* (Fejér tail) Q_L = χ_F − σ_Lχ_F has Fourier coefficients min(1,|r|/(L+1)) χ̂_F(r) and −1 ≤ Q_L ≤ 1 (Fejér kernel ≥ 0). With
  Σ_r |χ̂_F(r)|²·4sin²(πrh) = μ(F△(F+h)) ≤ 2k|h| (Lemma 2.2) averaged over h ∈ [0, 1/(L+1)], and
  (1/H)∫_0^H 4 sin²(πrh)dh = 2 − sin(2πrH)/(πrH) ≥ (2 − 1/π) min(1, (rH)²) (H = 1/(L+1); for rH ≥ 1 since |sin| ≤ 1, for
  rH ≤ 1 the ratio is ≥ 2; numerically the minimum of the ratio is 1.743), I get ‖Q_L‖₂² ≤ kH/(2 − 1/π) ≤ 0.6·k/(L+1), i.e. a
  bound c₀k/(L+1) with c₀ = 0.6 < 3/π (so the paper's constant 3/π is plausible; I check its computation in Part II). Since
  |Q_L| ≤ 1 and r > 2: ‖Q_L‖_r ≤ ‖Q_L‖₂^{2/r}.
* (Event Ω^Z) W_Z = ⌊n^{2(1−p)−ε}⌋. If R(A_n ∩ P(D,y,W_Z)) ≥ 2t, the path-graph argument of §1.2 gives t disjoint pairs
  {b_i, b_i + r'D} ⊂ A_n with 1 ≤ r' < W_Z, all b_i in one D-segment of W_Z terms. Count: b_1 (n), D (n), r' (W_Z),
  b_2,…,b_t (each among ≤ 2W_Z positions): P ≤ 2^{t−1} n² W_Z^t δ^{2t} ≤ 2^{t−1} n^{2−tε} ≤ 2^{t−1}n^{−2} (tε ≥ 4). So w.h.p. R ≤ 2t−1
  on every D-segment of W_Z terms, for all D.
* (Bourgain) Ω'' = {Λ_q(A_n) ≤ C_q(η')}, P ≥ 1 − η' for n ≥ n₀(η'); and Λ_q(Λ'_ρ) ≤ Λ_q(A_n) because f(x) = e_ρ(x)g(Dx).
* (Nazarov, [Na1, Thm 3.6] with ε = 1) If R(Λ) = ρ ∈ [1, 2t−1] and μ(F) ≥ m: ∫_F|g|² ≥ exp(−B(1,ρ)m^{−3})‖g‖²; if #Λ ≤ 1:
  ∫_F|g|² ≥ m‖g‖². So ∫_F|g|² ≥ c_*(m)‖g‖² for g ∈ L²_Λ, Λ = Λ'_ρ ∩ (window of length W_Z), on Ω^Z. (No monotonicity of B in R
  is needed because c_* takes the minimum over all ρ ≤ 2t−1.)

Derivation (my route: blocks with a g-dependent shift). Reduce by Lemma 2.1 to F and a class Λ', g ∈ L²_{Λ'}. Let L ∈ ℕ with
W_Z ≥ 2L, and for u ∈ {0,…,W_Z−1} partition ℤ into windows I_i(u) = [u + iW_Z, u + (i+1)W_Z − 1]; g = Σ g_i. Write
P_L = σ_Lχ_F (0 ≤ P_L ≤ 1, spectrum in [−L, L]). Then
∫_F|g|² = Σ_i ∫χ_F|g_i|² − Σ_i ∫Q_L|g_i|² + Σ_{i≠i'}⟨P_Lg_i, g_{i'}⟩ + ∫Q_L|g|².
Diagonal: ≥ c_*(m)‖g‖² (Nazarov on each block). Second term: ≤ √(2t)‖Q_L‖₂‖g‖² by (L⁴). Fourth: ≤ ‖Q_L‖_r‖g‖_q² ≤
C_q(η')²‖Q_L‖₂^{2/r}‖g‖² (Hölder, Bourgain). Third: ⟨P_Lg_i,g_{i'}⟩ = 0 for |i−i'| ≥ 2 (spectral gap > W_Z > L); for i' = i+1 only
the last L frequencies of I_i and the first L of I_{i+1} interact, so |Σ| ≤ Σ_i 2‖b_i‖‖a_{i+1}‖ ≤ ‖g|_{Z_u}‖², Z_u = set of
integers within the L positions on either side of a cut; each integer lies in Z_u for exactly 2L of the W_Z shifts, so some u has
‖g|_{Z_u}‖² ≤ (2L/W_Z)‖g‖². Hence
∫_F|g|² ≥ (c_*(m) − √(2t)‖Q_L‖₂ − C_q(η')²‖Q_L‖₂^{2/r} − 2L/W_Z)‖g‖².
With ‖Q_L‖₂² ≤ c₀k/(L+1), choose L + 1 = ⌈c₀k Γ⌉, Γ = max{(4√(2t)/c_*)², (4C_q(η')²/c_*)^r}; then the two Q-terms are each ≤ c_*/4,
and the last is ≤ c_*/4 as soon as k ≤ κ'(m,n) := c_* W_Z/(8c₀Γ) − 1. This gives C(F^{(D)},A_n) ≤ 4/c_*(m) on Ω^Z ∩ Ω'' with
P ≥ 1 − η' − 2^{t−1}n^{−2} ≥ 1 − η, and κ' ≍ a(m,η) n^{2(1−p)−ε}.

**Verdict of my derivation: the statement is true (modulo the exact hypotheses of [Na1, Thm 3.6] and of Bourgain/Talagrand, checked
in Part IV), and my route even gives the larger range k ≲ a(m,η)n^{2(1−p)−ε}** (≥ the paper's n^{(3(1−p)−ε)/2} since ε < 1−p),
without any upper count of points in segments (no Hoeffding). This is only an observation (a stronger statement would also be
true); it does not affect validity. I compare with the paper's route in Part II.

---------------------------------------------------------------------------------------------------------------------------------

## Part II. Comparison with the paper's proofs (items 1, 3, 4)

(in progress)
