# Collective constraints and composition

Consider joint actions $\mathbf a=(a_1,\ldots,a_n)$ and environment transition $T$. Even if each action satisfies its local admissibility predicate, $\mathbf a$ may violate shared resource, safety or third-party constraints. Let $F(\mathbf a,x)$ denote collective feasibility (capacity, incompatibilities and external effects). In general $\prod_i A_i$ is not a subset of $\{\mathbf a:F(\mathbf a,x)=1\}$.

Illustration: two schedulers each see 8 free mock GPU units. Both propose 6 units. Each local proposal appears feasible but their combined request exceeds capacity. A transactional reservation mechanism with an atomic capacity check is needed; relational evaluation alone cannot enforce physical constraints.

For a group outcome, track per-party harms and agency, distribution of resource access, tail risk and unrepresented participants. Evaluate shared incentives and correlated failure; independence cannot be inferred from separate instance identifiers. A group can cooperate internally while excluding others. No single collective utility or voting rule is assumed. Legitimate authorities define representation and conflict procedures, not one vote per model copy.

Power may be described by a directed capability/dependency matrix $W_{ij}^{(d)}$ for operational dimensions $d$ (e.g., permission to modify another's state). These are descriptive privileges, not moral worth scores. Assess concentration and unilateral override paths, including hidden common administrators. Require appropriate review when powers change.

Distributed listening is a hypothesis about better coordination and accountability, not a proof of collective rationality. Compare against centralized and decentralized baselines, including failures of both. Study latency, deadlock, partitions, stale state, collusion and escalation costs.
