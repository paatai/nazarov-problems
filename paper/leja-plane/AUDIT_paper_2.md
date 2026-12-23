Curated by Paata Ivanisvili

# Paper audit 2 — `paper/leja-plane`

Object: "Lebesgue constants of Leja points in the plane: the disc, convex arcs and general compact sets", draft 1 of 22 December 2026, `main.tex` md5 9768b8df218b76df8e8c6421f9f3c640 (714 lines), `main.pdf` md5 3d1016d8f56ebd4c8c2059c0481e05d9 (15 pages). Problem N162. Audit from 06:58 to 07:20 PT, 22 December 2026. Independent of paper audit 1, which I have not opened.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 7

Every proof was read line by line, as if it were new. All statements are correct as they stand, and all proofs are complete. The seven fixes concern credits, one sentence on novelty, and one constant; none of them touches a theorem.

**The statement with only one earlier check.** Theorem 2 for turning between arctan(1/6) and π/4 (Lemmas 4.2, 4.3 and Section 4.3): **the proof is complete and correct.** I checked every line, in particular the points named in `STATUS.md`:
- *Lemma 4.3, |x| > |Q|.* For p ∈ [P,Q] the direction of x−p lies between those of x−P and x−Q, so it differs from the direction of Q−P by at most π/4, and −Re((Q−P)²/(x−p)²) ≤ 0. The inequality |x−Z| ≤ |x| uses convexity only through ψ_P ≤ ψ_Q ≤ ψ. Since cos is decreasing on [0,π/4], cos(ψ−ψ_Q) ≥ cos(ψ−ψ_P). |Q−Z| = α|Q−P| ≤ |Q| is right, because α(|P|+|Q|) = |Q|.
- *Lemma 4.3, |x| ≤ |Q|.* (e^{4/15}−1)/√2 = 0.2161 < 0.217, and 0.217·exp(e^{2/15}) = 0.6803 < 0.69.
- *Law of the reference point.* After a change of the pair the law is again (α_{s+1}, β_{s+1}); α_{s+1} > α_s because |P| decreases; the transition probability lies in [0,1]; the pairs do not depend on the random choices, so e_j is the expectation used in the text.
- *Both bounds for one choice.* The bound for the number S of changes holds for all choices; only the bound for Π is an average. So one choice satisfies both.
- *Constants.* 1/e = 0.36788 < 2.76·2/15 = 0.368; T ≤ (D/Δ)² also if x_q is nearer to x_0 than all other points; S ≤ 1 + 15 log(D/Δ); 7.52 < 8.

## Statements

| Statement | Verdict | What was checked |
|---|---|---|
| Theorem 1 (disc) | correct | Lemmas 5.1–5.7, Proposition 7, Sections 5.7 and 5.8, all cases, τ = 1 and n small included |
| Theorem 2(i), (ii) and the remark after it | correct | see above; the reduction (Lemma 4.1) also for k = 0; the case q' = 0; the last sentence of (ii) |
| Theorem 3, (1.6) | correct | (3.1), Lemma 3.1, (3.3), the recursion B_{t−1} ≤ B_t + (C_1/t) log N, B_n ≤ C_1 log N from β_0 = 0; constants depend only on A, b, τ, c |
| Theorem 3, (1.7) | correct | energy of the smoothed counting measure, mixed energies, Cauchy–Schwarz for measures of total mass 0, the term j = k |
| Theorem 4 | correct | product formula for |L_{k,n}(x_n)|, both bounds in (1.8), the count εN² |
| Proposition 5 | correct | both directions; w_n = T_n − (interpolant of T_n); Fekete points |
| Proposition 6 | correct | Harnack's inequality on Ω ∪ {∞}; Fourier coefficients on |z| = R |
| (P1)–(P3), Lemmas 2.1, 2.2 | correct | bounded components, regularity from (H) |
| (F1)–(F6) | correct | (F1) compared with the source; (F6) is proved with y²/s² and stated with 4y²/s² (fix 5) |
| Examples in Section 1 | correct | turning of the bent segment is π−β; finite unions of uniformly perfect sets; diam(K)e^{nG(δ)}/(τδ) ≥ 4n/τ |

Points of the proof of Theorem 1 that I examined with special care: the choice of the pole p (needs n ≥ 4: 2π(n+1) < 8n); the reference points exist for every rule (smallest angles 0.55, 0.97, 0.23, 0.76, all > π/100); an event decreases log a + log b by at least log(20/19) except (S3), which occurs at most once; the case |ξ*| < d/16, in which b is never replaced; the sum of Φ over kept nodes is bounded uniformly in a/b; the law of the path at (R), (L), (U); in Section 5.8, Case 2, the density is at most 2/h < 2n³, and the interior nodes contribute O(log n).

## Numerical tests (own programs, `code_audit2/`; evidence only)
- `convex_arc.py`: inequality (4.3) on random arcs and on the critical family (P, 0, Q on one line, x seen under π/4): maximum 0 up to rounding. I_τ by dynamic programming, up to q = 150, distances over many scales, log(1/τ) = 0, 0.1, 1, 3: the largest exponent needed is 0.7, far below 8 + 15 log(1/τ). The random rule of the proof, with the exact laws: E log Π ≤ log 4 + 3.76 log T, S ≤ 1 + 15 log(D/Δ) and T ≤ (D/Δ)² in 20000 configurations.
- `half_plane.py`: (F1)–(F6) with 4·10⁶ samples each; the sum of Φ⁺ over a dense hyperbolic net of kept points for 2^{−14} ≤ a/b ≤ 2^{14}: at most 1.2; the whole switching procedure for τ-Leja sequences of the closed disc with up to 182 nodes in the open disc, τ = 1, 0.9, 0.5, 0.1, 0.01, n ≤ 240: every prescribed reference exists in G_j, cost − log R ≤ 2.19 < log 9, E ≤ 1.3·log(4n/d).
- `leja_growth.py`: product formula of Theorem 4 with an error below 10^{−10}; Λ_n for n ≤ 320 on seven sets, covered and not covered by the paper: no growth faster than about n.

## Citations, compared with the originals unless stated otherwise
- Andrievskii–Nazarov: Theorem 2 with κ, G(δ), (3.1), Lemmas 1 and 2, Elementary Inequality 1, the quotation in Section 1.1. Correct. They say "τ-quasi Leja" (fix 1) and use a weighted multiplicative average (fix 4).
- Pouchol, arXiv:2607.01836v2: Theorem 1.1 (all τ, nonpolar K), exponent 1+γ*, (12), Section 3.1. Correct.
- Pritsker: Theorem 2.2, Corollaries 2.3 and 2.5. Correct. Steinerberger: the average of log‖w_n‖ is at most (log N)/2; this is a step in the proof of Theorem 2 there, not a stated result (fix 3).
- Carleson–Totik: Theorem 1.7 (condition b) implies uniform Hölder continuity for every compact set) and pp. 562–563 (uniformly perfect sets, with Pommerenke, Theorem 1). Correct.
- Siciak, (2.12): 0 ≤ G − log(|Q_n|^{1/n}/M_n) ≤ K(z) log(M_n/d). Correct.
- Irigoyen, Theorems 1 and 2; Ounaïes, Theorem 1, and there the results of Calvi–Phung and Chkifa; Calvi–Phung on Alper-smooth curves (from the thesis version of the paper, Theorem 1.13); Białas-Cież–Calvi (definition; points inside K); Chui–Zhong (table for n ≤ 2^{21}). Correct.
- From abstracts and quotations only: Totik 2023 (all τ, positive capacity), Taylor–Totik (outer boundary a finite union of C² arcs), Götz. Correct as far as visible. Saff–Totik, Lemma I.1.8, was not at hand; the fact is standard.
- Bibliographic data: the 16 journal articles agree with Crossref (Carleson–Totik: with the journal).
- Novelty: arXiv up to 18 December 2026 and a web search; no other text has a polynomial or subexponential rate for Leja sequences on such sets in the plane.

## Comparison with the sheet and with the targets
The paper claims nothing beyond the sheet N162 (md5 786ca3c540c7d25bc2836cabdd7e9264). The theorem on smooth outer boundaries (sheet, item (b)) is not in the paper, and no sentence of the paper contradicts it. The corrections required in `leja-complex-2/AUDIT.md` and `leja-complex-3/AUDIT.md` are included, except the credit for the random formulation (fix 4).

## Fixes (`code_audit2/fixes.diff`, md5 5841ef14d621f8d381003dba91f24d15; `patch -p1` inside the paper folder)
1. Section 1.1: the name "τ-quasi Leja" of Andrievskii–Nazarov is added.
2. Section 1.3: "He also proves" → "The same preprint proves, for all τ, that".
3. Section 1.3: the averages of log‖w_n‖ on the circle are "contained in the proof of [St, Theorem 2]".
4. Section 1.4, credit: Andrievskii–Nazarov take a weighted geometric mean over the admissible choices; the form with a random reference point is Pouchol's, Section 3.1.
5. (F6): y²/s² in place of 4y²/s², as proved; accordingly 100, 0.04, 400, 1/4 in place of 400, 0.16, 1600, 1 in the proof of Lemma 5.4.
6. Bibliography: arXiv:2607.01836v2, since the numbers of v2 are used.
7. Section 1.3, novelty of Theorem 1: the known special cases are not only τ = 1 with a start on the circle. Our earlier paper [9] has K = 𝕋 for all τ (its Theorem B(ii)), and τ = 1 with a start in the open disc for all K with 𝕋 ⊂ K ⊂ closed disc, with an exponent that depends on the start (its Theorem C). Both are now named, and the sentence "As far as we know … are new" is adapted.

With the fixes the file compiles in three runs without warnings, undefined references or overfull boxes; 15 pages; md5 of the patched `main.tex` ee16fed2b09384d41a3873a5b07035b5.

## House style
Author line, pdfauthor, unnumbered Acknowledgments with the disclosure sentence exactly once: correct. No other names of products, companies or assistants, no e-mail address, no web address, no internal jargon.

## Optional, not in the diff
The condition n_0² ≥ 2e²/τ in Section 5.8 follows from n_0 ≥ 4 and n_0 ≥ 4e²/τ.
