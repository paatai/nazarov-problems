Curated by Paata Ivanisvili

# N162, paper leja-all-compact-sets (version 0.9): paper audit 2
**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 6, cosmetic 1; sheet: 1 minor). Read: paper/leja-all-compact-sets/main.tex, md5 55bd4de6554bb777cc4ea5e9218ad6b5, commit 1eafa9aae, 15 pages, every line; targets/leja-general-3 (constructor B7, hostile audit, blind report, AUDIT.md); sheet N162. Started 11:43 AM PT, finished 11:55 AM PT, 30 December 2026. The report of the first auditor was not opened. Programs: n162_AUDIT_paper_all_2_code.

All points of STATUS.md with one reader (new proof of Lemma 2.3, eps=delta^2/100, combination of the two proofs in Section 4, Theorem 1(ii) for all z and (iii) without regularity, Corollary 2(iv), Theorem 4, Corollaries 5 and 6, Remark 6.4) were derived again: valid.


## Part 1. Statements and what I derived again

### Sections 2 and 3
| statement | what I derived again | result |
|---|---|---|
| kernel, (2.1), (2.2) | log(1/eps)=2 lambda, lambda>=log 10>2, 0<=k<=2 lambda | VALID |
| **Lemma 2.1** | connected complement with infinity, minimum at a circle also if sum a_i=0; W(z_0)=-a log 25, W(x_i)=u[i]+m-a log 50; Harnack (50-2)/(50+2)=12/13; (12/13)log 50=3.6111>log 25=3.2189 | VALID |
| Lemma 2.2 | kernel of A trivial by the identity theorem; rows of the inverse matrix; sums 0 and -1; c<=2 lambda | VALID |
| (2.4), (2.5) | three cases; lambda_s>=log(100/delta) | VALID |
| (2.6), (2.7) | law of the first visited index | VALID |
| **Lemma 2.3(a)** (new proof) | B=c_t-lambda_t p_t and B=c_t-G_t(j); the constant drops out because sigma has mass 0 and lives on i>=t | VALID |
| **Lemma 2.3(b)** (new) | telescoping at l=n; I(nu_{t+1})-I(nu_t)=2p_t(c_t-lambda_t p_t)+p_t^2 lambda_t, also for t=j; I(nu_j)=I(nu_n)=2 lambda | VALID |
| **Lemma 2.3(c)** (new) | sum p_t^2<=4 | VALID |
| Proposition 3.1, first identity | U_{t+1}(t)=k(j,t)+sum_{r<=t}p_r c_r-p_t lambda_t; double sum (n-r)p_r c_r | VALID |
| Proposition 3.1, second identity | h_a against h_t; Lemma 2.3(a) for all l<t<n | VALID |
| (3.4)-(3.5), Lemma 3.2 | mean value h_t(z)+tc; H>=h_1[1]>=0; t=0 | VALID |
| (3.6), (3.7) | all omitted terms have the right sign: sum pi h_t[i]>=0, sum nu_a h_a>=0, h_t[t]<=l; nu_b lives on i>=b>a | VALID |


### Section 4
| statement | what I derived again | result |
|---|---|---|
| blocks, Lemma 4.2 | n-t<=N gives k<kappa; t-a<2^{k_1-k_2+1}(n-t); P(l and t visited)=p_l P_{lt}; lambda_t>=lambda | VALID |
| (4.1) | 2l<=l lambda because lambda>2; Y<=5 beta V | VALID |
| Lemma 4.3 | sum of p_t<1/N is <=1; Z^2<=Z+4X; V'^2<=IV'+8 kappa I Y; sqrt 8<=3 | VALID |
| Lemma 4.4 | bad pairs: 2 kappa Y 2^{-Lambda}=1/(2 kappa), Markov; the cells of one block lie between v^- and v^+; kappa(5+Lambda)+kappa/2 | VALID |
| elimination of Y | 9*5=45, 4+45=49, 5*49=245<2^8; log_2 rho<=rho/2 for rho>=8; y<=24+4 log_2 beta+6 log_2 kappa; 4*49=196 | VALID |
| **Proposition 4.1** | from these | VALID |
| **Theorem 1 (i)** | h_n[k]=log(\|\|w_n\|\|/\|w_n'(x_k)\|)+2 lambda; scaling with diam K | VALID |
| **Theorem 1 (ii)** (new for all z) | Lemma 3.2 outside of the discs; minimum principle for w_n/(zeta-x_l) inside | VALID |
| **Theorem 1 (iii)** (new without regularity) | \|z-x_k\|>=delta_n/n or not; (1+1/n)^{n-1}<=e; n(en/delta_n)e^H | VALID |
| dependence on tau | log(2+l+log n)<=C log(2+l)log(2+log n) | VALID |


### Section 5
| statement | what I derived again | result |
|---|---|---|
| separation | Schwarz lemma; also if x_m is not in the disc; 2/e>1/2, so delta=tau d/2 | VALID |
| Corollary 2 (i), (ii), (iii) | Proposition 4.1 with delta=tau d/2; log(20/(tau d))<=C log(e/d) | VALID |
| (5.3) | m g_K<=1 in the discs because 2 eps=delta^2/50<2d; bounded components; harmonic at infinity in O; boundary of O has dist=2d and lies outside of the discs | VALID |
| **Corollary 2 (iv)** | sign of the distributional identity; \|f_s-f_t\|<=max; integral 2 pi eps^2; \|J\|<=64r^2/delta^2; all r>=d | VALID |
| Corollary 3 | (2d)^b=1/(An); d<=1/2; log(2+log n)<=C loglog n for n>=3 | VALID |


### Section 6
| statement | what I derived again | result |
|---|---|---|
| **Theorem 4(a)** (new proof) | h_t[i] with M_t, q_i=Q(x_i); only h_t[t]<=l, h_t[i]>=0 for i>=t, c_t>=0 and Lemma 2.3(c) are used; also for finite K with at least 2 points; similarity | VALID |
| **Corollary 5** (new) | separation 2 tau d e^{-1-omega}; both cases for \|z-x_k\|; x_0 arbitrary with tau'=min(tau,e^{-omega}) | VALID |
| Lemma 6.1 | Q>=0 by t=0; s<t, s=t, s>t at y_t | VALID |
| Lemma 6.2 | digits of l<p; e_{2^{i_b}}^{2^{i_a}}=1 or -1; product (rho^m-1)/(m(rho-1)); m-q>=2^{s-sigma(q)} | VALID |
| **Proposition 6.3** | s'=0; start inside a circle; both on one circle; t=n | VALID |
| **Theorem 4(b)** | m(r_i/r_{i'}-1)>=2; distances 1/2, R/2, 2R/m>1/4; 4R^2<n<=9R^2; quotient (R/2)2^R, after the dilation 2^{R-1} | VALID |
| **Theorem 4(c)** | K_o compact, connected, complement connected, no interior; length; gaps 4^{-(2p-i)}<2^{-p}; 4*2^{-5p}>=n^{-5}; 2^{p^2-4p}>=2^{p^2/2} for p>=8; n<=4^p | VALID |
| **Corollary 6(a)** | (6.1) for the minimal g_t; diam K<=2D; q+1<=(2D/Delta+1)^2 | VALID |
| Corollary 6(b), (c) | D/Delta=4R, (R-1)log 2; (p^2-2p)log 2 and (3p-2)log 2 | VALID |
| Remark 6.4 | max=e^{g_q}, Q(y_0)=0 | VALID |
| 1.3: \|L_{k,n}(x)\|<=I_tau, I_tau<=tau^{-1}(2/tau)^{q-1} in the plane | own induction: with the last point z either 2 A(z) or (2/tau)I(y_0..y_q) | VALID |


### Own numerical tests (programs ident.py, examples.py)
- Lemma 2.3(a), (b), both identities of Proposition 3.1: error 0 up to 9 and more digits for random separated points (n=1, 2, 12, 30, 40; delta down to 1e-3; arbitrary M_t, q_i) and for tau-Leja sequences (tau=1, 0.3; n=60) of a segment, a circle, a Cantor dust and the countable set {0} and 1/m^2 (delta about 1e-6). Always pi>=0, 0<=c_s<=2 lambda, 1.35<=lambda_s/lambda<=3.98, sum p_t<=0.56*2 sqrt(n-j); (3.7), Lemma 3.2 with room.
- Lemma 6.2 for p<256 and 20000 random cases; Theorem 4(b), R=2, 3, 5, 8 and 4(c), p=3,...,6: (6.1) with equality in the worst case (slack 1e-12), the maxima e^{g_t} are attained at y_t, the loss is exactly (R/2)2^R and r_0 2^{p^2}, the points lie in K_o.
- I_tau by brute force over all chains (q=8) and by the recursion of Corollary 6(a): equal. Corollary 6(b): log I_1=2.72, 4.39, 7.76 for R=2, 3, 5, larger than (R-1)log 2.
- The two programs of the paper give exactly the stored outputs.


### Sources, compared with the original
| quote | source | result |
|---|---|---|
| [AN]: theorem on the line, Key Lemma, \|L_{k,n}(x)\|<=I_tau, I_tau<=tau^{-1}(2/tau)^{q-1}, separation lemma | arXiv:2111.04607v1, Sections 2, 3, 5 | quoted correctly; the switching rule "switch if \|x_j\|<\|X_j\|" works in the plane |
| [Po, Theorem 1.1], [Po, Section 3.1] | arXiv:2607.01836v2 | quoted correctly; but the average over strategies is already in [AN, Section 5] (issue 3) |
| [NJ, Section 3] | arXiv:1404.5663, Section 3.1, after Theorem 3.2 | quoted correctly |
| [JWZ] | arXiv:1606.07093, Theorem 2.1, w=exp(-\|x\|^alpha), alpha>1 | quoted correctly |
| [Ch], [CP] | arXiv:1503.01731v2, Theorem 2.2 (with reference to [CP]) | contains also the case \|zeta\|=1 of Lemma 6.2(b) (issue 2) |
| [PS, Theorem 4, Corollary 5, Sections 2.2, 8] | paper/leja-planar-sets | quoted correctly |
| [PC]: failure of the Key Lemma, log I_1>=c log^2(D/Delta) | paper/leja-complex, Theorem 8.8 | right; the configuration of Section 6.3 is the one there (issue 1) |
| [PX], [PG], [PD] | the companion papers | quoted correctly |
| [TT], [To] | through [Po, Introduction] | consistent; originals not opened |


## Part 2. Issues
No fatal issue, no major issue: every statement and every proof of the paper is correct as printed. The replacements were applied to a copy (`fixes.py`): every old text occurs once; 15 pages, no warning, no bad box.

**1. MINOR (credit).** Section 1.4, line 192. The configuration of Section 6.3 (centre 0, bit-reversed roots of unity on concentric circles, from the inside to the outside) is the one of [PC, Section 8, Theorem 8.8], there with radii 3^{k-L}. The paper cites [PC] only for the result. Old:
```latex
The examples in Theorem~\ref{t:w} consist of points on concentric circles, which are visited from the inside to the outside.
```
new:
```latex
The examples in Theorem~\ref{t:w} consist of points on concentric circles, which are visited from the inside to the outside. A configuration of this kind, with radii whose quotient is $3$, was used in \cite[Section~8]{PC} to show that the Key Lemma fails in the plane.
```
**2. MINOR (credit).** Section 6.3, line 629. [Ch, Theorem 2.2] has also the maximum on the circle, that is, the case |zeta|=1 of Lemma 6.2(b). Old:
```latex
and part (a) of the next lemma is known \cite{CP,Ch}.
```
new:
```latex
and part (a) of the next lemma and the case $\abs\zeta=1$ of part (b) are known, see \cite{CP} and \cite[Theorem~2.2]{Ch}.
```
**3. MINOR (credit).** Section 1.4, line 184. Averages over a family of choices of the reference points ("multiplicative average") are already in [AN, Section 5]; Pouchol calls his Section 3.1 a probabilistic reformulation of this argument. Old:
```latex
(On the line, random reference points and the expected cost of a node were introduced by Pouchol \cite[Section~3.1]{Po}.
```
new:
```latex
(On the line, an average over many choices of the reference points is used in \cite[Section~5]{AN}; the probabilistic form, with random reference points and the expected cost of a node, is due to Pouchol \cite[Section~3.1]{Po}.
```
**4. MINOR (a companion paper is not cited).** After Corollary 5, line 161. For Q=0 the bound exp(C sqrt(n) log n) under the hypothesis (1.4) is Theorem 3 of paper/leja-plane. Old: `In the corollary the point` New:
```latex
For $Q=0$ this bound was proved in \cite[Theorem~3]{PL}, and Corollary~\ref{c:up} is better. In the corollary the point
```
New entry before `\bibitem{PG}`:
```latex
\bibitem{PL} Curated by Paata Ivanisvili, \emph{Lebesgue constants of Leja points in the plane: the disc, convex arcs and general compact sets}, preprint, 2026.
```
**5. MINOR.** Section 1.3, line 138. "The trivial bound" for weighted sequences is not explained. The argument of Section 1.2 gives an additional factor exp(max Q-min Q); one needs the Leja property at the index k. Old:
```latex
For weighted sequences the exponent $n-1$ of the trivial bound can be replaced by $C\sqrt n$, but not by a power of $\log n$.
```
new:
```latex
By \eqref{wleja} for the index $k$ we have $\abs{w_k}e^{-Q}\le\tau^{-1}\abs{w_k(x_k)}e^{-Q(x_k)}$ on $K$. So the trivial bound is true for weighted sequences, too, with the additional factor $\tau^{-1}$. Its exponent $n-1$ can be replaced by $C\sqrt n$, but not by a power of $\log n$.
```
**6. MINOR.** Abstract, line 40. The lower bound is for weights that depend on n; for one fixed weight the question is open (Section 7, question 4). Old:
```latex
For weighted Leja sequences the same identities give the exponent $C\sqrt n$, and here no exponent smaller than $c\sqrt n/\log n$ is possible.
```
new:
```latex
For weighted Leja sequences the same identities give the exponent $C\sqrt n$, with a constant that does not depend on the weight, and no exponent smaller than $c\sqrt n/\log n$ is possible for all weights.
```
**7. COSMETIC.** Lemma 4.4, proof, from line 480: the number Lambda=log_2(4 kappa^2 Y) has the letter of the Lebesgue constant. Replace `\Lambda` by `\theta` at all 11 places of this proof (theta is free there).


## Part 3. Optional improvements
1. Lemma 6.2(c), second part: shorter proof, and |zeta|>=2 is enough. By (b), |W_m(zeta)|>=rho^m-1=(rho-1)prod_{i<s}(1+rho^{2^i})>=(rho-1)2^{s-sigma(q)}|W_q(zeta)| for all rho=|zeta|>1 (also tested numerically).
2. Proposition 4.1: the proof gives the explicit bound H<=196 beta^2 lambda kappa^2 (32+4 log_2 beta+8 log_2 kappa), kappa=1+[log_2 N]; it could be stated.
3. Introduction: [AN] write that they "do not know a good substitute" for the Key Lemma in the plane; Proposition 3.1 is such a substitute. One sentence would link the paper with the source of the problem.
4. Corollary 2: say that such d exists for every n, because G(d) -> 0 for regular K.
5. Abstract: the base in Theorem 1 is e diam K/delta_n, not diam K/delta_n; "with e diam K in place of diam K" would make the sentence exact for all n>=3.
6. [PS], note in its Section 1.2 (30 December 2026) refers to the sheet; after publication it can refer to this paper.

## Part 4. Comparison with sheet N162 (problem.tex, commit 1eafa9aae)
| place | result |
|---|---|
| "The best known upper bound", theorem and idea of the proof | agrees with Theorem 1, Corollary 3 and Sections 2-4 (n>=3 and loglog n are equivalent to n>=2 and log(2+log n)) |
| result (c), last sentence | agrees with Corollary 2; "one reader so far" for the windows can be deleted: I derived it (Corollary 2(iv)) |
| "The size of I_tau in the plane, and a limit of the method", (1), (2) | agrees with Theorem 4, Corollary 6, Lemma 6.1, Remark 6.4 |
| **S1. MINOR**: "Proof, outline" of this item | it describes the older proof (text B5, which has its own two reports and which I did not check: Brownian motion; circles \|z\|=1,...,R; radii 2^{-s}), not the one of the paper named in the heading. Insert after `\emph{Proof, outline.}` in line 273 (the words occur twice on the sheet): `(This is the first proof, from \texttt{targets/leja-general-3}. The proof in the paper is shorter: it uses the chain of the theorem on the upper bound and an exact formula for $\sum_tp_t^2\lambda_t$, the circles of radii $\frac12(R+i)$, and for $K_\circ$ the circles of radii $4^{-i}$.)` |
| entry of the paper, line 371 | "draft, paper audits to come", "one reader so far": update after the two audits |

## Part 5. Formal points
Author line and pdfauthor "Curated by Paata Ivanisvili"; acknowledgment sentence exact; no names of companies or products except in it; no e-mail address; 15 pages, no undefined reference, no bad box, supplied PDF = main.tex; all 14 references cited; the md5 in STATUS.md is right.
Not opened: [TT], [To], [CT], [CP] (known to me only through [Po], [AN], [Ch]).
