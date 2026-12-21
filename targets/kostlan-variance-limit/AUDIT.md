Curated by Paata Ivanisvili

# Audit record — target `kostlan-variance-limit` (N094: the limit of n^{−m/2} Var N for Kostlan's ensemble)

## Constructor A (bc-2dba8c15; eighth pass, rank 5; final 2026-12-21 06:47 PT)
`constructor_A.md` (md5 1d47310c…, 676 lines; no code). STATUS: PARTIAL.

**Claims:**
- Theorem A: lim n^{−m/2} Var N(f_n) = 2|𝕊^m| σ²_BF(m) for every m ≥ 2. σ²_BF(m) is the Bargmann–Fock constant of
  Beliaev–McAuley–Muirhead (Theorem 1.2), which equals McAuley's (arXiv:2601.04002 v2, Theorem 2.3(1)).
- Corollary A.1: the limit is positive (BMM24 Theorem 1.3), which gives a second proof of item (1)(b) with the constant identified.
- Corollary A.2: the same limit holds for nodal domains.
- Corollary A.3: for the ℝP^m count, n^{−m/2} Var → vol(ℝP^m)σ²_BF for m = 2 (all n) and for odd n (all m).
- Proposition C:
  - (a) N(𝕊^m) = 2N(ℝP^m) − N_self;
  - (b) N_self = 1 for odd n, and N_self = n mod 2 for m = 2;
  - (c) for m ≥ 3 and even n ≥ 4, P(N_self ≥ 2) > 0, which refutes the planner's claim. This agrees with K3 of
    `targets/algebraic-variance/`, found independently.
- Theorem B (the CLT, normalization n^{m/4}): NOT proved. The missing lemma is a stratified BV structure for block counts on
  coefficient space.

**Route:** the variance identity of `targets/kostlan-variance/` is rewritten as a signed two-point Kac–Rice integral whose weights
are the jumps at the two singular points. On a good event, a jump is twice the jump of a local count in a ball of fixed radius; the
factor 2 is the antipodal copy. The Palm local fields converge to Palm Bargmann–Fock fields, and the uniform two-point bounds give
dominated convergence. The good event has probability → 1 because a Palm Bargmann–Fock field has at most one unbounded nodal
component. This is Severo's uniqueness theorem (IMRN 2023, Corollary 1.2), transferred by Cameron–Martin (his Lemma 2.4) and a
flow-stability argument. No finite-range approximation is used.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (§12).
- The proposed sheet text is in §13. It also proposes N094 item (4), as do `trig-variance-lower` and `algebraic-variance`;
  items are numbered in the order they are verified.

**Checks launched 06:52 PT:**
- hostile audit A (bc-4e816bf1), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-8d69c466), level 1, from `blind_statements_A.md` (claims H1–H5).

## Blind reconstruction A (bc-8d69c466; level 1; finished 07:40 PT)
`blind_reconstruction_A.md` (md5 86a76716…, 506 lines); code in `code_blind_A/` (`check_factor2.py`, `check_bf3d.py`, `check_s3.py` and
small outputs). The reading record heads the file; no forbidden file was opened.

**Verdicts:**
- H1 (n^{−m/2} Var N(f_n) → 2|𝕊^m|σ²_BF(m), every m ≥ 2): VALID, with its own proof on top of verified and published inputs:
  - a signed version of the verified two-point formula, folded by rotations and the antipodal map;
  - an n-independent integrable majorant built from verified lemmas of `targets/kostlan-variance/`;
  - the pointwise limit of the integrand through a Skorokhod coupling of the two-point Palm fields;
  - localization of the jump: an antipodal doubling lemma, and the identification of the sphere jump with twice the stable pivotal sign
    of the Bargmann–Fock Palm field ([BMM25]);
  - its own Palm transfer lemma, carrying Severo's uniqueness (m ≥ 3) and Beffara–Gayet/Alexander non-percolation (m = 2) from the
    Bargmann–Fock field to the two-point Palm field;
  - identification with [BMM25, Theorem 3], with the factor ¼·2·4 = 2 and the box and counting conventions rechecked.
- H2 (the limit is positive; the same limit for nodal domains): VALID, from H1, [BMM24, Theorem 1.3] and the verified N + 1 count of nodal
  domains.
- H3 (the ℝP^m limit vol(ℝP^m)σ²_BF for m = 2 and every n, and for odd n and every m): VALID, from H1 and H4(a)–(b).
- H4(a) N(𝕊^m) = 2N(ℝP^m) − N_self: VALID. H4(b) (N_self = 1 for odd n; N_self = 0 for m = 2 and even n): VALID, with its own proofs
  (an involution of the dual tree; Schoenflies and Brouwer). H4(c) (m ≥ 3, even n ≥ 4: P(N_self ≥ 2) > 0): VALID, by an explicit form
  with two self-antipodal components S¹ × S^{m−2}.
- H5: NEW AS FAR AS WE CAN TELL (about 12 arXiv queries; the citers of BMM24 and BMM25 screened). No exact variance asymptotics for
  component counts of a spherical or projective ensemble were found.

**Numerics (evidence only):** on 𝕊², Var N/n = 0.372 ± 0.014 (n = 24) and 0.369 ± 0.014 (n = 48), against the predicted 8πσ²_BF(2) ≈
0.36–0.38 from Bargmann–Fock boxes; the factors 4π and 16π are excluded. On 𝕊³ the factor-2 constant fits to about 20%.

**Weak points it lists:**
- the Palm transfer lemma is its own argument and carries H1 (a polynomial lower bound at infinity for the conditioned field, a flow
  homeomorphism on non-compact zero sets, a Fubini step, the flow near the boundary sphere and the index-1 case analysis);
- the Morse-chart and annulus-isotopy steps of its pivotal-sign lemma are standard but not written in full;
- the identification of the jump with the difference of component counts depends on the box convention and on local versus global
  perturbations giving the same jump;
- the Skorokhod coupling through chart restrictions, and the non-degeneracy of the Palm law;
- the majorant is a rearrangement of verified lemmas, which should be checked.

**Verdict:** waits for hostile audit A (bc-4e816bf1).
