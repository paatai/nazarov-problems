Curated by Paata Ivanisvili

# SKETCH — N138 (main problem), constructor of the second 24-hour run

Main problem: **N138** (Nazarov's question: is C(1) > 0, i.e. does the McGehee–Pigno–Smith inequality hold on an interval of
length exactly 1 for 1-separated real frequencies?). N132 and N133 are reserve problems; I go to them only if N138 is blocked.

Notation as in `paper/mps-inequality/main.tex`: I = [-1/2, 1/2], e_x(t) = e(xt), f = Σ a_λ e_λ, R(λ) = rank, W(a) = Σ|a_λ|/R(λ),
ρ = ∫_I|f|/W. Exact dual: inf_a ρ(Λ,a) = 1/max_u ν(Λ,u), ν(Λ,u) = min{‖T‖_∞ : T supported on I, T̂(λ) = u_λ/R(λ) on Λ}
(constructor_D.md, Claim 1; standard Hahn–Banach).

## Time log (Pacific time)
- 22:24 start; read WAVE2.md, brief, roles, sheets N138/N132/N133, sweep blocks, AUDIT.md and constructor files A–D of
  mps-inequality, the paper's questions section.
- 23:38–01:10 ideas 1–6 below; one numerical check (code_A/parity_dual.py).

## Ideas tried on N138 and how they fail or survive

**Idea 1 (negative; far fields of many coarse blocks).** For the global MPS dual with cutoffs at z = -1 of scale δ_j = ε² 2^{-j},
the pieces of coarser dyadic blocks lying in the other coset leak onto a block k with relative size about (log 2/π) per block
and per intermediate scale; with 'parity' phases (u_λ = φ e(λ/2), φ = 1 on integer blocks, i on half-integer blocks) all of them
have the same sign on one parity class, and the total is about (2/π) log(1/ε) + O(1): no choice of ε makes it small. So that dual
fails for these phases. Is this a real obstruction? Test: the exact dual constant ν(Λ, u) for the dyadic jump-½ chains, block
phases 'parity', 'parity2', 'flip4' (code_A/parity_dual.py, Lawson brackets):
| m (N) | parity | parity2 | flip4 |
|---|---|---|---|
| 4 (26) | 1.491–1.497 | 1.483–1.488 | 1.520–1.525 |
| 5 (57) | 1.487–1.493 | 1.551–1.556 | 1.551–1.556 |
| 6 (120) | 1.512–1.519 | 1.553–1.557 | 1.564–1.569 |
| 7 (247) | 1.508–1.513 | 1.580–1.585 | 1.574–1.581 |
All bounded and below the 'worst' phases of constructor D (1.83–1.84). So the far-field accumulation is an artefact of the MPS +
cutoff form, not of the problem. **Fails as a counterexample.**

**Idea 2 (negative; random / multi-scale perturbations of the integers with separation exactly 1).** Every known mechanism
(dilation, junctions, log-twists, interleaving, Sturmian, and Idea 1) gives exact dual constants comparable with the integer case.
Below Δ = 1 the inequality fails because Λ = ΔZ lets f put its mass in the periodic gap outside I; at Δ = 1 that gap closes. I
found no way to open it with a multi-scale perturbation of separation exactly 1. **No candidate.**

**Idea 3 (positive; windows of length tending to the critical length, frequency by frequency).** The cutoffs v_{δ_j} = (1+z)/(1+z+δ_j)
of the paper are such windows. The remaining obstruction at a jump ½ is not a window effect: the pairing ∫_I e_x for x ∈ ½+Z is a
boundary term at t = ±½ at the long time scale 1/|x|, so near a junction the cross pairings are a Hilbert transform with a
logarithm (relative size (1/π) log(r/d) at rank distance d), and a window that is ≈ 1 at the scales needed for the own pairings
cannot remove it. (A cosine window kills all half-integer pairings but also kills the alternating targets on a run, since it
vanishes at t = ±½; margin exactly 0.) **Fails alone; needs the 'copy' mechanism of constructor D, which collides in chains.**

**Idea 4 (positive; A₁ weights).** On I, e_θ = (1+z)^θ (1+z̄)^{-θ}, so for Λ ⊂ Z ∪ (Z+½), |P + e_{1/2}Q| = |1+z|^{-1/2}
|(1+z̄)^{1/2}P + (1+z)^{1/2}Q|, and the coefficients of (1+z)^{±1/2} are summable. The weight |1+z|^{-1/2} is in A₁ for every
jump θ < 1 (L² would need |1+z|^{-1} ∈ A₂, which fails exactly at θ = ½: Ingham/Kadec). This explains why L¹ can be subcritical
where L² is critical, but the weighted dual is the original one in other words, and I did not find a weighted Hardy-type proof.
**Survives as a heuristic, no proof.**

**Idea 5 (positive; Stein interpolation in the twist).** Λ_s = A ∪ (B + s), 0 ≤ s ≤ 1, is an integer set at s = 0 and s = 1
(if A ∩ B = A ∩ (B+1) = ∅), and the target case is interior. But the L¹ norm is log-subharmonic in s, so boundary information
gives upper, not lower, bounds inside; one would need an analytic family of bounded interpolation operators, and the MPS dual is
not analytic in s because of the moduli |f_l| in its damping factor. **Fails.**

**Idea 6 (positive; collective absorption).** Theorem A/D absorb the leakage of each run's dual by Ingham at a cost O(1) per
junction. Near a junction the leakage is relatively unbounded (log), so it cannot be absorbed by the MPS weight itself, and
Ingham absorption of the part within distance r/M of the junction costs (1+log M)/M per junction, while the rest needs
log M ≤ π(1-ρ₀). So every absorption scheme is linear in the number of junctions. **Fails for unboundedly many junctions.**

## Turning point (01:20 PT): the Littlewood part is easy for sets with bounded gaps

**Idea 7 (positive, nonnegative coefficients; test with a windowed sign function).** The function h(t) = sign(t)(1 - 2|t|) on I has
∫_I h(t) e(μt) dt = (i/(πμ)) (1 - sinc μ), and 1 - sinc μ >= 0 for every real μ. Hence for a_j >= 0 and ANY real frequencies
λ_1 < ... < λ_N, testing f against -i h(t) e(-λ_1 t) gives
  ∫_I |Σ a_j e(λ_j t)| dt >= (1/π) Σ_{j>=2} a_j (1 - sinc(λ_j - λ_1)) / (λ_j - λ_1).
So for 1-separated sets with gaps <= G the Littlewood sum satisfies ∫_I|f| >= (c/G) log N: the "tends to infinity" and
"c log N" questions are settled on bounded-gap sets (dyadic chains, interleaved cosets, tapered dilations, ...). What remains for
the Littlewood part is sets with unbounded gaps (where Σ 1/(λ_j - λ_1) can stay bounded). **Survives.** To be checked against the
literature (JKS, JKSW, JS) and pushed further.

**Idea 8 (positive; about 01:25 PT).** Combine Nazarov's scheme with positivity: for a_j >= 0 use the dual with all targets equal to 1 and a
window φ = ψ*ψ~ (ψ in C_c^∞(-1/4,1/4)), so φ^ = |ψ^|^2 >= 0. The main term Σ_j (1/j) Σ_k a_k φ^(λ_k - λ_j) is then >= φ^(0) Σ a_j/j
for EVERY set of real frequencies: the diagonal-dominance condition, the only place where Nazarov needs Δ > 1, is replaced by
positive definiteness. If the MPS error terms of Nazarov's proof do not use the dominance, this gives the inequality at Δ = 1 with rank
weights for all nonnegative coefficients, in particular L_N(1) >= c log N. Checking the error terms (one-sidedness and local L^2
bounds for the analytic completions) against the published proof in JKS / the survey JS.
Check of Idea 8 against the survey's proof (JS, arXiv:2311.17714, §4.2, Lemmas 4.4–4.13), about 01:30 PT: the analytic completions h_j are
taken on the circle of length |I| from |f_j| restricted to I, so all L^2 bounds are local; Δ > 1 enters only in Lemma 4.4 (diagonal
dominance) and through the δ-dependent decay of the smoothed cosine window. With a fixed φ = ψ*ψ~, targets u_j = 1 and a_j >= 0 the
dominance is replaced by φ^ >= 0, and every other step goes through at Δ = 1 with absolute constants. **Candidate theorem:**
Nazarov's inequality holds at the critical length for all nonnegative coefficients; in particular L_N(1) >= c log N.
Next: write the proof in full, re-read it as a hostile referee, check the literature (JKS, JKSW, survey) for this statement.

## Outcome for N138 (01:42 PT)
Idea 8 survives: `constructor_A.md` contains a complete proof that Nazarov's inequality holds at the critical length (and on every interval
[-L/2, L/2], L > 0) for all coefficients with arguments in a common arc shorter than π; in particular the Littlewood bound c log N holds for
every 1-separated set. Ideas 1–6 fail as recorded above; Idea 7 gives an elementary explicit bound for bounded gaps. What stays open
for N138: general phases, i.e. phases concentrated at the endpoints t = ±1/2 (constructor_A.md, §5; Proposition 4 there shows that windows
with uniform decay cannot reach them).

(Times corrected at 02:25 PT from the terminal log; the first version of this file had hand-typed times that were too late.)

**Idea 9 (positive, ALL coefficients; 02:24 PT).** Replace the window by exact biorthogonal functions. If the exponentials e(λ_k t) satisfy the
L² (Ingham/Beurling) lower bound on a slightly shorter interval I' = [-1/2+ρ, 1/2-ρ], take q_j in L²(I') with ∫q_j e(λ_k·) = δ_jk and
ψ_j = q_j * (e(-λ_j·)g), g a bump on [-ρ, ρ]: supported in I, ψ_j^(λ_k) = δ_jk exactly, |ψ_j^(y)| <= C|ĝ(y-λ_j)| rapidly decaying.
Then T = Σ_m G_m Σ_{j in J_m} (u_j/j) ψ_j has main part exactly u_k/k for arbitrary phases u, and the MPS error terms are as before.
Consequence at length 1: every 1-separated set with λ_{k+M} - λ_k >= γM, γ > 1 (upper density < 1 uniformly). To be checked in detail.

## Second round, constructor_A2.md (01:46-02:22 PT)
Positive-type windows centred away from 0, one-sided jumps at end points, symmetrization: Theorems 2-5 and Propositions 5, 6 (N138 is
equivalent to real coefficients). Ideas that failed on the way: two jumps at different centres harm each other by a relative O(1); dyadic
pieces of a jump with changing directions at an end point give a near-field logarithm; the length-2 dual folded at the end point has the
right real parts but imaginary parts ~ (log k)/k; splitting the main sum by the parity of the ranks does not reduce the dominance sum.

## Third round, constructor_A3.md (Idea 9 checked, 02:24-03:00 PT)
Idea 9 survives. **Theorem 7:** if the exponentials of Λ satisfy an L² (Ingham) lower bound with constant A on |t| <= T/2 - ρ, then the
MPS/Nazarov inequality holds on |t| <= T/2 for ALL complex coefficients, with an explicit c(T, ρ, A). Consequences: a short proof of
Nazarov's theorem (constant >= c_0(T-1)^3 as T -> 1; literature 15/2), a density version (D⁺ < T, via Kahane 1957, uniform over classes),
at length 1 every 1-separated set with #(Λ∩[x,x+R_0]) <= θR_0 (θ < 1 fixed), an explicit constant when gaps -> infinity (question of
Jaming-Kellay-Saba-Wang), and a combination with boundedly many lattice runs of the paper (Corollary E). Check: code_A/biorthogonal_dual_check.py.

**Idea 10 (exact biorthogonal functions on I itself, for dyadic chains with jumps not near 1/2; heuristic, 02:35-02:55 PT).** The L² step works
on I (Gram matrices, code_A/gram_dyadic.py), but the biorthogonal functions need not vanish at t = ±1/2; block l then leaks into every
later run in another coset by about |p_l(1/2)e(θ_m) - p_l(-1/2)| |G_l(1/2)|/λ_k, and the telescoping of the MPS damping bounds the sum over l
only by O(1/ε)/λ_k. Vanishing at the end points to the needed order conflicts with the local A_2 condition at junctions. **Fails; the end
points are again the obstacle**, in agreement with constructor_A2.md, §7.

**Idea 11 (positive, all coefficients; 03:05-03:15 PT).** One lattice coset with short defects. Let R = Λ ∩ (θ+Z) and S = Λ \ R, and let
the blocks of consecutive elements of S have at most K_0 elements. (1) The MPS dual F_R of the lattice part (integer frequencies, no
window) leaks onto S; the leakage t_k = F_R^(λ_k) has block ℓ² norms <= C 2^{-q/2}/ε (Bessel for the blocks q' >= q-1, a radial estimate at
t = 1/2 with the telescoping bound for q' <= q-2). (2) For S there are dual functions Ψ_j with frequencies in Z \ R, exactly orthogonal to R,
exactly biorthogonal to S, vanishing at t = ±1/2 (decay d^{-2}): Ψ_j^(y) = c sin(πy) Φ(y)/((y-λ_j)(y-m*)), Φ = Π(y-λ_i)/(y-m_i), with missing
integers m_i next to λ_i and bounded partial sums of m_i - λ_i; each defect block has one spare missing integer. (3) Subtract from F_R a
damped MPS sum of Ψ_j with targets t_k: this removes the leakage with errors O(1/r) without logarithm. Expected: c(K_0) for ALL complex
coefficients. To be written with full proof (constructor_A4.md).
**Outcome (03:30 PT):** survives; constructor_A4.md, Theorem 13 (criterion) and Corollary 14 (K_0 consecutive elements outside the coset at most;
constant independent of the number of runs). Numerics: code_A/lattice_defect_dual_check.py (without step (3) the errors exceed 1; with it
they are below 0.1).

**Idea 12 (the same for long defect blocks, e.g. the dyadic chains; 03:18-03:25 PT). Fails, critical.** For a long defect block the duals Ψ_λ
behave like a weighted Hilbert kernel with exponents -f and f-1 at the two ends of the block (f = shift). One of them is <= -1/2, so the ℓ²
bound fails (like L^{|f-1/2|}, logarithmically for f = 1/2; code_A/bessel_growth.py), although the sup norms stay bounded. In a chain the
decay needed for the low blocks asks for an accumulated exponent < -1/2, the ℓ² bound for one inside (-1/2, 1/2). For Z and 1/2+Z both
conditions are exactly critical (logarithms). A proof for the chains needs a cancellation beyond ℓ².
Numerics for this diagnosis (04:00 PT): with phases of modulus 1 chosen to maximize the norm, the synthesis b -> Σb_jΨ_j on one half-integer
block of length L has norm/√L = 1.46, 1.67, 1.86, 2.04 for L = 16, 64, 256, 1024 (jump 1/2; growth ~ log L), and for jump 1/4 it grows like
L^{1/4}; the leakage of the lattice dual composed with it grows in the same way (code_A/critical_growth.py). On the chains with jump 1/2 up to
N = 2046 the dual function of Theorem 13 still has errors <= 0.073 (code_A/critical_chain_check.py), so the logarithm is not visible at
these sizes; it is an asymptotic obstruction.
Heuristic reason (04:12 PT): near a jump-1/2 junction the pieces p_i of all scales are concentrated at t = ±1/2 like 2^{-i/2}|t∓1/2|^{-1/2}, so
for block l every shell |t∓1/2| ~ 2^{-k}, k <= l, contributes about ε2^{-l} to the error of the damping, and the contributions have the
same sign (both |p_i| and the transform of p_l carry the factor (-1)^n). Any majorant of |p_i| in the damping factor has the same
singularity, so changing the damping does not help. A new idea must create cancellation between shells or avoid damping near t = ±1/2.

## Fourth and fifth rounds (constructor_A4.md, constructor_A5.md; 03:05-04:12 PT)
**Idea 13 (positive; combine Theorem 13 with sparse blocks and with absorption; 03:33-04:10 PT). Survives.** The matching condition of Theorem
13 also holds when the defect blocks are long but sparse (one gap >= 1+η among any K consecutive gaps): choose floor or ceiling with a switching
rule that uses the free integers of the block (Theorem 16; it contains Corollary 10 of constructor_A3.md for length 1, without Kahane).
Boundedly many long runs in other cosets can be added: the dual function of the rest is O((1+log^+(r/d))/r) at their points (d = distance to
the lattice part), the logarithms are summable over one run, and the runs are protected by Corollary E (Theorem 18). What remains open for
N138 (Corollaries 17, 19): sets that, relative to every coset, contain unboundedly many long almost consecutive stretches outside it; the
first example is the dyadic chain with two cosets, where Theorem 13 is critical (Idea 12).

**Idea 14 (critical chains: clear a zone near each junction; 04:20-04:33 PT). Plan only, not a theorem.** Deleting O(1) points per dyadic distance
near a junction does not help (code_A/removed_points_test.py), deleting all points within distance δL does: then the L² constants depend on
log(1/δ) only (code_A/zone_test.py). With J junctions and δ = 1/J the deleted points can be absorbed by Ingham, which should give a loss
(log J)^C instead of J for dyadic chains with jumps 1/2. A uniform constant cannot come out of this. Details: NOTE_critical_chains.md.

**Side remark (04:33 PT; survey arXiv:2311.17714, Question 1).** The two-sided inequality Σ_{|k|<=N}|c_k|/(|k|+1) <= C∫_{|t|<=T/2}|Σc_ke(λ_kt)|dt
(1-separated λ_k with the sign of k, T > 1) is false: for λ_k = k and the Fejér coefficients c_k = 1-|k|/(N+1) the right-hand side is at most
CT and the left-hand side is ~ 2 log N. (This is the classical failure of Hardy's inequality for two-sided spectra.) With one-sided ranks from
either end the inequality holds, by reflection.

