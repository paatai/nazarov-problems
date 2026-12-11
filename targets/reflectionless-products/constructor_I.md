# Constructor I (ninth pass) — reflectionless-products (N060): statement (NS)

Curated by Paata Ivanisvili

Ninth pass, 2026-12-11. Version 2 (final for this pass; compute: at most 2 cores at nice 10, about 12 CPU-minutes). Tags: **[proved]**, **[conditional on X]**, **[numerical]**, **[failed]**,
**[heuristic]**. Everything in this file is UNAUDITED. Constants are not tracked (owner directive). Notation as in NOTE §2.1 and in
the paper (version 7): ν ≠ 0 is k-reflectionless, S = supp ν, A = atoms, A′ = Ā∖A, A″ = points of A′ that are limits of atoms
from both sides, ν^c = ν − Σ_{a∈A}ν({a})δ_a the non-atomic part, int S and ∂S = S∖int S the interior and boundary of S.

## 0. Summary

(NS) asks whether ν(A″) = 0 for every k-reflectionless ν. It is not decided here. Results:

1. **[proved] Proposition I.1 (boundary form of (NS)).** For every k-reflectionless ν that is not a single atom,
   ν|_{A″} = ν|_{A′} = ν|_{∂S∖A} = ν^c|_{∂S}. Hence (NS) holds iff the non-atomic part of every k-reflectionless measure is carried
   by int S (where, by Cor AC*, it is ρ dt with ρ continuous and positive). In particular a k-reflectionless measure with nowhere
   dense support that is not purely atomic is a counterexample to (NS); the atoms (one at an endpoint of every bounded gap) are then
   forced by Theorem T*, no ansatz is needed. The inputs are Theorem T*(iii) and Cor AC* only (two-pass); this re-proves
   Lemma Asecond (one-pass in the paper) from two-pass results.
2. **[proved] Theorem I.4 (limit criterion).** If, for a periodic Cantor scheme K_N ↓ K, there are 1-periodic k-reflectionless
   ν_N = ρ_N 1_{K_N} dt + (one atom in a fixed compact subinterval I_H of every hole H of level ≤ N), normalised by ν_N([0,1)) = 1,
   with ρ_N ≤ M and ∫_{[0,1)}ρ_N 1_{K_N} ≥ θ > 0 uniformly in N, then a vague limit ν is k-reflectionless with nowhere dense
   support and ν(A″ ∩ [0,1)) ≥ θ: (NS) fails. No energy bound is needed: in 1D the weak-limit step (constructor A, Lemma 2.5,
   hostile-audited) needs only uniform tails, which periodicity gives. Inputs: Lemma 2.5 (one pass; proof recalled in §3.1),
   Proposition I.1.
3. **Smallest missing lemma (Lemma C_unif, §4).** Existence of the finite-level ν_N of item 2 with the two uniform bounds; a one-step
   version (adding the level-(N+1) holes of relative size ε_{N+1} changes the density and the continuous mass by factors
   1 ± Cε_{N+1}) suffices when Σε_n < ∞. Even level 0 (one hole per period with its atom, Lemma slabatom) is numerical only.
4. **[numerical] §5.** An iterative computation of the levels N = 0,…,6 for g_0 = 0.25, ε_n = 0.2·0.7^{n−1} (Σε_n < ∞) and
   β ∈ {0.3, 0.5, 0.8}. Level 6 has 64 intervals and 64 atoms per period; the densities are Jacobi-type and the atoms have free
   positions.
   * The field is constant on the support up to a relative residual ≤ 9e−4 (≤ 1.1e−4 at d = 18). An independent mpmath check
     at level 2 gives ≤ 1.5e−7.
   * All densities and weights are positive, and sup ρ_N/mean ρ_N ≤ 1.32.
   * Each level multiplies the continuous mass by (1 − C_β ε_N), with C_β ≈ 1.15 / 1.27 / 1.5 stable in N. At β = 0.5 the
     continuous mass is 0.701, 0.526, 0.431, 0.377, 0.344, 0.323, 0.309 for N = 0,…,6.
   * The weights of the level-0 and level-1 atoms are stable to 5 digits.

   This is evidence for Lemma C_unif, hence against (NS) [numerical; evidence only].

## 1. Cited results, exact hypotheses, status

Standing: ν ≠ 0 locally finite, 1D restricted growth ∫(1+|t|)^{−1−β}dν < ∞, k-reflectionless in the sense of NOTE §2.1.

* **Theorem T*(iii)** (paper, Thm T*; constructor G Theorem 4.1 / Cor 4.2). If ν is not a single atom and (a,b) is a bounded
  component of ℝ∖S, then ν({a}) > 0 or ν({b}) > 0. Status: two-pass (seventh-pass verdict, AUDIT.md: blind R2).
* **Cor AC*** (paper; constructor G Theorem 5.2). An open interval J ⊂ S contains no atom; ν|_J = ρ dt with ρ continuous and
  positive on J. Status: two-pass (seventh-pass verdict, AUDIT.md: blind R3).
* **Theorem IP*** (paper; constructor G Thm 3.1). Every atom is an isolated point of S. Status: two-pass. (Used only in remarks.)
* **Lemma 2.5 (weak limits)** (constructor A §2.4). If ν_n → ν vaguely, all ν_n are k-reflectionless and
  lim_{T→∞} sup_n ∫_{|t|>T}|t|^{−1−β}dν_n = 0, then ν is k-reflectionless. Status: VALID in the hostile audit of pass 1
  (AUDIT.md, "Lemmas 2.0–2.5"); not blind-reconstructed. Its proof is recalled in §3.1.

## 2. The boundary form of (NS)

**Lemma I.0 [proved].** Let ν be k-reflectionless and not a single atom. Let x ∈ ∂S be such that x is not an endpoint of a
component of ℝ∖S and not an endpoint of a component of int S. Then every interval (x, x+r) and every interval (x−r, x), r > 0,
contains an atom of ν.

*Proof.* Right side. **Claim:** for every r > 0, (x, x+r) ⊄ S. Otherwise (x,x+r) is an open subset of S, hence of int S, and lies
in one component (c,d) of int S with c ≤ x. If c < x then x ∈ (c,d) ⊂ int S, contradicting x ∈ ∂S; if c = x, x is an endpoint
of a component of int S, excluded.
Fix r > 0. By the claim there is y_1 ∈ (x,x+r)∖S; let (a_1,b_1) be the component of ℝ∖S containing y_1. Since x ∈ S and x < y_1,
a_1 ≥ x, and a_1 ≠ x because x is not an endpoint of a component of ℝ∖S; so x < a_1 < y_1 < x+r and a_1 ∈ S. By the claim with
r replaced by a_1 − x there is y_2 ∈ (x,a_1)∖S; let (a_2,b_2) be the component of ℝ∖S containing y_2. As before x < a_2, and
b_2 ≤ a_1 because a_1 ∈ S and a_1 > y_2. So (a_2,b_2) is a bounded component of ℝ∖S with both endpoints in (x, a_1] ⊂ (x,x+r).
By Theorem T*(iii) one of a_2, b_2 is an atom. Left side: the same argument with the order reversed (the claim, the choice of the
gaps and Theorem T*(iii) are symmetric under t ↦ −t). □

**Proposition I.1 [proved].** Let ν be k-reflectionless and not a single atom. Then
  A″ ⊂ A′ ⊂ ∂S∖A, and (∂S∖A)∖A″ is countable and ν-null.
Consequently ν|_{A″} = ν|_{A′} = ν|_{∂S∖A} = ν^c|_{∂S}, and in particular ν(A″) = ν(A′) = ν^c(∂S).

*Proof.* A″ ⊂ A′ by definition, and A′ ∩ A = ∅. Ā ⊂ S since A ⊂ S and S is closed. If x ∈ int S, some open interval J ∋ x lies in
S, and by Cor AC* J contains no atom; so x ∉ Ā. Hence A′ ⊂ S∖int S = ∂S, and A′ ⊂ ∂S∖A.
Let E_1 be the set of (finite) endpoints of components of ℝ∖S and E_2 the set of endpoints of components of int S; both are
countable (each component contributes at most two points, and there are countably many components of an open subset of ℝ). By
Lemma I.0 every x ∈ ∂S∖(E_1 ∪ E_2 ∪ A) is a limit of atoms from both sides and is not an atom, so it lies in A″. Thus
(∂S∖A)∖A″ ⊂ (E_1 ∪ E_2)∖A, a countable set of points that are not atoms, hence ν-null. The identities of measures follow, and
ν|_{∂S∖A} = ν^c|_{∂S} because ν and ν^c agree on sets disjoint from A and ν^c(A) = 0 (A is countable and ν^c has no atoms). □

**Corollary I.2 [proved].** (a) (NS) ⟺ for every k-reflectionless ν, ν^c(∂S) = 0 ⟺ ν^c = ρ 1_{int S} dt with ρ as in Cor AC*.
(b) If S is nowhere dense, ν(A″) = ν^c(ℝ); so (NS) restricted to nowhere dense supports says "purely atomic".
(c) A k-reflectionless ν that is not purely atomic and whose support has empty interior violates (NS).
(d) ν(A′) = ν(A″) (Lemma Asecond of the paper), now from two-pass inputs only.

*Proof.* (a) By Proposition I.1, ν(A″) = 0 ⟺ ν^c(∂S) = 0, and ν^c is carried by int S ∪ ∂S = S; on int S, ν = ρ dt by Cor AC*.
(b) ∂S = S, so ν(A″) = ν^c(S) = ν^c(ℝ). (c) By (b), ν(A″) = ν^c(ℝ) > 0; ν is not a single atom since it is not purely atomic.
(d) Proposition I.1. □

*Remarks.* (1) Proposition I.1 does not use (H1), Theorem fieldS or the structure corollary (Cor structureH1free); it reproduces
the "ν|_{S∖int S} lives on A′ plus atoms" part of the latter from Cor AC* and Theorem T*(iii) alone. (2) By Cor perfect
(one-pass), a k-reflectionless measure whose support has no isolated points is b m_1 or b(t−p)_±^{β/2}dt, so a counterexample must
have atoms; Lemma I.0 shows they accumulate (two-sidedly) at ν^c-almost every point of ∂S.

## 3. Reduction of a counterexample to finite levels

### 3.1 The weak-limit lemma (recalled)

Lemma 2.5 of constructor A (§1) with its proof: put g_n = g − c_n e with ∫g dν = 0, e ∈ Lip_0, e ≥ 0, ∫e dν = 1,
c_n = ∫g dν_n / ∫e dν_n → 0, and ψ ∈ Lip_0 with ψ ≡ 1 near supp g ∪ supp e. Then 0 = ℓ_{ν_n}(g_n) = B_{ν_n}(g_n,ψ) +
∫k(g_nν_n)(1−ψ)dν_n. The integrand of B_{ν_n}(g_n,ψ), extended by 0 on the diagonal, is continuous on ℝ² (it is
O(|t−τ|^{1−β}), so excluding the diagonal costs nothing even when ν_n has atoms), supported in a fixed compact set and converges
uniformly; ν_n × ν_n → ν × ν vaguely (products of test functions, Stone–Weierstrass, uniform local mass bounds). On
supp(1−ψ), k(g_nν_n) → k(gν) locally uniformly with the uniform bound C(1+|t|)^{−1−β}; with the uniform tails this gives
convergence of the second term. Hence ℓ_ν(g) = 0. [one pass + this re-reading; I found no gap.]

### 3.2 The Cantor scheme

**Setting.** K_0 ⊃ K_1 ⊃ … are closed 1-periodic sets. Each K_N is a locally finite union of nondegenerate closed intervals, and
ℝ∖K_N is the disjoint union of the open intervals H ("holes") of level ≤ N. A hole of level n is a component of ℝ∖K_n contained
in K_{n−1} (n ≥ 1; level 0: the components of ℝ∖K_0). K = ∩_N K_N, and we assume that the maximal length of a component of K_N
tends to 0, so that K has empty interior. For each hole H a compact interval I_H ⊂ H is fixed, with I_{H+1} = I_H + 1.

**Theorem I.4 [proved; inputs Lemma 2.5 (one pass) and Proposition I.1].** Suppose that for every N ≥ 0 there is a 1-periodic
k-reflectionless measure ν_N with ν_N([0,1)) = 1 of the form
  ν_N = ρ_N 1_{K_N} dt + Σ_{level(H) ≤ N} w_H^{(N)} δ_{p_H^{(N)}},   p_H^{(N)} ∈ I_H, w_H^{(N)} ≥ 0,
and that there are M < ∞ and θ > 0 with (a) 0 ≤ ρ_N ≤ M on K_N and (b) ∫_{[0,1)∩K_N} ρ_N dt ≥ θ, for all N. Then a subsequence
converges vaguely to a 1-periodic k-reflectionless ν with ν([0,1)) = 1, whose support S has empty interior, and
  ν(A″ ∩ [0,1)) ≥ θ.
In particular (NS) fails, and m_1(K ∩ [0,1)) ≥ θ/M.

*Proof.* (1) *Compactness.* For an interval I, periodicity gives ν_N(I) ≤ |I| + 2. So (ν_N) and (μ_N), μ_N := ρ_N 1_{K_N} dt ≤ ν_N,
are vaguely relatively compact; pass to a subsequence with ν_N → ν and μ_N → μ vaguely; then α_N := ν_N − μ_N → α := ν − μ ≥ 0.
Translation by 1 is vaguely continuous, so ν, μ are 1-periodic. Let ψ(t) = (1−|t|)_+; Σ_m ψ(t−m) ≡ 1, so for every 1-periodic
measure λ, ∫ψ dλ = ∫_{[0,1)} Σ_m ψ(t+m) dλ(t) = λ([0,1)). As ψ ∈ C_c, ν([0,1)) = lim ∫ψ dν_N = 1 and
μ([0,1)) = lim μ_N([0,1)) ≥ θ.
(2) *Reflectionless.* For T ≥ 2, ∫_{|t|>T}|t|^{−1−β}dν_N ≤ Σ_{m ≥ ⌊T⌋} (ν_N([m,m+1)) + ν_N([−m−1,−m))) m^{−1−β}
= 2Σ_{m≥⌊T⌋} m^{−1−β}, uniformly in N and → 0. By Lemma 2.5, ν is k-reflectionless. It is not a single atom (it is periodic and
nonzero).
(3) *The density part.* For φ ∈ C_c, φ ≥ 0: ∫φ dμ = lim ∫φ ρ_N 1_{K_N} dt ≤ M∫φ dt; so μ ≤ M m_1, μ = f dt with 0 ≤ f ≤ M. If
φ ∈ C_c(ℝ∖K_n), then ∫φ dμ_N = 0 for N ≥ n (μ_N is carried by K_N ⊂ K_n); so μ(ℝ∖K_n) = 0 for all n and μ(ℝ∖K) = 0.
(4) *The holes.* Fix a hole H. For N ≥ level(H), H is a component of ℝ∖K_N and contains exactly one of the atoms of ν_N, so
ν_N|_H = w_H^{(N)} δ_{p_H^{(N)}} with p_H^{(N)} ∈ I_H and w_H^{(N)} ≤ |H| + 2. The set {wδ_p : 0 ≤ w ≤ |H|+2, p ∈ I_H} is vaguely
closed in the measures on H (continuous image of a compact set), and ν_N|_H → ν|_H vaguely on H. Hence ν|_H = w_H δ_{p_H} with
w_H ≥ 0, p_H ∈ I_H.
(5) *The support.* ℝ = K ∪ ⋃_H H (disjoint). Let P = {p_H : w_H > 0}. By (4), ν is carried by K ∪ P. The set K ∪ P is closed: if
p_{H_j} → y with infinitely many distinct holes H_j, then |H_j| → 0 (each period contains finitely many holes of length ≥ δ, since
K_N is a locally finite union of intervals and the holes of level n lie in K_{n−1}), the endpoints of H_j lie in K and converge to
y, so y ∈ K. Hence S ⊂ K ∪ P. If an open interval J were contained in K ∪ P, then J ⊄ K (int K = ∅), so J ∩ H ≠ ∅ for some hole H,
and the nonempty open set J ∩ H would lie in (K ∪ P) ∩ H ⊂ {p_H}, impossible. So int S = ∅ and ∂S = S.
(6) *Conclusion.* By Proposition I.1, ν|_{A″} = ν|_{S∖A}. Since μ ≤ ν, μ(ℝ∖S) = 0; since A is countable and μ ≪ m_1, μ(A) = 0.
Hence ν(A″ ∩ [0,1)) = ν((S∖A) ∩ [0,1)) ≥ μ([0,1)∖A) = μ([0,1)) ≥ θ. Finally θ ≤ μ([0,1)) = ∫_{[0,1)∩K} f ≤ M m_1(K∩[0,1)). □

*Remarks.* (1) No energy bound, no (H1) and no control of the atoms of high level are needed: atoms of small holes may accumulate
onto K in the limit; this only adds to ν|_K. (2) Hypothesis (a) is what keeps the continuous mass from concentrating into atoms of
the limit; without it one only gets ν(K) ≥ θ, and ν|_K could a priori be purely atomic (atoms of ν on K would then be isolated
points of S by Theorem IP*). (3) The positions p_H^{(N)} may move with N; only p_H^{(N)} ∈ I_H is required. (4) The same proof
works with the period replaced by any uniform tail bound and any closed nowhere dense K with holes of the stated structure.

## 4. What is missing

**Lemma C_unif (missing; the smallest missing statement).** For a periodic Cantor scheme as in §3.2 with Σ_n ε_n < ∞ (ε_n the
maximal ratio |H|/|parent component| at level n) and I_H = middle third of H, the measures ν_N of Theorem I.4 exist and satisfy
(a) and (b) uniformly in N.

A sufficient one-step form (Lemma C⁺, missing): there are ε_* = ε_*(β, g_0) > 0 and C = C(β) such that if ε_{N+1} ≤ ε_* and ν_N
exists, then ν_{N+1} exists with sup ρ_{N+1} ≤ (1 + Cε_{N+1}) sup ρ_N and ν_{N+1}^c([0,1)) ≥ (1 − Cε_{N+1}) ν_N^c([0,1)), together
with ν_0 (level 0). Iterating, M ≤ M_0 ∏(1 + Cε_n) < ∞ and θ ≥ θ_0 ∏(1 − Cε_n) > 0, so Theorem I.4 applies.

Status of the pieces: level 0 (one hole per period with one atom) is Lemma slabatom of the paper, whose existence is numerical only;
the rigorous constructions with gaps in the paper (Theorems IA, AH(b), Z(ii): contraction plus intermediate value arguments) treat
one or two gaps next to a half-line. The linear part of Lemma C⁺ (given the support and atom positions, the density on K_{N+1} is
determined by σ-harmonicity, Cor AC*/lem:weyl, and the weights by 2·#holes − 1 linear conditions per period) is standard; the
missing points are positivity, the edge regularity (no t^{σ−1} layers), and the dependence of the atom positions on the data
(implicit function theorem in a space with uniform multiscale bounds).

## 5. Numerical iterative construction [numerical; evidence only]

### 5.1 Model and method (`code_I/multi.py`)

Period 1; scheme of §3.2 with central holes: the level-0 hole has length g_0 and centre 1/2, so K_0 = [−a_0,a_0] + ℤ,
a_0 = (1−g_0)/2; at level n every component of K_{n−1}, of length L, loses its central open subinterval of length ε_n L.
K_N has 2^N components and 2^N holes per period. Ansatz:
ν_N = Σ_i ρ_i(t) 1_{J_i} dt + Σ_H w_H δ_{p_H}, with ρ_i(t) = (1−u²)^{β/2} Σ_{k≤d} c_{ik} T_k(u), u = (t − m_i)/h_i, on each
component J_i = [m_i − h_i, m_i + h_i]. This edge behaviour excludes the t^{σ−1} layers (lem:defect). The measure has a bounded
density near K_N and isolated atoms, so (H1) holds, and by lem:pointwise ν_N is reflectionless iff W = const on ⋃J_i and at the
atoms. The configuration is symmetric under t ↦ −t, so W is odd, the constant is 0, and the level-0 and level-1 atoms sit at 1/2
and 0. The atoms of level ≥ 2 have free positions (2^{N−1} − 1 unknowns after symmetry).
The periodic kernel Φ_1(y) = ζ(β,{y}) − ζ(β,1−{y}) is evaluated by Euler–Maclaurin (error ≤ 7e−10 against mpmath). The basis
fields are computed by Gauss–Jacobi quadrature (200 nodes) for the regular part, plus the exact polynomial free field
∫_{−1}^1 k(ξ−u)(1−u²)^{β/2}T_k(u)du (a polynomial of degree k+1, Remark poly), tabulated once (fit error ≤ 3e−15).
Unknowns c_{ik}, w_H are solved by least squares from W = 0 at 2(d+1) Chebyshev points per component, W = 0 at the atoms, and
ν_N([0,1)) = 1. Positions are solved by variable projection (Gauss–Newton). A posteriori checks: relative residual
max|W|/max|atomic part of W| on 41 validation points per component and at the atoms; positivity of Σ_k c_{ik}T_k on an
801-point grid and of the weights.

Runs: g_0 = 0.25, ε_n = 0.2·0.7^{n−1} (Σε_n < ∞, |K| = 0.75∏(1−ε_n) ≈ 0.369), N = 0,…,6, d = 12, β ∈ {0.3, 0.5, 0.8}:
`OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -W ignore code_I/multi.py β 0.25 12 0.2 0.14 0.098 0.0686 0.048 0.0336`
→ `code_I/run_bβ.out` (about 2 minutes per β). Control run d = 18, β = 0.8 → `code_I/run_b0.8_d18.out`.

### 5.2 Results

Continuous mass ν_N^c([0,1)) (total mass 1 per period), with |K_N| = 0.75, 0.6, 0.516, 0.4654, 0.4335, 0.4127, 0.3988 for
N = 0,…,6:

| β | N=0 | 1 | 2 | 3 | 4 | 5 | 6 | max rel. residual | sup ρ_N / mean ρ_N (N=0 → 6) |
|---|---|---|---|---|---|---|---|---|---|
| 0.3 | 0.7237 | 0.5594 | 0.4689 | 0.4157 | 0.3828 | 0.3618 | 0.3479 | 1.3e−5 | 1.030 → 1.102 |
| 0.5 | 0.7014 | 0.5261 | 0.4313 | 0.3768 | 0.3437 | 0.3228 | 0.3092 | 8.3e−5 | 1.053 → 1.182 |
| 0.8 | 0.6573 | 0.4639 | 0.3641 | 0.3089 | 0.2765 | 0.2565 | 0.2436 | 8.9e−4 (d=18: 1.1e−4) | 1.093 → 1.318 |

* **Positivity.** At every level all weights are positive and Σ_k c_{ik}T_k > 0. The minimum of Σ_k c_{ik}T_k decreases by the
  factor 0.90 / 0.84 / 0.76 per level, which is 2^{−σ} for σ = 0.15 / 0.25 / 0.4. This is the scale effect of the normalisation:
  on a small component next to a much larger hole, the density is ≈ C(dist/L_big)^σ, so in local coordinates
  Σc_kT_k ≈ (L_N/L_big)^σ, and L_N roughly halves per level. It is not a loss of positivity.
* **One-step factors (Lemma C⁺).** (ν^c_{N−1} − ν^c_N)/(ε_N ν^c_{N−1}) for N = 2,…,6 is
  1.155 1.158 1.152 1.145 1.139 (β = 0.3), 1.286 1.290 1.280 1.267 1.256 (β = 0.5) and 1.537 1.546 1.530 1.510 1.491 (β = 0.8).
  So ν^c_N = ν^c_{N−1}(1 − C_β ε_N) with C_β ≈ 1.15 / 1.27 / 1.5, stable in N. The increments of sup ρ_N/mean ρ_N are roughly
  proportional to ε_N as well (β = 0.8: 0.046 0.045 0.051 0.036 0.028 0.021). Extrapolating with these factors gives continuous
  masses ≈ 0.32 / 0.28 / 0.22 and sup ρ/mean ≈ 1.12 / 1.20 / 1.37 as N → ∞ [heuristic extrapolation].
* **Convergence of the measures.** The weight of the level-0 atom is 0.29855, 0.29719, 0.29686, 0.29678, 0.29677, 0.29676,
  0.29676 (β = 0.5, N = 0,…,6), and that of the level-1 atom is 0.17674 → 0.17640. The relative offset of the level-2 atom is
  −1.11e−3 at every N ≥ 2. All offsets satisfy |p_H − mid H|/|H| ≤ 7.4e−3, so the atoms stay in the middle third. At N = 6 the
  ratios w_H/(mean ρ · |H|), averaged over level 0,…,6, are 1.26 … 1.14 (β = 0.3), 1.53 … 1.27 (β = 0.5) and 2.20 … 1.52
  (β = 0.8).
* **Resolution.** d = 18 against d = 12 (β = 0.8, N = 6): continuous mass 0.243608 vs 0.243605, sup ρ/mean 1.3167 vs 1.3184,
  residual 1.1e−4 vs 8.9e−4.

### 5.3 Independent checks

* Level 0 against constructor H's independent code (`code_H/gap_scaling.out`, slab + atom, n = 8). At g = 0.1,
  w/(ρ̄g) = 1.11954 / 1.22477 / 1.44707 here against 1.11946 / 1.22467 / 1.44700 there (β = 0.3 / 0.5 / 0.8).
* `code_I/check_bruteforce.py` recomputes the field of the solved level-2 configuration (β = 0.5) with mpmath Hurwitz zeta and
  adaptive quadrature. |W|/scale at four random support points: 1.4e−7, 1.5e−7, 2.3e−8, 1.8e−8; at the four atoms ≤ 1e−11;
  inside a level-2 hole, 0.047 (control).

### 5.4 Reading

The computed ν_N satisfy, to the stated accuracy, the hypotheses of Theorem I.4 for N ≤ 6: one atom per hole inside the middle
third, ρ_N ≤ 1.4 (mean ρ ≤ 1), continuous mass ≥ 0.24. The per-level changes follow the one-step law of Lemma C⁺ with
Σε_n < ∞. This is the iterative numerical construction asked for: the field converges to a constant on the supports, and the
mass of the limit on K (the future A″, by Theorem I.4 and Proposition I.1) stays ≈ 0.22–0.32 per period. It is evidence that
(NS) is false, not a proof. Limits of the evidence: only seven levels; one scheme (central holes, ε_n = 0.2·0.7^{n−1}); a
symmetric ansatz; positivity checked on grids.

## 6. Failed or abandoned routes

* **[failed] Variational construction.** Atoms are saddle points of the energy (V(p_H) < V(u_H), V(p_H) < V(v_H) in the notation
  of constructor H §5), and support-constrained energy minimisers carry t^{σ−1} edge layers, which are not reflectionless
  (lem:defect). So no minimisation principle produces ν_N.
* **[failed, as a route] Discrete periodic approximations.** For prescribed atom positions in a period, the equilibrium equations
  E(q_i) = λ are linear in the weights with an antisymmetric matrix (Φ_1 odd), so a solution exists for generic positions (even
  number of atoms), but positivity is not controlled. The hole-atom positions are not visible in the linear problem: wrong
  positions produce boundary layers or negative weights near hole edges. Not pursued.
* **[not reached] Rigorous level 0.** One hole per period with its atom (Lemma slabatom) would follow from a perturbation of m_1
  as g_0 → 0 around the single-hole problem on the line. In that problem the atom sits at the centre by symmetry; the density is
  w·c_β(x²−1)^σ/|x| plus b·P_x(the σ-stable process never hits [−1,1]); W is odd and constant on (1,∞) by σ-harmonicity, so
  one linear relation fixes w/b, and positivity of w/b is the point to check (the analogue of Theorem J). Not carried out.
* **[not reached] NS for singular ν^c|_{∂S}.** Proposition I.1 reduces (NS) to ν^c(∂S) = 0. Proving that ν^c|_{∂S} is at least
  absolutely continuous seemed plausible via the inverse relation ν − b m_1 = C·(sign(x)|x|^{β−2}) ∗ ((W − c)1_{ℝ∖S}). Here
  W − c has a fixed sign in a gap with exactly one atom endpoint (lem:gap and Theorem T*). No proof was found.

## 7. Ledger

| item | statement | tag | inputs (status) |
|---|---|---|---|
| Lemma I.0 | ∂S points that are not endpoints of gaps or of components of int S are two-sided limits of atoms | [proved] | T*(iii) (two-pass) |
| Prop I.1 | ν\|_{A″} = ν\|_{A′} = ν\|_{∂S∖A} = ν^c\|_{∂S} | [proved] | Lemma I.0, Cor AC* (two-pass) |
| Cor I.2 | (NS) ⟺ ν^c(∂S) = 0 for all k-reflectionless ν; nowhere dense support + not purely atomic ⟹ counterexample; Lemma Asecond re-proved | [proved] | Prop I.1 |
| Thm I.4 | uniform finite-level periodic Cantor configurations (density ≤ M, continuous mass ≥ θ, atoms in fixed I_H) ⟹ (NS) fails | [proved] | Lemma 2.5 of constructor A (one pass, hostile; re-read here), Prop I.1 |
| Lemma C_unif / C⁺ | existence of the finite levels with uniform bounds | missing | — |
| (NS) false | via Thm I.4 | [conditional on Lemma C_unif] | — |
| §5 | levels N ≤ 6, three β, uniform bounds, one-step factors 1 − C_βε_N | [numerical] | code_I/multi.py, run_b*.out, check_bruteforce.py |
| §6 | variational and discrete routes; rigorous level 0; NS for singular parts | [failed] / not reached | — |
