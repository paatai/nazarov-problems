Curated by Paata Ivanisvili

# AUDIT — target `bellman-equation-solvability` (N012; seventeenth pass; 21 December 2026, PT)

## Constructor A
`constructor_A.md` (md5 f63d01f05211c063f54fc7f3c01c2dcf at 16:27 PT). `code_A/` is evidence, unless the report says otherwise.

When the interpreted Bellman equation of Nazarov, Treil and Volberg is necessary and sufficient for the estimate that it encodes.

**Launched 16:25 PT:** hostile audit A (bc-2a78473f) and blind reconstruction A at level 1 (bc-f976493b; claims in `blind_statements_A.md`), due 17:40 PT. Nothing is recorded before both have passed.

## Verdict (21 December 2026, 17:11 PT): VERIFIED
- Hostile audit A (`audit_hostile_A.md`, md5 edfd989292930c0de45e6b6063cfdc26): Theorems A–D VALID or VALID WITH FIXES; no fatal error. Fixes F1 (a test function that is only C^1), F2 (wording of (P3)), F3 (the answer: a solution need not give the estimate, and B need not be a solution), F4–F7 (closed domain in C(d), Burkholder, misprint in (3.11), credits) are in the sheet text.
- Blind reconstruction A (level 1; `blind_reconstruction_A.md`, md5 1ca372b1f5fbda24aef1ef7f12bcbea6): all claims VALID with own complete proofs; no statement needs a correction.
- `constructor_A.md` (md5 f63d01f05211c063f54fc7f3c01c2dcf) is unchanged and is to be read with the fixes of Section 8 of the audit.
- At 17:11 PT Proposition N of the audit (solvability of the equation whenever the estimate holds and all internal moves are admissible) had been checked once only and was not on the sheet; see the second verdict.
Recorded on the sheet N012 and in `problems.yaml` (solved, for the interpretation proposed in the source) at 17:11 PT.

## Second verdict (21 December 2026, 18:49 PT): Proposition N VERIFIED
Statement: if all internal moves are admissible, g is finite on D and locally bounded from below in Omega, and B is finite on D and locally bounded in Omega, then (P) has a solution V <= B. So solvability is necessary for the estimate also when Theorem 1 does not apply.
- Source: `audit_hostile_A.md`, Section 3 (Proposition N, found by the auditor).
- Checks of the proof: paper audit 1 (`paper/bellman-equation-viscosity/AUDIT_paper_1.md`, Section 7: correct) and hostile audit B (`audit_hostile_B.md`, md5 32d487f0e44687dc3f875a8c9cb9d8c2): VALID WITH FIXES. The fixes concern the wording: not "always" (N1), the moves from D minus Omega keep their gains (N3), V <= B belongs to the conclusion (N4); the text on the sheet satisfies all three. The weaker hypothesis on the reduced problem in fix N2, and the weaker hypotheses in Section 3 of the blind reconstruction, had one check each at 18:49 PT and were not on the sheet; see the third verdict.
- Blind reconstruction B, level 1 (`blind_statements_B.md`, `blind_reconstruction_B.md`, md5 92345b4cb34595155929528c7e15d5ce): VALID with an own complete proof.
Recorded on the sheet N012. The paper `paper/bellman-equation-viscosity` does not contain the proposition.

## Third verdict (21 December 2026, 18:55 PT): weaker hypotheses in Proposition N VERIFIED
Statement: if all internal moves are admissible, g is finite in Omega (nothing is assumed about g on D minus Omega) and B is finite on D, then (P) has a solution V <= B (standing assumptions of the sheet: g is upper semicontinuous in Omega and B > -inf on D). The two local bounds of the earlier version are superfluous.
- Source: Section 3 of `blind_reconstruction_B.md`.
- Hostile audit C of that proof (`audit_hostile_C.md`, md5 130c6b62e8695b05098bcae7fb97595f): VALID, no gap. Its verdict paragraph announces a list of points of wording "at the end"; there is no such list, and the only two such points are in its item (2).
- Blind reconstruction C, level 1 (`blind_statements_C.md`, `blind_reconstruction_C.md`, md5 133b0895e1a3642b1dd7654b97f8bae4): VALID with an own, shorter proof (Baire's theorem on lines, then the vertices of a box). This proof is on the sheet; the coordinator checked it line by line.
Recorded on the sheet N012 in place of the earlier version.
Also recorded (18:57 PT): if B_0 is locally bounded from below in Omega, (P) has a solution if and only if B_0 is finite on D and locally bounded in Omega (Theorem 1 for the reduced problem). It was found independently in Section 3 of hostile audit B and in Section 3 of blind reconstruction B; neither had seen the other.
