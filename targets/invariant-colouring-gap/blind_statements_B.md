Curated by Paata Ivanisvili.

# Blind reconstruction B — statements-only brief (target `invariant-colouring-gap`, problem N194, two additions)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:** this brief and `targets/ROLES.md`; the paper `paper/invariant-colouring-gap/main.tex` in its present form (its Theorems 1.1–1.7 and 3.1 are verified and may be used); the literature, in particular
Abrishami–Esperet–Giocanti–Hamann–Knappe–Möller, arXiv:2411.01951, and Simon–Tomkowicz, arXiv:1805.10225 and arXiv:2211.05126. Keep third-party sources in /tmp.

**Forbidden:** `paper/invariant-colouring-gap/AUDIT_paper_*.md`, `paper/invariant-colouring-gap/code_audit*/`, `paper/invariant-colouring-gap/STATUS.md`; every other file in `targets/invariant-colouring-gap/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history.

**Write only** `targets/invariant-colouring-gap/blind_reconstruction_B.md` and code in `targets/invariant-colouring-gap/code_blind_B/`.

## Setting
Notation of the paper: Cay(Γ, S) has the edges g ~ gs, s ∈ S; Γ acts by left multiplication; χ(Γ, S) and χ_inv(Γ, S) are the chromatic number and the invariant chromatic number.

## Claims
**D1 (periodic colourings of Cayley graphs).** For every K ≥ 3 there are a finitely generated group Γ and a finite symmetric generating set S of Γ, 1 ∉ S, such that the graph G = Cay(Γ, S) has χ(G) = 3 and has a periodic proper colouring, but every periodic proper colouring of G uses at least K colours. Here a colouring is periodic if
the group of ALL automorphisms of the graph G that preserve it has finitely many orbits on the vertices (automorphisms of G need not be left multiplications). So Theorem 1.6 of the paper holds with Cayley graphs, which answers question (4) in Section 10 of the paper.

**D2 (paradoxical colouring rules).** Let S ∌ 1 be a finite symmetric generating set of a group Γ, let χ(Γ, S) ≤ k < χ_inv(Γ, S), and consider a measure preserving action of Γ on a probability space (X, μ) that is free almost everywhere. There is a map c: X → {1, …, k} with c(s·x) ≠ c(x) for almost all x ∈ X and all s ∈ S. But no such
map is measurable with respect to a finitely additive Γ-invariant probability measure that extends μ to a Γ-invariant algebra of subsets of X. Consequently the rule "neighbours in the Cayley graph have different colours, with k colours" is paradoxical in the sense of Simon and Tomkowicz, and this gives a positive answer to their question
whether a proper colouring rule for the Cayley graph of a finitely generated group can be paradoxical (arXiv:1805.10225, Question 1; arXiv:2211.05126, Question 3). Check their definitions exactly, including the version of the question with a prescribed list of colours at each point and the exact form of the extension of the measure, and say
which of their questions is answered and which is not.

**D3 (literature).** D1 and D2 are not in print; the qualitative part of D2 follows from Ferudun's preprint (cited in the paper as [Fer]) for one group with torsion.

## What to deliver
For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Priority: D1, D2, D3. In D1 look for a construction in which the automorphism group of the graph is under control; degenerate cases: K = 3, elements of order 2, extra automorphisms.
