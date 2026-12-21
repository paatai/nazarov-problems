Curated by Paata Ivanisvili

# kodaira-lower-tail (N095(b), part (b) beyond Kostlan) — Constructor A, version 2

First save: Mon Dec 21 06:51 AM PST 2026. Each later save is dated at the head of the section it completed. Complete version saved
Mon Dec 21 07:32 AM PST 2026. Version 2 (fixes F1–F6, optional remarks O2–O5, the recorded sheet text in §16; changes listed in §0.5):
started Mon Dec 21 08:33 AM PST 2026, saved Mon Dec 21 08:53 AM PST 2026.

**STATUS: PROVED; VERIFIED, and recorded as item (15) of the N095 sheet (commit f53436eb; `AUDIT.md`; the recorded text is quoted in
§16).** Theorem A′ (lower tail at speed $d^{m/2}$ for every real algebraic ensemble), Corollary A″ (the target form
$\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\le Ce^{-cd^{m/2}}$, with the mean, which is not new: NS16 Theorem 3), and Proposition B (optimality of
the speed along every sequence of degrees), from published theorems stated with their hypotheses in §2. Literature: the lower tail and the
optimality are NEW AS FAR AS WE CAN TELL outside Kostlan's ensemble (§3). No new probabilistic method is claimed: the shorter proof is the
lower-deviation step of NS09 (§12.5′); the proof written in §§6′–12′ is a longer second proof that follows item (8).

The claim ledger is §0.4; the version 2 changes are listed in §0.5.

# Part I. Target, readings, inputs, literature

## 0. Target and normalisations

### 0.1 Setting (S)

- $X$ is a compact complex manifold of complex dimension $m\ge1$, $c_X:X\to X$ an antiholomorphic involution, and $\mathbb RX=\mathrm{Fix}(c_X)\ne\varnothing$.
  Then $\mathbb RX$ is a compact smooth $m$-manifold without boundary. It need not be connected or orientable.
- $L\to X$ is a holomorphic line bundle with an antiholomorphic involution $c_L$ covering $c_X$, antilinear on fibres; $\mathbb RL=L|_{\mathbb RX}^{c_L}$
  is a real line bundle over $\mathbb RX$.
- $h$ is a Hermitian metric on $L$ with $h(c_La,c_Lb)=\overline{h(a,b)}$. Its Chern connection is $\nabla$, its curvature $R^h$, and we assume
  $\omega:=\frac{i}{2\pi}R^h$ is a Kähler form. By Kodaira, $X$ is projective and $L$ ample, so (S) is the setting of the task.
- $g_\omega=\omega(\cdot,J\cdot)$ is the Kähler metric of $\omega$ and $dv_X=\omega^m/m!$ its Riemannian volume form.
- $\mathbf g:=\pi g_\omega$ is the Riemannian metric whose Kähler form is $\frac i2R^h$. **All distances, balls, volumes and injectivity radii on
  $X$ and $\mathbb RX$ refer to $\mathbf g$ unless the subscript $g_\omega$ is written.** $\operatorname{vol}$ is the $m$-dimensional Riemannian
  volume of $(\mathbb RX,\mathbf g|_{\mathbb RX})$.
- $\mathbb RH^0_d=\{s\in H^0(X,L^d):c_{L^d}\circ s\circ c_X=s\}$ carries the product $\langle s,t\rangle=\int_Xh^d(s,t)\,dv_X$, which is real on
  $\mathbb RH^0_d$ (Lemma 4.1(b)). $s_d=\sum_j\xi_jS_j$, where $(S_j)$ is an orthonormal basis of $\mathbb RH^0_d$ and the $\xi_j$ are i.i.d. $N(0,1)$.
- $N_d$ is the number of connected components of $Z(s_d)\cap\mathbb RX$.
- $\nu_{BF}$ is the Nazarov–Sodin constant of the Bargmann–Fock field $F_{BF}$ on $\mathbb R^m$, the centred Gaussian field with covariance
  $e^{-|u-v|^2/2}$, as in item (8) of the N095 sheet. For $m=1$, $\nu_{BF}=1/\pi$.

### 0.2 Normalisations

(a) Multiplying $\omega$ in the volume form by a constant $c>0$ multiplies the $L^2$ product by $c^m$. Then $s_d$ is multiplied by a constant, and
$Z(s_d)$ does not change. The same holds for $h\mapsto\lambda h$. So the law of $N_d$ does not depend on which constant multiple of $iR^h$ is
called "$\omega_h$" in the task. The metric that governs the count is $\mathbf g=\frac i2R^h(\cdot,J\cdot)$, which is canonically attached to $h$.

(b) *The local limit.* In $\mathbf g$-normal coordinates at $x_0\in\mathbb RX$, rescaled by $\sqrt d$, the normalised covariance of $s_d|_{\mathbb RX}$
tends to $e^{-|u-v|^2/2}$ (Lemma 7.1). This is why $\mathbf g$, and not $g_\omega$, is the natural metric: in terms of $g_\omega$,
$\operatorname{vol}(\mathbb RX)=\pi^{m/2}\operatorname{vol}_{g_\omega}(\mathbb RX)$.

(c) *Consistency with item (8).* Take $X=\mathbb CP^m$, $L=\mathcal O(1)$, the standard real structures and the Fubini–Study metric $h_{FS}$. Then
$\omega=\omega_{FS}$ with $\int_{\mathbb CP^1}\omega_{FS}=1$, and $\mathbf g$ is the Fubini–Study metric of holomorphic sectional curvature $4$
($\mathbb CP^1$ is the round sphere of radius $\frac12$). Its restriction to $\mathbb RP^m$ is the round metric of $\mathbb S^m/\{\pm1\}$, so
$\operatorname{vol}(\mathbb RP^m)=\frac12\operatorname{vol}(\mathbb S^m)$. The $L^2$ product of $h_{FS}^d$ and $dv_X$ is a constant multiple (depending
on $d$) of the Bombieri–Weyl product, so $s_d$ is Kostlan's ensemble up to a constant factor. Its lift $f_d$ to $\mathbb S^m$ (the double cover
$\tilde X$ of §12″) has $N(f_d)=2N_d-\delta_d$, where $\delta_d$ is the number of components of $Z(s_d)\cap\mathbb RP^m$ whose preimage in $\mathbb S^m$ is
connected ($\delta_d=0$ for $m=1$; $\delta_d\le1$ for $m=2$, since such a component is a one-sided curve and two disjoint one-sided curves
cannot exist in $\mathbb RP^2$; for $m\ge3$, $\delta_d$ can exceed $1$, e.g. for the boundaries of thin tubes around skew lines in $\mathbb RP^3$).
Item (8) gives the bound of Theorem A′ for $N_d$ in this case, since $N(f_d)\le2N_d$ and $\operatorname{vol}(\mathbb S^m)=2\operatorname{vol}(\mathbb RP^m)$. The
comparison in the other direction uses the double-cover form of Theorem A′ (the bound for $\tilde N_d=N(f_d)$ with $\operatorname{vol}(\tilde X)$):
the proof bounds from below the number of components contained in cells of diameter $O(d^{-1/2})$, each of which lifts to two components of
$Z(f_d)$, so the double-cover form is item (8) (Remark 12.2′(d)). The bound for $N_d$ alone does not give (8), which would need an upper
bound on $\delta_d$.
For $m=1$: $\nu_{BF}\operatorname{vol}(\mathbb RP^1)\sqrt d=\frac1\pi\cdot\pi\cdot\sqrt d=\sqrt d$, Kostlan's mean number of real roots.

### 0.3 Statements

**Theorem A′ (lower tail at speed $d^{m/2}$).** In setting (S), for every $\varepsilon>0$ there are $c,C>0$, depending on
$(X,c_X,L,c_L,h)$ and $\varepsilon$, such that for all $d\ge1$
$$\mathbb P\bigl\{N_d<(\nu_{BF}-\varepsilon)\operatorname{vol}(\mathbb RX)\,d^{m/2}\bigr\}\le Ce^{-cd^{m/2}}.$$
(For the finitely many $d<d_1$, where $N_d$ need not be a random variable, read $\mathbb P$ as outer probability; the bound is trivial there by the
choice of $C$.) The same bound holds for the number of components of the zero set of the lift of $s_d$ to the double cover $\tilde X$ of $\mathbb RX$,
with $\operatorname{vol}(\tilde X)=2\operatorname{vol}(\mathbb RX)$ in place of $\operatorname{vol}(\mathbb RX)$ (Remark 12.2′(d)).

**Corollary A″ (the form asked for).** $\mathbb EN_d=(\nu_{BF}+o(1))\operatorname{vol}(\mathbb RX)\,d^{m/2}$ as $d\to\infty$. Hence for every
$\varepsilon\in(0,1)$ there are $c',C'>0$ with $\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\le C'e^{-c'd^{m/2}}$ for all $d\ge d_1$. ($d_1$ is a constant of
the data beyond which $\mathbb RH^0_d$ has no base point on $\mathbb RX$, so that $N_d$ is an a.s. finite random variable; Lemma 10.3′.)
The mean is not new: it is NS16 Theorem 3 for these ensembles, stated in this generality as a theorem of Nazarov and Sodin in Ancona's
habilitation memoir (Université Côte d'Azur, 2025), Theorem 1.5.3; for $m=1$ it is Gayet–Welschinger (J. Eur. Math. Soc. 18 (2016)),
Theorem 1.1, and also Letendre (J. Funct. Anal. 270 (2016)), Theorem 1.3. §12″ checks the hypotheses of NS16 Theorem 3 in this setting;
the new part of Corollary A″ is the tail bound, which follows from Theorem A′.

**Proposition B (optimality of the speed along every sequence of degrees).** Fix a smooth section $\tau$ of $\mathbb RL$ transversal to the zero
section, with zero set $\Sigma$ ($N_\Sigma$ components). There are $C''$ and $d_8$ such that for all $d\ge d_8$: $\mathbb P\{N_d=0\}\ge e^{-C''d^{m/2}}$ if
$d$ is even, and $\mathbb P\{N_d=N_\Sigma\}\ge e^{-C''d^{m/2}}$ if $d$ is odd (on that event $Z(s_d)\cap\mathbb RX\cong\Sigma$). Since $\mathbb RL^{\otimes2}$
is canonically trivial, even $d$ need no $\tau$. If $\mathbb RL$ is trivial, $\tau$ can be taken without zeros, and $\mathbb P\{N_d=0\}\ge e^{-C''d^{m/2}}$
for all $d\ge d_8$. (§13.)

### 0.4 Claim ledger

"Proved" means proved here from the published theorems (K1), (K2), (K3), (NS1), (NS3) and the tools of §2, each stated with its exact
hypotheses, and from the audited Euclidean tools of `kostlan-lower-tail` §9 (used verbatim). Version 2 changed no tag; it changed the
credit in claims 7, 8, 11 and 17, the wording of claims 9, 15 and 16, and added claim 18.

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | Real structure: $c_X$ is an isometry; the real Bergman kernel maps $\mathbb RL^d_y\to\mathbb RL^d_x$; $\mathbb RX$ is totally geodesic with $d_{\mathbb RX}=d_X$ below the injectivity radius; real unit frames are parallel along $\mathbb RX$; the model kernel on $T_x\mathbb RX$ is $e^{-\lvert u-v\rvert^2/2}$ in $\mathbf g=\pi g_\omega$ | [proved] (standard) | §4 |
| 2 | White-noise representation $s_d(x)=W(P_d(\cdot,x))$ on real $L^2$ sections over $X$; smooth truncation $F_r$ of finite range (independent on $4r/\sqrt d$-separated sets) and remainder $G_r$ | [proved] | §6′ |
| 3 | Local limit in $C^{3,3}$, uniform in the base point on $\mathbb RX$, error $O(d^{-1/2})$; remainder small in $C^3$ uniformly in $d$ ($\operatorname{Var}\partial^\alpha G\le C_Ae^{-cr}$, $\lvert\alpha\rvert\le3$); covariance decay $C_Ke^{-c_K\sqrt d\,d_X}$ of $G_r$ | [proved] (from (K1)–(K2)) | §7′ |
| 4 | Atlas cells at scale $d^{-1/2}$ with transition maps to normal charts; colouring with a number of classes independent of $d$ | [proved] | §8′ |
| 5 | Uniform one-cell estimates, uniform Bulinskaya bound, regular zeros, $N_d$ a random variable for $d\ge d_1$ | [proved] | §10′ |
| 6 | Uniform lower bound for the means of the truncated cell counts | [proved] | §11′ |
| 7 | **Theorem A′**: $\mathbb P\{N_d<(\nu_{BF}-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}\}\le Ce^{-cd^{m/2}}$ for every $(X,L,h)$, every $m\ge1$ | [proved] (no new probabilistic method; the shorter proof is NS09's, claim 18) | §12′, §12.5′ |
| 8 | **Corollary A″**: $\mathbb EN_d=(\nu_{BF}+o(1))\operatorname{vol}(\mathbb RX)d^{m/2}$, hence $\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\le Ce^{-cd^{m/2}}$ (the statement asked for) | [proved] (the mean is not new: NS16 Theorem 3, Ancona's habilitation Theorem 1.5.3, and for $m=1$ GW16 Theorem 1.1; §12″ checks the hypotheses of NS16 Theorem 3 on the double cover; the tail bound is new with Theorem A′) | §12″ |
| 9 | Double-cover form of Theorem A′ (the bound for $\tilde N_d$, with $\operatorname{vol}(\tilde X)=2\operatorname{vol}(\mathbb RX)$); for Kostlan's ensemble the double-cover form is the verified item (8), and (8) implies the bound for $N_d$; the bound for $N_d$ alone does not give (8) ($N(f_d)=2N_d-\delta_d$, with $\delta_d=0$ for $m=1$ and $\delta_d\le1$ for $m=2$) | [proved] | §0.2(c), Remark 12.2′(d) |
| 10 | **Proposition B**: for all large $d$, $\mathbb P\{N_d=0\}\ge e^{-C''d^{m/2}}$ ($d$ even) and $\mathbb P\{Z(s_d)\cap\mathbb RX\cong Z(\tau)\}\ge e^{-C''d^{m/2}}$ ($d$ odd); so the speed $d^{m/2}$ is optimal along every sequence of degrees | [proved] (Cameron–Martin + Royen's inequality; no sign condition) | §13 |
| 11 | $m=1$: lower tail at speed $\sqrt d$ for the number of real zeros on any real curve, $\mathbb EN_d\sim\pi^{-1}\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d$, and the minimal number of real zeros has probability $\ge e^{-C''\sqrt d}$ | [proved] (the mean is GW16 Theorem 1.1, also Letendre 2016 Theorem 1.3) | §14.1 |
| 12 | Multi-projective ensembles ($\mathbb CP^{m_1}\times\mathbb CP^{m_2}$, $\mathcal O(d,d)$): special case of 7, 8, 10; the fallback is not needed | [proved] | §14.2 |
| 13 | Optimality via positive association (Pitt), as for Kostlan | [failed] as a route: no sign control of the real Bergman kernel away from the diagonal; not needed (claim 10) | §14.3 |
| 14 | Lemma 14.2: for each even $d$ there are real metrics on $\mathcal O(1)\to\mathbb CP^1$, $C^\infty$-close to Fubini–Study, whose degree-$d$ real covariance is negative somewhere | [proved] | §14.3 |
| 15 | Toric metrics on $\mathcal O(1)\to\mathbb CP^1$: $\mathbb EN_d$ matches $\pi^{-1}\operatorname{length}_{\mathbf g}\sqrt d$ (ratios within $1\%$ for $d\ge256$, $0.06\%$ at $d=4096$, constant $6.7\%$ off Fubini–Study); $\mathbb P\{N_d<0.8\,\mathbb EN_d\}$ decays from about $0.08$ at $d=256$ to about $0.012$ at $d=4096$, roughly like $e^{-0.04\sqrt d}$ (the value $0.40$ at $d=64$ is a parity artefact) | [numerical] | §17.1 |
| 16 | Toric family, $d\le64$: no negative even-degree real covariance beyond rounding (confirmed in 60-digit arithmetic by the hostile audit, its §5.2) | [numerical] | §17.2 |
| 17 | Literature: no lower tail at speed $d^{m/2}$, or at any exponential or stretched-exponential speed, for the component count of general real algebraic ensembles was found; the published deviation bounds near the mean decay faster than every power of $d$ but not exponentially (Anc21 Theorem 1.1 for real zeros on real curves; AGLS25 Corollary 1.11 for volumes of zero sets). The mean is not new (claim 8), and no new probabilistic method is claimed (claim 18) | NEW AS FAR AS WE CAN TELL (the lower tail and the optimality, outside Kostlan's ensemble) | §3, §14.1 |
| 18 | Shorter proof of Theorem A′: the lower-deviation step of NS09, with the sub-mean-value inequality for holomorphic sections at scale $d^{-1/2}$ (Lemma 12.6′) as the analytic input; it uses neither §6′, nor (K1), nor Lemmas 7.2, 7.4, 9.4, 9.5 | [proved] (the method is NS09's; written out in the hostile audit, §7, and in the blind reconstruction, §4) | §12.5′ |

Parts: I (target, inputs, literature), II (proofs, §§4–14), III (§15 attack points, §16 recorded sheet text, §17 numerics).

### 0.5 Version 2 changes

Version 2 applies the fixes F1–F6 of the hostile audit (`audit_hostile_A.md`, §3) and its optional remarks O2–O5 (§10; O1 concerns item (8)
and is not for this file), and replaces the proposed sheet text by the recorded one. Section numbers refer to version 2.

- **F1 (variances of derivatives).** Corollary 7.1′(b): $\operatorname{Var}\partial^\alpha f^{(x)}(u)\le16$ for $|\alpha|\le3$ (was $\le2$, which fails for
  large $d$: the Bargmann–Fock values are $\prod_i(2\alpha_i-1)!!$, e.g. $3$ for $\partial_1^2$ and $15$ for $\partial_1^3$). A proof of (b) and the list of its
  later uses (Corollary 8.2′, hence Lemmas 10.1′ and 10.2′; Lemma 11.1′; Lemma 13.2(c)) were added; each needs only a bound uniform in $x$ and
  $d$. Corollary 7.3: $\le32+2C_A$ (was $\le4+2C_A$). Proof of Lemma 11.1′: the parenthesis reads "bounded by $16$" (was $2$).
- **F2 ((K1)).** §2, (K1): Ma–Marinescu's hypothesis (0.6) is quoted as a strict inequality; it holds for every $\varepsilon<2\pi$ and fails for
  $\varepsilon=2\pi$, and we take $\varepsilon=\pi$ ("Use here"). §15, item 1, accordingly.
- **F3 (double-cover form).** §0.2(c): item (8) gives the bound for $N_d$ (since $N(f_d)\le2N_d$), and the double-cover form of Theorem A′ is
  item (8); the bound for $N_d$ alone does not give (8). The same in claim 9, the verdict of §3, and §15, item 9 (retitled "The double-cover
  form and item (8)"). Theorem A′ already stated the double-cover form in version 1.
- **F4 (the mean is not new).** It is credited to NS16 Theorem 3, Ancona's habilitation Theorem 1.5.3, and for $m=1$ GW16 Theorem 1.1 (and
  Letendre 2016, Theorem 1.3) in: the STATUS paragraph; §0.3 (paragraph after Corollary A″); claims 8 and 11; §3 (verdict and "Means"
  bullet); §12″ (heading and first paragraph); Remarks 12.4″(a); the proof of Corollary 14.1 and the novelty paragraph of §14.1.
- **F5 (method; deviation bounds).** New §12.5′: the shorter proof of Theorem A′ by the lower-deviation step of NS09, with Lemma 12.6′ (a
  sub-mean-value inequality at scale $d^{-1/2}$), a five-step proof, and what it uses and avoids; new claim 18; §12′ now opens by pointing to
  it. The STATUS paragraph, claims 7 and 17, the verdict of §3 and the new §15, item 10, say that no new probabilistic method is claimed. In
  §14.1 the sentence presenting the mechanism as that of BDFZ20 is replaced by the shorter proof and the remark that the longer proof follows
  item (8). "Polynomial" deviation bounds now read "faster than every power of $d$, but not exponential": §3 (variance bullet, $m=1$ bullet,
  closing paragraph), §14.1, claim 17.
- **F6 (numerics record).** §17.1: `toric_cp1_out.txt` was written by an earlier version of `toric_cp1.py`; run 1 was repeated with the current
  script and the same seed (`code_A/toric_cp1_out_rerun.txt`, 08:36 PT), which reproduces it exactly and adds `tail0.9`. The tail decay is
  quoted from $d=256$ to $d=4096$, with the audit's values, and the value at $d=64$ is explained as a parity artefact. Claim 15 accordingly.
- **O2.** §3, variance bullet: AGLS25 also covers families with a stationary local scaling limit, Kostlan polynomials included.
- **O3.** §0.2(c) and claim 9: $\delta_d\le1$ for $m=2$ (a component with connected preimage is a one-sided curve, and $\mathbb RP^2$ contains no two
  disjoint one-sided curves).
- **O4.** §17.2 and claim 16: the audit's 60-digit confirmation, and the $e^{-cd}$ decay of the margin.
- **O5.** Proof of Lemma 14.2: $\int_0^{2\pi}e^{\pm id\beta}\cos(d\beta)\,d\beta=\pi$ is real, so the conclusion does not depend on the sign convention.
- **§16.** The proposed sheet text is replaced by a note on what the coordinator recorded (the audit's §9 text with two additions) and verbatim
  quotations of item (15) (sheet lines 278–297), its proof in brief (lines 388–408) and its credit (lines 477–486) at commit f53436eb, checked
  byte for byte by a script. The old bibliography proposal is gone with it.
- **Other.** The title, the STATUS paragraph and the log line; §1, a bullet on the version 2 readings and sources; the "Parts" line; the
  ledger's introductory sentence.
- **Version 2.1** (saved Mon Dec 21 09:12 AM PST 2026; remarks R1–R3 of the audit's check of version 2): §17.2, the smallest tested margin at $d=64$ is $5.4\cdot10^{-39}$ ($b=0.5$), and the 60-digit check is needed for $d=64$ and for $(b,d)=(0.5,32)$; §3, AGLS25's $d$ in $O(R^{-pd})$ is the dimension.

*Statements.* Changed, as F1 requires: Corollary 7.1′(b) (the bound $2$ becomes $16$) and Corollary 7.3 ($4+2C_A$ becomes $32+2C_A$). Added:
Lemma 12.6′, in §12.5′. The quoted hypothesis (0.6) in (K1) is now a strict inequality, used with $\varepsilon=\pi$; this is a citation, not a
statement of ours. Theorem A′, Corollary A″, Proposition B, Corollary 14.1, Lemma 14.2 and every other statement are unchanged, and no tag in
the ledger changed.

## 1. Readings (done before 06:40 PT)

- The plan, §3 of `targets/NINTH_PASS_CANDIDATES.md`: the route §6′–§12′, the risks (uniformity of the kernel expansions, $C^3$ control), the
  multi-projective fallback, and its literature check 4 (rarefaction concerns many components or means).
- The verified base, read-only: `targets/kostlan-lower-tail/constructor_A.md` (all of it, in particular §§6–12 and Proposition B),
  `blind_reconstruction_A.md` (in particular its Lemmas 5.3–5.8, the Voronoi-net sandwich, and §6 on optimality by Cameron–Martin and the
  Gaussian correlation inequality), `audit_hostile_A.md`, `audit_hostile_A2.md`, `AUDIT.md`.
- The N095 sheet `problems/N095-*/problem.tex`: items (1) and (8), the proof-in-brief, credit and "Still open" paragraphs, the bibliography.
- Third-party sources, downloaded to `/tmp/kodaira/src` only: Ma–Marinescu arXiv:1310.3776 and arXiv:1302.2346; Dai–Liu–Ma
  arXiv:math/0404494; Nazarov–Sodin arXiv:1507.02017; Ancona arXiv:1806.10481, arXiv:2009.11951, arXiv:2109.13538; Ancona–Cao
  arXiv:2610.24134; Letendre arXiv:1408.2107, arXiv:1608.05658; Letendre–Puchol arXiv:1707.09771; Ancona–Gass–Letendre–Stecconi
  arXiv:2501.10226.
- Not read, as instructed: the in-flight folders listed in the task, `STATE.md`, `PROGRESS.md`.
- Version 2 (from 08:33 PT): `AUDIT.md` and `audit_hostile_A.md` in full; the headings and §§4, 10 of `blind_reconstruction_A.md`; the
  N095 sheet at commit f53436eb (item (15), its proof in brief and credit, the "Answer" clause, "Still open", the audit record, the
  bibliography), read with `git show` and identical to the working-tree file. Sources checked for version 2, in `/tmp/kodaira/src` only:
  Ma–Marinescu arXiv:1310.3776, (0.6) (a strict inequality); Letendre arXiv:1408.2107, Theorem 1.3 and his normalisation
  $\omega=\frac i2R^h$ (so his metric is $\mathbf g$); Gayet–Welschinger arXiv:1207.1579, Theorem 1.1 ("theorem-un"); Ancona's habilitation memoir
  (text of the author's PDF), Theorem 1.5.3 and Corollary 1.5.7; Ancona–Gass–Letendre–Stecconi arXiv:2501.10226 (abstract and the
  concentration corollary).

## 2. Cited theorems, with exact hypotheses

Throughout, $n=m=\dim_{\mathbb C}X$. The theorems are stated for the metric $g_\omega$, which is the metric the sources use; §4 converts to $\mathbf g$.

**(K1) Exponential decay with derivatives.** X. Ma, G. Marinescu, *Exponential estimate for the asymptotics of Bergman kernels*, Math. Ann. 362
(2015), 1327–1347 (arXiv:1310.3776), Theorem 0.1, and the theorem of §3.1 ("The holomorphic case") of the arXiv version, which applies
Theorem 0.1 to the Bergman projection onto $L^2$ holomorphic sections.

*Hypotheses.* $(X,J,g^{TX})$ is a complete Hermitian manifold such that $R^L,J,g^{TX}$ (and $R^E$) have bounded geometry, i.e. all their
covariant derivatives are bounded and the injectivity radius is positive (automatic for compact $X$); $(L,h^L)$ is a holomorphic Hermitian line
bundle with Chern connection $\nabla^L$; and there is $\varepsilon>0$ with
$\sqrt{-1}R^L(\cdot,J\cdot)>\varepsilon\,g^{TX}(\cdot,\cdot)$ on $X$ (their (0.6), a strict inequality). $P_p(x,x')$ is the Schwartz kernel, with respect to the
Riemannian volume form of $g^{TX}$, of the orthogonal projection of $L^2(X,L^p\otimes E)$ onto the $L^2$ holomorphic sections.

*Conclusion (their (0.7)).* There are $c>0$ and $p_0$ such that for every $k\in\mathbb N$ there is $C_k$ with
$$|P_p(x,x')|_{\mathcal C^k}\le C_k\,p^{n+k/2}\exp\bigl(-c\sqrt p\,d(x,x')\bigr)\qquad(p\ge p_0,\ x,x'\in X),$$
where $d$ is the distance of $g^{TX}$ and $|\cdot|_{\mathcal C^k}$ is the pointwise norm of the derivatives of order $\le k$ in both variables, taken
with the connections induced by $\nabla^L$, $\nabla^E$ and the Levi-Civita connection.

*Use here.* $X$ compact, $E=\mathbb C$, $g^{TX}=g_\omega$. Since $R^h=-2\pi i\,\omega$, we get $\sqrt{-1}R^h(u,Ju)=2\pi\,g_\omega(u,u)$, so the strict
inequality (0.6) holds for every $\varepsilon<2\pi$ (and fails for $\varepsilon=2\pi$); we take $\varepsilon=\pi$. The constants $c$ and $p_0$ of (0.7) are those
attached to $\varepsilon=\pi$; nothing else depends on $\varepsilon$. The volume form is $dv_X$, and $L^2$ holomorphic sections are just $H^0(X,L^p)$.

**(K2) Full off-diagonal expansion with Agmon factor.** X. Dai, K. Liu, X. Ma, *On the asymptotic expansion of Bergman kernel*, J. Differential
Geom. 72 (2006), 1–41, Theorem 4.18′. In the arXiv source (math/0404494) it is the unnumbered "Theorem 3.18′", which follows from Theorem 3.17
(label `tue17`) and the localisation (1c19). Ma–Marinescu (arXiv:1302.2346, Remark 2 after Theorem 1) restate the compact Kähler case and
record that the near-diagonal form is [MM07, Theorem 4.1.24] (book: Holomorphic Morse inequalities and Bergman kernels, Progress in Math. 254,
2007) and the full form is [DLM06, Theorem 4.18′] = [MM07, Theorem 4.2.1].

*Hypotheses, in the case used here.* $(X,\omega)$ is a compact Kähler manifold, $(L,h)$ a holomorphic Hermitian line bundle with
$\frac{\sqrt{-1}}{2\pi}R^L=\omega$ (prequantum), $E=\mathbb C$, $g^{TX}=g_\omega$ (DLM's "$\mathbf J=J$", so that all their $a_j$ equal $2\pi$,
DLM §4.1), $P_p$ as in (K1). DLM fix $\varepsilon>0$ smaller than a quarter of the injectivity radius. For $x_0\in X$, the ball
$B^{T_{x_0}X}(0,\varepsilon)$ is identified with $B^X(x_0,\varepsilon)$ by $\exp_{x_0}$, and $L_Z$ with $L_{x_0}$ by $\nabla$-parallel transport along
$t\mapsto\exp_{x_0}(tZ)$. This turns $P_p$ into a function $P_{p,x_0}(Z,Z')\in\operatorname{End}(L^p_{x_0})=\mathbb C$ of $|Z|,|Z'|<\varepsilon$,
smooth in $x_0$. Further, $\kappa_{x_0}$ is defined by $dv_X(Z)=\kappa_{x_0}(Z)\,dv_{T_{x_0}X}(Z)$, so $\kappa_{x_0}(0)=1$, and
$$\mathcal P(Z,Z')=\exp\Bigl(-\frac\pi2\sum_{i=1}^n\bigl(|z_i|^2+|z_i'|^2-2z_i\bar z_i'\bigr)\Bigr),$$
with $z_i$ the complex coordinates of $Z$ in a $g_\omega$-orthonormal basis $(e_{2i-1},e_{2i}=Je_{2i-1})$ of $T_{x_0}X$ (DLM (ue62) with
$\det_{\mathbb C}\mathcal J=(2\pi)^n$, $|\mathcal J|=2\pi$; the same formula as Ma–Marinescu's (toe1.3)). The expression does not depend on the
basis: $\sum_iz_i\bar z_i'$ is the Hermitian product $g_\omega(Z,Z')\pm\sqrt{-1}\,g_\omega(JZ,Z')$.

*Conclusion.* For all $k,m',m''\in\mathbb N$ there are $N\in\mathbb N$ and $C,c>0$ such that for all multi-indices with
$|\alpha|+|\alpha'|\le m'$, all $x_0\in X$, all $Z,Z'\in T_{x_0}X$ with $|Z|,|Z'|\le\varepsilon$ and all $p\ge1$,
$$\Bigl|\partial_Z^\alpha\partial_{Z'}^{\alpha'}\Bigl(\frac1{p^n}P_{p,x_0}(Z,Z')-\sum_{r=0}^k\mathcal P^{(r)}(\sqrt pZ,\sqrt pZ')\kappa_{x_0}^{-1}(Z')p^{-r/2}\Bigr)\Bigr|_{\mathcal C^{m''}(X)}
\le Cp^{-(k+1-m')/2}(1+\sqrt p|Z|+\sqrt p|Z'|)^N e^{-c\sqrt p|Z-Z'|}+O(p^{-\infty}),$$
with $\mathcal P^{(0)}=\mathcal P$ (DLM (ue63), $E=\mathbb C$). Here $\mathcal C^{m''}(X)$ is the norm in the parameter $x_0$, and $O(p^{-\infty})$ is a
term whose $\mathcal C^{l}$-norm is at most $C_{l,l'}p^{-l'}$ for all $l,l'$. **We use only $k=0$, $m''=0$ and $m'\le6$.** Uniformity in $x_0$ is
part of the statement. The real structure is never needed as a hypothesis: for $x_0\in\mathbb RX$ we restrict to $Z,Z'\in T_{x_0}\mathbb RX$
(§4).

**(K3) Diagonal.** DLM Theorem 0.3 (the Kähler case of their Theorem 0.1, with $\mathbf J=J$, $E=\mathbb C$): $P_p(x,x)=p^n+O(p^{n-1})$ uniformly
on $X$ ($b_0=1$). This is also the case $Z=Z'=0$ of (K2).

**(NS1) Nazarov–Sodin, Theorem 1** (Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
Gaussian random functions, J. Math. Phys. Anal. Geom. 12 (2016), arXiv:1507.02017). For a continuous centred stationary Gaussian field $F$ on
$\mathbb R^m$ whose spectral measure $\rho$ satisfies ($\rho1$) $\int|\lambda|^4d\rho<\infty$ (so that $F\in C^{2-}$),
($\rho2$) $\rho$ has no atoms, ($\rho3$) $\rho$ is not supported on a linear hyperplane, there is $\nu(F)\ge0$ such that for every bounded open
convex $S$ containing the origin (in particular the unit ball) $N_S(R;F)/\operatorname{vol}(RS)\to\nu(F)$ almost surely and in $L^1$ as
$R\to\infty$, where $N_S(R;F)$ counts the components of $Z(F)$ contained in $RS$; in particular $\mathbb EN_S(R;F)<\infty$ for large $R$, hence
for all $R$ by monotonicity in $S$. If moreover ($\rho4$) holds, $\nu(F)>0$. $F_{BF}$ (Gaussian spectral measure) satisfies ($\rho1$)–($\rho4$). For a linear
isomorphism $T$, $\nu(F\circ T)=|\det T|\,\nu(F)$ (NS16 §1.1.4).

**(NS3) Nazarov–Sodin, Theorem 3** (the manifold version of their Theorem 2), with the definitions it uses (NS16 §§1.2–1.4).
*Setting.* $\mathcal X$ is an $m$-dimensional $C^2$ manifold without boundary covered by countably many charts. A *parametric Gaussian
ensemble* $(f_L)$ on $\mathcal X$ (or on an open $U\subset\mathbb R^m$) is a family of continuous centred Gaussian functions indexed by a countable
set of numbers $L\ge1$ accumulating only at $+\infty$; all are assumed *normalised*, $\mathbb Ef_L(x)^2=1$. On an open $U\subset\mathbb R^m$, with
$K_L$ the covariance of $f_L$, $\|g\|_{L,Q,k}=\max_{|\alpha|,|\beta|\le k}\max_{x,y\in Q}L^{-|\alpha|-|\beta|}|\partial_x^\alpha\partial_y^\beta g(x,y)|$,
$C_{x,L}(i,j)=L^{-2}\partial_{x_i}\partial_{y_j}K_L(x,y)|_{y=x}$ and $K_{x,L}(u,v)=K_L(x+u/L,x+v/L)$, the ensemble is *tame* if
(i) (*locally uniformly controllable*) for every compact $Q\subset U$: $\liminf_{L\to\infty}\inf_{x\in Q}\det C_{x,L}>0$ and
$\limsup_{L\to\infty}\|K_L\|_{L,Q,2}<\infty$; and, for all $x$ in a Borel set $U'\subset U$ of full Lebesgue measure,
(ii) there is a continuous $k_x$ with $K_{x,L}(u,v)\to k_x(u-v)$ for all $u,v\in\mathbb R^m$ (*translation-invariant limit*), and
(iii) the spectral measure $\rho_x$ of $k_x$ has no atoms. (For a covariance kernel $K\in C^{k,k}$, NS16 note that
$\|K\|_{L,Q,k}=\max_{|\alpha|\le k}\max_{x\in Q}L^{-2|\alpha|}|\partial_x^\alpha\partial_y^\alpha K(x,y)|_{y=x}|$, by Cauchy–Schwarz.)
On $\mathcal X$, $(f_L)$ is tame if $(f_L\circ\pi)$ is tame on $U$ for every chart $\pi:U\to\mathcal X$. A *component counting measure* of $f$ is a
Borel measure $n$ (its dependence on the sample need not be measurable) with $\operatorname{spt}n\subset Z(f)$ and $n$-mass one on each
connected component of $Z(f)$. For tame ensembles on $U$, $\bar\nu(x)=\nu(F_x)$, where $F_x$ is the stationary Gaussian function with covariance
$k_x$ (NS16, after Definition 6, via Theorem 1).
*Conclusion (Theorem 3).* If $(f_L)$ is tame on $\mathcal X$, then (i) there is a locally finite Borel measure $n_\infty\ge0$ on $\mathcal X$ such that for
every choice of component counting measures $n_L$ of $f_L$ and every $\phi\in C_0(\mathcal X)$,
$\lim_{L\to\infty}\mathbb E^*\bigl|L^{-m}\int\phi\,dn_L-\int\phi\,dn_\infty\bigr|=0$ ($\mathbb E^*$ the upper expectation); (ii) for every chart
$\pi:U\to\mathcal X$, $n_\infty$ coincides on $\pi(U)$ with $\pi_*(\bar\nu_\pi\,\mathrm{Leb})$, $\bar\nu_\pi$ the intensity of $(f_L\circ\pi)$; (iii) (density with
respect to a compatible volume; not needed beyond (ii)).

**(Tools)** Royen's Gaussian correlation inequality: for a centred Gaussian measure $\gamma$ on $\mathbb R^N$ and closed convex symmetric
$K_1,K_2$, $\gamma(K_1\cap K_2)\ge\gamma(K_1)\gamma(K_2)$ (Royen 2014; Latała–Matlak 2017); by induction $\gamma(\bigcap_jK_j)\ge\prod_j\gamma(K_j)$.
Cameron–Martin for symmetric sets: for $\gamma$ centred Gaussian on $\mathbb R^N$ with Cameron–Martin norm $|\cdot|_H$ and $K$ symmetric convex,
$\gamma(K+h)\ge e^{-|h|_H^2/2}\gamma(K)$ (write $\gamma(K+h)=e^{-|h|_H^2/2}\int_Ke^{-\ell_h}d\gamma$ with $\ell_h$ linear, and use Jensen and
$\int_K\ell_hd\gamma=0$). Borell–TIS, Hoeffding, Morrey's inequality (Gilbarg–Trudinger, Lemma 7.16), the parametric transversality theorem
(Guillemin–Pollack, Ch. 2 §3).

## 3. Literature check (searches done 06:42–06:50 PT)

**Verdict: NEW AS FAR AS WE CAN TELL**, for every $m\ge1$ and every $(X,L,h)$ other than Kostlan's ensemble, where the double-cover form of
Theorem A′ is item (8). The verdict concerns the lower tail (Theorem A′ and the tail bound of Corollary A″) and the optimality (Proposition B).
The mean is not new (NS16 Theorem 3; see "Means" below), and no new probabilistic method is claimed (§12.5′). For $m=1$ (real zeros on real
algebraic curves) see the end of this section.

*Searches* (arXiv API, abstracts, on the queries listed; full output kept in `/tmp/kodaira/lit_search{1,2,3}.txt`):
`"real zeros" AND "real curve"`; `"real algebraic" AND concentration`; `"lower tail" AND nodal`; `"large deviation" AND "real algebraic"`;
`"Betti numbers" AND "real algebraic" AND random`; `exponential AND "real zeros" AND "line bundle"`; `"connected components" AND "Bergman kernel"
AND random`; `"random real algebraic" AND components`; `"real algebraic" AND random AND concentration`; `"real algebraic" AND deviation`;
`rarefaction`; `"random sections" AND real AND concentration`; `"nodal domains" AND "exponential concentration"`; `"number of connected
components" AND concentration AND Gaussian`; `Kostlan AND concentration`; author searches Ancona, Letendre, Gass; `"real algebraic" AND Gaussian
AND exponential`; `"real zeros" AND exponential AND concentration`.

*What exists.*
- Exponential *rarefaction* of hypersurfaces with many components: Gayet–Welschinger (Publ. IHÉS 113 (2011), curves with close to the maximal
  number of components), Ancona (arXiv:2009.11951, maximal hypersurfaces in any dimension; arXiv:2109.13538, complete intersections with
  high total Betti number), Bayraktar–Karaca (arXiv:2212.02343, sub-Gaussian coefficients), Diatta–Lerario (low degree approximation). These
  concern counts of the order of the maximal count $\asymp d^m$, far above the mean $\asymp d^{m/2}$, not concentration near the mean.
  (Ancona–Cao, arXiv:2610.24134, found by the author search, concerns total Betti numbers of complex hypersurfaces for big line bundles and is
  not probabilistic.)
- *Means and lower bounds for means*: the mean of $N_d$ is known. It is Nazarov–Sodin Theorem 3 for these ensembles (tame ensembles; their
  §2.2 treats Kostlan), stated in this generality as a theorem of Nazarov and Sodin in Ancona's habilitation memoir (*Topology and
  geometry of random projective submanifolds*, Université Côte d'Azur, 2025), Theorem 1.5.3: $\lim_d\mathbb E(b_0(\mathbb RZ_s))/(\sqrt d^{\,n}\operatorname{Vol}(\mathbb RX))=c(n)$.
  For $m=1$: Gayet–Welschinger, J. Eur. Math. Soc. 18 (2016), 733–772 (arXiv:1207.1579), Theorem 1.1, "when $n=1$ … $E(b_0)\sim
  \frac{Length_h(\mathbb RX)}{\sqrt\pi}\sqrt d$" in the metric of $\omega=\frac i{2\pi}R^h$, that is $\pi^{-1}\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d$; and Letendre,
  J. Funct. Anal. 270 (2016) (arXiv:1408.2107), Theorem 1.3 with $n=r=1$, in his normalisation $\omega=\frac i2R^h$, whose metric is $\mathbf g$.
  Further: Gayet–Welschinger (Betti numbers, arXiv:1303.3035 and their 2014–2016 papers), Letendre (expected volume in every codimension,
  arXiv:1408.2107), Kişisel–Bayraktar (arXiv:2604.18350, barrier method
  for Kostlan plane curves: many long components in expectation, and a lower bound for the probability that given points lie in different
  components of the complement).
- *Variance and moments*: Letendre (arXiv:1608.05658) and Letendre–Puchol (arXiv:1707.09771): variance of linear statistics of the volume of
  $Z(s_d)\cap\mathbb RX$; Letendre also proves $\mathbb P\{Z(s_d)\cap U=\varnothing\}=O(d^{-m/2})$ for open $U\subset\mathbb RX$ (codimension
  $r<m$; a polynomial hole bound). Ancona–Letendre (arXiv:1911.12182): all central moments, strong law and CLT for real zeros of Kostlan
  polynomials and of real sections over real curves in the complex Fubini–Study model; Ancona–Letendre (arXiv:2307.10659) and Gass–Stecconi
  (arXiv:2305.17586): finiteness of moments; Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226): cumulants of nodal volumes for stationary
  fields and, more generally, for families with a stationary local scaling limit, Kostlan polynomials included; their concentration corollary
  (Corollary 1.11) gives $O(R^{-pd})$ for every $p$ for a fixed relative deviation of the nodal volume (in their notation $d$ is the
  dimension, not our degree, and $R$ the scale parameter, $R=\sqrt n$ for Kostlan polynomials of degree $n$), faster than every power but not
  exponential. Ancona's habilitation (Corollary 1.5.7) states this volume bound for general real algebraic manifolds.
- *$m=1$, general real curves*: Ancona (IMRN 2021, arXiv:1806.10481), Theorem 1.1: $\mu\{|\#Z-\mathbb E\#Z|>c(d)\sqrt d\}=O\bigl(c(d)^{-k}d^{-(1+\alpha)/2}\bigr)$
  for every $k$; for a fixed relative deviation this decays faster than every power of $d$ ("goes to zero faster than all polynomials", in
  his words), but it is not exponential. His remark after Theorem 1.1 says that for a real analytic metric an exponential bound "seems
  possible … This is a work in progress". We found no later paper with an exponential bound (author search on Ancona; topic searches above).
- *Component counts of general Gaussian fields*: polynomial or stretched-exponential lower tails only (Beliaev–Muirhead–Rivera arXiv:1811.08169,
  McAuley arXiv:2601.04002), as recorded on the N095 sheet; exponential concentration only for eigenfunction ensembles (Nazarov–Sodin
  2009, Rozenshein, Lakshmi Priya).

Nothing we found proves a lower tail for the component count of $Z(s_d)\cap\mathbb RX$ for general real algebraic ensembles at speed
$d^{m/2}$ or at any exponential or stretched-exponential speed. For $m=1$ the published deviation bounds near the mean for general real
curves decay faster than every power of $d$ but not exponentially (Ancona; Ancona–Letendre in the Fubini–Study model), and the same holds
for the volume of the real zero set in every dimension (Ancona–Gass–Letendre–Stecconi, Corollary 1.11; Ancona's habilitation, Corollary
1.5.7). For $m=1$ and Kostlan, the lower tail at speed $\sqrt n$ up to a logarithm is Aguirre–Nguyen–Wang (sheet item (8)); no novelty is
claimed there.

# Part II. The proof

Section numbers from §6 on follow `kostlan-lower-tail`; a prime marks a transplanted section. Its §5 (setting, notation and statement)
corresponds to §0 here, and §4 here (the real structure) has no analogue there.

## 4. The real structure: geometric facts [proved; standard] (saved Mon Dec 21 06:57 AM PST 2026)

Write $\iota(X)$ for the injectivity radius of $(X,\mathbf g)$ and $\varepsilon_K$ for the radius $\varepsilon$ of (K2) (a $g_\omega$-radius). Put
$$\iota_0=\tfrac14\min\bigl(\iota(X),\sqrt\pi\,\varepsilon_K\bigr)>0 ,$$
so that every $\mathbf g$-ball of radius $4\iota_0$ lies in the domain of (K2).

**Lemma 4.1.**
(a) $c_X^*\omega=-\omega$; $c_X$ is an isometry of $g_\omega$ and of $\mathbf g$, and preserves $dv_X$.
(b) $C:u\mapsto c_{L^d}\circ u\circ c_X$ is an antiunitary involution of $L^2(X,L^d)$ that preserves $H^0(X,L^d)$. The product is real on
$\mathrm{Fix}(C)$, $H^0=\mathbb RH^0_d\oplus i\,\mathbb RH^0_d$, and an orthonormal basis $(S_j)$ of $\mathbb RH^0_d$ is a complex orthonormal basis
of $H^0(X,L^d)$.
(c) $P_d(x,y)=\sum_jS_j(x)\otimes S_j(y)^*$, where $S_j(y)^*=h^d(\cdot,S_j(y))$. For $x,y\in\mathbb RX$, $P_d(x,y)$ maps $\mathbb RL^d_y$ into
$\mathbb RL^d_x$, and for $a\in\mathbb RL^d_x$ the section $\varphi_{x,a}:=P_d(\cdot,x)a=\sum_jh^d(a,S_j(x))S_j$ lies in $\mathbb RH^0_d$, with
$\langle s,\varphi_{x,a}\rangle=h^d(s(x),a)$ for $s\in\mathbb RH^0_d$.
(d) $\mathbb RX$ is a closed totally geodesic submanifold of $(X,\mathbf g)$ of dimension $m$, and $T_x\mathbb RX$ is totally real with
$J\,T_x\mathbb RX=(T_x\mathbb RX)^\perp$.
(e) If $x,x'\in\mathbb RX$ and $d_X(x,x')<\iota(X)$, the minimising geodesic of $X$ from $x$ to $x'$ is unique and lies in $\mathbb RX$; so
$d_{\mathbb RX}(x,x')=d_X(x,x')$. Consequently, for $x\in\mathbb RX$ and $t<\iota(X)$, $B_{\mathbb RX}(x,t)=B_X(x,t)\cap\mathbb RX=\exp_x(T_x\mathbb RX\cap B(0,t))$
and $\exp_x$ is a diffeomorphism from $T_x\mathbb RX\cap B(0,t)$ onto it.
(f) $C\circ\nabla_v=\nabla_{dc_X v}\circ C$ (on $L$, hence on $L^d$). Every continuous real unit section of $\mathbb RL^d$ over an open subset of
$\mathbb RX$ is $\nabla$-parallel along $\mathbb RX$. For $x\in\mathbb RX$ and a unit $e\in\mathbb RL_x$, let $e_{L,x}$ be the $\nabla$-parallel
transport of $e$ along the radial geodesics of $X$ from $x$, on $B_X(x,4\iota_0)$, and $e_x:=e_{L,x}^{\otimes d}$; then $e_x$ is the radial
parallel frame of $L^d$, and on $B_{\mathbb RX}(x,4\iota_0)$ it is real, of norm one, and parallel.
(g) For $x\in\mathbb RX$ and $Z,Z'\in T_x\mathbb RX$ with $|Z|_{\mathbf g},|Z'|_{\mathbf g}<4\iota_0$, the function $P_{d,x}(Z,Z')$ of (K2), computed
with the frame $e_x$, is real, and $\mathcal P(\sqrt dZ,\sqrt dZ')=\exp(-\frac\pi2d|Z-Z'|_{g_\omega}^2)=\exp(-\frac d2|Z-Z'|_{\mathbf g}^2)$.

*Proof.* (a) Let $e$ be a local holomorphic frame of $L$ on $U$; then $e'=c_L\circ e\circ c_X$ is a holomorphic frame on $c_X(U)$ with
$|e'|_h^2\circ c_X=|e|_h^2$ (because $h(c_La,c_La)=h(a,a)$). With $R^h=\partial\bar\partial\log|e|_h^{-2}$ on $U$ and the same formula for $e'$ on
$c_X(U)$, and $c_X^*\partial=\bar\partial c_X^*$ ($c_X$ antiholomorphic), one gets $c_X^*R^h=\overline{R^h}$, i.e. $c_X^*\omega=-\omega$ since
$R^h=-2\pi i\omega$ with $\omega$ real. With $dc_X\circ J=-J\circ dc_X$:
$g_\omega(dc_Xu,dc_Xv)=\omega(dc_Xu,J\,dc_Xv)=-(c_X^*\omega)(u,Jv)=g_\omega(u,v)$. Isometries preserve the Riemannian measure.
(b) $c_{L^d}\circ s\circ c_X$ is holomorphic when $s$ is (two antiholomorphic maps). By (a), $\langle Cu,Cv\rangle=\overline{\langle u,v\rangle}$; so the
product is real on $\mathrm{Fix}(C)$, and $u=\frac{u+Cu}2+i\frac{u-Cu}{2i}$ gives the splitting. A real orthonormal basis of $\mathbb RH^0_d$ is
orthonormal for the Hermitian product and spans $H^0$ over $\mathbb C$.
(c) The first formula holds for every complex orthonormal basis. For $x,y\in\mathbb RX$ and $a\in\mathbb RL^d_y$, $h^d(a,S_j(y))$ is real
($h^d(c a,c b)=\overline{h^d(a,b)}$ and $a$, $S_j(y)=c_{L^d}S_j(c_Xy)$ are real), and $S_j(x)\in\mathbb RL^d_x$. The rest is (b) and the reproducing
property.
(d) Each component of the fixed set of an isometric involution is a closed totally geodesic submanifold (Kobayashi, *Transformation groups in
differential geometry*, Thm. II.5.1). $T_x\mathbb RX$ is the $(+1)$-eigenspace of the isometric involution $dc_X$; $J$ maps it onto the
$(-1)$-eigenspace, which is its orthogonal complement; so both have real dimension $m$.
(e) Since $d_X(x,x')<\iota(X)$, there is exactly one minimising geodesic $\gamma$ from $x$ to $x'$. $c_X\circ\gamma$ is a minimising geodesic with
the same endpoints, hence equals $\gamma$, so $\gamma\subset\mathrm{Fix}(c_X)=\mathbb RX$ and $d_{\mathbb RX}(x,x')\le\operatorname{length}\gamma=d_X(x,x')\le
d_{\mathbb RX}(x,x')$. The ball statements follow ($\exp_x$ is injective on $B(0,\iota(X))\subset T_xX$, and geodesics of $X$ tangent to
$\mathbb RX$ stay in $\mathbb RX$ by (d)).
(f) $D_vs:=C(\nabla_{dc_Xv}(Cs))$ is a connection on $L$ (antilinearity of $C$ is used twice), compatible with $h$ by (a), and its
$(0,1)$-part annihilates holomorphic sections: for real $v$, $D_vs+iD_{Jv}s=C(\nabla_{dc_Xv}Cs+i\nabla_{J\,dc_Xv}Cs)=2C(\nabla^{0,1}_{dc_Xv}Cs)=0$ if $s$
is holomorphic. By uniqueness of the Chern connection $D=\nabla$. If $\gamma$ is a curve in $\mathbb RX$ and $s$ is parallel along $\gamma$ with
$s(0)$ real, then $Cs$ is parallel along $c_X\circ\gamma=\gamma$ with the same initial value, so $Cs=s$: parallel transport along curves of
$\mathbb RX$ preserves $\mathbb RL$ and $|\cdot|_h$. If $e$ is a real unit section over an open set of $\mathbb RX$ and $v\in T\mathbb RX$, then
$\nabla_ve$ is real (by the first statement with $dc_Xv=v$) and $2\,h(\nabla_ve,e)=v|e|^2=0$, so $\nabla_ve=0$. Radial geodesics from $x$ in
directions of $T_x\mathbb RX$ stay in $\mathbb RX$ (d), so $e_{L,x}$ is real and unit on $B_{\mathbb RX}(x,4\iota_0)$; tensor powers of parallel
sections are parallel.
(g) $P_{d,x}(Z,Z')=h^d\bigl(P_d(\exp Z,\exp Z')e_x(\exp Z'),e_x(\exp Z)\bigr)$ is real by (c) and (f). Choose the orthonormal basis of (K2) with
$e_{2i-1}\in T_x\mathbb RX$ (possible by (d)); then the coordinates $z_i,z_i'$ of $Z,Z'$ are real and
$\mathcal P(Z,Z')=\exp(-\frac\pi2\sum_i(z_i-z'_i)^2)$. Finally $\mathbf g=\pi g_\omega$. $\square$

**Lemma 4.2 (volume of small balls).** There is a function $\theta(t)\downarrow1$ as $t\downarrow0$ such that
$\theta(t)^{-1}\omega_mt^m\le\operatorname{vol}B_{\mathbb RX}(y,t)\le\theta(t)\omega_mt^m$ for all $y\in\mathbb RX$ and $t\le\iota_0$, and
$\operatorname{vol}_{2m}B_X(y,t)\le Ct^{2m}$ for all $y\in X$, $t>0$. *Proof:* normal coordinates; the volume density is $1+O(|Z|^2)$ uniformly on the
compact manifold. $\square$

## 6′. White-noise representation and finite range [proved; new in this generality, elementary] (saved 06:57 PT)

Let $H=\mathbb RL^2(X,L^d)=\{u\in L^2(X,L^d;dv_X):Cu=u\}$, a real Hilbert space for $\langle u,v\rangle=\int h^d(u,v)dv_X$ (Lemma 4.1(b)), and let $W$ be
an isonormal Gaussian process on $H$, linear on the finite-dimensional subspace $\mathbb RH^0_d$. Fix $\chi\in C^\infty([0,\infty))$ with
$0\le\chi\le1$, $\chi=1$ on $[0,1]$, $\chi=0$ on $[4,\infty)$. For $r\ge1$, $x\in\mathbb RX$, $a\in\mathbb RL^d_x$ and $y\in X$ put
$$\chi_r(x,y)=\chi\bigl(d\,d_X(x,y)^2/r^2\bigr),\qquad \Psi_{x,a}=\chi_r(x,\cdot)\,\varphi_{x,a},\qquad \Phi_{x,a}=(1-\chi_r(x,\cdot))\,\varphi_{x,a}.$$
Let $d_0(r)$ be the least integer with $2r/\sqrt{d_0}\le\iota_0$.

**Lemma 6.0 (smooth versions).** Let $V\subset\mathbb R^k$ be open and $t\mapsto\phi_t\in H$ be $C^\infty$. Then $t\mapsto W(\phi_t)$ has a $C^\infty$
version, and for every multi-index, $\partial^\beta W(\phi_t)=W(\partial^\beta\phi_t)$ almost surely for all $t$.
*Proof.* For each $\beta$, $\mathbb E|W(\partial^\beta\phi_t)-W(\partial^\beta\phi_s)|^{2p}=c_p\|\partial^\beta\phi_t-\partial^\beta\phi_s\|^{2p}\le C|t-s|^{2p}$ locally,
so by Kolmogorov–Chentsov ($2p>k$) each $W(\partial^\beta\phi_t)$ has a continuous version. For a coordinate direction $e_l$, almost surely
$W(\partial^\beta\phi_{t+\tau e_l})-W(\partial^\beta\phi_t)=\int_0^\tau W(\partial_l\partial^\beta\phi_{t+\sigma e_l})d\sigma$ for all rational $t,\tau$ (both
sides are Gaussian with the same second moments, by Fubini), hence for all $t,\tau$ by continuity. So the continuous versions are the
partial derivatives of each other. (This is the argument of `kostlan-lower-tail`, Lemma 6.2.) $\square$

**Lemma 6.1 (representation and truncation).** Put $s_d:=\sum_jW(S_j)S_j$.
(a) $s_d$ has the law of the ensemble of (S).
(b) For $x\in\mathbb RX$ and $a\in\mathbb RL^d_x$: $h^d(s_d(x),a)=W(\varphi_{x,a})$ (identically, by linearity of $W$ on $\mathbb RH^0_d$).
(c) $\Psi_{x,a},\Phi_{x,a}\in H$, and $\varphi_{x,a}=\Psi_{x,a}+\Phi_{x,a}$.
(d) Let $d\ge d_0(r)$. There are random sections $F_r,G_r$ of $\mathbb RL^d\to\mathbb RX$ with $C^\infty$ paths such that, almost surely, for all
$x\in\mathbb RX$ and $a\in\mathbb RL^d_x$: $h^d(F_r(x),a)=W(\Psi_{x,a})$, $h^d(G_r(x),a)=W(\Phi_{x,a})$, and $s_d=F_r+G_r$ on $\mathbb RX$.
In a chart of $\mathbb RX$ with a smooth real unit frame $e$, the derivatives of $h^d(F_r,e)$ are $W$ of the derivatives of $x\mapsto\Psi_{x,e(x)}$.
(e) (Finite range.) For $E\subset\mathbb RX$ let $V_E=\{y\in X:d_X(y,E)\le2r/\sqrt d\}$. Then $F_r|_E$ is measurable with respect to
$\sigma\{W(u):u\in H,\ u=0\text{ a.e. off }V_E\}$. If $E_1,\dots,E_k\subset\mathbb RX$ satisfy $d_X(E_i,E_j)>4r/\sqrt d$ for $i\ne j$, then
$F_r|_{E_1},\dots,F_r|_{E_k}$ are independent.

*Proof.* (a) The $W(S_j)$ are i.i.d. $N(0,1)$. (b) $h^d(s_d(x),a)=\sum_jW(S_j)h^d(S_j(x),a)=W\bigl(\sum_jh^d(a,S_j(x))S_j\bigr)=W(\varphi_{x,a})$ by
Lemma 4.1(c) (the coefficients are real). (c) $\varphi_{x,a}\in\mathbb RH^0_d$ is real, and $\chi_r(x,c_Xy)=\chi_r(x,y)$ because $c_X$ is an isometry fixing
$x$ (Lemma 4.1(a)); so $C\Psi_{x,a}=\Psi_{x,a}$. (d) On a chart $V$ of $\mathbb RX$ with a smooth real unit frame $e$, the map
$(x,y)\mapsto\chi_r(x,y)P_d(y,x)e(x)$ is $C^\infty$ on $V\times X$: $d_X^2$ is smooth on $\{d_X<\iota(X)\}$, and $\chi_r$ vanishes on the open set
$\{d_X>2r/\sqrt d\}$, which together with $\{d_X<\iota(X)\}$ covers $V\times X$ since $2r/\sqrt d\le\iota_0<\iota(X)$. Hence $x\mapsto\Psi_{x,e(x)}$ and
$x\mapsto\Phi_{x,e(x)}$ are $C^\infty$ maps into $H$ (differentiate under the integral on the compact $X$), and Lemma 6.0 gives $C^\infty$ versions of
$W(\Psi_{x,e(x)})$ and $W(\Phi_{x,e(x)})$. The sections $W(\Psi_{x,e(x)})e(x)$ do not depend on the sign of $e$ (replacing $e$ by $-e$ replaces
$\Psi$ by $-\Psi$), so the versions on overlapping charts agree almost surely on a countable dense set, hence everywhere; this defines
$F_r$ and $G_r$. The identity $s_d=F_r+G_r$ holds a.s. at each point by (b), (c) and linearity of $W$, hence a.s. on a countable dense set, hence
everywhere by continuity. (e) For $x\in E$, $\Psi_{x,a}$ vanishes off $\bar B_X(x,2r/\sqrt d)\subset V_E$. $V_E$ is $c_X$-invariant ($c_X$ is an isometry
fixing $E$ pointwise). $F_r|_E$ is a measurable function of the family $W(\Psi_{x,\pm e(x)})$, $x$ in a countable dense subset of $E$ (by continuity).
If $V_1,\dots,V_k$ are pairwise disjoint and $c_X$-invariant, the subspaces $H_{V_i}=\{u\in H:u=0\text{ a.e. off }V_i\}$ are pairwise orthogonal, so
the Gaussian families $W(H_{V_i})$ are independent. Finally $d_X(E_i,E_j)>4r/\sqrt d$ gives $V_{E_i}\cap V_{E_j}=\varnothing$. $\square$

*Remark 6.2.* The white noise lives on all of $X$ (on real sections), while the field is used only on $\mathbb RX$. The cut-off is by the ambient
distance $d_X$; on $\mathbb RX$ it equals $d_{\mathbb RX}$ at the scales used (Lemma 4.1(e)). Nothing here needs a global frame of $\mathbb RL^d$,
which may be non-orientable.

## 7′. Uniform estimates from the Bergman kernel [proved; new] (saved 06:57 PT)

*Charts.* For $x\in\mathbb RX$ fix a linear isometry $O_x:(\mathbb R^m,|\cdot|)\to(T_x\mathbb RX,\mathbf g)$ and put
$$\psi_x(u)=\exp_x\bigl(O_xu/\sqrt d\bigr),\qquad |u|<\iota_0\sqrt d .$$
By Lemma 4.1(e), $\psi_x$ is a diffeomorphism onto $B_{\mathbb RX}(x,\iota_0)$ and maps $B(0,t)$ onto $B_{\mathbb RX}(x,t/\sqrt d)$. For a random
section $\sigma\in\{s_d,F_r,G_r\}$ of $\mathbb RL^d$ define the *normalised chart field*
$$\sigma^{(x)}(u)=d^{-m/2}\,h^d\bigl(\sigma(\psi_x(u)),e_x(\psi_x(u))\bigr),\qquad f^{(x)}:=s_d^{(x)},\quad F^{(x)}:=F_r^{(x)},\quad G^{(x)}:=G_r^{(x)} .$$
Since $|e_x|=1$, $|\sigma^{(x)}(u)|=d^{-m/2}|\sigma(\psi_x(u))|_{h^d}$ does not depend on the frame. Write $Z(u)=O_xu/\sqrt d\in T_x\mathbb RX$; in the
$g_\omega$-normalisation of (K2), $|Z(u)|_{g_\omega}=|u|/\sqrt{\pi d}$ and $\sqrt d\,Z(u)=O_xu$.

**Lemma 7.1 (local limit, uniform in the base point).** Let $K^{(x)}_d(u,v)=\mathbb Ef^{(x)}(u)f^{(x)}(v)$. For every $A\ge1$ there are $C_A$ and
$d_A$ such that for all $x\in\mathbb RX$, $d\ge d_A$, $|u|,|v|\le A$ and $|\alpha|,|\beta|\le3$:
$$\bigl|\partial_u^\alpha\partial_v^\beta\bigl(K^{(x)}_d(u,v)-e^{-|u-v|^2/2}\bigr)\bigr|\le C_Ad^{-1/2}.$$
*Proof.* $K^{(x)}_d(u,v)=d^{-m}\sum_jh^d(S_j(y),e_x(y))h^d(S_j(y'),e_x(y'))=d^{-m}P_{d,x}(Z(u),Z(v))$ with $y=\psi_x(u)$, $y'=\psi_x(v)$ (Lemma 4.1(c),(g)).
Apply (K2) with $k=0$, $m''=0$, $m'=|\alpha|+|\beta|\le6$. Since $\partial_u=d^{-1/2}\,\partial_{O_xu}$ in $Z$, the factor $d^{(m'-1)/2}$ is absorbed:
$$\bigl|\partial_u^\alpha\partial_v^\beta\bigl(d^{-m}P_{d,x}(Z(u),Z(v))-\mathcal P(O_xu,O_xv)\kappa_x^{-1}(Z(v))\bigr)\bigr|\le Cd^{-1/2}(1+2A)^N+O(d^{-\infty}).$$
By Lemma 4.1(g), $\mathcal P(O_xu,O_xv)=e^{-|u-v|^2/2}$, and $\partial_v^\gamma[\kappa_x^{-1}(O_xv/\sqrt d)]=O(d^{-|\gamma|/2})$ for $|\gamma|\ge1$, while
$|\kappa_x^{-1}(Z)-1|\le C|Z|$, all uniformly in $x$ (smooth dependence on $x$, compactness). $\square$

**Corollary 7.1′.** (a) For $d\ge d_1$: $\mathbb E(f^{(x)}(0),\nabla f^{(x)}(0))^{\otimes2}$ is within $\frac12$ of $I_{m+1}$ in operator norm for all $x$; in
particular $P_d(x,x)>0$ on $\mathbb RX$. (b) $\operatorname{Var}\partial^\alpha f^{(x)}(u)\le16$ for $|\alpha|\le3$, $|u|\le A$, $d\ge d_A'$.
*Proof of (b).* By Lemma 7.1 with $\beta=\alpha$ and $v=u$, $\operatorname{Var}\partial^\alpha f^{(x)}(u)$ is within $C_Ad^{-1/2}$ of
$\mathbb E(\partial^\alpha F_{BF}(0))^2=(-1)^{|\alpha|}\partial^{2\alpha}e^{-|t|^2/2}\big|_{t=0}=\prod_i(2\alpha_i-1)!!$ (with $(-1)!!=1$), which is $1$ for $|\alpha|\le1$,
at most $3$ for $|\alpha|=2$ and at most $15$ for $|\alpha|=3$ (attained by $\partial_1^3$). Take $d_A'\ge d_A$ with $C_A(d_A')^{-1/2}\le1$. $\square$
Every later use of (b) (Corollary 8.2′, hence Lemmas 10.1′ and 10.2′; Lemma 11.1′; Lemma 13.2(c)) needs only a bound uniform in $x$ and $d$.

**Lemma 7.2 (the remainder is small in $C^3$, uniformly in $d$).** There is $c>0$, and for every $A\ge1$ a constant $C_A$, such that for every
$r\ge1$ there is $d_2(r,A)\ge d_0(r)$ with
$$\operatorname{Var}\partial^\alpha G^{(x)}(u)\le C_Ae^{-cr}\qquad(x\in\mathbb RX,\ |u|\le A,\ |\alpha|\le3,\ d\ge d_2(r,A)).$$
*Proof.* Let $d\ge(A/\iota_0)^2$, so $\psi_x(\bar B_A)\subset B_{\mathbb RX}(x,\iota_0)$. By Lemma 6.1(d) and Lemma 6.0,
$\operatorname{Var}\partial^\alpha G^{(x)}(u)=d^{-m}\|\partial_u^\alpha\Phi_{\psi_x(u),e_x(\psi_x(u))}\|_H^2=d^{-m}\int_X|\partial_u^\alpha
Q_u(y)|^2_{h^d}\,dv_X(y)$ with $Q_u(y)=(1-\chi_r(\psi_x(u),y))P_d(y,\psi_x(u))e_x(\psi_x(u))$. Split $X$ into the near zone $\mathcal N=B_X(x,2\iota_0)$ and
its complement.

*Near zone.* Write $y=\exp_x(Z')$, $Z'\in T_xX$, $|Z'|_{\mathbf g}<2\iota_0$, and $w=\sqrt dZ'$. In the frame $e_x$ (defined on $B_X(x,4\iota_0)$),
$P_d(y,\psi_x(u))e_x(\psi_x(u))=P_{d,x}(Z',Z(u))\,e_x(y)$, and $e_x(y)$ does not depend on $u$; so $|\partial_u^\alpha Q_u(y)|=|\partial_u^\alpha[(1-\chi_r)P_{d,x}(Z',Z(u))]|$.
(i) Kernel. By (K2) ($k=0$, derivatives only in the second variable, $|\gamma|\le3$), as in Lemma 7.1, and since the derivatives of
$\mathcal P(w,v)$ in $v$ are $\mathcal P$ times polynomials of degree $\le3$ in $(w,\bar w,v)$ with $|\mathcal P(w,v)|=e^{-|w-v|_{\mathbf g}^2/2}$:
$$|\partial_u^\gamma d^{-m}P_{d,x}(Z',Z(u))|\le C_A\,\varrho(|w-O_xu|_{\mathbf g})+C_{N'}d^{-N'},\qquad \varrho(t)=(1+t)^{N+3}e^{-c_1t},$$
for every $N'$, uniformly in $x$, $|u|\le A$, $|Z'|<2\iota_0$ (we used $(1+|u|+|w|)\le(1+2A)(1+|w-O_xu|)$ and converted DLM's factor
$e^{-c\sqrt d|Z(u)-Z'|_{g_\omega}}$ to $\mathbf g$).
(ii) Cut-off. Let $D_x(V,V')=d_X(\exp_xV,\exp_xV')^2$ on $\{|V|,|V'|\le2\iota_0\}\subset T_xX\times T_xX$, smooth and with derivatives bounded uniformly
in $x$. Since $D_x(V,V)=0$ and $\partial_VD_x(V,V')|_{V'=V}=0$, $|\partial_VD_x(V,V')|\le C|V-V'|\le C'D_x(V,V')^{1/2}$. Now
$\chi_r(\psi_x(u),y)=\chi\bigl(dD_x(O_xu/\sqrt d,Z')/r^2\bigr)$ and $\partial_u^\beta[dD_x(O_xu/\sqrt d,Z')]=d^{1-|\beta|/2}(\partial_V^\beta D_x)(\cdot)$. On the support
of $\chi'$, $dD_x\le4r^2$, so the first derivatives of $dD_x/r^2$ are $\le C'r/r^2\le C'$, the second $\le C/r^2$, the third $\le Cd^{-1/2}/r^2$. By the
chain rule $|\partial_u^\beta(1-\chi_r)|\le C_\chi$ for $|\beta|\le3$, uniformly in $r\ge1$, $d$, $x$, $u$, $y$. Moreover $1-\chi_r$ and its derivatives
vanish unless $d_X(\psi_x(u),y)\ge r/\sqrt d$, which forces $|w-O_xu|_{\mathbf g}\ge c_2r$.
(iii) Integration. By Leibniz, (i) and (ii), and $dv_X=\kappa_x(Z')dZ'=\kappa_xd^{-m}dw$ (real dimension $2m$, $\kappa_x\le2$):
$$d^{-m}\int_{\mathcal N}|\partial_u^\alpha Q_u|^2dv_X\le C\int_{|w-O_xu|\ge c_2r}\bigl(C_A\varrho(|w-O_xu|)+C_{N'}d^{-N'}\bigr)^2dw\le C_A'e^{-c_1c_2r/2}+C_{N'}'d^{m-2N'} .$$
*Far zone.* For $y\notin\mathcal N$ and $|u|\le A$, $d_X(y,\psi_x(u))\ge\iota_0$ and, for $d\ge d_0(r)$, $1-\chi_r=1$ near $(\psi_x(u),y)$. In the fixed
normal coordinates $V\in T_x\mathbb RX$, $|V|<\iota_0$, the frame $e_x$ is parallel along $\mathbb RX$ (Lemma 4.1(f)), so the coordinate derivatives of
$V\mapsto P_d(y,\exp_xV)e_x(\exp_xV)$ of order $\le3$ are combinations, with coefficients bounded uniformly in $x$ (Christoffel symbols of
$\mathbb RX$ in normal coordinates), of the covariant derivatives of $P_d(y,\cdot)$ in the second variable of order $\le3$. By (K1),
$|\partial_u^\alpha Q_u(y)|\le d^{-|\alpha|/2}C\,d^{m+|\alpha|/2}e^{-c\sqrt d\iota_0}$, and
$d^{-m}\int_{X\setminus\mathcal N}|\partial_u^\alpha Q_u|^2dv_X\le Cd^me^{-2c\sqrt d\iota_0}$.

Choose $N'=m+1$ and $d_2(r,A)\ge\max(d_0(r),(A/\iota_0)^2)$ so large that the $d$-dependent terms are below $e^{-cr}$. $\square$

**Corollary 7.3.** For $|\alpha|\le3$, $|u|\le A$, $r\ge1$, $d\ge d_2(r,A)$: $\operatorname{Var}\partial^\alpha F^{(x)}(u)\le2\operatorname{Var}\partial^\alpha
f^{(x)}(u)+2\operatorname{Var}\partial^\alpha G^{(x)}(u)\le32+2C_A$ (Corollary 7.1′(b) and Lemma 7.2; $d\ge d_A'$ is included in $d_2$).

**Lemma 7.4 (covariance decay of the remainder).** There are $C_K,c_K>0$ and $d_3$ such that for $d\ge d_3$, $r\ge1$, $x,y\in\mathbb RX$ and unit
$a\in\mathbb RL^d_x$, $b\in\mathbb RL^d_y$:
$$d^{-m}\bigl|\mathbb E\,h^d(G_r(x),a)\,h^d(G_r(y),b)\bigr|\le C_Ke^{-c_K\sqrt d\,d_X(x,y)} .$$
*Proof.* The left side is $d^{-m}|\langle\Phi_{x,a},\Phi_{y,b}\rangle|\le d^{-m}\int_X|P_d(z,x)||P_d(z,y)|dv_X(z)$. By (K1) with $k=0$,
$|P_d(z,x)|\le C_0d^me^{-c\sqrt d\,d_X(z,x)}$; with $d_X(z,x)+d_X(z,y)\ge\frac12d_X(x,y)+\frac12d_X(z,x)$ and Lemma 4.2,
$\int_Xe^{-\frac c2\sqrt d\,d_X(z,x)}dv_X(z)\le Cd^{-m}$. $\square$

*Remarks 7.5.* (a) This is where the two Bergman-kernel inputs enter, and the only place: (K2) gives the local limit and the near-zone
bounds with an Agmon factor, uniformly in the base point; (K1) gives the far zone and the covariance decay. The real structure enters only
through Lemma 4.1(g) (reality of the kernel in real frames, and $\mathcal P=e^{-|u-v|^2/2}$ on $T_x\mathbb RX$).
(b) The $C^3$ control asked for in the plan is Lemma 7.2 with $|\alpha|\le3$: Morrey's inequality (9.3) is applied to derivatives of order
$\le2$ of $G$ and $f$, and needs the variances of derivatives of order $\le3$.

## 8′. Atlas, transition maps, cells, colouring [proved; new (elementary)] (§§8′–10′ saved by 07:07 PT)

The sphere's face charts of `kostlan-lower-tail` §8 are replaced by a finite atlas of $\mathbb RX$; the centred charts are the
normal-coordinate charts $\psi_x$ of §7′.

**Atlas.** Fix smooth embeddings $\kappa_i:(-3,3)^m\to\mathbb RX$, $i=1,\dots,I$, with $\mathbb RX=\bigcup_i\kappa_i((-1,1)^m)$, and for each $i$ a
smooth real unit section $\epsilon_i$ of $\mathbb RL$ over $\kappa_i((-3,3)^m)$ (it exists: the domain is contractible). Put $E_i=\epsilon_i^{\otimes d}$, a
real unit frame of $\mathbb RL^d$ there, parallel along $\mathbb RX$ (Lemma 4.1(f)). Let
$$D_i=\kappa_i([-1,1]^m)\setminus\bigcup_{i'<i}\kappa_{i'}((-1,1)^m),\qquad K_i=\kappa_i^{-1}(D_i)\subset[-1,1]^m .$$
Each $K_i$ is compact with null boundary, $\bigcup_iD_i=\mathbb RX$, and $\kappa_i(\operatorname{int}K_i)\cap\kappa_{i'}(\operatorname{int}K_{i'})=\varnothing$ for
$i\ne i'$ (for $i'<i$: $\kappa_{i'}(\operatorname{int}K_{i'})\subset\kappa_{i'}((-1,1)^m)$, which $D_i$ avoids). Let
$G_i(v)=D\kappa_i(v)^{\mathsf T}\mathbf g\,D\kappa_i(v)$ (the Gram matrix) and fix $0<\lambda_-\le1\le\lambda_+$ such that the eigenvalues of
$G_i(v)^{1/2}$ lie in $[\lambda_-,\lambda_+]$ for $v\in[-2,2]^m$ and all $i$; then $d_X(\kappa_i(v),\kappa_i(v'))\le d_{\mathbb RX}(\kappa_i(v),\kappa_i(v'))\le\lambda_+|v-v'|$ for
$v,v'\in[-2,2]^m$. Put $\rho_1=\min(1,\iota_0/(2\lambda_+))$.

**Atlas-chart fields.** For $\sigma\in\{s_d,F_r,G_r\}$ and $u\in\sqrt d(-3,3)^m$ put
$$\sigma^{[i]}(u)=d^{-m/2}\,h^d\bigl(\sigma(\kappa_i(u/\sqrt d)),E_i(\kappa_i(u/\sqrt d))\bigr),\qquad f^{[i]}:=s_d^{[i]},\ F^{[i]}:=F_r^{[i]},\ G^{[i]}:=G_r^{[i]} .$$
So $|\sigma^{[i]}(u)|=d^{-m/2}|\sigma(\kappa_i(u/\sqrt d))|_{h^d}$, and $Z(\sigma^{[i]})=\sqrt d\,\kappa_i^{-1}(Z(\sigma))$.

**Lemma 8.1′ (transition to centred charts).** Let $v_0\in[-1,1]^m$, $u_0=\sqrt dv_0$, $x=\kappa_i(v_0)$, and
$O_x:=D\kappa_i(v_0)G_i(v_0)^{-1/2}$, a linear isometry $\mathbb R^m\to(T_x\mathbb RX,\mathbf g)$. For $w\in B(0,\rho_1)$ let
$\Theta_{v_0}(w)=O_x^{-1}\exp_x^{-1}(\kappa_i(v_0+w))$, and for $u\in B(u_0,\rho_1\sqrt d)$ let $T(u)=\sqrt d\,\Theta_{v_0}((u-u_0)/\sqrt d)$. Then:
(a) $T(u)=\psi_x^{-1}(\kappa_i(u/\sqrt d))$, and there is $\epsilon\in\{\pm1\}$ with $\sigma^{[i]}=\epsilon\,\sigma^{(x)}\circ T$ on $B(u_0,\rho_1\sqrt d)$ for
$\sigma\in\{s_d,F_r,G_r\}$ (with $\sigma^{(x)}$ built with $O_x$).
(b) $T(u_0)=0$ and $DT(u_0)=L_{v_0}:=G_i(v_0)^{1/2}$; its singular values lie in $[\lambda_-,\lambda_+]$ and $|\det L_{v_0}|=\det G_i(v_0)^{1/2}$.
(c) $|D^jT(u)|\le C_jd^{-(j-1)/2}$ for $u\in B(u_0,\rho_1\sqrt d)$, $j\ge1$, with $C_j$ depending only on the atlas.
(d) $T$ is a diffeomorphism of $B(u_0,\rho_1\sqrt d)$ onto an open set containing $B(0,\lambda_-\rho_2\sqrt d/2)$, for some $\rho_2\in(0,\rho_1]$
depending only on the atlas.
(e) If along a sequence $d\to\infty$ we have $v_0\to v_*$ (and $i$ fixed), then $T(u_0+\cdot)\to L_{v_*}$ and $T^{-1}(\cdot)-u_0\to L_{v_*}^{-1}$
uniformly on compact sets.

*Proof.* (a) $d_{\mathbb RX}(\kappa_i(v_0+w),x)\le\lambda_+\rho_1\le\iota_0/2$ (here $v_0+w\in[-2,2]^m$), so $\exp_x^{-1}$ is defined (Lemma 4.1(e)) and
$\psi_x(T(u))=\exp_x(O_xT(u)/\sqrt d)=\kappa_i(u/\sqrt d)$. The set $\kappa_i(B(v_0,\rho_1))\subset B_{\mathbb RX}(x,\iota_0)$ is connected, and $E_i$, $e_x$ are
real unit frames of $\mathbb RL^d$ on it; so $E_i=\epsilon e_x$ with a constant sign. (b) $D\Theta_{v_0}(0)=O_x^{-1}D\kappa_i(v_0)=G_i(v_0)^{1/2}$, because
$O_x^{-1}=G_i(v_0)^{1/2}D\kappa_i(v_0)^{-1}$ on $T_x\mathbb RX$. (c) $(v_0,w)\mapsto\Theta_{v_0}(w)$ is smooth on a neighbourhood of
$[-1,1]^m\times\bar B(0,\rho_1)$ ($O_x$ is smooth in $v_0$, and $(x,y)\mapsto\exp_x^{-1}y$ is smooth on $\{d_X(x,y)<\iota(X)\}$); and
$D^jT(u)=d^{-(j-1)/2}D^j\Theta_{v_0}((u-u_0)/\sqrt d)$. (d) $\Theta_{v_0}$ is injective (composition of injective maps), and by (c) with $j=2$ there is
$\rho_2$ with $\|D\Theta_{v_0}(w)-L_{v_0}\|\le\lambda_-/2$ for $|w|\le\rho_2$, uniformly in $v_0$; the quantitative inverse function theorem gives
$\Theta_{v_0}(B(0,\rho_2))\supset B(0,\lambda_-\rho_2/2)$. Scale by $\sqrt d$. (e) $|T(u_0+h)-L_{v_0}h|\le C_2|h|^2/(2\sqrt d)$ and $L_{v_0}\to L_{v_*}$; the
inverses converge because $\|D(T^{-1})\|\le2/\lambda_-$ on $B(0,\lambda_-\rho_2\sqrt d/2)$. $\square$

**Corollary 8.2′ (atlas-chart bounds).** There are $C,c>0$ such that for $r\ge1$, $d\ge d_2(r,1)$, every $i$, every $u\in\sqrt d[-1,1]^m$ and
$|\beta|\le3$: $\operatorname{Var}\partial^\beta G^{[i]}(u)\le Ce^{-cr}$ and $\operatorname{Var}\partial^\beta F^{[i]}(u)+\operatorname{Var}\partial^\beta f^{[i]}(u)\le C$. The Gaussian
vector $(f^{[i]}(u),\nabla f^{[i]}(u))$ has a density bounded by $D_*:=\pi^{-(m+1)/2}\lambda_-^{-m}$.

*Proof.* Lemma 8.1′ with $u_0=u$. By Faà di Bruno, $\partial^\beta(\sigma^{(x)}\circ T)(u)=\sum_{1\le|\beta'|\le|\beta|}\partial^{\beta'}\sigma^{(x)}(0)\,P_{\beta\beta'}$ with
universal polynomials $P_{\beta\beta'}$ in the entries of $D^jT(u)$, $j\le3$, bounded by Lemma 8.1′(c). Apply Lemma 7.2 and Corollaries 7.1′(b), 7.3
at $u=0$ (with $A=1$). Finally $(f^{[i]}(u),\nabla f^{[i]}(u))=\epsilon(f^{(x)}(0),L_{v_0}^{\mathsf T}\nabla f^{(x)}(0))$; by Corollary 7.1′(a) its covariance
is $\ge\frac12\operatorname{diag}(1,L_{v_0}^{\mathsf T}L_{v_0})$, whose determinant is $\ge2^{-(m+1)}\lambda_-^{2m}$. $\square$

**Cells.** Fix $s\ge16$ and let $d\ge s^2$. For $i\le I$ and $k\in\mathbb Z^m$ let $Q_{i,k}=s(k+[0,1]^m)$ (closed cube of side $s$), and
$$J=\{(i,k):Q_{i,k}\subset\sqrt d\,\operatorname{int}K_i\},\qquad C_{i,k}=\kappa_i(Q_{i,k}/\sqrt d)\subset\mathbb RX .$$
$Q^-_{i,k}$, $Q^{--}_{i,k}$ are the open concentric cubes of sides $s-2$, $s-4$. Write $\operatorname{vol}_d=d^{m/2}\operatorname{vol}$. Let
$$\varepsilon_{\rm cov}(\tau)=\sum_i\operatorname{vol}\kappa_i\bigl(\{v\in K_i:\operatorname{dist}(v,\mathbb R^m\setminus\operatorname{int}K_i)\le\sqrt m\,\tau\}\bigr).$$
These sets decrease, as $\tau\downarrow0$, to the null sets $\kappa_i(\partial K_i)$; so $\varepsilon_{\rm cov}(\tau)\to0$. Finally let
$A_0=\max\bigl(\theta(\iota_0)\omega_m,\operatorname{vol}(\mathbb RX)\iota_0^{-m}\bigr)$; by Lemmas 4.1(e) and 4.2,
$\operatorname{vol}(B_X(y,t)\cap\mathbb RX)\le A_0t^m$ for $y\in\mathbb RX$ and all $t>0$.

**Lemma 8.3′ (cells).** Let $A_1=A_0\lambda_-^{-m}$.
(a) The $C_j$, $j\in J$, are compact, have pairwise disjoint interiors and null boundaries, and
$\operatorname{vol}(\mathbb RX\setminus\bigcup_jC_j)\le\varepsilon_{\rm cov}(s/\sqrt d)$.
(b) $\lambda_-^ms^m\le\operatorname{vol}_d(C_j)\le\lambda_+^ms^m$ and $\operatorname{diam}C_j\le\lambda_+\sqrt m\,s/\sqrt d$ (for $d_X$ and $d_{\mathbb RX}$).
(c) For $t\ge0$ and $j\in J$: $\#\{k\in J:d_X(C_j,C_k)\le t/\sqrt d\}\le A_1(t/s+2\lambda_+\sqrt m)^m$.
(d) If $d\ge d_0(r)$, then $J$ is the disjoint union of $P\le1+A_1(4r/s+2\lambda_+\sqrt m)^m$ classes $J_1,\dots,J_P$ with $d_X(C_j,C_k)>4r/\sqrt d$ for
distinct $j,k$ in the same class.
(e) For every $j\in J$: $\sum_{k\in J}e^{-c_K\sqrt d\,d_X(C_j,C_k)}\le S_*:=A_1\sum_{t\ge0}(t+1+2\lambda_+\sqrt m)^me^{-c_Kt}<\infty$.

*Proof.* (a) $\operatorname{int}C_{i,k}=\kappa_i(\operatorname{int}Q_{i,k}/\sqrt d)\subset\kappa_i(\operatorname{int}K_i)$; use the disjointness above and injectivity of $\kappa_i$. A point of $D_i$
not covered by the $C_{i,k}$ is $\kappa_i(v)$ with $v$ in a grid cube $s(k+[0,1]^m)/\sqrt d$ not contained in $\operatorname{int}K_i$, so
$\operatorname{dist}(v,\mathbb R^m\setminus\operatorname{int}K_i)\le\sqrt m\,s/\sqrt d$. (b) $\operatorname{vol}_d(C_j)=\int_{Q_j}\det G_i(u/\sqrt d)^{1/2}du$, and $\kappa_i$ is
$\lambda_+$-Lipschitz. (c) Fix $x_j\in C_j$. Every $C_k$ with $d_X(C_j,C_k)\le t/\sqrt d$ lies in $B_X(x_j,(t+2\lambda_+\sqrt ms)/\sqrt d)\cap\mathbb RX$; the
$C_k$ have disjoint interiors and null boundaries; compare volumes with (b). (d) The graph on $J$ with edges $\{j,k\}$, $d_X(C_j,C_k)\le4r/\sqrt d$,
has maximal degree $<A_1(4r/s+2\lambda_+\sqrt m)^m$ by (c); colour greedily. (e) Group $k$ by $t=\lfloor\sqrt d\,d_X(C_j,C_k)\rfloor$ and use (c) with
$t+1$ and $s\ge1$. $\square$

**Lemma 8.4′ (counts are chart-invariant).** Let $V\subset\mathbb R^m$ be open, $Y:V\to\mathbb RX$ a homeomorphism onto an open set over which
$\mathbb RL^d$ has a continuous unit frame $E$, $\sigma$ a continuous section of $\mathbb RL^d$, $\sigma_Y=h^d(\sigma\circ Y,E\circ Y)$, and $U$ open
with $\bar U\subset V$ compact. Then $N(\sigma_Y;U)=N(\sigma;Y(U))$, where $N(\cdot;U)$ counts the components of the zero set contained in $U$.
*Proof.* `kostlan-lower-tail` Lemma 8.4 verbatim: $Y$ maps $Z(\sigma_Y)\cap\bar U$ homeomorphically onto $Z(\sigma)\cap Y(\bar U)$, and 9.2(a) (purely
topological, valid on $\mathbb RX$) identifies the components contained in $U$, resp. $Y(U)$. $\square$

## 9. Tools transplanted unchanged

We use, verbatim and with the same numbering, the Euclidean tools of `kostlan-lower-tail` §9 (audited there): 9.1 (stability lemma in
$\mathbb R^m$), 9.2 (counting facts: locality, superadditivity, lower semicontinuity, measurability; (a) and (b) hold on $\mathbb RX$ with the
same proofs), 9.3 (Morrey on unit cubes, $p=2m$), 9.4 (Hoeffding over colour classes with unequal means), 9.5 (few bad cells via
Borell–TIS, for a centred Gaussian field with continuous paths on a metric space; stationarity is not used), 9.6 (convex sets). The notation
$\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,|\nabla u(x)|\le\mu\}$, $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$ is as there.

9.5 is applied to the scalar field $H(x,a)=d^{-m/2}h^d(G_r(x),a)$ on the compact metric space $\mathcal S_d=\{(x,a):x\in\mathbb RX,\ a\in\mathbb RL^d_x,\
|a|=1\}$ (a double cover of $\mathbb RX$), with $E_j=\mathcal S_d|_{C_j}$. Then $\sup_{E_j}|H|=d^{-m/2}\sup_{C_j}|G_r|=\sup_{Q_j}|G^{[i]}|$, $H$ has continuous
paths (Lemma 6.1(d)), and $|K_H((x,a),(y,b))|\le C_Ke^{-c_K\sqrt d\,d_X(x,y)}$ (Lemma 7.4). No global frame of $\mathbb RL^d$ is needed.

## 10′. Uniform one-cell estimates [proved; transplanted]

Throughout, $s\ge16$, $r\ge1$, $d\ge\max(s^2,d_2(r,1))$, $p=2m$, and the cells are those of §8′.

**Lemma 10.1′ (suprema).** For $j=(i,k)\in J$, $g\in\{G^{[i]},F^{[i]},f^{[i]}\}$ and $|\alpha|\le2$: $\mathbb E\sup_{Q_j}|\partial^\alpha g|^p\le C's^mV_g^{p/2}$ with
$V_{G^{[i]}}=e^{-cr}$, $V_{F^{[i]}}=V_{f^{[i]}}=1$. Consequently:
(a) $m_r(s):=\max_j(\mathbb E\sup_{E_j}H^2)^{1/2}\le C's^{1/2}e^{-cr/2}$;
(b) $\mathbb P\{\sup_{Q_j}|G^{[i]}|\ge\mu\}+\mathbb P\{\sup_{Q_j}|\nabla G^{[i]}|\ge\mu\}\le C'\mu^{-p}s^me^{-cpr/2}$;
(c) $\mathbb P\{\sup_{Q_j}|\nabla f^{[i]}|>A\}+\mathbb P\{\sup_{Q_j}\|\nabla^2f^{[i]}\|>A\}\le C's^mA^{-p}$.
All bounds are uniform in $d$ and $j$ (in the stated range). The same holds for every closed cube of side $\le s$ contained in $\sqrt d[-1,1]^m$.
*Proof.* `kostlan-lower-tail` Lemma 10.1 verbatim, with Corollary 8.2′ in place of Corollary 8.2 ($Q_j\subset\sqrt d[-1,1]^m$). $\square$

**Lemma 10.2′ (uniform Bulinskaya).** For $j\in J$, $\mu\in(0,1]$, $A\ge1$:
$\mathbb P\{\mathrm{Crit}_\mu(f^{[i]};Q_j)\ne\varnothing\}\le2^{m+1}D_*(s+1)^m(1+A\sqrt m)^{m+1}\mu+C's^mA^{-p}$. Hence for every $\varepsilon'>0$ there is
$\mu_*(\varepsilon',s)>0$ with $\mathbb P\{\mathrm{Crit}_\mu(f^{[i]};Q_j)\ne\varnothing\}\le\varepsilon'$ for all $\mu\le\mu_*$, all $d\ge\max(s^2,d_2(1,1))$ and all $j$.
*Proof.* `kostlan-lower-tail` Lemma 10.2 verbatim, with Corollary 8.2′ (density bound $D_*$) and Lemma 10.1′(c). $\square$

**Lemma 10.3′ (regular zeros).** (a) For $d\ge d_1$ (Corollary 7.1′), almost surely $s_d$ is transversal to the zero section on $\mathbb RX$, i.e.
$Z(s_d)\cap\mathbb RX$ is a closed smooth hypersurface of $\mathbb RX$ (possibly empty) on which $\nabla s_d\ne0$. (b) Almost surely $F_{BF}$ has no
point where $F_{BF}$ and $\nabla F_{BF}$ vanish. (c) For $d\ge d_1$, $N_d$ is a random variable.
*Proof.* (a) The map $\Phi:\mathbb R^{n_d}\times\mathbb RX\to\mathbb RL^d$, $(\xi,x)\mapsto\sum_j\xi_jS_j(x)$, is a submersion onto the total space: at
$(\xi,x)$ the $\xi$-derivatives span the fibre $\mathbb RL^d_x$ because $P_d(x,x)=\sum_j|S_j(x)|^2>0$, and $\pi\circ\Phi(\xi,\cdot)=\mathrm{id}_{\mathbb RX}$
($\pi$ the bundle projection), so the $x$-derivatives cover the horizontal directions. By the parametric transversality theorem (Guillemin–Pollack, *Differential Topology*, Ch. 2 §3,
"The Transversality Theorem"), $\Phi(\xi,\cdot)$ is transversal to the zero section for Lebesgue-a.e. $\xi$, hence almost surely. (b)
`kostlan-lower-tail` Lemma 10.2 (last sentence), or NS16, Lemma 6. (c) Let $\mathcal O=\{\xi:\Phi(\xi,\cdot)\text{ is transversal to the zero section}\}$,
open (transversality is $C^1$-open and $\xi\mapsto\Phi(\xi,\cdot)$ is continuous into $C^1$) and of full measure by (a). For $\xi\in\mathcal O$ and $\xi'$
close to $\xi$, $\sigma_t=\Phi((1-t)\xi+t\xi',\cdot)$ is transversal for all $t$ in an open interval $I\supset[0,1]$, so
$\mathcal W=\{(x,t):\sigma_t(x)=0\}\subset\mathbb RX\times I$ is a smooth manifold and the projection $\mathcal W\to I$ is a proper submersion (at a point of
$\mathcal W$, $d_x\sigma_t\ne0$, so $T\mathcal W$ contains a vector with nonzero $t$-component). By Ehresmann's fibration theorem it is a trivial
bundle over the interval, so $Z(\sigma_0)\cong Z(\sigma_1)$. Hence $N_d=N(\Phi(\xi,\cdot))$ is locally constant on $\mathcal O$, hence Borel. $\square$

## 11′. The local limit and the means of the cell counts [proved; new] (§§11′–12″ saved by 07:16 PT)

$F_{BF}$ denotes the Bargmann–Fock field on $\mathbb R^m$ (centred, covariance $e^{-|u-v|^2/2}$, a.s. smooth). Counts of the fields below are random
variables (9.2(d), Lemma 10.3′), and for bounded open $U$ the law of $\min(N(g;U),M)$ depends only on the law of the continuous field $g|_{\bar U}$,
provided $g$ is a.s. $C^2$ without singular zeros on $\bar U$ (in 9.2(d), $\{N(g;U)\ge k\}$ coincides a.s. with the event that $g|_{\bar U}$ lies in an open
subset of $C(\bar U)$).

**Lemma 11.1′ (convergence in law, uniformly in the base point).** Let $x_l\in\mathbb RX$, $d_l\to\infty$, $O_l:\mathbb R^m\to T_{x_l}\mathbb RX$ linear
isometries, and $f_l=f^{(x_l)}_{d_l}$ (built with $O_l$). For every $A\ge1$, $f_l\to F_{BF}$ in law in $C(\bar B(0,A))$ with the supremum norm.
*Proof.* The finite-dimensional distributions are centred Gaussian with covariances converging to $e^{-|u-v|^2/2}$ (Lemma 7.1). Tightness: cover
$\bar B(0,A)$ by the unit cubes of the grid $\mathbb Z^m$ meeting it (they lie in $\{|u|\le A+\sqrt m\}$) and apply 9.3 to $\partial_lf_l$, $l\le m$, with
Corollary 7.1′(b) (variances of derivatives of order $\le2$ bounded by $16$): $\mathbb E\sup_{\bar B(0,A)}|\nabla f_l|^p\le C_A$ for large $l$; also $\mathbb Ef_l(0)^2\le2$.
By Markov's inequality and Arzelà–Ascoli ($\{g:|g(0)|\le R,\ \operatorname{Lip}(g|_{\bar B(0,A)})\le R\}$ is compact in $C(\bar B(0,A))$), the laws are tight.
By Prokhorov, every subsequence has a further subsequence converging in law; the limit has the finite-dimensional distributions of $F_{BF}$,
which determine a law on $C(\bar B(0,A))$. $\square$

**Lemma 11.2′ (Bargmann–Fock counts on linear images of cubes).** Let $\mathcal L$ be the compact set of $L\in\mathbb R^{m\times m}$ with all singular
values in $[\lambda_-,\lambda_+]$. For every $\eta>0$ there is $t_0(\eta)$ with $\mathbb EN(F_{BF};L(\Lambda^\circ(0,t)))\ge(\nu-\eta/2)|\det L|\,t^m$ for all
$L\in\mathcal L$ and $t\ge t_0$.
*Proof.* `kostlan-lower-tail` Lemma 11.2 with two constants changed: $\operatorname{per}L(\Lambda^\circ(0,t))\le2m\lambda_+^{m-1}t^{m-1}$ and
$|\det L|\ge\lambda_-^m$, so $t_0=8m\sqrt m\,a\nu\lambda_+^{m-1}\lambda_-^{-m}/\eta$ works, with $a$ from NS16, Theorem 1. $\square$

**Proposition 11.3′ (uniform means of the cell counts).** Let $0<\eta\le\nu/8$. There is $s_0(\eta)\ge16$ such that for every $s\ge s_0$ there is
$M_0(s)$, and for every $M\ge M_0(s)$ there is $d_4(s,M)$, with
$$\mathbb E\min\bigl(N(f^{[i]};Q_j^{--}),M\bigr)\ge(\nu-2\eta)\operatorname{vol}_d(C_j)\qquad\text{for all }d\ge d_4\text{ and all }j=(i,k)\in J .$$
*Proof.* Choose $s_0\ge\max(16,t_0+5)$ ($t_0$ from Lemma 11.2′) such that $(\nu-\eta/2)(1-5/s)^m>\nu-7\eta/4$ for $s\ge s_0$. Given $s$, choose $M_0(s)$
with $\mathbb E(N(F_{BF};B(0,A_s))-M)_+\le\frac\eta4\lambda_-^ms^m$ for $M\ge M_0(s)$, where $A_s=\lambda_+\sqrt m\,s$ (possible because
$\mathbb EN(F_{BF};B(0,A_s))<\infty$, NS16 Theorem 1). Suppose the claim fails for some $s\ge s_0$, $M\ge M_0(s)$: there are $d_l\to\infty$ and
$j_l=(i_l,k_l)\in J(d_l)$ with $\mathbb E\min(N(f^{[i_l]};Q_{j_l}^{--}),M)<(\nu-2\eta)\operatorname{vol}_{d_l}(C_{j_l})$. Let $u_l$ be the centre of $Q_{j_l}$,
$v_l=u_l/\sqrt{d_l}\in[-1,1]^m$, $x_l=\kappa_{i_l}(v_l)$, $O_l=O_{x_l}$, $T_l$ the map of Lemma 8.1′ with $u_0=u_l$, and $f_l=f^{(x_l)}_{d_l}$. Passing to a
subsequence, $i_l=i$ and $v_l\to v_*$; put $L_*=L_{v_*}\in\mathcal L$.
(1) $\operatorname{vol}_{d_l}(C_{j_l})=\int_{Q_{j_l}}\det G_i(u/\sqrt{d_l})^{1/2}du\to|\det L_*|\,s^m$.
(2) For large $l$, $\bar Q_{j_l}\subset B(u_l,\rho_2\sqrt{d_l})$. By Lemma 8.4′ (with $Y=\kappa_i(\cdot/\sqrt{d_l})$ and with $Y=\psi_{x_l}$) and Lemma 8.1′(a),
$N(f^{[i]};Q_{j_l}^{--})=N(s_{d_l};\kappa_i(Q^{--}_{j_l}/\sqrt{d_l}))=N(f_l;T_l(Q_{j_l}^{--}))$.
(3) Let $U_*=L_*(\Lambda^\circ(0,s-5))$. By Lemma 8.1′(e), $T_l^{-1}(p)-u_l\to L_*^{-1}p$ uniformly on $\bar U_*$, and $L_*^{-1}\bar U_*=\Lambda(0,s-5)\subset
\Lambda^\circ(0,s-4)$ with margin $\frac12$; so $\bar U_*\subset T_l(Q_{j_l}^{--})$ and $N(f_l;T_l(Q_{j_l}^{--}))\ge N(f_l;U_*)$ for large $l$.
(4) $U_*\subset B(0,A_s)$. By Lemma 11.1′ and Skorokhod's representation theorem ($C(\bar B(0,A_s))$ is separable) there are fields $\hat f_l\overset d=f_l$,
$\hat F\overset d=F_{BF}$ on one probability space with $\hat f_l\to\hat F$ uniformly on $\bar U_*$ almost surely. $\hat F$ has a.s. no singular zero
(Lemma 10.3′(b)), so $\liminf_lN(\hat f_l;U_*)\ge N(\hat F;U_*)$ a.s. by 9.2(c), and by Fatou
$\liminf_l\mathbb E\min(N(f_l;U_*),M)\ge\mathbb E\min(N(F_{BF};U_*),M)$.
(5) By Lemma 11.2′ ($t=s-5\ge t_0$) and $|\det L_*|\ge\lambda_-^m$:
$$\mathbb E\min(N(F_{BF};U_*),M)\ge\mathbb EN(F_{BF};U_*)-\mathbb E(N(F_{BF};B(0,A_s))-M)_+\ge|\det L_*|s^m\Bigl[(\nu-\tfrac\eta2)(1-\tfrac5s)^m-\tfrac\eta4\Bigr]>(\nu-2\eta)|\det L_*|s^m .$$
By (1)–(5), $\liminf_l\mathbb E\min(N(f^{[i]};Q_{j_l}^{--}),M)>(\nu-2\eta)\lim_l\operatorname{vol}_{d_l}(C_{j_l})$, a contradiction. $\square$

**Proposition 11.4′ (means of the truncated counts).** Let $\eta,s,M,d_4$ be as in Proposition 11.3′, $M\ge1$, $v_{\min}=\lambda_-^ms^m$. There are
$\mu\in(0,1]$ (depending on $\eta,s,M$) and then $r_0\ge1$ (depending also on $\mu$) such that for all $r\ge r_0$, all
$d\ge d_5(s,M,r):=\max(d_4,s^2,d_2(r,1))$ and all $j=(i,k)\in J$, the variable
$$X_j=\min\Bigl(M,\ \mathbf 1\bigl[\mathrm{Crit}_\mu(F^{[i]};Q_j)=\varnothing\bigr]\cdot N(F^{[i]};Q_j^-)\Bigr)$$
satisfies $\mathbb EX_j\ge(\nu-3\eta)\operatorname{vol}_d(C_j)$. Each $X_j$ is a $[0,M]$-valued random variable and a function of $F_r|_{C_j}$.
*Proof.* `kostlan-lower-tail` Proposition 11.4 verbatim, with $f^{[i]},F^{[i]},G^{[i]}$ for $f^{(i)},F_r^{(i)},G_r^{(i)}$: choose $\mu$ by Lemma 10.2′ with
$\mathbb P\{\mathrm{Crit}_{2\mu}(f^{[i]};Q_j)\ne\varnothing\}\le\eta v_{\min}/(2M)$, then $r_0$ by Lemma 10.1′(b) with
$\mathbb P\{\sup_{Q_j}|G^{[i]}|\ge\mu\}+\mathbb P\{\sup_{Q_j}|\nabla G^{[i]}|\ge\mu\}\le\eta v_{\min}/(2M)$. On the intersection $B_j$ of the three good events,
$\mathrm{Crit}_\mu(F^{[i]};Q_j)=\varnothing$ (as $F^{[i]}=f^{[i]}-G^{[i]}$), and 9.1 ($u=f^{[i]}$, $g=-G^{[i]}$, thresholds $2\mu,2\mu$, $\ell=1$) maps the
components of $Z(f^{[i]})$ in $Q_j^{--}$ injectively to components of $Z(F^{[i]})$ in $Q_j^-$. So $X_j\ge\min(N(f^{[i]};Q_j^{--}),M)$ on $B_j$, and
$\mathbb EX_j\ge(\nu-2\eta)\operatorname{vol}_d(C_j)-M\,\mathbb P(B_j^c)\ge(\nu-3\eta)\operatorname{vol}_d(C_j)$. $X_j$ depends only on $F^{[i]}|_{Q_j}$, i.e. on $F_r|_{C_j}$
(9.2(a),(d)). $\square$

## 12′. Proof of Theorem A′ [proved; assembly transplanted, bookkeeping new]

This is the longer proof; it follows item (8). The shorter proof, the lower-deviation step of NS09, is §12.5′.

The event shrinks as $\varepsilon$ grows; so assume $0<\varepsilon\le\nu/2$ and put $\eta=\varepsilon/5$. Choose, in this order:

- (P1) $s\ge s_0(\eta)$ (Proposition 11.3′); $v_{\min}=\lambda_-^ms^m$; $t=\eta v_{\min}/2$.
- (P2) an integer $M\ge\max(M_0(s),t,1)$.
- (P3) $d_4=d_4(s,M)$; $\mu\in(0,1]$ (Proposition 11.4′); $\delta=t/M\in(0,1]$.
- (P4) $r\ge r_0$ (Proposition 11.4′) with $m_r(s)\le\mu\sqrt\delta/2$ (Lemma 10.1′(a); uniform in $d$).
- (P5) $P=1+\lfloor A_1(4r/s+2\lambda_+\sqrt m)^m\rfloor$ (Lemma 8.3′(d)); $\sigma_*^2=C_KS_*$ (Lemmas 7.4, 8.3′(e)).
- (P6) $d_*\ge\max(d_5(s,M,r),d_0(r),d_3)$ with $\varepsilon_{\rm cov}(s/\sqrt d)\le\min(\eta/\nu,\frac12)\operatorname{vol}(\mathbb RX)$ for $d\ge d_*$, and
$c=\dfrac{\operatorname{vol}(\mathbb RX)}{2\lambda_+^ms^m}\min\Bigl(\dfrac{2t^2}{PM^2},\dfrac{\mu^2t}{8M\sigma_*^2}\Bigr)$.

Let $d\ge d_*$. Build the cells (§8′), the colour classes $J_1,\dots,J_P$, the variables $X_j$, and let $D=\#\{j\in J:\sup_{C_j}d^{-m/2}|G_r|\ge\mu\}$.

*Deterministic step.* Let $j=(i,k)$ satisfy $\sup_{C_j}d^{-m/2}|G_r|<\mu$ and $\mathrm{Crit}_\mu(F^{[i]};Q_j)=\varnothing$. For each component $\Gamma$ of $Z(F^{[i]})$
contained in $Q_j^-$, 9.1 applies with $u=F^{[i]}$, $g=G^{[i]}$, thresholds $\mu,\mu$, $\ell=1$ ($W_\Gamma\subset\operatorname{int}Q_j$), and yields distinct
components of $Z(F^{[i]}+G^{[i]})=Z(f^{[i]})$ contained in $\operatorname{int}Q_j$ (Lemma 6.1(d)). So $N(s_d;\operatorname{int}C_j)=N(f^{[i]};\operatorname{int}Q_j)\ge X_j$
(Lemma 8.4′). If $\mathrm{Crit}_\mu(F^{[i]};Q_j)\ne\varnothing$ then $X_j=0$; always $X_j\le M$. The sets $\operatorname{int}C_j$ are pairwise disjoint open subsets
of $\mathbb RX$ (Lemma 8.3′(a)), so by 9.2(b) on $\mathbb RX$,
$$N_d\ \ge\ \sum_{j\in J}N(s_d;\operatorname{int}C_j)\ \ge\ \sum_{j\in J}X_j-MD.\tag{12.1′}$$

*Probabilistic step.* (i) For each class $J_a$ the restrictions $F_r|_{C_j}$, $j\in J_a$, are independent (Lemma 6.1(e), since
$d_X(C_j,C_k)>4r/\sqrt d$), hence so are the $X_j$. By 9.4 and Proposition 11.4′,
$\mathbb P\{\sum_JX_j\le(\nu-3\eta)\sum_J\operatorname{vol}_d(C_j)-t|J|\}\le\exp(-2t^2|J|/(PM^2))$.
(ii) The field $H$ of §9 on $\mathcal S_d$ has continuous paths, $\max_j\sum_k\sup_{E_j\times E_k}|K_H|\le C_K\max_j\sum_ke^{-c_K\sqrt d\,d_X(C_j,C_k)}\le\sigma_*^2$,
and $m_H=m_r(s)\le\mu\sqrt\delta/2$. By 9.5, $\mathbb P\{D\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_*^2))$.

*Conclusion.* Outside these two events, by (12.1′) and $M\delta=t$: $N_d\ge(\nu-3\eta)\sum_J\operatorname{vol}_d(C_j)-2t|J|$. By Lemma 8.3′(b),
$v_{\min}|J|\le\sum_J\operatorname{vol}_d(C_j)$, so $2t|J|\le\eta\sum_J\operatorname{vol}_d(C_j)$, and by Lemma 8.3′(a) and (P6)
$$N_d\ge(\nu-4\eta)\bigl(\operatorname{vol}(\mathbb RX)-\varepsilon_{\rm cov}(s/\sqrt d)\bigr)d^{m/2}\ge(\nu-4\eta)(1-\eta/\nu)\operatorname{vol}(\mathbb RX)d^{m/2}\ge(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}.$$
Also $|J|\ge\sum_J\operatorname{vol}_d(C_j)/(\lambda_+^ms^m)\ge\operatorname{vol}(\mathbb RX)d^{m/2}/(2\lambda_+^ms^m)$. Hence, for $d\ge d_*$,
$$\mathbb P\bigl\{N_d<(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}\bigr\}\le e^{-2t^2|J|/(PM^2)}+e^{-\mu^2t|J|/(8M\sigma_*^2)}\le2e^{-cd^{m/2}} .$$
For $d<d_*$ the probability is at most $1\le e^{cd_*^{m/2}}e^{-cd^{m/2}}$. Theorem A′ holds with $C=\max(2,e^{cd_*^{m/2}})$. $\blacksquare$

**Remarks 12.2′.** (a) As for the plane and the sphere, the speed comes from the cells interacting only through $G_r$, whose supremum is
controlled on all but a $\delta$-fraction of the cells by one Borell–TIS inequality with a variance proxy bounded uniformly in $d$ (Lemma 7.4,
from the Agmon-type decay (K1)). The truncation radius $r$ depends on $\varepsilon$ and the data only.
(b) $c$ is not explicit: $s$ comes from the unquantified convergence in NS16 Theorem 1, $M$ from the tail of $N(F_{BF};B(0,A_s))$, $\mu$ from Lemma
10.2′, and $d_*$ from the unquantified $o(1)$ in (K2) and from $\varepsilon_{\rm cov}$. All constants depend only on $(X,c_X,L,c_L,h)$ and $\varepsilon$.
(c) The proof never uses a global frame of $\mathbb RL^d$, orientability of $\mathbb RX$ or of $\mathbb RL$, connectedness of $\mathbb RX$, or the parity of $d$.
(d) *Components in cells; the double cover.* The proof bounds from below $N^{\rm cell}_d:=\sum_JN(s_d;\operatorname{int}C_j)$, the number of components
contained in the cells. For $d\ge\max(d_*,(\lambda_+\sqrt m\,s/\iota_0)^2)$ each cell has diameter $<\iota_0$, so it lies in a ball $B_{\mathbb RX}(x,\iota_0)$ over which
$\mathbb RL$ is trivial (Lemma 4.1(e)), and each of these components lifts to two components of $Z(\tilde f_d)$ on the double cover $\tilde X$ of §12″. Hence
also $\mathbb P\{\tilde N_d<(\nu-\varepsilon)\operatorname{vol}(\tilde X)d^{m/2}\}\le Ce^{-cd^{m/2}}$, with $\operatorname{vol}(\tilde X)=2\operatorname{vol}(\mathbb RX)$. For Kostlan's ensemble,
$\tilde X=\mathbb S^m$ and this is item (8) (§0.2(c)).

### 12.5′ The shorter proof: the lower-deviation step of NS09 [proved; the method is NS09's; added in version 2]

No new probabilistic method is claimed for Theorem A′. The proof above follows item (8) (white-noise cut-off, colouring, Hoeffding and
Borell–TIS), whose scheme is that of Basu–Dembo–Feldheim–Zeitouni. The hostile audit (`audit_hostile_A.md`, §7) showed that the
lower-deviation step of Nazarov–Sodin (NS09), in the truncated form used for item (13), gives Theorem A′ directly, with a sub-mean-value
inequality for holomorphic sections at scale $d^{-1/2}$ as the analytic input. The blind reconstruction (`blind_reconstruction_A.md`, §4,
with its Lemma 4.2 and Corollary 4.3) proved Theorem A′ in the same way. We write the shorter proof out in the notation of §§8′–11′ and have
checked each step.

**Lemma 12.6′ (sub-mean-value inequality at scale $d^{-1/2}$).** There is $C_0=C_0(X,L,h)$ such that for all $d\ge1$, $\sigma\in H^0(X,L^d)$ and
$x\in X$: $|\sigma(x)|^2_{h^d}\le C_0\,d^m\int_{B_X(x,d^{-1/2})}|\sigma|^2_{h^d}\,dv_X$.
*Proof.* Fix finitely many holomorphic charts $z_\alpha:W_\alpha\to\mathbb C^m$ with frames $e_\alpha$ of $L$, $|e_\alpha|_h^2=e^{-\phi_\alpha}$, compact sets
$K_\alpha\subset W_\alpha$ covering $X$, and $r_1\in(0,1]$, $\Lambda\ge1$ such that for $x\in K_\alpha$ the coordinate ball $\{|z_\alpha-z_\alpha(x)|<r_1\}$ lies in $W_\alpha$,
$|\phi_\alpha(x+w)-\phi_\alpha(x)-d\phi_\alpha(x)w|\le\Lambda|w|^2$ on it, and there $\mathbf g\le\Lambda|dz|^2$ and $dv_X\ge\Lambda^{-1}d\lambda$ ($\lambda$ the Lebesgue measure).
Let $x\in K_\alpha$, $w=z_\alpha-z_\alpha(x)$, and $H(w)=\phi_\alpha(x)+2\sum_j\partial_j\phi_\alpha(x)w_j$, a holomorphic polynomial with
$\operatorname{Re}H(w)=\phi_\alpha(x)+d\phi_\alpha(x)w$; so $\rho:=\phi_\alpha-\operatorname{Re}H$ has $\rho(0)=0$ and $|\rho(w)|\le\Lambda|w|^2$. For $\sigma=Fe_\alpha^{\otimes d}$ put
$G=Fe^{-dH/2}$: it is holomorphic, $|\sigma|^2_{h^d}=|G|^2e^{-d\rho}$ and $|G(0)|^2=|\sigma(x)|^2_{h^d}$. Let $t=\Lambda^{-1/2}\min(d^{-1/2},r_1)$. The coordinate
ball $B_t=\{|w|<t\}$ lies in $B_X(x,d^{-1/2})$, and $d\Lambda t^2\le1$. Since $|G|^2$ is plurisubharmonic,
$$|\sigma(x)|^2_{h^d}\le\frac1{\lambda(B_t)}\int_{B_t}|G|^2d\lambda\le\frac{e}{\lambda(B_t)}\int_{B_t}|\sigma|^2_{h^d}\,d\lambda\le\frac{e\Lambda}{\lambda(B_t)}\int_{B_X(x,d^{-1/2})}|\sigma|^2_{h^d}\,dv_X ,$$
and $\lambda(B_t)^{-1}=c_mt^{-2m}=c_m\Lambda^m\max(d,r_1^{-2})^m\le c_m\Lambda^mr_1^{-2m}d^m$. $\square$

**Proof of Theorem A′ (shorter).** As in §12′ assume $0<\varepsilon\le\nu/2$, and put $\eta=\varepsilon/6$ (so $\eta\le\nu/8$). The bounds of Corollary 8.2′
and of Lemmas 10.1′(c) and 10.2′ for $f^{[i]}$ alone use only Corollary 7.1′, not Lemma 7.2; so they hold for $d\ge d':=\max(s^2,d_1,d'_{A=1})$, where
$d'_{A=1}$ is the constant of Corollary 7.1′(b) for $A=1$. Choose $s\ge s_0(\eta)$ and $M\ge M_0(s)$ (Proposition 11.3′), put $v_{\min}=\lambda_-^ms^m$,
and take $\mu=\mu_*(\eta v_{\min}/M,s)$ (Lemma 10.2′). Write $s_d=\sum_k\xi_kS_k$ with $\xi$ standard Gaussian in $\mathbb R^{n_d}$, $n_d=\dim\mathbb RH^0_d$, and
let $d\ge\max(d',d_4(s,M))$ be so large that $\varepsilon_{\rm cov}(s/\sqrt d)\le(\eta/\nu)\operatorname{vol}(\mathbb RX)$. Then
$V_d:=\sum_J\operatorname{vol}_d(C_j)\ge(1-\eta/\nu)\operatorname{vol}(\mathbb RX)d^{m/2}$ (Lemma 8.3′(a)).

1. *Means.* $X_j:=\min\bigl(M,\mathbf 1[\mathrm{Crit}_\mu(f^{[i]};Q_j)=\varnothing]\,N(f^{[i]};Q_j^{--})\bigr)$, $j=(i,k)\in J$, is a $[0,M]$-valued random variable, and by
   Proposition 11.3′ and Lemma 10.2′, $\mathbb EX_j\ge(\nu-2\eta)\operatorname{vol}_d(C_j)-M\cdot\eta v_{\min}/M\ge(\nu-3\eta)\operatorname{vol}_d(C_j)$. This is Proposition 11.4′
   with $G_r=0$: no cut-off, no $r$.
2. *A set of probability bounded below.* $Y:=\sum_JX_j$ has $\mathbb EY\ge(\nu-3\eta)V_d$ and $Y\le M|J|\le MV_d/v_{\min}$. By the reverse Markov
   inequality, $A_0=\{\xi:Y\ge(\nu-4\eta)V_d\}$ has $\gamma(A_0)\ge\eta v_{\min}/M=:p_0$, independent of $d$.
3. *Stability.* Let $\xi\in A_0$, $\zeta\in\mathbb R^{n_d}$ and $\sigma=\sum_k\zeta_kS_k$, so $\|\sigma\|=|\zeta|$. Call $j$ *bad* if $\sup_{Q_j}|\sigma^{[i]}|\ge\mu$. On a
   cell that is not bad and has $X_j(\xi)>0$ (so $\mathrm{Crit}_\mu(f^{[i]};Q_j)=\varnothing$), 9.1 with $u=f^{[i]}$, $g=\sigma^{[i]}$, thresholds $\mu,\mu$ and $\ell=1$
   (only $\sup|g|$ enters; $W_\Gamma\subset Q_j^-$ for $\Gamma\subset Q_j^{--}$) maps the components counted by $X_j(\xi)$ injectively to components of
   $Z(f^{[i]}+\sigma^{[i]})$ contained in $\operatorname{int}Q_j$, i.e. (Lemma 8.4′) to components of $Z(s_d)\cap\mathbb RX$ at $\xi+\zeta$ contained in $\operatorname{int}C_j$,
   as in the deterministic step of §12′. The $\operatorname{int}C_j$ are disjoint, so by 9.2(b), $N_d(\xi+\zeta)\ge Y(\xi)-M\,\#\{\text{bad }j\}$.
4. *Few bad cells.* For $x\in C_j$, Lemma 12.6′ gives $|\sigma(x)|^2_{h^d}\le C_0d^m\int_{C_j^+}|\sigma|^2_{h^d}dv_X$ with $C_j^+=\{y\in X:d_X(y,C_j)<d^{-1/2}\}$, so
   $\sup_{Q_j}|\sigma^{[i]}|^2=d^{-m}\sup_{C_j}|\sigma|^2_{h^d}\le C_0\int_{C_j^+}|\sigma|^2_{h^d}dv_X$. A point $y\in X$ lies in $C_j^+$ for at most
   $C_1(s):=A_1(2/s+2\lambda_+\sqrt m)^m$ indices $j$: if $y\in C_{j_0}^+\cap C_k^+$, then $d_X(C_{j_0},C_k)<2d^{-1/2}$, and Lemma 8.3′(c) applies with $t=2$.
   Hence $\sum_J\sup_{Q_j}|\sigma^{[i]}|^2\le C_0C_1\|\sigma\|^2=C_0C_1|\zeta|^2$, and $\#\{\text{bad }j\}\le C_0C_1|\zeta|^2/\mu^2$.
5. *Isoperimetry.* Let $\rho=\kappa d^{m/4}$ with $\kappa^2=\eta\mu^2\operatorname{vol}(\mathbb RX)/(2MC_0C_1)$. If $\operatorname{dist}(\xi',A_0)<\rho$, pick $\xi\in A_0$ with
   $|\xi'-\xi|<\rho$; by steps 3–4, $M\,\#\{\text{bad }j\}\le\frac\eta2\operatorname{vol}(\mathbb RX)d^{m/2}\le\eta V_d$, so
   $N_d(\xi')\ge(\nu-5\eta)V_d\ge(\nu-5\eta)(1-\eta/\nu)\operatorname{vol}(\mathbb RX)d^{m/2}\ge(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}$. By Gaussian isoperimetry
   (Sudakov–Tsirelson 1974, Borell 1975; in every dimension $n_d$) the open set $\{\operatorname{dist}(\cdot,A_0)<\rho\}$ has measure $\ge\mathrm N(\mathrm N^{-1}(p_0)+\rho)$.
   With $\rho_0=|\mathrm N^{-1}(p_0)|$ and $1-\mathrm N(t)\le e^{-t^2/2}$ for $t\ge0$, for $\rho\ge\rho_0$:
   $$\mathbb P\{N_d<(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}\}\le e^{-(\rho-\rho_0)^2/2}\le e^{\rho_0^2/2}e^{-\kappa^2d^{m/2}/4}.$$
   Enlarge the constant to cover the finitely many smaller $d$. $\blacksquare$

*What this proof uses and avoids.* It uses Lemma 4.1; (K2) through Lemma 7.1 and Corollary 7.1′; the cells of §8′ (Lemmas 8.1′, 8.3′(a)–(c)
and 8.4′; no colouring); 9.1–9.3; Lemmas 10.1′ and 10.2′ for $f^{[i]}$, and 10.3′; Lemmas 11.1′–11.2′ and Proposition 11.3′; Lemma 12.6′; Gaussian
isoperimetry. It avoids §6′, (K1), Lemmas 7.2 and 7.4, Lemma 8.3′(d)–(e), 9.4 and 9.5. Proposition B still needs (K1)–(K2) (Lemmas 13.1 and
13.3), and the mean still needs NS16 Theorem 3. The double-cover form follows as in Remark 12.2′(d), and the same proof gives item (8)
(Kostlan's ensemble is the case $X=\mathbb CP^m$, $L=\mathcal O(1)$, $h=h_{FS}$).

*Why the speed is the number of cells.* In the normalisation $f^{[i]}=d^{-m/2}s_d$ the field has unit variance, and Lemma 12.6′ loses nothing:
the Bergman density $P_d(x,x)\sim d^m$ of (K3) is the inverse volume of a complex ball of radius $d^{-1/2}$. So a perturbation of norm $\rho$
spoils $O(\rho^2)$ cells, and isoperimetry gives the speed $\rho^2\asymp|J|\asymp d^{m/2}$, not the dimension $n_d\asymp d^m$ (Proposition B rules
out any faster speed). For random spherical harmonics of degree $n$ the corresponding local $L^2$-to-$L^\infty$ bound loses a factor $n$,
which is why the speed in NS09 is $n$ and not $n^2$ (audit §7).

## 12″. The mean, and the target statement [proved here as a check; the mean is not new: NS16 Theorem 3]

The mean is not new: it is NS16 Theorem 3 for these ensembles, stated in this generality as a theorem of Nazarov and Sodin in Ancona's
habilitation memoir, Theorem 1.5.3; for $m=1$ it is GW16 Theorem 1.1 (and Letendre 2016, Theorem 1.3). This section checks the hypotheses
of NS16 Theorem 3 in the present setting, on the double cover, and handles the components with connected preimage; the target form then
follows from Theorem A′.

**Corollary A″.** $\lim_{d\to\infty}d^{-m/2}\,\mathbb EN_d=\nu_{BF}\operatorname{vol}(\mathbb RX)$. Consequently, for every $\varepsilon\in(0,1)$ there are $C,c>0$ with
$\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\le Ce^{-cd^{m/2}}$ for all $d\ge d_1$.

*Proof of the lower bound.* By Theorem A′, $\mathbb EN_d\ge(\nu-\varepsilon)\operatorname{vol}(\mathbb RX)d^{m/2}(1-Ce^{-cd^{m/2}})$ for every $\varepsilon>0$.

*Proof of the upper bound.* Let $\tilde X=\{(x,a):x\in\mathbb RX,\ a\in\mathbb RL_x,\ |a|_h=1\}$ with the projection $p(x,a)=x$, a two-sheeted covering
of $\mathbb RX$ (so $\tilde X$ is a compact smooth $m$-manifold, possibly disconnected), with the metric $p^*\mathbf g$ (so $p$ is a local isometry and
$\operatorname{vol}(\tilde X)=2\operatorname{vol}(\mathbb RX)$), and deck involution $\vartheta(x,a)=(x,-a)$. For $d\ge d_1$ put
$$\tilde f_d(x,a)=P_d(x,x)^{-1/2}\,h^d\bigl(s_d(x),a^{\otimes d}\bigr),$$
a centred Gaussian function on $\tilde X$ with smooth paths, normalised ($\mathbb E\tilde f_d^2=1$), with $Z(\tilde f_d)=p^{-1}(Z(s_d)\cap\mathbb RX)$.

*Step 1: $(\tilde f_d)_{d\ge d_1}$, with scaling parameter $L=\sqrt d$, is tame on $\tilde X$ (NS16, definitions of tame ensembles on open sets of
$\mathbb R^m$ and on manifolds, quoted in §2).* Let $\pi:U\to\tilde X$ be a chart, $\pi_0=p\circ\pi$, $Q\subset U$ compact, $y_0\in Q$, $\pi(y_0)=(x_0,a_0)$,
and $O$ a linear isometry onto $T_{x_0}\mathbb RX$. Near $y_0$, $\pi(y)=(\pi_0(y),a(y))$ with $a(y)^{\otimes d}=\pm e_{x_0}(\pi_0(y))$, the sign being constant
(two real unit sections along $\pi_0$, Lemma 4.1(f)). Hence, with $\Theta_{y_0}(w)=O^{-1}\exp_{x_0}^{-1}(\pi_0(y_0+w))$ and
$\hat K^{(x_0)}_d(u,v)=K^{(x_0)}_d(u,v)/(K^{(x_0)}_d(u,u)K^{(x_0)}_d(v,v))^{1/2}$,
$$K_{y_0,L}(u,v):=\mathbb E\,\tilde f_d(\pi(y_0+\tfrac u{\sqrt d}))\,\tilde f_d(\pi(y_0+\tfrac v{\sqrt d}))=\hat K^{(x_0)}_d\bigl(\sqrt d\,\Theta_{y_0}(\tfrac u{\sqrt d}),\sqrt d\,\Theta_{y_0}(\tfrac v{\sqrt d})\bigr).$$
$(y_0,w)\mapsto\Theta_{y_0}(w)$ is smooth near $Q\times\{0\}$, $\Theta_{y_0}(0)=0$, and $B_{y_0}:=D\Theta_{y_0}(0)=O^{-1}D\pi_0(y_0)$ is invertible; so
$\sqrt d\,\Theta_{y_0}(\cdot/\sqrt d)\to B_{y_0}$ in $C^3$ on compact sets, uniformly in $y_0\in Q$. By Lemma 7.1 (applied to the normalisation as
well: $K^{(x_0)}_d(u,u)\to1$ in $C^3$), $K_{y_0,L}\to k_{y_0}(u-v):=e^{-|B_{y_0}(u-v)|^2/2}$ in $C^{3,3}$ on compact sets, uniformly in $y_0\in Q$. This gives:
translation-invariant limits at every point of $U$; limiting spectral measures that are non-degenerate Gaussian measures, hence without
atoms; $\limsup_L\|K_L\|_{L,Q,2}<\infty$ (NS16 compute this seminorm on the diagonal, where it equals
$\max_{|\alpha|\le2}\max_{y\in Q}|\partial_u^\alpha\partial_v^\alpha K_{y,L}(0,0)|$); and $\liminf_L\inf_{y\in Q}\det C_{y,L}=\inf_{y\in Q}\det(B_y^{\mathsf T}B_y)>0$.
So the ensemble is locally uniformly controllable and tame on $U$, for every chart.

*Step 2: Theorem 3 of NS16 (as quoted in §2, (NS3)).* There is a measure $n_\infty$ on $\tilde X$ such that for every choice of component counting
measures $n_d$ of $\tilde f_d$ and every $\phi\in C(\tilde X)$ ($=C_0(\tilde X)$, as $\tilde X$ is compact), $\mathbb E^*|d^{-m/2}\int\phi\,dn_d-\int\phi\,dn_\infty|\to0$;
and on $\pi(U)$, $n_\infty=\pi_*(\bar\nu_\pi\mathrm{Leb})$. Here $\bar\nu_\pi(y)$ is the intensity of the stationary field with covariance $k_y$, i.e. of $F_{BF}\circ B_y$,
which is $|\det B_y|\nu_{BF}$ (NS16 §1.1.4), and $|\det B_y|$ is the Jacobian of $\pi$ from Lebesgue measure to $\operatorname{vol}_{\tilde X}$ ($p$ is a local
isometry), so $\pi_*(|\det B_y|\,dy)=\operatorname{vol}_{\tilde X}$ on $\pi(U)$. Hence $n_\infty=\nu_{BF}\operatorname{vol}_{\tilde X}$ and $n_\infty(\tilde X)=2\nu_{BF}\operatorname{vol}(\mathbb RX)$.

*Step 3: twisted components.* For $d\ge d_1$, a.s. $Z:=Z(s_d)\cap\mathbb RX$ is a regular hypersurface (Lemma 10.3′), and so is $p^{-1}(Z)$. For a
component $\gamma$ of $Z$, $p^{-1}(\gamma)$ is either two components exchanged by $\vartheta$, or one component; the latter happens iff $\mathbb RL|_\gamma$ is
non-orientable ("$\gamma$ twisted"). So $\tilde N_d:=\#\{\text{components of }Z(\tilde f_d)\}=2N_d-N_{\rm tw}$. A twisted $\gamma$ is not contained in any
ball $B_{\mathbb RX}(y,\iota_0)$ (contractible by Lemma 4.1(e), so $\mathbb RL$ is trivial over it); hence $\operatorname{diam}\gamma\ge\iota_0$ and
$\operatorname{diam}p^{-1}(\gamma)\ge\iota_0$ ($p$ does not increase distances).

*Step 4: few large components.* **Lemma 12.3″.** For every $\delta>0$, $\mathbb E^*N_{\ge\delta}(\tilde f_d)=o(d^{m/2})$, where $N_{\ge\delta}$ counts the
components of $Z(\tilde f_d)$ of diameter $\ge\delta$.
*Proof.* Let $\Phi=(\phi_1,\dots,\phi_K):\tilde X\to\mathbb R^K$ be a smooth embedding (Whitney) and $c_\delta=\min\{|\Phi(\tilde x)-\Phi(\tilde y)|:
d(\tilde x,\tilde y)\ge\delta/2\}>0$. A component $\gamma$ of diameter $\ge\delta$ contains $\tilde x,\tilde y$ with $d(\tilde x,\tilde y)\ge\delta/2$, so
$\sum_k\operatorname{osc}_\gamma\phi_k\ge c_\delta/\sqrt K$. For each $k$ let $n^{k}_d=\sum_\gamma\delta_{p^k_\gamma}$ and
$\bar n^k_d=\sum_\gamma\frac12(\delta_{p^k_\gamma}+\delta_{q^k_\gamma})$, where $p^k_\gamma$, $q^k_\gamma\in\gamma$ are points where $\phi_k|_\gamma$ attains its maximum,
resp. minimum. Both are component counting measures (support in $Z(\tilde f_d)$, mass one on each component; no measurability in $\omega$ is
required, which is why NS16 use $\mathbb E^*$). Then $\int\phi_k\,dn^k_d-\int\phi_k\,d\bar n^k_d=\frac12\sum_\gamma\operatorname{osc}_\gamma\phi_k\ge0$, and Step 2
applied to both choices gives $\mathbb E^*[d^{-m/2}\sum_\gamma\operatorname{osc}_\gamma\phi_k]\to0$. Sum over $k$. $\square$

*Step 5.* With $\phi\equiv1$, Step 2 gives $\mathbb E^*\tilde N_d=2\nu_{BF}\operatorname{vol}(\mathbb RX)d^{m/2}+o(d^{m/2})$. By Steps 3–4,
$N_{\rm tw}\le N_{\ge\iota_0}(\tilde f_d)$ and $\mathbb E^*N_{\rm tw}=o(d^{m/2})$. Since $N_d=\frac12(\tilde N_d+N_{\rm tw})$ a.s. and $N_d$ is measurable (Lemma
10.3′(c)), $\mathbb EN_d\le\frac12(\mathbb E^*\tilde N_d+\mathbb E^*N_{\rm tw})=\nu_{BF}\operatorname{vol}(\mathbb RX)d^{m/2}+o(d^{m/2})$.

*The target statement.* Given $\varepsilon\in(0,1)$, for $d\ge d_6(\varepsilon)$ we have $\mathbb EN_d\le(1+\frac\varepsilon2)\nu_{BF}\operatorname{vol}(\mathbb RX)d^{m/2}$, so
$(1-\varepsilon)\mathbb EN_d\le(1-\frac\varepsilon2)\nu_{BF}\operatorname{vol}(\mathbb RX)d^{m/2}$ and Theorem A′ with $\frac\varepsilon2\nu_{BF}$ in place of $\varepsilon$ applies; enlarge
$C$ to cover $d_1\le d<d_6$. $\blacksquare$

*Remarks 12.4″.* (a) For $m=1$ the mean is also given exactly by the Kac–Rice formula, and its asymptotics $\mathbb EN_d\sim\pi^{-1}
\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d$ follow from Lemma 7.1 alone; NS16 are not needed there. This asymptotic is GW16 Theorem 1.1 (and Letendre 2016,
Theorem 1.3 with $n=r=1$). (b) The upper bound on the mean is the only
place where NS16 Theorem 3 (rather than Theorem 1 for $F_{BF}$) is used. (c) Lemma 12.3″ is a soft consequence of Theorem 3(i) holding for all
component counting measures; it avoids any Kac–Rice estimate on cell boundaries.

## 13. Optimality of the speed, for all large $d$ [proved; new in this generality] (saved 07:18 PT)

The Kostlan proof of even-degree optimality (`kostlan-lower-tail` Proposition B) used Pitt's positive association, which needs a nonnegative
covariance. Here the sign of the real Bergman kernel $h^d(P_d(x,y)e(y),e(x))$ away from the diagonal is not known, so association is not
available; it is also not needed. We use the Gaussian correlation inequality and a Cameron–Martin shift, as in the verified odd-degree Kostlan
statement (claim K5 of `kostlan-lower-tail`, Remark 13.5(c)). This covers the degrees where $\mathbb RL^d$ is non-trivial and $N_d\ge1$ is forced.

**Proposition B.** Fix a smooth section $\tau$ of $\mathbb RL\to\mathbb RX$ transversal to the zero section; let $\Sigma=Z(\tau)$ and $N_\Sigma$ its
number of components. Put $\Sigma_d=\varnothing$, $N_{\Sigma_d}=0$ for even $d$, and $\Sigma_d=\Sigma$, $N_{\Sigma_d}=N_\Sigma$ for odd $d$. There are $C''$ and
$d_8$ such that
$$\mathbb P\{N_d=N_{\Sigma_d}\}\ge e^{-C''d^{m/2}}\qquad(d\ge d_8).$$
Consequently, for every $\varepsilon\in(0,1)$, $\mathbb P\{N_d<(1-\varepsilon)\mathbb EN_d\}\ge e^{-C''d^{m/2}}$ for all large $d$, and Theorem A fails if
$d^{m/2}$ in the exponent is replaced by any $g(d)$ with $g(d)/d^{m/2}\to\infty$ along any subsequence. (If $\mathbb RL$ is trivial one may take $\tau$
without zeros, so $P\{N_d=0\}\ge e^{-C''d^{m/2}}$ for all large $d$.)

Notation: $\mathrm N(t)=(2\pi)^{-1/2}\int_{-\infty}^te^{-s^2/2}ds$, $\mathrm n=\mathrm N'$; amplitude $\beta_0=4$ and threshold $t_0=\frac12$, so that
$\beta_0(2\mathrm N(t_0)-1)=1.531\ldots$ and $2\beta_0\mathrm n(t_0)=2.816\ldots$. Let $e^{(2)}$ be the canonical real unit section $a\otimes a/|a|^2$ of
$\mathbb RL^2$ (independent of $a\ne0$), $\tau_d=(e^{(2)})^{\otimes d/2}$ for even $d$ and $\tau_d=\tau\otimes(e^{(2)})^{\otimes(d-1)/2}$ for odd $d$: a smooth
section of $\mathbb RL^d$, transversal to the zero section, with $Z(\tau_d)=\Sigma_d$. Let $u_d=\tau_d/|\tau_d|$ on $\mathbb RX\setminus\Sigma_d$ (a null set
is removed), and
$$\mathfrak h_d=\beta_0(2\pi)^{-m/2}\int_{\mathbb RX}\varphi_{y,u_d(y)}\,d\operatorname{vol}(y)\ \in\mathbb RH^0_d ,$$
so that $h^d(\mathfrak h_d(x),a)=\beta_0(2\pi)^{-m/2}\int h^d(P_d(x,y)u_d(y),a)\,d\operatorname{vol}(y)$ (Lemma 4.1(c)).

**Lemma 13.1 (cost of the shift).** $\|\mathfrak h_d\|^2\le C_hd^{m/2}$ for $d\ge d_3$.
*Proof.* $\|\mathfrak h_d\|^2=\beta_0^2(2\pi)^{-m}\iint h^d(P_d(y,y')u_d(y'),u_d(y))\le\beta_0^2(2\pi)^{-m}\operatorname{vol}(\mathbb RX)\sup_y\int|P_d(y,y')|d\operatorname{vol}(y')$, and
by (K1) ($k=0$) and $\operatorname{vol}(B_X(y,t)\cap\mathbb RX)\le A_0t^m$, $\int_{\mathbb RX}|P_d(y,y')|d\operatorname{vol}(y')\le C_0d^m\int e^{-c\sqrt d\,d_X(y,y')}d\operatorname{vol}(y')\le Cd^{m/2}$. $\square$

**Lemma 13.2 (Gaussian tools).** Let $\xi$ be a standard Gaussian vector in $\mathbb R^n$.
(a) (Cameron–Martin for symmetric sets.) For $v\in\mathbb R^n$ and a Borel set $A=-A$: $\mathbb P\{\xi\in v+A\}\ge e^{-|v|^2/2}\,\mathbb P\{\xi\in A\}$.
(b) (Gaussian correlation inequality; T. Royen, Far East J. Theor. Stat. 48 (2014) 139–145; exposition: R. Latała and D. Matlak, GAFA
Seminar Notes, LNM 2169 (2017) 265–275.) For closed or open convex sets $A=-A$, $B=-B$: $\mathbb P\{\xi\in A\cap B\}\ge\mathbb P\{\xi\in A\}\mathbb P\{\xi\in B\}$.
Hence $\mathbb P\{\xi\in\bigcap_lA_l\}\ge\prod_l\mathbb P\{\xi\in A_l\}$ for finitely many symmetric convex $A_l$.
(c) (Uniform small balls.) There are $p_2>0$ and $d_9$ such that for $d\ge d_9$, every $i$ and every closed unit cube $Q'\subset\sqrt d[-1,1]^m$:
$\mathbb P\{\sup_{Q'}|f^{[i]}|<1,\ \sup_{Q'}|\nabla f^{[i]}|<\lambda_-\}\ge p_2$.
*Proof.* (a) $\mathbb P\{\xi\in v+A\}=e^{-|v|^2/2}\mathbb E[e^{-\langle v,\xi\rangle}\mathbf 1_A(\xi)]=e^{-|v|^2/2}\mathbb E[\cosh\langle v,\xi\rangle\mathbf 1_A(\xi)]$ by the symmetry of $A$
and of $\xi$, and $\cosh\ge1$. (b) is Royen's theorem; the intersection of symmetric convex sets is symmetric convex, so induct. (c) The proof of
Lemma 11.1′, with 9.3 applied also to the second derivatives (Corollary 7.1′(b) covers order $\le3$), gives $f_l\to F_{BF}$ in law in
$C^1(\bar B(0,A))$ along any $(x_l,d_l)$, $d_l\to\infty$. If (c) failed there would be $d_l\to\infty$ and cubes $Q'_l$ (centres $u_l$) with probabilities
$\to0$. Centre at $u_l$ (Lemma 8.1′): for large $l$, $T_l(Q'_l)\subset\bar B:=\bar B(0,2\lambda_+\sqrt m)$ and $\|DT_l\|\le2\lambda_+$ there, so the event contains
$\{\sup_{\bar B}|f_l|<1,\ \sup_{\bar B}|\nabla f_l|<\lambda_-/(2\lambda_+)\}$, an open subset of $C^1(\bar B)$ containing $0$. By the portmanteau theorem its
probability has $\liminf\ge$ the probability of the same event for $F_{BF}$, which is positive because the topological support of a centred
Gaussian measure on the separable Banach space $C^1(\bar B)$ is a closed linear subspace (the closure of the Cameron–Martin space;
V. I. Bogachev, *Gaussian Measures*, Theorem 3.6.1), hence contains $0$. Contradiction. $\square$

**Lemma 13.3 (the profile of $\mathfrak h_d$).** There is a function $o(1)\to0$ as $d\to\infty$ such that:
(a) for $x\in\mathbb RX\setminus\Sigma_d$: $d^{-m/2}h^d(\mathfrak h_d(x),u_d(x))\ge\beta_0\bigl(2\mathrm N(\sqrt d\,d_{\mathbb RX}(x,\Sigma_d))-1\bigr)-o(1)$ (with
$\mathrm N(+\infty)=1$);
(b) for $\sigma\in\Sigma_d$, the unit normal $\nu\in T_\sigma\mathbb RX$ to $\Sigma_d$ pointing to the side where $h^d(\tau_d,e_\sigma)>0$, $\gamma(s)=\exp_\sigma(s\nu)$
and $|s|\le t_0/\sqrt d$: $d^{-(m+1)/2}\frac d{ds}h^d(\mathfrak h_d(\gamma(s)),e_\sigma(\gamma(s)))\ge2\beta_0\mathrm n(t_0)-o(1)$.
*Proof.* Fix $x\in\mathbb RX$ and work in the chart $\psi_x$ with the frame $e_x$. Let $F_x(y)=h^d(\tau_d(y),e_x(y))$ on $B_{\mathbb RX}(x,\iota_0)$: since
$e^{(2)}$ pairs to $1$ with $e_{L,x}^{\otimes2}$, $F_x=h(\tau,e_{L,x})$ for odd $d$ and $F_x\equiv1$ for even $d$, independent of $d$; it vanishes exactly on
$\Sigma_d$ and, by transversality and compactness, $|\nabla F_x|\ge c_\tau>0$ on $\{d_{\mathbb RX}(\cdot,\Sigma_d)<w_1\}$, with $\|F_x\|_{C^2}\le C_\tau$, uniformly in
$x$. For $y\in B_{\mathbb RX}(x,\iota_0)\setminus\Sigma_d$, $u_d(y)=\varsigma_x(y)e_x(y)$ with $\varsigma_x=\operatorname{sgn}F_x$. Put
$\mathcal H^{(x)}(u)=d^{-m/2}h^d(\mathfrak h_d(\psi_xu),e_x(\psi_xu))$ for $|u|\le1$.
(i) *Kernel replacement.* As in Lemma 7.2 (near zone by (K2) with $m'\le1$; far zone by (K1)) and with $|\varsigma_x|\le1$:
$$\Bigl|\mathcal H^{(x)}(u)-\beta_0(2\pi)^{-m/2}\int_{|w|<\iota_0\sqrt d}e^{-|u-w|^2/2}\varsigma_x(\psi_xw)\,dw\Bigr|+\Bigl|\nabla\mathcal H^{(x)}(u)-\beta_0(2\pi)^{-m/2}\int_{|w|<\iota_0\sqrt d}(w-u)e^{-|u-w|^2/2}\varsigma_x(\psi_xw)\,dw\Bigr|\le o(1),$$
uniformly in $x$ and $|u|\le1$ (the factors $\kappa_x^{-1}$ and the volume density of $\mathbb RX$ in normal coordinates are $1+O(|w|/\sqrt d)$).
(ii) *Flattening.* Let $R=R(d)=d^{1/(4m+8)}$. If $d_{\mathbb RX}(x,\Sigma_d)\ge(R+1)/\sqrt d$, $\varsigma_x(\psi_xw)=\varsigma_x(x)$ for $|w|\le R$. Otherwise let $\sigma_x\in\Sigma_d$
be a nearest point, $\delta_x=d_{\mathbb RX}(x,\sigma_x)$, $Z_\sigma=\exp_x^{-1}\sigma_x$, $\hat F(Z)=F_x(\exp_xZ)$. The minimising geodesic from $x$ meets
$\Sigma_d$ orthogonally at $\sigma_x$, so $\nabla\hat F(Z_\sigma)$ is parallel to $Z_\sigma$ up to a relative error $O(\delta_x^2)$ (Gauss lemma; the metric in normal
coordinates is $\delta_{ij}+O(|Z|^2)$). With $\mathbf n=O_x^{-1}\nabla\hat F(Z_\sigma)/|\nabla\hat F(Z_\sigma)|$, $w_\sigma=\sqrt dO_x^{-1}Z_\sigma$ and Taylor's formula,
$\sqrt d\hat F(O_xw/\sqrt d)=|\nabla\hat F(Z_\sigma)|\,\mathbf n\cdot(w-w_\sigma)+O(R^2/\sqrt d)$ for $|w|\le2R$, and $\mathbf n\cdot w_\sigma=\mp\sqrt d\delta_x+O(R^3/d)$. Hence
$\varsigma_x(\psi_xw)=\operatorname{sgn}(\mathbf n\cdot w+b)$, $|b|=\sqrt d\delta_x$, except on a slab $\{|w|\le2R,\ |\mathbf n\cdot w+b|\le CR^2/\sqrt d\}$ of volume $O(R^{m+1}/\sqrt d)$;
and $\operatorname{sgn}b=\varsigma_x(x)$ when $|b|\ge CR^2/\sqrt d$.
(iii) *Gaussian integrals.* $(2\pi)^{-m/2}\int e^{-|u-w|^2/2}\operatorname{sgn}(\mathbf n\cdot w+b)dw=2\mathrm N(\mathbf n\cdot u+b)-1$, with gradient $2\mathrm n(\mathbf n\cdot u+b)\mathbf n$. The
slab and the region $|w|>2R$ contribute $O(R^{m+1}/\sqrt d)+O(e^{-R^2/8})=o(1)$ (for $|u|\le1$). Therefore, uniformly,
$\mathcal H^{(x)}(u)=\beta_0(2\mathrm N(\mathbf n\cdot u+b)-1)+o(1)$ and $\nabla\mathcal H^{(x)}(u)=2\beta_0\mathrm n(\mathbf n\cdot u+b)\mathbf n+o(1)$ when $\delta_x<(R+1)/\sqrt d$, and
$\mathcal H^{(x)}(0)=\beta_0\varsigma_x(x)+o(1)$ otherwise.
(a) At $u=0$, $h^d(\mathfrak h_d(x),u_d(x))=\varsigma_x(x)d^{m/2}\mathcal H^{(x)}(0)$. If $|b|\ge CR^2/\sqrt d$, then $\operatorname{sgn}b=\varsigma_x(x)$ and this is
$d^{m/2}(\beta_0(2\mathrm N(|b|)-1)+o(1))$, with $|b|=\sqrt d\delta_x+o(1)$. If $|b|<CR^2/\sqrt d$, then $|2\mathrm N(b)-1|\le|b|=o(1)$, so both
$d^{-m/2}h^d(\mathfrak h_d(x),u_d(x))$ and $\beta_0(2\mathrm N(\sqrt d\delta_x)-1)$ are $o(1)$. If $\delta_x\ge(R+1)/\sqrt d$ the value is $d^{m/2}(\beta_0+o(1))$. (b) Take $x=\sigma$: then $b=0$, $\mathbf n=O_\sigma^{-1}\nu$, $\gamma(s)=\psi_\sigma(\sqrt ds\,\mathbf n)$
and $\frac d{ds}h^d(\mathfrak h_d(\gamma(s)),e_\sigma(\gamma(s)))=d^{(m+1)/2}\,\mathbf n\cdot\nabla\mathcal H^{(\sigma)}(\sqrt ds\,\mathbf n)=d^{(m+1)/2}(2\beta_0\mathrm n(\sqrt ds)+o(1))$, and
$\mathrm n(\sqrt ds)\ge\mathrm n(t_0)$ for $|s|\le t_0/\sqrt d$. $\square$

**Lemma 13.4 (Lemma S: stability of the shifted zero set).** Let $w_0\in(0,w_1)$ be a tubular radius of $\Sigma_d$ in $\mathbb RX$ (the map
$(\sigma,v)\mapsto\exp_\sigma v$ from the open $w_0$-disc bundle of the normal bundle of $\Sigma_d$ is a diffeomorphism onto $\{d_{\mathbb RX}(\cdot,\Sigma_d)<w_0\}$,
and $d_{\mathbb RX}(\exp_\sigma v,\Sigma_d)=|v|$). Let $d\ge d_8$, where $t_0/\sqrt{d_8}<w_0$ and the $o(1)$ of Lemma 13.3 is $\le\frac14$ for $d\ge d_8$. If $a$ is a $C^1$
section of $\mathbb RL^d$ over $\mathbb RX$ with $\sup d^{-m/2}|a|<1$ and $\sup d^{-(m+1)/2}|\nabla a|<1$, then $Z(\mathfrak h_d+a)\cap\mathbb RX$ is homeomorphic to
$\Sigma_d$; in particular $N(\mathfrak h_d+a)=N_{\Sigma_d}$.
*Proof.* (1) If $d_{\mathbb RX}(x,\Sigma_d)\ge t_0/\sqrt d$, Lemma 13.3(a) gives $|\mathfrak h_d(x)|\ge(1.53-\frac14)d^{m/2}>|a(x)|$, so $x\notin Z(\mathfrak h_d+a)$, and
$\mathfrak h_d+a$ has the sign of $\tau_d$ at $x$ (relative to any frame). (2) Let $\sigma\in\Sigma_d$, $\nu$, $\gamma$ as in Lemma 13.3(b) and
$g(s)=h^d((\mathfrak h_d+a)(\gamma(s)),e_\sigma(\gamma(s)))$ for $|s|\le t_0/\sqrt d$. Since $e_\sigma$ is parallel along $\mathbb RX$ and $|\gamma'|=1$,
$|\frac d{ds}h^d(a(\gamma(s)),e_\sigma(\gamma(s)))|\le|\nabla a|<d^{(m+1)/2}$, so $g'(s)\ge(2.81-\frac14-1)d^{(m+1)/2}>0$. At $s=\pm t_0/\sqrt d$, by (1), $g$ has the
sign of $h^d(\tau_d,e_\sigma)$ at $\gamma(s)$, which is $\pm$ (the two endpoints lie on opposite sides of $\Sigma_d$, at distance $t_0/\sqrt d$). So $g$ has exactly
one zero, at some $s_\sigma\in(-t_0/\sqrt d,t_0/\sqrt d)$; the point $z(\sigma)=\gamma(s_\sigma)$ does not depend on the choice of $e_\sigma$ (changing $e_\sigma$ to
$-e_\sigma$ replaces $\nu$ by $-\nu$). (3) By (1), (2) and the tubular property, $Z(\mathfrak h_d+a)\cap\mathbb RX=\{z(\sigma):\sigma\in\Sigma_d\}$ and $z$ is a
bijection. It is continuous: if $\sigma_k\to\sigma$, every limit point of $z(\sigma_k)$ lies in the closed zero set and on the closed normal segment at $\sigma$,
which meets the zero set only at $z(\sigma)$ (strict monotonicity of $g$). A continuous bijection from a compact space to a Hausdorff space is a
homeomorphism. $\square$

*Proof of Proposition B.* Let $A^1=\{\sigma\in\mathbb RH^0_d:\sup_{\mathbb RX}d^{-m/2}|\sigma|<1,\ \sup_{\mathbb RX}d^{-(m+1)/2}|\nabla\sigma|<1\}$, a symmetric convex set. By
Lemma 13.4, $\{s_d-\mathfrak h_d\in A^1\}\subset\{N_d=N_{\Sigma_d}\}$. If $s_d=\alpha E_i$ near $\kappa_i(u/\sqrt d)$, then $\nabla s_d=d\alpha\otimes E_i$ ($E_i$ parallel along
$\mathbb RX$) and $\nabla f^{[i]}(u)=d^{-(m+1)/2}D\kappa_i^{\mathsf T}d\alpha$, so $d^{-(m+1)/2}|\nabla s_d|\le\lambda_-^{-1}|\nabla f^{[i]}|$. Cover each $\sqrt d[-1,1]^m$ by at most
$(2\sqrt d+1)^m$ closed unit cubes $Q'\subset\sqrt d[-1,1]^m$; then $A^1\supset\bigcap_{i,Q'}\{\sup_{Q'}|f^{[i]}|<1,\sup_{Q'}|\nabla f^{[i]}|<\lambda_-\}$, an intersection of
symmetric convex sets in the coefficient space. By Lemma 13.2 and Lemma 13.1, for $d\ge\max(d_8,d_9,d_3)$:
$$\mathbb P\{N_d=N_{\Sigma_d}\}\ge e^{-\|\mathfrak h_d\|^2/2}\,\mathbb P\{s_d\in A^1\}\ge e^{-C_hd^{m/2}/2}\,p_2^{\,I(3\sqrt d)^m}=e^{-C''d^{m/2}} .$$
The consequences: $N_{\Sigma_d}\le N_\Sigma<(1-\varepsilon)\mathbb EN_d$ for large $d$ by Corollary A″. $\square$

*Remarks 13.5.* (a) No sign condition on any covariance is used; only Royen's inequality (valid for every centred Gaussian vector) and the
uniform local limit. (b) For odd $d$ on a component of $\mathbb RX$ over which $\mathbb RL$ is non-trivial, every real section vanishes, so a
statement with $N_d=0$ is impossible there; Proposition B replaces it by the fixed count $N_\Sigma$. (c) The mechanism (a sigmoid-shaped
Cameron–Martin shift of squared norm $O(d^{m/2})$, a $C^1$ small ball from the Gaussian correlation inequality over $O(d^{m/2})$ cells, and a
graph argument across $\Sigma$) is that of the verified odd-degree Kostlan statement (claim K5 of `kostlan-lower-tail`: `blind_reconstruction_A.md`
§6.2 and `blind_reconstruction_B.md`; recorded in item (8)), transplanted. The new points are the general shift $\mathfrak h_d=\beta_0(2\pi)^{-m/2}\int
P_d(\cdot,y)u_d(y)$, its profile from (K1)–(K2) (Lemma 13.3), and the uniform small-ball bound from Lemma 11.1′ (Lemma 13.2(c)). For Kostlan
($\mathbb R\mathcal O(1)$ non-trivial over $\mathbb RP^m$, $\tau=x_0$, $\Sigma=\mathbb RP^{m-1}$, $N_\Sigma=1$) it recovers K5 in the projective form.
(d) Royen's inequality is usually stated for closed sets; for open symmetric convex $K\ni0$ use $K=\bigcup_{t<1}t\bar K$ and monotone
convergence.

## 14. The case $m=1$; the multi-projective ensembles; positive association

### 14.1 Real zeros on a real curve ($m=1$) [proved]

Let $m=1$. Then $X$ is a compact Riemann surface with an antiholomorphic involution, $\mathbb RX$ is a disjoint union of $b\ge1$ circles $C_1,\dots,C_b$
(Harnack: $b\le g(X)+1$), $\deg L>0$, and for $d\ge d_1$ the set $Z(s_d)\cap\mathbb RX$ is a.s. finite and consists of simple zeros (Lemma 10.3′), so $N_d$ is the
number of real zeros of $s_d$. Here $\nu_{BF}=1/\pi$ (for $F_{BF}$ on $\mathbb R$ with covariance $e^{-t^2/2}$, Kac–Rice gives the zero density
$\pi^{-1}\sqrt{-k''(0)}=\pi^{-1}$), and $\operatorname{vol}(\mathbb RX)=\operatorname{length}_{\mathbf g}(\mathbb RX)=\sqrt\pi\operatorname{length}_{g_\omega}(\mathbb RX)$.

**Corollary 14.1.** For every $\varepsilon\in(0,1)$ there are $c,C>0$ such that for all $d\ge1$
$$\mathbb P\Bigl\{N_d<\Bigl(\frac1\pi-\varepsilon\Bigr)\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d\Bigr\}\le Ce^{-c\sqrt d},\qquad
\mathbb EN_d=\frac{1+o(1)}\pi\operatorname{length}_{\mathbf g}(\mathbb RX)\sqrt d .$$
Moreover, with $b_-$ the number of circles $C_j$ over which $\mathbb RL$ is non-trivial: $\mathbb P\{N_d=0\}\ge e^{-C''\sqrt d}$ for even $d\ge d_8$, and
$\mathbb P\{N_d=b_-\}\ge e^{-C''\sqrt d}$ for odd $d\ge d_8$. For odd $d$ every real section has an odd number of zeros on each such circle, so $b_-$ is the
minimal possible number of real zeros, and the speed $\sqrt d$ is optimal along every sequence of degrees.
*Proof.* The first bound is Theorem A′ with $m=1$. The mean can be taken from Corollary A″, but for $m=1$ it is also elementary: by Kac–Rice, valid since
$(f,f')$ is non-degenerate (Corollary 7.1′(a)), $\mathbb EN_d=\pi^{-1}\int_{\mathbb RX}\sqrt{\partial_s\partial_t\hat K_d(s,t)|_{s=t}}\,ds$ for the normalised
covariance $\hat K_d$ in $\mathbf g$-arclength, and by Lemma 7.1 the integrand is $\sqrt d(1+o(1))$ uniformly. (The mean is not new: GW16 Theorem 1.1;
Letendre 2016, Theorem 1.3.) For the last statement apply Proposition B
with a section $\tau$ of $\mathbb RL$ having one transversal zero on each circle over which $\mathbb RL$ is non-trivial and no zero on the others
(so $N_\Sigma=b_-$). $\square$

For $m=1$ the proof simplifies: the stability lemma 9.1 is the intermediate value theorem on arcs, two colour classes suffice, and NS16 is not
needed. *Check against Kostlan* ($X=\mathbb CP^1$, $L=\mathcal O(1)$, FS): $\operatorname{length}_{\mathbf g}(\mathbb RP^1)=\pi$, so $\mathbb EN_d\sim\sqrt d$ ✓, and $b_-=1$.
*Numerical check* (§17): a non-Fubini–Study toric metric on $\mathcal O(1)\to\mathbb CP^1$, where the predicted constant differs from FS by 6.7%.

*Novelty for $m=1$.* For Kostlan's ensemble the lower tail at speed $\sqrt n$, up to a logarithm, is due to Aguirre–Nguyen–Wang (sheet item (8));
no novelty is claimed there. For general real curves the published deviation bounds near the mean decay faster than every power of $d$
but not exponentially (Ancona, IMRN 2021, Theorem 1.1, valid for every $k$; Ancona–Letendre in the Fubini–Study model); Ancona's remark after
his Theorem 1.1 anticipates an exponential bound for real-analytic metrics "in progress", and we found none in print (searches of §3). The
lower tail in Corollary 14.1 is NEW AS FAR AS WE CAN TELL for general $(X,L,h)$ with $m=1$; the mean is GW16 Theorem 1.1, and the
minimal-count bound is a case of Proposition B. No new probabilistic method is claimed: the shorter proof is the lower-deviation step of
NS09 (§12.5′), which for $m=1$ needs only the sub-mean-value inequality on complex discs of radius $d^{-1/2}$ (Lemma 12.6′); the longer proof
of §12′ follows item (8), whose scheme is the one-dimensional lower-tail argument of Basu–Dembo–Feldheim–Zeitouni.

### 14.2 The multi-projective fallback [proved; special case]

The fallback suggested in the task is $X=\mathbb CP^{m_1}\times\mathbb CP^{m_2}$, $L=\mathcal O(1,1)$ with the product Fubini–Study metric, so that
$H^0(X,L^d)$ is the space of bihomogeneous polynomials of bidegree $(d,d)$. Here $\omega=\omega_{FS}\oplus\omega_{FS}$, the curvature is positive,
$\mathbb RX=\mathbb RP^{m_1}\times\mathbb RP^{m_2}$, and the covariance on $S^{m_1}\times S^{m_2}$ is $c_d\langle x,x'\rangle^d\langle y,y'\rangle^d$ (the $L^2$ product
on $X$ is the tensor product of the two Kostlan products). This is a special case of Theorem A′, Corollary A″ and Proposition B, with
$m=m_1+m_2$, $\operatorname{vol}(\mathbb RX)=\operatorname{vol}(\mathbb RP^{m_1})\operatorname{vol}(\mathbb RP^{m_2})$ (Kostlan normalisation for each factor). The fallback is not
needed, since the uniformity of the kernel estimates holds in general by (K1)–(K2) and Lemma 4.1. (A direct proof would also be possible: the
tensor product of the two Kostlan white-noise square roots represents the field, and `kostlan-lower-tail` §§6–12 would run with product
cells. We do not write it out.)

### 14.3 Positive association [failed as a route; not needed]

Pitt's theorem (a Gaussian vector is associated iff all its covariances are $\ge0$) was the tool for even-degree optimality in
`kostlan-lower-tail`. For even $d$, $\mathbb RL^d$ has the canonical positive frame $(e^{(2)})^{\otimes d/2}$ and the real covariance
$K_d(x,y)=h^d(P_d(x,y)\tau_d(y),\tau_d(x))$ ($\tau_d$ as in §13) is a well-defined function on $\mathbb RX\times\mathbb RX$. Association of the field
restricted to finitely many points of $\mathbb RX$ would need $K_d\ge0$. What is known: $K_d>0$ for $d_X(x,y)\le C\sqrt{\log d/d}$ by (K2) (the main term
dominates the error there), and $|K_d(x,y)|\le C_0d^me^{-c\sqrt d\,d_X(x,y)}$ by (K1); the sign at larger distances is not controlled by the expansions.
For Kostlan, $K_d=c_d\langle x,y\rangle^d\ge0$ for even $d$.

**Lemma 14.2 (no positivity principle).** For every even $d\ge2$ there is a smooth real Hermitian metric $h$ on $\mathcal O(1)\to\mathbb CP^1$ with positive
curvature, arbitrarily close to $h_{FS}$ in $C^\infty$, for which $K_d([1:0],[0:1])<0$.
*Proof.* Let $h_\epsilon=h_{FS}e^{-\epsilon\chi}$ with $\chi$ smooth, real and $c_X$-invariant. The $L^2$ product of $h_\epsilon^d$ and $\omega_{h_\epsilon}$ is
$\int h_{FS}^d(s,s')\,w_\epsilon\,\omega_{FS}$ with $w_\epsilon=e^{-d\epsilon\chi}(1+\epsilon c\Delta\chi)=1+\epsilon g+O(\epsilon^2)$, where $g=-(d-c\Delta)\chi$, $c>0$ and
$\Delta\le0$ is the Laplace–Beltrami operator of $\omega_{FS}$. Since $d-c\Delta$ is invertible on $C^\infty$ and commutes with $c_X$, every smooth real
$c_X$-invariant $g$ arises from such a $\chi$. In a fixed real basis, orthonormal for $\epsilon=0$, the Gram matrix is $I+\epsilon A+O(\epsilon^2)$, so
$\partial_\epsilon K_{d,\epsilon}(x,y)|_{\epsilon=0}=-\int_{\mathbb CP^1}K_d(x,z)g(z)K_d(z,y)\,\omega_{FS}(z)$. For $x=[1:0]$, $y=[0:1]$ and $z=[\cos\alpha:\sin\alpha\,e^{i\beta}]$,
$K_d(x,z)K_d(z,y)=c_d^2(\cos\alpha\sin\alpha)^de^{\pm id\beta}$ (the sign of the exponent depends on conventions, but the conclusion does not:
$\int_0^{2\pi}e^{\pm id\beta}\cos(d\beta)\,d\beta=\pi$ is real for either sign), and $K_d(x,y)=0$. Take
$g=\psi(\alpha)\cos(d\beta)$ with $0\le\psi\not\equiv0$ supported in $(0,\pi/2)$ (smooth, and $c_X$-invariant since $c_X$ maps $\beta\mapsto-\beta$). Then
$\partial_\epsilon K_{d,\epsilon}(x,y)|_0=-c_d^2\int(\cos\alpha\sin\alpha)^d\cos^2(d\beta)\psi(\alpha)\,\omega_{FS}<0$, so $K_{d,\epsilon}(x,y)<0$ for small $\epsilon>0$, while the
curvature stays positive. (The kernels are written in $h_{FS}$-unit frames; $h_\epsilon$-unit frames differ by positive factors, which do not change
signs.) $\square$

So positivity is not a consequence of positive curvature plus the real structure. The lemma is for one degree at a time: whether $K_d\ge0$ for a
*fixed* $(X,L,h)$ along all large even $d$ fails in examples is open here. Numerically, the toric family of §17 shows no negative value beyond
rounding for $d\le64$ [numerical]. Proposition B does not use association, so the question does not affect the results.

# Part III. For the auditor and the sheet

## 15. Steps an auditor should attack hardest

1. **The citations (K1)–(K2) and their normalisations (§2, §4, Lemma 7.1).** Check that DLM Theorem 4.18′ (= MM07 Theorem 4.2.1) applies with
   $g^{TX}=g_\omega$, $E=\mathbb C$, prequantum $L$, and the kernel taken with respect to $\omega^m/m!$; that the derivative bound in the *unscaled* variables
   is $p^{-(k+1-m')/2}$, so that in the scaled variables $u=\sqrt pZ$ the error is $O(p^{-1/2})$ for every $m'\le6$ when $k=0$; that the trivialisation (radial
   parallel transport) is the one of Lemma 4.1(e); and that on $T_{x_0}\mathbb RX$ the model kernel is $e^{-|u-v|^2/2}$ in $\mathbf g$-units ($\mathbf g=\pi g_\omega$),
   which uses $JT_{x_0}\mathbb RX\perp T_{x_0}\mathbb RX$ (Lemma 4.1(b)). Check the uniformity in $x_0$ (it is part of DLM's statement), and that (0.6) in (K1)
   is a strict inequality, so it holds for every $\varepsilon<2\pi$ (we take $\varepsilon=\pi$) and not for $\varepsilon=2\pi$.
2. **Real structure (Lemma 4.1).** In particular (f)–(g): the real Bergman kernel maps $\mathbb RL^d_y$ to $\mathbb RL^d_x$; real unit sections are parallel
   along $\mathbb RX$; $\mathbb RX$ is totally geodesic, so $\exp_x(T_x\mathbb RX)\subset\mathbb RX$ and $d_{\mathbb RX}=d_X$ below the injectivity radius.
   Everything in §§7′–13 that compares charts or frames rests on these.
3. **The white-noise cut-off (Lemma 6.1, Lemma 7.2).** The representation $s_d(x)=W(\varphi_{x,\cdot})$ on $\mathbb R L^2(X,L^d)$ (real sections over all of
   $X$), the support of $\Psi_{x,a}$ in a *complex* ball, and the finite-range claim (independence when $d_X(E_i,E_j)>4r/\sqrt d$). In Lemma 7.2: the
   near/far split, the derivatives of the cut-off (bounded by $C_\chi$ in scaled variables), and the claim that $\operatorname{Var}\partial^\alpha G^{(x)}\le C_Ae^{-cr}$
   for $|\alpha|\le3$, uniformly in $x\in\mathbb RX$ and $d\ge d_2(r,A)$.
4. **Atlas and cells (Lemmas 8.1′–8.4′).** The transition maps to normal charts and their $C^3$ bounds; the overlap count $P$ (Lemma 8.3′(d)),
   which must not depend on $d$; the covering defect $\varepsilon_{\rm cov}\to0$; the claim that the cells are pairwise disjoint and that the
   colour classes are $4r/\sqrt d$-separated in $d_X$, not only in $d_{\mathbb RX}$.
5. **Uniform local limit and cell means (Lemma 11.1′, Propositions 11.3′–11.4′).** Convergence in law in $C(\bar B_A)$ (and $C^1$) uniformly over
   base points and degrees, the sequence-and-Skorokhod argument for a lower bound on the means that is uniform over all cells, and the role of
   Lemma 10.2′ (Bulinskaya) in excluding near-critical zero sets.
6. **The mean (§12″).** The hypotheses of NS16 Theorem 3 for $\tilde f_d$ on the double cover, chart by chart (Step 1); the use of upper expectations
   with arbitrary component counting measures in Lemma 12.3″ (the oscillation trick); the claim $\tilde N_d=2N_d-N_{\rm tw}$ and that twisted components
   have diameter $\ge\iota_0$.
7. **Optimality (§13).** The profile Lemma 13.3 (flattening at scale $R=d^{1/(4m+8)}$, slab estimate, the case analysis for small $|b|$), the uniform
   small-ball bound Lemma 13.2(c) (portmanteau in $C^1$, and the support of a Gaussian measure on $C^1(\bar B)$), Lemma 13.4 (the homeomorphism,
   including continuity of $\sigma\mapsto z(\sigma)$), and the count of convex sets fed to Royen's inequality.
8. **Measurability (Lemma 10.3′(c)).** $N_d$ is locally constant on the open set of sections whose zero set is transversal on $\mathbb RX$ (Ehresmann),
   and this set has full measure for $d\ge d_1$.
9. **The double-cover form and item (8) (§0.2(c), Remark 12.2′(d)).** Components contained in small cells lift to two components each, so the
   double-cover form of Theorem A′ is item (8) for Kostlan's ensemble; (8) gives the bound for $N_d$ since $N(f_d)\le2N_d$. The bound for $N_d$
   alone does not give (8).
10. **The shorter proof (§12.5′).** Lemma 12.6′ with no loss at scale $d^{-1/2}$; the overlap count $C_1(s)$ of the enlarged cells $C_j^+$, which
   must not depend on $d$; the use of 9.1 with only $\sup|g|$ small; the reverse Markov step and the isoperimetric radius $\rho\asymp d^{m/4}$.

## 16. The recorded sheet text (version 2; replaces the proposal of version 1)

Version 1 proposed a sheet text here. The coordinator recorded instead the corrected LaTeX of the hostile audit (`audit_hostile_A.md`, §9) as
item (15) of the N095 sheet, at commit f53436eb, with two additions: a sentence in the proof in brief on the blind reconstruction's
independent proof (sheet lines 407–408), and a clause in the "Answer" at the head of "Our progress" (lines 136–137: "the same lower tail
holds, at the optimal speed $d^{m/2}$, for the random real sections of $L^d$ over every real projective manifold"). The rest of the audit's
§9 was recorded as well: the "Still open" addition (line 500), the audit record (line 509) and seven bibliography entries (MM15, DLM06,
MM07, Anc21, GW16, AGLS25, AncHDR; lines 566–579). Compared with the version 1 proposal, the recorded text states the double-cover form and
compares it with (8); credits the mean to NS16, Theorem 3 (with Ancona's habilitation, Theorem 1.5.3, and GW16 for $m=1$); presents the
lower-deviation step of NS09 as the shorter proof and claims no new probabilistic method; drops the sentence on BDFZ20; and describes the
published deviation bounds as faster than every power of $d$ but not exponential.

The three quotations below are verbatim from `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` at commit
f53436eb (582 lines; identical to the working-tree file when this version was written), with the sheet's line numbers. A script
(`/tmp/kodaira/check_quotes.py`, outside the repository) compared the text between each pair of fences byte for byte with the same lines
of `git show f53436eb:problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`; all three blocks match.

*Item (15): sheet lines 278–297.*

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

*Proof in brief for (15): sheet lines 388–408 (lines 407–408 are the coordinator's addition).*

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
Our blind reconstruction proved (15) independently: the lower tail by the same lower-deviation route, and the optimality by projecting a
target section with the Bergman kernel.
```

*Credit for (15): sheet lines 477–486.*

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

## 17. Numerics [numerical]

All runs: `nice -n 10`, at most 2 threads, outputs in `code_A/` (each file below 4 kB).

**17.1 The mean and the lower tail for a non-Fubini–Study metric ($m=1$).** `code_A/toric_cp1.py`: $X=\mathbb CP^1$, $L=\mathcal O(1)$, the
standard real structure, $h=e^{-\phi}$ with $\phi(z)=\log(1+|z|^2)+b|z|^2/(1+|z|^2)$, $|b|<1$ ($b=0$ is Fubini–Study; positive curvature for
$|b|<1$). Monomials are orthogonal, so $s_d=\sum_k\xi_kz^k/\|z^k\|$ with $\|z^k\|^2$ computed by quadrature. Real zeros are counted by sign changes
on a grid of $\mathbb RP^1$ of angular mesh about $\pi/(60\sqrt d)$. Prediction (Corollary 14.1): $\mathbb EN_d/\sqrt d\to\pi^{-1}\operatorname{length}_{\mathbf g}(\mathbb RP^1)$.

Run 1 (`toric_cp1_out.txt`, 2000 samples): ratio $\mathbb EN_d/\text{prediction}$ at $d=64,256,1024$: $b=0$: $1.0040,\,0.9955,\,1.0025$;
$b=0.5$ ($\operatorname{length}_{\mathbf g}=3.0893$): $0.9951,\,0.9972,\,1.0012$; $b=-0.6$ ($3.0638$): $1.0080,\,1.0033,\,1.0029$. (Grid: $60\sqrt d+400$
points in the angle $\theta$ of $[\cos\theta:\sin\theta]\in\mathbb RP^1$.) `toric_cp1_out.txt` was written at 06:57 PT by an earlier version of
`toric_cp1.py`, which had no column `tail0.9` (8 columns); the script was then extended, at 07:07 PT, before run 2. For version 2, run 1 was
repeated with the current script and the same seed at 08:36 PT (`OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 nice -n 10 python3
toric_cp1.py 2000 0.0,0.5,-0.6 64,256,1024 toric_cp1_out_rerun.txt`, 9 s): `toric_cp1_out_rerun.txt` reproduces every column of
`toric_cp1_out.txt` exactly and adds `tail0.9`.

Run 2 (`toric_cp1_out2.txt`, 4000 samples, $b=\pm0.9$, $\operatorname{length}_{\mathbf g}=2.9305$ for both, 6.7% below the Fubini–Study value $\pi$):

| $b$ | $d$ | $\mathbb EN_d$ (empirical) | prediction | ratio | $\mathbb P\{N_d<0.8\,\mathbb EN_d\}$ |
|---|---|---|---|---|---|
| 0.9 | 64 | 7.538 | 7.463 | 1.0100 | 0.4030 |
| 0.9 | 256 | 14.935 | 14.925 | 1.0007 | 0.0853 |
| 0.9 | 1024 | 29.921 | 29.850 | 1.0024 | 0.0440 |
| 0.9 | 4096 | 59.739 | 59.700 | 1.0006 | 0.0125 |
| −0.9 | 64 | 7.510 | 7.463 | 1.0064 | 0.4075 |
| −0.9 | 256 | 14.991 | 14.925 | 1.0044 | 0.0762 |
| −0.9 | 1024 | 29.753 | 29.850 | 0.9967 | 0.0450 |
| −0.9 | 4096 | 59.716 | 59.700 | 1.0003 | 0.0115 |

The means match the metric-dependent constant $\pi^{-1}\operatorname{length}_{\mathbf g}$ to within sampling error (standard error of the ratio about
$0.004$ at $d=64$ and $0.0016$ at $d=4096$), and distinguish it from the Fubini–Study constant (off by 6.7%, about 40 standard errors at $d=4096$). The empirical lower tail at $\varepsilon=0.2$ decays from
$0.0853$ and $0.0762$ at $d=256$ to $0.0125$ and $0.0115$ at $d=4096$ ($b=0.9$ and $b=-0.9$), roughly like $e^{-0.04\sqrt d}$; the audit's
independent run gives $0.080$ and $0.0855$ at $d=256$ and $0.0150$ and $0.0152$ at $d=4096$, roughly $e^{-0.035\sqrt d}$ (`audit_hostile_A.md`,
§5.1). The value at $d=64$ is a parity artefact and not part of the decay: for even $d$ the count $N_d$ is even, and at $d=64$ the threshold
$0.8\,\mathbb EN_{64}$ ($0.8$ times the empirical mean: $6.03$ and $6.01$) lies just above $6$, so the event is $\{N_{64}\le6\}$, which contains the
value $6$, within one standard deviation of the mean; with the threshold just below $6$ the audit found $0.10$ instead of $0.41$ (its F6(b)).
For the same reason the columns `tail0.9` and `tail0.8` coincide at $d=64$ in every run: $0.9\,\mathbb EN_{64}$ also lies between $6$ and $8$.
This is consistent with Corollary 14.1 but, at these sizes, also with the Gaussian approximation; it is not evidence for the value of $c$.

**17.2 Sign of the even-degree covariance (§14.3).** `code_A/pitt_sign.py`, same toric family, $d\in\{8,16,32,64\}$, $b\in\{0,0.5,0.9,-0.9\}$, on a
$181\times721$ grid of pairs of points of $\mathbb RP^1$ (`pitt_sign_out.txt`). The minimum of the normalised covariance is either positive or
of size $<10^{-15}$ with $|K|/\sum|\text{terms}|<10^{-15}$ at the minimiser, i.e. zero up to rounding (for $b=0$ the exact minimum is $0$, attained at
orthogonal points). So no negative covariance was found for this family. This does not contradict Lemma 14.2, whose metrics depend on $d$ and are not
toric. The audit confirmed the absence of a negative covariance in 60-digit arithmetic (`audit_hostile_A.md`, §5.2): in real frames the
even-degree covariance is a positive factor times $P(xy)$ with $P(t)=\sum_kt^k/\|z^k\|^2$, and the minimum of $P(t)/\sum_k|t|^k/\|z^k\|^2$ over
$t<0$ is positive for every tested $b\ne0$ and $d\le64$. The margin decays like $e^{-cd}$: the smallest tested margin at $d=64$ is
$5.4\cdot10^{-39}$ ($b=0.5$; for example $6.8\cdot10^{-28}$ for $b=\pm0.9$), and at $d=32$ it is already $2.0\cdot10^{-20}$ for $b=0.5$, below
double-precision rounding. So, for the pairs of our double-precision scan, the 60-digit check is needed for $d=64$ and for $(b,d)=(0.5,32)$
($b=-0.6$ was tested only in 60 digits), and there the conclusion rests on the audit's computation. It plays no role in the proofs.
