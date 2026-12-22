Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — solutions of Π²K = cK in R³ that are not strictly convex (projection-body-fixed-points-3d)

Protocol. From the target folder only `blind_statements_A.md` was read (md5 a36a117dd79a4c1631c27d0d23976f9b). No other file of the repository on this topic and no git history was read. The proofs below were written before any literature search.
Times are Pacific time, 22 December 2026. First version with all proofs: 02:31 PT. Literature search: 02:32–02:38 PT. Final version: 02:39 PT. Changes since the first version: notation, the route summary in Section 0, more tests in Section 10, Sections 11 and 12. The proofs were read again line by line; no gap was found and no argument was changed.

## 0. Verdicts

| Claim | Verdict | Main tool |
|---|---|---|
| Theorem 1 (dichotomy) | **VALID** (complete proof) | two random triangles with the same marginals; a type count for mixed measures; Theorem 3 for purely atomic measures |
| Corollary 2 (ΠK = TK) | **VALID** (complete proof) | equality case of Minkowski's first inequality gives Π²K = \|det T\|·K |
| Theorem 3 (entropy inequality) | **VALID** (complete proof) | H(side) − H(X) is a conditional mutual information |
| Proposition 4 (normal form) | **VALID** (complete proof) | geometric mean of two positive definite matrices |
| Corollary 5 | **VALID** (complete proof, with the fact on bodies of revolution that the statements file allows) | Theorem 1 + Proposition 4 |

No correction of the statements is needed.

**Route for Theorem 1.** Let M and N be the surface area measures of K and ΠK, as measures on the projective plane and its dual. The equation says N = Φ(M) and Φ(N) = c²M, where Φ(M) is the image of |v×w|dM(v)dM(w) under (v,w) ↦ line through v and w. Choose three points with density |det| with respect to M³, or three lines with density |det| with respect to N³. A vertex has the same law in both random triangles, and so has a side. So every inequality "sides are more complicated than vertices" that holds for all M must be an equality. (1) Give atoms the value 0, non-atoms on charged lines the value 1, all other points the value 2. The sum over the sides is ≥ the sum over the vertices, with equality only in degenerate cases. This leaves prisms, purely atomic pairs (M,N), and pairs that charge no great circle. (2) For purely atomic pairs use the Shannon entropy (Theorem 3), after a proof that it is finite. (3) In the last case the supports form a closed subplane, hence they are everything, and strict convexity and smoothness follow.

Remarks:

- Theorem 1 is sharp: every prism satisfies Π²K = cK for some c > 0 (Section 9). For polytopes Theorem 1 is the three-dimensional case of a theorem of W. Weil (Section 12).
- In Corollary 2 the matrix T disappears: ΠK = TK implies Π²K = |det T|·K, so Theorem 1 applies to K itself. Proposition 4 is not needed for it.
- In Theorem 3 the hypothesis H(X) < ∞ is needed only for the equality case: if H(X) = ∞, then H(side) = ∞ too (Section 4). For the solutions in Theorem 1 the finiteness of the entropy is not obvious; it is proved in Lemma 6.

## 1. Conventions and imported facts

**Projective notation.** P² is the set of pairs {±v}, v ∈ S²; its elements are called *points*. A *line* is a great circle, i.e. a plane ℓ through 0; it is identified with its unit normal ±n_ℓ. So the set P²* of lines is a second copy of P². For points x, y, z and lines ℓ, k the numbers |x×y|, |det(x,y,z)|, |x·ℓ| := |x·n_ℓ|, |ℓ×k| := |n_ℓ×n_k| are well defined. x ∈ ℓ means |x·ℓ| = 0. For x ≠ y let x∨y be the line through x and y (normal ±(x×y)/|x×y|); for ℓ ≠ k let ℓ∧k be their common point. For a point z the pencil of z is the set z* of all lines through z; it is a "line" of P²*. All notions below are used for P² and for P²*, with ∨ and ∧ exchanged. The following identities hold:

(1.1) |det(x,y,z)| = |x×y|·|(x∨y)·z| for x ≠ y;
(1.2) |(x∨y)×(x∨z)| = |det(x,y,z)|/(|x×y||x×z|) ≥ |det(x,y,z)| for non-collinear x, y, z;
(1.3) |ℓ×(x∨y)| = |ℓ·y|/|x×y| ≥ |ℓ·y| for x ∈ ℓ, y ∉ ℓ.

((1.2): (x×y)×(x×z) = det(x,y,z)x. (1.3): n_ℓ×(x×y) = (n_ℓ·y)x − (n_ℓ·x)y = (n_ℓ·y)x.)

A set in P² is *degenerate* if it is contained in ℓ∪{x} for some line ℓ and some point x. A measure is *degenerate* if it is concentrated on a degenerate set.

**Imported facts** (standard; see R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*).
(M1) If K_i → K in the Hausdorff metric and K has interior points, then S_{K_i} → S_K weakly.
(M2) Minkowski's theorem in R^d, d ≥ 2: a finite even Borel measure on S^{d−1} that is not concentrated on a great subsphere is S_L for some convex body L with L = −L; and S_K = S_L for convex bodies with interior points implies that K is a translate of L.
(M3) Minkowski's first inequality: for convex bodies K, L ⊂ R^d, V₁(K,L) := (1/d)∫h_L dS_K satisfies V₁(K,L)^d ≥ |K|^{d−1}|L|, with equality if and only if K and L are homothetic.
(M4) Π(AK) = |det A|·A^{−t}ΠK for A ∈ GL(d). (Proof: h_{ΠK}(z) = |z|·|K|z^⊥| = |K+[0,z]| − |K| for every vector z. So h_{Π(AK)}(z) = |det A|(|K+[0,A^{−1}z]| − |K|) = |det A|·h_{ΠK}(A^{−1}z).)

**Zonoids.** For a finite Borel measure μ on P² let Φ(μ) be the measure on P²* that is the image of the measure |v×w|dμ(v)dμ(w) on {v ≠ w} under (v,w) ↦ v∨w.

**Lemma 1.** Let μ be a finite Borel measure on P² that is not concentrated on a line, and let Z be the convex body with h_Z(u) = ½∫|u·v|dμ(v). Then the image of S_Z in P²* (under n ↦ {±n}) is Φ(μ).

*Proof.* Let μ = Σc_iδ_{w_i} be a finite sum with different points w_i. Then Z = Σ_i[−½c_iw_i, ½c_iw_i]. The face of Z with outer normal n is a translate of the sum of the segments with w_i ⊥ n, and its area is Σc_ic_j|w_i×w_j| over the pairs i < j with w_i, w_j ⊥ n. The faces with normals n and −n together have the area Σ_{i≠j}c_ic_j|w_i×w_j| (ordered pairs in n^⊥), which is Φ(μ)({n}). In general choose measures μ_k with finite support and μ_k → μ weakly, and let Z_k be their bodies. The support functions converge pointwise, hence uniformly on S², so Z_k → Z and S_{Z_k} → S_Z weakly by (M1). For continuous f on P²* the function (v,w) ↦ |v×w|f(v∨w), extended by 0 to v = w, is continuous on P²×P². So Φ(μ_k) → Φ(μ) weakly. ∎

## 2. The two measures and the two random triangles

Let K ⊂ R³ be a convex body with Π²K = cK, c > 0. A projection body is symmetric about 0, so K = −K, and 0 is an interior point of K and of ΠK. Let M be the image of S_K in P², and N the image of S_{ΠK} in P²*. By Lemma 1 (applied to ΠK and to Π²K = cK) and S_{cK} = c²S_K,

(2.1) h_{ΠK}(u) = ½∫|u·v|dM(v), N = Φ(M), c·h_K(u) = ½∫|u·n|dN(n), Φ(N) = c²M.

M is not concentrated on a line u^⊥, because otherwise h_{ΠK}(u) = 0; in the same way N is not concentrated on a pencil. (2.1) is symmetric: ΠK is also a solution, Π²(ΠK) = c²ΠK.

Let D = ∫∫∫|det(v₁,v₂,v₃)|dM³ > 0. By (1.1) and N = Φ(M), D = ∫∫|v·n|dM(v)dN(n). In the same way ∫∫∫|det(n₁,n₂,n₃)|dN³ = ∫∫|n·v|dN(n)dΦ(N)(v) = c²D. Let

  ℙ = the law of the random triple of points (v₁,v₂,v₃) with density |det(v₁,v₂,v₃)|/D with respect to M³;
  ℙ* = the law of the random triple of lines (n₁,n₂,n₃) with density |det(n₁,n₂,n₃)|/(c²D) with respect to N³;
  dm(v) = D^{−1}∫|v·n|dN(n)·dM(v) = (2c/D)h_K(v)dM(v), dm′(n) = D^{−1}∫|v·n|dM(v)·dN(n) = (2/D)h_{ΠK}(n)dN(n).

(m and m′ are the normalised cone-volume measures of K and ΠK.) The triples are almost surely not collinear, respectively not concurrent. Both laws are invariant under permutations.

**Lemma 2.** Under ℙ every v_i has the law m, and every v_i∨v_j (i ≠ j) has the law m′. Under ℙ* every n_i has the law m′, and every n_i∧n_j (i ≠ j) has the law m.

*Proof.* By (1.1), |det(v₁,v₂,v₃)| = |v₁×v₂||(v₁∨v₂)·v₃|. So the joint law of (v₁∨v₂, v₃) is D^{−1}|n·v|dΦ(M)(n)dM(v) = D^{−1}|n·v|dN(n)dM(v). Its marginals are m′ and m. In the same way the joint law of (n₁∧n₂, n₃) under ℙ* is (c²D)^{−1}|v·n|dΦ(N)(v)dN(n) = D^{−1}|v·n|dM(v)dN(n), with marginals m and m′. ∎

The functions h_K and h_{ΠK} are bounded from above and below by positive constants on S². So there are constants 0 < c₁ ≤ C₁ (depending on K) with

(2.2) c₁|x×y|dm(x)dm(y) ≤ (law of (v₁,v₂) under ℙ) ≤ C₁|x×y|dm(x)dm(y), and c₁|det(x,y,z)|dm³ ≤ ℙ ≤ C₁|det(x,y,z)|dm³,

because the density of (v₁,v₂) with respect to M² is D^{−1}|x×y|∫|(x∨y)·v|dM(v) = (2/D)|x×y|h_{ΠK}(x∨y). The same holds for ℙ*, N, m′. In particular, for different atoms x, y of M, and for different atoms ℓ, k of N,

(2.3) m′({x∨y}) ≥ c₁|x×y|m({x})m({y}), m({ℓ∧k}) ≥ c₁|ℓ×k|m′({ℓ})m′({k}).

**Lemma 3 (prisms).** For a solution K the following are equivalent: K is a prism; M is degenerate; N is degenerate.

*Proof.* If K = A(C×[−1,1]), then the outer normals of the lateral surface are orthogonal to Ae₃, and the two bases have the normals ±A^{−t}e₃. So M is degenerate.
Let M be degenerate: M is concentrated on u^⊥∪{x}. Then x ∉ u^⊥ and b := M({x}) > 0, because M is not concentrated on a line. Let ρ be the restriction of S_K to the circle S²∩u^⊥; it is even. It is not concentrated on a pair ±w, otherwise M would be concentrated on the line x∨w. By (M2) in the plane u^⊥ there is a convex body C₀ = −C₀ ⊂ u^⊥ with S_{C₀} = ρ. For s, t > 0 let K_{s,t} = {y ∈ R³ : y|u^⊥ ∈ sC₀, |y·x| ≤ t}. This is the image of C₀×[−1,1] under the linear bijection (y′,σ) ↦ sy′ + ((σt − sy′·x)/(u·x))u, so it is a prism. Its lateral surface consists of segments of length 2t/|u·x| parallel to u, and its two bases, with normals ±x, have the area s²|C₀|/|u·x|. So the surface area measure of K_{s,t} is (2ts/|u·x|)ρ on u^⊥ and s²|C₀|/|u·x| at each of ±x. Choose s and t so that this is S_K (that is, s²|C₀|/|u·x| = b/2 and 2ts = |u·x|). By (M2), K = K_{s,t}, since both bodies are symmetric about 0.
Let M be degenerate, concentrated on ℓ∪{x} with x ∉ ℓ. Then N = Φ(M) is concentrated on the lines x∨w (w ∈ ℓ) and ℓ, that is on x*∪{ℓ}. So N is degenerate. In the same way, if N is degenerate, then c²M = Φ(N) is degenerate. ∎

## 3. Closed configurations

**Lemma 4.** Let P ⊂ P² and 𝓛 ⊂ P²* be such that x∨y ∈ 𝓛 for all x ≠ y in P, and ℓ∧k ∈ P for all ℓ ≠ k in 𝓛. If P is not degenerate, then P is dense in P² and 𝓛 is dense in P²*.

*Proof.* *(i) P contains four points, no three of them collinear.* Two pairs of different points on two different lines, none of the four being the common point of the lines, always have this property (∗). As P is not contained in a line, there are non-collinear a, b, c ∈ P. If some point of P lies on none of the three lines a∨b, b∨c, c∨a, we are done. Otherwise P is contained in the union of these lines. As P ⊄ (a∨b)∪{c}, there is d ∈ P∖(a∨b) with d ≠ c; exchanging a and b if necessary we may assume d ∈ a∨c. Then d ≠ a, c. As P ⊄ (a∨c)∪{b}, there is e ∈ P∖(a∨c) with e ≠ b. If e ∈ a∨b, then e ≠ a, b, and (∗) applies to the pairs {b,e} ⊂ a∨b, {c,d} ⊂ a∨c. If e ∈ b∨c, then e ≠ b, c, and (∗) applies to {a,d} ⊂ a∨c, {b,e} ⊂ b∨c.

*(ii) Density.* The hypotheses and the claim are invariant under GL(3), and any four points as in (i) can be moved to any other four such points. So we may assume that P contains the points (0,0), (1,0), (0,1), (1,1) of the affine chart (s,t) ↦ [s:t:1]. Suppose that P contains the vertices of a square Q = [s,s+h]×[t,t+h]. The lines through its sides belong to 𝓛, so P contains the points at infinity e₁ = [1:0:0] and e₂ = [0:1:0] of the two directions; e₁∨e₂, the line at infinity, belongs to 𝓛. The diagonals of Q belong to 𝓛, so P contains the centre of Q and the points [1:1:0], [1:−1:0] of the line at infinity.
(a) The lines through the centre and e₁, respectively e₂, belong to 𝓛 and meet the sides of Q in their midpoints. So P contains the vertices of the four squares of side h/2 that form Q.
(b) The line through (s+h,t) and [1:1:0] belongs to 𝓛 and meets the upper side line at (s+2h,t+h); the vertical line through this point meets the lower side line at (s+2h,t). So P contains the vertices of Q+(h,0), and in the same way those of Q−(h,0) and Q±(0,h).
By (b) and (a), P contains all points with dyadic coordinates. So P is dense in P², and 𝓛, which contains all lines joining two points of P, is dense in P²*. ∎

## 4. Theorem 3

Identify the index j with the point w_j ∈ P², and let P = {w₁,w₂,…}. As the w_j are not in one plane, ℙ(X=x) > 0 for every x ∈ P. Write XY for X∨Y, etc. The law of (X,Y,Z) is invariant under permutations, and X, Y, Z are almost surely not collinear. For y ≠ z and ℓ = y∨z, (1.1) gives

  b_xb_yb_z|det(x,y,z)| = (b_x|x·ℓ|)·(b_yb_z|y×z|).

So (★): *conditionally on YZ, the point X and the pair (Y,Z) are independent.*

**The inequality.** Let H(X) < ∞. All random variables below are functions of (X,Y,Z), and H(X,Y,Z) ≤ 3H(X) < ∞; so all entropies are finite. We have

(4.1) H(X | XY) = H(Y | YZ) = H(Y | YZ, X) = H(XY | YZ, X).

The first equality holds because (X,XY) and (Y,YZ) have the same law, the second one by (★), the third one because for given X = x and YZ = ℓ, x ∉ ℓ, the map y ↦ x∨y is injective on ℓ. Hence

(4.2) H(XY) − H(X) = [H(X,XY) − H(X)] − [H(X,XY) − H(XY)] = H(XY | X) − H(X | XY) = H(XY | X) − H(XY | X, YZ) = I(XY; YZ | X) ≥ 0.

This is H(side) ≥ H(X).

**Equality, "if".** Let P ⊂ ℓ∪{x₀}, x₀ ∉ ℓ. Then exactly one of X, Y, Z is x₀. If X = x₀, then YZ = ℓ is constant. If X = x ∈ ℓ, then {Y,Z} = {x₀,z} with z ∈ ℓ; YZ = x₀∨z, and XY is x₀∨x or ℓ according to Y = x₀ or Z = x₀. By symmetry both cases have the conditional probability ½ for given X = x and z. So XY and YZ are independent for given X, and I(XY;YZ|X) = 0.

**Equality, "only if".** Suppose I(XY;YZ|X) = 0: for every x ∈ P, XY and YZ are independent for given X = x. Let 𝓛 = {y∨z : y ≠ z in P}. Put κ(x,k) = ℙ(XY = k | X = x) for x ∈ k ∈ 𝓛 and κ′(ℓ,y) = ℙ(Y = y | YZ = ℓ) for y ∈ P∩ℓ, ℓ ∈ 𝓛. These numbers are positive, and ℙ(X=x, YZ=ℓ) > 0 for x ∈ P∖ℓ. By the independence and by (★), for ℓ ∈ 𝓛, x ∈ P∖ℓ and every k ∈ 𝓛 with x ∈ k,

  κ(x,k) = ℙ(XY = k | X = x, YZ = ℓ) = ℙ(Y = k∧ℓ | X = x, YZ = ℓ) = ℙ(Y = k∧ℓ | YZ = ℓ).

As κ(x,k) > 0, this shows first that k∧ℓ ∈ P, and secondly

(4.3) κ′(ℓ,y) = κ(x,x∨y) for ℓ ∈ 𝓛, y ∈ P∩ℓ, x ∈ P∖ℓ.

If ℓ ≠ k are in 𝓛, then k contains two points of P, and one of them is not in ℓ; so k∧ℓ ∈ P. Hence P and 𝓛 satisfy the hypotheses of Lemma 4. Suppose that P is not degenerate. Then P is dense in P². Let ℓ ∈ 𝓛 and a ∈ P∖ℓ. The dense set P is not contained in finitely many lines through a, so there are infinitely many lines a∨w ∈ 𝓛, w ∈ P; they meet ℓ in different points of P. So P∩ℓ is infinite.
Let y ≠ y′ in P∩ℓ. Choose x ∈ P∩ℓ different from y, y′, and lines k ∋ y, k′ ∋ y′ in 𝓛 different from ℓ. Then x ∉ k, k′, and (4.3) gives κ′(k,y) = κ(x,ℓ) = κ′(k′,y′). Choose u ∈ P∖(ℓ∪k), which exists by density. By (4.3), κ′(ℓ,y) = κ(u,u∨y) = κ′(k,y); in the same way κ′(ℓ,y′) = κ′(k′,y′). So κ′(ℓ,y) = κ′(ℓ,y′). Thus the infinitely many numbers κ′(ℓ,y), y ∈ P∩ℓ, are positive, all equal, and have the sum 1. This is a contradiction. So P is degenerate: all w_j except one lie in one plane. **Theorem 3 is valid.** ∎

*Remark.* If H(X) = ∞, then H(side) = ∞, because X = XY∧XZ and so H(X) ≤ H(XY) + H(XZ) = 2H(side).

*Remark.* For a finite set P one can use the Sylvester–Gallai theorem in the equality case. For infinite sets it fails (P²(ℚ) is a closed configuration), and the weights have to be used, as above.

## 5. The type count

**Types.** Let M be a finite Borel measure on P², P the set of its atoms, and M′ = M − M|_P its non-atomic part. Let 𝓒 be the set of lines ℓ with M′(ℓ) > 0. Two different lines have only one common point, and it is M′-null; so ΣM′(ℓ) ≤ M′(P²) over ℓ ∈ 𝓒, and 𝓒 is countable. Define the *type* d(x) of a point: d(x) = 0 if x ∈ P; d(x) = 1 if x ∉ P and x lies on a line of 𝓒; d(x) = 2 otherwise. For M′-almost every x of type 1 there is exactly one line of 𝓒 that contains x; it is denoted by ℓ(x). M′({z}) = 0 for every point z. The set of points of type 2 on any given line is M-null. The type d(ℓ) ∈ {0,1,2} of a line ℓ is defined in the same way from N (atoms of N; non-atoms on a pencil z* with N′(z*) > 0; the rest).

**Lemma 5a.** Let N = Φ(M). For M⊗M-almost every (x,y) with x ≠ y:

| d(x), d(y) | d(x∨y) | e(x,y) := d(x∨y) − ½(d(x)+d(y)) |
|---|---|---|
| 0, 0 | 0 | 0 |
| 0, 1 | 0 if x ∈ ℓ(y), 1 if x ∉ ℓ(y) | −½ if x ∈ ℓ(y), +½ if x ∉ ℓ(y) |
| 0, 2 | 1 | 0 |
| 1, 1 | 0 if ℓ(x) = ℓ(y), 2 if ℓ(x) ≠ ℓ(y) | −1 if ℓ(x) = ℓ(y), +1 if ℓ(x) ≠ ℓ(y) |
| 1, 2 | 2 | +½ |
| 2, 2 | 2 | 0 |

*Proof.* For a Borel set B of pairs x ≠ y let λ_B be the image of 1_B|x×y|M⊗M under ∨. Then λ_B ≤ N. (α) If λ_B has no atoms, then λ_B ≤ N′, because the set of atoms of N is countable. (β) If λ_B(z*) = 0 for every point z, then λ_B-almost every line has type 2, because the lines of types 0 and 1 are contained in a countable union of pencils.
*Types 0,0.* N({x∨y}) ≥ |x×y|M({x})M({y}) > 0.
*Types 0,1 with x ∈ ℓ(y) = ℓ.* N({ℓ}) ≥ M({x})∫_ℓ|x×w|dM′(w) > 0.
*Types 1,1 with ℓ(x) = ℓ(y) = ℓ.* N({ℓ}) ≥ ∫∫_{ℓ×ℓ}|w×w′|dM′dM′ > 0, since M′ has no atoms.
*Types 0,1 with x ∉ ℓ(y), and types 0,2.* Fix the atom x, and let B be the set of pairs (x,y) with y of the type in question. λ_B is concentrated on the pencil x*. For a line k ∋ x, the set of admissible y ∈ k is contained in the countable set of the points k∧ℓ, ℓ ∈ 𝓒, x ∉ ℓ (first case), or is M-null (second case). So λ_B has no atoms, and λ_B ≤ N′|_{x*} by (α). So if λ_B ≠ 0, then N′(x*) > 0, and λ_B-almost every line is a non-atom in x*, i.e. of type 1.
*Types 1,1 with ℓ(x) ≠ ℓ(y), types 1,2 and types 2,2.* Fix a point z. We show λ_B(z*) = 0; then (β) gives the claim. The points x = z are a null set, because x is not an atom. For x ≠ z, z ∈ x∨y means y ∈ x∨z. If y has type 2, the set of these y is null. If x and y have type 1 and ℓ(x) ≠ ℓ(y): if x∨z ∉ 𝓒, then M′(x∨z) = 0; if x∨z ∈ 𝓒, then x∨z = ℓ(x) for almost every x, and y ∈ ℓ(x), ℓ(y) ≠ ℓ(x) is possible only for y on two lines of 𝓒, a null set. ∎

**Lemma 5b.** Let N = Φ(M). For M³-almost every non-collinear triple (x,y,z), T := d(x∨y)+d(y∨z)+d(z∨x) − d(x) − d(y) − d(z) ≥ 0. If moreover d(x) = 1 and y, z ∉ ℓ(x), then T ≥ 1.

*Proof.* T = e(x,y)+e(y,z)+e(z,x). *Case 1: two of the points, say x and y, have type 1 and ℓ(x) = ℓ(y) = ℓ.* Then z ∉ ℓ, so e(x,z), e(y,z) ≥ ½ and T ≥ −1+½+½ = 0. *Case 2: not Case 1, and one of the points, say x, has type 0, another one, y, has type 1, and x ∈ ℓ(y).* Then z ∉ ℓ(y). If z has type 0 or 2, then e(y,z) = ½, e(x,z) = 0 and T = 0. If z has type 1, then ℓ(z) ≠ ℓ(y), e(y,z) = 1, e(x,z) ≥ −½ and T ≥ 0. *Case 3: otherwise* no term is negative.
Let d(x) = 1 and y, z ∉ ℓ(x). Then e(x,y) = 1 if d(y) = 1, and e(x,y) = ½ otherwise; the same for z. If neither y nor z has type 1, then e(y,z) = 0 and T = 1. If exactly one of them has type 1, then e(y,z) ≥ −½ and T ≥ 1+½−½ = 1. If both have type 1, then e(y,z) ≥ −1 and T ≥ 1+1−1 = 1. ∎

**Proposition 5.** Let Π²K = cK, and let K be not a prism. Then either M and N are both purely atomic, or M vanishes on every line and N vanishes on every pencil (i.e. S_K and S_{ΠK} vanish on every great circle).

*Proof.* By Lemma 5b and Lemma 2, 0 ≤ E_ℙ[T] = 3(∫d dm′ − ∫d dm). Lemmas 5a and 5b hold also for N in place of M, since Φ(N) = c²M has the same types as M. So with ℙ* we get 0 ≤ 3(∫d dm − ∫d dm′). Hence T = 0 ℙ-almost surely, and the same holds for the dual quantity under ℙ*.
*There are no points of type 1.* Suppose ℓ ∈ 𝓒. By Lemma 5b, ℙ(v₁ ∈ ℓ, d(v₁) = 1, v₂ ∉ ℓ, v₃ ∉ ℓ) = 0. So for M⊗M-almost every pair (y,z) of points outside ℓ, det(x,y,z) = 0 for M′-almost every x ∈ ℓ. As M′|_ℓ ≠ 0 has no atoms, this holds for two different points x, x′ ∈ ℓ. If y ≠ z, then x, x′ ∈ y∨z, so y∨z = ℓ, a contradiction. So y = z for almost every such pair, and M restricted to P²∖ℓ is concentrated on one point. So M is degenerate, and K is a prism by Lemma 3, a contradiction. In the same way there are no lines of type 1.
*No mixture of types 0 and 2.* If M gave positive mass to both types 0 and 2, then by (2.2) ℙ(d(v₁) = 0, d(v₂) = 2) > 0, and by Lemma 5a v₁∨v₂ would have type 1 on this event. So M is purely atomic, and then N = Φ(M) is purely atomic; or M-almost every point has type 2, and then N-almost every line has type 2 by Lemma 5a. A measure for which almost every point has type 2 vanishes on every line. ∎

## 6. The purely atomic case

In this section Π²K = cK, M and N are purely atomic, and K is not a prism. We derive a contradiction. Let P and 𝓛 be the sets of atoms of M and N. By (2.3), P and 𝓛 satisfy the hypotheses of Lemma 4; P is not degenerate by Lemma 3. So P is dense in P² and 𝓛 is dense in P²*. Put

  p_x = m({x}), q_ℓ = m′({ℓ}), α(x) = log(1/p_x) ≥ 0, γ(ℓ) = log(1/q_ℓ) ≥ 0.

**Lemma 6.** Σ_xp_xα(x) < ∞ and Σ_ℓq_ℓγ(ℓ) < ∞.

*Proof.* Let t_n(s) = min(s,n), A(n) = Σ_xp_xt_n(α(x)), B(n) = Σ_ℓq_ℓt_n(γ(ℓ)). Note t_n(s+s′) ≤ t_n(s)+t_n(s′) and t_n(s) ≤ s for s, s′ ≥ 0. C denotes constants that do not depend on n. By (2.3), with C₂ = log⁺(1/c₁),

(6.1) γ(x∨y) ≤ α(x)+α(y)+log(1/|x×y|)+C₂, α(ℓ∧k) ≤ γ(ℓ)+γ(k)+log(1/|ℓ×k|)+C₂.

By (2.2) and s·log(1/s) ≤ 1/e for 0 < s ≤ 1, the expectations of log(1/|v₁×v₂|) and log(1/|det(v₁,v₂,v₃)|) under ℙ and of log(1/|n₁×n₂|) and log(1/|det(n₁,n₂,n₃)|) under ℙ* are finite.

*Step 1.* B(n) = E_ℙ[t_n(γ(v₁∨v₂))] ≤ 2A(n)+C by (6.1) and Lemma 2; in the same way A(n) ≤ 2B(n)+C.

*Step 2. Most of A(n) comes from finitely many lines.* Let 𝓕 ⊂ 𝓛 be a finite set with m′(𝓛∖𝓕) ≤ 1/(16C₁), and let P_𝓕 be the set of points of P that lie on a line of 𝓕. If n₁∧n₂ ∉ P_𝓕, then n₁, n₂ ∉ 𝓕. So by Lemma 2, (6.1) and (2.2),

  Σ_{x∉P_𝓕}p_xt_n(α(x)) = E_ℙ*[t_n(α(n₁∧n₂)); n₁∧n₂ ∉ P_𝓕] ≤ E_ℙ*[t_n(γ(n₁))+t_n(γ(n₂)); n₁,n₂ ∉ 𝓕] + C ≤ 2C₁m′(𝓛∖𝓕)B(n)+C ≤ B(n)/8+C ≤ A(n)/4+C.

Hence Σ_{x∈P_𝓕}p_xt_n(α(x)) ≥ ¾A(n) − C. The set 𝓕 is fixed from now on.

*Step 3. The number δ.* For ℓ ∈ 𝓕 let f_ℓ(x) = ∫∫_{y,z∉ℓ}|det(x,y,z)|dm(y)dm(z), x ∈ ℓ. This is a continuous function on the compact set ℓ. If f_ℓ(x) = 0, then x, y, z are collinear for all y, z ∈ P∖ℓ, so P∖ℓ is contained in a line through x, and P is contained in two lines; this is impossible because P is dense. So f_ℓ > 0, and by (2.2) there is δ ∈ (0,1] such that ℙ(v₂ ∉ ℓ, v₃ ∉ ℓ | v₁ = x) ≥ 2δ for all ℓ ∈ 𝓕 and all x ∈ P∩ℓ.

*Step 4. B(n) ≥ (1+δ/2)A(n) − C.* Let G ⊂ P be a finite set with m(P∖G) ≤ δ/(16C₁). By (2.2), ℙ(v₂ ∉ G or v₃ ∉ G | v₁ = x) ≤ δ/8 for every x ∈ P. Let U = {v₁ ∉ G, v₂ ∈ G, v₃ ∈ G} and W = t_n(γ(v₁∨v₂))+t_n(γ(v₁∨v₃)). The event U and the two events obtained from it by exchanging v₁ with v₂, respectively with v₃, are disjoint. So by Lemma 2 and the symmetry of ℙ

  3B(n) = E_ℙ[t_n(γ(v₁∨v₂))+t_n(γ(v₁∨v₃))+t_n(γ(v₂∨v₃))] ≥ 3E_ℙ[1_U W].

On U, v₁ = (v₁∨v₂)∧(v₁∨v₃), and (6.1) and (1.2) give

  t_n(α(v₁)) ≤ W + log(1/|det(v₁,v₂,v₃)|) + C₂.

For x ∈ P_𝓕 choose ℓ(x) ∈ 𝓕 with x ∈ ℓ(x), and let U′ = U∩{v₁ ∈ P_𝓕, v₂ ∉ ℓ(v₁), v₃ ∉ ℓ(v₁)}. On U′, v₁ = ℓ(v₁)∧(v₁∨v₂), and (6.1) and (1.3) give

  α(v₁) ≤ γ(ℓ(v₁)) + γ(v₁∨v₂) + log(1/|ℓ(v₁)·v₂|) + C₂ ≤ γ(v₁∨v₂) + C,

because ℓ(v₁) ∈ 𝓕 and v₂ ∈ G∖ℓ(v₁), and there are only finitely many such pairs. The same holds for v₃. So W ≥ 2t_n(α(v₁)) − C on U′. Altogether

  B(n) ≥ E_ℙ[1_U t_n(α(v₁))] + E_ℙ[1_{U′}t_n(α(v₁))] − C.

The first term is ≥ Σ_{x∉G}p_xt_n(α(x)) − (δ/8)A(n) ≥ (1−δ/8)A(n) − C. For x ∈ P_𝓕∖G the conditional probability of U′ for given v₁ = x is ≥ 2δ−δ/8 ≥ δ, so by Step 2 the second term is ≥ δΣ_{x∈P_𝓕∖G}p_xt_n(α(x)) ≥ δ(¾A(n) − C) − C. The sum is ≥ (1+δ/2)A(n) − C.

*Step 5.* The first half of Step 4 (without U′) holds with points and lines exchanged: with a finite set G* ⊂ 𝓛 such that m′(𝓛∖G*) ≤ δ/(16C₁) it gives A(n) ≥ (1−δ/8)B(n) − C. So B(n) ≥ (1+δ/2)(1−δ/8)B(n) − C ≥ (1+δ/4)B(n) − C, and B(n) ≤ C for all n. By Step 1, A(n) ≤ C. Let n → ∞. ∎

**End of the atomic case.** Apply Theorem 3 to the unit vectors representing the points of P with the weights b_x = M({x}). They are pairwise non-parallel, not all in one plane, and Σb_x < ∞. The random triple of Theorem 3 has the law ℙ; by Lemma 2 its point X has the law m and its side has the law m′. As H(m) = Σp_xα(x) < ∞ by Lemma 6, H(m′) ≥ H(m). Now apply Theorem 3 to the unit normals of the lines in 𝓛 with the weights N({ℓ}). The random triple has the law ℙ*, its point has the law m′, and its side (the plane spanned by n₁ and n₂, that is, the point n₁∧n₂) has the law m. So H(m) ≥ H(m′). Hence equality holds in the first application, and P is degenerate. This contradicts Lemma 3. So **the purely atomic case is possible only for prisms.**

## 7. The case without charged great circles

**Lemma 7.** Let Π²K = cK, let M vanish on every line and N on every pencil. Then supp S_K = supp S_{ΠK} = S², and K and ΠK are strictly convex and smooth.

*Proof.* *Strict convexity.* Suppose the boundary of K contains a segment [y,y+w], w ≠ 0. A support plane of K at its midpoint contains the segment; let u be its outer unit normal, so h_K(u) = u·y and u·w = 0. For t > 0, h_K(u+tw) ≥ (u+tw)·(y+w) = h_K(u)+t(y·w)+t|w|² and h_K(u−tw) ≥ (u−tw)·y = h_K(u) − t(y·w). So h_K(u+tw)+h_K(u−tw)−2h_K(u) ≥ t|w|². By (2.1) the left side is (1/2c)∫(|n·u+tn·w|+|n·u−tn·w|−2|n·u|)dN(n). The integrand is 0 if |n·u| ≥ t|w|, and it is ≤ 2t|w| always. So the left side is ≤ (t|w|/c)·N{n : |n·u| < t|w|} = o(t) as t → 0, because N{n : n·u = 0} = 0. This is a contradiction. The same proof with M in place of N shows that ΠK is strictly convex.
*Supports.* Let 𝒮 = supp M ⊂ P² and 𝒮* = supp N ⊂ P²*. If x ≠ y are in 𝒮 and V is a neighbourhood of x∨y, there are disjoint neighbourhoods V₁ of x and V₂ of y with v∨w ∈ V for v ∈ V₁, w ∈ V₂; so N(V) ≥ ∫∫_{V₁×V₂}|v×w|dM dM > 0. Hence x∨y ∈ 𝒮*. In the same way ℓ∧k ∈ 𝒮 for ℓ ≠ k in 𝒮*. 𝒮 is not degenerate, because M vanishes on every line and on every point. By Lemma 4, 𝒮 and 𝒮* are dense. They are closed, so 𝒮 = P² and 𝒮* = P²*. As S_K and S_{ΠK} are even, their supports are S².
*Smoothness.* Suppose that K has two different outer unit normals u₁, u₂ at a boundary point y. Then u₁ ≠ −u₂, and h_K(u₁)+h_K(u₂) = y·(u₁+u₂) ≤ h_K(u₁+u₂) ≤ h_K(u₁)+h_K(u₂). By (2.1), ∫(|n·u₁|+|n·u₂|−|n·(u₁+u₂)|)dN(n) = 0. The integrand is continuous, ≥ 0, and positive on the open set {n : (n·u₁)(n·u₂) < 0}, which is not empty. This contradicts supp N = P²*. The same proof with M shows that ΠK is smooth. ∎

## 8. Proof of Theorem 1

A prism is not strictly convex; so (a) and (b) exclude each other. Let Π²K = cK, and let K be not a prism. By Proposition 5 and Section 6, S_K and S_{ΠK} vanish on every great circle. By Lemma 7, (b) holds. **Theorem 1 is valid.** ∎

## 9. Corollary 2, Proposition 4, Corollary 5

**Lemma 8.** Let K ⊂ R^d, d ≥ 2, be a convex body and T ∈ GL(d) with ΠK = TK. Then K = −K, Π²K = |det T|·K, and T^{−t}TK = K.

*Proof.* K = T^{−1}ΠK is symmetric about 0. For convex bodies K, L, Fubini's theorem gives V₁(K,ΠL) = (1/2d)∫∫|u·v|dS_L(v)dS_K(u) = V₁(L,ΠK). With L = ΠK: V₁(K,Π²K) = V₁(ΠK,ΠK) = |ΠK|. So (M3) gives |ΠK|^d ≥ |K|^{d−1}|Π²K|, with equality only if K and Π²K are homothetic. By (M4), Π²K = Π(TK) = |det T|T^{−t}ΠK = |det T|T^{−t}TK. So |ΠK| = |det T||K| and |Π²K| = |det T|^d|K|, and equality holds. Hence Π²K = cK+a; both bodies are symmetric about 0, so a = 0, and comparing volumes c = |det T|. Then |det T|T^{−t}TK = |det T|K. ∎

**Corollary 2 is valid:** by Lemma 8, ΠK = TK implies Π²K = |det T|·K, and Theorem 1 applies to K. (Conversely Π²K = cK does not say that ΠK is a linear image of K.)

**Proof of Proposition 4.** Let ΠK = TK and R := T^{−t}T; by Lemma 8, RK = K.
*Geometric means.* For positive definite symmetric matrices A, B the equation XA^{−1}X = B has exactly one positive definite solution, X = A^{1/2}(A^{−1/2}BA^{−1/2})^{1/2}A^{1/2} =: A#B, because it is equivalent to (A^{−1/2}XA^{−1/2})² = A^{−1/2}BA^{−1/2}. From the uniqueness: A#B = B#A (XA^{−1}X = B implies XB^{−1}X = A); (A#B)^{−1} = A^{−1}#B^{−1}; and (Y^tAY)#(Y^tBY) = Y^t(A#B)Y for Y ∈ GL(d).
*The matrix Q.* Let Γ = ∫_K yy^t dy, a positive definite matrix. As RK = K and |det R| = 1, RΓR^t = Γ. Let Q₀ = Γ^{−1}; then R^tQ₀R = Q₀. For positive definite Q put τ(Q) = T^tQ^{−1}T. Then τ(τ(Q)) = T^t(T^tQ^{−1}T)^{−1}T = (T^tT^{−1})Q(T^{−t}T) = R^tQR. So τ(τ(Q₀)) = Q₀. Let Q = Q₀#τ(Q₀). By the rules above, τ(Q) = T^t(Q₀^{−1}#τ(Q₀)^{−1})T = τ(Q₀)#τ(τ(Q₀)) = τ(Q₀)#Q₀ = Q. That is

(9.1) T^tQ^{−1}T = Q.

*The normal form.* Let S = Q^{1/2}, K′ = SK, V = S^{−t}TS^{−1}, λ = |det S|. By (M4), ΠK′ = |det S|S^{−t}ΠK = λS^{−t}TK = λVK′. By (9.1), V^tV = S^{−t}T^tS^{−1}S^{−t}TS^{−1} = S^{−t}T^tQ^{−1}TS^{−1} = S^{−t}QS^{−1} = 1, so V is orthogonal. Finally V² = V^{−t}V = (ST^{−t}S^t)(S^{−t}TS^{−1}) = SRS^{−1}, so V²K′ = SRK = SK = K′. **Proposition 4 is valid.** ∎

**Proof of Corollary 5.** Let ΠK = TK in R³, and let K be neither an ellipsoid nor a prism. Take K′ = SK, λ, V from Proposition 4. K′ is not a prism and not an ellipsoid, K′ = −K′, and Π²K′ = Π(λVK′) = λ²VΠK′ = λ³V²K′ = λ³K′. By Theorem 1, K′ is strictly convex and smooth.
As −K′ = K′, we may replace V by −V; so let V = R_φ be a rotation about an axis. The group 𝒢 = {g ∈ O(3) : gK′ = K′} is closed and contains V² = R_{2φ}. We may also replace V by Vg with g ∈ 𝒢.
If φ/π is irrational, then the powers of R_{2φ} are dense in the group of all rotations about the axis, so K′ is a body of revolution. By the known fact K′ is an ellipsoid or a circular cylinder, i.e. an ellipsoid or a prism, a contradiction.
Let φ = πk/n with integers n ≥ 1, k, gcd(k,n) = 1. The powers of R_{2φ} = R_{2πk/n} are the rotations R_{2πj/n}, j ∈ ℤ. So R_{2π/n}K′ = K′, and V may be replaced by R_{πk/n+2πj/n} = R_{π(k+2j)/n} for every j. If k is even, take j = −k/2: ΠK′ = λK′, which is (i). If k is odd, take j = (1−k)/2: ΠK′ = λR_{π/n}K′ and R_{2π/n}K′ = K′, which is (ii). **Corollary 5 is valid.** ∎

**Every prism is a solution.** Let M = bδ_x+ρ with ρ on the line ℓ = x^⊥ (a right prism; the general case follows with (M4)). Then N = Φ(M) is a₀δ_ℓ plus the image of 2bρ under w ↦ x∨w, where a₀ = ∫∫|w×w′|dρdρ, and Φ(N) = 4b²a₀δ_x + 4a₀bρ = 4a₀b·M. So Π²K has the surface area measure c²S_K = S_{cK} with c² = 4a₀b, and Π²K = cK by (M2).

## 10. Tests on special cases

- *Ball.* M and N are multiples of the invariant measure; (b) holds.
- *Cube.* M has three atoms, any two of them on a line that does not contain the third one; P is degenerate, and the cube is a prism. In Theorem 3, H(X) = H(side) = log 3 for every choice of three independent vectors.
- *Prism over a smooth C.* M has the atom x and a non-atomic part on a line ℓ (type 1). The triples are (x,y,z) with y, z ∈ ℓ: T = d(x∨y)+d(x∨z)+d(ℓ) − 0 − 1 − 1 = 1+1+0−2 = 0, as it must be. So the mixed case (atoms together with a non-atomic part) really occurs, and the type count has to be sharp for it.
- *One atom and a diffuse part.* If M = bδ_x+M₀, where M₀ charges no line, then T = 0 for every triple. So the count for M alone does not exclude this case. It is excluded by the dual count: N then has lines of type 1 (those through x), and Lemma 5b for N gives T* ≥ 1 with positive probability, unless N is degenerate.
  *Second route for this case.* Let x be an atom of M such that almost surely x ∈ v₁∨v₂ only if v₁ = x or v₂ = x. Then m′(x*) = ℙ(x ∈ v₁∨v₂) = 2m({x}). But also m′(x*) = ℙ*(x ∈ n₁) = ℙ*(n₁∧n₂ = x) + ℙ*(n₁∧n₃ = x) + ℙ*(x ∈ n₁, x ∉ n₂, x ∉ n₃) = 2m({x}) + ℙ*(x ∈ n₁, x ∉ n₂, x ∉ n₃). So the last probability is 0. As m({x}) > 0 and Φ(N) = c²M, N charges x* and is not concentrated there on one line; so N is degenerate, as in the proof of Proposition 5, and K is a prism. This confirms the result without types and entropy.
- *Polytopes.* If P and 𝓛 are finite, the theorem of de Bruijn and Erdős gives |𝓛| ≥ |P| and |P| ≥ |𝓛|, and equality in the real projective plane holds only for near-pencils. This confirms Section 6 for finite sets without the weights. For finite sets Lemma 4 alone is enough, too: a finite P is not dense, so P is degenerate.
- *Closed infinite configurations.* The set P²(ℚ) with positive weights on all its points satisfies the incidence conditions x∨y ∈ 𝓛, ℓ∧k ∈ P. So combinatorial arguments alone cannot prove Theorem 1 for purely atomic measures. The entropy (the weights) is needed.
- *Four vectors in general position.* Theorem 3 gives H(side) > H(X); there are 6 sides and 4 points.

## 11. Numerical checks (evidence only; no proof depends on them)

1. *Theorem 3.* 1000 random configurations of at most 12 integer vectors (many collinear triples) with random weights, exact incidences, script below: |H(side) − H(X) − I(XY;YZ|X)| ≤ 1.3·10^{−15}; |H(side) − H(X)| ≤ 2.2·10^{−16} for the near-pencils; H(side) − H(X) ≥ 2.5·10^{−3} for the 854 other configurations. A second run with 1483 configurations and other weights gave the same picture (no negative case).
2. *Lemma 5b.* Enumeration of all combinations of types for three points and three charged lines (1262 cases): T ≥ 0 always, and min T = 1 when x has type 1 and y, z ∉ ℓ(x).
3. *Lemma 1 and (2.1).* For three random oblique prisms with a decagon as base, h_{Π²K}/h_K computed from Φ(M) is constant at six random directions (relative error 10^{−8}), and its square agrees with Φ(N)/M.
4. *Proposition 4.* For three random linear images of centrally symmetric hexagons in the plane, the matrix V from the proof satisfies V^tV = 1 and V² = −1 up to 2·10^{−15} (in the plane ΠK is 2K rotated by a right angle, for K = −K).

```python
import itertools as it, math, random
from collections import defaultdict as dd
cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def prim(v):
    g=math.gcd(*v); s=next(c for c in v if c); return tuple(c//g*(1 if s>0 else -1) for c in v)
H=lambda d:-sum(p*math.log(p) for p in d.values())
def test(P,b):                                    # returns H(side)-H(X) and I(XY;YZ|X)
    W={(x,y,z):b[x]*b[y]*b[z]*abs(dot(x,cr(y,z)))/math.sqrt(dot(x,x)*dot(y,y)*dot(z,z)) for x,y,z in it.permutations(P,3)}
    D=sum(W.values()); X,S,XS,XT,XST=(dd(float) for _ in range(5))
    for (x,y,z),w in W.items():
        if w: s,t=prim(cr(x,y)),prim(cr(y,z)); w/=D; X[x]+=w; S[s]+=w; XS[x,s]+=w; XT[x,t]+=w; XST[x,s,t]+=w
    return H(S)-H(X), H(XS)+H(XT)-H(X)-H(XST)
random.seed(7); gap,err,npc,cnt=[],0,0,0
while cnt<1000:
    R=random.choice([1,2,3]); P=sorted({prim(v) for v in (tuple(random.randint(-R,R) for _ in range(3)) for _ in range(random.randint(3,12))) if any(v)})
    lines={prim(cr(x,y)) for x,y in it.combinations(P,2)}; off=min((sum(dot(l,p)!=0 for p in P) for l in lines),default=0)
    if off==0: continue
    g,I=test(P,{p:math.exp(random.uniform(-5,0)) for p in P}); cnt+=1; err=max(err,abs(g-I))
    if off==1: npc=max(npc,abs(g))
    else: gap.append(g)
print(cnt,"configurations; max|gap-I| = %.1e; near-pencils: max|gap| = %.1e; others (%d): min gap = %.1e"%(err,npc,len(gap),min(gap)))
```

## 12. Literature (searched after the first version, 02:32–02:38 PT)

No text from a public copy of the repository was seen.

- *Theorem 1 for polytopes is known.* W. Weil, *Über die Projektionenkörper konvexer Polytope*, Arch. Math. 22 (1971), 664–672: a polytope K ⊂ R^d is homothetic to Π²K if and only if it is a direct sum of centrally symmetric polytopes of dimension at most 2 (quoted here from the papers below; the original was not consulted). For d = 3 these are the prisms over symmetric polygons. According to J. Bourgain and J. Lindenstrauss, *Projection bodies* (preprint 1988), the proof counts faces and uses arrangements of points and hyperplanes in projective space.
- *General bodies.* C. Saroglou and A. Zvavitch (arXiv:1511.03381) write that besides Weil's theorem no other description of the fixed points is known. Near the ball only ellipsoids occur among bodies with C² support function: M. N. Ivaki, Mathematika 64 (2018), 1–19 (arXiv:1610.03796); for general Minkowski valuations O. Ortega-Moreno and F. E. Schuster (arXiv:2104.11552). C. Saroglou (arXiv:1409.4347): Π²K ⊂ 8|K|K for zonoids in R³, with equality only for symmetric cylinders. No result on solutions with faces or with atoms of S_K beyond polytopes was found, and nothing like Theorem 1, Corollary 2 or Corollary 5. (A preprint of August 2026, doi 10.5281/zenodo.21828434, announces the sharp lower bound of |ΠK|/|K|² in R³ with equality only for ellipsoids. Only its abstract was seen. Minimisers satisfy Π²K = cK, but a solution of Π²K = cK need not be a minimiser, as prisms show.)
- *Related equations.* Intersection bodies: E. Milman, S. Shabelman, A. Yehudayoff (arXiv:2408.08171), I²K = cK only for ellipsoids, n ≥ 3. That equation has no solutions of the kind of prisms, and the method (a continuous Steiner symmetrisation) is different.
- *Corollary 2, Proposition 4.* The inequality |Π²K||K|^{d−1} ≤ |ΠK|^d with its equality case is R. Schneider's class reduction (quoted in arXiv:1511.03381). With it, Corollary 2 is an immediate consequence of Theorem 1. The normal form of Proposition 4 was not found; its proof is elementary linear algebra.
- *Theorem 3.* The counting version is N. G. de Bruijn and P. Erdős, *On a combinatorial problem* (1948): n points, not all on a line, determine at least n lines, and in the real projective plane equality holds only if n−1 of the points are on a line. An entropy version with the weights b_xb_yb_z|det| was not found. The proof uses only that the weight factorises as (function of x and the line yz)·(function of y, z), and that two lines meet in one point.

**Literature verdict.** Theorem 1: known for polytopes (Weil 1971); the general case, Corollary 2, Corollary 5 and the entropy inequality of Theorem 3 were not found in print. The search was short (web and arXiv) and cannot exclude an unnoticed source.
