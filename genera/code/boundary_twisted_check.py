# (d) check: for c != 2 the half-line kernel is a TWISTED Euler characteristic of the Lagrangian incidence:
#   sum_m t^m/m! int_{W^sym_k(m)} c(TW) prod_b Phi_c(x_b) = e^{2t} 2^{-k} H_k(t;c,0),  Phi_c(x) = c(1+2x)/(2(1+cx)) = g(cx)/g(2x),
# LHS by Sym-D (equivariant residue, x = a u) with the insertion; RHS by Theorem F (nested residue). Uses ../gen code read-only.
import sys; sys.path.insert(0,'../gen')
from fractions import Fraction
from math import factorial, comb
import sym_residue as S, halfline_formula as HF
import sympy as sp
def chi_res_twisted(k,m,cc):
    D=m-k*(k+1)//2
    if D<0: return 0
    cap=tuple([D]+[m-1]*k); nv=k+1
    one={tuple([0]*nv):Fraction(1)}
    def var(i):
        e=[0]*nv; e[i]=1; return {tuple(e):Fraction(1)}
    a=var(0); u=[var(i+1) for i in range(k)]
    V=dict(one)
    for b in range(k):
        for c in range(k):
            if b==c: continue
            d=S.padd(u[b],u[c],-1); V=S.pmul(V,d,cap); V=S.pmul(V,S.inv_one_minus(S.scal(S.pmul(a,d,cap),-1),cap),cap)
    for b in range(k):
        for c in range(b+1,k):
            ssum=S.padd(u[b],u[c])
            V=S.pmul(V,S.padd(one,S.pmul(a,S.padd(ssum,S.scal(one,2),-1),cap)),cap)
            V=S.scal(S.pmul(V,S.inv_one_minus(S.scal(ssum,Fraction(1,2)),cap),cap),Fraction(-1,2))
    prod_u=dict(one); prod_r=dict(one)
    for b in range(k):
        prod_u=S.pmul(prod_u,u[b],cap); um2=S.padd(u[b],S.scal(one,2),-1)
        r=S.pmul(um2,S.padd(one,S.pmul(a,u[b],cap)),cap); r=S.pmul(r,S.inv_one_minus(S.scal(S.pmul(a,um2,cap),-1),cap),cap)
        prod_r=S.pmul(prod_r,r,cap)
    N=S.scal(S.padd(S.pmul(S.padd(one,S.scal(a,2)),prod_u,cap),S.pmul(S.padd(one,S.scal(a,-2)),prod_r,cap),-1),Fraction(1,2))
    P=V
    for b in range(k):   # insertion Phi_c(a u_b)
        au=S.pmul(a,u[b],cap)
        P=S.pmul(P,S.scal(S.padd(one,S.scal(au,2)),Fraction(cc)/2),cap)
        P=S.pmul(P,S.inv_one_minus(S.scal(au,-Fraction(cc)),cap),cap)
    for _ in range(m): P=S.pmul(P,N,cap)
    return P.get(cap,0)/factorial(k)
Dk={1:HF.D1,2:HF.D2}
ok=True
for k,mmax in ((1,7),(2,6)):
    for cc in (Fraction(1),Fraction(3),Fraction(1,2),Fraction(2)):
        csym=sp.Rational(cc.numerator,cc.denominator)
        Dn=[0]+[sp.nsimplify(Dk[k](n,csym)) for n in range(1,mmax+1)]
        for m in range(1,mmax+1):
            rhs=sum(comb(m,j)*2**(m-j)*Dn[j] for j in range(m+1))/sp.Integer(2**k)
            lhs=Fraction(chi_res_twisted(k,m,cc)); lhs=sp.Rational(lhs.numerator,lhs.denominator)
            good=sp.simplify(lhs-rhs)==0; ok&=good
            print('k',k,'c',cc,'m',m,'twistedSymD',lhs,'F',rhs,'ok' if good else 'MISMATCH',flush=True)
print('ALL OK' if ok else 'FAIL')
