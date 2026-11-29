# Relational graphs

Let $G_t=(P_t,E_t,\mathcal H_t)$ represent participants, directed typed edges and optional hyperedges for group relationships. Nodes may represent humans, agent instances, persistent agents, institutions or collectives. Represent absent affected parties where practical; do not assume the observed graph is complete. An agent's view $G_{i,t}$ is access-filtered and uncertain, not a universal shared graph.

An edge is a record $(u,v,k,s,p,c,e)$: source, destination, relationship type, scope, provenance, confidence and expiry. Types include commitments, authority, consent, resource dependency, information flow and dispute. Group commitments can use hyperedges; group membership does not automatically grant access to individual records. Consent and authority are directed, revocable and purpose-limited. Never derive privileges from affinity or a trust embedding.

For action $a$, estimate a distribution over consequences $\Delta_{j,d}$ for each affected participant $j$ and dimension $d$ (harm, agency, resources, etc.) conditional on available evidence. Estimate cumulative and indirect effects; mark unknown parties and uncertainty explicitly. Do not subtract adjacency matrices when membership or edge semantics change. Represent graph updates by typed additions, expirations, amendments and disputes, preserving provenance where permitted.

Identity, capability and welfare are distinct. A persistent identifier supports operational accountability but does not demonstrate personal identity or consciousness. Sensitive traits and vulnerability are not permanent scalar attributes. Evaluation should test missing stakeholders, adversarial graph data, unauthorized access, false identities and dependence on a central operator.
