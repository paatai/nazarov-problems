Curated by Paata Ivanisvili

# N049, hostile audit A of `constructor_A.md` (Part 1: Propositions B, B', B'')

DRAFT, saved early (Monday 21 December 2026, 21:45 PT). Work in progress; the final version replaces this text.

Version audited: `constructor_A.md`, md5 `0c5eb61fa8dd79b01fb6e8008470afc0`.

Preliminary findings:
- Lemma 1 and Proposition B: checked line by line, no error found so far.
- Lemma 2 and Proposition B': checked line by line, no error found so far.
- Proposition B'': **gap**. The Cotlar step uses `int beta_R T(f 1_{2R}) = int f 1_{2R} T* beta_R` for `f in L^p`, `beta_R in L^q`,
  `1/p+1/q > 1`, `T` bounded on `L^2` with an unbounded standard kernel. This identity is false in general (explicit example, `code_audit_A/duality_gap.py`).
