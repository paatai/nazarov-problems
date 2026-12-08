# Hostile audit — constructor_A (N187 = P054-Q1, bounded ONBs of span{e^{iξ_j x}} after a bounded change of density)

Auditor role: hostile auditor (ROLES.md). Started 2026-12-08 19:31 UTC. Written incrementally.

**Version audited:** `targets/bounded-onb-exponentials/constructor_A.md`, md5 `3a1b2ea576b92794fbd0b369f482336a`
(425 lines), computed at the start of the audit. Also read: `NOTE.md` (version 1), `code_A/*`, source TeX
`data/src/P054/main.tex` (arXiv v1, lines 144–181 and §2).
Independent scratch code: `code_hostile/` (outputs `.txt`). All numerics run at `nice -n 10`, ≤ 2 cores.

(status: complete — sections A (mathematics), B (novelty), C (overall verdict))

---------------------------------------------------------------------------------------------------------------------------

## A. Verdicts per result (mathematics)

Summary table (details below).

| result | verdict | remark |
|---|---|---|
| Lemma 1.1 (implications) | VALID WITH FIXES | "A(w_0) ⟹ A with the same C" needs w_0 to be C-admissible (fix F1) |
| Lemma 1.2 (rescaling) | VALID | |
| Lemma 1.3 (invariances) | VALID | |
| Lemma 1.4 (closure under limits) | VALID | |
| Cor 1.5 (reduction to lattice subsets) | VALID WITH FIXES | arc reformulation holds up to absolute factors, not "up to C" (fix F2) |
| Rem 1.6 (3I∖I necessary) | VALID | |
| Prop 2.1 (polynomials, Legendre) | VALID WITH FIXES | citation number of the Legendre (Bernstein) inequality (fix F3) |
| Prop 3.1 (lattice subsets, δ ≥ 2π/3) | VALID | |
| Lemma 4.1, Cor 4.2 | VALID | |
| Thm 4.3 (separated, γ_0 = π(32/27)^{1/2}, C = (3/2)^{1/2}) | VALID | |
| Thm 5.1 + Lemmas 5.2–5.5 (all APs, C = (π/√3)^{1/2}) | VALID | main result; re-derived and tested |
| Prop 6.1 (gluing) | VALID | |
| Lemma 6.2 (Bessel formula + bound) | VALID | Landau's theorem used within its hypotheses |
| Thm 6.3 (gaps ≥ 7n_*^{9/4}) | VALID | unconditional: Landau (2000) is a published theorem (fix F4: retag) |
| Lemma 6.4, Cor 6.5 | VALID | non-quantitative |
| Thm 6.3′ (gaps ≥ 4.6n_*²) | VALID, and UNCONDITIONAL | (W) is Watson, *Treatise*, §13.74, ineq. (1) (fix F5: retag + cite) |
| Rem 6.6 (Christoffel barrier) | VALID | |

No fatal error was found. All fixes are minor and fully specified in §A.9.

### A.1 §1 (Lemmas 1.1–1.4, Cor 1.5, Rem 1.6)

**Lemma 1.1.** A ⟹ B: for v = Σa_ju_j, ‖a‖² = ∫|v|²w and C^{−1}1_I ≤ w ≤ C1_{3I} give exactly the two inequalities of B, and
sup_I|u_j| ≤ C is inherited; same C. B ⟹ Nikolskii: |v(x)| ≤ ‖a‖(Σ_j|u_j(x)|²)^{1/2} ≤ CN^{1/2}‖a‖ ≤ C^{3/2}N^{1/2}‖v‖_{L²(3I)}.
Correct. **Issue (F1, minor):** "A(w_0) ⟹ A, trivial, with the same C" is true only if w_0 itself is C-admissible. It holds for
w_0 = 1_{3I} (1-admissible), but not for the semicircle weight W_0 = (4/(3π))(1 − t²)^{1/2}, which has
0.400 ≤ W_0 ≤ 0.4245 and is C-admissible only for C ≥ 2.5. The correct general statement is: if m1_I ≤ w_0 ≤ M1_{3I} and
A(w_0) holds with bound B, then A holds with C = max{(M/m)^{1/2}, B(mM)^{1/4}} (Lemma 1.2). The same imprecision is in
NOTE §2 ("Implications: A(w_0) ⟹ A ⟹ B (same C)").

**Lemma 1.2.** λ = (mM)^{−1/2}: λw ∈ [(m/M)^{1/2}, (M/m)^{1/2}] on I, λw ≤ (M/m)^{1/2} on 3I, ∫|λ^{−1/2}u_j|²λw = 1,
sup_I λ^{−1/2}|u_j| ≤ B(mM)^{1/4}. Correct.

**Lemma 1.3.** (i) unimodular factor e^{icx}; (ii) f ↦ f(1 − ·) maps e^{−iξx} to e^{−iξ}e^{iξx} and fixes I and 3I; (iii) affine
change of variable. Correct.

**Lemma 1.4.** Checked line by line.
- Hermite–Genocchi for f(η) = e^{iηx}: [ξ_1..ξ_r]f = ∫_{Δ_{r−1}} f^{(r−1)}(Σt_sξ_s)dt with f^{(r−1)} = (ix)^{r−1}e^{iηx}; the integrand is
  jointly continuous, so b_r^{(k)} → b_r uniformly on [−1,2]. Correct.
- b_r ∈ H(ξ) for multisets: correct (divided differences at repeated nodes are combinations of ∂_η^s e^{iηx}, s below the
  multiplicity).
- Independence: [ξ_1..ξ_r]η^m = h_{m−r+1}(ξ_1..ξ_r) (complete homogeneous symmetric polynomial), so b_r(x) = (ix)^{r−1}/(r−1)! + O(x^r);
  distinct vanishing orders at 0 give independence, for the limit and for every ξ^{(k)}. Correct.
- Coefficient bound: w_k ≥ C^{−1}1_I ⇒ Γ^{(k)} ≥ C^{−1}Γ_I^{(k)} → C^{−1}Γ_I > 0; c^{(k)*}Γ^{(k)}c^{(k)} = Id ⇒ ‖c^{(k)}‖ ≤ c^{−1/2}. Correct.
- Weak-* compactness: needs w_k bounded in L^∞(−1,2) and w_k = 0 a.e. off 3I. Both follow from C^{−1}1_I ≤ w_k ≤ C1_{3I} (this
  forces 0 ≤ w_k ≤ C a.e. and w_k = 0 a.e. outside 3I; the proof uses this silently). The admissibility constraints are weak-*
  closed. The splitting ⟨u_j^{(k)},u_l^{(k)}⟩_{w_k} − ⟨u_j,u_l⟩_w = ∫(u^{(k)}_jū^{(k)}_l − u_jū_l)w_k + ∫u_jū_l(w_k − w) → 0 is
  correct (∫w_k ≤ 3C; u_jū_l ∈ L¹). N orthonormal vectors in the N-dimensional H(ξ) form an ONB; the pointwise bound passes to
  the limit. **VALID.**

**Cor 1.5.** Ξ^{(q)} = {⌊qξ_j⌋/q} has distinct points once q·min_j(ξ_{j+1} − ξ_j) ≥ 1, and Ξ^{(q)} → Ξ; Lemma 1.4 applies.
The z-substitution e^{iδkx} = (−1)^ke^{iδk/2}z^k with z = −e^{iδ(x−1/2)} is correct, as is the image of [−1,2] (the arc
|θ − π| ≤ 3δ/2) and of I (the middle third). **Issue (F2, cosmetic):** with σ the normalised arc length of the full arc, dσ =
dx/3, so a C-admissible w corresponds to the density 3w with respect to σ, i.e. "comparable up to 3C", not "up to C". The
equivalence holds up to absolute factors, which is all that matters; the wording should say so.

**Rem 1.6.** K_{[−1,2]}(2,2) = Σ_{n<N}(2n+1)/3 = N²/3, K_{[0,1]}(1,1) = N², and K_w ≥ C^{−1}K_{[−1,2]} for w ≤ C1_{3I}; the
lower bounds (N/(3C))^{1/2} and (N/C)^{1/2} follow from Σ_j|u_j(x)|² = K_w(x,x). The ε → 0 extension holds for fixed N by
continuity of the Newton-basis Gram matrices. **VALID.**

### A.2 §2 (Proposition 2.1)

Orthonormality: ((2n+1)/3)·(3/2)·2/(2n+1) = 1. Bound: (sin θ)^{1/2}|P_n(cos θ)| < (2/(πn))^{1/2} (n ≥ 1) gives
|u_n| < (2/π)^{1/2}((2n+1)/(3n))^{1/2}(1 − t²)^{−1/4} ≤ (2/π)^{1/2}(9/8)^{1/4} = 0.82173 for |t| ≤ 1/3; |u_0| = 3^{−1/2}.
Correct. Numerics (`code_hostile/s246_check.txt` (a)): max_{n<3000} sup_I|u_n| = 0.67094. (This equals
(2/π)^{1/2}(9/8)^{1/4}(2/3)^{1/2} = 0.6709, which is what the sharper Antonov–Kholshevnikov–Lorch form
(sin θ)^{1/2}|P_n(cos θ)| < (2/π)^{1/2}(n + 1/2)^{−1/2} gives; the stated bound is valid but not sharp.)
**Issue (F3, citation only):** the inequality is Bernstein's (1931) inequality for Legendre polynomials, the λ = 1/2 case of
Szegő's bound (sin θ)^λ|P_n^{(λ)}(cos θ)| < 2^{1−λ}n^{λ−1}/Γ(λ), 0 < λ < 1. The theorem is numbered differently in different
editions of Szegő's *Orthogonal Polynomials* (it sits in §7.33 of the 4th edition), so cite the edition together with the
number. **VALID WITH FIXES** (citation only).

### A.3 §3 (Proposition 3.1)

If p := 2π/δ ≤ 3, some multiple of p lies in [1,3]: take p itself if p ≥ 1, otherwise the first multiple ≥ 1, which is
< 1 + p < 3 (the written case split "p ∈ (2,3]" / "p ≤ 2" is also correct). For ξ ≠ ξ′ in ξ_0 + δℤ, (ξ − ξ′)L ∈ 2πℤ∖{0}, so
the exponentials are orthogonal on the centred J of length L ∈ [1,3]; I ⊂ J ⊂ 3I. **VALID** (elementary).

### A.4 §4 (Lemma 4.1, Corollary 4.2, Theorem 4.3)

**Lemma 4.1.** Hermitian ⇒ row sums = column sums ⇒ Schur test ‖E‖_{2→2} ≤ η; Σ binom(−1/2,n)E^n converges absolutely in
‖·‖_{1→1} (submultiplicative) and equals (I + E)^{−1/2} by the spectral theorem; (−1)^n binom(−1/2,n) = binom(2n,n)4^{−n} ≥ 0,
so Σ|c_n|η^n = (1 − η)^{−1/2}. Correct.
**Cor 4.2.** ⟨u_k,u_l⟩_w = Σ conj(A_{j′l})G_{j′j}A_{jk} = (A*GA)_{lk} = δ_{kl}; |u_k(x)| ≤ Σ_j|A_{jk}||f_j(x)| ≤ B‖A‖_{1→1}
(column sums, matching the convention). Correct.
**Thm 4.3.** w_T(x) = (2/3)(1 − (2/3)|x − 1/2|)_+ is the density of 1/2 + U_1 + U_2, U_i ~ Unif[−3/4,3/4] (triangle on
[−3/2,3/2], height 2/3, mass 1), so ∫w_Te^{itx} = e^{it/2}(sin(3t/4)/(3t/4))². supp = [−1,2], max = 2/3, min_I = 4/9.
|G_{jk}| ≤ (4/(3|ξ_k − ξ_j|))² ≤ 16/(9γ²|j − k|²); column sums ≤ 2ζ(2)·16/(9γ²) = 16π²/(27γ²) ≤ 1/2 iff γ ≥ π(32/27)^{1/2} =
3.42004. Cor 4.2 (B = 1) gives ONB bounded by 2^{1/2} on ℝ; Lemma 1.2 with m = 4/9, M = 2/3:
max{(3/2)^{1/2}, 2^{1/2}(8/27)^{1/4}} = max{1.22474, 1.04337}. All constants confirmed. Numerics (`s246_check.txt` (b)): AP of step
γ_0 with N = 400 has maximal column sum 0.224 (bound 0.5) and Löwdin sup 1.036 on [−3,4] (bound 1.414); random γ_0-separated
sets: 0.18/0.14 and 1.04/1.07. The 2π-normalisation remark ((32/27)^{1/2}/2 = (8/27)^{1/2} = 0.544 < 1) is correct.
**VALID.**

### A.5 §5 (Theorem 5.1, Lemmas 5.2–5.5) — main result

Re-derived independently, line by line:

- **Lemma 5.2.** q(z) = z² − (2 − 4a²)z + 1 has roots e^{±iθ_a}, cos θ_a = 1 − 2a², θ_a = 2 arcsin a = π − β: the endpoints of Γ.
  R'(0) = 2a² − 1 ⇒ f(0) = −a. ff̃ = −1/z, f + f̃ = (1 − z)/(az) ⇔ azX² − (1 − z)X − a = 0. On ∂𝔻, 1 − z = −2is e^{iθ/2},
  q = 4e^{iθ}(a² − s²); with Y = zX: aY² − (1 − z)Y − az = 0, Y = −(ie^{iθ/2}/a)(s ∓ q_1) on the arc (moduli with product 1),
  |Y| = 1 off the arc. The maximum-principle argument in (c) is correct (f is continuous on 𝔻̄, zero-free, the two boundary
  branches have different moduli on the connected open arc, |1/f(0)| = 1/a > 1). Fixed point (d): azf² − (1 − z)f − a = 0 ⇔
  f = (f + a)/(z(1 + af)), the Schur step with γ_0 = −a; all γ_n = −a, f is not a finite Blaschke product, and Geronimus'
  theorem (Simon OPUC 1, Thm 3.1.4) gives α_n ≡ −a. (e) g = zf = 1 forces (1 − a)(z − 1) = 0 and g(1) = −1, so F is continuous
  on 𝔻̄ and μ = Re F(e^{iθ})dθ/2π (Poisson integrals converge uniformly). (f) The algebra 2sτ(1 − a) and 2q_1τ is correct;
  w_a = (s² − a²)^{1/2}/((1 − a)s). Consistent with the known support Γ_{|α|} = {2 arcsin|α| ≤ θ ≤ 2π − 2arcsin|α|} and with
  the absence of a mass point, which occurs iff |α + 1/2| > 1/2 (false for α = −a ∈ (−1,0)); cf. GNV 1995, p. 7 (mass iff
  |1 − 2a_GNV| > 1, with a_GNV = Φ_n(0) = −ᾱ) and Simon OPUC 1, §1.6.
- **Lemma 5.3.** T = ζS with S = ρ^{−1}[[ζ, aζ^{−1}],[aζ, ζ^{−1}]], det S = 1, tr S = 2cos(θ/2)/ρ ∈ (−2,2) on the open arc;
  S^n = U_{n−1}S − U_{n−2}I; (S𝟙)_1 = (1+a)cos κ + i(1−a)s/ρ; cos κU_{n−1} − U_{n−2} = cos nκ. Formula confirmed.
- **Lemma 5.4.** |cos κ| = sin(|ψ|/2)/sin(3δ/4) ≤ 1/(3 − 4sin²(δ/4)) < 1/2 (δ < 2π/3); P² ≤ a²/3;
  (1 − a)/ρ = tan(β/4), tan² = (1 − a)/(1 + a); h′(a) = 2a/3 − (8/3)(1 + a)^{−2} ≤ 0 on [0,1]; h(0) = 7/3. Correct.
- **Lemma 5.5.** (i) the substitution dθ = δdx is a bijection onto the support arc (β < π); span{φ_n(z(x))} = span{e^{iδkx}}.
  (ii) w_a ≤ ρ/(1 − a) = cot(β/4), (δ/2π)cot(3δ/8) ≤ 4/(3π). (iii) cos²(δ/4) − cos²(3δ/4) = sin δ sin(δ/2),
  1 − cos(3δ/4) = 2sin²(3δ/8), concavity bounds sin δ, sin(δ/2) ≥ (3√3/(4π))δ on (0, 2π/3]: W ≥ 4√3/(3π²) = 0.233991. Correct.
- **Proof of Thm 5.1.** M/m = π/√3; C = max{(π/√3)^{1/2}, (7/3)^{1/2}(mM)^{1/4}} = max{1.34677, 0.8575}. Correct.

Numerical tests (independent code, `code_hostile/t5_check.py`, `t5_check2.py`, outputs `.txt`):
- Verblunsky coefficients of the *claimed density*, extracted from the measure itself (monic Szegő recursion on a Gauss
  discretisation, mpmath 400 digits, n < 40): |α_n + a| ≤ 2.5e−124 for δ ∈ {0.001, 0.01, 0.1, 0.5, 1, 1.5}; total mass 1.
  (The same extraction in double precision blows up for δ ≤ 1.5 — instability of the short recurrence, which needs relative
  cancellation ≍ sin(3δ/4)^n; it is fine for δ ≥ 2. Not an issue with the claim.) Gram matrix of the recursion polynomials,
  n < 300: ‖G − I‖_max ≤ 3e−6 (δ = 10^{−4}, quadrature-limited) and ≤ 2.4e−13 for δ ≥ 0.5.
- Lemma 5.3 formula vs recursion, 50 digits, n ≤ 300, random points of the open arc, δ from 10^{−5} to 2.0943: relative error
  ≤ 8.7e−39.
- Lemma 5.4: max_{n<20000} max over the closed middle third of |φ_n| = 1.0607 (attained as δ → 0; equals (9/8)^{1/2}, the
  Chebyshev-U value at |t| = 1/3), decreasing to 1.00001 at δ = 2.0943; the pointwise bound (1 + P² + Q²)^{1/2} ≤ 1.414 and
  max|cos κ| ≤ 0.5000 are confirmed.
- Lemma 5.5: min_I W = 0.33333 (approached as δ → 2π/3), max W = 0.4244132 = 4/(3π) (approached as δ → 0). *A first
  double-precision run reported max W = 0.42805 > 4/(3π); this was catastrophic cancellation in 1 − cos(3δ/4) at δ ≈ 10^{−7}.
  With 1 − a = 2sin²(3δ/8) and s² − a² = sin((β+ψ)/2)sin((β−ψ)/2) the maximum is exactly 4/(3π). False alarm, recorded for
  completeness.*
- End-to-end, without the recursion or the formula: Arnoldi orthonormalisation of e^{iδkx}, k < N ≤ 200, in L²(W dx) on
  [−1,2] (Gauss nodes in the variable x = 1/2 + (3/2)cos φ), δ ∈ {0.001, …, 2.09}: the basis agrees with φ_n(z(x)) on I to
  ≤ 1.3e−10; max_n sup_I|u_n| ≤ 1.061; the actual constant max{(M_δ/m_δ)^{1/2}, B_δ(m_δM_δ)^{1/4}} is ≤ 1.0299 for every δ
  tested (the proved C = 1.3468 is valid but loose, because the lower bound 0.234 for W on I is loose; the truth is ≥ 1/3).

Hostile attempts that failed: quantifier order (C is uniform in δ ∈ (0, 2π/3) and N; m, M, B do not depend on N or δ); the
endpoint cases δ → 0 (a → 1) and δ → 2π/3 (a → 0) are covered by the same estimates (all bounds are continuous in a ∈ (0,1)
with finite limits); the middle third lies strictly inside the open arc (δ/2 < 3δ/2), so κ is defined there; no singular part
(checked: mass 1 for the a.c. density). **VALID.** Minor wording: §0 says T5 "contains … the lattice case (δ ≥ 2π/3)"; it
contains only the AP sub-case of Prop. 3.1 (subsets of coarse lattices are not APs).

### A.6 §6.1–6.2 (Prop 6.1, Lemma 6.2, Theorems 6.3, 6.3′, Lemma 6.4, Cor 6.5)

**Prop 6.1.** G = Id + X with zero diagonal blocks; Lemma 4.1 ⇒ G > 0 ⇒ the N block functions are independent, hence a basis
of H(Ξ) = ΣH(Ξ_i); Cor 4.2 and Lemma 1.2. Correct.

**Lemma 6.2.** e^{iDx} = e^{iD/2}e^{iλt}; U_kU_l = Σ_{j≤min}U_{|k−l|+2j}; ∫_{−1}^1 e^{iλt}U_m(1 − t²)^{1/2}dt =
(π/2)i^m(J_m + J_{m+2}) = πi^m(m+1)J_{m+1}(λ)/λ (from ∫_0^πe^{iλcos θ}cos mθ dθ = πi^mJ_m(λ) and J_{ν−1} + J_{ν+1} = (2ν/λ)J_ν);
Σ_j(m_j + 1) = (min + 1)(max + 1). Re-checked by independent quadrature (`s246_check.txt` (c)): error 3.0e−13, ratio
|X|/bound ≤ 0.84. **Cited theorem, exact form:** L. J. Landau, *Bessel functions: monotonicity and bounds*, J. London Math. Soc.
(2) 61 (2000) 197–215: *for all positive ν and real x, |J_ν(x)| ≤ c|x|^{−1/3}, c = 0.7857468704… (best possible)* (abstract,
verified at the publisher's page; also restated as Landau's result in Krasikov, J. Appl. Anal. 12 (2006) 83–91, eq. (1)).
Used with ν = m_j + 1 ∈ ℕ, ν ≥ 1, and |λ| > 0, with |J_n(−λ)| = |J_n(λ)|: within the hypotheses. **VALID.**

**Thm 6.3.** Column (i′,l): Σ_{i≠i′}Σ_{k<n_i}2c_L(k+1)(l+1)|λ_{ii′}|^{−4/3} ≤ c_Ln_*²(n_*+1)·2ζ(4/3)(3g/2)^{−4/3}, |λ_{ii′}| ≥
(3g/2)|i − i′| (ordered η_i). Constants: 4c_Lζ(4/3)(2/3)^{4/3} = 6.5913 ≤ 6.60; ×7^{−4/3} = 0.4922 < 1/2; B = (9/8)^{1/2};
B·2^{1/2} = 1.5; m = 8√2/(9π) = 0.40014, M = 4/(3π) = 0.42441; C = max{1.02988, 0.96292} ≤ 1.03. Exact column sums for 41
equally spaced clusters of size n ∈ {1,…,24} at g = 7n^{9/4}: ≤ 0.112 (`s246_check.txt` (d)). **VALID, unconditional**
(Landau's inequality is a published theorem, not a hypothesis; the tag "[proved, given Landau's bound]" should read
"[proved]" with the citation — fix F4).

**Thm 6.3′ and (W).** *(W) is a classical theorem.* G. N. Watson, *A Treatise on the Theory of Bessel Functions* (Cambridge
1922; 2nd ed. 1944), §13.74 "Deductions from Nicholson's integrals", pp. 446–447: from Nicholson's formula
J_ν² + Y_ν² = (8/π²)∫_0^∞K_0(2x sinh t)cosh 2νt dt, Watson proves that x(J_ν² + Y_ν²) decreases for ν > 1/2 and that
**(x² − ν²)^{1/2}(J_ν²(x) + Y_ν²(x)) is an increasing function of x for x > ν > 0**; since both limits are 2/π he states, for
x ≥ ν ≥ 1/2, the inequality (13.74(1)) 2/(πx) ≤ J_ν²(x) + Y_ν²(x) ≤ 2/(π(x² − ν²)^{1/2}), and attributes an elementary proof of
the last inequality to Schafheitlin, Berliner Sitzungsberichte 5 (1906), p. 86. (Verified in the OCR text of the 1922
edition, archive.org item `treatiseontheory00watsuoft`, lines of §13.74; downloaded to /tmp only.) The monotonicity statement
gives (W) for all ν > 0, x > ν; Thm 6.3′ needs only ν ≥ 1 and x ≥ 2ν. Independent numerics (`w_mpmath.txt`, 40 digits,
ν ∈ {0.1, 0.5, 1, 2, 7.5, 20, 64}): F = (π/2)(x² − ν²)^{1/2}(J_ν² + Y_ν²) is strictly increasing on every grid and < 1; the
double-precision values slightly above 1 (by 1e−13) at x ≈ 6·10⁴, ν = 500 are rounding noise (mpmath: 1 − F = 3.5e−11 > 0).
Proof of Thm 6.3′ re-checked: ν = m_j + 1 ≤ 2n_* − 1; |λ| ≥ 3g/2 ≥ 6.9n_*² ≥ 4n_* > 2ν, so x² − ν² ≥ (3/4)x²;
(2/π)^{1/2}(4/3)^{1/4} = 0.857383; column constant 4·0.857383·ζ(3/2)(2/3)^{3/2} = 4.8768 ≤ 4.878; threshold
(2·4.8768)^{2/3} = 4.5650 < 4.6. Exact column sums at g = 4.6n² (41 clusters, n ≤ 24): ≤ 0.195; end-to-end Löwdin for
(n, r) ∈ {(3,5), (6,4), (10,3)}: sup_I ≤ 1.055 (bound 1.5). **VALID and UNCONDITIONAL** (fix F5: retag "[proved]", cite
Watson §13.74(1) and Schafheitlin 1906; NOTE L7′ and constructor C10′/T7″ should be upgraded accordingly).

**Lemma 6.4 / Cor 6.5.** Newton-basis continuity + G(Ξ)^{−1/2} → Id; the weight is unchanged, so admissibility is unchanged.
Correct, and (as the constructor says) non-quantitative. **VALID.**

### A.7 Remark 6.6 (Christoffel barrier)

Σ_j|u_j(x)|² = K_w(x,x) for any L²(w)-ONB of H (w > 0 on I, so ∫|v|²w > 0 for v ≠ 0); max_j|u_j(x)|² ≥ K_w(x,x)/N;
BE (source eq. (9), |I| = 1) gives K_{1_{3I}}(x,x) ≤ N on I. Correct and elementary. **VALID.** The "random rotation gives
O(λ(log N)^{1/2})" sentence is flagged heuristic and is not used.

### A.8 §6.3 and §7 (open lemma TC, numerics)

TC is correctly tagged [open]; the claim "a counterexample to TC refutes Problem A" is correct (contrapositive of Lemma 1.4).
The numerics of §7 are tagged [numerical]; nothing in §§1–6 depends on them. Two spot checks with independent code
(`code_hostile/num_spot.txt`): (i) two clusters of n points (spacing 0.05) at shift D = n, weight 1_{[−1,2]}, closed-form
Gram matrix + mpmath Cholesky: GS sup_I = 0.97571 (N = 32) and 1.1601 (N = 64), barrier λ = 0.48952 and 0.48821 —
identical to §7.2/§7.4; (ii) Geronimus cross-Gram Schur norm, δ = 0.5: η at D = 0.7n² is 0.525/0.449/0.431 (n = 8/16/32)
and η at 0.5n² is 0.82/0.70/0.66, so the threshold D* lies in (0.5n², 0.75n²) — consistent with §7.3. The optimised-ONB
numbers of §7.4 were not re-run (expensive; evidence only).

### A.9 List of fixes (all minor)

- **F1** (Lemma 1.1 and NOTE §2): replace "A(w_0) ⟹ A (same C)" by "A(w_0) with bound B and m1_I ≤ w_0 ≤ M1_{3I} ⟹ A with
  C = max{(M/m)^{1/2}, B(mM)^{1/4}}; same C when w_0 = 1_{3I}".
- **F2** (Cor 1.5): "comparable (up to C)" → "comparable up to absolute factors (density 3w with respect to normalised arc
  length)".
- **F3** (Prop 2.1): cite Bernstein's Legendre inequality with the edition of Szegő's book (or Szegő's ultraspherical bound
  with λ = 1/2); optionally use the sharper (n + 1/2)^{−1/2} form, giving sup_I|u_n| < 0.671.
- **F4** (Thm 6.3, NOTE L7, ledger C10): "[proved, given Landau's bound]" → "[proved]" citing Landau, J. London Math. Soc. (2) 61
  (2000) 197–215 (|J_ν(x)| ≤ c|x|^{−1/3} for all ν > 0, x real, c = 0.7857468704…).
- **F5** (Thm 6.3′, NOTE L7′, ledger C10′, T7″): "[conditional on (W)]" → "[proved]" citing Watson, *Treatise*, §13.74, ineq. (1)
  (monotonicity of (x² − ν²)^{1/2}(J_ν² + Y_ν²) for x > ν > 0) and Schafheitlin (1906). Then T7 is superseded by T7″ (gaps
  ≥ 4.6n_*²) and Remark (a) after Thm 6.3′ should no longer call the n_*² threshold conditional.
- **F6** (§0 wording): T5 contains the AP sub-case of T3, not all of T3.

---------------------------------------------------------------------------------------------------------------------------

## B. Novelty (KNOWN / NEW AS FAR AS WE CAN TELL)

### B.1 What the source says exactly
- arXiv v1 (`main.tex` 175–181): "We are able to construct such a basis in the well separated case that is thoroughly
  discussed in [Demeter], namely ξ_j − ξ_{j−1} > |I|^{−1} for all j, and in the well localized case when
  ξ_N − ξ_1 ≤ C_εN^{1−ε}|I|^{−1}. However, we do not know a construction for such a basis in general". No proofs.
- Published version (Math. Res. Lett. 17 (2010) 529–545, p. 530; open-access text read at the publisher's page, so the
  "not checked locally" caveat in NOTE §1 can be removed): "A different approach … is to find an (almost) orthonormal basis
  of the Hilbert space — or an appropriate perturbation of the Hilbert space — which consists of functions with universally
  bounded L^∞ norm, independent of N. **It is easy to construct such a basis in the well separated case**,
  ξ_j − ξ_{j−1} > |I|^{−1} for all j, which is thoroughly discussed in [4]. We can also construct such a basis in the well
  localized case when ξ_N − ξ_1 ≤ CN^{1−ε}|I|^{−1}. However, we do not know a construction for such a basis in general". Its
  §3, after eq. (13) (for e^{2πiξ_jy} with min gap bounded below), indicates the method: "estimate the L² norm … by the norm
  L²(w) for some appropriate smooth weight supported on a larger interval than [0,1] and use almost orthogonality of the
  exponential functions in the space L²(w)".
- Hence: **Thm 4.3 is the source's separated case** (in the 2π reading of "> |I|^{−1}", the only reading in which the
  source's "easy" construction can work, since below separation 2π/3 exponentials are not a Riesz sequence on 3I), done by
  the method the source indicates, with explicit constants. **Prop 2.1 is not the localized case**: it is its zero-width
  (confluent) limit, a classical fact; the localized case (all configurations of width ≤ C_εN^{1−ε}) is not proved anywhere in
  constructor_A, except for arithmetic progressions (inside Thm 5.1) and non-uniform neighbourhoods (Lemma 6.4).

### B.2 Searches done (2026-12-08; all counts and identifiers below re-checked at the end of the audit)
- OpenAlex `cites:W2963928614` (DOI 10.4310/MRL.2010.v17.n3.a11): 34 records = 30 distinct arXiv versions + 2 duplicate
  records + 2 theses without arXiv version (titles only). All titles scanned; the 30 arXiv sources were downloaded to /tmp and
  grepped for "orthonormal basis", "uniformly bounded", "bounded orthonormal", "Borwein", "arithmetic progression",
  "Geronimus", "perturbation of the inner product", "Nazarov". Findings: the Borwein–Erdélyi (BE) estimate is used or cited
  by Bernicot 1211.5218 (multi-dimensional BE lemma), Di Plinio–Thiele 1403.5978, Di Plinio–Ou 1510.06433 (appendix, Lemma
  A.2: BE proved with an arbitrary orthonormal basis and averaging of the Christoffel function), Di Plinio–Fragkos 2204.08051
  and Di Plinio 2611.02768 (an arbitrary orthonormal basis of a translation-invariant space in L²(3H), used only to write an
  orthogonal projection); in Demeter–Di Plinio 1206.3798 the BE passage is commented out. The other "orthonormal basis" hits
  concern the Walsh system, wave packets or Hilbert-space-valued functions; "arithmetic progression" occurs only in the
  Szemerédi sense (1902.10577, 2502.12887); "Geronimus", "bounded orthonormal", "perturbation of the inner product": no
  hits. No citing work constructs a bounded basis or returns to the NOT question.
- arXiv API (export.arxiv.org), all titles read: all:"Geronimus polynomials" (5 hits), abs:"circular arc" AND
  abs:"orthogonal polynomials" (2), abs:"constant Verblunsky coefficients" (2), abs:"bounded orthonormal basis" (2),
  abs:"uniformly bounded orthonormal" (11), abs:"orthonormal basis" AND abs:"exponentials" AND abs:"uniformly bounded" (1),
  abs:Nazarov AND abs:Oberlin AND abs:Thiele (5), au:Golinskii AND ti:"unit circle" (3), au:Golinskii AND abs:arc (1).
  Relevant: B. Simanek, arXiv 1708.05781, *Universality at an endpoint for orthogonal polynomials with Geronimus-type
  weights*, Thm 3.1 (closed Chebyshev-U formula for the Geronimus polynomials; see Lemma 5.3 below), and GNV (math/9510211).
  Different settings: 2610.14160 and 2610.29946 (uniformly bounded orthonormal bases of homogeneous polynomials on complex
  spheres, Rudin's problem), 2609.37790 (low-dimensional approximation of uniformly bounded orthonormal systems).
- Read directly: L. Golinskii, P. Nevai, W. Van Assche (GNV), *Perturbation of orthogonal polynomials on an arc of the unit
  circle*, J. Approx. Theory 83 (1995), no. 3, 392–422 [arXiv math/9510211], §2: explicit polynomials (15)–(20), bounds
  (21)–(23), and on p. 7 the weight and the mass-point condition, quoted from Geronimus' monograph (their ref. [19],
  formulas (XI.26)–(XI.27), p. 94); Simanek, loc. cit., Thm 3.1 and bibliography; Watson (1922) §13.74 (OCR text); DLMF
  §§10.14 and 10.18 (neither states (W); §10.14 refers to Landau (1999, 2000) for further monotonicity properties).
  Located, not read in full: L. Golinskii, *Geronimus polynomials and weak convergence on a circular arc*, Methods Appl. Anal.
  6 (1999), no. 4 (doi 10.4310/maa.1999.v6.n4.a1; by its introduction, §2 collects explicit formulas for the Carathéodory
  function, the weight and the orthonormal polynomials of the Geronimus class); Golinskii, J. Approx. Theory 95 (1998), no. 2,
  229–263; Golinskii–Nevai–Pintér–Van Assche, J. Approx. Theory 96 (1999) 1–32; Lubinsky–Nguyen, Comput. Methods Funct. Theory
  13 (2013) 91–106 (interior universality on an arc, via the closed form); B. Simon, OPUC Part 1 (2005), §1.6 (Geronimus
  polynomials). Web searches on bounded orthonormal bases of exponential sums and on the NOT question: nothing beyond the
  source.

### B.3 Verdicts

| result | novelty |
|---|---|
| Lemmas 1.1–1.3 | KNOWN / immediate from the definitions |
| Lemma 1.4, Cor 1.5 (limits, reduction to lattice subsets / lacunary polynomials on arcs) | NEW AS FAR AS WE CAN TELL in this context (not in the source or citing works), but a routine compactness argument; an observation, not a result |
| Rem 1.6 | KNOWN in substance (endpoint size N²/|J| of the Legendre Christoffel function) |
| Prop 2.1 | KNOWN (Bernstein's Legendre inequality; Szegő's book); zero-width limit of NOT's localized case |
| Prop 3.1 | KNOWN (trivial orthogonality on a period) |
| Lemma 4.1, Cor 4.2 | KNOWN (Neumann series in the ℓ¹ column algebra; Löwdin symmetric orthonormalisation) |
| Thm 4.3 | KNOWN in substance: NOT's separated case ("easy", method indicated in their §3); new only the explicit constants γ_0, C |
| Lemma 5.2 (Geronimus density) | KNOWN: the Geronimus measure of the constant coefficients α_n ≡ −a, with its weight and the absence of a mass point (GNV 1995, p. 7, from Geronimus' monograph; Golinskii 1999, §2; Simon OPUC 1, §1.6). Caveat for whoever compares: the density displayed in GNV p. 7 has total mass 1 − a for real a ∈ (0,1) (checked numerically), i.e. a factor 1/|1 − a| is missing there; the constructor's normalisation (mass 1, also confirmed by the Gram check of §A.6) is the correct one |
| Lemma 5.3 (explicit formula) | KNOWN: the same identity as Simanek (arXiv 1708.05781) Thm 3.1, φ_n(z) = z^{n/2}[U_n(x) − (1+ᾱ)(ρ√z)^{−1}U_{n−1}(x)], x = (z+1)/(2ρ√z): with α = −a and x = cos κ it becomes the constructor's formula after sin((n+1)κ)/sin κ = cos nκ + cot κ sin nκ (checked by hand); equivalent to GNV (15)–(17) (transfer-matrix eigenvalues) |
| Lemma 5.4 (bound (7/3)^{1/2} on the middle third, uniform in the arc) | NEW AS FAR AS WE CAN TELL, but a short corollary of the known formula. GNV state |φ̂_n| ≤ C·min(n, v_α(θ)), v_α(θ) = sin(θ/2)|cos α − cos θ|^{−1/2} ((21)–(22)), and |φ̂_n| ≤ C(ε) at distance ≥ ε from the endpoints ((23)), with unspecified constants depending on a; on the middle third v_α lies between √2/β and 3/(2β) (small β), so no bound uniform in the arc length follows. Simanek's results are endpoint asymptotics, not uniform bounds |
| Lemma 5.5, **Thm 5.1** (all APs, every step, C = (π/√3)^{1/2}) | **NEW AS FAR AS WE CAN TELL** as a statement about the NOT problem: the source covers APs only for δ ≲ C_εN^{−ε} (localized) or δ > 2π (separated, 2π reading); no citing work or OPUC paper found states it |
| Prop 6.1 | KNOWN technique (Schur-test gluing + Löwdin) |
| Lemma 6.2 | standard computation (linearisation of U_kU_l; DLMF 10.9.2 Bessel integral; Landau's bound) |
| Thm 6.3, Thm 6.3′ | NEW AS FAR AS WE CAN TELL (no prior construction for clustered spectra in this setting), routine given Lemma 6.2 and the classical Bessel bounds; modest, since the gap scale n_*² is far above the critical scale n_* |
| Lemma 6.4, Cor 6.5 | routine perturbation; new only in context |
| Rem 6.6 | KNOWN (Σ_j|u_j(x)|² = K_w(x,x); Borwein–Erdélyi) |

---------------------------------------------------------------------------------------------------------------------------

## C. Overall verdict and recommendation

**Overall verdict: VALID WITH FIXES.** No fatal error. Every proof in §§1–6 was checked line by line, every constant
recomputed, every cited theorem's exact statement checked (Hermite–Genocchi; Herglotz, Geronimus' theorem and the Szegő
recursion as in Simon's OPUC; Bernstein's Legendre bound; Landau 2000; Watson §13.74). The main theorem (Thm 5.1) was
re-derived and tested independently: Verblunsky coefficients of the claimed density (to 10^{−124}), the explicit formula
(to 10^{−38}), the middle-third bound (true max 1.0607 vs 1.528), the weight bounds (true range [1/3, 4/(3π)] vs
[0.234, 4/(3π)]) and an end-to-end orthonormalisation in the x-variable (agreement 10^{−10}). The fixes F1–F6 (§A.9) are
wording, citations and tags. Two upgrades result: Thm 6.3 and **Thm 6.3′ are unconditional** ((W) is Watson's theorem).
The two alarms raised during the audit (max W > 4/(3π); unstable Verblunsky extraction) were floating-point artefacts and
disappeared in high precision.

**What can be claimed, and how to credit it.**
1. **Thm 5.1 (arithmetic progressions of every step, every N, C = (π/√3)^{1/2} ≈ 1.347; numerically ≈ 1.03)** — the one
   genuinely new partial result. Credit: the weight is the transplanted Geronimus measure with constant Verblunsky
   coefficients −cos(3δ/4) and the basis its orthonormal polynomials. Lemmas 5.2–5.3 should be presented as classical, with
   citations (Geronimus' monograph; Golinskii–Nevai–Van Assche 1995, §2; Golinskii 1999, §2; Simanek, arXiv 1708.05781,
   Thm 3.1; Simon OPUC 1, §1.6);
   the self-contained proofs can stay as a convenience. New: the uniform middle-third bound (Lemma 5.4), the transplantation
   and admissibility bounds (Lemma 5.5), and the observation that this settles the NOT question for all arithmetic
   progressions, including the regime N^{−ε} ≪ δ < 2π/3 that neither special case of the source covers. Per ROLES.md, it
   still needs a blind reconstruction before the NOTE can mark it audited/proved.
2. **Thm 6.3′ (confluent clusters with gaps ≥ 4.6n_*², C = 1.03), unconditional**, crediting Watson §13.74(1) /
   Schafheitlin (1906) for (W); Thm 6.3 is then superseded. Minor result; state it as such.
3. **Thm 4.3** only as "a complete proof, with explicit constants, of the separated case asserted without proof by
   Nazarov–Oberlin–Thiele (in their published version: 'easy')", not as a new result.
4. Prop 2.1, Prop 3.1, Lemma 4.1/Cor 4.2, Prop 6.1, Rem 6.6: classical/standard; cite, do not claim.
   Lemma 1.4/Cor 1.5: a routine but useful structural observation (Problem A ⟺ lacunary polynomials on arcs).
5. Do not claim: Problem A, the two-cluster lemma TC, or NOT's localized case in general (not proved except for APs).
6. NOTE updates: L7 → [proved] (Landau); L7′ → [proved] (Watson §13.74(1)); fix the "A(w_0) ⟹ A (same C)" line (F1); record the
   published wording of the source (B.1).

(status: complete, 2026-12-08)
