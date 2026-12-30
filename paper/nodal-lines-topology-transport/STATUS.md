Curated by Paata Ivanisvili

# STATUS of paper/nodal-lines-topology-transport

**Status: DRAFT, paper audit pending**

"Large nodal lines and saddles with four long arms: topology and mass transport". Version 1.0, 30 December 2026, 10:29 PT. 18 pages, `amsart`, 24 references. Problem N091 (Nazarov and Sodin 2010, Question 6.2), second round, Parts D, D', E, F, G; also relevant for N093. N091 stays partial. The proofs use no computation.

| | |
|---|---|
| `main.tex` | md5 `fdd6c982f7b9a8cad367ef88ef68e3bb` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes.

## Results, and where the proofs come from

| theorem | claim of the target | proof in the paper |
|---|---|---|
| 1.1, 1.3 | D, D' | constructor; details of the nesting argument from the blind reader |
| Corollary 1.2 (conditional) | D.1 | constructor; the case of the sphere in the complete form of the hostile auditor |
| 1.4, Corollary 1.5 | G, G.1 | blind reader (it gives the divergence of the integral, a little more than the claim) |
| 1.6 | E | constructor, with the numbers checked by the hostile auditor |
| 1.7 | F | constructor; n >= 11 and the proof of Lemma 5.1 by stabilizers from the hostile auditor |
| 1.8(a) | F.1 | constructor |
| 1.8(b) | F.2, odd n | blind reader; it does not use Part B. Lemma 6.2 has a shorter proof by the integrator (no Gaussian correlation inequality) |
| Corollary 1.9 | – | follows at once from 1.8(b) and from the companion paper `nodal-four-arms-projective` |

Sources: `n091_R2_DE_audit_version.md` (md5 c8efdc10...), `n091_R2_F_audit_version.md` (a57c6baf...), `n091_R2_G_audit_version.md` (b0260053...); hostile audit `n091_R2_DEFG_audit_hostile.md` (77ae9fb6...), blind reconstruction `n091_R2_DEFG_blind_reconstruction.md` (6864a8cc...).

## Points that a paper auditor should attack
1. Section 6.3 and Lemma 6.4 (deterministic lemma: raise, lower, raise). Only the blind reader and the integrator have read this proof.
2. Lemma 6.2: the choice of the scales kappa_l.
3. Lemma 5.1 (homotopy types of the spaces of odd curves with marked points) and the extension over the simplices in Section 5.4.
4. Lemma 5.2: the case that the odd nodal line passes through the saddle.
5. Lemmas 3.3 and 3.4 (mergers, mass transport), and the use of [MRV23, Theorem 1.3].
6. Lemma 4.6: the density |z|^(-5) at short distance against the small determinant.
7. Credits: Russo 1978, Haggstrom-Peres-Schonmann 1999, Rivera 2021. Russo's paper itself was read only by the hostile auditor; the integrator checked the bibliographic data and the quotation of his Proposition 1 in Holroyd-Li.
8. The statements on what is open (Sections 1 and 7).

Not in the paper: an unchecked remark of the hostile auditor that alternative (b) of Corollary 1.5 holds without a condition (his Section 4.2, "Proposition G*").
