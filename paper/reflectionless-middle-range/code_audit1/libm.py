# Curated by Paata Ivanisvili. Errors of the library functions (rounding to nearest) that program 1 encloses with 2^-50, at random points.
import math, random
from mpmath import mp, mpf
mp.prec=160; random.seed(5); N=60000
def test(name,f,g,gen,rel):
    w=0
    for _ in range(N):
        x=gen(); a=mpf(f(x)); b=g(mpf(x)); e=abs(a-b)/(abs(b) if rel else 1)
        if e>w: w=e
    print(name,'largest','relative' if rel else 'absolute','error / 2^-50 = %.4f'%float(w*2**50))
test('exp',math.exp,mp.exp,lambda:random.uniform(-250,30),True)
test('log',math.log,mp.log,lambda:math.exp(random.uniform(-90,8)),True)
test('log near 1',math.log,mp.log,lambda:1+random.choice([-1,1])*10**random.uniform(-12,-1),True)
test('sin',math.sin,mp.sin,lambda:random.uniform(0,3.3),False)
test('cos',math.cos,mp.cos,lambda:random.uniform(0,3.3),False)
test('sqrt',math.sqrt,mp.sqrt,lambda:math.exp(random.uniform(-60,30)),True)
