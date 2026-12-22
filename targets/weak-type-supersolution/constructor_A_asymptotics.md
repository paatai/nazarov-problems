Curated by Paata Ivanisvili

# N027 (b), second part: the exact leading asymptotics C(Q) = (4/(8−e)+o(1)) Q log Q

**Problem:** N027, source (b) (arXiv:1612.03958, §3.2: "to find the function 𝐁 … and then to find the constant we are interested in: C(Q)").
**Times (PT):** idea and numerics 21 December 2026, 23:55; both proofs 22 December, 00:35; this version 01:24.
**Relation to the first part:** this file supplements `constructor_A.md` (explicit supersolution of the sharp order, finished and unchanged). From there only Step 8 (from a supersolution to the weak-type bound) and the a priori bound C(Q) = O(Q log Q) are used.

**Status: PROVED.** With θ\* = 4/(8−e) = 0.757329… we prove lim_{Q→∞} C(Q)/(Q log Q) = θ\*, for one-sided and for two-sided level sets and for multipliers ε_J = ±1 as well as |ε_J| ≤ 1. For every θ > θ\* there is an *explicit* supersolution that gives C(Q) ≤ θ Q log Q + C_θ Q for large Q; for θ < θ\* there is none. So the constant in C(Q) ≍ Q log Q is determined; before, only liminf ≥ 1/432 was known from below.
**Not claimed:** the exact function 𝐁_Q or the exact number C(Q) for a given Q (still open); a rate of convergence; anything about C_θ as θ → θ\*; non-dyadic operators.

---

## 1. Claims (self-contained)

**Notation.** log is the natural logarithm. I is a dyadic interval, 𝒟(I) the family of its dyadic subintervals, h_J the Haar functions with ‖h_J‖_2 = 1, ⟨g⟩_J the mean over J; for a weight ω > 0 on I, ω(E) = ∫_Eω and [ω]_{A_1(I)} = sup_{J∈𝒟(I)}⟨ω⟩_J/ess inf_Jω. T_εφ = Σ_{J∈𝒟(I)}ε_J(φ,h_J)h_J. C(Q) is the best constant in

(1/|I|) ω{t ∈ I: T_εφ(t) ≥ λ} ≤ C ⟨|φ|ω⟩_I/λ for all I, [ω]_{A_1(I)} ≤ Q, φ ∈ L¹(I,ω), |ε_J| ≤ 1, λ > 0.  (1)

C^{(2)}(Q): the same with |T_εφ(t)| ≥ λ. C_±(Q), C^{(2)}_±(Q): the same two constants for ε_J ∈ {−1,1} only. (C(Q) is the constant of the sheet.)

> **Theorem A.** Let θ\* = 4/(8−e). Then C(Q)/(Q log Q) → θ\* as Q → ∞. The same holds for C^{(2)}(Q), C_±(Q) and C^{(2)}_±(Q).

As in `constructor_A.md` let D_Q = {V = (F,f,λ,w,m) ∈ ℝ⁵: m > 0, F ≥ |f|m, m ≤ w ≤ Qm}; an *admissible splitting* is a triple V, V_+, V_− ∈ D_Q such that F, f, λ, w of V are the means of those of V_±, m = min(m_+,m_−) and |λ_+−λ_−| ≤ |f_+−f_−|.

> **Theorem B.** For every θ > θ\* there are finite C_θ, Q_θ such that for each Q ≥ Q_θ the explicit function B: D_Q → [0,∞) of formula (9) below satisfies
> (i) 0 ≤ B ≤ w, and B = w if λ ≤ 0;
> (ii) B(V) ≥ ½(B(V_+)+B(V_−)) for every admissible splitting;
> (iii) B(F,f,λ,w,m) ≤ (θ Q log Q + C_θ Q) F/λ if λ > 0.
> If θ < θ\*, there are no C_θ, Q_θ for which functions with (i)–(iii) exist for all Q ≥ Q_θ.

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorem A, lower bound for C(Q), C^{(2)}(Q) | [proved] §3 (self-contained) |
| Theorem A, lower bound for C_±(Q), C^{(2)}_±(Q) | [proved] §3 and C_± = C (Theorem 2 of `targets/weak-type-multipliers/constructor_A.md`) |
| Theorem A, upper bound (all four constants), Theorem B | [proved] §4 |
| one-step inequality for B_1 on 3·10⁷ random and adversarial splittings, four choices of θ (0.77–0.95), Q = 10⁸, 10¹⁴, 10⁶⁰, parameters chosen by the rules (P0)–(P5): no violation; violations appear when θ < θ\* or when a condition is dropped | [numerical], `code_A/asymptotics_checks.py`, `.log` |
| growth rate (per unit of the logarithm of the range of |φ|) in the limit problem on a lattice, σ ∈ ℤ/16: without jumps over w = Qm 0.497–0.498 (theory 1/2); with dyadic jumps 0.819, 0.787, 0.779, 0.775, 0.768 for ranges up to 64, 128, 256, 512, 1024, decreasing (theory 0.7573) | [numerical], `code_A/reduced_lattice.c`, `.log` |
| Lemma 4 as a linear program on grids σ ∈ ℤ/K: smallest feasible θ = 0.7547, 0.7567, 0.7572, 0.7573, 0.7573 for K = 8, 16, 32, 64, 128; without (5): 0.4894, 0.4974, 0.4993, 0.4998, 0.5000 | [numerical], `code_A/limit_problem_lp.py`, `.log` |
| lattice values of C(Q)/Q (one-sided) for Q = 2, 4, 8, 16, 32: 2.27, 2.65, 3.03, 3.44, 3.89; the difference C(Q)/Q−θ\* log(Q²/C(Q)) is 2.37, 2.34, 2.30, 2.28, 2.29 | [numerical], `code_A/full_lattice.c`, `.log` |
| exact 𝐁_Q and C(Q) for fixed Q | open, not claimed |

**Idea.** Let K = C(Q), let w = Qmσ, and look at the exact function at the scale |φ| ≈ e^{−L}, 1 ≪ L ≪ log Q. Up to small errors it is Qm[σα(ψ)+|φ|(G(σ)+θL+const)] with α ≈ |ψ|: a function that grows like the logarithm of the scale. The number θ is the growth rate: K/Q must pay for log Q scales, so K ≈ θ Q log Q. The function |φ|(G(σ)−θ log|φ|)+σ|ψ| is concave along steps with |dψ| = |dφ| if and only if **e^{(G(σ)+σ)/θ} and e^{(G(σ)−σ)/θ} are concave** in σ ∈ (0,1). A jump over the boundary w = Qm raises m; the most profitable one brings φ to 0 and gives the condition **2N(σ) ≥ N(σ′) for σ′ < σ, N = e^{(G−σ)/θ}**. These three conditions can be satisfied if and only if θ ≥ 4/(8−e). The lower bound makes this precise by averaging the exact function over ψ and over all scales; the upper bound uses the extremal G to write down a supersolution.

## 3. The lower bound: liminf C(Q)/(Q log Q) ≥ θ\*

### 3.1 The exact function
Let Q ≥ 2, K = C(Q), k = K/Q. There is an absolute constant C_0 with k ≤ C_0 log Q (Corollary 2 of `constructor_A.md`, or §4 below). For x,y ∈ ℝ and 0 < m ≤ w ≤ Qm let

V(x,y,w,m) = sup{ |I|^{−1}ω{ψ ≥ 1} − K⟨|φ|ω⟩_I },

the supremum over all step functions φ, ω > 0 on I and all |ε_J| ≤ 1 with [ω]_{A_1(I)} ≤ Q, ⟨φ⟩_I = x, ⟨ω⟩_I = w, min_Iω = m, and ψ = y+T_εφ. (Such ω exist: ω = m on a small dyadic E ⊂ I and ω constant on I∖E; the dyadic J with E ⊂ J have means ≤ w, on all others ω is constant.)

**(V1)** *V(X) ≥ ½(V(X_+)+V(X_−)) if X, X_± are in the domain of V, x, y, w of X are the means of those of X_±, m = min(m_+,m_−), |y_+−y_−| ≤ |x_+−x_−|.* Put near-optimal triples on the two halves of I; the first multiplier is ε_I = (y_+−y_−)/(x_+−x_−), and ⟨ω⟩_I/min_Iω = w/m ≤ Q. ∎

**(V2)** *−K|x|m ≤ V ≤ w−K|x|m; and V = w−K|x|m if y+|x| ≥ 1.*
*Proof.* ⟨|φ|ω⟩ ≥ m|x| gives the upper bound. Let ω be admissible, ω = m on a dyadic interval E, |E| = η|I|, φ = x/η on E and φ = 0 off E. The cost K⟨|φ|ω⟩ is K|x|m; this gives the lower bound. Let y+|x| ≥ 1. If x ≥ 0 take all ε_J = −1, so ψ = y−(φ−x) = y+x ≥ 1 off E; if x < 0 take all ε_J = 1, so ψ = y+φ−x = y+|x| ≥ 1 off E. The level set has ω-measure ≥ ω(I)−m|E|; let η → 0. ∎

By (V1), (V2), for fixed m the function V is concave on every segment with |dy| ≤ |dx| (midpoint concave and locally bounded). In particular it is concave in w, and for fixed (w,m) it is concave on all lines of the directions (1,1), (1,−1), hence continuous in (x,y).

**(V3)** *V(−x,y,w,m) = V(x,y,w,m) (change the signs of φ and ε); V(x,y,tw,tm) = tV(x,y,w,m), t > 0.*

**(V4)** *V(x,y,w,m′) ≥ V(x,y,w,m) if w/Q ≤ m′ ≤ m.*
*Proof.* Let (φ,ω,ε) be near-optimal for (x,y,w,m), constant on the intervals of generation N. Go down from I to an interval L of generation N, always to a half with the smaller mean of ω (either, if equal). So all intervals on this path have ω-means ≤ w. Let E ⊂ L be dyadic, |E| = 2^{−n}|L|; let ω′ = m′ on E, ω′ = const on L∖E with the same integral over L, ω′ = ω off L. As m′ ≤ m ≤ ω_L (the value of ω on L), the constant is ≥ ω_L and min ω′ = m′. Check J ∈ 𝒟(I): if J ⊃ L, then J is on the path and ⟨ω′⟩_J = ⟨ω⟩_J ≤ w ≤ Qm′; if E ⊊ J ⊂ L, then ⟨ω′⟩_J ≤ ⟨ω′⟩_L = ω_L ≤ w ≤ Qm′ (E has a larger share of J than of L); all other J do not meet L or ω′ is constant on J. So [ω′] ≤ Q, ⟨ω′⟩_I = w. As n → ∞, ω′{ψ ≥ 1} and ⟨|φ|ω′⟩ tend to ω{ψ ≥ 1} and ⟨|φ|ω⟩. ∎

**(V5)** *V(x,0,w,m) ≤ 0*, by (1) with λ = 1, C = K.

**(V6)** *V(0,y,w,m)−K|x|m ≤ V(x,y,w,m) ≤ V(0,y,w,m); and V(0,1−z,w,m) ≥ w−Kzm for z ≥ 0.*
*Proof.* s ↦ V(s,y,w,m) is concave and even, which gives the upper bound; and for T > |x| it gives V(x,·) ≥ (1−|x|/T)V(0,·)+(|x|/T)V(T,·) ≥ (1−|x|/T)V(0,·)−K|x|m; let T → ∞. Next, s ↦ V(s,1−z+s,w,m) is concave; at s = z/2 it is w−Kzm/2 by (V2), at s = −T it is ≥ −KTm. So V(0,1−z,w,m) ≥ (T/(T+z/2))(w−Kzm/2)−((z/2)/(T+z/2))KTm → w−Kzm. ∎

### 3.2 The part of V below the chord
For y ≤ 1, 1/Q ≤ σ ≤ 1 let α(y) = V(0,y,Q,1)/Q, v(x,y,σ) = V(x,y,σQ,1)/Q, u = v−σα(y).

> **Lemma 1.** (a) α is convex on (−∞,1], α(0) = 0, α(y) ≥ 1−k(1−y) for y ≤ 1, and 0 ≤ α(y) ≤ y for 0 ≤ y ≤ 1. In particular k ≥ 1.
> (b) −k|x|−1/Q ≤ u(x,y,σ) ≤ 0 for 0 ≤ y ≤ 1.
> (c) If |Y| ≤ |X|, y±Y ∈ [0,1], D ∈ ℝ, σ±D ∈ [1/Q,1], then u(x,y,σ) ≥ ½Σ_±u(x±X,y±Y,σ±D)+½D(α(y+Y)−α(y−Y)).
> (d) If |Y| ≤ |x|, y±Y ∈ [0,1], D ≥ 0, σ−D ≥ 1/Q (σ+D > 1 is allowed), then u(x,y,σ) ≥ ½u(2x,y−Y,σ−D)+½D(α(y+Y)−α(y−Y))−1/(2Q).

*Proof.* (a) Let z > 0. With φ = zφ′ we have ψ = 1−z+zT_εφ′ ≥ 1 iff T_εφ′ ≥ 1; so α(1−z) is a supremum of functions A−kzB of z with A, B independent of z, and it is convex in z > 0. By (V6), (V2), 1−kz ≤ α(1−z) ≤ 1, and α(1) = 1, so α is continuous at 1 and convex on (−∞,1]. By (V2) α ≥ 0, by (V5) α(0) ≤ 0. Convexity gives α(y) ≤ y on [0,1]. Finally 0 = α(0) ≥ 1−k.
(b) Upper bound: V(x,y,σQ,1) ≤ V(0,y,σQ,1) ≤ V(0,y,σQ,σ) = σQα(y) by (V6), (V4) (with m′ = σ = w/Q), (V3). Lower bound: V(0,y,·,1) is concave on [1,Q] and ≥ 0, so V(0,y,σQ,1) ≥ ((σQ−1)/(Q−1))Qα(y) ≥ σQα(y)−1; use (V6).
(c) (V1) with m_± = 1 gives v(x,y,σ) ≥ ½Σv(x±X,y±Y,σ±D). Insert v = u+σα and use ½Σ_±(σ±D)α(y±Y) = σ·½Σ_±α(y±Y)+½D(α(y+Y)−α(y−Y)) and ½Σ_±α(y±Y) ≥ α(y).
(d) If σ+D ≤ 1, use (c) with X = −x and u(0,·,·) ≥ −1/Q. If σ+D > 1, use (V1) with X_+ = (0,y+Y,(σ+D)Q,σ+D) and X_− = (2x,y−Y,(σ−D)Q,1): the ratio w_+/m_+ is Q, min(m_+,m_−) = 1, the means are x, y, σQ. By (V3), V(X_+) = (σ+D)Qα(y+Y). So v(x,y,σ) ≥ ½(σ+D)α(y+Y)+½(σ−D)α(y−Y)+½u(2x,y−Y,σ−D); conclude as in (c). ∎

### 3.3 Averaging in y
Let 0 < ϵ < 1/4, Q ≥ 1/ϵ, η = ϵ/k ≤ ϵ, and ϕ(x,σ) = ∫_η^{1−η}u(x,y,σ)dy. So −k|x|−1/Q ≤ ϕ ≤ 0, ϕ is even and continuous in x.

> **Lemma 2.** (a) If |X| ≤ η, |x±X| ≤ η, σ±D ∈ [1/Q,1], then ϕ(x,σ) ≥ ½Σ_±ϕ(x±X,σ±D)+(1−2ϵ)|D||X|−2ϵ|X|.
> (b) If |2x| ≤ η, D ≥ 0, σ−D ≥ 1/Q, then ϕ(x,σ) ≥ ½ϕ(2x,σ−D)+(1−2ϵ)D|x|−2ϵ|x|−1/(2Q).

*Proof.* (a) Integrate Lemma 1(c) over y ∈ [η,1−η], with Y = X or Y = −X such that DY = |D||X|; put d = |X| ≤ η. The integral of u(x±X,·,σ±D) over the shifted interval [η±Y,1−η±Y] ⊂ [0,1] is at least ϕ(x±X,σ±D)−d(k|x±X|+1/Q) ≥ ϕ(x±X,σ±D)−2ϵd, because −k|x|−1/Q ≤ u ≤ 0. The last term of (c) gives ½|D|∫_η^{1−η}(α(y+d)−α(y−d))dy = ½|D|(∫_{1−η−d}^{1−η+d}α−∫_{η−d}^{η+d}α) ≥ ½|D|·2d((1−kη)−η) ≥ (1−2ϵ)|D|d, by α(y) ≥ 1−k(1−y) in the first and α(y) ≤ y in the second integral.
(b) The same with Lemma 1(d), Y = |x|; only one shifted term occurs, with the factor ½ and |2x| ≤ η. ∎

### 3.4 Averaging over the scales
Let L_0 = log(2/η) = log(2k/ϵ), L_1 = log(ϵQ), and h(L,σ) = e^Lϕ(e^{−L},σ). For L_0−log 2 ≤ L ≤ L_1 we have e^L/Q ≤ ϵ, so **−k−1 ≤ h ≤ 0**. h is continuous in L, and concave in σ ∈ [1/Q,1] (Lemma 2(a) with X = 0).

> **Lemma 3.** Let L_0 ≤ L ≤ L_1. (a) If |ξ| < 1, σ±D ∈ [1/Q,1]: h(L,σ) ≥ ½Σ_±(1±ξ)h(L−log(1±ξ),σ±D)+(1−2ϵ)|D||ξ|−2ϵ|ξ|.
> (b) If D ≥ 0, σ−D ≥ 1/Q: h(L,σ) ≥ h(L−log 2,σ−D)+(1−2ϵ)D−3ϵ. (c) If σ±D ∈ [1/Q,1], D ∈ ℝ: h(L,σ) ≥ h(L−log 2,σ+D)−3ϵ.

*Proof.* Let x = e^{−L} ≤ η/2. (a) Lemma 2(a) with X = ξx, multiplied by e^L; e^Lϕ((1±ξ)x,·) = (1±ξ)h(L−log(1±ξ),·). (b) Lemma 2(b), multiplied by e^L; e^L/(2Q) ≤ ϵ/2. (c) Lemma 2(a) with X = x; the term with x−X = 0 is ½e^Lϕ(0,·) ≥ −e^L/(2Q) ≥ −ϵ/2. ∎

*Averages.* Fix ϵ; o(1) and O(1) refer to Q → ∞. Let Λ = log Q, R = √Λ. As 1 ≤ k ≤ C_0Λ, L_1−L_0 = (1+o(1))Λ. Let χ be continuous, χ = 1 on [L_0+2R,L_1−2R], χ = 0 off [L_0+R,L_1−R], affine on the two ramps S = [L_0+R,L_0+2R], S′ = [L_1−2R,L_1−R]; Z = ∫χ = (1+o(1))Λ. Put

H(σ) = Z^{−1}∫h(L,σ)χ(L)dL,  ϑ(σ) = −Z^{−1}∫h(L,σ)χ′(L)dL = Z^{−1}(mean of h(·,σ) over S′ − mean over S).

Then |ϑ| ≤ (k+1)/Z, and for every fixed a ∈ ℝ, uniformly in σ,

Z^{−1}∫h(L−a,σ)χ(L)dL = H(σ)−aϑ(σ)+o(1).  (2)

Indeed the left side is Z^{−1}∫h(L,σ)χ(L+a)dL, and |χ(L+a)−χ(L)−aχ′(L)| is ≤ 2|a|/R and vanishes off a set of measure ≤ 8|a|; so the error is ≤ 16a²(k+1)/(RZ) = O(Λ^{−1/2}).

*ϑ does not depend on σ in the limit.* Let 0 < c < ½, σ,σ′ ∈ [c,1−c], n = ⌈2/c⌉, Q ≥ 2/c. Apply Lemma 3(c) n times with steps |D| ≤ c/2 from σ to σ′: h(L,σ) ≥ h(L−n log 2,σ′)−3nϵ for L_0+n log 2 ≤ L ≤ L_1. (3) The means of h(·,σ′) over two intervals of length R that differ by the shift n log 2 differ by at most n(log 2)(k+1)/R. Hence the means of h(·,σ) and h(·,σ′) over S differ by O_c(√Λ), and the same for S′; so sup_{σ,σ′∈[c,1−c]}|ϑ(σ)−ϑ(σ′)| = O_c(Λ^{−1/2}) → 0. By (3) and (2) also |H(σ)−H(σ′)| ≤ n(k+1)/Z+3n+o(1), which is bounded by a constant that depends only on c (not on ϵ).

*Limit.* Let κ\* = liminf_{Q→∞}C(Q)/(Q log Q) = liminf k/Λ. Choose Q_j → ∞ with k/Λ → κ\*, ϑ(½) → θ_ϵ ∈ [−κ\*,κ\*], and H(·)−H(½) → G_ϵ locally uniformly on (0,1) (the functions H are concave, and bounded on compact sets after subtraction of H(½)). Multiply Lemma 3(a), (b) by χ(L)/Z, integrate, use (2) and let j → ∞. This gives (4), (5) below for (G_ϵ,θ_ϵ) with additional errors ≤ 3ϵ(1+|D|) on the right side. Now let ϵ → 0 along a sequence (the bounds for G_ϵ on compact sets are uniform). We get a concave G: (0,1) → ℝ and θ ∈ ℝ with **θ ≤ κ\*** and

G(σ) ≥ ½Σ_±(1±ξ)[G(σ±D)−θ log(1±ξ)]+|D||ξ|,  |ξ| < 1, σ, σ±D ∈ (0,1);  (4)
G(σ) ≥ G(σ′)−θ log 2+σ−σ′,  0 < σ′ ≤ σ < 1.  (5)

### 3.5 The limit problem
> **Lemma 4.** If G is concave on (0,1) and (4), (5) hold with some θ ∈ ℝ, then θ ≥ 4/(8−e).

*Proof.* *θ > 0.* Σ(1±ξ)log(1±ξ) ≥ 0. If θ ≤ 0, then (4) gives G(σ) ≥ ½Σ(1±ξ)G(σ±D)+|D||ξ|. Let G be differentiable at σ and take ξ = ½ or −½ such that ξDG′(σ) ≥ 0. The right side is G(σ)+ξDG′(σ)+½|D|+o(D) > G(σ) for small D, a contradiction.

*Linearization.* Let s ∈ {1,−1}. In (4) replace |D||ξ| by the smaller number sDξ = ½Σ_±(1±ξ)(±sD), put a_± = G(σ±D)±sD, and choose 1±ξ = 2e^{a_±/θ}/(e^{a_+/θ}+e^{a_−/θ}). The right side becomes θ log(½(e^{a_+/θ}+e^{a_−/θ})). So e^{G(σ)/θ} ≥ ½Σ_±e^{(G(σ±D)±sD)/θ}; multiply by e^{sσ/θ}: the function e^{(G(σ)+sσ)/θ} is midpoint concave, and it is continuous. Hence

**N_−(σ) = e^{(G(σ)−σ)/θ} and N_+(σ) = e^{(G(σ)+σ)/θ} = e^{2σ/θ}N_−(σ) are positive and concave on (0,1), and 2N_−(σ) ≥ N_−(σ′) for σ′ ≤ σ** (this is (5)).

If θ ≥ 1 we are done, so let θ < 1.
1. N_+ is concave and positive on (0,θ], so N_+(θ/2) ≥ ½N_+(θ), i.e. e·N_−(θ/2) ≥ ½e²N_−(θ): N_−(θ/2) ≥ (e/2)N_−(θ).
2. For the same reason N_+(θ−h) ≥ (1−h/θ)N_+(θ), 0 < h < θ, i.e. N_−(θ−h) ≥ (1−h/θ)e^{2h/θ}N_−(θ) = (1+h/θ+O(h²))N_−(θ). So the slope of the concave function N_− to the right of θ is at most −N_−(θ)/θ, and N_−(σ) ≤ (2−σ/θ)N_−(θ) for θ ≤ σ < 1.
3. By 2N_−(σ) ≥ N_−(θ/2): 2(2−σ/θ) ≥ e/2 for σ < 1. Let σ → 1: 2−1/θ ≥ e/4, i.e. θ ≥ 4/(8−e). ∎

So κ\* ≥ θ ≥ θ\*. This is the lower bound for C(Q); trivially C^{(2)}(Q) ≥ C(Q) and C^{(2)}_±(Q) ≥ C_±(Q), and C_±(Q) = C(Q) by Theorem 2 of `targets/weak-type-multipliers/constructor_A.md`. ∎

## 4. The upper bound: an explicit supersolution for every θ > θ\*

It is enough to treat θ\* < θ < 1. In this section r, η, … are new parameters.

### 4.1 The profile
Fix θ′ ∈ (θ\*,θ) (note θ′ > ½) and let p(s) = s e^{−s/θ′} for 0 < s ≤ θ′, p(s) = (2θ′−s)e^{s/θ′−2} for θ′ ≤ s < 2θ′. Then g = θ′(log p)′ is θ′/s−1 ≥ 0 on (0,θ′] and 1−θ′/(2θ′−s) ≤ 0 on [θ′,2θ′); so p ∈ C², and −θ′g′ = (1+|g|)². For τ, ω_0 > 0 with 1+ω_0+τ < 2θ′ let

G(σ) = θ′ log p(σ+τ)+const, 0 ≤ σ ≤ 1+ω_0, with the constant such that min G = 0. So **−θ′G″ = (1+|G′|)²**.  (6)

Put G_\* = max G, G_1 = max|σG′(σ)−G(σ)|. For ϵ_1 > 0 let

μ = θ log 2 − max_{0≤σ′≤σ≤1}[(1+ϵ_1)(σ−σ′)+G(σ′)−G(σ)].  (7)

*μ > 0 if τ, ϵ_1 are small.* Let n(s) = p(s)e^{−s/θ′}, which is se^{−2s/θ′} on (0,θ′] and (2θ′−s)e^{−2} on [θ′,2θ′); it increases up to s = θ′/2 and then decreases. The bracket is ϵ_1(σ−σ′)+θ′ log(n(σ′+τ)/n(σ+τ)); this is ≤ ϵ_1 if σ+τ ≤ θ′/2, and otherwise ≤ ϵ_1+θ′ log(n(θ′/2)/n(1+τ)) = ϵ_1+θ′ log(eθ′/(2(2θ′−1−τ))). For τ = 0 the argument of the logarithm is < 2, because eθ′ < 4(2θ′−1) is θ′ > θ\*. ∎

### 4.2 Parameters and the function
Choose in this order: ω_0, τ, ϵ_1 ∈ (0,¼] ; c = ϵ_1/8, b = cω_0/4, δ = ϵ_1/2, M_1 = (1+ϵ_1)/δ; then r, x_0, η; then κ_1; then C_2; finally let Q be large and k = θ log Q+κ_1+C_2+2/x_0, **K = Qk**. Requirements:

(P0) 1+ω_0+τ < 2θ′, (1+ϵ_1)²θ′ < θ.  (P1) (1+ϵ_1)²θ′ ≤ (1−r/2)(θ−2M_1x_0).  (P2) μ > 0.
(P3) η ≤ e^{−2}, r ≤ 1, 3x_0 ≤ 1, 1/Q < x_0, and G_\*(3η/2+r/2)+θη log(1/η)+M_1x_0+2η+c/Q ≤ μ.
(P4) κ_1 ≥ max{G_\*, G_1, (2/ω_0)[G_\*(1/η+3/2)+3(1+1/η)]}.
(P5) C_2 ≥ max{2, 16M_1, 8M_1/b, 16/r, 8G_\*/r, 8(3G_\*/r+2M_1+16M_1/(cω_0))}.

These can be satisfied for all Q ≥ Q_θ, with all parameters except k independent of Q ((P0), (P2) by the choice of ω_0, τ, ϵ_1; (P1), (P3) by small r, x_0, η and large Q). Define even functions on ℝ:

α(y) = (1+ϵ_1)y²/(2δ) for |y| ≤ δ, (1+ϵ_1)(|y|−δ/2) for |y| ≥ δ;  ρ(x) = Qx²/(2r) for |x| ≤ r/Q, |x|−r/(2Q) for |x| ≥ r/Q;
Ψ(x) = κ_1|x|+Ψ_0(x), Ψ_0 ∈ C¹, Ψ_0(0) = Ψ_0′(0) = 0, Ψ_0″ = C_2Q for |x| < 1/Q, θ/|x| for 1/Q < |x| < 3x_0, 0 for |x| > 3x_0;

and with a(σ) = σ−(c+bσ²)/Q

v(x,y,σ) = α(y)a(σ)+ρ(x)G(σ)−Ψ(x),  x,y ∈ ℝ, 1/Q ≤ σ ≤ 1+ω_0;  (8)

G̃(F,f,λ,w,m) = KF+Qm·v(f,1−λ,w/(Qm)),  B_1 = min{w,G̃},  B(F,f,λ,w,m) = inf_{s>0}B_1(sF,sf,sλ,w,m).  (9)

*Simple facts.* (10) α ∈ C¹ is convex, |α′| ≤ 1+ϵ_1 ≤ 5/4, 0 ≤ α″ ≤ M_1, α′² ≤ 2M_1α, and α(y) ≥ α(1) = (1+ϵ_1)(1−ϵ_1/4) ≥ 1+ϵ_1/2 for |y| ≥ 1.
(11) ρ ∈ C¹ is convex, |ρ′| ≤ 1, 0 ≤ ρ ≤ min(|x|,Qx²/(2r)), ρ′² ≤ (2Q/r)ρ, ρ″ ≤ Q/r, and ρ(x) ≥ |x|−r/(2Q) ≥ (1−r/2)|x| for |x| ≥ 1/Q.
(12) Let Ψ_1(x) = θ|x|log(Q|x|)+(C_2−θ)|x|+(θ−C_2/2)/Q, with 0·log 0 = 0. Then Ψ_0 = Ψ_1 for 1/Q ≤ |x| ≤ 3x_0, and Ψ_0 ≥ Ψ_1 for |x| ≤ 1/Q: with s = Q|x| ≤ 1, Q(Ψ_0−Ψ_1) = ½C_2(1−s)²−θ(s log s−s+1) ≥ (½C_2−θ)(1−s)² ≥ 0, since log s ≤ s−1.
(13) Ψ is convex, Ψ(0) = 0, and its slope at +∞ is κ_1+C_2+θ log(3Qx_0) ≤ k−2/x_0. So κ_1|x| ≤ Ψ(x) ≤ (k−2/x_0)|x|.
(14) (1−c−2b)σ ≤ a(σ) ≤ σ and 0 ≤ a′(σ) ≤ 1 for 1/Q ≤ σ ≤ 2.

### 4.3 Elementary properties of v
For all x,y ∈ ℝ and 1/Q ≤ σ ≤ 1+ω_0:

(C0) v ≥ −k|x|;  (C1) v ≥ σ−k|x| if |y| ≥ 1 or |x| ≥ x_0;  (C2) v(x,0,σ) ≤ 0;  (C3) v−σ∂_σv ≤ 0.

*Proof.* (C0): α, a, ρ, G ≥ 0 and (13). (C1): if |y| ≥ 1, then α(y)a(σ) ≥ (1+ϵ_1/2)(1−c−2b)σ ≥ σ, because c+2b ≤ 9c/8 = 9ϵ_1/64; use (13). If |x| ≥ x_0, then v ≥ −Ψ(x) ≥ 2−k|x| by (13). (C2): α(0) = 0 and ρG ≤ G_\*|x| ≤ κ_1|x| ≤ Ψ. (C3): σ∂_σv−v = α(y)(c−bσ²)/Q+ρ(x)(σG′−G)+Ψ(x) ≥ −G_1|x|+κ_1|x| ≥ 0, as c ≥ 4b. ∎

### 4.4 Concavity along admissible segments
> **(C4)** v is concave on every segment in {|x| ≤ x_0, y ∈ ℝ, 1/Q ≤ σ ≤ 1+ω_0} whose direction (X,Y,D) satisfies |Y| ≤ |X|.

*Proof.* The term −κ_1|x| is concave. The rest is C¹ and piecewise C², so it is enough to show that its second derivative q in the direction (X,Y,D) is ≤ 0 for |x| ≠ r/Q, 1/Q and |y| ≠ δ. (If X = 0, then Y = 0 and q = (−2bα/Q+ρG″)D² ≤ 0. If Y = 0, y plays no role. So the exceptional values are met only at finitely many points.) By (10), (11), (14) and a ≤ 2,

q ≤ 2M_1X² + 2|α′||X||D| − (2b/Q)αD² − ρ|G″|D² + 2|ρ′||G′||X||D| + ρ″G_\*X² − Ψ_0″X².  (15)

*1/Q < |x| < x_0:* here ρ″ = 0, Ψ_0″ = θ/|x|, ρ ≥ (1−r/2)|x|, so q ≤ −((θ−2M_1x_0)/|x|)X²+2(1+ϵ_1+|G′|)|X||D|−(1−r/2)|x||G″|D². This is ≤ 0, because by (6) and (P1) (1+ϵ_1+|G′|)² ≤ (1+ϵ_1)²(1+|G′|)² = (1+ϵ_1)²θ′|G″| ≤ (θ−2M_1x_0)(1−r/2)|G″|.

*|x| < 1/Q:* here Ψ_0″ = C_2Q. By (10), 2|α′||X||D| ≤ ⅛C_2QX²+(8/(C_2Q))·2M_1αD² ≤ ⅛C_2QX²+(2b/Q)αD², as C_2 ≥ 8M_1/b. By (11), 2|ρ′||G′||X||D| ≤ ⅛C_2QX²+(8/(C_2Q))(2Q/r)ρG′²D² ≤ ⅛C_2QX²+ρ|G″|D², as C_2 ≥ 16/r and G′² ≤ θ′|G″| ≤ |G″| by (6). Finally ρ″G_\*X² ≤ ⅛C_2QX² and 2M_1X² ≤ ⅛C_2QX² by (P5). So q ≤ −½C_2QX² ≤ 0. ∎

### 4.5 Jumps far over w = Qm
> **(C5)** Let |x| < x_0, y ∈ ℝ, 1/Q ≤ σ ≤ 1, |Y| ≤ |X|, D > 0, σ_− := σ−D ≥ 1/Q, σ_+ := σ+D ≥ 1+ω_0. Then ½[σ_+v(x+X,y+Y,1)+v(x−X,y−Y,σ_−)] ≤ v(x,y,σ).

*Proof.* By symmetry let x ≥ 0. Put z = x+X, so x−X = 2x−z, |Y| ≤ |X| = |x−z|. Note D ≤ 1, σ_+ ≤ 2. Let Δ = (left side)−(right side) = Δ_α+Δ_x, where Δ_α collects the terms with α, and

Δ_x = ½σ_+[ρ(z)G(1)−Ψ(z)]+½[ρ(2x−z)G(σ_−)−Ψ(2x−z)]−ρ(x)G(σ)+Ψ(x).

*The terms with α.* Let A = ½(α(y+Y)+α(y−Y))−α(y), A′ = ½(α(y+Y)−α(y−Y)). By (10) 0 ≤ A ≤ min(½M_1Y²,(1+ϵ_1)|Y|) and |A′| ≤ min((1+ϵ_1)|Y|,|α′(y)Y|+½M_1Y²). The terms without 1/Q give σA+DA′. The others are −(1/Q)[½σ_+(c+b)α(y+Y)+½(c+bσ_−²)α(y−Y)−(c+bσ²)α(y)] ≤ −(1/Q)[½c(σ_+α(y+Y)+α(y−Y))−(c+b)α(y)], and by convexity σ_+α(y+Y)+α(y−Y) ≥ (σ_++1)α(y)+(σ_+−1)α′(y)Y ≥ (2+ω_0)α(y)−|α′(y)Y|. Since b = cω_0/4,

Δ_α ≤ σA+D|A′|+(1/Q)(−¼cω_0α(y)+½c|α′(y)Y|).  (16)

*Case 1: |z| ≥ ηx.* Then |X| ≤ (1+1/η)|z|, and (16) gives Δ_α ≤ (2+c)(1+ϵ_1)|Y| ≤ 3(1+1/η)|z|. As 1+ω_0 ≤ σ_+ ≤ 2 and Ψ(z) ≥ κ_1|z|, ½σ_+[ρ(z)G(1)−Ψ(z)] ≤ G_\*|z|−½Ψ(z)−½ω_0κ_1|z|; further ½ρ(2x−z)G(σ_−) ≤ ½G_\*(2x+|z|) ≤ G_\*(1/η+½)|z|, and Ψ(x) ≤ ½Ψ(z)+½Ψ(2x−z). So Δ ≤ |z|[3(1+1/η)+G_\*(1/η+3/2)−½ω_0κ_1] ≤ 0 by (P4).

*Case 2: |z| < ηx, 1/Q ≤ x < x_0.* Then |X| ≤ (1+η)x and 1/Q ≤ (2−η)x ≤ 2x−z ≤ (2+η)x ≤ 3x_0. By (16), D ≤ 1 and (1+η)² ≤ 2,

Δ_α ≤ ½M_1Y²+(1+ϵ_1)D|Y|+(c/Q)|Y|·⅝ ≤ x[(1+ϵ_1)D+M_1x_0+2η+c/Q].

Next, ½σ_+ρ(z)G(1) ≤ G_\*ηx, ½ρ(2x−z)G(σ_−) ≤ xG(σ_−)+½ηG_\*x, −ρ(x)G(σ) ≤ −xG(σ)+½rG_\*x, −½σ_+Ψ(z) ≤ −½Ψ(z). So Δ_x ≤ x[G(σ_−)−G(σ)+G_\*(3η/2+r/2)]+E, E = Ψ(x)−½Ψ(z)−½Ψ(2x−z). Write z = ζx, |ζ| < η. The terms κ_1|·| contribute −½κ_1(|z|−z) ≤ 0 to E; by (12), and since the constant in Ψ_1 cancels,

E ≤ Ψ_1(x)−½Ψ_1(z)−½Ψ_1(2x−z) = −½θx[|ζ|log|ζ|+(2−ζ)log(2−ζ)]−½(θ log(Qx)+C_2−θ)(|z|−z) ≤ −θx log 2+θxη log(1/η).

(Here Qx ≥ 1, C_2 ≥ θ; |ζ|log|ζ| ≥ −η log(1/η); (2−ζ)log(2−ζ) ≥ 2 log 2−2η by the tangent at 2; and 2η ≤ η log(1/η), as η ≤ e^{−2}.) Altogether, by (7) and (P3),

Δ ≤ x{(1+ϵ_1)D+G(σ−D)−G(σ)−θ log 2 + G_\*(3η/2+r/2)+θη log(1/η)+M_1x_0+2η+c/Q} ≤ x{−μ+μ} = 0.

*Case 3: |z| < ηx, 0 < x < 1/Q.* Here X = z−x < 0 and (1−η)x ≤ |X| ≤ (1+η)x ≤ √2·x. By (16), Δ_α ≤ M_1Y²+2|α′(y)Y|−(cω_0/(4Q))α(y). As α′² ≤ 2M_1α, 2|α′(y)Y| ≤ 4(M_1α(y))^{1/2}x ≤ (cω_0/(4Q))α(y)+(16M_1/(cω_0))Qx². So Δ_α ≤ [2M_1+16M_1/(cω_0)]Qx². By (11) the terms with ρ in Δ_x are ≤ G_\*(ρ(z)+½ρ(2x−z)) ≤ (3G_\*/r)Qx². Finally the convex function κ_1|x| contributes ≤ 0 to E, and Taylor's formula gives

E ≤ −½∫_0^{|X|}(|X|−s)(Ψ_0″(x+s)+Ψ_0″(x−s))ds ≤ −¼C_2QX² ≤ −⅛C_2Qx²,

because [x−|X|,x] = [z,x] ⊂ (−1/Q,1/Q) and (1−η)² ≥ ½. So Δ ≤ Qx²[3G_\*/r+2M_1+16M_1/(cω_0)−C_2/8] ≤ 0 by (P5). ∎

### 4.6 Proof of Theorem B
Let S = (1+ω_0)Q and D_S as in §1 (with S instead of Q). G̃ and B_1 are defined and continuous on D_S ⊃ D_Q.

(i) *If V_i = (F,f,λ,w,m_i) ∈ D_S and m_1 ≤ m_2, then B_1(V_1) ≥ B_1(V_2)*: ∂_m[Qm v(x,y,w/(Qm))] = Q(v−σ∂_σv) ≤ 0 by (C3).

(ii) *0 ≤ B_1 ≤ w on D_S; B_1 = w if |1−λ| ≥ 1 or |f| ≥ x_0; and G̃(F,f,1,w,m) ≤ KF.* By F ≥ |f|m, G̃ ≥ Qm(k|f|+v), which is ≥ 0 by (C0) and ≥ Qmσ = w in the two cases of (C1). The last claim is (C2).

(iii) *For fixed m, B_1 is concave on every segment in D_S with |dλ| ≤ |df|.* Let h = w−B_1 ≥ 0 along the segment; w is affine. On the open set {h > 0} we have G̃ < w, so |f| < x_0 by (ii), and there G̃ is concave by (C4) (F enters linearly); so h is convex on each component of {h > 0}. Let ℓ be affine with ℓ = h at τ_0 < τ_2, and suppose h(τ_1) > ℓ(τ_1), τ_0 < τ_1 < τ_2. Since ℓ ≥ 0, h(τ_1) > 0; let (d,d′) be the component of {h > 0} ∩ (τ_0,τ_2) that contains τ_1. At d and d′ we have h ≤ ℓ (either h = 0, or the point is τ_0 or τ_2), and h is convex on [d,d′], a contradiction. So h is convex.

(iv) *One-step inequality for B_1.* Let (V,V_+,V_−) be an admissible splitting for Q. B_1 is homogeneous of degree one in (F,w,m), so let m = m_− = 1 ≤ m_+ (the case m = m_+ is the same). Let σ = w/Q ≤ 1, σ_± = w_±/Q; so σ_− ≥ 1/Q. If B_1(V) = w, the inequality follows from B_1(V_±) ≤ w_±. So let B_1(V) = G̃(V) < w; then |f| < x_0.
 *σ_+ ≤ 1+ω_0:* let V_+′ be V_+ with m_+ replaced by 1. Then V_+′ ∈ D_S (F_+ ≥ |f_+|m_+ ≥ |f_+|, 1 ≤ m_+ ≤ w_+ ≤ S), B_1(V_+) ≤ B_1(V_+′) by (i), and ½(B_1(V_+′)+B_1(V_−)) ≤ B_1(V) by (iii), because V is the midpoint of V_+′ and V_−.
 *σ_+ > 1+ω_0:* then m_+ ≥ w_+/Q = σ_+ > 1. Let V_+″ be V_+ with m_+ replaced by σ_+; V_+″ ∈ D_Q. By (i), B_1(V_+) ≤ B_1(V_+″) ≤ G̃(V_+″) = KF_++Qσ_+v(f_+,1−λ_+,1); and B_1(V_−) ≤ G̃(V_−) = KF_−+Qv(f_−,1−λ_−,σ_−). By (C5) with x = f, y = 1−λ, X = f_+−f, Y = λ−λ_+, D = σ_+−σ > 0, the mean of the right sides is ≤ KF+Qv(f,1−λ,σ) = G̃(V) = B_1(V).

(v) *The function B.* s ↦ (sF,sf,sλ,w,m) maps D_Q onto itself and admissible splittings to admissible splittings; so B, an infimum of functions with the one-step inequality, satisfies it. 0 ≤ B ≤ w. If λ ≤ 0, then 1−sλ ≥ 1 for all s, so B = w by (ii). If λ > 0, take s = 1/λ: B(V) ≤ B_1(F/λ,f/λ,1,w,m) ≤ KF/λ. Here K = θQ log Q+C_θQ with C_θ = κ_1+C_2+2/x_0. This proves (i)–(iii) of Theorem B.

(vi) *The weak-type bound.* Step 8 in §3 of `constructor_A.md` uses only the one-step inequality for B_1, B_1 ≥ 0, B_1 = w for |1−λ| ≥ 1 and B_1(F,f,1,w,m) ≤ KF. With the present B_1 it gives C^{(2)}(Q) ≤ θQ log Q+C_θQ for Q ≥ Q_θ. (In short: for step functions and level 1 let V_J = (⟨|φ|ω⟩_J,⟨φ⟩_J,1−ψ_J,⟨ω⟩_J,min_Jω), ψ_J the value on J of the partial sum over J′ ⊋ J; V_J, V_{J_±} is an admissible splitting; iterate from J = I, where 1−ψ_I = 1, down to the intervals on which φ, ω are constant. The general case follows by approximation with Fatou's lemma.)

As C(Q), C_±(Q), C^{(2)}_±(Q) ≤ C^{(2)}(Q), the limsup of all four ratios is ≤ θ for every θ > θ\*. With §3 this proves Theorem A. If functions with (i)–(iii) of Theorem B existed for some θ < θ\* and all large Q, the same iteration (with B, and B = w for λ ≤ 0) would give C(Q) ≤ θQ log Q+C_θQ, in contradiction to Theorem A. ∎

## 5. Remarks

1. *Where 4/(8−e) comes from.* The extremal N_− is n(s) = se^{−2s/θ} on [0,θ] and the affine function (2θ−s)e^{−2} on [θ,2θ]. Its maximum is n(θ/2) = θ/(2e), and the condition 2n(1) = n(θ/2) is 4(2θ−1) = eθ. The corresponding critical step takes a point with w = Qm and φ = x to φ = 0, w_+ = (2−θ/2)Qm and to φ = 2x, w_− = (θ/2)Qm.
2. *Role of the dyadic jumps.* Without the condition (5) the same limit problem has the solution θ = ½ (N_−(1) ≥ 0). So the jumps over w = Qm, which are typical for the dyadic filtration, are visible in the leading constant. (For martingales with continuous paths one expects ½; this is not claimed here.)
3. *The line.* By Theorem 2 of `targets/weak-type-multipliers/constructor_A.md` and Theorem 6 of `constructor_A_twosided.md` there, the constants for dyadic martingale transforms on ℝ are the same. So sup_{[w]_{A_1}≤Q}sup_ε‖T_ε‖_{L¹(w)→L^{1,∞}(w)} = (θ\*+o(1))Q log Q as well.
4. *Numerical illustration (not used).* See the ledger. In the proof of the lower bound the logarithmic scale L runs over an interval of length log(Q/k)+O(1), k = C(Q)/Q; and the lattice values of the original problem for Q ≤ 32 fit C(Q)/Q = θ\* log(Q/k)+2.3 within 0.1. This suggests C(Q) = θ\*Q(log Q−log log Q+O(1)), which is not claimed. In the limit problem the growth rates converge slowly to θ\*, as expected when the critical condition is attained at one point only.

## 6. What this means for the sheet, and what stays open

* Source (b) asks for 𝐁_Q "and then to find the constant we are interested in: C(Q)". Known before: cQ log Q ≤ C(Q) ≤ C′Q log Q, with liminf C(Q)/(Q log Q) ≥ 1/432 (Osękowski 2021, Theorem 1.1, for ±1 multipliers and one-sided level sets). Theorem A gives the exact value of this limit. Now the leading term is exact: C(Q) = (4/(8−e)+o(1))Q log Q, and Theorem B gives explicit supersolutions of asymptotically sharp size.
* **Open:** 𝐁_Q itself, the Monge–Ampère boundary value problem, and C(Q) for fixed Q.
* This is a statement about the sharp value asked for in the source; it is not an improvement of a constant in a non-sharp estimate.

## 7. Literature

**Read:** arXiv:1506.04710v1, arXiv:1612.03958v1, and the published version Anal. PDE 11 (2018), 2089–2109; A. Osękowski, *Explicit counterexamples to the weak Muckenhoupt–Wheeden conjecture*, Math. Z. 298 (2021), 1727–1734 (author's version: Theorem 1.1, "liminf_{c→∞}φ(c)/(c log c) ≥ 1/432"); A. Osękowski, Mathematika 63 (2017), 433–450; P. Ivanisvili, A. Volberg, arXiv:1711.10578; A. K. Lerner, F. Nazarov, S. Ombrosi, *On the sharp upper bound related to the weak Muckenhoupt–Wheeden conjecture*, Anal. PDE 13 (2020) (order of growth only).
**Searched (21–22 December 2026):** the citation lists of the two sources and of Osękowski 2017, 2021 (see `constructor_A.md`, §5); arXiv abstracts: "martingale transform" & "best constant" (1, unrelated), "A_1" & "weak-type" & "sharp constant" (0), "weighted weak-type" & asymptotic (0), Muckenhoupt & "weak-type" & "optimal constant" (0), "martingale transforms" & "A_1 weights" (1, L² bounds); web (4 queries). All results concern the order Q log Q; no sharp constant and no asymptotic formula was found.
**Verdict.** Theorems A and B: NEW AS FAR AS WE CAN TELL.
**Credit for the method.** Bellman functions with the variable m = inf w and the reduction to a concavity problem: Nazarov–Reznikov–Vasyunin–Volberg. Supersolutions min{w,·} and homogenization: Burkholder's method. New here: the averaging of the exact Bellman function over ψ and over the logarithmic scale, the linearization e^{(G±σ)/θ}, and the resulting supersolution.

## 8. Where an auditor should attack

1. **(V4)** and its use in Lemma 1(b): the change of the minimum must not violate [ω]_{A_1} ≤ Q (path of smaller means).
2. **Lemma 1(d):** the step over w = Qm: X_+ has w_+ = Qm_+ with m_+ = σ+D > 1 and the minimum of the pair stays 1.
3. **§3.4:** the trapezoidal average, (2) with an error o(1) although h is only bounded by k+1 = O(log Q); the independence of ϑ of σ; the order of the limits Q → ∞, then ϵ → 0; the inequality θ ≤ κ\*.
4. **Lemma 4:** the choice of ξ in the linearization, and step 2 (one-sided slopes).
5. **(C5), Case 2:** the use of Ψ_0 ≥ Ψ_1 near 0 and the cancellation of the constant; the condition 2x−z ≤ 3x_0. **Case 3:** the term −¼cω_0α(y)/Q.
6. **(C4)** for |x| < 1/Q: the four absorptions.
7. §4.6 (iv): V_+″ ∈ D_Q and the monotonicity in m between σ_+ and m_+.

## 9. Proposed text for the sheet (LaTeX), in addition to §7 of `constructor_A.md`

```latex
\begin{theorem*}[leading asymptotics of $C(Q)$]
$\displaystyle\lim_{Q\to\infty}\frac{C(Q)}{Q\log Q}=\frac4{8-e}=0.7573\ldots$ The same holds for multipliers $\varepsilon_J=\pm1$ and for the
level sets $\{|T_\varepsilon\varphi|\ge\lambda\}$. Moreover, for every $\theta>\frac4{8-e}$ and $Q\ge Q_\theta$ there is an explicit supersolution
$B$ as in (a) with $B\le(\theta Q\log Q+C_\theta Q)F/\lambda$.
\end{theorem*}
\begin{proof}[Idea of the proof]
Let $K=C(Q)$, $w=Qm\sigma$, $v=\frac1{Qm}\sup_F(\mathbf B_Q-KF)$, a function of $(\varphi,\psi,\sigma)$, and let $\alpha(\psi)$ be its value at
$\varphi=0$, $\sigma=1$; $\alpha$ is convex, $\alpha(0)=0$, $\alpha(1)=1$. Subtract $\sigma\alpha(\psi)$ from $v$, average over $\psi\in(0,1)$,
put $|\varphi|=e^{-L}$ and average over $L\in(\log\log Q,\log Q)$. In the limit one gets a concave function $G$ on $(0,1)$ and a number
$\theta\le\liminf C(Q)/(Q\log Q)$, the mean growth rate in $L$, such that $N_\pm=e^{(G\pm\sigma)/\theta}$ are concave and, because of the
steps with $w_+>Qm$, $2N_-(\sigma)\ge N_-(\sigma')$ for $\sigma'<\sigma$. Now $N_+=e^{2\sigma/\theta}N_-$ gives
$N_-(\frac\theta2)\ge\frac e2N_-(\theta)$ and $N_-(1)\le(2-\frac1\theta)N_-(\theta)$, so $2-\frac1\theta\ge\frac e4$. Conversely, for
$\theta>\frac4{8-e}$ the extremal profile $e^{G/\theta'}=\sigma e^{-\sigma/\theta'}$ for $\sigma\le\theta'$, $(2\theta'-\sigma)e^{\sigma/\theta'-2}$
for $\sigma\ge\theta'$, $\frac4{8-e}<\theta'<\theta$, slightly shifted, gives the supersolution $\min\{w,KF+Qm\,\tilde v\}$,
$\tilde v\approx|1-\lambda|\sigma+|f|\bigl(G(\sigma)-\kappa-\theta\log(Q|f|)\bigr)$, regularized near $f=0$ and near $\lambda=1$.
\end{proof}
\textbf{Novelty.} Before, only $\liminf C(Q)/(Q\log Q)\ge\frac1{432}$ \cite{Os21} and $C(Q)\lesssim Q\log Q$ \cite{LOP} were known.
\textbf{What remains.} The exact function $\mathbf B_Q$, and $C(Q)$ for fixed $Q$.
```

---

## Errata after the audit (2026-12-22 03:17 PT)

The hostile audit (`audit_hostile_A_asymptotics.md`) and the blind reconstruction (`blind_reconstruction_A_asymptotics.md`) found no mathematical error. The text above is unchanged (md5 before this section: 66eac77ad07b271f28dae5c6c03b75d0); it is to be read with the following corrections.

* **F1 (§5, Remark 4).** The sentence "This suggests C(Q) = θ\*Q(log Q−log log Q+O(1)), which is not claimed" is withdrawn. Computations on finer lattices (`code_audit_A_asymptotics/dp_original.log`) contradict it. Nothing is said about the second term.
* **F2 (§5, Remark 3).** Theorem 6 of `targets/weak-type-multipliers/constructor_A_twosided.md` is not needed for the line: the lower bound follows from Theorem 2 there (one-sided level sets, signs), and the upper bound for |ε_J| ≤ 1 and two-sided level sets from T_εφ = T_ε^{I_N}φ+r_N on I_N = [0,2^N), r_N → 0.
* **F3 (§3, last paragraph).** For signs the lower bound also has a direct proof that does not use N026: Section 3 of `audit_hostile_A_asymptotics.md`, and in another way Section 2 of `blind_reconstruction_A_asymptotics.md`.
