# gen_plan_experiment_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_plan`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_plan_experiment_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-18 21:16:46 UTC

````
<hypothesis>
kind: hypothesis
title: Information-weighted dependency distance varies less than raw distance
hypothesis: >-
  The information-weighted dependency distance (IWDD) — defined as the sum over all dependency arcs of (linear distance ×
  surprisal of the dependent given the head) — is more constant across languages than raw dependency distance. Morphologically
  rich languages tolerate longer raw dependency distances because case marking and agreement reduce the surprisal (information
  content) of each arc, keeping the information-weighted cost approximately constant. The cross-linguistic divergence in raw
  dependency-distance minimisation is therefore explained by differences in morphological information encoding, not by a failure
  of the efficiency principle.
motivation: >-
  Dependency-distance minimisation (DLM) is a well-established cross-linguistic universal, but prior work reports weaker DLM
  in morphologically rich languages. Existing explanations appeal to trade-offs between memory and prediction or to the compensation
  hypothesis, but lack a precise information-theoretic account. This hypothesis provides a unified explanation: the 'true'
  processing cost of a dependency structure is the information-weighted distance, not the raw distance. If correct, it resolves
  the apparent typological variation in DLM and offers a more fundamental metric for cross-linguistic syntactic efficiency.
  It also connects syntactic typology to information theory in a new way, with implications for theories of language evolution
  and processing.
assumptions:
- >-
  Processing cost of a dependency arc is proportional to the product of its linear distance and the surprisal (information
  content) of the dependent given the head.
- >-
  Morphological marking (case, agreement, inflection) reduces the surprisal of the dependency relation by providing redundant
  cues to grammatical function.
- >-
  Universal Dependencies treebanks provide a sufficiently comparable annotation scheme across languages to estimate arc-level
  surprisal using language models.
- >-
  Language models trained on each language can approximate the human processing cost (surprisal) of each word given its head.
investigation_approach: >-
  1. Compute raw mean dependency distance for each UD treebank (projective trees only, punctuation removed). 2. For each dependency
  arc (head → dependent), compute surprisal = -log P(dependent | head) using a medium-sized language model for that language
  (e.g., multilingual BERT or XLM-R, or monolingual models where available). 3. Compute IWDD = mean over arcs of (linear_distance
  × surprisal). 4. Quantify morphological richness of each language using established metrics (e.g., per-token morpheme count,
  case marking index from WALS). 5. Test: (a) Is raw DD negatively correlated with morphological richness? (b) Is IWDD less
  correlated with morphological richness than raw DD? (c) Does IWDD show less cross-linguistic variance than raw DD? 6. Control
  for confounds: sentence length, genre, treebank size, dependency annotation scheme.
success_criteria: >-
  The hypothesis is confirmed if: (1) Raw dependency distance is significantly negatively correlated with morphological richness
  across UD treebanks (replication of prior work). (2) IWDD shows a significantly weaker correlation with morphological richness
  than raw DD (Steiger's Z test for comparing dependent correlations). (3) The coefficient of variation (CV) of IWDD across
  languages is significantly lower than the CV of raw DD. The hypothesis is disconfirmed if IWDD shows equal or greater cross-linguistic
  variation than raw DD, or if IWDD does not reduce the correlation with morphological richness.
related_works:
- >-
  Futrell (2017) 'Memory and Locality in Natural Language' — Shows morphological richness reduces pressure for DLM and proposes
  information locality as a unifying principle. Our hypothesis differs by proposing a specific, computable metric (IWDD) that
  weights each arc by its surprisal, providing a quantitative test of the information locality principle applied to dependency
  arcs.
- >-
  Yu, Falenska & Kuhn (2019) 'Dependency Length Minimization vs. Word Order Constraints: An Empirical Study on 55 Treebanks'
  — Establishes DLM across 55 UD treebanks and examines word order constraints. Our work differs by introducing information-weighting
  of arcs rather than treating all arcs equally, and by providing a specific information-theoretic explanation for the morphological
  typology effect.
- >-
  Dyer (2023) 'Revisiting Dependency Length and Intervener Complexity Minimisation on a Parallel Corpus in 35 Languages' —
  Replicates DLM and finds verb-final languages show less DLM. Our hypothesis offers a specific explanation: verb-final languages
  often have rich case systems, which reduce arc surprisal and thus allow longer distances under IWDD.
- >-
  Hahn, Degen & Futrell (2021) 'Modeling word and morpheme order in natural language as an optimal tradeoff of memory and
  surprisal' — Derives memory-surprisal tradeoff from information theory. Our hypothesis applies this insight specifically
  to dependency arcs, proposing that each arc's cost is distance × surprisal, and that morphological marking reduces the surprisal
  term.
inspiration: >-
  The hypothesis draws from three sources: (1) Information theory — the idea that communication cost is proportional to both
  distance and uncertainty (mutual information/surprisal), analogous to rate-distortion theory in signal processing. (2) Psycholinguistic
  theory — surprisal theory (Hale 2001, Levy 2008) which models processing cost as information-theoretic surprise. (3) The
  compensation hypothesis from linguistic typology — the idea that languages trade off morphological complexity against syntactic
  freedom. The novel synthesis is to apply information-weighting directly to dependency arcs, creating a new metric that unifies
  these perspectives.
terms:
- term: Dependency distance
  definition: >-
    The linear (word-level) gap between a head word and its dependent in a dependency tree. For example, in 'the cat sat',
    if 'sat' is the head and 'cat' is its dependent with distance 2 (the-cat-sat), the dependency distance is 2.
- term: Information-weighted dependency distance (IWDD)
  definition: >-
    A proposed metric where each dependency arc contributes (linear_distance × surprisal_of_dependent_given_head) to the total
    cost. This reflects the idea that long dependencies are less costly when the dependent is highly predictable from the
    head.
- term: Surprisal
  definition: >-
    In information theory, the negative log probability of a word given its context: -log P(word | context). Higher surprisal
    means the word was more unexpected, which is assumed to incur higher processing cost.
- term: Morphological richness
  definition: >-
    The degree to which a language encodes grammatical information (tense, case, agreement, etc.) within word forms through
    inflectional morphology, as opposed to using separate function words or word order. Measured by metrics such as morphemes
    per word or presence of case marking systems.
- term: Universal Dependencies (UD)
  definition: >-
    A cross-linguistically consistent framework for dependency treebank annotation, providing comparable syntactic dependency
    structures across many languages. Used as the primary data source for cross-linguistic quantitative syntax research.
summary: >-
  Morphologically rich languages appear to violate dependency-distance minimisation, but this is explained by information
  theory: morphological cues reduce the surprisal (information content) of each dependency arc, so the true information-weighted
  distance remains constant across languages. A new metric, IWDD, is proposed to test this.
</hypothesis>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for the methods, proper baselines, and evaluation this field demands.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: experiment_iter1_dir3
type: experiment
objective: >-
  Compute raw dependency distances and pilot IWDD computation on a subset of treebanks to validate the methodology
approach: >-
  Implement: (1) Raw mean dependency distance computation for each sentence in the UD treebanks (linear distance = |head_position
  - dependent_position|). (2) Pilot surprisal computation: for each dependency arc, compute surprisal = -log P(dependent |
  head) using a multilingual model (XLM-R or mBERT). Method: extract the probability of the dependent token given the head
  token's representation. (3) Compute IWDD = mean over arcs of (linear_distance * surprisal). (4) Output preliminary correlation
  analysis between raw DD and language morphological typology. Use mini dataset (3-5 languages) to validate approach before
  scaling.
depends_on: []
</artifact_direction>



<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results
</artifact_executor_scope>

<artifact_planning_rules>
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for experiment artifacts:
  - gpu: 1x NVIDIA RTX A4500, 20GB VRAM, 7 vCPUs, 29GB RAM — ML training, CUDA, large models (fallback: GPUs cheap→expensive: 2000 Ada → A4000 → 4000 Ada → L4 → 4090 → 5090)
  - cpu_heavy: 4 vCPUs, 32GB RAM — large datasets, memory-intensive processing (fallback: CPUs cheap→expensive, then GPU hosts cheap→expensive (all ≥32GB RAM))

Set runpod_compute_profile to one of these exact tier names.
</compute_profiles>
GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "description": "Plan for an EXPERIMENT artifact.",
  "properties": {
    "title": {
      "description": "Plan title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters).",
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Brief summary",
      "title": "Summary",
      "type": "string"
    },
    "runpod_compute_profile": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": "cpu_light",
      "description": "Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu', 'cpu_heavy', 'cpu_light'). Only used in RunPod mode.",
      "title": "Runpod Compute Profile"
    },
    "implementation_pseudocode": {
      "description": "High-level pseudocode for the experiment implementation",
      "title": "Implementation Pseudocode",
      "type": "string"
    },
    "fallback_plan": {
      "description": "What to do if the primary approach fails - alternative methods, simplified versions",
      "title": "Fallback Plan",
      "type": "string"
    },
    "testing_plan": {
      "description": "How to validate the experiment works: start with small/fast tests, look for confirmation signals before running full-scale experiments",
      "title": "Testing Plan",
      "type": "string"
    }
  },
  "required": [
    "title",
    "implementation_pseudocode",
    "fallback_plan",
    "testing_plan"
  ],
  "title": "ExperimentPlan",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_1/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-18 21:16:46 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [3] SKILL-INPUT — aii-handbook-auto-computational-linguistics · 2026-08-18 21:16:56 UTC

The agent loaded the **aii-handbook-auto-computational-linguistics** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

```
---
name: aii-handbook-auto-computational-linguistics
description: "Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering). ALWAYS read before ANY computational-linguistics research work — ideation/novelty assessment, study planning, experiment/eval design, write-up, or review; do NOT do any of these from priors alone (the field's measurement norms were overturned through 2025-2026 and several obvious-looking directions are saturated). Triggers: computational linguistics, ACL/EMNLP/NAACL/EACL/TACL/CoNLL/ARR, linguistic structure in language models, grammaticality, minimal pairs, BLiMP, syntax/morphology/semantics of LMs, psycholinguistics, surprisal, reading times, annotation and annotator disagreement, human label variation, corpora, low-resource and multilingual NLP, dialects and language varieties, benchmark validity, LLM-as-judge, transformer expressivity. NOT for: building or fine-tuning models, prompt engineering, retrieval/agent architecture, speech signal processing, or information retrieval with no linguistic question."
---

<!-- GENERATED by amg-handbook-forge — DRAFT for expert review. v2 (second-pass draft;
     v1 superseded — search-first directive promoted to Overview, density 247->229). generated: 2026-07-27 · next_check:
     2026-10-27 (volatile.md half-life ≈ 3 months). ✓x=exec · [Sn]=cited · ⚠️=candidate.
     Row fails → `STALE: <what>` in place. -->

# Computational linguistics — field handbook

## Overview

Scope: computational linguistics as a SCIENCE of language — what models reveal about language and
about human language processing, and how such claims are measured. NLP engineering (training,
prompting, retrieval, agents) is out of scope. The star is the SUBSTRATE below: a dated,
source-anchored map with an explicit do-not-redo list. The only IDEATION lens is open questions;
a thin execution floor follows it.

**How to use this map.** It is a STARTING POINT, not a substitute for looking. Its crowded
list is necessarily incomplete and its frontier is dated; map-silence means *not-yet-checked*,
never *open*. Before committing to any direction, run your own fresh, dated saturation search
on that specific direction and confirm it is actually unoccupied. Treat the sections below as
material to reason against — the questions especially — rather than as conclusions to accept.

## Organizing principles (how the field reasons)

- **The measurement instrument is itself under audit.** A 445-benchmark, 29-reviewer systematic review found "patterns
  related to the measured phenomena, tasks, and scoring metrics which undermine the validity of the
  resulting claims" [S2] — a capability claim is judged on its construct, not just its number.
- **Output is not competence.** "LLMs' metalinguistic judgments are inferior to quantities directly
  derived from representations" [S3]; grammaticality separates in hidden states where string
  probability does not [S12].
- **A negative result about a model is a claim about your probe:** "negative results relying on
  metalinguistic prompts cannot be taken as conclusive evidence that an LLM lacks a particular
  linguistic generalization" [S3].
- **Disagreement is data.** Human label variation "reflects the diversity of human perspectives
  rather than mere error"; collapsing it manufactures "artificial consensus" [S7].
- **Explanatory status is graded, and the grades are named.** LLMs supply "how-possibly
  explanations (HPEs)" about acquisition and competence, while "current LLMs do not yet satisfy"
  the requirements for how-actually explanations [S4].
- **Theory bounds the empirics** — expressivity results explain "why current transformer
  architectures struggle to implement exact discrete algorithms" [S24] — but they are
  assumption-relative by construction [S11].

## Frontier (recency-weighted)

**Measurement & construct validity** *(weight-capped — the loudest thread)*

- A systematic review of 445 LLM benchmarks by 29 expert reviewers found validity-undermining
  patterns across measured phenomena, tasks and scoring metrics [S2] (NeurIPS 2025).
- The JUDGe 2026 workshop frames judge validity as a systems property: "Evaluation validity is not a property of
  a judge in isolation" [S25] (2026). Peer-reviewed baseline beneath it: reliability varies by
  property, judge expertise, and whether text is human- or model-generated [S21] (ACL 2025).
- Contamination has its own position paper, which sets out to "highlight the wide prevalence of
  benchmark dataset contamination and outline the properties of contamination-resistant datasets"
  [S14] (ICML 2026 Position Track).

**What LMs represent vs what they output**

- A grammaticality probe "outperforms LM probability-based grammaticality judgments" — yet
  on semantic plausibility "the probe however performs worse than string probability" [S12] (2026-05).
- ACL 2026's Best Paper found a directional semantic failure: a "pervasive Teleological Bias" where
  models "hallucinate completion for goal-oriented events, even overriding explicit textual
  cancellation"; prompting interventions "partially reduce this bias but trigger a calibration
  crisis" [S8] (2026).

**Cognitive modelling and the scale paradox**

- Surprisal's fit to reading times peaks near two billion training tokens, after which perplexity
  gains produce "poorer fits to human reading times" [S16] (Findings of EMNLP 2023).
- Not an artifact of latency measures — the inverse relation "still obtains" on two fMRI datasets
  across 17 LMs [S17] (EACL 2026).
- The predictor is unstable: early-layer representations beat surprisal on early-pass eye movements,
  and "the best-performing predictor varies strongly depending on the language and eye-tracking
  measure" [S23] (ACL 2026).

**The resource map and language varieties**

- Catalogue counts mislead: 59% of the surveyed languages score zero catalogued-dataset density, yet literature mining shows active dataset production for many [S5] (2026-05).
- The dominant multilingual benchmark is criticized at protocol level — many translations "fall below
  the claimed 90% quality standard", and "copying named entities, can yield non-trivial BLEU
  scores" [S13] (EMNLP 2025).

**Annotation, disagreement, pluralism**

- The perspectivist turn has its own survey, mapping "a shift from consensus learning toward
  explicitly modeling disagreement, and toward capturing structured relationships among
  annotators" [S6] (2026-01).

**Meta-science of the field**

- Submission volume outran reviewing capacity — 17,087 submissions against 1,424 area chairs,
  with the community weighing "options for limiting submissions for the first time in ACL's
  history" [S1] (2026-05) — yet measured review quality shows "no consistent decline in median
  review quality across venues and years" [S22] (2026-01). ACL 2026's special theme was model
  explainability [S10].

## Recent (~1–2 yr, compressed) · Durable core

- Durable and still load-bearing: surprisal theory as the LM-to-processing-cost bridge [S16];
  minimal-pair evaluation as the standard syntactic instrument [S12]; direct probability
  measurement as the stronger read-out of linguistic knowledge [S3]; the child-learning data
  bound — "less than 100 million words" — with curriculum learning, heavily attempted,
  "largely unsuccessful" [S18].
- The three standing stances on LLMs and linguistic theory [S4]: **insulationism** (LLMs are
  irrelevant to human language), **eliminativism** (they can replace traditional linguistic
  theories), **conciliationism** (they are useful tools for linguistic research).

## ⛔ Already crowded — go ELSEWHERE (do-not-redo)

The blank space is NOT in these lanes; each is saturated through H1-2026:

- **Creating another multilingual / low-resource benchmark.** Dense and institutionalized: the
  FLORES+ family plus its published protocol critique [S13], variety-level suites [S19], and
  and a 232-paper survey of the multilingual/edge pipeline [S20].
- **Benchmark-contamination detection.** Saturated; the prevalence of contamination and the
  properties of resistant datasets are already laid out in a peer-reviewed position paper [S14].
- **LLM-as-judge meta-evaluation and bias catalogues.** A 20-dataset / 11-model peer-reviewed study
  [S21] plus a dedicated 2026 workshop [S25] own this.
- **Minimal-pair grammaticality evaluation and its representation-level follow-up.** Models already
  "discriminate well between grammatical and ungrammatical sentences in tightly controlled minimal
  pairs", and the probe-vs-probability comparison is published [S12].
- **Human label variation / perspectivist modelling.** Mapped end-to-end by its own survey [S6] and
  already escalated into post-training [S7].
- **Computational morphology and low-resource dependency parsing.** Both have their own survey and
  a 2026 cross-architecture evaluation [S29] [S30].
- **Computational sociolinguistics / dialect NLP.** Mapped by its own survey [S27], with a
  variety-level benchmark already published [S19].
- **Sign-language processing tooling and reproducibility.** The ad-hoc-code problem and a framework
  answer to it are published [S28].
- **Language-documentation annotation tooling.** 98 tools already surveyed against documentary
  requirements [S26].
- **Coreference and discourse resolution.** A shared-task series in its fifth edition, with a 2026
  benchmark wave alongside it [S31].
- **Diachronic / lexical semantic change.** Mature enough that its canonical benchmark is itself
  under published critique, with a dedicated workshop series [S32].
- **Surprisal-vs-reading-time psychometrics.** The inverse-scaling result, its tipping point, its
  fMRI generalization, and its layerwise refinement are all published [S16] [S17] [S23].

> **Standing directive — this list is necessarily INCOMPLETE.** Map-silence means *not-yet-checked*,
> NOT *open*. Before committing to any direction this map does not explicitly flag as crowded, run a
> fresh, dated saturation search and confirm the space is actually unoccupied. (Measured in this forge's own
> A/B runs: a live-searching baseline beats a static handbook precisely on the crowded lanes a map omits.)

## Open questions the field hasn't answered

*(the whole lens — the reader answers in their own way)*

1. Prompted output underestimates linguistic knowledge [S3], and grammaticality separates in hidden
   states where string probability does not [S12]. **Is the observable this field treats as its
   measurement — model output, or string probability — even the right object for a claim about
   linguistic competence?** Instruments changed without this being settled.
2. If a review of 445 benchmarks finds validity-undermining patterns [S2] while judge validity is a
   property of a whole pipeline rather than a judge [S25], what would a capability claim here have
   to report before it should be believed?
3. LLMs supply how-possibly but not how-actually explanations of language [S4]. What evidence would
   move a computational result across that line, and does any current design even address it?
4. The best cognitive predictor is a deliberately undertrained model [S16] [S17], while the strongest
   predictor varies by layer, language, and measure [S23]. What is being modelled when psychometric
   fit and language-modelling quality pull in opposite directions?
5. Catalogue counts and literature evidence disagree about which languages are resourced [S5], and
   the dominant benchmark is protocol-flawed for exactly those languages [S13]. Is "low-resource" a
   property of languages, of documentation infrastructure, or of evaluation design?
6. Submission volume outran reviewing capacity to the point of considering caps [S1], yet measured
   review quality has not declined [S22]. If the bottleneck is not quality, what is the constraint
   actually selecting for in what gets published?

## What counts as DEEP here (taste)

| Naive move | Expert judgment/move | Why (failure prevented) | tier | src |
|---|---|---|---|---|
| Add a benchmark, a language, or a model to an existing evaluation and report the numbers. | *Computational Linguistics* prints the bar for a **squib**: "unexpectedness, as for example a demonstration that a commonly accepted idea or method is flawed", or "genuine novelty, as for example thus-far unnoticed language data that challenges current methods". Not "more coverage". | problematizes-nothing — coverage counts only if it breaks something | A | [S9] |
| Probe an LLM on a linguistic phenomenon and report accuracy. | The ACL 2026 **Best Paper** derived a diagnostic from linguistic theory, found a *systematic directional* failure — models "systematically hallucinate completion for goal-oriented events" — and showed prompting fixes "partially reduce this bias but trigger a calibration crisis". Theory-derived contrast plus a failure with a shape. | problematizes-nothing — an accuracy number on a new phenomenon is coverage | L | [S8] |
| Conclude from failed metalinguistic prompts that a model lacks a linguistic generalization. | **Buried (EMNLP 2023):** metalinguistic judgments are inferior to direct probability read-outs, and "consistency gets worse as the prompt query diverges from direct measurements of next-word probabilities". Reopening condition: the same negative result reproduced against direct probability measurement. | wrong-result — you measured the probe, not the model | L | [S3] |

> **Science-vs-application, as this field draws it:** the journal asks for a "substantive
> contribution to the computational processing of language" and clear unexpectedness, genuine
> novelty, or broad relevance [S9]. A working system with a headline number and no overturned
> assumption is application-tier — hence the separate resource, demo, and social-impact award
> tracks rather than one axis [S15].

## Critical rules (execution · eval · validity)

| Naive move | Expert judgment/move | Why (failure prevented) | tier | src |
|---|---|---|---|---|
| Test linguistic knowledge by prompting the model to judge. | Designing the probe: read probabilities directly where possible; report prompting as a second, weaker measurement — never as sole evidence for absence. | wrong-result — negative results are unsound from prompts alone | L | [S3] |
| Report benchmark accuracy as a capability claim. | Writing the claim: define the construct, say how items operationalize it, and report uncertainty. | wrong-result — the score does not measure the named phenomenon | L | [S2] |
| Use FLORES+ as ground truth for low-resource MT quality. | Choosing the eval set: check quality and domain fit for your languages and add a naturalistic set — models strong on one can look weak on the other. | wrong-result — the benchmark's own quality bound caps your conclusion | L | [S13] |
| Aggregate annotations to a majority label by default. | Handling annotation: decide explicitly whether disagreement is error or signal for THIS task; preserve the distribution when it is signal. | wrong-result — artificial consensus erases the phenomenon | L | [S7] [S6] |
| Reach for a pretrained transformer parser on a low-resource language. | Choosing the architecture: below the data crossover a Biaffine LSTM beats transformers, and morphological complexity widens that disadvantage. | wasted-cost — the bigger model is the weaker one in that regime | L | [S30] |
| Call a language low-resource from catalogue counts. | Scoping resources: check literature-level dataset circulation, not just registered catalogues, before claiming a data gap. | wrong-result — the gap may be documentation, not data | L | [S5] |
| Argue cognitive plausibility from a bigger, better LM. | Making a processing claim: treat training data and model scale as deliberate variables and report layer and measure — the best predictor changes with both. | wrong-result — the inverse relation holds on latency and fMRI alike [S17]; fit peaks near 2B training tokens [S16] | L | [S16] [S17] [S23] |

## Decision guide

- **Competence vs performance:** for "does the model know X", read probabilities or probe
  representations [S3] [S12]; for "does it use X when generating", behavioral output is right —
  do not swap them.
- **Cognitive-modelling target:** latency and fMRI now agree on inverse scaling [S16] [S17]; early-
  vs late-pass measures disagree on the best predictor [S23] — name the measure before the model.
- **Aggregating annotations:** aggregate when the task has a defensible single answer; preserve the
  distribution when variation is interpretive [S6] [S7].
- **Placing yourself in the theory debate:** the field names three positions — insulationist,
  eliminativist, conciliationist [S4]; a paper implies one whether or not it says so.

## Ground rules (known-lane — terse)

- Surprisal = negative log probability of a word in context; the standard LM-to-processing-cost link [S16].
- Minimal pairs = near-identical sentences differing in acceptability; BLiMP-style suites are the
  canonical syntactic instrument [S12].
- Human label variation (HLV) = legitimate annotator disagreement, distinct from annotation error [S7].
- Construct validity = whether a measure represents the phenomenon it names; now a routine reviewer
  question in this field [S2].

## Reference documentation

- **[volatile.md](volatile.md)** — dated frontier numbers, lane-occupancy flags, and per-source
  review status. Re-check this FIRST before any novelty verdict or write-up.

## Candidate lane  ⚠️ (expert to resolve — NOT verified)

- ⚠️ **No peer-reviewed 2026 synthesis of "what computational linguistics is now" was recoverable
  this pass.** A Philosophy Compass survey of the philosophy of language models exists but was
  paywalled; the field-identity framing rests on one preprint [S4] plus venue artifacts [S9] [S10].
  Confirm before asserting a field-wide consensus in a write-up.
- ⚠️ **The ACL 2026 award slate could not be read with committee rationale** — the page lists titles
  only, so the taste row rests on the paper's own abstract [S8] plus the journal's printed criteria
  [S9], not a meta-review. Confirm/refute: an award rationale or area-chair commentary for ACL 2026.
```

### [4] SKILL-INPUT — aii-web-tools · 2026-08-18 21:16:56 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Web research toolkit: free-first web search (general or scholarly, Serper fallback), web page fetch as markdown (HTML and PDF), and regex grep over full page/PDF text. Use whenever a task needs to search the web, read a page, mine a paper/PDF, verify citations, or extract exact quotes, numbers, or methodology from a URL."
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — free-first web search (keyless general/scholarly engines,
   Serper fallback), html2text + PyMuPDF for fetch, and regex grep over the full
   document text. They work without any built-in web tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

### 1. Search the web (free-first: general or scholarly)

```bash
# general web (default): keyless engines (ddgs, marginalia); Serper only if they miss
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
# scholarly mode: OpenAlex + Crossref (DOIs, citation counts)
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation" --mode scholarly
```

Returns ranked title / URL / snippet lines. `--mode general` (default) uses
keyless general engines; `--mode scholarly` uses academic APIs. Both fall back
to Serper (paid) only when the free engines miss. Use search first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

`--max-chars` caps output (default 10000); `--char-offset N` pages further in.
Handles PDFs transparently via PyMuPDF.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````

### [5] SKILL-INPUT — aii-hf-datasets · 2026-08-18 21:17:04 UTC

The agent loaded the **aii-hf-datasets** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-hf-datasets
description: Searches, previews, and downloads datasets from HuggingFace Hub. Use when user needs machine learning datasets, training data, HuggingFace datasets, dataset discovery, or .parquet/.json exports.
---

## Contents

- Workflow (3-phase dataset discovery)
- Scripts (Search, Preview, Download)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: 3-Phase Dataset Discovery

### Phase 1: Search for Datasets
Find datasets with metadata (configs, splits, features, sizes)
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "sentiment analysis" --limit 5
```

### Phase 2: Preview Dataset (if promising)
Inspect metadata AND sample rows in one call
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k
```

### Phase 3: Download Dataset (if suitable)
Download after reviewing the preview
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

---

## Scripts

### Search HuggingFace Datasets (aii_hf_search_datasets.py)

Search and discover datasets on HuggingFace Hub.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "text classification" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: Use full python path with GNU parallel (venv activate does NOT work in parallel subshells):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_search_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S --query {} --limit 3' ::: 'sentiment' 'classification' 'translation'
```

**Example output:**
```
Found 5 dataset(s) for query='text classification'

============================================================
Dataset 1: stanfordnlp/imdb
Downloads: 2,500,000 | Likes: 1,234
Description: Large Movie Review Dataset for binary sentiment classification...
Tags: text-classification, en, sentiment-analysis
```

**Result fields per dataset:**

Each entry in ``results`` carries:

- ``id`` / ``downloads`` / ``likes`` / ``tags`` / ``description`` — standard
  HF metadata
- ``has_loader_script`` (bool) — repo ships a top-level ``<repo>.py`` loader.
  ``datasets>=3`` won't run these directly; the dataset is reachable only
  via the Datasets Server's pre-converted parquet shards. Treat as a yellow
  flag.
- ``loadable`` (bool) — **prefer datasets where this is ``True``.** Means
  the dataset is reachable via *some* path: either native parquet (no
  script) or HF auto-converted the script's output to parquet. When
  ``False``, the script needs deps HF can't install (e.g. ``conllu``,
  custom audio decoders) and ``aii_hf_datasets__download_datasets`` will
  fail — pick a different candidate.

**Parameters:**

`--query` (optional)
- Search query string
- Example: `--query "sentiment analysis"`

`--limit` (optional)
- Maximum number of results (default: 5)

`--tags` (optional)
- Filter by tags (comma-separated)
- Format: `category:value`
- Examples: `language:en`, `task_categories:text-classification`

`--sort` (optional)
- Sort by field: `downloads`, `likes` (default: downloads)

**Tips:**
- Search displays full dataset metadata
- Use tags to filter: `--tags "language:en,task_categories:translation"`

---

### Preview HuggingFace Dataset (aii_hf_preview_datasets.py)

Inspect a specific dataset - shows metadata AND sample rows.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k --num-rows 5
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_preview_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S {} --num-rows 3' ::: 'openai/gsm8k' 'imdb' 'squad'
```

**Example output:**
```
============================================================
Dataset: openai/gsm8k
============================================================
Downloads: 425,109 | Likes: 1,102

Description: GSM8K (Grade School Math 8K) is a dataset of 8.5K high quality
linguistically diverse grade school math word problems...

Configs: main, socratic

--- Sample Rows (train) ---
Columns: question, answer

Row 1:
  question: Natalia sold clips to 48 of her friends in April...
  answer: Natalia sold 48/2 = <<48/2=24>>24 clips in May...
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `glue`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Auto-detects first config if not specified

`--split` (optional)
- Split to preview (default: `train`)

`--num-rows` (optional)
- Number of sample rows (default: 5, max: 20)

**Tips:**
- Use after search to verify data structure
- Streaming mode - doesn't download full dataset

---

### Download HuggingFace Dataset (aii_hf_download_datasets.py)

Download datasets and save to files.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel. Use `eval {}` pattern when datasets need different flags (e.g. `--config`):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_download_datasets.py" && \
parallel -j 10 -k --group --will-cite 'eval {}' ::: '$PY $S openai/gsm8k --config main --split train' '$PY $S imdb --split train' '$PY $S squad --split train'
```

**Example output:**
```
Downloaded: openai/gsm8k

  train:
    Rows: 7,473
    Preview: temp/datasets/preview_openai_gsm8k_main_train.json
    Mini: temp/datasets/mini_openai_gsm8k_main_train.json
    Full: temp/datasets/full_openai_gsm8k_main_train.json
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Use preview to see available configs

`--split` (optional)
- Specific split to load (e.g., `train`, `test`)
- If not specified, loads all splits

`--output-dir` (optional)
- Output directory (default: `temp/datasets/`)

**Output files (auto-saved):**
1. **Preview**: `preview_{dataset}_{split}.json` - 3 truncated rows - **READ THIS** for quick inspection
2. **Mini**: `mini_{dataset}_{split}.json` - 3 full rows - for development/testing
3. **Full**: `full_{dataset}_{split}.json` - All rows - **DO NOT READ directly** - use as input path for code

**Tips:**
- Only read preview file directly with Read tool
- Mini and full are input paths for processing code

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [6] SKILL-INPUT — aii-openrouter-llms · 2026-08-18 21:17:04 UTC

The agent loaded the **aii-openrouter-llms** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-openrouter-llms
description: Searches and calls LLMs from OpenRouter's extensive catalog (Claude, GPT, Gemini, Llama, Mistral, DeepSeek, etc.) with reasoning and temperature control. Use when user needs to access various LLMs, compare language models, call different model providers, find the best model for a task, or look up model pricing and costs per million tokens.
---

## Contents

- Workflow (2-phase model discovery and calling)
- Scripts (Search, Get Params, Call)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: Model Discovery and Calling

### Phase 1: Search for Models
Find models with pricing, context length, and descriptions
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_search_llms.py "claude" --limit 5
```

### Phase 2 (optional): Get Model Parameters
Check what parameters a specific model supports
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_get_llm_params.py "anthropic/claude-haiku-4.5"
```

### Phase 3: Call Model
Call a model using the API name from search results
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py --model "anthropic/claude-haiku-4.5" --input "What is 2+2?"
```

---

## Scripts

### Search OpenRouter models (aii_or_search_llms.py)

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_search_llms.py "claude" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: When running multiple searches, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_or_search_llms.py" && \
parallel -j 50 -k --group --will-cite '$PY $S {} --limit 5' ::: 'claude' 'gpt' 'gemini'
```

**Example output:**
```
Found 5 models for query: claude

[1] Anthropic: Claude Opus 4.5
    API: anthropic/claude-opus-4.5
    Context: 200,000 tokens
    Price: $5.00/M in, $25.00/M out
    Claude Opus 4.5 is Anthropic's frontier reasoning model...

[2] Anthropic: Claude Haiku 4.5
    API: anthropic/claude-haiku-4.5
    Context: 200,000 tokens
    Price: $1.00/M in, $5.00/M out
    ...
```

**Parameters:**

`query` (optional, positional)
- Search query to filter models (e.g., 'claude', 'gpt', 'reasoning')

`--limit, -n` (optional)
- Maximum number of results (default: 10)

`--series, -s` (optional)
- Filter by model family
- Valid: GPT, Claude, Gemini, Grok, Cohere, Nova, Qwen, Yi, DeepSeek, Mistral, Llama2, Llama3, Llama4, RWKV, Qwen3, Router, Media, Other, PaLM

`--timeout` (optional)
- Request timeout in seconds (default: 60)

**Tips:**
- Use the `API` field from results for the `--model` parameter in calls
- Search is fast (queries OpenRouter's model list)

---

### Get model parameters (aii_or_get_llm_params.py)

Get detailed information and supported parameters for a specific model.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_get_llm_params.py "anthropic/claude-haiku-4.5"
```

**Parallel execution (multiple models):**

IMPORTANT: When checking multiple models, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_or_get_llm_params.py" && \
parallel -j 50 -k --group --will-cite '$PY $S {}' ::: 'anthropic/claude-haiku-4.5' 'openai/gpt-4o-mini' 'google/gemini-2.0-flash-001'
```

**Example output:**
```
Model: Anthropic: Claude Haiku 4.5
API: anthropic/claude-haiku-4.5

=== Capabilities ===
Context Length: 200,000 tokens
Max Output: 64,000 tokens
Modality: text+image->text
Input: image, text
Output: text
Moderated: Yes

=== Pricing ===
Input: $1.0000/M tokens
Output: $5.0000/M tokens

=== Supported Parameters ===
  - include_reasoning
  - max_tokens
  - reasoning
  - stop
  - temperature
  - tool_choice
  - tools
  - top_k
  - top_p
```

**Parameters:**

`model` (required, positional)
- Model API name (e.g., 'anthropic/claude-haiku-4.5', 'openai/o1')

`--timeout` (optional)
- Request timeout in seconds (default: 30)

**Tips:**
- Use after search to see which parameters a model supports
- Check supported_parameters before using --reasoning or other options

---

### Call OpenRouter model (aii_or_call_llms.py)

Make an API call to an OpenRouter LLM model.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py --model "anthropic/claude-haiku-4.5" --input "What is 2+2?"
```

**Parallel execution (multiple calls):**

IMPORTANT: When calling multiple models, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_or_call_llms.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --model {} --input "What is 2+2?"' ::: 'anthropic/claude-haiku-4.5' 'openai/gpt-4o-mini' 'google/gemini-2.0-flash-001'
```

**Example output:**
```
Model: anthropic/claude-haiku-4.5

Response:
Four.

Tokens: 12 in, 5 out
```

**Parameters:**

`--model, -m` (required)
- API model name from search results (format: `provider/model-name`)
- Examples: `anthropic/claude-sonnet-4`, `openai/gpt-5`, `google/gemini-2.5-pro`

`--input, -i` (required, unless using --input-json)
- Simple string prompt

`--input-json` (optional)
- Full conversation JSON for multi-turn (mutually exclusive with --input)

`--max-tokens` (optional)
- Maximum output tokens (default: 9000)

`--reasoning` (optional)
- Reasoning effort for reasoning models: `minimal`, `low`, `medium`, `high`

`--temperature, -t` (optional)
- Randomness (0.0-2.0): 0.0=deterministic, 0.7=balanced, 1.5+=creative

`--top-p` (optional)
- Nucleus sampling (0.0-1.0)

`--instructions` (optional)
- System instructions/prompt

`--web-search` (optional)
- Enable web search with max results (e.g., 10)

`--params, -p` (optional)
- Extra model-specific parameters as JSON string
- Use `aii_or_get_llm_params.py` to see which params a model supports
- Example: `--params '{"top_k": 50, "seed": 42, "frequency_penalty": 0.5}'`

`--timeout` (optional)
- Request timeout in seconds (default: 120)

**Examples:**

Simple call:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "anthropic/claude-sonnet-4" \
  --input "Write a haiku about coding" \
  --temperature 0.8
```

With system instructions:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "anthropic/claude-haiku-4.5" \
  --input "Explain recursion" \
  --instructions "You are a helpful programming tutor. Keep explanations concise."
```

With reasoning (for o1-style models):
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "openai/o1" \
  --input "Solve this complex math problem" \
  --reasoning high
```

With web search:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "anthropic/claude-sonnet-4" \
  --input "What are the latest AI news?" \
  --web-search 10 \
  --max-tokens 15000
```

With extra model-specific params:
```bash
# Step 1: Check what params the model supports
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_get_llm_params.py "meta-llama/llama-3.3-70b-instruct"
# Shows: frequency_penalty, top_k, seed, min_p, etc.

# Step 2: Call with those params
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "meta-llama/llama-3.3-70b-instruct" \
  --input "Write a short poem" \
  --params '{"top_k": 50, "seed": 42, "frequency_penalty": 0.5}'
```

---

## Tips

- Use `aii_or_search_llms.py` first to find models, then copy `API` field for `--model`
- Use `aii_or_get_llm_params.py` to check what params a model supports before using `--params`
- For web search, increase `--max-tokens` to handle larger responses (15000+)

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [7] SYSTEM-USER prompt · 2026-08-18 21:41:28 UTC

````
<hypothesis>
kind: hypothesis
title: Information-weighted dependency distance varies less than raw distance
hypothesis: >-
  The information-weighted dependency distance (IWDD) — defined as the sum over all dependency arcs of (linear distance ×
  surprisal of the dependent given the head) — is more constant across languages than raw dependency distance. Morphologically
  rich languages tolerate longer raw dependency distances because case marking and agreement reduce the surprisal (information
  content) of each arc, keeping the information-weighted cost approximately constant. The cross-linguistic divergence in raw
  dependency-distance minimisation is therefore explained by differences in morphological information encoding, not by a failure
  of the efficiency principle.
motivation: >-
  Dependency-distance minimisation (DLM) is a well-established cross-linguistic universal, but prior work reports weaker DLM
  in morphologically rich languages. Existing explanations appeal to trade-offs between memory and prediction or to the compensation
  hypothesis, but lack a precise information-theoretic account. This hypothesis provides a unified explanation: the 'true'
  processing cost of a dependency structure is the information-weighted distance, not the raw distance. If correct, it resolves
  the apparent typological variation in DLM and offers a more fundamental metric for cross-linguistic syntactic efficiency.
  It also connects syntactic typology to information theory in a new way, with implications for theories of language evolution
  and processing.
assumptions:
- >-
  Processing cost of a dependency arc is proportional to the product of its linear distance and the surprisal (information
  content) of the dependent given the head.
- >-
  Morphological marking (case, agreement, inflection) reduces the surprisal of the dependency relation by providing redundant
  cues to grammatical function.
- >-
  Universal Dependencies treebanks provide a sufficiently comparable annotation scheme across languages to estimate arc-level
  surprisal using language models.
- >-
  Language models trained on each language can approximate the human processing cost (surprisal) of each word given its head.
investigation_approach: >-
  1. Compute raw mean dependency distance for each UD treebank (projective trees only, punctuation removed). 2. For each dependency
  arc (head → dependent), compute surprisal = -log P(dependent | head) using a medium-sized language model for that language
  (e.g., multilingual BERT or XLM-R, or monolingual models where available). 3. Compute IWDD = mean over arcs of (linear_distance
  × surprisal). 4. Quantify morphological richness of each language using established metrics (e.g., per-token morpheme count,
  case marking index from WALS). 5. Test: (a) Is raw DD negatively correlated with morphological richness? (b) Is IWDD less
  correlated with morphological richness than raw DD? (c) Does IWDD show less cross-linguistic variance than raw DD? 6. Control
  for confounds: sentence length, genre, treebank size, dependency annotation scheme.
success_criteria: >-
  The hypothesis is confirmed if: (1) Raw dependency distance is significantly negatively correlated with morphological richness
  across UD treebanks (replication of prior work). (2) IWDD shows a significantly weaker correlation with morphological richness
  than raw DD (Steiger's Z test for comparing dependent correlations). (3) The coefficient of variation (CV) of IWDD across
  languages is significantly lower than the CV of raw DD. The hypothesis is disconfirmed if IWDD shows equal or greater cross-linguistic
  variation than raw DD, or if IWDD does not reduce the correlation with morphological richness.
related_works:
- >-
  Futrell (2017) 'Memory and Locality in Natural Language' — Shows morphological richness reduces pressure for DLM and proposes
  information locality as a unifying principle. Our hypothesis differs by proposing a specific, computable metric (IWDD) that
  weights each arc by its surprisal, providing a quantitative test of the information locality principle applied to dependency
  arcs.
- >-
  Yu, Falenska & Kuhn (2019) 'Dependency Length Minimization vs. Word Order Constraints: An Empirical Study on 55 Treebanks'
  — Establishes DLM across 55 UD treebanks and examines word order constraints. Our work differs by introducing information-weighting
  of arcs rather than treating all arcs equally, and by providing a specific information-theoretic explanation for the morphological
  typology effect.
- >-
  Dyer (2023) 'Revisiting Dependency Length and Intervener Complexity Minimisation on a Parallel Corpus in 35 Languages' —
  Replicates DLM and finds verb-final languages show less DLM. Our hypothesis offers a specific explanation: verb-final languages
  often have rich case systems, which reduce arc surprisal and thus allow longer distances under IWDD.
- >-
  Hahn, Degen & Futrell (2021) 'Modeling word and morpheme order in natural language as an optimal tradeoff of memory and
  surprisal' — Derives memory-surprisal tradeoff from information theory. Our hypothesis applies this insight specifically
  to dependency arcs, proposing that each arc's cost is distance × surprisal, and that morphological marking reduces the surprisal
  term.
inspiration: >-
  The hypothesis draws from three sources: (1) Information theory — the idea that communication cost is proportional to both
  distance and uncertainty (mutual information/surprisal), analogous to rate-distortion theory in signal processing. (2) Psycholinguistic
  theory — surprisal theory (Hale 2001, Levy 2008) which models processing cost as information-theoretic surprise. (3) The
  compensation hypothesis from linguistic typology — the idea that languages trade off morphological complexity against syntactic
  freedom. The novel synthesis is to apply information-weighting directly to dependency arcs, creating a new metric that unifies
  these perspectives.
terms:
- term: Dependency distance
  definition: >-
    The linear (word-level) gap between a head word and its dependent in a dependency tree. For example, in 'the cat sat',
    if 'sat' is the head and 'cat' is its dependent with distance 2 (the-cat-sat), the dependency distance is 2.
- term: Information-weighted dependency distance (IWDD)
  definition: >-
    A proposed metric where each dependency arc contributes (linear_distance × surprisal_of_dependent_given_head) to the total
    cost. This reflects the idea that long dependencies are less costly when the dependent is highly predictable from the
    head.
- term: Surprisal
  definition: >-
    In information theory, the negative log probability of a word given its context: -log P(word | context). Higher surprisal
    means the word was more unexpected, which is assumed to incur higher processing cost.
- term: Morphological richness
  definition: >-
    The degree to which a language encodes grammatical information (tense, case, agreement, etc.) within word forms through
    inflectional morphology, as opposed to using separate function words or word order. Measured by metrics such as morphemes
    per word or presence of case marking systems.
- term: Universal Dependencies (UD)
  definition: >-
    A cross-linguistically consistent framework for dependency treebank annotation, providing comparable syntactic dependency
    structures across many languages. Used as the primary data source for cross-linguistic quantitative syntax research.
summary: >-
  Morphologically rich languages appear to violate dependency-distance minimisation, but this is explained by information
  theory: morphological cues reduce the surprisal (information content) of each dependency arc, so the true information-weighted
  distance remains constant across languages. A new metric, IWDD, is proposed to test this.
</hypothesis>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for the methods, proper baselines, and evaluation this field demands.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: experiment_iter1_dir3
type: experiment
objective: >-
  Compute raw dependency distances and pilot IWDD computation on a subset of treebanks to validate the methodology
approach: >-
  Implement: (1) Raw mean dependency distance computation for each sentence in the UD treebanks (linear distance = |head_position
  - dependent_position|). (2) Pilot surprisal computation: for each dependency arc, compute surprisal = -log P(dependent |
  head) using a multilingual model (XLM-R or mBERT). Method: extract the probability of the dependent token given the head
  token's representation. (3) Compute IWDD = mean over arcs of (linear_distance * surprisal). (4) Output preliminary correlation
  analysis between raw DD and language morphological typology. Use mini dataset (3-5 languages) to validate approach before
  scaling.
depends_on: []
</artifact_direction>



<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results
</artifact_executor_scope>

<artifact_planning_rules>
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for experiment artifacts:
  - gpu: 1x NVIDIA RTX A4500, 20GB VRAM, 7 vCPUs, 29GB RAM — ML training, CUDA, large models (fallback: GPUs cheap→expensive: 2000 Ada → A4000 → 4000 Ada → L4 → 4090 → 5090)
  - cpu_heavy: 4 vCPUs, 32GB RAM — large datasets, memory-intensive processing (fallback: CPUs cheap→expensive, then GPU hosts cheap→expensive (all ≥32GB RAM))

Set runpod_compute_profile to one of these exact tier names.
</compute_profiles>
GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "description": "Plan for an EXPERIMENT artifact.",
  "properties": {
    "title": {
      "description": "Plan title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters).",
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Brief summary",
      "title": "Summary",
      "type": "string"
    },
    "runpod_compute_profile": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": "cpu_light",
      "description": "Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu', 'cpu_heavy', 'cpu_light'). Only used in RunPod mode.",
      "title": "Runpod Compute Profile"
    },
    "implementation_pseudocode": {
      "description": "High-level pseudocode for the experiment implementation",
      "title": "Implementation Pseudocode",
      "type": "string"
    },
    "fallback_plan": {
      "description": "What to do if the primary approach fails - alternative methods, simplified versions",
      "title": "Fallback Plan",
      "type": "string"
    },
    "testing_plan": {
      "description": "How to validate the experiment works: start with small/fast tests, look for confirmation signals before running full-scale experiments",
      "title": "Testing Plan",
      "type": "string"
    }
  },
  "required": [
    "title",
    "implementation_pseudocode",
    "fallback_plan",
    "testing_plan"
  ],
  "title": "ExperimentPlan",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_plan/gen_plan_experiment_1/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [8] HUMAN-USER prompt · 2026-08-18 21:41:28 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [9] SKILL-INPUT — aii-web-research-tools · 2026-08-18 21:42:20 UTC

The agent loaded the **aii-web-research-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-research-tools
description: "Comprehensive web research toolkit — use whenever a task needs MORE than a handful of WebSearch/WebFetch calls (multi-source literature reviews, deep verification across many pages, paper/PDF mining, cross-referencing claims, building bibliographies). Not for single quick lookups — use raw WebSearch/WebFetch for those. Adds aii_web_tools__fetch_grep for exact regex extraction over HTML or PDFs (arXiv, journals) with context windows, beyond what WebFetch's lossy summary returns. Trigger: any extensive/comprehensive/deep research task, literature review, multi-source investigation, verify many citations, arxiv, paper, PDF, exact quote, methodology, table value, regex."
---

## Available Web Tools

Three levels of web tools:

1. **WebSearch** — broad discovery. Returns titles, URLs, snippets. Cheapest. Use first to scan the landscape.
2. **WebFetch** — read a specific page. LLM summarizes it. HTML only. May miss specific details.
3. **aii_web_tools__fetch_grep** — exact text extraction from HTML or PDF. Regex matching with context windows.
   Use for precise details, methodology, or when WebFetch missed something.
   Key params: pattern (required), max_matches (default 20), context_chars (default 200 per side).

**Workflow:** WebSearch → WebFetch for gist → aii_web_tools__fetch_grep for exact details or PDFs.

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-research-tools"
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````
