# Code for version 3 of the paper

These scripts reproduce every computer-assisted constant of Section 5 of `main.tex` and the numerical evidence of
Section 6.4 and Remark 6.5. Statement numbers refer to the compiled version 3 (27 pp.).

## Requirements and commands

Python 3 with mpmath, sympy, numpy and scipy. They were last run with Python 3.12.3, mpmath 1.3.0, sympy 1.14.0,
numpy 2.5.5 and scipy 1.18.1. Run each command from this folder. Each script takes at most about 3 s.

```
python3 constants_c4.py                          # writes constants_c4_output.txt        (lambda_0 = 2/5)
python3 constants_c4.py 0.01 0.5 _lam05          # writes constants_c4_lam05_output.txt  (lambda_0 = 1/2)
python3 chain_interval.py                        # writes chain_interval_output.txt
python3 identity_symbolic.py > identity_symbolic_output.txt
python3 xi_fd_check.py                           # writes xi_fd_check_output.txt
python3 xi_sampling_check.py                     # writes xi_sampling_check_output.txt
python3 numerics_c4.py                           # writes numerics_c4_output.txt (imports nb.py)
python3 test_radon.py > test_radon_output.txt    # imports geom.py
```

On 2026-12-09 every script was rerun from a copy of this folder in /tmp. Each output was byte-identical to the
recorded file, and both interval scripts ended without a failed assertion (`chain_interval.py` prints "all checks
passed").

## What each file does

| File | Output | Paper | Role |
|---|---|---|---|
| `constants_c4.py` | `constants_c4_output.txt`, `constants_c4_lam05_output.txt` | Lemma 5.8 (ξ₁, ξ₂, ξ₃) | proof: interval enclosure of the suprema; its other lines are a floating-point cross-check |
| `chain_interval.py` | `chain_interval_output.txt` | Table 1; Lemmas 5.6, 5.7, 5.9, 5.11; Propositions 5.10, 5.12; Lemma 5.13 (C₄, C₉); §5.8; Remark 6.2(i) | proof: every other constant and inequality, in intervals |
| `identity_symbolic.py` | `identity_symbolic_output.txt` | Lemma 5.5 | check of the proof's steps (sympy); not used |
| `xi_fd_check.py` | `xi_fd_check_output.txt` | after Lemma 5.8 | check: finite differences of Ξ; not used |
| `xi_sampling_check.py` | `xi_sampling_check_output.txt` | after Lemma 5.8 | check: 2·10⁵ random points of the box; not used |
| `numerics_c4.py`, `nb.py` | `numerics_c4_output.txt` | §6.4 (N1), Remark 6.5 (N2, N3) | numerical evidence only |
| `test_radon.py`, `geom.py` | `test_radon_output.txt` | §6.4 (the Radon body of Example 4.5) | numerical evidence only; unchanged since version 1 |
| `constants_local.py` | `constants_local_output.txt` | none in version 3 | the constants of the version-2 C⁹ proof (now Remark 6.2(i)); kept for the record |

## The interval arithmetic

Both interval scripts use the `iv` context of mpmath, which rounds outward.

- `constants_c4.py` (30 digits) works as described in the proof of Lemma 5.8.
  - The chord-angle range [arccos C₊, π − arccos C₊] is widened outward by 10⁻¹² and cut into 400 cells of equal length.
  - On each cell the coefficient, or the partial derivative of G, is evaluated with P, P₁ and P₂ ranging over their whole
    intervals.
  - The largest absolute endpoint is taken and multiplied by 1 + 10⁻¹².
- `chain_interval.py` (40 digits) starts from ξ₁, ξ₂ and ξ₃ rounded up (3.3954, 5.5007, 100.87 for λ₀ = 2/5; 5.0453,
  8.3880, 214.65 for λ₀ = 1/2).
  - It evaluates every formula of Sections 5.2–5.8, and the constants C₄, C₉ by (5.6) with the Bell-polynomial
    recurrence.
  - arccos and arcsin are evaluated at the endpoints in 60-digit arithmetic and widened by 10⁻³⁵.
  - Every decision uses the safe endpoint.
  - The last block prints Table 1, with upper bounds rounded up and lower bounds rounded down.
- The quoted values that are checked are C_A ≤ 189.3 and 310.1, c₀′ = 0.026 and 0.02173, C₄ = 357.6,
  C₉ = 1.739·10⁸ and γ = 2·10⁻⁶/C₉ ≥ 1.15·10⁻¹⁴, and Γ, γ of Theorem 1.5(a)–(c).
- C₅ ≤ 1393.89 at s = 2.742 is printed for the record. It is not quoted in the paper.

## Provenance and changes

The sources are in `targets/flotation-homothety/` (third pass).

- `constants_c4.py` is `code_C/constants_C.py` with these changes:
  - the α-range is widened outward by 10⁻¹², as the hostile audit asked (fix m7);
  - an added line gives the λ-bound with (1 + Γ)/(1 − Γ), as in the proof of Theorem 1.5(b) (m13);
  - an added line gives C₅ at s = 2.742 (m2);
  - the γ₅ line is relabelled: γ₅ = γ₄ by monotonicity of the norms, and the other two numbers are weaker routes (m3);
  - the output file names are changed.
  The printed numbers did not change.
- `chain_interval.py` is adapted from the hostile audit's `code_hostile_C/hostile_chain.py` and from part (1) of
  `code_hostile_C/hostile_normalise.py`.
  - It uses the paper's quoted values (m1: C_A ≤ 310.1 and c₀′ = 0.02173 for λ₀ = 1/2) and the paper's names.
  - It adds interval computations of C₄, C₉ and C₅, and the Table 1 block.
  - It omits the parts on statements that are not in the paper (Proposition C, Γ₅, γ₅′).
- `identity_symbolic.py` is `code_C/lemmaI_symbolic.py`, unchanged.
- `xi_fd_check.py`, `xi_sampling_check.py` and `numerics_c4.py` are the files of the same names in `code_C/` (the last
  is `numerics_C.py` there). Only the output file names are changed, and in `numerics_c4.py` the import path: it imports
  `nb.py` from this folder. `nb.py` is `code_B/nb.py`, unchanged.
- Recorded outputs that are byte-identical to `code_C/`: `identity_symbolic_output.txt`, `numerics_c4_output.txt`,
  `xi_fd_check_output.txt` and `xi_sampling_check_output.txt`. The two `constants_c4` outputs differ from
  `code_C/constants_C*.txt` only by the three added or relabelled lines.

## Notation (script → paper)

| Script | Paper |
|---|---|
| `v` | f |
| `c9`, `c10`, `c11` | ξ₁, ξ₂, ξ₃ |
| `Xi0` | ξ₀ |
| `C2`, `C3`, `C4` (the expansion constants of constants_c4.py) | C_E2, C_E3, C_E4 |
| `C_4`, `C_5`, `C_9` (normalisation) | C₄, C₉ of Lemma 5.13 (C₅ is not in the paper) |
| `C_A'` | C_A |
| "Lemma D", "Lemma S", "Lemma X", "Lemma E", "Prop A", "Prop C'", "Lemma I" | Lemmas 5.6, 5.7, 5.8, 5.9, Propositions 5.10, 5.12, Lemma 5.5 |
| `K_low`, `K_high` | Θ_low, Θ_high |
| `C_a`, `C_aw`, `C_l`, `C_w` | C_α, C_αω, C_ℓ, C_w |
| "Theorem C4(a)", "Theorem C4(b)" | Theorem 1.5(a), (b) |
| "Theorem C5" | Theorem 1.5 with the C⁵ norm (the sentence after Theorem 1.5) |
