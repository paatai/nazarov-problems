Curated by Paata Ivanisvili

# STATUS — paper/barker-larman-counterexample

**Status: draft 2, before the paper audits** (22 December 2026, 00:21 PT). Both hostile audits of the source report are included; the blind reconstruction of the source report was not available yet.

- Title: "Planar convex bodies are not determined by the lengths of their chords tangent to a disc". 20 pages, `amsart`.
- Target: `targets/barker-larman-planar-2` (problem N116; Problem 5 in Section 7 of Alfonseca–Nazarov–Ryabogin–Yaskin, *Analysis and geometry near the unit ball*, 2023; the question is Conjecture 2 of Barker and Larman, 2001).
- Files and md5 sums:

| File | md5 |
|---|---|
| `main.tex` (914 lines), draft 2 | cb33d1031f1ee5b1569c01d0ace60dc4 |
| `main.pdf` (20 pages), draft 2 | 40058b7e8ad30b28f9774a31d67ce3ca |
| `main.tex`, draft 1b (00:13 PT) | f644281a37d61300ba9492a4c1dc4cc7 |
| `main.tex`, draft 1 (21 December, 23:26 PT) | b867804e741a0917d3acab4f5276bcb9 |
| source: `targets/barker-larman-planar-2/constructor_A.md` | b2d8467c4b6ea5c035b554d7821a1a6d |
| source: `targets/barker-larman-planar-2/constructor_A2.md` | 6ad562e085db7346d10df98df710efd4 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- No computation is used in the proofs, so there is no folder `code/`.

## Checks of the source report, and what they changed in the paper

| Check | Verdict | Demanded or suggested | In the paper |
|---|---|---|---|
| `audit_hostile_A.md` | every claim VALID; fixes 1–5, all minor | Fix 1: misprint "Re(1/z)" in the proof of (G7) | correct in the proof of Lemma 5.2 |
| | | Fix 2: cite Conjecture 2 and Lemma 2 of [BL01]; the theorem disproves Conjecture 2 for n = 2 | abstract, Sections 1.1, 1.2, 1.3 |
| | | Fix 3: "f is not analytic at P" is inaccurate; f is not analytic at the places of the cut-offs, which accumulate at P | Section 1.5 |
| | | Fix 4: say that Theorem 1 concerns bodies near √2B | stated so; other discs only in Remark 11.1 |
| | | Fix 5: concerns the numerical section of the report | not in the paper |
| | | Optional (a) functions on ℝ extended by 0; (b) stable-manifold argument for the smoothness of R; (c) Γ₊''(0) ≠ 0 is used only for the drift | Section 7, Step 1; end of Section 10.3; Remark 11.1 |
| `audit_hostile_B.md` (interim save 3, all sections present) | every claim VALID, "No mathematical fix is required" | E1: a stage loses two derivatives, not four | Section 1.4 |
| | | E2: pairs near the unit disc itself are open according to the report | answered by Remark 11.1, see below |
| | | Optional: stable-manifold argument; c_E is a normalization | end of Section 10.3; Section 7, Step 1 |
| `blind_reconstruction_A.md` | not present when this file was written | – | – |

## Results

| Paper | Statement | Report | Checked by |
|---|---|---|---|
| Theorem 1 | For every k and ε there is K = −K with C^∞ boundary of positive curvature, ‖ρ_K − √2‖_{C^k} < ε, ℓ_K = ℓ_{Rot K}, Rot K ≠ K | Theorem 1 | hostile audits A and B |
| Theorem 2 | Exact reduction to an invariant graph of the twist map F_f | Theorem 2 | hostile audits A and B |
| Proposition 3.1 | Both separatrix loops are closed by one C^∞ function f | Proposition 3 | hostile audits A and B |
| Remark 11.1 | The same near the discs of radius sec(πp/N), N ≥ 4 even, p coprime to N; hence in every C^k-neighbourhood of every disc of radius r₀ ≥ 1, also of the unit disc | not in the report | **found and proved independently in `audit_hostile_A.md`, Section 8 (Theorem E and Corollary)**; not covered by audit B |

**Remark 11.1.** It has a complete proof in the paper, because Sections 2–10 are written for β = πp/N, period ϖ = 2π/N, N ≥ 4 even, p coprime to N (the report is the case N = 4, p = 1). The author of audit A found the same statement without knowing the paper, with a different argument for the reduction (scaling to period π/2, only the kinetic function changes); this argument is now also indicated in the remark. It is marked here because it goes beyond the report and beyond audit B. If the paper auditors confirm it, it can be promoted to a theorem and mentioned in the abstract. Suggested statement: "Let N ≥ 4 be even, p coprime to N, 1 ≤ p < N/2. For every k ≥ 2 and ε > 0 there is a convex body K, invariant under the rotation by 4π/N, with C^∞ boundary of positive curvature and ‖ρ_K − sec(πp/N)‖_{C^k} < ε, such that K and its rotation by 2π/N are different and have equal chords on every tangent line of the unit circle. Consequently every C^k-neighbourhood of every disc rB, r ≥ 1, contains two different centrally symmetric bodies with equal tangent chords."

Numerical evidence for the remark (not in the paper, not used): the identity of Lemma 2.2 for (N,p) = (4,1), (6,1), (8,1), (8,3), (10,3), (12,5) with errors about 10⁻¹⁵; the conventions (types of the curves, both ends of a separatrix, smooth gluing, limit ⅔·tan β of the drift) for (6,1) and (8,3) with 50 digits; one correction step for (6,1) and (8,3), with an error factor proportional to tan β·ζ; four consecutive corrections of the true separatrix for (6,1), δ = 0.15: 7.6·10⁻¹³, 4.8·10⁻¹⁴, 8.7·10⁻¹⁶, 1.1·10⁻¹⁷, 5.8·10⁻²⁰. Audit A has its own tests for eight discs.

## Other deviations from the report

1. The parameters N, p, β, ϖ are carried through all proofs (see above). What changes compared with the report: the reduction (Lemma 2.2: ℓ(u+2β) − ℓ(u) = D[R](u) − D[R](u−2β) for R of period 2ϖ), the normalization Γ₊(t) = 2cos²β·(tan(t/2+β) − tan β), φ₀(y) = (4δ²/N)·sin Ny, and the pendulum in Section 9 (𝔰(y) = (4/N)·sin(Ny/2), τ = −½·log tan(Ny/4)). Constants may depend on the disc.
2. Notation: ς → σ, K_± → Γ_±, k_± → γ_±, A_± → Φ_±, 𝔽 → 𝓕, N (map of the leaving curve) → M̃, exponent p → a, a₁(x) → α(x), θ(x) → ϑ(x), scaled momentum P → Q, the order N in δ^N → A.
3. The report calls both separatrices of the unperturbed map "split". The paper only says that one cannot expect them to coincide, and that the gap is smaller than every power of δ; more is not needed.
4. Proposition 8.1 states explicitly that the functions φ₁, b, r̂ do not depend on e₀ (used in Section 10.4), and its proof says why a position determines the point of the arriving curve (same argument as in Step 6 of the proof of Proposition 7.1).
5. Added credit: the chord map and its area preservation (Barker–Larman, who attribute the method to C. A. Rogers); Berger–Turaev, Adv. Math. 349 (2019), Section 5 (two broken heteroclinic links restored at the same time by one vertical shear, when a separate strip is available); Benettin–Giorgilli 1994 for the nearly invariant function; Fontich–Simó 1990 for exponentially small splitting.

## Points that a referee should check first

1. Proposition 7.1, Step 5: the shift of the index in (7.9), the cancellation of α in (7.11), and that E(x+1) − E(x) is quadratic without a constant (part (ii) of the window condition, i.e. exactness).
2. Proposition 7.1, Steps 2–3: a compactly supported b leaves the outgoing curve unchanged further out, and V₁ in (7.4) has compact support.
3. (7.1) and the recursion in the proof of Proposition 8.1: no hidden negative power of κ in the linear term.
4. Section 10.2: which side of the fixed point belongs to which type of curve ((3.10), (10.2), (10.3)).
5. Lemma 9.2, Steps 3–5, and the constant in Lemma 9.2(d).
6. The smooth gluing of R at u = 0 and u = ϖ (Section 10.3; two arguments are given).
7. Remark 11.1: the parameters N, p in Lemma 2.2, (3.1)–(3.6), Lemma 4.1 and Section 9.

## References

All bibliographic data were checked with Crossref, arXiv or the problem sheet N116. The content of [BL01] is quoted from the publisher's abstract ("We conjecture that K is determined uniquely by f_{K,L}") and from the two audits that read the full text (`paper/barker-larman-planar/AUDIT_paper_2.md`, Section B.2, and `audit_hostile_A.md`, Section 5). [Iv1] is the companion paper `paper/barker-larman-planar`. [Had26b] and [Che26] are unrefereed.
