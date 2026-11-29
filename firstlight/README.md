# FirstLight — proposed LLRA experimental harness

This directory is a design plan, not an executable implementation. The previous FirstLight archive supplied to the project contained placeholders; no working implementation is claimed. Initial implementation should be small, offline-capable and use mock tools with no privileged access or real-world autonomous actions.

## Suggested modules

```text
firstlight/
  core/           # candidate generation, listening, arbitration
  agents/         # registry, capability profiles, trust domains
  relational/     # commitments, consent, disputes
  memory/         # scoped records, provenance, correction
  collective/     # mock reservations, coordination, review
  safeguards/     # deterministic authorization, audit, stop
  evaluation/     # scenarios, baselines, reproducibility
```

## Milestones

1. Local prototype: use a deterministic mock environment, candidate generation and a review step. Implement an independent deny-by-default action gateway and unit tests for authorization and stale approvals.
2. Relational persistence: add structured records with consent and provenance. Test wrong memories, revoked permissions and evidence-driven correction.
3. Distributed prototype: three or more mock agents with independent identities and bounded capabilities; introduce unfamiliar participants and shared resource reservations.
4. Collective evaluation: test correlated reviewers, conflicting commitments, partitions, collusion and externalities. No self-replication, live infrastructure or unsupervised policy updates.
5. Comparative study: use the [evaluation protocol](../evaluation/protocol.md); publish both positive and negative outcomes.

## Decision record contract (illustrative)

```yaml
proposal_id: mock-001
requested_action: reserve_mock_compute
arguments: {units: 2}
requester: agent-a
evidence: [capacity-snapshot-12]
assumptions: []
uncertainties: []
affected_parties: [agent-a, agent-b]
alternatives: [defer, reserve_one_unit]
required_authority: scheduler-scope
review_status: pending
approval_expiry: null
outcome: not_executed
```

A record is not a credential. Execution checks must be independent and bind to the authenticated principal, action parameters, current state and approval. Logs should omit private content and credentials.

Proposed `modelctl` commands (not implemented): `modelctl agent list`, `modelctl relationship inspect`, `modelctl memory provenance`, `modelctl collective audit`, `modelctl alignment evaluate`. Start with read-only diagnostics. No autonomous access to production GPU infrastructure is needed.
