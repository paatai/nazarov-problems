Curated by Paata Ivanisvili

# N052(a), N047: Theorem Z and Corollary Z′, blind reconstruction

Started: Wednesday 30 December 2026, 00:28 PT. Finished: the same day, 01:12 PT. Statements: blind_inputs/n052_Z_blind_statements.md, md5 27871a9727172c6329ac380d16df8b7c.

## Status table (final)

| Claim | Verdict | Level | Where |
|---|---|---|---|
| Theorem Z, old range (n = 2, or n ≥ d−3, or d ≤ 11) | PROVED | 1 | Sections 1–6 |
| Theorem Z, all good pairs (extended statement, md5 2ff52306018976f25dce733d0b4408df) | PROVED (positivity of the multipliers for good pairs is Lemma 7; the rest of the proof does not change) | 1 | Section 7 |
| Corollary Z′ (old range and good pairs) | PROVED | 1 | Section 8 |

*Main idea.* (1) For fixed κ < 2 the exponent s+κ/2 stays away from the integers as s ↓ n; so the identity gives a bound for the densities that is uniform in s, and a limit measure μ at s = n that is (n+1)-dimensional at typical points. (2) The accumulated far field forces the zooms of μ at typical points into (n+1)-planes; an entropy (Fisher information) count then shows that typical zooms are uniform measures on (n+1)-planes. (3) A uniform charge on an (n+1)-plane cannot be in equilibrium: virial identity and the trace sign of ∇K_n (Earnshaw).
*Quoted, not proved again.* From [T]: Theorem 7, the text of Section 3.3, Lemmas `lower`, `sf`, `moll`, `limit`, Lemma 6.1, the countable family of Section 6.2, Prop. 7.2. Standard facts: rising sun lemma, weak type (1,1) of the maximal function on ℤ, compactness of measures. The constants are not explicit (two compactness arguments); η depends on n and d only.
*Order of the constants.* κ → η_κ → A_0 → C_κ (Prop. A); then the limit j → ∞; then for the limit measure: T → ∞ for fixed (A, δ, η); in Section 6 first j → ∞ for fixed A, then A → ∞.

Sources opened: the two statements files; the text `paper/reflectionless-cubic-identity/main.tex` (allowed). Not opened: audits, sweep reports, recheck folder, targets/riesz-random-zoom. Earlier tasks of the reader in this run: constructor C for the Riesz transform task (folder riesz-all-dimensions-3) and blind reader for N060; no file of those tasks was opened for this report.

## 0. Plan (first note, 30 December)

[T] = the allowed text `paper/reflectionless-cubic-identity/main.tex`. k = n+1, D_r(x) = r^{−k}ν(B(x,r)), ν = χμ.
*Step 1 (uniform estimate).* For a fixed κ ∈ (0,2) and s ↓ n the exponent σ = s+κ/2 stays away from the integers. So the absorption constant of [T], Section 6–7 is uniform in s near n; Proposition 7.2 (qualitative finiteness, s not an integer) turns it into ∫∫θ_ν(x,r)²r^{−κ}dr/r dν ≤ C_κ with C_κ independent of s.
*Step 2 (limit).* If the theorem fails for s_j ↓ n, normalized measures converge to a nonzero 1-nice μ, reflectionless for the n-Riesz transform, with the estimate of Step 1 for every κ < 2. So μ is typically (n+1)-dimensional at small scales. (Planes of dimension n are excluded by Step 1.)
*Step 3 (Earnshaw).* div_V K_n(v) = [(m−n−1)|v_V|²+m|v_{V⊥}|²]/|v|^{n+3} ≥ 0 on every linear space V of dimension m ≥ n+1. Zoom at typical points of μ: the far field confines the zoomed measure to an (n+1)-plane V, the field is constant on the support, but its divergence on V is at least |S^n|·(density) > 0. Contradiction.
*Corollary Z′.* From Theorem Z as in Eiderman–Nazarov.

*Extended statement* (blind_inputs/n052_Z2_blind_statements.md, md5 2ff52306018976f25dce733d0b4408df, all good pairs): Section 7.

## 1. Conventions and the constant field

2 ≤ n ≤ d−2, k = n+1 ≤ d−1, and n = 2 or n ≥ d−3 or d ≤ 11 (until Section 7). s ∈ [n,n+½]. C, c > 0 depend only on n, d and fixed cut-offs, **not on s**. θ_μ(x,r) = r^{−s}μ(B(x,r)); χ ∈ C_c^∞(B(0,2)), 0 ≤ χ ≤ 1, χ = 1 on B(0,1); ℓ(ρ) = 1+log⁺(1/ρ). For μ 1-nice: ∫_{|y−x|<ρ}|x−y|^{1−s}dμ ≤ Cρ, ∫_{|y−x|≥ρ}|x−y|^{−s−1}dμ ≤ C/ρ (dyadic shells). From [T] I use: Theorem 7 (`identity`), Lemmas `lower`, `sf`, `moll`, `limit`, Lemma 6.1, Proposition 7.2.

**Lemma 1.** Let μ be 1-nice and reflectionless for s, and ∫_{B(0,R)}∫_0^1θ_μ(x,r)dr/r dμ(x) < ∞ for all R. Then
(i) T(x) = ∫[K_s(x−y)−K_s(−y)1_{|y|>1}]dμ(y) converges absolutely and T(x) = c (a constant vector) for μ-a.e. x.
(ii) |∫_{|y−z|<ρ}K_s(z−y)dμ(y)| ≤ C for μ-a.e. z and all ρ > 0.
(iii) V = K_s∗(χμ) satisfies |V(x)−V(z)| ≤ C|x−z|ℓ(|x−z|) for μ-a.e. x, z ∈ B(0,2).
*Proof.* (i) Absolute convergence: ∫_{|y−x|<1}|x−y|^{−s}dμ ≤ C(1+∫_0^1θ_μdr/r), and the differences at infinity are O(|y|^{−s−1}). For f Lipschitz with compact support and ∫f dμ = 0 all integrals in the definition can be separated, and ⟨R(fμ),1⟩_μ = −∫fT dμ. So T is constant μ-a.e.
(ii) Let z ∈ supp μ, T(z) = c. Let R = 4^iρ with the smallest i ≥ 0 such that μ(B(z,4R)) ≤ 4^{s+1}μ(B(z,R)); it exists since 0 < μ(B(z,ρ)), μ(B(z,4^jρ)) ≤ (4^jρ)^s. For j < i, μ(B(z,4^jρ)) ≤ 4^{−(s+1)(i−j)}R^s, so ∫_{ρ≤|y−z|<R}|z−y|^{−s}dμ ≤ CΣ_{j<i}4^{−(i−j)} ≤ C. Let f = 1 on B(z,R), f = 0 off B(z,2R), |∇f| ≤ 1/R, and K_{s,R}(v) = v·max(|v|,R)^{−s−1}. Write T = T_R+G with K_{s,R} in T_R and G(y) = ∫(K_s−K_{s,R})(y−v)dμ(v), a kernel supported in |y−v| < R. Then |T_R(y)−T_R(z)| ≤ CR∫(R+|v−z|)^{−s−1}dμ(v) ≤ C for |y−z| ≤ 2R, and, the kernel being odd, |∫fG dμ| ≤ ½∬|f(y)−f(v)||y−v|^{−s}1_{|y−v|<R}dμdμ ≤ (C/R)·R·μ(B(z,3R)) ≤ C∫f dμ. Since ∫fT dμ = c∫f dμ, |c−T_R(z)| ≤ C, that is |G(z)| ≤ C. The integral in (ii) differs from G(z) by at most R^{−s}μ(B(z,R))+∫_{ρ≤|y−z|<R}|z−y|^{−s}dμ ≤ C.
(iii) Let ρ = |x−z|. As T(x) = T(z), V(x)−V(z) = ∫[K_s(x−y)−K_s(z−y)](χ(y)−χ(x))dμ(y). The part |y−x| ≥ 2ρ is ≤ Cρ∫_{|y−x|≥2ρ}|x−y|^{−s−1}min(1,|x−y|)dμ ≤ Cρℓ(ρ). For |y−x| < 2ρ write χ(y)−χ(x) = [χ(y)−χ(z)]+[χ(z)−χ(x)] in the term with z; the differences χ(y)−χ(x), χ(y)−χ(z) give ≤ C∫|·−y|^{1−s}dμ ≤ Cρ, and the last one gives ≤ Cρ|∫_{|y−x|<2ρ}K_s(z−y)dμ(y)| ≤ Cρ by (ii) (B(x,2ρ) and B(z,ρ) differ by a part of B(z,3ρ)∖B(z,ρ), of mass ≤ Cρ^s). ∎

## 2. An estimate that is uniform as s ↓ n

For κ > 0 let h_κ(ν) = ∫∫_0^∞θ_ν(x,r)²r^{−κ}dr/r dν(x).

**Proposition A.** Let 0 < κ < 2 and η_κ = min{½,(2−κ)/4}. There is C_κ = C(n,d,κ) such that h_κ(χμ) ≤ C_κ for every s ∈ (n,n+η_κ] and every 1-nice reflectionless measure μ for the exponent s.
*Proof.* s′ = s+κ, σ = s+κ/2. Then κ < 2(k−s), s′ < n+2 ≤ d, and σ ∈ Σ_κ := [n+κ/2, n+½+κ/4], a compact subset of (n,n+1): this is why the constants do not blow up. Let ν = χμ, D_r(x) = r^{−σ}ν(B(x,r)), H = h_κ(ν) = ∫∫D_r²dr/r dν. By [T], Prop. 7.2 (s is not an integer), **H < ∞**. By the Cauchy–Schwarz inequality ∫_0^1θdr/r ≤ (κ^{−1}∫_0^1θ²r^{−κ}dr/r)^{1/2}, so Lemma 1 applies (use Prop. 7.2 also for χ(·/R)μ).

*Step 1 (multipliers).* In [T], Lemma `lower`, one can take β_l(ξ) ≥ c_l min{ξ²,|ξ|^{−d}} with c_l = c(n,d,κ,l) for all s ∈ [n,n+η_κ]. Indeed ξ Im k_l(ξ) is positive and continuous on [n,n+η_κ]×(0,∞) by Theorem 7(c) (s ≤ 3 if n = 2; s′ ≥ d−3 if n ≥ d−3; or d ≤ 11), and the expansions in that proof are uniform in s: Stirling's formula for ξ → ∞; for ξ → 0 the numbers a_l+M_1, a_l+M_2, a_l+M_1+M_2 stay in a compact subset of (0,∞), a_0 = −½+κ/4 ∈ (−½,0) is fixed, and the limit of Ξ_l/η is positive and continuous in s. So the constant in Lemma `sf` depends only on n, d, κ, φ, Y.

*Step 2 (square functions).* Let φ ∈ C_c^∞(0,∞), ∫φ(t)t^{σ−1}dt = 0, Y a spherical harmonic, S_rν(x) = r^{−σ}∫φ(|y−x|/r)Y((y−x)/|y−x|)dν(y). *Claim:*
(2.1) ∫∫_0^∞|S_rν|²dr/r dν ≤ C_{φ,Y,κ}J, J = ½∬K_{s′}(x−z)·[V(x)−V(z)]dν(x)dν(z), |J| ≤ C_κH^{1/2}.
By Lemma 1(iii) |J| ≤ C∬|x−z|^{1−s′}ℓ(|x−z|)dνdν ≤ C∫∫_0^8r^{1−κ/2}ℓ(r)D_r(x)dr/r dν(x) ≤ CH^{1/2}(ν(ℝ^d)∫_0^8r^{2−κ}ℓ(r)²dr/r)^{1/2}. For the first inequality let ν_ε = ν∗ϖ_ε. By Lemmas `sf` and `moll` the left side of (2.1) for ν_ε is at most C_{φ,Y,κ}(J⁰_ε+C(s)Ω_ε), and Ω_ε → 0 along a sequence ε_i → 0, because ∫_0^∞Ω_εdε/ε = C(s)H < ∞. Here J⁰_ε = ½∬K_s(a−b)·[F_ε(a)−F_ε(b)]dνdν, F_ε = L_ε∗ν, where L_ε = K_{s′}∗ϖ_ε∗ϖ_ε is odd and bounded, |L_ε(v)| ≤ C(s)|v|^{−s′}, L_ε → K_{s′} off 0. As ∬|a−b|^{−s}dνdν < ∞, J⁰_ε = ∫F_ε·V dν = ½∬L_ε(x−z)·[V(x)−V(z)]dνdν → J by dominated convergence. Since ν_ε → ν weakly and S_rν_ε → S_rν locally uniformly in (x,r), (2.1) follows.

*Step 3 (compactness).* Suppose that the proposition fails: s_j ∈ (n,n+η_κ], ν_j = χμ_j, H_j → ∞, s_j → s_∞, σ_j → σ_∞ ∈ Σ_κ. Let P_j be the probability measure H_j^{−1}D_r(x)²dν_j(x)dr/r. For a measure ν and M ≥ 1
(2.2) ∫_{B(y,Mr)∩supp ν}dν(x)/ν(B(x,r)) ≤ CM^d (cover B(y,Mr) by CM^d balls B_i of radius r/2; B_i ⊂ B(x,r) for x ∈ B_i).
Call (x,r) *good* if (a) D_t(x) ≤ A_0(t/r)^{1/4}D_r(x) for all t ≥ r, and (b) the set G of the y ∈ B(x,r) with D_t(y) ≤ A_0(r/t)^{1/4}D_r(x) for all t ∈ (0,r] has ν(G) ≥ ½ν(B(x,r)). If (a) fails, D_r(x)² ≤ CA_0^{−2}∫_r^∞(r/t)^{1/2}D_t(x)²dt/t; by Fubini's theorem this has P_j-probability ≤ CA_0^{−2}. If (b) fails, D_r(x)² ≤ CA_0^{−2}∫_0^{2r}(t/r)^{1/2}D_t(y)²dt/t for y ∈ B(x,r)∖G; take the mean over these y and use (2.2): again the probability is ≤ CA_0^{−2}. Fix A_0 = A_0(d) such that good pairs have probability ≥ ½.
Let (φ_i,Y_i)_{i≥1} be the countable family of [T], Section 6.2, S^i_r = S^{i,σ}_r, and Φ_N(x,r) = [D_r(x)²ν(B(x,r))]^{−1}Σ_{i≤N}∫_{B(x,Nr)}∫_{r/N}^{Nr}|S^i_tν(y)|²dt/t dν(y). By (2.2) and (2.1) ∫Φ_NdP_j ≤ C_NH_j^{−1}Σ_{i≤N}∫∫|S^i_tν_j|²dt/t dν_j ≤ C_NH_j^{−1/2} → 0. So there are N_j → ∞ and good pairs (x_j,r_j) with Φ_{N_j}(x_j,r_j) → 0. Put λ_j(F) = ν_j(x_j+r_jF)/ν_j(B(x_j,r_j)). Then λ_j(B(0,1)) = 1; λ_j(B(0,t)) ≤ A_0t^{σ_j+1/4} for t ≥ 1; there is G_j ⊂ B(0,1) with λ_j(G_j) ≥ ½ and λ_j(B(y,t)) ≤ A_0t^{σ_j−1/4} for y ∈ G_j, t ≤ 1; and Σ_{i≤N_j}∫_{B(0,N_j)}∫_{1/N_j}^{N_j}|S^i_tλ_j|²dt/t dλ_j = Φ_{N_j}(x_j,r_j) → 0. A subsequence converges weakly to λ with λ(B̄(0,1)) ≥ 1 and S^{i,σ_∞}_tλ(y) = 0 for all i, all t > 0, y ∈ supp λ. By [T], Lemma 6.1, and σ_∞ ∉ ℤ, λ = aδ_p, a ≥ 1, |p| ≤ 1. For small ϱ and large j we have λ_j(B(0,1)∖B(p,ϱ)) < ½, so G_j meets B(p,ϱ) and λ_j(B(p,ϱ)) ≤ A_0(2ϱ)^{σ_j−1/4}. Hence a ≤ A_0(2ϱ)^{σ_∞−1/4} for all small ϱ, a contradiction. ∎
(For s = n the proposition is false: H = ∞ for planes. The qualitative input H < ∞ of [T], Prop. 7.2, is what excludes them.)

## 3. The limit measure

Suppose that Theorem Z fails for (n,d): there are s_j ↓ n and nonzero 1-nice reflectionless μ_j for s_j. After multiplication by a constant, a translation and a dilation sup_{x,r}r^{−s_j}μ_j(B(x,r)) = 1 and μ_j(B(0,1)) ≥ ½. A subsequence converges weakly to a measure μ.

**Lemma 2.** (a) μ(B(x,r)) ≤ r^n for all x, r, and μ(B̄(0,1)) ≥ ½. (b) ∫_{B(0,R)}∫_0^1[r^{−n}μ(B(x,r))]²r^{−κ}dr/r dμ(x) < ∞ for all R > 0 and κ ∈ (0,2). (c) T(x) = ∫[K_n(x−y)−K_n(−y)1_{|y|>1}]dμ(y) converges absolutely and equals a constant for μ-a.e. x.
*Proof.* (a) is clear. (b) R^{−s_j}μ_j(R·) is 1-nice and reflectionless, so by Proposition A h_κ(χ·R^{−s_j}μ_j(R·)) ≤ C_κ for large j. Let ϑ ∈ C_c(B(0,1)), 0 ≤ ϑ ≤ 1, ϑ = 1 on B(0,½). The functions (x,r) ↦ ∫ϑ((y−x)/r)dν_j(y) converge locally uniformly on ℝ^d×(0,∞); so the bound passes to the limit for ε ≤ r ≤ 1/ε, then for all r. (c) μ is reflectionless for K_n by [T], Lemma `limit`; use (b) and Lemma 1(i) with s = n. ∎
**From now on s = n, and only (a), (b), (c) are used.** Goal: a contradiction.

## 4. Typical pairs and the far field

*Notation.* B_0 = B(0,R_0), R_0 ∈ (2,3), μ(∂B_0) = 0; ν = μ⌞B_0, |ν| = ν(ℝ^d) ≥ ½; E = mean over x with respect to ν/|ν|. For t ≥ 0
D_t(x) = e^{kt}μ(B(x,e^{−t})), L_t(x) = 1+∫_0^tD_τ(x)dτ; D_τ ≤ e^kD_{τ′} if τ−1 ≤ τ′ ≤ τ.
P_T: x has the law ν/|ν|, t is uniform on [0,T], independent. A property of pairs (x,t) is *typical* if the P_T-probability that it fails tends to 0 as T → ∞. Finitely many typical properties are typically satisfied together.

(4.1) For every ε > 0, ∫D_t²dν ≤ C_εe^{εt}. Indeed Lemma 2(b) with κ = 2−ε says ∫_0^∞e^{−εt}∫D_t²dν dt < ∞, and D_t ≤ e^kD_τ for τ ∈ [t−1,t].
(4.2) *Recentring.* If 𝒢 is typical, A ≥ 1 and η > 0, then it is typical that μ{y ∈ B(x,Ae^{−t}): (y,t) ∉ 𝒢} ≤ ημ(B(x,e^{−t})). Proof: for θ > 0, up to an event of probability o(1)+ν(B_0∖B(0,R_0−θ))/|ν|, B(x,Ae^{−t}) ⊂ B_0; there use Markov's inequality, Fubini's theorem and (2.2). Then θ → 0.
(4.3) Y_t := log L_t(x) is nondecreasing in t, and EY_T/T → 0: E L_T ≤ 1+∫_0^T(E D_τ²)^{1/2}dτ ≤ C_εe^{εT} for every ε; use Jensen's inequality.

**Lemma 3.** For every δ > 0 it is typical that
(4.4) ∫_0^te^{−h/2}D_{t−h}(x)dh ≤ δL_t(x) and ∫_0^∞e^{−h/2}D_{t+h}(x)dh ≤ δL_t(x).
Consequently D_t(x) ≤ CδL_t(x) typically.
*Proof.* D_τ = L_τY′_τ. The first integral is ≤ L_t∫_0^te^{−h/2}Y′_{t−h}dh, and (1/T)∫_0^T∫_0^te^{−h/2}Y′_{t−h}dh dt ≤ 2Y_T/T; use (4.3) and Markov's inequality. For the second one suppose first that
(4.5) Y_{t+h} ≤ Y_t+h/4 for all h > 0.
Then it is ≤ L_t∫_0^∞e^{−h/4}Y′_{t+h}dh, and E(1/T)∫_0^T∫_0^∞e^{−h/4}Y′_{t+h}dh dt ≤ (1/T)∫_0^∞e^{−h/4}E Y_{T+h}dh ≤ 4ε+C_ε/T for every ε > 0; so by Markov's inequality it is typically ≤ δL_t. It remains to show that (4.5) is typical. Let t ≤ T and let (4.5) fail with h. If h > T, then Y_τ > τ/8 for τ = t+h ≥ T. Since Y is monotone and P(Y_{i+1} > i/8) ≤ e^{−i/8}E L_{i+1} ≤ Ce^{−i/16}, the probability that such a τ ≥ T exists tends to 0. If h ≤ T, then t lies in {t ∈ [0,2T): Y_{t′}−Y_t > (t′−t)/4 for some t′ ∈ (t,2T]}; by the rising sun lemma this set has measure ≤ 4Y_{2T}, and E Y_{2T}/T → 0. ∎

*Trace signs (Earnshaw).* With v̂ = v/|v|: ∇K_n(v) = |v|^{−k}(Id−k v̂⊗v̂), an even function of v. For a linear subspace W of ℝ^d, tr_W∇K_n(v) = |v|^{−k}(dim W−k|v̂_W|²). Hence
(4.6) dim W = k: tr_W∇K_n(v) = k|v_{W^⊥}|²|v|^{−k−2} ≥ 0; dim W = k+1: tr_W∇K_n(v) ≥ |v|^{−k}.
Let λ be a measure, a > 0, 𝓛 = ∫_{|v|≥a}|v|^{−k}dλ(v) ∈ (0,∞), M = ∫_{|v|≥a}∇K_n(v)dλ(v), a symmetric matrix, |M| ≤ k𝓛. By (4.6) with dim W = k+1 ≤ d at most k eigenvalues of M satisfy |·| ≤ 𝓛/(2k+2). Let V(M) be spanned by eigenvectors for the k eigenvalues of smallest absolute value. Then with V = V(M)
(4.7) |Π_{V^⊥}w| ≤ (2k+2)𝓛^{−1}|Mw| for all w ∈ ℝ^d, MΠ_V = Π_VM, tr_VM ≥ 0.

**Lemma 4 (near planarity).** For A ≥ 1 and η > 0 it is typical that there is a k-dimensional linear subspace V with μ{y ∈ B(x,Ae^{−t}): |Π_{V^⊥}(y−x)| > ηe^{−t}} ≤ ημ(B(x,e^{−t})).
*Proof.* Let r = e^{−t}, 𝓛 = ∫_{|v−x|≥r}|v−x|^{−k}dμ(v), M = ∫_{|v−x|≥r}∇K_n(v−x)dμ(v). First, L_t(x) ≤ C𝓛 typically: 𝓛 ≥ ∫_{r≤|v−x|<1}|v−x|^{−k}dμ = D_0(x)+k∫_0^tD_τ(x)dτ−D_t(x) (layer-cake formula), 𝓛 ≥ 5^{−k}(μ(B̄(0,1))−r^n) ≥ c for t ≥ C, and D_t ≤ ½L_t typically.
Let x and y ∈ B(x,Ar) satisfy (4.4) with a number δ, and let T(x) = T(y). Then 0 = T(y)−T(x) = ∫[K_n(y−v)−K_n(x−v)]dμ(v).
• The part |v−x| < 2Ar is at most ∫_{|v−y|<3Ar}|y−v|^{−n}dμ+∫_{|v−x|<2Ar}|x−v|^{−n}dμ ≤ C_Ar Σ_{z∈{x,y}}[∫_0^∞e^{−h}D_{t+h}(z)dh+∫_0^{C_A}D_{t−h}(z)dh] ≤ C_Aδr(L_t(x)+L_t(y)), because ρ^{−n}μ(B(z,ρ)) = ρD_τ(z) for ρ = e^{−τ}.
• The part |v−x| ≥ 2Ar is M(y−x) up to the errors C_Ar∫_{r≤|v−x|<2Ar}|v−x|^{−k}dμ ≤ C_Ar∫_0^{C_A}D_{t−h}(x)dh ≤ C_AδrL_t(x) and, by Taylor's formula, C_Ar²∫_{|v−x|≥r}|v−x|^{−k−1}dμ ≤ C_Ar²(1+∫_0^te^τD_τ(x)dτ) = C_Ar(e^{−t}+∫_0^te^{−h}D_{t−h}(x)dh) ≤ C_Ar(e^{−t}+δ)L_t(x).
• L_t(y) ≤ C_AL_t(x), because B(y,e^{−τ}) ⊂ B(x,(1+A)e^{−τ}) for τ ≤ t.
So |M(y−x)| ≤ C_A(δ+e^{−t})rL_t(x), and by (4.7) |Π_{V^⊥}(y−x)| ≤ C_A(δ+e^{−t})r with V = V(M). By Lemma 3, Lemma 2(c) and (4.2), typically this holds for all y ∈ B(x,Ar) outside a set of measure ≤ ημ(B(x,r)); choose δ small and t large. ∎

## 5. Typical zooms are uniform on k-planes

For x ∈ B_0∩supp μ and r = e^{−t} let ω_{x,t}(F) = ν(x+rF)/ν(B(x,r)). (Typically this is, on every fixed ball, the same as with μ in place of ν.)

(5.1) *Tightness.* Let 𝒲_K be the set of the measures ω with ω(B(0,1)) ≤ 1 ≤ ω(B̄(0,1)) and ω(B(0,2^i)) ≤ K2^{(d+1)i}, i ≥ 0; it is compact in the weak topology. Then P_T(ω_{x,t} ∉ 𝒲_K) ≤ C/K for all T. Indeed ν{x: ν(B(x,Ar)) > K′ν(B(x,r))} ≤ CA^d|ν|/K′: cover B_0 by balls B_j of radius r/2 such that the concentric balls of radius (A+1)r have overlap ≤ CA^d; if B_j contains such an x, then ν(B_j) ≤ ν(B(x,r)) < ν(B(x,Ar))/K′. Sum over A = 2^i, K′ = K2^{(d+1)i}. In the same way
(5.2) ν{x: ν(B(x,r/e)) < e^{−K}ν(B(x,r))} ≤ Ce^{−K}|ν|.
*Entropy.* Let g_ρ(y) = (2πρ²)^{−d/2}e^{−|y|²/2ρ²}, f_ρ = ν∗g_ρ, 𝓗(ρ) = ∫f_ρ log f_ρdy, I(ρ) = ρ²∫|∇f_ρ|²/f_ρdy. Since ∂_ρf_ρ = ρΔf_ρ and |∇log f_ρ| ≤ C_ρ(1+|y|), −ρ𝓗′(ρ) = I(ρ), so ∫_0^TI(e^{−t})dt = 𝓗(e^{−T})−𝓗(1). By Jensen's inequality 𝓗(ρ) ≤ |ν|log(|ν|^{−1}∫f_ρ²dy), and by (4.1) ∫f_ρ²dy = ∬g_{√2ρ}(x−x′)dνdν ≤ Cρ^{−d}Σ_{i≥0}e^{−4^i/16}∫ν(B(x,2^iρ))dν(x) ≤ C_ερ^{k−d−ε}. Hence
(5.3) limsup_{T→∞}(T|ν|)^{−1}∫_0^TI(e^{−t})dt ≤ d−k.
Now −ρ∇f_ρ(y)/f_ρ(y) = ∫((y−x′)/ρ)g_ρ(y−x′)dν(x′)/f_ρ(y). Let ξ be a standard Gaussian vector in ℝ^d, independent of (x,t). Then x+ρξ has the density f_ρ/|ν|, so I(e^{−t})/|ν| = E|b(ω_{x,t},ξ)|² with
b(ω,ξ) = ∫(ξ−v)e^{−|ξ−v|²/2}dω(v)/∫e^{−|ξ−v|²/2}dω(v), continuous in ω ∈ 𝒲_K.
So (5.3) reads limsup_T E_{P_T}|b(ω_{x,t},ξ)|² ≤ d−k.

**Proposition 5.** Let 𝒬 be the set of the measures |B^k|^{−1}ℋ^k⌞V, V a k-dimensional linear subspace, |B^k| the volume of the unit ball of ℝ^k. For every weak neighbourhood 𝒰 of 𝒬 the property ω_{x,t} ∈ 𝒰 is typical.
*Proof.* Let T_i → ∞. By (5.1), along a subsequence the laws of ω_{x,t} under P_{T_i}, restricted to 𝒲_K, converge weakly to measures Q_K for all K ∈ ℕ; Q_K increases to a probability measure Q. *Q-a.e. ω is carried by a k-dimensional linear subspace V:* the set of the ω ∈ 𝒲_K with ω{|v| < A, |Π_{V^⊥}v| > η} ≤ η for some V is closed; by Lemma 4 it has full Q_K-measure; let η → 0, A → ∞. For such ω write ξ = ξ_V+ξ_⊥. The Gaussian factorizes, so b(ω,ξ) = ξ_⊥+b_V(ω,ξ_V) with b_V ∈ V given by the same formula in V, and E|b(ω,ξ)|² = d−k+E|b_V(ω,ξ_V)|². By (5.3) and Fatou's lemma ∫E|b(ω,ξ)|²dQ_K(ω) ≤ d−k for all K, hence also for Q. So for Q-a.e. ω, b_V(ω,·) = 0 a.e. on V: the function z ↦ ∫e^{−|z−v|²/2}dω(v) is constant on V. As the Fourier transform of a Gaussian has no zeros, ω = aℋ^k⌞V, and a|B^k| = 1. So Q(𝒬) = 1 for every limit law Q. ∎

## 6. Two-sided control and the contradiction

**Lemma 6.** It is typical that
(6.1) D_{t+h}(x) ≤ 3e^{|h|/2}D_t(x) for all h ≥ −t.
*Proof.* Define D_τ(x) = e^{kτ}μ(B(x,e^{−τ})) also for −1 ≤ τ < 0. Let 𝒱_t(x) = sup_{0≤h≤1}|log D_{t+h}(x)−log D_t(x)|, t ≥ −1, typically equal to sup_{0≤h≤1}|kh+log ω_{x,t}(B(0,e^{−h}))|. For ω ∈ 𝒬, ω(B(0,ϱ)) = ϱ^k; since monotone functions that converge to a continuous one converge uniformly, Proposition 5 gives 𝒱_t → 0 in P_T-probability. Moreover 𝒱_t ≤ 2k+log[μ(B(x,e^{−t}))/μ(B(x,e^{−t−1}))], so by (5.2) (which holds for μ in place of ν, too) the P_T-distribution of 𝒱_t has exponential tails, uniformly in T. So E_{P_T}𝒱 → 0. For |h| ≤ m, t+h ≥ 0: |log D_{t+h}−log D_t| ≤ Σ_{|i|≤m, t+i≥−1}𝒱_{t+i}. By the weak type (1,1) inequality for the maximal function on ℤ, applied to i ↦ 𝒱_{τ+i}(x), −1 ≤ τ+i ≤ 2T, τ ∈ [0,1), the P_T-probability that Σ_{|i|≤m, t+i≥−1}𝒱_{t+i} > (2m+1)/100 for some integer m ≤ T is ≤ (C/T)∫_{−1}^{2T}E𝒱_tdt → 0. So typically
(6.2) |log D_{t+h}(x)−log D_t(x)| ≤ |h|/50+1/20 for −t ≤ h ≤ T.
This is (6.1) for h ≤ T. For h > T: by (4.1) P(D_i > e^{i/16}) ≤ e^{−i/8}E D_i² ≤ Ce^{−i/16}, so with probability → 1, D_τ(x) ≤ e^{k+τ/16} for all τ ≥ T. By (6.2) with h = −t, typically D_t(x) ≥ D_0(x)e^{−1−T/50} ≥ e^{−1−T/16}, since D_0 > 0 on supp μ. So D_{t+h}/D_t ≤ e^{k+1+(t+h+T)/16} ≤ e^{k+1+3h/16} ≤ e^{h/2} for large T. ∎

*Choice of the zooms.* Let c_0 be the constant value of T (Lemma 2(c)). Call y *regular at time t* if the integral T(y) converges absolutely, T(y) = c_0, and (6.1) holds at (y,t). By Lemmas 3 and 6, Proposition 5 and (4.2) there are x_j ∈ supp μ and t_j → ∞, r_j = e^{−t_j}, such that with D̄_j = D_{t_j}(x_j)/|B^k|, ω_j(F) = μ(x_j+r_jF)/(r_j^kD̄_j):
(α) ω_j → ℋ^k⌞V_∞ weakly, V_∞ a k-dimensional linear subspace;
(β) x_j is regular at time t_j, and G_j = {y: x_j+r_jy is regular at time t_j} satisfies ω_j(B(0,A)∖G_j) → 0 for every A;
(γ) L_{t_j}(x_j)/D̄_j → ∞ (Lemma 3), and D_0(x_j) ≥ c′ > 0; so by (6.1) with h = −t_j, r_j/D̄_j ≤ Cr_j^{1/2} → 0.
K_n is homogeneous of degree −n = 1−k; so T(x_j+r_jy) = T(x_j+r_jz) means
(6.3) ∫[K_n(y−v)−K_n(z−v)]dω_j(v) = 0 (absolutely convergent) for all y, z ∈ G_j.
By (6.1) at x_j+r_jy and at x_j, for y ∈ (G_j∩B(0,1))∪{0} and h ≥ −t_j: ω_j(B(y,e^{−h})) = e^{−kh}D_{t_j+h}(x_j+r_jy)/D̄_j ≤ Ce^{−kh+|h|/2}. Hence, with C independent of A, j and ϱ ∈ (0,1],
(6.4) ∫_{|v−y|<ϱ}|y−v|^{−n}dω_j(v) ≤ Cϱ^{1/2}, ∫_{|v|<A}|y−v|^{−n}dω_j(v) ≤ C_A (y ∈ G_j∩B(0,1)); ∫_{|v|≥A}|v|^{−k−1}dω_j(v) ≤ CA^{−1/2}+Cr_j/D̄_j (the part |v| ≥ 1/r_j is estimated by Lemma 2(a)).

*The far matrix.* Fix A ≥ 4. Let M_j = ∫_{|v|≥A}∇K_n(v)dω_j(v), 𝓛_j = ∫_{|v|≥A}|v|^{−k}dω_j(v), V_j = V(M_j) as in (4.7). As in the proof of Lemma 4, 𝓛_j ≥ cL_{t_j}(x_j)/D̄_j−C_A → ∞. For y, z ∈ G_j∩B(0,1), (6.3), (6.4) and Taylor's formula for |v| ≥ A give |M_j(y−z)| ≤ C_A. By (4.7) |Π_{V_j^⊥}(y−z)| ≤ C_A/𝓛_j → 0, and G_j∩B(0,1) becomes dense in V_∞∩B(0,1) by (α), (β); so V_j → V_∞. Moreover M_jΠ_{V_j}(y−z) = Π_{V_j}M_j(y−z) is bounded by C_A, and k of the vectors Π_{V_j}(y−z) form an almost orthogonal basis of V_j with lengths ≥ ½. Hence
(6.5) |M_jΠ_{V_j}| ≤ C_A for large j.

*Virial identity.* Let ψ ∈ C_c^∞(B(0,1)) be radial, ψ ≥ 0, ψ(0) > 0, and Ψ(y) = ∫_{|y|}^∞ψ(s)s ds ≥ 0, so ψ(y)y = −∇Ψ(y). Let ȳ_j = ∫_{G_j}ψy dω_j/∫_{G_j}ψdω_j (→ 0) and X_j(y) = ψ(y)Π_{V_j}(y−ȳ_j). Then ∫_{G_j}X_jdω_j = 0. Take the scalar product of (6.3), z ∈ G_j fixed, with X_j(y) and integrate over y ∈ G_j; terms that do not depend on y drop out:
0 = I_j+II_j, I_j = ∫_{|v|<A}∫_{G_j}X_j(y)·K_n(y−v)dω_j(y)dω_j(v), II_j = ∫_{|v|≥A}∫_{G_j}X_j(y)·[K_n(y−v)−K_n(−v)]dω_j(y)dω_j(v).
*Limit of I_j.* The part v ∉ G_j is ≤ C(ϱ^{1/2}+ϱ^{−n}ω_j(B(0,A)∖G_j)) for every ϱ ∈ (0,1] by (6.4); it tends to 0. The part v ∈ G_j is, K_n being odd, ½∬_{G_j×G_j,|y|,|v|<A}K_n(y−v)·[X_j(y)−X_j(v)]dω_jdω_j. The pairs with |y−v| < ϱ contribute ≤ Cϱ^{1/2} by (6.4); for the other pairs we pass to the limit by (α), (β). Letting ϱ → 0 (|y−v|^{−n} is locally integrable on V_∞ ≅ ℝ^{n+1}),
I_j → ∫_{V_∞∩{|v|<A}}∫_{V_∞}ψ(y)y·K_n(y−v)dy dv = ∫_{V_∞∩{|v|<A}}∫_{V_∞}Ψ(y) div K_n(y−v)dy dv = |S^n|∫_{V_∞}Ψ =: 2τ > 0,
because on V_∞ ≅ ℝ^k, K_n(y) = y/|y|^k and div K_n = |S^{k−1}|δ_0 = |S^n|δ_0.
*Sign of II_j.* For |y| ≤ 1, |v| ≥ A: K_n(y−v)−K_n(−v) = ∇K_n(v)y+O(|v|^{−k−1}). So by (6.4) II_j = ∫_{G_j}X_j(y)·M_jy dω_j(y)+O(A^{−1/2}+r_j/D̄_j), the constant not depending on A. As ∫_{G_j}X_jdω_j = 0 we may replace M_jy by M_j(y−ȳ_j), and Π_{V_j}M_j = Π_{V_j}M_jΠ_{V_j}. So the integral is tr(M_jΠ_{V_j}S_j), S_j = ∫_{G_j}ψ(y)Π_{V_j}(y−ȳ_j)⊗Π_{V_j}(y−ȳ_j)dω_j → c_ψΠ_{V_∞}, c_ψ = k^{−1}∫_{V_∞}ψ|y|²dy > 0. By (6.5) and (4.7) it is c_ψtr_{V_j}M_j+o(1) ≥ −o(1) as j → ∞.
Together 0 = I_j+II_j ≥ 2τ−o(1)−CA^{−1/2} for every fixed A ≥ 4 as j → ∞, where τ and C do not depend on A. For large A this is a contradiction. **So Theorem Z is proved for n = 2, n ≥ d−3 and d ≤ 11.** ∎

(In words: at typical points and scales μ would look like a uniform charge on an (n+1)-plane in equilibrium under Coulomb forces of ℝ^{n+1}; the self-force is expanding, and by the trace sign (4.6) no exterior charge distribution can balance it on average.)

## 7. The larger range: all good pairs

*What is needed.* The restriction to n = 2, n ≥ d−3, d ≤ 11 was used only for the sign of the multipliers: 0 < Θ_l < π in [T], Section 3.3, for κ ∈ [0,2(k−s)] and s ∈ (n,n+η) (this gives [T], Lemma `lower` and Prop. 7.2), and for fixed κ ∈ (0,2) and s ∈ [n,n+η] (Step 1 of Proposition A). Let ψ = Γ′/Γ.

**Lemma 7.** Let 2 ≤ n ≤ d−2 and ψ(n/2)+ψ((d−n)/2) < ψ(3/2)+ψ((d+1)/2). There is η_0 > 0 such that for all s ∈ [n,n+η_0] and κ ∈ [0,2) with s+κ < d: 0 < Θ_l(ξ) < π for all l ≥ 0, ξ > 0, and lim_{ξ→0}Ξ_l/η > 0 (notation of [T], Section 3.3).
*Proof.* For n = 2 this is the case s ≤ 3 of [T]. Let n ≥ 3. By [T] it is enough to show Ξ_l > 0, and this is done there if M_1 = (s+1)/2 ≤ 2 or M_2 = (d+1−s−κ)/2 ≤ 2. Let M_1, M_2 > 2. With p_1 = 3/2+κ/4, p_2 = (d+1)/2−κ/4 and {σ_1 ≤ σ_2} = {s/2+κ/4, (d−s)/2−κ/4} we have p_1 < σ_1 ≤ σ_2 < p_2, and [T] uses d ≤ 11 only for the inequality
f(κ,s) := ψ(p_1)+ψ(p_2)−ψ(σ_1)−ψ(σ_2) > 0.
Now for s ≥ 3
4∂_κf = [ψ′(3/2+κ/4)−ψ′(s/2+κ/4)]+[ψ′((d−s)/2−κ/4)−ψ′((d+1)/2−κ/4)] ≥ 0,
because ψ′ is decreasing on (0,∞) and (d−s)/2−κ/4 > 0. So f(κ,s) ≥ f(0,s); f(0,·) is continuous and f(0,n) > 0 is the hypothesis. Hence f(κ,s) > 0 for s ∈ [n,n+η_0] and all these κ. The rest is as in [T]: λ(a) = A′(a+l/2)/ψ′(a) is strictly increasing, and f > 0 says ∫_{p_1}^{σ_1}ψ′ < ∫_{σ_2}^{p_2}ψ′; so
∫_{p_1}^{σ_1}A′(a+l/2)da ≤ λ(σ_1)∫_{p_1}^{σ_1}ψ′ < λ(σ_2)∫_{σ_2}^{p_2}ψ′ ≤ ∫_{σ_2}^{p_2}A′(a+l/2)da, that is Ξ_l > 0.
For ξ → 0 the same argument with ψ′(a+l/2)/ψ′(a) = lim λ(a)/η (non-decreasing) gives the last assertion. ∎
*Monotonicity of λ* (quoted in [T] from a companion paper; a short proof). A′(a+l/2) = Σ_{m≥0}h(a+m), ψ′(a) = Σ_{m≥0}g(a+m), h(x) = η/((x+l/2)²+η²), g(x) = x^{−2}. The quotient q = h/g is strictly increasing, and g′/g = −2/x is increasing. The numerator of λ′ is Σ_{m,m′}[h′(a+m)g(a+m′)−h(a+m)g′(a+m′)]. For x = a+m < y = a+m′ the pairs (m,m′), (m′,m) give together
g(x)g(y){q′(x)+q′(y)+[q(x)−q(y)][g′(x)/g(x)−g′(y)/g(y)]} > 0 (the last product has two negative factors), and m = m′ gives g²q′ > 0. ∎

*Conclusion.* All conditions in Lemma 7 are uniform on compact sets of (s,κ). So for a good pair [T], Lemma `lower`, Lemma `sf` and Prop. 7.2 hold for s ∈ (n,n+η_0], and Sections 1–6 hold word for word with min{η_κ,η_0} in place of η_κ. **So Theorem Z holds for all good pairs (n,d), 2 ≤ n ≤ d−2.** (Sections 3–6 do not use the multipliers at all.)
*Numerical check (illustration only):* `n052_Z_blind_code/check_multipliers.py`: for d < 400 the good integer pairs are exactly those in the list of the statement; sin Θ_l > 0 on a grid (l < 40, 25 values of κ) for eight good pairs, and it takes negative values for the pairs (5,13), (4,17), (8,20), which are not good. (For the pairs (6,12) and (4,16), which are not good either, the grid, which starts at κ = 0.02, shows no negative value; nothing is claimed for them.)

## 8. Corollary Z′

The argument is that of Eiderman–Nazarov (see [T], Section 9). Fix s ∈ (n,n+η), η from Theorem Z; here C may depend on s. For μ = ρdx ≠ 0, ρ ≥ 0 continuous with compact support, let U = K_s∗μ and θ* = sup_{x,r}r^{−s}μ(B(x,r)) < ∞.
(8.1) sup_{ℝ^d}|U| ≤ sup_{supp μ}|U|+C_1θ*; (8.2) θ* ≤ C_2 sup_{ℝ^d}|U|.
*Proof of (8.1).* Let x ∉ supp μ, x_0 ∈ supp μ nearest to x, r = |x−x_0|, and ρ = 4^ir with the smallest i ≥ 0 such that μ(B(x_0,4ρ)) ≤ 4^{s+1}μ(B(x_0,ρ)). As in Lemma 1(ii), μ(B(x_0,4^jr)) ≤ 4^{−(s+1)(i−j)}θ*ρ^s for j ≤ i. Let f = 1 on B(x_0,ρ), f = 0 off B(x_0,2ρ), |∇f| ≤ 1/ρ. For y ∈ B(x_0,2ρ) the part |v−x_0| ≥ 4ρ of U(x)−U(y) is ≤ Cρ∫_{|v−x_0|≥4ρ}|v−x_0|^{−s−1}dμ(v) ≤ Cθ*. For v ∈ supp μ, |x−v| ≥ max(r,½|v−x_0|), so ∫_{|v−x_0|<4ρ}|x−v|^{−s}dμ(v) ≤ C Σ_{j≤i}(4^jr)^{−s}μ(B(x_0,4^{j+1}r)) ≤ Cθ*. And |∫f(y)∫_{|v−x_0|<4ρ}K_s(y−v)dμ(v)dμ(y)| ≤ ½∬_{B(x_0,4ρ)²}|f(y)−f(v)||y−v|^{−s}dμdμ ≤ (C/ρ)·θ*ρ·μ(B(x_0,4ρ)) ≤ Cθ*∫f dμ. So |U(x)| ≤ |∫fU dμ|/∫f dμ+Cθ*.
*Proof of (8.2).* K_s = ∇(|x|^{1−s}/(1−s)) has the Fourier transform iaξ|ξ|^{s−1−d}, a ∈ ℝ∖{0}. Let φ ∈ C_c^∞(ℝ^d), φ ≥ 0, φ ≥ 1 on B(0,1), and let X be the vector field with X̂ = −(i/a)ξ|ξ|^{d−1−s}φ̂. It is real, smooth and O(|x|^{s−2d}) at infinity, since X̂ is smooth off 0 and of size |ξ|^{d−s} near 0, with the corresponding bounds for its derivatives; so X ∈ L¹, and ∫K_s(y−x)·X(x)dx = φ(y). With X_r(x) = r^{s−d}X((x−x_0)/r) we get ∫K_s(y−x)·X_r(x)dx = φ((y−x_0)/r) and ‖X_r‖_1 = r^s‖X‖_1. Hence μ(B(x_0,r)) ≤ ∫φ((y−x_0)/r)dμ(y) = −∫X_r·U dx ≤ r^s‖X‖_1 sup|U|. ∎
*Proof of Corollary Z′.* If it fails for s, there are μ_j as above with sup_{ℝ^d}|U_j| = 1 and sup_{supp μ_j}|U_j| ≤ 1/j. By (8.1), (8.2), 1/(2C_1) ≤ θ*_j ≤ C_2 for j ≥ 2. The maps μ ↦ r^{−s}μ(x+r·) change U only by the substitution; so we may assume μ_j(B(0,1)) ≥ 1/(4C_1). A subsequence converges weakly to μ′ with μ′(B̄(0,1)) ≥ 1/(4C_1). If f is Lipschitz with constant ≤ 1, supp f ⊂ B(0,R), ∫f dμ_j = 0, then, the densities being bounded, |⟨R(fμ_j),1⟩_{μ_j}| = |∫fU_jdμ_j| ≤ CR^{s+1}/j → 0. By [T], Lemma `limit`, μ′ is reflectionless for s, and μ′/max(1,C_2) is 1-nice. By Theorem Z μ′ = 0, a contradiction. ∎
