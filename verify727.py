#!/usr/bin/env python3
"""Independent check via Legendre's formula (not Kummer carries):
brute counts k=2..5 for n<=100000; verify every solution line in census.log."""
import re,sys
def vp_fact(m,p):
    s=0
    while m:m//=p;s+=m
    return s
def primes_upto(n):
    sieve=[True]*(n+1);ps=[]
    for i in range(2,n+1):
        if sieve[i]:
            ps.append(i)
            for j in range(i*i,n+1,i):sieve[j]=False
    return ps
PR=primes_upto(100000)
def holds(n,k):
    # ((n+k)!)^2 | (2n)! iff (prod_{i=1..k}(n+i))^2 | C(2n,n);
    # only primes dividing the product matter. v_p(C) by Legendre.
    exps={}
    for i in range(1,k+1):
        x=n+i
        for p in PR:
            if p*p>x:break
            while x%p==0:exps[p]=exps.get(p,0)+1;x//=p
        if x>1:exps[x]=exps.get(x,0)+1
    for p,e in exps.items():
        if vp_fact(2*n,p)-2*vp_fact(n,p)<2*e:return False
    return True
def kmax(n):
    k=0
    while k<10 and holds(n,k+1):k+=1
    return k
cnt={k:0 for k in range(2,6)}
for n in range(1,100001):
    km=kmax(n)
    for k in range(2,6):
        if km>=k:cnt[k]+=1
print("brute counts n<=100000:",cnt)
log=open(sys.argv[1] if len(sys.argv)>1 else 'census.log').read()
m=re.search(r'checkpoint N=100000 counts k=2\.\.10:((?: \d+)+)',log)
assert m,"checkpoint missing"
vals=list(map(int,m.group(1).split()))
assert vals[:4]==[cnt[k] for k in range(2,6)],(vals,cnt)
assert vals[0]==913,"OEIS A389396 control: 913 values <=10^5 for k=2"
print("checkpoint + OEIS A389396 control (913) OK")
sols=[(int(a),int(b)) for a,b in re.findall(r'sol n=(\d+) kmax=(\d+)',log)]
for n,km in sols:
    assert holds(n,km),(n,km)
    if km<10:assert not holds(n,km+1),(n,km)
print(f"solution lines verified by Legendre: {len(sols)}")
for k in range(4,8):
    mm=re.search(rf'k={k} count=(\d+) first=(\d+) last=(\d+)',log)
    c=sum(1 for n,km in sols if km>=k)
    assert int(mm.group(1))==c,(k,mm.group(1),c)
print("k=4..7 counts match solution list OK")
print("PASS")
