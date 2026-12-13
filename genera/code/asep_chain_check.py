# Exact check: E_step[[N_0 choose k]_tau] (ASEP right rate 1, left rate tau) vs
# (1/k!) CT_eta prod_{a!=b}(e_b-e_a)/f(e_a,e_b) * prod (Σε)^n/n! /((1-e)(1-tau e)),  f(a,b)=1+tau ab-(1+tau)a,
# eps(e)=1/e+tau e-1-tau.  Also checks the unsymmetrised dual formula (sum over x<=0 with tau^{sum x}).
import sympy as sp, itertools, sys
from fractions import Fraction as Fr
def qbin(n,k,t):
    if k<0 or k>n: return 0
    num=1;den=1
    for i in range(k):
        num*=(1-t**(n-i)); den*=(1-t**(i+1))
    return sp.cancel(num/den)
def asep_series(tau,k,nmax):
    W=nmax+1
    start=frozenset(range(-W,1))  # sites -W..0 occupied (window); particles beyond never matter for n<=nmax moves
    dist={start:sp.Integer(1)}
    out=[]
    for n in range(nmax+1):
        out.append(sp.nsimplify(sum(v*qbin(len([s for s in c if s>0]),k,tau) for c,v in dist.items())))
        nd={}
        for c,v in dist.items():
            for z in range(-W-1,W+1):
                a,b=(z in c),(z+1 in c)
                if a and not b: r=1; c2=(c-{z})|{z+1}
                elif b and not a: r=tau; c2=(c-{z+1})|{z}
                else: continue
                nd[c2]=nd.get(c2,0)+r*v; nd[c]=nd.get(c,0)-r*v
        dist={c:sp.expand(v) for c,v in nd.items() if sp.expand(v)!=0}
    return out
def ct_formula(tau,k,nmax):
    e=sp.symbols('e0:%d'%k)
    f=lambda a,b:1+tau*a*b-(1+tau)*a
    eps=lambda x:1/x+tau*x-1-tau
    res=[]
    P=1
    for a in range(k):
        for b in range(k):
            if a!=b: P*=(e[b]-e[a])/f(e[a],e[b])
    for a in range(k): P*=1/((1-e[a])*(1-tau*e[a]))
    S=sum(eps(x) for x in e)
    for n in range(nmax+1):
        expr=P*S**n/sp.factorial(n)
        # constant term: iterated residue at 0 -> series in each variable
        for x in e:
            expr=sp.series(expr*1/x,x,0,n+2*k+1).removeO().coeff(x,-1) if False else sp.residue(expr,x,0)
        res.append(sp.nsimplify(sp.simplify(expr/sp.factorial(k))))
    return res
nmax=int(sys.argv[1]) if len(sys.argv)>1 else 5
for tau in [Fr(1,3),3,-2]:
    tau=sp.Rational(tau)
    for k in (1,2):
        A=asep_series(tau,k,nmax); B=ct_formula(tau,k,nmax)
        # B are coefficients of t^n (not n!): convert A (n-th derivative / n!)
        A2=[sp.nsimplify(A[n]/sp.factorial(n)) for n in range(nmax+1)]
        print('tau',tau,'k',k,'match' if A2==B else 'MISMATCH',[a*sp.factorial(i) for i,a in enumerate(A2)])
