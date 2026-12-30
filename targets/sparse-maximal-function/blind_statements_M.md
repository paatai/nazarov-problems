Curated by Paata Ivanisvili

# N028: a maximal function and one bilinear singular integral on the line. Statements for a blind reconstruction (level 1)

These statements belong to the sheet `problems/N028-*` (third point of its list "What remains open", case n = 1). **Do not open:** this sheet; in the exchange folder `targets/sparse-maximal-function/`, `targets/sparse-information-loss-5/`, `targets/sparse-information-loss-5B/`, and every file whose name begins with `n028_` except this one; in the repository `catalog/recheck/sweep_2026_12_29_older/`, `targets/sparse-*`, and the papers of this project on sparse operators.

**Notation.** All functions are measurable functions on ℝ. For a bounded interval Q of positive length let |Q| be its length and ⟨f⟩_Q = |Q|^{−1}∫_Q f. "p.v." is the principal value.

**The operators.** For functions f, h on ℝ and i = 1, 2 let
R^{(i)}[f,h](x) = p.v.∬ (x−y_i) |(x−y₁,x−y₂)|^{−3} f(y₁)h(y₂) dy₁dy₂, |(a,b)| = (a²+b²)^{1/2}
(the two bilinear Riesz transforms on the line), and let (R^{(i)})^{∗2} be the adjoint in the second function: ∫R^{(i)}[f,h]g dx = ∫(R^{(i)})^{∗2}[f,g]h dz. So, with s = (x−u,x−z),
(R^{(1)})^{∗2}[f,g](z) = p.v.∬ (x−u)|s|^{−3} f(u)g(x) dudx, (R^{(2)})^{∗2}[f,g](z) = p.v.∬ (x−z)|s|^{−3} f(u)g(x) dudx.
Put D[f,g] = (2π)^{−1}{(R^{(1)})^{∗2}[f,g]−(R^{(2)})^{∗2}[f,g]}, that is,
D[f,g](z) = (1/2π) p.v.∬ f(u)g(x) (z−u) ((x−u)²+(x−z)²)^{−3/2} dudx,
where the principal value is the limit for δ → 0 of the integrals over (x−u)²+(x−z)² > δ².
*Known:* D is bounded from L²(ℝ)×L²(ℝ) to L¹(ℝ). For f, g ∈ L²(ℝ), D[f,g] ∈ L¹(ℝ) is the extension by continuity from smooth functions with bounded support; the principal value exists and is equal to it at almost every z. (As a bilinear Fourier multiplier D has, for f at the frequency ξ and g at the frequency η, with ζ = ξ+η, the symbol −i(ζ+ξ)(ξ²+ζ²)^{−1/2}.)

**Theorem 1.** There is an absolute constant C such that for all f, g ∈ L²(ℝ) with f ≥ 0 and g ≥ 0
∫_ℝ sup_{Q∋x} ⟨f⟩_Q⟨g⟩_Q dx ≤ C ∫_ℝ |D[f,g](x)| dx,
where Q runs through all bounded intervals that contain x.

**Consequence.** For all f, g ≥ 0 in L²(ℝ): ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_{L¹(ℝ)} ≤ C Σ_{i=1,2} ‖(R^{(i)})^{∗2}[f,g]‖_{L¹(ℝ)}, C absolute.

**Corollary 2.** Let 1 < p < ∞, and let σ, w ≥ 0 be locally integrable on ℝ. Let 𝒮 be a family of dyadic intervals and Λ ≥ 1 a number with
Σ_{Q′∈𝒮, Q′⊂Q} |Q′| ≤ Λ|Q| for every Q ∈ 𝒮.
Then the norm of the bilinear map (φ,h) ↦ Σ_{Q∈𝒮} ⟨φσ⟩_Q⟨h⟩_Q 1_Q from L^p(σ)×L^∞ to L^p(w) is at most CΛ times the norm of the bilinear map (φ,h) ↦ R^{(1)}[φσ,h]−R^{(2)}[φσ,h] between the same spaces. Here C is absolute (it does not depend on p, σ, w, 𝒮), and both norms are suprema over bounded functions φ, h with bounded support. (If the second norm is infinite, nothing is claimed.)

**Not claimed:** any value of C; anything about the analogous inequality in ℝⁿ, n ≥ 2, which is open.

**What may be used.** Published theorems, if they are cited with their exact statements, for example: boundedness of bilinear Fourier multipliers and of multilinear Calderón–Zygmund operators and their maximal truncations (Coifman–Meyer; Grafakos–Torres), the theory of H¹, BMO and square functions on the line, and the fact that a Λ-Carleson family of dyadic intervals is Λ^{−1}-sparse (Lerner–Nazarov, *Intuitive dyadic calculus: the basics*). Not allowed: a text that contains Theorem 1 or the Consequence.

**Task.** Decide whether Theorem 1, the Consequence and Corollary 2 are true, and prove or refute them independently. Theorem 1 is the main point; the other two may be derived from it, also if you could not prove it (then say so). If only a part can be proved (for example the Consequence with the sum of the two norms, or a bound for ∫fg, or a class of functions f, g), say exactly which one.
