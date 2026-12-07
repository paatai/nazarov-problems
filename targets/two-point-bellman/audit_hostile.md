# Hostile audit (with literature duty) — two-point-bellman (N209 = P120-Q4)

Auditor: hostile auditor, first pass, 2026-12-07. Version audited: `constructor_A.md` §§0–11 and `NOTE.md` as of
2026-12-07 (claims TP0–TP8), scripts in `code_A/`. Audit code: `code_audit/`.

Status: IN PROGRESS (interim save). Mathematical checks of Lemmas 1–3 and Theorems A–D done (see §3 notes below);
literature search and BELP-normalization check pending.

## Interim notes (to be expanded)
- Reruns: `l1_split_tree.py`, `l1_certificate.py`, `cube_checks.py` reproduce the stored `.out` files exactly (diff empty).
- `code_audit/exact_checks.py`: Theorem D tree value is exactly 13/4 − 2Λ for (m,k) = (4,2) (sympy, node by node), and
  matches (m−1)(1−2^{−k}) + 1 − Λ√m for 5 other (m,k); Theorem B values 0 (cube, f = 1{x1=x2=1}) and 1/16 (dyadic
  g = 1_[0,1/4)) exact; TP6 ∫S(g*) = cos 15° exact; Theorem A(ii) N²-coefficient 21/2048 exact.
- `code_audit/cube_numerics.py`: Theorem A(i) never violated (sup of (LHS − F_A)/E f² = −0.136 for n ≤ 7); random relaxed
  pairs never violate E M(f,|G|) ≤ M(E f, E G_0) for M = x² − y² and M = Re(x+iy)^{3/2}; concatenation constraints hold
  to 1e−15.
- `code_audit/cert_forward.py`: forward propagation reproduces the §8(3a) chain values (ratio 1.2756343718499924).
