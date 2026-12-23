Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A2.md` — N223, second part

22 December 2026, Pacific time. Statement file md5 `88ed24483a170531005ccdfa151fade5`. Work 09:12–09:32 and 11:13–12:45 PT; two technical interruptions. First version 11:24 PT. Section 5 written 12:10–12:20 PT.
Read: the statement file, the common rules, the sheet `problems/N223-*/problem.tex`, `paper/lattice-lebesgue` (version 4 and version 3.2). Sections 1–4 and 6–8 were first written with the definitions as I reconstructed them from the sheet and v3.2. At 11:22 PT I opened `blind_statements_A.md` (md5 `8afddfc8be82f6aba1dd889fe9c0de26`), because the statement file refers to it for definitions and it is not on the list of forbidden files. It contains only definitions and statements (windows, quadrants, matched edges, Lemma E, Theorem X, Theorem Y, Corollary Z), no proofs. My definitions agreed with it, except that its quadrants do not include complements (Lemma S below covers both) and τ = 0.017 for quadrants in Theorem X (I had used 0.0174 from v3.2); Section 7(b) uses 0.017. No other file of the target folder was opened, and no hints (`blind_hints_A2.md`) were used. No literature search was needed. All statements are elementary consequences of the inequalities of McGehee, Pigno and Smith and of Hanson, of Theorem X, and of measure theory.

## Verdict table

| Statement | Verdict | Section |
|---|---|---|
| Averaging inequality (Theorem M) | **VALID** | 1 |
| Theorem P1 | **VALID** | 2 |
| Theorem P2 and Corollary | **VALID** (proved with the larger constant C_0²γ/2 in place of C_0²γ/8) | 3 |
| Theorem Y′(b) | **VALID** | 4 |
| Theorem Y′(a) | **VALID** (proof uses Theorem X and Lemma E of `blind_statements_A.md` as known, as allowed; not Theorem Y(a) itself) | 5 |
| Theorem M (construction and lower bound) | **VALID** | 6 |
| Proposition J (a), (b) | **VALID** ((b) given Theorem X, as the statement says) | 7 |
| Lemma S and Example | **VALID** | 8 |

## 0. Conventions

Norms: ‖R‖ = ∫_{𝕋²}|Σ_{k∈R}e(k·t)|dt. N is real, z ∈ [0,1)², |·| is Lebesgue measure, ln is the natural logarithm. "For typical z" means: outside a set of z of measure o(1) as N → ∞. R = R_{N,z} = ℤ² ∩ (NW+z). The *column* of R over k_1 is {k_2 : (k_1,k_2) ∈ R}; it belongs to s = (k_1−z_1)/N, and it equals ℤ ∩ (NW_s+z_2).

**(F) Fibre inequality.** Let n_1, n_2, …, n_J be the sizes of the nonempty columns of R in the order of increasing k_1. Then ‖R‖ ≥ C_0²Σ_{j≤J}(1/j)Σ_{i≤n_j}1/i ≥ C_0²Σ_{j≤J}(1/j)ln(1+n_j). (Hanson's inequality ‖R‖ ≥ C_0Σ_j‖R_{(j)}‖/j, `paper/lattice-lebesgue` v4, Lemma 2.2, and McGehee–Pigno–Smith for each column.)

**(U) Invariance.** ‖UR+k_0‖ = ‖R‖ for U ∈ GL_2(ℤ), k_0 ∈ ℤ². So ‖ℤ²∩(NW+z)‖ is ℤ²-periodic in z, and ‖ℤ²∩(N·UW+z)‖ = ‖ℤ²∩(NW+U^{−1}z)‖.

**(E) Expectations.** For measurable E ⊂ ℝ², ∫_{[0,1)²}#(ℤ²∩(NE+z))dz = N²|E|. For measurable A ⊂ ℝ, ∫_0^1#{k ∈ ℤ : (k−z_1)/N ∈ A}dz_1 = N|A|. (Tonelli.) Consequences: a null set E contributes no point for a.e. z; in particular, for fixed N and a.e. z the columns with f(s) = 0 are empty.

**(D) Density of one column.** If A ⊂ ℝ is bounded and measurable, then N^{−1}#(ℤ∩(NA+y)) → |A| in measure in y ∈ [0,1) as N → ∞. (Let A′ be a finite union of m intervals with |A△A′| ≤ η. Then #(ℤ∩(NA′+y)) = N|A′|+O(m), and by (E) and Markov #(ℤ∩(N(A△A′)+y)) ≤ √η·N outside a set of measure √η.) The same proof gives N^{−1}#{k : (k−z_1)/N ∈ A} → |A| in measure in z_1.

**(I) Columns over sections with an interval.** For a.e. z the following holds for all k_1: if ϱ(s) ≥ δ, then the column over k_1 has at least Nδ−2 points. Proof: for rational p < q let E_{p,q} = {(s,x) : p < x < q, x ∉ W_s, |(p,q)∖W_s| = 0}. By Fubini |E_{p,q}| = 0, so by (E) ⋃_{p,q}(NE_{p,q}+z) contains no lattice point for a.e. z. If ϱ(s) ≥ δ, there is a rational interval (p,q) of length greater than δ−1/N with |(p,q)∖W_s| = 0, and all integers in N(p,q)+z_2 lie in the column.

**Windows (as on the sheet, item (x), and in v3.2, Section "Multiscale localization").** β̂(x) = (sin(πx/8)/(πx/8))², L_1 = 2^a, L_2 = 2^d, w(k) = β̂(k_1/L_1)β̂(k_2/L_2), δ_{a,d}(E,v) = (L_1L_2)^{−1}Σ_{k∈E}w(k−v)². *Quadrants at v:* {σ_1(k_1−v_1) ≥ 0, σ_2(k_2−v_2) ≥ 0}, σ ∈ {±1}², and their complements. *Matched edges at v for (a,d):* half-planes {k_2−v_2 ≥ y_0+α(k_1−v_1)} with |y_0| ≤ 1 and 5/6 ≤ |α|L_1/L_2 ≤ 6/5, and their complements. These are the definitions of `blind_statements_A.md` (quadrants there without complements). *Theorem X* (from there): for finite R, a finite set P of pairs with a,d ≥ 14 and witnesses (v_{a,d}, S_{a,d}), ‖R‖ ≥ ¼Σ_{(a,d)∈P}[τ(S_{a,d}) − δ_{a,d}(R△S_{a,d},v_{a,d})^{1/2}]_+, with τ = 0.017 for quadrants and 0.035 for matched edges. I use Theorem X only in Sections 7(b) and 8, as a result of the first part (it is the multiscale bound of v3.2, Theorem B, extended to matched edges by Lemma E).

## 1. Averaging inequality

*Claim.* For bounded measurable W ⊂ ℝⁿ and N > 0, ∫_{[0,1)ⁿ}‖ℤⁿ∩(NW+z)‖dz ≥ ∫_{[−N/2,N/2]ⁿ}|\widehat{1_W}(ξ)|dξ.

*Proof.* For z ∈ [0,1)ⁿ and t ∈ ℝⁿ let P_z(t) = Σ_{k∈ℤⁿ}1_{NW}(k−z)e(k·t); this is a finite sum, uniformly in z, and it is measurable in (z,t). For fixed t, since |e(−z·t)| = 1,

∫_{[0,1)ⁿ}|P_z(t)|dz ≥ |∫_{[0,1)ⁿ}Σ_k1_{NW}(k−z)e((k−z)·t)dz| = |∫_{ℝⁿ}1_{NW}(y)e(y·t)dy| = Nⁿ|\widehat{1_W}(−Nt)| = Nⁿ|\widehat{1_W}(Nt)|,

because 1_W is real. We integrate over t ∈ [−1/2,1/2)ⁿ, a fundamental domain of 𝕋ⁿ, and use Tonelli's theorem and ξ = Nt. ∎

## 2. Theorem P1

*Claim (stronger form).* For every K > 0 and ρ > 0 there is N_0 such that for N ≥ N_0, ‖R_{N,z}‖ ≥ K ln N for all z ∈ [0,1)² outside a set of measure at most ρ. This is Theorem P1.

*Proof.* Let D be such that W ⊂ [−D,D]². Since |W| > 0, the set {f > 0} has positive measure, and the sets {0 < f < t} decrease to ∅ as t ↓ 0. Fix δ_0 > 0 and then ε > 0 (both small, chosen at the end). Let W′ be a finite union of m axis-parallel rectangles with |W△W′| ≤ ε. Put

F′ = {s : |W′_s| ≥ δ_0} (a finite union of intervals),  G = {s : f(s) > 0, |W′_s| < δ_0}.

If s ∈ G and f(s) ≥ 2δ_0, then |W_s∖W′_s| > δ_0. By Fubini and Chebyshev,

|G| ≤ |{0 < f < 2δ_0}| + ε/δ_0 =: τ.  (2.1)

We may take W′ ⊂ [−D,D]². Then |W′| ≤ 2D|F′| + 2Dδ_0, so for ε ≤ |W|/4 and δ_0 ≤ |W|/(8D) we have |F′| ≥ |W|/(4D) = 2c_1 with c_1 := |W|/(8D), which does not depend on δ_0 and ε.

Let R′ = ℤ²∩(NW′+z). A column of R′ over s ∈ F′ is ℤ∩(NW′_s+z_2), and W′_s is a union of at most m intervals of total length at least δ_0, so it has at least Nδ_0−m ≥ (3/4)Nδ_0 points for large N. By (E) and Markov, outside sets of z of measure at most √ε, √τ and o(1) respectively:

(i) #(R△R′) ≤ √ε N²;
(ii) #{k_1 : (k_1−z_1)/N ∈ G} ≤ √τ N;
(iii) #{k_1 : (k_1−z_1)/N ∈ F′} ≥ N|F′|−O(m) ≥ 2c_1N−O(m) (F′ is a finite union of intervals; this holds for all z);
(iv) all columns with f(s) = 0 are empty (by (E), for a.e. z).

Call a nonempty column *good* if it has at least Nδ_0/2 points. A good column has ln(1+n) ≥ ln N − ln(2/δ_0). Consider the nonempty columns:

* those over s ∉ F′ have f(s) > 0 by (iv), so s ∈ G, and by (ii) there are at most √τN of them;
* those over s ∈ F′ that are not good contain at least (1/4)Nδ_0 points of R′∖R; by (i) there are at most 4√εN/δ_0 of them;
* hence at least 2c_1N(1−o(1)) − 4√εN/δ_0 ≥ c_1N columns over F′ are good (if 4√ε/δ_0 ≤ c_1/2), and at most ηN nonempty columns are not good, where η = √τ + 4√ε/δ_0.

In (F), the i-th good column (in the order of k_1) has a position j ≤ i+ηN, because at most ηN nonempty columns are not good. So the sum of 1/j over the positions of the good columns is at least Σ_{i≤c_1N}1/(i+ηN) ≥ ln(1+c_1N/(ηN+1)) ≥ ln(1+c_1/(2η)) for N ≥ 1/η, and

‖R‖ ≥ C_0²(ln N − ln(2/δ_0))·ln(1 + c_1/(2η)).

*Choice of the parameters.* Given K and ρ, let θ ∈ (0,1] be so small that 3√θ ≤ ρ/2, θ ≤ c_1/2 and (C_0²/2)ln(1+c_1/(6√θ)) ≥ K. Choose δ_0 ≤ |W|/(8D) with |{0<f<2δ_0}| ≤ θ, and then ε ≤ |W|/4 with √ε ≤ θ and max(ε, 4√ε)/δ_0 ≤ θ. Then τ ≤ 2θ, η ≤ √(2θ)+θ ≤ 3√θ, and the exceptional sets have total measure at most √ε+√τ+o(1) ≤ 3√θ+o(1) ≤ ρ for large N. For the other z and N large, ln N−ln(2/δ_0) ≥ ½ln N and ‖R‖ ≥ K ln N. ∎

*Remark.* Only measurability, boundedness and |W| > 0 were used; W need not contain a ball. The proof gives ‖R‖/ln N → ∞ in measure, at a rate that depends on the distribution of the thin sections.

## 3. Theorem P2 and its corollary

*Claim (stronger constant).* Under the hypothesis of P2, ‖R_{N,z}‖ ≥ C_0²(γ/2 − o(1))ln²N for typical z. Since γ/2 > γ/8, this gives Theorem P2 for every ε > 0.

*Proof.* Let T_δ = {s : f(s) > 0, ϱ(s) < δ}, so |T_δ| ≤ Cδ^γ for 0 < δ ≤ 1, and let λ = ln²N. By (E) and Markov, applied to the dyadic values δ = 2^{−i}, 0 ≤ i ≤ log_2N+1, outside a set of z of measure at most (log_2N+2)/λ = o(1):

#{k_1 : (k_1−z_1)/N ∈ T_{2^{−i}}} ≤ λCN2^{−iγ} for all these i.

By (iv) of Section 2 and (I), for a.e. z every nonempty column is over some s with f(s) > 0, and a column over s with ϱ(s) ≥ δ has at least Nδ−2 points. For a nonempty column at position j in (F) let β_j ∈ [0,∞] be defined by ϱ(s_j) = min(1, N^{−β_j}). Then ln(1+n_j) ≥ (1−β_j)_+ln N − ln 2, and for 0 ≤ β ≤ 1, with 2^{−i−1} < N^{−β} ≤ 2^{−i}:

#{j : β_j > β} ≤ #{k_1 : (k_1−z_1)/N ∈ T_{2^{−i}}} ≤ λCN2^{−iγ} ≤ M(β) := 2λC·N^{1−γβ}.  (3.1)

By (F), ‖R‖ ≥ C_0²(ln N·Σ_j(1/j)(1−β_j)_+ − ln 2·(1+ln J)), where J ≤ (2D+1)N is the number of nonempty columns. Let b_1 ≥ b_2 ≥ … be the numbers β_j in decreasing order. Since 1/j decreases and (1−β)_+ decreases in β, the rearrangement inequality gives Σ_j(1/j)(1−β_j)_+ ≥ Σ_k(1/k)(1−b_k)_+. By (3.1), b_k > β implies M(β) ≥ k, so

b_k ≤ β_k^* := (1 − log_N(k/(2λC)))/γ, and (1−b_k)_+ ≥ G(log_Nk), G(u) := (1 − (1−u)/γ − κ_N)_+,

with κ_N = log_N(2λC)/γ → 0. G is nondecreasing and has Lipschitz constant 1/γ, so Σ_{k≤J}(1/k)G(log_Nk) ≥ ln N∫_0^{log_N(J+1)}G(u)du − O(1/(γ ln N)).

It remains to show J ≥ N^{1−o(1)} for typical z. Take δ_1 ∈ (0,1] with Cδ_1^γ ≤ |{f>0}|/2. Then A = {s : ϱ(s) ≥ δ_1} has measure at least |{f>0}|/2 > 0, every column over A is nonempty for a.e. z and N ≥ 3/δ_1, and by (D) there are at least N|A|/2 such columns for typical z. So log_N(J+1) ≥ 1 − O(1/ln N), and

∫_0^{1−o(1)}G(u)du ≥ ∫_{1−γ}^{1}(1−(1−u)/γ)du − o(1) = γ/2 − o(1).

Altogether ‖R‖ ≥ C_0²(γ/2 − o(1))ln²N for typical z. ∎

*Corollary.* We assume, as in P2, that W is bounded and measurable with |W| > 0. (If |W| = 0, the hypothesis of the corollary holds trivially and its conclusion fails: then |{s : |(UW)_s| > 0}| = 0.) Suppose that for some U ∈ GL_2(ℤ) and γ > 0 the supremum is a finite number C_1. Put γ′ = min(γ,1) and C = max(C_1,1). Since δ^γ ≤ δ^{γ′} for δ ≤ 1, the set UW satisfies the hypothesis of P2 with (C,γ′), and |UW| = |W| > 0. By P2 (or the claim above), |{z : ‖ℤ²∩(N·UW+z)‖ ≤ c′ln²N}| → 0 with c′ = C_0²γ′/16. By (U), z ↦ U^{−1}z is a measure-preserving bijection of the torus and ‖ℤ²∩(N·UW+z)‖ = ‖ℤ²∩(NW+U^{−1}z)‖, so also |{z : ‖ℤ²∩(N_jW+z)‖ ≤ c′ln²N_j}| → 0. For large j, ε_j ≤ c′, and this contradicts the assumption |{z : ‖…‖ ≤ ε_j ln²N_j}| ≥ η_0. ∎

## 4. Theorem Y′(b)

Here Q_0 = p_0+[−r_0,r_0]² and Ω = p_0+[0,r_0]². I use the definitions of Theorem Y as they are given on the sheet, item (x).

*Hardy's test function* (sheet, inequality (H); I checked it). Let σ(t) = ½−t on (0,1), extended with period 1, so that σ̂(0) = 0, σ̂(m) = 1/(2πim) for m ≠ 0 and |σ| ≤ ½. For finite R ⊂ ℤ² and v ∈ ℤ², pairing Σ_{k∈R}e(k·t) with e(v·t)σ(t_1)σ(t_2) gives

‖R‖ ≥ π^{−2}|Σ_{k∈R, k_1≠v_1, k_2≠v_2} 1/((k_1−v_1)(k_2−v_2))|.  (4.1)

*Proof of Y′(b).* Let q = z+Np_0, v_i = ⌈q_i⌉, and m(y) = min(1, 2/|y|). If |k_i−q_i| ≥ 2, then |k_i−v_i| ≥ |k_i−q_i|−1 ≥ |k_i−q_i|/2, so 1/|k_i−v_i| ≤ m(k_i−q_i) whenever k_i ≠ v_i. Split the sum in (4.1) into three parts.

(1) The lattice points of NΩ+z = q+[0,Nr_0]² contribute H_{A_1}H_{A_2} with A_i ≥ Nr_0−2, that is, ln²N + O(ln N).

(2) Points of R outside NQ_0+z have |k_i−q_i| > Nr_0 for some i, and all points of R have |k_i−v_i| ≤ 2DN. Their contribution is at most 4·ln(2D/r_0+2)·(1+ln(2DN)) = O(ln N).

(3) The *wrong* points, k ∈ ℤ² with (k−z)/N ∈ E := Q_0∩(W△Ω), contribute at most

Φ(z) := Σ_{k∈ℤ²} 1_E((k−z)/N) m(k_1−q_1)m(k_2−q_2).

By (E), with y = k−z and u = y/N − p_0,

∫_{[0,1)²}Φ(z)dz = N²∫_{p_0+u∈E} m(Nu_1)m(Nu_2)du = N²∫_0^1∫_0^1 |E ∩ (p_0+B(t))| dt_1dt_2,

where B(t) = {|u_1| < 2/(Nt_1), |u_2| < 2/(Nt_2)}, since m(Nu_1)m(Nu_2) = ∫∫1{m(Nu_1) > t_1}1{m(Nu_2) > t_2}dt and {m(Nu_i) > t_i} = {|u_i| < 2/(Nt_i)}. Given ε > 0, take s from the hypothesis. If both half-sides 2/(Nt_i) are at most s, the hypothesis gives |E∩(p_0+B(t))| ≤ 4ε/(N²t_1t_2); these t contribute at most 4ε ln²(Ns/2). If 2/(Nt_1) > s, that is t_1 < 2/(Ns), we use |E∩(p_0+B(t))| ≤ 2r_0·min(2r_0, 4/(Nt_2)); these t contribute at most N²·(2/(Ns))·(8r_0/N)(1+ln(Nr_0)) = O_s(ln N), and the same holds for t_2. So ∫Φ ≤ 4ε ln²N + O_s(ln N), and by Markov Φ(z) ≤ √ε ln²N outside a set of measure 4√ε+o(1).

For the other z, (4.1) and (1)–(3) give ‖R‖ ≥ π^{−2}(1−√ε−o(1))ln²N. Given c < π^{−2}, choose ε with π^{−2}(1−√ε) > c; then |{z : ‖R‖ < c ln²N}| ≤ 4√ε+o(1). Since ε is arbitrary, this measure tends to 0. ∎

*Remarks.* (a) The continuum hypothesis is used only through the averaged quantity ∫Φ; no uniformity in z or in the boxes is needed, which is why the lower bound ℓ_i ≥ L ln²N/N of the lattice version disappears. (b) Only boxes with ℓ_i ≤ s ≤ r_0/4 are used, and they lie in Q_0.

## 5. Theorem Y′(a)

**Verdict: VALID** (proof written 12:10–12:20 PT, level 1, no hints). It uses as known only Theorem X and Lemma E of `blind_statements_A.md`, as the task allows, together with the window sums of v3.2 (Lemma W). Theorem Y(a) itself is not used: its uniform lattice hypothesis is replaced by an average over z and over the points of tangency.

*Notation.* E = Q_0∩(W△Ω), R = R_{N,z}, R_Ω = ℤ²∩(NΩ+z), J = J_{N,z} = {k : (k−z)/N ∈ E}. Points are written y = p_0+(y_1,y_2), and t(y) = y_2−g(y_1) for 0 < y_1 ≤ r_0. P(ξ) = p_0+(ξ,g(ξ)). We take Ω above the arc; for Ω below, every half-plane S below is replaced by its complement, which is also a matched edge, and nothing else changes. g'' is continuous and does not vanish, so it has a constant sign. Hence |g'| increases on [0,r_0], and λξ ≤ |g'(ξ)| ≤ Λξ. Window sums (v3.2, Lemma W, L ≥ 8): β̂² ≤ m, m(x) = min(1,Ax^{−4}), A = (8/π)^4; Σ_jβ̂(j/L)² = 16L/3; Σ_jm(j/L)j² ≤ 47L³; Σ_jm(j/L) ≤ 7.2L; Σ_{|j|≥T}β̂(j/L)² ≤ 28.04(1+3/T)L⁴T^{−3}. Put m^♯_L(u) = m((|u|−½)_+/L). Then ∫_ℝm^♯_L ≤ 1+L·64/(3π) ≤ 7L, and ∫_{|u|≥U}m^♯_L ≤ 29L⁴U^{−3} for L ≥ 2^{14} and U ≥ L/3.

*Constants.* δ* = 10^{−4}, θ = ½. Let ρ ∈ (0,1) be given. Choose:
* M_0 with 203M_0^{−3} ≤ 10^{−5}ρ;
* d_0 = 19, so that (16/3)2^{−d_0} ≤ δ*/9;
* K ≥ max{20ΛM_0, 9·47.5Λ/δ*, (9·500/δ*)^{1/3}/r_0} with 600Λ⁵/(λK²) ≤ 10^{−5}ρ;
* ε > 0 with 2·10^8(Λ/λ)ε ≤ 10^{−5}ρ;
* s = s(ε) from the hypothesis. The hypothesis stays true if s is decreased, so we may take s ≤ min(r_0/64, 1/Λ);
* u_0 = ⌈log_2(640/(λs))⌉.

**Step 1: pairs and points of tangency.** Let P_N be the set of integer pairs (a,d) with d ≥ d_0, a−d ≥ u_0 and 2^{2a−d} ≤ N/K. With u = a−d the conditions read d ≥ d_0, u ≥ u_0, d+2u ≤ log_2(N/K). So #P_N = (¼−o(1))log_2²N as N → ∞, all other quantities being fixed. For (a,d) ∈ P_N let x_{ad} = 2^{d−a} = L_2/L_1 ≤ 2^{−u_0}; then L_2 ≤ L_1 ≤ 2^{2a−d} ≤ N/K. Let

I = I_{a,d} = {ξ ∈ (0,r_0] : (5/6)x_{ad} ≤ |g'(ξ)| ≤ (6/5)x_{ad}} = [ξ_1, ξ_2].

Since |g'| increases with derivative between λ and Λ: (5/6)x_{ad}/Λ ≤ ξ_1, ξ_2 ≤ (6/5)x_{ad}/λ, and |I| ≥ (11/30)x_{ad}/Λ. Since (6/5)x_{ad}/λ ≤ s/512, these points exist, and ξ ≤ r_0/8, |g(ξ)| ≤ Λξ²/2 ≤ ξ/2 ≤ r_0/8 for ξ ∈ I.

**Step 2: a witness for every ξ ∈ I (deterministic).** Let ξ ∈ I, q = NP(ξ)+z, and v = v(ξ) the lattice point nearest to q, so |q_i−v_i| ≤ ½. Let α = g'(ξ). Then |α| ≤ 1, and 5/6 ≤ |α|L_1/L_2 ≤ 6/5. Let y_0 = (q_2−v_2)−α(q_1−v_1), so |y_0| ≤ 1, and

S_ξ = {k : k_2−v_2 ≥ y_0+α(k_1−v_1)} = {k : k_2−q_2 ≥ α(k_1−q_1)},

a matched edge at v for (a,d). *Claim:* δ_{a,d}(R△S_ξ, v) ≤ δ_{a,d}(J, v) + δ*/3.

*Proof.* Let T = 7Nr_0/8 and box = {k : |k−q|_∞ < T}. Since |q−(Np_0+z)|_∞ ≤ Nr_0/8, we have box ⊂ NQ_0+z. Points of NQ_0+z that are not in J are in R exactly when they are in R_Ω. Hence R△S_ξ ⊂ J ∪ ((R_Ω△S_ξ)∩box) ∪ (ℤ²∖box).

Inside the box, with u_1 = k_1−q_1, a point k is in R_Ω iff k_2−q_2 > N(g(ξ+u_1/N)−g(ξ)) (here ξ+u_1/N ∈ (−r_0,r_0)). By Taylor's formula this differs from αu_1 by at most Λu_1²/(2N). So in the column k_1 = v_1+j, where |u_1| ≤ |j|+½, the set (R_Ω△S_ξ)∩box has at most Λ(|j|+½)²/(2N)+1 points. With β̂ ≤ 1 in the second variable and (|j|+½)² ≤ 2j²+½:

δ((R_Ω△S_ξ)∩box, v) ≤ (L_1L_2)^{−1}Σ_jβ̂(j/L_1)²[Λ(2j²+½)/(2N)+1] ≤ 47.5ΛL_1²/(NL_2) + (16/3)/L_2 ≤ 47.5Λ/K + (16/3)2^{−d_0}.

A point outside the box has |k_i−v_i| ≥ T−½ =: T′ for some i. By the tail sum, δ(ℤ²∖box, v) ≤ (16/3)·28.04(1+3/T′)[(L_1/T′)³+(L_2/T′)³] ≤ 302(L_1/T′)³ ≤ 500/(r_0K)³ for large N. By the choice of the constants, the three bounds add up to at most δ*/3. ∎

**Step 3: the wrong points on average.** Let A_{a,d}(z) = |I|^{−1}∫_Iδ_{a,d}(J, v(ξ))dξ. *Claim:* E_z[A_{a,d}] ≤ η_0 := 203M_0^{−3} + 2·10^8(Λ/λ)ε + 600Λ⁵/(λK²) for all (a,d) ∈ P_N.

*Proof.* Since |k_i−v_i| ≥ |k_i−q_i|−½ and m is even and nonincreasing in |x|, w_{a,d}(k−v)² ≤ m^♯_{L_1}(k_1−q_1)m^♯_{L_2}(k_2−q_2), and k−q = (k−z)−NP(ξ). The identity ∫_{[0,1)²}Σ_kF(k−z)dz = ∫_{ℝ²}F holds for F ≥ 0. With Tonelli's theorem and u = Ny it gives

E_z[A_{a,d}] ≤ N²/(L_1L_2|I|) ∫_EΨ(y)dy,  Ψ(y) = ∫_I m^♯_{L_1}(N(y_1−ξ))·m^♯_{L_2}(N(y_2−g(ξ)))dξ.

Let I^+ = [ξ_1−M_0L_1/N, ξ_2+M_0L_1/N]. As 20ΛM_0L_1/N ≤ x_{ad}, we have I^+ ⊂ [ξ_−, ξ_+] with ξ_− = (3/4)x_{ad}/Λ and ξ_+ = (5/4)x_{ad}/λ ≤ s/512, and G := max_{I^+}|g'| ≤ (6/5)x_{ad}+ΛM_0L_1/N ≤ (5/4)x_{ad}.

(B) *Points with y_1 ∉ I^+.* Here |y_1−ξ| ≥ M_0L_1/N for all ξ ∈ I. We integrate first over y_1, then over y_2. Their contribution, over all of ℝ² and without using E, is at most N²/(L_1L_2|I|)·|I|·(29L_1⁴(M_0L_1)^{−3}/N)·(7L_2/N) = 203M_0^{−3}.

(A) *Points with y_1 ∈ I^+.* Let h_j = 2^jL_2/N. Layer 0 is {|t| ≤ h_0}, and layer j ≥ 1 is {h_{j−1} < |t| ≤ h_j}. In layer j, Ψ(y) ≤ C_12^{−3j}L_1/N with C_1 = 8·10^4. For j ≤ 2 this follows from Ψ ≤ ∫m^♯_{L_1}(N(y_1−ξ))dξ ≤ 7L_1/N. Let j ≥ 3 and ξ ∈ I. By the mean value theorem on I^+, |N(y_2−g(ξ))| ≥ N|t|−NG|y_1−ξ|. Either N|y_1−ξ| ≤ N|t|/(2G); then |N(y_2−g(ξ))| ≥ N|t|/2 > 2^{j−2}L_2, and the second factor is at most 1.01A·2^{8−4j}. Or N|y_1−ξ| > N|t|/(2G) > (2^j/5)L_1, because x_{ad} = L_2/L_1. Hence

Ψ(y) ≤ 1.01A·2^{8−4j}·7L_1/N + 29L_1⁴(2^jL_1/5)^{−3}/N ≤ (7.7·10^4·2^{−4j}+3.7·10^3·2^{−3j})L_1/N.

*Bands.* Let x_m = 8ξ_−64^{m−1}, 1 ≤ m ≤ m_* = 1+⌈log_64(ξ_+/ξ_−)⌉. The intervals [x_m/8, 8x_m] = [64^{m−1}ξ_−, 64^mξ_−] cover [ξ_−, ξ_+]. Since 64^{m_*−1} ≤ 64ξ_+/ξ_−, every x_m ≤ 512ξ_+ ≤ s, and Σ_mx_m ≤ (64/63)·512ξ_+ ≤ 521ξ_+. Also x_m² ≥ x_1² for all m. So for h ≤ x_1² = 36x_{ad}²/Λ² the hypothesis gives

|E∩{y_1 ∈ I^+, |t| ≤ h}| ≤ Σ_m|E∩B(x_m,h)| ≤ εhΣ_mx_m ≤ 521εhξ_+,

and for larger h the trivial bound 2ξ_+h holds. We sum over the layers; note N²(L_1L_2)^{−1}(L_1/N)(L_2/N) = 1 and ξ_+/|I| ≤ 3.5Λ/λ:

(A) ≤ 3.5(Λ/λ)C_1[521εΣ_{j≥0}2^{−2j} + 2Σ_{j:h_j>x_1²}2^{−2j}].

If h_j > x_1², then 2^j > 36N2^{d−2a}/Λ² ≥ 36K/Λ², so the last sum is at most (4/3)(Λ²/(36K))². Altogether (A) ≤ 2·10^8(Λ/λ)ε + 600Λ⁵/(λK²). ∎

**Step 4: conclusion.** Call (a,d) ∈ P_N *bad* for z if A_{a,d}(z) > 2δ*/3. By Step 3, E_z[#bad pairs] ≤ (3η_0/(2δ*))#P_N, and by Markov's inequality

|{z : #bad pairs > θ#P_N}| ≤ 3η_0/(2δ*θ) ≤ ρ,

because η_0 ≤ 3·10^{−5}ρ by the choice of the constants. Let z be outside this set. For each good pair, the function ξ ↦ δ_{a,d}(J,v(ξ)) is a step function, so it takes a value ≤ A_{a,d}(z) ≤ 2δ*/3 at some ξ ∈ I. By Step 2, δ_{a,d}(R△S_ξ, v(ξ)) ≤ δ* there. Theorem X with the good pairs and these witnesses (matched edges, τ = 0.035, a,d ≥ d_0 ≥ 14) gives

‖R_{N,z}‖ ≥ ¼(1−θ)#P_N(0.035−√δ*) = (1/320)(¼−o(1))log_2²N = (1.62·10^{−3}−o(1))ln²N ≥ 10^{−3}ln²N

for N ≥ N_0(ρ). Since ρ is arbitrary, |{z : ‖ℤ²∩(NW+z)‖ < 10^{−3}ln²N}| → 0. ∎

*Remarks.* (1) The constant 10^{−3} is not optimal: any c < (0.035/16)/(ln 2)² ≈ 4.55·10^{−3} can be reached in the same way, with δ* → 0 and θ → 0. (2) Only the right half of the arc (ξ > 0) and bands with h ≤ x² are used, exactly as allowed by the hypothesis. (3) No uniformity in z, and no lower bound on h such as L/N, is needed, as in Section 4.


## 6. Theorem M

*Ingredients.* Fix w = 1/16 and a smooth probability density κ on 𝕋 with support [−w,w], and put

h(t,y) = ∫_0^t κ(y−v)dv  (t ∈ ℝ, y ∈ 𝕋).

Then h ∈ C^∞, 0 ≤ h ≤ 1 on [0,1]×𝕋, ∂_th = κ(y−t) ≥ 0, h(0,·) = 0, h(1,·) = 1, and **∫_𝕋h(t,y)dy = t** (mean-preserving). For t ∈ [0,1) we have h(t,y) = 1 exactly for y ∈ [w, t−w] and h(t,y) = 0 exactly for y ∈ [t+w, 1−w]. So the transition set {0 < h(t,·) < 1} lies in [−w,w] ∪ [t−w,t+w]. The Fourier coefficients are h_k(t) = κ̂(k)(1−e(−kt))/(2πik) for k ≠ 0 and h_0(t) = t; they decay faster than any power of k, together with all t-derivatives. Fix φ ∈ C^∞(ℝ), even, nonincreasing on [0,∞), with φ = 1 exactly on [−1,1] and φ > 0 exactly on (−2,2). Put Ψ_0(x) = φ(x_1)⋯φ(x_n).

*Iteration.* For integers M_1 < M_2 < … (chosen below) let G_0 = Ψ_0 and G_{m+1}(x) = h(G_m(x), M_{m+1}x_1). Then G_m(x) = Φ^{(m)}(Ψ_0(x), M_1x_1, …, M_mx_1) with Φ^{(m)} ∈ C^∞(ℝ×𝕋^m) defined recursively, nondecreasing in t, with Φ^{(m)}(0,·) = 0. Let Φ^{(m)}_l(t), l ∈ ℤ^m, be its Fourier coefficients in y. They are smooth, vanish at t = 0 and decay rapidly in l with their t-derivatives. So

**Ĝ_m(ξ) = Σ_l (Φ^{(m)}_l∘Ψ_0)^(ξ − (l·M)e_1), ‖Ĝ_m‖_{L¹(ℝⁿ)} ≤ A_m := Σ_l‖(Φ^{(m)}_l∘Ψ_0)^‖_{L¹} < ∞,**

and A_m depends only on m, n, κ, φ, **not on M_1, …, M_m**. (‖ĝ‖_1 ≤ C_nΣ_{|α|≤n+1}‖∂^αg‖_1 for g ∈ C_c^∞; translation in ξ does not change L¹ norms.)

*Increments.* By mean preservation, D_m := G_{m+1} − G_m = Σ_{k≠0}h_k(G_m(x))e(kM_{m+1}x_1); there is no term with k = 0. For |ξ_1| ≤ M_{m+1}/2 we get |D̂_m(ξ)| ≤ Σ_{k≠0}‖∂_1²(h_k∘G_m)‖_1/(π²k²M_{m+1}²) =: B_m/(π²M_{m+1}²), with B_m < ∞ depending on M_1, …, M_m only. Hence

∫_{[−N,N]ⁿ}|D̂_m| ≤ (2N)ⁿB_m/(π²M_{m+1}²) for N ≤ M_{m+1}/2.  (6.1)

*The transition set shrinks.* Let O_m = {0 < G_m < 1}. If G_m(x) ∈ {0,1}, then G_{m+1}(x) = G_m(x). If x ∈ O_{m+1}, then x ∈ O_m and M_{m+1}x_1 mod 1 lies in [−w,w] or in [G_m(x)−w, G_m(x)+w]. For fixed (x_2,…,x_n), the map x_1 ↦ M_{m+1}x_1 − G_m(x) has derivative in [M_{m+1}−L_m, M_{m+1}+L_m], L_m = ‖∂_1G_m‖_∞. Cover the λ-neighbourhood of O_m by cubes of side λ. In each cube the proportion of points satisfying one of the two conditions is at most 4w(M_{m+1}+L_m)/(M_{m+1}−L_m) + 4/(λ(M_{m+1}−L_m)). We show below that |∂O_m| = 0; hence |(O_m)_λ| → |O_m| as λ → 0. Choosing first λ = λ_m and then M_{m+1} large gives

|O_{m+1}| ≤ ½|O_m| + 2^{−m}, so |O_m| → 0.  (6.2)

*Openness and null boundaries.* Let I_m = {G_m = 1} and Z_m = {G_m = 0} (closed sets). Then

I_{m+1} = I_m ∪ {x : G_m(x) ∈ [2w,1), M_{m+1}x_1 ∈ [w, G_m(x)−w] mod 1}.

Points of int I_m are interior to I_{m+1}, and so are points with G_m(x) ∈ (2w,1) and M_{m+1}x_1 ∈ (w, G_m(x)−w) mod 1. The remaining points of I_{m+1} are non-interior points of I_m, or satisfy M_{m+1}x_1 ≡ w, or M_{m+1}x_1 − G_m(x) ≡ −w (mod 1). For M_{m+1} > L_m the last two sets meet every line parallel to e_1 in a discrete set, so they are null. Since I_0 = [−1,1]ⁿ, induction shows |I_m ∖ int I_m| = 0, and in the same way |Z_m ∖ int Z_m| = 0 (Z_0 = ℝⁿ∖(−2,2)ⁿ). Also ∂O_m ⊂ (I_m∖int I_m) ∪ (Z_m∖int Z_m), so |∂O_m| = 0.

Let **W = ⋃_m int I_m** and V = ⋃_m int Z_m. Both are open and disjoint, W ⊂ (−2,2)ⁿ, and W ⊃ int I_0 = (−1,1)ⁿ. By (6.2) and the inclusions I_m ⊂ I_{m+1}, Z_m ⊂ Z_{m+1}, a.e. x lies in some I_m ∪ Z_m and then G_{m′}(x) = G_m(x) for m′ ≥ m. So G_m → 1_W a.e., and ℝⁿ∖(W ∪ V) is null. ∂W ⊂ ℝⁿ∖(W∪V), so |∂W| = 0.

*Choice of the parameters and the bound.* Choose N_1 < N_2 < … → ∞ with ψ(N_m) ≥ A_m + 1 (possible because ψ → ∞ and A_m does not depend on the M's). Then choose M_{m+1} inductively so large that M_{m+1} ≥ 2N_{m+1}, M_{m+1} > 2L_m, (2N_{m+1})ⁿB_m/(π²M_{m+1}²) ≤ 2^{−m−1}, and (6.2) holds. Since 0 ≤ G_m ≤ 1 with support in [−2,2]ⁿ, G_m → 1_W in L¹, so 1̂_W = Ĝ_m + Σ_{i≥m}D̂_i pointwise. For N_m ≤ N ≤ N_{m+1} and i ≥ m we have N ≤ N_{i+1} ≤ M_{i+1}/2, and (6.1) gives

∫_{[−N,N]ⁿ}|1̂_W| ≤ A_m + Σ_{i≥m}2^{−i−1} ≤ A_m + 1 ≤ ψ(N_m) ≤ ψ(N).

*n = 2, sections.* Each G_m(s,·) is even and nonincreasing in |x_2|, because Φ^{(m)} is nondecreasing in t and Ψ_0(s,x_2) = φ(s)φ(x_2). It is constant on [−1,1]. Let (s,x_2) ∈ int I_m, with (s−r,s+r)×(x_2−r,x_2+r) ⊂ I_m. Evenness and monotonicity give (s−r,s+r)×(−|x_2|−r,|x_2|+r) ⊂ I_m. In particular G_m(s′,0) = 1 for |s′−s| < r, hence G_m(s′,y) = 1 for |s′−s| < r and |y| ≤ 1. So (int I_m)_s is a symmetric open interval containing (−1,1). Therefore every nonempty W_s, an increasing union of such intervals, is a symmetric open interval containing (−1,1). Lower bound: let N ≥ 1 and z ∈ ℝ². The columns over s ∈ (−1,1), at least ⌈N⌉ of them (an open interval of length 2N contains at least 2N−1 ≥ N integers), are nonempty, and every nonempty column contains ℤ∩((−N,N)+z_2), so at least ⌈N⌉ points. By (F), ‖ℤ²∩(NW+z)‖ ≥ C_0²(Σ_{j≤⌈N⌉}1/j)² ≥ C_0²ln²(N+1) ≥ C_0²ln²N. ∎

*Remark.* For this W the averaging inequality gives no lower bound better than ψ(N/2), although every translate has norm at least C_0²ln²N. So a proof of P1/P2-type statements cannot go through 1̂_W alone. Only smoothness and boundedness of the auxiliary functions were used; no explicit constant is claimed.

## 7. Proposition J

**(a)** Let N = N_j, R = R_j, and let B(x_0,r) ⊂ W. Fix c, γ ∈ (0,1) and a primitive e ∈ ℤ² with |e| ≤ N^{1−c}. Take U ∈ GL_2(ℤ) with Ue = (0,1) (possible since e is primitive). Then U maps the lattice lines parallel to e onto the columns {k_1 = const}, and ‖UR‖ = ‖R‖ by (U). Consecutive lattice lines parallel to e have distance 1/|e|, and the lattice points on such a line have spacing |e|. The disc NB(x_0,r)+z_j ⊂ NW+z_j meets at least rN|e|−1 lines at distance at most rN/2 from its centre. Each of them contains a chord of length at least √3·rN, hence at least √3rN/|e|−1 ≥ √3rN^c−1 points of R; this is more than N^{c/2} for large N, uniformly in e. Call a nonempty line *thin* if it has fewer than N^{c/2} points of R. If there are T ≤ |e|N^{1−γ} thin lines, then by (F) in the frame U,

‖R‖ ≥ C_0²ln(1+N^{c/2})·Σ_{i≤rN|e|−1}1/(i+T) ≥ C_0²(c/2)ln N·ln(1+(rN|e|−1)/(|e|N^{1−γ}+1)) ≥ C_0²(c/2)ln N·(γln N − ln(4/r)) for large N.

For j ≥ j_0(c,γ,r), independent of e, the right side exceeds ε_jln²N_j ≥ ‖R_j‖, which is impossible. So there are more than |e|N^{1−γ} thin lines. ∎ (Only the ball in W and the bound ‖R_j‖ = o(ln²N_j) were used; z_j is arbitrary.)

**(b)** Let P_j be the set of pairs (a,d), 14 ≤ a,d ≤ log_2N_j, that admit a quadrant or matched edge S at some v with δ_{a,d}(UR_j△S,v) ≤ 10^{−4}; choose one such witness for each pair. Theorem X (Section 0), applied to UR_j, gives ‖UR_j‖ ≥ ¼(0.017−0.01)#P_j = 0.00175·#P_j. By (U), ‖UR_j‖ = ‖R_j‖ ≤ ε_jln²N_j, so #P_j ≤ 572ε_jln²N_j ≤ 600ε_jln²N_j. ∎ (Neither the ball nor N_j → ∞ is needed for (b). As a check of Lemma E, `code_blind_A2/edge_integral.py` computes the matched-edge model integral; it is at least 0.161 for |α|L_1/L_2 ∈ {±5/6, ±1, ±6/5}, five values of y_0 and six pairs (L_1,L_2), and the quadrant integral is about 0.049 ≥ 0.017. This is evidence only.)

## 8. Lemma S and the example

The argument needs only that S is a quadrant, a half-plane whose boundary line passes within distance 1 of v with slope as in Section 0, or the complement of one of these.

*Proof of Lemma S.* Let C = v+[−4L_1,4L_1)×[−4L_2,4L_2); it is the union of the boxes Q with −4K_0 ≤ m_i < 4K_0, all of which are covered by the hypothesis. Each box has sides L_i/K_0 ≥ K_0, so it contains (1+O(10^{−4}))L_1L_2/K_0² lattice points. On C we have |k_i−v_i|/L_i < 4, where β̂ is decreasing in |x| and β̂ ≥ 4/π². The relative variation of β̂² over an interval of length 1/K_0 in [0,4] is at most 1.0·10^{−4} (`code_blind_A2/lemma_s_masses.txt`), so on each box min w² ≥ 0.9997·max w².

Let S be given, and call a box *clean* if its lattice points all lie in S (when θ ≤ ½), or all lie outside S (when θ > ½). In a clean box, at least (1−θ−ε_0)# ≥ 0.49# of its lattice points (θ ≤ ½: points of S∖R) or (θ−ε_0)# ≥ 0.49# of them (θ > ½: points of R∖S) belong to R△S. Hence

δ_{a,d}(R△S,v) ≥ 0.49·0.9997·(L_1L_2)^{−1}Σ_{k ∈ clean boxes}w(k−v)².

*Mass of the clean boxes.* Put μ(E) = (L_1L_2)^{−1}Σ_{k∈E}w(k−v)², and let m_1 = L^{−1}Σ_{0≤j<4L}β̂(j/L)² ≥ ∫_0^4β̂² ≥ 2.53 (computed: 2.5329). Then:
* quadrant S: μ(S∩C) ≥ m_1² ≥ 6.4, and μ(C∖S) ≥ 3·6.4 − 0.01;
* matched edge S = {k_2−v_2 ≥ y_0+α(k_1−v_1)}, |y_0| ≤ 1: since w is even, μ(S∩C) and μ(C∖S) are both at least μ({k_2−v_2 ≥ α(k_1−v_1)+1}∩C). This equals ½(μ(C) − μ(strip)), where the strip {|k_2−v_2−α(k_1−v_1)| < 1} has at most two points per column, so μ(strip) ≤ 2·(16/3)/L_2 ≤ 11/K_0². With μ(C) ≥ (2m_1−10^{−4})² ≥ 25.5, both are at least 12.7.
* Boxes that are not clean meet ∂S. For a quadrant there are at most 4·8K_0 of them in C, and for a matched edge at most (8K_0+1)(1+6/5)+2 ≤ 20K_0, because in box units the edge has slope αL_1/L_2 with |αL_1/L_2| ≤ 6/5. Each box has mass at most 1.001/K_0², so these boxes have mass at most 0.004.

So δ_{a,d}(R△S,v) ≥ 0.489·(6.4−0.004) > 3 > 1. ∎

*The example.* Let 0 < ε < ½, N^ε ≤ L_1,L_2 ≤ N^{1−ε} (so L_i ≥ K_0² for large N), v ∈ ℤ², θ = F(v/N), and let Q be one of the boxes of Lemma S. Its lattice points form a product of two integer intervals of lengths M_i ≥ N^ε/K_0−1, and all of them lie within distance 20N^{1−ε} of v. So |F(k/N)−θ| ≤ η := 20‖∇F‖_∞N^{−ε} on Q. *Discrepancy:* for h ≥ 1, Σ_{k∈Q}e(hk·ϑ) is a product of two geometric sums, and dist(hϑ,ℤ²) ≥ c_0h^{−s} gives ‖hϑ_i‖ ≥ c_0h^{−s}/√2 for some i. Hence |Σ_{k∈Q}e(hk·ϑ)| ≤ M_1M_2h^s/(c_0 min M_i). By the Erdős–Turán inequality with H = (min M_i)^{1/(s+1)}, the discrepancy of ({k·ϑ})_{k∈Q} is at most C(min M_i)^{−1/(s+1)} ≤ C′N^{−ε/(s+1)}. So #(R∩Q) lies between #{k∈Q : {k·ϑ} < θ−η} and #{k∈Q : {k·ϑ} < θ+η}, that is, (θ ± (η + C′N^{−ε/(s+1)}))·#(ℤ²∩Q), within ε_0#(ℤ²∩Q) for large N, uniformly in v. By Lemma S, δ_{a,d}(R△S,v) ≥ 1 for all quadrants and matched edges S at every v and all these pairs. Since τ ≤ 0.035 < 1, these pairs contribute 0 to the bound of Theorem X, whatever witnesses are chosen. Pairs with max(L_1,L_2) ≥ K′N, for a large constant K′, contribute 0 as well. Indeed, R ⊂ [−C_RN, C_RN]². For a quadrant or matched edge S at v, the window mass μ(S∩C) of S in the box C of Lemma S is at least 6.4. The part of it in [−C_RN,C_RN]² has mass at most 8(2C_R+1)/K′, and the rest lies in S∖R, so δ ≥ 6.4−8(2C_R+1)/K′ ≥ 1. The remaining pairs with a,d ≥ 14 have min(L_1,L_2) < N^ε, or N^{1−ε} < max(L_1,L_2) < K′N. There are at most 4ε·log_2²N+O(log N) of them, each contributing at most τ/4 ≤ 0.035/4 < 0.009. So the best lower bound that Theorem X can give for R is ≤ 0.04ε·log_2²N+O(log N) ≲ εln²N. In another lattice frame U ∈ GL_2(ℤ), UR = {m : {m·U^{−T}ϑ} < (F∘U^{−1})(m/N)}, and U^{−T}ϑ satisfies the same Diophantine condition (with c_0/‖U^T‖), so the same holds. ∎ (By the sheet, item (vii), the true norm of these sets is ≥ c ln²N; so Theorem X-type witnesses cannot detect it, which is the point of the example.)

## 9. Summary

* All eight statements are proved: VALID. Corrections: none needed. P2 holds with the larger constant C_0²γ/2 (Section 3). Y′(a) holds with every c < 4.5·10^{−3} (Section 5, Remark 1).
* **Route.** For typical translates, thin sections are counted by expectation. In P1 and P2 the fibre inequality (F) is applied to the columns. In Y′(b), Hardy's test function is used, and the wrong points enter only through their expected weighted number. In Y′(a), the points of tangency of matched slope are averaged, and then Markov's inequality over the pairs of scales and Theorem X are applied. Theorem M is an iterated mean-preserving modulation with a transition set that shrinks. In Proposition J(a), (F) is applied in a frame adapted to e; J(b) and Lemma S use Theorem X and window masses.
* **Code (evidence only).** `code_blind_A2/edge_integral.py` computes the model integrals of matched edges and quadrants. `code_blind_A2/lemma_s_masses.py` computes the window masses used in Lemma S. Outputs are in the `.txt` files.
