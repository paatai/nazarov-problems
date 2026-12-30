Curated by Paata Ivanisvili

# N027, constant C(Q): blind reconstruction

Started: Tuesday 29 December 2026, 22:00 PT

Level 1. Read: the statements file, `n027_blind_statements.md`, `n027_blind_statements_recursion.md`, the sheet of N027. Not opened: anything else on N027.

## Verdicts (level 1, no hints used)

| Claim | Verdict |
|---|---|
| 1. U(c,c,Q) ≥ 2^{−d}Q(1−(c/C)^{1/2})² | PROVED as stated, every d ≥ 1, Q > 1, for |ε_J| ≤ 1 and for ε_J = ±1 (Sections 1–3) |
| 2. upper bound for C(Q) from U(c,c,Q) ≤ η | PROVED as stated (Section 4) |
| 3. C_K ≤ C(Q) ≤ C_K/(1−(2^d(Q−1)/K)^{1/2})² | PROVED as stated; the sentence "C(Q) can be computed" is proved for the recursion of functions of Theorem 5, not for a discretization of the plane (Section 4) |
| 4. continuity in Q with the explicit bound | PROVED as stated (Section 4) |

Used from the list: (F1) only in Lemma 1 for |ε_J| ≤ 1; (F3), (F4); (F5) only in Claim 3; (F6) only in Claim 4, with a proof of my own in Section 5. (F2) is not used. Not checked by me: (F1)–(F5), which are quoted.

## 0. Skeleton (first note)

Idea for Claim 1. For a datum put P = E[ω1_{ψ≥0}], R = E[|φ|ω]; g(c) = U(c,c,Q).
1. *Scaling.* (tφ,tψ,ω) has the same P and the cost tR. So at every cube I of a datum with ψ_I = −|ψ_I| ≤ −c: P_I ≤ (c/|ψ_I|)R_I + w_I g(c)/Q, if U(z,Q) ≤ g((a+b)/2) for all z (Lemma 1).
2. *Passage of a level.* Start at (φ,ψ) = (0,−c₀); let I be the maximal cubes with a child J, ψ_J > −c₁. Then Σ|I|w_I ≤ 2^d C R/(c₀−c₁): one child of I, with weight w_I, is declared winning in the problem shifted by c₁ (Lemma 2).
3. Add up: P ≤ [c/c₁ + 2^d (g(c)/Q) C/(c₀−c₁)]R. If c₀ < C there is a datum with P > R. Let c₀ → C and take c₁ = (cC)^{1/2}: 2^d g(c)/Q ≥ (1−(c/C)^{1/2})².

## 1. Conventions, scaling, symmetrization

A *datum* is (φ,ψ,ω) as in the statements file, on a cube I₀, with functions constant on the cubes of some generation; |·| is the measure with |I₀| = 1. For a dyadic subcube I: φ_I, ψ_I are the values of the martingales φ, ψ at I, w_I = ⟨ω⟩_I, m_I = min_I ω, P_I = ⟨ω1_{ψ≥0}⟩_I, R_I = ⟨|φ|ω⟩_I, z_I = (a_I,b_I), a_I = −(ψ_I+φ_I), b_I = φ_I−ψ_I; P, R without index belong to I₀. The restriction of a datum to I is a datum with the starting values φ_I, ψ_I, w_I, m_I. "Both classes" means |ε_J| ≤ 1 and ε_J = ±1.

(1.1) V(z,w,m) = mU(z,w/m) ≤ (w/Q)U(z,Q), because U(z,s)/s does not decrease (F3).
(1.2) For t > 0, (tφ,tψ,ω) is a datum with the same coefficients ε_J, the same weight and the same set {ψ ≥ 0}. Applied to I: P_I − tR_I ≤ V(tz_I,w_I,m_I) ≤ (w_I/Q)U(tz_I,Q).
(1.3) Put g(c) = U(c,c,Q), c ≥ 0. For c > 0, by (1.2) with t = 1/c and t = c, g(c) = sup(P−cR) over the data with φ_{I₀} = 0, ψ_{I₀} = −1, w = Q, m = 1. So g is convex on (0,∞). Moreover 0 ≤ g ≤ Q, g = 0 on [C,∞), g > 0 on [0,C) (F4 and the definition of C = C(Q)). Here 0 < C < ∞: C ≤ C*(Q) < ∞ by Theorem 1 (i), (iii), (v) of the sheet, and C ≥ Q, because Lemma 1 below (its proof does not use C) with z = (0,2c) gives g(c) ≥ U(0,2c,Q) = Q−c.
(1.4) *Weak type.* If a datum starts at φ_{I₀} = 0, ψ_{I₀} = −h, h > 0, then P ≤ (C/h)R. (Use (1.2) with t = C/h and U(C,C,Q) = 0.)

**Lemma 1 (both classes).** If z = (a,b), a+b = 2c > 0, then U(z,Q) ≤ g(c).

*Proof.* Replacing (φ,ε_J) by (−φ,−ε_J) one gets U(a,b,s) = U(b,a,s).
*Class |ε_J| ≤ 1.* (c,c) = ½(a,b)+½(b,a), and the segment from (a,b) to (b,a) is admissible (da = −db). By (F1), with half of the N = 2^d children at (a,b), half at (b,a), all w_i = Q, m_i = 1: g(c) ≥ ½U(a,b,Q)+½U(b,a,Q) = U(a,b,Q).
*Class ε_J = ±1.* Let f(a,b) = U(a,b,Q). f is symmetric, concave in each variable (F3), and −|a−b|/2 ≤ f ≤ Q. A concave function that is bounded on [−A−1,A+1] is Lipschitz on [−A,A]; so f is Lipschitz on bounded sets. By symmetry let a < b.
(i) Let 0 < a < b, k = b−a, 0 < β < a, θ = β/(k+β). As a = (1−θ)(a−β)+θb, concavity in the second and then in the first variable gives
 g(a) = f(a,a) ≥ (1−θ)f(a,a−β)+θf(a,b), f(a,a−β) ≥ (1−θ)g(a−β)+θf(b,a−β), f(b,a−β) ≥ f(a,b)−Mβ,
with M independent of β. Hence g(a)−g(a−β) ≥ (2θ−θ²)[f(a,b)−g(a−β)]−Mθβ. Divide by β and let β → 0 (θ/β → 1/k): g′(a−) ≥ (2/k)[f(a,b)−g(a)], where g′(a−) is the left derivative of the convex function g. So f(a,b) ≤ g(a)+(k/2)g′(a−) ≤ g(a+k/2) = g(c), by convexity.
(ii) Let a ≤ 0 < b. By (F3) f(a,b) = Q−(b−a)/2 ≤ Q−(b+a)/2 = Q−c. Letting a′ → 0+ in f(a′,2c−a′) ≤ g(c), which is (i), we get g(c) ≥ f(0,2c) = Q−c. So f(a,b) ≤ g(c). ∎

(1.5) *Consequence.* Let I be a cube of a datum with ψ_I < 0 and 0 < c ≤ |ψ_I|. Take t = c/|ψ_I| in (1.2). The point tz_I has the coordinate sum −2tψ_I = 2c. So P_I ≤ (c/|ψ_I|)R_I + (g(c)/Q)w_I.

## 2. The cost of passing a level

**Lemma 2 (both classes).** Let a datum start at φ_{I₀} = 0, ψ_{I₀} = −c₀, and let 0 < c₁ < c₀. Let 𝓘 be the family of the maximal cubes I (with respect to inclusion) that have a child J with ψ_J > −c₁. Then
(a) the cubes of 𝓘 are disjoint, ψ_I ≤ −c₁ for I ∈ 𝓘, and {ψ ≥ 0} ⊂ ∪𝓘; (b) Σ_{I∈𝓘}|I|w_I ≤ 2^d·(C/(c₀−c₁))·R.

*Proof.* (a) A maximal I is I₀, where ψ = −c₀ < −c₁, or a child of a cube that has no child with ψ_J > −c₁. If ψ ≥ 0 on a final cube L, then on the way from I₀ to L there is a first cube J with ψ_J > −c₁; it is not I₀, and its parent lies in a cube of 𝓘.
(b) Let δ > 0. For I ∈ 𝓘 fix one child J₁ = J₁(I) with ψ_{J₁} > −c₁. Define a new datum (φ′,ψ′,ω′) on I₀:
 • outside ∪𝓘: φ′ = φ, ψ′ = ψ+c₁, ω′ = ω;
 • on a child J ≠ J₁ of I ∈ 𝓘: the constants φ′ = φ_J, ψ′ = ψ_J+c₁, ω′ = m_I;
 • on J₁: a datum of the class with the starting values φ_{J₁}, ψ_{J₁}+c₁ > 0, mean weight w_I and minimum m_I (note 1 ≤ w_I/m_I ≤ Q), such that P″−R″ ≥ w_I−m_I|φ_{J₁}|−δ. It exists by (F3): the smaller of its two coordinates is −(ψ_{J₁}+c₁)−|φ_{J₁}| < 0, so V = w_I−m_I|φ_{J₁}|. As P″ ≤ w_I and R″ ≥ m_I|φ_{J₁}|, we have P″ ≥ w_I−δ and R″ ≤ m_I|φ_{J₁}|+δ.
*It is a datum of the class.* In the cubes that are not contained in a child of a cube of 𝓘 the coefficients ε are the old ones; so ψ′ is a transform of φ′ with the starting value −h, h = c₀−c₁. The A₁ condition ⟨ω′⟩_K ≤ Q min_K ω′: it is clear if K is contained in a child of some I ∈ 𝓘 or in a final cube outside ∪𝓘. If K = I ∈ 𝓘, then min_Iω′ = m_I and ⟨ω′⟩_I = 2^{−d}w_I+(1−2^{−d})m_I ≤ w_I ≤ Qm_I. In the remaining case K is the disjoint union of cubes of 𝓘 and of cubes outside ∪𝓘 on which ω′ = ω; so ⟨ω′⟩_K ≤ w_K ≤ Qm_K and min_Kω′ = m_K.
*Values.* On each J₁ we have P″ ≥ w_I−δ, so P′ ≥ 2^{−d}Σ_{I∈𝓘}|I|(w_I−δ). For I ∈ 𝓘, R_I ≥ m_I⟨|φ|⟩_I ≥ 2^{−d}Σ_Jm_I|φ_J| (J: the children of I). So the cost of the new datum on I is at most R_I+δ, and R′ ≤ R+δ. By (1.4) P′ ≤ (C/h)R′. Let δ → 0. ∎

## 3. Proof of Claim 1

**Proposition 3 (both classes).** Let 0 < c ≤ c₁ < c₀. For every datum with φ_{I₀} = 0, ψ_{I₀} = −c₀:
 P ≤ [ c/c₁ + 2^d·(g(c)/Q)·C/(c₀−c₁) ]·R.
*Proof.* By Lemma 2(a) P = Σ_{I∈𝓘}|I|P_I, and |ψ_I| ≥ c₁ ≥ c for I ∈ 𝓘. By (1.5) P_I ≤ (c/c₁)R_I+(g(c)/Q)w_I. Sum over I, use Σ|I|R_I ≤ R and Lemma 2(b). ∎

**Theorem (Claim 1).** U(c,c,Q) ≥ 2^{−d}Q(1−(c/C)^{1/2})² for 0 ≤ c ≤ C, for every Q > 1, d ≥ 1 and both classes.
*Proof.* For c = 0, U(0,0,Q) = Q by (F3); for c = C the right side is 0. Let 0 < c < C, c₁ = (cC)^{1/2} ∈ (c,C) and c₁ < c₀ < C. As g(c₀) > 0, there is a datum with φ_{I₀} = 0, ψ_{I₀} = −c₀, w = Q, m = 1 and P > R. Here R > 0: if R = 0, then φ = 0, ψ = −c₀ < 0 everywhere and P = 0. By Proposition 3
 1 < c/c₁ + 2^d(g(c)/Q)·C/(c₀−c₁). Let c₀ → C: 1 ≤ c/c₁ + 2^d(g(c)/Q)/(1−c₁/C) = v + 2^d(g(c)/Q)/(1−v), v = (c/C)^{1/2}.
So 2^dg(c)/Q ≥ (1−v)². ∎
(The choice of c₁ is optimal: min over 0 < u < 1 of v²/u+ρ/(1−u) is (v+ρ^{1/2})².)

## 4. Claims 2, 3, 4

**Claim 2.** Let 0 < c ≤ C and U(c,c,Q) ≤ η < 2^{−d}Q. By Claim 1 1−(c/C)^{1/2} ≤ (2^dη/Q)^{1/2} < 1, so (c/C)^{1/2} ≥ 1−(2^dη/Q)^{1/2} > 0, that is, C ≤ c/(1−(2^dη/Q)^{1/2})². ∎

**Claim 3.** Let η_K = Q(Q−1)/K; K > 2^d(Q−1) means η_K < 2^{−d}Q. Let E = {c ≥ 0: U_K(c,c) ≤ 0}, C_K = inf E. For c ≥ C, U_K(c,c) ≤ U(c,c,Q) = 0; so C ∈ E, C_K ≤ C, and C_K = inf(E∩[0,C]). Let c ∈ E∩[0,C]. By (F5) U(c,c,Q) ≤ U_K(c,c)+η_K ≤ η_K. Here c > 0, because U(0,0,Q) = Q > η_K. Claim 2 with η = η_K gives C ≤ c/(1−(2^d(Q−1)/K)^{1/2})². Take the infimum over c. ∎
(In particular C_K > 0. No continuity or monotonicity of c ↦ U_K(c,c) is used.)

*What is proved about computation.* The relative error of C_K is at most ϵ if K ≥ 2^d(Q−1)/(1−(1+ϵ)^{−1/2})², that is, about 2^{d+2}(Q−1)/ϵ² steps. It is enough to know U_K(c,c) approximately: if U_K(c,c) > 0, then c < C; if c > 0 and U_K(c,c) ≤ τ, then C ≤ c/(1−(2^dτ/Q+2^d(Q−1)/K)^{1/2})² whenever the bracket under the root is < 1 (Claim 2 if c ≤ C, trivial if c > C). So bisection in c with values of U_K(c,c) of finite precision gives certified bounds from both sides.
The sentence "C(Q) can be computed" is proved in this sense: K steps of the recursion of Theorem 5 give C(Q) with a known error. Each step contains a supremum over pairs of points and a least concave majorant in the plane; a bound for the error of a discretization of these operations is not contained in (F5), and I do not claim one. (Wording to be kept on the sheet.)

**Claim 4.** Fix d and the class; let 1 < Q < Q′, 2^d(Q′−Q) < Q′.
*C(Q) ≤ C(Q′).* Let 0 ≤ c < C(Q). The data for Q are data for Q′, so with (F3) U_{Q′}(c,c,Q′) ≥ (Q′/Q)U_{Q′}(c,c,Q) ≥ (Q′/Q)U_Q(c,c,Q) > 0. By (F4) c < C(Q′).
*Upper bound.* Let c = C(Q) > 0. By (F6) U_{Q′}(c,c,Q′) ≤ U_Q(c,c,Q)+Q′−Q = Q′−Q < 2^{−d}Q′, and c ≤ C(Q′). Claim 2 for Q′ with η = Q′−Q gives C(Q′) ≤ C(Q)/(1−(2^d(Q′−Q)/Q′)^{1/2})².
*Continuity.* For Q′ ↓ Q the bounds give C(Q′) → C(Q); for Q ↑ Q′ they give C(Q′)(1−(2^d(Q′−Q)/Q′)^{1/2})² ≤ C(Q) ≤ C(Q′), so C(Q) → C(Q′). (So log C is locally Hölder continuous with exponent ½.) ∎

## 5. A short proof of (F6)

(F6) may be used by the rules; I checked it. *Let ω be a dyadic A₁ step weight on a cube J with constant ≤ Q′, 1 < Q < Q′. Then there is a dyadic A₁ weight ω₁ with constant ≤ Q, m_J ≤ ω₁ ≤ ω and (Q/Q′)w_J ≤ ⟨ω₁⟩_J ≤ Qm_J.*
Induction on the number of generations; for a constant weight ω₁ = ω. Let ω₂ on J be composed of the weights ω₁ of the children J_i. Then m_J ≤ ω₂ ≤ ω, so min_Jω₂ = m_J, and ⟨ω₂⟩_J ≥ (Q/Q′)w_J. For τ ≥ m_J the weight min(ω₂,τ) satisfies the A₁ condition on every K ⊂ J_i: ⟨min(ω₂,τ)⟩_K ≤ min(Q min_Kω₂,τ) ≤ Q min_K min(ω₂,τ).
If ⟨ω₂⟩_J ≤ Qm_J, let ω₁ = ω₂. Otherwise choose τ with ⟨min(ω₂,τ)⟩_J = Qm_J (continuity in τ) and ω₁ = min(ω₂,τ); then ⟨ω₁⟩_J = Qm_J ≥ (Q/Q′)w_J, because w_J ≤ Q′m_J. ∎
If w = Q′, m = 1, then ⟨ω₁⟩ = Q and min ω₁ = 1, so for all φ, ψ: E[ω1_{ψ≥0}]−E[|φ|ω] ≤ E[ω₁1_{ψ≥0}]+E[ω−ω₁]−E[|φ|ω₁] ≤ U_Q(z,Q)+Q′−Q. This is (F6).

## 6. Remarks

1. *The datum on J₁ in Lemma 2 can be written down.* Start x = φ_{J₁}, y > 0, mean weight w, minimum m, m ≤ w ≤ Qm. Take a chain J₁ = K_0 ⊃ K_1 ⊃ … ⊃ K_n of cubes, φ = 2^{dn}x on K_n and φ = 0 elsewhere, ω = m on K_n and ω = u elsewhere with the mean w; at each step choose the sign ε for which ψ = y+|x| on the cubes that leave the chain. The mean of ω over K_j does not increase in j, so it is at most w ≤ Qm. Then E[|φ|ω] = m|x| and E[ω1_{ψ≥0}] ≥ w−2^{−dn}m. So of (F3) only an elementary part is needed there.
2. *Where 2^{−d} enters.* Only one child of I is known to pass the level −c₁, and it can carry the weight w_I per unit of measure; its share of I is 2^{−d}.
3. *Why the winning mass P_I and not the value P_I−R_I is estimated.* The cost R_I would be counted twice, in the value and in the cost of the passage. The scaling (1.5) replaces the smallness of the value g(c) at the level c by a bound for the winning mass at the levels below −c₁.
4. *Exponent.* For constant weights (Q = 1) U(c,c,1) = (1−c/2)², C = 2; so there the exponent 2 is exact. I make no claim about the best exponent or constant for Q > 1.
5. *Numerical test (not part of the proof).* `n027_constant_blind_code/check_surgery.py`: 6000 random data (d = 1, 2, both classes, Q = 1.2, 2, 6). The new weight in Lemma 2 always had the A₁ constant ≤ Q, the winning mass was ≥ 2^{−d}Σ|I|w_I up to the loss in Remark 1, and the cost did not increase. No failure.

Finished: Tuesday 29 December 2026, 22:43 PT
