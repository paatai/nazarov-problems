Curated by Paata Ivanisvili

# N121: hostile audit of Theorem 5 (Steiner point and incentre, exact suprema relative to R and to the diameter, every d ≥ 3)
Audited: n121_T5_audit_version.md, md5 98236fe787e3c3e0dee80ed09ffac719, Section 5; programs in n121_T5_code/ (thm5_test.py and thm5_explore.py are tests, no part of the proof): thm5_check.py 19f7ba3f…, thm5_tail.py 96d0aa12…, thm5_test.py 108c9556…, thm5_explore.py a4b6ce8d…, out_thm5.txt 7940b870…. Started 30 December 2026, 03:32 PT, finished 04:05 PT. (n121_T5_blind_reconstruction.md was not opened.)

## Verdict
| Statement | Verdict |
|---|---|
| Lemma 5.1, (5.1) | **VALID** |
| 5.2: \|s−i\| < E_{d−1}R, < E′_{d−1}diam for 8 ≤ d ≤ 105 | **VALID** (condition (5.4) in ball arithmetic; confirmed for every d by my own program) |
| 5.3–5.5: the same for d ≥ 100 | **VALID** (condition (5.8): ball arithmetic for 100 ≤ d ≤ 1001, confirmed for every d by my own program; by hand for d ≥ 1002, two justifications of one line to be added, issues 1 and 2) |
| Sharpness, not attained | **VALID** (lower bound: 3.2, all d ≥ 3; the inequalities are strict) |
| **Theorem 5 (with Theorem 3: all d ≥ 3)** | **VALID** |
| Sections 1–4 | identical to md5 110c46b3469b8ddb76b5571d6a56e3fc by diff (also Theorem 4(b) with 0.91); the verdicts of n121_d5_audit_hostile.md hold. The changes asked for there (O(ε) in 4(d), mean width in 4(c), Durocher's conjecture after Theorem 3) are not yet made in this version |

**"d ≥ 100" or "d ≥ 1002"?** Both are right. The *method* of 5.3–5.5 is used for all d ≥ 100. Its condition (5.8) is checked by thm5_check.py for 100 ≤ d ≤ 1001 and follows by hand from items 1–4 of 5.5 for m = d−1 ≥ 1001, that is d ≥ 1002. For d ≤ 105 the simpler condition (5.4) is used; for large d (5.4) is false. A better title of 5.5: "End of the proof for d≥100 (ball arithmetic for d≤1001, by hand for d≥1002)".

## Issues (none fatal)
1. *To be fixed (one line), 5.5, d ≥ 1002, moments.* "E exp(¼max w_k²)≤√2N gives M₃≤8L₁^{3/2}, M₄≤16L₁²" uses Jensen's inequality for (4 log y)^p with p = 3/2, 2; this function is not concave near y = 1. Text: "For p≤2 the function y↦(4log(y+e))^p is concave for y≥0. So E(max w_k²)^p≤(4log(√2N+e))^p for p=1, 3/2, 2, and log(√2N+e)≤L+.36=L₁ for m≥1001." (thm5_tail.py already tests log(√2N+3) < L₁.)
2. *To be fixed (one line), 5.5, d ≥ 1002, "every term … decreases in m, and the left side increases".* A reason is needed. Text: "Indeed L^am^{−b} decreases for L>a/b. κ_N, U, V are at most constant multiples of √L with non-increasing constants, C_−≤m^{−1/4}e^{L/(4m)}, tan α_+≤√(2w)/(1−w) with w a multiple of L/m, and in W the moments are multiplied by m^{−1/2} or m^{−1}; so UC_−, W and δ decrease. Further 2β(α_−)−ε≥m^{−1/4}L^{−1/2}(.5094−4.05L^{3/2}m^{−3/4}), and the bracket increases; so Δ(U+V+1)/γ is at most a decreasing function." I have checked (5.8) for all real m between 1001 and 10¹² directly, without monotonicity (t5_tail_own.py: left−right ≥ 0.38 (R), 0.34 (D)); for m ≥ 10¹² the right side is < 0.02 and the left side > 0.97.
3. *Cosmetic, 5.3 and 5.4(u): support points for directions in a hyperplane.* At θ = π/2, and for V ∈ ŝ^⊥, V_k ∈ e_k^⊥, the support point can be non-unique for all directions (for instance K = L×[−ε,ε]). Text: "Where the support point is not unique, y(·) is a fixed measurable choice. (5.6), (5.2) and the inequalities of 5.3 hold for every choice, because only y∈K and ⟨y(v),v⟩=h_K(v) are used; in 5.4(u) only derivatives of h_K along the hyperplane occur, and they exist almost everywhere there."
4. *Cosmetic, 5.2: existence of the contact normals.* Text: "The compact set 𝒩={ν:h_K(ν)=r} has 0 in its convex hull: otherwise ⟨w,ν⟩<0 on 𝒩 for some w, and for small t>0 h_K(ν)−t⟨w,ν⟩>r for all ν, so a ball about tw would be larger. Carathéodory's theorem gives N≤d+1. This holds for the centre of every largest ball."
5. *Cosmetic.* Title of 5.5 (see above); docstring of thm5_check.py says "Theorem 3 for d>=8" (Theorem 5). In 5.5, item 1 for D: name the choice "sin²α=2L/(m−3)", and in item 2 for D the step 1−cosα≤2(1−E'_d)≤2.06L/m.

## The points that decide the validity, own derivation
**(a) Contact normals.** Issue 4 is a complete proof; uniqueness of the largest ball is not used. Since K ⊂ {⟨x,ν_k⟩ ≤ r} and s ∈ K: Dc_k ≤ r; Σμ_kc_k = ŝ·Σμ_kν_k = 0. For every point y ∈ K: μ_kt_k = r(μ_k−π_k), π_k ≥ 0, Σπ_k = 1 because Σμ_kt_k = 0. So for any numbers a_k: Σμ_kt_ka_k ≤ r[Σμ_ka_k+max(−a_k)_+] (sum over all k, or over a subset, with the first sum over the subset). This is the only use of the geometry in 5.2 and 5.4.

**(b) Projections.** There is no factor between dimension d and d−1: s(L) = E[h_L(G)G] with a standard Gaussian vector of the space of L, in every dimension, and h_K(G′) = h_{K_k}(G′) for G′ ⊥ ν_k. But s(K_k) is not the projection of s(K). The exact difference in the direction e_k is E[(h_K(G)−h_K(G′))G·e_k]. h_K(G) ≤ h_K(G′)+g_kt_k and h_K(G) ≥ h_K(G′)+g_k⟨y(G′),ν_k⟩; the second term has mean 0 against functions of G′. So the loss is at most E[(G·e_k)_+g_kt_k] and (5.3) holds. In (5.5) the factor m = E|G″|² = d−1 is right, since the integral is over the sphere of ν_k^⊥ ≅ ℝ^m.

**(c) Condition (5.4).** With T₁, T₂ as in the text I get g(1−b/θ−δ²−θa) ≤ (a+b)/2+θa/(2δ)+b/2+θ/2+κ_N/√(2π)+a+δM₂. This is linear in (a,b); the values at (0,0), (δ,0), (0,δ) are compared; with θ = √(2gδ) the vertex (δ,0) is the largest, and it gives (5.4). E enters only through E ≤ D = r/δ.

**(d) One projection for large d.** Law of ξ: the density of g/|G″| with the weight |G″|² is ∝ ∫ρ^{m+2}e^{−ρ²(1+ξ²)/2}dρ ∝ (1+ξ²)^{−(m+3)/2}. Upper side: three cases x_ω > q; x_ω ≤ q, τ ≤ τ₀; x_ω ≤ q, τ > τ₀. All use only x_ω+τ ≤ q_ω+τ₀ and x_e²+x_ω² ≤ λ²; √(λ²−s²) is concave, its slope at s = q = λ sin α′ is −tan α′. Lower side: H(θ) ≥ λcos(θ−α′)+τ₀′ and ≥ (z·e)cos θ+r. The terms with τ₀ give τ₀M_+(1−(1−sin^{m−1}x)) with sin x = cos(α′/2) resp. cos α′. So (5.7) is right in both cases, also for q_ω < 0 (then −τ₀ < q_ω, because H(π/2) ≥ r).

**(e) The averages.** (u): ratio of the two densities ≤ ((m+1)/2)/(m/2) = (m+1)/m; c_m = E|Z|/√(2π) for Z ∈ ℝ^{m−1}; rotation by the angle φ, sin φ = |c_k|: 2 sin(φ/2) ≤ 1.0013|c_k| for |c_k| ≤ 0.1; E|w³−w| = 1.13788; the terms with |c_k| > c₀ are ≥ −0.8|c_k|, so the sum over Γ′ is ≤ rκ_N+0.8Σμ_k|c_k| ≤ r(κ_N+1.6/E). (w): all moments recalculated; P(χ²_m < m/3) ≤ (e^{2/3}/3)^{m/2} = e^{−0.21597m}.

**(f) The two alternatives.** Every k ∈ Γ′ satisfies the first (α′_k ∈ [α_−,α_+]) or the second inequality; Markov's inequality for the second, sum for the first, r ≤ Δ. This gives exactly (5.8); w_k(α) increases in α because E[(G·e)_+f(θ)g_kt_k] = m∫(cos θ)_+fτ dσ ≥ 0 for f ≥ 0.

## Line by line
| Place | What I checked | Result |
|---|---|---|
| ζ_m, Z_m | decreasing; Z_m = (m/(m−1))c_mcos^{m−1}α; closed form ζ_m = c_mcos^{m−1}(α/2)(m/(m−1)−sin(α/2))−P(u₁ > sin(α/2)) | correct |
| Lemma 5.1 (R) | ball in the averaged body; −z·e ≤ 1−r; slope in τ ≥ 1−½; \|cosθ\| ≥ cos(θ−α) for θ ≥ (π+α)/2 | correct |
| Lemma 5.1 (D) | \|x\| ≤ 1−r from −rx/\|x\| ∈ L; both lower bounds for θ > π/2 | correct |
| (5.1) | cases α ≤ α_+ and α > α_+ (needs that E_m decreases after its maximum, r ≤ Δ) | correct |
| one change of sign | E_m′/sin α = F−P, F decreasing, P increasing up to 2 sin(α/2) = 2^{−1/(m−2)}, then decreasing; P′ ≥ ½, F′ < ½ for α ≥ π/4 | correct; the asserts in `maximum` prove it |
| (5.2) | also the version with factors a_k | correct, see (a) |
| (5.3), T₁, T₂, κ_N, M₂ | signs in (iii); E[X_+g_k] = c_k/2; Σ_Γμ_kc_k = b; independence of X and (w_k) | correct |
| (5.4) | vertices; monotone in δ; N ≤ d+1 | correct |
| (5.5)–(5.7) | see (d); v_k, w_k ≥ 0; χ ≤ cosθ tanα′+cos²θ/cos²α′ | correct |
| 5.4 (v), (u), (w) | see (e); (v) is 5.2 with θ = c₀ and a+b ≤ δ | correct |
| 5.5, (5.8) | 1−p_k ≤ 0.5013c_k²; EΣ_{Γ′}μ_kc_k² ≤ Eδ(δ+c₀) ≤ r(δ+c₀); D: factor E on the left | correct |
| items 1–4, d ≥ 1002 | E_m = (1+cosα)(1−β)+T; Δ ≤ 4 sin²(α/2)/(d−2), resp. sin²α/(cosα(d−2)); lower bound of β(α_−) with c_m ≥ √((m−1.5)/(2π)); D in the same way | correct; at m = 1001 the six constants hold with quotients 0.998, 0.995, 0.992, 0.989, 0.9996, 0.974 ≤ 1, all decreasing in m |
| table for m = 1001 | recalculated with intervals | correct (left ≥ 0.931, 0.972; right ≤ 0.545, 0.624) |
| thm5_check.py | `Dim.J` (recursion, 400 bits), `E`, `G`, `F`, `zeta`, `Ed`, `Gd`, `Fd`, `Z`; `maximum` (lower bound = value at a point, upper bound + length, \|E′\| ≤ 1); `moments`; `part1`, `part2`; `assert sl>0` | correct, all roundings in the safe direction |
| thm5_tail.py | formulas for m = 1001 (floating point, margin 0.35) | correct |

## Own programs (folder n121_T5_audit_code)
- `t5_own.py` (interval arithmetic of another library, other formulas: normalised tail P(u₁ > s) by a recursion in m, closed form of ζ_m, normal tail by continued fractions). Sample with both ends, slack (difference of the two sides), (5.4): d = 8: 0.1678 (R), 0.1251 (D); d = 9: 0.1963, 0.1556; d = 97: 0.167, 0.060; d = 105: 0.169, 0.0467. (5.8): d = 100: 0.0467, 0.1602; d = 101: 0.0586, 0.1697; d = 1001: 0.829, 0.851. **All d: (5.4) for every 8 ≤ d ≤ 105 (smallest slack 0.1673 (R, d = 97), 0.0467 (D, d = 105)) and (5.8) for every 100 ≤ d ≤ 1001 (smallest 0.0467 (R), 0.1602 (D), both for d = 100): PROVED, 14 minutes on one core.**
- `t5_tail_own.py`: the constants of items 1–4 and (5.8) for all real m ≥ 1001 (see issue 2).
- `t5_inequalities.py` (Monte Carlo): (5.2), T₁, T₂, (5.3), (5.7) R and D, (u), (v), (w), τ₀ ≥ 0 on 178 random bodies in d = 6, 8, 9, 20 with random contact normals: no violation. Smallest slacks in units of r: T₁ 0.17, T₂ 0.010, (5.3) 0.016, (5.7) 0.67 (R), 1.13 (D), (u) 1.7, (v) 0.30, (w) 4.9.
- `t5_slab.py` (sharpness, quadrature): K_r = conv(B(0,r) ∪ cap ∩ {|⟨x,ν⟩| ≤ r}), i = 0. d = 8, R: 1.41101 (r = 0), 1.40988 (0.001), 1.40760 (0.003), 1.39962 (0.01), 1.37658 (0.03); D: 0.77703, 0.77587, 0.77354, 0.76536, 0.74169; the same picture for d = 9, 20. So the quotient tends to E_{d−1}, E′_{d−1} from below, with slope about −1.1 to −1.3 in r.
- `t5_refute.py` (attempts to refute): contact normals (slab, near a slab, random with N ≤ d+1, in 2 or 3 dimensions) and r between 0.005 and 0.1 are prescribed, so i = 0; gradient ascent for |s| over 260 further points; 150 bodies in d = 8 and 117 in d = 9. Largest quotients: d = 8: R 1.3658 (bound 1.4110), diameter 0.7478 (0.7770); d = 9: R 1.3838 (1.4448), diameter 0.7526 (0.7937). The best bodies are slabs or almost slabs with small r; with 260 points the cap in ℝ^{d−1} is only approximated, so the distance to the bound (0.03–0.06) is that of the approximation (compare `t5_slab.py`). **No counterexample.**

## Which entries are closed now (ten pairs, four sizes; exact constants)
With Theorems 3 and 5 the pair **s,i is closed for all four sizes and every d ≥ 3**: width 1, mean width 1/(2γ_d), R: E_{d−1}, diameter: E′_{d−1}.
- **Closed for d ≥ 4, all four sizes:** g,b; g,i; b,i; i,o; s,i.
- **Closed for d ≥ 4, single sizes:** directional width for all ten pairs; mean width for g,o; s,g; s,b, and for b,o if d ≥ 12; R for g,o.
- **Open for d ≥ 4:** g,o: diameter (asymptotics known); b,o: diameter, R, and mean width for 4 ≤ d ≤ 11; s,g: diameter, R; s,b: diameter, R; s,o: diameter, mean width, R.

| d | 3 | 4–11 | ≥ 12 |
|---|---|---|---|
| settled / open (of 40) | 30 / 10 | 29 / 11 | 30 / 10 |

(d = 3: g,o relative to the diameter is known, b,o relative to the mean width is open. For the open entries relative to D and R Theorem 4 says that the trivial bound is not approached in a fixed dimension. For b,o relative to R and D there is a new text with bounds and asymptotics, n121_BO_audit_version.md; it is in another audit and does not give the exact constants, so I count these entries as open.) This agrees with the present STATE.md of the constructor (md5 14b80730…). The numbers in Part 6 of n121_d5_audit_hostile.md for d ≥ 8 (27/13, 28/12) are replaced by this table.

## Is the statement new?
As far as I can see, yes. (Six searches on 30 December 2026, no complete review.)
- *S. Durocher, Ph.D. thesis (UBC 2006).* It studies max_{x∈K}|s−x|/R: Theorem 4.20 (d = 2: 1.1153…, with D. Kirkpatrick), Theorem 4.22 and Conjecture 4.23 (d = 3: at least, conjecturally exactly, (405+51√17)/512). The incentre occurs only in Section 4.7.2 (as a triangle centre, with "eccentricity 2"); the distance between Steiner centre and incentre is not considered. Lemma 3.1 of the present text proves Conjecture 4.23.
- *P. McMullen, Mathematika 31 (1984):* |s−x| ≤ w̄/(2γ_d) for x ∈ K; this is the entry for the mean width, cited in the sheet.
- Work on the Steiner point as a Lipschitz selection or reference point (Przesławski–Yost; Aichholzer–Alt–Rote; Alimov–Tsar'kov 2019) and on deviation measures (Groemer 2004) has other questions.
- Already in the sheet: the lower bounds 1.1153… (d = 3) and 1.2017… (d ≥ 4) for s,i and R. New are the upper bounds, the constants for d ≥ 5 and everything for the diameter.
