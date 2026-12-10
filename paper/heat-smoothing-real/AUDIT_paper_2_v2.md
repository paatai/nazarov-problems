# Paper audit 2, version 2: `paper/heat-smoothing-real/` (N213, heat smoothing, real case)

Auditor: paper auditor 2 (version 2), 2026-12-10. Audited files: `main.tex` md5 `100e9fa1f83c3bce3f6f45d28642c83e` (commit `141d1568`),
working-tree `main.pdf` md5 `827d01314f0d827e90792bd17d2241ba` (19 pages), `STATUS.md` (section "Version 2"), `code/`.
No git write command was run. I wrote only this file and `code_audit2_v2/`. I did not open `AUDIT_paper_1_v2.md` or `code_audit1_v2/`.
Owner directive on constants respected: no constant was computed, improved or certified; only existing scripts were rerun (one thread,
time limits), and my own script tests inequalities on small cubes.

## Verdict: **PASS WITH FIXES**

No mathematical error was found. I reconstructed Theorem H, Corollary I and Proposition J from their statements before reading Section 9,
and the paper's proofs agree with mine; the complex case of Theorem H is handled correctly by a different device than mine. An exhaustive
and adversarial test of Theorem H on all cubes of dimension n <= 6 finds no violation. The version 1 statements of what is open are revised
everywhere, Corollary I(c) has the corrected scope everywhere, numbering and cross-references are correct, the Heilman-Ivanisvili note is
described neutrally, and credits and novelty match `AUDIT.md`. The build is clean, and the four reruns reproduce the stored outputs. The
required fixes are three minor wording fixes: two numerical sentences in Section 10 state rounded values as if they were the computed
ones (the same kind of issue as fix F6 of the hostile audit), and the legend still says that the version 2 double-dagger items are not
audited (this fix is conditional on the other audit).

## 1. Independent reconstruction (done before reading Section 9)

### Theorem H (power trick)
- Pointwise inequality, real case: for odd m and real a, b, |a^m - b^m| >= 2^{1-m}|a-b|^m.
  Same signs (0 <= b <= a): a^m - b^m >= (a-b)^m by superadditivity of x^m on [0, oo) (convex, vanishes at 0).
  Opposite signs (a >= 0 >= b): a^m + |b|^m >= 2^{1-m}(a+|b|)^m by convexity (power mean). Equality iff a = b or a = -b (m >= 3).
- With a = g(x), b = g(sigma_i x): |D_i(g^m)| = |a^m - b^m|/2 >= 2^{-m}|a-b|^m = |D_i g|^m.
- deg(g^m) <= mk since w_S w_T = w_{S symmetric-difference T} and |S sym. diff. T| <= |S| + |T|.
- D_i is the orthogonal projection onto span{w_S : i in S}, so sum_i ||D_i h||_2^2 = sum_S |S| |h^(S)|^2 <= min{deg h, n} ||h||_2^2.
- Hence sum_i ||D_i g||_{2m}^{2m} <= sum_i ||D_i (g^m)||_2^2 <= min{mk, n} E|g|^{2m}; then Hoelder over i gives the Delta bound.
- **Complex g.** The odd power g^m does NOT work for complex values: m = 3, a = 1, b = e^{2 pi i/3} gives a^3 - b^3 = 0 but |a-b| = sqrt 3.
  My device was h = g|g|^{m-1} = g^{(m+1)/2} conj(g)^{(m-1)/2} (degree <= mk, |h| = |g|^m), with the vector inequality
  |a|a|^{m-1} - b|b|^{m-1}| >= 2^{1-m}|a-b|^m for complex a, b (in c = Re(a conj b)/(|a||b|) the square of the left side is affine and
  the square of the right side is convex, so it suffices to check c = +-1, which are the two real cases).

### Proposition J (transfer)
- h = g^m is real, symmetric if g is, deg h <= mk <= K_0, and |D_i h| >= |D_i g|^m, so ||D_i g||_{mq}^{mq} <= ||D_i h||_q^q.
- Clarkson with u = h, v = h o sigma_i (equal norms): ||E_i h||_q^r + ||D_i h||_q^r <= ||h||_q^r, r = max{q, q'}.
- sum_i E_i h = n h - Delta h, so cn||h||_q <= ||sum_i E_i h||_q <= sum_i ||E_i h||_q <= n (avg_i ||E_i h||_q^r)^{1/r}.
- avg_i ||D_i h||_q^r <= (1 - c^r)||h||_q^r; power mean with exponent q/r <= 1 gives avg_i ||D_i h||_q^q <= (1-c^r)^{q/r}||h||_q^q.
- Hoelder over i gives ||Delta g||_{mq} <= (1-c^r)^{1/(mr)} n ||g||_{mq}. Transfer: K_0 = floor(eps n), mk <= eps n integer.
- Every p > 3: the open interval (p/3, p) has length > 2, so it contains an odd m; q = p/m in (1, 3).

### Corollary I (reconstructed in the same pass)
(a) min{mk, n} <= m eps n. (b) Reflection g = w_[n] f, ||(n - Delta) f|| = ||Delta g|| <= (n - lambda)||f||, (F5) for the semigroup, Hoelder
with ||f^{p-1}||_{p'} = ||f||_p^{p-1} for the Poincare form. (c) lambda >= (1 - (m(1-theta))^{1/p}) n >= c d, and m(1-theta) < 1 iff theta > 1 - 2/p.
Example theta = 0.9 at p = 6: 1 - 0.3^{1/6} = 0.1818, as in the paper.

### Comparison with Section 9 (read after the reconstruction)
- Lemma 9.1: the paper's proof (c = (a+b)/2, h = (a-b)/2, binomial expansion, odd j only, all terms of the sign of h) is correct and
  shorter than mine; equality iff a = b or a = -b for m >= 3: correct. Remark after it: phi_q inequality for q >= 1 (true: same two cases),
  failure for even m at b = -a, failure for complex values at a = 1, b = e^{2 pi i/m}: correct.
- Theorem H, real case: identical to mine. Complex case: the paper does not use g|g|^{m-1}; it averages over g_xi = Re(e^{-i xi} g) with
  gamma_p of Remark 3.1 (checked: gamma_p = Gamma((p+1)/2)/(sqrt(pi) Gamma(p/2+1)) = avg |cos|^p; D_i real so D_i g_xi = Re(e^{-i xi} D_i g);
  deg g_xi <= k). Valid. No gap.
- Corollary I(a), (b), (c): identical to mine. lambda in [0, n] is correct because of the min{., n}. The remark after the proof (part (a)
  with Corollary D gives the same constant) is correct.
- Proposition J: identical to mine (Clarkson per coordinate, Jensen with q/r <= 1, power mean, Minkowski, sum_i E_i h = nh - Delta h).
  The consequence uses K_0 = eps n, which need not be an integer; this is fine because P^n_k is defined for real k (degree <= k).
- Remark 9.2(ii) (E_i(w_[n] g) = w_[n] D_i g) and (iii) (Phi polynomial with Phi^2 <= C|x|^p forces Phi = c x^{p/2}; even p/2 fails at
  b = -a; D_i(w_[n] g) = w_[n] E_i g): correct. Remark 9.3(i): (1 - (1 - K_0/n)^2) n = 2K_0 - K_0^2/n >= K_0: correct. (ii): correct.
- Conjecture 9.4 paragraph: k = 1 case (l^2 in l^p, Parseval, ||g||_2 <= ||g||_p) correct; second variation recomputed by hand:
  numerator k + pt k Eu + p(p-1)/2 t^2 sum_{i in S} E(E_i u)^2, denominator k(1 + pt Eu + p(p-1)/2 t^2 Eu^2), difference of the t^2
  coefficients = -(1/k) sum_{i in S} ||D_i u||_2^2: matches the display. Proposition 9.5: correct (Bernoulli (1-x)^{1/p} <= 1 - x/p).
- Lemma 9.6 and its informative range: recomputed b_p/(2a_p) = 0.0347 (p=6), 0.1036 (p=3), 0.2276 (p=1.5): matches 0.035, 0.104, 0.23.
  The interpolation exponent vartheta = p/(4-p) and the constant 3^{pk/(2 vartheta)} = e^{a_p k} check.
- Section 9.6: (L2loc) gives Problem 10.1 with (1-c)^p = vartheta/(1-2e^{-lambda}), and (L2) gives it with c = 1 - A_p sqrt(eps): correct.

**Gaps found: none.** The only difference from my reconstruction is the device for complex g, and both devices are valid.

## 2. Test script (`code_audit2_v2/test_thmH_small_cubes.py`, output `test_thmH_small_cubes_output.txt`; 8 s on one core)
- Pointwise inequality, exact integers, m in {1,3,5,7}, |a|,|b| <= 12: 0 violations. Complex z|z|^{m-1}: min ratio 1.000002 (m=3);
  plain z^m for complex values: min ratio 4e-3 (fails, as the paper says).
- Exact enumeration of all nonzero coefficient vectors in {-1,0,1}^N, every (n,k) with n <= 6 and dim P^n_k <= 11 (up to 177,146
  vectors), m in {1,3,5}, exact integer comparison: 0 violations of Theorem H; deg(g^m) <= mk and the Dirichlet identity hold exactly
  for every vector, and so does the pointwise inequality on every edge. Maximum ratio = k in every cell (characters).
- L-BFGS adversarial search with analytic gradient, real and complex g, every n <= 6 and 1 <= k <= n, m in {1,3,5}: largest ratio /
  min(mk, n) = 1.000000 (equality only where min(mk, n) = k, i.e. m = 1 or k = n); largest ratio / k (real, m in {3,5}) = 1.000000,
  consistent with Conjecture 9.4.
- Corollary I(b): minimised ||Delta f||_p/||f||_p and E[(Delta f) f^{p-1}]/E f^p over real T^n_d, all 2 <= n <= 6, all d, m in {1,3,5}:
  min (computed minimum - lambda) = -2.7e-15 (rounding).
- Proposition J in per-function form (c_h = 1 - ||Delta h||_q/(n||h||_q), h = g^m), q in {1.25, 1.5, 2, 3}, m in {1, 3}, 2 <= n <= 6:
  0 violations; Clarkson per coordinate: 0 violations; sum_i E_i h = nh - Delta h holds exactly. My first run had a bug in my own harness
  (an extra factor 2^n/n in the left side), which produced spurious violations; I fixed it and reran, and the stored output is the fixed run.

## 3. Consistency of the whole paper
- **What is open.** The version 1 phrase "open for every p != 2" is gone. The abstract ("open for p > 2; for 1 < p < 2 an unrefereed
  2026 note claims that it fails, with examples at levels d = o(n)"), §1.2 (linear Bernstein-Markov "open for p > 2; for 1 < p < 2 it is
  claimed false in [HI26]"; the paragraph on [HI26]), §1.5 (both paragraphs), the remark after Problem 10.1, the remark after Problem 10.2
  and the end of §9.6 are all revised and agree with each other. The paper has no separate conclusion; §10 plays that role and is
  consistent. The quoted sentence of [IN22] ("The question is open even for X = R") is a quotation and correctly left unchanged.
- **§1.4 against Section 9.** The statements of Theorem H, Corollary I and Proposition J in §1.4 are the ones proved in §9 (same
  hypotheses, constants, real/complex scope; E_i defined identically). The comparison sentences of §1.4 are correct: Theorem E(b) is the
  largest (C1) range at p = 6 without Theorem H (alpha_6 = 1.4646, (n/20)^{0.683} beats sqrt(n/2)); the cells of Proposition G have
  d/n = 0.16 and 0.32 < 2/3. The paragraph after Proposition J (transfer through Corollary D; numerical conjecture giving constant 1/p)
  matches §9.4 and Proposition 9.5.
- **Corollary I(c) scope.** Every quotation uses the corrected scope "each class d >= theta n with theta > 1 - 2/p": abstract, the
  sentence after Theorem E, Corollary I(c), the paragraph after it, the §1.6 list of changes, the proof of (c) and the remark after the
  proof. The phrase "d > (1 - 2/p)n" survives only in the two sentences saying that no uniform constant exists there. The version 2 part
  of `STATUS.md` uses the corrected scope; only the quoted write-up (`constructor_B.md` line 9) has the old one, which is expected.
- **Numbering and cross-references.** All labels resolve (aux file): Theorems A-F and H, Lemma B, Corollaries D and I, Propositions G and J;
  Problem 1.3, Problems 10.1 and 10.2; Lemma 9.1, Remarks 9.2 and 9.3, Conjecture 9.4, Proposition 9.5, Lemma 9.6; §§9.1-9.6, 10, 11.
  Hyperlink anchors are unique. Sections 2-8 are unchanged from version 1. The only hard-coded numbers refer to external sources or, in
  §11, to the write-up's numbering, as stated there.
- **[HI26].** Described neutrally: dated 18 November 2026, not journal-refereed, proofs not checked by us, claims only for 1 < p < 2,
  examples with d/n -> 0, and what it does not concern (p > 2, the classes d >= theta n, Problems 1.3 and 10.1). This matches
  `audit_hostile_B.md` §3 and `AUDIT.md`. I did not see the note myself (see "For the coordinator").
- **Credits and novelty.** These match `AUDIT.md` and `audit_hostile_B.md` §3: Theorem H new on the Hamming cube as far as we can tell;
  the device of Bonami-type arguments and, for continuous product measures at even p, of [Kos26, Lemma 2.3 and Remark 1.3], with no discrete
  statement there; the closest cube statement is the FHKL bound; Corollary I and Proposition J new as far as we can tell and modest;
  Lemma 9.1 classical; Lemma 9.6 known in substance. I checked [Kos26] myself (full text read in /tmp, not saved): it was submitted on
  11 June 2026 by Egor Kosov; the reduction "|g|^{p-2}|g'|^2 = k^{-2}|(g^k)'|^2, since g^k is again a polynomial" is formalized in its
  Lemma 2.3, and Remark 1.3 explains why interpolation between even exponents is blocked. Its settings are Gaussian, the uniform
  measure on [-1,1]^n and Freud-type products, with nothing on {-1,1}^n, so "no discrete statement" is accurate. I also checked that
  (32) in the arXiv version of [EI20] is the FHKL bound with f_p(d) = d for p >= 2, as the paper says.
- **The §1.6 verification paragraph** agrees with `AUDIT.md`: up to 4.3e7 vectors and dimension <= 10 for the hostile audit; the blind
  reconstruction saw exactly the five statements R1-R5 (`blind_statements_B.md`: R1 = Theorem H, R2 = Corollary I(a), R3 = Corollary I(b),
  R4 = Proposition J, R5 = Lemma 9.6); the six listed changes are F1-F6 of `audit_hostile_B.md` §4, and all six are incorporated.

## 4. Markers
- **One-pass items (dagger).** Corollary I(c), the remark after the proof of Corollary I, Remark 9.2(ii) and (iii), Remark 9.3(ii),
  the second variation, Proposition 9.5, the informative range after Lemma 9.6, and the two reductions in §9.6 are hostile-audit
  items (the blind reconstruction did not see them; R3 is exactly I(b), without (c)). Asterisk items: Remark 9.3(i) and the k = 1 case
  of Conjecture 9.4 are in `blind_reconstruction_B.md` (§R4(e) and the numerics paragraph). Both checks match the legend. I checked all
  these items myself (Section 1 above).
- **The writer's two double-dagger items** (exactly two marks were added in version 2: 15 marks against 13 in version 1):
  (i) after Proposition 9.5, for 1 <= p < 2 the conjecture fails at k = 1, g = sum_i x_i: sum_i ||D_i g||_p^p = n > n^{p/2} >= ||g||_p^p
  for n >= 2. **Correct.** For n = 1 it is an equality, so "for n >= 2" is implicit (optional suggestion O4).
  (ii) the end of §9.6, that neither (L2loc) nor (L2) conflicts with [HI26]. **Correct as a logical statement.** Any counterexample to
  the linear Bernstein inequality must have n/k -> infinity, since ||Delta g||_p <= n||g||_p always; there (L2) only gives order
  sqrt(kn) >> k. Problem 10.1 concerns k <= eps n, and tails of level d = o(n) are reflected to degrees n - o(n). The hostile audit's
  different heuristic (many Gaussian dimensions) is not needed.
- **[numerical].** Conjecture 9.4 carries the label, and the legend defines it. The numerical sentences around it ("numerically the
  factor is not needed", "exact enumerations and adversarial searches ... find no counterexample", "the numerics give ... of order
  sqrt(k/n)") are phrased as evidence. The §10 numbers I spot-checked against the stored outputs: 43,046,721 = 3^16 vectors (n = 5,
  k <= 2), n <= 10 with k = 1, n = 3 with k <= 3, p in {6, 10}; search exponents {2.5, 3, 4, 6, 8, 10, 20}, n <= 10; n = 10, p = 4 maxima
  0.876-0.950 (write-up) against 1 (hostile audit); r_Delta/n <= 0.802 (0.8020 at k = 100); 0.057 at k = 8 and (24/200)^{1/6} = 0.70; the jump
  0.830 to 1.403; the < 1% change from n = 200 to 400; 4.3e-2 (4.297e-2) for Lemma 9.6. Two sentences do not match: see R1 and R2.
- **Unmarked sentences the writer flagged in `STATUS.md`** (comparisons inside the paper and the one-line counterexamples after
  Lemma 9.1): all checked and correct. The range comparison is also in the write-up (`constructor_B.md` line 10).

## 5. Code, reruns, build, formalities, bibliography
- All 39 added files: md5 equal to `STATUS.md`; `cmp` equal to their sources in `targets/heat-smoothing-real/code_{B,hostile_B,blind_B}/`.
  Between version 1 and version 2 only these 39 files were added under `code/`, and no version 1 file changed. `code/` has 86 files, the
  largest 37,308 bytes (all < 1 MB).
- Reruns from a fresh copy `/tmp/audit2v2_rerun`, one thread, `nice`, `timeout`: `hb_sym200b.py 400 6 16,32,64` (0.5 s), `hb_check_misc.py SV`
  (0.3 s), `hb_check_misc.py L71` (0.6 s), `r3_r4_r5_checks.py` (4.2 s). All are identical to the stored outputs after removing timing
  brackets. For `r3_r4_r5_checks.txt` the stored file also has a two-line RuntimeWarning header, which the rerun writes to stderr.
- Build in `/tmp/audit2v2_build`, four pdflatex passes: exit 0 each, 0 errors, 0 warnings, 0 overfull/underfull boxes, no undefined or
  multiply defined references, no "??" in the text, 19 pages, PDF Title as in `\title`, PDF Author "Curated by Paata Ivanisvili".
  The rebuilt PDF differs from the stored `main.pdf` only in its timestamps: the `pdftotext -layout` output is identical, and all 19 page
  images (40 dpi) are byte-identical.
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are exact; the acknowledgment sentence "This work
  was done with Grok Bot and Cursor agents." occurs exactly once in `main.tex` and once in the PDF text. There are no other company or
  product names, e-mail addresses, affiliations, URLs, `\address`, `\email` or `\thanks`. The only search hit, "Princeton University
  Press" in [St70], is a publisher.
- Bibliography: 22 items, all cited, no missing keys, in alphabetical order. New items: [FHKL16] has the correct volume and year, and
  OpenAlex gives no. 1, pp. 167-192 (DOI 10.1007/s11856-016-1355-0), which the entry omits (optional suggestion O1). [Kos26]'s title,
  author initial, year and arXiv number match the arXiv page. [Hoe63] is correct (JASA 58 (1963), no. 301, 13-30). [HI26] has no URL
  or collection number, as `STATUS.md` says.

## 6. Required fixes (each Old string occurs exactly once in `main.tex`; checked by a script)

**R1 (minor; numerical wording, §10, symmetric-ratio bullet).** The stored maxima of r_1/sqrt(k/n) at n = 200 are 0.9576 (p = 3,
k <= 64), 1.1416 (p = 1.5) and 1.2515 (p = 1.25) in `sym_bern_n200_otherp.jsonl`, and 1.142 and 1.251 in the hostile audit's
`hb_sym200b_otherp.txt`. The write-up gives "<= 0.96", "<= 1.15" and "<= 1.26", which are upper bounds rounded upward. The paper
calls them "the largest values found", which overstates the computed values.
- Old: `For the ratio $r_1/\sqrt{k/n}$ of (L2)$_p$ the largest values found at $n=200$ are $0.96$`
- New: `For the ratio $r_1/\sqrt{k/n}$ of (L2)$_p$ the values found at $n=200$ are at most $0.96$`

**R2 (minor; numerical wording, same bullet).** At p = 6, n = 200, the stored values of r_1/sqrt(k/n) for k = 2, 4, 8, 12, 16 are 0.614,
0.606, 0.613, 0.630 and 0.652 (in both computations), so "between 0.61 and 0.65" is false at k = 4 and k = 16. The write-up says
"scales like 0.61 to 0.65".
- Old: `$r_1$ is between $0.61\sqrt{k/n}$ and $0.65\sqrt{k/n}$ for $k\le16$`
- New: `$r_1$ is between $0.606\sqrt{k/n}$ and $0.652\sqrt{k/n}$ for $k\le16$`

**R3 (minor; legend; apply only if the other paper audit also confirms the two double-dagger items of version 2).** This audit
checked both items (Section 4). The final version should not say that they are unaudited.
- Old: `and those added in version~2 are not yet audited.`
- New: `and those added in version~2 were checked in the audits of version~2 of this paper.`

## 7. Optional suggestions (each Old string occurs exactly once)

- **O1** ([FHKL16] pages, verified with OpenAlex).
  - Old: `Israel J. Math. \textbf{214} (2016); arXiv:1404.3396.`
  - New: `Israel J. Math. \textbf{214} (2016), no.~1, 167--192; arXiv:1404.3396.`
- **O2** (abstract wording, for consistency with §1.2 and the bibliography entry "not journal-refereed"; according to
  `audit_hostile_B.md` §3 the note's host labels it "refereed" after an automated review, so "not journal-refereed" is the exact phrase).
  Old: `for $1<p<2$ an unrefereed 2026 note claims that it fails` New: `for $1<p<2$ a 2026 note, not journal-refereed, claims that it fails`
- **O3** (Remark 9.2(iii): the dagger sits in the middle, but the "structural obstruction" sentences that follow come from the
  write-up's §6.1, which only the hostile audit checked). Two replacements:
  - Old: `and for even $\frac p2$ the first fails at $b=-a\ne0$ \onepass. For even $m$ the obstruction is structural`
  - New: `and for even $\frac p2$ the first fails at $b=-a\ne0$. For even $m$ the obstruction is structural`
  - Old: `The monotone substitute $\phi_m(g)$ satisfies the inequality of Lemma~\ref{lem:oddpow}, but it is not a polynomial.`
  - New: `The monotone substitute $\phi_m(g)$ satisfies the inequality of Lemma~\ref{lem:oddpow}, but it is not a polynomial \onepass.`
- **O4** (the first double-dagger item, n = 1 is an equality). Old: `For $1\le p<2$ the inequality of the conjecture fails already for $k=1$:`
  New: `For $1\le p<2$ the inequality of the conjecture fails already for $k=1$ and every $n\ge2$:`
- **O5** (§1.6: the hostile audit of the second pass had one moderate finding, on the literature, which the paper incorporated).
  Old: `It found no fatal and no serious error. A blind reconstruction, given only the statements of`
  New: `It found no fatal and no serious error; its one moderate finding concerned the literature. A blind reconstruction, given only the statements of`

## 8. For the coordinator
1. Verdict PASS WITH FIXES. R1 and R2 are wording fixes with no effect on any claim. R3 is conditional on the other audit
   confirming the two double-dagger items. No mathematical issue was found in the new material or in its interaction with version 1.
2. Theorem H is now independently tested (exact enumeration and adversarial searches, real and complex, every n <= 6, m in {1,3,5}),
   on top of the hostile audit's tests. This partly covers the two rerun gaps that `STATUS.md` and §11 report honestly
   (`check_power_trick.py` stopped at the time cap; `hb_check_power.py D` not rerun).
3. Literature checked online by this audit (sources read in /tmp only, nothing saved in the repository): [Kos26] (title, author, date,
   Lemma 2.3, Remark 1.3, no discrete statement), [FHKL16] (volume, issue, pages), and (32) of [EI20]. **Not checked: [HI26].** Its
   title, date and claims rest on `audit_hostile_B.md` §3 alone, and `STATUS.md` item 2 says the same.
4. `STATUS.md`'s version 2 statements (md5s, sizes, build, formalities, marks) are confirmed. Its rerun table is consistent with my four
   reruns.
5. I checked the fixes mechanically. All nine Old strings of §§6-7 occur exactly once in `main.tex`, and none of the New strings
   occurs before replacement. With all of them applied to a copy in /tmp, four pdflatex passes give 0 errors, 0 warnings, 0
   overfull/underfull boxes and 19 pages. The repository's `main.tex` was not touched.

## Confirmation of revision 1 (2026-12-10, 13:45 UTC)

Audited: commit `f0f45bf1`, `main.tex` md5 `63e9bbb954d50941a26fec025cab6035` (equal to the committed blob), working-tree `main.pdf`
md5 `ee63a95953cb00da8dc4580313f977e0`, 19 pages. No git write command was run; only this section was added.

**Verdict: PASS.**

- **(a) My fixes.** R2 and R3 are applied exactly. R1 is resolved in substance. The sentence now reads "the largest values found at
  $n=200$ are $0.96$ ($p=3$, $k\le64$), $1.14$ ($p=1.5$, $k\le100$) and $1.25$ ($p=1.25$, $k\le100$)". These are the nearest roundings of the
  stored maxima 0.9576, 1.1416 and 1.2515 (`sym_bern_n200_otherp.jsonl`) and of the hostile audit's 0.958, 1.142 and 1.251
  (`hb_sym200b_otherp.txt`). That removes the overstatement R1 was about. With the new numbers my "at most" wording would indeed be
  false, so not applying it is right.
- **(b) The other changes.** The abstract's "a 2026 note, not journal-refereed," matches §1.2 and the entry for [HI26] (my O2).
  [FHKL16] "no.~1, 167--192" matches OpenAlex (vol. 214, issue 1, pp. 167-192; my O1). In §11, "of the original write-up" twice is
  correct and needed. Without it, "the checks of the verification passes were rerun" and "the optimizations of §10 were not rerun"
  would conflict with the version 2 paragraph, which says that the second pass's checks were rerun only in part and that some §10
  optimizations of the second write-up (`sym_bern.py` at $n=200$, $p=6$; `conj21_cube.py` at $n=8$; three `hb_adversarial.py` runs) were
  rerun. Restricted to the original write-up, both sentences are the version 1 statements that the version 1 audits verified.
- **(c) Nothing else changed.** Applying exactly the seven replacements listed in `STATUS.md` to the audited source (commit `141d1568`)
  gives the revision 1 `main.tex` byte for byte. Each Old string occurred once, and each New string occurs once. The word diff has
  exactly these changes on five lines (59, 240, 654, 673, 718). Under `paper/heat-smoothing-real/`, only `main.tex`, `STATUS.md` and the
  audit files changed between the two commits, and `code/` is unchanged. The strings "unrefereed", "not yet audited", "0.61\sqrt",
  "$1.15$" and "$1.26$" no longer occur. My optional O3-O5 were not applied, which is fine; they were optional.
- **(d) Build.** Fresh copy in `/tmp/audit2v2_rev1_build`, four pdflatex passes: exit 0 each, 0 errors, 0 warnings, 0 overfull or
  underfull boxes, no undefined or multiply defined references, no "??", 19 pages. PDF Title is unchanged and PDF Author is "Curated by
  Paata Ivanisvili". The acknowledgment occurs once. The `pdftotext -layout` output is identical to that of the working-tree `main.pdf`,
  and all 19 page images (40 dpi) are byte-identical; the PDF md5 differs only through timestamps. The changed sentences render as
  intended.

## Confirmation of revision 2 (2026-12-10, 13:50 UTC)

Audited: commit `c6395bbc`, `main.tex` md5 `e1f575d0748b636e8ea735d2ed6e4da3` (equal to the committed blob), working-tree `main.pdf`
md5 `60baded17c9e2a3b69ec3b34bc83822a`, 19 pages. No git write command was run; only this section was added.

**Verdict: PASS.**

- **The token.** `git diff f0f45bf1 c6395bbc` changes one line of `main.tex`. Replacing `and $0.652\sqrt{k/n}$ for $k\le16$` (once in
  revision 1) by `and $0.653\sqrt{k/n}$ for $k\le16$` reproduces the revision 2 `main.tex` byte for byte, so nothing else changed. Under
  `paper/heat-smoothing-real/`, only `main.tex`, `STATUS.md` and the two audit reports changed.
- **Correctness.** `sym_bern_n200_p6.jsonl` gives r_1/sqrt(k/n) = 0.6143101, 0.6060003, 0.6131797, 0.6295625 and 0.6521179 at k = 2, 4, 8, 12
  and 16, so the interval [0.606, 0.653] contains all five values. The hostile audit's independent values (`hb_sym200b_p6.txt`: 0.614,
  0.606, 0.613, 0.652; at k = 16, r_1 = 0.1844 gives at most 0.6522) are also inside it. My R2 endpoint 0.652 was rounded to the nearest
  value instead of upward; it is below the stored maximum 0.6521179. The other auditor's correction to 0.653 is right.
- **Build.** Fresh copy in `/tmp/audit2v2_rev2_build`, four pdflatex passes: exit 0 each, 0 errors, 0 warnings, 0 overfull or underfull
  boxes, no undefined or multiply defined references, no "??", 19 pages, PDF Author "Curated by Paata Ivanisvili". The `pdftotext
  -layout` output is identical to that of the working-tree `main.pdf`, and all 19 page images (40 dpi) are byte-identical. The sentence
  renders as "between 0.606√(k/n) and 0.653√(k/n) for k ≤ 16".
