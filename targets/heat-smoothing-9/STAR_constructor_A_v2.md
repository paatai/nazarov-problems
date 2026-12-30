Curated by Paata Ivanisvili

# N213: the inequality (★) for coordinate averages. What is proved about it (30 December 2026)

**Version 2, 30 December 2026 (integrator).** Base: the audited text `STAR_constructor_A.md`, md5 e10d0c4a92d0cc9ebb31970420da4324. The issues 9 to 13 of the hostile audit are carried out at the places marked [fix 9] to [fix 13]. Section 6 is new: three supplements of the hostile auditor (his Sections 3.4 to 3.6), derived again by the integrator; the blind reader did not have them.

Status: complete proofs of Theorems 1–5 below; hostile audit VALID, blind reconstruction PROVED at level 1 (`AUDIT.md`, part STAR). **Theorem 3(c) is empty: its hypothesis is never satisfied (Section 6.1).** **(★) itself is NOT proved here** (open for 2 ≤ d ≤ n−1 and non-homogeneous f). The case d = 1, all n, is proved in `constructor_D1_v2.md`.
On the sheet N213 (★_c) is inequality (AV) in item (xiv).
[fix 12] By Theorems 1 and 2, (★_c) for some c = c_p > 0 and all n, d is equivalent to the conjecture for this p. So (★) is a reformulation, not a stronger or weaker statement, except for the constant. (Heat decay with the rate κd gives E⟨f*,Nf⟩ ≥ κd‖f‖^p by differentiation at t = 0, and Theorem 2 gives (★_κ). The blind reader proved this, too.)

## 0. Setting
Uniform probability on {−1,1}ⁿ, p ≥ 2, f : {−1,1}ⁿ → ℂ (a complex number is regarded as a vector in the real Hilbert space ℝ²; all proofs work for values in any Hilbert space; [fix 13] in Theorem 3(b) use the tensor product of the Hilbert spaces, in Theorem 4 the complexification). f = Σ_S f̂(S)w_S, Nw_S = |S|w_S, E_j = average over x_j, N = Σ_j(I−E_j). T_d = T_d(n) = {f : f̂(S) = 0 for |S| < d}. ‖·‖ is the norm of L^p, u* = |u|^{p−2}u, ⟨u,v⟩ = real scalar product. x^j = x with the j-th sign changed. For c > 0:

  **(★_c)** Σ_{j=1}^n ‖E_jf‖^p ≤ (n−cd)‖f‖^p for all f ∈ T_d(n).  (★) is (★_1).

**Theorem 1.** For every f: Σ_j(‖f‖^p−‖E_jf‖^p) ≤ p·E⟨f*,Nf⟩. Hence (★_c) for T_d(n) implies ‖e^{−tN}f‖ ≤ e^{−cdt/p}‖f‖ for all f ∈ T_d(n), t ≥ 0.

**Theorem 2.** For every f: Σ_j(‖f‖^p−‖E_jf‖^p) ≥ E⟨f*,Nf⟩. Hence (★) holds, with n−m in place of n−d, for all homogeneous f of degree m; there is equality if in addition f takes only the values 1 and −1.

For σ ∈ [0,1] let A ⊂ {1,…,n} be random, each j ∈ A independently with probability σ, E_A = ∏_{j∈A}E_j, and F_f(σ) = 𝔼_A‖E_Af‖^p.

**Theorem 3.** (a) For fixed n, d, c: (★_c) holds on T_d(n) if and only if F_f(σ) ≤ (1−σ)^{cd}‖f‖^p for all f ∈ T_d(n), σ ∈ [0,1].
(b) If F_f(σ) ≤ C(1−σ)^{cd}‖f‖^p for all n, d, f ∈ T_d(n), σ, with constants C, c independent of n, d, f, σ, then the same holds with C = 1.
(c) [fix 9] (A closed route.) Let 2 < p < q ≤ ∞, 1/p = (1−θ)/2+θ/q. If the norm of [T_d ∩ L², T_d ∩ L^q]_θ were at most K‖·‖_p on T_d(n), with K independent of n and d, then (★_c) would hold with c = (q−p)/(q−2) (c = 1 for q = ∞). **But no such K exists:** the best constant is at least ϱ^{d/2} with ϱ = ϱ(p,q) > 1, for every even d and n ≥ 3d/2 (Section 6.1). So nothing follows from (c).

**Theorem 4.** For p ≥ 2 and σ ∈ (0,1) there is γ = γ(p,σ) > 0 with F_f(σ) ≤ e^{−γd}‖f‖^p for all n, d, f ∈ T_d(n).

**Theorem 5.** (★) holds for n = 2, d = 1. [fix 13] (This is the case n = 2 of the theorem for d = 1 in `constructor_D1_v2.md`.)

*Remark.* [fix 11] So the whole question is the behaviour for σ → 0, where Theorem 4′ (Section 6.2) gives γ(p,σ) ≥ σ²/3 instead of cσ. In the central limit (every variable replaced by a normalised sum of many) F_f(σ) becomes ‖P_sF‖^p, e^{−2s} = 1−σ, and the inequality of Theorem 3(a) with c = 1 becomes ‖P_sF‖_p ≤ e^{−2ds/p}‖F‖_p, which is Theorem G of `GAUSS_constructor_A.md`.

## 1. Two inequalities for two points
For vectors u, v put a = (u+v)/2, b = (u−v)/2 and ψ = ½(|u|^p+|v|^p) = ½(|a+b|^p+|a−b|^p).

**Lemma 1.** ψ−|a|^p ≤ (p/4)⟨u*−v*,u−v⟩.
Proof. φ = |·|^p is convex with gradient pu*. So |a|^p ≥ |u|^p+p⟨u*,a−u⟩ and |a|^p ≥ |v|^p+p⟨v*,a−v⟩, where a−u = −b, a−v = b. Take the mean: |a|^p ≥ ψ−(p/2)⟨u*−v*,b⟩. ∎

**Lemma 2.** ψ−|a|^p ≥ ¼⟨u*−v*,u−v⟩.
Proof. ¼⟨u*−v*,u−v⟩ = ½⟨(a+b)*−(a−b)*,b⟩, and ψ = ½⟨(a+b)*,a+b⟩+½⟨(a−b)*,a−b⟩. The difference of the two is ½⟨(a+b)*+(a−b)*,a⟩, so the claim is
  (1) ½⟨(a+b)*+(a−b)*,a⟩ ≥ |a|^p.
We may assume a ≠ 0, by homogeneity |a| = 1, and t := ⟨a,b⟩ ≥ 0 (replace b by −b). Let b = ta+b', b' ⟂ a, β = |b'|², κ = (p−2)/2 ≥ 0. The left side of (1) is
  g(β) = ½[((1+t)²+β)^κ(1+t)+((1−t)²+β)^κ(1−t)].
If t > 1, then ((t−1)²+β)^κ ≤ ((1+t)²+β)^κ, so g(β) ≥ ½((1+t)²+β)^κ[(1+t)−(t−1)] = ((1+t)²+β)^κ ≥ 1.
If 0 ≤ t ≤ 1, both terms are nondecreasing in β, so g(β) ≥ g(0) = ½[(1+t)^{p−1}+(1−t)^{p−1}] ≥ 1 by convexity of s^{p−1} on [0,∞). ∎

*Proof of Theorems 1 and 2.* Since (I−E_j)f(x) = (f(x)−f(x^j))/2, exchanging x and x^j gives E⟨f*,(I−E_j)f⟩ = ¼E⟨f*(x)−f*(x^j),f(x)−f(x^j)⟩. Moreover ‖f‖^p−‖E_jf‖^p = E[ψ−|a|^p] with u = f(x), v = f(x^j). Lemma 1 gives ‖f‖^p−‖E_jf‖^p ≤ pE⟨f*,(I−E_j)f⟩ and Lemma 2 gives ≥ E⟨f*,(I−E_j)f⟩. Sum over j.
Under (★_c), cd‖g‖^p ≤ pE⟨g*,Ng⟩ for all g ∈ T_d(n). For f ∈ T_d(n) take g = f_t = e^{−tN}f ∈ T_d(n): (d/dt)‖f_t‖^p = −pE⟨f_t*,Nf_t⟩ ≤ −cd‖f_t‖^p, so ‖f_t‖^p ≤ e^{−cdt}‖f‖^p.
If f is homogeneous of degree m, E⟨f*,Nf⟩ = m‖f‖^p, so Σ_j‖E_jf‖^p ≤ (n−m)‖f‖^p. If moreover f = ±1, then for every x one of the numbers |E_jf(x)|, |(I−E_j)f(x)| is 1 and the other is 0. So ‖E_jf‖^p = 1−E|(I−E_j)f|², and Σ_jE|(I−E_j)f|² = E⟨f,Nf⟩ = m: equality. ∎

## 2. Proof of Theorem 3
(a) *If:* F_f(0) = ‖f‖^p and F_f'(0) = Σ_j(‖E_jf‖^p−‖f‖^p). Compare the derivatives at σ = 0 of both sides.
*Only if:* for a function G of the random set A, (d/dσ)𝔼G(A) = Σ_j𝔼[G(A∪{j})−G(A∖{j})] = (1−σ)^{−1}Σ_j𝔼[1_{j∉A}(G(A∪{j})−G(A))]. With G(A) = ‖E_Af‖^p, and since E_jE_Af = E_Af for j ∈ A,
  (1−σ)F_f'(σ) = 𝔼_A Σ_{j=1}^n(‖E_jE_Af‖^p−‖E_Af‖^p) ≤ −cd·F_f(σ),
because E_Af ∈ T_d(n). So (1−σ)^{−cd}F_f(σ) is nonincreasing on [0,1); σ = 1 by continuity.
(b) Let f^{⊗m}(x^{(1)},…,x^{(m)}) = ∏f(x^{(i)}) on {−1,1}^{mn}. Then f^{⊗m} ∈ T_{md}(mn), ‖f^{⊗m}‖ = ‖f‖^m and F_{f^{⊗m}} = F_f^m. So F_f(σ) ≤ C^{1/m}(1−σ)^{cd}‖f‖^p; let m → ∞.
(c) Let 𝖳f = (E_Af)_A, a linear map from functions on {−1,1}ⁿ to functions on (sets A with the law above) × {−1,1}ⁿ. On T_d ∩ L²: ‖𝖳f‖_2² = Σ_S(1−σ)^{|S|}|f̂(S)|² ≤ (1−σ)^d‖f‖_2². On L^q its norm is ≤ 1. By complex interpolation ‖𝖳f‖_p ≤ (1−σ)^{d(1−θ)/2}·K‖f‖_p for f ∈ T_d, so F_f(σ) ≤ K^p(1−σ)^{pd(1−θ)/2}‖f‖^p. Here 1−θ = (1/p−1/q)/(1/2−1/q), so p(1−θ)/2 = (q−p)/(q−2) = c. Remove K^p by (b) and apply (a). ∎

## 3. Proof of Theorem 4
**Lemma 3.** For p ≥ 2, σ ∈ (0,1) there is δ ∈ (0,1] such that for all λ ∈ ℂ with dist(λ,[0,1]) ≤ δ and all a, b ∈ ℂ
  (2) σ|a|^p+(1−σ)·½(|a+λb|^p+|a−λb|^p) ≤ ½(|a+b|^p+|a−b|^p).
Proof. Φ(u) = ½(|a+u|^p+|a−u|^p), m = |a|^{p−2}|b|²+|b|^p.
(i) By convexity of s^{p/2}, Φ(b) ≥ (|a|²+|b|²)^{p/2}, and this is at least |a|^p+(p/2)|a|^{p−2}|b|² and at least |a|^p+|b|^p. So Φ(b)−|a|^p ≥ m/2.
(ii) t ↦ Φ(tb) is even and convex on ℝ, so Φ(tb) ≤ Φ(b) for t ∈ [0,1].
(iii) Φ is C² on ℝ² and even, so ∇Φ(0) = 0 and |∇Φ(u)| ≤ p(p−1)|u|(|a|+|u|)^{p−2}. If t ∈ [0,1], |λ−t| ≤ δ ≤ 1, then |Φ(λb)−Φ(tb)| ≤ δ|b|·p(p−1)·2|b|(|a|+2|b|)^{p−2} ≤ C_pδm.
Hence the left side of (2) is ≤ σ|a|^p+(1−σ)Φ(b)+C_pδm = Φ(b)−σ(Φ(b)−|a|^p)+C_pδm ≤ Φ(b) if δ ≤ σ/(2C_p). ∎

Let T_λw_S = λ^{|S|}w_S and Ω = {λ : dist(λ,[0,1]) < δ}. **Claim:** 𝔼_A‖T_λE_Af‖^p ≤ ‖f‖^p for λ ∈ Ω and all f. For one variable x_j write f = a+x_jb, where a, b do not depend on x_j; the operation f ↦ (a with probability σ, a+λx_jb with probability 1−σ) is a contraction from L^p to L^p by (2), integrated over all other variables, which may include further parameters. (T_λE_Af)_A is the composition of these n operations.
Now let f ∈ T_d(n) and let g = (g_A) have norm 1 in L^{p'} (sets × cube). h(λ) = 𝔼_AE[g_A·T_λE_Af] is a polynomial in λ, divisible by λ^d, and |h| ≤ ‖f‖ on Ω. Ω is a bounded simply connected domain that contains 0 and 1; let G > 0 be the value at 1 of its Green function with pole at 0. By the Schwarz lemma (apply it after a conformal map of Ω onto the disc which sends 0 to 0) |h(1)| ≤ e^{−dG}‖f‖. Take the supremum over g: F_f(σ)^{1/p} ≤ e^{−dG}‖f‖. So γ = pG, and G depends only on δ = δ(p,σ). ∎

## 4. Proof of Theorem 5
f = αx_2+βx_1+γx_1x_2, E_1f = αx_2, E_2f = βx_1. Put u = x_1x_2; (x_1,u) is uniform on {−1,1}², and f = x_1(αu+β)+γu. For fixed u the mean over x_1 of |x_1v+w|^p is at least |v|^p (convexity). So ‖f‖^p ≥ ½(|α+β|^p+|α−β|^p) ≥ (|α|²+|β|²)^{p/2} ≥ |α|^p+|β|^p = ‖E_1f‖^p+‖E_2f‖^p. ∎

## 5. Evidence for (★) and what is not claimed
*Numerical:* no violation for p between 2.5 and 12, general real and complex f for n ≤ 6 (maximum exactly n−d), symmetric and block functions for n ≤ 40. *Not claimed:* (★) or (★_c) for general f and 2 ≤ d ≤ n−1.
*For the sheet:* "Heat smoothing on the cube for a given p follows from Σ_j‖E_jf‖_p^p ≤ (n−cd)‖f‖_p^p on the tail space, c = c_p > 0. This holds for homogeneous f (c = 1, sharp), for d = 1 (c = 1) and, in integrated form, for a fixed proportion of averaged coordinates; open: a small proportion."

## 6. Supplements of the hostile auditor (derived again by the integrator)
### 6.1 The hypothesis of Theorem 3(c) is never satisfied [fix 9]
**Proposition.** Let 2 < p < q ≤ ∞ and 1/p = (1−θ)/2+θ/q. There is ϱ = ϱ(p,q) > 1 such that for every even d and every n ≥ 3d/2 some f ∈ T_d(n) has norm ≥ ϱ^{d/2}‖f‖_p in [T_d ∩ L², T_d ∩ L^q]_θ.
*Proof.* Let m = d/2 and first n = 3m, with m blocks of three coordinates; g = (x_1+x_2+x_3)/√3, G = the product of the g(block i), w = the product of all n coordinates, f = wG. All sets in the spectrum of f have 2m = d elements, so f ∈ T_d(n). Let F be analytic in the strip with values in T_d(n), F(θ) = f, ‖F(iy)‖_2 ≤ B, ‖F(1+iy)‖_q ≤ B. Then H = wF has degree ≤ n−d = m. Average H over the permutations inside the blocks and, with the sign of the flip, over the sign changes of whole blocks. This does not increase the two norms and fixes G. The average H̃(z) is symmetric and odd in every block. A set in its spectrum meets every block in an odd number of points and has at most m elements, so it has exactly one point in every block. Hence H̃(z) = φ(z)G with φ analytic, φ(θ) = 1, and the three lines theorem gives B ≥ ‖G‖_2^{1−θ}‖G‖_q^θ = (‖g‖_2^{1−θ}‖g‖_q^θ)^m. But ‖f‖_p = ‖g‖_p^m, and ϱ = ‖g‖_2^{1−θ}‖g‖_q^θ/‖g‖_p > 1, because |g| takes the two values 1/√3 and √3 (the logarithmic convexity of the norms is strict). For n > 3m average F over the additional coordinates. ∎
Examples: ϱ = 1.020 (p = 2.5, q = 4), 1.065 (p = 4, q = ∞). The sheet has an analogous negative result for the K-functional of (L², L^∞), item (vii)(d).

### 6.2 Theorem 4 with an explicit rate, uniform in p [fix 11]
**Theorem 4′.** For p ≥ 2, 0 ≤ σ ≤ 1 and f ∈ T_d(n): F_f(σ) ≤ exp(−dσ²(p−1)/(2(p−2)+σ(p−1)))‖f‖^p ≤ e^{−dσ²/3}‖f‖^p.
*Proof.* (i) *Two points.* Let r = p+σ(p−1)/2, u, v vectors, a = (u+v)/2. Claim: σ|a|^r+(1−σ)½(|u|^r+|v|^r) ≤ (½(|u|^p+|v|^p))^{r/p}. Let the right side be 1 and G = 1−|a|^p. Let Z be |u|^p or |v|^p with probability ½ each, so 𝔼Z = 1. For s = r/p ∈ [1,2] we have z^s ≤ (2−s)z+(s−1)z², so 𝔼Z^s ≤ 1+(s−1)Var Z. By the sharp two-point inequality (`constructor_SC_v2.md`, Section 1) (2−2/p)(|u|^{p/2}−|v|^{p/2})² ≤ 4G, and (|u|^{p/2}+|v|^{p/2})² ≤ 4; hence Var Z = ¼(|u|^p−|v|^p)² ≤ 2pG/(p−1) and 𝔼Z^s ≤ 1+σG. Also |a|^r = (1−G)^s ≤ 1−G. The left side is at most σ(1−G)+(1−σ)(1+σG) = 1−σ²G ≤ 1.
(ii) As r ≥ p, Minkowski's inequality gives the same for all coordinates: (𝔼_A‖E_Af‖_r^r)^{1/r} ≤ ‖f‖_p.
(iii) Hölder's inequality on (sets) × (cube) with 1/p = (1−h)/2+h/r: F_f(σ)^{1/p} ≤ ((1−σ)^{d/2}‖f‖_2)^{1−h}‖f‖_p^h, and p(1−h)/2 = (r−p)/(r−2) = σ(p−1)/(2(p−2)+σ(p−1)) ≥ σ/3. Finally (1−σ) ≤ e^{−σ}. ∎
This is Meyer's argument, see M. Mendel and A. Naor (Publ. Math. IHÉS 119 (2014), Lemma 5.4). For small σ it is much stronger than Theorem 4.

### 6.3 Theorem 1 with the best constant for p ≥ 3, and a dual form [fix 10]
**Theorem 1′.** For p ≥ 3 and every f: Σ_j(‖f‖^p−‖E_jf‖^p) ≤ (p/2)E⟨f*,Nf⟩. Hence (★_c) on T_d(n) gives ‖e^{−tN}f‖ ≤ e^{−2cdt/p}‖f‖ on T_d(n). For c = 1 this is the best possible rate 2d/p.
*Proof.* With a, b as in Section 1 let h(s) = ½(|a+sb|^p+|a−sb|^p). Then h(1)−h(0) = ψ−|a|^p and h′(1) = (p/2)⟨u*−v*,b⟩ = (p/4)⟨u*−v*,u−v⟩, so in place of Lemma 1 we need h(1)−h(0) ≤ ½h′(1). Along a line |x|^p is, up to a factor, (t²+β)^m with m = p/2, β ≥ 0. For β = 1 its fourth derivative is 4m(m−1)(1+t²)^{m−4}[3+(12m−18)t²+(2m−1)(2m−3)t⁴] ≥ 0, since m ≥ 3/2; the cases β > 0 and β = 0 follow by scaling and by a limit. So h″ is convex and even, hence nondecreasing on [0,1], and h′ is convex there with h′(0) = 0. So h′(s) ≤ s·h′(1), and integration gives the claim. ∎
(For u close to v there is equality in the limit. For 2 < p < 3 the best factor is larger than p/2, numerically at most 3/2.)
**Dual form.** Multiplication by w = x_1⋯x_n maps T_d(n) onto the functions of degree ≤ n−d and turns E_j into D_j = I−E_j. So (★_c) on T_d(n) says Σ_j‖D_jg‖^p ≤ (n−cd)‖g‖^p for deg g ≤ n−d. In particular **(★) for all n and d is the same as Σ_j‖D_jg‖^p ≤ k‖g‖^p for all g of degree at most k, all k and n.** For p = 2 this is Parseval's identity, for homogeneous g it is Theorem 2. For real g with ‖g‖_∞ ≤ 1 the bound Σ_j‖D_jg‖_p^p ≤ deg g is elementary and noted by Y. Filmus, H. Hatami, N. Keller and N. Lifshitz (arXiv:1404.3396).
