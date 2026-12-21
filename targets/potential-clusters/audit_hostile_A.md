Curated by Paata Ivanisvili

# Hostile audit A — `targets/potential-clusters/constructor_A.md` (N092 reading (i) for a potential; N095(b))

Audited file: `targets/potential-clusters/constructor_A.md`, md5 at start `17b46b24549fd0278114219bb6195c23`, 1067 lines
(version stamp "2026-12-21 08:55 PT"); md5 at end: see the progress log (§7). Code audited: `targets/potential-clusters/code_A/`.
My code: `targets/potential-clusters/code_audit_A/` (`indep_checks.py` with output `indep_results.txt`; `indep_nodal.py` with
output `indep_nodal_results.txt`). Line numbers below refer to the audited version of `constructor_A.md`.

## Verdict

**VALID WITH FIXES.**

Every mathematical claim the constructor marks [proved] holds. That covers K1–K5 (§2), Theorem 1(a) (§3), Theorem 1(b) by
both proofs (§4 and Proposition 6.2), the nodal-domain count (§5), Remark 4.8 and Remarks 6.3–6.4. The stretch goal (c) is
correctly reported as failed. The conditional reduction C′ is sound at the level of detail given; I checked it only as a sketch.
The constructor's code reproduces its printed numbers digit for digit. My independent code shares no code with it, and it
confirms K1–K5 for two non-polynomial potentials, while the negative controls fail as they should. My own nodal counter
reproduces the published nodal means and shows the coupling of Proposition 6.1 at work: under it, a sample's nodal count
changes by about one component on average.

The required fixes F1–F9 are all textual:
- wrong NS16 section numbers;
- statements made for "$V\ne0$" that are false or empty for non-zero constant $V$;
- an unspecified class of derivatives and an undefined inverse in the proposed N092 text;
- "no lower-tail bound at any speed" claims that overlook arithmetic random waves and Sarnak–Wigman's convergence in
  probability for long windows;
- missing N095 bibitems and an Answer-box sentence with no insertion point;
- a clause in the proposed N092 Answer box that calls reading (i) open for perturbed metrics, although the law of large
  numbers is known for long windows and, in substance, for Zoll clusters;
- three misdescribed sources in §7;
- sheet texts written before item (19) of N095 reached both sheets at 09:49 PT; they must be rebased on the current sheets.

None of them affects a proof.

**Literature.**
- (a), the law of large numbers: new as far as we can tell as a written statement for non-constant $V$, but known in
  substance. It is NS16 Theorem 3 plus a kernel limit that also follows from the Weinstein–Guillemin averaging, exactly as
  Canzani–Galkowski–Keeler plus NS16 give the Zoll case, which the arXiv v1 of Canzani–Galkowski–Keeler states informally.
- (b), the exponential lower tail: new as far as we can tell. No new method; the constructor's own credit is right.

## 1. Per-claim table

Labels are those of the constructor's ledger (§0). "Numerics" refers to my independent runs (§5.2–5.3) unless it says
"rerun".

| claim | where | verdict | what I checked |
|---|---|---|---|
| K1 | Lemma 2.1 | VALID | Min–max gives $|\lambda_i(P_V)-\lambda_i(-\Delta)|\le v_\infty$ index by index, and $|k(k+1)-n(n+1)|\ge2n$ for $k\ne n$. So for $n>v_\infty$ exactly the $2n+1$ shifted copies of $n(n+1)$ lie in $I_n$, and every other eigenvalue is at distance $\ge2n-v_\infty$. Numerics: $2n+1$ of $2n+1$ in the window for the non-polynomial $W_1,W_2$, $n=10$–$40$; the spread is $\le 2v_\infty$. |
| K2 | Lemma 2.2 | VALID | For $\psi\in H^V_n$: $\|(-\Delta-n(n+1))\psi\|\le2v_\infty\|\psi\|$ and $|k(k+1)-n(n+1)|\ge2n$ off $H_n$, so $\|(1-\Pi_n)\Pi^V_n\|\le v_\infty/n$. For $\psi\in H_n$: $\|(P_V-n(n+1))\psi\|\le v_\infty\|\psi\|$ and the gap $2n-v_\infty$ of K1 give $\|(1-\Pi^V_n)\Pi_n\|\le v_\infty/(2n-v_\infty)\le v_\infty/n$. For projections of equal finite rank, $\|P-Q\|$ is the maximum of the two. Numerics: $n\|\Pi^V_n-\Pi_n\|=1.47,1.53,1.55,1.57$ ($W_1$, $v_\infty=4.98$) and $0.78,0.79,0.79,0.79$ ($W_2$, $v_\infty=6.00$); $0$ to $10^{-13}$ for constant $V$. |
| K3 | Lemmas 2.3–2.4 | VALID | The Laplace–Fourier coefficients of $V$ decay faster than any power (via $(-\Delta)^sV$). A product of harmonics of degrees $\ell$ and $l$ lies in degrees $|l-\ell|,\dots,l+\ell$. Projecting $(P_V-\mu)\psi=0$ to degree $k$ gives $(k(k+1)-\mu)\Pi_k\psi=-\Pi_k(V\psi)$ with $|k(k+1)-\mu|\gtrsim n|k-n|$. The bootstrap on $M$ gains $(1+|k-n|)^{-1}$ per step with constants depending on $M$ and $V$ only. Numerics: $n\|\Pi_{n+o}\Pi^V_n\|$ is flat in $n$ for every $o\in[-4,4]$ for $W_1,W_2$ (e.g. $W_1$, $o=-4$: $0.0335,0.0347,0.0350,0.0352$). For polynomial $V$, the rerun of the constructor's code shows the exact banding. |
| K4 | Prop. 2.5 | VALID | I took the degree expansion of $\Pi^V_n-\Pi_n$ and bounded the blocks with K2–K3. The $(n,n)$ block is $\Pi_n(\Pi^V_n-I)\Pi_n$, of norm $\|(1-\Pi^V_n)\Pi_n\|^2\le v_\infty^2/n^2$. Blocks with one index $n$ are $\le C_Mn^{-1}(1+|k-n|)^{-M}$, and blocks with both indices off $n$ are $\le C_Mn^{-2}(1+|k-n|)^{-M}(1+|l-n|)^{-M}$. Each block is paired with $\sup_x\|W_x\Pi_k(x,\cdot)\|\le C(k+1)^{1/2+|W|}$. Summing gives $O(n^{|W|+|W'|})$; the rotation-field words and the projection-chart derivatives are equivalent by Lemma 1.1. Numerics: $\sup|\Pi^V_n-\Pi_n|=0.45,0.44,0.45,0.43$ ($W_1$) and $0.136$–$0.133$ ($W_2$), attained near antipodal pairs. The first and second rotation derivatives, divided by $n$ and $n^2$, are flat. The controls grow linearly (RAND $3.0\to9.9$, DEG+1 $3.5\to13.0$). |
| K5 | Props. 2.6–2.7, Rem. 2.8 | VALID | I rederived $P_n(p\cdot q)={}_2F_1(-n,n+1;1;|p-q|^2/4)=F_n(n^2|p-q|^2)$ with $F_n(s)=\sum_m(-1)^m\gamma_{n,m}(s/4)^m/(m!)^2$ and $\gamma_{n,m}=(1+\frac1n)^m\prod_{j<m}(1-\frac{j(j+1)}{n(n+1)})$, compared it with the $J_0(\sqrt s)$ series (rate $O(1/n)$ in $C^r$ on compacts), and checked that the chain rule in the projection charts is uniform in base point and frame. The first-order term $n^{-1}sF_\infty'(s)$ of Remark 2.8 is the effect of scaling by $n$ instead of $\sqrt{n(n+1)}$. Numerics: $n\sup|k_n-J_0|$ over $|u|,|v|\le5$ is $4.18,2.80,2.13,1.94$ ($W_1$) against $3.97,2.52,1.97,1.82$ for constant $V$, which is the pure rescaling term, and grows like $n$ for RAND. See R1 for DEG+1. |
| A | §3, Thm 1(a) | VALID; citations F1 | Checked against NS16 §1.2 (Definitions 1–5: normalisation §1.2.1, local limits §1.2.2 with the spectral measure of $J_0$ satisfying ($\rho1$)–($\rho4$), uniform smoothness §1.2.3, non-degeneracy §1.2.4, controllability §1.2.5, tameness §1.2.6), §1.4 (Definitions 6–7, Theorem 3) and §1.4.1 (verifying tameness in a $C^2$ atlas). NS16 §2 itself says uniform convergence of $K_{x,L}$ with derivatives on compacts gives smoothness and non-degeneracy, which is what Prop. 3.3 does. The constant: Theorem 3 gives $\int\bar\nu=4\pi\nu_{\rm RPW}$ for every $V$, and $V=0$ with \cite[Theorem~1.1]{NS09} identifies it as $a$. |
| B | §4, Thm 1(b) | VALID | The deterministic Lemmas 2(i)(ii), 3, 4 and 5 of `trig-lower-tail/blind_reconstruction_A.md` (VERIFIED) are quoted as stated there. Lemmas 2–4 use only one bounded square and a $C^1$ function on it, and Lemma 5 uses only the two listed properties of the limit field, which the random plane wave has; so they apply in a chart. Lemma 4.1 (transfer to a cell: distinct stable sets give distinct components of $Z(f+h)$ on $\mathbb S^2$) is correct. Tightness (Lemma 4.3) uses $\mathbb E|\partial^\gamma G|^2=\partial^\gamma_u\partial^\gamma_v r$. In Theorem 4.6 the parameter chain ($\delta=\varepsilon/8$, $T$, $M$, $\mu$, reverse Markov with $p_0=\delta T^2/M$, Lipschitz constant from PP, isoperimetry) gives constants depending on $\varepsilon,V$ only. In Lemma 4.2 the cells laid out along latitude bands are pairwise disjoint, and $\#J\ge(1-\delta/\nu)4\pi n^2/T^2$. |
| PP | Lemma 4.4 | VALID | Sobolev on chart squares of side $s\ge1/n$ with scaled norms, $\|\Delta u\|\le(n(n+1)+2v_\infty)\|u\|$ on $H^V_n$, and bounded overlap of the doubled squares. |
| D | §5 | VALID | The 1-jet map is onto for $n\ge n_R$ (from K4 at the diagonal), so $0$ is a.s. a regular value by parametric transversality, and Alexander duality on $\mathbb S^2$ gives $N+1$ domains. |
| W | Rem. 4.8 | VALID (not proposed for the sheets) | Same proof with $\dim=(w+1)(2n+w+1)$. It overlaps with the unverified Corollary 12.3 of `targets/bandlimited-lower-tail/` (§4.6). |
| CPL | Prop. 6.1 | VALID | Polar decomposition: $T=\Pi_n|_{H^V_n}$, $TT^*=\Sigma_0=\Pi_n\Pi^V_n\Pi_n|_{H_n}$, and $U=\Sigma_0^{-1/2}T$ is unitary onto $H_n$. Also $\|\Sigma_0-I\|=\|(1-\Pi^V_n)\Pi_n\|^2\le v_\infty^2/n^2$. Then $h=(1-\Pi_n)f+(I-\Sigma_0^{-1/2})\Pi_nf$, and the sup bounds follow from K3 and the $L^2\to L^\infty$ bounds for $H_k$. Numerics (§5.3): with the same Gaussian vector, $\sqrt n\,\sup|f^V_n-\eta|/\sigma_n$ stays bounded and slowly decreases for $n=10$–$40$ and four potentials, and $1-s_{\min}(\Pi_n|_{H^V_n})$ is about $1/n^2$ for $V_1$. |
| B2 | Prop. 6.2 | VALID | I read NS09 §4.1–4.4 (arXiv:0706.2409). The perturbation enters only through $\sup|g|<\alpha$ on the disks where the stability claim of §4.3 and its corollary are applied; they need $|F|\ge\mu$ or $|\nabla F|\ge\nu$ for the base function and only $|G|<\mu$ for the perturbation. The $L^2$ hypothesis of Lemma 4.1 is used only to bound the number of bad disks, and there are none when $\sup|g|<\alpha$ everywhere. So the proof applies verbatim to continuous perturbations that are small in sup norm. |
| C | §6.2 | correctly reported FAILED | NS09's upper half needs Claims 2.3 (nodal length) and 2.4 (Faber–Krahn area) for the base function, and R64 plus the numerics show that 2.4 fails on $H^V_n$. NS09 §6 (sharpness) uses the same claims, so the optimality of speed $n$ is also open for non-constant $V$ (Remark 6.5 is right). |
| C′ | §6.3 | plausible; checked as a sketch only | (L) and (S) remove the two uses of Claims 2.3–2.4, and the rest of the NS09 upper half is Lévy concentration on the coefficient sphere. I did not check every constant. |
| R63 | Rem. 6.3 | VALID | I checked each step of the probabilistic proof. The heat-kernel bound $p_t\le C_1/t$ ($t\le1$) gives $\sup_y\mathbb E_y\tau_\Omega\le4C_1\,\mathrm{Area}(\Omega)$ by the Markov property. Khasminskii's lemma gives $\sup_y\mathbb E_ye^{\lambda\tau_\Omega}\le2$ when $\mathrm{Area}\le1/(8C_1\lambda)$. Optional stopping for the martingale $e^{\lambda t}\eta(B_t)$ (generator $\Delta$) is justified by that exponential moment. On $\partial\Omega$, $|\eta|=|h|\le\tau$. |
| R64 | Rem. 6.4 | VALID (implication); wording F2 | The construction $f_s=f_0-s\psi$ is correct. The hypothesis is numerical; my rerun of `jet_rank.py` is identical to §10 item 7. "Impossible for $V=0$" is true, but the contrast with "$V\ne0$" elsewhere is wrong for constant $V$ (F2). |
| NUM | §10 | REPRODUCED | Rerun (§5.1): the self-checks pass; the Galerkin tables G1–G4 match `code_A/results.txt` and the 2-jet output matches `code_A/jet_rank.txt` in every numerical entry; the reduced nodal run agrees with the published means. My own nodal counter (§5.3) agrees with the published means for $V_0,V_1,V_2$ within 2 standard errors. |
| LIT | §7 | VALID WITH FIXES (F2, F4, F6) | §4 below. |

## 2. Required fixes

All are minor. The old text is quoted from the audited version, and each replacement is exact.

**F1 (NS16 section numbers).** In arXiv:1507.02017, Theorem 3 is in §1.4 ("The manifold version of Theorem 2"), normalisation
is §1.2.1, and the quoted remark is at the end of the introductory paragraph of §2 ("Examples").
- Line 44: "Theorem 1 (§1.1) and Theorem 3 (§1.5), quoted in §3.1;" becomes "Theorem 1 (§1.1) and Theorem 3 (§1.4), quoted in
  §3.1;".
- Line 305: "**NS16 Theorem 3** (§1.5):" becomes "**NS16 Theorem 3** (§1.4):".
- Line 284: "(NS16 §1.2.2: if $K(x,x)>0$" becomes "(NS16 §1.2.1: if $K(x,x)>0$".
- Line 732: "its closing remark in §2 is that" becomes "the introductory paragraph of its §2 (Examples) ends with the statement
  that".

**F2 (constant potentials).** For constant $V=c$, $H^V_n=H_n$ and $f^V_n$ is the Gaussian spherical harmonic. So every
contrast drawn with "$V\ne0$" should be drawn with "non-constant $V$". I checked that $H^V_n\ne H_n$ for every $n>v_\infty$
when $V$ is non-constant: $VH_n\subseteq H_n$ forces $\nabla V\equiv0$, by surjectivity of the 1-jet map of $H_n$.
- Line 38 (R64): "(impossible for $V=0$)" becomes "(impossible for constant $V$)".
- Line 40 (LIT): "not in print for any potential" becomes "not in print for any non-constant potential".
- Line 716: "for clusters of $-\Delta+V$ with $V\ne0$, on any manifold" becomes "for clusters of $-\Delta+V$ with $V$
  non-constant, on any manifold".
- Lines 700 and 708 (Remark 6.5): "open for $V\ne0$" and "optimal for $V\ne0$" become "open for non-constant $V$" and
  "optimal for non-constant $V$".
- Sheet text, lines 906–907: "(numerically, cluster spaces with $V\ne0$ contain functions with arbitrarily small nodal
  domains)" becomes "(for two non-constant polynomial potentials, the cluster spaces computed numerically contain functions
  with nodal domains of arbitrarily small area; for constant $V$ the cluster space is $H_n$)".
- Sheet text, line 925: "The law of large numbers is not stated in the literature for any potential." becomes "The law of
  large numbers is not stated in the literature for any non-constant potential, as far as we can tell."
- Sheet text, lines 968–969: "For $V=0$ this is the lower half of \cite[Theorem~1.1]{NS09}; for $V\ne0$ the ensemble is not an
  eigenfunction ensemble of the Laplacian." becomes "For constant $V$ the cluster is the space of spherical harmonics of
  degree $n$ and this is the lower half of \cite[Theorem~1.1]{NS09}; for non-constant $V$ the ensemble does not consist of
  Laplace eigenfunctions."
- Sheet text, lines 953–954 (N095 Answer): replace the proposed fragment "the same lower tail holds, at speed $n$, ... (claimed,
  audit pending);" with a complete sentence at a stated insertion point. The fragment as proposed starts in lower case, ends
  with a semicolon and has no insertion point in the box. On the current sheet (F9) the sentence is "So do the single
  eigenvalue clusters of $-\Delta+V$ on the round $\mathbb S^2$, for every smooth real $V$ (speed $n$).", at the end of the
  Answer quote (line 144 as of commit 2bfe4313), right after the band-limited sentence of item (19) (§6.2). The status
  label belongs to the item, not the Answer.

**F3 (precision in the proposed N092 items).**
- Lines 895–897: "every derivative of total order $s$, at most $r$ in each variable, of the kernel
  $\Pi^V_n(x,y)-\Pi_n(x,y)$ is bounded by $C_rn^s$ on $\mathbb S^2\times\mathbb S^2$ (a relative error $O(1/n)$)" becomes
  "$|W_xW'_y(\Pi^V_n-\Pi_n)(x,y)|\le C_r\,n^{|W|+|W'|}$ on $\mathbb S^2\times\mathbb S^2$ for all words $W,W'$ of length at
  most $r$ in the three rotation vector fields of $\mathbb S^2$, acting on $x$ and on $y$ (the same derivatives of
  $\Pi_n(x,y)$ have size $n^{1+|W|+|W'|}$, so this is a relative error $O(1/n)$)". "Derivative" on $\mathbb S^2$ needs a
  frame. The proved statement (K4) is for rotation-field words; coordinate derivatives in arbitrary charts would need the
  chart to be fixed.
- Line 920: "Second proof: $(\Pi_n\Pi^V_n\Pi_n)^{-1/2}\Pi_n$ maps $H^V_n$ unitarily onto $H_n$." becomes "Second proof: with
  $\Sigma=\Pi_n\Pi^V_n\Pi_n|_{H_n}$, which is invertible since $\|\Sigma-I\|\le\|V\|_\infty^2/n^2$, the map $\Sigma^{-1/2}\Pi_n$
  sends $H^V_n$ unitarily onto $H_n$." The operator $\Pi_n\Pi^V_n\Pi_n$ on $L^2$ vanishes on $H_n^\perp$ and has no inverse
  square root.

**F4 ("no lower-tail bound at any speed").** Sarnak–Wigman (CPAM 2019) prove convergence in probability of the normalised
count for windows of growing width on every metric, so a lower-tail bound with no rate is known for perturbed metrics.
Arithmetic random waves on flat tori are eigenspace ensembles other than spherical harmonics with exponential concentration
(Rozenshein, IMRN 2017, already in the N095 bibliography as `Roz`). Within this repository:
- item (13) of N095 gives the lower tail for band-limited (ball-cutoff) ensembles of flat tori;
- item (19) of N095, on both sheets since 09:49 PT (F9), gives it for band-limited ensembles and windows of growing width on
  every closed manifold, with every potential.

Changes:
- Lines 929–930 (N092 credit) and 990–991 (N095 credit): "no lower-tail bound at any speed was known for any perturbation of
  the round sphere" and "no lower-tail bound at any speed was found for a cluster ensemble other than spherical harmonics, or
  for any perturbation of the round sphere" are wrong for the reasons above. They are also inconsistent with item (19), which
  covers perturbations of the round sphere. Replace both credit paragraphs with those of §6.1 and §6.2, which say "for single
  clusters, with a rate" and set the result against item (19).
- Lines 737–740: "No lower-tail bound for nodal counts, at any speed (exponential, stretched-exponential or polynomial), was
  found for any cluster ensemble other than exact spherical harmonics, for any Zoll or band-limited ensemble on a non-round
  metric, or for any potential." becomes "No published lower-tail bound for nodal counts with a rate (exponential,
  stretched-exponential or polynomial) was found for the eigenvalue clusters of any operator other than the Laplacians of the
  round sphere and of flat tori (spherical harmonics; arithmetic random waves, Rozenshein), for any Zoll or band-limited
  ensemble on a non-round metric (items (13) and (19) of N095, for flat tori and for windows of growing width on every
  metric, are this repository's), or for any non-constant potential; for windows of growing width on any metric only
  convergence in probability is published (Sarnak–Wigman)."

**F5 (N095 bibliography).** The proposed N095 credit cites `Wei77` and `Gui81`, but §9.2 adds no bibitems, and the N095
bibliography does not contain them, so the citations would be undefined. Add to the N095 bibliography the two bibitems
`Wei77` and `Gui81` exactly as in §6.1 below. The data were checked against the DOI registry: Duke Math. J. 44 (1977), no. 4,
883–892; Adv. Math. 42 (1981), no. 3, 248–282.

**F6 (descriptions of sources in §7).**
- Line 718: "Weinstein (Duke Math. J. 44 (1977), Theorem 1.2)" becomes "Weinstein (Duke Math. J. 44 (1977); the theorem number
  was not checked)". Neither the constructor's helper (line 814) nor I could read the paper; the publisher page refuses
  automated access.
- Lines 759–760: "They mention $-\Delta+V$ only through the clustering phenomenon (citing Weinstein 1977)." becomes "They do
  not mention $-\Delta+V$; Weinstein (1977) appears only among their references for the clustering of Zoll spectra." I read
  the source of arXiv:2211.09644v2: there is no Schrödinger operator in it.
- Lines 763–764: "Pérez-Esteva–Uribe–Villegas-Blas, arXiv:2412.16652 (2024): band asymptotics for $-\Delta+V$ on spheres and
  Zoll manifolds; purely spectral." becomes "Pérez-Esteva–Uribe–Villegas-Blas, arXiv:2412.16652 (2024): band invariants of the
  Dirichlet-to-Neumann operator of a Schrödinger operator $-\Delta+q$ in the unit ball of $\mathbb R^3$ (an operator on
  $\mathbb S^2$); purely spectral." I read its source; it is not about $-\Delta+V$ on spheres or Zoll manifolds.
- Line 815: "its Lemma 1 is also stated as Theorem 3.1 of arXiv:2412.16652" becomes "its Lemma 1 is restated, for the
  Dirichlet-to-Neumann operator, as Theorem 3.1 of arXiv:2412.16652 (whose §1.3.1 attributes it to [G], Lemma 1, Section 1)".

**F7 (proposed N092 Answer box, lines 884–887).** "The upper tail, reading (ii) and the perturbed-metric version remain
open." says that reading (i) is open for perturbed metrics. That is wrong for the law of large numbers in two cases:
- Long windows on every metric: Sarnak–Wigman, already recorded in the sheet's Previous results.
- Single clusters of every Zoll metric on $\mathbb S^2$, a class of non-round perturbations: known in substance.
  - Canzani–Galkowski–Keeler, Theorem 2 and Corollary 1.2, give the cluster-kernel limit with all derivatives, locally
    uniformly, at every point where their loop-set condition holds.
  - It holds with $N=1$ at every point of an $SC_T$ manifold, and every Zoll metric on $\mathbb S^2$ is $SC_T$ (Gromoll–Grove,
    quoted in their §1). I checked both statements in the source of arXiv:2211.09644v2.
  - NS16 Theorem 3 then gives the law of large numbers. CGK say so after their (1.17) in v2 and more explicitly in v1.

Since item (19) of N095 (F9) covers windows of growing width on every metric, what remains open for metrics is any lower-tail
bound with a rate for windows of bounded width, in particular for single clusters. The constructor's Answer box is
superseded by the merged quote of §6.1 (F9). The merged quote replaces the clause with "For windows of bounded width on
perturbed metrics no lower-tail bound with a rate is known, and the law of large numbers is known in substance for the clusters
of Zoll metrics \cite{CGK25} and indicated for unit windows on generic metrics \cite{CH20}; the upper tail and reading (ii)
remain open." It also says "on the round sphere" wherever the clusters of $-\Delta+V$ appear.

No other phrase of the file needs to go for this reason. The phrases "for any Zoll or band-limited ensemble on a non-round
metric" (line 739) and "for any perturbation of the round sphere" (lines 930, 991) concern the lower tail only, and F4
rewords them. The file never claims the law of large numbers for a non-round metric.

**F9 (rebase the sheet texts of §9).** At 09:49 PT, during this audit, item (19) of N095 (`targets/bandlimited-lower-tail/`,
now VERIFIED) reached both sheets.
- N092: the header (lines 36–37) and the section *Our progress* (lines 117–141) now carry the verified partial result for
  windows of growing width, with every potential. The quote ends "while windows of bounded width, in particular single
  clusters, and the upper tail remain open."
- N095: the Answer quote now ends with the band-limited sentence of (19). At 09:56 PT commit 2bfe4313 also added item (20)
  (long-range fields). As of that commit:
  - the band-limited sentence is on line 144;
  - items (19) and (20) are the last items (lines 341–381);
  - the *Still open* paragraph lists "windows of bounded width $\eta=O(1)$, including single eigenvalue clusters" (lines
    730–731).

The constructor's §9 replaces "No progress yet." on N092 and inserts after item (15) and at old line numbers on N095. As
written, it would overwrite the verified (19) text and contradict it. §6 below gives the rebased text, which:
- merges the two results in the N092 quote;
- adds the cluster items after the windows text on N092 and after item (20) on N095;
- in both credits, explains why (19) does not reach single clusters: its only kernel input, the pointwise Weyl law at order
  zero, gives no local limit for windows of bounded width;
- amends the N095 *Still open* clause on single clusters.

The two results are complementary and neither contains the other. Remark 4.8 (round sphere, unions of $w+1$ consecutive
clusters, $w\to\infty$, $w=o(n)$) is a special case of (19), so it should stay off the sheets.

**F8 (credit wording, lines 932–933 and 995).** "The first proof is a second, independent route through
\cite[Theorem~1]{NS16} and Gaussian isoperimetry." is self-contradictory. Replace it with "The proof via stable counts is an
independent second route, through \cite[Theorem~1]{NS16} and Gaussian isoperimetry." In the N095 credit (line 995), "The first
proof is an independent route" becomes "The proof via stable counts is an independent route". On the sheets there is no
"first" proof; the sheet's proof in brief presents the stable-count proof first and calls the coupling proof "second".

## 3. Optional remarks

- **R1 (the local limit alone is not enough).** My negative control DEG+1 (the degree-$(n+1)$ harmonics standing in for the
  cluster) passes the local-limit test K5 at rate $O(1/n)$ ($n\sup|k-J_0|=5.2,5.6,4.9,4.5$) but fails K2 and K4 by a factor
  $n$. The global comparison K4 is what the coupling, Proposition 6.2 and the identification of the constant use. The sheet
  item states both, which is right. A future version of the sheet should not shorten it to the local limit.
- **R2 (optimality of speed $n$).** I read NS09 §6. The lower bound $e^{-Cn}$ there uses Claims 2.3–2.4 for the perturbed
  function, so Remark 6.5 is right that optimality is open for non-constant $V$. I put this in the proposed N095 Still open
  list (§6.2).
- **R3 (the long-components input (L)).** For real-analytic $V$, a deterministic bound $O(n)$ for the nodal length of
  functions in $H^V_n$ may follow from the Donnelly–Fefferman/Jerison–Lebeau argument for sums of eigenfunctions in a window
  of width $O(1)$ of an analytic elliptic operator. That would settle (L) of (ML) for analytic $V$. Not checked; speculative.
- **R4 (2-jet numerics).** For $V_1$ (degree 2) the ratio $s_6/s_1$ falls to $3\cdot10^{-11}$ at $n=40$, about 30 times the
  observed accuracy. The size is explained by §10's tensor-operator remark: at leading order the defect functional
  $f\mapsto V(p)f(p)-((P_V-n(n+1))f)(p)$ lies in the 2-jet span for potentials of degree $\le2$. Rank is all Remark 6.4
  needs, but the claim "onto at all tested triples" rests on this margin for $V_1$. The non-polynomial $V_2$ has
  $s_6/s_1\sim10^{-4}$ and is the convincing case.
- **R5 (bibitems).** The proposed bibitems lack issue numbers, while the sheets' other entries have them. §6 gives them.
- **R6 (control BIG).** For $V=60x_3$ ($v_\infty=60$) the hypothesis $n>v_\infty$ of K1 fails for all tested $n$, yet the
  window holds exactly $2n+1$ eigenvalues from $n=10$ on. Presumably this is because $\Pi_nx_3\Pi_n=0$, so there is no
  first-order shift. $n\|\Pi^V_n-\Pi_n\|$ saturates near $20$ only for $n\gtrsim30$. The hypothesis is sufficient, not
  necessary, and the constants of K2–K4 depend on $V$, as stated. No change needed.
- **R7 (NS16 §1.6.3 paraphrase).** NS16 write "We were unable to prove the exponential concentration for other ensembles
  considered here. The difficulty is caused by the small components, which do not exist when $f_L$ is an eigenfunction of the
  Laplacian." The proposed "could not be proved beyond eigenfunction ensembles" slightly generalises "other ensembles
  considered here". The LaTeX in §6.2 quotes it more closely.
- **R8 (existing N092 Previous results).** When an item goes onto the N092 sheet, three existing sentences become outdated
  or incomplete:
  - "but not for single clusters, potentials or with exponential concentration" (lines 75–76, sheet as of commit 57695e1f).
    Zoll clusters are known in substance (F7). Windows of growing width with potentials and an exponential lower tail
    (item (19)), and the clusters of $-\Delta+V$, would be in *Our progress*.
  - The bullet on short windows (lines 90–106) never mentions CGK25. Suggested addition after "...state no theorem.":
    "For the clusters of a Zoll metric, \cite[Theorem~2 and Corollary~1.2]{CGK25} give the random plane wave as local limit,
    locally uniformly with all derivatives (every Zoll metric on $\mathbb S^2$ satisfies their condition with $N=1$), so
    \cite[Theorem~3]{NS16} gives the law of large numbers in mean; \cite{CGK25} say so in words after their (1.17)."
  - "No exponential, or even $o(\lambda^{-1})$, lower-tail bound is known for any window ensemble on a surface"
    (lines 100–101).
    Read literally, this overlooks the exact eigenspaces of flat tori (arithmetic random waves, Rozenshein, IMRN 2017). It
    should say "beyond exact eigenspaces (spherical harmonics, arithmetic random waves on flat tori)".
  
  These are the coordinator's sheet sentences, not the constructor's, so this remark is optional.

## 4. Literature and credit

### 4.1 Sources read (full texts downloaded to `/tmp` only)
- NS16, arXiv:1507.02017 (source):
  - §1.1–§1.4 in full (Theorems 1–3, Definitions 1–8), §1.6.3, and the introduction of §2.
  - Theorem 3 is the manifold version of Theorem 2, under tameness in an atlas (Definition 6) and a volume compatible with
    the smooth structure (Definition 7).
  - Its part (i), with $\phi\equiv1$ on the compact $X$, gives $\mathbb E|N(f_L)/L^m-n_\infty(X)|\to0$, and parts (ii)–(iii)
    identify $n_\infty$ chart by chart. That is how §3 uses it.
  - Theorem 1, for the stable-count step, is as quoted in §4.
- NS09, arXiv:0706.2409 (source): Theorem 1.1, §2 (Claims 2.3, 2.4), §4.1–§4.4 (Lemma 4.1 and its proof), §6. Readings as
  in the table (B2, C, R2).
- `targets/trig-lower-tail/blind_reconstruction_A.md` and its `AUDIT.md` (coordinator verdict VERIFIED):
  - The lemmas the constructor quotes are stated there as quoted: Lemma 2(i)(ii) persistence, Lemma 3 lower semicontinuity,
    Lemma 4 recovery, Lemma 5 no critical zeros.
  - Lemmas 2–4 use only one bounded square; Lemma 5 uses only the $C^{1+\alpha}$ regularity ($\alpha>2/3$ for $m=2$) and the
    density of $(F(0),\nabla F(0))$.
- Canzani–Galkowski–Keeler, arXiv:2211.09644:
  - v2 source and v1 text. Theorem 2 and Corollary 1.2 give the cluster-kernel limit for Zoll Laplacians.
  - The v1 text contains "Corollary 1.2 shows that Zoll manifolds have translation invariant local limits and hence that the
    corresponding results about statistics of nodal sets and critical points extend to the case of Zoll manifolds". The v2
    text does not; it keeps only the remark "in the language of Nazarov–Sodin...".
  - Neither version mentions $-\Delta+V$.
- Pérez-Esteva–Uribe–Villegas-Blas, arXiv:2412.16652 (source):
  - Dirichlet-to-Neumann operators of $-\Delta+q$ in the ball. Its Theorem 3.1 restates Guillemin's Lemma 1 in that setting.
  - Its §1.3.1 summarises the Weinstein–Guillemin averaging: conjugation to $\Lambda_0+Q$ with $[Q,\Delta]=0$.
- Zelditch, arXiv:0803.4334 (source): as the constructor describes. Zoll random waves via clusters; only on-diagonal
  asymptotics (Proposition 2.3); the Bessel limit anticipated, not proved; no potentials.
- DOI registry metadata for Weinstein 1977, Guillemin 1981 and CGK25. The bibliographic data used in §6 were checked there.
- `catalog/recheck/second_check_N092.md`. Its link checks agree with the above; it records reading (i) as plausibly known for
  generic metrics, without potentials.

**Not checked (inaccessible):** Weinstein 1977 itself (so the theorem number), Guillemin 1978 and 1981 themselves (so "Lemma 1"
rests on the restatement in arXiv:2412.16652), Uribe 1985, Colin de Verdière 1979, Widom 1979. These matter only for the
alternative derivation of the kernel limit and of the coupling, which the constructor's proofs do not use.

### 4.2 Searches for prior statements of (a) or (b)
- **arXiv API.** 28 queries on 2026-12-21: 16 full-text-field queries (`all:`) and 12 abstract queries (`abs:`).
  - The queries combined "nodal domains" / "nodal components" / "random waves" / "random spherical harmonics" /
    "spectral projector" with "Schrodinger" / "potential" / "eigenvalue clusters" / "spectral clusters" / "Zoll" /
    "perturbation" / "exponential concentration" / "lower tail" / "lower concentration" / "band invariants" /
    "Nazarov-Sodin constant" / "translation invariant local limits", and the phrase "Laplacian plus a potential".
  - They returned 33 hits in total; most queries returned none.
  - The relevant ones are NS09, Rozenshein (arXiv:1604.00638), Lakshmi Priya (arXiv:2012.10302), the two papers on the
    Nazarov–Sodin constant (arXiv:1406.7449, 1707.00766), Beliaev–McAuley–Muirhead (arXiv:1807.10209), CGK25 and
    arXiv:2412.16652. None states (a) or (b).
- **Citation lists from a citation-graph database** (number of citing records returned):
  - NS09: 234; NS16: 178; Sarnak–Wigman 2019: 103; Zelditch 2009: 82; Lakshmi Priya 2020: 7; Weinstein 1977: 233.
  - I screened the titles with a keyword filter (potential, Schrödinger, Zoll, cluster, perturb, concentration, lower,
    deviation, tail, Hermite, oscillator, band) and looked at every match.
  - Of the 233 works citing Weinstein, only six titles mention waves or randomness: damped waves, wave equations on
    spacetimes, a Schrödinger system on Zoll manifolds. None concerns random waves or nodal counts.
  - CGK25 is not indexed there (0 records). The Canzani–Hanin 2015 lookup was rate-limited and not obtained.
- **OpenAlex.** The citation-filter endpoint answered with authorisation/rate-limit errors for this network, so it gave no
  result.
- **Web search.** Three searches, on nodal domains of random clusters for a potential on the sphere, on Zoll random waves and
  nodal sets, and on concentration of nodal counts. They returned only papers already listed.

Found, relevant but not prior statements of (a) or (b):
- Sarnak–Wigman CPAM 2019: long windows on any metric, convergence in probability, no rate.
- Canzani–Hanin 2015/2018/2020: windows $(\lambda,\lambda+1]$ at non-self-focal points, which excludes the round sphere and
  Zoll surfaces.
- CGK25: Zoll Laplacian clusters, kernel limit, nodal consequences only informally, in v1.
- Lakshmi Priya, arXiv:2012.10302 (2020; 2026 version): exponential concentration of the nodal component count for
  Gaussian Laplace eigenfunctions, all of them eigenfunction ensembles of a Laplacian.
- Rozenshein, arXiv:1604.00638 (IMRN 2017): arithmetic random waves.
- Among the works citing NS09, the one-dimensional concentration results are not about clusters of $-\Delta+V$ or perturbed
  spheres: zeros of stationary processes (2017), random trigonometric polynomials (2019), real roots of random polynomials
  (2024/25). Neither are concentration of intersections of eigenfunctions on flat tori (2020), the expected nodal length for
  the isotropic harmonic oscillator (2013), or deterministic nodal-domain bounds (2016).
- No work in any of the lists treats nodal statistics for $-\Delta+V$ with $V$ non-constant.

### 4.3 Conclusions
- **(a) Law of large numbers.**
  - New as far as we can tell as a written statement for non-constant $V$; for constant $V$ it is NS09.
  - Known in substance: NS16 Theorem 3 applies as soon as the rescaled cluster kernel converges in $C^2$, uniformly on the
    sphere. That convergence is folklore from the Weinstein–Guillemin averaging, though not written out anywhere I
    could find.
  - The proposed credit ("not stated in the literature ... It follows from \cite[Theorem~3]{NS16} once the kernel comparison
    is known ...") is right, after F2.
  - The elementary proof of the kernel comparison with the rate $O(1/n)$ is a genuine, modest contribution of the write-up.
- **(b) Exponential lower tail.**
  - NEW AS FAR AS WE CAN TELL; the searches are above.
  - No new method: it is the NS09 lower half, run either through stable counts and isoperimetry as in N095 (13), or through
    the coupling plus the proof of NS09 Lemma 4.1.
  - I agree with the constructor's credit. The only additions are F4 (with a rate; arithmetic random waves) and F8.
  - Item (19) of N095 (this repository, verified during this audit) does not contain (b), because it needs windows of growing
    width (F9).
- **Zoll metrics** (the non-round metrics on the single-cluster side).
  - The law of large numbers for the clusters of every Zoll metric on $\mathbb S^2$ (no potential) is known in substance:
    CGK25 Theorem 2 and Corollary 1.2 (all derivatives, locally uniformly; $N=1$ at every point of an $SC_T$ manifold, and
    every Zoll metric on $\mathbb S^2$ is $SC_T$ by Gromoll–Grove), followed by NS16 Theorem 3.
  - CGK say this after their (1.17) (v2) and more explicitly in v1. This confirms the coordinator's note.
  - No lower tail with a rate is known for Zoll clusters.
  - The present file does not treat Zoll metrics, rightly claims nothing for them, and its credit cites CGK25. My §6.1 credit
    states the Zoll law of large numbers explicitly.
- **Single-cluster ensembles other than spherical harmonics with any lower-tail bound with a rate:** none in print except
  arithmetic random waves (exact eigenspaces).

### 4.4 Credit for N092 and N095
- N092: reading (i) for a potential is a partial result. The law of large numbers is known in substance, the lower tail is
  new as far as we can tell, and no new method is claimed. The sheet's existing assessment of reading (i) for metrics
  ("plausibly known but not written up") is not affected. Since 09:49 PT, N092 also carries the verified windows result
  (item (19) of N095), and the two partial results are complementary (F9).
- N095(b): the item is a new ensemble outside Laplace eigenfunctions with the lower tail at the natural speed $n=\sqrt\lambda$
  (the dimension is $2n+1$). The upper tail and the optimality of the speed stay open.

### 4.5 Bibliographic data checked
- Wei77: A. Weinstein, Asymptotics of eigenvalue clusters for the Laplacian plus a potential, Duke Math. J. 44 (1977), no. 4,
  883–892, doi:10.1215/S0012-7094-77-04442-8.
- Gui81: V. Guillemin, Band asymptotics in two dimensions, Adv. Math. 42 (1981), no. 3, 248–282,
  doi:10.1016/0001-8708(81)90042-6.
- CGK25: Y. Canzani, J. Galkowski, B. Keeler, Asymptotics for the spectral function on Zoll manifolds, J. Spectr. Theory 15
  (2025), no. 3, 995–1044, doi:10.4171/JST/552, arXiv:2211.09644.

### 4.6 Overlap with `targets/bandlimited-lower-tail/`
- That target's Corollary 12.3 covers windows $[T-\eta,T]$ with $\eta\to\infty$, $\eta=o(T)$, on $(\mathbb S^2,g)$ for any
  metric and any potential. It was unverified when this audit began. At 09:49 PT it reached the sheets as item (19) of N095
  (verified) and as the N092 *Our progress* section (F9). No verdict here relies on it.
- It does not contain the present result. A single cluster of $-\Delta+V$ lies in a window of bounded width in
  $\sqrt\lambda$ ($I_n$ has width $2n$ in $\lambda$, about $1$ in $\sqrt\lambda$), not a growing one. The round-sphere
  structure (clusters, degree localisation) is what makes it work.
- Conversely, Remark 4.8 here (round sphere, degree windows $w\to\infty$, $w=o(n)$) is a special case of that corollary. It
  is rightly not proposed for the sheets.
- The N092 sheet should therefore carry both results under *Our progress*:
  - growing windows on any metric with any potential (already there, from item (19));
  - single eigenvalue clusters of $-\Delta+V$ on the round sphere (law of large numbers and lower tail at speed $n$).
- The quote should merge them, and §6.1 gives the text. Windows of bounded width on non-round metrics stay open for the lower
  tail (for Zoll clusters the law of large numbers is known in substance), and so do the upper tail and reading (ii).
- The two credits stay separate. Here: as in §4.3. There: the law of large numbers for long windows is Sarnak–Wigman's (for
  $V=0$), and the lower tail is new.
- On N095 the cluster item goes right after item (19) (§6.2).

## 5. Numerics

All runs used `nice -n 10` and at most 2 threads (`OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2`).

### 5.1 Rerun of the constructor's code
I made a scratch copy in `/tmp`; nothing was written in the repository.
- `--task checks` (6 s). All self-tests reproduce:
  - basis orthonormality $3\cdot10^{-14}$–$3\cdot10^{-13}$;
  - library comparison $1.4\cdot10^{-14}$;
  - truncation $K=n+14$ against $n+22$: eigenvalues within $6\cdot10^{-13}$, subspace sine $\le7\cdot10^{-13}$;
  - the nodal counter returns $N=n$ on $P_n(x\cdot e)$.
- `--task galerkin --ns 10,20,30,40 --pots V1,V2` (13 s): every numerical entry of tables G1–G4 is identical to
  `code_A/results.txt`; only the timing column differs. For example $n\|\Pi^V_n-\Pi_n\|=1.36040,1.39433,1.40726,1.41404$ and
  $\sup|\Pi^V_n-\Pi_n|=0.38080,0.37458,0.37317,0.37267$ for $V_1$.
- `--task nodal --ns 20,30 --pots V0,V1,V2 --S 100` (4 s, reduced sample).
  - Means of $N/n^2$ for $V_0/V_1/V_2$: $0.0667/0.0694/0.0702$ ($n=20$) and $0.0649/0.0663/0.0671$ ($n=30$).
  - All six are within 2 standard errors ($\approx0.0017$ at $n=20$, $0.0011$ at $n=30$) of the published $S=1000$ means
    ($V_0$: $0.0689$, $0.0649$).
- `jet_rank.py` (19 s): all 63 output lines are identical to `code_A/jet_rank.txt` ($V_0$: $s_6/s_1\le5\cdot10^{-17}$; $V_1$,
  $V_2$: as in §10 item 7).

### 5.2 Independent checks (`code_audit_A/indep_checks.py`, output `code_audit_A/indep_results.txt`, 545 s)
Method:
- My own real basis (from complex spherical harmonics), product Gauss–Legendre × uniform quadrature, Galerkin matrix
  $\mathrm{diag}(l(l+1))+M_V$ up to degree $K=n+16$. The cluster is the $2n+1$ eigenvalues nearest $n(n+1)$.
- Kernels: difference kernels on 300 × 2500 Fibonacci points, with geodesic central differences for the rotation derivatives.
- Local limit: projection charts at 6 random base points/frames, 13 × 13 grids in $|u|,|v|\le5$.

Potentials:
- Two non-polynomial potentials (none of the constructor's are non-polynomial): $W_1=4\cos(3x_1+1)+3x_2x_3^2$ and
  $W_2=6e^{-2|x-p_0|^2}$ with $p_0=(0.6,0,0.8)$.
- Controls: CONST ($V\equiv3$; must give exact zeros), BIG ($60x_3$; outside the hypothesis of K1 for all tested $n$).
- Negative controls: RAND (a random $(2n+1)$-dimensional subspace of $H_{n-1}\oplus H_n\oplus H_{n+1}$) and DEG+1 ($H_{n+1}$).
- Truncation test: $K=n+16$ against $n+26$ at $n=20$. The maximal sine between the cluster spaces is $5\cdot10^{-8}$ ($W_1$)
  and $7\cdot10^{-8}$ ($W_2$).

| ensemble | K1 in window | K2: $n\|\Pi-\Pi_n\|$ ($n=10,20,30,40$) | K4: $\sup|\Pi-\Pi_n|$ | K4: $\sup|\nabla_x(\cdot)|/n$ | K5: $n\sup|k-J_0|$ |
|---|---|---|---|---|---|
| $W_1$ | $2n+1$ of $2n+1$ | 1.47, 1.53, 1.55, 1.57 | 0.45, 0.44, 0.45, 0.43 | 0.38, 0.36, 0.36, 0.35 | 4.18, 2.80, 2.13, 1.94 |
| $W_2$ | $2n+1$ of $2n+1$ | 0.78, 0.79, 0.79, 0.79 | 0.136, 0.135, 0.135, 0.133 | 0.125, 0.121, 0.120, 0.120 | 3.98, 2.61, 2.02, 1.85 |
| CONST | $2n+1$ of $2n+1$ | $0$ ($\le10^{-12}$) | $0$ | $0$ | 3.97, 2.52, 1.97, 1.82 |
| BIG | $2n+1$ of $2n+1$ | 9.99, 16.9, 19.1, 19.9 | 2.3, 4.3, 4.9, 5.2 | 2.2, 3.7, 4.2, 4.4 | 6.1, 6.3, 4.7, 3.7 |
| RAND | — | 10.0, 20.0, 30.0, 40.0 | 3.0, 5.3, 7.5, 9.9 | 2.1, 3.8, 5.0, 6.3 | 8.5, 12.0, 15.2, 22.0 |
| DEG+1 | — | 10, 20, 30, 40 | 3.5, 6.7, 9.9, 13.0 | 2.2, 4.1, 5.9, 7.8 | 5.2, 5.6, 4.9, 4.5 |

Further output:
- K3: $n\|\Pi_{n+o}\Pi^V_n\|$ is flat in $n$ for every $o\in[-4,4]$ for $W_1,W_2$, and is $O(10^{-13})$ for CONST.
- K4 on the diagonal: $\Pi^V_n(x,x)-\Pi_n(x,x)$ is $9\cdot10^{-4}\to2\cdot10^{-5}$ for $W_1$. For DEG+1 it is exactly
  $2/(4\pi)=0.159$, a sanity check of the normalisation.
- K4 restricted to geodesic distance $\le\pi/2$: the supremum decays ($0.13\to0.07$ for $W_1$). The $O(1)$ size of K4 comes
  from near-antipodal pairs.

Interpretation:
- K1–K5 hold at the stated orders for two potentials outside the constructor's (polynomial) class.
- Constant $V$ gives exact zeros, as F2 says it must.
- Both wrong ensembles fail the global comparison K2/K4 by a factor $n$. DEG+1 passes the local-limit test (R1). BIG shows
  that the constants depend on $V$.

### 5.3 Independent nodal counts and coupling (`code_audit_A/indep_nodal.py`, output `code_audit_A/indep_nodal_results.txt`, 234 s)
Method:
- The cluster bases come from the Galerkin code of §5.2. Write $A=\Pi_n Q$ in the real basis $(Y_{n,k})$ of $H_n$, where
  $Q$ is an orthonormal basis of $H^V_n$. With $A=LSR^{T}$, the polar factor $LR^{T}$ is the unitary
  $\Sigma_0^{-1/2}\Pi_n$ of Prop. 6.1.
- For each Gaussian vector $\xi$, set $\eta=\sum_k\xi_kY_{n,k}$ and $f^V_n=Q\,(LR^{T})^{T}\xi$. Then $f^V_n$ has the law of the
  cluster ensemble and is coupled to $\eta$ exactly as in Prop. 6.1.
- My own counter, written independently of the constructor's:
  - grid $12n\times24n$ in (colatitude, longitude);
  - sign components with 4-connectivity, glued across longitude $0=2\pi$ and through each pole;
  - $N=\#\text{domains}-1$.
- Controls:
  - $P_n(x\cdot e)$ gives $N=n$ for $n=20,31$;
  - $xy+0.05$, $x_3^2-0.25$ and $x_1^2-0.04$ give $N=2$, and $x_1x_2x_3+0.01$ gives $N=4$;
  - constant $V$ gives counts identical to those of $\eta$.
- Grid refinement: $24n\times48n$ on 5 samples per row changes the count by $-2$ to $+1$ components.

Coupling: mean and maximum over 20 samples of $\sqrt n\,\sup_{\rm grid}|f^V_n-\eta|/\sigma_n$, with $\sigma_n^2=(2n+1)/(4\pi)$.
Prop. 6.1 predicts that this stays bounded.

| $V$ | $n=10$ | $n=20$ | $n=30$ | $n=40$ |
|---|---|---|---|---|
| $V_1$ | 1.27 / 1.65 | 0.98 / 1.21 | 0.93 / 1.20 | 0.81 / 1.03 |
| $V_2$ | 1.30 / 1.67 | 0.98 / 1.54 | 0.92 / 1.26 | 0.83 / 1.11 |
| $W_1$ | 1.51 / 1.98 | 1.20 / 1.48 | 1.13 / 1.38 | 1.00 / 1.18 |
| $W_2$ | 0.61 / 0.81 | 0.49 / 0.87 | 0.44 / 0.63 | 0.41 / 0.53 |

For $V_1$ the smallest singular value of $\Pi_n|_{H^V_n}$ satisfies $n^2(1-s_{\min})=0.93,0.97,0.99,1.01$. This is consistent
with $\|\Sigma_0-I\|\le v_\infty^2/n^2$.

Nodal counts: $S=200$ for each row, with the same $\xi$ for $f^V_n$ and $\eta$. The standard errors are about $0.0013$ at
$n=20$ and $0.0009$ at $n=30$.

| $V$ | $n$ | mean $N(f^V_n)/n^2$ | mean $N(\eta)/n^2$ | mean $|N(f^V_n)-N(\eta)|/n^2$ | max $|N(f^V_n)-N(\eta)|/n^2$ |
|---|---|---|---|---|---|
| const | 20 | 0.07020 | 0.07020 | 0 | 0 |
| $V_1$ | 20 | 0.07015 | 0.07020 | 0.00087 | 0.0075 |
| $V_2$ | 20 | 0.06996 | 0.07020 | 0.00289 | 0.0100 |
| $W_1$ | 20 | 0.07011 | 0.07020 | 0.00279 | 0.0125 |
| $W_2$ | 20 | 0.07007 | 0.07020 | 0.00142 | 0.0075 |
| const | 30 | 0.06619 | 0.06619 | 0 | 0 |
| $V_1$ | 30 | 0.06618 | 0.06619 | 0.00061 | 0.0033 |
| $V_2$ | 30 | 0.06612 | 0.06619 | 0.00143 | 0.0056 |
| $W_1$ | 30 | 0.06612 | 0.06619 | 0.00152 | 0.0056 |
| $W_2$ | 30 | 0.06613 | 0.06619 | 0.00075 | 0.0033 |

Interpretation:
- The means agree with the constructor's published $S=1000$ means within 2 standard errors. Those means are $0.06888,
  0.07006, 0.06912$ for $V_0,V_1,V_2$ at $n=20$ and $0.06494,0.06480,0.06515$ at $n=30$.
- Under the coupling, a sample changes by about 0.3–1.4 components on average, against about 28 ($n=20$) and 60 ($n=30$)
  components in total. This is far below the scale $\varepsilon n^2$ of Theorem 1(b). It is what the second proof of
  Theorem 1(b) uses: $f^V_n$ is a small sup-norm perturbation of a Gaussian spherical harmonic.
- This is evidence, not proof, and no proof depends on it.

## 6. LaTeX I would accept

The text is rebased on the sheets as of commit 2bfe4313 (09:56 PT; N092 last changed in 57695e1f at 09:49 PT), which carry
items (19) and (20) of N095 (F9). Line numbers refer to that version, and each insertion point is also given by the text it
follows. The text is written for after the coordinator's verdict. Until then, the cluster part carries "claimed, audit
pending" where it says "verified (passed hostile audit and blind reconstruction)" below. The two existing attribution lines
(N092 line 139, N095 line 742) stay unchanged. Item numbers are (N).

### 6.1 N092 (`problems/N092-nodal-components-of-high-energy-eigenfunctions-o/problem.tex`)

Header, lines 36–37 (replace both lines):

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction); partial result (reading (i) for windows of growing
width, and for the eigenvalue clusters of $-\Delta+V$ on the round sphere, with an exponential lower tail; see the section
\emph{Our progress}).
```

Line 118 becomes:

```latex
verified (passed hostile audit and blind reconstruction) --- partial results: windows of growing width, recorded from problem N095
(item (19)), and single eigenvalue clusters of $-\Delta+V$ on the round sphere (items below; N095, item (N)).
```

Line 121 becomes:

```latex
\textbf{Partial result (reading (i) for windows of growing width, and for the eigenvalue clusters of $-\Delta+V$ on the round
sphere); the problem remains open.}
```

Lines 128–129: replace "(N095, item (19)); for $V=0$ the law of large numbers was known \cite[(1.4)]{SW19}, \cite[(1.6)]{BW18},
while windows of bounded width, in particular single clusters, and the upper tail remain open." with:

```latex
(N095, item (19)); for $V=0$ the law of large numbers was known \cite[(1.4)]{SW19}, \cite[(1.6)]{BW18}.

On the round sphere reading (i) also holds for single clusters, for every smooth real potential $V$, not necessarily small: if
$f$ is the Gaussian combination of the eigenfunctions of $-\Delta+V$ with eigenvalues in $[n(n+1)-n,n(n+1)+n]$, $n>\|V\|_\infty$,
and $\lambda=n(n+1)$, then $N(f)/\lambda\to a$ in $L^1$, and $\P\{N(f)<(a-\varepsilon)\lambda\}$ is exponentially small in
$\sqrt\lambda$ (items below). For windows of bounded width on perturbed metrics no lower-tail bound with a rate is known, and
the law of large numbers is known in substance for the clusters of Zoll metrics \cite{CGK25} and indicated for unit windows on
generic metrics \cite{CH20}; the upper tail and reading (ii) remain open.
```

Block to insert after line 137 (the end of the proof in brief for the windows), before the attribution line:

```latex
\medskip\noindent\emph{Single clusters on the round sphere.}
Let $V\in C^\infty(\mathbb S^2)$ be real, $P_V=-\Delta+V$ on the round sphere, and $n>\|V\|_\infty$. The spectrum of $P_V$ in
$[n(n+1)-n,n(n+1)+n]$ consists of exactly $2n+1$ eigenvalues, all within $\|V\|_\infty$ of $n(n+1)$. Let $H^V_n$ be their span,
$\Pi^V_n$ the orthogonal projection onto it, $\Pi_n$ the projection onto the spherical harmonics $H_n$ of degree $n$, and
$f^V_n=\sum_{j=1}^{2n+1}\xi_j\psi_j$ with $(\psi_j)$ an orthonormal basis of $H^V_n$ and $\xi_j$ i.i.d.\ $N(0,1)$; $\lambda=n(n+1)$.
For constant $V$, $H^V_n=H_n$ and everything below is in \cite{NS09}; for non-constant $V$, $H^V_n\ne H_n$ for every such $n$.
\begin{itemize}
\item[(N)] \emph{Kernel comparison.} $\|\Pi^V_n-\Pi_n\|\le\|V\|_\infty/n$ on $L^2$. For every $r$ there is $C_r(V)$ such that
$|W_xW'_y(\Pi^V_n-\Pi_n)(x,y)|\le C_r\,n^{|W|+|W'|}$ on $\mathbb S^2\times\mathbb S^2$ for all words $W,W'$ of length at most $r$
in the three rotation vector fields of $\mathbb S^2$, acting on $x$ and on $y$; the same derivatives of $\Pi_n(x,y)$ have size
$n^{1+|W|+|W'|}$, so this is a relative error $O(1/n)$. In the charts $u\mapsto\sqrt{1-|u|^2/n^2}\,x+(u_1e_1+u_2e_2)/n$ the
normalised kernel $\Pi^V_n(x,y)/\sqrt{\Pi^V_n(x,x)\Pi^V_n(y,y)}$ converges to $J_0(|u-v|)$ in $C^r(\bar B_R\times\bar B_R)$ at
rate $C(r,R,V)/n$, uniformly over $x\in\mathbb S^2$ and orthonormal frames $(e_1,e_2)$ of $T_x\mathbb S^2$.
\item[(N)] \emph{Law of large numbers.} $\E|N(f^V_n)/n^2-a|\to0$; hence $N(f^V_n)/\lambda\to a$ in probability.
\item[(N)] \emph{Exponential lower tail.} For every $\varepsilon>0$ there are $c=c(\varepsilon,V)>0$ and $n_1=n_1(\varepsilon,V)$
with $\P\{N(f^V_n)<(a-\varepsilon)n^2\}\le e^{-cn}$ for $n\ge n_1$.
\item[(N)] \emph{Nodal domains.} For large $n$, almost surely $0$ is a regular value of $f^V_n$ and the number of nodal domains is
$N(f^V_n)+1$; so the two previous items hold for nodal domains.
\end{itemize}
The upper tail $\P\{N(f^V_n)>(a+\varepsilon)n^2\}\le e^{-cn}$ remains open. For spherical harmonics it rests on the nodal-length
bound and the Faber--Krahn area bound of \cite{NS09}, which are not available for cluster functions (for two non-constant
polynomial potentials, the cluster spaces computed numerically contain functions with nodal domains of arbitrarily small area;
for constant $V$ the cluster space is $H_n$). It would follow from exponential bounds for the number of long components and
for the number of small components in a few disks.

\emph{Proof in brief.} Kernel comparison: project the eigenvalue equation onto degree $k$. Multiplication by $V$ is
band-dominated between degrees (exactly banded when $V$ is a polynomial), and a bootstrap gives
$\|\Pi_k\Pi^V_n\|\le C_Mn^{-1}(1+|k-n|)^{-M}$ for $k\ne n$ and every $M$. Summing the degree expansion of the kernel against
the sup-norm bounds for the rotation derivatives of spherical harmonics gives the $C^r$ bound. The exact identity
$P_n(p\cdot q)=F_n(n^2|p-q|^2)$, with explicit entire functions $F_n\to J_0(\sqrt\cdot)$, gives the local limit. Law of large
numbers: the kernel comparison verifies the hypotheses of \cite[Theorem~3]{NS16} in every $C^2$ chart. The limiting density
is that of the random plane wave, and the case $V=0$ with \cite[Theorem~1.1]{NS09} identifies the constant as $a$. Lower
tail: the lower-deviation step of \cite{NS09} in its isoperimetric form, as for items (13) and (19) of problem N095. It uses bounded
counts of stable components in $\asymp n^2$ disjoint cells of size $T/n$ laid out along latitude bands; the mean bound,
uniformly over cells, from the local limit; a Plancherel--P\'olya inequality $\sum_j\sup_{C_j}|u|^2\le C(V)n^2\|u\|_2^2$ on
$H^V_n$; and Gaussian isoperimetry in the $(2n+1)$-dimensional coefficient space. Second proof: with
$\Sigma=\Pi_n\Pi^V_n\Pi_n|_{H_n}$, which is invertible since $\|\Sigma-I\|\le\|V\|_\infty^2/n^2$, the map $\Sigma^{-1/2}\Pi_n$
sends $H^V_n$ unitarily onto $H_n$. So $f^V_n=\eta+h$ with $\eta$ a Gaussian spherical harmonic of degree $n$ and, outside an
event of probability $e^{-cn}$, $\sup|h|=O(n^{-1/2})$ relative to the typical size of $f^V_n$. The proof of
\cite[Lemma~4.1]{NS09} uses the perturbation only through its sup norm. Nodal domains: parametric transversality and
Alexander duality.

\emph{Credit.} The law of large numbers for single clusters is not stated in the literature for any non-constant potential, as
far as we can tell, but it is known in substance: it follows from \cite[Theorem~3]{NS16} once the kernel comparison is known, and the kernel
comparison can also be derived from the averaging conjugation of Weinstein and Guillemin \cite{Wei77,Gui81}. For the clusters
of a Zoll metric on $\mathbb S^2$, without potential, the analogous kernel limit is \cite[Theorem~2 and Corollary~1.2]{CGK25},
and with \cite[Theorem~3]{NS16} it gives the law of large numbers in the same way, as those authors indicate. Our proof of the
kernel comparison is elementary and gives the rate $O(1/n)$. The exponential lower tail is not stated in the literature as far
as we can tell. For single clusters no lower-tail bound with a rate was known beyond the eigenspaces of the round sphere
\cite{NS09} and of flat tori (see problem N095). The result for windows of growing width above does not reach single
clusters: its only input on the kernel, the pointwise Weyl law at order zero, gives no local limit for windows of bounded
width, and the kernel comparison replaces it here. No new method is claimed: the lower tail follows from the proof of
\cite[Lemma~4.1]{NS09}, read for perturbations that are small in sup norm, together with a coupling to spherical harmonics,
which can be obtained from the conjugation of \cite{Wei77,Gui81} or from the degree localisation above. The proof via stable
counts is an independent second route, through \cite[Theorem~1]{NS16} and Gaussian isoperimetry.
```

Line 141 becomes:

```latex
\noindent Audit records: \texttt{targets/bandlimited-lower-tail/AUDIT.md} (windows of growing width);
\texttt{targets/potential-clusters/AUDIT.md} (single clusters on the round sphere).
```

Bibliography additions (N092):

```latex
\bibitem{Wei77} A.~Weinstein, \emph{Asymptotics of eigenvalue clusters for the Laplacian plus a potential}, Duke Math.\ J.\
\textbf{44} (1977), no.~4, 883--892.
\bibitem{Gui81} V.~Guillemin, \emph{Band asymptotics in two dimensions}, Adv.\ Math.\ \textbf{42} (1981), no.~3, 248--282.
\bibitem{CGK25} Y.~Canzani, J.~Galkowski, B.~Keeler, \emph{Asymptotics for the spectral function on Zoll manifolds}, J.\
Spectr.\ Theory \textbf{15} (2025), no.~3, 995--1044; arXiv:2211.09644.
```

### 6.2 N095 (`problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`)

Header paragraph (lines 37–60): no change. It does not list items (15)–(19) either.

Answer quote, line 144: after "which is optimal for the low-pass ensembles." and before the closing brace, insert

```latex
 So do the single eigenvalue clusters of $-\Delta+V$ on the round $\mathbb S^2$, for every smooth real $V$ (speed $n$).
```

Item, inserted after item (20) (the last item), before `\end{itemize}` on line 382:

```latex
\item[(N)] \emph{Part (b): the lower tail for single eigenvalue clusters of $-\Delta+V$ on $\mathbb S^2$.} Let
$V\in C^\infty(\mathbb S^2)$ be real, $n>\|V\|_\infty$, and let $f^V_n$ be the Gaussian random combination, with
i.i.d.\ $N(0,1)$ coefficients, of an orthonormal basis of eigenfunctions of $-\Delta+V$ on the round sphere with eigenvalues in
$[n(n+1)-n,n(n+1)+n]$ (there are exactly $2n+1$ of them); $N(f^V_n)$ is the number of components of $Z(f^V_n)$ and $a$ the
constant of \cite[Theorem~1.1]{NS09}. Then $\E|N(f^V_n)/n^2-a|\to0$, and for every $\varepsilon>0$ there are
$c=c(\varepsilon,V)>0$ and $n_1$ with
\[
\P\{N(f^V_n)<(a-\varepsilon)n^2\}\le e^{-cn}\qquad(n\ge n_1).
\]
The same holds for the number of nodal domains. For constant $V$ the cluster is the space of spherical harmonics of degree $n$
and this is the lower half of \cite[Theorem~1.1]{NS09}; for non-constant $V$ the ensemble does not consist of Laplace
eigenfunctions. The cluster is a window of bounded width ($\eta=O(1)$ in the notation of (19)), so (19) does not cover it.
See problem N092.
```

*Proof in brief*, inserted after line 554 (the end of the paragraph on (20), "...and the converse by a flat shift and the same
Kac--Rice bound."):

```latex
(N): the lower-deviation step of \cite{NS09} in its isoperimetric form, as for (13) and (19). The ensemble is not stationary; the
inputs that replace stationarity are as follows. Projecting the eigenvalue equation onto degree $k$ gives the
degree-localisation bound $\|\Pi_k\Pi^V_n\|\le C_Mn^{-1}(1+|k-n|)^{-M}$ for $k\ne n$, where $\Pi_k$ and $\Pi^V_n$ are the
projections onto the spherical harmonics of degree $k$ and onto the cluster. It yields a $C^r$ comparison of the cluster
kernel with the degree-$n$ kernel, uniform on $\mathbb S^2\times\mathbb S^2$, and hence the local limit $J_0(|u-v|)$ uniformly
over base points. The cells have size $T/n$ and are laid out along latitude bands. Sobolev's inequality on squares of side
$\asymp1/n$, together with $\|\Delta u\|_2\le(n(n+1)+2\|V\|_\infty)\|u\|_2$, gives a Plancherel--P\'olya inequality
$\sum_j\sup_{C_j}|u|^2\le C(V)n^2\|u\|_2^2$ on the cluster. The law of large numbers is \cite[Theorem~3]{NS16}, whose
hypotheses the kernel comparison verifies. Second proof: a unitary map of the cluster onto the degree-$n$ harmonics couples
$f^V_n$ with a Gaussian spherical harmonic, with a sup-norm error of relative size $O(n^{-1/2})$, and the proof of
\cite[Lemma~4.1]{NS09} needs only perturbations that are small in sup norm.
```

*Credit*, inserted after line 714 (the end of the credit for (20), "...belongs to persistence, not to the lower tail."):

```latex
(N) is not stated in the literature as far as we can tell. For single eigenvalue clusters no lower-tail bound with a rate was
found beyond the eigenspaces of the round sphere \cite{NS09,Pri26} and of flat tori \cite{Roz,Pri26}. Item (19) does not
reach them: its only input on the kernel, the pointwise Weyl law at order zero, gives no local limit for windows of bounded
width, and the kernel comparison of problem N092 replaces it here. \cite[\S1.6.3]{NS16} record that they could not prove
exponential concentration for their other ensembles, because of small components, which do not exist for Laplace
eigenfunctions. It is nevertheless a short consequence of published results, and no new method is claimed: the proof of \cite[Lemma~4.1]{NS09}, read for
perturbations that are small in sup norm, applies once $f^V_n$ is coupled to a Gaussian spherical harmonic, and such a
coupling follows from the averaging conjugation of Weinstein and Guillemin \cite{Wei77,Gui81} or from the degree-localisation
bound. The proof via stable counts is an independent route through \cite[Theorem~1]{NS16} and Gaussian isoperimetry; what it
adds is the uniform $C^r$ comparison of the cluster kernel with the spherical-harmonic kernel and the Plancherel--P\'olya
inequality on the cluster.
```

*Still open*, lines 730–731: replace "of bounded width $\eta=O(1)$, including single eigenvalue clusters, where even the local
limit needs hypotheses on the geodesic flow \cite{CH15};" with

```latex
of bounded width $\eta=O(1)$, including single eigenvalue clusters, where even the local limit needs hypotheses on the
geodesic flow \cite{CH15} (for the clusters of $-\Delta+V$ on the round sphere see (N));
for the clusters of $-\Delta+V$ in (N) with $V$ non-constant, the upper tail at any exponential speed and the optimality of the
speed $n$ (both arguments of \cite{NS09} use the nodal-length and Faber--Krahn area bounds, which fail or are unknown for
cluster functions);
```

Audit record, line 746: after "item (20): \texttt{targets/longrange-lower-tail/AUDIT.md}" and before the final period, insert
"; item (N): \texttt{targets/potential-clusters/AUDIT.md}".

Bibliography additions (N095):

```latex
\bibitem{Wei77} A.~Weinstein, \emph{Asymptotics of eigenvalue clusters for the Laplacian plus a potential}, Duke Math.\ J.\
\textbf{44} (1977), no.~4, 883--892.
\bibitem{Gui81} V.~Guillemin, \emph{Band asymptotics in two dimensions}, Adv.\ Math.\ \textbf{42} (1981), no.~3, 248--282.
```

## 7. Progress log (PT)
- 2026-12-21 08:59 PT — started; md5 of `constructor_A.md` recorded (`17b46b24549fd0278114219bb6195c23`, 1067 lines); skeleton
  saved.
- 09:00–09:06 PT — read the two sheets, `targets/ROLES.md`, the trig-lower-tail blind reconstruction and its audit,
  `catalog/recheck/second_check_N092.md`, and the constructor file §§0–10. Downloaded NS16 and NS09 sources to `/tmp`. Checked
  §§1–6 line by line (table §1).
- 09:07 PT — reran the constructor's code in `/tmp`; output identical (§5.1).
- 09:08–09:13 PT — CGK (v1, v2), arXiv:2412.16652, Zelditch 2009 sources; bibliographic data from the DOI registry.
- 09:13–09:24 PT — wrote `code_audit_A/indep_checks.py`; full run 09:15–09:24 (545 s, 2 threads, `nice -n 10`).
- 09:15–09:24 PT — literature searches (§4.2); OpenAlex citation filter rate-limited.
- 09:25–09:38 PT — rechecked NS16 section numbers (F1) and the NS16 §1.6.3 wording; wrote this file.
- 09:38–09:42 PT — coordinator note on CGK25 (no proof content). I checked it in the CGK source: Theorem 2 and Corollary 1.2,
  $N=1$ for $SC_T$ manifolds, every Zoll metric on $\mathbb S^2$ is $SC_T$ (Gromoll–Grove), and the paragraph after (1.17)
  on Nazarov–Sodin local limits. I updated F7, §4.3, §4.6 and §6.1 and added R8. The constructor's file claims nothing for
  non-round metrics, so the only phrase that must change is the Answer-box clause (F7).
- 09:42–09:49 PT — wrote `code_audit_A/indep_nodal.py` and ran it 09:42:55–09:46:50 (2 threads, `nice -n 10`); §5.3. I
  rechecked the three new bibitems in the DOI registry: CGK25 is 15(3) 995–1044, Wei77 44(4) 883–892, Gui81 42(3) 248–282.
- 09:49–09:57 PT — two commits changed the sheets during the audit: 57695e1f (09:49 PT; item (19) of N095 and the N092
  *Our progress* section, verified) and 2bfe4313 (09:56 PT; item (20) of N095). I reread both sheets and
  `targets/bandlimited-lower-tail/AUDIT.md`, which is now VERIFIED. I added F9, revised F2, F4, F7, R8, §4.3, §4.4 and §4.6,
  and rebased §6 on commit 2bfe4313 (N092 as of 57695e1f).
- 09:57 PT (end) — md5 of `constructor_A.md` is `17b46b24549fd0278114219bb6195c23` (1067 lines), unchanged since the start
  (also checked at 09:25, 09:38 and 09:49 PT). `code_audit_A/` has four files and no `__pycache__`.
