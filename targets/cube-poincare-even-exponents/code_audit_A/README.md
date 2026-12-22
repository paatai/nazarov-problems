Curated by Paata Ivanisvili

# Files of the hostile audit A (target cube-poincare-even-exponents)

Sheet texts (use them only after the blind reconstruction):
- `n205_text.tex`: item for Theorem 1 (Gauss space) and the sentences to change on N205. Does not use (Q).
- `n207_text.tex`: item for Theorem 2 (cube), conditional on (Q), for N207.

Exact or rigorous:
- `certificate_check.py` (needs python-flint; reads only the two JSON files of `code_A/`): independent verification of Lemma 3.1. Output: `certificate_check.txt`.
- `failure_certificate.py`, `failure_data.json` (needs python-flint): the constant 1 fails in Gauss space at p = 1.115, in ball arithmetic. Output: `failure_certificate.txt`.
- `extras_check.py`, items 1 and 2: P >= 0 and P >= (3/512) b^8 at random rational points. Output: `extras_check.txt`.

Evidence only (floating point):
- `extras_check.py`, items 3 to 6; `gauss_threshold.py`; `gauss_numerics.py`; `gauss_two_variables.py`; `cube_numerics.py` (its item 0 is exact). Outputs: the `.txt` files of the same name.
