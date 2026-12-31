# AUDIT — target lpp-weights (P121-Q2)

Claims (constructor_A.md; NOTE.md Statement A): Theorem A — for d ≥ 2 and i.i.d. purely atomic, non-degenerate weights with E e^{t|ω_0|} < ∞
for some t > 0, DKNPS Theorems 1 and 2 hold (exponentially many maximal paths with probability ≥ 1 − e^{−δn}, point-to-anywhere and
point-to-point in cones); Prop B — if E e^{tω^+} = ∞ for all t, both theorems fail.

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- Theorem A **VALID WITH FIXES** (cosmetic, no change of statement, constant or rate): an understated count in Prop 3′; a wrong one-line
  justification in L4 (the claim itself true); an equation reference; a missing parameter choice in Lemmas 9′–10′. The surgery, the chain bound
  replacing the uniform gap, the slab argument, uniformity in n and the cones all hold.
- Prop B **VALID** (one huge corner weight forces a unique maximal path with probability e^{−o(n)} along a subsequence, beating e^{−δn} for every δ).
- Numerics (d = 2, evidence): no surgery violations in ~40,000 instances; deliberately broken variants caught; path counts consistent with A.
- Novelty: both NEW AS FAR AS WE CAN TELL (nine citing works of DKNPS, arXiv, web).

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening the target files).
- (A) **VALID**: the five places where DKNPS use finiteness of Θ identified and replaced; case split on whether the top of the support is an
  atom (not an atom: union bounds replace DKNPS Lemmas 9–12; an atom: those lemmas adapted without the gap assumption); matches constructor A's
  case split and surgery, no gap.
- (B) **VALID**: the defeating event is one weight of order n at the end of a straight path (or d−1 weights at the corners of a staircase),
  giving a unique maximal path with probability > e^{−εn} infinitely often, for every ε > 0. Note: NOTE's Statement B and constructor A's proof
  assume E|ω_0| < ∞; the blind's Lemma B.1 removes that assumption, but this extension has NOT been hostile-audited (not claimed).

## Conclusion, 2026-12-06 08:39 PT
Theorem A (with the cosmetic fixes) and Prop B (as stated, with E|ω_0| < ∞): hostile + blind VALID ⇒ **verified (passed hostile audit and blind
reconstruction)**: the DKNPS theorems extend to countable atomic weights with exponential moments, and an exponential upper tail is necessary for
the rate e^{−δn}. The integrability-free form of B is not verified. Open: whether the lower exponential moment is needed (missing lemma: many
turns under an exponential upper tail and E ω^− < ∞).

## Second pass (constructor B, finished 2026-12-08 13:09 PT; `constructor_B.md`, md5 56aec431211536e5203c424ac7978060, commit c45cae75)
Claims under (H) (d ≥ 2, i.i.d. non-degenerate, E e^{t₀ω⁺} < ∞, E ω⁻ < ∞; atomicity not used): Theorem 5.1 = Lemma (M) (for every β ∈ (0,1) there
is κ > 0 with P(some π ∈ Π^{(x)}_max has fewer than κ‖x‖ turns) ≤ e^{−κ‖x‖} for x ∈ C_β, ‖x‖ large); Theorem 6.1 = (M′) (maximal paths of length n
end in C_β except with probability e^{−βn}); Corollary 7.1 (purely atomic laws: (T1) and (T2) hold, via Remark rem:reduction of the paper; so
Question q:lower has a positive answer); Corollary 7.2 (for purely atomic integrable laws, each of (T1), (T2) holds iff E e^{tω⁺} < ∞ for some t > 0).
Mechanism: zigzag detour families over chords of the step profile, disjoint for heights ≡ mod 3, at least c(β)n long chords regardless of the number of
turns, each family losing with probability ≤ e⁻¹ given the weights on π (Markov on the truncated deficit); a per-path rate e^{−c(β)n} independent of κ.
- Hostile audit B (bc-ff49fd5f…, `audit_hostile_B.md`, md5 969fbf1b…), finished 13:38 PT: overall **VALID** (five cosmetic wording fixes). Lemmas 2.1,
  2.2, 2.4, 2.6 VALID (exhaustive machine check; the mod-3 restriction is needed); Lemmas 3.1, 3.2, 4.1 VALID; Theorems 5.1, 6.1 VALID (the per-path
  rate is fixed before κ, so the union bound closes); Corollaries 7.1, 7.2 VALID (Remark rem:reduction checked line by line: moments enter the paper's
  proof of Theorem A only through cor:turns, and for (T1) through prop:mu). Constants astronomically small (κ ≈ 2·10⁻⁹) but positive. Novelty: (M),
  (M′) and the answer to q:lower NEW AS FAR AS WE CAN TELL (closest: Nakajima's first-passage theorem, almost sure only, different model and method).
  Still open: E ω⁻ = ∞; laws mixing atoms with a continuous part.
- Blind reconstruction B, level 1 (bc-75dc9b60…, `blind_reconstruction_B.md`, md5 ff77526d…), finished 13:39 PT: H1 (= (M)), H2 (= (M′)), H3 (the
  consequence (T1), (T2) via Remark rem:reduction) all **VALID**, by an independent route (excursions of the ±1 walk at heights in 4ℤ, max-of-two zigzag
  detours that beat the replaced portion with probability ≥ ½ unless it is upper-heavy, using only the weak law; a laminar-family bound).

## Coordinator's verdict, second pass (2026-12-08 13:40 PT)
**VERIFIED (hostile audit B + blind reconstruction B):** Lemma (M), (M′), Corollaries 7.1 and 7.2. Hence, for purely atomic non-degenerate laws with
E|ω₀| < ∞, the DKNPS conclusions (T1) (point-to-anywhere) and (T2) (point-to-point) hold if and only if E e^{tω₀⁺} < ∞ for some t > 0; the lower tail
needs only integrability (sub-question (C) of NOTE answered: the lower exponential moment is not needed).
**N211 SOLVED** as recorded ("countable value sets and unbounded weights": the DKNPS argument extends to countable value sets and unbounded weights
exactly under an exponential upper tail, for integrable weights; necessity from the first pass's Proposition B). Refinements not covered: a
non-integrable lower tail (E ω⁻ = ∞) and laws with a continuous part (for which ties, hence bifurcations, may have probability zero). Next: version 2
of `paper/lpp-weights/` (v1 = commit 724d6d11).

**Addendum (2026-12-31, 06:35 PT).** The two refinements named above (E ω⁻ = ∞; laws with a continuous part) are settled in `targets/lpp-weights-2`, for every non-degenerate law. Proofs in the appendix of the sheet N211. Nothing above is changed.

**Addendum (2026-12-31, 06:54 PT).** Without the exponential rate: with probability tending to 1 there are exponentially many maximal paths for every law with an atom and ∫₀^∞ P(ω₀ > s)^{1/d} ds < ∞ (`targets/lpp-weights-2`, part C). Proof in the appendix of the sheet N211.
