# Curated by Paata Ivanisvili
# coverage of the verified tasks: for every node and every s in the interval all scales of both centres; ends X -34, I 27, O -40; matrices
import re,sys
from fractions import Fraction as F
def parse(files):
    J=[]
    for f in files:
        t=open(f).read(); 
        for b in re.split(r'(?m)^# ',t)[1:]:
            L=b.strip().split('\n'); a=L[0].split(); ex=[l for l in L if l.startswith('exit')]; J.append((a,bool(ex) and ex[0]=='exit 0' and any(' VERIFIED' in l and 'NOT' not in l for l in L)))
    return J
def cover(pre,files):
    J=parse(files); res=[]
    for n in '0abi':
        nm=f'{pre}_{n}.txt'
        for c,rng in ((0,range(-40,27)),(1,range(-34,-1))):
            for m in rng:
                iv=sorted((F(int(a[6]),int(a[5])),F(int(a[7]),int(a[5]))) for a,ok in J if ok and a[0]==nm and a[1]=='B' and int(a[2])==c and int(a[3])<=m<=int(a[4])); x=F(0)
                for l,r in iv:
                    if l<=x: x=max(x,r)
                if x<1: res.append((nm,c,m,'covered only up to',float(x)))
        for md,m in (('X','-34'),('I','27'),('O','-40')):
            if not any(ok and a[0]==nm and a[1]==md and a[2]==m for a,ok in J): res.append((nm,md,'missing'))
    for a_,b_ in (('0','a'),('a','b'),('b','i')):
        if not any(ok and a[0]==f'{pre}_{a_}.txt' and a[1]=='M' and a[2]==f'{pre}_{b_}.txt' for a,ok in J): res.append(('M',a_,b_,'missing'))
    print(pre,'tasks',len(J),'verified',sum(ok for _,ok in J),'gaps:',res if res else 'none')
if __name__=='__main__': cover('B2',['/tmp/H2/log_B2.txt','/tmp/H2/log_B2_extra.txt']); cover('B2',['/tmp/H2/log_B2.txt']); cover('B3',['/tmp/H2/log_B3.txt'])
