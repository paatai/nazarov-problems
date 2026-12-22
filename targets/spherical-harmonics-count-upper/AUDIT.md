Curated by Paata Ivanisvili

# AUDIT — target `spherical-harmonics-count-upper` (N089; 22 December 2026, PT)

Second target for N089 (upper bounds). The first one, with the lower bounds, is `targets/spherical-harmonic-components` (8 December 2026).

## Verdict (22 December 2026, 06:39 PT): VERIFIED, N089 stays partial

| Claim | Hostile audit A | Blind reconstruction A |
|---|---|---|
| Theorem 1: $N(f)\le n/\sin\theta_n$; odd $n$: $N(f)$ odd, $\le1+(n-1)/\sin\theta_n$; $\kappa_N\le1/j_{0,1}$ | VALID | VALID |
| Corollary 2(a): $\kappa_N<\frac12\le\kappa_D$ | VALID | VALID |
| Corollary 2(b): harmonics with the maximal number of nodal domains are singular | VALID WITH FIXES (credits) | VALID |
| Corollary 2(c): $\max N=1,2,3,6$ for $n=1,2,3,4$ | VALID WITH FIXES (credits) | VALID |
| Theorem 3: almost minimal components are rare; $\kappa_N<1/j_{0,1}$ | VALID | VALID, different proof |
| Theorem 4(a): spheres $S^d$ | VALID | VALID |
| Theorem 4(b): flat tori | VALID WITH FIXES (credit, reference) | VALID, last term halved |
| Theorem 5 (supplement `constructor_A2.md`) | VALID, wording of the sheet text changed | VALID |

- **Hostile audit A:** `audit_hostile_A.md`, final 06:28 PT. No gap; all fixes are credits, references and wording. Own numerical tests in `code_audit_A/`.
- **Blind reconstruction A:** `blind_reconstruction_A.md`, final 06:19 PT, level 1 (hints not used), complete own proofs of all statements. Differences: Theorem 3 by a doubling lemma for spherical harmonics (growth controlled by the length of the nodal set) and a limit in which two almost minimal components become the same circle; for $n=4$ the example $x^4+y^4+z^4-\frac35(x^2+y^2+z^2)^2$ and a direct exclusion of $N=7$.
- **Third reading (recorder):** the doubling lemma, the second proof of Theorem 3 and the improvement of Theorem 4(b) were read and are correct. Since every component on the torus has length at least $\min\{2\pi j_{0,1}/\lambda,s\}$, the sum in Theorem 4(b) can be replaced by the maximum of its two terms; this form is on the sheet.

## Files

| File | md5 |
|---|---|
| `constructor_A.md`, audited version of 05:56 PT | 3d27bee5db7983b3058d04d1ff126034 |
| `constructor_A.md`, now, with the section "Errata after the audit" (nothing else changed) | 017b6f301c05f8702416a024da947048 |
| `constructor_A2.md`, 06:09 PT, unchanged | 2b04ed213471a15aec3cc5b109db25a0 |
| `audit_hostile_A.md` | b06befd3e14fd7c4bfbb2b0d32f454ce |
| `blind_statements_A.md`, `blind_statements_A2.md` | ecba85f2b32b64f30466d7c84fecd2fd, e90ff9e308d809afbbb47a21657df384 |
| `blind_reconstruction_A.md` | 53f779a22f6c22c160d7054dd3b33c9b |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical evidence only, not used in the proofs.

## Fixes

F1–F8 and S1 of the hostile audit are applied as errata E1–E9 at the end of `constructor_A.md` and in the text of the sheet; E6 also contains the improvement of Theorem 4(b).

## Known and new

- *Known:* length of the nodal set at most $2\pi n$ (Gichev 2009); lower bound for the perimeter of a nodal domain in the plane (Brüning–Gromes 1972; Bérard–Helffer 2014); its comparison with the total length, without constants (Jakobson–Mangoubi 2009, argument of Sodin); counting components by zeros on lines for the square and some tori (Jung 2020); Euler's formula and the invariant component (Leydold 1996); Harnack's bound, which gives $\max N$ for $n\le3$ and the singular maximisers for $n\le6$; six components in degree 4 (Leydold 1993).
- *New as far as we can tell:* the bound $n/\sin\theta_n$ and $\kappa_N\le1/j_{0,1}$; the strict inequality and Theorem 3(a); $\kappa_N<\frac12$; singular maximisers for $n\ge7$; $\max N\le6$ for $n=4$; Theorems 4 and 5. All ingredients of Theorem 1 are classical and its proof is half a page.
- The lower bound $(\frac12+o(1))n^2$ quoted in the source for the number of components holds only for nodal domains.

## Open

The value of $\kappa_N$ (now $\frac14+0.00108\le\kappa_N<1/j_{0,1}$) and of $\kappa_D$; an upper bound for $\kappa_N$ below $1/j_{0,1}$ with an explicit gain. Attempts that failed are listed in `SKETCH.md`.

Not recorded on the sheet: the remark in Section 8 of the hostile audit (eigenfunctions of the square), which was not checked a second time, and the local pattern with density $1/\pi$ in Section 5 of `constructor_A.md`.
