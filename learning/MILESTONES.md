# The 30-milestone map

This is a project-defined understanding route. It has **12 background/preliminaries milestones (M01–M12)** and **18 narrative/innovation milestones (M13–M30)**. The background connects quantum objects and operations to the statistical task. The narrative follows both the impossibility and the constructive directions, then reconciles them into a bounded-resource tradeoff. More milestones belong to the narrative because the two proofs use different mathematical mechanisms.

**Common source:** Watrous, _The Theory of Quantum Information_ (2018), section numbers below; [anchor and bridge](ANCHOR_BRIDGE.md). For statistical and representation-theoretic ingredients not supplied by that textbook, the pointers identify the corresponding project proof. Section pointers to Watrous indicate the relevant foundational concept, not attribution of the research argument.

## Phase I — Background/preliminaries

### M01 — States and valid operators

- **Central question:** What makes a matrix a physical quantum state?
- **Understanding target:** Distinguish positive semidefiniteness, Hermiticity and trace normalization from an arbitrary matrix.
- **Dependencies and story role:** None; establishes the objects the learner manipulates.
- **Conceptual connection:** The converse perturbs a state around a full-rank reference; validity and bounded eigenvalues matter independently of estimation error.
- **Sources:** Watrous §§1.1.2, 2.1.2; [model](../science/model.md).

### M02 — Compound registers and reductions

- **Central question:** How can a reference remain correlated with an input even though only the input meets the unknown channel?
- **Understanding target:** Track tensor-product register dimensions and use the partial trace to form a reduced state without mistaking it for the entire joint state.
- **Dependencies and story role:** M01; builds the composite physical experiment.
- **Conceptual connection:** The input-reference and output Choi factors, called $A$ and $B$, are kept distinct throughout the proofs.
- **Sources:** Watrous §§1.1.2, 2.1.3; [model](../science/model.md).

### M03 — Completely positive trace-preserving maps

- **Central question:** Why are positivity alone and trace preservation not enough to specify a physical channel?
- **Understanding target:** Explain the role of complete positivity when a reference is present and understand trace preservation as normalization for every input.
- **Dependencies and story role:** M01–M02; moves from states to physical transformations.
- **Conceptual connection:** Trace preservation later becomes an exact reduced-state identity, rather than merely a normalization condition for one input.
- **Sources:** Watrous §§2.2.1–2.2.2; [model](../science/model.md), [converse](../science/lower-bound.md).

### M04 — Channel–state correspondence

- **Central question:** What can the output from one maximally entangled input tell us about an entire channel?
- **Understanding target:** Explain the normalized Choi representation, its fixed input marginal and the conversion back to the channel.
- **Dependencies and story role:** M02–M03; places the unknown map in a state space of dimension $D=ab$.
- **Conceptual connection:** Bell-pair inputs manufacture Choi copies with one channel use each, but a learner need not use that preparation.
- **Sources:** Watrous §2.2.2; [model](../science/model.md), [anchor bridge](ANCHOR_BRIDGE.md).

### M05 — Operator norms and physical distinguishability

- **Central question:** Why can two matrices have very different operator, Hilbert–Schmidt and trace norms?
- **Understanding target:** Relate the three norms to eigenvalues or singular values and interpret their different roles in positivity, mean-squared error and distinguishability.
- **Dependencies and story role:** M01, M04; prepares quantitative error comparisons.
- **Conceptual connection:** The converse combines a spectral bound and trace error to bound squared Hilbert–Schmidt risk; the construction cannot stop at Hilbert–Schmidt loss.
- **Sources:** Watrous §§1.1.3, 3.1.1; [converse](../science/lower-bound.md), [construction](../science/upper-bound.md).

### M06 — The diamond norm

- **Central question:** Why is learning a channel harder than promising that one chosen output is accurate?
- **Understanding target:** Explain diamond-norm loss as worst-case channel distinguishability, allowing reference-entangled inputs, and distinguish it from normalized Choi trace error.
- **Dependencies and story role:** M02, M04–M05; establishes the operational objective.
- **Conceptual connection:** Diamond accuracy implies Choi trace accuracy for the converse, but the reverse implication is too lossy for the construction.
- **Sources:** Watrous §§3.3.1–3.3.4; [model](../science/model.md), [construction](../science/upper-bound.md).

### M07 — Measurement and classical data

- **Central question:** How does a quantum experiment become a probability distribution?
- **Understanding target:** Relate a positive-operator-valued measure (POVM) to outcome probabilities and distinguish measurement from the post-measurement retention of a quantum state.
- **Dependencies and story role:** M01–M04; joins the channel experiment to inference.
- **Conceptual connection:** The end of each block is classical, even though the joint measurement inside can be highly coherent.
- **Sources:** Watrous §§2.3.1–2.3.2; [model](../science/model.md).

### M08 — Parallel blocks versus other memory models

- **Central question:** Exactly what is being limited by the block size $k$?
- **Understanding target:** Distinguish entangled parallel inputs and collective outputs within a block, classical adaptivity between blocks, serial quantum feedback within a block, and persistent streaming quantum memory.
- **Dependencies and story role:** M02–M04, M07; establishes the admissible control architecture.
- **Conceptual connection:** A converse for parallel testers must not automatically be transferred to a causal comb or a small quantum memory crossing block boundaries.
- **Sources:** Watrous §§2.2.1, 2.3.2 as operational background; [model](../science/model.md), [interpretation](../science/interpretation.md).

### M09 — Parameter coordinates and informative measurements

- **Central question:** What does it mean for a measurement to be sensitive to many channel parameters?
- **Understanding target:** Understand coordinates in a real Hermitian tangent space, likelihood scores and the trace of the classical Fisher information matrix.
- **Dependencies and story role:** M04–M05, M07; supplies the converse's local statistical language.
- **Conceptual connection:** A single outcome probability has derivatives in many Choi directions; their collective squared sensitivity sets an information budget.
- **Sources:** Watrous §§1.1.2–1.1.3, 1.2.2 (linear-algebra/probability foundation); [converse](../science/lower-bound.md) (scores and Fisher information).

### M10 — Permutations and collective measurements

- **Central question:** Why does applying the same unknown channel to many inputs create useful permutation structure?
- **Understanding target:** Recognize simultaneous slot permutations, symmetric-subspace projections and the difference between a fully symmetric state and a general tensor product or tester.
- **Dependencies and story role:** M02, M07–M08; introduces the collective-measurement geometry.
- **Conceptual connection:** Schur–Weyl sectors of the complete Choi slots organize the information budget even when the chosen inputs are correlated.
- **Sources:** Watrous §§7.1.1–7.1.2; [converse](../science/lower-bound.md), [construction](../science/upper-bound.md).

### M11 — Random estimation error

- **Central question:** What must be proved to connect probabilistic measurement data to a reliable estimate?
- **Understanding target:** Distinguish mean-squared risk, a success-probability guarantee, and an estimator's bias or variance; understand why controlling an expectation alone may not ensure the desired norm accuracy.
- **Dependencies and story role:** M05–M07, M09; establishes the statistical success criteria.
- **Conceptual connection:** The lower bound converts integrated Fisher information to a minimax obstruction, while the upper uses unbiased block estimates and robust confidence bounds.
- **Sources:** Watrous §1.2.2 (probability foundation); [converse](../science/lower-bound.md), [construction](../science/upper-bound.md).

### M12 — The complete learning task

- **Central question:** Which problem do the two proof directions have to solve on equal terms?
- **Understanding target:** State the memoryless CPTP promise, dimensions, block cap, total charged queries, diamond error, success probability and quantifier over channels.
- **Dependencies and story role:** M01–M11; synthesizes the background into one well-defined operational problem.
- **Conceptual connection:** A feasible protocol proves an upper bound; an obstruction for every allowed tester and adaptive history proves a lower bound under the same query accounting.
- **Sources:** Watrous §§2.2, 2.3 and 3.3; [model](../science/model.md), [interpretation](../science/interpretation.md).

## Phase II — Narrative/innovation

### M13 — Many nearby physical channels

- **Central question:** How can the converse choose a large but controlled family of hard-to-distinguish channels?
- **Understanding target:** Explain the perturbation $J=I_D/D+E$ with zero output partial trace, its real tangent dimension $a^2(b^2-1)$, and the role of a spectral floor and bounded perturbation norm.
- **Dependencies and story role:** M03–M05, M09, M12; begins the converse with valid local alternatives.
- **Conceptual connection:** The family packs channel degrees of freedom while preserving the trace condition needed for uniform information control.
- **Sources:** Watrous §§1.1.2–1.1.3, 2.2.2; [converse](../science/lower-bound.md).

### M14 — Arbitrary parallel experiments as testers

- **Central question:** How can an input state and a joint output POVM be absorbed into the same mathematical experiment?
- **Understanding target:** Explain the positive tester effects and their normalization by a potentially entangled input density, rather than assuming a POVM with identity sum on independent Choi copies.
- **Dependencies and story role:** M04, M07–M08, M13; represents all allowed parallel blocks.
- **Conceptual connection:** The input-dependent normalization is precisely why an existing state-copy tomography bound cannot simply be reused unchanged.
- **Sources:** Watrous §§2.1.3, 2.2.2, 2.3.1; [converse](../science/lower-bound.md).

### M15 — Turning tester outcomes into a tilted ensemble

- **Central question:** Why is it useful to sandwich a tester effect between square roots of the unknown Choi state?
- **Understanding target:** Understand how the normalized tilted operator is positive with unit trace, and why it is weighted by the outcome probability rather than the trace of the original tester effect.
- **Dependencies and story role:** M13–M14; exposes a quantum-state ensemble hidden inside a classical likelihood.
- **Conceptual connection:** The ensemble has a tractable mean with an input-dependent Choi marginal structure.
- **Sources:** Watrous §§1.1.3, 2.1.2; [converse](../science/lower-bound.md).

### M16 — The score is a sum of one-slot reductions

- **Central question:** What does differentiation of the block likelihood reveal about where information enters?
- **Understanding target:** Relate the derivative of a tensor power to the sum of all single-slot insertions, then identify the sum $G_y$ of tilted one-slot reductions in the score.
- **Dependencies and story role:** M09, M13–M15; translates the differential into a local operator statistic.
- **Conceptual connection:** Parseval and the spectral floor bound Fisher-information trace by a second moment of $G_y$, avoiding an enumeration of all parameter directions.
- **Sources:** Watrous §§1.1.2–1.1.3, 2.1.3 (operator foundations); [converse](../science/lower-bound.md).

### M17 — Schur geometry limits one-slot occupation

- **Central question:** How do permutation sectors constrain a collective sum of local rank-one projectors?
- **Understanding target:** Explain why the top-row length $\lambda_1$ in a Schur–Weyl sector bounds occupation of a single direction, and why positivity and trace $t$ then control the squared Hilbert–Schmidt norm of $G_y$.
- **Dependencies and story role:** M05, M10, M16; introduces the representation-theoretic ingredient.
- **Conceptual connection:** The Fisher bound can now be obtained from the mean top-row length of the project-specific tilted ensemble.
- **Sources:** Watrous §7.1 as the permutation foundation; [converse](../science/lower-bound.md) gives the Schur weight step and research-level attribution.

### M18 — The trace-preserving reduction

- **Central question:** Where does knowing that the unknown object is a channel, rather than an arbitrary state, enter the crucial estimate?
- **Understanding target:** Recognize the map $X\mapsto a\sqrt J(X\otimes I_B)\sqrt J$ as CPTP using the fixed Choi marginal.
- **Dependencies and story role:** M03–M04, M13–M15; identifies the mechanism not present in an input-independent Choi-copy model.
- **Conceptual connection:** This map sends an arbitrary correlated tester input to the tilted ensemble mean; its trace preservation makes each subset depend only on the corresponding reduced input.
- **Sources:** Watrous §§2.1.3, 2.2.1–2.2.2; [converse](../science/lower-bound.md).

### M19 — Detecting long Young rows by symmetrizers

- **Central question:** How can one detect a large top row without explicitly evaluating every Schur probability?
- **Understanding target:** Explain how permutation averaging projects a selected subset onto its symmetric subspace, and how Young branching and tableau counting dominate the event $\lambda_1\ge L$ by a sum of subset projectors.
- **Dependencies and story role:** M10, M17–M18; shifts from the full Schur decomposition to local subset tests.
- **Conceptual connection:** The subset formulation is what makes the trace-preserving reduction useful.
- **Sources:** Watrous §7.1.1 (symmetric projector); [converse](../science/lower-bound.md) supplies the branching and domination argument.

### M20 — A uniform Schur tail

- **Central question:** Why is the output dimension $b$ the scale that governs the transition in the converse?
- **Understanding target:** Follow the subset symmetrizer expectation bound using the spectral ceiling only on that subset and the permutation-cycle trace of the maximally mixed output.
- **Dependencies and story role:** M13, M18–M19; converts local reduction into a uniform tail.
- **Conceptual connection:** A tail bound gives mean top-row length $O(\sqrt t+t/b)$; the $t/b$ term appears because output permutations carry dimension-dependent cycle factors. Correlated inputs do not contribute an exponential factor in the full block length.
- **Sources:** Watrous §§1.1.2, 7.1.1–7.1.2; [converse](../science/lower-bound.md).

### M21 — Information per block and per query

- **Central question:** How do the score and Schur estimates translate into a limit on the benefit of collective measurements?
- **Understanding target:** Explain why the Fisher-information trace for a block of size $t$ is bounded by $O(D^2t(\sqrt t+t/b))$.
- **Dependencies and story role:** M16–M17, M20; closes the core one-block inequality.
- **Conceptual connection:** For $t\le b^2$, the maximum information per query grows only as $\sqrt t$, not linearly in $t$.
- **Sources:** Watrous §§1.1.3, 7.1 (operator and symmetry foundation); [converse](../science/lower-bound.md).

### M22 — Classical adaptation does not evade the bound

- **Central question:** Could choosing each new block after seeing earlier outcomes bypass the one-block limit?
- **Understanding target:** Explain conditional score addition, why cross terms vanish, and how the almost-sure total query budget bounds expected transcript Fisher information even with variable block sizes.
- **Dependencies and story role:** M07–M09, M21; extends the local result to the whole allowed learner.
- **Conceptual connection:** The uniform bound over all tester inputs can be applied after conditioning on any history, with no claim about quantum memory crossing blocks.
- **Sources:** Watrous §1.2.2 (conditional probability foundation); [converse](../science/lower-bound.md).

### M23 — Local information becomes a minimax obstruction

- **Central question:** Why does a Fisher-information estimate imply a query lower bound for a high-probability diamond-norm task rather than merely for locally unbiased estimators?
- **Understanding target:** Understand the smoothly cut-off prior, integrated score inequality, amplification and projection of estimates into the promise set.
- **Dependencies and story role:** M05–M06, M11, M13, M22; completes the statistical converse.
- **Conceptual connection:** Trace loss and bounded operator norm convert high-probability success into controlled risk, contradicting the integrated information lower bound for too few queries.
- **Sources:** Watrous §§1.1.3, 1.2.2, 3.3.2; [converse](../science/lower-bound.md).

### M24 — The constructive choice: actual Choi copies

- **Central question:** What simple physically admissible experiment is sufficient to attain the favorable scaling?
- **Understanding target:** Explain the explicit preparation of $k$ normalized maximally entangled pairs, one channel call per input half, then a collective POVM on all output-reference pairs.
- **Dependencies and story role:** M04, M07–M08, M12; begins the upper bound with an admissible subfamily of experiments.
- **Conceptual connection:** No elaborate channel input is required for the construction, despite the necessity of allowing elaborate inputs in the converse.
- **Sources:** Watrous §§2.1.3, 2.2.2, 2.3.1; [construction](../science/upper-bound.md).

### M25 — Debiased collective state estimation

- **Central question:** Why does the construction use an unbiased spectral estimator rather than an arbitrary raw Choi estimate?
- **Understanding target:** Identify the imported debiased Keyl measurement and estimator, its mean $J$ and its structured second moment depending on the Schur row count.
- **Dependencies and story role:** M10–M11, M24; gives the upper-bound mechanism its statistical starting point.
- **Conceptual connection:** The moment formula, not an assumed diamond-norm theorem for state tomography, supplies the noise covariance that is exploited next.
- **Sources:** Watrous §§2.3, 7.1 (measurement and permutation foundation); [construction](../science/upper-bound.md) contains the exact imported result and attribution.

### M26 — Covariance in completely positive order

- **Central question:** Why must one control a covariance map, rather than merely a scalar expected squared error?
- **Understanding target:** Connect the tensor second moment involving swap to the map $Z\mapsto\mathbb E[HZH]$ for Hermitian error $H$; understand why omitted positive terms give domination in completely positive order.
- **Dependencies and story role:** M03, M05, M25; adapts inherited state-estimation data to the channel problem.
- **Conceptual connection:** Complete positivity of this domination allows it to be tensored with an identity to the positive input used in the directional covariance estimate.
- **Sources:** Watrous §§1.1.2, 2.2.2; [construction](../science/upper-bound.md).

### M27 — Reshaping Choi error for operational accuracy

- **Central question:** How can the construction bound the worst-case channel loss without the crude dimension loss of a Choi trace-norm estimate?
- **Understanding target:** Understand the rectangular reshape of a Hermitian Choi error, its Gram matrix $\mathrm{Tr}_B H^2$, and the inequality controlling diamond norm by its operator norm.
- **Dependencies and story role:** M02, M04–M06, M26; supplies the correct target for concentration.
- **Conceptual connection:** The output partial trace in the Gram matrix turns a global state-estimation error into a structured matrix problem; the fixed input marginal is then critical to its directional covariance bound.
- **Sources:** Watrous §§1.1.3, 2.2.2, 3.3.2–3.3.4; [construction](../science/upper-bound.md).

### M28 — Robustly estimating every input direction

- **Central question:** How can a confidence guarantee for the action of the reshape on one input vector become a guarantee on its whole operator norm without a logarithmic dimension penalty in the query count?
- **Understanding target:** Distinguish trace covariance from directional covariance for the random vector $\mathsf R(X)v$. Explain the finite-covariance robust Euclidean mean bound, a $1/4$-net of the input unit sphere, and the simultaneous guarantee obtained by a union bound.
- **Dependencies and story role:** M11, M25–M27; turns project-specific covariance control into an all-channel high-probability guarantee.
- **Conceptual connection:** Every net direction reuses the same recorded independent Keyl estimates. Although the net is exponentially large, the confidence cost entering through the directional covariance is small enough to preserve the leading query scaling; this is not a polynomial classical runtime guarantee.
- **Sources:** Watrous §§1.1.3, 1.2.2 (operator and probability background); [construction](../science/upper-bound.md) gives the covariance bounds and credits the robust vector-mean theorem of Lugosi and Mendelson.

### M29 — Fitting a physical channel and matching the converse

- **Central question:** Why can separate estimates of many vector actions, which need not form a consistent physical map, still yield one accurate channel?
- **Understanding target:** Explain the feasible CPTP Choi fit minimizing the maximum discrepancy over the net; use the truth as a feasible candidate and the net approximation to bound the full reshape operator norm, hence the diamond-norm error.
- **Dependencies and story role:** M03–M06, M23, M28; connects the two proof directions on the same operational loss.
- **Conceptual connection:** Because $m$ blocks of size $k$ cost exactly $mk$ queries, the lower and upper match at order $`D^3/(\sqrt{k}\epsilon^2)`$ throughout $1\le k\le b^2$ for every $a\ge1$, $b\ge2$ and sufficiently small accuracy parameter. Classical fitting efficiency is a separate resource question.
- **Sources:** Watrous §§1.2.1, 2.2.2, 3.3.2; [model](../science/model.md), [construction](../science/upper-bound.md), [interpretation](../science/interpretation.md).

### M30 — The tradeoff as a whole

**Application.** Construct a measurement using two Gaussian columns. Compare its repeated outcomes with ordinary Choi collisions. [Check the argument](../science/return-estimation.md).

- **Central question:** What has this work established about useful quantum coherence in channel tomography, and what has it not established?
- **Understanding target:** Synthesize the arbitrary-input converse, Bell-pair measurement construction, $k=1$ endpoint, exact rectangular-channel matching window and remaining gap to unrestricted coherent estimation.
- **Dependencies and story role:** M13–M29, building on M12; integrates the entire contribution and its scientific consequences.
- **Conceptual connection:** Parallel coherent block size is a quantitative resource with provable gains and provable limits under the stated model. The result does not settle causal-within-block testers, arbitrary persistent quantum memory, the full larger-block regime, the offline classical efficiency of the net-and-fit construction, or the gate cost of implementing the POVM. The unrestricted coherent endpoint is separate prior work.
- **Sources:** Watrous §§2.2, 2.3, 3.3, 7.1 as foundational synthesis; [model](../science/model.md), [converse](../science/lower-bound.md), [construction](../science/upper-bound.md), [interpretation](../science/interpretation.md).
