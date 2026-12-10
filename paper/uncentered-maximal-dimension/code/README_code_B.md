# code_B — constructor B (second pass), N029: the fractional tiling lemma (FPL)

Python 3 with numpy, scipy and highspy (HiGHS). All runs used 1 thread at `nice -n 10`, at most 2 jobs at a time. Large
arrays (LP duals) were kept in /tmp only. Every file here is < 1 MB.

## Scripts

| file | purpose |
|---|---|
| `fpl_diff_lp.py` | Lattice LP for exact fractional partitions by lattice squares inside V touching ∂V. Coverage via the 2-D difference operator (4 nonzeros per square); `two_holes(L,g,h)` builds the test sets. |
| `run_twohole.py` | `python3 run_twohole.py L g h [crossover] [threads]` → one JSON line (lattice excess). |
| `fpl_continuum_cg.py` | Continuum relaxation (R_V): all real squares, cell-averaged coverage, column generation with exact lattice-corner pricing (Lemma B3, piecewise-quadratic in the side). |
| `run_cg.py` | `python3 run_cg.py L g h [iters]` → JSON log per round; final dual saved to /tmp. |
| `fpl_crossing_cg.py` | Crossing relaxation (R_V^cr): squares not inside int V (may cross holes/outer boundary). Its dual is a function f with ∫_{Mf>1} f > \|{Mf>1}\| (Lemma B8). |
| `certify_dual.py` | **Exact verifier.** `python3 certify_dual.py w.npy L g h inside\|cross [out.txt]`: rounds w down to integers/2^20, finds the smallest scaling T/2^20, and checks every admissible lattice-corner square exactly in integer arithmetic (int64; vertex test B² ≤ 4AC, with a Python-int fallback). Prints the exact rational lower bound and writes the plain-text certificate. |
| `verify_certificate.py` | **Exact re-verification of a shipped certificate, no LP.** `python3 verify_certificate.py cert_*.txt`: re-reads V and w_int from the text file, runs the exact integer check (inside or crossing mode, from the header), prints the exact rational ∫w and the margin; exit code 0 iff valid. |
| `crosscheck_certificate.py` | Independent float re-check of a saved certificate: `python3 crosscheck_certificate.py cert_*.txt [nsamp]` recomputes the sum with Python integers, re-runs the float pricing, and samples random admissible real squares (real corner, real side) by brute force. |
| `test_pricing.py` | Sanity test of the pricing against brute force and direct evaluation. |
| `check_prop_b12.py` | Sanity check of Prop. B12 (covering constant 2^{n/2}, n = 2): builds the cover of the proof (maximal dense dyadic squares, enlarged when inside U) on random voxel sets; checks that every square touches a non-V cell, every V cell is covered, and mass ≤ 2\|V\|. `python3 check_prop_b12.py [n_sets_per_family] [seed]`. |

## Outputs

| file | content |
|---|---|
| `twohole_runs_jsonl.txt`, `twohole_scan_jsonl.txt` | Lattice-LP excess for two-hole sets V(L,g,h) (table in constructor_B.md §3.1). |
| `cg_L128_g16_h1_log.txt`, `cg_L96_g12_h1_log.txt`, `cg_L80_g12_h1_log.txt` | Continuum column generation logs (one JSON per round). |
| `cgcross_L128_g16_h1_log.txt` | Crossing column generation log. |
| `cert_inside_L128_g16_h1.txt` | **Certificate for Thm B5**: V_* = V(128,16,1); header JSON, V as 0/1 rows, then w_int (128 rows × 128 integers); w = w_int/2^20. |
| `certify_inside_L128_g16_h1.json`, `verify_inside_L128_g16_h1.json` | Exact verification: ∫w = 8590395169/524288 = 16384.8785 > \|V_*\| = 16382. |
| `crosscheck_inside_L128_g16_h1.json`, `crosscheck_inside_L128_g16_h1_2M.json` | Float cross-checks; the second samples 2·10⁶ squares (1.41·10⁶ admissible), best value −2.4·10⁻⁹ ≤ 0. |
| `cert_inside_L96_g12_h1.txt`, `certify_inside_L96_g12_h1.json`, `verify_inside_L96_g12_h1.json`, `crosscheck_inside_L96_g12_h1.json` | Second certificate: V(96,12,1), ∫w = 603894075/65536 = 9214.6923 > 9214. |
| `certify_inside_L80_g12_h1.json` | V(80,12,1): lattice excess 0.286, but continuum excess ≈ 0, so not certified (a negative control). |
| `cert_cross_L128_g16_h1.txt`, `certify_cross_L128_g16_h1.json`, `verify_cross_L128_g16_h1.json` | **Crossing certificate = explicit counterexample to LSA_1** (Lemma B8): ∫f = 17178021817/1048576 = 16382.2382 > 16382, 0 ≤ f ≤ 1.3324. Also the input of Cor. B11 (restricted inequality fails at t = 3/4). |
| `crosscheck_cross_L128_g16_h1.json`, `crosscheck_cross_L128_g16_h1_2M.json` | Float cross-checks of the crossing certificate; the second samples 2·10⁶ squares (1.60·10⁶ admissible), best value −3.3·10⁻⁵ ≤ 0. |
| `check_prop_b12.json` | Prop. B12 check on 4 × 2000 random voxel sets (128² grid): all checks pass; worst ratio 1.986 (Bernoulli), 2.000 (rectangles: the construction's constant is attained), 1.010 (Swiss cheese), 1.735 (offset squares). |

## Verify the shipped certificates (no LP, a few seconds each)

```
python3 verify_certificate.py cert_inside_L128_g16_h1.txt    # Thm B5: FPL_{2,1} fails
python3 verify_certificate.py cert_cross_L128_g16_h1.txt     # Cor. B10/B11: LSA_1 fails
python3 verify_certificate.py cert_inside_L96_g12_h1.txt     # second inside certificate
```

## Reproduce from scratch

```
python3 run_cg.py 128 16 1 30                       # ~20 rounds x 45 s, writes /tmp/consB_wcont_L128_g16_h1_k1.npy
python3 certify_dual.py /tmp/consB_wcont_L128_g16_h1_k1.npy 128 16 1 inside cert_inside_L128_g16_h1.txt
python3 fpl_crossing_cg.py 128 16 1                 # crossing relaxation, writes /tmp/consB_wcross_L128_g16_h1.npy
python3 certify_dual.py /tmp/consB_wcross_L128_g16_h1.npy 128 16 1 cross cert_cross_L128_g16_h1.txt
python3 crosscheck_certificate.py cert_inside_L128_g16_h1.txt 2000000
```
