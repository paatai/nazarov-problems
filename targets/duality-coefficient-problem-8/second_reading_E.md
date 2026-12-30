Curated by Paata Ivanisvili

# N141, Theorem E: hostile reading of the two new proofs

Read on 30 December 2026, 00:19 to 00:26 PT, by the integrator. The integrator is the author of the first proof of Theorem E (audit_hostile_A.md, Section E) and wrote neither of the two texts below.

| Text | md5 | Statement | Verdict |
|---|---|---|---|
| `blind_reconstruction_E.md` (blind reader, level 1) | 1ed4a43b618116506ade5e5fe7475f43 | L(K) ≤ 8(ln(em))^{153ε} for d(K) ≥ 1−ε, ε ≤ 2^{−60}, real scalars | **COMPLETE, no gap** |
| `audit_hostile_E.md`, Section 4 (hostile auditor), Theorem E⁺ | 733b32366db4bd8b9310b2ae8b71776e | (1) L(K) ≤ (1+Cε^{1/4})(ln(em))^{Cε}; (2) every Banach space with (D) and the constant 1−ε: the Theorem of the sheet N141 with γ = Cε | **COMPLETE, no gap** |

## 1. The blind reader's proof, step by step

| Step | What I checked | Result |
|---|---|---|
| Step 0 | for b with zero entries by continuity; Σ(\|w_j\|−b_j)² ≤ 2−2(1−ε) for \|b\| = 1 | correct |
| Potential f | at p = T−16ε both formulas give 128ε and the derivative −16; f' ≤ 0 on [0,p] needs p ≤ 1, true since T ≤ 1; f(0) = 128ε+16p−8p² ≤ 4+8 | correct |
| (F1) | second derivatives of f(\|x\|)−x²/(2ε): −16−1/ε, 0, −1/ε; the jump of the derivative at 0 is 2f'(0) ≤ 0 | correct; equality occurs for p ≤ \|x±h\| ≤ T |
| (F2), majorant | f(\|y\|) ≤ g(y)+½(1/ε+16)((\|y\|−p)_+)²: for y > p by two integrations from p, also beyond T (there f''−g'' = 16); for y < 0 since the axis p−1 of the parabola is ≤ 0 | correct |
| (F2), sum | g(x+h')+g(x−h') = 2g(x)−16h'²; (x+h'−p)_+ = (h'−h)_+; if \|x−h'\| > p, then h' > x+p and \|x−h'\|−p = h'−x−p ≤ h'−h; (h+η)² ≥ ½h²−η²; the coefficients of η² add up to 1/(2ε)+16 | correct |
| One step | the unordered pair \|v_j±w_j\|/a_j is \|x_j±h'_j\|, whatever the signs of v_j, w_j are; indices with x_j ≥ p: h_j = 0, (F1); −4E+(1/(2ε)+16)2εE = −3E+32εE ≤ −2E | correct |
| Repetition | ΣE_i ≤ ½Φ ≤ 6V, at most 6V^{−1/2} steps, Cauchy–Schwarz: ΣE_i^{1/2} ≤ 6V^{1/4}; the changes lie in E_i^{1/2}K and K is convex | correct |
| 4.1 | loss of the factor √2; a_j² ≥ 1/(2m) | correct |
| 4.2 | V_0 = 32ε ≤ 2^{−55}; 2^{12}V^{3/2} ≤ V^{5/4} for V ≤ 2^{−48}; ten stages, levels ≥ ½; (5/4)^{10} = 9.31…; 32ε ≤ ε^{11/12} is exactly ε ≤ 2^{−60}; V_{10} ≤ ε^8 | correct |
| 4.3 | T = 1, s = ε, p−s = 1−17ε; ε^{−2}W^{3/2} ≤ W^{5/4} is W ≤ ε^8; the rescaling divides the norm by 1−17ε; (1−17ε)^{−i} ≤ e^{34εi} | correct |
| Number of stages | J ≤ 1+ln ln(em)/ln(5/4); 34/ln(5/4) = 152.4; √2·5·e^{34ε} ≤ 8; J = 0 is included | correct |
| Order of the constants | ε_0 = 2^{−60} is fixed before m, a; nothing in the Lemma depends on m | correct |

Attacks that failed: an index that is moved can overshoot far beyond T (then f = 0, no harm); an index above p can be pushed below p (this is counted in (F1)); h'_j = 0 for an index with x_j < p (then η = −h and (F2) reads f(x) ≤ f(x)−4h²+(1/(2ε)+16)h², true); the potential is not convex near p, so that a larger step would not be allowed, but the steps are never larger than h+η. The convexity of K is used only for sums of elements of multiples of K, and the compactness only in Step 0.
Own numerical test (`second_reading_code/`): (F1), (F2) at 8 million points each, one step for 20,000 random states: no violation beyond rounding.
The proof is for real scalars: for complex v_j, w_j the moduli |v_j±w_j| are not |x_j±h'_j|.

## 2. The auditor's proof of Theorem E⁺, step by step

| Step | What I checked | Result |
|---|---|---|
| (P) | (D) for the truncated b; ‖x(f)\|−b\|² ≤ 2−2(1−2ε) = η² with η = 2√ε | correct |
| F1, price (1) | mean of (ℓ^{p+1})² by the parallelogram identity, real or complex; ℓ^{p+1} ≤ T+δ_j; only the indices of L_p can exceed T; 9/16−1/16 = ½; π(S) ≤ Y/s; 0.45Q ≤ 2.25TY | correct |
| F1, last step (2) | U_p decreases, β^p > s/2 on U_p; Eπ(U_M) ≤ 20TY/(Ms²); ≤ TY by the choice of M | correct |
| F1, deficits (3) | g(\|·\|) is concave on ℂ, since g is concave and nonincreasing; indices of L_p bring ≤ s²/4, of U_M ≤ (δ_j)²; −1+0.075+0.25 = −0.675 | correct |
| F1, cost (4) | (80.5·6)^{1/2} < 22; 22/52 < 0.424; 0.675−0.424 > ¼ | correct |
| F2, F3, iteration | cost 52(80η²)^{−5/2}tρ^{1/4} ≤ η^{−5}tρ^{1/4}; V_{r+1}^{1/4} ≤ ½V_r^{1/4} for V_r ≤ 2^{−8} | correct |
| (1) | the weights a'_j; 24 overwritings with gaps Λτ/25; V_0^{1/4} = Cη^{25/4} beats η^{−5}; V_{r_0} ≤ V_0/m < τ/m | correct; ε_0 is very small, but absolute |
| (2) | start with w = z; F = lim F_r converges in X; the tail after stage i is ≤ ½T_iA_j because V_i^{1/4} ≤ V_0^{1/4}A_j; A_j = a_j(ln(e/a_j))^{3σ} ≥ a_j | correct |

Not used in this proof: finite dimension, real scalars, compactness. So (2) holds for all Banach spaces.

## 3. Who has checked what

- L(K) ≤ C(ln(em))^{Cε ln(1/ε)}: proof by the first hostile auditor of this target; hostile audit VALID WITH FIXES; blind reconstruction PROVED (level 1).
- L(K) ≤ C(ln(em))^{Cε} (real scalars, finite dimension): two proofs that were found independently of each other (blind reader; hostile auditor), each read line by line by the integrator.
- The factor 1+Cε^{1/4}, complex scalars, infinite families and shifts z_j (Theorem E⁺): proof by the hostile auditor, read line by line by the integrator; no blind reconstruction.
