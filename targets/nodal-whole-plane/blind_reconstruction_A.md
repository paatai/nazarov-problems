Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): nodal domains of planar stationary Gaussian fields, criteria for the absence of unbounded domains (N093 (a))

Input: `blind_statements_A.md` (version with Theorem G, md5 f9e4ff6bdcd3ab54e07f8206a5f41cda; it does not contain a Corollary 7.4) and nothing else.
Times (Pacific, Tuesday 22 December 2026): work on the proofs from 07:07, first version 07:32, final FINALTIME.
Not opened and not listed: every other file of this folder, the folders `nodal-domain-bounded`, `nodal-large-components`, `nodal-domain-tail`, the sheet N093, papers of this repository, the git history. No search of the web.

## 0. Verdicts

| claim | verdict | level | comment |
|---|---|---|---|
| Theorem A | VALID | 1 | complete proof |
| Theorem B | VALID | 1 | complete proof |
| Theorem C | VALID | 1 | complete proof; only infinitely many good scales are needed, then Theorem A |
| Theorem D | VALID | 1 | complete proof; the crossing statement holds for every K>1 |
| Theorem E | IN PROGRESS | | |
| Proposition F | VALID | 1 | complete proof |
| Theorem G | VALID | 1 | complete proof |

## 1. Standard facts and conventions

**(S1) Genericity.** Under (G) the field is almost surely of class C² (the covariance is C^6). Var F(0) = ρ(R²) > 0, F(0) is independent of ∇F(0), and Cov ∇F(0) = ∫ω⊗ω dρ is positive definite, because ρ is not carried by a
line through 0. By Bulinskaya's lemma, almost surely: ∇F ≠ 0 on Z; for a fixed circle or a fixed segment, F has no double zero on it (Z is transversal to it); a fixed point is not on Z. So Z is a closed one-dimensional C^1-submanifold, its
components are Jordan curves or properly embedded lines, a compact set meets only finitely many components of Z and of R²∖Z, and for a closed disc, annulus or rectangle Q (fixed) the set {F≥0}∩Q is the closure of {F>0}∩Q, with finitely many
components, each the closure of a component of {F>0}∩Q. All events below are considered on this set of probability 1.

**(S2) Ergodicity.** ρ has no atoms, so F is ergodic under translations (Maruyama, Fomin, Grenander). **(S3) Symmetry.** −F has the law of F.

**(S4) Duality.** (a) Let A = A(z;r,R). Almost surely exactly one of the following holds: {F>0} crosses A; {F<0}∩A contains a circuit around B(z,r). (b) Let Q be a rectangle. Almost surely exactly one of the following holds: a component of
{F>0}∩Q meets the left and the right side; a component of {F<0}∩Q meets the bottom and the top.
*Proof of (a).* Both cannot hold: a path in {F>0}∩A from circle to circle meets every closed curve in A with winding number ±1. Suppose that {F>0} does not cross A. Let W be the union of B(z,r) and of all components of {F≥0}∩A that meet the
circle |x−z|=r. W is compact, connected and does not meet the circle |x−z|=R. For every small ε there is a Jordan curve J in {0 < dist(x,W) < ε} that has W inside (take the outer boundary of the union of the squares of a fine grid that meet
W, slightly smoothed). If for a sequence ε→0 the curve J contained points x_n with F(x_n) ≥ 0, a limit point x ∈ W ∩ A would satisfy F(x) ≥ 0; so x lies in a component of {F≥0}∩A which is contained in W, and since the finitely many
components have positive distances from each other, x_n ∈ W for large n, a contradiction. So J ⊂ {F<0} for small ε, and J is a circuit. (b) is proved in the same way. ∎

By (S3) and (S4), for every z: P({F>0} does not cross A(z;r,R)) = P({F<0} does not cross A(z;r,R)) = p(r,R).                         (1.1)

## 2. Theorem A

**(i)⇒(ii).** Let all components of R²∖Z be bounded, and r>0. Let U be the union of B(0,r) and the closures of all components of R²∖Z that meet B(0,r) (finitely many). U is compact and connected. Let V be the unbounded component of R²∖U.
Then ∂V is connected and contained in ∂U, and ∂U ⊂ Z: if x ∈ U and F(x) ≠ 0, then the component of R²∖Z that contains x meets B(0,r) (this is clear if x ∈ B(0,r), and if x is in the closure of a component N, then x ∈ N), so x is an interior point of U. The compact
connected set ∂V lies in one component Γ of Z. If ∂V were an arc (or a point) then R²∖∂V would be connected, V would be open and closed in it, so V = R²∖∂V and U = ∂V, impossible since U ⊃ B(0,r). So Γ is a Jordan curve, ∂V = Γ, and B(0,r) is inside Γ, in the sense that
Γ does not meet the interior of B(0,r). Γ does not touch the circle |x|=r, by (S1). Hence both curves parallel to Γ at a small distance are circuits around B(0,r), and one of them lies in {F>0}. So almost surely {F>0} contains a circuit around
B(0,r), which is contained in some A(0;r,R), and p(r,R)↑1 as R→∞.

**(ii)⇒(iii)** is trivial. **(iii)⇒(i).** Let E_j be the event that {F>0}∩A(0;r_j,R_j) contains a circuit around B(0,r_j). P(limsup E_j) ≥ limsup P(E_j) ≥ c. On limsup E_j every component N of {F<0} is bounded: N meets B(0,r_j) for all large j, and for infinitely many
of them N cannot cross the circuit, so N lies inside it. The event that all components of {F<0} are bounded is translation invariant and has probability ≥ c > 0; by (S2) it has probability 1, and by (S3) the same is true for {F>0}. This is (i).

**Last statement.** If (i) fails, then (iii) fails: for no c>0 is there a sequence r_j→∞, R_j>r_j with p(r_j,R_j) ≥ c. This says sup_{R>r} p(r,R) → 0 as r→∞. ∎

## 3. Theorem B

Let z_1,…,z_m be points on the circle |x| = (K+1)R such that consecutive ones (cyclically) have distance ≤ R; this is possible because m ≥ 2π(K+1). Let N_i be the event that {F>0} does not cross A(z_i;R,(2K+1)R), and Q_i the event that at least two components of
{F>0}∩A(z_i;2R,(K−1)R) meet both boundary circles. P(N_i) = p(R,(2K+1)R) by (1.1), P(Q_i) = a_4(2R,(K−1)R).

*Claim: if none of the events N_i, Q_i occurs, then {F>0}∩A(0;R,(2K+1)R) contains a circuit around B(0,R).* Since N_i does not occur, there is a path X_i in {F>0} from a point a_i with |a_i−z_i| = R to the circle |x−z_i| = (2K+1)R, X_i ⊂ A(z_i;R,(2K+1)R). Let
B_i = B(z_i,(K−1)R) and A_i = A(z_i;2R,(K−1)R). The point a_i lies in B(z_i,2R) and X_i leaves B_i, so the initial piece of X_i up to the first exit from B_i contains a crossing of A_i. The point a_{i+1} lies in B(z_{i+1},R) ⊂ B(z_i,2R), and X_{i+1} leaves
B_i, because B_i ⊂ B(z_{i+1},KR). So the initial piece of X_{i+1} up to the first exit from B_i also contains a crossing of A_i. Since Q_i does not occur, both crossings lie in the same component of {F>0}∩A_i. So a_i and a_{i+1} are joined by a path Y_i in {F>0}∩B_i
(i=1,…,m, a_{m+1}=a_1). The disc B_i is convex and is contained in {2R ≤ |x| ≤ 2KR}. So in R²∖{0} the path Y_i is homotopic (with fixed ends) to the segment [a_i,a_{i+1}]. The closed polygon a_1a_2…a_m is homotopic in R²∖{0} to z_1z_2…z_m: move a_i to z_i linearly; the segments stay in the convex
sets B(z_i,2R), which do not contain 0 since K+1>2. So the closed curve Y_1Y_2…Y_m has winding number ±1 about 0. It lies in {F>0} and in A(0;2R,2KR). ∎(Claim)

The claim gives 1 ≤ m p(R,(2K+1)R) + m a_4(2R,(K−1)R) + p(R,(2K+1)R), which is the inequality. If liminf a_4(2R,(K−1)R) < 1/m, there are c>0 and R_j→∞ with p(R_j,(2K+1)R_j) ≥ c, and Theorem A gives that all components of R²∖Z are bounded. Then all level lines are bounded, for all
levels simultaneously: an unbounded component of {F=t}, t≠0, is a connected unbounded subset of R²∖Z; and if a component of Z is unbounded, it is a properly embedded line, and the component of {F>0} adjacent to it is unbounded. ∎

## 4. Theorem C

Suppose the hypotheses. By the two symmetries the law of F is invariant under all isometries of the square [−1,1]²; by stationarity crossing probabilities do not change under translations. η(k,q) and s_0(k,q) are the numbers of the hypothesis. The fixed numbers k below are at most 44, so for s ≥ s_1 all of
them can be used. A path means a path in {F>0}.

**4.1.** Let B_s = [−s/2,s/2]². By (S4)(b), (S3) and the symmetry (x_1,x_2)→(x_2,x_1) the probability that {F>0} crosses B_s from left to right is 1/2; the same holds from bottom to top. For a segment J ⊂ {s/2}×[−s/2,s/2] let H_s(J) be the event that a component of {F>0}∩B_s meets the left side and J. We write [α,β] for
{s/2}×[α,β]. By reflection P(H_s[0,s/2]) ≥ 1/4. Let
 φ_s(α) = P(H_s[0,α]) − P(H_s[α,s/2]), 0 ≤ α ≤ s/2.
φ_s is non-decreasing, and it is continuous, since F ≠ 0 at the point (s/2,α) almost surely, so that the indicators are almost surely constant near α. Put α_s = s/4 if φ_s(s/4) < 1/8 ("first case"), and otherwise α_s = min{α ∈ [0,s/4] : φ_s(α) ≥ 1/8} ("second case"). Then
 (P1) P(H_s[α,s/2]) ≥ 1/16 for 0 ≤ α ≤ α_s;   (P2) in the second case P(H_s[0,α_s]) ≥ 1/8.
(P2) is clear. For (P1) let α>0 (α=0 is clear). Then φ_s(α) ≤ 1/8, so 1/4 ≤ P(H_s[0,α]) + P(H_s[α,s/2]) ≤ 1/8 + 2P(H_s[α,s/2]).

**4.2.** Call s *good* if the first case holds, or if the second case holds and α_s ≤ 2α_{2s/3}. *There are arbitrarily large good s.* Otherwise there is S such that for all s ≥ S: α_s ≤ s/4 and α_s > 2α_{2s/3} ≥ 0. Then 2^n α_S < α_{(3/2)^n S} ≤ (3/2)^n S/4 for all n, with α_S > 0, a contradiction.

**4.3.** *There is η_1>0 such that for every good s ≥ s_1 the rectangle [0,4s/3]×[0,s] is crossed by {F>0} from left to right with probability ≥ η_1.*
*First case.* For i = 0,1,2 consider in the square B_s+(0,is/2) the events: the left side is connected to the part {s/2}×[s/4,s/2]+(0,is/2) of the right side; the left side is connected to {s/2}×[−s/2,−s/4]+(0,is/2); the bottom is connected to the top. These are 9 connection events at scale s with probabilities ≥ 1/16 by (P1)
with α=s/4, reflection and 4.1. If all occur, the vertical crossing meets the two others, so there is a path γ_i in B_s+(0,is/2) that joins a point of {s/2}×[is/2−s/2,is/2−s/4] to a point of {s/2}×[is/2+s/4,is/2+s/2]. The heights of the ends satisfy low_i < low_{i+1} ≤ up_i < up_{i+1}, so the paths γ_i and γ_{i+1}, which lie in the
half-plane {x_1 ≤ s/2} and have interlaced ends on its boundary, meet. So γ_0∪γ_1∪γ_2 contains a path in [−s/2,s/2]×R from height ≤ −s/4 to height ≥ 5s/4, hence a vertical crossing of [−s/2,s/2]×[−s/6,7s/6]. Exchange the coordinates and translate.
*Second case, α_s ≤ 2α_{s'}, s' = 2s/3.* Let α = α_s/2 ≤ min(s/8,α_{s'}). Consider the events
 E: in the square [−2s/3,s/3]×[−s/2−α,s/2−α] the left side is connected to {s/3}×[−α,α];   E': the image of E under x_1→−x_1;
 four events in B_{s'} = [−s/3,s/3]²: H_{s'}[α,s'/2] and its images under x_1→−x_1, under x_2→−x_2 and under both;   the bottom-top crossing of B_{s'}.
The square in E is B_s+(−s/6,−α), so P(E) = P(E') = P(H_s[0,α_s]) ≥ 1/8 by (P2); the other events have probability ≥ 1/16 by (P1) for s'. All sides have length s or 2s/3 ≥ s/2, so these are 7 connection events at scale s. If all occur, there is a component κ of {F>0}∩B_{s'} that meets the four segments {±s/3}×[α,s/3], {±s/3}×[−s/3,−α]. The path given by E lies in
{x_1 ≤ s/3}, starts at x_1 = −2s/3, outside B_{s'}, and ends on {s/3}×[−α,α]; κ contains a path in B_{s'} from {s/3}×[α,s/3] to {s/3}×[−s/3,−α], which separates this segment from the starting point in the half-plane {x_1 ≤ s/3}. So the path of E meets κ, and by symmetry the path of E' meets κ. All this lies in
[−2s/3,2s/3]×[−s/2−α,s/2−α] (note s/2−α ≥ 3s/8 > s/3), which is therefore crossed from left to right.
In both cases the hypothesis gives the probability η_1 = min(η(9,1/16),η(7,1/16)).

**4.4. Circuits.** Let s ≥ s_1 be good. The set [−3s/2,3s/2]²∖(−s/2,s/2)² contains four rectangles 3s×s or s×3s along its sides. In the top one, [−3s/2,3s/2]×[s/2,3s/2], consider with x_j = −3s/2+js/3 the left-right crossings of [x_j,x_j+4s/3]×[s/2,3s/2], j=0,…,5, and the bottom-top crossings of [x_j,x_j+s]×[s/2,3s/2], j=1,…,5.
The square with number j+1 is contained in the rectangles j and j+1, so its crossing meets both horizontal crossings. If all occur, the top rectangle is crossed from left to right. The same for the other three rectangles gives 44 connection events at scale s with probability ≥ q := min(η_1,1/2). If all occur (probability ≥ c := η(44,q) for s ≥ s_1, with s_1 increased),
the four long crossings contain a circuit around B(0,s/2) in [−3s/2,3s/2]². So p(s/2,3s/√2) ≥ c for arbitrarily large s, and Theorem A, (iii)⇒(i), finishes the proof. ∎

*Remark.* Only the infinitely many good scales are needed; no estimate at all scales and no decay of a one-point connection is used.

## 5. Theorem D

By (S2) the event that some component of R²∖Z is unbounded has probability 1, and (i) of Theorem A fails. So sup_{R'>r}p(r,R')→0 as r→∞. By (1.1) the probability that A(0;R,KR) is not crossed by {F>0}, or not crossed by {F<0}, is at most 2p(R,KR) → 0 (this holds for every K>1). By Theorem B
a_4(2R,(K−1)R) ≥ (1−(1+m)p(R,(2K+1)R))/m, and p(R,(2K+1)R)→0. This gives the statement on a_4.

*Density of domains.* Let D_± be the union of the unbounded components of {±F>0}. The event {D_+∪D_−≠∅} has positive probability, so by (S3) {D_+≠∅} has positive probability, and by (S2) and (S3) D_+≠∅ and D_−≠∅ almost surely. D_+ is open, so E area(D_+∩[0,1]²) = P(0∈D_+) > 0 (otherwise area D_+=0 almost surely). By the ergodic theorem
area(D_+∩B(0,R))/(πR²) → P(0∈D_+) > 0 almost surely; the same for D_−.

*Unbounded nodal lines exist.* Let U, V be unbounded components of {F>0} and of {F<0}. In S² = R²∪{∞} let W be the component of the complement of the connected compact set Ū∪{∞} that contains V. Then ∂W is connected, ∂W ⊂ Z∪{∞}, and ∞ ∈ ∂W because V is unbounded; also ∂W ≠ {∞}, since otherwise W = R². If x ∈ ∂W∖{∞} were on a bounded component Γ of Z, then
Γ would be compact and open in Z, so ∂W∩Γ would be open and closed in ∂W, a contradiction to ∞ ∈ ∂W. So the component of Z through x is unbounded. Hence the length measure L of the union of the unbounded components of Z is almost surely not 0; it is a stationary random measure with E L([0,1]²) < ∞ (Kac-Rice), so E L([0,1]²) > 0, and L(B(0,R))/(πR²) → E L([0,1]²) > 0 by the
ergodic theorem. ∎
## 6. Theorem E

(in progress)

## 7. Proposition F

**(i)** Let n ≥ 1. The covariance of f_n is a multiple of P_n(cos d(x,x')), the vector (f_n(x),∇f_n(x)) is non-degenerate, and by Bulinskaya's lemma 0 is almost surely a regular value of f_n. So Z_n = {f_n=0} is a finite union of disjoint smooth Jordan curves (not empty, since f_n has mean 0). Let 𝒯 be the graph whose vertices are
the components of S²∖Z_n and whose edges are the components of Z_n, an edge joining the two components on its two sides. Every Jordan curve separates S², so every edge of the connected graph 𝒯 is a bridge: 𝒯 is a finite tree. The ends of an edge have opposite signs of f_n. The antipodal map ι acts on 𝒯, and f_n∘ι = (−1)^n f_n. An automorphism of a finite tree
either fixes a vertex, or exchanges the ends of exactly one edge and fixes no vertex and no other edge (consider the centre of the tree; the two halves at the exchanged edge are exchanged).

*n even.* ι preserves signs, so it cannot exchange the ends of an edge. So ι fixes a vertex Ω_n: −Ω_n=Ω_n. If it fixed two vertices, it would fix the path between them, hence an edge c together with its two sides. Then ι would map the closed disc bounded by c (one side) to itself and would have a fixed point by Brouwer's theorem, which is false. So Ω_n is unique.
*The curve γ.* Call a closed curve in Ω_n/±1 ⊂ S²/±1 odd if its lifts join a point x to −x. There is an odd closed curve, because Ω_n is connected and contains x and −x; take it smooth with finitely many transversal double points. If it has a double point, split it there into two closed curves; one of them is odd and has fewer double points. So there is a simple odd closed curve, and its
preimage in Ω_n is a simple closed curve γ with −γ=γ. If ι mapped one component of S²∖γ to itself, it would map its closure, a closed disc, to itself and would have a fixed point. So ι exchanges the two components, and γ separates p from −p for every p∉γ.
*n odd.* ι changes signs, so it fixes no vertex, and it exchanges the ends of exactly one edge and fixes no other edge. So exactly one component of {f_n=0} is invariant.

**(ii)** The random plane wave satisfies (G). Let N(0) be the component of {F≠0} that contains 0 (F(0)≠0 a.s.) and D = diam N(0) ∈ (0,∞]. Fix x_0 ∈ S², normalise Var f_n = 1, let g_n(y) = f_n(exp_{x_0}(y/n)), y∈R², and D_n = n·diam N_n(x_0). By rotation invariance E area{x: diam N_n(x) ≥ R/n} = 4π P(D_n ≥ R). The covariance P_n(cos d) of g_n converges to
J_0(|y−y'|) with all derivatives, uniformly on compact sets (Mehler-Heine; the functions are analytic and locally uniformly bounded in the complex domain), so g_n → F in law in C^1(B(0,R')) for every R'. By Skorokhod's theorem assume almost sure convergence.
*If D ≥ R+1, then D_n ≥ R for large n:* there are two points y,y' of N(0) with |y−y'| ≥ R+1/4 that are joined to 0 by paths in N(0)∩B(0,R+1/2) (if N(0) leaves this disc, take y=0 and y' on the circle |y'| = R+1/2). On these paths |F| ≥ const > 0, so g_n has the same sign there for large n, and distances on the sphere are n^{-1}|y−y'|(1+o(1)).
*If D < R−1, then D_n < R for large n:* for small ε>0 F has on the compact set {x : dist(x,N(0)) = ε} the sign opposite to that on N(0) (regular value, finitely many boundary curves). For large n the same holds for g_n, so the component of {g_n≠0} that contains 0 stays in the ε-neighbourhood of N(0).
So P(D≥R+1) ≤ liminf_n P(D_n≥R) ≤ limsup_n P(D_n≥R) ≤ P(D≥R−1), and lim_{R→∞} limsup_n E area{x: diam N_n(x)≥R/n} = 4πP(D=∞). By the argument in Section 5 (stationarity, Fubini) P(D=∞)=0 if and only if almost surely there is no unbounded component. ∎

## 8. Theorem G

**8.1. Two tools.** N_k(A) = {v : dist(v,A) ≤ k}. Paths are paths of 𝕋.
 (E1) Let A be a random finite set such that {A=A_0} is determined by σ|_{A_0} for every A_0 ("explored set"). By (T3), given A=A_0 and σ|_{A_0}, the restriction of σ to 𝕋∖N_k(A_0) has its unconditional law. So there is a colouring σ̃ with the law of σ (unconditionally) which coincides with σ on 𝕋∖N_k(A). We call the sites of 𝕋∖N_k(A) fresh.
 (E2) By (T4), for disjoint finite sets A, S we have P(σ=+ on S | σ|_A) ≥ δ^{|S|} (condition successively on all other sites). We use it for sites in N_k(A)∖A, which have not been looked at.
Let R(a,b) = {v∈𝕋: 0≤Re v≤a, 0≤Im v≤(√3/2)b}. It has one site with Re v ≤ 1/2 in every row (left side ℓ), similarly for the right side. For a≥1/2 two sites of R(a,b) can be joined by a geodesic of 𝕋 inside R(a,b). Vertical lines {Re v=a}, a∈½Z, are symmetry axes of 𝕋. h(·,b) is non-increasing: a crossing of R(a,b), stopped at the first site with Re ≥ a'−1/2, is a crossing of R(a',b).
Extremal paths: if there is a + path between two boundary arcs of a discrete simply connected domain, there is one closest to a complementary boundary arc; it is determined by the colours on the path and between the path and this arc.

**8.2. h(b/2,b) ≥ 1/2 for b ≥ 1.** Let Λ = {m+ne^{iπ/3} : 0≤m,n≤b}. Exactly one of the following exists: a + path in Λ from {m=0} to {m=b}; a − path in Λ from {n=0} to {n=b}. The reflection m↔n preserves 𝕋, so by (T1), (T2) both have probability 1/2. The + path starts at Re v ≤ b/2 and ends at Re v ≥ b. So it contains a crossing of {b/2≤Re v≤b, 0≤Im v≤(√3/2)b}, which is
the image of R(b/2,b) under the reflection in {Re v=b/2}.

**8.3. h(2a,b) ≥ ¼δ^{3k}h(a,b)² for a∈½N, b∈N.** Let R=R(2a,b), R_L=R(a,b), s the reflection in {Re v=a}, ℓ and r=sℓ the left and right side of R, τ_1, τ_2=sτ_1 the left and right half of the top row, β the bottom row. Let 𝓔_1 be the event that a + path in R joins ℓ to τ_2∪r, and 𝓔_2 = s𝓔_1.
*(a) P(𝓔_1) ≥ ½δ^k h(a,b).* With probability h(a,b) there is a + crossing of R_L; let g be the lowest one and A_g the set of sites of R_L on or below g; it is an explored set. g∪sg is a crossing of R. Let D be the set of sites of R above g∪sg, and
 N = {v∈D: Re v<a, dist(v,A_g)≤k}, N'=sN, N_0 = {v∈D: Re v=a, dist(v,A_g)≤k}.
If v∈D∖(N∪N'∪N_0), then dist(v,A_g)>k: this is clear for Re v≤a; and if Re v>a and dist(v,A_g)≤k, then a path of length ≤k from v to A_g crosses the axis, and reflecting its part to the right of the axis we get dist(sv,A_g)≤k, so sv∈N, v∈N'. So these sites are fresh. Define a colouring σ̂ of D∪g∪sg: + on N and g, − on N' and sg, independent fair signs on N_0 (and at the end of g if it is on the axis), and σ on the
fresh sites. By (T1), (T2), (E1), given g, the law of σ̂ is invariant under s combined with the change of all signs. By duality in the domain above g∪sg either a + path of σ̂ joins g to τ_2∪r, or a − path of σ̂ joins sg to τ_1∪ℓ, and not both. So the first event has conditional probability 1/2. On it let v be the last site of the path in g∪N∪N_0. After v the path consists of fresh sites that are + for σ.
If v∉g, a geodesic of length ≤k joins v to A_g in R_L (reflect parts to the right of the axis). Its first site in A_g belongs to g, because sites of R_L above g have no neighbours below g. The at most k sites of this geodesic before g (including v) have not been looked at, so by (E2) they are all + with conditional probability ≥ δ^k. Then 𝓔_1 occurs.
*(b)* On 𝓔_1 let π be the + path from ℓ to τ_2∪r closest to the arc τ_1 (the highest one), and A_π the set of sites of R on π or separated from β by π; it is an explored set, and sites of R∖A_π have neighbours in A_π only on π. If π ends in r, R is crossed. Otherwise r∩A_π=∅ and τ_1⊂A_π. Take σ̃ from (E1). With probability P(𝓔_2)=P(𝓔_1), σ̃ has a + path ζ in R from r to τ_1∪ℓ. If ζ does not meet N_k(A_π), it is
a crossing of R by σ. Otherwise let v be its first site in N_k(A_π). The sites before v are fresh, and v is joined to π by a geodesic in R with at most k sites (including v) which have not been looked at. By (E2) they are + with conditional probability ≥δ^k, and then R is crossed: ℓ, π, geodesic, ζ, r. So h(2a,b) ≥ P(𝓔_1)P(𝓔_2)δ^k ≥ ¼δ^{3k}h(a,b)². ∎(8.3)

**8.4. Crossings of long rectangles.** By 8.2 and 8.3 h(2^{j−1}b,b) ≥ c_j for all b≥1, j≥0, with c_0=1/2, c_{j+1}=¼δ^{3k}c_j². By monotonicity h(ϱb,b) ≥ c_{j+1} if ϱ ≤ 2^j. So inf_b h(ϱb,b)>0 for every ϱ, with a bound that depends only on ϱ,k,δ.

**8.5. Circuits.** *There are c_2>0 and w_0, depending only on k,δ, such that for every even w≥w_0 with probability ≥c_2 there is a + circuit around 0 in {w≤|v|≤5w}; the same for −.*
Let R_1 = {|Re v| ≤ 5w/2, −3w ≤ (2/√3)Im v ≤ −2w}, a translate of R(5w,w), and R_i its image under the rotation by π(i−1)/3, i=1,…,6 (indices mod 6). Each R_i lies in a strip S_i; "inner" is the side towards 0. R_i∩R_{i+1} is the rhombus Q_i=S_i∩S_{i+1}, both short sides of R_i have distance ≥ w/2 from Q_{i−1}∪Q_i, and R_i, R_j have distance ≥ w/4 if j≠i,i±1 (direct computation: Q_1 has the
real parts [w/2,2w], S_1∩S_3 has real parts ≥3w). A lengthwise crossing of R_i crosses Q_i from the side in S_i∩{inner boundary of S_{i+1}} to the opposite side, a lengthwise crossing of R_{i+1} joins the two other sides of Q_i. Let w_0 be large compared with k.
Explore as follows. γ_1 is the outermost lengthwise + crossing of R_1, A_1 is the set of sites of R_1 on γ_1 or on its outer side. For i=2,…,5: in R_i∖N_k(A_{i−1}) let γ_i be the outermost + path that joins the short side of R_i at R_{i+1} to a site at distance k+1 from A_{i−1}, and A_i the set of sites of R_i∖N_k(A_{i−1}) on γ_i or on its outer side. Given A_1,…,A_{i−1}, such a path exists with probability ≥ h(5w,w):
take σ̃ from (E1) for A_1∪…∪A_{i−1} (only A_{i−1} is within distance k of R_i); a lengthwise + crossing of R_i by σ̃, started at the short side at R_{i+1}, has to cross γ_{i−1} in Q_{i−1}, so it meets N_k(A_{i−1}), first on the inner side of γ_{i−1}. So the end of γ_i is joined to A_{i−1} by a path of k further sites, and the first site of A_{i−1} on it is on γ_{i−1} (the short sides of R_{i−1} are far away). In the last step, R_6, take a lengthwise
crossing ζ by σ̃ from the end at R_5 to the end at R_1; it crosses γ_5 before it comes near R_1, and then γ_1. Let v be its first site in N_k(A_1) and u the last site before v in N_k(A_5); between u and v it consists of fresh + sites, and u, v are on the inner sides of γ_5, γ_1. So with probability ≥h(5w,w)^6 all steps succeed, and then six sets of at most k sites, which have not been looked at (they are in N_k(A_i)∖A_i near the
corners Q_i), join the paths γ_1,…,γ_5,ζ to a circuit. By (E2) they are + with conditional probability ≥δ^{6k}. So c_2=(inf_b h(5b,b))^6δ^{6k}. All sites used are in {w≤|v|≤5w}. By (T2) the same holds for −.

**8.6. The cluster of 0.** Take w_j=8^jw_1, w_1≥w_0 even. The annuli {w_j≤|v|≤5w_j} have mutual distances >k, so the colourings of different annuli are independent by (T3). If the cluster of 0 has diameter ≥R, it reaches distance R/2 from 0, so for one of the two colours there is no circuit of this colour in any of the annuli with 5w_j<R/2. The probability is at most 2(1−c_2)^{#j} ≤ CR^{−c}, with C,c depending only on k,δ. ∎

