# exp-sum-zeros — blind reconstruction B (level 1)

**Role.** Blind reconstructor, **level 1**. Read: `targets/ROLES.md`, `NOTE.md` §§1–3 only, and the task statement of B1–B3.
**Not read:** `constructor_A.md`, `code_A/`, `NOTE.md` §§4–7, `AUDIT.md`, any other `audit*`/`blind*` file.
External source checked: E. Meckes, M. Meckes, *Spectral measures of powers of random matrices*, Electron. Commun. Probab. 18
(2013), arXiv:1210.2681, Appendix (Theorem 15, Lemma 16, Corollary 17). Code: `code_blindB/` (four small scripts).
I was instructed not to read the written proof, so the protocol's "compare with the written proof" step is left to the
coordinator. The verdicts below are on the **claims**, each backed by an independent complete proof written out here.

## Summary of verdicts (level 1)

| claim | verdict | constant obtained here |
|---|---|---|
| B1 | **VALID** | strong form for RMS spread s(x) ≤ **0.3358**; at s = 0.26 the proof gives \|G − 1\| ≤ 0.448 < 1. Disc form: radius 0.3358. |
| B2 | **VALID** | n ≥ 120, zero-free punctured disc of radius **n/40** with relative error ≤ 0.002 (the proof needs < 1). The same bounds certify radius **0.15 n** for n ≥ 120, and radius n/40 for every n ≥ 10. |
| B3 | **VALID** | N_p(D(ā,R)) ≤ (n−1) + eR + **0.0904** (the claim's 0.28 is weaker). |

Key mechanisms. B1 and B3 use the Harish-Chandra–Itzykson–Zuber (HCIZ) integral, which turns "n points are common zeros" into
the vanishing of G = E_U exp(i tr(X U Λ U*)). G − 1 is then controlled by a Taylor remainder, the exact second moment
(from Weingarten second moments), and the log-Sobolev and Poincaré inequalities on **SU(n)** (constant 2/n). SU(n) suffices because
the integrand is invariant under U ↦ ωU, |ω| = 1. B2 uses a Laplace-inversion contour integral, the exact saddle point u₀, and the
vertical Bromwich line through u₀. On that line the integral becomes K = ∫_ℝ ∏_k e^{iyd_k}/(1+iyd_k) dy, which is compared with
the explicitly known unperturbed value 2πn^{n−1}e^{−n}/(n−1)!. B3 divides out the n−1 prescribed zeros, identifies the
quotient with κ·G((a, z)), and applies Jensen's formula with radius eR.

---

## 0. Conventions and elementary reductions

𝓔_n = {p(z) = Σ_{k=1}^n c_k e^{iλ_k z} ≢ 0 : c_k, λ_k ∈ ℂ, |λ_k| ≤ 1}; N_p(D) = number of zeros in the open disc D, with
multiplicity; D(z₀, r) = {|z − z₀| < r}. For a multiset x = (x_1, …, x_n): x̄ = (1/n)Σx_j,
s(x) = ((1/n)Σ|x_j − x̄|²)^{1/2}. "p vanishes on the multiset x" means p vanishes at each value with at least its multiplicity.

**(R1) Distinct frequencies.** Every p ∈ 𝓔_n can be written p = Σ_{k=1}^m c_k e^{iμ_k z} with distinct μ_k (|μ_k| ≤ 1),
m ≤ n, and (c_k) ≠ 0. Adding n − m further distinct frequencies in the closed unit disc with coefficient 0, we may write
p = Σ_{k=1}^n c_k e^{iλ_k z} with **distinct** λ_k, |λ_k| ≤ 1, and c ≠ 0. Since the e^{iλ_k z} are then linearly independent,
c ≠ 0 ⟺ p ≢ 0.

**(R2) Invariances.** Translation z ↦ z + z₀ changes only the c_k. Rotation z ↦ e^{iθ}z maps λ ↦ e^{iθ}λ. Multiplication by
e^{iμz} shifts the spectrum and keeps the zeros.

---

## 1. The HCIZ criterion and the estimate for G (used in B1 and B3)

**Lemma 1.1 (HCIZ with complex parameters).** For a, b ∈ ℂⁿ let I(a, b) := ∫_{U(n)} exp(Σ_{j,k} a_j |U_{jk}|² b_k) dU (Haar
probability measure). Then, with Δ(a) := ∏_{j<k}(a_k − a_j) and c_n := ∏_{p=1}^{n−1} p!,

  det[e^{a_j b_k}]_{j,k=1}^n = c_n^{−1} Δ(a) Δ(b) I(a, b)  for all a, b ∈ ℂⁿ.

*Source and proof.* For Hermitian A = diag(a), B = diag(b) (a, b real) this is the HCIZ formula
∫ exp(tr(A U B U*)) dU = c_n det[e^{a_j b_k}]/(Δ(a)Δ(b)) (Harish-Chandra, Amer. J. Math. 79 (1957) 87–120; Itzykson–Zuber,
J. Math. Phys. 21 (1980) 411–421), and tr(AUBU*) = Σ a_j|U_{jk}|²b_k. Both sides of the displayed identity are entire
functions on ℂ^{2n}: I is entire because the integrand is entire and locally uniformly bounded. They agree on ℝ^{2n}, hence
everywhere. (Numerical check of the constant for n = 2, 3, 4: `code_blindB/check_hciz.py`.) ∎

For x ∈ ℂⁿ and λ ∈ ℂⁿ put

  **G(x; λ) := I(ix, λ) = E_U exp(i T),  T = T(U) := Σ_{j,k} x_j |U_{jk}|² λ_k = tr(X U Λ U*)**, X = diag(x), Λ = diag(λ).

Since Σ_j|U_{jk}|² = Σ_k|U_{jk}|² = 1, we have G(x + τ𝟙; λ) = e^{iτΣλ_k} G(x; λ). Vanishing of G is therefore
translation-invariant in x, and T is unchanged when λ is shifted, provided Σx_j = 0.

**Lemma 1.2 (vanishing criterion, confluent case included).** Let λ ∈ ℂⁿ have distinct entries. Let x be a multiset of n
points with distinct values y_1, …, y_q and multiplicities μ_1, …, μ_q. Let M(x) be the n×n matrix with rows
((iλ_k)^r e^{iλ_k y_i})_{k=1..n}, for i = 1..q and r = 0..μ_i − 1, in this order. Then

  det M(x) = c_n^{−1} i^{n(n−1)/2} Δ(λ) ∏_i sf(μ_i − 1) ∏_{i<i'} (y_{i'} − y_i)^{μ_i μ_{i'}} · G(x; λ),  sf(m) := ∏_{r=0}^m r!.

In particular, a p with spectrum λ (and c ≠ 0) vanishing on x exists ⟺ det M(x) = 0 ⟺ **G(x; λ) = 0**.

*Proof.* For ε ≠ 0 small let x^ε have entries y_i + rε (r = 0..μ_i − 1, block i), which are distinct. Within block i, apply
the unipotent row operations row_r ← Σ_{q≤r}(−1)^{r−q}binom(r,q) row_q. These do not change the determinant and turn the rows
into forward differences Δ_ε^r f_k(y_i) = ε^r f_k^{(r)}(y_i) + O(ε^{r+1}), where f_k(y) = e^{iλ_k y}. Hence
det[e^{iλ_k x^ε_j}] = ε^{N}(det M(x) + o(1)) with N = Σ_i μ_i(μ_i − 1)/2. Similarly
Δ(x^ε) = ε^N ∏_i sf(μ_i − 1)(∏_{i<i'}(y_{i'} − y_i)^{μ_iμ_{i'}} + o(1)), because pairs inside block i contribute
(r − q)ε and pairs across blocks tend to y_{i'} − y_i. By Lemma 1.1 with a = ix^ε, b = λ (and Δ(ix^ε) = i^{n(n−1)/2}Δ(x^ε)),
we have det[e^{iλ_k x^ε_j}] = c_n^{−1} i^{n(n−1)/2} Δ(x^ε) Δ(λ) G(x^ε; λ). Divide by ε^N and let ε → 0, using continuity of G.
Finally, (M(x)c)_{(i,r)} = p^{(r)}(y_i). ∎

**Lemma 1.3 (exact second moment; Weingarten order 2).** Let W_{jk} = |U_{jk}|², U Haar on U(n), n ≥ 2. Then
E W_{jk} = 1/n, E W_{jk}² = 2/(n(n+1)), E W_{jk}W_{jm} = E W_{jk}W_{lk} = 1/(n(n+1)) (k ≠ m, j ≠ l), and
E W_{jk}W_{lm} = 1/(n²−1) (j ≠ l, k ≠ m). Consequently, if Σx_j = 0, then

  E T = 0, E|T|² = (Σ_j|x_j|²)(Σ_k|λ_k − λ̄|²)/(n² − 1) = κ_n s(x)² s_λ²,  κ_n := n²/(n²−1) ≤ 4/3,

with s_λ² := (1/n)Σ|λ_k − λ̄|² = (1/n)Σ|λ_k|² − |λ̄|² ≤ 1 when |λ_k| ≤ 1.

*Proof.* Each row and each column of U is uniform on the unit sphere of ℂⁿ, so (|u_1|², …, |u_n|²) is uniform on the simplex
(Dirichlet(1, …, 1)). This gives the first three moments. From Σ_k W_{1k} = 1 and permutation invariance,
1/n = E W_{22} = E W_{12}W_{22} + (n−1) E W_{11}W_{22}, which gives E W_{11}W_{22} = 1/(n²−1). Hence
Cov(W_{jk}, W_{lm}) = α δ_{jl}δ_{km} + β(δ_{jl} + δ_{km}) + d with α = 1/(n²−1), β = −1/(n(n²−1)), d = 1/(n²(n²−1)).
(Check: the four cases give (n−1)/(n²(n+1)), −1/(n²(n+1)), −1/(n²(n+1)), 1/(n²(n²−1)).) Now E T = (Σx_j)(Σλ_k)/n = 0,
and E|T|² = Σ x_j x̄_l λ_k λ̄_m Cov(W_{jk}, W_{lm}). With Σx_j = 0 only the α term and the βδ_{jl} term survive:
E|T|² = (Σ|x_j|²)(α Σ|λ_k|² + β|Σλ_k|²) = (Σ|x_j|²)(Σ|λ_k|² − |Σλ_k|²/n)/(n²−1). (Monte Carlo check:
`check_hciz.py`.) ∎

**Lemma 1.4 (concentration on SU(n)).**
(i) If f: U(n) → ℂ satisfies f(ωU) = f(U) for |ω| = 1, then E_{U(n)} f = E_{SU(n)} f. Indeed, if V is Haar on SU(n) and ω is
uniform on the circle and independent of V, then ωV is Haar on U(n) (Meckes–Meckes, Lemma 16 and its proof). T is invariant:
T(ωU) = tr(X(ωU)Λ(ωU)*) = |ω|²tr(XUΛU*) = T(U). Hence so are e^{iT} and |T|².
(ii) SU(n) with the Riemannian metric induced by the Hilbert–Schmidt (HS) inner product Re tr(A*B) has Ric = (n/2)g. For
X ∈ su(n), Ric(X,X) = ¼Σ_i‖[X,E_i]‖² = −¼B(X,X), with Killing form B(X,X) = 2n tr X² and ‖X‖² = −tr X². By the
Bakry–Émery criterion its Haar measure satisfies the log-Sobolev inequality Ent(f²) ≤ 2C E|∇f|² with **C = 2/n**. This is
stated in the proof of Meckes–Meckes Theorem 15, citing Anderson–Guionnet–Zeitouni, *An Introduction to Random Matrices*, §4.4
and App. F. (For comparison, Meckes–Meckes Theorem 15 gives C = 6/N on the full U(N), and their Corollary 17 gives
P[F ≥ EF + t] ≤ e^{−Nt²/(12L²)}; I checked these constants in the appendix of arXiv:1210.2681.)
(iii) Consequences (Herbst argument, Ledoux, *The Concentration of Measure Phenomenon*, Thm 5.3, as in the proof of
Meckes–Meckes Corollary 17; and linearization f = 1 + εg of the log-Sobolev inequality). For smooth F, the local Lipschitz
constant |∇F| in Meckes–Meckes' definition is the Riemannian gradient norm, and |∇F| ≤ L pointwise makes F L-Lipschitz for
the geodesic distance. So for smooth real F on SU(n) with |∇F| ≤ L:
E e^{θ(F − EF)} ≤ e^{Cθ²L²/2} = e^{θ²L²/n} for all θ ∈ ℝ, and Var F ≤ C E|∇F|² = (2/n) E|∇F|².

**Lemma 1.5 (gradient bounds).** Let Σx_j = 0, s = s(x), |λ_k| ≤ 1, and Y := U*XU. At U ∈ SU(n), for a tangent vector
UA (A ∈ su(n)), we have DT_U(UA) = tr(A M) with M := [Λ, Y]. Write M = M_s + M_h (skew-Hermitian and Hermitian parts). Then
Re tr(AM) = tr(AM_s) and Im tr(AM) = tr(A(−iM_h)), since tr(AH) ∈ iℝ and tr(AS) ∈ ℝ for A, S skew-Hermitian and H
Hermitian. So the gradients are minus the orthogonal projections of M_s and −iM_h onto su(n), for ⟨A,B⟩ = −tr(AB).
Hence |∇Re T| ≤ ‖M_s‖_HS, |∇Im T| ≤ ‖M_h‖_HS, and
|∇Re T|² + |∇Im T|² ≤ ‖M‖²_HS = Σ_{j,k}|λ_j − λ_k|²|Y_{jk}|² ≤ 4‖Y‖²_HS = 4‖X‖²_HS = **4ns²**. The same holds for ωT,
|ω| = 1, with Λ replaced by ωΛ. Hence **|∇Re(ωT)| ≤ 2√n s** and |∇|T|²| = |2Re T∇Re T + 2Im T∇Im T| ≤ 2|T|·2√n s.
(Derivation: d/dt T(Ue^{tA})|₀ = tr(XU[A,Λ]U*) = tr(Y[A,Λ]) = tr(A[Λ,Y]).) ∎

**Proposition 1.6.** Let n ≥ 2, Σx_j = 0, s = s(x), and |λ_k| ≤ 1. Then
(a) E e^{θRe(ωT)} ≤ e^{4θ²s²} for θ ∈ ℝ and |ω| = 1. In particular **E e^{−Im T} ≤ e^{4s²}** and E e^{−2Im T} ≤ e^{16s²}.
(b) E|T|⁴ ≤ (E|T|²)² + 32s²E|T|² ≤ (κ_n² + 32κ_n)s⁴.
(c) **|G(x; λ) − 1| ≤ B_n(s) := (s²/2)√(κ_n² + 32κ_n)·√(1 + e^{16s²}) ≤ B(s) := (10/3)s²√(1 + e^{16s²})**, using
√(16/9 + 128/3) = 20/3 for κ_2 = 4/3; B_n decreases in n.

*Proof.* By Lemma 1.4(i), all expectations may be taken over SU(n).
(a) Apply Lemma 1.4(iii) to F = Re(ωT), with L = 2√n s from Lemma 1.5 and EF = 0: E e^{θF} ≤ e^{θ²·4ns²/n}. Use ω = i for
−Im T.
(b) Apply Poincaré to F = |T|²: Var|T|² ≤ (2/n)E|∇|T|²|² ≤ (2/n)·16ns²E|T|². Then use Lemma 1.3.
(c) G − 1 = E[e^{iT} − 1 − iT], since E T = 0. For w ∈ ℂ, e^w − 1 − w = w²∫₀¹(1−u)e^{uw}du, so
|e^{iT} − 1 − iT| ≤ ½|T|²e^{(−Im T)₊}. Cauchy–Schwarz and e^{2(−Im T)₊} ≤ 1 + e^{−2Im T} give
|G − 1| ≤ ½(E|T|⁴)^{1/2}(1 + E e^{−2Im T})^{1/2}. Insert (a) and (b). ∎

---

## 2. B1

**Theorem B1 (strong form).** Let n ≥ 2 and let x be a multiset of n points with s(x) ≤ 0.3358. Then no p ∈ 𝓔_n vanishes on
x. In particular this holds for s(x) ≤ 0.26.

*Proof.* Suppose p ∈ 𝓔_n vanishes on x. By (R1), take distinct λ_k with |λ_k| ≤ 1 and c ≠ 0. Then M(x)c = 0, so
det M(x) = 0, so G(x; λ) = 0 by Lemma 1.2, and also G(x − x̄; λ) = 0. But Proposition 1.6(c) applied to the centred x − x̄
gives |G − 1| ≤ B(s(x)) < 1. Interval arithmetic gives B(0.26) ∈ [0.447806, 0.447807] and B(0.3358) ≤ 0.99978, and B is
increasing. This is a contradiction. ∎

**Corollary B1 (disc form).** For every n ≥ 2, every disc D(z₀, r) with r ≤ 0.3358 (in particular r = 0.26) contains at most
n − 1 zeros of any p ∈ 𝓔_n. Proof: n zeros x_1, …, x_n in D(z₀, r), counted with multiplicity, would satisfy
s(x)² ≤ (1/n)Σ|x_j − z₀|² < r², contradicting Theorem B1. ∎

*Remarks.*
1. Threshold of this method: B(s) < 1 ⟺ s < 0.33582 (bisection with interval arithmetic, `code_blindB/bounds.py`). With the
   U(n) constants of Meckes–Meckes instead of the SU(n) reduction (C = 6/n), the same chain gives only
   ½√(κ² + 96κ)s²√(1+e^{48s²}) < 1, i.e. s < 0.224. **The reduction to SU(n), legitimate because T(ωU) = T(U), is what makes
   0.26 reachable by this argument.**
2. Evidence of slack: an adversarial search (`code_blindB/stress_b1.py`, Nelder–Mead over centred x with s = 0.26 and λ in the
   unit disc, exact determinant formula) finds max |G − 1| ≈ 0.036 for n = 3–6, against the proved 0.448. For n = 2 and
   x = (−h, h), Lemma 1.1 gives G = sin w/w with w = h(λ_2 − λ_1), |w| ≤ 2|h| = 2s. So G vanishes only when |w| ≥ π, and the
   sharp critical spread for n = 2 is π/2. The true B1 constant is presumably much larger than 0.26.
3. The proof is uniform in n. Only |λ_j − λ_k| ≤ 2 and s_λ ≤ 1 were used.

---

## 3. B2

**Theorem B2.** Let n ≥ 120 and let p ∈ 𝓔_n have a zero of order ≥ n − 1 at a. Then p(z) ≠ 0 for 0 < |z − a| < n/40.
The same proof, with other parameters, certifies p(z) ≠ 0 for 0 < |z − a| ≤ 0.15 n when n ≥ 120, and for
0 < |z − a| ≤ n/40 when n ≥ 10.

**Step 1 (structure).** WLOG a = 0. Write p with distinct frequencies μ_1..μ_m and nonzero coefficients, m ≤ n (R1). If
m ≤ n − 1, the conditions p^{(r)}(0) = Σ_k c_k(iμ_k)^r = 0 for r = 0..m−1 form a nonsingular Vandermonde system, which forces
c = 0. Hence m = n: the λ_k are distinct and all c_k ≠ 0. The n − 1 conditions Σ_k c_kλ_k^r = 0 (r ≤ n−2) have rank n − 1,
and are satisfied by w_k := ∏_{l≠k}(λ_k − λ_l)^{−1}: Σ_k w_kλ_k^r = (1/2πi)∮ζ^r∏(ζ−λ_l)^{−1}dζ = 0 for r ≤ n − 2. So c = Cw
with C ≠ 0, and by residues

  p(z) = C (1/2πi) ∮_{|ζ|=2} e^{iζz} ∏_k (ζ − λ_k)^{−1} dζ.

(Equivalently, by Hermite–Genocchi, p(z) = C (iz)^{n−1}∫_{simplex} e^{iz⟨s,λ⟩}ds. So p(z) ∝ z^{n−1} E e^{iz⟨s,λ⟩} with
s ~ Dirichlet(1, …, 1). This representation is not needed below.)

**Step 2 (scaling).** Fix z ≠ 0. Put t := |z|/n, ω := iz/|z|, b_k := ωλ_k (|b_k| ≤ 1). Substitute ζ = v/(tω), so that
iζz = nv, ζ − λ_k = (v − tb_k)/(tω), dζ = dv/(tω). Then p(z) = C(tω)^{n−1}J(t; b) with
J(t; b) := (1/2πi)∮ e^{nv}∏_k(v − tb_k)^{−1}dv over any contour around the tb_k. Substituting v = u + tb̄ (b̄ := mean of b_k)
gives J(t; b) = e^{ntb̄}J₀ with J₀ := (1/2πi)∮e^{nu}∏_k(u − γ_k)^{−1}du and γ_k := t(b_k − b̄). These satisfy

  Σγ_k = 0, |γ_k| ≤ 2t =: r, (1/n)Σ|γ_k|² = t²((1/n)Σ|b_k|² − |b̄|²) ≤ t².

So **p(z) = 0 ⟺ J₀ = 0**.

**Step 3 (exact saddle point).** Let S(u) := (1/n)Σ_k(u − γ_k)^{−1}. From γ/(u(u−γ)) = γ/u² + γ²/(u²(u−γ)) and Σγ_k = 0,
S(u) − 1/u = (1/n)Σ_k γ_k²/(u²(u − γ_k)), so |S(u) − 1/u| ≤ t²/(|u|²(|u| − r)). Fix ρ with r < 1 − ρ and

  (Rouché) t²/((1−ρ)²(1−ρ−r)) < ρ/(1+ρ).

On |u − 1| = ρ we have |(S−1) − (1/u − 1)| < ρ/(1+ρ) ≤ |1 − u|/|u|. Both functions are holomorphic near the closed disc, since
the poles 0, γ_k lie in |u| ≤ r < 1 − ρ. So S − 1 has exactly one zero **u₀ with |u₀ − 1| < ρ**. Put d_k := 1/(u₀ − γ_k),
δ_k := d_k − 1. Then Σ_k d_k = n, Σδ_k = 0, Im Σd_k = 0, and |u₀ − γ_k| ≥ 1 − ρ − r gives

  |δ_k| ≤ (ρ + |γ_k|)/(1−ρ−r) ≤ D₁ := (ρ + r)/(1−ρ−r), (1/n)Σ|δ_k|² ≤ E₂ := ((ρ + t)/(1−ρ−r))² (Minkowski).

**Step 4 (Bromwich line through u₀).** Let c := Re u₀ > r ≥ max Re γ_k and n ≥ 2. Close the segment [c − iR, c + iR] by the
left half-circle of radius R about c. On the half-circle |e^{nu}| ≤ e^{nc} and |u − γ_k| ≥ R − c − r, so its contribution is
≤ πRe^{nc}(R−c−r)^{−n} → 0. Hence J₀ = (1/2π)∫_ℝ e^{n(u₀+iy)}∏_k(u₀ + iy − γ_k)^{−1}dy (absolutely convergent). Since
u₀ + iy − γ_k = (1 + iyd_k)/d_k and e^{iny} = ∏_k e^{iyd_k} (because Σd_k = n),

  **J₀ = (P₀/2π) K, P₀ := e^{nu₀}∏_k d_k ≠ 0, K := ∫_ℝ ∏_k ψ(yd_k) dy, ψ(w) := e^{iw}/(1 + iw).**

(1 + iyd_k = d_k(u₀ − γ_k + iy) ≠ 0 because Re(u₀ − γ_k) > 0.) So **p(z) = 0 ⟺ K = 0**.

**Step 5 (unperturbed reference).** With all γ_k = 0: u₀ = 1, d_k = 1, P₀ = e^n, J₀ = n^{n−1}/(n−1)!. Hence
K_* := ∫_ℝ ψ(y)^n dy = 2πn^{n−1}e^{−n}/(n−1)! = 2πnⁿe^{−n}/n! ≥ √(2π/n)·e^{−1/(12n)}, by Robbins'
n! ≤ √(2πn)(n/e)ⁿe^{1/(12n)}. (Also, ψ(y)ⁿ is the characteristic function of n − Gamma(n,1), so K_* = 2π × its density at 0.)

**Step 6 (comparison).** Fix Y₀ with Y₀(1 + D₁) < 1 and Y₀ > 2ρ. Then |K − K_*| ≤ I_c + I_p + I_u, where:
- I_c := ∫_{|y|≤Y₀}|∏ψ(yd_k) − ψ(y)ⁿ|dy (central part),
- I_p := ∫_{|y|>Y₀}|∏ψ(yd_k)|dy (tail of the perturbed integrand),
- I_u := ∫_{|y|>Y₀}|ψ(y)|ⁿdy (tail of the unperturbed integrand).

(a) *Moduli.* |ψ(y)| = (1+y²)^{−1/2}. Also |e^{iyd_k}| = e^{−y Im d_k} and Σ Im d_k = 0, so
|∏_kψ(yd_k)| = ∏_k|1 + iyd_k|^{−1}.

(b) *Central part.* For |w| < 1 let L(w) := iw − Log(1 + iw) = Σ_{m≥2}(−iw)^m/m, so that ψ = e^L. For |y| ≤ Y₀ all
|yd_k| ≤ Y₀(1 + D₁) < 1, and ∏ψ(yd_k) = ψ(y)ⁿe^{E(y)} with
E(y) = Σ_k[L(yd_k) − L(y)] = Σ_{m≥2}((−iy)^m/m)Σ_k(d_k^m − 1). Since Σδ_k = 0,
Σ_k(d_k^m − 1) = Σ_kΣ_{j=2}^m binom(m,j)δ_k^j. The coefficientwise inequality
Σ_{j≥2}binom(m,j)x^j ≤ binom(m,2)x²(1+x)^{m−2} (x ≥ 0), which follows from binom(m,j)binom(j,2) = binom(m,2)binom(m−2,j−2),
gives |Σ_k(d_k^m − 1)| ≤ binom(m,2)(1+D₁)^{m−2}nE₂. Hence

  |E(y)| ≤ nE₂ Σ_{m≥2}((m−1)/2)|y|^m(1+D₁)^{m−2} = nE₂y²/(2(1 − |y|(1+D₁))²) ≤ nE₂C_Y y²,
  C_Y := 1/(2(1 − Y₀(1+D₁))²).

Use |e^E − 1| ≤ |E|e^{|E|} and (1+y²)^{−n/2} ≤ e^{−nc₀y²} for |y| ≤ Y₀, where c₀ := log(1+Y₀²)/(2Y₀²) (log(1+w)/w is
decreasing). If c₀ > E₂C_Y, then

  I_c ≤ ∫_ℝ nE₂C_Y y² e^{−n(c₀ − E₂C_Y)y²}dy = (√π/2) E₂C_Y (c₀ − E₂C_Y)^{−3/2} n^{−1/2}.

(c) *Tails.* Put ℓ(v) := (1/n)Σ log|v − γ_k|. Then ∏|1 + iyd_k| = exp(n[ℓ(u₀+iy) − ℓ(u₀)]) and
ℓ(v) = log|v| + Re h(v), where h(v) = (1/n)ΣLog(1 − γ_k/v) = −Σ_{m≥2}(1/(mv^m))(1/n)Σγ_k^m. So
|h(v)| ≤ Σ_{m≥2}r^{m−2}t²/(m|v|^m) ≤ t²/(2|v|(|v| − r)). For v ∈ {u₀, u₀ + iy} we have |v| ≥ Re u₀ > 1 − ρ, and
x ↦ 1/(x(x−r)) is decreasing, so this is ≤ t²/(2(1−ρ)(1−ρ−r)). Next,
|u₀+iy|²/|u₀|² = 1 + (y² + 2y Im u₀)/|u₀|². For |y| ≥ Y₀ (> 2ρ), y² + 2y Im u₀ ≥ y²(1 − 2ρ/Y₀) > 0, because |Im u₀| < ρ, and
|u₀|² < (1+ρ)². So the ratio is ≥ 1 + ay² with a := (1 − 2ρ/Y₀)/(1+ρ)². Hence

  ∏|1+iyd_k|^{−1} ≤ e^{nη_h}(1 + ay²)^{−n/2}, η_h := t²/((1−ρ)(1−ρ−r)).

Using ∫_W^∞(1+w²)^{−n/2}dw ≤ (1/W)∫_W^∞ w(1+w²)^{−n/2}dw = (1+W²)^{−(n−2)/2}/((n−2)W) for n ≥ 3:

  I_p ≤ 2e^{nη_h}(1 + aY₀²)^{−(n−2)/2}/((n−2)aY₀),  I_u ≤ 2(1 + Y₀²)^{−(n−2)/2}/((n−2)Y₀).

(d) *Conclusion and monotonicity.* Let Err(n, t) := (I_c + I_p + I_u)/(√(2π/n)e^{−1/(12n)}). If Err < 1, then
|K − K_*| < K_*, so K ≠ 0. For fixed ρ and Y₀, the quantities D₁, E₂, C_Y, η_h and the left side of (Rouché) increase with t,
so Err is increasing in t and the conditions at t_max cover all t ≤ t_max. In n, Err is a sum of three terms:
A₁e^{1/(12n)}, A₂e^{n(η_h − ½log(1+aY₀²))}√n e^{1/(12n)}/(n−2), and A₃e^{−(n/2)log(1+Y₀²)}√n e^{1/(12n)}/(n−2), with
constants A_i > 0. If η_h < ½log(1 + aY₀²), each term decreases for n ≥ 3, so Err(n, t) ≤ Err(n₀, t_max) for n ≥ n₀ and
t ≤ t_max.

**Step 7 (numbers; interval arithmetic in `code_blindB/bounds.py`).**
- n₀ = 120, t_max = 1/40, ρ = 0.00075, Y₀ = ½: all conditions hold (Rouché: 6.59·10⁻⁴ < 7.49·10⁻⁴; D₁ ≤ 0.05347;
  E₂ ≤ 7.36·10⁻⁴; C_Y ≤ 2.233; c₀ ≥ 0.4462; η_h ≤ 6.59·10⁻⁴ < ½log(1 + aY₀²) ≈ 0.111). The central part gives
  ≤ 1.96·10⁻³ and the tails ≤ 6.1·10⁻⁷, so **Err(120, 1/40) ≤ 1.97·10⁻³ < 1**. This proves Theorem B2.
- Side results: n₀ = 120, t_max = 0.15, ρ = 0.04, Y₀ = 0.36 gives Err ≤ 0.613; n₀ = 10, t_max = 1/40, ρ = 0.00075, Y₀ = ½
  gives Err ≤ 0.527. (Floating-point exploration: at n = 120 the method works up to t ≈ 0.156; at t = 1/40 it works for n ≥ 5.)

*Numerical evidence* (`code_blindB/check_b2.py`). The identity J(t;b) = e^{ntb̄}(P₀/2π)K holds to 10⁻¹⁴ in random examples
(n = 20, 40, 60; t = 0.025, 0.1, 0.2), with |K/K_* − 1| = O(t²). The argument principle finds no zeros of
Φ(z) = E e^{iz⟨s,λ⟩} in |z| < 0.4n for the spectra {±1}, n-th roots of unity, cube roots of unity, {1, −1, …, −1} and random
points of the disc (n = 40, 120). For λ = ±1 (m each, n = 2m), Φ(z) = Γ(m+½)(z/2)^{½−m}J_{m−½}(z), whose first zero
j_{m−½,1} gives j/n = 0.696, 0.593, 0.558, 0.542 for n = 20, 60, 120, 200. This is consistent with the conjectured sharp
radius ≈ n/2.

---

## 4. B3

**Theorem B3.** Let n ≥ 2 and let p ∈ 𝓔_n vanish on a multiset a = (a_1, …, a_{n−1}) with centroid ā and RMS spread
s_a = ((1/(n−1))Σ|a_j − ā|²)^{1/2} ≤ 0.1. Then N_p(D(ā, R)) ≤ (n − 1) + eR + 0.0904 for every R > 0. In particular the
claimed bound with 0.28 holds.

*Proof.* WLOG ā = 0 (translation) and λ distinct with |λ_k| ≤ 1 (R1). Let x(z) := (a_1, …, a_{n−1}, z) and
g(z) := G(x(z); λ), which is entire.

1. *g(0) ≠ 0.* x(0) is centred and s(x(0))² = ((n−1)/n)s_a² ≤ 0.01. Proposition 1.6(c) gives |g(0) − 1| ≤ B(0.1) ≤ 0.04915.
2. *Factorization.* Let A be the (n−1)×n confluent matrix of a (as in Lemma 1.2), and let D(z) := det[A; (e^{iλ_kz})_k].
   Lemma 1.2, applied to x(z) with the block of z last, gives D(z) = κ₀∏_j(z − a_j)g(z) for z ∉ {a_j}, with κ₀ ≠ 0
   independent of z; by continuity this holds for all z. Since g ≢ 0, D ≢ 0. Cofactor expansion gives D(z) = Σ_k C_k e^{iλ_kz}
   with AC = 0 and C ≠ 0, so rank A = n − 1 and ker A = ℂC. The coefficient vector of p lies in ker A \ {0}, so
   p = κ₁D with κ₁ ≠ 0. Hence **p(z) = κ∏_j(z − a_j)·g(z)**, κ ≠ 0.
3. *Counting.* f := p/∏(z − a_j) = κg is entire, and N_p(D(0,R)) = #{j : |a_j| < R} + N_f(D(0,R)) ≤ (n − 1) + N_f(D(0,R)).
4. *Growth.* Write μ_j = Σ_k|U_{jk}|²λ_k, so that |μ_n| ≤ 1. Then
   |g(z)| ≤ E exp(−Im(Σ_{j<n}a_jμ_j) − Im(zμ_n)) ≤ e^{|z|}E e^{−Im T₀}, where T₀ is T for x(0). By Proposition 1.6(a),
   E e^{−Im T₀} ≤ e^{4s(x(0))²} ≤ e^{0.04}.
5. *Jensen.* For entire f with f(0) ≠ 0 and R' > R, N_f(D(0,R))·log(R'/R) ≤ ∫₀^{R'}N(r)dr/r ≤ log(max_{|z|=R'}|f|/|f(0)|).
   With R' = eR this gives N_f(D(0,R)) ≤ eR + 0.04 − log(1 − 0.04915) ≤ eR + 0.0904 (interval value 0.090391). ∎

*Remark (robustness).* B3 does not depend on the SU(n) reduction. With the U(n) log-Sobolev constant C = 6/n of Meckes–Meckes
Theorem 15 throughout, step 4 gives e^{12s²} ≤ e^{0.12} and step 1 gives |g(0) − 1| ≤ ½√(κ²+96κ)s²√(1+e^{48s²}) ≤ 0.0921.
The resulting constant is 0.2167 ≤ 0.28 (interval value, `bounds.py`).

---

## 5. Verdicts (level 1)

- **B1: VALID.** Strong form proved for s(x) ≤ 0.3358 (hence 0.26) and every n ≥ 2. Disc form proved for radius 0.3358.
  0.26 is reached with margin (|G − 1| ≤ 0.448).
- **B2: VALID.** Proved for n ≥ 120 and radius n/40 (relative error 0.002 against the required < 1). The same proof certifies
  radius 0.15n for n ≥ 120 and radius n/40 for n ≥ 10.
- **B3: VALID.** Proved with constant 0.0904 in place of 0.28.

Possible points for a hostile auditor to re-check:
1. The SU(n) log-Sobolev constant 2/n: Bakry–Émery with Ric = n/2 in the HS metric, quoted from the proof of Meckes–Meckes
   Theorem 15.
2. The reduction U(n) → SU(n): it requires invariance under U ↦ ωU, which T has, and |T|² too.
3. Monotonicity in (n, t) of the B2 error bound, argued in Step 6(d). Only the single point (n, t) = (120, 1/40) is evaluated.

Code: `code_blindB/check_hciz.py` (HCIZ and E|T|² checks), `check_b2.py` (B2 identity and zero counts), `stress_b1.py`
(adversarial search for B1), `bounds.py` (interval-arithmetic certification of all constants).
