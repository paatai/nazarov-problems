# N004 — Constructor C (the packing condition (P_a) and M2)

Curated by Paata Ivanisvili

Status: first save (work in progress). Notation as in `NOTE.md` §2 and `constructor_B.md` §0.

Throughout $p>2$, $p'=p/(p-1)$, $r=p/2$, $r'=p/(p-2)$. For a dyadic interval $I$: $X_I=\langle v\rangle_I$, $Y_I=\langle w\rangle_I$,
$\Lambda_I=X_IY_I$, $\eta_I=X_IY_I^{p-1}$, $p_I=\Delta_Iv/X_I$, $q_I=\Delta_Iw/Y_I$. $C:=C_{B1}=\sup_I\eta_I$.

## Main new observation

Constructor B's Theorem 2 gives the Sawyer testing constant of the dyadic maximal operator $M(\cdot v):L^{p'}(v)\to L^{p'}(w)$,
$$C_{MS}=\sup_R\frac1{v(R)}\int_R(M_Rv)^{p'}w,\qquad M_Rv(x)=\sup_{x\in Q\subseteq R}X_Q ,$$
from (B1), (B3), (B5). This is strictly stronger than (MT) (given (B1)), and it implies the packing condition (P_a) for **every**
$a>\frac1{p-1}$, in particular for some $a<\frac2{p-2}$. With constructor B's Propositions 4.7, 7.1, 7.2 this gives M2.

**Lemma 1 [proved].** Let $p>2$, $a>\frac1{p-1}$, $R$ dyadic. With $\mathcal Q^*(R)$ the stopping intervals of $\Lambda$ (definition below),
$$\sum_{Q\in\mathcal Q^*(R)}\eta_Q^a\,v(Q)\ \le\ \frac{2}{(1-2^{-p'})(1-2^{-(a-\frac1{p-1})})}\;C_{B1}^{\,a-\frac1{p-1}}\;\int_R(M_Rv)^{p'}w .$$

*Definition of $\mathcal Q^*(R)$ (as in `constructor_B.md` §7.2).* For $i\in\mathbb Z$ let $\mathcal Q_i(R)$ be the maximal dyadic $Q\subseteq R$ with
$\Lambda_Q>2^i$. Then $\mathcal Q^*(R)=\bigcup_i\mathcal Q_i(R)\setminus\{R\}$. Equivalently, $Q\subsetneq R$ is in $\mathcal Q^*(R)$ iff
$m(Q):=\max_{Q\subsetneq J\subseteq R}\Lambda_J\le2^i<\Lambda_Q$ for some integer $i$.

*Proof.*
1. **Λ grows along chains.** Let $Q'\supsetneq Q$ both lie in $\mathcal Q^*(R)$. Let $i'$ be the largest integer with $Q'\in\mathcal Q_{i'}(R)$; then
   $2^{i'}<\Lambda_{Q'}\le2^{i'+1}$ (the admissible $i$ for $Q'$ form the integer interval $\{i:m(Q')\le2^i<\Lambda_{Q'}\}$). Let $Q\in\mathcal Q_i(R)$.
   Then $2^i\ge m(Q)\ge\Lambda_{Q'}>2^{i'}$, so $i\ge i'+1$ and $\Lambda_Q>2^i\ge2^{i'+1}\ge\Lambda_{Q'}$.
   - If moreover $Q''\subsetneq Q$ is in $\mathcal Q^*(R)$, apply this to the pair $(Q,Q'')$, with $i_Q$ the largest index of $Q$: $\Lambda_{Q''}>2^{i_Q+1}$,
     and $2^{i_Q}\ge2^{i'+1}$ because $\Lambda_Q>2^{i'+1}$. Hence $\Lambda_{Q''}>2^{i'+2}\ge2\Lambda_{Q'}$.
   - So: **if $Q'\supsetneq Q\supsetneq Q''$ all lie in $\mathcal Q^*(R)$, then $\Lambda_{Q''}>2\Lambda_{Q'}$.**
2. **η-classes.** For $k\ge0$ let $\mathcal Q^*_k=\{Q\in\mathcal Q^*(R):2^{-k-1}C<\eta_Q\le2^{-k}C\}$. These classes partition $\mathcal Q^*(R)$, because
   $0<\eta_Q\le C$ by (B1).
3. **$X$ doubles every two steps inside a class.** Let $Q_0\supsetneq Q_1\supsetneq Q_2$ lie in $\mathcal Q^*_k$. Since $X^{p-2}=\Lambda^{p-1}/\eta$, step 1 and
   $\eta_{Q_2}\le2^{-k}C<2\eta_{Q_0}$ give
   $$X_{Q_2}^{p-2}=\frac{\Lambda_{Q_2}^{p-1}}{\eta_{Q_2}}>\frac{2^{p-1}\Lambda_{Q_0}^{p-1}}{2\eta_{Q_0}}=2^{p-2}X_{Q_0}^{p-2},\qquad\text{so }X_{Q_2}>2X_{Q_0}.$$
4. **Pointwise geometric sum.** Fix $x\in R$ and list the elements of $\mathcal Q^*_k$ containing $x$ as $Q_0\supsetneq Q_1\supsetneq\dots$. For any $n$,
   step 3 gives $X_{Q_{n-2m}},X_{Q_{n-2m-1}}\le2^{-m}M_Rv(x)$, hence
   $$\sum_{Q\in\mathcal Q^*_k,\ Q\ni x}X_Q^{p'}\le\frac{2}{1-2^{-p'}}\,(M_Rv(x))^{p'} .$$
5. **Integrate against $w$.** By Tonelli and the identity $X_Q^{p'}w(Q)=X_Q^{p'-1}Y_Q\,v(Q)=\eta_Q^{1/(p-1)}v(Q)$ (note $p'-1=\frac1{p-1}$),
   $$\sum_{Q\in\mathcal Q^*_k}\eta_Q^{1/(p-1)}v(Q)=\int_R\sum_{Q\in\mathcal Q^*_k,\,Q\ni x}X_Q^{p'}\,w(x)\,dx\le\frac2{1-2^{-p'}}\int_R(M_Rv)^{p'}w .$$
6. **Sum over the classes.** On $\mathcal Q^*_k$, $\eta_Q^a=\eta_Q^{a-1/(p-1)}\eta_Q^{1/(p-1)}\le(2^{-k}C)^{a-1/(p-1)}\eta_Q^{1/(p-1)}$, since $a>\frac1{p-1}$.
   Summing the geometric series over $k\ge0$ gives the claim. ∎

**Corollary 2 [proved].** $K_a:=\sup_R\frac1{v(R)}\sum_{Q\in\mathcal Q^*(R)}\eta_Q^av(Q)\le\frac{2}{(1-2^{-p'})(1-2^{-(a-1/(p-1))})}C_{B1}^{a-1/(p-1)}C_{MS}$
for every $a>\frac1{p-1}$. With constructor B's Theorem 2 and Lemma 2.1,
$C_{MS}\le8^{p'}C_{B1}^{1/(p-1)}+(8/3)^{p'}\big(\frac{\beta_p}2C_{B3}^{1/p'}+\frac14C_{B5}^{1/p'}\big)^{p'}$, so **(P_a) holds under (b_p) for every $a>\frac1{p-1}$**,
and $\frac1{p-1}<\frac2{p-2}$ for all $p>2$.

**Consequence (to be written out in full below).** Prop. 7.2 of constructor B with $\varepsilon\in(0,\frac p{4(p-1)})$ (so that $a=\frac{2(1-2\varepsilon)}{p-2}>\frac1{p-1}$),
then Prop. 4.7, give $C_{LT}\le\Phi(p,C_{B1},C_{B3},C_{B5})$: **M2 holds**. With M1 (constructor B, Theorem 3) and Theorem C (VERIFIED),
(b_p) ⇒ (E_p) for $p>2$, and by self-duality for $p<2$: a **positive** answer to N004.
Status: the chain is being re-derived line by line in the sections below (B's file is unaudited).
