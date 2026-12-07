# Blind reconstruction — Theorem A (HNP Conjecture 34 with (ii′)) — level 2

Reconstructor: blind reconstructor (fresh agent), 2026-12-07, started 00:17 UTC.
Level: **2** (hypotheses + claimed conclusion + statements of key lemmas K1–K4 as given in the task message, no proofs).

Sources read: `targets/ROLES.md`; `targets/bernoulli-factory/NOTE.md` (§§1–3 permitted; the file reader displayed the whole file,
so §§4–6 — a mechanism summary and lemma statements BF3–BF5 with constants, no proofs — were also seen; recorded here for honesty);
`catalog/papers/P047.md`; `problems/N185-*/problem.tex`; HNP arXiv:0808.1936v3 TeX (fetched into /tmp only).
NOT opened: `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, `code_A/`. Scratch code: `/tmp/blindrec/*.py` (not in the repo).

## 0. Verdict

**VALID WITH FIXES.**

- I reconstructed a complete proof of Theorem A independently for all \(r\ge0\) (§§3–4). Every step closes with explicit constants.
  It uses the level-2 ingredients: K1 (proved, constant \(M/r!\)), K2 (proved, constant \(2^{j-1}j!\)), a local quasi-interpolant
  reproducing \(\Pi_{r+1}\) (K3), and HNP's barrier (K4, whose proof I re-checked for every \(\alpha>0\)).
- **Fix needed (D1).** K3's defect statement between *consecutive* degrees, "\(f_{n+1}-E_{n\to n+1}f_n\) is \(O(\Delta_n^\alpha/n)\)", is
  **false** as a coefficientwise statement. Counterexample: \(r=0\), \(f=\tfrac12+c|y-\tfrac12|\) (Lipschitz, hence Zygmund). For odd \(n\)
  the central coefficient is exactly \(-c/(2n)\), while \(\Delta_{n+1}(\tfrac12)/n=1/(2n\sqrt{n+1})\).
  Consequently \(g_n=f_n-DB_n\varphi_n\) is *not* consistent from \(n\) to \(n+1\) for any fixed \(D\) (the \(D\) needed grows like \(\sqrt n\);
  numerics for \(r=0,1\) agree). What is true, and suffices, is the **dyadic** defect bound
  \(|c^{(2n)}_k(f_{2n}-E_{n\to2n}f_n)|\le C M\Delta_{2n}(k/2n)^{r+1}\) (proved in §3.4(c)). It is matched by HNP's dyadic barrier
  inequality and followed by HNP Lemma 9 (fill-in by elevation). If the written proof already checks consistency only between
  dyadic levels, the verdict is plain VALID.
- Literal (ii) fails trivially at \(p=0\) (confirmed, §2), so (ii′) is the right reading. Rounding to (ii′) preserves (i), (iii) and
  (iv) at cost \(\le2^{1-n}\) (proved, §2).
- Numerics (§5) support every proved bound and the counterexample in D1.

## 1. Statement reconstructed

Notation: \(p_{n,k}(x)=\binom nk x^k(1-x)^{n-k}\); \(c^{(n)}_k(q)\) = \(k\)-th degree-\(n\) Bernstein coefficient of \(q\in\Pi_n\);
\(\mathcal B_n^+\), \(\preceq_n\) as in the task; \(E_{n\to m}\) = degree elevation to degree \(m\ge n\);
\(\Delta_n(x)=\max\{\sqrt{x(1-x)/n},1/n\}\), \(\alpha=r+1\); \(B_n g=\sum_k g(k/n)p_{n,k}\).

**Theorem A (as reconstructed).** Let \(r\ge0\), \(\delta\in(0,\frac12)\), \(f\in C^r[0,1]\), \(\delta\le f\le 1-\delta\), and
\(F:=f^{(r)}\) with \(|F(u+t)-2F(u)+F(u-t)|\le Mt\) for \(0\le u-t<u+t\le1\). Then there are \(g_n,h_n\in\Pi_n\) (\(n\ge1\)) with
(i) \(0\le a(n,k)\le b(n,k)\le1\) (degree-\(n\) Bernstein coefficients); (iii) \(g_n\le f\le h_n\);
(iv) \(g_m\preceq_n g_n\) and \(h_n\preceq_n h_m\) for all \(m<n\); and \(h_n-g_n\le C'\Delta_n^{r+1}\) on \([0,1]\).
After rounding, (ii′) holds as well, with gap \(\le C'\Delta_n^{r+1}+2^{1-n}\le C''\Delta_n^{r+1}\). Hence (Nacu–Peres, Result 3, in
HNP's fair-coin setting) there is a factory with \(\mathbb P_p(N>n)\le C''\Delta_n(p)^{r+1}\).

HNP's wording (checked in the TeX). Result 3 writes \(g_n=\sum\binom nk a(n,k)x^k(1-x)^{n-k}\), so \(a(n,k)\) *is* the Bernstein
coefficient. (ii) is \(\binom nk a(n,k)\in\mathbb Z\) and (ii′) is \(\binom nk a(n,k)\in 2^{-n}\mathbb Z\); (iv) reads "for all \(m<n\),
\(g_m\preceq_n g_n\), \(h_m\succeq_n h_n\)". Conjecture 34 asks for "(i)–(iv) of Result 3 and bound (7)", with "\(g_n\) and \(f_n\)" a
misprint for \(h_n\). HNP's Theorems 8 and 13 are stated with (i), (ii′), (iii), (iv).
The task's consecutive form "\(g_n\preceq_n g_{n+1}\), \(h_{n+1}\preceq_n h_n\)" should carry the subscript \(n+1\) (the comparison is in
the larger degree). It is equivalent to HNP's all-\(m<n\) form by transitivity, because elevation preserves \(\mathcal B^+\).

Remark on interpretation (a), "\(r\) times differentiable" read as \(C^r\): this is harmless. A *bounded* function \(F\) with the Zygmund
condition is continuous. With \(s(a,b)\) the chord slope, \(|s(x,x+2h)-s(x,x+h)|=\tfrac12|F(x+2h)-2F(x+h)+F(x)|/h\le M/2\), so
\(|F(x+h)-F(x)|\le h(8\|F\|_\infty+\tfrac M2\log_2\tfrac1h)\) (reflect if \(x>\frac12\)). For \(r\ge1\), \(F=f^{(r)}\) is a derivative, hence
Baire-1, hence bounded on some \([a,b]\). The identity \(F(u)=2F(\frac{u+a}2)-F(a)+O(M)\) then propagates boundedness to
\([a,2b-a]\), and after finitely many steps to all of \([0,1]\).

## 2. HNP conditions and the (ii) vs (ii′) question

**Literal (ii) fails at \(p=0\) [proved].** Since \(p_{n,k}(0)=\delta_{k0}\), we have \(g_n(0)=a(n,0)\) and \(h_n(0)=b(n,0)\). Condition (ii) with
\(\binom n0=1\), together with (i), gives \(a(n,0),b(n,0)\in\{0,1\}\). Condition (iii) at \(p=0\) with \(0<\delta\le f(0)\le1-\delta\) forces
\(a(n,0)=0\) and \(b(n,0)=1\). Hence \(h_n(0)-g_n(0)=1\) for every \(n\), while (7) requires \(O(\Delta_n(0)^\alpha)=O(n^{-\alpha})\to0\). The same holds at \(p=1\).

So (i)–(iv) with the literal (ii) cannot be combined with (7) for any admissible \(f\); they cannot even be combined with
\(h_n(0)-g_n(0)\to0\). Probabilistically, a 0-coin carries no randomness. HNP's own definition of the simulation rate counts "a toss of a
\(p\) coin and a toss of a fair coin" per input, and Theorems 8 and 13 use (ii′). The (ii′) reading is the only sensible one.
✔ This agrees with NOTE §2(b).

**Rounding to (ii′) preserves (i), (iii), (iv) [proved].** Let \(u_{n,k}=\binom nk a(n,k)\) and \(v_{n,k}=\binom nk b(n,k)\). Define
\(\tilde u_{n,k}=2^{-n}\lfloor2^nu_{n,k}\rfloor\) and \(\tilde v_{n,k}=2^{-n}\lceil2^nv_{n,k}\rceil\).

- (i): \(0\le\tilde u\le u\le v\le\tilde v\le\binom nk\), because \(0\) and \(\binom nk\) are multiples of \(2^{-n}\).
- (iii): \(\tilde g_n\le g_n\le f\le h_n\le\tilde h_n\), because \(p_{n,k}\ge0\).
- (iv): in scaled coefficients, elevation \(m\to n\) is \(u\mapsto\sum_i\binom{n-m}{k-i}u_i\), with nonnegative **integer** weights. So
  \((E\tilde g_m)_k\in2^{-m}\mathbb Z\subset2^{-n}\mathbb Z\), and \((E\tilde g_m)_k\le(Eg_m)_k\le u_{n,k}\). It is therefore
  \(\le\lfloor u_{n,k}\rfloor_{2^{-n}}=\tilde u_{n,k}\). The argument for \(h\) is the same with ceilings.
- Gap: \(|\tilde g_n-g_n|\le2^{-n}\sum_kx^k(1-x)^{n-k}\le2^{-n}\), so the total increase is \(\le2^{1-n}\le C_rn^{-(r+1)}\le C_r\Delta_n^{r+1}\).

✔ The BF5 statement is confirmed (exact rational check in §5, table 6).

## 3. Lemmas (statements as given, my proofs, exact forms I can prove)

Throughout, \(F\) is continuous on \([0,1]\) with Zygmund constant \(M\). For \(I=[a,b]\), \(s(I)=\frac{F(b)-F(a)}{b-a}\) is the chord slope and
\(\ell_I\) the chord.

**Z1.** For \(I\subset[0,1]\): \(\sup_I|F-\ell_I|\le M|I|/2\).
*Proof.* Let \(\ell_j\) be the piecewise-linear interpolant of \(F\) at the dyadic points of level \(j\) in \(I\). At a level-\((j+1)\) midpoint,
\(\ell_{j+1}-\ell_j=-\frac12[F(p+2h)-2F(p+h)+F(p)]\) with \(h=|I|2^{-j-1}\), so \(\|\ell_{j+1}-\ell_j\|_\infty\le M|I|2^{-j-2}\). Since
\(\ell_j\to F\) uniformly (continuity), \(\|F-\ell_0\|\le\sum_jM|I|2^{-j-2}=M|I|/2\). ∎

**Z2.** For intervals \(I\subset J\subset[0,1]\): \(|s(I)-s(J)|\le M|J|/|I|\).
*Proof.* \(s(I)-s(J)\) is the slope of \(F-\ell_J\) over \(I\); apply Z1 on \(J\). ∎

### K1 (log-free local polynomial approximation) — [proved], constant \(M/r!\)
For \(x\in[0,1]\) and \(0<\Delta\le\frac12\), let \(I_{x,\Delta}=[x,x+\Delta]\) if \(x+\Delta\le1\), else \([x-\Delta,x]\). Let \(s=s(I_{x,\Delta})\) (chord
slope of \(F=f^{(r)}\)) and
\[P_{x,\Delta}(y)=\sum_{i\le r}\frac{f^{(i)}(x)}{i!}(y-x)^i+\frac{s}{(r+1)!}(y-x)^{r+1}\in\Pi_{r+1}.\]
Then \(P_{x,\Delta}(x)=f(x)\) and, for all \(y\in[0,1]\),
\[|f(y)-P_{x,\Delta}(y)|\le\frac{M}{r!}\,\Delta^{r+1}\Bigl(1+\frac{|y-x|}{\Delta}\Bigr)^{r+2}.\]

*Proof.* Take \(r=0\) first. Let \(G(u)=F(u)-F(x)-s(u-x)\) and \(R=|u-x|\). Then \(G(u)=(u-x)\,[s([x,u])-s(I_{x,\Delta})]\). Let \(J\) be the hull
of \(I_{x,\Delta}\cup[x,u]\), so \(J\subset[0,1]\) and \(|J|\le R+\Delta\). By Z2,
\(|G(u)|\le R\,(M|J|/R+M|J|/\Delta)=M|J|(1+R/\Delta)\le M\Delta(1+R/\Delta)^2\).

For \(r\ge1\): \(f(y)-P_{x,\Delta}(y)=\frac1{(r-1)!}\int_x^y(y-u)^{r-1}G(u)\,du\). This is Taylor's formula with integral remainder, plus
\(\frac1{(r-1)!}\int_x^y(y-u)^{r-1}s(u-x)du=\frac{s(y-x)^{r+1}}{(r+1)!}\). Hence
\(|f-P|\le\frac{M\Delta(1+R/\Delta)^2}{(r-1)!}\int_0^R(R-v)^{r-1}dv=\frac{M}{r!}\Delta R^r(1+R/\Delta)^2\le\frac M{r!}\Delta^{r+1}(1+R/\Delta)^{r+2}\). ∎

Comment. Any interval of length \(\Delta\) within distance \(c\Delta\) of \(x\) works, with a constant depending on \(c\); the note's \(8M/r!\) is
compatible. The exponent \(r+2\) is where the logarithm goes: for \(R\gg\Delta\) one really has \(|f-P|\asymp R^{r+1}\log(R/\Delta)\) (e.g.
\(F=W_s\) at \(x=0\); see §5). This is \(\le\Delta^{r+1}(R/\Delta)^{r+2}\), and all binomial and hypergeometric moments of
\((1+R/\Delta)^{r+2}\) are \(O(1)\) at scale \(\Delta\).

### K2 (blossom moments) — [proved], better constant
Let \(\mu_{n,j}(k/n)=c^{(n)}_k((y-k/n)^j)\), \(p=k/n\), \(q=1-p\). Then \(\mu_{n,0}=1\), \(\mu_{n,1}=0\), \(\mu_{n,2}=-\frac{pq}{n-1}\),
\(\mu_{n,3}=\frac{2pq(q-p)}{(n-1)(n-2)}\), and for \(n\ge2(j-1)\):
\[|\mu_{n,j}(k/n)|\le j!\,\frac{n^j}{n(n-1)\cdots(n-j+1)}\,\Delta_n(k/n)^j\le2^{j-1}j!\,\Delta_n(k/n)^j\quad(j\ge1).\]
This is stronger than the claimed \(e\,j!\,4^j\).

*Proof.* By blossoming, \(c^{(n)}_k((y-a)^j)=e_j(v)/\binom nj\), where \(v\in\mathbb R^n\) has \(k\) entries \(1-a\) and \(n-k\) entries \(-a\).
(Equivalently, \(\sum_i\binom ki\binom{n-k}{j-i}(1-a)^i(-a)^{j-i}/\binom nj\); checked exactly against direct expansion.)
For \(a=p\), the power sums are \(P_1=0\) and \(P_m=kq^m+(n-k)(-p)^m\), so \(|P_m|\le npq(q^{m-1}+p^{m-1})\le npq\) for \(m\ge2\).
From \(e_j=\sum_{\lambda\vdash j}\varepsilon_\lambda z_\lambda^{-1}P_\lambda\), only partitions with all parts \(\ge2\) survive, so \(\ell(\lambda)\le j/2\). Using
\(\sum_\lambda z_\lambda^{-1}=1\), we get \(|e_j|\le\max(1,npq)^{j/2}\). Finally \(\max(1,npq)^{j/2}/n^j=\Delta_n(p)^j\). ∎
Sharp constants (numerical, §5): large-\(n\) values are 1.0, 2.0, 3.1, 7.2, 20.9, 53.4 for \(j=2..7\), matching the note's BF3; the sup over
all \(n\ge2j\) is attained at small \(n\) and equals 1.33, 2, 5.49, 15.4, 44.0, 117.2.

### Moment lemmas
- **(B)** (Lorentz; HNP Lemma 18 with \(\ell=0\)): \(\sum_k|k/n-x|^\beta p_{n,k}(x)\le C_\beta\Delta_n(x)^\beta\) for \(\beta\ge0\). This follows from
  Bernstein's inequality for \(\mathrm{Bin}(n,x)\): \(\mathbb E|S-nx|^\beta\le C_\beta\max(\sigma,1)^\beta\) with \(\sigma^2=nx(1-x)\).
- **(H)** (hypergeometric; dyadic elevation weights). Let \(w_{k,i}=\binom ni\binom n{k-i}/\binom{2n}k\), so that
  \(c^{(2n)}_k(E_{n\to2n}q)=\sum_iw_{k,i}c^{(n)}_i(q)\). Then \(\sum_iw_{k,i}=1\), \(\sum_iw_{k,i}\,i/n=k/(2n)=:x\), and
  \(\sum_iw_{k,i}|i/n-x|^\beta\le C_\beta\Delta_{2n}(x)^\beta\).
  *Proof.* Here \(i\) is the number of "first-half" items in a uniform \(k\)-subset of \([2n]\). Hoeffding's convex-order comparison
  (sampling without vs with replacement) gives \(\mathbb E|i-\frac k2|^\beta\le\mathbb E|\mathrm{Bin}(k,\frac12)-\frac k2|^\beta\le C_\beta k^{\beta/2}\) for \(\beta\ge1\).
  The complementary sample gives the same bound with \(2n-k\). Then use
  \(\min(k,2n-k)\le8n^2\Delta_{2n}(x)^2\); for \(\beta<1\) use Jensen. ∎ (Numerical sup constants 1, 1.33, 2.67, 5.33, 21.9 for \(\beta=1,2,3,4,6\).)
- **(L1)** (HNP Lemma 1): \(\Delta_n(\xi)\le2\Delta_n(x)(1+|x-\xi|/\Delta_n(x))\). Also \(\Delta_n\le2\Delta_{2n}\), and \(\Delta_{n'}\le2\Delta_n\) for
  \(n/2<n'\le n\).

### 3.4 Quasi-interpolant and K3
**Definition** (my concrete choice, of the type described in K3 / NOTE §6). Let \(n\ge2(r+1)\) and \(0\le k\le n\). Set \(x_k=k/n\),
\(\Delta_k=\Delta_n(x_k)\) and \(L_k=\Delta_k/2\). Let \(a_k=x_k\) if \(x_k\le\frac12\), else \(a_k=x_k-L_k\). The nodes are
\(z_{k,i}=a_k+iL_k/(r+1)\), \(i=0..r+1\); they lie in \([0,1]\), and \(x_k\) is a node. Let \(I_kg\) be the Lagrange interpolant of degree
\(\le r+1\). Define \(\lambda_{n,k}(g)=c^{(n)}_k(I_kg)=\sum_{j=0}^{r+1}\frac{(I_kg)^{(j)}(x_k)}{j!}\mu_{n,j}(x_k)\) and
\(f_n=\sum_k\lambda_{n,k}(f)p_{n,k}\).
For \(r=0\) this gives \(f_n=B_nf\). For \(r=1\) it gives \(\lambda_{n,k}(f)=f(\frac kn)-\frac{(k/n)(1-k/n)}{n-1}f[z_{k,0},z_{k,1},z_{k,2}]\).

- **(R)** If \(Q\in\Pi_{r+1}\), then \(\lambda_{n,k}(Q)=c_k^{(n)}(Q)\) and \(f_n=Q\). (Checked numerically to \(10^{-13}\) for \(r\le3\).)
- **(Λ)** \(|\lambda_{n,k}(g)|\le\Lambda_r\max_i|g(z_{k,i})|\), with \(\Lambda_r=\sum_{j\le r+1}A_{r,j}(4(r+1))^j\). Here
  \(A_{r,j}=\max_{t_0\in\{0,r+1\}}\sum_i|\hat\ell_i^{(j)}(t_0)|\), where \(\hat\ell_i\) are the Lagrange polynomials for nodes \(0,1,\dots,r+1\).
  *Proof.* \(|(I_kg)^{(j)}(x_k)|\le A_{r,j}h_k^{-j}\max|g|\) with \(h_k=\Delta_k/(2(r+1))\); combine with K2. ∎

**K3(a) error — [proved].** For \(n\ge2(r+1)\) and \(x\in[0,1]\): \(|f_n(x)-f(x)|\le C_aM\Delta_n(x)^{r+1}\), with \(C_a=C(r)\).
*Proof.* Let \(\Delta=\Delta_n(x)\) and \(Q=P_{x,\Delta}\). By (R), \(f_n(x)-f(x)=\sum_k\lambda_{n,k}(f-Q)p_{n,k}(x)-(f-Q)(x)\), and the last
term vanishes. Every node of index \(k\) satisfies \(|z-x|\le|x_k-x|+\Delta_k/2\le|x_k-x|+\Delta(1+|x_k-x|/\Delta)\) by (L1), so
\(1+|z-x|/\Delta\le2(1+|x_k-x|/\Delta)\). By (Λ) and K1,
\(|f_n(x)-f(x)|\le\Lambda_r\frac M{r!}2^{r+2}\Delta^{r+1}\sum_k(1+|x_k-x|/\Delta)^{r+2}p_{n,k}(x)\le C_aM\Delta^{r+1}\), using (B). ∎

**K3(b) coefficients — [proved].** \(\max_k|\lambda_{n,k}(f)-f(k/n)|\to0\); it is \(\equiv0\) for \(r=0\), and \(O(n^{-1}+n^{-(r+1)/2}\log n)\) for \(r\ge1\).
*Proof.* With \(Q_k=P_{x_k,\Delta_k}\): \(|\lambda_{n,k}(f-Q_k)|\le\Lambda_r\frac M{r!}(\frac32)^{r+2}\Delta_k^{r+1}\), and
\(c_k(Q_k)-f(x_k)=\sum_{j=2}^{r}f^{(j)}(x_k)\mu_{n,j}/j!+s_k\mu_{n,r+1}/(r+1)!\). Here \(|s_k|\le2\|F\|_\infty+2M(1+\log_2n)\) (Z2 chain
\(I\subset\dots\subset[0,1]\), at most \(\log_2n+1\) doublings, each costing \(\le2M\)), and \(\Delta_k\le n^{-1/2}\). ∎

**K3(c) dyadic defect — [proved].** For \(n\ge2(r+1)\) and \(0\le k\le2n\):
\[\bigl|c^{(2n)}_k(f_{2n}-E_{n\to2n}f_n)\bigr|=\Bigl|\lambda_{2n,k}(f)-\sum_iw_{k,i}\lambda_{n,i}(f)\Bigr|\le C_cM\,\Delta_{2n}(k/2n)^{r+1}.\]
*Proof.* Let \(x=k/2n\), \(\Delta=\Delta_{2n}(x)\) and \(Q=P_{x,\Delta}\). Elevation is exact on \(\Pi_{r+1}\subset\Pi_n\), so with (R) the defect of \(Q\) is \(0\),
and the defect of \(f\) equals the defect of \(f-Q\).
- The fine term: \(|\lambda_{2n,k}(f-Q)|\le\Lambda_r\frac M{r!}(\frac32)^{r+2}\Delta^{r+1}\).
- The coarse terms: nodes of \((n,i)\) satisfy \(|z-x|\le|i/n-x|+\Delta_n(i/n)/2\le|i/n-x|+\Delta_{2n}(i/n)\le|i/n-x|+2\Delta(1+|i/n-x|/\Delta)\),
  so \(1+|z-x|/\Delta\le3(1+|i/n-x|/\Delta)\). Then
  \(|\sum_iw_{k,i}\lambda_{n,i}(f-Q)|\le\Lambda_r\frac M{r!}3^{r+2}\Delta^{r+1}\sum_iw_{k,i}(1+|i/n-x|/\Delta)^{r+2}\le C M\Delta^{r+1}\) by (H). ∎

**K3(d) the consecutive-degree defect (literal K3) — [FALSE as stated].** "The coefficients of \(f_{n+1}\) minus those of \(E_{n\to n+1}f_n\)
are \(O(\Delta_n^\alpha/n)\)" fails already for \(r=0\), where \(f_n=B_nf\). Its \(k\)-th coefficient is
\(d_k=f(\frac k{n+1})-\frac k{n+1}f(\frac{k-1}n)-(1-\frac k{n+1})f(\frac kn)\), a linear-interpolation defect over a mesh of width \(1/n\).
For \(f=\frac12+c|y-\frac12|\) and odd \(n=2m-1\), take \(k=m\): the evaluation point is \(\frac12\), the nodes are \(\frac12\pm\frac1{2n}\), and the weights
are \(\frac12,\frac12\). So \(d_m=-c/(2n)\) exactly, while \(\Delta_{n+1}(\frac12)/n=1/(2n\sqrt{n+1})\); the ratio is \(c\sqrt{n+1}\to\infty\) (§5,
table 4).

For Weierstrass-type Zygmund \(f\), the same mechanism (a second difference at step \(\approx1/2n\) is generically \(\asymp M/n\)) gives
\(\sqrt n\) growth for \(r=0\), and growth also for \(r=1\) (§5, tables 3–5). For the sine-Weierstrass function at \(n=2^e\), even the
*pointwise* \(|f_{n+1}-f_n|\) and the defect elevated to degree \(2n\) exceed \(C\Delta^\alpha/n\) (aliasing; ratio \(\asymp\sqrt n\)). So no natural
per-step reading of "\(O(\Delta_n^\alpha/n)\) in the right sense" is true uniformly for \(r=0\). (A sum over a dyadic block, i.e.
K3(c), is true.)

### 3.5 K4 (HNP barrier) — [verified for every \(\alpha>0\)]
Let \(\varphi_n(x)=\theta n^{-\alpha}+(x(1-x)/n)^{\alpha/2}\) and \(\Upsilon=(x(1-x))^{\alpha/2}\).

- HNP prove \(E_{n\to2n}B_n\varphi_n\succeq_{2n}(1+\gamma)B_{2n}\varphi_{2n}\) for \(0<\gamma<2^{\alpha/2}-1\) and \(\theta=\theta(\alpha,\gamma)\) large. I re-checked
  each step:
  - the pairing \(j\leftrightarrow k-j\) is symmetric about \(k/2n\);
  - the support of \(\sigma_{k,j}\) lies within \(\min(x,1-x)\);
  - \(|\Upsilon''(\xi)|\lesssim\Upsilon(x)/\min(x,1-x)^2\) for \(|\xi-x|\le\frac12\min\), for every \(\alpha>0\);
  - the variance is \(k(2n-k)/(4(2n-1))\) (their display drops a harmless factor 4, absorbed in \(c_\alpha\));
  - the small-\(\min(k,2n-k)\) case is absorbed by \(\theta\).

  Nowhere is \(\alpha\notin\mathbb N\) used. ✔ NOTE §3 item 3 agrees.
- Also \(B_n\varphi_n\le C_X\Delta_n^\alpha\) (HNP Lemma "X", via (L1) and (B)), and \(\varphi_n(y)\ge\Delta_n(y)^\alpha\) if \(\theta\ge1\).
- The lower bound \(B_n\varphi_n\gtrsim\Delta_n^\alpha\) (in K4's "\(\asymp\)") is true numerically (ratio \(\ge0.99\)), but it is **not needed**:
  (iii) follows from (iv) plus uniform convergence (§4).
- Only dyadic increments are available at size \(\gamma\Delta^\alpha\). A consecutive version holds with increment \(\asymp\varphi_{n+1}/n\) (numerically
  \(\ge0.17\,\varphi_{n+1}/n\)), but it is useless here because consecutive defects are not \(O(\Delta^\alpha/n)\) (K3(d)).

## 4. Assembly: consistency and bounds (dyadic route)

Fix \(\gamma\in(0,2^{\alpha/2}-1)\), \(\theta\ge1\) from K4, and \(D:=C_cM/\gamma\). Choose \(n_0\ge2(r+1)\) such that, for \(n\ge n_0\),
\(\max_k|\lambda_{n,k}(f)-f(k/n)|\le\delta/4\) (K3(b)) and \(D(\theta+1)n^{-\alpha/2}\le\delta/4\). Let \(\Lambda=\{n_02^\ell:\ell\ge0\}\), and for \(n\in\Lambda\) set
\[g_n=f_n-D\,B_n\varphi_n,\qquad h_n=f_n+D\,B_n\varphi_n .\]

1. **(i)** Coefficients satisfy \(\lambda_{n,k}(f)\mp D\varphi_n(k/n)\in[\delta/2,1-\delta/2]\), because \(\varphi_n(k/n)\le(\theta+1)n^{-\alpha/2}\).
2. **(iv) between consecutive levels \(n,2n\) of \(\Lambda\).** The coefficients of \(g_{2n}-E_{n\to2n}g_n\) are
   \(d_k+D[c_k(E B_n\varphi_n)-\varphi_{2n}(\frac k{2n})]\ge-C_cM\Delta_{2n}^\alpha+D\gamma\varphi_{2n}(\frac k{2n})\ge(D\gamma-C_cM)\Delta_{2n}^\alpha=0\),
   by K3(c) and K4. The argument for \(h\) is the same with \(-d_k\).
3. **(iii)** For \(n\in\Lambda\) and \(m=n2^\ell\), \(g_n\preceq_mg_m\) gives \(g_n\le g_m\) pointwise. Also
   \(|g_m-f|\le C_aM\Delta_m^\alpha+DC_X\Delta_m^\alpha\to0\) uniformly, so \(g_n\le f\). Similarly \(h_n\ge f\).
4. **Gap.** \(h_n-g_n=2DB_n\varphi_n\le2DC_X\Delta_n^\alpha\).
5. **All degrees.** For \(n<n_0\) put \(g_n=0\), \(h_n=1\); then \(0\preceq g_{n_0}\) and \(h_{n_0}\preceq1\) by (i), and the gap is \(1\le n_0^\alpha\Delta_n^\alpha\). For
   \(n'\le n<2n'\) with \(n'\in\Lambda\), put \(g_n=E_{n'\to n}g_{n'}\) and \(h_n=E_{n'\to n}h_{n'}\) (HNP Lemma 9). Coefficients are convex
   combinations, so (i) holds; (iii) is unchanged; (iv) is equality inside blocks and step 2 at block ends. Transitivity gives all \(m<n\).
   The gap is \(\le2DC_X\Delta_{n'}^\alpha\le2^{\alpha+1}DC_X\Delta_n^\alpha\).
6. **(ii′)** Rounding as in §2 gives total gap \(\le C'\Delta_n^\alpha+2^{1-n}\le C''\Delta_n^\alpha\), with
   \(C'=\max(n_0^\alpha,2^{\alpha+1}DC_X)\). The factory follows from Result 3's converse in the fair-coin setting, as for HNP's Theorem 8.

∎ This is a complete proof of Theorem A modulo standard cited facts: HNP Lemma 1 and Lemma 18 (\(\ell=0\)), Hoeffding's convex
ordering, Bernstein's inequality, and Nacu–Peres Result 3 with (ii′).

**Crux 1 — the logarithm.** The naive route uses degree-\(r\) Taylor polynomials and operators reproducing only \(\Pi_r\) (HNP's
\(Q_{n,r}\), or \(B_n\) when \(r\ge1\)). It must then control the \((r+1)\)-st Taylor term, i.e. the chord slope of \(f^{(r)}\) at scale \(\Delta\), which is
\(O(M\log\frac1\Delta)\). The result is \(\Delta^{r+1}\log\frac1\Delta\) (saturation, §5 table 2: \(B_nf\) for \(r=1\) gives ratios growing linearly in
\(\log n\)).

The fix has two parts: (a) the quasi-interpolant reproduces \(\Pi_{r+1}\), so the scale-adapted polynomial \(P_{x,\Delta}\) of K1 is absorbed
exactly; (b) the remainder is \(\le\frac M{r!}\Delta^{r+1}(1+R/\Delta)^{r+2}\). The logarithm survives only at distances \(R\gg\Delta\), where
it is dominated by one extra polynomial power, which has bounded binomial and hypergeometric moments. No log appears in K3(a) or
K3(c). K3(b) contains a log, but only an \(o(1)\) is needed there.

**Crux 2 — consistency across degrees.** Consistency is coefficientwise. Between \(n\) and \(2n\) both the defect and the barrier increment
are \(\asymp\Delta_{2n}^\alpha\), so a fixed \(D\) works. Between \(n\) and \(n+1\) the barrier increment is only \(\asymp\Delta^\alpha/n\), while the defect of a
point-evaluation quasi-interpolant is a mesh-\(1/n\) second difference of \(f\), of size \(\asymp M/n\) for \(r=0\) (K3(d)). So consistency must
be imposed on a geometric subsequence and propagated by exact elevation; this is what HNP do with \(b=2^s\).

## 5. Numerical sanity checks (double precision; scripts in /tmp/blindrec, at most 2 threads)

Test functions:
- \(W_s(y)=\sum_{j=0}^{32}2^{-j}\sin(2^j\pi y)\), which is Zygmund with \(M_W\approx8.98\) (grid estimate) and has chord slopes at 0 growing like
  \(\pi\log_2\frac1h\).
- \(r=0\): \(f_0=\frac12+0.2W_s\). \(r=1\): \(f_1=0.3+0.5\int_0^yW_s\). \(r=1\): \(f_{1b}=\frac12+\frac12(y-\frac12)^2\log|y-\frac12|\) (NOTE's saturation
  example). \(r=2\): \(f_2=0.3+0.8\iint W_s\).
- Extra: a base-3 Weierstrass function and random-phase versions.
- Grids: 1201–1601 uniform points plus geometric and lattice points near the endpoints.

1. **K1** (\(x\in\{0,10^{-4},\frac13,\frac12,0.71,1\}\), \(\Delta=2^{-2..-15}\)): \(\sup|f-P_{x,\Delta}|/(\frac M{r!}\Delta^{r+1}(1+|y-x|/\Delta)^{r+2})\) = 0.231 for
   \(r=0\) and 0.056 for \(r=1\) (the bound needs \(\le1\)). The naive Taylor remainder for \(r=1\) at \(x=0\), \(|f-T_1|/(My^2)\) at \(y=2^{-m}\), grows
   linearly in \(m\): 0.38, 0.90, 1.43, 1.95, 2.47, 3.00, 3.52 for \(m=2,5,\dots,20\). This is the log.
2. **Approximation error** \(\max_x|f_n-f|/\Delta_n^\alpha\), \(n=2^4..2^{12}\):

| n | \(r=0\) \(B_nf_0\) | \(r=1\) QI \(f_1\) | \(r=1\) \(B_nf_1\) | \(r=1\) QI \(f_{1b}\) | \(r=1\) \(B_nf_{1b}\) at \(\frac12\) |
|---|---|---|---|---|---|
| 16 | 0.595 | 1.019 | 1.40 | 0.187 | 0.86 |
| 256 | 0.601 | 1.119 | 4.57 | 0.192 | 1.55 |
| 4096 | 0.596 | 1.124 | 7.72 | 0.191 | 2.24 |

   The new \(f_n\) is bounded; \(B_n\) for \(r=1\) grows linearly in \(\log n\) (saturation).
3. **Defects** for \(f_0\) (\(r=0\)). The dyadic ratio \(\max_k|f_{2n}-Ef_n|_k/\Delta_{2n}^\alpha\) is 0.627–0.628 for all \(n=2^4..2^{12}\). The consecutive ratio
   \(\max_k|f_{n+1}-Ef_n|_k/(\Delta_{n+1}^\alpha/n)\) is 2.36, 3.77, 5.56, 8.02, 11.5, 16.7, 24.1, 34.8, 49.7 (×√2 per doubling).
   For \(f_1\) (\(r=1\)): dyadic 2.5–3.06 (bounded); consecutive 28 → 83, irregular and growing.
   Base-3 Weierstrass with \(n=24\cdot2^\ell\): dyadic 0.61–0.68; consecutive 3.9 → 47.7 (\(\sqrt n\)).
   Side observation (\(f_0\)): the triangle-inequality sum over a block, \(\max_k\sum_{m=n}^{2n-1}|E_{m+1\to2n}(f_{m+1}-E f_m)|_k/\Delta_{2n}^\alpha\), drifts
   upward: 0.80, 0.87, 0.92, 0.99, 1.05, 1.11, 1.23 for \(n=16,\dots,1024\). Telescoping per-step bounds is therefore not a safe substitute
   for the direct estimate K3(c).
4. **Lipschitz counterexample** \(f=\frac12+\frac14|y-\frac12|\), odd \(n=15,63,255,1023,4095\): central defect exactly \(-c/2n\), ratio to
   \(\Delta/n\) = 1, 2, 4, 8, 16 (\(=c\sqrt{n+1}\)), \(D\) needed at that coefficient 1.0, 2.7, 6.4, 14.2, 30.1; dyadic ratio 0.20.
5. **Smallest admissible \(D\)**.
   - Consecutive steps near \(n=16,\dots,4096\): \(f_0\): 3.9, 10.5, 24.5, 57.2, 121; \(f_1\): 27, 62, 120, 227, 438 (\(\propto\sqrt n\); fails).
   - Dyadic levels \(2^3..2^{12}\): \(f_0\): 0.645 → 1.316, \(f_1\): 0.886 → 3.039, \(f_{1b}\): ≤ 0.857, \(f_2\): ≤ 0.989; random-phase \(r=0\): ≤ 1.69,
     \(r=1\): ≤ 3.08.
   - The dyadic values approach their limits from below; they are bounded by \(\max|d|/(\gamma_{\rm eff}\Delta^\alpha)\), with
     \(\gamma_{\rm eff}=0.17\) (\(\alpha=1\)) and \(1.0\) (\(\alpha=2\)) at \(\theta=1\).
   - With that \(D\): (i) holds at all levels \(\ge n_0=16\) (\(f_0\)) or 8 (others); (iii) holds on the grid; \(\max(h_n-g_n)/\Delta_n^\alpha\) = 4.7, 12.1, 3.4, 4.7.
6. **Exact rational check** (Fractions) of the full sequence \(n=1..128\) (\(g=0,h=1\) below \(n_0\), dyadic levels, Lemma-9 fill-in), before
   and after rounding to (ii′): 0 violations of (i) and of consecutive (iv), for \(f_0\) and \(f_1\). Gap increase \(\le0.96\cdot2^{1-n}\).
7. **K2**: see §3. **Lemma H**: see §3. **Barrier**: \(\min(EB_n\varphi_n-\varphi_{2n})/\varphi_{2n}\) = 0.17 / 1.00 / 1.82 for \(\alpha=1/2/3\) (\(\theta=1\));
   \(B_n\varphi_n/\Delta_n^\alpha\in[0.99,2.34]\).

Numerics are evidence only; the proofs are in §§2–4.

## 6. Discrepancies / issues (vs the level-2 statements)

- **D1 (substantive, fixable).** K3's consecutive-degree defect bound \(O(\Delta_n^\alpha/n)\) is false coefficientwise. Counterexample:
  \(r=0\), \(f=\frac12+c|y-\frac12|\), odd \(n\), ratio \(c\sqrt{n+1}\). For \(r=0\) it is also false pointwise and after elevation for
  \(W_s\) at \(n=2^e\). Consecutive consistency of \(f_n\mp DB_n\varphi_n\) fails for every fixed \(D\).
  **Fix (fully specified):** check consistency only between dyadic levels \(n_02^\ell\) using K3(c); this is proved in §3.4 from K1,
  (R), (Λ) and (H). Estimate it directly, not by summing per-step defects (§5 item 3). Combine with HNP's dyadic barrier inequality (K4) and fill in by elevation (HNP Lemma 9), as in §4. If the
  written proof already does this ("in the right sense" = dyadic), there is no issue.
- **D2 (minor).** K4's "\(B_n\varphi_n\asymp\Delta_n^\alpha\)": only the upper bound and \(\varphi_n\ge\Delta_n^\alpha\) are needed. (iii) comes from (iv) plus
  convergence; HNP's Step 5 also leaves (iii) implicit.
- **D3 (constants, no issue).** K1 holds with \(M/r!\) (note: \(8M/r!\)), for an interval anchored at \(x\). K2 holds with \(2^{j-1}j!\) for
  \(n\ge2(j-1)\) (claimed: \(e\,j!\,4^j\) for \(n\ge2j\)).
- **D4 (notation).** In the task's consecutive form of (iv), "\(\preceq_n\)" should be "\(\preceq_{n+1}\)".
- **D5 (confirmed).** Literal (ii) is impossible at \(p=0\) (gap \(\equiv1\)), so (ii′) is the correct reading. Rounding preserves (iv).
  Interpretation (a) is automatic (bounded Zygmund ⇒ continuous; a Zygmund derivative is bounded).
- **Not checked:** the written proof itself (not opened, by protocol); the novelty question; Result 3's converse with (ii′)
  (taken as in HNP).
