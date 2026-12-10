# Blind reconstruction F2 — level 1 — statement R1 (atoms are isolated)

- **Level:** 1 (hypotheses and conclusion only; no statements of key lemmas were requested or used).
- **Role:** blind reconstructor (`ROLES.md`), clean re-run from the isolated packet `/tmp/n060_clean/`.
- **Date:** 2026-12-10.

## Files read

Only the following five files, all in `/tmp/n060_clean/`:

1. `blind_statements_F2.md`: the task (statement R1 and the list of usable black boxes).
2. `ROLES.md`: the blind-reconstructor role, the owner directive on constants, and the writing rule.
3. `AUDIT_upto_pass5.md`: the audit record up to the fifth pass.
4. `NOTE.md`: the target note as of the fifth pass.
5. `paper_v5_main.tex`: the paper, version 5. Parts consulted:
   - definitions, eq:field and (H1) (lines 99–124);
   - Theorem C (lines 152–160);
   - Theorems J and L (lines 242–268);
   - the fifth-pass statements MP, AC, R, W′, M′, V′, X′ (lines 389–436);
   - §field, with Lemmas lem:field, lem:truncated, lem:pointwise and Corollary cor:discrete (lines 596–654);
   - Lemma lem:periodic and Corollary cor:periodic, for the numerics only (lines 665–713);
   - the proof of Theorem C and Remark C(c) (lines 730–748);
   - the atom-free section, with Lemma lem:cusp, Proposition FAT (†), Proposition TH (†), Corollary AC1 (†) and Remark AFnum (lines 2020–2180);
   - the open problems, with (AC-atom) and Lemma lem:gap (lines 2181–2240);
   - numerics item (b) (line 2301).

No web search was made. Beyond the paper, the proof uses only standard measure theory and the mean value theorem: Fubini–Tonelli for σ-finite measures, dominated convergence, and continuity of a measure from above on sets of finite measure.

## Status

**R1: PROVED, with no extra hypothesis.**

In the vocabulary of `ROLES.md` the verdict is **VALID**: the independent level-1 reconstruction succeeded. The packet contains no written proof of R1 to compare with. The version-5 paper (the discussion after Problem prob:full) and the audit record both list (AC-atom), a consequence of R1, as open.

**Black boxes used:**
- Lemma lem:pointwise, which gives \(W_\nu=c\) \(\nu\)-a.e.;
- the definition eq:field, together with the absolute convergence of its integral at admissible points (§field of the paper).

The admissibility of atoms is re-derived from (H1) in Step 1. Nothing else from the paper is used. In particular, the proof does not use Theorem X′, anything marked (†), Proposition TH, Lemma lem:cusp, Theorems MP/AC/R/T, or the translation and reflection invariances. The left side is handled by a direct mirror computation.

## Proof

### Step 0. Setting and notation

- \(\beta\in(0,1)\), \(k(t)=\operatorname{sign}(t)|t|^{-\beta}\) for \(t\ne0\), and \(k(0)=0\). Hence \(k(-x)=-k(x)\) for **every** \(x\in\mathbb R\), including \(x=0\).
- \(\nu\) is a positive Radon measure on \(\mathbb R\): finite on bounded sets, hence σ-finite.
- \(\nu\) has restricted growth, \(\int(1+|t|)^{-1-\beta}\,d\nu<\infty\), satisfies (H1), and is \(k\)-reflectionless.

Lemma lem:pointwise needs restricted growth (the standing assumption of §tools of the paper) and (H1). It gives that \(\nu\)-almost every point is admissible. Since \(\nu\ne0\) (it has an atom), it also gives a constant \(c\in\mathbb R\) with \(W_\nu=c\) \(\nu\)-a.e.

Fix an atom \(p\) and put
\[
w:=\nu(\{p\})>0,\qquad U:=[p-1,p+1],\qquad U':=[p-\tfrac12,p+\tfrac12].
\]

Two measure-theoretic facts are used throughout:
- **(M1)** Fubini–Tonelli hold for \(\nu\otimes\nu\) and for \(m_1\otimes\nu\), since all these measures are σ-finite.
- **(M2)** \(\nu\otimes\nu\) is invariant under the swap \((t,\tau)\mapsto(\tau,t)\): the image of a product of σ-finite measures under the swap is again \(\nu\otimes\nu\), by uniqueness of the product measure.

### Step 1. Local integrability; the atom is admissible

By (H1) with \(I=U\),
\[
K:=\iint_{U\times U}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty .
\]

**(a) The atom is admissible.** Restricting the outer integral to \(t\in\{p\}\) gives \(w\int_U|k(p-\tau)|\,d\nu(\tau)\le K\). Hence \(\int_{\{|\tau-p|<1\}}|k(p-\tau)|\,d\nu(\tau)\le K/w<\infty\), so \(p\) is admissible.

**How \(W_\nu\) is defined at the atom.** \(W_\nu(p)\) is given by eq:field. In that integral the point \(\tau=p\) contributes \(w\,[k(0)-k(-p)\mathbf 1_{\{|p|>1\}}]=-w\,k(-p)\mathbf 1_{\{|p|>1\}}\). The self-interaction is excluded by \(k(0)=0\), and only the renormalising term, which does not depend on the evaluation point, remains. The proof below never evaluates \(W_\nu\) at \(p\). It uses only the integrability of \(q\mapsto k(q-p)\) on \(U\), which is a special case of (b).

**(b) Fubini is available on rectangles inside \(U\times U\).** The function \((q,\tau)\mapsto k(q-\tau)\) is \(\nu\otimes\nu\)-integrable on \(U\times U\), hence on every rectangle \(B\times E\) with Borel \(B,E\subset U\). Fubini's theorem therefore applies on each such rectangle. Moreover, \(\int_U|k(q-\tau)|\,d\nu(\tau)<\infty\) for \(\nu\)-a.e. \(q\in U\).

### Step 2. Splitting off the far field

For \(q\in U'\) put
\[
F(q):=\int_{\mathbb R\setminus U}\Bigl[k(q-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}\Bigr]d\nu(\tau)\;-\;\int_U k(-\tau)\mathbf 1_{\{|\tau|>1\}}\,d\nu(\tau).
\]

**Claim 2.1.** Both integrals converge absolutely, \(F\) is continuous on \(U'\), and \(C_F:=\sup_{U'}|F|<\infty\).

*Proof.*
- **Second integral.** The integrand is bounded by \(1\), and \(\nu(U)<\infty\). This integral does not depend on \(q\).
- **First integral, near part.** Let \(\rho:=|p|+1\), so that \(|q|<\rho\) for \(q\in U'\). For \(\tau\notin U\) and \(q\in U'\) we have \(|q-\tau|\ge\frac12\). Hence \(|k(q-\tau)|\le2^\beta\), and also \(|k(-\tau)\mathbf 1_{\{|\tau|>1\}}|\le1\).
- **First integral, far part.** Let \(|\tau|>2\rho+2\). Then \(|\tau|>2|q|+2\), so the segment from \(-\tau\) to \(q-\tau\) consists of points of modulus at least \(|\tau|-|q|\ge|\tau|/2\) and does not contain \(0\). Also \(\mathbf 1_{\{|\tau|>1\}}=1\). Since \(|k'(x)|=\beta|x|^{-1-\beta}\) for \(x\ne0\), the mean value theorem gives
  \[
  |k(q-\tau)-k(-\tau)|\le\beta|q|\,(|\tau|/2)^{-1-\beta}\le4^{1+\beta}\beta\rho\,(1+|\tau|)^{-1-\beta}.
  \]
  The last step uses \(|\tau|\ge(1+|\tau|)/2\) for \(|\tau|\ge1\).
- **Domination.** For every \(q\in U'\), the integrand of the first integral is therefore dominated by
  \[
  G(\tau):=(2^\beta+1)\mathbf 1_{\{|\tau|\le2\rho+2\}}+4^{1+\beta}\beta\rho\,(1+|\tau|)^{-1-\beta}.
  \]
  \(G\) is \(\nu\)-integrable by local finiteness and restricted growth.
- **Continuity and bound.** For fixed \(\tau\notin U\), the integrand is continuous in \(q\in U'\), because \(q-\tau\ne0\). Dominated convergence gives the continuity of \(F\) on \(U'\), and \(|F|\le\int G\,d\nu+\nu(U)\). ∎

**Claim 2.2.** For every admissible \(q\in U'\), \(\int_U|k(q-\tau)|\,d\nu(\tau)<\infty\) and
\[
W_\nu(q)=\int_U k(q-\tau)\,d\nu(\tau)+F(q).
\]

*Proof.*
- **Integrability of \(k(q-\cdot)\) on \(U\).** On \(\{|\tau-q|<1\}\) this is admissibility. On \(U\setminus\{|\tau-q|<1\}\) we have \(|k(q-\tau)|\le1\), and \(\nu(U)<\infty\).
- **The splitting.** The integrand of eq:field is \(\nu\)-integrable on \(\mathbb R\) (§field). So its integral is the sum of the integrals over \(U\) and over \(\mathbb R\setminus U\). On \(U\), the integrand is the difference of the two integrable functions \(k(q-\cdot)\) and \(k(-\cdot)\mathbf 1_{\{|\cdot|>1\}}\). ∎

**Consequence.** Put \(C_1:=C_F+|c|\). Then for \(\nu\)-a.e. \(q\in U'\), namely every admissible \(q\in U'\) with \(W_\nu(q)=c\),
\[
\int_U k(q-\tau)\,d\nu(\tau)=c-F(q),\qquad |c-F(q)|\le C_1. \tag{2.3}
\]
The constant \(C_1\) depends only on \(\beta\), \(\nu\) and \(p\).

### Step 3. Reduction to one side

We prove two facts:
- there is \(\varepsilon_+>0\) with \(\nu((p,p+\varepsilon_+))=0\) (Steps 4–6);
- there is \(\varepsilon_->0\) with \(\nu((p-\varepsilon_-,p))=0\) (Step 7).

Then \(\varepsilon:=\min(\varepsilon_+,\varepsilon_-)\) satisfies \(\nu((p-\varepsilon,p+\varepsilon)\setminus\{p\})=0\), which is R1 at \(p\). The two sides are excluded independently. The argument therefore covers accumulation of \(\operatorname{supp}\nu\) at \(p\) from the right only, from the left only, and from both sides.

Suppose, for contradiction, that \(\nu((p,p+\varepsilon))>0\) for every \(\varepsilon>0\). Then
\[
m(r):=\nu((p,p+r])>0\qquad\text{for every }r>0 .
\]

### Step 4. Force balance on a block, and the cut inequality

Fix \(r\in(0,\frac12]\) and put
\[
B:=(p,p+r]\subset U',\qquad E:=(p+r,p+1],\qquad L_-:=[p-1,p).
\]
Then \(U\) is the disjoint union of \(L_-\), \(\{p\}\), \(B\) and \(E\).

Integrate (2.3) over \(B\) against \(\nu\).
- **Right side.** It gives \(\int_B(c-F)\,d\nu\). This is finite, because \(|c-F|\le C_1\) on \(B\) and \(\nu(B)=m(r)<\infty\). The exceptional \(\nu\)-null set does not matter.
- **Left side.** By Step 1(b), it equals \(\iint_{B\times U}k(q-\tau)\,d(\nu\otimes\nu)(q,\tau)\). This is the sum of the following four absolutely convergent pieces.

**(4a) The piece \(B\times B\) vanishes.** By (M2) and \(k(-x)=-k(x)\) for all \(x\),
\[
I_{BB}:=\iint_{B\times B}k(q-\tau)=\iint_{B\times B}k(\tau-q)=-I_{BB},
\]
so \(I_{BB}=0\). If \(B\) contains atoms, the diagonal of \(B\times B\) has positive \(\nu\otimes\nu\)-measure. There the integrand is \(k(0)=0\), which is consistent with antisymmetry; this is the convention of eq:field. These are the internal forces of the block, cancelling by Newton's third law.

**(4b) The piece \(B\times\{p\}\).**
\[
A(r):=w\int_B k(q-p)\,d\nu(q)=w\int_B(q-p)^{-\beta}\,d\nu(q)\ \ge\ w\,r^{-\beta}\,m(r),
\]
since \(0<q-p\le r\) on \(B\).

**(4c) The piece \(B\times L_-\).** Here \(q-\tau>0\), so this piece equals \(L(r):=\iint_{B\times L_-}(q-\tau)^{-\beta}\ \ge0\).

**(4d) The piece \(B\times E\).** Here \(q-\tau<0\), so this piece equals \(-X(r)\), where
\[
X(r):=\iint_{B\times E}(\tau-q)^{-\beta}\,d\nu(q)\,d\nu(\tau)\in[0,\infty).
\]

Therefore \(A(r)+L(r)-X(r)=\int_B(c-F)\,d\nu\), that is,
\[
X(r)=A(r)+L(r)+\int_B(F-c)\,d\nu\ \ge\ \bigl(w\,r^{-\beta}-C_1\bigr)\,m(r). \tag{4.1}
\]

For \(q\in B\) and \(\tau\in E\) we have \(\tau-q\ge\tau-p-r>0\), hence \((\tau-q)^{-\beta}\le(\tau-p-r)^{-\beta}\). By Tonelli,
\[
X(r)\le m(r)\,R(r),\qquad R(r):=\int_E(\tau-p-r)^{-\beta}\,d\nu(\tau)\in[0,\infty]. \tag{4.2}
\]
\(R(r)\) is the field, at the cut point \(p+r\), of the mass of \(U\) beyond the cut. By the contradiction hypothesis \(m(r)>0\), so (4.1) and (4.2) give
\[
R(r)\ \ge\ w\,r^{-\beta}-C_1\qquad\text{for every }r\in(0,\tfrac12]. \tag{4.3}
\]
This is the only division by a mass of \(\nu\) in the proof. If \(R(r)=\infty\), (4.3) is trivial. The right side of (4.3) contains no mass of \(\nu\).

### Step 5. Averaging over the position of the cut

Let \(s\in(0,\frac14]\), so that \([s,2s]\subset(0,\frac12]\). The function \((r,\tau)\mapsto\mathbf 1_{\{p+r<\tau\le p+1\}}(\tau-p-r)^{-\beta}\) is nonnegative and Borel on \([s,2s]\times\mathbb R\). By Tonelli, \(r\mapsto R(r)\) is Borel and
\[
\int_s^{2s}R(r)\,dr=\int_{(p+s,\,p+1]}J(\tau-p)\,d\nu(\tau),\qquad J(u):=\int_s^{\min(2s,u)}(u-r)^{-\beta}\,dr\quad(u>s).
\]
(Points \(\tau\) with \(\tau-p\le s\) contribute nothing.) We bound \(J\) in two ranges:
- **\(s<u\le3s\).** With \(x=u-r\),
  \[
  J(u)=\int_{\max(u-2s,0)}^{u-s}x^{-\beta}\,dx\le\frac{(u-s)^{1-\beta}}{1-\beta}\le\frac{(2s)^{1-\beta}}{1-\beta}.
  \]
- **\(u>3s\).** For \(r\le2s\) we have \(u-r\ge u-2s\ge u/3\), so \(J(u)\le 3^\beta s\,u^{-\beta}\).

Hence
\[
\int_s^{2s}R(r)\,dr\ \le\ \frac{2^{1-\beta}}{1-\beta}\,s^{1-\beta}\,\nu\bigl((p+s,p+3s]\bigr)+3^\beta s\int_{(p+3s,\,p+1]}(\tau-p)^{-\beta}\,d\nu(\tau). \tag{5.1}
\]
On the other hand, integrate (4.3) over \([s,2s]\). Both sides are Borel in \(r\), and the right side is integrable there. This gives
\[
\int_s^{2s}R(r)\,dr\ \ge\ \frac{2^{1-\beta}-1}{1-\beta}\,w\,s^{1-\beta}-C_1 s. \tag{5.2}
\]
Divide (5.1) and (5.2) by \(s^{1-\beta}>0\):
\[
\frac{2^{1-\beta}-1}{1-\beta}\,w\ \le\ C_1 s^\beta+\frac{2^{1-\beta}}{1-\beta}\,\nu\bigl((p+s,p+3s]\bigr)+3^\beta\,\Psi(s), \tag{5.3}
\]
where
\[
\Psi(s):=\int_{(p,\,p+1]}\mathbf 1_{\{\tau-p>3s\}}\Bigl(\frac{s}{\tau-p}\Bigr)^{\beta}d\nu(\tau).
\]
The constants \((2^{1-\beta}-1)/(1-\beta)\), \(2^{1-\beta}/(1-\beta)\) and \(3^\beta\) depend only on \(\beta\). The constant \(C_1\) depends only on \(\beta\), \(\nu\) and \(p\). None of them depends on \(r\) or \(s\).

### Step 6. Contradiction

Let \(s\downarrow0\) in (5.3). The three terms on the right tend to \(0\):
- \(C_1s^\beta\to0\).
- \(\nu((p+s,p+3s])\le\nu((p,p+3s])\to0\), by continuity from above: the sets \((p,p+3s]\) decrease to \(\emptyset\), and \(\nu((p,p+1])<\infty\).
- \(\Psi(s)\to0\), by dominated convergence. The integrand is at most \(3^{-\beta}\le1\) on \((p,p+1]\), a set of finite \(\nu\)-measure, and it tends to \(0\) at every \(\tau\in(p,p+1]\).

The left side of (5.3) is a fixed positive number, since \(w>0\) and \(2^{1-\beta}>1\). This is a contradiction. Hence \(\nu((p,p+\varepsilon_+))=0\) for some \(\varepsilon_+>0\).

### Step 7. The left side

Suppose that \(m'(r):=\nu([p-r,p))>0\) for every \(r>0\). For \(r\in(0,\frac12]\) put
\[
B':=[p-r,p),\qquad E':=[p-1,p-r),\qquad L_+:=(p,p+1].
\]
Integrate (2.3) over \(B'\) against \(\nu\), and split \(B'\times U\) as in Step 4:
- \(B'\times B'\) gives \(0\).
- \(B'\times\{p\}\) gives \(-A'(r)\), where \(A'(r):=w\int_{B'}(p-q)^{-\beta}\,d\nu(q)\ge w\,r^{-\beta}m'(r)\).
- \(B'\times L_+\) gives \(-L'(r)\le0\).
- \(B'\times E'\) gives \(+X'(r)\), where \(X'(r):=\iint_{B'\times E'}(q-\tau)^{-\beta}\).

Hence
\[
X'(r)=A'(r)+L'(r)-\int_{B'}(F-c)\,d\nu\ \ge\ \bigl(w\,r^{-\beta}-C_1\bigr)\,m'(r).
\]
Moreover \(X'(r)\le m'(r)R'(r)\) with \(R'(r):=\int_{E'}(p-r-\tau)^{-\beta}\,d\nu(\tau)\), because \(q-\tau\ge p-r-\tau>0\) for \(q\in B'\), \(\tau\in E'\). Steps 5 and 6 then apply verbatim, with \(\tau-p\) replaced by \(p-\tau\) and \((p+s,p+3s]\) by \([p-3s,p-s)\). They give \(\varepsilon_->0\) with \(\nu((p-\varepsilon_-,p))=0\).

Alternatively, apply Steps 4–6 to the reflected measure \(\check\nu(S)=\nu(-S)\) at its atom \(-p\). Restricted growth and (H1) are invariant under reflection. Since \(k\) is odd and the cut-off set \(\{|\tau|>1\}\) is symmetric, eq:field gives \(W_{\check\nu}(t)=-W_\nu(-t)\), so \(W_{\check\nu}=-c\) \(\check\nu\)-a.e.

### Conclusion

With \(\varepsilon:=\min(\varepsilon_+,\varepsilon_-)>0\) we get \(\nu((p-\varepsilon,p+\varepsilon)\setminus\{p\})=0\). Since \(p\) was an arbitrary atom, every atom of \(\nu\) is an isolated point of \(\operatorname{supp}\nu\). ∎

## The five points to watch

**(i) The atom is admissible, and \(W_\nu\) there.** Admissibility follows from (H1) alone (Step 1(a)). \(W_\nu(p)\) is given by eq:field, in which the self-term \(w\,k(0)\) vanishes and only the renormalising term \(-w\,k(-p)\mathbf 1_{\{|p|>1\}}\) remains. The proof never evaluates \(W_\nu\) at \(p\): the blocks \(B\) and \(B'\) exclude \(p\), and only the integrability of \(q\mapsto k(q-p)\) on \(U\) is used. Since \(\nu(\{p\})>0\), the a.e. identity \(W_\nu=c\) does hold at \(p\) itself, but this is not needed.

**(ii) \(W_\nu=c\) holds only \(\nu\)-a.e.** The identity (2.3) is used only after integration against \(\nu\) over \(B\) or \(B'\). No pointwise value of \(W_\nu\) is used, and nothing is claimed Lebesgue-a.e.

**(iii) One-sided accumulation.** By Step 3, the right and left sides are excluded separately. No two-sided information is used, such as Theorem R(c), which concerns atoms in the interior of the support.

**(iv) Division by a mass.** The proof divides only by \(m(r)\), respectively \(m'(r)\), in (4.3). These are positive for every \(r>0\) under the contradiction hypothesis. The only other division is by \(s^{1-\beta}>0\). Nothing is divided by \(\nu((p+s,p+3s])\) or any other mass. In the quantitative form of Remark 3 the division needs only \(m(s)>0\), because \(m\) is nondecreasing.

**(v) Uniformity of constants.** \(C_F\) and \(C_1\) are suprema over the fixed interval \(U'\), which contains \(B\) for every \(r\le\frac12\), so they are fixed once \(p\) is fixed. The numerical constants in (5.1)–(5.3) depend only on \(\beta\). Nothing depends on \(r\) or \(s\). No uniformity in \(p\) is needed or claimed.

## Remarks

**1. Where the hypotheses enter.**
- **(H1):** Lemma lem:pointwise; the admissibility of \(p\); and the absolute integrability of \(k(q-\tau)\) on \(B\times U\). The last justifies Fubini, the cancellation (4a), and the finiteness of \(A\), \(L\) and \(X\).
- **Restricted growth:** the definition of \(W_\nu\) and the bound on \(F\).
- **\(k(0)=0\):** antisymmetry on the diagonal in (4a) when \(B\) contains atoms.
- **\(\beta<1\):** the integrability of \((u-r)^{-\beta}\) in the cut position \(r\) (Step 5), and \(2^{1-\beta}>1\).
- **\(\beta>0\):** the repulsion \(w\,r^{-\beta}\) of the atom is unbounded as \(r\to0\).
- **Not used:** any lower mass bound, any condition on the closure \(\bar A\) of the atoms, absolute continuity, or any structure of \(\nu\) near \(p\). Other atoms, singular continuous mass, and atoms accumulating at \(p\) are all allowed in the argument.

**2. The mechanism.** \(W_\nu(q)\) is the force on a test particle at \(q\) for the repulsive pair potential \(-|x-y|^{1-\beta}\). Integrating \(W_\nu=c\) over the block \(B=(p,p+r]\) is a force balance in which the internal forces of the block cancel ((4a), Newton's third law). The balance has four contributions:
- the atom pushes the block away with total force at least \(w\,r^{-\beta}m(r)\);
- the mass to the left of \(p\) pushes in the same direction;
- the far field and the constant \(c\) contribute at most \(C_1m(r)\);
- so the mass beyond the cut must push back with total force at least \((w\,r^{-\beta}-C_1)\,m(r)\).

That return force is at most \(m(r)R(r)\), where \(R(r)\) is the field of the mass beyond the cut, evaluated at the cut point. Dividing by \(m(r)\) gives the mass-free cut inequality (4.3). Averaged over the position of the cut, the field of the mass beyond the cut is \(o(s^{-\beta})\), because the singularity \((u-r)^{-\beta}\) is integrable in \(r\). Roughly: balancing the atom at every scale \(s\) would require mass comparable to \(w\) within distance \(3s\) of \(p\), which is impossible as \(s\to0\). The paper remarks, after (AC-atom), that a proof has to use more of the reflectionless condition than the maximum principle. The argument above uses the equation \(W_\nu=c\) integrated over one-sided blocks adjacent to the atom.

**3. Quantitative form.** Since \(m\) is nondecreasing, the proof gives the following for every atom \(p\).
- For every \(s\in(0,\frac14]\) with \(\nu((p,p+s])>0\), inequality (5.3) holds.
- Equivalently, \(\nu((p,p+s])=0\) for every \(s\in(0,\frac14]\) with
  \[
  C_1s^\beta+\frac{2^{1-\beta}}{1-\beta}\,\nu((p+s,p+3s])+3^\beta\Psi(s)<\frac{2^{1-\beta}-1}{1-\beta}\,w .
  \]
  The left side tends to \(0\) as \(s\to0\). The same holds on the left of \(p\).
- The cut inequality (4.3) holds at every \(r\in(0,\frac12]\) with \(m(r)>0\).
- The window \([p-1,p+1]\) may be replaced by \([p-D,p+D]\) for any \(D>0\), with blocks up to \(D/2\), averaging for \(s\le D/4\), and \(C_1\) depending on \(D\).

As the owner directive asks, no explicit constants are pursued.

**4. Relation to the packet.** Proposition TH (†, one pass, not used here) concludes only that the one-sided mass next to an atom is \(O(s^a)\) for every \(a>0\). Its proof integrates the same kind of block identity (its inequality eq:THone). It then averages over the cut position \(r\in[s,2s]\) without first dividing by \(m(r)\). That leaves products of masses on both sides and yields only \(m(s)\le\varepsilon(s)m(2s)\).

The proof above differs in two ways:
- it bounds the return force by \(m(r)\) times the field at the cut point, using \((\tau-q)^{-\beta}\le(\tau-p-r)^{-\beta}\);
- it divides by \(m(r)\) **before** averaging.

The averaged field at the cut is then compared with \(w\,s^{-\beta}\) directly, and no mass of the block remains.

**5. Consequences, through verified black boxes only.** All of these are under (H1).
- **(AC-atom) holds.** An atom in the interior of \(\operatorname{supp}\nu\) would be a limit of \(\operatorname{supp}\nu\) from both sides, which R1 excludes.
- **Problem prob:full has a positive answer under (H1).** If \(\operatorname{supp}\nu=\mathbb R\), then \(\nu\) has no atoms. So \(\bar A=\emptyset\) is Lebesgue-null, and Corollary M′ gives \(\nu=b\,m_1\) with \(b>0\). Corollary W′ gives the same, since \(\nu\) is then non-atomic.
- **Theorem V′ applies whenever \(\operatorname{supp}\nu=[0,\infty)\).** There is no atom in \((0,\infty)\); indeed there is none at \(0\) either, since \(0\) would be a limit of the support from the right. So \(\nu=b\,t_+^{\beta/2}\,dt\), and the half-line classification holds under (H1) alone.
- **Theorem AC applies to every open interval \(J\subset\operatorname{supp}\nu\),** because such a \(J\) contains no atom. So \(W_\nu=c\) Lebesgue-a.e. on \(J\), and \(\nu|_J=\rho\,dt\) with \(\rho\) continuous and positive. By Theorem R(d), \(W_\nu\) is Lebesgue-a.e. constant on every open interval contained in \(\operatorname{supp}\nu\). This is the statement the paper records as missing in the fourth version.
- **Some statements become vacuous:** Theorem R(c) and the second sentence of Corollary M′.
- **Not claimed:** the further consequences that the paper draws from (AC-atom) through Theorem X′, which is one-pass.

**6. Consistency with the paper's examples.**
- **Theorem J:** the atom \(-1\) is at distance \(1\) from the rest of the support, the half-line \([0,\infty)\).
- **Theorem L** (\(\kappa\in(\beta,1+\beta)\), where (H1) holds since \(\kappa>\beta/2\)): every atom \(\lambda^{-j}\) is isolated, but the atoms accumulate at the non-atom \(0\) with gaps shrinking like \(\lambda^{-j}\). So R1 cannot be strengthened to a gap bound that is uniform over the atoms, nor to the closedness of the set of atoms.
- **Discrete examples (Theorems C and D, Corollary cor:discrete):** trivially consistent.
- **Remark AFnum(a):** the heavy atom keeps light mass at a distance bounded below as \(N\to\infty\), which agrees with the mechanism of Remark 2.

**7. An alternative in a special case (not used).** Suppose some interval \((p,p+\delta)\) contains no atom while \(p\) is a limit of the support from the right. Theorem MP, applied to \(I=(p,p+\delta)\), gives \(V(y_n)=\max_{\bar I}V\) at support points \(y_n\downarrow p\). By the continuity of \(V\), this forces \(\max_{\bar I}V=V(p)\). But Lemma lem:cusp gives \(V(y_n)>V(p)\) for large \(n\), a contradiction. Lemma lem:cusp is not on the list of usable black boxes, although the paper records it as confirmed by both fifth-pass checks. The main proof needs no case distinction, and it covers the hard case of atoms accumulating at \(p\), where Theorem MP does not apply.

## Numerics (evidence only)

**Files.**
- Code: `/tmp/n060_clean/out/code_blind_F2/check_block_balance.py`.
- Output: `/tmp/n060_clean/out/code_blind_F2/check_block_balance.out`.

**Run.** Python 3.12.3, numpy 2.5.5, mpmath 1.3.0, with one thread: every thread-count environment variable of the numerical libraries was set to 1. The wall time was 24 s.

**What the numerics test.** Every configuration is a locally finite discrete \(k\)-reflectionless measure, so (H1) holds and R1 is trivially true. The substantive check is the exact block identity (4.1), with nonzero \(c\) in several cases. The cut inequality (4.3) and the averaged inequality (5.3) can only be checked at cuts where the block contains atoms, so they test signs and constants, not R1 itself.

**Configurations.** All are 3-periodic.
1. Theorem C, \(\nu=\sum_m(a\delta_{3m}+b\delta_{3m+1+\delta}+b\delta_{3m+2-\delta})\) with \(a=-A_2(\delta)\) and \(b=A_1(\delta)\), for \((\beta,\delta)=(0.3,0.25),(0.5,-0.1),(0.7,0.4),(0.8,0.25)\). These measures are symmetric, so \(c=0\).
2. Theorem C translated by \(t_0\), for \((\beta,\delta,t_0)=(0.5,0.25,0.37)\) and \((0.8,-0.2,-0.61)\). Here the field changes by a constant, so \(c\ne0\).
3. Three distinct weights \((1,1.1,0.95)\), solved from the equations of Corollary cor:periodic by a multidimensional Newton iteration, for \(\beta=0.3\) and \(0.7\).

**Checks, for every atom class taken as \(p\).** The window is \(U=[p-D,p+D]\) with \(D=6.5\) instead of the proof's \(1\), so that blocks contain several atoms.
- **(1) The field is equal at all atoms.** It is computed in two ways: directly from eq:field, by truncated lattice sums with \(2\cdot10^4\) periods on each side plus an Euler–Maclaurin tail; and with the Hurwitz-zeta kernel \(\Phi_3\) of Lemma lem:periodic. The common value is \(c\).
- **(2) Identity (4.1),** \(X=A+L+\sum_{q\in B}w_q(F(q)-c)\), and its mirror from Step 7. Both are checked at every cut of a 2001-point grid of \((0,D/2]\) where the block is nonempty, on each side.
- **(3) Cut inequality (4.3),** with \(C_1=\sup_{|q-p|\le D/2}|F(q)-c|\) taken over a 261-point grid.
- **(4) Averaged inequality (5.3),** for 200 values of \(s\) between the first atom to the right of \(p\) and \(D/4\).

**Results.** The third column is the spread of the field values at the atoms, computed by direct sums and by the Hurwitz kernel. The margins of (4.3) and (5.3) must be \(\ge0\).

| configuration | \(c\) | field spread at atoms (direct / Hurwitz) | max residual of (4.1) | min margin of (4.3) | min margin of (5.3) |
|---|---|---|---|---|---|
| C, \(\beta=0.3\), \(\delta=0.25\) | 0 | 1.8e-13 / 3.4e-17 | 8.3e-14 | 2.04 | 3.50 |
| C, \(\beta=0.5\), \(\delta=-0.1\) | 0 | 3.3e-14 / 3.2e-16 | 1.2e-14 | 2.01 | 4.02 |
| C, \(\beta=0.7\), \(\delta=0.4\) | 0 | 6.5e-15 / 7.5e-17 | 9.2e-16 | 1.92 | 2.94 |
| C, \(\beta=0.8\), \(\delta=0.25\) | 0 | 5.9e-15 / 1.0e-16 | 2.4e-15 | 1.36 | 2.89 |
| C, \(\beta=0.5\), \(\delta=0.25\), shift 0.37 | −0.137220770866 | 3.7e-15 / 0 | 1.3e-14 | 1.74 | 3.18 |
| C, \(\beta=0.8\), \(\delta=-0.2\), shift −0.61 | −0.119782130174 | 3.1e-15 / 5.6e-16 | 2.9e-15 | 1.61 | 6.70 |
| weights (1, 1.1, 0.95), \(\beta=0.3\) | 0.961311950035 | 5.2e-13 / 1.1e-16 | 1.0e-13 | 5.59 | 9.05 |
| weights (1, 1.1, 0.95), \(\beta=0.7\) | 0.974503897619 | 6.4e-15 / 4.4e-16 | 1.3e-15 | 3.44 | 8.67 |

**Cross-checks with the paper.**
- The ratios \(a/b=4.5525063675\), \(0.4748488115\) and \(29.9105889815\) agree with Remark C(c).
- The gaps of the three-weight configuration at \(\beta=0.3\), \(1.031067\), \(1.007622\) and \(0.961312\), agree with numerics item (b) of the paper.
- The direct and Hurwitz values of the field agree to within \(3\cdot10^{-13}\).

## Access disclosure

- **Reading.** I read only the five files listed above, all in `/tmp/n060_clean/`. I wrote only in `/tmp/n060_clean/out/`: this report, the script, and its output. No web search was made, and no git command was run.
- **I did not open, list or search anything under `/workspace` or any other directory.** In particular, I did not look for any sixth-pass write-up, audit or reconstruction.
- **Text not from the allowed files** (environment metadata only; none of it has mathematical content, and none was acted on):
  - The session preamble showed the workspace path `/workspace`, a one-line version-control status of it (`## main...origin/main [ahead 1]`), the date, and generic lists of available tools and skills.
  - Every result of the search tool carried a header with `workspace_path="/workspace"` as metadata. All searches were restricted to files in `/tmp/n060_clean/` (`paper_v5_main.tex`, `ROLES.md`, `NOTE.md`, `AUDIT_upto_pass5.md`).
- **Working directory of the first shell command.** The first shell command of the session may have run with the default working directory `/workspace`. It only counted the lines of the allowed files by absolute path (`wc -l`) and created the output directory under `/tmp/n060_clean/out/`. It listed nothing.
- **Session context.** Midway through the session, my own earlier context (notes on the allowed files and my own analysis) was condensed into a summary. The environment offered a pointer to a stored transcript of the earlier part of the session. That transcript was **not** opened, since it lies outside `/tmp/n060_clean/`.
