# Reading Detecting a transient quantum signal

Start with [John Watrous, *The Theory of Quantum Information* (Cambridge, 2018)](https://cs.uwaterloo.ca/~watrous/TQI/). Read sections 3.1.1, 5.2 and 7.1 on binary decisions, entropy and permutation symmetry. For two qubits the singlet has one excitation but the one-excitation subspace also contains a triplet. This illustrates why the [verification](../science/results.md) retains both labels. The [converse](../science/analysis.md) uses a different decomposition into independent time intervals.

Each row builds on the previous one. The first 12 steps connect the source to the experiment. The remaining 18 follow the proof from its key observation to the scope of the result.

## Background and preliminaries

| ID | Question | Understanding target |
| --- | --- | --- |
| M01 | What is observed? | Separate the null law from a changed interval. |
| M02 | Which state is known? | Interpret compact separation in Bloch coordinates. |
| M03 | What does a verdict cost? | Add false alarm and worst-start miss. |
| M04 | What is an effect? | Convert decision probabilities into traces. |
| M05 | Which error is exponential? | Order the states in relative entropy. |
| M06 | What sets the width? | Identify the quantum log variance. |
| M07 | Why permutation symmetry? | Ignore order inside a clean interval. |
| M08 | Which angular momenta occur? | Decompose the spin of two qubits. |
| M09 | How many copies of a spin? | Subtract adjacent magnetic counts. |
| M10 | What survives a coupling? | Separate direction from multiplicity. |
| M11 | Which counts conflict? | Contrast two eigenbasis measurements. |
| M12 | What limits the scan? | Compare log stream length with burst evidence. |

## Narrative and innovation

| ID | Question | Understanding target |
| --- | --- | --- |
| M13 | How is an onset found? | Bound pilot errors by state separation. |
| M14 | What if a pilot straddles onset? | Budget two pilot lengths. |
| M15 | Can an earlier alarm interfere? | Bound the active prehistory window. |
| M16 | What makes verification small? | Retain only one spin register. |
| M17 | Why measure intermediate labels? | Check commutation with later totals. |
| M18 | Which outcomes are rare? | Turn multiplicity into an entropy bound. |
| M19 | How many attempts fit? | Charge every possible verification start. |
| M20 | How far is spin from count? | Use the conditional geometric tail. |
| M21 | Where does entropy linearize? | Expand at the smaller eigenvalue. |
| M22 | Why order the exponentials? | Avoid assigning incompatible joint values. |
| M23 | What survives centering? | Recover the quantum variance. |
| M24 | Which losses disappear? | Compare logarithmic overhead with square-root width. |
| M25 | Why disjoint alternatives? | Lower-bound the adversarial error. |
| M26 | What does conditioning remove? | Bound block projections by null variance. |
| M27 | Which binary theorem applies? | Convert mean size into Gaussian power. |
| M28 | What does immediate readout lose? | Establish strict measured divergence loss. |
| M29 | Why truncate likelihoods? | Control adaptive fluctuations blockwise. |
| M30 | What is optimal here? | Separate detection, timing and delay objectives. |

[Theorem](../science/results.md) · [Why neither timing nor classical feedback beats the bounds](../science/analysis.md) · [Reproduction](../README.md)

## Detecting a burst with fixed quantum memory

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), Theorem 5.35 and §7.1.1 alongside the existing milestones. For m fresh qubits compare the false-alarm allowance with the relative entropy of the signal. Why does a fixed loss in the divergence per arrival rule out even one-half acceptance?

[Work through the argument](../science/fixed-memory-bursts.md).

## The detection curve for several hidden bursts

Use two separated search regions. How should the failure probabilities combine, and why is this different from treating the union as a single burst twice as long?

[Starting result](../science/results.md) · [Solution](../science/several-bursts.md) · [Finite example](../verification/check_several_bursts.py)
