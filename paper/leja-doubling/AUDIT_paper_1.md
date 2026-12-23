Curated by Paata Ivanisvili

# Paper audit 1: `paper/leja-doubling`

*Lebesgue constants of Leja points on polygons and on sets with doubling equilibrium measure* (problem N162).

- Audited file: `main.tex`, md5 `71ffccf8c36d7555330ab99835e408f7` (12:56 PT), unchanged from start (13:37 PT) to end of the audit.
- Fixes: `code_audit1/fixes.diff`, md5 `0a4a462f111ebb4b66f4e5847364bcf1`. It applies with `patch -p1` in the paper folder. Three runs of pdflatex on the patched file give no warnings, no undefined references and no overfull or underfull boxes; the PDF still has 11 pages. The unpatched file also builds cleanly.
- Rules: `/tmp/coord/RULES_PAPERAUDIT4.md`, `/tmp/work/RULES_PAPER.md`, `/tmp/work/RULES_PAPER3.md`. I did not open the other auditor's files.

## Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 5 (M1–M5, all in the diff). There is one note without a diff (N1: the theorem number cited for Jerison–Kenig could not be checked here).

The four statements in bold in `STATUS.md` were checked line by line:

| Statement | Verdict |
|---|---|
| Proposition 6.2 (any starting point) | proof complete and correct |
| Remark 7.1 (polygonal arcs, bent segments) | correct; one sentence of the proof of (1.4) needs a change at end points (M2) |
| Remark 7.2 (quasicircles) | correct; the step "one arc after the other" must compare each arc with the union of the earlier ones, and the two arcs must be added (M3); citation number unchecked (N1) |
| Proposition 8.1 (Key Lemma at a vertex) | proof complete and correct, once $x_0$ is required to be an end point of both segments (M1) |

I also read the proofs of Theorem 1 and Corollary 2 line by line and found no error. These were checked twice before, in the hostile audit and the blind reconstruction of the target.

## 1. The four statements without an earlier check

### 1.1 Proposition 6.2: complete and correct

The statement: Theorem 1 holds if $x_0\in K$ is arbitrary and $x_j\in\Gamma$ for $j\ge1$; for $\tau=1$, for every Leja sequence.

- *"All that precedes the proof of Theorem 1 holds for arbitrary nodes in $K$."* True. Lemma 2.3 and (2.6) use only $x_j\in K$. Lemma 2.4 uses (2.6) and (2.5) for points within $\delta$ of a node. Lemma 3.1 uses that the centres $\zeta,x_i$ lie in $K$, so that the exit points $X_j$ are within $\delta$ of $K$. Lemma 4.1 and Lemma 5.1 do not use where the nodes are. Proposition 6.1 needs $a_0\in\Gamma$ and the local law (2.8), which holds for nodes anywhere in $K$. In the proof of Theorem 1, $x_l\in\Gamma$ is used only in the step after (6.4) (the choice $a_0=x_l$). The four claims (i)–(iv) and the case of small $n$ do not use it.
- *Reduction to (6.6).* Apply Proposition 6.1 to the points in the definition of $H_\Gamma$ with $a_0\in\Gamma$ nearest to $z_0$. Together with Lemma 2.4, this gives $H_\Gamma\le C+C(\log n)^{q/2}(H+1)^{1/2}+C(\log n)^{-2}H$. With (6.6), this is the displayed inequality. Since $q\ge3$, the term $C\log n$ is absorbed into $C(\log n)^q$; $h_0=0$ takes care of $m=0$.
- *Case $|z-x_l|<2\delta$ for a close node.* The function $u=\log|w_m/(\cdot-x_l)|$ is harmonic in $D(x_l,8\delta)$ by (2.6). The minimum principle on $\overline D(x_l,2\delta)$ and $|z-x_l|\ge\delta$ give $-\log|w_m(z)|\le\log2+\max_{|z_0-x_l|=2\delta}(-\log|w_m(z_0)|)$. Next, $mg(z)\le1$ by (2.5), and $1+\log2\le2$. The points $z_0$ are at distance at most $3\delta+2\delta$ from $\Gamma$, exactly $2\delta$ from $x_l$ and more than $6\delta$ from the other nodes. So $h_m(z_0)\le H_\Gamma$.
- *Bounds on the circles and on $\Gamma$.* If $x_0$ is not close, then $|x_0-x_l|>8\delta$ gives distance $>6\delta$ to the circles about the close nodes, and distance $>3\delta\ge2\delta$ to $\Gamma$. So $h_m\le H_\Gamma$ on the circles $|y-x_l|=2\delta$ about the close nodes, and at the points of $\Gamma$ that are at distance $\ge2\delta$ from the close nodes.
- *The domain $O'$.* A boundary point of $O'$ either lies on $\Gamma=\partial O$, and then it is a limit of points at distance $>2\delta$ from the close nodes, or it lies in $O$ at distance exactly $2\delta$ from a close node. So $h_m\le H_\Gamma$ on $\partial O'$. No node lies on $\partial O'$, so $h_m$ is continuous on $\overline{O'}$.
  - If all nodes in $O$ are close, then $O'$ contains no node. In $O$ the function $g$ is harmonic: it is the Green function if $O=\Omega\cup\{\infty\}$, with a harmonic extension of $h_m$ to $\infty$, and it is $0$ in a bounded component. The maximum principle applies on each component of $O'$.
  - Otherwise the only node in $O'$ is $x_0$. Since $x_0\in K$ and $x_0\notin\Gamma$, the set $O$ is a bounded component and $g=0$ there. The function $h_m+\log|\cdot-x_0|=b_m-\log|w_m/(\cdot-x_0)|$ is harmonic in $O'$. On $\partial O'$, $\log|y-x_0|\le\log d$, because $\overline O\subset\C\setminus\Omega$, which has diameter $d$. Finally $|z-x_0|\ge\delta$, so $h_m(z)\le H_\Gamma+\log(d+1)+\log\frac1\delta$, and $\log\frac1\delta=\kappa_1\log n$.
- The points $z$ that lie on a circle about a close node or on $\Gamma$ are covered by the sentence "If $z$ is a point of this kind, we are done". Every other $z$ with $|z-x_l|\ge2\delta$ for all close nodes lies in $O'$. So all cases are covered.
- *The last sentence of the statement.* For $\tau=1$ every $x_m$, $m\ge1$, lies on $\Gamma$, by the maximum principle on the interior of $\C\setminus\Omega$ (Section 1.2). This is correct.

No gap.

### 1.2 Remark 7.1 (polygonal arcs): correct, MINOR M2

- $\Omega=\C\setminus\Gamma$ is connected, and $\Gamma=\partial\Omega$. Condition (1.3) holds with $c_0=\frac12$ because $\Gamma$ is connected.
- *Interior vertex.* The two sectors have opening $\pi\theta^\pm$ with $\theta^++\theta^-=2$. In each sector, $\xi=(z-v)^{1/\theta^\pm}$ and the reflection principle give a contribution to $d\mu/ds$ comparable to $|z-v|^{1/\theta^\pm-1}$ on that side. The sum of the two contributions is comparable to $|z-v|^{\min(1/\theta^+,1/\theta^-)-1}=|z-v|^{1/\max(\theta^+,\theta^-)-1}$. Since $\max\in[1,2)$, the exponent lies in $(-\frac12,0]$.
- *End point.* The slit sector has $\theta=2$, which gives the exponent $-\frac12$ from each side.
- *Proof of (1.4).* The proof of Corollary 2 carries over. The case $|a-v|\ge4r$ is unchanged. The length of $\Gamma\cap D(a,r)$ is at least $r$ because $\Gamma$ is connected and $r\le r_1\le d/2$. In the case $|a-v|<4r$, at an end point $v$ the set $\Gamma\cap D(v,6r)$ is **one** segment, not "two segments with the end point $v$". The bounds $\mu(D(a,2r))\le Cr^{1+\vartheta}$, with $\vartheta=-\frac12>-1$, and $\mu(D(a,r))\ge cr^{1+\vartheta}$ hold as before. The segment of length $r$ from $a$ away from $v$ exists for small $r_1$. "The proof is the same" is right up to this word. Fix M2 adds one sentence.
- *Known case.* For the bent segment with angle $\varphi$, the chord directions fill an angle of size $\pi-\varphi$. So the reference to [PL, Theorem 2], which needs at most $\pi/4$ according to Section 1.3, covers $\frac{3\pi}4\le\varphi\le\pi$. This is consistent.

### 1.3 Remark 7.2 (quasicircles): correct, MINOR M3, note N1

- *Ahlfors' condition.* Take $r$ so small that $2A_0r$ is less than half the diameter of $\Gamma$. For $w\in\Gamma\cap D(a,2r)$ the subarc of smaller diameter between $a$ and $w$ has diameter at most $2A_0r$. The union of these subarcs that leave $a$ in one direction is an arc from $a$ of diameter at most $2A_0r$. This gives the two arcs.
- *$J$ and the division points.* $J$ ends at the first point at distance $r/2$, so $\diam J\ge r/2$ and $J\subset\overline D(a,r/2)\subset D(a,r)$. Each later arc lies in the closed disc of radius $r/4$ about its starting point, so its diameter is at most $r/2$. Two division points are joined inside $I$ by an arc of diameter at least $r/4$. For small $r$ this is the subarc of smaller diameter. So Ahlfors' condition gives mutual distances at least $r/(4A_0)$, and packing in a disc of radius $2A_0r$ bounds their number by a constant depending on $A_0$.
- *"Applying the doubling property to these arcs one after the other."* As written, this compares an arc with the preceding one. That arc can have diameter only $r/4$, while the next has diameter up to $r/2$, so the hypothesis $\diam I\le\diam J$ of the stated property can fail. The step is correct if each arc is compared with the union of $J$ and the preceding arcs. That union is adjacent to it and has diameter at least $r/2$. Then $\mu(\text{union})$ grows by a factor $1+C$ per arc, and the number of arcs is bounded.
- *Both arcs.* The conclusion $\mu(I)\le C\mu(D(a,r))$ is for an arc not contained in $D(a,r)$. An arc contained in $D(a,r)$ has measure at most $\mu(D(a,r))$. Adding the two arcs gives (1.4) for small $r$. The text leaves this to the reader.

Fix M3 makes these two points explicit. The large $r$ follow by compactness, as stated: $\mu$ charges every arc of the Jordan curve.

- *N1, citation (no diff).* I could not open [JK] or [GM]: the publisher's page refused this network, and I did not try to get around it. `STATUS.md` says the number "Theorem 2.7" in [JK] was checked only through a secondary source. The doubling of harmonic measure in NTA domains is often cited from Section 4 of [JK]. Before submission, someone should check against the original that "[JK, Theorem 2.7]" is the doubling statement and not the statement that quasidiscs are NTA domains. The mathematics does not depend on this: the complementary domains of a quasicircle are NTA, and the harmonic measure of an NTA domain is doubling on surface balls. That form even gives (1.4) directly. Also, "For $\mu$ this means" is slightly strong if the cited form is the one for surface balls; the passage to adjacent arcs then also uses Ahlfors' condition. No change is needed beyond M3.

### 1.4 Proposition 8.1: complete and correct, MINOR M1

- *The source.* I opened arXiv:2111.04607v1 (in /tmp).
  - Definition (3.1) agrees with the paper's display: the factor $\tau^{-m}$, the products over $n_l\le j<n_{l+1}$, the denominator $\prod_{j=1}^p|x_0-x_j|$, and the minimum over $0=n_0<\dots<n_m=p$.
  - Lemma 2 of the source reads: for $x_0,\dots,x_q\in\R$ with $|x_0-x_j|\le D$ ($1\le j\le q$), $|x_0-x_j|\ge\Delta$ ($1\le j\le q-1$) and $D\ge\Delta>0$, $I_\tau\le\frac2{\tau^2}(D/\Delta)^{9/8+2\lambda^{-1}\log(1/\tau)}$. This is the paper's statement with $\kappa(\tau)=\frac98+\frac2\lambda\log\frac1\tau$. The paper adds the harmless hypothesis "distinct".
  - The sentence "$|L_{k,n}(x)|\le I_\tau(x_k,\dots,x_{n-1},x)$" is the inequality before (3.1) in the source, with $x_n=x$. Its derivation uses only $|w_j|\le\tau^{-1}|w_j(x_j)|$ on $K$, so it holds in the plane.
- *The folding $t_j=\pm|x_j-x_0|$.*
  - On one segment: $|x_i-x_j|=|t_i-t_j|$, because the segment issues from $x_0$.
  - With $x_0$: $|x_j-x_0|=|t_j|$.
  - On different segments: $|x_i-x_j|\le|t_i|+|t_j|=|t_i-t_j|$, because the signs are opposite.
  - The denominator is unchanged, every numerator factor does not decrease, so the minimum does not decrease. The $t_j$ are distinct, and the hypotheses of Lemma 2 transfer verbatim.
- *M1.* "Two segments that have only the end point $x_0$ in common" does not clearly say that $x_0$ is an end point of **both** segments. If $x_0$ were an interior point of $R_2$, two points of $R_2$ on opposite sides of $x_0$ would get the same sign. Then $|x_i-x_j|>|t_i-t_j|$, and the folding fails. The fix says "the common end point $x_0$ and no other common point".

## 2. The rest of the paper

I read every line and re-derived the key steps. No error was found.

- **Section 2.**
  - Lemma 2.1: (1.3) is used at the scale $r/2\le d$; the discs are disjoint since $|z-a|\ge2\eta r$; $\varepsilon=(\eta/3)^\beta$; $\eta^{-\alpha}=\frac1{1-\varepsilon}\le2$; $\alpha\le\frac12$.
  - Lemma 2.2: the layer-cake formula with $-\frac{d}{dt}\log(1+s/t)=s/(t(t+s))$; the nearest point of $K$ to $z\in\Omega$ lies on $\Gamma$.
  - (2.5) uses $\alpha\kappa_1>2$.
  - Lemma 2.3: $8e\delta/\varrho=8en^{-\kappa'-2}$.
  - Lemma 2.4: the identity (2.9); the disc estimate $\int_{D(0,\delta)}\log(\delta/|y|)\,dA=\pi\delta^2/2$; $n\delta^2\le r^2$.
- **Lemma 3.1.**
  - The cancellation of the singularities at $x_j$ and $\infty$ in (3.3).
  - $G_{W_j}(\cdot,x_j)\ge\log3$ on $\partial D(x_j,\delta)$, since $D(x_j,3\delta)\subset W_j$.
  - The increment $\ell+2\ge\ell+1+\log2$.
  - The telescoping down to $w_1(X_0)=X_0-x_0$.
  - The left side is at least $b_m-\log2$ on $\partial D(\zeta,\delta)$.
  - In the squares part: Harnack with ratio $\frac13$ in $D(x_j,2\delta)$; the exterior-disc Green function bound and $\gamma_{m-1}$; $\gamma_{-1}\ge\log\delta$.
- **Lemma 4.1.** The blocks $[s,t)$, $[t,u)$ with $u-t=2^{k-1}$; the cancellation of the terms with $G_{U_k}(y,\infty)$; $f=h_s+\lambda h_u-(1+\lambda)h_t+\mathrm{const}$ because $t-s=\lambda(u-t)$; $X$ is at distance $\delta$ from one node and more than $7\delta$ from all others.
- **Lemma 5.1.**
  - The lower bound $G_{D^*}\ge1$ is right: by the triangle inequality for the pseudohyperbolic distance through the centre, $(\frac14+\frac18)/(1+\frac1{32})=\frac{12}{33}<e^{-1}$. The text gives no reason. A reader who bounds the denominator by $1-\frac1{32}$ instead gets $\frac{12}{31}>e^{-1}$ and may think the step fails. M4 adds the reason.
  - The upper bound: the circle mean of $\log|z-\xi|$; the separation $2\eta$ of the $y_i$; $|z-\xi|\le12|z-y_i|$; (5.1) and the integral $2B^2/\alpha+\log192$; $m_{i_0}\log(16\rho/\delta)\le C(\log n)^{-1}$.
  - The optional stopping argument.
- **Proposition 6.1.**
  - Left continuity and (6.2); (6.3); the count of near nodes in the three cases; $(\log n)^{\nu\beta}Q=C(\log n)^{q'}$; the exponent $(q'+3)/2=q/2$ in the Cauchy–Schwarz step.
  - The choice of $R$; $\eta\ge n^{-\kappa'}\ge\delta$; $\mu(D(a_0,\rho))\le Q\mu(D(a,\eta))$ with $t=2\rho/\eta$; the positive count in $D(a,3\eta)$.
  - $\rho_{i_1}<d$; $1-p_0=4^{-3/\nu}$; the bound $16^{3/\nu}(\log n)^{-3}$; the harmonic-measure comparison on $U_k\cap D(a_0,R)$ with Lemma 4.1 on the circle.
- **Proof of Theorem 1.**
  - Subharmonicity of $h_m$ and the maximum on the circles $|z-x_l|=\delta$; (6.4) with the factor $\log3$.
  - Claims (i)–(iv): in (iii), $|L_{k,n}|\le e^{1+H}/\delta$ by the maximum principle in $D(x_k,\delta)$.
  - The case of small $n$.
- **Corollary 2.**
  - (1.3) for connected $\Gamma$; the density (7.1) via $\xi=(z-v_i)^{1/\theta_i}$ and the reflection principle.
  - Both cases of (1.4): comparability of $|z-v_i|$ on $D(a,2r)$ when $|a-v|\ge4r$; the segment of length $r$ when $|a-v|<4r$.
  - Large $r$ by lower semicontinuity.
- **Remark 7.3.** Density $\asymp|z|$ on the stem and $\ge c$ on the bar. Then $\mu(D(-is,s/2))\le Cs^2$ and $\mu(D(-is,2s))\ge cs$, so doubling fails.
- **Section 8.1** is marked as heuristic.

## 3. Citations, credit, claims

- *[AN].*
  - The quotation in Section 1.1 is verbatim: arXiv:2111.04607v1, Section 2 ("Main results"), last paragraph before the discussion of robustness.
  - Definition (3.1) and Lemma 2 are as cited (Section 1.4).
- *Bibliographic data.* The arXiv numbers, titles and authors of [An] (1612.00519), [BKS] (1709.06630, J. Math. Anal. Appl. 464 (2018) 507–530), [Ou] (1607.02006), [Po] (2607.01836, v2), [Pr] (1307.6076, Ark. Mat. 49 (2011) 149–173) and [Goe] (J. Comput. Anal. Appl. 3 (2001) 223–241, through the DOI registry) are correct. [GM] and [JK]: see N1. [PL] and [PC] are preprints of this project.
- *Credit to [Po, Section 3.1].* I checked it in the source. Pouchol builds a random vector of reference points with at most two atoms. He presents it as a "probabilistic reformulation" of the "multiplicative averaging argument" of [AN]. The paper's sentence is fair. M5 adds that it reformulates the averaging of [AN] (optional; it gives [AN] its due).
- *Claims.* The abstract and the introduction claim nothing beyond Theorem 1, Corollary 2 and the remarks. "As far as we know" is used for the novelty. The two open questions are stated as open. Polynomial growth on the line and the circle results are credited.
- *House style.*
  - Author line and pdfauthor are exactly as required; the Acknowledgments subsection is unnumbered and has the required sentence.
  - No other mention of tools or companies, no e-mail addresses, no internal jargon (no "sheet", "constructor", "audit" or problem numbers in the text).

## 4. The fixes (all MINOR, all in `code_audit1/fixes.diff`)

**M1** (Proposition 8.1, hypothesis).
- Old: `Let $R_1$ and $R_2$ be two segments that have only the end point $x_0$ in common, and let $0<\Delta\le D$.`
- New: `Let $R_1$ and $R_2$ be two segments that have the common end point $x_0$ and no other common point, and let $0<\Delta\le D$.`

**M2** (Remark 7.1, end points of the arc). After the sentence `... and $-\frac12$ at an end point.` add: `In the proof of \eqref{eq:doub}, if $v$ is an end point, then $\Gamma\cap D(v,6r)$ is one segment instead of two.`

**M3** (Remark 7.2, the chain of arcs).
- Old: `Applying the doubling property to these arcs one after the other, we get $\mu(I)\le C\mu(J)\le C\mu(D(a,r))$. This proves \eqref{eq:doub} for small $r$,`
- New: `Applying the doubling property to each of these arcs and to the union of $J$ and the preceding arcs, which is adjacent to it and has diameter at least $r/2$, we get $\mu(I)\le C\mu(J)\le C\mu(D(a,r))$. An arc of the two that is contained in $D(a,r)$ has measure at most $\mu(D(a,r))$. Adding the bounds for the two arcs proves \eqref{eq:doub} for small $r$,`

**M4** (Lemma 5.1, reason for the pseudohyperbolic bound).
- Old: `If $|z-a_0|\le2\rho$, then the pseudohyperbolic distance of $z$ and $\xi$ in $D^*$ is at most`
- New: `If $|z-a_0|\le2\rho$, then, by the triangle inequality for the pseudohyperbolic distance in $D^*$ through the centre $a_0$, the pseudohyperbolic distance of $z$ and $\xi$ is at most`

**M5** (Section 1.3, credit; optional).
- Old: `a random choice between two reference points was used by Pouchol \cite[Section~3.1]{Po}.`
- New: `a random choice between two reference points, as a reformulation of the averaging argument of \cite{AN}, was used by Pouchol \cite[Section~3.1]{Po}.`

**N1** (no diff). Check the number "[JK, Theorem 2.7]" in the original before submission (Section 1.3 above).

## 5. Files

| File | md5 |
|---|---|
| `main.tex` (audited, unchanged) | `71ffccf8c36d7555330ab99835e408f7` |
| `code_audit1/fixes.diff` | `0a4a462f111ebb4b66f4e5847364bcf1` |

The third-party texts (the arXiv versions of [AN] and [Po]) were read in /tmp only.
