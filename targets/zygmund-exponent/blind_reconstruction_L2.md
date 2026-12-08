STATUS (2026-12-08, blind reconstructor, level 2): IN PROGRESS — verdict table preliminary; proofs being written up; numerics pending.

# Blind reconstruction (level 2) — target zygmund-exponent, claim Z3 (periodic Swiss cheese)

Curated by Paata Ivanisvili

Level: 2 (statements of the key lemmas, no proofs). Read: `blind_statements_L2.md`, `blind_statements.md`, `blind_reconstruction.md`
(level 1) and `code_blind/`, `NOTE.md` §§1–5 only, N93 (`data/pdf/arch_paper.tex`, l. 565–595 and 2905–2935 for the notions "order of an
exponential polynomial" and $EP^n_{\rm loc}$). Not read: `constructor_A.md`, `constructor_B.md`, `code_A/`, `code_B/`, NOTE §6, `AUDIT.md`,
`audit_hostile.md`, `code_audit/`.

## Verdict table (preliminary)

| Item | Verdict | Key idea |
|---|---|---|
| L-B0 | VALID | level-1 Lemma 1.2 uses $\mu(E_t)\ge\mu/2$ only at the given $t$ |
| L-B6 | VALID | $P_{>j}$ is $d_{j+1}$-invariant, so $E_t=V\cap P_{>j}$; loss $\le c_j\,nt$ with $c_j$ = number of components of the level-$j$ white set |
| L-B7 | VALID | $S_j+\frac Y{X-1}\le X(S_{j-1}+\frac Y{X-1})$ |
| L-B8 | (a) FALSE as stated (n+1 frequencies), true for $\le n$ frequencies; (b) VALID | counterexample: discrete Dirichlet kernel |
| L-B10 | VALID | reflect roots into the disc; $\prod_{\zeta^K=1,\zeta\ne1}(w-\zeta v)=\sum_l w^{K-1-l}v^l$ has modulus $\le K$ |
| Assembly | VALID | coarse-to-fine filling; $J_j$ = $J_{j-1}$ minus its first and last $d_j$-cell; $C_L=J_L$ is one arc |
| Z3 | VALID (given level-1 Z2(a)) | $C(E_{SC},\Lambda)\le C(C_L,\Lambda)(1+n(n+1))^L(1+8\cdot64^n/\mu)$ |
