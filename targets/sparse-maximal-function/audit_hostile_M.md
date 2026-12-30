Curated by Paata Ivanisvili

# Hostile audit: sup_Q ⟨f⟩_Q⟨g⟩_Q on the line and one combination of the adjoint bilinear Riesz transforms (N028)

Started 29 December 2026, 11:18 PM PST; finished 29 December 2026, 11:39 PM PST. Object: `targets/sparse-maximal-function/constructor_M.md`, md5 9a835f21b2fe4922e8bd0cbf22165cea (agrees with READY.txt). No other report on this target was read.

## Verdict

| Claim | Verdict |
|---|---|
| Symbol of D, D = (2π)^{−1}{(R^{(1)})^{∗2}−(R^{(2)})^{∗2}} (0.1, 0.2) | VALID |
| Theorem E: ∫g\|f+iHf\|+c_0(area integral) ≤ (π/2)‖D[f,g]‖_1 for f, g ≥ 0 in L² | VALID |
| Proposition 3: ‖𝓜‖_1 ≤ B_0(‖D[f,g]‖_1+𝒢_f^{loc}) | VALID |
| Lemmas 4–8, (F0)–(F4), (N0)–(N2), Proposition 9, summation (8.2)–(8.4) | VALID |
| **Theorem 0.1:** ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_1 ≤ C‖D[f,g]‖_1 for all f, g ≥ 0 in L²(ℝ) | **VALID** |
| Corollary 0.2: for n = 1, 1 < p < ∞, one function in L^∞, two weights, nothing is lost | VALID |

No gap and no fatal issue was found. Two cosmetic corrections and three recommended or optional additions, with complete text, are in Section 4.

## 1. Which point of the sheet, and is it stronger?

Sheet read: `problems/N028-*/problem.tex`, commit dae4e4941 (29 December 2026, 11:07 PM PST). The object concerns the **third item of "What remains open"** ("m-linear operators with one function without weight"): is the logarithm in Theorem (m-linear operators, functions without weight decide) (b) needed for all components together and for n = 1? The sheet says that nothing would be lost, even for two weights, *if* ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_1 ≤ CΣ_{i,j}‖(R_j^{(i)})^{∗2}[f,g]‖_1 for f, g ≥ 0. The quotation in 0.2 of the target is literal. Theorem 0.1 is this inequality for n = 1, with one operator, the difference of the two components, in place of the sum. So it is **stronger than everything the sheet has for m = 2, n = 1, one function without weight**: the sheet has only ‖𝒜_𝒮‖ ≤ C(log(e+[w]_{A_p}))^{1/2}N(w) for one weight. For n ≥ 2 the item stays open.

## 2. Step table (proof read line by line, own derivation of every formula)

| Step | What I checked | Result |
|---|---|---|
| 2.1, 2.2 | class of f_0, g; decay (2.1); pairing by truncation, κ odd in s = (x−u,x−t), errors ≤ Cδ × integrable function | correct |
| 2.3 | (2.2), arcsine law (2.3), (2.4), formulas for p, q, Θ, U′; ∫ρ²/((ρ²+α²)(ρ²+β²)) = π/(2(α+β)) and its derivatives; constant 2π^{−2}·π/4 = 1/(2π); absolute convergence after the splitting into even and odd parts | correct |
| 2.4 | all four coefficients (−½cos φ twice, −(i/2)sin φ twice), boundary term 4ϑ(0)Hf(0), I(−φ) = conj I(φ), (2.6) | correct |
| 2.5 | (2.7), (2.8), boundary terms at a = ±∞ | correct |
| 2.6 | Schwarz–Pick with sin ψ; identity \|F_++F̄_−\|² = \|F_+−F_−\|²+4f_+f_−; (2.10) | correct |
| 2.7, 2.8 | weight W, Fubini, (2.12), aperture ¾ < 1, passage to L² by (Q1) and Fatou | correct |
| (S1) | f∗g∗ ≤ CΣ2^{−i/2}M_i; principal intervals, number of ancestors j ≤ i, ‖M_i‖_1 ≤ C(i+1)‖𝓜‖_1; random grid 7/8+7/8−1; −y²ΔX^s ≥ s(1−2s)X^s(\|a\|²+\|b\|²); Green's formula and domination by (Mf Mg)^s; level sets 𝓛_k, 𝓡_k | correct |
| (S2) | (3.2) from Δ(fgh), symbols 2(ηζ+\|ηζ\|)σ^{−2} etc.; the six boundary values on ξ = 0, η = 0, ζ = 0 agree with those of D (this is why one kernel suffices here) | correct |
| (S3) | m = ξn, ηn, ζn at the three lines; kernels 2^{j−k}ω_jω_k and 2^{l−k}ω_l(x−u)ω_k(u−v); (3.4), (3.5); order "first sum → integral with f_{2^iy′}, then means f^{[r]}" (needed, because f^{[r]} is not stable) | correct |
| (S4) | 0.2476 < ¼; the two starting points; (3.6), (3.7); three circles along a chain, exponent θ_0^M, M ≤ C(i_0+1); 0.389−0.253 > 0.1; total weight of z″ | correct |
| (S5) | (3.9)–(3.11), three regimes of the kernel k; absorption uses ‖𝓜‖_1 ≤ ‖Mf‖_2‖Mg‖_2 < ∞, which holds a priori for L² functions | correct |
| 4.1–4.4 | lengths in [¾2^{−n},(9/4)2^{−n}], k ≤ 3, "at most two generations" (3/2 > 1+1/16); L, k, slots depend on the cells only; conditional uniformity given 𝓕_n; 2·200·8 = 3200 | correct |
| Lemma 4 | (i) P_{y′}∗1_I ≤ CP_y∗1_I, (ii) counting of pairs, (iii) Fubini in e, M_j for j ≤ n_0 (factor 2^j) and by Taylor's formula for j > n_0; one end point at a time; bounded overlap for the second statement; C may depend on c_1 (allowed by the order of choices) | correct |
| Lemma 5 | bracket 1_{(u,x)∉Q×Q}−θ(d/\|Q\|) in the three ranges of d; ∫d^{−2}dz ≤ C/t; part outside of Q | correct |
| Lemma 6 | the identity on Q′ (added again term by term), atoms: δ ≥ ℓ, δ < ℓ with the logarithm (third sum of ℰ), one stop with z outside, infinitely many stops by (Q1) and Fatou | correct |
| Lemma 7 | Green's formula in Q×(ε,\|Q\|), sides by φ_kγ_k, top by X∗, ∫_{Q′}H1_{Q′} = 0 | correct |
| (F0)–(F2) | predecessor of a stop; (3.1) with X^{1−s} ≤ (C𝔇/r_0)^{1−s}; (6.1) by Kolmogorov with the exponent 2s′ < 1 | correct |
| (F3) | difference of two truncations is supported in d < 2\|Q\|, so f1_{5Q}, g1_{5Q}; smooth against sharp truncation; weak type L¹×L¹ → L^{1/2,∞} of T_max; Hölder with 1−s/s′ | correct |
| (F4) | constant 1 in front of \|Q\|\|D_Q\|; ∫_RΔ = ∫ĝHf̂ from the symbol at ζ = 0; Lemma 7; 2\|a\|\|b\| ≤ \|a\|²+\|b\|² | correct |
| 7.1, (N0), (N1) | measurability of f^{[n]}, ĉ_I; Q is not a stop of its own period in either generation; (7.1) items (a)–(e): μ_e, γ and \|γ\|\|Q″\| ≤ Σ‖μ_e‖_1, both logarithms, case d > \|Q″\| | correct |
| (N2) (α) | five kinds of removed points; (7.3), (7.4) | correct |
| (N2) (β), (γ) | n(y) ≥ generation of Q from y ≤ (4/9)c_1\|Q\|; I not in a stop, so \|ĉ_I\| < Kf∗; factor c_1^{3/2} in Λ_w; (7.5)–(7.7); 0.6y < ¾y, 𝐦ĝ ≥ ⅔g_{(z)} | correct |
| Lemma 8 | three kinds of points; constant independent of Λ, c_1; 4.4 used with 10y ≤ 10c_12^{−n(y)} | correct |
| Prop. 9 NEAR | exits 2C_9r_2^{−s} = ¼; windows by v; (N1), (N2) each ≤ (A/8r_1)(𝔅+Err); 𝔅′ absorbed by −¾AΣ\|Q′\|\|D_{Q′}\|−A∫_S\|D\|; C_9−r_1−¼ ≥ ½C_9 | correct |
| Prop. 9 FAR | exponents (r_0/ρ_Q)^{s′−s}, (X∗)^s𝔇^{1−s} = ρ^{1−s}X∗; (1+A)𝒢(Q) ≤ (2C/C_9)Y; −A\|Q\|\|D_Q\| cancels; no error with C_1 | correct |
| 8.2 | an interval is no stop of its own period (both generations); pieces ≤ ¾\|P\|; (8.1); telescoping; Lemma 4 for the starts of the levels ≤ k; levels die out | correct |
| 8.3 | every z lies in one R_Q; V(Q_0)\|Q_0\| → 0 for f, g ∈ L¹; (8.4); A grows like a power of n_0, Lemma 4 gains 2^{−n_0}; passage to all f, g ≥ 0 in L² by (Q1) and Fatou | correct |
| 0.1, 0.2 | symbol −i(2ξ+η)(ξ²+(ξ+η)²)^{−1/2}; D = (2π)^{−1}{(R^{(1)})^{∗2}−(R^{(2)})^{∗2}}; Corollary 0.2 by sparseness and duality | correct |
| numerical test of my own | (2.11) with the area term, f = 1–4 Poisson kernels with random parameters (scales 10^{−2}–3), g = δ_0; 12 cases | (2.11) holds in all cases, smallest slack 0.004 of 0.041, typical 10–15 % of Π(0); \|F(0)\| ≤ (π/2)‖D‖_1 always |
| stress test of my own | f = Cantor type density with L levels on the circle, sparse form over the Cantor intervals, best g by linear programming | quotient 1.17, 1.72, 2.30, 2.80 for L = 1,…,4: almost linear, so I looked for a contradiction. The function k = (2/π)arg(f+iHf) gives upper bounds for all g ≥ 0: 1.75, 2.98, 4.71, 5.56, 6.10, 6.42, 6.59 for L = 1,…,7, with increments that decrease geometrically. So the quotient stays bounded (floating point) |

## 3. The points that decide the validity (own derivation)

**(a) The inequality in Theorem E.** Put G(φ) = cos φ·T(φ)+sin φ·V(φ), T(0) = V(0) = 0. From (2.7), (2.8) and Schwarz–Pick, |F_+−F_−|² ≤ sin²ψ(|F_+−F_−|²+4f_+f_−), we get |T′(ψ)| ≤ 4tan ψ∫(f_+f_−)^{1/2}|L_+′L_−′|da ≤ tan ψ·V′(ψ). Hence G(φ) ≥ ∫_0^φ(sin φ−cos φ tan ψ)V′(ψ)dψ = ∫_0^φ sin(φ−ψ)(cos ψ)^{−1}V′(ψ)dψ ≥ 0. f ≥ 0 is used here only, g ≥ 0 only when (2.11) is integrated against g.

**(b) Why one combination suffices.** The symbol of D vanishes on the line η = −2ξ; so no argument that uses only multipliers can work, and for complex functions the inequality is false: f = e^{iNx}φ, g = e^{−2iNx}φ, φ ∈ C_c^∞, gives ‖D[f,g]‖_1 = O(1/N) (near (N,−2N) the symbol is −i(2a+b)/(√2N)+…), while |f||g| = φ². Two facts replace the second operator. (i) On the three lines ξ = 0, η = 0, ζ = 0 the symbol is −i sgn η, −√2i sgn ξ, −i sgn ξ, never 0; so up to area integrals D is HP_f(g)+√2HP_g(f)−β′, and P_g(f), β, β′ are small if 𝒢_f^{sum} is small. (ii) Positivity: Theorem E bounds ∫fg and an area integral of f by the same single operator.
*Test with lacunary products:* f = Π(1+a cos λ^kx), g = Π(1+b cos λ^kx), k ≤ n. The first order part of D is (b+√2a)ΣX_{k−1}Hcos λ^kx and disappears for b = −√2a. This is no counterexample: then ab < 0, X_k is a supermartingale with E sup X_k ≤ C·X_0, and X_0 has to be paid at the largest scale. If X grows (ab > 0), the first order part does not vanish. This is what the potential V in Section 8 expresses.

**(c) A priori finiteness.** ‖𝓜‖_1 ≤ ‖Mf‖_2‖Mg‖_2 < ∞, 𝒢 ≤ C_0‖𝓜‖_1 < ∞ and ‖D[f,g]‖_1 < ∞ for f, g ∈ L²; so the three absorptions (end of Section 3, (8.2), (8.4)) are legitimate. No smallness or integrability is assumed in the final statement.

**(d) Order of the constants.** C (Sections 4–8) depends on s, s′, Λ, c_1 only. I looked for hidden dependence on K, r_2, n_0 in (N1), (N2), (7.1), (7.7): K enters only through 1/K, K² and through "E ≥ Kf∗ implies f_y ≤ E"; r_2 is not used there. So C_9 ~ n_0³, v ~ C_9^{1/s}, K ~ v, A ~ K² ~ n_0^{6/s}, against the gain n_0²2^{−n_0} of Lemma 4. Λ and c_1 are fixed before by (8.5), where only absolute constants occur. No circle.

**(e) Randomness.** The decisions of generation n are functions of the cells of level n; given 𝓕_n the end points are independent and uniform in these cells; Lemma 4 uses one end point at a time. ĉ_I uses means over J^{(n)}, not over J; the difference is the mass at the other end point e′ and costs a logarithm, which the third sum of ℰ pays. All of this is consistent.

## 4. Issues

No fatal issue, no gap. Nothing has to be changed for the validity. Small points:
1. *Cosmetic, 2.2.* With t fixed, |x−t| ≤ δ and |u−t| ≤ √2δ. Replace "the supremum over a ball of radius δ" by "the supremum over |x−t|, |u−t| ≤ 2δ".
2. *Cosmetic, 2.8 and 8.3.* Add: "If f ≡ 0 or g ≡ 0, both sides are 0."
3. *Recommended addition (class of functions).* The sheet writes "for all f, g ≥ 0" without a class. Text to add after Theorem 0.1: "**Remark.** Theorem 0.1 holds with the same constant for f ≥ 0 in L^p(R), g ≥ 0 in L^{p′}(R), 1 < p < ∞. Let f_j = min(f,j)1_{[−j,j]}, g_j = min(g,j)1_{[−j,j]}. These functions are in L²; D[f_j,g_j] → D[f,g] in L¹ by (Q1) with the exponents p, p′; and sup_{Q∋x}⟨f_j⟩_Q⟨g_j⟩_Q increases to sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q. Use monotone convergence."
4. *Recommended addition (positivity).* "For complex functions, with |f|, |g| on the left side, the inequality is false: see f = e^{iNx}φ, g = e^{−2iNx}φ, where ‖D[f,g]‖_1 = O(1/N)."
5. *Optional addition (converse).* "D is a bilinear Calderón–Zygmund operator, so by Lerner–Nazarov, Theorem 13.2, |D[f,g]| is at most C times a sum of boundedly many sparse operators for bounded f, g with bounded support, and ‖D[f,g]‖_1 ≤ C‖sup_{Q∋x}⟨|f|⟩_Q⟨|g|⟩_Q‖_1; by approximation this holds in L²×L². So for f, g ≥ 0 the two norms in Theorem 0.1 are comparable." Then Corollary 0.2 is an equivalence: the norm of the one operator R^{(1)}−R^{(2)} is comparable with the supremum of the norms of the sparse operators.

*Sharpness, necessity:* the text makes no such claim. The numerical remark in 9.3 is marked as not used. The constant from the proof is larger than e^{200}; the text says so. I ran check_theorem_E, check_symbols, check_constants, check_other_end_point; the last lines agree with 9.3. I did not run lp_ratio.
*Quoted results:* checked in the sources: Grafakos–Torres (maximal operator), Theorem 1 and Corollary 1; Fefferman–Stein, Theorems 3 and 9; Lerner–Nazarov, Lemma 6.3. Not opened: Coifman–Weiss, Theorem (4.1); Coifman–Meyer–Stein, Theorem 1; Grafakos–Torres (Adv. Math.), Proposition 6. They are used in their standard form.

## 5. The question of the sheet

For n = 1 the third open item is answered completely in the setting of Theorem (b) of the sheet (1 < p < ∞, second function in L^∞): no logarithm, nothing is lost, even for two weights, and one operator is enough. This is stronger than what the sheet asks (sum of all components). It also shows a difference between the dimensions: for n ≥ 2 and only R_1^{(1)}, R_1^{(2)} the sheet has the sharp power ½ of the logarithm and an infinite loss for two weights. **Still open:** n ≥ 2 with all components; the proof has no substitute there for log(f+iHf).

## 6. Novelty and credit

A short search (29 December 2026) found no result that contains Theorem 0.1. The known bilinear results go in other directions. Lerner–Nazarov (Theorem 13.2) and Conde-Alonso–Rey give only the converse inequality. Lerner–Ombrosi–Pérez–Torres–Trujillo-González (Theorem 3.11) and Kakaroumpas–Nieraeth deduce the joint Muckenhoupt condition from the boundedness of the multilinear Riesz transforms; this tests single cubes and does not bound the maximal function. Li–Sun (Houston J. Math. 42 (2016), 977–990) characterize two-weight bounds for multilinear maximal operators by testing conditions, without singular integrals. Li–Wick (Canad. Math. Bull. 60 (2017), 571–585; weak factorization of H¹ by multilinear Riesz transforms) and Dalenc–Petermichl (J. Funct. Anal. 266 (2014), 5300–5320) prove lower bounds for commutators by the BMO norm of the symbol; positivity plays no role there, and by 3(b) a theorem without positivity cannot give Theorem 0.1. The linear predecessor is the converse L log L theorem for f ≥ 0 (Zygmund, Stein 1969); the use of arg(f+iHf) as a test function is classical in the linear case and should be credited. The other tools (paraproducts and H¹–BMO, tent spaces, random grids, stopping times) are standard and are quoted. New as far as I can tell: Theorem E with its area term, Theorem 0.1 and Corollary 0.2.
