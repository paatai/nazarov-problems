Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `riesz-wolff-separated`, problem(s) N041, N045, N056)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N041-*/problem.tex`, `problems/N045-*/problem.tex`, `problems/N056-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/riesz-wolff-separated/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/riesz-wolff-separated/blind_reconstruction_A.md` and code in `targets/riesz-wolff-separated/code_blind_A/`.

## Setting
0 < s < d, d ≥ 1, K(x) = x/|x|^{s+1}. For a finite Borel measure μ on ℝ^d and t > 0, R_{μ,t}f(x) = ∫_{|x−y|>t}K(x−y)f(y)dμ(y); ‖R_μ‖ = sup_t‖R_{μ,t}‖_{L²(μ)→L²(μ)}. The Wolff energy of a set Q is W(μ,Q) = ∫_Q∫_0^∞(μ(Q∩B(x,r))/r^s)²(dr/r)dμ(x).

**Branching structure.** Let 0 < c_1 ≤ 1, n_0 ≥ 2. A compact set E with diam E > 0 has an (n_0,c_1)-branching structure if there is a family of compact subsets ("cells") containing E such that every cell P of positive diameter is the disjoint union of finitely many cells P_1,…,P_n,
n = n(P) ≥ n_0 (its children), with (B1) dist(P_i,P_j) ≥ c_1n^{−1/d}diam P for i ≠ j, (B2) diam P_i ≤ (c_1/2)n^{−1/d}diam P, and the cells are exactly E and its iterated children. The positions of the children are otherwise arbitrary. A finite measure μ on E is A-balanced if
(B3) μ(P_i) ≤ Aμ(P)/n(P) for every child P_i of every cell P of positive diameter. Put D(P) = μ(P)/(diam P)^s.

## Claims
**P1 (main).** For d ≥ 1, 0 < s < d (integer or not), A ≥ 1, 0 < c_1 ≤ 1 there are n_0 and C depending only on d, s, A, c_1 such that: if E has an (n_0,c_1)-branching structure and μ is a finite, non-atomic, A-balanced measure on E with ‖R_μ‖ < ∞, then for every cell P
Σ_{P'⊂P}D(P')²μ(P') ≤ C‖R_μ‖²μ(P) and W(μ,P) ≤ C‖R_μ‖²μ(P), and for every closed cube Q, W(μ,Q) ≤ C‖R_μ‖²μ(3Q).

**P2 (without boundedness).** If μ is as in P1 (without the assumption ‖R_μ‖ < ∞) and μ(B(x,r)) ≤ Λr^s for all x, r, then Σ_PD(P)²μ(P) ≤ C(sup_t‖R_{μ,t}1‖²_{L²(μ)}+Λ²μ(E)).

**P3 (consequences).** Under the hypotheses of P1, ∫_0^∞(μ(B(x,r))/r^s)²dr/r < ∞ and μ(B(x,r)) = o(r^s) for μ-a.e. x; if moreover H^s(supp μ) < ∞, then μ = 0. So R_μ is unbounded for every nonzero such μ on a set with H^s(supp μ) < ∞. There are examples with 0 < H^s(E) < ∞ and zero lower s-density μ-a.e.

**P4 (literature).** For non-integer s ∈ (1,d−1) and sets with zero lower density these statements are not in print. Check this (Mateu–Tolsa; Tolsa's work on Calderón–Zygmund capacities of Cantor sets and corner quasiconformal Cantor sets; Eiderman–Nazarov–Volberg; Reguera–Tolsa; Jaye–Nazarov; Jaye–Nazarov–Volberg;
Jaye–Nazarov–Reguera–Tolsa; Dąbrowski–Tolsa).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P2, P3, P4.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
