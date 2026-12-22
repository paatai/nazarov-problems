import sympy as sp
X,Y,d,s=sp.symbols('X Y d s',real=True)
tau=sp.sqrt(Y)
B=(3*X**2*d - 4*X**2*s + 10*X**2 + 2*X*d**2*s - 8*X*d**2 - 2*X*d*s**2 + 12*X*d*s - 16*X*d + 4*X*s**2 - 24*X*s + 32*X - d**3*s**2 + 8*d**3*s - d**3*Y - 16*d**3 + 6*d**2*s**3 - 62*d**2*s**2 + 4*d**2*s*Y + 208*d**2*s - 6*d**2*Y - 224*d**2 - 9*d*s**4 + 116*d*s**3 - 4*d*s**2*Y - 548*d*s**2 + 8*d*s*Y + 1120*d*s + 12*d*Y - 832*d + 4*s**5 - 62*s**4 + 376*s**3 + 8*s**2*Y - 1112*s**2 - 48*s*Y + 1600*s + 72*Y - 896)
P=sp.Poly(sp.expand(B),X,Y)
for mon,c in P.terms(): print(mon, sp.factor(c))
