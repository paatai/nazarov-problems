# Constructor C (third pass): N138, Nazarov's L¹ inequality at Δ = 1

Status: **open problem; not settled.** This pass gives a large numerical search that finds no counterexample, two new positive theorems with full proofs and explicit constants, a structural corollary that strengthens Corollary E of the paper, and a proved model lemma that explains why 1-separation should suffice.

Tags: [proved] = complete proof here (or a verbatim reuse of a proved lemma of `paper/mps-inequality/main.tex`, cited by its number there); [numerical] = floating-point computation, not a proof; [heuristic] = model computation or argument with an identified gap; [failed] = tried and did not work.

Notation as in the paper. I = [−1/2, 1/2], e_x(t) = e(xt) = e^{2πixt}, f = Σ a_λ e_λ, R(λ) is the rank of λ in Λ, W(a) = Σ|a_λ|/R(λ), ρ(Λ,a) = ∫_I|f|/W(a), and C_{Z,N} is the integer optimum for N points. Also ‖x‖ = dist(x, Z), κ_M = 2+√2 and E_η = 1/(1−e^{−η}). The cutoffs are v_δ = (1+z)/(1+z+δ). Lemma numbers refer to the paper: Lemma 2.1 (absorption), 2.2 (Bessel), 2.3 (contour identity, here "Lemma R"), 2.4 (MPS pieces), 2.5 (cutoffs), 2.6 (J bound), Proposition 2.7 (dual of a lattice run).

---

## 0. Main results

1. **[numerical] No counterexample.** I searched every family suggested in the brief, with coefficients optimized throughout (§2):
   - Kadec-type bounded twists;
   - dyadic and equal-length runs with optimized twists;
   - the fixed dyadic twist ½ of the paper's Question 7.2 (the ratio rises with the number of junctions, §2.4(j));
   - Sturmian and alternating gap patterns;
   - two interleaved cosets;
   - a dense class with total twist ≤ V, optimized jointly over the set.

   The best ratio to the integer optimum is ≥ 0.83 except where the optimizer *dilates* part of the set. Non-integer gaps are used only as (local) dilation; in the dense class all of the twist budget goes into the first 2–5 gaps, giving 0.74–0.78 at V = 8. In every family without free global dilation, the ratio increases with N, and it never trends to 0. In the class of gaps in [1, G], the joint optimum over all gaps *and* coefficients is the uniform dilation by G, to within 0.05%.

   The unrestricted joint optimum (all gaps in [1,4], continued from constructor A's N = 128 optimum to N = 512, §2.4(i)) is a tapered dilation: the median gap rises to 1.9855, i.e. toward 2⁻, and no gap is below 1.2. Its ratio is 0.5680, 0.5612, 0.5569, 0.5521, 0.5494 at N = 128, 192, 256, 384, 512. This decrease is slow and slowing, and the extrapolated limit is ≈ 0.4–0.5, depending on the model. This is the m = 1 dilation staircase (ratio → ½ for gaps ↑ 2), and it suggests that C(Δ) is constant on [1, 2), with C(1) ≈ C_Z/2.

2. **[proved] Theorem G (slowly twisted sets).** Suppose Λ is 1-separated and its fractional parts are κ-Lipschitz in log-rank:

   ‖λ_k − λ_i‖ ≤ κ·log(k/i) for all i < k.

   Then ∫_I|f| ≥ c_G(κ)·W(a), with c_G(10⁻³) ≥ 1/166.9 and c_G(5·10⁻³) ≥ 1/687. Every gap may be non-integer, and the twist may grow without bound (λ_j = n_j + κ log j for any increasing integers n_j). No earlier result covers this class. The proof needs neither Ingham's inequality nor any absorption.

3. **[proved] Theorem H and Corollary I (slowly twisted segments are protected).** Theorem D of the paper (protected lattice runs) extends from lattice runs to slowly twisted segments, with C_H(10⁻³) ≤ 583.7. Hence, if ρ(Λ,a) ≤ ρ, then Λ has at least 1/(583.7ρ) − 1 gaps with ‖λ_{l+1} − λ_l‖ > 10⁻³·log(1+1/l).
   - A negative answer needs unboundedly many *fast* twist changes. Non-integer gaps alone, which is what Corollary E counts, are not enough.
   - Twists that drift slowly, even ones that equidistribute mod 1, are harmless.

4. **[proved] Lemma M (endpoint model) + [heuristic] + [numerical]: the endpoint mechanism.**
   - Near t = ±1/2, a log-twist δ_λ = κ log λ acts on the two endpoint germs as a Mellin rotation by τ = 2πκ.
   - Lemma M (exact): the model endpoint mass F(γ) + F(τ−γ) is ≥ 2, the integer value, for τ ≥ 0. For τ < 0 it can be as small as 2F(τ/2) ≈ 2(π|τ|)^{1/2}e^{−π|τ|/2}.
   - 1-separation is exactly the condition τ ≥ 0, since it forces the twist to be non-decreasing.
   - Numerically, at N = 512 with endpoint-concentrated coefficients: the forbidden sign κ = −1/2 gives ρ = 0.15. The integer case gives 0.44, and the admissible signs κ = +1/2, +1 give ρ ≥ 0.85.
   - With optimized coefficients at N = 256 and all gaps within 10% of 1: ratio 0.95 for κ = +1, against 0.068 for κ = −1 (gaps 1 − 1/(j+10)) (§2.4(h), §6).
   - For the forbidden sign the ratio falls with N: at κ = −½ it is 0.43, 0.26, 0.17 at N = 64, 256, 1024 [numerical].
   - With tapered amplitudes the model ratio is (F(γ) + F(τ−γ))/(2π). At τ = 0 this is exactly the paper's bound C_Z ≤ 1/π, and for κ < 0 its minimum is F(πκ)/π (≈ 0.007 at κ = −½). So relaxing 1-separation to gaps 1 − c/rank should make the constant degenerate at least exponentially in c, but not vanish for fixed c [heuristic, §6.3].

5. **[proved] Three small facts (§5).**
   - Bounded twist, Littlewood coefficients: ∫|f| ≥ ‖D_N‖₁ − πV.
   - Averaging over rotations: for Λ ⊂ q⁻¹Z, the average of ρ(Λ, a·e(kλ)) over k is ≥ C_Z.
   - **Periodic patterns:** every 1-separated periodic pattern (L translates of gZ) gives ρ ≥ C_Z/(g‖V⁺‖_{1→1}) uniformly in the number of periods, where V is the Vandermonde matrix of the nodes e(r_i/g). So counterexamples must be aperiodic or have unbounded periods.

6. **Smallest missing lemma (§7).** An L¹ junction estimate at jump ½ with a cost that sums over geometrically spaced junctions. Concretely: a dual for one junction of jump ½ that has relative error ≤ ρ_0 < 1 in the junction zone, leakage decaying like (rank ratio)^θ, and the MPS product form, so that the duals of different junctions combine into one bounded T. This would settle sets in Z ∪ (Z+½) whose coset changes once per dyadic scale (the paper's Question 7.2).
   - [proved, classical] Across a junction with jump β, the cross Gram block of the exponentials is |sin πβ|·(a Hilbert matrix)/π, with norm → |sin πβ|. So it degenerates exactly at β = ½, which is Ingham's L² counterexample.
   - [heuristic] Hence L²/Neumann corrections of the global dual can work at best for β ∉ ½ + Z, and are exactly critical at β = ½.
   - Theorem A's Ingham absorption costs O(1) per junction, which does not sum.

---

## 1. Setting: rank parametrization

Write λ_j = j + δ_j (j = rank). Then Λ is 1-separated ⟺ δ is non-decreasing. A gap is non-integer ⟺ δ_{j+1} − δ_j ∉ Z. Two ways to have many non-integer gaps:

- (i) Bounded total twist V = δ_N − δ_1, made of many small jumps (Kadec-type families). The set has density 1, and dilation is impossible.
- (ii) Unbounded twist growth. If the growth is linear, the set is a (partial) dilation. Dilation is the known gain mechanism: C(Δ) ≤ (2m−1)/(2mπ) for 1 ≤ Δ < 2m (the paper, via Hardy-type polynomials), and constructor A's extremals are tapered dilations.

The proved results of §3–§4 cover a third regime: (iii) twist growth at logarithmic speed (fractional parts κ-Lipschitz in log-rank), with *every* gap allowed to be non-integer.

---

## 2. Numerical search for counterexamples [numerical]

### 2.1 Method

Code: `code_C/ccore.py` (core) and `code_C/fam_C.py`, `dense_C.py`, `mellin_C.py` (families).

- **Objective.** ρ(Λ,a) is evaluated with Gauss–Legendre quadrature on I, using M ≈ 3·span + 256 nodes. The smoothed objective is ∫√(|f|²+ε²)/Σ√(|a_j|²+ε_a²)/j, with ε ↓ 10⁻⁵.
- **Gradients.** Analytic gradients in the coefficients and, for joint runs, in the frequency parameters (gaps, junction jumps, or the softmax twist parameters of the dense class).
- **Optimizer.** L-BFGS(-B) with several starts: ones, Hardy profile, alternating, random phases, translated Hardy, and endpoint-Mellin starts.
- **Final value.** Every reported ρ is re-evaluated without smoothing by composite Gauss–Legendre (6 panels per unit length, 24 nodes). Where marked "graded", the graded quadrature of the paper's `core.py` is used, refined at the zeros of |f|.
- **Validation** (`t_validate.py`, `t_joint.py`, `t_smoke.py`, `t_grad.py`):
  - the integer optima reproduce constructor A's C_{Z,N} (0.48738 at N = 64);
  - two-block θ = ½ sets reproduce the paper's ratios 0.95–0.97;
  - all gradients agree with finite differences to about 10⁻¹⁰ relative.
- **Scope.** All optimizations are local, so every ratio below is an *upper bound* on the infimum within the family (up to quadrature error ≤ 10⁻⁶ relative). Each "ratio" is the best ρ found divided by C_{Z,N} at the same N.

Integer references C_{Z,N} (this pass, consistent with A):

| N | 7 | 15 | 31 | 63 | 64 | 127 | 128 | 255 | 256 | 511 | 512 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C_{Z,N} | 0.63999 | 0.56923 | 0.52189 | 0.48803 | 0.48738 | 0.46267 | 0.46242 | 0.44301 | 0.44291 | 0.42738 | 0.42734 |

### 2.2 Families and results

**(a) Bounded gaps, joint optimization over all N−1 gaps in [1, G] and all coefficients** (`log_bgap*.txt`). Starts: uniform dilation by G, integers, midpoint, random. Ratio to C_{Z,N}:

| G | N=32 | N=64 | N=128 | N=256 |
|---|---|---|---|---|
| 1.10 | 0.9195 | 0.9176 | 0.9161 | 0.9152 |
| 1.25 | 0.8233 | 0.8190 | 0.8158 | 0.8135 |
| 1.50 | 0.7107 | 0.7022 | 0.6960 | 0.6914 |

In every case the optimum found is the *pure dilation by G* (ratio to the dilation's own optimum 0.999–0.9999): all gaps go to the upper bound. No start converged to a configuration with unit gaps, mixtures or alternations. [numerical]

**(b) Dyadic runs** {2^i, …, 2^{i+1}−1}, i < m (N = 2^m − 1), with the m−1 junction jumps β_i ∈ [0,2] optimized jointly with a (`log_dyadic.txt`):

| m (N) | 3 (7) | 4 (15) | 5 (31) | 6 (63) | 7 (127) | 8 (255) | 9 (511) |
|---|---|---|---|---|---|---|---|
| ratio | 0.8571 | 0.8594 | 0.8752 | 0.8799 | 0.8972 | 0.8993 | 0.9314 |

The ratio *increases* with m. The optimal jumps are 0.35–0.64 at low ranks (local dilation of the heavy low-rank part) and often 0 higher up. This is the paper's Question 7.2 family; the data support a positive answer.

**(c) k equal runs of length L, junction jumps optimized** (`log_equal8.txt`, `log_equal32.txt`):

| | k=2 | k=4 | k=8 | k=16 | k=32 | k=64 |
|---|---|---|---|---|---|---|
| L=8 (N=8k) | 0.9776 | 0.8948 | 0.9102 | 0.8823 | 0.8931 | 0.8399 |
| L=32 (N=32k) | 0.9952 | 0.9224 | 0.9817 | 0.8839 | – | – |

The optimal jumps are 0.6–0.9 at most junctions and 0 at some (inspected in `out_equal8.json`). The mean gap is about 1.1, i.e. the jumps implement an almost uniform local dilation; they never sit at the bound 2 and form no cancellation pattern. The k = 64 value 0.84 is below the uniform-dilation-by-mean-gap estimate (≈ 0.93) because the dilation is concentrated at low ranks. It stays far above the fully free optimum (ratio 0.568 at N = 128, constructor A).

**(d) Kadec-type bounded twist** λ_j = j + δ_j, δ non-decreasing in [0, V], fixed profiles (log, √, linear, dyadic steps, Cantor staircase, random steps), with coefficients optimized (`log_kadec.txt`):

| N | V=0.25 | V=0.5 | V=1 | V=2 |
|---|---|---|---|---|
| 64 (worst profile) | 0.9781 | 0.9632 | 0.9318 | 0.8867 |
| 256 (worst profile) | 0.9866 | 0.9774 | 0.9573 | 0.9234 |

The worst profile is always "log" (δ_j = V log j/log N) or "dyadic steps", i.e. the profiles that put the twist at the low ranks. All ratios *increase* from N = 64 to N = 256. Bounded twists look asymptotically harmless; compare Proposition 5.1 for flat coefficients. (The N = 1024 sweep was stopped for time.)

**(e)–(j)** Sturmian/period-2 gaps, two interleaved cosets, the dense class optimized jointly, log-twists of both signs, the free continuation, and fixed dyadic twists are in §2.4.

### 2.3 What the numerics say about the critical constant [numerical]

- In every family without free global dilation, the best ratio to C_{Z,N} *increases* with N. These families are: bounded total twist (fixed profiles, or jointly optimized), fixed-length runs, junction-only freedom, and interleaved cosets.
- At the largest N tested it is ≥ 0.84, except for the dense class with V = 8 (0.78 at N = 256). There the whole gain comes from dilating the first 3–5 gaps to ≈ 1.7, an effect of relative size O(1/log N).
- Whenever non-integer gaps help, they help as dilation: gaps are pushed up uniformly over a range of ranks, usually the lowest ones.
- In the bounded-gap class the joint optimum is exactly the dilation by the largest allowed gap.

This matches the free optimum. For constructor A it was a tapered dilation, ratio 0.683 → 0.568 for N = 8 → 128. Continued here to N = 512 (§2.4(i)), the ratio is 0.549, the median gap rises to 1.9855 (approaching 2 from below), and the minimal gap stays ≥ 1.2. It also matches the endpoint mechanism of §6. The data are consistent with:

- **C(1) > 0**;
- the infimum over 1-separated sets being approached by tapered dilations by 2 − o(1), so that **C(Δ) is constant on [1, 2)**, which would answer the paper's question "is C(1) = C(Δ₀) for some Δ₀ > 1" with any Δ₀ < 2;
- **lim C_N(1)/C_{Z,N} ≈ 0.4–0.5**, plausibly ½, i.e. C(1) = C_Z/2 [heuristic extrapolation].
  - The ratios 0.5612, 0.5569, 0.5521, 0.5494 at N = 192, 256, 384, 512 are still decreasing, slowly.
  - Two-parameter fits give 0.49 (1/log N), 0.42 (1/√log N) and 0.39 (log log N/log N).
  - A limit below ½ would mean that the tapering at the ends of the free optimum beats pure dilation asymptotically. The data cannot decide this.

  The paper proves C_Z ≤ 1/π and C(Δ) ≤ 1/(2π) on [1,2) (the proposition labelled `prop:hardy` in `main.tex`). So C(1) ≤ 1/(2π) ≈ 0.159 is known, and the extrapolation suggests C(1) is of that size. The finite-N values (C_512(1) ≤ 0.2348, C_{Z,512} ≤ 0.4273) are still far from their limits because of the slow logarithmic convergence in N.

Nothing in the data suggests that unboundedly many non-integer gaps (Corollary E) or fast twist changes (Corollary I) can drive ρ to 0.

### 2.4 Further families

**(e) Sturmian and period-2 gaps** (`log_sturm.txt`). Gaps 1 + ε·s_j, with s_j the golden Sturmian word, or s_j alternating 0/1. Coefficients optimized; each value is compared with the uniform dilation by the same mean gap ("dil").

| N | ε | Sturmian | (dil) | period 2 | (dil) |
|---|---|---|---|---|---|
| 256 | 0.1 | 0.9518 | 0.9458 | 0.9571 | 0.9559 |
| 256 | 0.3 | 0.9068 | 0.8539 | 0.8639 | 0.8788 |
| 256 | 0.6 | 0.9704 | 0.7481 | 0.7549 | 0.7858 |
| 256 | 0.9 | 0.9572 | 0.6700 | 0.7171 | 0.7130 |

Period-2 gaps behave like the dilation by the mean gap (they are periodic, see Proposition 5.3). The quasi-periodic Sturmian pattern is much *worse* for the optimizer than dilation: the ratio is 0.91–0.97 for every ε. N = 64 is similar.

**(f) Two interleaved cosets** Z and Z+θ, runs of length L alternating, jumps θ and 1−θ (`log_inter.txt`):

| θ, L | k = 2 | 4 | 8 | 16 | 64 | 128 |
|---|---|---|---|---|---|---|
| ½, L = 4 | – | 0.8760 | – | 0.8623 | 0.8526 | 0.8488 (N=512) |
| ½, L = 16 | 0.9585 | 0.9874 | 0.9796 | 0.9768 (N=256) | – | – |
| 0.1, L = 16 | 0.9970 | 1.0106 | 1.0577 | 1.0635 | – | – |

The L = 4 column converges: the successive decrements are 0.0137, 0.0097, 0.0038. These sets are periodic, so Proposition 5.3 already proves a k-independent bound for them.

**(g) Dense class, joint optimization** (`dense_C.py`, `log_dense.txt`). All gaps ≥ 1 with total twist Σ(g_j − 1) ≤ V, parametrized as g_j = 1 + V·softmax_j(x) with a slack variable, so the set has density 1 and cannot dilate. Joint L-BFGS over (x, a), 5 starts.

| V | N=64 | N=128 | N=256 |
|---|---|---|---|
| 0.5 | 0.9077 | 0.9181 | 0.9272 |
| 2 | 0.8087 | 0.8180 | 0.8417 |
| 8 | 0.7383 | 0.7675 | 0.7807 |

In every case the optimizer spends the budget on the *first 2–5 gaps*, making them 1.3–1.78 (a local dilation of the heavy low ranks). It leaves the rest at 1, and for V = 8 it does not use the whole budget (total twist 3.95–6.14). Ratios increase with N for every V, consistent with bounded twist being asymptotically harmless. No twist pattern at higher ranks was ever selected.

**(h) Log-twists, both signs, optimized coefficients** (`mellin_C.py`, `log_mellin.txt`). λ_j = s·j + κ log(j + j_0), j_0 = 10|κ|, so every gap is within 10% of s.

| s | κ | min gap | N=64 | N=256 |
|---|---|---|---|---|
| 1 | +0.5 | 1.007 | 0.9555 | 0.9626 (N=1024: 0.9688) |
| 1 | +1.0 | 1.014 | 0.9452 | 0.9526 |
| 1 | −0.5 (gaps < 1, not admissible) | 0.923 | 0.4326 | 0.2624 (N=1024: 0.1656) |
| 1 | −1.0 (gaps < 1, not admissible) | 0.913 | 0.2304 | 0.0684 |
| 2 | +1.0 | 2.014 | 0.9800 | 1.0079 |
| 2 | −1.0 (admissible) | 1.913 | 0.6597 | 0.6072 |

This is the endpoint mechanism of §6 in its cleanest form:

- An *increasing* logarithmic twist (admissible at density 1) costs nothing beyond the mild low-rank dilation from gaps 1 + κ/(j+j_0).
- A *decreasing* one drives the ratio far down: 0.068 at N = 256 for κ = −1, and 0.43, 0.26, 0.17 at N = 64, 256, 1024 for κ = −½. That twist needs gaps 1 − |κ|/(j+j_0), i.e. a violation of 1-separation by O(1/j). The tapered endpoint model predicts a positive but exponentially small limit F(πκ)/π (§6.3), so this is degeneration rather than proven failure.
- At density ½, where both signs are admissible, it is again the decreasing twist that helps the optimizer.

**(i) Free joint optimization at large N** (`dense_C.py free`, `log_free.txt`). Continuation from constructor A's N = 128 optimum: its gap profile and j·a_j are interpolated, then all N−1 gaps in [1,4] and all coefficients are optimized jointly.

| N | 128 (A) | 192 | 256 | 384 | 512 |
|---|---|---|---|---|---|
| best ρ | 0.2626 | 0.25280 | 0.24666 | 0.23928 | 0.23480 |
| C_{Z,N} | 0.4624 | 0.4505 | 0.4429 | 0.4334 | 0.4273 |
| ratio to C_{Z,N} | 0.5680 | 0.5612 | 0.5569 | 0.5521 | 0.5494 |
| median gap | 1.9704 | 1.9750 | 1.9810 | 1.9843 | 1.9855 |
| min / max gap | 1.665 / 1.977 | 1.564 / 1.983 | 1.248 / 1.987 | 1.213 / 1.991 | 1.213 / 1.992 |

No gap is below 1.2 and the separation constraint is never active.

- The ratio decreases by 0.0091 from N = 192 to 384 and by 0.0075 from N = 256 to 512, so the decrease per doubling of N is slowing.
- Two-parameter fits r_N = r_∞ + c·X_N to N = 192–512 (`fit_free.txt`) give r_∞ = 0.486 for X = 1/log N, 0.417 for X = 1/√log N, and 0.393 for X = log log N/log N. All three have residuals ≤ 4·10⁻⁴.
- So the limiting ratio is ≈ 0.4–0.5 [numerical, model-dependent extrapolation]. Nothing points to 0. The extremal configurations are tapered dilations whose bulk gap *increases toward 2 from below*, while the ratio decreases slowly toward ½.

This is exactly the dilation staircase at m = 1. For gaps g < 2, ∫_I|P(gt)|dt covers one full period of P plus a remainder that can carry almost no mass, so the ratio tends to ½ as g ↑ 2. At g = 2 the gain disappears.

**(j) Fixed dyadic twist: the paper's Question 7.2 family.** λ = (R−1) + β⌊log₂R⌋, so the coset changes by β at every rank 2^i and N = 2^m − 1 has m − 1 junctions. Coefficients optimized.
- The first run (`dyadfix_C.py`, `log_dyadfix.txt`) used only the deterministic starts.
- For β = ½ the rerun (`dyadfix2_C.py`, `log_dyadfix2.txt`) added 2 random starts, 2 endpoint-concentrated starts, and a continuation start from the optimum at m − 1.

| m (N) | 5 (31) | 6 (63) | 7 (127) | 8 (255) | 9 (511) | 10 (1023) |
|---|---|---|---|---|---|---|
| β = ½, first run | 1.0329 | 0.9106 | 1.0712 | 1.0838 | 0.9905 | 1.0988 |
| β = ½, rerun | 0.8903 | 0.9106 | 0.9235 | 0.9423 | 0.9558 | 0.9686 |
| β = ¼ | 0.9644 | 0.9754 | 0.9832 | 0.9890 | 0.9938 | 0.9977 |

- The first-run values > 1 for β = ½ were optimizer misses. In the rerun the best start was the continuation start at m = 7, 8, 9, the alternating start at m = 6, and a random start at m = 5, 10. The β = ¼ row is from the first run only. It is smooth and monotone, but it is also only an upper bound.
- With the extra starts the ratio increases monotonically with the number of junctions: 0.890 → 0.969.
- At β = ½ the ratio stays below that at β = ¼, as the Gram/Hilbert picture of §7 suggests (the junction block has norm |sin πβ|). But the gap closes as m grows.
- So the simplest open family looks numerically harmless, and its ratio may even tend to 1. This supports a positive answer to Question 7.2.

---

## 3. Theorem G: slowly twisted sets [proved]

**Theorem G.** Let Λ = {λ_1 < … < λ_N} be 1-separated and κ ≥ 0, and suppose

  (H_κ) ‖λ_k − λ_i‖ ≤ κ log(k/i) for all 1 ≤ i < k ≤ N.

Let 0 < η ≤ 1 and 0 < ε ≤ e^{−1/2}, put L = log(1/ε), and

  ρ_0 = 8κ_M η + 4ε + κ (7 + 2 log 2 + 12 L + 4 L²).

If ρ_0 < 1, then for every a,

  ∫_I |f_{Λ,a}| ≥ ((1 − ρ_0)/E_η) · W(a).

With (κ, η, ε) = (10⁻³, 0.0148, 0.0119): ρ_0 = 0.5920 and ∫|f| ≥ W/166.9. With (5·10⁻³, 0.0073, 0.0458): ρ_0 = 0.7997 and ∫|f| ≥ W/687. With κ = 0 (and ε → 0) it gives the MPS inequality with constant 1/110.3. (`code_C/constants_C.py`, output `constants_C.txt`.)

*Sufficient conditions.* Since ‖λ_k − λ_i‖ ≤ Σ_{l=i}^{k−1}‖λ_{l+1} − λ_l‖, (H_κ) holds if ‖λ_{l+1} − λ_l‖ ≤ κ log(1 + 1/l) for every l. It holds in particular if ‖λ_{l+1} − λ_l‖ ≤ κ/(l+1), and, with 2κ in place of κ, if ‖λ_{l+1} − λ_l‖ ≤ κ/l (since 1/l ≤ 2 log(1+1/l)). Examples: λ_j = n_j + κ log j, and λ_j = n_j + κ log log(j+2), for arbitrary increasing integers n_j.

**Construction (the global twisted MPS dual).** Let u_λ = ā_λ/|a_λ| (u_λ = 1 if a_λ = 0). For j ≥ 0 let Λ_j = {λ : 2^j ≤ R(λ) < 2^{j+1}} and

  f_j = Σ_{λ∈Λ_j} (u_λ/R(λ)) e_{−λ},  h_j = |f_j|^♮,  g_j = exp(−η Σ_{r>j} h_r),  φ_j = v_{δ_j}, δ_j = ε² 2^{−j},  T = Σ_j f_j g_j φ_j.

Here f_j is regarded as a bounded function on T ≅ I (it may jump at ±1/2); ψ^♮ and the Hardy-space facts are as in §2.1 of the paper. This is the construction of Lemma 2.4 with *all* of Λ, ranks R, and non-integer frequencies.

**Step 1 (the MPS facts).**

1. ‖f_j‖_∞ ≤ 1, because |Λ_j| ≤ 2^j and every weight is ≤ 2^{−j}.
2. ‖f_j‖_2 ≤ (2 Σ_{λ∈Λ_j} R(λ)^{−2})^{1/2} ≤ √2·2^{−j/2}. This is Lemma 2.2: its proof shows ∫_I|Σ c_k e_{μ_k}|² ≤ 2Σ|c_k|² for 1-separated μ_k, applied here to the 1-separated set −Λ_j.
3. As in Lemma 2.4(i), g_j ∈ H^∞, |g_j| ≤ 1 in 𝔻, and |g_j| = exp(−η Σ_{r>j}|f_r|) on T.
4. As in Lemma 2.4(ii), with ‖ψ^♮‖_2 ≤ √2‖ψ‖_2:

   ‖g_j − 1‖_2 ≤ η√2 Σ_{r>j}‖f_r‖_2 ≤ 2η Σ_{r>j} 2^{−r/2} = √2 κ_M η 2^{−j/2}.

5. By Lemma 2.5, |φ_j| ≤ 1 and ‖φ_j − 1‖_2 ≤ (ε/√2)2^{−j/2}. Hence

   ‖g_jφ_j − 1‖_2 ≤ β 2^{−j/2}, β := √2 κ_M η + ε/√2.

6. Lemma 2.4(iii), whose proof uses only ‖f_j‖_∞ ≤ 1 and |g_j| = e^{−ηs_{j+1}} on T, gives |T| ≤ E_η a.e.

**Step 2 (pairings).** Fix λ ∈ Λ, write y = R(λ), and let J be such that λ ∈ Λ_J, so 2^J ≤ y < 2^{J+1}. For μ ∈ Λ write x = R(μ). Then

  ∫_I e_λ T = Σ_j ∫_I e_λ f_j g_j φ_j.

- **Case j ≥ J.** Write f_jg_jφ_j = f_j + f_j(g_jφ_j − 1). By Cauchy–Schwarz and Step 1,

  |∫_I e_λ f_j(g_jφ_j − 1)| ≤ ‖f_j‖_2‖g_jφ_j − 1‖_2 ≤ √2 β 2^{−j}.

  Also ∫_I e_λ f_j = Σ_{μ∈Λ_j}(u_μ/x) s(λ−μ), where s(z) = sin(πz)/(πz) and s(0) = 1. The term μ = λ (present iff j = J) is u_λ/y.

- **Case j < J.** Every μ ∈ Λ_j has x < 2^J ≤ y, hence μ < λ and λ − μ ≥ y − x ≥ 1 (1-separation). By Lemma R applied to V = g_jφ_j ∈ H^∞, with |g_jφ_j(−r)| ≤ (1−r)/(1−r+δ_j) (Step 1 and Lemma 2.5):

  |∫_I e_{λ−μ} g_jφ_j| ≤ (|sin π(λ−μ)|/π) ∫_0^1 r^{λ−μ−1} (1−r)/(1−r+δ_j) dr ≤ (|sin π(λ−μ)|/π) · min{1/(λ−μ), 1/(δ_j (λ−μ)²)}.

  Since 2^{j} ≤ x for μ ∈ Λ_j, we have δ_j ≥ ε²/x.

- **Summing.** Σ_{j≥J} √2β2^{−j} ≤ 2√2β 2^{−J} < 4√2β/y, so

  y·|∫_I e_λ T − u_λ/y| ≤ 4√2 β + Σ_{μ≠λ} (y/x) K(λ,μ),

  where:
  - K(λ,μ) = |s(λ−μ)| if x ≥ 2^J;
  - K(λ,μ) = (|sin π(λ−μ)|/π)·min{1/(λ−μ), x/(ε²(λ−μ)²)} if x < 2^J.

  Note 4√2β = 8κ_Mη + 4ε.

**Step 3 (the twisted kernel sum).** We use |λ−μ| ≥ |y−x| (1-separation) and, by (H_κ), |sin π(λ−μ)| ≤ π‖λ−μ‖ ≤ πκ|log(y/x)|. We show

  Σ_{μ≠λ} (y/x) K(λ,μ) ≤ κ(7 + 2 log 2 + 12 L + 4 L²).

The ranks x of the μ ≠ λ are distinct positive integers ≠ y, and all terms are ≥ 0, so it suffices to sum the bounds over all integers x in each range.

1. **x ∈ [y/2, y).** In both cases K ≤ κ log(y/x)/(y−x) ≤ κ/x, since min{…} ≤ 1/(λ−μ) ≤ 1/(y−x) and log(y/x) ≤ (y−x)/x. So (y/x)K ≤ κy/x² ≤ 4κ/y. There are at most y/2 such x, so the total is ≤ 2κ.
2. **x > y** (then x ≥ 2^J, so K = |s(λ−μ)| ≤ κ log(x/y)/(x−y)).
   - For y < x ≤ 2y: log(x/y) ≤ (x−y)/y, so (y/x)K ≤ κ/x. Summing, Σ_{x=y+1}^{2y} κ/x ≤ κ log 2.
   - For x > 2y: x − y ≥ x/2, so (y/x)K ≤ 2κ y log(x/y)/x². Since u ↦ log(u/y)/u² decreases for u ≥ √e·y, Σ_{x>2y} ≤ 2κy ∫_{2y}^∞ log(u/y) u^{−2} du = κ(1 + log 2).
   - Total for x > y: ≤ κ(1 + 2 log 2).
3. **x < y/2** (then x < 2^J; lower pieces; λ − μ ≥ y − x > y/2).
   - (3a) **max(1, ε²y) ≤ x < y/2.** Using min{…} ≤ 1/(λ−μ) ≤ 2/y, we get (y/x)K ≤ 2κ log(y/x)/x. With a = max(1, ⌈ε²y⌉), we have log(y/a) ≤ 2L: if a = 1 then ε²y ≤ 1, so log y ≤ 2L. Since log(y/u)/u decreases on (0, y), the sum is ≤ 2κ(log(y/a)/a + log²(y/a)/2) ≤ 2κ(2L + 2L²).
   - (3b) **1 ≤ x < ε²y.** Using min{…} ≤ x/(ε²(λ−μ)²) ≤ 4x/(ε²y²), we get (y/x)K ≤ 4κ log(y/x)/(ε²y). With n = #{x} ≤ ε²y:

     Σ_{x=1}^n log(y/x) = n log y − log n! ≤ n(log(y/n) + 1) ≤ ε²y(2L + 1).

     This uses n! ≥ (n/e)^n, and n ↦ n log(y/n) is increasing for n ≤ y/e (ε² ≤ 1/e). So the total is ≤ 4κ(2L + 1).

Adding: 2κ + κ(1 + 2 log 2) + κ(4L + 4L²) + κ(8L + 4) = κ(7 + 2 log 2 + 12L + 4L²).

**Step 4 (conclusion).** By Steps 2–3, |∫_I e_λ T − u_λ/R(λ)| ≤ ρ_0/R(λ) for all λ ∈ Λ. Hence

  Re ∫_I f T = Re Σ_λ a_λ ∫_I e_λ T ≥ Σ_λ |a_λ|(1 − ρ_0)/R(λ) = (1 − ρ_0) W(a),

while |∫_I fT| ≤ ‖T‖_∞ ∫_I|f| ≤ E_η ∫_I|f|. ∎

**Remarks.**

- (i) Only 1-separation and (H_κ) are used: Ingham's inequality is not used, and there is no absorption, because there are no "other" frequencies.
- (ii) For lattice sets (κ = 0) the lower-piece terms vanish exactly (sin π(λ−μ) = 0), and Step 3 is empty. This is the MPS proof. For twisted frequencies the lower pieces no longer vanish. They are controlled by the contour identity together with the smallness of |sin π(λ−μ)|, and the cutoffs φ_j are needed only to tame the far-lower pieces in Step 3(3b). Without cutoffs that range would contribute κ·O(log² y).
- (iii) Why the hypothesis is κ·log(rank ratio): near the diagonal (Step 3(1)) the kernel is ~1/|x−y|. Any twist increment of size ≫ 1/rank would produce the divergent sum Σ 1/|x−y| (a log singularity). Increments ≲ κ/rank are exactly what turns it into κ·O(1). Twist variation that is only bounded per dyadic block does not suffice for this argument.
- (iv) **Numerical check of the construction** [numerical] (`code_C/dualG_check.py`, output `dualG_check.txt`). The dual T was computed on 2^17 grid points of I for N = 256, η = 0.03, ε = 0.1 (E_η = 33.84). The analytic completions h_j are computed by FFT, and the pairings by the midpoint rule. Phases: random, alternating (−1)^j, and 1.

  | set | max sup\|T\| | max relative error | bound ρ_0 of Theorem G |
  |---|---|---|---|
  | integers | 5.65 | 0.077 | 1.22 |
  | j + 0.01 log j | 5.65 | 0.095 | 1.79 |
  | j + 0.05 log j | 5.65 | 0.453 | 4.08 |
  | j + 0.2 log j | 5.65 | 1.080 | 12.7 |
  | j + log j | 5.65 | 1.064 | 58.4 |
  | Z/Z+½, runs of 4 (fast gaps) | 5.65 | 1.019 | – |
  | dyadic twist ½ (fast gaps) | 5.65 | 1.584 (at rank 127, just below the junction at 128) | – |

  - All values are within the proved bounds (for these parameters the proved ρ_0 exceeds 1 even at κ = 0; they were chosen to test the construction, not the constants).
  - The actual relative errors stay ≤ 0.45 up to κ = 0.05 and pass 1 only at κ ≈ 0.2. The proof closes, at the best parameters, only for κ ≲ 0.0106. So the estimates of Step 3 lose a factor of roughly 10–20 in κ.
  - The worst phases are alternating, i.e. endpoint-concentrated, as predicted by §6.
  - For fast gaps the global dual alone fails, at the junctions. This is the obstruction of §7.

- (v) **Check of the Step 3 summation** [numerical] (`code_C/step3_check.py`, `step3_growth.py`, output `step3_check.txt`). The worst-case kernel sum S(y)/κ was summed exactly: separation |λ−μ| = |x−y|, |sin π(λ−μ)|/π replaced by κ|log(y/x)|, and the cutoff bound δ_j ≥ ε²/x.
  - S(y) is bounded in y and converges as y → ∞. For ε = 0.0845, S(2^k)/κ = 19.51, 20.94, 21.36, 21.49, 21.52, 21.534, 21.536 for k = 8, 10, …, 20.
  - The supremum over y ≤ 10⁵ is 0.33–0.37 of the proved bound 7 + 2log 2 + 12L + 4L², for ε ∈ {0.0119, 0.05, 0.0845, 0.2}.
  - So Step 3 is correct and lossy by a factor of about 3. The remaining loss in remark (iv) comes from the Cauchy–Schwarz steps (Steps 1–2) and from the worst-case sign assumptions.

- (vi) The class is not covered by earlier results. Take λ_j = n_j + κ log j with n_{j+1} − n_j = 1 for most j. Then:
  - every gap is non-integer (N runs, so Corollary E gives only 1/(260N));
  - the set is not Δ-separated for any Δ > 1;
  - it is not contained in gZ + c;
  - it is not an ε/j-perturbation of increasing integers, since ‖κ log j‖ ≫ ε/j.

  So none of the easy cases listed in §1 of the paper (Λ ⊂ gZ+c; (1+η)-separation; |λ_j − m_j| ≤ ε/j) applies. The twist factor j^{2πiκt} is a t-dependent Mellin multiplier on the *ranks*. Its t-derivative grows like log j, so it is not a symbol of order 0, and standard multiplier theory does not reduce the problem to MPS either.

---

## 4. Protected slowly twisted segments: Theorem H and Corollary I [proved]

**Theorem H.** Let Λ be finite and 1-separated, and let Γ = {γ_1 < … < γ_m} be consecutive elements of Λ with ranks R(γ_i) = ℓ + i. Suppose

  ‖γ_k − γ_i‖ ≤ κ log((ℓ+k)/(ℓ+i)) for 1 ≤ i < k ≤ m.

With ρ_0 as in Theorem G and

  L_up(ε) = (1/π)(ε^{−2} + 2 log(1/ε) + 2.47),  L′_down(η,ε) = 0.8420 + 2κ_M(√2κ_Mη + ε/√2),

we have for every a, whenever ρ_0 < 1:

  Σ_{γ∈Γ} |a_γ|/R(γ) ≤ C_H · ∫_I |f_{Λ,a}|,  C_H = (E_η + 2L_up(ε) + 2L′_down(η,ε))/(1 − ρ_0).

Numerically:

| κ | η | ε | ρ_0 | C_H |
|---|---|---|---|---|
| 10⁻³ | 0.0079 | 0.0845 | 0.6162 | ≤ 583.7 |
| 5·10⁻³ | 0.0051 | 0.0782 | 0.7768 | ≤ 1381.4 |

For κ = 0 use Theorem D (260.1).

*Proof.* Let T be the dual of §3 built from Γ alone, with the ranks R in Λ: the pieces are Γ_j = {γ ∈ Γ : 2^j ≤ R(γ) < 2^{j+1}}.

- (a) |T| ≤ E_η, as in Step 1.
- (b) For γ ∈ Γ, |∫_I e_γT − u_γ/R(γ)| ≤ ρ_0/R(γ). Steps 2–3 apply verbatim, with μ restricted to Γ. All the bounds in Step 3 are sums of nonnegative terms over sets of ranks, so restricting to a subset only decreases them. The hypothesis is used only for pairs in Γ.
- (c) **Upward leakage.** For a finite 1-separated Σ ⊂ [γ_m + 1, ∞), Σ_{μ∈Σ}|∫_I e_μT| ≤ L_up(ε). The proof of Proposition 2.7(c) applies word for word. It uses only:
  - for γ_i ∈ Γ_j, the numbers μ − γ_i (μ ∈ Σ) are 1-separated and ≥ γ_m − γ_i + 1 ≥ m − i + 1;
  - the contour identity, |g_jφ_j(−r)| ≤ (1−r)/(1−r+δ_j), and δ_{j(i)} ≥ ε²/(ℓ+i);
  - Lemma 2.6.

  None of these needs Γ ⊂ Z.
- (d) **Downward leakage.** For a 1-separated Σ ⊂ (−∞, γ_1 − 1] with at most ℓ elements, Σ_{σ∈Σ}|∫_I e_σT| ≤ L′_down(η,ε). Write T = T_0 + D, with T_0 = Σ_{γ∈Γ}(u_γ/R(γ))e_{−γ}.
  - The T_0 bound (1/π)(1 + π²/6) < 0.8420 of Proposition 2.7(d) uses only γ_i − σ_k ≥ i + k − 1 and |∫_I e_z| ≤ 1/(π|z|).
  - For D: ‖D‖_2 ≤ Σ_{j≥j_0}‖f_j‖_∞‖g_jφ_j − 1‖_2 ≤ βΣ_{j≥j_0}2^{−j/2} = κ_M β 2^{−j_0/2}, with β = √2κ_Mη + ε/√2 from Step 1 and 2^{j_0} ≤ ℓ+1 < 2^{j_0+1}. Then Lemma 2.2 gives Σ|∫_I e_σ D| ≤ (2ℓ)^{1/2}‖D‖_2 < 2κ_Mβ.

Since Γ is consecutive, Λ∖Γ = Λ_− ∪ Λ_+ with Λ_− ⊂ (−∞, γ_1 − 1] of size ℓ and Λ_+ ⊂ [γ_m + 1, ∞). Lemma 2.1 (absorption by Ingham's inequality) with w_γ = 1/R(γ), ρ_0, and L = L_up + L′_down gives the claim. ∎

**Corollary I (fast twist changes are necessary).** Call the gap λ_{l+1} − λ_l *κ-fast* if ‖λ_{l+1} − λ_l‖ > κ log(1 + 1/l). If Λ has b κ-fast gaps, then

  W(a) ≤ (b + 1) C_H(κ) ∫_I|f|,

and if b = 0, then W(a) ≤ c_G(κ)^{−1}∫_I|f|. Consequently, if ρ(Λ,a) ≤ ρ, then Λ has at least 1/(C_H(κ)ρ) − 1 κ-fast gaps. With κ = 10⁻³ this is at least 1/(583.7ρ) − 1 gaps with ‖gap_l‖ > 10⁻³ log(1+1/l), so at least that many with ‖gap_l‖ > 10⁻³/(l+1).

*Proof.* The κ-fast gaps cut Λ into b + 1 segments of consecutive elements with no κ-fast gap inside. In a segment with ranks ℓ+1, …, ℓ+m, for i < k:

  ‖γ_k − γ_i‖ ≤ Σ_{l=ℓ+i}^{ℓ+k−1} κ log(1 + 1/l) = κ log((ℓ+k)/(ℓ+i)).

Apply Theorem H to each segment and sum. For b = 0, apply Theorem G. ∎

**Remarks.**

- (i) Corollary I implies Corollary E up to the constant: a κ-fast gap is non-integer. It is strictly stronger whenever many non-integer gaps have fractional part ≲ κ/rank. As in Remark 2.11 of the paper, Ingham's inequality gives the refinement

  W ≤ (C_H + Σ_{i≥2} min{C_H, 2 log(1 + m_i/ℓ_i)})∫|f|

  over the segments.
- (ii) **Structural reading.** A counterexample family (ρ → 0) needs ≳ 1/ρ places where the fractional part of λ jumps by more than κ/rank. Equidistribution of the twists mod 1 is neither necessary nor sufficient: twists can equidistribute at logarithmic speed (λ_j = j + κ log j), and Theorem G shows this is harmless.

---

## 5. Three small facts [proved]

**Proposition 5.1 (bounded twist, Littlewood coefficients).** Let λ_j = j + θ_j (1 ≤ j ≤ N) with θ non-decreasing, V = θ_N − θ_1, and a_j = 1. Then ∫_I|f| ≥ ‖D_N‖_{L¹(T)} − πV, where D_N = Σ_{j=1}^N e_j. Hence ρ(Λ, 1) ≥ (‖D_N‖_1 − πV)/H_N → 4/π² as N → ∞ for fixed V, which is the integer value.

*Proof.* Let c_j = e(θ_j t) − e(θ_N t), so f − e(θ_N t)D_N = Σ_j c_j e_j with c_N = 0. Abel summation with D_j = Σ_{i≤j} e_i gives Σ_j c_j e_j = Σ_{j<N}(c_j − c_{j+1}) D_j. For |t| ≤ 1/2:

- |c_j − c_{j+1}| = |1 − e((θ_{j+1}−θ_j)t)| ≤ 2π|t|(θ_{j+1} − θ_j);
- |D_j(t)| ≤ 1/|sin πt| ≤ 1/(2|t|).

So |f − e(θ_N t)D_N| ≤ πV pointwise on I. ∎

**Proposition 5.2 (averaging over rotations).** Let q ≥ 1, Λ ⊂ q^{−1}Z finite, and a^{(k)}_λ = a_λ e(kλ). Then Σ_{k=0}^{q−1} ρ(Λ, a^{(k)}) ≥ q·C_Z, where C_Z is the MPS constant for integer frequencies. In particular max_k ρ(Λ,a^{(k)}) ≥ C_Z. For Λ ⊂ Z ∪ (Z+½), ρ(Λ,a) + ρ(Λ,a′) ≥ 2C_Z, where a′ flips the sign of a on the coset Z+½.

*Proof.* Σ_λ a^{(k)}_λ e(λt) = f(t+k), and f has period q. Hence

  Σ_k ∫_I |f(t+k)| dt = ∫_0^q |f| = q ∫_0^1 |Σ_λ a_λ e(qλ s)| ds ≥ q C_Z W(a).

The last step holds because the qλ are increasing integers with the same ranks; also W(a^{(k)}) = W(a). ∎

**Proposition 5.3 (periodic patterns).** Let g > 0, 0 ≤ r_0 < … < r_{L−1} < g, and suppose the periodic set P = ⋃_i (r_i + gZ) is 1-separated, so g ≥ L. Let Λ = P ∩ [0, X) for some X > 0. Put z_i = e(r_i/g) and M = ⌊g⌋, let V = (z_i^m)_{0≤m<M, 0≤i<L}, and let V⁺ be a left inverse of V. Then for every a,

  ρ(Λ, a) ≥ C_Z/(g‖V⁺‖_{1→1}),

uniformly in X, i.e. in the number of periods. By translation the same holds for every window P ∩ [A, B).

*Proof.*

1. **Decomposition.** Write f(t) = Σ_i e(r_i t)P_i(gt), with P_i(s) = Σ_{0≤k<K_i} a_{i,k}e(ks) the coefficients of r_i + gk.
2. **Pieces of I.** For m = 0, …, M−1 and s ∈ [0,1), the points t = (s + m − M/2)/g lie in I and fill disjoint subintervals. Hence ∫_I|f| ≥ g^{−1}Σ_m∫_0^1|f((s+m−M/2)/g)|ds.
3. **Vandermonde structure.** By 1-periodicity of P_i, f((s+m−M/2)/g) = Σ_i z_i^m w_i(s), where w_i(s) = e(r_i(s−M/2)/g)P_i(s−M/2). So w(s) = V⁺(Vw(s)), and

   Σ_i‖P_i‖_{L¹(T)} = Σ_i∫_0^1|w_i| ≤ ‖V⁺‖_{1→1}·Σ_m∫_0^1|(Vw)_m| ≤ g‖V⁺‖_{1→1}∫_I|f|.

4. **MPS and ranks.** By MPS, ‖P_i‖_1 ≥ C_Z Σ_k|a_{i,k}|/(k+1). The rank of r_i + gk is ≥ k+1, so W(a) ≤ Σ_{i,k}|a_{i,k}|/(k+1). ∎

For alternating runs of length L in Z and Z+½ (g = 2L+1), g‖V⁺‖ = 3.00, 5.26, 9.63, 18.3, 35.6 for L = 1, 2, 4, 8, 16 (Moore–Penrose V⁺; `code_C/periodic_C.py`, output `periodic_C.txt`). Hence *periodic constructions with bounded period can never give counterexamples*: a counterexample family must be aperiodic, or have periods → ∞. The constant degrades like 1/g only because the rank comparison R ≥ k+1 is crude. With 1/R ≤ 2/(L(k+1)) for k ≥ 1, Ingham's inequality for the first period gives ρ ≥ 1/(2g‖V⁺‖/(L·C_Z) + 2H_L).

---

## 6. The endpoint mechanism [Lemma M proved; interpretation heuristic; numerics]

**6.1 Endpoint germs.** Put b_λ = a_λ e(λ/2). For 0 < w < 1/2:

- f(1/2 − w) = Σ b_λ e(−λw) =: A(w);
- f(−1/2 + w) = Σ b_λ e(−λ) e(λw) = Ã(−w), where Ã(w) := Σ_λ b_λ e(−λ) e(−λw).

For Λ ⊂ Z, e(−λ) = 1, so Ã = A: the two endpoint germs are the two sides of *one* function, which is the periodic picture used by MPS. For λ = n + δ_λ the factor is e(−δ_λ): the twist acts as a multiplier on the germ seen from the left endpoint. If the twist is logarithmic, δ_λ = κ log λ, the multiplier is the Mellin character λ^{−iτ} with τ = 2πκ. 1-separation forces δ non-decreasing in the rank, so **τ ≥ 0**.

**6.2 Lemma M (model) [proved].** Let F(x) = (2πx/(1 − e^{−2πx}))^{1/2} (F(0) = 1). Then:

- (i) F is increasing.
- (ii) F(x)F(−x) = πx/sinh(πx).
- (iii) F(x) + F(−x) = (2πx·coth(πx/2))^{1/2} ≥ 2.
- (iv) For τ ≥ 0 and all γ, F(γ) + F(τ−γ) ≥ 2.
- (v) For τ < 0, F(τ/2) + F(τ/2) = 2(π|τ|/(e^{π|τ|} − 1))^{1/2} → 0 as τ → −∞.

Moreover, for the model coefficients b_λ = λ^{iγ} on a density-one continuum, define the oscillatory integral A(w) = ∫_0^∞ λ^{iγ} e(−λ(w − i0)) dλ. Then:

- A(w) = Γ(1+iγ)(2πi(w − i0))^{−1−iγ};
- |A(w)| = F(γ)/(2π|w|) for w > 0, and F(−γ)/(2π|w|) for w < 0.

With the twist δ_λ = κ log λ, Ã is the same transform with exponent γ − τ, so |Ã(w)| = F(τ−γ)/(2π|w|) on w < 0. The model endpoint mass ∫_{1/N}^{c}(|A(w)| + |Ã(−w)|)dw is therefore ((F(γ) + F(τ−γ))/(2π))·log N + O(1).

*Proof.*

- (i) x ↦ x/(1−e^{−x}) has derivative (1 − e^{−x} − xe^{−x})/(1−e^{−x})² ≥ 0, since e^x ≥ 1+x.
- (ii) F(x)²F(−x)² = (2πx)²/((1−e^{−2πx})(e^{2πx}−1)) = (πx/sinh πx)².
- (iii) F(x)² + F(−x)² = 2πx[e^{2πx}/(e^{2πx}−1) + 1/(e^{2πx}−1)] = 2πx coth(πx). Adding 2F(x)F(−x) = 2πx/sinh(πx) gives (F(x)+F(−x))² = 2πx(cosh πx + 1)/sinh πx = 2πx coth(πx/2) = 4u coth u ≥ 4, with u = πx/2.
- (iv) F(τ−γ) ≥ F(−γ) by (i), then apply (iii).
- (v) Direct.
- The transform is the Laplace integral ∫_0^∞ λ^{s−1} e^{−pλ} dλ = Γ(s)p^{−s} with s = 1+iγ and p = 2πi(w − i0). Then |p^{−s}| = |p|^{−1}e^{γ arg p} with arg p = ±π/2, and |Γ(1+iγ)|² = πγ/sinh(πγ). ∎

**6.3 Interpretation [heuristic].**

- In the integer case (τ = 0), the endpoint mass of endpoint-concentrated coefficients is minimized at γ = 0 with the value 2, which is the MPS log N.
- An admissible (increasing) log-twist *rotates the two germs in opposite Mellin directions*. The left germ gets exponent γ − τ, which shifts the minimum of F(γ) + F(τ−γ) to γ = τ/2 and *raises* it (Lemma M(iv)).
- Suppressing both germs at once would require τ < 0, i.e. a decreasing twist, i.e. gaps < 1.
- At density ½ (λ_j ≈ 2j + δ_j, gaps ≈ 2) the twist may decrease, and the endpoint peaks can be suppressed. But that is the dilation regime, already covered by Nazarov's theorem.
- Counting endpoint peaks this way reproduces the staircase (2m−1)/(2m) of the paper.
- *Model ratio.* Take tapered amplitudes |b_j| = h(log j/log N), with h smooth, h(1) = 0 and ∫_0^1 h = 1.
  - The germ at scale w is dominated by j ≈ 1/w, so |A(w)| ≈ h(log(1/w)/log N)·F(γ)/(2πw). Since W ≈ log N, the model ratio is (F(γ) + F(τ−γ))/(2π) + O(1/log N).
  - At τ = γ = 0 this is **1/π, exactly the paper's bound C_Z ≤ 1/π** (Hardy-type tapering). This is a consistency check of the model.
  - With a sharp cutoff (|b_j| = 1 for j ≤ N), the truncation adds a second term of modulus 1/(2π|w|) with a phase that rotates fast in w. The coefficient F per endpoint becomes the mean of |F − e^{iψ}| over ψ, which is ≥ max(1, F). This is 4/π for F = 1, i.e. the Dirichlet value 4/π². It also means that untapered endpoint concentration can never go below 1/π.
- *Forbidden sign.* For τ < 0 the model limit is F(τ/2)/π > 0. This is exponentially small in |κ|, e.g. 0.0072 at κ = −½ and 7·10⁻⁵ at κ = −1, but positive for every fixed κ.
  - So the decreasing ratios 0.43, 0.26, 0.17 (κ = −½, N = 64, 256, 1024) are consistent with convergence to a tiny positive limit, and the model does *not* predict failure for a fixed relaxation rate.
  - Indeed the proof of Theorem G uses 1-separation only through Bessel's inequality and |λ−μ| ≳ |R(λ)−R(μ)|. Both survive gaps ≥ 1 − c/rank with c small (with worse constants), so the theorem should extend to small twists of either sign [heuristic; not checked in detail].
  - What 1-separation prevents is the *exponential* degeneration as the decreasing twist rate grows.

This is the conceptual reason why 1-separation should suffice. It is also why Theorem G's hypothesis (twist Lipschitz in log-rank) is natural: it is the scale on which twists act as Mellin rotations of the endpoint germs.

**6.4 Numerical test [numerical]** (`code_C/t_mellin_probe.py`, N = 512, λ_j = j + κ log j, coefficients a = h·λ^{iγ}·e(−λ/2) with the Hardy taper h, ρ = ∫|f|/W):

| κ (τ = 2πκ) | γ=−6 | −4 | −2 | 0 | 2 | 4 | 6 | min |
|---|---|---|---|---|---|---|---|---|
| −1.0 (−6.28), forbidden | 0.376 | 0.146 | 0.149 | 0.334 | 0.745 | 0.981 | 1.141 | 0.146 (γ ≈ τ/2) |
| −0.5 (−3.14), forbidden | 0.772 | 0.480 | 0.152 | 0.297 | 0.673 | 0.898 | 1.057 | 0.152 (γ ≈ τ/2) |
| 0 (integers) | 0.991 | 0.844 | 0.645 | 0.444 | 0.645 | 0.844 | 0.991 | 0.444 (γ = 0) |
| +0.5 (+3.14) | 1.110 | 1.017 | 0.907 | 0.879 | 0.969 | 0.854 | 0.953 | ≥ 0.854 |
| +1.0 (+6.28) | 1.201 | 1.134 | 1.060 | 1.077 | 1.251 | 1.270 | 1.171 | ≥ 1.06 |

Every qualitative prediction of Lemma M holds:

- symmetry in γ at τ = 0;
- for τ < 0, a minimum near γ = τ/2 far below the integer value;
- for τ > 0, every value above the integer value.

(The forbidden sets have gaps 1 − |κ|/j < 1 and are shown only to isolate the mechanism. The residual 0.15 is the non-endpoint mass.) A systematic version with optimized coefficients is `mellin_C.py` (§2.4).

---

## 7. What is missing

**Reduction [proved].** By Corollary I, a counterexample needs ≳ 1/ρ κ-fast gaps. By Proposition 5.3 it must be aperiodic, or have unbounded periods.

**Observation [numerical].** Fast gaps help the optimizer only as dilation.

**The simplest open family** that is not covered by any proved result and is not of dilation type is

  Λ ⊂ Z ∪ (Z+½), with the coset changing once per dyadic scale

(Question 7.2 of the paper, twist ½). Here b ≈ log₂N, so Corollaries E and I give only ρ ≳ 1/log N, the same order as Ingham's inequality. The numerics give ratios rising to 0.93 with optimized jumps (§2.2(b)). With the jump fixed at ½ they rise monotonically from 0.890 (m = 5) to 0.969 (m = 10, N = 1023, 9 junctions) (§2.4(j)).

**Where the global dual breaks [proved + numerical].** The global twisted dual of §3 fails at fast gaps only through the cross-coset part of Step 3. Take a junction with jump β between two lattice runs, at rank distances x ≥ 1 and y ≥ 0 from the junction. The pairings there are

  s(λ_x − μ_y) = ±sin(πβ)/(π(x + y + β)),

i.e. |sin πβ|/π times a Hilbert matrix, up to a diagonal sign conjugation. By the sharpness of Hilbert's inequality, its ℓ² norm tends to |sin πβ| as the runs grow. `code_C/gram_junction.py` gives ‖B‖ = 0.761·|sin πβ| at M = 2048, with the usual logarithmic convergence. So the Gram matrix of the exponentials on I is uniformly invertible across a junction iff β ∉ ½ + Z. At β = ½ this is Ingham's L² counterexample at the critical length.

In the dual (§3, remark (iv)), the relative error at the junction exceeds 1 for the dyadic twist ½ (1.58 at rank 127).

**Smallest missing lemma [heuristic identification].** Any proof that corrects the global dual by inverting this cross-junction operator is an L² argument. Concretely, solve for corrected phases with a Neumann series in a power-weighted ℓ^∞ (weights d^{−γ}, on which the operator has eigenvalue |sin πβ|/sin πγ). The MPS L²-bounds on the pieces require γ ≤ ½. So such a series converges for every β ∉ ½ + Z, by choosing sin πγ ∈ (|sin πβ|, 1), and is **exactly critical at β = ½**.

The missing lemma is therefore an *L¹ junction estimate at jump ½ with summable cost*.

> **Missing lemma.** There are absolute constants C, θ > 0 and ρ_0 < 1 with the following property. Let Λ be 1-separated and consist of two lattice runs, Γ⁻ ⊂ Z + c and Γ⁺ ⊂ Z + c + ½, with Γ⁺ starting at rank r. Then for every a there is a dual function T such that:
>
> - (a) |R(λ)∫_I e_λ T − u_λ| ≤ ρ_0 for r/2 ≤ R(λ) < 2r (the *junction zone*), where u_λ = |a_λ|/a_λ;
> - (b) |R(λ)∫_I e_λ T| ≤ C·min{R(λ)/r, r/R(λ)}^θ for all other λ (*power-decaying leakage*);
> - (c) T = Σ_{j∈zone} f_j·exp(−η Σ_{l>j} h_l)·φ_j is built from the dyadic pieces f_j of f in the zone, as in Lemma 2.4 and §3 (*MPS form*). Hence ‖T‖_∞ ≤ C, and the zone duals of different junctions can be combined into one bounded T.

Here is why this suffices, and why it is the gap.

- For junctions at geometrically growing ranks r_i, condition (b) makes the total leakage onto any λ at most C·Σ_i 2^{−θ|i−i(λ)|} = O(C). Condition (c) keeps the combined dual bounded. Away from the zones, the runs are lattice runs and Proposition 2.7 applies.
- After rescaling C, this would give the dyadic-twist case (Question 7.2 of the paper). Combined with Theorem G, it would give all sets whose twist changes are either slow or of size ½ at geometrically spaced ranks.
- The global dual of §3 satisfies (b) only far from the junction. Its leakage at rank distance d from the junction is of size (1/π)log(r/d): this is the Hilbert-matrix kernel above, with norm |sin πβ| = 1 at β = ½.
- Theorem A handles a single junction of any jump, but through Ingham absorption. That gives neither (b) nor (c), and costs O(1) per junction, which does not sum (Corollary E).
- For jumps β ∉ ½ + Z, the Neumann-series correction above plausibly yields (a)–(c). So the lemma is genuinely about the critical jump ½.

---

## 8. Novelty

As far as I know, the following are new:

- Theorem G (an MPS inequality at Δ = 1 for sets whose fractional parts drift κ-Lipschitz in log-rank, with every gap non-integer and unbounded twist), and its mechanism: a *single global* MPS dual whose dyadic pieces carry the twisted exponentials. The lower-piece pairings, which vanish identically for lattice sets, are controlled by the contour identity together with |sin π(λ−μ)| ≤ πκ|log(y/x)|. The cutoffs serve only the far-lower range.
- Theorem H and Corollary I, extending Theorem D and Corollary E from lattice runs to slowly twisted segments, and the resulting structural statement that counterexamples need fast twist changes, not merely non-integer gaps.
- Lemma M and the endpoint-Mellin interpretation of 1-separation (τ ≥ 0), with its numerical confirmation. Also the tapered model ratio (F(γ) + F(τ−γ))/(2π), which recovers the paper's C_Z ≤ 1/π at τ = 0.
- The systematic joint (Λ, a) optimizations in the bounded-gap, dense and run classes. Also the free continuation to N = 512, whose optimum is a tapered dilation by 2⁻ with ratio 0.549, and the fixed dyadic twist ½ (Question 7.2) up to N = 1023.
- The identification of the missing step as a junction estimate at jump ½ with power-decaying leakage in MPS form (§7).

The tools (MPS pieces, contour identity, cutoffs, Bessel and absorption lemmas) are those of the paper. The Laplace/Gamma identity in Lemma M and the Hilbert-matrix description of the junction Gram block (§7) are classical. Propositions 5.1–5.3 are elementary and may be folklore.

---

## 9. Files (`code_C/`, all < 1 MB)

- `ccore.py`: quadrature, objective with analytic gradients, multi-start optimizers.
- `fam_C.py`: families (dyadic, equal runs, bounded gaps, Kadec, Sturmian, interleaved).
- `dense_C.py`: dense class with total twist ≤ V, and free continuation to large N.
- `mellin_C.py`, `t_mellin_probe.py`: endpoint mechanism.
- `constants_C.py` → `constants_C.txt`: constants of Theorems G and H.
- `dualG_check.py` → `dualG_check.txt`: grid computation of the dual of Theorem G.
- `step3_check.py`, `step3_growth.py` → `step3_check.txt`: worst-case check of the Step 3 summation of Theorem G.
- `fit_free.txt`: extrapolation fits of the free-optimum ratios.
- `gram_junction.py` → `gram_junction.txt`: junction Gram block norms.
- `periodic_C.py` → `periodic_C.txt`: constants of Proposition 5.3.
- `dyadfix_C.py` → `log_dyadfix.txt`, `out_dyadfix.json`: fixed dyadic twists ½ and ¼.
- `dyadfix2_C.py` → `log_dyadfix2.txt`, `out_dyadfix2.json`: robustness rerun for twist ½ (more starts, continuation).
- `t_validate.py`, `t_joint.py`, `t_smoke.py`, `t_grad.py`: checks.
- `run*.sh`: drivers (nice 10, one thread each).
- `log_*.txt`, `out_*.json`: outputs.
