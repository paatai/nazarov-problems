Curated by Paata Ivanisvili

# Note: Theorem 1.2 of the paper for 7 ≤ d ≤ 20 without the additional hypothesis

Written during paper audit 1, Tuesday 22 December 2026, PT. **One author, computer-assisted, checked by nobody else.** It is not part of `fixes.diff` or `optional.diff`. Notation and numbers of lemmas are those of `main.tex`; "(3.3)" is the inequality (3.3) there.

> **Theorem E.** Let 3 ≤ d ≤ 20, and let K ⊂ ℝ^d be a convex body with o ∈ int K. If all sections of K by hyperplanes through o have the same volume and all projections of K on hyperplanes have the same volume, then K is a ball with centre o.

For d ≤ 6 this is Theorem 1.2(a). Let 6 ≤ n = d−1 ≤ 19 and p = n, and suppose ρ_K ≢ 1 (normalized as in the paper). As in Sections 5.3 and 5.4 it is enough to find, for every possible Q > 1, a contradiction between an upper and a lower bound of 2ϱ − 2. New are a better lower bound for r_0 (Step 2) and a better upper bound for 2ϱ (Step 1).

## Case 1: (n+1)q ≥ 1

Let c = (n+1)q − 1 = n − (n+1)η ≥ 0 and ζ = c/n = 1 − η − η/n.

**Step 1 (upper bound).** By (3.3) with c replaced by η, σ({F > τ}) ≤ σ({ηψ > τ}) for all τ ≥ 0, where −Δψ = n in an open half-sphere S₊, ψ = 0 on ∂S₊. In the proof of Lemma 3.2 this gives ∫_ΩΨ(F) ≤ ∫_{S₊}Ψ(ηψ) ≤ ½ωΨ(λ_nη) (Jensen; λ_n is the mean value of ψ over S₊). Hence

  2ϱ − 2 ≤ η log(2 − e^{−nλ_nη}) ≤ nη².                      (E1)

(λ_n < 1; see Remark 7.1 of the paper.)

**Step 2 (lower bound for r_0).** *Let c > 0. Then*

  max F ≤ U_1(η) := h(ηζ)/(2ζ),  h(p) = −e_1 log e_1 − e_2 log e_2 with e_1 + e_2 = 1, e_1e_2 = p.                (E2)

*Proof.* (a) *The gradient term.* In the proof of Lemma 2.3 we had −ΔF ≤ n + x − nq(1+x)^{(n+1)/n}, x = |∇F|². By Bernoulli's inequality

  −ΔF + c|∇F|² ≤ nη  almost everywhere in Ω.                    (E3)

So w = (1 − e^{−cF})/c, which is of class C^{1,1}, positive in Ω and 0 on ∂Ω, satisfies −Δw = e^{−cF}(−ΔF + c|∇F|²) ≤ nη(1 − cw) almost everywhere in Ω.

(b) *A radial supersolution.* Let s ∈ [0,π/2] be the distance from ∂S₊, T = tan s, P = 4ηζ, R = (T²+P)^{1/2}, g = (R − T)/(2ζ) and G(s) = ∫_0^s g. Then ζg² + Tg = η. Differentiation gives −g′ = (1+T²)g/R. As Δ = ∂_s² − (n−1)T∂_s for functions of s,

  −ΔG + c|∇G|² = −g′ + (n−1)Tg + nζg² = nη + (g/R)(1 + T² − TR) ≥ nη,

because TR ≤ T² + P/2 and P = 4ηζ ≤ (η+ζ)² < 1. As a function of the distance ϑ = π/2 − s from the centre e of S₊, g = 2η tan ϑ/(1 + (1 + P tan²ϑ)^{1/2}) is odd and analytic near 0; so G is smooth at e. Therefore v = (1 − e^{−cG})/c satisfies −Δv ≥ nη(1 − cv) in S₊, v = 0 on ∂S₊, and v decreases with ϑ.

(c) *Comparison: max w ≤ v(e).* For 0 ≤ m ≤ M := σ(Ω) ≤ ω/2 let w*(m) be the decreasing rearrangement of w|_Ω, v*(m) the value of v on the boundary of the cap of measure m with centre e, P(m) the measure of this boundary, and W(m) = ∫_0^m w*, Y(m) = ∫_0^m v*. For almost every τ ∈ (0, max w), with u(τ) = σ({w > τ}), the coarea formula, the Cauchy–Schwarz inequality and the isoperimetric inequality give, as in Lemma 3.1,

  P(u)² ≤ −u′(τ) ∫_{w>τ}(−Δw) ≤ −u′(τ) nη (u − cW(u)).

So w* is locally Lipschitz on (0,M] and −w*′(m) ≤ nη(m − cW(m))/P(m)² almost everywhere. For v the same computation gives −v*′(m) ≥ nη(m − cY(m))/P(m)². Hence Z = W − Y satisfies Z″ ≥ (ncη/P²)Z almost everywhere on (0,M), Z(0) = 0, and Z′(M) = w*(M) − v*(M) = −v*(M) ≤ 0. Suppose that Z has a positive maximum, at m_0 ∈ (0,M]. Then Z′(m_0) ≤ 0, and Z″ > 0 almost everywhere in a left neighbourhood of m_0, since Z > 0 there. So Z′ < 0 in a left neighbourhood, and Z is larger than Z(m_0) there, a contradiction. So W ≤ Y; we divide by m and let m → 0: max w ≤ v(e). As F ↦ (1 − e^{−cF})/c is increasing, max F ≤ G(π/2).

(d) *The integral.* Let J(P) = ∫_0^{π/2}((tan²s + P)^{1/2} − tan s)ds for 0 < P ≤ 1, so that G(π/2) = J(4ηζ)/(2ζ). J(1) = ∫(sec s − tan s)ds = log 2, and with r = (1−P)^{1/2}

  J′(P) = ½∫_0^∞ du/((1+u²)(u²+P)^{1/2}) = artanh(r)/(2r).

The function log 2 − ½(1+r)log(1+r) − ½(1−r)log(1−r) has the same derivative (d/dr of it is −artanh r, and dP = −2r dr) and the same value at P = 1. It is h(P/4), with e_{1,2} = (1±r)/2. ∎

By Lemma 3.1(a) also max F ≤ γ_nη. Let U = min(γ_nη, U_1) (U = γ_nη if c = 0) and D_0 = e^{−nU}. So D = r_0^n ≥ D_0. *Both functions in the minimum are increasing in η*: for fixed s, g is the positive solution of ζg² + Tg = η, and ζ decreases if η increases.

**Step 3 (condition (5.2)).** If e^{nγ_nη} ≤ 2, then (5.2) holds for k_1 = k_0 by Case 1 of Lemma 5.2, which is proved there for all n ≥ 2, and k_0 ≤ D/(2−D). If e^{nγ_nη} > 2, let k_1 = D_0/(2−D_0) ≤ D/(2−D). The program verifies (5.5), M(M−n)k_1 ≥ (1+1/n)², for all η ∈ [log 2/(nγ_n), n/(n+1)] and n = 6,…,19 (least quotient of the two sides 1.7). So Lemma 5.1 gives in both cases

  2ϱ − 2 ≥ D(Q − 1 − nη) ≥ D_0(Q − 1 − nη).                    (E4)

**Step 4 (contradiction).** *Small η:* if e^{−nγ_nη}(n+1)/2 > 1, then D_0(Q−1−nη) > e^{−nγ_nη}·½n(n+1)η² > nη², against (E1). *The other η ≤ n/(n+1):* the program verifies

  D_0(Q − 1 − nη) > η log(2 − e^{−nλ_nη}),                       (E5)

against (E1) and (E4).

## Case 2: (n+1)q < 1

Now Q > (n+1)^n and ϱ ≤ 2, as in Section 5.4. *Claim: D(Q−1−n) > 2.* As in the paper, D(Q−1−n) ≥ f_n(Q) = (Q−1−n)exp(−γ_n(n−1+Q/(n+1)^{n+1})), and f_n first increases and then decreases. The program finds Q_1 = K(n+1)^{n+1} (K between 3.1 and 10) with f_n > 2.05 at both ends of [(n+1)^n, Q_1]. For Q ≥ Q_1 it is enough that r_0 > t, where t^n(Q_1−1−n) = 2.05. The proof of Lemma 5.3(b) with an arbitrary y ∈ (t,1) in place of 2/5 gives

  (1−y²)^{n/2}(2 − (r_0/y)^n) ≤ ϱ ≤ 1 + (β_{n−1}/β_n)2^{(n−1)/n}r_0,

and r_0 ≤ t is excluded because the opposite strict inequality holds for r_0 = t and a suitable y (left side decreasing, right side increasing in r_0; margins ≥ 0.6). This proves the claim. With k_1 = D/(2−D) we have M ≥ Q for k = k_1, so M(M−n)k_1 ≥ ½Q·D(Q−n) > (n+1)^n > (1+1/n)², and Lemma 5.1 gives 2ϱ − 2 ≥ D(Q−1−nη) > 2, which contradicts ϱ ≤ 2. ∎

## The program

`check_d20.py` (interval arithmetic, 25 digits; output `check_d20_output.txt`; running time some seconds). γ_n is exact: I_n = γ_n/n satisfies (n−1)I_n = (n−3)I_{n−2} + 1/(n−2), I_2 = log 2, I_3 = ½ (integrate the derivative of V_{n−2}cos t/sin^{n−2}t, where V_n(t) = ∫_0^t sin^{n−1}). For λ_n = (n/V_n(π/2))∫V_n²/sin^{n−1} an upper Riemann sum is used; V_n/sin^{n−1} is increasing, because V_n ≤ sin^n t/(n cos t). On an interval [x,y] of η the inequality (E5), divided by η², is checked with D_0 at y, (Q−1−nη)/η² at x and log(2−e^{−nλη})/η at x; all three are monotone. The number of intervals is between 15 (n = 6) and 213 (n = 19).

*Control:* for n = 20, 21 the program stops, near η = 0.24 and 0.21. The least quotient of the two sides of (E5) is 2.32 for n = 6, 1.95 for n = 10, 1.38 for n = 15, 1.01 for n = 19 and 0.93 for n = 20 (floating point).

*Test of Step 2* (`check_d20_radial.py`, floating point): for n = 6,…,19 and 60 values of η the exact radial solution on the half-sphere, computed in two ways, is below the bound (E2).

## Remarks

1. With the exact radial solution in Step 2 in place of the supersolution (its value at the centre is a quotient of Gamma functions, by Gauss's second summation theorem) the two bounds contradict each other in floating point up to n = 22, that is, d = 23.
2. For large d this method fails for η between about 2/n and 0.45: the supersolution has max F ≈ h(η(1−η))/(2(1−η)), which is larger than log(1/(1−η)) for η < ½, so D_0Q → 0. The extremal quantity Q may then belong to a very deep point of small measure. I have no proof for large d and no example.
3. For d = 7 there is a proof without a computer: `optional.diff`.
