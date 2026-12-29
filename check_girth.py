"""Finite sanity checks for girth.md. Neither test is used in the proof."""
from itertools import product
from math import isqrt

def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))

def projection(p,h):
    assert prime(p) and p>4*h
    squares={x*x%p:x for x in range(p)}
    def inv(x):
        return pow(x,-1,p)
    hits=[0]*4
    for a,b,c in product(range(-h,h+1),repeat=3):
        d=-a-b-c
        if abs(d)>h or a*b*c*d==0:continue
        actual=set()
        for x in range(2,p):
            y=(-(a*x+b)*inv(d))%p
            if y not in (0,1,x) and (a*x*x+b+d*y*y)%p==0:actual.add(x)
        D=a*b*c*d
        if D<0:
            hits[0]+=len(actual)
            continue
        if a+d==0:
            roots={(-b*(b+d)*inv(2*a*b))%p}
            kind=1
        elif D%p in squares:
            t=squares[D%p]
            roots={((-a*b+z)*inv(a*(a+d)))%p for z in (t,-t)}
            kind=2 if isqrt(D)**2==D else 3
        else:
            roots=set()
            kind=3
        pred={x for x in roots if x>1 and (-(a*x+b)*inv(d))%p not in (0,1,x)}
        assert actual==pred
        hits[kind]+=len(actual)
    print('p',p,'h',h,'normalized distinct solutions by branch',hits)

def cycle_test(r,p,arguments):
    assert prime(p)
    lam=[(2*r*r*i+i*i)%p for i in range(1,r+1)]
    assert len({(a+b)%p for a in lam for b in lam})==r*(r+1)//2
    def cyclic(seqs,k):
        for a in product(seqs,repeat=k):
            if all(a[i-1]!=x for i,x in enumerate(a)):yield a
    for k in (2,3,4):
        count=0
        for t in cyclic(lam,k):
            c=[t[i]-t[i-1] for i in range(k)]
            for a in cyclic(arguments,k):
                count+=1
                assert (sum(x*b for x,b in zip(a,c))%p or
                        sum(x*x*b for x,b in zip(a,c))%p)
        print('r',r,'p',p,'degree',len(arguments),'cycle length',k,'cases',count)
if __name__=='__main__':
    for p in [37,101,151,229]:projection(p,6)
    cycle_test(8,10009,[0,1,2,3,4,5])
