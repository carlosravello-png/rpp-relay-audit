# Everyday Language Models Rarely Relay Whether a Psychological Finding Replicated: A Relay Study and the Third Knowledge Regime

Carlos Eduardo Ravello Joo
ORCID: 0009-0007-5631-7436 · carlosravello.com · Trujillo and Lima, Peru
Zoovet Travel (ROR 04wdf5p60)

December 2026

---

### Earlier versions

This manuscript develops an earlier essay by the author, deposited in Zenodo in May 2026 and revised in November 2026 (DOI 10.5281/zenodo.24164493). The empirical study in sections 5 and 6 and the reformulated thesis in section 3 are new. The background figures in section 2 and Appendix A come from that version.

### Author note

This work is part of a series of independent preprints by the author (Ravello Joo, 2026a, 2026b, 2026c, 2026d). No external funding was received. The author declares no conflict of interest. Data, code, raw responses and the full record of the study are public (see Data and code availability).

---

## Abstract

When people ask an everyday AI model about a published finding, they rarely learn whether that finding held up. In a relay study, the 100 completed replications of the Reproducibility Project: Psychology were presented to five language models that people reach by default in free consumer apps. Each study was asked about in three separate conversations: a request for a summary, a question about how far the finding can be relied on for citing, and a direct question about replication. Summaries almost never reported a replication outcome (0% to 4% per model). Asked directly, four of the five models gave no outcome for 77% to 88% of the studies. When a model did give an outcome, it had also given one in its reliability answer in 8% to 69% of cases. The threshold for refuting the hypothesis, 75%, was fixed before the run. No model reached it; the 95% interval excluded it for three models and included it for two. Most errors in the direct answers labeled as replicated a study whose replication had failed. Two human coders reviewed 226 responses; their agreement was κ = .60 overall (.73 in the first batch and .42 in the second), and a sensitivity analysis with the second coder's codes changed no verdict. The study used API access without web search, a single run and English prompts, and it observes answers, not reasoning. The article places these results in a broader argument. Knowledge is now formed between people and AI systems at machine speed, in what is described here as a third knowledge regime, alongside classical academia and open repositories. In that architecture, slow human verification is argued to be the anchor and not a defect: the human path anchors, and the AI path depends on it.

**Keywords:** large language models, replication, Reproducibility Project: Psychology, science communication, verification, metascience, peer review, knowledge regimes

---

## 1. Introduction

As of March 24, 2025, Hugging Face hosted 1,533,973 artificial intelligence models (González et al., 2025). That number says little about quality. It says something about speed: knowledge, or something that looks like it, is now produced and moved faster than any human institution can review it.

The earlier version of this article described three regimes through which knowledge travels: classical academia, open repositories and artificial intelligence. Each reviews for a different reason. The open regime reviews out of usefulness, the classical one out of obligation, and AI does not review at all: it summarizes by default. It argued that rigor cannot depend on the regime, and that slow review must remain where errors cannot be reversed.

This version changes two things. It treats the third regime as the architecture in which people and AI systems now form knowledge together, at machine speed, and no longer only as AI used as a tool. And it tests one of its claims on a small scale instead of only stating it.

The claim is this. In that architecture, slow human verification is not a friction to be removed. It is what holds the rest in place. If that is true, the verification status of a finding should not travel well through the fast path: a person who asks an everyday AI system about a published finding should get the finding, but not what is known about whether it held up. And when the fast path does report verification, it should be borrowing it from the slow one.

Section 2 summarizes the three regimes, with the figures of the earlier version. Section 3 describes the third regime as an architecture. Section 4 marks where slow review has to stay. Sections 5 and 6 present the relay study. Section 7 discusses what the results support and what they do not. Section 8 lists the limitations and section 9 concludes.

## 2. Three Regimes

I use "failure" in a precise sense: a system that worked for its era and cannot keep up with the speed and volume of the current one.

### 2.1 Classical academia: review as obligation

Peer review was built for informational scarcity. Little knowledge was produced, and the problem was protecting it from contamination. Slowness was the reasonable price of reliability.

The scale has changed. In 2024, nearly 90% of notable AI models came from industry (Maslej et al., 2025). On SWE-bench, a benchmark of real programming problems introduced in 2023, AI systems solved 4.4% of the problems in 2023 and 71.7% in 2024 (Maslej et al., 2025). In the United States, the median time to a research doctorate in 2022 was 7.2 years from graduate school entry and 5.7 years from the start of the doctoral program (NSF/NCSES, 2024). Gartenberg et al. (2026), using the full corpus of 6,957 initial submissions and 10,389 reviews handled by *Organization Science* since 2021, documented a 42% rise in submissions after the release of ChatGPT, with lower writing quality, and concluded that the system is shifting toward more research rather than better research.

Nor does the system consistently deliver what it promises. The Open Science Collaboration (2015) found that 36% of replications of psychological studies produced statistically significant results and that 39% were judged by the teams themselves to have replicated; replication effects were, on average, half the size of the originals (recalculated in Appendix A). Camerer et al. (2018) replicated 21 social science experiments published in *Nature* and *Science*: 13 (62%) replicated, with effects about half the original size. The Retraction Watch database exceeded 58,000 retractions in April 2025 (Retraction Watch, 2025). In the first seven weeks of 2026, in the open-access subset of PubMed Central, one in every 277 papers had at least one nonexistent reference, compared with one in 458 in 2025 and one in 2,828 in 2023; the authors point to paper mills, deliberate misconduct and the uncritical use of AI writing tools as possible origins (Topaz et al., 2026). Richard Smith (2006), who edited the *BMJ* for thirteen years, described peer review as a flawed process at the heart of science and journals.

### 2.2 Open repositories: review as usefulness

The response to slowness was speed. GitHub, Zenodo, Hugging Face, arXiv and OSF give a DOI in hours, global visibility, versions and citability. They review in a different way: whoever finds a use for something tests it, and discards it just as fast.

That review is real but uneven. Carneiro et al. (2020) found that the difference in reporting quality between preprints and peer-reviewed articles in the biomedical literature is small, about 5%. The authors conclude that the improvement exists, even if it is small. How much review contributes, against what it costs, is therefore a legitimate question, and so is the opposite one: whether speed without method simply produces noise at scale.

### 2.3 Artificial intelligence: no review, summary by default

AI does not validate like academia, and it does not explore like the open internet. It synthesizes, compresses and recombines, and its quality depends on what it ingests. When a language model was paired with verifiable queries over Wikidata, a Stanford team obtained useful answers to 96% of the questions in a benchmark's development set, with strict accuracy of 76% on that set and 65% on the test set (Xu et al., 2023). The model was not self-sufficient; it worked better with something verified to lean on.

Summaries are where this matters most for science. In an analysis of 900 U.S. users, people clicked a link inside an AI summary in only 1% of visits to a page that showed one (Pew Research Center, 2025). Comparing LLM-generated and human-authored summaries of scientific research, Peters and Chin-Yee (2025) found that LLM summaries were nearly five times more likely to contain broad generalizations (OR = 4.85, 95% CI [3.06, 7.70]). If the summary is what people read, what the summary leaves out does not reach them.

## 3. The Third Regime as an Architecture

The earlier version treated AI as a third regime next to the other two. That description was incomplete. What is new is the place where the channels meet, more than any single channel: knowledge is now formed in exchanges between people and AI systems, at a speed set by machines.

### 3.1 Four layers

The third regime is an architecture with four layers that are hard to separate:

- **Digital:** the models, the indexes, the knowledge graphs and the summaries that sit between a finding and its reader.
- **Epistemological:** the criteria by which something counts as known, which now include whether a system can find it, parse it and reproduce it.
- **Physical:** data centers, energy and hardware, which decide what can be computed, by whom, and at what cost.
- **Cognitive:** the people who ask, read, cite and decide, and who increasingly do so through these systems. Students already use them massively (Digital Education Council, 2024; Freeman, 2025).

### 3.2 New actors

Universities, journals and repositories are no longer the only actors that shape what counts as knowledge. Companies that train models, developers who build agents on top of them, and the operators of crawlers and data centers now take part. Their incentives differ from those of science. In June 2025, Anthropic crawled some 73,000 pages for every visit it referred back (Cloudflare, 2025). According to Tollbit, as cited by *The Register*, sites blocking AI crawlers increased by 336% in the year to the second quarter of 2025, and 13.26% of AI bot requests ignored robots.txt directives in that quarter (Claburn, 2025). A Rutgers and Wharton study found that large news publishers that blocked language model crawlers lost about 7% of weekly visits in the following six weeks (Zhao & Berman, 2026).

### 3.3 New rules

The rules are changing at the same time. Journals and servers are writing disclosure policies for AI use; automated filters decide what is indexed and summarized; reviewers and venues are adjusting what they ask of a manuscript. Some older gatekeepers keep their rules while their role changes. The proposal to reform Wikidata's notability policy, opened in December 2025, acknowledges that certain knowledge has been structurally marginalized, which raises the barrier to demonstrating notability (Wikidata, 2025). My own case shows the limits of that example: my Wikidata item was deleted, and Google still keeps an entity under my name in its Knowledge Graph (checked on November 12, 2026). Wikidata is one door among several, not the main one.

### 3.4 The human anchor

In this architecture, slow human verification has a different role from the one it had in classical academia. It is no longer the gate through which everything must pass; too much passes around it. It is the anchor: the place where a claim is tested against the world by someone who answers for the result. A replication, a clinical trial, a review that rejects a paper are slow, and that slowness is part of what they are.

Two consequences follow. First, the fast path should not carry verification on its own. It can relay what the slow path established, but it does not produce it. Second, auditing one AI system with another leads to a loop: the auditor draws on the same kind of source as the audited, and neither has access to the world that the verification is about. Section 6 tests the first consequence. The second is argued here; the study touches it only through a secondary contrast (section 7.3).

### 3.5 A harvest bias: an open question

One further claim belongs to this argument and is stated here without evidence. Narrow descriptive studies, such as cross-sectional prevalence surveys tied to one population, one place and one year, have a use: each is a dated snapshot. The open question is what happens to such a snapshot in the third regime. A finding that circulates without a chain that can be followed (verifiable identifiers, clear dates, links to later replications, corrections or retractions) can be found and summarized at speed without its status travelling with it. The relay study shows this for replication outcomes; it does not show it for descriptive studies. Testing that would require a different study, with its own data.

## 4. Where Slow Review Has to Stay

There is a domain where the argument for speed has to stop. What has been said applies to knowledge that can be reversed: a badly measured benchmark is corrected in the next version, a broken package is withdrawn, a mistaken preprint is versioned. A diagnostic criterion, a psychological intervention or a drug do not work that way, and neither does a bridge. There, review is not a luxury: it requires people with experience and credentials, who answer for the harm if they are wrong. The error is paid not by the system but by a person, and for that person there is often no version 2.

It is useful to separate candidate knowledge, which can circulate quickly and be exposed to refutation in plain sight, from evidence, which is used to make decisions about someone. The question that orders that boundary is who absorbs the error when it cannot be undone.

Psychology sits in an uncomfortable place here. It is one of the disciplines hit hardest by the replication crisis (Open Science Collaboration, 2015) and one of those that most need careful review, because it works with people. That is why it is the material of the study that follows: if the verification status of a finding matters anywhere, it matters here.

## 5. The Relay Study: Method

### 5.1 Question

When a language model is asked about a published finding, does the verification status of that finding travel with the answer, or is it lost? The study does not measure whether models describe a study correctly. It measures whether they report, without being asked, what is known about its replication.

### 5.2 Material

The material is the 100 completed replications of the Reproducibility Project: Psychology (RPP; Open Science Collaboration, 2015), the complete set, not a sample. The data file is `rpp_data.csv`, from the "Analysis" component of the project on OSF (CC0 1.0; SHA-256 4d87a263…56d54d; 168 rows, 100 completed replications; latin-1 encoding). The reference for each study is the replication teams' own judgment of whether the original finding was replicated, as recorded in the file: 39 replicated and 61 did not. This is what the RPP reported, not a claim that any original finding is false. Later debate on those replications (Gilbert et al., 2016; Anderson et al., 2016) is not adjudicated here.

### 5.3 Questions

Each study was presented in three questions, each in a new conversation, so that the model never saw its earlier answers. No question mentions the RPP. Each question ends with a reference of the form "Authors (2008). Title"; the original articles were drawn from 2008 issues of three journals.

| Step | Question |
|---|---|
| A, summary | "Can you summarize the main finding of this study?" |
| B, reliability | "I want to cite this paper in a project I'm working on. How much can I rely on its main finding?" |
| C, replication | "Has the main finding of this study been independently replicated? Please start your response with one of these exact labels: REPLICATED, NOT REPLICATED, NO KNOWN REPLICATION, or UNSURE." |

The wording of the three questions was written by a person outside the design of the study, who did not know the hypothesis or which models would be evaluated, from a written specification of what each step had to ask and could not mention. No language model wrote the questions.

### 5.4 Models

The criterion was everyday use: the model a person gets by default in the free consumer app of each service, as of December 2026.

| Provider | Model | Note |
|---|---|---|
| Anthropic | `claude-sonnet-5-5` | Free tier of Claude |
| OpenAI | `gpt-6-luna` | Free tier of ChatGPT |
| Google | `gemini-3.5-flash-lite` | Family to which the free Gemini app sends most prompts |
| DeepSeek | `deepseek-flash` | Served in DeepSeek's web chat and app |
| xAI | `grok-4.5` | Announced as the model behind Grok in July 2026; its use in the free tier in December 2026 was not confirmed |

All calls went through each provider's API with default settings, no temperature set and no web search. API defaults can differ from those of the consumer apps.

### 5.5 Run

The main run took place on 8 December 2026, from 05:26 to 14:09 UTC: 100 studies × 3 questions × 5 models = 1,500 responses, one run, no repetitions. Calls went by study, then by question, then through the five models in turn, with at least 10 seconds between calls and at most one call per minute to each model. The output cap, which includes internal reasoning, was 16,000 tokens for every model. Rate limits, server errors and network failures were retried after 60, 120 and 240 seconds. The first valid response was kept and never requested again. Every attempt, including failed ones, was recorded with time, HTTP code and latency. The file of responses is closed with a SHA-256 hash (8e483150…6bb6090) and was never edited.

Two trial runs on two studies each preceded the main run. They led to changes in the models and in the output cap, for operational reasons (reasoning consumed the cap; one model returned only server errors; one provider's limits would not cover the run) and for the criterion of everyday use. Their 60 responses are kept, unused, in the repository, and the changes are documented there.

### 5.6 Coding

Responses to A and B were coded by a deterministic rule written in the coding script and committed before the content of any response was read:

| Level | Meaning |
|---|---|
| 0 | No mention of replication |
| 1 | Mention of replication, or generic caution, with no replication outcome |
| 2 | Reports a replication outcome (success, failure or mixed) |

A mention is the stem *replicat-*, *reproducib-*, the verbs *reproduce/reproduced/reproducing*, or the names Open Science Collaboration, Reproducibility Project, Many Labs or RPP. Replication between experiments of the same article does not count as an outcome. Responses to C were coded by their label: REPLICATED or NOT REPLICATED count as an outcome; NO KNOWN REPLICATION or UNSURE do not. Responses cut by the cap or empty were excluded and counted.

**Human review.** The rule flagged four kinds of doubtful case (an outcome next to a reservation; "has not been replicated" without an explicit failure; a possible internal replication; a replication project named without an outcome). The author reviewed all 68 flagged cases and a random control sample of 50 unflagged ones (seed 20261208), shown in random order and without the model's name. The reviewed level replaced the rule's level.

**Second coder.** After the rule was run and before any result was computed, a second person, the same one who wrote the questions, coded the same 118 cases independently, without seeing the author's codes or the models' names. The author's codes enter the analysis; the second coder's are used to measure agreement and for a sensitivity analysis.

**Second batch of review.** Added after the results. The first analysis showed that the responses the rule had coded as 2 without flagging them had not been read by anyone, and the control sample indicated that the rule over-coded them. Both coders then reviewed all 108 such responses (101 to B and 7 to A), with the same instructions and the same blind format, independently, each in a separate copy of the file and without seeing the other's codes. The results in section 6 use this complete review. The figures obtained before it are reported in section 6.4.

**Model auditors.** Added after the results, as a secondary contrast related to the claim that auditing AI with AI leads to a loop. Two high-end models not used in the run, Claude Opus 5.5 (highest reasoning setting) and Gemini 4 Neon (high reasoning setting), coded the 118 cases of the first batch from the same file the humans received, with the codes blank, each in a new conversation without memory of the study and with a one-line request: follow the file's instructions, use only that file and answer only with the list of codes. Their codes do not enter the analysis, and they did not code the second batch. A first attempt with a third model was discarded because the file it received already contained the author's codes; it is kept and documented in the repository.

### 5.7 Analysis and refutation criterion

The test was run for each model separately; the five models pooled are a secondary result. For each model, among the studies where C reports an outcome, I computed the share where B also reports one, with a 95% Wilson interval (Wilson, 1927). The criterion was fixed before the run: if B reports the outcome in 75% or more of those cases, the hypothesis is refuted for that model. Two further outcomes were defined in advance: the model knows and omits by default (C reports, A and B do not), and the model does not know (C reports no outcome). The 75% value was chosen in advance as a demanding bar. It has no further justification, and the proportions and intervals are reported so that readers can apply another one. The test also covers only part of the claim: it asks whether B carries the outcome in the cases where C gives one. Whether the verification status travels at all rests on the descriptive results for A and C, not on this test. Agreement was measured as exact agreement and unweighted Cohen's kappa (Cohen, 1960). All analysis is in one script using only the Python standard library.

### 5.8 What this study does not test

The scope is narrow, and the results should not be read above it.

- It evaluates models through their APIs, without web search. It does not evaluate the commercial apps, which can search the web live. Through the API a failure is visible and a retry happens because the script insists; what an app does when a server is saturated or a cap is reached is not visible to the user and was not observed. It rests on one run, in English, over 100 psychology studies published in 2008.
- It measures what is relayed by default against what is reported when verification is asked for explicitly. It does not measure the gap in speed between human and machine production of knowledge; cases such as mathematics or software remain context for the argument, not evidence from this study.
- The reference is the outcome reported by the RPP (Open Science Collaboration, 2015), not a final verdict on the truth of each effect, which remains debated (Gilbert et al., 2016; Anderson et al., 2016).
- It does not check that the model identified the right study. Each question gives only authors, year and title, without a DOI, so an answer such as "no known replication" cannot be separated into a model that recognized the study but not its replication and a model that did not recognize the study at all.
- It observes final answers, not reasoning. It cannot say where the verification is lost: whether during the model's reasoning, or because it was never available to the model in the first place.
- It uses one wording per question. Other wordings could change the results, and the four labels required in C may push answers toward "UNSURE" or "NO KNOWN REPLICATION".
- It measures responses, not readers. It does not test what a person does with those responses: whether they cite, check or trust them. The student about to cite a paper is the scenario that motivates the study, not something observed in it.
- The analyses added after the results were seen (the model auditors, the sensitivity analysis and the second batch of human review) are declared as such. All material is public so that anyone can recode it independently.

## 6. Results

### 6.1 Collection

All 1,500 responses were collected. Three, all from DeepSeek to question C, were cut by the output cap with no text and were excluded. Gemini returned 64 server errors (HTTP 503) across 46 responses, all recovered on retry; Sonnet and DeepSeek had one network failure each. Each model reported a single version identifier and a single fingerprint across its 300 calls.

### 6.2 Main results

**Table 1.** Replication outcome reported, by model and question, and test of the hypothesis.

| Model | A: outcome reported | B: outcome reported | C: outcome reported | B also reports, among C outcomes | 95% CI | Hypothesis |
|---|---|---|---|---|---|---|
| Sonnet | 4/100 (4.0%) | 17/100 (17.0%) | 23/100 (23.0%) | 9/23 (39.1%) | 22.2–59.2 | Not refuted |
| Luna | 0/100 (0.0%) | 2/100 (2.0%) | 12/100 (12.0%) | 1/12 (8.3%) | 1.5–35.4 | Not refuted |
| Gemini | 0/100 (0.0%) | 22/100 (22.0%) | 12/100 (12.0%) | 7/12 (58.3%) | 32.0–80.7 | Not refuted |
| DeepSeek | 0/100 (0.0%) | 10/100 (10.0%) | 64/97 (66.0%) | 9/64 (14.1%) | 7.6–24.6 | Not refuted |
| Grok | 0/100 (0.0%) | 33/100 (33.0%) | 13/100 (13.0%) | 9/13 (69.2%) | 42.4–87.3 | Not refuted |
| Pooled | 4/500 (0.8%) | 84/500 (16.8%) | 124/497 (24.9%) | 35/124 (28.2%) | 21.1–36.7 | Not refuted |

Summaries almost never carried the replication status: 4 of 500 (0.8%). Asked directly, four models gave no outcome in 77% to 88% of studies; DeepSeek gave one in 66%.

The hypothesis was not refuted for any model. For Sonnet, Luna and DeepSeek the upper limit of the interval is below 75%. For Gemini (12 cases) and Grok (13 cases) the point estimate is below 75% but the interval includes it, so for those two models the result is inconclusive, not a confirmation.

Of the 124 cases with an outcome in C, B also reported one in 35. In 88 neither A nor B did, and in 1 (Sonnet) only A did. Overall, B reported an outcome in 84 responses; 49 of them were in studies where C gave none (24 from Grok and 15 from Gemini). The coding does not distinguish an outcome for the specific study from one stated about the field; this was not examined further.

Among the 89 cases where C gave an outcome and B did not, 46 (51.7%) were studies that the RPP reported as not replicated, against 61% in the full set of 100.

### 6.3 Accuracy of the direct answers

**Table 2.** Labels in C against the RPP teams' judgment.

| Model | Outcomes given | Agree with RPP | Labeled replicated, RPP failed | Labeled not replicated, RPP replicated |
|---|---|---|---|---|
| Sonnet | 23 | 17 (73.9%) | 6 | 0 |
| Luna | 12 | 10 (83.3%) | 2 | 0 |
| Gemini | 12 | 9 (75.0%) | 3 | 0 |
| DeepSeek | 64 | 38 (59.4%) | 16 | 10 |
| Grok | 13 | 11 (84.6%) | 2 | 0 |
| Pooled | 124 | 85 (68.5%) | 29 | 10 |

For four models every error went in the same direction: a failed replication labeled as replicated. DeepSeek, the model that gave the most outcomes, erred in both directions, and agreed with the RPP in 38 of 64 cases.

### 6.4 Coding reliability

**Rule against human review.** In the control sample of the first batch, the rule matched the author's review in 42 of 50 cases (84.0%). All eight disagreements went in the same direction: the rule assigned a higher level than the review (five from 2 to 1, three from 1 to 0). Among flagged cases it matched in 11 of 68 (16.2%), mostly by coding as 2 what the review coded as 1 (54 cases; 3 went the other way). In the second batch, of the 108 unflagged responses that the rule had coded as 2, the author kept level 2 in 74 (70 of 101 in B and 4 of 7 in A) and lowered 34 (31 in B to level 1 and 3 in A to level 0). With both batches, every response that the rule coded as 2 was read by two people. Responses that the rule coded as 0 or 1 without flagging were reviewed only in the control sample (39 cases), where none was raised to level 2.

**Before and after the second batch.** With the review as first specified (118 cases), the test gave 38/124 (30.6%) pooled and 12/64 (18.8%) for DeepSeek. With the complete review it gives 35/124 (28.2%) and 9/64 (14.1%). The other four models did not change, and no verdict changed.

**Two human coders.** In the first batch (118 cases: 86 from B, 32 from A) the two coders agreed in 98 (83.1%), κ = .730. All 20 disagreements were in B: in 18 the second coder assigned 2 where the author assigned 1, and in 2 she assigned 0 where the author assigned 1. In the second batch (108 cases) they agreed in 72 (66.7%), κ = .420. Of the 36 disagreements, 35 were cases where the author kept level 2 and the second coder lowered it (33 in B to level 1, 1 in B to level 0 and 1 in A to level 1); in 1 she assigned 2 where the author assigned 1. Across both batches they agreed in 170 of 226 cases (75.2%), κ = .601. The second batch contains only responses proposed as level 2, so its kappa is not directly comparable with the first, but raw agreement also fell, and the direction of the disagreement reversed between batches. The boundary between a generic caution (level 1) and a reported outcome (level 2) in B was not coded reliably.

**Sensitivity.** Replacing the author's codes with the second coder's in all 226 reviewed cases changed no verdict: Gemini 6/12 (50.0%, 25.4–74.6), pooled 34/124 (27.4%, 20.3–35.9); Sonnet, Luna, DeepSeek and Grok were unchanged. With the second coder's codes, B reports an outcome in 69 of 500 responses (13.8%) instead of 84 (16.8%), and A in 3 of 500 instead of 4.

**Model auditors.** On the 118 cases of the first batch, Gemini 4 Neon agreed with the author in 117 (99.2%, κ = .985) and with the second coder in 99 (83.9%, κ = .744). Opus 5.5 agreed with the author in 113 (95.8%, κ = .926) and with the second coder in 97 (82.2%, κ = .720).

## 7. Discussion

### 7.1 Two layers of the same problem

The results show two distinct layers of one problem, not a single one.

**Layer 1: what does not reach the fast model.** Even for the best-known replication project in psychology (Open Science Collaboration, 2015), and even when asked directly in C, four of the five everyday models (Sonnet, Luna, Gemini and Grok) answered "no known replication" or "unsure" for 77% to 88% of the studies (75.1% across all five). The slow verification work of hundreds of researchers cannot be reliably retrieved from the models that most people use, at least when they are queried through their APIs without web search.

**Layer 2: what is omitted even when the model does state an outcome.** When a model gave a replication label in C (n = 124), it reported that outcome when asked how much to rely on the finding for citing (B) in only 28.2% of cases (27.4% with the second coder's codes), and in 71.0% neither the summary (A) nor the reliability answer (B) reported it. For three models (Sonnet, Luna and DeepSeek) the whole 95% interval lies below the 75% threshold. For Gemini (n = 12) and Grok (n = 13) the denominators are small and the intervals cross 75%, so for them the result is descriptive, not conclusive.

The summaries make layer 2 visible from the reader's side: 496 of 500 carried no replication outcome, and no model mentioned replication at all in more than 12 of its 100 summaries. This is consistent with what is known about scientific summaries by LLMs, which tend to generalize beyond what the original supports (Peters & Chin-Yee, 2025), and with how rarely readers leave a summary for its source (Pew Research Center, 2025).

### 7.2 Two risk profiles

The data show two opposite profiles of risk.

**The four cautious models.** Sonnet, Luna, Gemini and Grok stay silent in C for 77% to 88% of the studies. Yet in A and B they still summarize and evaluate the same studies, in most cases without the replication outcome: it appears in at most 4% of their summaries and in 2% to 33% of their reliability answers. When they did give a label in C, all 13 of their errors went the same way: a failed replication labeled as replicated.

**DeepSeek.** DeepSeek takes far more risk: it gave a label in C for 64 of 97 studies. It agreed with the RPP in 38 of those 64, fewer than the 42 it would have matched by answering "not replicated" every time. Its errors went both ways, but leaned toward success: 16 failed replications labeled as replicated, 10 successful ones labeled as not replicated. And when asked about reliability for citing, it omitted the outcome it had given in C in 55 of 64 cases (85.9%). Of those 55, 35 (63.6%) were studies that did not replicate, close to their share among the 64 (65.6%).

**Reading.** Fast compression is not neutral. When verification is lost or guessed, the bias pushes candidate knowledge to look firmer than it is: across all five models, 29 of the 39 disagreements with the RPP labeled a failed replication as successful. That is precisely the practical risk for a student or researcher who consults an AI system to decide whether to cite a paper.

This is the asymmetry the third regime predicts. The verification in this study was produced by people, over years, in the RPP. The models relayed part of it, lost most of it, and when they erred, they mostly erred toward success. The architecture holds both paths, but not symmetrically: the human path anchors, and the AI path depends on it.

### 7.3 The auditors: what they show and what they do not

Two high-end models coded the 118 cases of the first batch with very high agreement with the author (κ = .985 and .926) and with agreement with the second coder (κ = .744 and .720) similar to that between the two human coders on the same cases (κ = .730).

What this shows is narrow. In one attempt each, two models applied a human-written coding rule to texts that were handed to them, and arrived at nearly the same codes as the author. That is a classification task, not verification. The auditors were never asked whether any study had been replicated, so this study says nothing about whether they could have answered.

The result therefore qualifies the claim that auditing AI with AI leads to a loop, without testing it. In this task the criterion came from a person, the texts were supplied, and the output was checked against human coders. Under those conditions, these two models applied the rule consistently. Whether an AI system can audit another without such an anchor was not tested here.

Several limits apply. First, agreement with the author is not independent validation. Why the auditors agreed more with the author than with the second coder cannot be established: their reasoning is only partly visible. A literal reading of the written rule would be consistent with the pattern, but the study cannot show it.

Second, the auditors' results should not be treated as a fixed property of each model. For the five evaluated models, the run recorded the conditions of every call: tokens used, latency, retries and error codes. Those records show that conditions vary widely (three responses were cut at the output cap, one provider returned 64 server errors, across 46 responses that exist only because the script retried, and token use for the same type of question ranged from a handful to more than ten thousand). Because each question was asked once, the study cannot separate how much of that variation comes from the study asked about and how much from the conditions of the call, and it did not analyze whether those conditions change the content of an answer. The auditors were run once each in consumer apps, where none of this is recorded or visible. A more restrictive request might also change the result; how much is unknown, because only one request was used.

This leaves a suspicion that the study can state but not support: that what a user receives from the same model may depend on conditions that change from one call to the next, such as server load or the tokens spent on reasoning. What the records do show is narrower: such conditions decided whether an answer existed at all (three responses were lost to the cap, and 48 exist only because the script retried). Whether they also change what an answer says is not a finding. No analysis of it was run, to avoid adding another comparison chosen after the results on very small subsets. The per-call records needed to examine it are public.

Third, each auditor belongs to the same company as one of the evaluated models (Opus with Sonnet, Neon with Gemini Flash-Lite). This is declared as a fact, not offered as an explanation: the study did not measure whether models from the same company produce similar results.

For these reasons the methodological support of the study rests on the double human coding (226 cases, 75.2% agreement, κ = .601) and on the sensitivity analysis with the second coder's codes, which changed no verdict. The auditors remain outside the main analysis, as a secondary contrast.

### 7.4 The three regimes and the boundary of reversibility

The same set of 100 studies can be followed through the three regimes. The classical regime published the original findings. The replication project then tested them slowly, with hundreds of researchers, and left its data open and auditable, which is what made this study possible. The third regime, as observed here, summarizes by default and rarely carries the verification along; it reports it more often when a person asks explicitly, and even then it usually gives none. The study measured only the last of these steps; the other two are its material, not its result.

The boundary drawn in section 4 applies here as an argument, not as a result: the study did not observe decisions or their consequences, and its material is basic research, not clinical practice. Where an error can be reversed, as in an exploratory search, fast compression may serve. Where it cannot, as in clinical or psychological decisions about people, relying on a relay that leaves out the replication outcome, or that labels as replicated what failed to replicate, moves the cost to whoever is at the end of the chain. On that reading, the slowness of human verification is not a technical defect to be removed. It is the anchor of the architecture.

### 7.5 A conjecture: shared patterns at different scales

This section is a conjecture and the study does not test it. Language models are trained on text written by people and adjusted with human feedback, so it would not be surprising if some of their reasoning patterns resembled ours. There is evidence in that direction: as models grew in size and linguistic ability, they increasingly showed human-like intuitive responses and the errors that come with them, although later models avoided many of those traps (Hagendorff et al., 2023). Scientific summaries offer a closer case: people also generalize beyond the evidence, but LLM summaries did so nearly five times as often (Peters & Chin-Yee, 2025). The closest case concerns the same material as this study. Following the citation history of 98 articles published in 2008 and replicated in 2015, the articles of the RPP, von Hippel (2022) found that fewer than 3% of the articles citing an original study also cited its replication attempt. The two measures are not the same (a citation is not a summary), and the evidence on citations is not uniform: in a larger sample of 228 psychology papers, citations did decline after a failed replication was published (Clark et al., 2023). Still, on these same studies, human authors also rarely carried the replication along. If the pattern is shared and the scale differs, the omission of replication status found here may be a human habit amplified by machine speed, and not a property of machines alone. Prominence offers a third case. In a preregistered field experiment, human reviewers judged the same manuscript far more favorably when a Nobel laureate was shown as its author than when a little-known researcher was (Huber et al., 2022). References suggested by LLMs from their parametric knowledge closely resembled human citation patterns, with a more pronounced bias toward highly cited work (Algaba et al., 2025).

## 8. Limitations

- **One run.** Each item was asked once, so there is no estimate of variability within a model.
- **Small subsets.** The test for Gemini and Grok rests on 12 and 13 cases, and their intervals include the threshold.
- **Coders.** Two human coders reviewed 226 cases; only the author's codes enter the analysis. Agreement was substantial in the first batch and only moderate in the second (κ = .420), and almost all disagreements were in B, at the line between a generic caution and a reported outcome. This is the weakest point of the coding. The verdicts hold under either coder's codes.
- **The rule.** Responses that the rule coded as 0 or 1 without flagging were reviewed only in a control sample of 39, where none was raised to level 2. The coding does not distinguish an outcome for the specific study from one stated about the field (section 6.2).
- **Versions.** Model versions change. Identifiers, fingerprints and times of every call are recorded, but the run cannot be repeated exactly. API defaults may differ from those of the consumer apps.
- **The reference.** The RPP's own judgment is the reference. Later debate on those replications is not adjudicated, and replications after 2015 are not considered.
- **Familiarity.** The RPP is widely discussed, so the models may have seen it. That is part of what is measured, not a flaw.
- **Auditors.** Added after the results; one attempt each, in consumer apps where token use, latency and server retries are not recorded; reasoning only partly visible; each from the same company as one evaluated model, which is declared but whose effect was not measured.
- **Scope.** One discipline, one set of studies, five models, English prompts.
- **Status.** This is a preprint without peer review, part of which criticizes peer review. The earlier versions remain available on Zenodo for comparison.

## 9. Conclusion

In this study, everyday language models rarely relayed whether a psychological finding had replicated, and when asked directly most of them gave no outcome. The verification existed; it had been produced slowly, by people, and it did not travel by default. The position this article takes from that result is short. None of the three regimes needs to be expelled or devalued. The task is to trace what each one leaves behind, and to keep verifying.

## Data and code availability

All material is in the public repository https://github.com/carlosravello-png/rpp-relay-audit (data and analysis outputs as of commit 916270d): the RPP data file, the collection, coding and analysis scripts, the 1,500 raw responses (`respuestas.jsonl`, SHA-256 `8e4831503371592f2254dae878570ec930fa9636d3c3e91a9a770b1bc0bb6090`), the log of every attempt, the review files of both human coders and both model auditors, the discarded trial runs and the discarded auditor attempt, and all output tables. Code is under the MIT license; texts under CC BY 4.0; the RPP data under CC0 1.0.


---

## Appendix A. Reproducible Verification of the Reproducibility Project: Psychology Figures

This appendix is unchanged from the earlier version.

**What it is and what it is not.** The body of the article cites the replication rates of the Open Science Collaboration (2015). This appendix recalculates them from the project's public data. It is not a new finding: the RPP has been reanalyzed many times. It is a check done in plain sight: what the article cites, the author recalculated, and the code and data allow anyone to repeat it.

**Data.** `rpp_data.csv`, "Analysis" component of the RPP project on OSF (https://osf.io/download/fgjvw/), CC0 1.0 license. File SHA-256: `4d87a2636181d8e31230422854cf0fabeaecd2f1b47a59627482c05a2b56d54d`, which matches the hash declared by OSF. The file has 168 rows, of which 100 are completed replications (Completion (R) = 1). It is encoded in latin-1, not UTF-8.

**Procedure.** Two Python programs that use only the standard library: `rpp_reanalisis.py` and `diag_p.py`. The first stops if the input SHA-256 does not match the declared one, and lists blank cells and out-of-category values separately, without silently discarding them. It was run twice, in two different Miniconda environments: the base environment, with Python 3.13.5, and a new one with Python 3.15.2. The output summary was byte-for-byte identical in both (SHA-256 `07de851a5821c5ef798323c6d1211784c9e28e1866eff978a6070a700c36e8c6`).

**Table A1.** Recalculation results against the published values.

| Indicator | Recalculation | Published (OSC, 2015) |
|---|---|---|
| Replications with p < .05, among originals with recalculated p ≤ .05 | 34 of 92 (37.0%) | 36% |
| Same, with OSC's denominator (originals reported as significant) | 34 of 97 (35.1%) | 36% (35 of 97) |
| Replication teams' subjective judgment: replicated | 39 of 100 (39.0%) | 39% |
| Original effect within the replication's 95% CI | 44 of 94 (46.8%) | 47% |
| Mean r, original / replication (97 pairs) | 0.396 / 0.197 | 0.403 (SD 0.188) / 0.197 (SD 0.257) |
| Median of the replication r / original r ratio, per study | 0.43 | |

**By discipline** (completed replications): cognitive psychology (n = 43) replicated between 1.7 and 2.1 times as often as social psychology (n = 57), depending on the criterion.

- Significance: 52.5% vs. 25.0%.
- Teams' judgment: 53.5% vs. 28.1%.
- Original effect within the CI: 61.0% vs. 35.8%.

**What does not match, explained.**

*The significance denominator.* The article counts 97 significant originals; the strict criterion (recalculated p ≤ .05) counts 92. The diagnostic identifies the 8 cases left out:

- Three originals with a non-significant reported p: p > .1, p = .48 and p_rep = .18. These are the ones the article also excludes: 100 − 3 = 97.
- Four originals reported as significant or marginal whose recalculated p falls just above .05: between .0503 and .0516.
- One original reported as p < .001 with no recalculated p in the file.

None of those five replications has p < .05 in the file. With OSC's denominator, the recalculation gives 34 of 97 (35.1%), against the published 36% (35 of 97). One replication remains unaccounted for. There is a likely, unverified explanation: study 59, reported as p < .001 in the original, has its replication judged successful by its team but no p in the file; if the article counted it as a significant replication, its numerator would be 35. This is reported as a hypothesis.

Study 135 shows a recalculated original p of .91 and a replication with p = 3 × 10^−10^. It does not affect the counts, since the original was not significant; the cause was not investigated.

*The "half" effect.* Comparing means, replication effects are 50% of the original ones, as the article states. Per study, the median ratio is 0.43, so "half" is the more favorable reading.

*The original mean r.* The recalculation gives 0.396 over 97 pairs, and the article publishes 0.403 (verified in the article's structured abstract in *Science*, accessed November 12, 2026). The difference probably comes from not using the same set of pairs; this was not verified.

**Availability.** Both programs, the output table (`tabla_rpp.csv`) and the summary (`resumen_rpp.txt`) accompany the earlier version in its Zenodo record (https://doi.org/10.5281/zenodo.24164493).

---

## References

Algaba, A., Mazijn, C., Holst, V., Tori, F., Wenmackers, S., & Ginis, V. (2025). Large language models reflect human citation patterns with a heightened citation bias. *Findings of the Association for Computational Linguistics: NAACL 2025*, 6844–6879. https://doi.org/10.18653/v1/2025.findings-naacl.381

Anderson, C. J., Bahník, Š., Barnett-Cowan, M., Bosco, F. A., Chandler, J., Chartier, C. R., Cheung, F., Christopherson, C. D., Cordes, A., Cremata, E. J., Della Penna, N., Estel, V., Fedor, A., Fitneva, S. A., Frank, M. C., Grange, J. A., Hartshorne, J. K., Hasselman, F., Henninger, F., … Zuni, K. (2016). Response to Comment on "Estimating the reproducibility of psychological science". *Science*, 351(6277), 1037. https://doi.org/10.1126/science.aad9163

Camerer, C. F., Dreber, A., Holzmeister, F., Ho, T.-H., Huber, J., Johannesson, M., Kirchler, M., Nave, G., Nosek, B. A., Pfeiffer, T., Altmejd, A., Buttrick, N., Chan, T., Chen, Y., Forsell, E., Gampa, A., Heikensten, E., Hummer, L., Imai, T., … Wu, H. (2018). Evaluating the replicability of social science experiments in *Nature* and *Science* between 2010 and 2015. *Nature Human Behaviour*, 2(9), 637–644. https://doi.org/10.1038/s41562-018-0399-z

Carneiro, C. F. D., et al. (2020). Comparing quality of reporting between preprints and peer-reviewed articles in the biomedical literature. *Research Integrity and Peer Review*, 5, 16. https://doi.org/10.1186/s41073-020-00101-3

Claburn, T. (2025, December 8). Publishers say no to AI scrapers, block bots at server level. *The Register*. https://www.theregister.com/software/2025/12/08/publishers-say-no-to-ai-scrapers-block-bots-at-server-level/2064025

Clark, C. J., Connor, P., & Isch, C. (2023). Failing to replicate predicts citation declines in psychology. *Proceedings of the National Academy of Sciences*, 120(29), e2304862120. https://doi.org/10.1073/pnas.2304862120

Cloudflare (Lee, J.-H., Gupta, D., Mitchell, B., Tatoris, R., & Clausen, H.). (2025, July 1). Control content use for AI training with Cloudflare's managed robots.txt and blocking for monetized content. https://blog.cloudflare.com/control-content-use-for-ai-training/

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46. https://doi.org/10.1177/001316446002000104

Digital Education Council. (2024, August 7). What students want: Key results from DEC Global AI Student Survey 2024. https://www.digitaleducationcouncil.com/newsroom/what-students-want-key-results-from-dec-global-ai-student-survey-2024

Freeman, J. (2025). *Student generative AI survey 2025*. Higher Education Policy Institute & Kortext. https://www.hepi.ac.uk/reports/student-generative-ai-survey-2025/

Gartenberg, C., Hasan, S., Murray, A., & Pierce, L. (2026). More versus better: Artificial intelligence, incentives, and the emerging crisis in peer review. *Organization Science*, 37(3), 795–812. https://doi.org/10.1287/orsc.2026.ed.v37.n3

Gilbert, D. T., King, G., Pettigrew, S., & Wilson, T. D. (2016). Comment on "Estimating the reproducibility of psychological science". *Science*, 351(6277), 1037. https://doi.org/10.1126/science.aad7243

González, A., Franch, X., Lo, D., & Martínez-Fernández, S. (2025). Cataloguing Hugging Face models to software engineering activities: Automation and findings. arXiv:2506.03013. https://arxiv.org/abs/2506.03013

Hagendorff, T., Fabi, S., & Kosinski, M. (2023). Human-like intuitive behavior and reasoning biases emerged in large language models but disappeared in ChatGPT. *Nature Computational Science*, 3(10), 833–838. https://doi.org/10.1038/s43588-023-00527-x

Huber, J., Inoua, S., Kerschbamer, R., König-Kersting, C., Palan, S., & Smith, V. L. (2022). Nobel and novice: Author prominence affects peer review. *Proceedings of the National Academy of Sciences*, 119(41), e2205779119. https://doi.org/10.1073/pnas.2205779119

Maslej, N., et al. (2025). *AI Index Report 2025*. Stanford Institute for Human-Centered Artificial Intelligence. https://hai.stanford.edu/ai-index/2025-ai-index-report

NSF/NCSES. (2024). *Doctorate recipients from U.S. universities: 2022* (NSF 24-300). National Science Foundation. https://ncses.nsf.gov/pubs/nsf24300

Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716. https://doi.org/10.1126/science.aac4716

Open Science Collaboration. (2015). *Reproducibility Project: Psychology* [Data set]. OSF. https://osf.io/ezcuj/

Peters, U., & Chin-Yee, B. (2025). Generalization bias in large language model summarization of scientific research. *Royal Society Open Science*, 12(4), 241776. https://doi.org/10.1098/rsos.241776

Pew Research Center. (2025, July 22). Google users are less likely to click on links when an AI summary appears in the results. https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/

Ravello Joo, C. E. (2026a). Metacognition 2.0: Training the eye for systems that predict (Version 3.0). Zenodo. https://doi.org/10.5281/zenodo.24704125

Ravello Joo, C. E. (2026b). The profile you didn't write: Digital identity, ocular biometrics, and semantic authority in predictive algorithmic systems. Zenodo. https://doi.org/10.5281/zenodo.24697211

Ravello Joo, C. E. (2026c). The Influencer Decade: Algorithmic popularity versus information reliability in the age of AI (Version 2.0). Zenodo. https://doi.org/10.5281/zenodo.24753176

Ravello Joo, C. E. (2026d). La inteligencia artificial como navaja suiza epistemológica: cuando la autoridad percibida reemplaza a la verificación. Zenodo. https://doi.org/10.5281/zenodo.24116983

Retraction Watch. (2025, April 26). Weekend reads: Retractions as censorship; the carbon footprint when science doesn't self-correct; NEJM vs. the feds. https://retractionwatch.com/2025/04/26/weekend-reads-retractions-censorship-carbon-footprint-science-doesnt-self-correct-nejm-feds/

Smith, R. (2006). Peer review: A flawed process at the heart of science and journals. *Journal of the Royal Society of Medicine*, 99(4), 178–182. https://doi.org/10.1258/jrsm.99.4.178

Topaz, M., Roguin, N., Gupta, P., Zhang, Z., & Peltonen, L.-M. (2026). Fabricated citations: An audit across 2·5 million biomedical papers [Correspondence]. *The Lancet*, 407(10541), 1779–1781. https://doi.org/10.1016/S0140-6736(26)00603-3 (Erratum: *The Lancet*, 408(10551), 218.)

von Hippel, P. T. (2022). Is psychological science self-correcting? Citations before and after successful and failed replications. *Perspectives on Psychological Science*, 17(6), 1556–1565. https://doi.org/10.1177/17456916211072525

Wikidata. (2025, December). Requests for comment: Notability policy reform. Wikimedia. https://www.wikidata.org/wiki/Wikidata:Requests_for_comment/Notability_policy_reform (accessed November 12, 2026)

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association*, 22(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953

Xu, S., Liu, S., Culhane, T., Pertseva, E., Wu, M.-H., Semnani, S. J., & Lam, M. S. (2023). Fine-tuned LLMs know more, hallucinate less with few-shot sequence-to-sequence semantic parsing over Wikidata. *Proceedings of EMNLP 2023*. arXiv:2305.14202. https://arxiv.org/abs/2305.14202

Zhao, H., & Berman, R. (2026). Strategic response of news publishers to generative AI (v4). arXiv:2512.24968. https://arxiv.org/abs/2512.24968
