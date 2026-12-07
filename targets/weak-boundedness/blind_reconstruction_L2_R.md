# Blind reconstruction, LEVEL 2 — Examples R and R′ (N036)

Role: blind reconstructor (level 2). Input read: `targets/ROLES.md`, `targets/weak-boundedness/level2_statements_R.md`
(statements only), `problems/N036-*/problem.tex`. No other file of the target folder was read.
Scratch code: `targets/weak-boundedness/code_blindL2/`.

Status: IN PROGRESS.

## Statements to prove (from `level2_statements_R.md`)

§A (digit kernel calculus)
1. Properties of g, Θ, θ_j (g ∈ C_c^∞((5/8,15/8)), 0 ≤ g ≤ 1, ∫g = 1, Σ_n g(s+n) = 1; ∫θ_j = 2).
2. Lemma 4.1 (periodisation).
3. Digits: s_i i.i.d. uniform signs, s_i = sign cos(2π 2^{Mi} t) a.e.
4. Lemma 4.2 (main term) — used only as a model; for Example R its analogue is Lemma R1.
5. Lemma 4.3 (a), (b), (c) (with the R-3 correction: (b), (c) for the Λ-weighted form; (a) replaced by R2).
6. Kernel of §4.1/§6.2: smooth, symmetric, |K| ≤ C/|x−y|, |∇K| ≤ C/|x−y|² (CZ, d = 1).
7. Measure growth μ₀(B(x,r)) ≤ 4r for Example R (and R′).
8. "Where K lives" (blocks do not interact; on the layers K = K₁).
9. Lemma 4.4 (offset) and (4.1).

§B
10. Lemma Q (a), (b) with constant 7·10^{-4}, for every n ≥ 2^{10}.
11. Lemma R1 (main terms, errors ≤ n 2^{12−M}|J|; general-ε version).
12. Lemma R2 (all intervals): |B^ε(1_J, θ1_J)| ≤ 33|J| (or 37, R-4), |B^ε(1_J,1_J)| ≤ 44|J|.
13. ¬(W1) for Example R: Φ_ε(Q_n) ≥ (8/π)·7·10^{-4} n^{1/4} − 1/4, μ₀(AQ_n) ≤ 1.
14. (W2)_a for Example R with A = a, all squares, all ε (with corrections R-1, R-2).

§C
15. Example R′ setup: smooth symmetric CZ kernel, growth, 1D calculus in t_n.
16. ¬(W3) for Example R′ (discs B_n).
17. (W4)_a for Example R′ with A = 3a, all discs, all ε.

(Work log and proofs follow.)
