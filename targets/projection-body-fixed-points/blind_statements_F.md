# Blind statements F — projection-body-fixed-points (N108), sixth pass (type (𝒫_n) for every n; Lemma M)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_F.md`, `code_F/` (except
the certificate DATA files named below), `audit_hostile_F.md` or `code_hostile_F/`. You may read `NOTE.md`, `AUDIT.md` (sections before "Sixth
pass"), the verified earlier passes (`constructor_C.md`, `constructor_D.md`, `constructor_E.md`, `audit_hostile_CD.md`, `blind_reconstruction_CD.md`,
`audit_hostile_E.md`, `blind_reconstruction_E.md` and their code), the paper `paper/projection-body-fixed-points/main.tex`, and published literature.

**Setting.** Type $(\mathcal P_n)$, $N=n-1\ge2$ lines, normalized: $K=Z+C_0+\sum_{l=1}^ND_l+s_qI_{e_3}+\sum_ls_lI_{p_l}$ with $p_l\in E_3=e_3^\perp$
unit, pairwise independent, $\theta_{lm}=|p_l\times p_m|$; $Z$ a zonoid charging no great circle; $C_0\subset E_3$, $D_l\subset\mathrm{span}(e_3,p_l)$
two-dimensional origin-symmetric strictly convex planar zonoids; $s_q,s_l>0$. The unknowns and equations for $N=3$ are listed in
`blind_statements_E.md` (R2); for general $N$ the same formulas are claimed with all sums over $l,m\in\{1,\dots,N\}$ ($m\ne l$ where indicated).

**R1 (the general system).** For every $N\ge2$, if $\Pi^2K=cK$ then the unknowns (all strictly positive) satisfy the equations of
`blind_statements_E.md` R2 with $\{1,2,3\}$ replaced by $\{1,\dots,N\}$ (the $\kappa$-form: $\sigma_0=\kappa_0+4H_0$, $\sigma_l=\kappa_l+4H_l$, $c=4A_0\sigma_0=4A_l\sigma_l$).
Derive the structure of $\Pi K$ and each family of equations for general $N$ (show explicitly that no step uses the value of $N$), and test numerically on
explicit $(\mathcal P_n)$ bodies for some $n\ge5$.

**R2 ((𝒫₅) with free configuration).** Treating the six $\theta_{lm}$ ($N=4$) and the five masses as independent positive variables, the system of R1 has no
positive solution. You may use `code_F/cert_P5_free_homog.json` as DATA only: rebuild the polynomials yourself (masses and $\theta$'s as variables; any
grading/normalization you use must be derived by you), expand the claimed identity $\sum_r\lambda_rP_r=Q$ in exact integer arithmetic and check that $Q$ is
nonzero with nonnegative coefficients. Explain why treating the $\theta_{lm}$ as independent variables is legitimate (it only enlarges the set of
possible solutions).

**R3 (every $n$).** A single family of multipliers, given in `code_F/cert_uniform.json` (DATA only; inspect its orbit format), is claimed to give, for every
$N\ge2$ (masses $=1$, $t_{lm}$ free positive variables after a grading normalization that you must derive), a polynomial $Q^{(N)}=\sum_r\lambda^{(N)}_rP^{(N)}_r$
with nonnegative integer coefficients, nonzero. Verify the instances $N=2,\dots,7$ yourself (your own expansion of the orbits and your own polynomials),
and prove the statement for all $N$: e.g. show (a) every monomial of every residual involves boundedly many distinct line indices, (b) deleting the
variables with index $N$ maps the $N$-line residuals to the $(N-1)$-line residuals, (c) the coefficient of a fixed monomial $M$ in $Q^{(N)}$ is an affine
function of $N$ for $N$ large enough, and (d) the finite checks that then suffice. State precisely what you prove and what you verify by computation.

**R4 (Lemma M).** Conclude: no convex body of type $(\mathcal P_n)$, $n\ge3$, satisfies $\Pi^2K=cK$; hence (with Paper 94's Theorem A, proved for
$\Pi K=TK$) every solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism
$C\times[-1,1]$. State the exact scope.

For each Ri report: proved, false (counterexample), or not reconstructed; extra hypotheses; constants. Priority: R1, R3, R2, R4. Write
`blind_reconstruction_F.md` incrementally; code in `code_blind_F/`.
