"""Check symmetric weights, strip cross term and the auxiliary Choi effect."""
from itertools import combinations
from math import comb, log
import numpy as np


def power(a, z):
    p, u = np.linalg.eigh(a)
    assert min(p) > 0
    return (u * p**z) @ u.conj().T


def random_matrix(n, m):
    return rng.normal(size=(n, m)) + 1j*rng.normal(size=(n, m))


def density(n):
    a = random_matrix(n, n)
    a = a @ a.conj().T
    return a / np.trace(a)


for d in range(2, 5):
    b = d*d+d-2
    for r in range(1, d):
        assert b+1-(r-1) > d*d
        for sites in combinations(range(b+1), r):
            mat = [[sum((-1)**q * comb(i, q) * comb(b-i, j-q)
                        for q in range(j+1)) for i in sites] for j in range(r)]
            assert np.linalg.matrix_rank(mat) == r

rng = np.random.default_rng(49152)
A = density(4)
B = np.diag([.8,.2,8e-12,2e-12])/(1+1e-11)
u = np.linalg.qr(random_matrix(6, 4))[0]
ks = np.split(u, 3)
t = .71
alpha = 1.017
theta = 1-1/alpha


def tilted(a, b):
    root = power(b, -theta/2)
    return power(root @ a @ root, alpha)


for B in (B, density(4)):
    q = tilted(A, B)
    P = q / np.trace(q)
    out = [(k @ A @ k.conj().T, k @ B @ k.conj().T) for k in ks]
    qs = [tilted(a, b) for a, b in out]
    total = sum(np.trace(qi) for qi in qs)
    residual = 0
    f = 0
    for k, (_, bp), qi in zip(ks, out, qs):
        R = power(bp, -1j*t/2)
        V = R @ power(qi/total, 1j*t) @ R
        U = power(B, 1j*t/2)
        residual += np.linalg.norm(V @ k @ U @ power(P, .5-1j*t)
                                   - k @ U.conj().T @ power(P, .5))**2
        f += np.trace(V @ k @ U @ power(P, 1-1j*t) @ U @ k.conj().T)
    assert abs(residual - 2*(1-f.real)) < 1e-7

tau, F, G = density(2), density(2), density(3)
v = np.linalg.qr(random_matrix(6, 2))[0]
ks = np.split(v, 2)
def dual(m):
    return sum(k.conj().T @ m @ k for k in ks)


J = sum(np.outer(k.ravel(), k.ravel().conj()) for k in ks)/2
L = np.kron(G, np.eye(2))-np.kron(np.eye(3), F.T)
E = L @ np.kron(np.eye(3), tau.T) @ L
assert np.min(np.linalg.eigvalsh(E)) >= -1e-12
assert np.max(np.linalg.eigvalsh(E)) <= 1+1e-12
val = np.trace(tau @ (dual(G @ G) - dual(G) @ F - F @ dual(G) + F @ F))
assert abs(val-2*np.trace(J @ E)) < 1e-12
assert val.real >= np.trace(tau @ (dual(G)-F)).real**2 - 1e-12
D = .7*log(.7)+.3*log(.3)-.5*log(.16)
print("D =", D, " Symmetric minors, strip residual and Choi effect passed.")
