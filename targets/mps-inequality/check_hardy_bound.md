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

---------------------------------------------------------------------------------------------------------------------------------

## Phase 2 — hostile check of `audit_hostile.md` §2.3–§2.4 (with §2.6, F2, §5.2)

- **Provenance.** Phase 1 above was saved before `audit_hostile.md` was opened, and has not been edited since. Its md5,
  ff83e6c451667d088c6c87052cd4a79a, matches the copy in commit 993f8a1.
- **Version checked.** `audit_hostile.md`: 368 lines, md5 764cc8e2f8b48e809053282cdb49bf11.
- **Also read in Phase 2**, for consistency only: `NOTE.md` §3 (K1) and §6 with the ledger updates. `blind_reconstruction.md` and
  `AUDIT.md` were not used.
- **Recomputation scripts:** `/tmp/hardy_check/audit_recheck.py` and `audit_recheck2.py` (mpmath at 30 digits; FFT trapezoid rule;
  Gauss–Legendre in t).

### 2.1 The audit's route
The audit uses the same mechanism as Phase 1, with a different extremal family:
- F_ε(z) = (1−z)^{ε−1} = Σ_n c_n z^n with c_n = binom(n−ε, n) > 0, made finite by damping (r^n) and truncation;
- the Hardy weight equals the MPS weight on the full block {0, …, N−1};
- Lemma 2.1 holds for every 1-periodic P;
- the L¹ mass of |F_ε(e(s))| = |2 sin πs|^{ε−1} concentrates at s = 0 as ε → 0, while the off-peak mass stays bounded.

### 2.2 Line-by-line check of §2.3 (H1)
| Step in audit §2.3 | Check | Status |
|---|---|---|
| The rank of n in {0, …, N−1} is n+1, so MPS for this Λ is Hardy's inequality restricted to degree < N | (R) in §1.2 | correct |
| "π is sharp", with Duren p. 48 cited for the inequality only | Sharpness is witnessed by F_ε below, not taken from the citation | correct |
| (1−z)^{ε−1} = Σ binom(n−ε, n) zⁿ, with positive coefficients | (1−z)^{−α} = Σ (α)_n/n! zⁿ with α = 1−ε ∈ (0,1) | correct |
| W(F_ε) = Σ c_n/(n+1) = ∫_0^1 (1−x)^{ε−1} dx = 1/ε | Tonelli (positive terms) | correct |
| ‖F_ε‖_1 = ∫_T \|2 sin πs\|^{ε−1} = 2^{ε−1}Γ(ε/2)/(√π Γ((1+ε)/2)) ~ 1/(πε) | Equals Γ(ε)/Γ((1+ε)/2)² by duplication. Independent quadrature (s = u^{1/ε}) agrees to 10 digits | correct |
| ε‖F_ε‖_1 = 0.468004, 0.364243, 0.331707, 0.322740, 0.318751 | Reproduced to all printed digits | correct |
| ‖F_ε(r·)‖_1 ≤ ‖F_ε‖_1 "by the Poisson integral" | Needs F_ε ∈ H¹, which holds but is not stated: (1−z)^{−α} ∈ H^p for pα < 1. A direct alternative: \|1−re^{iθ}\|² ≥ r\|1−e^{iθ}\|², so ‖F_ε(r·)‖_1 ≤ r^{−(1−ε)/2}‖F_ε‖_1 | correct (implicit hypothesis) |
| Truncation converges uniformly; W changes by o(1) | W(r) = (1 − (1−r)^ε)/(rε) → 1/ε | correct |
| Certificate N = 2¹⁴, ε = 0.02, r = 1 − 4/N gives 0.40098 < 4/π²; N = 2²⁰ gives 0.37435 | Reproduced 0.400983 and 0.374352, stable from 4N to 16N nodes. Strict decrease of the coefficients verified. Strict Eneström–Kakeya: on \|z\| = 1, z ≠ 1, \|(1−z)P(z)\| > 0, and P(1) > 0, so there are no zeros in \|z\| ≤ 1 | correct; numerical evidence only (no rigorous quadrature error bound), and not needed for (H1) |

**(H1) derivation: correct, no fix needed.**

### 2.3 Line-by-line check of §2.4 (H2)
| Step in audit §2.4 | Check | Status |
|---|---|---|
| ∫_I \|P(e(gt))\| = (1/g)[(2m−1)‖P‖_1 + ∫_{ε′≤\|s\|≤1/2} \|P\|] for g = 2m − 2ε′, 0 < ε′ ≤ 1/2 | Re-derived. [−m+ε′, m−ε′] is 2m−2 periods plus two pieces of length 1−ε′, which fold into one period plus the tail. §1.4 is the case m = 1 | correct |
| λ_j = g(j−1) is g-separated; ranks are preserved | | correct |
| Truncations of F_ε(r·), r ↑ 1: ‖·‖_1 → ‖F_ε‖_1 and W → 1/ε | For an upper bound, ‖·‖_1 ≤ ‖F_ε‖_1 + o(1) suffices | correct |
| "The tail stays bounded: \|F_ε(e(s))\| ≤ (2 sin πε′)^{ε−1} on ε′ ≤ \|s\| ≤ 1/2" | Stated for the boundary function (r = 1) but used for truncations of F_ε(r·). The missing line is in fix (i) below | **minor fix (i)** |
| "Letting ε → 0: C(Δ) ≤ (2m−1)/(gπ) for every g ∈ [Δ, 2m)" | ε·tail → 0 and ε(2m−1)‖F_ε‖_1 → (2m−1)/π. Quantifier: the identity needs ε′ ≤ 1/2, i.e. g ≥ 2m−1. For m ≥ 2 and g < 2m−1, use monotonicity of C with any g′ ∈ [2m−1, 2m). For m = 1 (the claim), [Δ, 2) ⊂ [1, 2) is covered directly | correct; **wording fix (ii)**, only for m ≥ 2 |
| C(Δ) ≤ (1 − 1/(2m))/π for Δ < 2m, and C(Δ) ≤ 1/(2π) on [1, 2) | Infimum over g ↑ 2m | correct |
| R(ε, g) = 0.23417, 0.20063, 0.18579, 0.17026, 0.16963, 0.16095, 0.15937, 0.15918 | All eight reproduced to all printed digits (mpmath) | correct |
| "Each value is an upper bound for C(Δ) for Δ ≤ g" | Needs the tail to converge, not just stay bounded, as r ↑ 1. Dominated convergence with the bound in (i) gives this | correct after fix (i) |
| C(Δ) < 2/π² for Δ ≤ 1.9, and C(Δ) ≤ 0.1703 for Δ ≤ 1.96 | R(0.05, 1.9) = 0.200632 < 0.202642; R(0.01, 1.96) = 0.170257 | correct |
| Finite-N rows: integer 0.63910, 0.57922, 0.53611, 0.50429, 0.48018; dilated 0.50016, 0.44186, 0.40043, 0.36716, 0.34220 | r is not stated, and ε only for the dilated row. All ten values reproduce to 5 digits with r = 1 − k/N, k ∈ [0.5, 1.1], ε ∈ [0.02, 0.04], tuned per N. Each is the ratio of an explicit admissible configuration, so it is a valid upper bound whatever the parameters | **reproducibility nit (iii)** |
| "At N = 2²⁰ the dilated family gives 0.23558" | Reproduced 0.235577 with ε = 0.02, r = 1 − 4/N, g = 1.9 (g not stated) | reproducibility nit (iii) |
| SQ4 remark: halving needs concentration of the L¹ mass at s = 0 | Agrees with §1.4 and with the rotated-extremiser test of §1.6(c) | correct |

**Fixes, all minor and fully specified:**
- **(i)** Insert after "The tail stays bounded": for ε′ ≤ 1/4 and every r ∈ (0, 1), |1 − re^{2πis}| ≥ sin 2πε′ on
  ε′ ≤ |s| ≤ 1/2. Indeed |1 − re^{iθ}|² = (r − cos θ)² + sin²θ ≥ sin²θ when cos θ ≥ 0, and ≥ 1 when cos θ ≤ 0. Hence the tail of
  F_ε(r·) is ≤ 1/sin(2πε′), uniformly in r and ε ∈ (0, 1), and truncation changes it by o(1). For ε′ ∈ (1/4, 1/2] the bound is 1.
  Dominated convergence then gives convergence of the tail to that of F_ε, which is what the R(ε, g) table uses.
- **(ii)** Replace "for every g ∈ [Δ, 2m)" by "for every g ∈ [max(Δ, 2m−1), 2m), hence (by monotonicity of C) for every
  g ∈ [Δ, 2m)".
- **(iii)** State the parameters of the finite-N rows: ε and r = 1 − k/N per N, and g = 1.9 at N = 2²⁰.

### 2.4 Other statements touching (H1) and (H2)
- §2.6 fixes 1–3, F2, and the replacement "C_MPS ≤ 1/π" in K1 are correct. The admissible lower values in NOTE K1 (1/96, 1/30,
  1/26) are all below 1/π, so there is no conflict with (H1).
- §5.2 is correct. The best C in Σ_k |a_k|/k ≤ C∫|f| equals 1/C_Z ≥ π > π²/4, so "C = π²/4 is conjectured" is refuted by (H1).
- The last bullet of §4 ("C_Z ≤ 1/π < π/2") is correct.
- The novelty statement for the C(Δ) bound was not re-checked; that is not this role.

### 2.5 Comparison of the two reconstructions
- **Common ingredients.** Both proofs use the full block {0, …, M} (rank = n+1), Lemma 2.1 for arbitrary P, and Hardy
  near-extremisers with positive coefficients, whose L¹ mass sits at s = 0 with O(1) off-peak mass.
- **Different families.** Phase 1 uses G_N², the square of the truncated Hilbert vector. The audit uses (1−z)^{ε−1}, damped and
  truncated.
- **Different outputs.** Phase 1 gives explicit finite-N bounds and the rate gπρ − 1 ≈ 2.7/log N at g = 1.9. The audit gives the
  exact iterated limits R(ε, g) → 1/(gπ).
- **Shared constraints.** Both need N → ∞ before g ↑ 2, and neither gives anything at Δ = 2. The conclusions agree.

## Verdicts
| Claim | Phase 1 (blind, level 1) | Phase 2 (hostile check of audit §2.3–§2.4) | Final |
|---|---|---|---|
| (H1) C_Z ≤ 1/π | VALID [proved], §1.3 | Derivation correct, no fix needed. The hypothesis F_ε ∈ H¹ is implicit but true. The certificate is numerical only | **VALID** |
| (H2) C(Δ) ≤ 1/(2π) for all Δ ∈ [1, 2) | VALID [proved], §1.5 | Derivation correct, with one minor fully specified fix (the uniform-in-r tail bound (i)), a quantifier tweak (ii) for m ≥ 2 that the claim does not use, and a reproducibility nit (iii) | **VALID** |

Suggested ledger entry:
- (H1) and (H2) [proved — `audit_hostile.md` §2.3–§2.4 with fix (i), and `check_hardy_bound.md` §1.3, §1.5].
- Both rated VALID by an independent blind reconstruction and a hostile check.
- They are upper bounds only, and do not bear on whether C(1) > 0.
