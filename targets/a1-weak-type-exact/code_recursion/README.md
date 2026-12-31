Curated by Paata Ivanisvili

# Programs for constructor_A_recursion.md and IDEAS_recursion.md (illustrations; no proof depends on them)

| program | what it does | log |
|---|---|---|
| `level_recursion.c` | Theorem 10, d = 1: the recursion in the slope p from below and from above on a lattice; difference of the two and the proved bound | `level_recursion_output.txt` |
| `level_recursion_geometric.c` | Theorem 18(c), d = 1: enclosure of C(Q) by the two recursions with levels p_k = (1−h)^k | `level_recursion_geometric_output.txt` |
| `grid_levels.c` | iteration of (2.4) of `constructor_A.md` from below on a grid, all levels W_p are written to a file (used by the next three programs) | – |
| `pieces.py` | curved pieces of b ↦ g(a,b) on lines a = const and the optimal jumps at their points | `pieces_output.txt` |
| `check_order.py` | systematic check on many lines: targets of the jumps lie in earlier pieces or in {b₊ < a}, b₊ is nondecreasing inside the pieces | `check_order_output.txt` |
| `check_barrier.py` | random test of the inequalities (18), (19) and of (17) in Theorem 16 on the grid solutions | `check_barrier_output.txt` |
| `lines.py` | below the top: points where W_p is affine in a or only in b; contact sets {W_p = g−pQ} | `lines_output.txt` |

C programs: `gcc -O3 -march=native -o NAME NAME.c -lm`. Runs used for the logs: `grid_levels 2 400 6 13 1.06 160 60 q2.bin`, `grid_levels 1.2 300 3 7 1.06 160 60 q12.bin`; then `pieces.py q2.bin 0.1,0.3,0.6,1.0,1.5,2.1,2.7,3.3,3.9`, `pieces.py q12.bin 0.3,0.6,1.0,1.3,1.6 0.012`, `lines.py q2.bin 16,40,64,90,120,145`, `check_barrier.py q2.bin 4.56 400000 1`, `check_barrier.py q12.bin 2.47 400000 2`; `level_recursion 1.2 6 120 10 20 40 80`, `level_recursion 2 9 120 10 20 40 80 160`, `level_recursion 4 24 120 20 40 80`; `level_recursion_geometric 2 9 120 0.003 0.2 0.1 0.05`, `level_recursion_geometric 1.2 5 100 0.002 0.2 0.1 0.05`.
