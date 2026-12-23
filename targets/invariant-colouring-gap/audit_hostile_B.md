Curated by Paata Ivanisvili

# Hostile audit B: two insertions for `paper/invariant-colouring-gap/main.tex`

- Objects (from `paper/invariant-colouring-gap/AUDIT_paper_2.md`, md5 `04faedf5e5c36b278607c1c634569ea0`; paper `main.tex`, md5
  `50b8b45edff4f80c8b7db72b9d944b7f`, both unchanged at the end):
  (1) "Fix 10": Proposition `prop:periodicCayley` with proof, the sentence for the introduction, the new Question (4);
  (2) "Fix 1": Corollary `cor:paradoxical` with proof, the paragraph on the question of Simon and Tomkowicz.
- 21 December 2026, 15:37–16:10 PT. I used Theorems 1.1 and 3.1 and Lemma 2.1 of the paper as known. I did not open any blind reconstruction.
- Final texts: `code_audit_B/insertions.tex` (to be put into the paper), `code_audit_B/insertion1_F2.tex` (stronger version of (1), needs a check, see Section 3).

## 1. Verdicts

| Item | Verdict |
|---|---|
| Proposition `prop:periodicCayley`, statement | **VALID** |
| its proof | **VALID**; every step holds. Only wording was changed (Section 5) |
| sentence for the introduction | VALID |
| new Question (4), "Can one take `Gamma = F_2`?" | **NOT AN OPEN QUESTION.** Yes: for all `3 <= k <= K` every automorphism of `Cay(F_2,S_{k,K})` is a left multiplication. Replaced |
| Corollary `cor:paradoxical`, statement and proof | **VALID** (one convention made explicit: the action is free outside a null set) |
| "paradoxical" in the sense of Simon and Tomkowicz is what the corollary proves | YES, checked word by word (Section 4) |
| their question is answered by [Fer] and by Theorem 1.1 | YES |
| example "with 17 colours" | **FIX**: "at most 17 colours" (the preprint takes the minimal number) |
| "Their first instinct was that it cannot" | fair; now a literal quotation |

No fatal and no major error. If only one thing is read: Section 3.

## 2. Statement (1), step by step

Notation as in the text (`#` is the number of elements): `T = S_{3,K}`, `N = Sym(n)`, `M = N \ {y_1,y_2}`, `H = N x Z/3`, `Gamma = F_2 x H`.

| Attack | Result |
|---|---|
| `S` symmetric, `1` not in `S` | `(t,h_t)^{-1} = (t^{-1},h_{t^{-1}})` because `phi` is a homomorphism and `T = T^{-1}`; the second part is symmetric by definition and has third coordinate 1 or 2 |
| `S` generates | `(1,(1,1))` lies in `S`, so `(1,(u,0))` is generated for `u` in `M`; `#M = #N-2 > #N/2`, so `M` generates `N`; then `(t,1)` is generated for `t` in `T` |
| coincidences when `u` and `u^{-1}` are in `M` | `(1,(u,1))` and `(1,(u,1))^{-1} = (1,(u^{-1},2))` have third coordinates 1 and 2, so there are none; `#S = #T+2#M` |
| triangles on an edge of the first kind, `s = (t,h_t)` | third vertex `xy`. `y` of the second kind: `y^{-1}s` has first coordinate `t`, not 1, and third coordinate not 0, so it is not in `S`. Only `y` of the first kind remain: at most `#T` |
| triangles on an edge of the second kind, `s = (1,(u,1))` | `y` of the first kind: `y^{-1}s` has first coordinate not 1 and third coordinate 1, not in `S`. `y = (1,(v,1))`: third coordinate 0, not in `S`. `y = (1,(v,1))^{-1}`: `y^{-1}s = (1,(vu,2))` is in `S` iff `(vu)^{-1}` is in `M`. The exceptions are `v` in `{y_1,y_2}` and `v` in `{(uy_1)^{-1},(uy_2)^{-1}}`: exact count between `#N-4` and `#N-2` |
| automorphisms permute the fibres | the two kinds of edges are separated by `#N-4 > #T`; the fibres are the components of the second kind, because the elements `(u,1)`, `u` in `M`, generate `H` |
| existence and uniqueness of `t'` | `t' = bar-theta(g)^{-1} bar-theta(gt)` is in `T` because edges of the first kind go to edges of the first kind. Two candidates differ by a right multiplication `h -> h(z,0)` in `A`. This forces `(z,0)^{-1} S_H (z,0) = S_H`; `S_H` meets `N x {1}` exactly in `M x {1}`, so conjugation with `z` preserves `M` and its complement `{y_1,y_2}`, fixes both (orders 2 and `n >= 5`), so `z` is central, `z = 1`, and `phi` injective on `T` gives `t' = t''` |
| induction | `(bar-theta(g),alpha_g)` and `t` determine `(bar-theta(gt),alpha_{gt})`; `T` generates `F_2`. So `#R <= #A` |
| existence of `phi` with `n >= 5`, `#N > #T+4` | a finite quotient `Q` that is injective on `T` embeds into `Sym(n)` for every `n >= #Q` |
| finite index | `gamma = p(x_i)` gives `gamma` in `P x_i R`; each right coset `P x_i rho` meets `Gamma` in the empty set or in one right coset of `Gamma ∩ P`; so the index is at most `q#R` |
| `chi(G) = 3` exactly | upper bound by `f_1(g)+i`; lower bound because the graph of `phi` is a copy of `F_2` in `Gamma` that maps `T` into `S`, so `G` contains `Cay(F_2,S_{3,K})` with chromatic number 3 |
| random translate | left multiplications by `Gamma ∩ P` preserve `c`; `c(xi g)` with `xi` uniform on the finite set `(Gamma ∩ P)\Gamma` is invariant, proper, with at most `r` colours |
| `K = 3` | no exception (`S_{3,3}` has 60 elements) |
| definition of "periodic" in [AEG] | same as in the paper (finitely many orbits of the group of all colour preserving automorphisms) |

Finite models (`check_periodic_cayley.py`: `F_2` replaced by S_4, S_4 x C_2, A_5, C_21, `N = S_5`): all counts as claimed (116 or 117 triangles against at most
`|T|`), fibres permuted by all generators of `Aut(G)`, `|A| = 720`, stabilizer of a vertex in `Aut(G)` trivial, only `z = 1` admissible.

## 3. The new Question (4) is not open; a stronger proposition

**Claim.** Let `3 <= k <= K`. Every automorphism of `G = Cay(F_2,S_{k,K})` is a left multiplication. Hence `K` is the least number of colours of a periodic
proper colouring of `G`, while `chi(G) = k`.

So the generating sets of Theorem 3.1 themselves prove Theorem 1.6 with Cayley graphs of `F_2`, for all pairs `(k,K)`; no new group is needed. Full proof in
`code_audit_B/insertion1_F2.tex` (it replaces blocks 1a and 1b; compiled). Outline:

1. A cycle of length 3 in `G` has only `b`-edges; a cycle of length 4 has only `b`-edges or lies in one "block"
   `{x beta_delta^i, x beta_delta^i a^delta : i in Z}`. Reason: the places `0, delta^2, delta^2+delta` differ pairwise by at least 2 (normal form in `<a> * <b>`).
2. So automorphisms preserve `a`-edges (in no 3- or 4-cycle), `b`-edges (in a 3-cycle), `s`-edges, and the blocks. They act on every coset of `<a>` and of `<b>` as
   isometries of `Z`.
3. In a block two vertices are in one coset of `<a>` iff they are `x beta^i` and `x beta^i a^delta`. For `delta = 2` this leaves two possibilities. If the direction of `a`
   were reversed, two points `g`, `g b^K` of one coset of `<b>` would go to two different cosets of `<b>`. So the directions of `a` and of `b` are preserved, and
   `theta(ga) = theta(g)a`, `theta(gb) = theta(g)b`.

Checks: `check_free_group_rigidity.py` lists all 3- and 4-cycles exactly in `F_2` for (k,K) = (3,3), (3,4), (4,4), (3,5), (5,5), (3,6), (6,6) with `m = K^3`.
`ball_rigidity.cpp` gives independent certificates in the infinite graph for `m = 3`: colour refinement in a ball around 1 separates all neighbours of 1, which
implies `Aut = F_2` (radius 6 with the true places: K = 3, places 4, 6, 1 267 229 vertices; K = 4, places 4, 6, 9, 12, 20 317 181 vertices; smaller tests with
other places; without the elements `s_{delta,j}` the refinement does not separate `a` from `a^{-1}`, as it must be). Results in `RESULTS.txt`.

**Status:** this is a new statement by the auditor. By the rules it needs a hostile check by somebody else and a blind reconstruction before it is used. I recommend it: if it is confirmed, use
`insertion1_F2.tex` for blocks 1a and 1b. One can then even drop the auxiliary graph in the present proof of Theorem 1.6 and state that theorem for
`G = Cay(F_2,S_{k,K})` and all `3 <= k <= K`. Until then `insertions.tex` contains the audited proposition and a Question (4) that does not ask about `F_2`.
Credit for the notion (automorphism group equal to the group of translations, "graphical regular representation"): Watkins 1976 for free products; Leemann and de la Salle, Ann.
H. Lebesgue 5 (2022), 73–92, for all groups that have one. Their theorem does not control the chromatic number.

**The replacement for Question (4)** asks for a function `phi(chi)` for *residually finite amenable* groups, where `chi_inv = chi`. I found no quick answer to it (for `Z^d` one has `(d+1) chi` colours: use `d+1` shifts of a large box, every point is far from the walls for one of them), but I have not searched the literature on it.
Without "amenable" the answer is no by the claim above. Without "residually finite" it is no at least for colourings that are preserved by a subgroup of finite index in `Gamma`:

**Remark R (for the authors; short, not in the literature as far as I know).** Let `Delta` be an infinite simple group generated by a finite set `U` with 1 in `U`, `z` in `Delta` of infinite
order, `n >= 4` even, `Gamma = Delta x Z/n`, `S = {(z,i)^{±1} : i != 0} ∪ {(u,1)^{±1} : u in U}`. Then `S` generates `Gamma`, `chi(Gamma,S) <= 4` (colour `(d,i)` by the parity of the position
of `d` in `d<z>` and by the parity of `i`), and `(d,i) -> i` is a proper colouring that is constant on the cosets of `Delta`. Every subgroup of finite index contains `Delta x 0`, so a proper colouring preserved by such a
subgroup depends only on `i`, and `(1,i)`, `(z,j)` are adjacent for `i != j`: it needs `n` colours. With the auxiliary graph of Section 6 (it works for every finite generating set without involutions) one gets
graphs with `chi <= 4` for which every periodic proper colouring uses at least `n` colours. So Problem 4.9 of [AEG] also has a short negative answer from groups with few finite quotients; amenable examples `Delta` exist (Juschenko
and Monod). The claim of the paper stays right, and its examples are stronger (`chi = 3`; the group is free, hence residually finite). The authors may want to say in one sentence that the difficulty is residual finiteness.

## 4. Statement (2)

**Definitions compared** with the sources (arXiv:2211.05126v1 = ST2, Section 2; arXiv:1805.10225v1 = ST1, Section 2; both have only one version; no published version found).

| ST2 | Corollary |
|---|---|
| probability space `(X,F,m)`; relation with finitely many descendants `x_1,...,x_k`, irreflexive for almost all `x` | `(X,mu)`, descendants `s·x`, `s` in `S`; irreflexive because `1` is not in `S` and the action is free almost everywhere |
| colouring rule `F: X x A^k -> 2^A` with measurable graph; the descendants are measure preserving maps | `F(x,b) = [k] \ {b_1,...}`; it does not depend on `x` ("stationary") |
| `c` satisfies the rule if `c(x) ∈ F(x,c(x_1),...)` almost everywhere with respect to `m` | `c(s·x) != c(x)` for almost all `x` and all `s` |
| non-contradictory: satisfied by some colouring | first assertion |
| paradoxical: non-contradictory, and "for every finitely additive extension mu of m for which the descendants are still measure preserving there is no colouring c of the space satisfying the colouring rule almost everywhere such that c is a mu measurable function" | second assertion. For symmetric generating `S` the condition on the descendants says that the domain and the measure are `Gamma`-invariant. The corollary allows every invariant algebra as domain, so nothing is lost |
| Question 3 (ST2): "Is there such an X and G such that the stationary rule P with finitely many colours is paradoxical?" (adjacency through the Cayley graph of finitely many generators); Question 1 (ST1) is the same question, the Cayley graph is mentioned in its introduction | yes: every action of `F_2` that is free almost everywhere, `S_{3,K}`, `K >= 4`, 3 to `K-1` colours; or the group of [Fer], 7 generators, 3 colours |

**First instinct.** ST2, Section 6: "Our first instinct is to believe that such a colouring rule P cannot be paradoxical, because the rule P is not complex enough." The sentence is fair; I quote the words now.

**17 colours.** Example 5 has 17 Borel sets; Example 6, to which Proposition 5 refers, assumes "that the number of sets/colours of that example is minimal". So the example has at most 17 colours. (In talk announcements of 2025 the
first author says "17 colours".) The adjacency depends on Borel sets ("non-stationary"), as the paragraph says. I read the proof of Proposition 5 and found it correct: off `Q` every point of the first copy points an arrow to one of two neighbours,
at most one arrow from outside `Q` reaches a given point, so `1 - 1/512 <= 1 + 4/128 - 1/16`, a contradiction.

**Proof of the corollary.**
- *Existence.* `s·(g^{-1}·x_0) = (gs^{-1})^{-1}·x_0`, and `g ~ gs^{-1}`. Points with non-trivial stabilizer form an invariant set inside a null set; the exceptional set is contained in it. Uses the axiom of choice, as in the sources. No measurability is claimed.
- *Finitely additive part.* `{x : c(g^{-1}·x) = p(g), g in E}` is a finite intersection of sets `g·c^{-1}(i)`, so it is in the invariant algebra; `nu_E` is a probability measure and the family is consistent by finite additivity. On a finite alphabet cylinder sets are compact and
  open, so countable additivity is automatic and Kolmogorov's theorem applies.
- *Invariance.* `nu(f(gamma^{-1}g) = p(g), g in E) = m(gamma^{-1}·{...}) = nu_E(p)`.
- *Proper.* `{x : c(g^{-1}·x) = c(s^{-1}g^{-1}·x)} = g·{y : c(y) = c(s^{-1}·y)}` is in the domain of `m` and inside a `mu`-null set `N_0` with `m(N_0) = mu(N_0) = 0`; monotonicity gives measure 0. `Gamma` and `S` are countable and `nu` is countably additive, so `nu`-almost every `f` is proper.
- Freeness is not used in this part. The first part needs it only outside a null set; now said in the statement.

**The converse** claimed in passing in `AUDIT_paper_2.md` is also true (not used, not in the inserted text): for actions on standard probability spaces that are free almost everywhere and `k >= chi_inv` the rule is not paradoxical. For finite `Gamma` this is clear. For infinite `Gamma` the space has no atoms; by
transfinite recursion choose, for every compact `B` in `X x [k]^Gamma` of positive measure for `mu x nu`, a point `x` in a new orbit and a proper `f` with `(x,f)` in `B`, and put `c(g^{-1}·x) = f(g)`. The graph of `x -> (x,(c(g^{-1}·x))_g)` has full outer measure and carries `mu x nu`; this is even a countably additive invariant extension.

**Place of the paragraph.** After the first sentence of Section 1.4 it would separate "is due to Ferudun" from "We checked the proof in [Fer]" and from "The mechanism of that proof". I put it at the end of Section 1.4, and the corollary at the end of Section 9 (still Corollary 9.3), because the text after Proposition 9.2 continues that proposition.

**Novelty.** (1) NEW AS FAR AS WE CAN TELL: Problem 4.9 of [AEG] is open in version 3 and in the later papers found (arXiv:2604.22705 treats other problems). (2) The corollary is an easy consequence of the definitions; NEW AS FAR AS WE CAN TELL as an answer to the question. Searches: arXiv (papers of both authors; "paradoxical" with "colouring"; invariant
random colourings; graphical regular representations), Crossref, general web search, announcements of talks (Cambridge 2023, Warsaw 2024, Princeton and Toronto 2025), which present only the example with an adjacency that depends on the place.

## 5. Changes that I made to the two texts

Text (1), blocks 1a–1c of `insertions.tex`:
1. reason for the existence of `phi` for all large `n` (a finite quotient embeds into `Sym(n)`);
2. `S` written with `(1,(u,1))^{±1}`, `u` in `M` (before, `u` meant an element of `M x {1}` and later an element of `M`); reasons for "symmetric" added;
3. edges of the first and second kind are defined before they are used;
4. "They are mapped to the edges between ..." added before the formula with `t'`;
5. uniqueness of `t'`: the element `(z,0)`, `S_H ∩ (N x {1}) = M x {1}`, and the use of the injectivity of `phi` are written out;
6. finite index: "Each of them meets `Gamma` in the empty set or in a coset of `Gamma ∩ P`" added;
7. Question (4) replaced (Section 3).

Text (2), blocks 2a–2c:
1. the paragraph defines "paradoxical" first and then states the question; "at most 17 colours"; literal quotation for the first instinct; "each of [Fer] and Theorem 1.1"; moved to the end of Section 1.4;
2. a sentence before the corollary says what it means in the terminology of ST2;
3. "free outside a null set"; `k` is an integer; the meaning of "measurable with respect to `m`", the reason why the sets lie in the domain of `m`, and consistency are written out;
4. the closing sentence uses `S_{3,K}`, `K >= 4`, because `k` had two meanings, and names the example of [Fer]; corollary moved to the end of Section 9;
5. bibliography entries unchanged (compared with the arXiv records).

Compiled in a copy under `/tmp` with `apply_insertions.py`: no warnings, no undefined references, no overfull or underfull boxes, 17 pages; the same with `insertion1_F2.tex`.

## 6. Files in `code_audit_B/`

- `insertions.tex`: final text of both insertions. `insertion1_F2.tex`: stronger version of blocks 1a, 1b (Section 3). `apply_insertions.py`: puts the blocks into a copy of the paper.
- `check_periodic_cayley.py`, `check_free_group_rigidity.py`, `ball_rigidity.cpp`, `RESULTS.txt`: numerics (evidence only; no proof uses them).
