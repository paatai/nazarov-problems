Curated by Paata Ivanisvili

# Status sentence for `paper/riesz-square-function` (22 December 2026, 04:38 PT; to be deleted after use)

The record of `targets/riesz-null-forms-integer` is written: `AUDIT.md` of the target; sheets N037, N041, N045, N050, N056. All five problems stay **partial**.

## 1. For `STATUS.md`
"Part A2 is on record (22 December 2026): hostile audit and blind reconstruction (level 1) both VALID; `targets/riesz-null-forms-integer/AUDIT.md`, sheet N041, 'What remains'."

## 2. For Section 1.8, last paragraph (replaces the prepared sentence)
The prepared sentence says "the only one whose form is non-negative for every $x$". In the paper forms are evaluated at measures, which are non-negative there. The theorem is about positive semi-definite kernels, that is, about real functions of any sign. Kernels whose form is non-negative only for measures are not excluded. So please use exactly this text:

```latex
For some of them such a kernel does not exist: if $s\ge62$ and $d-s\ge36$, or if $s\ge32$ and $d-s\ge60$, then the kernel $2(s-1)K(x-y)\cdot K(x-z)$ is the only one among all $B_x+N_x$ that are continuous functions of $p,q,r$, homogeneous of degree $-2s$, bounded in absolute value by a constant times $(\max\{p,q,r\}\min\{p,q,r\})^{-s}$, and positive semi-definite, that is, $\iint(B_x+N_x)(y,z)\rho(y)\rho(z)\,dy\,dz\ge0$ for all real $\rho\in C_c^\infty(\R^d\setminus\{x\})$ \cite{N041}. (This does not exclude kernels whose form is non-negative only for measures.)
```

"Such a kernel" refers to the two conditions at the end of the second paragraph of Section 1.8 (bounds of Lemma `lem:bounds`, multipliers bounded from below): the kernel $2(s-1)K(x-y)\cdot K(x-z)$ violates the first one.

## 3. Range (the sentences in the abstract and in Section 1.8 are correct as they stand)
Settled: all real 1 < s < d if d ≤ 50; all real 1 < s ≤ 13 in every dimension d > s; d−s ≤ 3; and for the 14 pairs (s₁,d₁) = (15,56), (17,56), (19,56), (21,53), (23,53), …, (37,53), (43,57), (49,57) all (s,d) with s = s₁, d ≤ d₁ or with s ≤ s₁−1, d−s ≤ d₁−s₁. For integers s this gives all d ≤ 52.
Left: d ≥ 51, s > 13, d−s > 3 (integers: d ≥ 53, n ≥ 14, d−n ≥ 4; the first open pair is n = 20, d = 53), minus the pairs above. The method is excluded only in the two ranges of the sentence and for s = 31, d ≥ 91 and s = 61, d ≥ 97; for the other pairs that are left it is not known whether a positive semi-definite kernel exists.
