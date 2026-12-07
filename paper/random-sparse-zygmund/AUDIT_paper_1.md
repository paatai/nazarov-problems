# Paper audit 1 — paper/random-sparse-zygmund

Referee 1 of 2. Audited version: `main.tex` md5 dd0aff8aa49100e1576c927e55e6ede6, `main.pdf` md5 833c457e98e5a2fceef65ac7f7ee3800
(17 pp.). Started 2026-12-07 08:24 UTC, finished 08:54 UTC (VM clock). Scratch work in `/tmp/audit1/` and `code_audit1/`.
**Verdict: PASS WITH MINOR REVISIONS** (required changes R1–R3 in Part VI; items 1, 3, 4: VALID).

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

---------------------------------------------------------------------------------------------------------------------------------

## Part III. Line-by-line check of the remaining proofs and constants

"✓" means that I redid the step and found no error. Items 2 and 5–8 of `STATUS.md` (derived independently by the other referee)
are included as line-by-line checks.

### III.1 Section 1 (lines 49–226)
* Normalization (l.64): ∫_E|P|²dt = 2π∫_{E'}|f|²dμ and ∫_I|P|² = 2π‖f‖², so F is replaced by m ↦ F(2πm) ✓.
* Remark 1.2 (l.81–89): (b) the quotient is continuous on L²_A∖{0} because nonzero trigonometric polynomials have finitely many
  zeros, and polynomials with spectrum exactly A are dense ✓; (c) for n < n₀, N_n ≤ N_{n₀} and c_J(m) is nonincreasing in J, so
  Lemma 2.3 gives C(E,A_n) ≤ 1/c_{N_{n₀}}(μ(E)) surely ✓; (d) ✓ (Lemma 2.6).
* §1.2 (l.96–100): graph argument (degrees ≤ 2, components are paths, a path with e edges has ⌈e/2⌉ disjoint edges, so
  N_Λ(r) ≥ 2t gives t disjoint pairs) ✓; P ≤ n·C(n,t)·δ^{2t} ≤ n^{1−t(1−2p)}/t! ✓; R(A) ≥ N(N−1)/(2n−2) ✓; |D_n(x)| ≤ 1/|sin πx|
  ≤ 1/(2|x|), ∫_E|D_n|² ≤ 2∫_h^{1/2}(2x)^{−2}dx ≤ 1/(2h), C(E,[n]) ≥ 2nh ✓.
* Definitions (l.109–121): T ∈ 𝒜₂ ✓; μ(F^{(D)}) = μ(F) ✓; ℓ₁ ≥ 2, ℓ₂ ≥ 4 because 1/(1−p) > 2 ✓; s_j = ℓ_j iff j/(1−p) ∉ ℤ ✓;
  2/c_J(m) = 4·28^{2J−2}m^{−(2J−1)} ✓.
* The comments after the theorems (l.189, l.201, l.217) are accurate; (3(1−p)−ε)/2 ≥ (5/4)(1−p) for ε ≤ (1−p)/2 ✓. §1.5
  (l.222–223) credits correctly (Part IV). The abstract and §11 are discussed under R1–R3 below.

### III.2 Section 2 (lines 228–336)
* Lemma 2.1: for ρ ≠ ρ', ∫e_j(x)H(Dx)dμ = (Σ_{i<D} e_j(i/D))∫_0^{1/D}… = 0 since j = ρ−ρ' ≢ 0 (mod D) ✓; then ∫_E|f|² = Σ_ρ∫_F|g_ρ|²
  and ‖f‖² = Σ_ρ‖g_ρ‖² ✓; |ν−ν'| ≤ (n−1)/D ✓.
* Lemma 2.2: |χ̂_{[a,b]}(r)| ≤ 1/(π|r|), μ(I△(I+h)) ≤ 2|h|, merging overlapping arcs ✓.
* Lemma 2.3 (Turán): Chebyshev gives μ(e) ≥ M/2; [Na1, Thm 1.4] with normalized μ gives Σ|a_j| ≤ (14/μ(e))^{J−1}sup_e|g|
  ≤ (28/M)^{J−1}((2/M)∫_E|g|²)^{1/2}; squaring gives c_J(M) ≥ c_J(m) ✓. Monotonicity in J and m ✓.
* Lemma 2.4: (a) ✓; (b) B is block diagonal over clusters, B ≥ c_s(m)I (Lemma 2.3 and monotonicity in J); Schur test on X with
  |χ̂_F(r)| ≤ k/(π|r|) gives ‖X‖ ≤ kσ/π ✓; (c) the points with λ'−λ ∈ [G+iW, G+(i+1)W−1] lie in one window, i ≤ n/W,
  Σ_{i≤n/W} 1/i ≤ 1 + log n ✓.
* Lemma 2.5: (i) product formula, factors nonincreasing ✓; (ii) ✓; (iii) (N−i)/(n−i) ≥ (N−t)/n ≥ N/(2n) for i < t ≤ N/2 ✓;
  (iv) N ≥ n^p − 1 ≥ n^p/2 when n^p ≥ 2 ✓.
* Lemma 2.6: the set defining N^♯(m) is finite because m_{n'} → 0; if μ(E) = m < m_n then n is in that set, so N_n ≤ N^♯(m) ✓.

### III.3 Sections 3–5 (lines 338–425)
* Theorem 1.3 (bathtub argument): u − c has ≤ 2n−2 zeros (e_{n−1}(u−c) is a polynomial of degree ≤ 2n−2 in z), so
  c ↦ μ{u ≤ c} is continuous and there is U = {u ≤ c} with μ(U) = m; ∫_E u − ∫_U u ≥ c(μ(E) − m) ≥ 0 ✓; ≤ n−1 components of
  positive length (distinct endpoints) ✓; Ψ is continuous, positive, minimized on the compact sphere ✓; for n ≥ 3, T ∈ 𝒜₂ ⊂
  𝒜_{n−1} ✓.
* Theorem 1.4: (a) n − (ℓ−1)d ≥ n/2 starting points for d ≤ n/(2(ℓ−1)), ≥ n/(4(ℓ−1)) such d (n ≥ 4ℓ), so
  n²/(8(ℓ−1)) ≤ #𝒫 ≤ n²/(ℓ−1) and c_ℓ = 2^{−ℓ}/(8(ℓ−1)) ✓; variance terms: disjoint pairs ≤ 0 (Lemma 2.5(ii)), one common
  point ≤ ℓ²n#𝒫 pairs with weight δ^{2ℓ−1}, 2..ℓ−1 common points ≤ ℓ⁴#𝒫 pairs with weight δ^{ℓ+1} ✓; P(X = 0) ≤
  C_ℓ(1/(n²δ^ℓ) + 1/N) ✓; runs: Var Y ≤ (2ℓ−1)EY, P(Y = 0) ≤ (2ℓ−1)2^{ℓ+1}/(nδ^ℓ) ✓. (b) first moments ✓. (c) ‖f‖² =
  C(2ℓ−2,ℓ−1), ∫_{−m/2}^{m/2}(2π|y|)^{2ℓ−2}dy = π^{2ℓ−2}m^{2ℓ−1}/(2ℓ−1), so the ratio is γ_ℓm^{2ℓ−1} ✓. (d) ℓ₂(1−p) < 2 ✓.
* Proposition 1.5 (item 2): f(mu) is the divided difference of t ↦ e^{2πitu} at the nodes t_j = mλ_j; Hermite–Genocchi (simplex
  of mass 1/(J−1)!) gives |f(mu)| ≤ π^{J−1}/(J−1)! for |u| ≤ ½ ✓; ‖f‖² ≥ |w₁|² ≥ (m(n−1))^{−2(J−1)} ✓. For n = ⌈1/m⌉: nm ≤ 2,
  J ≥ m^{−p} − 1, log(1/F) ≥ 2(J−1)log((J−1)/(2πe)) ≥ (2p − o(1))m^{−p}log(1/m) ✓ (x log(x/(2πe)) is increasing for x ≥ 2π).
  Converse: log(2/m) ≤ 2 log(28/m) for m ≤ 1, so log C ≤ 2N log(28/m) ≤ 2(K/m)^p log(28/m) ✓ (K ≥ 1 is not even needed).
  Remark after the proof (l.403) ✓.
* Lemma 5.1: smallest point, D ≤ n−1, C(W−1,s) ≤ W^s, exponent 2 + s(1−p−ε) − (1−p)(s+1) = 1+p−sε ✓.
* Theorem 1.6: s ≥ 4 because (1+p)/(1−p) > 3 for p > ½ ✓; n = 1 case ✓; G = ⌊(W−1)/s⌋+1 ≥ W/s ✓; σ_n ✓; kσ_n/π ≤ c_s(m)/2 ✓;
  lower bound for κ(m,n) for n ≥ 3 (log n > 1, W ≥ n^{1−p−ε}/2) ✓.
* Corollary 1.7: if k > κ(m,n) then n lies in the (finite) set defining N^♮_k(m) ✓; P(Ω_n) → 1 gives every level below one ✓.

### III.4 Sections 6–7 (lines 427–508)
* Lemma 6.1 and Theorem 1.8: see II.3. Theorem 1.8(a): ℓ_j(1−p) < j, Theorem 1.4(a),(c) on one event, uniform in m ✓.
* Theorem 7.1 is used only as stated (orthogonal real functions bounded by 1, selectors of mean M^{2/q−1}, Lorentz norm
  ‖·‖_{q,1} with ‖·‖_q ≤ ‖·‖_{q,1} by Minkowski's integral inequality ✓); hypotheses discussed in Part IV.
* Lemma 7.2: ∫φ_jφ_k = ½δ_{jk}, |φ_j| ≤ 1 ✓; ‖Φ‖_q^q = ½‖g_c‖_q^q + ½‖g_s‖_q^q ✓; ‖Σa_je_j‖_q ≤ 2·2^{1/q}‖Φ‖_q, another factor 2 for
  complex coefficients: 2^{2+1/q} ✓.
* Lemma 7.3: EΛ_q(S) ≤ K(q) ✓; the coupling (conditionally on #S = k, S is uniform; A uniform N-subset of S or of [n]) gives A
  distributed as A_n and Λ_q(A) ≤ Λ_q(S) on {#S ≥ N} ✓; Markov ✓; Chernoff P[#S < n^{2/q}/2] ≤ exp(−n^{2/q}/8) and N ≤ n^{2/q}/2
  for large n since p < 2/q ✓.
* Λ_q(Λ'_ρ) ≤ Λ_q(Λ) (l.492) ✓. Theorem 1.9(a): r > 2 since q < 4; (7.1) is Hölder with exponents r and q/2 ✓. 1.9(b): see II.4.

### III.5 Section 9 (lines 594–667): items 5–8 of `STATUS.md`
* Definition 9.1 and the minimax remark (l.606) ✓ (if the spectral projection had rank > N, its range would meet V^⊥).
* Proposition 9.2 (item 5): (N1) with μ_* = 1 − (2C²)^{−r}, K_* = 2 from Theorem 1.9(a) ✓; the common part of the two events has
  probability ≥ β − (β−α) = α ✓; N' = N_n, K' = 1, V = L²_{A_n} below m_n ✓; the displayed bound is that of [ZU, Prop. 3.4]
  (I compared it with the source: n = max{1, N(m/2), ⌈1/(2(1−μ_*))⌉}, 𝒲 = (4A'''n⁵/m²)^{2n}(1+(n+1)K(m/2)),
  C ≤ K_*𝒲^{⌈4n/m⌉}) ✓; for m ≥ 2m_n only N(m/2), K(m/2) enter, so Φ depends on m only ✓; Φ ≥ 2 ≥ 1 ✓; Lemma 2.6 with
  min{2m_n,1} ✓. (b) ✓. Remark 9.3 ✓.
* Proposition 9.4 and Corollary 9.5 (item 6): μ(F^{(D)}) ≥ m − θ_C(m) ≥ m/2, Theorem 1.6 with m/2, (7.1) with
  ψ = χ_{F^{(D)}∖E} and θ_C(m)^{1/r}C² ≤ c_s(m/2)/4 ✓. Corollary 9.5: K̃ = max{K, 4/c_s(x/2)} ≥ 1; for unstructured E' the
  eigenvalues below 1/K̃ are among those below 1/K, for the others T ≥ K̃^{−1}I ✓; probability ≥ β − η − n^{1+p−sε} ✓;
  C = C_q(η) = 2K(q)/η ≥ 1 because K(q) ≥ 1 (indeed Λ_q ≥ 1) ✓.
* Remark 9.6 (item 7): a subset S of measure m of {|f| < η(m)‖f‖} would give F(m)‖f‖² ≤ ∫_S|f|² ≤ ½F(m)‖f‖² ✓; conversely
  |f| ≥ η(m/2)‖f‖ on a subset of E of measure > m/2 ✓. (Notation: η is also the confidence parameter elsewhere; see O4.)
* §9.3 (item 8): (1) ‖Q_E‖²_HS = Σ_{r≠0}N_Λ(r)|χ̂_E(r)|² ≤ Rμ(1−μ), at most ‖Q_E‖²_HS/(μ/2)² ≤ 4R/μ eigenvalues of T_E below μ/2
  ✓; (2) P(A_n ∩ I = ∅) ≤ (1−J/n)^N ≤ e^{−δJ}, δJ ≥ n^ε/2, union over ≤ n windows ✓, σ ≥ 1/d ≥ 1/J ✓; (3) Re D_A ≥ N cos(π/5)
  on |x| ≤ 1/(10n), Λ_q(A) ≥ cos(π/5)5^{−1/q}N^{1/2}n^{−1/q} ✓, r > 1/(1−p) ⟺ q < 2/p ✓; (4) and (5) are labelled heuristic
  (l.656) ✓. Remark 9.7: ⌈N/M⌉ ≤ 2n^{1/2−ε}, P(R(Λ_i) ≥ 2t) ≤ 4^t n^{1−2tε}/t!, summed over M ≤ n terms → 0 since 2tε > 2 ✓.
  **Items 5–8: no error found.**

### III.6 Section 10 (lines 669–714), numerics (evidence only, labelled as such)
I compared every number in §10 with the committed outputs in `code/`: Table 1 = Part 4 of `summary.txt` exactly; the counts in
§10.1 match Part 3 of `summary.txt`; for p = 0.75, m = 0.25 the eigenvalue counts below m/10 of the best d = 1 set in
`random_min.txt` are 15–16, 22–24, 23–32, 43–45, 53–62, 79–91 for n = 256, …, 8192 and the counts below m/1000 lie in [1,10],
exactly as stated (l.706), and N²/n = 16, 22.4, 32.0, 45.1, 64, 90.5 for N = ⌊n^{0.75}⌋ (the expected number of pairs of
consecutive integers is N(N−1)/n); m − sin(πm)/π = 0.0249 for m = ¼ ✓. `random_min.py` computes the counts for the best d = 1
set, as stated. "At most 30 steps" (l.674) = NALT. The description of the method
matches the code: G = 2^15 cells, χ̂ of cells exact for |r| < G/2 and n ≤ 16000 < G/2, χ̂_{F^{(d)}}(r) = χ̂_F(r/d)·1[d|r],
NPER = 6 periodized starts chosen by the exact values of Lemma 2.1. `checks.txt`,
`small_m.txt`, `progressions.txt`, `arcs_n1e4.txt`, `arcs_n1e5.txt` agree with §10.2.

### III.7 Wording against status (duty 3)
* The question is presented as open in the abstract ("The question remains open, and we do not settle it"), in §1.4 (l.220),
  §9.2 (l.649) and §11 (l.718); the missing step is stated precisely (Definition 9.1, Proposition 9.2, Corollary 9.5,
  Remark 9.3 on the loss of confidence level) ✓.
* Heuristics and numerics are labelled: §9.3 "items (4) and (5) are heuristic" (l.656); §10 "evidence only" (l.671); §1.6 and
  §11 ("they prove nothing") ✓.
* Credits: Bourgain [Bo], Talagrand [Ta], [IM, IJM] for the Λ(q)/Hölder combination (l.104, l.223), [JLOV] for the
  real-to-complex passage, Nazarov for Theorem 3.6, Turán's lemma, Lemma 3.3 and the scheme of [ZU, Prop. 3.4], Hoeffding for
  Lemma 8.3 ✓.
* Three overstatements, all minor and all about the scope of the results, not their proofs: R1 (abstract, l.49) and R2 (§11,
  l.718) omit the integrality condition j/(1−p) ∉ ℤ under which Theorem 1.8 determines the exponent (the paper itself says
  "we make no claim" otherwise, l.189; note that p = 0.75, used in §10, has 1/(1−p) = 4 and 2/(1−p) = 8, so for that value
  neither exponent is determined), and R2 also says "the worst sets" where Theorem 1.8 gives "the worst sets up to factors
  depending only on p" (the upper and lower bounds are 4·28^{2ℓ−2}m^{−(2ℓ−1)} and γ_ℓ^{−1}m^{−(2ℓ−1)}). R3 (§11, l.720)
  counts as covered the sets close in measure to periodizations of up to about n^{3(1−p)/2−ε} arcs, but the perturbation
  statement is proved only for the sets of Theorem 1.6 (Proposition 9.4, k ≤ κ(m/2,n) ≈ n^{1−p−ε}/log n arcs); the
  extension to Theorem 1.10 is a two-line consequence of the same proof but is not stated anywhere.

---------------------------------------------------------------------------------------------------------------------------------

## Part IV. Citations (duty 4)

* **[Na0] quote (l.58–62).** Compared with my copy of the archived page of 28 August 2008 (in `/tmp`): verbatim, boldface
  rendered as mathematics, title spelled as in the original ("sparce"). The URL renders correctly in the PDF (the tilde in the
  text, `%7E` in the bibliography); the time stamps agree with `NOTE.md` ✓.
* **[Na1]** (the author's posted file, archived copy as cited). (3.1) defines R(Λ) with **ordered** pairs, as in the paper's
  N_Λ(r); Theorem 3.6: "for an arbitrarily small ε > 0 … C(E,Λ) = exp{B(ε,R(Λ))/μ(E)^{2+ε}}", B depending only on ε and R(Λ),
  μ normalized by μ(T) = 1 — exactly (1.2) ✓. The question about unions of two spectra satisfying (3.1) follows Theorem 3.6
  and Corollary 3.7 ✓ (l.106). Theorem 1.4: Σ|c_k| ≤ (16e/(πμ(E)))^{n−1}sup_E|p| ≤ (14/μ(E))^{n−1}sup_E|p| with normalized μ,
  as used in Lemma 2.3 ✓. Lemma 3.3 is the L² Turán bound obtained through Chebyshev's inequality, as stated in l.278 ✓. In
  Theorem 1.10, Theorem 3.6 is applied with ε = 1 (allowed, "arbitrarily small" ε; μ ≤ 1 so μ^{−3} ≥ μ^{−2−ε} for ε ≤ 1) to finite
  sets with 1 ≤ R ≤ 2t−1, each value ρ separately ✓.
* **[ZU]** (`paper/zygmund-union/main.pdf`): Lemma 2.2(a) (the L⁴ bound), Lemma 2.4 (Turán), Proposition 3.4 (formula
  compared, see III.5), Remark 3.5, Theorem 1.7 (condition (b), condition (d), last statement on extremal sets in 𝒜_N) ✓.
* **[Bo, Theorem 1]** ✓. **[Ta, Theorem 1.1, Proposition 2.3, (2.7)]**: the publisher's site refused automated access, so I
  could not read [Ta] myself. The hypotheses of Theorem 7.1 (real, mutually orthogonal, ‖φ_i‖_∞ ≤ 1, no normalization)
  coincide with those of [JLOV, Theorem 1.3] (which I read; JLOV state the existence form in L^p and note that the complex
  exponentials are covered by taking real and imaginary parts). The expectation form in the Lorentz norm rests on the reading of
  [Ta] recorded in `targets/random-sparse-zygmund/audit_hostile.md` (fix F1). The paper only uses E sup‖·‖_q ≤ K₀(q)
  (through ‖·‖_q ≤ ‖·‖_{q,1}), and says so (l.201). I flag this as a limitation of my check, not as an error.
* **[IJM, Theorem 3.7]** (arXiv version, as the bibliography says): "Uncertainty Principle in the presence of Randomness",
  Bourgain's theorem combined with a Hölder-type size condition ✓. [IM] is cited without a theorem number ✓.
* **[Ho, Theorem 4]**: E f(sum without replacement) ≤ E f(sum with replacement) for continuous convex f; hypotheses (finite
  population, sample size N ≤ n) hold ✓.
* Bibliographic data: [Bo], [Ho], [IJM], [IM], [JLOV], [Ta] agree with Crossref (volume, issue, pages or article number, year);
  [Na1] agrees with the standard citation (not indexed in Crossref). [ZU] is the project's companion preprint ✓.

---------------------------------------------------------------------------------------------------------------------------------

## Part V. Build, metadata, acknowledgment (duty 5)

* Fresh build in `/tmp/audit1/build/` (copy of `main.tex`, no auxiliary files), three `pdflatex` passes. Pass 1: only the
  expected undefined references (no `.aux` yet). Passes 2 and 3: 0 warnings, 0 undefined references, 0 overfull and 0 underfull
  boxes; 17 pages. (The only "rerun" match in the log is the loading of the `rerunfilecheck` package.)
* The committed PDF is current: the text extracted from the committed `main.pdf` is identical to that of the rebuilt PDF;
  md5 sums as in the header.
* PDF metadata (`pdfinfo`): Title "On Nazarov's question about polynomials with random sparse spectrum", Author exactly
  "Curated by Paata Ivanisvili", Creator and Producer empty, Subject and Keywords empty ✓ (set in l.5).
* Author line (l.43): `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered exactly "Curated by Paata Ivanisvili" ✓.
* Acknowledgment (l.722–723): exactly the prescribed acknowledgment sentence of the project (compared character by character
  with the other papers of the project); no other company or product names in `main.tex`, `STATUS.md` or `code/` ✓.
* Hygiene: all files in the paper directory are < 1 MB (`code/` 132 KB, `code_audit1/` 12 KB); third-party sources only in
  `/tmp` ✓.

---------------------------------------------------------------------------------------------------------------------------------

## Part VI. Verdict

**PASS WITH MINOR REVISIONS.**

Independent derivations: item 1 (Theorem 1.10 with Lemmas 8.1–8.3, (8.1), use of [Na1, Thm 3.6], Bourgain/Talagrand,
[Ho, Thm 4]) **VALID**; item 3 (Theorem 1.8(b) for k ≥ 2 arcs and periodizations) **VALID**; item 4 (Theorem 1.9(b) uniformly in
D, constant 4/c_{s₂}(m₀/2)) **VALID**. Line-by-line check of all other proofs and constants (including items 2, 5–8): no error.
Citations correct (with the limitation on [Ta] stated in Part IV). Build and metadata pass.

### Required changes
* **R1 (abstract, l.49).** Replace "For arcs and for sets $\{x:Dx\in E\}$ with $E$ an arc we determine the exponent of $m$ in
  the optimal constant." by "For arcs, when $1/(1-p)\notin\Z$, and for sets $\{x:Dx\in E\}$ with $E$ an arc, when
  $2/(1-p)\notin\Z$, we determine the exponent of $m$ in the optimal constant." (Theorem 1.8 and l.189 make no claim otherwise.)
* **R2 (§11, l.718).** Replace "the periodized arcs aligned with long progressions are the worst sets, and they determine the
  exponent of $m$ (Theorem~\ref{thm:sharp})." by "the periodized arcs aligned with long progressions are the worst sets up to
  factors depending only on $p$, and, when $2/(1-p)\notin\Z$, they determine the exponent of $m$; the same holds for unions of
  arcs, with arcs aligned with long runs, when $1/(1-p)\notin\Z$ (Theorem~\ref{thm:sharp})."
* **R3 (§9.2 after l.637, or §11 l.720).** l.720 treats as covered the sets that are close in measure to periodizations of
  unions of up to about $n^{3(1-p)/2-\eps}$ arcs, but Proposition 9.4 proves this only for $k\le\kappa(m/2,n)$. Either
  (preferred) insert after the proof of Proposition 9.4 the sentence: "The same proof, with Theorem~\ref{thm:windows} (applied
  with $\eta/2$) in place of Theorem~\ref{thm:many}, shows: on the intersection of the event of Theorem~\ref{thm:windows} with
  $\{\Lambda_q(A_n)\le C\}$, $C(E,A_n)\le8/c_*(m/2)$ whenever $\mu(E)=m$ and $\mu(E\triangle F^{(D)})\le\min\{m/2,
  (c_*(m/2)/(8C^2))^r\}$ for some $D\in\N$ and $F\in\cA_k$ with $k\le\kappa'_{\eta/2}(m/2,n)$." (I checked this: μ(F) ≥ m/2,
  ∫_{F^{(D)}}|f|² ≥ (c_*(m/2)/4)‖f‖², and the Hölder error is ≤ (c_*(m/2)/8)‖f‖².) Or restrict l.720 to sets that are
  neither periodizations of unions of at most $\kappa'_\eta(m,n)$ arcs nor close in measure to periodizations of unions of at
  most $\kappa(m/2,n)$ arcs, with the lower end of the range of $k$ changed to $c(m)n^{1-p-\eps}/\log n$. In either case also
  add "and of measure below the threshold $\mu_*$ of Theorem~\ref{thm:bourgain}(a)" to the description in l.720, since sets of
  measure close to one are covered.

### Optional suggestions
* **O1 (strengthening of Theorem 1.10).** The Schur bound for Y in the proof (l.584–586) can be replaced by the count-free bound
  ‖Y‖ ≤ 2L/W for 2L ≤ W (shift-averaging argument in II.1; numerical check in `code_audit1/ynorm_check.py`). This removes Ω^b
  and [Ho] and gives κ'_η ≳ (c_*/(32Γ))n^{2(1−p)−ε}, which is the n^{2(1−p)} limit of §9.3(4). Adopting it would require
  consistent updates of the abstract, Theorem 1.10, (8.1), l.217, §9.3(4) (l.661), §11 (l.718, l.720) and `STATUS.md`, and a new
  independent check; the paper is correct without it.
* **O2 (l.591).** Add "an^{(3(1−p)−ε)/2} ≥ 1" to the conditions defining n₁(m,η); it is used in ⌊an^{…}⌋ ≥ (a/2)n^{…}.
* **O3 (l.49, l.718).** The constant in "c(m)n^{3(1−p)/2−ε}" also depends on the confidence level (it is a_η(m)); write
  $c_\eta(m)$ or say so.
* **O4 (l.652).** Remark 9.6 uses η(m) for the small-ball function, while η is the confidence parameter in Theorems 1.9, 1.10,
  Lemma 7.3 and Corollary 9.5; rename it (for instance ϑ(m)).
* **O5 (l.49).** "we reduce the question to a bound …" could add "at a slightly higher confidence level (Remark 9.3)".

## Re-review (round 1)

Version checked: `main.tex` md5 39af02b7940eac6b990fad7bfd08da46 (766 lines), `main.pdf` md5 bab0a8db58ef93043cc1c196604a436b
(18 pp.), with `REVISIONS.md` and the updated `STATUS.md`; `code/checks.py` md5 0a535501…, `code/checks.txt` md5 9dc6dffe….
Line numbers below refer to the new `main.tex`. I compared the old and new sources sentence by sentence (scratch copies in
`/tmp`) and read every changed passage, including all of §8. For each strengthening I derived the key steps before
reading the new proof. For (1) this is the argument of Part II.1 and O1 above, redone for the new constants; for (3) it
is the sketch in R3. New evidence: `code_audit1/rereview1_check.py` → `rereview1_check.txt` (2 threads, about 2 s).

### 1. The four strengthenings

**(1) Theorem 1.10 with κ′_η(m,n) ≥ a_η(m)n^{2(1−p)−ε} (statement l.205–215, (8.1) l.550–556, proof l.558–599): VALID.**
* *Lemma 8.3 (l.539–547)* now concerns only Ω^Z_n, with W = ⌊n^{2(1−p)−ε}⌋. The count n²·W·(W^t/t!)·δ^{2t}, together with
  Wδ² ≤ n^{−ε}, tε ≥ 4 and 2p + ε ≥ 1, gives P((Ω^Z_n)^c) ≤ n^{4−2p−ε−tε} ≤ n^{−1}. ✔
* *Error term (l.564–569).* ‖ψ‖² ≤ 3k/(π(L+1)) < 3/(πΓ), because L + 1 > kΓ. The step ‖ψ‖_r ≤ ‖ψ‖^{2/r} needs r ≥ 2, which
  holds because q < 2/p < 4. The second entry of Γ gives C²(3/(πΓ))^{1/r} ≤ c_*/8. ✔
* *Window identity (8.2).* A pair at distance d ≤ L < W lies in exactly W − d windows. ✔
* *Window bound.* R(spec g_b) ≤ R₀ by (i), since R(ρ + DS) = R(S). Then (1.2) with ε = 1 gives ∫_F|g_b|² ≥ c_*‖g_b‖².
  This step uses B ≥ 0. The assumption is harmless: replacing B(1,ρ) by max{B(1,ρ), 0} does not change c_*, since
  exp(0) = 1 ≥ m. The ψ-term is at most (1+R₀)^{1/2}‖ψ‖‖g_b‖² ≤ (c_*/2)‖g_b‖² by the first entry of Γ, and Σ_b‖g_b‖² = W‖g‖². ✔
* *Shift-averaging identity (l.582–586).* For each u the windows I_{u+iW} (i ∈ ℤ) partition ℤ. Since b ↔ (u, i) is a
  bijection, averaging the identities for the W partitions gives ⟨Yc,c⟩ = W^{−1}Σ_u X_u. ✔
* *Adjacency (l.586–589).* φ̂ vanishes beyond L, and L ≤ W/2. So windows two apart do not interact, and in adjacent
  windows only the last L elements of I_{u+iW} meet the first L elements of I_{u+(i+1)W}; these parts h′_i and h_i are
  disjoint because 2L ≤ W. Since 0 ≤ φ ≤ 1, |X_u| ≤ Σ_i 2‖h′_i‖‖h_{i+1}‖ ≤ Σ_{ν∈Z_u}|c_ν|². ✔
* *The count 2L/W (l.590–594).* ν ∈ Z_u exactly when ν − u lies in one of the 2L residues −L, …, L−1 modulo W. These
  residues are distinct because 2L ≤ W, so every ν lies in exactly 2L of the sets Z_u. Hence |⟨Yc,c⟩| ≤ (2L/W)‖g‖²,
  which is at most (c_*/8)‖g‖² because 16L ≤ c_*W. ✔
* *The new condition* 16⌈kΓ⌉ ≤ c_*W (l.552) replaces the second condition of the old (8.1).
  - It is monotone in k (l.556).
  - It gives 16L ≤ c_*W ≤ W, hence 2L ≤ W and L < W, which is all the proof uses.
  - Γ ≥ 24/π > 1 (l.556), because c_* ≤ 1 and R₀ ≥ 1. ✔
* *Constants.* ½ − ⅛ − ⅛ = ¼, and Lemma 2.1 passes from the classes Λ′ to F^{(D)}. ✔
* *Probability.* n₀ is chosen so that P[Λ_q > C_q(η/2)] ≤ η/2 (Lemma 7.3) and n^{−1} ≤ η/2. Then P(Ω′_n) ≥ 1 − η, and Ω′_n does
  not depend on m, D or F, as the statement requires. ✔
* *Lower bound for κ′_η (l.598).* From c_*n^{2(1−p)−ε} ≥ 64Γ we get W ≥ n^{2(1−p)−ε}/2 and c_*W ≥ 32Γ ≥ 32. Every
  k ≤ c_*W/(32Γ) satisfies 16⌈kΓ⌉ ≤ 16kΓ + 16 ≤ c_*W. Hence κ′_η ≥ ⌊x⌋ ≥ x/2 = a_η n^{2(1−p)−ε}, where x ≥ 1. ✔
* *Downstream statements.* All of the following are consistent with the new range: the abstract ("c_η(m)n^{2(1−p)−ε}
  arcs at the confidence level 1 − η"), the remark after Theorem 1.10 (l.217), §9.3(4) (l.674), check 9 in §10.2
  (l.723), l.662, §11 (l.731, l.733) and `STATUS.md`. There is no trace left of Ω^b, of the old exponent or of the
  Hoeffding citation, and the bibliography has 8 items.
* *Numerics.* Check 9 reproduces 0.0945. In my check (item 1), the identity ⟨Yc,c⟩ = W^{−1}Σ_u X_u holds to a relative
  error of 2.6·10^{−14}, the ratio |X_u|/Σ_{Z_u}|c_ν|² is at most 0.041, and ‖Y‖/(2L/W) is at most 0.098. These
  figures cover 60 random cases, 20 of them with 2L = W.

**(2) Proposition 1.5 with log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)} (statement l.141–151, proof l.389–405, remark l.407): VALID.**
* *My derivation.* With J − 1 ≈ y = n^p and (J−1)! ≥ ((J−1)/e)^{J−1}, the bound is at least
  2y·log(y^{1−1/p}/(eπm)). This is maximal at y = e^{−1}(eπm)^{−p/(1−p)}, where it equals
  2y(1−p)/p = c_p m^{−p/(1−p)} with c_p = (2(1−p)/(ep))(eπ)^{−p/(1−p)}. The paper's choice of y is this maximiser.
* *The proof's steps (l.400–404).* y ≤ n^p < (1+o(1))y; J − 1 ≥ n^p − 2; nm < (1+o(1))y^{1/p}m; and
  y^{1−1/p} = e^{(1−p)/p}eπm. The o(1) terms depend only on p and m. ✔
* *The converse.* Lemma 2.3 gives log C ≤ log(2/m) + (2N−2)log(28/m) ≤ 2N log(28/m) ≤ 2n^p log(28/m), with no condition on K. ✔
* *The remark (l.407).* An improvement over 1/m needs (J−1)! > (πnm)^{J−1}, hence J − 1 > πnm and n < (πm)^{−1/(1−p)}. The
  converse with K = π^{−1/(1−p)} then gives the cap 2(πm)^{−p/(1−p)}log(28/m). ✔
* *The abstract* ("F(m) ≤ exp(−c m^{−p/(1−p)}) for all sufficiently small m, where c > 0 depends only on p") follows, for
  instance with c = c_p/2. ✔
* *Numerics (item 2 of my check).* Using exact factorials, the logarithm of the bound at the paper's n, divided by
  c_p m^{−p/(1−p)}, is 1.169, 1.018, 1.001 and 1.000 for p = 0.6 and m = 10^{−2}, …, 10^{−5}, and 1.021, 1.000, 1.000 and
  1.000 for p = 0.75. The maximum over all n has the same limit, so c_p is the best constant this inequality can give.
  It is at most 0.009 times the cap of the remark.

**(3) Proposition 9.4(b) (statement l.642, proof l.649): VALID.**
* On Ω′_n we have μ(F^{(D)}) ≥ m − θ′_C(m) ≥ m/2.
* Theorem 1.10 at m/2 holds on the same event for all m, and gives ∫_{F^{(D)}}|f|² ≥ ¼c_*(m/2)‖f‖².
* Hölder's inequality with Λ_q(A_n) ≤ C = C_q(η/2) bounds ∫_{F^{(D)}∖E}|f|² by C²θ′_C(m)^{1/r}‖f‖² ≤ ⅛c_*(m/2)‖f‖².
* Hence C(E,A_n) ≤ 8/c_*(m/2). ✔

The proof uses the event Ω′_n of Theorem 1.10 itself, which already contains {Λ_q(A_n) ≤ C_q(η/2)}. So κ′_η(m/2,n) with
probability ≥ 1 − η suffices; this is more economical than the κ′_{η/2} of my R3 text, and correct.

**(4) The expectation bound in §9.3(1) (l.671): VALID.**
* E N_{A_n}(r) = (n − |r|)π₂, since there are n − |r| pairs (a, a + r) in [n]².
* For |r| ≤ n/2, we have n − |r| ≥ n/2 and π₂ = N(N−1)/(n(n−1)) ≥ N²/(4n²) (Lemma 2.5(iii), N ≥ 4), so E N_{A_n}(r) ≥ N²/(8n).
* By Parseval, Σ_{r≠0}|χ̂_E(r)|² = μ(E)(1−μ(E)), and N²/(8n) ≍ n^{2p−1} → ∞.
* The claim is made only for a fixed E and in expectation, which is what is proved.
* Numerics (item 4 of my check):
  - The ratio E N(r)/(N²/(8n)) is at least 3.0 on a grid with N ≥ 4.
  - For an arc with n = 400 and N = 36, Monte Carlo gives E‖Q_E‖²_HS = 0.650 ± 0.011, against the exact value 0.657 and
    the paper's lower bound 0.085.

### 2. Items (a)–(e)

**(a) Required changes of both reports: all applied, and all correct except one incomplete sentence (A2-R2, l.662).**
* *A1-R1 = A2-R3.* The integrality conditions are in the abstract (l.49) and at l.175. ✔
* *A1-R2 = A2-R4.* Applied in §11 (l.731), with two deviations from my text, both improvements.
  - The condition j/(1−p) ∉ ℤ now also governs "worst sets up to factors depending only on p". This is correct: if
    j/(1−p) ∈ ℤ, then s_j = ℓ_j + 1 (l.121), and the upper bound 2/c_{s_j}(m) and the lower bound of Theorem 1.8 differ by a
    factor of order m^{−2}. My proposed text overstated this case.
  - "Single arcs as the worst sets" replaces "arcs aligned with long runs". This is correct by rotation invariance and
    Theorem 1.8(a) with j = 1. ✔
* *A1-R3.* Applied in the preferred form, as Proposition 9.4(b). §11 (l.733) now describes the coverage on the single
  event Ω′_n:
  - It includes the sets of measure close to one (Theorem 1.9(a) with η/2, since Λ_q ≤ C_q(η/2) on Ω′_n), as I requested.
  - "The remaining sets are unions of k arcs with κ′_η(m,n) < k ≤ n − 1" is a correct inclusion. By Theorem 1.3 only
    𝒜_{n−1} matters, and a union of at most κ′_η(m,n) arcs of measure m is covered with D = 1. ✔
* *A2-R1.* The remark after Proposition 1.5 (l.407) is added, and checked under (2). ✔
* *A2-R2: applied, but the new last sentence of l.662 is incomplete.*
  - The first part is correct: l.662 now says that Theorem 1.10 and Proposition 9.4(b) cover sets that are unstructured
    in the sense of Corollary 9.5, which uses κ(m/2,n) ≪ κ′_η.
  - The last sentence reads "Beyond these sets, we have not been able to prove it for any family of unstructured sets of
    fixed measure with an unbounded number of arcs". It leaves out Theorem 1.9(a). At the same confidence level, that
    theorem gives (9.1) with N = 0 and K = 2 for every set E′ with μ(𝕋∖E′) ≤ (2C_q(η)²)^{−r}, whatever its structure.
  - So the list in that paragraph is incomplete. Theorem 1.9(a) covers in particular every unstructured set of measure
    close to one, with any number of arcs. The measure window is nonempty: θ_C(m) ≤ (c_s(m/2)/(4C²))^r < (2C²)^{−r}, so a
    set E′ with θ_C(μ(E′)) < μ(𝕋∖E′) ≤ (2C²)^{−r} is covered by Theorem 1.9(a) but is not within θ_C of 𝕋.
  - §11 (l.733) lists these sets, and Proposition 9.2(a) uses them. I passed this sentence on first reading. It is the
    one remaining required change, RR1 below, and it coincides with referee 2's RR1.

**(b) The other applied optional changes are correct and add no other claim.**
* Applied and correct: A1-O3 (c_η in the abstract and in §11), A1-O4 = A2-O4 (ϑ in Remark 9.6, l.665), A1-O5 and A2-O7
  (abstract), A2-O3 (μ_* ∈ (0,1), l.622), A2-O5 (r ≥ 1/(1−p), l.673) and A2-O6 (l.556).
* A1-O2 is subsumed: x ≥ 1 is explicit at l.598.
* The sentence-level comparison shows no other change of a claim.
* The question is presented as open in the abstract ("The question remains open, and we do not settle it"), in §1.4
  (l.220) and in §11 (l.731).

**(c) The declined item has a sound reason.** The deterministic half of A2-O2 claimed ‖Q_E‖²_HS ≳ m n^{2p−1} for every A
and every arc of length m ≤ ½ (`AUDIT_paper_2.md` l.110–112 and l.305–306). This is false.
* *Counterexample.* For the arc E = [0, 1/2), χ̂_E(r) = (1 − (−1)^r)/(2πir) vanishes at all even r ≠ 0. So for every
  A ⊂ 2ℤ ∩ [n] (possible for any N ≤ n/2), T_E = ½I and Q_E = 0. Numerically, max|T_E − I/2| = 7·10^{−17} (item 3 of my
  check).
* *Where the derivation fails.* The reviser's diagnosis is right: the pair count N(NL/n − 1) with L ≈ 1/(2m) is negative
  unless m ≲ n^{−(1−p)}.
* The random half is applied, as (4). No other item was declined.

**(d) Build, PDF and writing rule: all fine.**
* *Build.* Three pdflatex passes on a copy in `/tmp`, 18 pages. The third pass has no LaTeX, package or class warning,
  no undefined reference or citation, and no over- or underfull box. The only log line containing "warning" is the
  banner of `infwarerr.sty`. The preamble is unchanged, and the auxiliary files were removed.
* *Committed PDF.* The `pdftotext` output of the rebuild is identical to that of the committed `main.pdf`, so the PDF is
  current. Both md5s are as stated.
* *Metadata.* Author is "Curated by Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty, and there is
  no XMP packet.
* *Writing rule.* Company and product names appear only in the prescribed acknowledgment sentence (l.736). They do not
  appear in `STATUS.md`, `REVISIONS.md`, the two audit files or `code/`. The paper directory contains no auxiliary files.

**(e) `code/checks.py`: reproduces.** Rerun with at most 2 threads, about 9 s.
* The output is byte-identical to the committed `checks.txt`, and both md5s are as in `REVISIONS.md`.
* Check 9 gives a largest ratio ‖Y‖/(2L/W) of 0.0945, at (density, n, W, L, k) = (1.0, 685, 212, 39, 15), as stated at l.723.
* The script builds Y as in (8.2), with φ̂(d) = (1 − |d|/(L+1))χ̂_F(d) for |d| ≤ L and W ≥ 2L.
* The other numbers in §10.2 match.

### Verdict (round 1)
**REQUIRED CHANGES (one, minor).** All four strengthenings are VALID: Theorem 1.10 to a_η(m)n^{2(1−p)−ε} arcs,
Proposition 1.5 with the rate m^{−p/(1−p)}, Proposition 9.4(b), and the §9.3(1) expectation bound. The other required
changes of both reports are applied correctly, the declined item is correctly declined, the build is clean and the code
reproduces.

**Required change**
* **RR1 (l.662; = referee 2's RR1).** Replace "Theorem~\ref{thm:windows} and Proposition~\ref{prop:structured}(b) give
  \eqref{eq:rank} with $N=0$, at the confidence level $1-\eta$, for the periodizations" by "Theorems~\ref{thm:bourgain}(a)
  and~\ref{thm:windows} and Proposition~\ref{prop:structured}(b) give \eqref{eq:rank} with $N=0$, at the confidence level
  $1-\eta$, for the sets of measure close to one, for the periodizations". Leave the rest of the paragraph unchanged.
  - Why: at the confidence level 1 − η, Theorem 1.9(a) covers every E′ with μ(𝕋∖E′) ≤ (2C_q(η)²)^{−r}. On the single
    event Ω′_n of §11 it does so with η/2 in place of η. With this addition, the following sentence ("Beyond these sets …")
    is correct.
  - Scope: no other statement changes. If the reviser prefers referee 2's wording for the same addition, that satisfies
    this item too.

**Optional (outside the paper).** In the audit log of `STATUS.md` (l.138, l.146, l.147 and l.163), some exponents carry
doubled braces, for instance "m^{{−1/(1−p)}}".

## Re-review (round 2)

Version checked: `main.tex` md5 ca123d00ec9eb39bd03f6211a66780c8 (766 lines), `main.pdf` md5 4865efed26176f843a915de9e04f1bc7
(18 pp.), with the "Round 2" entry of `REVISIONS.md`.

**1. RR1 is the only change, and it is correct.**
* *Diff.* I compared the current `main.tex` with the round-1 version (`HEAD~1`, md5 39af02b7…). Only l.662 differs. In
  that line, "Theorem~\ref{thm:windows}" became "Theorems~\ref{thm:bourgain}(a) and~\ref{thm:windows}", and "sets of
  measure close to one, for the" was inserted before "periodizations". This is exactly the replacement text of RR1.
* *Correctness.* At the confidence level 1 − η, Theorem 1.9(a) gives (9.1) with N = 0 and K = 2 for every E′ with
  μ(𝕋∖E′) ≤ (2C_q(η)²)^{−r}, so the sentence now lists every family it should. The next sentence ("Beyond these sets …")
  is consistent with Theorem 1.9(b) as well. A family that is totally bounded in measure, with inf μ = m₀ > 0, is within
  θ_C(m₀) of periodizations of boundedly many arcs, since μ(E^{(D)} △ F^{(D)}) = μ(E △ F). So for large n it contains no
  unstructured set.
* *PDF.* The text of the committed PDF differs from that of the round-1 PDF only in this paragraph, which is rewrapped
  in the same number of lines. No page break or reference elsewhere moved. `code/` is unchanged.

**2. Build, PDF and metadata: all fine.**
* *Build.* Three pdflatex passes on a copy in `/tmp`, 18 pages. The third pass has no LaTeX, package or class warning,
  no undefined reference or citation, and no over- or underfull box. The auxiliary files were removed afterwards.
* *Committed PDF.* The `pdftotext` output of the rebuild is identical to that of the committed `main.pdf`, so the PDF is
  current.
* *Metadata.* These are identical to those of the round-1 PDF: Title, Author "Curated by Paata Ivanisvili", empty
  Creator, Producer, Subject and Keywords, page size and PDF version. There is no XMP packet.
* *Writing rule.* The round-2 additions to `main.tex`, `REVISIONS.md` and `STATUS.md` contain no company or product
  names. The paper directory contains no auxiliary files.

### Verdict (round 2)
**PASS.** RR1 is applied exactly and correctly, it is the only change, and no required change remains.
