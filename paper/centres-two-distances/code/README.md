Curated by Paata Ivanisvili

# Programs for paper/centres-two-distances

`section2_numbers.py` and `wedge.py` need Python 3 and the package python-flint (ball arithmetic of the library Arb); `best_class.py` needs numpy and scipy and is not rigorous.

| Program | What it does | Output |
|---|---|---|
| `section2_numbers.py` | checks the explicit numbers in Lemmas 2.2, 2.7 and 2.8 | `section2_numbers.txt` (last line: ALL TRUE) |
| `wedge.py` | Remark 4.1: rigorous values of ⟨b(K_ε), v⟩ for four explicit bodies in dimensions 3 to 6 | `wedge.txt` (last line: ALL TRUE) |
| `best_class.py` | the row "best value found" of the table in Section 7.1 (floating-point arithmetic, not a proof) | `best_class.txt` |

The experiments with convex hulls of several hundred points that Section 7.1 mentions were made with `hull3.py` and `hull4.py` in `targets/centres-boundary-circumcentre/code/`.

The proofs of Theorems 1 to 4 do not depend on these programs; the numbers can be checked by hand.
