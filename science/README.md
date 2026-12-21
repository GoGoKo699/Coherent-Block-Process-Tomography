# Scientific account

**Question:** How does limiting the number of calls in one coherent parallel block change the query complexity of quantum process tomography in diamond norm?

For arbitrary channels with input dimension $`a`$, output dimension $`b`$, and maximum parallel block size $`k\le b^2`$, the established small-error rate is

```math
N^*(a,b,k,\epsilon)
 =\Theta\left(\frac{(ab)^3}{\sqrt{k}\epsilon^2}\right).
```

The model permits arbitrary entangled inputs and references within each parallel block, arbitrary joint measurements, and unlimited classical adaptivity between blocks. No quantum system is preserved between blocks. Accuracy may be small independently of the block-size cap. The construction uses normalized Choi copies and robust classical directional estimation; the lower bound covers the full permitted parallel input freedom.

## Reading order

1. [Model and quantitative results](model.md) — precise task, resources, error convention, and the exact general-dimensional theorem.
2. [Lower bound](lower-bound.md) — normalized testers, trace-preserving reduced-state identity, Schur tail, and adaptive minimax conversion.
3. [Upper bound](upper-bound.md) — debiased Choi estimates, CP covariance, rectangular reshape, directional robust means, and CPTP regularization.
4. [Interpretation and examples](interpretation.md) — physical meaning, published endpoints, and remaining regimes.

See [Related work](../references/RELATED_WORK.md) for scientific context and [Verification](../verification/README.md) for checks of the mathematical mechanisms.

[Repository overview](../README.md)
