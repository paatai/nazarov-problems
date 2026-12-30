Curated by Paata Ivanisvili

# Notes on Section 5 of the paper: renamings with respect to the source, small corrections, checks

Source: HIGHER_1.md, version 3, md5 ece8fbcb26feeb6bd1ee303f00ad5d7a, Theorem A (d = 3): Sections 0.1, 0.4–0.7, 2.0–2.10, 3.1–3.9; second program from HIGHER_1_repair.md, part C. The sharpness (0.2) is not repeated: Lemma `l:cones` in Section 2 of the paper has it.

## 1. Labels

Section `s:d3`. Subsections `s:H1-x` for x = 0.1, 0.4, 2.0–2.10, 3 (introduction of the computer part), 3.1–3.9, 3.11. Lemmas and propositions `l:H1-1` … `l:H1-8` as in the source; Statement (C) is Proposition `l:H1-C`; new names for results that have only a formula number in the source: `l:H1-2.1` (formula for z), `l:H1-2.9`, `l:H1-2.17`; `l:H1-spindle` (h_λ is a support function). Formulas `e:H1-x` for x = 0.1–0.6, 2.0–2.25, 3.1–3.4, `e:H1-N` = (N), `e:H1-I` = (I); without a number in the source: `e:H1-A` (the theorem for d = 3), `e:H1-def`, `e:H1-s2`, `e:H1-EE`, `e:H1-box`, `e:H1-La`, `e:H1-one`, `e:H1-Ee`. Remark `r:H1-0.6` (bodies without interior points).

Used from Section 2: `e:gauss`, `e:supp`, `e:iso`, `e:ury`, `e:coarea`, `e:div`, `l:cones`. The facts of 0.4 are called (F1)–(F3) here (source: (F1)+(F2), (F3), (F4)), the quoted results (Q1)–(Q4) (source: (Q1), (Q3), (Q4), (Q5)).

## 2. Renamings (source → section)

| source | here | reason |
|---|---|---|
| b (paper) | c(∂K), c = c(∂K)_u | b is used for support functions b_ω; said in the first paragraph |
| integral over the sphere with the measure σ | mean E_ϑ over the sphere 𝕊² | σ is the multiplier from 2.6 on |
| unit vectors θ (0.1), v (2.1, 2.4) | ϑ | θ is a parameter, v(y) the area of K_y |
| S^{d−1}, S¹ | 𝕊², 𝕊¹ | S is the surface area |
| ℋ^{d−2} | dl (arc length) | 𝓗(ζ,μ) |
| p₀, p₁, p₀′, p₁′, q_y | **a**₀, **a**₁+u, **a**₀, **a**₁, **a**_y | p is the perimeter, q a function |
| h (2.2) | h_λ | h_K |
| G_ω(t), Ẽ (2.1) | M_ω(t), ẽ | G is the Gaussian vector, 𝖤 a supremum |
| L(y) (2.4) | S_y | L_0, L_s |
| s in 𝖤(q,s), s(y,ω), s_kj, s₂ | B in 𝖤(q,B), B(y,ω), B_kj, B₀ | s(K) is the Steiner point |
| k (Lemma 2), k₁ (Lemma 3) | κ | k(t) is the kernel in 2.1 |
| measure μ in Lemma 2 | 𝔪 | μ = φ(T̂) |
| P₁, P₂ (proof of Prop. 4) | Ψ₁, Ψ₂ | P is the peak of a hat; condition (P) |
| γ, g(a) (2.8) | ψ/6, no name | γ₃, g |
| f = φ(z), g₁, J₀, R (2.8) | m_z, φ₁, j₁, j₂ | f in Lemma 3, J |
| X, Y₁, R₁, R₂, I₂, k(β) (2.9) | 𝒳, 𝒴, ℛ₁, ℛ₂, I₊, 𝔢(β) | X in Lemma 3, k(t) |
| f, D (Lemma 5) | Λ*, Γ | f in Lemma 3, D in 2.6 |
| h(β) = e(β)+qβ, c₁, c₂, u_i (3.2) | e_q(β), β′, β″, U_i | h_K, c_ω, direction u |
| I, J, w (3.3) | 𝓘, 𝓙, w_j | (I), J in 2.2, w(y) |
| R(y), c, r, g, b, 𝓁 (3.4) | Θ(y), x, 1−z₂, δ, V_δ, ℓ_* | R_kj, c_ω, r, g, b_ω |
| C₀, C₁ (3.5) | 𝒞₀, 𝒞₁ | C_λ |

## 3. Corrections and clarifications (no constant and no statement is changed silently)

1. *Statement (C), condition (E2).* The program tests (E2) in ordinary arithmetic without a safety factor. So it proves (E2) only up to rounding. I added to (E2): "where the numbers 15, 21.7 and 3.3 may be changed by at most 10⁻⁹". The source says in 3.6 that this effect is harmless; now the proposition is exactly what the program proves. The exclusion of these boxes (Section `s:H1-2.7`) has much more room (14.3, 20, 3.29).
2. *Continuity of v (F4)(b).* The source uses the Brunn–Minkowski inequality in the plane. I use K_y ⊃ (1−y)K_0+y**a**₁ instead, so this inequality is not needed.
3. *Proposition 8.* `LBI` changes κ₀, κ₁, θ a little in some cases; the statement now says that (H1)–(H4) hold for the changed parameters.
4. *Digits.* n_{i+1} = −0.2750248868… (the source has the rounded value −0.27502489…), n_i = −0.2751129768…, (m/2)(π/6+E₀) = 0.38089…·m (source: 0.38090…). W lies at −0.27508447….
5. *After (H4).* Of θ+ξ ≤ π/6 only θ ≤ π/6 is used (the source could be read as "only this is used of (H3)").
6. *Lemma 6 (c).* I added why |e″| ≤ |e″(β₁)| on [β_*,β₁]: both factors of −e″ increase on [β_*,0].
7. In 2.9 the constant is −0.2279 (decimal), in 3.2 it is the floating point number β₁; said in the text.

No error was found in the proof.

## 4. My checks (30 December 2026)

- All constants of 2.0, 2.8, 2.9, 3.2 again with 40 digits; `d3_constants.py` run: 48 inequalities certified.
- The interval for the threshold √(1−λ²)/λ (special values in 3.5): largest width 2.2·10⁻⁸ in 8·10⁶ tests, and the interval for f(a₂) always contained 0.
- Formulas typed from the LaTeX text: (2.1), S(c−z) ≥ 2π𝒜_λ and Proposition 4 for 1320 random polytopes (8925 random boxes, 1940 of them in case B): no violation. (2.15) by quadrature against `LBI` for 195 boxes of the program: `LBI` is never larger (up to the quadrature error, about 10⁻¹⁰·m₂²). (2.20)–(2.25) for 3000 random concave families: no violation. Closed forms of 3.4 against quadrature: equal.
- The program was run again completely (17 parts, same compiler and library): all numbers of the table agree (743945 boxes, 0 open).
- The second program was run again, too (list of boxes for the whole range in one run: 3242802 start boxes, 729232 boxes with (P), 0 open; then `check_N121_d3_sb_boxes.cpp`): "STATEMENT (C) CONFIRMED", 2560298 boxes left out, 729232 boxes with (P), smallest bound 0.00104·m₂². These are the numbers of HIGHER_1_repair.md.
