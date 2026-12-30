Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_A.md`, md5 257a6de7a7a50af42cd113b8e9d35d25, with the corrections of the hostile audit, listed in FIXES.md. The audited version is kept unchanged.)*

# N066, order of decay of P{N_z > N}: long separatrices of one saddle (constructor A)

Target `neighbour-tail-order-2`. Started Tuesday 29 December 2026, 11:31 PT. First written version 29 December, 18:40 PT; second version (with Theorem 2) 22:40 PT; third version (with Theorem 3) Wednesday 30 December, 02:24 PT.
Sections 4 and 6 were checked line by line by one independent reader, Section 7 by two (7.0–7.5 and 7.6–7.9). No fatal error was found; the small gaps that they found are repaired in this version.

**Status: PARTIAL.** Not proved: the exponent 7/5 for N_z, the exponent 8/5 for the farthest neighbour D_z, and the lemma (L1) with an exponential rate.
Proved, unconditionally:
* **Theorem 3.** *The probability that some saddle in the unit disc has a descending separatrix which after T units of time still has a remaining part of diameter ≥ 1 is at most C exp(−T^{c_3}).* So (L1) holds for all macroscopic separatrices, but with a stretched exponential rate instead of e^{−cT}.
  There is no hypothesis: the curve may pass many slow places, the critical points may be nearly degenerate, and the first variation of the curve may be degenerate.
* **Theorem 1.** *A separatrix of a saddle that is nondegenerate during its first A log(1/v) units of time lives longer than K log(1/v) only with probability at most Cv.* Here the rate is exponential, as (L1) demands: one perturbation for all saddles, a trivial count of
  multiplicities, and no information about the later part of the curve. "Nondegenerate" means: the first variation of the initial piece is not extremely small as a functional, and the initial piece does not come extremely close to a critical point.
* **Theorem 2.** *The first close approach of a separatrix to another saddle (not nearly degenerate) at the distance e^{−t} has a probability ≤ C exp(−t^{c_1}).* It is contained in Theorem 3 (with other constants). It is kept because it is the model case: the proof shows that the first **or the second** variation of the
  connection is not small; the test functions are powers (z−p)^n, and the exponential weight e^{−2r} in time makes the contribution of one point of the curve dominant.
Consequences: (L1) holds with the exponential rate for separatrices that stay in a half-plane, or turn around their saddle in one direction only, during the time A log(1/v) (Corollary 3); (L1) is *equivalent* to a small-ball estimate (SB) for the initial piece of the separatrix, in which the long time does
not occur (Corollary 4), and (SB) implies P{D_z ≥ R} ≤ C exp(−cR^{8/5}) (Corollary 5). (SB) is not proved. What is missing between Theorem 3 and (SB) is the rate (Section 9).

---

## 1. Claims

> **Notation.** f(z) = Σ ξ_k z^k/√k!, ξ_k independent standard complex Gaussian variables (density π^{-1}e^{-|u|²}); this is the law of the *GEF*.
> U = U_f = log|f| − |z|²/2, X = X_f = −∇U = z − conj(f'/f), D(w,r) is a disc, P* the outer probability. *Trajectories* are solutions of dz/dr = X(z) off the
> zeros of f. The *life* τ_w(f) ∈ (0,∞] of a point w is the time after which its trajectory reaches a zero. A saddle s of U has two descending separatrices
> (trajectories that start at s for r → −∞).
>
> *Clock.* Let 0 < ϱ < 1. We parametrize a descending separatrix γ of s by the time r of the flow so that r = 0 is the first time at which |γ − s| = ϱ. So
> γ : (−∞, τ(γ)) → ℂ, and τ(γ) = τ_{γ(0)}(f) is called the life of γ. (Separatrices that never leave D(s,ϱ) are disregarded; they have no long life by definition.)
>
> *First variation.* For an entire function g and a < τ(γ) let
>     N_a(f,γ;g) = ∫_{−∞}^{a} e^{−2r} d[(g/f)(γ(r))]  ∈ ℂ,      ν_a(f,γ) = ( E_g |N_a(f,γ;g)|² )^{1/2},
> where g is a GEF. So ν_a is the norm of the functional N_a on the Fock space: |N_a(f,γ;h)| ≤ ν_a ‖h‖, ‖Σ c_k z^k/√k!‖² = Σ|c_k|².
> Meaning: if f_t = f + tg, then e^{2a} Im N_a is the speed, in units of flux, with which the point γ(a) of the separatrix moves across the flow (Lemma 5).
>
> **Theorem 1.** For every q ≥ 1 there is A = A(q) ≥ 1, and for all p, q ≥ 1 there are K = K(p,q) and C = C(p,q), such that the following holds for
> 0 < v < 1/2, L = log(1/v). The outer probability that some saddle s ∈ D(0,1) of U_f has a descending separatrix γ, clock at ϱ = v^8, with
>   (i) |∇U_f(γ(r))| ≥ v^p for 0 ≤ r ≤ AL,   (ii) ν_{AL}(f,γ) ≥ v^q,   (iii) τ(γ) > KL,
> is at most Cv.
>
> **Corollary 2 (an explicit condition).** Let V_a(γ) = ∫_{−∞}^{a} e^{−2r} dγ(r) = e^{−2a}(γ(a) − s) + ∫_{−∞}^{a} 2e^{−2r}(γ(r) − s) dr. For q ≥ 2 Theorem 1 remains
> true if (ii) is replaced by |V_{AL}(γ)| ≥ v^{q−1}.
>
> **Corollary 3 (two classes of separatrices without hypothesis (ii)).** For every p ≥ 1 there are A, K, C such that for 0 < v < 1/2, L = log(1/v), the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ (clock at v^8)
> with (i), with (iii), and with one of the following two properties is at most Cv:
>  (1) ⟨γ(r) − s, e⟩ ≥ 0 for 0 ≤ r ≤ AL and ⟨γ(0) − s, e⟩ ≥ v^8/2 for some unit vector e;
>  (2) r ↦ arg(γ(r) − s) is monotone on (−∞,AL].
>
> **Theorem 2 (the first close approach).** There are absolute constants c_0, c_1 ∈ (0,1) and C such that for t ≥ 1, with N = t^{c_0}, the outer probability of the following event 𝓕(t) is at most C exp(−t^{c_1}). Some saddle s ∈ D(0,1) has a
> descending separatrix γ (clock at N^{−1/2}), and there are a saddle s_1 and times 0 ≤ r_1 < r_2 < τ(γ) with
>   (a) |∇U(γ(r))| ≥ 1/N for 0 ≤ r ≤ r_1;
>   (b) γ([r_1,r_2]) ⊂ D(s_1,N^{−1/2}),  |γ(r_2) − s_1| ≤ e^{−t},  |F(s_1)| ≥ 1 + N^{−1/20}, where F = (f'/f)' (the eigenvalues of the Hessian of −U at s_1 are 1 ± |F(s_1)|);
>   (c) diam γ([r_2,τ(γ))) ≥ 1.
>
> **Theorem 3 (all macroscopic separatrices).** There are absolute constants c_3 ∈ (0,1) and C such that for T ≥ 1 the outer probability that some saddle s ∈ D(0,1) of U_f has a descending separatrix γ, clock at exp(−T^{c_3}), with diam γ([T,τ(γ))) ≥ 1, is at most C exp(−T^{c_3}).
> (Theorem 2 follows from Theorem 3 with other constants: outside an event of probability ≤ C exp(−t^{c}) a passage at the distance e^{−t} takes at least the time t^{1/2}.)
>
> **The small-ball hypothesis (SB).** There are p, q ≥ 1 and c, C > 0 such that for all 0 < v < 1/2, with A = A(q), K = K(p,q), L = log(1/v): the outer probability
> that some saddle s ∈ D(0,1) has a descending separatrix γ (clock at v^8) with τ(γ) > KL and
>   [ |∇U(γ(r))| < v^p for some r ∈ [0,AL],  or  ν_{AL}(f,γ) < v^q ]  is at most Cv^c.
>
> **Corollary 4.** (SB) holds if and only if the following holds: (L1) there are c, C > 0 such that for all T ≥ 1 the outer probability that some saddle s ∈ D(0,1)
> has a descending separatrix that lives longer than T after it has left D(s,e^{−cT}) for the first time is at most Ce^{−cT}.
>
> **Corollary 5 (the farthest neighbour).** Let D_z = max |b − a_z| over the zeros b whose basins are neighbours of the basin B(a_z) ∋ z.
> (a) If (SB) holds, then P{D_z ≥ R} ≤ C exp(−cR^{8/5}) for R ≥ 1.
> (b) Unconditionally: for all p, q ≥ 1 there are c, C > 0 such that for R ≥ 1, outside an event of outer probability at most C exp(−cR^{8/5}): if D_z ≥ R, and if s is a
> saddle whose descending separatrices end at a_z and at a zero b with |b − a_z| ≥ R, then one of the two separatrices of s violates (i) or (ii) of Theorem 1 with
> v = exp(−cR^{8/5}).
>
> **Corollary 6 (macroscopic separatrices: only the first variation matters).** There are A, C such that for T ≥ 1 and L = T^{1/7} the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ (clock at e^{−8L}) with
>   diam γ([T,τ(γ))) ≥ 1  and  ν_{AL}(f,γ) ≥ e^{−L}  is at most Ce^{−L}.
> (For N_z and D_z only separatrices matter that travel far after they have been slow.)

*What is not claimed.* (SB) and (L1) with an exponential rate are not proved. So the exponents 8/5 (for D_z) and 7/5 (for N_z) are not proved. The rate in Theorem 3 is too weak to improve the known bounds for D_z or N_z, and for N_z there is no new unconditional bound in this report.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved], Section 4 |
| Corollaries 2, 3, 6 | [proved], Section 5 (Corollary 6 uses Lemmas 6, 7 of Section 6) |
| Theorem 2 | [proved], Section 6; uses [NSV] Theorem 1.4 and the Rice formula of [Iva] |
| Theorem 3 | [proved], Section 7; uses 4.6, 6.1–6.5, the Gaussian correlation inequality (Royen) and Šidák's inequality |
| Corollary 4 (equivalence of (SB) and (L1)) | [proved], Section 5 |
| Corollary 5(b) | [proved], Section 5; uses Theorems 1.4, 4.3 and Lemmas 4.1, 4.2 of [NSV] through `targets/neighbour-tail-upper/constructor_A.md` |
| Corollary 5(a); exponent 8/5 for D_z | [conditional on (SB)] |
| Second-variation identity (Lemma 10) | [proved]; checked numerically (Section 8) |
| (SB); (L1) with an exponential rate | [open]; numerical evidence in Section 8 |
| Exponent 7/5 for N_z | [open] |

## 3. Facts used and notation
[NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007) 887–935 (numbers of arXiv:math/0510654v3).
[Iva] = the project's paper `paper/gef-basins/main.tex`. ⟨a,b⟩ = Re(a conj b), and a∧b = Im(conj(a) b).

**(F1)** Almost surely: all zeros are simple; all critical points of U are nondegenerate (saddles or local maxima) and do not accumulate; every trajectory is bounded; no
trajectory joins two saddles; all points except those on countably many curves have a finite life ([NSV] Lemma 7.2, Theorem 1.2; [Iva] Theorem A1, Proposition "global").
**(F2)** For fixed w: P{τ_w(f) > t} = e^{−2t} for t ≥ 0 ([NSV] Section 12.2). More generally let Φ^r be the time-r map of X, defined on {τ > r}. It is injective and, as div X = 2
off the zeros, its Jacobian is e^{2r}. So |{w : τ_w > r, Φ^r(w) ∈ E}| ≤ e^{−2r}|E| for every measurable set E.
**(F3)** *Local coordinates.* For w ∈ ℂ put f_w(ζ) = f(w+ζ)exp(−ζ conj(w) − |w|²/2). For fixed w this is again a GEF; |f_w(0)| = e^{U(w)}, |f_w(ζ)| = e^{U(w+ζ)+|ζ|²/2}, and
  X_f(w+ζ) = ζ − conj( f_w'(ζ)/f_w(ζ) ).
  Hence DX(w)η = η − conj(F(w)η), where F = F_f = (f'/f)' ; F(w+ζ) = (f_w'/f_w)'(ζ). The eigenvalues of the symmetric matrix DX are 1 ± |F|. A critical point s is a saddle
  if |F(s)| > 1; then DX(s) has the eigenvalues λ = 1+|F| > 2 and −λ' = 1−|F| < 0. At the critical points the density of the point process of critical points is
  given by the Rice formula with the weight |f_w(0)|²·||F|²−1| ([Iva], Theorem A3 and its proof).
**(F4)** *Rotation.* Let f, g be independent GEFs, F_θ = cos θ·f + sin θ·g, G_θ = ∂_θF_θ = −sin θ·f + cos θ·g. For every θ the pair (F_θ,G_θ) has the same law as (f,g), and
  F_{θ+δ} = cos δ·F_θ + sin δ·G_θ, G_{θ+δ} = cos δ·G_θ − sin δ·F_θ.

**Parameters.** p, q ≥ 1 are given. 0 < v ≤ v_0(p,q), where v_0 is small; for v ≥ v_0 Theorem 1 is trivial if C is large. L = log(1/v), T = KL, R = 10T, ϱ = v^8, B = v^{−10}, a = AL.
A = q + 52 + C_5, where C_5 is the absolute constant of Lemma 5, and K ≥ A + 4 is a large constant that depends on p and q. C denotes constants that depend on p, q only.
Powers of L and T are absorbed by powers of v: L^{C} ≤ v^{−1/10} etc. for v ≤ v_0.

## 4. Proof of Theorem 1

**4.1. The good event.** For a pair (f,g) of entire functions let 𝒢(f,g) be the event that
 (G1) |f_w(ζ)| ≤ L and |g_w(ζ)| ≤ L for |w| ≤ R, |ζ| ≤ 3;
 (G2) |f_w(0)| + |f_w'(0)| ≥ 2v for |w| ≤ R;
 (G3) for |w| ≤ 2: |X_f(w)| ≥ v^{40} or ||F_f(w)| − 1| ≥ v (where |X_f| = ∞ at the zeros).

> **Lemma 1.** For independent GEFs f, g we have P(𝒢(f,g)^c) ≤ Cv.

*Proof.* (G1): the supremum of |f_w(ζ)| = |f(w+ζ)|e^{−|w+ζ|²/2}e^{|ζ|²/2} over |w−w_0| ≤ 1, |ζ| ≤ 3 exceeds L with probability ≤ Ce^{−cL²} (Cauchy–Schwarz for the Taylor series at w_0),
and D(0,R) is covered by CR² discs of radius 1. (G2): on (G1) the functions |f_w(0)| and |f_w'(0)| of w have Lipschitz constants ≤ CL, by Cauchy's estimates, because
|f_{w+ζ}(0)| = |f_w(ζ)|e^{−|ζ|²/2} and |f_{w+ζ}'(0)| = |f_w'(ζ) − conj(ζ)f_w(ζ)|e^{−|ζ|²/2}. So if (G2) fails, then |f_w(0)|, |f_w'(0)| ≤ 3v at a point w of a net of D(0,R) with ≤ CR²L²v^{−2} points.
For fixed w these are independent standard complex Gaussian variables, and the probability is ≤ 81v⁴. The sum is ≤ CR²L²v² ≤ v.
(G3): let (G1), (G2) hold and |X(w)| < v^{40}, ||F(w)|−1| < v for some |w| ≤ 2. Then |f_w'(0)| = |X(w)||f_w(0)| < v, so |f_w(0)| ≥ v, |f_w| ≥ v/2 in |ζ| ≤ v², and there
|DX| ≤ CL²v^{−2}, |D²X| + |∇F| ≤ CL³v^{−3}. *Case 1: ||F(w)|−1| ≥ v^{10}.* Then |DX(w)^{−1}| ≤ v^{−10}, and since v^{−20}·v^{40}·CL³v^{−3} is small, the theorem of Newton–Kantorovich gives a
critical point s with |s−w| ≤ 2v^{30}; hence ||F(s)|−1| ≤ 2v. By the Rice formula the expected number of such critical points in D(0,3) is
≤ C E[|ξ_0|²·||F|²−1|; ||F|−1| ≤ 2v] ≤ Cv², where |F| = √2|ξ_2/ξ_0|. *Case 2: ||F(w)|−1| < v^{10}.* Then at a point w' of a net with ≤ Cv^{−86} points we have |X(w')| ≤ 2v^{40}, ||F(w')|−1| ≤ 2v^{10}.
For fixed w', with ξ_k the coefficients of f_{w'}, this means |ξ_1| ≤ 2v^{40}|ξ_0| and ||√2ξ_2/ξ_0 − (ξ_1/ξ_0)²| − 1| ≤ 2v^{10}, which has probability ≤ CL²v^{80}·v^{10}. The sum is ≤ CL²v⁴. ∎

**4.2. A short interval of rotations.** Let 0 < ℓ ≤ v^{100} (ℓ is chosen in 4.6), and let F_θ, G_θ be as in (F4). Let 𝒢' be the event that 𝒢(F_{θ_0},G_{θ_0}) holds for some θ_0 ∈ [0,ℓ]. By (F4) and (G1),
|(F_θ−F_{θ_0})_w(ζ)|, |(G_θ−G_{θ_0})_w(ζ)| ≤ 2ℓL for |w| ≤ R, |ζ| ≤ 3. So on 𝒢' we have for *all* θ ∈ [0,ℓ]:
 (G1') |F_{θ,w}(ζ)|, |G_{θ,w}(ζ)| ≤ 2L for |w| ≤ R, |ζ| ≤ 3;  (G2') |F_{θ,w}(0)| + |F_{θ,w}'(0)| ≥ v for |w| ≤ R;
 (G3') for |w| ≤ 2: |X_θ(w)| ≥ v^{40}/2 or ||F_{F_θ}(w)|−1| ≥ v/2.
(For (G3'): if |X_θ(w)| < v^{40}/2, then |F_{θ,w}(0)| ≥ v/2 as in the proof of Lemma 1, so X_{θ_0}(w), F(w) differ by at most Cℓ L³v^{−3} from their values for θ, and (G3) applies.)
Here X_θ = X_{F_θ}. We also write h_θ = G_θ/F_θ, and 𝒪_θ = {w : |w| ≤ R−1, |F_{θ,w}(0)| ≥ v³}. Primes are derivatives in z.

> **Lemma 2.** On 𝒢' the following holds for all θ ∈ [0,ℓ].
> (a) If w ∈ 𝒪_θ, then for every θ' ∈ [0,ℓ] the functions X_{θ'}, DX_{θ'}, D²X_{θ'}, h_{θ'}, h_{θ'}', h_{θ'}'' are defined and bounded by B in D(w,v⁴), and there
>     ∂_{θ'}X_{θ'} = −conj(h_{θ'}'), ∂_{θ'}h_{θ'} = −1 − h_{θ'}², |∂_{θ'}h_{θ'}| ≤ B².
> (b) If |w| ≤ R−1 and |F_{θ,w}(0)| ≤ 2v³, then τ_w(F_θ) ≤ 1.
> (c) Let z(r) be a trajectory of X_θ with |z(0)| ≤ 3T and life > t+1, where 0 ≤ t ≤ T. Then z(r) ∈ 𝒪_θ, |F_{θ,z(r)}(0)| > 2v³ and |z(r)| ≤ 4T for 0 ≤ r ≤ t.

*Proof.* (a) In |ζ| ≤ v⁴ we have |F_{θ',w}(ζ)| ≥ v³ − 2·2ℓL − CLv⁴ ≥ v³/2. By (F3), Cauchy's estimates and (G1'), the j-th derivatives of F_{θ',w}'/F_{θ',w} and of h_{θ'} = G_{θ',w}/F_{θ',w} are ≤ C(L/v³)^{j+1},
j ≤ 2, and this is ≤ v^{−10} for small v. The formulas for the θ'-derivatives follow from ∂_θF_θ = G_θ, ∂_θG_θ = −F_θ.
(b) Let α = F_{θ,w}(0), β = F_{θ,w}'(0), so |β| ≥ v/2 and |F_{θ,w}''| ≤ CL in |ζ| ≤ 1. By Rouché's theorem F_{θ,w} has a zero ζ_0 with |ζ_0| ≤ 2|α/β| ≤ 8v². Write F_{θ,w} = (ζ−ζ_0)k(ζ). For |ζ−ζ_0| ≤ 8v² we have |k| ≥ v/4,
|k'| ≤ CL. By (F3) X_θ(w+ζ) = ζ − conj(k'/k) − 1/conj(ζ−ζ_0), hence along the trajectory d/dr|ζ−ζ_0|² = −2 + 2Re[conj(ζ−ζ_0)(ζ − conj(k'/k))] ≤ −2 + 16v²(1+CL/v) ≤ −1. So the zero w+ζ_0 is
reached before the time 64v⁴ < 1.
(c) As long as |z(r)| ≤ R−1 and the remaining life is > 1, (b) gives |F_{θ,z(r)}(0)| > 2v³. On this part of the trajectory log(2v³) ≤ U ≤ log(2L), so U drops by at most 4L. As dU/dr = −|X|², the length of
the piece up to the time r ≤ T is at most (r·4L)^{1/2} ≤ (4TL)^{1/2} ≤ T, since K ≥ 4. So |z(r)| ≤ 4T ≤ R−2, and the trajectory does not leave D(0,R−1) before the time t. ∎

**4.3. Stability.** The next lemma says that a trajectory z(r) is stable under perturbations of size ℓ for as long as |X(z(r))| is large compared with e^{r}ℓ^{1/2}. The reason: the *flux* of the
displacement grows exactly like e^{2r}, so the displacement relative to |X| is of order e^{2r}ℓ/|X|².

> **Lemma 3.** Assume 𝒢'. Let θ_0 ∈ [0,ℓ], 0 < t_1 ≤ T, 0 < m ≤ 1, and let z : [0,t_1] → 𝒪_{θ_0} ∩ D(0,R−2) be a trajectory of X_{θ_0} with |X_{θ_0}(z(r))| ≥ m e^{r} for 0 ≤ r ≤ t_1. Let θ ↦ z_θ, θ ∈ [0,ℓ], be of
> class C¹ with z_{θ_0} = z(0), and let Q ≥ 1 be such that ∂_θz_θ = (κ_θ+iω_θ)X_θ(z_θ) with real κ_θ, ω_θ, |κ_θ| + |ω_θ| ≤ Q, whenever |z_θ − z(0)| ≤ v⁴. Let 0 < μ ≤ v^{20} and
>     100 T Q B³ m^{−2} ℓ ≤ μ.
> Then for every θ ∈ [0,ℓ] the trajectory z_θ(r) of X_θ with z_θ(0) = z_θ exists for 0 ≤ r ≤ t_1, and |z_θ(r) − z(r)| ≤ μ|X_{θ_0}(z(r))|.

*Proof.* Let J be the set of all θ ∈ [0,ℓ] such that for all θ' between θ_0 and θ the trajectory z_{θ'}(r) exists on [0,t_1] and |z_{θ'}(r) − z(r)| < μ|X_{θ_0}(z(r))| there. J is an interval, relatively open, and θ_0 ∈ J. Let θ' ∈ J.
By Lemma 2(a) |X_{θ_0}(z(r))| ≤ B, so z_{θ'}(r) has the distance ≤ μB ≤ v^{10} ≤ v⁴ from z(r) ∈ 𝒪_{θ_0}, the bounds of Lemma 2(a) hold there, and
|X_{θ'}(z_{θ'}(r)) − X_{θ_0}(z(r))| ≤ Bℓ + Bμ|X_{θ_0}(z(r))| ≤ 2Bμ|X_{θ_0}(z(r))| ≤ ½|X_{θ_0}(z(r))|, because Bℓ ≤ μm ≤ μ|X_{θ_0}(z(r))|. Write x = X_{θ'}(z_{θ'}(r)); so |x| ≥ ½me^{r}, |x| ≤ 2|X_{θ_0}(z(r))|, |x| ≤ B.
Let ξ(r) = ∂_{θ'}z_{θ'}(r). Then ξ' = Dξ − conj(h'), D = DX_{θ'}, h' = h_{θ'}' at z_{θ'}(r) (here ξ', x' are derivatives in r), and x' = Dx. Write ξ = (κ+iω)x with real κ(r), ω(r). Then
     κ'x + ω'(ix) = ω[D(ix) − iDx] − conj(h').                                      (4.1)
*Transversal part.* Let ϑ = ⟨ξ,ix⟩ = ω|x|² = x∧ξ. Taking the inner product of (4.1) with ix and using ⟨iDx,ix⟩ = ⟨Dx,x⟩, (|x|²)' = 2⟨Dx,x⟩ and ⟨Dx,x⟩ + ⟨D(ix),ix⟩ = |x|² tr D = 2|x|², we get
     ϑ' = 2ϑ − ⟨conj(h'),ix⟩ = 2ϑ + Im(h'x) = 2ϑ + d/dr[Im h_{θ'}(z_{θ'}(r))].                 (4.2)
Since |ϑ(0)| ≤ Q|x(0)|² ≤ QB², (4.2) gives |ϑ(r)| ≤ e^{2r}(QB² + B²/2), and so |ω(r)| ≤ 2QB²e^{2r}·4m^{−2}e^{−2r} = 8QB²m^{−2}.
*Longitudinal part.* The inner product of (4.1) with x gives |κ'| ≤ 2B|ω| + B/|x| ≤ 16QB³m^{−2} + 2Bm^{−1} ≤ 18QB³m^{−2}. So |κ| ≤ Q + 18TQB³m^{−2}, and |κ|+|ω| ≤ 30TQB³m^{−2}.
Hence |∂_{θ'}z_{θ'}(r)| ≤ 60TQB³m^{−2}|X_{θ_0}(z(r))|, and integration over an interval of length ≤ ℓ gives |z_{θ'}(r)−z(r)| ≤ 0.6μ|X_{θ_0}(z(r))|. As this bound is strict and the trajectories stay in a compact set
without zeros of the functions F_{θ'}, J is also closed. So J = [0,ℓ]. ∎

**4.4. Points that are slow for some θ.**

> **Lemma 4.** Let 1 ≤ t ≤ T−2 and 𝒮_t = {z ∈ D(0,3T) : τ_z(F_θ) > t+2 for some θ ∈ [0,ℓ]}. Then E[|𝒮_t|; 𝒢'] ≤ CT²e^{−2t} + CT⁴v^{−60}ℓ.

*Proof.* Put μ = v^{20} and m² = 100TB³ℓv^{−20} = 100Tv^{−50}ℓ ≤ 1; this is the condition of Lemma 3 with Q = 1. Let Φ^r be the flow of X_0 = X_f. Assume 𝒢', let z ∈ D(0,3T) have a finite life τ_z(f) (this excludes a null set), and suppose
that τ_z(f) ≤ t. Let t_1 be the first time at which |F_{0,w}(0)| ≤ (3/2)v³ for w = Φ^{t_1}(z). For r ≤ t_1 the point Φ^r(z) belongs to 𝒪_0, and |Φ^r(z)| ≤ 4T ≤ R−2, by the estimate of the length in the proof of Lemma 2(c).
*Case 1:* |X_0(Φ^r(z))| ≥ me^{r} for all r ∈ [0,t_1]. Then Lemma 3 applies with θ_0 = 0, z_θ = z, Q = 1. So for every θ the trajectory z_θ(r) of X_θ from z exists on [0,t_1] and |z_θ(t_1) − Φ^{t_1}(z)| ≤ μB = v^{10}. As |F_{θ,w}(0)| has a
Lipschitz constant ≤ CL in w, |F_{θ,z_θ(t_1)}(0)| ≤ (3/2)v³ + 2ℓL + CLv^{10} ≤ 2v³, and Lemma 2(b) gives τ_z(F_θ) ≤ t_1 + 1 ≤ t+1. So z ∉ 𝒮_t.
*Case 2:* |X_0(Φ^r(z))| < me^{r} for some r ∈ [0,t_1]. Let j ≥ 0 be the integer with r_j := j/B ≤ r < r_j + 1/B. On 𝒪_0 we have |d/dr log|X_0(Φ^r(z))|| ≤ |DX_0| ≤ B. So |X_0(Φ^{r_j}(z))| ≤ e·me^{r} ≤ 3e·me^{r_j}. Hence z lies in
{z : τ_z(f) > r_j, Φ^{r_j}(z) ∈ 𝒲_j}, 𝒲_j = {w ∈ D(0,R) : |X_f(w)| ≤ 9me^{r_j}}. By (F2) the area of this set is ≤ e^{−2r_j}|𝒲_j|. For fixed w, |X_f(w)| = |ξ_1/ξ_0| with independent standard complex Gaussian variables, so
P{|X_f(w)| ≤ δ} = δ²/(1+δ²) ≤ δ² and E|𝒲_j| ≤ πR²·81m²e^{2r_j}. The expected area of the union of these sets over 0 ≤ j ≤ TB is at most Σ_j e^{−2r_j}·81πR²m²e^{2r_j} ≤ CTB·R²m² ≤ CT⁴v^{−60}ℓ.
So 𝒮_t is contained in the union of {z ∈ D(0,3T) : τ_z(f) > t}, whose expected area is 9πT²e^{−2t} by (F2), of the set of Case 2, and of a null set. ∎

*Remark.* The second term is the whole point: in the time r the perturbation of a trajectory grows by e^{2r} in flux, but the points for which this matters, those with |X| ≤ me^{r} at the time r, have the
probability e^{−2r}·(me^{r})². These two factors cancel exactly.

**4.5. The initial piece of a separatrix.** Constants like v^{−C_4}, v^{−C_5} below have absolute exponents.

> **Lemma 5.** On 𝒢' the following holds.
> (a) For every θ ∈ [0,ℓ] two different saddles of U_θ := U_{F_θ} in D(0,3/2) have a distance ≥ v⁶. There are at most Cv^{−12} families θ ↦ s_θ, θ ∈ [0,ℓ], of class C¹, such that s_θ is a saddle of U_θ, |∂_θs_θ| ≤ 3v^{−4},
>   and every saddle of U_θ in D(0,1), θ ∈ [0,ℓ], belongs to exactly one of them.
> (b) Let γ_θ be one of the two separatrices of s_θ, continuously chosen, clock at ϱ = v⁸. Then (θ,r) ↦ γ_θ(r) is of class C¹ where it is defined, and with M_r(θ) := Im N_r(F_θ,γ_θ;G_θ)
>       X_θ(γ_θ(r)) ∧ ∂_θγ_θ(r) = e^{2r}M_r(θ)   for −∞ < r < τ(γ_θ).                                  (4.3)
> (c) |M_0(θ)| ≤ 1 and |M_0(θ) − M_0(θ̃)| ≤ v^{−C_5}|θ−θ̃|. Moreover ϱ ≤ |X_θ(γ_θ(0))| ≤ 1 and ∂_θγ_θ(0) = (κ_θ+iω_θ)X_θ(γ_θ(0)) with |κ_θ|+|ω_θ| ≤ v^{−20}.

*Proof.* (a) Let s be a saddle of U_{θ_0}, |s| ≤ 3/2. Then F_{θ_0,s}'(0) = 0, so |F_{θ_0,s}(0)| ≥ v by (G2'), and |F(s)| ≥ 1+v/2 by (G3'). In D(s,v²) and for every θ we have |F_{θ,s}(ζ)| ≥ v − 4ℓL − CLv² ≥ v/2, and so
     |DX_θ| + |h_θ'| ≤ v^{−3},  |D²X_θ| + |h_θ''| ≤ v^{−4},  |∂_θX_θ| ≤ v^{−3},  |∂_θDX_θ| ≤ v^{−4}.            (4.4)
The symmetric matrix DX_{θ_0}(s) has the eigenvalues λ = 1+|F(s)| ≥ 2+v/2 and −λ' = 1−|F(s)| ≤ −v/2. In D(s,v⁶) DX_θ differs from it by at most v² + v^{−4}ℓ ≤ v/8, so |X_θ(z)−X_θ(w)| ≥ (v/4)|z−w| there. As |X_θ(s)| ≤ v^{−3}ℓ, X_θ has
exactly one zero s_θ in D(s,v⁶), |s_θ−s| ≤ 4v^{−4}ℓ. It is a saddle, it is a C¹ function of θ, and |∂_θs_θ| ≤ (8/(3v))v^{−3}. This gives (a); a family is determined by its member in D(0,3/2) for θ = 0.
(b) The smooth dependence of the local unstable manifold on a parameter is standard ([Iva], Theorem "SM" (SM4)), and the flow depends smoothly on parameters; as |γ_θ−s_θ| = ϱ is crossed transversally (see (c)), γ_θ(r) is of class C¹. The vector
ξ = ∂_θγ_θ solves ξ' = DX_θξ − conj(h_θ'), so ϑ = X_θ∧ξ satisfies (4.2), and e^{−2r}ϑ(r) − e^{−2r_0}ϑ(r_0) = ∫_{r_0}^{r} e^{−2r'}d Im h_θ(γ_θ(r')). As r_0 → −∞, e^{−2r_0}ϑ(r_0) → 0: near s_θ we have |ϑ| ≤ const·|X_θ(γ_θ)| ([Iva], proof of
the Melnikov formula; a change of the clock adds to ξ a multiple of X_θ and does not change ϑ), and |X_θ(γ_θ(r))| = O(e^{βr}) with some β > 2.
(c) Write z = s_θ+u, X_θ(z) = A_θu + E_θ(u), A_θ = DX_θ(s_θ), with eigenvalues λ_θ ≥ 2+v/2, −λ_θ' ≤ −v/2, orthogonal projections P_θ, P_θ' = 1−P_θ on the eigenlines, and |DE_θ(u)| ≤ v^{−4}|u| for |u| ≤ v³. Let β = 2+v/4 and let 𝔼 be the space of
continuous u : (−∞,0] → ℂ with the norm ‖u‖ = sup e^{−βr}|u(r)|. For η in the unstable eigenline, |η| ≤ 2ϱ, put
     (𝒯_{θ,η}u)(r) = e^{λ_θr}η − ∫_r^0 e^{λ_θ(r−r')}P_θE_θ(u(r'))dr' + ∫_{−∞}^r e^{−λ_θ'(r−r')}P_θ'E_θ(u(r'))dr'.
On the ball ‖u‖ ≤ 4ϱ the map E_θ has the Lipschitz constant 4ϱv^{−4} = 4v⁴; as λ_θ−β ≥ v/4, 𝒯_{θ,η} is a contraction of this ball with the constant ≤ 4v⁴(4/v + 1/2) ≤ 18v³ ≤ ½. Its fixed point u solves u' = X_θ(s_θ+u), and P_θu(0) = η.
If u is the fixed point for η and r_0 ≤ 0, then u(r_0+·) is the fixed point for η' = P_θu(r_0) (it lies in the ball and solves the same integral equation). Since ‖u‖ ≤ 2|η| for a fixed point, we get
     |P_θ'u(r)| ≤ 36v³|P_θu(r)|  for r ≤ 0, and so  ⟨X_θ(s_θ+u(r)),u(r)⟩ ≥ |u(r)|².            (4.5)
So |u| is strictly increasing. It follows that the fixed points for η = ±2ϱe_θ (e_θ a unit eigenvector for λ_θ) contain all others up to a shift of the time. They are the initial pieces of the two separatrices, the circle |u| = ϱ is crossed
exactly once in r ≤ 0, and transversally. This justifies the clock. We normalize |u_θ(0)| = ϱ.

*Size of M_0 and of ∂_θγ_θ(0).* We have |X_θ(γ_θ(r))| ≤ v^{−3}|u_θ(r)| ≤ 4v^{−3}ϱe^{βr} for r ≤ 0. So |M_0(θ)| ≤ ∫_{−∞}^0 e^{−2r}v^{−3}·4v^{−3}ϱe^{βr}dr = 16v^{−7}ϱ = 16v. By (4.5) ϱ ≤ |X_θ(γ_θ(0))| ≤ v^{−3}ϱ. By (4.3) for r = 0,
ω_θ|X_θ|² = M_0(θ), so |ω_θ| ≤ 16v^{−15}. Differentiating |γ_θ(0)−s_θ|² = ϱ² we get κ_θ⟨X_θ,u⟩ + ω_θ⟨iX_θ,u⟩ = ⟨∂_θs_θ,u⟩, u = u_θ(0), and by (4.5) |κ_θ| ≤ 16v^{−15}·v^{−3} + 3v^{−4}ϱ^{−1} ≤ v^{−19}.

*Lipschitz dependence.* By (4.4) and (a), A_θ is a Lipschitz function of θ with the constant v^{−9}. The two eigenvalues differ by 2|F| ≥ 2, so λ_θ, λ_θ', P_θ, e_θ have Lipschitz constants ≤ Cv^{−9} too. As E_θ(0) = 0 for all θ, also
|E_θ(u)−E_θ̃(u)| ≤ 2v^{−9}|u||θ−θ̃|. Since |r|e^{(λ_θ−β)r} ≤ 2/v for r ≤ 0, it follows that for fixed u in the ball the element 𝒯_{θ,σe_θ}u of 𝔼 is a Lipschitz function of (θ,σ), 0 ≤ σ ≤ 2ϱ, with a constant v^{−C}. The same
follows for the fixed point u_{θ,σ}, because the contraction constant is ≤ ½. Finally |u_{θ,σ}(0)|² = σ² + q_θ(σ)², where q_θ has the Lipschitz constant 36v³ and q_θ(0) = 0; so |u_{θ,σ}(0)| increases in σ with a slope ≥ ½, and the solution σ_θ of
|u_{θ,σ}(0)| = ϱ is Lipschitz in θ with the constant v^{−C}. Hence ‖u_θ − u_θ̃‖ ≤ v^{−C}|θ−θ̃|. Now M_0(θ) = Im∫_{−∞}^0 e^{−2r}h_θ'(s_θ+u_θ(r))X_θ(s_θ+u_θ(r))dr. The function X_θ(s_θ+u) vanishes for u = 0, so it changes by at most
v^{−C}(|u||θ−θ̃| + |u−ũ|) when (θ,u) is replaced by (θ̃,ũ); h_θ'(s_θ+u) is bounded and Lipschitz with the constant v^{−C} (∂_θh_θ' = −2h_θh_θ'). So the integrand changes by at most v^{−C}e^{(β−2)r}|θ−θ̃|, and |M_0(θ)−M_0(θ̃)| ≤ v^{−C_5}|θ−θ̃|. ∎

**4.6. End of the proof.** *Measurability.* Let Ω_0 be the set of full measure on which all zeros of f are simple and all critical points of U_f are nondegenerate. The set of all pairs (f,s), f ∈ Ω_0, s a saddle of U_f in D(0,1), is a Borel set with finite sections. So the saddles and the two separatrices of each of them can be numbered
by Borel functions of f (theorem of Lusin and Novikov), and (f,r) ↦ γ(r) is a Borel function on the Borel set where it is defined. All conditions in Sections 4, 6 and 7 have the form: for one of these countably many curves there are finitely many real numbers (times, parameters) that satisfy Borel conditions; here
P_g(B) is a Borel function of f, γ and the times. So the events considered, and the sets 𝒩, 𝓗, 𝓔(Y,a), 𝒯_b, are analytic sets. Analytic sets are measurable with respect to the completion of every Borel probability measure, and so are their sections. Hence Fubini's theorem can be used, and P* can be replaced by P in all theorems.

*Step 1: from ν_a to M_a.* Let 𝓔 be the event of Theorem 1, and let g be a GEF independent of f. For given f and a given pair (s,γ), N_a(f,γ;g) is a complex Gaussian variable with the variance ν_a² (its law does not change if g is replaced by e^{iφ}g). So M_a = Im N_a
is a real Gaussian variable with the variance ν_a²/2, and P_g{|M_a| ≥ ν_a/2} = P{|𝒩(0,1)| ≥ 2^{−1/2}} ≥ 0.47. Let N(f,g) be the number of pairs (s,γ), s a saddle of U_f in D(0,1), γ one of its separatrices, with the following properties: 𝒢(f,g) holds, |X_f(γ(r))| ≥ v^p for
0 ≤ r ≤ a, |M_a(f,γ;g)| ≥ v^q/2, and τ(γ) > T. By Fubini's theorem 0.47·P(𝓔) ≤ P(𝒢^c) + P{N ≥ 1}, so by Lemma 1
     P(𝓔) ≤ Cv + 3·E N(f,g).                                                (4.6)

*Step 2: average over rotations.* Put
     μ = v^{q+40},  r_1 = v^{q+30},  m = ½v^p e^{−a−1},  Q = v^{−20},  ℓ = μm²/(100TQB³) = c_0 v^{q+2p+2A+90}/T   (c_0 = 1/(400e²)).
Since A ≥ 53, ℓ ≤ v^{100}. By (F4) (F_θ,G_θ) has the law of (f,g), so E N(f,g) = E N(F_θ,G_θ) for every θ and
     E N(f,g) = ℓ^{−1} E ∫_0^ℓ N(F_θ,G_θ)dθ.                                       (4.7)
If the integrand is not zero for some θ, then 𝒢' holds. By Lemma 5(a) the pairs counted by N(F_θ,G_θ), θ ∈ [0,ℓ], belong to at most Cv^{−12} families b = (s_θ,γ_θ)_{θ∈[0,ℓ]}. Let 𝒯_b be the set of the θ for which (s_θ,γ_θ) is counted by N(F_θ,G_θ). Then
∫_0^ℓ N(F_θ,G_θ)dθ = Σ_b |𝒯_b|.

*Step 3: stability of the family.* Let 𝒯_b ≠ ∅, fix θ_0 ∈ 𝒯_b and put z(r) = γ_{θ_0}(r). By Lemma 2(c) z(r) ∈ 𝒪_{θ_0} and |z(r)| ≤ 4T for 0 ≤ r ≤ T−2. Let t_1 = a+2r_1. On [0,a] |X_{θ_0}(z(r))| ≥ v^p, and on [a,t_1] |X_{θ_0}(z(r))| ≥ v^pe^{−2Br_1} ≥ ½v^p.
So |X_{θ_0}(z(r))| ≥ ½v^p ≥ me^{r} on [0,t_1]. By Lemma 5(c) the points z_θ = γ_θ(0) satisfy the hypothesis of Lemma 3 with Q = v^{−20}. By the choice of ℓ, Lemma 3 gives for all θ ∈ [0,ℓ] and 0 ≤ r ≤ t_1
     |γ_θ(r) − γ_{θ_0}(r)| ≤ μ|X_{θ_0}(γ_{θ_0}(r))|.                                     (4.8)
Integration by parts gives M_r(θ) = M_0(θ) + [e^{−2r'}Im h_θ(γ_θ(r'))]_{r'=0}^{r'=r} + 2∫_0^r e^{−2r'}Im h_θ(γ_θ(r'))dr'. By (4.8) and Lemma 2(a), |h_θ(γ_θ(r'))−h_{θ_0}(γ_{θ_0}(r'))| ≤ B²μ + B²ℓ ≤ 2B²μ = 2v^{q+20}. With Lemma 5(c) and
2A ≥ C_5 we get |M_r(θ)−M_r(θ_0)| ≤ v^{−C_5}ℓ + 6v^{q+20} ≤ v^{q+10}. Moreover |M_r(θ_0)−M_a(θ_0)| ≤ 2r_1B² = 2v^{q+10} for |r−a| ≤ 2r_1. As |M_a(θ_0)| ≥ v^q/2,
     M_r(θ) has the sign of M_a(θ_0), and |M_r(θ)| ≥ v^q/4, for all θ ∈ [0,ℓ], |r−a| ≤ 2r_1.              (4.9)

*Step 4: injectivity.* Let Θ(θ,r) = γ_θ(r) for θ ∈ [0,ℓ], |r−a| ≤ 2r_1. Let x_0 = X_{θ_0}(γ_{θ_0}(a)), so |x_0| ≥ v^p ≥ m. By (4.8) and Lemma 2(a), |X_θ(γ_θ(r))−x_0| ≤ Bℓ + 2Bμ|x_0| + 4Br_1|x_0| ≤ v^{10}|x_0|. Let x and y be the coordinates in the directions
x_0/|x_0| and ix_0/|x_0|. So ∂_rx(Θ) ≥ ½|x_0|. Assume that Θ(θ_1,r_1') = Θ(θ_2,r_2') with θ_1 ≤ θ_2 and r_1', r_2' ∈ [a,a+r_1]. If θ_1 = θ_2, then r_1' = r_2'. Let θ_1 < θ_2, and let x* be the x-coordinate of the common point. By (4.8), for fixed r the
x-coordinate of Θ(θ,r) changes by at most 4μ|x_0| when θ varies in [0,ℓ]. As μ is much smaller than r_1, for every θ ∈ [θ_1,θ_2] there is exactly one r(θ) ∈ [a−r_1,a+2r_1] such that the x-coordinate of Θ(θ,r(θ)) is x*. The function r(θ) is of class C¹, and r(θ_i) = r_i'.
By (4.3) the y-coordinate of Θ(θ,r(θ)) has the derivative
     (∂_rΘ ∧ ∂_θΘ)/∂_rx = e^{2r(θ)}M_{r(θ)}(θ)/∂_rx,
which by (4.9) is not zero and has a constant sign. So Θ(θ_1,r_1') ≠ Θ(θ_2,r_2'), a contradiction. Hence Θ is injective on [0,ℓ]×[a,a+r_1].

*Step 5: area.* By (4.3) and (4.9) the absolute value of the Jacobian of Θ is e^{2r}|M_r(θ)| ≥ e^{2a}v^q/4 for r ∈ [a,a+r_1]. So the area of Θ(𝒯_b×[a,a+r_1]) is at least |𝒯_b|·r_1e^{2a}v^q/4. On the other hand, let θ ∈ 𝒯_b and r ∈ [a,a+r_1]. The point γ_θ(r)
has the life τ(γ_θ)−r > T−a−1 with respect to F_θ, and |γ_θ(r)| ≤ 3T, because the length of γ_θ([0,r]) is ≤ T (proof of Lemma 2(c)). So this image is contained in the set 𝒮_t of Lemma 4 with t = T−a−4. Hence |𝒯_b| ≤ 4v^{−q}r_1^{−1}e^{−2a}|𝒮_t| = 4v^{2A−2q−30}|𝒮_t| if 𝒢' holds, and
𝒯_b = ∅ otherwise. With (4.7) and Lemma 4
     E N(f,g) ≤ Cℓ^{−1}v^{−12}·v^{2A−2q−30}·[T²e^{−2t} + T⁴v^{−60}ℓ] ≤ C[ T³v^{2K−3q−2p−2A−132} + T⁴v^{2A−2q−102} ],
because e^{−2t} = e^8v^{2K−2A} and ℓ^{−1} = c_0^{−1}Tv^{−q−2p−2A−90}. As A = q+52+C_5, the second term is ≤ v. If 2K ≥ 3q+2p+2A+134, the first one is ≤ v. With (4.6) this proves Theorem 1. ∎

*Remarks.* (1) The separatrix may leave D(0,R) only if it is long; by Lemma 2(c) this does not happen before the time T on the good event. (2) All saddles in D(0,1) are treated with the same perturbation g, and the multiplicity is
bounded trivially by v^{−C}. This is harmless, because the gain v^{2A} of the Jacobian e^{2a} is as large as we want. (3) The proof gives a bound
e^{−c(p,q)T} for the separatrices that are alive at the time T, not the expected rate e^{−2T}. For the exponents 8/5 and 7/5 this makes no difference.
(4) *Uniformity in p.* The number p enters only through v^p ≥ 2m e^{a+1} and the exponent 2K−3q−2p−2A−132. So C and v_0 can be chosen independently of p as long as p ≤ L^{10}, with K(p,q) = 2p+2q+A+70.

## 5. Proofs of the corollaries

**Corollary 2.** Let v be small. By Lemma 1 we may assume 𝒢(f,g) for some g. Let γ be a separatrix with life > T = KL. As in Lemma 2(c), γ([0,a]) has a length ≤ (4L·AL)^{1/2} ≤ 2AL, and |F_{0,γ(r)}(0)| = e^{U(γ(r))} > v³ for r ≤ a (for r ≤ 0, U(γ(r)) > U(γ(0))). So
|γ(r)| ≤ r_0 := 2AL+2 for r ≤ a, and |f(z)| ≥ e^{U(z)} ≥ v³ on γ. Let n be the smallest integer ≥ 100r_0², so n ≤ CL². Outside an event of probability ≤ (n+1)e^{−L²} + Σ_{k>n}e^{−2^k} ≤ v we have |ξ_k| ≤ L for k ≤ n and |ξ_k| ≤ 2^{k/2} for k > n. Write f = p_n + ρ_n,
p_n = Σ_{k≤n}ξ_kz^k/√k!. In |z| ≤ r_0+1 we have |ρ_n(z)| ≤ Σ_{k>n}(2(r_0+1)²e/k)^{k/2} ≤ 2^{−n}, since k! ≥ (k/e)^k. As test function take g_0(z) = (z−s)p_n(z). Its Fock norm is at most ‖zp_n‖ + |s|‖p_n‖ ≤ 2(n+1)L. Since g_0/f = (z−s) − (z−s)ρ_n/f,
     N_a(f,γ;g_0) = V_a(γ) − ∫_{−∞}^a e^{−2r}d[((z−s)ρ_n/f)(γ(r))].
By Cauchy's estimate (in discs of radius v⁴ about the points of γ) and |X(γ(r))| ≤ 4v^{−3}ϱe^{βr} (r ≤ 0), |X| ≤ B (r ≥ 0), β > 2, the last integral is ≤ 2^{−n/2}, which is smaller than every power of v if v ≤ v_0(p,q). So
     ν_a ≥ |N_a(f,γ;g_0)|/‖g_0‖ ≥ (|V_a| − 2^{−n/2})/(2(n+1)L) ≥ v^q   if |V_a| ≥ v^{q−1}.
The second formula for V_a is an integration by parts; the boundary term at −∞ vanishes because |γ−s| = O(e^{βr}). Now apply Theorem 1. ∎

**Corollary 3.** Take q = 200, A = A(200), a = AL, and write γ(r) = s+ζ(r), P, P' for the projections as in Lemma 5 (θ = 0), ϱ = v^8.
(1) For r ≤ 0 we have Pζ(r) = σ(r)e_0 with 0 < σ(r) ≤ σ(0) ≤ ϱ, and |P'ζ(r)| ≤ 36v³σ(r) by (4.5). As ⟨ζ(0),e⟩ ≥ ϱ/2, we get ⟨e_0,e⟩ ≥ ½−36v³ ≥ 0.4 and ⟨ζ(r),e⟩ ≥ 0.3σ(r) ≥ 0 for r ≤ 0. For −v³ ≤ r ≤ 0 we have |ζ(r)| ≥ ϱ/e by (4.4), so
⟨ζ(r),e⟩ ≥ ϱ/10. By assumption ⟨ζ(r),e⟩ ≥ 0 for 0 ≤ r ≤ a. Hence ⟨V_a,e⟩ ≥ 2∫_{−v³}^0⟨ζ,e⟩dr ≥ v³ϱ/5 = v^{11}/5 ≥ v^{12}, and Corollary 2 applies.
(2) Let β(r) = arg ζ(r) be nondecreasing (the other case is the same). *A second test function:* g_2(z) = (z−s)(p_n'(z)−conj(s)p_n(z)) with p_n from the proof of Corollary 2; ‖g_2‖ ≤ CL⁴. Up to an error as in that proof, g_2/f is the function h_2 = (z−s)(f'/f−conj(s)) = ζf_s'(ζ)/f_s(ζ), and on γ
h_2 = ζ(conj ζ−conj X) = |ζ|²−ζconj(X) by (F3). Since Im(ζconj X) = −|ζ|²β̇, an integration by parts gives
     Im N_a(f,γ;h_2f) = e^{−2a}|ζ(a)|²β̇(a) + 2∫_{−∞}^a e^{−2r}|ζ|²dβ(r):
*twice the discounted area swept by γ around s.* Both terms are ≥ 0. For 0 ≤ r ≤ a we have |ζ(r)| ≥ v^{12}: this is clear for r ≤ v³, and for r ≥ v³ U(s)−U(γ(r)) ≥ ∫_0^{v³}|X|²du ≥ v³ϱ²/9, while |U−U(s)| ≤ v^{−3}|ζ|² in D(s,v²). Let b = 25L ≤ a. If β(b) ≥ β(0)+1, then Im N_a ≥ 2e^{−2b}v^{24} = 2v^{74},
so ν_a ≥ v^{200}. If β(b) < β(0)+1, then ⟨ζ(r),e⟩ ≥ 0 on [0,b] for e = e^{iβ(0)}, so |V_b| ≥ v^{12} by (1), and |V_a−V_b| ≤ Be^{−2b} = v^{40}; hence |V_a| ≥ v^{13} and Corollary 2 applies. ∎

**Corollary 4.** Theorem 1 remains true if K(p,q) is increased. We may therefore assume that K(p,q) → ∞ for p → ∞.
*(SB) ⇒ (L1).* Let p, q, c be as in (SB), K = K(p,q), c' = min(1,c). For T ≥ 2K put v = e^{−T/(2K)}, so KL = T/2. By Theorem 1 and (SB), the outer probability that some saddle s ∈ D(0,1) has a separatrix with τ(γ) > KL, clock at v^8, is ≤ Cv^{c'} = Ce^{−c'T/(2K)}.
If c_1 = c'/(2K), then e^{−c_1T} ≥ v^8; so a separatrix leaves D(s,e^{−c_1T}) after it has left D(s,v^8), and its remaining life is shorter. This gives (L1) with the constant c_1.
*(L1) ⇒ (SB).* Let c, C be as in (L1), q = 1, and let p be so large that K = K(p,1) ≥ 8/c. Put T = 8L/c. A separatrix leaves D(s,e^{−cT}) = D(s,v^8) at the time r = 0. If τ(γ) > KL ≥ T, the event in (L1) occurs. So the outer probability in (SB) is ≤ Ce^{−cT} = Cv^8 (if T < 1, then v is bounded from below and there is nothing to prove). ∎

**Corollary 5.** By stationarity let z = 0; write a_0 for the zero whose basin contains 0. Let R be large (small R are trivial). Let β = 1/8, let c(β) be the constant of [NSV], Theorem 4.3, and put M = R^{2/5}. We use the following facts from [NSV] in the form of
`targets/neighbour-tail-upper/constructor_A.md`, Section 3. Outside an event of outer probability ≤ C exp(−cR^{8/5}):
 (1) no gradient curve joins ∂Q(0,ϱ') with ∂Q(0,2ϱ') for ϱ' = R², 2R², 4R², 8R², where Q(0,ϱ') is the square of side 2ϱ' ([NSV] Theorem 1.4; probability ≤ C exp(−cR²));
 (2) U ≤ M in D(0,R³) ([NSV] Lemma 4.1; probability ≤ CR⁶exp(−ce^{2M}));
 (3) every curve in D(0,R³) of diameter ≥ βR contains a point with U ≥ −M ([NSV] Theorem 4.3 with ϱ = R; probability ≤ exp(−c(β)RM^{3/2}) = exp(−c(β)R^{8/5})).
Let D_0 ≥ R. By (F1) and [NSV]/[Iva] (`neighbour-tail-upper`, fact (F1)), b is a neighbour of a_0 if and only if some saddle s has one descending separatrix ending at a_0 and one ending at b. Take any such b with |b−a_0| ≥ R and any such s. By (1), a_0 ∈ Q(0,2R²), then s ∈ Q(0,4R²), then
b ∈ Q(0,8R²), and both separatrices of s lie in Q(0,16R²) ⊂ D(0,R³). Let e ∈ {a_0,b} be a zero with |s−e| ≥ R/2, and let γ be the separatrix of s that ends at e, with the clock at v^8 < 1. Let w = γ(0), so |w−e| ≥ R/2−1 ≥ 3R/8. Let q' be the first point of γ after w with U(q') ≤ −M (U → −∞ at e). After q', U < −M on γ, so by (3)
|q'−e| ≤ βR and |w−q'| ≥ R/4; in particular q' ≠ w and U(q') = −M. If t is the time from w to q', then by Cauchy–Schwarz and (2)
     R/4 ≤ ∫|X|dr ≤ (t·∫|X|²dr)^{1/2} = (t(U(w)−U(q')))^{1/2} ≤ (2Mt)^{1/2},   so   τ(γ) > t ≥ R²/(32M) = R^{8/5}/32.
Now let p, q be given, K = K(p,q), and v = exp(−R^{8/5}/(32K)). Then τ(γ) > KL, which is (iii) of Theorem 1. The conditions (i)–(iii) are invariant under the Fock translations f ↦ f_w, g ↦ g_w (g_w/f_w is the translate of g/f, and g ↦ g_w preserves the law of g). So we may apply Theorem 1 in
≤ CR⁴ unit discs that cover Q(0,4R²): outside an event of outer probability ≤ CR⁴v ≤ C exp(−cR^{8/5}) no saddle in Q(0,4R²) has a separatrix with (i), (ii) and (iii). So γ violates (i) or (ii). This is (b). If (SB) holds with these p, q, then outside a further event of outer probability
≤ CR⁴v^c there is no saddle in Q(0,4R²) with a separatrix that satisfies (iii) and violates (i) or (ii). So D_0 < R outside an event of outer probability ≤ C exp(−cR^{8/5}). This is (a). ∎

**Corollary 6.** We may assume that L is large. Let v = e^{−L}, M = C_2L with C_2 so large that Lemma 6 gives P*(𝒢_*^c) ≤ Ce^{−L}, and K_* = C_1M² (the number K of Lemma 7). Let γ be as in the corollary, T = L^7. By Lemma 7, |DX| ≤ K_*² at γ(r) for r ≤ T, so on the event 𝒢 of 4.1
     |∇U(γ(r))| ≥ |∇U(γ(0))|e^{−K_*²r} ≥ v^8e^{−K_*²AL} ≥ v^p  for 0 ≤ r ≤ AL,  p = 8+AK_*² ≤ CL⁴, A = A(1).
So hypothesis (i) of Theorem 1 holds, (ii) holds with q = 1, and K(p,1)L ≤ CL⁵ ≤ T. By Remark (4) in 4.6 the constants are uniform. ∎

## 6. Proof of Theorem 2

**6.0. Conventions.** We prove the theorem with c_0 = 1/1000. N is large, M = N^{1/1000}, K = C_1M² with a large absolute constant C_1. So any fixed power of K, M that occurs below is ≤ N^{1/20}. ϱ_0 = N^{−1/2}, d = N^{11}, n = ⌈N^{100}⌉, and
t = N^{1000}, so t ≥ n^5. Constants C are absolute, and inequalities are meant for N ≥ N_0. If s = s_1 or |s−s_1| < 3ϱ_0 there is nothing to do, see Lemma 9(iii). We may assume that r_1 is the time at which γ enters D(s_1,ϱ_0) for the last time before r_2, so |γ(r_1)−s_1| = ϱ_0.

**6.1. The good event.** 𝒢_*(f):
 (g1) |f_w(ζ)| ≤ M for |w| ≤ 2M, |ζ| ≤ 8, and |ξ_k| ≤ M2^{k/2} for all k ≥ 0;
 (g2) every connected set E ⊂ D(0,2M) with diam E ≥ 1/4 contains a point with U > −M;
 (g3) no gradient curve meets both D(0,1) and ∂D(0,M);
 (g4) every critical point s ∈ D(0,2) of U satisfies ||F(s)|−1| ≥ e^{−M}.

> **Lemma 6.** P*(𝒢_*(f)^c) ≤ Ce^{−cM}.

*Proof.* (g1): Gaussian tails, CM²e^{−cM²} + Σ_k exp(−M²2^k). (g3): [NSV] Theorem 1.4. (g4): by the Rice formula (proof of Lemma 1) the expected number of critical points in D(0,2) with ||F|−1| ≤ e^{−M} is ≤ Ce^{−2M}. (g2): assume (g1), and let U ≤ −M on a connected set E ⊂ D(0,2M) with diam E ≥ 1/4.
Take a point w_0 of a net with CM² points and |w_0−e| ≤ 1/100 for some e ∈ E. By (F3) |f_{w_0}| ≤ e^{1−M} on (E−w_0) ∩ D(0,1), and |f_{w_0}| ≤ M in D(0,1). The set (E−w_0) contains a connected set that joins D(0,1/100) to ∂D(0,1/10), so its harmonic measure in D(0,1), seen from the points of D(0,1/20), is at least an
absolute constant ω_0 > 0. By the two-constants theorem |f_{w_0}| ≤ e^{−ω_0M/2} in D(0,1/20). So the coefficients ξ_k of f_{w_0} satisfy |ξ_k| ≤ (k!)^{1/2}20^ke^{−ω_0M/2} ≤ e^{−ω_0M/4} for k ≤ cM/log M. For fixed w_0 this has the probability ≤ exp(−cM²/log M). Sum over the net. ∎

**6.2. Local bounds along the curve.**

> **Lemma 7.** Let 𝒢_*(f) hold, let γ be a descending separatrix of a saddle s ∈ D(0,1), −∞ ≤ r < τ(γ), diam γ([r,τ(γ))) ≥ 1/2, and w = γ(r) (w = s if r = −∞). Then |f_w(ζ)| ≥ ½|f_w(0)| for |ζ| ≤ 2/K, and |X| ≤ K, |D^jX| ≤ K^{j+1} (j = 1,2,3) in D(w,1/K).
> The same holds for w = s_1 in the situation of Theorem 2.

*Proof.* By (g3) γ ⊂ D(0,M). Let E be the closure of γ([r,τ(γ))). It is connected, U ≤ U(w) on E, and diam E ≥ 1/2, so U(w) > −M by (g2). The function v(ζ) = log|f_w(ζ)/f_w(0)| is subharmonic, and by (F3) v(ζ) = U(w+ζ)−U(w)+|ζ|²/2. So v ≤ 1 on (E−w) ∩ D(0,1/4), and v ≤ log M + M ≤ 2M in D(0,1/4). E−w contains 0 and a point outside
D(0,1/4). By the projection theorem of Beurling and Nevanlinna, the harmonic measure of ∂D(0,1/4) with respect to D(0,1/4)∖(E−w) at the point ζ is ≤ 3|ζ|^{1/2}. So v(ζ) ≤ 1+6M|ζ|^{1/2} ≤ 2 for |ζ| ≤ (6M)^{−2}. *This is the main point: near w the function |f_w| is at most e²|f_w(0)|.* By Cauchy's estimates |f_w'| ≤ CM²|f_w(0)| for
|ζ| ≤ (6M)^{−2}/2, so |f_w| ≥ ½|f_w(0)| for |ζ| ≤ 2/K, if C_1 is large. In D(0,2/K) the function f_w'/f_w is analytic and ≤ CM², and Cauchy's estimates for its derivatives give the bounds for X = ζ − conj(f_w'/f_w). Finally |s_1−γ(r_2)| ≤ e^{−t}, and by (c) the lemma holds with 3/K instead of 1/K at w = γ(r_2) (change C_1). ∎

**6.3. The curve meets short orthogonal segments only once.** From now on 𝒢_*(f) holds, and s, γ, s_1, r_1, r_2 are as in Theorem 2. By (c) and Lemma 7 the bounds |X| ≤ K, |DX| ≤ K², |D²X| ≤ K³ hold in the discs of radius 1/K about γ(r), −∞ ≤ r ≤ r_2, and about s_1. In particular |d/dr log|X(γ(r))|| ≤ K².

> **Lemma 8.** (i) Let r ∈ (−∞,r_2), z = γ(r), x = |X(z)|, and let Σ_z be the segment with centre z and half-length x/(20K²) that is orthogonal to X(z). Then γ((−∞,r_2]) ∩ Σ_z = {z}.
> (ii) r_1 ≤ N³.

*Proof.* (i) On Σ_z we have |X−X(z)| ≤ K²|·−z| ≤ x/20. The derivative of U along Σ_z is −⟨X,e⟩ with a unit vector e ⟂ X(z), so it is at most K²|·−z|. Hence |U(z')−U(z)| ≤ K²|z'−z|²/2 ≤ x²/(800K²) for z' ∈ Σ_z. Suppose that γ(r') ∈ Σ_z, r' ≠ r, and let ρ < ρ' be the two times r, r'. Let z_a = γ(ρ), so |X(z_a)| ≥ 19x/20. For
ρ ≤ u ≤ ρ+1/(4K²), X(γ(u)) differs from X(z_a) by at most (e^{1/4}−1)|X(z_a)| ≤ 0.29|X(z_a)|. So the component of X(γ(u)) in the direction X(z) is positive and |X(γ(u))| ≥ 0.6x: the curve moves away from the line that contains Σ_z, and ρ' ≥ ρ+1/(4K²). It follows that U(z)−U(z') has the absolute value ≥ ∫_ρ^{ρ'}|X|²du ≥ 0.36x²/(4K²) > x²/(800K²), a contradiction.
(ii) Let a_N = 1/(100NK²). Let Q be a square of side a_N that meets γ([0,r_1]), let r be the first time in [0,r_1] with z = γ(r) ∈ Q, and let u ∈ [0,r_1], γ(u) ∈ Q. By (a) x = |X(z)| ≥ 1/N, so |γ(u)−z| ≤ 2^{1/2}a_N ≤ x/(70K²), and in D(z,x/(20K²)) the field X differs from X(z) by at most x/20. So γ crosses the line of Σ_z at a time u' with |u'−u| ≤ 2a_N/x ≤ 2a_NN, at a point of Σ_z
(u' ≤ r_2, because γ needs more than one unit of time to get from ∂D(s_1,ϱ_0) into D(s_1,e^{−t})). By (i) u' = r. So the total time in [0,r_1] that γ spends in Q is ≤ 4a_NN. D(0,M) is covered by CM²a_N^{−2} squares, so r_1 ≤ CM²a_N^{−1}N ≤ N³. ∎

**6.4. The two ends of the curve.** Let λ = 1+|F(s)| ≥ 2 and let λ_1 = 1+|F(s_1)| ≥ 2, −λ_1' = 1−|F(s_1)|, so N^{−1/20} ≤ λ_1' ≤ K².

> **Lemma 9.** (i) As long as |γ(r)−s| ≤ 10ϱ_0, d|γ−s|/dr ≥ (3/2)|γ−s|. So |γ(r)−s| ≤ ϱ_0e^{3r/2} for r ≤ 0, |X(γ(r))| ≥ |γ(r)−s| there, and γ reaches ∂D(s,3ϱ_0) before the time 1.
> (ii) Let W be the branch of the stable manifold of s_1 on the side from which γ arrives, let e_a be the unit vector tangent to W at s_1 that points in the direction of arrival, and put z = s_1 − xe_a + y·ie_a. In D(s_1,2ϱ_0), W is a graph y = ψ(x), 0 < x, with |ψ(x)| ≤ K³x², |ψ'| ≤ N^{−1/4}, and on W
>   ẋ = −λ_1'x(1+O(N^{−1/4})),  X/|X| = e_a(1+O(N^{−1/4})),  |X(z)| ≥ λ_1'|z−s_1|/2 for all z ∈ D(s_1,2ϱ_0).
>   The distance between γ(r_1) and W is ≤ 4e^{−t}.
> (iii) |s−s_1| ≥ 3ϱ_0, and γ reaches ∂D(s,3ϱ_0) before the time r_1.

*Proof.* (i) Let u_1, u_2 be the components of u = γ−s in the unstable and in the other eigendirection of DX(s). X = DX(s)u+E, |E| ≤ K³|u|². For r → −∞, u_2/u_1 → 0. As long as |u_2| ≤ |u_1|/10 and |u| ≤ 10ϱ_0, d/dr|u_2/u_1| ≤ −2|u_2/u_1| + 3K³|u|, because the eigenvalues differ by at least 2. So |u_2/u_1| ≤ 15K³ϱ_0 < 1/10, and ⟨X,u⟩ ≥ 2u_1² − K²u_2² − K³|u|³ ≥ (3/2)|u|².
(ii) The existence of W and of ψ near 0 is the stable manifold theorem. On W, y(r) = −∫_r^∞ e^{−λ_1(u−r)}E_y du with |E_y| ≤ K³(x²+y²), and x decreases, so |ψ(x)| ≤ K³x² as long as K³x is small; this continues ψ to 0 < x ≤ 2ϱ_0. On W, |X_y| ≤ λ_1|ψ|+2K³x² ≤ 3K^5x² and X_x = −λ_1'x+O(K³x²), where K^5x/λ_1' ≤ N^{−1/4}/10. This gives the slope and the
formulas for ẋ and X/|X|. The bound for |X(z)| follows from DX(z) = DX(s_1)+O(K³ϱ_0). The difference η = y−ψ(x) along γ satisfies η̇ = (λ_1+O(N^{−1/4}))η in D(s_1,2ϱ_0). So |η(r_1)| ≤ |η(r_2)| ≤ 2e^{−t}.
(iii) In D(s_1,3ϱ_0) DX differs from the matrix DX(s_1) by ≤ 3K³ϱ_0 < N^{−1/20}/2. So X is injective there and s_1 is the only critical point. If s = s_1, then γ would return to D(s,e^{−t}) at the time r_2, although U(γ(r_2)) ≤ U(s) − ∫_0^{1/(4K^2)}|X|²dr ≤ U(s) − N^{−2}; but |U−U(s)| ≤ K²e^{−2t} in D(s,e^{−t}). For the second statement note that r_2−r_1 ≥ (t−log N)/K² > 2 and that γ leaves D(s,10ϱ_0) before the time 1.6, by (i).
If γ(r) ∈ D(s,3ϱ_0) for all r ≤ r_1, then γ leaves D(s,10ϱ_0) in the time interval [r_1,r_2], in which it lies in D(s_1,ϱ_0). So |s−s_1| ≥ 9ϱ_0 and |γ(r_1)−s| ≥ 8ϱ_0, a contradiction. ∎

**6.5. The connecting curve and its two variations.** Let z_1 = γ(r_1), e_Σ = iX(z_1)/|X(z_1)|, and let Σ be the segment Σ_{z_1} of Lemma 8. W meets Σ in exactly one point W_0, |W_0−z_1| ≤ 8e^{−t}. Let W(r), r ≥ r_1, be the trajectory with W(r_1) = W_0; it tends to s_1. Put
     Γ(r) = γ(r) for r < r_1,   Γ(r) = W(r) for r ≥ r_1.
Γ is a trajectory from s to s_1 with a jump of size ≤ 8e^{−t} at r_1. Lemma 8(i) holds for Γ in the following form: if z = Γ(r), |X(z)| ≥ e^{−t/4} and Γ(r') ∈ Σ_z, then |r'−r| ≤ e^{−t}. (Same proof: the jump changes U by ≤ 8Ke^{−t} and the component in the direction X(z) by
O(K²e^{−2t}/|X(z)|+K²e^{−t}|r'−r|), which is less than the progress 0.6|X(z)||r'−r| of the curve if |r'−r| ≥ e^{−t}.) So only one strand of Γ crosses Σ_z.
Let h = g/f, g entire. Assume h(s) = h'(s) = 0. We define V = V_h by
     V(r) = ∫_{−∞}^r e^{−2u}d[h(γ(u))] for r < r_1,    V(r) = −∫_r^∞ e^{−2u}d[h(W(u))] for r ≥ r_1,
     𝔫(h) = V(r_1−0) − V(r_1),    𝔮(h) = −4 ∫_{−∞}^{∞} e^{2r}|X|^{−2} [Im(conj(V)V̇) + |V|²α̇] dr,   α = arg X(Γ(r)).      (6.1)
(The second bracket is |V|²d arg(VX). The integrals converge by the estimates in 6.7.)
Consider the family f_θ = f+θg, θ real and small. Let s_θ, γ_θ, s_{1,θ}, W_θ be the continuations of s, γ, s_1, W, and let φ(θ) be the difference of the coordinates (along e_Σ) of the points where γ_θ and W_θ cross Σ. So φ(θ) = 0 means that γ_θ runs into s_{1,θ}, and |φ(0)| ≤ 8e^{−t}.

> **Lemma 10.** Let D = |X(z_1)| and let H ≥ 1 be a bound for |h|, |h'|, |h''| in the discs of radius e^{−3M} about the points of Γ. Then
>   De^{−2r_1}φ'(0) = Im 𝔫(h) + O(e^{−t/2}H),
>   De^{−2r_1}(φ''(0;h)+φ''(0;ih)) = 𝔮(h) + O((e^{−t/2}+|𝔫(h)|)e^{N^4}H²),
> where φ(θ;h), φ(θ;ih) belong to the families f+θg and f+θig.

*Proof.* We parametrize γ_θ and W_θ so that they cross Σ at the time r_1. Let ξ = ∂_θγ_θ or ∂_θW_θ at θ = 0, x = X, ξ = (κ+iω)x with real κ, ω. As in 4.3, ξ' = DXξ − conj(h'), and (4.1), (4.2) give, with V = V_h,
     x∧ξ = ω|x|² = e^{2r}Im V,     κ̇ = 2ωα̇ − e^{2r}|x|^{−2}Re V̇.                        (6.2)
(On γ this is (4.3). On W the function e^{−2r}x∧ξ has the derivative Im V̇ and tends to 0 for r → ∞. For the second formula take the inner product of (4.1) with x and use ⟨DX(ix)−iDXx,x⟩ = 2⟨ẋ,ix⟩ = 2|x|²α̇ and h'x = e^{2r}V̇.) At r = r_1 the vector ξ is a multiple of e_Σ. So κ(r_1) = 0 on γ, and κ(r_1) = O(e^{−t/2}H) on W. If the coordinate of the crossing point is
ς(θ), then ς'(θ) = (x∧ξ)/(X_θ∧e_Σ). This gives the first formula.
For the second one, ∂_θ(g/f_θ) = −h². Write V = p+iq. On γ, since κ+iω = ξ/x and V̇ = e^{−2r}h'x,
     ∂_θV_θ(r_1) = ∫_{−∞}^{r_1}e^{−2r}d[h'ξ−h²] = [(κ+iω)V̇](r_1) + 2∫_{−∞}^{r_1}(κ+iω)V̇dr − V_{h²}(r_1−0).
(At −∞: h = O(|z−s|²), so s_θ = s, ξ/x = O(1+|r|), and V, V̇ = O(e^{−2r}|γ−s|²) = O(e^{r}) by Lemma 9(i); so (κ+iω)V̇ and κq tend to 0.) The imaginary part of the integrand is κq̇+ωṗ. By (6.2), ∫κq̇ = [κq]−∫κ̇q = [κq] − ∫2ωqα̇ + ∫e^{2r}|x|^{−2}ṗq, and ω = e^{2r}q/|x|². Since κ(r_1) = 0 we obtain
     ∂_θIm V_θ(r_1−0) = (ωṗ)(r_1−0) + 4∫_{−∞}^{r_1}e^{2r}|x|^{−2}(qṗ−q²α̇)dr − Im V_{h²}(r_1−0).
On W the same computation with V(r_1) = −∫_{r_1}^∞ gives, up to O(e^{−t/2}e^{N^4}H²), ∂_θIm V_θ(r_1) = (ωṗ)(r_1) − 4∫_{r_1}^∞e^{2r}|x|^{−2}(qṗ−q²α̇)dr − Im V_{h²}(r_1). (At +∞: |V| = O(e^{−2r}|x|), κ = O(1/|x|), so κq → 0.) The terms (ωṗ)(r_1±0) differ by O((|𝔫(h)|+e^{−t/2})e^{N^4}H²). So
     ∂_θ[Im V_θ(r_1−0)−Im V_θ(r_1)] = 4∫_{−∞}^∞e^{2r}|x|^{−2}(qṗ−q²α̇)dr − Im 𝔫(h²) + O((|𝔫(h)|+e^{−t/2})e^{N^4}H²).
When ς' is differentiated, the derivative of the denominator X_θ∧e_Σ gives a term that is the same for γ and W up to the same error, multiplied by the difference Im 𝔫(h)+…. So De^{−2r_1}φ''(0;h) is given by the right-hand side. For ih instead of h, (p,q) is replaced by (−q,p) and h² by −h². The sum is
4∫e^{2r}|x|^{−2}(qṗ−pq̇−(p²+q²)α̇)dr = 𝔮(h), up to the error. ∎

*Check.* The identity was tested numerically for curves up to a fixed section (`code_A/check_second_variation.py`): finite differences and formula agree to 3–5 digits.

> **Lemma 11 (regular dependence).** Let g be entire with |g_w(ζ)| ≤ M for |w| ≤ 2M, |ζ| ≤ 8, and let F_θ = cos θ·f + sin θ·g. Then s, γ (up to Σ), s_1 and W ∩ Σ have continuations s_θ, γ_θ, s_{1,θ}, W_θ ∩ Σ for |θ| ≤ ℓ_1 := exp(−N⁴/2), and the function φ(θ) extends to an analytic function in the complex disc |θ| ≤ ℓ_1, bounded by 1.
> So |φ^{(j)}(θ)| ≤ e^{4N⁴}, j = 1,2,3, for real |θ| ≤ ℓ_1/2. The same holds for the families f+θg.

*Proof.* We complexify. Replace (z, conj z) by (z,z*) ∈ ℂ², and conj(F_θ) by F_θ^#(z*) = conj(F_{conj θ}(conj z*)), which is analytic in θ. The equation dz/dr = X_θ(z) becomes dz/dr = z − (F_θ^#)'(z*)/F_θ^#(z*), dz*/dr = z* − F_θ'(z)/F_θ(z). On 𝒢_*(f), |f_w(0)| = e^{U(w)} ≥ e^{−M} for w on γ((−∞,r_2]) (proof of Lemma 7), so
the right-hand side is analytic in (z,z*,θ), its derivatives of order ≤ 2 are bounded by K⁴ in the 1/(2K)-neighbourhoods of the points of Γ for |θ| ≤ e^{−3M}, and its θ-derivative is bounded by e^{3M}. *Near s:* by (g4) and the implicit function theorem s_θ is analytic for |θ| ≤ e^{−6M}. In D(s,ϱ_0) the unstable manifold is obtained from the integral
equation 𝒯 of 4.5 with the weight e^{r}, i.e. β = 1. Since λ−β ≥ 1 and β+λ' ≥ 1, the contraction constant is ≤ CK³ϱ_0 < ½ without any lower bound for λ'. The fixed point is analytic in the parameters (for complex θ one starts at a fixed value of the unstable coordinate, with e_θ := P_θe_0 instead of a unit vector; φ is defined by the crossing with Σ and does not depend on this choice). *Along γ:* the time from ∂D(s,ϱ_0) to Σ is ≤ N³ by Lemma 8, so by Gronwall's lemma the solution with parameter θ stays within e^{4K²N³+8M}|θ| ≤ e^{−N^{3}} of γ
(for |θ| ≤ ℓ_1), and it crosses the complexified line of Σ transversally, because |X| ≥ 1/N. *Near s_1:* s_{1,θ} is analytic, because |F(s_1)|−1 ≥ N^{−1/20}. The stable manifold in D(s_1,2ϱ_0) is the fixed point of the corresponding integral equation for r ≥ r_1 with the weight e^{−λ_1'(r−r_1)/2}; the contraction constant is ≤ CK³ϱ_0/λ_1' < ½. It
meets the line of Σ transversally. So φ is analytic and small. The bounds for the derivatives are Cauchy's estimates. ∎

**6.6. Choice of the test function.** For p ∈ 𝒫 := D(s,ϱ_0/10) put
     J_p(r) = n log|Γ(r)−p| − r  (r ≥ 0),    Ψ(p) = max_{r ≥ 0}J_p(r).
The maximum exists (J_p → −∞), where both one-sided limits at the jump r_1 are admitted, and Ψ(p) ≥ n log(2.9ϱ_0)−1 by Lemma 9(i), (iii). As |Γ−p| ≤ 2M, all r with J_p(r) ≥ Ψ(p)−d satisfy r ≤ n log N and |Γ(r)−p| ≥ 2.8ϱ_0. We call them *d-maximal*. Let w = 10³M²ϱ_0^{−1}(d/n)^{1/2}, so w ≤ N^{−40}.

> **Lemma 12.** There is p ∈ 𝒫 such that (i) the points Γ(r), r d-maximal, lie in one disc D(z_*,w), where z_* = Γ(r_*), J_p(r_*) = Ψ(p); (ii) |⟨e_a,s_1−p⟩| ≥ N^{−2}|s_1−p|.

*Proof.* Let 𝓑 be the set of the p ∈ 𝒫 for which there are d-maximal r, r' with |Γ(r)−Γ(r')| ≥ w. For fixed r with |Γ(r)−s| ≥ 2ϱ_0 the function u_r(p) = J_p(r) has in 𝒫 the gradient −n(z−p)/|z−p|², z = Γ(r), and |∇u_r| ≤ n/ϱ_0, |D²u_r| ≤ 2n/ϱ_0². Since the inversion satisfies |a/|a|²−b/|b|²| = |a−b|/(|a||b|), the gradients of u_r and u_{r'} at p ∈ 𝓑
differ by at least δ = nw/(4M²). So for one of the two coordinate directions e the slopes ∂_eu_r, ∂_eu_{r'} differ by at least δ/2^{1/2}. Ψ is the maximum of the functions u_r (in 𝒫 only r with |Γ(r)−s| ≥ 2ϱ_0 matter). Take τ = 4·2^{1/2}d/δ. Then
     Ψ(p+τe)+Ψ(p−τe)−2Ψ(p) ≥ τδ/2^{1/2} − 2d − 2nτ²/ϱ_0² ≥ d,   because nτ²/(ϱ_0²d) = 512dM⁴/(nw²ϱ_0²) = 512·10^{−6}.
For all p this second difference is ≥ −2nτ²/ϱ_0² (semiconvexity), and its integral over a segment I in the direction e is ≤ 2τ²n/ϱ_0, because |∇Ψ| ≤ n/ϱ_0. So the part of I on which it is ≥ d has the length ≤ (2τ²n/ϱ_0+2nτ²|I|/ϱ_0²)/d ≤ 0.002ϱ_0 for |I| ≤ ϱ_0/5. By Fubini's theorem |𝓑| ≤ 0.05|𝒫| (use p ∈ D(s,ϱ_0/10−τ)).
(ii) fails only in a strip of width ≤ 4MN^{−2}, whose intersection with 𝒫 has the area ≤ MN^{−2}ϱ_0 ≤ 0.05|𝒫|. ∎

**6.7. One of the two variations is not small.** Fix p and z_* from Lemma 12. For p' near p let h_{p'}(z) = (z−p')^{2n}(z−s)², and h_♭(z) = (z−p)^n(z−s)².

> **Proposition 13.** At least one of the following holds:
> (S) |𝔫(h_{p'})| ≥ e^{2Ψ(p)−2N^{10}} for some p' with |p'−p| ≤ ϱ_0/(100n);
> (F) |𝔫(h_♭)| ≥ e^{2Ψ(p)−n²/10},  or  |𝔮(h_♭)| ≥ e^{2Ψ(p)}n^{−4}.

We write Ψ for Ψ(p) and J for J_p. **Case S:** there is an r with J(r) ≥ Ψ−d/2 and |X(Γ(r))| < N^{21}/n. **Case F:** |X(Γ(r))| ≥ N^{21}/n for all r with J(r) ≥ Ψ−d/2.

**Case S. The last leg as a Laplace transform.** By (a) the slow time r of Case S is > r_1. By Lemma 9(ii) |Γ(r)−s_1| ≤ 2λ_1'^{−1}N^{21}/n < w. So D(z_*,w) ⊂ D(s_1,3w), where |X| ≤ 4K²w < 1/N, and all d-maximal times are > r_1. On W we use x (Lemma 9) instead of r: r = r(x) decreases and
     r(x)−r(2x) ≤ 2λ_1'^{−1}log 2 ≤ 2N^{1/20}.                                      (6.3)
Let x̃ = s_1−W, so x̃ = xe_a+O(K³x²), W−p = (s_1−p)(1−x̃/(s_1−p)), and put a = Re(e_a/(s_1−p)). By Lemma 12(ii) |a| ≥ N^{−2}/(2M) ≥ N^{−3}, and |s_1−p| ≥ 2.9ϱ_0. For x ≤ N^{−9}
     n log|W−p| = n log|s_1−p| − nax(1+O(N^{−1})).                                 (6.4)
If a < 0, then J at x = N^{−9} would be larger than J at the slow time (where x ≤ N^{22}/n) by at least n|a|N^{−9}/2 − … > d, because x = N^{−9} corresponds to an *earlier* time. This is impossible. So a > 0. Put x_1 = 4d/(na).

*All d-maximal times have x < x_1.* They have x ≤ 4w. Ψ is at least J at the point x = 1/(na), and by (6.3) r(x) ≥ r(1/(na)) − 4N^{1/20}log n for 1/(na) ≤ x ≤ 4w. So (6.4) gives J(r(x)) ≤ Ψ+3+4N^{1/20}log n − nax/2, and this is < Ψ−d for x ≥ x_1.

Let r_0 = r(x_1). As h_{p'}(s) = 0, integration by parts in (6.1) gives
     𝔫(h_{p'}) = 2∫_{−∞}^∞ e^{−2r}h_{p'}(Γ(r))dr + e^{−2r_1}(h_{p'}(z_1)−h_{p'}(W_0)).
Let |p'−p| ≤ ς := ϱ_0/(100n). Then |J_{p'}−J_p| ≤ 1/10 where |Γ−p| ≥ ϱ_0, and |h_{p'}| ≤ (1.1ϱ_0)^{2n}·4M² where |Γ−p| ≤ ϱ_0. Since |h_{p'}|e^{−2r} = |Γ−s|²e^{2J_{p'}(r)}, the times r ∈ [0,r_0] contribute at most n²e^{2Ψ−2d}, the times r ≤ 0 at most (1.2ϱ_0)^{2n} ≤ e^{2Ψ−n/2} (here |Γ−s|² ≤ e^{3r}), and the jump at most (3M)^{2n+2}8K e^{−t}n ≤ e^{2Ψ−n}. So
     𝔫(h_{p'}) = (s_1−p')^{2n}(s_1−s)² F(1/(s_1−p')) + O(n²e^{2Ψ−d}),
     F(Z) = 2∫_{r_0}^∞ e^{−2r}(1−x̃(r)Z)^{2n}((W(r)−s)/(s_1−s))²dr,                              (6.5)
and F is a polynomial in Z. For α > 0 let L(α) = 2∫_{r_0}^∞ e^{−2r−2nαx(r)}dr. With the increasing function ω(x) = e^{−2r(x)}, L(α) = ∫_0^{x_1}e^{−2nαx}dω(x): *the Laplace transform of a positive measure.*

 (1) Let 𝒟 = {Z : Re(e_aZ) > a/2, |Z| < N^{10}}. For x ≤ x_1 and Z ∈ 𝒟 we have n|x̃Z|² ≤ 1/100 and n|x̃−xe_a||Z| ≤ 1/100, as x_1 ≤ 4N^{14}/n. So |F(Z)| ≤ 2L(a/2) in 𝒟, and |F(Z_R)| ≥ L(a)/2 at the point Z_R with e_aZ_R = a.
 (2) L(a/2) ≤ e^{5N^{1/20}}L(a). Indeed, by (6.3) ω(2x) ≤ e^{4N^{1/20}}ω(x) for 2x ≤ x_1. Integrate by parts: L(a/2) = e^{−nax_1}ω(x_1) + ∫_0^{x_1/2}2nae^{−2nax'}ω(2x')dx'. The second term is ≤ e^{4N^{1/20}}L(a), and e^{−nax_1}ω(x_1) = e^{−4d}ω(x_1) ≤ e^{−4d}(8d)^{8N^{1/20}}ω(1/(na)) ≤ L(a), because L(a) ≥ e^{−2}ω(1/(na)).
 (3) |s_1−p|^{2n}L(a) ≥ e^{2Ψ−1}: if x_* ≤ x_1 belongs to r_*, then e^{2Ψ} = |W(r_*)−p|^{2n}ω(x_*) ≤ e|s_1−p|^{2n}e^{−2nax_*}ω(x_*) by the estimates in (1) with Z = 1/(s_1−p), and L(a) ≥ ∫_0^{x_*}e^{−2nax}dω ≥ e^{−2nax_*}ω(x_*).

*Comparison.* Suppose that |𝔫(h_{p'})| ≤ ϵe^{2Ψ} for all p' with |p'−p| ≤ ς. By (6.5), (3) and |s_1−p'|^{2n} ≥ |s_1−p|^{2n}/2, |s_1−s| ≥ 3ϱ_0, we get |F(Z)| ≤ ϵ_1L(a) with ϵ_1 = N²(ϵ+n²e^{−d}) for Z = 1/(s_1−p'). These Z fill a neighbourhood of Z_* = 1/(s_1−p), which contains the disc
B_* = {|Z−Z_*| ≤ ς/(8M²)}. Note Re(e_aZ_*) = a and |Z_*| ≤ N^{1/2}. In the coordinate ζ = e_aZ let ζ_* = a+ib, and let 𝔤(ζ) = log|(ζ−ib)/(ζ−ζ_*)|, a function that is harmonic off ζ_* and vanishes on the line Re ζ = a/2 (ib is the mirror image of ζ_*). We have 𝔤 ≤ 2 log n on ∂B_*, 𝔤 ≤ 4aN^{−10} for |ζ| = N^{10}, and at the real
point 𝔤(a) = ½log(1+a²/b²) ≥ min(1/4,a²/(4N)) ≥ 8aN^{−10}. (If |b| is so small that a ∈ B_*, the conclusion below is trivial.) So the harmonic measure of ∂B_* with respect to 𝒟∖B_*, seen from Z_R, is at least 𝔤(a)/(4 log n) ≥ N^{−8}. By the two-constants theorem, (1) and (2),
     log(L(a)/2) ≤ N^{−8}log(ϵ_1L(a)) + (1−N^{−8})log(2e^{5N^{1/20}}L(a)),   so   log(1/ϵ_1) ≤ N^8(2+5N^{1/20}) ≤ N^9.
As n²e^{−d}N² < e^{−N^9}/2, it follows that ϵ ≥ e^{−2N^9}. This proves (S).

**Case F. High frequency.** We may assume |𝔫(h_♭)| < e^{2Ψ−n²/10}. Write h = h_♭, and
     E(r) = e^{−2r}h(Γ(r)),   y(r) = (h'/h)(Γ)·X = (n/(Γ−p)+2/(Γ−s))X,   so Ė = (y−2)E,  V̇ = yE,  |E| = |Γ−s|²e^{J−r}.
Let 𝒩 = {r ≥ 0: J ≥ Ψ−d/2} and 𝒩' = {r ≥ 0 : J ≥ Ψ−d/4}. On 𝒩, |Γ−p| ≥ 2.8ϱ_0, |Γ−s| ≥ 2ϱ_0, so y = nX(Γ−p)^{−1}(1+O(N/n)) and |y| ≥ N^{20} =: Y. If |Γ(r)−p| ≥ ϱ_0, then |ẏ| ≤ N|y|, by Lemma 7 (|Ẋ| ≤ K²|X|, |X| ≤ K).

*Step 1: Im y has one sign on 𝒩', and |Im y| ≥ (3^{1/2}/2)|y| there.* Let r ∈ 𝒩' and suppose |Re y(r)| ≥ |y(r)|/2. For |u−r| ≤ 1/(10N) we have |y(u)−y(r)| ≤ 0.11|y(r)|, so Re y(u) has the sign of Re y(r) and |Re y(u)| ≥ Y/3. Since J' = Re(nX/(Γ−p))−1 = Re y−1+O(N²/n·|y|), J would exceed Ψ at one of the points r±1/(10N), because Y/(40N) > d. This
is impossible. (r ≥ 1/(10N), because γ needs this time to leave D(s,2ϱ_0).) So |Re y| < |y|/2 on 𝒩'. For the sign let x_* = |X(z_*)|. If x_* ≥ 40K²w, then X differs from X(z_*) in D(z_*,w) by at most x_*/40, and every strand of Γ that meets D(z_*,w) crosses Σ_{z_*} (whose half-length is ≥ 2w). By Lemma 8(i) there is only one such strand; it passes
D(z_*,w) in one direction, and arg y varies on it by ≤ 1/10. If x_* < 40K²w, then |X| < 41K²w < 1/N in D(z_*,w). So the times r ∈ 𝒩 are > r_1, by (a), and |Γ(r)−s_1| ≤ 82K²w/λ_1' < N^{−30}. By Lemma 9(ii) X/|X| = e_a(1+O(N^{−1/4})), and arg y is constant up to O(N^{−1/4}). In both cases Im y has one sign σ on 𝒩'.

*Step 2: a formula for V.* We have |Γ(r)−s| ≥ ϱ_0/(4K²) for r ≥ 0 (for r ≥ 1/(4K²), U(Γ(r)) ≤ U(s)−ϱ_0²/(10K²), and |U−U(s)| ≤ K²|·−s|² near s). Let r_b be the first time ≥ r_1 with |y| ≤ Y/8. On W, |X| = λ_1'x(1+O(N^{−1/4})) decreases up to a factor 1+O(N^{−1/4}), and |W−p| varies by a factor ≤ 2.1. So |y| < Y/2 for r ≥ r_b, and [r_b,∞) ∩ 𝒩 = ∅.
Also r_b ≤ N⁴. On [0,r_1], |y| ≥ n/(4MN) > Y by (a), so |y| ≥ Y/8 on [0,r_b]. Let 𝒜 be [0,r_b] without those maximal intervals of {|Γ−p| < 1.1ϱ_0} that contain a point with |Γ−p| < ϱ_0. There are at most N⁴ such intervals (each has length ≥ 0.1ϱ_0 in space, and Γ([0,r_1]) has length ≤ KN³); they lie in [0,r_1], and on them h and h' are ≤ n²(1.1ϱ_0)^{n−1}, hence negligible:
|E|, |yE| ≤ e^{Ψ−n/2−r}.
For 0 ≤ r ≤ r_b, r ≠ r_1, (6.1) and integration by parts give V(r) = E(r) − 2∫_r^∞E du + (𝔫(h)+e^{−2r_1}(h(W_0)−h(z_1)))1_{r<r_1}. On 𝒜 we write E = Ė/(y−2) and integrate by parts once more; |ẏ/(y−2)²| ≤ 2N/|y|. The end points of 𝒜 and the time r_b are not in 𝒩, and ∫_{r_b}^∞|E| ≤ 9M²e^{Ψ−d/2−r}. The term with 1_{r<r_1} is ≤ e^{Ψ−d−r}: indeed
|𝔫(h)| < e^{2Ψ−n²/10}, Ψ ≤ n log(2M), r < r_1 ≤ N³, and the jump is ≤ e^{−t/2}. So
     V(r) = (1+2/(y(r)−2))E(r)·1_𝒜(r) + R(r),   |R(r)| ≤ 4N∫_{𝒜∩(r,∞)}|E||y|^{−1}du + e^{Ψ−d/3−r}.              (6.6)

*Step 3: the main term.* On 𝒜, by (6.6), Im(conj(V)V̇) = Im(conj(V)yE) = |E|²|y|²|y−2|^{−2}Im y + Im(conj(R)yE). Let 𝔞(r) = |Γ−s|²e^{J}/|X|, so e^{2r}|X|^{−2}|E|² = 𝔞². Put
     𝒲' = ∫_{𝒩'}𝔞²|y|dr.
By Step 1, σ∫_{𝒩'}𝔞²|y|²|y−2|^{−2}Im y dr ≥ 0.8𝒲'. Near r_* we have |J'| ≤ nN, so J ≥ Ψ−1 on an interval of length 1/(nN), and there |Γ−s|⁴ ≥ N^{−2} and |y|/|X|² ≥ n/(4MK) ≥ 1. So 𝒲' ≥ e^{2Ψ}n^{−2}. On [0,r_b] we have |X| ≥ 1/n (because |y| ≥ Y/8 and |y/X| ≤ 3n/ϱ_0 on 𝒜, and by (a) outside 𝒜). Hence ∫_{𝒜∖𝒩'}𝔞²(1+|y|)dr ≤ n⁵e^{2Ψ−d/2}.

*Step 4: the errors on [0,r_b].* (e1) ∫_𝒜e^{2r}|X|^{−2}|R||y||E|dr. Since |y(r)/X(r)|·|X(u)/y(u)| ≤ (3n/ϱ_0)(4M/n) ≤ N for r, u ∈ 𝒜, the first part of R contributes at most
     4N²∬_{r<u; r,u∈𝒜} e^{−(u−r)}𝔞(r)𝔞(u)dudr ≤ 4N²∫_𝒜𝔞²dr ≤ (4N²/Y)𝒲' + n⁶e^{2Ψ−d/2},
by 2𝔞(r)𝔞(u) ≤ 𝔞(r)²+𝔞(u)². The second part contributes ≤ n⁶e^{2Ψ−d/3}.
(e2) ∫_0^{r_b}e^{2r}|X|^{−2}|V|²|α̇|dr, |α̇| ≤ K² ≤ N. By (6.6) |V|² ≤ 3|E|²1_𝒜+3|R|². The first part gives ≤ 3N∫_𝒜𝔞² ≤ (3N/Y)𝒲'+n⁶e^{2Ψ−d/2}. By Cauchy's inequality
     e^{2r}(∫_{𝒜∩(r,∞)}|E||y|^{−1}du)² ≤ ∫_{𝒜∩(r,∞)}e^{−(u−r)}|Γ(u)−s|⁴e^{2J(u)}|y(u)|^{−2}du.
For r < u we have |X(r)|^{−2} ≤ 4N²K²|X(u)|^{−2}: for r ≤ r_1 by (a) and |X(u)| ≤ K, for r > r_1 because |X| decreases on W up to the factor 2. So the second part is ≤ N⁶∫_𝒜𝔞²|y|^{−2}du + n⁶e^{2Ψ−d/2} ≤ N⁶Y^{−3}𝒲' + 2n⁶e^{2Ψ−d/2}.
(e3) On [0,r_b]∖𝒜 the term Im(conj(V)yE) contributes ≤ e^{2Ψ−n/4}.

*Step 5: the ends.* r < 0: with u = γ−s, |u(r')| ≤ |u(r)|e^{−3(r−r')/2} for r' < r ≤ 0, |u| ≤ |X| ≤ K²|u|, |h'| ≤ n²(1.2ϱ_0)^n|u|. So |V|, |V̇| ≤ n³(1.2ϱ_0)^n|u|²e^{−2r}, and the integrand in (6.1) is ≤ n^7(1.2ϱ_0)^{2n}|u|²e^{−2r} ≤ n^7(1.2ϱ_0)^{2n}e^{r}. The contribution is ≤ e^{2Ψ−n}.
r > r_b: |X(u)| ≤ 2|X(r)| for u > r, |h'| ≤ n²|h|, |h| = |W−s|²e^{J+u}, J ≤ Ψ−d/2, and J(u) ≤ Ψ−u/2 for u ≥ 4n log N. So |V|, |V̇| ≤ n³|X(r)|e^{−r}sup_{u≥r}e^{J(u)}, and the contribution is ≤ n^9e^{2Ψ−d}.

Altogether σ·(−𝔮(h)/4) ≥ (0.8−4N²/Y−3N/Y−N⁶/Y³)𝒲' − n^{10}e^{2Ψ−d/3} ≥ 𝒲'/2 − n^{10}e^{2Ψ−d/3} ≥ e^{2Ψ}n^{−3}. This proves (F) and Proposition 13. ∎

**6.8. End of the proof of Theorem 2.** Let f, g be independent GEFs and let 𝒢_{**} be the event that 𝒢_*(f) holds and |g_w(ζ)| ≤ M for |w| ≤ 2M, |ζ| ≤ 8. Its complement has the probability ≤ Ce^{−cM}. Put δ = e^{−2n²}, ℓ = δ^5.

*Step 1: a good direction.* Let f ∈ 𝓕(t), let 𝒢_*(f) hold, and choose s, γ, s_1. φ'(0;g) is a real-linear functional and φ''(0;g) a real quadratic form of g. The functions h of Proposition 13 are products of polynomials that vanish at s of the order 2; hf is not in the Fock space, so we use the Taylor polynomial p_m of f of degree
m = n². By (g1) |f−p_m| ≤ 2^{−m} in D(0,2M), so 𝔫 and 𝔮 change by at most 2^{−m/2} ≤ e^{−n²/3} if h is replaced by hp_m/f; and ‖hp_m‖ ≤ e^{n²/2}, since ‖p_m‖ ≤ 2M2^{m/2} and a multiplication by z−p' multiplies the norm of a polynomial of degree ≤ 2n² by at most 2n. As Ψ ≥ −n log N, Proposition 13 and Lemma 10 (where D ≤ K, r_1 ≥ 0, and
the errors are ≤ e^{2Ψ−n²/20}) give a function g_1 of Fock norm 1 (hp_m or i·hp_m, normalized; φ'' is quadratic, so the normalization costs a factor ≤ e^{n²}) with
     |φ'(0;g_1)| ≥ δ²   or   |φ''(0;g_1)| ≥ δ².
Write g = xg_1+g' with x = Re⟨g,g_1⟩. Then x is a real Gaussian variable of variance 1/2, independent of g'. For given g', φ'(0;g) = xφ'(0;g_1)+c' and φ''(0;g) = x²φ''(0;g_1)+c''x+c'''. A quadratic polynomial with the leading coefficient A satisfies |·| ≤ η only on a set of length ≤ 4(η/|A|)^{1/2}. So
     P_g{ max(|φ'(0;g)|,|φ''(0;g)|) < δ⁴ } ≤ Cδ.
*Step 2: rotation.* Let F_θ, G_θ be as in (F4) and let φ(θ) belong to the family F_θ. Then φ'(0) = φ'(0;g) and φ''(0) = φ''(0;g)−φ'(0;f) = φ''(0;g), because f+θf has the same flow as f. Let 𝓗 be the set of the pairs (f,g) such that 𝒢_{**} holds and there are s, γ, s_1 as in 𝓕(t) with max(|φ'(0)|,|φ''(0)|) ≥ δ⁴. By Step 1 and Fubini's theorem (measurability as in 4.6)
     P*(𝓕(t)) ≤ Ce^{−cM} + 2P(𝓗),     P(𝓗) = ℓ^{−1}E|{θ ∈ [0,ℓ] : (F_θ,G_θ) ∈ 𝓗}|.
By (g4) and Lemma 7 the relevant saddles s ∈ D(0,1) have mutual distances ≥ e^{−2M}, and by the proof of Lemma 9(iii) the relevant saddles s_1 ∈ D(0,2M) have mutual distances ≥ ϱ_0. So the triples (s_θ,γ_θ,s_{1,θ}), θ ∈ [0,ℓ], belong to at most e^{5M} continuous families (Lemma 11). Consider one family, let 𝒯 be the set of the θ ∈ [0,ℓ] for which it is
as in 𝓗, let θ_0 ∈ 𝒯, and let φ be the function of 6.5 for the pair (F_{θ_0},G_{θ_0}), with the section Σ that belongs to θ_0. *Claim:* |φ(θ−θ_0)| ≤ e^{−t/2} for all θ ∈ 𝒯.
Here it is used that the *first* close approach is considered. Let r_1(θ) be the time r_1 for F_θ, and let θ, θ_0 ∈ 𝒯, r_1(θ_0) ≤ r_1(θ) (otherwise exchange the roles; the sections for θ and θ_0 are then as close to each other as the curves). By Gronwall's lemma |γ_θ−γ_{θ_0}| ≤ e^{−n²} up to the time r_1(θ_0)+N. The curve γ_{θ_0} follows W, so
|∇U_θ(γ_θ(r'))| < 1/N at some time r' ≤ r_1(θ_0)+CN^{1/20}log N; by (a) for θ, r_1(θ) < r'. Between r_1(θ_0)+e^{−n²/2} and r' the curve γ_θ lies inside D(s_{1,θ},ϱ_0). Since γ_θ enters this disc at the time r_1(θ), |r_1(θ)−r_1(θ_0)| ≤ e^{−n²/2}. So the approach that belongs to θ is the same passage as the one of θ_0,
and by Lemma 9(ii) for F_θ the offset at Σ is ≤ e^{K²}·4e^{−t}·N ≤ e^{−t/2}. On the other hand |φ'''| ≤ e^{4N⁴} and ℓe^{4N⁴} ≤ δ⁴/8. So on
[−ℓ,ℓ] either |φ''| ≥ δ⁴/2, or |φ'| ≥ δ⁴/2. In both cases |𝒯| ≤ |{|φ| ≤ e^{−t/2}}| ≤ 16(e^{−t/2}δ^{−4})^{1/2} (δ and e^{−t/2}/δ⁴ are small). Therefore
     P(𝓗) ≤ ℓ^{−1}e^{5M}·16e^{−t/4}δ^{−2} ≤ 16 exp(14n²+5M−t/4) ≤ e^{−t/8},
because t ≥ n^5. As M = t^{10^{−6}}, Theorem 2 follows. ∎

## 7. Theorem 3: all macroscopic separatrices
**7.0. Conventions.** C, c are absolute constants. M is large, K = C_1M² is the constant of Lemma 7, ϱ_0 = K^{−5}, η = K^{−20}, m_0 = K^{44}. Let 1 ≪ C_1' ≪ C_2' ≪ … ≪ C_6' be absolute constants, each of them a sufficiently large multiple of the preceding one, and put
     Y_0 = K^{C_1'},  L_1 = K^{C_2'}/Λ,  D_1 = K^{C_3'},  m = K^{C_4'},  Λ = K^{C_5'},  T = K^{C_6'},  Δ = T/K^{60},  G = e^{Δ/100}.                (7.1)
So every quantity of the form e^{CM}, e^{m_0}, T^C, exp(Λ^C) with a fixed C ≤ 10 is ≤ G^{1/1000} (for this C_6' ≥ 10C_5'+61 is needed; C_j' = 400·25^{j−1} is a possible choice). We also use D_1 ≤ m/100, m ≥ K^{1000}Y_0², Λ ≥ m^{20}K^{1000}. 𝒢_* is the event of 6.1. By Lemma 6 it is enough to bound the outer probability of the event 𝓕_3 that f ∈ 𝒢_* and that some saddle s ∈ D(0,1) has a separatrix γ, *clock at ϱ_0*,
with diam γ([T,τ(γ))) ≥ 1/2, by e^{−Δ/4}. (The proof of Lemma 9(i) uses only that K³|γ−s| is small; so it holds here for |γ−s| ≤ 100ϱ_0 = 100K^{−5}. By Lemma 9(i) a separatrix needs at most the time T^{c_3} from the distance exp(−T^{c_3}) to the distance ϱ_0; so the change of the clock replaces T by at least T/2, which does not matter. As M is a small power of T, Theorem 3 follows.) By Lemma 7, for r ≤ T and w = γ(r),
     |f_w(ζ)| ≥ ½|f_w(0)| for |ζ| ≤ 2/K,   |X| ≤ K, |D^jX| ≤ K^{j+1}, j = 1,2,3, in D(w,1/K),   U(w) ≥ −M,   γ ⊂ D(0,M).                              (7.2)
In particular |F| ≤ 2K², |F'| ≤ K³ there. All estimates below have room; they remain true if the bounds (7.2) hold with the constants doubled, and this will be used for functions close to f.

**7.1. Slow motion.** For 0 ≤ r ≤ T put x(r) = |X(γ(r))|, α = arg X(γ(r)), and
     c(r) = F(γ(r))e^{2iα(r)} = c_R+ic_I,     ρ(r) = r − log x(r).
Since DX(X) = X−conj(FX) = X(1−conj(c)), we have *exactly*
     x'/x = 1−c_R,   α' = c_I,   ρ' = c_R,   c' = 2i c c_I + F'(γ)X e^{2iα}.                                        (7.3)
So c_R' = −2c_I²+O(K³x), c_I' = 2c_Rc_I+O(K³x). The number e^{−2ρ(r)} = e^{−2r}x² is the flux offset, in the units of the time 0, at which a neighbouring trajectory leaves the route of γ at the time r.

> **Lemma 14.** (i) |c(r)| ≥ 1−3K^{3/2}x(r)^{1/2} for 0 ≤ r ≤ T.
> (ii) Let I be an interval on which x ≤ 20η. Where |c_R| ≤ ½, c_R' ≤ −1. So c_R has at most one zero t in I; c_R > 0 before t and c_R < 0 after t; c_R ≥ ½ at the times ≤ t−1 of I, c_R ≤ −½ at the times ≥ t+1 of I. We call t a *stop*.
> (iii) If c_R ≥ ½ on [r,r_1] ⊂ I, then |c_I(r)| ≤ 2K²e^{−(r_1−r)}+CK³x(r) and x'/x ≤ CK^{3/2}x^{1/2}+c_I² at r. If t is the stop of I and r ∈ I, r ≥ t, then x'/x ≥ 1 on [t,r], and ∫_t^r(1+c_R)^+du ≤ 1.
> (iv) Call *slow interval* a maximal subinterval of [0,T] on which x ≤ 2η and which contains a point with x ≤ η. There are at most m_0 slow intervals, and the complement of their union has the length ≤ K^{41}. A slow interval starts at a time > 0 with c_R ≥ 1; if it has no stop, then c_R > 0 on it, and c_R ≥ ½ except in its last unit of time.

*Proof.* (i) Let z = γ(r), μ = 1−|F(z)| > 0 and suppose μ² > 8K³x. The eigenvalues of DX(z) are ≥ μ, and DX ≥ μ/2 in the disc D(z,μ/(2K³)). As long as the backward trajectory from z stays in this disc, |X| decreases backward at least like e^{−μt/2}. So its length is ≤ 2x/μ < μ/(4K³), it stays in the disc for all times,
and it converges to a critical point with DX ≥ μ/2, a local maximum. But it converges to the saddle s. So μ² ≤ 8K³x.
(ii) By (i) |c| ≥ 0.99 on I; if |c_R| ≤ ½, then c_I² ≥ 0.7 and c_R' ≤ −1.4+CK³η ≤ −1. The other statements follow.
(iii) From (7.3), c_I(r) = e^{−A(r_1)}c_I(r_1)−∫_r^{r_1}e^{−A(u)}O(K³x(u))du, A(u) = ∫_r^u2c_R ≥ u−r. As x(u)e^{−A(u)} = x(r)exp∫_r^u(1−3c_R) ≤ x(r)e^{−(u−r)/2}, the first bound follows. Next 1−c_R = (1−|c|)+c_I²/(|c|+c_R). After the stop c_R ≤ 0, so x'/x ≥ 1, ∫_t^rx ≤ x(r), ∫_t^rx^{1/2} ≤ 2x(r)^{1/2}, and |c| varies on [t,r] by at most
K³x(r). So (1+c_R)^+ ≤ 3K^{3/2}x^{1/2}+c_I²/|c| ≤ 3K^{3/2}x^{1/2}+(−½c_R'+CK³x)/|c|, and the integral is ≤ ½+CK^2η^{1/2} ≤ 1.
(iv) U decreases along γ by ∫x²dr ≤ log M+M. After the last point with x ≤ η of a slow interval that ends before T, x grows from η to 2η. This takes a time ≥ (log 2)/(3K²) and costs at least η²(log 2)/(3K²) of U. So the number of slow intervals is ≤ 1+9MK²η^{−2} ≤ m_0. Off the slow intervals x > η, so this
set has the length ≤ 2M/η² ≤ K^{41}. By Lemma 9(i) x(0) ≥ ϱ_0 > 2η, so a slow interval starts at a time > 0 with x = 2η, x' ≤ 0, i.e. c_R ≥ 1. ∎
> **Lemma 15 (one long leg).** Let γ be as in 𝓕_3. There are times 0 < r_a < r_2 ≤ T in one slow interval, with Y := ρ(r_a) an integer, such that
> (a) ρ ≤ Y on [0,r_a], r_a ≥ 8Δ, and r_a is at least 8Δ later than the beginning of its slow interval;   (b) ρ(r_2) = Y+Δ, and the slow interval has no stop in [r_a,r_2+Δ/2];   (c) on [r_a,r_2]: c_R ≥ 0.9, |c_I| ≤ K^{−16}, x ≥ e^{−Y+7Δ}, and r_2−r_a ≤ 2Δ.

*Proof.* Let Ŷ(r) = max( max_{[0,r]}ρ, r+log(1/η) ). Ŷ(0) ≤ 21 log K and Ŷ(T) ≥ T. Off the slow intervals ρ < r+log(1/η), so there Ŷ grows at most with the rate 1. By Lemma 14(iv) Ŷ grows by at least T/(2m_0) ≥ 4K^{15}Δ+2 on some slow interval I = [r^−,r^+]. On I ρ ≥ r+log(1/(2η)); so the
maximum of ρ on I exceeds Y_− := max_{[0,r^−]}ρ by at least 4K^{15}Δ. By (7.3) and Lemma 14, ρ increases on I up to the stop (or up to r^+), and then it decreases. Let Y = ⌈Y_−+2K^{15}Δ⌉, and let r_a < r_2 be the times in I before the stop with ρ(r_a) = Y, ρ(r_2) = Y+Δ. As |ρ'| ≤ 2K²,
r_a−r^− ≥ K^{13}Δ ≥ 8Δ, and the stop (or r^+) is later than r_2+Δ. So c_R ≥ ½ on [r_a,r_2+Δ−1], Lemma 14(iii) gives |c_I| ≤ 2K²e^{−Δ/2}+CK³η ≤ K^{−16} on [r_a,r_2], and c_R ≥ 0.9 by Lemma 14(i). Finally x = e^{r−ρ} ≥ e^{8Δ−Y−Δ}. ∎

**7.2. Constraint times.** Let x_d = Y_0/Λ; this is much smaller than η. Let 𝔇 = {t_1 < … < t_k} be a set of stops in (0,r_a) that contains all stops with x ≤ x_d/2 and only stops with x ≤ 2x_d ("deep stops"). So k ≤ m_0. For γ in 𝓕_3 we take the stops with x ≤ x_d. Put t_{k+1} = r_a, t_{k+2} = r_2. For i ≤ k let E_i = [t_i,t_i^+]
("exit phase"), where t_i^+ is the first time after t_i with x = K^{−70}. (After t_i x grows at least like e^{r} up to 2η, and x_d is much smaller than K^{−70}.)

> **Lemma 16.** (a) Let r ∈ [0,r_2]∖∪E_i and let t(r) be the first of the times t_1,…,t_{k+2} that is ≥ r. Then ρ(u)−ρ(r) ≥ ½(u−r)−3 log Λ for r ≤ u ≤ t(r). So ∫_r^{t(r)}e^{−2u}x(u)du ≤ Λ³e^{−2r}x(r).
> (b) If t_i ≤ u ≤ r, r ∈ E_i, then e^{−2u}x(u) ≤ 3e^{−2r}x(r), and ρ(r) ≤ ρ(t_i).   (c) ∫_0^{r_2}(1+x+|c_I|)dr ≤ T².

*Proof.* (a) Always ρ(u) ≥ u−log K. If x(r) ≥ x_d/6, then ρ(r) ≤ r+log(6/x_d), and the claim holds with −2 log Λ. Let x(r) < x_d/6. Then r lies in a slow interval I, and not after a stop t of I: if t ∈ 𝔇, then r would lie in an exit phase; if t ∉ 𝔇, then x(t) > x_d/2, and x increases after t; after t_i^+ also x > x_d/6. Let r_3 ≥ r be the first time with
x = x_d/6. On [r,min(r_3,t(r))] we have c_R > 0, because a stop with x < x_d/6 belongs to 𝔇; and c_R ≥ ½ except in the last unit of time before a stop. So ρ(u)−ρ(r) ≥ ½(u−r)−½ up to this time, and from r_3 on we use the first case. The integral: e^{−2u}x(u) = e^{−u−ρ(u)}.
(b) e^{−2u}x(u) = e^{−2r}x(r)exp∫_u^r(1+c_R), and Lemma 14(iii). (c) ∫x is the length of a piece of γ, which is ≤ (T·2M)^{1/2}. Off the slow intervals |c_I| ≤ 2K². On a slow interval ∫|c_I| ≤ CK²+CK³∫x: before a stop this is Lemma 14(iii); after a stop c_I decays in the same way, by (7.3). ∎

**7.3. The box and the window.** For entire g let V_g(r) = ∫_{−∞}^r e^{−2u}d[(g/f)(γ(u))], and ‖g‖_* = sup{|g_w(ζ)| : |w| ≤ 2M, |ζ| ≤ 8}. If ‖g‖_* ≤ M, then by (7.2) h = g/f, h', h'' are ≤ H := e^{3M} in the discs D(γ(r),1/K), and |V_g(0)| ≤ H² (near s we use ||F(s)|−1| ≥ e^{−M}). Define the *box*
     B = B(f,γ,𝔇) = {g : |Im V_g(t_i)| ≤ e^{−ρ(t_i)} for 1 ≤ i ≤ k+1}.                                        (7.4)
If g ∈ 4B and ‖g‖_* ≤ M, then for *all* times
     |Im V_g(r)| ≤ G^{1/20}e^{−ρ(r)},  0 ≤ r ≤ r_a.                                             (7.5)
Indeed, let r be outside of the exit phases. By Lemma 16(a) ρ(t(r)) ≥ ρ(r)−3 log Λ and |Im V_g(r)| ≤ |Im V_g(t(r))|+H∫_r^{t(r)}e^{−2u}x du ≤ 4Λ³e^{−ρ(r)}+HΛ³e^{−2r}x(r), and e^{−2r}x(r) = e^{−r−ρ(r)}. For r ∈ E_i use |Im V_g(r)| ≤ 4e^{−ρ(t_i)}+H∫_{t_i}^re^{−2u}x du and Lemma 16(b).

Let g_1, g_2 ∈ 4B, ‖g_j‖_* ≤ M, f_ϑ = f+ϑ_1g_1+ϑ_2g_2, |ϑ| = |ϑ_1|+|ϑ_2|, ϑ ∈ ℂ², and ℓ := e^{−Y}G^{−10}. We complexify as in Lemma 11: the points are Z = (z,z*) ∈ ℂ², and X_ϑ(Z) = (z−A_ϑ^#(z*), z*−A_ϑ(z)), A_ϑ = f_ϑ'/f_ϑ. We look for the trajectories of X_ϑ near γ in the form
     Z(r+σ(r)) = (γ(r)+iω(r)X, conj γ(r)−iω(r)conj X),   X = X(γ(r)),  ω(r), σ(r) ∈ ℂ.                         (7.6)
For real ϑ this is the point where the trajectory of f_ϑ crosses the normal line of γ at γ(r), at the time r+σ(r). Let E = X_ϑ(Z)−X(γ)−DX(iωX) (in both components), e_1 = E_1/X, e_2 = E_2/conj X, e_± = e_1±e_2. If one inserts (7.6) into dZ/dr = (1+σ')X_ϑ(Z), divides the two components by X and by conj X and
uses DX(iωX) = iωX(1+conj c) and (d/dr)X = X(1−conj c), then the sum and the difference of the two equations give *exactly*
     1+σ' = (1−ωc_I)/(1+ωc_I+e_+/2),     ω' = −ω(1−c_R)+(1+σ')[ω(1+c_R)+e_−/(2i)].                          (7.7)
So ω' = 2c_Rω+…, and for q := e^{−2ρ}ω we get q' = e^{−2ρ}[σ'ω(1+c_R)+(1+σ')e_−/(2i)]. The part of E that is linear in ϑ, at ω = 0, is (−ϑ·conj h', −ϑ·h'), and it contributes ϑ·Im V̇ := Σϑ_jIm V̇_{g_j} to q', because e^{−2ρ}Im(h'X)/x² = e^{−2r}Im(h'X) = Im V̇.

> **Lemma 17 (window).** For |ϑ| ≤ 4ℓ the separatrix γ_ϑ of the saddle s_ϑ near s has the form (7.6) for 0 ≤ r ≤ r_a. ω_ϑ(r) and σ_ϑ(r) are analytic in ϑ, |ω_ϑ(r)|+|σ_ϑ(r)| ≤ G^{−8}, and
>      e^{−2ρ(r)}ω_ϑ(r) = ϑ·Im V(r)+O(|ϑ|²G^{1/2}).                                          (7.8)

*Proof.* As long as |ω| ≤ 1 and |Z−γ| ≤ 1/(2K), |E−E^{lin}| ≤ C(K³|ω|²x²+|ϑ|H|ω|x+|ϑ|²H²), so |e_±| ≤ C(K³|ω|²x+|ϑ|H/x) and |σ'| ≤ C(|ω||c_I|+|e_+|). *Assume* that |ω| ≤ 2G^{1/20}|ϑ|e^{ρ}; this is ≤ G^{−9}. We use e^{ρ}x = e^{r}, i.e. e^{−ρ}/x = e^{−r}. Every term of q'−ϑ·Im V̇ contains one of the products
e^{−2ρ}|ω|² ≤ 4G^{1/10}|ϑ|², e^{−2ρ}|ω||ϑ|/x ≤ 2G^{1/20}|ϑ|²e^{−r}, e^{−2ρ}|ϑ|²/x² = |ϑ|²e^{−2r}, and we obtain
     |q'−ϑ·Im V̇| ≤ CK^7H²G^{1/10}|ϑ|²(|c_I|+x+e^{−r}).                                       (7.9)
By Lemma 16(c) the integral is ≤ |ϑ|²G^{1/3}. *Initial values:* by the proof of Lemma 11 (the unstable manifold near s) s_ϑ and the point of γ_ϑ on the normal line at γ(0) are analytic in |ϑ| ≤ e^{−CM}. We choose the clock of γ_ϑ so that σ_ϑ(0) = 0. By (4.3), q(0) = ϑ·Im V(0)+O(|ϑ|²e^{CM}). This gives (7.8). By (7.5) and
|ϑ|G^{1/2} ≤ 4e^{−Y}G^{−9.5} it follows that |q| ≤ 1.5·G^{1/20}|ϑ|e^{−ρ}. This is stronger than the assumption; so the assumption holds up to the time r_a (continuity). Finally |σ| ≤ ∫|σ'| ≤ G^{−8.5}T^2, as |ϑ|H/x = |ϑ|He^{ρ−r} ≤ G^{−9}. All functions are solutions of an analytic differential equation with analytic initial values. ∎
*Two remarks.* (1) (7.5) and the lemma also hold for r_a ≤ r ≤ r_a+G^{−6}, because ρ ≤ Y+1 there and V_g changes by at most 2HG^{−6}e^{−ρ}. (2) *Clocks.* In the lemma the clock of γ_ϑ is fixed by σ_ϑ(0) = 0. The clock at ϱ_0, which is used in the definitions of ρ, Y, V_g and of the boxes,
differs from it by a number δ_ϑ, |δ_ϑ| ≤ |ϑ|e^{CM} ≤ G^{−9}. A change of the clock by δ replaces ρ by ρ+δ and V_g by e^{−2δ}V_g. So in conditions like |Im V_g(t)| ≤ κe^{−ρ(t)} the number κ changes by a factor 1+O(G^{−9}), and times like r_a change by ≤ 2G^{−9}. All statements below have room for this, and we do not mention it any more.

Now let γ be as in Lemma 15, g ∈ 4B, ‖g‖_* ≤ M, f_ϑ = f+ϑg, ϑ ∈ ℂ, |ϑ| ≤ 2ℓ. On the leg [r_a,r_2] let W_ϑ be the trajectory of f_ϑ that passes through the point γ(r_2), i.e. the solution of (7.7) with ω^W(r_2) = 0. Put
     φ(ϑ) = φ_{f,γ,g}(ϑ) = e^{−2Y}(ω_ϑ(r_a)−ω^W_ϑ(r_a)).                                         (7.10)

> **Lemma 18.** (a) |ω^W_ϑ| ≤ G^{−9} on [r_a,r_2]. φ is analytic in |ϑ| ≤ 2ℓ, |φ| ≤ e^{−2Y}, φ(0) = 0, φ'(0) = Im V_g(r_2).
> (b) Let ϑ be real, |ϑ| ≤ 2ℓ, and suppose that γ_ϑ also has a leg as in Lemma 15 with the same Y (and Δ). Then |φ(ϑ)| ≤ G e^{−2(Y+Δ)}.
> (c) Let ϑ be real, |ϑ| ≤ 2ℓ, and g ∈ B (the proof uses only g ∈ 4B). The function f' = f_ϑ and its separatrix γ' = γ_ϑ have, near the times t_i, stops t_i' (i ≤ k), and near r_a a time r_a' with ρ'(r_a') = Y; |t_i'−t_i| ≤ G^{−6}, |ρ'(t_i')−ρ(t_i)| ≤ G^{−6}, 𝔇' = {t_i'} is admissible in 7.2 if 𝔇 is the set of all stops with x ≤ x_d in (0,r_a), and Lemmas 14, 16, 17 and (7.5) hold for
> (f',γ',𝔇') on [0,r_a']. If ‖g'‖_* ≤ M and g' ∈ 2B(f,γ,𝔇), then |Im V^{f'}_{g'}(t_i')−Im V^f_{g'}(t_i)| ≤ ¼e^{−ρ(t_i)} for i ≤ k+1. The same holds if g' ∈ 2B(f',γ',𝔇').

*Proof.* (a) By Lemma 16(a) (for r > r_a, and by continuity for r = r_a) |∫_r^{r_2}Im V̇_g| ≤ HΛ³e^{−2r}x(r). Assume |q^W| ≤ 2HΛ³|ϑ|e^{−2r}x, i.e. |ω^W| ≤ 2HΛ³|ϑ|/x. As x ≥ e^{−Y+7Δ} on the leg, |ω^W| ≤ G^{−100}. As in the proof of Lemma 17 (now e^{−2ρ}|ω|² ≤ 4H²Λ⁶|ϑ|²e^{−2r}) the nonlinear terms contribute to q^W(r) at most |ϑ|²G^{1/2}e^{−2r} ≤ |ϑ|e^{−2r}x(r)/2. So the assumption
holds on the whole leg. The other statements follow from (7.8); φ'(0) = Im V(r_a)+Im∫_{r_a}^{r_2}dV.
(b) We compare the two solutions ω = ω_ϑ and ω^W of (7.7) for the same ϑ. As long as |ω| ≤ K^{−10} on [r_a,r], the difference D = ω−ω^W satisfies D' = (2c_R+O(K^7|D|+G^{−8}))D. So |D| grows at least like e^{1.7u}, ∫|D|du ≤ K^{−10}, and |D(r)| = e^{2ρ(r)}|φ(ϑ)|(1+O(K^{−3})). Suppose that |φ(ϑ)| > Ge^{−2(Y+Δ)}. As |D(r_a)| ≤ G^{−7}, there is
r_4 ∈ [r_a,r_2] with e^{2ρ(r_4)}|φ| = K^{−11}, and Y+2 < ρ(r_4)−1, ρ(r_4) ≤ Y+Δ−½log G. At this point X_ϑ/X = 1+iω(1+conj c)+O(K³ω²x)+O(G^{−8}). So the quantity c of the curve γ_ϑ is c(1+2iω(1+c_R)+O(K⁴ω²))+O(K³|ω|x)+O(G^{−7}), and by Lemma 15(c) its imaginary part has the absolute value ≥ 3|ω|−O(K^{−16}) ≥ K^{−11}, while the speed is
≤ 2.1η. From now on we consider γ_ϑ alone. By (7.3), as long as its c_R is ≥ ½ and its speed ≤ 20η, |c_I| grows at least like e^{0.9u}. It cannot exceed 2K²+1. So c_R < ½ happens before the time 20 log K has passed; up to then the speed grows at most by the factor e (as in the proof of Lemma 14(iii), x'/x ≤ 3K^{3/2}x^{1/2}+c_I²/|c| and ∫c_I²/|c|du ≤ ½+K^{−1}). By Lemma 14(ii) γ_ϑ has a stop t' within
one more unit of time. As ρ' ≤ 2K², its ρ at t' is ≤ Y+Δ−½log G+K³ < Y+Δ−1, and it is > Y+2. On [0,r_a] the function ρ_ϑ of γ_ϑ is ≤ Y+½, and from r_a to t' it increases. Let [r_a',r_2'] be the leg of γ_ϑ given by the assumption. As max_{[0,r_a']}ρ_ϑ = Y, r_a' < t'. As the leg contains no stop, r_2' < t', and so Y+Δ = ρ_ϑ(r_2') ≤ ρ_ϑ(t') < Y+Δ−1, a contradiction.
(c) By Lemma 17 the point (7.6), the speed, α and c of γ' at the time r+σ(r) differ from those of γ at the time r by relative errors ≤ G^{−7}. A stop t_i is a simple zero of c_R with c_R' ≤ −1. This gives t_i', and r_a' in the same way (ρ' = c_R ≥ 0.9 near r_a). Stops of γ' with a speed ≤ x_d/2 correspond to stops of γ with a speed ≤ (½+G^{−7})x_d, and Lemma 16 has room. For the
last statement apply Lemma 17 to f+ϑg+ϑ_2g'. By (7.8) and Cauchy's estimate ∂_{ϑ_2}q = Im V^f_{g'}(r)+O(ℓG^{1/2}) at ϑ_2 = 0. On the other hand the derivative of the point (7.6) with respect to ϑ_2, for fixed r, is iX∂_{ϑ_2}ω, up to a multiple of X_{f'} (change of the clock), and (4.3) for f' gives
e^{2(r+σ)}Im V^{f'}_{g'}(r+σ) = X_{f'}∧(iX∂_{ϑ_2}ω) = x²∂_{ϑ_2}ω·(1+O(G^{−7})). So Im V^{f'}_{g'}(t_i+σ) = (1+O(G^{−7}))Im V^f_{g'}(t_i)+O(ℓG^{1/2}). The passage from t_i+σ to t_i' changes V by at most G^{−6}He^{−2t_i}x(t_i)·C ≤ G^{−5}e^{−ρ(t_i)}. For the converse exchange the roles of f and f': f = f'−ϑg, and g ∈ 2B(f',γ',𝔇') by what has been shown. ∎

**7.4. The second variation with constraints.** For an entire function g such that h = g/f vanishes at s of the order ≥ 2, let V = V_g and
     𝔮(h) = −4∫_{−∞}^{r_2} e^{2r}x^{−2}[Im(conj(V)V̇)+|V|²α̇]dr.                                     (7.11)

> **Lemma 19.** If V_g(r_2) = 0, then φ_{f,γ,g}''(0)+φ_{f,γ,ig}''(0) = 𝔮(g/f).

*Proof.* This is the computation in the proof of Lemma 10, with Σ replaced by the normal line of γ at γ(r_a) and W by W_ϑ. Two remarks. (1) Now W_0 = γ on the leg, and −∫_r^{r_2}dV = V(r) because V(r_2) = 0; so γ_ϑ and W_ϑ have the same first variation at Σ, the error terms of Lemma 10, which contain 𝔫(h) or e^{−t/2}, are zero, and the terms
from the denominator X_ϑ∧e_Σ and the terms (ωṗ)(r_a) cancel in the difference. (2) *The end r_2.* Let W_ϑ reach the point γ(r_2) at the time R(ϑ). In ∂_ϑ∫^{R(ϑ)}e^{−2u}d[h_ϑ(W_ϑ)] the boundary terms at r_2 are κ(r_2)V̇(r_2)+R'(0)V̇(r_2), and R'(0) = −κ(r_2), since ξ(r_2)+R'(0)X = 0. The term [κq] in the integration by parts
vanishes at r_2, because q(r_2) = Im V(r_2) = 0. ∎

> **Proposition 20.** Let f ∈ 𝒢_*, let γ be a separatrix as in 𝓕_3 with a leg [r_a,r_2] as in Lemma 15, and let 𝔇 be as in 7.2. There is an entire function g_1 with Fock norm ‖g_1‖ = 1 such that V_{g_1}(t_i) = 0 for 1 ≤ i ≤ k+2 and |φ_{f,γ,g_1}''(0)| ≥ exp(−Λ⁴).

The proof is in 7.6–7.9. In a direction g_1 with V_{g_1}(t_i) = 0 the curve γ is not disturbed at its slow places in the first order; but in the second order γ and W_ϑ separate.

**7.5. End of the proof of Theorem 3.** For an integer Y ≥ 0 and an integer a ≥ 0 let 𝓔(Y,a) be the set of the f ∈ 𝒢_* for which there are s, γ as in 𝓕_3 and a leg as in Lemma 15 with this Y, such that e^{−a−1} < P_g(B(f,γ,𝔇)) ≤ e^{−a} (P_g: law of a GEF g; 𝔇 = the stops with x ≤ x_d). (For given γ and Y the leg is unique: r_a is the last time up to which ρ ≤ Y, because ρ' ≥ 0.9 on the leg, and r_2 is the first later time with ρ = Y+Δ.) By Lemma 15 the event 𝓕_3 is contained in the union of the 𝓔(Y,a). Here
Y ≤ T² by (7.3). The functionals Im V_g(t_i) are Gaussian with standard deviations ≤ e^{4M}, because |V_g(t)| ≤ ∫e^{−2u}|h'||X|du, where h' has a standard deviation ≤ CKe^{M} on γ, and the integral near s converges like e^{M} by (g4). So by Šidák's inequality P_g(B) ≥ Πce^{−ρ(t_i)−4M} ≥ e^{−T³}. So there are ≤ T^6 classes.
*Good directions.* Let B^{good} be the set of the g ∈ B with ‖g‖_* ≤ M and max(ℓ|φ'(0)|,ℓ²|φ''(0)|) ≥ G^{−25}e^{−2Y}, φ = φ_{f,γ,g}. *We have P_g(B^{good}) ≥ 0.1·P_g(B).* Indeed, let g_1 be as in Proposition 20 and write g = yg_1+g' with y = Re⟨g,g_1⟩; y is a real Gaussian variable of variance ½, independent of g'. As V_{g_1}(t_i) = 0, g ∈ B if and only if g' ∈ B.
By the Gaussian correlation inequality (T. Royen, Far East J. Theor. Stat. 48 (2014)) P(g' ∈ B, ‖g'‖_* ≤ M/2) ≥ ½P(B). For fixed g' the function φ''(0) is a quadratic polynomial in y with the leading coefficient φ''_{g_1}(0), so |φ''(0)| ≥ exp(−Λ⁴)/50 ≥ G^{−25}ℓ^{−2}e^{−2Y} for all y ∈ [−1,1] outside a set of length ≤ 0.6; and ‖yg_1‖_* ≤ e^{32} ≤ M/2.
*Rotation.* Let 𝓗 be the set of the pairs (f,g) with f ∈ 𝓔(Y,a) and g ∈ B^{good}(f,γ,𝔇) for one of the curves γ in the definition of 𝓔(Y,a). By Fubini's theorem (measurability as in 4.6) P(𝓗) ≥ 0.1e^{−a−1}P*(𝓔(Y,a)). Let F_θ, G_θ be as in (F4). As (F_θ,G_θ) has the law of (f,g), P(𝓗) = ℓ^{−1}E|{θ ∈ [0,ℓ] : (F_θ,G_θ) ∈ 𝓗}|. By (g4) and Lemma 7 the relevant saddles have mutual
distances ≥ e^{−2M}, as in 6.8; so the pairs (s_θ,γ_θ) belong to at most e^{5M} continuous families b, labelled by those saddles of f = F_0 in D(0,3/2) that are relevant for some g, and the two branches. Let 𝒯_b be the set of the θ ∈ [0,ℓ] for which (s_θ,γ_θ) shows that (F_θ,G_θ) ∈ 𝓗. So P(𝓗) ≤ ℓ^{−1}EΣ_b|𝒯_b|.
*Claim 1: |𝒯_b| ≤ ℓe^{−Δ/2}.* Let θ_0 ∈ 𝒯_b, f_0 = F_{θ_0}, g_0 = G_{θ_0}. As F_θ is a multiple of f_0+tan(θ−θ_0)g_0 and constant factors do not change the flow, Lemma 18(b) gives |φ(tan(θ−θ_0))| ≤ Ge^{−2(Y+Δ)} for all θ ∈ 𝒯_b, φ = φ_{f_0,γ_{θ_0},g_0}. The function φ̃(τ) = e^{2Y}φ(ℓτ) is analytic and bounded by 1 in |τ| ≤ 2, real
on the real axis, and max(|φ̃'(0)|,|φ̃''(0)|) ≥ G^{−25} =: κ_4. By Cauchy's estimates one of the functions |φ̃'|, |φ̃''| is ≥ κ_4/2 on |τ| ≤ cκ_4. So {|τ| ≤ cκ_4 : |φ̃(τ)| ≤ Ge^{−2Δ}} has the length ≤ C(Ge^{−2Δ}/κ_4)^{1/2}. We cover [0,ℓ] by C/κ_4 intervals of length cκ_4ℓ/2 and use this for each of them that contains a point θ_0 of 𝒯_b. Hence
|𝒯_b| ≤ Cℓκ_4^{−3/2}G^{1/2}e^{−Δ} ≤ CℓG^{38}e^{−Δ} ≤ ℓe^{−Δ/2}.
*Claim 2: for fixed f and every label b, P_g{𝒯_b ≠ ∅} ≤ 2^{8m_0}e^{−a}.* Let θ_0 ∈ 𝒯_b, f_0, g_0 as before, so g_0 ∈ B(f_0,γ_{θ_0},𝔇_0). Up to a factor, f = F_0 is f_0−tan(θ_0)g_0. By Lemma 18(c) the separatrix γ of f that belongs to b has an admissible set 𝔇 of stops t_i' and a time r_a' with ρ(r_a') = Y that correspond to those of f_0. As
G_0 = (g_0−sin(−θ_0)·F_0)/cos θ_0 and V_{F_0} = 0 for the curve γ of F_0, we have g = G_0 ∈ 2B(f,γ,𝔇). Moreover, ½B(f,γ,𝔇)∩{‖·‖_* ≤ M} ⊂ B(f_0,γ_{θ_0},𝔇_0) by Lemma 18(c), so by the correlation inequality P_g(½B(f,γ,𝔇)) ≤ 2e^{−a}. B is a symmetric slab-shaped set given by k+1 real linear functionals. For such sets P_g(4·½B) ≤ 4^{k+1}P_g(½B), because
the Gaussian density decreases on rays. Hence P_g(2B(f,γ,𝔇)) ≤ 2·4^{k+1}e^{−a}. For fixed f and b there are at most 2^{m_0} possibilities for the set 𝔇 of stops of γ and at most m_0 possibilities for r_a': all these times lie in maximal intervals with x ≤ 2.1η that contain a point with x ≤ 2.01η; as in Lemma 14(iv) there are at most m_0 such intervals, and in each of them there is at most one stop and at most one time with ρ = Y and c_R > 0. This proves the claim.

By Claims 1 and 2, P(𝓗) ≤ e^{−Δ/2}·EΣ_b1{𝒯_b ≠ ∅} ≤ e^{−Δ/2+5M+6m_0−a}, and so P*(𝓔(Y,a)) ≤ 30e^{−Δ/2+5M+6m_0} ≤ e^{−Δ/3}. The sum over ≤ T^6 classes is ≤ e^{−Δ/4}. As e^{−cM} and e^{−Δ/4} are ≤ exp(−T^{c_3}) if c_3 is small, Theorem 3 is proved, up to Proposition 20. ∎

**7.6. Proof of Proposition 20: test functions.** Let u = z−s, u(r) = γ(r)−s; |u(r)| ≤ 2M. Let e_s be the unit tangent vector of γ at s. For ζ in
     𝒜 = {ζ ∈ ℂ : Λ ≤ |ζ| ≤ 2Λ, Re(ζe_s) ≥ |ζ|/2}
the test functions are e^{ζu}u², multiplied in 7.9 by a power (z−q)^{m_j}, m_j ≤ 2m. More precisely we multiply them by p_f/f, where p_f is the Taylor polynomial of f of degree Λ³. By (g1) and (7.2) p_f/f = 1+O(2^{−Λ³/2}) near γ, and we do not mention this factor any more. The functions h·f that belong to our test functions h are entire and
have a Fock norm ≤ exp(Λ^{3.5}), because ‖z^je^{ζz}/√j!‖² ≤ 2^je^{2|ζ|²}. Put
     y(r) = ζX(γ(r)),   J_ζ(r) = Re(ζu(r))−r (0 ≤ r ≤ r_2),   Ψ(ζ) = max J_ζ,   w = e^{2r}x^{−2}.
So J_ζ' = Re y−1 and, by (7.3), ẏ = (1−conj c)y, |ẏ| ≤ 3K²|y|. (So exponentials are simpler than the powers of Section 6; the price is the factor exp(Λ^{3.5}), which is harmless here.)
*Representation of V.* For a test function h let Ṽ_h(r) = −∫_r^{t(r)}e^{−2u}d[h(γ)] for r ∈ [0,r_2]∖∪E_i, Ṽ_h(r) = ∫_{t_i}^re^{−2u}d[h(γ)] for r ∈ E_i, and Ṽ_h = V_h for r < 0. If V_h(t_i) = 0 for 1 ≤ i ≤ k+2, then Ṽ_h = V_h. Let 𝔔 be the Hermitian form with
     𝔔(h,h) = ∫_{−∞}^{r_2}w[Im(conj(Ṽ_h)V̇_h)+|Ṽ_h|²α̇]dr.                                     (7.12)
> *It is enough to find k+3 test functions h_0,…,h_{k+2}, numbers M_j ≥ e^{−Λ²} and σ ∈ {1,−1} with σ𝔔(h,h) ≥ Σ|c_j|²M_j for all h = Σc_jh_j, c_j ∈ ℂ.*                      (7.13)

Indeed, the k+2 linear equations V_h(t_i) = 0 have a solution c ≠ 0, and for it |𝔮(h)| = 4|𝔔(h,h)| ≥ 4Σ|c_j|²M_j. If g = hf/‖hf‖, then |𝔮(g/f)| ≥ 4 max|c_j|²e^{−Λ²}/((k+3)²max|c_j|²e^{2Λ^{3.5}}) ≥ 2exp(−Λ⁴), and by Lemma 19 one of g_1 = g, g_1 = ig has the properties of Proposition 20.

> **Lemma 21 (far contributions).** Let P_h(r) = log|h'(γ(r))|−r. Then w^{1/2}|V̇_h(r)| = e^{P_h(r)}, and w^{1/2}|Ṽ_h(r)| ≤ 3Λ³sup e^{P_h}, where the supremum is over [r,t(r)], or over [t_i,r] if r ∈ E_i. For r' ∈ [r,t(r)] also w(r)^{1/2}|∫_r^{r'}dV_h| ≤ 3Λ³sup_{[r,r']}e^{P_h}.

*Proof.* w^{1/2}|V̇| = e^{r}x^{−1}·e^{−2r}|h'|x. By Lemma 16(a), e^{−u}x(u) ≤ Λ³e^{−(u−r)/2}e^{−r}x(r) for r ≤ u ≤ t(r); integrate e^{−2u}|h'|x = e^{−u}x·e^{P_h}. In E_i use Lemma 16(b). ∎

So the times r for which P_h ≤ Ψ−K/4 on the whole interval in Lemma 21 contribute to (7.12) at most Λ^{8}T²e^{2Ψ−K/2}. We call quantities ≤ e^{2Ψ−K/3} *negligible* (e^{Ψ+Ψ'−K/3} for products of two test functions), because our main terms will be ≥ e^{2Ψ}Λ^{−10} and log T is much smaller than K. The times r < 0 are negligible: with |u(r)| ≤ ϱ_0e^{3r/2}, |h'| ≤ Λ³|u|e^{4Λϱ_0} the integrand is ≤ Λ^{7}e^{8Λϱ_0}e^{r}, while (7.14) shows Ψ ≥ 40Λϱ_0. By Lemma 9(i), γ reaches ∂D(s,100ϱ_0)
before the time 4 in a direction close to e_s. So
     Ψ(ζ) ≥ 40Λϱ_0;   J_ζ(r) ≥ Ψ(ζ)−Λϱ_0 implies |u(r)| ≥ 10ϱ_0, r ≥ 2/K², r ≤ 4MΛ.                             (7.14)
In particular the times r_a, r_2 ≥ 8Δ are far from the maxima of J_ζ.

**7.7. The choice of ζ.** In 7.7–7.9 *stop* means a stop in a slow interval; so there are at most m_0 of them in (0,r_a). Let φ_1 = ν = K^{−50}. For a stop t in (0,r_a), let e_a(t) be the unit vector of the slow eigendirection of DX(γ(t)) (eigenvalue 1−|F|) with ⟨e_a,X⟩ > 0 (we use this notation also for t = r_a), and let κ_t = sign c_I(t) (= +1 if γ turns to the left at t). By (7.3), at the stop X has the angle κ_tπ/4 to e_a; before the stop the direction of γ is close to e_a, after it it is close to
κ_tie_a. For i ≤ k+1 let t_i^♯ ≤ t_i be the first time in the slow interval of t_i from which on the length of γ up to γ(t_i) is ≤ 1/Λ. (As x = 2η at the beginning of the slow interval and |dx/dl| = |1−c_R| ≤ 3K², l = arc length, the leg before t_i has a length ≥ K^{−23}.) We call r a *leg time* if r lies in a slow interval I and c_R ≥ ½ on
[r,r+20 log Λ] ⊂ I∩[0,r_2]. By Lemma 14(iii), at leg times
     |c_I| ≤ CK³x+Λ^{−19}, so the angle between X and the slow eigendirection is ≤ CK³x+Λ^{−19}, and the curvature |c_I|/x of γ is ≤ CK³+Λ^{−19}/x.    (7.15)

> **Lemma 22.** All ζ ∈ 𝒜 except for a set of area ≤ ¼|𝒜| have the following properties. Let 𝒩 = 𝒩(ζ) = {r ∈ [0,r_2] : J_ζ(r) ≥ Ψ(ζ)−K}.
> (Z1) |u(r)−u(r')| ≤ w_0 := K^{10}Λ^{−1/2} for r, r' ∈ 𝒩.   (Z2) |Re(ζe_a(t))|, |Im(ζe_a(t))| ≥ φ_1|ζ| for all stops t ∈ (0,r_a) and for t = r_a.
> (Z3) For every i ≤ k+1: either J_ζ(t_i^♯) < Ψ(ζ)−D_1, or J_ζ(r) ≤ Ψ(ζ)+D_1−½νΛ|u(r)−u(t_i^♯)| for all r ∈ [0,r_2].
> (Z4) There is no leg time r ∈ 𝒩 with |y(r)−1| ≤ 2φ_1.

*Proof.* Ψ is a supremum of affine functions of ζ ∈ ℂ = ℝ²; so it is convex, with the Lipschitz constant 2M. (Z1) Let r, r' ∈ 𝒩(ζ), |u(r)−u(r')| ≥ w_0. For e = 1 or e = i, |Re(e(u(r)−u(r')))| ≥ w_0/√2. With τ = 4√2K/w_0 we get Ψ(ζ+τe)+Ψ(ζ−τe)−2Ψ(ζ) ≥ τw_0/√2−2K = 2K. The integral of the left side over a segment in the direction e is
≤ 4Mτ². So the bad ζ on a segment have the length ≤ 2Mτ²/K = 64MK/w_0², and the bad area is ≤ CΛMK/w_0² ≤ K^{−17}Λ². (Z2) There are ≤ m_0+1 directions e_a(t), so the bad area is ≤ Cm_0φ_1Λ². (Z3) The set 𝒦_i = {ζ ∈ ℂ : Ψ(ζ)−J_ζ(t_i^♯) ≤ D_1} is convex. If ζ±νΛe ∈ 𝒦_i for e = 1, i, then J_{ζ±νΛe}(r) ≤ J_{ζ±νΛe}(t_i^♯)+D_1,
which means J_ζ(r) ≤ J_ζ(t_i^♯)+D_1−νΛ|Re(e(u(r)−u(t_i^♯)))|; this gives the second alternative. The other ζ ∈ 𝒦_i∩𝒜 have a distance ≤ νΛ from the boundary of 𝒦_i, and their area is ≤ CνΛ², because 𝒦_i is convex. Sum over i ≤ m_0+1.
(Z4) For a bad ζ choose a leg time r_ζ ∈ 𝒩(ζ) with |ζX−1| ≤ 2φ_1 at r_ζ. So the angle between X(γ(r_ζ)) and conj ζ is ≤ 3φ_1. We use, for r, r' ∈ [0,r_2]:  if r ∈ 𝒩(ζ), then Re(ζ(u(r')−u(r))) ≤ r'−r+K for all r', and Re(ζ(u(r)−u(r'))) ≥ r−r'−K.                 (7.16)
*Few arcs.* The *arc* of r_ζ is the piece of γ of the length l_1 = K^{−10} that starts at γ(r_ζ), or, if it is shorter, the piece up to the last leg time of the slow interval. By Lemma 14(iii) α varies on it by ≤ ∫|c_I|dr ≤ CK³l_1+2K²Λ^{−20} ≤ K^{−6}. If the arc has the length l_1 and ends at the time r_e, then (7.16) gives
r_e−r_ζ ≥ 0.9|ζ|l_1−K ≥ Λl_1/2. If ζ' is bad, |ζ−ζ'| ≤ K^{−12}Λ and r_{ζ'} ≥ r_e, then Re(ζ'(u(r_{ζ'})−u(r_ζ))) ≥ Λl_1/2−K, so u(r_{ζ'})−u(r_ζ) advances by ≥ l_1/10 in the direction conj ζ_c, where ζ_c is a fixed point of the cell of diameter K^{−12}Λ that contains ζ, ζ'. So for the ζ of one cell all these r_ζ lie on ≤ K^{12} arcs,
and there are ≤ CK^{24} cells. The shorter arcs lie on the last pieces of length l_1 of the legs of ≤ m_0 slow intervals. Hence all r_ζ lie on ≤ K^{45} arcs.
*One arc.* Divide it into ≤ 2K^{−5}/φ_1 pieces of the length l_2 = φ_1K^{−5}. If r_ζ lies in the piece number j, then arg ζ lies in an interval of the length ≤ 8φ_1; let [τ_j^−,τ_j^+] be the range of |ζ| for these ζ, and let j_1 < j_2 < … be the numbers of the pieces that contain some r_ζ.
Let r_ζ lie in the piece j_i and r_{ζ'} in the piece j_{i+2}. By (7.16) Re((ζ'−ζ)Δu) ≥ −2K, Δu = u(r_{ζ'})−u(r_ζ), |Δu| ≥ l_2/2. Between these pieces α varies by ≤ θ_i := CK³(j_{i+2}−j_i+1)l_2+2K²Λ^{−20}, so the angle between Δu and conj ζ is ≤ 3φ_1+θ_i, and |ζ'| ≥ |ζ|(1−(3φ_1+θ_i)²)−4K/l_2, i.e.
τ^−_{j_{i+2}} ≥ τ^+_{j_i}−2Λ(3φ_1+θ_i)²−4K/l_2. The numbers (j_{i+2}−j_i+1)l_2 are ≤ 2l_1 and their sum is ≤ 6l_1; so Σθ_i² ≤ CK⁶l_1² = CK^{−14}, and the sum of all losses is ≤ Λ/2. Summation over the i of the same parity gives Σ_j(τ_j^+−τ_j^−) ≤ 2Λ+Λ/2 ≤ 3Λ. The area of the bad ζ with r_ζ on this arc is
≤ Σ_j8φ_1·2Λ(τ_j^+−τ_j^−) ≤ 48φ_1Λ². The sum over the arcs is ≤ 48K^{−5}Λ². ∎

We call ζ *generic* if (Z1)–(Z4) hold. A generic ζ is of *type B* if J_ζ(t_i^♯) ≥ Ψ(ζ)−D_1 for some i ≤ k+1, and otherwise of *type A*.

> **Lemma 23 (near a stop).** Let t be a stop in (0,r_a), or t = r_a. Put q = γ(t), x_c = x(t) ≤ 2η, e_a = e_a(t), e_b = κ_tie_a (κ_t = 1 if t = r_a), λ' = |F(q)|−1, λ = |F(q)|+1, and let 0 < ϖ ≤ K^{−20}. Write X = X_ae_a+X_be_b on γ.
> (a) Let r_0 < t, γ([r_0,t]) ⊂ D(q,ϖ), [r_0,t] in the slow interval of t, and q−γ(r) = Ae_a+Be_b. For r_0 ≤ r ≤ t: X_a ≥ x/2, A ≥ 0,
>      X_a = X_a(t)+λ'A+O(K³ϖA),   |X_b| ≤ C(min(1,x_c²/A²)+K³ϖ)X_a,   |B| ≤ C(x_c+K³ϖA).
> (b) Let t be a stop, r_0 > t, γ([t,r_0]) ⊂ D(q,ϖ), [t,r_0] in the slow interval, and γ(r)−q = Ae_a+Be_b. For t ≤ r ≤ r_0: X_b ≥ x/2, B ≥ 0,
>      X_b = X_b(t)+λB+O(K³ϖB),   |X_a| ≤ C(x_c+K³ϖX_b),   |A| ≤ C(x_c log(2+B/x_c)+K³ϖB).

*Proof.* Ẋ = DX(γ)X and DX(γ) = DX(q)+O(K³ϖ), so Ẋ_a = −λ'X_a+O(K³ϖx), Ẋ_b = λX_b+O(K³ϖx). At a stop X_a = X_b = x_c/√2. (a) As c_R ≥ 0 on [r_0,t], the angle between X and e_a is ≤ π/4+CK³ϖ; so X_a ≥ x/2, and dX_a/dA = −Ẋ_a/X_a = λ'+O(K³ϖ). As c_R ≥ ½ except in the last unit of time before t, x(v) ≤ 3x(r)e^{(v−r)/2} for
r ≤ v ≤ t, and so X_b(r) = e^{−λ(t−r)}X_b(t)+O(K³ϖx(r)). With τ = t−r the first formula gives cx_ce^{(λ'−CK³ϖ)τ} ≤ X_a ≤ x_ce^{(λ'+CK³ϖ)τ}, A ≤ x_cτe^{(|λ'|+CK³ϖ)τ} (λ' ≥ −CK^{3/2}x_c^{1/2} by Lemma 14(i)). As λ = λ'+2, e^{−λτ}x_c/X_a·(A/x_c)² ≤ Cτ²e^{−2τ+CK³ϖτ} ≤ C. This is the bound for X_b, and B = ∫_r^tX_b. (For t = r_a
|X_b(t)| ≤ K^{−15}x_c by Lemma 15(c), which is even better.) (b) is similar: dX_b/dB = λ+O(K³ϖ), ∫_t^rx ≤ x(r), and t−r ≥ −C−log(1+B/x_c). ∎

**Claim S (two aligned points).** *Let r' ≠ r'' be two times of an interval I on which x ≤ 20η, γ(r'')−γ(r') = δν, where ν is a unit vector orthogonal to X(γ(r')) and |δ| ≤ K^{−12}. Suppose that the pieces of γ of length K^{−3}|δ| before and after the points γ(r'), γ(r'') belong to times of I before its stop (if there is one) with |c_I| ≤ K^{−6}. This is impossible.* Indeed, at both
points the angle between X and the slow eigendirection is ≤ K^{−6}, and the slow eigendirections at the two points differ by ≤ CK³|δ| (as lines). So |⟨X(γ(r'')),ν⟩| ≤ 4K^{−6}x(r''), ⟨X(γ(r')),ν⟩ = 0, while the difference of the two numbers has the absolute value ≥ 1.8|δ|, because the other eigenvalue of DX is 1+|F| ≥ 1.9. Hence |δ| ≤ 3K^{−6}max(x(r'),x(r'')). So the
segment of Lemma 8(i) at the point with the larger speed is crossed by both pieces of γ (the direction of this segment differs from ν by ≤ 5K^{−6}), a contradiction.
*Consequence.* If r < r' are times of a slow interval before its stop, x(r) ≤ η/2, |c_I(r')| ≤ K^{−7}, |γ(r)−γ(r')| ≤ 2w and w ≤ K^{−25}, then the length of γ([r,r']) is ≤ 5w.                    (7.17)
For, by Lemma 14(iii), |c_I| ≤ K^{−6} at all times of I before r'; so γ is almost straight on pieces of length ≤ 10w that end before r'. If the length of γ([r,r']) is ≤ 9w, the claim is clear. Suppose that it is > 9w, and let r_b' be the time at the length w before γ(r'). The piece of γ from the length 5w before γ(r) to the length 5w after γ(r) meets the normal line of γ at
γ(r_b') in a point γ(r'') with r'' < r_b', |γ(r'')−γ(r_b')| ≤ 4w. This contradicts Claim S.

**7.8. Type A.** Put ε_A = 4Y_0/(ΛL_1) = 4K^{C_1'−C_2'}.
> **Lemma 24.** Let ζ be generic, of type A. No time of 𝒩 belongs to an exit phase E_i or is a constraint time. Every r ∈ 𝒩 has one of the following properties:
> (hf) |y(r)| ≥ Y_0/10, |Re y(r)| ≤ 6K²|y(r)|^{1/2};
> (sl) |y(r)| < Y_0/10, r is a leg time, |1−c_R(r)|+|c_I(r)| ≤ ε_A, |Re y(r)−1| ≤ φ_1/2, |Im y(r)| ≥ φ_1.
> Im y has the same sign σ(ζ) at all points of 𝒩.

*Proof.* *(hf)* Let |y(r)| ≥ Y_0/20 and δ = |Re y(r)−1|. As |ẏ| ≤ 3K²|y|, |Re y−1| ≥ δ/2 during a time ≥ δ/(20K²|y(r)|) before and after r, and Re y−1 has a constant sign there. So J_ζ exceeds J_ζ(r) somewhere by ≥ δ²/(40K²|y(r)|). As r ∈ 𝒩, this is ≤ K. So δ ≤ 7K^{3/2}|y(r)|^{1/2}.
*(sl), step 1: leg times.* Let |y(r)| < Y_0/10, so x(r) < x_d/10 and r lies in a slow interval I. Suppose that I has a stop t ≤ r (t < r_a). As x increases after t, t is deep, t = t_i, and the length of γ([t_i,r]) is ≤ x(r) (because x' ≥ x). So |u(r)−u(t_i^♯)| ≤ (Y_0+1)/Λ, t_i^♯ ≤ r, and J_ζ(t_i^♯) ≥ Ψ−K−2(Y_0+1) > Ψ−D_1, which is excluded for type A. Suppose that I has a stop t
with r < t < r+21 log Λ. As in the proof of Lemma 14(iii), ∫_r^{t}(1−c_R)du ≤ 1, so x ≤ 3x(r) on [r,t]. Hence t = t_i is deep, the length of γ([r,t]) is ≤ 63x(r)log Λ, and again J_ζ(t_i^♯) ≥ Ψ−K−40Y_0log Λ > Ψ−D_1. The end r_a is excluded in the same way, since r ≤ 4MΛ. If I has no stop, it ends with x = 2η, and as in the proof of Lemma 14(iii) this needs more than 21 log Λ units of time. So r is a leg time.
*(sl), step 2: the distance to the stop.* For r' ∈ I let l(r') be the length of γ from r' to γ(r_a) if r_a ∈ I and r' ≤ r_a, and otherwise to the stop of I; if there is none, l = ∞. Put b(r') = c_R(r')−1. So, along the leg, dx/dl = b, x'/x = −b. By (7.3) and Lemma 14(iii), b varies on leg times that are separated by a length ≤ 10L_1 at most by ∫(2c_I²+CK³x)dr ≤ K⁵L_1.
*We claim l(r) ≥ L_1.* Suppose l(r) < L_1. If the stop t is not deep, then x(t) > x_d/2, x(r) < x_d/10. But x' ≤ 3K^{3/2}x^{3/2}+c_I²x/(|c|+c_R) gives x(t)^{1/2} ≤ e^{1/2}(x(r)^{1/2}+3K^{3/2}L_1), which is < (x_d/2)^{1/2}, a contradiction. So l is the length up to γ(t_i) for some i ≤ k+1. If l(r) ≤ 1/Λ, then t_i^♯ ≤ r and J_ζ(t_i^♯) ≥ Ψ−K−2 > Ψ−D_1.
So l(r) > 1/Λ, r < t_i^♯, and because of the type A, D_1−K ≤ J_ζ(r)−J_ζ(t_i^♯) ≤ 2ΛL_1+t_i^♯−r. Hence t_i^♯−r ≥ D_1/2. Let r_6 = min(t_i^♯, t_i−21 log Λ) (r_6 = t_i^♯ if i = k+1); so r_6−r ≥ D_1/3. Let β_0 = K^{−2C_2'}.
— *b(r) ≥ β_0.* Then b ≥ b(r)/2 at all later leg times of I. Let r_7 = t_i−21 log Λ if i ≤ k, and r_7 = r_a if i = k+1. As x ≤ 3x(r_7) on [r_7,t_i], l(r_7) ≤ 63x(r_7)log Λ. So either l(r_7) ≥ l(r_6)/2 and x(r_6) ≥ x(r_7) ≥ l(r_6)/(126 log Λ), or x(r_6) ≥ (β_0/2)(l(r_6)−l(r_7)) ≥ β_0l(r_6)/4. As l(r_6) ≥ 1/Λ, in all cases
x(r_6) ≥ β_0/(4Λ), and so x(r) ≥ x(r_6)exp(β_0(r_6−r)/2) ≥ (β_0/(4Λ))exp(β_0D_1/6). This is larger than x_d/10, because β_0D_1 = K^{C_3'−2C_2'}; a contradiction.
— *b(r) < β_0.* Then b ≤ 2β_0 at all leg times of I with l ≤ 10L_1. The length of γ([r,r_6]) is ≤ L_1, so x(r_8) ≤ 3L_1/D_1 for some r_8 ∈ [r,r_6]. For the earlier times with l ≤ 10L_1 it follows that x ≤ 3L_1/D_1+20β_0L_1 ≤ 30K^{−C_2'}/Λ, so |y| ≤ ½ and J_ζ' ≤ −½. γ needs more than K^{2C_2'}/4 units of time from l = 10L_1 to l = L_1, and so J_ζ(r) ≤ Ψ−K^{2C_2'}/8 < Ψ−K,
a contradiction.
*Step 3.* As x ≥ 0 at the distance L_1/2 from γ(r) along the leg, forward if b(r) > 0 and backward if b(r) < 0 (these are leg times, because γ needs there more than 21 log Λ units of time to reach the stop), we get |b(r)| ≤ 2x(r)/L_1+K⁵L_1 ≤ ε_A/4. By (7.15) |c_I(r)| ≤ ε_A/4. The same holds, with ε_A instead of ε_A/4, at all times r' with |r'−r| ≤ ΛL_1/(20Y_0).
So |ẏ| ≤ 2ε_A|y| there. As in the proof of (hf), δ = |Re y(r)−1| satisfies δ² ≤ 24Kε_AY_0 or δ ≤ 80KY_0/(ΛL_1). So δ ≤ φ_1/2, if C_2' ≥ 2C_1'+110. By (Z4) |y(r)−1| > 2φ_1, so |Im y(r)| ≥ φ_1.
*Exit phases and constraint times.* If t_i ∈ 𝒩, then J_ζ(t_i^♯) ≥ Ψ−K−2; so t_i ∉ 𝒩 for i ≤ k+1, and r_2 ∉ 𝒩 by (7.14). Let r ∈ 𝒩∩E_i. Then r is not a leg time, so |y(r)| ≥ Y_0/10. The length of γ([t_i,r]) is ≤ x(r), so J_ζ(t_i^♯) ≥ Ψ−K−2|y(r)|−2, and type A gives |y(r)| ≥ D_1/3, x(r)/x(t_i) ≥ D_1/(12Y_0). After t_i the component of X in the direction of the slow
eigenvector does not grow by more than CK³x², so the angle between X(γ(r)) and κ_tie_a(t_i) is ≤ 24Y_0/D_1+CK³x(r) ≤ φ_1/10 (here x(r) ≤ K^{−70}). By (Z2) |Re y(r)| ≥ (φ_1/2)|y(r)|. This contradicts (hf), as D_1 ≥ K^{120}.
*The sign.* Let r_* ∈ 𝒩, J_ζ(r_*) = Ψ, z_* = γ(r_*), x_* = x(r_*). By (Z1) γ(𝒩) ⊂ D(z_*,w_0).
— *x_* ≥ K⁴w_0.* In D(z_*,3w_0) X differs from X(z_*) by ≤ 3K²w_0 ≤ 3x_*/K². So every passage of γ through D(z_*,w_0) crosses the segment Σ_{z_*} of Lemma 8(i), and by Lemma 8(i) there is only one. On it y varies by ≤ 10|y|/K², and |y| ≥ K⁴Λw_0/2 is large; so all points of 𝒩 are of the kind (hf), and Im y has a constant sign.
— *x_* < K⁴w_0.* Then x ≤ 2K⁴w_0 on 𝒩, and 𝒩 lies in one slow interval I. (Between two slow intervals U decreases by ≥ η²/(5K²), but on D(z_*,w_0) it varies by ≤ 4K⁴w_0².) Call r ∈ 𝒩 *aligned* if r is before the stop of I (or I has no stop) and |c_I(r)| ≤ K^{−7}. Points (sl) are aligned, with |c_I| ≤ CK³x+Λ^{−19}.
 *All points of 𝒩 are aligned.* By (7.17) they lie on a piece of γ of length ≤ 5w_0. So the directions of X at two points of 𝒩 differ by ≤ 2K^{−7}, and by ≤ K^9w_0 if both points are (sl). At points (hf) |cos arg y| ≤ 6K²|y|^{−1/2} ≤ φ_1/2. So if 𝒩 contains a point (hf), then arg y is K^{−6}-close to the same number ±π/2 on 𝒩. If all points are (sl), then |sin arg y| ≥ φ_1/Y_0, and K^9w_0 is much
 smaller. So Im y has a constant sign.
 *Some r ∈ 𝒩 is not aligned.* Then I has a stop t. If r < t, then |c_I| grows from K^{−7} at least like e^{0.9u} until c_R < ½, so t−r ≤ 12 log K, and x ≤ 3x(r) on [r,t]. If r > t, the length of γ([t,r]) is ≤ x(r). So the length between γ(r) and q = γ(t) is ≤ K⁵w_0, and x(t) ≤ 3x(r) ≤ K⁵w_0. By Lemma 23(a) the time r_1 before t with A(r_1) = K^{15}w_0 has |c_I(r_1)| ≤ K^{−7}; so by (7.17) all aligned
 points of 𝒩, and hence all points of 𝒩, have a distance ≤ K^{16}w_0 from q along γ. There the slow eigendirection is e_a = e_a(t) up to an angle ≤ K^{20}w_0. Let χ_0 = arg(ζe_a). By (7.3) the angle from e_a to X goes from ≈ 0 to ≈ κ_tπ/2, monotonically, all up to errors ≤ K^{20}w_0. So arg y goes from χ_0 to χ_0+κ_tπ/2. At points (hf) |cos arg y| < φ_1/2; at points (sl) arg y ≈ χ_0 and cos arg y > 0.
 By (Z2) |cos χ_0|, |sin χ_0| ≥ φ_1. If cos χ_0 > 0 and κ_t = sign sin χ_0, or if cos χ_0 < 0 and κ_t = −sign sin χ_0, then arg y passes on this way through exactly one of the points ±π/2, namely through (sign sin χ_0)π/2. In the other two cases |cos arg y| ≥ φ_1−K^{20}w_0 all the way. So in all cases Im y has the sign of sin χ_0 on 𝒩. ∎

**The form 𝔔 for one ζ of type A.** Let h = e^{ζu}u², E = e^{−2r}h(γ(r)), 𝔞 = w^{1/2}|E| = |u|²e^{J_ζ}/x. Then V̇_h = y_hE, Ė = (y_h−2)E with y_h = y+2X/u. On 𝒩 |2X/u| ≤ K^6|y|/Λ by (7.14); we write y for y_h again. By Lemma 24 and its proof 𝒩 lies in one interval S between a deep stop's exit phase (or 0) and the next constraint time t̂ (𝒩 lies on one passage with speeds ≥ K⁴w_0/2 > 2x_d, or in one slow interval I with x ≤ 2K⁴w_0; in the second case, if the stop of I is deep, 𝒩 lies before it, because x ≥ K^{−70} after its exit phase), and Ṽ_h(r) = −∫_r^{t̂}dV_h on S.
Let χ = χ_0(Ψ−J_ζ(r)), where χ_0 is smooth, χ_0 = 1 on (−∞,K/2], χ_0 = 0 on [K,∞). On supp χ ⊂ 𝒩 we have |y−2| ≥ φ_1 at the points (sl) and |y−2| ≥ |y|/4 at the points (hf). For r ∈ 𝒩 integration by parts, first of dh and then of χE = χĖ/(y−2), gives
     Ṽ_h(r) = V_0(r)+R_1(r)+R_2(r),   V_0 = E(1+2χ/(y−2)),   R_1(r) = −2∫_r^{t̂}Eχẏ(y−2)^{−2}du,                       (7.18)
where R_2 collects −E(t̂), the integral of (1−χ)E and the term with χ̇; so |R_2(r)| ≤ Λ³e^{Ψ−K/2−r}, and w^{1/2}|R_2| ≤ Λ^5e^{Ψ−K/2} on 𝒩, because x ≥ 1/(5Λ) there (|y| ≥ ½). For r ∈ S∖𝒩 let r' be the next time of 𝒩 after r. Then Ṽ_h(r) = Ṽ_h(r')−∫_r^{r'}dV_h and R_1(r) = R_1(r'); by Lemma 21, and since (w(r)/w(r'))^{1/2} = e^{−(ρ(r')−ρ(r))} ≤ Λ³
(Lemma 16(a)), w^{1/2}|Ṽ_h−R_1| ≤ Λ^{9}e^{Ψ−K/2} at r. (If there is no such r', Ṽ_h itself is negligible.) So, up to negligible terms,
     𝔔(h,h) = ∫_𝒩w[Im(conj(V_0+R_1)yE)+|V_0+R_1|²α̇]dr+∫_{S∖𝒩}w|R_1|²α̇dr.                               (7.19)
*Main term.* Where χ = 1, V_0 = Ey/(y−2), and w[Im(conj(V_0)yE)+|V_0|²α̇] = 𝔞²|y|²|y−2|^{−2}(Im y+c_I). By Lemma 24, |y|²|y−2|^{−2} ≥ 1/25, |c_I| ≤ 2K² ≤ |Im y|/10 at the points (hf), |c_I| ≤ CK³x_d+Λ^{−19} ≤ |Im y|/10 at the points (sl). Let 𝒩_hf, 𝒩_sl be the two parts of 𝒩 and
     M(ζ) = 10^{−3}( ∫_{𝒩_hf}𝔞²|y|dr+φ_1∫_{𝒩_sl}𝔞²dr ).                                                (7.20)
Up to negligible terms the main term, multiplied by σ(ζ), is ≥ 4M(ζ). Near a maximum of J_ζ we have J_ζ ≥ Ψ−1 during a time ≥ 1/(5K³Λ), so M(ζ) ≥ Λ^{−3}e^{2Ψ}.
*The kernel.* w(r)^{1/2}|R_1(r)| ≤ ∫_{u>r,u∈𝒩}Θ(r,u)ε(u)𝔞(u)du with Θ(r,u) = e^{r−u}x(u)/x(r) = e^{−(ρ(u)−ρ(r))} and ε = 2|ẏ||y−2|^{−2}: ε(u) ≤ 96K²/|y(u)| on 𝒩_hf, ε(u) ≤ ε_A' := ε_AY_0/φ_1² on 𝒩_sl. *We claim, for r ∈ S,*
     Θ(r,u)ε(u) ≤ C K²e^{−(u−r)/2}/max(|y(r)|,Y_0) if u ∈ 𝒩_hf;   Θ(r,u) ≤ 2e^{−(u−r)/2}, |y(r)|Θ(r,u) ≤ 2Y_0e^{−(u−r)/2} if u ∈ 𝒩_sl.        (7.21)
Note Θ(r,u)/|y(u)| = e^{r−u}/|y(r)| and |y(r)|Θ(r,u) = e^{r−u}|y(u)|. This proves (7.21) if |y(r)| ≥ Y_0/40, or if u ∈ 𝒩_sl and |y(r)| ≥ |y(u)|. Otherwise x(r) < x_d/10, and as in the proof of Lemma 16(a) c_R ≥ ½, except for one unit of time, until the time r_3 ≤ u at which |y| = Y_0/40, or |y| = |y(u)|, respectively (a stop before r_3 would be deep, but S contains no
deep stop before u). So Θ(r,r_3) ≤ 2e^{−(r_3−r)/2}, and Θ(r,u) = Θ(r,r_3)Θ(r_3,u).
*Errors.* We use ∬_{r<u}e^{−(u−r)/2}a(r)b(u)drdu ≤ 2‖a‖‖b‖ (norms in L²(dr)). By (7.21)
     ∫_𝒩w|R_1||yE|dr ≤ ∬Θ(r,u)ε(u)|y(r)|𝔞(r)𝔞(u)drdu ≤ CK²‖𝔞‖_{𝒩}‖𝔞‖_{𝒩_hf}+CY_0ε_A'‖𝔞‖_{𝒩}‖𝔞‖_{𝒩_sl}.                        (7.22)
As ‖𝔞‖²_{𝒩_hf} ≤ 10⁴M(ζ)/Y_0 and ‖𝔞‖²_𝒩 ≤ 10⁴M(ζ)/φ_1, this is ≤ C(K²(φ_1Y_0)^{−1/2}+Y_0ε_A'/φ_1)M(ζ) ≤ K^{−50}M(ζ), if C_1' ≥ 300 and C_2' ≥ 3C_1'+300. The terms with α̇: |α̇| ≤ 2K², w^{1/2}|V_0| ≤ 𝔞(1+4/|y−2|), and by (7.21) ∫_Sw|R_1|²dr ≤ C(K⁴Y_0^{−2}‖𝔞‖²_{𝒩_hf}+ε_A'²‖𝔞‖²_{𝒩_sl});
so ∫w(|V_0||R_1|+|R_1|²)|α̇| ≤ K^{−50}M(ζ) as well. (At the points (sl) |α̇| = |c_I| is tiny.) Hence σ(ζ)𝔔(h,h) ≥ 3M(ζ).

**Several ζ of type A.** Let ζ_1,…,ζ_n be generic, of type A, with |ζ_j−ζ_l| ≥ K^{−25}Λ for j ≠ l. We write h_j, y_j, V_{0j}, M_j, … We claim
     |𝔔(h_j,h_l)| ≤ K^{−46}(M_jM_l)^{1/2}+negligible terms,  j ≠ l.                                      (7.23)
Here 𝔔(h_j,h_l) = ∫w{(1/2i)[conj(Ṽ_j)V̇_l−Ṽ_lconj(V̇_j)]+conj(Ṽ_j)Ṽ_lα̇}dr. If the intervals S for j and l are different, then everything is negligible (Lemma 21). Otherwise the terms that contain R_{1j} or R_{1l} are estimated as in (7.22), by the Cauchy–Schwarz inequality and |y_l(r)| ≤ 2|y_j(r)|; they are ≤ K^{−50}(M_jM_l)^{1/2}. There remains, up to negligible terms,
     ∫x^{−2}|u|⁴e^{𝒮}𝔣χ_jχ_ldr,   𝒮 = conj(ζ_ju)+ζ_lu−2r,   𝔣 = (conj(y_j)y_l/2i)[1/(conj(y_j)−2)−1/(y_l−2)]+conj(y_j)y_lc_I/((conj(y_j)−2)(y_l−2)).
*On supp χ_jχ_l, |𝒮'| ≥ K^{−27}(1+|y_j|).* We have 𝒮' = conj(y_j)+y_l−2 and |y_l−y_j| = |ζ_l−ζ_j|x ≥ ½K^{−25}|y_j|. If |y_j| ≥ Y_0/10 or |y_l| ≥ Y_0/10, then both are ≥ Y_0/20, by the proof of (hf) |Re y_j|+|Re y_l| ≤ 30K²|y_j|^{1/2}, which is ≤ K^{−26}|y_j|; so |Im 𝒮'| = |Im(y_l−y_j)| ≥ ¼K^{−25}|y_j|. If both points are of the kind (sl), then
|Re y_j−1|, |Re y_l−1| ≤ φ_1/2 = K^{−50}/2 and |y_j| ≥ ½, so again |Im 𝒮'| ≥ ¼K^{−25}|y_j|.
Integrate once by parts, e^{𝒮} = (e^{𝒮})'/𝒮'. Let 𝒫_1 be the set of the points where |y_j| ≥ Y_0/10 or |y_l| ≥ Y_0/10, and 𝒫_2 the rest. On 𝒫_1 |𝔣| ≤ C|y_j|, |𝔣'| ≤ CK²|y_j|, |𝒮''| ≤ CK²|y_j|, |(x^{−2}|u|⁴)'| ≤ CK^6x^{−2}|u|⁴; on 𝒫_2 |𝔣| ≤ Y_0³φ_1^{−2}, and 𝔣', 𝒮'' and (x^{−2}|u|⁴)'/(x^{−2}|u|⁴) are ≤ Y_0⁴φ_1^{−3}ε_A. The terms with χ_j', χ_l' are negligible. As x^{−2}|u|⁴|e^{𝒮}| = 𝔞_j𝔞_l, the integral is
≤ CK^{60}‖𝔞_j‖_{𝒫_1}‖𝔞_l‖_{𝒫_1}+Y_0^8K^{300}ε_A‖𝔞_j‖_{𝒫_2}‖𝔞_l‖_{𝒫_2} ≤ (CK^{90}Y_0^{−1/2}+Y_0^8K^{360}ε_A)(M_jM_l)^{1/2}, because on 𝒫_1 one of the two factors is taken over points (hf). This proves (7.23), if C_1' ≥ 300 and C_2' ≥ 10C_1'+500.

**Conclusion for type A.** *Suppose that there are at least 2(k+3) generic ζ of type A with mutual distances ≥ K^{−25}Λ.* Then k+3 of them have the same sign σ. For h = Σc_jh_j we get σ𝔔(h,h) ≥ 3Σ|c_j|²M_j−Σ_{j≠l}|c_jc_l|K^{−45}(M_jM_l)^{1/2} ≥ Σ|c_j|²M_j, since k+3 ≤ K^{45}/2. (The negligible terms are ≤ e^{−K/4}(M_jM_l)^{1/2}.) As M_j ≥ Λ^{−3}e^{2Ψ} ≥ 1,
(7.13) holds. The set of generic ζ has an area ≥ ¾|𝒜| ≥ Λ²; so it contains 2(k+3) ≤ 2K^{44}+6 points with mutual distances ≥ K^{−25}Λ. Hence Proposition 20 is proved if all generic ζ are of type A. It remains to find test functions if there is one generic ζ of type B.

**7.9. Type B.** Let ζ be generic and of type B. By (Z3) there is i ≤ k+1 with J_ζ(t_i^♯) ≥ Ψ−D_1 and
     J_ζ(r) ≤ Ψ+D_1−½νΛ|u(r)−u(t_i^♯)|  for 0 ≤ r ≤ r_2.                                         (7.24)
We write t = t_i, t^♯ = t_i^♯, q = γ(t), x_c = x(t), use the notation of Lemma 23, and put ζe_a = a+ib; so ζe_b = κ_t(−b+ia), and |a|, |b| ≥ φ_1|ζ| by (Z2). Let ϖ_2 = K^{60}m/Λ. *We have x_c ≤ 2x_d.* For i ≤ k this is the definition of 𝔇. For i = k+1, t^♯ ≤ 4MΛ by (7.24), r_a ≥ 8Δ, and the
length of γ([t^♯,r_a]) is ≤ 1/Λ; so x ≤ Λ^{−2} at some time in between, and as in step 2 of the proof of Lemma 24 x(r_a)^{1/2} ≤ 2(Λ^{−1}+3K^{3/2}/Λ).
*Test functions:* h_j = e^{ζu}u²(z−q)^{m_j}, m_j = m+jm_1, 0 ≤ j ≤ k+2, where m_1 is the integer part of m^{3/4}. Let
     J_j = J_ζ+m_j log|γ−q|, Ψ_j = max_{[0,r_2]}J_j, 𝒩_j = {J_j ≥ Ψ_j−K}, E_j = e^{−2r}h_j(γ), y_j = (h_j'/h_j)(γ)X = ζX+m_jX/(γ−q)+2X/u.
So V̇_j = y_jE_j, Ė_j = (y_j−2)E_j, and, with ς = 1−conj c, ẏ_j = ςy_j−m_jX²/(γ−q)²−2X²/u². (7.25)
*Localization.* By Lemma 23(a) |γ(t^♯)−q| ≥ 1/(2Λ), so Ψ_j ≥ Ψ−D_1−m_j log(2Λ). If |γ(r)−q| ≥ ϖ_2, then (7.24) gives J_j(r) ≤ Ψ_j−K⁹m, because νΛϖ_2 = K^{10}m. So 𝒩_j ⊂ {|γ−q| < ϖ_2}. There x ≤ K^{63}m/Λ, and as in the proof of Lemma 24 the times r with |γ(r)−q| < ϖ_2 lie in the slow interval I of t. Let r_0 < t be the time with
γ([r_0,t]) ⊂ D(q,40ϖ_2), |γ(r_0)−q| = 40ϖ_2. *If r ∈ I, r < t and |γ(r)−q| < ϖ_2, then r ≥ r_0.* Otherwise let r_1 ∈ [r_0,t] be the time with A(r_1) = 10ϖ_2. By Lemma 23(a) |c_I(r_1)| ≤ K^{−7}, and |γ(r)−γ(r_1)| ≤ 12ϖ_2, so by (7.17) the length of γ([r,r_1]) would be ≤ 30ϖ_2; but it is ≥ 39ϖ_2+29ϖ_2. If r ∈ I, r > t and |γ(r)−q| < ϖ_2, then
the length of γ([t,r]) is ≤ x(r) ≤ K³ϖ_2. (If i = k+1, the times r > r_a do not matter, because r_a ≥ 8Δ.) So Lemma 23 applies with ϖ = K³ϖ_2 to all times that matter; its errors are O(ϵ) with ϵ := K^{70}m/Λ.

*The incoming side, r_0 ≤ r ≤ t.* We use A as coordinate, dA/dr = −X_a, and put G(A) = a−1/X_a. As Re(ζX) = aX_a−κ_tbX_b, dJ_ζ/dA = −G+κ_tbX_b/X_a, and by Lemma 23(a) ∫2Λ|X_b|/X_a dA ≤ CΛ(x_c+ϵϖ_2) ≤ CY_0+1 ≤ D_1. So (7.24) and J_ζ(t^♯) ≥ Ψ−D_1 give ∫_{A(t^♯)}^{A}G ≥ ½νΛ(A−A(t^♯))−3D_1. With A = ϖ_2 it follows that G(A_3) ≥ νΛ/4 for some
A_3 ≤ ϖ_2; *in particular a > 0.* Since λ' ≥ −CK^{3/2}x_d^{1/2}, Lemma 23(a) shows that X_a is an increasing function of A up to an error ≤ m²K^{100}Λ^{−3/2}. So
     G(A'') ≥ G(A')−Λ^{2/3}  if A' ≤ A'' ≤ 40ϖ_2 and X_a(A') ≥ 1/(4Λ);   G(A) < 0 if X_a(A) < 1/(4Λ).                       (7.26)
By Lemma 23(a), for A ≥ m/(10Λ),
     y_j = X_a[(a−m_j/A)+ib+O(ΛKY_0/m)],   dJ_j/dA = −G(A)+m_j/A+O(ΛY_0/m).                               (7.27)
(The relative errors are |X_b|/X_a, B/A and ϵ; note x_c/A ≤ 20Y_0/m. Here and below A ≤ 40ϖ_2 means A ≤ A(r_0). By (7.14) at t^♯, |q−s| ≥ 9ϱ_0, so the term 2X/u in y_j is O(K^6X).) For A ≤ m/(4Λ) the derivative in (7.27) is positive, for A ≥ ϖ_2 it is negative, because G ≥ νΛ/4−Λ^{2/3} there. Let A_j be a maximum point of J_j as a function of A ∈ [m/(10Λ),40ϖ_2]. Then G(A_j) = m_j/A_j+O(ΛY_0/m) > 0, so X_a(A_j) ≥ 1/a ≥ 1/(2Λ), and
A_j ∈ [m_j/(2.1Λ),ϖ_2]. With p(s) = s−1−log s ≥ 0, (7.26) and integration of (7.27) from A_j give
     J_j(A) ≤ J_j(A_j)−m_jp(A/A_j)+K^{62}Y_0  for m/(10Λ) ≤ A ≤ 40ϖ_2;   J_j(A) ≤ J_j(A_j)−m/4 for A < m/(10Λ).                 (7.28)
For the second statement: J_ζ(A)−J_ζ(A_j) ≤ ∫_A^{A_j}G^++D_1 ≤ m_j+K^{62}Y_0+D_1, and |γ−q| ≤ 0.11m/Λ, |γ(A_j)−q| ≥ 0.47m_j/Λ, log(0.11/0.47) < −1.45; so the difference is ≤ −0.45m+K^{62}Y_0+D_1. So on the incoming side 𝒩_j lies in {|A/A_j−1| ≤ δ_p}, δ_p := K^{33}(Y_0/m)^{1/2}. For ½ ≤ A/A_j ≤ 2 we have
     X_a ≥ 1/(5Λ),  m_j/A ≤ 5Λ,  |Im y_j| ≥ ½φ_1ΛX_a, sign Im y_j = sign b,  |y_j| ≤ 12ΛX_a,  |y_j−2| ≥ (φ_1/20)(ΛX_a+m_jX_a/A+2),  |ς| ≤ 2X_a/A.        (7.29)
The bound for |y_j−2|: if ΛX_a ≥ (m_jX_a/A+2)/8 use Im y_j, otherwise Re(2−y_j) ≥ ½(m_jX_a/A+2). The bound for ς: |ς| ≤ |1−c_R|+|c_I| ≤ |λ'|+K⁵(x_c²/A²+ϵ), λ'A ≤ X_a+ϵA. From (7.25) and (7.29)
     2|ẏ_j||y_j−2|^{−2} ≤ C φ_1^{−2}[(X_a/A)|y_j|+m_j(X_a/A)²]/(ΛX_a+m_jX_a/A+2)² ≤ ε_B := K^{103}/m.                       (7.30)

*The exit side, r ≥ t, i ≤ k.* Now Re(ζ(γ(r)−q)) = aA−κ_tbB.
— *κ_tb < 0. Then 𝒩_j contains no r ≥ t.* Let r_3 > t be the time with B(r_3) = K^{−80} (Lemma 23(b) with ϖ = 2K^{−80}). Then Re(ζ(γ(r_3)−q)) ≥ ½φ_1ΛK^{−80}, and from J_ζ(r_3) ≤ Ψ ≤ J_ζ(t^♯)+D_1 we get r_3−t^♯ ≥ ½K^{−130}Λ−D_1−4. As r_3−t ≤ C+log(1/x_c), (t−t^♯)+log(1/x_c) ≥ ⅓K^{−130}Λ. On the piece of length 1/Λ before γ(t^♯)
Re(ζu) varies by ≤ 2 and J_ζ by ≤ D_1+2; so γ needs ≤ D_1+4 units of time for it, and x ≥ 1/(Λ(D_1+4)) at some time of it. As |x'/x| ≤ 3K², x(t^♯) ≥ exp(−K³D_1) and log(1/x_c) ≤ 3K²(t−t^♯)+K³D_1. Hence t−t^♯ ≥ K^{−134}Λ, and for r ≥ t, |γ(r)−q| < ϖ_2 we get J_j(r) ≤ J_ζ(r) ≤ J_ζ(t^♯)+2+2Λϖ_2−K^{−134}Λ ≤ Ψ+3K^{60}m−K^{−134}Λ < Ψ_j−K.
— *κ_tb > 0*, so κ_t = sign b. We use B as coordinate, dB/dr = X_b, X_b ≥ 1.9B. By Lemma 23(b), for m/(10Λ) ≤ B ≤ 40ϖ_2,
     y_j = X_b[(m_j/B−|b|)+iκ_ta+O(ΛK²Y_0/m)],   dJ_j/dB = −|b|+m_j/B−1/X_b+O(ΛK²Y_0/m),   0 ≤ 1/X_b ≤ 0.53/B.                 (7.31)
Hence J_j has on the exit side a maximum point B_j = (m_j/|b|)(1+O(1/m+K²Y_0/(φ_1m))), and as before J_j(B) ≤ J_j(B_j)−m_jp(B/B_j)+K^{64}Y_0 for B ≥ m/(10Λ), and J_j ≤ J_j(B_j)−m/4 for the times r ≥ t with B < m/(10Λ) (the time from B to B_j is ≤ C+0.53 log(B_j/max(B,x_c)), which is much smaller than the gain from the multiplier).
So on the exit side 𝒩_j lies in {|B/B_j−1| ≤ δ_p}. For ½ ≤ B/B_j ≤ 2: ΛX_b ≥ m/5, |Im y_j| ≥ ½φ_1ΛX_b, sign Im y_j = κ_t = sign b, |y_j| ≤ CΛX_b, |y_j−2| ≥ |y_j|/2, X_b/B ≤ 3K², and by (7.25) again 2|ẏ_j||y_j−2|^{−2} ≤ C K²φ_1^{−2}/m ≤ ε_B.

*Positivity.* Let σ = sign b, 𝔞_j = w^{1/2}|E_j| and M_j = φ_1⁴∫_{𝒩_j}𝔞_j²(1+Λx)dr. We proceed as for type A, with χ_j = χ_0(Ψ_j−J_j), on each of the two sides of t: for r < t Ṽ = −∫_r^tdV, for r > t (these times of 𝒩_j lie in E_i) Ṽ = ∫_t^rdV, and E_j(t) = 0 because h_j(q) = 0. So Ṽ = V_0+R_1+R_2, V_0 = E_j(1+2χ_j/(y_j−2)), R_1 = −2∫_r^tE_jχ_jẏ_j(y_j−2)^{−2}du for r < t, and
R_1 = 2∫_t^rE_jχ_jẏ_j(y_j−2)^{−2}du for r > t; the terms with R_2 and the times outside of 𝒩_j, except for the term ∫w|R_1|²α̇, are negligible as before. (Near q use |h_j'|e^{−r} ≤ 9mM²e^{J_ζ}|γ−q|^{m_j−1} for |γ−q| ≤ Λ^{−2}. For r < 0 the additional factor in (7.12) is ≤ (3M)^{8m}, and 2Ψ_j ≥ 2Ψ−2D_1−4m log(2Λ) with Ψ ≥ 40Λϱ_0 by (7.14).) The main term has the density σ𝔞_j²|y_j|²|y_j−2|^{−2}(Im y_j+c_I). On 𝒩_j |y_j| ≥ φ_1/20, so |y_j|²|y_j−2|^{−2} ≥ φ_1²/2000,
and |c_I| ≤ K⁵Y_0/m is much smaller than |Im y_j| ≥ ½φ_1Λx/2 ≥ φ_1/25. So the main term is ≥ 4M_j. *Kernels.* For r < u < t, r ≥ r_0, Θ(r,u) ≤ 2e^{r−u}, since X_a increases with A up to a small error. For r < r_0, r ∈ S, Θ(r,u) ≤ K^{70}(m/Y_0)e^{−(u−r)/2} if u ∈ 𝒩_j: here x(u) ≤ K^{64}m/Λ, and, as in the proof of (7.21), c_R ≥ ½ as long as x < x_d/10.
For t < u < r the corresponding kernel is e^{r−u}x(u)/x(r) ≤ 3e^{−(r−u)} by Lemma 16(b). On each side the values of x and of |y_j| on 𝒩_j are comparable. Hence, with (7.30),
     ∫_{𝒩_j}w|R_1||y_jE_j|dr ≤ CK^{103}m^{−1}∫_{𝒩_j}Λx𝔞_j²dr ≤ K^{310}m^{−1}M_j,   ∫w(|V_0||R_1|+|R_1|²)|α̇|dr ≤ (K^{420}m^{−1}+K^{560}Y_0^{−2})M_j,
where the term with Y_0 comes from r < r_0: (K^{70}(m/Y_0)ε_B)² = K^{346}Y_0^{−2}. Both are ≤ K^{−50}M_j if C_1' ≥ 310. So σ𝔔(h_j,h_j) ≥ 3M_j.
*Different j.* If j ≠ l, then 𝒩_j∩𝒩_l = ∅: from A_jG(A_j) = m_j+O(K^{60}Y_0) and 0 ≤ (AG)' ≤ 5Λ, up to small errors (use λ'A ≤ X_a+ϵA), we get |A_j−A_l| ≥ m_1/(6Λ) ≥ K^{−61}m^{−1/4}max(A_j,A_l), which is much larger than δ_pmax(A_j,A_l), as m ≥ K^{1000}Y_0²; the same holds for B_j, B_l. So in 𝔔(h_j,h_l) only the terms with R_{1j} or R_{1l} are not
negligible. As the values of x on 𝒩_j and 𝒩_l (on the same side) differ at most by the factor K^{65}, these terms are ≤ (K^{400}m^{−1}+K^{460}m^{−1}+K^{560}Y_0^{−2})(M_jM_l)^{1/2} ≤ K^{−46}(M_jM_l)^{1/2}. As in the conclusion for type A we get σ𝔔(h,h) ≥ Σ|c_j|²M_j for h = Σ_{j≤k+2}c_jh_j, and M_j ≥ 1. So (7.13) holds. This finishes the proof of Proposition 20 and of Theorem 3. ∎

**7.10. Theorem 2 from Theorem 3 (added after the audit).** Let N = t^{c_0}, K = N^{small}, and let f be in the good event of 6.1. By Lemma 7 and |F(s_1)| ≥ 1+N^{−1/20} the point s_1 is the only critical point in D(s_1,3N^{−1/2}). If s = s_1, then U(γ(r_2)) ≤ U(s)−N^{−2}, but |U−U(s)| ≤ K²e^{−2t} in D(s,e^{−t}), a contradiction.
So |s−s_1| ≥ 3N^{−1/2}, and γ enters D(s_1,N^{−1/2}) at some time r' in [0,r_2]. In this disc |X| ≤ K²|z−s_1|, hence r_2−r' ≥ (t−log N)/K² ≥ t^{1/2}. So r_2 ≥ T := t^{1/2} (an earlier clock makes the times larger), and by (c) the event of Theorem 3 with this T occurs. This gives Theorem 2 with c_1 = c_3/2 or smaller. So Theorem 2 does not depend on Proposition 13. ∎

## 8. Numerical checks
Programs in `code_A/`, outputs in `code_A/*_output.txt`. They are not used in the proofs.
* `check_second_variation.py`: for four random functions f and h = (z−p)^n, n = 1, 4, the flux law (4.3) holds to 6 digits, and the second-variation identity of Lemma 10 (for a curve that ends on a fixed section, with the boundary term) holds to 2–5 digits.
* `separatrix_stats.cpp`, `analyse_stats.py`: 1.1 million separatrices of saddles in discs D(0,4), clock at the distance 0.1 from the saddle. (1) P(life > t) = 4.1·10^{−2}, 5.6·10^{−4}, 2.8·10^{−5} for t = 1, 2, 3; the local rate decreases from about 4.7 (t = 1.5) to about 3 (t = 3); this is compatible with the limit 2.
  (2) Among the 45 491 separatrices with life > 1 the smallest value of ν_{1/2} is 0.17, and among the 4 253 with life > 3/2 the smallest value of ν_1 is 0.19, while |V_a| takes values below 0.03. So small values of the *whole* functional are much rarer than small values of V_a. This supports (SB), even with an arbitrary power.
* *Tests made by the two readers of Section 7* (programs in `code_A/readers_section7/`): the moving-frame equations (7.7) with complex ϑ, error 4·10^{−12}; Lemma 19 in 18 cases with V(r_2) = 0, 6–9 digits (and the formula fails if V(r_2) ≠ 0); the window of Lemma 17 through a slow stop; Lemma 18(b), (c); the six estimates of Lemma 23 for 734 random
  nonlinear fields; the sign of 𝔔 and 𝔔/(main term) in more than 400 model cases near stops and on slow legs, and in 38 tests on true separatrices of random functions with |ζ| = 100…2000 (ratio 1 ± 0.002, no violation of the sign).

## 9. Bearing on the question, and what stays open
1. The question N066 asks for the order of decay of P{N_z > N}. Known: exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ C exp(−cN). By `targets/neighbour-tail-upper` a point with N neighbours forces ≥ 3N/4 saddles that have a separatrix with a long life. The missing step was called (L1) (one saddle) and (L2) (N saddles at once).
2. (L1) contained three difficulties: (α) the perturbation argument has to be run for exponentially long times, on which trajectories separate like e^{2r}; (β) one has to count how often a separatrix family becomes slow; (γ) the first variation may be small. Theorem 1 removes (α) and (β) completely. For the
   separatrices that matter here (they travel far after they were slow) also the hypothesis on critical points disappears (Corollary 6). What remains is (γ).
3. Theorems 2 and 3 show how to deal with (γ): if the first variation is degenerate, then the second one is not, even in directions that do not disturb the earlier slow passages. So for the separatrices that matter here (L1) holds without any hypothesis, with the rate exp(−T^{c_3}).
   *What is missing for (SB) is the rate.* In Section 7 the life T is divided by a fixed power of the local constant K of f along the curve, and K can be restricted to K ≤ T^{c} only outside an event of probability exp(−T^{c'}). For the rate e^{−cT} one has to admit local constants as large as v^{−p}, v = e^{−cT}.
4. For the farthest neighbour the exponent 8/5 follows from (SB). Theorem 3 gives only exp(−R^{c}) with a small c, which is weaker than the known bound exp(−cR(log R)^{3/2}) from the diameter of the basin. The only lower bound that we know for P{D_z ≥ R} is exp(−CR^{14/5}) (from the lower bound for N_z). So even under (SB)
   the exact exponent for D_z is not known. *(Added: this is out of date. The second text, `constructor_A2.md`, Theorem 5, proves P{D_z ≥ R} ≥ exp(−CR^{8/5}); so under (SB) the exponent for D_z is 8/5.)*
5. *For N saddles* one needs more than (SB). The natural plan: use N perturbations g_1, …, g_N, localized at the saddles; the Jacobian is the determinant of the matrix of the first variations M_a(f,γ_k;g_j), which is diagonally dominant if the saddles are far from each other. For near-connections inside a fixed disc and regular cells
   this is carried out in `targets/neighbour-tail-order-3` (another constructor). For long separatrices it is open. A difficulty that does not occur for one saddle: a bad place of f (with a large local constant) costs only a fixed amount, but it can lie on the way of many of the N separatrices.

## 10. The small-ball hypothesis (SB): what was tried besides Sections 6 and 7
Write N_a(h) = ∫_{−∞}^a e^{−2r}d[h(γ(r))] for h = g/f.
1. *Degeneracy as a mean value property.* N_∞(h) = ∫2e^{−2r}(h(γ(r))−h(s))dr. So N_∞ = 0 means that the discounted occupation measure of γ represents the point s for all harmonic functions. This is impossible for an arc, so ν > 0 always, and P(ν_{AL} < v^q, slow) → 0; the problem is the rate.
2. *Harmonic measure.* The Cauchy transform C(w) = ∫e^{−2r}d log(γ(r)−w) has the jump 2πi e^{−2r} on γ. If |C| ≤ ε far away, then |C| ≤ ε^{ω}, where ω is the harmonic measure of infinity. So a point of γ at the time r, both sides of which can be seen from infinity with harmonic measure ≥ ω_0, forces ν ≥ exp(−C(r+log K)/ω_0).
   This does not exclude curves like a double spiral, whose two ends are hidden.
3. *The geometry has only slowly decaying tails.* The moduli of the channels are controlled by local quantities, which are ≥ k with probability ≥ exp(−Ck²). The two-constants theorem loses exp(exp(modulus)). So the first variation alone gives (SB) only with a rate slower than every power of v. This was the reason to go to the second variation.
4. *The route for all macroscopic separatrices* that was described here in the second version (one long slow leg, second variation with side conditions at the earlier slow places) is carried out in Section 7.

## 11. Literature
*Read:* [NSV] (Sections 1, 4, 8, 12); the project's `paper/gef-basins` (Lemma "melnikov", Theorems A1, A3), `paper/allocation-tails` (Theorem "chains"), and the notes `targets/neighbour-tail-order`, `targets/neighbour-tail-upper`.
For Section 7: T. Royen, *A simple proof of the Gaussian correlation conjecture extended to some multivariate gamma distributions*, Far East J. Theor. Stat. 48 (2014), no. 2, 139–145 (arXiv:1408.1028): P(A∩B) ≥ P(A)P(B) for centred Gaussian measures and symmetric convex sets A, B. Z. Šidák, *Rectangular confidence regions
for the means of multivariate normal distributions*, J. Amer. Statist. Assoc. 62 (1967), 626–633: P{|X_i| ≤ c_i for all i} ≥ ΠP{|X_i| ≤ c_i}. Both are used only in 7.5.
*Searched* (29 and 30 December 2026, web and arXiv): gradient flow of the GEF potential, number of neighbours, separatrices and saddle connections in random gradient flows, quantitative Melnikov arguments for random potentials. Found: [NSV]; M. Sodin's survey arXiv:1003.4237; a paper on local maxima of
white noise spectrograms (arXiv:2210.06721), which quotes E N_z = 8/3; deterministic papers on the splitting of separatrices. For the related allocation to Poisson points see S. Chatterjee, R. Peled, Y. Peres, D. Romik, *Gravitational allocation to Poisson points*, Ann. of Math. 172 (2010). None of
them treats the travel time along separatrices, or the tail of N_z or D_z.
*Verdict:* Theorems 1, 2, 3 and the equivalence in Corollary 4: NEW AS FAR AS WE CAN TELL. *Credit:* the law P{τ_z > t} = e^{−2t} and the use of Liouville's theorem are from [NSV], Section 12.2; the estimates for long curves with U < −M and for long gradient curves are from [NSV], Sections 4–9;
the first variation of a separatrix (Melnikov formula with the weight e^{−2r}) is in [Iva]. New are the combination "rotation + area of the slow set + stability by flux", the use of the second variation, the time-weighted choice of the test functions, and in Section 7 the restriction of the rotation to a box of directions whose small probability cancels.

## 12. Steps an auditor should attack hardest
A second reader went through Sections 4 and 6 line by line on 29 December and tested Lemma 10, (6.5) and the main term of Case F numerically on exact saddle connections of truncated functions. Five small gaps in Section 6 were found and repaired. On 30 December two other readers checked Section 7 line by line (7.0–7.5 and 7.6–7.9); about twenty small gaps and inaccuracies were found and are repaired in this version.
*Theorem 1.* 1. Lemma 3: the identity (4.2) for the flux of the displacement, the bound for the longitudinal part κ, and the continuity argument (J is closed because the bound 0.6μ is strict). 2. Lemma 4, Case 2: the time steps r_j = j/B; the cancellation e^{−2r_j}·(me^{r_j})² is the heart of the proof.
3. Lemma 5(c): the integral equation in the weighted space, the Lipschitz dependence on θ including the clock, and that C_5 does not depend on p, q (A is chosen after C_5, K after A). 4. Step 4 (injectivity): r(θ) stays in [a−r_1,a+2r_1], where (4.9) holds. 5. Step 5: the powers of v. 6. Step 1: Fubini and measurability; the same g for all pairs (s,γ).
*Theorem 2.* 7. Lemma 7: the use of the curve itself (U ≤ U(w) on the later part) to bound f near w; the role of hypothesis (c). 8. Lemma 10: the boundary terms at the section Σ and at ±∞, and the signs. 9. Lemma 12: semiconvexity in p and Fubini. 10. Proposition 13, Case S: that all d-maximal times lie on the last leg with x < x_1; the doubling of ω; the harmonic
measure estimate; that F, not only its leading exponential, is analytic and is compared at Z_R. 11. Case F, Step 4: the bounds with |X(r)|^{−2} for r < u (hypothesis (a) is used here). 12. Section 6.8: the order of the constants δ, ℓ, t, and that φ at θ_0 and at θ belong to the same section.
*Theorem 3.* 13. Lemma 14(i): a point of γ at which |F| < 1 by more than (8K³x)^{1/2} would come from a local maximum; here it is used that γ starts at a saddle. 14. Lemma 15: the additive pigeonhole for max ρ, and that the leg contains no stop. 15. Lemmas 17 and 18: the box (7.4) keeps |ω| small for all times up to r_a, although the
time and the number of slow passages are large; the identification of the leg of γ_ϑ in 18(b). 16. Lemma 19: exact only because V(r_2) = 0. 17. 7.5: the box has a small probability e^{−a}, which must cancel; this uses the classes 𝓔(Y,a), the correlation inequality and Claim 2. 18. Lemma 22, (Z4): the exceptional set of ζ for slow legs.
19. Lemma 24: that Im y has one sign on all near-maximal points, in particular when the curve turns near a stop. 20. Type B: that the multipliers (z−q)^{m_j} give maxima on both sides of the stop with the same sign of Im y_j, and that their near-maximal sets are disjoint. 21. The order of the constants (7.1): each C_j' is chosen after the preceding ones.
*Corollaries.* 22. Corollary 4: the different clocks. Corollary 5: invariance under translations and the union bound over CR⁴ discs. Corollary 6: uniformity in p.

## 13. Proposed text for the sheet N066 (section "Our progress")
```latex
\emph{Separatrices of a single saddle.} Let $\gamma$ be a descending separatrix of a saddle $s\in D(0,1)$, with
the time $r=0$ at the first exit from $D(s,v^8)$, $0<v<1/2$, and let $\nu_a$ be the norm, on the Fock space, of
$g\mapsto\int_{-\infty}^{a}e^{-2r}\,d[(g/f)(\gamma(r))]$, the first variation of the separatrix.
(1) For every $q$ there is $A$, and for all $p,q$ there is $K$, such that with $L=\log(1/v)$ the probability that some
such $\gamma$ satisfies $|\nabla U(\gamma(r))|\ge v^{p}$ for $0\le r\le AL$, $\nu_{AL}\ge v^{q}$, and has a travel time
$>KL$, is $\le Cv$. (Proof: rotate $f$ in the Gaussian space by an angle $\theta\in[0,\ell]$, $\ell$ a power of $v$. The
map $(\theta,r)\mapsto\gamma_\theta(AL+r)$ is injective with Jacobian $\ge ce^{2AL}v^{q}$, and its image lies in the set
of points that are slow for some $\theta$, whose mean area is $\le C(e^{-2T}+\ell)v^{-C}$ by Liouville's theorem.)
(2) Without any hypothesis: the probability that some saddle in $D(0,1)$ has a descending separatrix whose remaining part
after $T$ units of time has diameter $\ge1$ is $\le C\exp(-T^{c})$, with absolute constants $C,c>0$. (Proof: on such a
curve there is one slow passage on which the flux tolerance $e^{-2\rho}$, $\rho(r)=r-\log|\nabla U(\gamma(r))|$, decreases by a factor
$e^{-2\Delta}$, where $\Delta$ is $T$ divided by a power of the local constants of $f$. Restrict the rotation to directions which do not disturb the earlier slow
passages. If the first variation of the passage is degenerate in all these directions, then the second one is not; test
functions $e^{\zeta z}(z-q)^m$.)
By (1), the exponential tail for the travel time of all separatrices, and with it
$\mathbb P\{\max|b-a_z|\ge R\}\le Ce^{-cR^{8/5}}$ for the neighbours $b$ of $a_z$, follows from a small-ball estimate
$\mathbb P\{\nu_{AL}<v^{q}\ \text{or}\ \min_{[0,AL]}|\nabla U(\gamma)|<v^{p}\}\le Cv^{c}$ for the \emph{initial} pieces of
slow separatrices. This estimate is open; so are the exponents $8/5$ and $7/5$.
```
