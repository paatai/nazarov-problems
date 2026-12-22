Curated by Paata Ivanisvili

# Blind reconstruction A — statements-only brief (target `fiid-matching-exponential`, problem N196)

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute each claim below independently, from the statements alone.

**Allowed reading:** the problem sheet `problems/N196-*/problem.tex` (items (1)–(8) of its section "Our progress" are audited and may be used); this brief; `targets/ROLES.md`; the literature (in particular Lyons–Nazarov arXiv:0911.0092, Csóka–Lippner arXiv:1211.2374, Bowen–Kun–Sabok arXiv:2106.01988, Timár arXiv:1805.10690, Conley–Gaboriau–Marks–Tucker-Drob arXiv:2104.07431; Lovász–Plummer, *Matching Theory*; Schrijver, *Combinatorial Optimization*; textbooks).

**Forbidden:** every other file in `targets/fiid-matching-exponential/` and in `targets/fiid-matching-subexponential/`; the block N196 and the leads on N196 in `catalog/recheck/sweep2_G.md`; `STATE.md`, `PROGRESS.md`; the git history of these files. Write only `targets/fiid-matching-exponential/blind_reconstruction_A.md` and code in `targets/fiid-matching-exponential/code_blind_A/`.

## Definitions
- All graphs are simple. A graph G with vertex set V is *one-ended* if it is infinite, connected, locally finite, and G∖F has exactly one infinite component for every finite F ⊂ V. It is *vertex-transitive* if Aut(G) acts transitively on V. It is *amenable* if inf |∂F|/|F| = 0 over all finite nonempty F ⊂ V, where ∂F is the set of edges with exactly one endpoint in F.
- A *p.m.p. graphing* 𝒢 on a standard probability space (X,μ) is a symmetric Borel subset of X×X without points (x,x), with vertex degrees bounded by a constant, such that every Borel bijection θ: Y₁ → Y₂ between Borel subsets of X with θ(x) in the component of x for all x preserves μ. It is *hyperfinite* if for every κ > 0 there is a Borel equivalence relation ℱ with finite classes, each contained in one component of 𝒢, such that μ{x : some neighbour y of x has (x,y) ∉ ℱ} ≤ κ.
- A *measurable perfect matching* of 𝒢 is a symmetric Borel set M ⊂ 𝒢 such that μ-almost every x has exactly one y with (x,y) ∈ M (and no x has more than one).
- For a finitely generated group Γ and a finite symmetric generating set S, 1 ∉ S, Cay(Γ,S) has vertex set Γ and edges {g,gs}, s ∈ S; Γ acts by left multiplication. A *factor-of-IID (FIID) perfect matching* of Cay(Γ,S) is a measurable Γ-equivariant map, defined almost everywhere on [0,1]^Γ with the product Lebesgue measure, whose values are almost surely perfect matchings of Cay(Γ,S). For a vertex-transitive graph G an *Aut(G)-FIID perfect matching* is defined in the same way with [0,1]^V and Aut(G).

## Published results that may be used as black boxes
Classical matching theory (structure theorems, polyhedral descriptions, algorithms) with exact references; the Ornstein–Weiss / Connes–Feldman–Weiss theorem (p.m.p. actions of countable amenable groups are hyperfinite); Csóka–Lippner, Theorem 1.1 (non-amenable groups) and Lemma 2.5 with Corollary 2.6 (small edge cuts); Bowen–Kun–Sabok, Corollary 1.2 and Theorem 1.4 (bipartite graphs); one-ended spanning trees (Timár; Conley–Gaboriau–Marks–Tucker-Drob); Borel colourings of bounded degree Borel graphs (Kechris–Solecki–Todorcevic); item (6)(e) of the sheet (two-ended groups).

## Claims
- **P1.** Let G be a one-ended vertex-transitive graph that is not bipartite. Let 𝒢 be a hyperfinite p.m.p. graphing such that for μ-almost every x the component of x is isomorphic to G. Then 𝒢 has a measurable perfect matching. (No assumption on the growth of G.)
- **P2.** Let 𝒢 be a hyperfinite p.m.p. graphing whose components are almost surely one-ended. Suppose that there are c ∈ (0,1), L ∈ ℕ and a Borel function w on the edges with values in [c,1] such that in almost every component: (a) the sum of w over the edges at each vertex is 1; (b) the sum of w over ∂S is at least 1+c for every finite set S of vertices whose size is odd and at least 3; (c) through every vertex there is a closed walk of odd length at most L. Then 𝒢 has a measurable perfect matching.
- **P3.** Let Γ be a finitely generated one-ended amenable group and S a finite symmetric generating set, 1 ∉ S, such that Cay(Γ,S) is not bipartite. Then for every essentially free p.m.p. action of Γ on a standard probability space the graph with edges {x, s·x} (s ∈ S) has a measurable perfect matching; in particular Cay(Γ,S) has an FIID perfect matching. (Examples: BS(1,2) = ⟨a,t | tat^{−1} = a²⟩ with S = {a^{±1},t^{±1}}; lamplighter groups; lattices in Sol.)
- **P4** (Bowen–Kun–Sabok, Question 1.5: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?"). Yes: every Cayley graph of every one-ended finitely generated group has an FIID perfect matching.
- **P5** (question of Lyons and Nazarov). Let Γ be an infinite finitely generated group and S a finite symmetric generating set, 1 ∉ S. Then Cay(Γ,S) has an FIID perfect matching if and only if Γ is not of the form ℤ⋉Δ with Δ a finite normal subgroup of odd order.
- **P6.** Every amenable, one-ended, non-bipartite vertex-transitive graph G has an Aut(G)-FIID perfect matching.
- **P7** (novelty). P1–P3 and P6 are not in print, and Question 1.5 of Bowen–Kun–Sabok has not been answered in the literature for non-bipartite Cayley graphs of amenable groups of exponential growth.

## Not claimed
Borel matchings that are perfect at every point; rates or tail bounds; anything new for bipartite graphs or for non-amenable groups; graphings without the uniform conditions of P2.

## What to deliver
For each claim: VALID (your own complete proof, black boxes quoted with exact hypotheses), INVALID (counterexample or the exact failing step), or NOT RECONSTRUCTED (the smallest missing lemma). Priority: P1, then P3–P5 as consequences, then P2, P6, P7. Record that this is a level-1 reconstruction. Start the file early with a reading record (every file opened, with Pacific times) and save often.
