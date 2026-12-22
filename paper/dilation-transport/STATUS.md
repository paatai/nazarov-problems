Curated by Paata Ivanisvili

# STATUS: paper/dilation-transport

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 4, 22 December 2026, 07:55 PT. Title (unchanged): "A transport proof of the one-dimensional sharp dilation inequality and an obstruction for transference plans", 37 pp. Problem N105 (Bobkov and Nazarov 2007, Section 1, p. 56); status partial, see `targets/dilation-needle-plan/AUDIT.md`.

| File | md5 |
|---|---|
| `main.tex` | ed7e60a7cc77145d660262e88ac3e284 |
| `main.pdf` | 15fda43a5843dd4fb23294269ef09a3c |
| `AUDIT_v4_1.md` (first auditor of version 4: ACCEPT WITH FIXES, 11 minor) | d16896674d88e455e840863b995a5527 |
| `AUDIT_v4_2.md` (second auditor of version 4: ACCEPT WITH FIXES, 9 minor) | 26e6998ffd0760488a8af7ed60e7edfa |

Three pdflatex runs (TeX Live 2023): no warnings, no undefined references, no overfull or underfull boxes. Abstract: 1888 characters (limit 1920). The answers to all findings are in `REVISIONS.md`, last section. The audited draft of version 4 had `main.tex` md5 612149d660355a602bbb15f22b837a21 (37 pp.). Version 3 (32 pp., `main.tex` md5 2cc9a5ce357e019d58ff7f80274c8571, commit 4f0751b7): `STATUS_v3.md`.

## New statements of version 4 and their checks

Source: `targets/dilation-needle-plan/constructor_A.md` md5 93858585d6806cc064033bfc2f996a45 (checked text 377fdf10edaee5789807c2131ec7dffb and errata), `audit_hostile_A.md` md5 b0bbd44ef2a5d03a5266f18d5b3effd1, `blind_reconstruction_A.md` md5 c136cf442331d080bb7ec9bf4e51cff7.

| Paper | Checks |
|---|---|
| Theorem 1.7 (Monge's map, every dimension), Corollary 1.8, Lemmas 11.1–11.4 | hostile audit and blind reconstruction of the target: VALID; the printed proof: both paper audits, step by step |
| Proposition 11.5 (uniqueness of the potential and of the map) | the same; the proof of (a) is the one of the blind reconstruction |
| Remark 11.6(a) (equality for κ = 1/n) | the target; both paper audits |
| Remark 11.6(b) (for Monge's map, too, the density on whole segments does not suffice; three lines, not in the target) | both paper audits |
| Theorem 1.2 for all Borel sets C (version 3, end of Section 8.2), used in Lemma 11.1 | checked again by both paper auditors |

The results of version 3 are unchanged; their checks are listed in `STATUS_v3.md` and `STATUS_v2.md`.

## Deviations from the audits
No fix was left out. Where the two audits treat the same place, one wording was taken:
- Remark 11.6 (F8 of the first audit, no. 7 of the second): the references to Proposition 11.5 stand where the first audit puts them.
- Means with exponents above 1 (F1; no. 5): defined in Section 1.1 as in the second audit, because the proof of Proposition 8.10 uses them as well; "relatively open" in Section 11.1 is from F1.
- Section 1.1 on Klartag (F9; no. 1), Remark 8.12 (F6; no. 2), Remark 10.4 (F5; no. 3): the two wordings are combined.

One addition to F2: the last lines of the proof of Proposition 11.5(b) also say "nondecreasing outside a null set", as the hypothesis now does.

Not applied (optional in the first audit): deleting Remark 8.12; the new Remark 11.8 on weighted manifolds (`code_audit_v4_1/optional_manifolds.diff`), because it has one check only.

## Notes
- **Not in the paper:** Theorem 4 of the target (a second plan by bisection), because it has one check only. Remark 11.7(b) says in words that some map with this property is not surprising.
- What is open for n ≥ 2 is said in Section 1.6 and in Problem 12.1, in agreement with sheet N105 (partial). The sheet now names version 4, and its sentence on monotone maps has the words "up to null sets" (as F2).
- `paper/dilation-lifting` cites version 1 of this paper. Three of its numbers have changed since then: Theorem 1.2 is now Theorem 1.9, and Propositions 8.1 and 8.2 are now Propositions 10.1 and 10.2. Its other references (Lemmas 2.1, 2.2, 2.4, 3.1–3.3, Propositions 4.4 and 5.1, Section 4) are still right. That paper was not changed.
- Only Proposition 8.9 depends on a computation (`code/h2_vt_recheck.py`).
- No git command that writes was run.
