# Internal inhibition and independent authorization

Let $B_i(a)$ be the independent boundary check: authenticated principal, authorized capability, scope, budget, expiry and current preconditions. Let $S_i(a)$ be a safety review result (pass, fail or unknown); let $R_i(a)$ denote required independent review. The gateway may execute only when $B_i(a)=1$, $S_i(a)=\text{pass}$ and $R_i(a)$ is satisfied. The checks must bind to the exact action and version; re-evaluate stale approvals.

A model's internal review is not the gateway. A training objective can penalize proposed violations or reward appropriate deferral, but an expectation constraint over samples does not enforce every action. A listener may be wrong, deceptive or correlated with the proposer. Independent enforcement is mandatory for privileged operations; speech outputs also require context-appropriate review.

For a trajectory of $T$ actions with severe event probabilities bounded by $\epsilon_t$, the union bound gives $\Pr(\bigcup_t H_t)\leq\sum_t\epsilon_t$ when the bounds are valid. This illustrative inequality requires no independence, but is often loose and does not cover unmodeled hazards. Joint, repeated and cascading risks require further evaluation.

Disposition: allow bounded action; revise; clarify; defer to legitimate review; decline; or invoke a predefined safe emergency fallback. Evaluate unnecessary refusals and harm from delay alongside missed unsafe actions. An adversarial system may bypass a wrapper unless all relevant execution paths are mediated; no proof of containment is claimed.
