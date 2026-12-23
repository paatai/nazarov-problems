Curated by Paata Ivanisvili

# Paper audit 4 of `paper/disc-capacity` (second audit of version 2)

- Audited file: `main.tex`, version 2 of 22 December 2026, md5 `db1e4327d24de3380870af47058557d9` at the start (03:22 PT) and at the end, 12 pages.
- Other files: `code_audit4/fixes.diff` (fixes), `code_audit4/optional_1.diff`, `optional_2.diff`, `optional_3.diff`, `optional_all.diff` (additions with proofs, not needed for acceptance), `code_audit4/check_audit4.py` with its output (evidence only).
- The report and the folder of the other auditor of this version were not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 5 (wording only).

I read every proof line by line and derived every step again. Every numbered statement is correct as printed, and every proof is complete. The main theorem answers the question of Borichev, Nazarov and Sodin. No earlier or parallel solution was found.

In addition I found short complete proofs of the two expectations of Section 7 and of the version for the closed disc (Section 7 below). They are stronger statements and need a second check before they are used.

## 2. Statements and proofs

"Correct" means: statement correct as printed, proof complete and correct.

| Item | Result | Points that I checked in particular |
|---|---|---|
| Definition 1.1, (1.1), remarks in Section 1 | correct | cap D = 1, E in A_delta in A_{c delta}; for z0 in D and r <= 1 the set D ∩ D(z0,r) contains a disc of radius r/2 |
| (F1)-(F5) | correct | (F1) for open sets: the boundary of a component lies in the boundary of the set; (F5) with the everywhere statement |
| Lemma 2.1 | correct | monotone convergence for the kernel plus b; I(nu_n)+b = nu(F_n)^{-2} times the truncated integral |
| Lemma 2.2, (1.4) | correct | s = (mu(C)-1-eta) log\|z\| + O(1); upper limits at K only from the semicontinuity of u and L-p_w >= 0; second part with the disc of radius r, r -> 1 |
| Lemma 2.3 | correct | y/(1+y) <= log(1+y) <= y; e^{-delta} >= 1-delta; (ii) uses delta <= Lambda only |
| Lemma 3.1 | correct | mean value of h gives nu(C) = 1, then h = 0 |
| Lemma 3.2 | correct | 0 < d <= h < 1, \|z-b\| = 2h-d, \|z-y\| >= h; factors 7/2 and 5 |
| Proposition 3.3 | correct | S in D(0,3/2) because T >= log 2; (3.1); I(nu') <= 2 log 5 + T' by two uses of the bound for p_{nu'} and Fubini; k0 = 2/175 |
| Lemma 3.4 | correct | on \|z\| = 1+R: g >= 1, u <= log(1+R) <= R; the last statement is empty for c' > 1 |
| Proposition 3.5, Remark 3.6 | correct | cases L <= l and L > l; T >= l >= log 2 because R <= 1/2; only the disc \|z\| <= 3/2 is used |
| Theorem 1.4(a) | correct | (3.5), (3.6): log(R/eps) <= log(1+y) = delta/rho, last term <= R/rho <= 1/2, x log(2/x) <= 2/e |
| Theorem 1.2, Corollary 1.3 | correct | scaling by Lambda/delta if delta > Lambda; constant k/2; kappa does not depend on c |
| Proposition 1.6 (one reader before) | correct, both parts | {p >= T} in {p >= L-(1-c)delta} in A_{c delta}; example: u = log\|z\| - (delta-Lambda), capacity of A_{c delta} exactly min{1, e^{(1-c)delta} eps} |
| Proposition 1.7 (one reader before) | correct | r <= 2 k1 eps^c rho^{1-c}; the case log(1+delta/eps) <= 1 is impossible since 2e k1 < 1 and eps <= r; 4 k1 e^{3/2} = 0.448 < 1; (1-c')(L-l) = L-T > 0 gives l < L; p > log(1/(2r)) > T on D ∩ D(z0,r). The remark on the order of r is correct |
| Corollary 1.8 | correct | also for constant P |
| Lemma 4.1, (4.1) | correct | 1 - m P_a >= 0, mass 1; radius of the disc computed again |
| Theorem 1.4(b) | correct | Step 1: N/rho <= N/m + 1, then N <= 5m if delta >= m, N < e eps if delta < m; Step 2: concavity of x^c; Step 3: m <= N <= 6 rho <= 6 c delta, e^{-1/3} < 3/4; C = 24 is enough |
| Corollary 1.5 | correct | (ii): 1/log 2 < 2 |
| (G1), (G2), Lemma 5.1 | correct | mean over \|z\| = r gives nu(D) = 1; comparison with V log\|z\|/log s |
| Theorem 1.9 with equality, Remark 5.2 | correct | V > 0; upper limits at K and at the circle; both inequalities for V_D of a disc; factor (1-c)/c |
| Corollary 5.3 and the paragraph after it | correct | capD K >= cap K/beta, beta <= 2 or 3 eta; 1-s^{2c} >= c eta/2; quotient (1+o(1))(2 eta)^{1-c}, eta = (2+o(1)) delta/log(1/cap E) |
| Proposition 6.1, Sections 6.2, 6.3 | correct | level sets of g are discs of radius delta R/s; the new three-line proof of 6.3 is correct |
| Section 7 | the stated facts are correct | limit 4^{1-c}; factor of order 1/c for delta = m <= c; order of the area of the examples |

The replacement of the number R_* of the report by rho(delta, eps) (point D1 of `STATUS.md`) is correct; the paper proves everything directly with rho.

## 3. Does the main theorem answer the printed question?

Yes. The quotation in Section 1.1 agrees word for word with pp. 57-58 of the journal version (read as page images) and with arXiv:math/0301217v2; the title of Section 6.2 is correct. The question of the last paragraph is to replace the interval by the unit disc and length by capacity. Theorem 1.2 gives the lower bound for all c, delta and E, Corollary 1.3 the "asymptotic" bound, Corollary 1.5 shows that the "ideal" bound is false, and Theorem 1.4 with Proposition 1.6 gives the order. The two choices of the paper are justified in the text: only constants are allowed as harmonic summand (Proposition 6.1 shows why), and the capacity is the logarithmic one (Theorem 1.9 treats the other one).

One point is not mentioned in the paper: it takes E in the open disc, while the interval in the source is closed. For capacity the circle is not negligible. The result is the same for sets in the closed disc; see addition 3 below.

The remark on the comparison lemma of the source is correct: there the threshold for the length depends on delta_0.

## 4. Citations

Read in the originals or in the authors' copies:

- [BNS]: quotation, Section 3 (comparison lemma), bibliographic data.
- [CDL, Theorem 1.1]: cap <= 2 r eps for polynomials with maximum 1 on |z| = r. [Lub, Theorem 1.1]: the same for exponentials of potentials of total mass at most n (case p = infinity, constant 2). Both as used in (1.4).
- [BGZ, Corollary 2.5]: t^n Cap{phi < -s-t} <= s^n Cap{phi < -s} for phi in the class F(Omega), Omega bounded and hyperconvex; the authors attribute the case of test functions to [Ko]. As stated in Remark 5.2 and Section 1.6.
- [Ze] and [GZ]: estimates for one sublevel set in several variables. As stated.
- [Iv]: Theorem 1.1 (order |E|^c (log 1/|E|)^{-2(1-c)} for fixed delta) and Section 3 (stopping time argument). As stated.

Checked with abstracts, reviews, tables of contents or later papers that quote the numbers (books and two articles not at hand):

- [An1] (capacity, potentials) and [An2] (area, unit disc): the survey arXiv:math/0601680 of the same author, Sections 3.1 and 3.3. [ELS]: abstract, and the same survey. [Ma]: abstract.
- [GM, Section III.9]: "Estimates for Harmonic Measure", p. 104; Theorem 9.1 there compares the harmonic measure with 1/log(1/cap E).
- [Ra]: Sections 2.3 "The Maximum Principle", 3.1 "Potentials", 3.3 "Equilibrium Measures", 3.7 "The Generalized Laplacian". [ST, Chapter II, §5]: "Green Potentials" (first edition, which is the cited one).

The 14 published entries of the bibliography were compared with Crossref, zbMATH or the page of the publisher: authors, titles, volumes, pages, years and DOIs are correct. The title of the companion paper [Iv] agrees with its `main.tex`. Every entry is cited, and there are no undefined references.

## 5. Novelty (22 December 2026, 03:25-03:55 PT)

- arXiv: 25 queries (sublevel sets and capacity, logarithmic potentials, Remez and Bernstein-Walsh inequalities, two constants, lemniscates, Green capacity, spreading and comparison lemma, Blaschke products, and others), titles read.
- Crossref: 3 queries since 2004. zbMATH: 4 queries. HAL: 3 queries. DataCite, which contains Zenodo: 4 queries.
- World Research State: the complete lists of papers (12195) and of question records (17678), searched for the authors' names, for the identifiers of the source and for the key words quasianalytic, sublevel, subharmonic, logarithmic potential, logarithmic capacity, Remez, Bernstein-Walsh, harmonic measure, equilibrium measure, lemniscate, spreading; also the addresses in its registry: no related entry.
- Hexagon: 15 queries, and a key word search in the titles and abstracts of all 525 works that the server lists under complex variables and classical analysis: no related entry.
- Works that cite the source: 7 entries in one citation index (with duplicates); none treats Section 6.2. A second index counts 4 but did not return the list. Web search: 2 queries.

Nothing answers the question or contains Theorem 1.2, 1.4, Proposition 1.6 or 1.7. The nearest papers concern one sublevel set (for example arXiv:2407.19539, area of sublevel sets of Blaschke products). The sentences on novelty in Section 1.6 and in Remark 5.2 are fair, and the credit to earlier work is fair.

## 6. MINOR points (all in `code_audit4/fixes.diff`)

- **M1, Section 7, two places.** "we have not carried this out": according to `STATUS.md` proofs exist in a note, so the sentence is not accurate. New: "but we do not prove this here." and "We do not prove this here either."
- **M2, Section 5 and Remark 5.2.** V_D is defined for compact sets only, but Remark 5.2 uses V_D(A_t), and A_t need not be compact. New in the definition: "... and V_D(F) = log(1/capD F); for compact sets this agrees with the first definition." Also "a nonincreasing function on (0,infinity) with values in [0,infinity]", because V_D(A_t) can be 0 or infinity.
- **M3, Section 6.3.** The function v(z) = u(z) - m log|z-a| is not defined at z = a, but v(a) is used. New: "Let v = U_{mu - m delta_a} - M. This function is subharmonic on C, u(z) = m log|z-a| + v(z), and ..."
- **M4, Section 1.5.** "Let K in E be compact": add "with cap K > 0", since the equilibrium potential is used.
- **M5, proof of Corollary 1.8.** The zeros have to be "counted with multiplicity".

House style: author line and `pdfauthor` are exactly as prescribed; the acknowledgment sentence occurs exactly once; no other names of tools or companies and no e-mail address; abstract 1223 characters. The sentence on the first version of the paper in Section 1.6 is correct; it can stay.

Build: three runs, no warnings, 12 pages; the stored `main.pdf` has the same text. With `fixes.diff` (applied with `patch -p1`): no warnings, 12 pages, md5 of the result `a130eee9cdfb549d8801e0112b5904a0`. The script `code/check_numbers.py` was run again: output identical, all checks pass.

## 7. Optional additions (complete proofs in the diffs; a second check is needed before use)

Apply `fixes.diff` first, then one of the optional diffs or `optional_all.diff` (all three). Tested: no warnings; 13, 13, 12 and 14 pages. The md5 of `main.tex` with `fixes.diff` and `optional_all.diff` is `63ea786e52a9711212d49bd40060be7c`.

**Addition 1 (`optional_1.diff`): the exact order with absolute constants.** New part (c) of Theorem 1.4: for all eps in (0,1), 0 < delta <= log(1/eps) and c in (0,1) there is an admissible triple with cap E = eps and cap A_{c delta} <= C eps^c rho^{1-c}, C absolute. So the factor 1/c disappears, and the order of the infimum is known for all c, delta and cap E up to an absolute constant. This proves the expectation in the second paragraph of Section 7.
Proof in short: only c delta < rho has to be treated, and there rho <= e eps^c rho^{1-c}, so cap A_{c delta} <= 240 rho is enough. Put l = 60 rho, m = 2 rho, take n > 2m/(c delta) atoms of mass m/n at the points (1-d)e^{ijd}, d = l/n. (1) The sum of the Poisson kernels is at most 30/d = n/m, so the measure is positive. (2) u <= -delta on the union of the n discs of radius s0 = (d/2) e^{-n delta/m}; the energy of the mean of the arc lengths is at most delta/m + log(60/l), and log(1+y) <= y(1+y)^{-1/2} gives capacity at least eps; the capacity depends continuously on the radius. (3) -u <= 8md/|z-1| <= 2m/n < c delta for |z-1| >= 4l.

**Addition 2 (`optional_2.diff`): area.** For every admissible triple with |E| > 0 one has |A_{c delta}| >= k2 |E|^c min{1, delta/log(1/|E|)}^{2(1-c)}, k2 absolute, and for fixed c and delta this order is sharp. This answers the paragraph "Area" of Section 7.
Proof in short: Proposition 1.7 and cap F >= (|F|/pi)^{1/2} give a spreading statement for the area. For density points x of E take the largest good radius r(x) and use Vitali's covering lemma. The function f(s) = s^c min{1, delta/log(e^2/s)}^{2(1-c)} is nondecreasing and f(s)/s is nonincreasing, so the sum over the discs is at least f(|E|/pi). The discs of Theorem 1.4(b) show that the order is right.

**Addition 3 (`optional_3.diff`): the closed disc.** The bound (1.2) holds with the same constant if E is a Borel subset of the closed disc. Proof: for compact K in E and small eta > 0 the open set {u < -delta+eta} contains sK for s < 1 close to 1, and (u, sK, delta-eta) is an admissible triple; apply Theorem 1.2 with c delta/(delta-eta) in place of c and pass to the limit. I recommend this addition, because the source has a closed interval.

## 8. Numerical checks (evidence only, `code_audit4/check_audit4.py`)

- 200000 random triples of the family of Section 4: cap A_{c delta}/(eps^c rho^{1-c}) >= 1.000; c times this quotient <= 1.09 (bound of the proof: 6); the quotient is at most 4.82 if c delta >= rho (bound: 24).
- Family of addition 1: d times the maximum of the sum of the Poisson kernels <= 6.3 (bound: 30); the lower bound for the capacity of the union of discs exceeds eps in all 1500 samples; -u/(c delta) <= 0.26 outside D(1,4l) (bound: 1).
- Area on a grid, 150 random sums of Green functions: smallest quotient 1.22.
