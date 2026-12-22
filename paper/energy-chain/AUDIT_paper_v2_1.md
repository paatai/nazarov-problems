Curated by Paata Ivanisvili

# Paper audit 1 — `paper/energy-chain/main_v2.tex` (N235), draft 1 of version 2

Tuesday 22 December 2026, 06:16–06:50 PT. The report of the other auditor was not opened.
Audited file: `main_v2.tex`, md5 328c1e6c087fa19c20bbf808199a7f37 (894 lines, 16 pages), the same at the start and at the end.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 7. The proof of Theorem 1 is complete and correct as printed, and so are the proofs of Corollary 2, Proposition 3 and Lemma 2.2. The paper claims nothing beyond its theorems. It says in the abstract, in 1.1, after Theorem 1 and in 1.5 that the value 100 is not proved.

`code_audit1_v2/fixes.diff` (`patch -p1` in `paper/energy-chain`, md5 e5132a6201413fff2ef70298b055ea42): all fixes; the patched copy compiles without warnings, undefined references or overfull boxes, 16 pages.
`code_audit1_v2/optional.diff` (after `fixes.diff`, md5 72513dde91ece03009496c6d5929245a): an optional section, 17 pages. It needs a second check; see "Results of version 1".

## Issues (all MINOR; exact texts in `fixes.diff`)

**m1. After Proposition 3, Volterra lattice.** Poincaré's theorem needs an invariant measure that is finite. The volume of the positive states is infinite. Added: the sets {Σa_k ≤ s, Πa_k ≥ p} are compact and invariant and exhaust the positive states. With this the comparison is correct (also if the equivalence reverses time).

**m2. 1.4, "New are the version for a discrete chain …".** The qualifier "as far as we know" is missing here. Added.

**m3. 1.4, Goodman–Lax.** "Not a dispersive scheme in the sense of Goodman and Lax … such schemes have a second conserved density" refers to a definition that I could not confirm (the paper was not accessible to me). What can be said exactly: their scheme u̇_n + u_n(u_{n+1} − u_{n−1}) = 0 is the Volterra lattice with time reversed, with the second conserved density log u_n (their scheme is quoted in arXiv:2404.16750, equation (15)). New text says this; it also connects the remark with the comparison after Proposition 3.

**m4. After Theorem 1.** "By scaling, … and for the chain on all of ℤ": the two-sided chain needs the limiting argument of Section 10, not only scaling.

**m5. 1.4, λ > 1.** "The analogue of Corollary 2(b) fails": say that this concerns the chain of the renormalized functions v_j. The computation is correct.

**m6. 1.3.** "No functional of the solution has to be monotone in time, and none is": the last words claim too much. New: "The argument does not use a functional that is monotone in time."

**m7. 6.1.** κ₀ is "fixed at the end", but this never happens. New: κ₀ is so large that the finitely many lower bounds used below hold.

## Proofs: line-by-line check

I derived every step again. "Correct" means: complete and correct as printed.

| Statement | Result | Points checked in particular |
|---|---|---|
| Prop. 2.1 (existence, uniqueness, positivity) | correct | summation by parts for E_j; comparison with z² uniform in j; angle tends to π/4 |
| **Lemma 2.2** (new proof) | correct | see below |
| Prop. 3.1 ⇒ Theorem 1, Remark 3.2 | correct | (H3) from A ≥ 2 and u_0 ≤ 3/√2; windows ℓ ≤ n < 2ℓ and n ≥ 2ℓ; the constants do not depend on t_* |
| Lemma 4.1 | correct | 24ℓ+2 sites, 26ℓ and 39ℓ; m² − 1 ≥ m²/2; 48ℓ |
| **Prop. 5.1** (cone estimate) | correct | below |
| **Lemma 6.1** | correct | below |
| **Lemma 7.1** | correct | below |
| **Section 8, Section 9** | correct | below |
| Corollary 2 | correct | scaling; Arzelà–Ascoli; constant 11 in the uniqueness estimate |
| Prop. 3 | correct | also N = 2; Z integrable and Lipschitz |

**Points named in `STATUS_v2.md`.**
1. *Lemma 6.1.* B3: |∂_b P_ξ| ≤ 21M²(1+λ) (needs M ≥ 2), max(3,b) ≤ 3M/2, 441/2.4 ≤ 200; U(2) = −½ and v⁴U′ < 0 give W ≤ −v³/16 from v³ ≥ 8; the case a < 2 is split correctly at a = 1.9. C2: S(a) − 1 ≥ 1 and 2a²b − 2 > 0, so −Λ(2a²b−2) absorbs II. C3: for ab ≥ κ, log(11B) is large enough; for ab < κ, b² < κ/22, y ≤ 0.1 and 4.5/484 ≤ 0.01. The regimes cover all a, b ≥ 0.
2. *Prop. 5.1.* The formula for L′ (the q_m come from the moving kernel; the shift of the index in Σp_mũ_mũ_{m+1} costs C/w); decomposition of the bracket; Θ ≥ 0 from −⅓(a−1)²(a²−4a−5/4) on 0 < a < 3; the second bound absorbs the error for large w. End points: the two integrals are ½we^{−d/w} and ½(w+1)e^{−d/w}, and (4.1), that is (H2), bounds the far part of H̃.
3. *(7.7)–(7.9).* Index shift, telescoping sum and all four boundary terms. (7.9): 𝒦 < 0 only for ξ = 1 and v < 1, then 𝒦 ≥ −2. The factor 182 = 2·91 in σ makes σΦ cancel, because −σJ ≤ −σΦ + ½σΛκφ_{k₁−1}.
4. *8.4.* (8.4) in both cases k₂ ≥ 2ℓ and k₂ < 2ℓ; at a jump one site enters and at most one leaves, both bounded by (8.4) for the new set; Σ and v_k are continuous there. Slack: T/Λ = ℓ^{49/50}, 0.04 − 1.323 + 2.02 = 0.737. *Section 9:* slope 1 − 10 = −9 to the right of Y; exponent at the right end −(3ℓ − 32h₁)/κ; i ≤ X − ℓ ≤ Y.
5. *(H3)* is used in (G2) (derivative ≥ ½) and as v_{−1} ≤ 1 in Lemma 4.1 and in 𝓑; there the term with v_{k₁−1} has the good sign.

**Added in this draft.** *Lemma 2.2:* identity (2.3) holds for all ½ ≤ θ < 1, with the boundary terms; (2.4), W* = k²/(2(k−1)), W(0) ≤ W*, (k+5)(k−1) > k², and k ≤ 6801. *λ > 1:* v_j = λ^{j+2}a_j and the blow-up are correct (m5). *Volterra lattice:* correct with m1.

**Tests with own code** (evidence only, `code_audit1_v2/`). `check_algebra.py`: 17 identities of Sections 1, 2, 5, 6, exact, all residuals 0. `check_pointwise.py`: Lemma 6.1 for κ = 10¹⁴, 10²⁰, 10³⁰: ΛF₁ ≤ 4.8 (proved: 200), F ≤ 2.01Λ𝒦b (proved: 91); for Λ = κ^{1/2} with 60 digits. `check_functional.py`: (7.7) with all boundary terms, 4000 random states, relative residual ≤ 4·10⁻¹⁵; (5.5) on 900 random states. `check_numerics.py`: peak value 1.40069, front speed 2.000000, window averages 1.246, 1.132, 1.066, 1.033, and the largest value 1.44614 at site 10, t = 5.118, for the initial values stored with version 1: all as in Section 11. The random runs (3000 sites, 1.4023) were not repeated.

## Literature

The question was compared with the archived web page: verbatim. Opened and in agreement with the text: De Lellis–Otto–Westdickenberg (Proposition 3.2; Section 4: 4.1 subsolution by Jensen, 4.2 supersolution with min{h−ζ−δ, 0} and the fourth moment), Krupa–Vasseur (it describes Panov's theorem exactly as the paper does: strictly convex flux and entropy), Cao–Chen, Barbato–Flandoli–Morandin 2010 (0 ≤ k_n ≤ C2ⁿ; the identity with weights 2^{−n}), Cheskidov–Friedlander–Pavlović 2010 ((4.7)–(4.9); for λ = 1 the dissipation is Σ(b_j − b_{j+1})²), Kiselev–Zlatoš (1.2), Barbato–Morandin and Barbato–Morandin–Romito (invariant regions), Dai–Yang (1.2), Sprenger et al., Tao, Nazarov's note `nets.tex` (model, "Gibbs effect" quoted correctly). Not opened: Panov, Goodman–Lax, Levermore–Liu, and the papers that are only listed.
Bibliographic data: all 24 entries with a DOI agree with Crossref. Two searches (arXiv, web) found no earlier uniform bound. The credit is fair.

## Style

Author line, `pdfauthor`, the Acknowledgments sentence (once): in order. No internal jargon, no other names, no e-mail addresses. The text is clear and self-contained. For the merge: of the folder `code/` only `chain_numerics.py` belongs to version 2.

## Results of version 1: what should stay available, and how

**Opinion.** The three groups should stay, in the paper itself, because Theorem 1 does not contain them:
- *The bound of order √t* is explicit. The constant of Theorem 1 is astronomically large, so for all moderate times the old bound is the better one. It also answers a part of the literal question: the value 100 is correct for **all** sites up to an explicit time.
- *Contraction* (two solutions with the same forcing do not separate in the distance (Σ2^{−k}d_k²)^{1/2}) and *constant forcing* (every site converges to c exponentially) are statements about stability and limits, not about size. They complement Proposition 3, and both follow in a few lines from one identity.

They do not need the 23 pages of version 1. I recommend a new Section 11, "Complements" (about one page), not an appendix. `optional.diff` contains it with complete proofs:
- Proposition 11.1: the identity for Σ2^{−k}(u_k − v_k)², contraction, |u_k(t) − c| ≤ 2^{(k+1)/2}e^{−ct/2} for f ≡ c², and Σ(u_k(t) − c)² ≤ V(0).
- Proposition 11.2: u_j(t) ≤ ¾ + (9/16 + 2t)^{1/2}, so u_j(t) ≤ 100 for all j and t ≤ 4925. The proof is new and short: the functional of version 1, but no Dini lemma and no optimal constant. Version 1 has 1.122 in place of 2, which gives t ≤ 8779.
- One sentence each in the abstract, 1.1, Remark 1.1 and 1.5.

These statements are weaker than or equal to statements of version 1 that passed two paper audits; the shortened proofs have one reader (me) and tests (`check_optional.py`). They need a second check before they are used.

*The rest of version 1* (constant 1.122, general weights, cones, wake lemma, dam regress, records, missing lemma, heuristics) consists of refinements and of steps towards a question that is now answered. `version_1/` as a dated file is enough. Its abstract and introduction say that the question is open, so it should not circulate alone: put at the top of `version_1/STATUS.md`, and wherever the file is linked, "Superseded on 22 December 2026 by version 2, which answers the question. The results remain correct; the sentences that call the question open are outdated."
