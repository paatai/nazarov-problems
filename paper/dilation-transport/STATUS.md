Curated by Paata Ivanisvili

# STATUS: paper/dilation-transport

**Status: DRAFT of version 4, waits for two short paper audits.** Version 3 is final (03:40 PT, 32 pp., `main.tex` md5 2cc9a5ce357e019d58ff7f80274c8571, commit 4f0751b7); its record is `STATUS_v3.md`. If the audits reject version 4, restore version 3.

Version 4, 22 December 2026, 07:30 PT. Title unchanged: "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans", 37 pp. Problem N105 (Bobkov and Nazarov 2007, Section 1, p. 56; status partial, see `targets/dilation-needle-plan/AUDIT.md`).

| File | md5 |
|---|---|
| `main.tex` | 612149d660355a602bbb15f22b837a21 |
| `main.pdf` | e212f1fa23f55c998f72208d89130578 |

Three pdflatex runs (TeX Live 2023): no warnings, no undefined references, no overfull or underfull boxes. Abstract: 1888 characters (limit 1920). The list of all changes is in `REVISIONS.md`, last section.

## What is new, and its checks

Source: `targets/dilation-needle-plan/constructor_A.md` md5 93858585d6806cc064033bfc2f996a45 (checked text 377fdf10edaee5789807c2131ec7dffb and errata), `audit_hostile_A.md` md5 b0bbd44ef2a5d03a5266f18d5b3effd1, `blind_reconstruction_A.md` md5 c136cf442331d080bb7ec9bf4e51cff7.

| Paper | Target | Checks so far |
|---|---|---|
| Theorem 1.7 (Monge's map, every dimension), Corollary 1.8 | Theorem 1, Corollary 2 | hostile audit VALID, blind reconstruction VALID |
| Proposition 11.5 (uniqueness) | Proposition 3 | the same |
| Proof of Proposition 11.5(a): the function u_1 - u_2 has the same distribution under both marginals | Section 7 of the blind reconstruction (shorter than the truncation in the report) | read by the recorder of the target and by the writer |
| Lemma 11.2 and Theorem 1.7 for a support of dimension one: the same proof as for n >= 2, with trivial needles | blind reconstruction (the report has a separate argument for n = 1) | the same |
| Remark 11.6(b): the density on whole segments does not suffice for Monge's map | **not in the target** (three lines, from Corollary 7.2) | the writer only |

**Not in the paper:** Theorem 4 of the target (a second plan by bisection), because it has one check only. Remark 11.7(b) says in words that some map with this property is not surprising.

## For the two auditors
To read: abstract; Sections 1.1 (the sentences on Klartag and Tsuji), 1.3 (last sentences), 1.5 ("What this does not say"), 1.6, 1.8 (one clause), 1.9; Remark 8.12; Remark 10.4; Section 11; Problem 12.1; the new entries of the bibliography. A comparison with version 3 shows that nothing else has changed: `git diff 4f0751b7 -- paper/dilation-transport/main.tex`.

What to attack first:
1. Lemma 11.2: the use of the memoir for Lebesgue measure on an open convex set (incomplete, possibly of infinite mass) and for an arbitrary 1-Lipschitz function; part (b) (end points are a null set).
2. Lemma 11.4(a): the points that lie on no ray.
3. Lemma 11.4(b): Hölder's inequality for negative exponents.
4. Lemma 11.1: Theorem 1.2 for Borel source sets, almost everywhere.
5. The wording on the question of the source (abstract, Section 1.6, Remark 11.7): positive answer in the literal sense, and in the same sentence that for n >= 2 the proof is a localization argument.

## Notes
- The sheet N105 still says that the paper (version 3) does not contain Theorem 1.7. To be changed when version 4 is final: version 4, 37 pp., contains all results of the sheet.
- `paper/dilation-lifting` cites Propositions 8.1 and 8.2 of version 1 of this paper; since version 3 they are Propositions 10.1 and 10.2. The new Section 11 is placed after Section 10, so these numbers stay.
- No git command that writes was run.
