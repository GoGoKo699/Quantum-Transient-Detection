# Detecting a transient quantum signal

**A short classical trigger and a logarithmic quantum memory suffice to catch a qubit burst anywhere in a long stream.** They attain the same Gaussian error curve as the best joint measurement, including when the burst state is unknown.

The background state is known. A single interval of known length m may switch to another state. The detector has one pass and gives one binary verdict. For distinct full-rank noncommuting states, measuring every qubit immediately and keeping only classical data loses even at the leading detection scale.

The trigger spends only order log m arrivals aligning to a new burst. Total-spin processing of the remaining qubits then distinguishes a genuine change from the many accidental triggers in a long record.

## Follow the argument

[Model and theorem](science/results.md) · [Why neither timing nor classical feedback beats the bounds](science/analysis.md) · [Prior work](references/README.md) · [Source bridge and 30 milestones](learning/README.md) · [Reading map](llms.txt)

## Reproduce the example

Python 3.10+ sums exact spin-sector probabilities in floating point for background eigenvalues 0.8 and 0.2 and signal (I + 0.4X)/2. It checks normalization and finds variance per slot near 0.63784 at 128 sites. The Gaussian limit is 0.63121.

```sh
python3 verification/check.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
