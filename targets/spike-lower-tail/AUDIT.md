Curated by Paata Ivanisvili

# Audit record — target `spike-lower-tail` (N095, twelfth pass, rank 1)

## Constructor A (bc-cf60b105; twelfth pass, rank 1; final 2026-12-21 10:58 PT)
`constructor_A.md` (md5 0bf476e3…, 771 lines); `code_A/checks.py` (md5 9000bcc4…, 94 lines) with `code_A/checks_output.txt`
(md5 de062979…, 27 lines).
STATUS: PROVED (constructor's claim) for Theorem S (a)–(d) and the stretch (e), with Corollary 10.1.

**Setting:** F a centred stationary Gaussian field on ℝ^m, m ≥ 2, spectral measure ρ (finite, symmetric; convention e^{iλ·x}) with
M_{2+2a} = ∫|λ|^{2+2a}dρ < ∞; S a bounded open set; N_S(R;F) the number of components of Z(F) contained in RS;
ρ^♯(r) = sup_{|λ|≥1} ρ(B(λ, r)).

**Claims (ledger):**
- L1: spectral split F = Re(A e^{iλ_0·x}) + G for 0 < r ≤ |λ_0|; A circular with spectrum in B(0, r), E|A(0)|² = 4ρ(B(λ_0, r));
  G independent of A with spectral measure at most ρ.
- L2 (Lemma 3.1): deterministic lemma, m ≥ 2: if |a| ≥ t, |∇a| ≤ t|λ_0|/4, |g| ≤ t/4, |∇g| ≤ t|λ_0|/4 on the closure of RS,
  then |∂_u f| ≥ 0.46t|λ_0| at every zero and no component of Z(Re(a e^{iλ_0·x}) + g) lies in RS (any bounded S).
- L3: the amplitude event {inf|A| ≥ t, sup|∇A| ≤ t/4} has probability ≥ (3/8)exp(−t²/ρ(B(λ_0, c/R))), uniformly in λ_0 and ρ
  (regression on A(0), Dudley).
- L4: sup(|G|, |∇G|) ≤ C_1√(log R) on the closure of RS with probability ≥ ½, uniformly in λ_0 and the removed balls (Borell–TIS,
  union bound over unit cubes).
- S(a): P{N_S(R;F) = 0} ≥ ⅛exp(−C log R/ρ^♯(c/R)) for R ≥ R_0; c = c(m, ρ_S); C, R_0 depend only on m, a, ρ_S and upper bounds
  for M_0, M_2, M_{2+2min(a,1)} (Remark 6.2(v)); the threshold 1 in ρ^♯ can be any λ_min > 0 (Remark 6.2(iii)).
- S(b): if limsup ρ^♯(r)/(r^m log(1/r)) = ∞ then liminf R^{−m}(−log P{N_S = 0}) = 0; hence a lower tail at speed R^m forces
  ρ(B(λ, r)) ≤ Cr^m log(1/r) for |λ| ≥ 1 and small r.
- S(c), (c′): for every ε ∈ (0, m) an explicit even C^∞ density p > 0, bounded on bounded sets, all moments finite, (ρ1)–(ρ4)
  (via NS16 App. C.2), with −log P{N_S = 0} ≤ CR^ε log R; for every ω(R) → ∞ a density of the same kind with
  P{N_S = 0} ≥ R^{−ω(R)}.
- S(d): planar monochromatic waves, every atomless symmetric ν on S¹: P{N_R = 0} ≥ ⅛exp(−C log R/ω*_ν(c/R)) with absolute
  constants; with Lakshmi Priya's Theorem 1.6 her speed 1/ω_ν(1/R) is sharp up to log R for every atomless ν and every
  κ ∈ [0, c_NS(ν)) (c_NS(ν) > 0 by NS16 App. C.3); her Theorem 1.8 is the special case √ψ ∈ C⁵ (stronger there: no log R).
- S(e): for κ > 0, C² paths, (ρ1), (ρ3), any bounded open S: P{N_S(R;F) < κ vol(RS)} ≥ ¼exp(−C_κ log(2+|λ_0|)/ρ(B(λ_0, c/R)))
  for all R ≥ 1 and |λ_0| ≥ 1 (uses Lemmas 8.1–8.3 of `targets/ns09-lower-tail/constructor_A.md`, verified there).
- C10.1: m ≥ 2, C² paths, (ρ1)–(ρ3), S convex with 0 ∈ S, a lower tail at speed R^m for one κ > 0 ⟹ ρ = p dλ with p locally
  bounded and p(λ) ≤ C log(2+|λ|) (with (18)(b) for |λ| ≤ 1).
- N1 (numerics, evidence only): the elementary inequalities on grids; a planar illustration of L2 (no nodal domain inside the box
  at the lemma's threshold or at half of it; 29–42 at t = 0).
- Literature (§11): S(a)–(e) and C10.1 NEW AS FAR AS WE CAN TELL; the lemma techniques are known. Credits: the mechanism to
  Feldheim–Feldheim–Lakshmi Priya (J. Anal. Math. 158 (2026) 211–232, Proposition 1.1, m = 1, overcrowding); sheet item (18);
  Hegde (arXiv:2612.12353, Theorem 1.3, Ahlfors-regular case up to (log R)^{m+1}); Lakshmi Priya Theorems 1.6 and 1.8;
  Kurlberg–Wigman (Adv. Math. 330 (2018), Appendix, atomic case).

**Other notes:** the attack list is §12 (Lemma 3.1; circularity and independence in Lemma 2.1; uniformity in Lemmas 4.1 and 5.1;
|v_e|² ≥ 0.8A² and the conditional Jacobian moment in §10; the Besicovitch step in C10.1). The proposed sheet text is §13 (Answer-box
clause, item (N) parts (a)–(e), proof in brief, credit following (22), "Still open" replacement, bibitems FFP26 and KW18 checked
against Crossref).

**Launched 11:04 PT:** hostile audit A (bc-2b012092) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-dc5c0378), brief `blind_statements_A.md` (claims P1–P7) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 12:50 PT.

## Blind reconstruction A (bc-dc5c0378; level 1; final 2026-12-21 11:35 PT)
`blind_reconstruction_A.md` (md5 c74bc24b…, 462 lines); code `code_blind_A/stripe_shift_check.py` with its output
`stripe_shift_check.out`. Reading record checked against the brief: the brief, `ROLES.md`, the N095 sheet, the first 60 lines of
`targets/ns09-lower-tail/AUDIT.md` and §8 of its constructor file (for the statement of item (18)(b)), and the file listings of
`rm-lower-tail` and `longrange-lower-tail`; all allowed. Literature kept in /tmp.

**Verdicts:** P1–P6 VALID (own proofs; P1 with the constant 1/2 in place of 1/8); P7 VALID as far as the searches go. Lower bounds
for {N_S = 0} and {N_S < κ vol(RS)} are proved for the inner probability (a measurable subevent), as the brief allows; for P5 and P6
its Lemma 6.1 proves the count measurable under C² paths and (ρ3).

**Routes:** P1 by a spectral bump at λ_0 (|λ_0| ≥ 1) carrying ρ(B(λ_0, c/R)) ≥ ρ^♯(c/R)/2, a one-direction Cameron–Martin shift by
Aψ ≈ A cos(λ_0·x) with A ≍ √(log R) (symmetric-event form, cost e^{−A²/(4μ)}; sup|F| and sup|∇F| bounded by Dudley and Borell–TIS),
and a deterministic projection lemma (m ≥ 2: if ∂_eG ≠ 0 on Z(G) ∩ U, no compact component of Z(G) lies in U, since its projection
to e^⊥ would be open and compact). P2 from P1 with r = c/R. P3 by Gaussian plus C_c^∞ bumps at ±(k+2)e_1 (masses and radii chosen as
in the claims; (ρ4) since 0 ∈ spt ρ). P4 from P1 with ρ^♯(r) ≥ ω*_ν(r) and Lakshmi Priya's Theorem 1.6. P5 by the same shift with
A² = K log(2+|λ_0|), the non-symmetric tilt, and a Kac–Rice upper bound for points of compact components with normal in a cap ⊥ λ_0
(Gaussian factor e^{−A²/(8σ²)} against (1 + A|λ_0|²)^m), then Markov. P6 from P5 and Lebesgue differentiation, with local
boundedness at low frequencies from the verified item (18)(b). The constructor's route is the same in outline as far as the brief
states it; the proofs, lemmas and constants are its own.

**Literature (P7):** not found in print for m ≥ 2. Closest: Hegde arXiv:2612.12353v1 (critical-point holes; one line, not stated
there, gives P{N = 0} ≥ e^{−CR log R} for the random plane wave and Ahlfors-regular cases of P1 with (log R)^{d+1}); Lakshmi Priya
Theorem 1.8 (e^{−C_κR} for smooth positive densities and small κ, sharper than P4 there); Feldheim–Feldheim–Muirhead
arXiv:2605.20587v1 Corollary 1.5 (the origin analogue); Feldheim–Feldheim–Lakshmi Priya arXiv:2303.14808v3 Proposition 1.1 and §1.6
(the one-dimensional analogue of P2 and P6). Caveats: Adler–Taylor theorem numbers quoted from memory; BDFZ and Kurlberg–Wigman
checked through abstracts only; one citation search refused (rate limit).

**Numerics (evidence only):** a Bargmann–Fock sample plus A cos(λ_0·x), λ_0 = (3, 1): no compact component in all 12 samples once
A ≥ 4 ≈ sup|F|; a moderate wave (A ≈ 0.5–1) raises the count, so the mechanism needs A of the order of sup|F|, as the proof uses.

## Hostile audit A (bc-2b012092; final 2026-12-21 11:43 PT)
`audit_hostile_A.md` (md5 24367aeb…, 437 lines); code `code_audit_A/` (`lemma31_controls.py`, `spectral_checks.py` with outputs).
`constructor_A.md` md5 0bf476e3… (771 lines) at the start and at the end: unchanged.

**Verdict: VALID WITH FIXES.** Theorem S(a)–(e), Corollary 10.1, Lemmas 2.1, 3.1, 4.1, 5.1 and Corollary 4.2 are correct as proved;
no gap found; all nine items of the constructor's attack list checked. Required fixes, all minor:
- sheet text: F1 (the constants of (a) depend only on m, S, a and an upper bound for ∫(1+|λ|^{2+2a})dρ, which (c′) and (d) use);
  F2 (define c_NS(ν) as the almost sure limit, add R ≥ R_0, C+3, rename a(ν,κ) to c′(ν,κ)); F3 (the Kurlberg–Wigman example is
  §7 of arXiv:1707.00766v3, for the uniform measure on ±(1,0), ±(0,1), ±(1,1)/√2); F4 (undefined ε in the Answer-box clause);
  F9 ("applies to every spectral measure" → "every ρ as in (N)"; for Hegde's measures the threshold of ρ^♯ must be lowered);
- record only: F5 (Remark 2.2, ‖h‖² = 1/(2ρ(B_+))), F6 (the hypothesis of (16) is (CM), the amalgam condition only suffices),
  F7, F8 (two locations in §11).
Optional remarks R1–R9 (R1: a shorter proof of S(a) with the single Gaussian coordinate of Feldheim–Feldheim–Lakshmi Priya; R4,
R9: optional credit sentences; R6: a "Still open" addition). §7 gives the sheet text with F1–F4 and F9 applied.

**Literature:** NEW AS FAR AS WE CAN TELL. The mechanism (a field imitating a pure wave at a frequency carrying much spectral mass)
is Feldheim–Feldheim–Lakshmi Priya Proposition 1.1 and §3 for m = 1 (overcrowding); for m ≥ 2 it gives a nodal hole by Lemma 3.1,
with Borell–TIS at level √(log R) as in (18)(a). Special cases known: Hegde Theorem 1.3 and Example 1.5 with the enclosed-extremum
remark (Ahlfors-regular spectra, up to (log R)^{m+1}); Lakshmi Priya Theorem 1.8 (sharper, for smooth positive densities and small
κ > 0, few components rather than holes); KW18 §7 (the atomic endpoint). Searches: 17 arXiv API queries, a citation-graph screen of
the works citing KW18, FFP and Hegde, full texts of NS16, Pri26, Heg26, FFP, KW18, FFM26; Crossref data of the new bibitems checked.
Unchecked: the constructor's list of 164 works citing NS16 (citation index out of budget).

**Numerics (evidence only):** `code_A/checks.py` reproduced exactly; Lemma 3.1 with all hypotheses at their limits (including an
adversarial remainder): no compact component, min |∂_u f|/(tλ_0) = 1.097 (lemma: ≥ 0.46), and 0.867 over 20 random trials; negative
controls (each hypothesis broken, m = 1, an 8-fold remainder) produce components; the spectral estimates of S(c), Lemma 9.1 and S(e)
Step 1 hold, and the last fails for |λ_0| < 1 as expected.

## Coordinator verdict (11:46 PT): VERIFIED
Hostile audit A: VALID WITH FIXES (F1–F4 and F9 in the sheet text, F5–F8 in the record). Blind A (level 1): P1–P6 VALID with
independent proofs (P1 with ½ in place of ⅛), P7 consistent with the audit. Theorem S(a)–(e) and Corollary 10.1 are verified.
Recorded on the N095 sheet as item (23) from audit §7 (Answer-box clause, item after (22), proof in brief with a sentence on the
blind route, credit, "Still open", audit-record line, bibitems FFP26 and KW18). In (23)(e) the range "R ≥ 1, |λ_0| ≥ 1" was moved
from the display into the sentence before it (the display was too wide); no other change. Fixes F5–F8 concern the constructor file,
which stays as delivered; the corrections are recorded here. N095 stays half.
TARGET CLOSED.
