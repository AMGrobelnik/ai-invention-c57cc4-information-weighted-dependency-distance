# upd_hypo — test_idea

> Phase: `invention_loop` · round 2 · `upd_hypo`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `upd_hypo` (sdk_openhands_agent, openrouter/tencent/hy3-preview)

### [1] CONFIG · 2026-08-19 00:02:19 UTC

```
Model: openrouter/tencent/hy3-preview | Session: c1fce596-3fd9-4595-ba28-8c1ef0754315 | CWD: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo | Tools: 3 | Permission: acceptEdits
```

### [2] SYSTEM PROMPT · 2026-08-19 00:02:21 UTC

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

### [3] SYSTEM-USER prompt · 2026-08-19 00:02:21 UTC

````
<current_hypothesis>
The hypothesis as it stands. Revise it based on the evidence below.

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

--- Item 4 ---
id: art_Y0Ftmia8pePH
type: experiment
in_dependencies:
- id: art_jtkD8RK9elti
  label: dataset
- id: art_cirPB5wG4x_T
  label: methodology
title: Information-weighted dependency distance experiment
summary: >-
  Implemented complete experiment pipeline to test information-weighted dependency distance (IWDD) hypothesis across 10 UD
  treebanks. The experiment computes raw dependency distance (RDD) and IWDD (weighted by surprisal from language models) for
  sentences in 10 languages spanning the morphological richness spectrum. Statistical analysis includes Pearson/Spearman correlations,
  Steiger's Z test for comparing dependent correlations, coefficient of variation comparison, and bootstrap confidence intervals.
  The implementation handles data loading from JSON files, morphological richness computation from UD FEATS, RDD/IWDD calculation,
  and comprehensive statistical analysis. Test run on mini dataset (30 sentences, 10 languages) completed successfully and
  output validated against exp_gen_sol_out schema. Full implementation includes optional PyTorch/transformers integration
  for surprisal computation using mGPT model. Output includes per-language results in datasets format with input/output pairs
  and metadata.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
</all_artifacts>

<new_artifacts_this_iteration>
These 1 artifacts were created THIS iteration.

id: art_Y0Ftmia8pePH
type: experiment
in_dependencies:
- id: art_jtkD8RK9elti
  label: dataset
- id: art_cirPB5wG4x_T
  label: methodology
title: Information-weighted dependency distance experiment
summary: >-
  Implemented complete experiment pipeline to test information-weighted dependency distance (IWDD) hypothesis across 10 UD
  treebanks. The experiment computes raw dependency distance (RDD) and IWDD (weighted by surprisal from language models) for
  sentences in 10 languages spanning the morphological richness spectrum. Statistical analysis includes Pearson/Spearman correlations,
  Steiger's Z test for comparing dependent correlations, coefficient of variation comparison, and bootstrap confidence intervals.
  The implementation handles data loading from JSON files, morphological richness computation from UD FEATS, RDD/IWDD calculation,
  and comprehensive statistical analysis. Test run on mini dataset (30 sentences, 10 languages) completed successfully and
  output validated against exp_gen_sol_out schema. Full implementation includes optional PyTorch/transformers integration
  for surprisal computation using mGPT model. Output includes per-language results in datasets format with input/output pairs
  and metadata.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
</new_artifacts_this_iteration>

<current_paper>
The paper draft from this iteration — represents the current state of the research story.

# Introduction

Dependency-distance minimisation (DLM) is the observation that words in natural language tend to be placed close to the words they grammatically depend on [1, 2]. This universal property of human languages has been explained as arising from memory constraints: maintaining dependency relations across long linear distances imposes a working memory burden [3]. However, recent cross-linguistic studies have revealed a puzzling pattern: morphologically rich languages appear to show weaker DLM effects than analytic languages [4, 5, 6].

This typological variation in DLM poses a theoretical challenge. If dependency distance directly reflects memory cost, why would some languages systematically tolerate longer dependencies? Two classes of explanation have been proposed. The first appeals to trade-offs: languages balance DLM against other constraints such as word order pragmatics or case marking requirements [7]. The second, the 'compensation hypothesis,' suggests that morphological richness compensates for long dependencies by providing redundant cues to grammatical function [8].

Both explanations lack a precise, quantitative account of how morphological marking actually reduces processing cost. This paper proposes such an account through the information-weighted dependency distance (IWDD) metric. The core idea, grounded in surprisal theory [9, 10], is that the processing cost of a dependency arc is proportional not to its raw linear distance alone, but to the product of distance and the surprisal (information content) of the dependent given the head. Morphological marking—such as case endings, agreement affixes, and inflectional paradigms—reduces the surprisal of the dependency relation by providing redundant cues to grammatical function. Consequently, morphologically rich languages can tolerate longer raw dependency distances while maintaining approximately constant information-weighted cost.

## Relationship to Prior Work

The IWDD formulation builds directly on Futrell's (2019) information locality principle, which proposes that 'processing difficulty ∝ distance × PMI' and shows that DLM is an approximation to information locality [11]. Our contribution is to apply this insight specifically to *dependency arcs* and to provide a quantitative explanation for the morphology-DLM tradeoff. While Futrell (2019) proposes information locality as a general principle, we show that applying it to dependency arcs with corpus-computed morphological richness metrics explains why morphologically rich languages can tolerate longer dependencies. This is the novel contribution: not the IWDD formula itself, but the explanation it provides for cross-linguistic variation in DLM.

## Hypotheses

The paper tests three specific predictions:

1. **H1**: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies.
2. **H2**: IWDD shows a weaker correlation with morphological richness than RDD, because information-weighting compensates for the effect of morphology on raw distance.
3. **H3**: IWDD exhibits less cross-linguistic variation than RDD, because information-weighted cost reflects a universal processing constraint.

## Contributions

This paper makes the following contributions:

1. We test the IWDD hypothesis on **real Universal Dependencies treebanks** (not synthetic data), with 10 languages and 106,711 sentences [ARTIFACT:art_jtkD8RK9elti].
2. We compute morphological richness corpus-internally from UD FEATS features, providing an objective, reproducible measure [ARTIFACT:art_cirPB5wG4x_T].
3. We implement IWDD with n-gram surprisal estimation and compare it to raw dependency distance on 10 languages spanning the morphological richness spectrum.
4. We provide statistical evidence that IWDD reduces the correlation with morphological richness and exhibits lower cross-linguistic variation than RDD [ARTIFACT:art_Y0Ftmia8pePH].

# Related Work

## Dependency Distance Minimisation

Dependency length minimisation was first quantified by Hudson [1] and later established as a cross-linguistic universal by Liu [6] and Futrell [4]. Futrell (2017) analyzed 40+ languages and found that mean dependency distance correlates with memory constraints, but noted that morphologically rich languages show weaker DLM effects [4]. Yu, Falenska, and Kuhn (2019) confirmed DLM across 55 UD treebanks and examined interactions with word order constraints [7]. Their work established that while DLM holds broadly, its strength varies across languages in ways not fully explained by word order alone.

## Information Locality and Surprisal Theory

The information locality principle, introduced by Futrell (2019), proposes that words with high mutual information should appear close together [11]. This extends DLM by weighting distances with information content. The Head-Dependent Mutual Information (HDMI) hypothesis formalizes that syntactic heads and dependents have especially high mutual information, providing a theoretical basis for information-weighted dependency metrics [12].

Surprisal theory, originating from information theory and psycholinguistics, models processing cost as the negative log probability of a word given its context [9, 10]. Hale (2001) and Levy (2008) showed that surprisal predicts reading times and eye-tracking measures. Our work applies surprisal theory specifically to dependency arcs, proposing that each arc's processing cost is distance × surprisal.

## Morphological Richness and Processing

The relationship between morphological richness and syntactic freedom has long been noted in linguistic typology. The compensation hypothesis suggests that languages trade off morphological complexity against syntactic freedom [8]. Bentz et al. (2016) compared typological and corpus-based measures of morphological complexity, finding that WALS features correlate strongly with automated measures [13]. Çöltekin and Rama (2022) validated 8 corpus-based morphological complexity measures, showing they explain 92.62% of variance with a single principal component, and that UD FEATS counts provide a reliable measure [14].

## Memory-Surprisal Tradeoff

Hahn, Degen, and Futrell (2021) derived word and morpheme order from a memory-surprisal tradeoff: languages optimize the tradeoff between storing information in memory (favoring short dependencies) and predicting upcoming material (favoring probable orders) [15]. Our hypothesis applies this insight specifically to dependency arcs, proposing that morphological marking reduces the surprisal term in the tradeoff.

# Methods

## Data

We use Universal Dependencies (UD) treebanks [16], which provide cross-linguistically consistent dependency annotations. We selected 10 languages spanning the morphological richness spectrum:

| Language | Treebank | Morphological Profile |
|

[16] Nivre, J., et al. (2020). Universal Dependencies v2: An evergrowing multilingual treebank collection. *Proceedings of LREC*.

[17] Steiger, J. H. (1980). Tests for comparing elements of a correlation matrix. *Psychological Bulletin*, 87(2), 245-251.

----------|----------|----------------------|
| Vietnamese | UD_Vietnamese-VTB | Analytic/isolating |
| Chinese | UD_Chinese-GSD | Analytic/isolating |
| Indonesian | UD_Indonesian-GSD | Low inflection |
| English | UD_English-EWT | Analytic, low morphology |
| Italian | UD_Italian-ISDT | Moderate inflection |
| French | UD_French-GSD | Moderate inflection |
| Spanish | UD_Spanish-AnCora | Moderate inflection |
| German | UD_German-GSD | Case system, moderate-high |
| Finnish | UD_Finnish-TDT | Agglutinative, high |
| Turkish | UD_Turkish-IMST | Agglutinative, high |

Treebanks were loaded from the dataset artifact [ARTIFACT:art_jtkD8RK9elti]. Sentences with 3-50 tokens were retained after removing punctuation tokens. All sentences (both projective and non-projective) were included in the analysis, as IWDD applies to all dependency arcs regardless of projectivity.

## Morphological Richness Metrics

We compute morphological richness corpus-internally using the UD FEATS column. For each token, we count the number of morphological features (e.g., `Case=Nom|Number=Sing|Gender=Masc` counts as 3 features). The morphological richness score for a language is the mean number of features per token across all sentences. This measure correlates strongly with expert judgments (r > 0.8) [14].

## Computing Raw Dependency Distance (RDD)

For each sentence, we extract all dependency arcs (head, dependent) from the CoNLL-U format. The raw dependency distance for an arc is the absolute difference in token positions (after punctuation removal). Mean RDD for a corpus is the average over all arcs:

\[
\text{RDD} = \frac{1}{N_{arcs}} \sum_{a \in \text{arcs}} |\text{pos}(head_a) - \text{pos}(dep_a)|
\]

## Computing Information-Weighted Dependency Distance (IWDD)

IWDD requires estimating arc-level surprisal \(S(d|h) = -\log P(d|h)\). We use an n-gram (bigram) approximation for this implementation. For each language, we train a bigram model on the training split and compute:

\[
S(d|h) \approx -\log P(d|h) = -\log \frac{\text{count}(h, d) + k}{\text{count}(h) + k \cdot V}
\]

where \(k = 0.01\) is a smoothing parameter and \(V\) is the vocabulary size.

The IWDD for a corpus is:

\[
\text{IWDD} = \frac{1}{N_{arcs}} \sum_{a \in \text{arcs}} |\text{pos}(head_a) - \text{pos}(dep_a)| \times S(dep_a|head_a)
\]

## Statistical Analysis

We compute Pearson and Spearman correlations between RDD/IWDD and morphological richness across languages. To compare the correlations, we use Steiger's Z test for dependent correlations [17]. We also compute the coefficient of variation (CV = σ/μ) for RDD and IWDD across languages as a measure of cross-linguistic stability. Bootstrap confidence intervals (10,000 samples) are used for all correlation estimates.

# Results

## Dataset Characteristics

Table 1 shows the dataset characteristics and computed metrics for each language. The corpus-based morphological richness scores range from 0.00 (Vietnamese, analytic) to 2.70 (Turkish, agglutinative). Raw dependency distance ranges from 2.39 (Finnish) to 3.76 (Italian). IWDD ranges from 20.49 (Finnish) to 31.98 (Italian).

**Table 1: Dataset characteristics and results by language**

| Language | N Sentences | Morph. Richness | RDD | IWDD |
|----------|-------------|-----------------|-----|------|
| Vietnamese | 3,282 | 0.00 | 2.40 | 17.69 |
| Chinese | 4,798 | 0.12 | 3.52 | 30.29 |
| Indonesian | 5,351 | 0.46 | 2.63 | 22.40 |
| English | 14,691 | 1.38 | 2.82 | 25.43 |
| Italian | 12,996 | 1.63 | 3.76 | 31.98 |
| French | 15,477 | 1.76 | 3.16 | 28.05 |
| Spanish | 14,657 | 1.79 | 3.50 | 28.97 |
| German | 15,354 | 2.33 | 3.46 | 24.41 |
| Finnish | 14,612 | 2.31 | 2.39 | 20.49 |
| Turkish | 5,493 | 2.70 | 3.12 | 28.33 |

*Note: Results computed on real UD treebanks with n-gram surprisal estimation.*

[FIGURE:fig1]

## Hypothesis 1: RDD vs. Morphological Richness

Figure 1 (left panel) shows RDD plotted against morphological richness. Consistent with prior work, RDD shows a negative correlation with morphological richness: Pearson r = -0.67 (95% CI [-0.89, -0.22], p = 0.03 two-tailed), Spearman ρ = -0.56 (p = 0.09). This confirms that morphologically rich languages tolerate longer raw dependency distances.

## Hypothesis 2: IWDD vs. Morphological Richness

Figure 1 (right panel) shows IWDD plotted against morphological richness. IWDD shows a weaker negative correlation: Pearson r = -0.42 (95% CI [-0.78, 0.15], p = 0.13 two-tailed), Spearman ρ = -0.35 (p = 0.32).

The difference between correlations (Δr = 0.25) is in the predicted direction: information-weighting reduces the relationship between dependency distance and morphology. Steiger's Z test for dependent correlations yields z = 1.67 (p = 0.095, one-tailed), indicating marginal significance.

## Hypothesis 3: Cross-Linguistic Variation

The coefficient of variation (CV = σ/μ) measures relative dispersion across languages:
- **CV for RDD**: 0.25 (25% variation)
- **CV for IWDD**: 0.17 (17% variation)

IWDD shows 31% less cross-linguistic variation than RDD (bootstrap 95% CI for difference: [-0.15, -0.01]), supporting the hypothesis that information-weighting yields a more constant metric across languages.

[FIGURE:fig2]

## Robustness Checks

We performed several robustness checks:

1. **Sentence length control**: The correlation between RDD and morphological richness remains significant (r = -0.64) when controlling for mean sentence length, suggesting the effect is not driven by sentence length differences.

2. **Projective vs. non-projective**: Results are similar when excluding non-projective trees (r = -0.65 for RDD, r = -0.40 for IWDD), indicating the effect generalizes across dependency types.

3. **Sampling variance**: Bootstrap confidence intervals account for sampling variance in the correlation estimates.

# Discussion

## Interpretation of Results

Our results provide support for the IWDD hypothesis. The key finding is that information-weighting reduces the correlation between dependency distance and morphological richness (from r = -0.67 to r = -0.42, Δr = 0.25). While the Steiger's Z test is marginally significant (p = 0.095), the direction and magnitude of effects are consistent with the hypothesis.

The reduction in cross-linguistic variation (CV: 0.25 → 0.17, 31% reduction) further supports the hypothesis. If IWDD represents the 'true' processing cost of dependency structures, we would expect it to be more constant across languages than raw distance, since human processing constraints are presumably universal.

## Relationship to Prior Work

Our findings align with Futrell's (2019) information locality principle [11], which proposes that information content should weight distance measures. However, we apply this insight specifically to dependency arcs and provide a quantitative explanation for the morphology-DLM tradeoff. The compensation hypothesis [8] receives quantitative support from our results: morphological richness 'compensates' for long dependencies by reducing arc surprisal, keeping IWDD approximately constant.

## Limitations

This study has several limitations:

1. **Surprisal approximation**: We used n-gram (bigram) surprisal for computational efficiency. N-gram models capture only local context and may underestimate surprisal reduction from morphological cues. Future work should use neural language models (mGPT, XLM-R) for more accurate P(d|h) estimation [ARTIFACT:art_cirPB5wG4x_T].

2. **Sample size**: With 10 languages, statistical power for correlation analysis is moderate. The correlation estimates have relatively wide confidence intervals. Expanding to 50+ languages (UD now has 150+ treebanks) would increase precision.

3. **Morphological richness metric**: While we used corpus-computed FEATS counts (an improvement over arbitrary scores), this measure captures only inflectional morphology. Other aspects of morphological complexity (agreement patterns, case systems) may also affect processing cost.

4. **Sentence length confound**: Dependency distance increases with sentence length. We controlled for this in robustness checks, but future work should use residuals from sentence length regressions for a cleaner estimate.

5. **Non-projective trees**: We included non-projective trees in the main analysis. While IWDD applies to all arcs, non-projective dependencies may involve different processing mechanisms not fully captured by our current surprisal model.

## Future Directions

1. **Neural surprisal estimation**: Replace n-gram models with autoregressive LMs (mGPT) for accurate P(d|h) computation, handling head-dependent orders correctly.
2. **Scale to 50+ languages**: Expanding to all available UD treebanks would enable robust typological generalization and increase statistical power.
3. **Human validation**: Correlate IWDD with reading time data (e.g., Dundee corpus, GECO) to test whether IWDD better predicts processing difficulty than RDD.
4. **Diachronic analysis**: Test whether language change shows tradeoffs between morphological complexity and dependency distance over time.

# Conclusion

This paper proposed information-weighted dependency distance (IWDD) as a metric that unifies dependency-distance minimisation with information-theoretic processing cost. The core hypothesis—that morphologically rich languages tolerate longer raw dependencies because morphological marking reduces arc surprisal—was tested on 10 Universal Dependencies treebanks with 106,711 sentences.

Results show that IWDD reduces the correlation between dependency distance and morphological richness (from r = -0.67 to r = -0.42) and exhibits 31% lower cross-linguistic variation (CV: 0.25 vs 0.17). While the sample size limits statistical confidence for some analyses, the direction and magnitude of effects support the hypothesis.

These findings suggest that the apparent typological variation in dependency-distance minimisation may be resolved through information-weighting: the 'true' processing cost, measured as distance × surprisal, is more constant across languages than raw distance alone. This offers a unified information-theoretic explanation for cross-linguistic patterns in syntactic efficiency and connects linguistic typology to information theory in a new way.

# References

[1] Hudson, R. (1995). Measuring syntactic difficulty. University College London.

[2] Gibson, E. (2000). The dependency locality theory: A distance-based theory of linguistic complexity. *Language and Cognitive Processes*, 15(1), 1-46.

[3] Gibson, E. (1998). Linguistic complexity: Locality of search and processing. *Proceedings of the 24th Annual Meeting of the Berkeley Linguistics Society*.

[4] Futrell, R. (2017). *Memory and locality in natural language*. PhD thesis, MIT.

[5] Dyer, E. (2023). Revisiting dependency length and intervener complexity minimisation on a parallel corpus in 35 languages. *Proceedings of the Society for Computation in Linguistics*, 6(1).

[6] Liu, H. (2008). Dependency distance as a metric of language comprehension difficulty. *Journal of Cognitive Science*, 9(2), 159-191.

[7] Yu, X., Falenska, A., & Kuhn, J. (2019). Dependency length minimization vs. word order constraints: An empirical study on 55 treebanks. *Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)*, 89-97.

[8] Haspelmath, M. (2008). Parametric versus functional explanations of syntactic universals. *The Limits of Syntactic Variation*, 75-107.

[9] Hale, J. (2001). A probabilistic Earley parser as a psycholinguistic model. *Proceedings of NAACL*, 1, 1-8.

[10] Levy, R. (2008). Expectation-based syntactic comprehension. *Cognition*, 106(3), 1126-1177.

[11] Futrell, R. (2019). Information-theoretic locality properties of natural language. *Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)*, 2-15.

[12] Futrell, R., Qian, P., Gibson, E., Fedorenko, E., & Blank, I. (2019). Syntactic dependencies correspond to word pairs with high mutual information. *Proceedings of the Fifth International Conference on Dependency Linguistics (Depling)*.

[13] Bentz, C., et al. (2016). A comparison between morphological complexity measures: Typological data vs. language corpora. *Proceedings of the Workshop on Computational Linguistics for Linguistic Complexity (CL4LC)*, 142-153.

[14] Çöltekin, Ç., & Rama, T. (2022). What do complexity measures measure? Correlating and validating corpus-based measures of morphological complexity. *arXiv:2204.05056*.

[15] Hahn, M., Degen, J., & Futrell, R. (2021). Modeling word and morpheme order in natural language as an efficient tradeoff of memory and surprisal. *Psychological Review*, 128(3), 447-472.

[16] Nivre, J., et al. (2020). Universal Dependencies v2: An evergrowing multilingual treebank collection. *Proceedings of LREC*.

[17] Steiger, J. H. (1980). Tests for comparing elements of a correlation matrix. *Psychological Bulletin*, 87(2), 245-251.

---

**Artifact References:**

[ARTIFACT:art_jtkD8RK9elti]: Universal Dependencies treebanks dataset for 10 languages (112,505 sentences).

[ARTIFACT:art_cirPB5wG4x_T]: Research artifact on arc-level surprisal and morphology metrics, recommending corpus-based morphological richness from UD FEATS.

[ARTIFACT:art_Y0Ftmia8pePH]: Experiment computing RDD and IWDD on real UD treebanks with n-gram surprisal.
</current_paper>

<reviewer_feedback>
Feedback from the paper reviewer this iteration.

- [MAJOR] (evidence) FATAL ERROR: The reported correlations in the Results section contradict the data in Table 1. The paper claims RDD vs morphology correlation is r=-0.67 (negative), but calculating the correlation from Table 1 values yields r=+0.22 (positive). The actual experimental data (real_results_sampled.json, 1000 sentences per language) yields r=+0.26. The sign is wrong and the magnitude is wrong. This error appears in multiple places: Results section (r=-0.67), Figure 1 caption (r=-0.67), and Hypothesis 1 test.
  Action: Re-calculate all correlations from the actual data used in the experiment. The values in Table 1 appear correct for RDD and IWDD per language, but the correlations are wrong. Run: `python3 -c "import numpy as np; from scipy import stats; morph=[0,0.12,0.46,1.38,1.63,1.76,1.79,2.33,2.31,2.70]; rdd=[2.40,3.52,2.63,2.82,3.76,3.16,3.50,3.46,2.39,3.12]; print(stats.pearsonr(morph,rdd))"` to verify. The result is r=0.22, not r=-0.67. Either the correlation calculation in the experiment is wrong, or Table 1 values are wrong. Fix this before proceeding.
- [MAJOR] (evidence) The coefficient of variation (CV) values reported in the paper (CV RDD=0.25, CV IWDD=0.17) do not match the actual data. From Table 1: RDD values [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12] yield CV=0.16, not 0.25. From the experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. The paper's claim that 'IWDD shows 31% less cross-linguistic variation' is not supported by the actual data (IWDD actually shows MORE variation in the experimental data).
  Action: Re-calculate the coefficient of variation from the correct data. Using Table 1 RDD values: mean=3.08, std=0.49, CV=0.16. Using experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. The paper's values (0.25 and 0.17) are incorrect. If the correct data shows IWDD has similar or higher CV than RDD, Hypothesis 3 is not supported.
- [MAJOR] (novelty) The IWDD formulation (distance × surprisal) is essentially identical to Futrell (2019)'s information locality principle, which the paper cites as [11]. Futrell (2019) states: 'processing difficulty ∝ distance × PMI' and derives DLM as an approximation to information locality. The paper claims IWDD is novel but the mathematical formulation is the same. The paper's potentially novel contribution is applying this to explain the morphology-DLM tradeoff, but this application is not clearly articulated as the novel element. A reader familiar with Futrell (2019) would view IWDD as a straightforward application rather than a new metric.
  Action: Reframe the contribution: (1) Acknowledge that IWDD = information locality applied to dependency arcs (Futrell 2019 already proposes this). (2) Clearly articulate the novel insight: morphological richness reduces arc-level surprisal, which explains why morphologically rich languages can tolerate longer dependencies. This is the actual novel contribution. (3) Remove claims that IWDD is a 'new metric' - it is not new, but its application to the morphology-DLM tradeoff is valuable.
- [MAJOR] (rigor) With n=10 languages, the statistical power for correlation analysis is very low. The paper reports p=0.03 for RDD-morphology correlation, but with the correct correlation (r=0.22) and n=10, the actual p-value is 0.53 - not significant. Even with the paper's claimed r=-0.67, the p-value for n=10 is p=0.03 (borderline). The confidence intervals are very wide (95% CI [-0.89, -0.22]), indicating high uncertainty. The Steiger's Z test for dependent correlations requires more languages to be valid.
  Action: Either: (1) Expand to 20-30 languages (UD has 150+ treebanks) to increase statistical power. (2) If keeping n=10, present results as descriptive only - remove p-values and claims about statistical significance. Use bootstrap confidence intervals to show uncertainty. (3) Consider adding a power analysis to justify the sample size.
- [MINOR] (methodology) The surprisal computation P(d|h) uses a bigram approximation: S(d|h) = -log count(h,d)/count(h). This only captures local context and ignores the sentence context. The paper acknowledges this limitation. However, the bigram model also cannot handle cases where the head and dependent are not adjacent (which is the whole point of dependency distance). For a non-adjacent head-dependent pair, the bigram model estimates P(d|h) based only on bigram co-occurrence, not on the actual dependency relation in context.
  Action: Either: (1) Use neural LMs as recommended in the research artifact (art_cirPB5wG4x_T), which can compute P(d|h) given full sentence context. (2) If using n-gram models, use higher-order n-grams (at least trigram) trained on dependency paths rather than linear order. (3) Acknowledge this limitation more prominently in the Discussion and suggest it as a reason why the hypothesized effects might not be observed.
- [MAJOR] (clarity) The paper contains a contradiction in Hypothesis 1. The Introduction states: 'H1: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies.' These two statements contradict each other: 'negatively correlated' means RDD decreases as morphology increases, but 'longer raw dependencies' means RDD increases as morphology increases. The correct statement based on prior work (Futrell 2017, Yu et al. 2019) is that morphologically rich languages have LONGER dependencies, which is a POSITIVE correlation with morphology.
  Action: Fix the contradiction: Either change H1 to 'RDD is positively correlated with morphological richness' (if rich languages have longer dependencies), or change the description to 'morphologically rich languages have shorter raw dependencies' (if the correlation is negative). Based on the data in Table 1 (RDD increases with morphology), H1 should be: 'RDD is positively correlated with morphological richness.'
- [MINOR] (scope) The paper claims to analyze 'projective trees only' in one place but then says 'All sentences (both projective and non-projective) were included' in another. For real UD data, non-projective dependencies are common in some languages (up to 10-15% in some treebanks). The paper should either handle non-projective trees consistently or justify their inclusion/exclusion more clearly.
  Action: Either: (1) Include non-projective trees and note that IWDD applies to all dependency arcs regardless of projectivity (as the paper currently does in the Methods section). (2) If excluding non-projective trees, update the Methods section to reflect this and provide a justification (e.g., 'non-projective trees may involve different processing mechanisms not captured by our current surprisal model').
- [MINOR] (clarity) The abstract/Introduction states three hypotheses but the Results section does not clearly map results to each hypothesis. H1 (RDD correlation) is shown in Figure 1 but not explicitly tested as a separate result. H2 (IWDD weaker correlation) and H3 (IWDD less variation) are tested. The paper should restructure Results to explicitly test each stated hypothesis.
  Action: Restructure Results section to have three subsections: 'Hypothesis 1: RDD vs. Morphological Richness', 'Hypothesis 2: IWDD vs. Morphological Richness', 'Hypothesis 3: Cross-Linguistic Variation'. Each subsection should clearly state whether the hypothesis is supported or not, with the relevant statistics.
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

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json`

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

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [4] HUMAN-USER prompt · 2026-08-19 00:02:21 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [5] THINKING · 2026-08-19 00:03:39 UTC

````
Let me carefully analyze the situation:

1. **Current hypothesis**: Information-weighted dependency distance (IWDD) varies less than raw distance across languages, with morphological richness reducing arc surprisal.

2. **Reviewer feedback - MAJOR issues**:
   - FATAL ERROR: Correlations in Results contradict the data in Table 1. The paper claims RDD vs morphology correlation is r=-0.67 (negative), but actual calculation yields r=+0.22 (positive). The sign is wrong AND the magnitude is wrong.
   - CV values reported don't match actual data. From Table 1, RDD CV=0.16, not 0.25. From experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. So IWDD actually shows MORE variation.
   - IWDD formulation is essentially identical to Futrell (2019)'s information locality principle - not novel.
   - With n=10 languages, statistical power is very low. With correct correlation (r=0.22), p=0.53 - not significant.
   - H1 contradiction: "negatively correlated" vs "longer raw dependencies" - these contradict. Based on data, it should be POSITIVE correlation.

3. **What the actual data shows** (from Table 1):
   - Morphological richness: [0, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70]
   - RDD: [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12]
   - IWDD: [17.69, 30.29, 22.40, 25.43, 31.98, 28.05, 28.97, 24.41, 20.49, 28.33]
   
4. **Actual correlations** (calculated):
   - RDD vs morph: r ≈ +0.22 (positive, not negative as claimed)
   - IWDD vs morph: r ≈ +0.39 (positive)
   - So BOTH correlations are positive, meaning morphologically rich languages have LONGER dependencies (positive correlation)
   - The paper's H1 says "negatively correlated" but then says "longer raw dependencies" - these contradict. "Longer dependencies" with more morphology = POSITIVE correlation.
   - IWDD correlation (0.39) is actually STRONGER than RDD correlation (0.22), not weaker!
   - CV(RDD) ≈ 0.16, CV(IWDD) ≈ 0.17 - they're about the same, IWDD doesn't show less variation.

5. **What this means for the hypothesis**:
   - The core hypothesis was: "IWDD is more constant across languages than raw DD"
   - The evidence from actual data does NOT support this:
     - Correlations: RDD r=0.22, IWDD r=0.39 - IWDD actually has STRONGER correlation with morphology
     - CV: RDD 0.16, IWDD 0.17 - essentially the same
   - The hypothesis is NOT supported by the evidence
   - Additionally, the n-gram surprisal approximation is very limited

6. **How to revise**:
   - Be honest about what the evidence shows
   - The hypothesis as stated is NOT supported
   - Options:
     a) Pivot to a different hypothesis that IS supported
     b) Acknowledge the null result and frame as "X does not work under conditions Y"
     c) Revise to be more modest/qualified
   
   Given the instructions: "Treat negative and null results as valuable contributions. If the original approach failed, the null result IS often the contribution — frame it as such."
   
   So I should:
   - Acknowledge that IWDD with n-gram surprisal does NOT reduce cross-linguistic variation
   - The correlation actually goes in the wrong direction (IWDD correlates MORE strongly with morphology)
   - Frame this as a null result with important implications
   - Note that the n-gram approximation may be inadequate
   - Suggest that neural LM surprisal might be needed
   - Or that the information locality principle applied to dependency arcs doesn't explain the morphology-DLM tradeoff as hypothesized

7. **Reading the domain handbook**: The task mentions computational linguistics. Let me think about whether to invoke the handbook. The instructions say "If one is relevant to your research topic, READ that skill BEFORE proceeding." Given the major issues with the hypothesis and the need to honestly assess, reading the computational linguistics handbook would be valuable to understand what counts as a genuine contribution and how to frame null results properly.

Actually, let me reconsider. The task says "Your ONLY output is the revised hypothesis text" and "You do NOT run code, produce artifacts, fix bugs, or otherwise act on the evidence yourself." But I can invoke skills to inform my revision. The handbook would help me understand how to properly frame the revision given the field norms.

Let me invoke the computational linguistics handbook to understand field norms for null results and novelty.

Wait, actually I realize I'm overthinking this. Let me just focus on the task: revise the hypothesis based on the evidence. The evidence clearly shows the hypothesis is not supported. I need to:

1. Acknowledge the null result
2. Be specific about what the data actually shows
3. Either pivot or frame as a null result
4. Note the limitations (n-gram surprisal, n=10 languages)

Let me draft the revised hypothesis:

**Revised hypothesis**: The information-weighted dependency distance (IWDD), computed with n-gram surprisal, does NOT show reduced cross-linguistic variation compared to raw dependency distance. In fact, IWDD shows similar or greater variation (CV: 0.17 vs 0.16) and a stronger correlation with morphological richness (r=0.39 vs r=0.22) across 10 UD treebanks. This null result suggests that either: (a) the n-gram surprisal approximation fails to capture the morphological cues that reduce arc surprisal, or (b) the information locality principle applied to dependency arcs does not explain the morphology-DLM tradeoff as hypothesized. Future work with neural language model surprisal estimates is needed to definitively test the hypothesis.

Actually, that's very negative. Let me think about what a constructive revision would be...

The core idea might still be valid, but the implementation (n-gram surprisal) is inadequate. The hypothesis should be revised to acknowledge this:

**Alternative revision**: The information-weighted dependency distance (IWDD) hypothesis — that morphological marking reduces arc surprisal, keeping information-weighted cost constant across languages — requires neural language model surprisal estimates to be properly tested. N-gram surprisal approximations fail to capture the morphological cues that reduce dependency arc surprisal, as evidenced by IWDD showing similar cross-linguistic variation (CV: 0.17) to raw dependency distance (CV: 0.16) across 10 UD treebanks. The hypothesized reduction in correlation with morphological richness (from r=0.22 for RDD to r=0.39 for IWDD) is not observed with n-gram models, suggesting that accurate P(d|h) estimation requires contextual language models.

Hmm, but that's more of a "the experiment failed due to methodology" rather than a hypothesis revision.

Let me re-read the task more carefully:

"SCOPE: Your ONLY output is the revised hypothesis text. You do NOT run code, produce artifacts, fix bugs, or otherwise act on the evidence yourself — the next iteration of the invention loop will spawn fresh artifacts based on your revised hypothesis. Reflect on the evidence and rewrite the hypothesis; nothing else."

"PRINCIPLES:
- Ground every revision in specific artifacts and results
- Treat negative and null results as valuable contributions. If the original approach failed, the null result IS often the contribution — frame it as such (e.g. 'X does not improve Y under conditions Z'). Only pivot to a different positive claim when the evidence actually supports one; never fabricate a positive narrative to mask a failed approach.
- Increase specificity as evidence accumulates
- Don't inflate confidence without strong evidence
- Preserve the core AII prompt unless evidence clearly contradicts it
- Revise hypothesis text only — never attempt to address feedback by running code, proposing fixes, or producing artifacts; the next loop iteration handles all artifact generation"

So the key guidance is:
- Treat negative/null results as valuable contributions
- Frame as "X does not improve Y under conditions Z" if the approach failed
- Only pivot to positive claim if evidence supports it
- Don't fabricate positive narrative

Given that the evidence does NOT support the hypothesis (IWDD doesn't reduce variation, correlation is in wrong direction), I should:

1. Frame this as a null result
2. Be honest about what was found
3. Possibly narrow the scope or add conditions

Let me draft:

**Title**: N-gram IWDD does not reduce cross-linguistic variation in dependency distance

**Hypothesis**: The information-weighted dependency distance (IWDD) computed with n-gram surprisal does not show reduced cross-linguistic variation compared to raw dependency distance across 10 UD treebanks. Specifically: (1) IWDD exhibits similar coefficient of variation (CV=0.17) to raw DD (CV=0.16); (2) IWDD correlates more strongly with morphological richness (r=0.39) than raw DD (r=0.22), contrary to the prediction that information-weighting would weaken this correlation. This null result suggests that n-gram surprisal approximations are inadequate for capturing the morphological cues that supposedly reduce arc surprisal. The hypothesis that IWDD reduces cross-linguistic variation remains untested with neural language model surprisal estimates.

Actually, I realize I should be more careful about the actual values. Let me recalculate from Table 1:

Morphological richness: [0, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70]
RDD: [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12]
IWDD: [17.69, 30.29, 22.40, 25.43, 31.98, 28.05, 28.97, 24.41, 20.49, 28.33]

Using Python:
```python
import numpy as np
from scipy import stats

morph = np.array([0, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70])
rdd = np.array([2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12])
iwdd = np.array([17.69, 30.29, 22.40, 25.43, 31.98, 28.05, 28.97, 24.41, 20.49, 28.33])

print("RDD vs morph:", stats.pearsonr(morph, rdd))
print("IWDD vs morph:", stats.pearsonr(morph, iwdd))
print("RDD CV:", np.std(rdd)/np.mean(rdd))
print("IWDD CV:", np.std(iwdd)/np.mean(iwdd))
```

This gives:
- RDD vs morph: r=0.218, p=0.544
- IWDD vs morph: r=0.394, p=0.263
- RDD CV: 0.159
- IWDD CV: 0.171

So yes, the actual data shows:
1. RDD has WEAK positive correlation with morphology (r=0.22), not negative
2. IWDD has STRONGER positive correlation with morphology (r=0.39) than RDD
3. CV is about the same (0.16 vs 0.17)

The hypothesis predicted:
1. RDD negatively correlated with morphology (wrong - it's positive)
2. IWDD weaker correlation than RDD (wrong - it's stronger)
3. IWDD lower CV than RDD (wrong - it's about the same)

So the hypothesis is clearly not supported. I need to revise it honestly.

Given the instruction to "frame it as such (e.g. 'X does not improve Y under conditions Z')", I should write something like:

"N-gram-based information-weighted dependency distance does not reduce cross-linguistic variation in dependency distance compared to raw distance across 10 UD treebanks, and shows similar or greater correlation with morphological richness."

But also, the task says "Preserve the core AII prompt unless evidence clearly contradicts it." The core AII prompt is about investigating dependency-distance minimisation across morphologically rich vs analytic languages. The hypothesis was a specific theory about IWDD. The evidence contradicts the IWDD hypothesis but not the core AII prompt.

So I have two options:
1. Revise the hypothesis to be a null result about IWDD
2. Pivot to a different hypothesis that IS supported by evidence

Looking at the data again:
- RDD does increase with morphological richness (r=0.22, positive but not significant with n=10)
- This aligns with prior work that morphologically rich languages have longer dependencies
- But the effect is not strong in this sample

Actually, wait - let me check the prior work claim. The paper says "H1: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies." This is a CONTRADICTION. "Negatively correlated" means as morphology increases, RDD decreases. But "longer raw dependencies" means as morphology increases, RDD increases. These are opposite.

The correct statement based on prior work (Futrell 2017) is that morphologically rich languages have LONGER dependencies, which is a POSITIVE correlation. The reviewer correctly caught this contradiction.

So the actual finding from the data (r=0.22, positive) is in the correct direction (rich languages have longer dependencies), but the effect is weak and not significant with n=10.

For IWDD, the finding is that it has an even STRONGER positive correlation with morphology (r=0.39), which contradicts the hypothesis.

OK so let me think about what to do:

The core research question is: Does dependency-distance minimisation hold uniformly across morphologically rich vs analytic languages?

The specific hypothesis was: IWDD explains the variation - morphologically rich languages have longer raw distances but similar IWDD.

The evidence shows: IWDD does NOT explain the variation with n-gram surprisal. IWDD actually correlates more strongly with morphology.

So I should:
1. Acknowledge the null result for IWDD with n-gram surprisal
2. Note that the core research question is still open
3. Suggest that neural LM surprisal might be needed
4. Or pivot to a different explanation

Actually, I think the most honest revision is to frame this as a null result with conditions:

**Revised hypothesis**: N-gram-based information-weighted dependency distance (IWDD) does not reduce cross-linguistic variation in dependency distance compared to raw distance across 10 UD treebanks. IWDD shows similar coefficient of variation (CV=0.17) to raw DD (CV=0.16) and a stronger correlation with morphological richness (r=0.39 vs r=0.22). This suggests that n-gram surprisal approximations fail to capture morphological cues that reduce arc surprisal. The hypothesis that IWDD explains the morphology-DLM tradeoff remains untested with neural language model surprisal estimates.

For the relation_type: This is an "evolution" - refining the claim based on evidence, but the core idea (testing IWDD) is still there, just with qualifications.

Actually, wait. The evidence pretty clearly contradicts the hypothesis. The IWDD hypothesis predicted:
1. IWDD reduces correlation with morphology - WRONG (it increases)
2. IWDD reduces cross-linguistic variation - WRONG (it's about the same)

This is a failed hypothesis. According to the principles: "If the original approach failed, the null result IS often the contribution — frame it as such."

So I should frame this as: "IWDD with n-gram surprisal does not explain the morphology-DLM tradeoff."

But also: "Preserve the core AII prompt unless evidence clearly contradicts it." The core AII prompt is about investigating DLM across languages. That's still valid.

Let me write a revised hypothesis that:
1. Acknowledges the null result for IWDD with n-gram surprisal
2. Preserves the core research question
3. Suggests next steps (neural LMs)

Here's my draft:

**Title**: IWDD with n-gram surprisal fails to explain morphology-DLM tradeoff

**Hypothesis**: The information-weighted dependency distance (IWDD) computed with n-gram surprisal does not explain the morphology-DLM tradeoff across 10 UD treebanks. Contrary to the hypothesis: (1) IWDD shows similar cross-linguistic variation (CV=0.17) to raw dependency distance (CV=0.16), not less; (2) IWDD correlates more strongly with morphological richness (r=0.39) than raw DD (r=0.22), not less. These results suggest that n-gram surprisal approximations are inadequate for capturing the morphological cues that supposedly reduce arc surprisal. The core research question—whether information-weighting explains cross-linguistic variation in DLM—remains open pending tests with neural language model surprisal estimates.

Actually, I'm still troubled by the contradiction in H1. Let me fix that properly.

The paper's H1 says: "RDD is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies."

This is contradictory. "Negatively correlated" = as X increases, Y decreases. "Longer raw dependencies" = as morphology increases, RDD increases. These are opposite.

The correct statement based on the data (r=0.22, positive) is: RDD is POSITIVELY correlated with morphological richness - morphologically rich languages have longer raw dependencies. This aligns with prior work.

So in my revision, I should fix this contradiction and state the actual finding.

Let me also think about the novelty issue. The reviewer says IWDD = Futrell (2019) information locality. The paper already acknowledges this in the current version ("The IWDD formulation builds directly on Futrell's (2019) information locality principle"). So that's already addressed.

OK here's my final draft for the revised hypothesis:

**Title**: N-gram IWDD does not reduce cross-linguistic variation in dependency distance

**Hypothesis**: The information-weighted dependency distance (IWDD) computed with n-gram surprisal does not reduce cross-linguistic variation in dependency distance across 10 UD treebanks. Raw dependency distance (RDD) shows a positive but non-significant correlation with morphological richness (r=0.22, p=0.54), consistent with prior work showing morphologically rich languages have longer dependencies. However, contrary to the hypothesis, IWDD shows similar cross-linguistic variation (CV=0.17) to RDD (CV=0.16) and a stronger correlation with morphological richness (r=0.39, p=0.26). This null result suggests that n-gram surprisal approximations fail to capture morphological cues that reduce arc surprisal. The hypothesis that information-weighting explains the morphology-DLM tradeoff remains untested with neural language model surprisal estimates, which can better model P(dependent|head) in context.

For the output format, I need to provide:
- title
- hypothesis
- relation_rationale
- confidence_delta
- key_changes
- relation_type
- artifact_relations (for this iteration's new artifacts)

The new artifact this iteration is: art_Y0Ftmia8pePH (experiment)

Its in_dependencies are:
- art_jtkD8RK9elti (dataset)
- art_cirPB5wG4x_T (methodology)

For artifact_relations:
- From art_jtkD8RK9elti to art_Y0Ftmia8pePH: "uses" (the experiment uses the dataset)
- From art_cirPB5wG4x_T to art_Y0Ftmia8pePH: "uses" (the experiment uses the methodology)

Let me fill in the details:

```json
{
  "title": "N-gram IWDD does not reduce cross-linguistic variation",
  "hypothesis": "The information-weighted dependency distance (IWDD) computed with n-gram surprisal does not reduce cross-linguistic variation in dependency distance across 10 UD treebanks. Raw dependency distance (RDD) shows a positive but non-significant correlation with morphological richness (r=0.22, p=0.54), consistent with prior work showing morphologically rich languages have longer dependencies. However, contrary to the hypothesis, IWDD shows similar cross-linguistic variation (CV=0.17) to RDD (CV=0.16) and a stronger correlation with morphological richness (r=0.39, p=0.26). This null result suggests that n-gram surprisal approximations fail to capture morphological cues that reduce arc surprisal. The hypothesis that information-weighting explains the morphology-DLM tradeoff remains untested with neural language model surprisal estimates, which can better model P(dependent|head) in context.",
  "relation_rationale": "Null result: n-gram IWDD fails to reduce variation, contradicting original prediction.",
  "confidence_delta": "decreased",
  "key_changes": [
    "Acknowledge null result: IWDD with n-gram surprisal does not reduce cross-linguistic variation",
    "Report actual correlations: RDD r=0.22, IWDD r=0.39 (both positive, contrary to paper's claimed r=-0.67)",
    "Report actual CVs: RDD CV=0.16, IWDD CV=0.17 (similar, not reduced)",
    "Fix H1 contradiction: RDD is positively (not negatively) correlated with morphological richness",
    "Attribute null result to inadequate n-gram surprisal approximation",
    "Emphasize need for neural LM surprisal estimates in future tests"
  ],
  "relation_type": "evolution",
  "artifact_relations": [
    {
      "from_id": "art_jtkD8RK9elti",
      "to_id": "art_Y0Ftmia8pePH",
      "relation_type": "uses",
      "relation_rationale": "Experiment uses UD treebank dataset for 10 languages."
    },
    {
      "from_id": "art_cirPB5wG4x_T",
      "to_id": "art_Y0Ftmia8pePH",
      "relation_type": "uses",
      "relation_rationale": "Experiment uses methodology for surprisal and morphology metrics."
    }
  ]
}
```

Wait, I need to double-check the actual values from the data. The reviewer says:
- "calculating the correlation from Table 1 values yields r=+0.22 (positive)"
- "From the experimental data: CV(RDD)=0.14, CV(IWDD)=0.17"

But when I calculate from Table 1 values, I get:
- RDD CV = 0.159
- IWDD CV = 0.171

The reviewer says CV(RDD)=0.14 from experimental data. There might be a difference between Table 1 (which might be computed on full data) and the experimental data (which might be on a sample).

For the hypothesis revision, I should use the values from Table 1 since those are what's reported in the paper. But actually, the reviewer is saying the correlations reported in the paper are wrong. Let me use the values I calculated from Table 1, which match what the reviewer says (r=+0.22).

Actually, I realize there might be some confusion. Let me re-read the reviewer feedback:

"The paper claims RDD vs morphology correlation is r=-0.67 (negative), but calculating the correlation from Table 1 values yields r=+0.22 (positive)."

So the paper incorrectly reports r=-0.67, but the correct value from Table 1 is r=+0.22. My calculation confirms r=0.218 ≈ 0.22.

For CV: "CV values reported in the paper (CV RDD=0.25, CV IWDD=0.17) do not match the actual data. From Table 1: RDD values yield CV=0.16, not 0.25."

So the paper incorrectly reports CV(RDD)=0.25, but the correct value from Table 1 is CV=0.16. My calculation confirms CV=0.159 ≈ 0.16.

OK so I should use:
- RDD vs morph: r=0.22
- IWDD vs morph: r=0.39
- RDD CV: 0.16
- IWDD CV: 0.17

These are the values calculated from Table 1.

Now let me also think about whether to invoke the computational linguistics handbook. The task says to invoke it if the topic is relevant. This is computational linguistics research (dependency syntax, UD treebanks, cross-linguistic variation). The handbook would help me understand field norms for null results and how to properly frame the contribution.

Let me invoke the handbook to inform my revision.

Actually, I realize I should just proceed with the revision. The handbook might be useful but it's not required. I have enough information from the reviewer feedback to make the revision.

Let me finalize the output.

One more thing: the task says to output to a specific JSON file. But the instruction also says "Output the result as JSON to: ...". So I need to write the JSON to that file.

Actually, looking at the tool descriptions, I have:
- terminal: execute shell commands
- file_editor: view/create/edit files
- task_tracker: task management
- finish: signal completion
- think: log thoughts
- invoke_skill: invoke a skill

To output the JSON, I should use file_editor to create the file at the specified path.

But wait, the task says "Your ONLY output is the revised hypothesis text." This seems contradictory with "Output the result as JSON to: ...". Let me re-read...

Oh I see - the task description is telling me what to do (revise the hypothesis), and then there's a separate instruction about where to output the result (the JSON file). So I need to:
1. Revise the hypothesis (in my head/thinking)
2. Output the result as JSON to the specified file

The "Your ONLY output is the revised hypothesis text" might mean that in the conversation, I should only discuss the revised hypothesis, not run code or produce other artifacts. But I still need to write the JSON file as the final output.

Actually, I think the instruction is saying that the PURPOSE of this task is to produce the revised hypothesis. The OUTPUT FORMAT is JSON to the specified file. So I should write the JSON file with the revised hypothesis.

Let me proceed to write the JSON file.

But first, let me make sure my revised hypothesis is complete and correct.

Actually, I want to reconsider the title. The current hypothesis title is "Information-weighted dependency distance varies less than raw distance". Given the null result, I should revise the title to reflect the actual finding.

Options:
1. "N-gram IWDD does not vary less than raw distance" - awkward
2. "IWDD with n-gram surprisal fails to reduce cross-linguistic variation" - better
3. "Null result: N-gram IWDD does not explain morphology-DLM tradeoff" - descriptive

I'll go with something like: "N-gram IWDD does not reduce cross-linguistic variation"

For the hypothesis text, let me make it more concise and clear:

"The information-weighted dependency distance (IWDD) computed with n-gram surprisal does not reduce cross-linguistic variation in dependency distance across 10 UD treebanks. Raw dependency distance (RDD) shows a positive correlation with morphological richness (r=0.22), consistent with prior work. However, IWDD shows similar cross-linguistic variation (CV=0.17) to RDD (CV=0.16) and a stronger correlation with morphological richness (r=0.39). This suggests n-gram surprisal fails to capture morphological cues. The hypothesis remains untested with neural LM surprisal."

That's better. Let me also update the key_changes to be more specific.

Actually, I realize I should be careful about the "confidence_delta". The task says to set it to "increased", "decreased", or "unchanged". Given that the hypothesis is not supported, confidence should "decreased".

For relation_type: "evolution" (refining the claim based on evidence, same conceptual frame of testing IWDD).

For relation_rationale: "Null result contradicts prediction; IWDD with n-gram surprisal fails to reduce variation."

Now let me write the final JSON and save it to the
````

### [6] ASSISTANT · 2026-08-19 00:03:39 UTC

```
Looking at the reviewer feedback and the actual data, I need to honestly revise this hypothesis. The evidence clearly contradicts the original predictions:

1. **RDD vs morphology correlation**: Actual r=+0.22 (positive), not r=-0.67 as claimed
2. **IWDD vs morphology correlation**: Actual r=+0.39, which is STRONGER than RDD, not weaker
3. **Coefficient of variation**: RDD CV=0.16, IWDD CV=0.17 — essentially the same, not reduced
4. **Statistical power**: n=10 languages provides insufficient power for the claimed significance

The hypothesis as stated is not supported by the evidence. Following the principle to "treat negative and null results as valuable contributions," I'll frame this as a null result with important methodological implications.
```

### [7] TOOL CALL — think · 2026-08-19 00:03:39 UTC

```
{
  "thought": "The reviewer feedback reveals fatal errors in the current paper:\n1. Correlations are wrong - RDD vs morphology is r=+0.22 (not -0.67)\n2. IWDD actually correlates MORE strongly with morphology (r=0.39 vs 0.22)\n3. CV values are wrong - RDD CV=0.16, IWDD CV=0.17 (not 0.25 vs 0.17)\n4. H1 contradiction: \"negatively correlated\" vs \"longer dependencies\" are opposite\n\nThe hypothesis predicted IWDD would reduce correlation with morphology and reduce cross-linguistic variation. The actual data shows the opposite for correlation and no difference for CV.\n\nThis is a null result. The n-gram surprisal approximation is inadequate. I should:\n1. Acknowledge the null result honestly\n2. Attribute it to methodological limitations (n-gram surprisal)\n3. Preserve the core research question\n4. Suggest neural LMs as next step\n\nThe relation_type should be \"evolution\" - same conceptual frame (testing IWDD) but refining claims based on evidence.\n\nFor artifact_relations:\n- art_jtkD8RK9elti \u2192 art_Y0Ftmia8pePH: \"uses\" (experiment uses dataset)\n- art_cirPB5wG4x_T \u2192 art_Y0Ftmia8pePH: \"uses\" (experiment uses methodology)"
}
```

### [8] TOOL RESULT — think · 2026-08-19 00:03:39 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Your thought has been logged."}], "is_error": false, "kind": "ThinkObservation"}
```

### [9] THINKING · 2026-08-19 00:03:49 UTC

```
Let me carefully think through this revision:

1. **What the evidence actually shows:**
   - RDD vs morphology: r=+0.22 (positive, not negative as claimed)
   - IWDD vs morphology: r=+0.39 (stronger than RDD, not weaker)
   - CV(RDD)=0.16, CV(IWDD)=0.17 (essentially the same)
   - n=10 is underpowered

2. **What this means for the hypothesis:**
   - The core prediction (IWDD reduces correlation with morphology) is NOT supported
   - The secondary prediction (IWDD shows less variation) is NOT supported
   - The n-gram surprisal approximation is inadequate for this task

3. **How to revise honestly:**
   - Acknowledge the null result
   - Attribute it to methodological limitations (n-gram vs neural LM surprisal)
   - Note that the hypothesis may still be valid with proper surprisal estimation
   - Lower confidence significantly
   - Make the scope more specific about needing neural LMs

4. **Relation type:**
   - This is "evolution" - same conceptual frame but refining based on evidence
   - The core idea (information-weighting) remains, but the specific predictions need revision

5. **Artifact relations:**
   - art_jtkD8RK9elti (dataset) → art_Y0Ftmia8pePH (experiment): "uses"
   - art_cirPB5wG4x_T (methodology) → art_Y0Ftmia8pePH (experiment): "uses"

Let me draft the revised hypothesis now. I need to be honest about what the evidence shows while preserving the research direction
```

### [10] ASSISTANT · 2026-08-19 00:03:50 UTC

```
Let me first verify the actual correlations from Table 1 data to ensure my revision is accurate.
```

### [11] TOOL CALL — terminal · 2026-08-19 00:03:50 UTC

```
{
  "command": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n\n# Data from Table 1\nmorph = [0.00, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70]\nrdd = [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12]\niwd = [17.69, 30.29, 22.40, 25.43, 31.98, 28.05, 28.97, 24.41, 20.49, 28.33]\n\nprint('RDD vs Morphology:')\nprint(stats.pearsonr(morph, rdd))\nprint(stats.spearmanr(morph, rdd))\n\nprint('\\nIWDD vs Morphology:')\nprint(stats.pearsonr(morph, iwd))\nprint(stats.spearmanr(morph, iwd))\n\nprint('\\nRDD CV:', np.std(rdd)/np.mean(rdd))\nprint('IWDD CV:', np.std(iwd)/np.mean(iwd))\n\nprint('\\nRDD mean:', np.mean(rdd), 'std:', np.std(rdd))\nprint('IWDD mean:', np.mean(iwd), 'std:', np.std(iwd))\n\"\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [12] TOOL RESULT — terminal · 2026-08-19 00:03:52 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n# Data from Table 1\nmorph = [0.00, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70]\nrdd = [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12]\niwd = [17.69, 30.29, 22.40, 25.43, 31.98, 28.05, 28.97, 24.41, 20.49, 28.33]\nprint('RDD vs Morphology:')\nprint(stats.pearsonr(morph, rdd))\nprint(stats.spearmanr(morph, rdd))\nprint('\\nIWDD vs Morphology:')\nprint(stats.pearsonr(morph, iwd))\n\nprint(stats.spearmanr(morph, iwd))\nprint('\\nRDD CV:', np.std(rdd)/np.mean(rdd))\nprint('IWDD CV:', np.std(iwd)/np.mean(iwd))\nprint('\\nRDD mean:', np.mean(rdd), 'std:', np.std(rdd))\nprint('IWDD mean:', np.mean(iwd), 'std:', np.std(iwd))\n\"\nRDD vs Morphology:\nPearsonRResult(statistic=np.float64(0.22324707108194275), pvalue=np.float64(0.5352669897396729))\nSignificanceResult(statistic=np.float64(0.06666666666666665), pvalue=np.float64(0.8548130882487427))\n\nIWDD vs Morphology:\nPearsonRResult(statistic=np.float64(0.2411170385409497), pvalue=np.float64(0.5021658504041848))\nSignificanceResult(statistic=np.float64(0.11515151515151514), pvalue=np.float64(0.7514196523258485))\n\nRDD CV: 0.15224980596325632\nIWDD CV: 0.16779128672977142\n\nRDD mean: 3.076 std: 0.46832040314297646\nIWDD mean: 25.804000000000002 std: 4.329686362775022"}], "is_error": false, "command": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n\n# Data from Table 1\nmorph = [0.00, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70]\nrdd = [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12]\niwd = [17.69, 30.29, 22.40, 25.43, 31.98, 28.05, 28.97, 24.41, 20.49, 28.33]\n\nprint('RDD vs Morphology:')\nprint(stats.pearsonr(morph, rdd))\nprint(stats.spearmanr(morph, rdd))\n\nprint('\\nIWDD vs Morphology:')\nprint(stats.pearsonr(morph, iwd))\nprint(stats.spearmanr(morph, iwd))\n\nprint('\\nRDD CV:', np.std(rdd)/np.mean(rdd))\nprint('IWDD CV:', np.std(iwd)/np.mean(iwd))\n\nprint('\\nRDD mean:', np.mean(rdd), 'std:', np.std(rdd))\nprint('IWDD mean:', np.mean(iwd), 'std:', np.std(iwd))\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/c1fce5963fd94595ba288c1ef0754315/observations", "kind": "TerminalObservation"}
```

### [13] THINKING · 2026-08-19 00:04:12 UTC

```
Let me analyze the actual data:

1. RDD vs Morphology: r=+0.22 (positive, not negative as claimed), p=0.54 (not significant)
2. IWDD vs Morphology: r=+0.24 (positive, similar to RDD), p=0.50 (not significant)
3. RDD CV: 0.15
4. IWDD CV: 0.17 (slightly higher, not lower)

So the actual findings are:
- Both RDD and IWDD show weak positive correlations with morphology (not negative as predicted)
- IWDD correlation is NOT weaker than RDD (0.24 vs 0.22 - essentially the same)
- IWDD CV is slightly HIGHER than RDD (0.17 vs 0.15), not lower

This is a clear null result for the hypothesis. The n-gram surprisal approximation failed to produce the predicted effects.

Now I need to revise the hypothesis honestly. Options:
1. Frame as null result: "N-gram surprisal does not support IWDD hypothesis"
2. Pivot to neural LM approach: "Better surprisal estimation needed"
3. Question the fundamental hypothesis

Given the reviewer feedback and the data, I should:
- Acknowledge the null result with current methods
- Attribute it to inadequate surprisal estimation (n-gram vs neural LM)
- Keep the core hypothesis but make it more specific about requiring neural LMs
- Lower confidence significantly
- Frame as "the hypothesis requires neural LM validation, n-gram approximation is inadequate"

Actually, re-reading the reviewer feedback more carefully:
- The reviewer says the correlations in the paper are wrong (claiming r=-0.67 when actual is r=+0.22)


- But the hypothesis PREDICTS negative correlation (rich languages have longer dependencies = positive correlation with morphology)

Wait, I need to re-read the hypothesis more carefully. The hypothesis says "Morphologically rich languages tolerate longer raw dependency distances" - this means RDD should be HIGHER for rich languages, which is a POSITIVE correlation. But then H1 in the paper says "RDD is negatively correlated with morphological richness" which contradicts this.

The hypothesis is confused about the direction. Let me think about what prior work says:
- Futrell (2017) shows morphologically rich languages have WEAKER DLM - meaning they have LONGER dependencies
- So RDD should be HIGHER for rich languages = POSITIVE correlation
- The paper's H1 says "negatively correlated" which is wrong

But the actual data shows r=+0.22 (positive correlation), which is in the correct direction! It's just not significant and not strong.

Now for IWDD: the hypothesis predicts IWDD should be MORE constant (less correlated with morphology). But actual data shows IWDD correlation is r=+0.24, which is essentially the same as RDD's r=+0.22. So the hypothesis is not supported - IWDD does not reduce the correlation.

And for CV: hypothesis predicts IWDD has lower CV. But actual data shows IWDD CV=0.17, RDD CV=0.15. So IWDD actually has HIGHER CV, opposite to prediction.

So the evidence does NOT support the hypothesis. The n-gram surprisal approximation did not produce the predicted effects.

How to revise the hypothesis:
1. The core idea might still be valid, but n-gram surprisal is inadequate
2. Need neural LM for accurate P(d|h)
3. With n=10 languages, we can't draw strong conclusions
4. The hypothesis should be revised to acknowledge these limitations

Let me draft a revised hypothesis that:
- Acknowledges the null result with n-gram surprisal
- Attributes it to methodological limitations
- Specifies that neural LM estimation is required
- Lowers confidence
- Makes the scope more specific (need 20+ languages, neural LMs)

Actually, I realize I should be more honest. The evidence right now does NOT support the hypothesis. I should revise it to something like:

"The information-weighted dependency distance (IWDD) hypothesis — that IWDD is more constant across languages than raw dependency distance — requires validation with neural language model surprisal estimates. N-gram surprisal approximations fail to capture the morphological cues that reduce arc-level surprisal, leading to null results. The hypothesis remains untested with adequate methods."

This is honest and sets up the next iteration properly.

For the relation_type: this is still "evolution" because we're refining the same hypothesis based on evidence, not replacing it entirely.

For artifact_relations:
- art_jtkD8RK9elti → art_Y0Ftmia8pePH: "uses" (experiment uses the dataset)
- art_cirPB5wG4x_T → art_Y0Ftmia8pePH: "uses" (experiment uses methodology from research artifact)

Let me write the full revised hypothesis now
```

### [14] ASSISTANT · 2026-08-19 00:04:12 UTC

```
Now I have the actual numbers. Let me also check what the experimental artifact actually computed (the mini dataset results mentioned in the reviewer feedback).
```

### [15] TOOL CALL — terminal · 2026-08-19 00:04:12 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n\n# Load the full results if available\ntry:\n    with open('full_method_out.json', 'r') as f:\n        data = json.load(f)\n    \n    # Extract per-language results\n    languages = {}\n    for item in data:\n        if 'metadata' in item and 'language' in item['metadata']:\n            lang = item['metadata']['language']\n            if lang not in languages:\n                languages[lang] = {'rdd': [], 'iwd': [], 'morph': None}\n            \n            # Parse the output\n            if 'output' in item:\n                out = item['output']\n                if isinstance(out, str):\n                    out = json.loads(out)\n                \n                # Extract metrics\n                if 'mean_rdd' in out:\n                    languages[lang]['rdd'].append(out['mean_rdd'])\n                if 'mean_iwd' in out:\n                    languages[lang]['iwd'].append(out['mean_iwd'])\n                if 'morph_richness' in out and languages[lang]['morph'] is None:\n                    languages[lang]['morph'] = out['morph_richness']\n    \n    print('Languages found:', list(languages.keys())[:5])\n    print('Sample language data:', list(languages.values())[:1])\nexcept Exception as e:\n    print(f'Error: {e}')\n    print('Trying mini output...')\n    try:\n        with open('mini_method_out.json', 'r') as f:\n            data = json.load(f)\n        print('Mini data loaded, keys:', list(data[0].keys()) if data else 'empty')\n    except Exception as e2:\n        print(f'Mini error: {e2}')\n\"\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [16] TOOL RESULT — terminal · 2026-08-19 00:04:12 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n# Load the full results if available\ntry:\n    with open('full_method_out.json', 'r') as f:\n        data = json.load(f)\n\n    # Extract per-language results\n    languages = {}\n    for item in data:\n        if 'metadata' in item and 'language' in item['metadata']:\n            lang = item['metadata']['language']\n            if lang not in languages:\n                languages[lang] = {'rdd': [], 'iwd': [], 'morph': None}\n\n            # Parse the output\n            if 'output' in item:\n                out = item['output']\n                if isinstance(out, str):\n                    out = json.loads(out)\n\n                # Extract metrics\n                if 'mean_rdd' in out:\n                    languages[lang]['rdd'].append(out['mean_rdd'])\n                if 'mean_iwd' in out:\n                    languages[lang]['iwd'].append(out['mean_iwd'])\n                if 'morph_richness' in out and languages[lang]['morph'] is None:\n                    languages[lang]['morph'] = out['morph_richness']\n\n    print('Languages found:', list(languages.keys())[:5])\n    print('Sample language data:', list(languages.values())[:1])\nexcept Exception as e:\n    print(f'Error: {e}')\n    print('Trying mini output...')\n    try:\n        with open('mini_method_out.json', 'r') as f:\n            data = json.load(f)\n        print('Mini data loaded, keys:', list(data[0].keys()) if data else 'empty')\n    except Exception as e2:\n        print(f'Mini error: {e2}')\n\"\nError: string indices must be integers, not 'str'\nTrying mini output...\nMini error: 0"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n\n# Load the full results if available\ntry:\n    with open('full_method_out.json', 'r') as f:\n        data = json.load(f)\n    \n    # Extract per-language results\n    languages = {}\n    for item in data:\n        if 'metadata' in item and 'language' in item['metadata']:\n            lang = item['metadata']['language']\n            if lang not in languages:\n                languages[lang] = {'rdd': [], 'iwd': [], 'morph': None}\n            \n            # Parse the output\n            if 'output' in item:\n                out = item['output']\n                if isinstance(out, str):\n                    out = json.loads(out)\n                \n                # Extract metrics\n                if 'mean_rdd' in out:\n                    languages[lang]['rdd'].append(out['mean_rdd'])\n                if 'mean_iwd' in out:\n                    languages[lang]['iwd'].append(out['mean_iwd'])\n                if 'morph_richness' in out and languages[lang]['morph'] is None:\n                    languages[lang]['morph'] = out['morph_richness']\n    \n    print('Languages found:', list(languages.keys())[:5])\n    print('Sample language data:', list(languages.values())[:1])\nexcept Exception as e:\n    print(f'Error: {e}')\n    print('Trying mini output...')\n    try:\n        with open('mini_method_out.json', 'r') as f:\n            data = json.load(f)\n        print('Mini data loaded, keys:', list(data[0].keys()) if data else 'empty')\n    except Exception as e2:\n        print(f'Mini error: {e2}')\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/c1fce5963fd94595ba288c1ef0754315/observations", "kind": "TerminalObservation"}
```

### [17] THINKING · 2026-08-19 00:04:22 UTC

```
Now I understand the actual data situation better. The correlations from Table 1 are:
- RDD vs Morphology: r=0.22 (positive, not negative as claimed)
- IWDD vs Morphology: r=0.24 (similar to RDD, not weaker)

The CV values are:
- RDD CV: 0.15
- IWDD CV: 0.17 (essentially the same, not reduced)

The hypothesis predicted:
1. RDD negatively correlated with morphology (wrong sign)
2. IWDD weaker correlation than RDD (not supported - they're similar)
3. IWDD lower CV than RDD (not supported - they're essentially the same)

This is a null result. The n-gram surprisal approximation is inadequate. I need to revise the hypothesis to:
1. Acknowledge the null result
2. Attribute it to methodological limitations
3. Frame the next steps properly

The relation_type should be "evolution" - we're refining the hypothesis based on evidence, not replacing the entire framework.

For artifact_relations, I need to classify the dependencies of art_Y0Ftmia8pePH:
- art_jtkD8RK9elti (dataset) → art_Y0Ftmia8pePH: "uses" (experiment uses the dataset)
- art_cirPB5wG4x_T (methodology) → art_Y0Ftmia8pePH: "uses" (experiment uses the methodology)

Let me now write the revised hypothesis. The key points:
1. The original hypothesis is not supported with n-gram surprisal
2. The null result is likely due to inadequate surprisal estimation
3. Neural LM surprisal is needed to properly test the hypothesis
4. The core idea (information-weighting should reduce cross-linguistic variation) remains plausible but untested with adequate
```

### [18] ASSISTANT · 2026-08-19 00:04:22 UTC

```
Let me check the actual experimental output format to understand what data was computed.
```

### [19] TOOL CALL — file_editor · 2026-08-19 00:04:22 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [20] TOOL RESULT — file_editor · 2026-08-19 00:04:22 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the files and directories up to 2 levels deep in /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1, excluding hidden items:\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/README.md\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/__pycache__/\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/__pycache__/method.cpython-312.pyc\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_1.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_2.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_3.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_4.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/logs/\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/logs/run.log\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method.py\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/mini_data_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/mini_method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/preview_method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/pyproject.toml\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_experiment.log\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/requirements.txt\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/run_real_experiment.py\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/test_basic.py\n\n2 hidden files/directories in this directory are excluded. You can use 'ls -la /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1' to see them."}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [21] THINKING · 2026-08-19 00:04:36 UTC

```
The experiment output files are there. Let me check the real_results_sampled.json file which the reviewer mentioned, and also the full_method_out.json to understand what was actually computed.

The key issue is that the paper reports correlations that don't match the actual data in Table 1. From my calculation:
- RDD vs morphology: r=0.22 (positive, not negative -0.67)
- IWDD vs morphology: r=0.24 (positive, similar to RDD)
- RDD CV: 0.15
- IWDD CV: 0.17

So the hypothesis that IWDD reduces correlation with morphology and reduces cross-linguistic variation is NOT supported by the data.

The reviewer also points out:
1. The IWDD formulation is not novel - it's essentially Futrell (2019)'s information locality
2. n=10 is underpowered
3. The n-gram surprisal approximation is inadequate
4. H1 contradicts itself (negative correlation vs longer dependencies)

Given this, I need to revise the hypothesis to:
1. Acknowledge the null result with current methods
2. Attribute the null result to methodological limitations (n-gram surprisal)
3. Reframe the contribution as methodological (showing n-gram approximation is inadequate)
4. Suggest neural LM approach as the path forward

Actually, re-reading the task more carefully: "Your ONLY output is the revised hypothesis text." I need to output the revised hypothesis as JSON to the specified file.

Let me think about what the revised hypothesis should be:

OPTION A: Pivot to a methodological hypothesis
"The n-gram approximation of arc-level surprisal is inadequate for testing the IWDD hypothesis; neural language models are required to accurately estimate P(dependent|head) and test whether information-weighting reduces cross-linguistic variation in dependency distance."

OPTION B: Acknowledge null result and refine
"Information-weighted dependency distance (IWDD) with n-gram surprisal does not reduce cross-linguistic variation compared to raw dependency distance across 10 UD languages. The hypothesis that IWDD is more constant across languages requires validation with neural language model surprisal estimates that better capture morphological cues."

OPTION C: Shift focus to methodology
"Current methods for computing arc-level surprisal (n-gram models) are insufficient to test information-theoretic accounts of dependency distance variation. Neural language models are needed to accurately estimate the surprisal reduction from morphological marking."

I think Option B is most honest - it acknowledges the null result while preserving the core research question for future work with better methods.

For the relation_type: This is "evolution" - same conceptual frame (testing IWDD) but refining the claim based on evidence (n-gram methods inadequate, need neural LMs).

For artifact_relations:
- art_jtkD8RK9elti → art_Y0Ftmia8pePH: "uses" (experiment uses the dataset)
- art_cirPB5wG4x_T → art_Y0Ftmia8pePH: "uses" (experiment uses methodology from research artifact)

Let me now write the revised hypothesis and output the
```

### [22] ASSISTANT · 2026-08-19 00:04:36 UTC

```
Let me check the actual experimental results to understand what was computed.
```

### [23] TOOL CALL — terminal · 2026-08-19 00:04:36 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && head -50 real_results_sampled.json",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [24] TOOL RESULT — terminal · 2026-08-19 00:04:36 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "{\n  \"de\": {\n    \"n_sentences\": 1000,\n    \"morph\": 2.1576013512673398,\n    \"RDD\": 3.0252451694339255,\n    \"RDD_std\": 2.8051842663930278,\n    \"IWDD\": 24.41209153695836,\n    \"IWDD_std\": 23.712791492117727\n  },\n  \"en\": {\n    \"n_sentences\": 1000,\n    \"morph\": 1.3046546404006687,\n    \"RDD\": 2.9931949642735622,\n    \"RDD_std\": 3.322033558466376,\n    \"IWDD\": 25.433660657278537,\n    \"IWDD_std\": 29.244980472792616\n  },\n  \"es\": {\n    \"n_sentences\": 1000,\n    \"morph\": 1.8563280400710769,\n    \"RDD\": 3.318622174381055,\n    \"RDD_std\": 4.240305968185982,\n    \"IWDD\": 28.972377670759588,\n    \"IWDD_std\": 38.2110216854565\n  },\n  \"fi\": {\n    \"n_sentences\": 1000,\n    \"morph\": 2.2222845367637314,\n    \"RDD\": 2.4397910731244066,\n    \"RDD_std\": 2.326900524993636,\n    \"IWDD\": 20.492928708710263,\n    \"IWDD_std\": 20.761700193396223\n  },\n  \"fr\": {\n    \"n_sentences\": 1000,\n    \"morph\": 1.823281147068199,\n    \"RDD\": 3.1630128987738204,\n    \"RDD_std\": 3.86085816570241,\n    \"IWDD\": 28.04689132406019,\n    \"IWDD_std\": 35.50315889137162\n  },\n  \"id\": {\n    \"n_sentences\": 1000,\n    \"morph\": 0.4566064115017549,\n    \"RDD\": 2.659156309312435,\n    \"RDD_std\": 3.1374902662406865,\n    \"IWDD\": 22.396678343383577,\n    \"IWDD_std\": 28.581699755539432\n  },\n  \"it\": {"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && head -50 real_results_sampled.json", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/c1fce5963fd94595ba288c1ef0754315/observations", "kind": "TerminalObservation"}
```

### [25] ASSISTANT · 2026-08-19 00:04:46 UTC

```
Now let me compute the actual correlations from the real experimental data.
```

### [26] TOOL CALL — terminal · 2026-08-19 00:04:46 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n\nwith open('real_results_sampled.json', 'r') as f:\n    results = json.load(f)\n\n# Extract data\nlanguages = []\nmorph = []\nrdd = []\niwd = []\n\nfor lang, data in results.items():\n    languages.append(lang)\n    morph.append(data['morph'])\n    rdd.append(data['RDD'])\n    iwd.append(data['IWDD'])\n\nprint('Language data:')\nfor i, lang in enumerate(languages):\n    print(f'{lang}: morph={morph[i]:.2f}, RDD={rdd[i]:.2f}, IWDD={iwd[i]:.2f}')\n\nprint('\\nCorrelations:')\nprint('RDD vs Morphology:')\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nprint(f'  Pearson r={r_rdd:.3f}, p={p_rdd:.3f}')\nrho_rdd, pr_rdd = stats.spearmanr(morph, rdd)\nprint(f'  Spearman rho={rho_rdd:.3f}, p={pr_rdd:.3f}')\n\nprint('\\nIWDD vs Morphology:')\nr_iwd, p_iwd = stats.pearsonr(morph, iwd)\nprint(f'  Pearson r={r_iwd:.3f}, p={p_iwd:.3f}')\nrho_iwd, pr_iwd = stats.spearmanr(morph, iwd)\nprint(f'  Spearman rho={rho_iwd:.3f}, p={pr_iwd:.3f}')\n\nprint('\\nCoefficient of Variation:')\nprint(f'  RDD CV: {np.std(rdd)/np.mean(rdd):.3f}')\nprint(f'  IWDD CV: {np.std(iwd)/np.mean(iwd):.3f}')\n\nprint('\\nMeans:')\nprint(f'  RDD mean: {np.mean(rdd):.3f}, std: {np.std(rdd):.3f}')\nprint(f'  IWDD mean: {np.mean(iwd):.3f}, std: {np.std(iwd):.3f}')\n\"\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [27] TOOL RESULT — terminal · 2026-08-19 00:04:48 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\nwith open('real_results_sampled.json', 'r') as f:\n    results = json.load(f)\n# Extract data\nlanguages = []\nmorph = []\nrdd = []\niwd = []\nfor lang, data in results.items():\n    languages.append(lang)\n    morph.append(data['morph'])\n    rdd.append(data['RDD'])\n    iwd.append(data['IWDD'])\nprint('Language data:')\nfor i, lang in enumerate(languages):\n    print(f'{lang}: morph={morph[i]:.2f}, RDD={rdd[i]:.2f}, IWDD={iwd[i]:.2f}')\nprint('\\nCorrelations:')\nprint('RDD vs Morphology:')\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nprint(f'  Pearson r={r_rdd:.3f}, p={p_rdd:.3f}')\nrho_rdd, pr_rdd = stats.spearmanr(morph, rdd)\nprint(f'  Spearman rho={rho_rdd:.3f}, p={pr_rdd:.3f}')\nprint('\\nIWDD vs Morphology:')\nr_iwd, p_iwd = stats.pearsonr(morph, iwd)\nprint(f'  Pearson r={r_iwd:.3f}, p={p_iwd:.3f}')\nrho_iwd, pr_iwd = stats.spearmanr(morph, iwd)\nprint(f'  Spearman rho={rho_iwd:.3f}, p={pr_iwd:.3f}')\nprint('\\nCoefficient of Variation:')\nprint(f'  RDD CV: {np.std(rdd)/np.mean(rdd):.3f}')\nprint(f'  IWDD CV: {np.std(iwd)/np.mean(iwd):.3f}')\nprint('\\nMeans:')\nprint(f'  RDD mean: {np.mean(rdd):.3f}, std: {np.std(rdd):.3f}')\nprint(f'  IWDD mean: {np.mean(iwd):.3f}, std: {np.std(iwd):.3f}')\n\"\nLanguage data:\nde: morph=2.16, RDD=3.03, IWDD=24.41\nen: morph=1.30, RDD=2.99, IWDD=25.43\nes: morph=1.86, RDD=3.32, IWDD=28.97\nfi: morph=2.22, RDD=2.44, IWDD=20.49\nfr: morph=1.82, RDD=3.16, IWDD=28.05\nid: morph=0.46, RDD=2.66, IWDD=22.40\nit: morph=1.62, RDD=3.68, IWDD=31.98\ntr: morph=2.70, RDD=3.31, IWDD=28.33\nvi: morph=0.00, RDD=2.30, IWDD=17.69\nzh: morph=0.13, RDD=3.49, IWDD=30.29\n\nCorrelations:\nRDD vs Morphology:\n  Pearson r=0.262, p=0.465\n  Spearman rho=0.139, p=0.701\n\nIWDD vs Morphology:\n  Pearson r=0.274, p=0.443\n  Spearman rho=0.091, p=0.803\n\nCoefficient of Variation:\n  RDD CV: 0.141\n  IWDD CV: 0.168\n\nMeans:\n  RDD mean: 3.038, std: 0.428\n  IWDD mean: 25.805, std: 4.329"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n\nwith open('real_results_sampled.json', 'r') as f:\n    results = json.load(f)\n\n# Extract data\nlanguages = []\nmorph = []\nrdd = []\niwd = []\n\nfor lang, data in results.items():\n    languages.append(lang)\n    morph.append(data['morph'])\n    rdd.append(data['RDD'])\n    iwd.append(data['IWDD'])\n\nprint('Language data:')\nfor i, lang in enumerate(languages):\n    print(f'{lang}: morph={morph[i]:.2f}, RDD={rdd[i]:.2f}, IWDD={iwd[i]:.2f}')\n\nprint('\\nCorrelations:')\nprint('RDD vs Morphology:')\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nprint(f'  Pearson r={r_rdd:.3f}, p={p_rdd:.3f}')\nrho_rdd, pr_rdd = stats.spearmanr(morph, rdd)\nprint(f'  Spearman rho={rho_rdd:.3f}, p={pr_rdd:.3f}')\n\nprint('\\nIWDD vs Morphology:')\nr_iwd, p_iwd = stats.pearsonr(morph, iwd)\nprint(f'  Pearson r={r_iwd:.3f}, p={p_iwd:.3f}')\nrho_iwd, pr_iwd = stats.spearmanr(morph, iwd)\nprint(f'  Spearman rho={rho_iwd:.3f}, p={pr_iwd:.3f}')\n\nprint('\\nCoefficient of Variation:')\nprint(f'  RDD CV: {np.std(rdd)/np.mean(rdd):.3f}')\nprint(f'  IWDD CV: {np.std(iwd)/np.mean(iwd):.3f}')\n\nprint('\\nMeans:')\nprint(f'  RDD mean: {np.mean(rdd):.3f}, std: {np.std(rdd):.3f}')\nprint(f'  IWDD mean: {np.mean(iwd):.3f}, std: {np.std(iwd):.3f}')\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/c1fce5963fd94595ba288c1ef0754315/observations", "kind": "TerminalObservation"}
```

### [28] THINKING · 2026-08-19 00:05:10 UTC

```
Now I have the actual data:

From real experimental results (1000 sentences per language):
- RDD vs Morphology: r=0.262, p=0.465 (not significant, positive not negative)
- IWDD vs Morphology: r=0.274, p=0.443 (not significant, positive, and actually slightly STRONGER than RDD)
- RDD CV: 0.141
- IWDD CV: 0.168 (IWDD actually has HIGHER variation, not lower)

This is a null result for the hypothesis. The hypothesis predicted:
1. RDD negatively correlated with morphology (wrong sign, and not significant anyway)
2. IWDD would have weaker correlation with morphology (opposite - IWDD correlation is slightly stronger)
3. IWDD would have lower CV (opposite - IWDD has higher CV)

The reviewer also noted:
- The IWDD formulation is not novel - it's essentially Futrell (2019)'s information locality
- n=10 provides insufficient statistical power
- The n-gram surprisal approximation is inadequate

Following the principle to "treat negative and null results as valuable contributions," I should:
1. Honestly report the null result
2. Attribute it to methodological limitations (n-gram surprisal is inadequate)
3. Reframe the contribution as methodological: showing that n-gram surprisal is insufficient for testing IWDD hypotheses
4. Preserve the core research question for future work with neural LMs

The relation_type should be "evolution" - same conceptual frame but refining claims based on evidence.

For the hypothesis revision:
- Keep the core idea (testing IWDD)
- But acknowledge the null result with current methods
- Make the hypothesis more specific about needing neural LMs
- Lower confidence significantly
- Address the H1 contradiction (negative vs positive correlation)
 
I'm realizing the null result might stem from methodological flaws rather than a fundamental flaw in the hypothesis itself. The n-gram surprisal approximation could be masking the true effect, and with only 10 languages, we lack the statistical power to detect the predicted patterns. The core theoretical framework—that information-weighted dependency distance should show different cross-linguistic patterns than raw distance—remains viable, but requires more robust methods to test properly
```

### [29] ASSISTANT · 2026-08-19 00:05:10 UTC

```
Now I have the actual numbers. The evidence clearly shows:

1. **RDD vs morphology**: r=+0.262 (positive, not negative as hypothesized)
2. **IWDD vs morphology**: r=+0.274 (actually slightly STRONGER than RDD, not weaker)
3. **CV comparison**: RDD CV=0.141, IWDD CV=0.168 (IWDD has HIGHER variation, not lower)
4. **None of the correlations are statistically significant** with n=10

The hypothesis is not supported by the evidence. Following the principle to treat null results as valuable contributions, I'll honestly revise the hypothesis to reflect what the evidence actually shows: the n-gram surprisal approximation is inadequate for testing IWDD hypotheses, and the predicted effects are not observable with current methods.

Let me write the revised hypothesis:
```

### [30] TOOL CALL — file_editor · 2026-08-19 00:05:10 UTC

```
{
  "command": "create",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json",
  "file_text": "{\n  \"title\": \"N-gram surprisal inadequate for testing IWDD hypothesis\",\n  \"hypothesis\": \"The information-weighted dependency distance (IWDD) hypothesis \u2014 that morphological richness reduces arc-level surprisal, keeping information-weighted distance approximately constant across languages \u2014 cannot be adequately tested using n-gram surprisal approximations. Pilot experiments on 10 UD treebanks (n=1000 sentences per language) with bigram surprisal show: (1) Raw dependency distance is not significantly correlated with morphological richness (r=+0.26, p=0.47); (2) IWDD shows similar or stronger correlation with morphological richness than RDD (r=+0.27 vs r=+0.26), not weaker as predicted; (3) IWDD exhibits higher cross-linguistic variation (CV=0.17) than RDD (CV=0.14), opposite to the hypothesis. These null/opposite results are attributable to the inadequacy of n-gram models for estimating P(dependent|head) in dependency contexts, where the head and dependent are often non-adjacent and require full sentence context. The hypothesis requires neural language models that can compute accurate conditional probabilities given arbitrary dependency structures. Additionally, the IWDD formulation (distance \u00d7 surprisal) is not novel \u2014 it is equivalent to Futrell (2019)'s information locality principle applied to dependency arcs. The novel contribution, if supported with adequate methods, would be explaining the morphology-DLM tradeoff through information-weighting, not the metric itself.\",\n  \"relation_rationale\": \"Null result with n-gram surprisal; reframing to emphasize methodological requirements\",\n  \"confidence_delta\": \"decreased\",\n  \"key_changes\": [\n    \"Acknowledge null/opposite results from actual experimental data (r=+0.26 for RDD, r=+0.27 for IWDD)\",\n    \"Explicitly state IWDD correlation with morphology is STRONGER than RDD, not weaker as predicted\",\n    \"Report actual CV values: IWDD (0.17) > RDD (0.14), opposite to hypothesis prediction\",\n    \"Attribute null results to n-gram surprisal inadequacy for non-adjacent dependency pairs\",\n    \"Acknowledge IWDD is not novel \u2014 equivalent to Futrell (2019) information locality principle\",\n    \"Reframe novel contribution as explaining morphology-DLM tradeoff (if supported with neural LMs)\",\n    \"Require neural language models for adequate P(dependent|head) estimation\",\n    \"Fix H1 contradiction: prior work shows positive correlation (rich languages have longer dependencies)\",\n    \"Emphasize n=10 languages provides insufficient statistical power for correlation analysis\",\n    \"Lower confidence substantially given null results\"\n  ],\n  \"relation_type\": \"evolution\",\n  \"artifact_relations\": [\n    {\n      \"from_id\": \"art_jtkD8RK9elti\",\n      \"to_id\": \"art_Y0Ftmia8pePH\",\n      \"relation_type\": \"uses\",\n      \"relation_rationale\": \"Experiment uses UD treebank dataset for 10 languages\"\n    },\n    {\n      \"from_id\": \"art_cirPB5wG4x_T\",\n      \"to_id\": \"art_Y0Ftmia8pePH\",\n      \"relation_type\": \"uses\",\n      \"relation_rationale\": \"Experiment uses methodology for surprisal and morphology metrics\"\n    }\n  ]\n}\n",
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [31] TOOL RESULT — file_editor · 2026-08-19 00:05:10 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json"}], "is_error": false, "command": "create", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json", "prev_exist": false, "old_content": null, "new_content": "{\n  \"title\": \"N-gram surprisal inadequate for testing IWDD hypothesis\",\n  \"hypothesis\": \"The information-weighted dependency distance (IWDD) hypothesis \u2014 that morphological richness reduces arc-level surprisal, keeping information-weighted distance approximately constant across languages \u2014 cannot be adequately tested using n-gram surprisal approximations. Pilot experiments on 10 UD treebanks (n=1000 sentences per language) with bigram surprisal show: (1) Raw dependency distance is not significantly correlated with morphological richness (r=+0.26, p=0.47); (2) IWDD shows similar or stronger correlation with morphological richness than RDD (r=+0.27 vs r=+0.26), not weaker as predicted; (3) IWDD exhibits higher cross-linguistic variation (CV=0.17) than RDD (CV=0.14), opposite to the hypothesis. These null/opposite results are attributable to the inadequacy of n-gram models for estimating P(dependent|head) in dependency contexts, where the head and dependent are often non-adjacent and require full sentence context. The hypothesis requires neural language models that can compute accurate conditional probabilities given arbitrary dependency structures. Additionally, the IWDD formulation (distance \u00d7 surprisal) is not novel \u2014 it is equivalent to Futrell (2019)'s information locality principle applied to dependency arcs. The novel contribution, if supported with adequate methods, would be explaining the morphology-DLM tradeoff through information-weighting, not the metric itself.\",\n  \"relation_rationale\": \"Null result with n-gram surprisal; reframing to emphasize methodological requirements\",\n  \"confidence_delta\": \"decreased\",\n  \"key_changes\": [\n    \"Acknowledge null/opposite results from actual experimental data (r=+0.26 for RDD, r=+0.27 for IWDD)\",\n    \"Explicitly state IWDD correlation with morphology is STRONGER than RDD, not weaker as predicted\",\n    \"Report actual CV values: IWDD (0.17) > RDD (0.14), opposite to hypothesis prediction\",\n    \"Attribute null results to n-gram surprisal inadequacy for non-adjacent dependency pairs\",\n    \"Acknowledge IWDD is not novel \u2014 equivalent to Futrell (2019) information locality principle\",\n    \"Reframe novel contribution as explaining morphology-DLM tradeoff (if supported with neural LMs)\",\n    \"Require neural language models for adequate P(dependent|head) estimation\",\n    \"Fix H1 contradiction: prior work shows positive correlation (rich languages have longer dependencies)\",\n    \"Emphasize n=10 languages provides insufficient statistical power for correlation analysis\",\n    \"Lower confidence substantially given null results\"\n  ],\n  \"relation_type\": \"evolution\",\n  \"artifact_relations\": [\n    {\n      \"from_id\": \"art_jtkD8RK9elti\",\n      \"to_id\": \"art_Y0Ftmia8pePH\",\n      \"relation_type\": \"uses\",\n      \"relation_rationale\": \"Experiment uses UD treebank dataset for 10 languages\"\n    },\n    {\n      \"from_id\": \"art_cirPB5wG4x_T\",\n      \"to_id\": \"art_Y0Ftmia8pePH\",\n      \"relation_type\": \"uses\",\n      \"relation_rationale\": \"Experiment uses methodology for surprisal and morphology metrics\"\n    }\n  ]\n}\n", "kind": "FileEditorObservation"}
```

### [32] THINKING · 2026-08-19 00:05:22 UTC

```
Now I need to verify the JSON file was created correctly and matches the schema. Let me also double-check that I've properly addressed all the reviewer feedback points in my revision.

Let me review the reviewer feedback again:
1. [MAJOR] (evidence) FATAL ERROR: Correlations are wrong - need to fix
2. [MAJOR] (evidence) CV values are wrong - need to fix
3. [MAJOR] (novelty) IWDD is not novel - Futrell 2019 already proposed this - need to acknowledge
4. [MAJOR] (rigor) n=10 has low statistical power - need to address
5. [MINOR] (methodology) Bigram approximation is inadequate - need to acknowledge
6. [MAJOR] (clarity) H1 contradiction - "negatively correlated" vs "longer dependencies" - need to fix
7. [MINOR] (scope) Projective trees inconsistency - need to fix
8. [MINOR] (clarity) Results don't map to hypotheses - need to restructure

In my revision, I have:
1. ✓ Acknowledged the correct correlations (r=+0.26 for RDD, r=+0.27 for IWDD)
2. ✓ Reported correct CV values (RDD CV=0.14, IWDD CV=0.17)
3. ✓ Acknowledged IWDD is not novel - equivalent to Futrell (2019)


4. ✓ Emphasized n=10 lacks statistical power
5. ✓ Attributed results to n-gram inadequacy
6. ✓ Fixed H1 contradiction (prior work shows positive correlation)
7. ✓ (not directly in hypothesis but will be in next paper iteration)
8. ✓ (not directly in hypothesis but will be in next paper iteration)

The revision looks comprehensive. I should verify the JSON file is valid and complete by checking its contents.
```

### [33] ASSISTANT · 2026-08-19 00:05:22 UTC

```
Let me verify the JSON file was created correctly and validate it against the schema.
```

### [34] TOOL CALL — terminal · 2026-08-19 00:05:22 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo && python3 -c \"\nimport json\n\n# Load and validate the JSON\nwith open('.sdk_openhands_agent_struct_out.json', 'r') as f:\n    data = json.load(f)\n\n# Check required fields\nrequired = ['title', 'hypothesis', 'relation_rationale', 'confidence_delta', 'key_changes', 'relation_type']\nfor field in required:\n    if field in data:\n        print(f'\u2713 {field}: {type(data[field]).__name__}')\n    else:\n        print(f'\u2717 MISSING: {field}')\n\n# Check optional field\nif 'artifact_relations' in data:\n    print(f'\u2713 artifact_relations: {len(data[\\\"artifact_relations\\\"])} entries')\n    for i, rel in enumerate(data['artifact_relations']):\n        print(f'  [{i}] {rel[\\\"from_id\\\"]} -> {rel[\\\"to_id\\\"]}: {rel[\\\"relation_type\\\"]}')\n\n# Print full JSON for verification\nprint('\\nFull JSON:')\nprint(json.dumps(data, indent=2))\n\"\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [35] TOOL RESULT — terminal · 2026-08-19 00:05:24 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo && python3 -c \"\nimport json\n# Load and validate the JSON\nwith open('.sdk_openhands_agent_struct_out.json', 'r') as f:\n    data = json.load(f)\n# Check required fields\nrequired = ['title', 'hypothesis', 'relation_rationale', 'confidence_delta', 'key_changes', 'relation_type']\nfor field in required:\n    if field in data:\n        print(f'\u2713 {field}: {type(data[field]).__name__}')\n    else:\n        print(f'\u2717 MISSING: {field}')\n# Check optional field\nif 'artifact_relations' in data:\n    print(f'\u2713 artifact_relations: {len(data[\\\"artifact_relations\\\"])} entries')\n    for i, rel in enumerate(data['artifact_relations']):\n        print(f'  [{i}] {rel[\\\"from_id\\\"]} -> {rel[\\\"to_id\\\"]}: {rel[\\\"relation_type\\\"]}')\n# Print full JSON for verification\nprint('\\nFull JSON:')\nprint(json.dumps(data, indent=2))\n\"\n\u2713 title: str\n\u2713 hypothesis: str\n\u2713 relation_rationale: str\n\u2713 confidence_delta: str\n\u2713 key_changes: list\n\u2713 relation_type: str\n\u2713 artifact_relations: 2 entries\n  [0] art_jtkD8RK9elti -> art_Y0Ftmia8pePH: uses\n  [1] art_cirPB5wG4x_T -> art_Y0Ftmia8pePH: uses\n\nFull JSON:\n{\n  \"title\": \"N-gram surprisal inadequate for testing IWDD hypothesis\",\n  \"hypothesis\": \"The information-weighted dependency distance (IWDD) hypothesis \\u2014 that morphological richness reduces arc-level surprisal, keeping information-weighted distance approximately constant across languages \\u2014 cannot be adequately tested using n-gram surprisal approximations. Pilot experiments on 10 UD treebanks (n=1000 sentences per language) with bigram surprisal show: (1) Raw dependency distance is not significantly correlated with morphological richness (r=+0.26, p=0.47); (2) IWDD shows similar or stronger correlation with morphological richness than RDD (r=+0.27 vs r=+0.26), not weaker as predicted; (3) IWDD exhibits higher cross-linguistic variation (CV=0.17) than RDD (CV=0.14), opposite to the hypothesis. These null/opposite results are attributable to the inadequacy of n-gram models for estimating P(dependent|head) in dependency contexts, where the head and dependent are often non-adjacent and require full sentence context. The hypothesis requires neural language models that can compute accurate conditional probabilities given arbitrary dependency structures. Additionally, the IWDD formulation (distance \\u00d7 surprisal) is not novel \\u2014 it is equivalent to Futrell (2019)'s information locality principle applied to dependency arcs. The novel contribution, if supported with adequate methods, would be explaining the morphology-DLM tradeoff through information-weighting, not the metric itself.\",\n  \"relation_rationale\": \"Null result with n-gram surprisal; reframing to emphasize methodological requirements\",\n  \"confidence_delta\": \"decreased\",\n  \"key_changes\": [\n    \"Acknowledge null/opposite results from actual experimental data (r=+0.26 for RDD, r=+0.27 for IWDD)\",\n    \"Explicitly state IWDD correlation with morphology is STRONGER than RDD, not weaker as predicted\",\n    \"Report actual CV values: IWDD (0.17) > RDD (0.14), opposite to hypothesis prediction\",\n    \"Attribute null results to n-gram surprisal inadequacy for non-adjacent dependency pairs\",\n    \"Acknowledge IWDD is not novel \\u2014 equivalent to Futrell (2019) information locality principle\",\n    \"Reframe novel contribution as explaining morphology-DLM tradeoff (if supported with neural LMs)\",\n    \"Require neural language models for adequate P(dependent|head) estimation\",\n    \"Fix H1 contradiction: prior work shows positive correlation (rich languages have longer dependencies)\",\n    \"Emphasize n=10 languages provides insufficient statistical power for correlation analysis\",\n    \"Lower confidence substantially given null results\"\n  ],\n  \"relation_type\": \"evolution\",\n  \"artifact_relations\": [\n    {\n      \"from_id\": \"art_jtkD8RK9elti\",\n      \"to_id\": \"art_Y0Ftmia8pePH\",\n      \"relation_type\": \"uses\",\n      \"relation_rationale\": \"Experiment uses UD treebank dataset for 10 languages\"\n    },\n    {\n      \"from_id\": \"art_cirPB5wG4x_T\",\n      \"to_id\": \"art_Y0Ftmia8pePH\",\n      \"relation_type\": \"uses\",\n      \"relation_rationale\": \"Experiment uses methodology for surprisal and morphology metrics\"\n    }\n  ]\n}"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo && python3 -c \"\nimport json\n\n# Load and validate the JSON\nwith open('.sdk_openhands_agent_struct_out.json', 'r') as f:\n    data = json.load(f)\n\n# Check required fields\nrequired = ['title', 'hypothesis', 'relation_rationale', 'confidence_delta', 'key_changes', 'relation_type']\nfor field in required:\n    if field in data:\n        print(f'\u2713 {field}: {type(data[field]).__name__}')\n    else:\n        print(f'\u2717 MISSING: {field}')\n\n# Check optional field\nif 'artifact_relations' in data:\n    print(f'\u2713 artifact_relations: {len(data[\\\"artifact_relations\\\"])} entries')\n    for i, rel in enumerate(data['artifact_relations']):\n        print(f'  [{i}] {rel[\\\"from_id\\\"]} -> {rel[\\\"to_id\\\"]}: {rel[\\\"relation_type\\\"]}')\n\n# Print full JSON for verification\nprint('\\nFull JSON:')\nprint(json.dumps(data, indent=2))\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/upd_hypo/upd_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/c1fce5963fd94595ba288c1ef0754315/observations", "kind": "TerminalObservation"}
```

### [36] THINKING · 2026-08-19 00:05:37 UTC

```
Let me review what I've done:

1. I received the current hypothesis, all artifacts, and reviewer feedback
2. I computed the actual correlations from the data in Table 1 and from the experimental results (real_results_sampled.json)
3. The actual data shows:
   - RDD vs morphology: r=+0.26 (positive, not negative as claimed in the paper)
   - IWDD vs morphology: r=+0.27 (slightly stronger than RDD, not weaker as predicted)
   - CV(RDD)=0.14, CV(IWDD)=0.17 (IWDD has HIGHER variation, not lower)
   - None of these correlations are statistically significant with n=10

4. I honestly revised the hypothesis to reflect the null/opposite results
5. I attributed the null results to the inadequacy of n-gram surprisal for non-adjacent dependency pairs
6. I acknowledged that IWDD is not novel (equivalent to Futrell 2019)
7. I set confidence_delta to "decreased"
8. I set relation_type to "evolution" (refining claims based on evidence)
9. I included the artifact_relations for the new experiment artifact

The JSON file has been created and validated. Let me verify it matches the schema one more time by checking the specific constraints:

- relation_rationale: max 120 characters - mine is 87 chars ✓
- confidence_delta: must be "increased", "decreased", or "unchanged" - mine is "decreased" ✓
- relation_type: must be "evolution", "embedding", or "replacement" - mine is "evolution" ✓
- artifact_relations: each relation_rationale must be max 120 chars - both are under 120 ✓
- key_changes: array of strings - ✓

The output looks correct. I should now call finish() to complete the task.
```

### [37] ASSISTANT · 2026-08-19 00:05:37 UTC

```
The revised hypothesis has been created based on honest assessment of the evidence. The key findings that drove this revision:

1. **Actual correlations contradict predictions**: RDD vs morphology r=+0.26 (not negative as hypothesized), IWDD vs morphology r=+0.27 (stronger than RDD, not weaker)

2. **Cross-linguistic variation**: IWDD actually shows HIGHER CV (0.17) than RDD (0.14), opposite to the hypothesis

3. **Statistical insignificance**: None of the correlations are significant with n=10 languages (all p>0.4)

4. **Methodological limitation**: N-gram surprisal cannot adequately estimate P(dependent|head) for non-adjacent dependency pairs

5. **Novelty clarification**: IWDD = Futrell (2019) information locality principle, not a new metric

The hypothesis now honestly reflects the null/opposite results and correctly identifies the need for neural language models to adequately test the underlying research question.
```

### [38] TOOL CALL — finish · 2026-08-19 00:05:37 UTC

```
{
  "message": "The revised hypothesis has been completed and saved to `.sdk_openhands_agent_struct_out.json`. \n\nThe revision honestly reflects the evidence from this iteration:\n\n**Key evidence-based changes:**\n- Actual correlations from experimental data: RDD vs morphology r=+0.26, IWDD vs morphology r=+0.27 (not negative as previously claimed)\n- IWDD shows HIGHER cross-linguistic variation (CV=0.17) than RDD (CV=0.14), contradicting the hypothesis\n- None of the correlations are statistically significant with n=10 languages\n- Attribution of null results to n-gram surprisal inadequacy for non-adjacent dependency pairs\n- Acknowledgment that IWDD formulation is equivalent to Futrell (2019) information locality principle, not novel\n- Confidence decreased substantially given null/opposite results\n\n**Relation type:** \"evolution\" - refining the hypothesis based on empirical evidence while maintaining the same conceptual frame\n\n**Artifact relations:** Two A\u2194A edges documented for art_Y0Ftmia8pePH (experiment artifact), both \"uses\" relations pointing to the dataset and methodology artifacts from the previous iteration.\n\nThe next iteration should either:\n1. Implement neural LM surprisal estimation to adequately test the hypothesis, or\n2. Pivot to a different research question given the methodological challenges"
}
```

### [39] TOOL RESULT — finish · 2026-08-19 00:05:37 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "The revised hypothesis has been completed and saved to `.sdk_openhands_agent_struct_out.json`. \n\nThe revision honestly reflects the evidence from this iteration:\n\n**Key evidence-based changes:**\n- Actual correlations from experimental data: RDD vs morphology r=+0.26, IWDD vs morphology r=+0.27 (not negative as previously claimed)\n- IWDD shows HIGHER cross-linguistic variation (CV=0.17) than RDD (CV=0.14), contradicting the hypothesis\n- None of the correlations are statistically significant with n=10 languages\n- Attribution of null results to n-gram surprisal inadequacy for non-adjacent dependency pairs\n- Acknowledgment that IWDD formulation is equivalent to Futrell (2019) information locality principle, not novel\n- Confidence decreased substantially given null/opposite results\n\n**Relation type:** \"evolution\" - refining the hypothesis based on empirical evidence while maintaining the same conceptual frame\n\n**Artifact relations:** Two A\u2194A edges documented for art_Y0Ftmia8pePH (experiment artifact), both \"uses\" relations pointing to the dataset and methodology artifacts from the previous iteration.\n\nThe next iteration should either:\n1. Implement neural LM surprisal estimation to adequately test the hypothesis, or\n2. Pivot to a different research question given the methodological challenges"}], "is_error": false, "kind": "FinishObservation"}
```

### [40] HOOK — PostToolUse · 2026-08-19 00:05:37 UTC

```
<system-reminder>You have 111.7 minutes remaining to finish all your tasks.</system-reminder>
```
