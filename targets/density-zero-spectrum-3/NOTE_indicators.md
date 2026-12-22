Curated by Paata Ivanisvili

# N161, indicator version: what is known and what is missing

22 December 2026. Question: is there S, 0 < |S| < ∞, with D*(spec 1_S) = 0? **Open.** Tags:
[proved] = complete proof in a file of this folder; [heuristic] = my analysis, not a proof.

## 1. Does the tree help for F = 1_S? No [proved]

`constructor_A2_v2.md`, Theorem 1: if the pieces have bounded bandwidth (Σ‖B_N‖²_{H¹} < ∞) and the
frequencies can be chosen freely after all other data (and as sparse as we like), then the limit in L²
is not an indicator function for all large frequencies, unless it is 0. (A single function is not
restricted: every 1_S is of this form for special frequencies; see the errata of the file.) Both features are the essence of the tree.
(The function of the tree itself is not an indicator function for a trivial reason: it is a uniformly
convergent sum of continuous functions.)

The reason in one line: if the frequencies are free, F²=F must hold with independent phases ω in the
place of the numbers λ_p t; for fixed ω the function of t is in H¹ and {0,1}-valued, so it is 0.

The same effect seen from the values [heuristic]: for the indicator one needs absorption, i.e. a new
term must vanish where F is already 0 or 1. Nazarov and Olevskii use F + F(1−F)cos kt. If F(1−F) is
split into pieces of unit bandwidth and every piece gets its own frequency, then the pieces are entire
functions and disturb the settled points. With one common frequency absorption works, but the bandwidth
doubles in every step.

## 2. A general obstruction [proved]

`constructor_A2_v2.md`, Theorem 2: let Q = {1̂_S ≠ 0}. If α: Q → ℝ respects the additive relations of Q
(α(x)+α(y) = α(x′)+α(y′) for x+y = x′+y′, α(0) = 0) and ∫_Q|x−α(x)||1̂_S|²dx < ∞, then α(x) = x a.e.
Corollary 3 there: no indicator function if Λ+Λ is 4W-separated and spec 1_S ⊂ Λ+[−W,W].

By Corollary 3, for every V > 0 and every Λ_0 with spec 1_S ⊂ Λ_0+[−V,V] there are two distinct elements
of Λ_0+Λ_0 at distance at most 4V. By Theorem 2, for every α ≠ id as above the deviation x−α(x) has infinite
energy; in particular it is unbounded. (Corrected after `audit_hostile_A2.md`, F4: the offsets of the
single relations are bounded.)

## 3. Attempts at a construction [heuristic]

* *Errors coded by the lengths of the pulses* (Kargaev–Volberg). S = ⋃[hn, hn+hl(hn)]. The copy at
  the height 2πj/h is e^{−2πijl(t)}/j: width about j·osc(l′). So the copies keep a bounded width L only
  up to the height L/(h·osc(l′)). If the edges are made soft and filled with finer pulses, the widths are
  multiplied and the energy above is divided by the same factor: energy × width ≥ c·TV(local density).
  If edges are allowed to run along finitely many exact lattices with different rates, one gains one
  power (energy ≥ c·TV(l′)/L²), but the same balance appears at the next stage, because the time in which
  a train of jumps can be switched off is at least 1/L at every stage.
* *Several lattices at once.* There are nontrivial {0,1}-valued functions that are sums of three
  functions of φ_1, φ_2 and φ_1+φ_2: {φ_1}+{φ_2}−{φ_1+φ_2} ∈ {0,1} (fractional parts). For three (or an odd
  number of) lines through one point with alternating colours the vertex gives no tails in the spectrum.
  So a pattern can live on finitely many lattices at all heights. But the parameters of such patterns
  are quantized: if F = ΣG_i with M families, M−1 differences show that every G_i is a polynomial phase
  modulo integers. So the pattern cannot fade out slowly with a bounded bandwidth, for bounded M.
* *Even D* < 1* is not known for any indicator function. All known examples have D* = 1.

## 4. What is missing

(A) For a negative answer: a *stability lemma*. Let Q be a closed set with D*(Q) = 0 (or only
components of bounded length and gaps between the clusters that tend to infinity), Q = {1̂_S ≠ 0}. Show
that there is a function α ≠ id as in Theorem 2, or a sequence of approximately additive α_n for which the
proof of Theorem 2 still works. The first step is known to me: for a finite set of n frequencies and
every W there is an exactly additive α with |x−α(x)| ≤ Ψ(n)W which respects all near-coincidences with
offsets up to a multiple of Ψ(n)W (pigeonhole for the span of the relations). This is not enough, because
the energy of the other frequencies can decay slowly in n. The natural conjecture is

  D*(spec 1_S) = 1 for every S with 0 < |S| < ∞.

(B) For a positive answer: a set of frequencies with uniform density zero whose near-coincidences are
"unstable", i.e. small defects of additivity (bounded offsets for every single relation) add up to an
unbounded deviation from every exactly additive function, and an indicator function that lives on it.
I know no example of such a pair, not even on a compact group in the place of ℝ.

I stop here, as agreed. The indicator version goes into the paper as an open problem, together with the two
theorems of `constructor_A2_v2.md` if the checks confirm them.
