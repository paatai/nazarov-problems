# STATUS — paper/energy-chain

`main.tex` / `main.pdf` (23 pages, author line "Curated by Paata Ivanisvili"): "On Nazarov's $L^\infty$ problem for a forced energy-preserving chain". The paper quotes Nazarov's problem 7 verbatim (Wayback capture of 2008-08-28) and states in the abstract and the introduction that the uniform bound remains open; it presents partial results only. Main theorems: A (existence, uniqueness among locally bounded solutions, positivity, $\sup_j u_j\le\rho(1+\rho t)$, and $1/(1-t)$ for $t<1$), B ($\sup_j u_j(t)\le\min\{1+t,\frac34+\sqrt{\frac9{16}+c_*t}\}$ with $c_*=1.1218706\ldots<1.122$ certified by exact root isolation, interval arithmetic and a Sturm certificate), C (weighted relative-entropy identity with the exact partial-sum identity), D ($u_k\le1+1.2\sqrt{k+5}$ for all time and every forcing, so $u_k\le100$ for $k\le6801$), E (constant forcing, with the cone wording $j\le vt$, $v<c/\ln2$), F ($2^{-k}$-weighted contraction, credited to Barbato–Flandoli–Morandin, with the forcing term and general weights added).

Section 6, "Further structural facts", is now an ordinary section; the removal toggle and its scaffolding are gone. It contains the wake lemma, the unweighted contraction under a no-drop condition, the second Lyapunov functional, dam regress and records (constant $U^2/16$), the absence of an orthant order, and the reformulation ML-T. The steps that the blind reconstruction found missing are now written out:
- C2′ extends the rescaled forcing by 0 past $\tau=QT$ before applying Theorem D, and states the consequence for integers $k$.
- C4(c) writes out the boundary term at $k=K$ of the truncated weight, absorbed because $\sigma_{K+1}\ge\sigma_{K-1}/2$.
- C4(d) proves that $u_k'$ is $C^1$ and justifies termwise differentiation; the time-shift argument is kept as a credited remark.
- C6 uses explicit data in $\{0,1\}$ for both sign cases, assumes no regularity of the $\varphi_j$, and cites the Kamke sign condition.

The verdicts of `targets/energy-chain/literature.md` are incorporated. A new Section 1.4, "Relation to the literature", replaces the old novelty sentence:
- **Partially known:** positivity is standard (BFM C. R. 2010, Lemma 2.2; Kiselev–Zlatoš, Proposition 2.2), and the global theory was known for unforced finite-energy data (BFM, Corollary 2.4).
- **Credited to earlier work:**
  - Theorem F(b) is due to BFM (the proof of their Theorem 2.1); the C. R. numbering was checked against the published note.
  - In Theorem C, ratio ½ is the BFM identity and ratio 1 is the $\lambda=1$ form of Cheskidov–Friedlander–Pavlović 2010.
  - E(a) follows from BFM, and E(d) is the $\lambda=1$ form of the Cheskidov–Friedlander–Pavlović estimate.
  - Proposition 6.6 is an instance of the Kamke sign condition (Smith 1995).
- **New as far as we can tell:** B, D and Proposition 6.1, E(b)(c), the variants in Propositions 6.2–6.3, Lemma 6.4 and Proposition 6.5, Proposition 6.7, and the fronts at $\lambda=1$. The fronts are compared with Dombre–Gilson 1998, Mailybaev 2012 and Sprenger et al. 2024. The invariant-region bounds of Barbato–Morandin–Romito 2011 ($\lambda=2^\beta$, $\beta\in(2,\frac52]$) and Barbato–Morandin 2013 ($\beta\ge1$) are contrasted in the introduction.
- **Bibliography:** Nazarov's note is cited under its web-page title. There are 24 references, all checked against publisher records, DOI metadata, arXiv or the web-archive index.

Section 8.3 now says, as a heuristic only, that the numerics support stability of the travelling front, with relaxation behind it. Round-4 material (`constructor_D.md`, unaudited) is not included, and the unaudited $U^2/8$ improvement is not used.

Build: three pdflatex runs with no warnings, no undefined references and no overfull boxes; `latexmk -c` has been run. Scripts and outputs are in `code/` (see `code/commands.txt`).
- Paper audit 1: PASS WITH MINOR REVISIONS (2026-12-06 06:28 PT; R1 l. 178/180: [CFP2] fixes λ = 2^{5/2}, not 'λ > 1'; R2 l. 36: ML-Ψ is a
  uniform-in-time bound for a window functional, not 'time-averaged'; 9 optional). Paper audit 2: PASS WITH MINOR REVISIONS (R1 as audit 1's R1;
  R2 l. 806: the 'faster cones' claim for ratios θ < 1/2 is false; M1 as audit 1's R2; M2 l. 147 wording; 5 optional).
- **Revisions applied, awaiting confirmation by both auditors.** All required and recommended items and the cheap optional items are applied; each item, with the exact change and its line number, is in `REVISIONS.md`. The changes are:
  - l. 178/180: [CFP2] at λ = 2^{5/2} (the three-dimensional scaling).
  - Abstract: ML-Ψ is "a uniform-in-time bound for a window functional".
  - Remark 8.3 rewritten: ratios θ < 1/2 give cone speed at most 2c(1−θ)/ln(1/θ) < c/ln 2, still below 2c.
  - l. 147: "on the whole region j ≤ ct/ln 2".
  - Smaller corrections: the ranges credited to Barbato–Morandin and Barbato–Morandin–Romito, H₊ in BFM Corollary 2.4, "for c ≤ 1" where Theorem F is applied with g ≡ c², the root-isolation wording, B = 0.732495…, "appears to be very generous", 6801, script availability, the parameter range of Nazarov's note, and u₅₉(60).
  - Not applied: the sharper D(b), which the proof already records, and the [Ob] issue number, kept because it agrees with Waleffe's reference list.
  - Code: `constants_check.py` (the Remark 8.3 rate check) and `identities_sympy.py` (C6 now checks the paper's {0,1} data); outputs regenerated.
  - Files: `main.tex` md5 `b7029bb41170705fb21bcfc3c0e6a904`; `main.pdf` md5 `230c75d14a48fc22acbbae279a6a9f9b`, 23 pages.
- Paper audit 1 re-review: **PASS** (2026-12-06 07:05 PT). Paper audit 2 re-review: **PASS** (2026-12-06 07:06 PT).
- Status: **FINAL** (passed two independent paper audits).
