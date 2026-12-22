Curated by Paata Ivanisvili

# Paper audit 2 of `paper/bang-degree` (draft 1)

First version 22 December 2026, 03:58 PT; final version 04:05 PT. Audited file: `main.tex`, md5 25cb1e3b4424744bcee4ff489ff06f37 (18 pages; compiles without warnings). It did not change during the audit. The files of auditor 1 were not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 11.

All theorems are correct as printed, and all proofs are complete and correct. The theorems answer the questions of the source (Section 5). The fixes concern credit (two papers that already use the degree with a general threshold), one inaccurate citation, conventions and wording. `code_audit2/fixes.diff` contains all of them.

**Optional, not part of the verdict:** I found a complete proof that Theorem 1.5 (products) holds with an absolute constant for *every* weight. This answers the first question that the paper calls open (Section 1.5(1)). The second question there is answered up to the value of the constant. Statements and proofs are in Section 7 and in `code_audit2/optional.diff`. **They need a second check before they are used.**

## 2. Proofs, statement by statement

I read the paper first, before the sheets and the audit records of the targets, and re-derived every step.

| Statement | Result | Remarks |
|---|---|---|
| Lemma 2.1 (1)–(7), Remark 2.2 | correct | (5) also checked numerically |
| Lemma 3.1 | correct | start of the induction in (2): D(1) ≥ 25e/(72L) > 0.94/L; the three ranges of x are complete; the claim G(r,x) ≤ e^x is right in both ranges. In a test with 400 random sequences the maximum of v_0(h_{k−1})e^k was 1.0000 in (1) and 0.998 in (2) |
| Proposition 3.2, Lemmas 3.3–3.5 | correct | in Lemma 3.3 only derivatives of order ≤ N are used |
| Theorem 1.1 | correct | see below |
| Lemma 4.1, Theorem 1.2 | correct | Claims 1 and 2 re-derived; the constants 4e^{5+γ} and p ≥ 3 are right |
| Theorem 1.5 | correct | |
| Lemma 5.1, Theorem 1.6 (1)–(3) and the example | correct | new constants in (2), (3) confirmed; the claim on products in (2) also tested on 20000 random cases |
| Lemma 5.3, Theorems 1.7, 1.8, Remark 5.4 | correct | |
| Theorems 1.3, 1.4 | correct | (6.1), F(s_*) = 2arcsinh √r and both asymptotics re-derived |
| Lemma 7.1, Theorem 1.9 | correct | |
| Theorem 1.11 (1), (2) | correct | |
| Lemmas 8.1, 8.2, Theorem 1.10, Corollary 8.3 | correct | end of Lemma 8.2: the maximum of (α+L log y)/y is (L/e)e^{α/L} |
| Lemma 9.1, Theorem 1.12 (1)–(3) | correct | see below |

**Statements that only one earlier check covers (or none in the present form).** For each of them: proof complete and correct.
- *Theorem 1.1 for an interior maximum.* Case B is the critical part. log n! ≥ n log n − n + 1 holds for n ≥ 1, with equality for n = 1; this gives the term l−1 in (3.4), and l−1 < K is what makes the count work. (3.5) for n ≤ K: fewer than nz terms, each at most u_n. (3.5) for n > K: Y < K − (1−z)n ≤ K, 1−θ ≤ log y. If n+k < K or n+k > N, the last step of the proof still holds. If K = 0 and n > K, the case is void.
- *Remark 5.2* (cancelling zeros), *Remark 5.5* (two functions), *Remark 6.1* (‖P‖_G = 1).
- *Theorem 1.6(2), (3)* with the new constants; *Theorem 1.9(3)* with (7.1); *Theorem 1.10* by Lemmas 8.1 and 8.2; *Lemma 8.1*; *Theorem 1.12(3)* with the constant 79 (it is needed for p = 0, and 79/1600 < 1/20).
- *Section 1.4(1), (2)*: both points in the printed proofs of the source are described correctly; I compared them with pp. 66–67 and 71–72 of the journal version. The four examples are right.
- *End of Section 9:* the four cases cover all p; in the second case at least 0.95J indices are available if p < J/20. A test with J_1 = 2000, R_1 = 1 and 3 gives N′ ≤ 58(N+1) for all p < L_1.

## 3. Issues (all MINOR)

The full old and new texts are in `code_audit2/fixes.diff`; every old text occurs exactly once.

1. **Abstract.** "If M_j/j! is supermultiplicative, a linear bound holds in some such class if and only if A(j)/j is bounded" is false for φ(x) = x and 1−x, where a linear bound always holds. New: "For other φ, if …". The abstract also had 1921 characters; it now has 1920, the limit on arXiv.
2. **Section 1.2.** Theorem 1.6(1), (2) does not assume 𝔫_f < ∞, and then N(e^{−(𝔫_f+1)}) is not defined. Add: "If 𝔫_f = ∞, we read e^{−𝔫_f} as 0, and we put N_A^{(θ)}(0) = ∞."
3. **After Theorem 1.2.** "Theorem 1.2 is [NSV, Theorem B] up to the form of the constants": add "for regular weights".
4. **Theorem 1.3.** The maximum can be +∞ if A is not quasianalytic. Say so.
5. **Before Theorem 1.11.** The text suggests that both parts are used later. Part (1) is not used in the other proofs. Say so.
6. **Section 1.4(2), credit.** Both points disappear if log(1/‖f‖) is rounded up; in this form the inequality is proved in [Rai3, Theorem 5.1] (with a justification of the bound for min B_f; degree 0 is set apart in Remark 5.2 there) and in [Rai1, Theorem B.1]. Add one sentence.
7. **Section 1.4, Variants.** Add [Rai3, Theorem 5.1], the published source of the Remez inequality, and [Rai3, Section 6.2], where the analytic degree of A. Brudnyi is bounded by the rounded degree; this is close to the second question of the source.
8. **Section 1.4, Variants, credit.** The degree with a general threshold and its uniform version are in the literature: Jaye and Mitkovski, IMRN 2022, 12148–12179 (Section 2.1), and Martin, J. Funct. Anal. 283 (2022), 109619, (2.1). Martin's Lemma 5.4 is the upper bound of Lemma 2.1(5), hence that of Theorem 1.4. Add two sentences and two references. The paper does not claim these points as new.
9. **Section 1.4, Quotients.** [Bru] does not treat the classes ⋃_{C,λ}. Its classes are {f : ∀ε>0 ∃C(ε): ‖f^{(n)}‖ ≤ C(ε)ε^nM_n} (its Definition 1.1 and Theorem C). The sentence now separates the two cases.
10. **Section 1.4, Compositions.** The change of scale gives the statement for 1 ≤ q < κ and needs a restriction to an interval of length 1, because [FK, Theorem 1.2] is about self-maps of one interval.
11. **Bibliography.** In the journal the title of [NSV] has no question mark.

## 4. Citations, checked in the originals

| Source | What was compared | Result |
|---|---|---|
| Nazarov–Sodin–Volberg, Math. Scand. 95 (2004), journal PDF and arXiv v2 | the quotation (p. 63), (1.6), (1.8), Lemma 2.1, Corollary 2.3, Section 3 with the last inequality of p. 67, (4.1), Claim 4.10 | correct |
| Bang 1953 (scan) | Theorem V (p. 149), (25) (p. 146), the path in § 7 | correct |
| Novikov–Yakovenko 1997 | Lemma 3 and its corollary, Lemma 4, Theorems 4, 4′ | correct |
| Rainer 2606.08183 | Lemma 2.8, Corollary 1.15, Propositions 5.2, 10.1, Theorem B.1, Appendix A | correct |
| Rainer 2610.21725 | Theorem 3.1, (5.2) | correct |
| Rainer 2208.04006 | Corollary 3.6, Sections 6.1, 6.2, Theorem 5.1 | correct; see issues 6, 7 |
| Rudin 1962 (scan) | Theorems A, B, 2.1 and the attribution to Malliavin | correct |
| Rainer–Schindl 2016, Theorem 1; Siddiqi 1990 (abstract, introduction, Theorem 1); Bruna 1981 (definition, Theorems A–C) | conditions for inverse-closed classes | correct except Bruna, issue 9 |
| Gröchenig–Klotz II, Theorem 2.14 with (29) | statement; its bound is the number Q of Theorem 1.6(2) | correct |
| Feinstein–Kamowitz, math/0205020 (Theorems A, 1.1, 1.2) and math/0311091 (Theorem 4) | hypotheses on the weights | correct; issue 10 |
| Jaye–Mitkovski 1808.02149, Martin 2112.01788 | new references, issue 8 | read |

Bibliographic data of all items were compared with Crossref or the first page. Not opened: V. A. Markov 1916, Borwein–Erdélyi, Kamowitz 1998 (quoted through Feinstein–Kamowitz), Roytvarf's thesis (cited only through the source). V. A. Markov's two inequalities are used in their classical form.

## 5. Does the paper answer the questions of the source?

The passage (Section 1, p. 63) is quoted word for word. It fixes no class and no normalization; the paper says so.
- *Degree of a polynomial (N143(a)):* Theorem 1.3, exact maximum in a fixed class. *Bernstein degree (N143(b)):* Theorem 1.4, two-sided.
- *Products, quotients, derivatives, linear combinations (N144):* Theorems 1.5–1.8, with examples that show which data cannot be dropped.
- *Invariance under real-analytic diffeomorphisms (N145):* Theorems 1.9–1.12. The precise question on the sheet (a linear bound in some admissible class) is answered for weights with A(j)/j bounded or tending to infinity and for supermultiplicative M_j/j!; a criterion for the remaining weights is stated as open.

The statements agree with the sheets N143–N145. The paper claims more than the sheets only in Remarks 5.2, 5.5, 6.1 and in the constants of Theorem 1.6(2), (3); all of this has complete proofs. (Sheet N144 (5) still has the weaker bound 2𝔫_f in the list of results and refers to N143 for 𝔫_f.)

## 6. Novelty search and style

22 December 2026, 03:30–03:56 PT. arXiv, Crossref, zbMATH Open, HAL, DataCite (Zenodo), OpenAlex (37 papers that cite the source), World Research State (index of 12195 papers and list of answers), Hexagon. Terms: Bang degree, quasianalytic, Denjoy–Carleman, Remez, Bernstein degree, composition, endomorphism, norm-controlled inversion.
- Papers that use the Bang degree: the source, Jaye–Mitkovski, Martin, Rainer (three papers), Bhowmik–Pradhan (2606.04530). None has rules for polynomials in a fixed class, products, quotients, linear combinations or changes of variable. S. Sodin (1902.05016) reproduces Bang's lemma, not Theorem A.
- I found no earlier proof or counterexample for any statement that the paper calls new. No text of this project was seen.

Style: first line, author line and `pdfauthor` are "Curated by Paata Ivanisvili". The disclosure sentence is there exactly once, in one unnumbered Acknowledgments subsection. No other names of products, companies or assistants, no e-mail address, no internal jargon, no overfull lines.

## 7. Optional additions (`code_audit2/optional.diff`; not yet checked by a second reader)

**(O1) Every weight, absolute constant.** *There is an absolute constant C_* such that for every weight A, every f ∈ 𝒞_A, f ≢ 0, with 𝔫_f < ∞ and every measurable E ⊂ [0,1] with |E| > 0: ‖f‖_E ≥ (|E|/C_*)^{3(𝔫_f+1)}.* Hence log(1/‖fg‖) ≤ C(𝔫_f+𝔫_g+1) with an absolute constant C for all nonzero f, g ∈ 𝒞_A with finite Bang degrees: Theorem 1.5 needs no regularity, and Remark 5.5 holds for all weights.

*Proof in brief.* Let N = 𝔫_f+1, σ = |E|, τ = ‖f‖_E, and let x_* be a maximum point of |f|. Choose J with end-point x_*, |J| ≤ 1−σ/4 and |E∩J| = σ/4, and N well-spaced points of E∩J. The interpolation polynomial P of f at these points satisfies ‖P^{(j)}‖ ≤ j!·τ(96e/σ)^N for all j. If some M_j/j!, j ≤ N, were very small, f would be close to a polynomial of degree < N, and the Remez inequality for polynomials would bound τ from below. Otherwise f−P is, up to a factor 1+θ with small θ, in 𝒞_A, has N zeros in J, and is almost as large as f at x_*. Lemma 3.4 on J then contradicts Σ_{log(1/‖f‖)<j≤N}1/A(j) ≥ e; the gain |J| ≤ 1−σ/4 pays for the factor 1+θ.

**(O2) Theorem B of the source with exponent 2𝔫_f.** *Let m = max(𝔫_f,1) and A(j) ≤ (j/i)^γA(i) for 1 ≤ i ≤ j ≤ 2m. Then ‖f‖_I ≤ (C(γ)|I|/|E|)^{2m}‖f‖_E for all intervals I ⊂ [0,1] and measurable E ⊂ I.* So for 𝔫_f ≥ 1 the inequality (1.8) of the source holds, for the unrounded degree, with a constant that depends only on γ(2𝔫_f), as there; only the explicit value 4e^{4+γ} remains open. The proof is the one in the paper with 2m derivatives; the new point is that for 𝔫_f ≤ 1 already f and f′ cannot both be small at one point.

The patch replaces Theorem 1.2 by (O1) and (O2), removes the regularity from Theorem 1.5 and Remark 5.5, and changes Sections 1.3–1.5, the abstract and Section 4 accordingly (20 pages, no warnings). It is a patch on top of `fixes.diff`. If it is not used, nothing else in the paper changes. If it is used, sheet N144 can drop "products with constants that do not depend on γ" from its list of open points, after the second check.

## 8. Files

- `code_audit2/fixes.diff` (md5 `e7c7311a8e8003268bce9d8020b7d484`): apply with `patch -p1` in the paper folder. Tested on a copy: it applies, compiles in three runs without warnings, 19 pages (three references move to page 19).
- `code_audit2/optional.diff` (md5 `d41918dc58765c47e875c8de9bceba8b`): apply after `fixes.diff`. Tested in the same way.
- Tests, floating point, evidence only: `check_section3.py`, `check_sections5_9.py`, `check_example9.py`, `check_optional.py`, with outputs in `.txt` files.
