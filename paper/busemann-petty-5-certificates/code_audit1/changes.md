Curated by Paata Ivanisvili

# Paper audit 1: changes for `paper/busemann-petty-5-certificates/main.tex`

Basis: main.tex with md5 7a879324af5a36b1ac83247a089d0d07. Every old text occurs exactly once. `fixes.diff` contains 1–5 and also the optional changes 6 and 7 (`patch -p1` in the folder of the paper, checked on a copy). None of the changes touches the places that the program `set_range.py` uses for a shorter list of dimensions.

## 1. (MINOR) Section 5.6, Condition (P′): the neighbourhood of the second verifier is not the cube 𝒩

OLD
```
and this quadratic form in $\rho-1$ and $c-1$ is negative definite for every $\rho$ in a neighbourhood of $1$.
```
NEW
```
and this quadratic form in $\rho-1$ and $c-1$ is negative definite if $|\rho-1|\le\delta$. The set $\cN$ is replaced by the box $|\rho-1|\le\delta$, $0\le D\le\delta$, $1\le c\le1+\delta'$ with $\delta'=\delta$ or $\delta'=c_2-1$. The proof of Proposition~\ref{prop:near} does not change for such a box.
```

## 2. (MINOR) Sections 5.4 and 5.6, (E2): the simple zero of q is at a number R₁ ≥ R₀

2a. OLD
```
There are $\xi\in(0,R_0)$ and real numbers $A_1$, $B_1$, $C_1$ with $C_1>0$ such that the function
```
NEW
```
There are real numbers $R_1\ge R_0$, $\xi\in(0,R_1)$ and $A_1$, $B_1$, $C_1$ with $C_1>0$ such that the function
```

2b. OLD
```
has a double zero at $\xi$ and a zero at $R_0$, and
```
NEW
```
has a double zero at $\xi$ and a zero at $R_1$, and
```

2c. OLD
```
except $\xi$ and $R_0$, it changes its sign only at $R_0$, and $q\ge0$ on $(0,R_0]$, because
```
NEW
```
except $\xi$ and $R_1$, it changes its sign only at $R_1$, and $q\ge0$ on $(0,R_1]$, because
```

2d. OLD
```
The numbers $A_1$, $B_1$, $C_1$ are explicit rational functions of $\xi$ and $R_0$.
```
NEW
```
In (E2) it takes for $R_1$ a number that is slightly larger than an upper bound of $R_0$; the numbers $A_1$, $B_1$, $C_1$ are explicit rational functions of $\xi$ and $R_1$.
```

2e. OLD
```
by exact division by $(x-\xi)^2(R_0-x)$.
```
NEW
```
by exact division by $(x-\xi)^2(R_1-x)$.
```

## 3. (MINOR) Table 1, column "largest bound": say how it is rounded

OLD
```
that were accepted for the functions in \eqref{eq:P}. It is close to $0$
```
NEW
```
that were accepted for the functions in \eqref{eq:P}, rounded upwards to one digit. It is close to $0$
```

## 4. (MINOR) Section 1.5: the numerical evidence exists only for four dimensions n ≥ 13

OLD
```
and there is numerical evidence that the method in its present form also fails for $n\ge13$; see Remark~\ref{rem:small}.
```
NEW
```
and numerical experiments for $n=13$, $14$, $17$ and $24$ suggest that the method in its present form also fails for $n\ge13$; see Remark~\ref{rem:small}.
```

## 5. (MINOR) Section 1.3: give the reason why the method of [Iv3] does not apply

OLD
```
but for functions of one variable; the method does not apply to Problem~5.
```
NEW
```
but for functions of one variable. That method uses that the condition of the eighth problem determines the surface area measure of $K$, so it does not apply to Problem~5.
```

## 6. (optional) Section 5.3: how θ and θ′ are chosen

OLD
```
the program chooses two numbers $\theta,\theta'\ge0$, for which the two functions in \eqref{eq:P} are small at $q$, and computes
```
NEW
```
the program chooses two numbers $\theta,\theta'\ge0$ from a finite list of candidates, such that the larger one of the two functions in \eqref{eq:P} is as small as possible at $q$, and computes
```

## 7. (optional) Section 5.6, Condition (P): degree of the Taylor polynomial

OLD
```
and of a Taylor expansion of order $5$ with respect to $\rho$ with a bound for the remainder.
```
NEW
```
and of the Taylor polynomial of degree $4$ with respect to $\rho$ with a bound for the remainder.
```
