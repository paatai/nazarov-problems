Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6), second file: which pairs can have exact coincidences at infinitely many levels

Started Wed 30 Dec 2026, 07:00 PT, after the "Correction and additions" of the coordinator's note (item 4: is there a pair whose exact
coincidences have infinite total weight?). constructor.md (frozen) is cited as [C1]. λ = 1 throughout; levels J ≥ 0, K ≥ 0 (digit positions).

**Status: Proposition V, Proposition W, Remark 3.1, Section 1: [proved], not audited. The printed question is still not decided.**

## 1. Only the number of LEVELS matters
[proved] Theorem P of [P5] removes any fixed finite set H of levels at the cost of the event {w_J = w'_K for J ∈ H, K ∈ KK(J)}, of probability
≥ 2^{-|H|N_1}, whatever the number and the weights of the coincidences at these levels. So exact coincidences matter for the packing measure
only if they occur at INFINITELY MANY levels. The relevant quantity is the set Lev(a,b) of levels J carrying an exact coincidence, not the
total weight W.

## 2. Valuations

**Proposition V.** [proved] Let 0 < a, b < 1/2, log a/log b ∉ Q.
(i) If a, b are algebraically independent, there is no exact coincidence.
(ii) Let a, b be algebraic and F = Q(a,b). If some finite place v of F has v(a) < 0 ≤ v(b) or v(b) < 0 ≤ v(a), there is no exact coincidence.
If two finite places v, w have v(a), v(b), w(a), w(b) < 0 and v(a)w(b) ≠ w(a)v(b), there is no exact coincidence.
(iii) If a, b are algebraic and some finite place v has v(a) > 0 and v(b) > 0, then Lev(a,b) is finite.
(iv) If trdeg Q(a,b) = 1, let Γ be the Zariski closure of (a,b) over Q. Every exact coincidence of (a,b) is an exact coincidence of every
point (a',b') ∈ Γ(Q̄) (same (J,K,c)). Hence if some (a',b') ∈ Γ(Q̄) satisfies the hypothesis of (ii), (a,b) has no exact coincidence, and if
some (a',b') ∈ Γ(Q̄) satisfies the hypothesis of (iii), Lev(a,b) is finite.
*Proof.* An exact coincidence is F_e(a,b) = 0 with F_e(x,y) = (1-x)Σ_{i=0}^{L}ε_ix^{J+i} − (1-y)Σ_{j=0}^{L'}ε'_jy^{K+j} ∈ Z[x,y], ε_0 = ε'_0 = 1,
ε_L, ε'_{L'} ≠ 0; F_e ≠ 0 as a polynomial. (i) is then immediate, and (iv) holds because F_e vanishes on the Zariski closure of (a,b).
For (ii), (iii) let x_e = the common value of both sides. If v(a) < 0, the terms ε_ia^{J+i} have the distinct valuations (J+i)v(a), so the a-side
has valuation v(1-a) + (J+L)v(a) = (J+L+1)v(a) < 0. If v(a) > 0, the term i = 0 dominates and v(1-a) = 0: valuation Jv(a). If v(b) ≥ 0, every term
of the b-side is integral at v (K ≥ 0), so its valuation is ≥ 0, and = Kv(b) if v(b) > 0. Hence v(a) < 0 ≤ v(b) is impossible. Two places with
negative valuations give (J+L+1)v(a) = (K+L'+1)v(b) and (J+L+1)w(a) = (K+L'+1)w(b), so J+L+1 = 0 if v(a)w(b) ≠ w(a)v(b): impossible.
For (iii), Jv(a) = Kv(b), so K/J = v(a)/v(b) ∈ Q for J ≥ 1; but λ_{JK} ∈ W gives |K log(1/b) − J log(1/a)| ≤ C, i.e. |K/J − θ| ≤ C/J with
θ ∉ Q. So J ≤ C/|v(a)/v(b) − θ|. ∎

**Consequence.** [proved] Exact coincidences can matter for the packing measure (Lev(a,b) infinite) only if (a,b) is in the class R*:
a, b algebraic, and at every finite place (v(a), v(b)) is one of (0,0), (+,0), (0,+), (−,−), with one common ratio v(b)/v(a) at all (−,−)
places; or trdeg Q(a,b) = 1 and every point of Γ(Q̄) is of this kind. Units of a number field are in R*. Integer bases are not (3.4 of [C1]).

## 3. Units: an archimedean version

**Proposition W.** [proved] Let a, b ∈ (0, 1/2) be units of a number field F with log a/log b ∉ Q, and suppose that |σ(a)|, |σ(b)| ∉ [1/2, 2]
for every embedding σ: F → C ("dominated" units). Then Lev(a,b) is finite.
*Proof.* For an archimedean place v (n_v = 1 or 2) put A_v = log|σ_v(a)|, B_v = log|σ_v(b)|; Σ_v n_vA_v = Σ_v n_vB_v = 0 (units), and v_0 = the
given real embedding has A_0 = log a < 0, B_0 = log b < 0. Let e be an exact coincidence, x_e ≠ 0 the common value, L, L' the last non-zero
positions. If |z| > 2, the top term of Σ_{i=0}^{L}ε_iz^{J+i} exceeds the sum of the others, and |1-z| ∈ (|z|-1, |z|+1); if |z| < 1/2 the bottom
term dominates and |1-z| ∈ (1/2, 3/2). So, with constants depending only on a, b:
 log|σ_v(x_e)| = (J+L)A_v + O(1) if A_v > log 2, = JA_v + O(1) if A_v < -log 2; likewise = (K+L')B_v + O(1) or KB_v + O(1).
At v_0: JA_0 = KB_0 + O(1). If some v has A_v > 0 > B_v, then (J+L)A_v + K|B_v| = O(1); if A_v < 0 < B_v, then J|A_v| + (K+L')B_v = O(1);
in both cases J is bounded. Otherwise every place has A_v, B_v of the same sign. A place with both negative gives JA_v = KB_v + O(1), which
together with v_0 bounds J unless B_v/A_v = B_0/A_0 = 1/θ. Two places with both positive and different ratios B_v/A_v bound J+L, hence J.
So if Lev is infinite, B_v = A_v/θ at all negative places and B_v = rA_v at all positive places, with one r. From Σn_vA_v = Σn_vB_v = 0,
(1/θ - r)Σ_{neg}n_vA_v = 0, and Σ_{neg}n_vA_v ≤ A_0 < 0, so r = 1/θ and l(b) = θ^{-1}l(a), l(u) := (n_v log|σ_v(u)|)_v. By Dirichlet's unit
theorem l(units) is a lattice; its intersection with the line R·l(a) (l(a) ≠ 0) is Zw for some w, so l(b)/l(a) ∈ Q, contradicting θ ∉ Q. ∎
*Example.* In Z[e], e = 2cos(2π/7), the units w = 2 - e², v = e² - 1 have conjugates (0.445, 1.802, -1.247) and (0.555, -0.802, 2.247);
w⁴, v⁴ are dominated, and (a,b) = (w⁴, v⁴) = (0.039, 0.095), s = 0.51, has only finitely many levels with exact coincidences. (The pairs of [C1],
Section 6, are not dominated: they have conjugates such as 1.247 and 0.802.)

**Remark 3.1.** [proved] Let trdeg Q(a,b) = 1 (θ ∉ Q) and suppose that Γ(Q̄) contains a dominated pair of units (a', b') (no condition on
size or reality). Then Lev(a,b) is finite: every exact coincidence of (a,b) is one of (a',b') (Proposition V(iv)), and the proof of Proposition W
applies to (a',b') at all its archimedean places, with the relation |K/J - θ| ≤ C/J of (a,b) in place of the place v_0; it gives l(b') = θ^{-1}l(a').
*Numerical check.* code/exact_search.py, (a,b) = (w⁴, v⁴), levels ≤ 30, ≤ 2+2 digit changes within 30 positions: no exact coincidence. [numerical]

## 4. Answer to item 4 of the note
For the packing measure only infinitely many LEVELS with exact coincidences could matter (Section 1). They are impossible for algebraically
independent pairs, for algebraic pairs with a separating finite place or with a common zero (Proposition V), for trdeg-1 pairs whose Zariski
curve has such a point, for integer bases ([C1] 3.4) and for dominated units (Proposition W). Open: R*-pairs with a conjugate of absolute value
in [1/2, 2] (for instance units whose conjugates allow cancellations, as for bases near the golden ratio). [C1] Section 6: none found for eight
such cubic unit pairs. So exact coincidences are, as far as we can see, not the mechanism; way (B) would need non-exact near-coincidences.
