# Problems attributed to F. Nazarov in other authors' work

Scope: questions, conjectures and problems that *other* authors attribute to Fedor (Fedja) L. Nazarov, alone or jointly. Typical phrasings are "question of Nazarov", "conjectured by Nazarov and ...", "suggested by F. Nazarov", or "F. Nazarov (private communication)". Other Nazarovs (A. I., S. A., M. L., Yu. V., N. N., Eh. M.) were excluded by checking area and coauthors. Each entry has its own file in `catalog/attributed/`.

Search window: one session (about 2.5 h, 2026-12-06). The search is not exhaustive; see the search log at the end.

## Summary
- **16 entries**: 14 are explicit attributions by other authors, and 2 are borderline (a coauthor restating a joint question).
- **9 solved.** The fixed-point part of the Fish–Nazarov–Ryabogin–Zvavitch question is counted as solved.
- **3 partially solved.**
- **4 open**, of which 2 are borderline.

## Main table

| slug | one-line statement | citing work | status | precision / difficulty |
|---|---|---|---|---|
| `ntv-analytic-vs-antianalytic-carleson` | Do the analytic and anti-analytic operator-valued Carleson embedding conditions (operator BMOA) coincide? | Rydhe, GAFA 2017, arXiv:1604.05505 | SOLVED (no) | precise / was hard |
| `nazarov-sodin-gef-hole-forbidden-region` | Gaussian entire function zeros conditioned on a large hole: is there a forbidden region next to the hole? | Ghosh–Nishry, CPAM 2019, arXiv:1609.00084; Nishry–Wennman arXiv:2009.08774 | SOLVED (yes: annulus \(r<\lvert z\rvert<\sqrt e\,r\)) | precise / was hard |
| `nazarov-bitree-partial-energy` | Bi-tree: is the partial energy \(\int_{V^\mu\le x}(I^*\mu)^2\le F(x)\) for all probability measures \(\mu\)? | Mozolyako–Volberg et al., arXiv:2109.00021 | SOLVED (no; yes on the tree) | precise / medium |
| `lyons-nazarov-factor-iid-perfect-matchings` | Which Cayley graphs admit a factor-of-i.i.d. perfect matching? | Csóka–Lippner GGD 2017 (arXiv:1211.2374); Bowen–Kun–Sabok arXiv:2106.01988 | PARTIAL: non-amenable and bipartite cases done; one-ended amenable case open (BKS Question 1.5) | precise / hard |
| `nazarov-peller-weak-type-lipschitz` | \(\lVert f(A)-f(B)\rVert_{S_{1,\infty}}\le C\lVert f'\rVert_\infty\lVert A-B\rVert_{S_1}\) | Caspers–Potapov–Sukochev–Zanin, AJM 2019, arXiv:1506.00778 | SOLVED (yes) | precise / was hard |
| `nsv-allocation-maxima-graph` | Gravitational allocation to Gaussian entire function zeros: properties of the graph of local maxima of \(U\) (NSV Question 12.6) | Holden–Peres–Zhai, AoP 2021, arXiv:1704.08238 | PARTIAL (only the sphere / uniform-points analogue is solved) | semi-precise / medium–hard |
| `nsv-allocation-basin-neighbours` | Expected number of neighbouring basins, and of basins per local maximum, in gravitational allocation (NSV Question 12.3; Nazarov–Sodin ICM §2.2.3) | Abreu, JFAA 2022, arXiv:2210.06721 | PARTIAL (values 8/3 and 8, conditional on two unproved identities) | precise / medium; **possibly tractable** |
| `nazarov-density-square-function-wolff` | Square function of \(s\)-density differences \(\approx\) Wolff energy, for non-integer \(s\) | Chousionis–Prat–Tolsa, IMRN 2016, arXiv:1410.5272 | SOLVED. The motivating Wolff-energy vs. Riesz-transform problem is open for \(1<s<d-1\) | precise / was medium; motivating problem famous-hard |
| `nazarov-shapiro-wat-conjecture` | WAT: \(\widehat{\varphi^n}(n-k)\to0\) for every holomorphic self-map \(\varphi\) of the disc that is not a rotation | Shayya, PAMS 2011; Abi-Khuzam arXiv:1909.06634 | OPEN (Cesàro and diagonal-mean versions known) | very precise / hard; **possibly tractable** |
| `nazarov-shapiro-adjoint-toeplitz` | Is \(C_\varphi^*\), with \(\varphi\) a disc automorphism, strongly asymptotically Toeplitz? | Čučković–Nikpour, JMAA 2013 (zbMATH 1322.47031) | SOLVED (no) | precise / medium |
| `nps-doubling-index-conjecture` | Surfaces: the average doubling index over \(\lambda^{-1/2}\)-discs on the nodal set is \(O(1)\) (equivalent to the 2D Yau upper bound); weak form implies sign quasi-symmetry | Logunov–Malinnikova, CDM 2018, arXiv:1908.01639 | OPEN | precise / famous-hard (weak form: hard) |
| `fnrz-intersection-body-fixed-periodic` | Fixed points and periodic points of the intersection body operator \(I\) | Milman–Shabelman–Yehudayoff, arXiv:2408.08171 | fixed points and period 2 SOLVED; general period PARTIAL | precise / hard |
| `ntv-two-weight-hilbert-t1` | Two-weight \(L^2\) boundedness of the Hilbert transform \(\iff\) Poisson-\(A_2\) plus testing conditions | Lacey–Sawyer–Shen–Uriarte-Tuero and Lacey, Duke 2014; Alexis et al. arXiv:2301.10046 | SOLVED (yes); the \(p\ne2\) analogue fails | precise / was famous-hard |
| `nazarov-zvavitch-rotation-invariant-surface-area` | Maximal \(\gamma_p\)-surface area of convex bodies in \(\mathbb R^n\) (problem suggested by Nazarov and Zvavitch) | Livshyts, JMAA 2013, arXiv:1606.02129 | SOLVED (\(\asymp n^{3/4-1/p}\)) | precise / medium |
| `eiderman-nazarov-riesz-maximum-principle` *(borderline)* | For \(1<s<d-1\) and \(f\ge0\): \(\sup\lvert K_s*f\rvert\le C\sup_{\mathrm{supp} f}\lvert K_s*f\rvert\)? | Jaye (joint with Nazarov), Oberwolfach Report 34/2017 | OPEN | very precise / hard; **possibly tractable** (numerical counterexample search) |
| `nazarov-sodin-nodal-component-questions` *(borderline)* | Random plane wave: no infinite nodal component; no macroscopic component of \(\{F>\varepsilon\}\); variance of the component count | Sodin, *Lectures on random nodal portraits* (2012/16) | OPEN (as far as checked) | precise / hard |

## Most precise open items that may be tractable
1. **Basin-neighbour counts** (`nsv-allocation-basin-neighbours`). Prove Abreu's identities (1) and (2), which would give \(\mathbb E N=8/3\) neighbours and 8 basins per local maximum, rigorously.
2. **Eiderman–Nazarov maximum principle** (`eiderman-nazarov-riesz-maximum-principle`). A concrete inequality; a numerical search for counterexamples in \(d=3\), \(s\in(1,2)\) is feasible.
3. **WAT conjecture** (`nazarov-shapiro-wat-conjecture`). An elementary statement about Fourier coefficients of \(\varphi^n\).
4. **One-ended amenable Lyons–Nazarov case** (Bowen–Kun–Sabok Question 1.5).
5. **Periodic points of the intersection body operator** for periods \(m\ge3\).

## Questions Nazarov posed on MathOverflow (user "fedja"; not counted above)
I found no later paper attributing any of these to Nazarov, except the Sudler-sum question, which a paper answered.

| question (MathOverflow) | status |
|---|---|
| *What is the minimal volume of the intersection of a self-dual cone and the unit ball?* (MO 298653, 2018). Minimise \(\lvert K\cap B\rvert/\lvert B\rvert\) over cones with \(K\supseteq K^*\); conjectured order \(2^{-n}\) (the orthant). | **OPEN.** Nazarov's own lower bound is about \(2^{-(3/2+o(1))n}\); only the \(N\le n\) facets case is handled in an answer. Precise; possibly tractable. |
| *Can all partial sums \(\sum_{k\le n}\log\lvert2\sin(ka/2)\rvert\) be non-negative?* (MO 406249, 2021). Arose in joint work with V. Andriyevskyy on Leja points. | **SOLVED (yes)**, e.g. \(a=\pi(\sqrt5-1)\), by M. Hauke, arXiv:2111.12974 (Sudler products); MO answer by A. Kulikov. |
| *Can we always shift two disjoint convex bodies a little bit to decrease the volume of their convex hull?* (MO 317561, 2018). The question is D. Florentin's, relayed by Nazarov. | Answered negatively for \(d=3\) on MO. Not Nazarov's question. |
| Others: *Two commuting mappings in the disk* (2009); *Moving one family of commuting self-adjoint operators to another without losing commutativity* (2011); *Best probabilistic estimate from below for a random polynomial on an arc* (2012); *Is the ball reducible in some high dimension?* (2012); *Does every geometric progression contain a small remainder modulo a large prime?* (2021); *An exponential polynomial with at least one bounded positivity component* (2011); *A toy model for the t-section problem* (2011); *Minimal covers instead of tilings in Maxwell Allman's problem* (2016). | Not checked in this session. |

## Related but not attributed (no files)
- **Tolsa**, ICM 2026 survey, arXiv:2607.16457, §4, Question. Is every reflectionless measure for the \(n\)-Riesz transform, \(2\le n\le d-1\), \(n\)-flat? Jaye–Nazarov reduced the codimension > 1 David–Semmes problem to this and proved the case \(n=1\). The question is stated without attribution to Nazarov. OPEN, famous-hard.
- **Jaming–Kellay–Saba–Wang**, arXiv:2409.07093. "Nazarov's inequality" (Turán-type): its validity at \(T=1/\gamma\) and for symmetric sums is described as open. This is a question about Nazarov's theorem, not a question he posed.
- **Doubtsov–Tselishchev–Vasilyev**, arXiv:2603.05233. Chui's conjecture; Nazarov's two-charge argument is used. No question attributed.
- **Sarason's product problem.** Nazarov disproved Sarason's conjecture (unpublished preprint, 1997). Sarason's general problem (which \(f,g\) give a bounded \(T_fT_{\bar g}\)) is still described as open (Virtanen 2022). Sarason's problem, not Nazarov's.
- **Favard length of the four-corner Cantor set.** The optimal decay exponent is open. The best bounds are \(N^{-1/5+\varepsilon}\) (Marshall, arXiv:2509.02882, improving Nazarov–Peres–Volberg's \(1/6\)) and the lower bound \(\log N/N\) (Bateman–Volberg). Others do not attribute it as a Nazarov conjecture.
- **Dinghuai Wang**, arXiv:2609.08975. "Ombrosi and Nazarov have recently given negative answers to both the Fefferman–Stein-type question and the related weighted weak-type (1,1) question (personal communication)". These are Nazarov's results, not his questions.
- **Engelstein–Jeznach–Mayboroda**, arXiv:2208.07342. Notes that the Jaye–Nazarov reflectionless approach is hard to check for other kernels. No question attributed.

## Checked and discarded (Nazarov credited for ideas, proofs or remarks, not problems)
- **Several complex variables, harmonic analysis, matrix analysis:** Huckleberry–Isaev; Culiuc–Di Plinio–Ou; Conde-Alonso–Rey; Treil 2007; Denisov; Lai 2014; Peláez–Rättyä; Mityagin 2008 (private communication of a proof); Luo–MacGregor 1998 (Nazarov suggested a formulation); Klemeš 1996 (condition removed by Nazarov, unpublished); Kiro 2020 (Nazarov suggested studying a splitting — too vague to count); Bergweiler–Eremenko (proof of a proposition).
- **Nodal and spectral:** Chanillo–Logunov–Malinnikova–Mangoubi; Matsaev–Sodin; Poliquin; Benguria–Levitin–Parnovski; Abért–Bergeron–Le Masson.
- **Potential theory and geometric measure theory:** Adams–Eiderman; Azzam–Mourgoglou–Tolsa(–Volberg) 2017/2019; David–Mattila 2000.
- **Function theory and approximation:** Vuorinen; Queffélec–Zarouf; Makarov–Poltoratski; Eremenko–Gabrielov.
- **Random zeros and allocation:** Sodin–Tsirelson II (relevance pointed out); Ghosh 2012 (approach suggested); Norris–Peres–Zhai.
- **Convex geometry:** Livshyts 2015; Drach–Tatarko; Saroglou–Zvavitch; Ambrus; Ryabogin 2023.
- **Plank problems and Fourier restriction:** Ball 2001 (complex plank: uses Nazarov's theorem); Ortega-Moreno thesis; Quilodrán.
- **Combinatorics and information theory:** Bernshteyn (cites a Lyons–Nazarov observation); Polyanskiy et al.; Kornell–Selinger (MathOverflow answer).
- **Other:** Le Balc'h; DKPT 2026; Alexis stability results (concern the Sarason disproof).
- **All A. I. Nazarov items** (e.g. the "Nazarov–Shcheglova conjecture" on 1D Sobolev constants), M. Nazarov (Yangians), S. A. Nazarov, and others.

## Search log (reproducible)

### OpenAlex full-text search
Endpoint: `https://api.openalex.org/works?filter=fulltext.search:<query>`. Phrase search is stemmed. The number after each query is the hit count. All hits were screened by title, author and area. Plausible Fedor Nazarov hits were fetched, from arXiv source or an open-access PDF, and grepped.

1. `"question of Nazarov"` → 8
2. `"Nazarov asked" OR "asked by Nazarov" OR "asked by F. Nazarov" OR "Nazarov has asked" OR "asked by Fedor Nazarov" OR "asked by Fedja Nazarov"` → 2
   - single-phrase checks: `"Nazarov asked"` → 1; `"asked by F. Nazarov"` → 0
3. `"question of Nazarov" OR "question of F. Nazarov" OR "Nazarov's question" OR "question by Nazarov" OR "question posed by Nazarov" OR "question raised by Nazarov" OR "question of Fedor Nazarov" OR "question of Fedja Nazarov" OR "question of F. L. Nazarov" OR "questions of Nazarov"` → 18
4. `"conjecture of Nazarov" OR "Nazarov conjectured" OR "Nazarov's conjecture" OR "conjectured by Nazarov" OR "conjectured by F. Nazarov" OR "Nazarov conjecture" OR "conjecture due to Nazarov" OR "conjecture of F. Nazarov"` → 74
5. `"problem of Nazarov" OR "Nazarov's problem" OR "problem posed by Nazarov" OR "posed by F. Nazarov" OR "posed by Nazarov" OR "problem by Nazarov" OR "problem of F. Nazarov" OR "problem due to Nazarov" OR "problem raised by Nazarov"` → 62
6. `"suggested by F. Nazarov" OR "suggested by Nazarov" OR "Nazarov suggested" OR "proposed by Nazarov" OR "proposed by F. Nazarov" OR "raised by Nazarov" OR "raised by F. Nazarov" OR "Nazarov raised" OR "Nazarov posed" OR "Nazarov has conjectured" OR "Nazarov asks"` → 74
7. `"Nazarov personal communication" OR "Nazarov private communication" OR "Nazarov oral communication" OR "Nazarov personal comm" OR "Nazarov unpublished"` → 47
8. `"Fedja asked" OR "question of Fedja" OR "Fedja's question" OR "Fedja's conjecture" OR "Fedja Nazarov asked" OR "Fedor Nazarov asked" OR "Fedja suggested" OR "Fedja Nazarov suggested" OR "Fedor Nazarov suggested" OR "Fedja conjectured" OR "F. Nazarov asked" OR "F. Nazarov conjectured" OR "F. Nazarov suggested"` → 3
9. `"Nazarov and Sodin asked" OR "Nazarov and Volberg asked" OR "Nazarov, Treil and Volberg asked" OR "question of Nazarov and" OR "question of Sodin and Nazarov" OR "Nazarov and Sodin conjectured" OR "conjecture of Nazarov and" OR "Nazarov-Sodin conjecture" OR "Nazarov and Peres asked" OR "Nazarov and Sodin raised" OR "problem of Nazarov and" OR "asked by Nazarov and"` → 97
10. `"Nazarov for asking" OR "Nazarov for posing" OR "Nazarov for raising" OR "Nazarov for suggesting" OR "Nazarov for bringing" OR "Nazarov who asked" OR "Nazarov who suggested" OR "Nazarov for the question" OR "Nazarov for proposing" OR "Nazarov for pointing" OR "Nazarov who posed" OR "Nazarov who raised" OR "Nazarov for introducing"` → 107
11. `"communicated by Nazarov" OR "communicated by F. Nazarov" OR "Nazarov informed us" OR "Nazarov told us" OR "Nazarov open problem" OR "Nazarov hypothesis" OR "гипотеза Назарова" OR "вопрос Назарова" OR "задача Назарова" OR "Ф. Л. Назаров" OR "Ф. Назаров" OR "Nazarov question" OR "Nazarov problem"` → 286 (mostly noise: reference-list adjacency and other Nazarovs)
12. One `filter=openalex:W…|W…` lookup (25 IDs) to get open-access PDF links for non-arXiv hits.

### zbMATH Open API (review and abstract text)
Endpoint: `https://api.zbmath.org/v1/document/_search?search_string=<query>`.
- `ab:"question of Nazarov"` → 404 (exact-phrase syntax not supported)
- `ab:Nazarov & ab:question` → 32
- `Nazarov question` (any field) → 67
- `ab:Nazarov & ab:conjecture` → 60
- `ab:Nazarov & ab:conjectured` → 11
- `ab:Nazarov & ab:asked` → 2
- `ab:Nazarov & ab:posed` → 7
- `ab:Nazarov & ab:raised` → 6
- `ab:Nazarov & ab:answer` → 9
- `ab:Nazarov & ab:answers` → 7
- `ab:Nazarov & ab:suggested` → 3
- `ab:Nazarov & ab:open` → 32

Snippets within ±200 characters of "Nazarov" were filtered for question, conjecture, problem, asked, posed, raised, answer, suggest or open. The only new item was Čučković–Nikpour.

### arXiv
- Export API title and author search, throttled to 3 s, for about 83 candidate papers taken from the OpenAlex and zbMATH hits. Run in two batches: 63 candidates, then 20.
- e-print sources were fetched and grepped for `Nazarov|Fedja|Fedor`, followed by keyword triage (ask, question, conjectur, problem, posed, raised, wonder, suggest) near the match.
- Mismatched title hits were corrected manually where possible.

### Open-access PDFs (pdftotext + grep)
- **Fetched and grepped:** Ball 2001; Ortega-Moreno thesis; Luo–MacGregor 1998; Klemeš 1996; David–Mattila 2000; Rydhe thesis 2017; Parfenov 2024; Oberwolfach Report 2025/53.
- **Blocked by the publisher (HTML/captcha):** Čučković–Nikpour; Lust-Piquard 1997; Pott–Strouse 2006; Nikolski 2006; Erdélyi 2001.

### Web searches
- "question of Nazarov" arxiv
- "Nazarov asked" whether
- conjecture of Nazarov / Nazarov's conjecture
- "asked by F. Nazarov"
- answer(s/ing) a question of Nazarov
- conjectured by Nazarov
- "question of F. Nazarov"
- question posed/raised by Nazarov
- Nazarov personal communication
- Nazarov and Sodin asked
- Nazarov "asked whether" site:arxiv.org
- "Fedja Nazarov" asked
- "this question was asked by" Nazarov
- aimpl Nazarov
- Oberwolfach problem session Nazarov
- unsolvedmath Nazarov
- Nazarov–Sodin–Volberg question
- Nazarov–Nishry–Sodin question
- matrix A2 Nazarov
- Sudler product / fedja MathOverflow
- self-dual cone unit ball volume
- two disjoint convex bodies convex hull shift
- Čučković–Nikpour Toeplitzness
- Lyons–Nazarov / Csóka–Lippner
- quasi-symmetry conjecture Logunov–Nazarov
- "Linear and Complex Analysis Problem Book 3" Nazarov
- Favard length Nazarov–Peres–Volberg conjecture
- "question of Kiselev and Nazarov"

### Other sources
- **MathOverflow:** fedja's question list (25 questions); exact-phrase site search "question of Nazarov" → 0.
- **Semantic Scholar snippet search:** two attempts, both HTTP 429 (rate limited). Not used.
- **Google Scholar:** blocked. Not used.

### Known gaps
- Problem Book 3 was not read beyond its table of contents. Nazarov is not listed as a problem author there; Sarason's 7.9 is the related entry.
- The Kalai and Tao blogs were not systematically searched.
- Oberwolfach problem sessions other than 2017/34 and 2025/53 were not searched.
- Status checks after 2023 for WAT, the Lyons–Nazarov one-ended case and random-plane-wave percolation should be redone before investing effort.
