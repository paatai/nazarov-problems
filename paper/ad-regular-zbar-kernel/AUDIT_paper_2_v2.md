# Paper audit 2 (independent) — version 2 of `paper/ad-regular-zbar-kernel/` (N053)

- Audited: source commit 94d66df4; `main.tex` md5 8de3b34922b610c6b9830cd1cc644de7 (identical at 94d66df4 and in the working tree); `main.pdf` md5 320c5c22f1152e6141c721eadaf3cd99 (working tree), 32 pp.
- Method: first an independent referee read of the new material (§7.1, §§8–11, the credit section §1.8 and the open problems §15), deriving the key steps before reading each proof; then a comparison with `targets/ad-regular-zbar-kernel/AUDIT.md` (third pass and verdict), `constructor_C.md`, `audit_hostile_C.md`, `blind_reconstruction_C2.md` and `STATUS.md`.
- Independence: I did not read `AUDIT_paper_1.md`, `AUDIT_paper_2.md` (version 1 audits) or any other report on version 2.
- Scratch files: `code_audit2_v2/` (listed at the end). No git writes; `main.tex` was not edited (md5 checked after every run).

## Verdict: PASS WITH FIXES

I found no mathematical error in the new material. I reproved Theorem A for every group from the version 1 lemmas, and I reproved the non-stationary steps of Theorem E. I checked Theorem F with Lemmas 9.1–9.7, including the two flagged steps (Lemma 9.2 and Lemma 9.5(d)), and checked Theorem C(b), Theorem G and Theorem D line by line. All nine scripts reproduce their stored outputs exactly. The citations are accurate, and the formalities and the clean build are in order.

The four required fixes all concern how the scope, the verification levels and the open problems are stated:

- **R1:** the abstract omits hypothesis (F3), without which the touching claim is false.
- **R2:** open problem 2 lists as open a case that the paper's own proofs cover.
- **R3:** open problem 3 lists as open a result already in the literature (J. Wang 1997).
- **R4:** the first verification item claims that all of Theorem E was fully reconstructed and audited, but only its unboundedness statement was.

## Required fixes

Each OLD text occurs exactly once in `main.tex`. The paper with R1–R4 applied builds cleanly in `/tmp/n053_audit2_v2_fixcheck`: three passes, no undefined references, 33 pages (`code_audit2_v2/check_fixes.py`, `check_fixes.txt`).

### R1. Abstract: the touching Moran claim needs (F3), and the whole-span claim needs uniform separation

Theorem F assumes (F3): no $E_\zeta$ with $\zeta\in\Omega(\omega)$ lies in a line. The abstract mentions only "a uniform strong open set condition", and read with the abstract's earlier hypothesis "$E$ not contained in a line", the claim is false. Take the patterns $a=\{z/2,\ z/2+1/2\}$ and $b=\{z/2,\ z/2+1/2+i/4\}$ with $O=(0,1)\times(-1/2,1/2)$. They satisfy (F1), and (F2) with $n_0=2$ and $\eta_0=1/4$. For $\omega=baaa\cdots$, $E_\omega=[0,1/2]\cup([1/2,1]+i/4)$ is not contained in a line, yet $T_K$ is bounded on $L^2(\mu_\omega)$: on each segment $K$ is a multiple of the Hilbert kernel, and the interaction between the two segments is a smooth kernel. Also, Corollaries D1 and D2, which give the whole span, are proved only under the uniform strong separation condition.

Location: abstract (line 64).

OLD:
```latex
both when the pieces are uniformly separated and when they touch under a uniform strong open set condition, and to graph-directed sets. For the whole span we obtain them for Moran sets whose sequence of patterns has a periodic sequence in its orbit closure,
```
NEW:
```latex
both when the pieces are uniformly separated and when they touch under a uniform strong open set condition, provided in the latter case that no Moran set given by a limit of shifts of the sequence of patterns lies in a line, and to graph-directed sets. For the whole span we obtain them for uniformly separated Moran sets whose sequence of patterns has a periodic sequence in its orbit closure,
```

### R2. Open problem 2: the paper already proves the whole span when all linear parts are $\pm\mathrm{id}$

The proofs of Theorems E and F are written for every admissible twisted kernel (line 889: "We prove, for every admissible kernel $k$ ..."; line 1027 likewise). A kernel $k\in\cK\setminus\{0\}$ is admissible with twists $\varepsilon^a_j=\pm1$ whenever every $L^a_j\in\{\mathrm{id},-\mathrm{id}\}$:

- all four kernels $K,\bar K,C,\bar C$ are odd, so $k(-\zeta)=-k(\zeta)$;
- $\Real(\bar\alpha k)\in\cK$, since $\cK$ is closed under conjugation.

Together with Lemma 2.11 (Cotlar's inequality) and Lemma 8.4(d), this gives the conclusions of Theorems E and F for every $k\in\cK\setminus\{0\}$ and every $\omega$, for instance for all rotation-free patterns. The item currently says that "we do not know whether the conclusion holds for every $\omega$", without this exception.

Location: §15, item 2 (line 1233).

OLD:
```latex
Theorems~\ref{thm:E} and \ref{thm:F} concern $K$ (and $\bar K$).
```
NEW:
```latex
Theorems~\ref{thm:E} and \ref{thm:F} concern $K$ (and $\bar K$). Their proofs apply to every admissible twisted kernel (Section~\ref{sec:moran}); since every kernel in $\cK$ is odd, they give the conclusions for every $k\in\cK\setminus\{0\}$ when all linear parts $L^a_j$ are $\pm\mathrm{id}$, and the problem concerns patterns with other linear parts.
```

### R3. Open problem 3: the graph-directed analogue of Schief's theorem is known

J. Wang, *The open set conditions for graph directed self-similar sets*, Random Comput. Dynam. 5 (1997), no. 4, 283–305 (MR1483871), proves the following for strongly connected Mauldin–Williams graphs: the graph-directed OSC, the graph-directed SOSC (open sets with $U_u\cap K_u\ne\emptyset$ for every vertex $u$), and $\mathcal H^s(K)>0$ are equivalent.

I checked the statement and the definitions in Wang's 1994 UNT dissertation, *Topics in Fractal Geometry*, Theorem 2.2.6, which is the source of the 1997 paper. The definitions there match the condition used in Theorem G. Bounded open sets are obtained by intersecting with a disc $B$ satisfying $S_e(B)\subset B$, as in Lemma 9.8.

So, since $\Gamma$ is strongly connected and the open set condition gives $0<\cH(E_v)<\infty$ [MW88], Theorem G already holds under the graph-directed OSC. The sentence "we do not know whether the open set condition alone suffices" is therefore inaccurate. The authors may want to check the theorem number in the published version.

Location: §15, item 3 (line 1234).

OLD:
```latex
Theorem~\ref{thm:G} assumes the strong form of the graph-directed open set condition; we do not know whether the open set condition alone suffices, as Schief's theorem gives for a single set \cite{Sch94}.
```
NEW:
```latex
Theorem~\ref{thm:G} assumes the strong form of the graph-directed open set condition; since $\Gamma$ is strongly connected, the open set condition alone implies it, by Wang's extension \cite{Wan97} of Schief's theorem \cite{Sch94} (intersecting the open sets with a large disc $B$ with $S_e(B)\subset B$ for all $e$ makes them bounded), so Theorem~\ref{thm:G} holds under the graph-directed open set condition.
```
Location: bibliography (line 1295).

OLD:
```latex
\bibitem{Wal82} P. Walters, \emph{An Introduction to Ergodic Theory}, Graduate Texts in Mathematics~79, Springer, New York, 1982.
```
NEW:
```latex
\bibitem{Wal82} P. Walters, \emph{An Introduction to Ergodic Theory}, Graduate Texts in Mathematics~79, Springer, New York, 1982.

\bibitem{Wan97} J. Wang, \emph{The open set conditions for graph directed self-similar sets}, Random Comput. Dynam. \textbf{5} (1997), no.~4, 283--305.
```

### R4. Verification levels: only the unboundedness in Theorem E was fully reconstructed and audited

Theorem E states four things: AD-regularity, pure unrectifiability, divergence almost everywhere, and unboundedness. The record covers less than that:

- **Constructor and coordinator.** The constructor's Theorem E is unboundedness only (`constructor_C.md`, lines 1020–1022). The coordinator's VERIFIED item is "$T_K$ ... is unbounded on $L^2(\mu')$ ... (full blind proof)", plus non-collinearity (`AUDIT.md`, lines 64–66).
- **Blind reconstruction R5.** It proves unboundedness, non-collinearity and total disconnectedness. It derives the divergence almost everywhere only in its "SSC remark", which it marks "⚠ flag for audit".
- **Pure unrectifiability.** In the paper, the pure unrectifiability in Theorem E is proved by Lemma 9.2 (line 889), which the paper itself lists in the second verification item as less checked.

The divergence almost everywhere in Theorem E is therefore in the same position as the one in Theorem A for infinite $G$. It was pointed out by the blind reconstruction, and it is proved by combining checked ingredients: the transport argument of Lemma 8.10, which does not use boundedness, and the proof that $B<\infty$ is impossible. I have checked this combination; see Focus 2 below.

Location: §1.8, first item of the list (line 214).

OLD:
```latex
\item \emph{Full independent reconstruction and audit:} Theorem~\ref{thm:E}, including the fact that no uniformly separated Moran set lies in a line;
```
NEW:
```latex
\item \emph{Full independent reconstruction and audit:} the unboundedness in Theorem~\ref{thm:E}, including the fact that no uniformly separated Moran set lies in a line (the pure unrectifiability in Theorem~\ref{thm:E} is proved by Lemma~\ref{lem:touchpu}, see the next item, and its divergence almost everywhere is discussed in the last item);
```
Location: §1.8, last item of the list (line 217).

OLD:
```latex
the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}); it was pointed out by the second blind reconstruction of the third pass, and its proof combines lemmas of version~1 that were checked. It is marked~\flagged.
```
NEW:
```latex
the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}) and in Theorem~\ref{thm:E}. Both were pointed out by the second blind reconstruction of the third pass. The first combines lemmas of version~1 that were checked, and is marked~\flagged; the second combines the transport argument of Lemma~\ref{lem:morandich}, which the blind reconstruction gave under the assumption of boundedness but which does not use it, with the reconstructed proof that $B<\infty$ is impossible.
```

## Optional suggestions (not required)

**S1 (recommended). Theorem G, Step 2: conditioning on the vertex at time 0.**

In the graph-directed case, past and future are independent only given the vertex at time 0. The recurrence step of Lemma 9.5(d) therefore needs the tail bound for $s_0$ under the conditional law of the past.

- By the forward Markov property, the stated bound ($p_*$ per aligned block) holds under the stationary measure.
- Conditioning divides it by at most $\min_v\pi_v$.
- So $S_0$ must be chosen with $\varepsilon(S_0)<\min_v\pi_v/2$, not $<1/2$.

The statement is unaffected; the change is one sentence. Location: line 1107.

OLD:
```latex
In Lemma~\ref{lem:touchlivsic}(c), the blocks of the past, read from its far end, form a Markov chain, and each is special with probability at least $p_*$ given the earlier ones.
```
NEW:
```latex
In Lemma~\ref{lem:touchlivsic}(c), by the Markov property each aligned block of the past is special with probability at least $p_*$ given the edges at all deeper levels; so the tail bound for $s_0$ holds under the stationary measure, and, conditionally on the vertex at time $0$, after division by $\min_v\pi_v$. Accordingly, $S_0$ in Lemma~\ref{lem:touchlivsic}(d) is chosen with $\eps(S_0)<\min_v\pi_v/2$.
```

**S2. A § mark for the divergence in Theorem E** (only if R4 is adopted), so that every unchecked combination carries a mark. Location: Lemma 8.10 (line 799).

OLD:
```latex
In particular, if $B=\infty$ then $T^*_k1=\infty$ $\mu_\omega$-almost everywhere.
```
NEW:
```latex
In particular, if $B=\infty$ then $T^*_k1=\infty$ $\mu_\omega$-almost everywhere~\flagged.
```

**S3. State the admissible-kernel strengthening where readers will see it** (see R2). Location: §1.5 (line 164).

OLD:
```latex
we prove Theorem~\ref{thm:E} separately, since its proof is simpler and was checked more thoroughly.
```
NEW:
```latex
we prove Theorem~\ref{thm:E} separately, since its proof is simpler and was checked more thoroughly. Both proofs give $T^*_k1=\infty$ almost everywhere for every admissible twisted kernel $k$ (Section~\ref{sec:moran}); so when all linear parts $L^a_j$ are $\pm\mathrm{id}$, the conclusions hold for every $k\in\cK\setminus\{0\}$.
```

**S4. Qualify the first sentence of the abstract.** It is broader than what is proved: self-similar sets without the OSC, and Moran sets with touching pieces outside (F1)–(F3), are not covered. Location: line 64.

OLD:
```latex
We show that self-similar sets and Moran sets of finitely many patterns give no such example.
```
NEW:
```latex
We show that self-similar sets with the open set condition and Moran sets of finitely many patterns, under the separation conditions below, give no such example.
```

**S5. Wang's theorem allows the OSC in Theorem G itself** (in §1.6 and in the statement). This would also make "and to graph-directed sets" in the abstract match the OSC hypothesis used there for self-similar sets.

**S6. Nits; no action needed.**

- Lemma 9.1(d): the discs lie in $B(z,2s)$, so $N_0=4D^2/(r_{\min}\rho_0)^2$ suffices; the 9 is harmless.
- Lemma 9.4(a) should say explicitly that a coding of $p$ beginning with $us'$ is chosen; one exists by Lemma 9.1(a),(c).
- If both version 2 audits concur on Section 7.1 and on R4, the last verification item could say "checked only by the paper audits of version 2" instead of "not covered by any check".

## Report on the points of the task

### 1. Theorem A for infinite $G$ (§7.1): correct, reproved

I derived the argument before reading it.

1. **Dichotomy without boundedness (Lemma 7.2).** The transport uses only:
   - the oscillation bound $C_{\rm osc}$ on $E_u$;
   - the change of variables with isometric twists;
   - Lemma 2.12 (the bound $2c_0/\delta_1$ with $c_0=1$ for $K$);
   - Lemma 2.7 (almost every coding contains $u$).

   None of these uses boundedness. So $B=\infty$ gives $T^*_K1=\infty$ almost everywhere, after intersecting countably many full-measure sets.
2. **The Livšic lemma needs only $B<\infty$ (Lemma 7.3).**
   - The Cesàro means satisfy $|h_N|\le B$.
   - $U$ is weak-$*$ continuous: it is the adjoint of $U^*f=\sum_jr_j\varepsilon_j^T(f\circ S_j)$, a contraction of $L^1$.
   - The backward-orbit estimate uses only that $F$ is Lipschitz on first-level cylinders and that the twists are isometries.
   - Recurrence follows from Lusin's theorem and Birkhoff's theorem for $\tau$, which is conjugate to the inverse of the two-sided Bernoulli shift.
   - The solution extends continuously to all of $E$.
3. **Closing the argument.** $J=11$ and $J'=22$ are rotation words (the square of a reflection is the identity) with centres $x_1\neq x_2$. Lemma 7.6 and Proposition 5.7 give the contradiction, and non-collinearity is automatic under the SSC (Remark 2.6).

So $T^*_K1=\infty$ almost everywhere for every $G$. Principal values then fail, and $T_K$ is unbounded on every AD-regular $\mu'$ with support $E$ (Lemma 2.11 and Lemma 2.4(d)). This matches the blind reconstruction's Discrepancy 2. I found no gap. The remark that this is a second proof for finite $G$ is correct.

### 2. Theorem E (§8): correct, reproved

- **No recurrence assumption on $\omega$.** Lemma 8.10 transports a cylinder sum from $E_\zeta$, $\zeta\in\Omega(\omega)$, to $E_\omega$:
  - The times $t_i$ with $(\sigma^{t_i}\omega)|N=\zeta|N$ exist for every $\zeta\in\Omega(\omega)$ by the definition of the $\omega$-limit set.
  - The events "$u$ occurs in the window after $t_i$" use disjoint coordinates and have probability $r^\zeta_u$, so the second Borel–Cantelli lemma applies.
  - The environment change costs $8c_0r_{\max}^ND/(r_u\delta_1)^2$ (Lemma 8.4(c)).

  Everything afterwards takes place on $\Omega$, never on $\omega$.
- **The $\omega$-limit set and its natural extension.**
  - An ergodic $\lambda$ on $\Omega$ exists [Wal82, Theorems 6.9 and 6.10].
  - The skew product has the invariant measure $m=\int\PP_\zeta\,d\lambda$, since $\sigma_*\PP_\zeta=\PP_{\sigma\zeta}$.
  - The natural extension $\hat m$ is ergodic: approximate by functions of finitely many coordinates, and use the independence of disjoint coordinate blocks under $\hat\PP_{\hat\zeta}$.
  - The Livšic estimate needs two points with the same environment and the same past. Such a common good past exists because pasts and futures are independent given $\hat\zeta$; Fubini's theorem then gives $\Omega_2$, invariant along the backward orbit.
- **Uniform constants.** $A$, $C_{\rm osc}$, $L_F$ and $L'=L_Fr_{\max}/(1-r_{\max})$ do not depend on $\zeta$. This is essential in Lemma 8.15(c): the remainder $\tilde h_{\zeta^{(k)}}(\Phi_kx)-\tilde h_{\zeta^{(k)}}(\Phi_kq)$ involves a different function at each level, and it is bounded by $L'r_{\max}^k|x-q|$ only because $L'$ is uniform.
- **Cone separation by transition similarities.**
  - Cones are increasing unions $\bigcup_k\Phi_k^{-1}(E_{\zeta^{(k)}})$, with gaps at least $\delta_1/r_{\Phi_k}$.
  - On $E$ the field equals $\tilde h(q)-\tilde h$, independently of the past.
  - The rigidity Lemma 8.16 then gives $\nu=\nu'$. Its ingredients are the sum theorem and Hurewicz–Wallman Ch. IV for connectivity, Taylor rigidity, $\partial_{\bar z}^2K=-\pi\partial_z\delta_0$ and Lemma R.
  - Changing the letter at level $j$ gives $g_{j,i}=\Phi_k'^{-1}\Phi_k$, independent of $k\ge j$ and preserving $\cC$.
  - The gaps exclude non-trivial translations. Lemma 8.17 (the commutator of two non-translations with different centres is a non-zero translation; orientation-reversing elements are handled by squares and conjugation) gives a common fixed point $c^*$.
  - Finally $\delta_1/r_{\Phi'_j}\le\operatorname{dist}(g_{j,i}E,E)\le(\rho+1)D^*$, so $\delta_1\le2r_{\max}^jD^*$, which is false for large $j$.

### 3. Theorem F, Lemma 9.2, special pasts, Cartan: correct

- **Lemma 9.1(a)–(f): correct.** In (e) every coding of $p$ with $d_u(p)>0$ begins with $u$, by null overlaps and full support.
- **Lemma 9.2 (pure unrectifiability, flagged §): correct and complete.**
  - At a point of density (Mattila 6.2) with an approximate tangent (Mattila 15.19), $\mu_\zeta$ concentrates near the tangent line.
  - Blowing up along $S_{u_n}$ and using compactness of $\Omega$, $\mu_{\sigma^n\zeta}\to\mu_{\zeta_*}$ by Lemma 9.1(e).
  - The portmanteau theorem then shows that $\mu_{\zeta_*}$ is carried by a line, contradicting (F3).
  - Total disconnectedness follows from Besicovitch–Federer (Mattila 18.1).
- **Lemma 9.4: correct.** Good triples give margins at both ends of the annulus. The $L^2$ bound in (b) is integrable by Lemma 9.1(c).
- **Lemma 9.5: correct.**
  - (c): backward margins are at least $\max(r_{\Phi_j}\rho(x),\,r_{\min}^{j^*}\eta_0)$, with $\kappa=r_{\max}r_{\min}^{-\theta}<1$ and tails uniform in $\hat\zeta$.
  - (d) (flagged §): given $\hat\zeta$, the pasts good for $\xi$ and good for $\xi'$ have full conditional measure, and $\{s_0\le S_0\}$ has conditional measure at least $1/2$, so a common past exists. $L_\eta$ is uniform.
- **Hostile fix m1 (special pasts only): properly implemented.**
  - The coboundary and cone identities are used only along special pasts. Lemma 9.7 bounds the remainder at the special levels $K_i$, where both points are $\eta_0$-deep.
  - Symmetries change only the letter at level $K_i+1$, which keeps the past special.
  - Translations are excluded by a blow-down at special levels, which would put a segment in $E_{\zeta_*}$, contrary to Lemma 9.2.
  - The final contradiction uses (F1).
- **Cartan.** Version 2 does not use Cartan's closed-subgroup theorem, and correctly has no citation for it.
  - The constructor's argument (`constructor_C.md`, Lemma 11.5 second proof, and Lemma 11.5′) is correct: a non-discrete closed subgroup of $\mathrm{Isom}(\mathbb R^2)$ contains a one-parameter group of translations or of rotations about a point, whose orbit puts an arc into $E^{(0)}$ near a deep point.
  - The paper replaces it with Lemma 8.17 plus the no-translation argument, which needs less.

### 4. Theorem C(b), Theorem G, Theorem D: checked completely, correct

- **Theorem C(b).**
  - Lemma 9.8 checks out: Schief gives the SOSC; intersecting with $B(c,R)$ makes $O$ bounded; the single environment satisfies (F2); and the Hutchinson identification $\mu=\cH|_E/\cH(E)$ holds via $W_1$.
  - The transport $\|T_{k\circ L_u,\varepsilon}\|\le\sup\|T_{k,\varepsilon'}\|$ needs only $\mu|_{E_u}=r_u(S_u)_*\mu$.
  - Finite $G$: $k_G$ is admissible, and the proof of Theorem F contradicts Cotlar.
  - Infinite $G$: Lemma 7.7 applies verbatim, then MMV96 with Lemma 9.2, or C(a).
  - C(c) and Remark 9.9 are also correct.
- **Theorem G: correct.**
  - Step 1 checks out: special paths of one length $n_0$; the Markov property; null overlaps; AD-regularity; non-collinearity passes between vertices; pure unrectifiability; and $\cH|_{E_v}=\cH(E_v)\mu_v$ (Perron–Frobenius uniqueness and $W_1$ contraction).
  - In Step 2, the return times are visits to $v$, handled by the strong Markov property, and the Livšic argument runs over the Markov shift.
  - Swapping a block $\gamma$ for $\gamma'$ (same endpoints, same length) keeps special pasts special. The common fixed point then gives $S_\gamma(w)=S_{\gamma'}(w)$ with $w\in O_{u'}$, contradicting $S_e(O)\cap S_{e'}(O)=\emptyset$.
  - Step 3 checks out: the sets $H_w$ are right cosets of $G_1$, and $g\mapsto gL_e$ is a bijection. For infinite $G_1$, a torsion subgroup of the finitely generated abelian group $H\cap SO(2)$ is finite, so the semigroup contains a rotation of infinite order.
  - The only point needing a sentence is S1.
- **Theorem D (Lemma 10.1): correct.**
  - Uniform bounds survive rescaling.
  - Smooth and sharp truncations differ by $O(A)$.
  - The bilinear forms converge, controlled by the Besicovitch maximal function (Mattila 2.19).
  - Restricting to a cylinder $E'_u\subset V'$ uses $\cH|_{E'_u}=r_u(S_u)_*\cH|_{E'}$, which holds for every similarity, and then C(b).
  - Corollaries D1 and D2 are correct.

### 5. Verification levels, credit, open problems

- **Verification levels.** These match `AUDIT.md`, the hostile audit and blind reconstruction C2, except for R4. The § marks are placed on exactly the items the list describes: the proof of Theorem A, Lemma 9.2, Lemma 9.5(d), C(b), and the proofs of Theorems G and D.
- **Credit.** These attributions are accurate:
  - Theorem D and the Livšic steps are "known in substance".
  - Theorems E, F, G, C under the OSC, and C(c) are "new as far as we can tell".
  - The principal-value statements come from Huovinen's theorem, pure unrectifiability and the zero–one law.
  - [CM14, Remark 2.5] covers rotation-free gaskets.
  - [CU15, Theorem 4.1] is described in §1.2 and §15.
- **Open problems.**
  - Items 1 and 4 are accurate.
  - Items 2 and 3 need R2 and R3.
  - The divergence for infinite $G$, open in version 1, is correctly no longer listed.

### 6. Numerics and citations

- **Reruns.** All nine scripts in `code/` were rerun in copies, single-threaded, with `nice -n 10`: touching_T4, touching_T4R, crosscheck_T4, multipole_check, compare_bounds, indep_cm, and twisted_scan H7 5, T3 8, Sq4 7. Each regenerated `.txt` is identical to the stored one apart from timing lines (`code_audit2_v2/rerun_summary.txt`).
- **Table 2.** Every value and bound matches, for $T_4$ (words $1, 10, 13$ and $101/110$) and for $T_4^R$ (words $11, 101, 110, 112, 113$).
- **Error bounds.** The worst ratio of the error to the stated bound is 0.308 (the paper says at most 0.31).
- **Twisted scans.** The ratios match §14: H7 0.0147–0.0194, and 0.0193, 0.0156, 0.0164 at the irrational angles; T3 0.0518–0.0795, and 0.0792, 0.0640, 0.0509; Sq4 0.0032 at $\alpha=0$, with a 5.7% change under extrapolation.
- **Hand checks.** I verified by hand:
  - the fixed points $x_1=(1+i)/3$ and $x_{101}=\tfrac{10}{21}(1+i)$;
  - $\Phi(vu)=\varepsilon_v\Phi(uv)$;
  - $\Phi_K(11)=0$ on $T_4^R$ and $\Phi_K(11)=2\Phi_K(1)$ on $T_4$.
- **Citations.** These are accurate as used:
  - CM14 Theorem 2.3 and Remark 2.5; CU15 Theorem 4.1, Corollary 5.2 and Theorem 3.6;
  - Schief; Hutchinson §5.3 and §4.4; Mauldin–Williams;
  - Huovinen 1997 and 2001, including Theorem 3.1 and Corollary 3.8;
  - Chunaev and Chunaev–Mateu–Tolsa (journal, volume and pages);
  - Mattila 2.19, 6.2, 6.9, 15.19 and 18.1; Walters 1.19, 6.9 and 6.10; Hurewicz–Wallman II 2 and Ch. IV.

  Cartan is not cited and not needed. The one missing citation is Wang 1997 (R3).

### 7. Formalities

- The author line is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfauthor and the PDF Author field are both "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- There are no other company or product names, emails, URLs, `\thanks` or `\address`.
- A clean build of a scratch copy in `/tmp/n053_audit2_v2_build` ran three pdflatex passes with exit 0, no undefined references or citations, and 32 pages. Its extracted text is identical to the working-tree `main.pdf`.
- The only warnings are the two overfull boxes recorded in STATUS: an hbox 3.09pt too wide at lines 971–972, and a vbox 2.31pt too high.

## Scratch files (`code_audit2_v2/`)

- `rerun.sh`, plus `rerun/` (copies of the scripts and the regenerated `.txt`, `.stdout`, `.stderr` and `rerun_log.txt`); `compare_reruns.py` and `rerun_summary.txt`.
- `build_check.sh` and `build_check.txt`: clean build, PDF metadata, text comparison and formalities.
- `check_fixes.py` and `check_fixes.txt`: uniqueness of every OLD text, and a build of the paper with R1–R4 applied.
- `verify_report_blocks.py` and `verify_report_blocks.txt`: every OLD/NEW block in this report is one of the tested pairs, and each OLD occurs exactly once.

## Confirmation round (version 2, revision 1)

- Checked: commit 98a16640; `main.tex` md5 a00ba68e432a8d7efa58491dc889ed3f (identical at 98a16640 and in the working tree); `main.pdf` md5 1efab8b75216524b6c07f6cf21518222 (working tree), 33 pp.
- Method: I read every changed paragraph of `git diff 94d66df4 98a16640 -- paper/ad-regular-zbar-kernel/main.tex` against the revision 1 table in `STATUS.md`. I also reread what each change depends on:
  - Definitions 2.2 and 8.1; Lemmas 2.4(d), 2.11, 8.4(b), 9.1(d) and 9.5(c),(d);
  - the statements of Theorems A and G, and §14.1;
  - the first-pass record in `targets/ad-regular-zbar-kernel/AUDIT.md`.
- Independence: I still have not read `AUDIT_paper_1_v2.md`. I judged audit 1's fixes from the revised text alone.
- Scratch: `code_audit2_v2/confirm_v2r1.sh` and `confirm_v2r1.txt`. No git writes; `main.tex` was not edited.

### Verdict: PASS

All four required fixes of this audit are applied correctly. Audit 1's fixes F1–F8 and the optional changes made with them introduce no error. The corrected Step 2 of the proof of Theorem G is right. The build is clean and the formalities hold. No fix remains.

### 1. Required fixes of this audit

- **R1 (abstract).** Applied, merged with audit 1's F1.
  - The touching claim now carries "provided in the latter case that no Moran set given by a limit of shifts of the sequence of patterns lies in a line", which is hypothesis (F3).
  - It is followed by F1's "and to graph-directed sets with a graph-directed strong open set condition".
  - The whole-span sentence is restricted to uniformly separated Moran sets, as required.
  - The new first sentence names only OSC self-similar sets and uniformly separated Moran sets. This understates Theorem F but is true.
- **R2 (open problem 2).** Applied verbatim, with a reference to the new Remark 9.10. The closing clause now reads "when some linear parts are not $\pm\mathrm{id}$", which is exactly the case left open.
  - I checked Remark 9.10. The four basis kernels are odd, so $k(L^a_j\zeta)=\pm k(\zeta)$ for $L^a_j=\pm\mathrm{id}$. Every $\R$-linear $\ell:\C\to\R$ has the form $\Real(\bar\alpha\,\cdot)$, and $\Real(\bar\alpha k)\in\cK$ because $\cK$ is closed under conjugation. So $k$, with $V=\C$ and twists $\pm1$, is admissible in the sense of Definition 8.1.
  - Unboundedness then follows from $T^*_k1=\infty$ a.e. by Cotlar (Lemma 2.11), the comparison $\mu'=g\mu_\omega$ (Lemma 8.4(b) or 9.1(d)) and the argument of Lemma 2.4(d).
  - The same statement after Theorem F in §1.4 and in the abstract is accurate. Both labels it uses (`def:moranker`, `rem:pmid`) resolve.
- **R3 (open problem 3, Wang).** Applied, merged with audit 1's F5. The `\bibitem{Wan97}` is exact.
  - I checked the new paragraph after Theorem G in §1.5. A disc $B=B(c,R)$ with $R>\max_e|S_ec-c|/(1-r_e)$ satisfies $S_e(\overline B)\subset B$. It contains every $E_v$, since the list $(\overline B)_v$ is mapped into itself, so $E_v=\bigcup_eS_e(E_{t(e)})\subset B$.
  - Intersecting with $B$ keeps the inclusions $S_e(O_{t(e)}\cap B)\subset O_{s(e)}\cap B$, the disjointness, and $O_v\cap E_v\ne\emptyset$.
  - If Wang's strong condition gives $U_v\cap E_v\ne\emptyset$ for one vertex only, strong connectivity gives it for all, since $S_\gamma(U_v\cap E_v)\subset U_w\cap E_w$ for a path $\gamma$ from $w$ to $v$.
  - These are exactly the hypotheses of Theorem G, so "Theorem G holds under the graph-directed open set condition" is correct, in §1.5 and in §15.
- **R4 (verification levels).**
  - The first item now covers only "the unboundedness of $T_K$ in Theorem E", with R4a's parenthesis ("rests on" replaces "is proved by").
  - The last item, merged with audit 1's F4, lists three things: the divergence a.e. in Theorem A for infinite $G$; the divergence a.e. in Theorem E through Lemma 8.10; and Lemma 9.2. It keeps R4b's description of the Theorem E combination verbatim.
  - Lemma 8.10's divergence sentence now carries § (S2), so "These steps are marked §" is true.
  - The item says the paper audits verified these proofs in full. That is true of this audit (points 1–3 of the report above). For audit 1, I rely on `STATUS.md`.

### 2. Audit 1's fixes

- **F1–F2 (scope).** The abstract and §1.1 now claim exactly what is proved:
  - OSC self-similar sets (Theorem C);
  - uniformly separated Moran sets (Theorem E);
  - touching Moran sets under (F1)–(F3) (Theorem F);
  - graph-directed sets under the strong graph-directed OSC (Theorem G);
  - the whole span for uniformly separated Moran sets with a periodic sequence in the orbit closure (Corollaries D1, D2), and for $\pm\mathrm{id}$ patterns (Remark 9.10).
- **F3–F4 (verification levels).**
  - "The first pass produced no result used here and was not checked" agrees with `AUDIT.md` ("Not audited").
  - That the second pass confirmed Theorem A "without the divergence almost everywhere for infinite $G$" agrees with §7.1: version 1 listed that case as open.
  - The third-pass sentence agrees with `AUDIT.md`: the first blind reconstruction produced no output, and the pass was checked by its audit and the second reconstruction.
  - Two additions to the second item are accurate: the first-return proof gives the divergence only for finite $G$, and the written proofs of Lemmas 9.2 and 9.5(d) were checked only by the paper audits.
- **F5, F6.** See R3 and R2.
- **F7 (Theorem G, Step 2): correct.**
  - Under the stationary measure on $\hat X$, read the past forward in time from the far end of a finite window. By the Markov property, each aligned block is special with probability at least $p_*$ given the earlier blocks. So the bound in the proof of Lemma 9.5(c) holds with $p_*$ in place of $r_{\min}^{n_0}$.
  - The law of the past given the vertex at time 0, which replaces $\hat\PP_{\hat\zeta}$, satisfies $\PP(\,\cdot\mid v_0=v)\le\PP(\,\cdot\,)/\pi_v$. This gives the bound $\eps(S)/\min_v\pi_v$.
  - With $\eps(S_0)<\min_v\pi_v/2$, the pasts that are good for both futures and have $s_0\le S_0$ have conditional probability above $1/2$. That is all Lemma 9.5(d) uses. Independence of past and future given the vertex at time 0 is stated in Step 2.
  - $\Lambda_0(\eta)$ and $L_\eta$ keep their form with the new $S_0$.
  - The other uses of the past measure in the proof are almost-sure statements, which conditioning on an event of positive probability does not affect.
  - This also settles my optional S1.
- **F8: correct.** §7.1 proves the divergence, the failure of principal values and the unboundedness, which form the first part of Theorem A. It does not prove the statement on homothety words for finite $G$.
- **Optional changes made with them: no error.**
  - S2 and S3: see above.
  - O1: $T_4$ is rotation-free (maps $z/4+b$), and its fixed point $x_1=(1+i)/3$ lies in $O=(0,1)^2$ with $\Phi_K(1)\ne0$. This matches the description of [CU15, Theorem 4.1] in §15 item 3.
  - O3: Lemma 9.2 for a constant environment applies under the OSC through Lemma 9.8.
  - O4: accurate.

### 3. Build and formalities (`confirm_v2r1.txt`)

- **Scratch build.** A copy in `/tmp/n053_audit2_v2r1_build` ran three pdflatex passes with exit 0. The log has:
  - no errors, no LaTeX or package warnings, no undefined references or citations, and no rerun request;
  - 33 pages, and no "??" in the text;
  - extracted text identical to the working-tree `main.pdf`.
- **Box messages.** Only one overfull box remains: the 3.09pt `\hbox` at lines 973–974 (first paragraph of §9.3), unchanged from version 2. Version 2's 2.31pt `\vbox` is gone.
  - The one underfull `\vbox` (badness 10000) is on p. 28, which holds the proof of Theorem G and is stretched before §12. It is cosmetic, and the page renders normally.
- **Formalities hold.**
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor` and the PDF Author field both read "Curated by Paata Ivanisvili".
  - The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." (line 1247, and once in the PDF text).
  - There are no other company or product names, e-mails, URLs, `\thanks` or `\address`, in `main.tex` or in the PDF text.

## Confirmation round (version 2, revision 2)

- Checked: commit 6dc0c5b9; `main.tex` md5 66d643ca832cbaa175268c8d33b1aa7e (identical at 6dc0c5b9 and in the working tree); `main.pdf` md5 d896919dfdcfd7c910b470177fe4b722 (working tree), 33 pp.
- Scratch: `code_audit2_v2/confirm_v2r2.sh` and `confirm_v2r2.txt`. No git writes; `main.tex` was not edited. As before, I did not read `AUDIT_paper_1_v2.md`.

### Verdict: PASS

The only change from revision 1 is the stated one-line fix, and it is accurate. The build is clean and the formalities hold.

### 1. The change

- **Only change.** The diff of `main.tex` from revision 1 (98a16640) to the working tree has one hunk, at line 217, and both files have 1307 lines. At word level:
  - "unboundedness; it checked the" is inserted before "divergence almost everywhere";
  - "$G$;" becomes "$G$, where it follows from the fixed-point criterion;".

  The commit's other files (`STATUS.md`, the two audit reports and my `confirm_v2r1` files) are not part of the paper.
- **Accurate.** I checked the new sentence against the third-pass records.
  - In `constructor_C.md`, Theorem C.1 (unboundedness for every $G$) is proved in §§6–7. The general case goes through the induced first-return system of §7.
  - Theorem C.3 (finite $G$) gives a homothety word with fixed point in $O$ and $\Phi(w)\ne0$. It deduces $T^*_K1=\infty$ a.e. from the twisted fixed-point criterion under the OSC (Lemma 4.1, §6). The divergence a.e. for infinite $G$ is listed as open (open item (ii)).
  - The verdict table of `audit_hostile_C.md` marks Lemma 4.1, §6, the §7 first-return system, §8 and Theorems C.1–C.3 as VALID.
  - So the audit checked a proof that gives the unboundedness in Theorem C(a) for every $G$, and the divergence a.e. only for finite $G$, where it follows from the fixed-point criterion. That is exactly the new sentence. The revision 1 wording omitted the unboundedness for every $G$; the new wording is more precise.
- **Consistent.** The sentence fits the rest of the item: the blind reconstruction outlined the proof given here, which gives the divergence a.e. for every $G$ through Theorem F. It also matches the statement of Theorem C(a), which contains both the divergence and the unboundedness.

### 2. Build and formalities (`confirm_v2r2.txt`)

- **Scratch build.** A copy in `/tmp/n053_audit2_v2r2_build` ran three pdflatex passes with exit 0. The log has:
  - no errors, no LaTeX or package warnings, no undefined references or citations, and no rerun request;
  - 33 pages, and no "??" in the text;
  - extracted text identical to the working-tree `main.pdf`.
- **Box messages.** These are the same as in revision 1: the 3.09pt `\hbox` at lines 973–974 (unchanged since version 2), and the cosmetic underfull `\vbox` on p. 28.
- **Formalities hold.**
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor` and the PDF Author field both read "Curated by Paata Ivanisvili".
  - The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." (line 1247, and once in the PDF text).
  - There are no other company or product names, e-mails, URLs, `\thanks` or `\address`, in `main.tex` or in the PDF text.
- **No regressions.** The key phrases of R1–R4 and F7 are still present.
