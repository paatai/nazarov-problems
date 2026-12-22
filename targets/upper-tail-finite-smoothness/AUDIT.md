Curated by Paata Ivanisvili

# AUDIT — target `upper-tail-finite-smoothness` (N095; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 df87282ecaf0c9a6d70573834657c1b5 at 16:27 PT).

The upper tail of the number of nodal components at the natural speed R^m, in every dimension, for stationary fields of finite smoothness.

**Launched 16:17 PT:** hostile audit A (bc-b4d27d32) and blind reconstruction A at level 1 (bc-4144c132; claims in `blind_statements_A.md`), due 17:25–17:30 PT. Nothing is recorded before both have passed.

## Verdict (21 December 2026, 17:10 PT): VERIFIED
- Hostile audit A (`audit_hostile_A.md`, md5 60756282245d1a743b4548c3090a7840): Theorems 1–3 and Corollary 4 VALID, every line re-derived; the key estimate (Proposition 6.1) proved a second time; fixes F1–F5 concern one missing credit (Cuzick 1975, 1978, correction 1987) and the sheet text.
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 181c4053bb9223f1ac392e53f5e4f602): P1–P4 VALID with own complete proofs (one constant per ball, a quantitative Sard theorem for polynomials, no Kac–Rice formula), for the same range s > 3m/2.
- `constructor_A.md` (md5 df87282ecaf0c9a6d70573834657c1b5) is unchanged; its literature section is to be read with F1.
- Checked once only, therefore not on the sheet: R6 of the audit (the range m/2+2 < s ≤ 3m/2) and R3 (m = 1).
Recorded on the sheet N095 as item (29) and in `problems.yaml` (partial, as before) at 17:10 PT.

## Extension R6 (all s > m/2 + 2): coordinator's verdict (2026-12-21 17:50 PT): VERIFIED

Statement: Theorems 1–3 and Corollary 4 of `constructor_A.md` hold for every s > m/2 + 2, that is, for all fields of the class with C² paths (before: s > 3m/2). New only for m ≥ 3.

- Source: Section 9 of hostile audit A. Complete corrected proof: `supplement_R6.md` (md5 26c31db3a77cf17a2b036827a2a99268).
- Hostile audit R6 (`audit_hostile_R6.md`, md5 9aa9de793c6ba8f3526f8f51e489246f): VALID WITH FIXES, all of them wording; all are in the supplement.
- Blind reconstruction R6, level 1 (`blind_reconstruction_R6.md`, md5 ee648fd4a533dbe641ef769d3623c36c at the time of the verdict): R6-1 and R6-2 VALID with an own complete proof by a different method (expected number of tuples of critical points of a given shape, independent blocks of scales); R6-3: the only essential use of s > 3m/2 is in Section 8, which is replaced.
- Recorded on the sheet N095, item (29).
