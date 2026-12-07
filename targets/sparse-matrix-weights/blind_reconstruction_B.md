# Blind reconstruction B — level 1

Role: independent referee, BLIND RECONSTRUCTOR, **level 1** (only hypotheses + claimed conclusion given).
Blindness: no other file of `targets/sparse-matrix-weights/` was opened, read, grepped or listed; no `STATE.md`, `PROGRESS.md`
or git history about this target was read. Sources allowed: `problems/N031-*/problem.tex`, `data/src/P114/main.tex`,
literature (Domelevo–Petermichl, arXiv:2611.29784; Domelevo–Petermichl–Treil–Volberg, arXiv:2402.06961).

## Setting
Dyadic intervals 𝒟 of [0,1); S ⊂ 𝒟 is ½-sparse if each I ∈ S contains E_I with |E_I| ≥ ½|I|, the E_I pairwise disjoint.
L_S f = Σ_{I∈S} ⟨f⟩_I 1_I acts coordinatewise on ℂ^d-valued f. W a d×d matrix weight, V = W^{-1},
[W]^{dy}_{A₂} = sup_{I∈𝒟} ‖⟨W⟩_I^{1/2}⟨V⟩_I^{1/2}‖², ‖f‖²_{L²(W)} = ∫⟨Wf,f⟩.
Known: sup_S ‖L_S ⊗ I_d‖_{L²(W)} ≲ [W]^{3/2} and ≳ [W].

## Claim to reconstruct (level 1)
For d = 3 (hence for every d ≥ 3), there are an absolute c > 0 and, for every large Q, a 3×3 matrix weight W on [0,1) with
[W]^{dy}_{A₂} ≤ Q and a ½-sparse family S such that ‖L_S ⊗ I₃‖_{L²(W)→L²(W)} ≥ c·Q^{3/2}.

## Log of completed steps
(started 2026-12-07 11:50 UTC)

- Step 0: file created; reading sources.
- Step 1 (11:58): read `problem.tex` and the source of arXiv:2611.29784 (an unrefereed 2026 preprint of Domelevo–Petermichl,
  "DP" below; copy in /tmp only). DP §4 ("The alternating multiplier in matrix size three", proof of their Theorem 2) builds a
  3×3 weight on the two-continuing-grandchildren tree with test vectors f = Ve₁ = p(1,b,b²/2)ᵗ, g = We₃ = p(b²/2,−b,1)ᵗ.
  Plan: take S = the active intervals of that tree. Key identity (mine, elementary): for EVERY interval I,
  ⟨f⟩_I·⟨g⟩_I = ⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I² ≥ 0 (Cauchy–Schwarz), so every term of ⟨L_S f, g⟩ = Σ_{I∈S}|I|⟨f⟩_I·⟨g⟩_I is ≥ 0
  and no cancellation can occur. Remaining work: re-verify DP's weight, A₂ bound over all dyadic intervals with explicit
  constants, the size of the sum, and numerics.
- Step 2 (12:15): numerics on the finite model (code in `code_blindB/`): brute force over ALL dyadic intervals for N = 2..6
  (`model.py`) and an exact 3×3 self-similarity recursion for large N (`recursion.py`, agrees with brute force to 1e-15).
  The pairing equals my closed formula exactly; every term is > 0; ‖f‖²_{L²(W)} = ‖g‖²_{L²(V)} = p_{[0,1)}.
- Step 3 (12:25): exact operator norms by Lanczos (`opnorm.py`, checked against dense SVD for N ≤ 5 in `check2.py`):
  ‖L_S ⊗ I₃‖/[W]^{3/2} ∈ [0.142, 0.146] for N = 2..13. `check2.py` also confirms the closed form of tr(⟨W⟩_J⟨V⟩_J) used
  below and the explicit upper bound (Lemma 6). Now writing the proof.
- Step 4 (12:45): full proof written (sections 0–7 below). All constants explicit.
- Step 5 (12:55): exact symbolic check (`code_blindB/symbolic.py`, sympy) of V = W^{−1}, det W = 1, the quadratic form,
  Ve₁ = p(1,b,b²/2)ᵗ, We₃ = p(b²/2,−b,1)ᵗ, V₁₁ = W₃₃ = p, the trace formula (Lemma 4.1), the positivity identity
  (Lemma 3.1), and the shift/scaling similarities used by `recursion.py`. All true.

---

## 0. Result reconstructed

**Theorem.** Let N ≥ 2 be an integer. There are a real symmetric 3×3 matrix weight W = W_N on [0,1), constant on each of
3·2^N − 2 dyadic intervals partitioning [0,1), and a ½-sparse family S = S_N ⊂ 𝒟 with |S| = 2^N − 1, such that

1. [W]^{dy}_{A₂} ≤ 48 N, and [W]^{dy}_{A₂} ≤ 16 N if N ≥ 100;
2. ‖L_S ⊗ I₃‖_{L²(W)→L²(W)} ≥ N^{5/2} / (6(N+2)) ≥ N^{3/2}/12.

**Corollary (the claim).** For every Q ≥ 96 there are W, S as above with [W]^{dy}_{A₂} ≤ Q and
‖L_S ⊗ I₃‖_{L²(W)} ≥ Q^{3/2}/11288. For Q ≥ 1600 the constant improves to 1/400. For d ≥ 3, W ⊕ I_{d−3} gives the
same bounds for L_S ⊗ I_d.

W is the weight of Domelevo–Petermichl, arXiv:2611.29784v1, §4 ("The alternating multiplier in matrix size three"),
which they use for a martingale multiplier. S (the active intervals of their tree) and the positivity identity
(Lemma 3.1) that makes the argument work for the positive operator L_S are my additions. I re-prove every property of W
used below, with explicit constants (DP give none).

## 1. Construction

Fix an integer N ≥ 2. For a dyadic interval I = [a, a+ℓ) let I₋ = [a, a+ℓ/2), I₊ = [a+ℓ/2, a+ℓ), η_I = 1_{I₊} − 1_{I₋}.
Call X(I) = {[a, a+ℓ/4), [a+ℓ/2, a+3ℓ/4)} the *exiting quarters* of I (left child of each half) and
C(I) = {[a+ℓ/4, a+ℓ/2), [a+3ℓ/4, a+ℓ)} its *continuing quarters* (right child of each half).

* Active intervals: 𝓘₀ = {[0,1)}, and 𝓘_{j+1} = ⋃_{I∈𝓘_j} C(I) for 0 ≤ j < N. So 𝓘_j has 2^j members, each of
  length 4^{−j} (generation 2j), total length 2^{−j}.
* Terminal cells: 𝒯 = ⋃_{j<N} ⋃_{I∈𝓘_j} X(I) ∪ 𝓘_N.
* p := 2^j/√N on each member of X(I), I ∈ 𝓘_j, j < N; and p := 2^N/√N on each member of 𝓘_N.
* b := Σ_{j=0}^{N−1} 2^{−j/2} Σ_{I∈𝓘_j} η_I.
* M(t) := [[1,0,0],[−t,1,0],[t²/2,−t,1]] = exp(−tE) with E = e₂e₁ᵗ + e₃e₂ᵗ, E³ = 0. Hence M(s)M(t) = M(s+t) and
  M(t)^{−1} = M(−t). Let Δ(r) := diag(1/r, 1, r).
* W := M(b)ᵗ Δ(p) M(b), i.e. ⟨Wz,z⟩ = z₁²/p + (z₂ − b z₁)² + p (z₃ − b z₂ + ½ b² z₁)² (DP's quadratic form), and
  V := W^{−1} = M(−b) Δ(1/p) M(−b)ᵗ. det W = 1.
* S := 𝓘₀ ∪ 𝓘₁ ∪ ⋯ ∪ 𝓘_{N−1}.

## 2. Facts about the tree

**(T1) Nesting.** Members of one 𝓘_j are pairwise disjoint. If I ∈ 𝓘_j, A ∈ 𝓘_k, k > j and A ∩ I ≠ ∅, then A is
contained in a member of C(I). *Proof.* Induction on k: A is a continuing quarter of some A' ∈ 𝓘_{k−1} with
A' ∩ I ≠ ∅; if k−1 = j then A' = I (disjointness at level j), otherwise A' lies in a member of C(I) by induction. ∎

**(T2) Partition and masses.** For 0 ≤ k ≤ N, [0,1) is the disjoint union of the exiting quarters of the members of
𝓘₀,…,𝓘_{k−1} and the members of 𝓘_k (induction; each I is the disjoint union of its four quarters X(I) ∪ C(I)).
In particular 𝒯 partitions [0,1). Inside I ∈ 𝓘_j the members of 𝓘_{j+r} are 2^r intervals of length 4^{−r}|I|; their
exiting quarters have total length 2^{−r−1}|I| (0 ≤ r ≤ N−j−1), and the members of 𝓘_N inside I have total length
2^{−(N−j)}|I|.

**(T3) W is a step weight.** A terminal cell T contains no member of S (for T ∈ X(I'), a member of S inside I' other
than I' lies in a member of C(I') by (T1); members of 𝓘_N are shorter than every member of S), and T has even
generation while halves of members of S have odd generation. So if T meets I ∈ S, then T lies in one quarter of I, where
η_I is constant. Hence b, p, W, V are constant on each of the 3·2^N − 2 terminal cells, with positive definite real
symmetric values; W, V ∈ L^∞, so W is a matrix weight. Likewise, if A ∈ S and A ⊊ I ∈ S, then A lies in a member of
C(I) (by (T1)), hence in one half of I, and η_I is constant on A.

**(T4) Averages of p.** For I ∈ 𝓘_j, 0 ≤ j ≤ N: p_I := ⟨p⟩_I = (2^j/√N)(1 + (N−j)/2). In particular
∫₀¹ p = (N+2)/(2√N). *Proof.* By (T2): Σ_{r=0}^{N−j−1} 2^{−r−1}·2^{j+r}/√N + 2^{−(N−j)}·2^N/√N. ∎
(This is DP's formula for p_I.)

**(T5) Equal masses of halves.** For K ∈ 𝓘_k, k < N: ∫_{K₋} p = ∫_{K₊} p, i.e. ∫_K p η_K = 0. *Proof.* Each half of K is
an exiting quarter (where p = 2^k/√N) plus one member A of 𝓘_{k+1}, and ∫_A p = |A| p_A does not depend on the half, by
(T4). ∎

**(T6) Sparseness.** For I ∈ S let E_I := ⋃X(I). Then |E_I| = ½|I| and the sets E_I, I ∈ S, are pairwise disjoint.
*Proof.* If I ≠ I' ∈ S meet, they are in different 𝓘_j's (T1), say I' ⊊ I; then I' lies in a member of C(I), and
E_{I'} ⊆ I' is disjoint from E_I ⊆ I ∖ ⋃C(I). ∎ So S is ½-sparse.

**(T7) Self-similarity.** For n ≥ 0 run the same construction on [0,1) with n steps, and let P_n := 2^k on the exiting
quarters of its step-k active intervals (k < n), P_n := 2^n on its step-n intervals,
β_n := Σ_{k<n} 2^{−k/2} Σ_{A step-k active} η_A. Then:
(a) for J ∈ 𝓘_j (j ≤ N), with φ_J : J → [0,1) the increasing affine bijection and n = N − j,
p = (2^j/√N) P_n∘φ_J and b = B_J + 2^{−j/2} β_n∘φ_J on J, where B_J := Σ_{A∈S, A⊋J} 2^{−k(A)/2} η_A|_J is a constant
(k(A) = step of A);
(b) for n ≥ 1 and σ = ∓1 for the left/right half of [0,1): on its exiting quarter P_n = 1, β_n = σ; on its continuing
quarter C_σ, P_n = 2 P_{n−1}∘ψ_σ and β_n = σ + 2^{−1/2} β_{n−1}∘ψ_σ (ψ_σ : C_σ → [0,1) affine).
*Proof.* φ_J maps the step-(j+k) active intervals inside J onto the step-k active intervals of the n-step construction
and exiting quarters onto exiting quarters; 2^{j+k}/√N = (2^j/√N)2^k and 2^{−(j+k)/2} = 2^{−j/2}2^{−k/2}. Increments
η_A with A ⊋ J are constant on J by (T3); increments with A ∩ J = ∅ vanish on J. (b) is the same relabeling inside the
n-step construction. ∎ (T5) holds in the n-step construction too, so ∫₀¹ P_n β_n = 0.

## 3. Test functions, positivity, and the lower bound for the norm

Let f := V e₁ and g := W e₃. Since M(−b)ᵗe₁ = e₁ and M(b)e₃ = e₃,
f = M(−b)Δ(1/p)e₁ = p·(first column of M(−b)) = p(1, b, b²/2)ᵗ and g = M(b)ᵗΔ(p)e₃ = p·(third row of M(b))ᵗ =
p(b²/2, −b, 1)ᵗ (DP §4). Pointwise ⟨Wf, f⟩ = ⟨e₁, Ve₁⟩ = V₁₁ = p and ⟨Vg, g⟩ = ⟨e₃, We₃⟩ = W₃₃ = p. By (T4),

  ‖f‖²_{L²(W)} = ‖g‖²_{L²(V)} = ∫₀¹ p = (N+2)/(2√N).                                                (3.1)

**Lemma 3.1 (positivity identity; every term has a sign).** For every interval I,
⟨f⟩_I · ⟨g⟩_I = ⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I² ≥ 0.
*Proof.* ⟨f⟩_I = (⟨p⟩, ⟨pb⟩, ½⟨pb²⟩)_I and ⟨g⟩_I = (½⟨pb²⟩, −⟨pb⟩, ⟨p⟩)_I, so the dot product is
½⟨p⟩⟨pb²⟩ − ⟨pb⟩² + ½⟨pb²⟩⟨p⟩. Nonnegativity is Cauchy–Schwarz: ⟨pb⟩_I² = ⟨√p·√p b⟩_I² ≤ ⟨p⟩_I⟨pb²⟩_I. ∎

Consequently, for ANY family S' ⊂ 𝒟,

  ⟨L_{S'} f, g⟩ := ∫₀¹ (L_{S'}f)·g dx = Σ_{I∈S'} ⟨f⟩_I · ∫_I g = Σ_{I∈S'} |I| (⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I²),    (3.2)

a sum of nonnegative terms: no cancellation can occur, and enlarging S' can only increase it.

**Lemma 3.2.** For I ∈ 𝓘_j, j < N: ⟨p⟩_I⟨pb²⟩_I − ⟨pb⟩_I² = p_I · |I|^{−1} Σ_{A∈S, A⊆I} 2^{−k(A)} ∫_A p ≥ 2^{−j} p_I².
*Proof.* On I, b = B_I + u with u := Σ_{A∈S, A⊆I} 2^{−k(A)/2} η_A (by (T7a)). By (T5), ∫_I p η_A = ∫_A p η_A = 0 for
every such A, so ∫_I p u = 0, hence ⟨pb⟩_I = B_I p_I and ⟨pb²⟩_I = B_I² p_I + ⟨p u²⟩_I. Thus the left side equals
p_I⟨pu²⟩_I. Expanding u²: for A' ⊊ A in S, η_A is constant on A' (T3), so ∫ p η_A η_{A'} = ±∫_{A'} p η_{A'} = 0; for
disjoint A, A' the product vanishes; and ∫ p η_A² = ∫_A p. So ⟨pu²⟩_I = |I|^{−1} Σ_{A⊆I} 2^{−k(A)} ∫_A p, and the term
A = I gives the lower bound 2^{−j} p_I. ∎

**Proposition 3.3 (size of the pairing).** ⟨L_S f, g⟩ ≥ N²/12.
*Proof.* By (3.2), Lemma 3.2 and (T4), summing over the 2^j members of 𝓘_j (each of length 4^{−j}):
⟨L_S f, g⟩ ≥ Σ_{j<N} 2^j · 4^{−j} · 2^{−j} · (4^j/N)(1 + (N−j)/2)² = N^{−1} Σ_{m=1}^{N} (1 + m/2)²
≥ N^{−1} Σ_{m=1}^N m²/4 = (N+1)(2N+1)/24 ≥ N²/12. ∎
(Exact value: N^{−1} Σ_{m=1}^N (1 + m/2)(m + 1 − 2^{−m}) ~ N²/6, using G_m from Lemma 4.2; confirmed numerically.)

**Corollary 3.4 (lower bound for the norm).** ‖L_S ⊗ I₃‖_{L²(W)→L²(W)} ≥ N^{5/2}/(6(N+2)) ≥ N^{3/2}/12 (N ≥ 2).
*Proof.* Pointwise |u·g| = |⟨W^{1/2}u, W^{−1/2}g⟩| ≤ ⟨Wu,u⟩^{1/2}⟨Vg,g⟩^{1/2}; Cauchy–Schwarz in x gives
|⟨L_S f, g⟩| ≤ ‖L_S f‖_{L²(W)} ‖g‖_{L²(V)} ≤ ‖L_S ⊗ I₃‖ ‖f‖_{L²(W)} ‖g‖_{L²(V)}. Divide Proposition 3.3 by (3.1):
(N²/12)·2√N/(N+2) = N^{5/2}/(6(N+2)), and N + 2 ≤ 2N. ∎
(Real test functions suffice also on the complex space; for real symmetric W the complex norm equals the real one.)

## 4. The dyadic characteristic over ALL dyadic intervals

**4.0.** For positive definite A, B: ‖A^{1/2}B^{1/2}‖² = λ_max(A^{1/2}BA^{1/2}) ≤ tr(A^{1/2}BA^{1/2}) = tr(AB). So the
local characteristic of J ∈ 𝒟 is at most S_J := tr(⟨W⟩_J⟨V⟩_J) = |J|^{−2} ∬_{J×J} tr(W(x)V(y)) dx dy.

**Lemma 4.1 (trace formula, DP §4).** With p_x = p(x), d = b(x) − b(y):
tr(W(x)V(y)) = 1 + p_x/p_y + p_y/p_x + (p_x + p_y) d² + ¼ p_x p_y d⁴ ≥ 0.
*Proof.* By cyclicity and M(b(x))M(−b(y)) = M(d): tr(W(x)V(y)) = tr(Δ(p_x) M(d) Δ(1/p_y) M(d)ᵗ)
= Σ_{i,k} Δ(p_x)_{ii} M(d)_{ik}² Δ(1/p_y)_{kk}. Row 1 gives p_y/p_x; row 2 gives p_y d² + 1; row 3 gives
p_x(p_y d⁴/4 + d² + 1/p_y). ∎

**Lemma 4.2 (moments of the profile).** For n ≥ 1: ⟨P_n⟩ = 1 + n/2; ⟨1/P_n⟩ = 2/3 + 4^{−n}/3 ≤ 3/4;
⟨β_n²⟩ = (4/3)(1 − 4^{−n}) ≤ 4/3; ⟨P_nβ_n⟩ = 0; G_n := ⟨P_nβ_n²⟩ = n + 1 − 2^{−n} ≤ n + 1; F_n := ⟨P_nβ_n⁴⟩ ≤ 14n/3.
(⟨·⟩ = average over [0,1).)
*Proof.* ⟨P_n⟩, ⟨1/P_n⟩ follow from the n-step version of (T2): Σ_{k<n} 2^{−k−1}2^{±k} + 2^{−n}2^{±n}.
⟨β_n²⟩: the η_A are orthogonal in L²(dx) (nested: η_A constant on A' and ∫η_{A'} = 0; disjoint: 0) and the step-k
actives have total length 2^{−k}, so ⟨β_n²⟩ = Σ_{k<n} 4^{−k}. ⟨P_nβ_n⟩ = 0 by (T5). By (T7b), with t = β_{n−1}/√2,
G_n = 2·¼·1 + ½⟨P_{n−1}[(1+t)² + (1−t)²]⟩ = ½ + ⟨P_{n−1}⟩ + ½G_{n−1} = 1 + n/2 + ½G_{n−1}, G₀ = 0, which gives
G_n = n + 1 − 2^{−n}. Similarly, using (1+t)⁴ + (1−t)⁴ = 2 + 12t² + 2t⁴,
F_n = ½ + ⟨P_{n−1}⟩ + 3G_{n−1} + ¼F_{n−1}, F₀ = 0; if F_{n−1} ≤ 14(n−1)/3 then, with G_{n−1} ≤ n,
F_n ≤ ½ + (n+1)/2 + 3n + 7(n−1)/6 = 14n/3 − 1/6. ∎

**Lemma 4.3 (active intervals).** For J ∈ 𝓘_j, j < N:
S_J ≤ 47/6 + (41/12)N + (10/3)√N + (14/3)N^{−1/2} + 3/(2N), hence S_J ≤ 12N for N ≥ 2 and S_J ≤ 4N for N ≥ 100.
*Proof.* Insert (T7a) into Lemma 4.1 and change variables by φ_J (B_J cancels in d; the factors 2^j/√N and 2^{−j/2}
combine to N^{−1/2} in p d² and to N^{−1} in p p d⁴). With n = N − j ∈ [1, N], using ⟨P_nβ_n⟩ = 0 to kill the cross terms,
S_J = 1 + 2⟨P_n⟩⟨1/P_n⟩ + 2N^{−1/2}(G_n + ⟨P_n⟩⟨β_n²⟩) + (4N)^{−1}(2⟨P_n⟩F_n + 6G_n²).
By Lemma 4.2 and n ≤ N: 2⟨P_n⟩⟨1/P_n⟩ ≤ 3/2 + 3N/4; G_n + ⟨P_n⟩⟨β_n²⟩ ≤ 7/3 + 5N/3;
2⟨P_n⟩F_n + 6G_n² ≤ (14/3)N(N+2) + 6(N+1)². Summing gives the displayed bound. For N ≥ 2, divide each term by N and use
√N ≥ √2: 47/12 + 41/12 + 10/(3√2) + 14/(3·2^{3/2}) + 3/8 ≤ 11.72 ≤ 12. For N ≥ 100 (√N ≥ 10):
0.0784 + 3.4167 + 0.3334 + 0.0047 + 0.0002 ≤ 3.84 ≤ 4. ∎
(Checked: the closed form of S_J agrees with an independent 3×3 matrix recursion to 1e-13 for N ≤ 5000, and the
displayed bound dominates the true max_j S_J, e.g. 23.43 vs 20.28 at N = 2, 17327 vs 16910 at N = 5000; `check2.py`.)

**Lemma 4.4 (all dyadic intervals).** For every dyadic J ⊆ [0,1): ‖⟨W⟩_J^{1/2}⟨V⟩_J^{1/2}‖² ≤ 48N (N ≥ 2), and ≤ 16N
(N ≥ 100).
*Proof.* The active intervals of all steps 0..N that contain J form a chain [0,1) = A₀ ⊋ A₁ ⊋ ⋯ ⊋ A_m, A_i ∈ 𝓘_i (by
(T1)). Let I = A_m.
* m = N: J ⊆ I ∈ 𝓘_N, a terminal cell; W is constant on J, so ⟨W⟩_J⟨V⟩_J = I₃ and the characteristic is 1.
* m < N and J = I: Lemma 4.3 and 4.0 give ≤ 12N (≤ 4N if N ≥ 100).
* m < N and J is a half of I: the integrand in Lemma 4.1 is ≥ 0 and |J|² = |I|²/4, so S_J ≤ 4S_I ≤ 48N
  (≤ 16N if N ≥ 100). (This is DP's "S_H ≤ 4S_I".)
* m < N and J lies in a quarter of I: this quarter is not continuing (otherwise it would be A_{m+1}), so J lies in an
  exiting quarter, a terminal cell; characteristic 1. ∎

So **[W]^{dy}_{A₂} ≤ 48N for N ≥ 2, and ≤ 16N for N ≥ 100.** (Numerically the true value is ≈ 2.14N for large N and is
attained at J = [0,1); see §6.)

## 5. Conclusion, constants, d ≥ 3

* Q ≥ 96: take N = ⌊Q/48⌋ ≥ 2. Then [W]^{dy}_{A₂} ≤ 48N ≤ Q and N ≥ Q/48 − 1 ≥ Q/96, so by Corollary 3.4
  ‖L_S ⊗ I₃‖ ≥ N^{3/2}/12 ≥ Q^{3/2}/(12·96^{3/2}) = Q^{3/2}/11287.25… ≥ Q^{3/2}/11288.
* Q ≥ 1600: take N = ⌊Q/16⌋ ≥ 100. Then [W]^{dy}_{A₂} ≤ 16N ≤ Q, N ≥ Q/16 − 1 ≥ 0.99·Q/16, and
  ‖L_S ⊗ I₃‖ ≥ N^{3/2}/(6(1 + 2/N)) ≥ N^{3/2}/6.12 ≥ (0.99/16)^{3/2} Q^{3/2}/6.12 ≥ 0.00251·Q^{3/2} ≥ Q^{3/2}/400.
* d ≥ 3: put W_d = W ⊕ I_{d−3}. For every J, ⟨W_d⟩_J⟨V_d⟩_J = ⟨W⟩_J⟨V⟩_J ⊕ I_{d−3}, so
  [W_d]^{dy}_{A₂} = max([W]^{dy}_{A₂}, 1) ≤ Q (Q ≥ 1). Testing with (f, 0) and (g, 0) gives the same pairing and norms, so
  ‖L_S ⊗ I_d‖_{L²(W_d)} ≥ the same lower bound.
* Since sup_S ‖L_S ⊗ I_d‖ ≲ [W]^{3/2} is known, the example automatically has [W]^{dy}_{A₂} ≳ Q, so the exponent 3/2
  is attained: it cannot be improved for positive sparse operators when d ≥ 3 (dyadic formulation).

## 6. Numerical evidence (not part of the proof)

Code in `code_blindB/` (single-threaded, float64). `model.py`: brute force over all 2·4^N − 1 dyadic intervals, N ≤ 6.
`recursion.py`: exact 3×3 recursion for the characteristic (self-similarity; equals brute force for N ≤ 6).
`opnorm.py`: exact ‖L_S ⊗ I₃‖_{L²(W)} as the top singular value of the finite cell model (Lanczos; equals dense SVD for
N ≤ 5). Reducing to cell step functions loses nothing: W is constant on cells, L_S f depends only on cell averages,
and cell averaging is a contraction in L²(W).

| N | [W]^{dy}_{A₂} (exact) | ‖L_S ⊗ I₃‖ (exact) | ratio ‖L_S‖/[W]^{3/2} | proven bound N^{5/2}/(6(N+2)) |
|---|---|---|---|---|
| 2 | 10.0943 | 4.5551 | 0.1420 | 0.236 |
| 4 | 15.5270 | 8.7762 | 0.1434 | 0.889 |
| 6 | 20.2371 | 13.2228 | 0.1452 | 1.837 |
| 8 | 24.7880 | 17.9275 | 0.1453 | 3.017 |
| 10 | 29.2964 | 22.9074 | 0.1445 | 4.392 |
| 13 | 36.0285 | 30.8959 | 0.1429 | 6.770 |

For large N, [W]^{dy}_{A₂}/N = 2.269 (N = 100), 2.160 (N = 1000), 2.139 (N = 5000), and the maximum is always at
J = [0,1). The pairing alone gives ‖L_S‖ ≥ N^{3/2}/3·(1 + o(1)), so for this family asymptotically
‖L_S‖/[W]^{3/2} ≳ 0.1. The ratio ‖L_S‖/[W] grows (0.45 at N = 2, 0.86 at N = 13), so the growth is genuinely faster than linear.

## 7. Remarks

* Borrowed from DP §4, all re-proved above with constants: the weight (p, b, the quadratic form), f = Ve₁, g = We₃,
  ‖f‖² = ‖g‖² = p_{[0,1)}, the formula for p_I, the trace formula, and S_H ≤ 4S_I. The DPTV preprint
  (arXiv:2402.06961) was not needed.
* New ingredients for the positive operator: the choice S = active intervals (exactly ½-sparse), and Lemma 3.1. DP's
  pairing for their multiplier T_σ subtracts a root term; for L_S there is no subtraction at all, since every term is a
  weighted variance ⟨p⟩_I² Var_{p,I}(b) ≥ 0. Each I ∈ S has two S-children, so S is not "simple" (consistent with the
  linear bound for simple families in NPTV §5.3).
* Comparison with the project's written proof: **not performed**. The blindness rule of this task forbids reading any
  other file in this target folder, so the coordinator should compare.

## Verdict

**VALID — level 1.** Independent reconstruction completed: for every Q ≥ 96 there are a 3×3 weight W with
[W]^{dy}_{A₂} ≤ Q and a ½-sparse S with ‖L_S ⊗ I₃‖_{L²(W)→L²(W)} ≥ c·Q^{3/2}, where **c = 1/11288**. For Q ≥ 1600 one
can take **c = 1/400**. The same holds for every d ≥ 3 via W ⊕ I_{d−3}. No missing step.
