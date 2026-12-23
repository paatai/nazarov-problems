Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `beurling-sharp`, problem N148

Level 1: only the hypotheses and the claimed conclusions were given (`blind_statements_A.md`). Read: the brief, `targets/ROLES.md`, the sheet of N148, the statements of Theorems 1 and 2 in `targets/beurling-constructive/constructor_A.md`, and the third-party papers listed in Section 7 (copies only in /tmp). Nothing else of the target folder, of the other targets or of the git history was opened.

Started 16:51 PT, first version 17:00 PT, final version 17:14 PT, Monday 21 December 2026.

## 0. Verdict table

| Claim | Verdict | Remarks |
|---|---|---|
| Q1, first part | **VALID** | proved with p₁ = Λ/((1+ε)(s+2)) ≥ p and h = min(1, εs/N(Λ)), all constants absolute (Theorem 1) |
| Q1, second part | **VALID** | for Λ ≥ 17s, with constant 1/8 and h = min(1, s/N(Λ)); no smallness of E_s(f) is needed (Theorem 2) |
| Q2 (main claim) | **VALID** | with c = 1/2, C = C(A) (Theorem 3); in addition \|E_{Λ_0}(f)\| < θ·min(1, Λ_0/N(Λ_0)) if S(Λ_0) > C(A,θ). Second, independent proof from Theorem B of part I in Section 3.2. (R) cannot be dropped (Remark 3.5) |
| Q3 | **VALID** | with \|E_Λ(f)\| ≥ 0.9·exp(−Λ/Λ_1) and c = 1/(100(A+1)) (Theorem 4). Uses Theorem 2(a) of the constructive part; Lemma A in Section 4.2 is my own proof of that statement with an absolute constant c_0 in place of 1/10, so Q3 does not depend on the import |
| Q4 | **VALID** | the hypothesis m_j ≤ cβ² can be replaced by m_j ≤ 1/30 (for m_j ≥ cβ² the inequality is trivial anyway); E_{n_j}(f) ≤ e^{−ℓ_j} is not used for the index j, only for j+1 (Theorem 5) |
| Q5, comparison | **VALID** | Sections 7.1, 7.2 |
| Q5, "not in print" | **needs a qualification for Q2 and Q1** | nothing found in print that contains Q1, Q3 or Q4, or Q2 in this form. But Q2 *follows* from Theorem B of part I by Bernstein's inequality (Section 3.2), and the exponent of Q1 is already in the Comparison Lemma of the source for polynomials (Section 7.3) |

No statement among Q1–Q4 has to be corrected.

**Route.** One lemma (Section 1). For a trigonometric polynomial P of degree N with ‖P‖ ≤ 2 the function v = log 2 + Nr − log|P| is nonnegative and superharmonic in every disc of radius r centred at a real point (Bernstein), so by the Poisson–Jensen formula its mean over a set E contained in an interval J of length a ≤ r/4, |E| ≥ τa, is at most (1 + log(30/τ)/log(r/2a))·v(x_0), where x_0 is an end point of J. Q1 is this lemma applied to a component J of {|f| < e^{−s}}; Q4 is the same with the radius r = m_j^{1/2}. Q2 follows from Q1 by going down from Λ_0 to 5 (total growth of the level sets ≤ 2π; this uses S(Λ_0)) and then up from Λ_0 to Λ (the exponent doubles at each step). Q3: the function of Theorem 2(a) times a polynomial of degree O(Λ_1) with a zero of order ≥ Λ_1.

**Conventions.** log is natural; μ(s) = |E_s(f)|; "arc" = interval of 𝕋. A function in 𝒯_N is P(x) = Σ_{|k|≤N} c_k e^{ikx}, c_k ∈ ℂ; it extends to an entire function P(z).

---

## 1. The key lemma

**Lemma 1.** Let N ≥ 0, P ∈ 𝒯_N, ‖P‖ ≤ 2, a > 0, let J ⊂ ℝ be a closed interval of length a with an end point x_0, let E ⊂ J be measurable with |E| ≥ τa, 0 < τ ≤ 1, and let s, Λ be real numbers with |P(x_0)| ≥ e^{−s}/2 and |P| ≤ 2e^{−Λ} on E. Then for every r ≥ 4a

  (1.1) Λ + Nr ≤ (s + Nr + 2)·(1 + log(30/τ)/log(r/(2a))).

*Proof.* Translations and x → −x preserve 𝒯_N, so let x_0 = 0, J = [0,a].

(Growth.) For Im z ≥ 0 put w = e^{iz}, |w| ≤ 1. Then e^{iNz}P(z) = Σ c_k w^{k+N} is a polynomial in w, bounded by 2 on |w| = 1, so |P(x+iy)| ≤ 2e^{Ny} for y ≥ 0; the same for y ≤ 0. Hence |P(z)| ≤ 2e^{Nr} for |z| ≤ r.

(Poisson–Jensen.) P ≢ 0 since P(0) ≠ 0. Both sides of (1.1) are continuous in r and the moduli of the zeros of P form a discrete set, so we may assume (increasing r slightly) that P ≠ 0 on |z| = r. Let K = log 2 + Nr and v = K − log|P| ≥ 0 on |z| ≤ r. Let w_1, …, w_d be the zeros of P in |z| < r with multiplicity and
 g(z,w) = log|(r² − w̄z)/(r(z−w))|, p(z,θ) = (r²−|z|²)/|re^{iθ}−z|².
Then for |z| < r, P(z) ≠ 0,
 (1.2) v(z) = (1/2π)∫_0^{2π} p(z,θ) v(re^{iθ}) dθ + Σ_k g(z,w_k), all terms ≥ 0.

(Means over E.) For a function φ on E let ⟨φ⟩ = |E|^{−1}∫_E φ. Put u = r/(2a) ≥ 2. We claim that, for all θ and all w with 0 < |w| < r,
 (1.3) p(x,θ) ≤ (1 + B/log u)·p(0,θ) for 0 ≤ x ≤ a, ⟨g(·,w)⟩ ≤ (1 + B/log u)·g(0,w), B := log(30/τ).
Note p(0,θ) = 1 and g(0,w) = log(r/|w|), and B ≥ log(4e²/τ) = log(4/τ) + 2 ≥ 2.

 (i) p(x,θ) ≤ (r+a)/(r−a) = 1 + 2a/(r−a) ≤ 1 + (8/3)a/r = 1 + (4/3)/u ≤ 1 + (4/(3e))/log u, since (log u)/u ≤ 1/e.

 (ii) |w| ≤ 2a. The mean over E of log(1/|x−w|) ≤ log(1/|x−Re w|) is largest if E is an interval of length |E| centred at Re w; hence it is ≤ log(2/|E|) + 1. Also log|1 − w̄x/r²| ≤ 2a²/r² ≤ 1/8. So ⟨g(·,w)⟩ ≤ log r + log(2/(τa)) + 1 + 1/8 = log u + log(4/τ) + 9/8 ≤ log u + B, while g(0,w) ≥ log u > 0. Hence ⟨g(·,w)⟩/g(0,w) ≤ 1 + B/log u.

 (iii) 2a < |w| ≤ (2ar)^{1/2}. For 0 ≤ x ≤ a, g(x,w) − g(0,w) = log(|w|/|w−x|) + log|1 − w̄x/r²| ≤ log 2 + a/r ≤ log 2 + 1/4 < 1, and g(0,w) = log(r/|w|) ≥ ½ log u. So g(x,w) ≤ (1 + 2/log u) g(0,w).

 (iv) |w| > max(2a, (2ar)^{1/2}). g(·,w) is positive and harmonic in |z| < |w|, so by Harnack's inequality g(x,w) ≤ ((|w|+a)/(|w|−a)) g(0,w) ≤ (1 + 4a/|w|) g(0,w), and 4a/|w| ≤ 4a/(2ar)^{1/2} = 2u^{−1/2} ≤ (4/e)/log u < 2/log u, since (log u)/u^{1/2} ≤ 2/e.

This proves (1.3). Taking the mean of (1.2) over E and using (1.3) and (1.2) at z = 0,
 ⟨v⟩ ≤ (1 + B/log u) v(0).
Finally v ≥ K − log(2e^{−Λ}) = Λ + Nr on E, and 0 ≤ v(0) = K − log|P(0)| ≤ log 2 + Nr + s + log 2 ≤ s + Nr + 2. ∎

**Lemma 2 (components).** Let f ∈ C(𝕋), ‖f‖ = 1, 0 < s < Λ, G = {|f| < e^{−s}}, |E_Λ(f)| > 0. Then E_Λ(f) ⊂ G ⊂ E_s(f), G is an open set ≠ 𝕋, its components are countably many open arcs J, and |f| = e^{−s} at the end points of J. There is a component J with |E_Λ(f)∩J| ≥ |J|·|E_Λ(f)|/|G| > 0. If moreover Λ ≥ s+1, P ∈ 𝒯_N and ‖f−P‖ ≤ e^{−Λ}, then ‖P‖ ≤ 2, |P| ≤ 2e^{−Λ} on E_Λ(f) and |P| ≥ e^{−s} − e^{−Λ} ≥ e^{−s}/2 at the end points of all J.

*Proof.* |f| = 1 > e^{−s} somewhere, so G ≠ 𝕋; the statement on end points is continuity. If |E_Λ∩J| < |J||E_Λ|/|G| for all J, then summation over J gives |E_Λ| < |E_Λ|. The rest is clear (e^{−1} < 1/2). ∎

(The open set G is used instead of E_s(f) because a closed level set of a merely continuous f can be a Cantor set of positive measure without any component of positive length.)

---

## 2. Q1

**Theorem 1.** Let f be admissible, 5 ≤ s ≤ Λ, N = N(Λ) < ∞, 0 < ε ≤ 1, h = min(1, εs/N). If |E_s(f)| ≤ h/4, then
 (2.1) |E_Λ(f)| ≤ 15·h·(2|E_s(f)|/h)^{p₁}, p₁ = Λ/((1+ε)(s+2)).

*Proof.* Let μ(Λ) > 0. If p₁ ≤ 1, then μ(Λ) ≤ μ(s) = (h/2)(2μ(s)/h) ≤ (h/2)(2μ(s)/h)^{p₁}, as 2μ(s)/h ≤ 1/2. Let p₁ > 1; then Λ > s+2. By definition of N, λ_N ≥ Λ, so there is P ∈ 𝒯_N with ‖f−P‖ ≤ e^{−Λ}. Take J from Lemma 2, a = |J| ≤ μ(s) ≤ h/4, τ = μ(Λ)/μ(s) ≤ μ(Λ)/|G|, and apply Lemma 1 to E = E_Λ(f)∩J, r = h ≥ 4a. As Nh ≤ εs, we have s + Nh + 2 ≤ (1+ε)(s+2), so
 p₁ ≤ (Λ+Nh)/(s+Nh+2) ≤ 1 + log(30/τ)/log(h/(2a)).
Since a ≤ μ(s), log(30/τ) ≥ (p₁−1) log(h/(2μ(s))), i.e. μ(Λ) = τμ(s) ≤ 30μ(s)(2μ(s)/h)^{p₁−1} = 15h(2μ(s)/h)^{p₁}. ∎

**Q1, first part, follows with C = 15, c = 1:** p = (Λ−15)/((1+ε)(s+15)) ≤ p₁ and 15μ(s)/h ≤ 1, so for p ≥ 0: (2μ(s)/h)^{p₁} ≤ (2μ(s)/h)^p ≤ (15μ(s)/h)^p, and for p < 0 the right side of the claim is ≥ 15h, which is ≥ the right side of (2.1).

**Theorem 2.** Let f be admissible, s ≥ 5, 17s ≤ Λ, N = N(Λ) < ∞, h = min(1, s/N). Then |E_s(f)| ≥ |E_Λ(f)| + (1/8)·min(|E_Λ(f)|, h).

*Proof.* Let μ(Λ) > 0, G and P as in Lemma 2, J a component of G with |E_Λ∩J| > 0, a = min(|J|, h/4), J′ ⊂ J a sub-arc of length a that has an end point x_0 of J as its end point. Suppose |J∖E_Λ| < a/2. Then |E_Λ∩J′| > a/2, and Lemma 1 (τ = 1/2, r = h ≥ 4a, log(r/2a) ≥ log 2, Nh ≤ s) gives Λ ≤ (2s+2)(1 + log 60/log 2) < 6.91·2.4·s < 17s, a contradiction. So |J∖E_Λ| ≥ a/2 ≥ (1/8)min(|J|,h) ≥ (1/8) min(|E_Λ∩J|, h). Summation over J: μ(s) − μ(Λ) ≥ |G∖E_Λ| ≥ (1/8)Σ_J min(|E_Λ∩J|, h) ≥ (1/8) min(μ(Λ), h). ∎

**Remark 2.1 (sharpness of the exponent; degenerate cases).** f = ((1+cos x)/2)^k has one zero of order 2k at π, |E_s(f)| = 4 arcsin(e^{−s/(2k)}) ≈ 4e^{−s/(2k)}, so log(1/|E_Λ|)/log(1/|E_s|) → Λ/s if s/k → ∞; here N(Λ) = k = n_0 (λ_n = ∞) and h = min(1,cεs/k) = 1. So no exponent (1+η)Λ/s, η > 0, is possible. If λ is bounded, sup λ_n = L, then N(Λ) = ∞ for Λ > L and Q1 says nothing, which is right (Remark 3.5). For Λ close to s the exponent is < 1 and the claim is trivial.

---

## 3. Q2 (main claim)

### 3.1. Proof from Q1

Assume (R) with A ≥ 2. Since N(5) = n_0, (R) gives N(5·2^i) ≤ A^i n_0, so N(s) < ∞ for all s. For K ≥ 1 put A_K = A^{⌈log₂K⌉}; then N(Ks) ≤ A_K N(s) for s ≥ 5. Put H(s) = min(1, s/N(s)), s ≥ 5.

**Theorem 3.** Let (R) hold. (a) For every θ ∈ (0,1] there is C(A,θ) such that S(Λ_0) > C(A,θ), Λ_0 ≥ 5, implies |E_{Λ_0}(f)| < θH(Λ_0) for every admissible f. (b) There is C = C(A) such that S(Λ_0) ≥ C implies |E_Λ(f)| ≤ exp(−Λ/(2Λ_0)) for every admissible f and every Λ ≥ Λ_0.

Fix K = 17, s_i = K^{−i}Λ_0 for i = 0, …, I, where s_I ≥ 5 > s_I/K.

**Step 1. S(Λ_0) ≤ C_1 Σ_{i=0}^I H(s_i), C_1 = C_1(A).** Split {n ≥ n_0} into B_0 = {n ≥ N(s_0)}, B_i = {N(s_i) ≤ n < N(s_{i−1})} (1 ≤ i ≤ I), B_{I+1} = {n_0 ≤ n < N(s_I)}.
 - 1 ≤ i ≤ I: on B_i, λ_n < s_{i−1} = Ks_i and N(s_i) ≤ n ≤ A_K N(s_i). So the sum over B_i is ≤ Σ_{n=N(s_i)}^{A_K N(s_i)} (1/n) min(1, Ks_i/N(s_i)) ≤ (1+log A_K) K H(s_i).
 - B_{I+1}: λ_n < s_I < 5K and n_0 ≤ n < N(5K) ≤ A_K n_0, so the sum is ≤ (1+log A_K) min(1, 5K/n_0) ≤ (1+log A_K) K A_K H(s_I), because H(s_I) ≥ min(1, 5/(A_K n_0)).
 - B_0: let N_0 = N(Λ_0). If N_0 ≥ Λ_0, the sum is ≤ Λ_0 Σ_{n≥N_0} n^{−2} ≤ 2Λ_0/N_0 = 2H(s_0). If N_0 < Λ_0, it is ≤ Σ_{N_0≤n≤Λ_0} 1/n + Λ_0 Σ_{n>Λ_0} n^{−2} ≤ 3 + log(Λ_0/N_0). For all i with s_i ≥ max(5, N_0) we have N(s_i) ≤ N_0 ≤ s_i, so H(s_i) = 1; there are at least log_K(Λ_0/max(5,N_0)) ≥ log_K(Λ_0/N_0) − 1 such i. Hence the sum is ≤ 3 + log K + (log K) Σ_i H(s_i), and H(s_0) = 1. ∎

**Step 2 (downwards, no lag).** Let f be admissible and μ(Λ_0) ≥ θH(Λ_0). Then μ(s_i) ≥ θ_1 H(s_i) for 0 ≤ i ≤ I, with θ_1 = min(θ, 1/(60A_K²)).
 Induction on i. Let h_i = min(1, s_{i+1}/N(s_i)). Then H(s_i)/K ≤ h_i ≤ H(s_i), and H(s_{i+1}) ≤ A_K h_i because N(s_i) ≤ A_K N(s_{i+1}). If μ(s_{i+1}) > h_i/4, then μ(s_{i+1}) ≥ H(s_{i+1})/(4A_K) ≥ θ_1 H(s_{i+1}). If μ(s_{i+1}) ≤ h_i/4, use Theorem 1 with (s,Λ) = (s_{i+1}, s_i), ε = 1: here p₁ = 17s_{i+1}/(2(s_{i+1}+2)) ≥ 17/2.8 > 2, so
  θ_1 h_i ≤ θ_1 H(s_i) ≤ μ(s_i) ≤ 15h_i (2μ(s_{i+1})/h_i)²,
 hence μ(s_{i+1}) ≥ (h_i/2)(θ_1/15)^{1/2} ≥ H(s_{i+1})(θ_1/15)^{1/2}/(2A_K) ≥ θ_1 H(s_{i+1}), the last step because θ_1 ≤ 1/(60A_K²). ∎

**Step 3 (proof of (a)).** Let μ(Λ_0) ≥ θH(Λ_0) for some admissible f. By Theorem 2 with (s,Λ) = (s_{i+1}, s_i) and Step 2, for 0 ≤ i < I,
 μ(s_{i+1}) ≥ μ(s_i) + (1/8) min(μ(s_i), h_i) ≥ μ(s_i) + (θ_1/(8K)) H(s_i)
(θ_1 ≤ 1). Summation: 2π ≥ μ(s_I) ≥ (θ_1/(8K)) Σ_{i<I} H(s_i), so Σ_{i≤I} H(s_i) ≤ 1 + 16πK/θ_1, and S(Λ_0) ≤ C_1(1 + 16πK/θ_1) =: C(A,θ) by Step 1. This is (a). ∎

**Step 4 (upwards; proof of (b)).** Let t_j = 2^jΛ_0, ε_j = 2^{−j/2}/16, h′_j = min(1, ε_j t_j/N(t_{j+1})), b = log(30A), θ = e^{−2b−2}/(32A). Assume S(Λ_0) ≥ C := max(C(A,θ)+1, 3 + log 40). By the estimate of B_0 above with N_0 replaced by 1, S(Λ_0) ≤ Σ_{n≥1} min(Λ_0,n)/n² ≤ 3 + log Λ_0, so Λ_0 ≥ 40. Therefore Π_j (1+ε_j)(1+2/t_j) ≤ exp(Σε_j + 4/Λ_0) ≤ exp(0.22 + 0.1) < 2.
 Let y_j = log(h′_j/(2μ(t_j))) ∈ (−∞, ∞].
 - *Start.* h′_0 ≥ H(Λ_0)/(16A) and μ(Λ_0) < θH(Λ_0) by (a), so y_0 ≥ log(1/(32Aθ)) = 2b+2.
 - *Step.* If y_j ≥ log 2, then μ(t_j) ≤ h′_j/4 and Theorem 1 with (s,Λ,ε) = (t_j, t_{j+1}, ε_j) gives μ(t_{j+1}) ≤ 15h′_j e^{−p_j y_j}, p_j = 2/((1+ε_j)(1+2/t_j)). Also ε_{j+1}t_{j+1} ≥ ε_j t_j and N(t_{j+2}) ≤ A N(t_{j+1}), so h′_{j+1} ≥ h′_j/A. Hence y_{j+1} ≥ p_j y_j − b.
 Let q_j = p_0⋯p_{j−1} (q_0 = 1); then 2^{j−1} ≤ q_j ≤ 2^j. As long as the step applies, y_{j+1}/q_{j+1} ≥ y_j/q_j − b/q_{j+1}, so y_j ≥ q_j(y_0 − bΣ_{i≥1}2^{1−i}) ≥ q_j(y_0 − 2b) ≥ 2q_j ≥ 2^j > log 2; so by induction the step applies for all j and y_j ≥ 2^j. Consequently μ(t_j) = (h′_j/2)e^{−y_j} ≤ exp(−2^j). If t_j ≤ Λ < t_{j+1}, then μ(Λ) ≤ μ(t_j) ≤ exp(−2^j) ≤ exp(−Λ/(2Λ_0)). For Λ = ∞ let j → ∞. ∎

**Remark 3.1 (the equivalent form).** Let |f| ≤ e^{−Λ} on E, |E| > 0. If Λ ≥ Λ_0 then |E| ≤ exp(−cΛ/Λ_0), i.e. Λ ≤ c^{−1}Λ_0 log(1/|E|); if Λ < Λ_0 then Λ ≤ Λ_0 log(2πe/|E|). So Λ ≤ CΛ_0 log(C/|E|), i.e. 1 ≤ (C/|E|)^{CΛ_0} sup_E|f|. Conversely this form gives |E_Λ| ≤ C exp(−Λ/(CΛ_0)) ≤ exp(−Λ/(2CΛ_0)) for Λ ≥ C′Λ_0; since S(C′Λ) ≤ S(Λ) + 3 + log C′ (only n ≥ Λ contribute to the difference), the claim follows after enlarging the constant in S(Λ_0) ≥ C. This is the exact meaning of "equivalently (up to constants)".

**Remark 3.2 (where the hypotheses enter).** (R) is used only through N(Ks) ≤ A_K N(s): in Step 1 (blocks), Step 2 (H(s_{i+1}) ≤ A_K h_i) and Step 4 (h′_{j+1} ≥ h′_j/A). No comparison of λ_n with n is needed: if λ_n ≫ n then H = 1 and all steps are as for polynomials.

**Remark 3.3 (test cases).** (1) λ_n = ∞ for n ≥ n_0 (f ∈ 𝒯_{n_0}): N ≡ n_0, (R) holds, S(Λ) = log(Λ/n_0) + O(1) for Λ ≥ n_0, so Λ_0 = C′n_0, and Q2 is Remez's inequality for 𝒯_{n_0} up to the constant. The same for λ_n = ∞ from some later index on. (2) λ_n = βn (β ≤ 1, βn_0 ≥ 5): (R) with A = 2, S(Λ) = β log(Λ/(βn_0)) + O(β) for Λ ≥ βn_0, so Λ_0 = n_0 e^{O(1/β)}. (3) λ_n = n²: S(Λ) = log(Λ/n_0) + O(1) for Λ ≥ n_0; Λ_0 = C′n_0, although the polynomials used at level Λ have degree Λ^{1/2} ≫ Λ_0. (4) λ_n = n/log n: H(s) ≈ 1/log s, S(Λ) = log(log Λ/log n_0) + O(1/log n_0), Λ_0 = n_0^{C′}. Here Theorem 3(a), |E_{Λ_0}| ≤ θ/log Λ_0, is much stronger than what Theorem 1 of the constructive part gives at the single level Λ_0 (a constant), and h ≈ 1/log Λ is smaller than any constant; a proof that starts from "|E_{Λ_0}| ≤ δ" would fail, one really needs the sum over all levels (Steps 2, 3). (5) λ_n = n^{1/2}: S(∞) ≤ C n_0^{−1/2}, the hypothesis S(Λ_0) ≥ C is empty, as it should be. (6) f complex-valued: only log|P| enters.

**Remark 3.4 (quantifiers).** C depends on A only (not on n_0, λ, f), c = 1/2 is absolute. For every M there is C(A,M) such that S(Λ_0) ≥ C(A,M) gives |E_Λ| ≤ exp(−MΛ/Λ_0) (take θ smaller).

**Remark 3.5 ((R) cannot be dropped).** Let n_0 ≥ 1, C ≥ 2, L ≥ n_0e^C, λ_n = L for all n ≥ n_0. Then S(Λ_0) ≥ Σ_{n_0≤n≤Λ_0}1/n ≥ C for Λ_0 = n_0e^C. Let g = ((1+cos x)/2)^{n_0}, δ = e^{−L}, f = max(g−δ, 0)/(1−δ). Then ‖f‖ = 1, |f−g| ≤ δ, so f is admissible, but f = 0 on the arc {g ≤ δ}, and |E_Λ(f)| does not tend to 0 as Λ → ∞. ((R) fails: N(2L) = ∞.)

### 3.2. Second proof of Q2, from Theorem B of part I (this matters for Q5)

**Imported (Nazarov–Sodin–Volberg, part I, Theorem B; checked in arXiv:math/0208233, p. 5, definitions pp. 3–4).** Let a : [1,∞) → (0,∞) be nondecreasing and C¹ (or piecewise linear, with left derivatives), M_0 = 1, M_j = M_{j−1}a(j), g ∈ C^∞([0,1]), ‖g^{(j)}‖_{[0,1]} ≤ M_j for all j ≥ 0. Let 𝔫 be the largest integer with Σ_{log(1/‖g‖)<j≤𝔫} 1/a(j) < e (Bang degree), γ = sup_{s≥1} s a′(s)/a(s), Γ = 4e^{4+γ}. Then ‖g‖_I ≤ (Γ|I|/|E|)^{2𝔫}‖g‖_E for every interval I ⊂ [0,1] and measurable E ⊂ I.

*Proof of Q2.* Let (R) hold, f admissible. Replacing f by Re(c̄f), c = f(x*), |f(x*)| = 1, we may assume that f is real (‖·‖ = 1 is kept, E_n does not increase, |f| does not increase). D_1, D_3, D_4 depend on A only. Let ν_k = N(5·2^k), k ≥ 0; ν_0 = n_0, ν_{k+i} ≤ A^iν_k. Let Q_k ∈ 𝒯_{ν_k}, ‖f−Q_k‖ ≤ e^{−5·2^k}. From f = Q_0 + Σ(Q_{k+1}−Q_k) and Bernstein's inequality ‖T^{(j)}‖ ≤ n^j‖T‖ (T ∈ 𝒯_n), f ∈ C^∞(𝕋) and
 ‖f^{(j)}‖ ≤ m_j := (1+e^{−5})n_0^j + 2Σ_{k≥0} ν_{k+1}^j e^{−5·2^k}, 1 ≤ m_0 ≤ 1.03.
 *m_j ≤ D_1N(max(5,j))·m_{j−1} for j ≥ 1.* Let L = log A, let k_0 ≥ 0 be minimal with 5·2^{k_0} ≥ (1+L)j, X = ν_{k_0+1}. The terms with nodes ≤ X (the first one and k ≤ k_0) contribute at most X·m_{j−1}. For k = k_0+i, i ≥ 1, the term is ≤ 2A^{ij}X^j exp(−5·2^{k_0}2^i) ≤ 2X^je^{−5·2^{k_0}}e^{−ij}, because 2^i−1 ≥ i and 5·2^{k_0} ≥ (1+L)j. As Σ_{i≥1}e^{−ij} < 1, their sum is ≤ X·2X^{j−1}e^{−5·2^{k_0}} ≤ X·m_{j−1} (the term k = k_0 of m_{j−1}). So m_j ≤ 2Xm_{j−1}, and 5·2^{k_0+1} ≤ 4(1+L)max(5,j), so X ≤ C(A)N(max(5,j)).
 *Majorant.* Let κ = log₂A ≥ 1 and a(s) = 2πD_1·5^κ·sup_{t≥5} N(t)min(1,(s/t)^κ), s ≥ 1. Then a is nondecreasing, a(j) ≥ 2πD_1N(max(5,j)), a(s) ≤ D_3N(max(5,s)) by (R), and a((1+δ)s) ≤ (1+δ)^κa(s); so the piecewise linear function with the values a(j) at the integers has γ ≤ 2A. The function g(t) = f(x_0+2πt)/m_0 on [0,1] satisfies ‖g^{(j)}‖ ≤ (2π)^jm_j/m_0 ≤ Π_{i≤j}a(i), and log(1/‖g‖) ≤ 0.03.
 *Bang degree.* H(s_i) ≤ s_i/N(s_i) ≤ 1.5·Σ_{s_i/17<j≤s_i} 1/N(max(5,j)) (there are ≥ 0.7s_i integers j in this range), so by Step 1, S(Λ_0) ≤ D_4Σ_{1≤j≤Λ_0} 1/a(j). Hence S(Λ_0) ≥ eD_4 implies 𝔫 < Λ_0.
 Theorem B with I = [0,1] gives 1 = ‖f‖ ≤ (2πΓ/|E|)^{2Λ_0} sup_E|f| for every measurable E, |E| > 0, which is Q2 (second form, Remark 3.1). ∎

So, up to constants, Q2 is a corollary of Theorem B of part I: (R) is the regularity condition γ < ∞ of part I in terms of λ. The proof in 3.1 is independent of this (no derivatives, no Bang inequality), and Q3 (sharpness) is not contained in part I.

---

## 4. Q3

### 4.1. Proof

**Imported.** Theorem 2(a) of `targets/beurling-constructive/constructor_A.md` (allowed, stated there as verified): *if n_0 ≥ 1 is an integer, (λ_n)_{n≥n_0} is nondecreasing with values in [5,∞], Λ ∈ [5,∞] and S(Λ) ≤ 1/10, then there is a real even f_0 ∈ C(𝕋), ‖f_0‖ = 1, E_n(f_0) ≤ e^{−λ_n} for n ≥ n_0, |f_0| ≤ e^{−Λ} on {π/2 ≤ |x| ≤ π}.* No regularity is required there.

**Theorem 4.** Assume (R′), Λ_1 ≥ 5 and S(Λ_1) ≤ c_A := 1/(100(A+1)). Then there is an admissible f (real, even) with |E_Λ(f)| ≥ 0.9·exp(−Λ/Λ_1) for all Λ ≥ 0.

*Proof.* Let B = A+1 ≥ 3, n_0′ = ⌈n_0/2⌉, λ′_n = Bλ_{max(n,n_0)} for n ≥ n_0′; this is nondecreasing with values in [5,∞).

(Hypothesis of the imported theorem.) Let S′ = Σ_{n≥n_0′} min(λ′_n, BΛ_1, n)/n². The terms with n ≥ n_0 add up to at most B·S(Λ_1). Put κ = min(λ_{n_0}, Λ_1, n_0). The terms with n_0/2 ≤ n < n_0 are ≤ Bκ·4/n_0² each, and there are at most n_0/2 of them: ≤ 2Bκ/n_0. On the other hand S(Λ_1) ≥ Σ_{n_0≤n<2n_0} κ/(4n_0²) = κ/(4n_0). So S′ ≤ 9B·S(Λ_1) ≤ 1/10. Let f_0 be the function for (λ′, n_0′, BΛ_1): E_n(f_0) ≤ e^{−λ′_n} for n ≥ n_0′ and |f_0| ≤ e^{−BΛ_1} on {π/2 ≤ |x| ≤ π}.

(The factor.) Let m = ⌈8BΛ_1⌉, k = ⌊m/4⌋, y = (1+cos x)/2 = cos²(x/2) and q(x) = Σ_{j=k}^m C(m,j) y^j(1−y)^{m−j} ∈ 𝒯_m, the probability that a binomial variable Bin(m,y) is ≥ k. So 0 ≤ q ≤ 1, and for |x| ≤ π/2 (y ≥ 1/2), by monotonicity in y and Hoeffding's inequality, 1−q ≤ P(Bin(m,1/2) ≤ m/4) ≤ exp(−2m/16) ≤ e^{−BΛ_1}. Therefore ‖f_0(1−q)‖ ≤ e^{−BΛ_1} (on |x| ≤ π/2 the second factor is small, elsewhere the first).
 Let F = f_0q, f = F/‖F‖. |f_0| = 1 is attained in |x| < π/2, so 1 ≥ ‖F‖ ≥ 1 − e^{−BΛ_1} ≥ 1/2 and E_n(f) ≤ 2E_n(F).

(f is admissible.) Let n ≥ n_0.
 - If λ_n < Λ_1: E_n(F) ≤ E_n(f_0) + ‖f_0(1−q)‖ ≤ e^{−Bλ_n} + e^{−BΛ_1} ≤ 2e^{−Bλ_n}; E_n(f) ≤ 4e^{−2λ_n}e^{−λ_n} ≤ e^{−λ_n}.
 - If λ_n ≥ Λ_1, then N_1 := N(Λ_1) < ∞ and n ≥ N_1. From S(Λ_1) ≥ Σ_{N_1≤j<2N_1} min(Λ_1,N_1)/(4N_1²) = ¼min(Λ_1/N_1, 1) we get Λ_1/N_1 ≤ 4c_A, N_1 ≥ 25BΛ_1 ≥ 2m (m ≤ 8BΛ_1+1 ≤ 9BΛ_1). So n−m ≥ n/2 ≥ n_0/2, n−m ≥ n_0′. If T ∈ 𝒯_{n−m} is a best approximation of f_0, then Tq ∈ 𝒯_n, so E_n(F) ≤ E_{n−m}(f_0) ≤ exp(−Bλ_l), l = max(n−m, n_0). Since n ≤ 2l, (R′) gives λ_n ≤ λ_{2l} ≤ Aλ_l. So E_n(f) ≤ 2e^{−Aλ_l−λ_l} ≤ 2e^{−5}e^{−λ_n} ≤ e^{−λ_n}.

(Level sets.) Let |x−π| = t ≤ π/2 (mod 2π). Then y = sin²(t/2) ≤ t²/4 and q(x) ≤ 2^m y^k ≤ 2^m(t/2)^{2k}, |f| ≤ 2e^{−BΛ_1}q ≤ q. Since m ≥ 120, k ≥ 30 and m ≤ 4k+3 ≤ 4.1k, we get |f(x)| ≤ (2^{2.05}t/2)^{2k} ≤ (2.1t)^{2k}. So |f| ≤ e^{−Λ} for t ≤ e^{−Λ/(2k)}/2.1 (< π/2), and |E_Λ(f)| ≥ (2/2.1)e^{−Λ/(2k)} ≥ 0.9e^{−Λ/Λ_1}, because 2k ≥ m/2 − 2 ≥ 4BΛ_1 − 2 ≥ Λ_1. ∎

**Remark 4.1.** (R′) is used only for n ≥ N(Λ_1). If sup λ_n < Λ_1 (N(Λ_1) = ∞), only the first case occurs. If S(5) > c_A, there is no Λ_1 and the claim is empty; this is part of the gap between the constants c and C. The same proof gives |E_Λ(f)| ≥ c exp(−Λ/(DΛ_1)) for any D, with c_A replaced by c(A,D).

**Remark 4.2 (the sharpness statement in Q3).** S is continuous and nondecreasing in Λ. Under (R) and (R′) let S(Λ_*) = C and S(Λ_1) = c (constants of Q2, Q3). Then the best M(Λ) in |E_Λ| ≤ exp(−M(Λ)) satisfies Λ/(2Λ_*) ≤ M(Λ) ≤ CΛ/Λ_1 + C for Λ ≥ Λ_*. So the claim "sharp up to the value of the constant in S(Λ_0) = const" is correct; Λ_* and Λ_1 need not be comparable (λ_n = βn: βn_0e^{C/β} against βn_0e^{c/β}).

### 4.2. The imported statement, own proof with an absolute constant

**Lemma A.** There is an absolute constant c_0 ∈ (0, 1/10] such that for all integers n_0 ≥ 1, nondecreasing (λ_n)_{n≥n_0} with values in [5,∞] and Λ ∈ [5,∞] with S(Λ) ≤ c_0 there is a real even f_0 ∈ C(𝕋) with ‖f_0‖ = 1, E_n(f_0) ≤ e^{−λ_n} for n ≥ n_0 and |f_0| ≤ e^{−Λ} on {π/4 ≤ |x| ≤ π}.

*Proof.* Let L_n = min(λ_n, Λ), nondecreasing, ≥ 5. For n ≥ n_0, c_0 ≥ S(Λ) ≥ Σ_{n≤j<2n} min(L_n,n)/(4n²) = ¼min(L_n/n, 1). As c_0 < 1/4, L_n ≤ 4c_0n for all n ≥ n_0. So L_n < ∞, n_0 ≥ 5/(4c_0) ≥ 1/c_0, and min(λ_n,Λ,n) = L_n. Put ν_k = 2^kn_0 and b_k = ⌈L_{ν_{k+1}} + 2 log ν_k + 2⌉, k ≥ 0, and let (δ_j) be the sequence that contains the number e/ν_k exactly b_k times, k = 0, 1, 2, ….
 *Sum of the δ_j.* Σ_{ν_{k+1}≤j<ν_{k+2}} L_j/j² ≥ L_{ν_{k+1}}/(4ν_{k+1}) = L_{ν_{k+1}}/(8ν_k), so Σ_k L_{ν_{k+1}}/ν_k ≤ 8S(Λ) ≤ 8c_0. Also Σ_k (2 log ν_k + 3)/ν_k ≤ (4 log n_0 + 9)/n_0 ≤ C n_0^{−1/2} ≤ Cc_0^{1/2}. So Σ_jδ_j ≤ e(8c_0 + Cc_0^{1/2}) ≤ π/4 if c_0 is small enough (absolute).
 *Fourier coefficients.* Let φ be the distribution of ΣX_j, X_j independent and uniform on [−δ_j,δ_j]. It is a symmetric probability measure on [−π/4,π/4] with φ̂(j) = Π_i sin(jδ_i)/(jδ_i), real, even, φ̂(0) = 1. For j ≥ ν_k the b_k factors with δ_i = e/ν_k are ≤ 1/e in modulus, so |φ̂(j)| ≤ e^{−b_k}. Therefore
  T_k := Σ_{|j|≥ν_k}|φ̂(j)| ≤ 2Σ_{i≥k}ν_ie^{−b_i} ≤ 2e^{−2}Σ_{i≥k}ν_i^{−1}e^{−L_{ν_{i+1}}} ≤ (4e^{−2}/ν_k)e^{−L_{ν_{k+1}}} ≤ e^{−L_{ν_{k+1}}}.
 In particular Φ(x) = Σ_jφ̂(j)e^{ijx} converges absolutely, Φ/(2π) is the density of φ, and Φ = 0 for π/4 ≤ |x| ≤ π.
 *The function.* Let N_1 = N(Λ) ∈ [n_0,∞], F(x) = Σ_{|j|≤N_1}φ̂(j)e^{ijx} (F = Φ if N_1 = ∞). F is real and even, and ‖F‖ ≥ 1 since its mean is 1. If ν_k ≤ n < ν_{k+1}, then Σ_{|j|>n}|φ̂(j)| ≤ T_k ≤ e^{−L_{ν_{k+1}}} ≤ e^{−L_n}. So for n_0 ≤ n < N_1: E_n(F) ≤ e^{−L_n} = e^{−λ_n}; for n ≥ N_1: E_n(F) = 0; and if N_1 < ∞, then |F| = |F−Φ| ≤ e^{−L_{N_1}} = e^{−Λ} on {π/4 ≤ |x| ≤ π}. Put f_0 = F/‖F‖. ∎

With Lemma A instead of the import, the proof of Theorem 4 gives the same result with c_A = c_0/(10(A+1)) (then S′ ≤ 9B·S(Λ_1) ≤ c_0, and all other uses of c_A only need c_A ≤ 1/(100B)).

---

## 5. Q4

**Theorem 5.** Let 0 < β ≤ 1, ‖f‖ = 1, n < n′ positive integers, 5 ≤ ℓ ≤ n, ℓ′ ≥ 8ℓ, ℓ′ ≥ βn′, E_{n′}(f) ≤ e^{−ℓ′}, m = |E_ℓ(f)|, m′ = |E_{ℓ′}(f)|. If 0 < m ≤ 1/30 and m′ > 0, then
 log(1/m′) ≥ (β/12)·min(n′/n, m^{−1/2})·log(1/m).

*Proof.* Put s = ℓ, Λ = ℓ′ ≥ 8s ≥ 40, N = n′, P ∈ 𝒯_N with ‖f−P‖ ≤ e^{−Λ}. Take J from Lemma 2, a = |J| ≤ m, τ = m′/m, and r = m^{1/2} in Lemma 1; r ≥ 4a since m^{1/2} ≤ 1/4. We have log(r/(2a)) ≥ log(1/(2m^{1/2})) ≥ ¼ log(1/m), as m ≤ 1/16. (1.1) reads
 Λ − s − 2 ≤ (s + Nm^{1/2} + 2)·log(30/τ)/log(r/(2a)).
Here Λ − s − 2 ≥ (1 − 1/8 − 1/20)Λ ≥ 0.8Λ and s+2 ≤ 1.4s, s + Nm^{1/2} + 2 ≤ 2.4 max(s, Nm^{1/2}). Hence
 log(30m/m′) ≥ (0.8/2.4)·¼·min(Λ/s, Λ/(Nm^{1/2}))·log(1/m) = (1/12)·min(Λ/s, Λ/(Nm^{1/2}))·log(1/m).
Finally Λ/s ≥ βn′/n, Λ/(Nm^{1/2}) ≥ βm^{−1/2}, and 30m ≤ 1. ∎

**Q4 follows** with c = 1/30 (n = n_j, n′ = n_{j+1}, ℓ = ℓ_j, ℓ′ = ℓ_{j+1}); the claimed range m_j ≤ cβ² is contained in m_j ≤ 1/30. (For m_j ≥ cβ² the claim has no content: then β·m_j^{−1/2} ≤ c^{−1/2} and m_{j+1} ≤ m_j suffices.) If n_{j+1}/n_j ≥ 8/β, then ℓ_{j+1} ≥ βn_{j+1} ≥ 8n_j ≥ 8ℓ_j, as stated.

**Remark 5.1 (Theorem A of the source).** ℓ_j = log(1/max(E_{n_j}(f), e^{−n_j})) satisfies βn_j ≤ ℓ_j ≤ n_j and E_{n_j}(f) ≤ e^{−ℓ_j}. If n_{j+1}/n_j → ∞, then m_j → |{f = 0}| (ℓ_j → ∞), and this is 0: with λ_n = βn_j for n_j ≤ n < n_{j+1} we have S(∞) ≥ Σ_jΣ_{n_j≤n<2n_j} βn_j/n² = ∞, so Theorem 1 of the constructive part (or Bernstein's theorem) applies. So the ratio of logarithms tends to ∞, provided the m_j are positive (if m_j = 0 for one j, all later ones are 0). For f ∈ C[−1,1] apply this to f(cos x): E_n is preserved, and for F ⊂ [−1,1], 2|F| ≤ |{x ∈ 𝕋 : cos x ∈ F}| ≤ C|F|^{1/2}, so the logarithms change by a bounded factor. The rate min(n_{j+1}/n_j, m_j^{−1/2}) is not in the source; there only the limit is stated.

**Remark 5.2.** The exponent −1/2 of m_j is not essential: r = m^{1−η} gives min(n_{j+1}/n_j, m_j^{−(1−η)}) with a constant cη, for m_j ≤ m(η).

**Remark 5.3 (Problem 6.2 of the source; only a sketch, not part of the claims).** Lemma 1 uses only that log|P| is subharmonic with controlled growth. So the same argument should give, for u subharmonic in ℂ with Riesz measure of mass ≤ 1, u ≤ 0 on [0,1], u ≤ −δ on E ⊂ [0,1], the bound |{x ∈ [0,1] : u ≤ −cδ}| ≥ |E|^{c+η} for |E| ≤ κ(δ,c,η): u ≤ Cr^{1/2} on discs of radius r centred on [0,1] (Bernstein–Walsh), with r small depending on δ, c, η. This is the "asymptotic" bound that the source asks for, by potential theory.

---

## 6. Sanity checks (evidence only)

`code_blind_A/check_lemma1.py` (random complex zeros, grid) and `code_blind_A/check_real_zeros.py` (real zeros with multiplicities; level sets computed by bisection in the log-distance to the zeros, measures down to 10^{−290}); 1 core, under one minute.
 - Lemma 1: 4870 tests, max (left side)/(right side) = 0.55.
 - Theorem 1: 2745 tests, max log(left/right) = −3.8. Theorem 2: 538 tests, max (μ(Λ)+min(μ(Λ),h)/8)/μ(s) = 0.09. Theorem 5: 167 tests, max (right/left) = 0.08.
No violation.

---

## 7. Q5: comparison and literature

**7.1. λ_n = βn, n ≥ n_0 (0 < β ≤ 1, βn_0 ≥ 5).** (R), (R′) hold with A = 2, S(Λ) = β log(Λ/(βn_0)) + O(β) for Λ ≥ βn_0. So Q2 gives Λ_0 = βn_0e^{C/β+O(1)} = n_0e^{O(1/β)}, and Q3 gives the lower bound with Λ_1 = βn_0e^{c/β−O(1)} (for β ≤ c′; for β ≥ c′, Λ_1 = c″n_0; n_0 large enough for Λ_1 ≥ 5). *Two constants:* on |Im z| ≤ β/2, |f| ≤ 2e^{n_0β/2} + Σ_{n≥n_0} 2e^{−βn}e^{(n+1)β/2} ≤ 2e^{n_0β/2} + C/β =: M, log M ≤ Cn_0 (n_0 ≥ 5/β). If |f(x)| = 1, |f| ≤ e^{−Λ} on E, and ω is the harmonic measure of E at x with respect to the strip minus E, then 0 ≤ −ωΛ + (1−ω)log M, and ω ≥ e^{−C/β}/log(C/|E|) (distance ≤ π in a strip of width β). So Λ ≤ n_0e^{C/β}log(C/|E|): the same exponent n_0e^{O(1/β)}. The comparison in Q5 is correct.

**7.2. Regular sequences and Theorem B of part I.** Section 3.2: a class with (R) is contained in a Denjoy–Carleman class with a(j) = M_j/M_{j−1} ≍ N(max(5,j)), and S(Λ) ≍ Σ_{j≤Λ}1/a(j) as long as a(j) ≥ j; the Bang degree is defined by Σ_{j≤𝔫}1/a(j) ≈ e, Λ_0 by S(Λ_0) = C. Conversely, for a regular Denjoy–Carleman class, Favard's inequality E_n(f) ≤ (π/2)M_j(n+1)^{−j} gives λ_n = sup_jΣ_{i≤j}log(n/a(i)) − log(π/2) and N(s) ≍ a(s) (constants depending on γ). So the order in Q2 is that of Theorem B of part I, up to the value of the constant in "S = const"; this part of Q5 is correct. In the analytic case the value of the constant matters (e^{C/β}).

**7.3. What is in print.** Checked in the sources (arXiv versions), if not said otherwise.
 - *Source* (Borichev–Nazarov–Sodin, part II, arXiv:math/0301217). Theorem A: only the limit; so Q4 is a quantitative form. **Comparison Lemma (§3):** for an algebraic polynomial P of degree n, 𝓔_P(δ) = {|P| ≤ e^{−δn}‖P‖}, δ ≥ δ_0, 0 < t_0 ≤ t < 1, 0 < γ < 1−t: |𝓔_P(tδ)| ≥ |𝓔_P(δ)|^{t+γ} if |𝓔_P(δ)| is (δ_0,γ,t_0)-sufficiently small. This is the first part of Q1 for polynomials, with the same asymptotically sharp exponent, but the smallness condition is not explicit and depends on the lower bound δ_0 for Λ/N. Q1 makes it explicit and uniform (|E_s| ≤ cεs/N), and this uniformity as Λ/N → 0 is what Q2 needs. Section 6.1 asks for the sharp quantitative form of Beurling's theorem.
 - *Part I* (Nazarov–Sodin–Volberg, arXiv:math/0208233), Theorem B: implies Q2 (Section 3.2). No lower bound of the type Q3 there.
 - *Jaye–Mitkovski*, arXiv:1808.02149, Theorem 1.3 and Proposition 1.4: f ∈ L²(ℝ^d) with ∫|f̂|²W(|ξ|)² ≤ C_W²‖f‖², log W(r) convex in log r; ‖f‖ ≤ C‖f‖_{L²(E)} for relatively dense E if and only if ∫log W(t)/(1+t²)dt = ∞. The proof is the reduction to Theorem B of part I, as in Section 3.2. For log W = α t/log(e+t), d = 1, the constant is (A/γ)^{M}, M = (log(A·C_W))^{exp(A/α)}, γ the density of E: the analogue of test case (4), Λ_0 = n_0^{C′}. The uniqueness statement is an equivalence, but there is no sharpness of the exponent.
 - *Rainer*, arXiv:2208.04006, arXiv:2606.08183 (Theorems 1.1, 4.1), arXiv:2610.21725; *Bhowmik–Pradhan*, arXiv:2606.04530: Remez-type inequalities and quantitative uniqueness for quasianalytic Denjoy–Carleman classes, all with the Bang degree and through Theorem B of part I. Nothing on classes defined by E_n(f), nothing like Q3, Q4.
 - *Pleśniak* (identity principles for Bernstein quasianalytic functions, Comment. Math. 53 (2013)) and *Brudnyi*, arXiv:1505.03322 (Bernstein classes of quasianalytic maps): qualitative (zero sets, Hausdorff dimension of level sets for a.e. value).
 - The works citing the source (4 found in a citation index) and the titles of the works citing part I (37 found): no further overlap seen.
 - *Beurling* (Mittag-Leffler lectures, pp. 396–403) and *Koosis* (The Logarithmic Integral): the books were not available to me. I rely on §6.1 of the source: the quantitative estimate that can be extracted from Beurling's proof "is essentially weaker than Theorem A above and Theorem B from the part I".

**Verdict for Q5.** The two comparisons are correct. "Q1–Q4 are not in print" is correct as far as I can tell for the statements themselves, with two qualifications that should be made in any text: (1) Q2 is, up to constants, a corollary of Theorem B of part I (Bernstein's inequality; (R) = regularity); what is new is the form (exponent governed by the partial sums S(Λ), all λ ∈ [5,∞] with (R)), the direct proof by polynomial approximation without derivatives, and above all the sharpness Q3; (2) the exponent Λ/s in Q1 is the one of the Comparison Lemma of the source; new are the explicit range and the uniformity.

---

## 8. Imported results used

Lemma 1: maximum principle, Poisson–Jensen formula, Harnack's inequality. Theorem 4: Theorem 2(a) of the constructive part (exact hypotheses quoted and checked in Section 4.1) or, instead of it, Lemma A; Hoeffding's inequality. Section 3.2 only: Theorem B of part I, Bernstein's inequality for derivatives. Remark 5.1 only: Theorem 1 of the constructive part (or Bernstein's theorem). Theorems 1, 2, 3, 5 use nothing else; in particular Theorem 1 of the constructive part is not used for Q2.
