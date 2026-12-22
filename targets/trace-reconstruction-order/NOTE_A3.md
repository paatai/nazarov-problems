Curated by Paata Ivanisvili

# N203, order of log T(n) for unrestricted estimators at fixed q: where the truth can lie (constructor A, note 3)

22 December 2026, written 07:00–07:20 PT (deadline 12:00 PT). Status: **NOTE** (no theorem). Parts 1 and 2 (`constructor_A.md`, frozen;
`constructor_A2.md`) are quoted, not changed. This note records: the common mechanism of the best lower and upper bounds
(a cost per squaring of the scale), the exact places where each bound loses, the smallest missing lemma in each direction,
and the evidence for and against log T(n) = (log n)^{1+o(1)}.

## 1. The common mechanism: cost per squaring of the scale

Both known bounds run through b ~ log_2 log n stages; in each stage the relevant length scale is squared, and the
"cost" log T is multiplied by a factor lambda (plus lower-order terms). Then log T(n) = (log n)^{log_2 lambda + o(1)}.

- *Why the scale squares.* Hidden information at length m survives deletions only after averaging over a region whose
  length is at least of order m^2: the number of retained letters of a region of length R has standard deviation
  (Rpq)^{1/2}. For lower bounds this is Lemma O2 of part 2 (a pair of runs w^k, w^{k+1} hides one copy of w only if
  k >~ |w| p/q). For upper bounds it is the parabola: a statistic of one trace evaluates generating functions only in the
  retention disc {|w - q| <= p}, which near w = 1 is eta >= phi^2/(2p) (eta the damping, phi the angle); so phases of size a
  need damping of size a^2 (UB1: a_{j+1} ~ q a_j^2).
- *Lower bound (QLB).* lambda = 2: in the likelihood expansion every odd vertex keeps two active children, so a step of
  depth b uses 2^b old scores while log N grows by the factor 2^b; the gain is additive, (b-1)/4 per step, and
  log T ~ (log n) log log n. Part 2 proves, in two models of compositions with rigid motifs and binomial hidden shifts,
  that this is forced (Theorem O1, Propositions O3, O3'): the certified exponent grows by at most 2(b+2) per step.
- *Upper bound (UB1).* lambda = 8 = 4 x 2: each stage multiplies the order of the probe by up to 4 (products of 2, 3 or 4
  values in the phase test), and the masks of level h must absorb the phases of up to 4^{b-h} copies with damping
  R_h ~ 4^{b-h} a_h^2 against t_h ~ 2^{b-h} a_h^2; the final cost is Sum_h 4^{b-h} (R_h/t_h) B_h with B_h ~ 8^h, every level
  contributing 8^b. Independently, the growth B_{j+1} = 8 B_j comes from the tolerance Lambda = e^{-6B} of the phase test
  plus e^{1.2B} for the Gaussian mask plus margins.

So the order of log T(n) is (log n)^{gamma + o(1)} with gamma between 1 and 3, and gamma = log_2 of the true cost per squaring
(if the two-sided picture "stages of squaring" is the right one). Both extremes are currently consistent with all known
facts.

## 2. Lower bound: what would be needed for gamma > 1

A lower bound log T >= (log n)^{1+c} by the composition method needs surviving likelihood terms with at least three active
children at every odd vertex (3^b old scores per factor 2^b of log N gives gamma = log_2 3). Part 2 shows:

1. With a rigid motif and a binomial hidden shift Y ~ Bin(N, 1/2), one- or two-point differences of the negative places are
   at least c/N (Theorem O1). The two-point terms come from the ends of the motif (sigma(xi)(1 - chi(xi+D)) is supported where
   one child is inside and one outside).
2. Hiding a shift of one copy costs a region of length ~ m^2 (Lemma O2); so the blur produced by gadgets is always much
   smaller than their length, and motif elements are either rigid or identifiable.
3. With identical forced subtrees, even shared offsets (as in QLB) cannot cancel the binary terms (Proposition O3').

Other sources of hidden randomness examined (heuristic, Section 5 of part 2 and here):
- *Three types instead of two* (old words x_0, x_1, x_2 with types in Z/3 and child types t + sigma_c): expand in characters of
  Z/3; a term is odd (non-trivial total character) with one child carrying a non-trivial character (singleton, killed by the
  shift) or with two children carrying characters chi, chi with chi^2 != 1. The two-child terms survive for the same reason
  as before (the product of two shifted patterns has no vanishing moments near the ends). No gain.
- *Periodic regions and aliasing* (a deletion inside w^K cannot be located modulo |w|): this produces again a shift of a
  rigid block, with ends.
- *All-motif words, signed backgrounds, spacers, non-rigid motifs*: each brings back two-child terms (part 2, Section 5).

- *Where the hidden randomness of QLB comes from.* In QLB's surrogate the word is fixed; the random bits E only choose how the
  analysis cuts pure periodic regions into runs (h + E and h + 1 - E copies), which does not change the word. So hidden
  randomness is a choice among decompositions of the same word into pieces with confusable traces. Pieces that are not
  copies of one word can only be exchanged if their traces are close, and that is exactly what the old scores already
  encode (leaf types). We found no decomposition freedom other than re-cutting periodic material, i.e. shifts.

**Missing lemma (lower bound).** A way to produce, from deterministic words and the deletion channel, two random leaf-type
patterns whose one- and two-point statistics agree to order o(W^{-2}) (W the scale of the hidden randomness), at a length
cost of at most a square per level. By Theorem O1 and Lemma O2 this is impossible with shifts of rigid blocks. We know no
other kind of hidden randomness in the deletion channel: every hiding device we found acts as a random monotone map, i.e.
as shifts.

## 3. Upper bound: what would be needed for gamma < 3

Bookkeeping of UB1 with general parameters: if a stage multiplies the order of the probe by m (number of copies), the
mask damping ratio per level is rho (UB1: R_h/t_h = 2^{b-h}, i.e. rho = 2), and the cost grows by lambda per stage, then the
final cost is Sum_h m^{b-h} rho^{b-h} lambda^h, i.e. max(m rho, lambda)^b, and

    gamma = log_2 max(m rho, lambda).

UB1 has (m, rho, lambda) = (4, 2, 8). The three numbers are coupled:
- m = 4 comes from the chain argument of the phase test: the quadruples (e_j + j, -e_j, -e_{j-1} - j + 1, e_{j-1}) (sum 1)
  propagate the phase differences d_j = U(e_j + j) - U(e_j) along reference pairs of small deficit; triples close the chain.
- lambda = 8 comes from the tolerance Lambda = e^{-6B}, which must beat e^{2RE} for the quadruple products, where R = G/M is
  the deficit allowed on a reference pair, G <= 1.003 the Poisson-averaged deficit, and M in [0.208, 0.419] the least weight
  of a vertex cover of the edges (l, l+j) under the Cauchy weights (UB1's table, w = 1, ..., 5); so 2R can be close to 10.
- rho = 2 comes from t_h ~ 2^{b-h} a_h^2 (the next scale) against R_h ~ 4^{b-h} a_h^2 (absorbing 4^{b-h} copies).

Routes and their status:
1. *Three copies* (a three-point linearity test on a large set of good frequencies, as in Burudgunte–Valiant–Wang, inside
   UB1's latest-anchor scheme): m = 3, rho = 3/2 would give the mask factor 4.5, so gamma = log_2 max(4.5, lambda). Needs a
   phase lemma with triples whose tolerance is e^{-T B} with T + 1.2 + o(1) <= 4.5, i.e. T <= 3.3. In UB1's chain the
   tolerance is tied to the deficit budget 2R; with triples the relevant budget would be the sum of three deficits. Not
   checked.
2. *Two copies with a common reference.* Products F(l) R(-l) with an array R common to the two words would compare F and G
   without any phase test (m = 2). Obstruction: the trace statistic sums over all pairs of positions, and an array computed
   from the words is common to x and y only before the first disagreement d; the pairs with both positions after d bring in
   uncontrolled products. Also, pair statistics that are invariant under reversal of the trace cannot separate a word from
   its reversal at all (Section 4). So two copies would need anchored, non-symmetric pairs; we found no argument.
3. *Smaller deficit budget.* If the vertex-cover mass M were close to 1/2 (as for very flat weights), 2R would be about 4
   and the tolerance exponent about 4 + o(1), so lambda about 5.2 + o(1); together with m rho = 8 this does not change
   gamma unless route 1 or 2 also works.

**Missing lemma (upper bound), precise form.** Let F, G be the discrete Fourier transforms of two arrays with values in
[0,1], with deficits g_l, q_l as in UB1 (G + Q <= 1 + o(1) for the Cauchy weights centred at v_0). Find m in {2, 3} and
T < 3.3 such that: if all products of at most m values at frequencies l_1, ..., l_m with |l_1 + ... + l_m| <= 1 agree up to
e^{-TE}, then a contradiction follows. Together with the rest of UB1 (masks with rho = m/2) this would give
gamma <= log_2 max(m^2/2, T + 1.2) < 3 for m = 3 (gamma = log_2 4.5 ~ 2.17) and gamma = 1 + o(1) for m = 2 with T <= 0.8.
For m = 2 the lemma is false as stated (power spectra lose the phase; F = G e^{i alpha l} is invisible to products with
sum 0 and only partly visible with sum +-1); so m = 2 needs additional structure (anchoring). (The relation rho = m/2 assumes
that the next scale t_h ~ 2^{b-h} a_h^2 is kept as in UB1; this bookkeeping is heuristic.)

## 4. A small exact remark: reversal-invariant statistics

For x in {0,1}^n let x^R be its reversal. Since the letters are deleted independently, the trace of x^R has the law of the
reversal of the trace of x. Hence E f(Tr(x^R)) = E f(Tr(x)) for every function f of a (variable-length) word with
f(u^R) = f(u). In particular every statistic Sum_j g(u_j, u_{j+l}) with symmetric g, and every power spectrum of a
palindromic local statistic, takes the same expected value on x and on x^R. So an upper-bound method that uses only
two-copy statistics must use non-symmetric or anchored pairs; UB1's triples and quadruples with sums +-1 provide exactly this
orientation information. (Trivial, but it is the cleanest instance of the phase problem that forces m >= 3 in UB1's scheme.)

## 5. The same gap for statistics of bounded size or degree

Part 1 (Theorems 1, 1') proves: there are pairs for which every bounded statistic of degree k (sum of functions of at most k
trace letters) has gap at most exp(-n^{1/(8k)}), for k <= log n/(50 log log n); the words have b = ceil(log_2(k+1)) stages,
i.e. degree about 2^b against exponent n^{Theta(2^{-b})}.

Heuristic counterpart from UB1's scheme (not proved here): run b stages starting from a mean-based base at window
W_0 = n^{2^{-b}} (cost exp(O(W_0^{1/3})), degree 1); each stage multiplies the degree by m = 4 and the cost by 8; this would
give gap at least exp(-C 8^b n^{1/(3 2^b)}) with degree about 4^b. So for degree k the truth would lie between
exp(-n^{c/k}) (proved) and exp(-n^{C/sqrt k}) (heuristic): the discrepancy k = 2^b against k = 4^b is again "two against
four copies per stage". For k = 2 the proved lower bound is exp(-n^{1/9}) (precise form of Theorem 1), and the trivial upper
bound is the mean-based exp(-C n^{1/3}); no size-2 or degree-2 method better than mean-based is known to us.

## 6. Where the truth may lie: evidence

For gamma = 1 (log T(n) = (log n)^{1+o(1)}):
- every known lower-bound mechanism is a composition and is capped at (log n) log log n (part 2);
- the factor 8 of UB1 is not matched by any identified hard instance: its two sources (four copies; deficits and mask
  damping) are artefacts of a worst-case phase argument;
- for statistics of bounded degree the proved lower bound has exactly the binary structure (2^b).
For gamma > 1:
- phase retrieval from shift-invariant data genuinely needs third-order information in the worst case (homometric
  sequences; Section 4), so some cost above 2 per stage may be necessary for any method of this type; a lower bound would then
  need a construction that forces third-order information at every stage, which compositions cannot do (part 2).
No numerical experiment can separate these regimes (the asymptotics start beyond n = 10^{200} for QLB).

**Question.** Is log T(n) = (log n)^{1+o(1)} for fixed q? Equivalently (heuristically): can each stage of a latest-anchor
induction be done with two copies and polynomial losses?

## 7. What was tried today for the main question, and where it stopped

1. Cross statistics with a common reference (route 2 of Section 3): stops because arrays are common to x and y only before
   the first disagreement, and the observable pair statistics sum over all pairs of positions.
2. Three copies in UB1's phase test (route 1): the bookkeeping gives gamma = log_2 max(4.5, lambda) if a triple version of the
   phase lemma with tolerance exponent below 3.3 exists; UB1's chain needs quadruples for the reference pairs with bounded
   deficit, and the triple version was not attempted beyond this analysis. One observation sharpens the question: products of
   two values with sum 1 already give U(a) - U(a-1) = 0 (mod 2pi, up to the tolerance) for every adjacent pair of frequencies
   with small deficits, so on a run of good frequencies two copies suffice; UB1's quadruples are needed only to jump over
   frequencies with large deficit (the witness s may lie beyond them). A three-copy version needs good triples
   (a, b, a+b) linking 0 to the witness through the set of frequencies of small deficit (deficit <= 2, say), whose Cauchy
   weight is at least about 1/2 because G <= 1.003 (Markov): an additive-combinatorics question on that set, with the
   deficit sum of a triple in place of
   UB1's 2R. If the gaps between good frequencies could be bounded (no long runs of bad frequencies near the pivot), two
   copies would suffice (m rho = 2) and the scheme would give gamma = log_2 max(2, lambda); with the present deficit budget
   and mask cost (about 1.2B) the growth lambda would still exceed 2, so this alone would give an exponent between 1 and 3,
   not 1. The deficits allow long runs of bad frequencies, which is the real obstacle.
3. Lower bound beyond compositions (Section 2): no hidden randomness other than shifts found; the cap of part 2 applies to
   all variants tried.
4. Small deletion probability (q = (log n)^{-A}, A > 1/3, where QLB gives nothing): the composition scheme seems to work
   for every fixed A (the scale only needs S_{j+1} ~ S_j^2/q), which suggests T(n, (log n)^{-A}) superpolynomial; QLB's
   condition q^3 log n -> infinity comes from the crude overlap omega = exp(-C q^{-3}) of its seed. Making this rigorous
   needs a new seed analysis and a re-check of all constants of QLB; not attempted.

Nothing here is claimed as a theorem.
