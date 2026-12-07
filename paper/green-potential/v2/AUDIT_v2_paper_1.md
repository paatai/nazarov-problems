# Paper audit 1 of version 2 — `paper/green-potential/v2/main.tex`

Auditor: paper auditor 1 of 2 (independent referee). Audit started 2026-12-07 12:31 UTC.

- File audited: `v2/main.tex`, md5 bfa0f930d2ac55669db1fbe68071caaf (1350 lines);
  `v2/main.pdf`, md5 bfa569d3a79c32b423d45a05aa0e291c (27 pp.).
- Version 1 (FINAL) checked unchanged: `../main.tex` a4c64725207ee0f67f8387c6a9cbc71e, `../main.pdf`
  69db8f08bf549512e0018b2c69854ac8, `../STATUS.md` e317931967b4c7d8e93d1de4fd20b0cf.
- Sources compared: `targets/green-potential/constructor_B.md` (with fix F1), `audit_hostile_B.md`,
  `blind_reconstruction_B.md`, `AUDIT.md`, `v2/STATUS_v2.md`.
- No git write command was run; no paper file was edited. Scratch files only in `/tmp` and `v2/code_audit1/`.

(Report written incrementally; the verdict is at the end.)

---

## Duty 1. Independent derivations of the items beyond the verified list

Procedure: I read only the statements of Lemma 8.18 (l. 1220–1225), the remark after it (l. 1235), the definition
of doubling (l. 1237), Corollary 8.19 (l. 1239–1241) and the sentence after it (l. 1247), and the §9 text
(l. 1251, 1293, 1295–1299). I wrote the derivations below before reading the proofs at l. 1227–1233 and
l. 1243–1245. The comparison with the paper's proofs follows each derivation.

Notation as in the paper. For $N\ge1$ and $z\in Z_{<N}$ put $I=\Phi(T_N(J_z))=\{e^{i\tau}:\tau_1\le\tau\le\tau_2\}$,
$h=\tau_2-\tau_1$, $I'=\{e^{i\theta}:\tau_2<\theta\le\tau_2+h\}$, so $m(I)=m(I')=h/2\pi$.

### 1.1 Lemma 8.18 — my derivation

*Facts used.* (a) On $T_N(J_z)$ the glued weight is $W=\widehat W_N=s_z/(2\eps_N)$: the copies $\widehat W_M$ live
in the pairwise disjoint $L_M$, and the $J_{z'}$, $z'\in Z_{<N}$, are pairwise disjoint (Lemma 5.? = `lem:stageN`(a)).
So $w=s_z/(2\eps_N)$ on $I$ (a.e.). (b) $\Phi$ preserves orientation and $d\tau=2\,dt/(1+t^2)$, so
$h\le 2|T_N(J_z)|=4\lambda_N\eps_N<10^{-13}$.

*Test function.* $f=\one_I$. It vanishes off $I$, and $w+u_1\ge w>0$ on $I$, so $f\in L^2((w+u_1)^{-1})$ with
$\|f\|^2\le\int_I w^{-1}dm=\frac{2\eps_N}{s_z}m(I)$.

*Lower bound for $|Hf|$ on $I'$.* For $\theta\notin[\tau_1,\tau_2]$ the conjugate function is an absolutely convergent
integral, and with $x=\theta-\tau_2\in(0,h]$, $c=h/2$,
$$\tilde f(e^{i\theta})=\frac1{2\pi}\int_{\tau_1}^{\tau_2}\cot\frac{\theta-\tau}2\,d\tau=\frac1\pi\log\frac{\sin(\frac x2+c)}{\sin\frac x2},
\qquad \frac{\sin(\frac x2+c)}{\sin\frac x2}=\cos c+\sin c\cot\frac x2\ge 2\cos c ,$$
because $x/2\le c<\pi/2$ and $\cot$ decreases. Since $h\le\pi/2$, $2\cos(h/2)\ge\sqrt2$, so
$\tilde f\ge\frac{\log2}{2\pi}$ on $I'$; as $f$ is real, $|Hf|^2=\tilde f^2+\hat f(0)^2\ge(\frac{\log 2}{2\pi})^2$.

*Conclusion.* $v+u_2\ge u_2$, so
$(\frac{\log2}{2\pi})^2\int_{I'}u_2\,dm\le\|Hf\|^2_{L^2(v+u_2)}\le B^2\|f\|^2\le B^2\frac{2\eps_N}{s_z}m(I')$,
which is the claim. (With $\log(2\cos c)\ge\log2-c^2$ and the $\hat f(0)^2$ term one even gets $(\pi/\log2)^2$, a
factor 4 better; the paper's constant is therefore safe.)

*Remark after the lemma (l. 1235) — my check of each claim.*
1. $\Phi^{-1}(I')=(\hat z+\lambda_N\eps_N,b']$ with $\int_{\hat z+\lambda\eps}^{b'}\frac{2dt}{1+t^2}=h$. Since $1/(1+t^2)$
   decreases on $[0,\infty)$, $b'-\hat z-\lambda\eps\ge2\lambda\eps$; and the angular length of
   $(\hat z+\lambda\eps,\hat z+5\lambda\eps]$ is $\ge\frac{8\lambda\eps}{1+(\hat z+5\lambda\eps)^2}\ge\frac{4\lambda\eps}{1+(\hat z-\lambda\eps)^2}\ge h$
   because $(\hat z+5\lambda\eps)^2<1$ ($\hat z<0.63$). So $\Phi^{-1}(I')\subset(\hat z+\lambda_N\eps_N,\hat z+5\lambda_N\eps_N]$.
   This lies in $D_{\hat z}$ because $5\eps_N=\frac{5c_0^2}{16}9^{-N}\le\frac{c_0}4 3^{-N}$, i.e. $5\lambda_N\eps_N\le\ell_N$.
   On $D_{\hat z}\subset\mathcal D_N$, $U=u_N=\eps_N/16$. Correct, and "in accordance with the lemma" is right
   ($u_N$ is of the order $\eps_N$ allowed by the lemma).
2. If $u'\ge N^2\lambda_N$ on $\Phi(A_N)$: take $z=z^0_1$ ($s_z=1$); $\Phi^{-1}(I')\subset D_{\hat z}\subset L_N\subset A_N$
   (Lemma 8.7(i),(ii)), so the mean of $u'$ on $I'$ is $\ge N^2\lambda_N$ and the lemma gives
   $B^2\ge(\frac{\log2}{2\pi})^2\frac{N^2\lambda_N}{2\eps_N}$; $\frac{\lambda_N}{2\eps_N}=\frac{8^{-N}\cdot16}{2c_0^2 9^{-N}}=\frac8{c_0^2}(\frac98)^N$.
   Correct; unbounded along the infinitely many $N$. (Implicitly $u'\ge0$ integrable, as in the lemma.)
3. If $u'\le C9^{-N}$ on $\Phi(A_N)$ for all $N\ge N_0$, then $\int u'^{-1}dm\ge\sum_{N\ge N_0}C^{-1}9^N m(\Phi(A_N))$;
   $A_N\subset B_N\subset(0,1)$ are pairwise disjoint (Lemma 8.7(i)), $dm(\Phi(t))\ge dt/2\pi$ on $(0,1)$, and
   $|A_N|=|L_N|+2\lambda_N=\frac98\lambda_N+2\lambda_N=\frac{25}8\lambda_N$, so $m(\Phi(A_N))\ge\frac{25}{16\pi}\lambda_N$ and
   the sum is $\frac{25}{16\pi C}\sum(\frac98)^N=\infty$. Correct.
4. Dip length: $2\ell_N=\frac{c_0}2\lambda_N3^{-N}=\frac{c_0}2 24^{-N}$, so $(2^N-1)2\ell_N<\frac{c_0}2 12^{-N}$. Correct.
   (The point, $\int_{\mathcal D_N}U^{-1}\approx 12^{-N}/9^{-N}$ summable, is the computation of Lemma 8.8.)

### 1.2 Definition of doubling and Corollary 8.19 — my derivation

The definition (l. 1237) is the standard one, restricted to arcs with $m(J)\le\frac12$ so that $2J$ is an arc.

*Proof of Corollary 8.19.* Suppose $H$ is bounded from $L^2((w+u')^{-1})$ to $L^2(v+u')$ with norm $B<\infty$, and
$\mu=w+u'$ is doubling with constant $C_d$. Fix $N$, $z=z^0_1$, and $I,I'$ as above. By 1.1(1),
$\Phi^{-1}(I')\subset D_{\hat z}\setminus T_N(J_z)$, where $W=0$ (on $D_{\hat z}$, $W=\widehat W_N=\frac{s_z}{2\eps_N}\one_{T_N(J_z)}$ by
Lemma 8.7(ii)); so $\mu=u'$ a.e. on $I'$. Take the arc $J=I'$ (length $h$, $m(J)\le\frac12$); $2J$ has the same center
$\tau_2+h/2$ and contains $\{\tau_2-h/2<\tau\le\tau_2\}$, the right half of $I$. Then
$$\frac{s_z}{2\eps_N}\cdot\frac{m(I)}2\le\mu(2J)\le C_d\,\mu(I')=C_d\int_{I'}u'\,dm\le C_d\Bigl(\frac{2\pi}{\log2}\Bigr)^2\frac{2\eps_N}{s_z}B^2\,m(I'),$$
by Lemma 8.18 with $u_1=u_2=u'$. With $m(I)=m(I')$ and $s_z=1$: $(2\eps_N)^{-2}\le2C_d(2\pi/\log2)^2B^2$ for all
$N\ge1$, impossible since $\eps_N\to0$. Hence $H$ is unbounded. VALID (by my derivation).

*Sentence after it (l. 1247).* "No pair $(w+u',v+u')$ ... has $w+u'$ doubling and $H$ bounded" is the corollary
restated. "In particular, the construction of this section cannot produce doubling weights": since $H$ is bounded
for $(\tilde w,\tilde v)$ (Theorem 8.1(ii)), $\tilde w=w+u$ is not doubling, so the pair is not a pair of doubling
weights. Correct (only the first weight is addressed, which suffices).

### 1.3 The §9 claims — my check

- **l. 1251.** Theorem A gives (8.1) in (R1), hence in all classes. Theorem F's pair lies in (R4), which is contained in
  (R3), (R5) (and (R5) in (R2), (R2) in (R1)), and fails (8.2)–(8.6). So none of (8.2)–(8.6) is necessary in any of
  (R1)–(R5); (8.4) is not necessary in (R2) ("positive almost everywhere"), (R3), (R4), (R5). Correct.
- **l. 1293 (mechanism).** Matches the proof of Prop. 8.17: in (i) and (iv) each $z$ contributes $\ge c\,2^{-k(z)}$ and
  $\sum_{z\in Z_{<N}}2^{-k(z)}=N$ (one constant per generation, $N$ generations); in (ii) and (iii) only $z=z^0_1$ is used
  and the factor $N$ comes from $\log(R/R_0)$, $\log(R/16\lambda\eps_N)\ge\log 9^N$ with $R=\rho\lambda_N/3$,
  $R_0=4\lambda_N\eps_N$, i.e. scales from $\asymp\lambda_N\eps_N$ to $\asymp\lambda_N$. Correct as a description.
- **l. 1299.** Theorem B(ii) and Prop. 4.4 reductions: unchanged v1 logic, correct. "Weights of Theorem D vanish
  on intervals, so they are not doubling": if $\mu(J)=0$ for an arc $J$, doubling gives $\mu(2^jJ)=0$ up to the
  whole circle, contradicting $\mu\ne0$; both $w$ (zero between the $J_z$) and $v$ (zero between the $L_N$) vanish
  on intervals. Correct. "First weight of Theorem F is not doubling": Cor. 8.19 with Thm 8.1(ii). Correct. The
  "obstruction" sentence is an accurate description of the proof (w vanishes on $I'$, Lemma 8.18 makes $u$ small
  there, doubling compares $I'$ with the half of $I$ in $2I'$). Correct.
- **Problem 9.3.** Stated for doubling weights in the sense of the new definition; both questions ((8.4); and
  (8.2), (8.3), (8.5), (8.6)). See Duty 3 for whether any pair of the paper is doubling (Theorem C).

### 1.4 Comparison with the paper's proofs (read after 1.1–1.3 were written)

- **Lemma 8.18 proof (l. 1227–1233).** Same test function $f=\one_I$, same norm bound, same use of
  $v+u_2\ge u_2$. For the lower bound on $I'$ the paper uses $x\cot x\ge\cot1>\frac12$ on $(0,1]$, i.e.
  $\cot\frac{\theta-\tau}2\ge\frac1{\theta-\tau}$, and then $\log\frac{\theta-\tau_1}{\theta-\tau_2}\ge\log2$ (since
  $\theta-\tau_1=x+h\ge2x$). Each step checked: $\theta'(t)=2/(1+t^2)\in[1,2]$ on $[0,1]$, $T_N(J_z)\subset L_N\subset(0,1)$,
  so $h\le4\lambda_N\eps_N\le1$; $0<\frac{\theta-\tau}2\le h\le1$; $\operatorname{Re}Hf=\tilde f$ by the formula in the proof
  of Lemma 8.4(ii) (valid a.e. on $I'$ because $I$ is closed and disjoint from $I'$). The constant
  $(2\pi/\log2)^2$ is exactly what this route gives. **Verdict: VALID.**
- **Remark after Lemma 8.18 (l. 1235).** Every number agrees with 1.1(1)–(4). **VALID.**
- **Definition of doubling (l. 1237).** Standard; consistent with its use in Cor. 8.19 and Problem 9.3. **VALID.**
- **Corollary 8.19 proof (l. 1243–1245).** The paper compares $I$ with $I'$ through $I\subset3\bar I'\subset2(2\bar I')$
  (checked: $\bar I'=[\tau_2,\tau_2+h]$, $3\bar I'=[\tau_2-h,\tau_2+2h]\supset[\tau_1,\tau_2]$,
  $2(2\bar I')=[\tau_2-\frac32h,\tau_2+\frac52h]$; all arcs have $m\le\frac12$), getting $C_d^2$ where I got $2C_d$.
  $\Phi^{-1}(I')\subset(\hat z+\lambda_N\eps_N,\hat z+5\lambda_N\eps_N]$ follows from $\theta'\ge1$ and $h\le4\lambda_N\eps_N$.
  $W=0$ there: the other smeared atoms of copy $N$ are at distance $\ge2c_0\lambda_N3^{-N}-\lambda_N\eps_N>5\lambda_N\eps_N$
  (true since $6\eps_N<2c_0 3^{-N}$), and the interval lies in $L_N$ (implicit; $\operatorname{dist}(\hat z,\R\setminus L_N)\ge\lambda_N/16$).
  Final inequality $B^2\ge(\frac{\log2}{2\pi})^2(4C_d^2\eps_N^2)^{-1}$ checked. **Verdict: VALID.**
- **Sentence after Cor. 8.19 (l. 1247).** **VALID** (see 1.2).
- **§1.3 pointer (l. 147, "Lemma 8.18 shows that it must be small there").** "There" refers to "short intervals
  around its smeared atoms". Lemma 8.18 shows smallness on the arc $I'$ next to each smeared atom, which lies in the
  dip but is much shorter than it ($\le4\lambda_N\eps_N$ versus $2\ell_N$). Acceptable as a pointer; the §8 opening
  (l. 866, "must indeed be very small next to the smeared atoms") has the precise wording. Optional O1 below.
  **VALID.**
- **§9 claims (l. 1251, 1293, 1299).** **VALID** (see 1.3).

