Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6), second file: which pairs can have exact coincidences at infinitely many levels

Started Wed 30 Dec 2026, 07:00 PT, after the "Correction and additions" of the coordinator's note (item 4: is there a pair whose exact
coincidences have infinite total weight?). constructor_1.md is cited as [C1]. λ = 1 throughout; levels J ≥ 0, K ≥ 0 (digit positions).

**Status: Proposition V, Proposition W, Remark 3.1, Section 1: [proved], hostile audit VALID WITH FIXES, blind reconstruction PROVED (level 1). The printed question is still not decided. Version 2 with the fixes (list at the end); audited version: `constructor_2_audited.md`, md5 68720242cff0361407448eaee5f1cd8c.** The statements "no exact coincidence" hold for λ = 1 only; for other λ see Section 5.

## 1. Only the number of LEVELS matters
[proved] Theorem P of [P5] removes any fixed finite set H of levels at the cost of the event {w_J = w'_K for J ∈ H, K ∈ KK(J)}, of probability
≥ 2^{-|H|N_1}, whatever the number and the weights of the coincidences at these levels. The relevant quantity is the set Lev(a,b) of levels J carrying an exact coincidence, not the
total weight W. *Let Lev(a,b) be finite. In Theorem P and in Corollaries G'', G* of [C1] all levels of Lev(a,b) may be left out, whatever the number and the weights of their
coincidences. Positivity then follows if the remaining near-coincidences, none of which is exact, satisfy the condition of Corollary G'' or G\*; those which an exact
coincidence produces at other levels ([C1], 3.2) are among them.* Theorem P is only a sufficient condition, and positivity does not follow from the finiteness of Lev(a,b) for any pair.
*Corrected Claim 7.* Let a, b < 1/3, s < 1, θ ∉ Q, c_0 > 0, ρ > 0, and let Lev(a,b) be finite. If liminf_k q_k^{-1} Σ_{q_k<n≤2q_k} Σ_{J<n−c_0 log q_k, J∉Lev(a,b)} Non_ρ(J, n−J) < ∞ (q_k the denominators of the convergents of θ), then P^s(C_a+C_b) > 0. *Proof.* Corollary G\* of [C1] with 𝓛 = Lev(a,b). ∎

## 2. Valuations

**Proposition V.** [proved] Let 0 < a, b < 1/2, log a/log b ∉ Q.
(i) If a, b are algebraically independent, there is no exact coincidence.
(ii) Let a, b be algebraic and F = Q(a,b). If some finite place v of F has v(a) < 0 ≤ v(b) or v(b) < 0 ≤ v(a), there is no exact coincidence.
If two finite places v, w have v(a), v(b), w(a), w(b) < 0 and v(a)w(b) ≠ w(a)v(b), there is no exact coincidence.
(iii) If a, b are algebraic and some finite place v has v(a) > 0 and v(b) > 0, then Lev(a,b) is finite.
(iv) If trdeg Q(a,b) = 1, let Γ be the Zariski closure of (a,b) over Q. Every exact coincidence of (a,b) is an exact coincidence of every
point (a',b') ∈ Γ(Q̄) (same (J,K,c)). Hence if some (a',b') ∈ Γ(Q̄) satisfies the hypothesis of (ii), (a,b) has no exact coincidence, and if
some (a',b') ∈ Γ(Q̄) with a'b' ≠ 0 satisfies the hypothesis of (iii), Lev(a,b) is finite. (For the point (0,0) see Proposition F below.)
*Proof.* An exact coincidence is F_e(a,b) = 0 with F_e(x,y) = (1-x)Σ_{i=0}^{L}ε_ix^{J+i} − (1-y)Σ_{j=0}^{L'}ε'_jy^{K+j} ∈ Z[x,y], ε_0 = ε'_0 = 1,
ε_L, ε'_{L'} ≠ 0; F_e ≠ 0 as a polynomial. (i) is then immediate, and (iv) holds because F_e vanishes on the Zariski closure of (a,b).
For (ii), (iii) let x_e = the common value of both sides. If v(a) < 0, the terms ε_ia^{J+i} have the distinct valuations (J+i)v(a), so the a-side
has valuation v(1-a) + (J+L)v(a) = (J+L+1)v(a) < 0. If v(a) > 0, the term i = 0 dominates and v(1-a) = 0: valuation Jv(a). If v(b) ≥ 0, every term
of the b-side is integral at v (K ≥ 0), so its valuation is ≥ 0, and = Kv(b) if v(b) > 0. Hence v(a) < 0 ≤ v(b) is impossible. Two places with
negative valuations give (J+L+1)v(a) = (K+L'+1)v(b) and (J+L+1)w(a) = (K+L'+1)w(b), so J+L+1 = 0 if v(a)w(b) ≠ w(a)v(b): impossible.
For (iii), Jv(a) = Kv(b), so K/J = v(a)/v(b) ∈ Q for J ≥ 1; but λ_{JK} ∈ W gives |K log(1/b) − J log(1/a)| ≤ C, i.e. |K/J − θ| ≤ C/J with
θ ∉ Q. So J ≤ C/|v(a)/v(b) − θ|. ∎

**Consequence.** [proved] Lev(a,b) can be infinite only if (a,b) is in the class R*:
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
If exact coincidences occur at finitely many levels only, these levels can be left out of the criterion (Section 1). Infinitely many levels are impossible for algebraically
independent pairs, for algebraic pairs with a separating finite place or with a common zero (Proposition V), for trdeg-1 pairs whose Zariski
curve has such a point, for integer bases ([C1] 3.4) and for dominated units (Proposition W). Open: R*-pairs with a conjugate of absolute value
in [1/2, 2] (for instance units whose conjugates allow cancellations, as for bases near the golden ratio). [C1] Section 6: none found for eight
such cubic unit pairs; but the unit pair of degree 11 in the hostile audit of part 1 has them at the levels 0, 1, 2, 3. Open are also the pairs with trdeg Q(a,b) = 1 that Proposition F leaves:
a and b have the same poles on the curve with one ratio, b is a root of unity at every zero of a, and a at every zero of b. So exact coincidences are, as far as we can see, not the mechanism; way (B) would need non-exact near-coincidences.

## 5. Additions of the hostile auditor [proved; checked by the integrator]
Notation: A(x) = (1−x)Σ_{i=0}^{L}ε_ix^i, B(y) = (1−y)Σ_{j=0}^{L'}ε'_jy^j; a coincidence (J,K,c) is exact if a^J A(a) = b^K B(b).

**One of a, b algebraic, the other not.** Then there is no exact coincidence, because x^J A(x) and y^K B(y) are non-constant polynomials with integer coefficients. Example: a = 1/8, b = 8^{−(1+√5)/2} (b is transcendental by the theorem of Gelfond and Schneider), the pair named under "Still open" on the sheet.

**Proposition F.** Let 0 < a, b < 1/2, λ = 1, θ ∉ Q, trdeg Q(a,b) = 1, and let X be the smooth projective curve over Q̄ that belongs to a Q̄-component of Γ; a, b are functions on X. (1) If at some point of X exactly one of a, b has a pole, or if at two points both have poles and the ratios v_P(b)/v_P(a) differ, there is no exact coincidence. (2) If a has a zero P at which b(P) is not a root of unity (0 and ∞ included), or b has a zero P at which a(P) is not a root of unity, then Lev(a,b) is finite.
*Proof.* a^J A(a) = b^K B(b) holds on X. Non-zero digits are constants of valuation 0. So (1) and the case of a common zero are the proofs of Proposition V (ii), (iii) with v_P in place of v. By (1) we may assume that a, b are not constant. Let v_P(a) > 0 and b(P) = β ≠ 0, ∞. Then Jv_P(a) = v_P(B(b)) = m·v_P(b−β), m the multiplicity of β as a zero of B. If m ≥ 1, by Gauss's lemma the m-th power of the primitive minimal polynomial of β divides B in Z[y]. B has the leading coefficient ±1 and the constant term 1, so β is a unit. If β is not a root of unity, then by Kronecker's theorem, and because the product of the conjugates is ±1, a conjugate β' has |β'| < 1; it is a zero of B of the same multiplicity. For |z| < 1 we have |B(z)| ≤ 2/(1−|z|), and B(0) = 1. Jensen's formula on |z| = r = (1+|β'|)/2 gives m·log(r/|β'|) ≤ log(2/(1−r)). So m ≤ C(β) and J ≤ C(β)v_P(b−β)/v_P(a). At a zero of b the same argument bounds K, hence J, since |K−θJ| ≤ C. There are finitely many zeros and poles. ∎
Example: on b = a+a²−a³ both conditions of (2) hold (common zero a = 0; b = 0 at a = (1−√5)/2), so Lev(a,b) is finite for every transcendental a on this curve.

**Every λ > 0.** Let Lev_λ(a,b) be the set of levels with a^J A(a) = λb^K B(b). *In all cases of Propositions V, W, F and of Remark 3.1 the set Lev_λ(a,b) is finite for every λ > 0; if a, b are algebraically independent, there is at most one exact coincidence.* (The statements "none" are false for some λ: every (J,K,c) is exact for λ = a^J A(a)/(b^K B(b)).)
*Proof.* Let (J_0,K_0,c_0) be exact; then λ = a^{J_0}A_0(a)/(b^{K_0}B_0(b)) ∈ Q(a,b), λ ≠ 0. *Independent a, b:* a second one gives x^J A(x)·y^{K_0}B_0(y) = x^{J_0}A_0(x)·y^K B(y); the variables separate, both quotients are one constant, and the terms of lowest degree give J = J_0, A = A_0, K = K_0, B = B_0. *Proposition V (ii), (iii), Proposition W:* the same proofs with the fixed numbers v(λ), log|σ_v(λ)| on the right side; for instance v(a) < 0 ≤ v(b) gives (J+L+1)|v(a)| ≤ −v(λ), and v(b) < 0 ≤ v(a) bounds K and then J, because K = θJ+O(1). *Proposition V (iv), Remark 3.1:* λ is a rational function on Γ. Where the proofs give finite valuations or logarithms of both sides, λ(a',b') is finite and ≠ 0. In the first part of (ii) this holds for one side only; but this hypothesis holds on a v-adic neighbourhood of (a',b') in Γ, which contains infinitely many algebraic points, and λ has finitely many zeros and poles. *Proposition F:* the same with v_P(λ). ∎

## Fixes of version 2 (numbers of the hostile audit of part 2)
1: Section 1, Consequence in Section 2, Section 4; corrected Claim 7. 2: Proposition V (iv), a'b' ≠ 0. 3: Section 4, what is open. 4: λ = 1, see Section 5. No proof was changed.
