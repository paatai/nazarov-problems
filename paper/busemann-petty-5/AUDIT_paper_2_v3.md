# Paper audit 2, version 3 — Paper 95 (`paper/busemann-petty-5/`)

Auditor: paper auditor 2 (version 3). 2026-12-10, started 11:19 UTC, finished 11:46 UTC. Status: FINAL.

Files audited:
- `main.tex`, md5 `25c735cede74511b052c06ce73df7c30`, 178236 bytes (commit `d15a0564`).
- Working-tree `main.pdf`, md5 `cba889f22c7d7ba5952aaaf2f18e1d55`, 33 pages, 615645 bytes. It is not committed: HEAD still holds the
  version-2 PDF (md5 `1c08ee832bb9f05894d79fffd4b66677`), as the commit message ("PDF held back") says.
- `STATUS.md`, section 'Version 3', and `code/`.
- Base for the diff: version 2, commit `2052ba5c`, `main.tex` md5 `d532c4f5f21ad5882051fa22880051ee` (rechecked with `git show`).

Records consulted: `targets/ROLES.md`; `targets/busemann-petty-5-8/audit_hostile_C.md`, `blind_reconstruction_C.md` and
`blind_statements_C.md`; `AUDIT.md`, l. 108–159. I did not open the other auditor's report or folder.

## Verdict: PASS WITH FIXES

- There is no mathematical error in §6. I reconstructed every proof named in check 2 (§4 below).
- There are two required fixes, both text-only:
  - R1 (MINOR): one sentence in §8 now overstates what the moment identities would give for smooth solutions.
  - R2 (TRIVIAL): the reference [DHH14] has since been published.
- Markers, attribution and novelty statements agree with the records, and the hostile fixes F1–F3 are correctly incorporated.
- All seven new scripts rerun byte-identically, and all md5s and sizes match `STATUS.md`. Two independent exact tests of my own pass.
- The build is clean and all formalities pass.

## 1. Required fixes

A script confirmed that each Old string occurs exactly once in `main.tex`.

### R1 — MINOR (consistency, §8 "Higher dimensions", l. 1000)

In version 2 this sentence read "what is missing are the $k-1$ moment identities". There the identities, together with Theorem 5.14,
were what the analytic case lacked. Version 3 proves the analytic case without them (Corollary 6.10) and changed the sentence to "what
is missing for smooth solutions are …". As written, it says that the moment identities are all that smooth solutions lack. That
contradicts the paragraph after Lemma M$_6$ (l. 1006): "With Lemma M$_6$, Corollary 5.11 would give contact of infinite order … for
solutions in $\R^6$ that are smooth there; the smooth case would still need an analogue of Lemma F, that is, a proof that such a
solution crosses $E_{R,Z}$ only finitely often". It also contradicts Remark 6.14. The fix names what the identities actually give,
which is Corollary 5.11.

Old:
```
For even $n=2k+2\ge6$, what is missing for smooth solutions are the $k-1$ moment identities
```
New:
```
For even $n=2k+2\ge6$, what is missing for contact of infinite order of smooth solutions with $E_{R,Z}$ (Corollary~\ref{cor:contact}) are the $k-1$ moment identities
```

### R2 — TRIVIAL (bibliography, [DHH14], l. 1082)

arXiv:1412.0371 has been published as Discrete Comput. Geom. 58 (2017), no. 1, 1–29, doi:10.1007/s00454-017-9869-8. I checked the
DOI registry metadata, and the authors and title agree with the arXiv record. There is also a conference version: SoCG 2015, LIPIcs
34, 599–614, doi:10.4230/LIPIcs.SOCG.2015.599.

Old:
```
\emph{Realization spaces of arrangements of convex bodies}, preprint, arXiv:1412.0371, 2014.
```
New:
```
\emph{Realization spaces of arrangements of convex bodies}, Discrete Comput. Geom. \textbf{58} (2017), no.~1, 1--29; doi:10.1007/s00454-017-9869-8; arXiv:1412.0371.
```
The key [DHH14] may stay (see O4). The DOI cannot be broken across lines, so after applying the fix, check the log for an overfull box
in the bibliography.

## 2. Optional suggestions (not required)

**O1 — Remark 6.8(1), l. 857.** Convexity also enters through the identities $R=h(\pi/2)$ and $Z=h(0)$ of §2 (l. 307, from the
concavity of the width functions). They give the constant $C'=N_nZR^{n-1}$ in (Ik), through Proposition `prop:endpoints`, and they give
$F_k(1)=0$, since $H(1)=R$.
Old:
```
and Lemma~\ref{lem:crossing}, which is the only place where convexity enters.
```
New:
```
and Lemma~\ref{lem:crossing}, which is the only place where convexity enters apart from the identities $R=h(\pi/2)$ and $Z=h(0)$ of \S\ref{sec:reduction}, behind the constant in \eqref{eq:Ik} and $F_k(1)=0$.
```

**O1′ — Introduction, l. 178.** The same point applies here.
Old:
```
Convexity enters only through the crossing lemma, and the evenness of $n$ through the integer order of the kernel.
```
New:
```
Beyond the setting of \S\ref{sec:reduction}, convexity enters only through the crossing lemma, and the evenness of $n$ through the integer order of the kernel.
```

**O2 — Remark 6.3, l. 804 (the star-body part, marked †).** For a star body $M$, a point of the face $F(\operatorname{conv}M,u)$ need not
lie in $M$: the face can be a segment whose relative interior misses $M$. The proof needs $x_i\in M$ to get $|x_i|\le\rho_M(v_i)$.
Extreme points of the face do lie in $M$, so choosing them fixes this.
Old:
```
The first half of the proof holds for star bodies, with $h_M$ and $h_N$ the support functions of their convex hulls, but
```
New:
```
The first half of the proof holds for star bodies, with $h_M$ and $h_N$ the support functions of their convex hulls and with $x_i$ an extreme point of $F(\operatorname{conv}M,u(\theta_i))$, respectively of $F(\operatorname{conv}N,u(\theta_i))$, so that $x_i\in M$, respectively $x_i\in N$, but
```

**O3 — §8, l. 1014.** Proposition 6.15 is stated for $\R^6$, but §8 uses its last step for every even $n$. That step (if $\partial M$ is
real-analytic on the open arc, then the zeros of $\rho-1$ are isolated) does not depend on the dimension.
Old:
```
Lemma~N$_n$ holds if $\partial M$ is real-analytic on the open arc between the pole and the equator (Proposition~\ref{prop:N6M6}).
```
New:
```
Lemma~N$_n$ holds if $\partial M$ is real-analytic on the open arc between the pole and the equator, by the last step of the proof of Proposition~\ref{prop:N6M6}, which does not use $n=6$.
```

**O4 — label of [DHH14].** This is cosmetic. If R2 is applied, the label could become [DHH17]: move the entry after DHH16 and change
`\cite{DHH14,DHH16}` on l. 193 (which occurs once) to `\cite{DHH16,DHH17}`.

## 3. Check 1 — consistency after the change

I compared v2 and v3 and searched v3 for every occurrence of "analytic", "would", "conditional", "assuming" and "M$_6$".

Updated correctly:
- **Abstract (l. 53).** The analytic case is stated for every even dimension, for real-analytic support function or radial function.
  N112 is not claimed.
- **Theorem E(c) (l. 161) and the remark after it (l. 166).** (c) now states $K=E_{R,Z}$ unconditionally for $n=2k+2\ge6$ and $h$
  real-analytic near $[0,\frac\pi2]$. The remark says it is the case $n\ge6$ of Theorem G(b), and that the jets reduce it to the
  moment identities but cannot prove them.
- **Theorem G (l. 170–176) and the paragraph after it (l. 178).** See below.
- **Credits paragraph (l. 189).** It records that Theorem 5.14 of v2 stated "$K=E_{R,Z}$ if and only if the moment identities hold".
- **Paragraph after Corollary 5.9 (l. 580).** "Whether (5.7) holds for every solution is open", and for even $n$ it holds under
  finitely many crossings (Theorem G).
- **Remark 5.12.** The identities are "left open by the jets".
- **Theorem 5.14 and its proof (l. 630–643).** (b) is unconditional and proved by Corollary 6.10, and the proof notes that
  Corollary 6.10 does not use (a).
- **Comment after Theorem 5.14 (l. 646).** "A global count does: …".
- **Proof of Theorem E (l. 754).**
- **Remark 6.8(2) and Remark 6.14.**
- **§8.** The Lemma F paragraph (l. 996, new sentence citing Theorem G(a)), the paragraph after Lemma M$_6$ (l. 1006), "Accumulating
  crossings" with Lemma N$_n$ marked [open] (l. 1008–1014), "Odd dimensions", and "The problem".

Not updated correctly:
- **§8 "Higher dimensions" (l. 1000).** This is the one inconsistency; see R1.

Remaining v2-style conditional claims: none. The surviving conditionals concern genuinely open statements: Lemma F, Lemma M$_6$,
Lemma N$_n$ and Conjecture S.

There is no overclaim:
- N112 is stated as open.
- The new results are stated only for bodies of revolution in even dimensions, with finitely many crossings or real-analytic $h$ or
  $\rho$ near the closed quadrant.
- Odd $n$ (Remark 6.16, §8 "Odd dimensions") and accumulating crossings (Lemma N$_n$, [open]) are explicitly open.
- Proposition 6.12 is stated with its hypothesis $r_e\ne Z^2/R$, and l. 1014 says what is still needed when $r_e=Z^2/R$.

Numbering and cross-references (from the `.aux`):

| Labels | Numbers |
|---|---|
| `sec:crossings` | §6 |
| `lem:normals`, `lem:crossing`, `rem:crossing`, `lem:quadrant` | 6.1, 6.2, 6.3, 6.4 |
| `lem:intform`, `lem:rolle`, `thm:crossings`, `rem:crossnorm` | 6.5, 6.6, 6.7, 6.8 |
| `cor:crossE`, `cor:analyticE`, `cor:M6finite` | 6.9, 6.10, 6.11 |
| `prop:endsigns`, `prop:accum`, `rem:Cinfty`, `prop:N6M6`, `rem:oddcross` | 6.12–6.16 |
| `sec:numcross`, `sec:open`, `sec:code` | §7.8, §8, §9 |

The labels of §5 are unchanged (5.6, 5.10–5.12, 5.14, 5.15, 5.19). Every `\ref` resolves: the log has no undefined references and the
PDF text has no `??`. The "Organization" paragraph (§1.5) lists the new §6, and §9 lists the seven new scripts.

Theorem G against §6:
- (a) is Corollary 6.9 and (b) is Corollary 6.10, with identical hypotheses: $n\ge4$ even, an origin-symmetric convex body of
  revolution about the $x_n$-axis satisfying (BP5), $R=h_K(e_1)$ and $Z=h_K(e_n)$.
- The conclusions are identical too: in (a), either count finite implies $K=E_{R,Z}$, and otherwise both are infinite; in (b), $h$ or
  $\rho$ real-analytic on a neighbourhood of $[0,\frac\pi2]$ implies $K=E_{R,Z}$.
- The proof of Theorem G (l. 888–890) cites exactly these two corollaries.
- Theorem 6.7 is the normalized case $R=Z=1$.

## 4. Check 2 — the mathematics of §6, reconstructed

**Lemma 6.1.** I re-derived the auxiliary claim:
- If $\theta'<\theta$, then $\theta-\theta'<\pi$, and the two support inequalities give $\cos(\theta-\delta)\le0\le\cos(\theta'-\delta)$.
- With $\theta'-\delta\in[-\frac\pi2,\frac\pi2]$ this gives $\alpha_0=\delta+\frac\pi2\in[\theta',\theta]\subset(\phi-\frac\pi2,\phi+\frac\pi2)$,
  so $\langle x,u(\alpha_0)\rangle>0$.
- But $\langle x,u(\alpha_0)\rangle=\det(u(\delta),x)=\det(y,x)/|d|=-|x||y|\sin(\phi'-\phi)/|d|<0$, a contradiction.

The two ordering steps are correct: the bounds $0<\phi_i-\phi_{i+1}<\pi$ and $0<\phi_p-\phi_1-2\pi<\pi$ follow from
$|\phi_i-\theta_i|<\frac\pi2$. The proof is self-contained (F1).

**Lemma 6.2.**
- First half, with $L=\operatorname{conv}(M\cup N)$ and $h_L=\max(h_M,h_N)$:
  - For $\varepsilon_i=1$, $x_i\in F(M,u(\theta_i))\subset F(L,u(\theta_i))$ and $x_i\notin N$, so $\rho_N(v_i)<|x_i|\le\rho_M(v_i)$,
    since both bodies are star-shaped.
  - Lemma 6.1 applied to $L$ gives weak cyclic order. Strictness follows because consecutive $v_i$ (including $v_{2p},v_1$, as $2p$ is
    even) carry opposite signs.
  - The argument works for every $p$, so it also covers the infinite case.
- Polarity: $\rho_{M^\circ}=1/h_M$ and $h_{M^\circ}=1/\rho_M$, so $h_{M^\circ}-h_{N^\circ}$ has the sign of $\rho_N-\rho_M$, and
  $\rho_{M^\circ}-\rho_{N^\circ}$ has the sign of $h_N-h_M$. The chain via (S3) is correct.
- The value is even or infinite by (S1).

**Remark 6.3.**
- The notched disc of radius $\frac{11}{10}$ has $h-1\equiv\frac1{10}$, so the count is 0. Its $\rho-1$ follows the pattern $+,-,+$,
  so the cyclic count is 2.
- The first half extends to star bodies only with the choice of $x_i$ given in O2.

**Lemma 6.4.**
- The orbit of a quadrant sample carries the patterns $s,\bar s,s,\bar s$, with equal signs across each axis, which gives $\ge$.
- For $\le$: enlarge the sample by (S2) to the symmetric set together with the axis directions, glue at the axes, and move endpoint
  samples into $Q$ by continuity.

**Lemma 6.5.**
- $|f|\le cy^{-1/2}$.
- The ball satisfies (Ik) with the constant $N_n$ when $R=Z=1$.
- The substitutions $z=\sqrt y$, $s=\sqrt t$ and Cauchy's repeated-integration formula (Fubini) are correct.
- $(k-1)!F_k(1)=N_n\eta(1)=0$ because $H(1)=h(\pi/2)=R=1$.

**Lemma 6.6.**
- If $\int_a^b\phi\ne0$, then $\phi$ takes a value of that sign somewhere in $(a,b)$.
- $\Phi(0)=0$ gives the $m$ witnesses.
- $\Phi(1)=0$ gives the extra witness $y_{m+1}\in(t_m,1)$, with sign opposite to $\Phi(t_m)$. This is the $+1$.
- The case $S^-(\Phi)=0$ takes $m=0$, and the infinite case follows by (S1).
- "Defined at every point" is the right hypothesis for pointwise sign changes of $f$.

**Theorem 6.7.**
- Step 1 is Lemma 6.4 with $N=B^2$ and $e(\psi)=u(\frac\pi2-\psi)$.
- If $K\ne B^n$, then $\eta\not\equiv0$, by the symmetry $h(\pi-\alpha)=h(\alpha)$, so $F_k\not\equiv0$.
- The chain is $S(f)\ge S(F_1)\ge\dots\ge S(F_{k-1})\ge S(F_k)+1$: the second part of Lemma 6.6 is used only at the last link, where
  $F_k(1)=0$. For $k=1$ it is used directly on $f$.
- The signs are right: $f$ has the sign of $\rho(\arccos\sqrt y)-1$, $F_k$ that of $1-h(\arcsin\sqrt t)$, and both reparametrizations
  are monotone bijections onto $(0,\frac\pi2)$.
- Hence $S(\rho-1)\ge S(h-1)+1$, and together with equality both counts are infinite.

**Remark 6.8.**
- (1) is correct up to O1.
- (2) is correct: formal solutions with non-ellipsoidal data would cross infinitely often by Corollary 6.9.
- (3) is consistent with my second test, where equality $S(\phi)=S(J_k)+1$ holds in 476 of 720 step-function cases.

**Corollary 6.9.**
- $T$ commutes with the rotations fixing $e_n$, and (BP5) is $GL(n)$-invariant.
- $h_{K'}(e_1)=h_M(e_1)/R=1$.
- With $T_2e(\psi)=\lambda(\psi)e(\tau(\psi))$: $\lambda=(\sin^2\psi/R^2+\cos^2\psi/Z^2)^{1/2}$ and $\tan\tau=\frac ZR\tan\psi$.
  Differentiating gives $\tau'=\frac ZR\cos^2\tau/\cos^2\psi=1/(RZ\lambda^2)$, with $\tau(0)=0$ and $\tau(\frac\pi2)=\frac\pi2$.
- $\hat\rho(\tau(\psi))=\lambda(\psi)\rho(\psi)$ and $\hat h(\beta)=\lambda(\beta)h(\tau(\beta))$, using degree $-1$ and $+1$
  homogeneity.
- For the ellipsoid, $\lambda\rho_E=1$ and $\lambda\cdot(h_E\circ\tau)=1$, so the counts transfer by (S3), since $\lambda>0$ and $\tau$
  is increasing.
- I also checked the scaling of the equatorial curvature radius: $\hat r_e=r_eR/Z^2$, so $\hat r_e=1$ exactly when $r_e=Z^2/R$, which
  is the form used in §1 and §8.

**Corollary 6.10.**
- $\tau$ is a real-analytic increasing diffeomorphism of $\R$ mapping $[0,\frac\pi2]$ onto itself, so $\hat h$ (or
  $\hat\rho=(\lambda\rho)\circ\tau^{-1}$) is analytic on an interval around the closed quadrant.
- If it is not identically 1, it has finitely many zeros on the compact interval, and so finitely many sign changes.
- Analyticity on the closed interval is essential here; on the open interval, zeros could accumulate at the ends.

**Corollary 6.11.** Immediate from Theorem 6.7 and Corollary 6.9 ($r_e=1$ for $B^6$).

**Proposition 6.12.**
- (a): $h(\frac\pi2-\beta)-1=\frac{r_e-1}2\beta^2+o(\beta^2)$, from Proposition 5.6.
- The transfer claim, case $\tau=-1$: by polarity, $h_{M^\circ}\ge\rho_{M^\circ}=1/h_M>1$, so $\rho_M<1$.
- Case $\tau=+1$:
  - $w$ is the only normal at $w$, otherwise the symmetric normal cone would give $h_M\le1$ on an arc.
  - $M$ is strictly convex, so $x(v)$ is continuous.
  - The directions of $x(v)$ fill a punctured neighbourhood of $w$ by Lemma 6.1, and $\rho_M\ge h_M>1$ there.
- (c) follows from (b) because $F_k(t)=\frac1{(k-1)!}\int_0^t f(y)(t-y)^{k-1}\,dy$ has the strict sign $\sigma$ for small $t$.
- (d) follows from (c) by the transfer claim.

**Proposition 6.13.**
- (a): $H\in C^k(0,1]$, the zeros of $h^{(j)}$ accumulate at $\alpha^*$ by Rolle, and Taylor's formula gives
  $h-1=o(|\alpha-\alpha^*|^k)$. The support point is $h e+h'e'=e(\alpha^*)$.
- (b): I checked the identity $(k-1)!(g(s)-1)=2N_ns\Phi^{(k)}(s^2)$ against Lemma 6.5 by differentiating $k$ times.
- The mean value step ($m$ alternating values of $\Phi^{(j)}$ give at least $m-1$ sign changes of $\Phi^{(j+1)}$) passes the
  accumulation down to $g-1$ at $\sin\alpha^*$, that is, to $\rho-1$ at $\frac\pi2-\alpha^*$.
- Only this direction is claimed, and "The converse of (b) is not proved" is stated (F3).

**Remark 6.14.** Correct.
- In $\R^4$, $C^\infty$ meridians have infinite-order contact by Theorem C(c), so by Corollary 6.9 non-ellipsoidal ones cross
  infinitely often.
- For $n=6$ and $r_e=Z^2/R$, Proposition 6.12 does not apply, and Corollary 5.11 gives infinite-order contact.

**Proposition 6.15 and the ‡ sentence (l. 949, repeated in §8 l. 1014).**
- Suppose $r_e\ne1$. Then Proposition 6.12(a),(c) exclude accumulation of the sign changes of $h-1$ at the two ends.
- The contrapositive of Proposition 6.13(b), together with the hypothesis, excludes accumulation inside.
- By (S4) the count is finite, so $K=B^6$ by Theorem 6.7, and $r_e=1$, a contradiction.
- Analytic $\partial M$ gives analytic $\rho$, since the boundary is transversal to the rays from the interior point 0.
- These ingredients (Propositions 6.12 and 6.13 for $n=2k+2\ge6$, and Theorem 6.7 for all even $n$) give the ‡ sentence for even
  $n\ge8$ verbatim.

**Remark 6.16.**
- The odd-$n$ form is a Riemann–Liouville integral of order $\frac{n-2}2$.
- The minor identity $(t_1-y_1)(t_2-y_2)-(t_1-y_2)(t_2-y_1)=(y_2-y_1)(t_2-t_1)$ checks.
- For the example I recomputed by hand: $2(\sqrt{2/3}-\sqrt{1/3})-1.4\sqrt{1/3}=-0.32999\ldots\approx-0.330$ at $t=\frac23$, and
  $0.391820-0.7\cdot0.539454=0.014202\approx0.0142$ at $t=0.9$.
- The integral is positive near 0, so it has at least two sign changes, while $\phi$ has one.

## 5. Check 3 — markers and attribution

**† items.** The list in the credits (l. 191) matches the items marked `\onepass` in §6: Corollary 6.11, Propositions 6.12, 6.13 and
6.15, Remarks 6.14 and 6.16, and the star-body part of Remark 6.3. These are exactly the items the hostile audit checked and the blind
reconstruction did not.

**Unmarked items.**
- Lemmas 6.2 and 6.4 (for $N=B^2$), Theorem 6.7 and Corollaries 6.9 and 6.10 are the five results the blind reconstruction reproved.
- Lemmas 6.1, 6.5 and 6.6 are parts of those proofs, adopted from the blind reconstruction.
- Lemma 6.4 for two general doubly symmetric bodies follows at once from Lemma 6.2; its statement in this form was suggested by the
  hostile audit.
- Remark 6.8(3) is correctly marked `\numerical`.

**‡ sentence.** It is correct (§4) and appropriately marked as new in this paper.

**Hostile fixes.**
- F1: Lemma 6.1 has a self-contained proof, and [Sch14, Thm 1.7.4] is mentioned only in the credits, with the accurate remark that it
  does not state the planar fact.
- F2: Proposition 6.12(d) supplies the missing endpoint sign of $\rho-1$ near the pole, with the hostile audit's proof. The credit
  sentence ("a summary sentence of the write-up claimed definite signs of $\rho-1$ at both ends …") is accurate.
- F3: Proposition 6.13(b) is stated in one direction only, followed by "The converse of (b) is not proved". The credits say "only one
  direction is proved".

**Credits paragraph "Results added in version 3" (l. 191), checked against the records.**
- The hostile audit reports no fatal, serious or moderate error, and finds Theorem 6.7 and Corollaries 6.9–6.11 (its Theorem C1 and
  Corollaries 4.1–4.3) VALID.
- The blind reconstruction saw the statements R1–R5 (in `blind_statements_C.md`), including the optional hint and the optional
  accumulation statement, the record of the first two passes and the second version of the paper. It did not see the third-pass
  write-up or the hostile audit.
- `blind_reconstruction_C.md` ends after the remarks on R4 with no summary section, matching "reproved these five results and stopped
  before writing its summary; it did not reconstruct the optional statement".
- The items adopted from the hostile audit are accurately listed: the star-body example, the half-step example, [Zam81], and the
  general Lemma 6.4.

**Novelty (l. 193).**
- The novelty statements match the novelty table of the hostile audit (§5): the crossing lemma is new as far as it can tell and
  possibly folklore; Theorem C1 and Corollary 4.1 are new; Corollary 4.2 is new for $n\ge6$ and a new proof for $n=4$; Corollary 4.3
  and Propositions 4.4–4.5 are new.
- They also match the coordinator's record in `AUDIT.md`.
- The "may be folklore" caveat and the closest literature ([DHH14, DHH16], projective duality of conics) are stated.
- Proposition 6.15 is not a separate row of the hostile novelty table; see the coordinator list.

## 6. Check 4 — code

**Reruns.** I ran all seven new scripts single-threaded, two at a time, each from a fresh copy in `/tmp/bp5v3-audit2/runs/<name>/`,
with `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1` and `nice`. Every run had exit code 0 and empty stderr, and every output
is byte-identical to the stored `.txt`:

| Script | Wall time |
|---|---|
| `abel_half_step` | under 1 s |
| `exact_disc` | about 31 s |
| `exact_crossing` | about 61 s |
| `test_rolle` | about 70 s |
| `test_signchanges` | about 148 s |
| `exact_rolle` | about 150 s |
| `test_endtoend` | about 243 s |

The wall times come from file mtimes, because the machine's load average was about 9. They are not comparable with §9's times, and
this is not material.

**md5 and sizes.**
- All 14 md5s and byte sizes listed in `STATUS.md` (seven scripts and seven outputs) match the files in `code/`. They also match the
  origin copies in `targets/busemann-petty-5-8/code_C/` and `code_hostile_C/`.
- `code/` has 94 files, 632 KB in total, and none is over 1 MB.

**§7.8 numbers.** Every number in §7.8 agrees with the stored outputs:
- 500 pairs and 500 bodies at 6000 directions, with one near-tangency at $5\times10^{-7}$ in each family;
- 11488 exact pairs, of which 1488 are structured and 4500 doubly symmetric;
- 3277 witness sets, and 4500 polygons against the disc;
- 900 continuous functions, and 1434 polynomials with equality in 1241;
- 300 meridians.

**Independent exact tests (mine), in `code_audit2_v3/`.** Each was run single-threaded from a /tmp copy.

| File | md5 | Bytes |
|---|---|---|
| `exact_polygon_ellipse.py` | `26b386fcd7d455020dc20c24db28f71f` | 14129 |
| `exact_polygon_ellipse.txt` | `49856ca95d5de186ce6b6b64cf2d7e7b` | 1459 |
| `exact_rolle_steps.py` | `e5b50e22caa965f0058c102b49734cde` | 5994 |
| `exact_rolle_steps.txt` | `c83f21c9fbbc85c2780860aa058365a1` | 1923 |

1. `exact_polygon_ellipse.py` (8 s): Lemmas 6.2 and 6.4 for convex polygons with rational vertices against ellipses. The third pass
   tested polygon pairs; this test uses a curved second body.
   - Method, in exact rational arithmetic:
     - On each cone of the polygon's normal fan, $h_M-h_N$ has the sign of $h_M(u)^2-u^{\mathsf T}A^{-1}u$.
     - On each vertex cone, $\rho_M-\rho_N$ has the sign of $u^{\mathsf T}Au-\|u\|_M^2$.
     - With $u=(1-t)a+tb$ these are quadratics in $t$. Sampling at the cone ends, at the vertex of the parabola and at the axis
       crossings gives monotone pieces, so the counts are exact.
   - Results:
     - 1500 polygons against rotated ellipses: 0 mismatches; cyclic counts up to 8.
     - 1500 doubly symmetric polygons against axis-parallel ellipses: 0 mismatches and 0 failures of $S_{\rm cyc}=4S_Q$ or
       $S_Q(h)=S_Q(\rho)$.
     - 975 bodies in the setting of Theorem 6.7 ($R=Z=1$, against the unit disc, including vertices on the circle and tangent edges):
       0 mismatches and 0 failures; counts up to 28.
     - Hand cases: the square against the disc gives 0, the diamond 0, $0.8\cdot$square 8, and the square against the ellipse
       $(1.3,0.9)$ gives 4.
     - A floating-point cross-check found no sampled count above the exact one.
2. `exact_rolle_steps.py` (95 s): Lemma 6.6 and the chain of Theorem 6.7 for discontinuous data, with rational breakpoints and values.
   The third pass used polynomials and continuous functions.
   - Setup: $\phi$ is a step function, $J_j(s)=\int_0^s\phi(z)(s^2-z^2)^{j-1}dz$, and $J_k(1)=0$ is enforced exactly through the last
     value.
   - Counting: $S^-(J_j)$ is computed exactly from odd-multiplicity real roots on each piece (square-free decomposition and exact
     root counting) plus sign switches at breakpoints (first nonvanishing one-sided derivative).
   - Result: 720 cases ($k=1,\dots,4$; 480 with uniform breakpoints and 240 with breakpoints clustered near 1), 0 skipped, 0 violations
     of $S(\phi)\ge S(J_1)\ge\dots\ge S(J_k)+1$, and equality $S(\phi)=S(J_k)+1$ in 476 cases.

## 7. Check 5 — build and formalities

**Build.**
- Four `pdflatex` passes in `/tmp/bp5v3-audit2/build/`: every pass exited with 0.
- The log has 0 errors and 0 warnings (the only match for "warning" is the description line of the `infwarerr` package), 0 overfull
  or underfull boxes and 0 undefined references, and there is no `??` in the PDF text.
- The rebuilt PDF has 33 pages and 615645 bytes, the same as the stored `main.pdf`, and its `pdftotext -layout` text is identical.
  Only the md5 differs (`b90c5b804d813dae4711ee9f7e28028d`), because of timestamps.

**Author and acknowledgment.**
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 47) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 6).
- `pdfinfo` reports Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- The acknowledgment sentence prescribed in `ROLES.md` appears exactly once, verbatim.

**Names, addresses and links.** A case-insensitive search found no other company or product name, no e-mail address, no
affiliation or address, and no `\url`, `\href`, `http` or `www`.

**New references.** Version 3 adds exactly three: DHH14, DHH16 and Zam81. No entry was removed or changed, every entry is cited, and
no citation is missing.
- DHH16 is correct: Trans. Amer. Math. Soc. 368 (2016), no. 5, 3271–3303; doi:10.1090/tran/6437; arXiv:1307.0909, with title and
  authors matching.
- Zam81 is correct: J. Austral. Math. Soc. Ser. A 31 (1981), no. 4, 456–458. Its abstract ("if two convex curves are internally
  tangent … in most cases they also cut each other infinitely many times") supports the use on l. 1014.
- DHH14 is out of date; see R2.

## 8. For the coordinator

1. The verdict is PASS WITH FIXES, with two text-only fixes and no change to statements or proofs. R1 is one sentence in §8. R2 is one
   bibliography entry; after recompiling, check for an overfull box at the unbreakable DOI.
2. Proposition 6.15 comes from the third-pass write-up's §8 ("Lemma N$_6$ implies M$_6$"). The hostile audit (§2.14) validates it but
   does not list it in its novelty table. The paper's "Propositions 6.12–6.15 are new as far as we can tell" therefore extends the
   label to 6.15 on its own authority. This is reasonable, since 6.15 is an immediate consequence of 6.7, 6.12 and 6.13, but the label
   is inherited rather than separately assessed.
3. The rerun wall times were longer than in §9 because of machine load (load average about 9). The outputs are byte-identical.
4. My rebuilt PDF differs from the stored one only in its md5, not in size or text. The working-tree `main.pdf` (md5 `cba889f2…`) is
   the one audited. It is uncommitted, and HEAD holds the version-2 PDF; I did not modify it.
5. [DHH14] has both a conference version (SoCG 2015, LIPIcs 34) and a journal version (Discrete Comput. Geom. 58, 2017). R2 uses the
   journal version.
6. My two independent exact tests (§6) are stored in `code_audit2_v3/`. If wanted, they could be cited in §7.8 or §9; this is not
   required.
7. The optional suggestions O1–O3 are wording points. O2 is a genuine gap in the stated extension to star bodies, but it sits in a †
   remark and is not used anywhere.

## Confirmation of revision 1

Auditor: paper auditor 2 (version 3). 2026-12-10, 11:51–11:57 UTC.

Files checked:
- `main.tex`, md5 `40a070407ec73e5c3b1cfec6ce112370` (commit `67915e82`; the working tree is identical).
- Working-tree `main.pdf`, md5 `f0753e041451d3beea1bf757e26a00be`, 33 pages.
- The diff against the audited `25c735cede74511b052c06ce73df7c30` (commit `d15a0564`), and `STATUS.md`, section 'Version 3, revision 1'.

**Verdict: PASS.**

**(a) My two required fixes are resolved.**
- **R1.** l. 1000 now reads: "what is missing for smooth solutions to have, as in $\R^4$, contact of infinite order with $E_{R,Z}$ at
  the pole and the equator (Corollary~\ref{cor:contact}) are the $k-1$ moment identities".
  - This states exactly what Corollary 5.11 gives.
  - "As in $\R^4$" is right: by Theorem C(c), smooth meridians in $\R^4$ have this contact with no moment condition, since $k-1=0$.
  - The sentence no longer conflicts with l. 1006 ("the smooth case would still need an analogue of Lemma F").
- **R2.** The entry is now keyed and labelled [DHH17], with exactly the published data I verified: Discrete Comput. Geom. 58 (2017),
  no. 1, 1–29; doi:10.1007/s00454-017-9869-8; arXiv:1412.0371.
  - It is placed after DHH16, so the labels run Day47, DHH16, DHH17, FNRZ11.
  - l. 193 cites `\cite{DHH16,DHH17}`, and no `DHH14` remains in `main.tex`.
  - This also settles my optional O4.

**(b) The new sentence in the novelty paragraph (l. 193) is correct.**
- I checked it against the arXiv source of DHH16 (arXiv:1307.0909v2; the publisher's PDF returned HTTP 403). The footnote is attached
  to "Here we confirm the conjecture of Pach and Tóth" in §1.3, "The Pach–Tóth conjecture", and reads in full: "Their original
  formulation of generalizing the non-crossing condition is by bounding the number of common boundary points among any two bodies,
  but it is easily seen that this is implied by bounding the number of common supporting tangents."
- The quoted fragment is verbatim, the location is right, and "without proof" is accurate. The paraphrase follows the footnote's
  literal wording.
- The mathematics is correct:
  - Two convex bodies with a common interior point lie on the same side of every common supporting tangent. So the common tangents
    are the zeros of $h_M-h_N$, and the common boundary points are the zeros of $\rho_M-\rho_N$.
  - In general position these zeros are sign changes. "Finitely many tangents implies finitely many common boundary points" is then
    the finiteness form of $S^-_{\rm cyc}(\rho_M-\rho_N)\le S^-_{\rm cyc}(h_M-h_N)$.
  - The qualifier "in general position" is needed, and the sentence has it. Degenerate pairs violate both implications:
    - a triangle whose top edge lies inside the top edge of a rectangle, and which pokes out below it, has three common tangents and
      infinitely many common boundary points;
    - nested bodies sharing only a vertex of the outer one have one common boundary point and infinitely many common tangents.
- Observation, with no change required: in context, the authors use the footnote to say that their theorem, which assumes a bound on
  common tangents, implies the Pach–Tóth formulation, which assumes a bound on common boundary points. That needs the converse
  geometric implication, which is the finiteness form of the other inequality, $S^-_{\rm cyc}(h_M-h_N)\le S^-_{\rm cyc}(\rho_M-\rho_N)$.
  Because the sentence says "one of the two inequalities", it is correct under either reading.

**(c) Nothing else changed.**
- `git diff d15a0564 67915e82` on `main.tex` changes 4 lines (+4/−4):
  - l. 193: the citation and the new sentence;
  - l. 1000: R1;
  - the DHH14 entry (l. 1082) removed, and the DHH17 entry inserted after DHH16 (l. 1084).
- `code/` is unchanged. The other changes in the paper folder are the two audit reports, the two audit code folders and the
  revision-1 section of `STATUS.md`, which matches the diff.
- My report and scripts as committed are identical to my working copies.

**(d) Build.**
- Four `pdflatex` passes in `/tmp/bp5v3-audit2/build_r1/`, each with exit code 0.
- The log has 0 errors, 0 warnings, 0 overfull or underfull boxes and 0 undefined references, and there is no `??` in the text.
- The PDF has 33 pages and 615709 bytes, the same size as the working-tree `main.pdf`, and its `pdftotext -layout` text is identical
  to that file's. Only the md5 differs (`69296404cc1323e7e7c15bdcee3a4ddb`), because of timestamps.
- PDF author: "Curated by Paata Ivanisvili". The new sentence and the DHH17 entry render correctly.
