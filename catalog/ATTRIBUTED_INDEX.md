# Problems attributed to F. Nazarov in other authors' work

Scope: questions, conjectures and problems that *other* authors attribute to Fedor (Fedja) L. Nazarov, alone or jointly. Typical phrasings are "question of Nazarov", "conjectured by Nazarov and ...", "suggested by F. Nazarov", or "F. Nazarov (private communication)". Other Nazarovs (A. I., S. A., M. L., Yu. V., N. N., Eh. M.) were excluded by checking area and coauthors. Each entry has its own file in `catalog/attributed/`.

Search window: one session (about 2.5 h, 2026-12-06). The search is not exhaustive; see the search log at the end.

## Summary
- **26 entries** (the counts below are those of 6 December 2026; later changes of status are in the table):
  - 23 are explicit attributions by other authors.
  - 3 are borderline: a coauthor restating a joint question, or a gap "left partially unresolved".
- **12 solved.** The fixed-point part of the Fish–Nazarov–Ryabogin–Zvavitch question is counted as solved.
- **1 claimed solved** in an unrefereed 2026 preprint: the Nazarov–Polterovich–Sodin higher-dimensional positivity volume. The proof has been checked since; it is recorded as solved for harmonic functions.
- **4 partially solved.**
- **9 open**, of which 2 are borderline.
  - Craciun–Nazarov–Pantea: there are 2026 claims in unrefereed preprints; their proofs have been checked since, and the conjectures are recorded as solved.
  - Nazarov–Polterovich–Sodin doubling index: one consequence (quasi-symmetry on smooth surfaces) is announced by Logunov–Nazarov but not yet published. The conjecture itself is recorded as solved since (sheet N086).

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
| `nps-doubling-index-conjecture` | Surfaces: the average doubling index over \(\lambda^{-1/2}\)-discs on the nodal set is \(O(1)\) (equivalent to the 2D Yau upper bound); weak form implies sign quasi-symmetry. Also NPS's question on the scales at which quasi-symmetry persists | Logunov–Malinnikova, CDM 2018, arXiv:1908.01639; Muirhead–Wigman arXiv:2604.22567 (2026) | SOLVED for closed smooth surfaces, with a constant depending on the metric (preprint of 2026, proof checked twice by this project; see sheet N086). The question on the scales is separate | precise / famous-hard (weak form and scales: hard) |
| `fnrz-intersection-body-fixed-periodic` | Fixed points and periodic points of the intersection body operator \(I\) | Milman–Shabelman–Yehudayoff, arXiv:2408.08171 | fixed points and period 2 SOLVED; every period for \(I^mK=cK\) SOLVED (preprint, December 2026); modulo \(GL(n)\) answered on sheet N107 | precise / settled |
| `ntv-two-weight-hilbert-t1` | Two-weight \(L^2\) boundedness of the Hilbert transform \(\iff\) Poisson-\(A_2\) plus testing conditions | Lacey–Sawyer–Shen–Uriarte-Tuero and Lacey, Duke 2014; Alexis et al. arXiv:2301.10046 | SOLVED (yes); the \(p\ne2\) analogue fails | precise / was famous-hard |
| `nazarov-zvavitch-rotation-invariant-surface-area` | Maximal \(\gamma_p\)-surface area of convex bodies in \(\mathbb R^n\) (problem suggested by Nazarov and Zvavitch) | Livshyts, JMAA 2013, arXiv:1606.02129 | SOLVED (\(\asymp n^{3/4-1/p}\)) | precise / medium |
| `eiderman-nazarov-riesz-maximum-principle` *(borderline)* | For \(1<s<d-1\) and \(f\ge0\): \(\sup\lvert K_s*f\rvert\le C\sup_{\mathrm{supp} f}\lvert K_s*f\rvert\)? | Jaye (joint with Nazarov), Oberwolfach Report 34/2017 | OPEN | very precise / hard; **possibly tractable** (numerical counterexample search) |
| `nazarov-sodin-nodal-component-questions` *(borderline)* | Random plane wave: no infinite nodal component; no macroscopic component of \(\{F>\varepsilon\}\); variance of the component count | Sodin, *Lectures on random nodal portraits* (2012/16) | OPEN (as far as checked) | precise / hard |
| `jaye-nazarov-reflectionless-rigidity` | Reflectionless measures for the \(s\)-Riesz transform: (a) \(s\notin\mathbb Z\) implies \(\mu=0\); (b) \(s\in\mathbb Z\), AD-regular implies flat. Plus a growth-at-infinity sub-question | Chen–Liu–Liu arXiv:2609.32179 (2026); Tolsa ICM 2026 (arXiv:2607.16457) Question 4.10 | OPEN: (a) known for \(s\in(d-1,d)\); (b) known for \(n=1\) and special cases | precise / famous-hard (growth sub-question: medium–hard) |
| `cnp-extended-permanence-conjecture` | Craciun–Nazarov–Pantea: endotactic \(\kappa\)-variable mass-action systems are permanent; weakly reversible systems are persistent | Gopalkrishnan–Miller–Shiu SIADS 2014; Xu arXiv:2409.01598; Feliu arXiv:2610.11679 (2026); Boros–Hofbauer 2020 | SOLVED (yes; preprints of 2026, proofs checked twice by this project; see sheets N199–N202) | precise / hard |
| `nazarov-treil-matrix-factorization-extrapolation` | Jones factorization and Rubio de Francia extrapolation for matrix \(A_p\) weights | Bownik–Cruz-Uribe arXiv:2210.09443 (Math. Ann. 2026); Cruz-Uribe survey arXiv:2508.13352 | SOLVED (2022) | precise / was hard |
| `gmn-gelfand-jet-extremal-bound` *(borderline)* | Sharp asymptotics \(u^*_\alpha(0)\asymp A\), \(f'(A)\asymp\log\alpha\), for the extremal solution of the Gelfand-type turbulent-jet problem, without extra assumptions on \(f\) | Czemerinski–Mikheyenko–Tannas–Yao arXiv:2607.22306 (2026; unrefereed) | UNCLEAR (solution claimed in an unrefereed preprint) | precise / medium |
| `kns-schwartz-convergent-interpolation` | For supercritical Fourier uniqueness pairs \((\Lambda,M)\), is there an interpolation formula converging in the topology of \(\mathcal S\)? | Cassese–Ramos arXiv:2503.15733 (2025); Berghaus–Bondarenko–Radchenko–Seip–Sun arXiv:2512.18677 | PARTIAL (yes for \(\{\pm cn^\alpha\},\{\pm cn^\beta\}\), \(\alpha,\beta<2/9\)) | precise / medium–hard; **possibly tractable** (extend the range) |
| `lyons-nazarov-measurable-chromatic-free-group` | Correct value of the measurable chromatic number of the shift graph of \(\mathbb F_n\) | Bernshteyn, Adv. Math. 2019 (arXiv:1604.07349), and arXiv:2105.11557; Marks, ICM erratum | SOLVED: \((2+o(1))\,n/\ln n\) | precise / was hard |
| `nps-higher-dim-positivity-volume` | \(n\ge3\): optimal lower bound for \(\mathrm{Vol}\{u>0\}\) for harmonic \(u\) with \(u(0)=0\), in terms of the doubling index (NPS 2005 §7.4) | Zhehui Wang arXiv:2609.11444 (2026) | SOLVED (preprint): \(c_n(\log(1+\mathcal N))^{1-n}\), sharp (unrefereed; proof read by two readers of this project; sheets N084, N227) | precise / hard |
| `anp-lp-relaxation-monotonicity` | Is \(\mathbb E\tau_{p_2}(\epsilon)\le C\,\mathbb E\tau_{p_1}(\epsilon)\) for \(p_1<p_2\), for every graph, profile and \(\epsilon\)? (Amir–Nazarov–Peres Question 6.1). Also the boundary-value rate question | Gan arXiv:2609.03856 (2026) | OPEN (partial: worst-profile comparison with \(p_1=2\) and a log loss) | precise / medium–hard; **possibly tractable** |
| `hns-endpoint-local-smoothing` | Wave-equation local smoothing with \(\varepsilon=0\) for \(p>\frac{2d}{d-1}\) | Guth–Wang–Zhang, Ann. of Math. 2020 (arXiv:1909.10693); Roos–Seeger arXiv:2511.11283 | PARTIALLY SOLVED in the literature; ANSWERED with this project (true for every \(d\ge2\), in the whole range \(p>\frac{2d}{d-1}\); \(d=2\) from a theorem of Lai; see sheet N219) | precise / famous-hard |
| `nazarov-lebesgue-constants-ball-lower-bound` | \(\int_{\mathbb T^n}\lvert\sum_{k\in\mathbb Z^n\cap NW}e^{ik\cdot x}\rvert\,dx\gtrsim_W\ln^nN\) for every bounded \(W\) containing a ball (Yudin: convex \(W\)); "a natural extension of the Littlewood conjecture" | Liflyand, Online J. Anal. Comb. 1 (2006), §4.2 | OPEN ("still open" in 2006; nothing later found) | precise / hard; **possibly tractable** (\(n=2\), special classes) |

## Most precise open items that may be tractable
1. **Basin-neighbour counts** (`nsv-allocation-basin-neighbours`). Prove Abreu's identities (1) and (2), which would give \(\mathbb E N=8/3\) neighbours and 8 basins per local maximum, rigorously.
2. **Eiderman–Nazarov maximum principle** (`eiderman-nazarov-riesz-maximum-principle`). A concrete inequality; a numerical search for counterexamples in \(d=3\), \(s\in(1,2)\) is feasible.
3. **WAT conjecture** (`nazarov-shapiro-wat-conjecture`). An elementary statement about Fourier coefficients of \(\varphi^n\).
4. **One-ended amenable Lyons–Nazarov case** (Bowen–Kun–Sabok Question 1.5). No progress found in Kun–Tóth arXiv:2512.17071 or Bernshteyn–Bowen–Weilacher arXiv:2606.11558.
5. **Periodic points of the intersection body operator** for periods \(m\ge3\). Settled (updated 2026-12-22): sheet N107 (7 December 2026), and for \(I^mK=cK\) also Lin–Tang, arXiv:2611.23812v2 (15 December 2026). Before that, Spektor (arXiv:2607.09412, July 2026) described it as open.
6. **Growth of reflectionless measures at infinity** (`jaye-nazarov-reflectionless-rigidity`, second question). Is \(\mu(B(0,R))\ge R^{s/2+\varepsilon}\) for nonzero \(\Lambda\)-nice reflectionless measures, \(1<s<d-1\)? Precise, and more approachable than the rigidity question itself.
7. **Schwartz-convergent interpolation for supercritical pairs** (`kns-schwartz-convergent-interpolation`). Extend Cassese–Ramos beyond \(\alpha,\beta<2/9\). Per their remark, better decay estimates for \(a_n,\widehat a_n\) automatically enlarge the range.
8. **Monotonicity in \(p\) of \(\ell^p\)-relaxation consensus times** (`anp-lp-relaxation-monotonicity`). Precise, and testable numerically on small graphs.
9. **Lebesgue constants of sets containing a ball** (`nazarov-lebesgue-constants-ball-lower-bound`). Is \(\ln^nN\) a universal floor without convexity? Hanson's fibre inequality seems to handle convex sets. Sets with thin protrusions at both ends of every lattice direction are the test case, and are cheap to explore numerically in \(n=2\).

## Questions Nazarov posed on MathOverflow (user "fedja"; not counted above)
I found no later paper attributing any of these to Nazarov, except the Sudler-sum question, which a paper answered.

| question (MathOverflow) | status |
|---|---|
| *What is the minimal volume of the intersection of a self-dual cone and the unit ball?* (MO 298653, 2018). Minimise \(\lvert K\cap B\rvert/\lvert B\rvert\) over cones with \(K\supseteq K^*\); conjectured order \(2^{-n}\) (the orthant). | **OPEN.** Nazarov's own lower bound is about \(2^{-(3/2+o(1))n}\); only the \(N\le n\) facets case is handled in an answer. Precise; possibly tractable. |
| *Can all partial sums \(\sum_{k\le n}\log\lvert2\sin(ka/2)\rvert\) be non-negative?* (MO 406249, 2021). Arose in joint work with V. Andriyevskyy on Leja points. | **SOLVED (yes)**, e.g. \(a=\pi(\sqrt5-1)\), by M. Hauke, arXiv:2111.12974 (Sudler products); MO answer by A. Kulikov. |
| *Can we always shift two disjoint convex bodies a little bit to decrease the volume of their convex hull?* (MO 317561, 2018). The question is D. Florentin's, relayed by Nazarov. | Answered negatively for \(d=3\) on MO. Not Nazarov's question. |
| Others: *Two commuting mappings in the disk* (2009); *Moving one family of commuting self-adjoint operators to another without losing commutativity* (2011); *Best probabilistic estimate from below for a random polynomial on an arc* (2012); *Is the ball reducible in some high dimension?* (2012); *Does every geometric progression contain a small remainder modulo a large prime?* (2021); *An exponential polynomial with at least one bounded positivity component* (2011); *A toy model for the t-section problem* (2011); *Minimal covers instead of tilings in Maxwell Allman's problem* (2016). | See the snapshot below. Answers were not read. |

**MathOverflow status snapshot.** Source: StackExchange API, `GET /2.3/users/1131/questions?site=mathoverflow` (25 questions), on 2026-12-06. "Accepted" means fedja accepted an answer; "answered, none accepted" may be partial.
- **Unanswered (0 answers):**
  - MO 497485 (2025), Hartman–Grobman without Brouwer's theorem
  - MO 472467 (2024), random shift in non-symmetric QR
  - MO 372419 (2020), *Is every Baire metric space a complete metric space in disguise?*
  - MO 271972 (2017), simpler proof of the Iriyeh–Shibata key lemma (3D Mahler)
  - MO 248225 (2016), minimal covers in Maxwell Allman's problem
  - MO 79331 (2011), reference request
- **Accepted answer:**
  - MO 406249 (Sudler sums)
  - MO 381218 (geometric progressions modulo primes)
  - MO 317561 (convex hulls; Florentin's question)
  - MO 100794 (reducible ball)
  - MO 2483 (Minkowski sums of small connected sets)
- **Answered, none accepted:**
  - MO 298653 (self-dual cones; treated as open above)
  - MO 300651 (integro-differential bound)
  - MO 116134 (random polynomial on an arc)
  - MO 73340 (exponential polynomial)
  - MO 70391 (constant maximal section function, odd dimensions)
  - MO 66613 (toy *t*-section problem)
  - MO 51345 (commuting self-adjoint families)
  - MO 3332 (commuting disk maps: the classical common-fixed-point problem, not Nazarov's)
- Of the unanswered ones, MO 372419 is the most precise research-level item.

**Sub-questions of fedja's that other users restate on MathOverflow.** Found with the StackExchange excerpt search (search log, "Other sources").
- **MO 23690** (E. Delanoy, 2010), *representability of consecutive integers by a binary quadratic form*. The asker's update reads: "It seems the only interesting subquestion left is the one asked by fedja : (2') is there a universal \(C\) such that for any \(f\) with positive definite quadratic part, in any block of \(C\) consecutive integers, at least one of them is not represented by \(f\)?" Here \(f(x,y)=ax^2+bxy+cy^2+dx+ey+g\) with integer coefficients.
  - fedja's own answer shows that a \(C\) depending on \(f\) exists, and calls the universal version "the interesting question".
  - W. Jagy first found \(x^2+xy+18y^2\) representing 7 consecutive integers (1,953,139 to 1,953,145). He continued in the linked **MO 23943** (2010), *Can a positive binary quadratic form represent 14 consecutive numbers?*, where he and W. Zudilin found 11 consecutive values of \(3x^2+xy+26y^2\) (discriminant \(-311\)). Jagy then conjectured "There is no general upper bound".
  - The accepted answer there shows, **assuming Schinzel's Hypothesis H**, the following: if every prime \(\ell\le N\) splits in \(F=\mathbb Q(\sqrt{-p})\), then there are \(N\) consecutive integers that are norms from \(\mathcal O_F\), hence represented by a positive definite form. So the universal-\(C\) question has a conditional **negative** answer; the unconditional answer is open in the threads. Later literature was not checked.
  - Assessment: precise; the unconditional negative answer looks hard (it needs prime-pattern input), and a weaker unconditional result (runs of length tending to infinity) may be approachable via sieve methods.
- MO 352484: an answer replies to a question fedja raised in a comment (multidimensional random walks). Minor; not catalogued.

## Related but not attributed (no files)
- **Tolsa**, ICM 2026 survey, arXiv:2607.16457, Question 4.10. This is the polynomial-growth form of Jaye–Nazarov's Question 1.2(b). Chen–Liu–Liu (2026) make the attribution explicit, so it is now catalogued as `jaye-nazarov-reflectionless-rigidity`.
- **Kurlberg–Wigman**, "maximal Nazarov–Sodin constant" conjectures (arXiv:1406.7449): the uniform measure on \(S^1\) maximises \(c_{NS}\). They are named after the constant and posed by Kurlberg–Wigman, not by Nazarov.
- **Erdős–Herzog–Piranian lemniscate problem.** This is Erdős's problem. Fryntov–Nazarov proved length \(\le(2+o(1))n\). Tao (December 2025) improved their method and verified the conjecture for sufficiently large degree. Teng Zhang (arXiv:2611.12830v1, November 2026; preprint, proof checked twice by this project, see sheet N153) proves it in every degree; degree 3 is due to Dahlke (preprint, May 2026). Not Nazarov's question.
- **Weissler's conjecture on the Hamming cube.** This is Weissler's. Ivanisvili–Nazarov proved the diagonal case \(p=q\); Huang–Ivanisvili (arXiv:2607.19769v2, 2026; preprint, proof checked twice by this project, see sheet N212) prove the remaining off-diagonal two-point cases.
- **Jaming** (Ann. Inst. Fourier 2011). A \(d\)-dimensional conjecture extending Nazarov's uncertainty principle to general sets \(S,\Sigma\): known for \(d=1\) (Nazarov) and for convex \(S\) or \(\Sigma\). It is Jaming's conjecture.
- **Matrix \(A_2\) conjecture** (Bickel–Petermichl–Wick; Pott–Stoica). Disproved by Domelevo–Petermichl–Treil–Volberg (arXiv:2402.06961); the sharp exponent is \(3/2\). Cruz-Uribe (2025) asks why extrapolation fails to give sharp dependence. Neither is Nazarov's question.
- **Jaming–Kellay–Saba–Wang**, arXiv:2409.07093. "Nazarov's inequality" (Turán-type): its validity at \(T=1/\gamma\) and for symmetric sums is described as open. This is a question about Nazarov's theorem, not a question he posed.
- **Doubtsov–Tselishchev–Vasilyev**, arXiv:2603.05233. Chui's conjecture; Nazarov's two-charge argument is used. No question attributed.
- **Sarason's product problem.** Nazarov disproved Sarason's conjecture (unpublished preprint, 1997). Sarason's general problem (which \(f,g\) give a bounded \(T_fT_{\bar g}\)) is still described as open (Virtanen 2022). Sarason's problem, not Nazarov's.
- **Favard length of the four-corner Cantor set.** The decay exponent is settled: the upper bound \(C(\log N)^A/N\) (Marshall–Uriarte-Tuero, arXiv:2612.32861, preprint; improving \(N^{-1/6}\), Nazarov–Peres–Volberg, and \(N^{-1/5+\varepsilon}\), Marshall) and the lower bound \(c\log N/N\) (Bateman–Volberg) agree up to a power of \(\log N\); the exact order is \(\log N/N\), with an explicit constant (Peng–Tang–Zheng, Hexagon 2612.01998v2, preprint) (N038, N040). Others do not attribute it as a Nazarov conjecture.
- **Dinghuai Wang**, arXiv:2609.08975. "Ombrosi and Nazarov have recently given negative answers to both the Fefferman–Stein-type question and the related weighted weak-type (1,1) question (personal communication)". These are Nazarov's results, not his questions.
- **Engelstein–Jeznach–Mayboroda**, arXiv:2208.07342. Notes that the Jaye–Nazarov reflectionless approach is hard to check for other kernels. No question attributed.
- **Nazarov's own "Unsolved problems" web page** (University of Wisconsin, live about 2006–2010, offline since 2011). Archived copy: `web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html`; the frameset is at `.../web/20100616231304/http://www.math.wisc.edu/~nazarov/unsolved.html`. It lists 11 "problems I tried but could not solve":
  1. small positivity sets of harmonic polynomials in \(\mathbb R^3\) (see `nps-higher-dim-positivity-volume`);
  2. dividing an equilateral triangle into \(n\) congruent polygons;
  3. almost periodicity of \(f_k(0)\) given almost periodicity of \(f_k(z)\) on the circle;
  4. a Salem-type inequality in \(L^p\), \(0<p<2\), for lacunary spectrum;
  5. random sparse spectra \(A\subset\{1,\dots,n\}\) with \(\lvert A\rvert=n^p\), and \(\int_E\lvert P\rvert^2\ge F(\lvert E\rvert)\int_I\lvert P\rvert^2\);
  6. a Turán-lemma variant with constant \(e^{-B(\lvert E\rvert)n+o(n)}\), \(B(0+)=0\);
  7. an \(L^\infty\) bound for the chain \(u_j'=u_{j-1}^2-u_ju_{j+1}\);
  8. is every \(F_{\sigma\delta}\) subset of the circle a set of convergence of a Taylor series with coefficients tending to 0?
  9. weak (1,1) for \(\sup_t\sum_k A(f_k,x,\lambda_kt)\);
  10. "Joel Shapiro's question", which is the WAT conjecture (see `nazarov-shapiro-wat-conjecture`);
  11. \(\int f\bar g=0\) for \(f,g\in L^1\) with \(\lvert f\rvert\lvert g\rvert\in L^1\) and disjoint spectra.

  These are Nazarov's own questions, not attributions by others. OpenAlex full-text searches (log items 40–42) and MathOverflow and Math.SE searches found no paper or post citing the page. The list is recorded here as a lead for the main catalogue.

  Partial status information:
  - **Problem 2** is discussed, without attribution to Nazarov, on Math.SE 1838617 (asked by user "Grigory M", 2016), "Dividing an equilateral triangle into N equal (possibly non-connected) parts". Known there: 5 parts (M. Patrakeev), hence \(5n^2\) and \(10n^2\); 15 and 30 parts (P. Guzenko); \(5n^2\) simply connected quadrilaterals for \(n\ge6\) (MathOverflow); Laczkovich's and Beeson's families of congruent-triangle dissections. Whether 7 is possible is open there.
  - Problems 3–9 and 11 were not status-checked beyond the searches in log items 41–42.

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
- **Second pass (proximity search), Nazarov's answers, ideas or results rather than his questions:**
  - Brian, BLMS 2018, and Brian–Larson 2021: Nazarov's MathOverflow counterexample for four series.
  - Kravitz–Lee 2023: Nazarov resolved Pasteczka's conjecture on MathOverflow.
  - Artstein-Avidan–Florentin 2025: Nazarov's construction for constant width.
  - Ransford 2026 (Esterle's conjecture: method suggested by Nazarov).
  - Buhovsky–Logunov–Sodin 2019: construction suggested by Nazarov.
  - Posobin–Shen 2018: Nazarov's Fourier argument.
  - Holroyd–Liggett 2016: example suggested by Nazarov and Denisov.
  - Vasilyev 2024: Nazarov's lemma; the question there is Baranov's and Dyakonov's.
  - Yu–Huang 2026 and Jaming–Saba 2024: Turán–Nazarov and Nazarov inequalities.
  - Gonçalves–Ramos 2021: Nazarov–Sodin work in progress.
  - Kabluchko–Wigman, Eswarathasan–Wigman, Kurlberg–Wigman: Nazarov–Sodin method or constant.
  - Alfonseca–Zawalski 2026 and Zawalski 2025: Nazarov–Ryabogin–Yaskin–Zawalski theorem; the Alfonseca–Nazarov–Ryabogin–Yaskin approach.
  - Hamming-cube papers citing Ivanisvili–Nazarov results: Di Wu (two papers, 2026), Huang–Ivanisvili 2026, Cao–Fan–Han 2026, Jiao–Luo–Zanin 2026, Chang–Li–Wang 2026, Eskenazis–Ivanisvili 2020, Cordero-Erausquin–Eskenazis 2023, Volberg 2023, Ivanisvili–Li–van Handel 2018.
  - Hytönen 2023 and Bownik–Cruz-Uribe: the convex body domination framework.
  - Domelevo–Petermichl–Treil–Volberg 2024 and Oberwolfach Report 32/2025.
  - Dąbrowski 2026 survey: the Favard problem is Peres–Simon–Solomyak's.
  - Łaba 2014.
  - Rubinstein 2024: Nazarov's approach to Mahler's conjecture.
  - Pott–Reguera–Sawyer–Wick 2016 and Čolović 2025: Sarason counterexample.
  - Kun–Tóth 2025 and Bernshteyn–Bowen–Weilacher 2026: Lyons–Nazarov theorem.
  - Lin–Lu–Zu 2026: Nazarov–Shapiro theorem.
  - Hayman–Lingham, *Research Problems in Function Theory*: problems solved by Nazarov; none posed by him.
  - O'Donnell 2012 open problems: Nazarov's Gaussian surface area result.
  - Verreault survey: the coefficient problem, solved by Nazarov.
  - Guo–Gordon 2026 and Gordon–Peres 2026: acknowledgements and joint work.
  - Oberwolfach Report 53/2009: talks by coauthors.
  - Ferudun 2026: answers a Lyons–Schramm question.
  - Eremenko's unsolved-problems page: Nazarov solved "zeros of sums of simple fractions".
- **All A. I. Nazarov items:**
  - the "Nazarov–Shcheglova conjecture" on 1D Sobolev constants (e.g. Jleli–Samet arXiv:2609.34516);
  - the truncation conjecture for fractional Laplacians (Ignatev–Nazarov–Nichitenko–Tursunbaev arXiv:2608.05433);
  - A. I. Nazarov–Petrov on Tabachnikov's DNA conjecture (Petrunin, Glazyrin–Morić, Larson).
- **Third pass (arXiv abstract search, recent-citation and wider coauthor windows):**
  - Kukavica–Xu, arXiv:2611.33801: the question is Kukavica's; a Logunov–Malinnikova–Nadirashvili–Nazarov bound is shown sharp.
  - Connelly–Gortler–Solomonides, arXiv:1702.08442: a counterexample by Fedja.
  - Mastrantonis–Rubinstein, arXiv:2206.06188: extends suggestions of Nazarov. Borderline; no problem is attributed.
  - Myroshnychenko–Ryabogin et al., arXiv:2611.11635: the planar case was solved by Nazarov–Ryabogin–Yaskin.
  - Sparse domination, Bellman-function and weights papers citing Nazarov's techniques: Osękowski arXiv:2609.14430; Rivera-Ríos arXiv:2609.39812; Gonçalves–Lorist; Chen–Nieraeth–Stockdale; Cruz-Uribe–Laukkarinen–Moen; Hytönen arXiv:2310.08926; Volberg arXiv:1112.6148; Reguera–Thiele; Domelevo et al. (three papers); Nikolski–Volberg; Bu–Yang–Yuan.
  - Krishnapur; Beliaev–Wigman; Lloret–Tolsa; Kim–Montenegro–Peres: Nazarov's results or methods.
  - BIRS 2020 workshop report: Nazarov *answered* Oleszkiewicz's question.
  - Bombar–Fish, arXiv:1809.00459: the Ball–Nazarov theorem.
  - Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation* (JAMS 2016, arXiv:1402.0290): the Katz–Pavlović dyadic equation "enjoys global regularity (by an unpublished argument of Nazarov)". A result, not a question.
  - Oberwolfach Report 56/2006 (Konvexgeometrie; now read): Ryabogin–Zvavitch's talk, joint with Nazarov, answers Weil's local equatorial characterization conjecture negatively in odd dimensions; also Bobkov–Nazarov concentration. Nothing attributed.
  - Kalai's and Tao's blogs (WordPress API): Arman–Bondarenko–Nazarov–Prymak–Radchenko (Schramm's problem); Nazarov–Ryabogin–Zvavitch (Mahler, local); a MathOverflow packing question answered by Nazarov and Martinsson (Tao, Gilbreath post, 2026); Fryntov–Nazarov (lemniscate).
- **M. Nazarov (Yangians):** the question answered by Chang–Hu, arXiv:2608.30293; also Gow (math/0605219), Rui–Song, and Gao–Rui.
- **A. I. Nazarov, further:** Dyda–Lehrbäck–Vähäkangas (Musina–Nazarov); Garmanova (very likely A. I.).
- **S. A. Nazarov** (asymptotic analysis), for example Grunau–Romani–Sweers, and others.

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
13. Author lookup `authorships.author.id:A5067919151` (Fedor Nazarov) → 146 works (143 retrieved). This was used to build the citing query below.
14. Citing query: `cites:<about 50 question-bearing Nazarov works>` combined with a full-text answer-phrase family ("answer a question", "question of", "conjecture of", ...) → 1033 (first 600 retrieved). These were screened by title and keyword, and promising items were fetched.

**Proximity search.** OpenAlex supports `"A B"~k`, and this found far more than exact phrases (for example 11 versus 1 for "Nazarov asked"). Every hit not authored by a Nazarov and not seen in an earlier query was screened by title, venue and area. Plausible items were fetched from arXiv and grepped.

15. `"Nazarov asked"~5` → 11
16. `"Nazarov question"~4` → 57
17. `"Nazarov conjectured"~5` → 266
18. `"Nazarov conjecture"~3` → 180
19. `"Nazarov problem"~3` → 495 (almost all S. A. / A. I. Nazarov, or non-mathematics)
20. `"Nazarov suggested"~4` → 96
21. `"Nazarov posed"~5` → 19
22. `"Nazarov raised"~5` → 13
23. `"Nazarov asks"~5` → 11
24. `"Nazarov wondered"~5` → 3
25. `"Nazarov open question"~6` → 4
26. `"Nazarov private communication"~4` → 32
27. `"Nazarov personal communication"~4` → 18
28. `"Fedja asked"~5 OR "Fedja question"~5 OR "Fedja suggested"~5 OR "Fedja conjectured"~5` → 14
29. `"Nazarov Sodin question|asked|conjecture|problem"~5` (OR of four) → 9
30. `"Nazarov Volberg question|asked|conjecture"~6 OR "Nazarov Treil question|asked"~6` → 35
31. `"answer(s/ing) question Nazarov"~6` (OR of three) → 12
32. Coauthor pairs. The pairs were Kiselev, Ryzhik, Peres, Shapiro, Lyons, Zvavitch, Ryabogin, Petrov, Logunov, Tolsa, Jaye, Eiderman, Nishry, Yakir, Pantea, Peller, Ivanisvili, Stolyarov, Sodin–Volberg and Polterovich, each combined with "Nazarov". Each pair was paired with a word:
    - `question`~6 → 12
    - `asked`~6 → 3
    - `conjecture`~6 → 63
    - `problem`~5 → 7

    One HTTP 429 (rate limit) occurred and was retried after a pause.
33. `cites:W1991482214` (Craciun–Nazarov–Pantea) plus `fulltext.search:"permanence conjecture"` → 20
34. Status rechecks:
    - `cites:W2134736558` (Nazarov–Shapiro), year > 2019 → 6 (no WAT progress found);
    - `cites:<Jaye–Nazarov reflectionless I/II, 4 IDs>`, year > 2023 → 6.
35. Three `openalex:` ID lookups for abstracts and open-access links: Oberwolfach Reports, Zenodo deposits, Glazyrin–Morić.
36. Recent-citation sweep: `cites:<37 F. Nazarov works published 2018 or later>` combined with full-text proximity phrases (Nazarov plus question, asked, conjecture or problem, windows ~6–8) → 145 (33 not seen in earlier queries). Screened by title and fetched where plausible. This yielded `anp-lp-relaxation-monotonicity` and `kns-schwartz-convergent-interpolation`.
37. `"Heo Nazarov Seeger conjecture"~6 OR "Heo Nazarov Seeger conjectured"~6` → 1 (Guth–Wang–Zhang; see `hns-endpoint-local-smoothing`).
38. Wider-window coauthor groups. Each query was `"<coauthor> Nazarov <word>"~9`, with word ∈ {question, asked, conjecture, problem}, OR-ed over a group of coauthors:
    - g1: Seeger, Heo, Kulikov, Amir, Reznikov, Vasyunin → 61
    - g2: Ombrosi, Lerner, Petermichl, Skreb, Malinnikova, Nadirashvili → 84
    - g3: Shterenberg, Zlatoš, Hytönen, Yaskin, Alfonseca, Fish → 10
    - g4: Prymak, Radchenko, Bondarenko, Aleksandrov, Kislyakov, Belov → 1
    - g5: Borichev, Nikolski, Zatitskii, Craciun, Reguera, Wick → 12
    - g6: Peres, Sodin, Volberg, Treil, Logunov, Kiselev → 359 (mostly noise from Nazarov–Treil–Volberg and Bellman-function papers)
    - g7: Ryabogin, Zvavitch, Tolsa, Jaye, Polterovich, Petrov → 31
    - g8: Lyons, Shapiro, Peller, Pantea, Ivanisvili, Ryzhik → 70

    New candidates were screened by title and the plausible ones fetched. This yielded `lyons-nazarov-measurable-chromatic-free-group` (Bernshteyn); the rest were discards (third-pass list above).
39. Status rechecks:
    - `cites:` Abreu 2022 (W4309583150) → 11 citing works (10 time-frequency papers, plus Abreu–Shirai arXiv:2605.17296, grepped); none proves the basin identities;
    - `cites:` Bowen–Kun–Sabok since 2025 → 19; none claims Question 1.5;
    - `cites:` the Eiderman–Nazarov Oberwolfach abstract (W4300538780) → 0;
    - full text `"maximum principle" "Riesz" "Eiderman"` since 2024 → 3: Tolsa's ICM survey (arXiv:2607.16457), which calls the missing maximum principle the main obstacle; Merlo–Mourgoglou–Puliatti, arXiv:2505.23478; Mazalov–Paramonov–Fedorovskiy. None claims the maximum principle;
    - intersection body operator: periodic, fixed point and Lyapunov queries, 2025–26 → found Spektor arXiv:2607.09412 and Lin arXiv:2611.23812.
40. `"Nazarov web page"~5 OR "Nazarov homepage"~5 OR "Nazarov home page"~5 OR "Nazarov unsolved problems"~6 OR "Nazarov website"~5 OR "Nazarov webpage"~5` → 10. All noise; Bombar–Fish cite the Ball–Nazarov theorem.
41. `"Nazarov disjoint spectra"~10 OR "Nazarov set of convergence"~10 OR "Nazarov equilateral triangle congruent"~12 OR "Nazarov Salem inequality"~8 OR "Nazarov almost periodic analytic"~10 OR "Nazarov harmonic polynomial positive"~10` → 2, both unrelated. Checks for problems on Nazarov's web page.
42. Further checks for problems on Nazarov's web page, each with `publication_year:>2005`:
    - `"sets of convergence" AND ("power series" OR "Taylor series") AND ("F sigma delta" OR "Fσδ" OR "F_{\sigma\delta}" OR "Herzog Piranian")` → 0
    - `"set of convergence" AND "Herzog" AND "Piranian"` → 2 (unrelated)
    - `"disjoint spectra" AND "integrable" AND "orthogonal" AND "Nazarov"` → 2 (unrelated)
    - `("u_{j-1}^2" OR "dyadic model" OR "Obukhov") AND "Nazarov"` → 188, mostly dyadic harmonic analysis. The fluid-model hits were checked: Tao 2016 (discarded); Constantin 2007 (PDF blocked).
43. Oberwolfach Reports (source `S159844132`): `"Nazarov question"~8 OR "Nazarov asked"~8 OR "Nazarov conjecture"~8 OR "Nazarov problem"~8 OR "Fedja"~1` → 4 (2006/56, 2009/53, 2025/32, 2025/53, all read); `"problem session" AND Nazarov` → 0.
44. Further proximity variants, excluding the 2,026 work IDs returned by earlier queries:
    - `"Nazarov believes"~4 OR "Nazarov believed"~4 OR "Nazarov expects"~4 OR "Nazarov expected"~4 OR "Nazarov speculated"~4 OR "Nazarov challenge"~4 OR "Nazarov conjectures"~4 OR "Nazarov poses"~4 OR "Nazarov wonders"~4 OR "Nazarov inquired"~4 OR "Nazarov hypothesized"~4` → 429 (65 new). Almost all are the Nazarov cyclization in chemistry, or non-mathematics. The mathematics hits are Lerner–Ombrosi arXiv:2610.34099 (acknowledgement) and Katsnelson arXiv:1406.4946 (Nazarov's inequality).
    - `"motivated question Nazarov"~6 OR "Nazarov mentioned problem"~6 OR "Nazarov told problem"~6 OR "Nazarov brought attention"~8 OR "Nazarov communicated problem"~6 OR "Nazarov proposed problem"~6 OR "Nazarov drew attention"~8 OR "Nazarov pointed problem"~6` → 7 (6 new). This yielded Liflyand 2006 → `nazarov-lebesgue-constants-ball-lower-bound`. Kelly's 2014 UT Austin thesis could not be fetched (HTML returned).
    - Russian: `"Назаров вопрос"~5 OR "Назарова вопрос"~5 OR "Назаровым поставлен"~5 OR "Назаровым поставлена"~5 OR "Назаров спросил"~4 OR "гипотеза Назарова"~2 OR "задача Назарова"~2 OR "предложена Назаровым"~3 OR "предложил Назаров"~3 OR "Ф. Л. Назаров"~1` → 60 (29 new). All are non-mathematics or other Nazarovs, except Katsnelson (above).
45. Status of the Lebesgue-constant conjecture (`publication_year:>2005`):
    - `"Lebesgue constants" AND "Nazarov" AND ("Littlewood" OR "ball")` → 14
    - `"Lebesgue constants" AND ("contains a ball" OR "containing a ball" OR "contain a ball") AND ("lower bound" OR "lower estimate" OR "from below")` → 2
    - `"Lebesgue constant" AND "Yudin" AND ("convex" OR "ball") AND ("lower" OR "below") AND "Littlewood"` → 4

    Read: Kolomoitsev–Lomako arXiv:1801.00608; Dencker–Erb–Kolomoitsev–Lomako arXiv:1608.03451; Burgin–Mao arXiv:2609.26619; Hanson arXiv:2003.01561; Konyagin, Sb. Math. 2025 (Math-Net PDF). None mentions the conjecture. Ash–De Carli (TAMS 2009) is blocked by the publisher and has no arXiv version.
46. More proximity variants, excluding the 2,141 work IDs returned by earlier queries:
    - `"Nazarov interesting question"~6 OR "Nazarov interesting problem"~6 OR "Nazarov natural question"~6 OR "Nazarov natural conjecture"~6 OR "Nazarov remarked interesting"~8 OR "Nazarov would be interesting"~8 OR "Nazarov remains open"~6 OR "Nazarov still open"~6 OR "Nazarov is open"~5 OR "Nazarov unsolved"~5` → 148 (140 new)
    - `"Nazarov unknown whether"~8 OR "Nazarov not known whether"~8 OR "Nazarov does not know"~6 OR "according to Nazarov"~2 OR "Nazarov believe true"~8 OR "Nazarov expected true"~8 OR "Nazarov thinks"~4 OR "Nazarov guess"~5 OR "Nazarov guessed"~4 OR "Nazarov predicted"~4` → 139 (131 new)

    The mathematics hits were grepped: De Ponti–Farinelli arXiv:2104.12097, Carbonaro–Dragičević arXiv:1908.00143, Yakir arXiv:2007.11271, Hytönen–Vähäkangas arXiv:1201.0648. All cite Nazarov's results. The remaining hits are S. A. or A. I. Nazarov, or not mathematics.
47. Coauthors missing from items 32 and 38, excluding the 2,412 work IDs returned by earlier queries. Each query OR-ed `"<name> Nazarov <word>"~6` (name first) and then `"<word> <name> Nazarov"~6` (word first), with word ∈ {question, asked, conjecture, problem, conjectured}:
    - g9: Bobkov, Ball, Holtz, Olevskii, Ulanovskii, Lyubarskii, Feldheim, Podkorytov → 0 / 0
    - g10: Eremenko, Ransford, Kalai, Kozma, Rudelson, Klartag, Latała, Oleszkiewicz → 0 / 1 (chemistry)
    - g11: Ghosh, Krishnapur, Virág, Konyagin, Belinsky, Kayumov, Osękowski, Bañuelos, Lacey, Thiele, Gordon, Zawalski → 10 / 1, all seen before (Gordon–Moroz–Nazarov combustion papers; Cabré's surveys arXiv:2112.08277 and 2603.03161 cite it only for the model)

    Sanity check: `"Nazarov asked"~5` still returns 11. A three-word window of 6 is order-sensitive, hence both orders.
48. `raw_author_name.search:Michael Kelly` with full text Nazarov, 2011–2018 → 5. Bianchi–Kelly arXiv:1312.0244 cites only Nazarov's Fourier-analytic proof of Bourgain–Milman; the 2014 thesis is blocked by a CloudFront 403.
49. Forward-order variants, which catch "question posed by F. L. Nazarov" and the like, since two-word proximity is order-sensitive: `"question Nazarov"~4 OR "conjecture Nazarov"~4 OR "asked Nazarov"~4 OR "suggested Nazarov"~4 OR "proposed Nazarov"~4 OR "posed Nazarov"~4 OR "raised Nazarov"~4 OR "conjectured Nazarov"~4` → 576 (all retrieved; 98 not seen before).
    - New mathematics hits were checked. Solyanik arXiv:2609.27687 (central maximal function): "this one-dimensional idea was proposed independently by Fedor Nazarov", an idea, not a question. Slavin–Zatitskiy arXiv:2301.01846: an argument suggested by Nazarov.
    - The rest are applications of Nazarov's uncertainty principle or theorems, M. Nazarov (Nazarov–Sklyanin), or not mathematics. Bourdon–Shapiro (2000) is closed access and was not read.
50. Indirect phrasings modelled on Liflyand's sentence: `"Nazarov his conjecture"~8 OR "Nazarov his question"~8 OR "Nazarov he asked"~8 OR "Nazarov he conjectured"~8 OR "Nazarov he suggested"~8 OR "Nazarov who conjectured"~4 OR "Nazarov who asked"~4 OR "open problem Nazarov"~5 OR "Nazarov has asked"~4 OR "Nazarov has suggested"~4 OR "Nazarov has proposed"~4` → 16 (3 new, none mathematics). Stopping point of the search.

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

- Second pass:
  - `ab:Nazarov & ab:problem` → 121 (100 retrieved)
  - `ab:Nazarov & ab:counterexample` → 5
  - `ab:Nazarov & ab:negative` → 26
  - `ab:Nazarov & ab:solves` → 1
  - `ab:Nazarov & ab:affirmative` → 2
  - `ab:Nazarov & ab:hypothesis` → 4

Snippets within ±200 characters of "Nazarov" were filtered for question, conjecture, problem, asked, posed, raised, answer, suggest or open. The only new item was Čučković–Nikpour; the second pass gave nothing new.

### arXiv
- Export API title and author search, throttled to 3 s, for about 83 candidate papers taken from the OpenAlex and zbMATH hits. Run in two batches: 63 candidates, then 20.
- e-print sources were fetched and grepped for `Nazarov|Fedja|Fedor`, followed by keyword triage (ask, question, conjectur, problem, posed, raised, wonder, suggest) near the match.
- Mismatched title hits were corrected manually where possible.
- Second pass: five more batches, with 33, 5, 12, 10 and 10 candidates, taken from the proximity hits and the citing set.
- Direct fetches:
  - 1507.08329 (Jaye–Nazarov II)
  - 1010.3050 (Craciun–Nazarov–Pantea)
  - 1305.5303 (Gopalkrishnan–Miller–Shiu)
  - 2610.11679 (Feliu)
  - 2409.01598 (Xu)
  - 1903.03071 (Boros–Hofbauer)
  - 2607.22306 (Gelfand-type REU)
  - 2609.32179 (Chen–Liu–Liu)
  - 2604.22567 (Muirhead–Wigman)
  - 2210.09443 and 2508.13352 (Bownik–Cruz-Uribe; Cruz-Uribe)
  - 1809.07200 (Hayman–Lingham)
  - 1204.6447 (O'Donnell)
  - 1811.05584 and 1608.04021 (Hamming-cube Poincaré)
  - 2607.18487 (Gordon–Peres)
  - 1212.0247 (Łaba)
  - 2512.17071 (Kun–Tóth)
  - 2606.11558 (Bernshteyn–Bowen–Weilacher)
  - 2001.09454 (SVZ I)
  - 2309.04874 (Osipov)
- **Third pass: export-API abstract search** (`search_query=abs:Nazarov AND abs:<word>`, stemmed; hit counts):
  - question 26 (questions 26)
  - conjecture 37 (conjectured 37, conjectures 37)
  - problem 31 (problems 31)
  - asked 3; asks 3
  - posed 3; raised 3
  - open 11
  - answer 13 (answers 13, answering 13)
  - suggested 8
  - negative 7; affirmative 0
  - `abs:Fedja` 0

  The identical counts for word variants confirm stemming. All abstracts were read; Fedor Nazarov items that were not his own papers were fetched.
- A sixth candidate batch (from the recent-citation sweep) stalled after the export API slowed to 14–20 s per request and then timed out, so it was killed. The remaining candidates were fetched directly by arXiv ID, taken from OpenAlex `ids`:
  - 2306.14013 (KNS) and 2503.15733 (Cassese–Ramos)
  - 1604.07349 (Bernshteyn)
  - 2508.19411 (Amir–Nazarov–Peres) and 2609.03856 (Gan)
  - math/0402412 (NPS) and 2609.11444 (Z. Wang)
  - 2607.09412 (Spektor) and 2611.23812 (Lin)
  - 2511.11283 (Roos–Seeger) and 1909.10693 (Guth–Wang–Zhang)
  - 1809.00459 (Bombar–Fish)
  - plus the discards listed in the third pass

### Open-access PDFs (pdftotext + grep)
- **Fetched and grepped:** Ball 2001; Ortega-Moreno thesis; Luo–MacGregor 1998; Klemeš 1996; David–Mattila 2000; Rydhe thesis 2017; Parfenov 2024; Oberwolfach Report 2025/53.
- **Blocked by the publisher (HTML/captcha):** Čučković–Nikpour; Lust-Piquard 1997; Pott–Strouse 2006; Nikolski 2006; Erdélyi 2001.
- **Second pass, fetched:** Oberwolfach Reports 32/2025 and 53/2009 (publications.mfo.de); Glazyrin–Morić (EPFL repository).
- **Second pass, failed:** Oberwolfach Report 56/2006 (returned XML).
- **Russian sources (Math-Net.Ru):**
  - Shkredov 2008 and Arutyunyan–Kosov 2015: grepped, nothing attributed;
  - Baranov–Havin and Shkredov 2010: download failed.
- **Zenodo records (metadata and abstract via OpenAlex):**
  - Shimizu 2026, an endotactic permanence claim (recorded in the Craciun–Nazarov–Pantea entry);
  - Ferudun 2026, discarded;
  - Uyar 2026, a "Left to Solve" problem-catalogue note (no Nazarov item).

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
- gilkalai.wordpress.com Nazarov question asked. Found only Nazarov's results, e.g. Schramm's constant-width problem solved by Arman–Bondarenko–Nazarov–Prymak–Radchenko.
- terrytao.wordpress.com Fedja Nazarov question. Found only Nazarov's unpublished results and remarks.
- "question of Nazarov" / "asked by Nazarov" / "Nazarov asked" arXiv 2026. Found only M. Nazarov (Yangians) and A. I. Nazarov items.
- "conjectured by Nazarov" / "conjecture of Nazarov" 2025–2026. Found the NTV conjecture (already catalogued), the Cruz-Uribe survey, and MathDB entries.
- "Left to Solve" open problems catalogue Nazarov. Then the site's JSON API `GET https://www.lefttosolve.com/api/problems?q=Nazarov` → 4 items, none posed by F. Nazarov.
- mathdb.com Nazarov question open problem. Only the Kurlberg–Wigman Nazarov–Sodin-constant conjectures.
- Eremenko, *Unsolved problems in function theory* (math.purdue.edu/~eremenko/uns1.html). Nazarov appears only as a solver or contributor.
- "asked by F. Nazarov" / "Nazarov asked whether" (variants with 2025–2026). Nothing new.
- "proposed by F. Nazarov". Surfaced the 2008 UW–Madison mathematics newsletter, which points to Nazarov's unsolved-problems page. The page was then recovered via the Wayback availability API (`archive.org/wayback/available?url=www.math.wisc.edu/~nazarov/unsolved.html`) and the CDX listing (`web.archive.org/cdx/search/cdx?url=math.wisc.edu/~nazarov/*`). See "Related but not attributed".
- Verified the run time against external HTTP `Date` headers.

### Other sources
- **MathOverflow:** fedja's question list (25 questions); exact-phrase site search "question of Nazarov" → 0.
- **MathOverflow, StackExchange API:** `GET /2.3/users/1131/questions?site=mathoverflow` → 25 questions (status snapshot above).
- **StackExchange excerpt search** (`GET /2.3/search/excerpts?q=<phrase>&site=…`), hit counts given as MathOverflow / Math.SE:
  - "question of Nazarov" 0/0
  - "Nazarov asked" 0/0; "asked by Nazarov" 0/0
  - "Fedja asked" 0/0; "asked by Fedja" 2/0 (→ MO 23690, MO 352484)
  - "Nazarov conjectured" 0/0; "conjecture of Nazarov" 0/0
  - "Nazarov's question" 0/0; "Fedja's question" 1/0 (a meta-discussion)
  - "Nazarov posed" 0/0; "problem of Nazarov" 0/0; "Nazarov suggested" 0/0
  - "Fedor Nazarov" 7/1; "Fedja Nazarov" 2/1 (all results, answers or acknowledgements)
- **StackExchange advanced search** (`/2.3/search/advanced`, MathOverflow) for problems on Nazarov's web page:
  - "equilateral triangle congruent pieces" 12; "equilateral triangle into congruent" 15 (→ Math.SE 1838617 via MO 471038)
  - "set of convergence power series boundary" 8; "F sigma delta set of convergence" 15 (nothing relevant)
  - "disjoint spectra integrable product" 0; "Turan lemma exponential sums" 0; "infinite chain u_j dyadic model bound" 0
  - for the MO 23690 sub-question: "consecutive integers represented binary quadratic form" → MathOverflow 4, Math.SE 0. `/2.3/questions/23690/linked` → MO 23943. OpenAlex full text `"consecutive integers" AND "binary quadratic form" AND ("positive definite" OR "represented") AND ("uniform" OR "universal")`, year > 2009 → 29, nothing relevant.
- **AIM Problem Lists (aimpl.org):** all 164 list front pages and all 809 section pages were crawled (`http://aimpl.org/<list>/<n>/`); problem posers appear there as "[Name]". `grep -i "nazarov|fedja"` → 0. The bibliography pages are client-side rendered and were not searched.
- **Blogs via the WordPress.com API** (`public-api.wordpress.com/rest/v1.1/sites/<site>/posts/?search=Nazarov`): gilkalai.wordpress.com → 2 posts; terrytao.wordpress.com → 6 posts. Contexts near "Nazarov" were filtered for question words; there are only results and answers (see the discards).
- **Semantic Scholar snippet search:** six attempts across the session, spaced 40 s or more apart, all HTTP 429 (rate limited). Not used.
- **Other problem collections:**
  - Open Problem Garden search for "Nazarov": the site returns a generic listing with no Nazarov item.
  - Wikipedia search API (`Nazarov conjecture OR "question of Nazarov"`): only Nazarov's results (Mahler local minimality, Fryntov–Nazarov lemniscates). *List of unsolved problems in mathematics* (raw wikitext): no "Nazarov".
  - Krishnapur's thesis (arXiv:math/0607504): a Nazarov–Sodin–Volberg result (personal communication).
  - The Hough–Krishnapur–Peres–Virág book PDF (CiteSeerX) is blocked.
- **CORE API v3** (`api.core.ac.uk/v3/search/works/?q=…`) without a key: a plain phrase query returned 0 hits. Six `fullText:"…"` attribution phrases returned HTTP 500 or 429. Unusable.
- **HAL full text** (`api.archives-ouvertes.fr/search/?q=fulltext_t:"…"`), 12 attribution phrases: all 0 except `"Nazarov (personal communication)"` → 4. These are Le Balc'h arXiv:2406.16036, Le Balc'h–Souza arXiv:2401.00441, Ervedoza–Le Balc'h (HAL 03616317) and a glaciology paper; all report Nazarov's results (ongoing Logunov–Malinnikova–Nadirashvili–Nazarov work), not questions.
- **the main scholarly search engine:** blocked. Not used.

### Known gaps
- Problem Book 3 was not read beyond its table of contents. Nazarov is not listed as a problem author there; Sarason's 7.9 is the related entry.
- The Kalai and Tao blogs were checked only by web search, not by full crawl.
- **Oberwolfach reports read:** 2006/56 (via EMS Press, `ems.press/content/serial-article-files/46086`), 2009/53, 2017/34, 2025/32 and 2025/53. Other reports were covered only through OpenAlex full text (log item 43).
- **Status rechecks done in the second pass:** WAT (no progress found after 2019), the Lyons–Nazarov one-ended case (no progress in two 2025–26 papers), and Craciun–Nazarov–Pantea (status as of October 2026). Random-plane-wave percolation was not rechecked.
- The Alfonseca–Nazarov–Ryabogin–Yaskin survey with open questions (2023) is cited only by coauthors, so it was not mined.
- OpenAlex full text covers mainly open-access PDFs. Closed-access journal papers that attribute questions only in their body may be missed.
- Semantic Scholar (always rate limited) and the main scholarly search engine (blocked) were unavailable. The arXiv export API throttled heavily late in the session. Full-text search of arXiv itself (beyond abstracts) was therefore possible only through OpenAlex.
- Questions that Nazarov's own papers list as open (for example the 2005 NPS §7 questions, or the KNS and ANP questions) were found only when a later paper cites them. A systematic pass over the "open questions" sections of all of Nazarov's papers was not part of this task.
- Nazarov's archived unsolved-problems page (11 problems) was found late. Except for problems 1 and 10, its problems were not checked for later solutions or attributions.
- Status of the 2026 claims (Z. Wang's positivity bound, the Craciun–Nazarov–Pantea Zenodo deposits, and Teng Zhang's lemniscate claim) is as stated by their authors; none was verified at that time. Since then the proof of the lemniscate theorem was checked completely, twice (sheet N153, 2026-12-22); for the conjectures of Craciun, Nazarov and Pantea see the sheets N199–N202.
- Surveys and theses are under-covered. Liflyand's 2006 survey, an open-access journal outside arXiv, was found only through a late proximity variant. Other surveys of this kind, for example in Russian journals, closed-access books, or theses, may contain further attributions.
