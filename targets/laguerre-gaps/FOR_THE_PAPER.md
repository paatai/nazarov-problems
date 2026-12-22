Curated by Paata Ivanisvili

# For the merger of `paper/semi-one-sided-extremal`: the theorem on Laguerre polynomials with gaps

22 December 2026, 14:30 PT. **The condition is fulfilled: `targets/laguerre-gaps`, part A, has passed both checks and is recorded** (`AUDIT.md` in this folder; sheet N134, item (12)). So the theorem can become a section of the paper.

## Exact statement (verified by both checks)
Let L_m be the Laguerre polynomials, L_m(0) = 1, and ⟨f,g⟩_a = ∫_a^∞f(s)g(s)e^{a−s}ds.

* **(a)** Let a ≥ 0, k ≥ 0, J ⊂ {0,…,k−1}, and let r be the component of L_k orthogonal to span{L_j : j ∈ J} with respect to ⟨·,·⟩_a. Then r(a)² ≤ ⟨r,r⟩_a, with strict inequality if a > 0 and J ≠ {0,…,k−1}. Equivalently, the distance of L_k from this span is a nondecreasing function of a ≥ 0.
* **(b)** For a > 0 and real c_0,…,c_n, not all 0: ∫_{−a}^∞(Σc_mL_{m+1}(s)/L_{m+1}(−a))²e^{−s}ds < ∫_{−a}^∞(Σc_mL_m(s)/L_m(−a))²e^{−s}ds.
* **(c)** For every point mass μ and every finite K ⊂ ℕ, cost_μ(K) ≤ D(μ(𝕋),#K); for μ ≠ 0 there is equality exactly for K = {1,…,#K}.

## Where the proof is
1. **Ready text for the paper:** `paper/semi-one-sided-extremal/code_audit1/optional_2_laguerre.diff` (md5 d718be5e0483e9299e2d6eea94f58838; apply after `fixes.diff`), or `optional_12_both.diff` if both additions are used. It contains Theorem 6 and a new Section 8 with a complete proof. I read the added text line by line (14:24 PT): statement and proof agree with the verified ones; no gap.
2. Verified source: `constructor_A.md` of this folder (md5 b117950ad11ea557760e5fde55499992), Sections 3–5.
3. Shorter version, two pages: sheet N134, proof of (12). It uses another reduction of (a) to (b), without derivatives and duality, from `blind_reconstruction_A.md` (md5 1e3be457f1be084d90441774b078b740), Section 3.

## Points for the merge
* **One extension has only one check so far.** Theorem 6(b) of the diff also covers equal masses at the d points with ζ^d = w, d > 1. The recorded statement is d = 1. The derivation (last paragraph of the proof there, four lines) is correct in my reading; please be its second reader.
* *Credit to add* (audit, F2): H. Volkmer, *The modulus of Whittaker functions*, arXiv:1608.04780 (2016): from Erdélyi's product formula (1938), monotonicity of the modulus with another weight.
* *Optional:* the reduction of the sheet could replace Section 8.1 of the diff (saves about one page and gives an exact formula for ⟨r,r⟩_a − r(a)²).
* *Optional, one reader, immediate from (a):* |f(a)|² ≤ #S·∫_a^∞|f|²e^{a−s}ds for f ∈ span{L_j : j ∈ S}, S finite. (Expand f in the orthonormalization of the L_j.) At a = 0 it is trivial. It is the analogue of the half-line inequality for exponential sums with #S terms in arXiv:2607.10501 (Theorem A.1 of version 2 at r = 0).
* For `STATUS.md`: Theorem 6(a), and (b) with d = 1: both checks; hostile audit `audit_hostile_A.md` (md5 11377f253edac85724e40a3772974952), blind reconstruction as above (Theorem (b) at level 2, the implications at level 1).

## Addition, 15:34 PT: part A2 is recorded, and the paper is final without the theorem
The final paper (14 pages, `main.tex` md5 65f02cb046e9c2d7699c0c8cbfdced34) does not contain the theorem above. For a version 2:
* **The extension to d > 1 now has both checks.** Equal masses at the d points with ζ^d = w: Statement 5 of `blind_statements_A2.md` (hostile audit and blind reconstruction VALID; `AUDIT.md`, Part A2). The first point under "Points for the merge" is settled.
* **|f(a)|² ≤ #S·∫_a^∞|f|²e^{a−s}ds now has both checks**, too (Theorem 4(a) of `constructor_A2.md`), together with the comparison of the norms for two end points (Theorem 4(b)). Credit to R. Zhang, arXiv:2607.10501, for the analogous inequality for exponential sums: `ERRATA_A2.md`, F2.
* *Places in the final paper that are true but weaker than what is known now:* `main.tex`, line 46 (abstract, "and for point masses if K = {1,…,n−1,k}"): now all K, also for equal masses at the points with ζ^d = w; line 191 (Theorem 5, "This condition is satisfied for all M if K = {1,…,n−1,k} with k ≥ n. In particular, … all sets K with one element"): it is satisfied for all K. `STATUS.md`, line 52, calls part A2 "in audit" and the inequality for #S terms "one reader only".
* *Not to be used:* the criterion with single distances in `constructor_A2.md` (false and withdrawn; `ERRATA_A2.md`, F1). The paper does not contain it.
