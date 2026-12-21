Curated by Paata Ivanisvili

# kodaira-lower-tail (N095(b), real algebraic ensembles) — Hostile audit A

Audited: `targets/kodaira-lower-tail/constructor_A.md` (md5 c51623ecc8e7b71667daf282f16bb63a, 1032 lines, "Complete version saved
Mon Dec 21 07:32 AM PST 2026"; md5 and line count re-verified at 07:52 and 08:17 PT) and `targets/kodaira-lower-tail/code_A/`
(`toric_cp1.py`, `pitt_sign.py`, `toric_cp1_out.txt`, `toric_cp1_out2.txt`, `pitt_sign_out.txt`). Audit code and outputs:
`targets/kodaira-lower-tail/code_audit_A/`.

Labels used below: "constructor" is `constructor_A.md`; "(K1)", "(K2)", "Lemma 7.1", etc. refer to its numbering; "Kostlan source" is the
verified folder `targets/kostlan-lower-tail/`; the item will be N095 item (15) (the constructor calls it "(N)").

## 0. Reading record

- Protocol `targets/ROLES.md` (hostile auditor).
- Constructor, all 1032 lines: first pass 07:37–07:38 PT; second pass, section by section, 07:38–07:58 PT; §§0.2, 2, 11′–12′, 14–17
  re-read 08:05–08:18 PT.
- `code_A/`: both scripts and the three outputs, read in full.
- The N095 sheet `problems/N095-*/problem.tex` (515 lines, md5 5b57903a99bca68072208538e697885c, unchanged during the audit): items
  (1), (8), (13), (14); the proof-in-brief paragraphs for (8), (13), (14); the credit paragraphs; "Still open"; the audit record; the
  bibliography.
- Kostlan source, all in `targets/kostlan-lower-tail/`: `constructor_A.md` §§5–12′ (in particular Corollary 7.3, §9, Lemmas 10.1–10.2,
  11.1–11.4, §12, §12′ and Proposition B); `blind_reconstruction_A.md` §5 (Lemmas 5.1–5.8), §6.1, §6.2 (Proposition 6.1); `AUDIT.md` in
  full (it records `audit_hostile_A.md`, `audit_hostile_A2.md` and `blind_reconstruction_B.md`).
- `targets/trig-lower-tail/AUDIT.md` in full, and `targets/trig-lower-tail/blind_reconstruction_A.md` §§2–4 (Lemmas 1–8, the proof of Y2
  and its Remark 4, the lower-deviation route of NS09).
- `targets/kodaira-lower-tail/AUDIT.md` (coordinator record).
- Not opened: `targets/kodaira-lower-tail/blind_statements_A.md`, `targets/kodaira-lower-tail/blind_reconstruction_A.md` and
  `targets/kodaira-lower-tail/code_blind_A/` (all three appeared in the folder during the audit; only the directory listing was seen),
  `targets/ns09-lower-tail/`, `targets/TENTH_PASS_CANDIDATES.md`.
- Third-party sources, downloaded to `/tmp/kaudit/` only (nothing third-party is stored in the repository): TeX sources of Dai–Liu–Ma
  arXiv:math/0404494; Ma–Marinescu arXiv:1310.3776 and arXiv:1302.2346; Nazarov–Sodin arXiv:1507.02017 and arXiv:0706.2409; Royen
  arXiv:1408.1028; Latała–Matlak arXiv:1512.08776; Ancona arXiv:1806.10481 (with its `.bbl`); Gayet–Welschinger arXiv:1207.1579;
  Ancona–Gass–Letendre–Stecconi arXiv:2501.10226; the text of Ancona's habilitation memoir (Université Côte d'Azur, defended 7 February
  2025), from a web search; arXiv API abstracts for the searches of §6; DOI registry metadata for the bibliographic checks of §6.4.

## 1. Overall verdict

**VALID WITH FIXES.**

No logical gap was found in the proofs of Theorem A′ (including its double-cover form), Corollary A″, Proposition B, Corollary 14.1,
§14.2 or Lemma 14.2, or in the comparison with item (8) as it is written in §0.2(c) and Remark 12.2′(d). Every external theorem is
quoted with hypotheses that cover the use, up to one slip (the inequality in Ma–Marinescu's curvature hypothesis is strict, F2). One
stated constant is false (Corollary 7.1′(b), F1); every use of it needs only a bound uniform in the base point and the degree, which
Lemma 7.1 gives, so no conclusion changes. The numerics were reproduced independently, by exact Kac–Rice means and by a Monte Carlo with
a different zero counter, with negative controls (§5).

The required changes are in the sheet text and the credit:

- the sentence "(N) is equivalent to (8)" is not correct for the item as worded in §16, which omits the double-cover form (F3);
- the mean in Corollary A″ is not new: in this generality it is a consequence of NS16 Theorem 3 that the literature already states and
  attributes to Nazarov–Sodin, and for $m=1$ it is Gayet–Welschinger's (F4);
- the lower tail also follows, by a shorter proof, from the lower-deviation step of NS09 (§7 below). So, exactly as for item (13), no new
  probabilistic method can be claimed, and the credit sentence "For $m=1$ the probabilistic mechanism is that of BDFZ20" must be replaced
  (F5);
- the numerics record needs two corrections (F6).

The lower-tail statement itself is **NEW AS FAR AS WE CAN TELL** for all $(X,L,h)$ other than Kostlan's ensemble (§8).

## 2. Verdicts on the claim ledger (§0.4 of the constructor)

| # | Claim (short) | Verdict | Failing step or comment |
|---|---|---|---|
| 1 | Real structure; model kernel $e^{-\lvert u-v\rvert^2/2}$ in $\mathbf g$ (§4) | VALID | Lemma 4.1(a)–(g) re-derived (§4.2 below). |
| 2 | White-noise representation; finite-range $F_r$, remainder $G_r$ (§6′) | VALID | Not needed by the shorter proof of §7. |
| 3 | Uniform local limit; $C^3$ remainder bound; decay of $G_r$ (§7′) | VALID WITH FIX F1 | Corollary 7.1′(b) (line 378) "$\operatorname{Var}\partial^\alpha f^{(x)}(u)\le2$ for $\lvert\alpha\rvert\le3$" is false for $\lvert\alpha\rvert\in\{2,3\}$ and large $d$ (limits $3$ and $15$); Corollary 7.3 (lines 412–413) and Lemma 11.1′ (line 563) inherit it. Only a uniform bound is used. |
| 4 | Atlas cells, colouring with $P$ independent of $d$ (§8′) | VALID | Separation is measured in $d_X$; $D_*=\pi^{-(m+1)/2}\lambda_-^{-m}$ and the count of Lemma 8.3′(c) recomputed. |
| 5 | One-cell estimates, uniform Bulinskaya, regular zeros, measurability (§10′) | VALID | Lemma 10.3′(c) (transversality, then Ehresmann) is correct. |
| 6 | Uniform lower bound for the truncated cell means (§11′) | VALID (F1 wording in Lemma 11.1′) | Proposition 11.3′ is stated for the full field $f^{[i]}$, which the shorter proof of §7 uses. |
| 7 | **Theorem A′** | VALID | (P1)–(P6), (12.1′) and the two probabilistic bounds checked. A shorter proof exists (§7): credit only, F5. |
| 8 | **Corollary A″** | VALID; credit fix F4 | Steps 1–5 of §12″ checked against NS16's definitions and Theorem 3. The mean is known (NS16 Theorem 3; Ancona, habilitation, Theorem 1.5.3; GW16 Theorem 1.1 for $m=1$). |
| 9 | Double-cover form; equivalence with item (8) | VALID as written in §0.2(c), Theorem A′ and Remark 12.2′(d); sheet wording fails (F3) | §16 states the item without the double-cover form and then says "(N) is equivalent to (8)". A lower tail for $N_d$ alone does not give (8). |
| 10 | **Proposition B** (optimality in all degrees) | VALID | Cameron–Martin cost $O(d^{m/2})$; Royen's inequality used for closed symmetric convex sets and a non-degenerate centred Gaussian on $\mathbb R^{n_d}$; Lemmas 13.2(c), 13.3, 13.4 checked; $\beta_0(2\mathrm N(t_0)-1)=1.5317$, $2\beta_0\mathrm n(t_0)=2.8165$ recomputed. |
| 11 | $m=1$ (§14.1) | VALID; credit fixes F4, F5 | Kac–Rice mean correct (reproduced exactly, §5). The mean for $m=1$ is GW16 Theorem 1.1. The mechanism sentence in §14.1 must mention NS09. |
| 12 | Multi-projective ensembles (§14.2) | VALID | Special case: $\mathcal O(1,1)$ with the product Fubini–Study metric has positive curvature, and the real structures multiply. |
| 13 | Optimality via Pitt | Correctly reported as [failed]; not needed | — |
| 14 | Lemma 14.2 | VALID | The first-order perturbation re-derived (§4.9). |
| 15 | Toric numerics, mean and tail (§17.1) | VALID (independently reproduced); record fix F6 | The $d=64$ tail value is a parity artefact, and `toric_cp1_out.txt` was written by an earlier version of `toric_cp1.py`. |
| 16 | Toric family, no negative even-degree covariance for $d\le64$ (§17.2) | VALID; confirmed in 60-digit arithmetic | At $d=64$ the double-precision scan cannot decide the sign (cancellation ratio $6\cdot10^{-16}$); the 60-digit minimum ratios are positive, e.g. $6.8\cdot10^{-28}$ ($b=\pm0.9$). |
| 17 | Literature: NEW AS FAR AS WE CAN TELL | VALID for the lower tail, with corrections | Mean not new (F4); method not new (F5); "polynomial bounds" should read "bounds faster than every power of $d$, not exponential" (Anc21 Theorem 1.1; AGLS25 Corollary 1.11). |

## 3. Required fixes

**F1 (false constant; no effect on any conclusion).** Corollary 7.1′(b), line 378: "$\operatorname{Var}\partial^\alpha f^{(x)}(u)\le2$ for
$|\alpha|\le3$". For the Bargmann–Fock limit, $\mathbb E(\partial^\alpha F_{BF}(0))^2=\prod_i(2\alpha_i-1)!!$ (with $(-1)!!=1$), that is $1$ for
$|\alpha|\le1$, $1$ for $\partial_1\partial_2$, $3$ for $\partial_1^2$ and $15$ for $\partial_1^3$. By Lemma 7.1 the variances converge to these
values uniformly, so "$\le2$" is false for second and third derivatives at large $d$. Replace "$\le2$" by "$\le16$" (or "$\le C$"). Then
Corollary 7.3 (lines 412–413) reads "$\le32+2C_A$", and the parenthesis in the proof of Lemma 11.1′ (line 563) reads "(variances of
derivatives of order $\le2$ bounded by $16$)". Every later use (Lemma 8.4′, Lemma 10.1′ through 9.3, Lemma 11.1′, §13) needs only a bound
uniform in $x$ and $d$. The Kostlan source states the corresponding bound correctly as "$\le C_m$" (its Corollary 7.3): this is a
transcription slip in the transplant.

**F2 (citation hypothesis).** (K1), line 128: Ma–Marinescu's hypothesis is the strict inequality (arXiv:1310.3776, (0.6))
"$\sqrt{-1}R^L(\cdot,J\cdot)>\varepsilon g^{TX}(\cdot,\cdot)$", not "$\ge$". Since $\sqrt{-1}R^h(u,Ju)=2\pi g_\omega(u,u)$, it holds for every
$\varepsilon<2\pi$ (take $\varepsilon=\pi$) and fails for $\varepsilon=2\pi$. Lines 137–138 ("so (0.6) holds with $\varepsilon=2\pi$") and §15
item 1 ("the value $\varepsilon=2\pi$ in (K1)") change accordingly. The constant $c$ in (0.7) is then the one attached to $\varepsilon=\pi$;
nothing else changes.

**F3 (sheet text: "(N) is equivalent to (8)").** The item text of §16 counts only $N_d$, the components on $\mathbb RX$. For Kostlan's
ensemble, $N(f_d)=2N_d-\delta_d$ with $\delta_d$ the number of components whose preimage in $\mathbb S^m$ is connected (§0.2(c)). Item (8)
implies the lower tail for $N_d$, since $N_d\ge N(f_d)/2$. The converse needs an upper bound on $\delta_d$, which a lower tail for $N_d$
does not give. The converse holds for the double-cover form, which the proof gives (Remark 12.2′(d)) and which Theorem A′ states, but
which §16 dropped. Fix: put the double-cover statement into the item and replace the last sentence by "For $X=\mathbb CP^m$ and
$L=\mathcal O(1)$ with the Fubini–Study metric, $s_d$ is Kostlan's ensemble up to a constant factor, $\tilde X=\mathbb S^m$, and the
statement for $\tilde N_d$ is (8)" (done in §9 below).

**F4 (credit for the mean).** The item and its credit present the whole statement, including
$\mathbb EN_d=(\nu_{BF}+o(1))\operatorname{vol}_{\mathbf g}(\mathbb RX)d^{m/2}$, as new. The mean is known:
- Ancona's habilitation memoir (Université Côte d'Azur, 2025), §1.5, states for a real ample line bundle over an $n$-dimensional real
  algebraic manifold "Theorem 1.5.3 (Nazarov–Sodin). There exists an universal constant $c(n)>0$ such that
  $\lim_{d\to\infty}\frac{1}{\sqrt d^{\,n}\operatorname{Vol}(\mathbb RX)}\mathbb E(b_0(\mathbb RZ_s))=c(n)$";
- for $m=1$, Gayet–Welschinger, J. Eur. Math. Soc. 18 (2016) 733–772, Theorem 1.1 (arXiv:1207.1579, "theorem-un"): "when $n=1$ … the
  inequality [is] an equality, so that $E(b_0)\sim\frac{\mathrm{Length}_h(\mathbb RX)}{\sqrt\pi}\sqrt d$". With $\mathbf g=\pi g_\omega$ this is
  $\pi^{-1}\operatorname{length}_{\mathbf g}\sqrt d$, the constructor's constant. Ancona (IMRN 2021, p. 2) also cites Letendre,
  J. Funct. Anal. 270 (2016), Theorem 1.3, for it.

The constructor's §12″ (the hypotheses of NS16 Theorem 3 checked chart by chart on the double cover, the oscillation trick for components
with connected preimage) is a correct and useful verification. It should be presented as a check of a known consequence of NS16, not as a
new result. In the sheet: "$\E N_d=(\nu_{BF}+o(1))\operatorname{vol}_{\mathbf g}(\mathbb RX)\,d^{m/2}$ \cite[Theorem~3]{NS16}" in the item, and
the attributions above in the credit (§9).

**F5 (credit for the method; NS09).** The lower tail at speed $d^{m/2}$ follows directly from the lower-deviation step of the NS09
concentration argument, in the truncated form used by the blind reconstruction of item (13), with a sub-mean-value (Plancherel–Pólya)
inequality for holomorphic sections in place of the Bernstein inequality (proof in §7). That proof uses only the near-diagonal kernel
expansion: it needs neither the white-noise cut-off, nor (K1), nor Lemmas 7.2 and 7.4, nor the colouring, Hoeffding or Borell–TIS steps.
So the credit must say, as for (13), that no new probabilistic method is claimed, and the sentence "For $m=1$ the probabilistic mechanism is
that of \cite{BDFZ20}" (§16) and the end of §14.1 ("its mechanism is the one-dimensional lower-tail argument of
Basu–Dembo–Feldheim–Zeitouni …") must be rewritten. BDFZ20 remains the mechanism of the longer proof, the one written in the constructor.
Also, in §3, §14.1 and the credit, "polynomial" deviation bounds should read "bounds that decay faster than every power of $d$ but not
exponentially". Ancona's Theorem 1.1 holds for every $k$, and his text says "goes to zero faster than all polynomials". The same order holds
for the volume of the real zero locus by the cumulant bounds of Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226, Corollary 1.11 for
families with a stationary local scaling limit, with Kostlan polynomials treated there; stated for general real algebraic manifolds in the
habilitation, Corollary 1.5.7).

**F6 (numerics record, §17.1).** (a) `toric_cp1_out.txt` (run 1) has 8 columns and no `tail0.9` column. It was written by an earlier version
of `toric_cp1.py` (file times 14:57 for the output, 15:07 for the script; the current script writes 9 columns). Re-run it, or say so.
(b) The value $\mathbb P\{N_{64}<0.8\,\mathbb EN_{64}\}\approx0.40$ is a parity artefact. For even $d$, $N_d$ is even. At $d=64$,
$0.8\,\mathbb EN_{64}=6.007$ (exact mean $7.5083$ for $b=\pm0.9$) lies just above $6$, so the event is $\{N\le6\}$. With the threshold just below
$6$ the probability is $0.10$: in the audit's quick run, the empirical mean $7.492$ put the threshold at $5.994$ and gave $0.100$ against
$0.406$. The sentence "decays from $0.40$ to $0.012$ as $d$ goes from $64$ to $4096$" (claim 15, §17.1) should quote the decay from $d=256$
(about $0.08$) to $d=4096$ (about $0.012$–$0.015$), or report $\mathbb P\{N_d\le k\}$ at even $k$.

## 4. Detailed checks

### 4.1 Normalisations (§0.2)

$R^h=-2\pi i\,\omega$, $g_\omega=\omega(\cdot,J\cdot)$, $\mathbf g=\frac i2R^h(\cdot,J\cdot)=\pi g_\omega$. In my own toric computation (§5) the density of
$\omega$ in $t=|z|^2$ is $q(t)/\pi$ with $q=(t\Psi')'=((1+b)+(1-b)t)/(1+t)^3$, so $\mathbf g=q(|z|^2)|dz|^2$. For $b=0$, $\mathbf g$ restricted to
$\mathbb RP^1$ has length $\pi$, the round metric of $\mathbb S^1/\{\pm1\}$, and the predicted mean is $\sqrt d$, which is Kostlan's value. In
general, for the Fubini–Study metric, $\mathbf g$ has holomorphic sectional curvature $4$ and restricts to the round metric of
$\mathbb S^m/\{\pm1\}$ on $\mathbb RP^m$, as stated. The independence from constant multiples of the volume form and of $h$ (§0.2(a)) is
correct. Gayet–Welschinger remark that the first-order asymptotics do not depend on the volume form at all, and my numerics agree (§5).

### 4.2 Real structure (§4, Lemma 4.1; §15 item 2)

$c_X$ is antiholomorphic and $c_X^*R^h=\overline{R^h}$, so $c_X^*\omega=-\omega$ and $c_X$ is an isometry of $g_\omega$. $\mathbb RX$ is the
fixed-point set of the isometry $c_X$, hence totally geodesic. Two points of $\mathbb RX$ at $d_X$-distance below the injectivity radius
are joined by a unique minimising geodesic, which $c_X$ fixes, so it lies in $\mathbb RX$ and $d_{\mathbb RX}=d_X$ there. Components are
$d_X$-separated by a positive constant. The Chern connection commutes with $c_L$, so parallel transport along curves in $\mathbb RX$
preserves $\mathbb RL$, and real unit frames are parallel. The Bergman kernel satisfies
$P_d(c_Xx,c_Xy)=c_L\circ P_d(x,y)\circ c_L$ (from a real orthonormal basis), so for $x,y\in\mathbb RX$ it maps $\mathbb RL^d_y$ to
$\mathbb RL^d_x$. In DLM's model kernel $\exp(-\frac\pi2\sum_i(|z_i|^2+|z_i'|^2-2z_i\bar z_i'))$, a $g_\omega$-orthonormal basis
$(e_{2i-1}\in T_x\mathbb RX,\ e_{2i}=Je_{2i-1})$ exists because $JT_x\mathbb RX\perp T_x\mathbb RX$, and then the $z_i$ of real tangent
vectors are real. The kernel becomes $\exp(-\frac\pi2|Z-Z'|^2_{g_\omega})=\exp(-\frac12|Z-Z'|^2_{\mathbf g})$. VALID.

### 4.3 Cited theorems against the sources (§2; §15 item 1)

- **(K1)** Ma–Marinescu, Math. Ann. 362 (2015), no. 3–4, 1327–1347, Theorem 0.1: complete $(X,g^{TX})$ with bounded geometry, the strict
  inequality (0.6), conclusion (0.7) $|P_p(x,x')|_{\mathcal C^k}\le C_kp^{n+k/2}\exp(-c\sqrt p\,d(x,x'))$. Theorem 0.1 is stated for the
  Bergman projection of the spin$^c$ Dirac operator. For compact Kähler $X$ and positive $L$, $\operatorname{Ker}D_p=H^0(X,L^p)$ for large $p$, and
  §3.1 of the arXiv version states the holomorphic case. The quotation is exact except for "$\ge$" (F2).
- **(K2)** Dai–Liu–Ma, J. Differential Geom. 72 (2006), no. 1, 1–41, Theorem 4.18′; in the arXiv source it is the unnumbered
  "Theorem 3.18′" after Theorem 3.17 (label `tue17`). Ma–Marinescu (arXiv:1302.2346) cite it as "[DLM04a, Theorem 4.18′], [MM07, Theorem
  4.2.1]", with DLM04a the JDG paper, and the near-diagonal form as "[MM07, Theorem 4.1.24]". The estimate is
  $C p^{-(k+1-m)/2}(1+|\sqrt pZ|+|\sqrt pZ'|)^N\exp(-\sqrt{C''\mu_0}\sqrt p|Z-Z'|)+\mathcal O(p^{-\infty})$ for $|\alpha|+|\alpha'|\le m$, in the
  $\mathcal C^{m'}(X)$-norm in the base point. The constructor renames DLM's $m$ (derivative order) to $m'$ and DLM's $m'$ to $m''$,
  consistently. In scaled variables $u=\sqrt pZ$ a derivative of order $m'$ gains $p^{-m'/2}$, so the error is $O(p^{-1/2})$ for $k=0$, for
  every $m'\le6$, uniformly in $x_0$, as claimed. MM15's introduction refers to "[DLM06, Theorem 4.18] (cf. [MM07, Theorem 4.2.9])" for
  the spin$^c$ version with exponential estimate; that theorem is not used. VALID.
- **(K3)** Diagonal $P_p(x,x)=p^n+O(p^{n-1})$: the case $Z=Z'=0$, $k=1$ of (K2), and DLM Theorem 0.3. VALID.
- **(NS1), (NS3)** Nazarov–Sodin arXiv:1507.02017: the definitions (parametric Gaussian ensembles, normalised kernels, the seminorm
  $\|g\|_{L,Q,k}$ with $k=2$, controllability, non-degeneracy, tameness (i)–(iii), component counting measures and upper expectations
  $\mathbb E^*$, chart invariance of tameness in §8) and Theorems 1 and 3 are quoted correctly. The $C^{3,3}$ convergence of Lemma 7.1 is more
  than the required $k=2$. VALID.
- **Gaussian correlation inequality.** Royen (arXiv:1408.1028) proves (2.1) for non-singular correlation matrices; his introduction states
  the conjecture for "all convex and centrally symmetric sets" and a non-singular Gaussian density on $\mathbb R^n$. Latała–Matlak
  (arXiv:1512.08776; in LNM 2169) state, in their abstract, "for any centered Gaussian measure $\mu$ on $\mathbb R^d$ and symmetric convex
  sets $K,L$". The word "convex" is missing from the display of their Theorem 1 in the arXiv source, but their reduction ("any symmetric
  closed set is a countable intersection of symmetric strips") needs it. The constructor's statement (closed convex symmetric sets, centred
  Gaussian on $\mathbb R^N$) is the correct one, and the sets of Lemma 13.2(b) are closed, convex and symmetric. VALID.
- **Gaussian isoperimetry, Cameron–Martin, Hoeffding, Borell–TIS, Skorokhod, Prokhorov, Ehresmann, parametric transversality:**
  standard, used within their hypotheses.

### 4.4 §6′ (white noise) and §7′ (local limit; §15 item 3)

Lemma 6.1: $s_d(x)=W(\varphi_{x,\cdot})$ on real $L^2$ sections over $X$, with $\varphi_{x,a}=P_d(\cdot,x)a$ split by a cut-off supported in a
complex ball, $\Psi_{x,a}$ of range $2r/\sqrt d$. Independence for $d_X$-separation $>4r/\sqrt d$ follows because the supports are disjoint
and $W$ has independent values on orthogonal functions. Reality of $\Psi,\Phi$ follows from the $c_X$-invariance of the cut-off. VALID.
Lemma 7.1 (uniform $C^{3,3}$ local limit with error $O(d^{-1/2})$) follows from (K2), the reality of 4.1(g), and the chart
$\psi_x(u)=\exp_x(O_xu/\sqrt d)$ with $u$ in $\mathbf g$-units. VALID. Corollary 7.1′: (a) VALID; (b) false constant, F1. Lemma 7.2
($\operatorname{Var}\partial^\alpha G^{(x)}\le C_Ae^{-cr}$, $|\alpha|\le3$): the near/far split, the cut-off derivatives $O(1)$ in scaled
variables, and the Agmon factor from (K1) for the far part give the bound. VALID. Lemma 7.4 (decay $C_Ke^{-c_K\sqrt d\,d_X}$ of the
covariance of $G_r$): VALID. Neither 7.2 nor 7.4 is needed by the shorter proof of §7.

### 4.5 §8′–§11′ (§15 items 4, 5, 8)

The atlas $\kappa_i$, real unit frames $E_i$, rescaled fields $\sigma^{[i]}(u)=d^{-m/2}h^d(\sigma(\kappa_i(u/\sqrt d)),E_i)$, and the
transition maps $T$ to normal charts with $|D^jT|\le C_jd^{-(j-1)/2}$ (Lemma 8.1′) are correct. Cells: pairwise disjoint interiors; volumes
between $\lambda_-^ms^m$ and $\lambda_+^ms^m$; covering defect $\varepsilon_{\rm cov}(s/\sqrt d)\to0$. The overlap count of Lemma 8.3′(c),
$A_1(t/s+2\lambda_+\sqrt m)^m$, and the colouring with $P=1+\lfloor A_1(4r/s+2\lambda_+\sqrt m)^m\rfloor$ classes, independent of $d$ and
separated in $d_X$, are correct. The density bound $D_*=\pi^{-(m+1)/2}\lambda_-^{-m}$ of Corollary 8.2′ was recomputed. The Euclidean tools
9.1–9.6 are used verbatim from the Kostlan source (audited there). §9's use of 9.5 on the double cover $\mathcal S_d$ of unit vectors
avoids a global frame, correctly. Lemmas 10.1′–10.3′: VALID (Lemma 10.3′(c) is the right measurability argument: transversality is open
and of full measure for $d\ge d_1$, and $N_d$ is locally constant there by Ehresmann). Lemma 11.1′ (tightness by 9.3 and Arzelà–Ascoli; the
limit identified by finite-dimensional distributions), Lemma 11.2′ (constants changed correctly), Proposition 11.3′ (sequence argument,
Skorokhod in $C(\bar B(0,A_s))$, lower semicontinuity 9.2(c), Fatou, the margin $(\nu-\frac\eta2)(1-\frac5s)^m-\frac\eta4>\nu-2\eta$) and
Proposition 11.4′: VALID.

**Kostlan properties replaced in the transplant, each checked.**
- Rotation invariance on $\mathbb S^m$ becomes uniformity in the base point: the uniformity in $x_0$ of (K2) plus compactness, which enters
  through the sequence argument of Proposition 11.3′.
- The explicit kernel $\langle x,y\rangle^n$ becomes (K1)–(K2).
- Cube-sphere cells become atlas cells with transition maps (Lemmas 8.1′–8.4′).
- The global frame on $\mathbb S^m$ is not needed: §9 works on $\mathcal S_d$ and Remark 12.2′(c) records this.
- The exact global white-noise square root of the Kostlan kernel becomes the real Bergman kernel as an operator on real $L^2$ sections
  (Lemma 6.1).
- Pitt's theorem for even degrees becomes Proposition B (not needed; Lemma 14.2 shows it cannot be transplanted).

### 4.6 §12′ assembly

The order of choices (P1)–(P6) is consistent: $s$, then $M$, then $\mu$ and $\delta=t/M$, then $r$ with $m_r(s)\le\mu\sqrt\delta/2$, then $P$
and $\sigma_*^2$, then $d_*$ and $c$; no circularity. The deterministic step follows from 9.1 with thresholds $\mu,\mu$ and 9.2(b). For the
probabilistic step, Hoeffding over $P$ classes with $[0,M]$-valued independent summands and Borell–TIS with variance proxy $\sigma_*^2$
give the two exponentials. In the conclusion, $2t|J|\le\eta\sum\operatorname{vol}_d(C_j)$ because $v_{\min}|J|\le\sum\operatorname{vol}_d(C_j)$, and
$|J|\ge\operatorname{vol}(\mathbb RX)d^{m/2}/(2\lambda_+^ms^m)$. Final bound $2e^{-cd^{m/2}}$, and $C=\max(2,e^{cd_*^{m/2}})$. VALID.

### 4.7 §12″ the mean (§15 item 6)

- Step 1: the lift $\tilde f_d$ to the double cover $\tilde X$ (unit vectors of $\mathbb RL$) is a parametric Gaussian ensemble whose local
  limit in each chart is $F_{BF}\circ B_y$. Tameness (i)–(iii) is chart-invariant (NS16 §8), and the intensity is $|\det B_y|\nu_{BF}$ by
  $\nu(F\circ T)=|\det T|\nu(F)$.
- Step 2: $\tilde N_d=2N_d-N_{\rm tw}$.
- Step 3: twisted components (connected preimage) are not contained in a ball over which $\mathbb RL$ is trivial, so they have diameter
  $\ge\iota_0$.
- Step 4: the oscillation trick (Lemma 12.3″) uses Theorem 3(i) for arbitrary component counting measures, so components of diameter
  $\ge\iota_0$ contribute $o(d^{m/2})$ to $\mathbb E^*$.
- Step 5: $\mathbb EN_d\le\frac12(\mathbb E^*\tilde N_d+\mathbb E^*N_{\rm tw})$, and the lower bound comes from Theorem A′ (or Fatou).

VALID. Credit: F4.

### 4.8 §13 Proposition B (§15 item 7)

The shift $\mathfrak h_d=\beta_0(2\pi)^{-m/2}\int P_d(\cdot,y)u_d(y)\,d\operatorname{vol}(y)$ has $\|\mathfrak h_d\|^2=O(d^{m/2})$, so the
Cameron–Martin cost is $e^{-O(d^{m/2})}$, with symmetric sets so that the $\cosh$ factor is $\ge1$. Lemma 13.3 (the profile, from
(K1)–(K2), flattening at scale $R=d^{1/(4m+8)}$, the slab estimate and the case analysis for small $|b|$) is correct. Lemma 13.2(c) (uniform
small-ball bound) uses portmanteau in $C^1$ and the support of a non-degenerate Gaussian measure, and is correct. Royen's inequality over
$O(d^{m/2})$ closed symmetric convex sets gives $p_2^{O(d^{m/2})}$. Lemma 13.4 (the zero set is homeomorphic to $\Sigma$ on the event) is
correct, including the continuity of $\sigma\mapsto z(\sigma)$. The constants $\beta_0(2\mathrm N(\frac12)-1)=4\times0.38292=1.5317$ and
$2\beta_0\mathrm n(\frac12)=8\times0.35207=2.8165$ match. The mechanism is that of the verified odd-degree statement of the Kostlan
source (blind reconstruction A §6.2, Proposition 6.1), here used in all degrees. VALID.

### 4.9 §14

- Corollary 14.1: the Kac–Rice formula with the non-degeneracy of $(f,f')$ gives the mean. Each circle over which $\mathbb RL$ is non-trivial
  carries an odd number of zeros of every real section of $\mathbb RL^d$, $d$ odd, so $b_-$ is the minimal count. VALID.
- §14.2: VALID.
- Lemma 14.2, re-derived. With $h_\epsilon=h_{FS}e^{-\epsilon\chi}$, the curvature form becomes $\omega_{FS}(1+\epsilon c\Delta\chi)$ with
  $\Delta=\operatorname{div}\operatorname{grad}\le0$, so the weight is $w_\epsilon=1+\epsilon g+O(\epsilon^2)$ with $g=-(d-c\Delta)\chi$, and every smooth
  $c_X$-invariant $g$ arises. The Gram matrix is $I+\epsilon A$, hence $\partial_\epsilon K_{d,\epsilon}(x,y)=-\int K_d(x,z)g(z)K_d(z,y)\,\omega_{FS}$. For
  $x=[1:0]$, $y=[0:1]$ and $g=\psi(\alpha)\cos(d\beta)$, $\int_0^{2\pi}\cos(d\beta)e^{id\beta}d\beta=\pi$, so
  $\partial_\epsilon K=-\pi c_d^2\int(\cos\alpha\sin\alpha)^d\psi(\alpha)\,(\ldots)<0$ while $K_d(x,y)=0$. VALID.

### 4.10 Remaining items of the §15 attack list

Item 1: §4.3. Item 2: §4.2. Item 3: §4.4. Item 4: §4.5 (the colour classes are separated in $d_X$, Lemma 8.3′(d), which is what Lemma 6.1(e)
needs). Item 5: §4.5. Item 6: §4.7. Item 7: §4.8. Item 8: §4.5. Item 9: F3. The comparison is correct in §0.2(c), with the remark that
$\delta_d\le1$ for $m=2$, since two pseudolines in $\mathbb RP^2$ meet. Only the sheet sentence fails.

## 5. Numerics (`code_audit_A/`, `nice -n 10`, at most 2 BLAS threads)

**5.1 Exact means and an independent Monte Carlo (`kac_rice_mc.py`, output `kac_rice_mc_out.txt`, 2.0 kB, run 08:09–08:11 PT, 2 min 23 s).**
Same model as §17.1, re-derived by hand: $q(t)=(t\Psi'(t))'$; $m_k=\int_0^\infty t^ke^{-d\Psi}q\,dt$; $c_k^2=1/m_k$.
- *Exact mean, no sampling.* On $x=e^s>0$ the Kac–Rice density is $\pi^{-1}\operatorname{sd}_{p_s}(k)$ with $p_s(k)\propto c_k^2e^{2ks}$, since
  $\partial_s\partial_{s'}\log K|_{s=s'}=\operatorname{Var}_{p_s}(k)$. So $\mathbb EN_d=\frac2\pi\int_{\mathbb R}\operatorname{sd}_{p_s}(k)\,ds$.
- *Checks.* For $b=0$ the moments agree with the Beta integrals to $8\cdot10^{-12}$ in $\log$, and the exact mean is $\sqrt d$ to $10^{-15}$.
  The quadrature converges (two step sizes agree to $10^{-9}$).
- *Monte Carlo with a different counter.* Sign changes of the normalised process in $s$, separately on $x>0$ and $x<0$, on a grid
  equidistributed for the exact density (150 points per expected zero) plus a uniform background grid, with the limiting signs at
  $s=\pm\infty$ appended. Parity $N\equiv d$ (mod 2) is asserted in every sample. The seed differs from the constructor's.

| $b$ | $d$ | prediction $\pi^{-1}\ell_{\mathbf g}\sqrt d$ | exact $\mathbb EN_d$ | exact/pred | exact$/\sqrt d$ | MC mean | (MC$-$exact)/SE | $\mathbb P\{N<0.8\,\mathbb EN\}$ | samples |
|---|---|---|---|---|---|---|---|---|---|
| 0.9 | 64 | 7.4626 | 7.50829 | 1.00613 | 0.93854 | 7.5005 | −0.24 | 0.4037 | 4000 |
| 0.9 | 256 | 14.9251 | 14.94531 | 1.00135 | 0.93408 | 14.9815 | +0.79 | 0.0800 | 4000 |
| 0.9 | 1024 | 29.8502 | 29.85557 | 1.00018 | 0.93299 | 29.8140 | −0.64 | 0.0462 | 4000 |
| 0.9 | 4096 | 59.7004 | 59.70134 | 1.00002 | 0.93283 | 59.6810 | −0.22 | 0.0150 | 4000 |
| −0.9 | 64 | 7.4626 | 7.50829 | 1.00613 | 0.93854 | 7.5085 | +0.01 | 0.4055 | 4000 |
| −0.9 | 256 | 14.9251 | 14.94531 | 1.00135 | 0.93408 | 14.9190 | −0.57 | 0.0855 | 4000 |
| −0.9 | 1024 | 29.8502 | 29.85557 | 1.00018 | 0.93299 | 29.8565 | +0.01 | 0.0460 | 4000 |
| −0.9 | 4096 | 59.7004 | 59.70134 | 1.00002 | 0.93283 | 59.6340 | −0.73 | 0.0152 | 4000 |
| 0 | 64 / 256 / 1024 | $\sqrt d$ | $\sqrt d$ | 1.00000 | 1.00000 | 7.977 / 16.065 / 31.978 | −0.49 / +0.98 / −0.23 | 0.3145 / 0.1530 / 0.0515 | 2000 |
| 0.5 | 64 / 256 / 1024 | 7.8667 / 15.7335 / 31.4670 | 7.86782 / 15.73365 / 31.46699 | 1.00014 / 1.00001 / 1.00000 | 0.983 | 7.870 / 15.770 / 31.410 | +0.05 / +0.55 / −0.61 | 0.3375 / 0.1685 / 0.0650 | 2000 |
| −0.6 | 64 / 256 / 1024 | 7.8018 / 15.6036 / 31.2072 | 7.80433 / 15.60402 / 31.20723 | 1.00033 / 1.00003 / 1.00000 | 0.975 | 7.855 / 15.539 / 31.158 | +1.07 / −0.96 / −0.53 | 0.3405 / 0.1950 / 0.0610 | 2000 |

Conclusions:
- $\mathbf g$-lengths: $3.0892620$ ($b=0.5$), $3.0637563$ ($b=-0.6$), $2.9305373$ ($b=\pm0.9$), computed with 30-digit quadrature; these
  match the constructor.
- The exact means converge to $\pi^{-1}\operatorname{length}_{\mathbf g}\sqrt d$ (ratio $1.00002$ at $d=4096$ for $b=\pm0.9$), which is
  Corollary 14.1's constant, with no sampling error.
- All 17 Monte Carlo means are within $1.1$ standard errors of the exact means, so the constructor's means and mine are both consistent with
  the exact values. The constructor's tails ($0.0853$, $0.0440$, $0.0125$ for $b=0.9$; $0.0762$, $0.0450$, $0.0115$ for $b=-0.9$) agree with mine
  within $1.6$ combined standard errors (the largest gap is $b=-0.9$, $d=256$: $1.52$).
- **Negative controls.** (a) The Fubini–Study constant $\sqrt d$ is rejected without sampling: exact$/\sqrt d\to0.9328$ for $b=\pm0.9$. (b) A
  coarse counting grid with one point per expected zero undercounts by $233$ standard errors ($b=0.9$, $d=1024$: $15.44$ against exact
  $29.856$), so the comparison has power.
- The $d=64$ tail is a parity artefact (F6(b)). From $d=256$ to $4096$ the tail decays roughly like $e^{-0.035\sqrt d}$, consistent with the
  constructor's "roughly $e^{-0.04\sqrt d}$" and, as the constructor says, not evidence for the value of $c$.

**5.2 Sign of the even-degree covariance in high precision (`sign_highprec.py`, output `sign_highprec_out.txt`, 1.2 kB, run 08:05–08:06 PT).**
For even $d$ and real points with affine coordinates $x,y$ in $h$-unit real frames, the covariance is a positive factor times
$P(xy)$, with $P(t)=\sum_kt^k/m_k$. So a negative value exists if and only if $P<0$ somewhere on $t<0$. The moments are computed with 60-digit
quadrature, and $P(t)/\sum_k|t|^k/m_k$ is evaluated at 60 digits on $t=-e^s$, $s\in[-8,8]$, step $1/400$; outside this range the end terms
dominate and $P>0$. Minimum ratios:
- $b=0.5$: $3.3\cdot10^{-6}$, $5.0\cdot10^{-11}$, $2.0\cdot10^{-20}$, $5.4\cdot10^{-39}$ ($d=8,16,32,64$);
- $b=\pm0.9$: $1.3\cdot10^{-4}$, $5.3\cdot10^{-8}$, $1.1\cdot10^{-14}$, $6.8\cdot10^{-28}$, identical for $\pm b$ at reciprocal $t$, by the
  symmetry $z\mapsto1/z$;
- $b=-0.6$: $1.1\cdot10^{-5}$, $5.6\cdot10^{-10}$, $2.1\cdot10^{-18}$, $5.0\cdot10^{-35}$;
- no sign change of $P$ on $t<0$ for $b\ne0$. For $b=0$, $P=c(1+t)^d$ and the output shows rounding at the $10^{-57}$ level near the $d$-fold
  root $t=-1$, as expected.

The margin decays like $e^{-cd}$, so double precision cannot decide the sign beyond $d\approx32$. The constructor's own $d=64$ rows report
minima $\approx-6\cdot10^{-16}$ at cancellation ratio $\approx6\cdot10^{-16}$, which is why claim 16 says "beyond rounding". In 60-digit
arithmetic claim 16 is confirmed for the tested $b$ and $d\le64$. It plays no role in the proofs.

## 6. Literature check

**6.1 Searches** (arXiv API abstracts; queries run 08:09–08:16 PT, outputs in `/tmp/kaudit/`). Topic queries:
- `real algebraic`, `concentration`, `components`; `random real algebraic`, `large deviation`; `Kostlan`, `lower tail`;
- `nodal domains`, `exponential concentration`; `real zeros`, `line bundle`, `deviation`; `Betti numbers`, `random real`, `concentration`;
- `connected components`, `Gaussian`, `lower deviation`; `random sections`, `real locus`, `probability`; `exponential concentration`,
  `components`; `lower tail`, `zero set`;
- `number of connected components`, `real algebraic`, `random`; `Kostlan`, `concentration`; `Nazarov-Sodin`, `deviation`;
- persistence-type queries: `empty real locus`; `persistence`, `real algebraic`; `no real zeros`, `line bundle`.

Author queries: Letendre, Ancona, Gayet. Earlier in the audit (07:40–07:58 PT): reference lists of GW11, Anc21 and NS16, Ancona's
habilitation (which surveys the field up to 2025), and web searches. The DOI registry and HAL were used for bibliographic data.

**6.2 What exists, and what it implies for the credit.**
- *Mean.* Habilitation Theorem 1.5.3 (attributed to Nazarov–Sodin) for general real algebraic $(X,L)$; GW16 Theorem 1.1 and Letendre
  (JFA 2016) Theorem 1.3 for $m=1$. NS16 itself treats Kostlan's ensemble explicitly (its §2.2), not general $(X,L,h)$. F4.
- *Deviation bounds near the mean.*
  - Ancona, IMRN 2021, no. 9, 7004–7059, Theorem 1.1: $\mu\{|\#Z_s-\mathbb E\#Z_s|>c(d)\sqrt d\}=O(c(d)^{-k}\sqrt d^{-(1+\alpha)})$ for every
    $k$, for real curves. This is faster than every power of $d$. The remark after it reads "For a real analytic metric $h$, it seems
    possible to improve the polynomial upper estimate … by an exponential one. This is a work in progress".
  - Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226, Corollary 1.11: $O(R^{-pd})$ for every $p$, for the volume of zero sets of families
    with a stationary local scaling limit, with Kostlan polynomials treated there. Habilitation Corollary 1.5.7 states the same order for
    the volume of the real zero locus in all real algebraic manifolds.
  - Ancona–Letendre, Ann. H. Lebesgue 4 (2021): moments, LLN and CLT for Kostlan roots.

  None is exponential or stretched-exponential.
- *Rarefaction* (GW11; Ancona arXiv:2009.11951, JEMS 26 (2024) 1423–1444; Bayraktar–Karaca; Diatta–Lerario; habilitation Theorem
  1.5.1): counts of the order of the maximal count, far above the mean.
- *Exponential concentration for component counts*: only eigenfunction ensembles (NS09; Rozenshein; Lakshmi Priya,
  arXiv:2012.10302). For non-eigenfunction ensembles NS16 §1.6.3 records that it could not be proved.
- *Other recent papers found*: Kişisel–Bayraktar arXiv:2604.18350 (Kostlan plane curves, barrier method, expectations); Subag
  arXiv:2303.11924 (systems with $N\to\infty$ variables); Muirhead–Wigman arXiv:2406.09659 (giant component); Gayet–Welschinger
  arXiv:1303.3035 and arXiv:1503.01582 (each local topology appears with positive probability in balls of radius $O(d^{-1/2})$; lower bounds
  for expectations, no tail bounds).

**6.3 Conclusion.** No lower tail at speed $d^{m/2}$, or at any exponential or stretched-exponential speed, for the component count of a
general real algebraic ensemble was found, and none for the number of real zeros on general real curves ($m=1$) outside Kostlan's
ensemble. For Proposition B (optimality in all degrees) no prior lower bound $e^{-Cd^{m/2}}$ for an empty or prescribed real zero locus of a
general real algebraic ensemble was found. For Kostlan's ensemble it is the optimality statement of (8), and for $m=1$, even degrees and
Kostlan it is in DM15.

**6.4 Keys, theorem numbers and data checked (DOI registry, sources).**
- MM15 = Math. Ann. 362 (2015), no. 3–4, 1327–1347, DOI 10.1007/s00208-014-1137-0, Theorem 0.1.
- DLM06 = J. Differential Geom. 72 (2006), no. 1, 1–41, DOI 10.4310/jdg/1143593124, Theorem 4.18′ (arXiv "3.18′").
- MM07 = Progress in Mathematics 254, Basel, 2007, xiii+422 pp.; Theorems 4.1.24 and 4.2.1 as cited by Ma–Marinescu in
  arXiv:1302.2346. The book itself was not available to me.
- Anc21 = Int. Math. Res. Not. IMRN 2021, no. 9, 7004–7059, DOI 10.1093/imrn/rnz051 (online 2019), Theorem 1.1. The constructor's bibitem
  lacks number and pages.
- GW16 = J. Eur. Math. Soc. 18 (2016), no. 4, 733–772, DOI 10.4171/jems/601, Theorem 1.1.
- GW11 = Publ. Math. IHÉS 113 (2011), 69–96, as on the sheet.
- NS16, NS09: as on the sheet (the DOI registry agrees).
- Roy14, LM17: as on the sheet. The arXiv source of LM17 omits "convex" in Theorem 1 (§4.3).
- AGLS25 = arXiv:2501.10226 (v2), Corollary 1.11.
- Ancona's habilitation: no HAL record was found; title "Topology and geometry of random projective submanifolds", Université Côte
  d'Azur, defended 7 February 2025.

## 7. NS09 credit assessment

**Answer: yes, NS09's lower-deviation argument gives Theorem A′ directly, at the optimal speed $d^{m/2}$.** The only kernel input is the
uniform near-diagonal expansion (K2) (through Lemma 7.1). This is the same situation as item (13), whose credit already reads "No new method
is claimed: the shorter proof is the lower-deviation step of \cite{NS09}". The proof below follows the constructor's notation (§§8′–11′).

**Lemma PP (holomorphic Plancherel–Pólya).** There is $C_0=C_0(X,L,h)$ such that for every $d\ge1$, every $\sigma\in H^0(X,L^d)$ and every
$x\in X$: $|\sigma(x)|^2_{h^d}\le C_0d^m\int_{B_X(x,d^{-1/2})}|\sigma|^2_{h^d}\,dv_X$.
*Proof.* Fix finitely many holomorphic charts $W_\alpha$ with frames $e_\alpha$, $|e_\alpha|^2_h=e^{-\phi_\alpha}$, and a Lebesgue number $r_0$; it
suffices to treat $d^{-1/2}<r_0$. For $x\in W_\alpha$ write $\phi_\alpha(z)=\operatorname{Re}H(z)+\rho(z)$ with $H$ the holomorphic polynomial
$\phi_\alpha(x)+2\partial\phi_\alpha(x)(z-x)$, so that $|\rho(z)|\le C|z-x|^2$. For $\sigma=fe_\alpha^d$ put $F=fe^{-dH/2}$, which is holomorphic,
with $|\sigma|^2_{h^d}=|F|^2e^{-d\rho}$. On the coordinate ball $|z-x|<c\,d^{-1/2}$ we have $d|\rho|\le Cc^2$. By plurisubharmonicity of
$|F|^2$, $|\sigma(x)|^2=|F(x)|^2\le\operatorname{avg}_{B}|F|^2\le e^{Cc^2}\operatorname{avg}_B|\sigma|^2_{h^d}$. The Euclidean ball has volume $\asymp d^{-m}$ and
lies in $B_X(x,d^{-1/2})$ for small $c$, with Euclidean and Riemannian volumes comparable. $\square$

**Proof of Theorem A′.** Fix $0<\varepsilon\le\nu/2$, $\eta=\varepsilon/6$, the cells $C_j$, $j\in J$, of §8′ (pairwise disjoint interiors,
$\operatorname{vol}_d(C_j)\ge v_{\min}=\lambda_-^ms^m$, total $V_d=\sum_j\operatorname{vol}_d(C_j)\ge(1-\eta/\nu)\operatorname{vol}(\mathbb RX)d^{m/2}$), and
$s,M$ as in Proposition 11.3′. Write $s_d=\sum_k\xi_kS_k$ with $(S_k)$ a real orthonormal basis of $\mathbb RH^0_d$ and $\xi\in\mathbb R^{n_d}$
standard Gaussian.

1. *Means.* Choose $\mu\in(0,1]$ by Lemma 10.2′ so that $\mathbb P\{\mathrm{Crit}_\mu(f^{[i]};Q_j)\ne\varnothing\}\le\eta v_{\min}/M$ for all $j$ and
   $d\ge d_4$. Put $X_j=\min(M,\mathbf 1[\mathrm{Crit}_\mu(f^{[i]};Q_j)=\varnothing]\,N(f^{[i]};Q_j^{--}))$. By Proposition 11.3′,
   $\mathbb EX_j\ge(\nu-2\eta)\operatorname{vol}_d(C_j)-M\cdot\eta v_{\min}/M\ge(\nu-3\eta)\operatorname{vol}_d(C_j)$. This is Proposition 11.4′ with
   $G=0$: no $r$, no $F_r$.
2. *A set of probability bounded below.* $Y=\sum_jX_j$ satisfies $\mathbb EY\ge(\nu-3\eta)V_d$ and $Y\le M|J|\le MV_d/v_{\min}$. By the reverse
   Markov inequality, $A_0=\{\xi:Y\ge(\nu-4\eta)V_d\}$ has $\gamma(A_0)\ge\eta v_{\min}/M=:p_0$, independent of $d$.
3. *Stability.* Let $\xi\in A_0$ and $\zeta\in\mathbb R^{n_d}$, and let $\sigma=\sum_k\zeta_kS_k$, so $\|\sigma\|_{L^2}=|\zeta|$. On every cell with
   $X_j(\xi)>0$ and $\sup_{Q_j}|\sigma^{[i]}|<\mu$, Lemma 9.1 (with $u=f^{[i]}(\xi)$, $g=\sigma^{[i]}$, thresholds $\mu,\mu$; only $\sup|g|$ enters)
   maps the components counted by $X_j$ injectively to components of $Z(s_d(\xi+\zeta))$ in $\operatorname{int}C_j$. Since the
   $\operatorname{int}C_j$ are disjoint, $N_d(\xi+\zeta)\ge Y(\xi)-M\,\#\{j:\sup_{Q_j}|\sigma^{[i]}|\ge\mu\}$.
4. *Few bad cells.* $\sup_{Q_j}|\sigma^{[i]}|^2=d^{-m}\sup_{C_j}|\sigma|^2_{h^d}\le C_0\int_{C_j^+}|\sigma|^2$ by Lemma PP, with
   $C_j^+=\{y\in X:d_X(y,C_j)<d^{-1/2}\}$. The sets $C_j^+$ overlap at most $C_1(s)$ times, independently of $d$ (volume comparison in
   $\mathbb RX$ at scale $d^{-1/2}$, as in Lemma 8.3′(c)). So $\sum_j\sup_{Q_j}|\sigma^{[i]}|^2\le C_0C_1|\zeta|^2$, and
   $\#\{j:\sup_{Q_j}|\sigma^{[i]}|\ge\mu\}\le C_0C_1|\zeta|^2/\mu^2$.
5. *Isoperimetry.* Let $\rho=\kappa d^{m/4}$ with $\kappa^2=\eta\mu^2\operatorname{vol}(\mathbb RX)/(2MC_0C_1)$. For $\xi'$ within distance $\rho$ of
   $A_0$, steps 3–4 give $N_d(\xi')\ge(\nu-4\eta)V_d-\eta V_d\ge(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}$. By Gaussian isoperimetry
   (Borell; Sudakov–Tsirelson) in $\mathbb R^{n_d}$, for any $n_d$, the closed $\rho$-neighbourhood has measure
   $\ge\mathrm N(\mathrm N^{-1}(p_0)+\rho)$. Hence $\mathbb P\{N_d<(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}\}\le e^{-(\rho-\rho_0)^2/2}\le
   Ce^{-\kappa^2d^{m/2}/4}$ with $\rho_0=-\mathrm N^{-1}(p_0)$. $\blacksquare$

The double-cover form follows exactly as in Remark 12.2′(d). The same proof gives item (8): Kostlan's ensemble is the case
$X=\mathbb CP^m$, and Lemma PP applies to polynomials.

**Why the speed is the number of cells.** In the normalisation $f^{[i]}=d^{-m/2}s_d$ the field has unit variance. Lemma PP has no loss
because the Bergman density $d^m$ equals the inverse volume of a complex ball of radius $d^{-1/2}$. So a perturbation of norm $\rho$ spoils
$O(\rho^2)$ cells, and isoperimetry gives the speed $\rho^2\asymp\#J\asymp d^{m/2}$. For random spherical harmonics of degree $n$ (NS09) the
corresponding local $L^2$-to-$L^\infty$ estimate loses a factor $n$ (the dimension $2n+1$ is much smaller than the $n^2$ cells), which is why
NS09's speed is $n$, not $n^2$. For trigonometric polynomials (item (13)) there is no loss, as here.

**What this route uses and avoids.**
- It uses: Lemma 4.1; (K2) through Lemma 7.1 and Corollary 7.1′; §8′ (cells; colouring not needed); 9.1–9.3; Lemmas 10.1′ (for $f$
  only), 10.2′, 10.3′; Lemmas 11.1′–11.2′ and Proposition 11.3′; Lemma PP; Gaussian isoperimetry.
- It avoids: §6′, (K1), Lemmas 7.2 and 7.4, Lemma 8.3′(d)–(e), 9.4 (Hoeffding) and 9.5 (Borell–TIS).
- Proposition B still needs (K1)–(K2) through Lemma 13.3. The mean still needs NS16 Theorem 3.

**Credit that follows.**
- For item (15): "No new probabilistic method is claimed: the shorter proof is the lower-deviation step of \cite{NS09}", with the holomorphic
  Plancherel–Pólya inequality as the analytic input. The constructor's white-noise proof is a longer second proof whose scheme is that of
  (8), and hence that of \cite{BDFZ20}.
- The novelty is the statement (the lower tail for general real algebraic ensembles, at the optimal speed, and the optimality in all
  degrees), not the method.
- I did not see, and was told not to read, the separate check in `targets/ns09-lower-tail/`. The argument above is my own and should be
  compared with it.

## 8. Novelty verdict

- **Theorem A′ (lower tail):** NEW AS FAR AS WE CAN TELL for every $m\ge1$ and every $(X,L,h)$ other than Kostlan's ensemble. For Kostlan's
  ensemble its double-cover form is item (8); for $m=1$ and Kostlan's ensemble, ANW25 up to a logarithm. No new method (§7).
- **Corollary A″ (mean):** not new (F4). The form $\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\le Ce^{-cd^{m/2}}$ is new with Theorem A′.
- **Proposition B:** new as far as we can tell outside Kostlan's ensemble; its mechanism is that of the odd-degree part of (8).
- **Corollary 14.1:** the lower tail is new as far as we can tell for general real curves; the mean is GW16; the minimal-count bound is a
  case of Proposition B.
- **Lemma 14.2:** elementary; no novelty claim needed.

## 9. LaTeX for the N095 sheet (corrected version of §16)

*New item, after (14):*

```latex
\item[(15)] \emph{Part (b): the lower tail for real algebraic ensembles.} Let $X$ be a smooth real projective manifold of complex
dimension $m\ge1$ with real locus $\mathbb RX\ne\emptyset$, and $(L,h)$ a real Hermitian holomorphic line bundle on $X$ with positive
curvature. Put $\omega=\frac{i}{2\pi}R^h$ and $\mathbf g=\pi g_\omega$, where $g_\omega$ is the K\"ahler metric of $\omega$ (for
$X=\mathbb CP^m$ and $L=\mathcal O(1)$ with the Fubini--Study metric, $\mathbf g$ restricts on $\mathbb RP^m$ to the round metric of
$\mathbb S^m/\{\pm1\}$). Let $s_d$ be the standard Gaussian vector of $\mathbb RH^0(X,L^d)$ for the $L^2$ product of $h^d$ and
$\omega^m/m!$, let $N_d$ be the number of connected components of $Z(s_d)\cap\mathbb RX$, and let $\tilde N_d$ be the number of
connected components of the zero set of the function $e\mapsto h^d(s_d,e^{\otimes d})$ on the double cover $\tilde X$ of $\mathbb RX$
formed by the unit vectors $e$ of $\mathbb RL$. Then $\E N_d=(\nu_{BF}+o(1))\operatorname{vol}_{\mathbf g}(\mathbb RX)\,d^{m/2}$
\cite[Theorem~3]{NS16}, and for every $\varepsilon>0$ there are $c,C>0$ with
\[
\P\{N_d<(\nu_{BF}-\varepsilon)\operatorname{vol}_{\mathbf g}(\mathbb RX)\,d^{m/2}\}\le Ce^{-cd^{m/2}}\qquad(d\ge1);
\]
the same bound holds for $\tilde N_d$, with $2\operatorname{vol}_{\mathbf g}(\mathbb RX)$ in place of $\operatorname{vol}_{\mathbf g}(\mathbb RX)$,
and $\P\{N_d<(1-\varepsilon)\E N_d\}\le Ce^{-cd^{m/2}}$ for all large $d$. The speed $d^{m/2}$ is optimal along every sequence of
degrees: if $\tau$ is a smooth section of $\mathbb RL\to\mathbb RX$ transversal to the zero section, there are $C'$ and $d_*$ such that
$\P\{N_d=0\}\ge e^{-C'd^{m/2}}$ for every even $d\ge d_*$, and $Z(s_d)\cap\mathbb RX$ is homeomorphic to $Z(\tau)$ with probability at
least $e^{-C'd^{m/2}}$ for every odd $d\ge d_*$. For $m=1$ (real zeros on a real curve, $\nu_{BF}=1/\pi$) the bound reads
$\P\{N_d<(\frac1\pi-\varepsilon)\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d\}\le Ce^{-c\sqrt d}$. For $X=\mathbb CP^m$ and
$L=\mathcal O(1)$ with the Fubini--Study metric, $s_d$ is Kostlan's ensemble up to a constant factor, $\tilde X=\mathbb S^m$, and the
statement for $\tilde N_d$ is (8).
```

*Proof in brief (after the paragraph for (14)):*

```latex
(15): the shorter proof is the lower-deviation step of \cite{NS09}, as for (13). In normal coordinates at points of $\mathbb RX$,
rescaled by $\sqrt d$, the normalised covariance of $s_d$ converges with derivatives to $e^{-|u-v|^2/2}$ in $\mathbf g$-units, uniformly
over $\mathbb RX$, by the near-diagonal expansion of the Bergman kernel \cite[Theorem~4.18$'$]{DLM06} (see also
\cite[Theorem~4.1.24]{MM07}), which is real on $\mathbb RX$ in real frames. With cells of a finite atlas of $\mathbb RX$ at scale
$d^{-1/2}$ and a uniform Bulinskaya bound, this bounds below the means of the truncated counts of stable components in the cells. Stable
components survive perturbations that are small in sup norm on the cell; by the sub-mean-value inequality for holomorphic sections on
complex balls of radius $d^{-1/2}$, $\sum_{\rm cells}d^{-m}\sup_{\rm cell}|\sigma|_{h^d}^2\le C\|\sigma\|_{L^2}^2$ for every
$\sigma\in H^0(X,L^d)$, so a perturbation of the coefficient vector of norm $t\,d^{m/4}$ is not small on at most $Ct^2d^{m/2}$ cells, and
Gaussian isoperimetry gives $e^{-cd^{m/2}}$. Components contained in cells lift to two components each on $\tilde X$. A longer proof
follows (8): the real Bergman kernel $P_d$ represents $s_d$ as white noise on the real $L^2$ sections of $L^d$ over $X$, cutting
$P_d(\cdot,x)$ off at distance $r/\sqrt d$ gives a field of finite range, and the exponential off-diagonal decay of $P_d$ with
derivatives \cite[Theorem~0.1]{MM15} makes the remainder small in $C^3$ uniformly in $d$; no global frame of $\mathbb RL^d$ is needed.
The hypotheses of \cite[Theorem~3]{NS16} hold on $\tilde X$ chart by chart, and the components of $Z(s_d)\cap\mathbb RX$ with connected
preimage have diameter bounded below and are few, which gives the mean. Positive association is not available: the sign of the real
Bergman kernel is not controlled, and for each even degree it can be negative for metrics close to Fubini--Study. The optimality uses
instead the mechanism of (8) for odd $n$, in all degrees: a Cameron--Martin shift by $\int_{\mathbb RX}P_d(\cdot,y)u_d(y)\,dy$ of squared
norm $O(d^{m/2})$, where $u_d$ is the unit direction of $\tau\otimes e^{\otimes(d-1)/2}$ ($e$ the canonical frame of $\mathbb RL^{2}$;
$u_d=e^{\otimes d/2}$ for even $d$), combined with a $C^1$ small-ball bound from the Gaussian correlation inequality \cite{Roy14,LM17}
over $O(d^{m/2})$ cells.
```

*Credit (after the paragraph for (14)):*

```latex
(15) is new as far as we can tell for every $m\ge1$ outside Kostlan's ensemble, where the statement for $\tilde N_d$ is (8) (for
$m=1$ see \cite{ANW25}): the rarefaction results \cite{GW11,Anc20} concern counts of the order of the maximal count, and the published
deviation bounds near the mean decay faster than every power of $d$ but not exponentially (\cite[Theorem~1.1]{Anc21} for the number of
real zeros on real curves; \cite[Corollary~1.11]{AGLS25} for volumes of zero sets). The mean is not new: it is \cite[Theorem~3]{NS16}
for these ensembles, stated in this generality as a theorem of Nazarov and Sodin in \cite[Theorem~1.5.3]{AncHDR}, and for $m=1$ it is
\cite[Theorem~1.1]{GW16}. No new probabilistic method is claimed: the shorter proof is the lower-deviation step of \cite{NS09}, with
the sub-mean-value inequality for holomorphic sections at scale $d^{-1/2}$ as the analytic input; the longer proof follows (8), with
the Bergman-kernel inputs \cite{MM15,DLM06} (see also \cite[Theorems~4.1.24 and 4.2.1]{MM07}). The facts used about the real structure
(reality of the kernel in real frames, parallel real unit frames, total geodesy of $\mathbb RX$) are standard. The optimality statement
is new as far as we can tell outside Kostlan's ensemble; its mechanism is that of the odd-degree statement of (8).
```

*Still open (addition):* "…; in part (b), the upper tail at speed $d^{m/2}$ for the real algebraic ensembles of (15)".

*Audit record (addition, after the entry for item (14)):* `item (15): \texttt{targets/kodaira-lower-tail/AUDIT.md}`.

*Bibliography (additions):*

```latex
\bibitem{MM15} X.~Ma, G.~Marinescu, \emph{Exponential estimate for the asymptotics of Bergman kernels}, Math.\ Ann.\ \textbf{362}
(2015), no.~3--4, 1327--1347; arXiv:1310.3776.
\bibitem{DLM06} X.~Dai, K.~Liu, X.~Ma, \emph{On the asymptotic expansion of Bergman kernel}, J.\ Differential Geom.\ \textbf{72}
(2006), no.~1, 1--41; arXiv:math/0404494.
\bibitem{MM07} X.~Ma, G.~Marinescu, \emph{Holomorphic Morse inequalities and Bergman kernels}, Progr.\ Math.\ \textbf{254},
Basel, 2007.
\bibitem{Anc21} M.~Ancona, \emph{Random sections of line bundles over real Riemann surfaces}, Int.\ Math.\ Res.\ Not.\ IMRN
\textbf{2021}, no.~9, 7004--7059, DOI 10.1093/imrn/rnz051; arXiv:1806.10481.
\bibitem{GW16} D.~Gayet, J.-Y.~Welschinger, \emph{Betti numbers of random real hypersurfaces and determinants of random symmetric
matrices}, J.\ Eur.\ Math.\ Soc.\ (JEMS) \textbf{18} (2016), no.~4, 733--772; arXiv:1207.1579.
\bibitem{AGLS25} M.~Ancona, L.~Gass, T.~Letendre, M.~Stecconi, \emph{Zeros and critical points of Gaussian fields: cumulants
asymptotics and limit theorems}, arXiv:2501.10226 (2025).
\bibitem{AncHDR} M.~Ancona, \emph{Topology and geometry of random projective submanifolds}, M\'emoire d'habilitation \`a diriger des
recherches, Universit\'e C\^ote d'Azur, 2025.
```

Notes for the coordinator on §9:
- The NS09 sentences rest on §7 of this audit. If the separate check reaches a different conclusion: for the proof in brief, use the
  constructor's §16 text with "(N)" replaced by "(15)" and the sentence "Components contained in cells lift to two components each on
  $\tilde X$." inserted before "The mean comes from"; in the credit, replace "No new probabilistic method … analytic input; the longer
  proof follows (8), with" by "The probabilistic scheme is that of (8) and \cite{BDFZ20}, with".
- If the habilitation is judged not citable, replace "stated in this generality … \cite[Theorem~1.5.3]{AncHDR}" by "(the hypotheses
  are checked as in the proof in brief)" and keep the attribution to \cite{NS16}.
- The key `Anc20` on the sheet is arXiv-only; the paper appeared in J. Eur. Math. Soc. 26 (2024), no. 4, 1423–1444 (not changed
  here).

## 10. Optional remarks

- O1. The same NS09 argument proves item (8) (Kostlan's ensemble is the case $X=\mathbb CP^m$). The sheet's credit for (8) presents its
  mechanism as that of BDFZ20; the coordinator may add the sentence used for (13). This is outside item (15).
- O2. §3 of the constructor lists AGLS25 as "cumulants for stationary fields"; it also covers families with a stationary local scaling
  limit, including Kostlan polynomials, with bounds faster than every power (F5).
- O3. In claim 9 and §0.2(c), "$\delta_d=0$ for $m=1$; for $m\ge3$, $\delta_d$ can exceed $1$" could add "and $\delta_d\le1$ for $m=2$".
- O4. §17.2 would be stronger with the 60-digit check of §5.2, or with the remark that for $b\ne0$ the minimum ratio decays like $e^{-cd}$.
- O5. Lemma 14.2's proof says "the sign of the exponent depends on conventions". The integral is real and equal to $\pi$ either way, so the
  conclusion does not depend on it.

## 11. Confirmation of version 2

Checked Mon Dec 21 08:59–09:05 AM PST 2026: `targets/kodaira-lower-tail/constructor_A.md` version 2, **md5 2b7b111cc33e950c40f76df01409e232**,
1218 lines (verified at 08:59 and 09:04 PT), against version 1 (commit c394511d, md5 c51623ecc8e7b71667daf282f16bb63a, the file audited
above) with `git diff`, and `code_A/toric_cp1_out_rerun.txt`. The blind files were not opened.

**Verdict: CONFIRMED WITH REMARKS** (R1–R3 below; R1 and R2 concern wording in §17.2, which plays no role in the proofs).

*Fixes.*
- F1 applied. Corollary 7.1′(b) reads $\le16$, now with a proof: by Lemma 7.1 the variance is within $C_Ad^{-1/2}$ of $\prod_i(2\alpha_i-1)!!\le15$,
  and $d_A'$ is chosen with $C_A(d_A')^{-1/2}\le1$. Corollary 7.3 reads $2\cdot16+2C_A=32+2C_A$ ($\operatorname{Var}(a+b)\le2\operatorname{Var}a+2\operatorname{Var}b$), and
  Lemma 11.1′ reads "bounded by $16$". The list of later uses (Corollary 8.2′, hence Lemmas 10.1′ and 10.2′; Lemma 11.1′; Lemma 13.2(c)) is
  complete: a search for "7.1′" and "Corollary 7.3" finds no other. Each use needs only a constant uniform in $x$ and $d$ (Corollary 8.2′ states
  "$\le C$"; Lemmas 11.1′ and 13.2(c) need only tightness), so no conclusion changes. (My F1 named "Lemma 8.4′" among the uses; Corollary 8.2′
  was meant. The constructor's list is the right one.)
- F2 applied: (0.6) is quoted as a strict inequality, $\varepsilon=\pi$ is used, and $c$, $p_0$ in (0.7) are those attached to $\varepsilon=\pi$; §15 item 1 likewise.
- F3 applied in §0.2(c), claim 9, the verdict of §3 and §15 item 9. No "(N) is equivalent to (8)" remains, and §16 quotes the double-cover form.
- F4 applied at every place listed in §0.5. The attributions match the sources quoted in my §3 (F4) and §6.
- F5 applied: §12.5′ (below), claim 18, the opening line of §12′, the STATUS paragraph, claims 7 and 17, the verdict of §3, §15 item 10, and
  §14.1, where the BDFZ20 sentence is replaced. BDFZ20 now appears only as the scheme of the longer proof. "Polynomial" deviation bounds are
  corrected in §3 (three places), §14.1 and claim 17. The remaining uses of "polynomial" are correct (Letendre's hole bound $O(d^{-m/2})$, the
  lower tails of other Gaussian fields, Kostlan polynomials).
- F6 applied. The file times (06:57 PT for `toric_cp1_out.txt`, 07:07 PT for the script) agree with §17.1. `toric_cp1_out_rerun.txt` reproduces all
  eight columns of `toric_cp1_out.txt` exactly and adds `tail0.9`. I re-ran the script with the same arguments (output in `/tmp`, 9 s) and got a
  file byte-identical to `toric_cp1_out_rerun.txt`. The decay is quoted from $d=256$ ($0.0853$, $0.0762$) to $d=4096$ ($0.0125$, $0.0115$), and the
  rate $e^{-0.04\sqrt d}$ is right ($\ln(0.0853/0.0125)/48=0.040$). The parity explanation is right: $0.8\times7.5375=6.03$ and $0.8\times7.5100=6.01$; and
  $0.9\,\mathbb EN_{64}\in(6,8)$, so `tail0.9` equals `tail0.8` at $d=64$ in both output files that have the column.
- O2, O3 and O5 applied correctly. O4 applied, with R1 and R2.

*§12.5′ is correct.*
- Lemma 12.6′, line by line: $\operatorname{Re}H=\phi_\alpha(x)+d\phi_\alpha(x)w$ because $\bar\partial_j\phi=\overline{\partial_j\phi}$ for real $\phi$; $|\sigma|^2_{h^d}=|G|^2e^{-d\rho}$ and
  $|G(0)|^2=|\sigma(x)|^2_{h^d}$; $B_t\subset B_X(x,d^{-1/2})$ since $\mathbf g\le\Lambda|dz|^2$ and $\sqrt\Lambda\,t\le d^{-1/2}$; $e^{d\rho}\le e$ on $B_t$ since $d\Lambda t^2\le1$; the
  sub-mean-value inequality for the plurisubharmonic $|G|^2$; and $\lambda(B_t)^{-1}\le c_m\Lambda^mr_1^{-2m}d^m$ for $d\ge1$. So $C_0=e\,c_m\Lambda^{m+1}r_1^{-2m}$.
- Thresholds. For $f^{[i]}$ alone, Corollary 8.2′ uses only Corollary 7.1′(a), (b) at $u=0$ with $A=1$ (Lemma 7.2 and Corollary 7.3 enter only
  for $F^{[i]}$, $G^{[i]}$), and Lemmas 10.1′(c) and 10.2′ use only that part of Corollary 8.2′. So $d\ge\max(s^2,d_1,d'_{A=1})$ suffices, as stated.
  Lemmas 11.1′–11.2′ and Proposition 11.3′ use Lemma 7.1, Corollary 7.1′(b), Lemmas 8.1′, 8.4′, 10.3′(b) and NS16 Theorem 1, but not
  Lemma 7.2. $\eta=\varepsilon/6\le\nu/12$ meets the hypothesis $\eta\le\nu/8$ of Proposition 11.3′.
- Steps 1–5 are those of my §7, with the same constants: $\eta=\varepsilon/6$; $C_1(s)=A_1(2/s+2\lambda_+\sqrt m)^m$, from Lemma 8.3′(c) with $t=2$;
  $\kappa^2=\eta\mu^2\operatorname{vol}(\mathbb RX)/(2MC_0C_1)$. The final inequality is $(\nu-5\eta)(1-\eta/\nu)\ge\nu-6\eta$. Step 5 takes the open $\rho$-neighbourhood
  and picks $\xi\in A_0$ with $|\xi'-\xi|<\rho$, which settles the attainment point my §7 passed over.
- The list of what the proof uses and avoids is accurate (no §6′, (K1), Lemmas 7.2, 7.4, 8.3′(d)–(e), 9.4, 9.5). Proposition B still needs
  (K1) through Lemmas 13.1 and 13.3. Not checked: the references to the blind reconstruction (§1, the start of §12.5′, claim 18).

*Statement changes.* Both are right: $16$ is the Bargmann–Fock maximum $15$ plus the $d^{-1/2}$ error, and $32+2C_A$ follows from it. Neither
changes a conclusion, because every use needs only a uniform bound. The diff shows no other change of statement: Lemma 12.6′ is new, and
(0.6) in (K1) is a quotation.

*§16.* My script (`/tmp/kaudit/v2/check_quotes.py`, outside the repository) finds the following.
- The sheet at f53436eb has 582 lines and is byte-identical to the sheet at HEAD and in the working tree.
- The three latex blocks of §16 are byte-identical to sheet lines 278–297, 388–408 and 477–486 (2214, 2578 and 1318 bytes).
- The line numbers §16 cites for the Answer clause (136–137), the blind-reconstruction sentence (407–408), "Still open" (500), the audit
  record (509) and the seven bibliography entries (566–579) are right.
- Compared with my §9, the recorded item and credit are identical, and the proof in brief adds only lines 407–408. So §16's account of
  the two additions is accurate.

*Remarks; nothing else new is wrong.*
- R1. §17.2: "down to $6.8\cdot10^{-28}$ for $b=\pm0.9$ at $d=64$". The smallest margin among the tested $b\ne0$ at $d=64$ is $5.4\cdot10^{-39}$ ($b=0.5$).
  $6.8\cdot10^{-28}$ is the largest of them (my §2 gave it as an example). Write "e.g." instead of "down to", or quote $5.4\cdot10^{-39}$ ($b=0.5$).
- R2. §17.2: "double precision cannot decide the sign beyond $d\approx32$; for $d=64$ the conclusion rests on the audit's computation". For $b=0.5$
  the margin is already $2.0\cdot10^{-20}$ at $d=32$, below double-precision resolution. So the 60-digit computation is needed for $d=64$ and for
  $(b,d)=(0.5,32)$. Claim 16 is unaffected: it holds in 60 digits in all these cases (§5.2).
- R3 (optional). §3 writes "$O(R^{-pd})$" in the notation of AGLS25, where $R$ is the scale parameter and $d$ the dimension; in this file $d$ is
  the degree, and a parenthesis would prevent a misreading. My §6.2 has the same wording.

## Progress log (PT)

- Mon Dec 21 07:38 AM PST 2026: file started; constructor file read once in full; md5 and line count verified.
- Mon Dec 21 08:00 AM PST 2026: second pass of the constructor done; DLM, MM15, MM 1302.2346, NS16 (definitions, Theorems 1–3, §8) and
  NS09 checked against the sources; Kostlan and trig-lower-tail records read; first substantive save (F1–F4, NS09 draft).
- Mon Dec 21 08:04 AM PST 2026: Royen and Latała–Matlak statements checked; DOI registry data for MM15, DLM06, GW11, GW16, Anc21, NS16, NS09.
- Mon Dec 21 08:06 AM PST 2026: `code_audit_A/sign_highprec.py` run (60 digits): claim 16 confirmed.
- Mon Dec 21 08:11 AM PST 2026: `code_audit_A/kac_rice_mc.py` run (exact Kac–Rice means, Monte Carlo, two negative controls): claim 15
  reproduced; parity artefact at $d=64$ found.
- Mon Dec 21 08:16 AM PST 2026: literature searches completed (arXiv topic and author queries; habilitation Theorems 1.5.3, 1.5.6,
  Corollary 1.5.7; AGLS25 Corollary 1.11; GW16 Theorem 1.1).
- Mon Dec 21 08:20 AM PST 2026: full audit written (verdict table, F1–F6, §7 proof, §9 LaTeX).
- Mon Dec 21 08:27 AM PST 2026: final checks (constructor md5 unchanged; tail comparison corrected to $1.6$ standard errors; fallback note
  for §9 rewritten; reading record made explicit); complete version saved.
- Mon Dec 21 08:59 AM PST 2026: version 2 of the constructor file received; md5 2b7b111cc33e950c40f76df01409e232 and 1218 lines verified;
  diff against version 1 (commit c394511d) read.
- Mon Dec 21 09:06 AM PST 2026: F1–F6, O2–O5, §12.5′ and the §16 quotations checked (comparison scripts in `/tmp`); toric run 1 re-run;
  §11 "Confirmation of version 2" saved (verdict CONFIRMED WITH REMARKS).
