Curated by Paata Ivanisvili

# Strict re-reading of green disks, reader 3 (31 December 2026)

Begun 05:13 PT, finished 05:18 PT. Repository: commit 15d3af6b5. The other reports `strict_*.md` were not opened. Proofs were not checked again.

| problem | vote | confidence | class or part that is not covered (quotation) | wording to change |
|---|---|---|---|---|
| N149 | **BACK TO HALF** | 65:35 | "for the other polynomials A: characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions on dj" (sheet); "together with suitable ℓ^p conditions on dj" (catalogue). Not covered, for example, for A = (2−x)⁴(2+x)² and A = (x−√2)⁶ | header, new text below |
| N082 | **STAYS GREEN** | 80:20 | nothing in the printed question. The catalogue adds "φ > 0 solving the same equation"; in this form the question is open | line "Statement" of P034-Q2 in `catalog/openness/C2_nodal.md`, new text below; necessary for the vote |
| N105 | **BACK TO HALF** | 65:35 | n ≥ 2: "a proof for n ≥ 2 that does not split μ into measures on segments" (sheet); the source uses localization "instead" of transference plans | header, new text below |
| N133 | **STAYS GREEN** | 95:5 | none | none necessary; use one power of the logarithm |

## N149 (Nazarov, Peherstorfer, Volberg, Yuditskii: Jacobi counterpart of Simon's conjecture): BACK TO HALF

**Source** (arXiv:math/0311469v3, pp. 17-18, read): no question, a belief. Condition (47), ⟨A(J₀)dj,dj⟩ < ∞, "should play an important role in a counterpart of Simon's conjecture". The only named case, A = U_l², is settled there.

**Classes.** *Every polynomial A ≥ 0, all J of the class:* an exact condition is known (Theorem 19). *In the form "(r2) and ℓ^p conditions on dj"* (box "Problem" on the sheet; catalogue): decided for one exponent (Theorem 20); explicit conditions with a corrected dj if A(±2) ≠ 0 and all zeros have multiplicity at most 4 (Theorem 13). **Not covered:** weights with a zero of multiplicity ≥ 6 in (−2,2), and most weights that vanish at 2 or −2 and have a zero of multiplicity ≥ 4. For A = (2−x)⁴(2+x)² a condition with two exponents "is conceivable and has not been decided" (sheet); a scaling argument there suggests that it is right. So here the first half of our own problem is open, and it is not known to be "impossible".

**Earlier objection, only outvoted.** All three panel members (55:45, 65:35, 70:30) name the same one: the authors already had an exact condition for every A ("a kind of 'existence theorem'") and still spoke of a counterpart to come, so an explicit one is meant. No theorem removes it. The older objections are removed by Theorems 19 and 20.

**Target of the source:** a counterpart of Simon's conjecture, that is, an equivalence with ℓ² and ℓ^p conditions. Reached for some weights, not for all A. *Against my vote:* the sentence claims only a role for (47), and this role is now known for every A.

**New header:** "partly solved: for every polynomial A ≥ 0 the quadratic condition is the linear part of an exact condition, and the literal counterpart of Simon's conjecture, with one exponent, is decided. Open: conditions as explicit as Simon's for the other weights, for example (x−√2)⁶; for (2−x)⁴(2+x)² it is not decided whether two exponents suffice." (The catalogue says "two-sided Jacobi matrices"; the functional of the source and the theorems are for half-line matrices.)

## N082 (Nazarov, Polterovich, Sodin, Section 7.1: a C¹ map h in F = φ·(U∘h)): STAYS GREEN

**Source** (arXiv:math/0402412v2, p. 30, and Lemmas 3.3, 3.4, read): a precise yes/no question. "For any solution F … with small smooth potential q, there exist a harmonic function U, a positive function φ, and a quasi-conformal homeomorphism h …"; can h be "C¹-smooth (or Lipschitz) with controlled differential: ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)"?

**Classes, all covered by Theorem P:** any solution F; small q (bounded is enough); C¹; both bounds in the whole disc, depending on ‖q‖ only; φ positive with the two-sided bounds of the first arXiv version.

**Which φ?** For "a positive function" the answer is yes; for the special φ of Lemma 3.3, which depends on q alone, it is no (Theorem A1). So both readings of the printed text are decided. Open is a third version, φ a positive *solution* chosen after F; our restatement added it. The purpose named in the source, to remove the double logarithm, needs only {F > 0} = h⁻¹{U > 0}.

**Earlier objections: removed by the theorem.** The readers of 22 December (panels 4, 5, 6) voted "partial" because "good φ and h for every F" were missing, with φ "after F" and not necessarily a solution. They wrote this before the positive theorem existed, so this reading was not chosen afterwards. Theorem P gives exactly what they asked for.

**Against my vote:** by the letter of rule 8 the catalogue counts, and its statement still has the additional condition. The first lines of the sheet and `problems.yaml` name the open version; `catalog/openness` does so only at the end. If this line is not corrected, the disk is not defensible.

**New "Statement" of P034-Q2:** "For ΔF+qF=0 in 𝔻 with smooth q, ‖q‖_∞<ε₀, can one always write F=φ·(U∘h) with U harmonic, φ a positive function, C⁻¹≤φ≤C, and h a C¹ (or Lipschitz) homeomorphism of 𝔻 with ‖dh‖_∞, ‖dh⁻¹‖_∞≤C, where C=C(‖q‖) does not depend on F? (The printed question. Until 29 December 2026 this line also required that φ solves the same equation; that version is open.)"

## N105 (Bobkov, Nazarov: sharp dilation inequalities by transference plans): BACK TO HALF

**Source** (p. 56, quoted at length on the sheet; not on arXiv, and the author's page was not reachable today; the panel had read the whole article): "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász-Simonovits localization lemma …"

**Classes.** *Dimension one,* all κ ≤ 1, all Borel sets: covered, without localization (Theorem 1.2 of the paper `dilation-transport`, new). *Every dimension* ("even in dimension one"; sheet and catalogue: "already for" an interval): covered in the literal sense by Monge's map for |x−y| (Theorem 1.7 there). But the proof cuts μ along the transport rays, Klartag's needles; the header itself calls it "also a localization argument".

**Earlier objection, only outvoted.** The three readers of 22 December voted "partial" because for n ≥ 2 the proof is "the method that the source names as the alternative". The panel of 29 December asked whether new results remove this: "**No.** … I set it aside … not because it was refuted" (A); "a change of reading, not of mathematics" (B); "**No.**" (C). The catalogue: "No new theorem". The sheet: "the stronger question is natural, and we cannot answer it". Rule 9 decides my vote.

**The specialist** agrees at once for n = 1. For n ≥ 2 he will say that the reduction to needles was known (Klartag 2017, Tsuji 2021) and that the literature on this inequality counts it as localization. *Against my vote:* "suitable" excludes no plan, and the only case that the source names is settled completely.

**What would make it green:** for n ≥ 2 a proof from a plan that does not split μ into measures on segments.

**New header:** "partly solved: yes in dimension one, the case that the source names (the increasing map, without localization; new as far as we can tell). For n ≥ 2 Monge's map for |x−y| gives the sharp inequality too, but by a proof on its transport rays, that is, by localization, with which the source contrasts transference plans. Open: a proof for n ≥ 2 without this decomposition."

## N133 (Nazarov 1993: optimal exponent in the quantitative Zygmund theorem): STAYS GREEN

**Source** (Section 3.4 after Corollary 3.7, and Section 4.3, as quoted on the sheet; not on arXiv): a remark on sharpness, no printed question, but a precise gap: the exponent 2+ε is proved, 1−ε is necessary "even if we restrict ourselves to arcs". Sheet and catalogue ask: determine β*; is β* = 1? Which power s is possible in Corollary 3.7?

**Classes, all covered:** every Λ ⊂ ℤ with R(Λ) < ∞, with a bound that depends on R only; every measurable E with μ(E) > 0; the upper bound for every β > 1 and the lower bound for every β < 1, already for R = 1 and arcs (Theorem 1: β* = 1); every s < 1 uniformly, and the failure for s = 1 (Theorem 2). β* is an infimum, so the logarithms in Theorem 1 do not matter.

**Earlier objections.** No panel voted on it. The old reason for "partial", "No bound for general E is improved; β* ∈ [1,2] is unchanged", is removed by Theorem 1. **Only a further question:** whether log C(E,Λ) ≤ C(R)/μ(E) without a logarithm; the header says so. A specialist would call the question answered.

**Noticed:** the sheet has log²⁰ in the main theorem and log¹⁷ in the local one, the final paper log¹⁷ and log¹⁴. All are true; the numbers of the paper would be better.
