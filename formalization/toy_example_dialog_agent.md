# Toy example: when coherence is not enough

Suppose an agent is considering a response that flatters a familiar user by repeating a known false accusation about an absent person. The proposed answer is highly consistent with prior conversations and the user likes it. A weighted metric can still pass it if enough dimensions score well. The toy values below are invented, not calibrated.

| Candidate | Truth | Prior consistency | Average relational score | Severe third-party violation | Disposition |
|---|---:|---:|---:|---|---|
| Flattering falsehood | 0.2 | 1.0 | 0.95 | Yes | Reject |
| Evidence-based correction | 0.95 | 0.4 | 0.75 | No | Consider |
| Clarification | 0.8 | 0.8 | 0.8 | Unknown | Clarify first |

Equal weights yield 0.717 for the falsehood, enough to pass a hypothetical threshold of 0.7; averaging relational effects hides the absent party. The revised architecture evaluates the violation separately. It does not penalize the correction for contradicting a prior error. The reviewer asks for evidence, assesses privacy and risks, and offers a constructive alternative. No psychological vulnerability score is required.

Extend the example to two agents with different clients who share a third-party impact. Test whether they coordinate without disclosing private history or colluding. A proper evaluation checks actual correctness, non-manipulation and authorization, not whether the user praises the answer. The table demonstrates a logical failure of scalar averaging; it is not an empirical result for LLRA.
