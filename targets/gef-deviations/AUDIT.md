# AUDIT — target gef-deviations (P067-Q8, problem N078)

## Claims under audit (constructor A, finished 2026-12-07 09:21 PT; `constructor_A.md`)
- Theorem 4.1 (t ≍ r): −log P{±r n̄(r,h) > κr} ≍ r², with liminf ≥ cκ²/log(1/κ) for small κ and limsup ≤ min(4κ/A_±, C_h κ²).
- Theorem 4.2 (r ≪ t ≪ r³): log P{±r n̄ > t} = −(1 + o(1))4rt/A_± (sharp upper bound on probabilities conditional on a Seip–Wallstén-type lemma;
  unconditionally within a factor 0.991).
- Proposition 4.3 / Corollary 4.4: exponential moments at speed r² have a threshold at θ = 4/A₊; Tsirelson's Gaussian asymptotics fail at t = Kr
  for large K. Tools: Theorem A (Jensen over a lattice cell, Gaussian density bounds), Theorem B (the well event; change of measure).
- Open: the rate function for fixed κ (and removing log(1/κ)); sharp results for t ≳ r³.

## Launched (2026-12-07 09:21 PT)
- Hostile audit (all claims + literature): bc-ad9780c3… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: G1 = Thm 4.1, G2 = Thm 4.2, G3 = Prop. 4.3 + Cor. 4.4): bc-8ceef7a4… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-8ceef7a4…, `blind_reconstruction.md`), finished 2026-12-07 09:46 PT — recorded by the coordinator
From `blind_statements.md` only, own proofs. **G1, G2, G3 VALID** (G3 in the range of the constructor's statement):
- G1 (Thm 4.1): lower bound on −log P by averaging over a sparse shifted lattice (Gram matrix ≈ I, explicit Schur-test Riesz bound; no
  interpolation theory) and Gaussian density bounds, Λ_r(θ) ≲ r²θ²log(1/θ), hence κ²/log(1/κ); upper bound 4κ/A_± by centring at a maximum of
  −Δh and scaling the first ≈ ρ²r² Taylor coefficients by e^{−s} (likelihood ratio ≥ e^{−2s(N+1)}; the scaled function is again Gaussian, with
  explicit mean and Li₂ covariance for log|F̂|; Chebyshev).
- G2 (Thm 4.2): the probability lower bound is the same construction (unconditional); the sharp upper bound uses lattices with cell area ↓ π,
  i.e. the lattice case of the sufficiency half of the Seip–Wallstén theorem (J. reine angew. Math. 429 (1992) 91–106, 107–113; exact statement
  checked in Seip's announcement, arXiv:math/9204238, Thm 1.2) — a published theorem, as the constructor's Lemma 2.3(2) ("cited theorem")
  says; uniformity over shifts is automatic (Fock-space translations are unitary). Unconditionally (Schur-test square lattice, cell 3.17)
  the slope is obtained up to the factor π/3.17 = 0.991.
- G3 (Prop. 4.3 + Cor. 4.4): VALID for 0 ≤ θ < 4/A₊ (symmetrically −4/A₋ < θ ≤ 0); Λ_r ≥ c r⁴ for θ > 4/A₊ via the construction with s ≍ r²
  (unconditional). The literal "all θ < 4/A₊" in `blind_statements.md` fails for θ < −4/A₋ (apply the bound to −h); this is a wording slip
  of the coordinator's blind statement — `constructor_A.md` Proposition 4.3 is stated for θ > 0, exactly the verified range.
Status: G1–G3 blind-verified; hostile audit (bc-ad9780c3…) running; it should also confirm that the sharp slope rests only on the published
Seip–Wallstén theorem.

## Hostile audit (all claims + literature; bc-ad9780c3…, `audit_hostile.md`), finished 2026-12-07 09:54 PT — recorded by the coordinator
**No fatal error.** All 19 items VALID or VALID WITH FIXES (minor). VALID: Lemmas 2.1, 2.2, 3.1–3.3, 3.7; Theorems 2.4, 4.2; Corollaries 2.5,
3.5, 3.6, 3.9, 4.4; Propositions 3.4, 3.8, 4.3. VALID WITH FIXES: Lemma 2.3(2) (F1: state the exact Seip / Seip–Wallstén theorem — Γ is a set of
interpolation for F²_α iff uniformly discrete with D⁺(Γ) < α/π; for y + Lℤ² this is L² > π, checked in Seip's announcement arXiv:math/9204238,
Thm 1.2; add that the restriction map is bounded, by the Gershgorin upper bound), Theorem 4.1 (F3: both κ → ∞ limits use Lemma 2.3(2); with
Gershgorin only, 4π/(3.17A_±) ≤ liminf c_±(κ)/κ ≤ limsup C_±(κ)/κ ≤ 4/A_±), Corollary 2.6 (F4: the summary "1 ≤ t ≤ r" needs h-dependent
constants via monotonicity); F2 cosmetic (Lemma 2.1, null set of y). Every constant recomputed; lattice Gram matrices show the critical
spacing L² = π. Literature: the t ≍ r and t ≫ r results are new as far as we can tell (arXiv queries, citing-work sweeps of 12 key papers,
HKPV Ch. 7, surveys); exceptions: standard tools, the cited interpolation theorem, the part of Cor. 2.6(2) inside Tsirelson's moderate range
(known sharper), and the order r⁴ at t = cr³ (partly known).

## Coordinator's conclusion (2026-12-07 09:54 PT)
- Policy: Lemma 2.3(2) is a published, refereed theorem (Seip; Seip–Wallstén 1992) whose exact hypotheses are verified (hostile + blind), so
  the tag "conditional on the cited theorem" becomes "cited theorem; hypotheses verified": the sharp constants are unconditional results.
- **VERIFIED (hostile + blind):** (a) t ≍ r: log P{±r n̄(r,h) > t} ≍ −r²; for t = κr, c(κ) ≤ liminf ≤ limsup ≤ min(4κ/A_±, C_hκ²), with
  c(κ) ≳ κ²/log(e/κ) for small κ and c(κ) ~ 4κ/A_± as κ → ∞; (b) r ≪ t ≪ r³: log P{±r n̄ > t} = −(1+o(1))·4rt/A_± (A_+ = max(−Δh),
  A_− = max Δh), and log P{r|n̄| > t} = −(1+o(1))·4rt/‖Δh‖_∞; t = cr³ with small c: order r⁴ with constants (4/A_± ± δ)c; (c) the cumulant
  generating function at speed r² has the threshold θ = 4/A₊ (θ > 0); (d) Tsirelson's Gaussian asymptotics fail at t = Kr for large K.
- **N078: PARTIAL** — the order of magnitude is determined for t ≍ r and the exact asymptotics for r ≪ t ≪ r³ (and t = cr³, c small); open:
  the rate function for fixed κ (and the log(1/κ) for small κ), and lower bounds for t = cr³ with large c and t ≫ r³ (only conditional, on
  Krishnapur's overcrowding theorem).

## Literature correction (paper audit 2 of `paper/gef-deviations`, bc-b8b73613…; recorded 2026-12-07 10:55 PT)
Ghosh–Nishry [GN19], §8.5 of the arXiv version ("The following bound can be derived from our proof of Theorem 8"), state without proof the
unconditional bound P{|n̄(r,φ)| ≥ λ} ≤ exp(−Cλ²/‖∇φ‖₂² + O(r² log² r)) for φ ∈ C²_0, λ > 0. At λ = cr² (t = cr³) this is an upper bound of order
e^{−c′r⁴} for the probabilities; for r ≪ t ≪ r³ it gives only −log P ≳ t²/r², weaker than the verified 4rt/A_±. The hostile audit's literature
check (and the openness check) missed it. Consequences: the upper bound of order r⁴ at t = cr³ is stated (without proof) in the literature;
our matching lower bound and the constants (4/A_± ± δ)c, and the results for t ≍ r and r ≪ t ≪ r³, remain new as far as we can tell. The N078
sheet's "Previous results" is corrected accordingly.


## Second pass (constructor B, finished 2026-12-08 12:25 PT; `constructor_B.md`, md5 090cfd3fb198e3623bf08670458200d0, commit ab95bb4)
Claims: Theorem B1 (huge deviations, uniform: log P{±n̄(r,h) > λ} = −(1+o(1))(λ/M_±)² log(√λ/r) as λ/r² → ∞, uniformly in r ≥ 1, for continuous
compactly supported h; probability 0 if M_± = 0); Theorem B4 (relative error O(log log Q/log Q), Q = λ/r², for h ∈ C²_0); Corollary B2 (t = τr^{1+β},
β > 2: log P = −(β/2 − 1)(τ/M_±)² r^{2β} log r (1+o(1))); Corollary B3 (t = cr³: liminf and limsup of r^{−4}(−log P) both ~ (c²/(2M_±²)) log c as
c → ∞); Lemma U (uniform overcrowding upper bound, proved from scratch; Krishnapur's arXiv text omits this proof); Lemma R / Proposition L (two-circle
Rouché event around r·x_0 for signed h).
- Blind reconstruction B, level 1 (bc-60cef946…, `blind_reconstruction_B.md`), finished 12:43 PT: H1 (= B1), H2 (= B2), H3 (= B3) all **VALID** with
  independent proofs (own uniform overcrowding bound via Hermite interpolation; re-centred Rouché on two circles; H3 via the first pass's lattice-cell
  moment bound, which needs h ∈ C²). Krishnapur's Theorem 3 is not used.
- Hostile audit B (bc-0bc164cc…, `audit_hostile_B.md`), finished 12:52 PT: no fatal error, overall VALID WITH FIXES. VALID: Lemma R, Proposition L,
  Lemma U, Corollary U′, Theorem B1, Theorem B4, Corollary B2. VALID WITH FIXES: Corollary B3 (positivity for small c is proved only for h ∈ C²_0:
  state it, or add the majorant argument of audit §6). Krishnapur's Theorem 3 is quoted correctly; the proof of its upper half is omitted in the
  arXiv text and its lower-half proof has an easily fixed slip; replacing ‖h‖_∞ by M_± is justified. Novelty: B1, B4 and Lemma U NEW AS FAR AS WE CAN
  TELL; B2 and B3 new as stated but close to known — the upper half of B2 follows in one line from Krishnapur's statement, all of B2 for h ≥ 0 from
  Krishnapur, and B3's large-c asymptotics from Ghosh–Nishry (2019), a few lines each. Genuinely new: the complete uniform overcrowding proof, the
  two-circle event for signed h, uniformity in r, the rate. Fix: credit Krishnapur and Ghosh–Nishry as above (§7.2, §7.5 of constructor_B.md).

## Coordinator's verdict, second pass (2026-12-08 12:56 PT)
**VERIFIED (hostile audit B + blind reconstruction B):** Theorem B1, Corollary B2, Corollary B3 (with the fix: h ∈ C²_0 for the small-c positivity, or
the majorant argument). **Hostile only:** Theorem B4 (the rate) and Lemma U as a standalone statement (the blind proved its own uniform overcrowding
bound). Credit: the upper half of B2, and all of B2 for h ≥ 0, follow from Krishnapur's Theorem 3 (whose upper-half proof is omitted in the arXiv
text); B3's large-c asymptotics follow from Ghosh–Nishry (2019); new as far as we can tell: the uniform theorem B1 with a complete proof (including the
uniform overcrowding bound), the two-circle event for signed h, the rate B4.

*Update (22 December 2026, 23:18 PT):* Theorem B4 and Lemma U have been checked since then. They are Theorem 6.4 and Lemma 6.9 of version 2 of `paper/gef-deviations` (8 December 2026); both audits of that version derived them again in full. There is no separate blind reconstruction.

**N078 stays PARTIAL**, now stronger: the huge-deviation regime t ≫ r³ (λ ≫ r²) is settled at the level of log-asymptotics, uniformly in r; still
open: the exact rate function for t ≍ r and the fixed-c limit at t = cr³. Next: version 2 of `paper/gef-deviations/` (new section), then two v2 paper
audits.
