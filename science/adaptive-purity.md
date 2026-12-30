# Learning a measurement for the Kraus rank test

**With at most ⌊√d⌋ parallel calls per experiment, O(d^(11/8)) calls suffice to distinguish complete depolarization from Kraus rank at most d at worst-case error one third. A single reused Haar isometry gives distinguishable transcripts.**

A fixed memoryless channel from dimension d to d either replaces every input by I/d or has Kraus rank at most d. Reuse one random pure input within a trial. Under the alternative the average output purity is at least 2/(d+1), and a fourth-moment bound gives a constant chance of purity at least 7/(6d). Jointly measure blocks of k outputs using a debiased Keyl estimator. Keep only its classical average and measure that Hermitian observable on fresh outputs of the same input. The resulting purity estimate has controlled variance even when the learned matrix has negative eigenvalues. Independent trials give error at most one third using O(d^(3/2)/k^(1/4)) calls for 1 ≤ k ≤ d. At k = ⌊√d⌋, logarithmic repetition makes the transcript variation tend to one below d^(3/2) calls, including for one Haar isometry drawn once. Optimal query complexity remains open.

## How to check the transfer

Contract the block estimator covariance first to a matrix square and then against two copies of the state. Which term controls the cost of learning a measurement basis?

The covariance of a debiased block estimate lets fresh outputs be measured along a direction learned from earlier blocks. A purity gap separates the completely depolarizing channel from channels of Kraus rank at most d. The [full proof in Quantum-Kraus-Rank-Testing](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/main/science/adaptive-purity.md) gives the joint argument.

[Learning guide](../learning/README.md) · [Overview](../README.md)
