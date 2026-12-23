# AUDIT — bm-energy-real-variable (P038-Q2 / N151)

Question (Mashreghi–Nazarov–Havin, St. Petersburg Math. J. 17 (2006), §3.4, p. 730): a real-variable (Hilbert-transform) proof of the Beurling–Malliavin
energy theorem. STILL OPEN (`NOTE.md`, openness re-check 2026-12-08: nothing newer than 2026-11-26).

## Claims under audit (constructor A, resumed run finished 2026-12-08 15:12 PT; `constructor_A.md`, md5 6711689d32fbf069e97b87595ee533f7)
The first run of constructor A (bc-ae712ec8…) hit its time limit at 14:00 PT without writing a file; the same agent was resumed with a checkpointed brief.
- Lemma 1 (local Nazarov lemma without regularity; modulo the geometric Lemma 3 of Vasilyev 2024), Lemma 2 (global criterion: the Nazarov cost).
- **Theorem A** [proved]: if Ω ≥ 0, Ω ∈ L¹(P) ∩ L^∞_loc and Ω ∈ V_β^→ (a one-sided Hölder class on dyadic blocks, strictly larger than Vasilyev's V_β),
  then N_δ(Ω) < ∞ for every δ, so ω = e^{−Ω} is fully admissible; the class contains continuous finite-energy Ω outside Lipschitz and every V_β.
- Lemma N (Poisson upper bound for majorants with upper-Lipschitz Hilbert transform), **Proposition B** [proved]: there is Ω with L(Ω) < ∞ and
  E(Ω/x) < ∞ admitting no majorant Ω₁ ≥ Ω − C in L¹(P) with (hΩ₁)′ bounded above — the two-step method of Mashreghi–Nazarov–Havin and Vasilyev cannot
  prove the energy theorem.
- Theorem 1′ (quantized admissibility test: phase in Lip + πℤ; a verbatim modification of MNH §§1.9–1.13), **Theorem D** [proved]: log-spike
  superpositions — finite-energy weights beyond every non-quantized majorant (including Proposition B's) — are handled by real-variable means.
- §8: the missing lemma (QN) (for every η there are Ω₁ ≥ P_ε*Ω − C in L¹(P) and Lipschitz g with ‖g′‖ ≤ η such that hΩ₁ − g ∈ πℤ) implies the
  p = ∞ theorem; the converse rests on MNH §3.5.4 (not re-verified). **Proposition F** [proved]: a first local form of (QN) with absolute constants is
  false; a corrected form is conjectured.
Launched 15:15 PT: hostile audit (bc-0b0ce3cc…, `audit_hostile.md`) and blind reconstruction, level 1 (bc-0f276f63…, `blind_reconstruction.md`;
H1 = Theorem A, H2 = Proposition B).
- Hostile audit (bc-0b0ce3cc…, `audit_hostile.md`), finished 15:52 PT: nothing invalid; overall PASS WITH FIXES. **Theorem A** valid (V_β ⊊ V_β^→ confirmed
  by examples E1, E2) but KNOWN IN SUBSTANCE (E1, E2 lie under L¹(P) Lipschitz tents; a one-sided envelope reduces the theorem to the classical BM1
  (β = 1) or to Vasilyev (β < 1)); **Proposition B** valid, NEW AS FAR AS WE CAN TELL (the closest known obstruction, Belov–Havin / MNH §1.18, is
  different); **Theorem 1′** valid, KNOWN (a corollary of Baranov–Havin, Funct. Anal. Appl. 2006, Theorems 1.2 and 1.4); **Theorem D** and Example C VALID
  WITH FIXES (minor), new, modest; **Proposition F** valid, new (internal interest); Theorem R (i) valid, (ii) valid via Baranov–Havin Thm 1.2 (a restatement
  of that criterion); Lemmas 1, N valid, Lemma 2 VALID WITH FIXES (minor). Fixes: present Theorem A as a known-in-substance variant; the §8 example
  (h_j = 1, L_j = j²) is wrong (the smoothed peak is ≈ 2^j ln2/j = o(2^j); confirmed numerically) → h_j = 1, L_j = j/2 at j = 2^m only; credit
  Baranov–Havin for Theorem 1′ and R(ii); minor wording (#N(a) ≤ 11; the cell system in Lemma 1 is finite). Not checked against source: the
  Havin–Mashreghi papers themselves.
- Blind reconstruction, level 1 (bc-0f276f63…, `blind_reconstruction.md`), finished 15:54 PT. H1 as posed by the coordinator (one-sided Hölder inside
  half-open blocks only) is **INVALID** — spikes of height 4^j/j² at the left ends of the blocks are monotone on each block (κ_j = 0), have finite
  logarithmic integral, and by Borichev's lemma force ∫log|f| dP = −∞, so ω is not admissible for any σ. With the condition extended across each block's
  left endpoint (automatic for continuous Ω) — which is exactly constructor A's definition (A1), x ∈ J_j, y ∈ J_j ∪ J_j⁺ — H1 is **VALID**: a one-sided
  shadow majorant is blockwise Hölder with at most 12 times the mass (Vitali), then the Nazarov–Vasilyev construction and MNH Theorem 1. The continuous
  example has a Lipschitz majorant, so it adds no new case of the energy theorem. H2 (Proposition B) **VALID**: Lemma N gives Ω₁ ≤ P_y*Ω₁ + C₁y when
  (hΩ₁)′ ≤ C₁, so a spike of height H at 2^j costs the majorant ≳ H²/4^j; the spikes 2^j·min(1, j^{−2}log₊(1/|x − 2^j|)) have finite energy while these
  costs sum to infinity.

## Coordinator's verdict (15:54 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Proposition B** — there are weights ω = e^{−Ω} with Ω ∈ L¹(P) of finite energy (and finite
logarithmic integral) admitting no majorant Ω₁ ≥ Ω − C in L¹(P) with (hΩ₁)′ bounded above; hence the two-step real-variable method of
Mashreghi–Nazarov–Havin and Vasilyev (a majorant with Lipschitz Hilbert transform, then MNH Theorem 1) cannot prove the Beurling–Malliavin energy theorem.
NEW AS FAR AS WE CAN TELL. **Theorem A** (one-sided class V_β^→ ⊋ V_β gives full admissibility) — verified, KNOWN IN SUBSTANCE (reduces to BM1 /
Vasilyev by a one-sided envelope). **Hostile only:** Theorem 1′ (known: Baranov–Havin 2006), Theorem D (quantized test for log-spike weights; new,
modest; minor fixes), Proposition F, Theorem R; the §8 example as written is wrong (corrected by the hostile audit). **N151 PARTIAL (modest,
negative)** in the repository; the question (a real-variable proof of the energy theorem) remains open; the missing lemma (QN) is identified. (22 December 2026: solved, see `../beurling-malliavin-real-variable/AUDIT.md`.)
