Curated by Paata Ivanisvili

# STATUS — paper/barker-larman-counterexample

**Status: draft 1, before the paper audits; the results are under check** (21 December 2026, 23:26 PT).

- Title: "Planar convex bodies are not determined by the lengths of their chords tangent to a disc". 20 pages, `amsart`.
- Target: `targets/barker-larman-planar-2` (problem N116; Problem 5 in Section 7 of Alfonseca–Nazarov–Ryabogin–Yaskin, *Analysis and geometry near the unit ball*, 2023; the question is due to Barker and Larman, 2001).
- Files and md5 sums:

| File | md5 |
|---|---|
| `main.tex` (912 lines) | b867804e741a0917d3acab4f5276bcb9 |
| `main.pdf` (20 pages) | 91f07e2cadec2770d58e143e7355748f |
| source: `targets/barker-larman-planar-2/constructor_A.md` | b2d8467c4b6ea5c035b554d7821a1a6d |
| source: `targets/barker-larman-planar-2/constructor_A2.md` | 6ad562e085db7346d10df98df710efd4 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- No computation is used in the proofs, so there is no folder `code/`.

## Results

| Paper | Statement | Report |
|---|---|---|
| Theorem 1 | For every k and ε there is K = −K with C^∞ boundary of positive curvature, ‖ρ_K − √2‖_{C^k} < ε, ℓ_K = ℓ_{Rot K}, Rot K ≠ K | Theorem 1 |
| Theorem 2 | Exact reduction to an invariant graph of the twist map F_f | Theorem 2 |
| Proposition 3.1 | Both separatrix loops are closed by one C^∞ function f | Proposition 3 |
| Remark 11.1 | The same near the discs of radius sec(πp/N), N ≥ 4 even, p coprime to N; hence in every C^k-neighbourhood of every disc of radius r₀ ≥ 1 | **not in the report** (Section 11 of the report lists these discs as open) |

## Deviations from the report

1. **Remark 11.1 goes beyond the report and has not been checked by anybody else.** All proofs in Sections 2–10 are written for β = πp/N, period ϖ = 2π/N, N ≥ 4 even, p coprime to N; the report is the case N = 4, p = 1 (β = π/4, tan β = 1, ϖ = π/2). What changes: the reduction (Lemma 2.2: ℓ(u+2β) − ℓ(u) = D[R](u) − D[R](u−2β) for R of period 2ϖ), the normalization Γ₊(t) = 2cos²β·(tan(t/2+β) − tan β) with Γ₊''(0) = tan β, φ₀(y) = (4δ²/N)·sin Ny, and the pendulum in Section 9 (𝔰(y) = (4/N)·sin(Ny/2), τ = −½·log tan(Ny/4)). Everything else is the same text. Constants may depend on the disc.
   Numerical sanity checks for this extension (not in the paper): the identity of Lemma 2.2 for (N,p) = (4,1), (6,1), (8,1), (8,3), (10,3), (12,5) with errors about 10⁻¹⁵; the conventions (types of the curves, both ends of a separatrix, smooth gluing, limit ⅔·tan β of the drift) for (6,1) and (8,3) with 50 digits; one correction step for (6,1), which reduces an artificial deviation by the factor 1.1·10⁻³ at ζ = 0.01.
   If the paper auditors confirm the remark, it can be promoted to a theorem.
2. Notation: ς → σ, K_± → Γ_±, k_± → γ_±, A_± → Φ_±, 𝔽 → 𝓕, N (map of the leaving curve) → M̃, exponent p → a, a₁(x) → α(x), θ(x) → ϑ(x), scaled momentum P → Q, the order N in δ^N → A.
3. The remark after Lemma 7 of the report says that a stage loses four derivatives. The factor Δ⁻⁴ comes from two derivatives (each one costs Δ⁻² in these norms); the paper says two.
4. The report calls both separatrices of the unperturbed map "split". The paper only says that one cannot expect them to coincide, and that the gap is smaller than every power of δ; more is not needed.
5. Proposition 8.1 states explicitly that the functions φ₁, b, r̂ do not depend on e₀ (used in Section 10.4), and its proof says why a position determines the point of the arriving curve (same argument as in Step 6 of the proof of Proposition 7.1).
6. Added credit: Berger–Turaev, Adv. Math. 349 (2019), Section 5 (two broken heteroclinic links restored at the same time by one vertical shear, when separate strips are available); Benettin–Giorgilli 1994 for the nearly invariant function; Fontich–Simó 1990 for exponentially small splitting.

## Points that a referee should check first

1. Proposition 7.1, Step 5: the shift of the index in (7.9), the cancellation of α in (7.11), and that E(x+1) − E(x) is quadratic without a constant (part (ii) of the window condition, i.e. exactness).
2. Proposition 7.1, Steps 2–3: a compactly supported b leaves the outgoing curve unchanged further out, and V₁ in (7.4) has compact support.
3. (7.1) and the recursion in the proof of Proposition 8.1: no hidden negative power of κ in the linear term.
4. Section 10.2: which side of the fixed point belongs to which type of curve ((3.10), (10.2), (10.3)).
5. Lemma 9.2, Steps 3–5, and the constant in Lemma 9.2(d).
6. The smooth gluing of R at u = 0 and u = ϖ (Section 10.3), which rests on w⁰₋(y) = −w⁰₊(−y).
7. Remark 11.1 (new): the parameters N, p in Lemma 2.2, (3.1)–(3.6), Lemma 4.1 and Section 9.

## References

All bibliographic data were checked with Crossref, arXiv or the problem sheet N116. [Iv1] is the companion paper `paper/barker-larman-planar`. [Had26b] and [Che26] are unrefereed.
