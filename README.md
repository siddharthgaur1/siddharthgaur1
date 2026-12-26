<p align="center">
  <a href="https://siddharth-gaur.netlify.app">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/hero-phone-light.svg">
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/hero-phone-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/hero-light.svg">
      <img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/hero-dark.svg" alt="Siddharth Gaur, AI/ML Engineer. I build AI systems, then measure whether they work. Mumbai or remote." width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://siddharth-gaur.netlify.app"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/button-portfolio-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/button-portfolio-dark.svg" height="36" alt="Portfolio"></picture></a>
  <a href="https://www.linkedin.com/in/siddharth-gaur-804924293/"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/button-linkedin-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/button-linkedin-dark.svg" height="36" alt="LinkedIn"></picture></a>
  <a href="mailto:siddharthgaur200304@gmail.com"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/button-email-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/button-email-dark.svg" height="36" alt="Email"></picture></a>
</p>

I work on evaluation, retrieval, graph models, and the guardrails around them. Every number here can be reproduced from a clean clone; where one can't, the repo says so.

## Start here

<p align="center">
  <a href="https://github.com/siddharthgaur1/openeval"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-openeval-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-openeval-dark.svg" width="410" alt="OpenEval: trace every LLM call, score it with 24 evaluators, fail the build on a regression"></picture></a>
  <a href="https://github.com/siddharthgaur1/ml-platform"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-ml-platform-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-ml-platform-dark.svg" width="410" alt="ml-platform: a healthy model release is promoted, three broken ones are rolled back in 80 to 104 seconds"></picture></a>
  <a href="https://github.com/siddharthgaur1/k8s-incident-bench"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-k8s-incident-bench-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-k8s-incident-bench-dark.svg" width="410" alt="k8s-incident-bench: a rules script finds 128 of 129 root causes, the best of eight small models finds 8 of 18"></picture></a>
  <a href="https://github.com/siddharthgaur1/crash-resume-bench"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-crash-resume-bench-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-crash-resume-bench-dark.svg" width="410" alt="crash-resume-bench: killed right after a payment and resumed, all eight agent setups paid twice; a business idempotency key stopped every repeat"></picture></a>
</p>

**Look closer:** [try OpenEval live](https://openeval-frontend.onrender.com) · [watch four releases in one CI run](https://github.com/siddharthgaur1/ml-platform/actions/runs/51132883346) · [read how four small LLMs did on-call](https://github.com/siddharthgaur1/k8s-incident-bench/blob/main/writeup/four-small-llms-did-on-call.md) · [get the SEBI dataset](https://huggingface.co/datasets/siddharthgaur/indic-reg-bench)

## When I was wrong

I publish the results that went against me too.

<p align="center">
  <a href="https://github.com/siddharthgaur1/elliptic-gatv2-aml"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-elliptic-gatv2-aml-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-elliptic-gatv2-aml-dark.svg" width="410" alt="elliptic-gatv2-aml: Random Forest scores 0.81 illicit-F1, my GATv2 0.21"></picture></a>
  <a href="https://github.com/siddharthgaur1/query-injection-bench"><picture><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-query-injection-bench-light.svg"><img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/card-query-injection-bench-dark.svg" width="410" alt="query-injection-bench: 22% of attacks got past my guard, 13% after the fix"></picture></a>
</p>

**[recruit-voice-agent](https://github.com/siddharthgaur1/recruit-voice-agent)**: the results doc separates fill rate from accuracy, names the latency target it **missed**, and labels every unrun measurement as unrun.

## Open source

**6 merged, 8 under review** in other people's projects.

**Merged**

- **Feast**: A feature that is all null was reported as healthy, fixed for [DuckDB](https://github.com/feast-dev/feast/pull/7459) and [Postgres](https://github.com/feast-dev/feast/pull/7466)
- **MLflow**: [A Windows checkout shipped a wheel with zero Python files](https://github.com/mlflow/mlflow/pull/25713)
- **Great Expectations**: [An undefined SQLite standard deviation raised an error](https://github.com/fivetran/great_expectations/pull/12168), and [type checks for a test suite](https://github.com/fivetran/great_expectations/pull/12169)
- **pdfplumber**: [Blank exception messages](https://github.com/jsvine/pdfplumber/pull/1386)

**Under review**

- **pdfplumber**: [Memory left after `flush_cache()`: 105 MB → 4.8 MB on a 65-page PDF](https://github.com/jsvine/pdfplumber/pull/1397)
- **PyTorch Geometric**: [A `DenseGATv2Conv` layer](https://github.com/pyg-team/pytorch_geometric/pull/10755) and [a `KeyError` in `separate()`](https://github.com/pyg-team/pytorch_geometric/pull/10759)
- **Feast**: [The same null-rate bug in Snowflake, BigQuery, Redshift and Oracle](https://github.com/feast-dev/feast/pull/7504), and [histograms that dropped the highest values](https://github.com/feast-dev/feast/pull/7505)

[All open pull requests](https://github.com/pulls?q=is%3Apr+is%3Aopen+author%3Asiddharthgaur1+-user%3Asiddharthgaur1). I also report bugs with a reproduction: [langgraph #8672](https://github.com/langchain-ai/langgraph/issues/8672), [chroma #7735](https://github.com/chroma-core/chroma/issues/7735).

<details>
<summary><b>11 more projects</b> — a regulatory benchmark, research agents, eval tooling, RAG, knowledge graphs, causal inference, MCP</summary>

| Project | What it does |
|---|---|
| **[indic-reg-bench](https://github.com/siddharthgaur1/indic-reg-bench)** | An open benchmark on 11,957 SEBI enforcement orders. In 48.6% of comparable orders, the first amount is not the one that counts. No gold labels yet, so no scores yet |
| **[DeepResearch](https://github.com/siddharthgaur1/deepresearch)** | Nine LangGraph agents plan, search in parallel, cross-check every claim against ≥2 sources and return a cited report. Crash-resumes on another worker; runs on Ollama for $0 |
| **[llm-regressor](https://github.com/siddharthgaur1/llm-regressor)** | Regression testing for prompt and model changes; a reusable Action gates a PR in five lines. 100% branch coverage, ~2s, no API key |
| **[querypilot-v2](https://github.com/siddharthgaur1/querypilot-v2)** | English → SQL with schema-aware RAG, shown as the model writes it. Write-safety is `PRAGMA query_only` plus an authorizer at the DB layer, so an injection that beats every earlier check still can't write |
| **[corpgraph-rag](https://github.com/siddharthgaur1/corpgraph-rag)** | Indian corporate network in Neo4j — GraphRAG question answering plus a GATv2 link predictor for relationships the filings don't state. Measured, not assumed: a local 7B model answers 18 of 40 test questions |
| **[autonomous-data-scientist](https://github.com/siddharthgaur1/autonomous-data-scientist)** | A CSV and *"predict churn"* → 11 agents clean, tune, evaluate and report. Generated pandas runs through an AST whitelist into a locked-down subprocess |
| **[causal-lens](https://github.com/siddharthgaur1/causal-lens)** | A/B testing (frequentist + Bayesian + CUPED), difference-in-differences, synthetic control, uplift modelling |
| **[indian-markets-mcp](https://github.com/siddharthgaur1/indian-markets-mcp)** | MCP server, 8 tools, official sources only. Resolves the latest trading day against IST, so a UTC host doesn't report yesterday's close |
| **[nse-daily-monitor](https://github.com/siddharthgaur1/nse-daily-monitor)** | Daily NSE bhavcopy checks against a trailing 60-day baseline, opening an issue when one fails. Derived metrics only, never a reconstructable quote |
| **[Sebi-Explorer](https://github.com/siddharthgaur1/Sebi-Explorer)** · [▶](https://siddharthgaur1-siddharthsebi-explorer-srcapp-kputga.streamlit.app/) | Analytics over real public SEBI enforcement orders — the corpus problem that motivated `indic-reg-bench` |
| **[rail-graph](https://github.com/siddharthgaur1/rail-graph)** · [▶](https://siddharthgaur1-siddharthrail-graph-srcapp-hme3vr.streamlit.app/) | A 600-station rail network as a graph: PageRank, betweenness, k-shortest paths, resilience simulation |

<sub>Demos run on free tiers, so an idle app first shows a wake button and takes ~40 seconds. Every one also runs locally from its repo's Quickstart with no API key.</sub>

</details>

## Stack

**Models:** PyTorch · PyTorch Geometric · scikit-learn · XGBoost<br>
**LLM systems:** LangGraph · Neo4j · ChromaDB · OpenTelemetry<br>
**Services:** Python · FastAPI · PostgreSQL · Redis · Kafka<br>
**Operations:** Docker · Kubernetes · Terraform · Argo CD · Prometheus · GitHub Actions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/rule-dark.svg">
    <img src="https://raw.githubusercontent.com/siddharthgaur1/siddharthgaur1/main/assets/rule-light.svg" alt="" width="100%">
  </picture>
</p>

<p align="center">
  <b>Project Analyst at EY. Always happy to talk about AI engineering.</b><br>
  <a href="mailto:siddharthgaur200304@gmail.com">siddharthgaur200304@gmail.com</a> ·
  <a href="https://www.linkedin.com/in/siddharth-gaur-804924293/">LinkedIn</a> ·
  <a href="https://siddharth-gaur.netlify.app">Portfolio</a>
</p>
