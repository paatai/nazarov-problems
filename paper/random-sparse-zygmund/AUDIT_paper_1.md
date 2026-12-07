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

### II.3 Theorem 1.8(b), k ≥ 2 (lines 429–446): **VALID**
Same mechanism as my I.3 (clusters of size ≤ s_j from a first-moment count over D-segments, tail sums from Lemma 5.1, Lemma 2.4(b),
Lemma 2.1). Differences: the paper takes a *fixed* G = ⌈16s₀k/(πc)⌉ (so Lemma 6.1 only needs (s_jG)^{s_j}n^{j−(s_j+1)(1−p)} → 0 for
fixed G), and ε = (1−p)/2 in Lemma 5.1. Checked line by line:
* Lemma 6.1: smallest point (n), D (n^{j−1}; D ≥ n gives ≤ 1 point), other s_j points among s_j(G−1) positions,
  C(s_j(G−1), s_j) ≤ (s_jG)^{s_j}; probability δ^{s_j+1} ≤ n^{−(s_j+1)(1−p)}; exponent < 0 since s_j + 1 > j/(1−p). Correct.
* Lemma 2.4(a) applies with window length s_j(G−1)+1 and s = s_j (equality s_j(G−1) = W−1). Correct.
* 2s₀k/(πG) ≤ c/8 by the choice of G; (2s₀k/(πW₀))(1+log n) ≤ c/4 for large n (W₀ ≥ n^{(1−p)/2}/2); so kσ/π ≤ 3c/8 and
  Lemma 2.4(b) gives ≥ (5/8)c ≥ c/2. Correct. Nothing in the argument uses k = 1, so **the k ≥ 2 case is proved**.
* The event does not depend on m (only through G on k and c = c_{s_j}(m)); statement "for fixed j, k, m, w.h.p." matches.
* "In particular": s_j = ℓ_j iff j/(1−p) ∉ ℤ; lower bound from (a) since 𝒮_j(1) ⊂ 𝒮_j(k). Correct.

### II.4 Theorem 1.9(b), all D ∈ ℕ (lines 502–507): **VALID**
Identical to my I.4 (ε'-net of finite unions of arcs, Theorem 1.8(b) with j = 2 for all D, Hölder (7.1) with ψ = χ_H,
H = (E''_i ∖ E)^{(D)}, μ(H) = μ(E''_i ∖ E) ≤ ε', then η → 0 because the final bound does not depend on η). Checked: ε' = min{m₀/2,
(c/(4C²))^r} gives C²ε'^{1/r} ≤ c/4; "we may assume every E''_i is used" gives μ(E''_i) ≥ m₀/2 so Theorem 1.8(b) applies with
m = m₀/2; ∫_{E^{(D)}} ≥ ∫_{E''^{(D)}_i} − ∫_H; probability ≥ 1 − 2η for n ≥ n(η). The uniformity in D is exactly that of
Theorem 1.8(b) (j = 2), which is item 3. Correct.

### II.1 Theorem 1.10 with Lemmas 8.1–8.3 and (8.1) (lines 512–592): **VALID**
The paper's route differs from mine only in the treatment of the cross-window terms: it averages over **all** windows I_b
(identity (8.3), which I verified: ν, ν' with |ν−ν'| < W lie in exactly W − |ν−ν'| windows) and bounds the remainder matrix
Y = ((|ν'−ν|/W)φ̂(ν'−ν)) by a Schur test using the counts of Ω^b. Line-by-line:
* Lemma 8.1: w(ν) = min{|ν|/(L+1),1}² is the squared multiplier of χ_F − σ_Lχ_F; averaging 2(1−cos2πνh)|χ̂_F|² ≤ 2k|h| over
  [−H,H] gives Σ2(1−sinc(2πνH))|χ̂_F(ν)|² ≤ kH (mean of 2k|h| is kH); 1 − sinc x ≥ min{x²,1}/12 (three cases correct:
  alternating series on |x| ≤ 1 gives ≥ 19x²/120; sin 1 = 0.841 < 11/12; |sinc| ≤ 1/π beyond π); 12·kH/2 = 6kH = 3k/(π(L+1)).
  Correct (my own constant 0.6 is better but irrelevant).
* Lemma 8.2: correct (= my (L⁴)).
* Lemma 8.3, Ω^Z: reduction to y ∈ [n], D ≤ n−1 (smallest point; monotonicity of R and counts) correct; t disjoint pairs from
  N(r) ≥ 2t (path-graph argument of §1.2); count n²·W·W^t/t!, probability δ^{2t}; Wδ² ≤ n^{−ε}; n^{4−2p−ε−tε} ≤ n^{−2p−ε} ≤ n^{−1}.
  Correct. Ω^b: X hypergeometric (N draws without replacement, J' ≤ J marked); [Ho, Thm 4] (E f(sum without replacement) ≤
  E f(sum with replacement) for continuous convex f, here f = e^{θx}, population values in {0,1}) gives E e^{θX} ≤ E e^{θY},
  Y ~ Bin(N, J'/n); Chernoff P(X ≥ u) ≤ (eμ_Y/u)^u (μ_Y = 0 trivial); u = 6δJ + 5log₂n ≥ 6μ_Y gives (e/6)^u ≤ 2^{−u} ≤ n^{−5};
  J > n trivial (6δJ > 6N ≥ N); ≤ n³ triples. Correct. Hypotheses of [Ho, Thm 4] hold (finite population, sample size N ≤ n).
* (8.1): the two conditions defining κ'_η are monotone in k, so the defining set is an initial segment and every
  k ≤ κ'_η satisfies both. Γ ≥ (3/π)·8^r > 1 so L = ⌈kΓ⌉ ≥ 1. C = C_q(η/2) = 4K(q)/η.
* Proof: ‖ψ‖² ≤ 3k/(π(L+1)) < 3/(πΓ); error term C²(3/(πΓ))^{1/r} ≤ c_*/8 since Γ ≥ (3/π)(8C²/c_*)^r; window term: Nazarov
  (ε = 1, R(spec g_b) = ρ ∈ [1,R₀], μ(F) ≥ m, B ≥ 0) or a single point (c_* ≤ m); (1+R₀)^{1/2}‖ψ‖ ≤ c_*/2 since
  Γ ≥ (3/π)·4(1+R₀)/c_*²; Σ_b‖g_b‖² = W‖g‖²; Y Hermitian (φ real), |Y_{ν'ν}| ≤ k/(πW) for 0 < |ν'−ν| ≤ L, row count
  ≤ 2(6δL + 5log₂n) by (ii); total ≥ (1/2 − 1/8 − 1/8)c_* = c_*/4. All correct.
* Lower bound for κ'_η: a² Γ = πc_*/384; δk²Γ/W ≤ 2a²Γ (using W ≥ n^{2(1−p)−ε}/2, δ ≤ n^{p−1}, k ≤ an^{(3(1−p)−ε)/2});
  k/W ≤ 2an^{−(1−p−ε)/2}; both conditions hold for n ≥ n₁. Correct. (Tiny implicit point: the last inequality
  ⌊an^{…}⌋ ≥ a_η n^{…} = (a/2)n^{…} needs an^{…} ≥ 1, which is part of "n ≥ n₁(m,η)"; harmless.)
* Use of cited results: [Na1, Thm 3.6] with ε = 1 applied to finite sets with R ≤ 2t−1 (hypothesis R < ∞ holds; B(1,ρ) is
  used for each ρ separately, so no monotonicity in R is needed); Bourgain/Talagrand only through Lemma 7.3; [Ho, Thm 4] as
  above. Probability: P ≥ 1 − η/2 − n^{−1} − n^{−2} ≥ 1 − η for n ≥ n₀. Statement and proof match.

**Observation (optional, see O1).** The Schur bound for Y is what limits the range to n^{(3(1−p)−ε)/2} (the paper says so in §9.3
(4)). It can be replaced by the count-free bound ‖Y‖ ≤ 2L/W (for 2L ≤ W): for a shift u ∈ {0,…,W−1} let cross_u be the
off-diagonal part of ∫φ|g|² for the partition into the blocks u + iW + [0, W−1]; then ⟨Yc,c⟩ = W^{−1}Σ_u cross_u (this is (8.3)
summed by residue of b mod W); only adjacent blocks interact (W > L), and only through the last L frequencies of one block and
the first L of the next, so |cross_u| ≤ Σ_i 2‖b_i‖‖a_{i+1}‖ ≤ ‖g|_{Z_u}‖² (0 ≤ φ ≤ 1), where Z_u is the set of integers within L
of a cut; each integer lies in Z_u for exactly 2L of the W shifts, so |⟨Yc,c⟩| ≤ (2L/W)‖c‖². Numerically
(`code_audit1/ynorm_check.py`, evidence only) ‖Y‖/(2L/W) ≤ 0.093 in all cases tried, independent of k, while the paper's Schur
bound grows linearly in k. With this bound, the condition 2⌈kΓ⌉/W ≤ c_*/8 replaces the second condition of (8.1); Ω^b and
[Ho] are no longer needed, and κ'_η ≳ (c_*/(32Γ)) n^{2(1−p)−ε}, which is the n^{2(1−p)} barrier of §9.3(4). This is a possible
strengthening only; the paper's statement is correct as written.
