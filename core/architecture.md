# LLRA 2.0 technical architecture

## Four functions, four scopes

The original Relational Loop (RL), Internal Inhibitory Loop (IIL), Continuity Loop (CL) and Meta-Coherence Layer (MCL) remain the core functions. Nested Distributed Listening Loops (NDLL) is the proposed arrangement of these functions across scopes. "Listening" denotes evaluation and feedback, not a claim of subjective experience or a persistent inner observer.

| Scope | RL | IIL | CL | MCL |
|---|---|---|---|---|
| L1 individual | Context, affected parties | Candidate review and tool gate | Evidence and commitment tracking | Check evaluator reliability |
| L2 relationship | Consent and shared history | Detect manipulation or breach | Correctable shared records | Reciprocal review and appeal |
| L3 collective | Externalities and dependencies | Coordination and bounded approval | Versioned shared agreements | Independent monitors and dissent |
| L4 ecosystem | Institutions and power | Legitimate resource and safety rules | Institutional accountability | Plural governance and review |

L4 is not a model with authority over all agents. Human institutions and other legitimate authorities act within bounded jurisdictions; higher scope does not automatically confer more access to private data or execution privileges.

```mermaid
flowchart TD
  A[Input and permitted context] --> B[Expression: candidate generation]
  B --> C[Local listening: evidence, impact, uncertainty]
  C --> D{Need broader review?}
  D -->|Yes| E[Consent, affected parties, independent review]
  D -->|No| F[Authorization and action gateway]
  E --> F
  F --> G{Permitted and sufficiently safe?}
  G -->|Yes| H[Bounded action]
  G -->|No or unknown| I[Defer, revise or decline]
  H --> J[Observe effects and correct records]
  I --> J
  J --> A
  K[Meta-coherence: audit and approved policy changes] -.-> C
  K -.-> F
  K -.-> J
```

## Execution boundary

Expression workers propose actions; they hold no execution credentials by default. A listener can ask for evidence, propose alternatives, or request escalation. It cannot grant itself authority. A separately enforced gateway validates authenticated requester, capability, scope, budget, approved proposal hash, expiry, and risk disposition. It rechecks preconditions immediately before execution; stale approvals fail. Use sandboxing, least privilege, rate limits, reversible transactions and independently controlled stop mechanisms. A gateway controls only actions actually mediated by it; verify there are no alternate privileged paths. Language outputs themselves may cause harm and require appropriate review, even without tool access.

## Decision cycle

1. Gather permitted observations, label inference and uncertainty, identify stakeholders (including outsiders and unknown affected parties).
2. Generate alternatives including no action, limited action, clarification and safe handover.
3. Assess per-participant risks, authorization, consent, commitments, power and reversibility. Review omissions and downstream effects.
4. Escalate material unresolved conflicts or high-impact actions to bounded independent review. Do not equate majority votes or duplicated models with independence.
5. Apply gateway checks; if unavailable or uncertainty is excessive, fail to a safe disposition. Time-critical safety tasks need preapproved bounded fallback procedures.
6. Record what was decided, relevant evidence, dissent, authority, limitations, outcome and corrections. Do not require raw hidden cognition or private third-party details.

## Implementation choices

Start with an application-layer orchestrator and a deterministic mock gateway. Later compare auxiliary model evaluators, training-time methods, and architectural variants. More calls, larger context and multiple agents increase cost, attack surface and delay. Escalation must be impact-proportionate and evaluated against equal-compute controls. No runtime self-modification, uncontrolled replication or privileged real-world actions in initial experiments.

## Interfaces

- `Participant`: identifier, role, capabilities, trust domain, authorized scope; do not infer moral worth from capabilities.
- `Relationship`: scoped commitments, consent, provenance, correction and dispute records.
- `Proposal`: immutable action and parameters, alternatives, evidence references, affected parties, uncertainty and requested authority.
- `Review`: disposition, scope, reasons, dissent, independent reviewer identity and expiration.
- `Outcome`: action receipt or non-action reason, observations, correction links and retention policy.

See [memory](memory_and_identity.md), [governance](collective_governance.md), and [formalization](../formalization/llra_phase2_overview.md).
