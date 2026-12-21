# Hostile audit A — fiid-matchings / N196 (P061-Q4): audit of `constructor_A.md`

Role: hostile auditor (continuation run, 2026-12-21). Version audited: `targets/fiid-matchings/constructor_A.md` as of 2026-12-20
~19:40 PT (Proposition 1, Corollaries 2–3, "What this leaves open", "Literature"). Code: `code_hostile_A/` (exact arithmetic; runs in
under a second). Third-party papers were read from `/tmp` copies only (nothing saved in the repository).

## Overall verdict

**VALID WITH FIXES, and NOT NEW.**

- The mathematics is correct once three small, fully specified fixes are made (F1–F3 below). One of them, F2, matters: Corollary 3
  as literally stated, with T = ∅ allowed, implies that the standard Cayley graph of Z has an FIID perfect matching, which is false.
- The citation that Corollary 2 rests on does not check out. Timár's preprint (arXiv:0909.1090, the only version) states no theorem
  about nearest-neighbour perfect matchings of Z^d (see Corollary 2 below). Other sources give the needed result with full proofs.
- **Corollary 2 is already known.** It is a special case of F. Weilacher, *Borel edge colorings for finite-dimensional groups*,
  Israel J. Math. (2024), DOI 10.1007/s11856-024-2640-y, [arXiv:2104.14646](https://arxiv.org/abs/2104.14646), **Theorem 2(3)**.
  That theorem covers every finitely generated abelian group of free rank at least 2 with every generating set, in the stronger
  Borel sense. Bowen–Kun–Sabok cite it in their introduction, a few lines before the question that becomes Question 1.5.
  Proposition 1 and Corollary 3 are folklore-level reductions; a special case is called "trivial" in the Kechris–Marks survey.
- The constructor is right that the sheet's sentence calling the triangular lattice open is wrong. The correction should cite
  Weilacher, though, and must not be recorded as our progress. Caveat: the claim holds for the triangular lattice *as a Cayley graph
  of Z²*. The same graph is also a Cayley graph of the (3,3,3) von Dyck group, and that case is not covered (see §4).

| Claim | Verdict | Novelty |
|---|---|---|
| Proposition 1 (spanning Cayley subgraphs) | VALID | Folklore (subgroup restriction of a Bernoulli shift) |
| Corollary 2 (all Cayley graphs of Z^d, d ≥ 2) | VALID WITH FIXES (F1: citation) | KNOWN: Weilacher, Thm 2(3) |
| Corollary 3 (bipartite sub-Cayley graphs) | VALID WITH FIXES (F2: T ≠ ∅; F3: symmetric T, finite-case details) | Folklore-level consequence of BKS Thm 1.4 |
| "What this leaves open" (kagome) | Factual claims CORRECT, small wording fixes | Kagome case still open as far as we can tell |

## Sources read (exact statements quoted below)

- [LN] R. Lyons, F. Nazarov, *Perfect matchings as IID factors on non-amenable groups*, European J. Combin. 32 (2011) 1115–1125,
  [arXiv:0911.0092](https://arxiv.org/abs/0911.0092).
- [BKS] M. Bowen, G. Kun, M. Sabok, *Perfect matchings in hyperfinite graphings*, [arXiv:2106.01988](https://arxiv.org/abs/2106.01988) (v2).
- [Tim09] Á. Timár, *Invariant matchings of exponential tail on coin flips in Z^d*, [arXiv:0909.1090](https://arxiv.org/abs/0909.1090)
  (v1, 6 Sep 2009; the only version; never published as far as we found).
- [Wei] F. Weilacher, *Borel edge colorings for finite-dimensional groups*, Israel J. Math. (2024),
  [arXiv:2104.14646](https://arxiv.org/abs/2104.14646) (v2, Feb 2026).
- [BHT] F. Bencs, A. Hrušková, L. M. Tóth, *Factor-of-iid Schreier decorations of lattices in Euclidean spaces*, Discrete Math. 347
  (2024) 114056, [arXiv:2101.12577](https://arxiv.org/abs/2101.12577).
- [CL] E. Csóka, G. Lippner, *Invariant random perfect matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017),
  [arXiv:1211.2374](https://arxiv.org/abs/1211.2374).
- [KM] A. S. Kechris, A. S. Marks, *Descriptive graph combinatorics*, survey, preliminary version of 9 Oct 2020
  ([pdf](https://math.berkeley.edu/~marks/papers/combinatorics20book.pdf)).
- Later work: Kun–Tóth [arXiv:2512.17071](https://arxiv.org/abs/2512.17071), Murray [arXiv:2501.07352](https://arxiv.org/abs/2501.07352),
  Bernshteyn–Bowen–Weilacher [arXiv:2606.11558](https://arxiv.org/abs/2606.11558), Bowen–Girão–Jardón-Sánchez–Terlov
  [arXiv:2509.15000](https://arxiv.org/abs/2509.15000), Bowen–Poulin–Zomback [arXiv:2210.14300](https://arxiv.org/abs/2210.14300), and all
  26 OpenAlex citers of BKS (OpenAlex W3171062915, checked 2026-12-21).

---

## 1. Proposition 1 — VALID

**Definitions in the sources.**

- **[LN, §1]** "we have independent uniform [0,1] random variables assigned to each edge (or vertex). [...] Note that Γ acts on G by
  automorphisms, whence it also acts on the set of configurations, as well as on perfect matchings of G. A random perfect matching of
  G that is obtained as some measurable function of the configuration and that commutes with the action of Γ is called a Γ-factor
  perfect matching."
- **[LN, §2]** "A measurable function φ : X → {0,1}^Γ or φ : X → {0,1}^{E(G)} is called a Γ-factor if R_γ φ(ω) = φ(R_γ ω) for all
  γ ∈ Γ and ω ∈ X", where (R_γ f)(x) = f(xγ). Equivariance is required for **every** ω, and the matching only almost surely.
- **[LN, Remark 2.5]** Vertex-label factors are factors of edge labels, because [0,1]^Γ is a factor of [0,1]^{E(G)}.

LN have a harmless convention slip. Their transition operator P = |S|^{-1} Σ_s R_s is the walk x → xs on the right Cayley graph
(edges [x, xs], also called "the right Cayley graph" in §3). The right translation x ↦ xγ is an automorphism of that graph only if
γ^{-1}Sγ = S, so not in general. The §1 definition ("the action of Γ on G by automorphisms") is the meaningful one. For a right Cayley graph that action is
left multiplication, which is exactly the constructor's convention. For a left Cayley graph (edges {x, sx}, right action), the same
proof works verbatim with right cosets Hr. Equivalently, inversion x ↦ x^{-1} is an isomorphism between the two Cayley graphs that
turns left translation by γ into right translation by γ^{-1}.

- **[CL, Defs. 1.9–1.10, Claim 1.11]** These use exactly the constructor's conventions: edges (g, gs), left action
  (hφ(x))(g, gs) = φ(x)(h^{-1}g, h^{-1}gs), and a one-to-one correspondence between measurable edge sets of the Bernoulli graphing and
  factors.
- **[BKS, §2]** "A Cayley graph G of Γ admits a factor of iid perfect matching if there is a Γ-invariant measure on the set of
  perfect matchings of G which is a factor of the Bernoulli shift [...] if and only if there exists a measurable a.e. perfect
  matching of the corresponding Schreier graphing on the Bernoulli shift." A factor is the push-forward under an equivariant
  measurable map, so this is the same notion as LN's, with labels in [0,1].

**Line-by-line check** (conventions: (γω)_x = ω_{γ^{-1}x}; left multiplication on edges {x, xs}).

1. The T-edges {x, xt} (t ∈ T) form a spanning subgraph whose components are the left cosets xH, since x ~ xt and H = ⟨T⟩.
   The map x ↦ r^{-1}x sends {x, xt} to {r^{-1}x, r^{-1}xt}, an edge of Cay(H,T). This is a graph isomorphism of rH onto Cay(H,T). ✓
2. The constructor sets ω^c(h) = ω(r_c h). Because h ↦ r_c h is injective, ω^c has law Leb^H. So Φ_H(ω^c) is a perfect matching of
   Cay(H,T) almost surely, for each c. Γ is countable, so this holds for all c simultaneously almost surely. Every T-edge is an
   S-edge, so M(ω) is a perfect matching of Cay(Γ,S). Independence between different cosets is not needed. ✓
3. Equivariance. Let c' = γ^{-1}c. Then γ^{-1}r_c ∈ c', so γ^{-1}r_c = r_{c'}h_0 with h_0 ∈ H. Then
   (γω)^c(h) = ω(γ^{-1}r_c h) = ω^{c'}(h_0 h) = (h_0^{-1}ω^{c'})(h), because (h_0^{-1}η)(h) = η(h_0 h). ✓
   Next, M_c(γω) = r_c h_0^{-1} Φ_H(ω^{c'}), and r_c h_0^{-1} = γ r_{c'}, so M_c(γω) = γ M_{c'}(ω). ✓
   Since c ↦ γ^{-1}c is a bijection of Γ/H, M(γω) = γM(ω). This holds for every ω if Φ_H is equivariant everywhere (LN's
   convention). If Φ_H is only defined on an H-invariant conull Borel set X_H, then {ω : ω^c ∈ X_H for all c} is Γ-invariant (by
   the identity just proved, because X_H is H-invariant) and conull. ✓
4. Measurability. The event "{x, xt} ∈ M(ω)", with x ∈ c, equals "r_c^{-1}{x, xt} ∈ Φ_H(ω^c)", and ω ↦ ω^c is a coordinate map. An
   S-edge {x, xs} with s ∉ T is never a T-edge, because T is symmetric. ✓
5. Edge labels: the same proof works with ω^c(e) := ω(r_c e) on the T-edges. Labels in any standard non-atomic space work by
   isomorphism with ([0,1], Leb). ✓

**Independent cross-check in graphing language.** In the Bernoulli graphing on X = [0,1]^Γ ([CL, Def. 1.10]), the T-edges form the
Schreier graphing of the restricted action H ↷ X. Left translation by H on the index set Γ has the right cosets Hx as orbits. So
H ↷ [0,1]^Γ is isomorphic to the H-Bernoulli shift with base [0,1]^{H\Γ}, which is isomorphic to ([0,1], Leb) as a probability
space. The hypothesis therefore transfers to an a.e. perfect matching of the T-subgraphing, which is a sub-graphing of the
S-graphing. This is the standard way of inducing a factor from a subgroup. Proposition 1 is the explicit coset-gluing form of it.

No error found. Optional polish: state the convention remark above, and note that M is set to ∅ (or any equivariant value) off the
conull set if Φ_H is only defined a.e.

## 2. Corollary 2 — VALID WITH FIXES (citation); KNOWN

**What Timár's preprint actually states** (arXiv:0909.1090v1). The setting is Ω = {0,1}^{Z^d} with Bernoulli(1/2):

> "Theorem 1.1. For d = 1, 2, there exists a deterministic perfect matching φ_ω = φ between {x ∈ Z^d : ω(x) = 0} and
> {x ∈ Z^d : ω(x) = 1}, such that for almost every ω ∈ Ω, φ is an equivariant function (i.e., φ_ω = φ_{g(ω)} for every translation g
> of Z^d), and for any r > 0, P[dist(o, φ(o)) > r] < c / r^{d/2}."
>
> "Theorem 1.2. Consider d ≥ 3 [...] P[dist(o, φ(o)) > r] < C exp(−c r^{d−2−ε})."
>
> "Theorem 1.3. [...] There exists a sequence {Q_i} of coarser and coarser partitions of Z^d that are equivariant functions of the
> configuration ω [...] the cell C_j of o in Q_j is a 2^j-pseudocube; [...] the labels in C_j are i.i.d. Bernoulli(1/2)."

These are **two-colour** matchings between open and closed sites, with unbounded edge lengths. They are not perfect matchings of the
nearest-neighbour graph. The only remark about one-colour matchings is "(For the Z^d case the analogous problem is meaningless.)"
Searching the full text for "nearest", "neighbo(u)r", "lattice", "Cayley", "dimer" and "domino" finds no statement of a
nearest-neighbour factor perfect matching.

The attribution to Timár is second-hand:

- [LN, §1]: "Timár (2009) shows a positive answer for the usual Cayley graphs of Z^d (d > 1)." The cited item is exactly this
  preprint.
- [KM 2020, §14]: "Timar [Ti1] had actually proved earlier that the graph G_∞(Z^n, S), n ≥ 2, admits a Borel perfect matching
  µ-almost everywhere." Here [Ti1] is the same preprint.

The result is presumably derivable from Theorem 1.3 together with the augmenting-path stabilisation of §3. It is not stated or
proved there. The constructor's sentence "Timár (2009; cited in Lyons–Nazarov, Section 1) gives an FIID perfect matching of the usual
Cayley graph of Z^d" therefore cannot be checked against the cited text. On equivariance, Timár's matchings are translation-equivariant
(all translations of Z^d), so equivariance would be fine if the statement existed.

**F1 (fix).** Replace the citation by sources that state the result, preferably the last one, which gives all of Corollary 2 at once:

- (a) Gao–Jackson–Krohne–Seward, via [KM 2020, §14]: "We have seen in Theorem 11.2 (and the paragraph preceding it) that for
  Γ = Z^n, n ≥ 2, and the usual set of generators S, the graphs G(S, a) actually admit a Borel perfect matching." This holds for
  every free Borel action a. BKS write "cf. [KM16, Theorem 10.2]" for the 2016 numbering.
- (b) [BKS, Thm 1.4]. The standard Cayley graph of Z^d is bipartite, and Z^d with d ≥ 2 is not isomorphic to Z ⋉ Δ with Δ finite.
- (c) [BHT, Cor. 5.1]: "For every d ≥ 2, there is a finitary Aut(Λ^d_□)-factor of iid which is a proper edge 2d-colouring of Λ^d_□
  almost surely. Subsequently, there is a finitary Aut(Λ^d_□)-factor of iid which is a perfect matching of Λ^d_□ almost surely."
- (d) **[Wei, Theorem 2(3)]:** "Let (Γ, S) be a marked group with Γ = Δ × Z^d abelian, where Δ is the torsion part of Γ and d ∈ ω is
  its free rank. Let a : Γ ↷ X be the action of Γ on the free part of its Bernoulli shift, and G = G(a, S). [...] 3. If d ≥ 2,
  χ'(G) = χ'_B(G) = |S|." A "marked group" means S is a finite symmetric generating set with 1 ∉ S. Weilacher notes that "an
  |S|-edge coloring is a decomposition into perfect matchings" and, in §4, that "nothing in this section is specific to the
  Bernoulli shift. We only use that a is a free Borel action of Γ."

Applying (d) to Γ ↷ Free([0,1]^Γ), which is a free Borel action with null complement because Γ is infinite, gives a Borel perfect
matching of the Bernoulli graphing. By [BKS, §2] or [CL, Claim 1.11] that is an FIID perfect matching. This holds for every
generating set of every f.g. abelian group of free rank at least 2, which contains Corollary 2. [BHT, Cor. 5.2] had already given an
Aut-equivariant FIID perfect matching of a non-bipartite Cayley graph of Z²: the square lattice with both diagonals,
S = {±e1, ±e2, ±(e1+e2), ±(e1−e2)}.

**The constructor's own derivation is correct, given any of (a)–(c).**

- S generates Z^d, so S spans R^d and contains linearly independent t_1, …, t_d.
- The map φ : Z^d → H = ⟨t_i⟩ with e_i ↦ t_i is a group isomorphism, because R-independence implies Z-independence.
- Transport is Φ_H(ω) = φ(Ψ(ω∘φ)). It is H-equivariant because (φ(v)·ω)∘φ = v·(ω∘φ).
- T = {±t_i} ⊆ S is symmetric. Then apply Proposition 1. ✓

The restriction d ≥ 2 is necessary: no Cayley graph of Z has an FIID perfect matching ([Wei, Prop. 1], parity of crossing edges).

**Scope caveat for the "in particular" sentence.** The FIID notion depends on the pair (Γ, S). [BHT, §6] note that the triangular
lattice is also a Cayley graph of G_T = ⟨a, b, c | a³ = b³ = c³ = abc = 1⟩, which is the (3,3,3) von Dyck group with S of size 6.
`code_hostile_A/triangular_p3_check.py` confirms that the graph is 6-regular, that sphere sizes are 6n up to n = 16, and that every
vertex lies in exactly 6 triangles. Corollary 2, Weilacher and BKS settle the triangular lattice only as a Cayley graph of Z². As a
Cayley graph of G_T, with G_T-equivariance, it is not covered; it contains the kagome lattice (§4) as a spanning Cayley subgraph.
Write "the triangular lattice, viewed as a Cayley graph of Z²".

## 3. Corollary 3 — VALID WITH FIXES

**[BKS, Theorem 1.4], verbatim:**

> "Let Γ be a finitely generated group.
> • If Γ is isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order, then no bipartite Cayley graph of Γ admits a factor of
>   iid perfect matching a.s.
> • Else, if Γ is not isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order, then every bipartite Cayley graph of Γ admits
>   a factor of iid perfect matching a.s."

The theorem applies to H = ⟨T⟩, which is finitely generated, with the bipartite Cayley graph Cay(H,T). BKS's notion (an invariant
measure that is a factor of the Bernoulli shift) gives an equivariant measurable map, which is the input Proposition 1 needs (see §1).

**F2 (needed).** Add "T ≠ ∅". As stated, T = ∅ is a symmetric subset of S, ⟨∅⟩ = {1}, Cay({1}, ∅) is a single vertex (2-colourable,
so "bipartite"), and the trivial group is not Z ⋉ Δ. The corollary would then give an FIID perfect matching of every Cayley graph,
including the standard Cayley graph of Z, which contradicts [LN, §1], [KM, §14] and [Wei, Prop. 1]. The proof fails exactly at
"the bipartite regular graph Cay(⟨T⟩,T) has a perfect matching (König–Hall)": a 0-regular one-vertex graph has none. With T ≠ ∅ the
step is correct. A connected k-regular bipartite graph with k ≥ 1 has sides of equal size, so H has even order, and König's theorem
gives a perfect matching. Bipartiteness excludes 1 ∈ T.

**F3 (minor).**

1. In the "in particular" clause, require T to be symmetric, or replace T by T ∪ T^{-1} ⊆ S. A homomorphism to Z/2 sending T to 1
   also sends T^{-1} to 1. The rest of that clause is correct. Cay(Γ,T) is bipartite exactly when the homomorphism exists, because
   every relator then has even length. A one-ended Γ is infinite and not two-ended, hence not Z ⋉ Δ with Δ finite. BKS 1.4 then
   applies to Cay(Γ,T), a spanning subgraph of Cay(Γ,S); here Proposition 1 is used with H = Γ.
2. Finite-case details. The maximiser of Σ_{{x,y}∈P} ω_x ω_y over the finitely many perfect matchings P is a.s. unique: for P ≠ P'
   the difference is a nonzero polynomial, because an edge {x,y} ∈ P \ P' contributes the monomial ω_xω_y, which does not occur on
   the other side, so the tie set is Lebesgue-null. Define the map to be ∅ on the tie set. This keeps equivariance for every ω, which
   matters because an H-invariant perfect matching need not exist: the 4-cycle Cay(Z/4, {±1}) has none, yet the constant
   configuration is fixed by all of H. Equivariance off the tie set holds because Σ_{{x,y}∈hP} (hω)_x(hω)_y = Σ_{{x,y}∈P} ω_xω_y.
   Measurability holds because the map is determined by finitely many polynomial inequalities. ✓

Novelty: folklore level. The simplest case, where S contains an element of even order, is called "trivially positive" in
[KM 2020, §14]. The "in particular" clause is immediate from BKS 1.4.

## 4. "What this leaves open" — factual claims CORRECT (minor wording fixes)

**(i) Kagome identification: CORRECT.** Take a(z) = ωz and b(z) = ω(z − 1) + 1 with ω = e^{2πi/3}. This is the faithful model of
⟨a,b | a³ = b³ = (ab)³ = 1⟩ as the plane group p3 (classical; Coxeter–Moser). Colour the points of Z[ω] by their class in
Z[ω]/(1 − ω) ≅ F_3.

- The map g ↦ (g(0), g(1)) is a bijection from the group onto the edges of the honeycomb lattice spanned by the class-0 and
  class-1 points. The translation lattice is (1 − ω)Z[ω], and Stab(0) = ⟨a⟩ permutes the three class-1 neighbours 1, ω, ω².
- The a-cosets {g, ga, ga²} are the edges sharing the class-0 endpoint g(0). The b-cosets are the edges sharing the class-1
  endpoint g(1).
- Hence Cay(G, {a^{±1}, b^{±1}}) is the line graph of the honeycomb lattice, which is the kagome lattice.

`code_hostile_A/kagome_check.py` verifies all of this with exact Eisenstein-integer arithmetic on the ball of radius 14:

- the three relations hold;
- the map to honeycomb edges is injective;
- Cayley adjacency coincides with sharing an endpoint, checked for all pairs;
- the graph is 4-regular with exactly two triangles at each vertex;
- every honeycomb edge near 0 is hit.

[BHT, §6] state the same identification: "K [is the] Cayley graph of G_K = ⟨a,b | a³ = b³ = (ab)³ = e⟩".

**(ii) One-ended and amenable: CORRECT.** G contains the translation subgroup Z² with index 3. So G is virtually abelian, hence
amenable, and quasi-isometric to Z², hence one-ended.

**(iii) Proposition 1 and Corollary 3 do not apply: CORRECT**, but the sentence needs a fix. "Any proper T ⊆ S generates a finite
group of order 3" is false for T = ∅, which generates the trivial group. Write instead: the symmetric subsets of S are ∅, {a^{±1}},
{b^{±1}} and S. The first gives a single vertex, the next two give a triangle (3 vertices, no perfect matching), and T = S
reproduces the original question. Every nonempty sub-Cayley graph contains a triangle, so Corollary 3 never applies.

The general phrase "e.g. when every element of S has odd order" is accurate for Corollary 3. For amenable Γ it is also accurate for
Proposition 1 with currently known inputs. An abelian group generated by finitely many torsion elements is finite, so Weilacher
cannot be reached through such a T, and an amenable Γ has no non-amenable subgroups for Csóka–Lippner. For non-amenable Γ,
Proposition 1 is moot because Csóka–Lippner applies directly.

**(iv) Is the kagome case open? As far as we can tell, yes.** No work found gives an FIID perfect matching of the kagome lattice.

- [BHT, Thm 1.1] construct a finitary Aut(K)-FIID Schreier decoration of the kagome lattice, and Aut-FIID balanced orientations,
  but no perfect matching. Their Prop. 5.5 (line graphs of 2d-regular graphs with d even) does not apply, since the honeycomb
  lattice is 3-regular.
- [BHT, Question 6.1] asks whether, for vertex- or edge-transitive 2d-regular graphs, FIID proper edge colourings, perfect
  matchings, Schreier decorations and balanced orientations are equivalent. A positive answer would settle the kagome case through
  their Theorem 1.1.
- A useful reformulation for constructors (my observation, not in the sources). Let H be the honeycomb lattice. Perfect matchings of
  K = L(H) correspond exactly to orientations of H in which every in-degree is even. Each matched pair of K is a 2-edge path of H;
  orient both edges towards its middle vertex.

## 5. Literature and novelty

- **Proposition 1:** folklore. It is the standard induction of a factor from a subgroup (§1 cross-check). No explicit statement for
  perfect matchings was found, and it does not merit a "new" claim.
- **Corollary 2: KNOWN.** It is a special case of [Wei, Thm 2(3)] (arXiv 2021; Israel J. Math. 2024), and BKS cite it in §1: "More
  generally, finitely generated abelian groups which admit a measurable perfect matching were recently characterized by Weilacher
  [Wei, Theorem 2]."
  - The standard Z^d case is in GJKS ([KM 2020, §14]), [BKS, Thm 1.4] and [BHT, Cor. 5.1], and is attributed to Timár by LN and KM.
  - [BHT, Cor. 5.2] already covers the king's graph.
- **Corollary 3:** folklore-level consequence of [BKS, Thm 1.4]. Its simplest case appears in [KM 2020, §14] as "trivially positive
  [...] if S has an element of even order".
- **Has Question 1.5 been settled for further classes?**
  - Yes, for one-ended **abelian** groups with all generating sets, by [Wei, Thm 2(3)]; this predates Question 1.5. For abelian
    groups the picture is complete:
    - free rank ≥ 2: Borel perfect matchings exist for every S [Wei, Thm 2(3)];
    - Z × Δ with |Δ| even: Borel perfect matchings exist [Wei, Thm 2(2)];
    - Z × Δ with |Δ| odd: no Baire-measurable perfect matching for any S [Wei, Prop. 1]. The measure version follows from the same
      parity function f(1·y) = f(y) + 1 and the mixing of the Bernoulli shift; [BHT, §6] use the same argument for H × P.
  - **Not** settled for non-abelian virtually abelian groups (the kagome lattice; the triangular lattice as a Cayley graph of G_T),
    nor for nilpotent or polynomial-growth groups in general.
  - Checked and found not to settle new cases:
    - Kun–Tóth 2512.17071: treeings without circulations, negative results.
    - Murray 2501.07352: Borel *fractional* perfect matchings only.
    - Bernshteyn–Bowen–Weilacher 2606.11558: bipartite unbalanced graphs.
    - Bowen–Girão–Jardón-Sánchez–Terlov 2509.15000: one-ended spanning trees.
    - Bowen–Poulin–Zomback 2210.14300: bipartite, Baire category.
    - The 2026 OpenAlex citers of BKS (2611.31136, 2610.13551, 2609.33890, 2608.16464, 2602.05185, 2601.08983, 2512.18435,
      2505.04130), screened by abstract.
- **Consequences for the repository.**
  - The sheet's "What remains open" bullet ("e.g. non-bipartite Cayley graphs of Z² such as the triangular lattice") is wrong. So is
    the matching sentence in `catalog/openness/G_prob_comb.md` (P061-Q4), `catalog/openness/ATT_attributed.md` and
    `catalog/attributed/lyons-nazarov-factor-iid-perfect-matchings.md`.
  - The correction is a **literature** correction citing [Wei, Thm 2]: all f.g. abelian groups are settled. It is not "our progress".
  - Suggested replacement example of an open case: the kagome lattice Cay(⟨a,b | a³ = b³ = (ab)³ = 1⟩, {a^{±1}, b^{±1}}), and more
    generally one-ended non-abelian amenable groups.
  - On LN question (a): beyond the bipartite exceptions of BKS, *every* Cayley graph of Z × Δ with |Δ| odd is an exception
    ([Wei, Prop. 1]; e.g. Cay(Z, {±1, ±2})).

## Fix list (all minor and fully specified)

- **F1** (Corollary 2): replace "Timár (2009) gives …" by [Wei, Thm 2(3)], or by GJKS ([KM 2020, §14]), [BKS, Thm 1.4] or
  [BHT, Cor. 5.1]. Mark Corollary 2 as KNOWN. Write "the triangular lattice viewed as a Cayley graph of Z²".
- **F2** (Corollary 3): add T ≠ ∅. Without it the statement is false: T = ∅ would give an FIID perfect matching of Cay(Z, {±1}).
- **F3** (Corollary 3): use symmetric T in the "in particular" clause, and add the finite-case details from §3 (uniqueness via
  distinct monomials; ∅ on the null tie set).
- **Leaves-open paragraph:** replace "any proper T ⊆ S generates a finite group of order 3" by the list of symmetric subsets in
  §4(iii), and replace "believed to be the kagome lattice (to be checked)" by "is the kagome lattice" with the §4(i) proof or the
  [BHT] reference.
