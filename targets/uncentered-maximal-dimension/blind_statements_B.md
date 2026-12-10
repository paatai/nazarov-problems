# Blind statements B — uncentered-maximal-dimension (N029), second pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_B.md`, the scripts in `code_B/`
or any audit of them. You MAY read the certificate DATA files `code_B/cert_inside_L128_g16_h1.txt` and `code_B/cert_cross_L128_g16_h1.txt`
(cell values w as integers / 2^20; inspect their format), `NOTE.md`, `AUDIT.md`, the final paper `paper/uncentered-maximal-dimension/main.tex`,
and published literature (Trotter 1985; Bennett–Sharpley 1979; Lerner 2010, 2026; Calderón–Zygmund decomposition).

**Setting.** Cubes are closed and axis-parallel; $M$ is the uncentered cube (in $\mathbb R^2$: square) maximal function. A voxel set is a finite union
of closed unit lattice cells. $V$ is *$C$-coverable* if for every $\eta>0$ there are closed cubes $Q_i\not\subset\operatorname{int}V$ and $\lambda_i>0$ with $\sum_i\lambda_i1_{Q_i}\ge1$ a.e. on $V$
and $\sum_i\lambda_i|Q_i|\le(C+\eta)|V|$. (FPL$_{n,C}$): every voxel set in $\mathbb R^n$ is $C$-coverable. (LSA$_C$): $\int_{\{Mf>t\}}f\le C\,t\,|\{Mf>t\}|$ for all $f\ge0$, $t>0$.
$V_*=[0,128]^2$ minus the two open unit squares $(55,56)\times(63,64)$ and $(72,73)\times(63,64)$.

**R1 (duality and a finite check).** (a) If $w\ge0$ on $V$ satisfies $\int_Qw\le|Q|$ for every closed square $Q\subset\overline V$ meeting $\partial V$ (an "inside
certificate") and $\int w>|V|$, then $V$ is not $1$-coverable (note that covering cubes may also cross $\partial V$; justify why this does not help, e.g. by a
limiting argument as $\eta\to0$). (b) For $V$ a union of unit cells and $w$ constant on cells, the supremum of $\int_Qw-|Q|$ over admissible squares is attained
at squares with a lattice corner, and for side $s=m+\theta$ ($\theta\in[0,1]$) it is an explicit quadratic in $\theta$; hence the certificate condition is a finite
check. Prove (b) or give the correct finite reduction.

**R2 (FPL$_{2,1}$ is false).** The stored inside certificate for $V_*$ satisfies the condition of R1 and has $\int w=|V_*|+2.8785\ldots$; hence $V_*$ is not
$1$-coverable. Verify by writing your own exact-arithmetic checker (integers / rationals only) of your finite reduction against the stored file.

**R3 (higher dimensions).** (FPL$_{n,1}$) fails for every $n\ge2$ (e.g. via products $V_*\times[0,R]^{n-2}$ with $R$ large, or tall prisms). State and prove the
transfer lemma you use.

**R4 (LSA$_1$ fails).** If $f\ge0$ vanishes off $V$, $\int_Qf\le|Q|$ for every closed square $Q\not\subset\operatorname{int}V$ (a "crossing certificate"), and $\int f>|V|$, then
$\int_{\{Mf>1\}}f>|\{Mf>1\}|$. The stored crossing certificate (`cert_cross_L128_g16_h1.txt`) satisfies this with $\int f=|V_*|+0.2382\ldots$. Verify it exactly,
including squares crossing the holes and the outer boundary. Conclude that LSA$_1$ fails in every $n\ge2$.

**R5 (restricted inequality).** For every $n\ge2$ and some (all?) $t\in(0,\frac34]$ there is a bounded $E$ with $|\{M1_E>t\}|<|E|/t$.

**R6 (positive result).** Every open $U\subset\mathbb R^n$ with $0<|U|<\infty$ has a cover by closed cubes $Q_j\not\subset U$ with $\sum_j1_{Q_j}\ge1$ on $U$ and $\sum_j|Q_j|\le2^{n/2}|U|$.
Hence LSA$_{2^{n/2}}$ holds and $\|M_{\rm cube}f\|_p^p\ge\frac p{(p-1)2^{n/2}}\|f\|_p^p$; in the plane $\varepsilon^*_{\rm cube}(2,p,1)>0$ for $1<p<2$.

For each Ri report: proved (with your proof / your own checker and its output), false, or not reconstructed; state any extra hypothesis.
Priority: R1, R2, R4, R6, then R3, R5.
