# Context Matters: Evaluating LLM-Generated Knowledge Graph Schemas

- source_url: https://scholarcommons.sc.edu/aii_fac_pub/641/
- fetched: 2026-12-05
- authors: Ritvik Garimella; Riju Marwah (University of Tübingen, Germany); Atishay Jain (Indian Institute of Technology Kanpur, India); Khusham Bansal (Thapar Institute of Engineering & Technology, India); Amit Sheth (University of South Carolina - Columbia)
- document_type: Article (USC Scholar Commons, AI Institute publications #641)
- publication_info: Postprint version. Published in AI Trustworthiness and Risk Assessment for Challenged Contexts (ATRACC), AAAI Fall Symposium , Fall 2026
- capture_note: ABSTRACT PAGE ONLY. The full-text PDF link
  (cgi/viewcontent.cgi?article=1664&context=aii_fac_pub) returned a
  Cloudflare JavaScript challenge to curl on 2026-12-05, so the body was not
  read. Abstract text below is verbatim from the repository page (HTML
  stripped). No arXiv copy found by title search.

## Abstract

Knowledge graph (KG) schema engineering is labor-intensive and resists
automation at scale. We investigate whether LLMs can generate domain-
specific KG schemas of sufficient quality for downstream symbolic reasoning.
We propose a tiered contextual framework that varies domain context richness
across four levels: zero context, domain scope, task requirements, and data
distribution. Generated schemas are evaluated intrinsically on BioRED (600
PubMed abstracts, multi-type entities and relations), where automated tiered
schemas match an established KG construction baseline at 79.9% EC, with edge
conformance rising from 47.5% at L1 to a stable 78–80% from L2 onward.
Extrinsic evaluation on a 50-record MedHop controlled ablation shows that
task requirements are the context level that improves utility, yielding 14%
QA accuracy, a 6-point gain over domain scope alone. Data-distribution
context achieves complete entity type coverage but does not further improve
QA accuracy. An 86-point gap between the best schema-guided condition and
the unstructured retrieval ceiling is closed by a schema-free KG under the
same 1-hop retrieval, tracing the bottleneck to relations discarded during
schema-guided extraction. LLM-generated schemas are viable, low-cost seeds
for KG engineering pipelines; task requirements represent the minimum viable
context threshold for neurosymbolic applications.
