Curated by Paata Ivanisvili

# N114, Theorem 10: how the proof is put together

22 December 2026, 12:31 PT. A4 = `constructor_A4.md`; [A1], [A2], [A3] = `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`. Versions: `MAIN_READY_4.txt`, and `ERRATA_A4.md`, items 7–9. This page proves nothing; it says where everything is.

> **Theorem 10.** An origin-symmetric convex body $K\subset\mathbb R^3$ all of whose central sections have the same perimeter is a ball.

Scale $K$ so that $\mathrm{per}_K\equiv2\pi$. $\rho=\rho_K$, $X=|\nabla\log\rho|^2$; for a planar curve $S$ through a point $A_0$ at distance $\rho_0$ from $0$: $a(S)=\int(\rho_S-\rho_0)\,dr/|\sin r|$.

## 1. The chain, in the order of reading

| | statement | place | rests on |
|---|---|---|---|
| 1 | $\rho\le M_*=\sqrt{\pi^2/4-1}=1.21136\ldots$ | [A2], (1.3) ($M_0$ there) | proof |
| 2 | $\rho\ge\mu_*=0.56$ | [A2], (1.4) ($\mu_0$ there) | proof and computation C1 |
| 3 | $\beta(\lvert V\rvert)\le\rho(V^\perp)\le b(\lvert V\rvert)$ for $\lvert V\rvert\ge1$; bounds for the slopes. So $(\rho,X)\in\Omega$ at every point, and all sections through $\theta$ are in the class $\mathcal S(\rho(\theta))$ | A4, (1.3), (1.4), definition of $\Omega$; Section 3, first paragraph | proof; 1, 2 |
| 4 | $a(S)\le U(\rho_0,x)$, $x$ a support slope of $S$ at $A_0$; $U$ is continuous | `PLANAR_UPPER.md`, Sections 1, 2 (Theorem U); "Continuity" at the end of 3b | proof; uses only that $S$ is convex, symmetric, of length $2\pi$ |
| 5 | $a(S)\ge L(\rho_0):=L_{56}(\rho_0)-0.06$ for $S\in\mathcal S(\rho_0)$ | `PLANAR_LOWER.md`, Theorem PL (a), Sections 1–6 | proof and computation C2; 1, 2, 3 |
| 6 | the identity (2.6) | A4, Section 2. It cites [A3]: (1.1), (1.2), Lemma 1 (with erratum E2) for (2.2), and the proof of Lemma 2 for Lemma 1; these use [A1], Lemma 4.1 and the first part of Lemma 5.1 | proof |
| 7 | the inequalities (Q) for $U$ and $L$ on all of $\Omega$, with $t=\delta=0.002$ | statement: A4, 2.4 (list of $z_\bullet,l_\bullet$) and Section 4; verification: `Q_CHECK.md`, Sections 1, 3 | computation C3 |
| 8 | Theorem 9: 3–7 imply Theorem 10. Step 1: smooth $K$. Step 2: (Q) in a neighbourhood of $\Omega$. Step 3: general $K$ | A4, Section 4 (mollification: [A2], Section 2) | proof |
| 9 | Corollary 11 (sections by 2-dimensional subspaces of $\mathbb R^n$) | A4, Section 7 | proof |

*How 4, 5 and 7 fit.* The left sides in (Q) do not decrease if $L$ is raised or $U$ is lowered. C3 proves (Q) for the pair $(U,\ L_{56}-0.08)$, and $L_{56}-0.08<L$. So the chain closes with a room of $0.02$ in the lower bound and of $0.002$ in (Q). The same function $U$ is used in 4 and 7, so no room is needed there.

## 2. Constants and data

- $M_*$: step 1. Upper end of $\rho$ in $\Omega$ and in the class $\mathcal S$, and of $R=\max\rho_S$ in step 5. In the programs: `MM` (`lower.cpp`), `ymax` (`qcheck.cpp`). The last node of the tables is $1.2113637>M_*$.
- $0.56$: step 2. It is the lower end of $\rho$ in $\Omega$ and in the class $\mathcal S$ (and the first node of $L_{56}$). Besides that it enters in $X\le\rho^2/0.56^2-1$ in $\Omega$ (4th argument of `qcheck`), and in step 5 through $t_m=(\rho_0^2/0.56^2-1)^{1/2}$ and $\beta'\le\max(\beta(R),0.56)$ (compile option `-DMUSTAR=0.56`).
- $\beta(\nu)$: step 3. It enters in $X\le\rho^2/\beta(\rho)^2$ for $\rho\ge1$, and in step 5 for the farthest point only.
- $L_{56}$: `code_Q2/lower_target_56.txt`, 33 nodes, linear in between. It is a choice of a function; nothing has to be proved about it.
- $0.06$: step 5. `code_PL/cells_56.txt` contains $L_{56}-0.06$ at the ends of the 291 cells of $\rho_0$.
- $0.08$: step 7, 3rd argument of `qcheck`.
- $0.10$: **not used in the chain.** It belongs to a variant: `certificate_56d.txt` proves (Q) for $L_{56}-0.10$ with $t=\delta=0.0002$ (`Q_CHECK.md`, last line of the table). With this certificate step 5 is needed only with $0.10$ in place of $0.06$.
- The certificate: `code_Q2/certificate_56c.txt`, 66 decimals: $\mu=0.2737098$ (needed: $\mu\ge-1$), $h$ (5), $g_1,\dots,g_5$ (20), $F$ (20), $e$ (20). How it was found does not matter.
- $\lambda\in[0.3,4]$ in the definition of $U$ (A4, 3.2). $U<\infty$ on $\Omega$, because $\lambda=1$ is admissible for all slopes $|x|\le2.5$, and $x^2\le X\le3.1$ on $\Omega$.
- Not in the chain: $0.62$, Lemma M, A4 Section 6, `PLANAR_INTERFACE.md`, `certificate_Q.txt`, `planar_tables.txt`, and all numbers of `NOTE_A4.md`, Section 7.

`qcheck` prints with rounding upwards, therefore $0.5601$ and $0.08001$ in `run_56c.out` for the inputs $0.56$ and $0.08$.

## 3. All statements that rest on a computation

- **C1.** [A2], (1.4), third case: an explicit function of one variable $c\in[0.13,3]$ is smaller than $\pi$ (it is at most $3.1307$). Interval arithmetic, `code_A/verify_theorem4.py`, (V1). (The parts (V2), (V3) of this program are not used here.)
- **C2.** `PLANAR_LOWER.md`, inequality (5.1) for 291 cells of $\rho_0$ and all their subcells in $(R,r^*)$. Double precision; the errors of discretization are bounded in Sections 4 and 5 and included in the program, the rounding errors are bounded by hand in Section 6. `code_PL/run_lower.sh a`; smallest slack $0.0010$.
- **C3.** (Q) on $\Omega$ for `certificate_56c.txt`. Interval arithmetic, `code_Q2/qcheck.cpp`, 3588 cells (command in A4, Section 10).
  *Second, independent program for C3:* `code_A4/verify_q.py`, for the pair $(U^\sharp,L)$, where $U^\sharp$ is the table `planar_tables_56.txt` plus $0.003$. It needs **C4**: $a(S)\le U^\sharp$, ball arithmetic, `code_A4/upper_56.py`. One of the two ways is sufficient.

Nothing else in the chain rests on a computation. Evidence only: `verify_identities.py`, `check_program_terms.py` (numerical test of (2.6)), the checks in `PLANAR_LOWER.md`, Section 7, `PLANAR_UPPER.md`, Section 4, and `Q_CHECK.md`, Section 4.
