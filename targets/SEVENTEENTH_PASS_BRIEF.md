Curated by Paata Ivanisvili

# Seventeenth pass: last constructors of the hunt (launched about 15:50 PT, Monday 21 December 2026)

Rules, file conventions and report format: `targets/FOURTEENTH_PASS_BRIEF.md` (sections "What counts as a good target", "Files and rules", "Report format") and `targets/ROLES.md`, role "Constructor".

## Timetable (Pacific Time)
- Target fixed within 5 minutes; one switch is allowed if the first choice fails quickly.
- Report complete by 16:50; hard deadline 17:00. The hostile audit and the blind reconstruction start at 17:00 and need about 55 minutes. Nothing can be recorded after 18:30.
- Create the report file early and extend it as you go. A small complete theorem is worth more than an ambitious attempt with a gap.
- The machine is busy: at most one core, `nice -n 15`, numerics only where they decide something.

## What to deliver
One new folder `targets/<slug>/` with `constructor_A.md`. Preferred, in this order: a full answer to a red sheet; a theorem in a natural special case of a red sheet; the answer to a remaining question of a half sheet. A constant that is only improved numerically does not count.
Begin the report with a box "Claims": the exact statements, with all hypotheses, in a form from which a statements-only brief for a blind reconstructor can be copied. If nothing works, deliver an OBSTRUCTION report with the precise missing lemma. Do not overclaim.

## Not allowed
- N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213, and every problem whose sheet records an unrefereed claim of a full solution (unless the result is independent of the claim and still new if the claim is right).
- Problems that are being checked at this moment: N013, N041, N045, N056, N084, N108, N112, N113, N127, N128, N139, N149, N156, N205, N207, N214, N227.
- Reading any `blind_*` or `audit_*` file of a target that is still under review.

## Fixed targets
**S1. N095, planar fields of finite smoothness.** New folder `targets/upper-tail-finite-smoothness/`. The upper tail of the number of nodal components at the speed R² is verified for three classes of planar fields whose kernels are entire or analytic in a strip (sheet N095, items (25), (26), (28)). Open: finite-range fields and fields of finite smoothness.
Goal: for a stationary planar Gaussian field whose spectral density is comparable to (1+|ξ|)^(−2s) for large |ξ|, s large enough (first for some s, then for all s > 3), and with a finite-range decomposition or summable correlations, prove P{N_S(R) > (ν+ε)vol(RS)} ≤ Ce^(−cR²); also for q*W with q of compact support. By sheet item (3) the exponential tail of the count in one box is necessary.
*Suggestions (unverified).* (a) A crowded disc of radius r with n peaks: compare with the Taylor polynomial of a fixed degree D < s−1; if n > C_D, half of the peaks have |F| ≤ C r^(D+1)‖F‖ and small gradient is automatic at peaks. (b) Strong local nondeterminism of such fields gives an upper bound for the joint density of (F, ∇F) at k points in terms of nearest-neighbour distances: ∏ C δ_i^(−(s−1)) δ_i^(−2(s−2)). (c) Choose in every
crowded disc a bounded number of well separated peaks, one per disc of a stopping-time family, and sum over scales; the scale-invariant regime is critical, so look for the gain in the number of peaks per disc (many peaks force smallness at several derivatives) or in the scale (small discs are rare because F, ∇F, D²F, … must all be small). (d) A lower bound: a Cameron–Martin shift conditioned on a small ball suggests that the one-box tail is at least e^(−Ck), so e^(−ck) would be the truth.

**S2. N174, reverse Jensen inequality.** New folder `targets/reverse-jensen/`. A probabilistic proof of the upper bound for the conditional gauge, or a more general inequality for additive functionals of conditioned Markov processes that contains it. Read the source and Section 2 of the sheet first; say exactly what "probabilistic" means in the source.

**S3. N073, zeros of the Gaussian entire function as weakly correlated perturbations of the lattice.** New folder `targets/weakly-correlated-lattice/`. Construct the field ξ with good tails and a quantitative decay of correlations (for instance as a factor of the zero set, or of the function and independent labels, with a coding radius with good tails; almost independence of the function on distant sets is in Nazarov–Sodin–Volberg).
Fix one natural notion of weak correlation, state it, and prove existence. A result with weaker tails than e^(−cR⁴/log R) is welcome if the correlations decay fast.

## Areas for the constructors of the fourteenth pass (one more target each, your own choice)
- Weighted and Bellman questions: N010, N012, N016, N019, N021, N026 (the comparison with absolute constants is trivial by binary expansion of the multipliers; the question is equality), N027, N028, and the open parts of N029, N033, N034.
- Approximation and lemniscates: N148, N150, N153, N157, N160, and the open part of N155.
- Riesz transforms and rectifiability: N037, N046, N049, N050, N058, and the open parts of N047, N051, N052, N053, N055, N060; also the extension of N054 to complex measures.
- Convex geometry: N118 for k not dividing n (first case n = 5, k = 2), and the open parts of N104, N105, N109, N110, N114, N115, N116, N119, N121, N123.
- Probability and fractals: N188, N189, N190, N193, N199, N203, N212, and the open parts of N187, N191, N196, N210, N215, N218, N230, N235.
- Analytic functions and evolution: N088, N091, N093, N097, N098, N164, N183, and the open parts of N062, N064, N066–N069, N076, N078, N080, N082, N089, N099, N100, N165, N180, N181.
