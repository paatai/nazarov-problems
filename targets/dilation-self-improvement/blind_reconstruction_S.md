Curated by Paata Ivanisvili

# Blind reconstruction N104 (constructor S): core operations and the dilation inequality with exponent 1/n

Started: 29 December 2026, 21:08 PT. Level 1. Input: only `blind_inputs/n104_blind_statements_S.md` (md5 5ec708e1c23b42f2a5a43ca3dd1faa14), `briefs/CHECK_BRIEF.md`, `briefs/OWN_VM_RULES.md`. No other file on N104 was opened. Bobkov–Nazarov 2007, Theorem 1.1, and Fradelizi 2009, Theorem 1, are not used.

## Status table

| claim | verdict | level | where |
|---|---|---|---|
| Theorem 1 | PROVED | 1 | Sections 2–5 |
| Corollary | PROVED | 1 | Section 1 |

**Plan.** (1) The Corollary is checked directly. (2) Every core operation as in Theorem 1 satisfies A♭⊂A_δ (Lemma 1); so it is enough to prove the inequality of Theorem 1 for A_δ. (3) For A_δ: a one-dimensional inequality for densities ℓ^{n−1}, ℓ affine (Lemma 2), an approximation by open sets (Lemma 3), and the localization lemma of Lovász–Simonovits / Kannan–Lovász–Simonovits (Proposition 4).

"Segment" means a bounded interval of a line. In the definition of A_δ it suffices to consider closed segments [u,v], u,v∈K, u≠v: any other segment Δ⊂K containing x is the union of an increasing sequence of closed segments containing x (and for a single point there is nothing to check).

## 1. Corollary — PROVED (level 1)

Let K⊂ℝⁿ be open and convex, A⊂K Borel. *Measurability.* f(u,v)=∫_0^1 1_A((1−t)u+tv)dt is a Borel function on K×K (Tonelli), and |A∩[u,v]|=f(u,v)|u−v| for u≠v. The set Z={(u,v,t)∈K×K×[0,1]: u≠v, f(u,v)<1−δ} is Borel, and A_δ=A∖Φ(Z) with the continuous map Φ(u,v,t)=(1−t)u+tv. Φ(Z) is analytic, hence universally measurable, and so is A_δ. Clearly A_δ⊂A.

*(M)* is clear, since |A∩Δ|≤|A'∩Δ|.

*(P)* Let P, K̃, x be as in (P) and P(x)∈A_δ. Then x∈K̃∩P^{−1}(A). Let Δ̃=[u,v]⊂K̃ contain x, u≠v. If P(u)=P(v), then P(Δ̃)={P(x)}⊂A and |P^{−1}(A)∩Δ̃|=|Δ̃|. If P(u)≠P(v), then P maps Δ̃ affinely and bijectively onto the segment Δ=[P(u),P(v)]⊂K, which contains P(x), so |P^{−1}(A)∩Δ̃|/|Δ̃|=|A∩Δ|/|Δ|≥1−δ. Hence x∈(K̃∩P^{−1}(A))_δ.

*(E)* Let K=(y,z), x∈A_δ, [x,z)⊂A, z'>z, A'=A∪[z,z'); then [x,z')⊂A'. Let w∈[x,z') and let Δ=[p,q]⊂(y,z') contain w. If p≥x, then Δ⊂A'. If p<x (≤w≤q), then [p,x]⊂K is a segment containing x, so |A'∩Δ|=|A∩[p,x]|+(q−x)≥(1−δ)(x−p)+(q−x)≥(1−δ)(q−p). So w∈(A')_δ, computed in (y,z'). ∎

*Remark.* A_δ also satisfies the one-dimensional hypothesis of Theorem 1: by Lemma 2 below with n=1, |A|≥δ|A_δ|+(1−δ)|K|≥|A_δ|^δ|K|^{1−δ} if A_δ≠∅, and for A_δ=∅ the right side is 0. So Theorem 1 applies to ♭=(·)_δ.

## 2. Reduction of Theorem 1 to A_δ

**Lemma 1.** Let ♭ be a core operation with (E) such that |A|≥|A♭|^δ|K|^{1−δ} for all bounded open intervals K and Borel A⊂K. Then A♭⊂A_δ for all n≥1, all bounded open convex K⊂ℝⁿ and all Borel A⊂K (both computed in K).

*Proof.* *Step 1: n=1.* Let K=(y₀,z₀), B⊂K Borel, x∈B♭, y₀≤p<x. We claim
(2.1) |B∩(p,x)|≥(1−δ)(x−p).
Choose ε>0 with x+ε<z₀ and put K₁=(p,x+ε)⊂K. By (P) with the identity map and K̃=K₁, x∈(B∩K₁)♭, computed in K₁. Let B₁=(B∩(p,x))∪[x,x+ε). Then B∩K₁⊂B₁⊂K₁, so x∈B₁♭ by (M), and [x,x+ε)⊂B₁. For T>ε, (E) with z=x+ε, z'=x+T shows that all points of [x,x+T) belong to B₂♭, computed in K₂=(p,x+T), where B₂=B₁∪[x+ε,x+T)=(B∩(p,x))∪[x,x+T). Put m=|B∩(p,x)|, l=x−p. The one-dimensional hypothesis for B₂⊂K₂ gives
m+T=|B₂|≥|B₂♭|^δ|K₂|^{1−δ}≥T^δ(T+l)^{1−δ}=T(1+l/T)^{1−δ}.
Since T(1+l/T)^{1−δ}−T→(1−δ)l as T→∞, m≥(1−δ)l. This is (2.1).
By (P) with P(t)=−t and K̃=−K, −x∈(−B)♭, computed in −K. So (2.1) for −B gives
(2.2) |B∩(x,q)|≥(1−δ)(q−x) for x<q≤z₀.
*Step 2: general n.* Let x∈A♭ and let Δ⊂K be a closed segment containing x, Δ={x+te: −r≤t≤q}, |e|=1, r,q≥0. Let P(t)=x+te and K̃={t∈ℝ: x+te∈K}, a bounded open interval containing [−r,q], and B=K̃∩P^{−1}(A). By (P), 0∈B♭, computed in K̃. By (2.1) and (2.2), |A∩Δ|=|B∩[−r,0]|+|B∩[0,q]|≥(1−δ)(r+q)=(1−δ)|Δ|. As x∈A♭⊂A, x∈A_δ. ∎

Consequently, if |A♭|>0 then |A_δ|≥|A♭|>0, and Theorem 1 follows from Proposition 4 in Section 5: |A|^{1/n}≥δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}≥δ|A♭|^{1/n}+(1−δ)|K|^{1/n}.

## 3. The one-dimensional inequality

**Lemma 2.** Let n≥1, 0<δ<1, I=(a,b) a bounded interval, ℓ:[a,b]→[0,∞) affine, ℓ≢0, and dν=ℓ^{n−1}dt on I (dν=dt if n=1). Let C⊂B⊂I, B Borel, C Lebesgue measurable, C≠∅, and suppose
(3.1) |B∩Δ|≥(1−δ)|Δ| for every segment Δ⊂I that contains a point of C.
Then ν(B)^{1/n}≥δν(C)^{1/n}+(1−δ)ν(I)^{1/n}.

*Proof.* Reflecting I if necessary we may assume that ℓ is nonincreasing; let ψ=ℓ^{n−1}, a nonincreasing C¹ function ≥0. Let C̄ be the closure of C in ℝ and c=min C̄; then a≤c<b. Applying (3.1) to segments with an end point in C and passing to limits (all quantities are continuous in the end points),
(3.2) |B∩(p,x)|≥(1−δ)(x−p) for x∈C̄, a≤p<x; |B∩(x,q)|≥(1−δ)(q−x) for x∈C̄, x<q≤b.

*(i) |C̄∖B|=0.* By Lebesgue's density theorem |B∩(x,x+r)|/r→0 (r↓0) for almost every x∈I∖B. By (3.2) this is false for x∈C̄∩I.

*(ii) ν(B∩(c,b))≥δν(C)+(1−δ)ν((c,b)).* Let J=(d,f) be a component of the open set (c,b)∖C̄. Then d∈C̄. From ψ(t)=ψ(f)+∫_t^f(−ψ'(q))dq, −ψ'≥0, and (3.2) with x=d,
ν(B∩J)=ψ(f)|B∩J|+∫_d^f(−ψ'(q))|B∩(d,q)|dq≥(1−δ)[ψ(f)(f−d)+∫_d^f(−ψ'(q))(q−d)dq]=(1−δ)ν(J).
Summing over the components and using (i),
ν(B∩(c,b))≥ν(C̄∩(c,b))+(1−δ)ν((c,b)∖C̄)=δν(C̄∩(c,b))+(1−δ)ν((c,b)), and C⊂[c,b)∩C̄.

*(iii) ν(B∩(a,c))≥ν((u,c)), u:=(1−δ)a+δc.* Let c>a. By (3.2) with x=c, p=a: |B∩(a,c)|≥(1−δ)(c−a)=c−u, that is |B∩(a,u)|≥|(u,c)∖B|. As ψ≥ψ(u) on (a,u) and ψ≤ψ(u) on (u,c),
ν(B∩(a,c))−ν((u,c))=ν(B∩(a,u))−ν((u,c)∖B)≥ψ(u)(|B∩(a,u)|−|(u,c)∖B|)≥0. For c=a both sides are 0.

*(iv) N(t)=ν((t,b)) has a concave n-th root on [a,b].* Write ℓ(t)=m+σ(b−t), m,σ≥0. If σ=0, N^{1/n}=(m^{n−1}(b−t))^{1/n} is concave. If σ>0, N(t)=(ℓ(t)^n−m^n)/(nσ); the function λ→(λ^n−m^n)^{1/n} is concave on [m,∞), because its derivative (1−(m/λ)^n)^{−(n−1)/n} is nonincreasing in λ>m; and ℓ is affine.

*(v) Conclusion.* Put X=ν(I)^{1/n}=N(a)^{1/n}, Y=N(c)^{1/n}, Z=ν(C)^{1/n}. Since C⊂[c,b), 0≤Z≤Y≤X. By (iv), N(u)^{1/n}≥(1−δ)X+δY. By (ii), (iii)
ν(B)≥N(u)−N(c)+δZ^n+(1−δ)Y^n=N(u)−δY^n+δZ^n≥((1−δ)X+δY)^n−δY^n+δZ^n.
The function y→((1−δ)X+δy)^n−δy^n is nondecreasing on [0,X]: its derivative is nδ[((1−δ)X+δy)^{n−1}−y^{n−1}]≥0. As Z≤Y≤X, the right side is at least ((1−δ)X+δZ)^n−δZ^n+δZ^n=((1−δ)X+δZ)^n. ∎

## 4. Approximation by open sets

**Lemma 3.** Let K⊂ℝⁿ be bounded, open and convex, A'⊂K open, 0<δ<δ'<1. Then there is an open set G with A'_δ⊂G⊂A'_{δ'} (all computed in K; A'_δ:=(A')_δ).

*Proof.* Let G be the interior of A'_{δ'}. Suppose x∈A'_δ∖G. Then there are x_j→x with x_j∉A'_{δ'}. Since A' is open, x_j∈A' for large j, so there are closed segments Δ_j=[u_j,v_j]⊂K, u_j≠v_j, x_j∈Δ_j, with |A'∩Δ_j|<(1−δ')|Δ_j|. Let B(x,2r₀)⊂A'. If |x_j−x|<r₀, then |Δ_j|≥r₀, since otherwise Δ_j⊂B(x,2r₀)⊂A' and |A'∩Δ_j|=|Δ_j|. Pass to a subsequence with u_j→u, v_j→v in the closure of K; then |u−v|≥r₀ and x∈[u,v]. As 1_{A'} is lower semicontinuous, Fatou's lemma gives
|A'∩[u,v]|/|u−v|=∫_0^1 1_{A'}((1−t)u+tv)dt≤liminf_j∫_0^1 1_{A'}((1−t)u_j+tv_j)dt≤1−δ'.
On the other hand x∈K is a point of [u,v], and u,v lie in the closure of K; hence the open segment (u,v) is contained in K. So there are closed segments Δ⊂K∩[u,v] containing x whose length is arbitrarily close to |u−v|. For these |A'∩Δ|≥(1−δ)|Δ| because x∈A'_δ. In the limit |A'∩[u,v]|≥(1−δ)|u−v|>(1−δ')|u−v|, a contradiction. ∎

## 5. The inequality for A_δ and the proof of Theorem 1

**Localization lemma** (L. Lovász, M. Simonovits, Random Structures Algorithms 4 (1993), 359–412, Lemma 2.5; quoted in the form of R. Kannan, L. Lovász, M. Simonovits, Discrete Comput. Geom. 13 (1995), 541–559, Lemma 2.1). *Let g and h be lower semicontinuous Lebesgue integrable functions on ℝⁿ with ∫g dx>0 and ∫h dx>0. Then there are two points a,b∈ℝⁿ and a linear (affine) function ℓ:[0,1]→ℝ₊ such that ∫_0^1ℓ(t)^{n−1}g((1−t)a+tb)dt>0 and ∫_0^1ℓ(t)^{n−1}h((1−t)a+tb)dt>0.*

**Proposition 4.** For all n≥1, bounded open convex K⊂ℝⁿ and Borel A⊂K with |A_δ|>0: |A|^{1/n}≥δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}.

*Proof.* n=1: Lemma 2 with ℓ≡1, B=A, C=A_δ. Let n≥2 and suppose that the inequality is false.

*Step 1 (constants and sets).* By continuity there are δ'∈(δ,1), α∈(0,|A_δ|/|K|) and β with
(5.1) |A|/|K|<β<1, β^{1/n}<δ'α^{1/n}+(1−δ').
(For δ'=δ, α=|A_δ|/|K| the right side is >(|A|/|K|)^{1/n} by assumption; move δ',α a little; the right side is ≤1, and β is chosen last.)
Choose an open set A' with A⊂A'⊂K and |A'|<β|K|. Let G be the open set of Lemma 3 for A', δ<δ'. By (M) A_δ⊂A'_δ⊂G⊂A'_{δ'}⊂A', so |G|>α|K|. Choose a compact G₁⊂G with |G₁|>α|K|, a continuous φ:ℝⁿ→[0,1] with φ=1 on G₁, φ=0 off G, and continuous functions 0≤f_1≤f_2≤… on ℝⁿ, f_k=0 off A', f_k→1_{A'} pointwise (f_k(x)=min(1,k·dist(x,ℝⁿ∖A'))). Let K̄ be the closure of K, so |K̄|=|K|. Put
g=φ−α1_{K̄}, h_k=β1_K−f_k.
K̄ is closed and K is open, so g and h_k are lower semicontinuous; they are integrable, ∫g≥|G₁|−α|K|>0 and ∫h_k≥β|K|−|A'|>0.

*Step 2 (needles).* Apply the localization lemma to g,h_k: there are a_k,b_k and affine ℓ_k≥0. Both functions vanish off K̄. The set {t∈[0,1]: (1−t)a_k+tb_k∈K̄} is an interval, of positive length because the first integral is positive. Replacing [a_k,b_k] by the corresponding part and reparametrising by [0,1] we may assume a_k,b_k∈K̄; multiplying ℓ_k by a constant (ℓ_k≢0) we may assume max ℓ_k=1. Put x_k(t)=(1−t)a_k+tb_k, w_k=∫_0^1ℓ_k^{n−1}dt∈[1/n,1]. Then
∫_0^1ℓ_k^{n−1}φ(x_k)dt>αw_k, ∫_0^1ℓ_k^{n−1}f_k(x_k)dt<β∫_0^1ℓ_k^{n−1}1_K(x_k)dt≤βw_k.

*Step 3 (limit).* Pass to a subsequence: a_k→a, b_k→b in K̄, ℓ_k→ℓ uniformly, ℓ≥0 affine, max ℓ=1, w_k→w=∫_0^1ℓ^{n−1}dt>0. Let x(t)=(1−t)a+tb. As φ is continuous, ∫ℓ^{n−1}φ(x)dt≥αw. For fixed m and k≥m, f_m≤f_k, so ∫ℓ_k^{n−1}f_m(x_k)dt<βw_k and ∫ℓ^{n−1}f_m(x)dt≤βw; let m→∞ (monotone convergence). Since φ≤1_G,
(5.2) ∫_0^1ℓ^{n−1}1_G(x(t))dt≥αw, ∫_0^1ℓ^{n−1}1_{A'}(x(t))dt≤βw.

*Step 4 (contradiction).* If a=b, the first relation gives a∈G⊂A', and the second one w≤βw, which is false as β<1, w>0. So a≠b. By (5.2) the segment [a,b]⊂K̄ contains a point of G⊂K; hence x(t)∈K for all t∈I:=(0,1). Let B={t∈I: x(t)∈A'}, C={t∈I: x(t)∈G}, dν=ℓ^{n−1}dt. Then C⊂B, both sets are open, and C≠∅ by (5.2). If a segment Δ⊂I contains a point t₀∈C, then x(Δ)⊂K is a segment containing x(t₀)∈G⊂A'_{δ'}, so |B∩Δ|≥(1−δ')|Δ|. Hence Lemma 2 applies with δ' in place of δ, and by (5.2)
(βw)^{1/n}≥ν(B)^{1/n}≥δ'ν(C)^{1/n}+(1−δ')ν(I)^{1/n}≥(δ'α^{1/n}+1−δ')w^{1/n}.
This contradicts (5.1). ∎

**Theorem 1 — PROVED (level 1).** Let ♭ be as in Theorem 1, K⊂ℝⁿ bounded, open and convex, A⊂K Borel, |A♭|>0. By Lemma 1, A♭⊂A_δ; so |A_δ|≥|A♭|>0, and Proposition 4 gives
|A|^{1/n}≥δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}≥δ|A♭|^{1/n}+(1−δ)|K|^{1/n}. ∎

## 6. Remarks, checks, and what was used

Proofs complete at 29 December 2026, 21:15 PT. Result: **Theorem 1 and the Corollary are true as stated and proved above at level 1.** No hints were requested, no step resisted.

**Remarks.**
1. *The abstract setting is not more general than the case A_δ.* By Lemma 1, every core operation that satisfies the hypotheses of Theorem 1 has A♭⊂A_δ, and by the Corollary with the remark in Section 1, (·)_δ itself satisfies them. So (·)_δ is the largest such operation, and Theorem 1 is equivalent to its case ♭=(·)_δ (Proposition 4). In particular Theorem 1 would follow in a few lines from the two results that may not be quoted here. This matters for the assessment of novelty.
2. *What was used of the axioms.* (M) and (E) only for n=1; (P) only for N=1 (affine maps ℝ→ℝⁿ: lines, restriction to subintervals, reflection); the one-dimensional hypothesis only for sets of the form (B∩(p,x))∪[x,x+T) in (p,x+T), T→∞. (E) is what turns the inequality with exponents δ, 1−δ into the linear estimate |B∩(p,x)|≥(1−δ)(x−p).
3. *Sharpness of Lemma 2.* Equality holds for ℓ decreasing with ℓ(b)=0, C=[c,b), B=(u,b), u=(1−δ)a+δc.

**Numerical check of Lemma 2 (not part of the proof).**
- With the exact core of B (finite unions of intervals, n=1,…,8, random δ and ℓ): 141 931 cases with non-empty core, smallest normalised gap −1.6·10^{−13}, i.e. no violation beyond rounding.
- A first, cruder test, in which the core was computed on a grid by testing only whole cells, showed apparent violations (−0.018). This was examined: the grid core is larger than the true core. For the same sets the exact core gives a positive gap, and the apparent violation shrinks with the mesh (−0.068, −0.046, −0.015, −0.008, −0.004 for mesh 1/30, 1/60, 1/120, 1/240, 1/480). So it is an artefact of the discretisation and not a counterexample.

**Literature used.** The localization lemma, KLS 1995, Lemma 2.1 (statement compared with the text of the paper; the paper attributes it to Lovász–Simonovits 1993 and corrects there the words "upper" and "lower" semicontinuous). The number "Lemma 2.5" in the 1993 paper is from memory. Otherwise only standard facts: analytic sets are universally measurable, Lebesgue's density theorem, Fatou's lemma, regularity of Lebesgue measure.

**Not examined:** novelty and credit beyond Remark 1, unbounded K in Theorem 1, and whether (E) can be weakened or dropped. No second reader has gone through this report.
