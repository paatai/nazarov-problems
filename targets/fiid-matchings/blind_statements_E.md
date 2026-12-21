# Blind reconstruction E — statements-only brief (target `fiid-matchings`, problem N196, two-ended groups)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below
independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N196-*/problem.tex` (items (1)–(4) of "Our progress" are verified; item (3) is the two-ended
  dichotomy and the slab criterion);
- the verified files behind item (3): `targets/fiid-matchings/constructor_B.md` (§4, Propositions 4.1–4.3 and Remark 4.4),
  `targets/fiid-matchings/audit_hostile_B.md`, `targets/fiid-matchings/code_B/` and `targets/fiid-matchings/code_hostile_B/`;
- the literature, in particular Bowen–Kun–Sabok (arXiv:2106.01988), Csóka–Lippner, Lyons–Nazarov, Weilacher ("Borel edge
  colorings for finite-dimensional groups"), Kastner–Lyons (arXiv:2310.20047), Grebík–Rozhoň (arXiv:2103.14112),
  Lovász–Plummer (*Matching Theory*), Kechris–Miller (*Topics in orbit equivalence*), and anything else in print.

**Forbidden:**
- every other file in `targets/fiid-matchings/` (in particular every `constructor_*` file other than `constructor_B.md`, every
  `code_*` directory other than the two above, `AUDIT.md`, every `blind_*` and `audit_*` file other than
  `audit_hostile_B.md`);
- `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history
  (`git log`, `git show`) of these files and of `targets/fiid-matchings/`.

Write only `targets/fiid-matchings/blind_reconstruction_E.md` and code in `targets/fiid-matchings/code_blind_E/`.

## Setting
Γ is a finitely generated group, Δ ⊴ Γ a finite normal subgroup, π : Γ → ℤ a surjective homomorphism with kernel Δ, and S a
finite symmetric generating set of Γ with 1 ∉ S. G = Cay(Γ,S) has vertex set Γ and edges {g, gs} (g ∈ Γ, s ∈ S). The level
n is π^{-1}(n); the slab of length ℓ is the subgraph of G induced on π^{-1}([1,ℓ]); and P = {ℓ ≥ 1 : the slab of length ℓ has a
perfect matching}. "FIID perfect matching" is as in the sheet (a perfect matching that is a factor of i.i.d. labels,
equivariant under the left action of Γ).

## Claims
- **X1 (slab theorem).**
  - (i) If the subgroup ⟨S ∩ Δ⟩ has even order, then P = {1, 2, 3, …}.
  - (ii) If |Δ| is even and some s ∈ S has π(s) even (π(s) = 0 allowed), then P contains every sufficiently large integer.
    In particular this holds whenever |Δ| is even and G is not bipartite.
  - (iii) If |Δ| is odd, or every s ∈ S has π(s) odd, then P contains no odd number.
  - Hence gcd(P) = 1 if and only if |Δ| is even and some s ∈ S has π(s) even.
- **X2 (range one).** If π(S) ⊆ {−1, 0, 1} and S ∩ Δ ≠ ∅ (|Δ| of any parity), then for odd ℓ the slab of length ℓ has a perfect
  matching if and only if every connected component of the slab has an even number of vertices.
- **X3 (question (a) for two-ended groups).** Let Γ be a finitely generated two-ended group and S any finite symmetric generating
  set. Then Cay(Γ,S) has an FIID perfect matching if and only if Γ has no finite normal subgroup of odd order with quotient
  isomorphic to ℤ. In particular the answer does not depend on S.
- **X4 (Borel version).** Under the hypothesis of X3 (no finite normal subgroup of odd order with quotient ℤ), for every free
  Borel action of Γ on a standard Borel space the Schreier graph (edges {x, s·x}, s ∈ S) has a Borel perfect matching.
- **X5 (novelty).** No earlier proof of X1(ii), or of X3 for non-bipartite Cayley graphs, is in print. Report KNOWN (citation)
  or NEW AS FAR AS WE CAN TELL (searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction. Priority: X1(ii) first (it is the heart), then X1(i),
  (iii), X3, X2, X4. If X1(ii) does not close after a serious attempt, say exactly which lemma is missing; the coordinator may
  then give level-2 statements.
- You may cite the verified item (3) of the sheet (with the exact statement used) and published results, after checking
  their hypotheses.
- Numerics in `code_blind_E/` are welcome as evidence, never as proof (exact certificates preferred: an explicit perfect
  matching, or a Tutte barrier; at most 2 cores, `nice -n 10`, files < 1 MB). Constants are not to be chased.
