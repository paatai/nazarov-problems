Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): three corollaries of a two-weight testing theorem and two negative remarks

Version 2 (final), December 21, 2026, about 22:30 PT. Input: the statements file `blind_statements_A.md` only, plus the statement (not the proof, not the other sections) of Theorem 3.1 of arXiv:2612.32079v1. All proofs below are complete and my own; the literature on the claims was consulted only after they were written (Section 10).

## 0. Verdicts

| Claim | Verdict | What is conditional on (H) | Remark |
|---|---|---|---|
| Theorem A | VALID | only the upper bound for N | The lower bound 𝒜_2 ≤ C·N is unconditional, for arbitrary measures with common atoms (Lemma 1). |
| Theorem B | VALID | only the upper bound for N | The key estimate B_1 ≤ C(𝒯 + C_0𝒜_2) is unconditional and uses no lower bound on k or on its derivatives (Proposition 5). |
| Theorem C | VALID | only the upper bound for N | The absorption is done for each fixed τ; ‖T_τ‖ < ∞ follows a priori from A_2 < ∞ (Lemma 7). |
| Theorem D1 | VALID | nothing | Explicit example with N < ∞ and A = A* = A_2 = ∞. |
| Theorem D2 | VALID | nothing | Explicit example; A = A* = ∞ is visible directly. One kernel and one pair of measures serve all M and d (Section 7, last remark). |

No correction of the statements is needed. Remarks on the statements are in Section 9, the literature is in Section 10.

**Dependence on (H).** (H) enters only through inequality (2.4). If (H) is withdrawn, Lemma 1, Propositions 5 and 8, D1 and D2 remain, and the upper bounds in A, B, C are lost.

**Route.**

- *Uniformity in τ:* each of the two cut-offs satisfies the scale invariant derivative bounds by itself, so k_τ ∈ 𝒦(C·C_0) for all a < b, also for b < 4a. Hence (H) applies to every component of k_τ with one constant (Lemma 0).
- *𝒜_2 ≤ C N:* small separated balls; then a Whitney-type covering of {x ≠ y} in Q_0×Q_0, whose series converges; for the tail the test functions y ↦ k_i(c_Q,y), i = 1,…,m (Lemma 1).
- *B:* split the affine function at the dyadic distances from its zero. Blocks near the diagonal are handled by indicator tests, all other blocks by Hardy inequalities whose constants are exactly A and A*.
- *C:* polynomials → constants on small subcubes → indicators, halo estimate for doubling measures, and absorption for each fixed τ.
- *D1:* pairs of unit cubes at distance R_j in the direction θ_0, where |k| ≤ C R_j^{−n−1}; masses of size R_j^{n+1/2}.
- *D2:* blocks with the kernel λ^{−M}sin(λx_1)sin(λy_1); tests on polynomials see only the fraction λ^{−1/2} of the norm.

## 1. Check of the quotation (H)

I compared the quotation with the statement of Theorem 3.1 in the arXiv source of 2612.32079v1. The following agree with the source: the hypotheses on the kernel (real, measurable, supported on a ≤ |x−y| ≤ b; size; first differences in both variables; approximation with the bound C_0s^{n+1}R^{−2n−1} for R = dist(y,J) ≥ C_0s and q(x_0) = κ(x_0,y); the same for κ(y,x)), the definitions of T*, B_T, B_{T*}, the conclusion with C(n,C_0), and the independence of a, b (in the source: "of a, b, t and the choice of coordinate systems").

**Limitation.** In the source the approximating functions and the test functions are taken from a space denoted 𝒫(J), 𝒫(Q), and the constant is called 𝒜_2. Both symbols are defined outside the statement of the theorem. My instructions allow me to read the statement only. Hence I did **not** check that for "d = n, t ≡ 0" the space 𝒫(Q) is the space of all real polynomials of total degree ≤ n, nor that 𝒜_2 there is the quantity of Section 1 of the statements file. This should be checked by a reader who may open the other sections of the source. I use (H) exactly as quoted in the statements file.

## 2. Conventions and preliminary facts

C is a constant that depends only on the data listed in the claim; it may change from line to line. 0·∞ = 0, sup ∅ = 0. T^i_τ is the i-th component of T_τ, 1 ≤ i ≤ m. For fixed τ write

- N_τ = ‖T_τ‖_{L²(σ)→L²(w;R^m)}, so N = sup_τ N_τ;
- B_{d,τ}, B^t_{d,τ} for the suprema over (Q,p) in the definitions of B_d, B_d^t with this τ, so B_d = sup_τ B_{d,τ}, B_d^t = sup_τ B^t_{d,τ}.

Since 0 ≤ χ ≤ 1, |k_τ| ≤ |k|. For fixed x the function k_τ(x,·) is bounded by C_0a^{−n} and vanishes outside the ball B(x,b); so T_τf(x) converges absolutely for every x and every f ∈ L²(σ), and dominated convergence may be used freely for fixed τ.

**Transposition.** Let k^t(x,y) = k(y,x). Then k^t ∈ 𝒦(C_0), and k^t is non-degenerate with the same c_0 if k is. The cut-off is symmetric in (x,y), so T^t_τ is the operator built from k^t with the roles of σ and w interchanged. This interchange also interchanges A and A*, 𝒯 and 𝒯^t, B_d and B_d^t. Moreover

(2.1) ‖T_τ^t‖_{L²(w)→L²(σ;R^m)} ≤ √m N_τ.

Indeed, for bounded g, h with bounded supports Fubini gives ∫(T_τ^t)^i g · h dσ = ∫ g · T_τ^i h dw, so |∫(T_τ^t)^i g·h dσ| ≤ N_τ‖g‖_{L²(w)}‖h‖_{L²(σ)}. Hence ‖(T_τ^t)^i g‖_{L²(σ)} ≤ N_τ‖g‖_{L²(w)} for such g, and for all g ∈ L²(w) by truncation of g, pointwise convergence and Fatou. Sum the squares over i.

**Trivial lower bounds.** By the definition of the norm and (2.1),

(2.2) B_d ≤ N, B_d^t ≤ √m N, 𝒯 ≤ N, 𝒯^t ≤ √m N.

(If ‖p1_Q‖_{L²(σ)} = 0, then T_τ(p1_Q) = 0 everywhere, so the omitted pairs are harmless.)

**Lemma 0 (uniformity in τ).** Let k ∈ 𝒦(C_0). For all 0 < a < b < ∞, with no relation between a and b,

(2.3) |D_x^j k_τ(x,y)| + |D_y^j k_τ(x,y)| ≤ C(n,χ)C_0|x−y|^{−n−j}, x ≠ y, 0 ≤ j ≤ n+1,

and every component κ = (k_τ)_i satisfies the kernel hypotheses of (H) with a constant C_2 = C(n,χ)max(1,C_0) in the place of C_0.

*Proof.* The function z ↦ χ(|z|) is C^∞ on R^n, and its derivatives of order j ≥ 1 are bounded and supported in {1 ≤ |z| ≤ 2}. Rescaling, |D^j[χ(|z|/a)]| ≤ C a^{−j}1_{a≤|z|≤2a} ≤ C|z|^{−j}. The function z ↦ χ(1/|z|) (= 1 at z = 0) is equal to 1 for |z| ≤ 1/2 and to 0 for |z| ≥ 1, is C^∞, and its derivatives of order j ≥ 1 are bounded and supported in {1/2 ≤ |z| ≤ 1}; rescaling, |D^j[χ(b/|z|)]| ≤ C b^{−j}1_{b/2≤|z|≤b} ≤ C|z|^{−j}. Each factor satisfies the scale invariant bound by itself, so by Leibniz the product φ_τ(z) = χ(|z|/a)χ(b/|z|) satisfies |D^jφ_τ(z)| ≤ C|z|^{−j}, also when b < 4a and the two transition shells overlap. Leibniz once more for φ_τ(x−y)k(x,y) gives (2.3). The kernel k_τ vanishes for |x−y| ≤ a and for |x−y| ≥ b; it is therefore continuous on R^n×R^n, C^{n+1} in each variable, and supported in a ≤ |x−y| ≤ b.

Hypotheses of (H) for κ. Size: (2.3) with j = 0. First differences: if |x−x'| ≤ |x−y|/2, the segment [x,x'] has distance ≥ |x−y|/2 from y, and the mean value theorem with (2.3), j = 1, gives |κ(x,y)−κ(x',y)| ≤ C2^{n+1}C_0|x−x'||x−y|^{−n−1}. Approximation: let J be a cube of side s, x_0 ∈ J, R = dist(y,J) > 0, and let q be the Taylor polynomial of order n of κ(·,y) at x_0. It is real, of total degree ≤ n, and q(x_0) = κ(x_0,y). For x ∈ J the segment [x_0,x] lies in J, so it has distance ≥ R from y, and Taylor's formula with (2.3), j = n+1, gives |κ(x,y)−q(x)| ≤ C C_0(√n s)^{n+1}R^{−2n−1}. The second variable is identical, because (2.3) is symmetric. The hypotheses of (H) become weaker when the constant grows, so one constant C_2 ≥ 1 serves everywhere. ∎

**Consequence (U).** Assume (H). For all k ∈ 𝒦(C_0), all σ, w and every τ

(2.4) N_τ ≤ C_U(𝒜_2 + B_{n,τ} + B^t_{n,τ}), C_U = C_U(n,m,C_0,χ).

*Proof.* Assume the right side is finite. Apply (H) to κ = (k_τ)_i; this is allowed by Lemma 0, and positive locally finite Borel measures on R^n are Radon measures. Pointwise |T^i_τ(p1_Q)| ≤ |T_τ(p1_Q)| and |(T^t_τ)^i(p1_Q)| ≤ |T^t_τ(p1_Q)|, so B_T ≤ B_{n,τ} and B_{T*} ≤ B^t_{n,τ}. Hence ‖T^i_τ‖ ≤ C(n,C_2)(𝒜_2+B_{n,τ}+B^t_{n,τ}), and N_τ ≤ (Σ_i‖T_τ^i‖²)^{1/2} ≤ √m max_i‖T^i_τ‖. ∎

(U) needs neither non-degeneracy nor doubling. (H) is used below only through (U).

## 3. Necessity of 𝒜_2 for non-degenerate kernels; Theorem A

**Lemma 1 (unconditional).** Let k ∈ 𝒦(C_0) be non-degenerate with constant c_0, and let σ, w be arbitrary. Then for every cube Q_0

(3.1) (w×σ)({(x,y) ∈ Q_0×Q_0 : x ≠ y}) ≤ C N²|Q_0|²,

and A + A* ≤ C N², with C = C(n,m,C_0,c_0). In particular 𝒜_2 ≤ C N.

*Proof.* Let N < ∞.

*Step 0 (smoothness).* If x ≠ y and |x−x'|, |y−y'| ≤ |x−y|/4, then

(3.2) |k(x,y)−k(x',y')| ≤ 2^{n+1}C_0(|x−x'|+|y−y'|)|x−y|^{−n−1}.

(Move first x to x', then y to y'; on both segments the distance of the two arguments stays ≥ |x−y|/2.) Fix ε = min(1/4, 2^{−n−3}c_0/C_0). If |x−x'|, |y−y'| ≤ ε|x−y|, the right side of (3.2) is ≤ (c_0/2)|x−y|^{−n}.

*Step 1 (two small separated balls).* Let x_0 ≠ y_0, r = |x_0−y_0|, E = B(x_0,εr), F = B(y_0,εr) (closed balls). Then

(3.3) w(E)σ(F) ≤ 4c_0^{−2}N²r^{2n}.

Let v = k(x_0,y_0)/|k(x_0,y_0)|. For x ∈ E, y ∈ F Step 0 gives v·k(x,y) ≥ |k(x_0,y_0)| − (c_0/2)r^{−n} ≥ (c_0/2)r^{−n}. Also r/2 ≤ |x−y| ≤ 2r, so k_τ = k on E×F for τ = (r/4,4r). Hence |T_τ1_F(x)| ≥ v·T_τ1_F(x) ≥ (c_0/2)r^{−n}σ(F) on E, and (c_0/2)²r^{−2n}σ(F)²w(E) ≤ N²σ(F). This is (3.3).

*Step 2 (proof of (3.1)).* Let ℓ = ℓ(Q_0), L = √n ℓ = diam Q_0, and G_i = {(x,y) ∈ Q_0×Q_0 : 2^{−i−1}L < |x−y| ≤ 2^{−i}L}, i ≥ 0. These sets cover the off-diagonal part of Q_0×Q_0. Divide Q_0 into M_i^n closed cubes P of side ℓ/M_i, M_i = ⌈2^{i+1}/ε⌉ ≤ 2^{i+2}/ε; their diameter is L/M_i ≤ ε2^{−i−1}L. If (P×P')∩G_i contains a point (x_0,y_0), then with r = |x_0−y_0| > 2^{−i−1}L we have P ⊂ B(x_0,εr), P' ⊂ B(y_0,εr), so by (3.3) w(P)σ(P') ≤ 4c_0^{−2}N²(2^{−i}L)^{2n}. For a given P all such cubes P' lie in a ball of radius 2^{1−i}L, so by comparing volumes their number is ≤ C(n,ε); the number of all such pairs is ≤ C(n,ε)M_i^n ≤ C(n,ε)2^{in}. Therefore

(w×σ)(G_i) ≤ C 2^{in}·N²·2^{−2in}ℓ^{2n} = C 2^{−in}N²|Q_0|²,

and the sum over i ≥ 0 gives (3.1).

*Step 3 (far part).* Let K = max(4√n, 2^{n+1}√n C_0²/c_0²), let Q be a cube with centre c and side ℓ, R > Kℓ, F_R = {y : Kℓ ≤ |y−c| ≤ R}, S_R = ∫_{F_R}|y−c|^{−2n}dσ(y) < ∞. For x ∈ Q and y ∈ F_R we have |x−c| ≤ √nℓ/2 ≤ |y−c|/8, so by (3.2)

|k(x,y)−k(c,y)| ≤ 2^{n+1}C_0(√nℓ/2)|y−c|^{−n−1} ≤ 2^n√n C_0K^{−1}|y−c|^{−n},

k(x,y)·k(c,y) ≥ |k(c,y)|² − 2^n√n C_0²K^{−1}|y−c|^{−2n} ≥ (c_0²/2)|y−c|^{−2n}.

Test T_τ on the scalar functions f_i(y) = k_i(c,y)1_{F_R}(y), i = 1,…,m, with τ = (Kℓ/4,4R); then k_τ = k on Q×F_R, because Kℓ/2 ≤ |x−y| ≤ 2R there. For x ∈ Q

Σ_i T^i_τf_i(x) = ∫_{F_R}k(x,y)·k(c,y)dσ(y) ≥ (c_0²/2)S_R,

while ‖Σ_iT^i_τf_i‖_{L²(w)} ≤ NΣ_i‖f_i‖_{L²(σ)} ≤ √m N(∫_{F_R}|k(c,y)|²dσ)^{1/2} ≤ √m C_0N S_R^{1/2}. So w(Q)S_R ≤ 4mC_0²c_0^{−4}N²; let R → ∞.

*Step 4 (end).* Let Q be a cube with centre c and side ℓ, and Q_0 = 2KQ. If y ∉ Q, then either |y−c| ≥ Kℓ or y ∈ Q_0∖Q. The set Q×(Q_0∖Q) does not meet the diagonal. By Step 3 and (3.1)

w(Q)∫_{R^n∖Q}(ℓ+|y−c|)^{−2n}dσ(y) ≤ w(Q)∫_{|y−c|≥Kℓ}|y−c|^{−2n}dσ(y) + ℓ^{−2n}(w×σ)(Q×(Q_0∖Q)) ≤ C N²(1+(2K)^{2n}).

So A ≤ C N². Steps 0–4 use only the norm inequality for the operator with kernel k_τ. Applied to (k^t; w, σ) with the norm bound √mN from (2.1), they give A* ≤ C m N². ∎

*Comments.* (i) Only the size and the first derivatives of k are used. (ii) The direction of the vector k(x,y) may rotate with x−y (for example k(x,y) = e^{i log|x−y|}|x−y|^{−1}, m = 2, n = 1); this is why adjacent sets are treated by the Whitney-type covering of Step 2 and not by a sign argument. (iii) Common atoms cause no difficulty: only pairs x ≠ y occur in (3.1) and in A, A*. The series in Step 2 converges because the number of boxes of scale 2^{−i} near the diagonal is ≈ 2^{in}, while each box contributes 2^{−2in}.

**Proof of Theorem A.** Upper bound: (2.4), B_{n,τ} ≤ B_n, B^t_{n,τ} ≤ B_n^t, and the supremum over τ. Lower bound: Lemma 1 and (2.2).

Homogeneous kernels: let k(x,y) = Ω(z/|z|)|z|^{−n}, z = x−y, Ω ∈ C^{n+1}(S^{n−1};R^m). As a function of z it is C^{n+1} on R^n∖{0} and homogeneous of degree −n, so its derivatives of order j ≤ n+1 are continuous and homogeneous of degree −n−j; hence k ∈ 𝒦(C_0) with C_0 = C(Ω). If Ω has no zeros, |Ω| ≥ c_0 > 0 by compactness. For n = 1 the sphere has two points and there is nothing to differentiate. The kernel −1/(π(x−y)²) on R² = C, written as an R²-valued kernel, has modulus 1/(π|x−y|²), is C^∞ off the diagonal and homogeneous of degree −2; here n = m = 2 and the tests are on p1_Q with deg p ≤ 2. **Theorem A is proved (conditional on (H)).** ∎

## 4. Theorem B

In this section n = 1.

**Lemma 2 (Hardy inequality for arbitrary measures).** Let S be a locally finite and V a σ-finite positive Borel measure on [0,∞), and B² = sup_{ρ≥0}S([0,ρ])V([ρ,∞)). Then for all Borel f, g ≥ 0

(i) ∫(∫_{[0,u]}f dS)²dV(u) ≤ 4B²∫f²dS, (ii) ∫(∫_{[v,∞)}g dV)²dS(v) ≤ 4B²∫g²dV.

*Proof.* Let B < ∞, Φ(u) = S([0,u]), Ψ(u) = V([u,∞)). For t > 0 the set {v ∈ [0,u] : Φ(v) ≤ t} is empty or an interval with left end point 0; it has S-measure ≤ t (if it contains its right end point v_t, the measure is Φ(v_t) ≤ t, otherwise it is lim_{v↑v_t}Φ(v) ≤ t), and also ≤ Φ(u). By the layer cake formula

∫_{[0,u]}Φ^{−1/2}dS = ∫_0^∞S({v ≤ u : Φ(v) < s^{−2}})ds ≤ ∫_0^∞min(s^{−2},Φ(u))ds = 2Φ(u)^{1/2}.

In the same way ∫_{[v,∞)}Ψ^{−1/2}dV ≤ 2Ψ(v)^{1/2} whenever Ψ(v) < ∞. (S{Φ=0} = 0 and V{Ψ=0} = 0, so the integrands are finite almost everywhere.) By Cauchy–Schwarz (∫_{[0,u]}f dS)² ≤ 2Φ(u)^{1/2}∫_{[0,u]}f²Φ^{1/2}dS. Integrate against V and use Tonelli:

∫(∫_{[0,u]}f dS)²dV(u) ≤ 2∫f(v)²Φ(v)^{1/2}(∫_{[v,∞)}Φ^{1/2}dV)dS(v).

If Φ(v) > 0, then for u ≥ v we have 0 < Φ(u) and Ψ(u) ≤ B²/Φ(u) < ∞, so Φ(u)^{1/2} ≤ BΨ(u)^{−1/2} for V-almost all u ≥ v, and the inner integral is ≤ 2BΨ(v)^{1/2} ≤ 2B²Φ(v)^{−1/2}. This proves (i). (ii) is dual to (i): for f ≥ 0, ∫f(v)∫_{[v,∞)}g dV dS(v) = ∫g(u)∫_{[0,u]}f dS dV(u) ≤ ‖g‖_{L²(V)}2B‖f‖_{L²(S)}. ∎

**Lemma 3 (separated pairs).** Let c ∈ R and f ≥ 0 a Borel function.

(a) Let X ⊂ [c,∞) and Y ⊂ (−∞,c] be Borel sets with c ∉ X∩Y. Then ∫_X(∫_Y f(y)|x−y|^{−1}dσ(y))²dw(x) ≤ 50(A+A*)∫_Yf²dσ.

(b) For x > c let Z(x) = {y > c : y−c ≤ (x−c)/2 or y−c ≥ 2(x−c)}. Then ∫_{(c,∞)}(∫_{Z(x)}f(y)|x−y|^{−1}dσ(y))²dw(x) ≤ 50(A+A*)∫_{(c,∞)}f²dσ.

The mirror images under x ↦ 2c−x also hold, because A and A* are invariant under reflections.

*Proof.* (a) Put u = x−c ≥ 0 and v = c−y ≥ 0. On X×Y we have u+v > 0 and |x−y|^{−1} = (u+v)^{−1} ≤ u^{−1}1_{v≤u, u>0} + v^{−1}1_{v≥u, v>0}.

First term: Lemma 2(i) with S = image of 1_Yσ under y ↦ v and V = image of 1_{X∖{c}}u^{−2}w under x ↦ u. Here B² = sup_{ρ≥0}σ(Y∩[c−ρ,c])∫_{X∩[c+ρ,∞), x≠c}(x−c)^{−2}dw(x). For ρ > 0 take Q = [c−ρ,c]: each x ≥ c+ρ is outside Q and ℓ(Q)+|x−c_Q| = (x−c)+3ρ/2 ≤ (5/2)(x−c); so the product is ≤ (25/4)A*. For ρ = 0 the product is the limit for ρ ↓ 0 of σ(Y∩{c})∫_{X∩[c+ρ,∞)}(x−c)^{−2}dw, so it is also ≤ (25/4)A*. Hence the first term contributes at most 25A*∫_Yf²dσ.

Second term: Lemma 2(ii) with S = image of 1_Xw under x ↦ u, V = image of 1_{Y∖{c}}v^{−2}σ under y ↦ v, and g = vf; note ∫_{[u,∞)}g dV = ∫_{Y, v≥u, v>0}f v^{−1}dσ and ∫g²dV ≤ ∫_Yf²dσ. Here B² = sup_{ρ≥0}w(X∩[c,c+ρ])∫_{Y∩(−∞,c−ρ], y≠c}(y−c)^{−2}dσ(y) ≤ (25/4)A by the same computation with Q = [c,c+ρ] (and the limit ρ ↓ 0). The contribution is at most 25A∫_Yf²dσ. Use (s+t)² ≤ 2s²+2t².

(b) Put u = x−c > 0, v = y−c > 0. If v ≤ u/2, then |x−y|^{−1} ≤ 2/u; if v ≥ 2u, then |x−y|^{−1} ≤ 2/v. For the first part use Lemma 2(i) with S = image of 1_{(c,∞)}σ under y ↦ v and V = image of 1_{(c,∞)}u^{−2}w under x ↦ u/2; for ρ > 0 and Q = [c,c+ρ] each x ≥ c+2ρ is outside Q and ℓ(Q)+|x−c_Q| = (x−c)+ρ/2 ≤ (5/4)(x−c), so B² = sup_ρσ((c,c+ρ])∫_{x≥c+2ρ}(x−c)^{−2}dw ≤ (25/16)A* (for ρ = 0 the first factor is 0). For the second part use Lemma 2(ii) with S = image of 1_{(c,∞)}w under x ↦ 2u, V = image of 1_{(c,∞)}v^{−2}σ under y ↦ v, g = vf; with Q = [c,c+ρ/2] one finds B² = sup_ρw((c,c+ρ/2])∫_{y≥c+ρ}(y−c)^{−2}dσ ≤ (25/16)A. The two contributions are at most 4·4·(25/16)A* = 25A* and 25A times ∫f²dσ. ∎

**Lemma 4 (global tests from local tests).** Let k ∈ 𝒦(C_0), n = 1. For every τ and every bounded interval J (open, closed, half-open, or a single point)

(4.1) ‖T_τ1_J‖_{L²(w)} ≤ G σ(J)^{1/2}, G := 𝒯 + 10C_0𝒜_2.

*Proof.* Inside J: ‖1_JT_τ1_J‖_{L²(w)} ≤ 𝒯σ(J)^{1/2}. For compact J of positive length this is the definition of 𝒯. If J is a single point, then T_τ1_J = 0 on J because k_τ(x,x) = 0. For the other intervals take compact intervals J_i ↑ J of positive length; then 1_{J_i}T_τ1_{J_i} → 1_JT_τ1_J pointwise and Fatou's lemma applies.

Outside J: let c = sup J, X = {x ∉ J : x ≥ c}, Y = J. Then c ∉ X∩Y, and |k_τ(x,y)| ≤ C_0|x−y|^{−1}, so Lemma 3(a) gives ∫_X|T_τ1_J|²dw ≤ 50C_0²(A+A*)σ(J). The part to the left of J is the mirror image. Together ‖1_{R∖J}T_τ1_J‖_{L²(w)} ≤ 10C_0(A+A*)^{1/2}σ(J)^{1/2}. ∎

**Proposition 5 (affine tests, unconditional).** Let n = 1, k ∈ 𝒦(C_0). For all σ, w, every τ, every compact interval I and every affine function p

‖T_τ(p1_I)‖_{L²(w)} ≤ C(𝒯 + C_0𝒜_2)‖p1_I‖_{L²(σ)}, C absolute.

So B_1 ≤ C(𝒯+C_0𝒜_2), and by transposition B_1^t ≤ C(𝒯^t+C_0𝒜_2).

*Proof.* If p is constant, this is Lemma 4. Otherwise we may assume p(y) = y−c with c ∈ R (c may lie inside or outside I). For j ∈ Z let J_j = (c+2^{−j−1}, c+2^{−j}], J'_j its mirror image with respect to c, I_j = I∩J_j, I'_j = I∩J'_j; these are intervals or empty. Since p(c) = 0 and k_τ(x,·)p1_I is σ-integrable for each x,

(4.2) T_τ(p1_I)(x) = Σ_jT_τ(p1_{I_j})(x) + Σ_jT_τ(p1_{I'_j})(x), absolutely convergent for each x.

*One block.* On J_j we have p(y) = 2^{−j−1} + ∫_{2^{−j−1}}^{2^{−j}}1_{y>c+t}dt. So T_τ(p1_{I_j}) = 2^{−j−1}T_τ1_{I_j} + ∫_{2^{−j−1}}^{2^{−j}}T_τ1_{I_j∩(c+t,∞)}dt, and I_j∩(c+t,∞) is an interval or empty. By Minkowski's inequality and (4.1)

(4.3) ‖T_τ(p1_{I_j})‖_{L²(w)} ≤ 2^{−j−1}Gσ(I_j)^{1/2} + 2^{−j−1}Gσ(I_j)^{1/2} = 2^{−j}Gσ(I_j)^{1/2} ≤ 2G‖p1_{I_j}‖_{L²(σ)},

because p > 2^{−j−1} on J_j.

*Points x > c.* Let x ∈ J_k. If y ∈ J_j with |j−k| ≥ 2, then y ∈ Z(x): for j ≥ k+2, y−c ≤ 2^{−k−2} < (x−c)/2; for j ≤ k−2, y−c > 2^{−j−1} ≥ 2^{1−k} ≥ 2(x−c). Hence

|T_τ(p1_I)(x)| ≤ Σ_{|j−k|≤1}|T_τ(p1_{I_j})(x)| + C_0∫_{Z(x)}|p|1_I|x−y|^{−1}dσ(y) + C_0∫_{y<c}|p|1_I|x−y|^{−1}dσ(y).

The second and the third term have L²(w|_{(c,∞)})-norms ≤ √50 C_0𝒜_2‖p1_I‖_{L²(σ)} by Lemma 3(b) and Lemma 3(a) (X = (c,∞), Y = (−∞,c)). For the first term, since the sets J_k are disjoint, by (4.3)

Σ_k∫_{J_k}(Σ_{|j−k|≤1}|T_τ(p1_{I_j})|)²dw ≤ 3Σ_jΣ_{k:|k−j|≤1}∫_{J_k}|T_τ(p1_{I_j})|²dw ≤ 3Σ_j‖T_τ(p1_{I_j})‖²_{L²(w)} ≤ 12G²‖p1_I‖²_{L²(σ)}.

*Points x < c:* mirror image. *The point x = c* (it may be an atom of w): |T_τ(p1_I)(c)| ≤ C_0∫_{y≠c}|p|1_I|c−y|^{−1}dσ(y), and Lemma 3(a) with X = {c}, Y = (−∞,c), and its mirror image give w({c})|T_τ(p1_I)(c)|² ≤ 200C_0²(A+A*)‖p1_I‖²_{L²(σ)}. Add the three parts. The transposed statement follows by applying the result to k^t with σ, w interchanged. ∎

*Why the dyadic decomposition is needed.* The normalization is ‖p1_I‖_{L²(σ)}, not sup_I|p|·σ(I)^{1/2}. If σ is concentrated near the zero of p, the first quantity is much smaller. The direct layer-cake formula for the whole of p1_I gives only the bound ∫_0^∞σ({y ∈ I : |p(y)| > t})^{1/2}dt, which is not controlled by ‖p1_I‖_{L²(σ)}: if ∫p²dσ is the same on M consecutive blocks, the first number is ≈ M and the second ≈ M^{1/2}. Within one block p is comparable to a constant and nothing is lost; the interaction of different blocks is exactly a Hardy inequality, and its constants are the one-tailed constants A and A*.

**Proof of Theorem B.** For n = 1, (2.4) and Proposition 5 give, for every τ, N_τ ≤ C_U(𝒜_2+B_1+B_1^t) ≤ C(𝒜_2+𝒯+𝒯^t) with C = C(m,C_0,χ). (This direction holds for every k ∈ 𝒦(C_0), degenerate or not.) The converse is Lemma 1 and (2.2); this is the only place where |k(x,y)| ≥ c_0|x−y|^{−1} is used. No lower bound for a derivative of k occurs. **Theorem B is proved (conditional on (H)).** ∎

## 5. Theorem C

**Lemma 6 (doubling measures).** Let σ, w be doubling with constant C_d. There are θ ∈ (0,1] and C, depending only on n and C_d, such that for every cube Q

(a) σ(Q) ≤ (1+C_d^{−2})^{−j}σ(4^jQ), j ≥ 0;
(b) σ(Q∖(1−δ)Q) ≤ 2nδ^θσ(Q), 0 < δ < 1; in particular σ(∂Q) = 0;
(c) sup_Q|p|² ≤ C σ(Q)^{−1}∫_Qp²dσ for every real polynomial p of degree ≤ n;
(d) 𝒜_2 ≤ C A_2^{1/2}.

The same holds for w in (a)–(c).

*Proof.* Note 0 < σ(Q) < ∞ for all Q, since σ ≠ 0. (a) Q* = Q+(3/2)ℓ(Q)e_1 is disjoint from Q, Q* ⊂ 4Q and Q ⊂ 4Q*. So σ(Q*) ≥ C_d^{−2}σ(Q), σ(4Q) ≥ σ(Q)+σ(Q*) ≥ (1+C_d^{−2})σ(Q). Iterate.

(b) Let Q = [0,1]^n (rescaling) and S_t = {x ∈ Q : x_1 ≥ 1−t}. The strip S_{2^{−i}} is the union of the 2^{i(n−1)} closed dyadic cubes P of side 2^{−i} that touch the face x_1 = 1. Let P' be the closed cube of side 2^{−i−2} whose centre has first coordinate 1−(3/4)2^{−i} and the other coordinates of the centre of P. Then P ⊂ 8P', so σ(P') ≥ C_d^{−3}σ(P); the cubes P' are disjoint and lie in S_{2^{−i}}∖S_{2^{−i−1}}. Summing over P, σ(S_{2^{−i}}∖S_{2^{−i−1}}) ≥ C_d^{−3}σ(S_{2^{−i}}), so σ(S_{2^{−i}}) ≤ (1−C_d^{−3})^iσ(Q) ≤ 2^{−θi}σ(Q) with θ = min(1,−log_2(1−C_d^{−3})). If 2^{−i−1} < δ/2 ≤ 2^{−i}, then i ≥ 1, 2^{−i} < δ, and σ(S_{δ/2}) ≤ 2^{−θi}σ(Q) ≤ δ^θσ(Q). The set Q∖(1−δ)Q is covered by 2n such strips, one for each face.

(c) Let M_p = sup_Q|p| = |p(x_0)|, x_0 ∈ Q, ℓ = ℓ(Q). By Markov's inequality in each coordinate direction |∂_ip| ≤ 2n²ℓ^{−1}M_p on Q, so |p| ≥ M_p/2 on a cube P ⊂ Q of side ℓ/(4n³) that contains x_0. Since Q ⊂ 2^{j_0}P for 2^{j_0} ≥ 8n³, σ(P) ≥ C_d^{−j_0}σ(Q) and ∫_Qp²dσ ≥ (M_p²/4)C_d^{−j_0}σ(Q).

(d) If y ∈ 4^{j+1}Q∖4^jQ, then |y−c_Q| ≥ 4^jℓ(Q)/2. By (a) for w,
w(Q)∫_{R^n∖Q}(ℓ(Q)+|y−c_Q|)^{−2n}dσ ≤ Σ_{j≥0}8^{2n}(4^{j+1}ℓ(Q))^{−2n}(1+C_d^{−2})^{−j−1}w(4^{j+1}Q)σ(4^{j+1}Q) ≤ 8^{2n}C_d²A_2. The same for A*. ∎

**Lemma 7 (a priori finiteness).** If k ∈ 𝒦(C_0) and A_2 < ∞, then N_τ ≤ C(n)C_0(b/a)^nA_2^{1/2} < ∞ for every τ = (a,b). (Any measures.)

*Proof.* Let P_i be the half-open cubes of a grid of side b, and let P_i^+ be the union of P_i and its 3^n−1 neighbours in the grid. Each point lies in 3^n of the sets P_i^+. If x ∈ P_i and k_τ(x,y) ≠ 0, then |x−y| < b, so y ∈ P_i^+. Hence for x ∈ P_i, |T_τf(x)| ≤ C_0a^{−n}∫_{P_i^+}|f|dσ ≤ C_0a^{−n}σ(P_i^+)^{1/2}‖f1_{P_i^+}‖_{L²(σ)}, and ‖T_τf‖²_{L²(w)} ≤ C_0²a^{−2n}Σ_iw(P_i)σ(P_i^+)‖f1_{P_i^+}‖² ≤ C_0²a^{−2n}(3b)^{2n}A_2·3^n‖f‖²_{L²(σ)}. ∎

**Proposition 8 (unconditional).** Let σ, w be doubling with constant C_d, k ∈ 𝒦(C_0), A_2 < ∞. For every η ∈ (0,1) there is C_η = C(η,n,m,C_0,C_d) such that for every τ

B_{n,τ} ≤ C_η(𝒯+A_2^{1/2}) + ηN_τ, B^t_{n,τ} ≤ C_η(𝒯^t+A_2^{1/2}) + ηN_τ.

*Proof.* *Global indicator tests.* Let Q be a cube with centre c and side ℓ, 0 < δ < 1, Q_δ = (1−δ)Q. Split T_τ1_Q as

1_QT_τ1_Q + 1_{R^n∖3Q}T_τ1_Q + 1_{3Q∖Q}T_τ1_{Q_δ} + 1_{3Q∖Q}T_τ1_{Q∖Q_δ}.

The first part has norm ≤ 𝒯σ(Q)^{1/2}. For x ∉ 3Q, y ∈ Q we have |x−y| ≥ c(n)(ℓ+|x−c|), so the second part has norm ≤ C C_0σ(Q)(∫_{R^n∖Q}(ℓ+|x−c|)^{−2n}dw)^{1/2} ≤ C C_0(A*)^{1/2}σ(Q)^{1/2} ≤ C A_2^{1/2}σ(Q)^{1/2} by Lemma 6(d). In the third part |x−y| ≥ δℓ/2, so its norm is ≤ C_0(2/(δℓ))^nσ(Q)w(3Q)^{1/2} ≤ C_0(6/δ)^nA_2^{1/2}σ(Q)^{1/2}. The fourth part has norm ≤ N_τσ(Q∖Q_δ)^{1/2} ≤ C δ^{θ/2}N_τσ(Q)^{1/2}. So

(5.1) G_τ := sup_Q‖T_τ1_Q‖_{L²(w)}σ(Q)^{−1/2} ≤ 𝒯 + C_δA_2^{1/2} + Cδ^{θ/2}N_τ.

*Polynomials.* Let p have degree ≤ n, M_p = sup_Q|p|, s ∈ N. Divide Q into 2^{sn} closed cubes Q' of side 2^{−s}ℓ with centres c'. The common boundaries are σ-null by Lemma 6(b), so p1_Q = Σ_{Q'}p(c')1_{Q'} + E σ-a.e., and by Markov's inequality |E| ≤ C(n)2^{−s}M_p1_Q. By Lemma 6(c), M_pσ(Q)^{1/2} ≤ C‖p1_Q‖_{L²(σ)}. Hence

‖T_τ(p1_Q)‖_{L²(w)} ≤ M_pG_τΣ_{Q'}σ(Q')^{1/2} + N_τ‖E‖_{L²(σ)} ≤ (C2^{sn/2}G_τ + C2^{−s}N_τ)‖p1_Q‖_{L²(σ)}.

With (5.1), B_{n,τ} ≤ C2^{sn/2}(𝒯+C_δA_2^{1/2}+Cδ^{θ/2}N_τ) + C2^{−s}N_τ. First choose s, then δ, such that the coefficient of N_τ is ≤ η. All constants are independent of τ. The transposed statement is the same with σ, w interchanged; there N_τ is replaced by ‖T_τ^t‖ ≤ √mN_τ, see (2.1). ∎

**Proof of Theorem C.** *Upper bound.* Let A_2 < ∞ (otherwise there is nothing to prove). For each τ, (2.4), Lemma 6(d) and Proposition 8 give

N_τ ≤ C_U(C A_2^{1/2} + C_η(𝒯+𝒯^t+2A_2^{1/2}) + 2ηN_τ).

Take η = 1/(4C_U) (we may assume C_U ≥ 1). By Lemma 7, N_τ is a finite number, so the last term, which is ≤ N_τ/2, can be subtracted: N_τ ≤ C(A_2^{1/2}+𝒯+𝒯^t) with C independent of τ. Take the supremum over τ. The absorption is made for each τ separately; sup_τN_τ < ∞ is not assumed. No lower bound for k is used.

*Lower bound for Stein elliptic k.* Let |k(x,x+re)| ≥ c_0r^{−n} for all x and r > 0. Let Q be a cube with centre c and side ℓ, K = max(4√n, 2^{n+2}√nC_0/c_0), Q' = Q+Kℓe, c' = c+Kℓe. For x ∈ Q, y ∈ Q', (3.2) gives |k(x,y)−k(c,c')| ≤ 2^{n+1}C_0√nℓ(Kℓ)^{−n−1} ≤ (c_0/2)(Kℓ)^{−n}. Since |k(c,c')| ≥ c_0(Kℓ)^{−n}, we have v·k(x,y) ≥ (c_0/2)(Kℓ)^{−n} on Q×Q' with the fixed unit vector v = k(c,c')/|k(c,c')|, and Kℓ/2 ≤ |x−y| ≤ 2Kℓ there. As in Step 1 of Lemma 1 (test with 1_{Q'}, τ = (Kℓ/4,4Kℓ)), w(Q)σ(Q') ≤ 4c_0^{−2}N²(Kℓ)^{2n}. As Q ⊂ 4KQ', doubling gives σ(Q) ≤ C(K,C_d)σ(Q'). So σ(Q)w(Q) ≤ C N²|Q|², that is A_2^{1/2} ≤ C N. With (2.2) this proves the equivalence. **Theorem C is proved (conditional on (H)).** ∎

*Where doubling is used:* in the halo estimate Lemma 6(b), in the comparison of M_pσ(Q)^{1/2} with ‖p1_Q‖_{L²(σ)} (Lemma 6(c)), in A* + A ≤ C A_2, and in the last step of the lower bound.

## 6. Theorem D1

Let n ≥ 2, Ω: S^{n−1} → R^m Lipschitz with constant Λ, Ω(θ_0) = 0, k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n}. Put

R_j = 4n·4^j, u_j = R_j^{n+1/2}, D_j = (4^ju_j)^{1/n}, j = 1,2,…,

Q_j = z_j+[0,1]^n, Q'_j = z_j−R_jθ_0+[0,1]^n,

where z_j = Z_je_1 and the numbers Z_j are chosen one after the other so large that the balls B(z_j,2R_j) (which contain Q_j and Q'_j) satisfy dist(B(z_j,2R_j),B(z_i,2R_i)) ≥ D_j for i < j. Let

w = Σ_ju_j1_{Q_j}dx, σ = Σ_ju_j1_{Q'_j}dx.

Since D_j → ∞, only finitely many of the cubes meet a given bounded set, so the densities are bounded on bounded sets.

*Upper bound for N.* If |k| ≤ κ on Q_j×Q'_i, then by Cauchy–Schwarz, uniformly in τ (|k_τ| ≤ |k|),

‖1_{Q_j}T_τ(f1_{Q'_i})‖_{L²(w)} ≤ κ(w(Q_j)σ(Q'_i))^{1/2}‖f‖_{L²(σ)} = κ(u_ju_i)^{1/2}‖f‖_{L²(σ)}.

Let i = j. For x ∈ Q_j, y ∈ Q'_j we have x−y = R_jθ_0+h with |h| ≤ √n ≤ R_j/2, so |x−y| ≥ R_j/2 and |(x−y)/|x−y|−θ_0| ≤ 2|h|/R_j ≤ 2√n/R_j. Hence |k(x,y)| ≤ 2√nΛR_j^{−1}(R_j/2)^{−n}, and the norm of the block is ≤ 2^{n+1}√nΛR_j^{−n−1}u_j = 2^{n+1}√nΛR_j^{−1/2}. Let i ≠ j and M = max(i,j). Then |k| ≤ ‖Ω‖_∞D_M^{−n} = ‖Ω‖_∞4^{−M}u_M^{−1} on Q_j×Q'_i, and the norm of the block is ≤ ‖Ω‖_∞4^{−M}. Summing over all blocks,

N ≤ 2^{n+1}√nΛΣ_jR_j^{−1/2} + ‖Ω‖_∞Σ_M2M·4^{−M} < ∞.

*Muckenhoupt constants.* Q_j∩Q'_j = ∅, and for y ∈ Q'_j, 1+|y−c_{Q_j}| ≤ 1+R_j+√n ≤ 3R_j. So A ≥ w(Q_j)∫_{Q'_j}(1+|y−c_{Q_j}|)^{−2n}dσ ≥ u_j²(3R_j)^{−2n} = 3^{−2n}R_j → ∞; in the same way A* = ∞. A cube of side R_j+1 ≤ 2R_j contains Q_j∪Q'_j, so A_2 ≥ u_j²(2R_j)^{−2n} = 2^{−2n}R_j → ∞.

*Special cases.* For the Riesz kernel (x_j−y_j)|x−y|^{−n−1}, Ω(θ) = θ_j vanishes at every θ_0 ⊥ e_j, and such a θ_0 exists since n ≥ 2. A scalar Lipschitz Ω with mean 0 is continuous on the connected set S^{n−1} (n ≥ 2), so it has a zero. **Theorem D1 is proved.** ∎

## 7. Theorem D2

Let h = 1/(4√n), and fix a real ψ ∈ C_c^∞((−h,h)^n), 0 ≤ ψ ≤ 1, ψ ≢ 0. Put

λ_j = 2^j, z_j = 100j e_1, E_j = z_j+[−h,h]^n, F_j = z_j+2e_1+[−h,h]^n, j = 1,2,…,

k(x,y) = Σ_jλ_j^{−M}sin(λ_jx_1)ψ(x−z_j) · sin(λ_jy_1)ψ(y−z_j−2e_1),

w = Σ_ju_j1_{E_j}dx, σ = Σ_ju_j1_{F_j}dx, u_j = λ_j^{M+1/2}.

*The kernel.* The j-th summand is supported in E_j×F_j, and these sets are far apart, so k is real and C^∞. For x ∈ E_j, y ∈ F_j we have |x−y+2e_1| ≤ 2h√n = 1/2, so 3/2 ≤ |x−y| ≤ 5/2 on the support. For |α|+|β| ≤ M, |∂_x^α∂_y^βk| ≤ C(M,ψ)λ_j^{−M}λ_j^{|α|+|β|} ≤ C. As |k| ≤ 1 and k(x,y) = 0 for |x−y| > 4, Schur's test shows that f ↦ ∫k(x,y)f(y)dy is bounded on L²(dx). The densities of σ, w are bounded on bounded sets.

*N = ∞.* For τ = (1/4,8), k_τ = k, because χ(4|x−y|) = 1 and χ(8/|x−y|) = 1 for 1/2 ≤ |x−y| ≤ 4. Let f_j(y) = sin(λ_jy_1)ψ(y−z_j−2e_1), β_j = ∫f_j²dy, α_j = ∫sin²(λ_jx_1)ψ(x−z_j)²dx. By the Riemann–Lebesgue lemma α_j, β_j → γ := ½∫ψ² > 0. On E_j, T_τf_j(x) = λ_j^{−M}sin(λ_jx_1)ψ(x−z_j)u_jβ_j. So

‖T_τf_j‖_{L²(w)}/‖f_j‖_{L²(σ)} = λ_j^{−M}u_jβ_j(u_jα_j)^{1/2}/(u_jβ_j)^{1/2} = λ_j^{−M}u_j(α_jβ_j)^{1/2} = λ_j^{1/2}(α_jβ_j)^{1/2} → ∞.

*Polynomial tests, all truncations.* Let τ = (a,b) be arbitrary, x ∈ E_j, Q a cube, p a real polynomial of degree ≤ d, and let R = Q∩F_j have non-empty interior (otherwise F_j does not contribute). R is a box with sides r_1,…,r_n ≤ 2h ≤ 1/2. Only y ∈ F_j contribute to T_τ(p1_Q)(x), and

T_τ(p1_Q)(x) = λ_j^{−M}sin(λ_jx_1)ψ(x−z_j)u_j·I, I = ∫_Rsin(λ_jy_1)Φ(y)p(y)dy, Φ(y) = ψ(y−z_j−2e_1)χ(|x−y|/a)χ(b/|x−y|).

Here |Φ| ≤ 1. On F_j we have |x−y| ≥ 3/2, and |∂_{y_1}χ(|x−y|/a)| ≤ ‖χ'‖_∞a^{−1}1_{a≤|x−y|≤2a} ≤ 2‖χ'‖_∞/|x−y|, |∂_{y_1}χ(b/|x−y|)| ≤ ‖χ'‖_∞b|x−y|^{−2}1_{b/2≤|x−y|≤b} ≤ 2‖χ'‖_∞/|x−y|. So |∂_{y_1}Φ| ≤ C(ψ,χ), uniformly in a, b, x, j. Therefore a truncation that cuts through the support of k is harmless. By Markov's inequality on segments of length r_1, |∂_1p| ≤ 2d²r_1^{−1}sup_R|p| on R. Integration by parts in y_1 gives

|I| ≤ λ_j^{−1}(2|R|r_1^{−1}sup_R|p| + |R|sup_R|∂_1(Φp)|) ≤ C(d,ψ,χ)(λ_jr_1)^{−1}|R|sup_R|p|,

and trivially |I| ≤ |R|sup_R|p|. A diagonal affine map takes R to [0,1]^n and preserves the degree, so sup_R|p| ≤ C(n,d)|R|^{−1/2}(∫_Rp²dy)^{1/2}. With |R| ≤ r_1 and min(1,1/s) ≤ s^{−1/2},

|I| ≤ C min(1,(λ_jr_1)^{−1})r_1^{1/2}(∫_Rp²dy)^{1/2} ≤ Cλ_j^{−1/2}(∫_{Q∩F_j}p²dy)^{1/2} = Cλ_j^{−1/2}u_j^{−1/2}(∫_{Q∩F_j}p²dσ)^{1/2}.

(For short sides, r_1 ≤ 1/λ_j, the gain comes from the small volume of R, for long sides from the oscillation.) Hence |T_τ(p1_Q)| ≤ Cλ_j^{−M−1/2}u_j^{1/2}‖p1_{Q∩F_j}‖_{L²(σ)} on E_j. The sets E_j are disjoint, w(E_j) ≤ u_j, and w lives on their union:

‖T_τ(p1_Q)‖²_{L²(w)} ≤ C²Σ_jλ_j^{−2M−1}u_j²‖p1_{Q∩F_j}‖²_{L²(σ)} = C²Σ_j‖p1_{Q∩F_j}‖²_{L²(σ)} ≤ C²‖p1_Q‖²_{L²(σ)}.

So B_d ≤ C(n,d,ψ,χ). The construction is symmetric in x and y (E_j and F_j change roles), so B_d^t ≤ C too. As 1 is a polynomial of degree 0, 𝒯 ≤ B_d and 𝒯^t ≤ B_d^t. **Theorem D2 is proved.** ∎

*The parenthetical remark in the statement.* If M ≥ n+1, then |D_x^jk|+|D_y^jk| ≤ C ≤ C4^{2n+1}|x−y|^{−n−j} for 0 ≤ j ≤ n+1, so k ∈ 𝒦(C_0) for some C_0; if also d ≥ n and (H) is true, then (2.4) shows that 𝒜_2 < ∞ would imply N < ∞. So 𝒜_2 = ∞, as claimed. In fact this is visible without (H) and for all M, d: A ≥ w(E_j)∫_{F_j}(2h+|y−z_j|)^{−2n}dσ ≥ c(n)u_j² = c(n)λ_j^{2M+1} → ∞, and likewise for A*.

*One example for all M and d.* The kernel and the measures above do not depend on d. If λ_j^{−M} is replaced by λ_j^{−j} and u_j by λ_j^{j+1/2}, the proof is unchanged (only the product of the coefficient and u_j enters, and it is again λ_j^{1/2}), all derivatives of k of all orders are bounded, B_d + B_d^t < ∞ for every d, and N = ∞.

## 8. Special and degenerate cases

- σ = w = δ_0: N = 0, because k_τ(x,x) = 0; A = A* = 0, because the "holes" exclude y ∈ Q; all tests vanish. The classical constant A_2 is ∞ here, so "with holes" is essential for A and B.
- σ = δ_0, w = δ_1 on R: N = |k(1,0)|, A = A* = 1 (small intervals around the atom), B_1 = 𝒯 = |k(1,0)|. Consistent with A and B.
- w = 0 or σ = 0: all quantities are 0.
- k(x,y) = |x−y|^{−n} (not bounded on L²(dx)) with σ = w = dx: 𝒜_2 < ∞, N = ∞, and 𝒯 = ∞ since T_τ1_Q is ≥ c log(ℓ(Q)/a) on (1/2)Q for large b. Consistent.
- n = 1, k(x,y) = 1/(x−y): Theorem B becomes the known characterization for the Hilbert transform (Section 10). Consistent.
- Degenerate kernels: Lemma 1 fails for them, as D1 shows; the upper bounds in A, B, C remain true.

**Numerical sanity checks (not used in any proof).** `code_blind_A/checks.py`, output in `code_blind_A/checks_output.txt`. (1) n = 1, random multi-scale measures with 14 common atoms and a hill climb on the weights, four kernels (a rotating one with m = 2, the Hilbert kernel, a positive one, and a non-degenerate one whose derivative vanishes on every second dyadic shell). The largest values found are 𝒜_2/N ≈ 2.3 (Lemma 1), B_1/(𝒯+𝒜_2) ≈ 0.7 (Proposition 5) and N/(𝒜_2+𝒯+𝒯^t) ≈ 0.45 (Theorem B). (2) D2 for n = 1, d = 3, with truncations that cut through the support: λ^{1/2} times the test ratio stays between 1.4 and 1.9 for λ = 2^4,…,2^{12}, while the norm ratio stays at 0.12.

## 9. Remarks on the statements

1. In Theorems A and B the upper estimates N ≤ C(𝒜_2+B_n+B_n^t) and (n = 1) N ≤ C(𝒜_2+𝒯+𝒯^t) hold for every k ∈ 𝒦(C_0); non-degeneracy is needed only for 𝒜_2 ≤ C N. The statements are correct as they stand.
2. Lemma 1 gives more than 𝒜_2 ≤ C N, namely the off-diagonal product bound (3.1).
3. In D2 the equality 𝒜_2 = ∞ can be read off from the example for all M ≥ 1 and d ≥ 0, without (H); and one example serves all M and d.
4. The definitions of 𝒫(Q) and 𝒜_2 in the source of (H) remain to be compared with the statements file (Section 1, Limitation).

## 10. Literature

I looked at the sources named below after the proofs were finished; the search was short and is not exhaustive. Of arXiv:1201.4319, 1301.4663 and 1312.0843 I read only the abstracts. I did not open any part of arXiv:2612.32079 except the statement of Theorem 3.1, so I cannot say whether that preprint contains some of these corollaries.

**Theorem A.** The necessity of the one-tailed conditions with holes for measures with common atoms is known for vectors of kernels such that for each direction one fixed component is elliptic at all scales: Sawyer–Shen–Uriarte-Tuero, arXiv:1505.07816, Theorem 1(2), condition (2.9), for α = 0. Lemma 1 needs only |k(x,y)| ≥ c_0|x−y|^{−n}, so the direction of k may rotate with the scale. I did not find the full equivalence for general non-degenerate kernels in earlier work.

**Theorem B.** Known for the Hilbert transform: Lacey–Sawyer–Shen–Uriarte-Tuero (arXiv:1201.4319), Lacey (arXiv:1301.4663), and Hytönen (arXiv:1312.0843, common atoms, conditions with holes). Known for kernels on the line that are elliptic **and** gradient elliptic: Sawyer–Shen–Uriarte-Tuero, "Energy counterexamples in two weight Calderón–Zygmund theory", Int. Math. Res. Not. 2021, no. 21, 16273 ff., Theorem 5; Theorem 4 there gives an elliptic kernel with flat pieces for which the energy condition is not necessary. I did not find the case without a lower bound on the derivative; it is new if (H) is correct. The reduction of polynomial tests to indicator tests on the line is known with the normalization sup_Q|p|·σ(Q)^{1/2}: Sawyer, arXiv:1907.10734, Lemma 2. The normalization ‖p1_Q‖_{L²(σ)} needed for (H) is stronger for non-doubling σ; Proposition 5 supplies it.

**Theorem C.** *Caution.* The same statement, for C^∞ kernels and without (H), was published as Theorem 1(1)–(2) of Alexis–Sawyer–Uriarte-Tuero, J. Funct. Anal. 285 (2023), 110139 (arXiv:2111.06277v4). It was later **weakened by its authors**: see the corrigendum J. Funct. Anal. 287 (2024), no. 8, 110531, and arXiv v5 (February 2024). The comment of v5 says that a referee found an error in Lemma 4 of the previous version and that the conclusion of the main theorem is weakened; the abstract of v5 now assumes that T is of weak type (2,2). So Theorem C must not be quoted as known from that paper, and I did not find a later unconditional proof for general kernels. For the vector of Riesz transforms and doubling measures the result is attributed in v4 to Lacey–Wick (arXiv:1312.6163, Theorem 1.4) and Sawyer–Shen–Uriarte-Tuero (I did not check these two sources). The reduction used in Section 5 (polynomials → indicators with a small multiple of the norm, halo estimate, absorption for each truncation) is standard: Sawyer, arXiv:1907.10734, Theorem 3, Lemma 4, Proposition 5. The lower bound for Stein elliptic kernels is Lemma 10 of arXiv:2111.06277v4; its proof does not use Lemma 4 of that paper. Conclusion: conditional on (H), Theorem C restores the original statement. Since a published proof of the same statement has failed, an independent check of (H) is the decisive point.

**Theorem D1.** The phenomenon is known for singular measures: Sawyer–Shen–Uriarte-Tuero, arXiv:1310.4484, Remark 1 (σ and w on the x-axis of the plane, the second Riesz transform is then the zero operator). I did not find the version with locally bounded densities and arbitrary Lipschitz Ω with a zero. It is elementary.

**Theorem D2.** Not found in the literature. It is elementary.
