Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `reflectionless-liouville`, problem(s) N052, N051)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N052-*/problem.tex`, `problems/N051-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/reflectionless-liouville/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/reflectionless-liouville/blind_reconstruction_A.md` and code in `targets/reflectionless-liouville/code_blind_A/`.

## Setting
0 < s < d, K(x) = x/|x|^{s+1} on ℝ^d. A locally finite Borel measure μ on ℝ^d is *s-AD-regular* if there are 0 < c_0 ≤ C_0 < ∞ with c_0r^s ≤ μ(B(x,r)) ≤ C_0r^s for all x ∈ supp μ and all 0 < r < ∞.
For f ∈ Lip_0(ℝ^d) (Lipschitz with compact support) with ∫f dμ = 0 and a unit vector e put (this is the e-component of the pairing of Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), Section 2.3; ψ ∈ Lip_0 equals 1 near supp f)
P_e(f) = ∬⟨K(x−y),e⟩·½[f(y)ψ(x)−ψ(y)f(x)]dμ(x)dμ(y) + ∫[∫⟨K(x−y),e⟩f(y)dμ(y)](1−ψ(x))dμ(x).
μ is *reflectionless in direction e* if P_e(f) = 0 for all such f, and *reflectionless* if this holds for every e.

## Claims
**P1 (main claim: slabs).** Let μ be s-AD-regular and reflectionless in direction e, |e| = 1. If ⟨x,e⟩ is bounded on supp μ, then ⟨x,e⟩ is constant on supp μ. (So a reflectionless s-AD-regular measure whose support lies in a slab lies in a hyperplane.)
**P2 (flatness near an n-plane, any codimension).** Let 1 ≤ n ≤ d−1 be an integer and let μ be n-AD-regular and reflectionless for the n-Riesz transform (s = n). Suppose there is an affine n-plane L with sup_{x∈supp μ}dist(x,L) < ∞ such that the orthogonal projection of supp μ onto L is all of L
(for example supp μ = {(y,u(y)) : y ∈ ℝⁿ} with u : ℝⁿ → ℝ^{d−n} bounded and continuous). Then μ = c·𝓗ⁿ|_{L′} for an n-plane L′ parallel to L and a constant c > 0. (You may use P1 even if you did not prove it, but say so.)
**P3 (non-integer s).** Let s ∈ (1,d−1) be non-integer and k = ⌊s⌋+1. There is no s-AD-regular reflectionless measure for the s-Riesz transform whose support lies within bounded distance of an affine k-plane. (You may use the theorem of Jaye–Nazarov that for s ∈ (m−1,m) the only measure μ on ℝ^m with μ(B(x,r)) ≤ Cr^s for all balls that is
reflectionless for the s-Riesz transform of ℝ^m is μ = 0; check its statement in the source.)
**P4 (literature; relation to the sheets).** P1–P3 are not in print. Check this (Jaye–Nazarov I, II; Jaye–Nazarov–Reguera–Tolsa; Nazarov–Tolsa–Volberg; Tolsa's ICM survey, Question 4.10; Mattila, Preiss, Huovinen, Chousionis on symmetric measures; Chen–Liu–Liu, arXiv:2609.32179; regularity theory for jump processes and nonlocal operators on d-sets; 2024–2026 preprints).
Say which part of the questions on the sheets N051 and N052 is answered.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
