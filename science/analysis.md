# Why neither timing nor classical feedback beats the bounds

## Joint lower bound

Restrict to $`M=\lfloor n/m\rfloor`$ disjoint candidate intervals and average their misses. For a global change effect F of null mean α, condition F onto each candidate block by inserting the null state on every other site. Write the result as $`\alpha I+A_i`$. In the operator inner product weighted by the null product state, the lifted centered blocks are mutually orthogonal. Each is the projection of the centered effect onto a single-block space of zero-mean operators. Therefore

```math
\sum_i\mathrm{Tr}(\rho^{\otimes m} A_i^2)\le\alpha(1-\alpha).
```

This also follows by expanding the squared norm of the centered effect minus their sum. Each $`A_i\le I`$. Project onto its eigenvalues above $`1/m`$ to get $`P_i`$. Then $`A_i\le P_i+I/m`$. The average projector (identify the m-site spaces) has null probability at most $`m^2/M`$ by the preceding bound. Its signal probability plus $`1/m`$ bounds the average detection probability minus α.

Apply the [second-order binary testing theorem](../references/README.md) with signal as the state to accept and background as the exponentially suppressed alternative. Here $`-\log(m^2/M)=mD+t\sqrt m+o(\sqrt m)`$. Hence this single-block signal probability is at most $`1-\Phi(t/\sqrt V)+o(1)`$. This establishes the collective lower bound.

## Immediate adaptive measurements

Let d be the best single-copy measured relative entropy of σ against ρ. Then $`d\lt D`$ by strictness for a noncommuting full-rank pair. One direct justification uses the classical variational formula. Optimizing positive outcome weights and applying operator concavity of log to the POVM gives

```math
d=\sup_{H=H^\dagger}\{\mathrm{Tr}\,\sigma H-\log\mathrm{Tr}(\rho e^H)\}.
```

Spectral measurement attains each trial value. Normalize the trace inside the log to one. Full rank bounds H above, and σ full rank excludes an eigenvalue tending to negative infinity at the maximum. Golden–Thompson and the Gibbs variational principle bound this optimum by D. Equality would require H commuting with ρ and $`H=\log\sigma-\log\rho`$ up to a scalar, impossible here.

For each disjoint interval let $`L_i`$ be its likelihood ratio against the null on the adaptive transcript. Only the interval contributes factors because each later measurement choice is fixed by the same observed past. The log increments are uniformly bounded by full rank, and under the corresponding change have conditional mean at most d. For $`d\lt b\lt D`$, Azuma's inequality gives exponentially small changed probability of $`L_i\gt e^{mb}`$ uniformly over prehistories.

Under the null, truncate each ratio to zero above that cap. Its conditional mean given the past differs from one by at most the same exponential tail by change of measure. Its second moment is at most the cap. Subtract those conditional means. These are martingale differences, so their average has variance at most $`e^{mb}/M=o(1)`$. Restoring the discarded tail costs vanishing mean absolute error. Thus the average likelihood tends to one in null L¹. Even testing against the mixture gives error sum approaching one. This argument covers arbitrary adaptive classical records and destructive single-qubit measurements.

[Main theorem](results.md) · [Sources](../references/README.md) · [Overview](../README.md)
