Curated by Paata Ivanisvili

# Correction to `constructor_A.md`: the theorem is not new

Constructor A, Tuesday 22 December 2026, 05:08 PT. `constructor_A.md` (md5 e05948dadb6c267a6466ac8d65ce17c5) is unchanged.

**Duplicate.** Theorem 1 of `constructor_A.md` ($b_\rho<0$ for $2j<\rho\le2j+\eta_0$, hence variance of exact order $n^2\log n$ and a central limit theorem without a condition) is contained in **Proposition N** of `targets/nodal-small-components-clt/AUDIT.md`, recorded on 22 December 2026 at 03:02 PT, proof in Section 4 of `audit_hostile_A.md` there, second check in `second_check_proposition_N.md`. Proposition N is stronger: it gives $b_\rho=-(\frac7{48}+o(1))K^2\nu_\rho(0)$, $K=\frac{\log(1/D)}{\log\log(1/D)}$, $D=\rho-2j\downarrow0$. Here there is only the upper bound $b_\rho\le-cK^2\nu_\rho(0)$.

**Statements in `constructor_A.md` that are wrong or outdated.**
1. Status paragraph: "Whether $b_\rho\ne0$ was open." It was decided near $2j$ by Proposition N.
2. Section 9: "leaves open whether $b_\rho\ne0$"; "Theorem 1 decides this"; "*New as far as we can tell:* Theorem 1; …; the comparison of the odd modes with the free field through log-concavity and averages over rotations". Proposition N has the result, and its proof uses scale invariance and the same log-concavity argument.
3. Section 11: the proposed text for the sheet is not needed.

**How this happened.** The web was searched for earlier results, the records of this project were not. `constructor_A.md` was written without knowledge of Proposition N and of its proof.

**What remains.** An independent proof of the sign. The AUDIT record says that Proposition N has one independent line-by-line check and no blind reconstruction; the present report can serve as an independent derivation of the sign, not of the constant. The differences: the even mode at the threshold is not controlled at all, because the fourth-order expression is negative whatever it does (Section 6, Step 3); the free modes are removed one after the other with explicit exponents (Proposition 5.5).

**Consistency of the constants.** If the modes at the threshold are bounded, the formula of Section 6 gives $3b_\rho/\nu_\rho(0)\approx-(\mathsf e^2+2\mathsf e\mathsf o-\mathsf o^2)$ with $\mathsf e\approx\frac K2$, $\mathsf o\approx\frac K4$, that is, $-\frac7{16}K^2$. This is $b_\rho\approx-\frac7{48}K^2\nu_\rho(0)$, the constant of Proposition N.
