Curated by Paata Ivanisvili

# Paper audit 2: "The Marshall–Smith inequality for Bergman functions without univalence"

- Audited: `main.tex`, md5 c1936a1077a01b877520b88c93a67100 (draft 1, 8 pages); the md5 was the same at the end of the audit.
- Monday 21 December 2026, 23:23–23:50 PT.
- Read as a referee who does not know the reports of the target. The report of the other paper auditor was not opened.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 8

All statements are correct as printed and all proofs are complete. The eight fixes concern credits, one inaccurate sentence on earlier work, one inconsistency, and wording; no statement and no proof changes. They are in `code_audit2/fixes.diff`.
Three optional diffs contain stronger statements with complete proofs (last section). They need a second check before they are used.

## Statements

| Statement | Proof |
|---|---|
| Lemma 2.1 (means, all q > 0 at once) | complete and correct |
| Lemma 2.2 (local inequality, C₂ independent of r) | complete and correct |
| Lemma 3.1 (average) | complete and correct |
| Proposition 3.2 (mass near the circle) | complete and correct |
| Theorem 2(a), Theorem 1 | complete and correct |
| Remark 4.1 (half-plane; example for q > 2+β) | complete and correct, both parts |
| Theorem 2(b), including q = 2+β | complete and correct |
| Proposition 6.1, Corollary 3 | complete and correct |
| Theorem B (quoted) | true; only one half is used, see below |

### The points to attack first
1. **Lemma 2.2.** If the inequality fails for η = 1/j, then G_j → G with G ≢ 0 (the left side is at least γ), G omits the sector, hence has no zeros, and −G = φ^α with Re φ ≥ 0. The constant 2^{1+β}C₁ comes only from 1 − r/ρ = (1−r)/(1+r) ≥ (1−r)/2 and from the sign of the exponent −(1+β)+σ ∈ (−(1+β), 0]. So C₂ does not depend on r, γ or η.
2. **Lemma 3.1.** x+yw = (x+yu)+iyv; periodicity removes yu, and y = y′/v gives the factor v^{−1−β} and the new limit y₀v. This is an exact identity, also for h = |F|^p·1_{F∈Σ}, which is a Borel function because F^{−1}(Σ) is open.
3. **Proposition 3.2.** All points x+yλ(z) with y ≤ y₀ = 1/V, |z| < ρ have imaginary part in (0, 1], so (3.1) applies wherever it is used. Lemma 2.2 is applied to functions that are bounded in 𝔻_ρ. In (3.3) the left side is bounded below on the half circle cos θ ≤ 0 only: there (1−r)/2 ≤ v ≤ 2(1−r),
   and M is non-decreasing. Multiplication by 2^{2+β}(1−r)^{1+β} gives (1−r)^σ in the first term, and C(r) in the others. The order r → γ → η is right: C₂ and C₃ are fixed before r, C(r) depends on r only, η on r and γ. The normalization f(0) = 0 is not used, and f = −1 is no counterexample, since its mass is not near the circle.
4. **Remark 4.1.** The change of variables is the same with ∫_ℝ in place of a period, y₀ = ∞; the finiteness of M is used only in the last step. For F = −(1−iw)^{−α}: |arg F| = π − α|arg(1−iw)| > ε, and the integral is c∫v^β(1+v)^{1−q}dv < ∞ exactly for q > 2+β (here q > 1 because β > −1).
5. **Section 5.** (5.1): the angle between ω and 1+ω is at most π/|ω| because |1+ω| ≥ |ω|/2 for |ω| ≥ 2. At the threshold the sector mass is bounded by C + Cτ I_r + C(τ), where the integral over [(1−r²)/2, 2(1−r²)] equals log 4, and I_r ~ log 1/(1−r²) → ∞. So the ratio tends to 0, only like 1/log. The numerical ratios confirm this rate.
6. **Corollary 3: what is used from the theorem of Hamilton, Krushkal, Reich and Strebel.** Only the necessity: if κ is extremal, then sup |∫κφ| = ‖κ‖_∞. This is Theorem 1 of Hamilton (1969) for the surface 𝔻 (read in the source; his definition of "extremal" is that of the paper for the disc). It must be used for dilatations whose modulus is not constant.
   Reich's survey (Handbook of Complex Analysis, Geometric Function Theory 1, 2002, §2.1, footnote 6) says that Krushkal found the condition independently, but for |κ| = const; Earle and Kra credit both authors without this restriction. So the corollary should rest on Hamilton. The sufficiency (Reich–Strebel) is needed only for the converse in the
   statement of Ortel and Smith and for the remark that constants are extremal.

## Issues (all MINOR; exact texts in `fixes.diff`)

1. *Section 6, first paragraph, and abstract: who proved the necessity.* New text: Hamilton [Ha, Theorem 1]; Krushkal independently, according to [Re, §2.1] for constant modulus; "For Corollary 3 we need only the necessity, without a restriction on the modulus." Abstract: "a theorem of Hamilton". New reference [Re].
2. *Section 1.2, Huang's theorem is quoted incompletely.* He also allows values of κ outside Σ_θ if their modulus is at most some k′ < ‖κ‖_∞ (X. Huang, RIMS Kôkyûroku 882 (1994), 125–131, Theorem 3, where the result of the 1993 paper is restated; read). Corollary 3 as printed does not contain this form; optional diff 1 does.
3. *Section 1.3, "was known only for wide sectors" is not accurate.* Pérez-González and Ramos Fernández [PR1, Observación 3.2, p. 23] note that the inequality holds for every ε, without univalence, for functions with |f′(0)| ≥ c‖f‖. New text says so.
4. *Section 1.5 contradicts Section 1.3.* "We have no explicit lower bound for it" is wrong for the wide sectors of [Iva]. New: "except for the wide sectors of [Iva]".
5. *Section 1.2, definition of f^κ.* The normalization at 1, i, −1 and the condition on 𝕋 need the homeomorphism of the closed disc. New: "a unique homeomorphism of the closed disc onto itself that is quasiconformal in 𝔻".
6. *Section 1.2.* The equivalence is shown in [MS] on pp. 95–96, not only p. 95.
7. *Section 6, last paragraph.* The distinction of the two cases (Case 1) is well known; Reich's survey attributes it to Harrington–Ortel, Reich and Strebel (1976), and Ortel–Smith to Strebel. New: a reference to [Re, §2.1].
8. *Section 1.4.* "Suppose that f omits Σ_ε" needs f ≢ 0.

## Credits and quotations checked in the sources

| Citation | Result |
|---|---|
| [MS] Theorem 1.1, quotation p. 94, pp. 95–96, Example 4.3 (pp. 114–115) | correct; quotation exact |
| [NS] Section 1, quotation with (1.6) | exact |
| [OS] Theorem 1, both quotations, p. 499 | exact |
| [PR1] p. 18 (question; example; range ε ≤ π(1−(2+β)/(2p))), Teorema 1.1 | correct |
| [PR2] p. 234 (quotation), Theorem 1.2 | exact; for t^p the normalization \|f′(0)\| = 1 is removed by homogeneity |
| [RP] Theorem 1.2, Section 4 | correct |
| [Ha] Theorem 1 | correct |
| [Iva] 83.70° | correct |
| [Kr], [RS], [Hu]: bibliographic data | confirmed by later papers; the texts were not accessible |

Search for earlier solutions (works citing [MS] and [OS], web and arXiv, 2005–2026): none found; papers of 2007, 2009 and 2011 still call the question for non-univalent functions open. The results for p ≥ 1, β > 2p−1 are also in F. Pérez-González, J. C. Ramos Fernández, Contemp. Math. 404 (2006), 175–185 (not accessible; a reference is optional).

## Numerical tests (`code_audit2/check_steps.py`, `check_steps_output.txt`; not used in any proof)
Lemma 2.1 for random functions with positive real part; Lemma 3.1 by quadrature (relative difference at most 1.3·10⁻⁸); decay of M(s₀)/M(1) for functions that omit the sector; (5.1) at 17985 points of the sector, no violation; ratio of the masses of f_r for three parameter sets with q = 2+β, down to 1−r = 10⁻¹⁰: it decreases like 1/log;
Remark 4.1, closed form against quadrature.

## House style, build
Author line, pdfauthor and the acknowledgment are as prescribed; no other names. With `fixes.diff`: 8 pages, 0 warnings, 0 overfull. `patch -p1` was tested for the fixes alone and with every combination of the optional diffs.
*For the coordinator:* the sheet N062 still shows the older partial result, and `targets/bergman-angular-mass-2` has no `AUDIT.md`. The paper claims more than the sheet until the result is recorded.

## Optional: stronger statements, with complete proofs (apply after `fixes.diff`, in any order; each needs a second check)

1. `optional_1_essential_range.diff`. *If an extremal κ is not of the form k|φ|/φ, its essential range contains the whole circle {|w| = ‖κ‖_∞}*, not only values with dense arguments. The proof of Case 2 becomes shorter: if |κ − ke^{it₀}| ≥ r a.e., then Re(κe^{−it₀}) ≤ k − r²/(2k), and Theorem 1 with ε = r²/(4k²) gives a contradiction. It contains the conjecture also in
   Huang's stronger form. I recommend it.
2. `optional_2_small_sectors.diff`. *δ(ε) ≤ 24ε² for ε ≤ 1/8, even for univalent functions* (new Remark 5.1), instead of δ(ε) ≤ ε/π. The function is 1 − (1−z)^{−α}, α = 2−2ε/π: its norm is at least 1/ε, the sector carries at most 24ε. Numerically the ratio is 0.29ε². The question on the order in Section 1.5 stays open, but ε/π is misleading there.
3. `optional_3_halfplane.diff`. *The inequality in the half-plane holds if and only if (1.2) holds.* Remark 4.1 leaves out q = 2+β; the functions −(1−iw)^{−a}, a ↓ α, settle it, with an exact formula for the masses.
