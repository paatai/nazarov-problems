Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): `saw-maximal-paths-2`, problem N210, part 2, Statements D, D′, F, G

Statements file: `blind_statements_A2.md`, md5 7a2a582c98b2f9684c2d0a87ad13cd36, opened 22 December 2026, 09:42 PT, after the final version of part 1. First version 09:56 PT, final version 10:04 PT.
**Level 1.** Used: the statements file, the rules, my own part 1 (`blind_reconstruction_A.md`, "P1" below) and standard facts on percolation. The hints file `blind_hints_A2.md` exists, but it was not opened. No other file of the target folder, no other target, no sheet, no git history.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **F** (deterministic) | **VALID.** Proof in Section 2; also checked exhaustively |
| **G** (longest traces) | **VALID**, with K_0 = 500 and h = 1 for every q ∈ (0, q_0] (Section 4) |
| **D** | **VALID** (Section 5). For typical configurations N_n ≥ 1 implies N_n ≥ 2^{δn}; no change of the configuration is needed |
| **D′** | **VALID** (Section 6). I prove it directly for every law with P(max) ≥ 1 − q_0; the "verified reduction" is not needed |

**Remarks.** (1) In F it is enough that no neighbour of o is the first or last site of s. (2) q_0 is absolute but very small in my proof (all sites of a square of side 60 are open with probability close to 1). (3) In D the numbers δ, n_0 depend on q, as stated.

## 2. Statement F

Let o = (0,0), N = (0,1), E = (1,0), S = (0,−1), W = (−1,0). All four are open. Suppose that some neighbour of o is in s and some is not. By symmetry let E ∈ s, N ∉ s. A neighbour of o that lies in s has two neighbours along s (it is not an end of s), and o is not one of them.
1. The step (E,(1,1)) would be a bump with the free sites o and N. So E is joined to (2,0) and (1,−1).
2. The step (E,(1,−1)) is not a bump, so S ∈ s. The turn E–(1,−1)–S would be free with y* = o. So S is joined to (0,−2) and (−1,−1).
3. The step (S,(−1,−1)) is not a bump, so W ∈ s. The turn S–(−1,−1)–W would be free with y* = o. So W is joined to (−2,0) and (−1,1).
4. The step (W,(−1,1)) is a bump with the free sites o and N. Contradiction. ∎

(`check_F.py`: among all local states without a bump and a free turn at o only two exist, the two "pinwheels"; in both all four neighbours are in s.)

## 3. Tools

**3.1 Percolation.** q_0 is small and absolute. A square of side 60 (of a fixed tiling) is *wide open* if all its sites are open. A site is *clean* if it and its four neighbours are open. By Peierls' argument, for p ≥ 1 − q_0:
 (P1) for fixed η > 0, with probability → 1 as K → ∞, the annuli of width ηK in a square of side K contain circuits of wide open squares (successive squares share a side), and any two such circuits are connected by a chain of wide open squares;
 (P2) for fixed η, with probability → 1 as R → ∞ the annuli of width ηR in a square of side R contain circuits of clean sites; the clean sites have an infinite cluster.

**3.2 Bands.** Let a circuit of wide open squares be given in which every square shares sides with exactly two others (a shortest circuit around an inner square). Its *band* Γ is the closed chain of squares of side 20 that runs through the centres: the central square of each wide open square, and the two squares of side 20 between the centres of successive ones. Two squares of Γ touch only if their distance along the chain is ≤ 2. So Z²∖Γ has a bounded part Int Γ and an unbounded part Ext Γ, their boundaries are simple closed polygons with sides of length ≥ 20, all sites of Γ and all sites at distance ≤ 20 from Γ are open. A square of side 20 between two centres is a *straight* piece: two opposite sides of it belong to the boundaries of Int Γ and Ext Γ.

**Lemma 2 (rerouting at a band).** *Let g be the place between the two middle rows (or columns) m, m+1 of a straight piece of Γ.*
 *(a) Let s be a path whose first and last sites are in Ext Γ and that visits Int Γ. Put 𝓡 = Γ ∪ Int Γ. There are disjoint curves in the five layers of Γ next to Ext Γ such that the pieces of s in Ext Γ, visits of s to Γ, and these curves form one path from the first to the last site of s; the last piece of s in Ext Γ is its last part; and exactly one curve passes g, with one step parallel to the boundary, on ring 0 or ring 1; in the rows m, m+1 no other site of the new path in Γ is deeper in 𝓡 than this step.*
 *(b) Let u be a path whose first and last sites are in Ext Γ and that visits Int Γ. There are disjoint curves in the five layers of Γ next to Int Γ such that u ∩ Int Γ, visits of u to Γ, and these curves form one path that contains u ∩ Int Γ and has its two ends in the rows m and m+1, on ring 0 or ring 1 of Γ (counted from Int Γ); in these two rows no other site of it in Γ is farther from Int Γ than these ends.*

*Proof.* (a) This is the proof of Statement B in P1, Section 2, with the polygon 𝓡 instead of the square: active ports, glued visits (contained in the sets W at the corners of 𝓡 with interior angle 90°), Lemma 1, arcs of level 0 on ring 0 and of level 1 on ring 1. At a corner with interior angle 90° the picture inside a square of side 5 is the one of P1, 2.3, so the check there applies. At a corner with interior angle 270°, say 𝓡 = {x ≥ 0 or y ≥ 0} near the corner, ring 0 is the path …,(0,−2),(0,−1),(0,0),(−1,0),(−2,0),…, ring 1 is the path …,(1,−2),(1,−1),(1,0),(1,1),(0,1),(−1,1),…; they are disjoint, every entry site (0,−j), (−j,0), j ≥ 1, has its own neighbour on ring 1, and (0,0) is not an entry site. So there is no conflict. Lemma 1 gives the system in which exactly one arc covers g. As s visits Int Γ, there are active ports.
 (b) Now 𝓡 = Γ ∪ Ext Γ. The first and the last visit of u to 𝓡 contain the ends of u; they are active, and they are dropped. So all pieces of u outside 𝓡 (joined by the glued visits) have two active ports, and E is a non-crossing matching of all active ports. Add two virtual ports a, b next to each other at g and take the system of Lemma 1 in which no arc covers the gap (a,b). Then no arc contains a or b (it would cover this gap too), and the arcs that end at a and b arrive at g from the two sides. The drawing is the same as in (a) (only the rings near the boundary polygon are used). ∎

*Test* (`polygon_test.py`): random polygons made of 2 to 7 squares of side 20, random self-avoiding paths, up to 132 active ports; 2340 cases of (a) and 950 cases of (b) in the runs with seeds 2, 3, 4, 5. In every case the program builds the new path and confirms all properties stated in the lemma.

**3.3 Traces.** m(Q) and m^h(Q) are subadditive: if Q is divided into squares Q_i, then the ends of s are outside every Q_i, |s∩Q| = Σ|s∩Q_i| and X_Q(s) ≥ ΣX_{Q_i}(s). They depend only on the sites of Q. So the limits ρ = lim E m(Q)/K² and ρ^h = lim E m^h(Q)/K² exist, and by the law of large numbers (upper bound by the sum over the Q_i, lower bound from the expectation) m(Q)/K² → ρ and m^h(Q)/K² → ρ^h in probability. ρ > 0: with probability → 1 the wide open squares in Q have a connected component (common sides) that contains at least half of the squares and touches the boundary of Q; the union of its squares has a Hamiltonian cycle (divide it into cells of side 2 and go around a spanning tree of the cells); open this cycle at the boundary of Q.

## 4. Statement G

**4.1 The pattern.** Let K_0 = 500, B = {0,…,499}² (translated), D_B = {6,…,493}², e_1 = (6,250), e_2 = (6,251). A *room* is a 3×3 block of open sites that has exactly two open neighbouring sites in B, one at a corner site d_1 of the block and one at the opposite corner site d_2. There is a path r in D_B from e_1 to e_2 that passes 14400 disjoint rooms, each of them from d_1 to d_2 through all its 9 sites, such that the rooms are rooms if D_B∖r is closed (`pattern.py` constructs it and checks these properties, with all open sites of B taken into account; the rooms form rows, which r passes one after the other, and they have distance ≥ 2 from B∖D_B). Pattern P: all sites of B∖D_B are open, the open sites of D_B are the sites of r. |B∖D_B| = 11856 < 14400.
 (4.1) *Let s be a path with ends outside B and open in B, not changeable in B. Then |s∩B| ≤ |r| − 1.* Indeed, s can enter or leave a room only by the two steps at d_1 and d_2. So it visits a room at most once, and then from d_1 to d_2 (or back). If it contains all 9 sites of the room, then it passes the block from d_1 to d_2 along a Hamiltonian path. There are exactly two such paths (along rows or along columns), so s is changeable in B. Hence s misses a site in each room, |s∩B| ≤ |r| − 14400 + 11856.

**4.2 Good squares.** Let η = ρ/100. For a large R a square T of side R is *good* if
 (T1) m(T) ≥ (ρ/2)R²;
 (T2) there is a circuit 𝒞_1 of clean sites at depth between ηR and 2ηR;
 (T3) inside 𝒞_1 there is a square B_T of side K_0 with the pattern P, with all sites at distance ≤ L from B_T outside B_T open, and there is a path of clean sites from ring 2 of B_T to 𝒞_1.
*P(T is good) → 1 as R → ∞ (q ∈ (0,q_0] fixed).* (T1): 3.3. (T2): (P2). (T3): the pattern with its open surroundings has positive probability; given the pattern, ring 2 of B_T is connected to infinity by clean sites with probability ≥ 1/2, if L is a large constant (Peierls). By ergodicity such a B_T exists in the middle of T with probability → 1. The clean path to infinity must cross 𝒞_1.

**4.3 Improvements.** Let s be a path with ends outside Q, open in Q, and T ⊂ Q a good square.
 (4.2) *If s∩𝒞_1 = ∅, then |s∩T| ≤ 8ηR²*, because s cannot enter the part of T inside 𝒞_1.
 (4.3) *If s∩𝒞_1 ≠ ∅, then at least one of the following holds: (α) s is changeable in a square of side K_0 in T; (β) T contains a bump of s; (γ) there is a path s′ with s′∖B_T = s∖B_T, open in B_T, with |s′∩B_T| ≥ |s∩B_T| + 1, with the same first and last site, that contains all steps of s between two sites outside B_T.*
 *Proof.* Suppose neither (α) nor (β). Let 𝒞_T be the union of 𝒞_1, the clean path of (T3) and ring 2 of B_T; it is connected and all its sites are clean. For o ∈ 𝒞_T∖s there is no free turn with y* = o (it gives (α), as K_0 ≥ 5 and R is large) and no bump whose square contains o. The ends of s are outside Q. So by F: if o has a neighbour in s, then all four neighbours are in s. Going along 𝒞_T from a site of s we see that every site of 𝒞_T is in s or has all its neighbours in s. So s contains sites of B_T near the middle of a side of ring 2, i.e. s has a visit to B_T that is not contained in one of the corner sets W of P1. This is what the proof of Statement B(a) needs ("s visits D" is used there only for this). All sites of B_T∖D_B are open. So there is s′ with s′∖B_T = s∖B_T and s′∩D_B = r, and by (4.1) |s′∩B_T| ≥ |r| ≥ |s∩B_T| + 1. This is (γ). ∎
 In case (β) the replacement (u,v) → (u,u+e,v+e,v) adds two sites. Improvements (β), (γ) in different squares T can be made one after the other: the steps outside the changed square are kept, so bumps and visits in the other squares do not change.

**4.4 Conclusion.** Let Q have side K, divided into squares T of side R (up to O(KR) sites). R is fixed so large that P(T is good) ≥ 7/8 and E m(T) ≤ (1+1/40)ρR². With probability → 1 as K → ∞ at least (3/4)(K/R)² squares are good, and Σ_T m(T) ≤ 1.05ρK². Let s attain m^1(Q), so |s∩Q| = m^1(Q) + X_Q(s). Let v be the number of good T with s∩𝒞_1(T) ≠ ∅.
 *v ≥ (1/4)(K/R)².* At most X_Q(s) of these squares have (α). In the others make the improvements. The new path has its ends outside Q and is open in Q. So m(Q) ≥ |s∩Q| + v − X_Q(s) = m^1(Q) + v ≥ m^1(Q) + K²/(4R²).
 *v < (1/4)(K/R)².* Then at least (1/2)(K/R)² good squares have |s∩T| ≤ 8ηR² = 0.08ρR² ≤ m(T) − 0.42ρR². So m^1(Q) ≤ |s∩Q| ≤ Σ_T m(T) − 0.21ρK² + O(KR) ≤ 0.85ρK².
By 3.3, ρ^1 ≤ max(ρ − 1/(4R²), 0.85ρ) < ρ. This is G with h = 1. ∎

## 5. Statement D

Let q ∈ (0,q_0], K_0 = 500, c_0 = (ρ − ρ^1)/4 > 0, η = c_0/40. "Changeable" means changeable in a square of side K_0 as in G.

**5.1 Good squares.** A square Q of side K is *good* if
 (Q1) m(Q) − m^1(Q) ≥ 3c_0K²;
 (Q2) there are circuits of wide open squares at depth between ηK and 2ηK and between 3ηK and 4ηK, and a chain of wide open squares that connects them. Let Γ_1 (outer) and Γ_2 (inner) be their bands.
P(Q is good) → 1 as K → ∞ by 3.3 and (P1); the property depends only on the sites of Q.

**5.2 A long path in Q.** *Let Q be good, and let g_1 be the place of a suitable straight piece of Γ_1. There is an open path r_Q that begins and ends in the two middle rows at g_1 on the side of Ext Γ_1, crosses Γ_1 in these rows, lies otherwise in Int Γ_1, has |r_Q| ≥ m(Q) − 16ηK², and contains a turn y whose site y* is open, not in r_Q, and in Int Γ_1.*
*Proof.* Let u attain m(Q). As m(Q) > 16ηK², u visits Int Γ_2. Lemma 2(b) for Γ_2 gives one path that contains u∩Int Γ_2 and has both ends at a place g_2 of a straight piece of Γ_2. It has at least m(Q) − 16ηK² sites, because Q∖Int Γ_2 has depth ≤ 4ηK. Continue both ends across Γ_2 in the two middle rows, then as two neighbouring parallel paths through the chain of wide open squares to Γ_1, and across Γ_1 at g_1. The parts of wide open squares outside the bands are at least 20 wide, so there is room for this double path and for one more turn y with free y*. ∎

**5.3 Rerouting.** *Let Q be good and s an open path with ends outside Q that visits Int Γ_1, with X_Q(s) = 0. Then there is an open path s′ from the first to the last site of s with s′∖Q = s∖Q, which contains all steps of s between two sites outside Q, ends with the last piece of s outside Q, has |s′| > |s|, and has in Q a turn y with y* ∉ s′ open.*
*Proof.* Lemma 2(a) for Γ_1 and s; insert r_Q into the curve that passes g_1. The other new parts lie in the outer five layers of Γ_1 or are visits of s at the corners of Γ_1; so y* ∉ s′. We have |s′| − |s| ≥ |r_Q| − |s∩Q|, and |s∩Q| ≤ m^1(Q) + X_Q(s) ≤ m(Q) − 3c_0K². So |s′| − |s| ≥ 3c_0K² − 16ηK² > 0. ∎

**5.4 End of the proof.** Use the three tilings by squares of side K, shifted by j⌊K/3⌋(1,1), j = 0, 1, 2. As in P1, 3.4 (with D replaced by the set of depth ≥ 4ηK, 4η < 1/12): for every path s from 0 with n sites there is a tiling j such that at least v/48 of the v ≥ n/K² squares visited by s are visited at depth ≥ 4ηK. For K large, with probability ≥ 1 − e^{−cn}, in each tiling every connected set of v ≥ n/K² squares that contains the square of 0 has at most v/200 squares that are not good. Let ω be such a configuration, N_n(ω) ≥ 1, and s an open path with n sites from 0. So there is a set 𝒬 of at least δ_1n good squares of one tiling, δ_1 = 1/(100K²), that s visits at depth ≥ 4ηK (so s visits Int Γ_1) and that do not contain 0 or s_n.
 *Case I: X_Q(s) ≥ 1 for at least half of Q ∈ 𝒬.* Then s is changeable in δ_1n/2 disjoint squares of side K_0. The changes can be combined freely, so N_n ≥ 2^{δ_1n/2}.
 *Case II: X_Q(s) = 0 for at least half of Q ∈ 𝒬.* Let k = ⌈δ_2n⌉ with δ_2 so small that k of these squares can be chosen that do not meet the last kK² sites of s. Apply 5.3 in these squares one after the other (the path does not change in the other squares, and its visits there remain the same). The result is an open path s′ from 0 with n + E sites, 0 ≤ E ≤ kK², whose last kK² sites are the last kK² sites of s. Delete the last E sites. The path ŝ has n sites, is open, starts at 0, and has in each of the k squares a turn y with y* open, not in ŝ. The k replacements y → y* are independent of each other. So N_n ≥ 2^k.
Hence P(1 ≤ N_n < 2^{δ′n}) ≤ e^{−cn} with δ′ = min(δ_1/2, δ_2), for all large n. This is D (take δ < min(δ′, c)). ∎

## 6. Statement D′

Let P(w_0 = max) ≥ 1 − q_0; if this probability is 1, all paths are maximal and N_n^max ≥ 2^{n−1}. Otherwise call a site open if w has its largest value, c = max − w ≥ 0, c_min > 0 the smallest and c_max the largest positive value of c. Maximal paths are the paths with n sites from 0 of minimal cost.
*Few closed sites.* Let ε > 0. With probability ≥ 1 − e^{−c(ε)n} the infinite open cluster has a site x at distance ≤ εn from 0. Let γ be an infinite open self-avoiding path from x. Go from 0 on a shortest lattice path towards x until it meets γ for the first time, then along γ. So the minimal cost is ≤ 2εc_max n, and a maximal path s has at most ε′n closed sites, ε′ = 2εc_max/c_min.
*Conclusion.* Choose ε such that ε′ ≤ δ_1/4. In 5.4 take a maximal path s and only those Q ∈ 𝒬 in which all sites of s are open (at least 3δ_1n/4 squares); 5.3 needs only that s is open in Q. In Case I the changed paths have the same cost. In Case II the new parts of s′ are open; so s′ and ŝ have cost ≤ cost(s), ŝ is maximal, and so are the 2^k paths obtained from it. Hence P(N_n^max < 2^{δ′n}) ≤ e^{−cn}. ∎

(This also shows the implication D ⇒ D′ in the range p ≥ 1 − q_0 without the reduction quoted in the statements file.)

## 7. Literature (searched after the proofs were written, 10:01 PT)

Two web searches; no text of this project appeared. Lacoin (arXiv:1203.6051, 1212.4641) studies the growth rate of the number of open self-avoiding paths on the infinite cluster; Garet, Gouéré and Marchand (arXiv:1312.2571) treat oriented percolation. Both work on the event that 0 is in the infinite cluster (or that oriented percolation occurs). The difficult part of D is different: finite clusters of size about n have probability e^{−c√n}, which is much larger than e^{−δn}, so the longest paths of finite clusters must be counted too. I found no published proof of D, D′ or G. The search was short.

## 8. Files

`code_blind_A2/`: `pattern.py` constructs and checks the pattern of 4.1 (part of the proof); `check_F.py`, `reflex.py`, `polygon_test.py` are checks; results in `outputs.txt`. The corner check used in Lemma 2 is `code_blind_A/corner.cpp` (part of the proof). `polygon_test.py` uses `endtoend.py` of part 1.
In the version of 09:56 PT `pattern.py` did not take the open sites of B∖D_B into account, and the lowest rooms touched them. This is corrected; the number of rooms did not change.
