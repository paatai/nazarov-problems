Curated by Paata Ivanisvili

# AUDIT — target `sqg-gradient-growth-2` (N165: growth of the gradient for the critical SQG equation; 22 December 2026, PT)

Earlier target on the same problem: `targets/sqg-gradient-growth/AUDIT.md`.

## Files
| file | md5 |
|---|---|
| `constructor_A.md`, audited version (finished 21:45 PT, 21 December) | 3e2bd5af003661a6db2807355549754a |
| `constructor_A.md`, with the section "Errata after the audit" | b8193bfb176a487b47affbe0d52da45a |
| `audit_hostile_A.md` | 8fb14ce742b16a8a510c2d7afe737d3e |
| `blind_statements_A.md` | dafa0487dc99d294d3b5f5187d3d9b8f |
| `blind_reconstruction_A.md` (contains Theorem B⁺ with its proof) | 4081885132ca66df2ba10932818ca40c |
| `audit_hostile_B.md` (audit of Theorem B⁺) | ca925abbd0cd666e831eb7ffdfab44a5 |
| `blind_statements_B.md` | 48de01ee883ae8cb5730b3e0d8e0ac42 |
| `blind_reconstruction_B.md` (reconstruction of Theorem B⁺) | fc4638b7ac8f2e97d6bc4759ebe592d0 |

`code_audit_A/`, `code_audit_B/`, `code_blind_A/` are evidence only.

## Claims
G(M) = sup{sup_t‖∇θ(t)‖_∞/‖∇θ₀‖_∞ : ‖θ₀‖_∞ ≤ M} for the critical SQG equation, on 𝕋² (smooth periodic data) and on ℝ² (Schwartz data).
- **Theorem A (known):** G(M) ≤ Ce^{CM} on both domains.
- **Theorem B (constructor):** G(M) ≥ c(log M)^a on both domains, a > 0 absolute and very small.
- **Theorem B⁺ (found by the blind reader A):** G_𝕋(M), G_ℝ(M) ≥ c(M/log M)^{1/2} for M ≥ M₀. It contains Theorem B. **This is the recorded result.**

## Verdict (22 December 2026, 00:49 PT): VERIFIED (partial result for N165)
Theorems A and B
- **Hostile audit A** (21:59–23:19 PT, 21 December): Theorem A VALID, known; Theorem B VALID WITH FIXES (credit and two sentences, no mathematical gap).
- **Blind reconstruction A, level 1** (21:58–22:44 PT, 21 December): Theorems A and B VALID, own proofs; Theorem B in the stronger form B⁺.

Theorem B⁺
- **Hostile audit B** (23:28–23:49 PT, 21 December): VALID on 𝕋² and on ℝ², every step checked; no fix required. The auditor's own two weaker lower bounds (c log M, and cM^{c₀} with a small c₀; appendices of audit A) are contained in it.
- **Blind reconstruction B, level 1** (statement only, `blind_statements_B.md` of 23:28 PT, 21 December; verdict 00:21 PT, complete proofs 00:31 PT, final version 00:47 PT, 22 December): VALID on 𝕋² and on ℝ², with a complete proof by another route. Datum M·m(x₁) sin x₁ sin x₂ in the class of functions that are odd in x₁ and in x₂ and symmetric about (π/2, π/2); a typical particle keeps its streamline of the vortex sin x₁ sin x₂, whose angular velocity is monotone in the level; the image of the slit {x₁ = π/2} is trapped between the windings of a neighbouring curve (winding numbers). The bound ‖ΛΘ‖_∞ ≤ CK log M comes from an H⁴ estimate instead of a mollification. The plane: a weighted L² estimate after a Galilean shift, instead of a family of periodic solutions with varying amplitude. Own literature search with the same result on novelty and credit (mechanism of the inviscid equation: Drivas–Elgindi–Jeong).
- **Recorder's reading** (same agent as hostile audit B): blind reconstruction B read completely, no gap. So the statement has two independent proofs. The proof on the sheet is the one of blind reader A, which hostile audit B checked line by line; the second proof is mentioned there in a remark.

## Fixes
F1–F5 of `audit_hostile_A.md`: listed in "Errata after the audit" of `constructor_A.md` and used on the sheet.

## Known and new
Known: the upper bound (C. Miao, L. Xue, J. Differential Equations 252 (2012), Theorem 1.1 with α = 1, on ℝ²; M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, Anal. PDE 7 (2014), Section 3 with m(r) = c/r, on 𝕋², not stated there); G → ∞ without a rate (from the estimates of D. Guo, X. Luo, IMRN 2026, rnag108; from I.-J. Jeong, J. Kim, Anal. PDE 17 (2024), Remark 4.3, by a limiting argument; neither paper states it); G_𝕋 → ∞ without a rate also from the finite-time singularity for the inviscid equation (L. Silvestre, December 2026, unrefereed, see N169); the winding mechanism for the inviscid equation (T. Drivas, T. Elgindi, I.-J. Jeong, Invent. Math. 238 (2024), and the correction in arXiv:2305.09582v3, Theorems A.8, A.9; Section A.3.4 there for the flow sin x₁ sin x₂), which goes back to N. Nadirashvili (1991) for the Euler equations.
New as far as we can tell: the lower bound c(M/log M)^{1/2} on both domains; the proof with dissipation; the comparison G_𝕋(M) ≤ G_ℝ(2M).

## Superseded
The text on N165 of 00:16 PT, 22 December (G_𝕋(M) → ∞ by two routes through the inviscid equation) is contained in Theorem B⁺; one short paragraph on it stays on the sheet, because the sheet N169 refers to it.

## Outdated statements in the earlier paper (not changed)
`paper/sqg-gradient-growth/main.tex`, version 1.1: line 180 (it says that the theorem of Guo and Luo "gives no information on G"; not correct, see F1); lines 46, 153, 185 (no explicit lower bound, conditional growth, the plane not covered); Problems "An explicit rate" (606), "The plane" (612) and the first question of "Upper bounds" (621) are answered; Miao–Xue and Dabkowski–Kiselev–Silvestre–Vicol are not cited.

## Open
The true growth of G(M); whether G is bounded by a power of M; whether the exponent 1/2 can be improved.

Recorded on the sheet N165 (partial) at 00:49 PT, 22 December 2026.
