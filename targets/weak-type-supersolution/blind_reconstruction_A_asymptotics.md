Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): leading asymptotics of the weighted weak-type constant (N027, source (b))

**FINAL VERSION, 22 December 2026, 03:07 PT.** Written from `blind_statements_A_asymptotics.md` alone. No other file of the target folder was opened (some file names of the folder, but no contents, were visible in a status listing of the repository). The proofs were written down (first complete version 02:57 PT) before the literature was searched (03:03–03:07 PT).

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem A, lower bound: liminf C(Q)/(Q log Q) ≥ 4/(8−e), also for C_±, C^{(2)}, C^{(2)}_± | **VALID** | Section 2 |
| Theorem A, upper bound: limsup C(Q)/(Q log Q) ≤ 4/(8−e), also for C_±, C^{(2)}, C^{(2)}_± | **VALID** | Section 3 |
| Theorem B, existence for θ > 4/(8−e) | **VALID** (even with C_θ = 0; here B is the Bellman function itself; the explicit formula mentioned in the statement is not given there, so it was not checked) | Section 4 |
| Theorem B, non-existence for θ < 4/(8−e) | **VALID** | Section 4 |

No correction of the statements is needed. **Black boxes 1 and 2 are not used**: the lower bound is proved directly for ε_J = ±1, and the upper bound contains a proof of C^{(2)}(Q) = O(Q log Q). Black box 3 is used only for the existence of T_εφ and for passing to the limit.

**Route in five lines.** Near a point where φ has a small mean f, the best strategies are nearly invariant under translations in λ. So the value function has the local form −κyλ + κ(c f log(1/f) + f g(y)) − f, y = w/(Qm). Concavity for fixed m means −c g'' ≥ (1+|g'|)². The only other dyadic step, in which m increases, gives g(1) ≥ g(y') − c log 2 + 1 − y'. Both are possible iff c(2−e/4) ≥ 1. Lower bound: run the extremal strategy and average over λ. Upper bound: an explicit supersolution with a cut-off at f ~ 1/(Q log Q), and a stopping argument that removes an error term.

**Notation.** c := 4/(8−e) = 0.75733…; so 4(2c−1) = e·c, 1/2 < 2c−1 < c < 0.76. log⁺ = max(log,0).

## 1. Preliminaries

For the Haar series: if f_J = ⟨φ⟩_J, then (φ,h_J)h_J = ±(f_{J_+}−f_{J_−})/2 on J_±. Let t_J be the value on J of the partial sum of T_εφ over the intervals that strictly contain J. Then t_J is the mean of t_{J_±} and |t_{J_+}−t_{J_−}| = |ε_J||f_{J_+}−f_{J_−}|. T_εφ converges a.e. (black box 3), and T_εφ = t_J + T_ε(φ|_J) on J.

For V = (F,f,λ,w,m) ∈ D_Q let 𝔹(V) be the supremum of |I|^{−1}ω{T_εφ ≥ λ} over all ω, φ, ε with [ω]_{A_1(I)} ≤ Q, ⟨|φ|ω⟩ = F, ⟨φ⟩ = f, ⟨ω⟩ = w, ess inf ω = m, |ε_J| ≤ 1. Let 𝔹_± be the same with ε_J ∈ {−1,1}. The set of such triples is not empty: if w > m take ω = m on I_−, ω = 2w−m on I_+ and φ supported on I_−; if w = m take ω = m.

**Lemma 1.** (a) 0 ≤ 𝔹_± ≤ 𝔹 ≤ w, both are even in f and nonincreasing in λ, 𝔹(V) ≤ C(Q)F/λ and 𝔹_±(V) ≤ C_±(Q)F/λ for λ > 0, and they are homogeneous: 𝔹(sF,f,λ,sw,sm) = s𝔹(V) for s > 0. (b) 𝔹 = w if λ ≤ 0. (c) 𝔹(V) ≥ ½(𝔹(V_+)+𝔹(V_−)) for every admissible splitting; the same holds for 𝔹_± if |λ_+−λ_−| = |f_+−f_−|.

*Proof.* (a) For the symmetry replace (φ,ε) by (−φ,−ε). (b) Take ε = 0. (c) Put nearly optimal data for V_± on I_±. Since w ≤ Qm and m = min(m_+,m_−), the new weight has constant ≤ Q. Choose ε_I with ε_I(f_+−f_−) = −(λ_+−λ_−). Then T_εφ ≥ λ on a point of I_± iff the transform of the piece is ≥ λ_±. ∎

## 2. The lower bound

We prove liminf C_±(Q)/(Q log Q) ≥ c. Since C_± ≤ C ≤ C^{(2)} and C_± ≤ C^{(2)}_± ≤ C^{(2)}, this is enough. Let Q ≥ 3 and Λ_* := C_±(Q)/Q; we may assume that it is finite.

### 2.1 The function p

For m > 0, m ≤ w ≤ Qm, f, λ ∈ ℝ put 𝒫(f,λ,w,m) = sup{𝔹_±(F,f,λ,w,m) − QF : F ≥ |f|m}. Then:

(P1) −Q|f|m ≤ 𝒫 ≤ w; 𝒫 is even in f, nonincreasing in λ, and 𝒫(f,λ,sw,sm) = s𝒫(f,λ,w,m).
(P2) 𝒫(V) ≥ ½(𝒫(V_+)+𝒫(V_−)) if f, λ, w are the means, m = min(m_+,m_−), w ≤ Qm, |λ_+−λ_−| = |f_+−f_−|. (If F_± ≥ |f_±|m_±, then the mean F satisfies F ≥ |f|m.)
(P3) For fixed m, 𝒫 is concave along every segment in {m ≤ w ≤ Qm} with |Δλ| = |Δf|, because it is midpoint concave by (P2) and locally bounded.
(P4) q(λ) := 𝒫(0,λ,Qm,m)/(Qm) does not depend on m, is nonincreasing, 0 ≤ q ≤ 1, q = 1 for λ ≤ 0 (take φ = 0) and q = 0 for λ ≥ Λ_* (there 𝔹_± − QF ≤ (C_±(Q)/λ−Q)F ≤ 0). Moreover 𝒫(0,λ,w,m) ≥ 0 always.

Put p(f,λ,y) := 𝒫(f,λ,m+y(Q−1)m,m)/(Qm) for 0 ≤ y ≤ 1. So w is an affine function of y, y = 1 means w = Qm, p(0,λ,1) = q(λ), p ≥ −|f|.

### 2.2 Three moves

Let f > 0.

**(J)** p(f,λ,1) ≥ ½ p(2f,λ+f,c/2) + ½ μ_Q q(λ−f), μ_Q := μ − (1−c/2)/Q, μ := 2−c/2.
Use (P2) with V_− = (2f,λ+f,w_−,m), V_+ = (0,λ−f,μ_Q Qm,μ_Q m). The value y = c/2 of V_− means w_− = m+(c/2)(Q−1)m, and w_−+μ_Q Qm = 2Qm. As μ_Q ≥ 1, min(m,μ_Q m) = m. By homogeneity 𝒫(V_+) = μ_Q Qm q(λ−f).

**(II)** If K ≥ 1 and Ky ≤ 1, then p(f,λ,y) ≥ K^{−1} p(Kf, λ−(K−1)f, Ky).
Use (P3) on the segment from (Kf,λ−(K−1)f,Ky) (weight 1/K) to (0,λ+f,0) (weight 1−1/K), where p ≥ 0.

**(S)** If c < y < 1, put r_1 = (2c−1)/(2c−y), r_2 = c/(2c−y), π_1 = (r_2−1)/(r_2−r_1), π_2 = 1−π_1. Then p(f,λ,y) ≥ π_1 p(r_1f, λ−(1−r_1)f, 1) + π_2 p(r_2f, λ+(r_2−1)f, c).
Here r_1 < 1 < r_2, π_1r_1+π_2r_2 = 1 and, since 2c−y is multiplied by r_1 resp. r_2, π_1+π_2c = y. Use (P3) with Δλ = Δf.

### 2.3 The function U

For 0 < y ≤ 1 let ŷ := min(y,2c−y) and, for f > 0,

U(f,λ,y) := −yλ + c f log(ŷ/f) − fŷ,  and U(0,λ,y) := −yλ for all y ≥ 0.

**Lemma 2.** (J*) U(f,λ,1) = ½U(2f,λ+f,c/2) + ½U(0,λ−f,μ). (II*) U(f,λ,y) = K^{−1}U(Kf,λ−(K−1)f,Ky) if Ky ≤ c. (S*) U(f,λ,y) = π_1U(r_1f,λ−(1−r_1)f,1)+π_2U(r_2f,λ+(r_2−1)f,c) for c < y < 1. (II**) For 0 < δ < 1−c and K = 1+δ/c: U(f,λ,c) = K^{−1}U(Kf,λ−(K−1)f,c+δ) + d_δ f, d_δ := c log((c+δ)/(c−δ)) − 2δ, 0 ≤ d_δ ≤ C δ³ for δ ≤ 0.1.

*Proof.* (J*) The right side is −(c/4)(λ+f)+cf log(c/(4f))−cf/2−(1−c/4)(λ−f) = −λ+f(1−c)+cf log(c/(4f)). The left side is −λ+cf log((2c−1)/f)−f(2c−1). They agree iff c log(4(2c−1)/c) = c, i.e. 4(2c−1) = ec. (II*) K^{−1}U(…) = −y(λ−(K−1)f)+cf log(y/f)−Kyf = −yλ+cf log(y/f)−fy. (S*) With ỹ = 2c−y ∈ (2c−1,c), ŷ = ỹ along the segment, and U at (rf,λ+(r−1)f,2c−rỹ) is −(2c−rỹ)(λ−f+rf)+crf log(ỹ/f)−r²fỹ, which is affine in r, because the terms r²ỹf cancel. (II**) As K^{−1}(c+δ) = c, K^{−1}U(Kf,…,c+δ) = −c(λ−(δ/c)f)+cf log((c−δ)/(Kf))−f(c−δ), and U(f,λ,c) = −cλ+cf log(c/f)−cf. The difference is cf log(cK/(c−δ))−2δf. The expansion of the logarithm gives d_δ = 2c Σ_{j≥1}(δ/c)^{2j+1}/(2j+1). ∎

### 2.4 The strategy

Fix δ ∈ (0,0.1), f_max ≥ 1, and let 0 < f_0 < f_max. Combine the moves:

(A) p(f,λ,1) ≥ ½μ_Q q(λ−f) + ¼ p(4f,λ−f,c)   [(J), then (II) with K = 2];
(C) p(f,λ,c) ≥ (π_1/K) p(a_1f,λ+f−(2−r_1)Kf,1) + (π_2/K) p(a_2f,λ+f−(2−r_2)Kf,c)   [(II) with K = 1+δ/c, then (S) at y = c+δ],

with a_1 = r_1K = (e/4)a_2, a_2 = r_2K = (c+δ)/(c−δ) > 1, π_1 = δ/(1−c). (Here (2c−1)/c = e/4 was used.)

Start at (f_0,λ_0,1). Apply (A) at every point with y = 1, (C) at every point with y = c, as long as f < f_max; stop when f ≥ f_max. After (A) the factor is 4, after (C) it is a_2 > 1 or a_1 ≥ e/4, and after a factor a_1 the next factor is 4. So the tree is finite. At a stop f_max ≤ f ≤ 4f_max. We get

(2.1)  p(f_0,λ_0,1) ≥ Σ_j ρ_j q(λ_0+σ_j) + Σ_i ρ'_i p(f'_i,λ_0+σ'_i,y'_i),  y'_i ∈ {1,c}.

The numbers do not depend on λ_0. Every change of λ in (A), (C) is at most 3f in absolute value, and f grows geometrically along each branch (in two steps by a factor ≥ min(a_2²,4a_1) > 1). So |σ_j|, |σ'_i| ≤ R with R = R(δ,f_max).

*Bookkeeping.* Let ρ*_j be ρ_j with μ in place of μ_Q.
(i) f is a martingale: Σρ'_if'_i = f_0. Hence Σρ'_i ≤ f_0/f_max.
(ii) Comparing the coefficients of λ_0 when U is expanded along the tree by Lemma 2 we get Σρ*_j+Σρ'_iy'_i = 1.
(iii) Between two consecutive visits to y = 1 the factor of f is at least 4a_1 ≥ e. So at the n-th visit (n = 0,1,…) f ≥ e^nf_0, and by the martingale property the total weight of the n-th visits is ≤ e^{−n}. Hence Σ(ρ*_j−ρ_j) ≤ (1/(2Q))Σ_n e^{−n} ≤ 1/Q.
(iv) Let N be the sum of ρ_vf_v/f_0 over all applications of (C) (ρ_v = weight of the point v). Under the probability weights ρf/f_0 (the f-transform of the tree), log f increases by log 4 at (A); at (C) its mean increase is log K+Σπ_ir_i log r_i ≥ log K ≥ δ/(2c), since x log x is convex and Σπ_ir_i = Σπ_i = 1. As log f ≤ log 4f_max at the end, N ≤ (2c/δ)log(4f_max/f_0).

By Lemma 2, expanding U(f_0,0,1) along the tree,

Σρ*_j(−σ_j) = U(f_0,0,1) − Σρ'_iU(f'_i,σ'_i,y'_i) − d_δf_0N.

Since ŷ'_i ≤ c < 1, U(f'_i,σ'_i,y'_i) ≤ |σ'_i|+cf'_i log(1/f_max). So with C_1 = 1+c log(1/(2c−1))+R/f_max

(2.2)  Σρ*_j(−σ_j) ≥ c f_0 log(f_max/f_0) − C_1f_0 − Cδ² f_0 log(4f_max/f_0).

### 2.5 Integration in λ

By (P2) with (f,λ) = (0,λ_0) → (±f_0,λ_0∓f_0) and the symmetry in f, q(λ_0) ≥ ½Σ_±p(f_0,λ_0±f_0,1). Let R' = R+f_0 and integrate over λ_0 ∈ E := [−R',Λ_*+R']. For |σ| ≤ R' we have ∫_E q(λ_0+σ)dλ_0 = J−σ, J := ∫_E q, because q = 1 on (−∞,0] and q = 0 on [Λ_*,∞). Use (2.1) and p(f'_i,·,·) ≥ −f'_i:

J ≥ Σρ_j(J−σ_j) − f_0(Λ_*+2R').

(The shifts ±f_0 cancel.) By (ii), (iii) 1−Σρ_j ≤ f_0/f_max+1/Q. Since J ≤ Λ_*+R' and Σ(ρ*_j−ρ_j)|σ_j| ≤ R/Q,

Σρ*_j(−σ_j) ≤ (f_0/f_max+1/Q)(Λ_*+R') + f_0(Λ_*+2R') + R/Q.

Take f_0 = (log Q)/Q, divide by f_0 and use (2.2). With δ and f_max fixed and Q → ∞:

(c−Cδ²)(1+o(1)) log Q − O(1) ≤ (1+1/f_max+1/log Q)Λ_* + O(1).

Hence liminf Λ_*/log Q ≥ (c−Cδ²)/(1+1/f_max). Let δ → 0, f_max → ∞. ∎

## 3. The upper bound

We prove limsup C^{(2)}(Q)/(Q log Q) ≤ c.

### 3.1 The functions

Fix c_1 ∈ (c,0.8), δ ∈ (0,1/4], M ≥ 2, a ∈ (0,1). Put ρ := 2M+2, α := 1−1/M. Then 1/2 < 2c_1−1 and

β := (c_1/3) log(4(2c_1−1)/(e c_1)) > 0, because 4(2c_1−1) > ec_1 is equivalent to c_1 > 4/(8−e).

For r > 0, 0 < s ≤ c_1, z := r/s let

L(r,s) := c_1 r log(1+s/r) + K s log(1+r/s) − rs = s h(z) − rs,  h(z) = c_1z log(1+1/z)+K log(1+z),

with a constant K = K(c_1,M) ≥ 4ρ chosen in Lemma 4. For 0 < y ≤ 1 let now ŷ := min(y,2c_1−y). From here on constants (K, K', C_i, Q_1) depend on c_1, δ, M, a, but never on Q.

**Lemma 3.** Let 0 < r ≤ ρ, 0 < s ≤ c_1 and X := (c_1+Kz)/(s(1+z)²). Then L_rr = −X/z, L_ss = −zX, L_rs = X−1, and
(a) X ≥ 1;
(b) L_s ≥ 0, L ≥ 0; if s ≥ 1/2, then L_s ≤ (2c_1+2Kρ)r;
(c) L_r ≤ c_1 log(1+1/r)+K; if s ≥ 1/2, then L_r ≥ c_1 log(1/(2r))−2;
(d) L ≤ r(c_1 log(1+1/r)+K) and L−sL_s = r h'(z) ≤ r(c_1 log(1+1/r)+K).

*Proof.* h'(z) = c_1(log(1+1/z)−1/(1+z))+K/(1+z), h''(z) = −(c_1+Kz)/(z(1+z)²), L_r = h'(z)−s, L_s = h(z)−zh'(z)−r; this gives the second derivatives. (a) If z ≤ 1, s(1+z)² ≤ c_1(1+3z) ≤ c_1+Kz. If z ≥ 1, s(1+z)² ≤ 4sz² = 4rz ≤ Kz. (b) h−zh' = c_1z/(1+z)+K∫_0^z u(1+u)^{−2}du. For s = c_1 the integral is at least z²/(2(1+z)²) and r = c_1z, so L_s ≥ (z²/(1+z))(K/(2(1+z))−c_1) ≥ 0, since 2c_1(1+z) = 2c_1+2r ≤ 4ρ ≤ K. As L_ss ≤ 0, L_s ≥ 0 for all s ≤ c_1; and L → 0 as s → 0. If s ≥ 1/2, then z ≤ 2r and L_s ≤ c_1z+Kz²/2. (c) s ≤ 1 and h'(z) ≤ c_1 log(1+1/z)+K; h'(z) ≥ c_1 log(s/r)−c_1. (d) s log(1+r/s) ≤ r. ∎

**Lemma 4.** K can be chosen so that for 1/2 < y ≤ 1, 0 < y' < 2y−1, 0 < r ≤ ρ/2:

½L(2r,ŷ') − L(r,ŷ) + (y−y')r ≤ −βr.

*Proof.* Let N(r,s) = s log(1+r/s), increasing in s. The left side divided by r is

Ξ = c_1 log((2r+ŷ')/(2r+2ŷ)) + ŷ−ŷ'+y−y' − (K/r)(N(r,ŷ)−N(r,ŷ'/2)).

Here ŷ ≥ 1/2 and ŷ'/2 ≤ c_1/2 < 0.4. *Case r ≤ β/2.* Drop the K-term. If y' ≤ c_1, then with ζ = 2r+y': c_1 log(2r+ŷ')−ŷ'−y' = c_1 log ζ−2ζ+4r ≤ c_1 log(c_1/2)−c_1+4r. If y' > c_1, it is c_1 log(2r+2c_1−y')−2c_1 ≤ c_1 log c_1+2r−2c_1, which is not larger, as log 2 < 1. Next, −c_1 log(2r+2ŷ)+ŷ+y ≤ −c_1 log(2ŷ)+ŷ+y ≤ 2c_1−c_1 log(4c_1−2): on [1/2,c_1] the function 2y−c_1 log(2y) is convex, with the values 1 and 2c_1−c_1 log(2c_1) at the ends, and both are smaller (4c_1−2 < 1.2 and 4c_1−2 < 2c_1); on [c_1,1] the function 2c_1−c_1 log(4c_1−2y) increases. Together Ξ ≤ c_1(1+log(c_1/(8c_1−4)))+4r = −3β+4r ≤ −β. *Case β/2 ≤ r ≤ ρ/2.* The logarithm is ≤ 0 and ŷ+y ≤ 2c_1 < 1.6. So Ξ ≤ 1.6−K·min_{[β/2,ρ/2]}(N(r,1/2)−N(r,0.4))/r ≤ −β for large K. ∎

**Parameters.** K' := K+4+4Kρ; δ_1 := min(δ,β)/(4ρ); for Q ≥ 3

ν := a/(Q log Q),  κ defined by κ(1+δ)(c_1 log(1+1/ν)+K') = α.

So 1/κ = ((1+δ)c_1/α) log Q + O(log log Q). H(f,y) := (1+δ)L(f+ν,ŷ) for f ≥ 0, 0 < y ≤ 1. Let Λ_1 > 0 and ψ(t) := ψ_0((|t|−2Λ_1)_+), ψ_0(u) = δ_1u²/2 for u ≤ 1/δ_1 and u−1/(2δ_1) for u ≥ 1/δ_1. So ψ is even, convex, C^{1,1}, |ψ'| ≤ 1, ψ'' ≤ δ_1, ψ = 0 on [−2Λ_1,2Λ_1], and ψ(±Λ) = 1/κ for Λ := 2Λ_1+1/(2δ_1)+1/κ. For (F,f,t,w,m) with m > 0, F ≥ |f|m, m ≤ w ≤ Qm, t ∈ ℝ let

Φ := QF + w(a+κψ(t)) − am − αQm|f| + κQm H(|f|, w/(Qm))  (|f| ≤ 2M+1),
B̂ := min(w,Φ) if |f| < M,  B̂ := w if |f| ≥ M.

By Lemma 3 (c), (d) and r = f+ν ≥ ν,

(3.1)  κH_f ≤ α,  κH(f,y) ≤ α(f+ν).

**Lemma 5.** (a) Φ ≥ w if M ≤ |f| ≤ 2M+1; so B̂ = min(w,Φ) for |f| ≤ 2M+1. (b) B̂ ≥ 0. (c) B̂ = w if |t| ≥ Λ. (d) If |f| < M and |t| ≤ 2Λ_1, then B̂ ≤ QF+(a+2κ(K+1))w.

*Proof.* H ≥ 0. (a) Φ ≥ Q(F−|f|m)+Qm|f|/M+a(w−m) ≥ Qm. (b) Φ ≥ Q(F−|f|m)+a(w−m). (c) κψ(t) ≥ 1 and w ≥ m. (d) Let y = w/(Qm) ≥ 1/Q. By (3.1) κH(|f|,y)−α|f| ≤ κH(0,y). Since ŷ ≥ min(y,1/2) ≥ 1/Q ≥ ν, H(0,y) ≤ (1+δ)(c_1ν log(1+ŷ/ν)+Kŷ log(1+ν/ŷ)) ≤ (1+δ)(c_1ŷ+Kν) ≤ 2(1+K)y. ∎

### 3.2 Fixed m

**Lemma 6.** For fixed m, Φ is concave along every segment in {|f| ≤ 2M+1, 0 < w ≤ Qm} with |Δt| ≤ |Δf|. Hence B̂ is concave along every segment with fixed m in its domain with |Δt| ≤ |Δf|.

*Proof.* Put y = w/(Qm). Φ/(Qm) is an affine function plus κyψ(t)−α|f|+κH(|f|,y). If Δf = 0, then Δt = 0 and only H(|f|,·) matters, which is concave by Lemma 3 (L_ss ≤ 0, and at y = c_1 the slope falls from (1+δ)L_s to −(1+δ)L_s). Let |Δf| = 1, Δy = η. Where f ≠ 0 and y ≠ c_1, the second derivative divided by κ is at most

yδ_1+2|η|+H_ff+2|H_fy||η|+H_yyη² = yδ_1 − z^{−1}[(1+δ)X(1−ζ)²+2δζ],  ζ := z|η|, z = (|f|+ν)/ŷ,

by Lemma 3 (|H_fy| = (1+δ)(X−1)). Since X ≥ 1 and (1−ζ)²+2δζ ≥ 2δ−δ² ≥ δ, this is ≤ yδ_1−δ/z, and yz ≤ 2(|f|+ν) ≤ 2ρ, so it is ≤ 0. The first derivative is continuous except where f = 0 or y = c_1; there it jumps by 2(−α+κH_f(0,y)) ≤ 0 (see (3.1)) and by −2κ(1+δ)L_s|η| ≤ 0. For B̂: on {|f| < 2M+1} it is min(w,Φ), on {|f| > M} it is w. So it is locally concave on the segment, hence concave. ∎

### 3.3 Monotonicity in m

**Lemma 7.** For fixed (F,f,t,w), B̂ is nonincreasing in m.

*Proof.* Let |f| < M, y = w/(Qm), r = |f|+ν. ∂_mΦ = −a−αQ|f|+κQ(H−yH_y). If y < c_1, H−yH_y = (1+δ)(L−sL_s). If y > c_1, then s = 2c_1−y ≥ 1/2 and H−yH_y = (1+δ)(L−sL_s+2c_1L_s). By Lemma 3, in both cases κ(H−yH_y) ≤ κ(1+δ)r(c_1 log(1+1/ν)+K') = αr. So ∂_mΦ ≤ −a+αQν ≤ −a+a/log Q ≤ 0. ∎

### 3.4 The supersolution property

**Proposition 8.** There is Q_1 such that for Q ≥ Q_1, B̂(V) ≥ ½(B̂(V_+)+B̂(V_−)) whenever F, f, t, w are the means, m = min(m_+,m_−) and |t_+−t_−| ≤ |f_+−f_−|.

*Proof.* If B̂(V) = w, this is clear, since B̂(V_±) ≤ w_±. So let |f| < M and Φ(V) < w. By symmetry let f ≥ 0 and m_− = m ≤ m_+.

*Step 1: |f_±| < 2M+1.* Q(F−mf) ≤ Φ(V) < w ≤ Qm, so F < mf+m. As F ≥ ½m(|f_+|+|f_−|), we get ½(|f_+|+|f_−|)−f < 1. If f_± ≥ 0, then f_± ≤ 2f. If the signs are opposite, the smaller of |f_±| is < 1 and the larger one is < 2f+1.

*Step 2: reductions.* If w_+ ≤ Qm, replace m_+ by m (Lemma 7) and use Lemma 6. Let w_+ > Qm. By Lemma 7 we may assume m_+ = w_+/Q. Put μ = w_+/(Qm), y = w/(Qm), y_− = w_−/(Qm). Then 1 < μ < 2, y = ½(y_−+μ) ≤ 1, so y > 1/2 and 0 < y_− < 2y−1. By Lemma 5 (a) it is enough to show Φ(V) ≥ ½(Φ(V_+)+Φ(V_−)), i.e. D ≥ 0 with

D = ½(μ−1)(a/Q+α|f_+|) + α(½(|f_−|+|f_+|)−f) + κ(H(f,y)−½H(|f_−|,y_−)−½μH(|f_+|,1)) − κT,
T = ½y_−ψ(t_−)+½μψ(t_+)−yψ(t).

Put τ = ½(t_+−t_−), |τ| ≤ ½|f_+−f_−|, r_± = |f_±|+ν ≤ ρ, r = f+ν, and S := a/Q+α|f_+|−κH(|f_+|,1). By Lemma 3 (d) and the definition of κ, αr_+−κH(|f_+|,1) ≥ κc_1r_+ log((1+1/ν)/(1+1/r_+)), and the quotient is ≥ 1 and ≥ r_+/((1+ρ)ν). As a/Q = ν log Q,

(3.2)  S ≥ κc_1r_+ log⁺(r_+/((1+ρ)ν)) + ν(log Q−1) ≥ 0.

Let C_5 ≥ 8 be a constant, chosen in Case II.

*Case I: r_− ≤ C_5r_+.* Fix V and f_±, t_± and let D(μ') be the expression D with μ' ∈ [1,μ] in place of μ and 2y−μ' in place of y_−. D(1) ≥ 0 by Lemma 6 (points with y-coordinates 2y−1 and 1 and the same m). Moreover

D'(μ') = ½S+½κH_y(|f_−|,2y−μ')−½κ(ψ(t_+)−ψ(t_−)).

If 2y−μ' < c_1, then H_y ≥ 0; otherwise H_y ≥ −(1+δ)(2c_1+2Kρ)r_− by Lemma 3 (b). And ½|ψ(t_+)−ψ(t_−)| ≤ |τ| ≤ ½(r_++r_−). So D' ≥ ½S−κC_8r_+ with C_8 = ((1+δ)(c_1+Kρ)+1)(C_5+1). If r_+ ≥ (1+ρ)e^{2C_8/c_1}ν, then ½S ≥ κC_8r_+ by the first term in (3.2). If not, κC_8r_+ ≤ C_9ν ≤ ½ν(log Q−1) ≤ ½S for Q ≥ Q_1. So D' ≥ 0 and D = D(μ) ≥ 0.

*Case II: r_− > C_5r_+.* Then f_− > 0 (otherwise f_+ ≥ |f_−|). Put r̂ = ½r_− = ½(f_−+ν) ≤ ρ/2. Then ν ≤ r_+ ≤ (2/C_5)r̂ ≤ r̂/4. By S ≥ 0 the sum of the first term of D and of −½κμH(|f_+|,1) is ½(μ−1)S−½κH(|f_+|,1) ≥ −½κH(|f_+|,1). From ψ(t±τ) ≤ ψ(t)±ψ'(t)τ+½δ_1τ² and ½(μ−y_−) = y−y_− we get T ≤ (y−y_−)|τ|+½δ_1τ², and |τ| ≤ ½(f_−+|f_+|) ≤ r̂+½r_+, so T ≤ (y−y_−)r̂+½r_++δ_1r̂² ≤ (y−y_−)r̂+½r_++βr̂/8. Lemma 4 (with r = r̂, y' = y_−) gives ½H(f_−,y_−)+(y−y_−)r̂ ≤ (1+δ)L(r̂,ŷ)−βr̂. Hence

D ≥ α(½(f_−+|f_+|)−f) − ½κH(|f_+|,1) + κ(1+δ)(L(r,ŷ)−L(r̂,ŷ)) + (7/8)κβr̂ − ½κr_+.

L(·,ŷ) is concave, so L(r,ŷ)−L(r̂,ŷ) ≥ (r−r̂)L_r(r,ŷ), and r−r̂ = ½(f_++ν). Also r ≤ 2r̂, so L_r(r,ŷ) ≥ c_1 log(1/(4r̂))−2 by Lemma 3 (c), and H(|f_+|,1) ≤ (1+δ)r_+(c_1 log((1+ρ)/r_+)+K) by Lemma 3 (d).
If f_+ ≥ 0, then r−r̂ = ½r_+ and the first term vanishes. So D ≥ (7/8)κβr̂−½κr_+[1+(1+δ)(c_1 log(r̂/r_+)+C_10)], C_10 = c_1 log(4(1+ρ))+K+2.
If f_+ < 0, the first term is α|f_+| and r−r̂ = ½(ν−|f_+|). By (3.1) κ(1+δ)L_r ≤ α, so the term with −½|f_+|L_r is at least −½α|f_+|. In ½κH(|f_+|,1) ≤ ½κ(1+δ)(|f_+|+ν)(c_1 log(1+1/r_+)+K) the part with |f_+| is at most ½α|f_+|. So all terms with |f_+| cancel, and the rest is the same expression with ν in place of the factor r_+ in front of (1+δ)(…). As ν ≤ r_+ and the bracket is positive, the same bound holds.
With x = r_+/r̂ ≤ 2/C_5 we have x[1+(1+δ)(c_1 log(1/x)+C_10)] ≤ β if C_5 is large. We fix such a C_5. Then D ≥ (3/8)κβr̂ > 0. ∎

### 3.5 Conclusion

**Corollary 9.** Let Q ≥ Q_1, [ω]_{A_1(I)} ≤ Q, φ ∈ L¹(I,ω), |ε_J| ≤ 1, t ∈ ℝ. Then |I|^{−1}ω{|t+T_εφ| > Λ} ≤ B̂(⟨|φ|ω⟩_I,⟨φ⟩_I,t,⟨ω⟩_I,ess inf_Iω).

*Proof.* Apply Proposition 8 to the n-th generation: B̂(V_I) ≥ |I|^{−1}Σ|J|B̂(V_J) ≥ |I|^{−1}ω{|t_n| ≥ Λ} by Lemma 5 (b), (c), where t_n is t plus the n-th partial sum. If |t+T_εφ| > Λ at a point, then |t_n| ≥ Λ there for large n. Use Fatou's lemma. ∎

**Removing the error term.** At the start (t = 0) B̂ is only bounded by QF+(small)·w. The following stopping argument removes the second term. For n ≥ 1 let C_n be the best constant in ω{|T_εφ| ≥ λ} ≤ C_n|I|⟨|φ|ω⟩_I/λ for all |ε_J| ≤ 1 with ε_J = 0 if |J| < 2^{−n}|I|. It is finite: |f_J| ≤ F_J/m_J ≤ 2^{n+1}F_I/m_I for the intervals J that matter, so |T_εφ| ≤ 2(n+1)2^{n+1}F_I/m_I; for larger λ the set is empty, and for smaller λ use ω(I) ≤ Qm_I|I|. (F_J = ⟨|φ|ω⟩_J, m_J = ess inf_Jω, w_J = ⟨ω⟩_J.)

Let Q ≥ Q_1, Λ_1 := a^{1/2} log Q, t_I = 0, and let ε be of depth n as above. Let 𝒥 be the family of the maximal J ∈ 𝒟(I) with |t_J| ≥ Λ_1 or F_J ≥ m_JΛ_1/4; 𝒥_1 the J ∈ 𝒥 with F_J ≥ m_JΛ_1/4, and 𝒥_2 = 𝒥∖𝒥_1.
* Outside ⋃𝒥 we have |T_εφ| ≤ Λ_1 < Λ.
* For J ∈ 𝒥_1: ω(J) ≤ Qm_J|J| ≤ (4Q/Λ_1)F_J|J|.
* Let J ∈ 𝒥_2. Then J ≠ I, and its parent J' has |t_{J'}| < Λ_1 and |f_{J'}| ≤ F_{J'}/m_{J'} < Λ_1/4; also |f_J| < Λ_1/4. So |t_J−t_{J'}| ≤ |f_J−f_{J'}| < Λ_1/2 and |t_J| < 2Λ_1. By Corollary 9 on J (with t = t_J) and Lemma 5 (d), ω({|T_εφ| > Λ}∩J) ≤ |J|QF_J+(a+2κ(K+1))ω(J). (If |f_J| ≥ M, this holds because w_J ≤ Qm_J ≤ QF_J.)
* Σ_{𝒥_2}ω(J) ≤ ω{|T_{ε'}φ| ≥ Λ_1} ≤ C_n|I|F_I/Λ_1, where ε'_J = 0 if J is contained in an interval of 𝒥 and ε'_J = ε_J otherwise; then T_{ε'}φ = t_J on J ∈ 𝒥, and ε' is of depth n.

Since Σ_𝒥F_J|J| ≤ F_I|I|, altogether

|I|^{−1}ω{|T_εφ| > Λ} ≤ Q(1+4/Λ_1)F_I + (a+2κ(K+1))C_nF_I/Λ_1.

Apply this to the function (1+η)Λφ/λ and let η → 0: C_n ≤ QΛ(1+4/Λ_1)+χ_QC_n with χ_Q := (a+2κ(K+1))Λ/Λ_1. As Q → ∞ with fixed c_1, δ, M, a: κ → 0, Λ/log Q → b := 2a^{1/2}+(1+δ)c_1/(1−1/M), χ_Q → a^{1/2}b. If a is so small that a^{1/2}b < 1, then for large Q

C_n ≤ QΛ(1+4/Λ_1)/(1−χ_Q) for all n.

If |T_εφ| > λ at a point, the same holds for the truncated transforms with large n. So by Fatou C^{(2)}(Q) has the same bound (first for {|T_εφ| > λ}, then, since λ is arbitrary, for {|T_εφ| ≥ λ}), and

limsup C^{(2)}(Q)/(Q log Q) ≤ b/(1−a^{1/2}b).

Let a → 0, then δ → 0, M → ∞, c_1 → c. ∎

With Section 2 this proves Theorem A for all four constants.

## 4. Theorem B

*Existence.* Let θ > c. By Theorem A there is Q_θ with C(Q) ≤ θQ log Q for Q ≥ Q_θ. Then B := 𝔹 satisfies (i), (ii) by Lemma 1 and (iii) with C_θ = 0.

*Non-existence.* Let B satisfy (i)–(iii) for some Q. Then 𝔹(F,f,λ,w,m) ≤ (θQ log Q+C_θQ)F/λ for λ > 0: with λ_n = λ−η−(n-th partial sum of T_εφ), 0 < η < λ, (ii) and (i) give B(F,f,λ−η,w,m) ≥ |I|^{−1}ω{λ_n ≤ 0}, and T_εφ ≥ λ implies λ_n ≤ 0 for large n; let n → ∞ and then η → 0 in (iii). So C(Q) ≤ θQ log Q+C_θQ. If this holds for all Q ≥ Q_θ, then θ ≥ c by Theorem A. ∎

## 5. Where the constant comes from (explanation, not used in the proofs)

Normalise F by the price Q per unit of ⟨|φ|ω⟩ and all weights by Qm. By homogeneity the value for f = 0 is y·q(λ), y = w/(Qm). Near a point λ_0 with slope q'(λ_0) = −κ and for small f the value is −f−κyλ+κG(f,y)+const with G = c f log(1/f)+f g(y): the boundary values −κyλ for f = 0 are invariant under λ → λ+s up to a term linear in y, and y is a martingale.

* *Fixed m.* Concavity in the directions (Δf,Δλ,Δy) = (1,±1,η) is −c+2|η|(1+|g'|)+g''η² ≤ 0 (after scaling η by f), i.e. (A) −c g'' ≥ (1+|g'|)². Equality gives g = c log ŷ−ŷ with ŷ = min(y,2c−y) (the maximum of g is at y = c). On (0,1] this needs 2c > 1.
* *Growing m.* In a dyadic step w_+ ≤ 2w, so m can grow at most by the useful factor μ = w_+/(Qm) ≤ 2. The best such step has f_+ = 0, f_− = 2f and gives (B) g(y) ≥ g(y')−c log 2+y−y'. The worst case is y = 1, y' = c/2, μ = 2−c/2: 1−2c+c log(2c−1) ≥ c log(c/2)−c+1−c log 2, i.e. log(4(2c−1)/c) ≥ 1.
* *Cut-off.* The slope of the value at f = 0+ is −1+κ(c log(1/f)+O(1)); it must be ≤ 0 down to the scale f ~ 1/Q, where the losses caused by w ≥ m become visible. So κ·c log Q ≈ 1 and C(Q)/Q ≈ 1/κ ≈ c log Q.

The extremal strategy is a cycle: y = 1 → (step with growing m) y' = c/2 → (f grows, y grows) y = c → a random walk in y on [c,1], reflected at c, until y = 1. The cycle without the random walk gives only 0.74673.

*Remark (heuristic, not proved here).* The constant depends on the dyadic structure. Without steps with growing m, (A) alone gives c = 1/2 (martingales with continuous paths). If steps with arbitrarily small probability were allowed (general filtrations), then (B) would hold for all μ, and the same local analysis gives c = 2.

## 6. Computer checks (not used in the proofs)

Folder `code_blind_A_asymptotics/`, results in `outputs.txt`; one process at low priority.
* `check_lower.py`: the identities of Lemma 2 at random points (errors < 10^{−14}); the strategy tree of Section 2.4: Σρ*_j = 1 up to O(f_0/f_max), Σρ'_if'_i = f_0, and gain/(f_0 log(f_max/f_0)) = 0.7571 for δ = 0.01, log Q = 400 (c = 0.75733).
* `check_upper.py` (50 digits, log Q up to 10^{20}): Lemma 3 (a), Lemma 4, the quadratic form in Lemma 6, Lemma 7 and D ≥ 0 in Proposition 8 at random points for three sets of parameters; all inequalities hold with positive margins.
* `check_local.py`: the least c for which (A) and (B) have a solution, found numerically, is 0.75733. Negative control: with c_1 = 0.757 < c the quantity D is negative at y = 1, μ = 2−c_1/2, f_+ = 0; with c_1 = 0.7574 > c it is positive.

A direct computation of the Bellman function for moderate Q was not made. It could not decide the constant, because the corrections are of relative size (log log Q)/log Q.

## 7. Comments

* *Special cases.* Q = 1 is not covered (the claim is a limit). The statement is not trivial: single steps only give bounds of order Q; the logarithm comes from about log Q scales of f.
* *Where the hypotheses enter.* |λ_+−λ_−| ≤ |f_+−f_−| (Lemmas 2 and 6); w ≤ Qm (y ≤ 1); w ≥ m (cut-off at f ~ 1/Q: loss (1−c/2)/(2Q) in (J), monotonicity in m in Lemma 7); dyadic steps (μ < 2 in Proposition 8).
* *Two-sided problem.* ψ is even and vanishes near 0, so the same function treats {T_εφ ≥ λ} and {|T_εφ| ≥ λ}.
* *Rate.* The proof gives no rate. Formally κ^{−1} = c log Q+O(log log Q) for fixed parameters, but the parameters have to tend to their limits.

## 8. Literature (searched after the proofs were written)

* Order of magnitude, upper bound: A. Lerner, S. Ombrosi, C. Pérez (2009) for singular integrals; A. Osękowski, *Weighted inequalities for martingale transforms and stochastic integrals*, Mathematika 63 (2017), 433–450, Theorem 1.2, for continuous-path stochastic integrals, with a statement for Haar multipliers; absolute constants, not computed.
* Lower bounds for martingale transforms: F. Nazarov, A. Reznikov, V. Vasyunin, A. Volberg, Anal. PDE 11 (2018), 2089–2109 (arXiv:1612.03958, arXiv:1506.04710): C(Q) ≥ cQ(log Q)^{1/3}; there the Bellman function of five variables and its domain are those of the statement. P. Ivanisvili, A. Volberg, arXiv:1711.10578, Theorem 3.2: ≥ cQ log Q with an absolute c > 0 for a sequence Q → ∞, following A. Lerner, F. Nazarov, S. Ombrosi (Hilbert transform).
* Searches: web search on the exact constant, the leading asymptotics and best constants for A_1 weights and martingale transforms; arXiv listings. No value of the limit of C(Q)/(Q log Q), and not even its existence, was found. **Literature verdict: new as far as I can tell.** Known are the order Q log Q and the Bellman set-up.
* No page of this project was opened or appeared in the search results.
