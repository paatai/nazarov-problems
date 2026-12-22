Curated by Paata Ivanisvili

# Second reading of Theorem 5: Section A.1 (first lines, (A.2), item (vi)) and Section A.5

File `candidate_strong.tex`, md5 ceefec545eda3a747441a6507d1ae7ed. Read on Tue Dec 22 2026, 9:52 to 10:17 AM PST.

**Result: VALID.** I found no FATAL and no MAJOR gap, and no circular argument. There are five MINOR remarks (M1 to M5).

| Item | Verdict |
|---|---|
| A.1: first lines, (A.1), (A.2), items (i)-(v) as they are used | VALID |
| (vi) The energy | VALID |
| A.5: first lines and (A.18) | VALID |
| Short intervals, (A.19) | VALID |
| Dense regions near ±∞, (A.20) | VALID |
| Boundedness of ρ | VALID |
| All other properties, (A.21) | VALID |
| The constants | VALID |
| Theorem 5 and the sentence after it | exactly what is proved |
| Half sentence in the abstract | a little more than is proved, see M1 |

## Main points that I derived again (units a = P = j = 1)

**A.1, first lines.** ρ ≥ 1 and m_2 ≥ 1 a.e., so ρ ≤ ρ m_2 ∈ L^1_loc(dx), and ∫ m_2 dy = ∫ ρ m_2 dx. (A.2) is Jensen's inequality. Item (i) with q = 1 needs only m_2 ∈ L^1_loc(dy). Item (ii) uses only the lower bound in (A.2) and hypothesis (d).

**(vi).** Over all pairs (A.4) has the factor 1/(2ρ), and Lemma 2.1(ii) gives I[|ξ|] ≥ g/2 - |ξ| - |ξ_*|. By symmetry ∬ g² F F_* = 2ρ m_2 - 2|∫ vF dv|² = 2ρ m_2 - 2. So Y' ≥ m_2/2 - 1/(2ρ) - (2m_2)^{1/2} ≥ m_2/4 - 3, because t²/4 - √2 t + 5/2 > 0 for all t. With |Y| ≤ 1 this gives U_2 ≤ 4(2+3) = 20. In (v) with q = 1 the L^1 bound of m_2 on unit intervals gives first an L^2 bound on unit intervals and then the sup. Nothing is absorbed, so sup m_2 < ∞ is not assumed.

**(A.18).** The proof of (9.1) uses only the fluxes and moments up to order 5; sup ρ does not enter.

**Short intervals.** ∫ φ B(h) dv = (1/ρ) ∬ h F_* g E_σ φ(v') dv dv_*. With φ = |ξ|^{-1} exp(-c|v|t/|ξ|) and Lemma 9.2 (τ = 2ct) the factor ρ cancels. So (A.19) needs no bound of ρ. T is linear and positive, hence F_l ≤ F_{l+1} ≤ F and ∫ F_l dv ≤ 2X + (3/4)X. Let F̲ = lim F_l and h = F - F̲. B(F̲) ≤ G ∈ L^1(I) for a.e. v, so F̲(·,v) is absolutely continuous, and its mass flux is constant. The flux of F is needed only at y_1 and y_2, where it is a hypothesis. Then 0 ≥ ∫ ξh(y_1) dv = ∫ ξh(y_2) dv ≥ 0, so h(y_i,·) = 0, B(h) = 0 and h = Th = 0.

**Dense regions.** Lemma 2.1(v) with s = 4 gives (2/3)S², hence -1/3 and 4/3. After symmetrization the last term is (1/(2ρ))(4/3)(2 m_2 m_3) = 4 m_2 m_3/(3ρ). The proof of Lemma 6.1 applies to f(x,·): ∫ ξ|v-ue|² f dv = Δ + j(u-a)² ≥ Δ, and it uses only the fluxes and m_2 ≤ CP. ∫_{I'} W' dy has three parts: {ρ ≥ R_2}; {ρ < R_2} in Ω_δ, of dy-measure at most 4R_2; {ρ < R_2} outside Ω_δ, of dy-measure at most R_2 |[x',x'']∖Ω_δ|. One fixes first δ with (2+4R_2) η(δ) ≤ c'ε/2 and then x_0. This order is correct. At +∞ the proof is the same with M_+, since ρ_+ + 1 < 5 ≤ R_2; no sign of W is used.

**Boundedness of ρ.** The bad set has measure at most ε, and each side has length 2ε, so y_1 and y_2 exist. A finite cover of a compact interval gives the bound, which may depend on f, as the text says.

**All other properties.** Lemma 9.4, part (c) of Section 9.5 (its use of Theorem 1(d) is here a hypothesis), Remark 10.8(i) and Proposition 10.9 apply. I read Section 10 for hidden assumptions: it uses only (10.1), L^1 continuity and limits, symmetry and the fluxes. Finite entropy production is not used.

**The constants.** Proposition 6.2 uses only fluxes and moments, so |{y : ρ > X}| ≤ H_∞/(c_2 log(X/R_1)) ≤ ε with X = X(J). Then ρ ≤ 3X, the marginal is at most (3X)²/c, and C' depends on these numbers and on moments. So R, c, C' depend only on (j,P,E). C_s, c_0 and C come from A.4, where all constants are absolute or depend only on s.

**No circular argument.** The order is: m_2 bounded; A.2; A.3; A.4; (A.18); ρ bounded; Theorem 2(a)-(c); Theorem 3; Proposition 10.9 (∫D dx = H_∞); Proposition 6.2; bound of ρ by J. A.1-A.4 use ρ ≥ 1, but no upper bound of ρ (only ρ(y_m) ≤ 5 at suitable points y_m → ±∞, which hypothesis (d) gives), not ρ ∈ L^2_loc and not the entropy production; m_2 ≤ C is used only after (vi). The weight ψ = 1, which would need more integrability, is correctly excluded in (i).

**Sentence after Theorem 5.** ρ m_2 - j² ≤ ∫ |v| ν(f) f dv ≤ 2ρ m_2, so the two conditions are equivalent.

## Issues (all MINOR)

**M1 (abstract).** "under a weak integrability condition this holds for every axially symmetric profile" omits the hypothesis that the fluxes are (j,P,E). I do not see how the constant mass flux follows from ρ m_2 ∈ L^1_loc alone: the weight 1 needs ∬ g f f_* dv dv_* ∈ L^1_loc(dx). *Correction:* write "under weak conditions on the fluxes and on integrability". *Or* keep the sentence and add a remark: if (1+|v|) times the loss term is integrable on I×R³ for every bounded I, the hypothesis on the fluxes is not needed. Proof: ∫ξf dv = j_0 and ∫ξ²f dv = Π are then constant. Take x_m → -∞ with f(x_m,·) → M_- in L^1. Since ∫_{|ξ|>L} |ξ| f dv ≤ Π/L, j_0 = j. (vi) and A.2 use only these two fluxes and give m_{5/2} ≤ C, so Π = P. Lemma A.1 uses only the limits M_±, so after A.4 the limit N → ∞ gives the energy flux E.

**M2 (Short intervals).** "∫(|v|+C)F̲ dv, which is bounded on I": here ∫|v|F dv ≤ (ρ m_2)^{1/2} is not yet known to be bounded. *Add:* "because ∫|v|F̲ dv ≤ (3X)^{1/2} (sup m_2)^{1/2}".

**M3 (Dense regions).** The reason for η(δ) → 0 is missing. *Add:* on Ω_δ, ∫|v|^k |f-M_-| dv ≤ Cδ^{1/2} for k ≤ 5 by the Cauchy-Schwarz inequality and m_{10} ≤ C, so η(δ) = Cδ^{1/2}.

**M4 (All other properties).** The proof of Lemma 9.4 is written for the finite systems. *Add:* use ν(f) ≥ c, (A.5) in the variable x, and ∫_{R²} Q^+(f,f) dv_⊥ ≤ ρ² for a.e. ξ.

**M5 (Theorem 5).** M_± are not introduced in the statement. *Add* "Let M_± be as in Theorem 1", as in Theorem 4.

## Taken as known

Lemmas 2.1, 2.2, 6.1, 9.2, 9.4, Propositions 6.2, 6.3, 10.9, (9.1), Section 9.5(c), Section 10 with Remark 10.8, and A.2-A.4 with Lemma A.1. I read these proofs to see what they assume; I did not audit Sections 3-8.

## Numerical checks (folder `reader/`)

They support the formulas but are not part of the proof. For 1500 random symmetric ring measures the identity for ∬g²FF_*, the bound Y' ≥ m_2/4 - 3 and the bound for W' hold; W' = 0 for six Maxwellians up to 4·10^{-7}. On a grid the quotient in Lemma 9.2 is at most 1.3. In a linear model with the same structure the iteration F_l increases to the solution (error below 10^{-12}).
