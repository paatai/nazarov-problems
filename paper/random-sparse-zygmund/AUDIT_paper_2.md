# AUDIT_paper_2 — paper/random-sparse-zygmund (paper auditor 2)

Paper: "On Nazarov's question about polynomials with random sparse spectrum", `main.tex` md5 dd0aff8aa49100e1576c927e55e6ede6,
`main.pdf` md5 833c457e98e5a2fceef65ac7f7ee3800 (17 pp.). Auditor 2 of two (independent). Started 2026-12-07 08:24 UTC.
Scratch: `code_audit2/` (all files < 1 MB; at most 2 cores).

Status of this file: **complete** (2026-12-07). Verdict: **PASS WITH MINOR REVISIONS** (R1–R4, §7).
Re-review (round 1, `main.tex` 39af02b7…): **REQUIRED CHANGES**, one minor (RR1), §8.
Re-review (round 2, `main.tex` ca123d00…): **PASS**, §9.

## 0. Scope and method
- Independent derivations (my share of the items beyond the verified list): STATUS items 2, 5, 6, 7, 8 = Proposition 1.5;
  Proposition 9.2 and Remark 9.3; Proposition 9.4 and Corollary 9.5; Remark 9.6; §9.3 items (1)–(3) and Remark 9.7.
  For each I read only the statement (Remarks 9.6/9.7 and §9.3: the STATUS summary of the statement), wrote the derivation
  below (§1), and only then read the paper's proof (§2, comparison).
- Line-by-line check of the remaining proofs and constants (§3), wording vs. status (§4), citations and the quotation (§5),
  build and metadata (§6).

## 1. Independent derivations (written before reading the paper's proofs)

### 1.1 Proposition 1.5 (item 2)
Statement read: Λ ⊂ [n], #Λ = J, E an arc of length m ∈ (0,1] ⟹ C(E,Λ) ≥ m^{−1}((J−1)!/(πnm)^{J−1})²; if Q(α) holds with F,
then log(1/F(m)) ≥ (2p − o(1))m^{−p}log(1/m) as m → 0, so F(m)/m^K → 0 for all K; conversely, K ≥ 1 and n ≤ K/m ⟹ every
N-element A ⊂ [n] has log C(E,A) ≤ 2(K/m)^p log(28/m) for μ(E) = m.

*Deterministic bound.* By translation invariance (C(E+x,Λ) = C(E,Λ)) take E = [−m/2, m/2]. Write Λ = {λ_1 < … < λ_J} and let
f = Σ_j c_j e_{λ_j} with c_j = Π_{i≠j}(λ_j − λ_i)^{−1}. For each x, f(x) is the divided difference [λ_1,…,λ_J]g_x of
g_x(λ) = e^{2πiλx} (λ real). By the Hermite–Genocchi formula, [λ_1,…,λ_J]g = ∫_{Σ_{J−1}} g^{(J−1)}(Σ t_iλ_i) dt over the standard
simplex of volume 1/(J−1)!, valid for complex-valued g ∈ C^{J−1}; hence |f(x)| ≤ sup|g_x^{(J−1)}|/(J−1)! = (2π|x|)^{J−1}/(J−1)!
≤ (πm)^{J−1}/(J−1)! on E, and ∫_E|f|² ≤ m(πm)^{2J−2}/((J−1)!)². Since all λ_i ∈ [n], |λ_j − λ_i| ≤ n − 1 < n, so
|c_j| ≥ n^{−(J−1)} and ‖f‖² = Σ|c_j|² ≥ n^{−2(J−1)} (one term suffices). Therefore
C(E,Λ) ≥ ‖f‖²/∫_E|f|² ≥ m^{−1}((J−1)!/(πnm)^{J−1})². (J = 1: the bound is 1/m, the trivial bound.) ✔
Numerical check (`code_audit2/prop15_check.py`, 120 digits, 24 random cases with J ≤ 12): λ_min(T_E) ≤ bound in all cases,
max ratio 8.8·10^{−6}.

*Consequence.* If Q(α) holds with F and n_0, the event in (1.1) has probability ≥ α > 0 for each n ≥ n_0, so it is nonempty, and
every realization is an N_n-element subset of [n]. Hence, deterministically, 1/F(m) ≥ m^{−1}((N_n−1)!/(πnm)^{N_n−1})² for every
n ≥ n_0 and every m ∈ (0,1] (E an arc of length m). With n = ⌈1/m⌉ (≥ n_0 for small m): πnm ∈ [π, 2π], N = ⌊n^p⌋ ~ m^{−p}, and
log((N−1)!) − (N−1)log(πnm) = (N−1)log(N−1) − O(N) = (p − o(1)) m^{−p} log(1/m); doubling gives
log(1/F(m)) ≥ (2p − o(1))m^{−p}log(1/m). Then log(m^K/F(m)) → ∞, i.e. F(m)/m^K → 0. ✔

*Observation (stronger consequence of the same bound).* Nothing forces n ≍ 1/m. Taking n = m^{−a} with 1 < a < 1/(1−p):
(N−1)/(eπnm) ≈ m^{a(1−p)−1}/(eπ) → ∞, so 2 log[(N−1)!/(πnm)^{N−1}] ≈ 2N[(1 − a(1−p))log(1/m) − log(eπ)]. Choosing
(1 − a(1−p))log(1/m) = log(eπ) + c and optimizing in c (c = (1−p)/p) gives
log(1/F(m)) ≥ (c_p − o(1)) m^{−p/(1−p)}, c_p = (2(1−p)/(ep))(eπ)^{−p/(1−p)}.
Since p/(1−p) > 1 > p, this is much stronger than the stated m^{−p}log(1/m). Numerically (`prop15_check.txt`, part 2), the best n
gives best·m^{p/(1−p)} ≈ 0.0197 (p = 0.6, m = 10^{−4}; c_{0.6} = 0.0197) and ≈ 3.9·10^{−4} (p = 0.75, m = 10^{−2}, 10^{−3};
c_{0.75} = 3.9·10^{−4}). This is the order given by a Mandelbrojt-type local estimate for arcs (NOTE §3: window counts ≲ M^p
⟹ arc constant ≤ exp{C|J|^{−p/(1−p)}}), so for arcs the exponent p/(1−p) is presumably the true one. Not an error in the paper
(its bound is a valid lower bound), but see §2.1.

*Converse.* For n ≤ K/m and any N-element A ⊂ [n] (N ≥ 1), Lemma 2.3 gives C(E,A) ≤ 1/c_N(m) = (2/m)(28/m)^{2N−2}, so
log C ≤ log(2/m) + (2N − 2)log(28/m) = 2N log(28/m) + log(2m/784) ≤ 2N log(28/m) ≤ 2(K/m)^p log(28/m), using N ≤ n^p ≤ (K/m)^p.
(The hypothesis K ≥ 1 is not needed for this computation.) ✔

**Verdict (derivation):** all statements of Proposition 1.5 derived; the consequence for F is valid but not the best the
deterministic bound gives.

### 1.2 Proposition 9.2 and Remark 9.3 (item 5)
Statement read: BS(β) (Definition 9.1: N: (0,1) → Z_{≥0}, K: (0,1) → [1,∞), m_n → 0, n_0; for n ≥ n_0 with probability ≥ β, every
E' with m_n ≤ μ(E') < 1 has rank 1_{[0,1/K(μ(E')))}(T_{E'}) ≤ N(μ(E'))). (a) BS(β) ⟹ Q(α) for every α ∈ (0,β). (b) Q(α) with F ⟹
BS(α) with N ≡ 0, K = max{1, 1/F}.

*(a).* Fix α < β, η := β − α, q ∈ (2, 2/p), r = q/(q−2). By Theorem 1.9(a) there is n_1 with P[Λ_q(A_n) ≤ C_q(η)] ≥ 1 − η for
n ≥ n_1, and on that event C(E,A_n) ≤ 2 whenever μ(T∖E) ≤ δ_* := (2C_q(η)²)^{−r}. Since Λ_q(Λ) ≥ 1 for Λ ≠ ∅ (‖f‖_q ≥ ‖f‖),
the event is empty unless C_q(η) ≥ 1, so δ_* ≤ 2^{−r} < 1/4 and μ_* := 1 − δ_* ∈ (3/4, 1). Let G_n be the intersection of the
BS event and {Λ_q(A_n) ≤ C_q(η)}; P(G_n) ≥ β − η = α for n ≥ max(n_0, n_1). Fix a realization Λ = A_n in G_n and apply
[ZU, Prop. 3.4] to Λ with μ_*, K_* = 2 ((N1) holds by the above) and with the functions N_Λ(m') = N(m'), K_Λ(m') = K(m') for
m' ≥ m_n and N_Λ(m') = #Λ, K_Λ(m') = 1 for m' < m_n. (N2) holds for every E' with 0 < μ(E') < 1: for μ(E') ≥ m_n take V = range of
the spectral projection (minimax), for μ(E') < m_n take V = L²_Λ (vacuous). For μ(E) = m ∈ [2m_n, μ_*) only N_Λ(m/2) = N(m/2)
and K_Λ(m/2) = K(m/2) enter, and [ZU, Prop. 3.4] gives C(E,Λ) ≤ 2𝒲(m)^{⌈4ν(m)/m⌉} with ν(m) = max{1, N(m/2), ⌈1/(2δ_*)⌉} and
𝒲(m) = (4A'''ν^5/m²)^{2ν}(1 + (ν+1)K(m/2)), functions of m alone. With Φ(m) = 2𝒲(m)^{⌈4ν(m)/m⌉} for m < μ_* and Φ(m) = 2 for
m ≥ μ_*, on G_n we have C(E,A_n) ≤ Φ(μ(E)) for all E with μ(E) ≥ m'_n := min{1, 2m_n} (→ 0). Lemma 2.6 gives Q(α). ✔
(The modification of N, K below m_n is needed because [ZU, Prop. 3.4] asks (N2) for all E' with 0 < μ(E') < 1; alternatively
one says that its proof uses (N2) only for sets of measure m/2.)

*(b).* On the Q(α) event, for every E' with μ(E') > 0: λ_min(T_{E'}) = 1/C(E',A_n) ≥ F(μ(E')) ≥ min{1, F(μ(E'))} = 1/K(μ(E')), so
1_{[0,1/K)}(T_{E'}) = 0, rank 0 = N. Take any m_n → 0 (e.g. 1/n) and the same n_0. K maps (0,1) to [1,∞). ✔

*Remark 9.3 (expected content).* The two implications do not give an equivalence at a fixed level: BS(β) ⟹ Q(α) only for α < β
(the loss η comes from (N1), which Theorem 1.9(a) provides only at a fixed confidence level), and Q(α) ⟹ BS(α). Hence
"BS(β) for some β > 0.99" ⟹ Q(0.99) ⟹ BS(0.99), and "Q(α) for all α < 1" ⟺ "BS(β) for all β < 1". ✔

### 1.3 Proposition 9.4 and Corollary 9.5 (item 6)
*Proposition 9.4.* Let G = F^{(D)}, μ(E) = m, μ(E△G) ≤ θ_C(m) ≤ m/2. Then μ(F) = μ(G) ≥ m − m/2 = m/2 and k ≤ κ(m/2,n), so on
Ω_n Theorem 1.6 (with m/2 in place of m) gives ∫_G|f|² ≥ (c_s(m/2)/2)‖f‖² for f ∈ L²_{A_n}. By Hölder with exponents q/2 and r
(1 − 2/q = 1/r), on {Λ_q(A_n) ≤ C}: ∫_{G∖E}|f|² ≤ μ(G∖E)^{1/r}‖f‖_q² ≤ θ_C(m)^{1/r}C²‖f‖² ≤ (c_s(m/2)/4)‖f‖². Hence
∫_E|f|² ≥ ∫_G|f|² − ∫_{G∖E}|f|² ≥ (c_s(m/2)/4)‖f‖², i.e. C(E,A_n) ≤ 4/c_s(m/2). ✔ (m/2 ∈ (0,1] as required by Theorem 1.6.)

*Corollary 9.5.* Let α < β − η, ζ := β − η − α > 0, and n_2 with n^{1+p−sε} ≤ ζ for n ≥ n_2. For n ≥ max(n_0, n_1(η), n_2) the
event G_n = {hypothesis event} ∩ Ω_n ∩ {Λ_q(A_n) ≤ C_q(η)} has probability ≥ β − ζ − η = α. On G_n: (N1) holds with μ_* = 1 − δ_*,
K_* = 2 (Theorem 1.9(a) on the same event {Λ_q ≤ C}); (N2) holds for every E' with m_n ≤ μ(E') < 1 with N and
K'(m') := max{K(m'), 4/c_s(m'/2)}: unstructured E' by hypothesis (1/K' ≤ 1/K), structured E' by Proposition 9.4 with C = C_q(η)
(rank 0). Then the argument of 1.2(a) (Prop. 3.4 + Lemma 2.6) gives Q(α). ✔
Point to check in the paper: the conclusion "α < β − η" (a single loss of η) needs the *same* event {Λ_q(A_n) ≤ C_q(η)} to
serve both Proposition 9.4 and (N1); quoting Proposition 9.2(a) after proving BS(β − η − ζ) would lose η twice.

### 1.4 Remark 9.6, small-ball form (item 7)
Expected statement: Q(α) holds iff there are δ: (0,1] → (0,1] and n_0 such that for n ≥ n_0, with probability ≥ α,
μ{x: |f(x)| < δ(m)‖f‖} < m for all m ∈ (0,1] and all f ∈ L²_{A_n} (compare [ZU, Thm 1.7(a)⟺(d)]).
(⟹) On the Q event let δ(m) = (F(m)/2)^{1/2} (F ≤ 1 on a nonempty event since C ≥ 1). If f ≠ 0 and S = {|f| < δ(m)‖f‖} had
μ(S) ≥ m, choose S' ⊂ S with μ(S') = m; then F(m)‖f‖² ≤ ∫_{S'}|f|² ≤ ∫_S|f|² ≤ δ(m)²‖f‖² = F(m)‖f‖²/2, impossible (the left side
is > 0 since f ≠ 0 has finitely many zeros… in fact F(m)‖f‖² > 0 suffices). For f = 0 the set is empty.
(⟸) On the small-ball event, if μ(E) = m and f ≠ 0, μ(E ∩ {|f| ≥ δ(m/2)‖f‖}) > m − m/2, so ∫_E|f|² ≥ (m/2)δ(m/2)²‖f‖², i.e. Q(α)
holds with F(m) = mδ(m/2)²/2 on the same event. Same level α in both directions. ✔ (No monotonicity of F is needed, by passing
to S' ⊂ S.)

### 1.5 §9.3 items (1)–(3) and Remark 9.7 (item 8)
*(1)* [ZU, Rem. 3.5] gives (N2) from ‖Q_E‖²_HS = Σ_{r≠0}N_Λ(r)|χ̂_E(r)|² ≤ R(Λ)μ(E)(1−μ(E)) with N(m') ≤ 4R(Λ)(1−m')/m'.
Since R(A) ≥ N(N−1)/(2n−2) ≥ n^{2p−1}/3 (say) for every N-element A ⊂ [n], this count is unbounded. Note that this shows only that
the *bound* R(Λ)μ(1−μ) is unbounded; that the Hilbert–Schmidt norm itself is unbounded needs a lower bound, e.g. for an arc E of
length m ≤ 1/2, |χ̂_E(r)| ≥ 2m/π for 0 < |r| ≤ 1/(2m), and the number of ordered pairs of A at distance ≤ L is ≥ N(NL/n − 1)
(split [n] into blocks of length L, convexity), so ‖Q_E‖²_HS ≳ m n^{2p−1} for every A. To check what the paper claims.
*(2)* For L = ⌈n^{1−p+ε}⌉: P[some window of length L in [n] misses A_n] ≤ n·binom(n−L, N)/binom(n, N) ≤ n(1 − L/n)^N
≤ n exp(−LN/n) ≤ n exp(−n^ε/2) → 0 (N ≥ n^p/2). If consecutive λ < λ' of A_n had λ' − λ > L, then {λ+1,…,λ+L} ⊂ [n] would be such
a window. So w.h.p. consecutive elements are ≤ L apart. Lemma 2.4(b) needs G-clusters of ≤ s points; if G ≥ L + 1 all of A_n
is one G-cluster (N > s), so G ≤ L. Then for λ = min A_n (≤ L w.h.p.), the disjoint windows [λ+G+jL, λ+G+(j+1)L−1] ⊂ [n] each
contain a point at distance ≤ G+(j+1)L ≤ (j+2)L+1 from λ, so σ ≥ Σ_{j ≤ n/L−3} 1/((j+2)L+1) ≥ 1/L for large n, and
c_s(m) − kσ/π ≤ 0 once k ≥ πc_s(m)L. ✔ (in fact already for k ≳ πc_s(m)L/log(n/L)).
*(3)* For any A ⊂ [n] with N elements, f = N^{−1/2}Σ_{a∈A}e_a has ‖f‖ = 1 and, for |x| ≤ 1/(10n), Re e_a(x) ≥ cos(π/5), so
|f(x)| ≥ N^{1/2}cos(π/5) on an arc of length 1/(5n); ‖f‖_q ≥ cos(π/5)5^{−1/q}N^{1/2}n^{−1/q} ≍ n^{p/2−1/q} → ∞ for q > 2/p. ✔
*Remark 9.7.* Let M = ⌈n^{p−1/2+ε}⌉ ≤ n^{p−1/2+ε} + 1 and let c: [n] → [M] be a uniformly random colouring independent of A_n,
Γ_j = A_n ∩ c^{−1}(j). If N_{Γ_j}(r) ≥ 2t for some r ≥ 1, the path argument of §1.2 gives t pairwise disjoint pairs
{b_i, b_i + r} ⊂ Γ_j; by Lemma 2.5(i), P ≤ binom(n,t)δ^{2t}M^{−2t} ≤ (nδ²M^{−2})^t/t! ≤ n^{−2εt}/t!. A union bound over j ≤ M ≤ 2n
and 1 ≤ r < n gives failure probability ≤ 2n²n^{−2εt} → 0 for t > 1/ε; by Fubini, w.h.p. (in A_n) some colouring works, so w.h.p.
A_n is a union of at most n^{p−1/2+ε} + 1 sets Γ with R(Γ) ≤ 2t − 1. ✔ (Number of sets optimal up to n^ε: R(Γ) ≥ |Γ|²/(3n).)

## 2. Comparison with the paper's proofs (read after §1 was written)

### 2.1 Proposition 1.5 (lines 141–151, proof 389–401) — **VALID WITH FIXES** (one sentence, line 403)
- Deterministic bound: the paper rescales the nodes (t_j = mλ_j, w_j = Π_{i≠j}(t_j − t_i)^{−1}) and applies Hermite–Genocchi to
  t ↦ e^{2πitu}, |u| ≤ ½; |f(mu)| ≤ π^{J−1}/(J−1)!, ‖f‖² ≥ |w_1|² ≥ (nm)^{−2(J−1)}. Same argument and constant as mine. ✔
  ("Δ carries a measure of total mass 1/(J−1)!" is acceptable shorthand for the Hermite–Genocchi measure.)
- Consequence: n = ⌈1/m⌉, nm ≤ 2, J = N_n ≥ m^{−p} − 1, (J−1)! ≥ ((J−1)/e)^{J−1}, x ↦ x log(x/(2πe)) increasing for x ≥ 2π:
  correct, and a realization in the Q(α) event exists because the event has positive probability. ✔
- Converse: identical to mine. ✔ (K ≥ 1 is not used; harmless.)
- **Issue (R1).** Line 403: "The obstruction in Proposition 1.5 comes from n ≈ 1/m, where E is an arc of length about 1/n." The
  deterministic bound is effective for every n with (N_n − 1)/(eπnm) > 1, i.e. up to n ≈ m^{−1/(1−p)}, and it is strongest
  near n ≈ c m^{−1/(1−p)}, where it gives log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)} with c_p = (2(1−p)/(ep))(eπ)^{−p/(1−p)}
  (derivation in §1.1; numerics in `code_audit2/prop15_check.txt`: e.g. p = 0.75, m = 10^{−3}: the bound at n = 1/m is 1.1·10³,
  the best n (≈ 5·10⁷) gives 3.9·10⁵). So the sentence misdescribes where the obstruction lives, and the stated rate
  m^{−p}log(1/m) is far from what the proposition's own inequality yields. Nothing stated is false as a lower bound, and the
  second sentence of line 403 ("invisible for fixed m as n → ∞") is correct. See R1/O1 in §7.

### 2.2 Proposition 9.2 and Remark 9.3 (lines 599–626) — **VALID**
- (a): the paper defines N', K' below m_n exactly as I did (N' = N_n, K' = 1, V = L²_{A_n}), applies [ZU, Prop. 3.4] with
  μ_* = 1 − (2C²)^{−r}, K_* = 2, ν, 𝒲 as in [ZU] (checked against `paper/zygmund-union/main.tex` lines 272–310: the formula is
  n = max{1, N(m/2), ⌈1/(2(1−μ_*))⌉}, 𝒲 = (4A'''n⁵/m²)^{2n}(1 + (n+1)K(m/2)), bound K_*𝒲^{⌈4n/m⌉}), and Lemma 2.6 with
  min{2m_n, 1}. ✔ Unstated but trivial: μ_* ∈ (0,1) as [ZU, Prop. 3.4] requires (Λ_q ≥ 1 forces C ≥ 1 on a nonempty event,
  so (2C²)^{−r} ≤ 2^{−r}); see O3.
- (b): identical to mine. ✔
- Remark 9.3: consistent with my 1.2; the statement "we do not know whether Q(α) for some α implies Q(α') for some α' > α" is an
  honest description. ✔

### 2.3 Proposition 9.4 and Corollary 9.5 (lines 631–647) — **VALID**
- Proposition 9.4: identical to mine (Theorem 1.6 at m/2, Hölder (7.1) with ψ = χ_{F^{(D)}∖E}). ✔ ((7.1) checked in §3.)
- Corollary 9.5: the paper takes α < β' < β − η, shows BS(β') with K̃ = max{K, 4/c_s(x/2)} on the intersection of the
  hypothesis event, Ω_n and {Λ_q(A_n) ≤ C_q(η)} (probability ≥ β − η − n^{1+p−sε} ≥ β' for large n), and applies
  Proposition 9.2(a). Since 9.2(a) gives Q(α) for *every* α < β', there is no double loss; the conclusion "every α < β − η" is
  correct. ✔ (My route, which reuses {Λ_q ≤ C} for (N1), gives the same.)
- **Issue (R2).** Line 649: "We have not been able to prove it for any family of unstructured sets of fixed measure with an
  unbounded number of arcs." Theorem 1.10 proves (9.1) with N = 0 (at a fixed confidence level 1 − η, on one event) for all
  unions of at most κ'_η(m,n) ≥ a_η(m)n^{(3(1−p)−ε)/2} arcs; this family has an unbounded number of arcs and contains sets that
  are unstructured at level n in the sense of Corollary 9.5 (e.g. unions of k, κ(m/2,n) ≪ k ≤ κ'_η(m,n), arcs of length m/k at
  non-periodic positions with gaps ≫ 1/k are at distance ≳ m(1−m) in measure from every periodization of ≤ κ(m/2,n) arcs).
  The sentence contradicts the paper's own Theorem 1.10 and must be qualified ("Beyond the unions of at most κ'_η(m,n) arcs of
  Theorem 1.10, …").

### 2.4 Remark 9.6 (line 651–653) — **VALID**
The paper uses η(m) = (F(m)/(2m))^{1/2} (exploiting μ(S) = m; mine used (F/2)^{1/2}) and the same converse
(F(m) = (m/2)η(m/2)²). Same level in both directions. ✔ Notation: the letter η is also the confidence parameter of
Theorem 1.9(a) and Corollary 9.5, two paragraphs earlier (O4).

### 2.5 §9.3 items (1)–(3), Remark 9.7 (lines 655–667) — **VALID** (optional precisions)
- (1): the constants "dimension at most 4R(Λ)/μ(E)" and "∫_E|f|² ≥ ½μ(E)‖f‖²" agree with [ZU, Rem. 3.5] (N ≤ 4R(1−m')/m',
  K = 2/m') and [ZU, Lemma 2.5] with η = m/2. ✔ As written, the item shows that the *R-based bound* is unbounded; the stronger and
  more relevant fact, that ‖Q_E‖_HS itself is unbounded (so no version of the count can work), is a two-line addition (O2).
- (2): the paper's argument (two neighbouring G-clusters at distance d ≤ J give σ ≥ 1/d ≥ 1/J; P(empty window) ≤ (1−J/n)^N ≤
  e^{−δJ}; n windows; n e^{−n^ε/2} → 0) is cleaner than mine and correct, "with any G and any s < N". ✔
- (3): ✔ (‖D_A‖_q^q ≥ (N cos(π/5))^q/(5n)). The conclusion "available only with r > 1/(1−p)" is slightly stronger than what
  (3) shows: at q = 2/p the lower bound N^{1/2}n^{−p/2} ≤ 1 is bounded, so (3) excludes only q > 2/p, i.e. r < 1/(1−p) (O5).
- Remark 9.7: random equipartition into M = ⌈n^{p−1/2+ε}⌉ parts, each a uniform N_i-subset of [n] with N_i ≤ 2n^{1/2−ε};
  P(R(Λ_i) ≥ 2t) ≤ n binom(n,t)(N_i/n)^{2t} ≤ 4^t n^{1−2tε}/t!; M ≤ n; t = ⌊1/ε⌋ + 1 > 1/ε. ✔ Same as mine (equipartition
  instead of colouring). The passage from "a random partition is good w.h.p." to "w.h.p. A_n admits a good partition" is
  implicit (Fubini); fine for a remark.
- Items (4), (5) are labelled heuristic (line 656) and worded as such ("seems", "cannot work" for union-bound arguments). ✔

## 3. Line-by-line check of the remaining proofs and constants

All **VALID**. What was checked, for comparison with auditor 1 and for the reviser:

- **Remark 1.2 and §1.2** (lines 81–106). Reading of the question (x = t/2π, F becomes F(2π·)); polynomials with spectrum
  exactly A are dense in L²_A, so C(E,A) is unchanged; C ≥ 1, monotone in E and in Λ; reduction to m ≥ m_n by Lemma 2.6.
  Background for p < 1/2: N_{A_n}(r) ≥ 2t gives t disjoint pairs {b, b+r} ⊂ A_n, so by Lemma 2.5(i)
  P(R(A_n) ≥ 2t) ≤ n·binom(n,t)δ^{2t} ≤ n^{1−t(1−2p)}/t! → 0 for t > 1/(1−2p), and [Na1, Thm 3.6] applies. ✔
- **Lemmas 2.1–2.6** (lines 242–336). 2.1: classes mod D are orthogonal on F^{(D)}, since ∫e_j(x)H(Dx)dx =
  (Σ_{i<D}e_j(i/D))∫_0^{1/D}e_j(y)H(Dy)dy = 0 for j ∉ DZ; maximum over nonempty classes; |ν−ν'| ≤ (n−1)/D. 2.2:
  |χ̂_I(r)| ≤ 1/(π|r|), μ(F△(F+h)) ≤ 2k|h| after merging overlapping arcs. 2.3: Chebyshev set e with μ(e) ≥ M/2,
  (14/μ(e))^{J−1} ≤ (28/M)^{J−1}, so c_J(m) = (m/2)(m/28)^{2J−2}, 2/c_J = 4·28^{2J−2}m^{−(2J−1)}, monotone in J and m. 2.4: (a)
  s+1 consecutive points within s(G−1) ≤ W−1; (b) block-diagonal part ≥ c_s(m)I, Schur test ‖X‖ ≤ kσ/π (X Hermitian, entries at
  distance ≥ G); (c) ≤ s points per W-window, indices i < n/W, Σ_{i≤n/W}1/i ≤ 1 + log n. 2.5: π_t = Π_{i<t}(N−i)/(n−i) ≤ δ^t,
  π_{t+u} ≤ π_tπ_u, π_t ≥ (δ/2)^t for t ≤ N/2, δ ≤ n^{p−1}, N ≥ n^p/2 when n^p ≥ 2. 2.6 ✔.
- **Theorem 1.3** (proof 340–354): extremal sets are sublevel sets of |f|²; the endpoint count (tangential zeros included)
  gives at most n−1 arcs; the "consequently" part (n ≥ 3) follows. First statement credited to [ZU, Thm 1.7]. ✔
- **Theorem 1.4** (358–388): first and second moments of the numbers of ℓ-term progressions and runs (variance terms via
  Lemma 2.5); (c) the polynomial e_a(1−e_d)^{ℓ−1} on the periodized arc, constant γ_ℓ; (d) from (a), (c) and the positive
  probability of the Q(α) event. ✔
- **Lemma 5.1, Theorem 1.6, Corollary 1.7** (407–425): union bound over D ≤ n−1 and the smallest point y' ∈ [n], probability
  ≤ n^{1+p−sε}; G = ⌊(W−1)/s⌋+1 gives s(G−1) ≤ W−1 and G ≥ W/s, so σ ≤ 2s(s+1+log n)/W and κσ/π ≤ c_s/2; κ ≥
  πc_s n^{1−p−ε}/(8s(s+2)log n) for n ≥ 3 (W ≥ n^{1−p−ε}/2, s+1+log n ≤ (s+2)log n); s ≥ 4 and 1+p−sε < 0; Corollary 1.7 via
  Lemma 2.3 when k > κ(m,n). ✔
- **Lemma 6.1, Theorem 1.8** (429–447): kσ/π ≤ c/8 + c/4 < c/2 for every k; s_j = ℓ_j when j/(1−p) ∉ Z. ✔
- **Theorem 7.1, Lemmas 7.2–7.3, Theorem 1.9** (453–508): real-to-complex passage (constant 2^{2+1/q}); coupling with selectors
  of mean n^{2/q−1}, P[#S < N] ≤ exp(−n^{2/q}/8) since N ≤ n^{2/q}/2, Markov with t = 2K(q)/η; Hölder (7.1) with r = q/(q−2);
  (a) δ_* = (2C²)^{−r}; (b) total boundedness plus Theorem 1.8(b) (j = 2) for all D at once. ✔
- **Lemmas 8.1–8.3, Theorem 1.10** (512–592): 1 − sinc x ≥ min{x²,1}/12, Fejér tail 3k/(π(L+1)); Lemma 8.2 = [ZU, Lemma 2.2(a)];
  Lemma 8.3: reduction to y ∈ [n], D ≤ n−1, [Ho, Thm 4] plus Chernoff (eμ_Y/u)^u with u = 6δJ + 5log₂n, (e/6)^u ≤ n^{−5};
  t = ⌈4/ε⌉ gives n^{4−2p−ε−tε} ≤ n^{−1}; Theorem 1.10: ‖ψ‖² < 3/(πΓ) (L+1 > kΓ), ‖ψ‖_r ≤ ‖ψ‖^{2/r} (|ψ| ≤ 1, r ≥ 2
  as q < 4), window identity (8.2) (a pair at distance < W lies in W − |ν−ν'| windows), budget ½ − ⅛ − ⅛ = ¼ (windows ≥ c_*/2
  after the ψ-correction c_*/2 per window via Lemma 8.2; error term ≤ c_*/8 via (7.1); ‖Y‖ ≤ c_*/8 by (8.1) and the Schur test);
  lower bound for κ'_η: δk²Γ/W ≤ 2a²Γ = πc_*/192, so c_*/16 + c_*/16 ≤ c_*/8; ⌊an^{…}⌋ ≥ a_η n^{…}; c_* is unchanged by
  replacing B with max{B,0}. Both conditions in (8.1) are monotone in k, so every k ≤ κ'_η satisfies them (implicit; O6). ✔

### 3.1 Code reruns (copies in `/tmp/rsz_code`, at most 2 threads)
`checks.py`, `progressions.py`, `small_m.py`, `summarize.py` and `arcs.py 100000` reproduce the committed outputs byte for
byte. The Table 1 rows are identical to `summary.txt`; the §10 counts (67 of 72, 30, 25, median 11, factor 3.95·10³, 35 of 36)
and the p = 0.75 ranges (m = 1/4: all < 10^{−9}, two negative; m = 1/2: 5.4·10^{−7} to 2.2·10^{−3}) agree; arcs at n = 10^5:
20.15, 703.5, 1.812·10^5 (8.08 times the {0,1,2} value; 1.094 times the largest 32-cluster value, "within ten percent").
`random_min.py` (about 20 minutes) was not rerun; `summarize.py` reproduces the paper's numbers from its committed output.
`prop15_check.py` (mine) confirms Proposition 1.5's inequality numerically (§1.1).

## 4. Wording versus status

- **Open everywhere.** Abstract ("The question remains open, and we do not settle it."), §1.4 (line 220), §9 (line 649, "the
  missing step"), §11 (line 718). The missing step is precise: Definition 9.1 with Corollary 9.5 (sufficient at a level
  > 0.99 + η, only for unstructured sets) and Proposition 9.2(b) (a bound of this kind at level 0.99 is necessary). ✔
- **Credits.** Theorem 1.3 (first statement) to [ZU, Thm 1.7]; Theorem 1.4(a),(b) standard; Theorem 1.9(a) known in substance
  [IM], [IJM, Thm 3.7]; Lemma 2.3 to [ZU, Lemma 2.4] and [Na1, Lemma 3.3]; Lemma 8.2 to [ZU, Lemma 2.2(a)]; the expansion scheme to
  [ZU, Prop. 3.4], the Hilbert–Schmidt count to [ZU, Rem. 3.5]; the two-spectra question to Nazarov. ✔
- **Heuristics and numerics labelled.** Line 656 ("items (4) and (5) are heuristic"), line 671 ("evidence only"), line 718
  ("they prove nothing"). ✔
- **Overstatements (required changes).** (i) The abstract (line 49) says "we determine the exponent of m in the optimal
  constant" for arcs and periodized arcs, and line 175 says "the exponent of m can be determined"; Theorem 1.8 determines it
  only when j/(1−p) ∉ Z, and the exceptional values include p = 2/3 and p = 3/4 for both j (R3). (ii) §11, line 718: "the periodized
  arcs aligned with long progressions are the worst sets, and they determine the exponent of m": Theorem 1.8 gives this only up
  to a factor independent of m, and the exponent only when 2/(1−p) ∉ Z (R4). (iii) Line 649 contradicts Theorem 1.10 (R2, §2.3).
  (iv) Line 403 misdescribes where the short-arc obstruction lives (R1, §2.1).
- **Minor.** The abstract's "far from the sets above" and line 720's "not close in measure to periodizations of unions of fewer
  arcs" go slightly beyond Proposition 9.4 and Corollary 9.5, which exclude only sets close to periodizations of at most
  κ(m/2,n) arcs (Theorem 1.6), not of the up to κ'_η(m,n) arcs of Theorem 1.10 (O7).

## 5. Citations and the quotation

- **[Na0], the quotation** (lines 59–62). Compared with the Internet Archive capture of 28 August 2008 of
  `math.wisc.edu/~nazarov/unsolvedbody.html` (anchor `pr5` present): verbatim, including the heading "5) Polynomials with random
  sparce spectrum" and the original spelling. The captures of 2 September 2006 and 16 June 2010 are byte-identical to it
  (md5 c2c34084…). The only change is the declared one (bold face set as formulas). ✔
- **[Na1]** (checked against the source): Theorem 1.4 (Turán lemma, constant 14, Σ|a_j| form, normalized measure), Lemma 3.3,
  Theorem 3.6 with (3.1), and the two-spectra question right after Theorem 3.6: as cited. ✔
- **[ZU]** (checked against `paper/zygmund-union/main.tex` and its PDF): Theorem 1.7 (conditions (a), (b), (d)), Lemma 2.1(a),(c),
  Lemma 2.2(a), Lemma 2.4, Proposition 3.4 (hypotheses (N1), (N2), the formulas for ν and 𝒲), Remark 3.5: as cited. ✔
- **[IJM, Theorem 3.7]** is "Uncertainty Principle in the presence of Randomness" (arXiv source checked); [IM] title as cited. ✔
- **[Ho, Theorem 4]**: the comparison of sampling without and with replacement for continuous convex functions; used for
  x ↦ e^{θx}. ✔
- **[Bo, Theorem 1], [Ta, Theorem 1.1, Proposition 2.3, (2.7)]**: Talagrand's paper was not accessible from this session. The
  setting used in Theorem 7.1 (real orthogonal functions on [0,1] with ‖φ_i‖∞ ≤ 1, independent selectors of mean M^{2/q−1})
  agrees with the reading in `targets/random-sparse-zygmund/audit_hostile.md` and with the statement of Bourgain's theorem in
  [JLOV] (arXiv source checked: real orthogonal functions bounded by 1, |S| ≈ n^{2/q}). The expectation form (2.7) itself I did
  not verify against the original; not a required change, but whoever has access should confirm it.

## 6. Build and metadata

- Three pdflatex passes on a copy in `/tmp/rsz_build`: no errors, no LaTeX warnings, no overfull or underfull boxes, no undefined
  references or citations. Auxiliary files exist only in `/tmp`; none in the paper directory. ✔
- The committed `main.pdf` is current: its extracted text is identical to that of the fresh build; the md5 differs only through
  dates and IDs. 17 pages. ✔
- `pdfinfo main.pdf`: Author "Curated by Paata Ivanisvili", Creator and Producer empty (Subject and Keywords empty too). ✔
- Author line "Curated by Paata Ivanisvili". The acknowledgment (lines 722–723) is the standard line. There are no other company
  names in `main.tex` (the only grep hit, "mathematica", is inside "mathematical"). ✔
- No third-party sources in the repository (kept in `/tmp`); `code_audit2/` files < 1 MB. ✔

## 7. Verdict: **PASS WITH MINOR REVISIONS**

Per-item verdicts of my independent derivations: item 2 (Proposition 1.5) **VALID WITH FIXES** (R1); item 5 (Proposition 9.2,
Remark 9.3) **VALID**; item 6 (Proposition 9.4, Corollary 9.5) **VALID** (R2 concerns the paragraph after it); item 7
(Remark 9.6) **VALID**; item 8 (§9.3 (1)–(3), Remark 9.7) **VALID**. All other proofs and constants are valid, and the code
reruns reproduce the committed outputs.

Required changes:
- **R1 (line 403).** Replace "The obstruction in Proposition 1.5 comes from n ≈ 1/m, where E is an arc of length about 1/n." by
  an accurate statement, e.g. "In the proof we took n ≈ 1/m; the inequality of Proposition 1.5 is nontrivial for all n up to
  about m^{−1/(1−p)}, and it is strongest near n ≈ m^{−1/(1−p)}." Keep the second sentence, which is correct.
- **R2 (line 649).** "We have not been able to prove it for any family of unstructured sets of fixed measure with an unbounded
  number of arcs" contradicts Theorem 1.10, which proves (9.1) with N = 0, at a fixed confidence level, for all unions of at most
  κ'_η(m,n) arcs, among them unstructured ones. Qualify it, e.g. "Beyond the unions of at most κ'_η(m,n) arcs of
  Theorem 1.10, we have not …".
- **R3 (line 49; also line 175).** After "we determine the exponent of m in the optimal constant" add "when 1/(1−p),
  respectively 2/(1−p), is not an integer"; at line 175 add "if j/(1−p) ∉ Z".
- **R4 (line 718).** Replace "are the worst sets, and they determine the exponent of m (Theorem 1.8)" by "are the worst sets up to
  a factor independent of m, and, if 2/(1−p) ∉ Z, they determine the exponent of m (Theorem 1.8)".

Optional:
- **O1 (Proposition 1.5).** The same inequality with n ≈ e^{−1/p}(eπm)^{−1/(1−p)} gives log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)},
  c_p = (2(1−p)/(ep))(eπ)^{−p/(1−p)}, much stronger than (2p − o(1))m^{−p}log(1/m) (derivation in §1.1). The hypothesis K ≥ 1 of
  the converse is not used.
- **O2 (§9.3(1), line 658).** Add that ‖Q_E‖_HS itself is unbounded (E‖Q_E‖²_HS = π_2Σ_{0<|r|<n}(n−|r|)|χ̂_E(r)|² ≍ n^{2p−1} for
  fixed E; or, deterministically, ≳ m n^{2p−1} for an arc of length m), not only the bound R(A)μ(1−μ).
- **O3 (proof of Proposition 9.2(a), line 615).** Note that μ_* ∈ (0,1): Λ_q ≥ 1 forces C ≥ 1 on a nonempty event.
- **O4 (Remark 9.6, line 652).** Rename η(m); η is the confidence parameter two paragraphs earlier.
- **O5 (line 660).** "available only with r > 1/(1−p)" should be "r ≥ 1/(1−p)": item (3) excludes only q > 2/p.
- **O6 (line 555, (8.1)).** Note that both conditions defining κ'_η are monotone in k.
- **O7 (line 49, line 720).** Either say "far from the sets of Theorem 1.6" / "fewer than κ(m/2,n) arcs", or state the immediate
  extension of Proposition 9.4 to the sets of Theorem 1.10 (same Hölder argument, at a fixed confidence level).

## 8. Re-review (round 1)

Revised files: `main.tex` md5 39af02b7940eac6b990fad7bfd08da46 (766 lines), `main.pdf` md5 bab0a8db58ef93043cc1c196604a436b
(18 pp.), both verified. I compared them with the audited version (md5 dd0aff8a…, from the repository history) by a word-level
diff (39 hunks) and read `REVISIONS.md` and the updated `STATUS.md`. Scratch work is in `/tmp/rsz_rr1`; the new files in
`code_audit2/` are `ynorm_identity_check.py` and its output (< 4 KB).

### 8.1 The four strengthenings (key steps derived before reading the new proofs)

**(1) Theorem 1.10, κ'_η(m,n) ≥ a_η(m)n^{2(1−p)−ε}: VALID.**
- *My derivation.* For u ∈ {0, …, W−1} the windows I_{u+iW} partition Z. Points ν < ν' with d = ν' − ν ≤ W lie in different
  windows of this partition for exactly d values of u, since the window starts, all ≡ u (mod W), meet (ν, ν'] for d residues.
  Let X_u be the cross part of ∫φ|g|² for partition u. Since φ̂ vanishes beyond L < W,
  W^{−1}Σ_u X_u = Σ c_ν c̄_ν' φ̂(ν'−ν)|ν'−ν|/W = ⟨Yc,c⟩.
- If 2L ≤ W, only adjacent windows interact, through the last L elements of one and the first L of the next. With |φ| ≤ 1
  (φ is a Fejér mean of χ_F) and Cauchy–Schwarz, |X_u| ≤ Σ_{ν∈Z_u}|c_ν|², and each ν lies in Z_u for exactly 2L values of u.
  Hence |⟨Yc,c⟩| ≤ (2L/W)‖g‖², without point counts and without the decay of χ̂_F.
- *Comparison.* The paper obtains the averaging identity from (8.2) (every b ∈ Z is u + iW for exactly one pair (u, i)) rather
  than from the direct count; the conclusion is the same. I checked each step:
  - X_u = 2Re Σ_i ∫φ h'_i h̄_{i+1}, because φ is real, windows two apart are at distance ≥ W + 1 > L, and adjacency forces the
    last-L/first-L positions.
  - h_i and h'_i are disjoint because 2L ≤ W, and the residues −L, …, L−1 are distinct mod W.
- *New (8.1).* κ'_η = max{k : 16⌈kΓ⌉ ≤ c_*W}. This gives:
  - 16L ≤ c_*W ≤ W, so L < W (needed for (8.2)), 2L ≤ W, 2L/W ≤ c_*/8, and the old first condition ⌈kΓ⌉ < W;
  - the condition is monotone in k, and Γ ≥ (3/π)·4·2/1 = 24/π > 1.
  The other estimates are unchanged (windows ≥ c_*/2, error term ≤ c_*/8), so the bound ¼c_* still holds.
- *Lower bound for κ'_η.* For n ≥ n_1 we have c_*n^{2(1−p)−ε} ≥ 64Γ, W ≥ n^{2(1−p)−ε}/2 and c_*W ≥ 32Γ ≥ 32. Then every
  k ≤ c_*W/(32Γ) satisfies 16⌈kΓ⌉ ≤ 16kΓ + 16 ≤ c_*W. So κ'_η ≥ ⌊x⌋ ≥ x/2 = a_η(m)n^{2(1−p)−ε}, with
  x = c_*n^{2(1−p)−ε}/(64Γ) ≥ 1 and a_η = c_*/(128Γ). ✔
- *Probability.* Lemma 8.3 now concerns only Ω^Z: the count n²·W·(W^t/t!)·δ^{2t} ≤ n^{4−2p−ε−tε} ≤ n^{−1}. Together with
  P[Λ_q(A_n) > C_q(η/2)] ≤ η/2 this gives P(Ω'_n) ≥ 1 − η once n^{−1} ≤ η/2. ✔ Ω^b and [Ho] are no longer needed, and no
  reference to them remains.
- *Numerics.* My check `code_audit2/ynorm_identity_check.py` (120 cases; densities 1, 0.4, 0.08; up to 59 arcs; 2L ≤ W):
  - (8.2) holds to 2.6·10^{−15}, and the averaging identity to 10^{−18}·‖c‖²;
  - max |X_u| / Σ_{Z_u}|c_ν|² = 0.11, and max |⟨Yc,c⟩| / ((2L/W)‖c‖²) = 0.009.
  The paper's check 9 gives max ‖Y‖/(2L/W) = 0.0945.
- *Downstream.* All consistent with the theorem:
  - abstract: c_η(m)n^{2(1−p)−ε} arcs at the confidence level 1 − η;
  - l.217: the exponent is ≥ (3/2)(1−p) since ε ≤ (1−p)/2, and the pointer to §9.3(4) is worded "seem";
  - §9.3(4): still heuristic, "Theorem 1.10 reaches n^{2(1−p)−ε} arcs";
  - §10.2: check 9, "below 0.1";
  - §11: both paragraphs.
  No stale exponent 3(1−p)/2 remains (grep).

**(2) Proposition 1.5, rate m^{−p/(1−p)}: VALID.**
- My §1.1 derivation (n ≈ e^{−1/p}(eπm)^{−1/(1−p)}, constant c_p) is what the paper now does, with
  y = e^{−1}(eπm)^{−p/(1−p)} and n = ⌈y^{1/p}⌉. The steps:
  - y ≤ n^p < (1+o(1))y, so J − 1 ≥ n^p − 2 ≥ (1−o(1))y, and nm < (1+o(1))y^{1/p}m;
  - y^{1−1/p} = e^{(1−p)/p}eπm, so (J−1)/(eπnm) ≥ (1−o(1))e^{(1−p)/p};
  - hence 2(J−1)log(…) ≥ 2(1−o(1))y((1−p)/p − o(1)) = (c_p − o(1))m^{−p/(1−p)};
  - for small m, n ≥ n_0 and J ≥ 2, and the Q(α) event is nonempty.
- *Converse.* log C ≤ log(2/m) + (2N−2)log(28/m) ≤ 2N log(28/m) ≤ 2n^p log(28/m), by Lemma 2.3 with 2m ≤ 784 and N ≤ n^p.
  This holds for every n; dropping K ≥ 1 is correct.
- *Remark after the proof (l.407).*
  - (J−1)! > (πnm)^{J−1} forces J − 1 > πnm, because (J−1)! ≤ (J−1)^{J−1}; hence n^{1−p} < 1/(πm).
  - For such n, the converse with K = π^{−1/(1−p)} caps C(E,A_n), and with it the lower bound, at 2(πm)^{−p/(1−p)}log(28/m).
  - For larger n the inequality gives at most the trivial 1/m. ✔
- *Downstream.* The abstract's "F(m) ≤ exp(−cm^{−p/(1−p)}) for all sufficiently small m" holds with any c < c_p; §11 also
  checked. ✔ `prop15_check` gives best ratios equal to c_p.

**(3) Proposition 9.4(b): VALID.** My derivation:
- On Ω'_n, which contains {Λ_q(A_n) ≤ C_q(η/2)} and on which Theorem 1.10 holds for every m, we have
  μ(F^{(D)}) = μ(F) ≥ m − θ'_C(m) ≥ m/2 and k ≤ κ'_η(m/2,n).
- So Theorem 1.10 at m/2, through Lemma 2.1, gives ∫_{F^{(D)}}|f|² ≥ (c_*(m/2)/4)‖f‖² on L²_{A_n}.
- Hölder (7.1) with ψ = χ_{F^{(D)}∖E} gives an error ≤ C²θ'^{1/r}‖f‖² ≤ (c_*(m/2)/8)‖f‖², so C(E,A_n) ≤ 8/c_*(m/2).
- This holds with probability ≥ 1 − η, for n ≥ n_0 of Theorem 1.10 and with κ'_η itself, because the C in (8.1) is already
  C_q(η/2).
The paper's proof is the same. ✔ Also checked: the sentence before the proposition (l.636) and the references
"Proposition 9.4(a)" (l.220, l.655, l.659).

**(4) §9.3(1), expectation bound: VALID.**
- E N_{A_n}(r) = (n−|r|)π_2 ≥ (n/2)(δ/2)² = N²/(8n) for 0 < |r| ≤ n/2, by Lemma 2.5(iii) with t = 2 ≤ N/2 (N ≥ 4).
- So E‖Q_E‖²_HS ≥ (N²/(8n))Σ_{0<|r|≤n/2}|χ̂_E(r)|².
- The sum tends to μ(E)(1−μ(E)) by Parseval, and N²/(8n) ≍ n^{2p−1} → ∞. ✔ It is stated as an expectation bound only.

### 8.2 Required changes of both reports
- **A2-R1 (l.407):** applied, in a stronger, accurate form, with its proof. ✔
- **A2-R2 (l.662):** applied. The qualification now cites Theorem 1.10 and Proposition 9.4(b). ✔ The list of covered sets is
  still incomplete; see RR1.
- **A1-R1 = A2-R3 (l.49, l.175):** applied. ✔
- **A1-R2 = A2-R4 (l.731):** applied, with a deviation from my proposed text that is correct. When j/(1−p) ∈ ℤ the upper bound
  is 2/c_{ℓ_j+1}(m), which exceeds the lower bound by a factor ≍ m^{−2}. So "worst sets up to factors depending only on p" also
  needs the integrality condition; my text had attached it only to the exponent clause. "Single arcs" for j = 1 is correct, by
  rotation invariance. ✔
- **A1-R3 (Proposition 9.4(b) and the second paragraph of §11):** applied. §11 lists the three families covered on the single
  event Ω'_n:
  - Theorem 1.10;
  - Proposition 9.4(b);
  - Theorem 1.9(a) with η/2. This is legitimate: Λ_q(A_n) ≤ C_q(η/2) on Ω'_n, and the conclusion of Theorem 1.9(a) is
    deterministic given that bound.
  "The remaining sets are unions of k arcs with κ'_η(m,n) < k ≤ n − 1" is correct as a containment, by Theorem 1.3 and
  Theorem 1.10 with D = 1. ✔

### 8.3 Optional changes and openness
- The other applied optional changes are correct and add no other claim:
  - A2-O3: μ_* ∈ (0,1) (l.622);
  - A1-O4 = A2-O4: ϑ(m), all four occurrences;
  - A2-O5: r ≥ 1/(1−p);
  - A2-O6: l.556, monotonicity and Γ ≥ 24/π;
  - A1-O3: c_η(m);
  - A1-O5 = A2-O7: the abstract now names the unstructured family of Corollary 9.5, using
    κ(m/2,n) ≥ πc_s(m/2)n^{1−p−ε}/(8s(s+2)log n). ✔
- Question 1.1 is presented as open in the abstract, §1.4, §9 (l.662) and §11. ✔
- Numbering is identical to the audited version (compared through the label table of the build). The only new label is
  `sec:stop` (9.3). ✔

### 8.4 Declined items
- **A2-O2, deterministic half:** correctly declined.
  - For E = [0, 1/2), χ̂_E(r) = (1 − (−1)^r)/(2πir) vanishes at every nonzero even r. So Q_E = 0 for every A ⊂ 2ℤ ∩ [n], and
    N-element sets of this kind exist since N ≤ n/2.
  - My claim was wrong for fixed m: the pair count N(NL/n − 1) with L ≈ 1/(2m) is positive only when m ≲ n^{p−1}. Only in that
    range does ‖Q_E‖²_HS ≳ m n^{2p−1} hold for every A. ✔
- **A1-O2:** subsumed; x ≥ 1 is now explicit in the lower-bound paragraph. ✔

### 8.5 Build, metadata, code
- Three pdflatex passes on a copy in `/tmp/rsz_rr1/build`: no errors, no warnings, no undefined references or citations, and no
  overfull or underfull boxes. I deleted the auxiliary files afterwards; there are none in the paper directory.
- The committed `main.pdf` has the same extracted text as the fresh build; the md5 differs only through dates and IDs. 18 pp. ✔
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty. The author line is exact and the acknowledgment
  line is unchanged. There are no other company names (grep). [Ho] is removed and no citation of it remains. ✔
- `code/checks.py`, rerun with 2 threads (9 s), reproduces the committed `checks.txt` byte for byte. Check 9 gives
  max ‖Y‖/(2L/W) = 0.0945 at (density, n, W, L, k) = (1.0, 685, 212, 39, 15). Checks 1–8 are identical to the audited
  `checks.txt`. ✔

### 8.6 Verdict: **REQUIRED CHANGES** (one, minor)
All four strengthenings are VALID, and all required changes of both reports are applied correctly.

- **RR1 (l.662).** The rewritten paragraph lists Theorem 1.10 and Proposition 9.4(b), and then says: "Beyond these sets, we
  have not been able to prove it for any family of unstructured sets of fixed measure with an unbounded number of arcs."
  - Theorem 1.9(a) proves (9.1) with N = 0 and K = 2, at the confidence level 1 − η, for every set of measure at least
    1 − (2C_q(η)²)^{−r}.
  - At such measures some sets are unstructured and have an unbounded number of arcs, for instance complements of unions of
    K ≫ κ(m/2,n) short arcs at generic positions with total measure between θ_C and (2C_q(η)²)^{−r}. Note that
    θ_C ≤ (2C²)^{−r}/64.
  - So the sentence is false for measures close to one, and it contradicts §11, which lists this family.
  - *Fix:* write "Theorem 1.9(a), Theorem 1.10 and Proposition 9.4(b) give (9.1) with N = 0, at the confidence level 1 − η, for
    the sets of measure close to one, for the periodizations of unions of at most κ'_η(μ(E'),n) arcs and for the sets that are
    close in measure to periodizations of unions of at most κ'_η(μ(E')/2,n) arcs." Alternatively, restrict the last sentence to
    measures below 1 − (2C_q(η)²)^{−r}.

Optional:
- **OR1 (l.129).** "decays at least like a fixed power of m, and in fact faster than every power" could now say "and in fact
  like exp(−c m^{−p/(1−p)})" (Proposition 1.5).

## 9. Re-review (round 2)

Files: `main.tex` md5 ca123d00ec9eb39bd03f6211a66780c8 (766 lines), `main.pdf` md5 4865efed26176f843a915de9e04f1bc7 (18 pp.),
both verified. I compared them with the round-1 version (`main.tex` md5 39af02b7…, from the repository history) and read the
"Round 2" section of `REVISIONS.md`.

- **RR1 is the only change.** `diff` reports a single changed line, l.662. The word diff shows that "Theorem 1.10" became
  "Theorems 1.9(a) and 1.10" and that "for the sets of measure close to one," was inserted before "for the periodizations".
  The extracted PDF text differs from the round-1 PDF only in this paragraph, and the references render as "Theorems 1.9(a)
  and 1.10".
- **RR1 is satisfied.** The new text is the fix I proposed. Theorem 1.9(a) gives (9.1) with N = 0 and K = 2, at the confidence
  level 1 − η, for all sets of measure close to one, so the closing sentence ("Beyond these sets, …") is now accurate. It is
  also consistent with §11, which lists the same three families.
- **Build.** Three pdflatex passes on a copy in `/tmp/rsz_rr2/build`: no errors, no warnings, no undefined references or
  citations, and no overfull or underfull boxes. I deleted the auxiliary files afterwards; there are none in the paper
  directory.
- **Committed PDF and metadata.** The committed `main.pdf` has the same extracted text as the fresh build (18 pp.). Its
  metadata are unchanged from round 1: Title as before, Author "Curated by Paata Ivanisvili", and Creator, Producer, Subject
  and Keywords empty.

**Verdict (round 2): PASS.** No required change remains. The optional OR1 is still open; it is not a condition for passing.
