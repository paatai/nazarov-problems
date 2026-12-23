Curated by Paata Ivanisvili

# Hostile audit A of N064: the exponent 3/2 (target `gradient-curve-tail-3`)

Audited file: `constructor_A.md`, md5 48510a7597ab4a25eed994b6c0889e96, read completely twice; compared again at 23:00 PT: unchanged. Also used: [NSV] (Theorems 1.2, 1.4, Lemmas 2.4, 2.6, Section 12.2), Theorem D of `paper/gradient-curve-tail`, the sheet N064. Not read: any `blind_statements` file. Audit of 21 December 2026, 22:54–23:10 PT. Script: `code_audit_A/`.

## 1. Verdict
| Claim | Verdict |
|---|---|
| Lemmas 1–4 (smoothed potential, zeros, large deep region, depth) | VALID |
| Lemmas 5–7 (length of a gradient curve in a unit disc) | VALID |
| Lemmas 8–10 (probabilities) | VALID |
| **Theorem 1:** P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for R ≥ R_0 | **VALID** |
| **Corollary 2:** cR^{3/2}/log R ≤ Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for large R, so Λ(R) = R^{3/2+o(1)} | **VALID** (upper bound for Λ: the project's verified Theorem D) |
| Novelty | NEW AS FAR AS I CAN TELL |

**Overall: VALID. No mathematical fix.** An independent second proof with a weaker logarithm (Part II of `../gradient-curve-tail-2/blind_reconstruction_A.md`) is also valid; see `../gradient-curve-tail-2/audit_hostile_C.md`. The two proofs share only the Cauchy–Schwarz step and a union bound over connected sets of cells.

## 2. Fixes (wording and credit)
- **T1 (credit, required).** The method of Lemma 5 is in D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50, DOI 10.4064/ap200527-3-6; cite this instead of the article of 2006, which treats linear projections on algebraic sets.
- **T2.** Case 2b: the displayed form of (8.1), Σ(n_w+1) ≥ cR/log R, does not give n_w ≥ c_3R. The first form does: R/2 ≤ 1+CΣ_{w∈𝒲}(n_w+log R) with |𝒲| ≤ 25. Say so.
- **T3.** The header says "this version 23:20 PT"; the file was written at 22:47 PT. Correct the time.

## 3. The points I was asked to attack
**Smoothed potential, |∇V|² ≤ 4(b−V).** T_{z+h}f(ζ) = e^{i Im(hz̄)}T_zf(ζ+h)e^{−ζh̄−|h|²/2}: recomputed. The derivative of ρ = Σ2^{−k}|ξ_k|² is Re(hΣ2^{−k}√(k+1)ξ̄_kξ_{k+1}); the two sums combine with the factor 2(2^{−k}−2^{−k−1}). Cauchy–Schwarz gives |∇V|² ≤ ½𝒩, 𝒩 the mean of k for the weights 2^{−k}|ξ_k|²/ρ, and Jensen's inequality (4/3)^𝒩 ≤ ρ*/ρ ≤ e^{2(b−V)}. The constant is 1/log(4/3) = 3.48. The inequality is local; the Lipschitz bound needs a convex domain, and Ω_b is a disc. Correct.

**Zeros by Jensen (Lemma 2).** The part |ζ| ≥ t = 2s_0+2 of ρ(z_0) is ≤ (4/3)e^{−2}ρ(z_0) = 0.18ρ(z_0), because t²/2 ≥ 2ϱ(z_0)²+2; so some z_1 with |z_1−z_0| < t has U(z_1) ≥ V(z_0)−log 2. Radii: s ≤ 5.5s_0, es+t ≤ 17.5s_0. Count: s_0²+½e²(5.5)²s_0²+1 = 112.8s_0²+1 ≤ 120s_0². Correct, with multiplicities.

**Many visited cells or zeros force a large deep region (Lemma 3).** ϱ ≥ ½ϱ(w) on D(w,½ϱ(w)). The discs D(w,½) give |𝒲| ≤ C|G|. For the zeros: Vitali (radii ½ϱ(w_i), enlarged 3 times), D̄(w,4) ⊂ D(w,½ϱ(w)) since ϱ(w) ≥ 10, and Lemma 2 with s_0 = ϱ(w_i). The clusters of zeros are paid for by the area of the region they force to be deep. Correct; this is the key idea.

**Depth (Lemma 4).** cap E ≥ 1/8; Green function of D(0,6): p ≤ log 9+log 8 on D(0,6), p ≥ log(33/24) on D(0,1); boundary values on E add up to 0. Then |ξ_k(w)| ≤ √k!e^{−2c_0M}, the terms k ≤ k_0 = ⌊c_0M/log M⌋ are negligible and the rest is ≤ (3/4)^{k_0}ρ*(w). So b−V(w) ≥ k_0/8−1. The loss log M is real for one cell (a zero of order M/log M). Correct.

**Length in a unit disc (Lemmas 5–7). What is approximated, and with what error?** Only the regular part. g = T_wf = P_bk, P_b the monic polynomial with the zeros of g in D̄(0,4). The analytic function k'/k is replaced on D̄(0,1) by a polynomial Q of degree N = C_1 log R with error ≤ η = R^{−30}; its Taylor coefficients are ≤ 126R²3^{−j}, because log|k| is harmonic in D(0,4), ≤ R there and ≥ −8R² at 0. The logarithmic poles are kept exactly. So W−W_0 and ∇W−∇W_0 are ≤ η on the whole disc, also next to the zeros, and the degree is δ = n_w+C log R, not a power of R. *Crofton–Bézout:* J̃ has degree ≤ 6δ, ℋ¹({J̃ = 0}∩D̄) ≤ 6πδ, so ∫min(1/κ,1/μ)dv ≤ 6πδ+2π. *Transfer:* on the set where |∇U| ≥ κ = R^{−3} the levels of U and W_0 differ by ≤ η, and the integral of sup_{|v−u|≤η}F̃ exceeds that of F̃ by ≤ 2η Var F̃ ≤ CR^{−30}δ³R³. For this only a polynomial bound for the number of monotone arcs is needed; the count (points of Z by Bézout, at most 2 deg p half-branches at a point, also if {p = 0} contains the unit circle) is correct. *Several visits:* U is injective on Γ, so all visits of Γ to the disc are contained in one integral over the levels. *Genericity:* Lemma 6 recomputed: J = 3st/2+O(|(s,t)|³) near the critical point constructed there; a proper real algebraic set has empty interior, so Q can be perturbed by ≤ η/2. *Slow part:* ∫_{|∇U|≤R^{−3}}|∇U|dτ ≤ R^{−3}τ_0. All correct.

**Time.** length(Γ_+)² ≤ τ_0(U(0)+M) ≤ 2Mτ_0, U(0) ≤ V(0) ≤ b ≤ M by (E3); P{τ_0 > t} = e^{−2t}. Correct.

**Large deep region (Lemmas 8, 9).** Covariances of ξ_0(w) are e^{−|w−w'|²/2} in modulus; at distances ≥ 10 the row sums are < ½, so the density is ≤ (2/π)^n. Residue classes mod 10 give ≥ A'/100 points of each connected set; the number of sets, e^{5A'}, is absorbed because m → ∞. Lemma 9: ϱ(w) ≥ 4√m−1 ≥ 3√m, so U(w) ≤ V(w) ≤ b−9m ≤ −m. Correct.

**Powers of log R.** With M = R^{1/2}log R:
| Cost | Value |
|---|---|
| time | R²/(4M) = R^{3/2}/(4 log R) |
| depth per cell, m ≍ M/log M | ≍ R^{1/2} |
| number of cells, ≥ cR/log R (loss: degree log R in Lemma 7) | |
| depth, total | ≍ MR/(log R)² = R^{3/2}/log R |
The two costs balance, so within this proof the logarithm is optimal.

**Union bounds and measurability.** All events that are estimated are countable unions of conditions on finitely many ξ_0(w), on ρ** at lattice points, or the events (E1), {τ_0 > t}; curves and regions occur only on the left side of inclusions. (E3) is reduced to lattice points by |ζ|² ≥ ½|x−w|²−1 (constant (6/5)e^{1/2} = 1.98 ≤ 2). Correct.

**Case 2b.** 120 max(16,ϱ(w)²) ≥ n_w ≥ c_3R gives one disc of area ≥ cR with depth ≥ cR: probability e^{−cR²}. Correct.

**Special cases tried.** Zeros at tiny mutual distances; a zero of high order; no zeros near the curve (f = e^{αz²+βz}); a curve that winds inside one cell; U(0) ≤ −M; zeros on |ζ| = 4 or on the unit circle; {J̃ = 0} containing the unit circle. No problem found.

**Numerics (evidence only).** Lemma 1: ratio ≤ 0.87 in 60 cases, a third of them with a deep cluster. Lemma 2: ≤ 8 % of the bound. Curves in the unit disc with up to 150 poles: length ≤ 2.4.

## 4. Match, status word, novelty
*Match.* Question 12.2 asks for the order of decay of P{ℓ_z > R}. **Settled:** the exponent, −log P{ℓ_z > R} = R^{3/2+o(1)}. **Open:** the power of log R (between −1 and ¼), hence the order up to constants, which is the form in which the source states its own results for the basin diameter and for the distance to the sink. *Status word:* I propose to keep **partial**, and to say in the first line that the exponent is settled.

*Novelty.* Searches as in `../gradient-curve-tail-2/audit_hostile_A.md`: no result on ℓ_z. New as far as I can tell: the theorem, the use of V with Lemma 3, and Lemma 7. Known: the length and area estimate ([NSV], Section 8), the method of D'Acunto–Kurdyka, the small-ball estimates.

## 5. Wording I accept for the sheet
"There are absolute constants c > 0 and R_0 such that P{ℓ_z > R} ≤ exp(−cR^{3/2}/log R) for R ≥ R_0. With the lower bound exp(−26R^{3/2}(log R)^{1/4}) of the second pass this gives cR^{3/2}/log R ≤ Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for large R, so Λ(R) = R^{3/2+o(1)}. The exponent 3/2 has two independent proofs. Open: the power of log R." The proof sketch in Section 13 of `constructor_A.md` is correct; add the credit T1.
