STATUS (2026-12-07, blind reconstructor, level 1): IN PROGRESS — first save. Verdicts below are provisional until the
final save (proofs of T5, T6 and the numerics are being written).

# Blind reconstruction (level 1) — target intersection-twisted (N107)

Read: `targets/ROLES.md`, `targets/intersection-twisted/blind_statements.md`, `NOTE.md` §§1–3 only (lines 1–101), the FNRZ
sources `data/pdf/P068_arxiv.txt`, `data/pdf/P076.txt`. Not read: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`,
`AUDIT.md`, any audit file. Hence no comparison with the constructor's written proof is made here (forbidden on this pass).

## Verdict table (provisional)

| Claim | Verdict | Key idea |
|---|---|---|
| T1 | VALID | Lutwak's identity $\tilde V_1(K,IL)=\tilde V_1(L,IK)$ with $L=IK$ gives $\lvert IK\rvert=\tilde V_1(K,I^2K)$; Hölder with its equality case. |
| T2 | VALID (uses MSY) | $\beta$ is $GL(n)$-invariant and non-decreasing along $I$; $I^mK=TK$ squeezes $\beta(IK)=\beta(K)$, so $I^2K=cK$, so ellipsoid by MSY. |
| T3 | VALID (no MSY) | Same squeeze gives $I^2K=c'K$; compare with $cRK$ and take volumes. |
| T4 | VALID WITH FIXES | "iff" correct with $\lambda>0$ free (absorbed by dilating $A$, needs $n\ge3$); solution set must pin $\lambda=c_m(A)$, i.e. the volume. |
| T5 | VALID | Busemann + John + Blaschke: orbit in the compact Banach–Mazur compactum; cluster points $L$ have $\beta(IL)=\beta(L)$. |
| T6 | VALID (strong form) | Cluster points are ellipsoids + FNRZ (weak form); smoothing lemma: $I^p$ maps $\{B_n\subseteq L\subseteq MB_n\}$ to a relatively compact set. |

(Proofs follow; this file is being filled in.)
