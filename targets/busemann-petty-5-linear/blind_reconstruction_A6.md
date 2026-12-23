Curated by Paata Ivanisvili

# Blind reconstruction A6: target `busemann-petty-5-linear`, part A6 (Problem 5 of Busemann and Petty in dimension 13)

**Log (Pacific time, 22 December 2026).** 16:40 `blind_statements_A6.md` read (md5 915e97f34ba54f984a48b6c61e95ee53). 16:41 corner and strip for n = 13 verified. 16:42 first search for bands with the programs of `code_blind_A3/` without changes: it became slow at c = 1.09, and I stopped it. 16:45 the inequality (2.1) below. 16:53 two technical bounds in the search program (for σ and θ) turned out to be too small; with larger ones far fewer bands are needed. 17:03 search finished, 17:04 n = 13 complete. `blind_hints_A6.md`, `constructor_A6.md`, `code_A6/` and the audits were not opened. The hints `blind_hints_A3.md` had been opened at 15:39 for n = 5.

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **Lemma 2** | **VALID: proved** (Section 1) | 1 |
| **Theorem 1⁗** (n = 13) | **VALID: proved**, computer-assisted, with my own certificates, my own verification and my own covering | 2 (because of the hints of part A3; the hints of part A6 were not opened) |

| Dimension | Own certificates | Own verification | Covering | Complete at (PT) |
|---|---|---|---|---|
| 13 | yes: 1 corner, 1 strip, 192 bands | yes, no failure | exact, no uncovered cell | 17:04 |

No correction of the statements. No given number is used. Lemma 2 is not used in my proof of Theorem 1⁗.

## 1. Lemma 2

*Proof.* Let S = S^{n−1} with the normalized measure σ. For a continuous function f let Tf(u) be the mean of f over the set {v ∈ S: ⟨u,v⟩ = cos θ}, a sphere of dimension n−2 ≥ 1 with its rotation invariant probability measure. T is linear, commutes with rotations, T1 = 1, and Tf ≥ 0 if f ≥ 0. So on the harmonics of degree l it is the multiplication by a number; applied to v ↦ P_l(⟨v,e⟩) and evaluated at u = e it gives this number: P_l(cos θ) (Funk–Hecke). As |P_l| ≤ 1 on [−1,1], T extends to a contraction of L²(σ).
Put f = ρ^a−r^a and g = ρ^{n−1}−r^{n−1}. Both are continuous, and f, g ≥ 0, because a > 0 and ρ ≥ r. So
 0 ≤ E[f·Tg] = Σ_{l≥0}P_l(cos θ)E[f_lg_l];
the series converges absolutely. For l = 0: f₀ = E[ρ^a−r^a], g₀ = 1−r^{n−1}. For l = 1: f₁ = 0, because ρ is even. For l ≥ 2: f_l = (ρ^a)_l, g_l = (ρ^{n−1})_l. This is the assertion. ∎

Convexity is not used; ρ only has to be continuous, even and ≥ r > 0. For a < 0 the first factor changes its sign and the proof gives the opposite inequality. *How it could be used:* for a weight w ≥ 0 the term w(1−r^{n−1})(ρ^a−r^a) may be added to the integrand, if M_l is replaced by M_l−½wP_l(cos θ)(ε_aε₁ᵀ+ε₁ε_aᵀ) for l ≥ 2. I did not need this.

## 2. The criterion for n = 13

The criterion of Section 3 of `blind_reconstruction_A3.md` and Section 1 of `blind_reconstruction_A4.md` applies to n = 13 without changes: the integrand with the terms of Lemma 1, the bound (1.1) of A4 with the numbers σ, θ ≥ 0, bands, strips, the corner near the ball, the matrices for all k. The new part is the covering.

**2.1. A sharper upper bound for w₀.** Let m = n−1, 0 < x < R, and let F(t) = α+βt^m+γt^{m+1}−t^{m+3} be the function with F(x) = F′(x) = 0 and F(R) = 0. *Then for every normalized solution with ρ ≤ R*
 (2.1) w₀ ≤ α+β+γv₀.
*Proof.* α, β, γ exist and are unique; elimination gives γ = (m+3)∫_x^Rt^{m−1}(t³−x³)dt / ((m+1)∫_x^Rt^{m−1}(t−x)dt) > 0. F has four terms, so by Descartes' rule it has at most three positive zeros, counted with multiplicity. These are x, x and R. Since F(t) → −∞ for t → ∞, F < 0 for t > R; F changes its sign at R and not at x. So F ≥ 0 on (0,R]. Now take the mean of F(ρ) ≥ 0 and use Eρ^m = 1, Eρ^{m+1} = v₀, Eρ^{m+3} = w₀. ∎
The best x is the one for which a function ρ with the two values x and R has the given v₀. The bound (1.2) of the report on part A4 uses only the measure ρ^{n−1}dσ; (2.1) also uses that σ itself has mass 1. The difference is large when v₀ is near 1, because v₀ = 1 forces ρ = 1. For example, for c = 1.15 and v₀ = 1.03, (1.2) gives o = w₀/v₀³ ≤ 1.32, and (2.1) gives o ≤ 1.07.

*Use in the covering.* Consider a cell c_a ≤ c ≤ c_b, v_a ≤ v₀ ≤ v_b and an interval o₁ ≤ o ≤ o₂. There w₀ ≥ o₁v_a³ and R² ≤ o₂B(c_b,v_b). If α+β+γv_b < o₁v_a³ for R = (o₂B(c_b,v_b))^{1/2} and one x, no solution has these parameters. This is checked in exact arithmetic for a chain of adjacent intervals.

**2.2. The matrices for all k.** For k ≤ 40 by exact elimination. For k ≥ 42 as in 1.4 of the report on part A4: (n−6)(k²+nk) > 2n holds for n = 13, so E_k|λ_k| decreases.

## 3. The computation

*Programs* (`code_blind_A6/`): copies of the programs of `code_blind_A3/`, with these changes: (2.1) in `bands.py` (function `mend`); larger bounds for the free numbers σ and θ (every choice of σ, θ ≥ 0 is allowed in (1.1) of A4, so this is only a matter of the search); in the verification of a band the interval of c is halved only for those cells where this is needed (`cells_ad` in `verify3.py`); the ranges for n = 13; and small changes in the search (order and size of the trial bands). They use `verify.py` and `cover.py` of `code_blind_A2/`.

| | |
|---|---|
| A priori ranges | c < 1.54, w₀ < 6.95 (proved as in the report on part A2) |
| Corner | 1 ≤ c ≤ 1.01, w₀ ≤ 1.08; powers 12, 15, −11, 32; verified, 24 587 cells and the interval Hessian near the ball |
| Strip | 1.01 ≤ c ≤ 1.02, w₀ ≤ 1.10; powers 12, 15, −11, 32; verified, 24 787 cells |
| Bands | 192, for 1 ≤ c ≤ 1.54; powers 12, 15, −4, 6, 30: 155; 12, 15, −8, 4, 20: 36; 12, 15, −4, 6: 1; all verified, 2 144 133 cells |
| Covering | 1587 cells in (c,v₀); in each of them the certificates contain all o ≥ 1 that satisfy r ≤ 1, (1.2) of A4 and (2.1); no gap |

Every certificate is verified with a margin of 10⁻⁹ in the parameters. The verification takes 48 s on two processes, the covering 17 s.

*Tests* (evidence only). `test_direct.py`: the integrand, written down without the elimination and without the other programs, at 364 140 random admissible points: largest value −3.1·10⁻³. `test_identity.py`: the identity for the mean of the integrand for n = 13 agrees to 12 digits. `test_moment.py`: (2.1) for 6000 random measures with up to four values, no violation, equality for two values; Lemma 2 for 18 000 cases (n = 3, 4, 5, 8, 13), always positive. `negative_controls.py`: changed certificates are rejected (10 of 10 for each of five kinds of change), unchanged ones are accepted, and without the corner and the strip, or without the bands at c = 1.2, the covering program reports gaps.

*To repeat* (in `code_blind_A6/`): `python3 bands.py verify 13 n13 2` and `python3 bands.py cover 13 n13 1.54 6.95`. Outputs: `verify_n13.txt`, `cover_n13.txt`.

md5: `n13/bands_n13.txt` 3f30131a4e17b9d5fcbe25c8bc30a6a1, `n13/corner_n13_1.01_1.08.json` 656ba1780e027a642b9523e583c7f85b, `n13/strips_n13.txt` f9c6548449d972077e15bd49214dd0aa.

## 4. Proof of Theorem 1⁗

As in Section 5 of the report on part A3. Let K ⊂ ℝ¹³ satisfy the hypothesis; assume the position and normalization there. The numbers (c,v₀,w₀) lie in the a priori ranges and satisfy r ≤ 1, (1.2) of A4 and (2.1), so they belong to a certificate. In a strip or band the mean of the integrand is ≥ 0, while the integrand is < 0 almost everywhere; this is impossible. So the parameters belong to the corner, and there K is a ball. The original body is an ellipsoid. ∎

## 5. Remarks

1. *Where the hypotheses are used, imported theorems, limits:* as in the reports on parts A2 and A3.
2. *What comes from the hints of part A3 or from the statements:* the pairs (a,κ) in Lemma 1 and the bound for |∇log h|. *Own:* bands and strips, the covering, (2.1), all numbers.
3. *Is the statement trivial?* No: the ball satisfies all conditions with equality, so there is no strict certificate at c = v₀ = w₀ = 1, and the corner needs its own argument. In the plane the statement is false (Radon curves).
4. *Literature:* the search of 16:21 PT (arXiv interface; see the report on part A3) found nothing on Problem 5 in a fixed dimension. No new search was made.
5. *Larger dimensions* (numerical evidence only, nothing is claimed, no run was made). At about a dozen points (c,v₀), with the largest admissible o and with the powers n−1, n+2, −4, 6, 30, the best margin in the search was at least 0.05 for n = 13. For n = 14 it was positive but as small as 0.001, for n = 16 negative at most of the points, for n = 20 negative at all of them. So with these powers, and without additional terms such as Lemma 2, the method seems to end near n = 14.
