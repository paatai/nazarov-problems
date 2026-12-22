Curated by Paata Ivanisvili

# Notes from the audit of part A5, for the paper in this folder

22 December 2026. Source: `targets/square-function-sio-direct/audit_hostile_A5.md` (fixes K1–K6), `blind_reconstruction_A5.md`, `AUDIT.md`, Part 4, and the sheet N058, Theorem 4. They concern the statement "for every non-integer s ∈ (0,d) and every finite ν with growth Λ, ∫∫_0^∞(ν(B(x,t))/t^s)²(dt/t)dν ≤ C(∫S_ν²dν+Λ²ν(ℝ^d))" (Theorem K) and its corollary for all odd kernels. The mathematics is verified (audit VALID, blind reconstruction VALID with a second proof). All fixes are about credit, meaning and wording.

[JNT] = B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112 (numbers from arXiv:1612.04754).

## Fixes

**K1 (credit, necessary). The estimate is known.** [JNT], Theorem 3.1: if s ∉ ℤ and sup_QD_μ(Q) < ∞, then Σ_QD_μ(Q)²I_μ(Q) ≤ CΣ_QS^A_μ(Q). With (2.3) there (the Wolff energy of a finite measure is at most C times the left side) and the bounded overlap in (3.1) this is the estimate above, even without the term Λ²ν(ℝ^d). Do not call Theorem 1.1 of [JNT] "the qualitative form", and do not present the estimate as new. Possible sentence: "This estimate, even without the last term, is contained in [JNT, Theorem 3.1 and (2.3)], where it is proved by contradiction, with weak limits of measures. We give a short proof without compactness."

**K2 (credit, necessary). Predecessors of the method.**
- The formula (I−H_t)h ≈ 0: [JNT], Lemma 4.2, after Mattila–Preiss, J. London Math. Soc. (2) 52 (1995).
- The trace argument at one scale, without compactness, for measures with positive and finite upper density: A. Ruiz de Villa, X. Tolsa, *Non existence of principal values of signed Riesz transforms of non integer dimension*, Indiana Univ. Math. J. 59 (2010), no. 1, 115–130, arXiv:0812.2421, Lemmas 3 and 4. For the square function: S. Mayboroda, A. Volberg, *Finite square function implies integer dimension*, C. R. Math. Acad. Sci. Paris 347 (2009), no. 21–22, 1271–1276, arXiv:0906.2666, Theorem 1.1 and Proposition 2.1.
- Removal of fast growth: [JNT], Lemma 8.1 ("domination from above").
- (iv) ⇒ (i): Mateu–Prat–Verdera; proof in Jaye–Nazarov, arXiv:1507.08329, Lemma A.2 and Theorem A.1.
- New as far as we can tell: the comparison of the scales through the number of large eigenvalues, without a condition on the density.

**K3 (meaning, necessary).** The proof goes through the Wolff energy, that is, through (iv). So it does not answer the question of [JNT], Section 1.4, for any pair (s,d), and it does not enlarge the range of the direct proofs. Do not write that only integers remain open. The open range is the one of the sheet, for integers and non-integers: d ≥ 52, s > 13, d−s > 13, except some further settled pairs (first open integers: d = 54, 20 ≤ s ≤ 34).

**K4 (wording).** "Explicit constants" → "computable constants", or no remark at all.

**K5 (small points).** In the corollary for μ: "locally finite, without atoms". Domination from above is Section 8 of [JNT]; the rectifiability of the support of the limit is used in Sections 5–8 there. The points that are treated separately are those where W_T(x)/W_t(x) exceeds Γ(T/t)^{d+1−s}, that is, where the mass grows faster than t^{d+1} (not: W_t faster than t^{d−s}).

**K6 (text).** The accepted wording is the subsection with Theorem 4 on the sheet N058 (statement, meaning, idea, credits).

## Two further points

1. **The T1 theorem.** Theorem 1.3 of X. Tolsa, Adv. Math. 164 (2001), 57–116, holds for every real order, but assumes weak boundedness and a BMO condition, not testing on cubes. Both follow from testing on cubes, growth and oddness; a complete deduction is in `blind_reconstruction_A5.md`, Section 7, step 3. For testing on cubes itself: X. Tolsa, European Congress of Mathematics (Stockholm 2004), 459–476, Theorem 4.
2. **Choice of the proof.** There are two complete proofs of Theorem K. The second one (`blind_reconstruction_A5.md`, Sections 1–5) is shorter: for each pair (x,t) one of four cases holds, and in each case the density at the scale t is absorbed or paid by the square function. It needs neither runs of scales nor a lemma on points of fast growth. The recorder read it line by line and found no gap.

## One check only (do not use without a second reader)

- C(d,s,φ) ≥ c(d,φ)/dist(s,ℤ): audit, Section 2 (a), with explicit measures.
- With a small change in the first proof C(d,s,φ) ≤ C(d,φ)dist(s,ℤ)^{−A(d)}: audit, Section 2 (c).
- The term Λ²ν(ℝ^d) can be removed at the end of the proof by letting δ → 0 a second time: audit, Section 3. (The statement without this term is known by K1.)
- *Possible use for the Riesz transform.* Let (s,d) be positive in the sense of the sheets N041 and N058, s not an integer. The identity for ∫|R^sν|²dν bounds ∫S_ν²dν by C(sup_δ∫|T_{K,δ}ν|²dν+Λ²ν(ℝ^d)), K = u|u|^{−s−1}: the multiplier b_1(τ) has a lower bound by a negative power of 1+|τ|, and ∫_0^∞v^{s−iτ}φ(v)dv decays faster than every power, because φ is smooth and constant near 0. Then Theorem K gives the bound of the Wolff energy by the Riesz transform, without the compactness argument in `paper/riesz-square-function/main.tex`, Section "Non-integer s: comparison with the Wolff energy".
