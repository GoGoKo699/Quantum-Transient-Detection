# Why a fixed register loses the burst

Take ρ = diag(0.8, 0.2), σ = (I + 0.4X)/2 with X the Pauli matrix, and D = Tr σ(log σ − log ρ) = 0.3054264298… nats. A verifier sees m fresh independent qubits, all background ρ or all signal σ. Between arrivals it keeps an arbitrarily large classical record and a quantum register with a fixed number d of levels. Operations and feedback may depend on time and the record.

**Result.** At false-alarm probability at most exp(−mD − m^(1/3)), signal acceptance tends to zero exponentially. For d = 2 the loss is already uniform across every four fresh arrivals, even with collective access to those four. The proof also gives a converse for a burst at an unknown time. No numerical value for the gap is claimed.

The [rare-event benchmark](https://github.com/GoGoKo699/Quantum-Transient-Detection/blob/4151c1e186bbccf6c987efdaa775d50f8f8bc032/science/results.md) requires a fixed pair of states and one binary decision. The [symmetric-space obstruction](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/5fa10529ed23ebdb8e763760ba96ed47468015e3/science/information.md) uses three local derivatives at the mixed state. To pass from one problem to the other we need a divergence that controls rare probabilities and a new argument for small memory eigenvalues.

## Uniform loss on a block

Take d ≥ 2, padding smaller registers if needed, and b = d² + d − 2. Write S and R for b copies of σ and ρ respectively. For α > 1 put θ = 1 − 1/α and use the sandwiched Rényi divergence

    T(A,B) = B^(−θ/2) A B^(−θ/2)
    Q(A,B) = Tr T(A,B)^α
    Dα(A‖B) = log Q(A,B)/(α−1).

Inverse powers act on the support. For some α > 1 and η > 0, for every memory pair τ, ω with supp τ ⊆ supp ω, and every instrument N returning a classical label and at most d levels,

    Dα(N(τ⊗S) ‖ N(ω⊗R)) ≤ Dα(τ‖ω) + b(D−η).            (1)

It suffices to prove that the data-processing loss on A = τ⊗S and B = ω⊗R stays uniformly positive as α decreases to one. Indeed input divergences add and the fresh divergence per site tends to D by differentiation. Restrict the memory to the support of ω and approximate τ by a faithful mixture with ω. At fixed α and ω the divergence is continuous in τ in finite dimensions.

Refine the instrument to keep the Kraus index because discarding it can only decrease divergence. Normalize each nonzero Kraus matrix K to Hilbert–Schmidt norm one, absorbing its squared norm in a measure μ. Then ∫ K†K dμ = I and μ has mass at most d 2ᵇ. Finite lists suffice for a one-block bound. For general labels take a density of the instrument with respect to its Choi trace measure. Columns of its positive square root give Kraus vectors. The refined output Q integrates Q(KAK†, KBK†). For fixed inputs this integrand is continuous on the compact sphere, including at a rank drop. Indeed A ≤ cB implies T(KAK†, KBK†) ≤ c(KBK†)^(1/α), so small spectral rows and columns vanish uniformly by positivity. The integral of the pair consisting of K†K and this scalar is matched by a finite weighted list by convexity. Alternatively, apply the finite bound to all finite partitions of the original labels. Their output Q converges to that of the density along successively finer partitions of its bounded matrix entries by the same domination, homogeneity and continuity. Thus the bound covers unbounded classical records.

### What nearly lossless compression would imply

Suppose the loss Δ tends to zero along a sequence with α tending to one from above. Write A′ = N(A), B′ = N(B), and define densities P = T(A,B)^α/Q(A,B) and P′ by the same rule at the output. Use the analytic function

    f(z) = Tr [ (P′)^z (B′)^(−z/2)
                N(B^(z/2) P^(1−z) B^(z/2)) (B′)^(−z/2) ].

On Re z = 0 the trace norm bound is one by channel contraction and unitary factors. On Re z = 1 the corresponding operator norm bound follows because the map

    H ↦ (B′)^(−1/2) N(B^(1/2) H B^(1/2)) (B′)^(−1/2)

is unital and completely positive on the output support. The remaining factor (P′)^z has trace norm one there. Thus |f| ≤ 1 in the strip by three lines, while f(θ) = exp(−θΔ). The nonnegative harmonic function 1 − Re f has integral tending to zero on the left boundary segment z = it, |t| ≤ 1. Indeed its value at θ is o(θ), and the left boundary Poisson density there is

    sin(πθ) / [2(cosh(πt) − cos(πθ))],

bounded below by a positive constant times θ on that segment. This follows by mapping the strip to the upper half-plane with exp(iπz). Each individual finite-dimensional function is bounded on the strip. No common eigenvalue cutoff enters the estimate.

For output block K write V(t) for the restriction of (B′)^(−it/2) (P′)^it (B′)^(−it/2), unitary on the range of K. Expanding squared Hilbert–Schmidt norms gives

    ∫ ‖ V(t) K B^(it/2) P^(1/2−it) − K B^(−it/2) P^(1/2) ‖² dμ(K)
       = 2(1 − Re f(it)).

Both squared terms integrate to one by completeness, and cyclicity gives the cross term. In particular the integral over t and K vanishes in the limit.

Factor P into memory and fresh densities. Choose a top memory eigenvector v, of weight at least 1/d. Let h be the fully symmetric product of b plus states. By completeness ∫ ‖K(v⊗h)‖² dμ = 1. Each integrand is at most one, so the subset with squared norm at least 1/(2d 2ᵇ) has measure at least 1/2. Choose one K there with vanishing integrated residual. We use only this branch.

Restrict the fresh space to the symmetric subspace of dimension b+1, and write

    M(t) = K(ω^(it/2) v ⊗ ·),       C(t) = M(t)† M(t)
    U(t) = R^(−it/2) S^it R^(−it/2).

Then in integrated norm on [−1,1],

    C(−t) − U(t) C(t) U(t)†  →  0.                         (2)

Indeed restrict the residual to v and the symmetric subspace. Divide out the square root of the memory weight and cancel the fresh square root on the right. Its inverse stays bounded because the fresh tilted density tends to S. Its imaginary powers converge uniformly on this interval. Multiply on the right by R^(it/2). This compares M(−t) with V(t) M(t) U(t)† up to a memory phase. Taking Gram matrices gives (2). All fresh operators preserve the symmetric subspace. Memory phases may still oscillate arbitrarily fast.

### Why the phases cannot fit

In the symmetric basis of fixed excitation counts 0 through b, put Z(z) = diag(1,z,…,zᵇ). Let H be the Hadamard transform on b qubits restricted to that subspace, with columns h₀ = h, h₁, …, hᵦ. Up to an irrelevant scalar phase,

    U(t) = Z(z) H Z(y) H† Z(z)
    z = exp(it log 2),       y = exp(−it log(7/3)).

The two real frequencies are rationally independent by prime factorization. An identity of Laurent polynomials in z,y on a time interval thus holds on both full circles by linear independence of distinct exponentials.

Diagonalizing ω expresses M(t) as at most d terms exp(iλt)L, each L a matrix of at most d rows. Pass to a subsequence so all matrices converge and each frequency difference converges or diverges in absolute value. Group terms whose differences remain bounded. Within each group subtract a common frequency and take limits, obtaining matrix polynomials in real frequencies M_g(t). Cross terms between groups vanish weakly on the interval by oscillation. Therefore (2) holds exactly with

    C(t) = Σ_g M_g(t)† M_g(t).

Both sides are continuous. All these matrices have range in the fixed space W spanned by the rows, viewed as adjoint columns, of the limiting L matrices. Its dimension is at most d². The branch selection gives Σ_g M_g(0)h ≠ 0, since the subtracted phases equal one at zero and the total was bounded away from zero. By positivity in (2), every column of U(t) M_g(t)† belongs to W.

Within each adjoint sum M_g(t)†, further group frequencies differing by integer combinations of log 2 and −log(7/3). Project onto the orthogonal complement of W. Different classes give disjoint frequencies even after multiplication by U, so each class separately has its transformed columns in W. Removing a scalar phase, a class is a Laurent polynomial

    P(z,y) = Σ z^u y^v L†,

with integer u,v, combining duplicates and dropping zero terms. The column constraint holds for every z,y on the circles.

Suppose the smallest y-power v₀ in a nonzero class is attained by r ≤ d−1 terms. Let P₀(z) be its coefficient. For each 0 ≤ k < r the coefficient of y^(v₀+k) in U P is in W and in

    Z(z) span{h₀,…,hₖ}.

It must vanish identically. Here are the details. The jth column of H has entries h(i) times a degree-j polynomial in i, up to normalization, with h(i) nonzero for every i. Indeed expanding a symmetric sum with j minus signs gives the coefficient of xʲ in (1−x)^i (1+x)^(b−i), whose leading coefficient in i is (−2)^j/j!. For any nonzero Laurent polynomial vector of the displayed form its ith entry is z^i h(i) times a polynomial in i of degree at most k with Laurent coefficients. At the smallest shared exponent before multiplication by z^i, the coefficient polynomial vanishes on at most k of the b+1 sites. The remaining scalar entries have distinct lowest powers and are linearly independent as functions of z. Its vectors would span at least b+1−k > d² dimensions, impossible in W.

Taking the hₖ component after undoing Z(z) now gives hₖ† Z(z) P₀(z) = 0 for every k < r. At each z-power, each column of Z(z)P₀(z) is supported on at most r sites because it came from r monomials. Evaluation of the first r polynomials on any such sites has full column rank by Vandermonde interpolation. Hence P₀ = 0, a contradiction.

The only remaining possibility uses all d terms in one group and class with the same y-power. Then C(t) depends only on z, and C(−t) depends only on its inverse. Varying y freely in (2) shows that Z(z) C(t) Z(z)† is diagonal in the H basis, since it commutes with H Z(y) H† for every y. At z = 1 its h eigenvalue is positive by the selected branch. By continuity it stays positive on an arc. Thus W contains Z(z)†h on that arc, which spans b+1 dimensions by Vandermonde interpolation. This last contradiction proves (1), including nearly singular memory pairs.

## Back to the stream

For a classical history with probabilities p and q under signal and background, its contribution to Q is p^α q^(1−α) times the conditional memory Q. Thus (1) multiplies the entire Q by at most exp((α−1)b(D−η)) per block, also with adaptive choices. Fewer than b remaining arrivals cost at most b times the single-site divergence by ordinary data processing. With a common starting state the final divergence is at most m(D−η) + O(1). For any acceptance effect with probabilities a and f, retaining just its positive term in the binary Q gives

    a ≤ [ f exp(m(D−η) + O(1)) ]^θ.

This proves the asserted exponential decay. Collective spin and excitation measurements reach one half at the stated threshold because m^(1/3) is negligible compared with √m.

## A burst with an unknown start

The same loss rules out a fixed register at log n = mD + o(m) even if the detector carries memory across a trigger. Here n is the stream length. Compare the null with the uniform mixture over J = ⌊n/m⌋ disjoint possible burst blocks. Before a candidate block the history and memory have their null distribution. Condition on the history and denote the memory state by τ. With the later stream fixed to background, let F′ be the effect for the final signal verdict on the memory and record just after the block. Let N₀ and N₁ be the block channels on incoming memory under background and signal, respectively. Set F = N₀†(F′). All channel adjoints here denote the dual action on observables.

Define a test on the output and a reference of dimension d by

    L = F′⊗I − I⊗Fᵀ
    E = L (I⊗τᵀ) L.

It is an effect since the commuting terms in L are effects and ‖L‖ ≤ 1. Apply the block to half of a normalized maximally entangled pair, carrying the other half untouched. Under Nᵢ its acceptance eᵢ satisfies

    d eᵢ = Tr τ [ Nᵢ†(F′²) − Nᵢ†(F′) F − F Nᵢ†(F′) + F² ].

This follows by expanding the normalized Choi trace. For background, d e₀ is the increase in expected squared effect from one block boundary to the next. These increments telescope after averaging over the null histories, for a total at most one. For signal the square of the conditional change in final verdict probability is at most d e₁ by the unital Schwarz inequality and scalar variance.

The auxiliary test has fixed register dimension d², including the untouched reference. Its input and postprocessing depend on the history but are common to the two hypotheses. Apply the preceding bound with that dimension, giving some η′, θ′ > 0. Average over histories and the J choices. By concavity, mean e₁ is at most

    [ exp(m(D−η′) + O(1)) / (d J) ]^θ′,

which vanishes exponentially. Cauchy–Schwarz now makes the difference between mean signal verdict and null verdict vanish. Hence false alarm plus worst-start miss tends to at least one, attained by a constant verdict. This test on a reference is a converse device. The detector needs no access to the reference.

## Reading path

[Watrous, *The Theory of Quantum Information* (2018), Theorem 5.35 and §7.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) introduce data processing and the symmetric subspace. First check its five levels for four qubits. Then compare monotonicity alone with the uniform deficit needed to iterate (1). The analytic argument builds on [Beigi, Theorem 6](https://arxiv.org/abs/1306.5920) and the [strip interpolation method of Sutter, Berta and Tomamichel, §3.1](https://arxiv.org/abs/1604.03023). The frequency argument uses this specific pair of states. It gives no sharp rate for a growing memory.

The companion Python 3 check uses NumPy. It verifies the finite polynomial minors, the analytic cross term and the reference effect on small matrices. It does not estimate the uniform gap.

The checks use NumPy.

Run `python3 verification/check_fixed_memory_bursts.py` from the repository root for the [companion checks](../verification/check_fixed_memory_bursts.py).

[Overview](../README.md)
