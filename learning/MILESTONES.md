# Thirty milestones for finite-clock coherence testing

The first 12 milestones build the experiment from biased qubits, independent dephasing and the global phase restriction. The last 18 develop the charge-sector receiver, identify the span needed for the unrestricted exponent, account for the intermediate rates, and distinguish that span from charge leakage and relative-phase alignment. The narrative gets more space because the receiver, the converse and the rate frontier each connect different finite and asymptotic arguments.

The [Watrous bridge](WATROUS_BRIDGE.md) identifies the textbook material used along the way. The [scientific account](../science/README.md) gives the complete proofs.

## Background and preliminaries

### M01 A biased two-level signal

**Central question.** What do the two amplitudes of the coherent signal specify?

**Understanding target.** Interpret the signal as a normalized superposition of charge-0 and charge-1 states, with excited-state probability $`p`$.

**Dependencies and story role.** Begin with a single preparation and its two basis states.

**Conceptual connection.** The laboratory phase determines the relative phase offered by the preparation.

**Source pointers.** [Signal model](../science/model.md)

### M02 Independent dephasing

**Central question.** What changes when a single signal is dephased?

**Understanding target.** Identify the off-diagonal entries that disappear and the diagonal probabilities that remain.

**Dependencies and story role.** Uses M01 to define the two hypotheses on a single signal.

**Conceptual connection.** An excitation measurement alone gives identical probabilities under the two labels.

**Source pointers.** [Signal model](../science/model.md)

### M03 Signal words and their weights

**Central question.** Why can coherence be visible when several one-copy populations agree?

**Understanding target.** Distinguish a binary word from its Hamming weight and read the tensor-product preparation as amplitudes on all words.

**Dependencies and story role.** Uses M01–M02 to assemble the preparations on $`n`$ independent copies.

**Conceptual connection.** Different words can share a weight, leaving room to test coherence even if the measurement preserves the signal charge.

**Source pointers.** [Signal model](../science/model.md)

### M04 The clock as a supplied state

**Central question.** What physical resource does a finite clock provide?

**Understanding target.** Represent a pure clock by amplitudes on integer charges. Measure its span from the smallest to the largest occupied charge.

**Dependencies and story role.** Uses M01 and M03 to match the clock charge units to one signal gap.

**Conceptual connection.** Shifting every clock charge by the same integer relabels joint sectors. Coherence across distinct charges is the supplied resource.

**Source pointers.** [Clock model](../science/model.md)

### M05 Global phase and the common frame

**Central question.** Which phase is unknown, and which alignment is promised?

**Understanding target.** Track a common phase rotation of the signals and clock. Recognize that the pure signals and the supplied clock share the same orientation.

**Dependencies and story role.** Uses M01–M04 to state the joint preparation before measurement.

**Conceptual connection.** A common unknown phase preserves relative phase information. Independent phase averaging of the clock would destroy the resource used in the receiver.

**Source pointers.** [Clock model](../science/model.md)

### M06 Binary decisions with equal priors

**Central question.** How do the two decision errors enter the score?

**Understanding target.** Compute the average of the two conditional error probabilities. Each run supplies a mandatory label, and the clock may be consumed.

**Dependencies and story role.** Uses M02 and M05 to separate the two preparation labels from the receiver's outcomes.

**Conceptual connection.** A receiver can accept one label with certainty and still make errors on the other label.

**Source pointers.** [Model](../science/model.md) · [Worked example](WORKED_EXAMPLE.md)

### M07 Charge-preserving measurement

**Central question.** Which superpositions can the receiver test?

**Understanding target.** Recognize a charge-preserving measurement as one whose effects leave each joint charge sector invariant.

**Dependencies and story role.** Uses M03–M06 to specify available measurements on the joint system.

**Conceptual connection.** Moving an excitation between signal and clock can keep the total charge fixed, making interference accessible.

**Source pointers.** [Charge model](../science/model.md)

### M08 Phase averaging

**Central question.** Why can the analysis remove all cross-sector matrix elements?

**Understanding target.** Use a common rotation and phase averaging to obtain a block-diagonal state with exactly the same measurement statistics.

**Dependencies and story role.** Uses M05 and M07 to connect the restriction on effects to a simplification of the state pair.

**Conceptual connection.** The averaging removes coherence across total charges while preserving coherence within each sector.

**Source pointers.** [Watrous bridge](WATROUS_BRIDGE.md) · [Charge model](../science/model.md)

### M09 Optimal discrimination of a pair

**Central question.** What does trace distance say about the best binary decision?

**Understanding target.** Use the equal-prior Holevo–Helstrom expression and the positive eigenspace of the difference operator.

**Dependencies and story role.** Uses M06 and M08 to locate the unrestricted optimum inside an allowed sector.

**Conceptual connection.** The measurement's decision advantage is one half of the trace distance, which itself is one half of the trace norm of the difference.

**Source pointers.** [Watrous §3.1.1](https://jhwatrous.github.io/TQI.3.pdf#page=5) · [Watrous bridge](WATROUS_BRIDGE.md)

### M10 Projection and pure-state fidelity

**Central question.** How does a projection onto one pure hypothesis relate to the minimum error?

**Understanding target.** Identify squared fidelity with projection acceptance against the other hypothesis and apply the trace-distance bound to it.

**Dependencies and story role.** Uses M06 and M09 to compare a direct measurement with the exact optimum.

**Conceptual connection.** The projection's error stays within a factor of two of the optimum when one hypothesis is pure.

**Source pointers.** [Watrous §3.2.1](https://jhwatrous.github.io/TQI.3.pdf#page=19) · [Watrous §3.2.3](https://jhwatrous.github.io/TQI.3.pdf#page=38)

### M11 Rates on a logarithmic scale

**Central question.** When do different finite errors produce the same rate?

**Understanding target.** Interpret an error exponent as the large-$`n`$ rate of $`-\log(\mathrm{error})/n`$ and distinguish that rate from a finite error probability.

**Dependencies and story role.** Uses M06 and M10 to translate constant-factor error comparisons.

**Conceptual connection.** Multiplying an error by a constant or by $`\exp(o(n))`$ preserves its exponent. Exponents are the resource comparison used below.

**Source pointers.** [Finite receiver](../science/receiver.md) · [Span threshold](../science/threshold.md)

### M12 The complete experiment

**Central question.** Which systems, states and operations enter the clock-span question?

**Understanding target.** Specify the two independent-copy hypotheses, their shared orientation with a label-independent clock, joint charge-preserving binary readout, and the span budget.

**Dependencies and story role.** Combines M01–M11 into the experiment before optimizing its clock.

**Conceptual connection.** Choosing a clock and choosing a joint measurement are different decisions. The task is to recover the unrestricted exponent in this defined interface.

**Source pointers.** [Model](../science/model.md) · [Scientific overview](../science/README.md)

## Narrative and innovation

### M13 The common sector distribution

**Central question.** Why can measuring total charge leave the posterior odds unchanged?

**Understanding target.** Convolve the binomial signal-weight law with the clock charge law to obtain the sector probabilities shared by the two hypotheses.

**Dependencies and story role.** Uses M03–M08. First reduce the physical test to conditional pairs.

**Conceptual connection.** The sector contains information about signal weight and clock charge, while the label prior stays one to one.

**Source pointers.** [Finite receiver](../science/receiver.md)

### M14 Two conditional states

**Central question.** What survives inside a populated charge sector?

**Understanding target.** Construct the coherent vector and the diagonal alternative from the same conditional word probabilities.

**Dependencies and story role.** Uses M08 and M13 to build the two operators supplied to binary discrimination.

**Conceptual connection.** Their shared diagonal represents equal populations. Cross-word entries encode the hypothesis.

**Source pointers.** [Finite receiver](../science/receiver.md) · [Worked example](WORKED_EXAMPLE.md)

### M15 The exact finite receiver

**Central question.** How can the trace distance be evaluated without treating a large dense matrix as a black box?

**Understanding target.** Recognize the difference as a rank-one update of a negative diagonal matrix. Identify when its single positive eigenvalue solves a scalar equation.

**Dependencies and story role.** Uses M09 and M14 to obtain the optimal finite error by sector.

**Conceptual connection.** A sector supported on one word gives no information. In a larger sector one positive eigenvalue determines the conditional decision advantage.

**Source pointers.** [Finite receiver](../science/receiver.md)

### M16 The coherent-vector receiver

**Central question.** What is the cost of using a simpler allowed measurement?

**Understanding target.** Project onto the coherent vector in each sector and interpret the false positive as the collision probability of two independent conditional words. Understand how reversing a charge-preserving preparation implements the projector.

**Dependencies and story role.** Uses M10 and M14–M15 to obtain a receiver with the same exponent and zero coherent rejection.

**Conceptual connection.** The factor-of-two comparison gives both receivers the same exponent even when their exact finite errors differ.

**Source pointers.** [Watrous bridge](WATROUS_BRIDGE.md) · [Finite receiver](../science/receiver.md)

### M17 Optimizing the clock profile

**Central question.** Which degrees of freedom matter for the asymptotic comparison?

**Understanding target.** Reduce clock choice to charge probabilities and understand why pure clocks suffice and extra multiplicity within a charge sector adds no benefit.

**Dependencies and story role.** Uses M04 and M13–M16 to identify the remaining optimization.

**Conceptual connection.** The false positive is a convex quadratic-over-linear objective in the charge probabilities. Optimizing it gives the error exponent.

**Source pointers.** [Finite receiver](../science/receiver.md) · [Finite-ratio frontier](../science/frontier.md)

### M18 The no-clock baseline

**Central question.** Where does the first nonzero rate come from without a coherent clock?

**Understanding target.** Use the uniform conditional distribution on words of a given weight and recover the baseline rate from their binomial multiplicities.

**Dependencies and story role.** Uses M03 and M13–M16 to specialize to a charge eigenstate.

**Conceptual connection.** One signal with a definite-charge clock gives identical conditional states. Repeated signals supply their own within-weight interference.

**Source pointers.** [Span threshold](../science/threshold.md) · [Worked example](WORKED_EXAMPLE.md)

### M19 The unrestricted benchmark

**Central question.** What rate would an unrestricted coherent test attain?

**Understanding target.** Compute the repeated overlap from $`Z=(1-p)^2+p^2`$ and identify $`C_\infty=-\log Z`$.

**Dependencies and story role.** Uses M10–M11 and M18 to specify the target that the clock is meant to recover.

**Conceptual connection.** For biased signals the unrestricted rate exceeds the no-clock rate. At balanced bias the two rates coincide.

**Source pointers.** [Span threshold](../science/threshold.md)

### M20 Why a sublinear span cannot help the exponent

**Central question.** How can an atypical word pin a global error rate?

**Understanding target.** Locate the all-majority word in the collision sum and use the binomial probability of a span-sized range to bound its contribution.

**Dependencies and story role.** Uses M16 and M18–M19 to turn a rare conditional event into a converse.

**Conceptual connection.** Concentration around typical signal weights leaves rare sector events that still matter to the exponent.

**Source pointers.** [Span threshold](../science/threshold.md)

### M21 The tilted distribution

**Central question.** Why does a second binomial parameter appear in the converse?

**Understanding target.** Normalize the squared word probabilities and identify the new parameter $`p_2=p^2/Z`$ after charge reversal gives $`p\lt 1/2`$.

**Dependencies and story role.** Uses M16 and M19–M20 to find the weights relevant to false positives.

**Conceptual connection.** The collision law and the ordinary sector law favor different signal weights. Their separation persists as the number of signals grows.

**Source pointers.** [Span threshold](../science/threshold.md)

### M22 A converse valid for every linear-span clock

**Central question.** How can the proof find a strict loss without knowing the shape of the clock?

**Understanding target.** Explain how exponential tilting and Cauchy–Schwarz turn the span budget into a bound on successive drops of a normalized log moment.

**Dependencies and story role.** Uses M17 and M21 to convert finite support into a uniform limitation.

**Conceptual connection.** A clock of any fixed multiple of the signal count has a finite total drop to distribute over positive dyadic scales. At one scale the drop is too small to erase the separation of the two signal laws.

**Source pointers.** [Span threshold](../science/threshold.md)

### M23 A superlinear clock that attains the ideal exponent

**Central question.** What clock profile keeps the sector conditional distributions close enough to the unrestricted word law?

**Understanding target.** Follow the broad truncated Gaussian profile and separate the near-flat likelihood ratios on an interior window from the exponentially small tail.

**Dependencies and story role.** Uses M16, M19 and M22 to match the ideal benchmark with a construction.

**Conceptual connection.** The flatness requirement is on the exponential scale over all possible signal weights. The residual tail must be compared with the ideal error rate.

**Source pointers.** [Span threshold](../science/threshold.md)

### M24 The sharp recovery criterion

**Central question.** What span growth is necessary and sufficient for equality with the unrestricted rate?

**Understanding target.** Combine the uniform finite-ratio converse and superlinear construction. Handle sequences that have a bounded-ratio subsequence and the balanced-bias exception.

**Dependencies and story role.** Combines M18–M23 into the main threshold result.

**Conceptual connection.** For biased signals the ideal rate requires $`L/n\to\infty`$. A sublinear span yields the unassisted exponent, while a finite positive ratio gives a separate regime.

**Source pointers.** [Span threshold](../science/threshold.md)

### M25 Composition of block tests

**Central question.** Why can one compare the finite clock optimization at different block sizes?

**Understanding target.** Join independent block clocks, add their charge spans, and accept the coherent label when both sector receivers accept.

**Dependencies and story role.** Uses M16–M17 and M24 to relate the finite objective to an asymptotic frontier.

**Conceptual connection.** The resulting submultiplicative collision cost yields a limiting rate for a fixed span ratio.

**Source pointers.** [Finite-ratio frontier](../science/frontier.md)

### M26 Shape of the finite-ratio frontier

**Central question.** Why is there a continuous interpolation between the two baseline rates?

**Understanding target.** Explain how block time sharing gives concavity and how the strict finite-ratio gap and approach to the unrestricted rate imply strict increase.

**Dependencies and story role.** Uses M20 and M22–M25 to connect the limiting regimes.

**Conceptual connection.** The ratio $`\lambda`$ indexes rates $`C(\lambda)`$. Equality with the unrestricted rate occurs only at an unbounded ratio for biased signals.

**Source pointers.** [Finite-ratio frontier](../science/frontier.md)

### M27 A Bellman equation for the rate gap

**Central question.** Why does the finite-ratio optimization admit a fixed-point description, and what controls its large-ratio deficit?

**Understanding target.** Rewrite clock probabilities as exponential profiles and use binomial large deviations and log sums to expose the half-contractive max–min map. Relate the step in the optimized charge profile to the difference $`p-p_2`$ between the ordinary and tilted signal charges, and recover the sharp logarithmic decay rate.

**Dependencies and story role.** Uses M21 and M25–M26 to convert the finite variational problem to a continuum equation and describe the approach to the unrestricted rate.

**Conceptual connection.** The fixed point represents the asymptotic cost of arranging clock weights across total-charge sectors. The large-ratio law takes large signal batches at a fixed span ratio first, and then varies that ratio.

**Source pointers.** [Bellman characterization](../science/bellman.md)

### M28 The coherent-tail reliability frontier

**Central question.** How much probability outside a single clock charge is needed to recover the unrestricted error exponent?

**Understanding target.** Retain the dominant-charge term in the collision formula to derive the converse using binomial types. Follow the pure Gaussian-tail construction and recover the three regimes of the leakage-rate law.

**Dependencies and story role.** Uses M16, M18–M19, M21 and M23–M24 to compare charge leakage with the previously established span resource.

**Conceptual connection.** Very small coherent tails change an already exponentially small error. An incoherent mixture that supplies the dominant charge on most trials cannot achieve the improvement. A vanishing variance or coherence entropy is consistent with a wide occupied charge interval.

**Source pointers.** [Charge-leakage frontier](../science/clock_leakage.md) · [Worked example](WORKED_EXAMPLE.md)

### M29 The relative-phase accuracy threshold

**Central question.** Which relative phase precision is needed to keep an exponential improvement from a wide clock?

**Understanding target.** Model a single hidden Gaussian offset shared by the coherent batch. Derive the positive rank-one witness and explain the distinct filtering rates at $`p`$ and $`p_2`$. Follow the small-excitation subspace test and its multiplicative charge-sector bounds.

**Dependencies and story role.** Uses M05, M12–M18, M21, M23–M24 and M28 to relax the relative-alignment promise without conflating it with span or leakage.

**Conceptual connection.** Unobserved common phase noise has a different effect from independent dephasing. For biased signals the ideal exponent requires both superlinear span and $`n\sigma_n^2\to0`$; any fixed positive critical value incurs a deficit. The original rank-one pure witness must be replaced by a subspace receiver when the coherent hypothesis is mixed.

**Source pointers.** [Relative-phase alignment threshold](../science/phase_alignment.md) · [Watrous bridge](WATROUS_BRIDGE.md#test-a-mixed-coherent-hypothesis-after-relative-phase-noise)

### M30 The complete resource account

**Central question.** What can the finite clock accomplish, and what does the theorem leave to an implementation?

**Understanding target.** Explain the receiver, the three span regimes, the exact charge-leakage law and the sharp relative-phase variance threshold. Separate occupied span from charge variance and mean energy, and distinguish finite verifier evidence from the uniform converse and asymptotic construction.

**Dependencies and story role.** Synthesizes M12–M29 from the experiment to the exact finite aligned receiver, limiting rates and mixed-hypothesis alignment threshold.

**Conceptual connection.** The span, leakage and alignment laws price different aspects of a supplied disposable reference. Finite sector eigenvalue and collision checks test normalization and finite bounds, while the general rate conclusions require the analytic arguments. Mean energy, native compilation, acquisition of alignment accuracy, reference return and the joint leakage-plus-alignment optimum define different questions.

**Source pointers.** [Scientific overview](../science/README.md) · [Model](../science/model.md) · [Span threshold](../science/threshold.md) · [Charge leakage](../science/clock_leakage.md) · [Phase alignment](../science/phase_alignment.md) · [Verification](../verification/README.md)
