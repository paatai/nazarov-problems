# Code for version 5 of the paper

These scripts reproduce every computer-assisted constant of Sections 5, 6 and 7 of `main.tex` and the numerical
evidence of Section 8.4, Remark 8.5, Proposition 6.10(iv) and Problem 8.6. Statement numbers refer to the compiled
version 5 (46 pp.). Version 5 added Section 7 (uniform local rigidity in C³). The present Section 8 was Section 7 in
version 4 and Section 6 in version 3: Section 8.4, Remarks 8.2 and 8.5 and Problem 8.6 below were Section 7.4,
Remarks 7.2 and 7.5 and Problem 7.6 in version 4, and Section 6.4 and Remarks 6.2 and 6.5 in version 3.

## Scripts added in version 5 (Section 7)

They are copied byte for byte from `targets/flotation-homothety/` (fifth pass), with their recorded outputs. The
blind reconstruction's script and output were renamed (from `constants_E.py` and `constants_E_output.txt`) because
the write-up's script has the same name; their content is unchanged.

| File | Source | Output | Paper | Role |
|---|---|---|---|---|
| `constants_E.py` | `code_E/` (fifth write-up) | `constants_E_output.txt` | Lemma 7.2; Theorem 7.3; Proposition 7.5 and Remark 7.6(ii) (κ = 0.091); Lemma 7.7; Proposition 7.8; Remark 7.9(i)–(ii); §7.6 (B_<, B_>, K_Σ, γ_u, γ_u′, Γ′, the bound for λ); Table 3 | proof: interval enclosures with outward rounding; ends with "all checks passed" |
| `constants_hostile_E.py` | `code_hostile_E/` (hostile audit) | `constants_hostile_E_output.txt` | the same constants, re-enclosed independently, including the inputs c₀′, C_A′, Γ₃ and C₃ from Section 6; the asymptotic of Remark 7.6(ii) | independent check; ends with "86 OK, 3 FAIL" (see below) |
| `constants_blind_E.py` | `code_blind_E/constants_E.py` (first blind reconstruction; renamed) | `constants_blind_E_output.txt` | the (†) constants of Remark 7.4 and Remark 7.9(iii); the (†) values γ_u = 1.097·10⁻⁶ and γ_u′ = 8.97·10⁻⁹ in §7.6 | proof of the (†) constants: 40-digit intervals |
| `certify.py` | `code_blind_E2/` (second blind reconstruction) | `certify_output.txt` | Remark 7.6(i) and (iii): C_L(0.091) ≤ 1016.58, 1/(1 − sinc 0.091) ≥ 724.85, and the closed form behind C_L(κ) ≤ 9.557/κ² | proof of the (†) constants at κ = 0.091: ball arithmetic with 120 bits; needs `numpy` and `python-flint` |

The three FAIL lines of `constants_hostile_E_output.txt` concern printed decimals, not the mathematics: the write-up
claimed γ_u ≥ 2.29935·10⁻⁷ and the bound 0.349066 for λ in Theorem 1.9(b), while the enclosures are
2.2993495…·10⁻⁷ and 0.34906617…. The paper prints 2.2993·10⁻⁷ and 0.349067 (hostile fixes F1, F2) and keeps the
stated radius 2.29·10⁻⁷. `constants_E_output.txt` prints these two numbers rounded to nearest, as 2.299350e-07 and
0.349066.

`certify.py` evaluates the closed-form bound of the second blind reconstruction at κ = 0.091, 1/2, 1/4, 1/10,
1/100, 1/1000; the bound C_L(κ) ≤ 9.557/κ² for all κ ∈ (0, 1/2] uses, in addition, the proof in that reconstruction
that κ² times the closed form increases with κ, and its value 9.55618 at κ = 1/2.

Commands (run from this folder). `constants_E.py` prints its output and also writes it to `constants_E_output.txt`,
overwriting the recorded copy; the other three print to standard output only:

```
python3 constants_E.py                                            # (0.2 s)
python3 constants_hostile_E.py > constants_hostile_E_output.txt   # (0.15 s)
python3 constants_blind_E.py   > constants_blind_E_output.txt     # (0.07 s)
python3 certify.py             > certify_output.txt               # (4.8 s)
```

On 2026-12-10 each of the four was rerun twice from a fresh copy in /tmp, with one thread (every thread-count
environment variable of the numerical libraries set to 1) and a 15-minute limit, once from copies of the source
folders and once from a copy of this folder. Every run exited with status 0, wrote nothing to standard error, and
produced output byte-identical to the recorded file. Wall-clock times (source-folder copy, copy of this folder):
`constants_E.py` 0.21 s, 0.20 s; `constants_hostile_E.py` 0.15 s, 0.14 s; `constants_blind_E.py` 0.07 s, 0.07 s;
`certify.py` 4.80 s, 4.50 s. Software: Python 3.12.3, mpmath 1.3.0, numpy 2.5.5, python-flint 0.9.0.

Notation in these scripts: "E.3", "E.4", "E.5" and "E.6" are Theorem 7.3, Proposition 7.5, Proposition 7.8 (whose
section in the write-up also contains Lemma 7.7) and Theorem 1.9 (proved in §7.6); "Remark 1 of section 5" is
Remark 7.9; `C_E3'` and `C_E4'` are the constants of (E3′) and (E4′) of Lemma 6.4; "D.8" is Theorem 1.8, and
"C_A' = C''_A" is the constant C_A′ of Proposition 6.7. In `constants_blind_E.py`, "R2", "R4" and "R5" are
Theorem 7.3, Proposition 7.8 and Theorem 1.9.

## Scripts added in version 4 (Section 6)

They are copied byte for byte from `targets/flotation-homothety/` (fourth pass), with their recorded outputs:

| File | Source | Output | Paper | Role |
|---|---|---|---|---|
| `constants_D.py` | `code_D/` (fourth write-up) | `constants_D_output.txt` | Lemmas 6.3, 6.4; Propositions 6.7, 6.8; C₂(0.01), C₃(0.01) in §6.3; proof of Theorem 1.8(a)–(c); Table 2 | proof: interval enclosures (mpmath `iv`, outward rounding); ends with "all checks passed" |
| `intervals_D.py` | `code_hostile_D/` (hostile audit) | `intervals_D_output.txt` | the same constants, re-enclosed independently; C_M(η) ≤ C_M(0.01) at smaller η; conditions of Theorem 1.8 with the exact Γ′ | independent check of the proof; ends with "all independent checks passed: True" |
| `constants_interval.py` | `code_blind_D/` (blind reconstruction) | `constants_interval_output.txt` | Lemma 6.5; the (†) constants of Propositions 6.7, 6.8 and Theorem 1.8(a)–(b); C₂(1.9·10⁻⁵), C₃(6·10⁻⁷); the bounds 0.12156, 0.01392 of Proposition 6.6 | proof of the (†) constants: 40-digit intervals; every check prints [OK] |
| `bilinear_D.py` | `code_D/` | `bilinear_D_output.txt` | Lemma 6.9 (check), Proposition 6.10(iv) | numerical evidence only; imports `nb.py` |
| `slaving_D.py` | `code_D/` | `slaving_D_output.txt` | the numerical test after Problem 8.6 | numerical evidence only; imports `nb.py` |

The two numerical scripts insert `../code_B` into the import path, as in their source folder; run from this folder,
they import the identical `nb.py` here. Commands (run from this folder; each script prints its output and also
writes it to the file named, overwriting the recorded copy):

```
python3 constants_D.py          # writes constants_D_output.txt          (0.3 s)
python3 intervals_D.py          # writes intervals_D_output.txt          (6.2 s)
python3 constants_interval.py   # writes constants_interval_output.txt   (0.8 s)
python3 bilinear_D.py           # writes bilinear_D_output.txt           (0.3 s)
python3 slaving_D.py            # writes slaving_D_output.txt            (29 s)
```

On 2026-12-10 each of the five was rerun twice from a fresh copy in /tmp, with one thread (every thread-count
environment variable of the numerical libraries set to 1) and a 15-minute limit, once from copies of the source
folders and once from a copy of this folder. Every output file written by a rerun was byte-identical to the recorded
file. Wall-clock times (first, second rerun):
`constants_D.py` 0.33 s, 0.32 s; `intervals_D.py` 6.00 s, 6.21 s; `constants_interval.py` 0.73 s, 0.75 s;
`bilinear_D.py` 0.31 s, 0.30 s; `slaving_D.py` 28.90 s, 28.52 s.

Notation in these scripts: `c_11'` is ξ₃′, `V_0` is w₀, `C_A''` is C_A′, "Thm D.8", "D.9" are Theorem 1.8 and its
part (c), "R3", "R4" are Theorem 1.8(a), (b), and "(T2a')" is Problem 8.6.

## Scripts of version 3 (Section 5)

### Requirements and commands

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
| `chain_interval.py` | `chain_interval_output.txt` | Table 1; Lemmas 5.6, 5.7, 5.9, 5.11; Propositions 5.10, 5.12; Lemma 5.13 (C₄, C₉); §5.8; Remark 8.2(i) | proof: every other constant and inequality, in intervals |
| `identity_symbolic.py` | `identity_symbolic_output.txt` | Lemma 5.5 | check of the proof's steps (sympy); not used |
| `xi_fd_check.py` | `xi_fd_check_output.txt` | after Lemma 5.8 | check: finite differences of Ξ; not used |
| `xi_sampling_check.py` | `xi_sampling_check_output.txt` | after Lemma 5.8 | check: 2·10⁵ random points of the box; not used |
| `numerics_c4.py`, `nb.py` | `numerics_c4_output.txt` | §8.4 (N1), Remark 8.5 (N2, N3) | numerical evidence only; `nb.py` is also imported by `bilinear_D.py` and `slaving_D.py` |
| `test_radon.py`, `geom.py` | `test_radon_output.txt` | §8.4 (the Radon body of Example 4.5) | numerical evidence only; unchanged since version 1 |
| `constants_local.py` | `constants_local_output.txt` | none in versions 3, 4 and 5 | the constants of the version-2 C⁹ proof (now Remark 8.2(i)); kept for the record |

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
