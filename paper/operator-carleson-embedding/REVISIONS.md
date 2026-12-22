Curated by Paata Ivanisvili

# Revisions of `main.tex`: merge of the two paper audits and second check of the added remarks (22 December 2026; merged text 09:31 PT, final text 09:57 PT)

Base: draft 1, `main.tex` md5 2b9c3c112cbec65a8ec8740cec0f006a (17 pages). Merged text: md5 6a52abf7a1443102301574580c950d8f. Final text, after the second check: md5 b0be88c9a259272e5abec2f20c02f567 (18 pages). "A1" is `AUDIT_paper_1.md` (issues MAJOR 1–3, m1–m9, optional O1, O2), "A2" is `AUDIT_paper_2.md` (issues 1–8). No theorem and no proof changed, except for the stronger last sentence of Theorem 6, which is what its proof gives. The numbers of all theorems, lemmas and formulas are the same (the 61 labels of draft 1 were compared); new are Remarks 6.2 and 8.4.

## Credit and novelty (A1, MAJOR 1–3)

1. **MAJOR 1, with A2-8. Section 1.3, "The examples".** Rydhe replaced the Rademacher functions by lacunary exponentials before us when he transferred the example of Nazarov, Treil and Volberg to H² (Theorem 1.3 and Section 4 of his paper of 2018). His explicit measure is described, with its loss of order log d. The corrigendum of that paper is in the bibliography. Checked at the merge in arXiv:1608.06728, Section 4.1: the vectors are ω_I = Σ_{l<j} a_{j−l} e^{2πi2^l C_I} e_l.
2. **MAJOR 2. Section 1.3, "The bidisc", and the beginning of Section 8.1.** The construction with the tree, the two depth-first orders and the conditions on binary digits, and both estimates (Lemma 8.3 and (8.2)), are those of Limani, Perfekt and Rydhe, Section 4.1 and Lemma 4.1, up to the choice of the parameters. The draft called only the numbering a "device" from their paper. What the paper adds is Lemma 8.1. Checked at the merge in arXiv:2612.24626.
3. **MAJOR 3, with A2-7. Section 1.3, "Analytic and antianalytic functions".**
   - The sentence "New are the order log²d, the explicit measure, and the consequence (c)" is gone. New text: the order log²d is not stated by Rydhe (2017), but it can also be obtained from the proof of his Corollary 1.11, see Remark 6.2; the consequence (c) is new as far as we know.
   - Question 3 of Nazarov, Treil and Volberg is described correctly: they suspected that the two embeddings are different and asked for an example. (Text of A1; A2 had proposed a shorter one.)
4. **O1 (optional, accepted). New Remark 6.2** with the proof for item 3. Checked line by line at the merge: ‖(1/(j−k))_{j≠k}‖ ≤ π; φ′f = (φf)′ − φf′ and (7.3) give C(ν) ≤ 4π²; Bernoulli's inequality for k < j; the terms with k > j are at most 2n_k exp(−2n_k/n_j) with n_k/n_j ≥ 16; the annulus has v-measure at least 2n_j^{−2} (computed again: about 6n_j^{−2}); the transposed measure acts by φ′f̄. The first sentence was reworded, so that it says that Hilbert's matrix and the lacunary exponents are our choice in Rydhe's proof. See also item 21.
5. **O2 (optional, accepted). "Adjoint tests":** one sentence on Bickel, Culiuc, Treil and Wick, Theorem 4.1. Compared with arXiv:1611.06667: tests on 1_Q e and on a second class of simple functions, also for the adjoint, constant C(d) from the matrix Carleson embedding theorem.
6. **m9. "The bidisc":** observation of Pott and Sadosky, cited through Rydhe (2018), Section 1.
7. **A2-6. Section 1.4, Theorem 6:** bounded potentials and Green's formula for scalar measures, Petermichl, Treil and Wick (2007).
8. **A2-8. Remark 6.1:** the density of the measure in Theorem 5(b) has rank one; Rydhe (2018, Section 1) left open whether the loss is smaller for such densities. The reason why the circles can be replaced by annuli is given. See also item 20.

## Statements and definitions

9. **m1 and A2-3. Section 1.1:** the counterexample of Nazarov, Treil and Volberg is for averages over dyadic arcs; for H²(H) it is in Nazarov, Pisier, Treil and Volberg. (Text of A1.)
10. **m2. Section 1.1 and after Theorem 1:** "A condition on μ that is substantially simpler than the inequality C(μ) < ∞ itself, and that has a loss independent of d, would answer the question"; Theorem 1 does not answer it, and the text says why.
11. **m5. Definition of A(μ):** ‖J_μ^*g‖ = ∞ if the function (1.3) is not in H².
12. **A2-4. Theorem 6:** "The factor log(d+1) cannot be replaced by o(log d)" became "Conversely, for every d ≥ 2 there is a matrix measure μ ≠ 0 with C(μ) ≥ c log(d+1) A(μ)".
13. **A2-5. Theorem 7:** a single measure on the bidisc, new Remark 8.4, and a reference to it in Section 1.2.
14. **m8. Section 1.6:** Appendix A is mentioned.

## Proofs

15. **m4. Section 2.1:** it is enough to take polynomials in the definition of C(μ).
16. **m7 and A2-2. Section 5:** the number d_0(ε) may be enlarged in this section; "If d_0(ε) is chosen large enough, …" in the proof of Theorem 3.
17. **m3 and A2-1. Remark 5.2:** the count of the vectors x was wrong. New: |k°_λ(z)| ≤ e^{d/2}, so the vectors are approximated with the error e^{−d/2}/(4d), and (1+8de^{d/2})^{2d} ≤ e^{Cd²} of them suffice. The result exp(Cd²) stays. (Text of A2, which has the shorter proof of the bound for k°_λ.)
18. **m6. Section 7.1:** the equality uses the reproducing property of k_{z_I}.

## Second check of Remarks 6.1, 6.2 and 8.4 (`SECOND_CHECK_remarks.md`)

A reader who had only the text of the paper found all three correct and proposed better wording. Every proposal was checked at the merge and is used, item 21 in a shorter form.

19. **Remark 8.4:** the integral in two variables is written out; it is said that the test is used with I = J = 𝕋, and why J_ν^*1_R is the sum of the series.
20. **Remark 6.1:** normalization of the area on each annulus; "with the same constants" (for the other radii the second part of the matrix M_p contributes less than 0.039 instead of 10^{−3}, and π² + 0.039 < 10); "of rank one with respect to the area measure". The last sentence on Rydhe's paper now says that the measures there have a density φφ* with an analytic function φ, and that our measure does not have this form. Without this clause the text claimed too much.
21. **Remark 6.2:** the matrix is that of Hilbert's inequality (Section 2.3 uses the name "Hilbert's matrix" for another one); the step ‖φ‖ ≤ π is explained; the factor |z|^{n_j−1} ≥ 1/8 is estimated (it was missing); the differences to the proof in Rydhe (2017) are named.

**Not used: the example in Section 6 of `SECOND_CHECK_remarks.md`.** For φ(z) = Σ_{1≤j<l≤d} (n_l/(l−j)) z^{n_l+n_j} e_j, dμ′ = φφ*(1−|z|²)dA, one has C(μ̄′) < 13 and C(μ′) ≥ c log²d. This is exactly the form in Rydhe (2018, Theorem 1.3), with the sharp order. The writer of the merge derived both bounds from the formula for φ before he read the proof there: orthogonality in l for the lower bound; for the upper bound the Cauchy–Schwarz inequality with Σ_{n_l≤q} n_l ≤ (16/15)q, then the corner of Hilbert's matrix for l > k and the weights 16^{l−k} for l ≤ k, with the constant (16/15)(π² + (16/15)π²/6) < 12.5. The two proofs agree. The example is left out, because it is new mathematics and not a fix of an audit; the text is ready.

## Sheet N010
Corrected at the same places (proposals 1–3 of A1, Section 8, and A2-4): credit to Limani, Perfekt and Rydhe in the ideas of the proofs and in "Credits"; Rydhe's lacunary exponentials; the order log²d is no longer called new; Theorem 4 with the lower bound for every d; Pott and Sadosky; Petermichl, Treil and Wick for Theorem 4; link to the paper. New `problem.tex` md5 51ca764c1f77ae0deb88f63c4ebcfdac.
