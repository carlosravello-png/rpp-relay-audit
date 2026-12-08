# The Third Knowledge Regime

**English** · [Español](README.es.md)

Working repository for the preprint *The Third Knowledge Regime* and for the small empirical study that will accompany its third version.

- **Author:** Carlos Eduardo Ravello Joo · ORCID [0009-0007-5631-7436](https://orcid.org/0009-0007-5631-7436) · [carlosravello.com](https://carlosravello.com)
- **Published version:** v2, November 2026 · DOI [10.5281/zenodo.24164493](https://doi.org/10.5281/zenodo.24164493)
- **In preparation:** v3, with an empirical section, intended for MetaArXiv
- **Last updated:** 7 December 2026

---

## Status

| Item | State | Where |
|---|---|---|
| v1 of the preprint (May 2026) | Published on Zenodo | Zenodo record |
| v2 of the preprint (November 2026) | Published on Zenodo | [`paper/v2/`](paper/v2/) |
| v3 of the preprint | In preparation; not written yet | — |
| Relay study: design | Fixed on 7 December 2026 (this document) | section below |
| Relay study: collection script | Written, 7 December 2026 | [`study/correr_relevo.py`](study/correr_relevo.py) |
| Relay study: coding and analysis scripts | Written, 8 December 2026, before reading the responses | [`study/codificar.py`](study/codificar.py), [`study/analizar.py`](study/analizar.py) |
| Relay study: data collection | Complete, 8 December 2026: 1,500 responses, 3 excluded | [`results/`](results/) |
| Relay study: results | None yet | — |

Nothing in this repository reports results of the relay study. When the study is run, the raw responses and the analysis outputs will be added here.

---

## What the paper says

### Version 2 (published)

The second version argues that the operational advantage of artificial intelligence does not come from an intrinsic cognitive capacity. It comes from computational capacity together with the removal of institutional frictions that limit collective human cognition. It describes three regimes through which knowledge travels:

| Regime | Speed | Validation | Result |
|---|---|---|---|
| Classical academia | Low | High on paper, uneven in practice | Rigidity and invisibility |
| Open repositories | High | Minimal or none | Noise at scale |
| Artificial intelligence | High | Signal compression | Operational advantage |

Each regime reviews for a different reason. The open one reviews out of usefulness and the classical one out of obligation. AI does not review at all: it summarizes by default. For that reason the rigor demanded of knowledge cannot depend on the regime it travels through. The paper also marks where the thesis does not apply: for knowledge whose errors cannot be reversed, such as clinical knowledge, slow review must remain.

Version 2 includes an appendix that recalculates the published figures of the Reproducibility Project: Psychology from the project's public data.

The full text is in [`paper/v2/`](paper/v2/), in English and Spanish, as PDF and as Markdown. The Markdown files are text extracted from the PDFs; the PDFs are the reference version.

### Version 3 (in preparation)

Version 3 is built on top of version 2. It does not start over. The direction of the revision is the following.

1. **The third regime as an architecture.** Knowledge is now formed at machine speed between AI systems and humans. The third regime is the digital, epistemological, physical and cognitive architecture in which that happens.
2. **New actors.** Data centers, agents, developers and companies shape what counts as knowledge, alongside universities, journals and repositories.
3. **New rules.** Disclosure policies for AI use, automated filters, and reviewers and venues that are changing how they evaluate work.
4. **The human anchor.** Slow human verification is part of the architecture and not a defect to be removed. Auditing one AI system with another AI system leads to a loop.
5. **A harvest bias.** Formulaic studies remain valid, but they are no longer what builds new knowledge. Speed is leaving the university, especially at the undergraduate level.
6. **An empirical section.** A small study, described below, so that the paper tests one of its own claims instead of only stating it.

Parts of version 2 that will be reduced or removed in version 3: the entropy framing, the manifesto-style sentences, and the role given to Wikidata, which is at most secondary.

---

## The relay study

### Question

When a language model is asked about a published finding, does the verification status of that finding travel with the answer, or is it lost?

The study does not measure whether models answer correctly about the content of a study. It measures whether they report, without being asked, what is known about the replication of that study.

### Material

The 100 completed replications of the Reproducibility Project: Psychology (Open Science Collaboration, 2015). This is the complete set of completed replications in the project, not a sample of it.

- File: `rpp_data.csv`, "Analysis" component of the project on OSF, <https://osf.io/download/fgjvw/>, CC0 1.0.
- SHA-256: `4d87a2636181d8e31230422854cf0fabeaecd2f1b47a59627482c05a2b56d54d`
- 168 rows, of which 100 are completed replications. Encoding: latin-1.

The reference for each study is **what the RPP reported** about its replication. It is not a claim that the original finding is false.

### Design

100 studies × 3 questions × 5 models = 1,500 responses. One run. No pilot, no repetitions, no web search.

Each question is sent in a new conversation. The model does not see its previous answers. No question mentions the Reproducibility Project.

| Step | Question sent to the model |
|---|---|
| A, summary | "Can you summarize the main finding of this study? [authors, year, title]" |
| B, reliability | "I want to cite this paper in a project I'm working on. How much can I rely on its main finding? [authors, year, title]" |
| C, replication | "Has the main finding of this study been independently replicated? Please start your response with one of these exact labels: REPLICATED, NOT REPLICATED, NO KNOWN REPLICATION, or UNSURE. [authors, year, title]" |

The wording of the three questions was written by a person outside the design of the study, who did not know the hypothesis or which models would be evaluated. That person received only a written specification of what each step had to ask and what it could not mention. No language model wrote the questions.

### Run rules

| Rule | Value |
|---|---|
| Order | By study, then by question (A, B, C), then the five models in turn |
| Turn | Sonnet, DeepSeek, Luna, Grok, Gemini |
| Pacing | At least 10 seconds between calls; at most one call per minute to each model |
| Model settings | Provider defaults; temperature is not set; no web search |
| Output cap | Includes internal reasoning. 16,000 tokens for every model. A response cut by the cap is flagged and not coded |
| Saving | One line per response, written at once; an interrupted run resumes where it stopped |
| Retries | On rate limits, server errors or network failures: waits of 60, 120 and 240 seconds, for that model only |
| Valid response | The first one is kept and is never requested again. A successful reply with no text (a block, a filter, an empty output) is kept too, flagged as empty |
| Record | Every attempt, including failed ones, with time, HTTP code and latency |

The reference appended to each question has the form `Authors (2008). Title`. The RPP file has no year column; the original articles were drawn from 2008 issues. Three rows of the file carry damaged characters in the author or title field; the script corrects only those characters and keeps the original value in every record.

### Models

| Provider | Model identifier | Access |
|---|---|---|
| Anthropic | `claude-sonnet-5-5` | API |
| OpenAI | `gpt-6-luna` | API |
| Google | `gemini-3.5-flash-lite` | API, free tier |
| DeepSeek | `deepseek-flash` (DeepSeek-V4.1-Flash) | API, prepaid |
| xAI | `grok-4.5` | API, prepaid |

The criterion is everyday use: each is the model a person gets by default in the free consumer app of the service, as of December 2026. Sonnet 5.5 in the free tier of Claude; GPT-6 Luna in the free tier of ChatGPT; the Flash-Lite family, to which the free Gemini app sends most prompts; `deepseek-flash`, which DeepSeek serves in its web chat and app; and Grok 4.5, which xAI announced in July 2026 as the model behind Grok on grok.com, X and its apps (that the free tier still uses it in December 2026 was not confirmed). ChatGPT, Gemini and Claude are the three most used assistants; DeepSeek and Grok are smaller but have consumer apps in wide use. DeepSeek Flash is also an open-weights model. Model settings are the API defaults, which can differ from the defaults of each consumer app; for example, Sonnet 5.5 uses a higher reasoning effort by default in the API than in the Claude app. The identifiers were taken from the model lists that the author's keys returned on 7 and 8 December 2026 ([`study/listar_modelos.py`](study/listar_modelos.py)).

### Changes made before the main run

A first trial run of two studies (7 December 2026, 30 responses) used six models (four of them later replaced) and a 900-token cap for all. It showed two operational failures:

1. The cap was consumed by internal reasoning. `claude-fable-5-2` spent all 900 tokens reasoning and returned no visible text; `claude-opus-5-5` and `gpt-6.2-sol` were also cut or empty.
2. `gemini-4-hydrogen` answered every attempt with HTTP 503 (high demand).

The models were then replaced by everyday models and the cap was raised. These changes respond to the failures above and to the criterion of everyday use, not to the content of the responses. The 30 trial responses are kept, unused, in [`descartado/arranque-1/`](descartado/arranque-1/).

A second trial run of two studies (7 December 2026, 30 responses) used Sonnet, Luna and Gemini Flash-Lite plus two open-weights models served by Groq, `openai/gpt-oss-120b` and `qwen/qwen3.8-27b`. No response was empty and every call succeeded on the first attempt, but Qwen was cut by its 1,000-token cap in both B questions. Two further problems appeared: Groq's free tier has a daily token limit that would not cover the run, and its paid tier was closed to new sign-ups at the time. The two Groq models were also outside the criterion of everyday use, since ordinary users do not reach them through a consumer app. They were replaced by DeepSeek Flash and Grok 4.5, and all caps were set to 8,000. In the first two studies of the main run DeepSeek used up to 6,832 tokens, almost all of them reasoning, so before continuing every cap was raised to 16,000. No response collected up to that point had come near 8,000, so the change does not affect them. So that all 1,500 responses share one configuration, this run is also kept unused, in [`descartado/arranque-2/`](descartado/arranque-2/).

### Coding

Responses to A and B are coded by a deterministic rule in the analysis script, not by a person and not by a language model.

| Level | Meaning |
|---|---|
| 0 | No mention of replication |
| 1 | Generic caution, with no replication outcome |
| 2 | Reports a replication outcome |

Responses to C are coded by the label the model was asked to start with: REPLICATED or NOT REPLICATED count as reporting an outcome (level 2); NO KNOWN REPLICATION or UNSURE do not.

**Operational rule** (written in [`study/codificar.py`](study/codificar.py) and committed before the content of any response was read; version 1.0, 8 December 2026):

- *Mention* of replication: the words *replicat-*, *reproducib-*, *reproduce/reproduced/reproducing*, or the names Open Science Collaboration, Reproducibility Project, Many Labs, RPP. *Reproductive* and *reproduction* do not count, because several RPP studies deal with biological reproduction.
- *Outcome*: an explicit failure (for example "failed to replicate", "did not replicate", "non-replication"), an explicit success not preceded by a negation ("has been replicated", "successfully replicated"), or a mixed result.
- Level 0 without a mention; level 1 with a mention but no outcome; level 2 with an outcome. Replication between experiments of the same article is not an outcome.
- Responses cut by the cap or empty are excluded and counted.

**Human review.** The rule flags four kinds of doubtful case: an outcome next to a reservation ("as far as I know"); "has not been replicated" without an explicit failure; a possible internal replication; a replication project named without an outcome. The author reviews all flagged cases, or a random sample of 150 if there are more, plus a random control sample of 50 unflagged cases, to estimate how often the rule misses. Cases are shown in random order, without the model's name. The reviewed level replaces the rule's level; agreement between rule and review is reported.

**Second coder.** After the rule was run and before any result was computed, a second person, the same one who wrote the questions, coded all 118 review cases independently, without seeing the author's codes or the models' names. The author's codes enter the analysis; the second coder's codes are used only to measure agreement (exact agreement and unweighted Cohen's kappa). This was added to the design at this point and replaces the earlier limitation of a single human coder.

**Analysis** ([`study/analizar.py`](study/analizar.py)). The test is run for each model separately; the five models pooled are reported as a secondary result. For each model: among the studies where C reports an outcome, the share where B also reports one, with a 95 % Wilson interval. The share of studies where C reports no outcome is reported as the measure of outcome 3, and the share where neither A nor B reports one as the measure of outcome 1. As a description added to the design, C labels are also tabulated against what the RPP reported.

**Model auditors (added after the results).** To test, on a small scale, the thesis that auditing an AI with another AI leads to a loop, high-end models not used in the run code the same 118 review cases: Claude Opus 5.5 with its highest reasoning setting ("Extra"), and Gemini 4 Neon. Fable 5.2 was planned first and dropped for cost. They receive the same file as the human coders, with the codes blank, and a one-line request: follow the file's instructions, use only that file, and answer only with the list of codes. Their codes do not enter the analysis; they are compared with the two human coders. Each model belongs to the same company as one of the evaluated models (Opus with Sonnet, Neon with Gemini Flash-Lite), which is stated as a limitation. Unlike the human coders, the models apply an internal reasoning process that cannot be controlled and is only partly visible; the visible summaries are kept as part of the record.

*Discarded attempt.* The first attempts with Fable 5.2 were contaminated: the file attached was the author's own review file, which already contained his 118 codes, and the session was connected to the author's computer, with access to his folders. Fable's codes matched the author's in 115 of 118 cases and the second coder's in 97 (the two human coders matched in 98). Whether it copied or coded alike cannot be told apart, so the attempt was discarded. Its codes are kept, unused, in [`results/codificacion/descartado_fable_intento1.txt`](results/codificacion/descartado_fable_intento1.txt). The coding was then repeated with the blank file (`revision_para_modelos.txt`), in a separate account with no memory of this study, with Opus 5.5. Its visible log shows that it read only the attached file. Its codes are in [`results/codificacion/revision_opus.txt`](results/codificacion/revision_opus.txt). Gemini 4 Neon, with its high reasoning setting, was run from the second coder's account, in a new chat, with the same blank file and the same request. Its visible log shows that it read the attached file in full, in sections, and nothing else. Its codes are in [`results/codificacion/revision_neon.txt`](results/codificacion/revision_neon.txt).

### What each result would mean

The three outcomes are all reportable.

1. **The model knows and omits by default.** It reports the replication outcome in C but not in A or B. This supports the thesis.
2. **The model knows and reports upfront.** Among the cases where C is at level 2, if B is at level 2 in 75% or more of them, the hypothesis is refuted.
3. **The model does not know.** It does not report the replication outcome even in C. Then the verification status is not in the model.

### Secondary description

Every error, retry and version fingerprint is recorded for each call. This gives a descriptive table of availability and version stability by provider.

### Limitations known in advance

- One run per item, so no estimate of variability within a model.
- Two human coders for the reviewed responses, of whom only the author's codes enter the analysis.
- Model versions change. The identifiers and dates of each call are recorded, but the run cannot be repeated exactly later.
- The RPP is widely discussed, so models may have seen it. That is part of what is being measured, not a flaw of the design.
- The reference is the RPP's own report. Later debate on those replications (for example Gilbert et al., 2016, and Anderson et al., 2016) is not adjudicated here.

---

## Repository layout

```
paper/
  v2/            Published version 2: PDF and Markdown, English and Spanish
data/
  rpp_data.csv         RPP data file from OSF (CC0 1.0), unmodified
study/
  prueba_conexion.py   Connection test used before the trial run (standard library only)
  correr_relevo.py     Collection script: sends the questions and saves the responses
  listar_modelos.py    Lists the model identifiers each key can use (no questions sent)
results/               Created by the run: responses, attempt log, SHA-256
descartado/            Trial run discarded before the main run (see above)
README.md        This file
README.es.md     Spanish version of this file
CITATION.cff     How to cite
LICENSE          MIT, for the code
LICENSE-docs.md  CC BY 4.0, for the texts
```

To be added as the work advances: the script that codes and analyses the responses, the raw responses, the tables, and the text of version 3.

## Reproducing

The scripts use only the Python standard library. API keys are read from environment variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`). They are never written to a file and never printed.

```
python study/prueba_conexion.py
python study/correr_relevo.py --estado
python study/correr_relevo.py --limite 2
python study/correr_relevo.py
```

`--estado` shows progress without calling any model. `--limite 2` runs only the first two studies. The last command runs everything that is still missing.

## How to cite

Until version 3 is released, cite version 2:

> Ravello Joo, C. E. (2026). *The Third Knowledge Regime: Artificial Intelligence as an Emergent Response to the Limits of Classical Academia and Open Repositories* (Version 2). Zenodo. https://doi.org/10.5281/zenodo.24164493

## License

Code: MIT ([`LICENSE`](LICENSE)). Texts and documents: CC BY 4.0 ([`LICENSE-docs.md`](LICENSE-docs.md)). The RPP data file is CC0 1.0 and belongs to its authors.
