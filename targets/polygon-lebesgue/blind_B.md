# Blind reconstruction B (level 1) — claims Q1, Q2, Q3 of N135 / P006-Q1

Author: Curated by Paata Ivanisvili. Role: blind reconstructor, **level 1** (only the hypotheses and the claimed
conclusions were given; no lemma statements).

Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; the archived draft of [NP] (`kkr.tex`, kept in /tmp).
Not read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, `AUDIT.md`, any other audit/blind file.

STATUS: work in progress (skeleton saved early).

## 0. Verdicts (provisional)
- Q1: being reconstructed.
- Q2: being reconstructed.
- Q3: being reconstructed.

## Plan
1. Lemma A (continuous kernel): for a polygon with s pairwise non-parallel sides,
   ∬_{[-R,R]^2}|∫_W e(x·ξ)dx| dξ = (2s/π³) log²R + O(log R), via the edge (divergence-theorem) formula.
2. Lemma B (one column) + Proposition C (column decomposition):
   D_λ = D̃_λ − Σ_Γ ε_Γ e(λν_Γ s) β_Γ(t+α_Γ s) + R, with ∬|R| = O(log λ), for every polygon.
3. Lemma D (inhomogeneous sums Σ_{j=0}^J {αj+θ} e(jτ)): rational approximation, upper bound C log²J,
   rational case C(1+log q) log J, weak type C log J / y (Kolmogorov), concentration (NP's property (5)).
4. Separation: (i) D̃_λ lives at |s| ≲ 1/log λ in L¹ sense, the boundary sums are spread in s;
   (ii) sides of different slopes do not interact (concentration + a Fubini lemma).
5. Q1, Q2, Q3 follow; numerical sanity checks in `code_blindB/`.
