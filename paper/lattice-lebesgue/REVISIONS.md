# Revisions — paper/lattice-lebesgue

## Round 1 (2026-12-07 08:35 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/llp_main_before_rev.tex; code and output before as /tmp/example_o_before.py, /tmp/example_o_before.txt.
After: `main.tex` md5 38293c88191cf8805b9b7f0e569a432a, `main.pdf` md5 afced374dc7f58c5e618c9d3e11cc519 (16 pp.),
`code/example_o.py` md5 810721ea…, `code/example_o.txt` md5 44d5f81f…. Line numbers refer to the audited version.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Corollary 2.6, l. 252 | "if $W$ is bounded, $\bar B(x_0,r)\subset W$ and …" |
| Audit 1 R2 (required) | after Corollary 1.6, l. 142 | "In case (d), (H) is asserted only in the direction $\xi$; Remark … shows that it may fail in other directions." |
| Audit 1 R3 + audit 2 R1 (required) | Table 1; §8 Method, l. 585 | `code/example_o.py` rerun with grid factor $f=8$ for all $N$ (M = 6152, 9224 for N = 256, 384; 2 min 48 s single-threaded); every entry rounded once from the full-precision values (6.28 at N = 16, 16.00 at N = 384; rows N = 256, 384: 10.49/30.87/26.22 and 11.57/36.93/29.58, as audit 2 predicted); Method: "the grid factor is $f=8$. For the square the grid values differ from the exact values $\|\{0,\dots,N\}\|^2$ by less than $0.004$ for every $N$ in the table, and for $W_O$ …" (checked: errors −0.0016, +0.0006, +0.0009, −0.0001, −0.0021, −0.0035) |
| Audit 2 R2 (required) | §8 single-point additions, l. 614; l. 585 | single_flip_check rerun with M = 64·2N and 128·2N: minima 0.24524/0.24512 (N = 8) and 0.24818/0.24802 (N = 12); text: "computed the norm on the grid with $M=64\cdot2N$ points in each coordinate ($M=1024$ for $N=8$ and $M=1536$ for $N=12$; doubling $M$ changes the smallest increase by less than $0.0002$). The smallest increase was $0.245$ for $N=8$ and $0.248$ for $N=12$. Thus, in these cases, $Q_N$ is a strict local minimum of the norm under the addition of a single point of this box, …"; l. 585: "while the grid with $M=256$ gives $3.3550$ and the grid with $M=1024$ gives $3.3575$" |
| Audit 1 R4 + audit 2 R3 (required) | §1.2, l. 85; l. 142; bibliography | Travaglini: polyhedra/polygons "that contain the origin in their interior"; "the two-sided bound of order $\ln^nN$ holds in every dimension; Travaglini [Tr, Theorem 1] attributes it to Podkorytov [Po] and gives another proof, in which the lower bound comes from Yudin's argument localised at a vertex"; new \bibitem [Po81] (Vestnik Leningrad. Univ. 1980, no. 1, 51–59; English transl. Vestnik Leningrad Univ. Math. 13 (1981), 69–77; cited after [Tr] and [Li]); \cite{Po} added to "Corollary (c) is known" |
| Audit 1 O1 | Table 1 | last column with three decimals (1.113, 1.012, 0.953, 0.953, 1.004, 1.043); "rounded to two decimals (the last column to three)" |
| Audit 1 O4 | proof of Cor. 1.6(b), l. 476 | "$p=(p_1,\varphi(p_1))$, because $p\notin\Omega$ while the open set $\{y\in V:y_2<\varphi(y_1)\}$ does not meet $\bar\Omega$" |
| Audit 1 O5 = audit 2 O6 | §8 Reading | "about $2.16\ln N$ for $N\ge64$ ($H(W_O)/\ln N$ lies between $2.15$ and $2.27$ for all $N$ in the table)" |
| Audit 1 O6 | l. 142 | "(neither convex nor connected)" instead of "(a larger class than ours)" |
| Audit 1 O7 + audit 2 O5 | abstract | "For $n\ge2$ the conjecture is open."; "to polygons (for polygons the bound is known)" |
| Audit 1 O8 | bibliography, §1.4 | [Po81] added (see R4) |
| Audit 2 O1 | Remark 6.2(a) | "(indeed with any $\eps<1$, since $d(N)=N^{o(1)}$)" |
| Audit 2 O3 | Remark 7.3 | "So a proof of $(\mathrm Q^*_2)$ along these lines would have to show that …" |
| Audit 2 O4 | §7.1, l. 523 | "… defeats all three when such tips are the extreme points of $W$ in every direction, as for the set $W_O$ below." |
| Audit 2 O7 | bibliography [JS23] | journal version added (Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76), cited from the arXiv version |
| Code | `code/example_o.py` | f = 8 for all N; single-point grid factors 64 and 128 (M = factor·2N); table rows printed with each entry rounded once |

Not applied (optional): audit 1 O2 (rename the integer corner), O3 (letter for the index in Lemma 2.8); audit 2 O2 (sharper C₁), O8, O9.
Build: three pdflatex passes, 0 warnings, no over/underfull boxes; metadata unchanged.

## Round 2, part 1 (2026-12-07 08:52 PT), after the round-1 re-reviews
| Request | Location | Change |
|---|---|---|
| Audit 2 RR1 (required) | §8, l. 582; `code/example_o.py` | "(single-threaded, about three minutes)"; the script now also prints the square's grid values against the exact values $\|\{0,\dots,N\}\|^2$ (differences −0.0016, +0.0006, +0.0009, −0.0001, −0.0021, −0.0035) and $\|Q_8\|=3.3550$ on the grid $M=256$; output regenerated (identical to the previous output apart from these two added blocks; 2 min 53 s) |

Pending (round 2, part 2): audit 1 R5 — Example O is not an open case (Travaglini's vertex localisation); the abstract, §1.4, §7 and Problem 9.1 will
be rewritten in version 2 together with constructor B's localization results once they are verified.
