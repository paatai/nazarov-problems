Curated by Paata Ivanisvili

# AUDIT — target `busemann-k-intersection-52` (N118; 22 December 2026, PT)

**Question.** Koldobsky, Paouris, Zymonopoulou (J. Funct. Anal. 261 (2011), Section 6, Question 3), stated as a conjecture by Alfonseca, Nazarov, Ryabogin and Yaskin (survey of 2023, Section 4, inequality (5)): let 1 ≤ k < n/2, let K ⊂ ℝⁿ be an origin-symmetric star body whose k-intersection body I_kK exists, and let B_K be the centred ball with |B_K| = |K|. Is |I_kK| ≤ |I_kB_K|? Yaskin (J. Funct. Anal. 287 (2024), Question 1): the same for real 0 < k < n, with the reversed inequality for k > n/2.

## Verdict (22 December 2026, 09:02 PT): VERIFIED — solved, the answer is **yes**

**Theorem 1.** Let n ≥ 2, 0 < k < n/2 real, p = n/(n−k), q = n/k, S = S^{n−1}. For every complex F ∈ L^p(S), extended to ℝⁿ∖{0} with the degree −n+k, the distribution F̂ is a locally integrable function, homogeneous of degree −k, and ‖F̂‖_{L^q(S)} ≤ A_{n,k}‖F‖_{L^p(S)}, where A_{n,k} is the constant that gives equality for |x|^{−n+k}. For F ≠ 0 equality holds if and only if F(x) = c⟨Mx,x⟩^{−(n−k)/2} almost everywhere, c ∈ ℂ∖{0}, M positive definite.
**Corollary 2** (the conjecture). |I_kK| ≤ |I_kB_K| for all integers 1 ≤ k < n/2, whether or not k divides n; the first open case was (n,k) = (5,2).
**Corollary 3.** |I_kK| ≥ |I_kB_K| for n/2 < k ≤ n−1.
**Corollary 4** (Yaskin's question). ∫_S|F̂_K|^{n/k} ≤ c_{n,k}|K|^{n/k−1} for real k < n/2, and ≥ for k > n/2, F_K = ‖·‖_K^{−n+k}, without a condition on the sign of F̂_K.
In Corollaries 2–4 equality holds if and only if K is a centred ellipsoid.
**Corollary 5.** The spherical Radon transform R_k has norm 1 from L^{n/(n−k)} to L^{n/k} on even functions, 1 ≤ k < n/2 an integer.

The literature status stays STILL OPEN (for 1 < k < n/2); the status of the project changes from partial to **solved**.

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 29ba841028e9985446702696125483c2 | first proof (convex functional on rays); frozen 08:04 PT, not changed since; errata below |
| `audit_hostile_A.md` | 39ee51eece1a056db01ad5e80161c5db | hostile audit, 08:06–08:38 PT |
| `blind_statements_A.md` | e52dc60600d9fcbded621f1ad491064e | Theorem 1 and Corollaries 2–4, given to the blind reader (level 1: statements only) |
| `blind_reconstruction_A.md` | f7e09c168a6259c7b56903a511918dcc | second proof (bilinear form); complete at 08:16 PT, final 08:24 PT |
| `blind_hints_A.md` | 350cf3456e6c54890f5cfe5a28ef4656 | level 2; not opened by the blind reader |

`code_A/check_sphere.*`, `code_audit_A/`, appendix of the blind reconstruction: numerical tests; no proof uses them. `constructor_A2.md`, `ADDENDUM_A2.md`, `blind_statements_A2.md`, `code_audit_A2/`: second part (stability for all star bodies, polar centroid bodies for exponents −1 < p < 2, Fourier mean bodies, Radon transform); see "Part 2" at the end of this file.

## Checks

| Statement | Hostile audit | Blind reconstruction (level 1) | On the sheet |
|---|---|---|---|
| Theorem 1, inequality | VALID | VALID, different complete proof | theorem with proof |
| Theorem 1, equality cases | VALID (with Lieb's theorem) | VALID, without Lieb's theorem | theorem with proof |
| Corollaries 2, 3, 4 with equality cases | VALID | VALID | corollary (a), (b), (c) with proof |
| Relation of I_kK and F̂_K (Lemma D) | VALID with E1 | VALID, own proof (its Lemmas 3–5) | with proof, E1 included |
| Corollary 5 | VALID with E2 | not among its statements; immediate from its (3.2) and Lemma 3 | remark (e), E2 included |

- **Third reading.** The recorder is the author of the hostile audit. He opened the blind reconstruction after his verdict had been sent, and read its Sections 1–7 line by line (08:50 PT): correct.
- **The two proofs.** *First:* on almost every ray a(r) = f̂(rθ), f = sgn F·exp(−π|F|^{−2/(n−k)}), is compared with the Gaussian by a convex functional J; J contains the quadratic forms ⟨a, a(√s·)⟩, s < 1, whose integrals over all rays depend only on ‖F‖_p, and the powers |a|^Q, Q ≥ 2, for which the sharp Hausdorff–Young inequality holds. *Second:* ∫_S F̂G is a multiple of ∫j(t)e^{κt}dt, κ = n/2−k, j(t) = ∫f̂·U_tg; for t ≥ 0 the sharp Hausdorff–Young inequality gives |j(t)| ≤ (2cosh t)^{−n/2}, and the remaining part e^{−κ|t|} of the weight is positive definite, so that Cauchy–Schwarz and Plancherel suffice. Both use k < n/2 in the same places, and both use the sharp Hausdorff–Young inequality for all exponents Q ≥ 2.
- **The proof on the sheet** is a shortened version of the second proof, written by the recorder (the factor γ is half of the one in the source). Every step is a step of the checked text; this arrangement itself has not yet been read by a second person. *(Added on 31 December 2026: it has been read since then. `catalog/recheck/forward_audit_8.md`, 22 December 2026, 15:46 PT: the complete proof on the sheet was derived again line by line, with the equality cases; correct.)*
- **Cited theorems.** Sharp Hausdorff–Young inequality (Babenko 1961, Beckner 1975), both proofs; Lieb's theorem on its maximizers (1990), first proof only. All readers checked the exact form in two papers of Christ (arXiv:1406.1210, arXiv:1506.00153), not in the originals.
- **Numerics (evidence only).** Three independent programs: more than 6000 functions (complex, without symmetry, with thin spikes; also along monotone iterations), more than 20 pairs (n,k), among them (5,2), (7,3), (3,1); no quotient above 1 beyond rounding errors; ellipsoids give 1.

## Errata to `constructor_A.md` (the file itself is not changed; the sheet uses the corrected statements)

- **E1** (fix R2 of the audit; Section 4.7, Lemma D(b)). After "The spherical Radon transform is injective on even continuous functions" the identity (F_K)_η^ = ((n−k)/k)(‖·‖_L^{−k})_η is known only outside the origin. Add: "The difference of the two sides is a distribution supported at 0 and homogeneous of degree −k > −n, so it vanishes."
- **E2** (R3; Corollary 5). For f only in L^{n/(n−k)} the relation that defines R_kf holds for almost all k-dimensional subspaces H. Read: "for smooth f and all H; then by density, and for general f for almost all H".
- **E3** (R1; Sections 3 and 8). "The derivative of J at G" is wrong as worded: J = +∞ arbitrarily close to G. Read: "J has at G the supporting functional Re∫r^{k−1}a dr". Section 4.3 uses only the two tangent inequalities and is correct.
- **E4** (R4; Section 5; also in `ADDENDUM_A2.md`). The result on several bodies (former item (2) of the sheet) follows from Corollary 2 and Hölder's inequality if all k_i ≤ n/2; it gives more only if one k_i is larger than n/2.
- **E5** (R5; Section 8). The line "Literature status" of the sheet describes the literature and stays STILL OPEN for 1 < k < n/2.

## Known and new

- **Known.** k = 1: Busemann 1953. 0 < k < 1 with integer n/k: Adamczak, Paouris, Pivovarov, Simanjuntak (J. Eur. Math. Soc. 2024, Theorem 2.3); they write on p. 9 about this condition: "we make no claim that it is a necessary condition and hope our work attracts interest in resolving the non-integer values". Bodies close to a ball, all real k, and hence the negative answer for k > n/2: Yaskin 2024, Theorem 5. k = 2 and 4 for bodies with complex and quaternionic symmetry: Saroglou, Wannerer 2025. k = n/2: Parseval. The inequality of Theorem 1 without the best constant: Gressman, Stein 2006, Theorem 1; for even functions with the constant (n/2k)^{k/2} Yaskin 2024, Theorem 2; for one-sided fractional derivatives of the Radon transform Rubin 2023 (arXiv:2208.09080), Theorems 1.1 and 6.1. By this project before: k | n, and the other results of the two earlier targets.
- **New as far as four readers can tell** (constructor, auditor, blind reader, and the separate priority check `catalog/recheck/priority_check_1222.md`, Section 1; searches of 22 December 2026): the best constant and the equality cases in Theorem 1, the conjecture for k ∤ n, and Yaskin's question for all other real k. Langharst, Manui, Zvavitch (arXiv:2601.20117v3, 17 November 2026) still name the neighbouring inequalities for non-integer n/|p| and for p > 1 as open.

## Open
Nothing in the statement of N118.

## Outdated statements (not changed)
- `paper/busemann-k-intersection/main.tex`: l. 39 (abstract, "for even n the inequality for the remaining k < n/2 would follow ..."), l. 144 ("remains open ... first open case is n = 5, k = 2"), l. 174 (no earlier proofs), l. 844–866 (Section "What remains open"). Its theorems are not affected. The affine inequality (M)_{N,k} for N/2 < k < N, from which the case of even n would follow, is still open as far as we know, but it is not needed any more. *(Done on 22 December 2026, 19:35 PT: dated notes in the paper.)*
- `paper/busemann-k-intersection-local/main.tex`: l. 41 (abstract, "the first open case is (n,k) = (5,2)"), l. 57, l. 94 and l. 116 ("the conjecture"), l. 146, l. 184 ("The conjecture for k ∤ n remains open"), l. 519. *(Done on 22 December 2026, 19:35 PT: dated notes in the paper.)*
- `targets/busemann-k-intersection/AUDIT.md` and `targets/busemann-k-intersection-2/AUDIT.md` (state before this target).

## Recorded
22 December 2026, 09:02 PT: sheet N118 (theorem, corollary and full proof first; the earlier results as a short summary; new references; `problem.tex` md5 22fb8b1eaf015e73398ce4fd24d68008, 9 pages), `/tmp/coord/log/N118.md`, `/tmp/coord/progress/N118.md`, `/tmp/coord/yaml/N118.yaml`, `catalog/openness/D_convex.md` (one line in P137-Q7). The paper `paper/busemann-k-intersection-full` was written afterwards; it is final, and the sheet names it since 09:35 PT.

---

# Part 2: `constructor_A2.md` (recorded 22 December 2026, 09:48 PT)

## Verdict: VERIFIED for Theorems 2 and 3 and Corollaries 4 and 5; Proposition 1 has the hostile audit only

The status of N118 does not change (solved). None of these results is needed for the question. Numbers as in `constructor_A2.md`; "Theorem 1" is the theorem of part 1.

**Theorem 2 (stability for all bodies).** Let n ≥ 2, 0 < k < n/2 real, V_k(K) = (1/n)∫_S|F̂_K|^{n/k}dθ, d(K) = inf_E|K△E|/|K| over all centred ellipsoids E. There is c = c(n,k) > 0 with V_k(K) ≤ e^{−c d(K)²}V_k(B_K) for every origin-symmetric star body K ⊂ ℝⁿ. So |I_kK| ≤ e^{−c d(K)²}|I_kB_K| for integers k, if I_kK exists; for integers n/2 < k ≤ n−1, |I_kK| ≥ e^{c d(I_kK)²}|I_kB_K|. The exponent 2 is optimal.
**Theorem 3 (polar centroid bodies).** Let n ≥ 2, −1 < p < 2, K ⊂ ℝⁿ a star body, not necessarily symmetric, and Γ_pK the set with the radial function (|K|^{−1}∫_K|x·θ|^p dx)^{−1/p} (for p = 0: exp(−|K|^{−1}∫_K log|x·θ| dx)). Then |K||Γ_pK| ≤ |B||Γ_pB|, with equality if and only if K is a centred ellipsoid.
**Corollary 4 (Fourier mean bodies).** Let n ≥ 2, 0 < p ≤ n/2. (a) Among the measurable sets E of given finite volume, ∫_S(∫_0^∞ r^{p−1}|1̂_E(rθ)|²dr)^{n/p}dθ is largest for ellipsoids with any centre, and only for them. (b) The corresponding inequality for nonnegative χ ∈ L^s(ℝⁿ), s = 2n/(2n−p), with the extremal functions a(1+|φ(x)|²)^{−(2n−p)/2}, φ affine.
**Corollary 5 (Radon transform).** Let d ≥ 1, 0 < k < (d+1)/2 real, P = (d+1)/(d+1−k), Q = (d+1)/k. The norm of |∂_s|^{k−1}R from L^P(ℝ^d) to L^Q(S^{d−1}×ℝ), R the Radon transform, is (2π)^{k−1}2^{1/P}A_{d+1,k}; equality only for g(y) = c⟨M(1,y),(1,y)⟩^{−(d+1−k)/2}, c ∈ ℂ, M positive definite.
**Proposition 1.** The equality cases of Theorem 1 follow from the sharp Hausdorff–Young inequality alone, without Lieb's theorem on its maximizers.

## Files (part 2)

| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | 13dedf124fcd7836998ff0d7336de095 | frozen 08:20 PT, not changed since; errata below |
| `ADDENDUM_A2.md` | cb6ffe20c234b833ecf2a427cb64d161 | credit to Rubin; erratum F4 |
| `audit_hostile_A2.md` | 2fd2345e11c62f18b32e55a7983c3262 | hostile audit, 08:35–09:18 PT |
| `blind_statements_A2.md` | a0c0076662d70c52b2d5bc1f42104c48 | Theorems 2, 3 and Corollaries 4, 5 (level 1: statements, and the facts that may be used) |
| `blind_reconstruction_A2.md` | 7dc81a0e92582c480abd4ac731ef09fc | final version, 09:43 PT; complete proofs of all four statements. Read by the recorder in the state of 09:34 PT (md5 e407b273b1dc8d3c95b81d0fabcabd8e); since then Sections 0–5 changed only in the header, in remarks on the sources, in three reference numbers and in one half-sentence (2.3); Sections 6 (tests), 7 (literature) and the appendix are new. (The state of 09:27 PT had no proofs of the corollaries yet) |

`code_audit_A2/`, `code_blind_A2/`, `code_A/a2check.*`: numerical tests; no proof uses them.

## Checks (part 2)

| Statement | Hostile audit | Blind reconstruction (level 1) | On the sheet |
|---|---|---|---|
| Proposition 1 | VALID | not among its statements: **hostile audit only** | one sentence in "How it was checked", marked as such |
| Theorem 2, both parts | VALID | PROVED, given Theorem 1 and the local theorem; different proof | (f) |
| Theorem 3 with equality cases | VALID | PROVED, given Theorem 1; different proof for 0 ≤ p < 2 | (g) |
| Corollary 4 (a), (b) | VALID | PROVED, given Theorem 1 and the inequality of Haddad and Ludwig | (h) |
| Corollary 5 | VALID | PROVED, given Theorem 1 | (i), with proof |

- **On Proposition 1.** Its proof (Lemmas 1 and 2 of `constructor_A2.md`: a deficit on rays; a function that is Gaussian on almost every ray together with its Fourier transform is a Gaussian) has one check. The fact itself is safe: the blind reconstruction of part 1 (`blind_reconstruction_A.md`, Section 4) found the equality cases without Lieb's theorem, by another argument. That is the proof printed on the sheet, and it has both checks. Its last step also proves the statement of Lemma 2.
- **Third reading.** The recorder is the author of the hostile audit A2. He opened the blind reconstruction after his verdict had been sent (09:18 PT), and read Sections 0–5 line by line (09:30–09:36 PT): correct. He compared the final version with that state.
- **The two proofs of Theorem 2.** Both reduce it to the local theorem (`paper/busemann-k-intersection-local`, Theorem 4(a), same distance d) and to compactness: V_k(K_i)/V_k(B) → 1 implies d(K_i) → 0. *First:* the deficit on the rays gives f̂_i − G_i → 0 in L², G_i Gaussian on rays; tightness from star-shapedness and positive definiteness. *Second:* a fixed part of K_i lies in one ellipsoid of bounded volume (Fourier integral with a smooth radial profile, small determinants, Brascamp–Lieb–Luttinger); then one step of the iteration F ↦ |F̂|^{q−2}F̂, the lemma of Brezis and Lieb, uniform convexity, and the equality cases of Theorem 1.
- **The two proofs of Theorem 3.** *First:* the convex functional of part 1, used directly for all −2 < k = −p < 1. *Second:* for −1 < p < 0 Theorem 1 with k = −p; for 0 ≤ p < 2 exp(−E|X·y|^p) as a mixture of Gaussian functions (Poisson weights), random determinants and Steiner symmetrization, which is close to the method of Adamczak et al.; equality for one such p gives equality for −n/(n+1). Both reduce non-symmetric bodies to symmetric ones in the same way.
- **Independence, limits.** (1) The auditor had reconstructed the local theorem himself in an earlier task. (2) The blind reader did not have the exact wording of Theorem 1. He used it for even functions with "the constant that gives equality for F = |x|^{−n+k}"; this is a special case of Theorem 1, and he confirmed the constant by a test (d = 2, k = 1). (3) He had read `paper/busemann-k-intersection-local` (allowed). Its Remark 7.5 contains the central projection, the main idea of Corollary 5; so the proof of Corollary 5 was written independently, but its idea was not found independently.
- **Extra: a second proof of Theorem 1 for n ≤ 4.** All of part 2 rests on Theorem 1. The appendix of the blind reconstruction proves it, with the equality cases, for n = 2, 3, 4 and all real 0 < k < n/2, from Plancherel's formula, Riesz's inequality and Burchard's theorem; one of its steps, from 2k to k, works in every dimension. The recorder read it line by line and found no error. It has no other check, nothing depends on it, and it is not on the sheet.
- **Numerics (evidence only).** Theorem 2: n = 2, 3, 5, 8; Theorem 3: n = 2, 3, 4, 7; Corollary 4: n = 2, 4, 6; Corollary 5: d = 1, 2, extremal functions give 1 up to 10^{−3} or better. No counterexample.

## Errata to `constructor_A2.md` and `ADDENDUM_A2.md` (the files are not changed; exact text in `audit_hostile_A2.md`, Section 7)

- **F1** (Section 4, Theorem 2), *with a correction of the audit report itself.* For n = 2 the theorem follows from known results: the inequality is Lieb's inequality on the circle, and the remainder term follows from Chen, Frank and Weth (Indiana Univ. Math. J. 62 (2013), Theorem 1, all dimensions) by the duality argument of Carlen (Ann. Fac. Sci. Toulouse Math. 26 (2017), Theorem 1.1). The audit report calls this Carlen's theorem; but he states it for dimensions at least 3, and the circle has dimension 1. (Found at the merge of `paper/busemann-k-intersection-full`; checked in the source by the recorder. The sheet has the corrected wording.)
- **F2** (Section 4, Theorem 3). For −1 < p < 0 and symmetric K it is Corollary 4(a) of part 1. For n = 2 and symmetric K the inequality and its equality cases are the Hardy–Littlewood–Sobolev inequality on the circle: Lieb 1983 (p < 0), the logarithmic form (p = 0; Carlen, Loss 1992, Beckner 1993), the reversed form (p > 0; Dou, Zhu 2015, Theorem 1.2). The sets Γ_pK for −1 < p < 1 are due to Yaskin and Yaskina 2006; compare the L_p-intersection bodies of Haberl and Ludwig 2006. (Checked by the recorder: the logarithmic form is stated for spheres of every dimension, with its equality cases, in K. Okikiolu, arXiv:math/0603717, (1.1), with reference to both papers.)
- **F3** (Section 3.6(a)). The inequality there is Lemma 10 of Haddad and Ludwig (arXiv:2212.12194v3), for all nonnegative functions and not only for convex bodies; new is only the case of equality for sets.
- **F4** (addendum, item 1). New are, for d ≥ 2 and k ≠ 1, the best constant and the equality cases; but for 0 < k < 1 with integer (d+1)/k the best constant follows from Theorem 2.3 of Adamczak et al. by the central projection. d = 1: Lieb; k = 1: Christ.
- **F5** (Section 6). The item numbers of the sheet are out of date.

## Known and new (part 2)

- **Known.** Theorem 2: k = 1 (Drouot 2015, Theorem 2), n = 2 (from known results, F1); by this project before: small d(K), and k close to n/m, m ≥ 4 even. Theorem 3: p ≥ 1 (Lutwak, Zhang 1997, Theorem B); the inequality for 0 ≤ p < 1 and for −1 < p < 0 with integer n/|p| (Adamczak et al., Theorems 2.2, 2.3); n = 2 and symmetric K (F2). Corollary 4: convex E, p ≤ 1, integer n/p (Langharst, Manui, Zvavitch, Theorem 15); the inequality for all E, and for functions, with integer n/p ≥ 2 (`paper/busemann-k-intersection`, Corollary 7.2 and Proposition 5(c)). Corollary 5: k = 1 (Christ), d = 1 (Lieb), boundedness (Oberlin, Stein; Rubin for the one-sided operators), and F4.
- **New as far as we can tell** (constructor, auditor and blind reader; searches of 22 December 2026): the rest. Theorem 3 and Lutwak–Zhang give, by the remark of Langharst, Manui and Zvavitch after their Theorem 14, their inequality for polar mean zonoids for all p > −1; Corollary 4(a) answers their question whether (19) (number of version 3) can hold for any p > 1: yes for 1 < p ≤ n/2.

## Paper
`paper/busemann-k-intersection-full` contains part 2: its Theorem 4 and Proposition 6.1 are Theorem 2 and Proposition S here, Theorem 5 is Theorem 3, Theorem 6 is Corollary 4, Corollary 7 is Corollary 5; its Lemma 4.2 (equality cases without Lieb's theorem) is Lemma 2 and Proposition 1. Both paper audits read these proofs, too. The compactness statement (Proposition S) was reconstructed (Proposition 3 of the blind reconstruction); Lemma 4.2 was not, see "On Proposition 1".

## Open (part 2)
Corollary 4 for n/2 < p < n. For which K is I_k(I_kK) a dilate of K, if 2 ≤ k < n/2?

## Recorded (part 2)
22 December 2026, 09:48 PT: sheet N118 (new subsection "Related sharp inequalities" with (f)–(i); credits in "Previous results"; the remainder term near the ellipsoids moved to the results that are now contained in (f); `problem.tex` md5 7dbc54c01c996b22d080a85d79b2084f, 12 pages; the sentence on the paper `busemann-k-intersection-full` brought up to date), `/tmp/coord/log/N118.md`, `/tmp/coord/progress/N118.md`, `/tmp/coord/yaml/N118.yaml`, `catalog/openness/D_convex.md` (one line in P137-Q7).
