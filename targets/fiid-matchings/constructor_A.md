# Constructor A (coordinator, continuation run, 2026-12-20 ~19:40 PT) — fiid-matchings / N196 (P061-Q4)

Status: CLAIM UNDER AUDIT (hostile audit + blind reconstruction not yet done). Nothing here is verified.

Problem (sheet N196): for which Cayley graphs Cay(Γ,S) (Γ infinite, finitely generated; S finite symmetric generating set) is there
a Γ-factor-of-IID (FIID) perfect matching? (a) Is the usual Cayley graph of Z the only exception? (b) (Bowen–Kun–Sabok,
arXiv:2106.01988, Question 1.5) does every one-ended Cayley graph admit one? The sheet's "What remains open" item currently lists
"non-bipartite Cayley graphs of Z² such as the triangular lattice" as open. The proposition below shows these cases are settled
by Timár's theorem, so that sentence is wrong.

Conventions: vertex labels ω = (ω_x)_{x∈Γ} i.i.d. uniform on [0,1]; Γ acts on labels by (γω)_x = ω_{γ^{-1}x} and on edge sets by
left multiplication; edges of Cay(Γ,S) are {x, xs}, s ∈ S. An FIID perfect matching is a measurable map Φ with Φ(γω) = γΦ(ω)
for all γ, such that Φ(ω) is a perfect matching for a.e. ω. (If the source's definition uses edge labels, or labels in another
standard probability space, the argument is the same.)

## Proposition 1 (spanning Cayley subgraphs)
Let T ⊆ S be symmetric and H = ⟨T⟩. If Cay(H,T) admits an H-FIID perfect matching, then Cay(Γ,S) admits a Γ-FIID perfect
matching.

Proof. The spanning subgraph of Cay(Γ,S) with edges {x, xt}, t ∈ T, is the disjoint union of the left cosets c = rH (r ∈ Γ),
and x ↦ r^{-1}x is a graph isomorphism from the coset rH (with these edges) onto Cay(H,T). Fix a representative r_c of every
coset c ∈ Γ/H (any choice). Let Φ_H be an H-FIID perfect matching of Cay(H,T). For ω ∈ [0,1]^Γ put ω^c(h) := ω(r_c h) (h ∈ H)
and M_c(ω) := r_c Φ_H(ω^c), a perfect matching of the coset c; set M(ω) := ∪_c M_c(ω). The ω^c are i.i.d. uniform labels on H,
so a.s. every M_c is a perfect matching of c (countably many cosets), and M(ω) is a perfect matching of Cay(Γ,S).
Equivariance: let γ ∈ Γ and c' = γ^{-1}c. Then γ^{-1}r_c ∈ c', so γ^{-1} r_c = r_{c'} h_0 with h_0 ∈ H, and
(γω)^c(h) = ω(γ^{-1} r_c h) = ω(r_{c'} h_0 h) = (h_0^{-1} ω^{c'})(h). By H-equivariance of Φ_H,
M_c(γω) = r_c h_0^{-1} Φ_H(ω^{c'}) = γ r_{c'} Φ_H(ω^{c'}) = γ M_{c'}(ω). Taking the union over c gives M(γω) = γ M(ω).
Measurability is clear. ∎

## Corollary 2 (all Cayley graphs of Z^d, d ≥ 2)
For d ≥ 2, every Cayley graph Cay(Z^d, S) admits an FIID perfect matching. In particular the triangular lattice (S = {±e1, ±e2,
±(e1+e2)}) and every other non-bipartite Cayley graph of Z² do.

Proof. S spans R^d, so it contains linearly independent t_1, …, t_d. H = ⟨t_1,…,t_d⟩ ≅ Z^d with basis (t_i), and
Cay(H, {±t_i}) is isomorphic, H-equivariantly, to the usual Cayley graph of Z^d. Timár (2009; cited in Lyons–Nazarov, Section 1)
gives an FIID perfect matching of the usual Cayley graph of Z^d, d ≥ 2. Apply Proposition 1 with T = {±t_i}. ∎

## Corollary 3 (bipartite sub-Cayley graphs)
If S contains a symmetric T such that Cay(⟨T⟩, T) is bipartite and ⟨T⟩ is not of the form Z ⋉ Δ with Δ a finite normal subgroup
of odd order, then Cay(Γ,S) admits an FIID perfect matching. (Bowen–Kun–Sabok, Theorem 1.4, for infinite ⟨T⟩; for finite
⟨T⟩ the bipartite regular graph Cay(⟨T⟩,T) has a perfect matching (König–Hall), and the perfect matching P maximizing
Σ_{{x,y}∈P} ω_x ω_y is a.s. unique and is an equivariant function of the labels, hence an FIID one.) In particular Question 1.5
has a positive answer for every one-ended Cay(Γ,S) such that S contains a generating set T of Γ admitting a homomorphism
Γ → Z/2 with T ↦ 1.

## What this leaves open (to be checked)
Cayley graphs in which no subset T ⊆ S gives a good sub-Cayley graph, e.g. when every element of S has odd order: the (3,3,3)
von Dyck group ⟨a,b | a³ = b³ = (ab)³ = 1⟩ (virtually Z², one-ended, amenable) with S = {a^{±1}, b^{±1}}; its Cayley graph is
believed to be the kagome lattice (to be checked). Any proper T ⊆ S generates a finite group of order 3, and T = S gives a
non-bipartite graph, so Proposition 1 does not apply.

## Literature (to be checked)
The proposition is elementary and may well be known (it may appear in Timár's paper, in Bowen–Kun–Sabok, in Kun's later work or
in the Kechris–Marks survey). Our sheet, however, lists the triangular lattice as open, which is wrong in either case.
