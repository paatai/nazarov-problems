Curated by Paata Ivanisvili

# Check of VARIANCE.md, Section 2 (reader A, 30 December 2026)

**Verdict: correct.** For every n and every even, isotropic, log-concave law: E|T′ − Id|² ≤ .34 n, so Var|Y|² ≤ 5.36 n and |cum₄(Y)|² ≤ 24.48 n. The two numbers may replace 5.568 and 28.223 in the certificates. I found no error, only the small remarks below. (Written without reading reader B's check of the same text.)

They rest on the same inputs as the old numbers: Letwin's theorem (only for 24.48), the H⁻¹ inequality of Barthe and Klartag (6.6), regularity of the Brenier map for good laws, and Lemma 6.1.

## Line by line
| step | how | result |
|---|---|---|
| 2.1 (a), (b) β = (N+1)⁻¹τ, T′ = βτ is a Stein kernel, E βτ = Id | derived degree by degree | right; no change of position is needed, because E τ = Id is never used |
| 2.1 (c) 0 ≤ E τ = E β ≤ Id | orthogonality of the Hermite degrees | right |
| (1) moments of π | tr(βτ)ᵀ(βτ) = tr τ²β² | right |
| 2.2 (d) E\|D H(τ)\|² ≤ E tr G(τ) | proof of Lemma 6.1 derived again (Monge–Ampère, integration by parts, cyclic sum, rearrangement, Cauchy–Schwarz) for w = p₁x + p₂x² | right for p₁, p₂ of one sign |
| (e), (f), (g) | derived; (f) needs only Ψ[a,b]² ≤ Φ[a,b] | right |
| (h) both bounds of \|E F\|² | derived; the second one uses E τ ≤ Id | right; X need not be symmetric |
| 2.3 P₁, P₂, P₃ | every trace expanded: only tr g(τ)h(β) occurs, no trace with alternating factors | right |
| 2.4 splitting of Q with Q₁₂ ≥ 0 | derived, including Q₁₁ = 0 | right |
| 2.4 certificate | own program, see below | accepted |
| 2.5 consequences | 6.6 (b), (c) and 6.5 (b) with the kernel βτ | right |

## Own programs (`code_A/variance/`)
- `check_J_A.py cert_J.json`: exact rational arithmetic, written from the text only. It compares the two sides of the identity at 7 × 7 rational points (the degree in each variable is at most 4, so 5 × 5 points suffice), with P₁, P₂, P₃ computed from their definitions. Positivity of the seven matrices by exact leading minors. Result: accepted, .2 s. Three altered certificates (one entry changed by 10⁻⁹, target 1.33, sign of a) are refused.
- `test_var_A.py` (floating point): the trace formulas for 300 pairs of non-commuting matrices (error 7·10⁻¹⁴); the cyclic inequality behind (d) for 20,000 random triples (no violation); planar laws exp(−|y|^p) with matrix-valued τ and β: all three forms are ≥ 0 for 4,000 random parameters each, up to the grid error (10⁻⁶, visible only for the Gaussian law, where equality holds). J = .169 (p = 1), .020 (1.5), 0 (2), .052 (4), .118 (8), .170 (40).

## Remarks (no consequence)
1. In 2.4 only δ ≥ 0 is needed; a and b may have any sign (they are negative in the file).
2. In 2.3 it should be said that p₁p₂ ≥ 0 includes both signs, because H → −H changes nothing.
3. Letwin's 8 in the block (5.2) stays, as the text says.
