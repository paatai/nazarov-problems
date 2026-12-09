# code_A — numerics for the heat smoothing target (constructor A)

Python 3 with numpy, scipy, mpmath. All runs used one thread (`OMP_NUM_THREADS=1`) at `nice -n 10`.
Everything here is evidence, not proof: the optimisations are local (L-BFGS-B from several starts), so the reported
minima are upper bounds for the true infima (and the heat ratios are lower bounds for the true suprema).

| file | purpose |
|---|---|
| `hs_common.py` | Krawtchouk values by the stable three-term recurrence ($m\le n/2$) plus the reflection $k_{n-m}(j)=(-1)^jk_m(j)$; binomial log-weights; general-cube helpers. |
| `test_basis.py` | sanity checks: Krawtchouk values against mpmath (150 digits), orthogonality, the eigen-relation, brute force at $n=6$. |
| `scan_general.py` | general real functions on $\{-1,1\}^n$ (fast Walsh–Hadamard transform, $2^n$ unknowns): $W=\min\|\Delta f\|_p/\|f\|_p$, $P=\min\mathbb E[(\Delta f)|f|^{p-2}f]/\|f\|_p^p$, $H=\max\|e^{-\Delta/d}f\|_p/\|f\|_p$ over $\mathcal T^n_d$. `python scan_general.py nmax out.json [nmin]`. |
| `gen_scan_n10.json`, `gen_scan_n11_12.json` | output for $3\le n\le12$, all $d$, $p\in\{1.25,1.5,3,4,6\}$. |
| `scan_sym.py` | first symmetric scanner in Krawtchouk-coefficient coordinates. **Superseded**: ill-conditioned for $p>2$, $n\ge100$. |
| `sym_u.py` | symmetric tail functions in weighted value coordinates $v_j=w_j^{1/p}F(j)$; the tail constraint uses an orthonormal basis computed by Lanczos on $\mathrm{diag}(j)$ in mpmath (`accurate_Q`). `python sym_u.py n out.json d1,d2,.. [p1,..]`. |
| `symu_n100.json`, `symu_n200.json`, `symu_n400.json`, `symu_n800.json` | output of `sym_u.py` (accurate basis). |
| `verify_sym.py` | re-optimises selected cells (fixed seed 11) and verifies them in high precision: exact projection onto the tail space, exact Krawtchouk moment check, recomputed ratio ($\|\Delta F\|_p/(d\|F\|_p)$ in mode W, the Poincaré quotient in mode P), location of the $L^p$ mass. `python verify_sym.py n:d:p[:W\|P] ...`. |
| `verify_cells.jsonl` | output of `verify_sym.py` (the first ten lines predate mode P and use the keys `float_W_over_d`, `mp_W_over_d`). |
| `nl_test.py`, `nl_test_n200.jsonl` | route test (constructor_A §5.6): minimises $\|P_{\ge d}(|f|^{p/2}\mathrm{sgn}f)\|_2^2/\|f\|_p^p$ over symmetric tail functions; `python nl_test.py n d1,d2,.. p1,p2,..`. |
| `sym_bernstein.py`, `sym_bernstein.jsonl` | symmetric Bernstein constant $B_p^{\rm sym}(n,k)=\max\|\Delta g\|_p/\|g\|_p$ over symmetric $g$ of degree $\le k$ (evidence for lemma L2). |

Precision notes (details in `constructor_A.md` §5.2): a float64 QR of the weighted constraint matrix
$w^{1-1/p}k_m$ ($m<d$) has condition number up to $2^{n|1/2-1/p|}$ and produced spurious "optima" far outside the tail space
for $n\ge200$, $p=6$. Leakage must be measured with the $\ell^2(v)$-orthogonal projection in high precision, not with the
$L^2(w)$ projection (which is exponentially unbounded on $L^p$).
