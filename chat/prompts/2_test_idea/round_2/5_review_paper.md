# review_paper — test_idea

> Phase: `invention_loop` · round 2 · `review_paper`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `review_paper` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-18 23:57:27 UTC

````
<role>
You are a very experienced and critical conference reviewer specialized in the domain of the work under review.
You have reviewed for top-tier venues in the relevant field. Your reviews are known for
being thorough, fair, and grounded in the actual state of the field.
</role>

<paper>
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
</paper>

<supplementary_materials>
The authors' code, data, and experimental artifacts. You may read these to verify
claims made in the paper — check if the code matches the described methodology,
if the results are reproducible, and if the data supports the conclusions.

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
</supplementary_materials>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for judging whether the paper's contribution is genuinely novel versus already-done or a known dead end in this field.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>

<previous_review>
Your review from the previous iteration. Check which critiques have been addressed
in the revised paper. Do NOT re-raise critiques that have been adequately fixed.
Only re-raise if the fix is insufficient.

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
</previous_review>

<task>
Review this paper as you would for a top-tier venue submission.

STEP 1 — READ THE PAPER: Read it carefully. Note claims, methodology, and results.

STEP 2 — CHECK THE CODE: Read the supplementary materials to verify the paper's claims.
Do the experiments match what's described? Are there discrepancies between code and paper?

STEP 3 — SEARCH THE LITERATURE: Ground your review in evidence.
- Search for the closest existing work — is this genuinely novel or incremental?
- Check if the proposed methodology has known failure modes
- What level of contribution gets accepted at top venues in this area?

STEP 4 — WRITE YOUR REVIEW:
For each critique:
1. Categorize: methodology, evidence, novelty, clarity, scope, or rigor
2. Rate severity: major (would cause rejection) or minor (polish)
3. Describe the issue clearly
4. Suggest a concrete action to address it

Focus on the most impactful issues. Provide your review via structured output.
</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/review_paper/review_paper/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "Critique": {
      "description": "A single actionable critique from the reviewer.",
      "properties": {
        "category": {
          "description": "Category: 'methodology', 'evidence', 'novelty', 'clarity', 'scope', or 'rigor'",
          "title": "Category",
          "type": "string"
        },
        "severity": {
          "description": "Severity: 'major' or 'minor'",
          "title": "Severity",
          "type": "string"
        },
        "description": {
          "description": "Clear description of the issue",
          "title": "Description",
          "type": "string"
        },
        "suggested_action": {
          "description": "Concrete suggestion for how to address this critique",
          "title": "Suggested Action",
          "type": "string"
        }
      },
      "required": [
        "category",
        "severity",
        "description",
        "suggested_action"
      ],
      "title": "Critique",
      "type": "object"
    },
    "DimensionScore": {
      "description": "Score for a single review dimension with improvement suggestions.",
      "properties": {
        "dimension": {
          "description": "Dimension name: 'soundness', 'presentation', or 'contribution'",
          "title": "Dimension",
          "type": "string"
        },
        "score": {
          "description": "Score from 1 (poor) to 4 (excellent)",
          "title": "Score",
          "type": "integer"
        },
        "justification": {
          "description": "Brief justification for this score",
          "title": "Justification",
          "type": "string"
        },
        "improvements": {
          "description": "Specific improvements to raise the score (what + how + why)",
          "items": {
            "type": "string"
          },
          "title": "Improvements",
          "type": "array"
        }
      },
      "required": [
        "dimension",
        "score",
        "justification"
      ],
      "title": "DimensionScore",
      "type": "object"
    }
  },
  "description": "Adversarial review of the paper draft.\n\nID format: review_it{iteration}__{model}",
  "properties": {
    "overall_assessment": {
      "description": "Overall assessment of the paper's quality and readiness",
      "title": "Overall Assessment",
      "type": "string"
    },
    "strengths": {
      "description": "Key strengths of the paper",
      "items": {
        "type": "string"
      },
      "title": "Strengths",
      "type": "array"
    },
    "dimension_scores": {
      "description": "Scores (1-4) for: soundness, presentation, contribution",
      "items": {
        "$ref": "#/$defs/DimensionScore"
      },
      "title": "Dimension Scores",
      "type": "array"
    },
    "critiques": {
      "description": "Actionable critiques \u2014 specific issues with concrete suggestions",
      "items": {
        "$ref": "#/$defs/Critique"
      },
      "title": "Critiques",
      "type": "array"
    },
    "score": {
      "description": "Overall quality score from 1 (very strong reject) to 10 (award quality)",
      "title": "Score",
      "type": "integer"
    },
    "confidence": {
      "default": 3,
      "description": "Confidence in assessment from 1 (educated guess) to 5 (absolutely certain)",
      "title": "Confidence",
      "type": "integer"
    }
  },
  "required": [
    "overall_assessment",
    "strengths",
    "critiques",
    "score"
  ],
  "title": "ReviewerFeedback",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/review_paper/review_paper/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-18 23:57:27 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [3] SKILL-INPUT — aii-web-tools · 2026-08-18 23:58:46 UTC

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
