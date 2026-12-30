Curated by Paata Ivanisvili

# N132, target union-two-spectra-3: hostile audit A of `constructor_A.md` (md5 bb04d89b0716c67e99ab6e51ac805822)
Started Tuesday 29 December 2026, 19:13 PT (`n132_audit_started.txt`); this version 20:13 PT. The blind reconstruction and other reports on this target were not opened. Programs and outputs: `n132_audit_code/`.

## 0. Verdicts
| Claim | Verdict |
|---|---|
| Theorem 1 (J sets, all E of positive measure) and special cases (a)–(e) | **VALID** |
| Theorem 2 (threshold 1/3), Remark 2′ | **VALID** |
| Propositions 3, 4, 5 | **VALID** |
| Lemma A | **VALID** as an implication; its hypothesis (ARITH_R) is false for every R, so it proves nothing about N132 |
| Proposition B (a), (b), Remark B2 | **VALID** (checked with the actual integers; (b) also numerically for p = 173, 251) |
| Propositions C, D | **VALID** |
| Lemma E | **VALID** |
| Proposed sheet text (Section 9) and Section 6, items 1 and 2 | **VALID WITH FIXES**: three corrections of wording, W1–W3 in Section 4, texts given there |

The points that decide the validity: (1) in Lemma J one step costs only the factor e^{4π} in B and ½ in m', whatever the scale W and the shape of E are (2.1); (2) the frequencies k > 0 enter only through ‖H_j‖ ≤ 2J², which follows from
R(Γ_ν) ≤ R and not from M(k) (2.2); (3) Lemma P needs the count for all sets of measure m', and that is what is proved (2.4).

## 1. Table: step – what I checked – result
| Step | What I checked | Result |
|---|---|---|
| Reduction to finite, disjoint sets | P1 Lemma 2.1(a),(b),(d) read in the source; every hypothesis ((∗), M ≤ R, R(Λ_j) ≤ R, no chain of length J+1) passes to subsets | ok |
| Lemma P | Read against P2, Section 2.2, Steps 1–3. Used there: (1) translation invariance of L²_Λ, (2) one space W, dim W ≤ N, for the single set E' = E_{N+1}, μ(E') ≥ m', (3) C ≤ 2 for μ(E) ≥ 1−κ, (4) Nc < m−m', c ≤ m'κ. No other property of Λ. P1 Lemma 2.2(b) gives κ = 1/(4J²(1+R)). min-max for μ(E') > m' is right. θ_* depends on N, c_0, c, κ only | ok |
| (F1)–(F4) | recomputed: F̂_j(r) = Σ_{a−a'=r}ρ(a,a') (≤ R terms), Σ\|ρ\|² = 1/N; ¼(1+X)²+½(F−1−X)+¼ = ½F+¼X²; ∫g = 0 because Λ_1∩Λ_2 = ∅ | ok |
| Lemma J, D = 0 | Jensen for P_n, the case P_n(0) = 0 is trivial; log⁺\|H\| ≤ \|H\|, ∫\|H\| ≤ B; Chebyshev part of measure ≥ m'/2 | ok |
| Lemma J, Step 1 | k > −2W_n gives κ = 2+k/W_n > 0, so q_x is bounded and analytic in Im z > 0; Poisson kernel at height 1; ∫\|S_x\| = 2μ(E_n), ∫N = π‖H_n‖_1, ∫η = 2∫_{E_n}\|H_n\|; μ{\|S_x\| ≥ m'/2} ≥ 3m'/4; μ(E'_n) ≥ 5m'/8−η_n; E'_n does not depend on Y; 1+t² ≤ 2(1+y²)(1+(t−y)²) | ok |
| Lemma J, Step 2 | coefficient of K_n is Ĥ_n(k)e^{−2πk/W_n}χ̂(−kY/W_n); it is Ĥ_n(0) at k = 0, factor ≤ 1 for k > 0, < e^{4π} for −2W_n < k < 0, small for −2W_n < k ≤ −W_n; one interval disappears, none is added; (B, m') ↦ (e^{4π}B, m'/2) | ok |
| Theorem 1, (i)–(iii) | orientation λ'−λ; B̂_j(0) = p_j uses disjointness of the Λ^{(i)}; 𝒦_j in ≤ jD intervals; ≤ jR terms per coefficient of B_j^−; ‖F_S‖ ≤ 2J² uses only the cover by J sets with R ≤ R, hence no condition on k > 0; σ_{j−1}^{1/2} ≤ σ_j^{1/2}+p_j^{1/2} | ok |
| Quantifiers | the negation of the Claim is: for every n a Λ, a set E with μ(E) = m' and n orthonormal functions with ∫_E\|γ_i\|² < 1/n; the contradiction runs over all Λ, E at once, so N_1, c_1 depend on J, R, D, m' only | ok |
| (a)–(e) | (a) both orientations; (b), (d): D = 0; (c): ≤ log_2(1/δ)+2 intervals; (e): c(λ) ≤ J, for i ≤ j a non-exempt k < 0 has ≤ R+R+R+R representations | ok |
| Prop. 3 | (a)–(d) recomputed: Ψ(½e^{iθ}) = (1/9)(1−2cos θ)², Ψ(−½) = 1, z²−z−¾ = (z+½)(z−3/2); where \|g\| > ½ one has X > 0 and \|g\| ≤ ½(1+X_+), so (c) applies; total error (8/3)ε^{1/2}+(16/3)q ≤ 6(ε^{1/2}+q). 400 configurations, also in the form without lossy constants: no violation | ok |
| Theorem 2 | ∫g² = 2Σ_{k≥1}ĝ(k)ĝ(−k); one factor of each product has M ≤ R, the other one is bounded by ‖g‖ ≤ 3/2; 8/3+6 < 9; m' ∈ (1/3,m); Lemma P with J = 2; Λ_2 ↦ Λ_2∖Λ_1 decreases M | ok |
| Remark 2′ | (i) 𝕋×ℤ/3: spectrum, zero set of measure 1/3, no relation of length 2; (ii) (8/9)(3/16) = 1/6 | ok |
| Prop. 4 | N^{-1}Σ‖f_i−φh_i‖² = 1+4Re∫_Eg ≤ η²; CC* = (⟨f_i,f_j⟩) ≤ I; ‖a−α‖² ≤ R/N; (1−s)\|α−β\|+s\|α+β\| ≥ 2min{s,1−s}\|α\|. 2400 tests: no violation | ok |
| Prop. 5 | order: c = c(m) first, then R, δ, then Y = Y(δ,c), then n → ∞; all frequencies of H are ≥ −L > −2L, so Step 1 of Lemma J applies with W = L; ‖P‖ ≤ 2, ‖Q‖ < e^{2π}c^{1/2}, ‖Q'‖ ≤ c^{1/2}; Jensen on E', μ(E') ≥ m/2, bad part ≤ m/4 | ok |
| Lemma A | \|𝒦\| ≤ η^{-2}; deletions ≤ 2R\|𝒦\| per V_k; the remaining pairs are disjoint also as subsets of Λ; loss ≤ 4Rη^{-4}/N; end: κ/2 > 5κ/8, contradiction. The implication is right, but its hypothesis is false for every R (Prop. B(a)), so it has no consequence for N132 (see issue C1) | ok |
| Lemma B1, transfer to ℤ | re-derived; with the real integers N_λ = 10^{λ+1}L: R(Λ_1) = R(Λ_2) = 1 and Λ_1∩Λ_2 = ∅ for p = 3, 5, 7, 11, 13, 31, 71 (all pairs of integers) and p = 173, 251 (block by block) | ok |
| Prop. B(a) | exact rational ΣD_k²: 229/1512 (p = 7), 0.0859 (p = 71), 0.0771 (p = 173), all ≥ 1/33; max D_k ≤ 1/p; every k occurs at most once per block; #k ≤ 8p² | ok |
| Prop. B(b) | character sum and cell integral recomputed; p = 173: min entry·130p = 1.036, max entry·16p = 0.994, top singular value of every block ≥ 0.0253 > 1/140, 172 of them; analytically p ≥ 172 suffices (needs 4π³ < 124.03) | ok |
| Prop. C | number of k with X_i = v, X_j = v' is ≤ 1 by (2) for the U's, the sum is n², so independence; Bessel gives N‖z‖² ≤ 2‖z‖², ‖z‖ > 0. Example in F_p³ checked for p = 3, 5, 7, 11 | ok |
| Prop. D | L(a',a) = conj L(a,a'); S(d)² ≤ RΣρ_bρ_{b+d}; ‖K‖_HS ≤ R; 1600 tests: no violation | ok |
| Lemma E | (⇐) δ = 1/(2mC) ≤ ½, N_0 = 16mRC²; (⇒) N < 16R/(δ²m). Lemma P (J = 2) can replace the quotation of P1, Theorem 1.7(b)⇒(a) | ok |
| Section 4.1 | φ(ξ) = e_p(−ξ_1ξ_2/ξ_3); value e_p(j), j ≠ 0, taken (p−1)² times; sup\|1̂_Z\| = O(log p/p); R ≤ 1 for V_λ×{ε_λ} | ok |

## 2. The points that decide the validity (own derivations)
**2.1. Lemma J with explicit constants (attack point 1).** Fix χ as in the text and let X(Y) = sup_{|ξ|≥Y}|χ̂(ξ)|, c_Y = π^{-1}(1+(Y+1)²)^{-1}.
*Statement.* Let Ω_D(τ;B,m) ≤ B be the supremum of |Ĥ(0)| over all trigonometric polynomials H with ‖H‖ ≤ B (B ≥ 1), whose negative frequencies lie in at most D negative dyadic intervals, for which there is a set E with
μ(E) ≥ m and ∫_E|H|dμ ≤ τ. It is nondecreasing in τ. Then Ω_0(τ;B,m) ≤ e^B(2τ/m)^{m/2} for 2τ ≤ m, and for D ≥ 1, every Y ≥ 1 and (2τ)^{1/2} ≤ m/8
Ω_D(τ;B,m) ≤ Ω_{D−1}(δ_Y(τ)+e^{4π}B·X(Y); e^{4π}B, m/2), δ_Y(τ) = exp{4π+16(1+Y²)B/m}·(4(2τ)^{1/2}/m)^{mc_Y/4}.
*Proof.* D = 0: on a part A ⊂ E with μ(A) ≥ m/2 we have |H| ≤ 2τ/m ≤ 1, so log|Ĥ(0)| ≤ ∫log⁺|H|+∫_A log|H| ≤ B+(m/2)log(2τ/m). D ≥ 1: let −W be the lowest scale. All frequencies are > −2W, so
e(2z)H(x+z/W) is bounded and analytic for Im z > 0. By Fubini the set {t∈[−1,1]: x+t/W∈E} has measure ≥ m/2 for x in a set of measure ≥ 3m/4; this uses nothing about the shape of E and nothing about the
size of W. The harmonic measure of a part S'_x of [−1,1] with |S'_x| ≥ m/4, seen from y+i, |y| ≤ Y, is ≥ c_Ym/4. So the two-constants theorem gives |H(x+(y+i)/W)| ≤ δ_Y(τ) for x∈E', μ(E') ≥ m/2, |y| ≤ Y.
The mean over y with the weight Y^{-1}χ(y/Y) multiplies Ĥ(k) by e^{−2πk/W}χ̂(−kY/W): this is 1 at k = 0, at most 1 for k > 0, at most e^{4π} for −2W < k < 0 and at most e^{4π}X(Y) for
−2W < k ≤ −W. Drop the last group and use D−1. ∎
*Consequence.* By induction on D (choose first Y, depending on D, B, m, then τ) Ω_D(τ;B,m) → 0 as τ → 0, and the bounds contain neither the scales W_1 < … < W_D nor their distances nor the structure of E. With
t = (JR/n)^{1/2} and ε = n^{-1}Σ_i∫_E|γ_i|²dμ the proof of Theorem 1 becomes
p_J ≤ Ω_{JD}(ε^{1/2}+t;2J²,m'), σ_{J−1}^{1/2} ≤ ε^{1/2}+p_J^{1/2}, p_{J−1} ≤ Ω_{JD}(σ_{J−1}^{1/2}+t;2J²,m'), and so on,
so 1 = p_1+…+p_J is at most a function of (ε,1/n) that tends to 0 at (0,0) and depends on J, R, D, m' only. This gives N_1, c_1. *So every constant depends only on J, R, D and μ(E).*
**2.2. Huge multiplicity at k > 0.** In H_j the frequencies k > 0 are kept without any estimate of their coefficients. They enter only through ‖H_j‖ ≤ ‖B_j‖, and |B_j|² ≤ F_{P_j}F_{S_j} pointwise with
F_S = n^{-1}Σ_i|P_Sγ_i|², ‖F_S‖ ≤ JΣ_ν(1+(R/n)^{1/2}) ≤ 2J². This uses R(Γ_ν) ≤ R, that is, differences *inside* the sets Γ_ν, and never the numbers M(k). So M(k) = ∞ for infinitely many k > 0 is harmless.
**2.3. The case D = 0, J = 2 in closed form (independent check of Theorem 1(a), (b)).** Let Λ_1∩Λ_2 = ∅, R(Λ_j) ≤ R, M(k) ≤ R for all k < 0, μ(E) = m, N ≥ R, γ_1,…,γ_N orthonormal, ε = N^{-1}Σ_i∫_E|γ_i|²dμ, and let g^− be
the part of g with frequencies k < 0; ‖g^−‖² ≤ R/N. Put H = ½+g−g^−. By (F3) ∫_E|H|² ≤ 2(½ε+R/N)+2R/N = ε+4R/N, and ‖H‖² = ¼+‖g−g^−‖² ≤ ¼+(3/2)² = 5/2. H has no negative frequencies and the constant term
½. Jensen's formula and the concavity of log on E and on 𝕋∖E give
−log 4 ≤ m·log((ε+4R/N)/m)+(1−m)log((5/2)/(1−m)) ≤ m·log((ε+4R/N)/m)+log(5/2)+1/e, hence **ε+4R/N ≥ m·14.5^{−1/m}.**
So T_E has at most 8R·14.5^{1/m}/m eigenvalues below ½m·14.5^{−1/m}, for every E of measure m. With P1, Proposition 3.4 (at the level m/2) this gives, with an absolute constant A,
C(E,Λ_1∪Λ_2) ≤ exp{A·R²log(2R)·e^{A/μ(E)}} for all separated pairs and all pairs with M(k) ≤ R (k < 0).
This is an explicit form of G_{2,R,0} which the report does not state (see S2 in Section 4). It is consistent with the translated pairs Λ_1 = Λ_2+r, r > 0, for which T_E can have arbitrarily many eigenvalues near
β(m) = m−sin(πm)/π ≥ π²m³/12: the level ½m·14.5^{−1/m} is smaller than β(m) for all m∈(0,1). Test: 240 pairs with M(k) up to 13 for k > 0, E chosen by an adversary: no violation (`theorem1_tests.py`).
**2.4. Lemma P.** The only input is one spectral space W, dim W ≤ N, for one set E_{N+1} = ⋂_{i≤N}(E−t_i) of measure μ(E)−Nc ≥ m', and N+1 translates f(·+t_i)∈L²_Λ whose integrals over E_{N+1} are ≤ θ. They are linearly
dependent modulo an error (θ/c_0)^{1/2}. If k is the largest index with |a_k| ≥ (N+1)^{−1/2}ρ^k, ρ = θ^{1/(2(N+1))}, one can solve for f(·+t_k) with coefficients ≤ Cρ^{−N}, and k = 0 is impossible for small ρ. So f is
≤ Cρ in L² on a set of measure μ(E)+c. The number of steps is ≤ 1/c, C = C(N,c_0). The hypothesis of Lemma P is needed for ALL sets of measure m', and the Claim in 3.2 (and in 3.3) is proved for all of them. ok
**2.5. Theorem 2.** Only |g| ≤ ½(1+X), ∫g = 0, ∫g² = o(1), g ≈ −½ on E are used. With these data 1/3 is optimal: g = −½e^{2πij/3} on three sets (j = 0,1,2) of measure 1/3 has |g| = ½, ∫g = ∫g² = 0 and g = −½ on
measure 1/3. So the threshold belongs to the method; on 𝕋×ℤ/3 it is attained by a true example, and in ℤ the report does not claim that it is sharp. The one place where the hypothesis min{M(k),M(−k)} ≤ R enters is
|Σ_{k≥1}ĝ(k)ĝ(−k)| ≤ (Σ_k|ĝ(ℓ(k))|²)^{1/2}‖g‖ with M(ℓ(k)) ≤ R. It is not enough that M(k)M(−k) is small on average, and nothing of this kind is claimed. ok
**2.6. Proposition B(b): failure of compactness, also for indicator functions.** The report proves the failure for multipliers Φ: 𝕋 → [0,1]. The conclusions drawn in its Section 6, item 1, and in the sheet text (xvii)(a) are about χ_E.
They become true as stated with the following addition (S1). *For every m∈(0,1) and M∈ℕ there are E ⊂ 𝕋 with μ(E) = m, |χ̂_E(r)| ≤ 1/M for all r ≠ 0, and disjoint finite Λ_1, Λ_2 with R ≤ 1 such that
P_{Λ_2}χ_E|_{L²_{Λ_1}} has at least M singular values ≥ min{m,1−m}/70.*
*Proof.* Taking complements we may assume m ≤ ½. Let Φ, Λ_1, Λ_2, p be as in B(b) with p ≥ max{172, M+1}, and Φ_1 = mΦ/Φ̂(0); Φ̂(0) = ½+(p^{−1}−p^{−2})/16 ≥ ½, so 0 ≤ Φ_1 ≤ 1, Φ̂_1(0) = m. Let ξ_0,…,ξ_{K−1} be independent and
uniform on [0,1], and let E_K be the union of the I_j = [j/K,(j+1)/K) with ξ_j < Φ_1(j/K). The mean of χ̂_{E_K}(r) differs from Φ̂_1(r) by at most ‖Φ_1'‖_∞/K. By Hoeffding's inequality
P(|χ̂_{E_K}(r)−𝔼χ̂_{E_K}(r)| > t) ≤ 4e^{−Kt²}; for |r| ≤ 16pK the sum of these probabilities is ≤ 4(32pK+1)e^{−Kt²} → 0 (K → ∞, t fixed). For |r| > 16pK, |χ̂_{E_K}(r)| ≤ K/(π|r|) < 1/(16p). So for small t and
large K some E_K has |χ̂_{E_K}(r)| ≤ 1/(16p)+2t for r ≠ 0 and |μ(E_K)−m| ≤ 2t; a change on a set of measure ≤ 2t gives a set E with μ(E) = m and |χ̂_E(r)| ≤ 1/(16p)+4t < 1/M. The finite matrix (χ̂_E(b−a)) differs from (Φ̂_1(b−a)) by at most
4t(|Λ_1||Λ_2|)^{1/2} in the Hilbert–Schmidt norm, and the latter has p−1 singular values ≥ (m/Φ̂(0))(1−1/p)^{1/2}/130 > m/70. Take t small. ∎
(m/Φ̂(0) ≥ 2m/(1+1/(8p)), and 2(1−1/p)^{1/2}/(130(1+1/(8p))) > 1/66 for p ≥ 172.) This does not touch N132 itself, where the count is needed only at levels close to m; the report says this correctly (Section 8, item 12).
Illustration with genuine random sets in 𝕋³ (`sets_S1.py`): p = 31, μ(E) = 0.500: largest nonconstant |χ̂_E| = 0.0020, top singular value of each of the 30 blocks ≥ 0.0254; p = 47: 0.0014 and ≥ 0.0256 for 46 blocks.

**2.7. Order of the constants and degenerate cases.** *Theorem 1:* J, R, D, μ(E) = m → m' = m/2, B = 2J², D_* = JD → Lemma J from the inside out: at step i (i = 0,…,D_*) the data are (B_i,m_i) = (e^{4πi}B, m'2^{−i}); the smallness τ wanted at
D = 0 is fixed first, then Y and τ for D = 1, then Y and τ for D = 2, … → the smallness of σ_J, σ_{J−1}, …, σ_1 that forces p_1+…+p_J < 1 → (c_1,N_1) → κ = 1/(4J²(1+R)), c = min{(m−m')/(2N_1),m'κ} → C_1(N_1,c_1) → θ_* →
G_{J,R,D}(m) = 1/θ_*. The objects Λ, E, the scales W_i and the functions γ_i come after all constants. *Theorem 2:* R, m → m' → (c_1,N_1) → κ, c, C_1, θ_*. *Proposition 5:* m → c(m) → R, δ → Y(δ,c) → (N_0,ε_0).
*Lemma A:* R, m → κ = β(m) → ε = (κ/16)² → η(ε,R) → N_0. *Lemma E:* (⇐) R, m, C → δ, N_0; (⇒) R, m, δ, N_0 → count. No circle.
Degenerate cases: μ(E) = 1 (C = 1); empty Λ^{(j)} or Λ_j (terms vanish, p_j = 0); dim L²_Λ < N_1 (nothing to prove); Ĥ_n(0) = 0 or η_n = 0 (trivial, since H_n is a polynomial); k = 0 (only through Λ_1∩Λ_2, removed);
|g| > ½ (treated by (c) of Prop. 3); the interval {−1} for s = 0 (W = 1, no change). All covered.

## 3. Attempts to refute (examples)
| Example | Outcome |
|---|---|
| E = {t: Kt∈F} | Exact: C(E,Λ) = max_r C(F,Λ_r), Λ_r = ((Λ∩(r+Kℤ))−r)/K (cross terms between classes vanish); checked to 10^{−15}. R does not increase, and k < 0 with large multiplicity for Λ_r give Kk for Λ, so D becomes at most 2D. No conflict |
| E a union of very many tiny intervals, or multi-scale | In Lemma J only the measure of {t∈[−1,1]: x+t/W∈E} enters. Adversarial E (n ≤ 512 cells, 1–3 scales, `lemmaJ_attack.py`, `lemmaJ_far.py`): the minimum of ε^{−1}∫_E\|H\|²+‖H‖² under Ĥ(0) = 1 grows as ε → 0 for D = 1, 2, also for distant scales; for D = 0 it agrees with Szegő's exact value (1+1/ε)^m, which tests the program; if all k < 0 are allowed it stays ≈ 1/(1−m) = 2 |
| μ(E) → 0 | G must blow up: two-point clusters give C ≥ 1/β(m), J one-point blocks in progression give (c/m)^{2(J−1)}. Consistent, no uniformity in m is claimed |
| Spectra in both half-lines, Λ_1 = −Λ_2, Λ_1 ⊂ ℕ | M(k) = 0 for k < 0, D = 0; M(k) = #{a+a' = k} ≤ k−1 is finite, but can be unbounded (pieces of Λ_1 symmetric about different points k_i/2, R ≤ 2), harmless by 2.2 |
| Λ_1 = N·{1,…,m}, grids | R(Λ_1) = m−1, so R is not bounded; C ≥ (c/μ(E))^{2(m−1)} is compatible with a bound that depends on R. With R(Λ_1) ≤ 1, R(Λ_2) ≤ 2 progressions in the union have ≤ 9 terms (P1, Prop. 10.3) |
| Infinite spectra | C(E,Λ) is the supremum over finite subsets, the bound is uniform over them, the hypotheses are hereditary. ok |
| 𝕋×ℤ/2, 𝕋×ℤ/3 | No order on the dual group; there Jensen's formula is not available, so Theorem 1 is not contradicted. The ℤ-analogue Λ_2 = Λ_1+r has D ≤ 1 and level β(m) |
| Pairs of Prop. B | large multiplicities at many scales on both sides (p = 13: 18 dyadic intervals on each side), so the bound of Theorem 1 depends on p. No conflict |
| Known results | μ(E) > ½ (P2), clusters and translates (P1), bounded Sidon constants (P3), essential spectrum ≥ β(m) (P1, Thm 1.6): all are upper bounds for C or compatible with a count at a level c_1 < β(m) |

## 4. Issues
**Fatal: none. No proof has a gap that I could find.** The following points concern wording or presentation. W1–W3 should be corrected before the sheet text of Section 9 is used.

**W1 (to be fixed, overclaim).** Sheet text (xvii)(b): "so the count cannot follow from the arithmetic of the pair alone"; similarly Section 6, item 2. Proposition B(a) refutes *one* arithmetic statement, (ARITH_R). It does not show that no argument
from the arithmetic of the pair can give the count. *Fix for (xvii)(b):* "so the arithmetic statement 'if all $|\hat g(r)|$ are small, then $\|g\|$ is small', from which the count would follow, is false." *Fix for Section 6, item 2:*
"The arithmetic statement (ARITH_R) about all states would suffice (Lemma A), but it is false for every R (Proposition B(a)). Other arithmetic statements are not excluded."
**W2 (to be fixed, conclusion wider than the proof).** Section 6, item 1, and sheet text (xvii)(a) draw a conclusion about splitting χ_E, but B(b) treats multipliers Φ with values in [0,1]. *Fix:* either add statement (S1) of 2.6 with its proof
(then the conclusion is right for sets), or write "for multipliers with values in [0,1]". In addition say: "The singular values found are ≥ min{m,1−m}/70, far below the level m that matters for the question."
**W3 (to be fixed, one word).** Sheet text (xvi)(a): "for all pairs whose differences of large multiplicity satisfy δL ≤ |k| ≤ L" must read "for all pairs whose *nonzero* differences k with M(k) > R satisfy δL ≤ |k| ≤ L for some L ≥ 1".
M(0) = #(Λ_1∩Λ_2) may be infinite and is harmless. Theorem 1(c) itself has "k ≠ 0".
**C1 (cosmetic).** Lemma A is a correct implication whose hypothesis is false for every R. In a paper it should be motivation for Proposition B, not a result. The report is open about this.
**C2 (cosmetic).** Sheet text (xvi)(b) does not say that the Λ^{(j)} are disjoint, Theorem 1 does. The statement is true without it: replace Λ^{(j)} by Λ^{(j)}∖⋃_{i<j}Λ^{(i)}; all hypotheses are hereditary. Add this sentence or the word "disjoint".
**C3 (cosmetic).** Lemma J, D ≥ 1: "the lowest of the D intervals for H_n" – if the negative frequencies of H_n meet fewer than D intervals, add arbitrary negative dyadic intervals first.
**C4 (cosmetic).** Remark 2′(ii): "for all pairs" means all pairs with R(Λ_1), R(Λ_2) ≤ R for this R; bad families with μ(E) near ½ are enough.
**C5 (cosmetic).** Section 5, "for every R' the number of dyadic intervals which contain some k < 0 with M(k) > R' tends to infinity": for R' < R one uses Theorem 1 with max{R,R'} and {M > R'} ⊃ {M > max{R,R'}}.
**C6 (suggestion).** In Lemmas A and E use Lemma P (J = 2) in place of P1, Theorem 1.7(b)⇒(a). Then nothing in the report depends on Nazarov's Corollary 3.5′, and the qualitative theorems have a complete elementary proof.

*Optional additions that I checked:* **(S1)** 2.6 (sets E with small Fourier coefficients and many singular values ≥ min{m,1−m}/70). **(S2)** the quantitative Lemma J (2.1) and the explicit bound exp{A·R²log(2R)·e^{A/μ(E)}} for separated spectra
(2.3); this answers in advance the question of a referee how the constants depend on the data. **(S3)** for D = 0 the proof works on every compact connected abelian group and for every order on the dual group: a finite set of positive
elements of an ordered group is mapped into ℕ by a homomorphism ℓ of the group it generates, and Jensen's formula is used in the variable θ of Σ_kĤ(k)e_k(x)e(ℓ(k)θ), then averaged over x. In 𝕋×ℤ/2 there is no order, as it has to be.

## 5. Does it answer the question of the sheet? Novelty and credit
**(1) The question.** Not in general, and the report says so. Nazarov asks for a bound F_R(μ(E)) for *all* pairs with R(Λ_1), R(Λ_2) ≤ R and all E of positive measure. Theorem 1 gives it for all E, but only for pairs whose differences of
multiplicity > R lie, on one side of 0, at at most D dyadic scales, and the bound depends on D. Theorem 2 gives it for μ(E) > 1/3 and pairs without large multiplicity at both k and −k. Together with P2 (μ(E) > ½, all pairs) the open part is:
μ(E) ≤ ½ and pairs with differences of unbounded multiplicity at unboundedly many scales on both sides of 0; moreover, a sequence of counterexamples with μ(E) ≥ m > 1/3 must have numbers k ≥ 1 with min{M(k),M(−k)} → ∞. The label "partial" is correct.
The class of Theorem 1 is substantial: for Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ the numbers M(k), k > 0, can be unbounded at infinitely many scales, and arbitrary B_2-sets are allowed, whose Sidon constants are not bounded; so neither P1 nor P3 contains it.
**(2) Novelty and credit (short search, 29 December 2026; web search and full texts where available).** No result on unions of two spectra with (3.1) and a bound in terms of μ(E) was found, also not for separated spectra. Sources read:
- J. J. F. Fournier, J. Math. Anal. Appl. 42 (1973), 255–270, Section 3, Theorem 6. The scanned text that I could read has a gap in the statement and lacks the proof. It confirms: Hadamard gaps n_{k+1} ≥ (1+δ)n_k, a set E of positive
  measure, a constant C that depends on δ, a second constant K, and the hypothesis ‖P‖_2 ≤ ‖F‖_2 (Remark 6 there asks whether it can be dropped). This agrees with the quotation in the report; that K depends on E and that the proof uses
  duality I take from the report. It is the closest older statement for Λ_1 ⊂ ℕ, Λ_2 ⊂ −ℕ, and it does not give a bound for all frequencies in terms of μ(E).
- K. E. Hare, *Strict-2-associatedness for thin sets*, Colloq. Math. 56 (1988), 367–381 (cited in P2, not in this report): gives constants in Miheev's theorem, but they depend on the set S itself (degree of a trigonometric
  polynomial close to 1_S; a neighbourhood V with m(S∖(S−v)) < δ), not only on m(S). I checked this in the text, because a search engine summary claims the contrary; so it does not answer the weak form of N132.
- J. J. F. Fournier, Colloq. Math. 51 (1987), 119–129 (uniformizable Λ(2)-sets): Theorem 2 is qualitative, for each set separately; no constant in terms of its measure.
- M. Saucedo, S. Tikhonov, arXiv:2603.21950: Theorem 1.4 needs Λ ⊂ ℝ_+, Theorem 3.1 (two-sided) concerns functions vanishing on an open set; quoted correctly. The averaging of Theorem 1 may be of interest for the two-sided case there.
- Jensen's inequality for semibounded spectra and the theorem on two constants: standard; I saw both in V. P. Havin's lecture notes *On the uncertainty principle in harmonic analysis*, not in the book of Havin and Jöricke that the report cites.
New as far as I can tell: the use of the averaged product g (one function for all bad directions at once) together with Jensen's formula, the removal of dyadic scales in Lemma J, the threshold 1/3, and the transfer of the grids to ℤ.
The count by Hilbert–Schmidt norms and the expansion step are Nazarov's; the report says so.

## 6. The five attack points of the task, in one line each
1. *Lemma J and the induction:* all constants depend on J, R, D, μ(E) only; distant scales and huge M(k), k > 0, are harmless (2.1, 2.2, 2.7). 2. *Small or fine sets E, E = {Kt∈F}:* no conflict (Section 3, rows 1–3).
3. *Infinite spectra, both half-lines, Λ_1 = −Λ_2, N·{1,…,m}, grids:* no conflict (Section 3, rows 4–6). 4. *Proposition B:* confirmed in exact integer arithmetic; compactness fails, also for sets E (2.6).
5. *Known results on the sheet:* compatible (Section 3, last row).

## 7. Programs (`n132_audit_code/`, written for this audit, outputs in the .txt files of the same name)
`propB_exact.py` (Prop. B(a) with the actual integers, rational arithmetic), `propB_large.py` (p = 173, 251; blocks, entries and singular values for B(b)), `sets_S1.py` (random sets for S1), `lemmaJ_attack.py`, `lemmaJ_far.py`
(adversarial E against Lemma J), `lemmaJ_steps.py` (inequalities inside Steps 1 and 2), `theorem1_tests.py` (E = {Kt∈F}; D = 0 with large M(k), k > 0), `check_props.py` (F1–F3, Props. 3, 4, D, example of C), `check_case_e.py`
(case (e), Remarks (iii), (v)), `check_sec41.py` (Section 4.1), `check_tools.py`. Numerics are support only; the verdicts rest on the line-by-line reading and on Section 2.
*Not checked:* Nazarov's Corollary 3.5′ itself (used only for the explicit bound in 2.3), the working log and the earlier program `arith_counterexample.py` (not part of the claims), literature that is not on the web.
