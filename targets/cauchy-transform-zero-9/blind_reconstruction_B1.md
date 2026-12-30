Curated by Paata Ivanisvili

# N054, Theorem B1 (embedding of planar flat surfaces with a half-turn): blind reconstruction

Started: 30 December 2026, 11:48 AM PT. Only input: EX/blind_inputs/n054_B1_blind_statements.md (md5 cb1049f6b847e58be49f629d8ad891e8). No other n054 file, no folder targets/cauchy-transform-zero-*, no sheet or paper of N054 and no report of others was opened.

**Verdict: PROVED (level 1, no hints).** The conventions (a)–(c) in Section 7 are the only interpretation of the statement that I had to make.

| Step | Content | Status |
|---|---|---|
| 0 | plan | done |
| 1 | area formula from (S2); no exceptional crossings (S3), (P) | PROVED |
| 2 | no folds; crossings and law of large numbers | PROVED |
| 3 | square-tiled surfaces, Koebe, normalization | PROVED |
| 4 | limit for a fixed set A of finite measure | PROVED |
| 5 | exhaustion A -> M, (E1), (E2) | PROVED |
| 6 | (E3), end of the proof | PROVED |

## 0. Plan

1. *Local area formula.* From (S2): for a.e. x the maps (s,t) -> psi_t phi_s x and (s,t) -> phi_s psi_t x carry ds dt to (number of preimages) dmu. The crossings that this formula does not see have probability 0; this uses (S3) and the finiteness in (P). (S1) is not needed.
2. *Random graphs.* Take independent random points x_1,…,x_n and y_1,…,y_n of a large set A of finite measure, the phi-segments of the x_i and the psi-segments of the y_j, |s|, |t| < 1. By (P) their images in X form a finite graph of genus 0. Averages over the crossings converge to integrals over M by the law of large numbers for two-sample U-statistics (only L^1 kernels are needed).
3. *Square-tiled surfaces.* Replace every crossing by a square of side w ~ 1/n, glue squares of consecutive crossings. This is a planar Riemann surface R_n; by Koebe there is an injective conformal map F_n: R_n -> S^2, normalized by a Moebius map (Hersch), with energy <= 4 pi.
4. *Limit.* The mean values of F_n over the squares, as functions of the crossing points, converge weakly to Z: M -> R^3, their difference quotients along rows and columns to Z_phi, Z_psi. The convergence is strong, because averaging along the two flows is an integral operator with an L^1 kernel. So |Z| = 1 and Z_psi = iZ_phi; the area inequality (E2) follows by lower semicontinuity.
5. *(E3).* A level set {Z = z} of positive measure would have an indicator function of energy 0 (logarithmic cut-off and (E2)), so it is invariant; connectedness and the normalization exclude this.

## 1. Area formula and crossings

**Conventions.** M is a standard Borel space, the flows and iota are Borel (after a null set has been changed; sets obtained by projections are universally measurable, and the data in (S) are taken measurably in x). |.| is Lebesgue measure. For x ∈ M: *row* of x = {φ_s x}, *column* of x = {ψ_t x}. A *crossing* of the φ-segment of x and the ψ-segment of y (length parameter l) is a pair (s,t) ∈ (-l,l)² with φ_s x = ψ_t y; its *point* is p = φ_s x.

**Lemma 1.1 (area formula).** *For a.e. x there is a null set S_0(x) ⊂ ℝ such that for all Borel g >= 0 and all intervals J, J'*
(1.1) ∫_J∫_{J'} g(ψ_tφ_s x)dt ds = ∫_M g(b)·#{(s,t) ∈ J×J' : s ∉ S_0(x), ψ_tφ_s x = b}dμ(b).
*The same holds for φ_sψ_t x with a null set T_0(x) of parameters t.*
*Proof.* Take l ∈ ℕ, ω = 1 and r_i = 2^{-i} < r_0 in (S), with the sets Σ_i; |(-l,l)∖Σ_i| <= r_i, so a.e. s lies in Σ_i for all large i. By (S2) (s,t) ↦ ψ_tφ_s x is injective and measure preserving on (I∩Σ_i)×(-r_i,r_i), |I| = δ. Since ψ_{t_0} is a bijection that preserves μ, this holds on (I∩Σ_i)×(t_0-r_i,t_0+r_i) for every t_0, too. Countably many such sets cover (-l,l)×ℝ up to a set S_0×ℝ, |S_0| = 0. Make them disjoint and add. ∎

(If the row of x is periodic, enlarge S_0(x) by the countably many translates, so that it depends only on the points of the row.) A crossing (s,t) of x and y with s ∈ S_0(x) is called *exceptional*, the others are *regular*; the point set {φ_s x : s ∈ S_0(x)} is a null set of the row, but its ψ-saturation could a priori have positive measure. *Proposition 1.2 excludes this; it is the only place where (S3) is used, and (S1) is not needed at all.*

**Proposition 1.2.** *For a.e. (x,y) ∈ M² and every l there are no exceptional crossings.*

(By the symmetry of (S) the same holds for t ∈ T_0(y).)

*Proof.* Fix l ∈ ℕ. For x ∈ M let W(x) = {φ_s x : s ∈ S_0(x), |s| < l/2} and V(x) = μ(ψ_{(0,1)}W(x)). If V = 0 a.e., then a.e. column does not meet W(x) (cover ℝ by unit intervals and use the invariance of μ), which is the claim for l/2. Suppose that V >= v > 0 on a set G of positive finite measure. We use (S) for 2l in place of l with ω → 0.

*(a) Regular crossings of neighbours.* Let x' be a point for which (S) holds with r. By (S2), (S3) for most (s',t') ∈ (-l,l)×(-r,r) (all but a set of measure Cωr) the point y = ψ_{t'}φ_{s'}x' lies on H, y = φ_{s}ψ_τ x' with |s-s'|, |t'-τ| <= ωr; (s',t') ↦ (s,τ) preserves the measure, and it is injective on pieces |s'-const| < δ. So for all (s,τ) ∈ (-l,l)×(-r,r) but a set of measure C(x')ωr the column of y = φ_sψ_τ x' has a regular crossing with the row of x' within time r from y. Put x = ψ_τ x', t = -τ. Since ψ_τ preserves μ, Fubini's theorem gives: *for a sequence r = r_j → 0 and a.e. x, for all (s,t) ∈ (-l,l)×(-r,r) but a set of measure o(r), the column of φ_s x has a regular crossing with the row of ψ_t x, at a time in (-r,r)* (in fact at the time -t', |-t'-t| <= ωr).

*(b) Exceptional crossings of neighbours.* Let x be a density point of G along its ψ-orbit. For most t ∈ (-r,r), t ∈ T and ψ_t x ∈ G. As W(ψ_t x) ⊂ H, (S3) gives μ(ψ_{(0,1)}(W(ψ_t x)∖P)) <= ωr < v/2. So ψ_{(0,1)}(W(ψ_t x)∩P) has measure >= v/2. It lies in ψ_{(-1,2)}{φ_s x : s ∈ A_t}, where A_t is the set of all s ∈ Σ for which the column of φ_s x meets W(ψ_t x) at a time in (-r,r). For A ⊂ Σ, μ(ψ_{(-1,2)}{φ_s x : s ∈ A}) <= 3|A|: this is (1.1), and for null sets A ⊂ Σ it follows from (S2), which says that images of null sets of (I∩Σ)×(-r,r) are null sets. So |A_t| >= v/6.

*(c) Quick returns.* By (a), (b), for most t ∈ (-r,r) and x' := ψ_t x there is a set of s of measure >= v/12 such that the column of φ_s x crosses the row segment of x' at a regular and at an exceptional point, both at times in (-r,r). Let 𝖠_r(x') be the set of all s' ∈ (-2l,2l) such that ψ_τφ_{s'}x' ∈ {φ_a x' : |a| < 2l} for some 0 < |τ| < 2r. The points ψ_{t''}φ_s x, |t''| < r, s in the set just found, have together measure >= 2r·v/12·c(x) (injectivity on pieces of length δ) and lie in {ψ_τφ_{s'}x' : s' ∈ 𝖠_r(x'), |τ| < 2r}; so |𝖠_r(x')| >= c(x)v/24. By Fubini there are c > 0 and a set of x' of measure >= c, for every r = r_j, with |𝖠_{r_j}(x')| >= c. Since 𝖠_r decreases with r, for a set of x' of positive measure the set 𝖠_0(x') = ∩_j𝖠_{r_j}(x') has positive measure. For s' ∈ 𝖠_0(x') the column of φ_{s'}x' meets the φ-segment of x' infinitely often in every time interval around 0. By (1.1) the points y = ψ_tφ_{s'}x', s' ∈ 𝖠_0(x'), |t| < l, form a set of positive measure, and their ψ-segments meet the φ-segment of x' in infinitely many points. This contradicts (P). ∎

**Lemma 1.3 (no folds).** *For a.e. x, iota x lies neither on the row nor on the column of x.*
*Proof.* Let N be the φ-invariant set of the x with iota x = φ_{a(x)}x for some a(x) (chosen measurably), and suppose μ(N) > 0. Take x ∈ N such that for most small t also ψ_t x ∈ N and |a(ψ_t x)-a(x)| < 1 (approximate continuity along a.e. orbit), and let a = a(x). By part (a) of the proof of Proposition 1.2, for most (σ,t), |σ| < 1+|a|, |t| < r, the column of φ_σ x meets the row of ψ_t x at a time t'' with |t''-t| <= ωr, at a bounded distance along the row. Apply iota: iota ψ_{t''}φ_σ x = ψ_{-t''}φ_{a-σ}x, and iota maps the row of ψ_t x ∈ N to itself. So the column of φ_{a-σ}x meets the row of ψ_t x at the time -t''. With s = a-σ: for most (s,t) the column of φ_s x meets a bounded segment of the row of ψ_t x at two times, one within ωr of t, the other within ωr of -t. These are quick returns for a set of positive measure, and as in part (c) this contradicts (P). The proof for ψ is the same. ∎

**Lengths.** Let P_φ(x) ∈ (0,∞] be the period of the φ-orbit of x (positive a.e., since by (S2) there are no fixed points; ∞ if the orbit is not periodic), and ℓ(x) = min{1,½P_φ(x)}; in the same way P_ψ, ℓ'(x) = min{1,½P_ψ(x)}. ℓ is constant along φ-orbits, ℓ' along ψ-orbits, both are iota-invariant. By Lemma 1.3 the images in X = M/iota of the segments
 *row arc* {φ_s x : |s| < ℓ(x)}, *column arc* {ψ_t x : |t| < ℓ'(x)}
are, for a.e. x, simple open arcs, parametrized injectively by s and t. From now on C(x,y) is the set of the crossings of the row arc of x with the column arc of y: (s,t), |s| < ℓ(x), |t| < ℓ'(y), φ_s x = ψ_t y.

## 2. Random crossings

**2.1. The weights.** Let A ⊂ M be measurable, iota-invariant, 0 < μ(A) < ∞, with P_φ, P_ψ >= ε_A > 0 on A. On M put
 𝖺(p) = |{s : |s| < ℓ(p), φ_{-s}p ∈ A}|/(2ℓ(p)), 𝖻(p) = |{t : |t| < ℓ'(p), ψ_{-t}p ∈ A}|/(2ℓ'(p)), both in [0,1].
Let 𝔛 = {ξ = (p,s,t) : p ∈ M, |s| < ℓ(p), |t| < ℓ'(p)} with the measure
 dm(ξ) = 1_A(φ_{-s}p)1_A(ψ_{-t}p)·ds/(2ℓ(p))·dt/(2ℓ'(p))·dμ(p).
Its image on M is 𝖺𝖻μ. A crossing (s,t) ∈ C(x,y) defines the point ξ = (φ_s x,s,t) of 𝔛.

**Lemma 2.1.** *For Borel G >= 0 on 𝔛:* ∬_{A×A}Σ_{(s,t)∈C(x,y)}G(φ_s x,s,t)/(4ℓ(x)ℓ'(y))dμ(x)dμ(y) = ∫_𝔛 G dm.
*Proof.* For fixed x integrate over y = ψ_{-t}φ_s x. By Proposition 1.2 all crossings are regular for a.e. y, so (1.1) gives ∫_{|s|<ℓ(x)}∫_{|t|<ℓ'}G·1_A(ψ_{-t}φ_s x)/(4ℓℓ')dtds. Integrate over x ∈ A and substitute p = φ_s x (φ_s preserves μ and ℓ). ∎

**2.2. The sample.** Let x_1,…,x_n, y_1,…,y_n be independent random points with the law μ|_A/μ(A); x_i^+ = x_i, x_i^- = iota x_i, y_j^± likewise. Let 𝒬 = 𝒬_n be the finite set of all crossings Q = (i,α,j,β,s,t), (s,t) ∈ C(x_i^α,y_j^β). Q has the point p(Q) = φ_s x_i^α ∈ M and ξ(Q) = (p(Q),s,t) ∈ 𝔛. *Row* i^α and *column* j^β get the thickness
 w_i = μ(A)/(4nℓ(x_i)), w'_j = μ(A)/(4nℓ'(y_j)), and w(Q) := w_iw'_j.
As P_φ, P_ψ >= ε_A, all these numbers lie between c/n and C/n (c, C depend on A). iota acts on 𝒬 without fixed points: (i,α,j,β,s,t) ↦ (i,-α,j,-β,-s,-t), p ↦ iota p. Since φ_s x = iota ψ_t y means φ_s x = ψ_{-t}iota y, *the classes 𝒬/iota are exactly the intersection points in X of the images of the row arcs of the x_i with the column arcs of the y_j.*

**Lemma 2.2 (law of large numbers).** *As n → ∞, in L¹ of the probability space:*
(2.1) Σ_Q w(Q)G(ξ(Q)) → ∫G dm for G ∈ L¹(𝔛,m);
(2.2) Σ_{Q,Q'}w(Q)w(Q')K(ξ(Q),ξ(Q')) → ∬K dm dm for K ∈ L¹(m⊗m), the sum over pairs with i ≠ i', j ≠ j';
(2.3) for a.e. fixed x ∈ A and bounded g: Σ_{j,β}Σ_{(s,t)∈C(x,y_j^β)}w'_jg(s) → ∫_{|s|<ℓ(x)}g(s)𝖻(φ_s x)ds; the same for columns with 𝖺.
*Proof.* All three are averages of an integrable function 𝒦 of k of the sample points over all choices of distinct indices. The expectation is computed with Lemma 2.1 (for (2.1): 4n² pairs (i^α,j^β), each with the expectation (4n²)^{-1}∫G dm by the choice of w_i, w'_j; A and μ are iota-invariant). If 𝒦 is bounded, the variance is O(1/n), because only pairs of index sets with a common index are correlated. In general approximate 𝒦 in L¹ by bounded functions; the error in L¹ is at most the L¹-distance. ∎
By (2.3), applied to finitely many intervals J, and since w'_j <= C/n: *for every η > 0 the probability that a row i^α is "η-regular", that is*
(2.4) |Σ_{Q in row i^α, s(Q)∈J}w'_{j(Q)}-∫_J𝖻(φ_s x_i^α)ds| <= η for all intervals J ⊂ (-ℓ,ℓ),
*tends to 1; the same for columns.* Because the convergence in (2.3) is in L¹ and the limits are bounded, we also have: *the expectation of Σ_Q w(Q) over the Q in rows or columns that are not η-regular tends to 0*; the same holds for the double sums that are used below (they are averages of functions of the sample that converge in L¹, for fixed x_i, to a bounded limit).

## 3. The planar surface R_n and its map into the sphere

**3.1. The surface.** By (P) for the 2n sample points and l = 1, for almost every sample the images in X of the row arcs of the x_i and the column arcs of the y_j form a finite graph Γ_n of genus 0 (a subgraph of the graph in (P); deleting edges does not increase the genus). Its crossing points are the classes v = {Q, iota Q}, Q ∈ 𝒬_n. For every v take an open rectangle of width w'_j (direction east) and height w_i (direction north), and for two consecutive crossings of a row arc (column arc) glue the open vertical (horizontal) sides that face each other; they have the same length w_i (w'_j). In X the directions are defined up to a rotation by π, which does not matter. The rectangles and the glued open sides form a Riemann surface R_n without boundary, flat and with finitely many components. R_n is a thickening of Γ_n (without the free ends) with the cyclic order east, north, west, south; so every component is homeomorphic to a subset of the sphere. I write Q also for the rectangle of v = {Q, iota Q}; ∂_1, ∂_2 are the derivatives in the directions of φ, ψ at p(Q). They change their sign if Q is replaced by iota Q.

**Lemma 3.1.** *There is an injective conformal, orientation preserving map F_n: R_n → S².*
*Proof.* Let R_c be a component. A row arc is not closed, so the first rectangle of a row in R_c has a free side. Glue one more rectangle to it; the larger surface is still planar, and by Koebe's theorem (every planar Riemann surface is biholomorphic to a domain of the sphere) it embeds into S². The image of R_c omits an open set, so after a Möbius map it lies in a given disc. Put the finitely many components into disjoint discs. ∎

**3.2. Normalization.** Fix an iota-invariant measurable θ: M → (0,1] with ∫θdμ < ∞. The image under F_n of the measure Σ_{v}θ(p(v))·(area on the rectangle v) is absolutely continuous on S², in particular without atoms. By the lemma of Hersch there is a Möbius map whose composition with F_n (again called F_n) satisfies
(3.1) Σ_{Q∈𝒬_n}θ(p(Q))∫_Q F_n = 0 ∈ ℝ³.

**3.3. The discrete functions.** For Q ∈ 𝒬_n let
 Z_n(Q) = w(Q)^{-1}∫_Q F_n, P_n(Q) = w(Q)^{-1}∫_Q ∂_1F_n ∈ ℝ³, e(Q) = ∫_Q|∂_1F_n|².
So Z_n(iota Q) = Z_n(Q), P_n(iota Q) = -P_n(Q). Since F_n is conformal and injective, ∂_2F_n = F_n×∂_1F_n (the complex structure of S² is v ↦ z×v), |∂_1F_n|² is the Jacobian, and for Borel h >= 0
(3.2) Σ_{Q∈𝒬_n}∫_Q h(F_n)|∂_1F_n|² <= 2∫_{S²}h dA; in particular Σ_Qe(Q) <= 8π.
(The factor 2: every rectangle belongs to two elements of 𝒬_n.) In the following C depends on A. By Poincaré's inequality on rectangles with sides between c/n and C/n
(3.3) Σ_Q∫_Q|F_n-Z_n(Q)|² <= Cn^{-2}, hence Σ_Qw(Q)(1-|Z_n(Q)|²) <= Cn^{-2}, because |F_n| = 1.
*Along a row* i^α put f = mean value of F_n over the vertical direction; f is absolutely continuous on the row strip, w'_{j(Q)}P_n(Q) is the integral of f' over the side of Q, and ∫_{side of Q}|f'| <= Ce(Q)^{1/2}. So for two crossings Q, Q' of the row with s(Q) < s(Q')
(3.4) Z_n(Q')-Z_n(Q) = Σ_{Q'' between}w'_{j(Q'')}P_n(Q'')+O(e(Q)^{1/2}+e(Q')^{1/2}),
(3.5) |Z_n(Q')-Z_n(Q)|² <= Cn·Λ·Σ_{Q''∈[Q,Q']}e(Q''), Λ = Σ_{Q''∈[Q,Q']}w'_{j(Q'')}.
The same holds along columns with ∂_2F_n and R_n(Q) := w(Q)^{-1}∫_Q∂_2F_n.

## 4. The limit n → ∞ for a fixed set A

**Proposition 4.1.** *Let A be as in 2.1 and M_A = {𝖺𝖻 > 0}. There are measurable Z: M_A → S², D: M_A → ℝ³ with Z·D = 0 and*
(i) Z∘iota = Z a.e.; ∫θZ𝖺𝖻dμ = 0;
(ii) *for a.e. x ∈ A there is an absolutely continuous function on (-ℓ(x),ℓ(x)) with the derivative (𝖻D)(φ_s x) (0 where 𝖻 = 0) that is equal to Z(φ_s x) for a.e. s with 𝖻(φ_s x) > 0; in the same way t ↦ Z(ψ_t x), |t| < ℓ'(x), with the derivative (𝖺 Z×D)(ψ_t x);*
(iii) ∫h(Z)|D|²𝖺𝖻dμ <= 2∫_{S²}h dA *for all Borel h >= 0.*

**4.0. Test functions.** m is a finite measure. Fix a countable family 𝒢 of bounded functions that is dense in L²(m), L¹(m⊗m) (finite sums of products) etc. and contains θ. By 2.2 there are a subsequence of n and a single sample sequence for which (P) holds and all the limits (2.1)–(2.4) hold for the countably many functions built from 𝒢 that are used below. *From now on this sample is fixed.* Everything below is for this subsequence or further ones. *Warning: the limit Z depends on the sample, so Z must not be evaluated at sample points; only functions of 𝒢 are.*

**4.1. Weak limits.** |Z_n| <= 1 and Σw(Q)|P_n(Q)|² <= Σe(Q) <= 8π, the same for R_n. With (2.1) for G² a subsequence satisfies, for all G ∈ 𝒢, Σ_Qw(Q)Z_n(Q)G(ξ(Q)) → ∫ZG dm, and in the same way P_n → P, R_n → R, with Z, P, R ∈ L²(𝔛,m;ℝ³), |Z| <= 1.

**4.2. |Z| = 1, and Z depends on p only.** For ξ = (p,s,t), ξ' = (p',s',t') and 0 < δ < 1 let
 K_δ(ξ,ξ') = #{(u,v) : |u|, |v| < δ, ψ_vφ_u p = p', |s+u| < ℓ(p), |t'-v| < ℓ'(p')}.
By (1.1) k_δ(ξ) := ∫K_δ(ξ,ξ')dm(ξ') <= 4δ², so K_δ ∈ L¹(m⊗m). K_δ(ξ(Q),ξ(Q')) is the number of the crossings Q_1 of the row of Q with the column of Q' that have a distance < δ from Q along the row and from Q' along the column. Consider
 S_n = Σ_{Q,Q'}w(Q)w(Q')K_δ(ξ(Q),ξ(Q'))|Z_n(Q)-Z_n(Q')|² (i ≠ i', j ≠ j').
*Upper bound.* |Z_n(Q)-Z_n(Q')|² <= 2|Z_n(Q)-Z_n(Q_1)|²+2|Z_n(Q_1)-Z_n(Q')|². Consider first the triples (Q,Q_1,Q') all of whose rows and columns are δ-regular. For given Q, Q_1 in a row i the sum of w_{i'} over Q' is <= 3δ, and by (3.5), Λ <= 4δ,
 Σ_{Q,Q_1}w_iw'_jw'_{j_1}|Z_n(Q)-Z_n(Q_1)|² <= Cδ·Σ_{Q''}e(Q'')Σ_{Q,Q_1 within δ of Q''}w'_jw'_{j_1} <= Cδ³Σ_{Q'' in row i}e(Q''),
as nw_i <= C. So these triples contribute at most 3δ·Cδ³·8π; the second difference is treated along columns. The other triples have together a weight that tends to 0 (last lines of 2.2), and |Z_n| <= 1. So limsup S_n <= Cδ⁴.
*Limit.* Expand |Z_n(Q)-Z_n(Q')|². By (2.2), (3.3) and the approximation of K_δ in L¹(m⊗m) by finite sums ΣG_a(ξ)H_a(ξ') of functions of 𝒢 (the error is controlled by (2.2) for |K_δ-ΣG_aH_a|, because |Z_n| <= 1), S_n → 2∬K_δ(1-Z(ξ)·Z(ξ'))dm dm. So
(4.1) ∬K_δ(ξ,ξ')(1-Z(ξ)·Z(ξ'))dm dm <= Cδ⁴ for (rational) δ ∈ (0,1).
Here 1-Z·Z' = ½(1-|Z|²)+½(1-|Z'|²)+½|Z-Z'|². As δ → 0, (4δ²)^{-1}k_δ(ξ) → (𝖺𝖻)(p) in L¹(m) (strong continuity of the flows in L¹), and 𝖺𝖻 > 0 m-a.e. So (4.1) gives |Z| = 1 m-a.e. For |s| < ℓ(p)-δ the mean value B_δ of Z(ξ') with the weight K_δ(ξ,ξ')dm(ξ') depends on p only, and ∫(4δ²)^{-1}k_δ|Z(ξ)-B_δ|²dm <= Cδ²; so Z(ξ) = Z(p). *Strong convergence:* for G ∈ 𝒢 (ℝ³-valued), by (2.1), (3.3)
(4.2) lim_nΣ_Qw(Q)|Z_n(Q)-G(ξ(Q))|² = ∫|Z-G|²dm, which is small for suitable G.

**4.3. R = Z×P and Z·P = 0.** R_n(Q) = w(Q)^{-1}∫_QF_n×∂_1F_n = Z_n(Q)×P_n(Q)+E(Q), Σw(Q)|E(Q)| <= Σ∫_Q|F_n-Z_n(Q)||∂_1F_n| <= C/n by (3.3). Test with G ∈ 𝒢, replace Z_n by a function G_1 ∈ 𝒢 with ‖Z-G_1‖_{L²(m)} <= ε by (4.2), let n → ∞, then ε → 0. The same with F_n·∂_1F_n = 0.

**4.4. The derivative along rows.** Let G = G(x,s,s') >= 0 be a bounded function from a countable determining family, zero unless |s|, |s'| < ℓ(x), s < s'. Multiply (3.4) by w_iw'_jw'_{j'}G(x_i^α,s(Q),s(Q')) and sum over all pairs Q, Q' of a row, s(Q) < s(Q'), and over the rows i^α that are η-regular, with η = η_n → 0 so slowly that the proportion of the other rows tends to 0.
*Left side.* Replace Z_n by a function G_1 ∈ 𝒢 of p with ‖Z-G_1‖ <= ε. The error is <= CΣ_Qw(Q)|Z_n(Q)-G_1(p(Q))| <= C(ε+o(1)), because Σ_Qw'_j <= 3 on a regular row. The law of large numbers for G(x,s,s')G_1(φ_s x), G(x,s,s')G_1(φ_{s'}x) and then ε → 0 give the limit
 ∫_A(dμ(x)/2ℓ(x))∬G(x,s,s')𝖻(φ_s x)𝖻(φ_{s'}x)[Z(φ_{s'}x)-Z(φ_s x)]ds ds'.
*Right side.* The error terms are <= CΣw(Q)e(Q)^{1/2} <= C(Σ_Qw(Q))^{1/2}(Σ_Qw(Q)e(Q))^{1/2} <= C/n. The main term is Σ_{Q''}w(Q'')P_n(Q'')Γ_n(Q''), where Γ_n(Q'') = Σ_{Q,Q' : s(Q)<s''<s(Q')}w'_jw'_{j'}G. For fixed x and s'' it converges in probability to Γ(x,s'') = ∬_{s<s''<s'}G𝖻(φ_s x)𝖻(φ_{s'}x)ds ds'; on regular rows Γ_n is bounded and |Γ_n(x,s''_1)-Γ_n(x,s''_2)| <= C(|s''_1-s''_2|+η), so the convergence is uniform in s'' except on a small proportion of the rows. Hence Σw(Q'')|Γ_n(Q'')-Γ(x_i^α,s'')|² → 0 over the regular rows, and the limit is ∫_𝔛P(ξ)Γ(φ_{-s}p,s)dm. With P^φ(p,s) := ∫_{|t|<ℓ'(p)}1_A(ψ_{-t}p)P(p,s,t)dt/(2ℓ'(p)) it equals ∫_A(dμ(x)/2ℓ(x))∫P^φ(φ_{s''}x,s'')Γ(x,s'')ds''.
Since G is arbitrary: *for a.e. x ∈ A and a.e. s < s' with 𝖻(φ_s x), 𝖻(φ_{s'}x) > 0*
(4.3) Z(φ_{s'}x)-Z(φ_s x) = ∫_s^{s'}P^φ(φ_{s''}x,s'')ds''.
So Z(φ_s x) agrees on {𝖻 > 0} with an absolutely continuous function with the derivative P^φ(φ_s x,s); P^φ = 0 where 𝖻 = 0. At a.e. point of {𝖻 > 0} this is the approximate derivative of Z along the φ-orbit, so P^φ(p,s) = Z_φ(p) does not depend on s. Put
 D(p) = (𝖺𝖻)^{-1}∬P(p,s,t)1_A(φ_{-s}p)1_A(ψ_{-t}p)ds dt/(4ℓ(p)ℓ'(p)).
Integrating Z_φ(p) = P^φ(p,s) over s with the weight 1_A(φ_{-s}p)/(2ℓ) we get 𝖺Z_φ = 𝖺𝖻D, that is Z_φ = 𝖻D on M_A. In the same way, with R = Z×P and since Z depends only on p, Z_ψ = 𝖺·Z×D. This is (ii); Z·D = 0 follows from 4.3.

**4.5. The remaining claims.** (i): Z_n(iota Q) = Z_n(Q) and ξ(iota Q) = (iota p,-s,-t) give Z∘iota = Z; (3.1), that is Σw(Q)θ(p(Q))Z_n(Q) = 0, gives ∫θZ dm = 0.
(iii): Let h >= 0 be bounded and uniformly continuous on ℝ³ and G ∈ 𝒢 with values in ℝ³. By (3.2) and |a|² >= 2a·b-|b|²
 2∫h dA >= Σ_Q∫_Qh(F_n)(2∂_1F_n·G(ξ(Q))-|G(ξ(Q))|²).
By (3.3), (4.2) F_n may be replaced in h(F_n) by G_1(ξ(Q)), ‖Z-G_1‖ <= ε, with an error that tends to 0 as n → ∞, ε → 0. In the limit 2∫h dA >= ∫h(Z)(2P·G-|G|²)dm. The supremum over G is ∫h(Z)|P|²dm, and by Jensen's inequality on the fibres of 𝔛 → M it is >= ∫h(Z)|D|²𝖺𝖻dμ. So the image of the measure |D|²𝖺𝖻μ under Z is <= 2dA on continuous functions, hence on all Borel functions h >= 0. ∎

## 5. Exhaustion of M: (E1) and (E2)

Choose iota-invariant sets A_1 ⊂ A_2 ⊂ … of finite positive measure with ∪A_k = M up to a null set and P_φ, P_ψ >= 1/k on A_k (possible, as the periods are positive a.e.). Let 𝖺_k, 𝖻_k, Z_k, D_k belong to A_k (Proposition 4.1, with the same θ); extend Z_k, D_k by a constant point of S² and by 0. For a.e. p, 𝖺_k(p) and 𝖻_k(p) increase to 1.

**5.1. Long paths.** (a) *For a.e. p and every u_0 there is k_0 such that for k >= k_0 there is an absolutely continuous function of u, |u| <= u_0, with the derivative (𝖻_kD_k)(φ_u p), which is equal to Z_k(φ_u p) for a.e. u with 𝖻_k(φ_u p) > 0; the measure of the other u tends to 0 as k → ∞.* Indeed, choose u_1,…,u_N such that the intervals u_i+(-½ℓ(p),½ℓ(p)) cover [-u_0,u_0] and φ_{u_i}p is a typical point of M; then φ_{u_i}p ∈ A_k for large k, and (ii) of Proposition 4.1 for x = φ_{u_i}p applies on the overlapping intervals (ℓ is constant on the orbit; on an overlap both functions are equal to Z_k on a set of positive measure and have the same derivative, so they agree). (b) u ↦ 𝖺_k(φ_u p) is continuous and increases to 1; by Dini's theorem 𝖺_k >= ½ on {φ_u p : |u| <= u_0} for k >= k_0(p,u_0). The same holds for ψ, with 𝖻_k >= ½ along {ψ_v p}.
By (iii), ∫𝖺_k𝖻_k|D_k|²dμ <= 8π. So with 1_k := 1_{𝖺_k≥1/2}, 1'_k := 1_{𝖻_k≥1/2}
(5.1) ∫1_k|𝖻_kD_k|²dμ <= 16π, ∫1'_k|𝖺_kZ_k×D_k|²dμ <= 16π.

**5.2. Strong convergence.** Let B ⊂ M have finite measure, 0 < δ < 1. For p ∈ B, |u|, |v| < δ outside of a set of measure o(1) (k → ∞), 5.1 gives |Z_k(p)-Z_k(φ_u p)|² <= δ∫_{-δ}^δ(1_k|𝖻_kD_k|²)(φ_a p)da and the analogous bound for Z_k(φ_u p)-Z_k(ψ_vφ_u p). Integrating over p and using (5.1) and the invariance of μ,
 limsup_k∫_B(4δ²)^{-1}∬_{|u|,|v|<δ}|Z_k(p)-Z_k(ψ_vφ_u p)|²du dv dμ(p) <= Cδ².
Let Z_k → Z weakly-* in L^∞(M;ℝ³) for a subsequence. By (1.1) the double average is an integral operator with the kernel κ_δ(p,p') = #{(u,v) : |u|,|v| < δ, ψ_vφ_u p = p'}/(4δ²), and ∫κ_δ(p,p')dμ(p') = 1; so κ_δ ∈ L¹(B×M), and by approximation with finite sums of products ∫_B∫κ_δZ_k(p)·Z_k(p') → ∫_B∫κ_δZ(p)·Z(p'). Since |Z_k| = 1 we get ∫_B∫κ_δ(1-Z(p)·Z(p'))dμdμ <= Cδ², hence ∫_B(1-|Z|²)dμ <= 2Cδ² for all δ. So |Z| = 1 a.e., Z_k → Z in L²(B), and for a further subsequence a.e. on M.

**5.3. (E1).** 1_k𝖻_kD_k is bounded in L²(M); let D be a weak limit. As |1_k1'_kD_k|² <= 4𝖺_k𝖻_k|D_k|², 𝖺_k, 𝖻_k → 1 boundedly a.e. and Z_k → Z boundedly a.e., 1_k1'_kD_k ⇀ D and 1'_k𝖺_kZ_k×D_k ⇀ Z×D (test with functions in L² and note that g1_{𝖺_k<1/2 or 𝖻_k<1/2} → 0 in L²). Let g be bounded with support of finite measure and fix u. By 5.1, for p outside of a set N_k with μ(N_k∩supp g) → 0, Z_k(φ_u p)-Z_k(p) = ∫_0^u(1_k𝖻_kD_k)(φ_a p)da. Multiply by g, integrate over the complement of N_k and let k → ∞ (the integrals over N_k tend to 0 by the L²-bound (5.1) and |Z_k| = 1):
 ∫g(p)[Z(φ_u p)-Z(p)]dμ(p) = ∫_0^u∫g(p)D(φ_a p)dμ(p)da.
So Z(φ_u p)-Z(p) = ∫_0^uD(φ_a p)da for a.e. (p,u); D ∈ L²(M) is integrable over bounded pieces of a.e. orbit. In the same way Z is absolutely continuous along ψ with the derivative Z×D. *Hence Z_φ = D, Z_ψ = Z×Z_φ = iZ_φ* (Z·D = 0 passes to the limit). This is (E1), and Z∘iota = Z.

**5.4. (E2).** Let h >= 0 be continuous. (h(Z_k)𝖺_k𝖻_k)^{1/2}1_k1'_kD_k ⇀ h(Z)^{1/2}D weakly in L², so ∫h(Z)|Z_φ|²dμ <= liminf∫h(Z_k)𝖺_k𝖻_k|D_k|²dμ <= 2∫_{S²}h dA; for Borel h as in 4.5. By dominated convergence also
(5.2) ∫_MθZ dμ = lim∫θZ_k𝖺_k𝖻_kdμ = 0.

## 6. (E3) and the end of the proof

Let z_0 ∈ S² and B = {Z = z_0}; suppose μ(B) > 0. For 0 < δ < ½ let f_δ(z) = min{1, log⁺(1/|z-z_0|)/log(1/δ)}, a Lipschitz function on S², f_δ = 1 for |z-z_0| <= δ, f_δ = 0 for |z-z_0| >= 1. By (E1) f_δ∘Z is absolutely continuous along φ and ψ, and |(f_δ∘Z)_φ|, |(f_δ∘Z)_ψ| <= |∇f_δ|(Z)|Z_φ|. By (E2)
 ∫|(f_δ∘Z)_φ|²dμ <= 2∫_{S²}|∇f_δ|²dA <= C(log(1/δ))^{-2}∫_{δ<|z-z_0|<1}|z-z_0|^{-2}dA <= C/log(1/δ) → 0 (δ → 0),
the same for ψ. Moreover f_δ∘Z → 1_B pointwise and boundedly. So for every u and every set B' of finite measure ∫_{B'}|1_B(φ_u p)-1_B(p)|dμ <= liminf|u|μ(B')^{1/2}‖(f_δ∘Z)_φ‖_{L²} = 0: B is invariant under φ up to null sets, in the same way under ψ, and under iota because Z∘iota = Z. As M is connected, B has a null complement, Z = z_0 a.e., and (5.2) gives z_0∫θdμ = 0, which is false, since θ > 0. So μ(B) = 0. This is (E3), and **Theorem B1 is proved.** ∎

## 7. Self-check

**Where the hypotheses are used.** (S2): area formula (1.1), positive periods. (S3) and the finiteness in (P): Proposition 1.2 and Lemma 1.3 (no exceptional crossings, no folds). Genus 0 in (P): only in 3.1. iota: X is oriented up to rotation by π, factor 2 in (E2). Connectedness: only in Section 6. *(S1) is not used.*

**Quoted theorems.** Koebe: every planar Riemann surface is biholomorphic to a domain of the sphere. Hersch: for a finite non-zero measure without atoms on S² there is a Moebius map A with ∫A dλ = 0. Elementary facts: Poincaré's inequality on rectangles, Dini, Lebesgue differentiation, strong continuity of measure preserving flows in L¹. The law of large numbers (Lemma 2.2) is proved.

**Is (S3) necessary?** Yes, some condition of this kind is. Example (sketch, not needed for the proof): V = {a < 0} × ℝ with the height measure dt+ν'(dt), ν' continuous, singular, with full support, and two half-planes U_A, U_B behind {a = 0}; the rows at Lebesgue-typical heights go on into U_A, those at ν'-typical heights into U_B (all realized as horizontal and vertical lines of one plane, with different clocks). (P) holds, since everything is drawn in a plane, and (S1), (S2) hold; but an embedding Z would map V, U_A, U_B conformally onto disjoint domains whose common boundary points alternate, which is impossible. Here (S3) fails: the ψ-saturation of H∖P has a measure bounded below. This is why Proposition 1.2 is needed.

**Conventions that a reader should accept.** (a) M is standard Borel, the flows are Borel after a change on a null set, and r_0, T, Σ in (S) can be chosen measurably in x. (b) "Preserve the measure" in (S2) means μ(image of E) = |E| for measurable E; in particular images of null sets are null sets. (c) (P) is used for actual intersection points of the segments.

**Order of the limits.** A fixed; n → ∞ along a subsequence with a fixed sample; inside, δ → 0 and ε → 0 after n; then A = A_k → M, again with δ → 0 after k; at the end δ → 0 in f_δ.

**Points to attack.** Proposition 1.2, part (a) (Fubini with the base point ψ_τ x') and part (c); the weight of the triples with an irregular row or column in 4.2; the uniformity of Γ_n in 4.4; 5.1 for periodic orbits.

**Finished:** 30 December 2026, 12:29 PM PT (started 11:48 AM PT).

