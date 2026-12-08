# lpp-weights — locked note (P121-Q2: countable / unbounded weights in DLPP)

## 1. Source
H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres, V. Sidoravicius, *On the number of maximal paths in directed
last-passage percolation*, Ann. Probab. 48 (2020), no. 5, 2176–2188; arXiv:1801.05777 (v1). Below "DKNPS"; numbering
of arXiv v1 (TeX `data/src/P121/exponentially-many-paths-finite5.tex`): Thm 1 (point-to-anywhere), Thm 2 (point-to-point),
Prop 3 (W_max ≥ μ‖x‖), Prop 4 / Cor 5 (many turns), Lemma 6 (multi-valued map principle), Def 7 (local map),
Lemma 8 (local ⇒ |𝒯(ω')| ≤ 2^{5δn}), Lemma 9 (all-max-weight case), Lemma 10 (near-max case), Def 11 (R-good turn),
Lemma 12 (many R-good turns).

Verbatim (Section 1, paragraph after the proof strategy, p. 2; TeX line 290):
> Similarly, the argument may extend to countable sets $\Theta$, and even to unbounded random variables under some mild
> moment assumptions. In order to highlight as much as possible the ideas in this paper, we chose not to produce too long a
> proof, and in particular not to discuss these types of problems here.

Commented-out material in the TeX (not part of the paper): line 286 "First, the probability goes to 1 exponentially fast
whenever $\Theta$ is bounded"; lines 778–786, captions of unused figures: for weights bounded above but not below,
"weights of shield(y) are drastically decreased and equalized while weights of y and y* are increased and equalized"; for
weights unbounded above, "weights of y and y* are decreased and equalized, while weights of the sites preceding and following
y in π are drastically increased and equalized".

## 2. Setting and precise statements
d ≥ 2; (ω_x)_{x∈ℤ^d} i.i.d. with law ν. Directed path: steps in {e_1,…,e_d}; length = number of sites; W_π = Σ_{x∈π} ω_x.
Π^{(n)}_max: maximal paths among directed paths of length n from 0 (point-to-anywhere). Π^{(x)}_max: maximal paths
among directed paths from 0 to x (point-to-point). ‖x‖ = ℓ¹ norm; C_β = {x ∈ ℤ_+^d : x_i ≤ (1−β)‖x‖ ∀i}.
A turn of π is π_i (1 < i < length) with π_{i+1}−π_i ≠ π_i−π_{i−1}; y* = π_{i−1}+π_{i+1}−π_i; bifurcation: ω_y = ω_{y*}.

Interpretation fixed: "countable Θ" = ν purely atomic, ν(Θ) = 1 with Θ = {θ : ν({θ}) > 0} countable; ν non-degenerate.
Conclusions to prove:
- (T1) ∃δ>0: P(|Π^{(n)}_max| ≤ 2^{δn}) ≤ e^{−δn} for all large n;
- (T2) ∀β>0 ∃δ=δ(β)>0: P(|Π^{(x)}_max| ≤ 2^{δ‖x‖}) ≤ e^{−δ‖x‖} for all x ∈ C_β with ‖x‖ large.

**Statement A (main target).** If ν is purely atomic, non-degenerate, and E e^{t|ω_0|} < ∞ for some t > 0, then (T1) and (T2) hold.
(A0: the bounded countable case, Θ ⊂ [m, M], is the special case; it was the authors' first suggestion.)

**Statement B (necessity of an exponential upper tail).** If E|ω_0| < ∞ and E e^{tω_0^+} = ∞ for every t > 0, then (T1) and
(T2) fail: for every δ > 0, P(|Π_max| = 1) ≥ e^{−δn} along an infinite sequence of n (and of x_n ∈ C_β, any β ∈ (0, 1 − 1/d)).
So "mild moment assumptions" cannot be polynomial moments if the exponential rate e^{−δn} is kept.

**Open sub-questions (not in the main target).** (C) Is the lower exponential moment E e^{tω_0^−} < ∞ needed? (Expected: no;
only E|ω_0| < ∞.) (D) Under polynomial moments, is P(|Π_max| ≤ 2^{δn}) → 0 (no rate)? (E) Laws with atoms plus a
continuous part (a.s. uniqueness for continuous laws shows atoms are needed; a single atom at the bottom of the support is
not covered by the mechanism below).

## 3. Known results
- DKNPS Thms 1–2: finite Θ (δ depends on the law; no uniformity claimed).
- Bernoulli environments: supercritical oriented percolation (Garet–Gouéré–Marchand arXiv:1312.2571; Lacoin EJP 2012),
  ρ-percolation (Comets–Popov–Vachkovskaia JSP 2008), Kesten–Sidoravicius (Braz. J. Probab. Stat. 2010).
- First-passage analogue: S. Nakajima, J. Stat. Phys. 2019 (arXiv:1709.03647): exponentially many optimal paths when the law has
  an atom (different, resampling argument).
- Greedy lattice animals/paths (used for sparse-site control): Cox–Gandolfi–Griffin–Kesten, Ann. Appl. Probab. 3 (1993);
  Gandolfi–Kesten, Ann. Appl. Probab. 4 (1994); J. B. Martin, Stoch. Proc. Appl. 98 (2002) (linear growth iff-type condition
  ∫_0^∞ P(ω^+>s)^{1/d} ds < ∞).
- Openness block (catalog/openness/G_prob_comb.md, P121-Q2): STILL OPEN; none of the 6 citing works treats it (searches 2026-12-06).

## 4. Where DKNPS uses finiteness of Θ, and case split
Uses: (i) normalisation min Θ = 0, max Θ = 1 attained, p = min(ν{0}, ν{1}) > 0 (maps set weights to 0 or 1);
(ii) gap c between max Θ and the second largest value (Lemma 10); (iii) bounded large deviations (Props 3–4);
(iv) |ω_y − ω_{y*}| ≤ 1 (Def 11 threshold R−1 and Claim 2).
Case split by the top of the support s* = sup Θ ∈ (−∞, +∞]:
- **Case T1: s* is not an atom** (includes every Θ unbounded above, and bounded Θ accumulating at a non-attained sup).
  Planned route: choose atoms a < b with P(ω_0 > a) tiny; the "saturated" regime (DKNPS Lemmas 9, 10, 12) is then a
  greedy-path large deviation; only the final local surgery (with monotone maps max(ω,b) on π, min(ω,a) off π) is needed.
- **Case T2: s* = max Θ is an atom.** DKNPS Lemmas 9, 10, 12 are needed; Lemma 10 must be reproved without the gap
  (atoms may accumulate at max Θ): control near-maximal sites by a greedy-path bound.
- Lower tail (both cases): turns with ω_{y*} < −K are sparse (greedy-path bound), so the relevant differences
  ω_y − ω_{y*} are bounded by a constant D_0.

## 5. Forbidden / false routes
- Polynomial moments with the rate e^{−δn}: false (Statement B; one large weight at a corner of an L-shaped path).
- DKNPS Lemma 10 proof verbatim: uses the gap c; fails when atoms accumulate at max Θ.
- Setting weights to "max Θ"/"min Θ": impossible when not attained; use the monotone maps above (cost ratio ≥ ν{b}, ν{a}).
- Absolute statements such as Prop 3 (W_max ≥ μ‖x‖ with prob. 1 − e^{−cn}) are false for heavy lower tails (endpoint
  weights), although the set of maximal paths is unaffected; hence the lower exponential moment in Statement A.
- Continuous laws: maximiser a.s. unique, so atomic structure is necessary.

## 6. Claims ledger (constructor A writes proofs in constructor_A.md)
All [proved] entries below are constructor A's first pass: written proofs exist, but no hostile audit or blind reconstruction yet.
| # | Claim | Status |
|---|-------|--------|
| L1 | Chain (greedy directed path) bound for sparse Bernoulli sites, with exponential rate; corollary E G_N ≤ C(N+1) when ∫P(ω^+>s)^{1/d}ds < ∞ | [proved] constructor_A.md §1 |
| L2 | Many turns (Props 3', 4', Cor 5') under two-sided exponential moments | [proved] constructor_A.md §3 |
| L3 | General final surgery lemma (monotone maps, windows, bounded D_0) is local and gives the e^{−δn} bound | [proved] constructor_A.md §4 |
| A-T1 | Statement A in Case T1 (Lemma L4 + L3; DKNPS Lemmas 9, 10, 12 not needed) | [proved] constructor_A.md §5 |
| A-T2 | Statement A in Case T2 (Lemmas 9', 10' (no gap: chain bound), 12' + L3) | [proved] constructor_A.md §6 |
| A-Thm1 | (T1) from (T2) (DKNPS §2.2) under exponential moments | [proved] constructor_A.md §7 |
| A | Statement A (assembled; includes A0, every bounded countable Θ) | [proved] constructor_A.md §7, audit checklist §10 |
| B | Statement B (necessity of exponential upper tail) | [proved] constructor_A.md §2 |
| C | Lower exponential moment needed? Only Prop 3' uses it. Smallest missing lemma: Cor 5' under E e^{tω^+} < ∞ and E ω^− < ∞ only | open; one route [failed] (local straight-segment comparison, constructor_A.md §10) |
| D, E | open sub-questions of §2 | [not attacked] |
| N | d = 2 counts of maximal paths (bern, geom, bounded non-atomic sup, poly3), n ≤ 320 | [numerical] constructor_A.md §9 |

## Ledger update (coordinator, 2026-12-06 08:39 PT)
- Hostile audit (Theorem A VALID WITH FIXES; Prop B VALID; novelty NEW) + blind reconstruction (both VALID) ⇒ Theorem A and Prop B (with
  E|ω_0| < ∞) **verified (passed hostile audit and blind reconstruction)**. The blind's integrability-free version of B is not audited. Paper
  launched (paper/lpp-weights/). N211 updated.

## Second pass (2026-12-08): verdict
Constructor B: Lemma (M), (M′), Corollaries 7.1, 7.2 VERIFIED (hostile B + blind B). Sub-question (C) answered: the lower exponential moment is not needed. N211 SOLVED as recorded (refinements E ω⁻ = ∞ and mixed laws not covered). See AUDIT.md.
