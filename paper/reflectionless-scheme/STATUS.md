Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-scheme

Status: DRAFT, paper audit pending

- **Title:** Reflectionless measures and the David–Semmes theorem in all dimensions. **Version** 1, 29 December 2026, 21:27 PT, 11 pages, 17 references, `amsart`. No programs: nothing in the proof is numerical.
- **md5:** `main.tex` `5ccfaf8744e4fdb460d28be019e99a95`, `main.pdf` `a231f20afbaff2b1e2d500bbcbdeec95`.
- **Problem:** N051 (sheet `problems/N051-flatness-of-ad-regular-reflectionless-measures-f/`, Theorem S). Target: `targets/reflectionless-scheme-all-dimensions/`.

## Sources

| file | md5 | used for |
|---|---|---|
| `targets/reflectionless-scheme-all-dimensions/constructor_S.md` | f23f0d05ebdc4a7b3d80de88c52813cd | statement, Lemma 3.2 (the smallest space that carries a bad measure), Lemma 5.1, comparison with the literature |
| `n051_blind_reconstruction.md` | 682536f205a6eeec10d98f43e69e6aa5 | Lemmas 2.1, 2.2, 3.1, 4.1, the counting in Section 6 |
| `n051_audit_hostile.md` | 193c367abc4239986f88ce26ba517569 | corrections S1 to S4, Remark 6.3, credits |
| `paper/flat-reflectionless-measures/main.tex` | 78e1248686ea3304008118bb7c45750e | Theorem 3 is quoted; nothing else |

The proof is a mix of the two proofs. The compactness part follows the constructor, the counting follows the blind reader (geometric decay of the non-flat cells below a cell without large oscillation); this is shorter than the pointwise counting. New in this version: the induction in Corollary 5.2 runs over the radii 2^(-i-1)s instead of all radii; the dyadic cells are those of Käenmäki, Rajala and Suomala (exact partitions, explicit constants); that a measure of the class on an n-plane is flat is read off from Theorem 3.

## What is new, and what is not

- Theorem 1 (bounded Riesz transform implies uniform rectifiability, all 1 ≤ n < d) is **known**. The paper says so in the abstract, in the title of the theorem and in Section 1.5.
- The scheme for all n under the assumption that the classification holds is due to Jaye and Nazarov (2019, Proposition 3.1 and Section 7). The paper says so in Sections 1.2 and 1.5.
- (F2) is a special case of Theorem 3 of `paper/flat-reflectionless-measures`. (F1) is a known argument.
- New as far as we know: (F1) and (F2) can take the place of the classification in the scheme of Jaye and Nazarov, for all 1 ≤ n < d.
- Not proved: the classification of the regular reflectionless measures for 2 ≤ n ≤ d-2. It stays open.

## Points for a paper auditor

1. Lemma 2.1: limits of measures that are only almost reflectionless; bounded supports with diam E_j > j.
2. Lemma 3.2: choice of the smallest space W; the blow-up stays in the class (3.3).
3. Lemma 4.1: the ball F depends on Q_0 and not on Q; sign in I_Q = -∫ φ_Q g dμ; Schur's test.
4. Corollary 5.2 and Section 6.1: order of the constants; no constant depends on a later one; C_R enters only through C_bad.
5. Proposition 6.2: property (b) and the induction from m-N to m.
6. External results that are quoted, not proved: Theorem 3 of `paper/flat-reflectionless-measures`; the dyadic cells; the theorem of David and Semmes (Part I, Theorem 2.4 of their book of 1993), including the statement that θ and M depend only on the constants in (6.4). The book was not at hand; the place was compared with five other sources in `catalog/recheck/deep_check_N046_A.md`, and the statement with arXiv:2306.12933, Theorem 1.0.4 (which does not speak about the dependence of the constants).
7. References to sections and numbers in the papers of Tolsa (2015), Nazarov, Tolsa and Volberg (2014), Jaye and Nazarov (2014, 2019) and in the preprint of 2026.
