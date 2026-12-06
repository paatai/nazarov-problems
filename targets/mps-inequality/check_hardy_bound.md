# mps-inequality — check of the Hardy-type upper bounds (H1), (H2)

Role: blind reconstructor (Phase 1), then hostile checker (Phase 2). Target P007-Q1. Notation as in `NOTE.md` §2.

Claim checked (as stated in the task):
- **(H1)** C_Z ≤ 1/π.
- **(H2)** For every Δ ∈ [1, 2), C(Δ) ≤ 1/(2π).
- Announced mechanism: apply the dilation lemma behind C(Δ) ≤ 2/π² (constructor A, Lemma 2.1 and Theorem 2) to (near-)extremal
  functions of Hardy's inequality Σ_{n≥0} |f̂(n)|/(n+1) ≤ π‖f‖_{L¹(T)} (sharp constant π).

Inputs read before Phase 1 was saved: `ROLES.md`, `NOTE.md` §§1–2, `constructor_A.md`. The files `audit_hostile.md`, `AUDIT.md` and
`blind_reconstruction.md` were not opened. Level 1: the claim plus a one-line hint about the mechanism, no proof text.

---------------------------------------------------------------------------------------------------------------------------------

## Phase 1 — blind reconstruction

### 1.0 Conventions
- e(x) = e^{2πix}. T = R/Z with normalised measure. For integer frequencies ∫_I |Σ_j a_j e(n_j t)| dt = ‖Σ_j a_j e_{n_j}‖_{L¹(T)},
  which is the normalisation in which Hardy's constant is π.
- H_N = Σ_{k=1}^N 1/k. sinc(x) = sin(πx)/(πx).

### 1.1 The near-extremisers used
For N ≥ 1 put x_k = (k+1)^{−1/2} (0 ≤ k ≤ N−1) and
- G_N(s) = Σ_{k=0}^{N−1} x_k e(ks),
- P_N := G_N² = Σ_{n=0}^{2N−2} a_n e(ns), with a_n = Σ_{k+l=n, 0≤k,l≤N−1} x_k x_l.

So P_N is the square of the truncated extremal vector of Hilbert's inequality Σ_{k,l≥0} x_k x_l/(k+l+1) ≤ π Σ_k x_k². Facts:
- **(P1)** a_n > 0 for every 0 ≤ n ≤ 2N−2. Every term is positive, and the pair k = max(0, n−N+1), l = n − k is admissible.
- **(P2)** ‖P_N‖_{L¹(T)} = ‖G_N‖²_{L²(T)} = Σ_k x_k² = H_N, because |P_N| = |G_N|² pointwise (Parseval).
- **(P3)** Σ_n a_n/(n+1) = Σ_{k,l=0}^{N−1} x_k x_l/(k+l+1) =: S_N. This regroups a finite double sum by n = k + l.
- **(P4)** S_N ≥ π log(N+1) − 8.
  *Proof.* S_N = Σ_{p,q=1}^N 1/(√(pq)(p+q−1)) ≥ Σ_{p,q=1}^N F(p,q) with F(x,y) := 1/(√(xy)(x+y)). F is positive and decreasing in
  each variable on (0,∞)², so F(p,q) ≥ ∫_p^{p+1}∫_q^{q+1} F. Hence S_N ≥ J := ∫_1^{N+1}∫_1^{N+1} F(x,y) dy dx. With y = xu,
  ∫_1^{N+1} F(x,y) dy = x^{−1} ∫_{1/x}^{(N+1)/x} du/(√u(1+u)) = x^{−1}[2 arctan√((N+1)/x) − 2 arctan(1/√x)]
  = x^{−1}[π − 2 arctan√(x/(N+1)) − 2 arctan(1/√x)] ≥ x^{−1}[π − 2√(x/(N+1)) − 2x^{−1/2}].
  Integrating over [1, N+1] gives J ≥ π log(N+1) − 8(1 − (N+1)^{−1/2}) ≥ π log(N+1) − 8. ∎
- **(P5)** H_N ≤ 1 + log N.
- **(P6)** For 0 < |s| ≤ 1/2, |G_N(s)| ≤ 1/sin(π|s|). Hence for 0 < ε ≤ 1/2, uniformly in N,
  T_N(ε) := ∫_{ε≤|s|≤1/2} |P_N(s)| ds ≤ 2∫_ε^{1/2} ds/sin²(πs) = (2/π) cot(πε).
  *Proof.* Put D_m(s) = Σ_{k<m} e(ks), so |D_m(s)| = |sin πms|/|sin πs| ≤ 1/sin π|s|. Abel summation gives
  G_N = Σ_{m=1}^{N−1} (x_{m−1} − x_m) D_m + x_{N−1} D_N. The coefficients are ≥ 0 (x is decreasing) and sum to x_0 = 1. ∎

*Near-extremality.* By (P2), (P4) and (P5), S_N/‖P_N‖_1 ≥ (π log(N+1) − 8)/(1 + log N) → π. Hardy's inequality gives S_N ≤ πH_N,
so the ratio tends to π exactly, and π is sharp. Only the lower bound is used below.

### 1.2 Rank versus frequency, and finiteness
- **(R)** If 0 ≤ n_1 < … < n_M are integers, then n_j ≥ j − 1. So rank j ≤ n_j + 1, with equality for every j iff
  {n_j} = {0, …, M−1}. Hence, for an analytic trigonometric polynomial f with Λ = supp f̂,
  W = Σ_j |f̂(n_j)|/j ≥ Σ_n |f̂(n)|/(n+1), and ρ(Λ, f̂) ≤ ‖f‖_1 / Σ_n |f̂(n)|/(n+1). The MPS weight dominates the Hardy weight.
- For P_N, (P1) says the support is the whole block {0, …, 2N−2}. So rank(n) = n + 1 exactly and W(a) = S_N. Zero coefficients
  would also be allowed (a ∈ C^N∖{0}), but they are not needed.
- *Finiteness.* P_N is a polynomial. For a general H¹ near-extremiser f one could use the Fejér means σ_K f instead:
  ‖σ_K f‖_1 ≤ ‖f‖_1, and Σ_n (1 − n/(K+1))_+ |f̂(n)|/(n+1) increases to Σ_n |f̂(n)|/(n+1) by monotone convergence. So the infimum
  over analytic polynomials equals the infimum over H¹, which is 1/π. The untruncated family (Σ_k (k+1)^{−1/2−δ} z^k)², δ ↓ 0, is
  the textbook one. It has infinitely many frequencies and is not used here.

### 1.3 (H1) [proved]
Take Λ = {0, 1, …, 2N−2} ⊂ Z and coefficients a_n. By (P2) and (P3)–(P5), for N ≥ 13,
ρ(Λ, a) = ‖P_N‖_{L¹(T)}/S_N = H_N/S_N ≤ (1 + log N)/(π log(N+1) − 8) → 1/π.
Hence C_Z ≤ 1/π. ∎

The same conclusion in abstract form: MPS restricted to analytic polynomials, together with (R), gives
‖f‖_1 ≥ C_Z Σ_n |f̂(n)|/(n+1). So π (the sharp Hardy constant) ≤ 1/C_Z. This is the trivial implication "MPS ⇒ Hardy" read
backwards. It improves the Dirichlet-kernel value 4/π² ≈ 0.4053 to 1/π ≈ 0.3183.

### 1.4 Dilation identity (any P) and why the constant halves
**Identity.** Let P(s) = Σ_n c_n e(ns) be a trigonometric polynomial, 0 < ε < 1/2 and g := 2 − 2ε ∈ (1, 2). Then
∫_I |Σ_n c_n e(gnt)| dt = (1/g)[ ‖P‖_{L¹(T)} + ∫_{ε≤|s|≤1/2} |P(s)| ds ].

*Proof.* The substitution s = gt maps I onto [−1+ε, 1−ε] = [−1+ε, −1/2] ∪ [−1/2, 1/2] ∪ [1/2, 1−ε]. Translate the outer pieces by
+1 and −1. They become [ε, 1/2] and [−1/2, −ε]. ∎ This is constructor A's Lemma 2.1 with m = 1, for an arbitrary P.

**Halving.**
- Dilation preserves order, hence ranks, hence W.
- In the s-variable, the window covers one full period plus two partial periods. Modulo 1 the partial periods are exactly
  {ε ≤ |s| ≤ 1/2}, so they miss the neighbourhood (−ε, ε) of s ≡ 0.
- So if the L¹ mass of P sits at s = 0, with off-peak mass o(W), the dilated L¹ norm is ≈ ‖P‖_1/g ≈ ‖P‖_1/2.
- For P_N this holds: ‖P_N‖_1 = H_N ~ log N, while T_N(ε) = O_ε(1) by (P6).

**The concentration depends on the extremiser chosen, not on near-extremality.** The rotation P_N(s − 1/2) has coefficients
(−1)^n a_n, the same L¹ norm and the same W. But its peak lies in the captured region, and the dilation then gives no gain (§1.6(c)).
Applying the lemma to "near-extremals of Hardy" therefore needs near-extremals whose mass concentrates at s = 0 after a
translation. For P_N this follows from the positivity of the coefficients and (P6).

### 1.5 (H2) [proved]
Fix Δ ∈ [1, 2), ε ∈ (0, 1 − Δ/2] and g = 2 − 2ε ∈ [Δ, 2).
- Λ_N := g·{0, 1, …, 2N−2} has all gaps equal to g ≥ Δ, so it is Δ-separated. The rank of gn is n + 1, so W(a) = S_N.
- By §1.4, (P2) and (P6): ∫_I |f_{Λ_N,a}| = (H_N + T_N(ε))/g ≤ (1 + log N + (2/π) cot(πε))/g.
- With (P4): C(Δ) ≤ ρ(Λ_N, a) ≤ [1 + log N + (2/π) cot(πε)] / [(2 − 2ε)(π log(N+1) − 8)].
- **Limits.** Let N → ∞ with ε fixed: C(Δ) ≤ 1/((2 − 2ε)π). Every ε ∈ (0, 1 − Δ/2] is admissible, so ε ↓ 0 gives
  C(Δ) ≤ 1/(2π). ∎

*Order of limits.*
- For fixed N, letting ε ↓ 0 first gives T_N(ε) → H_N and ρ → H_N/S_N, so there is no gain. Indeed, at g = 2 the set lies in 2Z and
  ∫_I |f| = ‖P‖_1.
- So N → ∞ must come first. One may also let ε_N ↓ 0 slowly; by (P6), 1/ε_N = o(log N) suffices.
- This construction gives nothing at Δ = 2. That is consistent with the jump at Δ = 2 that constructor A observed numerically (§6.3
  there).
- Not requested, same proof: with g = 2m − 2ε, C(Δ) ≤ (2m−1)/(2mπ) for 1 ≤ Δ < 2m.

### 1.6 Numerical evidence [numerical]
The scripts are in `/tmp/hardy_check/` (`hardy_check.py`, `hardy_check2.py`); per the task they are not saved in the repository.
They run on 2 cores, in double precision.

- **Exact formulas** (|f| is a squared modulus, so there is no quadrature error):
  ∫_I |f_{gΛ,a}| = ∫_I |G_N(gt)|² dt = Σ_{k,l} x_k x_l sinc(g(k−l)), and
  T_N(ε) = Σ_{k,l} x_k x_l [δ_{kl} − K_ε(k−l)], with K_ε(m) = sin(2πmε)/(πm) and K_ε(0) = 2ε.
  Both are evaluated as Toeplitz quadratic forms by FFT, and S_N by FFT convolution.
- **(a) Cross-checks.** For N = 5, 20, 60 and g ∈ {1, 1.5, 1.9}, the closed forms agree with brute-force Gauss–Legendre quadrature
  of ∫_I |Σ a_n e(gnt)| to ≤ 10^{−11}. Here W is recomputed from sorted ranks, and S_N(FFT) equals the direct double sum. The
  identity ∫_I |f_g| = (H_N + T_N(ε))/g holds to 10^{−12} at ε = 0.05.
- **(b) (H1).** ρ_N = H_N/S_N on {0, …, 2N−2}:

| N | 10 | 10² | 10³ | 10⁴ | 10⁵ | 10⁶ | 3·10⁶ |
|---|---|---|---|---|---|---|---|
| ρ_N | 0.5869 | 0.4697 | 0.4185 | 0.3916 | 0.3756 | 0.3652 | 0.3614 |
| S_N − π log N | −2.243 | −3.422 | −3.813 | −3.938 | −3.978 | −3.991 | −3.993 |

  - S_N − π log N → ≈ −3.9968: the increments halve per factor 4 in N, so the error is ~N^{−1/2}.
  - Hence ρ_N = (log N + γ + o(1))/(π log N − 3.997 + o(1)) → 1/π = 0.31831, but only at rate ~1/log N.
  - ρ_N is below 4/π² = 0.40528 from N = 3000 (5999 frequencies) on.
- **(c) (H2).** ρ_N(g) = (H_N + T_N(ε))/(g S_N):

| g (ε) | N = 10² | 10³ | 10⁴ | 10⁵ | 10⁶ | limit 1/(gπ) | T_N(ε), N = 10²/10⁴/10⁶ |
|---|---|---|---|---|---|---|---|
| 1.5 (0.25) | 0.3265 | 0.2872 | 0.2669 | 0.2550 | 0.2472 | 0.2122 | 0.2221 / 0.2204 / 0.2204 |
| 1.8 (0.1) | 0.2890 | 0.2497 | 0.2298 | 0.2182 | 0.2107 | 0.1768 | 0.5582 / 0.5529 / 0.5528 |
| 1.9 (0.05) | 0.2899 | 0.2463 | 0.2247 | 0.2121 | 0.2040 | 0.1675 | 0.8957 / 0.8838 / 0.8837 |
| 1.98 (0.01) | 0.3284 | 0.2658 | 0.2366 | 0.2199 | 0.2091 | 0.1608 | 1.9941 / 1.9248 / 1.9242 |

  - T_N(ε) is constant in N to four digits and lies below the bound (2/π) cot(πε) of (P6).
  - gπρ_N(g) − 1 ≈ (γ + T(ε) + 3.997/π)/log N → 0.
  - *Rotated extremiser* (peak at s = 1/2, coefficients (−1)^n a_n), N = 10⁶: ρ = 0.4832 (g = 1.5) and 0.3839 (g = 1.9), against
    0.2472 and 0.2040 with the peak at 0, and 0.3652 undilated. This confirms that the gain needs the concentration at s = 0.
- **(d) Finite size.** With 127 frequencies (N = 64): ρ = 0.4849 (integer) and 0.3012 (g = 1.8). Both are above constructor A's
  optimised values at N = 128, 0.4624 (integer, SOCP) and 0.2626 (joint). That is as it should be: the Hardy family wins only
  asymptotically.
- **What the numerics do not show:** the limits themselves (convergence ~1/log N). They confirm the closed forms, the near-extremality
  rate and the N-uniform boundedness of the off-peak mass.

### 1.7 Phase 1 verdicts
- **(H1): VALID [proved]** (§1.3), with the explicit finite-N bound ρ ≤ (1 + log N)/(π log(N+1) − 8).
- **(H2): VALID [proved]** (§1.5), with the explicit bound
  ρ ≤ [1 + log N + (2/π) cot(πε)] / [(2 − 2ε)(π log(N+1) − 8)].
- No gap found. Both are upper bounds on the optimal constants, and say nothing about whether C(1) > 0.
- (H1) is the folklore implication "MPS ⇒ Hardy" read backwards. Novelty of (H2) has not been checked; that is for the literature
  role.
