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
in the pairwise disjoint $L_M$, and the $J_{z'}$, $z'\in Z_{<N}$, are pairwise disjoint (Lemma 7.1(a), `lem:stageN`).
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
- **§9 claims (l. 1251, 1293, 1299).** **VALID** as written (see 1.3); but see R1 (Duty 3) for a missing sentence.
- Source comparison (after the above): these items are constructor_B §7 (Lemma 7.1, Cor. 7.2, Cor. 7.3), which the
  hostile audit did not re-derive. The paper's versions are faithful and slightly sharper:
  $\Phi^{-1}(I')\subset(\hat z+\lambda_N\eps_N,\hat z+5\lambda_N\eps_N]$ instead of $(\hat z,\hat z+5\lambda\eps_N]$;
  $u_1,u_2\ge0$ integrable instead of "weights" (allows $u_i=0$); the vanishing of $W$ on $\Phi^{-1}(I')$ is justified
  explicitly (other smeared atoms at distance $>5\lambda_N\eps_N$; other copies outside $L_N$); doubling is defined
  for arcs with $m(J)\le\frac12$ (the constructor's "all arcs" is not meaningful for $2J$ when $m(J)>\frac12$).

**Duty 1 summary.** Lemma 8.18: VALID. Remark after it: VALID. Doubling definition: VALID. Corollary 8.19: VALID.
Sentence after it: VALID. §1.3 pointer (l. 147): VALID (optional O1). §9 remarks (l. 1251, 1293, 1299): VALID, with
the required addition R1 below.

---

## Duty 2. Theorem F, Theorem 8.1 and Lemmas 8.2–8.17 against constructor_B.md (with fix F1)

I compared every statement and every proof step of l. 864–1216 with constructor_B §§0–6 and the post-audit fix
(F1), and recomputed every displayed constant independently (`code_audit1/check_v2_constants.py`, mpmath at
60 digits plus exact rational arithmetic; output `check_v2_constants_output.txt`: 81 checks, 0 failures). The script
was written from the statements in `v2/main.tex`, not adapted from `code_B` or `code_auditB`.

| v2 item (lines) | constructor_B | result |
|---|---|---|
| Theorem F (l. 143–145) | §0 Theorem B | same content; follows from Thm 8.1 (l. 902 maps (i)–(iv) to Lemma 8.8, Props 8.11, 8.14, 8.17) |
| §8 notation, $U$, $u$, $\tilde w,\tilde v$ (l. 866–886) | §1.1, §2.1 | identical definitions ($\kappa$, $A_N$, $B_N$, $\ell_N$, $D_{\hat z}$, $\mathcal D_N$, $u_N$, $a_N$, $b_N$, $u(1)=\kappa$) |
| Theorem 8.1 (l. 888–900) | §0 Theorem B | (i) $9\cdot10^4$; (ii) $49.6$; (iii) $\frac12c_\star\sqrt N$, $N\ge13$; (iv) $1.2\cdot10^{-12}$, $9.3\cdot10^{-3}$, **$3.4\cdot10^{-12}$** (constructor $3.5$), $2.0\cdot10^{-16}$ at $z_N=\Phi(T_N(\frac12+i))$. Correct |
| Lemma 8.2 (l. 906–937) | Lemma 1.1 | correct; (iv) is the transfer of the $H_0$ form with the factor $\frac29$ |
| Lemma 8.3 (l. 939–945) | Lemma 1.2 | correct ($\int\min(d^{-2},(t-\xi)^{-2})=4/d$) |
| Lemma 8.4 (l. 947–962) | Lemma 1.3 + **F1** | F1 applied at l. 961 ("for almost every $s=e^{i\theta}\in\T\setminus\Gamma$"); (i) "We may assume … finite" is harmless. Correct |
| Lemma 8.5 (l. 964–973) | Lemma 1.4 | correct |
| Lemma 8.6 (l. 975–985) | Lemma 4.1 | correct (exact splitting, constant 1 per term) |
| Lemma 8.7 (l. 989–1011) | Lemma 2.1 | correct; (iv) uses the closed set $T_N(E+[-\eps_N,\eps_N])\supset\operatorname{supp}\widehat V_N$, which is what Prop. 8.9 needs; $N^2\le(4\sqrt2)^N$ = constructor's $(8/\sqrt2)^N$. Exact rational check for $N\le300$ |
| Lemma 8.8 (l. 1013–1019) | Lemma 3.1 | $\frac{384}{c_0}$, $514.1$ (514.042), $145$ (144.869), $100\pi$, $2.81\cdot10^5$ (280909), $9\cdot10^4$ (89416). Correct |
| Prop. 8.9 (l. 1023–1038) | Prop. 4.2 | $C_V\le722$ (721.99), max at $M=2$: $2.2845$ (2.28442), sum $0.0750$ (0.074951), $4.585$ (4.58402). Correct |
| Prop. 8.10 (l. 1040–1065) | Prop. 4.3 | $\frac1{16}$, $\frac{2304}{35\pi^2}$, $\frac{1152}{35\pi^2}$, $\frac87$, $61.59$ (61.586), $\frac{264}{125}$, $0.0483$, $\frac{8\kappa}3$, $u_N|\mathcal D_N|\le\frac{c_0^3}{512}108^{-N}$ (exact, $N\le400$), $<10^{-13}$, $45.01$ (45.0039). Correct |
| Prop. 8.11 (l. 1067–1077) | Thm 4.4 | $4.585+45.01+\kappa^2\le49.6$ (actual 49.588). Correct |
| (L1)–(L3) (l. 1081–1086) | (C4.a), (C4.b), (C4.d) | quoted exactly from the proof of Lemma 7.4 |
| $\Xi_N$, Lemma 8.12 (l. 1087–1098) | Lemma 5.1 | $\Xi_{13}/8^{13}=0.018337<0.0184\le\frac1{25}$; monotone for $N\ge2$; ($N=12$ gives 0.0415, so 13 is the right threshold). Correct |
| $\gamma_i$, $\theta_a,\theta_b,\theta_d$ (l. 1100–1106) | $\delta_i$, $\theta$'s of §5 | renaming only; $\gamma_1=8.21\cdot10^{-10}$, $\gamma_2(13)=2.0\cdot10^{-22}$, $\theta_b=0.59094$, $\theta_d=0.86775$, $\theta_a\theta_b\theta_d=0.51279$. Correct |
| Lemma 8.13 (l. 1108–1124) | Lemma 5.2 | (I)–(III) and the three uses rechecked, incl. the equalities $u_N\frac{2\pi\rho}3(\frac32)^N=\gamma_2$, $\frac1{16}=\frac{25\pi}{512\sqrt2}\cdot\frac{32\sqrt2}{25\pi}$. Correct |
| Prop. 8.14 (l. 1126–1136) | Prop. 5.3 | norms only decrease when weights increase; factors $1,\theta_d,\theta_a,\theta_b$; $0.5127$. Correct |
| Lemma 8.15 (l. 1144–1155) | Lemma 6.1 | $0.583$ (0.582958), $0.3284$ (0.328310), $3.1998$, $2.3\cdot10^{-4}$, $1.5995\ge\frac32$. Correct |
| Lemma 8.16 (l. 1157–1179) | Lemma 6.2 | $c_5=c_d\ge2.29\cdot10^{-3}$ (2.29918e-3), $c_6=c_5/40$ (constructor $c_K=0.025c_d$), $1130$ (1130.72), $3.515$ (3.51543), $\frac{3.515\pi}{400\cdot1.1025}=0.02504\ge\frac1{40}$, $C_{\rm up}\le3.05\cdot10^5$ (304030). Correct |
| Prop. 8.17 (l. 1181–1214) | Prop. 6.3 | $c_{82}\ge4.0\cdot10^{-13}$ (4.0168e-13), **$c_{83}\ge5.46\cdot10^{-3}$** (5.4653e-3; constructor displayed $5.4$), $c_{85}\ge2.0\cdot10^{-12}$ (2.0449e-12), $c_{86}\ge6.6\cdot10^{-17}$ (6.6578e-17). All four prefactor identities ($\frac1{25}$, $2^{-k}$, $\frac3{25}\log3$, $\frac{\pi^2}{576}$) and the four area/log integrals rechecked. Correct |
| mechanism sentence (l. 1216) | §0 "structural points" | accurate |

**The two conservative roundings.** From the *displayed* bounds, $c_{85}/\tilde w(z_N)\ge2.0\cdot10^{-12}/0.583=3.43\cdot10^{-12}$,
which gives $3.4\cdot10^{-12}$ but not the constructor's $3.5\cdot10^{-12}$ (that needs the unrounded values: $3.508\cdot10^{-12}$).
Likewise $5.4\cdot10^{-3}/0.583=9.26\cdot10^{-3}<9.3\cdot10^{-3}$, whereas $5.46\cdot10^{-3}/0.583=9.365\cdot10^{-3}\ge9.3\cdot10^{-3}$.
So both of the writer's changes are needed for Theorem 8.1(iv) to follow from the numbers printed in Prop. 8.17 and
Lemma 8.15(i), and both are correct. The other two ratios: $4.0\cdot10^{-13}/0.3284=1.218\cdot10^{-12}$ and
$6.6\cdot10^{-17}/0.3284=2.010\cdot10^{-16}$. Correct.

The renamings in STATUS_v2.md ($\delta_i\to\gamma_i$, $c_d,c_K\to c_5,c_6$, bold $\mathbf K,\mathbf M,\mathbf N$) are applied
consistently; no stale symbol remains (checked: no $\delta_1$, $c_d$ or $c_K$ in §8).

**Duty 2 verdict: Theorem F, Theorem 8.1 and Lemmas 8.2–8.17 agree with constructor_B + F1; no error found.**

---

## Duty 3. Changes against v1; cross-references; the answer, Problem 9.3, novelty

`diff ../main.tex main.tex` has 14 hunks. Outside the new §8 (v2 l. 864–1248) and the new §9 opening paragraph
(l. 1251–1252):

| v1 → v2 | change | assessment |
|---|---|---|
| — → l. 31–33 | macros `\cU`, `\tcW`, `\tcV` | harmless |
| 46 → 49 (abstract) | (R4) result added; open question restricted to doubling weights | correct, matches Thms A, F and Problem 9.3 |
| 94 → 97 | tag disclaimer now refers to "the statements numbered 8.1, 8.2, …" of §8 and to NTV's Theorems 8.2, 8.3 | correct and needed (§8 now has Lemmas 8.2, 8.3; there is no Theorem 8.2/8.3 in the paper) |
| 138 → 141–147 | Theorem F added; new paragraph (construction, pointer to Lemma 8.18, dependence on [LSSU, L]) | correct; O1 (wording), O3 ("step function") |
| — → 156 | table row for Theorem F: yes in (R1)–(R5) | correct (Lemma 8.8) |
| 151 → 161 | summary: (8.1) necessary everywhere, none of (8.2)–(8.6) necessary in any class "because (R4) is contained in each of the others"; open only for doubling | correct ((R4)⊂(R3), (R4)⊂(R5)⊂(R2)⊂(R1)); last sentence adds that the F pair violates (8.2) and (8.3), consistent with Prop. 4.4 |
| 156 → 166 | novelty: "Theorems C, D, E and F are new as far as we can tell"; sentence on the F pair | wording as required. See O2 (referent of "this pair") |
| 159 → 169 | organization: §8 proves Thm F, §9 open questions | correct |
| 847 → 857 | Remark 7.6: "compare Problem 8.4" → "by Theorem F, they can even be infinite" | correct (F pair is in (R4); (8.2), (8.3) fail and $\|H_0\|=\infty$) |
| 896–900 → 1293 | "would need a different mechanism; multi-scale constructions … seem to be needed" → description of the F mechanism | correct (it has now been carried out) |
| 902–903 → 1295–1296 | Problems 8.3, 8.4 → Problem 9.3 (doubling) | correct: every non-doubling part of 8.3, 8.4 is answered by Theorem F |
| 906 → 1299 | dropped: Prop. 4.2 sentence (supports in disjoint arcs) and the "four pairs … we have not carried this out" idea; added: F weight not doubling, obstruction | justified: doubling weights cannot vanish on arcs, so the Prop. 4.2 remark is vacuous for Problem 9.3; the four-pair idea is now §8 (Lemma 8.6) |

Nothing verified in v1 is lost: §§1–7 (v1 l. 1–853 ↔ v2 l. 1–863) are unchanged except the lines above, and
Lemma 9.1 / Corollary 9.2 (v1 Lemma 8.1 / Cor. 8.2) are verbatim.

**Cross-references.** No undefined reference or citation in the build (Duty 4). The labels `prob:84`, `prob:R4`
were removed and are no longer referenced; all 23 new labels are referenced at least once. I checked by hand that every new or changed
`\ref` points to the intended statement: `thm:F`, `thm:Ffull`, `sec:F`, `sec:Fpert`, `lem:dipsneeded` (l. 147,
866), `cor:nodoubling` (l. 1296, 1299), `prob:doubling` (l. 1251, 1299), `rem:Ebelow`, `cor:O1`, `prop:infwv`,
`prop:gluedbounded`, `prop:bounded`, `prop:H0lower`, `lem:cones`, `lem:localfar` (l. 1229, "the proof of
Lemma 8.4(ii)"), `cor:LSUT`, `thm:LSSU`, `eq:dnm`, `eq:gradP`, `eq:deltaz`. Compiled numbering (pdftotext):
Theorem 8.1, Lemmas 8.2–8.8, Propositions 8.9–8.11, Lemmas 8.12–8.13, Proposition 8.14, Lemmas 8.15–8.16,
Proposition 8.17, Lemma 8.18, Corollary 8.19, Lemma 9.1, Corollary 9.2, Problem 9.3 — as used in this report.

**The answer.** Stated correctly and consistently in the abstract (l. 49), §1.3 (l. 161) and §9 (l. 1251):
(8.1) is necessary in every class (Theorem A); none of (8.2)–(8.6) is necessary in any of (R1)–(R5), by the single
(R4) pair of Theorem F; open for doubling weights.

**Problem 9.3 (l. 1295–1297).** Stated exactly: doubling in the sense of l. 1237; first question $\|H_0\|<\infty$;
second question (8.2), (8.3), (8.5), (8.6). For the problem to be open, no pair of the paper may consist of two
doubling weights. The paper says this for Theorems D and F (l. 1299) but not for **Theorem C**, which is the natural
candidate for the second question: its second weight $v=\sin^2(\theta/2)$ is doubling, its first weight is bounded
below, and (8.2), (8.3), (8.5), (8.6) all fail for it. I checked that its first weight is *not* doubling:
with $J_\delta=\{e^{i\theta}:\delta\le\theta\le3\delta\}$, $2J_\delta=\{0\le\theta\le4\delta\}$,

- $\int_{2J_\delta}w\,dm\ge\frac1{4\pi}\log^{-1/2}(e/\delta)$: for $\rho\ge1-\delta$ and $0\le\theta\le1-\rho$,
  $|1-\rho e^{i\theta}|^2\le2(1-\rho)^2$, so $P_\rho\ge\frac1{2(1-\rho)}$ and $\int_{2J_\delta}P_\rho\,dm\ge\frac1{4\pi}$;
  integrate over $\nu([1-\delta,1))=m(\delta)$;
- $\int_{J_\delta}w\,dm=O(\log^{-3/2}(e/\delta))$: on $J_\delta$, $P_\rho\le\min(\frac{2}{1-\rho},\frac{\pi^2(1-\rho)}{\delta^2})$ for
  $\rho\ge\frac12$, and $P_\rho\le3$ for $\rho<\frac12$; with $d\nu=\frac{dr}{2r\log^{3/2}(e/r)}$ ($r=1-\rho$) this gives
  $\int_{J_\delta}w_0\,dm\le C(\log^{-3/2}(e/\delta)+\sqrt\delta)$, and $\int_{J_\delta}\frac{|1+t|^2}4dm\le\frac\delta\pi$.

So $w(2J_\delta)/w(J_\delta)\gtrsim\log(e/\delta)\to\infty$. Numerically (`code_audit1/check_thmC_not_doubling.py`,
exact arc masses of $P_\rho$): the ratio is 8.5, 17.5, 34.8, 68.5, 135.6, 269.8 for $\delta=10^{-2},10^{-4},\dots,10^{-64}$,
i.e. about $1.8\log(e/\delta)$. Hence Problem 9.3 is correctly open, but the paper does not say why Theorem C does not
answer its second question. Since the abstract and l. 1251 assert that the doubling case is open, this should be
stated: **R1** below.

**Novelty.** l. 166: "Theorems C, D, E and F are new as far as we can tell", and l. 166 end "as far as we can tell the
necessity of the latter has not been studied". Correct wording.

**Other observations on the changed passages.** (a) l. 166: in v1 the sentence "Heuristically, (8.4) fails for this
pair for the same reason as the dual pivotal condition" directly followed the description of the Theorem D pair. In
v2 the new sentence on the Theorem F pair has been inserted in between, so "this pair" now reads as the pair of
Theorem F. The heuristic remains reasonable for either pair (Prop. 8.14 is the Prop. 7.5 argument), but the
verified v1 sentence has changed referent: optional O2. (b) "step function" (l. 49, 147, 866): $U$ is constant on
countably many intervals accumulating at $t=0$ (i.e. at $-1\in\T$); the constructor's "piecewise constant" avoids the
"finitely many steps" reading: optional O3.

**Duty 3 verdict: all changes are correct and consistent; nothing verified is lost; cross-references, the answer
and novelty wording are right. One required addition (R1: Theorem C is not a doubling pair).**

---

## Duty 4. Build, PDF, metadata, names

- **Build.** `v2/main.tex` copied to `/tmp/v2build`; three `pdflatex -interaction=nonstopmode` passes, each exit 0.
  Final log: no `Warning` line of any kind (the only case-insensitive match of "warning" is the name of a loaded
  package), no `Overfull`/`Underfull` box, no undefined reference or citation; "Output written on main.pdf (27 pages,
  569664 bytes)". The scratch build directory was deleted afterwards; no auxiliary file was created in the repository
  (`v2/` holds only `main.tex`, `main.pdf`, `STATUS_v2.md`, the two audit reports and the two `code_audit*` folders).
- **Committed PDF current.** Committed `main.pdf` (md5 bfa569d3a79c32b423d45a05aa0e291c, equal to `HEAD`): 27 pages,
  569664 bytes, same as the rebuild; `pdftotext -layout` output identical; the files are byte-identical after removing
  `/CreationDate`, `/ModDate` and `/ID`. `main.tex` in the working tree equals `HEAD` (md5 bfa0f930…).
- **Metadata** (`pdfinfo`): Title "On the necessity of the Green-potential conditions of Nazarov, Treil and Volberg for
  the two-weight Hilbert transform"; Author "Curated by Paata Ivanisvili" (exact); Creator empty; Producer empty; no
  XMP metadata stream; no engine banner string in the file (`\pdfsuppressptexinfo=-1`, l. 8).
- **Author line.** l. 43 `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and l. 7 `pdfauthor={Curated by Paata
  Ivanisvili}`, exactly as ROLES.md prescribes; no affiliation, address or e-mail.
- **Acknowledgment.** l. 1301–1302: the project's standard acknowledgment line, character-for-character identical to
  v1 and to the line used in 36 other `paper/*/main.tex` (same md5 of the line).
- **Names.** Case-insensitive scan of `main.tex` and of the PDF text for technology-company, AI-lab and product names
  and for e-mail or web domains: the only hits are in the acknowledgment line (l. 1302). The bibliography is unchanged
  from v1. No internal project jargon (constructor/audit labels, ledger names) and no non-ASCII characters in the source.

**Duty 4 verdict: all build and metadata requirements are met.**

---

## Verdict: PASS WITH MINOR REVISIONS

The new mathematics (Theorem F, Theorem 8.1, Lemmas 8.2–8.18, Corollary 8.19) is correct, faithful to the verified
constructor proof with F1, and all constants (including the two conservative roundings $3.4\cdot10^{-12}$ and
$5.46\cdot10^{-3}$) are confirmed. The build is clean and the PDF is current. One required addition:

**R1 (l. 1299, required).** After "The weights of Theorem~\ref{thm:D} vanish on intervals, so they are not doubling."
insert a sentence showing that Theorem C is not a doubling pair, e.g.:

> The first weight of Theorem~\ref{thm:C} is not doubling either, although its second weight is: for
> $J=\{e^{i\theta}:\delta\le\theta\le3\delta\}$ we have $\int_{2J}w\,dm\ge\frac1{4\pi}\log^{-1/2}(e/\delta)$, since
> $P_\rho\ge\frac1{2(1-\rho)}$ on $\{e^{i\theta}:0\le\theta\le1-\rho\}$ for $\rho\ge1-\delta$, while $\int_Jw\,dm=O(\log^{-3/2}(1/\delta))$
> as $\delta\to0$, as one sees by splitting $\nu$ at $1-\rho=\delta$.

(Proof of the upper bound for the writer: on $J$, $P_\rho\le\min(\frac2{1-\rho},\frac{\pi^2(1-\rho)}{\delta^2})$ for $\rho\ge\frac12$ and
$P_\rho\le3$ for $\rho<\frac12$; with $d\nu=\frac{dr}{2r\log^{3/2}(e/r)}$, $r=1-\rho$, this gives
$\int_Jw_0\,dm\le(\frac\pi2+\frac{2^{3/2}}\pi)\log^{-3/2}(e/\delta)+\frac{\sqrt\delta}\pi+\frac{3\delta}\pi$, and $\int_J\frac{|1+t|^2}4dm\le\frac\delta\pi$.)
Reason: the second question of Problem 9.3 would be answered by Theorem C if its first weight were doubling (its
second weight $\sin^2(\theta/2)$ is doubling, and (8.2), (8.3), (8.5), (8.6) all fail), so the claim that the doubling
case is open (abstract, l. 161, l. 1251) needs this sentence.

**Optional.**
- **O1 (l. 147).** "Lemma~\ref{lem:dipsneeded} shows that it must be small there" → "… that it must be very small
  next to the smeared atoms" (as at l. 866). The lemma controls $u$ on the arc next to each atom, not on the whole dip.
- **O2 (l. 166).** Restore the v1 referent of "Heuristically, (8.4) fails for this pair …": either put the new
  sentence "The pair of Theorem~\ref{thm:F} is obtained from this pair …" after the heuristic sentence, or write
  "fails for the pair of Theorem~\ref{thm:D}".
- **O3 (l. 49, 147, 866).** "step function" → "piecewise constant function" (constant on countably many intervals).

Audit finished 2026-12-07 ~13:00 UTC. Scratch: `code_audit1/check_v2_constants.py` (+ output),
`code_audit1/check_thmC_not_doubling.py` (+ output); all files < 20 kB.

---

## Re-review (round 1)

Files re-reviewed (2026-12-07 ~13:10 UTC): `v2/main.tex` md5 526c642538e4934b8cb488f3ba6422d6, `v2/main.pdf` md5
518846a0925decd05078b2e4bde9fc1d (27 pp.), both as committed in 095819e and unchanged at `HEAD`. No paper file edited;
no git write command run.

### 1. The inserted text (l. 1299) and its proof

Inserted after "The weights of Theorem~\ref{thm:D} vanish on intervals, so they are not doubling.", ending with
"…, and the first weight is not doubling." Notation of §5: $m(r)=\log^{-1/2}(e/r)$, $\nu([1-r,1))=m(r)$,
$w=w_0+\frac{|1+t|^2}4$, $w_0=\int P_\rho\,d\nu$. Each step checked:

- "The second weight of Theorem C is doubling": $v=\sin^2(\theta/2)$ is comparable, within the factor $\pi^2/4$, to the square
  of the circular distance to $1$, a doubling weight for arcs with $m(J)\le\frac12$. Standard; correct.
- $0<\delta\le\frac18$, $J=\{\delta\le\theta\le3\delta\}$, $2J=\{0\le\theta\le4\delta\}$ (same center $2\delta$, twice the length); $m(J)=\delta/\pi\le\frac12$,
  so the doubling definition applies to $J$. Correct.
- $|1-\rho e^{i\theta}|^2=(1-\rho)^2+4\rho\sin^2\frac\theta2\ge4\rho\theta^2/\pi^2$ for $|\theta|\le\pi$, by $|\sin x|\ge2|x|/\pi$ on $|x|\le\frac\pi2$. Correct.
- $\int_{2J}P_\rho\,dm\ge\frac12-\frac\pi{14}$ for $s=1-\rho\le\delta$: $P_\rho$ is even, so $\int_{0\le\theta\le\pi}P_\rho\,dm=\frac12$; on $4\delta\le\theta\le\pi$,
  $P_\rho\le\frac{(1-\rho^2)\pi^2}{4\rho\theta^2}\le\frac{s\pi^2}{2\rho\theta^2}$, so the tail is at most $\frac{s\pi^2}{2\rho}\cdot\frac1{2\pi}\cdot\frac1{4\delta}=\frac{\pi s}{16\rho\delta}\le\frac\pi{16\rho}\le\frac\pi{14}$,
  using $s\le\delta$ and $\rho\ge\frac78$. And $\frac12-\frac\pi{14}=0.2756\ge\frac14$. Correct (the text leaves the evenness and $\rho\ge\frac78$ implicit).
- $\int_{2J}w\,dm\ge\int_{[1-\delta,1)}\int_{2J}P_\rho\,dm\,d\nu\ge\frac14\nu([1-\delta,1))=\frac14m(\delta)$ (Tonelli). Correct.
- On $J$: $P_\rho\le\frac{1+\rho}{1-\rho}\le3$ for $\rho\le\frac12$; for $\rho>\frac12$, $P_\rho\le\frac{1+\rho}{1-\rho}\le\frac2s$ and, by the inequality above with $\theta\ge\delta$,
  $P_\rho\le\frac{2s\pi^2}{4\rho\delta^2}\le\frac{\pi^2s}{\delta^2}$. Correct.
- $d\nu=m'(s)\,ds$ on $s\in(0,1]$ with $m'(s)=\frac1{2s}\log^{-3/2}(e/s)$ (no atoms, since $m$ is continuous with $m(0+)=0$). Correct.
- $\int_Jw\,dm\le4\delta+3m(\delta)^3$. The text says "this gives". Splitting the $s$-integral at $\delta$, $\sqrt\delta$ and $\frac12$:
  $s\le\delta$ gives $\frac{\pi}{\delta}\int_0^\delta\frac12\log^{-3/2}(e/s)\,ds\le\frac\pi2m(\delta)^3$; $\delta<s\le\sqrt\delta$ gives $\le\frac{2^{3/2}}\pi m(\delta)^3$ (because $\log(e/s)\ge\frac12\log(e/\delta)$);
  $\sqrt\delta<s<\frac12$ gives $\le\frac{\log^{-3/2}(2e)}\pi\sqrt\delta\le0.277\,m(\delta)^3$ (because $\sqrt\delta\,\log^{3/2}(e/\delta)$ decreases for $\log(e/\delta)\ge3$ and is $1.91$ at $\delta=\frac18$);
  $\rho\le\frac12$ gives $\le\frac{3\delta}\pi$; and $\int_J\frac{|1+t|^2}4\,dm\le\frac\delta\pi$. Total: $\le2.75\,m(\delta)^3+\frac{4\delta}\pi$. Correct, with room.
- $4\delta\le4m(\delta)^3$ on $(0,\frac18]$: $\delta\log^{3/2}(e/\delta)$ increases there and equals $0.675$ at $\frac18$. So $\le7m(\delta)^3$. Correct.
- Ratio $\ge\frac{m(\delta)/4}{7m(\delta)^3}=\frac1{28}m(\delta)^{-2}=\frac1{28}\log\frac e\delta\to\infty$. Correct.

Numerical confirmation (`code_audit1/check_R1_text.py`, output `check_R1_text_output.txt`, exact arc masses of $P_\rho$):
all checks pass; e.g. $\delta=\frac18$: $\int_Jw=0.0960\le4\delta+3m^3=1.055$, $\int_{2J}w=0.450\ge\frac m4=0.142$;
$\delta=10^{-32}$: ratio $135.6\ge\frac1{28}\log\frac e\delta=2.67$. Smallest $\int_{2J}P_\rho\,dm$ found for $s\le\delta$: $0.4187\ge0.2756$.

The sentence settles **R1**: Theorem C is now shown not to be a pair of doubling weights, so the claim that Problem
9.3 is open is justified. (Optional only: the step "this gives $\int_Jw\,dm\le4\delta+3m(\delta)^3$" could name the split
at $s=\delta,\sqrt\delta$. No change required.)

### 2. Nothing else changed

`git show 31a3f93:paper/green-potential/v2/main.tex` has md5 bfa0f930d2ac55669db1fbe68071caaf, the version audited above.
`diff` against the current file: one changed line (l. 1299). A character-level diff of that line shows a single
insertion: the new text "The second weight of Theorem~\ref{thm:C} is doubling, … and the first weight is not doubling."
now stands between "The weights of Theorem~\ref{thm:D} vanish on intervals, so they are not doubling." and "The first
weight of Theorem~\ref{thm:F} is not doubling either: …"; the rest of the line is unchanged. Every other line, including
the author line, the metadata settings and the acknowledgment, is unchanged. O1–O3 were not applied, which is acceptable.

### 3. Build, PDF, metadata

Three `pdflatex` passes in a scratch directory under `/tmp` (deleted afterwards), each exit 0. Final log: no warning,
no overfull or underfull box, no undefined reference. Output: 27 pages, 571116 bytes. The committed `main.pdf` has the
same size; `pdftotext -layout` output is identical; the files are byte-identical apart from `/CreationDate`,
`/ModDate` and `/ID`. So the committed PDF is current. `pdfinfo`: Title unchanged, Author "Curated by Paata
Ivanisvili", Creator and Producer empty, no XMP stream, no engine banner. The inserted text contains no names.

### Verdict (round 1): **PASS**

