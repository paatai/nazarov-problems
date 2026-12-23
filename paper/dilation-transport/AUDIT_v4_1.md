Curated by Paata Ivanisvili

# Paper audit 1 of version 4 — `paper/dilation-transport`

22 December 2026, 07:33–07:55 PT. Audited file: `main.tex`, md5 `612149d660355a602bbb15f22b837a21` (the same at the start and at the end); `main.pdf` has the text of this file (37 pp.). Version 3 (md5 `2cc9a5ce357e019d58ff7f80274c8571`, commit 4f0751b7) is taken as audited. Every line of the difference between the two versions was read. The report of the other auditor of version 4 was not opened.

## 1. Verdict: ACCEPT WITH FIXES

0 FATAL, 0 MAJOR, 11 MINOR. No statement has to be changed. All proofs of Section 11 are complete and correct. The fixes are in `code_audit_v4_1/fixes.diff` (15 replacements, tested together: `patch -p1` inside the paper folder, three pdflatex runs, no warnings, 37 pp.).

| Statement | Proof complete and correct? |
|---|---|
| Theorem 1.7 (a), (b) | yes |
| Corollary 1.8 | yes |
| Lemma 11.1 (exceptional null sets, Borel source sets) | yes; the paragraph "Source sets that are not closed" in Section 8.2, on which it rests, was checked again and is correct |
| Lemma 11.2 (transport rays) | yes; all citations of the memoir were checked in its text, see Section 3 |
| Lemma 11.3 (potential without moments) | yes |
| Lemma 11.4 (a), (b), (c) | yes |
| Proposition 11.5 (a), (b) (uniqueness) | yes, after the wording "outside a null set" is added (F2) |
| Remark 11.6 (a) (equality in the ball) | yes |
| Remark 11.6 (b) (whole segments do not suffice for Monge's map; before this audit read by the writer only) | yes; the reference to Proposition 11.5 is missing (F8) |
| Remark 11.7 (a)–(c) | correct |

**What "by transport" means.** The description is honest. The abstract, Section 1.6 and Remark 11.7 say that for n ≥ 2 the proof cuts μ into the transport rays, that these are Klartag's needles, and that this is a localization argument; Remarks 8.12 and 10.4 and Problem 12.1 agree with this. Section 1.6 also says the two things that a sceptical reader would add: the passage of Bobkov and Nazarov contrasts transference plans with localization, and for C ⊂ A_δ condition (1.9) holds for every map, so that for (1.4) itself the map contributes only the decomposition. Section 1.9 says that the step from dimension one to dimension n is standard. The title claims dimension one only. One gap: Section 1.3 announces the result for Monge's map without this remark (F3).

## 2. Issues (all MINOR)

- **F1 (Section 11.1).** M_α is used for α up to ∞ (α = κ/(1−dκ) can exceed 1), but Section 1.1 defines it only for exponents ≤ 1. "The ∞-concave functions are the constants" is true on relatively open convex sets only. Both are repaired in the definition.
- **F2 (Section 11.5, Proposition 11.5(b) and the text after it).** T is defined by (11.5) for almost every x and by T(x) = x elsewhere; so it is nondecreasing on C ∩ I only outside a null set, and the hypothesis of the uniqueness statement must allow this. Otherwise the proposition would not literally apply to the map of Theorem 1.7.
- **F3 (Section 1.3, last sentence).** Add that for n ≥ 2 the proof for Monge's map is also a localization argument.
- **F4 (Section 1.3).** "Two of them are classical … A third classical map": reworded.
- **F5 (Remark 10.4).** "The map satisfies the implication for every source set C" can be read as one map for all C. The map depends on C.
- **F6 (Remark 8.12).** The needles must be *probability* measures on *disjoint* segments; otherwise "gives C the mass μ(C)" and "form together one map" are not correct.
- **F7 (Problem 12.1(b)).** "Can be proved in this way" is unclear; replaced by "without such a decomposition".
- **F8 (Remark 11.6).** In (a) and (b) the maps are identified as Monge's map by Proposition 11.5; add the reference.
- **F9 (Section 1.1).** Klartag states the inequality for manifolds of class CD(0,N), not for all weighted manifolds.
- **F10 (Lemma 11.2(c); proof of Theorem 1.7).** For a Lebesgue measurable B the number λ_I(B) is defined only for ν-almost every I (so in the memoir). In the case μ(C) = 1 part (a) is not mentioned.
- **F11 (Section 1.5).** "This information is sufficient" follows a sentence on *more* information; say "the density on the initial pieces is sufficient".

Optional, not in the diff: Remark 8.12 is no longer referred to and repeats Section 1.6 and Remark 11.7(b). It is the last item of Section 8, so deleting Section 8's subsection "Needle decompositions" would change no other number.

## 3. The proofs, step by step

**Lemma 11.1.** T = F^{-1}∘F_D is defined and continuous where 0 < F_D < 1, so D′ is a Borel set; m(D∖D′) = 0, hence F_{D′} = F_D and the plan of D′ is T. D′ ⊂ A ∩ I, and (I_T) holds for every x ∈ D′. T does not depend on the choice of the order. The Borel case of Theorem 1.2: the inequality passes to the closure of C by continuity of T; B ∩ C̄ is a null set (density points of B; the zeros of F_C − F in K∖C at which the derivative is −p ≠ 0 are isolated); the gaps of C̄ satisfy μ(C ∩ J) = 0, so t_J, Γ^± and the share identities are unchanged. ✓

**Lemma 11.2.** Checked in the text of arXiv:1408.6322 (v1 is the only version):
- Definition 1.1 and Theorem 1.4 need a geodesically convex manifold with a smooth positive weight, class CD(κ,N) with N ∈ (−∞,1) ∪ [n,∞], and an arbitrary 1-Lipschitz function. Neither completeness nor finite mass is assumed. For N = n the weight must be constant, which is the case here. An open convex set with Lebesgue measure is of class CD(0,n). ✓
- Lemmas 2.3, 2.4, 2.5 are (a): rays are segments, u is differentiable in their relative interior, and such a point is on one ray only. ✓
- Lemma 4.2 is (b). Its section fixes a maximizer u, but the proof uses only that the points of `Ends[u]` are relative boundary points of non-degenerate rays, Lemma 3.15 (countably many ray clusters) and Lemma 3.8 (end points of a cluster are a null set); the last two are stated for every 1-Lipschitz function. The set E of the paper is `Ends[u]`. ✓
- Ψ″ ≥ (Ψ′)²/(n−1) is concavity of e^{−Ψ/(n−1)}. ✓ The case n = 1 is elementary. ✓

**Lemma 11.3.** Restriction to balls, Kantorovich–Rubinstein duality with an attained potential, tightness, locally uniform convergence of the potentials, and the fact that points of supp γ are limits of points of supp γ_{R_k}. ✓

**Lemma 11.4.** (a) If x or y is not in S, then x = y, because x, y ∉ E almost surely; so μ_C = μ on K∖S, and θ < 1 gives μ(K∖S) = 0. ✓ (b) Z > 0, ∫Z dν = μ(S) = 1. Hölder's inequality for −1/n < α < 0: α/β = 1 + α/q ∈ (1/n, 1), the exponents β/α and −q/α are conjugate, and the power 1/α < 0 reverses the inequality; this is (11.4). The exponents give β = κ/(1−κ) in all cases, also κ = 1/n and κ = 0. ✓ (c) Testing with all measurable families of rays and rational r. ✓

**Theorem 1.7.** Reduction to the affine hull; measurability of T through u(T(x)) and ∇u(x); push-forward by (11.3); u(T(x)) ≤ u(x) from Lemma 11.4(c), which gives (a), and optimality by duality if the first moment is finite. In (b) the exceptional set lies in a Borel null set, which is a null set for almost every μ_I; then Lemma 11.1 on almost every ray and integration. ✓ The remark on cyclical monotonicity and "infinite first moment is possible for κ ≤ −1" are correct (tails of order r^{1/κ}).

**Corollary 1.8.** A_δ is universally measurable (Bobkov–Nazarov, p. 57, checked). T(x) ∈ K almost everywhere, and [x,y] ⊂ K contains x ∈ A_δ. ✓

**Proposition 11.5.** (a) w = u₁ − u₂ increases from y to x along γ₁ and decreases along γ₂; so all four distribution functions agree and w(x) = w(y) for γ₁-almost all pairs. Hence u₂ and ½(u₁+u₂) satisfy (11.2) with γ₁, and three unit gradients give ∇u₁ = ∇u₂ almost everywhere on the connected open set K. No integrability of w is needed. ✓ (b) T_i(x) ∈ π(x) almost everywhere, T_i pushes the normalized μ_I|_C forward to μ_I for almost every I, and the monotone map is unique up to null sets. ✓

**Remark 11.6.** (a) 1−δ+δs−r − (1−δ)(r/s−r) = (1−δ)(1−r/s) + δ(s−r) ≥ 0 for 0 ≤ r ≤ s. ✓ (b) T(x) < x, u(x,y) = x, the rays are the lines parallel to the x-axis, and the product measure has a density and gives Ĉ the mass 1−m < 1; so Proposition 11.5 applies, and Corollary 7.2 gives the example with κ = 0. ✓

**Theorem 1.9 on the rays (end of Remark 11.7(c)).** (A∩I)_δ, taken in I, contains C∩I, and φ is nondecreasing. ✓

## 4. Sources of the new citations

- *Klartag, published version* (author's page, layout of the Memoirs volume), Section 5.3, (2): for geodesically convex weighted manifolds of class CD(0,N), N ∈ (−∞,0) ∪ [n,∞], of mass one; "suggested to us by S. Bobkov"; "a direct generalization to the Riemannian setting of the proofs in [8] and [23]". This is what the paper says. It is (1.4) with δ = 1−ε (a strict instead of a non-strict inequality in the definition of the set; no difference in the limit). The word "dilation" does not occur in the arXiv version. Corollary 4.7: uniqueness of the maximizer with a first moment. ✓
- *Tsuji*, arXiv:2104.04705: Section 3.2 uses f = 1_A − θ₀ for the dilated set A; Section 4 uses the same decomposition; Remark 4.2 is quoted correctly. ✓
- *Feldman–McCann*, Theorem 1.2: uniqueness among optimal maps with a monotonicity condition on rays, for L¹ densities with compact support. ✓
- Bibliographic data of the six new entries (Amb, CFM, EG, FM, TW, Vil) agree with Crossref, as far as it lists them (it gives no volume number for Amb and Vil). Villani, Theorem 1.14: not opened by me; the theorem of Kantorovich and Rubinstein is standard.
- One further search for earlier work on Theorem 1.7(b) found nothing. This was a short search.

## 5. Numerical checks (evidence only; `code_audit_v4_1/`)

- `check_v4.py`: inequality (11.4) for 200 000 random parameters; the exponent β; condition (1.9) in Remark 11.6(a). No violation. A coarse test with random sets A on the rays of the ball agrees with the theorem up to the grid error.
- `check_needles.py`: the step on one needle. For 722 random pairs of a κ-concave density (κ from −2 to 1/2) and a source set with up to five gaps, the largest μ(B) under (1.9) was computed by linear programming, exactly for B replaced by a piecewise constant density. The smallest value of μ(A) − φ(μ(C)) is 3·10^{−6}. (A first version left the grid cell that contains T(x) without a constraint and showed values down to −0.01; this was the error of the grid.)

## 6. Rules and form

Author line, pdfauthor and the Acknowledgments sentence are as required; no other names of tools or companies, no e-mail addresses. Abstract: 1888 characters. No warnings and no overfull lines. The numbers in the headings (Theorems 1.2, 1.4, 1.5, 1.7–1.9) and in the note on version 4 are right. A comparison with version 3 confirms the list in `REVISIONS.md`: nothing else was changed.

## 7. Optional: weighted manifolds (needs a second check before it is used)

`code_audit_v4_1/optional_manifolds.diff` adds Remark 11.8. It applies to the audited file and also after `fixes.diff`; both ways it compiles without warnings.

*Statement.* Theorem 1.7 holds on every geodesically convex weighted Riemannian manifold (M,d,μ) of class CD(0,N) with μ(M) = 1, N ∈ (−∞,0) ∪ [n,∞], n = dim M ≥ 2, κ = 1/N, if [x,y] is the piece of the transport ray between x and y. So Klartag's inequality, too, follows from the initial pieces of the segments of one map.

*Proof.* (i) M is σ-compact and Polish. Let K_j be compact sets that exhaust M; take optimal couplings of the normalized restrictions to K_j with 1-Lipschitz potentials on K_j, extend these to M, and normalize them at one point. By equicontinuity a subsequence converges uniformly on compact sets, the couplings are tight, and the identity u(x) − u(y) = d(x,y) passes to supp γ as in Lemma 11.3. (ii) Lemma 11.2(a), (b) is stated in the memoir for such manifolds, and Theorem 1.4 of the memoir applies to μ itself. Almost every needle has finite mass, because the integral of the masses is at most 1, and a density f = e^{−Ψ} with Ψ″ ≥ (Ψ′)²/(N−1). So f^{1/(N−1)} is concave for N ≥ n and convex for N < 0, and log f is concave for N = ∞. Since κ/(1−κ) = 1/(N−1), the normalized needle is κ-concave by Borell's theorem in dimension one. (iii) Lemma 11.4(a), (c), the definition of T by (11.5), with T(x) = exp_x((u(T(x))−u(x))∇u(x)), and the proof of (a) and (b) are unchanged, because every ray is isometric to an interval. ∎
