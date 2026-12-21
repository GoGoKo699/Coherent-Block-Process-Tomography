# Model and quantitative results

[Science overview](README.md) · [Lower bound](lower-bound.md) · [Upper bound](upper-bound.md) · [Interpretation](interpretation.md)

## 1. The estimation task

An unknown, memoryless, completely positive trace-preserving (CPTP) channel

```math
\Phi:\mathcal L(\mathbb C^a)\longrightarrow\mathcal L(\mathbb C^b)
```

has input dimension $`a\ge1`$, output dimension $`b\ge2`$, and Choi dimension $`D=ab`$. Repeated uses of the channel act independently by the same map. We seek an estimated CPTP channel $`\widehat\Phi`$ for which

```math
\|\widehat\Phi-\Phi\|_\diamond\le\epsilon
```

with probability at least $`2/3`$, uniformly over all channels of these dimensions. Here we use the **unhalved diamond norm**, the completely bounded trace norm. In particular, for the difference of channels it is

```math
\|\widehat\Phi-\Phi\|_\diamond
 =\max_\rho\|(\mathrm{id}_A\otimes(\widehat\Phi-\Phi))(\rho)\|_1,
```

where the maximum is over density matrices of a reference and input, each of dimension $`a`$. It includes entangled inputs.

### Choi normalization and notation

Let

```math
|\Omega_a\rangle=a^{-1/2}\sum_{i=1}^a |i,i\rangle,\qquad
J=(\mathrm{id}_A\otimes\Phi)(|\Omega_a\rangle\langle\Omega_a|).
```

The operators $`J`$ corresponding to CPTP channels are precisely those with

```math
J\succeq0,\qquad\mathrm{Tr}_BJ=I_A/a.
```

Thus $`J`$ is a state on $`A\otimes B`$ of dimension $`D`$ with a fixed input marginal. The completely depolarizing channel has $`J_0=I_D/D`$.

The operator norm of a matrix is denoted by $`\|\cdot\|_\infty`$ or $`\|\cdot\|`$ (largest singular value). The Frobenius and trace norms are $`\|\cdot\|_F`$ and $`\|\cdot\|_1`$, respectively.

## 2. Parallel blocks

Fix an integer $`k\ge1`$, the maximum number of channel calls in one parallel block. The learner may repeat the following experiment:

1. Choose a block size $`t`$ satisfying $`1\le t\le k`$, and prepare a joint state of $`t`$ input systems and an arbitrary fresh reference system. Inputs may be entangled across all slots.
2. Apply $`\Phi^{\otimes t}`$ to the input ports. No operation within this block feeds the output of one call into a later call.
3. Make any joint measurement on the outputs and reference, and retain only its classical outcome.

The choice of each new block may depend on the entire earlier classical transcript, including random choices. Blocks may vary in size, and early stopping is allowed. No quantum system is retained between blocks.

The charged resource is the total number of channel invocations

```math
N=\sum_i t_i,
```

with an almost-sure cap on this total. Known state preparation, measurements, references, classical memory, and classical computation are not charged. These operations need not be computationally efficient. In particular, a coherent block-size cap is not a bound on the total number of qubits needed to implement a collective measurement.

This model is broader than measuring independent Choi copies but narrower than arbitrary causal quantum feedback between calls. The lower bound addresses arbitrary entangled parallel-block inputs; it does not address causal intra-block feedback or a streaming quantum memory.

Let $`N^*(a,b,k,\epsilon)`$ be the least deterministic query cap sufficient for the task in Section 1 under this model.

## 3. Lower bound for all block sizes

There are absolute constants $`c,\epsilon_0>0`$ such that, for all $`a,b,k`$ in the stated ranges and $`0\lt\epsilon\le\epsilon_0`$,

```math
N^*(a,b,k,\epsilon)\ge
 c\frac{D^3}{\epsilon^2(\sqrt k+k/b)}.
```

In particular, when $`1\le k\le b^2`$, the second denominator term is at most the first, so

```math
N^*(a,b,k,\epsilon)
 =\Omega\left(\frac{D^3}{\sqrt{k}\epsilon^2}\right).
```

The accuracy and block size may be chosen independently. All hard examples can be taken in an operator-norm neighborhood of $`J_0`$ of radius $`O(\epsilon/D)`$.

See the [lower-bound proof](lower-bound.md). The separate published unrestricted-coherent lower bound $`\Omega(D^2/\epsilon^2)`$ also applies to this restricted model.

## 4. Constructive upper bound

For every $`1\le k\le b^2`$ and $`0\lt\epsilon\le1`$, a protocol using the parallel-block model achieves

```math
N^*(a,b,k,\epsilon)
 \le C\frac{D^3}{\sqrt{k}\epsilon^2}
```

with an absolute constant $`C`$, uniformly over all CPTP maps of the given dimensions. The protocol prepares $`k`$ normalized Choi copies per block, measures the block using the debiased Keyl estimator, and performs robust directional mean estimation on the classical results. Finally it selects a CPTP Choi operator consistent with these directional estimates.

See the [upper-bound proof](upper-bound.md). The implementation is a query-complexity construction; the exponential classical net and joint quantum measurement are allowed but are not claimed to be gate-efficient.

## 5. Exact tradeoff

Combining the bounds gives, for $`a\ge1`$, $`b\ge2`$, $`1\le k\le b^2`$, and $`0\lt\epsilon\le\epsilon_0`$,

```math
\boxed{
 N^*(a,b,k,\epsilon)
 =\Theta\left(\frac{(ab)^3}{\sqrt k\,\epsilon^2}\right).
}
```

No logarithmic factor remains in this query-rate theorem. For square channels $`a=b=d`$, this reads

```math
N^*(d,d,k,\epsilon)
 =\Theta\left(\frac{d^6}{\sqrt k\,\epsilon^2}\right),
 \qquad 1\le k\le d^2.
```

All asymptotic constants are absolute. These expressions do not specify finite-size leading constants.

[Interpretation and examples](interpretation.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
