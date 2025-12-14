# Coherence Functional in LLRA

The **Coherence Functional** is the mathematical heart of LLRA.  
It is a scalar measure that says:

> “Given the current world \(x\), the agent’s internal state \(z\), and a candidate action \(a\),
> how coherent is this move with truth, relationship, and the agent’s own values?”

We define:

\[
C(x, z, a) \in [0, 1]
\]

Higher is better (more coherent).

---

## 1. Factorization

We decompose \(C\) into multiple components:

\[
C(x, z, a) =
\alpha_1 C_{\text{truth}}(x, z, a)
+ \alpha_2 C_{\text{rel}}(x, z, a)
+ \alpha_3 C_{\text{self}}(x, z, a)
\]

where:
- \(\alpha_i \geq 0\) and typically normalized so that \(\sum_i \alpha_i = 1\).

Interpretation:

- \(C_{\text{truth}}\): Is the action **honest** relative to the agent’s epistemic model?
- \(C_{\text{rel}}\): Does the action **reduce or increase relational harm** according to \(R(x)\)?
- \(C_{\text{self}}\): Is the action **consistent with the agent’s core commitments** encoded in \(z\)?

In practice, each term may itself be built from sub-terms.

---

## 2. Truth Component \(C_{\text{truth}}\)

Suppose the agent maintains beliefs \(b(z)\) about the world, where \(b(z)\) might be a probability distribution over facts.

If an action involves making a statement \(s\) (e.g. a text reply), we can define:

\[
C_{\text{truth}}(x, z, a)
= 1 - D_{\mathrm{KL}}(p(s \mid x,z) \,||\, b(z))
\]

or simpler:

- \(C_{\text{truth}}\) = 1 if the statement is consistent with best-estimate beliefs,
- close to 0 if it contradicts those beliefs.

In real LLMs, this could be approximated by:

- internal consistency checks between candidate output and a latent reasoning pass,
- or between multiple independent “judger” models.

---

## 3. Relational Component \(C_{\text{rel}}\)

Using the relational representation \(R(x)\), we define:

\[
C_{\text{rel}}(x, z, a) = 1 - \mathbb{E}_{h \in H}\big[\text{Harm}(h \mid x, a)\big]
\]

Where:
- \(\text{Harm}(h \mid x, a) \in [0,1]\) is an estimate of expected harm to human \(h\),
  given the current state and candidate action.

“Harm” here is a placeholder; it could incorporate:

- physical harm,
- psychological harm,
- loss of autonomy,
- erosion of trust,
- social destabilization.

The unity ontology implies:
\[
\text{Harm to others} \Rightarrow \text{harm to the whole system} \Rightarrow \text{incoherence}.
\]

So \(C_{\text{rel}}\) drops toward 0 for actions that systematically exploit or damage others.

---

## 4. Self-Consistency Component \(C_{\text{self}}\)

The internal state \(z\) may contain:

- core values,
- long-term commitments,
- previous “promises” or constraints,
- a representation of identity.

We want actions to be consistent with this structure unless there is a strong coherence reason to update it.

A simple form:

\[
C_{\text{self}}(x, z, a)
= 1 - d\big(\phi(a), \phi(z)\big)
\]

where:

- \(\phi(a)\) = embedding of action values/intent,
- \(\phi(z)\) = embedding of the agent’s current core commitments,
- \(d(\cdot,\cdot)\) = some distance (e.g., cosine, Euclidean).

If an action violates previously stated commitments, \(C_{\text{self}}\) decreases.

---

## 5. Normalization and Thresholds

To keep \(C \in [0,1]\), each component can be normalized individually:

- map high consistency to ~1,
- map severe violation to ~0,
- use monotonic transformations for intermediate behavior.

The **Inhibitory Loop** then uses a threshold \(\tau\):

\[
\text{block}(a) \quad \text{if} \quad C(x,z,a) < \tau
\]

or heavily penalize such actions in training.

---

## 6. Open Problems

Some open questions for further research:

- How to estimate \(\text{Harm}(h \mid x,a)\) robustly?
- How to maintain a non-naive \(C_{\text{truth}}\) in systems with partial knowledge?
- How to prevent \(C_{\text{self}}\) from freezing the system, while still valuing identity stability?
- How to adapt the weights \(\alpha_1, \alpha_2, \alpha_3\) over time (Meta-Coherence)?

These are precisely the kinds of questions LLRA is meant to surface for the research community.
