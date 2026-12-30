Curated by Paata Ivanisvili

# N131 (abn-exponent-2): the exponent π for one set in boundedly many intervals against an arbitrary set — report of Constructor A

Started Tuesday 29 December 2026, 4:13 PM PT; this version: @@TIME@@ PT. Working log: `log_A.md`; numerical scripts: `code_A/`.

**Status: PARTIAL.** The question (is κ* = π, that is, are two intervals the worst case for the exponent in the Amrein–Berthier–Nazarov inequality?) is NOT settled for two general sets; for them only π ≤ κ* ≤ 8 log 2 is known. Proved here: the exponent is π for every set Σ of finite measure if the other set S is
 (a) a union of two intervals of equal length at any distance (exact comparison with two intervals, no loss of constants);
 (b) a union of two intervals of any lengths whose distance is at least a quarter of their total length, or smaller in an explicit range;
 (c) a union of boundedly many intervals whose gaps are not too small compared with their lengths (explicit condition).
This covers most of the sub-case which the sheet names as open ("Σ consists of two intervals whose distance is comparable to their lengths, E arbitrary"). It does not cover two intervals of different lengths at small distance, small gaps between three or more intervals, or sets with an unbounded number of pieces. No pair with a larger exponent was found.

## 1. Claims

**Setting.** f^(ξ) = ∫f(x)e^{−2πixξ}dx; P_S = multiplication by 1_S; P_Σ = Fourier multiplier 1_Σ; C(S,Σ) = the best constant in ‖f‖² ≤ C(∫_{ℝ∖S}|f|² + ∫_{ℝ∖Σ}|f^|²), f ∈ L²(ℝ); C(S,Σ) = 1/(1−‖P_ΣP_S‖). κ* = limsup_{t→∞}t^{−1}sup{log C(S,Σ) : |S||Σ| ≤ t}. All sets are measurable; Σ is any set with 0 < |Σ| < ∞. γ(q) = 2 artanh sin(πq/2) for 0 < q < 1. In all statements the roles of S and Σ can be exchanged.

**Theorem 1 (equal lengths; exact).** Let c > 0, x_1 ≤ x_2, S ⊂ [x_1−c,x_1] ∪ [x_2,x_2+c]. Then ‖P_ΣP_S‖ ≤ ‖P_IP_J‖ for intervals with |I| = |Σ|, |J| = 2c. So if S is a union of two intervals of equal length, then C(S,Σ) ≤ C(J,I) with |J| = |S|, |I| = |Σ|.

**Theorem 2 (any lengths).** Let J_1, J_2 be intervals of lengths l_1 ≥ l_2 > 0 at distance d > 0, l = l_1+l_2, S ⊂ J_1 ∪ J_2, T = l|Σ|. If d ≥ l/4, then C(S,Σ) ≤ C(1+T)^Ce^{πT} with C = C(d/l). The same holds for d < l/4 if, with h = d/l, s_2 = l_2/l and V(h) = (1+2h) artanh sin(π/(2(1+2h))),
  V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1+(½−s_2)/(1+h)).
(Sufficient, rounded up: h ≥ .153 for s_2 = .1; .056 for s_2 = .2; .025 for s_2 = .3; .020 for s_2 = 1/3; .026 for s_2 = .4.)

**Theorem 3 (M intervals).** Let S ⊂ J_1∪…∪J_M, |J_k| ≤ s, mutual distances ≥ h > 0. For every η ∈ (0,1]: C(S,Σ) ≤ C exp([(s+h)γ(s/(s+h)) + ηs]|Σ|), C = C(M,h/s,η). So the exponent is π (that is, C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every η > 0) if S = J_1∪…∪J_M and (s+h)γ(s/(s+h)) ≤ π|S|; for three intervals of equal length s this holds as soon as the gaps are ≥ .0124·s.

**Corollary 4 (all pairs of intervals).** If S is contained in two intervals of total length l, at any distance d > 0 and with any lengths, then log C(S,Σ) ≤ 1.10·π·l|Σ| + C log(2+l|Σ|), C = C(d/l). (Numerical evaluation of an explicit elementary function, see Section 3.4.)

**Theorem 5 (known; short new proof).** If J is an interval, then ‖P_ΣP_J‖ ≤ ‖P_IP_J‖ for an interval I with |I| = |Σ| (conjecture of Donoho and Stark, proved by Abreu and Speckbacher).

**Proposition 6 (dependence on the number of pieces).** In the sheet's theorem on separated pieces (Σ in q intervals of length ≤ b at distances ≥ K(q,η)b ⇒ C ≤ C(q,η)e^{(π+η)b|E|}) the constants cannot be chosen independently of q.

## 2. Claim ledger

| Statement | Tag | Where |
|---|---|---|
| Theorem 1 | PROVED, new as far as we can tell | Section 3.1 |
| Theorem 2 | PROVED, new as far as we can tell | Section 3.2 |
| Theorem 3 | PROVED, new as far as we can tell; uses Nazarov's Turán lemma and the coarse-graining idea of the sheet | Section 3.3 |
| Corollary 4 | PROVED up to the numerical maximization of an explicit function on a grid with an error estimate | Section 3.4 |
| Theorem 5 | KNOWN (Abreu–Speckbacher); proof with Boole maps, no source found | Section 3.5 |
| Proposition 6 | PROVED | Section 3.6 |
| Lemma CM (exit times are completely monotone in the gap) | PROVED, side result | Section 3.7 |
| Exponent π for all finite unions of intervals | OPEN; reduced on a heuristic level to (SH) or to convexity in the gap | Section 4 |
| Exponent π for general sets | OPEN | Section 4 |
| κ* > π | no evidence: no counterexample in any numerical test | Section 4 |

All proofs were re-read line by line by the author after writing; there has been no independent check yet.

