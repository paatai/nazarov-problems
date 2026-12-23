Curated by Paata Ivanisvili

# Blind reconstruction A3 (level 1): `saw-maximal-paths-2`, problem N210, part 3, Statements E, E′ (and J, K, L, G′)

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **E** (every p with p_c < p < 1) | **VALID**, complete proof (Section 7) |
| **E′** (every law with P(max) ≠ p_c) | **VALID** (Section 8). Proved directly for P(max) > p_c; the "verified reduction" is not needed |
| **G′** (longest traces) | **VALID**, with K_0 = 5 (Section 6). The proof works for every p ∈ (0,1) for which the longest traces have positive density |
| **J** (curves with few open sites) | **VALID**, in a slightly stronger form (Section 3) |
| **K** (linking) | **VALID** (Section 4) |
| **L** (comparison with the longest trace) | **VALID** (Section 5) |

Statements file: `blind_statements_A3.md`, md5 e2018ee30f287f0a61dc3b220e584f02, opened 22 December 2026, 11:17 PT. First version 11:38 PT; final version: see the last line.
**Level 1.** Read: the statements file, the rules, and my own reports on part 1 (`blind_reconstruction_A.md`, "P1") and part 2 (`blind_reconstruction_A2.md`, "P2"). The hints file `blind_hints_A3.md` was not opened. No other file of the target folder, no other target, no sheet, no git history.
The statements file contains the intermediate statements J, K, L, G′; so the division of the proof was known to me, the proofs were not.

*Route.* A configuration in a large square Q is typical if curves have many open sites. Then (J, K, L) every open path s that visits the middle of Q can be rerouted inside Q to a path whose trace in Q is almost a longest one. By G′ (a resampling argument with a dense pattern) a trace without a place where it can be changed is shorter than the longest one by a positive fraction. So s has such a place in Q, or it can be rerouted to a longer path that has one. No change of the configuration is needed for E.

## 2. Curves and percolation

**2.1 Curves.** Curves and T(γ) are as in Statement J. γ° is γ without its end points. If a curve passes from one site to the next, both are corners of one face. So the sites of a curve form a *-path (sup-distance 1), and every *-path is the set of sites of a curve. Closed sites and faces cost nothing. If an arc crosses an edge with a closed end, it can be moved so that it passes through this end. We use planar duality in the following forms.
(D1) *Let Δ be a closed disc, and let X, Y be disjoint closed arcs or points of ∂Δ, unions of open sites and open edges. Either X and Y are connected by an open path whose other sites and whose edges lie in the interior of Δ, or there is a curve γ in Δ from one of the two arcs of ∂Δ∖(X∪Y) to the other one with γ° in the interior of Δ and T(γ°) = 0.*
(D2) *Let Δ be a closed disc, C an open circuit in its interior, X ⊂ ∂Δ an open path, and z a site or z = ∅. If z meets all open paths from X to C in Δ (with all sites except the first one in the interior of Δ), then there is a curve γ in Δ with no open site in the interior of Δ except possibly z, which either surrounds C, or has its end points in ∂Δ∖(X∖{z}) and separates X∖{z} from C in Δ.* (Take the boundary of X together with the open clusters that are attached to it when z is removed; it passes through z if it meets edges at z. Loops of γ at z can be cut off unless they surround C.)

**2.2 Lemma 1.** *Let p > p_c. There are c_1 ∈ (0,1), C_1 such that the event 𝓔_K has probability → 1 as K → ∞: every curve γ in the square Q of side K with diam γ ≥ C_1 log K has T(γ) ≥ c_1 diam γ.*
*Proof.* For site percolation on Z² with p > p_c the mean size of the closed *-cluster of 0 is finite (Russo 1981, Theorems 1 and 2; they contain p_c + p_c^* = 1). Finite mean size implies exponential decay of the radius (Hammersley): P(there is a closed *-path from 0 with diameter ≥ l) ≤ Ce^{−2c_2l}. Let there be a *-path from x with diameter ≥ l and m ≤ c_1l open sites. The open sites cut it into at most m+1 disjoint closed *-paths with diameters l_0, …, l_m, and Σl_i ≥ l/2 if c_1 is small. The start of each of them is within distance 3 of the end of the preceding one. By the BK inequality the probability is at most Σ_{m≤c_1l} Σ_{Σl_i≥l/2} Π_i C(l_i+1)²e^{−2c_2l_i} ≤ (c_1l+1)C′^{c_1l+1}e^{−c_2l/2} ≤ C″e^{−c_2l/4} for small c_1. Sum over x ∈ Q and l ≥ C_1 log K. ∎

On 𝓔_K, for K large: curves in Q with at most 7 open sites have diameter ≤ C_1 log K + 7/c_1; each annulus of width ≥ θK/10 around the centre of Q contains an open circuit around the centre (otherwise a closed *-path crosses it).

## 3. Statement J

Let 0 < θ < 1/100, σ ∈ {1−4θ, 1−10θ}, S the concentric square of side σK, z_0 the centre.

**Lemma 2.** *On 𝓔_K, K ≥ K_1(θ,p), there is a Jordan curve J around z_0, within distance θK of ∂S, with the following property (P\*). Let γ be an arc with its end points on J, γ° in one component of the complement of J, T(γ°) ≤ 5. Let I be the open arc of J between the end points for which (J∖I)∪γ is a Jordan curve around z_0. Then T(I) ≤ T(γ°).*

(I is the arc on the small side of γ: if γ° is inside J, the domain bounded by γ∪I does not contain z_0; if γ° is outside J, it is the bounded domain between γ and J.) This is Statement J.

*Proof.* Let t(x) = | ‖x−z_0‖_∞ − σK/2 |, 𝔸 = {t ≤ θK/2}. Weights: w(x) = 1 + aφ(t(x)/(κθK)) with φ(s) = 0 for s ≤ 1, φ(s) = s−1 for 1 ≤ s ≤ 2, φ(s) = 1 for s ≥ 2, where a = 56/c_1, κ = c_1/128. Let T_w(γ) be the sum of w over the open sites of γ. Among the Jordan curves in 𝔸 around z_0 let J minimize T_w (there are finitely many values).

*Step 1: J ⊂ {t < θK/4}.* The curve along ∂S (moved to lattice lines) has T_w ≤ 4K+4. If J did not meet {t ≤ 2κθK}, then T_w(J) ≥ (1+a)c_1K/2 > 4K+4. So J meets this set. Suppose that J also meets {t ≥ θK/4}. Let J′ be the closure of a component of J∩{t > 2κθK} that meets {t ≥ θK/4}, with the end points y, y′ (if J∩{t ≤ 2κθK} is one point, then y = y′). J′ lies on one side of ∂S. Let N be the curve that goes from y radially (towards z_0 or away from it) to ∂S, then along ∂S, then radially to y′, in the homotopy class of J′ in 𝔸, and let ℓ be the length of its part on ∂S. Then T_w(N) ≤ 2(1+a)(2κθK+3) + ℓ + 4.
 Lower bound for J′: diam J′ ≥ θK/4 − 2κθK ≥ θK/8. The radial projection 𝔸 → ∂S has Lipschitz constant ≤ 3, and two points of ∂S at the distance ℓ ≤ σK along ∂S have distance ≥ ℓ/2. So diam J′ ≥ ℓ/6 if ℓ ≤ σK; if ℓ > σK, J′ contains at least ℓ/(2σK) consecutive arcs of diameter ≥ σK/6. By 𝓔_K, T(J′) ≥ ½(c_1θK/8) + ½(c_1ℓ/14) (for ℓ ≤ C log K the first term alone is enough, up to O(log K)). Hence T_w of J′ without its end points is at least (1+a)(c_1θK/16 + c_1ℓ/28) − O(log K) ≥ (1+a)c_1θK/16 + 2ℓ − O(log K), and this is larger than T_w(N) ≤ (1+a)c_1θK/32 + ℓ + O(1). The closed curve (J∖J′)∪N is homotopic to J in 𝔸; so it contains a Jordan curve around z_0 in 𝔸, with a smaller T_w than J. Contradiction.

*Step 2: (P\*).* γ has at most 7 open sites. So it cannot leave 𝔸, and diam γ ≤ C log K. The Jordan curve (J∖I)∪γ lies in 𝔸 and surrounds z_0; by minimality T_w(I) ≤ T_w(γ°) ≤ 5(1+a). So T(I) ≤ 5(1+a) and diam I ≤ C log K. As w has the Lipschitz constant a/(κθK), all weights on γ∪I differ from one number w_0 ≥ 1 by at most ε = C(log K)/K. Hence T(I)(w_0−ε) ≤ T(γ°)(w_0+ε), so T(I) ≤ T(γ°)(1+3ε) < T(γ°)+1. ∎

## 4. Statement K: links that hug the curve

**Setting.** J is a Jordan curve, D one of the two components of its complement in the sphere, and (P) holds: for every arc γ with its end points on J, γ° ⊂ D and T(γ°) ≤ 5, one of the two open arcs of J between the end points has at most T(γ°) open sites. Let 𝒜 be a system of arcs in the sense of P1, 2.2, on the circle J: its ends are 2k different open sites of J (*ports*), every port is the end of exactly one arc, two arcs are nested or disjoint, and all levels are ≤ 1. For A ∈ 𝒜 let J_A be the closed part of J along which A runs, x_A, y_A its ends, J_A° = J_A∖{x_A,y_A}.

**Lemma 3 (links).** *There are pairwise disjoint open paths P_A, A ∈ 𝒜, such that P_A joins x_A and y_A, all its other sites and its edges lie in D, and every site v ∈ P_A∩D has a **foot**: a curve from v to a point of J_A°, with all points except the end in D, which contains*
 *(1) no open site except v (and possibly the end point), or*
 *(2) exactly one more open site u, where u ∈ P_B for an arc B of level 0 inside A, and the end point lies in J_B°.*
*The foot lies in the closed region R_A bounded by J_A and P_A (the part of D∪J cut off by P_A that contains J_A). Also every step of P_A has a foot: a curve in R_A from the face beside the step to a point of J_A°, which contains no open site, or exactly one, u, with u and the end point as in (2).* Let j(v) ∈ {1,2} be the number of open sites on the foot of v, without its end point.

*Proof.* First the arcs of level 0, then those of level 1. Let A ∈ 𝒜, and let the P_B for the arcs B inside A be constructed (they have level 0). D_A = D∖∪R_B is an open disc. Its boundary is J with each J_B replaced by P_B. It is divided by x_A and y_A into the *floor* f_A (parts of J_A° and the paths P_B) and J∖J_A.
 *Existence.* If there is no open path from x_A to y_A in D_A, then by (D1) there is a curve γ from f_A to a point q ∈ J∖J_A with T(γ°) = 0. If it starts in J_A°, both open arcs of J between its end points contain at least one open site (x_A or y_A). This contradicts (P). If it starts at a site u ∈ P_B, we add the foot of u. The new curve has one open site besides its end points, and both arcs of J contain at least two (an end of A and an end of B). This contradicts (P).
 *Choice.* Let P_A be the lowest open path from x_A to y_A in D_A, i.e. the one with the smallest region R_A. Let v ∈ P_A∩D. Apply (D1) in the closed region between P_A and f_A, to the parts X and Y of P_A before and after v. An open path from X to Y there would give a lower path. So there is a curve from v to f_A without other open sites. If it ends in J_A°, it is a foot of type (1); if it ends at u ∈ P_B, we add the foot of u and get type (2). For a step (v,v′) of P_A take for X and Y the parts of P_A up to v and from v′ on; in the same way we get the foot of the step.
 *Disjointness.* If B is inside A, then P_A∩P_B = ∅ by construction. Let J_A∩J_{A′} = ∅ and v ∈ P_A∩P_{A′}. Then v ∈ D, and the two feet of v contain an arc γ between p ∈ J_A° and p′ ∈ J_{A′}° with T(γ°) ≤ j+j′−1 ≤ 3, where j, j′ are the numbers of the two feet. Each of the two open arcs of J between p and p′ contains an end of A, an end of A′, and, if j = 2 or j′ = 2, an end of the corresponding arc of level 0: at least j+j′ open sites. This contradicts (P). ∎

**Proof of Statement K.** Let D be the interior of J. The paths U_1, …, U_{k−1} give a matching of 2k−2 of the ports; the other two are a (last site of U_0) and b (first site of U_k). The matching is non-crossing, because the U_i are disjoint and lie outside D. (A step of U_i between two sites v, v′ of J may run through D. Then (P) for a curve beside this edge shows that v and v′ are neighbours among the open sites of J, and the step can be moved to the outside of J.) By Lemma 1 of P1 there is a system 𝒜 of level ≤ 1 such that the matching and the arcs form one path from a to b. The paths P_A of Lemma 3 are the k paths of Statement K; every site is joined to J by its foot, with at most 2 open sites. ∎

**Closed version.** *For a non-crossing perfect matching of 2l ≥ 2 ports of J there is a system of level ≤ 1 such that matching and arcs form one closed circuit.* Put two auxiliary ports a, b next to each other into a gap, and take the system of Lemma 1 of P1 for which no arc covers the gap (a,b). Then no arc contains a or b, and the arcs (a,x), (y,b) that end at a and b can be joined to one arc from x to y; the arcs inside it have level 0. ∎

**Lemma 4 (two exits).** *Let J, D, 𝒜, P_A be as in Lemma 3. Let C ⊂ D be an open circuit such that every curve in D∪J that meets both J and C, and every closed curve in D that separates J from C, has at least 8 open sites. For γ as in (P) let I(γ) be the open arc of J between the end points of γ such that γ separates I(γ) from C in D∪J; assume (P\*): T(I(γ)) ≤ T(γ°). Let A_0 ∈ 𝒜 be maximal (not inside another arc). Then there are two disjoint open paths R_1, R_2 from P_{A_0} to C. They meet P_{A_0} only in their first sites and C only in their last sites; all their other sites lie in D, outside all regions R_A.*

*Proof.* *C lies outside all regions R_A.* C meets no foot and no P_A, because these are joined to J by curves with few open sites. Suppose C ⊂ R_A. The feet of the successive steps of P_A (from the point where two of them meet we take them equal), together with P_A, cut R_A into cells, and C lies in one of them. Let this cell lie between the feet ψ, ψ′ of the two steps at a site v ∈ P_A∩D, with j, j′ ∈ {0,1} open sites. If ψ and ψ′ meet, the cell is bounded by a closed curve with at most 3 open sites, and this is excluded. Otherwise the curve ψ∪{v}∪ψ′ has 1+j+j′ open sites besides its end points, and it separates from C both ends of A and j+j′ ends of arcs of level 0. This contradicts (P\*). If the cell lies between an end of A and the foot of the first (or last) step, this foot gives a curve from this end to J_A° with j ≤ 1 open sites, which separates from C the other end of A and j ends of arcs of level 0. This contradicts (P\*) again.
 *The separating curve.* Let E_0 = D∖∪R_A (A maximal). The regions R_A of the maximal arcs are disjoint; so E_0 is an open disc that contains C, and its boundary J′ is J with J_A replaced by P_A for the maximal A. If the two paths do not exist, then by Menger's theorem there is z, a site or ∅, which meets all open paths from P_{A_0} to C whose sites, except those on P_{A_0}, lie in E_0. Take γ from (D2) with Δ = E_0∪J′, X = P_{A_0}. It does not surround C. Let p′, q′ be its end points on J′∖(P_{A_0}∖{z}). If p′ ∈ J, put p = p′ and j_p = 0. If p′ is a site of a path P_B in D, B ≠ A_0 maximal, let p be the end point of the foot of p′ and j_p = j(p′). In the same way q, j_q. (If γ passes through z ∈ {x_{A_0}, y_{A_0}}, we cut it at z and keep the part that separates the other end of A_0 from C.) Let γ̂ be γ with the two feet added.
 *γ̂ is an arc.* Otherwise the two feet meet in a point of D or have the same end point, and γ̂ contains a closed curve that consists of γ and parts of the feet. It has at most 5 open sites. At least one end x_0 ≠ z of A_0 lies on J. In E_0∪J′ the curve γ separates x_0 from C, and the feet lie outside E_0. So the closed curve separates x_0, and then the whole connected set J (except possibly one point), from C. This is impossible by the assumption on closed curves.
 *Count.* For the same reason every end x_0 ≠ z of A_0 lies in I(γ̂) (if it is not an end point of γ̂). As I(γ̂) is an arc from p to q that contains a point outside J_B, it contains an end of B on the side of p, and if j_p = 2 also an end of the arc of level 0 whose J_B° contains p; in the same way for q; these ports are different. (If the same arc B belongs to p and q, then J∖J_B ⊂ I(γ̂), and I(γ̂) contains both ends of B.) So
 T(I(γ̂)) ≥ 2 + j_p + j_q if z is not an end of A_0, and T(γ̂°) ≤ 1 + j_p + j_q ≤ 5;
 T(I(γ̂)) ≥ 1 + j_p + j_q if z is an end of A_0, and then T(γ̂°) ≤ j_p + j_q ≤ 4.
Both contradict (P\*). ∎

(This count is the reason for the number 5 in Statement J.)

## 5. Statement L

Let 𝓔_K hold, K large. Let J_1, J_2 be the curves of Lemma 2 for σ = 1−4θ and σ = 1−10θ. The depth of a site is its distance from the complement of Q. J_1 has depth between θK and 3θK, J_2 between 4θK and 6θK. Let C be an open circuit around z_0 at depth between 3.3θK and 3.7θK. By Lemma 2 and 𝓔_K the assumptions of Lemma 4 hold for (J_1, int J_1, C) and for (J_2, ext J_2, C). (For ext J_2 we regard the sites outside Q as open. Curves with at most 7 open sites that start on J_2 do not leave Q, and the links are within distance C log K of J_2; so these sites are not used.)

Let s be as in Statement L, and let u be a path that attains m(Q). If m(Q) ≤ 25θK², take s″ = s. Otherwise u visits int J_2.
*Pieces.* Consider s as a curve (sites and edges). It meets J_1 only in sites. The part of s outside int J_1 consists of closed arcs U_0, …, U_k with their ends on J_1, where U_0 starts at the first site and U_k ends at the last site of s. As s visits int J_1, k ≥ 1. We drop the arcs that consist of one site (they lie in Q). In the same way the part of u in the closed interior of J_2 consists of arcs V_1, …, V_l, l ≥ 1; we drop those with one site. All ends are different open sites of J_1, or of J_2.
*Links.* By Statement K there are links in int J_1 which together with U_0, …, U_k form one path s_1 from the first to the last site of s. By the closed version there are links in ext J_2 which together with V_1, …, V_l form a circuit c. All links lie within distance C log K of J_1 or J_2.
*Connection.* Choose a maximal arc A_1 of the first system and a maximal arc A_2 of the second one. Lemma 4 gives disjoint paths R_1, R_2 from P_{A_1} to C and disjoint paths R_1′, R_2′ from P_{A_2} to C, on the two sides of C. C contains two disjoint arcs that join the ends of R_1, R_2 to those of R_1′, R_2′ in some order (four points on a circle, two of each kind). So there are two disjoint open paths R, R̃ from P_{A_1} to P_{A_2} that meet s_1 and c only in their ends. Let s″ be s_1 with the part of P_{A_1} between R and R̃ replaced by R, the circuit c without the part of P_{A_2} between R and R̃, and R̃.
s″ is a path, open in Q, with the first and the last site of s. It contains all arcs U_i; so it has the same sites and steps outside Q and the same steps between Q and its complement. It contains all arcs V_j, hence all sites of u in int J_2, i.e. all sites of u at depth > 6θK. So |s″∩Q| ≥ m(Q) − 24θK² − O(K) ≥ m(Q) − 25θK². ∎

## 6. Statement G′

Let p_c < p < 1. The limits ρ = lim E m(Q)/K², ρ^h = lim E m^h(Q)/K² exist, and m(Q)/K² → ρ, m^h(Q)/K² → ρ^h in probability (subadditivity, P2, 3.3; this holds for every p). ρ > 0: on 𝓔_K every curve from the top to the bottom of Q has ≥ c_1K open sites; by Menger's theorem there are ≥ c_1K disjoint open crossings from left to right, and they can be joined outside Q, where no site has to be open, to one path. Let K_0 = 5. "Changeable in B" means that t as in the definition of X_Q exists.

**6.1 Pattern.** Let R = 4M be large, T = {0,…,R−1}², D_T = {6,…,R−7}², e_1 = (6,R/2), e_2 = (6,R/2+1), G = 24R. *There is a path r in D_T from e_1 to e_2 and there are G disjoint 3×3 blocks (rooms) in D_T such that: every room has exactly two neighbouring sites in r outside the room, at two opposite corners of the room; r passes all 9 sites of each room; |r| = (R−12)² − 42G.*
*Proof.* Cut D_T into 2×2 cells. Remove G cavities of 4×4 cells, at distance ≥ 2 cells from each other and from ∂D_T (possible for R large). The other cells are connected through common sides; going around a spanning tree of them gives a Hamiltonian cycle of their union, which contains the edge of a cell on every side where the cell has no neighbour, in particular e_1e_2. In every cavity replace such an edge by a detour of 22 sites through a room. Cut the cycle at e_1e_2. (`dense_pattern.cpp` constructs this and checks all properties for several R.) ∎
Pattern 𝒫: the frame T∖D_T is open, and the open sites of D_T are the sites of r. The frame has 24R−144 < G sites.
 (6.1) *In the pattern 𝒫 let t be a path with ends outside T, open in T, not changeable in any 5×5 square in T. Then |t∩T| < |r|.* If t contains all 9 sites of a room, then it passes the room once, from one door to the other one, along one of the two Hamiltonian paths of the block between these corners; so it is changeable. Hence t misses a site in every room, and |t∩T| ≤ (24R−144) + |r| − G.

**6.2 Rerouting in the pattern.** A visit of a path to T is *active* if it is not contained in one of the four corner sets W of P1 (6 sites each). By Statement B(a) of P1 (its proof needs only one active visit): if 𝒫 holds in T and t is a path with ends outside T, open outside T, with an active visit to T and with open sites in its non-active visits, then there is a path t′, open in T, with t′∖T = t∖T, the same first and last site, the same steps outside T, and t′∩D_T = r.

**6.3 Maximizers.** Put p_1 = (1+p)/2 and Φ_ω(s) = |s∩Q| − hX_Q(s) for the paths s with ends outside Q that are open in Q. Let s_ω be a maximizer (chosen by a fixed rule); so m^h(Q) = Φ_ω(s_ω). Let h ≤ 1/(4(R+5)²) and h ≤ ρ/8. A change of the path and of the configuration inside T changes hX_Q by at most h(R+5)² ≤ ¼, because squares B disjoint from T are not affected.
Call a translate T ⊂ Q *suitable* (for ω) if the four sets W of T are open and T has at most p_1R² open sites. Let ω\* be ω with the pattern 𝒫 in T.
**Claim.** *Let R be large, T suitable, and let s_ω have an active visit to T. Then every maximizer t of Φ_{ω\*} is changeable in a 5×5 square in T.*
*Proof.* (a) *t has an active visit to T.* Reroute s_ω by 6.2: there is s′, open in Q for ω\*, with |s′∩T| ≥ |r| ≥ R² − CR. So Φ_{ω\*}(s′) ≥ m^h(ω) + (1−p_1)R² − CR − ¼. If t had no active visit to T, then t∩T would be contained in the sets W, which are open in ω; so t is open in Q for ω, and Φ_{ω\*}(t) ≤ Φ_ω(t) + ¼ ≤ m^h(ω) + ¼. This is smaller for large R. (b) If t is not changeable in a 5×5 square in T, reroute t by 6.2: |t′∩T| ≥ |r| ≥ |t∩T|+1 by (6.1), so Φ_{ω\*}(t′) ≥ Φ_{ω\*}(t) + 1 − ¼. Contradiction. ∎

**6.4 Conclusion.** Let A_T be the event that T is suitable and s_ω has an active visit to T. The claim depends on ω only through ω outside T, once there is a configuration inside T for which A_T holds. So P(s_ω is changeable in a 5×5 square in T) ≥ P(𝒫)·P(A_T).
*Many T.* For x ∈ Z² consider the (R−20)² translates T that contain x at depth ≥ 10. The mean number of suitable ones among them is ≥ (p^{24} − o(1))(R−20)² as R → ∞, and by the law of large numbers the probability ε_R that fewer than ½p^{24}(R−20)² of them are suitable tends to 0. If s_ω contains x, then it has an active visit to all these T. The mean number of sites of s_ω∩Q is ≥ E m^h(Q) ≥ E m(Q) − hK² ≥ ½ρK² for large K. So for R with ε_R ≤ ρ/8 and K large
 Σ_T P(A_T) ≥ R^{−2}·½p^{24}(R−20)²·(½ρ − ε_R − O(R/K))K² ≥ c K², c > 0.
Each 5×5 square lies in at most R² translates T. Hence E X_Q(s_ω) ≥ R^{−2}P(𝒫)cK² =: c′K², and
 E m^h(Q) = E|s_ω∩Q| − hE X_Q(s_ω) ≤ E m(Q) − hc′K².
So ρ^h ≤ ρ − hc′ < ρ. ∎

## 7. Statement E

Let p_c < p < 1; take K_0 = 5 and h from G′, c_0 = (ρ−ρ^h)/4 > 0, θ = min(1/200, c_0/25).

**7.1** A square Q of side K is *good* if 𝓔_K holds in Q and m(Q) − m^h(Q) ≥ 3c_0K². This depends only on the sites in Q, and P(Q is good) → 1 as K → ∞. If Q is good and K is large, Statement L holds in Q.

**7.2** Use the three tilings by squares of side K, shifted by i⌊K/3⌋(1,1), i = 0, 1, 2. Every site has depth > 3θK in its square for at least one i, since each coordinate excludes at most one i. Let s be a path with n sites from 0, v_i the number of squares of tiling i visited by s, v_i′ the number of those visited at depth > 3θK. A square of one tiling meets at most 4 squares of another one. So Σ_iv_i′ ≥ v_0/4 ≥ v_i/16 for every i, and there is an i with v_i′ ≥ v_i/48. The visited squares of a tiling form a connected set (through common sides) of v_i ≥ n/K² squares that contains the square of 0.
*Typical configurations:* in each tiling every connected set of v ≥ n/K² squares that contains the square of 0 has at most v/200 squares that are not good. For K large this has probability ≥ 1 − e^{−cn}, because there are at most C^v such sets, and squares of one tiling are independent. Fix such a K; put δ_1 = 1/(100K²).

**7.3** Let ω be typical, n large, and let s be an open path with n sites from 0. By 7.2 there is a set 𝒬 of at least δ_1n good squares of one tiling which s visits at depth > 3θK and which contain neither 0 nor the last site of s.
*Case I: X_Q(s) ≥ 1 for at least half of the squares of 𝒬.* Then s is changeable in δ_1n/2 disjoint 5×5 squares. The changes can be made independently of each other, and none of them concerns the site 0. So N_n ≥ 2^{δ_1n/2}.
*Case II: X_Q(s) = 0 for at least half of the squares of 𝒬.* For these Q, |s∩Q| ≤ m^h(Q) ≤ m(Q) − 3c_0K². Let k = ⌈δ_2n⌉ with δ_2 = δ_1/(8K²). At least k of these squares do not meet the last kK² sites of s. Apply Statement L in k of them, one after the other; the visits to the other squares do not change. We get an open path s′ from 0 to the last site of s, which contains all steps of s outside these squares, with
 |s′∩Q| ≥ m(Q) − 25θK² ≥ m(Q) − c_0K² ≥ |s∩Q| + 2c_0K² and |s′∩Q| > m^h(Q)
for each of the k squares. The last inequality gives X_Q(s′) ≥ 1, since |s′∩Q| − hX_Q(s′) ≤ m^h(Q). Moreover n ≤ |s′| ≤ n + kK², and the last kK² sites of s′ are those of s. Delete the last |s′| − n sites. The new path has n sites, starts at 0, is open, and is changeable in k disjoint 5×5 squares. So N_n ≥ 2^k.
So for typical ω, N_n ≥ 1 implies N_n ≥ 2^{δ′n}, δ′ = min(δ_1/2, δ_2), and P(1 ≤ N_n < 2^{δ′n}) ≤ e^{−cn}. ∎

## 8. Statement E′

Let p = P(w_0 = largest value).
*p < p_c:* this is Statement A (P1; T is the set of values with positive probability). *p = 1:* all paths are maximal, N_n^max ≥ 2^{n−1}.
*p_c < p < 1.* Call a site open if w has the largest value, and let c = max − w ≥ 0; maximal paths are the paths with n sites from 0 of minimal cost; let c_min, c_max be the smallest and largest positive cost. Let ε > 0. With probability ≥ 1 − e^{−c(ε)n} there is a site x of the infinite open cluster with |x|_1 ≤ εn (otherwise a closed *-circuit of diameter ≥ εn/2 surrounds 0). Go from 0 on a shortest lattice path towards x until it meets an infinite open self-avoiding path from x, then along this path. So the minimal cost is ≤ εnc_max, and every maximal path has at most ε′n closed sites, ε′ = εc_max/c_min. Choose ε′ ≤ δ_1/4 and let s be a maximal path in a typical configuration. In 7.3 use only those Q ∈ 𝒬 in which all sites of s are open; there are at least ¾δ_1n of them. Everything in Section 5 and in 7.3 needs only that s is open in these Q. In Case I the changed paths have the same cost. In Case II the new sites are open, so the path with n sites that we obtain has at most the cost of s; hence it is maximal, and so are the 2^k paths obtained from it. (Replace "half" by "a third" in the two cases.) Hence P(N_n^max < 2^{δ′n}) ≤ e^{−cn}, with a smaller δ′. ∎

## 9. Remarks on the statements

No correction is needed. (1) In Statement K the paths U_i may have steps through the interior of J between two sites of J; this does no harm (Section 4). (2) In Statement J the arcs γ may leave Q; then they have more than 5 open sites. (3) For Statement L one needs more than Statement K: the two exits (Lemma 4), and there it is important which of the two arcs of J is the short one; so I use (P\*) instead of (P). (4) The case p ≥ 1 − q_0 (Statement D of part 2) is contained in E; the proof here does not use wide open squares.

## 10. Imported facts

- P1: Lemma 1 (systems of arcs of level ≤ 1) and Statement B(a) (squares of side ≥ 20 with an open frame of width 6; its proof contains a finite computer check at the corners). P2: Section 3.3 (existence of the limits).
- L. Russo, *On the critical percolation probabilities*, Z. Wahrsch. verw. Gebiete 56 (1981), 229–237: site percolation on Z², Theorem 1 (p_c + p_c^* = 1) and Theorem 2 (for p > p_c the closed *-clusters have finite mean size); read in the text of the paper.
- Hammersley's theorem (finite mean cluster size implies exponential decay of the radius), the BK inequality, Menger's theorem, planar duality in the forms (D1), (D2): standard; no source was opened.

## 11. Tests (evidence only, except the first one)

- `dense_pattern.cpp`: the pattern of 6.1 for R = 120, 480, 3600, 6000; all listed properties hold; for R = 3600 and 6000 the number of rooms is larger than the frame.
- `link_test.cpp`: random configurations in squares of side K; a curve J with (P) on both sides is found by local shortening; random ports (up to all open sites of J), random non-crossing outside matchings, systems of level ≤ 1; the program looks for the links among the sites that see their floor, checks that they are disjoint and give one path (or one circuit), and computes two disjoint open paths from every maximal link to the far side. Results: K = 120, p = 0.9; K = 160, p = 0.8; K = 240, p = 0.7 (170 curves, up to 196 ports): 31897 links, 17076 maximal links, no failure. Control: if (P) is required only for arcs with at most 0, 1, 2, 3, 4 open sites, there are 1039, 889, 197, 29, 4 failures (K = 160, p = 0.8); with 5 there is none. This agrees with the count in Lemma 4.
- `rerouting_test.cpp`: Statement L from end to end with random long open paths s and u (ends outside Q), two curves J_1, J_2, links on both sides, two connecting paths. The new path is checked completely: self-avoiding, open, same first and last site, same sites and steps outside Q, contains u∩int J_2. Results: K = 150, p = 0.9 and K = 300, p = 0.85: 82 reroutings with up to 166 pieces of s and 58 pieces of u, no failure.
- In a first version of `link_test.cpp` nothing lay outside the box; then 13 links were missing near its boundary, where (P) could not be checked. With a surrounding of open sites the same configurations give no failure.
- *An omission found while re-reading (11:47 PT):* the first version used without proof that C is not enclosed between J and a link. The first paragraph of the proof of Lemma 4 and the feet of the steps in Lemma 3 were added for this.

## 12. Literature (searched 11:48–11:49 PT, after the first version was on file)

Three web searches; no text of this project appeared. The existence part of Lemma 3 is a special case of the theorem on disjoint paths across a disc (N. Robertson, P. D. Seymour, *Graph minors VI*, J. Combin. Theory Ser. B 41 (1986), 115–138: the paths exist if and only if no two pairs cross and every curve through the disc meets at least as many vertices as pairs that it separates). Lacoin (arXiv:1203.6051, 1212.4641) and Garet–Gouéré–Marchand (oriented case) study the growth rate of the number of open paths on the infinite cluster, without estimates of this kind and without the finite clusters. I found no published proof of E, E′, G′ or L. The search was short.

## 13. Files

`code_blind_A3/`: `dense_pattern.cpp`, `link_test.cpp`, `rerouting_test.cpp`, `outputs.txt` (all results quoted above). No program is needed in the proofs of this part (the pattern of 6.1 is also described in words); through Statement B(a) the corner check of part 1 is used.

Final version: 22 December 2026, 12:05 PT.
