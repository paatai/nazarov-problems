STATUS (2026-12-07 20:20 UTC): hostile audit (with literature check) of `constructor_A.md` v2 — IN PROGRESS (literature part
drafted; line-by-line checks drafted; numerics pending). Verdicts provisional until this line says COMPLETE.

# Hostile audit — constructor A (N107, twisted fixed and periodic points of the intersection body operator)

Audited version: `constructor_A.md` with status line "STATUS (2026-12-07 19:36 UTC): v2 (constructor A)", and `code_A/` as of 19:35 UTC.
Auditor files: this file and `code_audit/`.

## Literature (draft, see final version below)

Sources actually read (downloaded to /tmp only): MSY arXiv source (`/tmp/msy/noc2-I2K.tex`, all sections incl. §8 "Concluding
remarks" and Remark 1.4); MSY Oberwolfach abstract (OWR 58/2024); FNRZ arXiv v1 and Adv. Math. text; Lin arXiv:2611.23812 (all of
§1, §2.4, §7); Spektor arXiv:2607.09412; Lin–Xiong arXiv:2510.26381 (abstract); Saroglou–Zvavitch arXiv:1511.03381 (JFA 2016);
Ortega-Moreno–Schuster arXiv:2104.11552; Ortega-Moreno arXiv:2112.03729 (JFA 2023); Alfonseca–Kim arXiv:1304.3359 (CJM 2015);
J. Kim, PhD thesis (Kent State 2013); Lutwak 1988 (machine text extraction of the open-archive PDF; lossy — sections 5–12 partly
scrambled); OpenAlex citing lists of MSY (W4411975823, 16 works) and FNRZ (W1967705800, 21 works).

Findings so far:
- Projection-body analogue of Lemma 1 is classical ("class reduction"): $|\Pi K|/|K|^{n-1}\ge|\Pi^2K|/|\Pi K|^{n-1}$ with equality
  iff $\Pi^2K$ is homothetic to $K$ (Schneider 1987/1967; Lutwak 1990, 1993 for $\Pi_i$; Ortega-Moreno–Schuster Prop. 1 for Minkowski
  valuations). Proof: $V_1(K,\Pi L)=V_1(L,\Pi K)$ + Minkowski's inequality — the exact dual of constructor A's proof.
- Saroglou–Zvavitch (JFA 2016, proof of Thm 1.3) already combine this monotone ratio with local convergence of iterates and the
  equality case ("if $K$ is homothetic to $\Pi^2K$ then $\Pi^{2m}K\to K$, so $K$ is an ellipsoid") — the template of Theorems B/C.
- Lutwak 1988: Lemma (8.9) $\tilde V_1(K,IL)=\tilde V_1(L,IK)$ and (4.2) dual Minkowski are there (citations in constructor A are
  correct); Theorem (10.1) is proved by exactly this pair. In the (lossy) extraction no statement of $V(IK)^n\le V(K)^{n-1}V(I^2K)$
  was found.
- Lin arXiv:2611.23812, Lemma 7.1 (abstract two-Hölder "power step") at $m=n-1$: the second comparison (7.3) is *verbatim* Lemma 1
  (intermediate ratio $\|g\|_{p'}/\|Af\|_q^{q-1}\propto\beta(IK)^{1/n}$), with the same equality analysis; Lin states Theorem 1.2 for
  $1\le m<n$, so at $m=n-1$ (where $\mathbb I_{n-1}=\frac{n-1}{\sigma_n}I^2$) it gives monotonicity of $\beta$ along $I^2$ and "every
  periodic point up to dilation is a fixed point up to dilation" for $I^2$. Lin does not mention periodic points of $I$ itself, odd
  periods, or $GL$ twists.
- MSY (§1, after Cor 1.2) call Theorem 1.1 only "a partial answer" to the periodic-point question; Spektor (2026, §6.2) says
  "$I^mK=cK$ for $m\ge3$ remains open and appears to require a global, variational argument". So the reduction was not known to
  these authors.
- Alfonseca–Kim (CJM 2015, Thm 2; also Kim's thesis Thm 9.3): for symmetric convex bodies of revolution in dimension $n\ge N(\varepsilon)$,
  $d_{BM}(I^2K,B_n)\le1+\varepsilon$; with FNRZ this gives global convergence in that special case — partial precedent for Theorem B.
