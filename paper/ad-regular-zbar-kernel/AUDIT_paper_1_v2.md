# Paper audit 1 of version 2: `paper/ad-regular-zbar-kernel/` (N053)

Audited: `main.tex` md5 8de3b34922b610c6b9830cd1cc644de7 and `main.pdf` md5 320c5c22f1152e6141c721eadaf3cd99 (source commit 94d66df4, working tree), 32 pp. Both md5s were checked before the audit. Date: 2026-12-10.

Scratch files are in `code_audit1_v2/`. The scripts in `code/` were rerun from copies in `/tmp`. No git writes were made and `main.tex` was not edited. Version 1 was read from commit 151eb9fa. I did not read any other auditor's report on version 2.

## Verdict: **PASS WITH FIXES**

I found no mathematical error in the theorems. Every item that no verification pass had checked was verified completely (Section 1 below). The one exception is the written proof of Theorem G, which has a small gap in a conditioning step; F7 gives the repair. The other required fixes are text-level:

- **F1, F2** (scope). The abstract and introduction claim more than the theorems give:
  - Touching Moran sets need (F3). An explicit example satisfying (F1) and (F2) has $E_\omega$ not in a line and $T_K$ bounded.
  - Graph-directed sets need a separation condition.
  - The whole span is proved only for uniformly separated Moran sets.
- **F3, F4** (verification levels):
  - The first pass was not checked at all.
  - Theorem A's divergence for infinite $G$ is not part of what the second pass confirmed.
  - In Theorem E, only the unboundedness had a full reconstruction and audit. Its divergence almost everywhere comes from an unchecked remark of the blind, and its pure unrectifiability rests on the flagged Lemma 9.2.
- **F5, F6** (open problems):
  - The graph-directed OSC ⇒ strong OSC question listed as open is a theorem of J. Wang (1997).
  - On aperiodic Moran sets, the paper's own proofs already give the whole span when all linear parts are the identity.
- **F7** (Theorem G, Step 2): the conditioning on the end vertex of a past costs a factor $1/\min_v\pi_v$ that the text omits.
- **F8**: the §7.1 remark overstates what the second argument proves.

A `/tmp` copy with all 13 replacements below builds cleanly in 4 passes: no LaTeX warnings and no undefined references. It has 33 pages, because the bibliography now runs onto p. 33. Of the two small overfull boxes, only the 3.1pt hbox remains. Applying the fixes is mechanical: `code_audit1_v2/apply_fixes_test.py` reads the Old/New blocks of this file, checks that each old text is unique, and applies them.

## 1. Items that no verification pass checked

**Theorem A: divergence almost everywhere for every $G$ (§7.1, Lemma 7.2).** Verified completely.
- The first assertion of Lemma 7.2 is the proof of version 1's `lem:M1` with Θ removed:
  - By Lemma 2.8(c), $|\Psi_u|\ge A_0-C_{\rm osc}$ on $E_u$.
  - Transport by (2.9) to every $E_{vu}$ follows.
  - Lemma 2.12 applies with $c_0=1$, giving the constant $2/\delta_1$. This is correct, and version 1's $3/\delta_1$ was merely loose.
  - Lemma 2.7 shows that $\bigcup_vE_{vu}$ has full measure.
  - Intersecting countably many full-measure sets gives $T^*_K1=\infty$ a.e. when $B=\infty$.
- Lemma 7.3 (Livšic) uses boundedness only through $B<\infty$: the Cesàro means are bounded by $B$, and the weak-* limit and the backward-orbit Lipschitz argument use nothing else.
- Lemma 7.6 (spiral cones) and Proposition 5.7 then contradict $B<\infty$.
- The deduction of the failure of principal values is correct: at such a point $|T_{K,\eps}1|$ is bounded for small $\eps$ and at most $1/\eps_0$ for $\eps\ge\eps_0$, since $|K(\zeta)|=1/|\zeta|$ and $\mu(E)=1$. Unboundedness follows by Lemma 2.11 (Cotlar) and Lemma 2.4(d).

**Lemma 9.2 (touching Moran sets are purely unrectifiable).** Verified.
- The argument takes a density point of a rectifiable set and blows up along $S^\omega_{x|n}$, uniformly by (F2) and AD-regularity.
- Compactness of $\cA^{\N}$ and Hausdorff continuity of $\zeta\mapsto E_\zeta$ (Lemma 9.1(e)) give a limit $E_{\zeta_*}$, $\zeta_*\in\Omega(\omega)$, contained in a line, which contradicts (F3).
- The restriction to $\zeta_*\in\Omega(\omega)$ (not just $\overline{\{\sigma^n\omega\}}$) holds because the blow-up times tend to infinity.
- Remark 8.6 correctly transfers the lemma to the uniform SSC.

**Lemma 9.5(d) (recurrence).** Verified.
- Lusin gives $\Lambda$ with $m(\Lambda)>1/2$. Birkhoff for $\hat\tau^{-1}$ on the natural extension (ergodic by Lemma 8.11) gives a frequency above $1/2$ for a.e. past, for each of the two futures. So a common $k$ with $P_k,P'_k\in\Lambda$ exists infinitely often.
- Pasts good for both futures with $s_0\le S_0$ have conditional probability at least $1-\eps(S_0)>1/2$ by (c).
- Iterating $h=f+Uh$ with the branch estimate (b) and the backward margins (c) gives the bound $L_\eta=32c_0A\Lambda_0(\eta)$, uniformly in $\hat\zeta$.
- The countable intersection over $\eta=1/l$, the forward invariance of $\Omega_2$, and (9.6) for $x\in S^\zeta_u(O)$ are correct.

**Theorem C(b).**
- For finite $G$: Theorem F applied to the vector kernel $k_G=(k\circ g)_{g\in G}$, with twists permuting coordinates, which is admissible. Lemma 9.8 transports boundedness of $T_k$ to all $T_{k\circ g}$, because every $g$ is a linear part of a word.
- For infinite $G$: averaging (Lemma 7.7), part (a), and [MMV96] with pure unrectifiability for the Cauchy part.

Verified.

**Theorem G (§11).** Verified apart from F7.
- Step 1 is correct:
  - special paths of a common length;
  - the Perron weights $\theta$ and $p_*$;
  - $\lambda_v=\theta_v\mu_v$;
  - the identification $\cH|_{E_v}=\cH(E_v)\mu_v$ through the eigenvector of $A$ and the $\max_vW_1$ contraction;
  - non-collinearity of every $E_w$ by strong connectivity.
- In Step 2 (vertex-dependent kernels over the right cosets $H_w$ of $G_1$), these parts are correct:
  - the strong Markov property replaces independence for the futures;
  - the transport is exact;
  - pure unrectifiability via blow-ups at a fixed vertex.

  The gap is the past: Lemma 9.5(c) is needed under the law of pasts *given the vertex at time 0* (the analogue of $\hat\PP_{\hat\zeta}$, since past and future are independent given that vertex). The stated forward Markov bound holds under the stationary measure. Under the conditional law the blocks near time 0 can even be forced to be non-special, because a special path $s_w$ need not end at $v_0$. Bayes' rule gives $\PP(A\mid X_0=v_0)\le\PP(A)/\pi_{v_0}$, so $\eps(S)$ must be replaced by $\eps(S)/\min_v\pi_v$. Nothing else changes; see F7.
- Step 3 (the cosets $H_w$, the kernel $(k\circ g)_{g\in H_w}$, and the final contradiction) is correct.

**Theorem D for OSC limit sets (Lemma 10.1).** Verified.
- Uniform bounds pass to the weak limit for smooth truncations; the maximal-function comparison controls the passage between sharp and smooth truncations.
- Restricting to $V$ and localizing to a cylinder $E'_u\subset V$, with Lemma 9.8, reduces to Theorem C(b).

**Writer-only details.** All verified.
- (8.3) with $4c_0$: both cases (segment at distance $\ge m/2$; else $2c_0/m<4c_0|w_1-w_2|/m^2$).
- $X_\nu$ and $\dist(z,X_\nu)\ge\rho(z)$ in Lemma 9.7(c).
- Remark 9.9: the witness criterion at good fixed points in $O$, with ball/cylinder comparison only at good triples.
- The Hausdorff-measure identification under OSC: null overlaps and uniqueness of the self-similar measure.
- The constants $L_F$, $C_{\rm osc}$, $2/\delta_1$, $L_\eta$, and their uniformity in the environment.

## 2. Theorem E and Corollaries D1, D2

Verified completely. The proof follows the blind reconstruction's R5, Steps 0–5.
- Lemma 8.10 (dichotomy over $\Omega$ with the coupling error $\le2$, hence $-1$): correct.
- The non-stationary Livšic theorem over the natural extension: correct.
  - Lemma 8.11: ergodicity via the Kolmogorov 0–1 law in each fibre plus ergodicity of $\hat\lambda$.
  - Lemma 8.12: $h=f+Uh$ in $L^2$, and Lipschitz along good pasts.
- Cones over pasts and cone separation (Lemma 8.15): correct.
- Rigidity: Lemma 8.16 uses real-analytic Taylor rigidity, the sum theorem of [HW41], and Lemma 5.5. The symmetry group has no translations and a common fixed point via the commutator translation $(1-a)(1-a')(c-c')$. This contradicts the gaps. All correct.
- Lemma 8.4(d), the constructor's Lemma 11.0 (no uniformly separated Moran set lies in a line, via the version 1 density-point argument with uniform $A,\delta_1$): correct.
- The blow-up principle and the reduction of D1 and D2 to Theorem B by weak limits: correct. For D2, a full-support ergodic law has a.s. dense orbits, so every periodic point lies in the orbit closure.

## 3. Theorem F and Theorem C(a), (c)

Verified in full.
- Lemmas 9.1, 9.4, 9.5 and 9.7 and the proof of Theorem F are correct.
- The hostile m1 fix is built in:
  - the pasts are *special pasts*, with levels $K_i$ and gaps $>n_0+1$;
  - 9.5(c) gives $s_0<\infty$ a.s. with a uniform tail bound;
  - Lemma 9.7 and the rigidity step are applied only to special pasts.
- The paper's Theorem C has parts (a)–(c); the task's "(d)" is the constructor's numbering of what is now (c).
- C(a) for every $G$: Theorem F with a constant environment and Schief's theorem.
- C(c): the Hilbert transform when $E$ lies in a line.

Both correct.

## 4. Verification paragraph, scope, open problems, credit, version 1

- The paragraph correctly says that the first blind reconstruction of the third pass produced no output. It misstates the coverage of the first pass and of Theorems A and E (F3, F4).
- The abstract and introduction overstate the Moran and graph-directed scope (F1, F2). Example for F1: take $\cS^a$ = the four maps of $T_4$, and $\cS^b=\{z/2,\,z/2+(1+i)/2\}$ (the diagonal halving), with $O=(0,1)^2$, and let $\omega=ab^\infty$. Then:
  - (F1) holds.
  - (F2) holds with $n_0=2$ and $\eta_0=1/4$: use the words $1x$ in $a$ and $12$ in $b$.
  - (F3) fails: $\Omega=\{b^\infty\}$ and $E_{b^\infty}$ is the diagonal.
  - $E_\omega$ is a union of three parallel segments of slope 1, so it is not in a line, and $T_K$ is bounded on it. Pieces 0 and 1 together form one segment.
- The open problems list non-uniform separation (Huovinen-type sets, item 1) and the whole span on aperiodic Moran sets (item 2), as required. Two statements there are not accurate (F5, F6). The principal-values zero–one law paragraph is correct for SSC and OSC.
- Credit: Theorem D and the Livšic steps are stated to be "known in substance". The novelty list is consistent with the hostile audit's table; see O1.
- Version 1 consistency, from a diff against commit 151eb9fa:
  - Sections 2–7 and 12–14 are unchanged, apart from four changes: `lem:M1` became Lemma 7.2, $3/\delta_1$ became $2/\delta_1$, Propositions C and D were renamed S and H, and the non-collinearity hypothesis was dropped.
  - "This remark was checked by an audit of version 1" is true: version 1's `AUDIT_paper_2.md` checked Remark 2.6 by a density-point argument.
  - "Version 1 … stated the last assertion as a lemma" is true.

## 5. Numerics

The five scripts `touching_T4.py`, `touching_T4R.py`, `crosscheck_T4.py`, `multipole_check.py` and `compare_bounds.py` were rerun with `OMP_NUM_THREADS=1 nice -n 10`. The script md5s match `STATUS.md`. Every `.txt` output is byte-identical to the committed one, apart from the elapsed-time line of `touching_T4.txt` (`code_audit1_v2/rerun_*.txt`, `rerun_log.txt`). The version 1 script `indep_cm.py` also reproduces its output byte for byte. The worst ratio in `compare_bounds` is 0.308, matching "at most 0.31".

All nine entries of Table 2 match `touching_T4*.txt`: values, bounds (the maximum is taken for $T_4$: 101, 110), $x_1=(1+i)/3$ and $x_{101}=\frac{10}{21}(1+i)$.

As an independent check (`code_audit1_v2/indep_touching.py`, `.txt`), I used a different method: barycentric point masses at levels 6–9 with Richardson extrapolation. It reproduces all nine entries to within $6\cdot10^{-11}$ (most to $10^{-12}$), and gives $\Phi_K(11)=0$ on $T_4^R$. It also confirms $\Phi(110)=\pm\Phi(101)$ as explained by (2.9). The identities of §14.1 are correct: $\Phi(vu)=\eps_v\Phi(uv)$, and $\Phi(11)=2\Phi(1)$ on $T_4$.

## 6. Formalities

- The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are exact. `pdfinfo` shows `Author: Curated by Paata Ivanisvili`, and the running heads show the same.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company names, e-mail addresses or URLs appear beyond the mandated acknowledgment.
- Clean rebuild in `/tmp/audit1v2_build`: 4 passes, 0 warnings, 0 undefined references, 32 pages. There is an overfull 2.3pt vbox and a 3.1pt hbox (lines 971–972), as recorded in `STATUS.md`. The PDF text is identical to that of the committed `main.pdf`. Label numbers match the task: 7.1, 7.2, 8.3, 9.2, 9.5, 9.7, 9.8, 9.9, 10.1.

## Required fixes

Each old text occurs exactly once in `main.tex`. Line numbers refer to that file, and pages to `main.pdf`.

### F1. Abstract: scope of the Moran and graph-directed claims (line 64, p. 1)

The three replacements below fix three problems:
- The first sentence covers all Moran sets of finitely many patterns, but nothing is proved without uniform separation or (F1)–(F3).
- The touching clause omits (F3); see the example in Section 4.
- "graph-directed sets" omits the separation hypothesis of Theorem G, and Corollaries D1 and D2 assume the uniform SSC.

Old:
```tex
We show that self-similar sets and Moran sets of finitely many patterns give no such example.
```
New:
```tex
We show that self-similar sets with the open set condition and uniformly separated Moran sets of finitely many patterns give no such example.
```
Old:
```tex
both when the pieces are uniformly separated and when they touch under a uniform strong open set condition, and to graph-directed sets.
```
New:
```tex
both when the pieces are uniformly separated and when they touch under a uniform strong open set condition, provided that no Moran set of a limit of the shifted sequence of patterns lies in a line, and to graph-directed sets with a graph-directed strong open set condition.
```
Old:
```tex
For the whole span we obtain them for Moran sets whose sequence of patterns has a periodic sequence in its orbit closure
```
New:
```tex
For the whole span we obtain them for uniformly separated Moran sets whose sequence of patterns has a periodic sequence in its orbit closure
```

### F2. Introduction, §1.1 (line 94, p. 2)

"Uniformly controlled overlaps" does not convey (F3), without which the claim fails. The example in Section 4 is rectifiable, so it does not itself answer Problem 1. But nothing in the paper excludes purely unrectifiable touching Moran sets for which (F3) fails.

Old:
```tex
and no Moran set built from finitely many patterns with uniformly controlled overlaps, gives a positive answer.
```
New:
```tex
and no Moran set built from finitely many patterns with uniformly separated pieces, or with touching pieces under the uniform conditions (F1)--(F3) of Theorem~\ref{thm:F}, gives a positive answer.
```

### F3. Verification paragraph, §1.8 (line 212, p. 6)

The first pass was not audited and had no blind reconstruction (`targets/.../AUDIT.md`: "Not audited"). The second pass confirmed Theorem A as stated in version 1; the divergence for infinite $G$ is new in version 2.

Old:
```tex
The results come from three passes of work, each checked by an adversarial audit, which tried to break the statements and their written proofs, and by a blind reconstruction, which received the statements but not the proofs. The first pass produced no result used here.
```
New:
```tex
The results come from three passes of work. The first pass produced no result used here and was not checked. The second and third passes were each checked by an adversarial audit, which tried to break the statements and their written proofs, and by a blind reconstruction, which received the statements but not the proofs.
```
Old:
```tex
the audit and a blind reconstruction at two levels confirmed Theorems~\ref{thm:A} and \ref{thm:B} (the latter for every $G$),
```
New:
```tex
the audit and a blind reconstruction at two levels confirmed Theorem~\ref{thm:A} without the divergence almost everywhere for infinite $G$ (see the last item below), Theorem~\ref{thm:B} for every $G$,
```

### F4. Verification levels for Theorem E (lines 214 and 217, p. 6)

The full reconstruction (R5) and the audited claim (constructor Theorem E) cover only the unboundedness of $T_K$. The divergence almost everywhere in Theorem E comes from the blind's "SSC remark (by-product)", which it marked "⚠ flag for audit". It is proved here through Lemma 8.10. The pure unrectifiability in Theorem E is proved through the flagged Lemma 9.2.

Old:
```tex
\item \emph{Full independent reconstruction and audit:} Theorem~\ref{thm:E}, including the fact that no uniformly separated Moran set lies in a line;
```
New:
```tex
\item \emph{Full independent reconstruction and audit:} the unboundedness of $T_K$ in Theorem~\ref{thm:E}, including the fact that no uniformly separated Moran set lies in a line (the pure unrectifiability in Theorem~\ref{thm:E} rests on Lemma~\ref{lem:touchpu}, see the next item, and its divergence almost everywhere is covered by the last item);
```
Old:
```tex
\item \emph{Written for this paper and not covered by any check:} the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}); it was pointed out by the second blind reconstruction of the third pass, and its proof combines lemmas of version~1 that were checked. It is marked~\flagged.
```
New:
```tex
\item \emph{Written for this paper and not covered by any check:} the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}) and in Theorem~\ref{thm:E} (through Lemma~\ref{lem:morandich}). Both were pointed out by the second blind reconstruction of the third pass, in a remark that it did not check in detail; the proofs combine lemmas that were checked, of version~1 for Theorem~\ref{thm:A} and of the reconstruction for Theorem~\ref{thm:E}. The proof for Theorem~\ref{thm:A} is marked~\flagged.
```

### F5. Open problem 3: the graph-directed OSC (line 1234, p. 31) and bibliography (line 1295, p. 32)

The question is answered in the literature. J. Wang, *Topics in Fractal Geometry* (PhD thesis, Univ. of North Texas, 1994), Theorem 2.2.6, published as Random Comput. Dynam. 5 (1997) 283–305, proves the following for a strongly connected graph-directed system of similarities: the graph-directed OSC, the graph-directed strong OSC (with $U_v\cap K_v\ne\emptyset$ for *every* $v$, exactly the paper's condition) and $\cH^s(K)>0$ are equivalent. Wang also gives a non-strongly-connected example with OSC but no SOSC. The equivalence is cited this way by later authors; for instance, Boore (2021) writes "the SOSC is equivalent to the OSC, see [Wan97] for a proof for n-vertex IFSs". Bounded open sets can be obtained by intersecting with a large ball $B$ that satisfies $S_e(B)\subset B$ for every edge $e$. So Theorem G holds under the graph-directed OSC (see O2).

Old:
```tex
Theorem~\ref{thm:G} assumes the strong form of the graph-directed open set condition; we do not know whether the open set condition alone suffices, as Schief's theorem gives for a single set \cite{Sch94}.
```
New:
```tex
Theorem~\ref{thm:G} assumes the strong form of the graph-directed open set condition; for strongly connected graphs this is no restriction, since Wang \cite{Wan97} extended Schief's theorem \cite{Sch94} to graph-directed sets: the graph-directed open set condition implies the strong one.
```
Old:
```tex
\bibitem{Wal82} P. Walters, \emph{An Introduction to Ergodic Theory}, Graduate Texts in Mathematics~79, Springer, New York, 1982.
```
New:
```tex
\bibitem{Wal82} P. Walters, \emph{An Introduction to Ergodic Theory}, Graduate Texts in Mathematics~79, Springer, New York, 1982.

\bibitem{Wan97} J. Wang, \emph{The open set conditions for graph directed self-similar sets}, Random Comput. Dynam. \textbf{5} (1997), no.~4, 283--305.
```

### F6. Open problem 2: rotation-free patterns are covered (line 1233, p. 31)

The proofs of Theorems E and F are written for every admissible kernel. If all $L^a_j=\mathrm{id}$, then every $k\in\cK\setminus\{0\}$ qualifies: Definition 8.1 holds with $V=\C$ and $\eps^a_j=\mathrm{id}$, and $\ell\circ k=\Real(\bar\alpha k)\in\cK$ because $\cK$ is closed under conjugation. So the conclusion is known for every $\omega$ in that case, and the obstruction described in the item concerns only non-trivial linear parts.

Old:
```tex
Corollaries~\ref{cor:D1} and \ref{cor:D2} avoid the problem by passing to a self-similar limit; we do not know whether the conclusion holds for every $\omega$.
```
New:
```tex
Corollaries~\ref{cor:D1} and \ref{cor:D2} avoid the problem by passing to a self-similar limit; when some linear parts are non-trivial, we do not know whether the conclusion holds for every $\omega$. If all $L^a_j$ are the identity, every $k\in\cK\setminus\{0\}$ is an admissible kernel with trivial twists, and the proofs of Theorems~\ref{thm:E} and \ref{thm:F} give $T^*_k1=\infty$ $\mu_\omega$-almost everywhere, hence the unboundedness of $T_k$, for every $\omega$ to which these theorems apply.
```

### F7. Proof of Theorem G, Step 2 (line 1107, p. 27)

See Section 1. The bound of Lemma 9.5(c) is used under the law of pasts given the vertex at time 0. The Markov statement as written holds under the stationary measure.

Old:
```tex
In Lemma~\ref{lem:touchlivsic}(c), the blocks of the past, read from its far end, form a Markov chain, and each is special with probability at least $p_*$ given the earlier ones.
```
New:
```tex
In Lemma~\ref{lem:touchlivsic}(c), under the stationary measure on $\hat X$ the blocks of the past, read from its far end, form a Markov chain, and each is special with probability at least $p_*$ given the earlier ones; conditioning on the vertex at time $0$, which replaces $\hat\PP_{\hat\zeta}$, multiplies probabilities by at most $1/\min_v\pi_v$, so (c) holds with $\eps(S)/\min_v\pi_v$ in place of $\eps(S)$.
```

### F8. Remark after the proof of Theorem A, §7.1 (line 678, p. 16)

The second argument does not produce the homothety word of the last sentence of Theorem A. Version 1 correctly said "the first part".

Old:
```tex
This argument does not use Lemma~\ref{lem:CM}, so it gives a second proof of Theorem~\ref{thm:A} for finite $G$.
```
New:
```tex
This argument does not use Lemma~\ref{lem:CM}, so it gives a second proof of the first part of Theorem~\ref{thm:A} for finite $G$.
```

## Optional suggestions (not required)

- **O1 (credit for Theorem C).** For rotation-free OSC sets with a known non-zero integral at a fixed point in the open set, such as $T_4$ with Table 2, the unboundedness in C(a) also follows from [CU15, Theorem 4.1]. This is noted in §15 but not in the novelty sentence of §1.8. A parenthesis like the one given for Theorem A would make the credit symmetric.
- **O2 (Theorem G under the OSC).** With F5, Theorem G and §1.5 can assume only the graph-directed OSC ("by \cite{Wan97} we may assume the strong form").
- **O3 (principal values, §15).** "by \cite{Mat82} (Lemma~\ref{lem:pu})": under the OSC, cite Lemma 9.2 (constant environment) as well, since Lemma 2.13 is stated under SSC.
- **O4 (verification bullet for C(a)).** The audit checked the divergence almost everywhere in C(a) only for finite $G$ (constructor's C(c)). For infinite $G$ it rests on the blind outline of Theorem F. The bullet already says the blind's proof "gives the divergence almost everywhere", so this is a matter of emphasis.
- **O5 (cosmetic).**
  - In Lemma 9.1(d), $N_0=9D^2/(r_{\min}\rho_0)^2$ can be $4D^2/(r_{\min}\rho_0)^2$, since the discs lie in $B(z,2s)$; the stated bound is still valid.
  - The overfull boxes (2.3pt vbox, 3.1pt hbox at lines 971–972) are harmless.
- **O6 (Theorem D credit).** "Known in substance" could cite a standard reference for the stability of uniform $L^2$ bounds under weak limits of AD-regular measures, for example the weak-limit lemmas in [Tol14, Ch. 8] or in Mattila–Verdera.

## Confirmation round (version 2, revision 1)

Checked: commit 98a16640, `main.tex` md5 a00ba68e432a8d7efa58491dc889ed3f and `main.pdf` md5 1efab8b75216524b6c07f6cf21518222 (both md5s verified), 33 pp. Date: 2026-12-10. I compared revision 1 with the audited draft (8de3b349…) by a word diff, and read `AUDIT_paper_2_v2.md` (R1–R4, S1–S6) and the revision record in `STATUS.md`. No git writes were made and `main.tex` was not edited.

### Verdict: **FAIL** (one exact fix, C1 below)

All eight of my required fixes and all four of audit 2's are applied correctly, and the merges are sound. The corrected proof of Theorem G is now complete. The single remaining error is one clause added to the second verification item while implementing my optional O4. It credits the audited first-return-map proof with the divergence almost everywhere for finite $G$, and that is not what the audit checked.

### C1. §1.8, second verification item (line 217, p. 6)

The audited constructor proved C(a) for every $G$ (its C.1) by first-return maps (its §7), under the assumption that $T_K$ is bounded; that proof gives only unboundedness. The divergence almost everywhere for finite $G$ (its C.3) comes from the fixed-point criterion (its Corollary 6.3 with Lemma 4.1, at a good homothety witness in $O$). The hostile audit marks C.1–C.3, §6 and §7 VALID. With the new text below, a `/tmp` copy builds cleanly (3 passes, 0 warnings, 33 pp.).

Old:
```tex
The audit checked a different proof, by first-return maps, which gives the divergence almost everywhere in Theorem~\ref{thm:C}(a) only for finite $G$;
```
New:
```tex
The audit checked a different proof, by first-return maps, which gives the unboundedness; it checked the divergence almost everywhere in Theorem~\ref{thm:C}(a) only for finite $G$, where it follows from the fixed-point criterion;
```

### My required fixes F1–F8

All are applied and correct.

- **F1 (abstract).**
  - Replacements 1 and 3 are verbatim.
  - Replacement 2 is merged with audit 2's R1: "provided in the latter case that no Moran set given by a limit of shifts of the sequence of patterns lies in a line", followed by "and to graph-directed sets with a graph-directed strong open set condition". This is correct. If "limit of shifts" is read to include $\sigma^n\omega$ itself, the condition is stronger than (F3), so the claim is still true.
  - The new abstract sentence on $\pm\mathrm{id}$ (audit 2's S3) is correct by Remark 9.10, below.
- **F2 (§1.1)** is verbatim.
- **F3 (§1.8).**
  - "The first pass … was not checked" is verbatim.
  - The second pass confirmed Theorem A "without the divergence almost everywhere for infinite $G$".
  - The third-pass sentence is accurate: the first blind reconstruction produced no output and checked nothing, and the audit and the second blind reconstruction checked the pass.
- **F4 and R4 (verification levels).**
  - The first item is verbatim from F4.
  - The merged last item is accurate. Both paper audits of version 2 verified in full the divergence for infinite $G$ in Theorem A, the divergence in Theorem E (through Lemma 8.10), and Lemma 9.2. No pass of work checked these written proofs: the constructor's F.0(iv) and the blind's (T0e) were sketches or outlines.
  - The new § mark in the statement of Lemma 8.10 (S2) matches "These steps are marked §".
- **F5 and R3 (Wang).**
  - Open problem 3 and the new paragraph after Theorem G (S5/O2) are correct. Wang's Theorem 2.2.6 requires a strongly connected graph and gives exactly the paper's strong form, with $O_v\cap E_v\ne\emptyset$ for every $v$.
  - Intersecting with a disc $B$ such that $S_e(\overline B)\subset B$ keeps the inclusions, the disjointness, and $O_v\cap E_v\ne\emptyset$, because $E_v\subset B$.
  - `\bibitem{Wan97}` is correct, and it renders as [27].
- **F6 and R2 (open problem 2).** The merge uses R2's $\pm\mathrm{id}$, which is the exact exception and better than my "identity".
  - Remark 9.10 is correct: $K,\bar K,C,\bar C$ are odd, so the twists are $\pm1$ on $V=\C$.
  - Every $\R$-linear $\ell:\C\to\R$ is $\Real(\bar\alpha\,\cdot)$, and $\Real(\bar\alpha k)\in\cK$.
  - The proofs of Theorems E and F are written for every admissible kernel (lines 891 and 1029).
  - Unboundedness then follows by Cotlar, Lemma 8.4(b) or 9.1(d), and the comparability argument of Lemma 2.4(d).
  - The §1.4 sentence and the open problem now agree with the remark.
- **F7 with S1 (Theorem G, Step 2).** Correct and complete.
  - Under the stationary measure on $\hat X$, the forward Markov property gives the per-block bound $p_*$.
  - Bayes' rule, $\PP(A\mid X_0=v_0)\le\PP(A)/\pi_{v_0}$, gives (c) with $\eps(S)/\min_v\pi_v$.
  - The choice $\eps(S_0)<\min_v\pi_v/2$ is exactly what Lemma 9.5(d) needs: conditional probability below $1/2$ for $s_0>S_0$. $L_\eta$ stays uniform.
- **F8 (§7.1)** is verbatim.

### Audit 2's other changes, and the adopted optional items

No new error, apart from C1.
- R1 with its example: $T_K$ is bounded on $E_\omega=[0,\frac12]\cup([\frac12,1]+\frac i4)$, and (F1)–(F2) hold.
- O1 (the [CU15, Theorem 4.1] credit for C(a), applied to the real kernel $\Real(e^{i\beta}K)$ at the fixed point $x_1\in O$ of $T_4$) is accurate.
- O3 (Lemma 9.2 for a constant environment under the OSC, via Schief) is accurate.

### Build and formalities

- Clean rebuild in `/tmp/audit1v2r1_build`: 4 passes, all exit 0, 0 LaTeX warnings, no undefined references or citations, 33 pages.
- One overfull 3.1pt hbox (lines 973–974, unchanged from the draft) and one underfull vbox on p. 28 (cosmetic).
- The PDF text is identical to that of the committed `main.pdf`. Every label keeps its draft number; the only new label is `rem:pmid` = Remark 9.10.
- Author line and `pdfauthor`: "Curated by Paata Ivanisvili" (also in `pdfinfo`).
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company or product names, e-mail addresses, URLs, `\email`, `\address` or `\thanks` appear beyond the mandated acknowledgment.

### Optional (not required)

Remark 9.10 is titled "[patterns without rotations]", but its hypothesis $L^a_j=\pm\mathrm{id}$ also allows the half-turn $-\mathrm{id}$, so the title understates its scope. A title such as "[linear parts $\pm\mathrm{id}$]" would fit.

## Confirmation round (version 2, revision 2)

Checked: commit 6dc0c5b9 (HEAD), `main.tex` md5 66d643ca832cbaa175268c8d33b1aa7e (verified; equal to the committed file) and working-tree `main.pdf` md5 d896919dfdcfd7c910b470177fe4b722 (verified), 33 pp. Date: 2026-12-10. No git writes were made and `main.tex` was not edited.

### Verdict: **PASS**

No required fixes remain.

### The only change, and its correctness

- **Diff against 98a16640.**
  - `git diff --numstat 98a16640 6dc0c5b9 -- main.tex` shows one line changed (line 217).
  - The word diff shows exactly the C1 replacement of the revision-1 round, verbatim.
  - `main.tex` is byte-identical (`cmp`) to my test copy with C1 applied, `/tmp/audit1v2r1_fix/main.tex`.
  - No other paper source changed between the two commits. The only other changed files are the audit reports, `STATUS.md`, `STATE.md` and audit 2's scratch files.
- **Correctness.** The clause now states what the audit checked:
  - the first-return-map proof (the constructor's §7, its C.1) gives the unboundedness;
  - the divergence almost everywhere for finite $G$ (its C.3) follows from the fixed-point criterion (its Corollary 6.3 with Lemma 4.1);
  - the hostile audit marks both VALID.
- **Context.** "Fixed-point criterion" is the paper's own term (abstract, §1.8 line 212, title of §3).
  - The rendered sentence reads correctly.
  - It agrees with the other verification items and with the unchanged closing sentence of open problem 3 on [CU15, Theorem 4.1].

### Build and formalities

- **Clean rebuild in `/tmp/audit1v2r2_build`.**
  - 4 passes, all exit 0.
  - 0 LaTeX warnings, 0 errors, no undefined references or citations.
  - 33 pages.
  - The same two boxes as in revision 1: an overfull 3.09pt hbox at lines 973–974, and one underfull vbox on p. 28 (cosmetic).
- **Comparison with the PDFs.**
  - The text is identical to that of the working-tree `main.pdf`.
  - Against the revision-1 build, the text differs only in the corrected clause.
  - All 108 labels keep their numbers and pages.
- **Formalities.**
  - `\author` and `pdfauthor` both read "Curated by Paata Ivanisvili" (also in `pdfinfo` and in the running heads).
  - The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
  - No company or product names, e-mail addresses, URLs, `\email`, `\address` or `\thanks` appear beyond the mandated acknowledgment.

The optional title nit on Remark 9.10 from the revision-1 round remains optional.
