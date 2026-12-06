# Paper audit 2 (independent): `paper/small-order-argument/`

**Paper.** *On the coarse equidistribution of the argument of entire functions of small order* (`main.tex`, `main.pdf`,
12 pages), with the scripts in `code/`.
**Verification record consulted.** `targets/small-order-argument/AUDIT.md` and the files it points to.
**Independence.** No other paper audit was read. All computations were done in `/tmp` on at most two cores. No git write
command was run, and this file is the only file written in the repository.

## 1. Summary

The paper takes up the suggestion of Nazarov and Sodin (arXiv:math/0410341, p. 2) that the constant κ(ρ) of their
Theorem 1.1 can be taken to tend to 1 as ρ → 0. With κ*(ρ) the best constant (Definition 1.1) it proves:

- **Theorem A.** For f entire of order ρ < 1 and ε > 0 there are arbitrarily large r with
  Area({|z| < r : arg f(z) ∈ Ω}) ≥ (1 − C_Aρ − ε)|Ω|r²/2 for all measurable Ω ⊂ T at once, C_A = 85.1856…, together with a
  two-sided bound for all sectors at the same radii. Corollaries: κ*(ρ) ≥ 1 − C_Aρ > 1 − 86ρ; a multiplicative form of
  [NS, Theorem 1.2] for order zero; [NS, Theorem 1.1] with κ(ρ) = 1 − 86ρ for ρ < 1/86.
- **Theorem B.** 1 − κ*(ρ) ≥ c_0(ρ) > 0 for every ρ ∈ (0, 1), and 1 − κ*(ρ) ≥ exp(−3.85/ρ − 3.5) for ρ ≤ 1/2, from
  Fryntov's function tested on the complement of a thin sector.
- Problem 1.5 (the true order of 1 − κ*(ρ)), with a heuristic in §7 suggesting order ρ².

Findings:

1. **The proofs are correct and complete.** I re-derived every lemma and every inequality of Sections 2–5 independently and
   found no gap (§4.1, §4.3). Uniformity in Ω, including arbitrarily short arcs, is automatic, because the per-circle bound
   is a bound on X(s), the essential infimum of the density of ν_s, and the radii depend only on n(t) and ε. Zeros on the
   circle are handled by removing the countable set E ∪ KE of radii. Zeros near the circle enter only through the L¹ bound
   (3.5) and the rational structure (3.9)–(3.10), so no separation from the circle is needed. The passage from "arbitrarily
   large r for each f" to κ* matches Definition 1.1 exactly.
2. **The constants are confirmed exactly** (§4.2): C_A = 85.18567777… < 85.19, and the numerical minimum over the parameters
   is 85.1345. The constant of Theorem B is confirmed with a slack of at least 0.3175 in the exponent, and the numbers in
   Remark 5.3(iii) are reproduced (§4.3).
3. **The shipped scripts** reproduce their shipped outputs byte for byte (§4.4).
4. **One defect, confined to the numerical section.** The deficiencies δ_obs reported in Table 1 for the regular and cluster
   configurations are dominated by the discretization error of the point-histogram estimator in `percircle.py`, which is
   about 10⁻³ here. Computed exactly (bin masses of the push-forward of dθ under the piecewise-linear interpolant of the same
   samples, converged in grid size and bin count), the six regular circles have deficiencies below 10⁻⁴ (below 5·10⁻⁶ for
   ρ = 0.05), not 0.002–0.004. The cluster values drop by 0.0007–0.0018. The sentences in §6 and §7 that quote these
   numbers are therefore wrong. The aligned rows, on which Remark 3.3(iii) rests, are accurate. No proof or theorem is
   affected, and the qualitative conclusions become stronger (R1, §4.5.1).
5. **My independent numerics agree with the theorems** (§4.5):
   - an adversarial test of Lemma 3.2 (270 configurations, every intermediate inequality checked, no violation);
   - random genus-0 products of order 0.005 and 0.01, and a product with clustered zeros, where the bounds (4.4), (4.5),
     (2.8) and (1.3) hold on every circle and at every radius tested;
   - Fryntov's function with T = 10, ρ = 1/2, where the thin-sector area fraction is at least 0.0066 at every tested r,
     about 200 times the proven c.
6. **Citations, quotation and novelty are in order** (§4.6): the quotation, page, theorem numbers and attributions are
   accurate, and I found no citing work and no prior answer.
7. **Compilation and project rules** (§4.7): the paper compiles cleanly to 12 pages, the PDF metadata and author line are as
   required, and the writing rule is satisfied.

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS.**

The mathematics can stand as written. R1 corrects numbers in the numerical Section 6 (which no proof uses) and one sentence
in Section 7. R2 makes the sharpness claim in Remark 3.3(iii) rigorous.

## 3. Required changes

### R1. Table 1, Section 6 and Section 7: replace the values that are histogram noise

*What is wrong.* `percircle.py` counts the J sample points whose value F_s(θ_i) mod 2π falls in each of B bins. With
n(s) ≈ 200–440 windings, J = 2²¹–2²² and B = 256 or 512, each bin is filled during about n(s) separate passes. Each pass has
a rounding error of up to one sample, and taking the minimum over the B bins turns these errors into a spurious deficiency of
order 10⁻³.

The first regular circle (ρ = 0.05, s = 200.37²⁰) shows this clearly:

- The histogram gives 0.00183 at the midpoints (i + ½)2π/J with J = 2²¹ (the shipped value), 0.00293 at the points 2πi/J
  with J = 2²¹, and 0.00122 at the points 2πi/J with J = 2²².
- The exact bin masses give less than 5·10⁻⁶ for J = 2²¹, 2²² and 2²³, and for B = 256 and 4096.

I used the same zero sets as the shipped scripts (same seed, same order of random draws). My histogram values reproduce the
shipped ones digit for digit, so the differences below come from the estimator alone.

| configuration (Table 1) | shipped δ_obs | exact δ_obs |
|---|---|---|
| regular, ρ = 0.05, three radii | 0.00183, 0.00269, 0.00415 | < 5·10⁻⁶ for each |
| regular, ρ = 0.1, three radii | 0.00232, 0.00256, 0.00232 | 6·10⁻⁵, 3·10⁻⁵, 3·10⁻⁵ |
| clusters, M = 10, trials 0–2 | 0.00549, 0.00220, 0.00793 | 0.00464, 0.00094, 0.00703 |
| clusters, M = 40, trials 0–2 | 0.01196, 0.00964, 0.00708 | 0.01012, 0.00797, 0.00638 |
| aligned, the five rows (B = 64) | 0.0239, 0.0459, 0.0445, 0.0335, 0.0027 | 0.0235, 0.0459, 0.0443, 0.0336, 0.0027 |

The five "equispaced" rows of `percircle.txt`, which are not in Table 1, are affected in the same way: shipped
0.00098–0.00281, exact 0.00003–0.00230.

The tiny regular values are what the mechanism of §7 predicts. The nearest zeros lie at relative distance about 0.04
(ρ = 0.05) and 0.02 (ρ = 0.1) from these circles, which is far more than 1/N'.

*Required edits (option A, recommended).*

(a) In `percircle.py` and `aligned.py`, replace the histogram by the exact bin masses of the piecewise-linear interpolant,
set δ_obs = 1 − (B/2π)·(smallest mass), and regenerate `percircle.txt` and `aligned.txt`. For example (tested against an
independent implementation; it uses the sample points 2πi/J):

```python
def pl_bin_masses(F, n, B):
    """Exact masses of B equal bins of T under the push-forward of d(theta) by the piecewise linear
    interpolant of the lifted samples F[i] = F_s(2 pi i/J), with F_s(2 pi) = F_s(0) + 2 pi n."""
    J = len(F); h = 2*np.pi/J; w = 2*np.pi/B
    Fe = np.append(F, F[0] + 2*np.pi*n)
    lo = np.minimum(Fe[:-1], Fe[1:]); hi = np.maximum(Fe[:-1], Fe[1:])
    off = np.floor(lo.min()/(2*np.pi))*2*np.pi; lo = lo - off; hi = hi - off
    il = np.floor(lo/w).astype(np.int64); ih = np.floor(hi/w).astype(np.int64); nb = int(ih.max()) + 2
    s = il == ih
    m = np.bincount(il[s], np.full(int(s.sum()), h), nb)
    d = ~s; rate = h/(hi[d] - lo[d]); a, b = il[d], ih[d]
    m += np.bincount(a, ((a + 1)*w - lo[d])*rate, nb) + np.bincount(b, (hi[d] - b*w)*rate, nb)
    m += np.cumsum(np.bincount(a + 1, w*rate, nb + 1) - np.bincount(b, w*rate, nb + 1))[:nb]
    return np.bincount(np.arange(nb) % B, m, B)     # the masses sum to 2 pi
```

(b) §6, paragraph "One circle". Replace

> distribute these points into $B$ equal bins of $\T$ according to $F_s$ modulo $2\pi$, and report
> $\delta_{\rm obs}=1-B\cdot(\text{smallest bin mass})$, the largest relative deficiency of $\nu_s$ on the $B$ bins. Up to
> discretization, $\delta_{\rm obs}\le1-X(s)$.

by

> compute the exact masses of $B$ equal bins of $\T$ under the image of $\dd\theta$ by the piecewise linear interpolant of
> these values modulo $2\pi$, and report $\delta_{\rm obs}=1-\frac B{2\pi}\cdot(\text{smallest bin mass})$, the largest
> relative deficiency of $\nu_s$ on the $B$ bins. The values do not change, to the digits shown, when the number of points is
> doubled or $B$ is increased to $4096$, and up to this accuracy $\delta_{\rm obs}\le1-X(s)$. (Counting the sample points in
> each bin instead would introduce errors of order $10^{-3}$ here.)

(c) Table 1, column δ_obs. Use "$<10^{-5}$" for regular, ρ = 0.05; "$3\cdot10^{-5}$--$6\cdot10^{-5}$" for regular, ρ = 0.1;
"$0.0009$--$0.0070$" for clusters, M = 10; and "$0.0064$--$0.0101$" for clusters, M = 40. The aligned rows become $0.0235$,
$0.0459$, $0.0443$, $0.0336$ and $0.0027$. In each case, use the values printed by the regenerated scripts.

(d) §6. Replace "For the regular configurations the lemma is vacuous ($\delta>1$), while the observed deficiency is about
$0.002$--$0.004$." by "For the regular configurations the lemma is vacuous ($\delta>1$), while the observed deficiency is
below $10^{-4}$."

(e) §7, paragraph "Where Theorem A loses". Replace "For the regular configurations of Table~\ref{tab:circle} the observed
deficiencies are $60$ to $240$ times smaller than $\mu$." by "For the regular configurations of Table~\ref{tab:circle} the
observed deficiencies are more than $8000$ times smaller than $\mu$." (Here μ ≈ 0.25 and 0.55.)

*Option B (minimal, if the scripts are kept).*

- After "Up to discretization, $\delta_{\rm obs}\le1-X(s)$." add "Here the discretization error of this estimator is of
  order $10^{-3}$; for the regular configurations the values only show that the deficiency is below about $0.005$."
- Mark the regular entries of Table 1 as "$<0.005$".
- End the sentence of (d) with "is below the resolution of the computation, about $0.005$".
- Write the sentence of (e) as "the observed deficiencies are below the resolution of the computation, hence at least $50$
  times smaller than $\mu$".

### R2. Remark 3.3(iii): prove the sharpness claim, or label it numerical

The remark asserts that "the linear order in μ cannot be improved" but supports this only with floating-point evidence. A
short limiting argument proves it. Replace

> On a single circle the linear order in $\mu$ cannot be improved: in the numerical examples of
> Section~\ref{sec:numerics} with $M$ suitably aligned zeros just inside the circle, the deficiency $1-X(s)$ is about
> $\mu/2$ (Table~\ref{tab:circle}).

by

> On a single circle the linear order in $\mu$ cannot be improved. Take $s=1$, $m$ zeros at $0$ and $M$ zeros at
> $(1-d)e^{i\theta_j}$, with the angles $\theta_j$ of the aligned configurations of Section~\ref{sec:numerics}, so that
> $N'=m$ and $\mu=M/m$. Since $\re\frac z{z-a_j}=\frac12\bigl(1+P_{1-d}(\theta-\theta_j)\bigr)$, as $d\to0$ the branch with
> $F_1(0)=0$ converges, uniformly on compact subsets of $\T\setminus\{\theta_j\}$, to
> $(m+\frac M2)\theta+\pi\#\{j\colon\theta_j<\theta\}$, whose $M$ jumps all cover $(0,\pi)$ modulo $2\pi$. Hence
> $\limsup_{d\to0}\nu_1(I)/|I|\le m/(m+\frac M2)$ for every arc $I\subset(0,\pi)$, so that
> $1-X(1)\ge\mu/(2+\mu)-o(1)$. Numerically the deficiency is already about $\mu/2$ for $d=10^{-4}$ (Table~\ref{tab:circle}).

I checked this argument. In the limit, each y ∈ (0, π) has m + M lifts in the range of F_0, of which M lie inside jumps, and
the continuous part has speed m + M/2. If the authors prefer not to add it, replace the first clause by "Numerically, the
linear order in $\mu$ is attained on a single circle:".

## 4. Verification details

### 4.1 Proof of Theorem A

I read Sections 2–4 line by line and re-derived each step; every step holds as written. These points got particular care:

- **Lemma 2.1.** Jensen's formula for g = f/z^m; Σ|a_k|⁻¹ < ∞ by integration by parts with ρ' < 1; Hadamard's theorem
  with genus 0.
- **Lemma 2.2.** The right derivative of H uses the right-continuity of n; φ is locally Lipschitz, hence absolutely
  continuous; (H3) follows by Stieltjes integration by parts and n(R)/R → 0.
- **Lemma 2.3.**
  - (a) arg f is a submersion off the countable set Z_f ∪ Z_{f'}, so preimages of null sets are null; then Tonelli in polar
    coordinates.
  - (b) F_s' ≢ 0, also when n(s) = 0 (maximum principle and open mapping). Finitely many critical points give ν_s ≪ dθ, and
    X(s) is the essential infimum of the density, which equals the infimum over arcs with rational endpoints (Lebesgue
    points).
  - (c) s ↦ ν_s(I) is continuous off E by dominated convergence (finitely many exceptional θ), so X is upper semicontinuous
    and D(r) is well defined.
- **Lemma 3.1.** (a) The cases q = 0 and q ≥ 1, the intervals I_j of length ≤ 2π, and the tail term 2π/λ. (b) N ≥ 1 and
  the 2πN-periodicity of ω. (c) As stated.
- **(3.2)–(3.5).** Re z/(z − a) = ½(1 ± P_q) with q = |a|/s or s/|a|. The sup bounds q/(1 − q) and the variations
  4q/(1 − q²) follow from the unimodality of P_q, and the L¹ bound holds.
- **(3.7)–(3.10).** The bounds on E_near and E_far hold; for the infinite far sum, the variation is lower semicontinuous. On
  the circle E_mid = P/Q with deg Q = 2M and deg P ≤ 2M, so each level set has at most 2M points. Since
  deg(P'Q − PQ') ≤ 4M − 1, there are at most 4M critical points.
- **Lemma 3.2.**
  - Step 1: Chebyshev's inequality; the case G = ∅ gives δ ≥ 1.
  - Step 2: F_s' ≥ λ on G.
  - Step 3: |Z| ≤ 4M, and each nondegenerate component of G has two distinct endpoints in Z, so p ≤ 2M.
  - Step 4: at most p + 4M ≤ 6M monotone pieces, each with oscillation ≤ 2ηN'; at most 4M pieces if G = T.
  - Steps 5–6: Lemma 3.1 on each arc and the bookkeeping of δ, with the case G = T via Lemma 3.1(b).
- **Lemma 4.1.** μ ≤ e^ℓ − 1 because H(Ks) ≥ n(Ks); KΦ/N' ≤ e^ℓ by (H3); δ is increasing in β; e^x − 1 ≤ (μ_0/ℓ_0)x on
  [0, ℓ_0] by convexity. The hypothesis s/K ∉ E is exactly what gives n(s/K) = N'.
- **Proof of Theorem A.**
  - The two-sided bound comes from applying (1.2) to T∖Ω. Polynomials are handled with K(s) → ∞.
  - (4.4) holds off the countable set E ∪ KE, including min{1, C_3ψ} ≤ (C_3 + 1)x in both cases x ≤ 1/(C_3 + 1) and
    x > 1/(C_3 + 1).
  - (4.5) follows by Tonelli. ε_1(r) → 0 because n(s/K) → ∞, and ĥ is continuous as the convolution of a bounded function
    with an integrable kernel.
  - (4.6) follows from the monotonicity and 1-Lipschitz property of φ, with 2cC_3 + C_3 + 1 = C_A and ∫2ue^{−2u}du = ½.
  - The choice of ρ', τ and V_2 and the ε bookkeeping are correct.
- **Corollaries 1.2–1.4.** Correct, as is the remark that Corollary 1.3 implies (1.1): replacing ε by ε/2π gives
  (1 − ε/2π)α/2π ≥ (α − ε)/2π because α ≤ 2π.

The three points singled out in the task:

- **Uniformity in Ω, including tiny arcs.** Lemma 3.2 bounds X(s), which by Lemma 2.3(b) is the essential infimum of the
  density of ν_s. So (2.8) holds for every measurable Ω at once, and the radii chosen in Section 4 depend only on n(t) and ε
  (Remark 4.2). No arc length enters anywhere.
- **Zeros on or near the circle.** Circles through zeros form the countable set E. They are removed together with KE (which
  is needed for n(s/K) = N'), and this does not affect the integrals in (4.5). Zeros near the circle are middle zeros. They
  enter only through the L¹ bound (3.5), used in Chebyshev's inequality for B, and through the degree bounds (3.9)–(3.10).
  The proof therefore needs no lower bound on their distance to the circle; the numerics of §4.5.2 go down to relative
  distance 10⁻⁴.
- **From "arbitrarily large r" to κ*.** For each f of order ρ, Definition 1.1 asks for arbitrarily large r at which
  A(r, S, f) ≥ κα/2π for all S. Theorem A with ε = 1 − C_Aρ − κ supplies exactly this for every κ < 1 − C_Aρ. Only the
  supremum is claimed, so nothing has to be attained. κ* ≤ 1 follows from k disjoint sectors, and κ* > 0 from
  [NS, Theorem 1.1].

### 4.2 Constants

I used exact rational arithmetic and 50-digit logarithms:

- β_0 = 31/120 and 1 − η − β_0 = 361/600.
- C_1 = 13782050/912247 = 15.10780… and C_2 = 334800/130321 = 2.56904….
- ℓ_0 = log(16/15) = 0.0645385…, and C_1μ_0/ℓ_0 = 15.6059822… > 1/ℓ_0 = 15.4946221….
- C_A = 85.1856777… < 85.19, so 86 − C_A = 0.81432… > 0.

Minimizing C_A over (K, μ_0, η) gives 85.13449 at (9.087, 0.06646, 0.13763), where the two terms in the definition of C_3
coincide. This matches "about 85.13" in §4.1 of the paper.

### 4.3 Theorem B

- **Lemmas 5.1 and 5.2 and the proof of Theorem B** were re-derived. In Lemma 5.2, the bounds |1 − z/T^j| ≤ 2T^{k−j} for
  j < k (using T > 2) and ≤ exp(2T^{k−j}) for j > k are correct, as is the use of m_k > T^{kρ} − 1 with log σ < 0.
  Extending the sums to all i ≥ 1 only adds positive terms.
- **The choice T = e^{1/ρ}.** Σ ie^{−i} = 0.92067359…, Σ e^{−i} = 0.58197670…, and (log 2 + 2)Σ e^{−i} = 1.5673489…. Hence
  0.92067/ρ ≤ Γ ≤ 0.92068/ρ + 1.5674, and Γ ≥ 1.84 for ρ ≤ ½. Also 2·1.5674 + 2 log(1 + e^{−1.84}) = 3.4296 ≤ 3.43 and
  2·0.92068 + 2 = 3.84136 ≤ 3.8414.
- **Spot checks.** At 19 values of ρ ∈ [0.0005, 0.5], with the series summed to 40 digits, Γ lies between the two bounds,
  and log c(T = e^{1/ρ}) exceeds −3.85/ρ − 3.5 by at least 0.3175 (the minimum is at ρ = ½).
- **Remark 5.3(iii).** Optimizing over T gives ρ log c_0(ρ) = −3.9130, −3.8763, −3.8539 and −3.8463 at ρ = 0.1, 0.05,
  0.02 and 0.01. The minimum over x of 2(xe^{−x}(1 − e^{−x})^{−2} + x) is 3.838718, at x = 1.037393, against 3.841347 at
  x = 1. All as stated.
- **Remark 5.3(i)–(ii).** Correct: the preimage of a ray is null, and a function tending to 1 in an angle of opening 2γ
  gives 1 − κ* ≥ γ/π.

### 4.4 Shipped scripts

I ran copies of `check_constants.py`, `thmB_check.py`, `percircle.py`, `aligned.py` and `cage.py` in `/tmp`. All five
outputs are byte-identical to the shipped `.txt` files.

### 4.5 Independent numerics (evidence only)

The code is my own and is not shipped. It computes a closed-form continuous branch of arg f on the circle, factor by factor,
and the exact bin masses of the push-forward under the piecewise-linear interpolant. Unit tests:

- monomials give ratios 1 ± 3·10⁻¹⁴;
- the formula for F' agrees with numerical differentiation to 10⁻¹⁵;
- the bin masses agree with the exact density Σ_j 1/F'(θ_j) to 2·10⁻⁸.

**4.5.1 Recomputation of Table 1.** See R1. The exact values agree to all printed digits for J = 2²¹, 2²² and 2²³ and for
B = 256 (or 512) and 4096.

**4.5.2 Adversarial test of Lemma 3.2.**

- *Configurations (270 in total).* N' = 40, 200 or 1000: zeros at the origin plus 25 near zeros, three of them just inside
  |a| = s/K. M = 0–66 middle zeros (μ ≤ 0.075) in seven arrangements: single spikes just inside the circle; single spikes
  just outside; mixed clusters; aligned jumps; log-uniform moduli; zeros at the radii s/K and Ks; all zeros on one ray. The
  relative distance from the circle is d = 10⁻⁴, 10⁻³ or 10⁻² where it applies. Each configuration was run without far
  zeros and with far zeros of total weight KΦ/N' ≈ 1. J = 2²⁰, B = 4096.
- *Checks.* For each configuration I checked every intermediate claim of the proof:
  - the splitting (3.6) and the three bounds in (3.7);
  - V(E_near) + V(E_far) ≤ V_0, |B| ≤ 2πμ/η and F_s' ≥ λ on G;
  - p ≤ 2M and ΣV_J(F_s') ≤ V_0 + 12ηMN';
  - level sets have at most 2M points and there are at most 4M critical points;
  - δ_obs ≤ δ.
- *Result.* No violation. The largest δ_obs/μ is 0.533, for one zero just outside the circle with far zeros present. This is
  consistent with the sharp value μ/(2 + μ) of R2. The largest δ_obs/δ is 0.037.

**4.5.3 Random genus-0 products of small order.**

- *Setup.* The zeros have log-moduli (log Γ_k)/ρ, where Γ_k are the partial sums of i.i.d. standard exponentials, so the
  zeros form a Poisson process with n(t) ≈ t^ρ; their arguments are uniform. I used ρ = 0.005 (800 circles, n(s) = 90–107)
  and ρ = 0.01 (750 circles, n(s) = 90–118). For ρ = 0.005 I also used a product with clusters of up to 20 coincident zeros
  on the positive axis every 50 units of log r (1600 circles, n(s) = 69–114). Theorem A is not vacuous for these ρ.
- *Bin masses.* Exact, with B = 1024 and J = 2¹⁵.

| check | ρ = 0.005 | ρ = 0.01 | clustered, ρ = 0.005 |
|---|---|---|---|
| max of 1 − X(s) (median) | 5.3·10⁻³ (5·10⁻⁸) | 7.5·10⁻³ (2·10⁻⁷) | 7.2·10⁻² (10⁻¹²) |
| smallest margin in (4.4), h + m_2 − (1 − X) | 0.105 | 0.316 | 0.023 |
| max D(r), against C_Aρ | 4.3·10⁻⁴ vs 0.43 | 5.2·10⁻⁴ vs 0.85 | 1.9·10⁻² vs 0.43 |
| smallest margin in (4.5) | 0.17 | 0.44 | 0.023 |
| min over r and arcs of A/(α/2π) | 0.99957 | 0.99954 | 0.98929 |

Lemma 4.1's (4.3) holds wherever ℓ(s) ≤ ℓ_0. For every bin-aligned arc of 1 to 1023 of the 1024 bins, and at every radius,
the lower bound (2.8) and the upper bound (1.3), with D(r) in place of C_Aρ + ε, hold.

**4.5.4 Fryntov's function, T = 10, ρ = 1/2.** Here Γ = 2.8029, e^{−Γ} = 0.0606 and c = 3.27·10⁻⁵.

- *Flat discs.* The largest disc around T^k on which |P| < sin(α/2) has relative radius 0.43, 0.39 and 0.36 for k = 3, 4
  and 5 (α = 4π/256), against σ < 0.061 in the proof.
- *Area fractions.* I computed A(r, S_α, f) for 10^{3.6} ≤ r ≤ 10^{5.4} from exact bin masses on about 2500 circles. Its
  minimum is 0.0361, 0.0126 and 0.00655 for α/2π = 0.0313, 0.0078 and 0.00195, attained just before the next flat disc.
  This is well above both c and the per-radius bound σ²T^{2k}/r² of the proof.
- *Consequence for this f.* For the complementary sector, A/(1 − α/2π) ≤ 0.9954 on this range of r.

**4.5.5 Cage (§7).** My own construction (quantiles j − ½ of ς) gives an oscillation of 4.01·10⁻⁸ on |z − 1| = 0.8R for
(N, R) = (4000, 0.1). This equals the shipped value. For (16000, 0.05) both computations are at rounding level (O3). I also
checked the claims about the potential of ς analytically: the Fourier coefficients, the potential −N log|z| + const in
|z − 1| < R, and positivity if and only if p ≥ 2NR/(1 − R).

### 4.6 Citations, quotation, novelty

- **Quotation.** The quoted Theorem 1.1 and the two sentences after it agree verbatim with a local copy of the arXiv source
  and with page 2 of the arXiv PDF. The statement (1.1) of [NS, Theorem 1.2] is correct. The use of complementary sectors
  right after that theorem, the two examples in [NS, Section 1] (Fryntov's function for ρ ≤ ½ and a function tending to 1 in
  an angle for ρ > ½), and the description of the proof of [NS, Theorem 1.2] (radius U²r_δ, a choice of Pólya-peak type) are
  accurately attributed.
- **Bibliography.** Correct: [NS] Mat. Fiz. Anal. Geom. 11 (2004), no. 4, 492–506; [Ed] J. Analyse Math. 14 (1965),
  79–107; [KN] 1974; [Le] Transl. Math. Monographs 150 (1996).
- **Novelty.** zbMATH Open lists no document citing [NS]; I validated the citation query on a control record. OpenAlex
  reports 0 citing works. A further citation index lists one "citation", which is a 2018 faculty publication list
  unrelated to the subject. Web searches for the question (κ(ρ) → 1, coarse equidistribution, small order) found no prior
  answer. I agree with §1.4 that Theorem A and Corollaries 1.2–1.4 are new as far as one can tell. The account of what is
  implicit in [NS] and what is new in Theorem B is fair.

### 4.7 Compilation, metadata, writing rule

- **Compilation.** Three pdflatex passes in `/tmp` give no errors, no warnings and no overfull boxes, and 12 pages. The text
  of the compiled PDF is identical to that of the shipped `main.pdf`.
- **Metadata.** For the shipped and the recompiled PDF: Title is the paper title, Author is "Curated by Paata Ivanisvili",
  and Creator and Producer are empty.
- **Author line.** On the title page and in the running heads it reads exactly "Curated by Paata Ivanisvili", without
  affiliation or e-mail; `\NoCaseChange` prevents capitalization.
- **Writing rule.** In `main.tex`, `main.pdf` and `code/`, the only company names are in the prescribed one-line
  acknowledgment, which is the last line before the bibliography.

## 5. Optional suggestions

- **O1.** In the proof of Corollary 1.2, add at the start: "If $C_A\rho\ge1$ there is nothing to prove, since $\kappa=0$ is
  admissible."
- **O2.** In Remark 5.3(iii), rephrase the first sentence as "Within the family \eqref{eq:fryntov}, the choice
  $T=e^{1/\rho}$ nearly optimizes, for small $\rho$, the bound given by this argument." The actual flat discs of the family
  are much larger than the discs D_k used in the proof (§4.5.4). So "nearly optimal within the family" should not be read as
  a statement about the family itself.
- **O3.** In §7, the value "$4\cdot10^{-12}$" for (16000, 0.05) is at rounding level. The shipped `cage.txt` shows
  2.7–3.9·10⁻¹² at every κ from 0.3 to 0.8, and my implementation gives 1.3·10⁻¹¹. Write "below $10^{-11}$, the level of
  rounding errors".
- **O4.** §1.4 could cite a classical lower bound for the logarithmic derivative on circles, which would put Step 2 of
  Lemma 3.2 in context; novelty is unaffected. For example: J. Miles and J. Rossi, *Linear combinations of logarithmic
  derivatives of entire functions with applications to differential equations*, Pacific J. Math. 174 (1996), no. 1,
  195–214 (Zbl 0861.30025). They bound |Σ c_j zF_j'/F_j| from below in terms of the counting functions, for r in a set of
  positive logarithmic density and θ in a set of fixed positive measure.
- **O5.** The "equispaced" rows of `percircle.txt` are not mentioned in the paper. Either mention them in §6 or drop them
  from the script.
- **O6.** §7 could record the numerical observation of §4.5.4: for T = 10, ρ = ½ the flat discs of Fryntov's function have
  relative radius about 0.36, and the thin-sector area fraction stays above 0.0066. This illustrates that Theorem B's c_0
  is conservative.

## Re-review

**Version reviewed.** `main.tex` (md5 5e0b5fdb…, 628 lines), `main.pdf` (md5 979a8a10…, 13 pages), the shipped `code/`,
and `REVISIONS.md`. I compared `main.tex` with the version of my first report (25 diff hunks) and checked every changed
passage. As before, I read no other paper audit, ran all computations in `/tmp` on at most two cores, ran no git write
command, and changed nothing in the repository except appending this section.

### R1 (Table 1, §6, §7): resolved

- **Estimator.** `percircle.py` and `aligned.py` now compute exact bin masses of the push-forward of dθ under the
  piecewise-linear interpolant (`pl_bin_masses`). I checked the implementation: segments inside one bin, partial end bins, a
  difference array for the interior bins, folding mod B, and an assertion that the masses add up to 2π. It is correct and
  agrees with my independent implementation.
- **Reruns.** I reran all six scripts on copies in `/tmp`: `check_constants.py`, `thmB_check.py`, `cage.py`,
  `flat_discs.py`, `aligned.py` and `percircle.py`. All six outputs are byte-identical to the shipped `.txt` files.
- **Regular deficiencies are below 10⁻⁴.** They are (5.4, 2.9, 1.6)·10⁻⁷ for ρ = 0.05 and (5.6, 3.1, 3.3)·10⁻⁵ for
  ρ = 0.1, at (J, B), (2J, B) and (2J, 4096) alike. This agrees with my exact values from the first report (below 5·10⁻⁶,
  and 6, 3, 3·10⁻⁵). The equispaced, cluster and aligned values agree with my independent recomputation to every printed
  digit.
- **Every number in the text matches the outputs.**

  | claim in the paper | value from the outputs |
  |---|---|
  | doubling J changes δ_obs by at most 3·10⁻⁷ | at most 3.0·10⁻⁷ |
  | B = 4096 changes δ_obs by at most 2% | at most 1.4% |
  | δ_obs ≤ δ in all cases | true |
  | aligned rows with d = 10⁻⁴ are within 0.004 of μ/(2+μ) | within 0.0034 |
  | regular δ_obs is more than 9000 times smaller than μ (§7) | smallest ratio μ/δ_obs is 9.85·10³ |
  | δ/δ_obs is 28 to 29 for the aligned rows with d = 10⁻⁴ (Remark 3.3(iii)) | 27.7, 28.3 and 29.3 |

  All entries of Table 1 are correct (N', M, μ, δ_obs and δ), including the new equispaced row.

### R2 (sharpness, now Proposition 3.4): resolved; the proof is correct and complete

I checked every step.

- **Setting.** Since 1/K ≤ ½ < 1 − d < 1, every a_j is a middle zero. Hence N' = m, Φ = 0 and 1 ∉ E. The hypothesis
  (L−1)M < m − ½ is equivalent to (2L−1)M + 1 < 2v, that is, to θ_M < 2π.
- **Branch.** By (2.3) and (3.1), F_1' = m + Σ_j ½(1 + P_q(θ − θ_j)) = v + ½Σ_j P_q(θ − θ_j). Since G_d(0) = 0 and
  G_d' = F_1', we have G_d = F_1 − F_1(0). X is an infimum over all measurable Ω, so it is invariant under this rotation.
- **Pointwise limit.** Let θ ≠ θ_j. The interval [−θ_j, θ − θ_j] lies in (−2π, 2π) at positive distance from ±2π, and it
  contains a neighbourhood of 0 exactly when θ > θ_j. P_q → 0 uniformly away from 2πℤ and has integral 2π over a period, so
  the integral tends to 2π or to 0.
- **Image of G_0.**
  - G_0(θ_j−) = π((2L−1)j + 1) + π(j − 1) = 2πLj, so the jumps cover [2πLj, 2πLj + π]. These intervals are disjoint because
    L ≥ 1, and G_0(2π) = 2π(m + M).
  - The hypothesis gives LM ≤ m + M − 1. So the M jump intervals contain exactly M of the m + M translates Ī + 2πk lying in
    [0, 2π(m+M)], and the other m translates are disjoint from them.
  - Since G_0 has slope v, the preimage has measure m|I|/v.
- **Limit step.** If θ ≠ θ_j and G_0(θ) lies outside the closed set Ī + 2πℤ, then G_d(θ) ∉ I + 2πℤ for all small d. Apply
  the reverse Fatou lemma along any sequence d_n → 0 (the integrands are bounded by 1 on a finite measure space). This gives
  limsup ν_1(I) ≤ m|I|/v, and m/v = 2/(2 + μ).

**Numerical test.** My own code uses two independent methods:

- (a) exact PL bin masses with B = 1024 and B = 64, J = 2²⁰ (d ≥ 10⁻⁴) or 2²² (d < 10⁻⁴), each repeated at 2J;
- (b) the pointwise density ψ(y) = Σ_k 1/G_d'(θ_k), summed over the m + M solutions of G_d(θ) = y + 2πk. The solutions are
  found by bisection on the increasing branch, and ψ is minimized over a grid of y.

Method (a) with B = 1024 agrees with (b) to 10⁻⁵; with B = 64 the agreement is within 10⁻⁴. The table gives the values from
method (b).

| (m, M, L) | μ/(2+μ) | 1 − X_d(1), d = 10⁻² | d = 10⁻⁴ | d = 10⁻⁶ |
|---|---|---|---|---|
| (200, 10, 5) | 0.02439 | 0.00146 | 0.02354 | 0.02438 |
| (200, 20, 1) | 0.04762 | 0.00047 | 0.04570 | 0.04760 |
| (100, 30, 3) | 0.13043 | 0.02350 | 0.12784 | 0.13041 |
| (50, 50, 1) | 0.33333 | 0.07056 | 0.32842 | 0.33328 |
| (10, 3, 2) | 0.13043 | 0.10698 | 0.13017 | 0.13043 |
| (3, 5, 1) | 0.45455 | 0.40934 | 0.45407 | 0.45454 |
| (1, 1, 1) | 0.33333 | 0.32455 | 0.33324 | 0.33333 |
| (1, 3, 1) | 0.60000 | 0.57221 | 0.59972 | 0.60000 |
| (2, 7, 1) | 0.63636 | 0.57205 | 0.63569 | 0.63636 |

- **Convergence.** In every case 1 − X_d(1) increases to μ/(2+μ) as d decreases. At d = 10⁻⁶ it is within 6·10⁻⁵ of the
  limit, and to the digits computed it never exceeds it. For d ≤ 10⁻⁴ the density is smallest at G_d ≈ π/2 mod 2π, in the
  middle of (0, π).
- **Profile.** For (10, 3, 2) and (50, 50, 1) at d = 10⁻⁶, the 16-bin profile of ν_1 equals m/v on (0, π) and (m + M)/v on
  (π, 2π) to within 1.8·10⁻⁴, except in the bins next to 0 and π.
- **What this shows.** The liminf in Proposition 3.4 is in fact a limit, equal to μ/(2+μ) and approached from below. This is
  consistent with the "− ε" in Remark 3.3(iii).
- **The hypothesis is sufficient but not necessary.** (10, 5, 3) and (10, 4, 4) violate it. There the angles that wrap past
  2π move every jump onto (π, 2π) mod 2π, and the limit is again μ/(2+μ). For (4, 4, 3) the jumps split evenly between the
  two half-circles, and the deficiency tends to 0. The statement needs no change.

### Other changed passages: all correct

- **Abstract.** "non-constant" now matches Theorem A.
- **§1.1.** The quoted Theorem 1.1 and the two sentences after it agree verbatim with p. 2 of arXiv:math/0410341v1
  (Section 1, "Main results").
- **§1.2.** "κ*(ρ) < 1 for every ρ ∈ (0, 1)" is correct.
- **§1.3.** The new sentences on averaging are accurate. The mean of log(n(Ks)/n(s/K)) over an interval of log s telescopes,
  so it is at most about 2ρ log K over long ranges, while the ratio itself can have a large mean. N1 below concerns an older
  phrase in this paragraph.
- **§1.4.**
  - *[MR].* I read Theorem 1 of [MR] in the original. With L = 1 and c_1 = 1 it gives |zF'/F| ≥ βn(r) on a set U_r. Here
    m(U_r) > ((1 − β)/(7M₀(ρ + 1)))², for r in a set of lower logarithmic density at least 1 − 3/M₀ (any M₀ > 3), and for
    any finite order. The sentence in the paper is accurate.
  - *[ZK].* The sentence matches the zbMATH review (Zbl 1362.30039). The paper studies how strongly regular growth of
    order-zero functions relates to the angular density of zeros and to regular growth of log|f| and arg f in L^p[0, 2π],
    p ≥ 1.
  - The rewording "Only the explicit bound (B) is new" is fine.
- **References.**
  - [MR], Pacific J. Math. 174 (1996), no. 1, 195–214, matches the DOI metadata (10.2140/pjm.1996.174.195).
  - [ZK], Math. Notes 100 (2016), no. 3–4, 380–390, matches the DOI metadata (10.1134/S0001434616090042). The Russian
    original is Mat. Zametki 100 (2016), no. 3, 363–374.
  - Authors and titles are exact.
- **Lemma 2.1.** [Le, Lecture 4, Section 4.2] is "The Hadamard theorem" (p. 26), in Lecture 4, "Factorization of entire
  functions of finite order", according to the book's table of contents.
- **(H3).** The Tonelli identity H(T) = m + Σ_k min{1, T/|a_k|} = n(T) + TΣ_{|a_k|>T}|a_k|⁻¹ is correct. It removes the need
  for n(R)/R → 0.
- **§4.1 and the proof of Corollary 1.2.** "For these formulas" is correct. The proof of Corollary 1.2 now adopts O1: κ = 0
  is admissible.
- **Remark 5.3(iii).**
  - The rephrasing adopts O2.
  - The flat-disc radii 0.43, 0.39 and 0.36 against e^{−Γ} ≈ 0.061 agree with my independent values 0.4320, 0.3873 and
    0.3603, and with the output of `flat_discs.py`.
  - The maximum principle justifies the bisection.
- **§6.** The descriptions of the scripts and configurations match the code. The equispaced cases are now included (O5).
- **§7.**
  - The cage values are 4.01·10⁻⁸ and, for (16000, 0.05), 2.7–3.9·10⁻¹² ("below 10⁻¹¹", O3).
  - "σ < e^{−Γ} < e^{−0.92/ρ}" follows from Γ ≥ 0.92067/ρ in §5.
  - The restated missing lemma (ii), in terms of the local growth rate γ, is a coherent heuristic.

### Compilation, metadata, writing rule

- **Compilation.** Three pdflatex passes in `/tmp` give no errors, no warnings, no overfull or underfull boxes, no undefined
  references and no "??", and 13 pages. The extracted text is identical to that of the shipped `main.pdf`.
- **Metadata.** For both PDFs, Title is the paper title, Author is "Curated by Paata Ivanisvili", and Creator and Producer
  are empty. The author line is unchanged.
- **Writing rule.** Company names occur in `main.tex` and the PDF only in the single acknowledgment line before the
  bibliography. There are none in `code/` or in the PDF metadata.

### Remaining optional points (no revision required)

- **N1 (pre-existing).** §1.3 says "The ratio M/N' is at most n(Ks)/n(s/K) − 1". N' counts |a_k| < s/K, while n counts
  |a_k| ≤ s/K. So this is an equality when s/K ∉ E, and false (M/N' is larger) when zeros lie on {|z| = s/K}. Writing
  "equals n(Ks)/n(s/K) − 1 when no zero lies on {|z| = s/K}" would be exact, as in the proof of Lemma 4.1.
- **N2.** Remark 3.3(iii) refers to "the examples of Table 1 with d = 10⁻⁴". Four of the five equispaced cases also have
  d = 10⁻⁴ (not shown in the table), and their ratios are much larger. "The aligned examples" would be unambiguous.

### Final verdict

**PASS.** Both required changes are made correctly. Proposition 3.4 gives a correct and complete proof of the sharpness
claim, and the numerics confirm it. I found no new error in the changed passages or in the two new references.
