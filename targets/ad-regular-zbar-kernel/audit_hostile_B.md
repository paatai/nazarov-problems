# Hostile audit B of `constructor_B.md` (N053)

Scope: all of `constructor_B.md` (§0–§9, ledger items 1–25), the scripts in `code_B/`, and the parts of
`constructor_A.md` that B cites (Theorems 5.1, 5.2, Remark 5.3).

Sources were read outside the repository:
* Chousionis–Mattila (CM), arXiv:1012.2281 (LaTeX source);
* Chousionis–Urbański (CU), arXiv:1309.6242 (source);
* P. Huovinen, Proc. AMS 129 (2001) 3345–3351 (an archived copy of the journal PDF, read as text);
* Mattila's survey arXiv:2112.00540;
* Jaye–Merchán arXiv:2103.01155, Mateu–Prat arXiv:1912.11257 and Jaye–Vempati arXiv:2210.09522.

Scratch code is in `code_hostile_B/`, with outputs next to the scripts.

## 0. Verdicts

| claim | where in B | verdict |
|---|---|---|
| **Theorem B** (finite linear group: a witness \(w\in W_0\) with \(\Phi(w)\ne0\); \(T_K\) unbounded on every AD-regular \(\mu'\) with support \(E\)) | §0, §2, §3 | **VALID** |
| **Theorem B∞** (any linear group) | §6 | **VALID** |
| **Corollary B′** (finite group, every \(\Re(aK+bC)\ne0\)) | §4 | **VALID** |
| **Corollary 6.4** (any group, every non-zero \(k\in\operatorname{span}_{\mathbb C}\{K,\bar K,C,\bar C\}\)) | §6 | **VALID** |
| Lemma 2.1 (CM′) | §2 | VALID (routine, as B says) |
| Proposition 5.1 (sector criterion) | §5 | VALID |
| Proposition 6.1 | §6 | "\(B=\infty\Rightarrow\) unbounded" VALID. The converse is VALID WITH FIXES: it rests on A's T(1) argument, which was not fully audited here, and no main claim uses it. |
| Corollary 6.2 | §6 | VALID |
| Proposition 6.3 (rotation averaging + MMV) | §6 | VALID |
| Remark 4.2 (\(K_n=\bar z^n/z^{n+1}\)) | §4, §6 | VALID for one frequency; the several-frequency part is correctly labelled [sketch] |
| Lemma 7.1 (skew shift) | §7.2 | VALID |
| §7.1 certificates (four-corner \(k_{t_*}\), H7 at \(r_0^*\)) | §7.1 | VALID: reproduced exactly, and confirmed independently to about \(10^{-10}\) |
| §7.3 tables | §7.3 | VALID as [numerical]; one family spot-checked |
| §7.4 / ledger 20 (\(J_0^K>0\) for every SSC IFS) | §7.4 | VALID WITH FIXES (conditional on A, Thm 5.1(d), as B labels it) |
| Ledger 11 / §0 l. 55 (Huovinen's set is not SSC self-similar) | §0, §8 | VALID WITH FIXES. The conclusion is true, in a stronger form, but B's derivation "from 10" uses a premise Huovinen does not prove (M1). |
| §8 novelty | §8 | VALID WITH FIXES (omissions; "new" is too broad for part of the \(k_t\) family, M3) |

**There are no fatal and no serious findings.** I tried, and failed, to break the following points:
* CM's hypotheses (rotation-free, real \(\Omega\)) versus complex, twisted and reflected use;
* the capture step with rotations;
* Lemma 3.5 (whether it secretly needs pure unrectifiability; it does not);
* convergence of the spiral cone integrals;
* the measurable-to-Lipschitz step (ergodicity, simultaneous returns, extension "everywhere");
* the distributional identity \(\partial_{\bar z}^2K=-\pi\partial_z\delta_0\);
* the non-elliptic case \(|a|=|b|\), which is Huovinen's kernel;
* Fourier averaging when \(G\) is infinite;
* whether \(\mu'\ne\mathcal H^1|_E\) is covered;
* consistency with Huovinen.

## 1. Findings by severity

### Fatal

None.

### Serious

None.

### Minor

**M1. Huovinen proves \(L^2\)-boundedness only on a subset, so ledger 11 does not follow "from 10".**

*Locations.*
* `constructor_B.md` §0 l. 55–56 ("Huovinen's AD-regular example for \(k_{-1}\) therefore cannot be…");
* §8 l. 836–837 ("gives the AD-regular example for \(t=-1\); by Corollary 6.4…");
* ledger 11 ("[proved] (from 10)").

The same overstatement, outside B, appears in:
* `NOTE.md` l. 53–54 ("\(t=-1\) is known to *fail* even for AD-regular measures"; the table row l. 49 is accurate);
* `blind_statements_B.md` S5 ("…set with bounded \(k_{-1}\)").

*What Huovinen proves.*
* Theorem 3.1: on his compact, AD-regular, purely unrectifiable \(E\), principal values exist \(\mathcal H^1\)-a.e. This holds for every kernel satisfying his conditions (2.1)–(2.4), and \(xy^2/|z|^4=-k_{-1}\) is his example kernel.
* His only \(L^2\) statement is Corollary 3.8, obtained via Tolsa, PAMS 128 (2000), Thm 2.2: some \(F\subset E\) with \(\mathcal H^1(F)>0\) satisfies the \(L^2\)-bound (1.1) on \(F\). The abstract says the same ("bounded in \(L^2(F)\), where \(F\subset E\) has a positive \(\mathcal H^1\) measure"), as does Mattila's survey ("\(L^2\) bounded on some subset of positive measure"). \(F\) is not shown to be AD-regular.

*Why this matters.* Corollaries B′ and 6.4 concern \(L^2(\mu')\) with \(\operatorname{supp}\mu'=E\). Boundedness on \(L^2(\mathcal H^1|_F)\) for a subset \(F\) would not contradict them even if \(E\) were self-similar. So "Corollary 6.4 \(\Rightarrow\) Huovinen's set is not SSC self-similar" does not follow as written.

*Fix (either route; I recommend (b)).*
* (a) Via principal values, finite \(G\) only. B's proofs produce a word with \(\Phi(w)\ne0\) (\(w\in W_0\), or \(W_{\rm id}\) for real kernels). CM's splitting then gives \(\mu\{T^*_C1>M\}\ge1-(1-\lambda)^n\) for every \(n\), so \(T^*_C1=\infty\) a.e. CM's Lemma 2.4 (\(T^*_C1\le2T^*1+A_C\)) gives \(T^*1=\infty\) \(\mu\)-a.e. So principal values of \(T_k1\) fail a.e., which is incompatible with Huovinen's Theorem 3.1 (see M2).
* (b) Direct, for any IFS, using flatness; see §3.2 below. It is elementary, does not use Corollary 6.4, and also excludes every non-collinear subset of \(E\).

*Suggested wording.* "Huovinen's AD-regular purely unrectifiable set, on which principal values of \(k_{-1}\) exist a.e. (with \(L^2\)-boundedness proved on a subset of positive measure), is not the attractor of any similarity IFS (§3.2 of `audit_hostile_B.md`); this is consistent with Corollary 6.4."

**M2. State the a.e. divergence; B's statement is weaker than what is proved.**

*Locations:* Proposition 6.1, steps 3–4 ("\(\mu\{T^*_C1>M\}>\frac12\)", "\(T^*_C1=\infty\) on a set of measure \(\ge\frac12\)"); Lemma 2.1 and Corollary B′ Step 1 ("\(<\frac12\)").

CM's bookkeeping gives an uncaptured mass of \((1-\lambda)^n\) (\((1-\lambda')^n\) in B's capture version) for every \(n\). Hence \(T^*_C1=\infty\) \(\mu\)-a.e., and \(T^*_K1=\infty\) \(\mu\)-a.e.

Add this. It gives, for free, that principal values of \(T_K1\) fail a.e. whenever a witness exists (Theorem B, Corollary B′), which fits CU's results for real-analytic kernels. It is also what route (a) of M1 needs.

**M3. "New" is too broad for part of the kernel family, and some literature is missing.**

*Locations:* §0 l. 53–54 and §8 l. 840–844.

Non-collinear SSC self-similar 1-sets are AD-regular and purely unrectifiable (B §4 Step 3 proves \(\mathcal H^1(E\cap\ell)=0\); pure unrectifiability is classical). So published rectifiability theorems already give \(L^2\)-unboundedness on these sets for:
* \(k_t\) and its rotations \(k_t\circ R_\varphi\) when \(t\in(-\infty,-\sqrt2)\cup(-t_0,\infty)\): CMPT 2012 (\(t=0\)), Chunaev 2017, CMT 2019, CMT 2020;
* every non-zero kernel in \(\operatorname{span}\{C,\bar C\}\) (MMV 1996, David–Léger).

Corollaries B′ and 6.4 are new for:
* \(K\) and \(\bar K\) themselves;
* the window \(t\in[-\sqrt2,-t_0]\), which contains \(t=-3/4\) (i.e. \(\Re K\)) and \(t=-1\);
* kernels \(\Re(aK+bC)\) that are not of the form \(\lambda\,k_t\circ R_\varphi\). Rotated and rescaled \(k_t\) have \(a\bar b^{3}\in\mathbb R\), so these are the kernels with \(a\bar b^3\notin\mathbb R\).

Say so in §8.

Add to §8:
* **G. David**, *Des intégrales singulières bornées sur un ensemble de Cantor*, C. R. Acad. Sci. Paris Sér. I 332 (2001) 391–396. A Calderón–Zygmund kernel adapted to a 1-dimensional self-similar Cantor set, bounded on \(L^2\) of that set. It shows that some structure of the kernel is indispensable; B's structure is \(\partial_{\bar z}^2K=-\pi\partial_z\delta_0\) together with homogeneity. B cites only Chousionis's gasket paper, which is in a different dimension.
* **B. Jaye, T. Merchán**, *The Huovinen transform and rectifiability of measures*, arXiv:2103.01155. For \(z^k/|z|^{k+1}\) (\(k=3\) gives \(\bar K\)): principal values plus positive finite upper density imply rectifiability, and \(L^2\)-boundedness plus vanishing spike \(\alpha\)-numbers imply rectifiability. Neither applies to self-similar sets, whose \(\alpha\)-numbers do not tend to 0.
* **P. Mattila**, survey arXiv:2112.00540. It contains no result of B's type, and states that "for which kernels \(L^2\)-boundedness implies almost everywhere convergence is open, even for AD-regular sets". This supports B's l. 818–820.

My searches (a citation index for works citing CM and CU, arXiv full-text queries, and the survey's bibliography) found no prior statement of Theorems B or B∞ or Corollaries B′ or 6.4, for \(K\) or for the window kernels.

**M4. Dependence on A is correctly labelled; one caution.**

The following rest on A's Theorem 5.1(d) / 5.2 (iii)⇒(i), the T(1) direction:
* Proposition 6.1 "\(\Leftarrow\)";
* §7.4;
* ledger 20.

I checked the part of A's argument that B uses:
* if \(\sup_\varepsilon\|T_\varepsilon1\|_{L^2}<\infty\), then cell testing holds via the rescaling \(\|T_\varepsilon1_{E_w}\|^2_{L^2(\mu|E_w)}=r_w\|T_{\varepsilon/r_w}1\|^2_{L^2(\mu)}\). This is twist-invariant because \(|\epsilon_w\zeta|=|\zeta|\);
* the far part has oscillation \(\le3\operatorname{diam}E\,\delta_0^{-2}\sum_k r_w/r_{w|k}=O(1)\) on \(E_w\);
* antisymmetry gives the weak boundedness property and \(T^t1=-T1\).

I found no problem there. A's Proposition 3.1 and Theorem 5.1(c) were not audited. None of Theorems B and B∞ or Corollaries B′ and 6.4 depends on them.

**M5. Rigour nits in `code_B/`; none affects any conclusion.**
* (i) `ssc_tools.attractor_diam` divides by \(\cos(\pi/362)\). With 181 directions on \([0,\pi]\) the half-spacing is \(\pi/360\), so the "upper bound" for \(\operatorname{diam}E\) can be low by a relative \(\le4\cdot10^{-7}\). Use \(\cos(\pi/360)\) or the exact hull diameter.
* (ii) §7.1 and `fourcorner_kt.py` use base point \(0\notin E\). The bound stays valid because \(0\in\operatorname{conv}E\) gives \(|y-0|\le\operatorname{diam}E\); say so.
* (iii) Rounding is not included in the bounds; the margins are \(\ge10^2\).

The independent bounds in §4 are about \(10^5\) times tighter and agree.

**M6. Lemma 3.6, "alternative proof".** The projection argument is only sketched. The main proof (Hurewicz–Wallman sum theorem, and the fact that a 0-dimensional closed set does not separate \(\mathbb R^2\)) is complete. Label the alternative [sketch] or delete it.

**M7. Theorem B∞ Step 2: presentation and literature.**
* Make explicit that the \(\epsilon_L\) are \(\mathbb R\)-linear isometries of \(\mathbb C\cong\mathbb R^2\), hence so are the \(P_k\). The difference formula uses this linearity.
* The Lipschitz bound \(3\delta^{-2}\) for \(F\) on \(E_a\) uses (1.2) in its algebraic form \(|K(u)-K(u')|\le(2|u|^{-2}+|u|^{-1}|u'|^{-1})|u-u'|\). This holds with no condition on the segment \([u,u']\); checked.
* The step is the measurable-Livšic argument for an affine-isometric cocycle (values in the Euclidean motion group) over a full shift with Bernoulli measure. Cf. Parry–Pollicott (J. London Math. Soc. 1997, compact Lie group extensions), Pollicott–Walkden (Trans. AMS 2001, connected Lie groups) and Nicol–Pollicott (Bull. London Math. Soc. 1999, some non-compact groups including Euclidean-type groups). I cite these from memory and did not re-read them.
* The only dynamical input B needs is ergodicity of the natural extension, which here is a two-sided Bernoulli shift. No mixing or other hypothesis is missing. Citing one of these papers as context would help readers.

**M8. Ledger hygiene.** After this audit, items 9, 10, 16e and 16g ("unaudited") can be marked as audited (valid). Item 11 needs the new justification of M1. Item 6 should say "closed and a countable union…", as in Lemma 3.6.

## 2. Verification record

### 2.1 CM Theorem 2.3, Lemma 2.4 and Cotlar (task item 1)

*Statement (arXiv:1012.2281, Thm 2.3, label `unb`).*
* Hypotheses: maps \(S_i=\tau_{q_i}\circ\delta_{r_i}\) (translations composed with dilations; no rotations); a separated self-similar set \(C\) of dimension \(s\); \(K_\Omega=\Omega/d^s\) with \(\Omega\) real, continuous and 0-homogeneous.
* Conclusion: if \(\int_{C\setminus C_w}K_\Omega(x,y)\,d\mathcal H^s\ne0\) for a fixed point \(x\) of \(S_w\), then \(T^*\) is unbounded on \(L^2(\mathcal H^s\lfloor C)\) and \(\|T^*1\|_\infty=\infty\).

*Proof structure.*
1. Without loss of generality the integral is \(\eta>0\). Change of variables gives \(m\eta\) on \(C\setminus C_{w^m}\).
2. By continuity, the integral exceeds \(M\) on a deep cylinder \(C^2\).
3. Splitting: each remaining cylinder of the same generation receives a captured copy of \(C^2\), and the uncaptured mass after \(n\) rounds is \((1-\lambda)^n\mu(C)\). The paper concludes "\(>\frac12\)", but the argument gives \(T^*_C1>M\) on mass \(\ge1-(1-\lambda)^n\) for every \(n\) (M2).
4. Lemma 2.4 (`compop`): \(|\int_{C_w\setminus C_v}K\,d\mu|\le|\int_{B(p,2\operatorname{diam}C_w)\setminus B(p,2\operatorname{diam}C_v)}K\,d\mu|+A_C\) for \(p\) near \(C_v\). So \(T^*_C1\le2T^*1+A_C\).

*B's extension (Lemma 2.1).*
* For \(w\in W_0\), change of variables gives \(k\Phi(w)\) on \(E\setminus E_{w^k}\) (\(\epsilon_w=\mathrm{id}\)), of modulus \(k|\Phi(w)|\).
* In the splitting, transported pieces become \(\epsilon_v(\cdot)\), with the same modulus. \(T^*_C\) is defined with moduli.
* The separation constant and Lemma 2.4 are purely geometric.
* Cotlar's inequality for odd standard kernels on AD-regular measures: \(T\) bounded implies \(T^*\) bounded on \(L^2\), hence \(T^*1\in L^2\). This contradicts \(T^*1=\infty\) a.e.

*The real-kernel case with rotations* (Corollary B′ Step 1). The capture word \(t_g\) with \(L_{t_g}=g^{-1}\) (it exists because \(G\) is finite) restores \(k\circ L_{vt}=k\). The captured proportion is \(\ge\lambda\min_g r_{t_g}\). Correct.

### 2.2 Every AD-regular \(\mu'\) with support \(E\) (task item 6)

Two AD-regular 1-measures with the same support are comparable, with \(d\mu'/d\mu\in[C^{-1},C]\) by Besicovitch differentiation. Write \(T^{\mu'}_\varepsilon g=T^\mu_\varepsilon(gf)\) with \(f=d\mu'/d\mu\); multiplication by \(f^{\pm1}\) is bounded on \(L^2\). So boundedness on \(L^2(\mu')\) is equivalent to boundedness on \(L^2(\mu)\), and the claims cover every such \(\mu'\), not only \(\mathcal H^1|_E\). The SSC also rules out the non-OSC case: by Schief, \(\mathcal H^1(E)=0\) when OSC fails, so no AD-regular 1-measure lives there. B's "only OSC with touching cells remains" is correct.

### 2.3 Lemmas 3.0–3.9 (task item 2)

* **3.0.** Uniqueness of a maximiser of a linear functional on \(P\) propagates under \(S_j^{-1}\), because \(S_j(P)\subset P\). The directions stay in the finite orbit \(G e^{i\theta_0}\), so some \(e_p\) repeats and \(e_p=S_u(e_p)\). Then \(J=u^{|G|}\) has \(L_J=\mathrm{id}\). Correct.
* **3.1–3.3.** The disjoint decompositions and change of variables are correct (\(\epsilon_{J^m}=\mathrm{id}\)). The series converge uniformly, with terms \(\le3\delta_J^{-2}r_J^l\operatorname{diam}E\). Density of \(\{S_uv_{J'}:u\in W_0\}\) holds via \(t\) with \(\epsilon_t=\epsilon_w^{-1}\).
* **3.4.**
  * (a) Mass bookkeeping is correct, and \(\nu_J(B(v_J,\rho))\le\rho/(c_1(1-r_J))\).
  * (b) The shells are disjoint from \(E\), at distance \(\ge\delta_J\), and locally finite.
  * (c) The shell identity follows from \(K(S_J^{-l}a-S_J^{-l}b)=r_J^l\chi_J^{-l}K(a-b)\), which I recomputed.
  * (d) Subtracting \(K(v_J-y)\) gives absolute convergence: shell \(m\) has mass \(r_J^{-m}\) at distance \(\asymp r_J^{-m}\), and the integrand is \(O(r_J^{2m})\). Writing \(K(z-y)=(\bar z-\bar y)(z-y)^{-2}\) gives the bianalytic form \(A_J+\bar zB_J\) with \(A_J,B_J\) holomorphic on \(U_J\). The function is in \(L^1_{\rm loc}\).
* **3.5 (what is used).** Only that \(E\) is a self-similar set, for any IFS of similarities, and is not contained in a line. Pure unrectifiability and separation are **not** used.
  * Blow-up at \(x=S_{w_n}y_n\) gives \(P_d(L_*(y-y_*))=0\) on \(E\), so \(E\) lies in \(\le d\) lines through \(y_*\).
  * A small cell around a point of one line, away from the others, then lies in one line, so \(E\) lies in a line. Contradiction.
  * It is fully proved.
* **3.6.** Correct, by the cited dimension theory (M6 concerns only the alternative sketch).
* **3.7.** \(g=\bar z/z\) is bounded and 0-homogeneous, and its distributional derivatives are pointwise, since the boundary terms are \(O(\varepsilon)\). So \(\partial_zg=-K\) and \(\partial_{\bar z}g=1/z\), and \(\partial_{\bar z}^2K=-\partial_z\partial_{\bar z}(1/z)=-\pi\partial_z\delta_0\). I also checked it directly: \(\partial_{\bar z}K=\mathrm{p.v.}\,z^{-2}=-\partial_z(1/z)\), and the circle terms vanish because \(\oint e^{-2i\theta}d\theta=0\).
* **Step 4.** The subtracted constants integrate against \(\partial^2_{\bar z}\varphi\) to 0, Fubini is justified by \(\nu(B(0,R))\lesssim R\), and Weyl's lemma applies. Since \(\sigma\) is concentrated on a null set, \(\sigma=0\). Correct.
* **3.8.** The closed convex hull of \(C_J\) is \(v_J+\mathbb R_+(P-v_J)\), which lies in the half-plane exposed at \(v_J\). The point \(q_t\) with \(t>1\) lies outside it. Correct.
* **3.9.** The commutator is the translation by \(\tau=(1-r_J)(1-r_{J'})(v_J-v_{J'})\), which I recomputed, and \((S_J)_*\nu_J=r_J^{-1}\nu_J\). Invariance along \(\mathbb R\tau\) gives \(\nu=\mathcal L^1\otimes\rho\), and \(\mathcal H^1(E\cap\ell)=0\) gives \(\nu(C_J)=0\). Correct.

### 2.4 Corollary B′ (Huovinen's kernel is its non-elliptic case)

* Real parts of all identities in §3 hold because the identities are \(\mathbb R\)-linear in the kernel.
* \(\Re H\equiv c\) on \(V\). Writing \(H=c+ih\), we get \(\partial^2_{\bar z}h=\partial_z^2h=0\), so \(h=c_0+c_1z+c_2\bar z+c_3|z|^2\). The local argument (\(\alpha''+\bar z\beta''=0\Rightarrow\alpha''=\beta''=0\)) is correct.
* This gives \((a\partial_z-b\partial_{\bar z})\sigma=0\).
* If \(|a|=|b|\), with \(b/a=e^{i\beta}\), the operator is \(-ia\,e^{i\beta/2}(\sin\frac\beta2\,\partial_x+\cos\frac\beta2\,\partial_y)\), a real directional derivative. For \(k_{-1}\) (\(a=\frac14\), \(b=-\frac14\)) it is a multiple of \(\partial_x\).
* Translation invariance then gives \(\sigma=dt\otimes\tau\). B proves \(\mathcal H^1(E\cap\ell)=0\) for every line, with any linear group, by a cell-density point plus upper semicontinuity, and this forces \(\tau=0\). Correct.

### 2.5 Theorem B∞ (task item 3)

* **Step 1.**
  * \(A_N=F+\frac{N-1}NUA_{N-1}\), and \(\|A_N-A_{N-1}\|\le2B/N\).
  * \(U\) is the adjoint of \(\varphi\mapsto\sum_jr_j\epsilon_j^\top(\varphi\circ S_j)\), which is an \(L^1\)-contraction because \(r_j\int\varphi\circ S_j\,d\mu=\int_{E_j}\varphi\,d\mu\).
  * So \(U\) is weak-* continuous, and uniqueness of weak-* limits gives \(h=F+Uh\). Correct.
* **Step 2.**
  * \(h(z_{k-1})=\epsilon_{a_k}^{-1}(h(z_k)-F(z_k))\) requires (6.2) only at \(z_k\), \(k\ge1\).
  * Iterating gives \(h(z)=P_n^{-1}h(z_n)-\sum_{k\le n}P_k^{-1}F(z_k)\) with \(P_k^{-1}=\epsilon_{a_1}^{-1}\cdots\epsilon_{a_k}^{-1}\).
  * The Lipschitz sum is bounded by \(c_F|z-z'|\) with \(c_F=3\delta^{-2}r_{\max}/(1-r_{\max})\); correct.
  * \(\Theta(a,z)=(\sigma a,S_{a_1}z)\) is the right shift on two-sided sequences \(\dots a_2a_1.z_1z_2\dots\) with the two-sided Bernoulli\((r_j)\) measure, hence ergodic.
  * Null sets: \(\{z_k\in N\}=\Theta^{-k}(\Sigma\times N)\) is null. Return frequencies \(>\frac12\) for both points give common returns of positive density.
  * Uniform continuity on \(Q\) then gives Lipschitz on the full-measure, dense set \(\Omega_a\).
  * Extension: both sides of \(\tilde h=F+U\tilde h\) are continuous, because first-level cells are clopen. They agree a.e. because \(\mu(\sigma^{-1}N)=\sum r_j\mu(N)\), and \(\operatorname{supp}\mu=E\), so they agree everywhere. Correct.
  * Compared with the Livšic theorems in the literature, see M7: no missing ergodicity or mixing hypothesis.
* **Step 3.**
  * Iterating \(|J|\) times on \(E_J\) gives \(\tilde h=F_J+\chi_J\tilde h\circ S_J^{-1}\). I checked \(|J|=2\) by hand, including the reflection case \(\epsilon_j^2=\mathrm{id}\).
  * Then \(G_J=\tilde h(v_J)-\tilde h\), using continuity at \(v_J\) and \(|\chi_J|=1\).
  * The spiral shells carry exactly the phase \(\chi_J^{-l}\), so \(\nu_J\) stays positive. Correct.
* **Step 4.**
  * Steps 3–4 of §3 give \(\nu_J=\nu_{J'}\).
  * The translations \(a_J^n\tau\), \(n\in\mathbb Z\), generate a closed subgroup \(\Gamma\) whose identity component \(V\ne0\) satisfies \(a_JV=V\). So \(V=\mathbb C\) if \(\omega_J\ne\pm1\), and \(V=\mathbb R\tau\) otherwise.
  * In either case Remark 3.9.3, or Lebesgue measure, gives a contradiction. Correct.

### 2.6 Proposition 6.3 and MMV (task item 4)

* The closure of the semigroup \(\{L_w\}\) is a compact subgroup of \(O(2)\). If it is infinite it contains \(SO(2)\).
* Self-similarity and homogeneity give \(\|T_{k\circ L_w,\varepsilon}\|\le\sup_{\varepsilon'}\|T_{k,\varepsilon'}\|\). Dominated convergence, at fixed \(\varepsilon\), passes this to \(k\circ g\) for every \(g\) in the closure.
* Averaging \(e^{ij\varphi}T_{k\circ R_\varphi,\varepsilon}\) over \(\varphi\) isolates the four modes, with frequencies \(-3,-1,+3,+1\) for \(aK,bC,c\bar K,d\bar C\). The norms are bounded by the supremum.
* MMV (Ann. Math. 1996): an AD-regular \(\mu\) with bounded Cauchy transform is uniformly rectifiable. That contradicts pure unrectifiability, so \(b=d=0\).
* \(T_{\bar K}f=\overline{T_K\bar f}\), so the remaining case reduces to Theorem B∞. Correct.

### 2.7 The remaining claims

* **Proposition 5.1.** For a sector of opening \(\le\pi/3\), \(e^{-3i\theta}\) lies in a closed half-plane. Equality would need mass on the two edge rays, which is excluded by \(\mathcal H^1(E\cap\ell)=0\). Correct.
* **Corollary 6.2.** \(T^{(k|w|)}1(x_w)=\Phi(w)(1-\chi^k)/(1-\chi)\). The multiples of a non-zero angle cannot jump over an arc of length \(2\pi/3\). Correct.
* **Remark 4.2.** \(\partial_{\bar z}^{n+1}K_n=(-1)^n\pi\partial_z^n\delta_0\). I checked the constant via \(\partial^n_{\bar z}K_n=n!\,z^{-n-1}\) off 0 and \(z^{-n-1}=\frac{(-1)^n}{n!}\partial_z^n(1/z)\). Non-vanishing also follows from hypoellipticity and homogeneity.
* **Lemma 7.1.** The map \(T\) permutes letters coordinatewise, so it preserves the uniform Bernoulli measure. Correct.

## 3. Huovinen's example (task item 5)

### 3.1 Construction (PAMS 129 (2001), §3)

* Start with \(I_0=\{[0,1]\}\), \(m_0=1\), and \(m_{k+1}>(16^{k+4}m_0\cdots m_k)^2\).
* For odd \(n\): \(I_n=I_{n-1}\cup\{J+i\operatorname{diam}(J)/m_n\}\), i.e. each segment is duplicated at height \(\operatorname{diam}J/m_n\).
* For even \(n\): each \(J=[x,y]\) is replaced by \(J_l=[x+\frac{2l-1}{2m_n}(y-x),\,x+\frac{2l}{2m_n}(y-x)]\), \(l=1,\dots,m_n\). These are the even-numbered pieces among \(2m_n\) equal pieces.
* Lengths: \(\lambda_{2n}=\lambda_{2n+1}=2^{-n}(m_0m_2\cdots m_{2n})^{-1}\).
* Gaps: the minimal gap \(d_n\) between different intervals is \(\lambda_n\) for even \(n\) and \(\lambda_n/m_n\) for odd \(n\), and \(d_{k+1}\le4^{-k}d_k^2\).
* \(E\) is the Hausdorff limit, with \(\operatorname{dist}(E,E_n)\le2d_{n+1}\), and \(\mu=\lim\mu_n=\mathcal H^1|_E\).
* \(E\) is AD-regular, and purely unrectifiable because both coordinate projections are null.
* Principal values exist on \(F=\bigcup_kF_k\), which has full measure by Borel–Cantelli on the endpoint neighbourhoods, whose relative mass is \(\sim2^{-n}\).
* The kernel class (2.1)–(2.4) contains \(\Re z/|z|^2-(\Re z)^3/|z|^4=xy^2/|z|^4=-k_{-1}\).

### 3.2 \(E\) is not self-similar, and cannot be regrouped into a self-similar set

**Lemma.** Let \(A\) be the attractor of any finite IFS of similarities, not contained in a line, and let \(w(A)>0\) be its minimal width. Then for every \(x\in A\) and \(0<r\le\operatorname{diam}A\), the set \(A\cap B(x,r)\) is not contained in any strip of width \(<c_Ar\), where \(c_A=r_{\min}w(A)/\operatorname{diam}A\).

*Proof.* Take the shortest prefix \(u\) of a coding of \(x\) with \(r_u\operatorname{diam}A\le r\). Then \(A_u\subset B(x,r)\) and \(w(A_u)=r_uw(A)\ge r_{\min}w(A)\,r/\operatorname{diam}A\). ∎

**Huovinen's \(E\) violates this at every point.** Take \(n\) even, \(x\in E\) and \(r=d_n/2\).
* Every \(y\in E\cap B(x,r)\) is within \(2d_{n+1}\) of some \(J'\in I_n\), and \(x\) is within \(2d_{n+1}\) of some \(J\).
* Then \(\operatorname{dist}(J,J')<d_n/2+4d_{n+1}<d_n\), so \(J'=J\).
* Hence \(E\cap B(x,r)\) lies in a horizontal strip of width \(4d_{n+1}\le4^{1-n}d_n^2=o(r)\).

Consequences:
* Applied to any \(A\subset E\) that is an attractor, with \(x\in A\) and \(r\le\operatorname{diam}A\), this shows that no non-collinear subset of \(E\) is the attractor of a similarity IFS.
* A collinear subset has \(\mathcal H^1\)-measure 0, since \(E\) is purely unrectifiable.
* Regrouping an IFS (passing to the maps \(S_w\), \(|w|=k\)) does not change the attractor.

So Huovinen's set is not, and cannot be grouped into, an SSC self-similar set. **Corollary 6.4 is consistent with Huovinen; there is no error to locate.** The only defect is the logic of ledger 11 (M1).

### 3.3 Freezing \(m_n\equiv m\) gives SSC self-similar sets on which \(k_{-1}\) is unbounded

One odd step followed by one even step with \(m_n=m\) is exactly the IFS
\[H_m:\quad S_{l,\varepsilon}(z)=\frac z{2m}+\frac{2l-1}{2m}+\frac{i\varepsilon}m,\qquad l=1,\dots,m,\ \varepsilon\in\{0,1\}.\]
It has \(2m\) maps of ratio \(1/(2m)\), so \(\sum r=1\), and no rotations.

*Basic properties.*
* \(H_m\subset[\frac1{2m-1},1]\times[0,\frac2{2m-1}]\).
* The pieces are separated horizontally by about \(\frac1{2m}\) and vertically by \(\frac{2m-2}{m(2m-1)}\). So SSC holds for \(m\ge2\); \(m=1\) gives the segment \([1,1+2i]\).
* \(H_m\) is non-collinear for \(m\ge2\).

*A sign argument shows CM's theorem applies directly.*
* The fixed point of \(S_{m,0}\) is \(1=\max\Re\) on \(H_m\).
* \(xy^2/|z|^4\ge0\) on \(\{x\ge0\}\), with equality only on the axes.
* \(H_m\cap\{\Re=1\}\) and \(H_m\cap\{\Im=0\}\) are sub-attractors of dimension \(\frac{\log2}{\log2m}\) and \(\frac{\log m}{\log2m}\), both \(<1\), hence \(\mu\)-null.
* So \(\Phi_{xy^2/|z|^4}((m,0))>0\) strictly, and \(T_{k_{-1}}\) is unbounded on \(L^2(\mathcal H^1|_{H_m})\) by CM Thm 2.3 verbatim, with no numerics needed. This independently confirms Corollary B′ in the non-elliptic case \(|a|=|b|\).

*Values* (`code_hostile_B/indep_cm.txt`, rigorous bounds \(\le10^{-8}\)):

| \(m\) | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| \(\Phi_{xy^2/\lvert z\rvert^4}((m,0))\) | 0.175456 | 0.217723 | 0.233304 | 0.244683 | 0.248832 |

*Why Huovinen needs non-stationary scales.*
* The corner value does not decay as \(m\to\infty\); it appears to approach about \(1/4\). The endpoint obstruction is scale-invariant and of size \(O(1)\) per scale.
* Huovinen escapes only because the relative mass of endpoint neighbourhoods at step \(n\) (\(\sim2^{-n}\)) is summable, which is non-stationary.
* A self-similar set has stationary scale statistics: by ergodicity a.e. point sees endpoint configurations at a positive frequency of scales. This is exactly CM's mechanism.

*Vanishing words.* \(H_m\) is invariant under the half-turn \(\psi(z)=\frac{2m+2i}{2m-1}-z\), since \(\psi S_{l,\varepsilon}\psi^{-1}=S_{m+1-l,1-\varepsilon}\). So \(\Phi(u\,\psi(u))=0\) for odd kernels; for example \(\Phi((1,0)(m,1))\) is at most \(10^{-10}\) numerically. This is the analogue of B's zero length-2 words on the four-corner set.

## 4. Numerics (`code_B/`)

### 4.1 Reruns

Copies of B's scripts are in `code_hostile_B/rerun_B/`, so that `code_B/` was not overwritten. All runs used `nice -n 10` and at most 2 threads, and the outputs were compared byte-for-byte with B's:

| script | result |
|---|---|
| `fourcorner_kt.txt` | identical |
| `twisted_sum_identity_check.txt` | identical |
| `h7_all_vertex_tests.txt` | identical, including the energy line |
| `twisted_scan_T3.txt`, rows \(\alpha=0\) and \(\alpha=(3-\sqrt5)\pi\) at \(L=8\) (`t3_spot.py` / `t3_spot.txt`) | identical (0.05942, 0.05085) |

### 4.2 Independent check (`code_hostile_B/indep_cm.py`, output `indep_cm.txt`)

This is a new implementation, sharing no code with `code_B/`. It uses:
* second-order barycentric quadrature: each cell \(E_u\) is replaced by its mass at its exact barycentre \(S_u(c)\), so the first-order Taylor term integrates to 0;
* the exact cell second moment \(r_u^3V\), with \(V=\sum r_j|S_jc-c|^2/(1-\sum r_j^3)\);
* rigorous Taylor remainders \(5|h|^2/\rho^3\) for \(K\) (from \(|K_{zz}|+2|K_{z\bar z}|+|K_{\bar z\bar z}|=10/|z|^3\)) and \(|h|^2/\rho^3\) for \(C\);
* a rigorous diameter bound from the exact hull diameter;
* adaptive refinement.

Results compared with B's:

| quantity | B (bound) | independent (bound) |
|---|---|---|
| four-corner \(\Phi_K(1)\) | \(-0.0026042(1+i)\) (\(6.6\cdot10^{-6}\)) | \(-0.002604204(1+i)\) (\(2.4\cdot10^{-11}\)) |
| four-corner \(\Phi_C(1)\) | \(0.2313367(1-i)\) | \(0.231336726(1-i)\) (\(4.8\cdot10^{-12}\)) |
| four-corner \(\Phi_K(14)\), \(\Phi_C(14)\) | \(0.0031971\), \(0.5285723\) | \(0.003197078\), \(0.528572326\) |
| \(t_*\) (vertex-1 test for \(k_t\) vanishes) | \(-0.747186\) | \(-0.747185700\) (\(\pm3\cdot10^{-11}\)) |
| \(\Phi_{k_{t_*}}(14)\) | \(2.287\cdot10^{-3}\) (\(4.5\cdot10^{-6}\)) | \(2.2868306\cdot10^{-3}\) (\(2\cdot10^{-11}\)) |
| H7 \(r_0^*\) | \(0.176417\pm5\cdot10^{-6}\) | \(0.1764167006\pm1.7\cdot10^{-10}\) |
| H7 at \(r_0^*\): \(\Phi_K(02)\), \(\Phi_K(06)\), \(\Phi_K(01)\) | \(-0.10223\), \(-0.05240\), \(-0.011688i\) | \(-0.102228378\), \(-0.052399490\), \(-0.011687595i\) (\(\le3\cdot10^{-10}\)) |
| H7 centre word, \(\Phi_K(03)\) | 0 (symmetry) | \(<3\cdot10^{-10}\) |

The symmetry claims of §7.1 are exact consequences of \(K(iy)=iK(y)\), \(C(iy)=-iC(y)\), \(K(\zeta y)=-K(y)\) for \(\zeta=e^{i\pi/3}\), and conjugation invariance; I re-derived them. In particular the rank deficiency 2 of the four-corner vertex matrix is exact: corners \(v\) and \(-v\) give opposite rows.

### 4.3 B's error bounds and what was not re-checked

* B's first-order bounds are correct apart from M5. Specifically: (1.2) holds algebraically; the cells are bounded by \(r_uD\) with \(D\ge\operatorname{diam}E\); and \(\operatorname{dist}-\text{cell}\) is a lower bound for the distance.
* Not re-checked: the other §7.3 tables (H6, H7, H7\((\alpha,\beta)\), H6alt, H6refl, Sq4). They are [numerical] illustrations, and no theorem depends on them. The values quoted in §0 and §7.3 for T3 match `twisted_scan_T3.txt`.

## 5. Literature and novelty record (task item 7)

* **CM** (Crelle 691 (2014), arXiv:1012.2281): a criterion, rotation-free, \(\Omega\) real. B's account is accurate.
* **CU** (Indiana 64 (2015), arXiv:1309.6242): for real-analytic \(\Omega\) on rotation-free separated sets, symbolic principal values diverge a.e. and \(T^*\) is unbounded on \(L^\infty\). The kernels meeting the criterion are open and dense. There is no \(L^2\) statement for a given kernel. B's account is accurate.
* **David** (CRAS 2001) and **Chousionis** (Publ. Mat. 2009): bounded Calderón–Zygmund kernels built to fit self-similar sets (David's is 1-dimensional). David's is missing from B (M3).
* **Jaye–Merchán** (arXiv:2103.01155): the Huovinen transform \(z^k/|z|^{k+1}\). Not applicable to self-similar sets; missing from B (M3).
* **Mattila's survey** (arXiv:2112.00540) lists the state of the art up to 2021, including CMPT, Chunaev, CMT, Huovinen 2001, Jaye–Nazarov, David 2001 and Chousionis 2009. It contains no result of the type of Theorem B or Corollary 6.4.
* **Mateu–Prat** (arXiv:1912.11257) and **Jaye–Vempati** (arXiv:2210.09522): higher dimensions or even kernels; a different setting.
* Works citing CM are mostly in Heisenberg or Carnot groups; works citing CU are few. None proves \(L^2\)-unboundedness of a fixed planar kernel on a whole class of self-similar sets.

**Conclusion.** The novelty claims are plausible for \(K\), \(\bar K\), the window kernels and the phase-shifted combinations (M3). The search is not exhaustive.

## 6. Recommended edits (checklist for B)

1. §0 l. 55–56, §8 l. 836–837 and ledger 11: replace the Huovinen inference with route (a) or (b) of M1, and quote his result precisely (principal values a.e. on \(E\); \(L^2\) on \(F\subset E\)). The coordinator may want to fix `NOTE.md` l. 53–54 and S5 in `blind_statements_B.md` the same way.
2. Proposition 6.1, Lemma 2.1 and Corollary B′ Step 1: state "\(T^*_C1=\infty\) \(\mu\)-a.e., hence \(T^*_K1=\infty\) a.e. and principal values fail a.e." (M2).
3. §8: add David 2001, Jaye–Merchán 2021 and Mattila 2021. Qualify "new" for the \(k_t\) family outside the window and for the Cauchy modes (M3).
4. `ssc_tools.attractor_diam`: use \(\cos(\pi/360)\). §7.1: note that \(0\in\operatorname{conv}E\) justifies base point 0 (M5).
5. Lemma 3.6: label the projection proof [sketch] (M6). Theorem B∞ Step 2: note \(\mathbb R\)-linearity and add a Livšic reference (M7).
6. Ledger: update the "unaudited" tags (M8).

## 7. Files

* `code_hostile_B/indep_cm.py` → `indep_cm.txt`: independent CM-integral certificates (four-corner set, H7, fixed-\(m\) Huovinen sets \(H_m\)).
* `code_hostile_B/rerun_B/`: copies of B's scripts and their regenerated outputs, plus `t3_spot.py` → `t3_spot.txt`.
