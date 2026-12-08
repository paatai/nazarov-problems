# Hostile audit C — constructor C (third pass), saw-maximal-paths (N210)

Auditor: hostile auditor, third pass. Started 2026-12-08 23:20 UTC. Written incrementally.

## 0. Version audited
- `targets/saw-maximal-paths/constructor_C.md`, md5 `5c242fc8cce25ac9c67fca19231cef20`; identical to the blob at commit
  `9806b268` (checked with `git show 9806b268:… | md5sum`). Working tree clean for the target folder.
- Definitions taken from `paper/saw-maximal-paths/main.tex` §9 (N_n^I, I(Γ), L^I, (Conf), (Fin), (Fat), (NM)) and from
  `AUDIT.md`. In (Fat)/(NM), Γ ⊂ ℤ²∖{0} is ∗-connected with I(Γ) finite and 2√(n+1) ≤ |Γ| ≤ ηn; sites of I(Γ) are open
  independently with probability q ∈ [0.99, 1); N_n^I counts open n-step SAWs from 0 inside I.
- Scratch code and outputs: `code_hostile_C/`.

## 1. Main finding (found first, recorded first): the staircase region has a UNIQUE Hamiltonian path
**Claim in the file** (§5.3 "Interpretation"; Remark 4.3(b); §8 "Evidence"): "We expect it not to be a unique longest
path: V_{J,J} should have exponentially many Hamiltonian paths from the same start"; "staircases are rare, not absent";
"the staircase defeats pointwise arguments but not averaged ones".

**This is false.** Exhaustive count (`code_hostile_C/hamcount.c`, exact DFS with only necessary-condition pruning;
validated on Table 1 of the paper: 5×5 corner 824, 5×5 centre 456, 6×6 corner 22 144, 6×6 (2,2) 12 088, and 4×4 corner 52):

| region | sites | Hamiltonian paths from σ_0(0) = 0 |
|---|---|---|
| V_{1,1}, V_{1,3}, V_{3,1}, V_{2,2} | 12, 24, 28, 30 | 1, 1, 1, 1 |
| V_{2,4}, V_{4,2}, V_{3,3}, V_{4,4} | 50, 54, 56, 90 | 1, 1, 1, 1 |
| V_{5,5}, V_{6,6}, V_{8,8} | 132, 182, 306 | 1, 1, 1 |

(`code_hostile_C/hamcount_out.txt`.) The constructor's own construction was re-derived independently
(`code_hostile_C/staircase_regions.py`): |V_{J,M}| = (2J+1)(2M+2), exactly 2(2J+1) non-staircase sites, Γ := outer
∗-boundary is ∗-connected with |Γ| = 12J+10 for J = M, I(Γ) = V_{J,M} (no enclosed holes). All as claimed.

**Proof of uniqueness (any J, M ≥ 1; my own; it is a forcing argument).** Use coordinates d = x−y, s = x+y (s ≡ d mod 2);
the four neighbours of (d,s) are (d±1, s±1). V_{J,M} = {(d,s): 0 ≤ d ≤ 4J+1; s ∈ [0,2M] if d ≡ 0 (mod 4), s ∈ [2,2M+2] if
d ≡ 2 (mod 4), s ∈ [1,2M+1] if d odd}. Then (0,0) and (4J+1,2M+1) are the only sites of degree 1, so they are the
endpoints of every Hamiltonian path; the sites (0,s), 2 ≤ s ≤ 2M, the bottom sites (d,0), d ≡ 0 (4), d ≥ 4, and the top
sites (d,2M+2), d ≡ 2 (4), have degree 2, so both their edges are forced. Column d = 0 then saturates every (1,s) with
s ≤ 2M−1; (1,2M+1) gets its second edge from the forced top site (2,2M+2); hence every (2,s) with s ≤ 2M−2 must use its
two edges to column 3, and (2,2M) too (its other neighbour (1,2M+1) is saturated); this saturates column 3 except (3,1),
which takes the forced bottom site (4,0). Column 4 is now in the position of column 0 (its sites (4,s), s ≥ 2, can only
use column 5, and (4,0) is joined to (3,1) and (5,1)), so the argument repeats with period 4 in d; in the last column
(4J+1,s) is saturated for s ≤ 2M−1 and (4J+1,2M+1) is the endpoint. Induction over d gives a unique edge set, which is
E(π_{J,M}). ∎ (Consistent with the exhaustive counts; the DFS needed ≤ 3 ms even for 306 sites, i.e. the search
is forced at every step.)

**Consequences.**
1. Take Γ = outer ∗-boundary of V_{J,J}, n := |V_{J,J}| − 1 ≍ 4J² (so |Γ| = 12J+10 = O(√n): Γ satisfies (Fat)'s size and
   ∗-connectivity conditions for large J). On the event "all sites of V open" (probability q^{n+1}) we have L = n and
   N_n^{I(Γ)} = 1, and S = {E(π_{J,J})} with Flex ≡ 0. So the all-open configuration of a **fat** region is maximally rigid
   with **zero holes**: rigidity is forced by the shape of Γ, not by holes. The paper's remark that rigid regions
   ("regions of width two") are excluded by |Γ| ≤ ηn does not cover this.
2. Hence (Fat) and (NM), as conjectures, can hold only with δ ≤ (1+1/n)·ln(1/q) (since P(1 ≤ N_n ≤ 2^{δn}) ≥ q^{n+1}).
   This extends paper Remark `rem:fin` (which shows δ_F ≤ ln(1/q) for (Fin) with a line) to fat regions. It does not
   refute (Fat) or (NM) for fixed q (δ may depend on q), but it rules out any δ uniform in q ∈ [0.99,1).
3. AvgFlex(K,c,δ₀) (§4.3) can hold only with δ₀ ≤ (1+1/n)·ln(1/q) ≤ 0.0102 at q = 0.99: V_{J,J} is tight (|I| = n+1,
   |Γ| = O(√n)) and on the all-open event the average of Flex over S is 0.
4. Remark 4.3(c) (deterministic substitute: "for every tight configuration, at least half of the elements of S have
   Flex ≥ 2cn") is **false**: the all-open V_{J,J} is a tight configuration with |S| = 1.
5. Remark 4.3(b)'s heuristic "rigidity forced throughout a region of n sites should cost e^{−δ₀n}, because it requires
   holes arranged at positive density in specific patterns" is **false as stated**: here it costs only the all-open
   probability q^{n+1}, and needs no holes. (The cost is still exponential, which is why AvgFlex is not refuted.)
6. The sentences "staircases are rare, not absent", "the staircase defeats pointwise arguments but not averaged ones",
   and "For the staircase region V_{J,J} we have not counted" (§5.3, §8) must be replaced: in V_{J,J} the staircase is the
   only Hamiltonian path, so it defeats averaged arguments over S as well, for that configuration. The annealing
   numerics (square boxes) remain correct as numerics but say nothing about other region shapes.

**Do holes unfreeze it? [numerical, small sizes only]** (`code_hostile_C/longest.c`, exact branch and bound, validated on
the paper's 5×5 example (L = 22; N_22, N_21, N_20 = 1, 14, 140) and the 8×2 ladder (8, 29, 70); `holes_experiment.py`,
output `holes_out.txt`.) All-open V_{3,3}: L = 55, N_L = 1, N_{L−1} = 83, N_{L−2} = 27 797. With one random hole in V_{3,3},
N_L ∈ {24, 25, 83, 2574}; with 2–4 holes, N_L ranges over 4–5188 (16 samples). So a few holes already create freedom, which
is consistent with AvgFlex holding with some δ₀ ≤ ln(1/q). Sizes ≤ 56 sites say nothing about exponential rates.

## 2. Verdicts on the [proved] claims

**Lemma 2.1 (block hypercube lemma) — VALID.** Checked line by line. The induction on |E| is over the statement "for all
nonempty S ⊂ 2^E and all k"; in case (a) at most one of the k pairwise disjoint differences contains e, so at least k−1
neighbours stay in the same class, and x ↦ x∖{e} preserves differences inside a class; case (b) keeps k. The base case is
vacuous for k ≥ 1. Brute force (`setsystem_tests.py`, `setsystem_out.txt`): all 65 535 nonempty families in 2^{[4]} and
12 000 random families over 5–7 points: no violation; equality |S| = 2^k occurs (241 families in 2^{[4]}), so the lemma is
sharp. Disjointness cannot be weakened to linear independence over GF(2): S = {0, a, b} with a = 0011, b = 0101 has 3 < 4
elements, although every element has two independent differences.
*Novelty: KNOWN IN SUBSTANCE.* The Hamming-distance-one case ("an induced subgraph of the n-cube with minimum degree k has
≥ 2^k vertices") is the classical corollary of the edge-isoperimetric inequality of the cube (L. H. Harper, J. SIAM 12
(1964) 131–135; J. H. Lindsey, Amer. Math. Monthly 71 (1964) 508–516; A. J. Bernstein, SIAM J. Appl. Math. 15 (1967)
1485–1489; S. Hart, Discrete Math. 14 (1976) 157–163). The coordinate-splitting induction proof is the standard one (e.g.
the proof in the answers to MathOverflow question 77315). The disjoint-difference version follows by the same proof; we
did not find it stated verbatim (two web searches, A2), so it should be presented as a routine extension of a classical
fact, with these citations.

**Lemma 2.2 (averaged block lemma) — VALID.** Chain rule; H(X_i | X_{−i} = z) = log₂|S_i(z)| because X is uniform on the
fibre and X_i determines X there; the event {|S_i(X_{−i})| ≥ 2} is exactly {∃ y ≠ X, yΔX ⊂ E_i}. Tested on 4000 random
(S, partition) pairs: no violation. *Novelty: KNOWN IN SUBSTANCE*: this is the entropy (Han's inequality) proof of the
edge-isoperimetric inequality, e.g. Boucheron–Lugosi–Massart, *Concentration Inequalities* (2013), Thm 4.2 and §4.3–4.4,
applied to the product space ∏_i 2^{E_i}. Cite it.

**Lemma 3.2 (prefix preservation) — VALID.** Each step checked: sites ∉ B keep their π-edges (D ⊂ E_B); V(π') ⊂ V(π) by (i)
and L ≥ 1, equality by cardinality (π' ∈ 𝓛 has L steps); endpoints by (ii) and degree 1; agreement for t ≤ σ_B and
t ≥ τ_B by induction from both ends; every E_B-edge of π or π' is traversed inside [σ_B, τ_B] (outside that interval both
paths are at the same sites ∉ B); the outer edge sets coincide and are disjoint from the middle ones (self-avoidance), so
both symmetric differences equal the middle one, and τ_B < n puts it inside the n-prefix. Note the middle segment may
leave B; the proof handles this. Brute force (`prefix_tests.py`, `prefix_out.txt`): 599 (region, n) cases with 0–2 holes,
1346 moves found and checked (vertex set, endpoint, agreement outside (σ_B, τ_B), prefix difference): no failure.
*Fix F1 (wording, Remark 3.3):* "a re-linkage is automatically a move" needs B ∌ π_0, π_L (condition (ii)); without it a
Hamiltonian path of V(π) need not start at 0. Say "for B satisfying (i)–(ii)".
*Novelty: NEW AS FAR AS WE CAN TELL as stated, but elementary.*

**Proposition 3.4 — VALID.** Direct from Lemma 3.2, Lemma 2.1 (ground set E(I), finite) and (1.1). (When the B_i are pairwise
disjoint, the E_{B_i} are disjoint, as claimed.) **Proposition 3.5 — VALID.** The blocks E_W ∩ E(I), W ∈ 𝒯_K, plus the
inter-tile block partition E(I); a tile counted in Flex(x) gives y ∈ S with ∅ ≠ yΔx ⊂ E_W, so Flex ≤ F; Lemma 2.2. Tested
(K = 2, 3, random translates): log₂|S| ≥ mean Flex and N_n ≥ |S| in all 599 cases (`prefix_out.txt`).
*Usefulness of the entropy step:* correct and genuinely more flexible than paper Lemma `lem:moves` (no disjoint supports
on one path, no composition of moves, rigid elements allowed). But two limitations must be stated: (a) it bounds |S|
(n-prefixes of *longest* paths), not N_n, so it is wasteful whenever N_n ≫ |S| (e.g. all-open V_{3,3}: |S_{L−2}| = 1 while
N_{L−2} = 27 797); (b) F counts a block once even if the fibre is large, so log₂|S| ≥ mean F loses the multiplicity
(the stronger H(X) ≥ Σ_i E log₂|S_i(X_{−i})| is available from the same proof). *Novelty: the application is NEW AS FAR AS
WE CAN TELL; the inequality itself is KNOWN IN SUBSTANCE (above).*

**Lemma 4.1 — VALID.** Each v ∈ U∖D_{K₀}(A) has a site of Z = (I∖U) ∪ Γ ∪ {0} in Q_v (a site outside I in Q_v yields a site of
Γ on a path inside Q_v, because the first exit from I = I(Γ) is adjacent to I); each z lies in ≤ (2K₀+1)² boxes Q_v;
|I∖U| = |I| − n. The tile claim: the tile of v ∈ D_{K₀}(A) lies in v + {−K₀+1,…,K₀−1}² ⊂ A. Tested (K₀ = 1, 2) in
`prefix_tests.py` (no failure; the bound is weak at these sizes). The consequence "≥ (n/2 − (2K+1)²)/K² admissible
tiles" under (2K+1)²(a+η) ≤ 1/2 is correct. *Novelty: routine.*

**Theorem 5.3 (degree rigidity of staircases) — VALID.** Checked line by line: every edge of E_B is the right or down edge
of its endpoint with larger h = y−x; the induction in decreasing h is well founded (the claim at v uses only v−e₁, v+e₂,
whose h is larger by one); both parity cases are correct; the final step (π and π' have degree 2 at staircase sites and
agree outside E_B) is correct. Equivalent formulation: a re-linkage gives a nonempty union of alternating cycles in E_B;
orient π-edges from even to odd level and non-π edges from odd to even; on staircase sites h decreases by one along every
oriented edge, so there is no such cycle. Independent checks: the constructor's `staircase.py` (4018 boxes, J = M = 10) and
`staircase_check.py` (191 boxes, J = M = 5) reproduce exactly; and the uniqueness of the Hamiltonian path of V_{J,M}
(§1 above) is a stronger, exhaustive confirmation that π_{J,M} has no re-linkage in any window at all, bulk or not.
*Novelty: KNOWN IN SUBSTANCE.* Under the standard bijection between fully packed loop configurations and six-vertex (ice)
configurations (occupied edges oriented even → odd, empty edges odd → even), a block of staircase sites is a *frozen*
ice configuration (all horizontal arrows point in +e₁, all vertical arrows in −e₂), re-linkages correspond to reversals of
directed cycles, and a frozen configuration has none (the height/potential h is monotone along arrows). Its use as an
obstruction for the counting method is new as far as we can tell, but it should be presented with this remark.

**Corollary 5.4 — VALID WITH FIXES.** LocFlex is refuted as claimed (k = 0 while |D_{K₀}(A)| grows quadratically).
*Fix F2:* the sentence "π_{J,J} is a longest path with O(√n) local moves … Examples are the hypothesis of Proposition 3.4"
is proved only for re-linkable windows with *disjoint site sets*, while Proposition 3.4 allows moves in overlapping
admissible sets with disjoint *differences*. Two correct replacements: (a) each move's difference contains an alternating
cycle, which must pass through a non-staircase site v ∉ {π_0, π_L} and use one of the two π-edges at v, so k ≤ 2·4J; or,
much more simply, (b) by §1, in the all-open V_{J,M} we have 𝓛 = {π_{J,M}}, so there is no move at all, and "at most
4J+2 re-linkable windows" can be replaced by "none".

**Lemma 5.1 (boustrophedon) — VALID.** Degree bookkeeping and the traversal order checked by hand; `lemma51_check.py`
(`lemma51_out.txt`) applies the exact edge exchange (mirror image for odd r) for m = 5,…,15: every window with r ≤ m−3 and
1 ≤ x ≤ m−4 gives a Hamiltonian path with the old endpoints and difference in E_B, and the disjoint family has exactly
⌊(m−2)/3⌋·⌊m/3⌋ members. (In the 13×12 rerun of `local_moves.py`, 108 = 110 − 2 of the 3×3 windows are re-linkable: all
except the two that contain an endpoint; so the lemma is not sharp, which is harmless.) *Novelty: elementary; the move is a composition of two 2-moves.*

**Lemma 5.2 (2-opt and split–merge) — VALID.** (a) is the classical 2-opt move (Croes 1958); (b) is the standard
split-into-path-and-cycle / merge pair used in Monte Carlo for Hamiltonian paths on lattices (compact polymers).
*Novelty: KNOWN.*

**(6.1), defect kinds 1–2, and the kind-3 union bound — VALID.** Kind 1: for w ∉ I within ℓ^∞-distance K₀ of v ∈ U, the
last site outside I on a monotone path from w to v is in Γ and within distance K₀ of w, so the count (2K₀+1)²|Γ| is right.
Kind 2: L − n + 1 sites. Kind 3: (e(Δ−1))^{n−1} ≤ 8.2^n lattice animals through 0 (Δ = 4), C(N,k) ≤ (eN/k)^k, and the
threshold p < 8.2^{−4u}/(4eu²) (≈ 10^{−95.2} for K₀ = 2) are correct; tagged correctly as useless at q = 0.99.

## 3. The conditional Theorem 4.2 and the formulation of AvgFlex
**Theorem 4.2 — VALID as an implication, WITH FIXES.** Given AvgFlex, Proposition 3.5 gives N ≥ 2^{cn} > 2^{δn} on the good
event, δ = min(c/2, δ₀), so P(N_n^{I(Γ)} ≤ 2^{δn}, L ≥ n) ≤ e^{−δ₀n} ≤ e^{−δn}; since {N_n ≥ 1} = {L ≥ n}, this is the (Fat)
bound and (NM) (any ε) for the tight Γ. Lattice squares (Remark (d)): Γ = outer ∗-boundary, |Γ| = 4s+4, I(Γ) = the square;
correct. Remark (e) correct (5×5: |Γ| = 24 > n = 22).
Fixes (all wording/precision, but required):
- *F3 (parameters and quantifiers).* AvgFlex depends on a and η, which are not in its name; write AvgFlex(K, a, η, c, δ₀)
  and "there is n₀ such that for all n ≥ n₀ and all Γ ⊂ ℤ²∖{0} with |Γ| ≤ ηn and |I(Γ)| ≤ (1+a)n". State that the
  condition (2K+1)²(a+η) ≤ 1/2 is not used in the proof of Theorem 4.2 (only in Lemma 4.1, i.e. for the plausibility of
  AvgFlex), and that ∗-connectivity is not needed.
- *F4 (necessary restriction on δ₀).* By §1, AvgFlex can hold only with δ₀ ≤ (1+1/n)·ln(1/q) (≤ 0.0102 at q = 0.99; → 0 as
  q → 1); similarly (Fat)/(NM) can hold only with δ ≤ ln(1/q) + o(1). Add this to §4.3 and §8.
- *F5 (status of AvgFlex).* AvgFlex is not "smaller" than the target: it implies |S| ≥ 2^{cn}, which is strictly stronger
  than N_n^{I(Γ)} ≥ 2^{δn} (|S| counts n-prefixes of longest paths only), and the theorem is a two-line consequence of it.
  Call it "a sufficient condition that isolates local flexibility", not "the smallest missing lemma"; the file's own
  "Honest assessment" (§8) already says it is not obviously easier.
- *F6 (Remarks 4.3(b), (c); §5.3 Interpretation; §8).* Replace by the facts of §1: the staircase region V_{J,J} is tight
  and fat and has a unique Hamiltonian path; the deterministic substitute (c) is false; rigidity can be forced by Γ alone at
  cost q^{n+1}; what AvgFlex must exclude is not only "holes arranged at positive density" but also boundary-forced
  freezing (the analogue of frozen regions in six-vertex / dimer models), up to probability e^{−δ₀n} with δ₀ ≤ ln(1/q).

## 4. Numerical claims (rerun of `code_C/`, at nice 10, ≤ 2 cores)
Reproduced exactly (outputs in /tmp, not saved again; numbers identical to `code_C/*.txt`):
- `window_relink.py 2 3` and `4`: 15/65/400/368, 434/868/34 896/21 280, 28 005/12 363/3 145 432/594 044, i.e. unique-linkage
  fractions 0.920, 0.610, 0.189 (file: 92/61/19%). Correct as an unweighted count; the file correctly says the counts are
  not weighted by occurrence in longest paths. The non-crossing condition on the outside pairing is necessary (planarity),
  so every counted violation is at least combinatorially consistent; realizability inside a longest path was verified
  only for the explicit K = 3 example (`k3_example.py`: 3 linkages, 1 compatible — reproduced).
- `local_moves.py`: all six rows identical (boustrophedon 16, zigzag 22, spiral 32, backbite 16/15/16).
- `staircase.py 10 10 8`: 4018 boxes, 0 re-linkable; `staircase_check.py`: {1: 191}.
- `frozen_search.py 14 14 3000 1` (4 min 12 s): "min greedy disjoint flexible family 5 (flexible windows 41)", identical to
  `frozen_14_s1.txt` (seeded, reproducible).
- `frozen_search.py 14 14 3000 2` (4 min 15 s CPU): "min greedy disjoint flexible family 5 (flexible windows 26)", identical
  to `frozen_14_s2.txt`.
- `frozen_search.py 18 18 3000 3`: stopped at the 600 s cap of this audit (8 min 49 s CPU) before finishing, so
  `frozen_18_s3.txt` (12, 88) and `frozen_18_s4.txt` were not reproduced. They use the same code path as the two 14×14
  runs, which match exactly.
Tags are correct ([failed] for (W_K), [numerical] for fractions and families). Interpretive caveat: the annealing works in
square boxes with backbite moves, which cannot detect boundary-forced freezing (§1); it is evidence about typical
Hamiltonian paths of squares only.

## 5. Other points checked (no issue)
- §1: a SAW from a fixed start is determined by its edge set (L ≥ 1); (1.1) N_n^I ≥ |S|. Correct.
- §0 openness and §6–§7 [failed]/sketch items are tagged honestly; Itai–Papadimitriou–Szwarcfiter (SIAM J. Comput. 11
  (1982) 676–686) is the right reference for Hamiltonian paths in rectangular grid graphs and for NP-completeness in grid
  graphs. §7's "no U-turn at staircase sites" is correct (W_{i+3} − W_i has ℓ¹-norm 3 when steps alternate e₁, e₂).
- §9 correction (the boustrophedon is not rigid for re-linkages) is correct and consistent with the paper, whose remark
  concerns switches, bumps and U-turns only.
- No company names or e-mail addresses in the file; no claim is tagged [proved] without a written proof.

## 6. Issues (numbered; all non-fatal for the [proved] lemmas)
- **I1 (substantive; interpretation).** The staircase region V_{J,M} has a *unique* Hamiltonian path (§1: proof + exhaustive
  counts up to 306 sites). This falsifies the expectations in §5.3 ("Interpretation"), Remark 4.3(b) and §8, and the
  deterministic substitute in Remark 4.3(c); and it forces δ₀ ≤ ln(1/q)(1+1/n) in AvgFlex and δ ≤ ln(1/q) + o(1) in
  (Fat)/(NM), already for fat, tight, hole-free regions. Fixes F4, F6.
- **I2 (precision).** AvgFlex's parameters/quantifiers (F3); AvgFlex is a sufficient condition strictly stronger than the
  conclusion, not a "smallest missing lemma" (F5).
- **I3 (proof gap in a corollary sentence).** Corollary 5.4 bounds only disjoint windows, but the sentence about the
  hypothesis of Proposition 3.4 needs disjoint differences; F2 gives two one-line repairs.
- **I4 (wording).** Remark 3.3 needs condition (ii) (F1).
- **I5 (citations).** Lemmas 2.1–2.2 should cite the edge-isoperimetric inequality of the cube and its entropy proof; Theorem
  5.3 should mention the frozen six-vertex/fully-packed-loop interpretation; Lemma 5.2 is 2-opt and its split–merge variant.

## 7. Novelty
| result | verdict | novelty |
|---|---|---|
| Lemma 2.1 | VALID | KNOWN IN SUBSTANCE (min-degree corollary of the cube edge-isoperimetric inequality: Harper 1964, Lindsey 1964, Bernstein 1967, Hart 1976; same induction; disjoint-difference form is a routine extension, not found verbatim) |
| Lemma 2.2 | VALID | KNOWN IN SUBSTANCE (entropy/Han proof; Boucheron–Lugosi–Massart 2013, Thm 4.2) |
| Lemma 3.2 | VALID (F1 in Remark 3.3) | NEW AS FAR AS WE CAN TELL, elementary |
| Props 3.4–3.5 | VALID | application NEW AS FAR AS WE CAN TELL; modest |
| Lemma 4.1, (6.1), kinds 1–3 | VALID | routine |
| Theorem 4.2 [conditional on AvgFlex] | VALID as an implication WITH FIXES F3–F6 | trivial given AvgFlex |
| Theorem 5.3 | VALID | KNOWN IN SUBSTANCE (frozen ice configurations have no directed cycles) |
| Corollary 5.4 | VALID WITH FIX F2 | NEW AS FAR AS WE CAN TELL as an obstruction; elementary |
| Lemma 5.1 | VALID | elementary |
| Lemma 5.2 | VALID | KNOWN (2-opt, split–merge) |
| Numerics (K = 2, 3, 4 fractions; families; annealing) | reproduced exactly, except the two 18×18 annealing seeds (not finished within the 600 s cap) | evidence only |
| Auditor's addition: V_{J,M} has a unique Hamiltonian path; hence δ ≤ ln(1/q) in (Fat)/(NM)/AvgFlex | proof in §1 (needs a blind check) | KNOWN IN SUBSTANCE as a forcing phenomenon (frozen boundary conditions); the consequence for (Fat) is NEW AS FAR AS WE CAN TELL |

## 8. Overall verdict and recommendation
**Overall: VALID WITH FIXES.** No fatal error in any proof tagged [proved]: Lemmas 2.1, 2.2, 3.2, 4.1, 5.1, 5.2, Theorem 5.3
and Propositions 3.4–3.5 are correct. Every numerical claim of `code_C/` that was rerun was reproduced exactly; the two
18×18 annealing seeds were not rerun to completion (600 s cap). The conditional
Theorem 4.2 is correctly derived but needs F3–F5, and AvgFlex must carry the restriction δ₀ ≤ ln(1/q). One interpretive
claim is false and must be corrected (I1): the staircase is not "one Hamiltonian path among exponentially many", but the
unique Hamiltonian path of its region, so the staircase defeats averaged arguments for the all-open configuration too,
and the e^{−δ₀n} allowance (at most q^{n+1}) is what saves AvgFlex.

Recommendation for the repository record:
1. Ledger: claims 2–7, 9, 12–15, 19–20, 23, 25 VALID (with F1, F2); claims 10–11 [conditional] with F3–F6; claim 22
   [conditional on AvgFlex-gen] is a valid implication (it is Proposition 3.5), and AvgFlex-gen inherits the restriction
   δ₀ ≤ ln(1/q) of F4; claims 16–18 [numerical/failed] reproduced; claim 8 refuted as stated (correctly tagged [failed]);
   claims 21 and 24 are honestly tagged [failed] (sketches); claim 1 (literature) not re-audited beyond §2's searches.
2. Novelty: Lemmas 2.1–2.2 and Theorem 5.3 are known in substance (cite); nothing here proves any case of (NM), (Fat),
   (Conf), (Sat) or Q1. N210 status unchanged (PARTIAL).
3. Add to NOTE.md (after a blind check of §1): "the staircase region V_{J,M} (fat, |Γ| = O(√n)) has a unique Hamiltonian
   path; hence (Fat) and (NM) can hold only with δ ≤ ln(1/q), and any averaged-flexibility hypothesis must have
   δ₀ ≤ ln(1/q)". Optionally add one sentence to the paper's §9 next to "regions of width two are rigid": fat regions with
   staircase boundaries are rigid as well, which makes the restriction δ ≤ ln(1/q) necessary in (Fat) too.
4. Remove or reword Remark 4.3(b)–(c), §5.3 "Interpretation" and the §8 bullets that rely on the expectation of exponentially
   many Hamiltonian paths in V_{J,J}.

Auditor's files: `code_hostile_C/hamcount.c` (+`hamcount_out.txt`), `staircase_regions.py`, `longest.c`,
`holes_experiment.py` (+`holes_out.txt`), `setsystem_tests.py` (+`setsystem_out.txt`), `prefix_tests.py`
(+`prefix_out.txt`), `lemma51_check.py` (+`lemma51_out.txt`), `annealing_rerun_out.txt`. Main audit written by
2026-12-08 23:40 UTC; addenda below.

## 9. Addenda
**A1 (consequence for Q1 itself; auditor's observation, needs a blind check).** Let ν be a finite law with
q := ν({max Θ}) < 1. On the event "every site of V_{J,J} has weight max Θ and every site of its outer ∗-boundary Γ has a
smaller weight" (probability q^{n+1}·(1−q)^{12J+10} with n := |V_{J,J}| − 1), we have M_n = (n+1)·max Θ, every maximal
SAW of n steps uses only top-weight sites and therefore stays in V_{J,J}, so it is a Hamiltonian path of V_{J,J} from 0,
which is unique (§1). Hence P(|Π_max^{(n)}| = 1) ≥ e^{−n ln(1/q) − O(√n)} along n = (2J+1)(2J+2) − 1, and **Q1 can hold only
with δ ≤ ln(1/q)**. (The paper's line example in Remark `rem:fin` gives only the weaker constraint for (Fin), and in Q1 it
costs an extra factor (1−q)^{≈2n}.) This is a modest but, as far as we can tell, new sharpness remark; it is consistent
with every proved result (Theorem A has rate t_n = c√n/ln n).

**A2 (literature, Lemma 2.1).** A second search (matching theory, alternating cycles, hypercube induction) found no verbatim
statement of the disjoint-difference version; the verdict KNOWN IN SUBSTANCE stands on the Hamming case and the identical
proof.
