# AUDIT — sat-composition (N167, P044-Q2)

## Constructor A (bc-a9f8f810…, `constructor_A.md`, finished 2026-12-07 19:21 PT) — claims under audit
Claims the characterization: Theorem B — for φ ≠ id, C_φ is SAT ⟺ β < 1 a.e. on E = {|φ| = 1} (⟺ a.e. on E a finite angular derivative with
|φ′| < 1); Theorem A — for every non-rotation, lim‖S^{*n}C_φS^n f‖² = ∫_{E∩O_>}|f∘φ|² dm (forward part stays in H² where β > 1: φ/z maps a
sawtooth region into 𝔻; backward part leaves H² where β < 1: z/φ does; one Cauchy–Carleson lemma; {β = 1} null by the verified WAT Lemma 2.2).
Corollaries: φ(0) = 0 case; the sharp form of NS Theorem 3.4 on arcs (SAT ⟺ |φ′| ≤ 1 on the arc); inner φ: limit m(O_>) ≥ arccos|φ(0)|/π, equality for
automorphisms; infinite angular derivative ⇒ not SAT. Constructor's risk point: Lemma 2.2 (Cauchy's theorem on truncated sawtooth regions).

## Launched (2026-12-07 19:21 PT)
- Hostile audit (maximally skeptical; every lemma + literature): bc-4a303715… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: S1 = Theorem A, S2 = Theorem B, S3 = Corollary 6.3, S4 = Corollary 6.2; may cite the verified
  WAT work): bc-54f85707… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-54f85707…, `blind_reconstruction.md`), finished 2026-12-07 19:54 PT — recorded by the coordinator
Own proofs (citing the verified WAT lemmas). S1 VALID (on arcs where β > 1 Cauchy's theorem moves the negative frequencies onto curves with |φ/z| < 1;
on compacta in {β < 1} sawtooth regions with |z/φ| < 1 kill the positive frequencies; {β = 1} null by the WAT lemma). S2 VALID (by S1 the strong limit
must be 0 unless φ = id; Julia–Carathéodory turns β < 1 into an angular derivative with |φ′| < 1). S3 VALID (φ = φ_a∘u with u inner, u(0) = 0;
β_φ ≥ P(a, u); u preserves m; m(O_>) ≥ arccos|a|/π, equality for automorphisms). S4 VALID WITH FIXES (false for rotations ω ≠ 1 with V = 𝕋 ∖ {1};
with rotations excluded it holds, needing only continuity of φ on 𝔻 ∪ V). Numerics (evidence only, incl. a 32-arc Cantor-like set) agree.
Status: blind passed (S4 with the rotation exclusion); hostile audit (bc-4a303715…) running.

## Hostile audit (bc-4a303715…, `audit_hostile.md`), finished 2026-12-07 19:55 PT — recorded by the coordinator
No fatal error. Theorems A and B VALID; every lemma and proposition VALID (Lemma 2.2's index argument checked incl. the pinched and V = 𝕋 cases;
uniformity in n). The only real dependence on the WAT proof is its Lemma 2.2 ({β = 1} null), hypotheses matching. Document VALID WITH FIXES (wording only):
R1 add "φ not a rotation" to the Summary bullets for Corollaries 6.2–6.3 and ledger A12 (false for φ(z) = −z as written); R2 "converse of NS Thm 3.4"
is imprecise (the literal converse is false); R3 Example 6.5: w = 2 is also covered by NS's own proof on compact subarcs; R4 "4–5 digits" overstated
for φ_w (tails off by about 1.5e−3 at n = 4096). Numerics (evidence only): every test agrees with the limit formula (singular inner function, atoms inside
/outside E, Cantor-like E, the threshold w = 2, f ≠ 1). Literature: new as far as we can tell (NS 2007 and Shapiro 2010 call it open; later work covers
only |φ| < 1 a.e. or φ(0) = 0); Corollary 6.1, inequality (17) and the non-SAT part of 6.3 are NS's; the "if" half of 6.2 follows from NS's method;
Lindström–Miihkinen–Mleczko–Norrbo 2023 readable only in abstract — to be checked before a public novelty claim.

## Coordinator's verdict (2026-12-07 19:55 PT)
**VERIFIED (passed hostile audit and blind reconstruction): P044-Q2 answered — for φ ≠ id, C_φ is SAT ⟺ β < 1 a.e. on E; for every non-rotation,
lim‖S^{*n}C_φS^n f‖² = ∫_{E∩O_>}|f∘φ|² dm** (Theorems A, B); Corollary 6.3 (inner: limit m(O_>) ≥ arccos|φ(0)|/π, equality for automorphisms); the arc
corollary with rotations excluded. **N167 = SOLVED in repo.** Paper next: apply R1–R4 and the S4 rotation exclusion; credit NS for Corollary 6.1,
(17), the non-SAT part of 6.3 and the method behind the "if" half of 6.2; check Lindström et al. 2023 (full text) or hedge the novelty claim.

