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
