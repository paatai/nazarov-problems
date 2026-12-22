Curated by Paata Ivanisvili

# Short paper audit 2 of `paper/dilation-transport`, version 4 (N105)

22 December 2026. FINAL, 07:45 PT (work from 07:34 PT).

| File | md5 |
|---|---|
| audited `main.tex` (37 pages) | 612149d660355a602bbb15f22b837a21 |
| `code_audit_v4_2/fixes.diff` | 9b291ebf282f379d6d69963f222bd592 |

Scope: every line of `git diff 4f0751b7 -- main.tex` (version 3 is final and audited). The diff changes only the places that `REVISIONS.md` lists. A fresh build has the same text as the PDF in the folder, no warnings, no undefined references, no overfull or underfull boxes; all printed numbers in headings (Theorems 1.7, 1.8, 1.9) are right. I have not opened `AUDIT_v4_1.md`.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 9 MINOR)

Theorem 1.7, Corollary 1.8, Lemmas 11.1–11.4, Proposition 11.5 and Remarks 11.6 and 11.7 are correct, and the proofs are complete. The abstract and the introduction claim nothing beyond them. They say in the right place that for n ≥ 2 the proof is also a localization argument.

## 1. What was checked

Every step below was derived again.

| Place | Result |
|---|---|
| Lemma 11.1 | Correct. D′ is a Borel set and has the same plan as D, because m(D∖D′) = 0. It needs Theorem 1.2 for Borel source sets; I derived that passage (end of Section 8.2) again: (I_T) passes to the closure of C, B ∩ C̄ is a null set, and the share identities hold with Γ^± defined by C. The order of the line does not matter |
| Lemma 11.2(a) | Correct; Lemmas 2.3–2.5 of the memoir, compared with the text |
| Lemma 11.2(b) | Correct. Lemma 4.2 of the memoir is stated for a maximizer u, but its proof uses only Lemmas 3.8 and 3.15, and both are stated for every 1-Lipschitz function |
| Lemma 11.2(c) | Correct. Theorem 1.4 of the memoir assumes only n ≥ 2, a geodesically convex weighted manifold of class CD(κ′,N) and ‖u‖_Lip ≤ 1; no completeness, no finite mass, no moment. Open convex sets with constant weight are his Example 3.22. For N = n, κ′ = 0 the needles have Ψ″ ≥ (Ψ′)²/(n−1), that is, f_I^{1/(n−1)} is concave. For n = 1 the direct argument is right |
| Lemma 11.3 | Correct. Weak limits of the couplings of the restrictions to balls; points of supp γ are limits of points of supp γ_{R_k} |
| Lemma 11.4(a) | Correct. Off S the coupling is the identity, so μ_C = μ on K∖S, and θ < 1 gives μ(C∖S) = 0 and then μ(K∖S) = 0 |
| Lemma 11.4(b) | Correct. For α < 0: α > −1/n gives 1/β < −1 and α/β = 1 + α(n−1) ∈ (1/n, 1), so Hölder with the exponents β/α and −q/α is allowed. β = κ/(1−κ) also for κ = 1/n. Control: (11.4) for 10^6 random cases, all signs of α and α > 1 (`check_v4.py`) |
| Lemma 11.4(c) | Correct. The σ-finiteness of ν is not needed, because ϱ is a probability measure |
| Proof of Theorem 1.7 | Correct: reduction to the affine hull (also dimension one and point masses), measurability of T, push-forward, u(T(x)) ≤ u(x), optimality with a finite first moment, integration over the rays |
| Corollary 1.8 | Correct |
| Proposition 11.5 | Correct. (a) needs no moment: w = u₁ − u₂ has the same distribution under μ_C and μ. (b) correct |
| Text after Corollary 1.8 | Correct. The first moment is infinite only for κ ≤ −1 (the density decays like \|x\|^{1/κ−n}) |
| Remark 11.6(a) | Correct; equality for κ = 1/n |
| **Remark 11.6(b)** (so far read only by the writer) | Correct: T(x) ≤ x in Theorem 1.4, and Proposition 11.5(b) identifies the map |
| Remark 11.7, Remarks 8.12 and 10.4, Problem 12.1, Sections 1.1, 1.3, 1.5, 1.6, 1.8, 1.9, abstract | Correct after the fixes. No sentence of the unchanged text has become wrong by Theorem 1.7 |

## 2. Issues, all MINOR (11 replacements in `fixes.diff`; tested, 37 pages, no warnings)

1. **Section 1.1.** "In this way Klartag states the sharp inequality" says as a fact what Remark 11.7(c) marks as our understanding.
   *Old:* can replace the localization lemma; in this way Klartag states the sharp inequality also on weighted Riemannian manifolds [§5.3, (2)].
   *New:* can replace the localization lemma. Klartag states the sharp inequality also on weighted Riemannian manifolds [§5.3, (2)]; see Remark 11.7(c).
2. **Remark 8.12.** The plans of the needles form one map only if the needles are disjoint.
   *Old:* into κ-concave measures on segments. *New:* into κ-concave probability measures on pairwise disjoint segments.
3. **Remark 10.4.** The map depends on C.
   *New:* for every source set C they are the transport rays of one map from μ_C to μ, and this map satisfies the implication (1.6).
4. **Section 11, first paragraph.** α and β are the end points of K in the rest of the paper; say that they are exponents here.
5. **Sections 1.1 and 11.1.** The means M_κ are defined in Section 1.1 only for κ ≤ 1, but α = κ/(1−dκ) in Section 11.1 can be larger, and so can γ in the proof of Proposition 8.10 (unchanged text).
   *New:* Section 1.1 defines M_κ for all κ ∈ [−∞,∞], with M_∞(u,v;t) = max{u,v}; the clause "where M_∞(a,b;t) = max{a,b}" in Section 11.1 is then not needed.
6. **Proof of Lemma 11.4(b).** "By Lemma 11.2(c) and (a)" can be read as Lemma 11.2(a). *New:* "and part (a)".
7. **Remark 11.6, beginning.** Say why the maps are Monge's maps: by Proposition 11.5(b).
8. **Remark 11.6(b), last sentence.** The reason is missing. *New:* "So, by Corollary 7.2, for no n ≥ 2 can the initial pieces in (1.9) be replaced by the whole segments [x,T(x)], already for κ = 0."
9. **Section 1.9, Monge's map.** The decomposition of measures along the segments goes back to Sudakov; the papers cited there say so. *New:* one clause and the reference (V. N. Sudakov, Proc. Steklov Inst. Math. 141 (1979), 1–178; data from the lists in [CFM] and [FM]).

## 3. Sources and credit

| Citation | Result |
|---|---|
| [Kla], arXiv version: Definition 1.1, Theorems 1.2, 1.4, Lemmas 2.3–2.5, 3.8, 3.15, 4.2, Corollary 4.7 | opened; statements and numbers right. Corollary 4.7 assumes a first moment and that f vanishes nowhere, which holds here |
| [Kla, §5.3, (2)], published version | not accessible to me today. The arXiv version contains nothing on dilations, as the paper says. The description agrees with the quotations in the hostile audit of the target and with Theorem 1.1 of [Tsu], which attributes the inequality to Klartag with the same range of N |
| [Tsu, Remark 4.2, Theorem 1.1] | opened; right |
| [FM, Theorem 1.2] | opened (author's page): L¹ densities with compact support, uniqueness among the optimal maps that are monotone along rays. Right |
| [Vil, Theorem 1.14] | Kantorovich–Rubinstein; right |
| Data of [Amb], [CFM], [EG], [FM], [TW], [Kla], [Tsu] | agree with Crossref |

The sentences on novelty are fair: new is Theorem 1.7(b), the step from dimension one to n is called standard, and the removal of the moment condition a small addition.

*The question of the source.* The wording "in this literal sense … a positive answer for every n; but for n ≥ 2 the proof is also a localization argument" stands in one sentence in Section 1.6 and is repeated in the abstract. This agrees with the status "partial" of N105.
