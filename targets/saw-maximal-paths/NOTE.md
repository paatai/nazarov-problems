# saw-maximal-paths — locked note (P121-Q1: maximal self-avoiding paths, non-directed case)

## 1. Source
H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres, V. Sidoravicius, *On the number of maximal paths in directed
last-passage percolation*, Ann. Probab. 48 (2020), no. 5, 2176–2188; arXiv:1801.05777 (v1). Below "DKNPS"; numbering of
arXiv v1 (TeX `data/src/P121/exponentially-many-paths-finite5.tex`): Thm 1 (point-to-anywhere), Thm 2 (point-to-point),
Prop 3 (W_max ≥ μ‖x‖), Prop 4 / Cor 5 (many turns), Lemma 6 (multi-valued map principle), Def 7 (local map),
Lemma 8 (local ⇒ |𝒯(ω')| ≤ 2^{5δn}), Lemma 9 (all weights maximal), Lemma 10 (near-maximal weight), Def 11 (R-good turn),
Lemma 12 (many R-good turns), Claim 2 (locality of the final surgery).

Verbatim (Section 1, paragraph after the proof strategy, p. 2; TeX line 290):
> It also seems very likely that the theorem can be generalized to the non-directed case. In this case, the maximization
> problem is done on self-avoiding paths of length $n$. The techniques applied here should extend, even though one should be
> careful to modify them accordingly, which would require a certain amount of work.

Catalogue: `catalog/papers/P121.md` (P121-Q1). Openness: `catalog/openness/G_prob_comb.md` (P121-Q1: STILL OPEN, checked
2026-12-06; none of the 6 citing works of DKNPS treats self-avoiding / undirected maximal paths).

## 2. Precise statements
d ≥ 2; (ω_x)_{x∈ℤ^d} i.i.d., values in a finite set Θ ⊂ ℝ, non-degenerate. A **SAW of n steps** is π = (π_0,…,π_n) with
π_0 = 0, ‖π_{i+1} − π_i‖_1 = 1, all π_i distinct (n+1 sites; DKNPS count length in sites — immaterial). W_π = Σ_{i=0}^n ω_{π_i}.
SAW_n := set of SAWs of n steps; Π^{(n)}_max := {π ∈ SAW_n : W_π = M_n}, M_n := max_{SAW_n} W. (M_n is the "greedy lattice path"
functional of Cox–Gandolfi–Griffin–Kesten 1993 / Gandolfi–Kesten 1994.)

**Statement Q1 (main target, point-to-anywhere).** There is δ > 0 with P(|Π^{(n)}_max| ≤ 2^{δn}) ≤ e^{−δn} for all large n.

**Statement Q1' (point-to-point, secondary).** For x ∈ ℤ^d and n ≥ ‖x‖_1, n ≡ ‖x‖_1 mod 2, let Π^{(x,n)}_max be the maximal SAWs
of n steps from 0 to x. Expected: ∀β > 0 ∃δ > 0 such that P(|Π^{(x,n)}_max| ≤ 2^{δn}) ≤ e^{−δn} for n large, whenever
n − ‖x‖_1 ≥ βn or x lies in the β-cone of its orthant (|x_i| ≤ (1−β)‖x‖_1 ∀i). (For n = ‖x‖_1 this is DKNPS Thm 2; a cone
condition is needed there, since the straight path to x = n e_1 is unique.)

Interpretation fixed: maximization over SAWs with exactly n steps (not ≤ n). Normalisations: adding a constant to all weights or
scaling by a positive factor does not change Π_max (all competitors have n+1 sites); so WLOG min Θ = 0, max Θ = 1.

Terminology used by all roles. A *turn* of π is π_k (0 < k < n) with π_{k+1} − π_k ≠ π_k − π_{k−1}; y* := π_{k−1} + π_{k+1} − π_k.
A turn is *free* if y* ∉ π and *closed* if y* ∈ π (impossible for directed paths). For π maximal and y free, switching
y → y* gives a SAW in SAW_n, so ω_y ≥ ω_{y*}; y is a *bifurcation* if moreover ω_y = ω_{y*}. (Every free turn with
ω_y = min Θ is automatically a bifurcation.)

## 3. Known results
- DKNPS Thms 1–2: directed paths, finite Θ (δ depends on the law). Proof: (1) every maximal path has ≥ κn turns; (2) some maximal
  path has ≥ δn bifurcations, via the multi-valued map principle and local surgeries (Lemmas 9, 10, 12, Claim 2).
- Project target `targets/lpp-weights/` (internal, verified by hostile audit + blind reconstruction): DKNPS Thms 1–2 for
  countable atomic Θ with exponential moments; an exponential upper tail is necessary. Directed only.
- First-passage analogue (minimisation, no length constraint): S. Nakajima, J. Stat. Phys. 2019 (arXiv:1709.03647):
  exponentially many optimal paths when the law has an atom (resampling argument). Not a fixed-length maximisation.
- Bernoulli all-max special case = counting open SAWs in site percolation (quenched connective constant; e.g. Lacoin,
  PTRF 2014, for supercritical planar percolation). Not a general-Θ result.

## 4. Where DKNPS uses directedness, and case split
| DKNPS step | SAW version |
|---|---|
| Prop 3 (W_max ≥ μn whp) | transfers: directed paths are SAWs |
| Prop 4 / Cor 5 (≥ κn turns) | transfers: ≤ 2d(2d−2)^j C(n−1,j) SAWs with j turns |
| Lemma 6 (multi-valued map) | abstract, transfers |
| Lemma 8 (local ⇒ counting) | needs: k bifurcations ⇒ 2^{ck} maximal SAWs (free turns, distinct y*, index gaps) |
| Lemma 10 (near-saturated ⇒ all-max) | transfers verbatim (global comparison, length-free) |
| Lemma 9 (all-max case) | locality needs y*, y to have no π-neighbours other than π_{k±1} ("clean" free turns) |
| Lemma 12 (R-good turns via slabs) | fails as written: SAW pieces are not confined to disjoint slabs (no independence) |
| Claim 2 (locality of final surgery) | fails as written: excursion exchange changes length / self-avoidance |

Sub-questions: (Q1-T) turn density — transfers. (Q1-S) saturated regime (maximal paths with all/most weights = max Θ):
Lemma 10 transfers; Lemma 9 needs abundance of clean free turns. (Q1-N) non-saturated regime: needs (i) abundance of good turns
without slab independence and (ii) a surgery robust to **length transfer** (a competitor may lengthen the path near a surgery
site and shorten it elsewhere). (Q1-R) restricted path classes or weaker conclusions.

## 5. Forbidden / false routes (details and proofs in constructor_A.md)
- Entropy/union-bound proofs that maximal SAWs have many free turns: in d = 2 there are ≥ c·φ^n SAWs of n steps
  (φ = golden ratio) all of whose turns are closed ("combs"); entropy alone cannot force free turns.
- DKNPS's final surgery (box around y: π ∪ {y*} ↦ max, rest ↦ min) is not local for SAWs: a competitor can detour inside the
  box to visit y* in addition to all π-sites (extra length) and recover the length elsewhere at no cost.
- Excursion exchange (replacing an excursion of π' by the piece of π) — changes length; not available.

## 6. Claims ledger (constructor A; nothing audited yet)
| # | Claim | Status |
|---|---|---|
| C1 | SAW versions of Prop 3, Prop 4, Cor 5 (point-to-anywhere): every maximal SAW has ≥ κn turns w.p. ≥ 1 − e^{−κn} | [to prove] |
| C2 | Compatibility: a maximal SAW with k bifurcations ⇒ |Π_max| ≥ 2^{⌈k/c_d⌉} | [to prove] |
| C3 | Lemma 6 + generalized Lemma 8 for SAWs ("explained up to bounded local moves") | [to prove] |
| C4 | Lemma 10 for SAWs | [to prove] |
| C5 | Exact comparison identity for box surgeries; reduction of locality to local + length conditions | [to prove] |
| C6 | Obstructions: combs; non-locality of DKNPS's surgery for SAWs (explicit configuration) | [to prove] |
| C7 | Strongest partial result reachable (conditional theorem / special case) | [to prove] |
| N | Exact counts of maximal SAWs, small n, d = 2 | [numerical, planned] |
