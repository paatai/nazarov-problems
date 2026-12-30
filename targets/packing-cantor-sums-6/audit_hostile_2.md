Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6, second part), hostile audit of `n191_2_audit_version.md`

Text audited: `EX/n191_2_audit_version.md`, md5 68720242cff0361407448eaee5f1cd8c (checked; identical with constructor_2.md). Claims 1-7 are numbered as in blind_statements_2.md. Earlier texts: part 1 (audited in `n191_audit_hostile.md`) and [P5] = targets/packing-cantor-sums-5/constructor_A.md.
Started 2026-12-30 07:32 PST. No blind reconstruction file and no other audit report was opened.

## Verdict table

**Overall: VALID WITH FIXES. The structural claims 1-6 are correct. Claim 7 is correct as a statement on removing levels, not as "do not affect positivity". The text does not prove P^s(C_a+C_b) > 0 for any pair; it gives a weaker sufficient condition.**

| item | verdict | remark |
|---|---|---|
| Claim 1 (algebraically independent: no exact coincidence) | VALID | for λ = 1, as stated |
| Claim 2 (separating finite places: none) | VALID | digits 0, ±1 have valuation 0 or infinity at every place |
| Claim 3 (common zero at a finite place: Lev finite) | VALID | |
| Claim 4 (specialization, trdeg 1) | VALID | say a'b' != 0 for the hypothesis of Claim 3 (issue 2) |
| Claim 5 (Prop. W, dominated units: Lev finite) | VALID | |
| Claim 6 (Remark 3.1) | VALID | |
| Claim 7, Section 1: a fixed finite set of levels can be removed | VALID | correct use of Theorem P |
| Claim 7, "do not affect positivity"; Section 1, "matter only if they occur at infinitely many levels" | NOT PROVED | issue 1; correct form given |
| class R*, example (w⁴, v⁴), Section 4 | VALID | open class should also name trdeg 1 (issue 3) |
| additions of the auditor: Proposition F (trdeg 1 on the curve); all λ > 0 | proved in Section 4 | contains Claim 4 at (0,0); Lev_λ finite for every λ |

## 1. The valuation arguments (Claims 1-4)

Notation: e = (J,K,c), J, K >= 0, A(x) = (1-x) sum_{i=0}^{L} ε_i x^i, B(y) = (1-y) sum_{j=0}^{L'} ε'_j y^j; e is exact iff a^J A(a) = b^K B(b). A and B have integer coefficients, constant term 1 and leading coefficient ±1.

**Are the digit differences bounded at all places?** Yes, and this is the reason why the argument works. The digits are 0 or ±1: every nonzero digit has valuation 0 at every finite place and absolute value 1 at every archimedean place. The factor 1-a is harmless where it is used: v(1-a) = v(a) if v(a) < 0, v(1-a) = 0 if v(a) > 0. If v(a) = 0, then v(1-a) can be > 0 (for example a = 1/6 at 5), but in that case the text uses only that the side is integral.

| step | what I checked | result |
|---|---|---|
| Claim 1 | F_e = x^J A(x)-y^K B(y) is a non-constant polynomial in x minus a non-constant polynomial in y, so F_e != 0; algebraic independence is then contradicted | ok |
| Claim 2, one place | v(a) < 0: the terms ε_i a^{J+i} with ε_i != 0 have different valuations, the smallest one at i = L, so the a-side has valuation (J+L+1)v(a) < 0; v(b) >= 0 and K >= 0: the b-side is integral. Contradiction | ok |
| Claim 2, two places | linear system for (J+L+1, K+L'+1) with non-zero determinant, so J+L+1 = 0, impossible for J, L >= 0 | ok |
| Claim 3 | v(a), v(b) > 0: J v(a) = K v(b), so K/J is a fixed rational number r; λ_{JK} = U_c/V_c lies in a compact set, so |K-θJ| <= C and J <= C/|r-θ| | ok; r != θ because θ is irrational |
| Claim 4, identity | the ideal of (a,b) over Q is prime and contains F_e, so F_e = 0 on Γ; this holds on all Q̄-components of Γ, also if Γ is reducible over Q̄ | ok |
| Claim 4, hypothesis of Claim 2 | the proof of Claim 2 uses only the equation and J, K >= 0, not 0 < a, b < 1/2 and not θ; zero coordinates do no harm (v(0) = infinity) | ok |
| Claim 4, hypothesis of Claim 3 | J v(a') = K v(b') for every exact coincidence of (a,b), and |K-θJ| <= C with the θ of the ORIGINAL pair; so J is bounded | ok if a'b' != 0; at the point (0,0) the equation is empty for J, K >= 1 (issue 2) |

**Claims 1-4: VALID** (Claim 4 with the reading a'b' != 0 in the hypothesis of Claim 3, or with the addition in Section 4, which covers (0,0) as well).
The class R* is stated correctly: the excluded pairs of signs are (−,0), (−,+), (0,−), (+,−) (Claim 2) and (+,+) (Claim 3), and all (−,−) places must have the same ratio (Claim 2). Units are in R*, reciprocals of integers with irrational θ are not (if the prime supports are equal and all ratios agree, γ is a rational power of β, so θ is rational). The pair (1/10, 19/100) of my report on part 1 is in R* ((−,−) at 2 and 5 with ratio 2, (0,+) at 19) and has an exact coincidence at level 0; so R* cannot be replaced by "units".

## 2. Units: Claims 5 and 6 (Proposition W, Remark 3.1)

Write z = σ_v(a), A_v = log|z|, B_v = log|σ_v(b)|; dominance means |A_v|, |B_v| > log 2 at every archimedean place, complex ones included.

| step | what I checked | result |
|---|---|---|
| |z| > 2: top term | sum_{i<L} |z|^{J+i} < |z|^{J+L}/(|z|-1) < |z|^{J+L}, so |sum| lies between |z|^{J+L}(|z|-2)/(|z|-1) and |z|^{J+L}|z|/(|z|-1); |1-z| between |z|-1 and |z|+1. So log|x_e| = (J+L)A_v+O(1) | ok; the constant depends on the distance of |z| to 2, not on J, L |
| |z| < 1/2: bottom term | |sum_{i>=1} ε_i z^i| <= |z|/(1-|z|) < 1, |1-z| > 1/2: log|x_e| = JA_v+O(1) | ok |
| mixed signs | A_v > 0 > B_v: (J+L)A_v+K|B_v| = O(1); A_v < 0 < B_v: J|A_v|+(K+L')B_v = O(1): J is bounded | ok |
| negative places | with v_0: two equations for (J,K), determinant A_vB_0-A_0B_v; bounded unless B_v/A_v = 1/θ | ok |
| positive places | two places with different ratios bound (J+L, K+L'), hence J | ok |
| sum over all places | sum n_vA_v = sum n_vB_v = 0; the negative places contain v_0, so sum_{neg} n_vA_v < 0; hence r = 1/θ and l(b) = l(a)/θ | ok |
| Dirichlet | l(a) != 0; the unit lattice meets the line R l(a) in a cyclic group, so l(b)/l(a) is rational: contradiction | ok |
| Claim 6 | every exact coincidence of (a,b) is one of (a',b') (Claim 4). In place of v_0 the relation K = θJ+O(1) of the original pair is used. Dominance gives A_v != 0 at all places, so sum n_vA_v = 0 forces a negative place; the rest is unchanged and gives l(b') = l(a')/θ with θ = θ(a,b) | ok; no condition on the size of a', b' is needed |

**Claims 5 and 6: VALID** (stated for λ = 1; Section 4 extends the finiteness to every λ > 0).

**Example.** Recomputed: conjugates of w⁴ are 0.0392, 10.543, 2.418 and of v⁴ 0.0949, 0.4136, 25.49, so the pair is dominated; w, v are independent (their log vectors are not proportional), s = 0.508, θ = 1.3748. The search of Remark 3.1 was repeated with the same program and the same ranges: no exact coincidence. The eight pairs of part 1, Section 6 are correctly called not dominated.

**What the result does not cover.** The unit pair of degree 11 of my report on part 1 (s = 0.747, conjugates with absolute values 1.104, 0.926, 0.932, 1.193, 1.716, 1.970) is in R*, is not dominated, and has exact coincidences at the levels 0, 1, 2, 3. So in the open class one has to expect levels with exact coincidences; whether infinitely many can occur is open, as the text says.

## 3. Removing finitely many levels (Section 1, Claim 7) and what follows for P^s

**What is proved.** Theorem P of [P5], and its published form (criterion with a set H(n) of at most H indices, paper packing-cantor-sums-exceptional), allow an arbitrary set H(n) of bounded size for infinitely many n. On the event w_J = w'_K (J in H(n), K in KK(J)), of probability >= 2^{-H N_1}, Lemma 1 gives no birth at these levels, whatever coincidences they carry. So a fixed finite set, in particular a finite Lev(a,b), may be removed. **This use of Theorem P is correct**, and the number and the weights of the coincidences at these levels play no role.

**What is not proved.** "Exact coincidences matter for the packing measure only if they occur at infinitely many levels" (Section 1), "do not affect positivity" (Claim 7).
(a) Positivity does not follow from these claims for any pair. Theorem P needs in addition that the sum over the OTHER levels is bounded for infinitely many n.
(b) An exact coincidence at (J_e,K_e) forces near-coincidences at other levels, which in general are not in Lev and then are not removed. If a^P = (1+ε)b^Q, then at (J_e+P,K_e+Q) the same configuration satisfies |U_c-λ_{JK}V_c| = U_c|ε|/(1+ε): a near-coincidence of the same weight and of depth about log(1/|ε|)/log(1/a). Part 1 itself says this in 3.2 and in remark (ii) to Step 1; that these levels are harmless at suitable scales is tagged [heuristic] there.

**Corrected Claim 7.** *Let a, b < 1/3, s < 1, θ irrational, λ > 0, c_0 > 0, ρ > 0, and let the set Lev_λ(a,b) of levels with an exact coincidence a^J U_c = λ b^K V_c be finite. If liminf_k q_k^{-1} sum_{q_k<n<=2q_k} sum_{J<n-c_0 log q_k, J not in Lev_λ(a,b)} Non_ρ(J,n-J) < infinity (q_k the convergent denominators of θ), then P^s(C_a+λC_b) > 0.* Proof: part 1, Corollary G'' (in the form G* of my report on part 1), with H(n) = ({J < J_λ} ∪ Lev_λ(a,b)) ∩ [0,n-c_1). In this condition all remaining near-coincidences are non-exact, and those produced by exact ones at other levels are included.

**So P^s(C_a+λC_b) > 0 does not follow from Claims 1-7, for any pair or any λ. What follows is a weaker sufficient condition (for every λ > 0, by the extension in Section 4).** Finite Lev removes one obstacle; the deep non-exact near-coincidences with few digits, the obstacle of [P5], remain.

*A concrete use.* If exactly one of a, b is algebraic, there is no exact coincidence (an integer polynomial in the transcendental one, of positive degree, would be algebraic); this is the case trdeg 1 with one constant coordinate. So the example of the sheet, a = 1/8, b = 8^{-(1+√5)/2} (transcendental by Gelfond-Schneider), has no exact coincidences at all, and the whole question for this pair concerns non-exact near-coincidences.

## 4. Addition of the auditor: transcendence degree 1 directly on the curve

Claim 4 has to find an algebraic point on Γ. One can also use the places of the function field. This covers the point (0,0) and gives more.

**Proposition F.** Let 0 < a, b < 1/2, λ = 1, θ irrational, trdeg Q(a,b) = 1. Let X be the smooth projective curve over Q̄ belonging to a Q̄-component of Γ; a, b are functions on X. (1) If at some point of X exactly one of a, b has a pole, or if at two points both have poles and the ratios v_P(b)/v_P(a) differ, there is no exact coincidence. (2) If a has a zero P at which b(P) is not a root of unity (b(P) = 0 or infinity included), or b has a zero P at which a(P) is not a root of unity, then Lev(a,b) is finite.

*Proof.* F_e = 0 holds on X. Nonzero digits are constants of valuation 0, so (1) and the case of a common zero are the proofs of Claims 2 and 3 with v_P in place of v. By (1) we may assume that a and b are not constant (a constant one has no pole, the other one has). Let v_P(a) > 0 and b(P) = β, β != 0 and finite. Then J v_P(a) = v_P(B(b)) = m v_P(b-β), where m is the multiplicity of β as a zero of B. If m >= 1, Gauss's lemma shows that the m-th power of the primitive minimal polynomial of β divides B in Z[y]. B has leading coefficient ±1 and constant term 1, so β is a unit. If β is not a root of unity, then by Kronecker's theorem, and because the product of the conjugates is ±1, some conjugate β' has |β'| < 1; it is a zero of B of the same multiplicity m. For |z| < 1 we have |B(z)| <= 2/(1-|z|), and B(0) = 1. Jensen's formula on |z| = r = (1+|β'|)/2 gives m log(r/|β'|) <= log(2/(1-r)). So m <= C(β), and J <= C(β)v_P(b-β)/v_P(a). At a zero of b the same argument bounds K, hence J, since |K-θJ| <= C. Zeros and poles are finitely many. QED

So for trdeg 1, infinitely many levels are possible only if a and b have the same poles with one ratio, b is a root of unity at every zero of a, and a is a root of unity at every zero of b. This is a finite check on the curve. Example: on b = a+a²-a³ both conditions of (2) hold (common zero a = 0; b = 0 at a = (1-√5)/2), so Lev is finite for every transcendental a on this curve.

**Every λ > 0.** *In all cases of Claims 1-6, and in both cases of Proposition F, Lev_λ(a,b) is finite for every λ > 0; in the case of Claim 1 there is at most one exact coincidence.* Proof. Let e_0 = (J_0,K_0,c_0) be an exact coincidence; then λ = a^{J_0}A_0(a)/(b^{K_0}B_0(b)) lies in Q(a,b), λ != 0.
- Claim 1: a second coincidence gives x^J A(x)·y^{K_0}B_0(y) = x^{J_0}A_0(x)·y^K B(y) as polynomials. The variables separate, so both quotients are one constant; comparing at x = 0 gives J = J_0 and A = A_0, in the same way K = K_0 and B = B_0.
- Claims 2, 3, 5: the same proofs with the fixed numbers v(λ), log|σ_v(λ)| on the right side. For instance v(a) < 0 <= v(b) gives (J+L+1)|v(a)| <= -v(λ); v(b) < 0 <= v(a) bounds K, and then J, because K = θJ+O(1); the two-place system has at most one solution; in Claim 5 only the O(1) terms change.
- Claims 4 and 6: λ is a rational function on Γ. Under the hypothesis of Claim 3 (a'b' != 0), of the second part of Claim 2, or of Claim 6, the numbers a', b', A_0(a'), B_0(b') are != 0 automatically, because the estimates of the proofs give finite valuations or logarithms. So λ(a',b') is finite and != 0, and the proofs go through. In the first part of Claim 2 this is guaranteed for one side only. But that hypothesis concerns a single place v and holds on a v-adic neighbourhood of (a',b') in Γ; this contains infinitely many algebraic points, and λ has finitely many zeros and poles.
- Proposition F: the same with v_P(λ). QED

## 5. Issues and fixes

1. **To be fixed** (Section 1, Claim 7, first sentence of Section 4, also MAIN_READY_2.txt): "matter only if they occur at infinitely many levels", "do not affect positivity". *Replacement:* "Let Lev(a,b) be finite. In Theorem P and in Corollary G'' all levels of Lev(a,b) may be left out, whatever the number and the weights of their coincidences. Positivity then follows if the remaining near-coincidences, none of which is exact, satisfy the condition of Corollary G''; those which an exact coincidence produces at other levels (part 1, 3.2) are among them." The tag [proved] is correct for this text.
2. **Cosmetic** (V(iv), Claim 4): in the hypothesis of (iii) the point must have a'b' != 0; at (0,0) the equation is empty for J, K >= 1. The statement is true there as well, by Proposition F.
3. **Cosmetic** (Section 4, "Open"): add the trdeg-1 pairs whose curve has no point as in Claim 4 or 6; by Proposition F only curves with common poles of one ratio and with roots of unity at the zeros are left. The remark "none found for eight cubic unit pairs" should mention that other units do have several levels (the pair of degree 11: levels 0 to 3).
4. **Cosmetic:** the statements "no exact coincidence" (Claims 1, 2, 4) hold for λ = 1 only: for every pair, every J, K and every finite c, λ = a^J U_c/(b^K V_c) gives an exact coincidence at (J,K). "Lev finite" is true for every λ > 0 in all cases (Section 4). As item (13) of the sheet is stated for every λ > 0, this form is the useful one.

No fatal issue; no proof changes.

## 6. Answer to the question of the sheet; novelty; is it worth a paragraph?

(1) *The question.* Not answered. The result removes one possible obstacle, exact coincidences at infinitely many levels, for the classes named; the deep non-exact near-coincidences with few nonzero digits are untouched. Whether a pair of R* can have infinitely many levels is open; so is the question whether this would give zero packing measure.

(2) *Novelty and credit.* Elementary: valuations, Dirichlet's unit theorem, and (Proposition F) Gauss's lemma and Jensen's formula. In a short search I found nothing on this question. The nearest papers treat one digit sequence that represents the same number in two bases (Komornik-Pethö, Publ. Math. Debrecen 2014; Hare-Sidorov, arXiv:1410.4101); I read only their abstracts.

(3) *Sheet.* Two sentences, added to the paragraph proposed in my report on part 1, are enough: "For λ = 1 there is no exact coincidence at all if a and b are algebraically independent or if exactly one of them is algebraic, for instance for a = 1/8, b = 8^{-(1+√5)/2}; the same holds if a and b are algebraic and some prime ideal has a negative exponent in exactly one of them. (For C_a+λC_b with any λ > 0 there are then exact coincidences for finitely many j at most.) If a and b are units all of whose conjugates have absolute value outside [1/2, 2], exact coincidences occur for finitely many j only." The remark on the example is useful, because this is the pair named under "Still open".

Not checked: the literature beyond a short search.
