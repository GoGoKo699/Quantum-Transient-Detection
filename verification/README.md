# Reproducing the calculations

[Overview](../README.md) · [Original checks](check.py)

## several-bursts

[Proof](../science/several-bursts.md) · [Script](check_several_bursts.py)

Two independent regions of two three-qubit candidates each. The full-rank background and signal do not commute. Acceptance is an OR of local projectors. Construct the region operators and insert the other region's density by contraction. Recover the centered spectrum, weighted second moment and remaining failure probability. Compare the normalized failure ratio with one local projector ratio. The 1e-12 slack exceeds roundoff in these small dense traces.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_several_bursts.py
```

Expected output follows.

```text
1 null mean 0.413818359 largest centered eigenvalue 0.586181641
2 null mean 0.47478125 largest centered eigenvalue 0.52521875
```

Finite example checks the product mechanism. The asymptotic Gaussian factor separately uses the original testing theorem and the fixed-family trigger guarantees.
