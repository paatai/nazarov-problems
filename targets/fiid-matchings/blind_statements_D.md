# Blind reconstruction D — statements-only brief (target `fiid-matchings`, problem N196, tricosm and hexacosm)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute each claim below
independently, from the statements alone.

**Allowed reading:**
- the problem sheet `problems/N196-*/problem.tex`, including its section "Our progress";
- this brief and `targets/ROLES.md`;
- the literature: Bowen–Kun–Sabok arXiv:2106.01988 [BKS]; Weilacher, *Borel edge chromatic numbers of Schreier graphs*,
  arXiv:2104.14646 (Israel J. Math. 2024); Conley–Jackson–Marks–Seward–Tucker-Drob arXiv:2009.06721 [CJMST]; Lyons–Nazarov
  arXiv:0911.0092; Csóka–Lippner arXiv:1211.2374; Conway–Rossetti arXiv:math/0311476; textbooks; anything else in print.

**Forbidden:** every other file in `targets/fiid-matchings/` (constructor, audit and blind files and their code);
`targets/SIXTH_PASS_CANDIDATES.md`, `targets/SEVENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history
(`git log`, `git show`) of these files and of `targets/fiid-matchings/`. Write only
`targets/fiid-matchings/blind_reconstruction_D.md` and code in `targets/fiid-matchings/code_blind_D/`.

## Setting and conventions
- Γ = Z² ⋊_ρ Z with multiplication (v,n)(w,m) = (v + ρⁿw, n + m), where
  - tricosm: ρ = ((0,−1),(1,−1)) (order 3);
  - hexacosm: ρ = ((1,−1),(1,0)) (order 6).
  These are the fundamental groups of the two closed flat 3-manifolds whose groups have dim_{F₂} H₁(Γ;F₂) = 1.
- t = (0,1), e₁ = ((1,0),0); for g = (v,n), h(g) = n is the t-exponent; g is *odd* or *even* according to the parity of h(g).
  "Translations" are the elements (v,0), v ≠ 0.
- S ⊂ Γ is a finite symmetric generating set with 1 ∉ S; Cay(Γ,S) has edges {x, xs}, s ∈ S.
- An FIID perfect matching is a measurable Γ-equivariant map from i.i.d. uniform [0,1] vertex labels to edge sets that is
  almost surely a perfect matching.
- *Borel(S)* means: for every free Borel action of Γ on a standard Borel space X, the Schreier graph 𝒢_S(X) (edges {z, s·z},
  s ∈ S) has a Borel perfect matching. Borel(S) implies that Cay(Γ,S) has an FIID perfect matching (apply it to the free
  part of the Bernoulli shift); check this reduction.

## Verified inputs you may use as black boxes
- The verified items of "Our progress" on the N196 sheet, including the sub-Cayley lift: if T ⊆ S is symmetric and
  nonempty and Cay(⟨T⟩,T) has a ⟨T⟩-FIID perfect matching, then Cay(Γ,S) has a Γ-FIID perfect matching.
- Published theorems, with their exact hypotheses checked: BKS Theorem 1.4, CJMST Theorems 1.3/6.4 and 4.8 (finite Borel
  asymptotic dimension and asymptotic separation index), Weilacher's theorems.

## Claims
- **W1 (the main target).** For both groups and S = {t^{±1}, e₁^{±1}}: Borel(S) holds; hence Cay(Γ,S) has an FIID perfect
  matching. (The N196 sheet lists these two Cayley graphs as the smallest open examples.)
- **W2.** Borel(S) holds whenever S contains an odd element and a translation.
- **W3.** Borel(S) holds whenever S contains an element a with h(a) = ±1 and an even element b ∉ ⟨a⟩.
- **W4.** If the odd elements of S generate a subgroup of finite index in Γ (in particular, if every element of S is odd),
  Cay(Γ,S) has an FIID perfect matching.
- **W5.** A generating set S is covered by none of W2, W3, W4 if and only if S contains no translation, every odd element of
  S has |h| ≥ 3, and the odd elements of S generate a subgroup of infinite index.
- **W6.** For both groups, Borel(S) holds for every S that contains t^{±2}. In particular, in the tricosm,
  Borel({(e₁t³)^{±1}, (t²)^{±1}}) holds.
- **W7 (automorphisms).**
  - (a) If φ is an automorphism of Γ and Borel(S₀) holds, then Borel(φ(S₀)) holds.
  - (b) For u ∈ Z², the map ψ_u that fixes Z² pointwise and sends t to (u,1) extends to an automorphism of Γ, and
    ψ_u(t²) = ((I+ρ)u, 2).
  - (c) Tricosm: I + ρ is invertible over Z, so every element of t-exponent 2 is an automorphic image of t²; hence, with
    W6, Borel(S) holds for every S containing an element of t-exponent ±2.
  - (d) Hexacosm: (I+ρ)Z² has index 3 in Z², so W6 and (b) give Borel(S) for every S containing an element (w,2) with
    w ∈ (I+ρ)Z²; and no automorphism of Γ maps t² or t^{−2} to an element (w,2) with w ∉ (I+ρ)Z².
- **W8 (novelty).** None of W1–W7 is in print (check Weilacher's Theorems 1–2 and Problem 4, BKS Theorem 1.4 and
  Question 1.5, and the works citing BKS).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (counterexample or the exact failing step), or NOT RECONSTRUCTED
  (what is missing). Record that this is a level-1 reconstruction. Priority order: W1; then W2–W5 and W7; then W6. If W1
  or W6 does not close after a serious attempt, say exactly which lemma you are missing; the coordinator may then give
  level-2 statements.
- Check every hypothesis of each external theorem you use; quote the exact statement and theorem number.
- Finite computations (for example perfect matchings of finite quotients or tori built from your construction) are welcome
  as evidence in `code_blind_D/` (at most 2 cores, `nice -n 10`, files < 1 MB). They are not proofs of the infinite
  statements.
- A literature check for W8.
