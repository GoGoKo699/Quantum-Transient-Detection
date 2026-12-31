# The detection curve for several hidden bursts

[Overview](../README.md) · [Starting result](results.md) · [Finite check](../verification/check_several_bursts.py)

Fix a positive integer b. In the [qubit stream model](results.md) place b intervals of length m with the same signal state σ and at least 3m background sites between consecutive intervals. The receiver need only say whether any change occurred. Keep the same family of signals, known full-rank background ρ and scaling

    log n = m D + t √m + o(√m).

Then the optimal error sum tends to Φ(t/√V)^b. One pass and O(log m) coherent qubits suffice. A global measurement knowing σ cannot lower the limit. The power is a consequence of the detection objective. It is not the probability of correctly locating every burst.

## The old trigger needs no new memory

Continue the [trigger and verification procedure](results.md) after every test, retaining a classical OR of its verdicts. The null bound is unchanged. Given the record through the end of the preceding burst, the apparatus clears any old verification within m slots. A conflicting background trigger at the next onset must occur within the preceding m sites, costing O(m⁻³) conditionally. A straddling pilot or the first full signal pilot then starts a clean verification with probability 1−o(1). The primary verification ends within the current burst, with miss at most Φ(t/√V)+o(1). These conditional bounds are uniform over earlier records because verification starts with fresh storage. Multiplication by the chain rule gives the upper bound. One can count a conflict or a missed pilot as a failed opportunity without conditioning later bounds on a particular verification outcome.

## A conditional bound on the extra power

Create b disjoint search regions of comparable length, with 3m guard sites between them. In each, choose independently and uniformly among M disjoint candidate blocks, with M asymptotic to n/(bm). A worst-case miss dominates the average for this prior. Change the regions one at a time from null to their mixture. For a fixed global binary effect let pⱼ be its probability after j changes.

At step j insert the prescribed states in all other regions, obtaining an effect with mean α = pⱼ₋₁ under the remaining region's null. Condition that effect on candidate i by inserting the null everywhere else in the region. Write it as α I + Aᵢ. The [orthogonal projection inequality](analysis.md) gives sum Tr(ρ^⊗m Aᵢ²) ≤ α(1−α). Let Pᵢ project onto eigenvalues of Aᵢ greater than 1/m. The crucial bound is

    Aᵢ ≤ I/m + (1−α) Pᵢ.

Indeed each conditioned effect is at most I. The mean of the Pᵢ, after identifying the candidate spaces, is a valid single-block test with null probability at most m²/M. By the same second-order testing theorem its power is at most 1−Φ(t/√V)+o(1), uniformly over the effect. Consequently

    1−pⱼ ≥ (1−pⱼ₋₁) [Φ(t/√V)−o(1)] − 1/m.

Iterating a fixed number of times gives p₀+1−pᵦ ≥ Φ(t/√V)^b−o(1). Dropping the factor 1−α would give only an additive union estimate and miss the limiting curve.
