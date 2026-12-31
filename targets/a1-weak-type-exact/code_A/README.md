Curated by Paata Ivanisvili

# Programs for constructor_A.md (illustrations and tests; no proof depends on them)

| program | what it does | log |
|---|---|---|
| `general_solution.py` | the function r of (2.1) and C\*(Q) = lim r (Theorem 3), geometric grid in 1−m/Q; for Q near 1 also the ratio of Theorem 4(c) | `general_solution_output.txt` |
| `check_general.py` | tests of Theorem 3: identities (I1), (I2), S_b ≥ 0, U\*(z,1) = U₁, and the splitting inequality for U\* at random splittings with arbitrary probabilities | `check_general_output.txt` |
| `grid_general.c`, `compare_general.py` | independent monotone iteration for arbitrary filtrations on a uniform grid (lower bound of h) and comparison with formula (2.2) | `grid_general_output.txt` |
| `grid_dyadic.c` | the problem of the source (d = 1): iteration of (2.4) from below on a nonuniform grid; C(Q) as the zero of g(b,b) | `grid_dyadic_output.txt` |
| `check_near_one.py` | random test of the supersolution (8.1) of Theorem 2(b), d = 1, 2, 3, in multiprecision arithmetic: (A), (B), (C), Lemma 5; one run with a constant K that is too small shows that (C) then fails | `check_near_one_output.txt` |
| `second_order_problem.c` | the limit problem of Lemma 4: the least function with (P1)–(P3) on a grid agrees with F\* of Theorem 2(c) (differences ≤ 2·10⁻⁶, second order in the mesh) | `second_order_problem_output.txt` |
| `first_order.c` | the first-order problem for Q → 1, d = 1 (Section 10, item 1) | `first_order_output.txt` |
| `grid_general.c` with the option `local`, `compare_local.py` | the local problem of Theorem 7 (no jumps over w = Qm); comparison with the explicit first-order term of Section 10, item 3 | `grid_local_output.txt` |
| `laplace_invariants.py` | the formal hyperbolic equation of the local problem (Section 10, item 3): its first Laplace invariants are not zero | `laplace_invariants_output.txt` |
| `boundary_trace.c` | the class d near a = 0 (Theorem 9): iteration from below on a fine grid; the second-order coefficient is compared with q_d(b), d = 1, 2, 3 | `boundary_trace_output.txt` |
| `check_dimension.py` | random test of the supersolution in the proof of Theorem 8 (d = 2, 3, Q = 10⁴⁰) | `check_dimension_output.txt` |

Compile the C programs with `gcc -O3 -march=native -o NAME NAME.c -lm`. Usage lines are at the top of each program.
