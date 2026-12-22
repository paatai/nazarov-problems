Curated by Paata Ivanisvili

# Hostile audit A, second part: `constructor_A3.md` (N078)

Audited text: `constructor_A3.md`, md5 e11f1dbbe5c6346cc94d49d8d38795a8 (Lemmas 18, 20, 21, Proposition 19, Theorems 6, 7, Corollaries 8, 9). The first part is `audit_hostile_A.md` (Theorems 1–4, Corollary 5); the accepted text for the sheet is in Section 7 there and covers both parts. I also read `NOTE_completeness.md` and the two notes added to `constructor_A2.md` (md5 now cab6ffb83d6a4b0901726359442f5d3f; the lines I had audited are unchanged). No `blind_*` file was opened. 22 December 2026, Pacific time.

Notation: 𝖥(w) = log E exp(−∫wŪ dA) for w ≥ 0; g = Δh; A_+ = ess sup(−g); P_+(θ) = ∫p(θg/2π)dA; χ(x) = x log(2+x).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 18 (a) increasing differences, (b) positive and negative part | **VALID** |
| Proposition 19 (weights 0 ≤ w ≤ β < 2/π) | **VALID** |
| Lemmas 20, 21 (unbounded positive weights in L log L) | **VALID** |
| **Short proof of the upper bound in Theorem 2** | **RIGHT. It can be the proof in the paper.** See Section 2 |
| Theorem 6 (bounded h; (A) is necessary and sufficient for the speed r²) | **VALID** |
| Theorem 7 (p−p_G is convex) | **VALID** |
| Corollary 8 (J_+ ∈ C¹, explicit bounds) | **VALID** |
| Corollary 9 (one formula for all t) | **VALID**; the quoted facts are on record in the form in which they are used |
| Novelty | new as far as I can tell; Lemma 18(b) for finite systems is a known type of inequality (Section 6) |
| Status of N078 | **solved** (Section 5) |

No error found. Required fixes: G1–G3 in Section 4, all small.

## 2. The short proof of the upper bound

**It is right, complete and not circular.** For h ∈ C²_0 and 0 < θ < θ_c = 2/(πA_+) it consists of three steps.
1. Lemma 18(b) with b = θ(g_r)_+, w = θ(g_r)_−: E e^{θX_r} ≤ E e^{θ∫(g_r)_+Ū}·E e^{−θ∫(g_r)_−Ū}.
2. Positive part: Ū ≤ ψ̄_ε(F̂), Proposition 7(b) with the weights w_1 = θ(g_r)_+, w_2 = 0, and p_ε ≤ p+s(δ+½C_δ²ε²) (formula (6.2)). The limit superior of r^{−2} log is ≤ ∫p(θg_+)dA. *Lemmas 20 and 21 are not needed for h ∈ C²_0*; they serve unbounded g_+ only.
3. Negative part: Proposition 19. It uses Lemma 18(a), Lemma 4 and Theorem 1(c).

What it uses from `constructor_A.md`: Lemmas 1–6, Proposition 7, Theorem 1, (6.2). It does not use Theorem 2, the lower bound, the removal of deep wells (Lemma 14) or the corridors (Section 9). It is stronger than Proposition 13: it bounds E e^{θX_r} itself and not the exponential moment of a truncated functional. Together with Theorem 2 (lower bound) and Varadhan's lemma it gives, for −4/A_− < θ < 4/A_+,
 lim r^{−2} log E exp(θr²n̄(r,h)) = ∫p(θΔh/2π)dA,
so my supplement in Section 4, item 2, of the first part is no longer needed.

**Lemma 18(a), step by step.**
- f(u) = E exp(−Σu_i(|V_i|²+ε²)). ∂_i∂_j log f = Cov_{P_u}(|V_i|²,|V_j|²) = |(Γ_u)_{ij}|² by Wick's formula, because E V_iV_j = 0. The formula for Γ_u also holds if Γ is singular (write it with Γ^{1/2}).
- FKG. The density ϱ_w ∝ f(u)Πu_i^{w_i/2−1} is positive and smooth on (0,∞)^N, a product of intervals, and its mixed logarithmic derivatives for i ≠ j are those of f, hence ≥ 0. This is the hypothesis of Preston and of Karlin and Rinott. log u_i is non-decreasing and unbounded, but it is in L²(ϱ_w) (f ≤ e^{−ε²Σu_i}, w_i > 0); truncate and pass to the limit. So Cov(log u_i, log u_j) ≥ 0. ✓
- The term −Σlog Γ(w_i/2) has no mixed derivatives. The diagonal ∂_i²Φ is a variance under another law (the tilted law of V). ✓ This is where it matters that each point is listed once: then w, w', a have the same index set and the diagonal terms occur in the double integral.
- Boundary of [0,∞)^N: Φ is continuous there, since the integrand is bounded for ε > 0. ✓
- *Passage to the limit.* Riemann sums: F̂ is continuous, the exponentials are ≤ ε^{−‖w‖_1}, so all four expectations converge. The constants γ/2 cancel, because ∫w+∫(w'+a) = ∫w'+∫(w+a). ε ↓ 0: e^{−∫wψ_ε} increases to e^{−∫w log|F̂|}; monotone convergence in each of the four terms, values in (0,∞]. ✓ The inequality may be used in the subtracted form only if 𝖥(w') < ∞; in Proposition 19 this holds since β_j ≤ β < 2/π.

**Lemma 18(b), step by step.** Γ_u ≤ Γ, so V = V'+Y in law with independent Y. The law of Y is invariant under a common phase; ψ_{ε_1} is subharmonic in each variable; so the mean over the phase of Ψ(V'+e^{iφ}Y) is ≥ Ψ(V'), and Jensen's inequality for exp gives E e^{Ψ(V)} ≥ E e^{Ψ(V')}. Then integrate over u with positive weights. The supports of b and w may overlap. Limits: ε_2 ↓ 0 by monotone convergence on both sides; ε_1 ↓ 0 by Fatou's lemma on the left and dominated convergence on the right (majorant (1+max_K|F̂|)^{‖b‖_1}). Unbounded b: truncation, Fatou, Lemma 20. ✓

**Proposition 19.** (i) The square q ∋ rx lies in D(rx,√2ℓ), so |q∖rA| ≤ 2δℓ². c(δ) is monotone in δ, so a sequence with |Q_ℓ∖E_k| ≤ 2^{−k} is enough (Borel–Cantelli, then Fatou). ✓ (ii) w^{(j−1)} ≤ β_{j−1}1_{Q∖E_j} ≤ β_j1_{Q∖E_j}; the increment on top of w^{(j−1)} is at most the increment on top of the constant level β_j, which is 𝖥(β_j1_{rQ})−𝖥(β_j1_{r(Q∖E_j)}). The first term is ≤ r²|Q|p(−β_j) for every r by Theorem 1(c), the second is bounded below by (i). The order of the levels matters and is right. m is fixed when r → ∞. ✓ (iii) ✓

*Test of my own* (`code_audit_A/lemma18_check.py`, quadrature, no sampling): (a) for 40 covariance matrices of size 3 (24 from the kernel of F̂, 16 Wishart) the second difference is ≥ 0 up to rounding (range 0 to 1.97) and all mixed derivatives are positive (smallest 2.2·10^{−4}); (b) in 200 cases, 50 of them with a point common to the two groups, the logarithm of left side over right side lies between −13.2 and −0.15.

## 3. The other parts

**Lemma 20.** log 2+¼ < 1; D(z,1) ⊂ D(z',6) for |z'−z| ≤ 3√2; k_1 ≤ 36k_6; χ'' = (4+x)/(2+x)² > 0; χ(36x) ≤ Cχ(x). For small x the bound 1+∫((1+|v|)^{9x}−1)φ ≤ e^{Cx} is linear, as needed. ✓ **Lemma 21.** C_c is dense in the Orlicz class because χ satisfies the Δ₂ condition. The order of the limits is n → ∞, P ↓ 1, ε ↓ 0, each time with the majorant C(b+χ(2b)). Proposition 7(b) is used for a non-negative continuous weight; its proof does not use ∫g = 0. ✓

**Theorem 6(a).** 5.1 ✓ (both sides converge in L¹(P)). 5.3 ✓: Z_y has the law of n̄(r,h) by stationarity for each fixed y; the event N ≤ K'r² gives only the pointwise bound |Z_y| ≤ C'r²; K is chosen larger than J_+^δ(κ'). 5.4 ✓: the case θ_* > 4/A_+ is excluded, because {g < −4/θ'} has positive measure and g_{δ_i} → g almost everywhere; p is lower semicontinuous on ℝ with the finite value p(−2/π) (Theorem 4(a)), so Fatou's lemma covers θ_* = 4/A_+ too. 5.5 ✓.

**Theorem 6(b), condition (A).** The logic is right. If the lower limit of the probabilities on the scale r² is < 0 for some κ, then by (5.3) J_+^δ(κ') ≥ c_0 > 0 for all small δ. The maximum point θ_δ is ≥ θ_0 = c_0/κ', and by convexity P_+^δ(θ_0) ≤ θ_0κ'. This one inequality contains everything: finiteness of P_+^δ(θ_0) gives −g_δ ≤ 4/θ_0; superlinearity of p (p(s) ≥ ½s log s−Cs) gives uniform integrability of g_δ, so Δh ∈ L¹ by the theorem of Dunford and Pettis; weak lower semicontinuity gives ∫p(θ_0g_+/2π) < ∞, that is, g_+ ∈ L log L. So (A) is *necessary and sufficient* for a non-trivial rate at speed r². The upper bound C(s+χ(s)) and the lower bound ½s log s−Cs for p have the same growth; therefore L log L is the exact class. Since Δh ∈ L¹ and −g is bounded, (A) does not need continuity of h. Examples: for (1−|x|)_+ the Laplacian is −1/|x| plus a positive measure on the circle; both h and −h fail. ✓

**Theorem 7.** Checked line by line.
- (6.5): v = exp(−cϱ^{1.2}); P(𝓑) ≤ exp(−e^ϱ) beats the density of 𝖰, whose L² norm is e^{O(ϱ²)}. ✓
- H(𝖰_a|P) = H(𝖰|P)−2an+(e^{2a}−1)|D|y ✓. The two errors C_aν and |e^a−1|ω/(2ε) ✓.
- (6.6) ✓. The choice of ε_j: the mean of ν over log(1/ε) ∈ [T,T+1] is |s|^{−1} times an increment of b_ϱ^ε(s), and this tends to an increment of p_ε(s), which is small for large T because p_ε(s) → p(s) < ∞. For s < 0 this uses (6.3), that is, Lemma 4. e and y stay bounded uniformly in T. The order is ϱ → ∞, then T → ∞. ✓
- (6.7) with s' = s for all a gives y_∞ = τ/π; with e^{2a} = τ'/τ it gives (6.8), and the algebra with φ is right. ✓
- *Consequences.* E|F̂|² = 1+πs/2 under the tilted law, in the limit, with equality; this was the empirical finding in my simulations (first part, Section 5). Those data also agree with the convexity of p−p_G: p'(s)−½log⟨|F̂|²⟩ increases along all 11 values of s from −0.6 to 3 (from −0.29 to 0.13), and it changes sign at 0.

**Corollary 8.** (a) P_+ is finite, continuous and strictly convex on the *closed* interval [0,4/A_+] (Theorem 4(a) is needed here), so the maximum point is unique and continuous in κ. ✓ (b) ∫φ(1+θg/4) = ∫(1+θg/4)log(1+θg/4) because ∫g = 0 ✓. (c) The left derivative under the integral is a monotone limit, also for unbounded g_+ ✓.

**Corollary 9.** I compared each quoted fact with its source.
| Fact | Source, and what it says | Use |
|---|---|---|
| (i) t/r → 0 | `paper/tsirelson-moderate`, Theorem 2: |log P/log Φ̄(t)−1| ≤ ε for r ≥ r_ε, 0 < t ≤ κ_εr | uniform; along sequences ✓ |
| (ii) r ≪ t ≪ r³ | `paper/gef-deviations`, theorem on huge deviations, (a), for every t(r) | ✓ |
| (iii) t = cr³ | `gef-linear-statistics-2`: limit −J_h(c), J_h positive, continuous, strictly increasing; for h ≤ 0 only c < ‖h‖_{L¹}/π | sequences by monotonicity in t ✓ |
| (iv) t ≫ r³ | `paper/gef-deviations`, Section 6, uniform in r ≥ 1 | ✓ |
| (v) J_h at 0 and at ∞ | sheet, "Checks"; for h ∈ C²_0 | ✓ |
| (vi) J_+ at 0 | `paper/tsirelson-moderate`, Corollary 3 | ✓ |
| (vii) J_+ at ∞ | Theorem 2 | ✓ |

The subsequence argument is right: the negation of (a) gives (r_j,t_j) with r_j, t_j → ∞, and in each of the five cases log P/𝓡 → −1. At t = r² the two definitions of 𝓡 agree to first order (both are ~ 4r³/A_+). I had found the same corollary independently (first part, Section 6). No use is made of the regimes t ≪ r and t ≫ r beyond what is proved there; in particular nothing is assumed about uniformity *inside* the seams, the argument by subsequences supplies it.

## 4. Required fixes
- **G1.** Lemma 18(b), proof: "Fix u ∈ [0,∞)^N", with u_i = 0 where w_i = 0.
- **G2.** Section 5.2: say explicitly that for h ∈ C²_0 the positive part follows from Proposition 7(b) and (6.2) alone (Section 2 above). In the paper this makes the upper bound about one page long.
- **G3.** Section 10, item 3 (h ≤ 0 near the end point). The conclusion is right, but "by lower semicontinuity" hides a step: minimizing sequences on ℂ converge weakly in W^{1,2} to a function v ≤ 0 in W^{1,2}∩L¹ with Δv ≥ −2 and no zeros in G = {h < 0}, which need not have compact support. One needs that the extremal function v* of Nishry and Wennman is minimal in this larger class. Proof (mine): the energy is convex, and its derivative at v* in the direction v−v* is −2∫(v−v*)dν*, ν* = Bal(ν,G^c)+π^{−1}1_{ℂ∖Ω}dA. Off Ω, v* = 0 ≥ v. As v−v* is harmonic in G, ∫(v−v*)dBal(ν,G^c) = ∫(v−v*)dν = ∫v dν ≤ 0, because ν lives on the coincidence set {v* = 0} in G. So the derivative is ≥ 0. *Hence, for such G, the formula of Corollary 9(b) holds up to and including the end point.*

Optional: Remark 2 in Section 6 (polar coordinates) is the best explanation of Theorem 7; put it before the proof.

## 5. Is N078 solved?

**Yes.** The printed text is a remark: "there have been no results about large or huge deviations for smooth linear statistics of random complex zeroes when t is comparable or much larger than r"; the class is h ∈ C²_0. The sheet asks for the order of magnitude, "and ideally the exact asymptotics (rate function)", of both probabilities for t ≍ r and for t/r → ∞. By Theorem 2 and Corollary 9 the asymptotics of log P to first order are known for *all* t ≥ t_0, for both signs, with one formula and an error that is uniform in t. Nothing is left between the regimes.

Exceptions and limits, to be stated on the sheet:
- if ±h ≤ 0, the range t/r³ → ‖h‖_{L¹}/π is excluded for general h; for sets {h ≠ 0} that are Jordan domains with piecewise C² boundary without cusps it is covered by G3;
- the two rate functions J (for t ≍ r) and J_h (for t ≍ r³) are given by variational formulas; J contains the universal function p, for which no closed formula is known;
- open: differentiability of p; finiteness of κ_+ if −Δh has degenerate maxima; the behaviour of the zeros conditioned on the deviation.

## 6. Literature
- *Lemma 18(b).* I checked arXiv:2505.09976, Theorem 2 (G. Lan, F. Ouimet, W. Sun; version 3 of August 2026): for a real Gaussian vector, exponents −2ν_j with ν_j ∈ [0,½) and a *convex* function of the other components, with the same idea (Laplace transform, smaller covariance matrix, convex order). The complex version with a plurisubharmonic function allows log|·| and all positive exponents. The credit in Section 11 is right. A. Wei's inequality for negative exponents (J. Theoret. Probab. 27 (2014)) is Lemma 4 for finite systems; it must be cited.
- *Lemma 18(a).* Not found in these papers; I did not find it elsewhere. It is a consequence of the FKG inequality for the mixing variables u_i.
- References of Section 11 checked with the registry: Wei 10.1007/s10959-013-0486-z; Preston 10.1007/BF01645981; Karlin–Rinott 10.1016/0047-259X(80)90065-2; Russell–Sun 10.1016/j.spl.2022.109656; Zhou–Zhao–Hu–Song 10.1016/j.jmaa.2023.127907; Fortuin–Kasteleyn–Ginibre 10.1007/BF01651330. Nishry–Wennman, Theorem 9.1 of the arXiv version: Jordan domains with piecewise C² boundary without cusps, as quoted.

## 7. Not checked
The refereed versions of the papers on Gaussian product inequalities (only the arXiv text of the last one was read); the earlier regimes themselves.

Final version: Tuesday, 22 December 2026, 03:06 PT.
