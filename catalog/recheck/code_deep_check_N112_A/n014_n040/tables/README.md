Curated by Paata Ivanisvili

# Rigorous checks of printed tables and scalar claims (Sections 18-21 of arXiv:2612.41854)

They are not needed for the proof in this folder. They confirm numbers that are printed in the paper. Everything is ball arithmetic (python-flint).

| file | statement (lines of main.tex) |
|---|---|
| `cstar.py` | upper bound of the fourth moment and C > .85 (n = 16-20), > .848 (n = 21-25), l. 1801-1814 |
| `entropy_table.py` | table of the entropy test for n = 19-25, l. 1826-1831 |
| `local6_12.py` | printed parameters of the local test for n = 6-12, l. 1765-1781 |
| `transport_cubic_proof.py` | cubic transport bound e >= P_3(1-B) with 20 own weights (`transport_cubic.json`), l. 2401-2407; needs scipy to propose numbers, which are then proved |
| `analytic1.py` | scalar claims and identities of l. 2012-2345; needs sympy |

`cstar.py` and `local6_12.py` use modules of checker 1: run them with `PYTHONPATH=../../n014_n064/checker1`. The linear transport bound B >= 1-.35e is in `../code/check_transport.py`.
