# Paper audit 2, version 12 — `paper/reflectionless-products/`

Auditor: paper auditor 2 (version 12), 2026-12-11, 12:04–12:20 UTC. I did not open `AUDIT_paper_1_v12.md` or the other auditor's scratch folder.
Scratch files are in `code_audit2_v12/`: `wdiff.py` and `wdiff.txt` (word-level diff v11 → v12 outside Section 19), `diff_nonsec19.txt`, `builddir.txt`.

Audited: commit 21af638f, `main.tex` md5 `f674fc416f46f33d4483db0cb9049c93` (4223 lines), `main.pdf` md5 `335171d8604b97236e42e518081b8b0d` (131 pp.).
Record files: md5 values as in STATUS (ROLES 75d172d3…, constructor_N 65140185…, audit_hostile_N 3e34aa4e…, blind_reconstruction_N b593249c…,
blind_statements_N c97f3e88…, AUDIT.md 6e2b4e98…), all matching.

## Verdict: **PASS**

No required fixes. Four optional suggestions follow; none affects correctness.

## (a) Section 19, read as a referee before the record

**Definitions before use.** Finite upper density, good window and \(W^\Omega\) on \([a,b]\) are defined before Lemma 19.1, using (eq:WOmega) from §2.6.
\(U_\Omega\), \(\mathcal J_\Omega\), \(X_\Omega\), \(X^\pm_\Omega\), \(Z_\Omega\), \(Z_\Omega(p+)\) and \(B_\Omega\) come before Lemma 19.2. \(F_\Omega\), \(Q\), \(J_j\), \(\mathcal J\), \(\mathfrak J\),
\(\mathcal J_{\mathcal P}\), \(K_N\) and \(f_i\) come before Proposition 19.5. The conductances, the ground node \(G\) and the cycle come before Theorem 19.8. The
elliptic-regularity statement is in §19.4, before Lemma 19.11. The standard partition, \(\mathcal P^0_n\), atom cells, unit cells and runs come before Theorem 19.12.
\(V_\beta\) and \(\psi\) are defined at the start of the section, with a note that \(\psi\) is not the periodic kernel. Nothing is used before it is defined.

**Lemma 19.1.** (a) The dyadic-shell bound is correct. Mattila, Theorem 2.12 (finite derivative of \(\nu\) with respect to \(m_1\), \(m_1\)-a.e.) gives
density of good endpoints. (b) Correct: the bounds near \(a,b\) use (a); the mean-value bound for \(|\tau|\ge R\); the derivative bounds for \(j\ge1\); strict
decrease because \(k\) decreases on each half-line; nonzero exterior mass by Theorem F.

**Lemma 19.2.** Correct. The antisymmetric pairing, Fubini and Proposition WI (good windows only) give (19.3). From it: \(g=1\) gives (i); \(g=t\) and
\(g=\int\varphi\) give (ii). The identity \(X_\Omega=\int_{(p,b]}(c-W^\Omega)\) a.e. agrees with \(Z_\Omega\) off atoms. (iii) Fatou with \(p_n\uparrow p\) or
\(p_n\downarrow p\) through a.e. points: the indicator limits \(\{y<p\le x\}\) and \(\{y\le p<x\}\) are right.

**Theorem 19.4 (window minimality).**
- Step 1, convexity along \(T_s\): correct.
- Step 2: the formula \(\phi'(0+)=(x-y)^{1-\beta}-(x-y)^{-\beta}(T(x)-T(y))\) is right; monotone convergence holds with the bounded upper bound \(\phi(1)-\phi(0)\).
- Step 3, jumps: \(T(x)-T(y)=j^-(x)+\mu_T((y,x))+j^+(y)\). The coefficients of \(j^\mp(p)\) are exactly \(X^\mp_\Omega(p)\), and the jump at \(b\) is \(\nu\)-null.
  The identity \(\mu^c_T((x,b))+\sum_{x<p<b}j^-+\sum_{x\le p<b}j^+=T(b-)-T(x)\) is checked, and the bounds hold at every point.
- Step 4 gives \(D^+e(0)\ge0\).
- Step 5, equality: \(e\) is convex, nondecreasing and has \(e(0)=e(1)\), so the midpoint deficits vanish a.e., and strict convexity of \(U_\Omega\) gives \(T=\mathrm{id}\) \(\nu\)-a.e.
  Correct.

**Proposition 19.5.**
- (a) Strict convexity on \(K_N\). The block splitting gains order \(\delta^{1-\beta}\) against a cost \(O(\delta)\). The KKT signs at the walls are right.
- (b) Comparison at \(\max D\) without pinning: correct.
- (c) Convergence:
  - The upper bound via \(Q_n\to Q\) in measure uses the uniform hypothesis \(\sum_{j\le n}(|J^{(n)}_j|-w_j)\to0\) exactly where it is needed: the exceptional set has measure \(\to0\).
  - Helly compactness, then the representation \(S\). \(S\) is nondecreasing, \(S\circ Q=R\) off \(\bigcup\partial J_j\), and Theorem 19.4 gives \(R=Q\) a.e.
  - Weak convergence follows, and each atom particle tends to \(p_j\): \(w_j|x_n-p_j|\le\|R_n-Q\|_1\).
- The blind's counterexample remark after the proof is accurate.

**Theorem 19.8 (grounded harmonic measure).**
- Uniqueness: \(L\) is positive definite and \(\sum_\sigma(L\eta)_\sigma=\sum_\sigma C_{\sigma G}\eta_\sigma\).
- Ratios (i)–(iii): I recomputed the monotonicity of every ratio. The list in cyclic order after \(u'\) is the right order (fix F2). \(\rho_G\) lies strictly between \(\rho_N\) and \(\rho_1\) because \(x\ge b>q_N\) and \(x\le a<q_1\).
- Two-row lemma: correct.
- Base point: the rescaled system at \(\varepsilon=\varepsilon'=0\) has a unique solution with \(\eta^0_{r+1}>0>\eta^0_r\). The test for \(\eta^0_N>0\) is right.
- Continuation: at the first boundary point, both cases (two harmonic nodes; a node next to \(r\) or \(r+1\)) lead to \(\eta_r=\eta_{r+1}\). Correct.

**Theorem 19.9 (merging, ε-atoms at the walls).**
- Regularization: \(U_\varepsilon\) is strictly convex on \([a,b]\) because \(V_\beta(\cdot-a)\) and \(V_\beta(\cdot-b)\) are convex on the relevant half-lines. The slopes \(U_\varepsilon'(a+)=-\infty\) and \(U_\varepsilon'(b-)=+\infty\) are right, and \(U_\varepsilon''=g_{\lambda_\varepsilon}\) by Lemma 19.1(b).
- Constrained minimizers on \(A_t\) are strictly ordered and lie in \((a,b)^N\). The case "block ending with \(r\) at \(a\)" is compressed but sound (see optional O4).
- The Hessian equals \(L\) for \(\lambda_\varepsilon\). The implicit function theorem shows that the velocity solves (19.7), and Theorem 19.8 gives the sign.
- Continuity at \(t=0\) holds by Hausdorff continuity of \(A_t\) and uniqueness; \(A_0\) is the merged problem; \(t^{**}\in(0,b-a)\).
- \(\varepsilon\to0\) by uniform convergence and uniqueness of minimizers. Block merging keeps at least 3 particles at each step.
- Correct.

**Lemma 19.11.**
- (a) Existence; uniqueness via convexity of \(\mathfrak J\) along quantile interpolation (the blind's route). No atoms: the displayed energy change is exact; the middle term is \(\varepsilon\,o(\delta^{1-\beta})\) uniformly in \(\varepsilon\) by the \(2\delta\)-split and the \(\eta\)-split, which is the F1 fix; then \(\delta\) small and any \(\varepsilon\le w/2\). Correct.
- (b) The first variation gives \(P\ge\ell\), with equality on the support. A gap would make \(P\) strictly convex there, which contradicts \(P\ge\ell\). So the support is an interval, and \(Q_{\rm eq}\) is continuous, strictly increasing, with values in \((\alpha,\alpha')\).
- (c) \(k*\mu_{\rm eq}=c-W^\Omega\) on \((\alpha,\alpha')\). I rederived \(\hat k=-2i\Gamma(1-\beta)\cos(\pi\beta/2)\,\mathrm{sign}(\xi)|\xi|^{\beta-1}\). The low-frequency part is smooth, and \((1-\theta)\hat k\in S^{\beta-1}\) is \(x\)-independent and elliptic. The stated regularity result has correct hypotheses (symbol estimates of order \(m\), lower bound \(c_0|\xi|^m\) for \(|\xi|\ge R_0\), \(u\in\mathcal E'\)). It follows from a parametrix with symbol in \(S^{-m}\) and pseudolocality. Correct.
- (d) Proposition 19.5(c) with no atom cells and the uniqueness in (a); monotone functions converging a.e. to a continuous limit converge locally uniformly. Correct.

**Theorem 19.12 (density bound).**
- The standard partition satisfies the uniform hypothesis (\(\le 2nm_n\le1/n\)). \(\mathcal P^0_n\) exists because \(w_j\ge2m_n\).
- Choice of \(\delta,u_1,u_2,\mathcal U\): \(K_{\rm eq}\) is compact in \((\alpha,\alpha')\) and \(C_*<\infty\).
- Step 1: \(\varepsilon(h)\to0\) follows from Lemma 19.11(d) by contradiction along sequences.
- Step 2: every merge happens inside an atom cell, and consecutive unit cells of a run are never the merging pair. So Theorem 19.9 applies at each step, and the gaps sum.
- Step 3:
  - For large \(n\), the cells of unit particles in \((a',b')\) lie in \((u',u'')\subset\mathcal U\); I checked \((u_2+m_\Omega)/2<(u_2+3m_\Omega)/4\).
  - The bounds \(q^{0,n}_{i_k}\ge Q_{\rm eq}(s')-\varepsilon_n\) and \(q^{0,n}_{i_1}\le Q_{\rm eq}(s)+\varepsilon_n\) hold.
  - The mass of a pair's cells is \(s'-s=\mu_{\rm eq}([Q_{\rm eq}(s),Q_{\rm eq}(s')])\). The interiors are disjoint, and the particle intervals are disjoint subsets of \(G\), with runs separated by atom particles.
  - There are at most \((n+1)r'\) pairs, which gives the bound.
- Step 4: the atom-cell measures converge weakly to \(\nu_{\rm at}|_\Omega\) (three-term estimate). Portmanteau for open \(G\) and outer regularity finish the proof.
- Correct.

**Theorem 19.13.** \(Y\) is countable (the injectivity argument with rationals is right), so \(\nu_{\rm na}(Y)=0\). For \(x\notin Y\), the choice of \(a',b'\) and
of a good window satisfies the hypotheses of Theorem 19.12. Lindelöf gives a countable cover. The bounded-density claim is stated only at two-sided
points, as proved. Correct.

**Corollary 19.14.** Splitting \(\nu=\nu_{\rm na}+\nu_{\rm at}\) on \(I\times I\): the bounds \(C^2\iint|t-\tau|^{-\beta}\) and \(2C\nu(I)\cdot2|I|^{1-\beta}/(1-\beta)\) are right;
the diagonal vanishes since \(k(0)=0\). Correct.

**Corollary 19.15 (‡).** Correct from Theorem A ("in particular" clause) and Theorem 19.13, with \(m_{d-1}\otimes\delta_a=\mathcal H^{d-1}|_{\R^{d-1}\times\{a\}}\);
rigid motions preserve \(m_d\).

**Remarks 19.6, 19.10, 19.16 (†).**
- Remark 19.6: the reduction to \(\mathcal J_\Omega\) is right (fix F6, joint integration).
- Remark 19.16(b): the Frostman derivation at a median point is right.
- Remark 19.16(a) matches the blind's R6 route (\(Q^{(K)}\), \(dQ_{\rm eq}([s,s']\setminus\bigcup_{j\le K}J_j)\)) and its R5(iv) proof (symbol \((1-\theta)|\xi|^{2-\beta}\), cutoff \(\chi\), pseudolocality); see `blind_reconstruction_N.md`, lines 136–152.

## (b) Markers, checked against the coordinator's verdict (fourteenth pass)

The verdict lists as two-pass N.1/N.1′, N.3 with R2(c) corrected, N.5, N.6′ (R4, walls allowed), N.8a with the fix, N.12a, N.12, N.12′ and N.12″.
The paper's Lemma 19.1, Lemma 19.2, Theorem 19.4, Proposition 19.5, Theorems 19.8 and 19.9, Lemma 19.11, Theorems 19.12 and 19.13 and Corollary 19.14 are
unmarked, which is consistent.

The verdict lists as single-pass N.2, N.4, N.5′ and N.11:
- N.2 is Remark 19.6 †.
- N.4 is Remark 19.16(b) †.
- N.5′ is Remarks 19.10 and 19.16(b) †.
- N.11 is Remark 19.16(b) †.
- The blind's alternatives are Remark 19.16(a) †.

The ℝ^d consequence, Corollary 19.15, carries ‡, as does its sentence in §1.10. The abstract and §1-intro sentences are unmarked by convention, and §1.13
says that "the corresponding sentences in the introduction were added in writing; neither check saw them". The audit numerics carry `\numerical` in §1.13
and Remark 19.10. No unmarked statement of Section 19 rests on a marked one. Proposition WI is used only in its two-pass case (good windows), as the intro of
Section 19 says.

## (c) Consistency

**The singular question and the mixing question.** I grepped every occurrence of "singular" and every open-question phrase ("whether", "do not know",
"remain(s) open", "is open") in the whole file, and reviewed each.
- Abstract: the singular question is removed; (H1) stays open for a non-periodic second factor, and growth rates stay open.
- §1 intro (line 89) and §1.10 (line 600): answered.
- §1.12 (line 632): the "We do not know whether the non-atomic part … singular part" clause is removed. The twelfth-version sentence does not overclaim ("it does not decide (H1) for non-periodic measures").
- Section 17 (line 3480) and Section 18 intro (line 3490): answered.
- New sentence after Corollary 18.x (`cor:H1locperiodic`): its last statement is now vacuous.
- Section 20:
  - intro (line 3941): answered; "(H1-loc) remains open for non-periodic measures";
  - the (H1-loc) paragraph (line 3967): reduction at two-sided points, one-sided points not covered;
  - ninth-version paragraph (line 3969): answered;
  - discussion of Problem `prob:mixed` (line 4004): ac and sc cannot coexist.
- Line 234 and the Problem `prob:mixed` statement are historical; Theorem J answers it positively.
- Remaining true statements about where the singular continuous part is carried (lines 412, 487, 2469, 2737, 2780) say nothing is open.

**(H1-loc).** It is said to be open only for non-periodic measures, at lines 324, 552, 556, 600, 632, 3480, 3490, 3941 and 3967.

**§1.13 against the record.**
- "Fourteen passes" and "tenth to fourteenth" match.
- Audit:
  - "no invalid claim; valid with fixes" matches AUDIT.md;
  - the list of checks matches `audit_hostile_N.md` (Theorem F at lines 20/45, elliptic regularity at lines 167–168, numerics: wall paths and 86 run-stretch trials);
  - the fixes applied (F1, F2, F6) and those not reproduced (F3–F5) match.
- Blind:
  - the seven statements match R1–R7 of `blind_statements_N.md` (R6 = Theorems 19.12 and 19.13);
  - the isolated file set matches AUDIT.md (paper v11, constructor_J–M = tenth–thirteenth passes, blind_reconstruction_K–M = eleventh–thirteenth);
  - "did not need, and did not open" the J–M files matches the blind's "Files read" line;
  - the black boxes match;
  - the R2(c) correction and \(\nu\ne0\) match.
- Two-pass versus single-pass lists match the verdict.

**Overclaims.** None found. Theorem 19.12 requires \(\nu((a,a'))>0\) and \(\nu((b',b])>0\). The local bound in Theorem 19.13 and Corollary 19.14 is claimed
only at two-sided points, and the paragraph after Corollary 19.14 says so explicitly.

## (d) Hörmander citation

[Ho] = vol. III, Classics in Mathematics reprint, Springer 2007, doi:10.1007/978-3-540-49938-1. The table of contents gives Chapter XVIII
"Pseudo-Differential Operators" (p. 63), with **18.1 "The Basic Calculus" (pp. 65–95)** and 18.2 at p. 96.
- §18.1 contains Definition 18.1.1 (\(S^m\)), Theorem 18.1.9 (ellipticity and parametrix with symbol in \(S^{-m}\)) and Theorem 18.1.16 (kernel singular only on the diagonal).
- The subject index puts "Pseudo-local property" on p. 80, inside §18.1.

So `\cite[\S18.1]{Ho}`, used twice, is correct; no change is needed. I checked this against the fetched TOC and text of the reprint.

## (e) Formalities

- Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the acknowledgment line are byte-identical to v11 (grep plus md5 against `21a17d1f`).
- The acknowledgment sentence "This work was done with Grok Bot and Cursor agents." occurs exactly once, in the unnumbered Acknowledgments subsection.
- URLs: 30, all `https://doi.org/…`; no other URLs.
- No e-mail addresses.
- The company/model-name grep finds only the acknowledgment sentence.
- `pdfinfo`: Author "Curated by Paata Ivanisvili".

## (f) Clean build

Fresh directory `/tmp/refl_v12_audit2_*`, copy of `main.tex` only. Four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, all with exit code 0.

Result:
- 0 errors and 0 warnings (the only "warning" match is the package name `infwarerr`);
- 0 undefined or multiply defined references; "rerun" matches are only `rerunfilecheck` info lines;
- 0 overfull and 0 underfull boxes; no `??` in `pdftotext`;
- 131 pages;
- **md5 `335171d8604b97236e42e518081b8b0d`, byte-identical to the committed `main.pdf` (`cmp`)**.

## Required fixes

None.

## Optional suggestions

Each old string occurs exactly once in `main.tex` (checked).

**O1.** Proof of Theorem 19.12, Step 3. Proposition 19.5(c) states \(L^1\) convergence, not a.e. convergence.
- old: `$R_{q^n}\to Q$ almost everywhere, hence at every continuity point of $Q$`
- new: `$R_{q^n}\to Q$ in $L^1(0,m_\Omega)$, hence, these functions being nondecreasing, at every continuity point of $Q$`

**O2.** Proof of Lemma 19.11(c). The letter \(a\) is used both for the symbol and for the window endpoint (`\mathcal D'(a,b)`) in the same proof.
- old: `and $a=(1-\theta)\hat k$ satisfies the hypotheses of the statement above with $m=\beta-1$. So $(a\hat\mu_{\rm eq})^\vee=`
- new: `and $(1-\theta)\hat k$ satisfies the hypotheses of the statement above, in place of $a$, with $m=\beta-1$. So $((1-\theta)\hat k\hat\mu_{\rm eq})^\vee=`

**O3.** Section 20, discussion of Problem `prob:mixed`. Wording: "examples" suggests known constructions.
- old: `There are no examples whose singular part is not purely atomic:`
- new: `No mixed example can have a singular part that is not purely atomic:`

**O4.** Proof of Theorem 19.9, constrained minimizers. Makes the case "block ending with \(r\) at \(a\)" explicit rather than sequential.
- old: `if $y=a$, we move $r$ and $r+1$ together to the right, which is possible once the block that starts with $r+1$, at $a+t\in(a,b)$, has been split by moving its last point to the right.`
- new: `if $y=a$ and $r+1$ is not the first point of a block, we move $r$ and $r+1$ together to the right; if $r+1$ is the first point of a block, at $a+t\in(a,b)$, that block is split by moving its last point to the right.`

## Checks performed (summary)

1. Read Section 19 line by line, as a referee, before opening the record. Re-derived every inequality, limit interchange and case listed under (a), including \(\hat k\) and the ratio monotonicities of Theorem 19.8.
2. Read the coordinator's fourteenth-pass verdict (AUDIT.md, lines 506–546), `blind_statements_N.md` R1–R7, and the "Files read", black boxes and R5(iv)/R6 routes of `blind_reconstruction_N.md`. Grepped `audit_hostile_N.md` for its verdicts, its checks of Theorem F, elliptic regularity and numerics, and the wall-detachment observation (§2.10) behind "only detachments from the walls occur" in Remark 19.10. Checked the record md5 values.
3. Word-level diff v11 (21a17d1f) → v12 (21af638f) outside Section 19 (`code_audit2_v12/wdiff.txt`). All changes match STATUS "Changes by place".
4. Full-file greps: "singular"; open-question phrases; (H1-loc); markers.
5. Hörmander TOC and §18.1 contents (web lookup of the reprint).
6. Formalities greps and comparison with v11.
7. Four-pass reproducible build and comparison with the committed PDF.

## Confirmation of revision 1

2026-12-11, 12:18–12:25 UTC. Revision 1: commit a153e5a7, `main.tex` md5 `6af926be8e866a36f2b8d4c1e621c530`, `main.pdf` md5
`240030e8df284e0deaceb240e4e8cac5`, 131 pp. I did not open the other auditor's report.

**Verdict: PASS.**

**The change.** `git diff 21af638f a153e5a7 -- main.tex` changes one line (`2 +-`). The word diff shows only one replacement, in the paragraph after
Corollary 19.14: "Theorem~\ref{thm:noSC} gives no bound for the density, and we have no such reduction." becomes "Corollary~\ref{cor:H1atoms} does not
apply as stated." Nothing else in `main.tex` changed.

**The new sentence is correct.** Corollary 19.14 assumes \(\nu((x-\varepsilon,x))>0\) and \(\nu((x,x+\varepsilon))>0\) for every \(\varepsilon>0\). At a point of \(A'\) that
\(\nu\) charges on one side only, this hypothesis fails, so the corollary does not apply as stated.

**The old clause was indeed too strong.** Theorem 19.12 needs only \(\nu((a,a'))>0\) and \(\nu((b',b])>0\). Take any \(x\) with \(\nu((-\infty,x))>0\) and
\(\nu((x,\infty))>0\). Choose \(a'<x<b'\) with \(\nu((-\infty,a'))>0\) and \(\nu((b',\infty))>0\), and then, by Lemma 19.1(a), a good window \((a,b]\) with
\(\nu((a,a'))>0\) and \(\nu((b',b])>0\). Theorem 19.12 then gives \(\nu_{\rm na}\le C\,m_1\) near \(x\), and the proof of Corollary 19.14 gives the reduction there.
So a one-sided point of \(A'\) with mass of \(\nu\) somewhere on its empty side is covered after all. Only at points with \(\nu((-\infty,x))=0\) or
\(\nu((x,\infty))=0\), such as \(x=0\) for the half-line measures of Theorem L, does the paper give no bound. The old wording "we have no such reduction"
was therefore false in general.

My first report did not flag this. Its sentence "the paragraph after Corollary 19.14 says so explicitly", in (c), referred to the old wording and is
superseded. The mathematical checks of (a) are unaffected.

**Consistency.** I grepped the full file for "one side", "one-sided", "both sides", "two-sided", "every left and every right", "no bound", "not covered"
and "locally bounded". Every other statement claims the density bound or the reduction only at two-sided points: §1.10 (line 600), §1.12 (line 632),
§17 (line 3480), the intro of Section 19 (line 3659), Theorem 19.13, Corollary 19.14 and Corollary 19.15 (line 3920). These are true, though weaker than
what Theorem 19.12 gives. The Section 20 sentence (line 3967), "a point of \(A'\) that \(\nu\) charges on one side only is not covered by this reduction",
refers to Corollary 19.14 as stated and agrees with the new sentence. No sentence now claims that no bound or no reduction exists at one-sided points.
`lem:onesided` (§14) concerns points outside \(A'\) and is unaffected. Nothing is inconsistent with the revision.

**Optional (not required).** The proofs give the local bound of Theorem 19.13 and the reduction of Corollary 19.14 at every \(x\) with \(\nu((-\infty,x))>0\)
and \(\nu((x,\infty))>0\), by the argument above. Stating this, possibly also at line 3967, would be an addition in writing (‡).

**Clean build.** Fresh directory `/tmp/refl_v12r1_audit2_121923`, with `main.tex` taken from `git show a153e5a7:…` (md5 `6af926be…`). Four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, each with exit code 0.

Result:
- 0 errors and 0 warnings (the only "warning" match is `infwarerr`);
- 0 undefined or multiply defined references; no rerun request (only `rerunfilecheck` info lines);
- 0 overfull and 0 underfull boxes; no `??` in `pdftotext`;
- 131 pages; `pdfinfo` Author "Curated by Paata Ivanisvili";
- **md5 `240030e8df284e0deaceb240e4e8cac5`, byte-identical (`cmp`) to the committed `main.pdf` and to `git show a153e5a7:…/main.pdf`**;
- the PDF text contains "Corollary 19.14 does not apply as stated." and no longer contains "gives no bound for the density".
