Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `invariant-colouring-gap`, problem N194)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N194-*/problem.tex` (it describes the known example of Ferudun's preprint);
- the literature: Lyons–Nazarov, arXiv:0911.0092; Conley–Kechris; the Kechris–Marks survey; Aldous–Lyons, *Processes on unimodular random networks* (Question 10.5);
  Bergelson–McCutcheon, *Recurrence for semigroup actions and a non-commutative Schur theorem*, Contemp. Math. 215 (1998);
  Abrishami–Esperet–Giocanti–Hamann–Knappe–Möller, arXiv:2411.01951; and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/invariant-colouring-gap/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/invariant-colouring-gap/blind_reconstruction_A.md` and code in `targets/invariant-colouring-gap/code_blind_A/`.

## Setting
Γ is a group and S ⊂ Γ∖{1} is symmetric (S = S^{−1}). Cay(Γ, S) has the edges g ~ gs, s ∈ S; Γ acts by left multiplication. χ(Γ, S) is its chromatic number. χ_inv(Γ, S) is the least K such
that Cay(Γ, S) has a random proper K-colouring f: Γ → {1, …, K} whose law is invariant under f ↦ f(γ^{−1}·) for all γ ∈ Γ. F_2 is the free group on a, b.

## Claims
**C1 (sixteen generators of F_2).** For S_0 = {a^{±1}, a^{±3}} ∪ {(b^ja²)^{±1} : j ∈ {±1, ±2, ±3}}: S_0 generates F_2, χ(F_2, S_0) = 3 and χ_inv(F_2, S_0) = 4. So the Lyons–Schramm question has a
negative answer on a free group.

**C2 (all pairs, one group).** Let 3 ≤ k ≤ K be integers, m = K³,
s_{δ,j} = a^{−δ²}b^{Kj}a^{δ²+δ} (2 ≤ δ ≤ K−1, 1 ≤ j ≤ m), and S_{k,K} = {a^{±1}} ∪ {b^{±j} : 1 ≤ j ≤ k−1} ∪ {s_{δ,j}^{±1}}.
Then S_{k,K} is a finite symmetric generating set of F_2, χ(F_2, S_{k,K}) = k and χ_inv(F_2, S_{k,K}) = K. The set of all pairs (χ, χ_inv) for finite symmetric generating sets of F_2 is
{(2, 2)} ∪ {(k, K) : 3 ≤ k ≤ K}.

**C3 (other groups).** (a) The last sentence of C2 holds for every finitely generated group with a surjective homomorphism onto F_2. (b) Let Γ be finitely generated, containing a non-abelian free
subgroup, and let U ∌ 1 be a finite symmetric generating set. For every K ≥ 3 there is a finite symmetric S ⊃ U, 1 ∉ S, with χ(Γ, S) ≤ 3χ(Γ, U) and χ_inv(Γ, S) ≥ K. (c) A finitely generated group
that is amenable or contains a non-abelian free subgroup is amenable if and only if χ_inv(Γ, S) = χ(Γ, S) for every finite symmetric generating set S ∌ 1. (d) F_2 × ℤ is torsion-free, one-ended and
residually finite, so (a) gives such examples.

**C4 (an infinite set; recurrence).** Let S_∞ = {a^{±1}} ∪ {t_{δ,j}^{±1} : δ ≥ 2, j ≥ 1}, t_{δ,j} = a^{−δ²}b^ja^{δ²+δ}. (a) For every measure preserving action of F_2 on a probability space (X, μ)
and every measurable A with μ(A) > 0 there is s ∈ S_∞ with μ(A ∩ sA) > 0. (b) Cay(F_2, S_∞) has no invariant random proper colouring with countably many colours. (c) χ(F_2, S_∞) = 3.
(d) Every countable group Γ that contains a non-abelian free subgroup contains a symmetric set S of measurable recurrence with χ(Γ, S) = 3, that is, S is not a set of chromatic recurrence; this answers
Question 4.3 C of Bergelson–McCutcheon with "yes" (check their definitions and the left/right conventions).

**C5 (periodic colourings).** A colouring of a locally finite graph G is periodic if the group of automorphisms of G preserving it has finitely many orbits on V(G). For every K ≥ 3 there is a connected locally
finite graph G with χ(G) = 3 that has a periodic proper colouring, such that every periodic proper colouring of G uses at least K colours. So Problem 4.9 of arXiv:2411.01951 (v3 numbering; is there a function f such
that every locally finite graph with a periodic proper colouring has one with f(χ(G)) colours?) has a negative answer.

**C6 (all non-amenable groups, finitely many orbits).** Let Γ be a finitely generated non-amenable group. There are a connected locally finite graph G with χ(G) = 3 and an action of Γ on G by automorphisms, free on
V(G) with finitely many orbits on V(G), such that no probability measure on the proper 3-colourings of G is Γ-invariant.

**C7 (two more families).** (a) Let n ≥ 2, let D ⊂ ℤ^n contain exactly one vector of every pair {h, −h}, h ∈ {−1, 0, 1}^n∖{0}, let F be free with basis {b_h : h ∈ D}, m ≥ 8^n, and
S = {(b_h^j, h)^{±1} : h ∈ D, 1 ≤ j ≤ m} ⊂ Γ = F × ℤ^n. Then S generates Γ, χ(Γ, S) = 3 and χ_inv(Γ, S) = 2^n. (b) Let m ≥ 7 be odd, Γ_m = ⟨a, b | a^5 = b^m⟩ and
S = {a^{±1}, a^{±4}, a^{±6}, a^{±9}} ∪ {b^j : j odd, m ∤ j, |j| ≤ 2m−1}. Then S generates Γ_m, Γ_m is torsion-free and one-ended, χ(Γ_m, S) = 3 and χ_inv(Γ_m, S) = 5.

**C8 (literature).** The plain negative answer to the Lyons–Schramm question is known only from Ferudun's unrefereed preprint (one group with torsion, χ = 3, χ_inv = 4). C1–C7 are otherwise not in print. The
corresponding statement of C4(d) for *topological* recurrence is known for F_2 (Bergelson–McCutcheon, Theorem 2.6(c)). Check these statements.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: C1, C2, C4, C3, C5, then C6, C7, C8.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For C8: exact citations of anything that implies C1–C7, or say that none was found, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
