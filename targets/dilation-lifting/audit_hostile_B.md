# Hostile audit B (with literature check) — target dilation-lifting (N104 / P051-Q1), constructor_B

STATUS: IN PROGRESS (started 2026-12-07 18:03 UTC; this save 18:40 UTC). Auditor role: hostile auditor + literature check
(`targets/ROLES.md`). Version audited: `constructor_B.md` (marked COMPLETE 18:05 UTC), `code_B/` as of 18:01 UTC.
Own code: `code_auditB/` (single-threaded; mpmath, Python fractions). Raw outputs: `/tmp/auditB_*_out.txt`.

## 0. Verdicts (draft; final table in §6)

| Item | Verdict |
|---|---|
| §1 Facts 1.1, 1.2; reduction (K_κ) ⇐ (BG_κ); half-lines suffice (κ < 0) | VALID |
| §2 Def. 2.1/(2.1), Prop. 2.2, Cor. 2.3 | VALID |
| §2 Prop. 2.4 (via FG 2004 Thm 2) | VALID WITH FIXES (read (D1) on K̄; FG hypotheses verified verbatim) |
| §3 Prop. 3.1, Prop. 3.2 and both bullets | VALID |
| §3 Theorem 3.3 (no certificate at the κ-model, 0 < κ < 1; attainment) | VALID WITH FIXES (citation for compactness) |
| Remarks 3.4(a), (b), (c) | VALID ((b): first part only; attainment not covered) |
| Remark 3.4(d) | VALID at the model; "always reached" needs LP value = set value (unproved, untagged) |
| Remark 3.4(e) | **INVALID** (the "premises" bound with B′ a set is the exact value, not 1 − Φ⁺) |
| §4 Lemma 4.1 | VALID |
| §5 Lemma 5.1, Remarks 5.2(a)–(f) | VALID ((d) under its stated regularity) |
| Prop. 5.3, Cor. 5.4 (+ CE2 margin) | VALID; margin recomputed exactly: +1.0998758e−4 |
| Prop. 5.5 | VALID as stated; title and §0 overclaim ("every b"): FIX |
| Lemma 5.6, Cor. 5.7 | VALID |
| Remark 5.8 | VALID WITH FIXES (Fatou argument; "right extensions") |
| §§6–7 labelling | VALID WITH FIXES ("certified" is a misnomer; one misquoted value) |
