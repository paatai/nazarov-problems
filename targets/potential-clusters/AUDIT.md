Curated by Paata Ivanisvili

# Audit record — target `potential-clusters` (N092 reading (i) for a potential, and N095(b))

## Constructor A (bc-34c8adcb; tenth pass, rank 1; final 2026-12-21 08:55 PT)
`constructor_A.md` (md5 17b46b24…, 1067 lines); code in `code_A/` (`cluster_numerics.py`, `jet_rank.py`, their outputs; 188 kB).
STATUS: PROVED for Theorem 1(a), 1(b) and the nodal-domain version; the stretch (c) (upper tail) failed.

**Setting:** the round unit sphere, V ∈ C^∞(S²) real, P_V = −Δ + V. For n > ‖V‖_∞ the n-th cluster of P_V has exactly 2n + 1
eigenvalues, each within ‖V‖_∞ of n(n + 1); H_n^V is their span and f_n^V its Gaussian element. a is the Nazarov–Sodin constant of
random spherical harmonics (NS09). This is the source's own potential version of the question.

**Claims:**
- K1–K5: the cluster structure, ‖Π_n^V − Π_n‖ ≤ ‖V‖_∞/n, degree localisation, a C^r kernel comparison uniform on S² × S² (relative
  error O(1/n)), and the local limit J_0 at rate O(1/n), uniformly over base points and frames.
- Theorem 1(a): E|N(f_n^V)/n² − a| → 0 (NS16 Theorem 3 with tameness checked in every C² chart; NS09 only to identify a).
- Theorem 1(b): P{N(f_n^V) < (a − ε)n²} ≤ e^{−cn}.
  - First proof: stable counts in about n² cells, a Plancherel–Pólya inequality on H_n^V, reverse Markov and Gaussian isoperimetry,
    with the deterministic lemmas of the verified `targets/trig-lower-tail/blind_reconstruction_A.md`.
  - Second proof: the proof of NS09 Lemma 4.1 read for sup-norm-small perturbations, plus a coupling f_n^V = η + h with η a spherical
    harmonic of degree n and sup|h| of relative size n^{−1/2}.
- Nodal domains: almost surely #domains = N + 1 for large n, so (a) and (b) hold for nodal domains.
- Remark 4.8: round-sphere degree windows of width o(n), at speed equal to the dimension.
- Not obtained: the upper tail (c). The NS09 upper half needs its Claims 2.3–2.4 (Bézout, Faber–Krahn), unavailable on H_n^V;
  (c) is proved only under a stated missing lemma (ML).

**Other notes:**
- Literature, by the constructor: (a) known in substance (NS16 plus kernel convergence, also via the Weinstein–Guillemin conjugation)
  but not in print for any potential; (b) not in print, but a short consequence of NS09's proof plus a coupling, so no new method.
- If verified, this answers reading (i) of N092 for a potential, which the sheet lists as not found in print (second check of 08:45 PT).
  The separate target `bandlimited-lower-tail` (under audit) covers growing windows on any metric.
- The proposed sheet texts are §9 (N092 and N095). The constructor's attack list is §8.

**Launched 08:59 PT:**
- hostile audit A: bc-8929971a;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims P1–P7): bc-38f772df.

## Blind reconstruction A (bc-38f772df; level 1; final 2026-12-21 09:35 PT)
`blind_reconstruction_A.md` (md5 7f8d670e…, 582 lines) and `code_blind_A/` (clusters_check.py, results.txt). Read only the brief,
ROLES.md, the N092 and N095 sheets and the verified `targets/trig-lower-tail/blind_reconstruction_A.md`.
- P1 VALID (min-max: |μ_j − λ_j| ≤ ‖V‖_∞). P2 VALID (Riesz projections, ‖Q − P‖ ≤ v_∞/(n − v_∞); C^r kernel comparison
  O(n^{a+b}) against n^{1+a+b}; Mehler–Heine in C^r). P3 VALID (tameness in every C² chart, NS16 Theorem 3; a = 4πν_RPW via NS09).
- P4 VALID (own proof: truncated stable counts on geodesic squares of side T/n, local L²→sup lemma, reverse Markov, Gaussian
  isoperimetry in ℝ^{2n+1}). P5 VALID (Sard and Alexander duality: #domains = N + 1). P6 VALID (degree windows).
- P7 VALID as far as searched, WITH A CAVEAT: nothing found for V ≢ 0, nor P4 for any non-round metric; but for non-round Zoll
  metrics on S² the analogue of P3 follows directly from Canzani–Galkowski–Keeler (arXiv:2211.09644, J. Spectr. Theory 15 (2025)
  995–1044, Theorem 2 and Corollary 1.2 with N = 1; every Zoll S² is SC_T) plus NS16 Theorem 3, and CGK point to this in words
  after (1.17). So "or any non-round metric" must not be claimed for the law of large numbers. The citation-index search was
  rate-limited and the zbMATH API failed.
- Upper tail: not claimed, not proved (NS09 Claims 2.3–2.4 fail on H_n^V); consistent with the constructor.
- Numerics (V = x₃ + x₁x₂, n = 8, 16, 24): 2n + 1 eigenvalues in the window; ‖Q − P‖ ≈ 0.34/n; kernel → J₀ at rate ≈ 1/n.
- The CGK finding was sent to the auditor at 09:38 PT as a literature note (no proof content).

## Hostile audit A (bc-8929971a; final 2026-12-21 09:57 PT)
`audit_hostile_A.md` (md5 6a33caeb…, 726 lines) and `code_audit_A/` (`indep_checks.py`, `indep_nodal.py` and their outputs; two
non-polynomial potentials, negative controls RAND, DEG+1, BIG; an independent nodal counter). Constructor file unchanged during the
audit (md5 17b46b24…).

**VALID WITH FIXES.** Every claim marked [proved] holds: K1–K5, Theorem 1(a), Theorem 1(b) by both proofs, the nodal-domain count,
Remarks 4.8, 6.3, 6.4; (c) correctly reported as failed; C′ checked as a sketch. Code reproduced digit for digit.
- F1–F9 are textual: NS16 section numbers; "V ≠ 0" → "non-constant V"; rotation-field words in the kernel comparison and the
  invertible Σ = Π_nΠ_n^VΠ_n|_{H_n}; "no lower-tail bound at any speed" restricted to bounds with a rate for single clusters
  (Sarnak–Wigman's convergence in probability, arithmetic random waves); bibitems Wei77, Gui81; the N092 Answer box (reading (i)
  is known in substance for Zoll clusters via CGK25 + NS16); three misdescribed sources; credit wording (F8); and the sheet text
  rebased on commit 2bfe4313 (items (19), (20)) — §6.
- Literature: (a) new as a written statement for non-constant V but known in substance (NS16 Theorem 3 + the kernel limit, also
  via the Weinstein–Guillemin averaging); (b) new as far as we can tell, no new method. (19) does not contain (b) (single clusters
  are windows of bounded width), and Remark 4.8 is a special case of (19), so it stays off the sheets.
- Optional: R1 (keep the global kernel comparison in the statement), R2 (optimality of speed n open for non-constant V), R3–R7,
  R8 (three coordinator sentences in N092's Previous results).

## Coordinator verdict (10:00 PT)
**VERIFIED.** Hostile audit A: VALID WITH FIXES (F1–F9, all textual). Blind A: P1–P6 VALID by its own proofs, P7 (novelty) VALID
with the Zoll caveat, which the audit adopted (F7). Recorded with the audit's §6 text:
- N095 item (21) (after (20)), the Answer sentence, the proof in brief, the credit, the Still-open clause, the audit record, and
  bibitems Wei77 and Gui81; one sentence on the blind's proof added to the proof notes.
- N092: header, *Our progress* (the merged quote; items (1)–(4) for single clusters, numbered by the coordinator), credit, audit
  records, and bibitems Wei77, Gui81, CGK25.
- R8 applied to N092's Previous results: the Zoll caveat in "Why UNCLEAR", the CGK25 sentence after the Canzani–Hanin
  discussion, and "beyond exact eigenspaces (spherical harmonics, arithmetic random waves on flat tori)" with bibitem Roz.
- N092 stays half (already half since 09:50 PT); N095 stays half.
TARGET CLOSED.
