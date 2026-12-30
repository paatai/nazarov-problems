Curated by Paata Ivanisvili

# N129 (Turán's lemma on measurable sets), statements C: blind reconstruction

Started: Tuesday 29 December 2026, 22:55 PT. Level 1. Only input: blind_statements_C.md (md5 5808dad5ade22591dd8062edab06ee7b) and CHECK_BRIEF.md.

## Verdicts (level 1, no hints used)

| Claim | Verdict | Where |
|---|---|---|
| Theorem G (constant 4, gaps at most 2.19/length(I)) | PROVED as stated | 3.1–3.3 |
| Theorem S (symmetric lists, gaps at most π/length(I)) | PROVED as stated | 1.5, 2.4, 3.4 |
| Theorem F (all lists) | PROVED as stated, even with the factor (49/60)^{1/2} if n ≥ 2 | 3.5 |
| Theorem U | PROVED WITH CHANGED CONSTANT: 200 in place of 21 | 4 |
| Lemma Z | PROVED as stated | 1.1, 1.2 |
| Corollary Z1 | PROVED as stated | 1.3, 1.4 |
| Proposition M | PROVED as stated (x, x* not in t^, otherwise the quotient is 0 or undefined) | 2.1–2.3 |

Quoted from the list of the statements file, not checked by me: the interval theorem with (49/60)^{1/2}4^{n−1} (in G, S, F), Turán's lemma for two intervals with 4e (in U), Goluzin's inequality (in M, G, F). Also used: Descartes' rule for real exponential sums, Banach's indicatrix theorem, Hurwitz' theorem, the alternation theorem for Haar spaces, Jensen's formula, Harnack's inequality.
Order of the proofs: Z → Z1 → Z2 (1.5) → sign rule (Section 2, contains M) → compression (3.1) → G, S → F. Theorem U uses only Z1 (Langer's bound) and the two-interval lemma.

## 0. Skeleton (first note)

*Lemma Z.* Argument principle on α < Re z < β. On a vertical line p(x+iy) = Σ C_j e^{−λ_j y}, C_j = c_j e^{iλ_j x}; by Descartes' rule for each direction θ and integration over θ the total variation of arg p on the line is ≤ Σ ang_j(x). *Z1:* case analysis of one bracket.
*Equality case (used in S):* if p has exactly n−1 zeros in α < Re z < β and all gaps are ≤ π/(β−α), then all inequalities are equalities, so arg p is monotone on Re z = β, that is Re(p′/p) ≥ 0 there: |p| increases to the right of its zeros.
*Proposition M.* The functions that vanish on t^ form a plane span(u,v); f = u/v is univalent in a strip of width π/h by Z1, and d/ds log|q_s(x)/q_s(x*)| = Re of a Möbius-invariant expression in f; Goluzin's inequality bounds its argument by 2 log(1/cos(hL/2)) < π/2.
*Theorems G, S.* Lagrange interpolation at points t_j ∈ E that are mapped to t′_j ∈ J by the compression σ(t) = a+|E∩[a,t]|, J an interval, |J| = |E|. In the frame of t_j all other nodes move towards t_j, so |ℓ_j(x;t)| ≤ |ℓ_j(x−δ_j;t′)|. G: t′ = Fekete points of J. S: t′ = alternation points of the extremal function of J.
*Theorem F.* Insert K frequencies, use G.
*Theorem U.* Large spread: p → p′−iλ_1p or p′−iλ_np (one term less) with a weak-type bound for p′/p. Small spread: zeros and Harnack. The constant 21 is not clear yet.

## 1. Lemma Z, Corollary Z1, and the equality case

**1.1 Variation of the argument on a vertical line.** Let all c_j ≠ 0, x ∈ ℝ, and p ≠ 0 on Re z = x. Let A be a continuous branch of y ↦ arg p(x+iy). Then its total variation is TV(A) ≤ Σ_j ang_j(x).
*Proof.* p(x+iy) = Σ_jC_je^{−λ_jy}, C_j = c_je^{iλ_jx}. For θ ∈ [0,π) the points y with A(y) ≡ θ+π/2 (mod π) are the zeros of the real function r_θ(y) = Σ_jRe(e^{−iθ}C_j)e^{−λ_jy}. For all but finitely many θ no coefficient of r_θ is 0, and by Descartes' rule of signs for real exponential sums r_θ has at most as many real zeros as there are j with Re(e^{−iθ}C_j)·Re(e^{−iθ}C_{j+1}) < 0. The set of θ ∈ [0,π) for which this happens for a given j has measure ang_j(x). By Banach's indicatrix theorem TV(A) = ∫_0^π #{y: A(y) ≡ θ+π/2 mod π}dθ ≤ Σ_jang_j(x). ∎

**1.2 Proof of Lemma Z.** Put V_x = lim_{Y→∞}[A(Y)−A(−Y)]; the limit exists, since p(x+iy) ~ C_1e^{−λ_1y} for y → +∞ and ~ C_ne^{−λ_ny} for y → −∞. Choose α < α′ < β′ < β such that all (finitely many) zeros of the strip lie in α′ < Re z < β′ and p ≠ 0 on the two lines. Apply the argument principle to [α′,β′]×[−Y,Y], Y → ∞. On the lower side p ~ c_ne^{iλ_nz}, on the upper side p ~ c_1e^{iλ_1z}; so
(1.1) 2πN = (λ_n−λ_1)(β′−α′) + V_{β′} − V_{α′} ≤ Σ_j[μ_j(β′−α′)+ang_j(β′)+ang_j(α′)].
Let α′ → α, β′ → β; ang_j is continuous. ∎

**1.3 One bracket.** If 0 ≤ μl ≤ π, then μl+ang(α)+ang(β) ≤ 2π. Let φ ∈ (−π,π] be the argument of c_{j+1}e^{iλ_{j+1}α}/(c_je^{iλ_jα}); at β it is φ+μl. If φ ≥ 0 and φ+μl ≤ π, the sum is 2(φ+μl) ≤ 2π; if φ ≥ 0 and φ+μl > π, it is μl+φ+(2π−φ−μl) = 2π; if φ+μl ≤ 0, it is 2|φ| ≤ 2π; if φ < 0 < φ+μl, it is 2μl ≤ 2π. ∎

**1.4 Proof of Corollary Z1.** Langer's bound: use ang_j ≤ π; if some c_j vanish, apply it to the shorter list. Let all gaps be ≤ π/l. If all c_j ≠ 0, 1.3 and Lemma Z give N ≤ n−1. If p ≠ 0 has n zeros in the open strip and some c_j = 0, change these c_j a little; by Hurwitz' theorem the new function still has n zeros there, a contradiction. If det(e^{iλ_jT_k}) = 0, some p ≠ 0 vanishes at the n points T_k. ∎

**1.5 Lemma Z2 (equality).** Let all gaps be ≤ h, α < β, h(β−α) < π, and let q ≠ 0 in the span have n−1 zeros in α < Re z < β. Then Re(q′/q) ≥ 0 on Re z = β. *Consequence:* if q ≠ 0 has n−1 real zeros in [a,b), h(b−a) < π, then |q| does not decrease on [τ,b], τ the largest zero.
*Proof.* Put l = β−α. (i) All c_j ≠ 0: otherwise, in a slightly narrower strip of width l′ < l that still contains the n−1 zeros, a gap of the list of the non-zero terms that consists of r ≥ 2 old gaps has the bracket < rπ+2π ≤ 2πr, and gaps with r = 1 have brackets ≤ 2π; if c_1 = 0 or c_n = 0, a gap is lost. In all cases 2πN < 2π(n−1). (ii) q ≠ 0 on Re z = β and, after moving α a little to the left, on Re z = α, because a strip of width < π/h has at most n−1 zeros. By (1.1) with α, β, 1.1 and 1.3: 2π(n−1) = Sl+V_β−V_α ≤ Σ_j[μ_jl+ang_j(α)+ang_j(β)] ≤ 2π(n−1). So V_β = TV(A) on Re z = β, that is, arg q(β+iy) does not decrease in y; its derivative is Re(q′/q)(β+iy). For the consequence take β = x ∈ (τ,b], α < a close to a; (log|q|)′(x) = Re(q′/q)(x). ∎

## 2. Moving one zero

Let all gaps be ≤ h, L > 0, hL < π, t^ = n−2 points of [0,L] (n ≥ 2), ω(z) = Π(z−t^_i), U = {q in the span: q vanishes on t^} (with multiplicities), Σ = {|Re z−L/2| < π/(2h)} ⊃ [0,L].
**2.1 The univalent function.** By Corollary Z1 a nonzero q ∈ U has at most one zero more in Σ. So dim U = 2 (otherwise some q ≠ 0 vanishes at two more points), for a basis u, v the functions u/ω, v/ω have no common zero in Σ, and f = u/v: Σ → Ĉ is injective: if f(z′) = f(z″), z′ ≠ z″, a combination q ≠ 0 of u, v has q/ω = 0 at z′ and z″. As Σ is not compact, f omits a value; changing the basis we may assume that it is ∞, so f is holomorphic and univalent in Σ. For s ∈ Σ let q_s ∈ U be the function with (q_s/ω)(s) = 0. For real x* < x in [0,L], not in t^, q_s(x)/q_s(x*) = const·(f(s)−f(x))/(f(s)−f(x*)), hence for real s
(2.1) (d/ds)log|q_s(x)/q_s(x*)| = Re Φ_f(x*,x,s), Φ_f(t_1,t_2,t_3) = f′(t_3)(f(t_2)−f(t_1))/[(f(t_3)−f(t_1))(f(t_3)−f(t_2))].
**Lemma 2 (sign rule).** Suppose (a) hL ≤ 2.19, or (b) hL < π and the list is symmetric. Then for all s ∈ [0,L]∖{x,x*} the derivative (2.1) has the sign of (x−x*)/((s−x*)(s−x)), as for polynomials: it is < 0 for x* < s < x and > 0 for s > x and for s < x*.
(a) *implies Proposition M.*

**2.2 Goluzin's inequality.** Let G be holomorphic and univalent in the unit disc, ℓ(z,ζ) = log[(G(z)−G(ζ))/(z−ζ)] (a holomorphic branch, ℓ(z,z) = log G′(z)). For points z_μ of the disc and γ_μ ∈ ℂ with Σγ_μ = 0
|Σγ_μγ_νℓ(z_μ,z_ν)| ≤ H(γ) := Σγ_μγ̄_ν log(1/(1−z_μz̄_ν)). (In the usual form there are the additional factors z_μz_ν/(G(z_μ)G(z_ν)), G ∈ S; they cancel if Σγ_μ = 0.) H is a positive semidefinite Hermitian form. For B(γ,δ) = Σγ_μδ_νℓ(z_μ,z_ν), Σγ = Σδ = 0, polarization gives |B(γ,δ)| ≤ ¼[H(γ+δ)+H(γ−δ)] = ½[H(γ)+H(δ)], and, with tγ, δ/t, |B(γ,δ)| ≤ (H(γ)H(δ))^{1/2}.

**2.3 Proof of (a).** z = κ(w) = tan(h(w−L/2)/2) maps Σ onto the unit disc; it is real and increasing on Σ∩ℝ. Let G = f∘κ^{−1}, t_1 = x*, t_2 = x, t_3 = s, z_i = κ(t_i). Then Φ_f(t_1,t_2,t_3) = κ′(s)Φ_G(z_1,z_2,z_3), κ′(s) > 0. With γ = e_1−e_3, δ = e_2−e_3, Λ := B(γ,δ) = ℓ(z_1,z_2)−ℓ(z_1,z_3)−ℓ(z_3,z_2)+ℓ(z_3,z_3) we have e^Λ = Φ_G/Φ_id, Φ_id = (z_2−z_1)/((z_3−z_1)(z_3−z_2)) real.
Put u_i = h(t_i−L/2) ∈ [−a,a], a = hL/2 ≤ 1.095. Then H(γ) = log[(1−z_1z_3)²/((1−z_1²)(1−z_3²))] = log[cos²((u_1+u_3)/2)/(cos u_1 cos u_3)] ≤ 2 log(1/cos a), and the same for H(δ). So |Im Λ| ≤ |Λ| ≤ 2 log(1/cos a) < π/2, because cos a ≥ cos 1.095 > 0.4580 > 0.4560 > e^{−π/4}. Hence Re Φ_G has the sign of Φ_id. ∎
**2.4 Proof of (b).** Let λ_j+λ_{n+1−j} = c. After multiplication by e^{−icz/2} (which changes no modulus on ℝ) the span is invariant under q ↦ conj q(z̄); so u, v can be chosen real on ℝ. f maps the open interval Σ∩ℝ injectively into ℝ∪{∞}, not onto, so we may assume that f is finite there; f′ ≠ 0. For fixed x* < x the function s ↦ Φ_f(x*,x,s) is real, continuous and ≠ 0 (f is injective, f′ ≠ 0) on each of the three intervals s < x*, x* < s < x, s > x; and Φ_f ~ −1/(s−x*) as s → x*, Φ_f ~ 1/(s−x) as s → x. This gives the signs. ∎

## 3. Theorems G, S, F

For distinct nodes t_1 < … < t_n in an interval of length < π/h (gaps ≤ h) let ℓ_j(·;t) be the function of the span with ℓ_j(t_i;t) = δ_ij (it exists by Z1); p = Σ_jp(t_j)ℓ_j(·;t), and |ℓ_j(x;t)| = |q(x)/q(t_j)| if q ≠ 0 vanishes at the t_i, i ≠ j.

**3.1 Lemma 3 (compression).** Let [a,b], L = b−a, satisfy (a) or (b) of Lemma 2, let a ≤ t_1 < … < t_n < x ≤ b, 0 ≤ δ_1 ≤ … ≤ δ_n, t′_j = t_j−δ_j, a ≤ t′_1 < … < t′_n. Then |ℓ_j(x;t)| ≤ |ℓ_j(x−δ_j;t′)| for all j, and t′_n < x−δ_j ≤ x.
*Proof.* The span is invariant under translations, so |ℓ_j(x−δ_j;t′)| = |ℓ_j(x;t″)|, t″_i = t′_i+δ_j = t_i−(δ_i−δ_j). Here t″_j = t_j; for i > j, t_j < t″_i ≤ t_i; for i < j, t_i ≤ t″_i < t_j. Move the zeros of q one by one, first i = j+1, …, n to the left, then i = j−1, …, 1 to the right; they stay distinct, in [t_1,x], and do not meet t_j or x. By Lemma 2 with x* = t_j, |q(x)/q(t_j)| does not decrease in any of these moves. ∎

**3.2 Choice of the nodes.** Let E ⊂ I be compact, |E| > 0, x ∈ I∖E (for x ∈ E there is nothing to prove), M = sup_E|p|. One of the two parts I′ of I on the sides of x has |E∩I′|/|I′| ≥ |E|/|I|. Reflect if necessary (t → −t; the hypotheses on the list are symmetric): I′ = [a,x]. Let E′ = E∩I′, e = |E′| (< x−a, as x ∉ E), J = [a,a+e], σ(t) = a+|E′∩[a,t]|. σ maps E′ onto J: for y ∈ J, y > a, the point min σ^{−1}(y) is a limit of points of E′, and so is max σ^{−1}(a). For given t′_1 < … < t′_n in J choose t_j ∈ E′ with σ(t_j) = t′_j. Then δ_j = t_j−t′_j = |[a,t_j]∖E′| is ≥ 0 and does not decrease in j, and t_n < x: Lemma 3 applies. Let A = (49/60)^{1/2}(4|I′|/e)^{n−1} ≤ (49/60)^{1/2}(4|I|/|E|)^{n−1}, the constant of the interval theorem for J ⊂ I′.

**3.3 Theorem G.** Let t′ maximize |det(e^{iλ_jT_k})| over J^n. The maximum is > 0 (Z1), so the t′_j are distinct, and |ℓ_j(·;t′)| ≤ 1 on J. By Lemma 3(a) and the interval theorem for ℓ_j(·;t′): |ℓ_j(x;t)| ≤ |ℓ_j(x−δ_j;t′)| ≤ A. So |p(x)| ≤ Σ_j|p(t_j)||ℓ_j(x;t)| ≤ nAM. For measurable E take compact E_k ⊂ E, |E_k| → |E|. ∎

**3.4 Theorem S.** *Let first h|I| < π.* We may assume λ_j+λ_{n+1−j} = 0 (multiply by e^{−ict/2}); let V be the space of the functions of the span that are real on ℝ, dim_ℝV = n. Multiply p by a constant so that p(x) = |p(x)|, and let r = ½(p+p̄) ∈ V on ℝ; so |r| ≤ M on E, r(x) = |p(x)|. V_0 = {v ∈ V: v(x) = 0} has dimension n−1 ≥ 1, and a nonzero v ∈ V_0 has at most n−2 zeros in J (Z1; x ∉ J). Take v_1 ∈ V, v_1(x) = 1. By the alternation theorem the error w = v_1−v_0 of the best uniform approximation of v_1 on J by V_0 satisfies w(t′_j) = ±(−1)^{n−j}‖w‖_J at n points t′_1 < … < t′_n of J, ‖w‖_J > 0, w(x) = 1. The function ℓ_j(·;t′) is real, is 1 at t′_j and has in [a,x] only the simple zeros t′_i, i ≠ j; so ℓ_j(x;t′) has the sign (−1)^{n−j}, and Σ_j|ℓ_j(x;t′)| = |w(x)|/‖w‖_J ≤ A by the interval theorem. With the nodes t_j of 3.2, Lemma 3(b) and Lemma Z2 (all zeros of ℓ_j(·;t′) lie in [a,t′_n], t′_n < x−δ_j ≤ x):
|ℓ_j(x;t)| ≤ |ℓ_j(x−δ_j;t′)| ≤ |ℓ_j(x;t′)|. So |p(x)| = r(x) ≤ MΣ_j|ℓ_j(x;t)| ≤ AM.
*If h|I| = π*, apply this to p_ε(t) = Σc_je^{i(1−ε)λ_jt} and let ε → 0 (uniform convergence on I). Measurable E as in 3.3. ∎

**3.5 Theorem F.** For n = 1 |p| is constant and K = 0. Let n ≥ 2, y_j = μ_j|I|/2.19 > 0. Insert ⌈y_j⌉−1 equidistant frequencies in the j-th gap. The new gaps are μ_j/⌈y_j⌉ ≤ 2.19/|I|, the new list has n+K elements, and p belongs to its span. Theorem G gives the claim, with the additional factor (49/60)^{1/2} < 1. As ⌈y⌉−1 = 0 for y ≤ 1 and < y for y > 1, K ≤ (|I|/2.19)Σ_{μ_j > 2.19/|I|}μ_j. If this is o(n) and |E|/|I| is fixed, then (n+K)(4|I|/|E|)^K = e^{o(n)}, which is (T4). ∎

## 4. Theorem U with the constant 200

**Theorem U′.** sup_I|p| ≤ (200|I|/|E|)^{n−1}GM_E(p) for all n, all real frequencies, all measurable E ⊂ I, |E| > 0.
Induction on n; n = 1 is trivial. Let n ≥ 2, m = n−1.
**4.1 Normalization.** All c_j ≠ 0 (otherwise use the shorter list; 200|I|/|E| ≥ 1). *Rational case is enough:* if λ_j^{(k)} → λ_j, the functions p_k converge uniformly on I, and limsup GM_E(p_k) ≤ GM_E(p) by Fatou's lemma. So λ_j ∈ λ_1+εℤ for some ε > 0. By dilation |I| = 1; multiplying by an exponential, λ_1 = −σ, λ_n = σ, S = 2σ; by translation and scaling 0 ∈ I (closed), sup_I|p| = |p(0)| = 1. Then I ⊂ [−1,1], p(z) = e^{−iσz}P(e^{iεz}), P(w) = cΠ(w−w_k) a polynomial of degree S/ε, P(0) ≠ 0. Zeros of p: z_k = x_k+iy_k; |w_k| < 1 iff y_k > 0. Put φ = log|p| on ℝ; P_y is the Poisson integral, z = x+iy.

**4.2 The function p\*.** Let P*(w) = cΠ_{|w_k|≥1}(w−w_k)Π_{|w_k|<1}(1−w̄_kw), p*(z) = e^{−iσz}P*(e^{iεz}). P* has no zeros in |w| < 1, |P*| = |P| for |w| = 1, |P| ≤ |P*| for |w| < 1. So for y > 0
(4.1) log|p(z)| ≤ Φ(z) := log|p*(z)| = σy+P_yφ(x); the same bound holds for log|p(z̄)| (apply it to conj p(z̄)).
Let g̃ = p*′/p*, T = ∂_yΦ = −Im g̃. From Re(w/(w−a)) = ½−½(|a|²−|w|²)/|w−a|² we get T = (ε/2)Σ_k(|w_k*|²−|w|²)/|w−w_k*|² ≥ 0 for y ≥ 0, where w_k* are the zeros of P*, |w_k*| ≥ 1. T is a positive harmonic function in y > 0. On ℝ the functions g = p′/p and g̃ have the same real part φ′, and |Im g| ≤ T, because for |w| = 1, |w_k| < 1 the terms of w_k and 1/w̄_k differ only by the sign of the contribution to Im g. Hence for q_1 = p′−iλ_1p, q_n = p′−iλ_np
(4.2) |q_1/p|, |q_n/p| ≤ |G| on ℝ, G = g̃−iσ, and Im G = −T−σ < 0 for y > 0.

**4.3 Growth.** Let γ = 0 on I and γ(t) = log(4e(1+dist(t,I))) off I. Turán's lemma for I and the interval spanned by I and t gives φ ≤ mγ on ℝ. As γ(t) ≤ log(4e(1+|t|)) ≤ log(4√2e)+½log(1+t²) and log|z+i| is the Poisson integral of ½log(1+t²),
(4.3) Γ := P_yγ ≤ log(4√2e)+log(1+|z|), log|p(z)| ≤ σ|y|+m log(4√2e(1+|z|)) for all z ∈ ℂ.

**4.4 Large spread, S ≥ m.** As q_1−q_n = 2iσp, we have sup_I|q| ≥ (S/2)sup_I|p| for q = q_1 or q = q_n. q has n−1 terms.
*Bounds at iY, Y = 2.* Ψ := mΓ+σy−Φ = P_y[mγ−φ] is ≥ 0 and harmonic. For nonnegative harmonic functions u in the half-plane |∇u| ≤ u/y, and u(iy) ≥ (y/Y)u(iY) for y ≤ Y. So Φ(iY) = φ(0)+∫_0^YT(iy)dy ≥ (Y/2)T(iY). Write G(iY) = ξ−iη, η = T(iY)+σ, ξ = Φ_x(iY). From Φ = mΓ+σy−Ψ, at iY:
|(ξ,T−σ)| ≤ m|∇Γ|+|∇Ψ| ≤ (2mΓ+σY−Φ)/Y ≤ 2mΓ/Y+σ−T/2.
Hence T ≤ (4/3)(σ+mΓ/Y), η ≤ η̂ := (7/3)σ+(4/3)mΓ/Y and |ξ| ≤ σ+2mΓ/Y ≤ (3/2)η̂.
*The mean of log|G|.* For λ > 0 the function u = log|G−iλ|−log λ is harmonic in y > 0; as Im G ≤ 0, u ≥ 0 and u ≥ log(|G|/λ). By Fatou's lemma ∫P_Y(t)log⁺(|G(t)|/λ)dt ≤ u(iY) = ½log[((η+λ)²+ξ²)/λ²] ≤ η/λ+ξ²/(2λ²). On E ⊂ [−1,1] the Poisson kernel is ≥ p_0 := Y/(π(1+Y²)) = 2/(5π). So
(1/|E|)∫_Elog|G| ≤ log λ+(p_0|E|)^{−1}(η/λ+ξ²/(2λ²)), and with λ = η̂/(p_0|E|) this is ≤ log(η̂/(p_0|E|))+1+(9/8)p_0. By (4.2) GM_E(|q/p|) ≤ e^{1+(9/8)p_0}·η̂/(p_0|E|).
*Numbers.* e^{1+(9/8)p_0}/p_0 < 24.65. By (4.3) Γ(2i) ≤ log(4√2e)+log 3 < 3.832; with σ = S/2, m ≤ S: η̂ ≤ (7/6+(2/3)·3.832)S < 3.722S. By the induction hypothesis for q,
sup_I|p| ≤ (2/S)sup_I|q| ≤ (2/S)(200/|E|)^{m−1}GM_E(q) = (2/S)(200/|E|)^{m−1}GM_E(|q/p|)GM_E(p) ≤ (200/|E|)^{m−1}·(183.6/|E|)·GM_E(p).

**4.5 Small spread, S ≤ m.** No induction is needed. Let R = 50, κ = log(4√2e(1+R)), V(ζ) = σ|Im ζ|+mκ; log|p| ≤ V on |ζ| = R by (4.3). Let P_R(t,ζ) be the Poisson kernel of |ζ| < R, dμ the normalized arc length, J = Σ_{|z_k|<R}log(R/|z_k|) ≥ 0. Jensen's formula and p(0) = 1 in modulus give ∫log|p|dμ = J. For −1 ≤ t ≤ 1, p(t) ≠ 0,
log|p(t)| = ∫P_R(t,·)log|p|dμ − Σ_{|z_k|<R}log|(R²−z̄_kt)/(R(t−z_k))|.
From |sin θ| = 2/π−(4/π)Σ_{k≥1}cos 2kθ/(4k²−1), Σ1/(4k²−1) = ½: ∫P_R(t,ζ)|Im ζ|dμ ≥ (2/π)(R−1/R). Harnack's inequality for V−log|p| ≥ 0: ∫P_R(t,·)(V−log|p|)dμ ≤ ((R+1)/(R−1))(mκ+2σR/π−J). So
∫P_R(t,·)log|p|dμ ≥ J−2mκ/(R−1)−(2σ/π)(2R/(R−1)+1/R).
Moreover |R²−z̄_kt| ≤ R(R+1) and |z_k| ≤ 1+|t−z_k|, |t−z_k| ≥ |t−x_k|. With N = #{k: |z_k| < R} ≤ m+2σR/π (Corollary Z1, strip of width 2R):
log|p(t)| ≥ −2mκ/(R−1)−(2σ/π)(2R/(R−1)+1/R)−N log(1+1/R)−Σ_{|z_k|<R}log(1+1/|t−x_k|).
*Mean over E of the last sum.* log(1+1/d) = ∫_d^∞dr/(r(1+r)). Let ν(t,r) = #{k: |z_k| < R, |t−x_k| < r}. By Z1 ν(t,r) ≤ m+2σ min(r,R)/π; and for r ≤ |E|/2 ≤ ½ ∫_Eν(t,r)dt ≤ 2r·#{k: dist(x_k,I) < r} ≤ 2r(m+2σ/π), a strip of width ≤ 2. So the mean is at most
(m+2σ/π)+m log(1+2/|E|)+(2σ/π)[log(1+R)+R log(1+1/R)].
As 1+2/|E| ≤ 3/|E|, R log(1+1/R) ≤ 1, 2σ = S ≤ m, we get log(1/GM_E(p)) ≤ m log(C/|E|),
log C = log 3+1+log(1+1/R)+2κ/(R−1)+(1/π)[2R/(R−1)+1/R+3+log(1+R)] < 5.2530, C < 191.2.
So sup_I|p| = 1 ≤ (200/|E|)^mGM_E(p). ∎
(The constant 21 of the claim is not reached; no attempt was made to optimize. GM_E(p) ≤ sup_E|p| gives the second inequality.)

## 5. Remarks and tests

1. *The number 2.19.* In Lemma 2(a) any L with hL < 2 arccos(e^{−π/4}) = 2.1947… is allowed. In random tests the sign rule also held for larger windows (up to hL = 5.5); I have no proof beyond 2.1947 for lists that are not symmetric.
2. *The factor n in Theorem G* comes from adding the n terms |ℓ_j(x;t)| one by one: the evaluation points x−δ_j are different, and for complex functions there is no common extremal function. For symmetric lists Lemma Z2 brings all evaluation points to x, and the alternation function adds the terms without loss.
3. *Theorem U.* The two losses are Harnack's inequality at one point (4.4) and the far zeros (4.5).
4. *Tests (not part of the proofs), `n129_C_blind_code/`.* `small_tests.py`: Proposition M (1500 random cases for each window), Theorems G and S for n = 2, 3 and sets of two intervals (largest quotient left/right side 0.22 and 0.36), Lemma Z (3000 cases; equality occurs). `check_steps.py`: Lemma Z2, inequality (4.2), the bounds at iY and the mean of log|q/p| in 4.4 (2500 cases). No violation.

Finished: Tuesday 29 December 2026, 23:33 PT
