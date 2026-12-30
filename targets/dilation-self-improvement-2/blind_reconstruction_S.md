Curated by Paata Ivanisvili

# N104, blind reconstruction (level 1): statements (U1)–(U4) (version 2) and (S1)–(S3) (version 1)

Input: EX/blind_inputs/n104_S_blind_statements.md (md5 29f21952c753b83faf6b212a4d567cf6) and EX/blind_inputs/n104_S2_blind_statements.md (md5 fd3a13119807c1896222fcd75e1d9a96). Started: Wed 30 Dec 2026, 00:58 PT. Finished: 01:36 PT. Nothing else about N104 was opened.

## Status table

| Statement | Verdict | Level | Where |
|---|---|---|---|
| (U1) | PROVED | 1 | Section 1 |
| (U2) | PROVED | 1 | Section 5 |
| (U3) | PROVED | 1 | Section 4 |
| (U4) | PROVED | 1 | Section 2 |
| Claim 1, full instances (version 3, no condition on δ′) | PROVED | 1 | Section 9 |
| (S1) | PROVED | 1 | Section 1 |
| (S2) | PROVED | 1 | Section 6 (from (U2)) |
| (S3) | PROVED | 1 | Section 6 (from (U3)) |

**Notation.** |·| is length, area or volume. 𝒢 := {G Borel : G ⊂ K∖C, K∖G ∈ 𝒜}, i.e. |[x,y]∩G| ≤ δ|x−y| for all x ∈ C, y ∈ K. B₀ ∈ 𝒢 (by the statement; also Lemma 4(a)). Σ := {ω ∈ S^{n−1} : ω₁ ≥ cos θ₀} (Σ = {1} with counting measure if n = 1), so dx = r^{n−1}dr dω on K. Black boxes: (1.2) in dimension one, Prékopa's and Borell's theorems on log-concave measures, and Theorems 1.4 and 1.5 of Klartag's memoir (Section 3).

## 1. (U1) and (S1)

*Radial instances.* Let n ≥ 1, ω ∈ Σ and L > 0. N = 1, K′ = (−L,1), μ′ the uniform probability on K′, P(t) = tω, δ′ = δ, D′ = C′ = (−L,s].
(a) D′ is allowed: tω ∈ C for 0 ≤ t ≤ s, and tω ∉ K for t < 0. So D′ does not meet P^{−1}(K∖C), and M′ = ∅.
(b) C′ ⊂ (A′)_δ for every A ∈ 𝒜: let t ∈ C′, t ∈ Δ ⊂ K′, Δ an interval with ends p ≤ q. Then Δ∖A′ ⊂ (s,q)∖P^{−1}(A), and if q > s this has length ≤ |[sω,qω]∖A| ≤ δ(q−s) ≤ δ(q−p), since sω ∈ C and qω ∈ K.
(c) β = 1−((s+L)/(1+L))^δ, and ν has the density (1+L)^{−1}dr on the segment {rω : s < r < 1}.

**(U1).** Let A ∈ 𝒜 and E_ω := {r ∈ (s,1) : rω ∉ A}. (0.3) for the radial instance says |E_ω| ≤ (1+L)(1−(1−(1−s)/(1+L))^δ). For L → ∞ this gives |E_ω| ≤ δ(1−s) = 1−u. Since r^{n−1} is nondecreasing, ∫_{E_ω}r^{n−1}dr ≤ ∫_u^1 r^{n−1}dr. Integration over ω ∈ Σ gives |K∖A| ≤ |B₀|, which is (0.2). ∎

**(S1) (the same as a derivation).** Every bound of a derivation is ≥ |K∖A₀| = |B₀|, because A₀ ∈ 𝒜; so M(𝓘) ≥ |B₀| for every family 𝓘.
*Mixture.* Take ϑ = (1+L)u^{n−1}dω on Σ. On K∖C, ∫ν_i dϑ has the density (u/|x|)^{n−1} with respect to dx. This is ≥ 1 on A₀∖C, and ≤ 1 on B₀. Let τ = (1−(u/|x|)^{n−1})1_{B₀}dx ≥ 0. Then dx ≤ ∫ν_i dϑ+τ on K∖C, and the bound is
(1+L)(1−(1−(1−s)/(1+L))^δ) u^{n−1}|Σ| + |B₀| − ∫_{B₀}(u/|x|)^{n−1}dx.
The last integral is |Σ|u^{n−1}(1−u). For L → ∞ the first factor tends to δ(1−s) = 1−u. So the bounds tend to |B₀|, and M(all instances) = M(radial uniform instances) = |B₀|. ∎

*Remark (attained exactly).* For the uniform instances above, ν_i(B₀) = (1−u)/(1+L) < β_i by Bernoulli's inequality, so with them the infimum is approached but not attained. For n ≥ 2 it is attained with N = 1 and exponential measures: K′ = (−∞,1), density κe^{κ(t−1)}, κ = n−1, D′ = C′ = (−∞,s], δ′ = δ (same check of the core). Then β = 1−e^{−κδ(1−s)} = 1−e^{−κ(1−u)} = ν_i(B₀). With ϑ = c dω, c = u^{n−1}e^{κ(1−u)}/κ, the mixture has the density q(r) = (u/r)^{n−1}e^{κ(r−u)} with respect to dx. Since q′/q = κ−(n−1)/r ≤ 0 on (0,1) and q(u) = 1, q ≥ 1 on A₀∖C and q ≤ 1 on B₀. With τ = (1−q)1_{B₀}dx the bound is c|Σ|(1−e^{−κ(1−u)})+|B₀|−∫_{B₀}q dx = |B₀|, because both |Σ|-terms equal |Σ|u^{n−1}(e^{κ(1−u)}−1)/κ.

## 2. (U4)

Let n = 1. Instance: N = 1, K′ = (−∞,1), μ′ = e^{t−1}dt (log-concave, total mass 1), P(t) = t, δ′ = δ, D′ = C′ = (−∞,s]. Then D′ does not meet K∖C = (s,1], M′ = ∅, and C′ ⊂ (A′)_δ for all A ∈ 𝒜 by the argument (b) above. So β = 1−e^{−δ(1−s)} = 1−e^{−(1−u)}, and ν(B₀) = ∫_u^1 e^{t−1}dt = 1−e^{−(1−u)} = β. If A₁ = A₀∖E with E ⊂ A₀ and |E| > 0, then ν(K∖A₁) = β+∫_E e^{t−1}dt > β. So the inequality (0.3) of this one instance excludes every such A₁. ∎

## 3. Tools for (U2) and (U3)

**Common form.** Every instance of the first kind is an instance "with several copies" with m = 1, P₁ = P, M′ := K′∖(P^{−1}(K)∪D′): then K′∖Q(K∖A) = (K′∩P^{−1}(A))∪D′ = A′, μ′(Q(K∖A)) = μ′(M′)+ν(K∖A), β° = β+μ′(M′). So (0.4) is (0.3), with the same gap
gap := β°−μ′(Q(B₀)) = β−ν(B₀) ≥ 0.
Here M′ is only a Borel set, but M′∩P^{−1}(K) = ∅. In Section 3 M′ may be any Borel set. Write Q₀ := Q(B₀), q := μ′(C′). Note that K′∖Q(G) ⊃ C′ for all G ∈ 𝒢, since a core is contained in its set.

**Lemma 1.** (a) Let z ∈ K∖C, d = dist(z,C), 0 < r ≤ δd/4. Then K∩B(z,r) ∈ 𝒢. (b) C′∩P_j^{−1}(K∖C) = ∅ for all j.
*Proof.* (a) If [x,y] with x ∈ C, y ∈ K meets B(z,r), then |x−y| ≥ d−r ≥ 3d/4, and |[x,y]∩B(z,r)| ≤ 2r ≤ δd/2 ≤ δ|x−y|. (b) If P_j(c) = z ∈ K∖C, then c ∈ Q(G) for the G from (a), so c ∉ C′. ∎

**Lemma 2 (dimension one, with shaving).** Let I ⊂ K′ be an open segment, ρ a probability measure on I with a log-concave density g > 0, ρ(C′) = q ∈ (0,1). Then
(a) ρ(Q(G)) ≤ 1−q^{δ′} for every G ∈ 𝒢.
(b) Let (a,b) ⊂ I∖(C′∪Q₀) be an open subsegment. Put ĝ = g on I∖(a,b); on (a,b) let ĝ be the log-linear interpolation between g(a) and g(b) if a and b are inner points of I, and ĝ = 0 if a or b is an end of I. Then ρ(Q₀) ≤ 1−q^{δ′}−δ′∫_a^b(g−ĝ).
*Proof.* Segments in I are segments in K′. So C′∩I ⊂ (I∖Q(G))_{δ′}, the core taken in I, and (1.2) in dimension one gives (a). In (b), ĝ ≤ g is log-concave: replacing a concave function by a chord on [a,b], or restricting it to a subinterval, keeps concavity (both ends of I cannot occur, since C′∩I ≠ ∅). Let Δ := ∫_a^b(g−ĝ). ĝ = g on C′∪Q₀, so q ≤ 1−Δ and Δ < 1. Apply (1.2) to the probability density ĝ/(1−Δ): 1−ρ(Q₀)/(1−Δ) ≥ (q/(1−Δ))^{δ′}. Hence
1−q^{δ′}−ρ(Q₀) ≥ Δ−q^{δ′}(1−(1−Δ)^{1−δ′}) ≥ Δ−(1−Δ)^{δ′}+(1−Δ) = 1−(1−Δ)^{δ′} ≥ δ′Δ,
using q ≤ 1−Δ and then Bernoulli's inequality. ∎

**Lemma 3 (thin tubes).** Let D ⊂ K∖C be a finite union of closed segments and points, and let ε₀ > 0 be such that |D∩[x,y]| ≤ (δ−ε₀)|x−y| for all x ∈ C, y ∈ K such that [x,y] lies on a line containing one of the segments of D. Then G_r := {z ∈ K : dist(z,D) ≤ r} ∈ 𝒢 for all small r > 0.
*Proof.* D and C are compact and disjoint; let dist(D,C) = 2η₀ and r < η₀. If the claim fails, there are r_k → 0, x_k ∈ C, y_k ∈ K with |[x_k,y_k]∩G_{r_k}| > δ|x_k−y_k|; then |x_k−y_k| ≥ η₀. Pass to limits x_k → x ∈ C, y_k → y ∈ K, x ≠ y. For t ∈ [0,1] we have limsup 1_{G_{r_k}}(x_k+t(y_k−x_k)) ≤ 1_D(x+t(y−x)), because D is closed. By Fatou's lemma |D∩[x,y]| ≥ δ|x−y| > 0. So [x,y] has a common piece of positive length with a segment of D, hence lies on its line. This contradicts the assumption. ∎

**Lemma 4 (slack).** Let ℓ be a line with ℓ∩C ≠ ∅, p := dist(0,ℓ), c₂ := ½(1−u)(u−s) > 0. Let x ∈ C∩ℓ, y ∈ K∩ℓ.
(a) If |y| ≥ u, then |B₀∩[x,y]| ≤ δ|x−y|−c₂p²; if |y| < u, then B₀∩[x,y] = ∅.
(b) Let ε₁ > 0, D := {z ∈ B₀∩ℓ : |z| ≥ u+ε₁}. Then |D∩[x,y]| ≤ (δ−½min(δ,ε₁))|x−y|.
(c) Let p > 0 and let E ⊂ {z ∈ K∩ℓ : s < |z| < u} be a closed segment with |E| ≤ ½min(c₂p², δ·dist(E,C)). Then |(B₀∪E)∩[x,y]| ≤ (δ−min(¼c₂p²,½δ))|x−y|.
*Proof.* |x| ≤ s, so p ≤ s. Put σ(r) := (r²−p²)^{1/2} on [p,1]. The function |·| is convex on [x,y] and |x| ≤ s; so for t ∈ (s,1] the set {z ∈ [x,y] : |z| ≥ t} is empty if |y| < t, and has length σ(|y|)−σ(t) if |y| ≥ t. Also |x−y| ≥ σ(|y|)−σ(s) if |y| ≥ s.
(a) Let R = |y| ∈ [u,1] and λ = (R−u)/(R−s), so u = (1−λ)R+λs. We have −σ″(r) = p²(r²−p²)^{−3/2} ≥ p² on (p,1], so σ(r)+½p²r² is concave, and
σ(u) ≥ (1−λ)σ(R)+λσ(s)+½p²λ(1−λ)(R−s)² = (1−λ)σ(R)+λσ(s)+½p²(R−u)(u−s).
Moreover σ(R)−σ(s) ≥ R−s (as σ′ ≥ 1), and (δ−λ)(R−s) = u−δs−(1−δ)R = (1−δ)(1−R) ≥ 0. Hence
δ|x−y|−|B₀∩[x,y]| ≥ (δ−λ)(σ(R)−σ(s))+½p²(R−u)(u−s) ≥ (1−δ)(1−R)+½p²(R−u)(u−s).
The right side is affine in R. At R = 1 it is c₂p². At R = u it is (1−δ)(1−u) = (u−s)(1−u)/(1−s) ≥ c₂p², since u−s = (1−δ)(1−s).
(b) If |y| ≥ u+ε₁, the length is σ(|y|)−σ(u+ε₁) ≤ σ(|y|)−σ(u)−ε₁ ≤ δ|x−y|−ε₁ by (a), and |x−y| ≤ 2. Otherwise it is 0.
(c) If |y| ≥ u, the length is ≤ δ|x−y|−c₂p²+|E| ≤ δ|x−y|−½c₂p², and |x−y| ≤ 2. If |y| < u and E∩[x,y] ≠ ∅, then |x−y| ≥ dist(E,C), so the length is ≤ |E| ≤ ½δ|x−y|. ∎

**Lemma 5 (adding a segment to B₀).** Let I, ρ, q be as in Lemma 2, and fix j.
(a) If P_j is constant on I, then P_j(I) ∉ K∖C.
(b) Otherwise let ℓ_j be the line containing P_j(I), p_j := dist(0,ℓ_j), and let E ⊂ {z ∈ K∩ℓ_j : s < |z| < u} be a closed segment. Suppose that ℓ_j∩C = ∅, or that p_j > 0 and |E| ≤ ½min(c₂p_j², δ·dist(E,C)). Then ρ(Q₀∪P_j^{−1}(E)) ≤ 1−q^{δ′}.
*Proof.* (a) C′∩I ≠ ∅ and Lemma 1(b). (b) Let J be the set of all i for which P_i is not constant on I, and ℓ_i the line containing P_i(I), i ∈ J. For ε₁ > 0 let D_i := {z ∈ B₀∩ℓ_i : |z| ≥ u+ε₁} (at most two closed segments or points) and D := E∪⋃_{i∈J}D_i. On each of the lines ℓ_i, D differs from D_i (if ℓ_i ≠ ℓ_j), or from D_j∪E (if ℓ_i = ℓ_j), by at most finitely many points. If ℓ_i∩C = ∅, there is no condition on ℓ_i in Lemma 3; otherwise Lemma 4(b) or (c) gives it. So G_r ∈ 𝒢 for small r, and Lemma 2(a) gives ρ(M′∪⋃_{i∈J}P_i^{−1}(D_i)∪P_j^{−1}(E)) ≤ ρ(Q(G_r)) ≤ 1−q^{δ′}. Let ε₁ → 0. For i ∈ J the set {x ∈ I : |P_i(x)| = u} is finite; for i ∉ J, P_i^{−1}(B₀)∩I = ∅ by (a). So the measures on the left tend to ρ(Q₀∪P_j^{−1}(E)). ∎

**Needles.** Let V′ be the affine hull of supp μ′ and d := dim V′. By Borell's theorem μ′ has a log-concave density h′ with respect to Lebesgue measure on V′. Let O be the relative interior of {h′ > 0}∩K′: an open convex subset of V′ with μ′(O) = 1, on which h′ is continuous and positive. In the rest of Section 3 let d ≥ 2 and 0 < q < 1.
Let ϕ: O → ℝ be 1-Lipschitz. A point y ∈ O is a strain point of ϕ if it lies in an open segment of O on which ϕ is affine with slope 1. On the set of strain points, "|ϕ(x)−ϕ(y)| = |x−y|" is an equivalence relation, and its classes are open segments (Klartag, Section 1). Call them the needles of ϕ.

**Theorem 6** (B. Klartag, *Needle decompositions in Riemannian geometry*, Mem. Amer. Math. Soc. 249 (2017), no. 1180, arXiv:1408.6322, Theorems 1.4 and 1.5). Theorem 1.5 is applied to the geodesically convex manifold O with Lebesgue measure, which is of class CD(0,d), and to the integrable function F := (1_{C′}−q)h′ (no regularity of F is required; ∫_O F = 0 and ∫_O|x||F| < ∞). It gives a 1-Lipschitz ϕ on O, a measure m on the set of its needles, and measures λ_I on the needles I, such that
(i) almost every point of O is a strain point (F vanishes a.e. outside the strain points, and F ≠ 0 on O), and |S| = ∫λ_I(S)dm(I) for every Lebesgue measurable S ⊂ O (volume in V′);
(ii) for m-a.e. I, λ_I has a density e^{−Ψ_I} with respect to length on I, where Ψ_I is smooth and Ψ_I″ ≥ (Ψ_I′)²/(d−1);
(iii) ∫_I F dλ_I = 0 for m-a.e. I.

**Corollary 7.** Put Z_I := ∫h′dλ_I, μ_I := h′λ_I/Z_I, dm′ := Z_I dm. Then m′ is a probability measure, μ′ = ∫μ_I dm′(I) (I ↦ μ_I(S) is measurable for every Borel set S), and for m′-a.e. I: μ_I is a probability measure on I with a log-concave density g_I = h′e^{−Ψ_I}/Z_I > 0, and μ_I(C′) = q. With gap_I := 1−q^{δ′}−μ_I(Q₀) we have gap_I ≥ 0 for a.e. I, and gap = ∫gap_I dm′(I).
*Proof.* ∫Z_I dm = μ′(O) = 1, so 0 < Z_I < ∞ a.e. The rest is (i)–(iii), Lemma 2(a) with G = B₀, and integration. ∎

## 4. (U3)

**Proposition 8 (equality case).** Consider an instance with several copies, M′ relatively closed in K′ (or an instance of the first kind), with gap = 0. Then for every j: dim P_j(V′) ≤ 1, or μ′(P_j^{−1}(Ω)∖Q₀) = 0.

*Proof.* If q = 0, then β° = 1, so μ′(Q₀) = 1 and the second alternative holds. If q = 1, then β° = 0, so μ′(Q(G)) = 0 for all G ∈ 𝒢 by (0.4); Ω is covered by countably many sets G of Lemma 1(a), so μ′(P_j^{−1}(Ω)) = 0. If d ≤ 1, the first alternative holds. So let d ≥ 2, 0 < q < 1; then Corollary 7 applies, and gap_I = 0 for a.e. I. Fix j, let R := O∩P_j^{−1}(Ω)∖Q₀ and suppose μ′(R) > 0. R is open in V′: Q₀ is closed in K′, since M′ and B₀ are closed (for the first kind Q₀∩P^{−1}(Ω) = ∅). By Lemma 1(b), R∩C′ = ∅. Fix a ball U = B(x₀,3ρ) ⊂ R of V′ and B := B(x₀,ρ).

*Step 1: needles cross U, and λ_I is a constant multiple of length on I∩U.* Let I be a needle with gap_I = 0 and I∩U ≠ ∅, and let (x₁,x₂) be the chord of U on the line of I. If an end e of I were in (x₁,x₂), we could take a ∈ I with (a,e) ⊂ I∩U, and Lemma 2(b) would give 0 = gap_I ≥ δ′μ_I((a,e)) > 0. So I∩U = (x₁,x₂). For a, b in this chord Lemma 2(b) gives g_I = ĝ on (a,b). So ln g_I = ln h′−Ψ_I−ln Z_I is affine on (x₁,x₂). Both ln h′ and −Ψ_I are concave, so Ψ_I is affine there, and (Ψ_I′)² ≤ (d−1)Ψ_I″ = 0. So Ψ_I is constant on I∩U.

*Step 2: ϕ is C^{1,1} near x₀.* By (i), almost every x ∈ U lies on a needle as in Step 1, so ϕ has slope 1 along a whole chord of U through x. By continuity of ϕ and compactness of the unit sphere this holds for every x ∈ U: there is a unit vector v(x) with ϕ(x+tv(x)) = ϕ(x)+t whenever x+tv(x) ∈ U. So every x ∈ U is a strain point, and its needle I_x contains this chord.
Let x ∈ B, y ∈ O, z = y−x, v = v(x). As x±2ρv ∈ U and |z+2ρv| = (4ρ²+4ρ v·z+|z|²)^{1/2} ≤ 2ρ+v·z+|z|²/(4ρ), we get
ϕ(y) ≤ ϕ(x−2ρv)+|z+2ρv| ≤ ϕ(x)+v·z+|z|²/(4ρ),
and in the same way ϕ(y) ≥ ϕ(x+2ρv)−|z−2ρv| ≥ ϕ(x)+v·z−|z|²/(4ρ). So ϕ is differentiable at x and ∇ϕ(x) = v(x). The same argument with a smaller radius works at every x ∈ U, so v(x) is unique on U. For x, x′ ∈ B with h = |x−x′| > 0 and |z| = h, the three expansions (from x to x′+z, from x′ to x′+z, from x to x′) give |(v(x)−v(x′))·z| ≤ (4h²+h²+h²)/(4ρ); so |v(x)−v(x′)| ≤ 3h/(2ρ). Hence v = ∇ϕ is Lipschitz on B.

*Step 3: v is constant on B.* For 0 < t < ρ and x ∈ B let Φ_t(x) := x+tv(x) ∈ B(x₀,2ρ). By uniqueness, v is constant on each chord I_x∩U. So Φ_t is injective on B (if Φ_t(x) = Φ_t(x′) = y, then v(x) = v(y) = v(x′), so x = x′), and Φ_t translates I∩B along I by the length t. By Step 1, λ_I(Φ_t(S)) = λ_I(S) for every compact S ⊂ B and a.e. I. By (i), |Φ_t(S)| = |S|. By the area formula ∫_S|det(Id+tDv(x))|dx = |S| for every compact S ⊂ B. So for a.e. x ∈ B we have |det(Id+tDv(x))| = 1 for all rational t ∈ (0,ρ). The polynomial t ↦ det(Id+tDv(x)) equals 1 at t = 0, so it is identically 1. For a.e. x the matrix Dv(x) = D²ϕ(x) is symmetric. If λ_k are its real eigenvalues, ∏_k(1+tλ_k) ≡ 1, so all λ_k = 0 and Dv(x) = 0. A Lipschitz map with zero derivative a.e. on a ball is constant: v ≡ v₀ on B.

*Step 4: end.* For a.e. x ∈ B the needle I = I_x has gap_I = 0 and μ_I(R) ≥ μ_I(U) > 0. By Lemma 5(a), P_j is not constant on I, since P_j(x) ∈ Ω. Let ℓ_j ⊃ P_j(I) be the line and p_j = dist(0,ℓ_j). Suppose p_j > 0. The set Ω∩ℓ_j is a countable union of closed segments E as in Lemma 5(b) (short enough around each point), and for each of them μ_I(Q₀∪P_j^{−1}(E)) ≤ 1−q^{δ′} = μ_I(Q₀). So μ_I(P_j^{−1}(Ω)∖Q₀) = 0, which contradicts μ_I(R) > 0. So 0 ∈ ℓ_j, i.e. P_j(x) ∈ ℝL_jv₀, where L_j is the linear part of P_j. By continuity P_j(B) ⊂ ℝL_jv₀. B is open in V′, so dim P_j(V′) ≤ 1. ∎

**Proof of (U3).** Let n ≥ 2. For each of the finitely many members of the family and each j, remove from Ω the set P_j(V′) if its dimension is ≤ 1; as n ≥ 2, this removes only a null set (finitely many points and lines). Let x be any remaining point of Ω. It suffices to find ε for one member and to take the minimum. For small ε, B(x,ε) ⊂ Ω and B(x,ε)∩P_j(V′) = ∅ for all j with dim P_j(V′) ≤ 1. Since Q(K∖A₁) = Q(B₀∪B(x,ε)) and μ′ lives on V′,
μ′(Q(K∖A₁)) ≤ μ′(Q₀)+Σ_j μ′(P_j^{−1}(B(x,ε))∖Q₀), the sum over j with dim P_j(V′) ≥ 2.
If gap = 0, the sum is 0 by Proposition 8. If gap > 0, note that (P_j)_*μ′ is log-concave and its support spans P_j(V′); so it is absolutely continuous on P_j(V′) by Borell's theorem and has no atoms, and the sum tends to 0 as ε → 0; so it is ≤ gap for small ε. In both cases μ′(Q(K∖A₁)) ≤ β°. Finally |K∖A₁| = |B₀|+|B(x,ε)| > |B₀|. ∎

*Remark.* The proof gives more: x may be any point of Ω outside finitely many lines and points. Closedness of M′ is used only to know that P_j^{−1}(Ω)∖Q₀ is open.

## 5. (U2)

Let n ≥ 2 and let T ⊂ Ω be a closed ball (of positive radius). Its diameter is < u−s < 1. "Instance" now means an instance of the first kind; so Q₀∩P^{−1}(T) = ∅ and C′∩P^{−1}(T) = ∅. For needles put ν_I := P_*μ_I.
For a line ℓ meeting int T and a probability measure ρ with a log-concave density g on the chord ℓ∩T (g may vanish near the ends) let Δ(ρ) be the supremum of ∫_a^b(g−ĝ_{a,b}) over all a < b in the relative interior of the chord, where ĝ_{a,b} is the log-linear interpolation between g(a) and g(b), and ĝ_{a,b} = 0 if g(a)g(b) = 0.

**Lemma 9.** Let d ≥ 2, 0 < q < 1 and c₄ := ¼min(c₂, δ·dist(T,C)). For a.e. needle I with ν_I(T) > 0, P is not constant on I. Let ℓ_I ⊃ P(I) be the line, p_I := dist(0,ℓ_I), ρ_I := ν_I|_T/ν_I(T). Then
(N1) gap_I ≥ c₄p_I²ν_I(T);  (N2) gap_I ≥ δ′Δ(ρ_I)ν_I(T).
*Proof.* P is not constant on I by Lemma 5(a). So ν_I has a density on ℓ_I, and ν_I(T) > 0 shows that ℓ_I meets int T. (N1) Note p_I ≤ 1 and 2c₄ ≤ 1; for p_I = 0 there is nothing to prove. If ℓ_I∩C = ∅, Lemma 5(b) with E = ℓ_I∩T gives gap_I ≥ ν_I(T). If ℓ_I∩C ≠ ∅ and p_I > 0, divide ℓ_I∩T into k ≤ 1+1/(2c₄p_I²) ≤ 1/(c₄p_I²) closed segments of length ≤ 2c₄p_I² = ½min(c₂,δ·dist(T,C))p_I². One of them, E, has ν_I(E) ≥ ν_I(T)/k ≥ c₄p_I²ν_I(T). Lemma 5(b) applies to E and gives gap_I ≥ μ_I(P^{−1}(E)) = ν_I(E). (N2) is Lemma 2(b) for the pieces I∩P^{−1}((a,b)), carried over by the affine injective map P|_I. If a or b is not in P(I), the piece is empty or has a common end with I, and ĝ = 0 there. ∎

**Lemma 10 (limits of needles).** Let ℓ_i be lines meeting int T, ρ_i probability measures with log-concave densities g_i on the chords ℓ_i∩T, ℓ_i → ℓ, ρ_i → ρ weakly and Δ(ρ_i) → 0. Then ρ is a point mass at a point of ∂T, or ℓ meets int T and ρ has a density ce^{κt} on the whole chord ℓ∩T (t is arc length, c > 0, κ ∈ ℝ).
*Proof.* Use arc length on all lines, with converging base points and directions; the chords [α_i,ω_i] converge to ℓ∩T = [α,ω]. If α = ω, then ℓ is tangent to T and ρ is the point mass at a point of ∂T. Let α < ω and suppose that ρ is not the point mass at α or ω. All densities are unimodal: for every b, g_i ≤ g_i(b) on one side of b. Passing to subsequences is allowed.
*(A)* Let b ∈ (α,ω), g_i(b) → ∞. Then ρ is the point mass at b. Indeed, for small r > 0, r·min(g_i(b),g_i(b±r)) ≤ 1, so g_i(b±r) ≤ 1/r for large i, and by log-concavity g_i ≤ r^{−1}·(1/(r g_i(b))) → 0 at distance ≥ 2r from b.
*(B)* Let a ∈ (α,ω) and ρ([α,a′]) = 0 for some a′ ∈ (a,ω). Then g_i(a) → 0. Otherwise g_i(a) ≥ c > 0 for a subsequence. For a″ ∈ (a,a′) we have ∫_a^{a″}g_i → 0, so there are t_i ∈ (a,a″) with g_i(t_i) → 0. Then g_i(t_i) < g_i(a), so g_i ≤ g_i(t_i) to the right of t_i, and ρ_i((a″,ω_i]) → 0. But this tends to 1. The same holds with left and right exchanged.
*(C) α and ω lie in supp ρ.* Let α′ = min supp ρ, ω′ = max supp ρ and suppose α < α′. Take a ∈ (α,α′); g_i(a) → 0 by (B). If ω′ < ω, take b ∈ (ω′,ω); g_i(b) → 0 too, the interpolations between a and b tend to 0 uniformly, and Δ(ρ_i) ≥ ρ_i((a,b))−o(1) → 1. If ω′ = ω, then α′ < ω; take b ∈ (α′,ω). By (A) g_i(b) is bounded, so the interpolations tend to 0 boundedly on (a,b), and liminf Δ(ρ_i) ≥ ρ((a,b)) > 0. Both contradict Δ(ρ_i) → 0. The case ω′ < ω is symmetric.
*(D)* So for each b ∈ (α,ω), g_i(b) is bounded by (A), and bounded away from 0: if g_i(b) → 0 for a subsequence, the mass on one side of b tends to 0, against (C). Hence the concave functions ln g_i are uniformly bounded and equi-Lipschitz on compact parts of (α,ω); by concavity their slopes near the ends are controlled by the inner ones, so g_i ≤ const on [α_i,ω_i]. For a subsequence g_i → g > 0 locally uniformly on (α,ω), and ρ = g dt without atoms at α, ω. For a < b in (α,ω), ∫_a^b(g−ĝ_{a,b}) = lim ∫_a^b(g_i−ĝ_{i;a,b}) ≤ 0. So g = ĝ_{a,b} on (a,b) for all a < b, i.e. ln g is affine. ∎

**Proposition 11 (gap).** Let n ≥ 2 and w > 0. There is η > 0, depending only on n, δ, s, θ₀, T, w, such that β ≥ ν(B₀)+ην(T) for every instance that is not w-degenerate on T.
*Proof.* Otherwise for each i = 1, 2, … there is an instance (index i) with δ′_i ≥ w, ν_i(T∖L^w) ≥ wν_i(T) for all lines L, and 0 ≤ gap_i < ν_i(T)/i; so ν_i(T) > 0.
*Trivial cases.* If q_i = 0, then gap_i = 1−μ′_i(Q₀) ≥ ν_i(T), since Q₀∩P^{−1}(T) = ∅. If q_i = 1, then β° = 0 and by (0.4) μ′_i(P^{−1}(G)) = 0 for the sets G of Lemma 1(a), which cover T, so ν_i(T) = 0. If d_i ≤ 1, then ν_i is carried by a line L and ν_i(T∖L^w) = 0. All three are impossible. So Corollary 7 and Lemma 9 apply.
*Limit.* Let 𝒫 be the compact metrizable space of probability measures on T. Let M_i be the image of the probability measure ν_{i,I}(T)dm′_i(I)/ν_i(T) under I ↦ ρ_I ∈ 𝒫. Then
π_i := ν_i|_T/ν_i(T) = ∫_𝒫 ρ dM_i(ρ).
Put t_I := gap_I/ν_{i,I}(T). The integral of t_I with respect to ν_{i,I}(T)dm′_i(I)/ν_i(T) is ≤ gap_i/ν_i(T) < 1/i. So the needles with t_I ≤ i^{−1/2} ("good" needles) carry at least 1−i^{−1/2} of this measure, and for them Lemma 9 gives p_I² ≤ i^{−1/2}/c₄ and Δ(ρ_I) ≤ i^{−1/2}/w. Pass to a subsequence with M_i → M weakly, and put π := ∫ρ dM = lim π_i. M is also the limit of the parts of M_i that come from good needles; so every ρ ∈ supp M is a limit of measures ρ_I of good needles with i → ∞. For a subsequence their lines ℓ_I converge, and p_I → 0. By Lemma 10, for M-a.e. ρ there is a line ℓ ∋ 0 such that ρ is a point mass on ∂T, or ρ has a density ce^{κt} on the whole chord ℓ∩T.
*Structure of π.* π_i is log-concave (Prékopa; T is convex), so π is log-concave. T∖L^w is compact, so π(T∖L^w) ≥ limsup π_i(T∖L^w) ≥ w for every line L. Hence V := aff supp π has dimension k ≥ 2. By Borell's theorem π = h dx on V with h log-concave. V meets int T (otherwise V∩T has at most one point), so ∂T∩V is a null set of V and π(∂T) = 0. Therefore M-a.e. ρ is not a point mass on ∂T. Also ρ(V) = 1 for M-a.e. ρ, so the lines ℓ lie in V, and 0 ∈ V.
*Contradiction.* Let Θ be the set of unit vectors ω ∈ V whose ray {rω : r > 0} meets int T, and {rω : r₁(ω) < r < r₂(ω)} its chord. As 0 ∉ T and T is convex, each line ℓ above corresponds to exactly one ω ∈ Θ. Disintegrate M with respect to ω. This gives a measure m̄ on Θ and probability measures M_ω with
π = ∫_Θ G_ω(r)dr dm̄(ω), G_ω(r) = ∫ e^{κr}/Z(ω,κ) dM_ω(κ), Z(ω,κ) = ∫_{r₁}^{r₂}e^{κr}dr.
On the other hand π = h(rω)r^{k−1}dr dω. By uniqueness of disintegration, for m̄-a.e. ω there is H(ω) > 0 with h(rω)r^{k−1} = H(ω)G_ω(r) for a.e. r ∈ (r₁,r₂). By Hölder's inequality G_ω is log-convex, and it is positive and finite on (r₁,r₂). So
ln h(rω) = ln H(ω)+ln G_ω(r)−(k−1)ln r for a.e. r ∈ (r₁,r₂).
The right side is strictly convex in r, because k ≥ 2; the left side is concave. This is impossible. ∎

**Lemma 12.** For all w, η > 0 there is ε > 0 such that π(B(x,ε)) ≤ η for all x ∈ T and all log-concave probability measures π on T with π(T∖L^w) ≥ w for every line L.
*Proof.* Otherwise there are such π_i and x_i ∈ T, ε_i → 0 with π_i(B(x_i,ε_i)) > η. For a subsequence x_i → x, π_i → π, and π({x}) ≥ η. π is log-concave and has an atom, so π is the point mass at x by Borell's theorem. But π(T∖L^w) ≥ w for a line L ∋ x, as above. Contradiction. ∎

**Proof of (U2).** Let η be the constant of Proposition 11 for w, and ε the one of Lemma 12 for (w,η). Both depend only on n, δ, s, θ₀, T, w. Let x ∈ T, A₁ = A₀∖(T∩B(x,ε)), and take an instance that is not w-degenerate on T. If ν(T) = 0, then ν(K∖A₁) = ν(B₀) ≤ β by (0.3) for A₀. If ν(T) > 0, Lemma 12 applies to ν|_T/ν(T), and ν(K∖A₁) ≤ ν(B₀)+ν(T∩B(x,ε)) ≤ ν(B₀)+ην(T) ≤ β. Since |T∩B(x,ε)| > 0, |K∖A₁| > |B₀|. ∎

## 6. (S2) and (S3)

In version 1, β_i := 1−μ′(C′)^{δ′} = β+μ′(M′) ≥ β.

**Observation.** Let 𝓘 be a family of instances and A₁ a Borel set with C ⊂ A₁ ⊂ K and ν_i(K∖A₁) ≤ β_i for all i ∈ 𝓘. Then M(𝓘) ≥ |K∖A₁|. Indeed, if dx ≤ ∫ν_i dϑ+τ on K∖C, then |K∖A₁| ≤ ∫ν_i(K∖A₁)dϑ+τ(K∖A₁) ≤ ∫β_i dϑ+τ(K∖C). (A₁ ∈ 𝒜 is not needed.)

**Proof of (S2).** Let ε be the number of (U2) for w, x₀ the centre of T, A₁ := A₀∖(T∩B(x₀,ε)). Let i ∈ 𝓘. If ν_i(T) = 0, then ν_i(K∖A₁) = ν_i(B₀) ≤ β_i, since A₀ ∈ 𝒜. Otherwise i is not w-degenerate in the sense of version 1, hence not in the sense of version 2 (which asks only δ′ ≥ w), and (U2) gives ν_i(K∖A₁) ≤ β ≤ β_i. By the observation M(𝓘) ≥ |B₀|+|T∩B(x₀,ε)| = |B₀|+η|T| with η := |T∩B(x₀,ε)|/|T| > 0, which depends only on n, δ, s, θ₀, T, w. ∎
(Directly from Proposition 11 one can also take the η of that proposition, if it is chosen ≤ 1: each bound is ≥ ∫(ν_i(B₀)+ην_i(T))dϑ+τ(B₀)+ητ(T) ≥ |B₀|+η|T|.)

**Proof of (S3).** An instance of version 1 is an instance with several copies with m = 1, P₁ = P, M′ := ∅ and the same C′, δ′: for A ∈ 𝒜 the set A″ := K′∖P^{−1}(K∖A) contains A′, so C′ ⊂ (A′)_{δ′} ⊂ (A″)_{δ′}. For it β° = β_i and μ′(Q(K∖A)) = ν_i(K∖A). M′ = ∅ is closed. So (U3) applies to the finite family 𝓘: for almost every x ∈ Ω there is ε > 0 such that A₁ := A₀∖B(x,ε) satisfies ν_i(K∖A₁) ≤ β_i for all i ∈ 𝓘. A₁ is a Borel set, C ⊂ A₁ ⊂ K and |A₁| < |A₀|. By the observation M(𝓘) ≥ |K∖A₁| > |B₀|. ∎

## 7. The question of the source (own judgment)

1. The question: does (1.3) follow from (1.1), (1.2) by applying them to rescaled data, as for Brunn–Minkowski?
2. For the sharp pair it does follow from (1.2), but through all rays from the vertex ((U1)). Each ray gives only the linear bound |E| ≤ δ(1−s), which is already contained in the definition of 𝒜. This is localization, not homogeneity.
3. For n ≥ 2 finitely many applications never suffice, even with several copies of A in each ((U3)). (For n = 1 a single one already excludes all sets A₀∖E with |E| > 0, by (U4).)
4. Infinitely many do not suffice either, if they stay n-dimensional (δ′ ≥ w, mass on T not near a line): all their conclusions hold for one common set A₁ with |K∖A₁| > |B₀| ((U2)). So nonlinear combinations of these conclusions are excluded as well.
5. My answer: no, in the sense of the question. A proof from (1.2) needs infinitely many instances that degenerate (mass near lines, or δ′ → 0), and is then in essence a new proof of (1.3).
6. Limits: only conclusions of (1.2) for sets built from A by affine preimages (with D′, M′), and only this pair, are considered. Other constructions from A are not excluded.

## 8. Remarks

*Order of constants.* Fixed: n, δ, s, θ₀; then u = 1−δ+δs, c₂ = ½(1−u)(u−s). (U2): T, w given; c₄ = ¼min(c₂, δ·dist(T,C)); then η (Proposition 11), then ε (Lemma 12). η and ε come from compactness and are not explicit; they do not depend on the instance, on N or on x. (U3): the exceptional set (finitely many points and lines) depends only on the family; then x; then ε, which depends on the family and on x.

*Where n ≥ 2 is used.* In (U3), to discard the sets P_j(V′) of dimension ≤ 1; in (U2), through k = dim V ≥ 2, i.e. through non-degeneracy. For n = 1, (U3) fails by (U4), and (U2) is empty, since then every instance with ν(T) > 0 is degenerate.

*Single-copy instances of version 2 in (U3).* There M′ = K′∖(P^{−1}(K)∪D′) is only Borel, but Proposition 8 covers this case. So (U3) also holds for finite families of instances of the first kind, with the constant β.

*Literature used.* (1.2) in dimension one, as given in the statement. C. Borell, *Convex measures on locally convex spaces*, Ark. Mat. 12 (1974), 239–252, and *Convex set functions in d-space*, Period. Math. Hungar. 6 (1975), 111–136: a log-concave probability measure on ℝⁿ has a log-concave density with respect to Lebesgue measure on the affine hull of its support; weak limits and affine images of log-concave measures are log-concave (for images also Prékopa). B. Klartag, *Needle decompositions in Riemannian geometry*, Theorems 1.4 and 1.5 (checked in the arXiv source 1408.6322). Area formula and Rademacher's theorem. (U1), (U4) need none of this except (1.2) in dimension one.

*Read for this report.* The two statement files named above, CHECK_BRIEF.md (part "Blind reconstructor") and the arXiv source of Klartag's paper; nothing else about N104. The plan for (S2), (S3) was made before I read version 2 (01:20 PT).

## 9. Claim 1 of version 3: full instances, no condition on δ′

Added Wed 30 Dec 2026 after reading EX/blind_inputs/n104_S3_blind_statements.md (md5 2708b0fe47e30824c570adb5f3d5ece5) and before reading anything else about N104. Claims 1–3 of version 3 are (U1)–(U4), with one addition: an instance is full if M′ = ∅ (so β = β° = 1−q^{δ′} and gap_I = β−ν_I(B₀)), and for full instances Claim 1 is asserted without δ′ ≥ w.

**Proposition 13.** Let n ≥ 2, w > 0. There is η > 0, depending only on n, δ, s, θ₀, T, w, such that β ≥ ν(B₀)+ην(T) for every full instance with ν(T∖L^w) ≥ wν(T) for all lines L, for any δ′ ∈ (0,1). With this η the proof of (U2) in Section 5 gives Claim 1 for full instances.

*Step 0: better form of (N2).* In the proof of Lemma 2(b), ρ(Q₀) ≤ (1−Δ)(1−(q/(1−Δ))^{δ′}) ≤ (1−Δ)(1−q^{δ′}). So also gap_I ≥ β°Δ(ρ_I)ν_I(T) in Lemma 9 (for all instances, full or not). Hence the proof of Proposition 11 works for every sequence of instances with max(δ′_i, β°_i) ≥ w₁ > 0. So if Proposition 13 fails, there are full instances i = 1, 2, … with ν_i(T∖L^w) ≥ wν_i(T) for all L, gap_i < ν_i(T)/i, δ′_i → 0 and β_i → 0. As in Proposition 11, 0 < q_i < 1 and d_i ≥ 2, so we have needles. We drop the index i; "for large i" refers to this sequence, and constants depend only on n, δ, s, θ₀, T, w.

**Lemma 14.** There is C_w such that ν(B̄(0,2)) ≤ C_wν(T) for every log-concave probability measure ν on ℝⁿ with 0 < ν(T) and ν(T∖L^w) ≥ wν(T) for all lines L.
*Proof.* For ϱ > 0 let T_ϱ := {z ∈ T : dist(z,∂T) ≥ ϱ}. There is ϱ > 0 with ν(T_{2ϱ}) ≥ ϱν(T) for all such ν: otherwise a weak limit π of measures ν_j|_T/ν_j(T) satisfies π(int T) = 0, but π is log-concave and is not carried by a line (as in Proposition 11), so ∂T is a π-null set. Cover T_{2ϱ} by N₀ balls of radius ϱ with centres in T_{2ϱ}; one of them, X, has ν(X) ≥ (ϱ/N₀)ν(T). For λ = ϱ/3 we have (1−λ)X+λB̄(0,2) ⊂ T. So ν(T) ≥ ν(X)^{1−λ}ν(B̄(0,2))^λ, which gives the claim. ∎

*Step 1: C′ is far away.* Let r_T := min(¼δ·dist(T,C), dist(T,ℝⁿ∖K)) > 0. Let c ∈ C′ and z ∈ T∩P(K′), z = P(y). By Lemma 1(a), B(z,r_T) ∈ 𝒢. So the part of [P(c),z] in B(z,r_T) has relative length ≤ δ′ < 1, i.e. |P(c)−z| ≥ r_T/δ′. Since ν(T) > 0, such z exist. So |P(c)| ≥ Λ := r_T/δ′−1 for all c ∈ C′, and Λ → ∞.

*Step 2: needles through T are almost radial.* Fix p₁ > 0, small in terms of the constants (p₁ ≤ w/8 and the conditions below), and 0 < ε ≤ p₁. By (N1), needles with p_I > ε/2 carry at most 4ν(T)/(c₄ε²i) of the mass ν(T) = ∫ν_I(T)dm′(I). Let I be a needle with ν_I(T) > 0 and p_I ≤ ε/2. Write ℓ_I = {a+te : t ∈ ℝ} with |a| = p_I, a ⊥ e, |e| = 1 and T∩ℓ_I ⊂ {t > 0}. As T is compact in int K, for small p₁ the vector e, and all unit vectors near e, lie in the cone {x₁ ≥ |x|cos θ₀}, and B₀∩ℓ_I = {a+te : t_u ≤ t ≤ t₁}, t_u = (u²−p_I²)^{1/2}, t₁ = (1−p_I²)^{1/2} (points with t ≤ −t_u have x₁ < 0). Put f(p) := (1−p²)^{1/2}−(u²−p²)^{1/2} = (1−u²)/((1−p²)^{1/2}+(u²−p²)^{1/2}); it increases on [0,u], f(0) = 1−u, and t₁−t_u = f(p_I). We identify I with the interval P(I) = (α,ω) of the t-axis; μ_I has there a log-concave density. By Step 1, C′∩I ⊂ {|t| ≥ Λ−1}.

*Step 3: splitting.* Let I be a needle as in Step 2 (ν_I(T) > 0, p_I ≤ ε/2). Put t_− := max(α,−1), t_+ := min(ω,1), and Ψ(t) := μ_I(C′∩(α,t))−qμ_I((α,t)); Ψ is continuous and Ψ(α) = Ψ(ω) = 0. The sets T, B₀ and B̄(0,1) meet ℓ_I in [−1,1]. We choose one or two disjoint subintervals J of I:
(a) if Ψ(t_+) ≥ 0, J = (α,t_+), "to the left"; (b) otherwise, if Ψ(t_−) ≤ 0, J = (t_−,ω), "to the right"; (c) otherwise there is t* ∈ (t_−,t_+) with Ψ(t*) = 0; J₁ = (α,t*) is to the left and J₂ = (t*,ω) to the right.
In all cases μ_I(C′∩J) ≥ qμ_I(J) > 0, the points of C′∩J lie in {t ≤ −(Λ−1)} if J is to the left and in {t ≥ Λ−1} if J is to the right, and the sets J cover I∩P^{−1}(T∪B₀) up to finitely many points. Let ρ_J be the normalized restriction of μ_I to J, q_J := ρ_J(C′) ≥ q, β_J := 1−q_J^{δ′} ≤ β. By (1.2) on J, ρ_J(B₀) ≤ β_J ≤ β (we write ρ_J(B₀) for ρ_J(P^{−1}(B₀)), etc.). Since Σ_J μ_I(J) ≤ 1,
gap_I = β−ν_I(B₀) ≥ Σ_J μ_I(J)(β−ρ_J(B₀)), and all terms are ≥ 0. (Here M′ = ∅ is used.)

*Step 4: J to the right, ρ_J(T) > 0. For large i, β−ρ_J(B₀) ≥ c_Bρ_J(T) with a constant c_B > 0.* By the hypothesis for the line ℓ_I there is y ∈ T∩P(K′) with dist(y,ℓ_I) ≥ w. Let c ∈ C′∩J, P(c) = a+te, t ≥ Λ−1, and let e′ be the direction from y to P(c); |e′−e| ≤ 8/Λ. For large i, e′ is in the cone, so y+τe′ is in the cone for all τ ≥ 0. As |y| < u, the set {τ ≥ 0 : y+τe′ ∈ B₀} is an interval of length f(p′), where p′ := dist(0,y+ℝe′) ≥ w−p_I−O(1/Λ) ≥ w/4. Since B₀ ∈ 𝒢 and c is in the core, f(w/4) ≤ f(p′) = |[P(c),y]∩B₀| ≤ δ′|P(c)−y|. So t ≥ x₁ := f(w/4)/δ′−3 for all points of C′∩J.
Let G(t) := ρ_J((t,ω)); ln G is concave. J contains t_u, t₁ and x₁. Let τ := (t₁−t_u)/(x₁−t_u). By concavity and G ≤ 1, τ ln q_J ≤ τ ln G(x₁) ≤ ln G(t₁)−(1−τ)ln G(t_u) ≤ ln(1−b), where b := (G(t_u)−G(t₁))/G(t_u) ≥ ρ_J(B₀). As t₁−t_u = f(p_I) ≤ f(w/8), for large i we have δ′/τ ≥ 1+2κ with a constant κ > 0 (f(w/8) < f(w/4)). So q_J^{δ′} ≤ (1−b)^{1+2κ}, i.e. β_J ≥ 1−(1−b)^{1+2κ} ≥ b. As β_J ≤ β → 0, b is small, and so β_J ≥ (1+κ)b for large i. Hence β−ρ_J(B₀) ≥ κρ_J(B₀).
Finally ρ_J(B₀) ≥ ½(1−u)ρ_J(T) for large i. Indeed let g_J be the density of ρ_J. If g_J(t) < ½g_J(t′) for some t′ ∈ T∩J, t ∈ [t_u,t₁], then t′ < t < t′+1, and by log-concavity g_J(r+h) ≤ 2^{−h}g_J(r) for r ≥ t, h ≥ 0. So q_J ≤ G(x₁) ≤ 2^{−(x₁−t)}, and β ≥ 1−2^{−δ′(x₁−1)}, which does not tend to 0. So g_J ≥ ½sup_{T∩J}g_J on [t_u,t₁], and |T∩ℓ_I| ≤ 1, t₁−t_u ≥ 1−u. Take c_B := ½κ(1−u).

*Step 5: J to the left, ρ_J(T) > 0. For large i, ρ_J(B(0,ε)) ≥ ½ερ_J(T).* J contains [−1,t′] for each t′ ∈ T∩J. If g_J(t) < ½g_J(t′) for some t ∈ [−1,t′], then t′−t ≤ 2, and by log-concavity g_J(r−h) ≤ 2^{−h/2}g_J(r) for r ≤ t, h ≥ 0. So q_J ≤ ρ_J((α,−Λ+1]) ≤ 2^{−(Λ−2)/2}, and β ≥ 1−2^{−δ′(Λ−2)/2}. This does not tend to 0, since δ′Λ → r_T. So for large i, g_J ≥ ½sup_{T∩J}g_J on [−1,t′], in particular for |t| ≤ ε/2, where |a+te| < ε. Since |T∩ℓ_I| ≤ 1, the claim follows.

*Step 6: end.* By Steps 3 and 4, the parts J to the right carry at most ν(T)/(c_Bi) of the mass of T. With Step 2, the parts J to the left with p_I ≤ ε/2 carry at least ½ν(T) for large i. By Step 5, ν_i(B(0,ε)) ≥ ¼εν_i(T) for i ≥ i₀(ε), for every ε ∈ (0,p₁]. By Lemma 14 the measures ν_i|_{B̄(0,2)}/ν_i(T) have bounded mass. Let π be a weak limit of a subsequence. It is log-concave, π(T) ≥ 1, π(T∖L^w) ≥ w for all lines L, and π(B̄(0,ε)) ≥ ¼ε for all small ε. By the first properties π has a bounded density on an affine subspace V of dimension k ≥ 2 (a log-concave integrable density is bounded), so π(B̄(0,ε)) = O(ε^k) = O(ε²). This is a contradiction. ∎

*Remark.* Fullness is used only in Step 3, where gap_I must not contain a term μ_I(M′). By Step 0, Claim 1 also holds for instances that are not full if δ′ ≥ w is weakened to max(δ′, 1−μ′(C′)^{δ′}) ≥ w. What remains open here are instances that are not full, with δ′ → 0 and 1−μ′(C′)^{δ′} → 0. (End of the blind part, 01:53 PT.)
