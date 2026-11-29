# LLRA 2.0 formalization overview (candidate model)

These equations are conceptual specifications for experiments, not proofs of alignment. Assume partial observability, heterogeneous policies, dynamic relationships, uncertain effects and bounded authority. Do not presume an agent has the full world state or can reliably measure another's well-being.

Let $x_t$ be environment state, $P_t$ a set of participants (human, artificial, collective, or represented nonparticipants), $o_{i,t}$ agent-specific observations, $z_{i,t}$ permitted internal/relational state, and $a_{i,t}$ a proposed action. The joint transition is $x_{t+1}\sim T(\cdot\mid x_t,\mathbf a_t)$. The agent has a belief model $b_{i,t}(x)$, not oracle access. Its proposal policy is $\pi_i(a\mid o_{i,t},z_{i,t})$.

The relational graph $G_t$ represents scoped commitments, permissions, dependencies and affected interests; estimates are uncertain and access-filtered. See [graphs](relational_graphs.md).

Instead of optimizing a weighted coherence score, use a vector of epistemic reliability, per-party risk, agency impact, commitment integrity and uncertainty. Define admissibility $A_{i,t}$ by independently enforced authorization and review constraints. Among admissible alternatives, compare task utility and other objectives using a disclosed decision rule; if important tradeoffs remain unresolved, defer to appropriate review. See [coherence](coherence_functional.md) and [inhibition](inhibitory_loop_constraints.md).

Continuity measures unexplained drift in comparable circumstances, not all change. Correction and constitutional governance are separate. See [continuity](continuity_regularization.md) and [meta-coherence](meta_coherence_layer.md).

Collective effects depend on joint actions and distributional outcomes, not just individual evaluations. For candidate joint action $\mathbf a$, a review may evaluate cumulative risks, correlated failures and authority concentration under a specified jurisdiction. No universal aggregation rule is assumed. See [collective constraints](collective_constraints.md).

A [toy example](toy_example_dialog_agent.md) illustrates why average scores are insufficient. The [evaluation protocol](../evaluation/protocol.md) specifies comparison groups, measurements and falsification conditions.
