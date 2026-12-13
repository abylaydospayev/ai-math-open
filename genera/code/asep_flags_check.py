# (A) tau-(star): sum_s sgn s prod_{i<j} f(e_sj,e_si) G(e_s) = (-1)^{k(k-1)/2} Delta/prod(1-e), G(e)=e1^{k-1}..e_{k-1}/prod_j(1-e1..ej)
# (B) q-Macdonald: sum_{|C|=r} prod_{c in C,d notin C} f(e_d,e_c)/(e_c-e_d) = [n,r]_tau
# (C) flags/rectangular at tau: E_step[[N_a,k1][N_0-k1,k2-k1]]_tau (ASEP right 1,left tau) vs
#     1/(k1!(k2-k1)!) CT[ prod_{same block,i!=j} G(i,j) prod_{i in A,j in B} G(i,j) prod_{A} e^a prod e^{t eps}/((1-e)(1-tau e)) ]
#     G(i,j)=(e_j-e_i)/f(e_i,e_j),  f(a,b)=1+tau ab-(1+tau)a,  eps=1/e+tau e-1-tau
import sympy as sp, itertools, sys
tau=sp.symbols('tau')
f=lambda a,b:1+tau*a*b-(1+tau)*a
def qb(n,k,t=tau):
    if k<0 or k>n: return 0
    r=sp.Integer(1)
    for i in range(k): r*=(1-t**(n-i))/(1-t**(i+1))
    return sp.cancel(r)
def perm_sign(p):
    s=1;p=list(p)
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: s=-s
    return s
for k in (2,3):
    e=sp.symbols('e0:%d'%k)
    def G(v):
        num=sp.prod([v[i]**(k-1-i) for i in range(k)]); den=sp.prod([1-sp.prod(v[:j+1]) for j in range(k)])
        return num/den
    L=0
    for s in itertools.permutations(range(k)):
        v=[e[i] for i in s]
        L+=perm_sign(s)*sp.prod([f(v[j],v[i]) for i in range(k) for j in range(i+1,k)])*G(v)
    D=sp.prod([e[j]-e[i] for i in range(k) for j in range(i+1,k)])
    R=(-1)**(k*(k-1)//2)*D/sp.prod([1-x for x in e])
    print('(A) tau-star k=%d:'%k, sp.simplify(sp.together(L-R))==0)
for n in range(1,5):
    e=sp.symbols('e0:%d'%n)
    for r in range(n+1):
        S=0
        for C in itertools.combinations(range(n),r):
            S+=sp.prod([f(e[d],e[c])/(e[c]-e[d]) for c in C for d in range(n) if d not in C])
        assert sp.simplify(sp.together(S)-qb(n,r))==0,(n,r)
print('(B) q-Macdonald n<=4 ok')
def asep_joint(tv,a,k1,k2,nmax):
    W=nmax+a+1
    dist={frozenset(range(-W,1)):sp.Integer(1)}; out=[]
    for n in range(nmax+1):
        tot=0
        for c,v in dist.items():
            N0=len([s for s in c if s>0]); Na=len([s for s in c if s>a])
            tot+=v*qb(Na,k1,tv)*qb(N0-k1,k2-k1,tv)
        out.append(sp.nsimplify(tot))
        nd={}
        for c,v in dist.items():
            for z in range(-W-1,W+1):
                A_,B_=(z in c),(z+1 in c)
                if A_ and not B_: r=1; c2=(c-{z})|{z+1}
                elif B_ and not A_: r=tv; c2=(c-{z+1})|{z}
                else: continue
                nd[c2]=nd.get(c2,0)+r*v; nd[c]=nd.get(c,0)-r*v
        dist={c:sp.expand(v) for c,v in nd.items() if sp.expand(v)!=0}
    return out
def formula(tv,a,k1,k2,nmax):
    k=k2; e=sp.symbols('e0:%d'%k); A=range(k1); B=range(k1,k2)
    ff=lambda x,y:1+tv*x*y-(1+tv)*x
    Gf=lambda i,j:(e[j]-e[i])/ff(e[i],e[j])
    P=sp.Integer(1)
    for blk in (A,B):
        for i in blk:
            for j in blk:
                if i!=j: P*=Gf(i,j)
    for i in A:
        for j in B: P*=Gf(i,j)
    for i in A: P*=e[i]**a
    for i in range(k): P/=((1-e[i])*(1-tv*e[i]))
    S=sum(1/x+tv*x-1-tv for x in e); out=[]
    for n in range(nmax+1):
        ex=P*S**n
        for x in e: ex=sp.residue(ex,x,0)
        out.append(sp.nsimplify(sp.simplify(ex/(sp.factorial(k1)*sp.factorial(k2-k1)))))
    return out
nmax=int(sys.argv[1]) if len(sys.argv)>1 else 5
for tv in (sp.Rational(1,3),sp.Integer(-2)):
  for (a,k1,k2) in [(1,1,1),(2,1,1),(1,1,2),(1,0,2),(2,1,2),(1,2,2)]:
    if k2==2 and a==2 and nmax>6: continue
    Agen=asep_joint(tv,a,k1,k2,nmax); F=formula(tv,a,k1,k2,nmax)
    print('(C) tau',tv,'(a,k1,k2)',(a,k1,k2),'match' if Agen==F else 'MISMATCH', Agen)
