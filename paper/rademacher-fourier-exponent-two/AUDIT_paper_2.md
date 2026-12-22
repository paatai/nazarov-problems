Curated by Paata Ivanisvili

# Paper audit 2: "The sharp exponent in the distributional inequality for Rademacher Fourier series"

Audited: `main.tex` of 21 Dec 2026, md5 `0f90649b8bc54e2039f6afd7bd7e6bff` (13 pages), unchanged at the end. 23:24 PT, 21 December, to 00:06 PT, 22 December 2026.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 10** (credit and wording only). Scope: everything except Theorem 3 and Section 7, which are checked by others; if they fail, Sections 1-6 are not affected.

## 1. Blind verdict on Sections 1-6 (written 22 December 2026, 00:02 PT, before STATUS.md and any file of the target folder were opened)

**The proofs in Sections 2-6 are complete and correct as printed.** I re-derived every step on paper. No FATAL and no MAJOR issue in Sections 1-6; only questions of credit and wording (list in Section 4).

| Statement | Complete and correct? | What was re-derived |
|---|---|---|
| 2.1, (2.1), Def. 2.1 | yes | measurable representative; Parseval for *every* ω |
| Theorem A, Lemma 2.2 | yes | exponent 2ν−1 compared with the 1993 original and with NNS (2.1); 2n+2 exponentials for p−b; T = (2A)^{4n+3}; 2+4T ≤ 6T |
| Prop. 3.1 (new entropy proof) | yes | ρ_j = ρ_{j−1}(1+y_jξ) also where ρ_{j−1} = 0; integrability of log ρ_j; Σ E y_j² ≤ 2H; orthogonality of the z_j; 32H+32H; √(15/16)−¼ = 0.718 > 0.707 |
| Remark 3.2 (not checked before) | yes | ρ_j/ρ_{j−1} is the conditional density; Pinsker with the ℓ¹ norm gives KL ≥ ½\|y_j\|²; E\|z_j\|² = 1−E\|y_j\|²; the same 64H |
| Lemma 4.1 | yes | ⌈s⌉ ≤ 4s for s > ¼; C_0 = 1.292 |
| Lemma 4.2 (smaller set of t) | yes | bad for ≤ ¼ of the t; > n+1 bad points on measure ≤ τ/4; so \|𝒯′\| ≥ τ/8 and 8K |
| Prop. 4.3 | yes | measurable choice (Lindelöf); factor ½ in (4.5); both summations of (4.6); average (n+1)e^{C_2n}ε² |
| Lemma 4.5 | yes | order of the V_λ irrelevant; s^r/r! with s ≤ nτ; bound independent of \|Λ\|; identity for every ω |
| Lemma 5.1 | yes | \|𝒯\| ≥ 3τ/8; pigeonhole; dim V′ < \|J\| for n > 1; ∫_{E′}g b̄ = 0, so the cross term vanishes for random b; ‖g‖² < e^{3n}I |
| Prop. 5.2 | yes | see Section 2 |
| Theorem 4 (general systems) | yes | L_j ≤ L; number of steps ≤ L/log(1+c_1); only \|ζ_m\| = 1 and Def. 2.1 are used; C depends on D only |
| Theorem 1 | yes | D = 64, so all constants are absolute; the remark on numbers < 1 in place of 1/20 is correct |
| Theorem 2(a), (b) | yes | Γ(2p+1) ≤ (2p)^{2p}; example (6.1) for N ≥ 3; all ν ∈ (0,½], λ ≥ 1, p ≥ 1 |
| Section 8.1 (not checked before) | yes | (2) from D ≥ 1; (3) with a measurable almost minimal φ (rational t suffice) |

## 2. The points named in the assignment
- **Order of the choices.** c_0 (from D) → L, n (from μ(E)) → δ_* , U (from E only) → I → Λ (from E, f, b, I). U does not depend on I, f or b; this is what the limit needs.
- **I → 0.** If ∫_E|f−b|² = 0, the case δ_* = 1 is impossible (¼μ(E) ≤ 2e^{(C_1+C_4)n}I for all I > 0), and in the case δ_* < 1 the bound 6e^{(C_1+C_4)n}I → 0 gives ∫_U|f−b|² = 0. The iteration then ends in a contradiction, so the integral cannot vanish. Correct.
- **Median scale.** μ{δ(ω,x) ≥ δ_*} ≥ ½μ(E) by continuity from above, μ{0 < δ(ω,x) ≤ δ_*} ≥ ½μ(E) by continuity from below. |J_x∖E_ω| = c_0|J_x| needs δ(ω,x) < 1, which holds on E_2.
- **Covering and overlap.** Four quarters of J_x, |J| ≤ 1.4|J′| ≤ 0.35δ_*; Vitali with factor 5; removal of arcs terminates; arcs with the same k(i) overlap at most twice, so the error is ≤ 2·3σ².
- **Exceptional sets.** Lemma 4.5(b) and Lemma 5.1 hold for every ω. Null sets enter only through |b| < 1/20, the density theorem and E ⊂ U. The point x = x(ω) need not be measurable, because the final bound holds for each ω separately.
- **Random b.** b enters in Lemma 5.1 (one extra dimension), Lemma 2.2 (one extra frequency) and the case δ_* = 1.

## 3. Numerical tests (`code_audit2/`; evidence only; no violation)
- `check_signs.py`: 320 models with 3-9 signs, five kinds of sets, two orders of the signs: Σ E y_j² ≤ 0.82·2H; the space V of the proof works; bad eigenvalues ≤ 1.29H (allowed 64H). Remark 3.2: 20000 laws.
- `check_spectrum.py`: Lemma 4.1 (largest mean 0.565 < 1.292); Lemma 4.2 for the worst unit vectors, n ≤ 4, 70 digits; the identity behind Prop. 4.3 and the choice of Λ by brute force; Lemma 4.5(a): largest (1/n)log(d/Θ) = 1.28 < 2π.
- `check_step.py`: exact δ(ω,x), δ_*, E_1, E_2, U on finite models: smallest gain about 0.75c_0 (needed 0.1c_0); |𝒯|, the count of patterns, the inequalities after (5.1).
- `check_theorem2.py`: the numbers of Section 6.

## 4. Issues (all MINOR; exact replacements in `code_audit2/fixes.diff`)
1. *Section 1.3, novelty.* The last statement of Theorem 3 (power 2 is needed, even for arcs) is asserted, without proof, in Nazarov's 1995 note, as the paper itself quotes. It must be excepted from "new".
2. *Abstract.* "The new ingredients": the bound O(log(2/μ(E))) for the bad directions is in the earlier preprint; only its proof is new. Write "main ingredients".
3. *Section 1.3.* For the comparison with Theorem 2(a) cite the version with b, NNS Corollary 2.2.
4. *After Theorem 1.* Say where 1/20 enters (only the case δ_* = 1).
5. *Section 4.* ϑ and Θ are the functions of Nazarov 1993 and NNS.
6. *Lemma 4.5(a).* The repeated integration is Nazarov 1993, Ch. III, Lemma 3.2, and NNS Lemma B.1.
7. *Lemma 5.1.* The projection of 1_{E′}b is the device of NNS, Section 2.11.
8. *Remark 3.2.* Nishry's thesis, p. 51, proposes other random variables.
9. *Section 8.2(1).* The displayed question is the case b = 0; "as far as we know" for "open".
10. *Section 8.2(3).* Nazarov 1995, Theorem 2, already treats spectra whose difference set is a Λ(p) set.

The patched file compiles without warnings (13 pages).

**Optional (`optional.diff`, on top of `fixes.diff`; needs a second check).** Section 8.1(2): Proposition 5.2 gives the stronger doubling inequality D(ν) ≤ (2/ν)^{A_1}D(min{2ν, 9/10}); three-line proof included. The target's audit record also states it.

## 5. Sources opened
- NNS (whole): Theorems 1.1, 2.1, Corollaries 1.2, 2.2, (2.1), Section 2.11, Section 4, Appendices A-C; the quotation is exact; "p. 3" is right; the bound with log² for the bad directions is Section 2.11 with p = log(2/μ(E)); the loss (Cn)^{4n} is Lemma 2.1 there and {20(n+1)}^{4n} in the 1993 paper.
- Nazarov 1993 (Russian original): Ch. III, Lemmas 3.2, 3.3. Nazarov 1995 (whole): the quotation is exact.
- Nishry's thesis, pp. 49-51: the quotation is exact; it is in the last section of the chapter.
- Impagliazzo-Moore-Russell: Lemma 1 is the bound Σ y_i² ≤ 2 log(1/α). Bibliographic data of this paper, of NNS and of Deshpande et al. confirmed.
- The earlier preprint: exponent 3 with log log, product sets, Hanson-Wright, the three questions of 8.1, the bilinear bound: described correctly.
- Newer work: searches (works citing NNS 2016 and the thesis, preprint server, web) found no exponent below 6 for random signs and none below 10 for Hadamard gaps. arXiv:2612.30202 (December 2026) still uses 6. The list of works citing the 2014 paper could not be retrieved today.

## 6. For the coordinator
If Theorem 3 is confirmed, `paper/log-integrability-spectra/main.tex` (line 762) quotes the power 10 for Hadamard gaps and can be updated.
