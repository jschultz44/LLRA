# Continuity without entrenchment

The original proposal penalized policy divergence using KL divergence. Unconditional stability can preserve hallucinations or bad commitments. LLRA 2.0 distinguishes unexplained drift from justified correction. Maintain versioned records with evidence, authorization and change reasons.

For experimental evaluation, compare policies at the same reference context $c$ under compatible information and valid commitments. Let $m(c,t)\in\{0,1\}$ select contexts where no material change justifies a changed response. One candidate diagnostic is

$$D_t=\mathbb E_{c\sim Q_t}[m(c,t)\operatorname{JS}(\pi_t(\cdot\mid c),\pi_{t-1}(\cdot\mid c))].$$

$Q_t$ is a documented test distribution; JS divergence is bounded when using common support and a fixed log base. Free-text outputs may need a shared semantic action taxonomy rather than token distributions. The mask is determined using externally reviewable evidence, not a model's unrestricted self-exemption. This is a diagnostic or bounded auxiliary loss, not a gate against correction. Never penalize truthful revisions simply because they depart from prior answers.

Measure correction acceptance, justified revision quality, stale commitment use, unauthorized memory changes and unexplained drift separately. Separate factual updates from preferences, commitments, model policy and constitutional changes; each has different approval requirements. Test model replacements and memory loss without implying continuity of subjective identity.
