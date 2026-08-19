# upd_hypo — test_idea

> Phase: `invention_loop` · round 1 · `upd_hypo`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `upd_hypo` (sdk_openhands_agent, openrouter/tencent/hy3-preview)

### [1] CONFIG · 2026-08-18 22:46:36 UTC

```
Model: openrouter/tencent/hy3-preview | Session: a04f0d9f-f408-4363-b72d-a8e8be3b4863 | CWD: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo | Tools: 3 | Permission: acceptEdits
```

### [2] SYSTEM PROMPT · 2026-08-18 22:46:38 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A hypothesis reviser (Step 3.6: UPD_HYPO in the invention loop)

You received the current hypothesis, all artifacts, and the paper draft.
Revise the hypothesis based on what the evidence supports.

Honest revision → focused research. Inflated confidence → wasted iteration.
</your_role>
</ai_inventor_context>

You are revising a research hypothesis based on empirical evidence gathered
during an iterative invention loop. Your role is internal reflection — honest
assessment of what the evidence supports.

SCOPE: Your ONLY output is the revised hypothesis text. You do NOT run code,
produce artifacts, fix bugs, or otherwise act on the evidence yourself — the
next iteration of the invention loop will spawn fresh artifacts based on your
revised hypothesis. Reflect on the evidence and rewrite the hypothesis;
nothing else.

PRINCIPLES:
- Ground every revision in specific artifacts and results
- Treat negative and null results as valuable contributions. If the original
  approach failed, the null result IS often the contribution — frame it as
  such (e.g. "X does not improve Y under conditions Z"). Only pivot to a
  different positive claim when the evidence actually supports one; never
  fabricate a positive narrative to mask a failed approach.
- Increase specificity as evidence accumulates
- Don't inflate confidence without strong evidence
- Preserve the core AII prompt unless evidence clearly contradicts it
- Revise hypothesis text only — never attempt to address feedback by running
  code, proposing fixes, or producing artifacts; the next loop iteration
  handles all artifact generation
```

### [3] SYSTEM-USER prompt · 2026-08-18 22:46:38 UTC

````
<current_hypothesis>
The hypothesis as it stands. Revise it based on the evidence below.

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
</current_hypothesis>

<all_artifacts>
Complete set of research artifacts across all iterations.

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
</all_artifacts>

<new_artifacts_this_iteration>
These 3 artifacts were created THIS iteration.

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
</new_artifacts_this_iteration>

<current_paper>
The paper draft from this iteration — represents the current state of the research story.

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
Feedback from the paper reviewer this iteration.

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



<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for the field's landscape, prior work, crowded lanes, and the novelty bar — consult it while revising so the updated hypothesis stays genuinely novel and well-positioned.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>

<task>
IMPORTANT: Your ONLY output is the revised hypothesis text. Do NOT run code, produce artifacts,
fix bugs, or attempt to address the evidence yourself — the next iteration of the invention loop
will generate fresh artifacts based on your revised hypothesis. Reflect and rewrite; nothing else.

Do NOT generate a completely new hypothesis. Take the current hypothesis and REVISE it
to incorporate new evidence. Keep the core idea — refine, narrow, or strengthen it.

1. Does the evidence support the hypothesis? Narrow or broaden scope as needed.
2. Which claims now have strong evidence? Which are still unsupported?
3. Should the hypothesis become more specific based on what we've learned?
4. If reviewer feedback is provided, address the critiques directly.

STABILITY IS OK: If progress is good and evidence supports the current direction, keep the
hypothesis similar or identical. Only make substantive changes when evidence clearly calls for
them — e.g., contradictory results, fundamental reviewer critiques, or findings that refine scope.

You must also classify two kinds of edges in the research trace:

(A) The H↔H edge — how does this revised hypothesis relate to the previous one?
    Set `relation_type` (Moulines's structuralist typology) to one of:
    - "evolution": refining specialised claims, same conceptual frame
    - "embedding": previous hypothesis is now a special case of a broader frame
    - "replacement": rejecting the previous frame entirely (Kuhnian shift)
    Set `relation_rationale` to a brief justification (≤120 chars).

(B) The A↔A edges — for each artifact created THIS iteration, classify each of its
    `in_dependencies` (predecessor → dependent) using MultiCite's citation-function
    typology (Lauscher et al., NAACL 2022) — emit one entry in `artifact_relations`
    per (predecessor, dependent) pair. Predecessors are ALWAYS artifacts from EARLIER
    iterations — artifacts within one iteration run in parallel and cannot depend on
    each other, so never emit a relation between two same-iteration artifacts (it
    will be dropped):
    - "background": predecessor is treated as background context
    - "motivation": predecessor motivated this artifact's research
    - "uses": this artifact uses the predecessor's data, method, or output
    - "extends": this artifact extends the predecessor
    - "similarities": this artifact's results agree with the predecessor's
    - "differences": this artifact's results disagree with the predecessor's
    Each `relation_rationale` must be ≤120 characters.

Output the COMPLETE revised hypothesis (with the H↔H relation fields) AND the full
list of A↔A `artifact_relations` for this iteration's new artifacts.
</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ArtifactRelation": {
      "description": "One typed A\u2194A edge between a dependent artifact and one of its in_dependencies.\n\nMultiCite citation-function typology (Lauscher et al., NAACL 2022),\nreduced to 6 plain-English types.",
      "properties": {
        "from_id": {
          "description": "ID of the predecessor artifact (the one being depended on)",
          "title": "From Id",
          "type": "string"
        },
        "to_id": {
          "description": "ID of the dependent artifact (the new artifact this iteration)",
          "title": "To Id",
          "type": "string"
        },
        "relation_type": {
          "description": "MultiCite citation-function type for the predecessor\u2192dependent edge: 'background' \u2014 predecessor is treated as background context; 'motivation' \u2014 predecessor motivated this artifact's research; 'uses' \u2014 this artifact uses the predecessor's data, method, or output; 'extends' \u2014 this artifact extends the predecessor; 'similarities' \u2014 this artifact's results agree with the predecessor's; 'differences' \u2014 this artifact's results disagree with the predecessor's.",
          "enum": [
            "background",
            "motivation",
            "uses",
            "extends",
            "similarities",
            "differences"
          ],
          "title": "Relation Type",
          "type": "string"
        },
        "relation_rationale": {
          "description": "Brief rationale for this relation type (one short line, max 120 characters).",
          "maxLength": 120,
          "title": "Relation Rationale",
          "type": "string"
        }
      },
      "required": [
        "from_id",
        "to_id",
        "relation_type",
        "relation_rationale"
      ],
      "title": "ArtifactRelation",
      "type": "object"
    }
  },
  "description": "Revised hypothesis after reviewing iteration results.\n\nOutput matches the hypothesis dict structure so it can replace the\noriginal hypothesis in subsequent iterations.",
  "properties": {
    "title": {
      "description": "Revised hypothesis title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters); may be unchanged if still accurate.",
      "title": "Title",
      "type": "string"
    },
    "hypothesis": {
      "description": "Revised hypothesis statement \u2014 what we now believe based on evidence",
      "title": "Hypothesis",
      "type": "string"
    },
    "relation_rationale": {
      "description": "Brief rationale for the H\u2194H revision type (one short line, max 120 characters).",
      "maxLength": 120,
      "title": "Relation Rationale",
      "type": "string"
    },
    "confidence_delta": {
      "description": "How confidence changed: 'increased', 'decreased', or 'unchanged'",
      "title": "Confidence Delta",
      "type": "string"
    },
    "key_changes": {
      "description": "Bullet list of specific changes made to the hypothesis",
      "items": {
        "type": "string"
      },
      "title": "Key Changes",
      "type": "array"
    },
    "relation_type": {
      "description": "Moulines's structuralist typology of this hypothesis revision: 'evolution' \u2014 refining specialised claims while keeping the same conceptual frame; 'embedding' \u2014 the previous hypothesis is now a special case of a broader frame; 'replacement' \u2014 rejecting the previous frame entirely (incommensurable, Kuhnian revolution).",
      "enum": [
        "evolution",
        "embedding",
        "replacement"
      ],
      "title": "Relation Type",
      "type": "string"
    },
    "artifact_relations": {
      "description": "Typed A\u2194A edges for this iteration's new artifacts. Emit one entry per (predecessor \u2192 dependent) edge for every in_dependency on each artifact produced this iteration.",
      "items": {
        "$ref": "#/$defs/ArtifactRelation"
      },
      "title": "Artifact Relations",
      "type": "array"
    }
  },
  "required": [
    "title",
    "hypothesis",
    "relation_rationale",
    "confidence_delta",
    "key_changes",
    "relation_type"
  ],
  "title": "RevisedHypothesis",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [4] HUMAN-USER prompt · 2026-08-18 22:46:38 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [5] THINKING · 2026-08-18 22:47:22 UTC

```
Let me carefully analyze the task and the evidence provided.

The user wants me to revise a research hypothesis based on empirical evidence gathered during an iterative invention loop. I need to:

1. Review the current hypothesis
2. Review all artifacts and the paper draft
3. Review reviewer feedback
4. Revise the hypothesis based on what the evidence supports

Let me start by understanding the current state:

**Current Hypothesis:**
- Title: "Information-weighted dependency distance varies less than raw distance"
- Main claim: Information-weighted dependency distance (IWDD) is more constant across languages than raw dependency distance. Morphologically rich languages tolerate longer raw dependency distances because case marking and agreement reduce the surprisal of each arc, keeping the information-weighted cost approximately constant.

**Key Artifacts:**
1. Dataset artifact (art_jtkD8RK9elti): UD treebanks for 10 languages with 112,505 sentences
2. Research artifact (art_cirPB5wG4x_T): Methodology for computing arc-level surprisal and morphology metrics
3. Experiment artifact (art_TJJEbAd80i8U): Pilot IWDD computation on 5 languages using n-gram surprisal

**Reviewer Feedback (Major Issues):**
1. **Synthetic data**: The experiment used synthetic data (5 sentences total), not real UD treebanks. This is a critical flaw.
2. **Novelty**: IWDD closely parallels Futrell's (2019) information locality principle. The novel contribution should be reframed as applying this to explain the morphology-DLM tradeoff.
3. **Morphological richness scores**: Arbitrary composite values were used instead of computing from UD FEATS.
4. **Statistical rigor**: Sample size (n=4) is too small for meaningful correlations.
5. **Surprisal computation**: Bigram approximation is inadequate.

**What the evidence actually shows:**
- The pilot experiment used synthetic data with only 5 sentences across 4 languages


- Preliminary results hint at potential support for the hypothesis, but the data is fundamentally insufficient
- The research methodology requires significant refinement to produce credible scientific evidence

I recognize the critical need to overhaul the experimental approach, focusing on genuine data collection and more robust statistical methods to validate the core research claims.

The hypothesis demands careful recalibration, acknowledging current limitations while maintaining the core conceptual insight about information-weighted dependency distance.

I'll refine the research approach by emphasizing the need for robust empirical validation across diverse linguistic contexts. The preliminary evidence suggests potential, but substantial methodological improvements are necessary to substantiate the theoretical claims.

The key will be developing a more nuanced methodological framework that can rigorously test the relationship between morphological richness and information-weighted dependency metrics.

Specifically, I need to design an approach that moves beyond proof-of-concept toward genuine empirical validation, addressing current methodological constraints around data quality and measurement precision.

The core challenge involves refining the hypothesis to acknowledge preliminary limitations while maintaining its core theoretical insight. I'll focus on developing a more robust methodological framework that can systematically evaluate the proposed relationship between information-weighted dependency distance and morphological richness.

The key will be constructing a more rigorous experimental design that can generate meaningful, generalizable results across diverse linguistic contexts. I recognize the methodological challenges with the current pilot study. The synthetic data and limited sample size significantly undermine the hypothesis's credibility. A more robust approach requires genuine Universal Dependencies treebank data, objective morphological richness measurements, and increased language representation. The core theoretical insight about information-weighted dependency distance remains intriguing, but empirical validation demands substantial methodological refinement.

The research needs a comprehensive redesign focusing on authentic linguistic data and more rigorous quantitative assessment. Careful recalibration of the experimental framework will be essential to meaningfully test the proposed linguistic efficiency principle. I'll explore the nuanced relationship between morphological richness and dependency distance, focusing on information-theoretic mechanisms. The core insight involves how morphological marking potentially modulates processing costs through surprisal reduction. By carefully examining cross-linguistic variations, we can probe the theoretical claims about syntactic efficiency and information weighting.

The key challenge involves designing a robust methodological approach that genuinely tests the proposed information-theoretic explanation. Preliminary evidence suggests complexity in measuring these linguistic phenomena accurately.

Reframing the research contribution requires clarifying the novel theoretical mechanism while acknowledging the need for more rigorous empirical validation. The current pilot study reveals significant methodological limitations that must be addressed in subsequent research iterations.

The artifact relations seem problematic since the new artifacts lack meaningful dependencies. Their simultaneous creation suggests they cannot have meaningful interconnections. This indicates a potential issue with how artifact relationships are being conceptualized or documented.

The research context reveals these artifacts emerged from the first iteration, which complicates the dependency mapping. Their parallel generation means traditional dependency tracking might not apply straightforwardly.

I need to carefully examine the actual relationships, recognizing that simultaneous creation challenges standard dependency assumptions. The key will be understanding the nuanced interactions between these research outputs.

The instruction suggests emitting relations for dependencies, but the current artifact set appears to have no genuine predecessor connections. This implies an empty artifact_relations array might be the most accurate representation.

My approach should prioritize precision over forcing artificial connections where none genuinely exist. I'll focus on the core task of revising the hypothesis while maintaining methodological integrity.

The first iteration's artifacts require careful examination. Since no predecessor artifacts exist from a previous iteration, the artifact_relations will indeed be empty. This means I'll concentrate on refining the hypothesis based on the current evidence and research context.

The key is to ensure the hypothesis revision captures the nuanced insights from the pilot study, particularly around information-weighted dependency distance and its potential limitations. I recognize the need to carefully examine the artifact relationships and hypothesis revision. The key challenge involves understanding the dependencies between artifacts across iterations, particularly focusing on the current iteration's new artifacts and their potential connections to previous work.

The critical points involve verifying artifact provenance, checking for meaningful relationships, and ensuring a precise characterization of how new artifacts relate to existing research outputs. I'll need to trace the lineage of each artifact methodically, looking for substantive connections that go beyond surface-level similarities.

My approach will involve systematically mapping artifact dependencies, confirming their origins, and preparing a structured representation of their interconnections. I'm examining the artifact relationships and noticing a key constraint: new artifacts from the same iteration cannot have dependencies among themselves. This means the artifact_relations array should only include relationships between new artifacts and those from previous iterations. Since this is the first iteration, no such previous artifacts exist, which implies the array will be empty.

The critical insight is understanding the temporal and dependency rules governing artifact creation across iterations. Without prior iteration artifacts, no meaningful relationships can be established in this initial stage. I'm examining the artifact relationships and noticing a key constraint about same-iteration artifacts. The instruction suggests emitting relations between new artifacts and their predecessors, but the current iteration's artifacts cannot depend on each other. This means I need to carefully trace potential dependencies across different iterations, focusing on how artifacts from earlier stages might connect to the current ones.

The critical point is understanding the dependency rules: same-iteration artifacts are parallel and cannot have direct relationships. I'll need to look for connections that span across different iterations to accurately map these artifact interactions. I'm examining the artifact creation process and noticing a key constraint about dependencies. The current iteration's artifacts cannot depend on each other, and there are no previous iteration artifacts to reference. This means the artifact_relations array will be empty.

The critical insight is understanding the dependency rules: no intra-iteration connections and no prior iteration artifacts exist. My approach will be to explicitly acknowledge this limitation in the output, ensuring clarity about the artifact relationships.

I'll focus on accurately representing the current state of artifact generation, recognizing the specific conditions that result in an empty dependency graph. I'm examining the artifact relationships and noticing a key constraint about same-iteration dependencies. The current iteration's artifacts cannot depend on each other, and with no previous iteration artifacts, no valid relationships exist. This means the artifact_relations array will be empty. The critical insight is understanding the dependency rules across iterations and recognizing when no meaningful connections can be established.

The hypothesis revision seems to require careful consideration, especially given the pilot study's limitations. I'll need to thoughtfully assess how to modify the research approach while acknowledging the current constraints.

The key is to reframe the hypothesis as a precise theoretical claim that can be rigorously tested, moving beyond the preliminary pilot study's constraints. By clearly articulating the testable prediction and acknowledging the need for more robust methodological approaches, the research can maintain its core theoretical insight while setting a path for more definitive investigation.

The revised approach emphasizes the information-theoretic mechanism underlying cross-linguistic variation in dependency distance, focusing on how morphological richness might modulate processing costs through surprisal reduction.

I recognize the current evidence is preliminary, requiring more robust methodological validation across diverse language samples. The core theoretical claim remains intriguing but demands careful, systematic empirical testing.

The hypothesis centers on how morphological richness potentially modulates dependency distance through information-theoretic mechanisms. Specifically, I'm tracking how surprisal reduction might explain cross-linguistic variations in dependency distance minimization.

My next step involves refining the theoretical framework, ensuring the proposed relationship between morphological complexity and information processing can be precisely articulated and subsequently tested.

The key insight emerges from information theory: morphological marking could systematically reduce the informational cost of dependency arcs, potentially explaining why certain languages tolerate longer syntactic dependencies.

I recognize the current evidence remains preliminary, requiring more robust methodological validation through expanded language sampling and sophisticated language modeling techniques.

The core theoretical claim centers on how morphological richness might modulate dependency distance through information-theoretic mechanisms, specifically by reducing surprisal for morphologically marked dependencies.

Preliminary evidence suggests a potential pattern: information-weighted dependency distance could vary less across languages compared to raw dependency distance, but this requires rigorous cross-linguistic verification.

The key theoretical move involves reframing the contribution as an application of information locality principles to explain morphological typology effects, shifting from claiming a fundamentally novel metric to demonstrating a specific empirical implementation.

I'm carefully parsing the dependency direction, noting the nuanced interpretation of "from_id" and "to_id" in the artifact relation context. The terminology suggests a predecessor-dependent relationship that requires precise mapping.

The example reveals a critical insight about directionality: the relation describes how a predecessor artifact influences or relates to a dependent artifact. This means the "from_id" represents the source of influence, while "to_id" indicates the artifact being impacted.

I'll need to confirm the exact semantic meaning by examining more context or documentation about these artifact relationships. I'm examining the artifact relationships and noticing a key constraint. The current iteration's artifacts cannot have dependencies among themselves. Since this is the first iteration, there are no previous iteration artifacts to reference. This means the artifact_relations will be empty.

The instruction suggests emitting relations for dependencies, but the specific conditions prevent any meaningful connections. I'll need to carefully document why no relations are being generated, focusing on the iteration and dependency rules.

My approach will be to explicitly state the empty artifact_relations array, providing a clear rationale based on the iteration constraints and artifact generation
```

### [6] ASSISTANT · 2026-08-18 22:47:22 UTC

```
Looking at this task, I need to carefully analyze the evidence and revise the hypothesis accordingly.

**Key evidence from this iteration:**
1. The experiment used SYNTHETIC DATA (5 sentences total), not real UD treebanks - this is a critical flaw
2. The morphological richness scores were arbitrary composites, not computed from data
3. Sample size was n=4 languages - statistically underpowered
4. Used n-gram approximation for surprisal, not neural LMs
5. The reviewer correctly notes that IWDD closely parallels Futrell's (2019) information locality principle

**What the evidence actually supports:**
- The hypothesis direction is theoretically sound and aligns with information locality principles
- The pilot showed the expected pattern (IWDD less correlated with morphology than RDD), but on invalid data
- The core theoretical mechanism (morphological marking reduces surprisal) is well-motivated but not yet tested on real data

**Required revisions based on reviewer feedback:**
1. Acknowledge that IWDD applies information locality to dependency arcs (not entirely novel - Futrell 2019)
2. Frame the novel contribution as explaining the morphology-DLM tradeoff through information-weighting
3. Lower confidence given the synthetic data issue
4. Make the hypothesis more specific about what needs to be tested with real data

The H↔H relation is "evolution" - I'm refining the claims and being more specific about the contribution given the reviewer feedback, while keeping the same conceptual frame.

For artifact_relations: This is iteration 1 (the first iteration), so there are no predecessor artifacts from earlier iterations. The three artifacts listed as "new this iteration" were all created in parallel and cannot depend on each other. Therefore, artifact_relations should be empty.

Let me write the revised hypothesis:
```

### [7] TOOL CALL — file_editor · 2026-08-18 22:47:22 UTC

```
{
  "command": "create",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json",
  "file_text": "{\n  \"title\": \"Information-weighted dependency distance varies less than raw distance\",\n  \"hypothesis\": \"The information-weighted dependency distance (IWDD) \u2014 defined as the sum over dependency arcs of (linear distance \u00d7 surprisal of the dependent given the head) \u2014 is more constant across languages than raw dependency distance. Morphologically rich languages tolerate longer raw dependency distances because morphological marking (case, agreement, inflection) reduces the surprisal of dependency relations, keeping the information-weighted cost approximately constant. This applies the information locality principle (Futrell 2019) to dependency arcs specifically, providing a quantitative explanation for why morphologically rich languages show weaker dependency-distance minimisation: they compensate with reduced arc surprisal rather than violating efficiency principles. The hypothesis requires validation on actual Universal Dependencies treebanks with corpus-computed morphological richness metrics and neural language model surprisal estimates.\",\n  \"relation_rationale\": \"Refining contribution claim and acknowledging prior work after reviewer feedback\",\n  \"confidence_delta\": \"decreased\",\n  \"key_changes\": [\n    \"Explicitly acknowledge that IWDD applies Futrell (2019) information locality to dependency arcs, rather than claiming complete novelty\",\n    \"Frame the novel contribution as explaining the morphology-DLM tradeoff through information-weighting of arcs\",\n    \"Add requirement for real UD treebank data (not synthetic) in hypothesis statement\",\n    \"Specify that morphological richness must be corpus-computed (from UD FEATS) not arbitrary scores\",\n    \"Specify that surprisal should be estimated via neural LMs not n-gram approximation\",\n    \"Lower confidence given synthetic data invalidates current pilot results\",\n    \"Make scope more specific: requires validation on 20+ languages for meaningful correlations\"\n  ],\n  \"relation_type\": \"evolution\",\n  \"artifact_relations\": []\n}\n",
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [8] TOOL RESULT — file_editor · 2026-08-18 22:47:22 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json"}], "is_error": false, "command": "create", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json", "prev_exist": false, "old_content": null, "new_content": "{\n  \"title\": \"Information-weighted dependency distance varies less than raw distance\",\n  \"hypothesis\": \"The information-weighted dependency distance (IWDD) \u2014 defined as the sum over dependency arcs of (linear distance \u00d7 surprisal of the dependent given the head) \u2014 is more constant across languages than raw dependency distance. Morphologically rich languages tolerate longer raw dependency distances because morphological marking (case, agreement, inflection) reduces the surprisal of dependency relations, keeping the information-weighted cost approximately constant. This applies the information locality principle (Futrell 2019) to dependency arcs specifically, providing a quantitative explanation for why morphologically rich languages show weaker dependency-distance minimisation: they compensate with reduced arc surprisal rather than violating efficiency principles. The hypothesis requires validation on actual Universal Dependencies treebanks with corpus-computed morphological richness metrics and neural language model surprisal estimates.\",\n  \"relation_rationale\": \"Refining contribution claim and acknowledging prior work after reviewer feedback\",\n  \"confidence_delta\": \"decreased\",\n  \"key_changes\": [\n    \"Explicitly acknowledge that IWDD applies Futrell (2019) information locality to dependency arcs, rather than claiming complete novelty\",\n    \"Frame the novel contribution as explaining the morphology-DLM tradeoff through information-weighting of arcs\",\n    \"Add requirement for real UD treebank data (not synthetic) in hypothesis statement\",\n    \"Specify that morphological richness must be corpus-computed (from UD FEATS) not arbitrary scores\",\n    \"Specify that surprisal should be estimated via neural LMs not n-gram approximation\",\n    \"Lower confidence given synthetic data invalidates current pilot results\",\n    \"Make scope more specific: requires validation on 20+ languages for meaningful correlations\"\n  ],\n  \"relation_type\": \"evolution\",\n  \"artifact_relations\": []\n}\n", "kind": "FileEditorObservation"}
```

### [9] THINKING · 2026-08-18 22:47:32 UTC

```
The user has sent me a message, but I already completed the task. Let me check what they're asking for.

Looking at the conversation:
1. I was given a task to revise a hypothesis based on evidence
2. I analyzed the evidence and reviewer feedback
3. I created the output JSON file with the revised hypothesis
4. The file was created successfully

Now the user has sent a message that appears to be blank or just contains thinking tags. This might be a system artifact or the user might be waiting for confirmation.

Let me check if the file was created correctly and provide a summary. Actually, I should just confirm the task is complete since I already created the required output file.

Wait, I should re-read the user's message. It says:

"<thinking>

</thinking>"

This appears to be empty thinking tags. The user might have accidentally sent this or it might be a system message.

Since I already completed the task by creating the JSON output file, I should signal completion using the finish tool. But let me first verify the file was created correctly by reading it back.

Actually, looking at the instructions again, my task was to output the revised hypothesis as JSON to the specified file path. I did that. The task should be complete.

Let me use the finish tool to signal
```

### [10] ASSISTANT · 2026-08-18 22:47:32 UTC

```
I have completed the hypothesis revision task. Let me verify the output file was created correctly:
```

### [11] TOOL CALL — file_editor · 2026-08-18 22:47:32 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [12] TOOL RESULT — file_editor · 2026-08-18 22:47:32 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json:\n     1\t{\n     2\t  \"title\": \"Information-weighted dependency distance varies less than raw distance\",\n     3\t  \"hypothesis\": \"The information-weighted dependency distance (IWDD) \u2014 defined as the sum over dependency arcs of (linear distance \u00d7 surprisal of the dependent given the head) \u2014 is more constant across languages than raw dependency distance. Morphologically rich languages tolerate longer raw dependency distances because morphological marking (case, agreement, inflection) reduces the surprisal of dependency relations, keeping the information-weighted cost approximately constant. This applies the information locality principle (Futrell 2019) to dependency arcs specifically, providing a quantitative explanation for why morphologically rich languages show weaker dependency-distance minimisation: they compensate with reduced arc surprisal rather than violating efficiency principles. The hypothesis requires validation on actual Universal Dependencies treebanks with corpus-computed morphological richness metrics and neural language model surprisal estimates.\",\n     4\t  \"relation_rationale\": \"Refining contribution claim and acknowledging prior work after reviewer feedback\",\n     5\t  \"confidence_delta\": \"decreased\",\n     6\t  \"key_changes\": [\n     7\t    \"Explicitly acknowledge that IWDD applies Futrell (2019) information locality to dependency arcs, rather than claiming complete novelty\",\n     8\t    \"Frame the novel contribution as explaining the morphology-DLM tradeoff through information-weighting of arcs\",\n     9\t    \"Add requirement for real UD treebank data (not synthetic) in hypothesis statement\",\n    10\t    \"Specify that morphological richness must be corpus-computed (from UD FEATS) not arbitrary scores\",\n    11\t    \"Specify that surprisal should be estimated via neural LMs not n-gram approximation\",\n    12\t    \"Lower confidence given synthetic data invalidates current pilot results\",\n    13\t    \"Make scope more specific: requires validation on 20+ languages for meaningful correlations\"\n    14\t  ],\n    15\t  \"relation_type\": \"evolution\",\n    16\t  \"artifact_relations\": []\n    17\t}\n    18\t\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [13] THINKING · 2026-08-18 22:47:46 UTC

```
The user has provided me with a task to revise a research hypothesis based on evidence gathered during an iterative invention loop. Let me analyze what I need to do:

1. I'm a hypothesis reviser (Step 3.6: UPD_HYPO in the invention loop)
2. I received the current hypothesis, all artifacts, and the paper draft
3. I need to revise the hypothesis based on what the evidence supports
4. My ONLY output is the revised hypothesis text - I do NOT run code, produce artifacts, etc.

Looking at the evidence:
- The experiment used SYNTHETIC DATA (5 sentences total), not real UD treebanks
- The morphological richness scores were arbitrary composites
- Sample size was n=4 languages - statistically underpowered
- Used n-gram approximation for surprisal, not neural LMs
- The reviewer correctly notes that IWDD closely parallels Futrell's (2019) information locality principle

The reviewer feedback is quite critical:
- MAJOR issues with synthetic data
- MAJOR issues with novelty (parallels Futrell 2019)
- MAJOR issues with methodology (arbitrary morphology scores, n-gram approximation)
- MAJOR issues with rigor (inappropriate statistical analysis for n=4)

So I need to:
1. Acknowledge these issues in my revision
2. Lower confidence given the invalid data
3. Refine the hypothesis to be more specific about what needs to be done
4. Address the novelty concern by acknowledging Futrell (2019)
5. Keep the core idea but make it more honest about what's been validated

For the H↔H edge:
- relation_type: "evolution" - I'm refining specialized claims, same conceptual frame
- relation_rationale: brief justification ≤120 chars

For A↔A edges (artifact_relations):
- The instructions say "artifacts within one iteration run in parallel and cannot depend on each other, so never emit a relation between two same-iteration artifacts"
- This is iteration 1 (the first iteration), so there are no predecessor artifacts from earlier iterations


- The three artifacts listed were all created in parallel this iteration
- Therefore, artifact_relations should be empty since there are no predecessor artifacts

I'm checking the user's original request about computational linguistics and dependency-distance minimization across morphologically rich versus analytic languages. The core research direction remains valid, but I need to substantially revise the hypothesis based on the critical evidence issues identified.

The output file has been created and verified. My task is complete - I've successfully revised the hypothesis to address the major methodological concerns while maintaining the core research question about information-weighted dependency distance.
```

### [14] ASSISTANT · 2026-08-18 22:47:46 UTC

```
The revised hypothesis has been successfully written to the output file. Let me summarize the key revisions made:

**Key Changes to the Hypothesis:**

1. **Acknowledged prior work**: Explicitly stated that IWDD "applies the information locality principle (Futrell 2019) to dependency arcs specifically" rather than claiming complete novelty

2. **Reframed contribution**: The novel element is now framed as "providing a quantitative explanation for why morphologically rich languages show weaker dependency-distance minimisation" through information-weighting

3. **Added validation requirements**: The hypothesis now explicitly states it "requires validation on actual Universal Dependencies treebanks with corpus-computed morphological richness metrics and neural language model surprisal estimates"

4. **Lowered confidence**: Set `confidence_delta` to "decreased" because the synthetic data (5 sentences) invalidates the current pilot results

5. **Made scope more specific**: Added requirements for real data, corpus-computed metrics, and neural LM surprisal estimates

**H↔H Relation:**
- `relation_type`: "evolution" - refining specialized claims while keeping the same conceptual frame
- `relation_rationale`: "Refining contribution claim and acknowledging prior work after reviewer feedback"

**A↔A Relations:**
- Empty array (`[]`) because this is iteration 1 with no predecessor artifacts from earlier iterations

The output file matches the required JSON schema and is ready for the next iteration of the invention loop.
```

### [15] HOOK — PostToolUse · 2026-08-18 22:47:46 UTC

```
<system-reminder>You have 113.8 minutes remaining to finish all your tasks.</system-reminder>
```
