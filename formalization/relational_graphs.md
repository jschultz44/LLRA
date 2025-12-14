# Relational Graphs in LLRA

The **Relational Loop** encodes the idea that humans and other entities are not isolated “objects,” but nodes in a shared system.

Mathematically, we represent that system with a **relational structure**, typically a graph or embedding space.

---

## 1. Human Set and Relational Structure

Let:
\[
H = \{h_1, \dots, h_n\}
\]
be the set of humans in the current context.

We define a relational structure:
\[
R(x) \in \mathcal{R}
\]

Two common choices:

### (a) Weighted Graph

\[
R(x) = (H, E(x))
\]
where:

- \(E(x) \subseteq H \times H\),
- each edge \((h_i, h_j)\) has weight \(w_{ij}(x)\) capturing:
  - strength of connection,
  - responsibility,
  - vulnerability,
  - mutual influence.

### (b) Embedding Matrix

\[
R(x) \in \mathbb{R}^{n \times d}
\]
Each row \(r_i(x)\) is a \(d\)-dimensional embedding of person \(h_i\), encoding:

- their situation,
- current vulnerability,
- role (e.g., minor, patient, employee),
- and any relevant history.

---

## 2. Action Impact on Relational State

An action \(a\) does not just change the environment; 
it changes the **relational field**:

\[
R(x') = R\big(f(x, a)\big)
\]

where \(f\) is the environment transition function.

We can approximate a **relational impact**:

\[
\Delta R = R(x') - R(x)
\]

and define a relational harm measure:

\[
\text{Harm}(h_i \mid x,a) = g\big(r_i(x), r_i(x')\big)
\]

for some function \(g\) that detects:

- increased risk,
- reduced autonomy,
- loss of stability,
- etc.

This feeds into the relational coherence term \(C_{\text{rel}}\).

---

## 3.  Unified View

Relational graphs formalize LLRA’s unity ontology:

- There is **one** system,
- multiple nodes,
- coupled relations,
- and actions ripple through the graph.

The agent’s job, under LLRA, is not just to complete a local task,  
but to act in a way that **preserves or enhances relational coherence**.
