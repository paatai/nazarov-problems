Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `fiid-o2`, problem N196)

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute each claim below
independently, from the statements alone.

**Allowed reading:**
- the problem sheet `problems/N196-*/problem.tex`, including its section "Our progress" (items (1)–(6) are verified);
- this brief and `targets/ROLES.md`;
- the verified material behind sheet item (5), which you may use and cite: `targets/fiid-matchings/constructor_D.md`,
  `targets/fiid-matchings/audit_hostile_D.md`, `targets/fiid-matchings/blind_reconstruction_D.md`, and in
  `targets/fiid-matchings/AUDIT.md` the sections on constructors C and D;
- the literature: Bowen–Kun–Sabok arXiv:2106.01988 [BKS]; Weilacher, *Borel edge chromatic numbers of Schreier graphs*,
  arXiv:2104.14646; Conley–Jackson–Marks–Seward–Tucker-Drob arXiv:2009.06721 [CJMST]; Lovász–Plummer, *Matching Theory*;
  textbooks; anything else in print.

**Forbidden:** every other file in `targets/fiid-o2/` (constructor, audit and code files); every file in
`targets/fiid-mapping-tori/`; in `targets/fiid-matchings/`, all files of constructor E and the other sections of
`AUDIT.md`; `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git
history (`git log`, `git show`, `git diff`) of these files and of `targets/fiid-o2/`. Write only
`targets/fiid-o2/blind_reconstruction_A.md` and code in `targets/fiid-o2/code_blind_A/`.

## Setting and conventions (as in sheet item (5))
- Γ = Z² ⋊_ρ Z with (v,n)(w,m) = (v + ρⁿw, n + m), where ρ = [[0,−1],[1,−1]] (rows; order 3, the *tricosm* group) or
  ρ = [[1,−1],[1,0]] (order 6, the *hexacosm* group). t = (0,1), e₁ = ((1,0),0), e₂ = ((0,1),0); for g = (v,n),
  h(g) = n is the *t-exponent*, and g is *odd* or *even* according to the parity of h(g). *Translations* are the elements
  (v,0), v ≠ 0. We write (w,m) = (w,0)t^m, so e₁t³ = ((1,0),3).
- S ⊂ Γ is a finite symmetric generating set with 1 ∉ S; S_odd is the set of odd elements of S; Cay(Γ,S) has edges
  {x, xs}, s ∈ S.
- *Borel(S)* (Borel-matchable): for every free Borel action of Γ on a standard Borel space X, the Schreier graph 𝒢_S(X)
  (edges {z, s·z}, s ∈ S) has a Borel perfect matching. Borel(S) implies that Cay(Γ,S) has an FIID perfect matching
  (sheet item (5)).

## Verified inputs you may use as black boxes
- The verified items of "Our progress" on the N196 sheet, in particular item (5)(a)–(c), and the verified lemmas of
  `targets/fiid-matchings/constructor_D.md` and `blind_reconstruction_D.md` (cite them by name and check that their
  hypotheses hold where you use them).
- Published theorems, with their exact hypotheses checked: BKS Theorem 1.4, CJMST Theorems 1.3/6.4 and 4.8, Weilacher's
  theorems, and classical matching theory (for example the Gallai–Edmonds structure theorem and Gallai's lemma on
  factor-critical graphs, Lovász–Plummer Ch. 3).

## Claims
- **Q0 (group facts).** In the tricosm group (I+ρ)Z² = Z²; in the hexacosm group (I+ρ)Z² = {(x,y) : x + y ≡ 0 (mod 3)}.
  In both groups t⁶ is central and c³ = t⁶ for every c = (w,2).
- **Q1 (an element of t-exponent ±2).** In the hexacosm group, if S contains an element (w,±2) with w ∉ (I+ρ)Z², then
  Borel(S). Together with sheet item (5)(b): in both groups, every S containing an element of t-exponent ±2 is
  Borel-matchable.
- **Q2 (the hexacosm example of (5)(d)).** In the hexacosm group, S = {(e₁t³)^{±1}, (e₁t²)^{±1}} generates Γ and Borel(S)
  holds.
- **Q3 (the tricosm example of (5)(d)).** In the tricosm group, S = {(e₁t³)^{±1}, (t⁴)^{±1}} generates Γ and Borel(S)
  holds.
- **Q4 (an element of t-exponent ±4).** In both groups, every S containing an element of t-exponent ±4 is Borel-matchable.
- **Q5 (tricosm, every generating set).** In the tricosm group, Borel(S) holds for every finite symmetric generating set S.
- **Q6 (hexacosm, every generating set).** In the hexacosm group, Borel(S) holds for every finite symmetric generating set S.
- **Q7 (consequence).** By Q5 and Q6, every Cayley graph of the tricosm and hexacosm groups has an FIID perfect matching,
  so no generating set remains in the class described in sheet item (5)(d); with sheet item (4)(a), every Cayley graph of
  each of the ten closed flat 3-manifold groups has an FIID perfect matching.
- **Q8 (novelty).** None of Q1–Q6 is in print. Check Weilacher's Theorems 1–2 and Problem 4, BKS Theorem 1.4 and
  Question 1.5, and the works citing BKS, Weilacher and CJMST.

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (counterexample or the exact failing step), or NOT RECONSTRUCTED
  (what is missing). Record that this is a level-1 reconstruction. Priority order: Q1 and Q2; then Q3 and Q4; then Q5, Q6
  and Q7; then Q0 and Q8. If a claim does not close after a serious attempt, say exactly which lemma you are missing; the
  coordinator may then give level-2 statements.
- Check every hypothesis of each external theorem and each verified lemma you use; quote the exact statement and number.
  If you use a gluing lemma from `blind_reconstruction_D.md`, check its proof yourself: it was accepted with blind
  reconstruction D but was not separately audited.
- Finite computations (for example, your construction run on finite quotients) are welcome as evidence in `code_blind_A/`
  (at most 2 cores, `nice -n 10`, files < 1 MB). They are not proofs of the infinite statements.
- A literature check for Q8.
- Start the file early with your reading record (every file opened, with PT times from `TZ=America/Los_Angeles date`) and
  save incrementally.
