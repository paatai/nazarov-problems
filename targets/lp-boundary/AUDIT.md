# AUDIT — target lp-boundary (P142-Q2) — partial results

Claims (constructor_A.md):
- T1: p = 2, E τ_2(ε) ≤ 2n Tr(𝒢)⌈log₂(1/ε)⌉ ≤ 2n⁴⌈log₂(1/ε)⌉ (𝒢 = Green function of the walk killed on B, n = |I|), with no
  dependence on |B|.
- C1: any p > 1, every interior vertex of degree ≤ 2 in G, E τ_p(ε) ≤ 2n³⌈log₂(1/ε)⌉.
- T2: p ≥ 2, interior-only bound E τ_p(ε) ≤ 2nH_n + C_p F_*(n,p,D)^{-1} log(2n/ε), uniform in B.
- T3: per-scale reduction of ANP's conjecture to the missing lemma ML.
- T4: p ≥ 2, constant boundary data, no log n when D = O(1).
- Prop. L: cycle with one pinned vertex, E τ_p(ε) ≥ (n³/13) log(1/(2ε)) − 1, so for p ≥ 3 the conjectured form is sharp in n and ε on
  ANP's extremal family.

## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 ~03:55 PT. File: `blind_reconstruction.md` (Phase 1 written before any target file was
  opened).
- T1 **VALID** (independent proof: potential Σ_v 𝒢(v,v)u(v), preserved superharmonicity, halving).
- C1 **VALID** with the hypothesis as the constructor states it (total degree ≤ 2). Wording fix, applied in NOTE.md: the paraphrase
  "≤ 2 interior neighbours" makes the claim false for p ∈ (1,2) (K_4 with two boundary vertices, p = 1.5, ε = 10⁻³: the fastest update
  order needs 506 steps against the claimed bound 160).
- Prop. L **VALID** (independent proof with constant ≈ 0.147 instead of 1/13; the constructor's different proof also checks; ε ≤ 1/2
  suffices).
- T3 **VALID**.
- T2, T4 **INCONCLUSIVE** — no error found in the written proofs, but both rest on GPZ Prop. 3.9 (λ ≥ Φ_B/|I|) and the inequalities (U),
  (Br) of the unrefereed preprint arXiv:2512.05424v2 (Gan–Peres–Zuo), which were not re-derived.

## Hostile audit (+ literature vs Gan–Peres–Zuo)
- Agent: fresh subagent, launched 2026-12-06 ~03:55 PT. File: `audit_hostile.md` (audited constructor_A.md at commit 2994394;
  independent simulations in /tmp).
- T1 **VALID**, NEW (incremental: the mechanism is known; what is new is the Green weighting 𝒢(v,v), which makes the bound |B|-free).
- C1 **VALID**, NEW (minor; immediate from T1; also holds for ANP's p = ∞ dynamics with boundary, improving ANP Thm 1.7(b) there).
- Prop. L **VALID**, NEW in this literature (Wilson-type second-moment method); vacuous for n ≤ 32 (F4).
- T2 **VALID**, NEW as a statement (GPZ explicitly decline an |I|-only bound); the proof is GPZ's plus a new warm-up lemma (Lemma 3.1);
  the auditor checked in the GPZ source that GPZ Prop. 3.9 gives λ_D ≥ Φ_B/|I| (only interior vertices are ordered).
- T4 **VALID**, NEW. T3 **VALID** (known technique: dyadic restart); ML open and correctly tagged.
- Required minor edits (no statement changes): F1 the code_A "lollipop" has two boundary vertices and never probes n⁴ — rename, and add
  the single-boundary lollipop (measured E T(ε) / bound = 0.33–0.35); F2 cite Elboim–Peres–Peretz (Random Structures Algorithms 65 (2024),
  arXiv:2209.05764), Thm 2.1(b)/1.2(i), and note that GPZ's own scheme gives a log-free p = 2 bound with constant Σ deg v (grows with
  |∂E|); F4 Prop. L needs n ≥ 33 (ε ≤ 1/4 never used); F5 for 1 < p < 2 cite GPZ Thm 1.2(a) in T3 (finiteness not needed); F6 notation ψ.
- New one-line corollaries proposed by the auditor (F3; not yet blind-checked): (a) Tr 𝒢 ≤ 2n²D, hence E τ_2(ε) ≤ 4n³D⌈log₂(1/ε)⌉ —
  removes the logarithm from GPZ Thm 1.3(b) at p = 2 (the question of GPZ Remark 5.6), sharp in (n, D) at fixed ε; (b) Tr 𝒢 ≤ 2|E|Diam(G),
  hence E τ_2(ε) ≤ 4|I||E|Diam(G)⌈log₂(1/ε)⌉ (log-free form of the bound in GPZ Question 6.2).

## Conclusion (2026-12-06 04:31 PT)
- **Verified (passed hostile audit and blind reconstruction):** T1, C1 (hypothesis: every interior vertex has degree ≤ 2 in G), Prop. L
  (n ≥ 33), T3. Consequences: at p = 2, E τ_2(ε) ≤ 2n⁴⌈log₂(1/ε)⌉ with no dependence on |B| and no log n; on ANP's p ≥ 3 extremal family
  E τ_p(ε) ≍ n³ log(1/ε), so the conjectured form C_p n^{β_p} log(1/ε) is sharp in both n and ε for p ≥ 3.
- **Hostile VALID, blind INCONCLUSIVE:** T2, T4 (they use GPZ Prop. 3.9 and the inequalities (U), (Br) of the unrefereed GPZ preprint).
  Level-2 blind reconstruction launched (must re-derive those inputs), together with a blind check of the corollaries F3(a)(b).
- The conjecture (S1) itself remains open (missing lemma ML).

## Blind reconstruction of T2, T4 (level 2) and of the corollaries F3(a), F3(b) (level 1)
- Agent: fresh subagent, launched 2026-12-06 04:32 PT; file `blind_reconstruction_2.md`. GPZ's proofs were not read before Phase 1.
- T2 **VALID** (level 2): every input re-derived, including (U) and (Br) with explicit constants (the |y|^{p−2} form is correct; the |x| form is
  equivalent) and the Cheeger-type inequality with factor 1/|I|. T4 **VALID** (level 2).
- F3(a) **VALID**: Tr 𝒢 ≤ 2n²D, hence E τ_2(ε) ≤ 4n³D⌈log₂(1/ε)⌉; this removes log N from GPZ Thm 1.3(b) at p = 2 (settling GPZ Remark 5.6
  there) and is sharp in (n, D) at fixed ε. F3(b) **VALID**: E τ_2(ε) ≤ 4|I||E|Diam(G)⌈log₂(1/ε)⌉ (log-free form of the GPZ Question 6.2 display,
  constant 4 instead of 8); GPZ Question 6.2 itself (p > 2) stays open.
- Wording fix: in constructor_A.md §0 item 1 the bound called "Thm 1.3(b) at p = 2" is GPZ Thm 1.2(b); removing the log from Thm 1.3(b) needs
  F3(a). Optional sharpenings (not used): warm-up 4p|E_I|; nH_n instead of 2nH_n in T2.

## Conclusion (all claims), 2026-12-06 05:37 PT
T1, C1, Prop. L, T2, T3, T4, F3(a), F3(b): hostile + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**. ANP's conjecture
(S1) remains open (missing lemma ML).
