STATUS: DONE (2026-12-07 14:48 UTC). No fatal error. 9 items VALID, 6 VALID WITH FIXES (all minor, §0.1). Prop 3/Cor 3.1 and Cor 4.1(c) are known results; nothing found settles (C).

# N223 lattice-lebesgue — hostile audit (with literature check) of `constructor_A.md`

Author: Curated by Paata Ivanisvili. Role: hostile auditor with literature check. Audited text: `constructor_A.md`,
"version 2 (annealing results and Example O numerics added in §8)", 2026-12-07. Third-party papers were downloaded to `/tmp/ll_host/`
only. Audit code: `code_audit/audit_checks.py` (single-threaded, numpy; output quoted in §3).

## 0. Verdicts

| item | verdict | fixes (§0.1) / remarks | literature (§4) |
|---|---|---|---|
| Theorem 1 | VALID | — | new as far as we can tell (elementary) |
| Corollary 1.1 | VALID | — | new as far as we can tell (elementary) |
| Lemma 2 | VALID | ledger wording only (L1) | standard |
| Proposition 3 | VALID | — | KNOWN: Yudin 1979, essentially the same proof |
| Corollary 3.1 | VALID | withdraw "the uniformity statement may be new" (L2) | KNOWN: Yudin 1979 as stated in DEKL 2017 (1.10) |
| Theorem 4 | VALID WITH FIXES | F1, F2 | new as far as we can tell (method: Yudin's decomposition with MPS for the transversal fibres) |
| Corollary 4.1(a) | VALID | — | new as far as we can tell |
| Corollary 4.1(b) | VALID WITH FIXES | F2, F3 | new as far as we can tell |
| Corollary 4.1(c) | VALID WITH FIXES | F4 | KNOWN: Nazarov–Podkorytov 1995 §0 item 1) (recalled there as known); Travaglini 1993 Thm 1 (integer vertices, all $n$) |
| Corollary 4.1(d) | VALID WITH FIXES | F5 | immediate from Theorem 4 |
| Theorem 4′ | VALID | constant is $a_n/2$, depends on $n$ only | partly known: method of Yudin 1979; localisation at a vertex in Travaglini 1993; the statement itself not found |
| Theorem 5 | VALID WITH FIXES | F6 | new as far as we can tell |
| Corollary 5.1 | VALID | — | new as far as we can tell |
| §7 (Example O, ML) | VALID WITH FIXES (heuristics correctly labelled) | F7 (wording) | (C) for Example O and ML $=$ (Q$^*_2$) open; nothing found |
| §8 (numerics) | VALID as numerics | — | — |

**Fatal errors: none.** Every proof was read line by line, all constants and thresholds were recomputed, and the set-theoretic
and counting steps were also checked by computer (§3).

**Literature: nothing found settles (C).** The conjecture is stated as open in Liflyand (2006) §4.2, and no later work found
claims it. Recent work (Konyagin 2025; Liflyand–Podkorytov 2026; Liflyand 2026; Nursultanov–Tikhonov–Weisz 2026; Burgin–Mao 2026;
Bloom–Green 2026) is about convex sets, polyhedra, hyperbolic crosses, $L^p$ with $p>1$, or inverse problems.

### 0.1 Fixes (all minor and fully specified)

- **F1 (Theorem 4, threshold).** Replace "$\lambda\ge\lambda_0(\kappa,\gamma,s_0,|\pi|)$" by the explicit
  $\lambda_0=\max\{(2^\gamma|\pi|/(\kappa s_0^\gamma))^2,\,9^\gamma\}$. This gives every inequality the proof needs:
  $\lambda\ge1$; $s_0\lambda\ge4$ (since $(2^\gamma|\pi|/(\kappa s_0^\gamma))^2\ge4^\gamma s_0^{-2\gamma}\ge4/s_0$);
  $\ln(I/i_*)\ge\frac1{2\gamma}\ln\lambda$; $I/i_*\ge\lambda^{1/(2\gamma)}\ge3\ge(i_1+1)/i_*$, so $I\ge i_1+1$ (the proof's "for $\lambda$
  large"); and $\ln\lambda\ge2\sqrt2\,\gamma\ln2$, i.e. $\ln^2\lambda\ge8\gamma^2\ln^22$, because $9>2^{2\sqrt2}\approx7.1$.
- **F2 (Theorem 4 and (H), open segments).** The count $|\Lambda^{(m)}|\ge\lfloor y_i\rfloor$ needs a *closed* segment. Either write
  "closed segment" in (H), or add: an open segment of length $L$ on a lattice line with spacing $|\pi|$ contains $\ge\lceil L/|\pi|\rceil-1$
  lattice points, so $1+|\Lambda^{(m)}|\ge\lceil y_i\rceil\ge y_i$ and the proof is unchanged. The second option is needed for
  Corollary 4.1(b), whose segment is open.
- **F3 (Corollary 4.1(b)).** (i) Record the constants: $\kappa=\min(1,2\sin(\theta/4)/|\pi|)$ and $s_0=\min(1,\tfrac12h|\pi|\sin(\theta/4))$
  (the proof has a strict inequality $s<h|\pi|\sin(\theta/4)$). (ii) The cone with vertex *at* the boundary point $v$ should be justified in
  one line. In a Lipschitz chart, $\Omega\cap U=\{y_n>\varphi(y')\}\cap U$ with $\mathrm{Lip}\,\varphi\le L$, and then
  $\{y:\ y_n-v_n>L|y'-v'|\}\cap B(v,h)\subset\Omega$ for small $h$. Grisvard's uniform-cone formulation is for points of $\Omega$ near $v$;
  the vertex at $v$ follows from the chart or by a limiting argument.
- **F4 (Corollary 4.1(c), wording).** Replace "polygons in the sense of [NP]" by "polygons (closed, bounded, equal to the closure of their
  interior, boundary a finite union of segments)". NP 1995 §0 allow arbitrary closed bounded polygons ("neither convex, nor connected;
  just bounded"), so (c) treats a subclass.
- **F5 (Corollary 4.1, header and (d)).** "(H) … in every lattice direction" holds for (a)–(c). Case (d) satisfies (H) only in the given
  direction $\pi$, with $\kappa:=\min(\kappa,1)$ and $s_0:=\min(s_0,1)$ to match the definition of (H).
- **F6 (Theorem 5).** The proof starts "Let $H$ be one of the hyperplanes and $S=H\cap\mathbb Z^n\neq\emptyset$". Add: a hyperplane with
  $S=\emptyset$ contains no point of $\Lambda_N(W)$ and is discarded, which only decreases $p$.
- **F7 (§7, wording).**
  (i) "$W_O$ … meets its boundary only at the four tips" should read "the closure of $W_O$ meets the boundary of the diamond only at the
  four tips, which are not in $W_O$".
  (ii) "each cusp's lattice set has Wiener norm of order $\ln^2N$" should read "at least of order $\ln^2N$ (Theorem 4 at the wide end,
  $\gamma=1$)". The upper bound is not proved and is not needed.
  (iii) "This is exactly (Q$^*_2$)" should read "equivalent to (Q$^*_2$)". ML with constant $C$ follows from (Q$^*_2$) with $2C$ by
  translating $I\times J$ to $Q_N$, and (Q$^*_2$) with $C$ is ML with $C$ and $I\times J=Q_N$.

### 0.2 Ledger and summary-table remarks (not errors in the proofs)

- **L1.** `NOTE.md` C2 says "for every subgroup $\Gamma\le\mathbb Z^n$". Lemma 2 states and proves only finite index, and only finite index
  is used (Theorem 5, $\Gamma=q\mathbb Z^n$). The general statement is also true: for a subgroup $\Gamma$, $1_{a+\Gamma}$ is the
  Fourier–Stieltjes transform of $e(-a\cdot\theta)\,dm_{\Gamma^\perp}(\theta)$, with $m_{\Gamma^\perp}$ Haar probability on the annihilator
  $\Gamma^\perp\subset\mathbb T^n$. Alternatively, for finite $A$ and $M$ large, $A\cap(a+\Gamma)=A\cap(a+\Gamma\oplus ML)$, where $L$ is a
  complement of the saturation of $\Gamma$. Either restrict C2 to finite index or add this line.
- **L2.** Summary row P3 ("the uniformity statement may be new, minor") and Corollary 3.1's parenthesis should cite DEKL 2017, eq. (1.10).
  It states, citing Yudin 1979, that every convex $E\subset\mathbb R^d$ containing a ball of radius $r\ge1$ has
  $L(E\cap\mathbb Z^d)\gtrsim(\ln(r+1))^d$, with implied constant depending only on $d$. So the uniformity is known.
- **L3.** For context: the exponent-1 version of (C), $L_N(W)\ge c\ln N$ for every bounded $W$ containing a ball, is immediate. Restriction
  to a lattice line is an $L^1$-contraction (average over the annihilator torus), and MPS applies on the line. Nothing in
  `constructor_A.md` claims more than it proves here.
- **L4.** `NOTE.md` C6 (piecewise-$C^2$ domains), outside this audit's list: Corollary 4.1(b) already gives
  $L_\lambda\ge c\ln^2\lambda$ *unconditionally* for piecewise-$C^2$ domains that are Lipschitz (all corners of interior angle in
  $(0,2\pi)$), and Corollary 4.1(d) covers extremes at polynomial cusps. The conditional route through Liflyand Thm 1.3 is needed only
  when every extreme is a flat cusp.

## 1. Cited statements, checked against the sources

- **(F3) MPS.** McGehee–Pigno–Smith, "Hardy's inequality and the $L^1$ norm of exponential sums", Ann. of Math. 113 (1981) 613–618,
  DOI 10.2307/2007000. Bibliographic data checked via Crossref; the original was not accessible here. The statement was checked in two
  independent secondary sources. Hanson, arXiv:2003.01561, Thm 1.1: for integers $a_1<\dots<a_n$ and complex $b_j$,
  $\int_0^1|\sum b_je(a_jt)|\,dt\ge C\sum|b_j|/j$. Jaming–Saba, arXiv:2311.17714, Theorem B: the same, with admissible explicit constants
  (e.g. $1/30$). (F3) matches, including complex coefficients, which (F4) needs. Reversed order via $t\mapsto-t$ is correct.
- **(F4) Hanson Thm 1.2.** For $A\subseteq\mathbb Z^r$ whose first coordinates are $a_{1,1}<\dots<a_{1,n}$:
  $\int|\sum_{a\in A}e(a\cdot t)|\ge C\sum_j\frac1j\int|\sum_{a^*\in A^*_1(a_{1,j})}e(a^*\cdot t)|$. Hanson's proof applies MPS in $t_1$ with
  coefficients $F_{A_m}(y)$ and then integrates in $y$, as (F4) says. The "rank" reading (empty fibres skipped, so the fibre at
  $m_0+i$ has rank $\le i+1$) is correct.
- **(F1), (F2).** Standard. $x\mapsto U^{\mathsf T}x$ is a measure-preserving automorphism of $\mathbb T^n$ for $U\in GL_n(\mathbb Z)$, and every
  primitive vector is the first row of a unimodular matrix.
- **(F5).** $|\sin\pi t|\ge2\|t\|$ gives $|D_N|\le\min(N,1/(2\|t\|))$, whose integral is exactly $1+\ln N$. Numerically
  $\|D_8\|_1=1.832\le3.079$.
- **(F6).** For $t\in[i-1,i]$ with $i\ge i_0+1$ we have $g(i)\ge g(t)$ and $i+1\le t+2\le3t$ since $t\ge1$. Correct. A grid check gives a
  minimum ratio of sum to $\frac13\int$ of $1.44$.
- **Liflyand (2006), §4.2**, read verbatim. Yudin's $\ln^nN$ lower bound is "for those generated by sets, assumed to be convex, closed,
  bounded, and containing a certain ball. Nazarov … his conjecture is that the only, in a sense, assumption should be the one that a ball
  is contained in a generating set. … This problem is still open." This matches (C) in `NOTE.md`.
- **Liflyand Thm 1.3**, cited in Comment (iii) of §5: a boundary piece of smoothness $[(n+2)/2]$ ($=2$ for $n=2$) containing a point with
  non-vanishing principal curvatures gives $\ge CN^{(n-1)/2}$. The comment is accurate.
- **Grisvard Thm 1.2.2.2** (Lipschitz boundary $\Leftrightarrow$ uniform cone property). Not re-checked against the book; F3(ii) makes the
  use self-contained.
- **Bertrand.** A prime exists in $(m,2m]$ for every $m\ge1$. Theorem 1 uses $p\in(N/2,N]$ for $N\ge4$, and Corollary 5.1 uses
  $q\in(p_N+1,2p_N+2]$. Both are correct.

## 2. Line-by-line audit

### 2.1 Theorem 1 — VALID

*(b)⇒(a′).*
- Since $\bar B(x_0,r)\subset[-D,D]^n$, we have $|x_{0,i}|\le D-r$, so $|b|_\infty\le\lambda D+1$.
- An interval of length $\ell=2\lambda r/\sqrt n$ starting at $\alpha$ contains the $M=\lfloor\ell\rfloor$ integers
  $\lceil\alpha\rceil,\dots,\lceil\alpha\rceil+M-1$. Since the cube lies in $\lambda\bar B(x_0,r)$, this gives
  $b+Q_M\subset\Lambda_\lambda(W)$.
- For $\lambda\ge\sqrt n/r$: $M\ge\ell-1\ge\lambda r/\sqrt n$, so $CM\ge3\lambda D\ge2\lambda D+1$. Here $\lambda D\ge\sqrt nD/r\ge1$ holds
  automatically.
- $C=3D\sqrt n/r\ge3$. Then (b) and (F1) give $L_\lambda(W)\ge c(C)\ln^nM\ge2^{-n}c(C)\ln^n\lambda$ once $M\ge N_0(C)$ and $\lambda\ge n/r^2$.

*(a)⇒(b).*
- For $N\ge4$ and $p\in(N/2,N]$: $Q_p\subset Q_N$; $CN\le2Cp$; and $\ln N\le2\ln p$ because $N\le N^2/4<p^2$.
- Choosing $p_i>p_{i-1}$ needs $N_0>2p_{i-1}$. This is implicit in the text and harmless.
- (i) $k/p_i\in[0,1)^n$ iff $k\in Q_{p_i}$.
- (ii) If $k/p_i=k'/p_j$ with $j\neq i$, then $p_jk=p_ik'$, so $p_j$ divides every coordinate of $k'$. This contradicts $k'\notin p_j\mathbb Z^n$.
  For $j=i$ we simply get $k=k'$.
- Hence $\Lambda_{p_i}(W)=Q_{p_i}\cup(R_i\setminus p_i\mathbb Z^n)=R_i\setminus E_i$, with $|E_i|\le(2\lfloor C'\rfloor+1)^n$.
- The triangle inequality costs at most 1 per removed point.
- $\bar B((\frac12,\dots,\frac12),\frac13)\subset[0,1)^n\subset W\subset[-C',C']^n$, and $Z$ is countable, so $W$ is Borel with
  $|W\triangle[0,1)^n|=0$.
- The prime/coprimality step is genuinely needed and correctly used. With the non-coprime pair $N=4,6$ the identity fails (§3).

Remarks (1)–(3) are correct. Remark (1) is a heuristic about methods and is phrased as such.

### 2.2 Corollary 1.1 — VALID

- $R'=R\times\{0,\dots,N-1\}$ satisfies $Q^{(n)}_N\subset R'\subset[-CN,CN]^n$ (using $C\ge1$), and $F_{R'}=F_R\otimes D$.
- So $\|R'\|=\|R\|\,\|Q_N\|_{\mathbb Z}\le\eta\ln^{n-1}N\,(1+\ln N)\le2\eta\ln^nN$ for $N\ge3$.
- Hence a failure of (Q$^*_{n-1}$) for $C$ is a failure of (Q$^*_n$) for the same $C$. Combined with Theorem 1 in dimensions $n$ and $n-1$, this
  gives (C)$_n\Rightarrow$(C)$_{n-1}$.

### 2.3 Lemma 2 — VALID

- $[\Gamma^*:\mathbb Z^n]=[\mathbb Z^n:\Gamma]=q$, and the characters of $\mathbb Z^n/\Gamma$ are $k\mapsto e(k\cdot\theta)$ for $\theta\in\Gamma^*/\mathbb Z^n$.
- Orthogonality then gives the stated formula for $1_{a+\Gamma}$. The triangle inequality and translation invariance give the inequality.
- For the identity: $F_{A\cap(a+q\mathbb Z^n)}(x)=e(a\cdot x)F_B(qx)$, and $x\mapsto qx$ is a surjective endomorphism of $\mathbb T^n$, hence
  preserves Haar measure.
- Random tests and the identity are in §3. On the ledger wording see L1.

### 2.4 Proposition 3 and Corollary 3.1 — VALID

*Base case $n=1$.* An interval of length $2\rho\ge2$ contains $\ge\lfloor2\rho\rfloor\ge\rho$ integers. (F3) then gives
$\ge C_0\ln(1+\rho)$, hence $\phi_1(r)\ge C_0\ln r$ for $r\ge1=b_1$.

*Induction step, construction.*
- $w$ with $w_1<u_-+\frac12$ exists by definition of the infimum. $D'=x_{0,1}-w_1\ge\rho-\frac12\ge\rho/2$, since $x_{0,1}-\rho\ge u_-$.
- For $0\le s\le D'$ the points $(1-\tau)w+\tau z$, with $\tau=s/D'$, $z\in\bar B(x_0,\rho)$ and $z_1=x_{0,1}$, form an $(n-1)$-ball of radius
  $\rho s/D'$ in the section. It lies in $K$ by convexity.
- Fibres vanish for $m<m_0=\lceil u_-\rceil$. For $m=m_0+i$: $s=m-w_1\in(i-\frac12,i+1)$, so $s\ge i/2$ for $i\ge1$, and $s<i+1\le D'$
  for $i\le D'-1$.
- The section is bounded and convex in $\mathbb R^{n-1}$, so $\phi_{n-1}$ applies.

*Thresholds.* With $\rho\ge b_n=64b_{n-1}$ and $D'\ge\rho/2\ge32$:
- $i_0=\lceil2b_{n-1}D'/\rho\rceil\le D'/32+1$, and $i_0\ge1$.
- $I=\lfloor D'\rfloor-1\ge D'-2\ge D'/2$ (needs $D'\ge4$).
- $I\ge i_0+1$ (needs $D'\ge32/7$).
- $1\le\rho i_0/(2D'b_{n-1})\le1+1/b_{n-1}\le2$.
- $\rho I/(2D'b_{n-1})\ge\rho/(4b_{n-1})=16\rho/b_n\ge16$.

*Final inequality.*
- $\ln^nx-\ln^n2\ge\frac12\ln^nx$ for $x\ge16$, because $(4\ln2)^n\ge2\ln^n2$.
- $\frac{C_0a_{n-1}}{6n}=\frac{C_0^n}{6^{n-1}n!}=a_n$.
- The induction hypothesis is applied only to radii $\rho i/(2D')\ge b_{n-1}$, i.e. $i\ge i_0$.

All constants are correct.

*Corollary 3.1.* $\lambda W+b$ is convex and contains a ball of radius $\lambda r\ge b_n$. The sharpness remark follows from (F5).

### 2.5 Theorem 4 — VALID WITH FIXES (F1, F2)

*Fibres and ranks.*
- (F2), with $U$ having first row $\pi$, maps the lines $\pi\cdot k=m$ to the columns $\{m\}\times\mathbb Z$. The lattice points on each line
  form a single coset of $\mathbb Z u$, $|u|=|\pi|$, so a fibre's norm equals the 1D norm of its parameter set.
- $\mu=\lambda u_-+\pi\cdot b$. Fibres vanish for $m<m_0=\lceil\mu\rceil$, so the fibre at $m_0+i$ has rank $\le i+1$ among the nonempty
  fibres. Empty intermediate fibres only lower ranks.

*Depth and fibre size.*
- The depth is $s=(m-\mu)/\lambda\in[i/\lambda,(i+1)/\lambda)$. For $1\le i$ and $i+1\le s_0\lambda$ we have $0<s\le s_0$.
- So (H) gives a segment of length $\ge\lambda\kappa s^\gamma\ge\kappa\lambda^{1-\gamma}i^\gamma$ in $\lambda W+b$, on the line
  $\pi\cdot k=m$ (indeed $\pi\cdot(\lambda x'+b)=\lambda(u_-+s)+\pi\cdot b=m$).
- $y_i=(i/i_*)^\gamma$ with $i_*=(|\pi|/\kappa)^{1/\gamma}\lambda^{1-1/\gamma}\ge1$, because $|\pi|\ge1\ge\kappa$ and $\lambda\ge1$.

*Summation.*
- $i_1=\lceil i_*\rceil\le2i_*$.
- (F6) with $g(t)=\gamma\ln(t/i_*)$, which is nonnegative and nondecreasing on $[i_1,\infty)$, gives
  $\ge\frac{\gamma}{6}[\ln^2(I/i_*)-\ln^2(i_1/i_*)]\ge\frac\gamma6[\ln^2(I/i_*)-\ln^22]$.
- $I/i_*\ge(s_0\lambda/2)/i_*=(\lambda\kappa s_0^\gamma/(2^\gamma|\pi|))^{1/\gamma}$.
- The final step $\frac{\gamma}{6}(\frac{\ln^2\lambda}{4\gamma^2}-\ln^22)\ge\frac{\ln^2\lambda}{48\gamma}$ holds iff $\ln^2\lambda\ge8\gamma^2\ln^22$.

The constant $C_0^2/(48\gamma)$ is correct, and uniformity in $b$ holds. "$W$ need not contain a ball" is correct: only the sections near one
extreme are used. Fixes: F1 (explicit $\lambda_0$, which also closes "for $\lambda$ large") and F2 (open segments).

### 2.6 Corollary 4.1 — (a) VALID; (b), (c), (d) VALID WITH FIXES

*(a)*
- $d=\pi\cdot x_0-u_-\ge r|\pi|$, and $\pi\cdot w\in[u_-,u_-+s/2)$, so $u_-+s-\pi\cdot w\in(s/2,s]$ and $\pi\cdot x_0-\pi\cdot w\in(d-s/2,d]$.
- Hence $\tau\in[s/(2d),\,4s/(3d)]\subset[0,1]$, using $s\le d/2$.
- The point $(1-\tau)w+\tau z$ has $\pi$-coordinate $u_-+s$.
- Star-shapedness with respect to every $z\in\sigma$ puts the whole segment, of length $2r\tau\ge rs/d$, in $W$.
- Constants: $\gamma=1$, $\kappa=\min(1,r/d)$, $s_0=\min(1,d/2)$. Correct for every primitive $\pi$.

*(b) Cone geometry.*
- $\pi\cdot(v+t\omega)\ge u_-$ gives $\pi\cdot\omega\ge0$ for all $\angle(\omega,\nu)<\theta/2$. Hence $\angle(\hat\pi,\nu)\le\frac\pi2-\frac\theta2$.
  So $\angle(\omega,\nu)<\theta/4$ implies $\angle(\omega,\hat\pi)<\frac\pi2-\frac\theta4$, i.e. $\pi\cdot\omega>|\pi|\sin(\theta/4)$.
- Then $t=s/(\pi\cdot\omega)<h$ for $s<h|\pi|\sin(\theta/4)$, and $t\ge s/|\pi|$.
- Third side of a triangle: $c^2=(a-b)^2+2ab(1-\cos\varphi)\ge4\rho^2\sin^2(\varphi/2)$. With $\varphi=\theta/2$ this gives length
  $\ge(2s/|\pi|)\sin(\theta/4)$. Correct.
- $\Omega\subset W\subset\bar\Omega$ gives $\inf_W\pi\cdot x=\min_{\bar\Omega}\pi\cdot x$, and sections of $W$ contain those of $\Omega$.
- Fixes F2 (the segment is open) and F3 (constants; the vertex-at-$v$ cone).

*(c)*
- At a minimising vertex or side, a polygon equal to the closure of its interior is locally a finite union of closed sectors of positive
  angle, or contains a rectangle. Every direction in them has $\pi\cdot\omega\ge0$.
- An open circular sub-cone inside one sector gives (H) as in (b). If a sector edge lies on $\{\pi\cdot x=u_-\}$, the sections are even of
  length $\gtrsim1$.
- Fix F4 (wording only).

*(d)* By definition. Fix F5.

The claim in Comments (i)–(iii) is accurate. On (ii): (c) re-proves the known polygon bound; NP's statement is already for real $\lambda$.

### 2.7 Theorem 4′ — VALID

- $U\bar B(x_1,r_1)\supset\bar B(Ux_1,r_1/\|U^{-1}\|)$.
- Apply the proof of Proposition 3 to $K=\lambda UW_-+Ub$, with $u_-(K)=\lambda u_-+\pi\cdot b$. Then
  $D'=x_{0,1}-w_1\le\lambda(\pi\cdot x_1-u_-)<\lambda s_0$.
- So every fibre used, $m\le m_0+D'-1<u_-(K)+D'\le x_{0,1}$, lies in the slab where $U\Lambda$ and $K$ have the same fibres.
- Fibres with $m<m_0$ are empty because $W\subset\{\pi\cdot x\ge u_-\}$, so the ranks are as in Proposition 3.
- Hence $L\ge a_n\ln^n(\lambda r_1/(\|U^{-1}\|b_n))\ge\frac{a_n}2\ln^n\lambda$ for large $\lambda$. So $c=a_n/2$ depends only on $n$.
- The convexity of $W_-$ is genuinely used for $n\ge3$: the $(n-1)$-dimensional fibres must be convex for $\phi_{n-1}$ to apply. A non-convex
  fibre would need (C) in dimension $n-1$. For $n=2$ it can be dropped, by Theorem 4.

### 2.8 Theorem 5 — VALID WITH FIXES (F6)

- $V=\mathrm{span}_{\mathbb R}(S-k_0)$ is spanned by integer vectors and lies in $H-k_0$, so $\dim V\le n-1$.
- $V^\perp$ is a nonzero rational subspace, so it contains a primitive $\pi_H\in\mathbb Z^n$, and $S\subset\{\pi_H\cdot k=m_H\}$. This also
  works for hyperplanes with irrational normal: then $S$ lies in a lower-dimensional rational affine subspace, contained in some rational
  hyperplane.
- $\pi_H$ primitive implies $\pi_H\not\equiv0\pmod q$. So the residues lie in the affine hyperplane $\{\bar\pi_H\cdot x=\bar m_H\}$ of
  $\mathbb F_q^n$, which has $q^{n-1}$ points.
- Union bound: at most $pq^{n-1}<q^n$ residues are covered, so some class $a+q\mathbb Z^n$ avoids every hyperplane. On it,
  $\Lambda_N(W)$ and $\Lambda_N(W_0)$ agree.
- Lemma 2, its identity, and the hypothesis at $t=N/q$, $b=-a/q$ give $L_N(W)\ge\Phi(N/q)$.
- Exhaustive residue tests are in §3.

### 2.9 Corollary 5.1 — VALID

*(i)*
- Bertrand with $m=p_N+1$ gives a prime $q\in(p_N+1,2p_N+2]$, $q>p_N$, and $N/q\ge N/(2p_N+2)$.
- $\Phi(t)=a_n\ln^n(rt/b_n)$ is valid for $rt\ge b_n$ and all translates (Corollary 3.1). For large $N$ we have $2p_N+2\le4N^{1-\varepsilon}$,
  so $\ln(rN/((2p_N+2)b_n))\ge\varepsilon\ln N-\ln(4b_n/r)\ge2^{-1/n}\varepsilon\ln N$. This gives the stated $\frac{a_n\varepsilon^n}2\ln^nN$.

*(ii)* Theorem 4 at $\lambda=N/q\ge N^\varepsilon/4\to\infty$, uniform in $b$, gives the stated bound with factor $(1-o(1))$.

*Examples.*
- Finitely many lines: $p_N$ is bounded.
- Lines $x_2=1/j$: lattice points of $N\cdot\{x_2=1/j\}$ need $j\mid N$, so $p_N\le d(N)=N^{o(1)}$.
- A convex body together with finitely many hyperplanes: correct.
- "Protrusions may have norm $\sim N^{1/2}$" is a remark. It is attainable at least along a subsequence of $N$ by a Theorem 1-type construction
  on a line. It is not used.

### 2.10 §7 — VALID WITH FIXES (F7, wording); heuristics correctly labelled

*Shape of $W_O$.*
- $0<g(s)<s$ on $(0,1]$: on $[1/(j+1),1/j]$, $g\le e^{-j}<1/(j+1)\le s$.
- So $|x-\frac12|+|y-\frac12|\le\frac32-s+g(s)<\frac32$ on the cusps.
- The near-maximisers of $\pi\cdot x$ are near tips, and sections at depth $s$ have length $O(g(Cs))=o(s^\gamma)$. So (H) fails in every
  direction.

*The heuristic count.*
- The first nonempty column is at depth $\approx N/L$.
- The norm at rank $j$ is $L-L/(1+jL/N)$.
- The fibre sum is $\asymp\sum_j\frac{L^2/N}{1+jL/N}\asymp L\ln L$.
- It is internally consistent and labelled "[not proved]".

*Other points.*
- "Cut cusps" remark: covering the cut tips by horizontal lines takes $\asymp\delta N$ lines. Plausible and labelled heuristic.
- ML is equivalent to (Q$^*_2$) (F7(iii)).
- The weighted-rank inequality is labelled "[not checked]". Spot tests (one large coefficient; $u_j=j$; $u_j=1/j$) do not refute it.

### 2.11 §8 — VALID as numerics

Independent recomputation (§3) reproduces:
- the Example O column;
- the closed-square column;
- the grid check for $\|Q_N\|$ (the stated values are within $0.4\%$ of the true $\|D_N\|_1^2$, inside the stated $1.3\%$);
- the "strict local minimum under single flips" claim for $N=8$ ($h=0.5,1$) and $N=12$ ($h=0.5$).

The stated ratios are also correct: $L_N(W_O)/\ln^2N\in[0.953,1.112]$ and $H_{e_1}(W_O)/\ln N\in[2.155,2.268]$. The annealing runs were
not re-run. They are evidence only, as the text says.

## 3. Numerical sanity checks (`code_audit/audit_checks.py`)

```
thm1: identity Lambda_p(W) = R_p minus E_p verified exactly in 40 random trials (n=2, C'=2); max |E_p| = 19 <= 25
thm1: with non-coprime N1=4, N2=6 (R2 containing (9,3)) Lambda_4(W) picks up [(6, 2)] from the N2-layer (6/4 = 9/6: coprimality is genuinely used)
lemma2: max over 60 random (A, Gamma, coset) of ||A cap (a+Gamma)|| - ||A|| = -7.42e-01 (must be <= ~0)
lemma2: coset/rescaling identity on a 500x500 grid (gcd(3,500)=1, so x -> 3x permutes the grid): 2.3672127574 vs 2.3672127574
thm5: 300 random trials (n in {2,3}, q prime, p = q-1 rational hyperplanes through lattice points): free residue class missing in 0 trials (must be 0)
f6: min over grid of sum/((1/3) integral) = 1.4427 (must be >= 1)
qn: N=8: ||D_N||_1 = 1.832384, ||Q_N|| = ||D_N||_1^2 = 3.3576      (constructor: 3.347)
qn: N=16: ||D_N||_1 = 2.113166, ||Q_N|| = 4.4655                   (constructor: 4.450)
qn: N=32: ||D_N||_1 = 2.394053, ||Q_N|| = 5.7315                   (constructor: 5.709)
qn: N=64: ||D_N||_1 = 2.674966, ||Q_N|| = 7.1554                   (constructor: 7.126)
qn: closed squares [0,N]^2: N=16: 4.5699, N=32: 5.7914, N=64: 7.1891 (table: 4.57, 5.79, 7.19)
exO: N=16: L_N(W_O) = 8.553 (grid 8x: 8.553)    (table: 8.55)
exO: N=32: L_N(W_O) = 12.157 (grid 8x: 12.158)  (table: 12.16)
exO: N=64: L_N(W_O) = 16.487 (grid 8x: 16.487)  (table: 16.49)
flips: N=8, h=0.5: ||Q_N|| = 3.3565; min increment over single added points = 0.2463 at (0, 8)
flips: N=8, h=1.0: ||Q_N|| = 3.3565; min increment over single added points = 0.2463 at (0, 8)
flips: N=12, h=0.5: ||Q_N|| = 3.9831; min increment over single added points = 0.2514 at (0, -1)
```

The Example O lattice sets were rebuilt from scratch: a pointwise membership test for $k/N\in W_O$, not the constructor's array code.

## 4. Literature check

### 4.1 Sources read (downloaded to `/tmp/ll_host/`, or page text fetched)

- Hanson, arXiv:2003.01561, Thms 1.1–1.3 and Lemma 3.4.
- Liflyand, Online J. Anal. Comb. 1 (2006) #5, full text: §§1, 4.2, 6.1–6.3, Thms 1.3, 1.4, 6.1, 6.4.
- Jaming–Saba, arXiv:2311.17714 (Theorem B).
- Dencker–Erb–Kolomoitsev–Lomako (DEKL), "Lebesgue constants for polyhedral sets and polynomial interpolation on Lissajous–Chebyshev nodes"
  (2017): (1.9), (1.10), (2.62)–(2.67).
- Burgin–Mao, arXiv:2609.26619 (2026).
- Travaglini, Colloq. Math. 65 (1993), Theorem 1 and its proof.
- Ash–De Carli, Trans. AMS 361 (2009) §1.3.
- Kolomoitsev–Lomako, arXiv:1801.00608 (2018), Thm 4.2.
- Konyagin, Sb. Math. 216:3 (2025), Lemmas 1–12.
- Liflyand–Podkorytov, "Hyperbolic Lebesgue constants", Israel J. Math. (2026), introduction.
- Liflyand, "Matrix summation of Fourier series", J. Math. Sci. (2026).
- Nursultanov–Tikhonov–Weisz, "Pitt's inequalities and bounds for Dirichlet kernels", JFAA 32 (2026).
- Ganzburg–Liflyand (2019) book chapter: abstract and reference list only.
- Nazarov–Podkorytov, Algebra i Analiz 7 (1995), §0 (draft text in `/tmp`).

### 4.2 Queries and results (2026-12-07)

*OpenAlex `cites:` lists, all titles scanned:*
- Liflyand 2006 (W2184247572): 45 citers. Relevant ones: Liflyand–Podkorytov 2026 (hyperbolic, Israel J. Math.); Liflyand 2022 and 2026
  (hyperbolic, dimensions two and three); Liflyand 2026 (matrix summation); Nursultanov–Tikhonov–Weisz 2026; Kolomoitsev–Liflyand 2020
  (simplex); Kolomoitsev–Lomako 2018; DEKL 2017; Ganzburg–Liflyand 2019. None proves a lower bound for non-convex sets beyond polyhedral or
  curved cases, and none mentions progress on Nazarov's conjecture.
- Hanson 2020 (W3009505803): 6 citers. Burgin–Mao 2026; Bloom–Green 2026 (Q. J. Math., inverse Littlewood); Bazin–Klurman 2026
  (multiplicative functions); Jaming–Kellay–Saba 2023 (arXiv:2303.10919) and Saba's 2024 thesis (Littlewood problem for non-harmonic
  series); a survey of Ingham-to-Nazarov inequalities (2024). None concerns sets containing a cube or ball.
- Travaglini 1993 (W976026844): 15 citers. Only DEKL 2017 is relevant.
- DEKL 2017 (W2509881232): 11 citers. None relevant.
- Ash–De Carli 2009 (W1963851499): 8 citers (Ash's concentration papers, Kolomoitsev–Lomako, Kolomoitsev–Liflyand, Ganzburg–Liflyand,
  Nursultanov–Tikhonov–Weisz). None relevant.

*arXiv API:*
- `"Lebesgue constants" AND Nazarov`: 2 hits, both on Leja points.
- `"Lebesgue constants" AND "star-shaped"`: 0 hits.
- `"Lebesgue constants" AND "non-convex"`: 1 hit, irrelevant.
- `"Lebesgue constant" AND "lattice points" AND "lower bound"`: 0 hits.
- `"Fourier L1 norm" AND "lattice points"`: 0 hits.
- `Littlewood AND "lattice points" AND convex`: 2 hits, irrelevant.
- `au:Liflyand AND Lebesgue`: 4 hits (simplex 2020; many dimensions 1995; two unrelated).
- `ti:"Pitt" AND ti:"Dirichlet kernels"`: 0 hits; the paper is not on arXiv.

*Web searches:*
- "Lebesgue constants multiple Fourier series lower estimate non-convex set containing ball open problem Nazarov conjecture": found
  Liflyand 2006, Liflyand 2026, Konyagin 2025, Liflyand–Podkorytov 2026, Kolomoitsev–Liflyand 2020. None settles (C).
- Russian-language search for Yudin's 1979 note ("Нижняя оценка для констант Лебега"): Math-Net.Ru copy not found. Its content is taken
  from DEKL 2017, Konyagin 2025, Liflyand 2006 and Travaglini 1993, which all describe it.
- "Gutierrez Gonzales lower bound two-dimensional Lebesgue constants" (Zbl 0831.42004): per Liflyand Thm 1.4, this is a power lower bound
  $N^{1/2}\int\sqrt{\rho(\varphi)}$ for convex planar sets. Not relevant to the logarithmic claims.
- Nursultanov–Tikhonov–Weisz (open-access copy read): only $L^p$ with $p>1$. Not relevant to (C).

*Inherited from the openness block in `catalog/openness/ATT_attributed.md` (2026-12-06):* OpenAlex, zbMATH, arXiv and web searches,
with nothing on the conjecture.

### 4.3 Per-claim conclusions

| claim | conclusion | evidence |
|---|---|---|
| Thm 1 (C ⟺ Q$^*_n$, counterexample $W=[0,1)^n\cup Z$) | new as far as we can tell (elementary) | no lattice reformulation of Nazarov's conjecture found in Liflyand 2006, its 45 citers, or Hanson's citers |
| Cor 1.1 (dimension descent) | new as far as we can tell (elementary) | same |
| Lemma 2 | standard | 1D case is Hanson Lemma 3.4 (period-$R$ multipliers); coset indicators are Fourier–Stieltjes transforms of twisted Haar measures |
| Prop 3 / Cor 3.1 | **KNOWN** | Yudin 1979 (Mat. Zametki 25, 119–122). DEKL 2017 (1.10) states it for every convex set containing a ball of radius $r\ge1$, constant depending on $d$ only. DEKL (2.62)–(2.67) "adapt the decomposition approach from [Yudin 1979]": fibres in one coordinate from an extreme, with Hardy–Littlewood weights $1/(\gamma+1)$. That is Proposition 3's proof with Hardy–Littlewood instead of MPS. Konyagin 2025 Lemma 7 uses the same scheme in the plane ("ideas due to Yudin") |
| Thm 4, Cor 4.1(a), (b), (d) | new as far as we can tell | Yudin's method needs interval fibres (convexity). Replacing Hardy–Littlewood plus the interval bound by MPS for arbitrary fibres, plus condition (H), is not in the sources found. Known lower bounds for non-convex planar sets are polygons (NP 1995 item 1), Travaglini 1993), curved boundary pieces (Liflyand Thm 1.3, power growth) and localisation at polyhedral vertices (Travaglini). None covers star-shaped sets, Lipschitz domains without a corner or curvature, or polynomial cusps |
| Cor 4.1(c) | **KNOWN** | NP 1995 §0 item 1): "for every polygon $W$, $c(W)\log^2\lambda\le L_\lambda\le C(W)\log^2\lambda$", recalled as already known for closed bounded polygons "neither convex, nor connected". Travaglini 1993 Thm 1: $c_1\log^nN\le\|D_N\|_1$ for finite unions of non-overlapping convex polyhedra with integer vertices. Correctly flagged in Comment (ii) |
| Thm 4′ | partly known | The method is Yudin 1979 applied in a slab. Localisation at a vertex, for integer polyhedral sets, is Travaglini 1993. The statement for arbitrary bounded $W$ with a convex slab at a lattice-direction extreme was not found. We regard it as a routine extension |
| Thm 5 / Cor 5.1 | new as far as we can tell | coset restriction (standard) plus covering $\mathbb F_q^n$ by $<q$ affine hyperplanes (elementary); no use in Lebesgue-constant problems found |
| §7 Example O, ML | open | Nothing found. The one-sided case ($R\subset[0,CN]^n$, any $R\supset Q_N$) is immediate from the polydisc Hardy inequality $\sum_{k\in\mathbb Z^d_+}|a_k|/\prod(k_j+1)\lesssim\|\sum a_ke(k\cdot x)\|_1$, the tool of Kolomoitsev–Lomako 2018 Thm 4.2. This agrees with §7's diagnosis that the loss comes from columns on *both* sides |

**Does anything settle (C)?** No.
- Liflyand 2006 §4.2 states the problem as open.
- Konyagin 2025 treats only convex sets.
- Liflyand–Podkorytov 2026 recall only that the constants "tend to infinity" for bounded sets with nonempty interior (cf. L3).
- Liflyand 2026 notes that even for the ball under anisotropic dilations a sharp lower bound is open.
- Ash–De Carli 2009 §1.3 contains the sentence "When $p=1$, the expected lower bound estimate of $\gamma\log^m(1+N)$ is valid" for sets
  "bounded and [with] non-empty interior". No proof or reference is given for it, and the paper's own follow-up reads "In the $L^1$ case,
  results for all convex sets in all dimensions are already known. See chapter 6 of [L]". We read it as a loose remark about the expected
  bound, not a result.

One tension in the literature does not affect any verdict. Liflyand 2006 §6.1 says that for general polyhedra only
$C_1\ln N\le L_N$ (Belinsky) is known, with "nothing new" in [P3, Bb1]. Travaglini 1993 claims $\log^n$ for finite unions of integer
polyhedra by localisation, and NP 1995 recalls $\log^2$ for all planar polygons.
