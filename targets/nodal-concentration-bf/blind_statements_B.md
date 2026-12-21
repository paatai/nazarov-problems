# Blind reconstruction B — statements only (target nodal-concentration-bf, problem N095, the upper tail)

Curated by Paata Ivanisvili. Written by the coordinator on 2026-12-20 (Pacific).

**Allowed reading.**
- The N095 sheet: `problems/N095-*/problem.tex`.
- The file `paper/nodal-concentration-bf/main.tex` of our verified paper. Use only that file from the paper's folder. Its
  results and lemmas may be used as proved, including:
  - the lower tail at speed R²;
  - the optimality proposition and the necessity proposition;
  - the proof of the upper tail conditional on Lemma U;
  - the tube lemma, the Hölder–Hoeffding lemma and the remainder lemma.
- Published literature, cited with precise references. Download it to /tmp only.

**Forbidden.** `constructor_A.md`, `constructor_B.md`, `code_B/`, `code_blind/`, `code_hostile/`, `audit_hostile.md`,
`blind_reconstruction.md`, every other audit or blind file, `AUDIT.md`, and `NOTE.md` in `targets/nodal-concentration-bf/`.

## Notation (as in the paper)

- F is the planar Bargmann–Fock field, with E F(x)F(y) = e^{−|x−y|²/2}.
- S ⊂ R² is a bounded open convex set containing 0, and S(R) = R·S.
- N_S(R;F) is the number of components of the zero set Z(F) that are contained in S(R).
- ν is the Nazarov–Sodin constant of F.
- N^{≥δ}_S(R;F) is the number of those components that have diameter at least δ.
- For a function u and a set Q, N(u;Q) is the number of components of Z(u) contained in Q.

## Claims to reconstruct

Prove or refute each claim with your own proof.

**R1 (a proposed deterministic lemma is false).** Let U = [0,1]² and U₂^C = {z ∈ C² : dist(z,U) < 2}. Consider:

(LB2) There are C, κ such that every u that is real-analytic near U and extends holomorphically to U₂^C satisfies
N(u;U) ≤ C (1 + log(sup_{U₂^C}|u| / sup_U|u|))^κ.

Claim: (LB2) fails for every C and κ, already for real polynomials u. An earlier remark asserted that it holds for
polynomials with κ = 2 by Harnack's bound and the Bernstein–Walsh inequality; that remark is wrong.

**R2 (upper tail at speed R).** For every ε > 0 there are c > 0 and C, R₀ < ∞ such that for R ≥ R₀:
P{N_S(R;F) > (ν+ε) vol S(R)} ≤ C exp(−cR).
- Lemma U, the paper's open problem, is NOT assumed.

**R3 (two-sided concentration at speed R).** For every ε > 0:
P{|N_S(R;F) − ν vol S(R)| > ε vol S(R)} ≤ C e^{−cR} for R ≥ R₀.

**R4 (large components at speed R²).** For every ε > 0 and δ ∈ (0,1] there are c > 0 and R₀ such that for R ≥ R₀:
P{N^{≥δ}_S(R;F) > (ν+ε) vol S(R)} ≤ C exp(−c vol S(R)).

**R5 (a reduction; lower priority).** For a function u, a set Q and η > 0, let E_η(u;Q) be the number of local
extrema x of u in Q with 0 < |u(x)| ≤ η. Let Λ(c,L) be the closed square of side L centred at c.

(MEP_joint(c₁)): for every L ≥ 1 there are D₁, C₃ and c₃ > 0 such that
P{E_{η_c}(F;Λ(c,L)) ≥ k_c for all c ∈ 𝒞} ≤ ∏_c C₃ e^{−c₃ k_c}
for every finite set 𝒞 of centres that are pairwise at distance ≥ D₁, all integers k_c ≥ 1, and all
0 < η_c ≤ e^{−c₁√k_c}.

Claim: if (MEP_joint(c₁)) holds for some c₁ > 0, then the upper tail holds at speed R²:
P{N_S(R;F) > (ν+ε) vol S(R)} ≤ C e^{−cR²}.

## What to write

Write `targets/nodal-concentration-bf/blind_reconstruction_B.md`, with any code in
`targets/nodal-concentration-bf/code_blind_B/`.
- Give each claim a verdict: VALID, VALID WITH FIXES, INVALID (with a counterexample), or NOT RECONSTRUCTED.
- NOT RECONSTRUCTED means you could not find a proof, and you must name the smallest missing step. It is not a verdict
  that the claim is false.
- Each verdict must rest on your own complete proof.
- Also report anything in the literature that already proves R2, R3 or R4, or an exponential upper tail at any speed for
  the planar Bargmann–Fock nodal count. Cite it precisely.
