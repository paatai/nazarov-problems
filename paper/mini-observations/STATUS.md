**Text changes after Version 2.2 (16:21 and 16:31 PT, 22 December 2026).** Section 1: credit for the first of the four questions (a bump on only one weight): an example of Muckenhoupt, published in 1999 by Cruz-Uribe and Pérez, Section 4, answers it by duality; one sentence and one reference added. Introduction, item (1): one sentence says that this answer is not new. No theorem, proof or number of a statement changed; the new sentence was not read by the paper auditors. `main.tex` md5 3a8a8015652a73e6ea42fa09245282c6, `main.pdf` md5 7ba3505e3a6f86a50b2ebf5e04696f71; the md5 values elsewhere in this file belong to earlier versions.

## Version 2.2 (01:31 PT, 22 December 2026): the one-sided (separated) bump conjecture is proved; the paper stays FINAL

The paragraph on the separated bump conjecture in Section 1, "Scope and novelty", called the conjecture open in the refereed literature and Zhou's proof unchecked. It has now the wording and the references of the sheets N020 and N021 (Y. Zhou; M. Pavlov; the independent proof on the sheet N020); entry [Zho] updated, entries [N020] and [Pav] added. Proposition 1.1 concerns a different question and is not affected. The bibliography runs over to a tenth page.
No theorem, proof or number of a statement changed. The author line and the acknowledgment are unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.2".
10 pages. `main.tex` md5 `05acc92e18ced697129cf410f2b85cc8`, `main.pdf` md5 `6b117fcea10ce1cc7b5d9d2045cdd038`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `21ab4cc26732d44e9188c428023762fd`, `main.pdf` md5 `c3bc723abec9f0606d902069fc2898a8`; its record follows.

# Status — paper/mini-observations

- Results: O1, O2′, O4, O5 of targets/mini-observations (verified: hostile audit + blind reconstruction; AUDIT.md).
- Paper: main.tex / main.pdf (9 pp.), "Four remarks on questions of F. Nazarov and coauthors", author line "Curated by Paata Ivanisvili".
- Paper audit 1: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 03:58 PT).
- Paper audit 2: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 03:58 PT).
- Revisions: REVISIONS.md.
- Status: **FINAL** (passed two independent paper audits).

## Version 2 (correction)

- **Version 2 (correction): FINAL** (2026-12-08 17:03 PT; both correction audits PASS with no fixes — `AUDIT_correction_1.md`, `AUDIT_correction_2.md`; `main.tex` md5 3adcb650ed788a190f6e259375d08c02, `main.pdf` md5 35860e046b54bec72d92c0c2ec8f5334, 9 pp., commit 2c47f48b; the statements that called the natural almost-periodicity question and the |E|^{c+ε} / sharp-order question open now cite the companion papers [AP] and [SLP]). (History: version 2 (correction) was awaiting confirmation by two paper auditors.)
- The version-1 record above is unchanged. Version 1 (FINAL) is `main.tex` md5 9f389c49e9f1e7456866e81d88faeb97,
  `main.pdf` md5 e1d04a116ac4aa89b543f8a9be8e4362, 9 pp.
- Reason, §4: version 1 called two versions of Nazarov's problem 3 open (abstract item (4), §4 "Scope and novelty"):
  - the natural version (k ∈ ℤ, uniformly bounded f_k);
  - the uniformly bounded Weyl and Besicovitch versions with k ≥ 0.

  The project's companion paper `paper/almost-periodic-centre/` (FINAL) settles both. It is cited as [AP]: Curated
  by Paata Ivanisvili, *Almost periodicity at the centre from almost periodicity on the circle*, preprint, 2026,
  16 pp. Its Theorem A proves the natural version. Its Corollary C proves the uniformly bounded Weyl and Besicovitch
  versions for k ∈ ℤ and k ≥ 0, without analyticity.
- Reason, §2 (N146, Borichev–Nazarov–Sodin): version 1 said, in §2 "Scope and novelty", that as far as we know the
  expected bound |E|^{c+ε} has not been proved, and that a logarithmically corrected bound was not investigated. The
  project's paper `paper/sublevel-logarithmic-potentials/` (FINAL) settles both. It is cited as [SLP]: Curated by
  Paata Ivanisvili, *Sublevel sets of logarithmic potentials on an interval: the sharp order*, preprint, 2026,
  12 pp.
  - Theorem 1.1 determines the sharp order |E|^c(log(1/|E|))^{−2(1−c)}: a lower bound for δ ≥ δ_0, attained for
    every fixed δ.
  - Corollary 1.2 proves |E|^{c+ε} for |E| small depending on c, ε and δ_0.
  - Corollary 1.3 shows that the logarithmically corrected bound fails.
  - Theorem 1.4(a) shows that for ε < 1 − c the dependence on δ_0 cannot be removed.
- Changes (exact old and new text in `REVISIONS.md`, section "Version 2 (correction)"):
  1. Abstract, item (4): the natural version (k ∈ ℤ, uniformly bounded f_k) has a positive answer, proved in the
     companion paper [AP].
  2. §4 "Scope and novelty": the natural version is answered positively in [AP, Theorem A], and the uniformly
     bounded Weyl and Besicovitch versions, for k ∈ ℤ and k ≥ 0, in [AP, Corollary C], without analyticity. The
     first comment now says "for Bohr's notion, analyticity must enter any proof", because δ_{k0} is Weyl and
     Besicovitch almost periodic.
  3. §4 "Scope and novelty", end of the averaging remark: "the question is whether analyticity prevents this"
     becomes "by [AP, Theorem A] analyticity prevents this".
  4. Bibliography: new entry [AP].
  5. Abstract, item (2): the expected bound |E|^{c+ε} is still "not affected" by our examples, and the companion
     paper [SLP] proves it and determines the sharp order |E|^c(log(1/|E|))^{−2(1−c)}.
  6. §2 "Scope and novelty":
     - "As far as we know, the bound |E|^{c+ε} has not been proved, and we have not investigated whether a
       logarithmically corrected bound … holds" is replaced by the results of [SLP]: the sharp order and the lower
       bound for δ ≥ δ_0 (Theorem 1.1); the bound |E|^{c+ε} for |E| small depending on c, ε and δ_0
       (Corollary 1.2); the δ_0-dependence for ε < 1 − c (Theorem 1.4(a)); and the failure of the logarithmically
       corrected bound (Corollary 1.3).
     - The expected bound is now described "for small |E|" instead of "for |E| small depending on c and ε", since
       by [SLP, Theorem 1.4(a)] that uniform form fails for ε < 1 − c.
     - "We are not aware of later work on this problem" becomes "Apart from [SLP], we are not aware of later work
       on this problem".
  7. Bibliography: new entry [SLP], in the same form as [AP].
- No statement, proof or numbering changed. What §2 proves (Proposition 2.1, Theorem 2.2, Corollary 2.3, Remarks
  2.4 and 2.5) is unchanged.
- No other sentence of the paper calls these versions, the bound |E|^{c+ε} or the sharp order open or unproved. The
  introduction, the rest of §2, the §4 introduction and the rest of §4 were checked, and there is no conclusion
  section.
- Version 2 files (final state, with items 1–7): `main.tex` md5 3adcb650ed788a190f6e259375d08c02, `main.pdf` md5
  35860e046b54bec72d92c0c2ec8f5334, **9 pages**.
- Superseded intermediate state (items 1–4 only, never audited): `main.tex` md5 c37a523a2e31f240e3ce07f2eecfe983,
  `main.pdf` md5 1bef0e42525c3111f4fc625f3788d303.
- Build: four pdflatex passes in a scratch directory, with a clean log: no warnings, no over- or underfull boxes,
  and no undefined references or citations. [AP] and [SLP] resolve at all their citations. PDF metadata: Author
  "Curated by Paata Ivanisvili", Title unchanged, Creator and Producer empty.

## Version 2.1 (status of the range 1 < p < n/(n−2) in §3)

- 2026-12-21 21:50 PT: **Version 2.1 (one sentence only).** §3 "Scope and novelty" said that the full range 1 < p < n/(n−2) of Lerner's
  inequality for the centered maximal function is, as far as we know, open. The inequality has been proved there since, for every centrally
  symmetric convex body, with a constant independent of the body (sheet N023; `targets/centered-lerner-inequality/AUDIT.md`: hostile audit
  and blind reconstruction VALID). The sentence now says so and cites the sheet as [N023] (one new bibliography entry). No theorem, proof or
  number changed; the endpoint result, Proposition 3.1, is unchanged. Exact old and new text: `REVISIONS.md`, section "Version 2.1".
  `main.tex` md5 19b5867b52c91009a069ed8b1fcae276, `main.pdf` 9 pages, md5 fa734ae1f14c1aee89209243c0fee2e0; clean log. The paper stays FINAL.

**Acknowledgments (22 December 2026, 00:26 PT).** The earlier acknowledgment sentence is replaced by the standard one, "The proofs in this paper were generated using Grok Bot using Grok Build." Nothing else changed. `main.tex` md5 21ab4cc26732d44e9188c428023762fd, `main.pdf` 9 pages, md5 c3bc723abec9f0606d902069fc2898a8; four runs, clean log. The paper stays FINAL.
