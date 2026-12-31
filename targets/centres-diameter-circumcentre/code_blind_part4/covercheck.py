# Curated by Paata Ivanisvili
# Checks that the accepted cells of a log cover the domain max(a0,a1)<=a3<=pi/2-a1/2, A<=a1<=B : exact sweep over the a1-breakpoints (the cells are products of intervals).
import sys,math
def cells(fn): return [tuple(float(x) for x in l.split()[1:5]) for l in open(fn) if l.startswith('OK ') and l.split()[1][0].isdigit()]
def check(C,A,B,a0,top=lambda y:math.pi/2-y/2):
    xs=sorted({A,B}|{c[0] for c in C if A<c[0]<B}|{c[1] for c in C if A<c[1]<B}); bad=[]
    for u,v in zip(xs,xs[1:]): # a1 in [u,v]: needed a3 from max(a0,u) (for a1=u) to top(u)
        z=max(a0,u); e=top(u)
        for x1,y1,x3,y3 in sorted([c for c in C if c[0]<=u+1e-9 and c[1]>=v-1e-9],key=lambda c:c[2]):
            if x3<=z+1e-9: z=max(z,y3)
        if z<e-1e-5: bad.append((u,v,z,e))
    return len(xs)-1,bad
if __name__=='__main__':
    C=[]
    for f in sys.argv[4:]: C+=cells(f)
    print('cells',len(C),'strips, gaps:',check(C,float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3])))
