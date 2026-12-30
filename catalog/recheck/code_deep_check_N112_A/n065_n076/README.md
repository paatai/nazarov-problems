Curated by Paata Ivanisvili

# N112, dimensions 65 ≤ n ≤ 76: contents of this folder and how to check it

**Statement.** For 65 ≤ n ≤ 76 every convex body K ⊂ Rⁿ, 0 in its interior, for which h_K(u)·vol(K ∩ u^⊥) does not depend on u, is an ellipsoid with centre 0. Computer-assisted. Proof: `PROOF_strip.md`. It uses `SYSTEM.md` (interior position), `PROOF_n14_n40.md` (covariance position) and three short texts; all are in `check_65_76_final.tgz`, folder `docs/`. (The copy of `PROOF_strip.md` inside the package is the version of 03:26 PT; the file in this folder is the current one. Statements and numbers are the same.)

| file | content |
|---|---|
| `PROOF_strip.md` | proof; Section 6: programs; Section 8: theorems from outside |
| `check_65_76_final.tgz` | checker: interior position (first program), covariance position (two programs), cover test |
| `certs/certs_<n>.tgz` | certificates: 408 windows, 519 boxes |
| `second_interior/` | second, independently written program for the interior position, own cover test, second proofs of the lemmas |
| `FINAL_RUN_65_76.md`, `final_run/` | final runs of 30 December 2026: COMPLETE for all twelve dimensions |
| `reviews/HOSTILE_strip.md` | hostile reading: valid |

## Check

Needed: Python 3.12, python-flint 0.9.0, numpy, scipy. Start in this folder (better in a copy of `code_deep_check_N112_A/`).

**1. First program for the interior position, both programs for the covariance position** (55 minutes on one core, 8 minutes on 8 cores):

```
tar xzf check_65_76_final.tgz
cp ../n014_n064/checker1/* final_65_76/cov1/
cp ../n014_n064/checker2/* final_65_76/cov2/
bash final_65_76/run_all.sh "$PWD/certs" 8
```

For each n the last line must be `THEOREM n=<n>: COMPLETE`. Summary: `final_65_76/results/SUMMARY.txt`. The two `cp` lines install the final versions of the covariance checkers, which have some additional tests of the input; without these lines the result is the same.

**2. Second program for the interior position** (20 to 40 s for each n on 8 cores). Do step 1 first, because it unpacks the certificates. These programs look for their data under `/tmp/w65/rel`:

```
mkdir -p /tmp/w65; ln -sfn "$PWD/final_65_76" /tmp/w65/rel
cd second_interior
for n in 65 66 67 68 69 70 71 72 73 74 75; do python3 verify2.py $n /tmp/w65/rel/certs/n${n}_interior.json planes/planes$n.json all 8; done
python3 verify2.py 76 /tmp/w65/rel/certs/n76_interior.json - all 8
python3 cover2.py 65,66,67,68,69,70,71,72,73,74,75,76
```

Expected: `n=<n> second program: ALL WINDOWS VERIFIED` and `Lemma 4 True, strip covered`. No solver is used here; the files `planes/` contain the numbers A, B, C of `SYSTEM.md` 11.3, and (11.2) is proved for them.

**3. Statements that do not depend on the certificates** (about 6 minutes), still in `second_interior/`:

```
for f in line0_second vlines_second scalars_second transport_second; do python3 $f.py; done
python3 cbound_second.py 65 76
python3 ../../part2_entropy.py
python3 ../../n014_n040/code/check_transport.py
cd ../../n014_n064/variance; python3 verify_J.py cert_J.json; python3 verify_J_B.py cert_J.json
```

Every line must say `True`, `PROVED`, `ALL OK` or `exact`.
