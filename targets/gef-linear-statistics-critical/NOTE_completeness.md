Curated by Paata Ivanisvili

# N078: does the project now answer everything the source asks?
Constructor A, 22 December 2026 (Pacific time). This note contains no proofs; they are in `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`, `constructor_A4.md` (awaiting audit) and in the verified papers and targets named below.

**The source.** F. Nazarov, M. Sodin, ICM 2010, Section 1.4.4: "To the best of our knowledge, until now, there have been no results about large or huge deviations for smooth linear statistics of random complex zeroes when t is comparable or much larger than r." The class is that of Tsirelson's theorem quoted there, h ∈ C²_0. It is a remark, not a question with a prescribed form of answer; the sheet asks for the asymptotics of log P{±r n̄(r,h) > t} for t ≍ r and for t/r → ∞.

**Answer: yes.** For h ∈ C²_0, both signs, the asymptotics of log P to first order are known for every t, and nothing is left between the regimes: for every sequence r → ∞, t → ∞ (or t bounded),

| range | −log P{r n̄(r,h) > t} ~ | where |
|---|---|---|
| t/r → 0 | t²/(2σ²‖Δh‖²_{L²}) (Gaussian tail for bounded t) | N077, `paper/tsirelson-moderate`, verified |
| t/r → κ ∈ (0,∞) | r²J_+(κ) | `constructor_A.md`, Theorem 2 |
| t/r → ∞, t/r³ → 0 | 4rt/A_+ | `paper/gef-deviations`, verified |
| t/r³ → c ∈ (0,∞) | r⁴J_h(c) | `gef-linear-statistics-2`, verified |
| t/r³ → ∞ | (t²/2M_+²r²)log(t/r³) if M_+ = max h > 0; probability 0 if M_+ = 0 | `paper/gef-deviations`, verified |

The three points raised by the coordinator:
1. **Uniformity between the regimes.** Closed: `constructor_A3.md`, Corollary 9. With 𝓡(r,t) = r²J_+(t/r) for t ≤ r² and r⁴J_h(t/r³) for t > r², log P{r n̄ > t} = −(1+o(1))𝓡(r,t), with an error that is small as soon as r and t are large. The two formulas agree at t = r², and the five lines of the table are its limiting cases.
2. **κ = κ_c.** Theorem 2 holds for every κ > 0, so κ_c is not an exception: the limit is −(4κ_c/A_+−P_+(4/A_+)). New (`constructor_A3.md`, Corollary 8): J_+ is continuously differentiable on (0,∞), also at κ_c, where J_+' reaches 4/A_+. So the transition from the spread deviation to the well is continuous. It is also known exactly when there is a transition (`constructor_A4.md`, Corollary 11): κ_c < ∞ if and only if ∫_{Δh<−A_+/2}log(A_+/(A_++Δh))dA < ∞. So κ_c is finite for non-degenerate maxima of −Δh, more generally if Δh is real-analytic near the maximum set of −Δh and this set has area 0, and infinite if −Δh attains its maximum on a set of positive measure. If Δh has no positive level sets of positive area, J_+ is strictly convex up to κ_c and affine beyond (Corollary 13 there).
3. **h only Lipschitz, or the indicator of a disc.** These are not smooth linear statistics, so the source does not ask for them; the case is closed all the same (`constructor_A3.md`, Theorem 6). For every bounded Borel h with compact support: if Δh is an integrable function, bounded below, with (Δh)_+ ∈ L log L (for instance h ∈ C^{1,1}), Theorem 2 holds unchanged for upper deviations; otherwise r^{−2}log P{r n̄ > κr} → 0 for every κ > 0. So r² is the right speed at t ≍ r exactly for this class. For 1_𝔻 and for (1−|x|)_+ the rate at speed r² is 0 for both signs; the right scale is then another one (for n(r), problem N076).

**What is not covered, and not asked in the source.**
- h ≤ 0 and t/r³ → ‖h‖_{L¹}/π, the largest possible value. There the event becomes the hole event for {h < 0}. If this set is a Jordan domain with piecewise C² boundary without cusps, the formula extends to the end point by a theorem of Nishry and Wennman (2024); for irregular sets the answer depends on the speed of convergence (`constructor_A3.md`, Section 10, item 3).
- Closed formulas for p, J_+ and J_h. For J_+ there is an explicit upper bound (`constructor_A3.md`, Corollary 8(b)), sharp up to the factor ζ(3) as κ → 0 and exact in the slope as κ → ∞.
- Asymptotics of P itself rather than of log P; error terms at t ≍ r; differentiability of p for s > 0 (for s < 0 it is proved in `constructor_A4.md`).

**Proposal for the status line** (if the audits confirm the files): "complete answer to first order in log P, for all t and both signs; the rate functions at t ≍ r and t ≍ r³ are given by variational formulas".
