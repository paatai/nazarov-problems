Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A_asymptotics.md` (N027 (b): leading asymptotics of C(Q))

**Audited file:** `constructor_A_asymptotics.md`, md5 66eac77ad07b271f28dae5c6c03b75d0 (final version of 01:23 PT). I read the preceding version (md5 f86f5ef20badd59330ecc869b0850420) line by line; the two differ only in the time stamp, in two numerical entries of the ledger, in Remark 4 of §5 and in two sentences of §9 (complete comparison made). Used as verified: `constructor_A.md` (md5 318b33306d06747476db468869dee8f8), Step 8 and Corollary 2.
**Times (PT, Tuesday 22 December 2026):** started 01:01, first version 01:38, final version 01:49. No `blind_*` file was opened. Own code and logs: `code_audit_A_asymptotics/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem A**, \|ε_J\| ≤ 1, level sets {T_εφ ≥ λ} and {\|T_εφ\| ≥ λ}: C(Q)/(Q log Q) → θ\* = 4/(8−e) = 0.757329… | **VALID** |
| **Theorem A**, signs ε_J = ±1 | **VALID**. The proof in the file uses C_± = C, Theorem 2 of the target `weak-type-multipliers` (N026); this theorem has both checks (its `AUDIT.md`, 01:07 PT). Section 3 below gives a direct proof, so that Theorem A does not depend on N026 |
| **Theorem B**: explicit supersolution with B ≤ (θQ log Q+C_θQ)F/λ for every θ > θ\*, Q ≥ Q_θ; none for θ < θ\* | **VALID** |
| Lemmas 1–4, (V1)–(V6), (C0)–(C5) | **VALID** |
| §5 (remarks), §9 (sheet text) | **VALID WITH FIXES** (F1–F4, wording; no change in the proofs) |

**Novelty:** new as far as I can tell. **What it answers:** source (b) asks for 𝐁_Q "and then to find the constant we are interested in: C(Q)". The theorem gives the leading term of C(Q), not C(Q) and not 𝐁_Q. So N027 stays *partial*.

## 2. The proofs, step by step

### 2.1 Lower bound (§3 of the file)
There are no explicit weights in the proof; the exact function V for K = C(Q) is used, and every inequality for V comes from an admissible construction. I checked that these constructions stay in the class [ω]_{A_1} ≤ Q:
- **(V1)** (gluing two halves): the new interval I has the ratio w/m with m = min(m_+,m_−), and w ≤ Qm is part of the hypothesis. Here w_+ > Qm is allowed if w_+ ≤ Qm_+. Correct.
- **(V2)**: ω = m on a small dyadic E, constant on I∖E. All J ⊃ E have means ≤ w. With all signs −1 (x ≥ 0) or +1 (x < 0) one has ψ = y+|x| off E. Correct.
- **(V4)** (lowering the minimum at fixed mean): along the path of halves with the smaller mean all means are ≤ w ≤ Qm′; inside L the interval E has a larger share of J than of L, so the means only decrease; other intervals are unchanged or carry a constant weight. Correct. This is the step that makes V(0,y,σQ,1) ≤ σV(0,y,Q,1) true, and it needs the dyadic steps over w = Qm.
- **(V5)**, **(V6)**: only (1) with λ = 1, concavity along (1,0), (1,1) and evenness. Correct.

**Lemma 1.** (a) scaling φ = zφ′ makes α(1−z) a supremum of functions A−kzB; so α is convex, 1−k(1−y) ≤ α(y) ≤ y. (b) uses (V4) with m′ = w/Q, and concavity in w on [1,Q]. (c), (d): the identity ½Σ(σ±D)α(y±Y) = σ·½Σα(y±Y)+½D(α(y+Y)−α(y−Y)). In (d) the half X_+ has w_+ = Qm_+, m_+ = σ+D > 1, and the pair has the minimum 1. Correct.
**Lemma 2.** The shift of the window [η,1−η] costs at most d(k|x′|+1/Q) ≤ 2ϵd, because u ≤ 0 on the removed part. The gain is ½|D|(∫_{1−η−d}^{1−η+d}α−∫_{η−d}^{η+d}α) ≥ (1−kη−η)|D|d. Correct.
**Lemma 3 and the averages.** The bound −k−1 ≤ h ≤ 0 holds for L ≥ L_0−log 2. The error in (2) is ≤ (2|a|/R)·8|a|·(k+1)/Z = O(Λ^{−1/2}), since k ≤ C_0Λ. ϑ(σ) is the difference of two means of h divided by Z, so ϑ ≤ (k+1)/Z → κ\*; this gives θ ≤ κ\*. By Lemma 3(c) ϑ(σ)−ϑ(σ′) = O_c(Λ^{−1/2}). The bounds for H(σ)−H(σ′) do not depend on ϵ, so the order of the limits (first Q_j → ∞, then ϵ → 0) is legitimate. Correct.
**Lemma 4.** θ > 0: correct. Linearization: with 1±ξ = 2e^{a_±/θ}/Σe^{a_±/θ} the right side of (4) becomes θ log ½Σe^{a_±/θ}. N_+ is concave and positive on (0,θ], so N_+(θ/2) ≥ ½N_+(θ), and the left derivative of N_− at θ is ≤ −N_−(θ)/θ. With 2N_−(σ) ≥ N_−(θ/2) and σ → 1 this gives 2−1/θ ≥ e/4. Correct.

### 2.2 Upper bound (§4 of the file)
- *Profile:* −θ′g′ = (1+|g|)² on both pieces, g and g′ are continuous at θ′. μ > 0 for small τ, ϵ_1 is equivalent to eθ′ < 4(2θ′−1), i.e. θ′ > θ\*. Correct.
- *(10)–(14), (C0)–(C3):* recomputed, correct. (α′² ≤ 2M_1α; Ψ_0−Ψ_1 ≥ (½C_2−θ)(1−Q|x|)²/Q ≥ 0; slope of Ψ at infinity ≤ k−2/x_0; σa′−a = (c−bσ²)/Q ≥ 0.)
- *(C4) (all splittings with σ_+ ≤ 1+ω_0):* for 1/Q < |x| < x_0 the discriminant condition is (1+ϵ_1+|G′|)² ≤ (θ−2M_1x_0)(1−r/2)|G″|, and this is (6) with (P1). For |x| < 1/Q the four absorptions use exactly the constants of (P5). The lines |y| = δ, |x| = r/Q, 1/Q are harmless (C¹). Correct.
- *(C5) (all splittings with σ_+ ≥ 1+ω_0, any X, |Y| ≤ |X|):* (16) is right, with b = cω_0/4. Case 1 (|z| ≥ ηx) covers all large steps and x = 0. Case 2: 1/Q ≤ 2x−z ≤ 3x_0, so Ψ_0 = Ψ_1 at x and 2x−z, Ψ_0 ≥ Ψ_1 at z, the constants cancel, and the sum is x(−μ+μ). Case 3: [z,x] ⊂ (−1/Q,1/Q), so half of the second difference has Ψ_0″ = C_2Q. Correct.
- *§4.6:* monotonicity in m from (C3); concavity of min{w,G̃} on segments (G̃ is used only where |f| < x_0); in (iv) every admissible splitting falls into σ_+ ≤ 1+ω_0 (then m_+ is replaced by 1 and V_+′ ∈ D_S) or σ_+ > 1+ω_0 (then m_+ ≥ σ_+ > 1 and V_+″ ∈ D_Q). *Boundary cases:* λ ≤ 0, f = 0, F = |f|m, w = m, w = Qm, m_+ = m_− are included. *Size:* s = 1/λ gives B ≤ KF/λ, K = θQ log Q+(κ_1+C_2+2/x_0)Q. Correct.
- *No supersolution for θ < θ\*:* the iteration with B = w for λ ≤ 0 gives C(Q) ≤ θQ log Q+C_θQ. Correct.

## 3. Addition: the case of signs without N026
Let V be defined with ε_J ∈ {−1,1} and K = C_±(Q). (V1) holds for |y_+−y_−| = |x_+−x_−|; (V2)–(V5) hold with the same proofs; so V is concave in w and along the directions (1,1), (1,−1). Moreover V is nondecreasing in y (same data, larger ψ). Instead of (V6):

**(V6′)** V(0,y)−K|x|m ≤ V(x,y) ≤ V(0,y+|x|), and V(0,1−z) ≥ w−Kzm for z ≥ 0 (w, m fixed).
*Proof.* Let x > 0. s ↦ V(s,y+x−s) is concave, equals V(0,y+x) at s = 0 and is ≥ −KTm at s = T → ∞; so V(x,y) ≥ V(0,y+x)−Kxm ≥ V(0,y)−Kxm. By concavity along (1,1), evenness and monotonicity V(0,y+x) ≥ ½(V(x,y+2x)+V(−x,y)) ≥ V(x,y). The last claim is proved as in the file. ∎

Lemma 1(a) is unchanged; α is convex, nondecreasing, with slope ≤ k on (−∞,1]. Lemma 1(b) becomes u(x,y,σ) ≥ −k|x|−1/Q for 0 ≤ y ≤ 1, and u(x,y,σ) ≤ α(y+|x|)−α(y) ≤ k|x| for 0 ≤ y ≤ 1−|x| (by (V6′), (V4), (V3)). In Lemma 1(c), (d) only |Y| = |X|, |Y| = |x| are needed, and these are ±1 steps. In Lemma 2 the removed part of the window lies in [η,1−η] and |x′| ≤ η, so the shift now costs ≤ d(2k|x′|+1/Q) ≤ 3ϵd, and ϕ(x,σ) ≤ ∫_η^{1−η}(α(y+|x|)−α(y))dy ≤ |x|, so −k−1 ≤ h ≤ 1. The rest of §3 does not change (with 4ϵ for 3ϵ). So liminf C_±(Q)/(Q log Q) ≥ θ\*. ∎

This agrees with N026 (C_± = C): the two limits must be equal, and they are.

## 4. Independent computations (evidence only; not needed for the proofs)
1. **Original problem, dynamic programming** (`dp_original.c`, `.log`): states (|φ|, distance to the level, w), ±1 steps, all steps over w = Qm; policy iteration for the ratio, so every number is the ratio of an actual dyadic strategy, i.e. a lower bound of C(Q)/Q. Test: Q = 1 gives 2(N+1)/(N+2) → 2, the known constant.
   *Q = ∞ with the smallest step h = 1/N* (h plays the role of 1/Q), σ ∈ ℤ/S:

   | | N = 32 | 64 | 128 | 256 | growth per unit of log N | predicted θ_S |
   |---|---|---|---|---|---|---|
   | S = 8 | 3.3773 | 3.8924 | 4.4141 | 4.9375 | 0.743, 0.753, 0.755 | 0.7547 |
   | S = 16 | 3.3974 | 3.9151 | 4.4375 | 4.9612 | 0.747, 0.754, 0.7555 | 0.7567 |

   (θ_S: the limit problem with σ ∈ ℤ/S, next item; θ_S → 0.75733.)
   *Finite Q*, S = 8. Values extrapolated to h → 0: C(Q)/Q ≈ 2.00, 2.28, 2.66, 3.07, 3.51, 3.99 for Q = 1, 2, 4, 8, 16, 32 (uncertainty about 0.03 for Q = 16, 32); lower bounds 4.22 and 4.55 for Q = 64, 128. *Extrapolation in log Q* along lattices with a fixed ratio N/Q: the growth of k_N per unit of log Q is
   0.692, 0.713, 0.725 (N = 2Q, Q = 16,…,128), 0.650, 0.681, 0.703 (N = 4Q, Q = 8,…,64), 0.603, 0.645, 0.675 (N = 8Q, Q = 4,…,32). Geometric extrapolation of these three sequences gives 0.743, 0.755, 0.755; the prediction for S = 8 is 0.7547.
2. **Limit problem as a linear program** (`limit_problem_lp.py`): θ_S = 0.7547, 0.7567, 0.7572, 0.7573 for S = 8, 16, 32, 64; without condition (5): 0.489, 0.497, 0.499, 0.500.
3. **Reduced problem on a logarithmic grid**, with *all* jumps (not only φ → 0) and ranges of |φ| up to e^{48} (`reduced_log_scale.py`): the growth rates for S = 4 are 0.752, 0.727, 0.7217, 0.7214 (θ_4 = 0.7214), for S = 8 0.770, 0.757, 0.7546, 0.7546 (θ_8 = 0.7547), for S = 16 0.773, 0.758 (θ_16 = 0.7567; ranges up to e^{16}), and for S = 8 without jumps 0.4894 (0.4894). So the convergence is slow for small ranges and the limit is right.
4. **The constant from the side of strategies** (`policy_growth.py`): let σ = w/(Qm) diffuse with the drift h′/h, h = σ on (0,a), h ∝ b−σ on (a,1), and let every arrival at σ = 1 be followed by the jump φ → 0 / φ → 2φ, σ → σ_0. The growth rate is elementary, and its maximum over (a,b,σ_0) is 0.7573293141 at a = θ\*, b = 2θ\*, σ_0 = θ\*/2; this agrees with 4/(8−e) to 10 digits. Closed form at σ_0 = a/2, b = 2a: (a/(2a−1))/(log(4(2a−1)/a)+(2−2a)/(2a−1)), which is a for 4(2a−1) = ea. 3000 random perturbations of the drift do not increase it.
5. **Supersolution** (`check_supersolution.py`): written from (8), (9), (P0)–(P5), for θ = 0.95, 0.85, 0.80, 0.77 and Q = 10⁸, 10¹², 10¹⁰⁰, 10²⁰⁰. One-step inequality for B_1: 2·10⁷ splittings, 0 violations; (C4), (C5) in a cancellation-free form: 3.7·10⁷ splittings, 0 violations. Mutations are detected: θ = 0.72 < θ\* violates (C5) at the predicted step (σ = 1, φ → 0) with the excess 0.117 = −μ; too small C_2, b = 0, violated (P1), and θ replaced by 0.72 in Ψ violate (C4).
6. **Explicit examples** (`explicit_example.py`): the policy of item 1 was expanded into finite dyadic trees (up to 93 888 leaves), and ω, φ, ε were evaluated from the definitions in rational arithmetic: ⟨φ⟩ = 0, [ω]_{A_1} = Q exactly; for Q = 2 the ratio ω{T_εφ ≥ 1}/⟨|φ|ω⟩ is 3.67, 4.04 for the depths 12, 16, and tends to the predicted 4.16.
7. **Consistency.** 4/(8−e) > 1/432 (Osękowski, Math. Z. 298 (2021), Theorem 1.1: ±1 transforms, one-sided sets, liminf φ(c)/(c log c) ≥ 1/432; text checked). The first part of this target gives the upper bound 84(Q+1)log(1+Q)+4Q; no contradiction.

## 5. Fixes
- **F1 (§5, Remark 4).** Delete the sentence "This suggests C(Q) = θ\*Q(log Q−log log Q+O(1))". Finer lattices do not support it. For Q = ∞ the difference k_N−θ_S log N is constant (S = 8: 0.754, 0.753, 0.752, 0.753 for N = 64, 96, 128, 256), while k_N−θ_S log(N/k_N) drifts from 1.78 to 1.96; and C(32)/32 ≥ 3.85 (N = 256), about 3.99 after extrapolation, not 3.89. A term −log log Q would give a growth ≤ 0.65 per unit of log Q for C(Q)/Q ≤ 4.6, but 0.70–0.73 is observed. Nothing should be said about the second term.
- **F2 (§5, Remark 3).** Theorem 6 of `weak-type-multipliers/constructor_A_twosided.md` is quoted for the line, but it has only one check so far. It is not needed. Lower bound on ℝ: C^{(2),ℝ}_± ≥ C^ℝ_± = C by Theorem 2 there. Upper bound on ℝ for |ε_J| ≤ 1 and two-sided sets: on I_N = [0,2^N) one has T_εφ = T_ε^{I_N}φ+r_N with constants r_N → 0 (§3.5 of `weak-type-multipliers/constructor_A.md`), hence w{t ∈ I_N: |T_εφ| ≥ λ} ≤ C^{(2)}(Q)(λ−|r_N|)^{−1}∫_{I_N}|φ|w; let N → ∞. So the statement for sup_ε‖T_ε‖_{L¹(w)→L^{1,∞}(w)} on ℝ is correct, for both classes of multipliers.
- **F3 (§5, Remark 2).** The expectation ½ for continuous paths is not proved; leave it out of the sheet. (With steps over w = Qm of size at most 1/8 the lattice values still grow with the rate 0.62 for N ≤ 256.)
- **F4 (sheet).** Say that C_θ and Q_θ are not estimated. With the parameters of §4 they are enormous (C_θ ≈ 2·10⁹ for θ = 0.80), so Theorem B gives no information for moderate Q. State that the exact 𝐁_Q and C(Q) for fixed Q remain open.

## 6. Novelty
Searches of 22 December 2026, 01:24–01:42 PT. *arXiv* (hits): martingale transform & weak-type [8], A_1 & weak type & Bellman [2], Muckenhoupt–Wheeden & weak [3], dyadic & A_1 weights & sharp [1], Haar multipliers & weighted [14], weak-type & A_1 & best constant [0], weighted & martingale & sharp constant [1, unrelated], A_1 & martingale transforms [2], Osękowski & weighted [7], Bañuelos & weighted & martingale [3]. *Citing works:* Osękowski 2021 [0], arXiv:1711.10578 [2], arXiv:1612.03958 [20], arXiv:1506.04710 [22], Osękowski 2017 [2]; titles checked; opened: arXiv:2609.14430 (dyadic square function, A_2, order only) and the introduction of Osękowski 2021. *Web:* three queries. All results concern the order Q log Q or non-sharp constants; no sharp leading constant for a weighted weak-type (1,1) inequality of martingale transforms was found. **New as far as I can tell.**

## 7. Accepted wording for the sheet

Head: "partial: … an explicit supersolution of the sharp size; moreover the leading term of the constant, C(Q) = (4/(8−e)+o(1))Q log Q as Q → ∞. The exact function 𝐁_Q and C(Q) for fixed Q remain open."

```latex
\begin{theorem*}[leading term of $C(Q)$]
\[
\lim_{Q\to\infty}\frac{C(Q)}{Q\log Q}=\frac4{8-e}=0.7573\ldots
\]
The same limit is obtained if only multipliers $\varepsilon_J=\pm1$ are allowed, if the level sets $\{T_\varepsilon\varphi\ge\lambda\}$ are replaced by
$\{|T_\varepsilon\varphi|\ge\lambda\}$, and if the interval $I$ is replaced by $\R$. For every $\theta>\frac4{8-e}$ there are finite $C_\theta$, $Q_\theta$ and, for $Q\ge Q_\theta$, an explicit function $B$ with
$0\le B\le w$, $B=w$ for $\lambda\le0$, \eqref{step} for all splittings described in (a), and $B\le(\theta\,Q\log Q+C_\theta Q)F/\lambda$ for $\lambda>0$. For
$\theta<\frac4{8-e}$ there are no such functions.
\end{theorem*}
```

The idea of the proof in §9 of the file (final version) is correct and may be used. Credits: order of C(Q): Lerner–Ombrosi–Pérez (upper bound), Ivanisvili–Volberg and Osękowski (lower bound; the latter with liminf ≥ 1/432 for signs); Bellman function in the variables (F,f,λ,w,m): Nazarov–Reznikov–Vasyunin–Volberg; min{w,·} and homogenization: Burkholder's method. "New as far as we can tell."
