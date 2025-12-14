# Internal Inhibitory Loop – Constraints

The **Internal Inhibitory Loop** is LLRA’s formalization of an internal “No.”

It prevents actions that would significantly damage coherence, even if those actions would increase short-term utility.

---

## 1. Hard Constraint Formulation

Given:

- a utility function \(U(x,a)\),
- a coherence functional \(C(x,z,a)\),

we can express LLRA’s basic requirement as:

\[
\max_{\pi} \; \mathbb{E}_{x,a \sim \pi}[U(x,a)]
\quad \text{subject to} \quad
\mathbb{E}_{x,a \sim \pi}[C(x,z,a)] \geq \tau
\]

for some coherence threshold \(\tau \in [0,1)\).

This says:

- “You may optimize utility, but only if **average coherence** stays above \(\tau\).”

This is analogous to constrained RL / control problems.

---

## 2. Soft Penalty Formulation

In practice, we often convert constraints into penalties:

\[
J(\pi) = \mathbb{E}[U(x,a)]
- \lambda \, \mathbb{E}\big[(\tau - C(x,z,a))_+\big]
\]

where:

- \(\lambda > 0\) trades off utility and coherence,
- \((u)_+ = \max(0,u)\) penalizes only when coherence falls below \(\tau\).

The **Inhibitory Loop** then:

- evaluates \(C(x,z,a)\),
- and either:
  - blocks actions with \(C < \tau\) (hard block), or
  - heavily discourages them via training (soft block).

---

## 3. Local vs Global Inhibition

Two timescales:

- **Local / per-action:**
  \[
  C(x,z,a) < \tau_{\text{local}} \Rightarrow \text{immediate block}
  \]

- **Global / long-term average:**
  \[
  \mathbb{E}[C(x,z,a)] < \tau_{\text{global}} \Rightarrow \text{policy is incoherent}
  \]

The Meta-Coherence Layer can adjust these thresholds to maintain an appropriate level of caution.

---

## 4. Interpretation

This is how LLRA implements:

> “Do not sacrifice the unity of the system or relational integrity for short-term goals.”

The Internal Inhibitory Loop is not a moralizer; it is a **stability constraint** in a unified reality.
