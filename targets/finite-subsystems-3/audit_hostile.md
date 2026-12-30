Curated by Paata Ivanisvili

# Hostile audit of n142_F3_audit_version.md (N142, target finite-subsystems-3)

**Verdict: VALID WITH FIXES (texts only).** Read: md5 600cd032aa337d3568764558fb3b3848. Started 30 December 2026, 04:42 PT, finished 30 December 2026, 04:50 PT. No blind reconstruction was read.

**All claims are VALID.** I found no gap and no false step; all constants were recomputed. Two texts have to be corrected for credit and scope (issues 1, 2), five points are cosmetic (issues 3–7). No theorem and no proof changes. N142 stays open; the text says so.

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 1 | VALID | |
| Theorem A | VALID | real and complex |
| Theorem A′ | VALID | real and complex |
| Theorem B, (UP) ⟺ (FD-U) ⟹ N142 | VALID | C′ = ψ(128C²)/C |
| Theorem C (a), (b), (c), Lemma 2 | VALID | (a) settles the point that the sheet calls undecided after item (iv) |
| Corollaries 1, 2 | VALID | |
| Theorem D, Remark 6 | VALID | also checked numerically; scope: issue 2 |
| Theorem E, Remark 7 | VALID | real scalars; Remark 7(a) for complex ones is correct |
| Corollary 3 | VALID | C′ = 72·72·8·C⁸ |
| Theorem F | VALID | |
| Corollary 4 | VALID, NOT NEW | it is the Reduction on the sheet (issue 1) |
| Theorem G, Corollary 5 | VALID | |
| Section 9, items 2–4 | VALID | recomputed; the numerical remark in item 4 was not checked |

## 1. Steps

| Step | What I checked | Result |
|---|---|---|
| Lemma 1 | order of constants: a, ε, η, then i_1 < i_2 < …; \|b^(k)\|/β_k ≤ 1/4+1/8+1/8+ε/8; k = 1 uses β_1 ≤ 3; y_k chosen from K down to 1; diagonal subsequence in finite sets, tails uniform in K | correct |
| Theorem A | C ≥ 1; nets by rounding up; M_i = (1+1/q_i)C → C; A finite; both A and B miss infinitely many (q,h(q)] | correct |
| Theorem A′ | \|g^(k)\| = β_k/2; y_k do not depend on the λ's; {λ : \|c+λw\| < a} is an interval of length ≤ 2a/\|w\|, also for complex c, w; probability ≤ Σ2^(−k−1) = 1/4 | correct |
| Theorem B | order: h_1, h_2, … by (4.1); W compact and absolutely convex; \|Tw\| ≤ M/(1−η)+M/η+1/36 ≤ 2M/η; \|t\| ≤ 1.30; parity gives k ≤ i−2 in the middle sum; \|c\|² ≤ 13/12; limit in one fixed compact set | correct |
| (UP) ⟹ (FD-U) | ℓ²-sum of the spaces with unit balls K_n; unbounded norms on the n-th block | correct |
| Theorem C | (R_q) for b^i+θ; (L_p) for infinite supports by weak limits; 0 ∈ P by (L_0); Ramsey for pairs; (L_{p,q}) for all q ∈ H gives (L_p); X is not a finite union of kernels | correct |
| Theorem D | see Section 2 | correct |
| Theorem E | gain (3c_0/8)\|h_t\|²; error ε(1+2H+H²/2); at most C/(16ε) complete phases, finitely many steps in each; ρ large is harmless | correct |
| Corollary 3 | (7.1), (7.2); additivity error (4C²+4C³+16C⁴)ε; symmetry error 16C⁴ε; c_0 = 1/(8C²); ball in 72C⁶K; case ε > 1/(48C⁶) | correct |
| Theorem F | countable set in Step 1; partition of N in Step 2; joint continuity on Ω and Mazur in Step 3; k-th term μ_kε2^(−k) in Step 5; bidual in Step 6 | correct |
| Theorem G | weak convergence in ℓ²(X*); correction ηN_0^(1/2); θ = C(1+δ+θε); Gantmacher | correct |
| Corollary 5 | S_qe_ι = Me_{y(ι)}; bound 1/q+B² in (8.4) | correct |

## 2. The points that decide the validity (own derivation)

**(a) Theorem B: where a loss of compactness could hide.** All w_n lie in λW with one number λ = √2ψ(2Q)/Q, and W does not depend on n. W is the image of [0,1]^N × ΠD_i (with Σt_i² ≤ 1) under (t,y) ↦ Σs_it_iy_i, and the tails are ≤ M(Σ_{i>n}s_i²)^(1/2) uniformly. So W is norm compact in every Banach space; no reflexivity and no separability is used. The price is the weight τ_j = s_i. It is paid by (4.1): |a1_{I_i}| ≤ 2^(−i)s_i, so a/τ stays in ℓ² with norm ≤ (13/12)^(1/2). K = Q^(−1)T(W) is 2Q-large only on A and on B, since in (c) a neighbour block would give the factor Mη^(−1) > 1. This is the place where the splitting is needed.

**(b) Theorem F: from Z** back to Z.** For h ∈ ℓ² the series x*h converges in the norm of Z*. So V_i*h = (x*h)∘S_i−x*(P_ih) → 0 in norm for finitely supported h by Step 2, and for all h because ‖V_i‖ ≤ 2. V_i* has finite rank, so (F,h) ↦ F(V_i*h) is jointly continuous for the weak* and the weak topology. Dominated convergence and Mazur give pairs with xS^k close to D^kx in *operator norm*. With D_j ≥ t_{k+2} for j ≤ N_{k+1}, the k-th term of x′−x is at most μ_k(ε2^(−k−1)+ε2^(−k−1)Σ_{l≥k+1}2^(−l)) ≤ μ_kε2^(−k). Finally S^k** maps Z** into Z because S^k has finite rank, and x_j(Σμ_kS^k**F) = F(x_j∘S) = D_jF(x′_j). So the solution lies in Z itself.

**(c) Theorem E.** With v_{t−1} = V(y_0)+Σ_{i<t}V(h_i) we have 2Σw_t = 2Σ⟨V(y_0),h_t⟩+2Σ_{i<t}⟨V(h_i),h_t⟩+Σ⟨V(h_t),h_t⟩, and the difference to 2P(y_T)−2P(y_0) is at most ε(1+H)+εH+εH²/2 ≤ 16ε for H ≤ 3. The gain is ≥ (3c_0/4)ρH ≥ 24ε. So P grows by ≥ 16ε in each complete phase, and |P| ≤ C/2. Between A and B no positivity is used.

**Theorem D numerically** (`theorem_D.py`; n ≤ 12 exactly, n ≤ 16 for the sums): Bessel sum 0.752 (real), 0.765 (complex); |a|² < 0.07; the finite subsystems have solutions of norm 3; in 36,000 random complex cases |u_n| ≤ |t| ≤ n forces an ℓ¹ mass ≥ 0.62 on the block n (proof: 2−√2 = 0.586). For u_n = 3n^(−1/2), t = 1 the needed ‖y‖_1 is 0 up to n = 8 and grows to 192 at n = 16. **Theorem E** (`theorem_E.py`): V = R+(ε/2)|y|g(y/|y|), coupling between A and B of norm up to 20: all stated inequalities hold.

## 3. Issues, with the exact places

No fatal issue.

**Issue 1** (to be fixed (credit)). Place: claims table, row Corollary 4, line 20. The statement is known: it is the Reduction on the sheet N142 and Theorem 2(c) of `paper/coefficient-problem-reduction` (30 December 2026). New is the proof only.

Old: `| Corollary 4 | if (FD-Q3) holds for one c_0 < 1, then N142 holds for all X which are finitely C-large with C < 1/c_0 | proved |`

New: `| Corollary 4 | if (FD-Q3) holds for one c_0 < 1, then N142 holds for all X which are finitely C-large with C < 1/c_0 (known: the Reduction on the sheet N142; second proof) | proved |`

**Issue 1b** (to be fixed (credit)). Place: Corollary 4, line 259. The same.

Old: `**Corollary 4** (no loss in the constant). Let 0 < c_0 < 1`

New: `**Corollary 4** (no loss in the constant; this is Theorem 2(c) of paper/coefficient-problem-reduction, with a second proof). Let 0 < c_0 < 1`

**Issue 2** (to be fixed (scope)). Place: Remark 6, line 181. The sheet says in item (ix): "for complex scalars we do not know it". Item (ix) needs finite subsystems that are solvable with one bound for ALL right sides. With l ∈ Z+iZ the right side n/r_n of (ix) is not square-summable (about 4r_n² indices, sum ≈ 4n²), and after multiplication by σ_n only one right side is left. So the complex case of (ix) stays open.

Old: `the lattice Z+iZ gives the complex case.`

New: `the lattice Z+iZ gives the complex case of Theorem D. (It does not give the complex case of item (ix), where the finite subsystems are solvable with one bound for all right sides.)`

**Issue 3** (cosmetic). Place: claims table, row Theorem C, line 15. In (c) the constant is only finite and depends on X (Lemma 2).

Old: `version with a choice for each pair p < q (Ramsey).`

New: `version with a choice for each pair p < q (Ramsey; here the constant is only finite).`

**Issue 4** (cosmetic). Place: Section 8, (FD-Q3) implies (FD-S), line 236. x′ satisfies Bessel's inequality only with the constant 1+ε. (1/(2C))/(1+1/(2C)) = 1/(2C+1) ≥ 1/(3C).

Old: `i.e. the dual condition is stable; take ε = 1/(2C).`

New: `i.e. the dual condition is stable. The system (1+ε)^{−1}x' satisfies Bessel's inequality, and for ε = 1/(2C) the dual condition with the constant 1/(2C+1) ≥ 1/(3C); so C' = L(1/(3C)).`

**Issue 5** (cosmetic). Place: Corollary 1, proof, line 162. b_0 is not used.

Old: `|b| = 1, S = supp b, b_0 = min_Sb_j.`

New: `|b| = 1, S = supp b.`

**Issue 6** (cosmetic). Place: Theorem E, proof, line 195. Reason for the reduction.

Old: `Let a_j ≥ 0, |a| = 1; we may assume a_j > 0.`

New: `Let a_j ≥ 0, |a| = 1; as K is compact, we may assume a_j > 0.`

**Issue 7** (cosmetic). Place: Remark 9(b), line 280. The lower bound is about strategies in the correction game only: the full answer ±u is added and each sign is chosen at once (`paper/coefficient-problem-corrections`, version 1.1, Section 1.2).

Old: `successive corrections alone cannot prove it: this is the situation of the correction game in target duality-coefficient-problem-9, Theorem B, where every strategy costs`

New: `successive corrections alone, as strategies in the correction game, cannot prove it (paper/coefficient-problem-corrections, Theorem 1(b)): there every strategy costs`

Optional: in the proof of Theorem B say that the set W and the weights τ_j are built as in the proof of the Reduction Theorem (sheet N141); in the remark after Corollary 5 add "weakly compact" before "operators".

## 4. Theorem C and item (iv) of the sheet N142

The hypothesis of (iv) for one set B = {1,…,q} is (R_q): from positive unit vectors one passes to all b ≥ 0 by b+δ, δ → 0, because M|b|𝒦 is weakly compact. So:

- (iv) assumes all intervals (p,q] and gives 8M. Theorem C(a) assumes the initial segments for infinitely many q only and gives every M′ > M. It contains (iv) and is stronger in the hypothesis and in the constant.
- The second part of (iv) assumes P_N(K̄) ⊂ M_1K̄ for all N and gives 16M_1C. Corollary 2 assumes it for infinitely many N and gives every M′ > M_1C.
- The sheet says after the list of what a counterexample needs: "Whether (iv) holds with the initial segments {1,…,q} alone in place of all intervals is undecided." This is settled: yes. Text for the integrator (the old sentence occurs once in the present sheet, md5 285e6dc32d14e12cb25a69ba32d1696a):

Old:
```latex
Whether (iv) holds with the initial segments $\{1,\dots,q\}$ alone in place of all intervals is undecided.
```
New:
```latex
(iv) holds with the initial segments $\{1,\dots,q\}$ alone in place of all intervals, even if only infinitely many $q$ are allowed, and then $X$ is $M'$-large for every $M'>M$.
```
- (b) and (c) are new against the sheet: final segments, and a free choice for each pair p < q.

## 5. Answer to the question, and what is open

The text does not answer N142 and does not claim it. It replaces the sufficient condition (FD-Q3) by two formally weaker finite-dimensional ones, (FD-U) and (FD-S), settles one open point of the sheet, and shows that the hypothesis for one right side is not enough. Open: N142, (FD-U), (FD-S), (FD-Q3), whether N142 implies (FD-U) or (FD-S), and the complex case of item (ix).

## 6. Novelty and credit

A short search (infinite systems of inequalities, coefficient problem, plank theorems) found nothing on these reductions. For linear *equations* the passage from finite subsystems to the whole system is classical (Helly; compactness in reflexive spaces). The tools are standard: gliding blocks, Mazur's theorem, Ramsey's theorem, Bang's choice of signs. Inside the project: Corollary 4 is known (issue 1); Theorem D is item (ix) after multiplication by small numbers, with an ℓ¹ part that keeps the norms from below, as Remark 6 says; Theorem A contains item (x) except for the small norm of the second function, as Remark 1 says.

**Not checked:** the numerical remark in Section 9, item 4; the remark that Kalton–Peck spaces satisfy (T1)–(T3).

DONE
