# Curated by Paata Ivanisvili
"""Paper audit 2: do the own verifiers reject wrong sets of multipliers?  Every 12th element of the list for n = 12 and n = 7, changed in several ways.
   own_P_small is own_P.cpp compiled with limit=30000 instead of 60000000 (a set that needs more boxes counts as rejected)."""
import subprocess,sys
C='../code/'
def blocks(n):
    tok=[x for l in open(C+'certs_n%d.txt'%n) if l[0]!='#' for x in l.split()]; p=0
    while p<len(tok):
        I,J,M=map(int,tok[p+3:p+6]); m=6+4+4+32+8+6+3*I+2*J+3*M; yield tok[p:p+m]; p+=m
def sc(b,idx,f):
    b=b[:]
    for i in idx: b[i]=repr(float(b[i])*f)
    return b
S=14+32; ways={'none':lambda b:b,'R*1.08':lambda b:sc(b,[9],1.08),'r*0.92':lambda b:sc(b,[8],.92),'-sigma':lambda b:sc(b,range(S,S+4),-1),'-tau':lambda b:sc(b,range(S+4,S+8),-1),'Z*1.3':lambda b:sc(b,[S+9],1.3),'T1*0.5':lambda b:sc(b,range(30,46),.5),'eta-|eta|*0.2':lambda b:sc(b,[S+8],.8 if float(b[S+8])>0 else 1.2)}
for n in (12,7):
    B=list(blocks(n))[::12]
    for name,f in ways.items():
        t='\n'.join(' '.join(f(b)) for b in B)+'\n'; open('mut.txt','w').write(t)
        try: a=subprocess.run(['nice','-n','10','./own_P_small'],input=t,capture_output=True,text=True,timeout=100).stdout.strip().split('\n'); okP=[l.endswith(' OK') for l in a[:-1]]
        except subprocess.TimeoutExpired: okP=[]
        s=subprocess.run(['nice','-n','10','python3','own_S.py','mut.txt'],capture_output=True,text=True).stdout.strip().split('\n'); bad={int(l.split()[1]) for l in s[:-1]}; both=[p and (i+1) not in bad for i,p in enumerate(okP)]
        print('n=%d %-14s (P) accepted %d of %d, (S) accepted %d, both %d'%(n,name,sum(okP),len(B),len(B)-len(bad),sum(both))); sys.stdout.flush()
