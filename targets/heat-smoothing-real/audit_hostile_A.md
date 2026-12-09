# Hostile audit of `constructor_A.md` — target heat-smoothing-real (N213, Mendel–Naor heat smoothing, real case)

Role: hostile auditor (targets/ROLES.md). Audited: `constructor_A.md` (505 lines, 2026-12-09) and `code_A/`.
Not read: `blind_statements_A.md` and any other audit of this target. Sources checked in TeX (kept in /tmp/hsA, not in the repo):
EI = Eskenazis–Ivanisvili arXiv:1902.02406; MN = Mendel–Naor arXiv:1207.4705; IN = Ivanisvili–Nazarov (local TeX
`data/src/P125/Weissler_V2.tex`); Volberg arXiv:2208.00472; DDFKOSW arXiv:2401.07699; IVX arXiv:2410.19949; Zhang arXiv:2205.12833;
HMO arXiv:1406.7855; Clarkson, Trans. AMS 40 (1936) 396–414; Stein, *Topics in Harmonic Analysis* (1970), Ch. III §2 Thm 1.
Scratch: `code_hostile_A/` (`checks_A.py` sections 1–10, `exact_p6_check.py`, outputs `*.out`, `novelty_arxiv_queries.txt`).

## 1. Verdict table

| Item | Verdict | Worst finding |
|---|---|---|
| Thm 0.3 ((W) ⟹ (C2), sectoriality) | VALID WITH FIXES | minor (M1 real→complex transfer; M2 notation) |
| Lemma 3.1 (reflection by $w_{[n]}$) | VALID | — |
| Lemma 3.8 (Clarkson splitting) | VALID | — |
| Thm 3.9 ((W) ⟹ constant-one form, loss $(d/n)^{r-1}$) | VALID | — |
| Cor 3.10 (proportional regime is one problem) | VALID WITH FIXES | minor (M3 false intermediate inequality; M4 "inside juntas") |
| Remark 3.10(5) (uniformly convex $L^p(X)$) | VALID | — |
| Thms 3.2–3.4 (top tails, IN/EI Bernstein) | VALID | — |
| Remark 3.4′ ($L^\infty$ Bernstein constant $\ge n-\frac14-o(1)$) | VALID WITH FIXES | minor (M5 small-$k$ half of "≍", untagged numerical sentence) |
| Thm 3.5 (narrow spectrum, any Banach space) | VALID | — |
| Prop 2.1, Cor 2.2, Prop 2.3 ($\beta_p\le K_p$), §2 barrier | VALID | — |
| Cor 3.6 (juntas), Cor 3.7 (conditional) | VALID | — |
| Numerics §5 (labels, reproducibility) | VALID WITH FIXES | minor (M6 "certified"/leak bound wording); p = 6 bounds now rigorous (§4) |

**No fatal and no serious findings.**

## 2. Findings by severity

### Fatal
None.

### Serious
None.

### Minor (each with an exact fix)

**M1 (Thm 0.3, real vs complex).** The hypothesis (W) is for *real* $f$ ("for all real $f\in\mathcal T_d^n$" is how (W) is defined
for this target), but steps (ii)–(iv) work with complex $z$, the resolvent $(z-\Delta)^{-1}$ and the Neumann series on the
complexification of $V$; step (iii) needs $\|\Delta u\|_p\ge a\|u\|_p$ for *complex* $u\in V_{\mathbb C}$. Not automatic for $p\ne2$.
*Fix (insert before (i)):* "If (W) holds for real $f$, it holds for complex $u=f_1+if_2\in V_{\mathbb C}$ with the same $a$:
for $w\in\mathbb C$, $\int_0^{2\pi}|\mathrm{Re}(e^{-i\varphi}w)|^p\,\frac{d\varphi}{2\pi}=\gamma_p|w|^p$ with
$\gamma_p=\frac{\Gamma(\frac{p+1}2)}{\sqrt\pi\,\Gamma(\frac p2+1)}$, hence
$\|\Delta u\|_p^p=\gamma_p^{-1}\int\|\Delta\,\mathrm{Re}(e^{-i\varphi}u)\|_p^p\frac{d\varphi}{2\pi}\ge a^p\gamma_p^{-1}\int\|\mathrm{Re}(e^{-i\varphi}u)\|_p^p\frac{d\varphi}{2\pi}=a^p\|u\|_p^p$
(using that $\Delta$ is real, $V$ is spanned by real functions, and $e^{-t\Delta}$ restricted to real functions is the real semigroup)."
*Simpler alternative proof (avoids the contour):* by Stein's sector, $\|e^{-z\Delta}\|\le1$ for $|\arg z|\le\theta_p$; Cauchy's formula on
the disc of radius $t\sin\theta_p$ around $t$ gives $\|t\Delta e^{-t\Delta}\|\le1/\sin\theta_p$ (EI use the same device, Lemma
"cauchyformula"); with (W) applied to the *real* function $e^{-t\Delta}f\in V$, $\|e^{-t\Delta}f\|\le\frac1a\|\Delta e^{-t\Delta}f\|\le\frac1{at\sin\theta_p}\|f\|$, so
$\|e^{-t\Delta}|_V\|\le\frac12$ at $t=\frac2{a\sin\theta_p}$ and submultiplicativity (Lemma 0.2) gives (C2) with $C=2$, $c=\frac{\ln2}2\sin\theta_p\cdot c'$
($p=6$: $0.173c'$, better than $0.129c'$). This route uses (W) only for real functions, so M1 does not arise (complex $z$ enter only
through the operator-norm bound of Stein's theorem on complex $L^p$, which restricts to real functions).
*All other steps verified* (by hand and numerically, `checks_A.py` §§4–5): sector $\frac\pi2(1-|1-\frac2p|)=\pi\min\{\frac1p,\frac1{p'}\}$ is
exactly Stein Ch. III §2 Thm 1 (contractivity on the closed sector follows by continuity; the sharp angle
$\frac\pi2-\arctan\frac{|p-2|}{2\sqrt{p-1}}=\frac12\theta_p^{\rm EI}$ is also known and would improve $C_p,\kappa_p$); on the ray $z=re^{i\phi}$,
$\phi=\frac\pi2-\frac\theta2$, rotating to $\arg s=+\theta$ gives $\mathrm{Re}(zs)=|z||s|\cos(\frac\pi2+\frac\theta2)=-|z||s|\sin\frac\theta2$ (correct sign), and
$\mathrm{Re}(e^{i\theta}(m-z))=m\cos\theta+r\sin\frac\theta2>0$ since $\theta_p\le\frac\pi2$; Neumann series: $\|(z-\Delta|_V)^{-1}\|\le\frac1a(1-\frac12)^{-1}=\frac2a$
on $|z|\le\frac a2$; $\sigma(\Delta|_V)\subset[a,n]$ because $\Delta|_V$ is diagonalisable with eigenvectors in $V$; arc $\le\frac\phi\pi e^{-x}\le\frac12e^{-x}$;
rays $\frac{E_1(x)}{\pi\sin(\theta/2)}$ with $E_1(x)\le e^{-x}/x\le e^{-x}$ ($x\ge1$); $x<1$: $1<e\cdot e^{-x}$. $C_p$, $\kappa_p$ and "$p=6$: $c=0.129c'$,
$C=e$" are correct ($\sin\frac\pi{12}=0.2588$, $\frac12+\frac1{\pi\cdot0.2588}=1.73<e$). Numerically, $\|(z-\Delta)^{-1}\|$ on the rays is far below
$1/(|z|\sin\frac\theta2)$ (e.g. $p=4$, $r=1$: $1.128$ vs $2.613$) and $e^{-z\Delta}$ has $L^p$ norm $1.00000000$ at $|\arg z|=\theta_p$ (n ≤ 3).
The vector-valued sentence ($K$-convex $X$, Pisier) is fine in substance with the same complexification caveat.

**M2 (notation clash, Thm 0.3 vs §1 item 2 vs Cor 3.10).** $\theta_p$ means $\pi\min\{\frac1p,\frac1{p'}\}$ in Thm 0.3 but
$2\arcsin\frac{2\sqrt{p-1}}p=\pi(2-\alpha_p)$ in §1 item 2 (EI's notation), and $\theta$ is the proportion $d\ge\theta n$ in Cor 3.10.
*Fix:* rename the Stein half-angle in Thm 0.3 to $\omega_p$ ($\omega_p=\pi\min\{\frac1p,\frac1{p'}\}$, $\kappa_p=\frac12\sin\frac{\omega_p}2$, $C_p=\max\{e,\frac12+\frac1{\pi\sin(\omega_p/2)}\}$).

**M3 (Cor 3.10, proof chain).** The displayed chain "$\lambda\ge\frac{(c'\theta n)^r}{rn^{r-1}}\ge\frac{c'^r\theta^{r-1}}rd$" is false in its second step
whenever $d>\theta n$ (it needs $\theta n\ge d$). Counter-instance: $p=1.5$ ($r=3$), $c'=0.5$, $\theta=0.3$, $n=100$, $d=90$: middle term
$0.0333<0.12$ = right term (`checks_A_part2.out` §10). The *stated constant is still correct*. *Fix:* replace by
"$\lambda\ge\frac{a^r}{rn^{r-1}}=\frac{(c'd)^r}{rn^{r-1}}=\frac{c'^r}r\big(\frac dn\big)^{r-1}d\ge\frac{c'^r\theta^{r-1}}r\,d$".

**M4 (Cor 3.10, "inside juntas (all operators used preserve these classes)").** False as stated: $w_{[n]}$ does not preserve
$J$-juntas for $J\ne[n]$ ($w_{[n]}f$ depends on all coordinates), and $\mathcal P^n_k$ is not mapped into $J$-juntas. Symmetric functions
are fine ($w_{[n]}$, $\Delta$, $A$, $e^{t\Delta}$, $\sum_iE_i$ all commute with coordinate permutations). *Fix:* "The same holds inside the
symmetric functions (all operators used commute with permutations of coordinates). For juntas on $J$, $|J|=m$, identify them with
functions on $\{-1,1\}^J$ (Cor 3.6) and apply the statement with $n$ replaced by $m$ and $w_{[n]}$ by $w_J$; the Bernstein condition then
reads $\|\Delta g\|_p\le(1-c)m\|g\|_p$ on $\mathcal P^m_k$, $k\le(1-\theta)m$ (note $d\ge\theta n\ge\theta m$)."

**M5 (Remark 3.4′).** (a) "the Bernstein constant in $L^\infty$ is $\asymp\min\{k^2,n\}$": the upper bound ($\le k^2$ by EI, $\le n$ since
$\Delta=\frac n2(I-A)$) and the lower bound $\ge n-\frac14-o(1)$ for $k\ge\frac\pi2\sqrt n(1+o(1))$ are proved, but the lower bound $\gtrsim k^2$ for
$k\ll\sqrt n$ is not written. *Fix (one line):* the same $g$ with any $k$ gives $\Delta g(\mathbf 1)=\frac n2(1-T_k(1-\frac2n))\ge\frac n2\big(\frac{2k^2}n-\frac{2k^4}{3n^2}\big)\ge\frac{2}{3}k^2$ for $k\le\sqrt n$
(Taylor: $T_k''$ is increasing on $[\cos\frac\pi k,1]\supset[1-\frac2n,1]$ — the zeros of $T_k''$, $T_k'''$ lie below the largest zero $\cos\frac\pi k$ of $T_k'$ —
so $T_k''\le T_k''(1)=\frac{k^2(k^2-1)}3$ there). The main computation is correct: with $k$ the
nearest integer to $\pi/\arccos(1-\frac2n)$, $|\delta|\le\frac12\arccos(1-\frac2n)$ and $\Delta g(\mathbf 1)\ge\frac n2(1+\cos\delta)\ge n-\frac n4\delta^2\ge n-\frac14-o(1)$
(checked: $n=100$: $99.898$; $n=10^6$: $999999.958$; full-cube check $n=10$: degree defect $3\cdot10^{-16}$, $\|g\|_\infty=1$, $\|\Delta g\|_\infty=9.986$).
(b) The last sentence ("In $L^p$ ... the symmetric Bernstein constants of §5.4 are $\approx2k\ll n$ at $k=0.32n$") is numerical inside a [proved]
remark and self-contradictory ($2k=0.64n$ is not $\ll n$). *Fix:* "[numerical] ... are $\approx2k\approx0.64n<n$ at $k=0.32n$ (n ≤ 800), so no such
obstruction is visible there." Also tag "any argument valid in every Banach space ... stops at $n-d\asymp\sqrt n$" as [heuristic] (it is a
statement about a proof strategy, correct for Theorem 3.3's mechanism since the rate $n-B_\infty(n-d)$ is $\le\frac14+o(1)$ there).

**M6 (numerics wording, §5 and §7).** (a) §7 calls the symmetric upper bounds "certified" while §5 correctly tags them [numerical,
not interval arithmetic]. (b) The bound "the exact tail function obtained by removing [the moments] differs by $\le10^{-288}\cdot2^{O(n)}\le10^{-40}$
in $L^p$" is unjustified: the moment levels quoted range from $10^{-70}$ (n=100) to $10^{-288}$, and the crude $2^{O(n)}$ factor (Krawtchouk
values up to $\binom nm$, weights $2^{-n}$) is $\gg10^{248}$ at $n=1600$. That factor is real: in my first exact recheck I rounded the $n=400$
optimiser to 40 digits (relative moments $7\cdot10^{-23}$) and the exactly projected function had ratio $0.994d$ instead of $0.398d$
(`exact_p6_check_v1_40digits.out`). With code_A's actual precision the projection is harmless (next section). (c) Table row $n=400$, $d=128$,
$p=6$ prints $0.39773$, rounded *down* from $0.3977320$. *Fix:* replace (a)–(b) by "for $p=6$ the bounds are proved by exact rational
arithmetic (exact projection onto the tail space, exact sixth-power sums; `code_hostile_A/exact_p6_check.py`); for $p=1.25$ they are
[numerical]", print $0.39774$, and keep "certified" only for the $p=6$ cells and the two $P_6$ cells below.

## 3. Item-by-item notes (what was checked)

- **Lemma 3.1.** $w_{[n]}w_S=w_{[n]\setminus S}$ maps $\mathcal T^n_{n-k}$ onto $\mathcal P^n_k$; $\Delta(w_{[n]}g)=w_{[n]}(n-\Delta)g$, $e^{-t\Delta}w_{[n]}=e^{-nt}w_{[n]}e^{t\Delta}$; $|w_{[n]}|=1$ gives
  equality of all $L^p(X)$ norms. Verified to $10^{-13}$ (`checks_A.py` §3). KNOWN (multiplication by the parity character conjugates $\Delta$ to $n-\Delta$).
- **Lemma 3.8.** $D_i=I-E_i$, $\Delta=\sum_iD_i=\frac n2(I-A)$, $n-\Delta=\sum_iE_i=\frac n2(I+A)$, $A=\frac1n\sum\sigma_i$ an average of isometries. The two
  inequalities are exactly Clarkson 1936 Thm 2: the right half of (3) for $p\ge2$ divided by $2^p$, and (4) in the reverse sense for $1<p\le2$
  divided by $2^{p'}$ (giving $(\frac12\|u\|^p+\frac12\|v\|^p)^{p'-1}$). With $\|v\|\le\|u\|$ the right side is $\le\|g\|^r$ in both cases ($p'-1=\frac{p'}p$).
  Random tests: max LHS/RHS $<1$; local maximisation reaches $1.00000000$ (equality at eigenfunctions of $A$) (`checks_A.py` §§1–2).
- **Thm 3.9.** Equivalence via Lemma 3.1 holds for all $p\in[1,\infty]$, any $X$. $\|e^{t\Delta}g\|\le e^{Bt}\|g\|$ on $\mathcal P^n_{n-d}$: $e^{t\Delta}$ preserves the
  finite-dimensional space and $\|\Delta|_{\mathcal P}\|\le B$, so $\|e^{t\Delta}\|\le e^{t\|\Delta\|}$. $(1-x)^{1/r}\le1-\frac xr$ correct. Real-valued restriction is
  harmless (all operators real).
- **Cor 3.10.** Each implication re-derived; (W) ⟹ Bernstein on $\mathcal P^n_k$ for every $k\le(1-\theta)n$ (since $f=w_{[n]}g\in\mathcal T^n_{n-k}$, $n-k\ge\theta n$) with
  constant $n(1-(c'\theta)^r)^{1/r}$; Bernstein ⟹ (C1) at rate $cn\ge cd$. Only M3, M4.
- **Remark 3.10(5).** For $\|g\|=1$: apply uniform convexity to $x=u$, $y=-v$: $\|x-y\|=\frac2n\|(n-\Delta)g\|\ge\frac{2a}n$ ⟹ $\frac1n\|\Delta g\|=\|\frac{x+y}2\|\le1-\delta(\frac{2a}n)$. Correct.
- **Thms 3.2–3.4.** IN Cor. 1.3 (arXiv numbering): $\|\Delta g\|_p\le10k^{\alpha_p}\|g\|_p$ on $\mathcal P_k^n$, all $p>1$ — matches. EI "reverseheatgeneral" /
  "laplaciangeneral": $\|e^{t\Delta}g\|\le T_k(e^t)\|g\|$, $\|\Delta g\|\le k^2\|g\|$, any Banach space, $p\in[1,\infty]$ — matches. Threshold:
  $10(n-d)^{\alpha_p}\le\frac n2\iff n-d\le(n/20)^{1/\alpha_p}$ — correct. The $e^{t\Delta}$ bound uses $\|e^{t\Delta}|_{\mathcal P}\|\le e^{t\|\Delta|_{\mathcal P}\|}$ — correct.
  Numerically: Thm 3.3 at $n=8$, $d=7$: $\min\|\Delta f\|/\|f\|=7.000000$; Thm 3.2's $K_p^{n-d}$ far above the observed $\approx1.09$.
- **Thm 3.5.** Extremal property of $T_m$ outside $[a,1]$ (affine map $[a,1]\to[-1,1]$, $y=a^2$ maps to $\frac{1+a-2a^2}{1-a}=1+2a\le3$); Hahn–Banach on the
  $(m+1)$-dimensional $E\subset C[-1,1]$ and Riesz give $\nu_t$; $T_x$ ($x\in[-1,1]$) are contractions on $L^p(X)$ for every Banach $X$ (for
  $x\in[0,1]$ an average of coordinate-flip isometries; $T_{-x}=T_{-1}T_x$ with $T_{-1}f(y)=f(-y)$); $\int x^{|S|}d\nu_t=e^{-t|S|}$ on the band gives the identity.
  LP duals and exact $L^\infty$ norms always below $T_m(3)e^{-dt/2}$ (e.g. $n=60$, band $[20,23]$, $t=0.05$: $0.725$ vs $60.05$; `checks_A_part2.out` §6).
- **Prop 2.1 / Cor 2.2 / Prop 2.3 / barrier.** Hypercontractive large-time bound and the $L^p\to L^2$ barrier at $t_p$ (tensorised sharpness of
  Bonami–Beckner) — standard; $\beta_p\le K_p$ checked on a fine grid (max of $\beta_p-K_p\le0$, §8).
- **Cor 3.6 / 3.7.** Embedding commutes with $\Delta$; conditional statement correct as tagged.

## 4. Numerics (reruns, labels)

- Reran single-threaded under `nice -n 10`: `test_basis` (`rerun_test_basis.out`), `verify_sym` cells (`rerun_verify_sym.out`, ratios agree with
  `verify_cells.jsonl` to $\sim10^{-8}$), `scan_general.py` $n=3..6$ (`rerun_scan_general_n3_6.*`, same minima). All numerical claims are tagged
  [numerical]; none is presented as proved except the two wording slips in M5(b) and M6(a).
- **Upgrade (new, rigorous):** `exact_p6_check.py` takes the exact binary rationals of code_A's high-precision optimisers, projects exactly onto
  the symmetric tail space (integer Krawtchouk, common denominator), and evaluates the sixth-power sums in exact integers. Results
  (`exact_p6_check.out`): $W_6(n,d)/d\le$ $0.468975$ (100,32), $0.425939$ (200,64), $0.397732$ (400,128), $0.379138$ (800,256),
  $\mathbf{0.367219}$ (1600,512) — all below the claimed bounds. Hence **"for $p=6$ no constant $c'>0.3673$ works in (W)" is a theorem**
  (exact certificate). Likewise (`exact_p6_poincare.out`) $E[(\Delta F)F^5]/(d\,E F^6)=0.373105$ at (400,96) and $0.361404$ at (800,128), both
  $<\frac{10}{26}$: **(C1) with HMO's degree-one rate fails for $p=6$** is a theorem (derivative of $\|e^{-t\Delta}F\|_6^6$ at $t=0$). The $p=1.25$ bounds
  remain [numerical] (non-integer power; interval arithmetic needed).

## 5. Novelty

Searches: the cited sources were read in TeX (EI, MN, IN, Volberg, DDFKOSW, IVX, Zhang, HMO); arXiv API queries
(`code_hostile_A/novelty_arxiv_queries.txt`): "reverse Bernstein" ∧ "Hamming cube" (1 hit: EI); "narrow spectrum" ∧ "heat semigroup" (0);
"tail space" ∧ "Bernstein" (4: Volberg, EI, IVX, DDFKOSW); "heat smoothing" (only EI and Zhang relevant); "Clarkson" ∧ "Boolean cube" (0);
"Clarkson" ∧ "Hamming cube" (0); "Mendel" ∧ "Naor" ∧ "heat" (EI, Zhang).

| Item | Verdict |
|---|---|
| Thm 0.3 | **KNOWN IN SUBSTANCE.** A sectorial operator with a bounded inverse on an invariant subspace generates an exponentially stable analytic semigroup there, with constants depending only on the sector, the resolvent bound and $\|A^{-1}\|$ (Pazy, *Semigroups of Linear Operators*, Thm 2.5.2 and Thm 2.6.13: $\|A^\alpha T(t)\|\le M_\alpha t^{-\alpha}e^{-\delta t}$ when $0\in\rho(A)$; Engel–Nagel, Thm II.4.6 and Ch. IV.3 (spectral bound = growth bound for analytic semigroups); Haase, *Functional Calculus of Sectorial Operators*, Ch. 2–3). The low-degree analogue is DDFKOSW Remark "Con21" (arXiv:2401.07699). Not stated for tail spaces in MN, EI, IN, Volberg, IVX, Zhang (they record only (C2) ⟹ (W)). The explicit constants are new but routine. |
| Lemma 3.1 | KNOWN (standard parity-character duality). |
| Lemma 3.8, Thm 3.9, Cor 3.10, Remark 3.10(5) | NEW AS FAR AS WE CAN TELL (elementary: Clarkson + reflection; no hit for Clarkson/uniform convexity on the cube). |
| Thms 3.2–3.4, Cor 3.6 | NEW AS FAR AS WE CAN TELL as statements; immediate from IN Cor. 1.3 / EI + Lemma 3.1. |
| Remark 3.4′ | NEW AS FAR AS WE CAN TELL (elementary). |
| Thm 3.5 | Statement NEW AS FAR AS WE CAN TELL; technique KNOWN (EI's Chebyshev extremal + Hahn–Banach/Riesz representation of $e^{t\Delta}$ by $T_x$). It removes K-convexity from EI's narrow-spectrum theorem only for $m=O(1)$ (constant $e^{O(m)}$ vs EI's $d/m$), as the remark says. |
| Prop 2.1, Cor 2.2, Prop 2.3, barrier | KNOWN / KNOWN IN SUBSTANCE (hypercontractivity; tensorisation sharpness). |
| §5 symmetric numerics, $p=6$ certificates | NEW AS FAR AS WE CAN TELL (not found in the literature); now rigorous for $p=6$ (§4). |

The constructor's §7 claim "Theorem 0.3 ... NEW AS FAR AS WE CAN TELL, may be known to experts" should read **KNOWN IN SUBSTANCE**
(textbook analytic-semigroup theory; the tail-space instance is a direct application).
