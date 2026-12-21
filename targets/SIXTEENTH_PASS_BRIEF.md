Curated by Paata Ivanisvili

# Sixteenth pass: second targets of the area constructors (launched about 14:40 PT, Monday 21 December 2026)

Rules, file conventions and report format: `targets/FOURTEENTH_PASS_BRIEF.md` (sections "What counts as a good target", "Files and rules",
"Report format") and `targets/ROLES.md`, role "Constructor". The constructors of the fourteenth pass know their areas already; each takes one
more target.

## Timetable (Pacific Time)
- Target fixed within 10 minutes; one switch is allowed if the first choice fails quickly.
- Report complete by 15:50; hard deadline 16:05. The checks (hostile audit and blind reconstruction) need about 75 minutes. Nothing can be
  recorded after 17:45.
- Create the report file early and extend it as you go. A small complete theorem is worth more than an ambitious attempt with a gap.

## What to deliver
One new folder `targets/<slug>/` with `constructor_A.md` (and `code_A/` if needed). Preferred, in this order: a full answer to a red sheet; a
theorem in a natural special case of a red sheet; the answer to the remaining question of a half sheet. A constant that is only improved numerically
does not count. Add a short list "other targets considered" with one line of reason each.

If nothing works, deliver an OBSTRUCTION report with the precise missing lemma. Do not overclaim.

## Not allowed
- N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213, and every problem whose sheet records an unrefereed claim of a full solution
  (unless the result is independent of the claim and still new if the claim is right).
- Problems that are being worked on or checked at this moment: N002, N054, N081, N083, N095, N118 (except for its own constructor), N127, N139,
  N149, N155, N194.
- Reading any `blind_*` file of a target that is still under review.

## Areas
- A2: N156, N148, N150, N153, N157, N160.
- B2: N010, N012, N013, N016, N019, N021, N026, N027, N028; half: N029, N033, N034.
- C2: N037, N041, N046, N049, N050, N056, N058; half: N047, N051, N052, N053, N055, N060.
- D2: N113, and the remaining case of N118 (k not dividing n; first case n = 5, k = 2); half: N104, N105, N108, N109, N110, N112, N114, N115, N116,
  N121, N123.
- E2: N128; half: N125, N129–N134, N138, N141, N142, N144, N145, N147, N151, N161, N162, N223, N233, N234.
- F2 (fixed target): N207 and N205 for 1 < p < 4/3, through the dual inequality at q = 6 and q = 8. See below.
- H2: N188, N189, N190, N193, N199, N203, N212, N214; half: N187, N191, N196, N210, N215, N218, N230, N235.
- G2: N073, N084, N088, N091, N093, N097, N098, N164, N174, N183, N227; half: N062, N064, N066–N069, N076, N078, N080, N082, N089, N099, N100, N165,
  N180, N181.

## Target F2: the sharp constant 1 beyond p = 4/3
New folder `targets/cube-poincare-even-exponents/`.

**Goal.** |Eg|^q + E|∇Δ^{−1}(g − Eg)|^q ≤ E|g|^q for all real g on {−1,1}^n and all n, for q = 6 and then q = 8. By the interpolation lemma and duality in
`targets/cube-poincare-duality/constructor_A.md` (which work with any q_1 > 2 in place of 4) this gives c_p = T_p = κ_p = 1 for 6/5 ≤ p ≤ 2, respectively
8/7 ≤ p ≤ 2. The constant is below 1 for p ≤ 1.1122, so q = 8 would find the range where it equals 1 up to a short gap (the value below that range stays open). Numerically the ratio of the two sides stays below 0.83 away
from the trivial extremals, so there is room.

*Suggestions (unverified).*
1. The same scheme: −(1/q) d/dt F_q(P_t g) + c F_q(P_t g) as a sum of squares of local expressions of degree q/2. For q = 6 there are 31 regions of the Venn diagram of six
   sets with empty symmetric difference; use the symmetric group on the six sets and permutation invariance in the coordinates to reduce the size, and look for a sparse certificate.
2. A cheaper structure: write the integrand as a combination of g², |b|² and the quadratic expressions of the q = 4 certificate, with b = ∇Δ^{−1}(g − Eg), and look for
   squares of the form g·(quadratic), b_j·(quadratic) for q = 6, and products of two quadratics for q = 8.
3. If the full statement is out of reach: the case Eg = 0 (this gives T_p = 1 on the longer range), or an exponent q_1 strictly between 4 and 6 by a strict form of the q = 4
   inequality that is uniform in n.
The certificate must be verified in exact arithmetic by two differently organised scripts, and the reduction to finitely many points must be proved in the text.
