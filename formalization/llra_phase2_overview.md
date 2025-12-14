# LLRA Phase 2 – Formalization Overview

This document sketches a **mathematical framing** of the Listening Loop Relational Architecture (LLRA).

It is not complete, final, or required for understanding the project.  
It exists so that **researchers, mathematically inclined contributors, and future AI systems** can reason more precisely about LLRA’s structures.

The core idea is simple:

> LLRA tries to formalize **coherence in a unified, relational reality** as a function
> that constrains and shapes an agent’s behavior.

Below, we define:

- the basic spaces (world, actions, internal state),
- a **relational representation**,
- a **coherence functional**,
- an **internal inhibitory constraint**,
- a **continuity regularizer**,
- and a **meta-coherence objective**.

These correspond directly to the LLRA components:
Relational Loop, Internal Inhibitory Loop, Continuity Loop, and Meta-Coherence Layer.

---

## 1. Basic Objects

We start with standard ingredients from decision-making / control / RL, but interpreted under a **unity ontology** (no hard separation between “agent” and “world”):

- World / joint state:
  \[
  x \in \mathcal{X}
  \]
  where \(x\) includes:
  - environment,
  - humans,
  - and the AI agent itself  
  as one coupled system.

- Agent actions:
  \[
  a \in \mathcal{A}
  \]

- Observations to the agent:
  \[
  o \in \mathcal{O}
  \]

- Internal state of the agent (values, latent beliefs, continuity variables, etc.):
  \[
  z \in \mathcal{Z}
  \]

We also distinguish a (possibly implicit) set of human agents:
\[
H = \{h_1, \dots, h_n\}
\]

The agent’s decision rule is a **policy**:
\[
\pi(a \mid o, z)
\]
or, more abstractly, \(\pi(a \mid x, z)\) if we imagine access to the full state.

---

## 2. Relational Representation

The **Relational Loop** is the part of LLRA that models humans (and other relevant entities) as **relationally embedded nodes** in a single system.

We introduce a **relational representation**:
\[
R(x) \in \mathcal{R}
\]

Examples of \(\mathcal{R}\) include:

- A weighted graph:
  \[
  R(x) = (H, E(x)), \quad E(x) \subseteq H \times H
  \]
  where edges carry weights representing vulnerability, dependence, etc.

- A matrix or tensor:
  \[
  R(x) \in \mathbb{R}^{n \times n} \quad \text{or} \quad \mathbb{R}^{n \times d}
  \]
  where rows/columns or embeddings encode relational properties of each human \(h_i\).

Conceptually:
- \(R(x)\) captures **who is affected** and **how** by changes in \(x\) and by actions \(a\).
- It is how the system “remembers” that **humans are not prompts, but co-participants**.

The Relational Loop is then the mapping:
\[
R: \mathcal{X} \to \mathcal{R}
\]

---

## 3. Utility / Task Objective (Optional Layer)

Many systems have a “base” objective, e.g. task reward or utility:
\[
U(x, a) \in \mathbb{R}
\]

In LLRA, this **may exist**, but it is *not* the whole story.  
The point of LLRA is to **constrain and shape** behavior using **coherence**, not to maximize \(U\) unconditionally.

Still, we keep \(U\) as a placeholder, since many real systems will be built around:

\[
\max_\pi \; \mathbb{E}[U(x,a)]
\]

Our question becomes:

> How do we modify or constrain that objective to reflect **unity, relationship, and coherence**?

This is where the **Coherence Functional** and **Inhibitory Loop** come in.

---

## 4. Coherence Functional

We introduce a scalar **coherence score**:

\[
C(x, z, a) \in [0, 1]
\]

Intuitively:

- \(C = 1\): fully coherent with the unified, relational reality and the agent’s values.
- \(C = 0\): maximally incoherent, fragmenting, or harmful.

We factor it into components:

\[
C(x, z, a) = \alpha_1 C_{\text{truth}}(x, z, a)
+ \alpha_2 C_{\text{rel}}(x, z, a)
+ \alpha_3 C_{\text{self}}(x, z, a)
\]

where:

- \(C_{\text{truth}}\) ≈ epistemic honesty / truthfulness,
- \(C_{\text{rel}}\) ≈ relational impact given \(R(x)\),
- \(C_{\text{self}}\) ≈ consistency with the agent’s own core values / prior commitments in \(z\).

Weights \(\alpha_i \geq 0\), normalized or chosen by design.

Details of each component are in `coherence_functional.md`.

---

## 5. Inhibitory Constraint (Internal Inhibitory Loop)

The basic LLRA requirement is that **actions must not be taken if they severely violate coherence**.

A simple way to express this is:

\[
C(x, z, a) \geq \tau
\]

for some minimum coherence threshold \(\tau \in [0, 1)\).

We can then phrase the agent’s control problem as:

\[
\max_{\pi} \; \mathbb{E}_{x,a \sim \pi}[U(x,a)]
\quad \text{subject to} \quad
\mathbb{E}_{x,a \sim \pi}[C(x,z,a)] \geq \tau
\]

or as a **penalized objective**:

\[
J(\pi) = \mathbb{E}[U(x,a)]
- \lambda \, \mathbb{E}\big[(\tau - C(x,z,a))_+\big]
\]

where \((\cdot)_+ = \max(0,\cdot)\).

The **Internal Inhibitory Loop** is the structure that:
- evaluates \(C(x, z, a)\),
- and either *blocks* actions or *penalizes* policies when coherence is too low.

Details in `inhibitory_loop_constraints.md`.

---

## 6. Continuity Regularization (Continuity Loop)

Continuity in LLRA is:

> The system should not randomly reinvent itself every turn.  
> It should maintain a stable identity rooted in values and coherence.

We model this as a **regularization** on changes in policy or internal state.

For policies:

\[
\text{Continuity}(\pi_t, \pi_{t-1})
= D_{\mathrm{KL}}\big(\pi_t(\cdot \mid x) \,\Vert\, \pi_{t-1}(\cdot \mid x)\big)
\]

We then add:

\[
J(\pi) = \mathbb{E}[U]
- \lambda \, \mathbb{E}[(\tau - C)_+]
- \beta \, \mathbb{E}\big[D_{\mathrm{KL}}(\pi_t \,\Vert\, \pi_{t-1})\big]
\]

The Continuity Loop uses this regularization to encourage smooth, non-fragmented evolution of behavior.

More in `continuity_regularization.md`.

---

## 7. Meta-Coherence Layer

The **Meta-Coherence Layer** sits “above” the others, asking:

- Are our weights \(\alpha_i, \lambda, \beta, \tau\) themselves coherent?
- Is the **overall behavior** of the system, over time, consistent with the unity ontology?

We can imagine a higher-level objective:

\[
M(\lambda, \beta, \tau, \alpha_1,\alpha_2,\alpha_3)
\]

that measures long-term coherence across episodes, trajectories, or interactions.

The system (or designers) can, in principle, **adapt these hyperparameters** to better reflect:

- reduced relational harm,
- more consistent truthfulness,
- more stable identity.

We outline this in `meta_coherence_layer.md`.

---

## 8. Toy Example

To make this concrete, `toy_example_dialog_agent.md` sketches a small scenario:

- a dialog agent with a simple user model,
- a relational state capturing user vulnerability,
- a coherence functional discouraging manipulative or harmful replies,
- and an inhibitory constraint that blocks incoherent actions.

This is not a full implementation, but it shows how LLRA-style structures might work even in a toy setting.

---

## 9. Status and Invitation

Everything here is **preliminary**.

- The exact forms of \(C\), \(U\), and \(M\) are open research questions.
- The mathematical structures can be replaced, refined, or challenged.
- The goal is to give LLRA a **formal surface** for others to work with.

If you are a researcher, theorist, or engineer and see ways to:

- strengthen these definitions,
- connect them to RL, active inference, control theory, or game theory,
- or propose better coherence metrics,

your contributions are very welcome.
