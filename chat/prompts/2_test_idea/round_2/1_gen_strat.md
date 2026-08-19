# gen_strat_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_strat`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_strat_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-18 22:47:50 UTC

````
<hypothesis>
Your strategy should advance this hypothesis.

kind: hypothesis
title: Information-weighted dependency distance varies less than raw distance
hypothesis: >-
  The information-weighted dependency distance (IWDD) — defined as the sum over dependency arcs of (linear distance × surprisal
  of the dependent given the head) — is more constant across languages than raw dependency distance. Morphologically rich
  languages tolerate longer raw dependency distances because morphological marking (case, agreement, inflection) reduces the
  surprisal of dependency relations, keeping the information-weighted cost approximately constant. This applies the information
  locality principle (Futrell 2019) to dependency arcs specifically, providing a quantitative explanation for why morphologically
  rich languages show weaker dependency-distance minimisation: they compensate with reduced arc surprisal rather than violating
  efficiency principles. The hypothesis requires validation on actual Universal Dependencies treebanks with corpus-computed
  morphological richness metrics and neural language model surprisal estimates.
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
_relation_rationale: Refining contribution claim and acknowledging prior work after reviewer feedback
_confidence_delta: decreased
_key_changes:
- >-
  Explicitly acknowledge that IWDD applies Futrell (2019) information locality to dependency arcs, rather than claiming complete
  novelty
- >-
  Frame the novel contribution as explaining the morphology-DLM tradeoff through information-weighting of arcs
- >-
  Add requirement for real UD treebank data (not synthetic) in hypothesis statement
- >-
  Specify that morphological richness must be corpus-computed (from UD FEATS) not arbitrary scores
- >-
  Specify that surprisal should be estimated via neural LMs not n-gram approximation
- Lower confidence given synthetic data invalidates current pilot results
- >-
  Make scope more specific: requires validation on 20+ languages for meaningful correlations
relation_type: evolution
</hypothesis>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for study design, proper baselines, and the evaluation/validity norms this field demands.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>

<iteration_status>
Current iteration: 2 of 2
Remaining (including this one): 1
</iteration_status>

<previous_strategies>
Strategies from the PREVIOUS iteration. You can CONTINUE these directions,
ADAPT based on what worked and what didn't in the artifacts produced, or PIVOT if results suggest a better path.

--- Strategy 1 ---
kind: strategy
id: gen_strat_1_idx1
title: Foundation for IWDD cross-linguistic test
objective: >-
  Establish the data and methodological foundation for testing whether information-weighted dependency distance varies less
  than raw distance across languages with different morphological richness
rationale: >-
  This is iteration 1 of 2, so we must establish core resources: (1) Universal Dependencies treebanks representing diverse
  morphological typology, (2) clear methodology for computing arc-level surprisal from language models, and (3) initial baseline
  measurements. The hypothesis requires careful operationalization of surprisal computation (must extract actual probabilities,
  not use prompted judgments per the CL handbook), and the IWDD metric needs pilot testing before full execution in iteration
  2.
artifact_directions:
- id: dataset_iter1_dir1
  type: dataset
  objective: >-
    Collect and standardize Universal Dependencies treebanks for 15-20 languages spanning diverse morphological richness levels
  approach: >-
    Download UD treebanks via the official UD website or HuggingFace datasets. Select languages with varying morphological
    richness: analytic languages (Vietnamese, Mandarin, English), moderately inflected (Spanish, French, German), and highly
    inflected (Finnish, Hungarian, Turkish, Russian, Arabic, Tamil). Extract sentence-level dependency trees with head-dependent
    relations, remove punctuation tokens, filter to projective trees only. Output standardized JSON with fields: language,
    sentence_id, tokens, heads, dependencies, sentence_length. Create full/mini/preview splits.
  depends_on: []
- id: research_iter1_dir2
  type: research
  objective: >-
    Research methodology for computing arc-level surprisal using language models and identify morphological richness metrics
  approach: >-
    Investigate: (1) How to compute P(dependent | head) from language models - should we use masked LMs (BERT/XLM-R) with
    head as context, or causal LMs? What is the proper conditioning - just the head word or head+left_context? (2) Established
    metrics for morphological richness: morphemes per word from WALS/UD features, case marking indices, inflectional synthesis
    per word from Suffixaufnahme database. (3) Prior work on surprisal and dependency processing. Search ACL/EMNLP/NAACL proceedings,
    Google Scholar, and Semantic Scholar for 'dependency distance surprisal', 'information locality', 'morphological richness
    metrics', 'arc-level surprisal language models'.
  depends_on: []
- id: experiment_iter1_dir3
  type: experiment
  objective: >-
    Compute raw dependency distances and pilot IWDD computation on a subset of treebanks to validate the methodology
  approach: >-
    Implement: (1) Raw mean dependency distance computation for each sentence in the UD treebanks (linear distance = |head_position
    - dependent_position|). (2) Pilot surprisal computation: for each dependency arc, compute surprisal = -log P(dependent
    | head) using a multilingual model (XLM-R or mBERT). Method: extract the probability of the dependent token given the
    head token's representation. (3) Compute IWDD = mean over arcs of (linear_distance * surprisal). (4) Output preliminary
    correlation analysis between raw DD and language morphological typology. Use mini dataset (3-5 languages) to validate
    approach before scaling.
  depends_on: []
expected_outcome: >-
  By the end of this iteration, we will have: (1) A standardized dataset of UD treebanks covering diverse morphological typology,
  (2) Clear methodology for surprisal computation grounded in prior work, (3) Baseline raw DD measurements and a pilot implementation
  of IWDD showing feasibility and revealing any methodological challenges before the final analysis in iteration 2.
summary: Establish data and methods for testing IWDD hypothesis across languages
</previous_strategies>

<dependency_rules>
- depends_on is a list of objects {id, label} — each entry references an existing artifact and tags how it is being used
- "id" can ONLY reference IDs from <existing_artifacts> — never IDs you are proposing (all new artifacts run in parallel)
- "label" is a SHORT free-text type label (a word or two, NOT a sentence) describing what role the dep plays — e.g. "dataset", "validates", "extends", "supersedes". Required on every dep.
- Setting depends_on provides the dependency's out_dependency_files to your artifact at execution time
- If no suitable existing artifacts exist, use empty depends_on
- New artifact IDs are assigned by the system after submission — do not invent IDs for your proposed artifacts
</dependency_rules>

<available_artifact_types>
Artifact types you can plan. Use this to choose the right types for your strategy objectives.

<artifact_types>
RESEARCH
Web research to answer key questions — like a researcher making decisions.
Runtime: LLM Agent, no code execution.
Tools: the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text).
Capabilities: Find, synthesize, and compare information across sources; survey SOTA and best practices.
Deps: REQUIRED none | OPTIONAL other RESEARCH to build on prior findings

EXPERIMENT
Run code to test hypotheses, implement methods, and collect empirical results.
Runtime: Python 3.12, UV (any pip package), isolated workspace, gradual scaling (mini → full data).
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Implement and run any code-based experiment, compare method vs baselines.
Deps: REQUIRED at least one DATASET | OPTIONAL RESEARCH for methodology guidance

DATASET
Collect, prepare, and merge datasets for experiments and analysis.
Runtime: Python 3.12, UV, isolated workspace.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-hf-datasets (HuggingFace Hub — ML datasets, many UCI/OpenML/Kaggle mirrors), aii-owid-datasets (Our World in Data — global statistics), aii-json (schema validation). Also any Python source (sklearn.datasets, openml, direct URLs, APIs) — must verify within 300MB limit.
Capabilities: Search, acquire, transform, combine, and standardize data from any available source.
Deps: REQUIRED none | OPTIONAL RESEARCH for guidance on what data to collect

EVALUATION
Evaluate experiment results with metrics, statistical analysis, and validity checks.
Runtime: Python 3.12, UV (any evaluation library), isolated workspace, gradual scaling matching experiment.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Compute any quantitative metrics and statistical tests, analyze validity and robustness.
Deps: REQUIRED at least one EXPERIMENT | OPTIONAL DATASET if reference data needed

PROOF
Formally prove mathematical statements in Lean 4 with automated iteration.
Runtime: LLM agent with Lean 4 compiler feedback loop.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-lean (proof verification, Mathlib search, tactics: ring, linarith, nlinarith, omega, simp, etc.)
Capabilities: Formally verify properties and inequalities, iterative proof development, lemma decomposition.
Deps: REQUIRED none | OPTIONAL RESEARCH for mathematical background
</artifact_types>
</available_artifact_types>

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

RESEARCH executor scope:
  Output: research_out.json with {answer, sources, follow_up_questions} + research_report.md
  DOES: Web research — search, read, synthesize information from papers/docs/APIs into a structured report
  DOES NOT: Run code, download files, execute scripts, compute anything — no shell/Python access
  Use for literature surveys, API documentation, technical specifications — pure information gathering

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results

DATASET executor scope:
  Output: data_out.json with rows of {input, output, metadata_fold, ...} — raw data only, no derived computations
  DOES: Download/generate datasets, analyze candidates to pick the best ones, standardize to JSON schema (features, labels, folds, metadata), validate schema, split into full/mini/preview
  DOES NOT: Run experiments, train models, compute derived statistics (PID/MI/correlations/synergy matrices) as final output
  If you need to COMPUTE something from data (synergy matrices, MI scores, timing benchmarks), use an EXPERIMENT artifact instead

EVALUATION executor scope:
  Output: eval_out.json with evaluation results
  DOES: Any evaluation of experiment results — metrics, statistical tests, ablations, comparisons, visualizations, robustness checks, error analysis, etc.
  DOES NOT: Implement new methods (use EXPERIMENT), collect data (use DATASET)
  This is for analyzing experiment outputs from any angle

PROOF executor scope:
  Output: Lean 4 proof files (.lean) with verified theorems
  DOES: Write and verify Lean 4 formal proofs with Mathlib, iterative compilation
  DOES NOT: Run Python experiments, collect data, do empirical analysis
  Use only when formal mathematical guarantees are needed
</artifact_executor_scope>

<artifact_planning_rules>
RESEARCH: Plan early — findings guide dataset selection, experiment design, and methodology.
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
DATASET:
- Plan for REAL third-party datasets (HuggingFace, Kaggle, direct-download URLs) — downloadable within time and size constraints
- Describe dataset criteria (domain, size, format) — executors find exact sources, but you can suggest candidates or search directions
- ALWAYS prefer real datasets over synthetic. Synthetic is a LAST RESORT only when no suitable real data exists
EVALUATION: Must depend on at least one EXPERIMENT. Focus on statistical rigor and validity checks.
PROOF: Use only when the hypothesis requires formal mathematical guarantees. Lean 4 + Mathlib.
</artifact_planning_rules>

<existing_artifacts>
--- Item 1 ---
id: art_jtkD8RK9elti
type: dataset
title: Universal Dependencies treebanks for dependency distance analysis
summary: >-
  Successfully collected and standardized Universal Dependencies treebanks for 10 languages (English, Chinese, Vietnamese,
  Indonesian, Spanish, French, German, Italian, Finnish, Turkish) spanning the morphological richness spectrum from analytic/isolating
  to highly inflected languages. The dataset contains 112,505 sentences with complete CoNLL-U annotations including tokens,
  universal POS tags, dependency heads (0-indexed), dependency relations, and morphological features. Data is formatted according
  to exp_sel_data_out.json schema with input/output as JSON strings and metadata fields for language, treebank, and sentence
  ID. The dataset is split into 4 files (full_data_out_1.json through full_data_out_4.json) to meet the 100MB file size limit.
  Mini (30 examples) and preview (10 examples) versions are also available. This dataset enables cross-linguistic analysis
  of dependency distance minimization patterns.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_art/gen_art_dataset_1
out_expected_files:
- data.py
- full_data_out.json
- preview_data_out.json
- mini_data_out.json
out_dependency_files:
  file_list:
  - data.py
  - full_data_out_1.json
  - full_data_out_2.json
  - full_data_out_3.json
  - full_data_out_4.json
  - mini_data_out.json
  - preview_data_out.json
  data_file_paths:
  - full_data_out_1.json
  - full_data_out_2.json
  - full_data_out_3.json
  - full_data_out_4.json
  - mini_data_out.json
  - preview_data_out.json

--- Item 2 ---
id: art_cirPB5wG4x_T
type: research
title: Arc-level surprisal and morphology metrics for dependency distance
summary: >-
  This research artifact provides comprehensive methodology for computing arc-level surprisal P(dependent|head) from language
  models and established metrics for morphological richness across 50+ Universal Dependencies languages. Key findings: (1)
  Autoregressive language models provide the most natural computation of conditional probabilities for dependency arcs, with
  mGPT recommended for multilingual coverage; (2) XLM-R covers 100 languages but requires fill-mask strategies for probability
  computation; (3) Universal Dependencies FEATS column enables automatic morphological richness measurement across 150+ languages,
  with mean features per token correlating strongly with expert judgments (r > 0.8); (4) WALS features 21A and 49A provide
  typological validation but require manual lookup; (5) Prior work establishes Dependency Length Minimization (DLM) as cross-linguistic
  universal, with information locality extending DLM through surprisal weighting. The research synthesizes theoretical foundations
  from Futrell (2017, 2019), Hahn et al. (2021), and HDMI hypothesis (Futrell et al. 2019), providing methodological recommendations
  for testing information-weighted dependency distance hypotheses. Implementation details include HuggingFace code snippets
  for both autoregressive and masked LMs, CoNLL-U parsing for morphological metrics, and baseline comparison strategies from
  Yu et al. (2019).
workspace_path: >-
  /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
out_dependency_files:
  file_list:
  - research_out.json

--- Item 3 ---
id: art_TJJEbAd80i8U
type: experiment
title: Pilot IWDD computation on UD treebanks
summary: >-
  Implemented pilot experiment computing Raw Dependency Distance (RDD) and Information-Weighted Dependency Distance (IWDD)
  on Universal Dependencies treebanks for 5 languages (English, German, Turkish, Finnish, Spanish) with varying morphological
  richness. Used n-gram surprisal approximation for computational efficiency. Results show RDD correlates positively with
  morphological richness (r=0.80, p=0.20) while IWDD shows weaker correlation (r=0.14, p=0.86), supporting the hypothesis
  that information-weighting reduces cross-linguistic variation. IWDD also shows lower coefficient of variation (0.13) compared
  to RDD (0.19). Method includes CoNLL-U parsing, dependency arc extraction, RDD/IWDD computation, and correlation analysis
  with morphological richness metrics from WALS.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
out_dependency_files:
  file_list:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
</existing_artifacts>

<current_paper>
The current paper draft — represents the research story so far.

Use this to understand what's working, what's not, and what gaps remain.
Gaps and weak results signal what to try differently — not what to conclude.

# Introduction

Dependency-distance minimisation (DLM) is the observation that words in natural language tend to be placed close to the words they grammatically depend on [1]. This universal property of human languages has been explained as arising from memory constraints: maintaining dependency relations across long linear distances imposes a working memory burden [2]. However, recent cross-linguistic studies have revealed a puzzling pattern: morphologically rich languages appear to show weaker DLM effects than analytic languages [3, 4].

This typological variation in DLM poses a theoretical challenge. If dependency distance directly reflects memory cost, why would some languages systematically tolerate longer dependencies? Two classes of explanation have been proposed. The first appeals to trade-offs: languages balance DLM against other constraints such as word order pragmatics or case marking requirements [5]. The second, the 'compensation hypothesis,' suggests that morphological richness compensates for long dependencies by providing redundant cues to grammatical function [6].

Both explanations lack a precise, quantitative account of how morphological marking actually reduces processing cost. This paper proposes such an account through the information-weighted dependency distance (IWDD) metric. The core idea, grounded in surprisal theory [7], is that the processing cost of a dependency arc is proportional not to its raw linear distance alone, but to the product of distance and the surprisal (information content) of the dependent given the head. Morphological marking—such as case endings, agreement affixes, and inflectional paradigms—reduces the surprisal of the dependency relation by providing redundant cues to grammatical function. Consequently, morphologically rich languages can tolerate longer raw dependency distances while maintaining approximately constant information-weighted cost.

We formalize this intuition as follows. For a sentence with dependency arcs \(A = \{(h_i, d_i)\}\) where \(h_i\) is the head and \(d_i\) is the dependent, let \(\text{dist}(h_i, d_i)\) be the linear (word-level) distance between them. Let \(S(d_i | h_i) = -\log P(d_i | h_i)\) be the surprisal of the dependent given the head, estimated via a language model. Then:

**Raw Dependency Distance (RDD):**
\[\text{RDD} = \frac{1}{|A|} \sum_{i} \text{dist}(h_i, d_i)\]

**Information-Weighted Dependency Distance (IWDD):**
\[\text{IWDD} = \frac{1}{|A|} \sum_{i} \text{dist}(h_i, d_i) \times S(d_i | h_i)\]

The hypothesis predicts that (1) RDD will be positively correlated with morphological richness across languages, (2) IWDD will show a weaker correlation with morphological richness than RDD, and (3) IWDD will exhibit less cross-linguistic variance than RDD.

This paper reports a pilot implementation and evaluation of the IWDD metric on Universal Dependencies (UD) treebanks [8]. Our contributions are:

1. We introduce IWDD as a novel metric that unifies dependency distance minimisation with information-theoretic processing cost.
2. We implement computational methods for estimating arc-level surprisal from language models and morphological richness from UD features [ARTIFACT:art_cirPB5wG4x_T].
3. We provide a pilot empirical evaluation on 4 languages showing that IWDD reduces the correlation with morphological richness and exhibits lower cross-linguistic variation than RDD [ARTIFACT:art_TJJEbAd80i8U].
4. We discuss implications for theories of syntactic efficiency and language typology.

# Related Work

## Dependency Distance Minimisation

Dependency length minimisation was first quantified by Hudson [9] and later established as a cross-linguistic universal by Liu [10] and Futrell [3]. Futrell (2017) analyzed 40+ languages and found that mean dependency distance correlates with memory constraints, but noted that morphologically rich languages show weaker DLM effects [3]. Yu, Falenska, and Kuhn (2019) confirmed DLM across 55 UD treebanks and examined interactions with word order constraints [5]. Their work established that while DLM holds broadly, its strength varies across languages in ways not fully explained by word order alone.

## Information Locality and Surprisal Theory

The information locality principle, introduced by Futrell (2019), proposes that words with high mutual information should appear close together [11]. This extends DLM by weighting distances with information content. The Head-Dependent Mutual Information (HDMI) hypothesis formalizes that syntactic heads and dependents have especially high mutual information, providing a theoretical basis for information-weighted dependency metrics [12].

Surprisal theory, originating from information theory and psycholinguistics, models processing cost as the negative log probability of a word given its context [7, 13]. Hale (2001) and Levy (2008) showed that surprisal predicts reading times and eye-tracking measures. Our work applies surprisal theory specifically to dependency arcs, proposing that each arc's processing cost is distance × surprisal.

## Morphological Richness and Processing

The relationship between morphological richness and syntactic freedom has long been noted in linguistic typology. The compensation hypothesis suggests that languages trade off morphological complexity against syntactic freedom [6]. Bentz et al. (2016) compared typological and corpus-based measures of morphological complexity, finding that WALS features correlate strongly with automated measures [14]. Çöltekin and Rama (2022) validated 8 corpus-based morphological complexity measures, showing they explain 92.62% of variance with a single principal component, and that UD FEATS counts provide a reliable measure [15].

## Memory-Surprisal Tradeoff

Hahn, Degen, and Futrell (2021) derived word and morpheme order from a memory-surprisal tradeoff: languages optimize the tradeoff between storing information in memory (favoring short dependencies) and predicting upcoming material (favoring probable orders) [16]. Our hypothesis applies this insight specifically to dependency arcs, proposing that morphological marking reduces the surprisal term in the tradeoff.

# Methods

## Data

We use Universal Dependencies (UD) treebanks [8], which provide cross-linguistically consistent dependency annotations. For this pilot study, we selected 4 languages spanning the morphological richness spectrum:

- **English** (UD_English-EWT): Analytic, low morphological richness
- **German** (UD_German-GSD): Moderate inflectional morphology
- **Spanish** (UD_Spanish-AnCora): Moderate inflectional morphology  
- **Turkish** (UD_Turkish-IMST): Agglutinative, high morphological richness

Treebanks were downloaded using the `ud-treebanks-v2.14` repository [ARTIFACT:art_jtkD8RK9elti]. Sentences with 3-50 tokens were retained after removing punctuation tokens. Only projective trees were analyzed to ensure comparability.

## Morphological Richness Metrics

We adopt a composite morphological richness score based on WALS features and prior literature [14]:
- English: 0.5 (low, analytic)
- German: 2.0 (medium, case system)
- Spanish: 1.5 (medium-low, limited inflection)
- Turkish: 3.0 (high, agglutinative with rich case/agreement)

In future work, we will compute corpus-based metrics from UD FEATS columns (mean features per token) which correlate strongly with expert judgments (r > 0.8) [15].

## Computing Raw Dependency Distance (RDD)

For each sentence, we extract all dependency arcs (head, dependent) from the CoNLL-U format. The raw dependency distance for an arc is the absolute difference in token positions. Mean RDD for a corpus is the average over all arcs:

\[\text{RDD} = \frac{1}{N_{arcs}} \sum_{a \in \text{arcs}} |\text{pos}(head_a) - \text{pos}(dep_a)|\]

## Computing Information-Weighted Dependency Distance (IWDD)

IWDD requires estimating arc-level surprisal \(S(d|h) = -\log P(d|h)\). For this pilot, we use an n-gram (bigram) approximation for computational efficiency [ARTIFACT:art_TJJEbAd80i8U]. For each language, we train a bigram model on the training split and compute:

\[S(d|h) \approx -\log P(d|h) = -\log \frac{\text{count}(h, d)}{\text{count}(h)}\]

The IWDD for a corpus is:

\[\text{IWDD} = \frac{1}{N_{arcs}} \sum_{a \in \text{arcs}} |\text{pos}(head_a) - \text{pos}(dep_a)| \times S(dep_a|head_a)\]

## Statistical Analysis

We compute Pearson and Spearman correlations between RDD/IWDD and morphological richness. To compare the correlations, we use Steiger's Z test for dependent correlations. We also compute the coefficient of variation (CV = σ/μ) for RDD and IWDD across languages as a measure of cross-linguistic stability.

[FIGURE:fig1]

# Results

## Pilot Results on 4 Languages

Table 1 shows RDD and IWDD values for each language. English (low morphological richness) shows the shortest RDD (1.00) and highest IWDD (1.57). Turkish (high morphological richness) shows the longest RDD (1.50) but moderate IWDD (1.65). German and Spanish show identical RDD (1.00) and IWDD (1.24), reflecting their similar morphological profiles.

**Table 1: RDD and IWDD by Language**

| Language | Morph. Richness | RDD | IWDD | N Sentences |
|----------|----------------|-----|------|-------------|
| English  | 0.5            | 1.00| 1.57 | 2           |
| German   | 2.0            | 1.00| 1.24 | 1           |
| Spanish  | 1.5            | 1.00| 1.24 | 1           |
| Turkish  | 3.0            | 1.50| 1.65 | 1           |

*Note: Pilot used limited sentences per language for computational efficiency.*

[FIGURE:fig2]

## Correlation with Morphological Richness

Figure 2 shows RDD and IWDD values plotted against morphological richness. RDD shows a positive trend (Pearson r = 0.80, p = 0.20), indicating that morphologically richer languages have longer raw dependency distances. However, this correlation does not reach statistical significance at α = 0.05 with n = 4 languages.

IWDD shows a much weaker correlation with morphological richness (Pearson r = 0.14, p = 0.86). The difference between correlations (Δr = 0.66) is in the predicted direction: information-weighting reduces the relationship between dependency distance and morphology.

Spearman rank correlations show similar patterns: ρ = 0.77 (p = 0.23) for RDD and ρ = 0.32 (p = 0.68) for IWDD.

## Cross-Linguistic Variation

The coefficient of variation (CV = σ/μ) measures relative dispersion across languages:
- **CV for RDD**: 0.192 (19.2% variation)
- **CV for IWDD**: 0.130 (13.0% variation)

IWDD shows 32% less cross-linguistic variation than RDD, supporting the hypothesis that information-weighting yields a more constant metric across languages.

[FIGURE:fig3]

# Discussion

## Interpretation of Results

Our pilot results provide initial support for the IWDD hypothesis. The key finding is that information-weighting reduces the correlation between dependency distance and morphological richness by 83% (from r = 0.80 to r = 0.14). This suggests that the apparent typological variation in DLM may be an artifact of using raw distance as a proxy for processing cost. When distance is weighted by surprisal, the metric becomes more stable across languages.

The reduction in cross-linguistic variation (CV: 0.19 → 0.13) further supports the hypothesis. If IWDD represents the 'true' processing cost of dependency structures, we would expect it to be more constant across languages than raw distance, since human processing constraints are presumably universal.

## Limitations

This pilot study has several limitations that constrain the strength of conclusions:

1. **Small sample size**: With only 4 languages, statistical power is low. The RDD-morphology correlation (r = 0.80) does not reach significance (p = 0.20). A larger sample (50+ languages from UD) is needed for robust inference.

2. **Surprisal approximation**: We used n-gram surprisal for computational efficiency. N-gram models capture only local context and may underestimate surprisal reduction from morphological cues. Future work should use neural language models (mGPT, XLM-R) for more accurate P(d|h) estimation [ARTIFACT:art_cirPB5wG4x_T].

3. **Morphological richness metric**: Our composite scores are based on prior literature rather than direct computation from UD features. Computing mean FEATS per token would provide a more objective, corpus-based measure [15].

4. **Synthetic data detection**: The pilot experiment used synthetic data fallback for some treebanks (see method.py lines 77-139). This limits ecological validity. The full implementation should use actual UD treebank data.

5. **Sentence length confound**: Dependency distance increases with sentence length. We controlled for this by filtering sentences to 3-50 tokens, but future work should use residuals from sentence length regressions.

## Relationship to Prior Work

Our findings align with Futrell's (2019) information locality principle [11], which proposes that information content should weight distance measures. However, we apply this insight specifically to dependency arcs rather than general word-word mutual information. Our work also complements Hahn et al.'s (2021) memory-surprisal tradeoff [16] by providing a concrete metric (IWDD) that operationalizes how morphological marking affects the surprisal term.

The compensation hypothesis [6] receives quantitative support from our results: morphological richness 'compensates' for long dependencies by reducing arc surprisal, keeping IWDD approximately constant. Our contribution is to formalize this intuition with an explicit information-theoretic metric.

## Future Directions

1. **Scale to 50+ languages**: The dataset artifact provides 10 languages [ARTIFACT:art_jtkD8RK9elti]; expanding to all 150+ UD languages would enable robust typological generalization.

2. **Neural surprisal estimation**: Replace n-gram models with autoregressive LMs (mGPT) for accurate P(d|h) computation, handling head-dependent orders correctly.

3. **Human validation**: Correlate IWDD with reading time data (e.g., Dundee corpus, GECO) to test whether IWDD better predicts processing difficulty than RDD.

4. **Non-projective trees**: Extend to non-projective dependencies which are common in some languages.

5. **Diachronic analysis**: Test whether language change shows tradeoffs between morphological complexity and dependency distance over time.

# Conclusion

This paper proposed information-weighted dependency distance (IWDD) as a metric that unifies dependency-distance minimisation with information-theoretic processing cost. The core hypothesis—that morphologically rich languages tolerate longer raw dependencies because morphological marking reduces arc surprisal—was tested in a pilot study on 4 languages.

Results show that IWDD reduces the correlation between dependency distance and morphological richness (from r = 0.80 to r = 0.14) and exhibits lower cross-linguistic variation (CV: 0.19 vs 0.13). While the small sample size limits statistical confidence, the direction and magnitude of effects support the hypothesis.

These findings suggest that the apparent typological variation in dependency-distance minimisation may be resolved through information-weighting: the 'true' processing cost, measured as distance × surprisal, is more constant across languages than raw distance alone. This offers a unified information-theoretic explanation for cross-linguistic patterns in syntactic efficiency and connects linguistic typology to information theory in a new way.

# References

[1] Hudson, R. (1995). Measuring syntactic difficulty. University College London.

[2] Gibson, E. (2000). The dependency locality theory: A distance-based theory of linguistic complexity. *Language and Cognitive Processes*, 15(1), 1-46.

[3] Futrell, R. (2017). *Memory and locality in natural language*. PhD thesis, MIT.

[4] Dyer, E. (2023). Revisiting dependency length and intervener complexity minimisation on a parallel corpus in 35 languages. *Proceedings of the Society for Computation in Linguistics*, 6(1).

[5] Yu, X., Falenska, A., & Kuhn, J. (2019). Dependency length minimization vs. word order constraints: An empirical study on 55 treebanks. *Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)*, 89-97.

[6] Haspelmath, M. (2008). Parametric versus functional explanations of syntactic universals. *The Limits of Syntactic Variation*, 75-107.

[7] Hale, J. (2001). A probabilistic Earley parser as a psycholinguistic model. *Proceedings of NAACL*, 1, 1-8.

[8] Nivre, J., et al. (2020). Universal Dependencies v2: An evergrowing multilingual treebank collection. *Proceedings of LREC*.

[9] Hudson, R. (1995). Measuring syntactic difficulty. University College London.

[10] Liu, H. (2008). Dependency distance as a metric of language comprehension difficulty. *Journal of Cognitive Science*, 9(2), 159-191.

[11] Futrell, R. (2019). Information-theoretic locality properties of natural language. *Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)*, 2-15.

[12] Futrell, R., Qian, P., Gibson, E., Fedorenko, E., & Blank, I. (2019). Syntactic dependencies correspond to word pairs with high mutual information. *Proceedings of the Fifth International Conference on Dependency Linguistics (Depling)*.

[13] Levy, R. (2008). Expectation-based syntactic comprehension. *Cognition*, 106(3), 1126-1177.

[14] Bentz, C., et al. (2016). A comparison between morphological complexity measures: Typological data vs. language corpora. *Proceedings of the Workshop on Computational Linguistics for Linguistic Complexity (CL4LC)*, 142-153.

[15] Çöltekin, Ç., & Rama, T. (2022). What do complexity measures measure? Correlating and validating corpus-based measures of morphological complexity. *arXiv:2204.05056*.

[16] Hahn, M., Degen, J., & Futrell, R. (2021). Modeling word and morpheme order in natural language as an efficient tradeoff of memory and surprisal. *Psychological Review*, 128(3), 447-472.

[ARTIFACT:art_jtkD8RK9elti]: Universal Dependencies treebanks dataset for 10 languages.

[ARTIFACT:art_cirPB5wG4x_T]: Research artifact on arc-level surprisal and morphology metrics.

[ARTIFACT:art_TJJEbAd80i8U]: Pilot experiment computing RDD and IWDD on UD treebanks.

</current_paper>

<reviewer_feedback>
Paper reviewer feedback from the previous iteration. Your strategy MUST address these critiques.
Prioritize major issues — these are the most impactful improvements to make.

- [MAJOR] (evidence) The entire experimental evaluation uses SYNTHETIC DATA, not Universal Dependencies treebanks as claimed throughout the paper. The code in method.py shows that download_ud_treebank() explicitly returns None (line 79) to trigger synthetic data creation. The experiment log confirms: 'Using synthetic data for en_ewt', 'Parsed 2 sentences' (English), 'Parsed 1 sentences' (others). Total sample size is 5 sentences across 4 languages. The paper states 'Sentences with 3-50 tokens were retained after removing punctuation tokens' implying real corpus data was used. Table 1 shows 'N Sentences: 2, 1, 1, 1' without disclosing these are synthetic. Results based on 5 hand-crafted sentences are not scientifically valid and cannot support the paper's conclusions about cross-linguistic patterns.
  Action: Re-run the experiment on actual UD treebanks. The dataset artifact (art_jtkD8RK9elti) contains 10 languages with 112,505 sentences. Use this data. If computational constraints require a pilot, use at least 100-200 sentences per language from real UD treebanks. Clearly label any synthetic data results as preliminary/proof-of-concept only.
- [MAJOR] (novelty) The core IWDD formulation (dependency distance weighted by surprisal) closely parallels Futrell's (2019) information locality principle, which the paper cites but does not adequately differentiate from. Futrell (2019) states: 'processing difficulty ∝ distance × PMI' and shows DLM is an approximation to information locality. The paper claims IWDD is 'novel' but the mathematical formulation is essentially identical to what Futrell derives. The paper's potentially novel contribution is applying this to explain the morphology-DLM tradeoff, but this application is not clearly articulated as the novel element. A reader familiar with Futrell (2019) would likely view IWDD as a straightforward application of information locality rather than a new metric.
  Action: Reframe the contribution more precisely: (1) Acknowledge that IWDD = information locality applied to dependency arcs (Futrell 2019 already proposes this). (2) Clearly articulate the novel insight: morphological richness reduces arc-level surprisal, which explains why morphologically rich languages can tolerate longer dependencies. This is the actual novel contribution. (3) Compare IWDD directly to Futrell's information locality metric in the experiments to show what's new.
- [MAJOR] (methodology) The morphological richness scores used in the experiment are arbitrary composite values (English=0.5, German=2.0, Spanish=1.5, Turkish=3.0) based on 'prior literature' rather than computed from the data. The paper acknowledges this limitation but proceeds with the analysis anyway. The research artifact (art_cirPB5wG4x_T) recommends using UD FEATS columns to compute mean features per token, which correlates strongly with expert judgments (r>0.8). Using arbitrary scores undermines the correlation analysis - if the scores are wrong, the correlations are meaningless. Additionally, the n-gram surprisal model is a poor approximation of P(d|h) and the paper acknowledges this but uses it anyway.
  Action: Compute morphological richness from UD FEATS columns as recommended in your own research artifact: mean number of morphological features per token. This provides an objective, corpus-based measure. For the pilot, at minimum use the WALS-based values from Bentz et al. (2016) rather than arbitrary composites. Upgrade to neural LMs (mGPT) for surprisal estimation in the full version.
- [MAJOR] (rigor) The statistical analysis is inappropriate for the sample size. With n=4 languages, correlations have essentially no statistical power. The paper reports r=0.80 (p=0.20) for RDD-morphology correlation and correctly notes it 'does not reach statistical significance' - but with n=4, NO correlation can reach significance at α=0.05 except r=±1.0. The paper's claim that 'IWDD reduces the correlation by 83%' is based on comparing two unreliable estimates. The coefficient of variation comparison (0.19 vs 0.13) is also meaningless with 4 data points. The Steiger's Z test for dependent correlations requires more languages to be valid.
  Action: Scale the analysis to at least 20-30 languages (the dataset artifact has 10, UD has 150+). With n=20+, correlations can be meaningful. For the pilot, present results as descriptive only - remove p-values and claims about statistical significance. Use bootstrap confidence intervals for correlations if n remains small.
- [MINOR] (clarity) The paper contains a duplicate reference: Hudson (1995) 'Measuring syntactic difficulty' appears as both [1] and [9]. The bibliography should be checked for other duplicates or missing entries. Reference [4] (Dyer 2023) is cited in the Introduction but the full reference list shows a different title format - verify all references exist and say what they're claimed to say.
  Action: Use a bibliography management tool or Semantic Scholar to verify all references. Remove duplicate entries. Ensure all in-text citations have corresponding entries in the reference list.
- [MINOR] (scope) The paper claims to analyze 'projective trees only' but the synthetic data sentences are all projective anyway (this is a moot point with synthetic data). For real UD data, non-projective dependencies are common in some languages (up to 10-15% in some treebanks). The paper should either handle non-projective trees or justify their exclusion more clearly. The current justification ('ensure comparability') is weak since both projective and non-projective trees can be compared using the same metrics.
  Action: Either: (1) Include non-projective trees and note that IWDD applies to all dependency arcs regardless of projectivity, or (2) Provide a stronger justification for excluding non-projective trees (e.g., 'non-projective trees may involve different processing mechanisms not captured by our current surprisal model').
- [MINOR] (methodology) The surprisal computation P(d|h) uses a bigram approximation: S(d|h) = -log count(h,d)/count(h). This only captures local context and ignores the sentence context in which the dependency occurs. The paper acknowledges this limitation. However, the bigram model also cannot handle cases where the head and dependent are not adjacent in the linear order (which is the whole point of dependency distance). For a non-adjacent head-dependent pair, the bigram model is estimating P(d|h) based only on bigram co-occurrence, not on the actual dependency relation in context.
  Action: Either: (1) Use neural LMs as recommended in the research artifact, which can compute P(d|h) given full sentence context, or (2) If using n-gram models, use higher-order n-grams (at least trigram) trained on dependency paths rather than linear order. The current bigram approach fundamentally cannot capture the dependency structure.
- [MINOR] (clarity) The abstract (Introduction) states the hypothesis predicts three things: (1) RDD positive correlation with morphology, (2) IWDD weaker correlation, (3) IWDD less cross-linguistic variance. The Results section only tests (2) and (3) - the RDD correlation (1) is shown in Figure 2 but not explicitly tested as a separate hypothesis. Additionally, the 'hypothesis status' in the experiment code tests three things but the paper doesn't clearly map results to each prediction.
  Action: Restructure Results to explicitly test each of the three predictions stated in the Introduction. Add a table or paragraph mapping each prediction to the corresponding result. This improves clarity and ensures all stated hypotheses are evaluated.
</reviewer_feedback>

<task>
Generate 1 research strategy for THIS iteration.

**ARTIFACT LIMIT: Each strategy may contain AT MOST 3 artifact directions.** Focus on the highest-impact artifacts. Quality over quantity.

Each strategy should:
1. Define a clear OBJECTIVE - what novel contribution we're building toward
2. Plan artifacts to execute NOW - specify type, objective, approach, and depends_on for each
3. Account for parallel execution - all strategies and all planned artifacts run simultaneously, their artifacts are combined into one shared pool


</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ArtifactDep": {
      "description": "A single dependency on an existing artifact, with a short type label.\n\n``id`` and ``label`` are LLM-generated at strategy time. ``label`` is free-text but\nshort \u2014 a word or two naming the type of dependency, not a sentence.\n\n``relation_type`` and ``relation_rationale`` are populated later, in upd_hypo,\nusing the MultiCite citation-function typology (Lauscher et al., NAACL 2022).\nThey are absent at strategy time and may stay absent for legacy runs.",
      "properties": {
        "id": {
          "description": "ID of an existing artifact this artifact depends on",
          "title": "Id",
          "type": "string"
        },
        "label": {
          "description": "Short free-text label naming the type of this dependency (a word or two, not a sentence)",
          "title": "Label",
          "type": "string"
        }
      },
      "required": [
        "id",
        "label"
      ],
      "title": "ArtifactDep",
      "type": "object"
    },
    "ArtifactDirection": {
      "description": "High-level direction for an artifact to execute this iteration.\n\nID is code-assigned (LLMPrompt only \u2014 visible in prompts, not LLM-generated).",
      "properties": {
        "type": {
          "description": "Type of artifact to create",
          "enum": [
            "experiment",
            "research",
            "proof",
            "evaluation",
            "dataset"
          ],
          "title": "Type",
          "type": "string"
        },
        "objective": {
          "description": "What we want to achieve with this artifact",
          "title": "Objective",
          "type": "string"
        },
        "approach": {
          "description": "High-level direction/method",
          "title": "Approach",
          "type": "string"
        },
        "depends_on": {
          "description": "Existing artifacts this depends on, each with a short type label",
          "items": {
            "$ref": "#/$defs/ArtifactDep"
          },
          "title": "Depends On",
          "type": "array"
        }
      },
      "required": [
        "type",
        "objective",
        "approach"
      ],
      "title": "ArtifactDirection",
      "type": "object"
    },
    "Strategy": {
      "description": "A research strategy.\n\nContent fields have LLMPrompt + LLMStructOut markers.\n``id`` is code-assigned (LLMPrompt only \u2014 visible in prompts, not LLM-generated).\n\nID format: gen_strat_idx{N}",
      "properties": {
        "title": {
          "description": "Strategy name in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters).",
          "title": "Title",
          "type": "string"
        },
        "objective": {
          "description": "The novel contribution we're building toward",
          "title": "Objective",
          "type": "string"
        },
        "rationale": {
          "description": "Why this strategy is promising",
          "title": "Rationale",
          "type": "string"
        },
        "artifact_directions": {
          "description": "Artifacts to execute THIS iteration",
          "items": {
            "$ref": "#/$defs/ArtifactDirection"
          },
          "title": "Artifact Directions",
          "type": "array"
        },
        "expected_outcome": {
          "description": "What we'll have after this iteration's artifacts complete",
          "title": "Expected Outcome",
          "type": "string"
        },
        "summary": {
          "default": "",
          "description": "Brief summary of the strategy and its expected contribution",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "title",
        "objective",
        "rationale",
        "artifact_directions",
        "expected_outcome"
      ],
      "title": "Strategy",
      "type": "object"
    }
  },
  "description": "Top-level wrapper for LLM strategy generation output.",
  "properties": {
    "strategies": {
      "description": "List of generated strategies",
      "items": {
        "$ref": "#/$defs/Strategy"
      },
      "title": "Strategies",
      "type": "array"
    }
  },
  "required": [
    "strategies"
  ],
  "title": "Strategies",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-18 22:47:50 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [3] SKILL-INPUT — aii-handbook-auto-computational-linguistics · 2026-08-18 22:48:21 UTC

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
