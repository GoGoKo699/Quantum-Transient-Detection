from math import comb,log
def h(x):
    return -x*log(x)-(1-x)*log(1-x) if x else 0
v=.21*log(7/3)**2+.25*log(4)**2
for n in (8,32,128):
    mass=mu=m2=0.
    for r in range(n//2+1):
        l=n-2*r
        mult=comb(n,r)-(comb(n,r-1) if r else 0)
        for k in range(l+1):
            # Spin sector: determinant power times symmetric power.
            p=mult*.21**r*sum(comb(l-k,j)*comb(k,j)*.5**(l-2*j)*.2**(2*j)
                             for j in range(min(k,l-k)+1))
            z=-n*h(r/n)-(r+k)*log(.2)-(n-r-k)*log(.8)
            mass+=p
            mu+=p*z
            m2+=p*z*z
    assert abs(mass-1)<1e-10
    var=(m2-mu**2)/n
    print(n,round(var,6))
assert abs(var-v)<.01
