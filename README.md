# Coherent-Block Process Tomography

**How many uses of an unknown quantum channel must we process together coherently to reduce the number of queries needed for full process tomography?**

An unknown repeatable quantum channel has input dimension $`a`$ and output dimension $`b`$. Write $`D=ab`$. Each experiment may employ an arbitrary joint input and fresh reference, at most $`k`$ parallel channel calls, and an arbitrary joint measurement. Only classical information may pass between experiments.

For $`a\ge 1`$, $`b\ge 2`$, $`1\le k\le b^2`$, and sufficiently small universal diamond-norm accuracy $`\epsilon`$, the worst-case number of channel calls is

```math
N^*(a,b,k,\epsilon)
=\Theta\left(\frac{(ab)^3}{\sqrt{k}\,\epsilon^2}\right).
```

The constants are universal, the diamond norm is unhalved, and success probability is at least two thirds. The lower bound allows arbitrary parallel entangled inputs and classical adaptation across blocks. The matching upper bound uses normalized Choi-state probes, debiased collective estimation and robust classical directional estimates.

For square channels ($`a=b=d`$):

| Maximum parallel block | Worst-case query order |
| --- | --- |
| $`k=1`$ | $`d^6/\epsilon^2`$ |
| $`1\le k\le d^2`$ | $`d^6/(\sqrt{k}\,\epsilon^2)`$ |
| $`k=d^2`$ | $`d^5/\epsilon^2`$ |

The unrestricted coherent endpoint is of order $`d^4/\epsilon^2`$; the present theorem does not identify the entire larger-block transition. The result is a query-complexity characterization, not a gate-complexity or classical-efficiency guarantee.

## Why the tradeoff is nontrivial

A process experiment may choose entangled inputs across channel calls, unlike a measurement of independently supplied Choi copies. The lower bound uses the trace-preserving constraint and a permutation-symmetry estimate to control the information even for arbitrary parallel testers. In the upper bound, directional robust mean estimation converts a collective Choi estimator into diamond-norm accuracy without an extra logarithmic loss.

## Explore

- [Science](science/README.md): precise model, matching bounds, proofs, examples and open regimes.
- [Learning](learning/README.md): foundational textbook bridge and 30 milestones.
- [Related work](references/RELATED_WORK.md): inherited results, comparisons and scope.
- [Verification](verification/README.md): reproducible finite checks of the proof mechanisms.
- [Machine-readable reading guide](llms.txt).

The verification suite can be reproduced with Python and NumPy; see its [instructions and saved results](verification/README.md). These checks complement, rather than replace, the analytical proofs.

The mathematical characterization is limited to parallel-use blocks; serial adaptive quantum strategies within a block, the optimal tradeoff for $`k>b^2`$, and computationally efficient implementation remain open here.

## Learning a measurement for the Kraus rank test

With at most ⌊√d⌋ parallel calls per experiment, O(d^(11/8)) calls suffice to distinguish complete depolarization from Kraus rank at most d at worst-case error one third. A single reused Haar isometry gives distinguishable transcripts.

The covariance of a debiased block estimate lets fresh outputs be measured along a direction learned from earlier blocks. See also [Quantum-Kraus-Rank-Testing](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing). A purity gap separates the completely depolarizing channel from channels of Kraus rank at most d.

[Result and argument](science/adaptive-purity.md)

## Estimating a two-call return

One forward call per experiment and only classical memory suffice for o(d) calls at additive error 0.1 and confidence two thirds. The optimal sublinear rate remains open.

[Derivation](science/return-estimation.md) · [Quantum-Recurrence-Query-Depth](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

## License

[MIT License](LICENSE).
