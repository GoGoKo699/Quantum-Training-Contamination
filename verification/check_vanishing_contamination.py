"""Construct the three training swaps and three star swaps on four qudits."""
import numpy as np
from math import prod,factorial
from itertools import combinations
def tableaux(s):
    hooks=(w-j+sum(v>j for v in s[i+1:]) for i,w in enumerate(s) for j in range(w))
    return factorial(sum(s))//prod(hooks)

n,d=3,4
D=d**(n+1)
I=np.eye(D)
def swap(i,j):
    return I[np.arange(D).reshape((d,)*(n+1)).swapaxes(i,j).ravel()]
A=sum(swap(i,j) for i,j in combinations(range(n),2))
J=sum(swap(i,n) for i in range(n))
assert np.linalg.norm(A@J-J@A)<1e-10
# The training content sum is -3, 0 or 3. Its coefficient 10 separates it from J.
values,U=np.linalg.eigh(10*A+J)
train=np.array([.8,.1,.07,.03])
prob=np.kron(np.kron(np.kron(train,train),train),np.ones(d)/d)
weights=prob@(U**2)
for s,code in [((3,),30),((2,1),0),((1,1,1),-30)]:
    total=weights[abs(values-code)<4].sum()
    moment=tail=0
    for i,w in enumerate(s+(0,)):
        if i and w==s[i-1]:
            continue
        new=s[:i]+(w+1,)+s[i+1:]
        c=w-i
        observed=weights[abs(values-code-c)<1e-7].sum()/total
        mass=tableaux(new)/((n+1)*tableaux(s))
        assert abs(observed-mass*(1+c/d))<1e-10
        moment+=mass*c*c
        if i:
            tail+=mass*c*c
        print(s,c,round(observed,10))
    assert moment==n and tail<=n-s[0]+1
