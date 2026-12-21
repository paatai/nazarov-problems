# Constructor D — target `fiid-matchings` (problem N196): tricosm and hexacosm, S = {t^{±1}, e₁^{±1}}

Curated by Paata Ivanisvili

STATUS: PROVED — main target, both groups (Theorem A: Borel perfect matching for every free Borel action, hence an FIID perfect matching); extension to all generating sets PARTIAL (Theorems B, B″, D, D′, D″ and Corollaries C, C′, D‴, F; the generating sets left by B, B″, C′ are characterised in Lemma 6.1; Corollary D‴ settles every generating set that contains t^{±2}, through a new four-phase switching lemma T* with bridge columns, and Corollary F extends this by automorphisms to every generating set with an element of t-exponent ±2 in the tricosm, and with an element (w,2), w ∈ (I+ρ)Z², in the hexacosm; precise missing lemma O2 for the rest, in §6.5)

Version 2 (2026-12-21, 4:37 AM PST): applies the nine required fixes of `audit_hostile_D.md` and nothing else. (1) §2, Weilacher's Problem 4. (2) §6.3, the C′ example is covered by C′ but not by B or B″ (D‴ also covers it). (3) §6.4, the model of Proposition 6.3 also allows a-edges inside a column. (4) §6.4, "within the model of Proposition 6.3". (5) "a smallest example (|S| = 4)" in the ledger and §8, with the open 4-element sets added in §8 and in O2. (6) §8, what the results leave. (7) §8, the scope of Proposition 6.3, and O2 called a sufficient missing lemma. (8) §8, the asi hypothesis in the method note. (9) Theorem D″ case 4, positions renamed x₂, x₂′. Version 1 was dated 3:27 AM PST.

Started 2026-12-21, 12:54 AM PST. This version: 2026-12-21, 3:27 AM PST (Pacific time).

## Claims ledger

| id | statement | tag | depends on |
|---|---|---|---|
| L | No refereed paper or preprint found that settles the target (search in §2) | [numerical] (search evidence only) | — |
| I1 | Every free Borel action of Γ has Borel asymptotic separation index ≤ 1 (for the graph metric of any finite generating set) | [proved] by import: CJMST Thm 1.3 (= Thm 6.4) and Thm 4.8(a); hypotheses checked in §3.3 | CJMST |
| T | Switching lemma: a "column system" (H1)–(H2) gives a Borel perfect matching of the Schreier graph of every free Borel action with asi ≤ 1 | [proved] (new; §4) | I1 only for the corollaries |
| A | Γ tricosm or hexacosm, S = {t^{±1}, e₁^{±1}}: every free Borel Γ-action has a Borel perfect matching of its Schreier graph; Cay(Γ,S) has an FIID perfect matching | [proved] (§5) | T, I1 |
| B | Same conclusion for every finite symmetric generating set S containing an element of odd t-exponent and a non-trivial element of the translation subgroup Z² | [proved] (§6.1) | T, I1 |
| B″ | Same conclusion for every S containing an element a of t-exponent ±1 and an element b of even t-exponent with b ∉ ⟨a⟩ | [proved] (§6.2) | T, I1 |
| C, C′ | If the elements of S of odd t-exponent generate a subgroup of finite index (in particular, if every element of S is odd), Cay(Γ,S) has an FIID perfect matching | [proved] by import: BKS Thm 1.4 applied to that subgroup, plus induction to Γ (§6.3) | BKS |
| 6.1 | S is covered by none of B, B″, C′ iff S has no non-trivial translation, every odd element of S has \|h\| ≥ 3, and the odd elements generate a subgroup of infinite index | [proved] (§6.4) | — |
| 6.2 | A perfect matching of Cay(Γ,S) with exactly two left translates is a rung matching R_π(a) of an odd a ∈ S | [proved] (§6.4) | — |
| 6.3 | For the tricosm and S = {(e₁t³)^{±1}, (t²)^{±1}}: with the two rung phases of e₁t³, bridge gadgets through the columns of the other two height classes, with phases fixed by zones, cannot serve both orientations of a run under a fixed pairing | [proved] within the model stated in §6.4 | 6.2 |
| 6.4 | The free set of a phase-changing buffer component has even size if the component separates its A-side from its B_far-side | [proved]; whether every buffer component separates is open and not claimed | — |
| T* | Switching lemma with a finite left-invariant family of rung phases, transition systems and bridge columns ((H1\*)–(H2\*)) | [proved] (new; §4.5) | proof of Lemma T |
| D | Tricosm, S = {(e₁t³)^{±1}, (t²)^{±1}} (a smallest example (|S| = 4) of Lemma 6.1): Borel perfect matching for every free Borel action; FIID perfect matching | [proved] (new; §6.5) | T*, I1 |
| D′ | Tricosm or hexacosm, S ∋ t^{±2} and an element (w,h) with h odd, w ≠ 0: same conclusion | [proved] (new; §6.5) | T*, I1 |
| D″ | Tricosm or hexacosm, S ∋ t^{±2}, t^h with h odd, and an even element (w_b,h_b) with w_b ≠ 0: same conclusion (two bridges per pair) | [proved] (new; §6.5) | T*, I1 |
| D‴ | Tricosm or hexacosm, every finite symmetric generating set S ∋ t^{±2}: same conclusion | [proved] (new; §6.5) | D′, D″ |
| F0 | If 𝒢_{S₀} has Borel perfect matchings for all free Borel actions, so does 𝒢_{φ(S₀)} for every automorphism φ | [proved] (§6.5) | — |
| F | Tricosm: every S with an element of t-exponent ±2; hexacosm: every S with an element (w,2), w ∈ (I+ρ)Z²: same conclusion. In the hexacosm no other element of t-exponent 2 is an automorphic image of t^{±2} | [proved] (new; §6.5) | D‴, F0 |
| O1 | Finite extension across buffer components (non-constructive route) | open; not needed for the example after D (§6.4) | — |
| O2 | The generating sets of Lemma 6.1 not covered by F (e.g. tricosm S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}}, hexacosm S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}): transition systems (H2\*) for some even c ∈ S | open; precise missing lemma in §6.5 | — |
| N | Torus implementations of Lemma T yield perfect matchings: 22 instances for S = {t^{±1}, e₁^{±1}} and 20 instances for S = {t^{±1}, (t²e₁)^{±1}} (skewed switches in the hexacosm), both groups; the 12 ordered transitions of Theorems D and D′ (9 elements a per group for D′) are valid local gadgets; the full construction of Lemma T* with the transition systems of D′ and of D″ yields perfect matchings on tori (36 and 54 instances, both groups, all four cases); negative controls fail | [numerical] (§7) | `code_D/switch_torus.py`, `code_D/switch_general.py`, `code_D/gadget_check.py`, `code_D/gadget_check_general.py`, `code_D/switch_four_phase.py` |
| E | Finite extension for the example of Proposition 6.3, torus tests: with r = 0 the free sets of all 1731 phase-changing buffer components at R = 8 have perfect matchings, while at R ≤ 6 there are 5 failures among 2633; with a collar (r = 1 or 2 at R = 4, r = 1 at R = 6) all configurations complete (weak test, one large component each) | [numerical] (§6.4, §7) | `code_D/extension_test.py` |

## §0 Readings

`targets/ROLES.md`; `targets/SIXTH_PASS_CANDIDATES.md` §4; the N196 sheet (item (4), "Still open"); `constructor_C.md`
(C2.1(6), §9 item 2, Remark R, C4, J1); `constructor_B.md` (Prop. 4.1 cut parity, Prop. 4.3 slab criterion, Lemma 2.1);
`AUDIT.md`. Papers (downloaded to /tmp only): Weilacher arXiv 2104.14646; Bowen–Kun–Sabok arXiv 2106.01988;
Conley–Jackson–Marks–Seward–Tucker-Drob arXiv 2009.06721.

## §1 What happened to the planning-note routes

* The slab route (pair the layers locally into two-layer bipartite slabs, then repair the interfaces) was not used. Every
  version of it I tried ran into the same issue: a finite "free" region must have even size and a perfect matching, and
  a local rule cannot guarantee that. Remark R (a fractional matching with bipartite, nowhere two-ended support) was not needed.
* The proof below uses instead Weilacher's asi_B = 1 scheme for edge colourings (Israel J. Math. 2024, §4.2, Lemmas 4–8:
  "protocols" on regions and "parity swaps by borrowing" in pairs of parallel orbits). It is adapted to perfect
  matchings of our non-abelian, non-bipartite graphs. The new point is the switching lemma (Lemma T). The columns are paired
  **before** any region is looked at, and the two columns of a pair always switch phase together, by one horizontal domino.
  So holes always come in matched pairs, and the parity problem of the slab route never arises.
* Superseded remark from the 1:09 version: bubbles with flat plates would force a toast. That restriction is unnecessary,
  because the regions used below are arbitrary finite sets.

## §2 Literature (1:00–1:40 AM)

* **Weilacher**, "Borel edge chromatic numbers of Schreier graphs", arXiv 2104.14646 (Israel J. Math. 2024). Theorem 1:
  χ′_B ≤ |S|+1 for polynomial-growth groups without generators of odd order. That is a Vizing-type bound and does not
  give a perfect matching. Theorem 2: abelian groups only. Problem 4 asks whether the bound |S| + 1 can be attained for
  a group that is not a finite extension of Z (by his Theorem 2 it is not attained for abelian groups). Showing
  χ′_B = |S| for our (Γ, S) would give |S| disjoint Borel perfect matchings; that is stronger than our question and
  open. **It does not settle the target.** His §4.2 supplies the scheme adapted here (his Lemma 8 structure: X = U₁ ⊔ V, V₁ = X ∖ B(U₁,·), finite
  "buffer" components). Lemma T below is proved from scratch and does not use his lemmas.
* **Bowen–Kun–Sabok**, arXiv 2106.01988: bipartite graphings only; Theorem 1.4 classifies FIID perfect matchings of
  *bipartite* Cayley graphs; Question 1.5 (one-ended amenable, general) is open. Our G is not bipartite.
* **CJMST**, arXiv 2009.06721: Theorem 1.3 / 6.4 (finite Borel asymptotic dimension for free Borel actions of, among others,
  polycyclic groups) and Theorem 4.8(a) (finite Borel asymptotic dimension implies asi ≤ 1). Used as the black box I1.
* **OpenAlex**: all 26 citers of BKS (to 2026-11-23), checked by title, with abstracts for the relevant ones: 2501.07352
  (Borel fractional perfect matchings, quasi-transitive amenable), 2608.16464 (measurable matroids; recovers
  Lyons–Nazarov), 2611.31136 (common tiles via BKS), 2308.14941 (Borel LLL for finite asi; it applies to LCLs solvable
  by efficient randomized distributed algorithms, and perfect matching is not known to be of that kind here, since on finite
  tori the parity constraint is global), 2302.04727 (polynomial
  growth: hyperfiniteness, toast), 2501.17445 (LCLs on Zⁿ), 2401.13866 (Borel perfect matchings for Zⁿ-shifts), 2608.15422
  (commuting functions). None treats non-bipartite Cayley graphs of non-abelian groups.
* **arXiv API** keyword searches ("perfect matching" with factor of iid / Cayley graph / one-ended / Borel / measurable /
  polynomial growth / amenable / Schreier graph / toast / "Lyons and Nazarov"): no paper settles the target.
* **Verdict: not known**, as far as this search reaches. The policy clause about an unrefereed AI-generated manuscript does
  not apply: no solution claim of any kind was found.

## §3 Setting

### 3.1 The groups and the graph

Γ = Z² ⋊_ρ Z, (v,n)(w,m) = (v + ρⁿw, n+m), with ρ = ((0,−1),(1,−1)) (tricosm, order 3) or ρ = ((1,−1),(1,0))
(hexacosm, order 6). t = (0,1), e₁ = (e₁,0), and h(v,n) := n is the t-exponent. Let χ := h mod 2 : Γ → Z/2, a surjective
homomorphism. Since H₁ is Z ⊕ Z/3 (tricosm) or Z (hexacosm), χ is the only non-trivial homomorphism Γ → Z/2. This is used
only in Lemma 6.2. Two facts are used repeatedly:

* (F1) For g = (y,k) and u ∈ Z²: g⁻¹(u,0)g = (ρ^{−k}u, 0). [Indeed (y,k)⁻¹ = (−ρ^{−k}y, −k) and
  (−ρ^{−k}y, −k)(u,0)(y,k) = (ρ^{−k}u, 0).]
* (F2) Σ_{r=0}^{o−1} ρ^r = 0 for o = ord ρ ∈ {3,6}, since ρ has no eigenvalue 1. Hence (w,k)^o = (0, ko) whenever ρ^k has
  order o. In particular t³ is central in the tricosm group, t⁶ is central in the hexacosm group, and t³ acts on Z² by −I
  in the hexacosm group.

Cayley graphs use right multiplication, with edges {g, gs}, s ∈ S. For S = {t^{±1}, e₁^{±1}}, (v,n)·t = (v,n+1) and
(v,n)·e₁ = (v + dₙ, n) with dₙ := ρⁿe₁. So Cay(Γ,S) is the graph on Z² × Z with vertical edges (v,n)–(v,n+1) and horizontal
edges (v,n)–(v+dₙ,n). Tricosm: d₀,d₁,d₂ = (1,0),(0,1),(−1,−1). Hexacosm: d₀,…,d₅ = (1,0),(1,1),(0,1),(−1,0),(−1,−1),(0,−1).
In both groups, the horizontal edges at height n are the lines of one of three directions, and the direction depends only on n mod 3.
(As graphs the two Cayley graphs are isomorphic via (v,n) ↦ (v,−n). This is not used, because the group actions differ.)

### 3.2 Schreier graphs and the reduction to Borel matchings

Let Γ ↷ X be a free Borel action on a standard Borel space and 𝒢 = 𝒢_S(X) the Borel graph with edges {z, s·z}, s ∈ S.
For x ∈ X, φ_x(g) := g⁻¹·x is a graph isomorphism Cay(Γ,S) → (orbit of x, 𝒢), since φ_x(gs) = s⁻¹·φ_x(g) and S = S⁻¹.
Moreover φ_{φ_x(k)} = φ_x ∘ L_k, where L_k is left multiplication by k, an automorphism of Cay(Γ,S). All structure below
(columns, positions, rung matchings, column pairings) is defined on Cay(Γ,S) and transported to orbits by some φ_x.

*FIID reduction* (standard; BKS p. 6). Let Ω = [0,1]^Γ with the shift (γ·ω)(g) = ω(γ⁻¹g), product measure μ, and free part
Ω₀ (Borel, invariant, μ-conull since Γ is infinite). Suppose M is a Borel perfect matching of 𝒢_S(Ω₀). Put
Φ(ω) := {{g,g′} : {φ_ω(g), φ_ω(g′)} ∈ M}. Then Φ(ω) is a perfect matching of Cay(Γ,S), Φ is measurable, and
Φ(γ·ω) = L_γΦ(ω), because φ_{γω} = φ_ω ∘ L_{γ⁻¹}. So Φ is an FIID perfect matching.

### 3.3 Import I1 (asymptotic separation index)

CJMST Definition 3.2 together with Lemma 3.1(2′) say the following. asi(X,ρ) ≤ 1 means: for every r > 0 there are Borel
U₀, U₁ covering X such that every class of F_r(U_i) has finite diameter. Here F_r(U) is the equivalence relation on U
generated by pairs at distance ≤ r. Take ρ = ρ_τ, the orbit metric of the right-invariant word metric of S. It equals the
graph distance of 𝒢: a path z → s₁z → ⋯ ends at g·z with |g|_S ≤ length, and conversely. Classes of finite diameter are
finite because 𝒢 is locally finite. Replacing U₁ by U₁ ∖ U₀ keeps the property. So for every N there is a **Borel
partition X = A ⊔ B such that every component of 𝒢^{≤N}[A] and of 𝒢^{≤N}[B] is finite**. Here 𝒢^{≤N} joins points at
𝒢-distance ≤ N.

Hypotheses checked. CJMST Theorem 6.4 (= Theorem 1.3) applies to Γ, through the normal series Γ ⊳ Z² ⊳ 1 with quotients Z
and Z² (torsion-free abelian of finite Q-rank). Alternatively, Γ itself has polynomial growth, and the top quotient may be
any group of uniform local polynomial growth. It gives asdim_B(Γ ↷ X) = asdim Γ < ∞ for every free Borel action. CJMST
Theorem 4.8(a) then gives asi ≤ 1. (Weilacher quotes the same two facts as his Theorems 3 and 4.)

For FIID purposes alone, one could instead use hyperfiniteness of the Bernoulli graphing and asi ≤ 1 on a conull invariant
set (Weilacher's Theorem 6). This gives a measurable matching on a conull invariant Borel set, which suffices for §3.2.

## §4 The switching lemma

### 4.1 Column systems

Let S be a finite symmetric generating set of Γ, d the word metric of S, and x ~ y adjacency in Cay(Γ,S).

**(H1)** a ∈ S, and χ : Γ → Z/2 is a homomorphism with χ(a) = 1.
*Columns* are the left cosets κ = g⟨a⟩, and *positions* on κ are given by j ↦ ga^j. For π ∈ Z/2 the *rung matching*
R_π := {{g, ga} : χ(g) = π} is a perfect matching of Cay(Γ,S), since χ(ga) = χ(g)+1. Each column is a bi-infinite a-path,
and R_π restricted to it is one of its two perfect matchings.

**(H2)** There is a perfect matching 𝒫 of the set of columns Γ/⟨a⟩, together with, for each pair {κ,κ′} ∈ 𝒫, base points
x ∈ κ and x′ ∈ κ′. Writing y(j) := xa^j and y′(j) := x′a^j, there are constants D ≥ 1 and ℓ ≥ 1, the same for all pairs,
such that:
  (a) d(y(j), y′(j)) ≤ D for all j ∈ Z;
  (b) for each π ∈ Z/2 and each set I of ℓ consecutive integers, there are s, s′ ∈ I with y(s) ~ y′(s′) and
      χ(y(s)) = χ(y′(s′)) = π. Such an edge is a *switch edge* of type π.

Left translation preserves all of this. L_k maps columns to columns, R_π to R_{π+χ(k)}, and a column system to a column
system with the same D and ℓ (all χ-values on both columns of a pair shift by χ(k)). In an orbit, a base point b
transports everything by φ_b. This gives a pairing P_b := φ_b(𝒫) of the columns of the orbit (the a-orbits), with
positions y_b(j) := φ_b(xa^j) and y′_b(j) := φ_b(x′a^j). The orbit has exactly two rung matchings, φ_b(R₀) and φ_b(R₁), and
they do not depend on b. Write χ(z) − χ(z′) for the relative parity of two points of one orbit; it is well defined.

### 4.2 Statement

**Lemma T** [proved]. Assume (H1)–(H2) with constants D, ℓ. Put c := D, R := 4D + ℓ + 2, N := 2R + 2. Let Γ ↷ X be a free
Borel action and let X = A ⊔ B be a Borel partition such that all components of 𝒢^{≤N}[A] and 𝒢^{≤N}[B] are finite. Then
𝒢 = 𝒢_S(X) has a Borel perfect matching. Together with I1, every free Borel action of Γ admits one, and by §3.2,
Cay(Γ,S) has an FIID perfect matching.

### 4.3 Construction

Let δ(z) := d_𝒢(z, A) (Borel). An orbit lying entirely in B would be an infinite connected subset of B, contradicting the
finiteness of the components of 𝒢[B]. So δ < ∞. Put

* B_far := {z : δ(z) > R}, the buffer Buf := {z : 1 ≤ δ(z) ≤ R} = B ∖ B_far, and X ∖ B_far = A ∪ Buf = {δ ≤ R};
* 𝒦 = components of 𝒢[X ∖ B_far], ℒ = components of 𝒢[B], 𝒞 = components of 𝒢[Buf].

**Claim 1.** All members of 𝒦, ℒ, 𝒞 are finite.
*Proof.* For z with δ(z) ≤ R pick α(z) ∈ A with d(z,α(z)) = δ(z). If z ~ z′ both have δ ≤ R, then
d(α(z),α(z′)) ≤ 2R+1 ≤ N. So all α(z), for z in a member K of 𝒦, lie in one (finite) component Q of 𝒢^{≤N}[A]. Hence
K ⊆ B(Q,R) is finite. Members of ℒ are finite since 𝒢 ⊆ 𝒢^{≤N}. Members of 𝒞 are subsets of members of ℒ. □

**Claim 2.** Each C ∈ 𝒞 lies in a unique K(C) ∈ 𝒦 and a unique L(C) ∈ ℒ. Every z ∈ A adjacent to C lies in K(C). Every
z ∈ B_far adjacent to C lies in L(C). Every point of C has a shortest path to A whose points before the last one lie in C.
*Proof.* C is connected and C ⊆ (X ∖ B_far) ∩ B. A neighbour of C in A lies in X ∖ B_far, so it is in the same component of
𝒢[X ∖ B_far]. A neighbour in B_far lies in B, so it is in the same component of 𝒢[B]. Along a shortest path
z = z₀, …, z_k ∈ A with k = δ(z) ≤ R, the points z_i (i < k) have 1 ≤ δ(z_i) ≤ k − i ≤ R, so they lie in Buf and are
connected to z, hence lie in C. □

Using a fixed Borel linear order of X, choose the least point o_K of each K ∈ 𝒦, o_L of each L ∈ ℒ, and b_C of each
C ∈ 𝒞. These choices are Borel because the components are finite. Phases: p_K := φ_{o_K}(R₀) and q_L := φ_{o_L}(R₀), each
one of the two rung matchings of its orbit. Pairing in C: P_C := P_{b_C} with the transported positions; call them
y(j), y′(j) for a pair {κ,κ′} ∈ P_C.

**Rule (A).** z ∈ A is matched to its partner in p_K, where K ∋ z.
**Rule (Bfar).** z ∈ B_far is matched to its partner in q_L, where L ∋ z.
**Rule (Buf).** Fix C ∈ 𝒞, write p := p_{K(C)} and q := q_{L(C)}, and fix a pair {κ,κ′} ∈ P_C with positions y(j), y′(j).
Let D_C := {j : y(j) ∈ C or y′(j) ∈ C}, which is finite. Label j ∈ D_C by

  N if min(δ(y(j)), δ(y′(j))) ≤ c;  F if max(δ(y(j)), δ(y′(j))) ≥ R+1−c;  M otherwise (both δ's in [c+1, R−c]).

**Claim 3.** For j ∈ D_C:
 (a) j is not both N and F, and if j is N then j±1 is not F;
 (b) if j is M then y(j), y′(j) ∈ C;
 (c) if j is M then j±1 ∈ D_C;
 (d) if j ∈ D_C and j+1 ∉ D_C (or j−1 ∉ D_C), then j is N or F.
*Proof.* |δ(y(j)) − δ(y′(j))| ≤ D by (H2a), and δ changes by at most 1 along an edge. (a) If j is N, then both δ's at j are
≤ c+D, and at j±1 they are ≤ c+D+1 < R+1−c. (b) Every point of a geodesic from y(j) to y′(j), of length ≤ D, has
δ ∈ [c+1−D, R−c+D] ⊆ [1,R], hence lies in Buf. This geodesic connects y(j) and y′(j) inside Buf, and one of them lies in C,
so both do. (c) If j is M, then y(j±1) has δ ∈ [c, R−c+1] ⊆ [1,R] and is adjacent to y(j) ∈ C, so it lies in C. (d) Say
y(j) ∈ C and y(j+1) ∉ C. Then y(j+1) ∉ Buf (it would be in C), so it lies in A, giving δ(y(j)) = 1 ≤ c, label N; or it
lies in B_far, giving δ(y(j)) ≥ R ≥ R+1−c, label F. □

**Claim 4.** Let [α,β] ⊆ D_C be a maximal run of M-labels. Then α−1, β+1 ∈ D_C carry labels in {N,F}. If one of them is
N and the other is F, then β − α + 1 ≥ R − 2c − 2D = ℓ + 2.
*Proof.* The first sentence follows from Claim 3(c) and maximality. Say α−1 is N and β+1 is F. Then δ(y(α−1)) ≤ c+D and
δ(y(β+1)) ≥ R+1−c−D. As δ is 1-Lipschitz along the column, (β+1) − (α−1) ≥ R+1−2c−2D. The other orientation is
symmetric. □

*Labels to phases.* On each maximal run J of consecutive integers in D_C (both ends of J are N or F by Claim 3(d)), set
λ(j) := p on N-labels and λ(j) := q on F-labels. Consider a maximal M-run [α,β] ⊆ J with lower neighbour label X_lo and upper
neighbour label X_hi.

* If the phases of X_lo and X_hi are equal (both N, both F, or p = q), give the whole run that phase, on both columns, with
  no switch.
* Otherwise call the phases ph_lo and ph_hi. They are the two different rung matchings, say ph_lo = R(π) in the sense that its
  rungs on these columns are {y(j), y(j+1)} with χ(y(j)) = π, and similarly on κ′. By Claim 4 and (H2b), applied to the
  ℓ consecutive integers α+1, …, α+ℓ ⊆ [α+1, β−1], there is a switch edge y(s) ~ y′(s′) of type π with
  s, s′ ∈ [α+1, β−1]. Take the least such pair (s,s′) in a fixed order. On κ use phase ph_lo at positions < s and ph_hi at
  positions > s, and on κ′ the same with s′. The points y(s), y′(s′) are *holes*.

Rule (Buf) for a point z ∈ C: z = y(j) (or y′(j)) for exactly one pair of P_C and one j ∈ D_C. If z is a hole, it is
matched to the other hole of its switch edge. Otherwise z is matched to its partner in the rung matching assigned to its
position on its own column.

### 4.4 Proof that the rules define a perfect matching

Every vertex gets exactly one prescribed partner, and every prescribed partner is a neighbour. It remains to check
symmetry: if z is matched to z′, then z′ is matched to z.

1. *Holes.* Both holes lie in C by Claim 3(b), since s, s′ are M-positions. Both are matched to each other by Rule (Buf).
2. *Rungs on a column next to a hole.* On κ, χ(y(s)) = π, where π is the parity of the lower phase. So the ph_lo-rung below
   is {y(s−2), y(s−1)}, and the ph_hi-rung above is {y(s+1), y(s+2)}, because ph_hi = R(π+1) and χ(y(s+1)) = π+1.
   Neither contains y(s). The positions s±1, s±2 lie in [α−1, β+1], where the assigned phases are ph_lo below s and
   ph_hi above s. The same holds on κ′ around s′. Hence no rung straddles a hole or contains one.
3. *Rungs inside C.* Let z = y(j) ∈ C be a non-hole and z′ = y(j±1) its rung partner. If z′ ∈ C, then j±1 ∈ D_C lies in the
   same run J, with the same assigned phase by item 2 and the construction. So z′ is matched back to z by Rule (Buf).
4. *Rungs from C to A.* If z′ ∈ A, then δ(z) = 1 and j is N, so the assigned phase at j is p = p_{K(C)}. By Claim 2,
   z′ ∈ K(C), so Rule (A) matches z′ to its partner in p_{K(C)}, which is z.
5. *Rungs from C to B_far.* If z′ ∈ B_far, then δ(z) ≥ R and j is F, so the assigned phase is q = q_{L(C)}. By Claim 2,
   z′ ∈ L(C), and Rule (Bfar) matches z′ back.
6. *Rungs from A.* The p_K-partner z′ of z ∈ A lies in A (then in the same K, because adjacent points of X ∖ B_far lie in one
   component, so the same phase matches it back), or in Buf with δ(z′) = 1 (then item 4 applies with the roles exchanged).
   It is never in B_far, since δ(z′) ≤ 1.
7. *Rungs from B_far.* The same argument: the partner lies in B_far (same L), or in Buf with δ ≥ R (item 5). It is never in A.

So the rules define a perfect matching M of 𝒢. Every rule is decided by a finite configuration that is Borel in z: the
components containing z and its neighbours, their least points, and δ on them. So M is Borel. Together with I1 and §3.2
this proves Lemma T. □

*Where parity went.* The classical obstruction for local constructions (a finite free region needs even size and a perfect
matching) does not appear. Every column has a partner fixed in advance by 𝒫, and phase changes are performed on both
columns of a pair at once by a single horizontal domino. The partner column may lie partly outside the region that
"needs" the switch, but it is always in the middle zone at the switch positions, so the extra switch costs nothing
there. This is the perfect-matching analogue of Weilacher's "pairs of parallel orbits" (his Lemma 4, for edge colourings
of abelian groups).

### 4.5 Several phases and bridges (Lemma T*)

**(H1\*)** a ∈ S has infinite order. *Columns* are the left cosets g⟨a⟩, with positions j ↦ ga^j. Φ is a finite set of
perfect matchings of Cay(Γ,S), invariant under left translation, each consisting of a-edges. So every P ∈ Φ restricts on
each column κ to one of the two perfect matchings of the bi-infinite path κ. Once positions y(j) on κ are fixed, write
π_κ(P) ∈ Z/2 for the parity of the j with {y(j), y(j+1)} ∈ P.

Two local patterns on a column κ with positions y(j):
* *Hole at s for (P, P′)*, where π_κ(P) ≠ π_κ(P′): s ≡ π_κ(P) (mod 2). Then P contains {y(s−2), y(s−1)} and P′ contains
  {y(s+1), y(s+2)}, so P on the positions < s and P′ on the positions > s match every point of κ except y(s).
* *Defect (t₁, t₂) for P*, where t₁ < t₂: t₁ ≡ π_κ(P) and t₂ ≡ π_κ(P) + 1. Then P on the positions outside [t₁, t₂],
  together with the other perfect matching of κ on the positions in (t₁, t₂), match every point of κ except y(t₁), y(t₂).
  The P-rungs next to the defect are {y(t₁−2), y(t₁−1)} and {y(t₂+1), y(t₂+2)}.

**(H2\*)** For each ordered pair (P, Q) of distinct elements of Φ there is a *transition system*. Let Act(P,Q) be the set
of columns on which P and Q differ. The system consists of a perfect matching 𝒫 of Act(P,Q), base points on the columns of
each pair {κ,κ′} ∈ 𝒫 (positions y(j), y′(j)), and, for each pair, a list of k *bridges* (k = 0 allowed): distinct
columns β¹, …, β^k ∉ Act(P,Q) with positions z^i(j). No column is a bridge of two pairs. There are constants D, ℓ, k₀,
the same for all pairs and all (P,Q), such that k ≤ k₀ and:
  (a) y(j), y′(j), z¹(j), …, z^k(j) are pairwise at distance ≤ D, for every j;
  (b) for every set I of ℓ consecutive integers and each (M, M′) ∈ {(P,Q), (Q,P)} there is a *gadget* in I. Without
      bridges: s, s′ ∈ I with y(s) ~ y′(s′), s a hole on κ and s′ a hole on κ′ for (M, M′). With bridges: s, s′ ∈ I and,
      for each i, t₁^i < t₂^i in I such that s, s′ are holes on κ, κ′ for (M, M′), (t₁^i, t₂^i) is a defect on β^i for M
      (M and M′ agree on β^i), and k+1 disjoint edges form a perfect matching of the 2k+2 points y(s), y′(s′),
      z^i(t₁^i), z^i(t₂^i) (i = 1, …, k).

Lemma T is the case Φ = {R₀, R₁} without bridges. There Act(P,Q) is the set of all columns, and s is a hole for
(R_π, R_{π+1}) iff χ(y(s)) = π.

**Lemma T\*** [proved]. Assume (H1\*)–(H2\*) with constants D, ℓ, k₀, and put c := D, R := 4D + ℓ + 2, N := 2R + 2. Then the
conclusion of Lemma T holds: for every free Borel action and every Borel partition X = A ⊔ B with all components of
𝒢^{≤N}[A] and 𝒢^{≤N}[B] finite, 𝒢_S(X) has a Borel perfect matching. With I1 and §3.2, Cay(Γ,S) has an FIID perfect
matching.

*Proof.* The construction and proof of §4.3–4.4 apply with the following changes.
(i) *Phases.* Fix P₀ ∈ Φ and put p_K := φ_{o_K}(P₀), q_L := φ_{o_L}(P₀). Since φ_{φ_x(k)} = φ_x ∘ L_k and Φ is invariant,
p_K and q_L lie in φ_b(Φ) for every b in the orbit.
(ii) *Transition data.* Let C ∈ 𝒞, p := p_{K(C)}, q := q_{L(C)}. If p = q, Rule (Buf) matches every point of C by p, and
items 3–7 of §4.4 apply verbatim. Otherwise put P := φ_{b_C}⁻¹(p) and Q := φ_{b_C}⁻¹(q), and transport the transition
system of (P,Q) by φ_{b_C}. This gives a pairing P_C of the *active* columns (those on which p ≠ q), positions, and
bridges. The other columns are *passive*; p and q agree on them.
(iii) *Labels.* For a pair with bridges, the labels N/F/M of j ∈ D_C use the minimum and the maximum of δ over all the
points y(j), y′(j), z^i(j). Claims 3 and 4 hold as stated, with the same proofs, because these points are pairwise at
distance ≤ D. The proof of Claim 3(b) also gives z^i(j) ∈ C for every M-position j.
(iv) *Switches.* In an M-run [α,β] with ph_lo ≠ ph_hi, take the least gadget for (ph_lo, ph_hi) (transported) in
I = [α+1, α+ℓ] ⊆ [α+1, β−1]; this inclusion is Claim 4. On κ and κ′ proceed as in §4.3, with holes y(s), y′(s′). For
each bridge β^i of the pair, the points z^i(t₁^i), z^i(t₂^i) are holes as well, and the positions of β^i in (t₁^i, t₂^i)
receive the perfect matching of β^i other than p|β^i. The 2k+2 holes are matched by the k+1 edges of the gadget.
(v) *Rule (Buf) on passive columns.* A point z ∈ C on a passive column β is matched along the gadget edge if z is a hole of
a gadget; by the other perfect matching of β if z lies strictly inside the defect of a gadget; and by b := p|β = q|β
otherwise. This is well defined: β is a bridge of at most one pair of P_C, and appears only once in the list of that
pair. Gadgets in different M-runs of that pair use disjoint sets of positions.
(vi) *Verification.* Items 1–7 of §4.4 hold for the active columns as before. In item 2, "χ(y(s)) = π" is replaced by the
definition of a hole. Passive columns:
  * Holes of gadgets lie in C by (iii) (they sit at M-positions) and are matched to each other.
  * Inside a defect the rungs of the other perfect matching of β stay inside (t₁, t₂), by the definition of a defect, and
    these points lie in C.
  * Every other point z of β in C is matched by b. Its b-partner z′ is neither a hole nor inside a defect, because the
    b-rungs next to a defect are {z(t₁−2), z(t₁−1)} and {z(t₂+1), z(t₂+2)}. And z′ is matched back: by Rule (Buf) if
    z′ ∈ C; by Rule (A) if z′ ∈ A (then z′ ∈ K(C) by Claim 2, and p_{K(C)} = p agrees with b on β); by Rule (Bfar) if
    z′ ∈ B_far (then z′ ∈ L(C), and q agrees with b on β).
  * Conversely, a point of A (or B_far) whose p_K-partner (or q_L-partner) z′ lies on a passive column in C has
    δ(z′) = 1 (or ≥ R). So z′ is not at an M-position, hence not a hole or inside a defect, and the previous item applies.
The rules are decided by finite Borel configurations, as before. □

## §5 Theorem A

**Theorem A** [proved]. Let Γ be the tricosm or the hexacosm group and S = {t^{±1}, e₁^{±1}}. Every free Borel action of Γ
on a standard Borel space has a Borel perfect matching of its Schreier graph 𝒢_S. In particular Cay(Γ,S) has an FIID
perfect matching.

*Proof.* Verify (H1)–(H2) and apply Lemma T. Take a = t and χ = h mod 2, so χ(t) = 1. The columns are the vertical lines
κ_v = {(v,n) : n ∈ Z}. Let 𝒫 := {{κ_v, κ_{v+e₁}} : v ∈ 2Z × Z}, a perfect matching of the columns. Bases x = (v,0) and
x′ = (v+e₁,0), so y(j) = (v,j) and y′(j) = (v+e₁,j).

* (H2b): the horizontal edge at height j joins y(j) to y′(j) whenever d_j = ±e₁. In the tricosm group this holds for
  j ≡ 0 (mod 3), since d₀ = e₁. In the hexacosm group it holds for j ≡ 0 (mod 6), since d₀ = e₁, and for j ≡ 3 (mod 6),
  since d₃ = −e₁ and (v+e₁, j)·e₁ = (v, j). In both groups, for all j ∈ 3Z. Take s = s′ = j ∈ 3Z. Then
  χ(y(j)) = χ(y′(j)) = j mod 2, and any 6 consecutive integers contain two consecutive multiples of 3, which have
  different parities. So ℓ = 6.
* (H2a): from height j, at most one vertical step reaches a height in 3Z. So d(y(j), y′(j)) ≤ 3 = D.

Lemma T applies with D = 3, ℓ = 6, c = 3, R = 20, N = 42. □

What is imported: only I1 (CJMST), plus the standard reduction of §3.2. What is new: Lemma T and the column system above.

## §6 Other generating sets

### 6.1 Theorem B (an odd element and a translation)

**Theorem B** [proved]. Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating set containing an
element a = (w,m) with m odd and an element b = (u,0) with u ≠ 0. Then the conclusions of Theorem A hold for Cay(Γ,S).

*Proof.* (H1): χ = h mod 2, χ(a) = m mod 2 = 1. Every left coset g⟨a⟩ contains exactly one element (v,n) with
0 ≤ n < |m|, because ga^j has t-exponent h(g)+jm. Let Rep be this set of representatives. For (v,n) ∈ Rep,
(v,n)·b = (v+ρⁿu, n) ∈ Rep. On the sheet n, the translation v ↦ v+ρⁿu has bi-infinite orbits. Let T_n contain every second
point of each orbit. Set 𝒫 := {{(v,n)⟨a⟩, (v+ρⁿu,n)⟨a⟩} : 0 ≤ n < |m|, v ∈ T_n}, a perfect matching of Γ/⟨a⟩. Bases
x = (v,n) and x′ = xb, so y′(j) = xba^j = y(j)·(a^{−j}ba^j) = y(j)·(ρ^{−jm}u, 0) by (F1).

* (H2a): D := max_k |(ρ^k u, 0)|_S < ∞.
* (H2b): for j ∈ 3Z, ρ^{−jm} ∈ {I, −I}. For the tricosm ρ^{3k} = I. For the hexacosm, jm = 3km ≡ 0 or 3 (mod 6) and
  ρ³ = −I. So y(j)·b^{±1} = y′(j) is an edge (b^{±1} ∈ S) joining positions s = s′ = j. Then
  χ(y(j)) = χ(y′(j)) = (n + jm) mod 2 = (n+j) mod 2, which takes both values on any two consecutive multiples of 3. So ℓ = 6.

Lemma T applies. Theorem A is the case a = t, b = e₁. □

### 6.2 Theorem B″ (an element of t-exponent ±1 and any even element)

**Theorem B″** [proved]. Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating set containing an
element a with h(a) = ±1 and an element b with h(b) even and b ∉ ⟨a⟩. Then the conclusions of Theorem A hold for Cay(Γ,S).

*Proof.* Replacing a by a⁻¹ ∈ S, assume a = (w,1). Write a^k = (w_k, k). Then w_{p+q} = w_p + ρ^p w_q for all p, q ∈ Z.
Let o := ord ρ. By (F2), a^o = (0,o) = t^o is central. Write b = (u,m′) with m′ even.

*Columns and pairing.* Every coset g⟨a⟩ contains exactly one element (v,0). Let κ_v be that coset. The element (v,0)·b =
(v+u, m′) lies in κ_{v+U}, where U := u + ρ^{m′}w_{−m′}, because (v+u,m′)·a^{−m′} = (v+U, 0). Here U = 0 would mean
b = a^{m′}, which is excluded, so U ≠ 0. Let 𝒫 := {{κ_v, κ_{v+U}} : v ∈ T}, with T containing every second point of each
U-line. Bases x = (v,0), x′ = xb, so y(j) = xa^j and y′(j) = xba^j = y(j)·(a^{−j}ba^j).

* (H2a): a^{−j}ba^j depends only on j mod o, since a^o is central. So D := max_{j mod o} |a^{−j}ba^j|_S < ∞.
* (H2b), family 1: for j ∈ oZ, a^{−j}ba^j = b. So y(j) ~ y′(j) with s = s′ = j and χ(y(j)) = j mod 2. For the tricosm
  (o = 3) both parities occur, and ℓ = 6 as in Theorem B.
* (H2b), family 2, hexacosm only (o = 6, ρ³ = −I). Let i ≡ 3 − m′ (mod 6). Compute
  ba^ib = (u + ρ^{m′}w_i + ρ^{m′+i}u, 2m′+i), and a^{2m′+i} = (w_{m′} + ρ^{m′}w_i + ρ^{m′+i}w_{m′}, 2m′+i). Their
  difference is (I + ρ^{m′+i})(u − w_{m′}) = 0, since ρ^{m′+i} = ρ³ = −I. Hence y′(i)·b = xba^ib = xa^{2m′+i} = y(2m′+i).
  This is a switch edge with s′ = i, s = 2m′+i, skew 2|m′|, and χ(y(s)) = s mod 2 = (3 − m′) mod 2 = 1. Family 1 supplies
  type 0 (s ∈ 6Z) and family 2 supplies type 1. Both families have period 6, so ℓ := 6 + 2|m′| works.

Lemma T applies. □

Examples. S = {t^{±1}, (t²e₁)^{±1}} is covered for both groups. For the hexacosm the switches are skew: (v,6k) joins
(v+d₂, 6k+2), and (v+d₂, 6k+3) joins (v, 6k+5). S = {t^{±1}, (e₁t)^{±1}, (t²)^{±1}} is covered via a = e₁t, b = t².

### 6.3 Corollaries C and C′ (bipartite spanning subgraphs)

Let S_odd and S_even be the elements of S of odd and of even t-exponent, and H := ⟨S_odd⟩.

**Corollary C′** [proved, by import]. If H has finite index in Γ, then Cay(Γ,S) has an FIID perfect matching.
**Corollary C** is the case S = S_odd (then H = Γ, and Cay(Γ,S) itself is bipartite).

*Proof.* χ ≡ 1 on S_odd, so χ restricted to H properly 2-colours Cay(H, S_odd), which is a bipartite Cayley graph of H.
As [Γ:H] < ∞, H is finitely generated, infinite and virtually Z³ (growth of degree 3), so it is not of the form Z ⋉ Δ with
Δ finite. BKS Theorem 1.4 (second bullet) gives an H-equivariant measurable map Φ_H, defined for almost every
ω ∈ [0,1]^H, to perfect matchings of Cay(H, S_odd). Induce it to Γ: for ω ∈ [0,1]^Γ and a left coset gH put
ω_g(h) := ω(gh), and match gh with gh′ iff {h,h′} ∈ Φ_H(ω_g). Replacing g by gh₀ replaces ω_g by the left shift h₀⁻¹·ω_g,
and the equivariance of Φ_H shows that the matching of gH does not change. Since (γ·ω)_{γg} = ω_g, the induced map is
Γ-equivariant. The product measure restricted to a coset is the product measure on [0,1]^H, so the map is defined almost
everywhere. Its values are perfect matchings of Cay(Γ, S_odd), a spanning subgraph of Cay(Γ,S). □ No Borel version is
claimed.

Example covered by C′ but not by B or B″ (Corollary D‴ below also covers it): tricosm, S = {(e₁t³)^{±1}, (e₂t³)^{±1},
(t³)^{±1}, (t²)^{±1}}. It has no translation and no element of t-exponent ±1, and H ⊇ ⟨e₁, e₂, t³⟩ = Z² × 3Z has index 3.

### 6.4 The class left by B, B″, C′, and obstructions for two phases

**Lemma 6.1** [proved]. S is covered by none of Theorems B, B″ and Corollary C′ if and only if
 (ii) S contains no non-trivial translation (S ∩ Z² ⊆ {1});
 (iii) every element of S of odd t-exponent h has |h| ≥ 3; and
 (iv) H = ⟨S_odd⟩ has infinite index in Γ.
Such an S contains an element of non-zero even t-exponent.

*Proof.* χ is onto and S generates Γ, so S_odd ≠ ∅. Hence B fails iff (ii), and C′ fails iff (iv). Theorem B″ fails iff,
for every a ∈ S with h(a) = ±1, S_even ⊆ ⟨a⟩. Assume (iv). If some a ∈ S has h(a) = ±1 and B″ fails, then
S_even ⊆ ⟨a⟩ ⊆ H, so S ⊆ H and H = Γ, contradicting (iv). So under (iv), B″ fails iff no element of S has t-exponent ±1,
which is (iii). If S_even were empty, then H = ⟨S⟩ = Γ. So (iv) gives an even element, and by (ii) its t-exponent is
non-zero. □

*Example* (the test case for the rest of this section). Tricosm, S = {(e₁t³)^{±1}, (t²)^{±1}}. It generates Γ:
(e₁,3)(0,−2) = (e₁,1) and (e₁,1)³ = t³, hence t = t³t⁻² and e₁ = (e₁,1)t⁻¹. Here H = ⟨e₁t³⟩ ≅ Z.

**Lemma 6.2 (two phases are rung phases)** [proved]. Let M be a perfect matching of Cay(Γ,S) whose orbit
{L_k M : k ∈ Γ} under left translation has exactly two elements. Then there is a ∈ S with χ(a) = 1 such that the orbit
is {R₀(a), R₁(a)}.

*Proof.* The stabiliser of M has index 2. The abelianisation of Γ is Z ⊕ Z/3 (tricosm) or Z (hexacosm), so χ is the only
homomorphism onto Z/2, and the stabiliser is ker χ. Let a ∈ S be the partner of 1 in M. For k ∈ ker χ, L_k M = M contains
{k, ka}. If χ(a) = 0, then a ∈ ker χ, so {a, a²} ∈ M. Since {a, 1} ∈ M, this gives a² = 1, impossible in the
torsion-free group Γ. So χ(a) = 1, and M contains R₀(a) = {{k, ka} : χ(k) = 0}, which is already a perfect matching.
Hence M = R₀(a), and L_t M = R₁(a). □

*Consequence for the method.* In §4.3 every phase is a transport φ_b(M) of one fixed matching M, so the phases range over
the orbit of M. With two phases, Lemma 6.2 forces the rung matchings of an odd generator. In the example the only odd
generators are a^{±1} with a = e₁t³ = (e₁,3). Since ρ³ = I, the a-column through (v,n) is the line
{(v + kρⁿe₁, n+3k) : k ∈ Z}. Columns of different height classes mod 3 diverge linearly, so (H2a) puts both columns of a
pair in one class. The only even generator t² changes the class by 2 (mod 3), so no pair is joined by an even edge, and
(H2b) fails for every pairing: Lemma T does not apply. With two phases, switches must use alternating paths through other
columns. Proposition 6.3 rules out the natural version.

**Proposition 6.3 (bridge gadgets with a fixed pairing)** [proved, within the model below]. Example as above, with
c := t². For v ∈ Z² let κ_v be the class-0 a-column through (v,0), with positions y_v(s) = (v,0)aˢ = (v+se₁, 3s).

*Model.* A buffer component changes the phase from p to q ≠ p, both in {R₀(a), R₁(a)}. Class-0 columns are paired by a
fixed rule {κ_v, κ_{v+Δ}}. Columns of classes 1 and 2 switch elsewhere (in other δ-zones), so at a class-0 switch each of
them carries a phase that depends only on its class: P₁, P₂ ∈ {p, q}. A pair switches by a *bridge gadget*: an
alternating path from y_v(s) to y_{v+Δ}(s′) whose matched edges are a-rungs, in their current phases, of class-1 and
class-2 columns (one column may contribute a run of consecutive rungs), and whose unmatched edges are c^{±1}-edges between
columns and a-edges inside a column. Flipping the
path puts the two holes on the two class-0 columns and leaves every bridge column in its phase. The M-run containing the
switch has *orientation* "p below" or "q below", according to its lower phase p_lo in the sense of §4.3.

*Statement.* For each (P₁, P₂), the displacements Δ realisable in orientation "p below" and those realisable in
orientation "q below" form disjoint sets. A fixed pair has M-runs of both orientations, so no fixed pairing of class-0
columns works.

*Proof.* Edges joining distinct a-columns are c^{±1}-edges. They change the height by ±2, i.e. the class by ∓1 (mod 3).
The path leaves class 0, visits only classes 1 and 2, and returns to class 0, so its class sequence alternates: either
(A) the steps are c, c, c⁻¹, c, c⁻¹, …, c, c, and the bridge visits have classes 2, 1, 2, 1, …, 1; or (B) the mirror
image, with classes 1, 2, …, 2. Let the visits be j = 1, …, J, of classes c_j. Visit j runs m_j a-steps in a direction
η_j = ±1. It enters and leaves the column next to matched rungs and alternates rungs with unmatched a-edges, so m_j is odd.
The holes must have equal χ (both columns pass from p_lo to p_hi; §4.4 item 2). c-steps preserve χ, and each visit
changes it by m_j ≡ 1, so J is even, and the entry point z_j of visit j has χ(z_j) = π + j − 1, where p_lo = R_π. The
first rung {z_j, z_j a^{η_j}} of visit j lies in R_{χ(z_j)} if η_j = +1 and in R_{χ(z_j)+1} if η_j = −1. So η_j = +1 iff
the phase of class c_j is R_{π+j−1}. In case (A), all class-2 visits (odd j) therefore share a direction α, and all
class-1 visits (even j) share a direction β, with α = +1 iff P₂ = p_lo and β = +1 iff P₁ = p_hi.
Bookkeeping: a c-step changes only the height, and an a^{±1}-step on a class-i column changes (w,n) to (w ± d_i, n ± 3).
Let Σε = ±3 be the sum of the c-exponents. The end point (v + Δ + s′e₁, 3s′) satisfies 3(s′ − s) = 2Σε + 3Σ_j m_jη_j, so
Δ = Σ_j m_jη_j d_{c_j} − (s′−s)e₁ = Σ_j m_jη_j f_{c_j} − (2Σε/3)e₁, where f_i := d_i − e₁, i.e. f₁ = (−1,1) and
f₂ = (−2,−1). In case (A) (Σε = 3) this is Δ = αM₂f₂ + βM₁f₁ − 2e₁, with M₂, M₁ ≥ 1 the total numbers of a-steps on
class-2 and class-1 columns. Case (B) is the reversed path and gives the negatives of these vectors. Changing the
orientation exchanges p_lo and p_hi but not P₁, P₂, so it replaces (α, β) by (−α, −β). Therefore

  "p below": Δ ∈ {±(αM₂f₂ + βM₁f₁ − 2e₁)},   "q below": Δ ∈ {±(αM₂f₂ + βM₁f₁ + 2e₁)},

with (α, β) fixed by (P₁, P₂) and M₁, M₂ ranging over the positive integers. An equality
αM₂f₂ + βM₁f₁ − 2e₁ = αM₂′f₂ + βM₁′f₁ + 2e₁ would put 4e₁ in span_Z(f₁, f₂) = (I−ρ)Z², a sublattice of index 3 that
contains neither e₁ nor 4e₁. An equality αM₂f₂ + βM₁f₁ − 2e₁ = −(αM₂′f₂ + βM₁′f₁ + 2e₁) would give
α(M₂+M₂′)f₂ + β(M₁+M₁′)f₁ = 0, impossible since f₁, f₂ are independent. □

So, within the model of Proposition 6.3, two phases on a-columns do not suffice for the example. Two ways out were examined: more than two phases, and a
non-constructive filling of the buffer. The first works: Theorem D (§6.5) uses four phases on the t²-columns, with bridge
gadgets. The second is recorded below (Lemma 6.4 and lemma O1) because it may apply to other generating sets.

**Lemma 6.4 (parity of the free set)** [proved]. Use the setting of §4.3 with phases in {R₀(a), R₁(a)} for an odd
a ∈ S, and Rules (A) and (Bfar). Let C be a buffer component with p ≠ q, and let C_free be the set of points of C not
matched by Rules (A), (Bfar). Suppose that C *separates*, i.e. no component of X ∖ C contains both a point of A adjacent
to C and a point of B_far adjacent to C. Then |C_free| is even (for R ≥ 4).

*Proof.* Each a-column meets C in finitely many maximal runs I, and the column neighbours of the two ends of I lie in
A ∪ B_far (a neighbour of C in Buf lies in C, since C is a component of Buf). An end of I is matched outside C iff the
rung of the neighbour's phase (p for A, q for B_far) leaves I there. If both neighbours carry the same phase φ, then φ matches the free points of I among themselves.
If they carry p ≠ q, exactly one of the two phases matches a given end outside, so |I ∩ C_free| is odd. Hence |C_free| is
congruent mod 2 to the number of runs from A to B_far. That is the parity of the number E of a-edges joining
W := {z ∈ C : δ(z) ≤ R/2} to C ∖ W, since a run from A to B_far crosses this level an odd number of times and the other
runs cross it an even number of times. Γ is one-ended, so in each orbit X ∖ C has exactly one infinite component. By
separation, the union U_A of the components of X ∖ C meeting the A-side of C, or the union U_B of those meeting the
B_far-side, is finite (only finitely many components meet the finite set of neighbours of C). If U_A is finite, put
V := U_A ∪ W. Points of W have δ ≤ R/2, so their neighbours outside C lie in A and hence in U_A. Points of U_A adjacent to C
lie in A (by separation), so their C-neighbours have δ = 1 and lie in W. So the a-edges leaving V are exactly the E edges
from W to C ∖ W. V is finite and the a-edges form disjoint bi-infinite paths, so E is even. If U_B is finite, use
V := U_B ∪ (C ∖ W) in the same way. □

Whether every buffer component separates (for R large) is open and not claimed. It is a coarse unicoherence property of the
region decomposition. [numerical] In all torus tests |C_free| was even, including the runs with a non-contractible slab
that were meant as a negative control for this count; so that control did not fire.

**Statement O1 (finite extension)** (open, not claimed; for this S no longer needed, by Theorem D). It is a non-constructive route
that might apply to generating sets where no transition system is available. Tricosm, S = {(e₁t³)^{±1}, (t²)^{±1}},
a = e₁t³. There are r ≥ 0 and R₀ such that for
every R ≥ R₀, every Borel partition X = A ⊔ B as in Lemma T (with N ≥ 2R+2), and every choice of phases
p_K, q_L ∈ {R₀(a), R₁(a)}, the following holds. Put A_r := {z ∈ A : d(z, B) > r} and match A_r by p_K and B_far by q_L.
Then every component of X ∖ (A_r ∪ B_far) has a perfect matching of its points not already matched.
* O1 implies the target for this S. The components of X ∖ (A_r ∪ B_far) lie in members of 𝒦, so they are finite
  (Claim 1). Choosing the least admissible matching of each component, in a fixed Borel order, is Borel, and §3.2 converts
  the result to an FIID perfect matching. For column systems, Lemma T proves O1 with r = 0 constructively.
* Evidence for O1 [numerical, §7]: with r = 0 and R = 8, all 1731 phase-changing buffer components in 10 torus instances
  have such a matching, and |C_free| was even in every component of every run. With a collar, all configurations
  complete: r = 1 or 2 at R = 4 (16 phase-changing of 25) and r = 1 at R = 6 (24 of 40). This is weak evidence, because
  there the collar joins the buffer components into one component per configuration.
  Lemma 6.4 removes the global parity obstruction whenever C separates.
* Evidence against or difficulty: the r = 0 version fails for small R: in 4 of 1417 phase-changing components at R = 4 and
  1 of 1216 at R = 6. Of the four R = 4 failures, three contain an isolated odd piece of 7 free points with δ ≤ 3 (a
  local pocket next to A), and one has only even pieces but a Tutte deficiency. Adversarial A (narrow pits whose mouths
  are blocked by forced points) was not tested. A proof would need a Tutte-type argument; none was found.

### 6.5 Theorems D, D′, D″ and Corollaries D‴, F (four phases on t²-columns)

**Theorem D** [proved]. Tricosm, S = {(e₁t³)^{±1}, (t²)^{±1}}. Every free Borel action of Γ has a Borel perfect matching of
its Schreier graph, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* Write a := e₁t³ = (e₁,3) and c := t² = (0,2), so (v,n)a = (v + d_{n mod 3}, n+3) and (v,n)c = (v, n+2). Apply
Lemma T* with column generator c (the "a" of §4.5). The columns are κ(v,ε) := {(v, ε+2j) : j ∈ Z} for v ∈ Z² and
ε ∈ {0,1}, with positions j ↦ (v, ε+2j); call ε the *type* of the column.

*Phases.* For r ∈ Z/4 let R^{(r)} := {{(v,n), (v,n+2)} : n − r ≡ 0 or 1 (mod 4)}. Each point (v,n) lies in exactly one of
these rungs (the upper one if n − r ≡ 0, 1 and the lower one if n − r ≡ 2, 3), so R^{(r)} is a perfect matching made of
c-edges. Left translation by (w,m) maps the c-edge at height n to a c-edge at height n+m, so L_{(w,m)}R^{(r)} = R^{(r+m)}.
Hence Φ := {R^{(r)} : r ∈ Z/4} satisfies (H1\*). On a column of type ε, π(R^{(r)}) = π_ε(r), where π₀(r) = ⌈r/2⌉ mod 2 and
π₁(r) = ⌊r/2⌋ mod 2. So (π₀, π₁) = (0,0), (1,0), (1,1), (0,1) for r = 0, 1, 2, 3, and π₀(r) − π₁(r) ≡ r. Consequently
R^{(r)} and R^{(r+2)} differ on every column, while R^{(m)} and R^{(m+1)} differ exactly on the columns of type m mod 2.
On the other columns they share the parity π_{1−ε}(m) = π_{1−ε}(m+1), where ε = m mod 2.

*Edges between columns.* (v, ε+2j)·a = (v + d_{(ε+2j) mod 3}, ε+2j+3). For ε = 0 this is position j+1 of
κ(v + d_{2j mod 3}, 1); for ε = 1 it is position j+2 of κ(v + d_{(2j+1) mod 3}, 0). In particular:
 (E0) (v,2j) ~ position j+1 of κ(v+d₀, 1) if j ≡ 0 (mod 3);  (E1) (v,2j) ~ position j+1 of κ(v+d₁, 1) if j ≡ 2 (mod 3);
 (O0) (u,2j+1) ~ position j+2 of κ(u+d₀, 0) if j ≡ 1 (mod 3);  (O1) (u,2j+1) ~ position j+2 of κ(u+d₁, 0) if j ≡ 0 (mod 3).

*Transition systems.* Let (P,Q) = (R^{(r)}, R^{(r′)}) with r ≠ r′, and (M,M′) ∈ {(P,Q),(Q,P)} with M = R^{(r_lo)}. A
hole at s on a column of type ε for (M,M′) means s ≡ π_ε(r_lo).
1. r′ = r+2, r odd. Pairs {κ(v,0), κ(v+d₀,1)} for all v ∈ Z², a perfect matching of all columns. Positions y(j) = (v,2j)
   and y′(j) = (v+d₀, 2j+1); no bridge. For s ≡ 0 (mod 3), (E0) gives y(s) ~ y′(s+1). As r_lo ≡ r is odd,
   π₀(r_lo) = π₁(r_lo) + 1, so s ≡ π₀(r_lo) (mod 2) makes s and s+1 holes. Such s occurs in any 6 consecutive integers.
2. r′ = r+2, r even. Pairs {κ(u,1), κ(u+d₀,0)}, positions y(j) = (u,2j+1) and y′(j) = (u+d₀,2j); no bridge. For
   s ≡ 1 (mod 3), (O0) gives y(s) ~ y′(s+2). As π₀(r_lo) = π₁(r_lo), s ≡ π₁(r_lo) (mod 2) makes s and s+2 holes.
3. {r, r′} = {m, m+1}, m even. The active columns are those of type 0. Pairs {κ(v,0), κ(v+d₀+d₁,0)} for v with even first
   coordinate (d₀+d₁ = (1,1), so this is a perfect matching of the active columns). The bridge is κ(v+d₀, 1), injective
   in v. Positions y(j) = (v,2j), y′(j) = (v+d₀+d₁, 2j), z(j) = (v+d₀, 2j+1). Let π := π₁(m) = π₁(m+1), the parity of M
   on the bridge. Choose s ≡ 0 (mod 3) with s ≡ π₀(r_lo) (mod 2). By (E0), y(s) ~ z(s+1); by (O1), z(t) ~ y′(t+2) for
   t ≡ 0 (mod 3).
   * If π₀(r_lo) = π: (t₁,t₂) := (s, s+1) is a defect (s ≡ π). The gadget edges are y(s)z(s+1) and z(s)y′(s+2).
   * If π₀(r_lo) ≠ π: (t₁,t₂) := (s+1, s+6) is a defect (s+1 ≡ π). The edges are y(s)z(s+1) and z(s+6)y′(s+8).
   In both cases s and s′ ∈ {s+2, s+8} are holes, since s′ ≡ s ≡ π₀(r_lo).
4. {r, r′} = {m, m+1}, m odd. The active columns are those of type 1. Pairs {κ(u,1), κ(u+d₀+d₁,1)} for u with even first
   coordinate; bridge κ(u+d₀, 0). Positions y(j) = (u,2j+1), y′(j) = (u+d₀+d₁, 2j+1), z(j) = (u+d₀, 2j). Let
   π := π₀(m) = π₀(m+1). Choose s ≡ 1 (mod 3) with s ≡ π₁(r_lo) (mod 2). By (O0), y(s) ~ z(s+2); by (E1), z(t) ~ y′(t+1)
   for t ≡ 2 (mod 3).
   * If π₁(r_lo) ≠ π: (t₁,t₂) := (s+1, s+2) is a defect (s+1 ≡ π). The edges are y(s)z(s+2) and z(s+1)y′(s+2).
   * If π₁(r_lo) = π: (t₁,t₂) := (s+2, s+7) is a defect (s+2 ≡ π). The edges are y(s)z(s+2) and z(s+7)y′(s+8).
   In both cases s and s′ ∈ {s+2, s+8} are holes.
Every gadget uses positions in [s, s+8], and s ranges over a residue class mod 6, so (H2\*b) holds with ℓ = 14. For
(H2\*a): in each case y(j)⁻¹y′(j) and y(j)⁻¹z(j) depend only on j mod 3, because (v,n)⁻¹(v+w, n+k) = (ρ^{−n}w, k). So
the three points are pairwise within a fixed distance D. Lemma T*, I1 and §3.2 give the theorem. □

[numerical] `code_D/gadget_check.py` builds all 12 ordered transitions (r_lo, r_hi) at several base columns and confirms
the gadgets: perfect matchings with edges of S, phase r_lo far below and r_hi far above. Its negative control (wrong
hole parity) fails.

**Theorem D′** [proved]. Let Γ be the tricosm or the hexacosm group, and let S contain t^{±2} and an element a = (w,h)
with h odd and w ≠ 0. Then every free Borel action of Γ has a Borel perfect matching of its Schreier graph, and
Cay(Γ,S) has an FIID perfect matching.

*Proof.* Same columns, types, positions and phases Φ = {R^{(r)}} as in the proof of Theorem D. Nothing there used the
group beyond (v,n)c = (v,n+2) and h, so (H1\*) and the formulas for π₀, π₁ hold in both groups. Put η₀ := (h−1)/2 and
η₁ := (h+1)/2 = η₀ + 1. For j ∈ 3Z we have ρ^{2j} = I in both groups (ρ² has order 3), so
 (E) (v,2j)·a = (v+w, 2(j+η₀)+1), i.e. position j of κ(v,0) is adjacent to position j+η₀ of κ(v+w, 1);
 (O) (u,2j+1)·a = (u+ρw, 2(j+η₁)), i.e. position j of κ(u,1) is adjacent to position j+η₁ of κ(u+ρw, 0).
Let Δ := (I+ρ)w. It is non-zero because −1 is not an eigenvalue of ρ (the eigenvalues are primitive cube or sixth roots
of unity). Fix a linear form λ on Z² and m₀ ≥ 1 with λ(Δ) = m₀, and let V₀ := {v : ⌊λ(v)/m₀⌋ even}. Then
Z² = V₀ ⊔ (V₀ + Δ). (Write Δ = m₀Δ₀ with Δ₀ primitive and take λ(Δ₀) = 1.) Let (P,Q) = (R^{(r)}, R^{(r′)}), r ≠ r′, and
(M,M′) with M = R^{(r_lo)}.
1. r′ = r+2 and r ≡ η₀ (mod 2). Pairs {κ(v,0), κ(v+w,1)} for all v (a perfect matching of all columns), positions
   y(j) = (v,2j), y′(j) = (v+w,2j+1), no bridge. By (E), y(s) ~ y′(s+η₀) for s ∈ 3Z. Since π₀(r_lo) − π₁(r_lo) ≡ r ≡ η₀,
   the choice s ≡ π₀(r_lo) (mod 2) makes s and s+η₀ holes.
2. r′ = r+2 and r ≡ η₁ (mod 2). Pairs {κ(u,1), κ(u+ρw,0)}, positions y(j) = (u,2j+1), y′(j) = (u+ρw,2j). By (O),
   y(s) ~ y′(s+η₁) for s ∈ 3Z, and s ≡ π₁(r_lo) makes s and s+η₁ holes, since π₀(r_lo) − π₁(r_lo) ≡ η₁.
3. {r,r′} = {m,m+1}, m even (active type 0). Pairs {κ(v,0), κ(v+Δ,0)}, v ∈ V₀, bridge κ(v+w,1) (injective in v),
   positions y(j) = (v,2j), y′(j) = (v+Δ,2j), z(j) = (v+w,2j+1). By (E), y(s) ~ z(s+η₀); by (O), z(t) ~ y′(t+η₁)
   (s, t ∈ 3Z). Let p₀ := π₀(r_lo), π := π₁(m) = π₁(m+1) (the parity on the bridge), and choose s ∈ 3Z with s ≡ p₀. Put
   x₁ := s+η₀, and let t range over the t ∈ 3Z with t ≡ p₀ + η₁ (mod 2). Then y(s) and y′(t+η₁) are holes, and the
   bridge points x₁ ≡ p₀+η₀ and t ≡ p₀+η₀+1 have opposite parities. If x₁ ≡ π, take the least such t > x₁, so that
   (x₁, t) is a defect. Otherwise take the largest such t < x₁, so that (t, x₁) is a defect. In both cases |t − x₁| ≤ 6.
4. {r,r′} = {m,m+1}, m odd (active type 1). Pairs {κ(u,1), κ(u+Δ,1)}, u ∈ V₀, bridge κ(u+ρw,0), positions
   y(j) = (u,2j+1), y′(j) = (u+Δ,2j+1), z(j) = (u+ρw,2j). By (O), y(s) ~ z(s+η₁); by (E), z(t) ~ y′(t+η₀) (s, t ∈ 3Z),
   since u+ρw+w = u+Δ. Let p₁ := π₁(r_lo), π := π₀(m) = π₀(m+1); choose s ∈ 3Z with s ≡ p₁, put x₁ := s+η₁, and let t
   range over 3Z with t ≡ p₁+η₀. The bridge points x₁ ≡ p₁+η₁ and t ≡ p₁+η₀ have opposite parities, and t is chosen
   as in case 3.
All gadgets lie in a window of bounded length around s, and s ranges over a residue class mod 6, so (H2\*b) holds for
some ℓ. (H2\*a) holds because y(j)⁻¹y′(j) and y(j)⁻¹z(j) depend only on j mod 3. Lemma T*, I1 and §3.2 conclude. □

Theorem D is the case a = e₁t³ of the tricosm (its proof uses other edges in cases 2 and 4). If |h(a)| = 1 then
t² ∉ ⟨a⟩ (a² = ((I+ρ^{±1})w, ±2) with w ≠ 0), so B″ already applies. Within the class of Lemma 6.1, D′ covers every S
that contains t^{±2} and an odd element with non-zero translation part. Examples in the tricosm group:
S = {(e₁t³)^{±1}, (t²)^{±1}}, and S = {(e₂t⁵)^{±1}, (t²)^{±1}}. The latter generates Γ: (e₂,5)(0,−4) = (e₂,1),
(e₂,1)³ = t³ by (F2), so t and e₂ lie in ⟨S⟩. It lies in the class of Lemma 6.1 because ⟨e₂t⁵⟩ ≅ Z.
[numerical] `code_D/gadget_check_general.py` builds all 12 ordered transitions for 9 elements a in each group
(h ∈ {±1, ±3, ±5, 7}, several w) at 5 base columns: 0 defects. Its negative control gives 4320 defects.
`code_D/switch_four_phase.py` runs the whole construction of Lemma T* with these transition systems on tori: 36
instances, 4946 switches covering all four cases, all perfect matchings (§7.4).

**Theorem D″** [proved]. Let Γ be the tricosm or the hexacosm group, and let S contain t^{±2}, an element a = t^h with h
odd, and an element b = (w_b, h_b) with h_b even and w_b ≠ 0. Then every free Borel action of Γ has a Borel perfect
matching of its Schreier graph, and Cay(Γ,S) has an FIID perfect matching.

*Proof.* Columns, types, positions, phases, η₀ and η₁ are as in the proof of Theorem D′; put k_b := h_b/2. Since a has zero
translation part, (x,n)·a^{±1} = (x, n ± h) for every point. So for every j:
 (E_v) position j of κ(v,0) ~ position j+η₀ of κ(v,1);  (O_v) position j of κ(u,1) ~ position j+η₁ of κ(u,0);
 (E_v⁻) position j of κ(v,0) ~ position j−η₁ of κ(v,1);  (O_v⁻) position j of κ(u,1) ~ position j−η₀ of κ(u,0).
For j ∈ 3Z, ρ^{2j} = I gives the b-edges
 (B0) position j of κ(u,0) ~ position j+k_b of κ(u+w_b, 0);  (B1) position j of κ(v,1) ~ position j+k_b of κ(v+ρw_b, 1).
Let (P,Q) = (R^{(r)}, R^{(r′)}) with r ≠ r′, and let (M,M′) be one of its orientations, with M = R^{(r_lo)}.
1–2. r′ = r+2. Use cases 1 and 2 of the proof of Theorem D′ with w = 0, that is, the pairs {κ(v,0), κ(v,1)}. There
   w ≠ 0 is used only in cases 3 and 4, and (E_v), (O_v) hold for all j.
3. {r,r′} = {m,m+1}, m even. The active columns have type 0, and the bridges are passive of type 1, where M has parity
   π := π₁(m). Put Δ := ρw_b ≠ 0, with V₀ chosen for this Δ as in the proof of D′. Pairs {κ(v,0), κ(v+Δ,0)}, v ∈ V₀,
   with two bridges β¹ := κ(v,1) and β² := κ(v+Δ,1). As v runs over V₀ these bridges run over all type-1 columns, each
   once, because Z² = V₀ ⊔ (V₀+Δ). Positions: y(j) = (v,2j), y′(j) = (v+Δ,2j), z¹(j) = (v,2j+1), z²(j) = (v+Δ,2j+1).
   Put p₀ := π₀(r_lo). Choose s ≡ p₀ and put x := s+η₀. Choose t ∈ 3Z with t ≡ x+1 (mod 2): the least such t > x if
   x ≡ π, and the largest such t < x otherwise. Put u := t+k_b, and u′ := u+1 if u ≡ π, u′ := u−1 otherwise. Finally
   s′ := u′−η₀ if k_b is even, s′ := u′+η₁ if k_b is odd. The gadget edges are
   * y(s)z¹(x), by (E_v);
   * z¹(t)z²(u), by (B1);
   * z²(u′)y′(s′), by (O_v⁻) if k_b is even and by (O_v) if k_b is odd.
   Parities: x ≡ p₀+η₀, t ≡ p₀+η₀+1, u ≡ p₀+η₀+1+k_b and u′ ≡ p₀+η₀+k_b. In both cases s′ ≡ p₀: for k_b even,
   s′ ≡ p₀+k_b; for k_b odd, s′ ≡ p₀+2η₀+1+k_b. So y(s) and y′(s′) are holes for (M,M′) (both columns have type 0).
   On β¹ the two points x, t have opposite parities, and the smaller one is ≡ π, so they form a defect for M; the same
   holds for u, u′ on β². The three edges are disjoint and match the six holes.
4. {r,r′} = {m,m+1}, m odd. The active columns have type 1, and the bridges have type 0, with π := π₀(m). Put Δ := w_b,
   V₀ for this Δ, pairs {κ(u,1), κ(u+w_b,1)} for u ∈ V₀, bridges β¹ := κ(u,0), β² := κ(u+w_b,0), and positions
   y(j) = (u,2j+1), y′(j) = (u+w_b,2j+1), z¹(j) = (u,2j), z²(j) = (u+w_b,2j). Put p₁ := π₁(r_lo) and choose s ≡ p₁. Put
   x := s+η₁ (edge y(s)z¹(x) by (O_v)). Choose t ∈ 3Z with t ≡ x+1 as in case 3, and put x₂ := t+k_b (edge
   z¹(t)z²(x₂) by (B0)), with x₂′ obtained from x₂ as u′ from u in case 3. Put s′ := x₂′−η₁ if k_b is even (edge by
   (E_v⁻)), and s′ := x₂′+η₀ if k_b is odd (edge by (E_v)). Then x₂′ ≡ p₁+η₁+k_b, and s′ ≡ p₁ in both cases.
Each gadget lies in a window of bounded length around s, and s ranges over a residue class mod 2, so (H2\*b) holds.
(H2\*a) holds because each of y′(j), z¹(j), z²(j) equals y(j)·g for some g that depends only on j mod 3. Lemma T* (with
k₀ = 2), I1 and §3.2 conclude. □

[numerical] `code_D/switch_four_phase.py dsecond` runs the whole construction of Lemma T* with these two-bridge
transition systems on tori, for three pairs (h, b) in each group: 54 distinct instances, 12,346 switches, all perfect
matchings.
The 8 instances of the example S = {(t³)^{±1}, (t²)^{±1}, (e₁t²)^{±1}} cover all four cases. Negative control: 4544
defects (§7.4).

**Corollary D‴** [proved]. Let Γ be the tricosm or the hexacosm group. If a finite symmetric generating set S contains
t^{±2}, then every free Borel action of Γ has a Borel perfect matching of its Schreier graph, and Cay(Γ,S) has an FIID
perfect matching.

*Proof.* χ maps Γ onto Z/2 and S generates Γ, so S contains an odd element. If some odd element of S has non-zero
translation part, Theorem D′ applies. Otherwise every odd element of S is a power of t. Since ⟨t⟩ ≠ Γ, some element of S
has non-zero translation part, and that element is even. Theorem D″ applies. □

**Lemma F0** [proved]. Let φ be an automorphism of Γ and S₀ a finite symmetric generating set. If the Schreier graph of
S₀ has a Borel perfect matching for every free Borel action of Γ, then so does the Schreier graph of φ(S₀).

*Proof.* Let α be a free Borel action and put α′(γ, x) := α(φ(γ), x), again a free Borel action. In 𝒢_{S₀}(α′), x is
adjacent to α(φ(s), x) for s ∈ S₀, so 𝒢_{S₀}(α′) = 𝒢_{φ(S₀)}(α) as graphs on X. □

**Corollary F** [proved]. (a) Tricosm: if a finite symmetric generating set S contains an element of t-exponent ±2,
then every free Borel action of Γ has a Borel perfect matching of its Schreier graph, and Cay(Γ,S) has an FIID perfect
matching. (b) Hexacosm: the same holds if S contains an element (w,2) with w ∈ (I+ρ)Z².

*Proof.* For u ∈ Z², the map ψ_u that fixes Z² pointwise and sends t to (u,1) is an automorphism of Γ: (u,1) acts on Z²
by conjugation as ρ, since (u,1)(v,0)(u,1)⁻¹ = (ρv, 0); and ψ_{−u} is its inverse. Further ψ_u(t²) = (u,1)² =
((I+ρ)u, 2). In the tricosm, I+ρ = [[1,−1],[1,0]] has determinant 1. Since S is symmetric, it contains some c = (w_c, 2).
Put u := (I+ρ)⁻¹w_c ∈ Z²; then ψ_u(t²) = c, so S₀ := ψ_u⁻¹(S) is a symmetric generating set containing t^{±2}.
Corollary D‴ applies to S₀, and Lemma F0 with φ = ψ_u gives the Borel statement for S. In the hexacosm the same argument
works when w_c ∈ (I+ρ)Z². The FIID statement follows from the Borel one by the FIID reduction of §3.2. □

*Remark* [proved]. In the hexacosm, (I+ρ)Z² = {(2a−b, a+b)} has index det(I+ρ) = 3, and (b) is all that automorphisms
give. Z² is the kernel of Γ → H₁(Γ) ≅ Z, hence characteristic, so every automorphism φ has the form (v,0) ↦ (Av,0),
t ↦ (u,±1). Then φ(t²) is ((I+ρ)u, 2), or the inverse of (−ρ(I+ρ)u, 2). So an element (w,2) is the image of t^{±2}
under an automorphism only if w ∈ (I+ρ)Z². For example, e₁t² = (e₁,2) is not, since 2a−b = 1, a+b = 0 has no integer
solution.

*Why this escapes §6.4.* The phase family has four elements, so Lemma 6.2 (which is about two phases) does not apply. In
Proposition 6.3 the bridge phases are among p, q, and reversing the orientation reverses the direction in which the path
must run along every bridge ((α, β) ↦ (−α, −β)), which moves Δ to a disjoint set. Here, in cases 3 and 4, the bridge is
passive: its phase is the same on both sides, and a defect can be placed in either order. Reversing the orientation only
exchanges which bridge hole each gadget edge uses, and the displacement d₀+d₁ of the pair stays the same.

**Missing lemma (O2)** for the remaining generating sets, namely those of Lemma 6.1 that are not covered by Corollary F:
* tricosm: S contains no element of t-exponent ±2 (so every even element of S has |h| ≥ 4);
* hexacosm: S contains no element (w,2) with w ∈ (I+ρ)Z².
For every such S there are an element c ∈ S of even non-zero t-exponent and a finite, left-invariant family Φ of c-rung
perfect matchings with transition systems as in (H2\*). Such a c exists: S has an even element because ⟨S_odd⟩ ≠ Γ, and
S has no translation. With Lemma T* and Corollary F, O2 would give Borel (hence FIID) perfect matchings for all
generating sets of both groups.
* Evidence for: Theorems D, D′, D″ and Corollary F. For any c with h(c) = 2, the family
  R_c^{(r)} := {{g, gc} : h(g) − r ≡ 0, 1 (mod 4)} is again a left-invariant family of four perfect matchings, and
  c³ = t⁶ by (F2) applied to ρ². Since t⁶ is central, edges at positions in 3Z join the helical columns g⟨c⟩ uniformly.
  So for the hexacosm elements c = (w_c, 2) with w_c ∉ (I+ρ)Z², the bookkeeping of D′ and D″ should carry over, with
  offsets that depend on j mod 3. This was not written out.
* Evidence against or difficulty: (i) If every even element of S has |h| ≥ 4 (this is the whole remaining tricosm
  class), the c-rung family has 2|h(c)| elements. Adjacent phases then differ on one residue class of columns
  mod |h(c)|, and bridges must pass through several classes; none was constructed. (ii) In the hexacosm, the elements
  c = (w_c, 2) with w_c ∉ (I+ρ)Z² are not automorphic images of t^{±2} (Remark after Corollary F). So their helical
  columns cannot be straightened, and the gadgets must be built directly. Neither case was examined further within
  the time box.
* A possible route for (i), not written out: carry out the transition from p to q through intermediate phases
  p = P₀, P₁, …, P_k = q, with the step from P_{i−1} to P_i placed in its own band of δ-values (thresholds
  θ₁ < ⋯ < θ_k in the buffer, and R enlarged accordingly). Then only the elementary transitions R_c^{(r)} → R_c^{(r±1)}
  would need transition systems. Each of these is active on a single residue class of columns.
* Uncovered examples. Tricosm: S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}}. Hexacosm: S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}.
  Both generate Γ, since t = t⁴t⁻³ and then e₁ = (e₁t⁴)t⁻⁴, respectively e₁ = (e₁t²)t⁻². Both lie in the class of
  Lemma 6.1: there is no translation, the only odd elements are t^{±3}, and ⟨t³⟩ has infinite index. In the hexacosm
  example, e₁ ∉ (I+ρ)Z². Smaller uncovered examples (|S| = 4): tricosm, S = {(e₁t³)^{±1}, (t⁴)^{±1}}, and hexacosm,
  S = {(e₁t³)^{±1}, (e₁t²)^{±1}} (generation checked in `audit_hostile_D.md`, Item 11).

## §7 Numerical checks (`code_D/`)

All numerics are [numerical] evidence only; none of them is used in a proof. All runs used `nice -n 10` on a single core.

### 7.1 Theorem A on tori (`code_D/switch_torus.py`)

The script implements the construction of §4.3 for S = {t^{±1}, e₁^{±1}} on the torus Z²/L × Z/H (L even, 6 | H), with
c = 4, R = 24. Lemma T needs only c ≥ D = 3 and R ≥ 2c+2D+ℓ+2 = 22, so these parameters are admissible. A is a random union
of graph balls, optionally with full horizontal slabs. The script takes components of {δ ≤ R}, of B, and of the buffer;
uses random phases per component and a random column pairing (direction and offset) per buffer component; applies Rule
(Buf) with switches; and finally checks that every vertex has exactly one mate, that mates are adjacent, and that the
relation is symmetric.

* Random mode (`python3 switch_torus.py 6`): 12 instances (6 per group), L = 40, H = 120. All are perfect matchings, with up
  to 2028 switches per instance.
* Structured mode (`python3 switch_torus.py 5 structured`): 10 instances, L = 40, H = 264, with slabs at heights 0 and H/2
  and blobs near H/4 and 3H/4. Up to 4 components of {δ ≤ R}, up to 8 components of B, up to 12 buffer components, and
  1600–3848 switches per instance. All are perfect matchings.
* Negative control (`python3 switch_torus.py 1 structured break`): switches at the wrong parity give 20040 defects in 2
  instances. So the checker does detect errors.

On the torus a buffer component can meet a pair of columns at every height. The script then unrolls from an N/F height.
This case cannot occur in Lemma T, where buffer components are finite.

### 7.2 Theorem B″ with skewed switches (`code_D/switch_general.py`)

Same construction for S = {t^{±1}, b^{±1}} with b = t²e₁ (an even element outside ⟨t⟩), i.e. the column system of
Theorem B″ with a = t. The script computes the switch table of the pairs, the constant D (by breadth-first search) and the
minimal window ℓ, and uses c = D and R = 4D+ℓ+2. It found D = 3, ℓ = 6, R = 20 (tricosm) and D = 5, ℓ = 10, R = 32
(hexacosm). In the hexacosm half of the switches are of the skewed family 2 of §6.2.

* Random mode (`python3 switch_general.py 6 both random`): 12 instances (6 per group), L = 24, H = 360. All are perfect
  matchings, with up to 892 switches per instance (up to 298 skewed).
* Structured mode (`python3 switch_general.py 4 both structured`): 8 instances, L = 20, H = 600, slabs at 0 and H/2,
  blobs near H/4 and 3H/4. Up to 4 components of {δ ≤ R}, up to 10 buffer components, 84–970 switches per instance, and
  200–480 skewed switches in each hexacosm instance. All are perfect matchings.
* Negative control (`python3 switch_general.py 1 both structured break`): 2016 defects in 2 instances.

### 7.3 Finite extension for the example of §6.4 (`code_D/extension_test.py`)

Tricosm torus, S = {(e₁t³)^{±1}, (t²)^{±1}} (option `open`; this example was open before Theorem D), with the control
S = {t^{±1}, e₁^{±1}} ("control", option `tt`). A is a random
union of graph balls and hollow shells; "slab" adds one full horizontal slab. Phases R₀(a), R₁(a) are random per
component; Rules (A) and (Bfar) are applied. For every buffer component C with p ≠ q the script checks the parity of
|C_free| and whether 𝒢[C_free] has a perfect matching (blossom algorithm). With collar r > 0 it imposes the phases only on
A_r ∪ B_far and tests every component of the rest, as in lemma O1.

| S, A | R | r | L, H | trials | phase-changing components | odd \|C_free\| | no perfect matching |
|---|---|---|---|---|---|---|---|
| open, blobs | 4 | 0 | 12, 72 | 25 | 1417 | 0 | 4 |
| open, blobs | 6 | 0 | 16, 96 | 12 | 1216 | 0 | 1 |
| open, blobs | 8 | 0 | 16, 120 | 10 | 1731 | 0 | 0 |
| open, blobs + slab | 4 | 0 | 12, 72 | 10 | 403 | 0 | 3 |
| control, blobs | 4 | 0 | 12, 72 | 10 | 72 | 0 | 0 |
| control, blobs + slab | 4 | 0 | 12, 72 | 10 | 83 | 0 | 0 |
| open, blobs | 4 | 1 | 12, 72 | 25 | 16 | 0 | 0 |
| open, blobs | 4 | 2 | 12, 72 | 25 | 16 | 0 | 0 |
| open, blobs | 6 | 1 | 16, 96 | 40 | 24 | 0 | 0 |

The failures and the weakness of the collar rows are discussed under lemma O1 in §6.4. In every collar run, the set
X ∖ (A_r ∪ B_far) was connected in each configuration. Commands:
`python3 extension_test.py <trials> <open|tt> <blobs|slab> <R> <L> <H> <r>` with the values in the table.

### 7.4 Theorems D, D′, D″ and Lemma T* (`code_D/gadget_check.py`, `gadget_check_general.py`, `switch_four_phase.py`)

For each of the 12 ordered pairs (r_lo, r_hi) and five base columns, the script builds the gadget of §6.5 (cases 1–4)
and the resulting matching of the two active columns (and the bridge) on positions −40, …, 40. It checks that the matching
is perfect on positions −37, …, 37, uses only edges of S, and agrees with R^{(r_lo)} far below and R^{(r_hi)} far above.
It also checks which columns R^{(r)}, R^{(r′)} differ on. Result (`python3 gadget_check.py`): 0 defects. Negative control
(`python3 gadget_check.py break`, holes at the wrong parity): 240 defects.

`code_D/gadget_check_general.py` does the same for the transition systems in the proof of Theorem D′, in both groups,
for a ∈ {(e₁,3), (e₁,−3), (e₂,5), ((1,1),3), ((2,0),3), ((1,−2),−5), (e₁,1), ((3,1),7), ((0,2),−1)}, testing adjacency by
group multiplication. Result: 0 defects in all 2 × 9 × 12 × 5 configurations. Negative control (`break`): 4320 defects.
These two scripts cover the local gadgets only.

`code_D/switch_four_phase.py` tests the global assembly of Lemma T* on the torus (Z/L)² × Z/H (L = 12, 12 | H), with the
transition systems of Theorem D′ (`dprime`) or of Theorem D″ (`dsecond`, two bridges per pair in cases 3 and 4).
* `dprime` uses S = {a^{±1}, (t²)^{±1}} with a ∈ {(e₁,3), (e₂,−5)} (tricosm) or a ∈ {(e₁,3), ((1,1),−3)} (hexacosm).
* `dsecond` uses S = {(t^h)^{±1}, b^{±1}, (t²)^{±1}} with (h, b) ∈ {(3, e₁t²), (−5, e₂t⁴), (3, e₁−e₂)} (tricosm) or
  (h, b) ∈ {(3, e₁t²), (−3, (1,1)t⁴), (5, e₂t⁻²)} (hexacosm). This covers k_b odd, even and zero. The first tricosm set is
  the example S = {(t³)^{±1}, (t²)^{±1}, (e₁t²)^{±1}}, which was open before Theorem D″.
Some of these S do not generate Γ; the torus graph may then be disconnected, which does not affect the test. The
constants are c = D and R = 4D + ℓ + 2, with D and ℓ computed from the graph (D ∈ {3, …, 7}, ℓ ∈ {9, …, 14}). The four
phases are chosen at random per component of {δ ≤ R} and of B. Every buffer component uses the transition system of
its pair of phases. The gadget is taken in [α+1, α+ℓ] as in Lemma T*(iv), and the script asserts the inclusion of
Claim 4. Bridge holes and defects follow (iv)–(v), and passive columns follow Rule (Buf). The script asserts that
defect endpoints are holes, that gadget edges are disjoint, and that no bridge position is used twice. It then checks
that the result is a perfect matching made of edges of S.

| command (`python3 switch_four_phase.py …`) | instances | switches by case 1, 2, 3, 4 | defects |
|---|---|---|---|
| `12 both random dprime` (H = 432) | 24 | 54, 870, 240, 432 | 0 |
| `6 both structured dprime` (H = 1440) | 12 | 878, 646, 828, 998 | 0 |
| `12 both random dsecond` (H = 432) | 24 | 384, 768, 144, 432 | 0 |
| `6 both structured dsecond` (H = 1440) | 12 | 96, 1836, 868, 1344 | 0 |
| `24 tri structured dsecond` (H = 1440) | 24 | 1482, 2356, 1926, 2910 | 0 |
| `2 both structured dprime break` (negative control) | 4 | 192, 96, 488, 470 | 4984 |
| `2 both structured dsecond break` (negative control) | 4 | 96, 80, 288, 672 | 4544 |

The `24 tri structured dsecond` run repeats the 6 tricosm instances of the `6 both structured dsecond` run (same seeds).
Its 8 instances of the example {t³, t², e₁t²} contain 410, 672, 484 and 1228 switches of cases 1–4.

## §8 What would change on the N196 sheet

* Item (4) and "Still open": the tricosm and hexacosm with S = {t^{±1}, e₁^{±1}} have FIID perfect matchings (Theorem A).
  In fact they have Borel perfect matchings for every free Borel action. These are no longer the smallest open examples.
* Status of all Cayley graphs of these two groups. Borel perfect matchings for every free Borel action, hence FIID
  perfect matchings, whenever S contains an odd element and a non-trivial translation (B), or an element of t-exponent ±1
  together with an even element outside its cyclic group (B″). FIID perfect matchings (no Borel claim) whenever the odd
  elements of S generate a subgroup of finite index (C′, via BKS Thm 1.4 and induction), in particular when S has only
  odd elements (C). By Lemma 6.1, the rest is exactly: no non-trivial translation in S, no element of t-exponent ±1, and
  odd elements generating a subgroup of infinite index. A smallest example (|S| = 4), tricosm with
  S = {(e₁t³)^{±1}, (t²)^{±1}}, has Borel (hence FIID) perfect matchings by Theorem D. More generally, Corollary D‴ (from
  Theorems D′ and D″) covers every S that contains t^{±2}. Corollary F extends this by automorphisms: in the tricosm to
  every S with an element of t-exponent ±2, and in the hexacosm to every S with an element (w,2), w ∈ (I+ρ)Z². So the
  claim "all Cayley graphs of all ten closed flat 3-manifold groups" is **not** complete. For these two groups the
  results above leave exactly the generating sets of Lemma 6.1 not covered by Corollary F. Open examples with |S| = 4,
  not covered by any result here: tricosm, S = {(e₁t³)^{±1}, (t⁴)^{±1}}, and hexacosm, S = {(e₁t³)^{±1}, (e₁t²)^{±1}}
  (generation checked in `audit_hostile_D.md`, Item 11). Further open examples: tricosm,
  S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}}; hexacosm, S = {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}.
* Suggested "Still open" entry: a sufficient missing lemma, O2 of §6.5 (transition systems for the remaining generating
  sets). Proposition 6.3 shows that, for the example of Theorem D, two rung phases of e₁t³ with bridge gadgets of a fixed
  pairing and zone-fixed bridge phases (the model of §6.4) do not suffice, and Theorems D, D′, D″ show how four phases do.
* Method note for the sheet: asi_B = 1 (CJMST) plus column pairing (Lemma T, and Lemma T* with several phases and bridge
  columns) is a general tool for groups all of whose free Borel actions have Borel asymptotic separation index ≤ 1 (for
  example polycyclic groups: CJMST Theorem 1.3 with their Lemma 2.1, and Theorem 4.8(a)). It applies whenever some
  generator a of infinite order carries a finite left-invariant family of a-rung matchings whose transitions can be
  realised by paired switches with bounded gadgets.

## §9 Steps a referee should scrutinise hardest

1. Claim 3(b) and Claim 4: the joint N/F/M labels of a pair, the bound D on the distance between corresponding positions,
   and the resulting length ≥ ℓ + 2 of every M-run between N and F. This is where the constants matter.
2. §4.4, items 2–5: no rung straddles a hole, and every rung leaving C meets A or B_far with the matching phase. This
   relies on Claim 2 (a neighbour of C in A lies in K(C); in B_far, in L(C)).
3. Claim 1: finiteness of the components of 𝒢[X ∖ B_far]. It is used only for the Borel choice of phases, and needs N ≥ 2R+1.
4. Import I1: the hypotheses of CJMST Theorem 6.4, and reading CJMST's asi (Definition 3.2 with Lemma 3.1(2′)) as a Borel
   partition into two sets with finite 𝒢^{≤N}-components.
5. Theorem B″, family 2 (hexacosm): the identity ba^ib = a^{2m′+i} for i ≡ 3 − m′ (mod 6). It rests on the cocycle identity
   w_{p+q} = w_p + ρ^p w_q and on ρ³ = −I.
6. Corollary C′: that BKS Theorem 1.4 (second bullet) applies to the finite-index subgroup H = ⟨S_odd⟩ with the generating
   set S_odd, and the coset induction (independence of the coset representative, Γ-equivariance, almost-everywhere
   definition).
7. Lemma 6.1: the case analysis showing that B, B″, C′ leave exactly the sets with (ii)–(iv). Proposition 6.3: the model
   (it covers bridge gadgets with a fixed pairing and zone-fixed bridge phases, not every conceivable transition) and the
   lattice computation separating the displacement sets ±(αM₂f₂ + βM₁f₁ − 2e₁) and ±(αM₂f₂ + βM₁f₁ + 2e₁).
8. Lemma T*, item (v)–(vi): well-definedness on passive columns (each passive column is a bridge of at most one pair in
   a given buffer component, and only once; gadgets of different M-runs are disjoint), and the check that no b-rung of a
   passive column meets a hole or a defect, including rungs that leave C.
9. Theorems D, D′ and D″: the parity bookkeeping of cases 1–4 (holes s ≡ π_ε(r_lo); defects t₁ ≡ π, t₂ ≡ π+1), the
   edge rules ((E0), (E1), (O0), (O1) in D; (E), (O) with the shifts η₀, η₁ in D′; (E_v), (O_v), their inverses and
   (B0), (B1) in D″), that Δ = (I+ρ)w ≠ 0, and that Z² = V₀ ⊔ (V₀ + Δ) with injective bridges v ↦ v+w (or u ↦ u+ρw).
   In D″: that s′ ≡ p₀ (or p₁) for both parities of k_b, and that the two bridges κ(v,1−ε), κ(v+Δ,1−ε) of the pairs
   v ∈ V₀ are pairwise distinct.
10. Corollary F: that ψ_u is an automorphism ((u,1)(v,0)(u,1)⁻¹ = (ρv,0), inverse ψ_{−u}), that det(I+ρ) = 1 in the
   tricosm, and the twisting argument of Lemma F0 (𝒢_{S₀}(α∘(φ×id)) = 𝒢_{φ(S₀)}(α)).
