Curated by Paata Ivanisvili

# Question 9.2 of `paper/mps-critical-length` has a positive answer (one reader; needs an independent check)

22 December 2026, 06:50 PT. Found after paper audit 1. Not in the paper.

**Theorem.** There is an absolute constant c > 0 with ∫_{−1/2}^{1/2} |Σ_j a_j e(λ_j t)| dt ≥ c Σ_j |a_j|/j for all n ≥ 1, all complex a_j and the chains
Λ_n = ⋃_{i=1}^n (θ_i + {2^i, …, 2^{i+1} − 2}), θ_i = 0 for even i, θ_i = 1/2 for odd i.
The proof uses only that θ_i = 1/2 never holds for two consecutive i.

The paper calls this the simplest case that it cannot decide. `paper/mps-inequality` calls the question for general θ_i the first open case; that question stays open, and so does N138.

## Files

| File | Content |
|---|---|
| `optional_chains_v2.diff` | **use this one.** Applies to the final `main.tex` (md5 ce163593cbfa70fa2cc21dce4a97a8a0); result: md5 a08309e2dcd8ccf1c2762938b7940dcd, 18 pages, three runs without warnings. Adds Theorem 1.9 and Section 9 (complete proof), replaces Question 9.2, removes Remark 9.3 |
| `check_chains_v2.py/.txt` | numerical control |
| `optional_chains.diff`, `check_chains.py/.txt` | first version, with weighted ℓ² norms. Same theorem, longer proof |
| `optional_chains_mps_inequality.diff` | three sentences of the companion (md5 619ac8a62f85a515aa32962bdaf48f16); fits both versions |

If the theorem goes in, the scripts `code/free_points.py` and `code/cleared_zones.py` lose their purpose.

## Idea

For the jump 1/2 the biorthogonal functions Ψ_λ exist, but b ↦ Σ b_λΨ_λ is not bounded from ℓ² to L²(I), uniformly in the length of the run. It is bounded from ℓ^{3/2} to L³(I). So the construction of the paper is repeated with ℓ^{3/2} on every dyadic block and L³(I) in place of ℓ² and L²(I). The errors are then small in this norm, not at every single frequency, and an iteration removes them.

## What to check first

1. Lemma 9.2: the bounds of Q. The factors ρ_j of higher blocks are not close to 1; only their ratios are controlled, and they cost the factor 2^{(i−m)/3}. If m ∉ A, both neighbours m−1 and m+1 may belong to A.
2. (9.8): the commutator with w = D^{−1/2}, and Schur's test on ℓ^{3/2} for κ(u,v) = 1/(u + √(uv)). On ℓ² this fails.
3. Section 9.4: for i ≤ m − 2 the replacement of p_i by p_{i,m}. It uses that G_i has no negative frequencies.
4. The iteration: the norm of the remaining family is at most 1/2, first ε_1, then ε_2.

## Control

For n = 11 the constants in |p_i| ≤ C and ‖p_i‖_3 ≤ C·2^{−i/3} stay below 1.3. The constant in (9.7) grows slowly, 1.23, 1.31, 1.37, 1.42 for i = 3, 5, 7, 9, with decreasing steps; 2^{i/2}‖p_i‖_2 grows from 1.25 to 2.17. The iteration with ε = 0.7 contracts with a factor at most 0.34 for n = 4, …, 10 and four choices of the phases. This is evidence, not a proof.

## A remark on the record

I added Sections 5 and 6 to `AUDIT_paper_1.md` after its md5 (69c41ade8110ce5230048da8600fff59) had been written into `STATUS.md`. The file now has the md5 cfa03f9cd0d9387c823f3f2896a4c453. The verdict and the list of issues are the same.
