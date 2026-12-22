Curated by Paata Ivanisvili

# Blind reconstruction, level 1: problem N091, target `nodal-large-components`

FIRST VERSION (verdict table and route only; the full proofs follow in the next version).
Read: `blind_statements_A.md` (md5 8f7bde4773eaf3a5ab4d1553f14fd542) and the rules. Nothing else of this target was opened.

| Statement | Verdict |
|---|---|
| Theorem 1 (sphere, second moment, all levels) | VALID |
| Theorem 2 (plane, rotation-invariant spectral measure in an annulus) | VALID |
| Corollary 3 (a), (b), (c) | VALID |
| Proposition 4 | VALID, with $c_0=1$ |

**Route.** Let $M_r$ be as in Theorem 2, $\lambda_r$ the mean maximal number per unit area of non-overlapping arcs of span $r$, $\Lambda_r=r\lambda_r$, $A_r=\|M_r\|_2/r$.
1. Cutting an arc of span $Kr$ into arcs of span $r$ gives $\Lambda_{Kr}\le\Lambda_r$ for integers $K$, without loss of a constant.
2. *Concentration.* For a functional of the angular modes $|m|\le M$ of the field about a point, the average over the translates in a disc of radius $\ell$ has variance at most $CM/\ell$ times the variance of the functional. (Chaos expansion, and the norm of an averaged projection in ONE variable.) Functionals of the level lines at scale $r$ depend, up to errors $r^{-4}$, only on the modes $|m|\le Cr$.
3. Hence $A_{Kr}\le C(\Lambda_r+K^{-1/2}A_r)$.
4. *Isotropy against straightness.* If $\Lambda_{Kr}>(1-\delta)\Lambda_r$, then most arcs of span $Kr$ are almost straight, and because they do not cross, they are almost parallel in discs of intermediate size. By 2. and isotropy the directions in such a disc are equidistributed, up to an error relative to $A_r$. So $\Lambda_{Kr}\le(1-\delta)\Lambda_r$ or $\Lambda_r\le\eta A_r$.
5. Steps 3 and 4 give $A_r\le Cr^{-c}$.
