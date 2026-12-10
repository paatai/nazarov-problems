"""Minimal exact sparse multivariate polynomials (paper audit 2, version 3).

A polynomial is a dict {exponent tuple: coefficient}; coefficients are integers or Fractions.
Written for this audit; nothing is imported from the project's code folders.
"""
from fractions import Fraction


class Ring:
    def __init__(self, names):
        self.names = list(names)
        self.n = len(self.names)
        self.index = {v: i for i, v in enumerate(self.names)}

    def zero(self):
        return P(self, {})

    def const(self, c):
        c = _norm(c)
        return P(self, {} if c == 0 else {(0,) * self.n: c})

    def var(self, name):
        e = [0] * self.n
        e[self.index[name]] = 1
        return P(self, {tuple(e): 1})

    def gens(self):
        return {v: self.var(v) for v in self.names}


def _norm(c):
    if isinstance(c, Fraction) and c.denominator == 1:
        return int(c.numerator)
    return c


class P:
    __slots__ = ("R", "t")

    def __init__(self, R, t):
        self.R = R
        self.t = t

    def _coerce(self, o):
        if isinstance(o, P):
            return o
        return self.R.const(o)

    def __add__(self, o):
        o = self._coerce(o)
        t = dict(self.t)
        for e, c in o.t.items():
            v = t.get(e, 0) + c
            if v == 0:
                t.pop(e, None)
            else:
                t[e] = _norm(v)
        return P(self.R, t)

    __radd__ = __add__

    def __neg__(self):
        return P(self.R, {e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        return self + (-self._coerce(o))

    def __rsub__(self, o):
        return self._coerce(o) - self

    def __mul__(self, o):
        if not isinstance(o, P):
            o = _norm(o)
            if o == 0:
                return P(self.R, {})
            return P(self.R, {e: _norm(c * o) for e, c in self.t.items()})
        t = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                v = t.get(e, 0) + c1 * c2
                if v == 0:
                    t.pop(e, None)
                else:
                    t[e] = v
        return P(self.R, {e: _norm(c) for e, c in t.items()})

    __rmul__ = __mul__

    def __pow__(self, k):
        r = self.R.const(1)
        for _ in range(k):
            r = r * self
        return r

    def __eq__(self, o):
        o = self._coerce(o)
        return self.t == o.t

    def __len__(self):
        return len(self.t)

    def is_zero(self):
        return not self.t

    def degree(self):
        return max((sum(e) for e in self.t), default=-1)

    def subs_perm(self, perm_index):
        """Rename variables: variable i goes to variable perm_index[i]."""
        t = {}
        for e, c in self.t.items():
            ne = [0] * self.R.n
            for i, a in enumerate(e):
                if a:
                    ne[perm_index[i]] += a
            t[tuple(ne)] = c
        return P(self.R, t)

    def evaluate(self, point):
        s = 0
        for e, c in self.t.items():
            m = c
            for i, a in enumerate(e):
                if a:
                    m *= point[i] ** a
            s += m
        return s

    def specialize(self, values):
        """Substitute numbers for some variables (dict name -> value); returns a polynomial in the same ring."""
        idx = {self.R.index[k]: v for k, v in values.items()}
        t = {}
        for e, c in self.t.items():
            m = c
            ne = list(e)
            for i, v in idx.items():
                if ne[i]:
                    m = m * (v ** ne[i])
                    ne[i] = 0
            if m != 0:
                key = tuple(ne)
                val = t.get(key, 0) + m
                if val == 0:
                    t.pop(key, None)
                else:
                    t[key] = val
        return P(self.R, {e: _norm(c) for e, c in t.items()})

    def __repr__(self):
        terms = []
        for e, c in sorted(self.t.items()):
            mon = "*".join(f"{self.R.names[i]}^{a}" if a > 1 else self.R.names[i] for i, a in enumerate(e) if a)
            terms.append(f"{c}" + (f"*{mon}" if mon else ""))
        return " + ".join(terms) if terms else "0"


def parse_expr(R, s):
    """Parse a polynomial string with + - * / ^ ** and parentheses, integer constants, ring variables."""
    toks = _tokenize(s)
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def take():
        tok = toks[pos[0]]
        pos[0] += 1
        return tok

    def expr():
        v = term()
        while peek() in ("+", "-"):
            op = take()
            w = term()
            v = v + w if op == "+" else v - w
        return v

    def term():
        v = factor()
        while peek() in ("*", "/"):
            op = take()
            w = factor()
            if op == "*":
                v = v * w
            else:
                assert len(w.t) == 1 and all(a == 0 for a in next(iter(w.t))), "division by non-constant"
                v = v * (Fraction(1) / next(iter(w.t.values())))
        return v

    def factor():
        if peek() == "-":
            take()
            return -factor()
        if peek() == "+":
            take()
            return factor()
        b = base()
        if peek() == "**":
            take()
            k = int(take())
            return b ** k
        return b

    def base():
        tok = take()
        if tok == "(":
            v = expr()
            assert take() == ")"
            return v
        if tok.isdigit():
            return R.const(int(tok))
        return R.var(tok)

    v = expr()
    assert pos[0] == len(toks), (pos[0], len(toks))
    return v


def _tokenize(s):
    s = s.replace("^", "**")
    toks = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch.isspace():
            i += 1
        elif s.startswith("**", i):
            toks.append("**")
            i += 2
        elif ch in "+-*/()":
            toks.append(ch)
            i += 1
        elif ch.isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            toks.append(s[i:j])
            i = j
        else:
            j = i
            while j < len(s) and (s[j].isalnum() or s[j] == "_"):
                j += 1
            toks.append(s[i:j])
            i = j
    return toks
