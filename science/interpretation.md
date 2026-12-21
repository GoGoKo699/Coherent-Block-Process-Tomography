# Interpretation and open boundaries

[Science overview](README.md) · [Model](model.md) · [Lower bound](lower-bound.md) · [Upper bound](upper-bound.md)

## 1. What increasing the block size buys

For a square channel of local dimension $`d`$, the Choi dimension is $`D=d^2`$. The established tradeoff, for $`1\le k\le d^2`$, is

```math
N^*(d,d,k,\epsilon)=
 \Theta\left(\frac{d^6}{\sqrt{k}\epsilon^2}\right).
```

The factor $`\sqrt{k}`$ is the gain in the query rate from increasing the size of collective parallel blocks. The lower bound does not restrict the learner to Choi measurements: it permits arbitrary entangled inputs, fresh references, and classical feedback between blocks.

The published single-query-block complexity is $`\Theta(d^6/\epsilon^2)`$. The separate published unrestricted coherent endpoint is $`\Theta(d^4/\epsilon^2)`$, for the same diamond metric.

| Maximum block size | Query complexity |
| --- | --- |
| $`1`$ | $`\Theta(d^6/\epsilon^2)`$, single-query optimum |
| $`d`$ | $`\Theta(d^{11/2}/\epsilon^2)`$ |
| $`d^2`$ | $`\Theta(d^5/\epsilon^2)`$ |
| Unrestricted coherent processing | $`\Theta(d^4/\epsilon^2)`$, published endpoint |

The middle two rows are instances of the established tradeoff; the outer rows are published benchmark rates. At block size $`d^2`$, there is still a polynomial factor $`d`$ between the query requirement of the parallel-block model and the unrestricted coherent benchmark.

### Example: a four-level channel

For $`d=4`$ and $`D=16`$, compare a cap of 1, 4, and 16 channel calls per block. The following numbers illustrate **only** the scaling term $`d^6/\sqrt k`$, before multiplication by $`1/\epsilon^2`$ and the unspecified constants. They are not exact finite-size sample requirements.

| Block cap | Scale term |
| --- | ---: |
| 1 | 4096 |
| 4 | 2048 |
| 16 | 1024 |

A sixteen-fold increase in the block cap corresponds to a factor of four in the leading scaling term. The theorem is asymptotic, and the constants are not specified, so these values alone do not establish a numerical speedup for a four-level implementation.

## 2. How the channel lower bound differs from state tomography

In state tomography the learner obtains independent copies of a single unknown density matrix. A block POVM has an identity normalization, and its tilted ensemble averages to a tensor power of that state.

For channel estimation a parallel block may start with an arbitrary input density matrix $`\tau`$ correlated across all channel calls. The average tilted tester state is instead

```math
\Omega_J=\mathcal R_J^{\otimes t}(\tau^T),
 \qquad\mathcal R_J(X)=a\sqrt J(X\otimes I_B)\sqrt J.
```

This average need not be a product state. Because $`\mathrm{Tr}_B J=I_A/a`$, the map $`\mathcal R_J`$ is trace preserving. Its output reduced state on any subset evolves only from the corresponding input marginal. This is enough to control each subset symmetrizer, and therefore the first Schur–Weyl row, without assuming independent Choi measurements or introducing a factor that grows exponentially in the entire block size.

## 3. Why the upper bound can handle diamond error

If $`H`$ is estimation error in normalized Choi space, the upper proof uses

```math
\|\Phi_H\|_\diamond\le
 a\sqrt{b\,\|\mathrm{Tr}_B H^2\|_\infty}.
```

Consequently a carefully chosen rectangular reshape, not merely the trace norm of $`H`$, is the right measurement error to control. The debiased Keyl estimator's second moment bounds both the total variance and directional variances of that reshape. A robust Euclidean mean estimator controls each input direction with high confidence.

Although there are exponentially many directions in a constant-radius net, they all reuse the **same classical samples**: each Choi block returns one matrix estimate from which every direction is computed. The dependence of the robust estimator on log confidence is absorbed by the smaller directional variance. This eliminates an extra statistical logarithm without claiming efficient classical computation.

## 4. Rectangular channels and remaining regimes

The matching tradeoff holds for all input and output dimensions in the stated range $`a\ge1,b\ge2`$, for $`1\le k\le b^2`$. The output dimension, not the Choi dimension alone, determines the proven block-size threshold. The case $`a=1`$ is a state-preparation channel, and reduces to the state-copy setting with $`D=b`$.

The lower bound also applies beyond this range:

```math
N^*(a,b,k,\epsilon)=
 \Omega\left(\frac{D^3}{\epsilon^2(\sqrt k+k/b)}\right).
```

When $`k>b^2`$, this estimate weakens, and the published unrestricted lower bound remains separately relevant. The optimal interpolation through the entire larger-block regime is not established here.

## 5. Open boundaries

- **Larger blocks:** determine the rate above $`b^2`$, including the square-channel range from $`d^2`$ to the larger scales sufficient for unrestricted coherent tomography.
- **Causal intra-block feedback:** allow the input to later calls to depend coherently on earlier channel outputs. A general quantum comb has recursive tester-normalization constraints instead of the parallel normalization used in this lower bound.
- **Streaming quantum memory:** allow a limited qubit register to persist across arbitrarily many invocations. That is a distinct model, not equivalent to a parallel-block cap.
- **Computational implementation:** quantify classical and known-gate costs of the exact-rate construction, especially its robust net and collective Choi measurement. The theorem concerns the number of unknown channel calls, not overall runtime.

These limits are distinct from the exact rate proved under the stated parallel-block model.

[Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
