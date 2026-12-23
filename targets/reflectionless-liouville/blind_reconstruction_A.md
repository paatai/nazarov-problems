Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `reflectionless-liouville` (N052, N051)

Read: the brief `blind_statements_A.md`, `targets/ROLES.md`, the two problem sheets, and the literature listed in Section 5. Nothing else in the target folder was opened.

## Verdict table

| claim | verdict | how |
|---|---|---|
| **P1** (slabs) | **VALID** | complete, self-contained proof (Section 1). For bounded ⟨·,e⟩ the pairing is a jump form: P_e(f) = −E(⟨·,e⟩,f), kernel \|x−y\|^{−s−1} on supp μ. Then a De Giorgi argument that uses only AD-regularity gives the Liouville theorem |
| **P2** (near an n-plane) | **VALID**, in a stronger form: the projection hypothesis is **superfluous** | P1 + a complete, self-contained proof that an n-AD-regular reflectionless measure inside an n-plane is c𝓗ⁿ on the whole plane (Section 2) |
| **P3** (non-integer s) | **VALID** after excluding μ = 0, but **the k-plane hypothesis is superfluous and the statement is not new** | Route A: P1 + [JN19, Prop. 3.3] (Section 3.1). Route B: self-contained proof that for non-integer s ∈ (0,d) *no* nonzero s-AD-regular measure is reflectionless, whatever its geometry (Section 3.2). This follows from two published results, [JN18, Lemma 7.1] and [Vi96, Theorem 5] |
| **P4** (literature) | **INVALID as stated**; corrected version in Section 5 | P3 is implied by published theorems. P2 is not stated anywhere I found, but it is implied, even with "flat at infinity" in place of "bounded distance", by Proposition 6.3 and Lemma 3.3 of an unrefereed preprint of September 2026. I found nothing in print that contains P1 |

Extra (Section 4, full proof): P1 and P2 remain true if "bounded" is replaced by a power bound |⟨x,e⟩| ≤ D(1+|x|)^β with β < γ, where γ > 0 depends only on s, d, c_0, C_0.

**Corrections to the statements.** P1: none. P2: correct as stated; the projection hypothesis can be dropped if μ ≠ 0 is assumed. P3: assume μ ≠ 0, drop the k-plane, credit Vihtilä. P4: replace by Section 5.

## 0. Conventions and four elementary integrals

F = supp μ, k(x,y) = |x−y|^{−s−1}, h(x) = ⟨x,e⟩, so ⟨K(x−y),e⟩ = (h(x)−h(y))k(x,y). C, c are positive constants depending only on s, d, c_0, C_0 and may change from line to line. We assume μ ≠ 0 (for μ = 0 the claim P1 is empty).
AD-regularity gives μ({x}) = 0 for all x, so the diagonal is μ×μ-null; all double integrals are over x ≠ y, and only pairs x,y ∈ F matter. B(x,r) is open, B̄(x,r) closed.

For x ∈ F, r > 0, 0 < a < b, Λ > 0:

- (0.1) ∫_{|x−y|<r} |x−y|^{1−s} dμ(y) ≤ C r;
- (0.2) ∫_{|x−y|≥r} |x−y|^{−s−1} dμ(y) ≤ C r^{−1};
- (0.3) ∫_{a≤|x−y|<b} |x−y|^{−s} dμ(y) ≤ C(1+log(b/a));
- (0.4) ∫ min(1, Λ²|x−y|²) |x−y|^{−s−1} dμ(y) ≤ C Λ.

*Proof.* Split into dyadic annuli about x. By μ(B(x,2ρ)) ≤ C_0(2ρ)^s, the annulus {ρ ≤ |x−y| < 2ρ} contributes at most Cρ, Cρ^{−1}, C in (0.1), (0.2), (0.3); the first two are summed as geometric series. (0.4) is Λ² times (0.1) plus (0.2), both with r = 1/Λ. ∎

For Borel u, f on ℝ^d put E(u,f) = ½∬(u(x)−u(y))(f(x)−f(y))k(x,y)dμ(x)dμ(y) when the integral converges absolutely.
*It does if f ∈ Lip_0(ℝ^d) and u is Lipschitz on ℝ^d and bounded on F*: the integrand vanishes unless x ∈ supp f or y ∈ supp f, so by symmetry the integral of its modulus is at most
∫_{supp f}[Lip(u)Lip(f)∫_{|x−y|<1}|x−y|^{1−s}dμ(y) + 4 sup_F|u| sup|f|∫_{|x−y|≥1}k dμ(y)]dμ(x) < ∞ by (0.1), (0.2).

## 1. Proof of P1

Let |h| ≤ M on F.

**Lemma 1 (the pairing is a jump form).** For every f ∈ Lip_0(ℝ^d), of mean zero or not, both integrals in the definition of P_e(f) converge absolutely and P_e(f) = −E(h,f). Hence μ is reflectionless in direction e if and only if there is A ∈ ℝ with

(1.1)  E(h,f) = A∫f dμ for every f ∈ Lip_0(ℝ^d).

*Proof.* In the first integral the region is bounded and |f(y)ψ(x)−ψ(y)f(x)| ≤ C_{f,ψ}|x−y|, so (0.1) applies. In the second one |x−y| ≥ δ > 0 where f(y)(1−ψ(x)) ≠ 0, because ψ = 1 near supp f, and |h(x)−h(y)| ≤ 2M; so by (0.2) it converges absolutely as a double integral.
We may symmetrize it. The kernel (h(x)−h(y))k(x,y) is antisymmetric, so the second integral equals ½∬(h(x)−h(y))k(x,y)[f(y)(1−ψ(x))−f(x)(1−ψ(y))]dμdμ. Adding the first integral, the terms with ψ cancel:
P_e(f) = ½∬(h(x)−h(y))k(x,y)[f(y)−f(x)]dμdμ = −E(h,f).
If P_e = 0 on mean-zero functions, fix f_0 ∈ Lip_0 with ∫f_0dμ = 1, put A = E(h,f_0) and use P_e(f−(∫f dμ)f_0) = 0. The converse is clear. ∎

**Lemma 2.** A = 0.

*Proof.* Fix x_0 ∈ F, R ≥ 2, φ(x) = min(1,(2−|x−x_0|/R)_+). So φ = 1 on B(x_0,R), φ = 0 off B(x_0,2R), Lip φ ≤ 1/R. By symmetry |E(h,φ)| ≤ ∫_{B̄(x_0,2R)}∫|h(x)−h(y)||φ(x)−φ(y)|k dμ(y)dμ(x).
Use |h(x)−h(y)| ≤ min(|x−y|,2M) and |φ(x)−φ(y)| ≤ min(1,|x−y|/R). In the inner integral the part |x−y|<1 is ≤ C/R by (0.1), the part 1≤|x−y|<R is ≤ CM(1+log R)/R by (0.3), the part |x−y|≥R is ≤ CM/R by (0.2).
So |A|c_0R^s ≤ |A|∫φdμ = |E(h,φ)| ≤ C(1+M)(1+log R)R^{s−1}. Let R → ∞. ∎

From now on

(1.2)  E(h,f) = 0 for every f ∈ Lip_0(ℝ^d).

**Lemma 3 (Faber–Krahn).** Let g ∈ Lip_0(ℝ^d), m = μ({g≠0}) > 0. Then ∫g²dμ ≤ C_1m^{1/s}E(g,g).

*Proof.* Let r = (2m/c_0)^{1/s}. If x ∈ F and g(x) ≠ 0, then μ(B(x,r)∩{g=0}) ≥ c_0r^s−m = m. Hence m g(x)² ≤ ∫_{B(x,r)∩{g=0}}|g(x)−g(y)|²dμ(y) ≤ r^{s+1}∫|g(x)−g(y)|²k(x,y)dμ(y).
Integrate in x: m∫g²dμ ≤ 2r^{s+1}E(g,g), and r^{s+1} = (2m/c_0)^{1+1/s}. ∎ (Only the lower regularity at all scales is used; the support may be totally disconnected.)

**Lemma 4 (energy identity).** Let v be Lipschitz on ℝ^d, bounded and nonnegative on F, with E(v,f) = 0 for all f ∈ Lip_0(ℝ^d). Let t > 0, w = (t−v)_+, φ ∈ Lip_0(ℝ^d), 0 ≤ φ ≤ 1. Then

(1.3)  E(wφ,wφ) + ∬(v(x)−t)_+w(y)φ(y)²k(x,y)dμ(x)dμ(y) = ½∬w(x)w(y)(φ(x)−φ(y))²k(x,y)dμ(x)dμ(y).

If moreover φ = 0 off a closed ball B′ and Lip φ ≤ Λ, the right-hand side is ≤ C_2Λt²μ(B′∩{v<t}).

*Proof.* wφ² ∈ Lip_0(ℝ^d). Write v−t = (v−t)_+−w; these functions are Lipschitz and bounded on F, so 0 = E(v,wφ²) = E((v−t)_+,wφ²)−E(w,wφ²). Since (v−t)_+·w = 0 pointwise,
((v−t)_+(x)−(v−t)_+(y))(wφ²(x)−wφ²(y)) = −(v−t)_+(x)wφ²(y)−(v−t)_+(y)wφ²(x), so E((v−t)_+,wφ²) = −∬(v(x)−t)_+w(y)φ(y)²k.
The identity (a−b)(aα²−bβ²) = (aα−bβ)²−ab(α−β)² with a=w(x), b=w(y), α=φ(x), β=φ(y) gives E(w,wφ²) = E(wφ,wφ)−½∬w(x)w(y)(φ(x)−φ(y))²k. This is (1.3).
Bound: the integrand on the right vanishes unless x ∈ B′ or y ∈ B′, and 0 ≤ w ≤ t on F since v ≥ 0 on F. By symmetry the right-hand side is ≤ ∫_{B′}w(x)·t·[∫min(1,Λ²|x−y|²)k dμ(y)]dμ(x) ≤ CΛt∫_{B′}w dμ ≤ CΛt²μ(B′∩{v<t}) by (0.4). ∎

**Lemma 5 (growth lemma).** There is θ = θ(s,d,c_0,C_0) ∈ (0,1) such that: if v is as in Lemma 4, x_0 ∈ F, R > 0 and μ({x∈B(x_0,R): v(x)≥1}) ≥ ½μ(B(x_0,R)), then v ≥ θ on F∩B(x_0,R/2).

*Proof.* Write B̄(r) = B̄(x_0,r).
(a) *{v<τ} has small measure.* Let 0 < t ≤ ½, φ = 1 on B̄(R), φ = 0 off B̄(2R), Lip φ ≤ 1/R, G = {x∈B(x_0,R): v(x)≥1}. Then μ(G) ≥ ½c_0R^s, (v−t)_+ ≥ ½ on G, and k(x,y) ≥ (2R)^{−s−1} for x ∈ G, y ∈ B̄(R). So the double integral on the left of (1.3) is ≥ cR^{−1}∫_{B̄(R)}w dμ.
The right-hand side is ≤ C_2R^{−1}t²μ(B̄(2R)) ≤ CR^{s−1}t². Hence ∫_{B̄(R)}(t−v)_+dμ ≤ Ct²R^s, and since (t−v)_+ > t/2 on {v<t/2},

(1.4)  μ(B̄(R)∩{v<t/2}) ≤ C_3tR^s for 0 < t ≤ ½.

(b) *Iteration.* Let τ = t/2 with t ∈ (0,½] to be chosen. For j ≥ 0 put τ_j = τ(½+2^{−j−1}), r_j = R(½+2^{−j−1}), A_j = μ(B̄(r_j)∩{v<τ_j}), w_j = (τ_j−v)_+; φ_j = 1 on B̄(r_{j+1}), φ_j = 0 off B̄(r_j), 0 ≤ φ_j ≤ 1, Lip φ_j ≤ 1/(r_j−r_{j+1}) = 2^{j+2}/R. Let g = w_jφ_j.
By Lemma 4, E(g,g) ≤ C_22^{j+2}R^{−1}τ²A_j. Since {g≠0} ⊂ B̄(r_j)∩{v<τ_j}, Lemma 3 gives ∫g²dμ ≤ CA_j^{1/s}2^jR^{−1}τ²A_j. On B̄(r_{j+1})∩{v<τ_{j+1}} we have g ≥ τ_j−τ_{j+1} = 2^{−j−2}τ. So A_{j+1} ≤ C_48^jR^{−1}A_j^{1+1/s}, i.e. with a_j = R^{−s}A_j

(1.5)  a_{j+1} ≤ C_48^ja_j^{1+1/s}.

If a_0 ≤ δ := C_4^{−s}8^{−s²}, then a_j ≤ δ8^{−js} for all j, because C_48^j(δ8^{−js})^{1+1/s} = (C_4δ^{1/s}8^s)δ8^{−(j+1)s} = δ8^{−(j+1)s}. By (1.4), a_0 ≤ C_3t; fix t = min(½,δ/C_3) and θ = τ/2 = t/4.
Then μ(B̄(R/2)∩{v<θ}) ≤ A_j → 0. The set {v<θ} is open; if it met F∩B(x_0,R/2) it would have positive measure in B(x_0,R/2). So v ≥ θ on F∩B(x_0,R/2). ∎

**End of the proof of P1.** Let M_+ = sup_Fh, M_− = inf_Fh and suppose M_+ > M_−. Put u = (2h−M_+−M_−)/(M_+−M_−): u is affine on ℝ^d, sup_Fu = 1, inf_Fu = −1, and E(u,f) = 0 for all f ∈ Lip_0(ℝ^d) by (1.2). Fix x_0 ∈ F.
For every R at least one of {u≤0}, {u≥0} fills at least half of the measure of B(x_0,R), so one of the two alternatives holds for a sequence R_i → ∞. In the first case apply Lemma 5 to v = 1−u (0 ≤ v ≤ 2 on F, v ≥ 1 on {u≤0}): u ≤ 1−θ on F∩B(x_0,R_i/2) for all i, so sup_Fu ≤ 1−θ, a contradiction.
In the second case apply it to v = 1+u: inf_Fu ≥ −1+θ, a contradiction. So h is constant on F. **P1 is proved.** ∎

**Remarks.**
1. Test functions such as (t−v)_+φ² are Lipschitz with compact support because h itself is a Lipschitz function on ℝ^d. So no density argument and no theory of Dirichlet forms is needed. No L²(μ) bound for a Riesz transform and no connectedness is used.
2. Sanity. If s > d−1 (in particular d = 1), no s-AD-regular measure lives in a slab: B(x_0,R)∩{|h|≤M} is covered by C(R/M)^{d−1} balls of radius M ≤ R, so c_0R^s ≤ CR^{d−1}M^{s−d+1}, impossible for large R. For s ≤ d−1 the claim has content, and every s-AD-regular measure inside a hyperplane {h=a} is trivially reflectionless in direction e.
   The union of the two hyperplanes {h = 1} and {h = −1} with equal constant densities (s = d−1) is correctly excluded: there E(h,f) = a∫hf dμ with a = 2∫_{h=−1}k(x,y)dμ(y) > 0 for x in {h = 1}, which is not of the form A∫f dμ.
3. Consequence: a reflectionless s-AD-regular measure whose support is within bounded distance of an affine k-plane L lies in a k-plane parallel to L.
4. Second proof from the literature (Section 5): (1.2) says that h is a bounded weakly harmonic function of the stable-like process of index 1 on F. Bounded harmonic functions of such processes are Hölder continuous with the scale-invariant estimate, hence constant [CK03, Theorem 4.14 after rescaling, s ≠ 1], [CKW19, Theorem 1.11].

## 2. Proof of P2, without the projection hypothesis

**Theorem 2.** Let 1 ≤ n ≤ d−1 be an integer and let μ ≠ 0 be n-AD-regular and reflectionless for the n-Riesz transform. If supp μ lies within bounded distance of an affine n-plane L, then μ = c𝓗ⁿ|_{L′} for an n-plane L′ parallel to L and some c > 0.

This contains P2. P1 (proved above) is used in Step 1 only.

**Step 1 (reduction to ℝⁿ).** Let V be the direction space of L. For a unit vector e ⊥ V, ⟨x,e⟩ is bounded on supp μ, so it is constant there by P1. Taking an orthonormal basis of V^⊥, supp μ ⊂ L′ = q+V. Identify L′ with ℝⁿ. A function f ∈ Lip_0(ℝⁿ) extends to x ↦ f(πx)χ(x−πx) in Lip_0(ℝ^d) with a cut-off χ on V^⊥, and the pairing sees only values on L′.
So μ, as a measure on ℝⁿ, satisfies P_j(f) := P_{e_j}(f) = 0 for j = 1,…,n and all f ∈ Lip_0(ℝⁿ) with ∫f dμ = 0, with kernel (x_j−y_j)/|x−y|^{n+1}.
Let F = supp μ ⊂ ℝⁿ. The upper bound gives μ = H dx, 0 ≤ H ≤ C; at Lebesgue points x ∈ F of H the lower bound gives H(x) ≥ c; H = 0 a.e. off F. So

(2.1)  H > 0 a.e. on F, H = 0 a.e. off F, |F∩B(x,r)| ≥ crⁿ for x ∈ F, r > 0.

**Step 2 (the renormalized field).** Let 𝓗 = {X=(x,t): x∈ℝⁿ, t>0} and K_j(X,y) = (x_j−y_j)/(|x−y|²+t²)^{(n+1)/2}, y ∈ ℝⁿ. Fix f_0 ∈ Lip_0(ℝⁿ) with ∫f_0dμ = 1 and put
V_j(X) = ∫[K_j(X,y)−∫K_j((z,1),y)f_0(z)dμ(z)]dμ(y).
For X ∉ F×{0} the bracket is bounded for y ∈ F and O(|y|^{−n−1}) at infinity, so the integral converges absolutely, locally uniformly in X ∈ ℝ^{n+1}∖(F×{0}). For each y, K_j(·,y) is an x_j-derivative of |X−y|^{1−n}/(1−n) (n ≥ 2) or of log|X−y| (n = 1), hence harmonic off y. So V_j is harmonic in ℝ^{n+1}∖(F×{0}) and even in t.

(2.2)  *If g ∈ Lip_0(ℝⁿ), ∫g dμ = 0, then ∫g(z)V_j(z,τ)dμ(z) → 0 as τ↓0.*

By Fubini the integral equals ∫[∫K_j((z,τ),y)g(z)dμ(z)]dμ(y). The kernel K_j^τ(u) = u_j/(|u|²+τ²)^{(n+1)/2} is odd, |K_j^τ(u)| ≤ |u|^{−n}, |∇K_j^τ(u)| ≤ C|u|^{−n−1} uniformly in τ. Take ψ ∈ Lip_0(ℝⁿ), ψ = 1 near supp g, and split 1 = ψ(y)+(1−ψ(y)).
The first part is ½∬K_j^τ(z−y)[g(z)ψ(y)−g(y)ψ(z)]dμdμ, dominated by C|z−y|^{1−n} on a bounded set. In the second part the inner integral is O((1+|y|)^{−n−1}) uniformly in τ ∈ (0,1], because ∫g dμ = 0. By dominated convergence the limit is −P_j(g) = 0.

**Step 3 (V_j is bounded on 𝓗).** Let X ∈ 𝓗, ρ = dist(X,F) = |X−x_0|, x_0 ∈ F (distances in ℝ^{n+1}), f_X(z) = (1−|z−x_0|/ρ)_+/∫(1−|·−x_0|/ρ)_+dμ. Then ∫f_Xdμ = 1, 0 ≤ f_X ≤ Cρ^{−n}, Lip f_X ≤ Cρ^{−n−1}, supp f_X ⊂ B̄(x_0,ρ). For 0 < τ < ρ
V_j(X)−∫f_XV_j(·,τ)dμ = ∬f_X(z)[K_j(X,y)−K_j((z,τ),y)]dμ(z)dμ(y).
Let B = B(x_0,4ρ).
- y ∈ B: |K_j(X,y)| ≤ ρ^{−n} contributes ≤ ρ^{−n}μ(B) ≤ C. By oddness |∬_{B×B}f_X(z)K_j^τ(z−y)dμdμ| = ½|∬_{B×B}(f_X(z)−f_X(y))K_j^τ(z−y)dμdμ| ≤ Cρ^{−n−1}∬_{B×B}|z−y|^{1−n}dμdμ ≤ C.
- y ∉ B: the segment from X to (z,τ) stays within distance 2ρ of x_0 and has length ≤ 4ρ, so the bracket is ≤ Cρ|y−x_0|^{−n−1}; by (0.2) the contribution is ≤ C.

So |V_j(X)−∫f_XV_j(·,τ)dμ| ≤ C for all τ < ρ. By (2.2) with g = f_X−f_0, limsup_{τ↓0}|V_j(X)−∫f_0V_j(·,τ)dμ| ≤ C. Hence |V_j(X)−V_j(X′)| ≤ 2C for X,X′ ∈ 𝓗, and V_j is bounded on 𝓗.

**Step 4 (boundary values).** A bounded harmonic function on 𝓗 is the Poisson integral of some β_j ∈ L^∞(ℝⁿ), and V_j(·,τ) → β_j a.e. and weak-* in L^∞ (standard: weak-* compactness of V_j(·,1/i) and uniqueness of bounded harmonic functions with given continuous boundary values). By (2.2), ∫gβ_jH dx = 0 for all g ∈ Lip_0(ℝⁿ) with ∫gH dx = 0. So there is a constant A_j with ∫gβ_jH dx = A_j∫gH dx for all g ∈ Lip_0(ℝⁿ), whence β_j = A_j a.e. on {H>0}, i.e. a.e. on F.

**Step 5 (V_j ≡ A_j).** If the projection hypothesis of P2 holds, F = ℝⁿ and Step 4 already gives this. In general let v = V_j−A_j, M = sup_𝓗|v| < ∞. By Step 4, v(x,t) = ∫P_t(x−y)b(y)dy with |b| ≤ M a.e., b = 0 a.e. on F, P_t the Poisson kernel.
- (i) Let X = (x,t) ∈ 𝓗, dist(x,F) ≤ 16t. There is x_1 ∈ F with |x−x_1| ≤ 16t; P_t(x−y) ≥ ct^{−n} on B(x_1,t) and |F∩B(x_1,t)| ≥ ctⁿ. So ∫_FP_t(x−y)dy ≥ p_0 with p_0 = p_0(n,c_0,C_0) > 0, and |v(X)| ≤ M∫_{F^c}P_t(x−y)dy ≤ (1−p_0)M.
- (ii) Let X = (x,t) ∈ 𝓗, ρ := dist(x,F) > 16t. The ball B(X,ρ/2) ⊂ ℝ^{n+1} does not meet F×{0}, since |X−(y,0)| ≥ |x−y| ≥ ρ for y ∈ F. So v is harmonic there, |v| ≤ M there (v is even in t and continuous), and v(X) is its mean over the ball. The points (x′,t′) of the ball with t′ ≥ ρ/8 fill a proportion ≥ p_1(n) > 0 of it and satisfy dist(x′,F) ≤ 3ρ/2 ≤ 16t′, so |v| ≤ (1−p_0)M there by (i). Hence |v(X)| ≤ (1−p_0p_1)M.

So M ≤ (1−p_0p_1)M, i.e. M = 0.

**Step 6 (H is constant).** Let V_0(X) = ∫t(|x−y|²+t²)^{−(n+1)/2}H(y)dy = c_n^{−1}(P_t*H)(x), c_n the normalizing constant of P_t. Since ∂_{x_j}[t(|x−y|²+t²)^{−(n+1)/2}] = ∂_tK_j(X,y) and one may differentiate under the integrals, ∂_{x_j}V_0 = ∂_tV_j = 0 on 𝓗 for j = 1,…,n. So P_t*H is constant on ℝⁿ for each t > 0. As t↓0, P_t*H → H a.e., so H = c a.e. As μ ≠ 0, c > 0, and then F = supp μ = ℝⁿ. **Theorem 2, hence P2, is proved.** ∎

*Cross-check of F = ℝⁿ.* If F ≠ ℝⁿ, the "dimension drop" of Section 3.2, Step 2, applied in ℝⁿ with s = n, produces a nonzero n-AD-regular measure on ℝ^{n−1}, which is impossible.

## 3. P3

**Correction of the statement.** The zero measure has empty support, satisfies the regularity condition vacuously and is reflectionless. So P3 must read "there is no *nonzero* …".

### 3.1 Route A (the one suggested by the brief)
*Imported theorem* [JN19, Proposition 3.3; arXiv:1507.08329v1, p. 10; same number and wording in the accepted journal version]: "If s ∈ (d−1,d), then the only nice reflectionless measure for the s-dimensional Riesz transform is the zero measure."
Hypotheses there: a measure is a non-negative locally finite Borel measure on ℝ^d; *nice* means μ(B(x,r)) ≤ Λr^s for all balls and some Λ > 0 (Section 2.1); *reflectionless* is defined in Section 2.3 by the pairing of the brief, for the vector kernel. No lower regularity, no L² bound and no connectedness is assumed.

*Proof of P3.* Since s < d−1 is not an integer, k = ⌊s⌋+1 ≤ d−1. For every unit e orthogonal to the k-plane L, ⟨x,e⟩ is bounded on supp μ, so by P1 supp μ lies in a k-plane L′ ∥ L. As in Step 1 of Section 2, μ is a measure on L′ ≅ ℝ^k, reflectionless for the s-Riesz transform of ℝ^k. It is nice and s ∈ (k−1,k), so μ = 0. ∎ (The same proof works for all non-integer s ∈ (0,d−1).)

### 3.2 Route B: much more is true
**Theorem 3.** Let 0 < s < d be non-integer. No nonzero s-AD-regular measure on ℝ^d is reflectionless for the s-Riesz transform. (No hypothesis on the position of the support.)

*Step 1 (bounded annular integrals).* If μ is s-AD-regular and reflectionless, then |∫_{a≤|z−x|<b}K(z−x)dμ(z)| ≤ C_5 for all x ∈ F, 0 < a < b < ∞.

Fix a unit vector e and x ∈ F. Let η_r = (1−|·−x|/r)_+/∫(1−|·−x|/r)_+dμ; then ∫η_rdμ = 1, 0 ≤ η_r ≤ Cr^{−s}, Lip η_r ≤ Cr^{−s−1}, supp η_r ⊂ B̄(x,r). Let 0 < a ≤ b, f = η_a−η_b, B = B(x,4b), B_a = B(x,4a), and T_Q(g) = ½∬_{Q×Q}⟨K(z−y),e⟩[g(y)−g(z)]dμ(z)dμ(y). Then

(3.1)  P_e(f) = T_B(f) + ∫_{B^c}[∫⟨K(z−y),e⟩f(y)dμ(y)]dμ(z).

Indeed, take ψ = 1 on B(x,5b), supp ψ ⊂ B̄(x,6b). Over B×B the first integral of the definition is T_B(f). Off B×B the bracket is nonzero only if one variable is in supp f and the other one off B; by antisymmetry this gives ∫_{B^c}[…]ψ(z)dμ(z), and the second integral of the definition supplies the factor 1−ψ(z).
Estimates: |T_B(η_b)| ≤ Cb^{−s−1}∬_{B×B}|z−y|^{1−s}dμdμ ≤ C, and likewise |T_{B_a}(η_a)| ≤ C. Next, T_B(η_a)−T_{B_a}(η_a) = ∫_{B∖B_a}∫⟨K(z−y),e⟩η_a(y)dμ(y)dμ(z), and replacing K(z−y) by K(z−x) costs at most C∫_{|z−x|≥4a}a|z−x|^{−s−1}dμ(z) ≤ C.
In the second term of (3.1), ∫f dμ = 0 allows us to subtract K(z−x), so it is ≤ C∫_{|z−x|≥4b}b|z−x|^{−s−1}dμ(z) ≤ C. Hence 0 = P_e(f) = ∫_{4a≤|z−x|<4b}⟨K(z−x),e⟩dμ(z)+O(1). ∎

*Step 2 (dimension drop).* For an integer m ≥ 0 let 𝓐_m be the set of nonzero s-AD-regular measures ν on ℝ^m with constants c_0, C_0 and |∫_{a≤|z−x|<b}K(z−x)dν(z)| ≤ C_6 for all x ∈ supp ν, 0<a<b. **Claim:** if m ≥ 1, ν ∈ 𝓐_m and supp ν ≠ ℝ^m, then 𝓐_{m−1} ≠ ∅.

𝓐_m is invariant under ν ↦ ν_{x,r} := r^{−s}ν(x+r·), and a weak limit ν of measures ν_i ∈ 𝓐_m with 0 ∈ supp ν_i is again in 𝓐_m with 0 ∈ supp ν: limits of points of supp ν_i lie in supp ν and every point of supp ν is such a limit (upper semicontinuity on closed balls and the uniform lower bound; positivity of ν on small balls), which gives both regularity bounds with the same constants;
if x_i → x with x_i ∈ supp ν_i and the spheres of radii a,b about x are ν-null, the annular integrals of ν_i about x_i converge to that of ν about x; all but countably many radii are of this kind, and the others follow by approximating a and b from below.
Take z_0 ∉ supp ν, a nearest point x_0 ∈ supp ν, ρ = |x_0−z_0|, e = (x_0−z_0)/ρ, and a weak limit ν′ of ν_{x_0,r_i} along some r_i → 0 (it exists because these measures are uniformly bounded on every ball). If y = lim y_i with x_0+r_iy_i ∈ supp ν, then |ρe+r_iy_i|² ≥ ρ², i.e. ⟨e,y_i⟩ ≥ −r_i|y_i|²/(2ρ). So supp ν′ ⊂ {⟨y,e⟩ ≥ 0}, and 0 ∈ supp ν′.
In the annular bound for ν′ at the point 0 in direction e the integrand ⟨y,e⟩|y|^{−s−1} is nonnegative. By monotone convergence it is integrable on B(0,1), so G(r) := ∫_{|y|<r}⟨y,e⟩|y|^{−s−1}dν′(y) → 0 as r → 0.
Let ν″ be a weak limit of ν′_{0,r_i}, r_i → 0. For 0 ≤ φ ∈ C_c(B(0,T)), by homogeneity, ∫φ⟨y,e⟩dν″ = lim∫φ⟨y,e⟩dν′_{0,r_i} ≤ sup φ·T^{s+1}lim G(r_iT) = 0. So supp ν″ ⊂ {⟨y,e⟩ = 0} ≅ ℝ^{m−1}, and ν″ ∈ 𝓐_{m−1}. ∎

*Step 3 (end).* If ν ∈ 𝓐_m then s ≤ m (cover balls of radius R by CR^m unit balls and let R → ∞; 𝓐_0 = ∅ because s > 0). If s < m then supp ν has Lebesgue measure zero (it has ≤ C(R/δ)^s δ-separated points in a ball of radius R), so supp ν ≠ ℝ^m. Suppose now that a measure as in Theorem 3 exists. By Step 1, 𝓐_d ≠ ∅ with C_6 = C_5√d. As s is not an integer, 𝓐_m ≠ ∅ implies s < m, and then 𝓐_{m−1} ≠ ∅ by Step 2. Descending to m = 0 we get a contradiction. ∎

Theorem 3 contains P3 and needs neither P1 nor [JN19, Prop. 3.3]. Its second step is a variant of the argument of Vihtilä [Vi96, proof of Theorem 5]; see Section 5.

## 4. Extension: supports of small power growth

**Theorem 4.** There is γ = γ(s,d,c_0,C_0) ∈ (0,½] such that: if μ is s-AD-regular and reflectionless in direction e and |⟨x,e⟩| ≤ D(1+|x|)^β on supp μ for some D < ∞ and β < γ, then ⟨x,e⟩ is constant on supp μ. Consequently Theorem 2 holds if "bounded distance" is replaced by dist(x,L) ≤ D(1+|x|)^β, β < γ.

(β = 1 is not allowed: take a plane and a tangential direction e.)

*Proof.* Fix x_0 ∈ F and replace h by ⟨x−x_0,e⟩. Since β < 1, all integrals at infinity still converge absolutely (∫_{|x−y|≥1}|x−y|^{β−s−1}dμ(y) < ∞), so Lemma 1 holds, and E(u,f) is absolutely convergent for f ∈ Lip_0 and Lipschitz u with |u| ≤ C(1+|x|)^β on F. In Lemma 2 the two far parts become C(1+D)(1+log R)R^{β−1}, so A = 0 and (1.2) holds.

**Lemma 5′.** With θ possibly smaller than in Lemma 5, but still depending only on s,d,c_0,C_0: let v be Lipschitz on ℝ^d, |v| ≤ C_v(1+|x|)^β on F, E(v,f) = 0 for all f ∈ Lip_0, v ≥ 0 on F∩B(x_0,4R), μ({x∈B(x_0,R): v≥1}) ≥ ½μ(B(x_0,R)), and ∫_{F∖B(x_0,4R)}v_−(y)|y−x_0|^{−s−1}dμ(y) ≤ θ/R. Then v ≥ θ on F∩B(x_0,R/2).
*Proof.* (1.3) holds with the same proof. In the proof of Lemma 5 all cut-offs vanish off B̄(x_0,2R), have Λ ≥ 1/R, and all levels satisfy t ≥ θ (= a quarter of the first level). In the bound of the right-hand side of (1.3), for x ∈ B′ ⊂ B̄(x_0,2R) we have w(x) ≤ t; the part y ∈ B(x_0,4R) of the inner integral is ≤ CΛt as before; for y ∉ B(x_0,4R) we use w(y) ≤ t+v_−(y), |x−y| ≥ ½|y−x_0|, and get ≤ C(t/R+θ/R) ≤ CΛt. So the bound of Lemma 4 holds with another constant, and the rest is unchanged. ∎

Let Ω(r) = osc_{F∩B(x_0,r)}h and suppose Ω(r_0) > 0 for some r_0 ≥ 1. Let β < γ, S = sup_{r≥r_0}Ω(r)r^{−γ} ∈ (0,∞), and for σ ∈ [½,1) choose r_1 ≥ r_0 with Ω(r_1)r_1^{−γ} ≥ σS. Then Ω(r) ≤ σ^{−1}(r/r_1)^γΩ(r_1) for r ≥ r_1. Put R = 2r_1, m_+ = sup h, m_− = inf h over F∩B(x_0,4R), Ω_* = m_+−m_− = Ω(8r_1).
One of the sets {h ≤ (m_++m_−)/2}, {h ≥ (m_++m_−)/2} fills half of the measure of B(x_0,R); by symmetry assume the first. Then v = 2(m_+−h)/Ω_* is ≥ 0 on F∩B(x_0,4R) and ≥ 1 on that set. For y ∈ F, q = |y−x_0| ≥ 4R: v_−(y) ≤ 2(σ^{−1}(q/r_1)^γ−1), because h(y)−m_+ ≤ Ω(q′)−Ω_* for q′ > q and Ω_* ≥ Ω(r_1).
Summing over dyadic annuli, ∫_{F∖B(x_0,4R)}v_−|y−x_0|^{−s−1}dμ ≤ (C/r_1)κ, κ = Σ_{j≥3}2^{−j}(σ^{−1}2^{(j+1)γ}−1), and κ → 0 as γ → 0, σ → 1. Fix γ and σ, depending only on s,d,c_0,C_0, such that 2Cκ ≤ θ and (1−θ/2)σ^{−1}8^γ < 1.
Lemma 5′ gives h ≤ m_+−θΩ_*/2 on F∩B(x_0,r_1). So Ω(r_1) ≤ (1−θ/2)Ω(8r_1) ≤ (1−θ/2)σ^{−1}8^γΩ(r_1) < Ω(r_1), a contradiction. For Theorem 2, apply this to every unit e ⊥ L in Step 1. ∎

## 5. P4: literature, and what the sheets gain

### 5.1 Findings, claim by claim
**P3 is implied by published theorems, without the k-plane hypothesis.**
- [JN18, Lemma 7.1; arXiv:1409.8556v1, p. 28]: "There exists a constant C > 0, depending on s, d, α, and Λ, such that for any non-trivial Λ-nice reflectionless measure, sup_{δ>0}|T̄_{μ,δ}(1)(x)| ≤ C, for any x ∈ ℝ^d." By formula (3.18) there, T̄_{μ,δ}(1)(x)−T̄_{μ,1}(1)(x) = ∫_{B(x,1)}[K_δ(y−x)−K_1(y−x)]dμ(y). Since K_δ = K off B(0,δ) and |K_δ| ≤ δ^{−s}, it follows that |∫_{B(x,1)∖B(x,δ)}K(y−x)dμ(y)| ≤ 2C+2Λ for all x and δ < 1.
- [Vi96, Theorem 5]: "Let μ be a locally finite nonzero Borel measure in ℝⁿ. Suppose that 0 < D_s(μ,x) ≤ D^s(μ,x) < ∞ for μ almost all x ∈ spt μ. If C̃*_{s,μ} < ∞ μ almost everywhere, then s is an integer", where C̃*_{s,μ}(x) = sup_{0<r<1}|∫_{B(x,1)∖B(x,r)}(y−x)|y−x|^{−s−1}dμ(y)| and D_s, D^s are the lower and upper s-densities. No connectedness or integrality is assumed.
- Together: an s-AD-regular reflectionless measure μ ≠ 0 forces s ∈ ℤ. This is Theorem 3. [JN19, Section 1.2] cites Vihtilä for L²-bounded transforms and adds: "Because of this, the condition of AD-regularity is too strong to develop an interesting theory of measures with bounded non-integer dimensional CZOs."

**P2 is implied by an unrefereed 2026 preprint** (the September 2026 manuscript "Riesz transforms and uniform rectifiability in higher codimension" on problem N046, cited as [HC26]; I checked only the implication, not its proofs). It does not state P2.
- [HC26, Lemma 3.3], 1 ≤ n ≤ d: an n-AD-regular reflectionless measure with L²-bounded truncated Riesz transforms and support in an n-plane L is θ𝓗ⁿ|_L. This is my Section 2 after Step 1.
- [HC26, Proposition 6.3], 1 ≤ n < d: for n-AD-regular μ_i with uniform constants and uniform L² bounds, 0 ∈ supp μ_i, δ_i → 0, K_i → ∞, δ_i2^{γK_i} → 0, δ_i^{−1}2^{−K_i} → 0, excess e_{μ_i}(0,2^ℓ) ≤ δ_i2^{γℓ} for 0 ≤ ℓ ≤ K_i and pairings ≤ δ_i³, one has e_{μ_i}(0,r)/δ_i → 0 along a subsequence for every r. (e is the scale-normalized L² distance to the best n-plane.)
- Derivation of P2. Let μ be n-AD-regular and reflectionless with L² bounds, a ∈ supp μ, and suppose only e_μ(a,R) → 0 as R → ∞ (bounded distance D from L gives e_μ(a,R) ≤ CD/R). If e_μ(a,r_1) > 0, put E_j = sup_{ℓ≥0}2^{−γℓ}e_μ(a,2^{ℓ+j}r_1). Then 0 < E_j → 0 and E_j = max(e_μ(a,2^jr_1), 2^{−γ}E_{j+1}). If e_μ(a,2^jr_1) ≤ 2^{−γ}E_{j+1} for all large j, then E_{j+1} = 2^γE_j, a contradiction.
  So e_μ(a,2^jr_1) > 2^{−γ}E_{j+1} for infinitely many j. Rescale by 2^{j+1}r_1 about a, take δ = E_{j+1}, K = ⌈2log_2(1/δ)⌉: Proposition 6.3 at r = ½ is violated. Hence e_μ(a,·) ≡ 0, supp μ is in an n-plane, and Lemma 3.3 gives flatness.
- The L² bounds are automatic: by [JN18, Lemma 7.1] the regularized transforms of 1 are bounded uniformly, and the T(1) theorem on spaces of homogeneous type applies to the antisymmetric kernels K_δ (standard; quoted from memory, used only for this comparison).
- So if [HC26] is correct, "n-AD-regular, reflectionless and flat at infinity ⟹ flat" holds; this is stronger than P2 and than Theorem 4 for s = n in all directions. The proof of P2 given here is independent of it, much shorter, and does not use compactness or L² bounds.
- For n = 1, d = 2, P2 is contained in Jaye–Nazarov [JN14, Proposition 8.5 of arXiv:1307.1156v1] (Proposition 9.1 in the numbering quoted on the N051 sheet; there the measure is also assumed to have a bounded Cauchy transform).
- For s = n = d−1 and full support, the last part of Section 2 (constant tangential Riesz transform of a bounded density on a hyperplane ⟹ constant density) is close to the "toy flattening lemma" of Nazarov–Tolsa–Volberg [NTV14, Lemma 2; arXiv:1212.5229v2], letting A → ∞ there.

**P1: I found no source that contains it.** For s = n = d−1 and all directions e it is a case of P2, so the previous item applies. For non-integer s and all directions it is void by Theorem 3. The new content is therefore: integer s ≤ d−2 with a slab, and the one-direction version for every s.
Its two ingredients are known separately:
- the rewriting of the normal component of the pairing as a jump form tested on heights is in Chen–Liu–Liu [CLL26, (1.13) and Section 3] and in [HC26, Section 4]; [JN19, Proposition 10.2] tests with coordinate functions;
- the Liouville theorem for bounded harmonic functions of stable-like processes on d-sets: [CK03, Theorem 4.14] (closed d-sets in ℝⁿ, n ≥ 2, index in (0,2); Hölder estimate for bounded parabolic functions; constants depend only on the regularity constants, except when the index equals the dimension of the set, i.e. s = 1 here; rescaling gives all scales) and [CKW19, Theorem 1.11] (volume doubling metric measure spaces with μ(M) = ∞; "We emphasize that we do not assume M to be connected").
  An elliptic Harnack inequality for stable processes on d-sets is also attributed to Bogdan, Stós and Sztonyk (listed in [CK03]; not read).
  To quote these results one also needs the routine identification of (1.2) with harmonicity for the process. Section 1 avoids this.

P1 should be presented as a short new combination of known tools, not as a new regularity theorem.

### 5.2 Other sources checked
- [CLL26, Theorems 1.1–1.3] (arXiv:2609.32179v1): rigidity under finite orthogonal energy, for Lipschitz graphs with [φ]_{1/2} < ∞ and a−a_∞ ∈ L², and for measures equal to c𝓗ⁿ|_L off a ball; only upper growth and a large-scale mass bound at one point are assumed. They do not contain P1 or P2: a bounded graph has infinite orthogonal energy in general.
  Conversely, Theorems 2 and 4 contain their Theorem 1.2 without the hypothesis on a−a_∞: such μ is n-AD-regular; for n ≥ 2 a Lipschitz φ with [φ]_{1/2} < ∞ is bounded, since φ−b ∈ L^{2n/(n−1)} for some constant b; for n = 1 it grows at most like (log|x|)^{1/2}. They also contain Theorem 1.3 in the AD-regular case.
- Tolsa, ICM 2026 survey [Tol26, Question 4.10]: asks whether reflectionless measures with polynomial n-growth (or n-Ahlfors regular) are n-flat for 2 ≤ n ≤ d−1; "Only in the case n = 1 is the answer to this question known". [Tol25, Corollary 1.4] gives rectifiability information for reflectionless measures, no flatness.
- [JN19, Proposition 9.2 and Section 10]: nowhere dense support, infinite energy.
- Jaye–Nazarov–Reguera–Tolsa (arXiv:1602.02821v2; searched for the relevant words, not read in full): s ∈ (d−1,d); Proposition 9.2 is a non-existence result under a doubling-type growth condition; the examples listed in its overview (Lebesgue measure, 𝓗^{d−1} on a hyperplane, a periodic family of parallel hyperplanes) are not s-AD-regular and do not conflict with P1. No slab theorem.
- Nazarov–Tolsa–Volberg (arXiv:1212.5229v2; same remark): the Flattening Lemma (Proposition 6) is a one-scale compactness statement in codimension one, for measures already close to a hyperplane at that scale; it gives approximate flatness at a comparable scale, not a rigidity statement.
- Prat–Tolsa (arXiv:1502.01483, Theorem 1.1): no nonzero reflectionless measures for 0 < s < 1, with L² boundedness in the definition.
- Symmetric measures (Mattila; Mattila–Preiss; Huovinen; Chousionis–Mattila), judged from the survey arXiv:2112.00540 and the introductions of [JN18], [Vi96]: the hypothesis there is ∫_{B(x,r)}(x−y)dμ(y) = 0 for all x ∈ supp μ and r > 0, stronger than reflectionless; I saw no statement about slabs or about distance to a plane.
- M. Cao, arXiv:2612.21895 (14 December 2026), Section 5.3: compactness and half-space contact for reflectionless measures in the Heisenberg group; no slab or near-plane theorem.
- arXiv listings for "reflectionless measure(s)" up to today show no other paper on Riesz transforms after 2015 except [CLL26].

Searches of this kind can only show that I did not find a source.

### 5.3 What is answered on the sheets
- **N051 and N052(b)** (integer s = n, n-AD-regular): a positive answer under the extra hypothesis that supp μ stays within bounded distance (or small power distance, Theorem 4) of an n-plane, for all 1 ≤ n ≤ d−1, in every codimension, with no graph, separation or uniform rectifiability hypothesis. The questions themselves remain open. In codimension one this is not comparable with the partial result already on the sheets (boundaries of UR domains, without a bounded-distance hypothesis). A write-up should credit [CLL26] for the height/energy form of the pairing and mention the implication from [HC26].
- **N052(a)** (non-integer s): nothing new. For AD-regular measures the answer "μ = 0" already follows from [JN18]+[Vi96]. The open part of (a) concerns measures with upper growth only, and the proof of P1 uses the lower regularity (Lemmas 2, 3, 5), so it says nothing there. **I recommend not to list P3 as progress**, or to state Theorem 3 as a remark with credit to Vihtilä.

## 6. Numerics (evidence only)
`code_blind_A/check_identities.py` (one core, a few seconds): Lemma 1 and the algebra behind (1.3) agree to 12 digits on random discrete measures. On finite pieces of two disconnected AD-regular sets (dimensions 1.5 and 1.4) the largest oscillation of a discrete harmonic function with exterior data in [−1,1], over pairs of (at most 60 sampled) points of B(R/2), was between 0.03 and 0.20, against the trivial bound 2. This is consistent with Lemma 5; it proves nothing.

## 7. Imported results and the versions read
- [JN19] B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II*, J. Eur. Math. Soc. 21 (2019), 549–583; arXiv:1507.08329v1 read; statement of Proposition 3.3 also checked in the accepted version. Used in Route A of P3 only.
- [JN18] same authors, *… I: general theory*, J. Anal. Math. 135 (2018), 599–638; arXiv:1409.8556v1 read. Used only in Section 5.
- [JN14] same authors, *Reflectionless measures and the Mattila–Melnikov–Verdera uniform rectifiability theorem*, arXiv:1307.1156v1; [NTV14] F. Nazarov, X. Tolsa, A. Volberg, Acta Math. 213 (2014), 237–321, arXiv:1212.5229v2. Only the statements quoted above were read. Used only in Section 5.
- [Vi96] M. Vihtilä, *The boundedness of Riesz s-transforms of measures in ℝⁿ*, Proc. Amer. Math. Soc. 124 (1996), 3797–3804; journal version read. Used only in Section 5.
- [CK03] Z.-Q. Chen, T. Kumagai, *Heat kernel estimates for stable-like processes on d-sets*, Stochastic Process. Appl. 108 (2003), 27–62; journal text read in part. [CKW19] Z.-Q. Chen, T. Kumagai, J. Wang, *Elliptic Harnack inequalities for symmetric non-local Dirichlet forms*; arXiv:1703.09385 read in part. Used only in remarks.
- [CLL26] arXiv:2609.32179v1; [Tol25] arXiv:2512.14534v2; [Tol26] arXiv:2607.16457; [HC26] the September 2026 preprint on N046 (all unrefereed except [Tol26]).
- Standard fact used in Section 2, Step 4: a bounded harmonic function V on 𝓗 is the Poisson integral of a bounded function β, and V(·,τ) → β a.e. and weak-*. Proof for completeness: V(·,1/i) is bounded in L^∞(ℝⁿ), so along a subsequence it converges weak-* to some β. The bounded harmonic function V(x,t+1/i) has the continuous boundary values V(·,1/i), so by uniqueness (reflect the difference oddly in t and use Liouville's theorem) V(x,t+1/i) = P_t*V(·,1/i)(x). Let i → ∞: V(x,t) = P_t*β(x). Finally P_t*β → β at Lebesgue points of β, and weak-* by dominated convergence.

So the proofs of P1, Theorem 2 (P2), Theorem 3 and Theorem 4 import only textbook facts (Lebesgue differentiation, weak and weak-* compactness, Liouville's theorem and the mean value property for harmonic functions). Only Route A of P3 imports a research theorem, and Route B replaces it.
