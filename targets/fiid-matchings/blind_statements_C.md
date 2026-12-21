# Blind reconstruction C — statements-only brief (target `fiid-matchings`, problem N196)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- the problem sheet `problems/N196-*/problem.tex`, including its section "Our progress";
- this brief;
- `targets/ROLES.md`;
- the literature: Bowen–Kun–Sabok arXiv:2106.01988 [BKS], Lyons–Nazarov arXiv:0911.0092, Csóka–Lippner arXiv:1211.2374 [CL],
  Weilacher arXiv:2104.14646, Conway–Rossetti arXiv:math/0311476, textbooks, and anything else in print.

**Forbidden:** every other file in `targets/fiid-matchings/` (constructor, audit and blind files and their code). Write only
`targets/fiid-matchings/blind_reconstruction_C.md` and code in `targets/fiid-matchings/code_blind_C/`.

## Conventions
- Γ is an infinite finitely generated group and S ⊂ Γ a finite symmetric generating set with 1 ∉ S. Cay(Γ,S) has edges {x, xs}.
- A (Γ-)FIID perfect matching is a measurable Γ-equivariant map from i.i.d. uniform [0,1] vertex labels to edge sets that is
  a.s. a perfect matching.
- "Bipartite" means "has no odd cycle".
- H₁(Γ;F₂) = Γ^{ab} ⊗ F₂; b₁(Γ) = rank of Γ^{ab}.
- Z ⋉ (odd) means Z ⋉ Δ with Δ a finite normal subgroup of odd order.

## Verified inputs you may use as black boxes
- **(J1) Sub-Cayley lift.** If T ⊆ S is symmetric and nonempty and Cay(⟨T⟩,T) has a ⟨T⟩-FIID perfect matching, then
  Cay(Γ,S) has a Γ-FIID perfect matching.
- **The verified items (1), (2) and (3) of "Our progress" on the N196 sheet:**
  - (1) two finite subgroups whose union generates an infinite group;
  - (2) every Cayley graph of p3, in particular Cay(⟨a,t⟩, {a^{±1}, t^{±1}}) for a rotation a of order 3 and a translation t;
  - (3) the two-ended dichotomy and the slab criterion.
- **Published theorems:** BKS Theorem 1.4 and Corollary 1.2, Csóka–Lippner, and Lyons–Nazarov.

## Claims
- **V1.** If S contains an element of finite even order, Cay(Γ,S) has an FIID perfect matching.
- **V2.**
  - (a) If dim_{F₂} H₁(Γ;F₂) ≥ 2, i.e. Γ surjects onto (Z/2)², then every Cayley graph of Γ has an FIID perfect matching.
    In particular this holds when b₁(Γ) ≥ 2.
  - (b) The threshold 2 is sharp: Z × Z/3 has dim H₁ = 1 and a bipartite Cayley graph with no FIID perfect matching.
- **V3. Nilpotent dichotomy.** Let Γ be an infinite finitely generated nilpotent group.
  - If Γ ≅ Z ⋉ (odd), no Cayley graph of Γ has an FIID perfect matching.
  - Otherwise every Cayley graph of Γ has one.
  - Include the group-theoretic facts used: a non-virtually-cyclic Γ has b₁ ≥ 2; a virtually cyclic Γ whose torsion
    subgroup has even order has dim H₁(Γ;F₂) ≥ 2.
- **V4.** Every Cayley graph has an FIID perfect matching for each of the following groups:
  - BS(1,n) = ⟨a,t | tat⁻¹ = aⁿ⟩ with n odd, n ≠ 1;
  - every group with a D_∞ quotient;
  - every group surjecting onto Z²;
  - Γ₁ × Γ₂ infinite, where each factor has a Z/2 quotient;
  - lamplighters B ≀ Z with |B^{ab}| even;
  - Z² ⋊_A Z with det(A − I) even.
- **V5. Closed flat 3-manifold groups (the ten 3-dimensional Bieberbach groups).**
  - dim H₁(Γ;F₂) ≥ 2 for exactly eight of them: all except the tricosm and the hexacosm groups.
  - Hence every Cayley graph of those eight has an FIID perfect matching.
- **V6. Parity criterion.** Let f: Γ → Z/2 be a nonzero homomorphism and let T ⊆ S ∩ f⁻¹(1) be symmetric and nonempty.
  If ⟨T⟩ is finite, or infinite and not isomorphic to Z ⋉ (odd), then Cay(Γ,S) has an FIID perfect matching.
- **V7. Odd-coset contraction.** Let K be infinite, amenable, finitely generated and not virtually cyclic, and T a finite
  symmetric generating set of K with 1 ∉ T. Let A ≤ K be a finite subgroup of odd order with ⟨T ∩ A⟩ = A, and suppose there
  is a homomorphism f: K → Z/2 with f(t) = 1 for every t ∈ T ∖ A.
  - Then Cay(K,T) has a K-FIID perfect matching, and by (J1) so does every Cay(Γ,S) with S ⊇ T.
  - Include the finite fact used: if |A| is odd and T ∩ A generates A, then Cay(A, T ∩ A) with one vertex deleted has a
    perfect matching.
- **V8. Examples of V7.**
  - (a) In the wallpaper groups p3m1 and p31m, let r be a rotation of order 3 and g a glide reflection. Then
    Cay(⟨r,g⟩, {r^{±1}, g^{±1}}) has an FIID perfect matching.
  - (b) Let B be finite of odd order, S_B a symmetric generating set of B, and S = S_B ∪ {t^{±1}} in B ≀ Z. Then
    Cay(B ≀ Z, S) has an FIID perfect matching.
  - (c) Let K be a crystallographic group of dimension ≥ 2 and T = T_A ∪ T′ a symmetric generating set, where T_A
    generates a finite subgroup A of odd order and every element of T′ reverses orientation. Then Cay(K,T) has an FIID
    perfect matching.
- **V9. Wallpaper groups.**
  - (a) dim H₁(Γ;F₂) is: p1 2, p2 3, pm 3, pg 2, cm 2, pmm 4, pmg 3, pgg 2, cmm 3, p4 2, p4m 3, p4g 2, p3 0, p3m1 1,
    p31m 1, p6 1, p6m 2.
  - (b) Every Cayley graph of each of the 17 wallpaper groups has an FIID perfect matching. In particular this holds for
    every Cayley graph of p3m1 and of p31m.
- **V10. Fractional criterion.** Let Γ be amenable. Cay(Γ,S) has an FIID perfect matching iff it has an FIID perfect
  fractional matching τ such that, almost surely, the graph {e : τ(e) > 0} has no odd cycle and no two-ended component.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing).
- Check every hypothesis of each external theorem you use; quote the exact statement and theorem number.
- Exact computations (for example of dim H₁ for the 17 wallpaper groups, or an enumeration of generating sets) are welcome as
  evidence in `code_blind_C/`. They are not proofs of the infinite statements.
- A literature check: say for each claim whether it is in print (with an exact citation) or new as far as you can tell.
