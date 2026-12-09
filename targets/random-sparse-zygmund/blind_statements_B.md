# Blind reconstruction B — statements only (target random-sparse-zygmund, problem N233, second pass)

Allowed reading: the final paper `paper/random-sparse-zygmund/main.tex` (18 pp.; A_n a uniformly random subset of {1, …, n} with N = ⌊n^p⌋
elements, ½ < p < 1; C(E, A) the best constant in ‖f‖² ≤ C ∫_E |f|² for f with spectrum in A; the constants c_s(m) of its Lemma 2.3 (sums with at
most s terms); ℓ_1, ℓ_2; Theorems 1.4, 1.7, 1.8, 1.9 (including the use of Bourgain's Λ(q) theorem / Talagrand, i.e. Λ_q(A_n) ≤ C with probability
≥ 1 − η); Question q:main; §11 and the "concrete test family" {x : (D_1x, D_2x) ∈ B}, B a box), `NOTE.md` §§1–3, and published literature (matrix
Bernstein / decoupling, Bourgain's Λ(p) theorem, Talagrand). Forbidden: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, every audit
file, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (Theorem B1: fixed sets).** For s ∈ ℕ with s(1−p) > p and m ∈ (0, 1]: for every measurable E ⊂ 𝕋 with μ(E) ≥ m chosen independently of
A_n, P[C(E, A_n) ≥ 2/c_s(m)] → 0 as n → ∞, uniformly in E, at a polynomial rate (constructor: ≤ s!(256L_n³/c_s(m)²)^s n^{p−s(1−p)} + n^{−B} + e^{−N/4},
L_n = log(12n^{2+2B})). With s = s_1 = ⌊1/(1−p)⌋ the exponent 2s_1 − 1 of m is optimal (attained by an arc) when 1/(1−p) ∉ ℤ.

**R2 (Corollaries B2, B2′: polynomial families).** The bound of R1 holds simultaneously, w.h.p., for all sets of any deterministic family of at most
n^{A_0} sets, if s(1−p) − p > A_0; in particular for all Boolean combinations of at most k_0 periodized arcs with moduli ≤ n^{C_0} (and boundedly many
fixed sets), for every m at once.

**R3 (Theorem B4 and Corollary B4′: bounded-rank Bohr-type sets).** Fix K ∈ ℕ and 0 < ε < 1 − p. With probability ≥ 1 − η − o(1): for every
m ∈ (0, 1], every D ∈ (ℤ ∖ 0)^K and every B ⊂ 𝕋^K that is a union of cells of a product partition into k arcs per coordinate ("k-grid set") with
k ≤ κ_{K,η}(m, n) ≍ n^{(1−p−ε)/K}/log n and μ{x : (D_1x, …, D_Kx) ∈ B} ≥ m, one has C({x : (D_jx) ∈ B}, A_n) ≤ 2/c_s(m) with s = s(K, ε). Consequently
Question q:main restricted to these sets holds at every confidence level α < 1; in particular the paper's open test family (rank 2, B a box,
D_1, D_2 ≤ n) is settled positively.

Levels: Level 1 = R1; Level 2 = R1–R3 (constants of the same form suffice; R3 may cite Bourgain/Talagrand exactly as the paper does).
