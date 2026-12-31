# Detection at an unknown time

Under the null all n qubits independently have known full-rank state ρ. Under the alternative an arbitrary contiguous m of them have common state σ instead, independently. Fix σ in a known compact family of full-rank qubit states not commuting with ρ. The test uses the family and m, n, ρ, but need not know σ or the start. Define, in nats,

```math
D=\mathrm{Tr}\,\sigma(\log\sigma-\log\rho),\qquad
V=\mathrm{Tr}\,\sigma(\log\sigma-\log\rho-DI)^2.
```

Both are strictly positive. Write Φ for the standard normal distribution function. If $`\log n=mD+t\sqrt m+o(\sqrt m)`$ for fixed real t, then the optimal sum of false alarm and worst-start miss probabilities tends to

```math
\Phi(t/\sqrt V).
```

The lower bound allows joint readout knowing σ. The same streaming rule attains the limit for each σ in its corresponding regime. It stores $`O(\log m)`$ qubits and permits classical memory. The verdict need not localize the start. Classical feedback without quantum storage has limiting error sum one here.

## Trigger only when idle

Take blocks of $`k=\lceil C\log m\rceil`$ while idle. In each, measure X, Y and Z on roughly equal thirds. Trigger if the estimated Bloch vector is farther than half the minimum family separation from the background vector. By Hoeffding and a union bound, choose constant C making both pure-background and pure-signal block errors at most $`m^{-4}`$. A trigger starts a fresh verification of the next $`l=m-2k`$ specimens. Return to idle after verification and retain any positive verdict. Ignore unfinished blocks at the end.

For any start, a pure-background trigger occupying the apparatus at onset must have started within the preceding m slots. Conditional on starting any such pilot, its error probability is bounded as above. Thus the chance of a conflict is $`O(m^{-3})`$ regardless of the length of the earlier record. Otherwise either the straddling pilot triggers or the first fully changed pilot does with high probability. In both cases l subsequent signal slots remain. This argument charges idle pilots too. No independence assumption about overlapping candidate starts is needed.

## A universal verification

Measure total spin J and the count K of excitations in the eigenbasis of ρ with eigenvalues $`r_0,r_1`$. These commute. Put $`a=l/2-J`$ and compute

```math
T=-lH(a/l)-(l-K)\log r_0-K\log r_1,
```

where H is binary entropy in nats. Accept a change for $`T\ge\log n+5\log m`$. Spin addition with one fresh qubit at a time implements the measurement. Measure the new spin label after each Clebsch–Gordan transform and keep only its magnetic register (at most l+1 levels) and the classical label. Each previous spin Casimir commutes with subsequent total spins and final magnetization, so discarding multiplicity does not affect the requested law. The resource is retained dimension, with ideal local rotations and unrestricted classical computation.

Under the null each joint outcome has probability

```math
\left[\binom la-\binom l{a-1}\right]r_0^{l-K}r_1^K\le e^{-T}.
```

Use zero for a binomial with negative lower entry. The multiplicity follows by subtracting successive magnetization dimensions, as each spin has one vector per allowed magnetic number. At most $`(l+1)^2`$ outcomes and at most n verification starts give vanishing false alarm by conditioning on the past at each start.

## Signal fluctuations

Let $`p\gt q`$ be the eigenvalues of σ. Temporarily consider J jointly with the count B of smaller-eigenvalue outcomes in the σ basis. Given a, $`B-a`$ has probabilities proportional to $`(q/p)^j`$ for integers from 0 to 2J by the same multiplicity argument. Thus $`B-a=O_{\mathrm P}(1)`$. The marginal B is binomial with parameters l and q. Taylor expansion about q gives

```math
-lH(a/l)=(l-B)\log p+B\log q+O_{\mathrm P}(1).
```

B and K need not commute. To justify using this replacement, let U be the exponential of iu times the first term of T divided by $`\sqrt l`$, and W its replacement from the right side without the remainder. They commute with each other. The displayed coupling implies the mean square of U minus W tends to zero under the product signal state, by boundedness. Cauchy–Schwarz in that state therefore permits replacing U by W on the left of the unitary exponential for the remaining term of T.

The resulting ordered characteristic function before centering is

```math
\left[\mathrm{Tr}\,\sigma e^{iu\log\sigma/\sqrt l}
 e^{-iu\log\rho/\sqrt l}\right]^l.
```

Inside the brackets the linear coefficient in $`iu/\sqrt l`$ is D and the quadratic coefficient is $`(D^2+V)/2`$ by cyclicity and commutation with σ of its logarithm. Bounded logarithms give a cubic remainder. Centering at lD now gives convergence to a normal law with variance V after division by $`\sqrt l`$. The pilot and threshold overheads are negligible on this scale. This proves the desired upper bound.

[Why neither timing nor classical feedback beats the bounds](analysis.md) · [Sources](../references/README.md) · [Overview](../README.md)

## The detection curve for several hidden bursts

For b separated bursts of fixed multiplicity, the optimal sum of false alarm and worst-case miss converges to the bth power of the single-burst Gaussian error, even against unrestricted joint measurements. See the [derivation and assumptions](several-bursts.md).
