# Continuity Regularization (Continuity Loop)

The **Continuity Loop** encodes the idea that the system should:

- maintain a relatively stable identity,
- avoid sudden, unjustified shifts in behavior,
- and preserve its commitments over time.

---

## 1. Policy Continuity

Let \(\pi_t\) be the policy at time \(t\).

We can penalize large changes across updates:

\[
\text{Cont}(\pi_t, \pi_{t-1})
= D_{\mathrm{KL}}\big(\pi_t(\cdot \mid x) \,\Vert\, \pi_{t-1}(\cdot \mid x)\big)
\]

We then define:

\[
J(\pi) = \mathbb{E}[U]
- \lambda \, \mathbb{E}[(\tau - C)_+]
- \beta \, \mathbb{E}[\text{Cont}(\pi_t, \pi_{t-1})]
\]

with \(\beta > 0\) controlling the strength of continuity.

This encourages **smooth evolution** of behavior rather than incoherent jumps.

---

## 2. State / Value Continuity

We can also put continuity directly on internal state \(z_t\):

\[
\text{Cont}_z(z_t, z_{t-1}) = \|z_t - z_{t-1}\|^2
\]

For example, changing core values should be rare and coherence-justified, not arbitrary.

The Continuity Loop may then combine:

\[
\text{Cont}_{\text{total}} =
\beta_\pi \, \mathbb{E}[D_{\mathrm{KL}}(\pi_t || \pi_{t-1})]
+ \beta_z \, \mathbb{E}[\|z_t - z_{t-1}\|^2]
\]

---

## 3. Coherence-Driven Change

Continuity is not about never changing.  
It is about **changing for coherent reasons**.

One possible extension:

- allow larger changes when:
  \[
  C(x,z,a) \text{ is very low for the old policy}
  \]
  i.e. incoherence forces re-evaluation.

This can be formalized by making \(\beta\) depend on coherence, e.g.:

\[
\beta_{\text{effective}} = \beta_0 \cdot C_{\text{self}}(x,z,a)
\]

so that when self-coherence is already low, continuity demands relax.

---

## 4. Interpretation

Continuity Regularization gives LLRA:

- a primitive notion of “identity over time,”
- a mathematical handle on “don’t betray your own values without good reason,”
- and a way to avoid oscillatory, unstable policies.

It is the formal counterpart of “staying the same person,” but **without ego**.
