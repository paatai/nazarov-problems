Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `natural-upper-tail-kostlan`, problem N095)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`;
- these verified reports, which you may quote by statement number after checking the hypotheses: `targets/kostlan-upper-tail/constructor_A.md` (version 2), `targets/kostlan-lower-tail/constructor_A.md`,
  `targets/nodal-concentration-bf/constructor_B.md`, `targets/rm-upper-tail/constructor_A.md`;
- the literature (Nazarov–Sodin 2009, 2016, 2020; Adler–Taylor; Azaïs–Wschebor; Milnor 1964; Kergin and Hermite interpolation in several variables; anything else in print). Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/natural-upper-tail-kostlan/` (constructor report, code, audits, `AUDIT.md`);
- `targets/NATURAL_SPEED_BRIEF.md` and all files in `targets/natural-upper-tail-bf/`, `targets/natural-upper-tail-bandlimited/`, `targets/natural-upper-tail-tube/`;
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/natural-upper-tail-kostlan/blind_reconstruction_A.md` and code in `targets/natural-upper-tail-kostlan/code_blind_A/`.

## Setting
Kostlan's ensemble on 𝕊^m, m ≥ 2: f_n is the centred Gaussian homogeneous polynomial of degree n in m+1 variables with 𝔼f_n(x)f_n(y) = (x·y)^n. N(f_n) is the number of connected components of {x ∈ 𝕊^m : f_n(x) = 0},
ν is the Nazarov–Sodin constant of the Bargmann–Fock field on ℝ^m, V_n = vol(𝕊^m)n^{m/2}; so 𝔼N(f_n) = (ν+o(1))V_n. δ(x,y) = arccos|x·y| is the projective angle. For c ∈ 𝕊^m and a linear isometry O: ℝ^m → c^⊥ the chart
polynomial is P_{c,O}(u) = f_n(c + Ou/√n), and N(P; E) is the number of components of {u ∈ ℝ^m : P(u) = 0} contained in E. The ball of radius r in the chart is 𝔅_r(c) = {x : √n tan δ(x,c) ≤ r}.
Peaks: for every component of the complement of the zero set in projective space choose one maximum point of |f_n| on its closure; Y is the set of these points. ℙ* is outer probability.

## Claims
**P1 (main, m = 2: the natural speed).** For m = 2 and every ε > 0 there are c > 0 and C < ∞ with ℙ{N(f_n) > (ν+ε)4πn} ≤ Ce^{−cn} for all n ≥ 1.

**P2 (every m ≥ 2, speed n).** For every m ≥ 2 and ε > 0 there are c > 0 and C < ∞ with ℙ{N(f_n) > (ν+ε)V_n} ≤ Ce^{−cn} for all n ≥ 1.

**P3 (joint exponential tails, m = 2).** Let m = 2 and R ≥ 1. There are C < ∞ and c > 0 depending only on R such that for all n ≥ 1, every finite family of charts (c_a, O_a) with pairwise projective angles at least 2/√n, all
compact convex E_a ⊂ {|u| ≤ R} and all integers κ_a ≥ 1: ℙ{N(P_{c_a,O_a}; E_a) ≥ κ_a for all a} ≤ Π_a Ce^{−cκ_a}. For m ≥ 3 the same holds with the right side C^{|𝒮|}exp(−c(Σ_aκ_a)^{2/m}).

**P4 (core estimate, every m ≥ 2).** Let R, A ≥ 1 and η > 0. There are M ∈ ℕ, c > 0, C < ∞ depending only on (m, R, A, η) such that for all n ≥ 1 and every finite family (c_j) in 𝕊^m with at most A of the c_j within projective angle
R/√n of any point: ℙ*{Σ_j(#(Y ∩ 𝔅_R(c_j)) − M)_+ ≥ ηn^{m/2}} ≤ Ce^{−cn}.

**P5 (every level).** For every m ≥ 2, t ∈ ℝ and ε > 0 the number N_t(f_n) of components of {f_n = t} satisfies ℙ{N_t(f_n) > (ν_t+ε)V_n} ≤ Ce^{−cn}, where ν_t is the density of components of {F = t} for the Bargmann–Fock field F.

**P6 (optimality for m = 2).** For m ≥ 2 and every Λ < ∞ there are C, n_0 with ℙ{N(f_n) ≥ ΛV_n} ≥ e^{−Cn^{m/2}} for n ≥ n_0. So for m = 2 the speed n in P1 is optimal.

**P7 (two-sided).** With the verified lower tail for Kostlan's ensemble, ℙ{|N(f_n) − νV_n| > εV_n} ≤ Ce^{−cn} for every m ≥ 2; for m = 2 this is concentration at the natural speed in both directions.

**P8 (literature).** P1–P6 are not in print; before, the upper tail for Kostlan's ensemble was known at speed √n only (sheet item on Kostlan's ensemble). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1 (through P3 or P4, whichever you prefer), P3, P4, P2, P6, P7, P5, P8.
- Partial success is useful: if you prove only P1, say so.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
