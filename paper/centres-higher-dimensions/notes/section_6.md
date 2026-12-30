Curated by Paata Ivanisvili

# Notes on Section 6 of the paper: renamings with respect to the source, small corrections, checks

Source: targets/centres-table-complete/HIGHER_2.md, md5 e144cb0bacad8f89b16e67189dcc2f27, Sections 0 (facts), 1, 2. Every step was derived again. No statement and no constant of the source was changed.

## 1. Structure and labels
| Source | Label | Content |
|---|---|---|
| 0.1, 0.3, 0.4 | s:H2-0 | conventions, M(K), facts on the surface area (e:H2-F3, e:H2-F4) |
| 1, Lemmas 1.1, 1.2 | s:H2-1 | l:H2-1.1 contact points, l:H2-1.2 averaging |
| 1.3, Lemmas 1.3–1.7 | s:H2-1.3 | l:H2-1.3 … l:H2-1.7; formulas (1.1), (1.2), (1.3) = e:H2-1.1, e:H2-1.2, e:H2-1.3 |
| 2.1 … 2.9 | s:H2-2.1 … s:H2-2.9 | formulas (2.1) … (2.15) = e:H2-2.1 … e:H2-2.15 |

The statements in italics of 2.2, 2.3, 2.4, 2.6 are lemmas now: l:H2-2.2, l:H2-2.3, l:H2-2.4, l:H2-2.6. The paragraph "Where d ≥ 12 is used" is the remark l:H2-2.7a. New numbered formulas: e:H2-2.1a (W ≥ 2−β−ε) and e:H2-2.5a (q ≥ 1−s_0/W). (F2) and (F6) of the source are e:SBM and e:Smon of Section s:pre; (F1) is not used here.

## 2. Renamings (source → paper)
- *Everywhere:* H^m → 𝓗^m. The point b of the paper is written c(∂K), short c, as in the source, because b is a real number in Lemma 1.3 and b̄(y) is half of a mean width.
- *0.3:* A_0, A_1 → not needed (reference to Section s:pre); r(L) → ϱ(L), so that ϱ(y) = ϱ(K_y) in 2.5.
- *Lemma 1.1, proof:* T → X (T is the height of the largest section), shift s → t.
- *Lemma 1.3, proof:* 𝒲 → 𝓛; α, β in (1.1) → s, t (β = 1−a and α ∈ u^⊥ in Section 2); ϱ → Π; the sum s → a_+.
- *Lemma 1.4, proof:* primitive A(θ) → Φ(θ); ψ → θ′; o(χ) → Λ(χ) (o is the circumcentre); q → x.
- *Lemma 1.5, proof:* I(k), D(k) → I_+(k), I_−(k) (D is the gain in 2.4).
- *Lemma 1.6, proof:* K′ → K̂. *Lemma 1.7:* ω → φ, f → e.
- *2.1:* v(y), p(y) → V(y), P(y) (v is a unit vector, p_j are points). The letter h = max x_u is not used; W = a+max x_u.
- *2.2:* δ, B → δ_1, δ_2; ω → φ. *2.3:* k → κ (k = cos(χ/2) in Lemma 1.4).
- *2.4:* f → q; N(y) → F(y); g → ζ; m = M−1+β → μ (m is a dimension); s in convex combinations → t.
- *2.6:* height z → y; q (Borel function) → ψ; ω = ν′/|ν′| → ν̂; q_z → z_y.
- *2.7:* variable x of ξ → t. *2.8, 2.9:* integration variable s → t.

## 3. Doubtful places and small corrections (nothing affects a proof)
1. Before (2.9) the source says "by (2.3) and β ≤ m". Only β ≥ 0 is needed there. Changed.
2. End of 2.7, "for d ≤ 10 even the condition k > e_0 fails": this is right for 8 ≤ d ≤ 10. For d ≤ 7 already A_d < 0, so (2.6) gives nothing. The remark l:H2-2.7a says this now.
3. Lemma 1.5: I_+(0.55) = −0.55975 exactly, so −0.5598 is a rounding away from zero. The smallest sum in the table is 0.02012 (fifth interval).
4. Added for the reader: κ = 128/63 for d = 12 and κ = 693π/1024 for d = 13; reasons why K_y has relative interior points; Blaschke's theorem for the semicontinuity of ϱ; the idea of Lemmas 1.3–1.6.
5. Credits (audit 3, issue 5) are in the text. Theorem 1.4 of Böröczky–Hug was compared with arXiv:1909.00782: part (i) is Linhart's inequality with the case of equality, part (ii) is a stability version with constants that depend on the dimension and are not specified.
6. Overlap: s:H2-2.8 repeats part of Lemma l:cones of Section s:pre. I kept it, because the explicit smallest ball is used in s:H2-2.9. It can be shortened to a reference.
7. The remark l:H2-2.7a says that the cases 4 ≤ d ≤ 11 are open, and refers to s:open.

## 5. Checks (programs not kept)
- Lemma 1.3 and (1.1): 6·10⁵ random cases. Lemma 1.4: quadrature against the closed form, error < 10⁻³⁰. Lemma 1.5: table with intervals; the minimum of (J−1)/sin²χ is 0.1884.
- (1.3), Lemma 1.7, (2.3), (2.4), (2.5), D ≥ 0, (2.7), (2.8), (2.12), (2.13): 4000 random polytopes in ℝ³ (exact formulas), arbitrary direction u, oblique axes. (2.4), (2.5), (2.8), (2.12): bodies of revolution in ℝ¹². No violation.
- Numbers of 2.7 with intervals for d = 12, 13; bracket > d/n, ϑ > 1 and all monotonicities directly for 12 ≤ d < 600. Cones of 2.8 and 2.9 numerically.
