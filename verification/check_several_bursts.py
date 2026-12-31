"""A noncommuting two-region test with directly computed conditional effects."""
import numpy as np
from functools import reduce
def tensor(*states):
    return reduce(np.kron,states)
m=3
rho=np.diag([.8,.2])
sigma=np.array([[.5,.1],[.1,.5]])
r=tensor(*([rho]*m))
s=tensor(*([sigma]*m))
v=np.ones(8)/np.sqrt(8)
P=np.outer(v,v)
I=np.eye(8)
Q=I-P
null=tensor(r,r)
alt=(tensor(r,s)+tensor(s,r))/2
fail=tensor(Q,Q)
def tr(a,b):
    return np.einsum('ij,ji->',a,b)
def condition(F):
    return np.einsum('ijkl,lj->ik',F.reshape(8,8,8,8),r)
# The global decision accepts if any candidate projected onto v.
p=1-tr(null,fail)**2
for j,other in enumerate([null,alt]):
    F=np.eye(64)-tr(other,fail)*fail
    assert abs(tr(null,F)-p)<1e-12
    A=condition(F)-p*I
    eig,U=np.linalg.eigh(A)
    assert abs(eig[-1]-(1-p))<1e-12
    R=U[:,eig>1/m]@U[:,eig>1/m].T
    assert 2*tr(r,A@A)<=p*(1-p)+1e-12
    assert np.linalg.eigvalsh(I/m+(1-p)*R-A).min()>-1e-12
    q=tr(alt,F)
    assert abs((1-q)/(1-p)-(1-tr(s,P))/(1-tr(r,P)))<1e-12
    print(j+1,'null mean',round(p,9),'largest centered eigenvalue',round(eig[-1],9))
    p=q
assert abs(1-p-((1-.6**m)*(1-.5**m))**2)<1e-12
