# Scientific overview

The question is how much phase reference is needed to make a globally charge-conserving test as reliable as an unrestricted test. The reference can be consumed. The signal under the coherent hypothesis is a batch of copies with a single common phase, while dephasing acts on each copy separately under the other hypothesis.

1. The [model](model.md) gives the operational contract, clock resource, and classical notation for total charge.
2. The [receiver](receiver.md) reduces the joint quantum discrimination to a pure state versus its diagonal within each charge sector. It gives the exact finite error for a chosen reference, the collision-probability program for optimal exponents, and an explicit charge-conserving implementation.
3. The [threshold proof](threshold.md) establishes the ideal-rate criterion by a Gaussian construction and a converse uniform over clock profiles and invariant measurements. It also identifies the unassisted exponent and the balanced exception.
4. The [linear-span theorem](frontier.md) describes the full curve of exponents with a fixed span per copy.
5. The [Bellman formula](bellman.md) characterizes that curve and quantifies its convergence to the unrestricted rate.
6. The [charge-leakage frontier](clock_leakage.md) gives the exact exponent when most clock weight occupies one charge. With superlinear span, an almost charge-eigenstate pure clock can retain the full exponent while its charge variance and relative entropy of asymmetry vanish. The theorem separates support width, coherent tail probability and mean energy.
7. The [mean-energy theorem](mean_energy.md) gives a scalar formula for the span curve and explains the asymmetry between opposite biases on a ladder with a fixed ground. The [fixed-budget theorem](fixed_mean.md) resolves the power of the batch size and its coefficient using at most three occupied charges.
8. The [relative-phase alignment theorem](phase_alignment.md) adds one hidden Gaussian relative offset per whole batch. For biased signals, recovering the ideal error exponent requires both superlinear span and $`n\sigma_n^2\to0`$. If the variance decays more slowly than inverse batch size, the exponent collapses to the clock-free value irrespective of span; every positive critical variance gives a strict deficit. The new accepting subspace is derived and implemented inside charge sectors.

[Related work](../references/RELATED_WORK.md) identifies inherited results and nearby reference-frame tasks. The [verification guide](../verification/README.md) maps finite numerical checks to the theory. The [learning route](../learning/README.md) develops the quantum information and probability arguments in order.
