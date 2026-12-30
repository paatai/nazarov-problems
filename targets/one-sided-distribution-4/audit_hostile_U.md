Curated by Paata Ivanisvili

# N130 – hostile audit of `targets/one-sided-distribution-4/constructor_A.md` (Theorem U, Corollary V, Theorem R)

Start: Tuesday 29 December 2026, 10:32 PM PT. Status: FINAL, 10:42 PM PT (same day). The files `n130_U_blind*` were not opened; of the target folder I read only `constructor_A.md`.

## 0. Verdict

| Claim | Verdict |
|---|---|
| **Theorem R** (removal of E: f = f_1+h, h ∈ H²(C_+)) | **VALID** |
| **Theorem U** (liminf exp(exp(C_*ab))(α_f(a)+β_f(b)) = 0 implies f = 0) | **VALID** |
| **Corollary V** (all p, q > 1 with 1/p+1/q < 1, all ε > 0) | **VALID** |
| (1.5), corona theorem for L²-valued functions with a power bound | quoted correctly, the passage to countably many functions, L²(Ω) and the half-plane is **VALID** |
| Lemmas 1–4, Propositions 5, 6 | **VALID** (both propositions also confirmed numerically) |
| Remark after Corollary V: (1+A(M))(1+B(M)) ≥ c log M | **VALID** (I1) |

No required fix. No contradiction with the audited results on the sheet. Every inequality and every numerical exponent was recomputed.

Object: `constructor_A.md`, md5 fe362b783ddf4223a02c07bb01090f82 (read completely). Sheet: `problems/N130-*/problem.tex`.

## 1. First complete reading (each line recomputed; details in the sections below)

| Step | What I checked | Result |
|---|---|---|
| (1.1)–(1.4) | sign conventions (f^ = 0 on R_- is H²(C_+)), duality, Jensen with weights, real part of the exponent of O, \|φ_T\| = 1 left of T, e^{−m} right of T | correct |
| (1.5) | passage finite → countable, L²(Ω), half-plane, δ² = ½e^{−10/32} = 0.3658 < 1/e = 0.3679 at m = 10 | correct; source checked, Section 2 |
| Lemma 1 | covering with multiplicity 2, 4c_d/π+16c_d/π = 6.37c_d < 0.07 | correct |
| Lemma 2 | sector between Γ_T and (−∞,T), arcs, limit τ → 0 | correct |
| Lemma 3 | log Q(0) = 0, translates to the right only | correct |
| Lemma 4 | W(s) ≤ 2; the bound holds for *every* z, the exceptional L depend on z | correct |
| Prop. 5 | 1/128, m/64; 4+4+3 = 11; 11·49 = 539; exponent 63/64−3/64 = 15/16; 0.93·15/16−1/4 = 0.6219 | correct |
| Prop. 6 | 2/(20π) < 1/20; 800πbl ≤ m/10; 0.91·0.95−0.1 = 0.7645 | correct |
| Section 4 | rounds, levels, norms, X ≤ 2200a | correct |
| Section 5 | Steps 1 and 2 | correct |
| Section 6 | f* ≤ Φ, a_kb_k = k^{1−δ} | correct |

## 2. Point (1): the corona theorem (1.5)

*Source opened* (T. T. Trent, J. Funct. Anal. 189 (2002), 267–282, text on the publisher's page): "Theorem A. If I ≥ F(z)F(z)* ≥ ε²I for all z ∈ D, then T_FT_F* ≥ [2C(1/ε^{n+1})ln(1/ε^{2n})]^{−2}I; C = 2√e+2√2e and 0 < ε² < 1/e", for n × m matrices with finite m; and: "Since our estimates will be independent of m, the case m = ∞ will follow from a routine argument." For n = 1 this is the quoted estimate; 2C = 21.97 < 22. Independent sources for the infinite case with a power bound: Rosenblum 1980, Tolokonnikov 1981, Uchiyama 1980 (quoted so in arXiv:2205.00740 and in S. Treil's paper on the problem of T. Wolff). The proof needs only some bound δ^{−C}.
*Passage to countably many functions.* f_j(rz) are continuous on the closed disc, Σ_j|f_j(rz)|² = ‖F(rz)‖² is continuous (F is norm-analytic), so Dini gives the uniform lower bound δ²−(1−r) for J ≥ J(r); the upper bound 1 stays. The finite theorem gives v^{(r)} with a bound that does not depend on J(r). For fixed z: (f_j(rz))_j → (f_j(z))_j in ℓ², v^{(r)}(z) ⇀ v(z) (point evaluations are weakly continuous on H²(ℓ²)); so Σf_jv_j = Ψ. Correct.
*L²(Ω).* With a real orthonormal basis e_j the bilinear pairing ∫F_wv_wdν is Σf_jv_j. In the application Ω = (L_0,2L_0) with a probability measure; F is bounded, measurable in L and analytic for every L, hence analytic with values in L². H²(C_+;L²(dν)) = L²(dν;H²(C_+)) by the Fourier transform, so v_L ∈ H²(C_+) for a.e. L. *Boundary values:* for a.e. x, O_L(x+iy) → O_L(x) for a.e. L (Fubini), so F(x+iy) → (O_L(x))_L in L²(dL), and v(x+iy) → v(x) in norm for a.e. x; the representation holds a.e. on ℝ. *Half-plane:* the isometry u ↦ c(u∘χ)(χ′)^{1/2} commutes with multiplication by scalar functions. Correct.
*Numbers.* δ² = ½e^{−m/32} < 1/e needs m > 32(1−log 2) = 9.82; the text has m ≥ 10. δ^{−3} = 2^{3/2}e^{3m/64}, 17·2^{3/2} = 48.1 < 49.

## 3. Point (2): "for every point z"

Lemma 4 is a bound for each fixed z ∈ C_+, with no exceptional z: Σ_{k≥1}∫_{L_0}^{2L_0}P_y(x−t−kL)dL = ∫_0^∞P_y(x−t−s)W(s)ds with W(s) = Σ{1/k : s/(2L_0) < k < s/L_0} ≤ 2 for all s, and ∫P_y = 1. I checked W: r = s/L_0 ∈ (1,2] gives k = 1; for r > 2 the smallest k_0 is > r/2, so W ≤ 1/k_0+log(r/k_0) ≤ 2/r+log 2. So the mean over L of ω_z(e_L) is ≤ 2|E′|/L_0 at every z, and by Chebyshev at least half of the L are good at z. The set of good L depends on z; no single L is good for all z, and the text does not claim it. This is exactly what the lower bound ‖F(z)‖² ≥ ½e^{−m/32} needs. The interchange is only Tonelli in (L,t) for fixed z. *No gap.* E′ may have infinitely many pieces and accumulate at −∞; only |E′| < ∞ is used.

## 4. Point (3): the one-sided combination G_L, repetition, loss

*G_L (own derivation).* L|Σ| ≤ 2L_0b = 2c_0^{1/2} = 1/128 is small by the choice L_0 = c_0^{1/2}/b; nothing is used for larger bL. S = {e^{−2πiLξ}: ξ ∈ Σ} has normalized measure σ′ ≤ L|Σ| (ξ ↦ Lξ mod 1). The outer function Q with |Q| = e^{−m} on S and e^{mσ′/(1−σ′)} elsewhere has log Q(0) = −mσ′+mσ′ = 0. So |Ĝ_L| ≤ e^{−m}|ĝ| on Σ and ≤ e^{m/64}|ĝ| on R_-∖Σ, where ‖ĝ‖ ≤ e^{−m}: ‖P_-G_L‖ ≤ 2e^{−m}+e^{−63m/64}. The powers w^k, k ≥ 1, are translations by kL to the *right*; so U_Lg_b−g_b lives on ⋃_{k≥1}(E′+kL) ∪ (T,∞), and the small part g_s costs only the factor sup|Q| ≤ e^{m/64} in L². (3.2) is an identity.
*Pairing.* O_L is a multiplier with |O_L| = e^{−m} on all of e_L, also on the part of e_L to the right of T; φ_T has modulus e^{−m} on (T,∞). So every part of g−P_+G_L is multiplied by something ≤ e^{−63m/64}·const. P_+G_L·φ_TO_Lv_L is a product of two H²(C_+) functions and has integral 0. (3.3) follows; the loss of the corona theorem is e^{3m/64}.
*Sharp cut.* gφ_T = h+r, ‖r‖ ≤ 539e^{−15m/16}. The passage from P_-(gφ_T) to P_-(g1_{(−∞,T)}) needs |h| small on Γ_T down to the point T: this is Lemma 1(b), which uses T ∉ 𝒰 at all scales. *This hypothesis is necessary* (test 1 below).
*Repetition.* A round that does not stop has T < 0, so |E∩(t,T)| = c_0/b exactly (continuity), and the new point is ≥ T. So |E∩(−∞,t)| grows by c_0/b per round, at most ab/c_0 rounds, for any number of components of E. Each round divides the level by at most 4 (two removals). Levels: M·4^{−1−ab/c_0} ≥ 4C_3(1+ab) before the last use, so m ≥ C_3 in Prop. 5 and m/2 ≥ C_3(1+ab) ≥ 3·10⁴b|J| in Prop. 6 (|J| ≤ 200a). The loss is e^{−C(1+ab)}, as claimed. E is not changed during the procedure (𝒰 is defined once), and Σ and ĝ on R_- never change.

## 5. Point (4): h, norms, the left tail

g ↦ g−P_+(g1_S) subtracts a function of H²(C_+); so f̂_1 = f̂ a.e. on R_- *exactly*, and h = Σ of the subtracted functions ∈ H²(C_+). ‖g−P_+(g1_S)‖ = ‖g1_{S^c}+P_-(g1_S)‖ ≤ ‖g‖+¼e^{−m/2} (not 2‖g‖: this is why the norms stay ≤ 2). On S: ‖g′1_S‖ ≤ ¼e^{−m/2}. In Case 2: ‖g″1_{(−∞,β)}‖ ≤ ‖g′1_{(−∞,α)}‖+‖P_-(g′1_J)‖ ≤ e^{−m/2}+¼e^{−m/4} ≤ e^{−m/4}; the same for R_-∖E. *Stopping:* T = 0 ∉ 𝒰: X = 0. β ≥ 0: |α| ≤ |J| ≤ 200a. β < 0, |J| > |β|/10: |α| = |β|+|J| ≤ 11|J| ≤ 2200a. In the last two cases the state at α has level ≥ m/2 ≥ M′. Correct. (The endpoints ±: a component J of 𝒰 may contain 0 or positive points although E ⊂ R_-; the text covers this case.)

## 6. Points (5) and (6): end of Theorem U, Corollary V

*No older theorem is used:* Section 5 is self-contained; it replaces the theorem of the sheet with one tail condition. *Order of the limits:* f, z, I are fixed; k → ∞ with a_k, b_k → ∞, E_k, Σ_k, M_k = exp(4C_1a_kb_k), M_k′ ≥ exp(3C_1a_kb_k−C_1), then η_k = b_k(M_k′)^{−1/2}. I checked η_k → 0, η_ka_k = a_kb_k(M_k′)^{−1/2} → 0, η_kM_k′/b_k = (M_k′)^{1/2} → ∞. *Step 1:* W_k = Fourier transform of u_k(·−X_k), u_k(·−X_k) = 0 on R_-, so W_k ∈ H²(C_-). At ξ−iη, ξ < 0, a set of measure ≤ b_k takes from (−∞,ξ) at most the nearest part, so the rest has harmonic measure ≥ (1/π)arctan(η/b_k) ≥ η/(4b_k). Jensen: |W_k(ξ−iη_k)| ≤ e^{−(M_k′)^{1/2}/4}·e^{M_k′}P_{η_k}φ_k, e^{M_k′}‖φ_k‖ ≤ 4. On a compact I ⊂ R_- the contribution of W_k1_{R_+} is ≤ Cη_kκ^{−3/2}, and P_{η_k} changes e^{−2πiX_kξ}f̂1_{R_-} by o(1), because η_kX_k → 0. So f̂ = 0 on I. *Step 2* uses the original f, E_k, M_k: |f(z)| ≤ 2(πy)^{−1/2}e^{−M_ky/8a_k} → 0. Correct.
*Corollary V:* f*(t) ≤ Φ(t) for all t (if y = Φ(t), then |{Φ > y}| ≤ t), α_f(a) = ∫_a^∞(f*)². For *all* p, q > 1 with 1/p+1/q < 1 and all ε > 0: a_k = k^{1/p}, b_k = k^{1/q}, a_kb_k = k^{1−δ}, and C_*k^{1−δ} < εk/2 for large k. Correct. *Addition:* the same choice gives the border case 1/p+1/q = 1 if ε > C_*. The remark (1+A(M))(1+B(M)) ≥ c log M for M ≥ M(f), f ≠ 0, is correct, too (M_k ≥ exp(4C_1a_kb_k), M_k′ ≥ M_k^{1/2}); it is the clearest quantitative form.

## 7. Point (7): tests

**Numerical test 1 (Prop. 5; `n130_U_audit_code/prop.py`, evidence only).** Discrete Fourier model, x, ξ ∈ (−16,16), 1024 points. For given E, Σ and ε I computed the largest value of ‖P_-(g1_{(−∞,0)})‖ over all g with ‖g‖² + ε^{−2}(‖ĝ1_{R_-∖Σ}‖²+‖g1_{R_-∖E}‖²) = 1 (largest eigenvalue). Prop. 5 claims at most Cε^{0.6} (ε = e^{−m}).

| E, Σ | ε = 10⁻¹,…,10⁻⁶ | local exponent |
|---|---|---|
| 3 teeth at −1.2, −3, −7; Σ an interval | 1.3e-1, 1.6e-2, 1.7e-3, 1.8e-4, 1.9e-5, 1.9e-6 | 0.91 → 0.99 |
| 3 teeth; Σ in 3 pieces | 1.3e-1, …, 1.9e-6 | 0.94 → 0.99 |
| 8 teeth with period 0.4; Σ in 2 pieces | 1.6e-1, …, 2.7e-6 | 0.89 → 0.98 |
| *control:* one tooth that touches the cut (0 ∈ 𝒰) | 0.40, 0.35, 0.33, 0.31, 0.30, 0.28 | 0.02–0.05 |

So the proposition is true in the tests with room, and the hypothesis T ∉ 𝒰 cannot be dropped. **Test 2 (Prop. 6; `prop6.py`, `prop6far.py`).** E of length ¼ at distance 20 from 0, cut at distance ≥ 1.2 from E, b = 1 and b = 3: exponents 0.97–0.99 (claim: 0.76). If E or the cut is near 0 (|J| > |β|/10, outside the hypotheses), the exponent falls to 0.66–0.9; this is the harmonic measure of E and of R_+, as in the proof.

**Test by examples (exact).** (a) f = one Gaussian packet centred at (−R,−b/2), E and Σ intervals of lengths a, b around the centre, a = b: M ≈ (π/4)ab. It cannot be removed, and indeed M < exp(C_1(1+ab)), so Theorem R claims nothing. (b) f(x) = exp(−e^{iθ}e^{−x}−x/2), |θ| < π/2: f decays doubly exponentially on R_-, |f^(ξ)| = e^{2πθξ}|Γ(½+2πiξ)|, so β_f(b) = e^{−(4πθ+2π²)b+O(1)} and α_f(a) = exp(−(2cos θ+o(1))e^a): α_f+β_f is never below e^{−4π²b−O(1)}, far above exp(−exp(C_*ab)). (c) f = 0 on R_-, f ≠ 0: α_f = 0, f^ ∈ H²(C_-); Jensen at one point with f^(z) ≠ 0, as in Step 2 of Section 5, gives β_f(b) ≥ e^{−C(f)b} for large b; no conflict. (d) The residual sets of the sheet, item (i): α_f(a)+σ_f(b) ≤ e^{−4π²(1−δ)ab} for a sequence of pairs; Theorem U needs exp(−exp(C_*ab)). **No contradiction with any audited counterexample;** they show that exp(exp(C_*ab)) cannot be replaced by e^{Cab} with C < 4π². (e) *Exceptional sets at all dyadic scales* (E = ⋃_j(−2^j−a_j,−2^j), Σa_j ≤ a; or infinitely many pieces accumulating at −∞ with any positions): the first round takes T with |E∩(−∞,T)| = c_0/b > 0 and treats the infinitely many far pieces at once (only |E′| enters Lemma 4). The number of rounds is ab/c_0, not the number of scales. This is the place where the older one-tail arguments (Phragmén–Lindelöf, localization) fail and the text does not.
**Attempts to refute single lemmas:** Lemma 1(b) with E a union of 1%-dense sets at all scales around x_0 (sum of the series 6.37c_d, no logarithm); Lemma 2(b) with w = 1/φ_T unbounded at T from the right (only the sector 3π/4 ≤ arg ≤ π is used, |w| ≤ e^{m/4} there); Lemma 3 with S of full measure (excluded by σ ≤ ½); Prop. 5 with t = −∞ and |E| = ∞ near −∞ (excluded by |E| ≤ a). None fails.

## 8. Point (8): literature

Searches on 29 December 2026 (arXiv, web): "one-sided uncertainty principle", "one-sided Amrein–Berthier", "decay in distribution", "half-lines", works that cite Nazarov 1993, Section 2.5. Found: Kulikov–Nazarov–Sodin (arXiv:2306.14013) quote only the theorem on sets of finite measure; Malman (arXiv:2310.20188) needs a pointwise tail condition; Limani's lecture notes (arXiv:2604.24900, April 2026) have only the two-sided theorems. No quantitative one-sided theorem with exceptional sets was found: Theorems U, R and Corollary V are **new as far as I can tell**. Credit for the periodic multiplier belongs to Nazarov (I could not open his Section 2.5; the text says so correctly from the author's file), for the corona theorem to Carleson, Rosenblum, Tolokonnikov, Uchiyama, Trent. *One addition:* cite Carleson (Ann. of Math. 76 (1962)) and T. Wolff's method next to Trent.

## 9. Issues (none fatal, none required)

- **I1 (recommended).** State the quantitative form next to Theorem U: "*If f ≠ 0, then liminf_{a,b→∞}exp(exp(C_*ab))(α_f(a)+β_f(b)) > 0; equivalently in the other variable: with A(M) = inf{a: α_f(a) ≤ e^{−2M}}, B(M) = inf{b: β_f(b) ≤ e^{−2M}} one has (1+A(M))(1+B(M)) ≥ c log M for all M ≥ M(f).*" The proof is the remark after Corollary V; it is complete if one adds that A(M_k), B(M_k) ≤ C log M_k along the bad sequence, so M_k′/(1+a_k+b_k)^8 → ∞, and that the infima are attained up to the 1 that is added.
- **I2 (optional).** Corollary V also holds for 1/p+1/q = 1 if ε > C_*.
- **I3 (cosmetic).** Section 10: add Carleson 1962 (corona theorem) and T. Wolff (the method behind the estimates).
- **I4 (cosmetic).** Proposition 5: say that t = −∞ is allowed (used in the first round); Lemma 1: say that 𝒰 may contain points ≥ 0.

## 10. Does Theorem U answer the sheet?

1. Theorem U is a genuinely quantitative uniqueness theorem in the doubly one-sided setting in the literal sense: both hypotheses are in distribution and on R_- only, there is an explicit rate exp(−exp(C_*ab)), nothing is assumed about the exceptional sets or about f, and it contains the only theorem known before (Nazarov, Section 2.5: finite measure); so the open-ended printed question "what happens if the condition is one-sided for both f and f^" now has a quantitative answer.
2. It is not the "good analogue" of Morgan's theorem that the first source (1992) asks for: majorants e^{−εx^p} are not covered, the sheet itself calls (c) the *weakest form* of what it expects, and (a) with e^{Cab}, (b) and (c) stay open (the loss is one exponential, log M instead of M in I1).
3. My recommendation: record N130 as a strong partial result, and put to the status panel only the question whether the literal printed sentence is answered; for a status "solved" that a strict reader cannot attack, (c) is needed.
