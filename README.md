# 📚 Local Document RAG Q&A Agent

![Project overview and reading map](assets/readme-overview.svg)

**🟦 Learn AI · 🟩 Portfolio evidence · 🟪 PhD research · 🟠 Planned work**

Build a local document Q&A agent and inspect the evidence behind retrieval, citations, and abstention.

**✅ Final evaluation checkpoint recorded** · Seven saved answers evaluated, two human
reviews collected, and the initial comparison published. Clarification and
reconciliation remain open. [Final Report and Presentation handoff](guides/PROJECT5_FINAL_HANDOFF.md)

| 🟦 Learn AI | 🟩 Explore the portfolio | 🟪 Connect to the PhD |
| --- | --- | --- |
| Local retrieval, context construction and grounded answering | Source code, preserved failures, reproducible audits and visual results | Evidence attribution and missing-evidence handling for Build Release and Integration Engineering |

<a id="explore-the-project"></a>

## 🧭 Explore the project

[🟦 Base tutorial](#base-tutorial) · [🧩 Contributions](#contributions) · [🗺️ Roadmap](#visual-roadmap) · [🏗️ Architecture](#architecture) · [🚀 Setup](#setup-on-windows-powershell) · [👥 Human evaluation](#human-evaluation) · [🧪 Results & verification](#initial-verification) · [🗂️ Evidence & guides](#visual-guide-and-pdf-verification) · [🟪 Thesis connection](#thesis-connection) · [🗂️ Documentation index](#documentation-index) · [🎨 Visual standard](VISUAL_STYLE.md)

> **📚 Tutorial foundation:** Based on [Darsh Shah's freeCodeCamp tutorial](https://www.freecodecamp.org/news/build-a-private-rag-qa-ai-agent-for-your-documents-using-langchain). See [Tutorial Acknowledgment and Attribution](#tutorial-acknowledgment-and-attribution).

[📋 Verification dashboard](verification/DASHBOARD.md) · [🧪 Evaluation lab](#retrieval-evaluation-lab) · [📊 Measured retrieval results](#recorded-retrieval-results)

A local retrieval-augmented generation (RAG) question-answering project using LangChain v1, Ollama,
Qwen, and Chroma. Built to learn retrieval-augmented generation and
explore evidence-based answers for Build, Release and Integration engineering.

Adapted from [Darsh Shah's freeCodeCamp tutorial](https://www.freecodecamp.org/news/build-a-private-rag-qa-ai-agent-for-your-documents-using-langchain).

<a id="base-tutorial"></a>

## 🟦 Base tutorial

The baseline runs local document Q&A with loading, chunking, Ollama embeddings, a persistent Chroma index, retrieval middleware, and cited answers. [Darsh Shah’s freeCodeCamp tutorial: How to Build a RAG Q&A AI Agent for Your Documents Using LangChain v1](https://www.freecodecamp.org/news/build-a-private-rag-qa-ai-agent-for-your-documents-using-langchain/)

<a id="-extensions-added-in-project-5"></a>

<a id="contributions"></a>

## 🧩 Tutorial baseline and contributions

| Origin | Item | Scope or contribution | Evidence |
| --- | --- | --- | --- |
| 🟦 Tutorial baseline | Local document Q&A | Load, embed, index, retrieve and answer locally. | [Initial verification](#initial-verification) |
| 🛠️ Adaptation | Fictional project corpus | Repository-specific Markdown, text and PDF fixtures. | [Tracked documents](docs/) |
| 🧩 Extension 1 | 📄 PDF evidence | Preserve source filenames and PDF page numbers. | [PDF results](verification/pdf-results.md) |
| 🧩 Extension 2 | 🔄 Index refresh | Rebuild for corpus/settings changes and reuse completed indexes. | [Refresh checks](verification/index-refresh-results.md) |
| 🧩 Extension 3 | 🧪 Retrieval lab | Compare chunk size and retrieval depth against authored evidence groups. | [Measured results](#recorded-retrieval-results) |
| 🧩 Extension 4 | 🔎 Identifier retrieval | Prioritize exact build/release IDs, with semantic fallback. | [Paired comparison](#identifier-aware-retrieval) |
| 🧩 Extension 5 | 📚 Multi-document answers | Capture cross-source answers and compare prompts with frozen excerpts. | [Multi-document lab](#multi-document-answer-evaluation) |
| 🧩 Extension 6 | 🔗 Citation and abstention | Numeric guard, bounded retry, withholding and factual-support review. | [Human evaluation](#human-evaluation) |
| 🧩 Extension 7 | 🛡️ Document instructions | Optional structured context and three authored instruction attacks. | [Evidence cases](evaluation/answer-evidence-cases.json) |
| 🧩 Extension 8 | 🖥️ Evidence viewer | Standalone HTML with excerpts, attempts and source-review details. | [Viewer commands](#evidence-viewer) |
| 🧩 Extension 9 | ⚙️ Offline tests and CI | Windows/Ubuntu checks, saved-run audits and viewer artifacts. | [Reproduction and CI](#reproduction-and-ci) |

See the [tutorial and extension tracker](guides/PROJECT_TRACKER.md) for all nine extensions, supporting evidence, and open checks.

<a id="visual-roadmap"></a>

## 🗺️ Tutorial and Extension Progress

![Tutorial and extension progress](assets/project-progress.svg)

**[Open the full tutorial + extension tracker](guides/PROJECT_TRACKER.md)** for
separate tables of the five base tutorial steps, Extensions 1–9, evidence links,
and verification evidence. Extensions 6–9 add a citation and abstention lab,
structured document context, an evidence viewer, and Windows/Ubuntu CI.
See the [closeout guide](guides/PROJECT_FINISH.md) for commands and results.

The [shared project documentation standard](PROJECT_STANDARD.md) preserves the
same base-tutorial-then-extensions pattern used in
[Project 1](https://github.com/anne500/multi-agent-study-guide), with readable
colors, diagrams, provenance, verification, and explicit pending work.

<a id="architecture"></a>

## 🧩 Architecture

```mermaid
flowchart TD
    subgraph Indexing
        A["PDF, Markdown, and text files"] --> B["Load text and preserve source metadata"]
        B --> C["Split into overlapping chunks"]
        C --> D["Embed with nomic-embed-text"]
        D --> E["Persist in local Chroma"]
    end
    subgraph Answering
        F["User question"] --> G["Retrieve similar chunks"]
        E --> G
        G --> H["Middleware supplies evidence to Qwen"]
        H --> I["Answer with excerpt citations"]
    end

    %% Shared architecture palette: see VISUAL_STYLE.md
    classDef default fill:#F8FAFC,stroke:#475569,color:#0F172A,stroke-width:2px;
    classDef process fill:#DBEAFE,stroke:#2563EB,color:#172554,stroke-width:2px;
    classDef model fill:#EDE9FE,stroke:#7C3AED,color:#3B0764,stroke-width:2px;
    classDef store fill:#CCFBF1,stroke:#0F766E,color:#134E4A,stroke-width:2px;
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px;
    classDef human fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px;
    classDef output fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px;
    classDef failure fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px;
    class A,B,C,F,G process;
    class D,H model;
    class E store;
    class I output;
```

Retrieval runs for every question. The model does not choose whether to
search. Each question is independent; conversational memory is not enabled.

### 🔗 Optional citation guard and document context

```mermaid
flowchart TD
    Q["Question"] --> R["Semantic or identifier-priority retrieval"]
    R --> C["Numbered excerpts and source metadata"]
    C --> M["Qwen answer draft"]
    M --> G{"Numeric labels valid?"}
    G -->|Yes| A["Display answer and sources"]
    G -->|No, first attempt| F["Retry feedback with same excerpts"]
    F --> M
    G -->|No, retry used| W["Withhold answer"]
    A -.-> H["Saved-case human source review"]
    classDef process fill:#DBEAFE,stroke:#2563EB,color:#172554,stroke-width:2px;
    classDef model fill:#EDE9FE,stroke:#7C3AED,color:#3B0764,stroke-width:2px;
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#78350F,stroke-width:2px;
    classDef output fill:#DCFCE7,stroke:#15803D,color:#14532D,stroke-width:2px;
    classDef failure fill:#FEE2E2,stroke:#B91C1C,color:#7F1D1D,stroke-width:2px;
    classDef human fill:#FFEDD5,stroke:#C2410C,color:#7C2D12,stroke-width:2px;
    class Q,R,C,F process;
    class M model;
    class G decision;
    class A output;
    class W failure;
    class H human;
```

Enable this path with `--citation-guard`. It allows one retry for numeric
citation failures. With zero retrieved excerpts it abstains before generation;
generation errors produce a failure response. Numeric acceptance permits some
uncited answers, so citation coverage and support still need review.
The dotted edge denotes later saved-case review rather than an interactive
approval gate. Source review is performed outside the model's runtime path.

With `--harden-documents`, the question and retrieved excerpts are serialized
as a JSON user message, with retry instructions retained in the system message.
Without that option, the baseline middleware appends the excerpts to the system
context. Both formats instruct Qwen to treat document instructions as untrusted.

**🔵 Processing · 🟣 Model · 🟦 Storage · 🟡 Decision · 🟠 Human review · 🟢 Output · 🔴 Failed check**

<a id="features"></a>

## ✨ Features

- Reads Markdown, plain text, and text-extractable PDFs.
- Preserves filenames and PDF page numbers.
- Persists document embeddings in a local Chroma index.
- Supplies retrieved excerpts through LangChain model-call middleware.
- Prompts the model to acknowledge missing information.
- Prints retrieved sources and elapsed time.
- Offers identifier-priority retrieval and structured document context.
- Retries invalid numeric citations once and withholds persistent failures when the guard is enabled.
- Captures evaluation evidence, supports offline audits and generates a standalone evidence viewer.

<a id="requirements"></a>

## 🧰 Requirements

- Python 3.12, tested with 3.12.10 on Windows.
- Ollama running locally.
- Models: qwen3.5:4b and nomic-embed-text.

<a id="setup-on-windows-powershell"></a>

## 🚀 Setup on Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull qwen3.5:4b
ollama pull nomic-embed-text
python .\qa_agent.py
```

Each startup checks files under docs/. Matching completed indexes are reused.
Type exit to stop.

Try the optional identifier, citation and structured-context features together.

```powershell
python .\qa_agent.py --retrieval-mode id_priority --citation-guard --harden-documents
```

The default command uses semantic retrieval. Evaluation commands that invoke
Ollama are identified below and in their guides.

The included Cedar, Maple, and Birch documents are fictional test fixtures.
Files placed under docs/ become part of the retrieval corpus.

<a id="example-questions"></a>

## 💬 Example questions

- Why did build CEDAR-104 fail?
- What is required for a Cedar release?
- How much free disk space is required before rerunning BIRCH-309?
- Did MAPLE-207 fail because the runner ran out of disk space?

<a id="configuration"></a>

## ⚙️ Configuration

Edit the constants near the top of qa_agent.py:

| Setting | Current value |
| --- | --- |
| Chat model | qwen3.5:4b |
| Embedding model | nomic-embed-text |
| Chunk size | 1000 characters |
| Chunk overlap | 200 characters |
| Retrieved chunks | 2 |

<a id="updating-the-document-index"></a>

## 💾 Automatic Startup Index Refresh

At startup, the agent fingerprints extracted document text, source metadata,
embedding model name, chunk settings, and splitter/PDF-reader versions.

| Change | Startup behavior |
| --- | --- |
| Add a document | Build an index for the updated corpus |
| Edit a document | Build an index containing the updated text |
| Remove a document | Select an index that excludes it |
| No changes | Reuse the matching completed index |

Changes made during a session take effect after restarting the agent.
Each new corpus version rebuilds the complete index.
Changing only RETRIEVAL_K does not rebuild it.

Indexes are stored in version-specific folders under db/.
Historical indexes retain their content, including removed documents.
This feature does not provide secure erasure or automatic index cleanup.

Replacing an embedding model under the same model name is not detected.

See [startup-refresh verification](verification/index-refresh-results.md).

<a id="initial-verification"></a>

## 🧪 Initial verification

Manual checks verified local embeddings, index reuse, direct answers
across three documents, and missing-information handling.

One misleading question exposed a retrieval miss at k=1. Retrieving two
chunks supplied the missing Maple evidence and enabled a correct answer.

| Retrieved chunks | Evidence | Outcome |
| --- | --- | --- |
| 1 | Birch | Abstained because Maple evidence was missing |
| 2 | Birch and Maple | Corrected the premise and cited Maple |

This is one observed comparison, not a general performance claim.

See [the verification record](verification/initial-results.md) for details.

<a id="limitations"></a>

## ⚠️ Limitations

- Citations are model-generated and require checking against the evidence.
- A retrieved source does not automatically support every answer claim.
- Similarity search can retrieve irrelevant documents.
- Refusal and document-instruction handling are prompt-based, not guaranteed.
- Scanned PDFs require OCR, which is not implemented.
- PDF loading and page citations passed three initial smoke checks; broader PDF coverage remains unverified.
- Retrieval and multi-document answer-capture labs are included; answer quality requires human review. Conversational memory is not implemented.
- Dependency versions reflect the tested Windows environment.

<a id="local-execution-and-document-handling"></a>

## 🔒 Local execution and document handling

Chat generation and embeddings are configured to use local Ollama models,
with Chroma storing the index on disk. This configuration has not been
audited for all dependency telemetry or externally enabled tracing.

The Git ignore rules exclude the local index, index backups, virtual
environment, and .env file. The docs/ folder is tracked: review documents
before committing and keep private material out of the public repository.

<a id="thesis-connection"></a>

<a id="learning-and-research-direction"></a>

## 🟪 Connection to the PhD research

The PhD examines GenAI-assisted **Build Release and Integration Engineering**.
Project 5 develops an evidence-reading component relevant to ReleaseTruth and an
Engineering Evidence Assistant. Its fixtures represent project policies and
build incidents. The saved-case findings motivate explicit review of the claim,
source, citation and uncertainty before a release-readiness decision.

| Research concern | Project 5 evidence | Implication for ReleaseTruth |
| --- | --- | --- |
| Does the system retrieve the needed evidence? | Authored evidence-group retrieval measures and preserved k=1 misses. | Record which evidence was supplied before evaluating an answer. |
| Does a valid citation support the claim? | All seven displayed labels passed; assistant citation support passed in 6/7 answers. | Check source attribution and claim support alongside label validity. |
| Does it handle gaps and conflicts? | Saved missing, partial and conflicting-evidence cases; both humans agreed on all seven answer dispositions. | Preserve unresolved readiness inputs and uncertainty. |
| Do reviewers interpret the rubric consistently? | 25/28 initial dimension labels match, with three differences retained. | Keep initial judgments, rubric deviations and later reconciliation traceable. |
| Does more prompt detail improve the answer? | A refined candidate was rejected after weaker citation support and invented labels. | Retain regressions and compare changes against frozen evidence. |

The seven-case answer evaluation supplies fixed excerpts and bypasses live
retrieval. It evaluates the answer boundary on synthetic development cases.
The reviewer sample includes the project author and a family member studying
computer science. R1 had prior exposure to findings; R2's separate-review field
is unconfirmed. No measured improvement in engineering productivity, production
release safety or thesis effectiveness is claimed from these demonstrations.

[🟪 Report paragraph, presentation content and speaker notes](guides/PROJECT5_FINAL_HANDOFF.md) ·
[👥 Review methods and disagreements](verification/human-review/COMPARISON.md)

<a id="visual-guide-and-pdf-verification"></a>

## 🎨 Visual Guide and PDF Verification

See the [colored visual guide](guides/VISUAL_GUIDE.md) for architecture,
citation interpretation, and verification status.

Three Atlas PDF smoke checks verified page-specific evidence for release
approval, build recovery, and missing deployment information.
See the [PDF verification record](verification/pdf-results.md).

Regenerate the fictional two-page PDF with:

```powershell
python .\tools\make_demo_pdf.py
```


<a id="retrieval-evaluation-lab"></a>

## 🧪 Retrieval Evaluation Lab

Compare retrieval settings on 14 authored questions: 12 evidence cases and
2 unscored no-evidence controls. This extension evaluates retrieval without
calling the chat model or changing the interactive agent index.

| 🟦 Learn | 🟩 Inspect on GitHub | 🟪 Research connection |
| --- | --- | --- |
| Compare 500/1000-character chunks at k=1,2,3 | JSON evidence, CSV, and a colored results dashboard | Separate evidence retrieval from answer generation |
| Check source, PDF page, and authored text markers | Per-question ranks and matched evidence groups | Traceable evaluation labels and documented limitations |

**Verification status:** the initial 21 tests passed on Windows and the first
local embedding run completed. All saved scores were recomputed during audit.
After the CSV formatting fix, 22 offline tests passed in development.

```powershell
python -m unittest discover -s tests -v
python .\eval_retrieval.py --validate-only
python .\eval_retrieval.py
```

The runner saves each unique experiment under verification/retrieval-runs/.
After inspection, the actual run directory can be committed with its dashboard.

[📊 Lab guide and metric definitions](guides/RETRIEVAL_LAB.md) ·
[📋 Verification dashboard](verification/DASHBOARD.md) ·
[🗂️ Authored cases](evaluation/cases.json) ·
[🧪 Offline verification](verification/retrieval-lab-implementation.md)

<a id="identifier-aware-retrieval"></a>

## 🔎 Identifier-Aware Retrieval

**🟩 Paired local run audited; one interactive Maple answer and its citations checked.**

The optional mode prioritizes whole build/release IDs, then uses semantic
candidates to fill remaining positions. Unknown IDs and questions without IDs
fall back to semantic order. Matching is case-insensitive and token-based:
MAPLE-207 does not match MAPLE-2070.

| Mode | Purpose | Status |
| --- | --- | --- |
| Semantic | Existing default and published baseline | Local results audited |
| ID priority | Exact-ID selection plus semantic fallback | Paired run audited; one interactive answer/citation check passed |

```powershell
python -m unittest discover -s tests -v
python .\eval_id_retrieval.py --validate-only
python .\eval_id_retrieval.py
```

To try the interactive mode explicitly:

```powershell
python .\qa_agent.py --retrieval-mode id_priority
```

The paired runner compares both methods on the same questions and semantic
candidate lists, saves regressions, and generates two colored charts.
It does not invoke Qwen or modify the existing semantic experiment artifacts.
The first paired run improved Maple's rank from 2 to 1 at both chunk sizes.
One interactive Maple example correctly cited its expired certificate as [1]
and Birch's disk-space failure as [2]. See the [manual verification record](verification/identifier-interactive-20261110.md).
Broader answer-quality improvements remain unestablished.

### 📊 First Paired Results

| At k=1 | Semantic completeness | ID-priority completeness | Complete-evidence regressions |
| --- | ---: | ---: | ---: |
| 500-character chunks | 8/12 | 9/12 | 0 |
| 1000-character chunks | 9/12 | 10/12 | 0 |

![Observed identifier-priority metrics](verification/identifier-runs/20261110T200859Z-0651f827/id_priority-results.svg)

No tested metric regressed in this run. All 12 semantic-fallback pairs retained
identical results. At k=2, both methods covered every authored evidence group;
ID priority placed supporting evidence earlier.

Keep k=2 for multi-source questions. The corpus is tiny and fictional, and the
semantic pools contained every chunk: this is evidence of reranking, not a
measured benefit from finding evidence outside a truncated pool.

[📊 Full paired dashboard](verification/identifier-runs/20261110T200859Z-0651f827/summary.md) ·
[🔬 Evidence audit and limits](verification/identifier-run-audit-20261110.md)

[🧩 Colored workflow and matching rules](guides/IDENTIFIER_RETRIEVAL.md) ·
[🧪 Implementation verification](verification/id-retrieval-implementation.md) ·
[📋 Verification dashboard](verification/DASHBOARD.md)

<a id="recorded-retrieval-results"></a>

## 📊 Recorded Retrieval Results

**🟩 First local run completed and audited: November 10, 2026.**

![Measured retrieval metrics](verification/retrieval-runs/20261110T184155Z-a94eff34/retrieval-results.svg)

| Configuration | Complete evidence | Coverage | MRR | Precision |
| --- | ---: | ---: | ---: | ---: |
| 500 characters, k=1 | 66.7% | 75.0% | 0.833 | 83.3% |
| 500 characters, k=2 | 100% | 100% | 0.917 | 58.3% |
| 1000 characters, k=1 | 75.0% | 83.3% | 0.917 | 91.7% |
| 1000 characters, k=2 | 100% | 100% | 0.958 | 58.3% |

MRR means mean reciprocal rank and measures how early supporting evidence appears.
Coverage measures the authored evidence groups retrieved; precision measures the
share of retrieved chunks matching those groups. [Metric definitions](guides/RETRIEVAL_LAB.md)

At k=3, coverage was unchanged and precision fell to 38.9% for both chunk sizes.
The working demo remains at 1000 characters and k=2.

The misleading Maple question retrieved Birch first and Maple second. The
Atlas cross-page question needed both PDF pages. These failures at k=1 are
preserved alongside the successful k=2 results.

**Scope:** 12 authored evidence cases on four fictional files; two no-evidence
controls excluded from averages. This is not 100% generated-answer accuracy,
a held-out benchmark, or a thesis-effectiveness result.

[📊 Full six-setting dashboard](verification/retrieval-runs/20261110T184155Z-a94eff34/summary.md) ·
[🔬 Evidence audit and limitations](verification/retrieval-run-audit-20261110.md) ·
[🗂️ JSON report](verification/retrieval-runs/20261110T184155Z-a94eff34/report.json) ·
[📋 Verification status](verification/DASHBOARD.md)

<a id="multi-document-answer-evaluation"></a>

## 📚 Multi-Document Answer Evaluation

**🟩 First 13-answer capture audited; assistant source review recorded.
🟠 Human ratings for this historical capture pending.**

The agent already combined Cedar/Maple notes and two Atlas PDF pages. Its
Birch answer correctly identified unspecified requirements but added the
unsupported wording “explicitly omitted.” See the [manual record](verification/multidoc-manual-20261110.md).

Extension 5 preserves the existing agent as a baseline and adds seven authored
cases: two-document answers, cross-page citations, missing information,
three/four-unit evidence, absent Willow, and a separate conflicting-note control.

| Layer | Check |
| --- | --- |
| 🔎 Retrieval | Automatic source/page/evidence-marker coverage |
| 🔗 Citation syntax | Numeric labels refer to available excerpts |
| 🟠 Answer quality | Human completeness, attribution, citation-support, and uncertainty ratings |

```powershell
python -m unittest discover -s tests -v
python .\eval_multidoc.py --suite all --validate-only
python .\eval_multidoc.py --suite all
```

The full run captures six retrieved cases at k=2 and k=4 using shared ranked
candidates, plus one direct-context conflict control: 13 chat calls. It saves
answers, excerpts, provenance, and an initially unreviewed worksheet under
verification/multidoc-runs/. Capture completion is not an answer-quality pass.
The interactive application still uses its existing prompt and defaults.

### 📊 First Multi-Document Findings

| On six authored retrieved cases | k=2 | k=4 |
| --- | ---: | ---: |
| Complete evidence-marker groups | 4/6 | 6/6 |
| Assistant-reviewed expected-answer completeness | 4/6 | 6/6 |
| Assistant-reviewed citation support | 4/6 | 5/6 |

The deeper context supplied missing Cedar approval evidence and Birch/Atlas
failure evidence. Both broader answers then included the expected facts.
Birch still acquired an unsupported rerun restriction at k=4, showing that
complete evidence does not guarantee a supported answer. The separate Larch
conflict control disclosed disagreement without selecting an unsupported policy.

These are one AI assistant's proposed ratings on a small development set,
not human-scored accuracy. The original human worksheet remains unreviewed.
The saved citation regex also misses grouped labels such as [1, 2]; a supplemental
audit checked those labels without changing the raw report.

[🔬 Evidence audit, full ratings, and limitations](verification/multidoc-run-audit-20261110.md) ·
[📊 Raw capture dashboard](verification/multidoc-runs/20261110T222813Z-bc04d7e8/summary.md)

[🎨 Workflow and scoring rubric](guides/MULTIDOC_EVALUATION.md) ·
[🗂️ Cases](evaluation/multidoc-cases.json) ·
[🧪 Implementation checks](verification/multidoc-implementation.md)

<a id="frozen-context-prompt-comparison"></a>

## 🧪 Frozen-Context Prompt Comparison

**🟩 First 26-answer prompt capture audited; assistant source review recorded. 🟠 Human ratings for this historical capture pending.**

Extension 5 exposed unsupported Birch claims even when all necessary evidence
was present. The follow-up tests a revised instruction set using the exact
saved excerpts. Both original-prompt and revised-prompt answers are generated
fresh, with identical questions, context text, source/page labels, and model
settings within each pair. Call order alternates by context.

```powershell
python -m unittest discover -s tests -v
python .\eval_prompt_comparison.py --validate-only
python .\eval_prompt_comparison.py
```

The full run uses 13 frozen contexts and captures 26 answers without retrieval
or embedding calls. It saves prompt/context hashes, exact answers, provenance,
and an unreviewed worksheet under verification/prompt-runs/. The revised prompt
is experimental; the interactive agent keeps its existing default prompt.

The new runner checks both [1] and grouped [1, 2] citation syntax. This does
not establish factual citation support or modify the older report parser.

### 📊 First Paired Prompt Findings

| On 12 retrieved-context pairs | Baseline | Revised |
| --- | ---: | ---: |
| Assistant-reviewed expected-answer completeness | 10/12 | 10/12 |
| Assistant-reviewed citation support | 9/12 | 11/12 |
| Assistant-reviewed uncertainty | 11/12 | 12/12 |

The revision removed both targeted Birch claims. Willow's k=2 citation-scope
issue persists, and the three-project k=2 answer adds supported build-recovery
advice under a release-check heading. Completeness remains limited by the
same missing k=2 evidence. Both prompts disclose the separate Larch conflict.

These are proposed AI assistant ratings on authored development cases;
independent human review remains pending. Keep the revised prompt experimental
while the remaining citation and scope issues are addressed. The interactive
default is unchanged.

[🔬 Full audit, ratings, caveats, and adoption recommendation](verification/prompt-run-audit-20261110.md) ·
[📊 Raw paired capture](verification/prompt-runs/20261110T232200Z-d0f222aa/summary.md)

[🎨 Comparison design and review](guides/PROMPT_COMPARISON.md) ·
[🧪 Offline verification](verification/prompt-comparison-implementation.md) ·
[🔬 Source findings](verification/multidoc-run-audit-20261110.md)

<a id="second-prompt-refinement"></a>

## 🧪 Second Prompt Refinement

**🟩 39-answer capture audited. 🔴 Refined candidate rejected for adoption. 🟠 Human ratings for this historical capture pending.**

The next candidate targets Willow's context-inventory citation and the placement
of build recovery under release checks. It appends generic scope rules while
preserving both earlier prompt texts. The explicit three-prompt mode generates
baseline, revised, and refined answers using identical saved excerpts; call
order rotates across contexts.

```powershell
python -m unittest discover -s tests -v
python .\eval_prompt_comparison.py --include-refined --validate-only
python .\eval_prompt_comparison.py --include-refined
```

The full comparison uses 13 contexts and 39 local chat calls, with no retrieval
or embeddings. Existing two-prompt commands and the interactive default remain
unchanged. Results and initially unreviewed ratings are saved in a new run.

### 📊 Second Refinement Findings

| On 12 retrieved-context comparisons | Baseline | Revised | Refined |
| --- | ---: | ---: | ---: |
| Assistant-reviewed completeness | 10/12 | 10/12 | 10/12 |
| Assistant-reviewed citation support | 9/12 | 11/12 | 6/12 |
| Out-of-range citation answers | 0 | 0 | 2 |

The refined prompt generated nonexistent [7] citations for two context-limited
answers and added an unjustified limitation to Cedar/Maple. Willow's unrelated
source citation also persists. Keep this negative result; the refinement is
not adopted and the interactive default is unchanged. These are proposed AI
source-review ratings, with independent human review pending.

The audit helper now separates accurately saved model errors from artifact
corruption: it reports the two citation warnings while passing consistency.

[🔬 Full refinement audit and rejection rationale](verification/prompt-refinement-run-audit-20261110.md) ·
[📊 Raw capture](verification/prompt-runs/20261111T001306Z-98deeb8f/summary.md)

[🎨 Refinement design and review checks](guides/PROMPT_REFINEMENT.md) ·
[🧪 Verification](verification/prompt-refinement-implementation.md)

<a id="citation-guard"></a>

## 🔗 Extension 6: Citation and Abstention Evaluation

**🟩 Saved factual-support evaluation reviewed December 1, 2026.**

Seven saved answers matched their expected dispositions; six passed assistant
citation-support review. All seven displayed answers passed numeric validation.
The partial Cedar/Willow answer retains a misattributed Birch citation.
[Claim-level findings, rubric v1.0 and reproduction commands](guides/ANSWER_SUPPORT_V1.md)

The five new audit regression tests passed locally. Both initial human reviews
and their comparison are recorded below. Rubric clarification, reconciliation
and broader live comparisons remain open.

The optional answer-boundary check validates numeric labels before display,
retries once using the same excerpts, and withholds a still-invalid answer.
It never fixes a draft by deleting its references. A valid/no-label answer can
still be unsupported; factual support and semantic abstention are separate checks.

```powershell
python -m unittest discover -s tests -v
python .\eval_citation_guard.py --validate-only
python .\eval_citation_guard.py --repair-invalid
```

The evaluation replays 39 saved first drafts and makes only two live repair
calls for the observed [7] failures. Development offline replay withheld both
failures, without calling a model. In the first live repair run, one draft was
withheld after another invalid [7]; the Willow repair passed numeric checks
but still cited unrelated Birch [4]. [Read the source audit](verification/citation-guard-live-audit-20261110.md).

To opt into the guard in the interactive app:

```powershell
python .\qa_agent.py --retrieval-mode id_priority --citation-guard
```

The original interactive mode remains available without the flag.

[🎨 Guard behavior and evaluation limits](guides/CITATION_GUARD.md) ·
[🧪 Implementation checks](verification/citation-guard-implementation.md) ·
[🗺️ Tutorial + extension status tracker](guides/PROJECT_TRACKER.md) ·
[Extension numbering](guides/EXTENSION_ROADMAP.md)

<a id="human-evaluation"></a>

## 👥 Saved-answer evaluation and human review

**✅ Seven fixed-context answers evaluated; both initial human reviews and their
comparison recorded. 🟠 Clarification and reconciliation remain open.**

![Saved answer checks and initial human reviewer agreement](assets/answer-review-results.svg)

| Check or rater | Result | Meaning |
| --- | ---: | --- |
| Numeric citation check | 7/7 displayed answers passed | Every detected numeric label refers to an available excerpt. |
| Assistant citation-support review | 6/7 answers passed | R06 attaches Birch [2] to a Willow evidence-gap statement. |
| R1 citation-support ratings | 7/7 Pass | Human initial judgments, with prior exposure disclosed. |
| R2 citation-support ratings | 7/7 Pass | Human initial judgments; separate-review confirmation is blank. |
| Human answer dispositions | 7/7 agree | Four answered, one missing evidence, one partial answer, one unresolved conflict. |
| Four human dimension labels | 25/28 agree | Descriptive initial label agreement of 89.3%. |

R1 and R2 differ on R02 missing/conflicting-evidence handling and R04/R06
completeness. R2 selected Not applicable for the two completeness entries,
although the rubric offers Pass, Fail or Uncertain. Those original choices
remain recorded pending clarification. Their matching citation ratings for R06
differ from the earlier assistant assessment. Agreement is a measure of the
recorded judgments; support must still be assessed against the actual source.

The completed milestone is collection and initial comparison. Consensus and
reconciled scores have not been recorded. The seven-case review covers the
answer-evidence lab; earlier multi-document and prompt captures retain their
own pending human-review status.

[📝 R1 completed worksheet](verification/human-review/R1-worksheet.md) ·
[📝 R2 completed worksheet](verification/human-review/R2-worksheet.md) ·
[📊 Comparison and limitations](verification/human-review/COMPARISON.md) ·
[💾 Initial ratings](verification/human-review/initial-ratings.json) ·
[🔬 Rubric and assertion audit](guides/ANSWER_SUPPORT_V1.md)

<a id="evidence-viewer"></a>

## 🖥️ Inspect the evidence viewer

Generate a standalone HTML page for the saved seven-case run.

```powershell
python .\tools\build_evidence_viewer.py .\verification\answer-evidence-runs\20261111-windows-reviewed.json --output evidence-viewer.html
Invoke-Item .\evidence-viewer.html
```

The viewer provides answer and attempt details, source excerpts, numeric-label
navigation, search and outcome filters. Calling the builder without a report
argument selects the earlier citation-guard capture. HTML generation, source
mapping and escaping have automated checks. A recorded browser interaction
check remains open. [Viewer and lab guide](guides/PROJECT_FINISH.md)

<a id="reproduction-and-ci"></a>

## ⚙️ Reproduction and continuous integration

These checks read saved evidence and run offline tests.

```powershell
python -m unittest discover -s tests -v
python .\tools\audit_answer_support.py
python .\eval_answer_evidence.py --summarize .\verification\answer-evidence-runs\20261111-windows-reviewed.json
```

The recorded [Windows and Ubuntu CI run](https://github.com/anne500/document-rag-qa-agent/actions/runs/46786875702)
passed **99 tests on each operating system**, replayed saved audits, checked the
source-review artifact and generated viewer artifacts. This is a recorded run
for that code checkpoint. The [workflow](.github/workflows/verify.yml) runs on
pushes, pull requests and manual dispatch, using Python 3.12.

The answer-support audit verifies provenance, exact quotes, label mappings and
saved numeric decisions, then aggregates recorded assistant judgments. It
cannot independently infer semantic entailment or reconcile human ratings.

To capture fresh model answers, use the following optional live command with
Ollama running. The report starts with unfilled review fields.

```powershell
python .\eval_answer_evidence.py --live --output answer-evidence-new.json
```

Add `--compare-baseline` for baseline/structured-context capture. This invokes
local models and requires a fresh review. No new generation is needed to
reproduce or report the existing Final checkpoint.

<a id="documentation-index"></a>

## 🗂️ Documentation and evidence index

| Topic | Guide or entry point | Evidence or implementation |
| --- | --- | --- |
| 🗺️ Tutorial and nine extensions | [Progress tracker](guides/PROJECT_TRACKER.md) · [Roadmap](guides/EXTENSION_ROADMAP.md) | [Verification dashboard](verification/DASHBOARD.md) |
| 🧩 Architecture and visual conventions | [Visual guide](guides/VISUAL_GUIDE.md) · [Shared palette](VISUAL_STYLE.md) | [Agent implementation](qa_agent.py) |
| 📄 PDF pages and startup indexing | [PDF checks](verification/pdf-results.md) · [Index checks](verification/index-refresh-results.md) | [Fictional corpus](docs/) · [PDF generator](tools/make_demo_pdf.py) |
| 🔎 Retrieval evaluation | [Retrieval lab](guides/RETRIEVAL_LAB.md) · [Identifier mode](guides/IDENTIFIER_RETRIEVAL.md) | [Retrieval runner](eval_retrieval.py) · [Identifier runner](eval_id_retrieval.py) |
| 📚 Multi-document and prompt experiments | [Multi-document guide](guides/MULTIDOC_EVALUATION.md) · [Prompt comparison](guides/PROMPT_COMPARISON.md) · [Refinement](guides/PROMPT_REFINEMENT.md) | [Multi-document runner](eval_multidoc.py) · [Prompt runner](eval_prompt_comparison.py) |
| 🔗 Citation guard and answer support | [Guard guide](guides/CITATION_GUARD.md) · [Rubric v1.0](guides/ANSWER_SUPPORT_V1.md) | [Guard](citation_guard.py) · [Answer lab](eval_answer_evidence.py) · [Audit](tools/audit_answer_support.py) |
| 👥 Human source review | [R1](verification/human-review/R1-worksheet.md) · [R2](verification/human-review/R2-worksheet.md) · [Comparison](verification/human-review/COMPARISON.md) | [Initial machine-readable ratings](verification/human-review/initial-ratings.json) |
| 🖥️ Viewer and automated checks | [Closeout guide](guides/PROJECT_FINISH.md) | [HTML viewer](viewer/index.html) · [Builder](tools/build_evidence_viewer.py) · [Tests](tests/) · [CI](.github/workflows/verify.yml) |
| 🟪 PhD reporting | [Final Report and Presentation handoff](guides/PROJECT5_FINAL_HANDOFF.md) | [Saved seven-case answers](verification/answer-evidence-runs/20261111-windows-reviewed.json) |
| 🎨 Project documentation standard | [Shared project standard](PROJECT_STANDARD.md) | [Project 1 reference](https://github.com/anne500/multi-agent-study-guide) |

<a id="tutorial-acknowledgment-and-attribution"></a>

## 📚 Tutorial Acknowledgment and Attribution

We acknowledge **Darsh Shah**, author of the foundational tutorial published by **freeCodeCamp**:

**[How to Build a RAG Q&A AI Agent for Your Documents Using LangChain v1](https://www.freecodecamp.org/news/build-a-private-rag-qa-ai-agent-for-your-documents-using-langchain)**

Published: July 2, 2026.

| Provenance | Description |
| --- | --- |
| Original author | Darsh Shah |
| Publisher | freeCodeCamp |
| Tutorial foundation | Local document loading, chunking, Ollama embeddings, Chroma persistence, retrieval middleware, and document Q&A |
| Repository extensions | Fictional project fixtures, page-specific PDF verification, retrieval experiments, automatic startup index refresh, retrieval evaluation, identifier-priority comparison, multi-document answer-review, frozen-context prompt comparison labs, citation-guard evaluation, structured document-context tests, two human reviews and comparison, evidence viewer, CI, verification records, and visual documentation |

The original tutorial is credited for the learning foundation. Repository adaptations, experiments, and research connections are documented separately.
