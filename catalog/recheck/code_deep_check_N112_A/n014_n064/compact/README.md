Curated by Paata Ivanisvili

# Compact certificate files, n = 41 to 64

Purpose: the original archives need 71 MB. Most of it is digits that are not needed. `compact.py` rounds the multipliers of a certificate to 6 digits and the matrices to 13 digits, and it stores the digits in binary form. A rounded certificate is kept only if checker 1 verifies it. Otherwise more digits are used, at the end the unchanged certificate.

- Unpack one dimension: `python3 compact.py unpack n41.pk DATA` writes `n41_certs.jsonl.xz` and `n41_state.json.xz` into the folder DATA. Both checkers read these files.
- `pack.py`: storage format; values are preserved exactly.
- `slim2.py`: rounding. The multiplier θ (field `H`) is computed again so that the gradient condition stays exactly true, the matrices **B** get a small multiple of their diagonal, and the constant a is halved.
- `RUN_*.md`: runs of both final checkers on the unpacked files.
- `run_all.sh` (working folder only): makes all compact files and runs both checkers.

Nothing about the proof depends on these programs: the checkers read the unpacked files and verify them completely.

Make a compact file: `python3 compact.py CHECKER1 DATA OUT n k` (first lines of the program). If checker 2 refuses a leaf that checker 1 accepts: delete the file `n<n>.pk` and call `compact.py` with the last argument `INDEX:LEVEL` (level 2 to 5) for this leaf.
