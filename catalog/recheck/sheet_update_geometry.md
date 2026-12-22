Curated by Paata Ivanisvili

# Sheets brought up to date after the second literature sweep: group "geometry"

Sources of the corrections: `sweep2_D.md`, `sweep2_E1.md`, `sweep2_E2.md`. Work done on 21 December 2026 (Pacific time).

**Result.** 36 problems: 32 sheets changed, 4 unchanged (N104, N105, N106, N138). No status word changes. All changed sheets build with 0 overfull boxes and 0 undefined references, and the pages with new text were looked at. Index snippets for 25 problems are in `/tmp/coord/yaml/`, one log line per changed sheet is in `/tmp/coord/log/`. A dry run of `apply_yaml.py` on a copy of `problems.yaml` succeeded. Since these are changes of credits and references only, `KEEP_RECORDED=1` is appropriate when they are applied.

"Yes" in the third column means: the statement was read in the paper itself, with theorem number and hypotheses. Exceptions are named.

## Table

| Problem | Change made | Source checked | Open doubts |
|---|---|---|---|
| N101 | The three proofs are called "claimed, unrefereed"; a duplicate item on Hales' note removed, link added; two corrections to Hales–Vajjha reported by Schmutz, §2.5. Index: labels. | yes | – |
| N104, N105 | No change. | – | Melbourne's thesis (N105) not accessible (403). |
| N106 | No change; checked separately. | – | The sheet still says that the manuscript "was produced by an AI system"; the text proposed in `deep_check_N106_A.md` replaces this. Li–Wan–Zhang, arXiv:2612.28784 (conditional reduction), is not on the sheet. |
| N108 | Saroglou 2015, Theorems 1.2, 1.4 (6\|K\| ≤ c ≤ 8\|K\| in ℝ³); McMullen 1987, Theorem 3; W. Weil's question in the AIM list, Problem 1.44. Index: references. | yes | – |
| N109 | Link to the authors' preprint of the survey ANRY23. | link opened | – |
| N110 | Makai–Martini 1996, Theorems 3, 4; Makai–Martini–Ódor 2000, Corollary 3.2; link to ANRY23. | yes | – |
| N112 | Zhang, arXiv:2611.17926, Theorem 1.1, and Fei, DOI 10.5281/zenodo.25217521, Theorem 2, each with its consequence for the problem; Martini–Mustafaev–Zarbaliev 2025 on openness; link to ANRY23. Index: references. | yes (MMZ: first two pages) | Zhang and Fei are unrefereed; the sheet says so. |
| N113 | Martini–Mustafaev–Zarbaliev 2025 on openness. | first two pages | – |
| N114, N115 | Rusu's theorem stated exactly (thesis, Theorem 7; Problem 8 is the question of N114), links. Index: reference. | yes | – |
| N116 | Haddad, arXiv:2612.32525, Theorem 1.1 (ℝ⁴; one body is a ball); S. Chen (ℝ³, claimed); Makai–Martini 2016 (infinitesimal version); Xiong–Ma–Cheung 2008; link to ANRY23. Index: references. | yes (XMC only as quoted by Makai–Martini) | Haddad's proof is computer-assisted and unrefereed; not checked. A planar counterexample is under audit (`targets/barker-larman-planar-2`); the sheet still calls the question open. |
| N118 | Langharst–Manui–Zvavitch, arXiv:2601.20117, Theorem 15; link to ANRY23. Index: reference. | yes | – |
| N121 | **Wrong credit corrected:** the sharp planar bound for the distance between centroid and circumcentre in terms of the circumradius is due to Dutkevich 1976, Theorem 1; Scott proved it again in 1989. Meyer–Schütt–Werner 2010; Baronti–Casini–Papini 1997. Index: reference. | Dutkevich: statement in the publisher's preview, constant recomputed; Baronti–Casini–Papini: abstract and first pages; Meyer–Schütt–Werner: yes | Scott's paper not accessible; the same constant is quoted from it in Finch, *Mathematical Constants*, §8.19. |
| N122 | "Claimed, unrefereed" wording. Index: label. | no new source | – |
| N125 | Novak, arXiv:2203.10746, Theorem 1.2 (would give a positive answer; its proof is not complete for the coefficients of order n < d ≤ tn², §4.7), so not counted; Claeys–Wielonsky 2013, Theorem 1.1. Index: references. | yes; the implication was re-derived | See "For the coordinator", item 2. |
| N127 | Fournier 1987, Theorem 1, Remark 11, and Hare 1988, Theorem A, P 1361; credit to Fournier in item (2). Index: one name in `our_status`, references. | yes, both in full | Fournier's preprint of 1982 is known only through these two papers. |
| N129 | Halász 1983: the question was asked in print nine years before the source; his Theorem 1 for ratios near 1; Zhang's bound now also in its better form (3). Index: reference. | Halász: statement and quotations read in the publisher's preview, proof not read; Zhang: yes | – |
| N130 | Malman, arXiv:2310.20188, Theorems A, B; Kulikov–Nazarov–Sodin 2025, §1.1, on openness. | yes | – |
| N131 | **Outdated sentence corrected:** if one set is an interval, two intervals are the worst case (Abreu–Speckbacher, arXiv:2607.19192, Theorem 1.1); Donoho–Stark 1989, 1993; Reznikov 2010 and Kulikov 2026 now in the bibliography. Index: `our_status`, references. | statement read, proof not checked | The preprint is unrefereed ("preliminary version"). |
| N132, N133 | Saucedo–Tikhonov 2026, Theorem 1.4, as the latest related result. | yes | – |
| N138 | No change. | – | – |
| N139 | Kislyakov 2024, Theorem B; Kashin 2020, Theorem 1. | statements in the previews | – |
| N141 | Solid hulls (Bonet–Lusky–Taskinen, §3); Kulikov–Saucedo–Tikhonov, arXiv:2605.06025, Corollary 1.6; on Ball's question Lust-Piquard 1997, Theorem 5, and MathOverflow 22587. Index: reference. | yes | – |
| N142 | **Correction:** for the characters in homogeneous spaces on the circle (disc algebra, U(𝕋), C_Λ) the answer is yes by a known convolution argument; short proof on the sheet; the list of test cases changed. Index: `our_status`, reference. | Lust-Piquard: yes; de Leeuw–Katznelson–Kahane 1977 as quoted by her; proof checked twice | – |
| N144 | **Correction:** quotients are not untouched: Gröchenig–Klotz 2014, Theorem 2.14, gives a rule if A(j)/j increases to ∞, Cauchy's estimates in the Cauchy classes; Bang 1953, (25), Theorem VI. Index: `our_status`, references. | yes; derivation and the norm estimate re-derived | – |
| N145 | Kamowitz 1998, Feinstein–Kamowitz 2000, 2004: the constant max\|φ′\| is known in the theory of Dales–Davie algebras; novelty of the lower bound restricted. **Remark on a gap in the printed proof of Theorem A of the source** (see "For the coordinator", item 3). Index: reference. | yes (Kamowitz 1998 as quoted by Feinstein–Kamowitz); gap checked twice in the text | – |
| N150 | **Corrections:** Krasichkov-Ternovskiĭ 1989 and Khabibullin 1994 use the multiplier theorem, too; on the lattice ℤ one criterion covers both classes of majorants (from Poltoratski 2013, Theorem 4; derivation on the sheet). Koosis 1994. Index: references. | yes; derivation checked twice | – |
| N151 | Jin–Zhang 2020, Theorem 3.2; Lissy 2025, Theorem 1.3; "no paper yet" in the head was outdated. Index: references. | yes | – |
| N156 | Eremenko–Gabrielov 2010 (heuristic integral equation); neighbouring problems solved in 2025–2026; remarks of Lubinsky and Finch. Index: reference. | yes | – |
| N161 | Jaye–Mitkovski, Theorem 1.6 (arXiv v4), with its consequence; Bourgain–Dyatlov 2018; Aleksandrov 1997; Bertolini et al., arXiv:2609.20805, Theorem 1.1. Index: references. | yes; consequence checked twice | – |
| N223 | **Credits for polyhedra corrected** (Belinsky as quoted by Liflyand; Baiborodov 1982; Travaglini 1993, Theorem 1, after Podkorytov); assertion without proof in Ash–De Carli 2009, §1.3; conditional growth faster than ln N from Alsalem, arXiv:2612.03970, Theorem 3.15. Index: reference. | yes (Belinsky 1977 as quoted by Liflyand; the case of polygons as in our audited paper); derivation checked twice | Alsalem's theorem is unrefereed. |
| N230 | **Our novelty statement corrected:** for connected cell-made pieces the results at sides 7 and 11 are contained in OEIS A397706 (29 September 2026). Report on T. Chow's theorem with its consequence; 14j² ∈ S for j ≥ 36; Kvant 2025. Index: `our_status`, references. | yes | No manuscript of Chow found; the sheet calls it a report. |
| N233 | Burstein–Iosevich–Krause, arXiv:2609.12566, Corollary 1.2. Index: reference. | yes | – |
| N234 | **Wrong credit corrected:** the case of an interval E was settled by Halász in 1983 (Theorem 1), not first in 2026; Zhang 2026 is a second proof; Halász's expectation for a gap in the middle. Index: references. | as N129 | – |

The provenance sentence was added at the end of "Our progress" on the sheets that have proofs of the project and lacked it; the unchanged sheets N104, N105 and N138 still lack it.

## Statements in the blocks that turned out wrong or imprecise

1. E1, N234/N129: Halász's constant is not better than Zhang's. In the normalisation of a unit interval Zhang's inequality gives the exponent 5.66n√a, Halász's theorem gives 6n√a.
2. E1, N125: the hypothesis on HCIZ integrals is stronger than Problem 1, not equivalent to it.
3. E1, N161: the theorem of Jaye and Mitkovski is 1.6 in arXiv version 4 (not 1.8), and the norm is controlled on a neighbourhood of a relatively dense set.
4. E1, N127: the characterization of Λ(2)-sets by sets of large measure is from Fournier's preprint of 1982, not from his paper of 1987 (which quotes it in Remark 11).
5. D, N116: in Makai–Martini 2016 the outer body shrinks to the fixed inner body; the result is infinitesimal.
6. D, N230: MathOverflow 424893 is not on the sheet, so nothing had to be corrected there. The DOI 10.4213/kvant4664 belongs to another item on the same pages; the sentence quoted is on p. 59.
7. E2, N223: Liflyand's survey does state the bound for every polyhedron with reference to Belinsky; only Baiborodov quotes Belinsky for parallelepipeds.
8. E2, N145: the argument in the source gives more than the bound 2𝔫; it gives 𝔫 + K (item 3 below).

## Short derivations that are now on the sheets

They are consequences of the literature, stand in the sections on previous results and are marked as derivations. I checked each of them twice; no second reader has seen them: N125 (the non-vanishing hypothesis implies Problem 1), N142 (characters, by convolution), N144 (quotient rule), N145 (at most 𝔫 + K zeros), N150 (criterion on ℤ), N161 (regular spectra), N223 (growth faster than ln N), N230 (nk² ∈ S), N112 (the two reductions), N108 (range of the constant c).

## For the coordinator

**1. N123: a credit is missing (sheet not touched).** The blocks of N125 and N129 name nothing for N123, but the head of `sweep2_D.md` does, and I read the paper: A. Stancu, arXiv:2612.31613v1 (18 December 2026), Theorem 1. A centrally symmetric convex body of revolution in ℝⁿ, n ≥ 3, or a centrally symmetric planar convex body with an axis of symmetry, that is homothetic to one of its floating bodies K_t, 0 < t < |K|/2, is an ellipsoid; no regularity is assumed. This is the case q = 1 of our theorem on O(p) × O(q) and a part of our planar theorem. It touches the novelty statements on the sheet, in `our_status`, and in `paper/flotation-homothety-symmetric/main.tex`, lines 120 and 123. Proposed text for the sheet:

```latex
\item \textbf{One $\delta$, bodies of revolution (December 2026).} Stancu \cite[Theorem~1]{Sta26} (preprint, unrefereed; automated
assistance disclosed by the author): let $K$ be a centrally symmetric convex body of revolution in $\R^n$, $n\ge3$, or a centrally
symmetric planar convex body with an axis of symmetry. If $K_\delta$ is a positive homothetic copy of $K$ for one
$\delta\in(0,\frac12\mathrm{vol}_n(K))$, then $K$ is an ellipsoid; no regularity and no closeness to a ball is assumed. These cases are
also contained in the theorems of the section \emph{Our progress}.
\bibitem[Sta26]{Sta26} A.~Stancu, \emph{The homothety conjecture for centrally symmetric bodies of revolution}, arXiv:2612.31613v1
(18~December 2026).
```

In the credits of the second theorem: "Apart from this, and from bodies of revolution (\cite{Sta26}), part (a) ... new as far as we can tell."

**2. N125.** If the missing step in Novak's preprint (coefficients of order n < d ≤ tn², §4.7) can be supplied, Problem 1 has a positive answer. This may be worth a target.

**3. N145 and N143.** In the source (Nazarov–Sodin–Volberg, §3) the proof of Theorem A is complete if the maximum of B_f is at an end-point. For an interior maximum the last inequality compares Σ_{K<j≤N₂} with the longer sum Σ_{N₁<j≤N₁+N₂}; this fails in general if K ≥ 1. A shift of the summation shows that the argument gives at most 𝔫 + K ≤ 2𝔫 zeros. The remark is on N145. N143 (not on my list) quotes Theorem A in line 54 and should get the same remark.

**4. N234: two conditional results of ours become unconditional.** In `paper/turan-small-sets/main.tex` (line 192; the two propositions marked “conditional on (Z)”, lines 1067 and 1080, with the remark in line 1097 and item (4) in line 1161) the cases "E an interval" and "E a union of at most m intervals" are stated under the assumption (Z), the inequality of the "unrefereed preprint" of Zhang. Halász's Theorem 1 of 1983 can be used instead: both proofs need only a bound of the form e^{Cn√(d/|J|)} for a point at distance d ≤ |J| from an interval J. (Zhang's paper is also accepted at a refereed conference now.) So the answer to N234 is yes for unions of at most m intervals, m fixed. The sheet does not mention this class. I did not add it, because it is a claim of the project; one sentence with a reference to the second of these propositions would do.

**5. Papers with a missing or outdated credit (not changed).**

| File, line | What |
|---|---|
| `paper/turan-constant/main.tex:185, 599` | Halász 1983 is missing. Line 599 ("the best bound we know is min{ρ(r)⁴, …}") is outdated for r near 1: Zhang's (3) gives e^{4√(2(r−1))} for r ≤ 3/2 and Halász e^{6√(r−1)} for r ≤ 2; both are smaller than ρ(r)⁴ ≈ e^{8√(r−1)}. |
| `paper/turan-small-sets/main.tex:192, 200, 202, 1058` | see item 4; Halász 1983 is missing. |
| `paper/centers-mean-width/main.tex:70, 814` | circumradius bound credited to Scott only; Dutkevich 1976 is missing. |
| `paper/triangle-dissection/main.tex:114` | "Theorem A is new as far as we can tell": for connected cell-made pieces see OEIS A397706. |
| `paper/abn-constant/main.tex:95, 256, 276` | on Abreu–Speckbacher ("if correct", "announces"): still accurate, no outdated sentence found. |
| `paper/abn-constant/main.tex:280` | the acknowledgment differs from the standard provenance sentence. |
| `paper/barker-larman-planar/main.tex:80` | names only Haddad's approximate example in ℝ⁴; the exact one (arXiv:2612.32525) is newer. |
| `paper/exp-sum-zeros/main.tex:160–173` | HCIZ criterion without reference to Novak's non-vanishing hypothesis. |
| `paper/density-zero-spectrum/main.tex:78–90` | known results without Bourgain–Dyatlov 2018 and Jaye–Mitkovski. |
| `paper/random-sparse-zygmund/main.tex:202` | "fixed confidence level": Burstein–Iosevich–Krause would give probability 1 − n^{−B} in part (a). |
| `paper/lattice-lebesgue/main.tex:85 ff.` | known results without the conditional growth from Alsalem's preprint. |

**6. Derivations of the sweep that I did not put on sheets** (a second reader or a target is needed): N112 (c), (d) and leads 2, 3; N116 lead 1; N141 Theorem T on duals of 2-uniformly PL-convex spaces (I re-derived the short proof and found it right); N139 reduction to finite systems; N144 sharpened lemma of Bang; N145 dichotomy for weights with the algebra condition (short, found right); N156 λ(p) as a Hankel norm; N223 Proposition Q; N233 items (v), (viii) with probability 1 − n^{−A}; N230 lead 4; N121 lead 6.

**7. Neighbouring papers named in the blocks and not used,** because they do not bear on the question: Guionnet–Maïda, Kós, Balkema–Tijdeman (N125, N129); Z. He, DOI 10.5281/zenodo.25121319 (N230).
