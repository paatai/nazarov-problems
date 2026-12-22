from verify2 import *   # reruns nothing heavy: verify2 executes its checks first (fast)
print("---- predecessor, beta=1/2 (Prop. 6.2)")
q=lambda y: Q(y)
# (6.8): g_{Q,1}(1/4,y)>0 on [1/4,1/2]
def gq(Y): return 1/(2*Q(Y))-(a0-a1/2+4*a1*Y)-1/(8*Q(Y)**3)/16
def dgq(Y): return -dQ(Y)/(2*Q(Y)**2)-4*a1+3*dQ(Y)/(8*Q(Y)**4)/16
prove("(6.8) g_{Q,1,1/2}(1/4,y)",[one(gq,dgq)],none,(f(0),f(0),f(1,4),half),1e-3)
def g2(b):
    g=lambda h,y: -12*a1*h*h+(2*a0+8*a1*y)*h-6*a1*Q(y)**2
    return enclose(b,g(b.x,b.y),-24*a1*b.X+2*a0+8*a1*b.Y,8*a1*b.X-12*a1*Q(b.Y)*dQ(b.Y))
prove("(6.12) g_{Q,2,1/2}(h,y)",[lift(g2)],none,(f(1,4),half,f(1,4),half),1e-2)
p14=lambda y: 4*a1/64-(a0+4*a1*y)/16+6*a1*Q(y)**2/4-(2*a0+8*a1*y)*Q(y)**2+Q(y)
dp14=lambda y: -a1/4+3*a1*Q(y)*dQ(y)-8*a1*Q(y)**2-2*(2*a0+8*a1*y)*Q(y)*dQ(y)+dQ(y)
prove("p_y(1/4) (second claim of Lemma 6.4)",[one(p14,dp14)],none,(f(0),f(0),f(1,4),half),1e-3)
u1=arb(63)/64; print("f'(63/64) <= 1+(sqrt2-1)J'(63/64)-Q'(1/2) =",1+(S2-1)*dJ(u1)-dQ(H))
