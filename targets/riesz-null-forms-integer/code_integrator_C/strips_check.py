# Curated by Paata Ivanisvili
"""Exact checks for note_strips_second_proof.md (rational arithmetic, standard library only).   usage: python3 strips_check.py
Part 1: conditions (M1), (M2) of Lemma 2.2 of blind_reconstruction_A.md for the 17 kernels B=VL in ../code_fixed_d, and the sum of B over the vertices.
Part 2: the pairs that follow from (a), (b) of the note are those of Theorem 2(iii) and of Table 1 on the sheets N041, N045 (non-integer s, d<=320; every condition depends only on d and on the unit interval that contains s)."""
import json,glob,os,re
from fractions import Fraction as Fr
HERE=os.path.dirname(os.path.abspath(__file__)); D1=dict(zip(range(16,33),[300,180,124,104,90,82,77,73,70,68,66,65,65,64,64,64,64]))
DPQ=(((1,-1,0),1),((-1,1,0),1),((-1,-1,2),1),((0,0,0),-2),((-1,0,1),-2),((0,-1,1),-2))      # D/(PQ), D=(P+Q-R)^2-4PQ
def kernel(J):
    """coefficients of P^a Q^b R^c in B=VL, V=P d_P-Q d_Q+(P-Q)d_R (V kills D and PQ)"""
    H=(Fr(J['s'])+1)/2; B={}
    for k,u,v,x in J['beta']:
        u,v,x=Fr(u),Fr(v),Fr(x); c=1-u-v; E={}; assert u>v>=0 and u+v<=H+k
        for a,b,sg in ((u-H,v-H,1),(v-H,u-H,-1)):
            for key,y in (((a,b,c),sg*(a-b)),((a+1,b,c-1),sg*c),((a,b+1,c-1),-sg*c)): E[key]=E.get(key,0)+y
        for _ in range(k):
            F={}
            for (a,b,e),y in E.items():
                for (i,j,l),z in DPQ: F[a+i,b+j,e+l]=F.get((a+i,b+j,e+l),0)+y*z
            E=F
        for key,y in E.items(): B[key]=B.get(key,0)+x*y
    return H,{t:y for t,y in B.items() if y!=0}
def part1():
    for f in sorted(glob.glob(os.path.join(HERE,'..','code_fixed_d','f*.json'))):
        J=json.load(open(f)); m=int(Fr(J['s'])); H,B=kernel(J); n1=n2=0; assert D1[m]==J['d']
        assert all(B.get((b,a,c))==y for (a,b,c),y in B.items())
        S={}                                        # B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = 2(m-1)p_m, p_m=(1/2) sum (P+Q-R)(PQ)^(-H); exponents of (P,Q,R)
        for (a,b,c),y in B.items():
            for t in ((a,b,c),(a,c,b),(c,a,b)): S[t]=S.get(t,0)+y
        T={}; g=Fr(m-1)
        for i,j in ((0,1),(0,2),(1,2)):
            h=3-i-j
            for q,sg in ((i,1),(j,1),(h,-1)):
                t=[Fr(0)]*3; t[i]-=H; t[j]-=H; t[q]+=1; T[tuple(t)]=T.get(tuple(t),0)+sg*g
        assert {t:y for t,y in S.items() if y!=0}==T
        for e in {a for a,_,_ in B if a<1-H}:
            for n in range(int(-(-2*(1-H-e)//1))):
                assert sum(y*c**n for (a,b,c),y in B.items() if a==e)==0; n1+=1
        for e in {c for _,_,c in B if c<1-H}:
            for n in range(int(-(-2*(1-H-e)//1))):
                assert sum(y*a**n for (a,b,c),y in B.items() if c==e)==0; n2+=1
        print('(%d,%d): %d monomials; sum over the vertices = %d p_%d; (M1): %d conditions, (M2): %d conditions, all hold exactly'%(m,J['d'],len(B),2*(m-1),m,n1,n2),flush=True)
def intpair(n,d): k=min(n,d-n); return 1<n<d and (k<=15 or (k in D1 and d<=D1[k]))          # Theorem 2(i)
def part2(N=320):
    cnt=0
    for d in range(3,N+1):
        for c in range(2,d+1):                      # c-1<s<c, so c=ceil(s); floor(d-s)=d-c
            a=intpair(c+1,d+2); b=c in D1 and d+2<=D1[c]; M=min(c,d-c+1)
            iii=any((c<=m-1 and d-c<=D1[m]-m-1) or (c<=D1[m]-m-1 and d-c<=m-1) for m in D1)        # s<=m-1 and d-s<=d_1-m, or s<=d_1-m-1 and d-s<=m
            sheet=d<=62 or M<=15 or (M in D1 and d<=D1[M]-2)
            assert a==(iii or intpair(c+1,d+2) and min(c+1,d+1-c)<=15); assert not iii or a
            assert sheet==(a or b or M<=15); cnt+=1
            if 63<=d and M in D1 and sheet: assert (a if c>d-c else b)      # strips: (a) for s>d-s, (b) for s<d-s
    print('regions: %d cases (d<=%d), no difference'%(cnt,N))
part1(); part2()
