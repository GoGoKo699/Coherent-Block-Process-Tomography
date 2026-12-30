# Learning the project

**Question.** How much can joint quantum measurements on a limited number of *parallel* uses of an unknown quantum channel reduce the cost of reconstructing that channel to a prescribed diamond-norm accuracy?

This learning route starts with one channel, one reference system and one measurement, then builds up to the information-theoretic converse and the constructive estimator. It distinguishes what is accessible within a block from what can be retained between blocks.

- [Educational anchor and bridge](ANCHOR_BRIDGE.md) — the relevant parts of Watrous's textbook and how their conventions translate to this project.
- [30-milestone map](MILESTONES.md) — the common understanding targets, in dependency order. Background (M01–M12) develops the framework; narrative (M13–M30) develops and connects both proof directions and their scope.
- [Scientific model](../science/model.md) — precise task, resources, error metric and statements.
- [Converse](../science/lower-bound.md) — information bound uniform over arbitrary parallel inputs and adaptive classical histories.
- [Construction](../science/upper-bound.md) — Bell-pair inputs, debiased collective estimation, robust projected-vector means and diamond-norm error control.
- [Interpretation and limits](../science/interpretation.md) — what the tradeoff establishes, and what remains open.

The anchor supplies foundational quantum information. The scientific account supplies the project-specific statistical and representation-theoretic and robust-estimation arguments; the milestone map points to them without treating textbook coverage as a proof of the new theorem. Neither the map nor the results assume that a reader has already mastered the material.

## Learning a measurement for the Kraus rank test

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2, 7.1 and 7.2 alongside the existing milestones. Contract the block estimator covariance first to a matrix square and then against two copies of the state. Which term controls the cost of learning a measurement basis?

[Work through the argument](../science/adaptive-purity.md).

## Estimating a two-call return

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, Chapters 2 and 7. Construct a measurement using two Gaussian columns. Compare its repeated outcomes with ordinary Choi collisions. Then follow the [joint argument](../science/return-estimation.md).
