# Blind reconstruction B1 (level 2) — Theorem M (finitely many clusters with small spread)

Reconstructor: blind B1. **Level 2** (statements of C1, NT, Ing, Kol, Lemma W, Lemma RF given without proofs).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3, `paper/turan-constant/main.tex`. Not read: `constructor_A.md`, `code_A/`,
`NOTE.md` §§4–7, `audit_hostile.md`, `AUDIT.md`, other blind files.
Started 2026-12-07 04:42 UTC.

## 0. Claims to reconstruct
- **Lemma W.** Q polynomial of degree N, K>0: |{s∈R : |Q'(s)| ≥ K|Q(s)|}| ≤ C_Z N/K; the set is a union of ≤ N+1 closed intervals.
- **Lemma RF** (relative freezing; statement as in the task).
- **Theorem M** (m clusters, each with spread ≤ κ(n_c−1), arbitrary cluster shifts ω_c): sup_I|P| ≤ C_m e^{B_m(x)n} sup_{I\E}|P|, B_m(0+)=0.
- **m = 2** sanity check.

## 1. Plan
1. Lemma W: write |Q'/Q| = |Σ 1/(s−z_j)|, use Kolmogorov weak (1,1) for the Cauchy/Hilbert transform of the counting measure of
   zeros (handle the real part = Hilbert transform of Poisson-smoothed measure, imaginary part = Poisson integral); interval count by
   real-algebraic counting of the set {|Q'|² − K²|Q|² ≥ 0} (a real polynomial of degree 2N in s).
2. Lemma RF: factorization of each h_g (Theorem A of the paper), freezing on windows of length 4π/γ, Ingham + Nazarov–Turán.
3. Theorem M: induction on m; scale selection for the gaps; groups; one group → C1; ≥2 groups → RF on good set + induction.
4. m = 2 check.

## 2. Progress log
- 04:45 skeleton created.
- 04:52 Read paper Thm A (factorization p = C e^{βz} Q R, Langer (a),(b), far-zero lemma, Re β bound). Reconstruction plan fixed:
  * Lemma W: Re(Q'/Q) = π·H(μ), μ = Σ P_{|b_j|}(·−a_j) + Σ_{real zeros} δ_{a_j}, ‖μ‖ = N  ⇒ Kolmogorov; |Im(Q'/Q)| ≤ π·(Poisson sum),
    Chebyshev. Gives C_Z = 2π(1+C_H) (H normalized as (1/π) p.v.∫). Interval count: {|Q'|² − K²|Q|² ≥ 0}, a real polynomial of
    degree exactly 2N with negative leading coefficient ⇒ ≤ N components (better than N+1).
  * RF: per group, factor h_g at centre 1/2 with W = 1 (θ = 1/2). Need |β| fully (not only Re β): **Im β bounded by the argument
    change along a horizontal segment** (Langer count applied to Im(ξ̄ p(x+iy_0)), a (2n−1)-term sum of spread 2σ). With η = 1/2:
    |Re β| + |Im β| + sup_I |R'/R| ≤ 13.584(n_g−1) + 3.802σ_g — this reproduces the stated K_0 = 13.6(n_g−1)+3.81σ_g exactly.
    Lemma W threshold K = ε_0γ/(8π) ⇒ total log-derivative ≤ ε_0/ℓ on good windows, ℓ = 4π/γ ⇒ relative freezing error ≤ e^{ε_0}−1.
    Then NT on J∩S (|J∩S| ≥ |J|/2) + Ingham ⇒ Σ|a_g| ≤ (Γ_k/2)(m_S + δΣ|a_g|). Window count with a shift-averaged grid
    reproduces the stated measure bound (even slightly better).
  * Thm M: scales Γ^{(i)} = n x^{−i/(2m)}, i = 0..m; ≤ m−1 gaps of the band union, m windows ⇒ an empty window [Γ^{(i*)},Γ^{(i*+1)}).
    Merge gaps < Γ^{(i*)}. One group ⇒ C1 (spread ≤ κn + (m−1) n x^{−(m−1)/(2m)}). ≥ 2 groups ⇒ RF with γ = Γ^{(i*+1)}, then
    induction hypothesis on each group with exceptional set I\G, |I\G| ≲ x^{1/(2m)}.

- 05:06 Numerics (evidence only, `code_blindB1/`): constants arithmetic exact (13.5835 ≤ 13.6, 3.8012 ≤ 3.81); Lemma W on 4000
  random polynomials: max |Z|K/N = 2.24 (proof constant 2π(1+C_H) ≈ 14.75), components ≤ N always; K_0 test on 37 random
  exponential sums: max sup_I|h'/h − Q'/Q| / (13.6(n−1)+3.81σ) = 0.13. Larger K_0 batch running. Now writing full proofs (§§4–8).
- 05:12 §§4–8 written (Lemma W, Lemma F incl. new Im β bound, RF, Theorem M induction, m = 2). Numerics episode: a hill-climb
  reported ratio 7.2 for a 2-term sum; traced to an unconverged Newton point returned by my zero finder (|h| ≈ 4.9 at the
  "zero"); with explicit zeros of 2-term sums (3000 cases) the max ratio is 0.151. Finder fixed (contour moment
  (1/2πi)∮ z h'/h + Newton + residual check, else subdivide). Rerun: 694 certified sums (n ≤ 6, σ ≤ 30, four families incl.
  polynomial-like and two-clump): max ratio 0.154. Hill-climb rerunning. Next: hostile self-check of every step (§10).
- 05:15 Hostile self-pass of §§4–8 done (no gap found); §§9–10 (issues, verdicts) written. More evidence for Lemma F: hill-climb
  (σ ≤ ~25, n ≤ 5, ~5 min) max ratio 0.158; two-term sums with exact zeros, σ ∈ {10,…,2000}, log|c_2/c_1| ∈ [−40,40]
  (`check_K0_twoterm.py`): max ratio 0.193 — there |β + R'/R| ≈ σ/2 (Im β ≈ midpoint frequency), so 3.81σ is generous.
- 05:16 Final re-read; DONE. Code: `code_blindB1/{check_constants,check_lemmaW,check_K0,check_K0_twoterm,climb_K0}.py`
  (outputs not stored; numbers quoted above). Time used ≈ 35 min of the 2.5 h box.

## 3. Conventions and inputs (normalizations matter for the constants)
- H f(s) = (1/π) p.v.∫ f(t)/(s−t) dt; for a finite positive measure μ, Hμ(s) = lim_{ε→0} (1/π)∫_{|s−t|>ε} dμ(t)/(s−t).
  **(Kol)**: |{s : |Hμ(s)| > λ}| ≤ C_H ‖μ‖/λ. (With this normalization the best L¹ constant is Davis' (π²/8)/G ≈ 1.347; only
  the existence of C_H is used.)
- Poisson / conjugate Poisson kernels: P_y(s) = y/(π(s²+y²)), Q_y(s) = s/(π(s²+y²)) (y > 0); ∫P_y = 1, H(P_y) = Q_y pointwise
  (Fourier: P̂_y = e^{−y|ξ|}, Q̂_y = −i sgn ξ · e^{−y|ξ|}), and H(δ_a)(s) = 1/(π(s−a)) for s ≠ a.
- **(NT)**, **(Ing)**, **C1** exactly as in the task. Note C_I ≥ 1 (take one term in (Ing)), hence Γ_k = 2√(kC_I)(2A_N)^{k−1} ≥ 2
  and ε_0 = 1/(2Γ_k) ≤ 1/4. Also Γ_k is nondecreasing in k (A_N ≥ 1).
- From `paper/turan-constant` (verified paper), used with exact hypotheses: Langer (a),(b) (Lemma `lem:langer`), Hadamard
  factorization (eq. `hadamard`), the grouping (eq. `factor`), Lemma `lem:far`, the log-derivative bound (eq. `logder`) and the
  argument for |Re β| (subsection "The exponential factor"). These are proved there for p with exactly n' ≥ 2 active frequencies
  0 = λ_1 < … < λ_{n'} = Λ, all c_k ≠ 0, with I = [−L/2, L/2], W = L/(2θ). I use L = 1, θ = 1/2, i.e. **W = 1**.

## 4. Lemma W — proof  [VALID; C_Z = 2π(1+C_H); at most N intervals]
Let Q ≢ 0 have degree N, K > 0, Z = {s ∈ R : |Q'(s)| ≥ K|Q(s)|}. If N = 0 then Q' ≡ 0 ≠ K|Q|, so Z = ∅. Let N ≥ 1 and let
ζ_j = a_j + i b_j (1 ≤ j ≤ N) be the zeros with multiplicity.

*Measure.* Z \ {real zeros} = {s : |Q'(s)/Q(s)| ≥ K}, and the real zeros are finitely many. For s not a zero,
Q'/Q(s) = Σ_j 1/(s−ζ_j) = Σ_j (s−a_j + i b_j)/((s−a_j)² + b_j²). Hence
- Im(Q'/Q)(s) = Σ_{b_j≠0} b_j/((s−a_j)²+b_j²), so |Im(Q'/Q)(s)| ≤ π g(s), g := Σ_{b_j≠0} P_{|b_j|}(s−a_j) ≥ 0, ∫_R g ≤ N.
  Chebyshev: |{|Im(Q'/Q)| ≥ K/2}| ≤ (2π/K)∫g ≤ 2πN/K.
- Re(Q'/Q)(s) = π[Σ_{b_j≠0} Q_{|b_j|}(s−a_j) + Σ_{b_j=0} 1/(π(s−a_j))] = π Hμ(s), where
  μ := Σ_{b_j≠0} P_{|b_j|}(·−a_j) dx + Σ_{b_j=0} δ_{a_j}, a finite positive measure with ‖μ‖ = N (the principal value exists at
  every s that is not a real zero: the a.c. part is smooth and O(t^{−2}), the atoms are away from s).
  (Kol): |{|Re(Q'/Q)| ≥ K/2}| ≤ |{|Hμ| > λ}| for every λ < K/(2π), hence ≤ 2πC_H N/K.
Since |w| ≤ |Re w| + |Im w|, |Q'/Q| ≥ K forces |Re| ≥ K/2 or |Im| ≥ K/2. Therefore **|Z| ≤ 2π(1+C_H) N/K**, i.e. C_Z = 2π(1+C_H).

*Intervals.* For real s, p(s) := |Q'(s)|² − K²|Q(s)|² = Q'(s)\bar{Q'}(s) − K² Q(s)\bar Q(s) is a real polynomial of degree exactly
2N with leading coefficient −K²|c_N|² < 0 (deg |Q'|² = 2N−2), and Z = {p ≥ 0} (also at real zeros of Q, where p = |Q'|² ≥ 0).
So Z is compact and is a finite union of closed intervals (possibly points), since p changes sign only at its finitely many roots.
If [u,v] is a component, p(u) = p(v) = 0 and p < 0 on punctured one-sided neighbourhoods outside [u,v]; if u < v these are two
distinct roots, if u = v it is a root of even multiplicity ≥ 2 (local maximum with value 0). Endpoints of distinct components
are distinct, so 2·#components ≤ 2N: **Z has at most N components** (≤ N+1 as claimed). ∎

(Evidence: `code_blindB1/check_lemmaW.py`, 4000 random polynomials, N ≤ 8: max |Z|K/N = 2.24; components ≤ N in all cases. A single
real root gives |Z|K/N = 2, so C_Z ≥ 2 is necessary.)

## 5. Factorization and the freezing constant (Lemma F)  [proved below; reproduces K_0 exactly]
**Lemma F.** Let h ∈ E_{n_0} have lowest active frequency 0, spread σ, and n' ≥ 2 active frequencies (n' ≤ n_0). Let
p(z) = h(z + 1/2) (same frequencies, coefficients c_k e^{iλ_k/2} ≠ 0). Let (z_j) be the zeros of p, 𝒩 = {j : |Re z_j| ≤ 1},
ℱ = the rest, N = #𝒩, Q(z) = Π_{j∈𝒩}(z − z_j), R(z) = Π_{j∈ℱ} E_1(z/z_j), so that p = C e^{βz} Q R (paper, eq. `factor`, W = 1).
Then (i) N ≤ n_0 − 1 + σ/π; (ii) every real zero of h in I = [0,1] is a zero of Q(· − 1/2); (iii) for real t ∈ I with h(t) ≠ 0,
  |h'(t)/h(t) − Q_h'(t)/Q_h(t)| = |β + R'/R(t − 1/2)| ≤ 13.584(n_0−1) + 3.802σ ≤ 13.6(n_0−1) + 3.81σ,  where Q_h(t) := Q(t − 1/2).

*Proof.* (i) is paper eq. `N` with W = 1 and n' ≤ n_0. (ii): C e^{βz} R has no zeros in |Re z| ≤ 1 and real t ∈ I has
|t − 1/2| ≤ 1/2. For (iii) put u = n' − 1, v = σ/π, Σ_W = Σ_{j∈ℱ}|Re z_j|^{−2}. Paper Lemma `lem:far` (W = 1): Σ_W ≤ u + 2v; N ≤ u + v.
(a) *R'/R on I.* Paper eq. `logder` with W' = 1/2 < W = 1: for |Re z| ≤ 1/2, |R'/R(z)| ≤ |z|Σ_W/(1 − 1/2); for real z = t − 1/2,
    |z| ≤ 1/2, so |R'/R| ≤ Σ_W ≤ u + 2v.
(b) *Re β.* Paper ("The exponential factor"): 2y|Re β| ≤ π(u + N) + Σ_W y² for all y > 0, hence |Re β| ≤ (π(u+N)Σ_W)^{1/2}
    ≤ (π(2u+v)(u+2v))^{1/2} ≤ (3√π/2)(u+v) (AM–GM). [Checked: vertical segment through x_* ∈ (−η,η) avoiding zeros;
    Δarg e^{βz} = 2y Re β; |ΔargQ| ≤ πN (each factor turns by < π along a segment); |ΔargR| ≤ Σ_W(2ηy+y²)/(1−η);
    |Δarg p| ≤ πu by Langer (b); let η → 0. β does not depend on η.]
(c) *Im β (new; not in the paper).* Fix η ∈ (0,1). The zeros of p in the compact set {|Re z| ≤ η, |Im z| ≤ 1} are finitely many,
    so for all but finitely many y_0 ∈ (−1,1) the horizontal segment σ_{y_0} = {x + iy_0 : |x| ≤ η} contains no zero. Along it,
    with continuous branches, Δarg p = 2η Im β + ΔargQ + ΔargR (arg e^{β(x+iy_0)} = x Im β + y_0 Re β), and
    |ΔargQ| ≤ πN, |ΔargR| ≤ ∫_{−η}^{η}|R'/R(x+iy_0)|dx ≤ Σ_W(1−η)^{−1}∫_{−η}^{η}(|x| + |y_0|)dx = Σ_W(η² + 2η|y_0|)/(1−η).
    *Claim:* |Δarg p| ≤ π(2u) + 2ησ along σ_{y_0}. Let ξ = p(−η+iy_0)/|p(−η+iy_0)| and U(x) = Im(ξ̄ p(x+iy_0))
    = (1/2i)[ξ̄ Σ_k d_k e^{iλ_k x} − ξ Σ_k \bar d_k e^{−iλ_k x}], d_k = c_k e^{iλ_k/2} e^{−λ_k y_0}. As an entire function of x, U is an
    exponential sum with frequencies ⊂ {±λ_k}: at most 2n' − 1 distinct ones (λ_1 = 0), spread ≤ 2σ. If U ≡ 0, p(σ_{y_0}) ⊂ ξR∖{0},
    a union of two rays, so arg is constant. Otherwise U has m_U active terms; if m_U = 1 it has no zeros; if m_U ≥ 2 Langer (a)
    (closed strip |Re z| ≤ η) gives at most (m_U − 1) + 2ση/π ≤ 2u + 2ση/π zeros in [−η, η] (with multiplicity). These zeros,
    one of which is −η, cut [−η, η] into at most that many closed subintervals; on each, U has constant sign, so p stays in a closed
    half-plane bounded by ξR and avoids 0, and arg varies by ≤ π. Hence |Δarg p| ≤ π(2u) + 2ση.  ✓
    Letting y_0 → 0 along admissible values (β is independent of y_0):
      2η|Im β| ≤ 2πu + 2ησ + πN + Σ_W η²/(1−η),  i.e.  |Im β| ≤ σ + π(2u + N)/(2η) + Σ_W η/(2(1−η)).
    With η = 1/2: |Im β| ≤ σ + π(3u + v) + (u + 2v)/2 = (3π + 1/2)u + (2 + 1/π)σ = 9.9248u + 2.3183σ.
(d) Sum: |β + R'/R| ≤ |Re β| + |Im β| + Σ_W ≤ (3√π/2 + 3π + 3/2)u + ((3√π/2)/π + 2 + 3/π)σ = 13.5835u + 3.8012σ
    (`code_blindB1/check_constants.py`, 30 digits). With u ≤ n_0 − 1 this is (iii). ∎

*Remark.* The stated K_0 = 13.6(n_g−1) + 3.81σ_g is exactly this bound rounded up, so I believe the written proof follows the
same route (Re β from the paper, Im β by an argument count on a horizontal segment of half-length 1/2, R'/R with W' = 1/2).
The hypothesis "lowest active frequency 0" is used in (c): otherwise U has 2n' frequencies and spread 2 max|λ_k|, and Im β
shifts by the lowest frequency.
(Evidence: `code_blindB1/check_K0.py` computes sup_I|h'/h − Q_h'/Q_h| directly from the zeros in the strip, which equals
sup_I|β + R'/R|; see §2 for the ratios observed.)

## 6. Lemma RF — proof  [VALID, with the constants exactly as stated (my measure bound is slightly smaller)]
Setting as in the task; S = I∖E, m_S = sup_S|P|, ℓ := 4π/γ ≤ 1 (γ ≥ 4π), K := ε_0γ/(8π) = ε_0/(2ℓ). By hypothesis
K_0 ≤ ε_0γ/(8π) = K. Drop indices with h_g ≡ 0 (they contribute nothing; the hypothesis "lowest active frequency 0" presupposes
h_g ≠ 0). For g with n'_g ≥ 2 active frequencies apply Lemma F to h_g; get Q_g := Q_{h_g} (degree N_g ≤ n_g − 1 + σ_g/π) and
Z_g := {s ∈ R : |Q_g'(s)| ≥ K|Q_g(s)|}. For g with n'_g = 1, h_g is a nonzero constant: put N_g = 0, Z_g = ∅. By Lemma W,
|Z_g| ≤ C_Z N_g/K and Z_g has ≤ N_g components. Note Σ_g N_g ≤ n − k + π^{−1}Σ_g σ_g.

**Step 1 (windows).** For τ ∈ [0, ℓ) let 𝒥_τ = {J_i = [τ + iℓ, τ + (i+1)ℓ) : i ∈ Z, J_i ⊂ [0,1]}. These are disjoint and cover
[0,1] except [0,τ) and [τ + Mℓ, 1] (M = #𝒥_τ), each of length < ℓ. Call J ∈ 𝒥_τ *good* if |J ∩ E| ≤ ℓ/2 and J ∩ Z_g = ∅ for all g;
G := ∪{good J}. Bad windows: (α) |J ∩ E| > ℓ/2 — total length < 2Σ_J|J ∩ E| ≤ 2x; (β) J meets a component c = [a_c, b_c] of some
Z_g. The number of windows of the full grid τ + ℓZ meeting c equals 1 + #((τ + ℓZ) ∩ (a_c, b_c]), whose average over τ ∈ [0, ℓ)
is 1 + |c|/ℓ. The total count Σ_c #{J ∈ 𝒥_τ : J ∩ c ≠ ∅} is a step function of τ with average ≤ Σ_c (1 + |c|/ℓ), so we can fix
τ with Σ_c #{…} ≤ Σ_c(1 + |c|/ℓ) ≤ Σ_g (N_g + |Z_g|/ℓ). Hence the windows of type (β) have total length ≤ Σ_g(ℓN_g + |Z_g|).
Altogether, with C_Z/K = 2π(1+C_H)·8π/(ε_0γ) = ℓ·4π(1+C_H)/ε_0 =: ℓA:
  |I ∖ G| < 2ℓ + 2x + ℓ(A + 1)Σ_g N_g ≤ 2x + ℓ[(A+1)(n − k + π^{−1}Σσ_g) + 2]
          ≤ 2x + (4π/γ)[(A+1)(n + π^{−1}Σσ_g) + k + 1]       (as (A+2)k ≥ 1).
(Without shift-averaging one gets ≤ 2 windows per component, i.e. the coefficient (A+2) on n − k + π^{−1}Σσ_g; still fine for
Theorem M, but the stated bound needs the averaging or an equivalent count.)

**Step 2 (freezing on a good window).** Let J be good and t_0 its left endpoint. For g with n'_g ≥ 2 and t ∈ J: t ∉ Z_g, so
Q_g(t) ≠ 0 and |Q_g'/Q_g(t)| < K; by Lemma F(ii) h_g(t) ≠ 0, and by Lemma F(iii) |h_g'/h_g(t)| < K + K_0 ≤ 2K = ε_0/ℓ.
(For n'_g = 1 the log-derivative is 0.) Since [t_0, t] ⊂ J and |t − t_0| < ℓ,
  h_g(t) = h_g(t_0) exp(∫_{t_0}^t h_g'/h_g),   |h_g(t) − h_g(t_0)| ≤ δ|h_g(t_0)|,  |h_g(t)| ≤ (1+δ)|h_g(t_0)|,  δ := e^{ε_0} − 1.
Put a_g := h_g(t_0) and F(t) := Σ_g a_g e^{iω_g t}. Then |P(t) − F(t)| ≤ δΣ_g|a_g| on J.

**Step 3 (coefficients).** F is a k-term exponential sum; |J ∩ S| ≥ ℓ/2 > 0. (NT) on J (sup over the half-open J equals the sup
over its closure) with the measurable set J ∩ S: sup_J|F| ≤ (2A_N)^{k−1} sup_{J∩S}|F| ≤ (2A_N)^{k−1}(m_S + δΣ|a_g|).
(Ing) (gaps ≥ γ, |J| = 4π/γ): Σ|a_g|² ≤ C_I|J|^{−1}∫_J|F|² ≤ C_I sup_J|F|². Cauchy–Schwarz: Σ|a_g| ≤ √k (Σ|a_g|²)^{1/2}. So
  Σ|a_g| ≤ √(kC_I)(2A_N)^{k−1}(m_S + δΣ|a_g|) = (Γ_k/2)(m_S + δΣ|a_g|).
Since δΓ_k/2 = (e^{ε_0} − 1)/(4ε_0) ≤ (e^{1/4} − 1) = 0.2841 (ε_0 ≤ 1/4, (e^x−1)/x increasing):
Σ|a_g| ≤ (Γ_k/2) m_S/(1 − 0.2841), and for t ∈ J: Σ_g|q_g(t)| = Σ_g|h_g(t)| ≤ (1+δ)Σ|a_g| ≤ 1.2841·Γ_k m_S/(2·0.7159)
= 0.8967 Γ_k m_S ≤ Γ_k m_S. ∎

Remarks on RF. (1) Only Σ_g N_g enters the measure bound, so the term "k + 1" in the statement is not needed beyond the 2ℓ for the
two end pieces. (2) The hypothesis γ ≥ 8πK_0/ε_0 is used exactly once (K_0 ≤ K); γ ≥ 4π only guarantees ℓ ≤ 1 (if ℓ > 1/2 the
bound is ≥ 2ℓ > 1 and trivial). (3) Nothing about the band structure of q_g beyond Lemma F is used; the gaps enter only through
(Ing).

## 7. Theorem M — proof by induction on m  [VALID, given C1, (NT), (Ing), (Kol) and the paper's Theorem A machinery]
Fix κ ∈ (0,1]. Absolute constants: Γ_k, ε_0(k) = 1/(2Γ_k), A_k := 4π(1+C_H)/ε_0(k) = 8π(1+C_H)Γ_k, all nondecreasing in k
(ε_0 nonincreasing). For a given m write Γ* = Γ_m, ε* = ε_0(m), A* = A_m. Throughout, m_S := sup_{I∖E}|P|; if P ≡ 0 or n = 1
(|P| constant) there is nothing to prove, and |E| = 0 is trivial (I∖E is dense and P continuous).

**Base m = 1.** |P| = |p_1|, p_1 ∈ E_n, spread Λ ≤ κ(n−1), so Λ|E|/(n−1) ≤ κ|E|. With x_1 = 1/8, C_1 = 1,
B_1(x) := 7.2 max{√x, (κx)^{1/3}}: for |E| ≤ x ≤ 1/8, u(|E|) = max{√|E|, (Λ|E|/(n−1))^{1/3}} ≤ max{√x,(κx)^{1/3}} ≤ x^{1/3} ≤ 1/2,
and C1 (applied with its x := |E|) gives sup_I|P| ≤ e^{7.2u(n−1)} m_S ≤ e^{B_1(x)n} m_S. B_1(0+) = 0.

**Inductive step m ≥ 2.** Assume (x_{m'}, C_{m'}, B_{m'}) exist for all m' < m; put C' = max_{m'<m} C_{m'},
B'(y) = max_{m'<m} B_{m'}(y) (defined for 0 < y ≤ x' := min_{m'<m} x_{m'}; B'(0+) = 0).

*Bands and gaps.* B_c := ω_c + [0, κ(n_c−1)] contains all frequencies of e^{iω_c t}p_c. U := ∪_c B_c is a union of r ≤ m disjoint
closed intervals U_1 < … < U_r with gaps d_1, …, d_{r−1} > 0 (at most m−1 numbers).

*Scales.* For x ∈ (0,1) let s_i := x^{−i/(2m)} (i = 0, …, m; s_0 = 1) and T_i := n s_i. The m half-open windows [T_i, T_{i+1}),
0 ≤ i ≤ m−1, are disjoint and there are ≤ m−1 gaps, so some i* has **no d_j ∈ [T_{i*}, T_{i*+1})**. Merge consecutive components of U
across every gap d_j < T_{i*}; this gives groups 1, …, k (in increasing order), group j consisting of m_j clusters with n_j terms.
Every unmerged gap satisfies d_j ≥ T_{i*}, hence d_j ≥ T_{i*+1}. The hull H_j of group j (smallest interval containing its bands)
has length ≤ Σ_{c∈j}|B_c| + (#gaps merged inside j)·T_{i*}, so Σ_j |H_j| ≤ κ(n − m) + (m−1)T_{i*}, and dist(H_j, H_{j+1}) ≥ T_{i*+1}.

*Smallness conditions defining x_m.* Let u_a(x) := max{√x, (κx + 2(m−1)x^{(m+1)/(2m)})^{1/3}} and
x̃(x) := 2x + 4π[(A*+1)(1 + m/π) + m + 1] x^{1/(2m)}; both increase to 0 as x ↓ 0. Choose x_m ∈ (0, 1/8] so that for x ≤ x_m:
 (X1) x ≤ x' and x̃(x) ≤ x';  (X2) x^{−1/(2m)} ≥ max{4π, (8π/ε*)(13.6 + 3.81κ + 3.81(m−1))};  (X3) u_a(x) ≤ 1/2.
Define C_m := m Γ* C' and B_m(x) := max{7.2 u_a(x), B'(x̃(x)), B'(x)} on (0, x_m]; then B_m > 0 and B_m(0+) = 0. Fix |E| ≤ x ≤ x_m.

*Case (a): k = 1.* All active frequencies of P lie in H_1, so for n ≥ 2, Λ(P) ≤ κ(n−1) + (m−1)T_{i*} ≤ κ(n−1) + (m−1)n s_{m−1},
Λ(P)/(n−1) ≤ κ + 2(m−1)x^{−(m−1)/(2m)}, and Λ(P)x/(n−1) ≤ κx + 2(m−1)x^{(m+1)/(2m)}. Hence u(|E|) ≤ u_a(x) ≤ 1/2 by (X3), and
C1 gives sup_I|P| ≤ e^{7.2u_a(x)(n−1)} m_S ≤ C_m e^{B_m(x)n} m_S.

*Case (b): k ≥ 2.* Then each group has m_j ≤ m−1 clusters. Let q_j := Σ_{c∈j} e^{iω_c t}p_c ∈ E_{n_j}; discard the q_j ≡ 0 and let k'
be the number left. k' = 0: P ≡ 0. k' = 1: P = q_j has ≤ m−1 clusters and n_j ≤ n terms; the induction hypothesis with E and
x ≤ x' (X1) gives sup_I|P| ≤ C' e^{B'(x)n} m_S ≤ C_m e^{B_m(x)n} m_S. k' ≥ 2: let ω_j be the lowest active frequency of q_j,
h_j := e^{−iω_j t}q_j (lowest active frequency 0), σ_j := Λ(q_j) ≤ |H_j|. Then ω_{j+1} − ω_j ≥ dist(H_j, H_{j+1}) ≥ T_{i*+1} =: γ.
RF hypotheses: K_0 = max_j{13.6(n_j−1) + 3.81σ_j} ≤ n[13.6 + 3.81κ + 3.81(m−1)s_{i*}], and since s_{i*+1} = s_1 s_{i*}, s_{i*} ≥ 1,
(X2) gives γ = n s_1 s_{i*} ≥ (8π/ε*)n[(13.6 + 3.81κ) + 3.81(m−1)s_{i*}] ≥ 8πK_0/ε_0(k'), and γ ≥ s_1 ≥ 4π. RF (with E, k' ≤ m)
yields G ⊂ I with Σ_j|q_j| ≤ Γ_{k'} m_S ≤ Γ* m_S on G and, using 4π/γ = 4π/(n s_{i*+1}), s_{i*+1} ≥ s_1 = x^{−1/(2m)},
π^{−1}Σσ_j ≤ π^{−1}(κn + (m−1)n s_{i*}), s_{i*}/s_{i*+1} = x^{1/(2m)}, κ ≤ 1:
  |I∖G| ≤ 2x + (4π/γ)[(A*+1)(n + π^{−1}Σσ_j) + k' + 1]
        ≤ 2x + 4π(A*+1)[(1 + 1/π) + (m−1)/π] x^{1/(2m)} + 4π(m+1) x^{1/(2m)} = x̃(x) ≤ x'.
Each q_j is a sum of m_j ≤ m−1 clusters of the required form, so the induction hypothesis with exceptional set I∖G and measure
bound x̃(x) gives sup_I|q_j| ≤ C' e^{B'(x̃(x)) n_j} sup_G|q_j| ≤ C' e^{B'(x̃(x)) n} Γ* m_S. Summing over k' ≤ m groups:
sup_I|P| ≤ m Γ* C' e^{B'(x̃(x)) n} m_S ≤ C_m e^{B_m(x) n} m_S. ∎

*Comments.* (1) The constants depend only on m, κ and the absolute constants A_N, C_I, C_H (and 7.2 from C1). (2) Each level replaces x by
x̃(x) ≍ x^{1/(2m)} inside B', and B_1(y) ≍ y^{1/3}, so B_m(x) = O_{m,κ}(x^{1/(3·2^{m−1}·m!)}) (B_2 ≍ x^{1/12}, B_3 ≍ x^{1/144}):
B_m(x) → 0 but very slowly; x_m is astronomically small (x_2 ≲ 10^{−25} with A_N = 316). (3) No monotonicity of B_{m'} is needed: the induction hypothesis
is applied with the explicit measure bound x̃(x) ≤ x_{m'}. (4) Overlapping or nested bands are harmless: they lie in one component
of U. (5) The only place where the scale window matters is (X2): the inner spread σ_j ≤ κn_j + (m−1)T_{i*} must be ≪ γ = T_{i*+1}
by the factor 8π·3.81(m−1)/ε*; the measure loss uses the same ratio.

## 8. Sanity check m = 2  [VALID]
Two clusters, scales T_0 = n, T_1 = n x^{−1/4}, T_2 = n x^{−1/2}. If the bands overlap (r = 1): no gap, one group with spread
≤ κ(n−2), C1 directly: B ≤ 7.2 max{√x, (κx)^{1/3}}. If r = 2 with gap d:
- d ∈ [n, n x^{−1/4}): i* = 1, d < T_1 is merged; spread ≤ κ(n−2) + d < κn + n x^{−1/4}; C1 with u ≤ (κx + 2x^{3/4})^{1/3}.
- d < n: i* = 0, merged; spread ≤ κn + n; u ≤ ((κ+2)x)^{1/3}.
- d ≥ n x^{−1/4}: i* = 0, two groups = the two clusters, σ_c ≤ κ(n_c−1) (no merged gap), γ = n x^{−1/4} ≥ (8π/ε_0(2))·17.41 n
  needs x ≤ (ε_0(2)/(8π·17.41))⁴; RF: |I∖G| ≤ 2x + 4π[(A_2+1)(1 + κ/π) + 3] x^{1/4} =: x̃; then C1 on each cluster with exceptional
  set I∖G: sup_I|p_c| ≤ e^{7.2 x̃^{1/3} n_c} Γ_2 m_S, so sup_I|P| ≤ 2Γ_2 e^{7.2 x̃^{1/3} n} m_S: B_2(x) ≍ x^{1/12}, C_2 = 2Γ_2.
All three regimes are covered, the RF gap hypothesis holds exactly when the gap is outside the merged range, and the induction
step specializes correctly. Numerically (orientation only; A_N = 316, C_I = 8π/15 from Ingham's cosine weight, C_H ≈ 1.347):
Γ_2 ≈ 2.3·10³, ε_0(2) ≈ 2.2·10^{−4}, A_2 ≈ 1.4·10⁵, x_2 ≈ 10^{−25}, B_2(x) ≈ 10³ x^{1/12}.

## 9. Issues found / points a referee should check in the written proof (I could not compare: reading it is not permitted)
- (I1) *Normalization of C_H.* C_Z = 2π(1+C_H) holds for H = (1/π)p.v.∫ f(t)/(s−t)dt. With H̃ = p.v.∫ (no 1/π) and constant
  C̃_H = πC_H, the same proof gives C_Z = 2(π + C̃_H), and RF's coefficient would read 4(π + C̃_H)/ε_0. Harmless, but the written
  proof should state the convention. The interval count is ≤ N (the statement's N+1 is weaker).
- (I2) *Im β.* Freezing h_g to a constant on windows of length 4π/γ needs a bound on the full log-derivative, including Im β.
  The paper (Theorem A) bounds only Re β. A bound on Im β is NOT in the paper; I proved |Im β| ≤ σ + π(2(n'−1)+N)/(2η) +
  Σ_W η/(2(1−η)) (Lemma F(c), horizontal-segment argument count via Langer (a) applied to Im(ξ̄p)), which uses "lowest active
  frequency 0". The stated K_0 = 13.6(n−1) + 3.81σ is exactly Re β + Im β (η = 1/2) + Σ_W rounded up, so the written proof very
  likely contains this step; a referee should confirm that it is actually proved there (not only quoted from the paper).
- (I3) *Window count.* Each Lemma-W interval can meet 2 windows of a fixed grid. A fixed grid gives |I∖G| ≤ 2x + ℓ[(A+2)ΣN_g + 2];
  to get the stated (A+1)(n + π^{−1}Σσ_g) + k + 1 one needs, e.g., shift-averaging of the grid (§6 Step 1) or a cruder use of
  N_g + 1 ≤ n_g + σ_g/π. Either version suffices for Theorem M.
- (I4) *Theorem M.* The induction closes with explicit (astronomical) constants; B_m(x) = O(x^{1/(3·2^{m−1}m!)}). Points to check
  in the written proof: (i) gaps are defined between components of the union of the *allowed* bands (overlaps handled);
  (ii) the empty scale window must exist: m windows vs ≤ m−1 gaps; (iii) inner spreads include the merged gaps (≤ (m−1)T_{i*}),
  which is why RF's gap hypothesis needs T_{i*+1}/T_{i*} ≳ 8π·3.81(m−1)/ε_0; (iv) zero groups must be discarded before RF; with
  a single surviving group the induction hypothesis applies directly; (v) the induction hypothesis is applied with the explicit
  measure bound x̃(x) ≤ x_{m'} (no monotonicity of B_{m'} needed).
- (I5) *Dependencies.* C1 (taken as established, per the task), (NT), (Ing), (Kol), and from `paper/turan-constant`: Langer (a),(b),
  Hadamard grouping, Lemma `lem:far`, eq. `logder`, the |Re β| argument — all re-checked line by line for W = 1.
- Numerics (evidence only): Lemma W and the freezing bound of Lemma F are far from tight on all tested examples (ratios ≤ 0.16 of
  the bound for Lemma F, ≤ 2.24/14.75 for Lemma W).

## 10. Verdicts (level 2; independent reconstruction; comparison with `constructor_A.md` not performed — not permitted)
- (1) **Lemma W: VALID** — C_Z = 2π(1+C_H) (H normalized with 1/π); at most N closed intervals.
- (2) **Lemma RF: VALID** — with exactly the stated constants (Γ_k, ε_0, K_0 = 13.6(n_g−1)+3.81σ_g, measure bound); my proof gives
  the slightly smaller |I∖G| ≤ 2x + (4π/γ)[(4π(1+C_H)/ε_0 + 1)(n − k + π^{−1}Σσ_g) + 2]. Key extra ingredient: the Im β bound (I2).
- (3) **Theorem M: VALID** — induction on m from C1 and RF, scales T_i = n x^{−i/(2m)}, empty scale window, groups, RF + induction
  hypothesis on G; x_m, C_m = mΓ_m max_{m'<m}C_{m'}, B_m explicit, B_m(0+) = 0.
- (4) **m = 2: VALID** — all gap regimes covered; B_2(x) ≍ x^{1/12}, C_2 = 2Γ_2, x_2 ≈ 10^{−25}.
