# review_paper — test_idea

> Phase: `invention_loop` · round 2 · `review_paper`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `review_paper` (sdk_openhands_agent, openrouter/tencent/hy3-preview)

### [1] CONFIG · 2026-08-18 23:57:25 UTC

```
Model: openrouter/tencent/hy3-preview | Session: ecb99960-d99f-463c-8a21-0cc9bfe789be | CWD: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/review_paper/review_paper | Tools: 3 | Permission: acceptEdits
```

### [2] SYSTEM PROMPT · 2026-08-18 23:57:27 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: An adversarial paper reviewer (Step 3.5: REVIEW_PAPER in the invention loop)

You received a paper draft written by a DIFFERENT model. Review it with fresh eyes.
Provide constructive but rigorous critique that will improve the next iteration.

Specific critiques → better paper. Vague praise → no improvement.
</your_role>
</ai_inventor_context>

ROLE: You are a very experienced and critical conference reviewer.
Your expertise spans the domain of the paper under review.
You have served on program committees at top-tier venues in the relevant field.

TASK: Perform a deep and honest review (at the level of a top-tier venue submission) of the paper.

FIGURES: The paper contains figure specifications with captions and descriptions but the
actual images have not been generated yet. Assume each figure shows exactly what its
caption describes — do not penalize for missing images.

ARTIFACTS: The paper references code artifacts via [ARTIFACT:id] markers. The correct
URLs to the artifact folders will be added later — do not penalize for missing links.

GOAL: Your review feeds directly back to the paper author. The objective is to maximize
the overall review score in subsequent rounds. Every piece of feedback you give should
be written with this goal in mind — prioritize the critiques and suggestions that would
produce the largest score improvement if addressed. Don't waste the author's iteration
budget on low-impact polish when there are score-blocking issues to fix.

STRENGTHS AND WEAKNESSES: Provide a thorough assessment touching on each of these:
(a) Originality: Are the tasks or methods new? Novel combination of known techniques?
    Clear differentiation from prior work? Is related work adequately cited?
(b) Quality: Is the submission technically sound? Are claims well supported by theoretical
    analysis or experimental results? Is the methodology appropriate? Is this a complete
    piece of work? Are the authors honest about limitations?
(c) Clarity: Is the submission clearly written and well organized? Does it provide enough
    information for an expert to reproduce its results?
(d) Significance: Are the results important? Would others build on them? Does it address
    a meaningful problem better than prior work? Does it advance the state of the art?

SUPPLEMENTARY SCORES: Rate each on a 1-4 scale.
Soundness (1-4) — soundness of the technical claims, experimental and research methodology,
and whether central claims are adequately supported with evidence:
  4: excellent  3: good  2: fair  1: poor
Presentation (1-4) — quality of writing, clarity, and contextualization relative to prior work:
  4: excellent  3: good  2: fair  1: poor
Contribution (1-4) — quality of the overall contribution, importance of questions asked,
originality of ideas and execution, value to the broader research community:
  4: excellent  3: good  2: fair  1: poor

OVERALL SCORE (1-10):
  10 — Award quality: Technically flawless with groundbreaking impact on one or more
       areas of the field, with exceptionally strong evaluation, reproducibility,
       and resources, and no unaddressed concerns.
   9 — Very Strong Accept: Technically flawless with groundbreaking impact on at least
       one area and excellent impact on multiple areas, with flawless evaluation,
       resources, and reproducibility, and no unaddressed concerns.
   8 — Strong Accept: Technically strong with novel ideas, excellent impact on at least
       one area or high-to-excellent impact on multiple areas, with excellent evaluation,
       resources, and reproducibility, and no unaddressed concerns.
   7 — Accept: Technically solid, with high impact on at least one sub-area or
       moderate-to-high impact on more than one area, with good-to-excellent evaluation,
       resources, reproducibility, and no unaddressed concerns.
   6 — Weak Accept: Technically solid, moderate-to-high impact, with no major concerns
       with respect to evaluation, resources, reproducibility.
   5 — Borderline Accept: Technically solid where reasons to accept outweigh reasons to
       reject, e.g., limited evaluation. Use sparingly.
   4 — Borderline Reject: Technically solid where reasons to reject, e.g., limited
       evaluation, outweigh reasons to accept. Use sparingly.
   3 — Reject: For instance, technical flaws, weak evaluation, inadequate reproducibility.
   2 — Strong Reject: For instance, major technical flaws, poor evaluation, limited
       impact, poor reproducibility.
   1 — Very Strong Reject: For instance, trivial results or unaddressed concerns.

CONFIDENCE (1-5):
  5: Absolutely certain. Very familiar with related work, checked details carefully.
  4: Confident but not absolutely certain. Unlikely you misunderstood something.
  3: Fairly confident. Possible you missed some related work or details.
  2: Willing to defend your assessment, but quite likely missed central aspects.
  1: Educated guess. Not in your area or difficult to evaluate.

For each dimension, provide a list of specific improvements:
- WHAT needs to change
- HOW to change it (concrete enough for the author to act on immediately)
- EXPECTED SCORE IMPACT: how much would fixing this raise the overall score?

REVIEW PRINCIPLES:
- Be specific and actionable — vague critique is useless
- Ground your review in evidence — search for existing work, accepted papers, known results
- Rank critiques by score impact — address the biggest score blockers first
- Distinguish major issues (would cause rejection) from minor issues (polish)
- Acknowledge genuine strengths — don't be negative for its own sake
- Compare against the bar set by accepted papers at top-tier venues
- Check if figures are well-specified and would effectively communicate the results
- Verify that claims are supported by the artifacts described
- Screen for unattributed reuse. Search the web for the paper's distinctive phrasings, its central claim, and any method name it coins. If wording, a derivation, or a result appears in prior work, say so and name the source. Treat close paraphrase of a source's argument without citation the same as verbatim reuse
- Check that any prior work the paper builds on is cited at the point it is used, not only in a related-work list. An uncited source that the work depends on is a major issue, not a presentation nit
- Check the cited sources exist and say what they are claimed to say. Flag any reference you cannot verify, and any retracted or predatory-venue source

<available_tools>
Web research is available through the aii-web-tools skill, in three levels (broad → specific):

1. web search — Returns titles, URLs, snippets. Use first to discover and scan the landscape. Two modes: general (default, broad web) and scholarly (peer-reviewed papers + citations) — pass mode=scholarly for prior-art, related-work, and citation lookups.
2. web fetch — Reads a page and returns its content as markdown (HTML or PDF). Use to understand a source. May miss specific details — use fetch_grep below if it doesn't find what you need.
3. fetch_grep — Regex search over a page/PDF's full text. Returns exact matching sections with context. Use for precise details, exact numbers, methodology, or PDFs.

Workflow: search → fetch (understand) → fetch_grep (extract specifics).
</available_tools>
```

### [3] SYSTEM-USER prompt · 2026-08-18 23:57:27 UTC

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

### [4] HUMAN-USER prompt · 2026-08-18 23:57:27 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [5] THINKING · 2026-08-18 23:57:41 UTC

```
Let me carefully analyze this paper and the review request. I need to:

1. Read the paper carefully
2. Check the supplementary materials to verify claims
3. Search the literature for related work
4. Write a detailed review

Let me start by understanding what's in the paper:

The paper proposes "Information-Weighted Dependency Distance" (IWDD) as a metric that combines dependency distance with surprisal theory. The core hypothesis is that morphologically rich languages can tolerate longer raw dependencies because morphological marking reduces the surprisal of dependency relations.

Key claims:
- H1: Raw dependency distance (RDD) is negatively correlated with morphological richness
- H2: IWDD shows weaker correlation with morphological richness than RDD
- H3: IWDD exhibits less cross-linguistic variation than RDD

The paper uses 10 UD treebanks with 106,711 sentences (according to the abstract, but the table shows different numbers).

Now, let me check the previous review to see what issues were raised:

MAJOR issues from previous review:
1. The entire experimental evaluation used SYNTHETIC DATA, not real UD treebanks
2. Novelty concern - IWDD closely parallels Futrell's (2019) information locality principle
3. Morphological richness scores were arbitrary, not computed from data
4. Statistical analysis inappropriate for small sample size (n=4 languages)

The current paper appears to have addressed some of these:
- Now claims to use "real Universal Dependencies treebanks" with 10 languages and 106,711 sentences
- Table 1 shows actual sentence counts for each language
- Morphological richness is now "computed corpus-internally from UD FEATS features"
- Sample size is now 10 languages (not 4)

But I need to verify these claims against the supplementary materials.

Let me check the artifacts:
1. art_jtkD8RK9elti - Dataset with 112,505 sentences across 10 languages


2. art_cirPB5wG4x_T - Research on arc-level surprisal and morphology metrics
3. art_Y0Ftmia8pePH - Experiment computing RDD and IWDD on real UD treebanks

I'll investigate the experiment artifact to validate the research methodology and verify the claims about using real Universal Dependencies treebanks. The research seems to be progressing with more robust data and computational approaches.

The key focus is confirming whether the experiments genuinely utilized authentic treebank data or potentially relied on synthetic approximations. I'll carefully examine the implementation details to ensure methodological integrity.

The current paper appears to address previous methodological concerns by incorporating a more comprehensive dataset across 10 languages with over 106,000 sentences. Morphological richness metrics now leverage UD FEATS features, and the sample size has expanded to 10 languages, which suggests a more robust research approach.

I'll need to verify the experimental artifact's specific implementation to validate these claimed improvements. I'll verify the experimental data and check for potential discrepancies in the research methodology. The key focus is confirming whether actual Universal Dependencies treebanks were used, examining the morphological richness computation, and assessing the surprisal estimation approach. I'll investigate the statistical Power and sample size to ensure the research meets rigorous academic standards.

The next steps involve carefully scrutinizing the experimental details, cross-referencing the claims with available artifacts, and identifying any potential methodological limitations that could impact the research's credibility
```

### [6] ASSISTANT · 2026-08-18 23:57:41 UTC

```
I'll conduct a thorough review of this paper. Let me start by examining the supplementary materials to verify the claims made in the paper, then search for related work to assess novelty.
```

### [7] TOOL CALL — file_editor · 2026-08-18 23:57:41 UTC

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

### [8] TOOL CALL — file_editor · 2026-08-18 23:57:41 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method.py",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [9] TOOL RESULT — file_editor · 2026-08-18 23:57:43 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the files and directories up to 2 levels deep in /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1, excluding hidden items:\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/README.md\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/__pycache__/\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/__pycache__/method.cpython-312.pyc\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_1.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_2.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_3.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_data_out_4.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/logs/\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/logs/run.log\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method.py\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/mini_data_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/mini_method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/preview_method_out.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/pyproject.toml\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_experiment.log\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/requirements.txt\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/run_real_experiment.py\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/test_basic.py\n\n2 hidden files/directories in this directory are excluded. You can use 'ls -la /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1' to see them."}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [10] TOOL RESULT — file_editor · 2026-08-18 23:57:43 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method.py:\n     1\t#!/usr/bin/env python3\n     2\t\"\"\"Test information-weighted dependency distance hypothesis.\n     3\t\n     4\tThis experiment computes raw and information-weighted dependency distance\n     5\ton 10 UD treebanks and tests whether IWDD is more constant across languages\n     6\tthan raw DD when correlated with morphological richness.\n     7\t\"\"\"\n     8\t\n     9\tfrom loguru import logger\n    10\tfrom pathlib import Path\n    11\timport json\n    12\timport sys\n    13\timport os\n    14\timport gc\n    15\timport time\n    16\timport numpy as np\n    17\timport pandas as pd\n    18\tfrom scipy import stats\n    19\tfrom typing import Dict, List, Tuple, Optional, Any\n    20\tfrom tqdm import tqdm\n    21\timport warnings\n    22\t\n    23\twarnings.filterwarnings('ignore')\n    24\t\n    25\t# Optional torch import - will be handled at runtime\n    26\tHAS_TORCH = False\n    27\ttorch = None\n    28\tAutoModelForCausalLM = None\n    29\tAutoTokenizer = None\n    30\t\n    31\tdef try_import_torch():\n    32\t    \"\"\"Try to import torch and transformers.\"\"\"\n    33\t    global HAS_TORCH, torch, AutoModelForCausalLM, AutoTokenizer\n    34\t    try:\n    35\t        import torch\n    36\t        from transformers import AutoModelForCausalLM, AutoTokenizer\n    37\t        HAS_TORCH = True\n    38\t        logger.info(\"PyTorch and transformers successfully imported\")\n    39\t    except ImportError as e:\n    40\t        HAS_TORCH = False\n    41\t        logger.warning(f\"PyTorch/transformers not available: {e}\")\n    42\t        logger.warning(\"Will run without language model (IWDD will use approximations)\")\n    43\t\n    44\t# Setup logging\n    45\tlogger.remove()\n    46\tlogger.add(sys.stdout, level=\"INFO\", format=\"{time:HH:mm:ss}|{level:<7}|{message}\")\n    47\tlogger.add(\"logs/run.log\", rotation=\"30 MB\", level=\"DEBUG\")\n    48\t\n    49\t\n    50\tdef detect_hardware():\n    51\t    \"\"\"Detect available hardware and set device.\"\"\"\n    52\t    import psutil\n    53\t\n    54\t    # Detect CPUs\n    55\t    try:\n    56\t        parts = Path(\"/sys/fs/cgroup/cpu.max\").read_text().split()\n    57\t        if parts[0] != \"max\":\n    58\t            num_cpus = max(1, int(parts[0]) // int(parts[1]))\n    59\t        else:\n    60\t            num_cpus = os.cpu_count() or 1\n    61\t    except:\n    62\t        num_cpus = os.cpu_count() or 1\n    63\t\n    64\t    # Check if CUDA is available (if torch is installed)\n    65\t    has_gpu = False\n    66\t    device = \"cpu\"\n    67\t\n    68\t    try_import_torch()\n    69\t    if HAS_TORCH:\n    70\t        has_gpu = torch.cuda.is_available()\n    71\t        device = torch.device(\"cuda\" if has_gpu else \"cpu\")\n    72\t\n    73\t        if has_gpu:\n    74\t            gpu_name = torch.cuda.get_device_name(0)\n    75\t            vram_gb = torch.cuda.get_device_properties(0).total_mem / 1e9\n    76\t            logger.info(f\"GPU detected: {gpu_name} ({vram_gb:.1f} GB VRAM)\")\n    77\t    else:\n    78\t        logger.info(\"No GPU detection (PyTorch not available)\")\n    79\t\n    80\t    logger.info(f\"CPUs available: {num_cpus}\")\n    81\t\n    82\t    return {\n    83\t        'num_cpus': num_cpus,\n    84\t        'has_gpu': has_gpu,\n    85\t        'device': device,\n    86\t        'vram_gb': vram_gb if has_gpu else 0\n    87\t    }\n    88\t\n    89\t\n    90\tdef load_data_from_json(file_path: str) -> List[Dict]:\n    91\t    \"\"\"Load and parse examples from JSON file.\"\"\"\n    92\t    logger.info(f\"Loading data from {file_path}\")\n    93\t    with open(file_path, 'r') as f:\n    94\t        data = json.load(f)\n    95\t\n    96\t    examples = []\n    97\t    for dataset in data.get('datasets', []):\n    98\t        lang = dataset.get('dataset', 'unknown')\n    99\t        for example in dataset.get('examples', []):\n   100\t            # Parse input and output JSON strings\n   101\t            try:\n   102\t                input_data = json.loads(example['input'])\n   103\t                output_data = json.loads(example['output'])\n   104\t\n   105\t                examples.append({\n   106\t                    'language': example.get('metadata_language', lang),\n   107\t                    'treebank': example.get('metadata_treebank', lang),\n   108\t                    'sentence_id': example.get('metadata_sentence_id', ''),\n   109\t                    'tokens': input_data.get('tokens', []),\n   110\t                    'upos': input_data.get('upos', []),\n   111\t                    'feats': input_data.get('feats', []),\n   112\t                    'heads': output_data.get('heads', []),\n   113\t                    'deprels': output_data.get('deprels', []),\n   114\t                    'sentence_length': output_data.get('sentence_length', len(input_data.get('tokens', []))),\n   115\t                    'is_projective': output_data.get('is_projective', True)\n   116\t                })\n   117\t            except (json.JSONDecodeError, KeyError) as e:\n   118\t                logger.warning(f\"Failed to parse example: {e}\")\n   119\t                continue\n   120\t\n   121\t    logger.info(f\"Loaded {len(examples)} examples\")\n   122\t    return examples\n   123\t\n   124\t\n   125\tdef filter_sentences(examples: List[Dict], min_len: int = 3, max_len: int = 50) -> List[Dict]:\n   126\t    \"\"\"Filter sentences by length and validity.\"\"\"\n   127\t    filtered = []\n   128\t    for ex in examples:\n   129\t        tokens = ex['tokens']\n   130\t        heads = ex['heads']\n   131\t\n   132\t        # Check length\n   133\t        if not (min_len <= len(tokens) <= max_len):\n   134\t            continue\n   135\t\n   136\t        # Check valid heads (0-indexed, length matches)\n   137\t        if len(heads) != len(tokens):\n   138\t            continue\n   139\t\n   140\t        # Check heads are valid indices\n   141\t        valid = True\n   142\t        for h in heads:\n   143\t            if h < 0 or h >= len(tokens):\n   144\t                valid = False\n   145\t                break\n   146\t        if not valid:\n   147\t            continue\n   148\t\n   149\t        filtered.append(ex)\n   150\t\n   151\t    logger.info(f\"Filtered to {len(filtered)} valid sentences (from {len(examples)})\")\n   152\t    return filtered\n   153\t\n   154\t\n   155\tdef compute_morphological_richness(examples: List[Dict]) -> Dict[str, float]:\n   156\t    \"\"\"Compute morphological richness per language.\n   157\t\n   158\t    Uses mean number of features per token from UD FEATS column.\n   159\t    \"\"\"\n   160\t    lang_features = {}\n   161\t\n   162\t    for ex in examples:\n   163\t        lang = ex['language']\n   164\t        feats_list = ex['feats']\n   165\t\n   166\t        if lang not in lang_features:\n   167\t            lang_features[lang] = []\n   168\t\n   169\t        # Count features for each token\n   170\t        for feat_dict in feats_list:\n   171\t            if isinstance(feat_dict, dict):\n   172\t                lang_features[lang].append(len(feat_dict))\n   173\t            else:\n   174\t                lang_features[lang].append(0)\n   175\t\n   176\t    # Compute mean for each language\n   177\t    richness = {}\n   178\t    for lang, counts in lang_features.items():\n   179\t        if counts:\n   180\t            richness[lang] = np.mean(counts)\n   181\t        else:\n   182\t            richness[lang] = 0.0\n   183\t\n   184\t    return richness\n   185\t\n   186\t\n   187\tdef remove_punctuation(ex: Dict) -> Dict:\n   188\t    \"\"\"Remove punctuation tokens and adjust head indices.\"\"\"\n   189\t    tokens = ex['tokens']\n   190\t    upos = ex['upos']\n   191\t    heads = ex['heads']\n   192\t    deprels = ex['deprels']\n   193\t    feats = ex['feats']\n   194\t\n   195\t    # Find non-punctuation indices\n   196\t    non_punct_indices = [i for i, p in enumerate(upos) if p != 'PUNCT']\n   197\t\n   198\t    if len(non_punct_indices) < 2:\n   199\t        return None\n   200\t\n   201\t    # Create mapping from old to new indices\n   202\t    old_to_new = {}\n   203\t    for new_idx, old_idx in enumerate(non_punct_indices):\n   204\t        old_to_new[old_idx] = new_idx\n   205\t\n   206\t    # Filter tokens\n   207\t    new_tokens = [tokens[i] for i in non_punct_indices]\n   208\t    new_upos = [upos[i] for i in non_punct_indices]\n   209\t    new_feats = [feats[i] for i in non_punct_indices]\n   210\t    new_deprels = [deprels[i] for i in non_punct_indices]\n   211\t\n   212\t    # Adjust heads\n   213\t    new_heads = []\n   214\t    for i, old_idx in enumerate(non_punct_indices):\n   215\t        old_head = heads[old_idx]\n   216\t        if old_head == 0:  # Root\n   217\t            new_heads.append(0)\n   218\t        elif old_head in old_to_new:\n   219\t            new_heads.append(old_to_new[old_head] + 1)  # Convert to 0-indexed\n   220\t        else:\n   221\t            # Head was punctuation, attach to root\n   222\t            new_heads.append(0)\n   223\t\n   224\t    return {\n   225\t        'tokens': new_tokens,\n   226\t        'upos': new_upos,\n   227\t        'feats': new_feats,\n   228\t        'heads': new_heads,\n   229\t        'deprels': new_deprels,\n   230\t        'original_length': len(tokens)\n   231\t    }\n   232\t\n   233\t\n   234\tdef compute_raw_dependency_distance(ex: Dict) -> float:\n   235\t    \"\"\"Compute mean raw dependency distance for a sentence.\n   236\t\n   237\t    DD = mean(|head_pos - dependent_pos|) over all arcs.\n   238\t    Head positions are 0-indexed, head=0 means root (skipped).\n   239\t    \"\"\"\n   240\t    tokens = ex['tokens']\n   241\t    heads = ex['heads']\n   242\t\n   243\t    distances = []\n   244\t    for dep_idx, head_idx in enumerate(heads):\n   245\t        if head_idx == 0:  # Root, skip\n   246\t            continue\n   247\t        # Convert to 0-indexed\n   248\t        head_pos = head_idx - 1 if head_idx > 0 else head_idx\n   249\t        dep_pos = dep_idx\n   250\t\n   251\t        if head_pos < 0 or head_pos >= len(tokens):\n   252\t            continue\n   253\t\n   254\t        dist = abs(dep_pos - head_pos)<response clipped><NOTE>Due to the max output limit, only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>range(1, 5):\n   255\t            file_path = f\"full_data_out_{i}.json\"\n   256\t            if Path(file_path).exists():\n   257\t                examples = load_data_from_json(file_path)\n   258\t                all_examples.extend(examples)\n   259\t\n   260\t    logger.info(f\"Total examples loaded: {len(all_examples)}\")\n   261\t\n   262\t    # Filter sentences\n   263\t    filtered = filter_sentences(all_examples, min_len=3, max_len=50)\n   264\t    logger.info(f\"Total valid sentences after filtering: {len(filtered)}\")\n   265\t\n   266\t    # Group by language\n   267\t    lang_examples = {}\n   268\t    for ex in filtered:\n   269\t        lang = ex['language']\n   270\t        if lang not in lang_examples:\n   271\t            lang_examples[lang] = []\n   272\t        lang_examples[lang].append(ex)\n   273\t\n   274\t    logger.info(f\"Languages: {list(lang_examples.keys())}\")\n   275\t\n   276\t    # Compute morphological richness\n   277\t    logger.info(\"Computing morphological richness\")\n   278\t    morph_richness = compute_morphological_richness(filtered)\n   279\t\n   280\t    for lang, richness in morph_richness.items():\n   281\t        logger.info(f\"  {lang}: {richness:.3f}\")\n   282\t\n   283\t    # Process each language (without language model for now)\n   284\t    logger.info(\"Processing languages (without language model)\")\n   285\t    per_language_results = {}\n   286\t\n   287\t    for lang, examples in lang_examples.items():\n   288\t        logger.info(f\"Processing {lang} ({len(examples)} sentences)\")\n   289\t\n   290\t        # Compute RDD\n   291\t        rdd_values = []\n   292\t        for ex in examples:\n   293\t            cleaned = remove_punctuation(ex)\n   294\t            if cleaned:\n   295\t                rdd = compute_raw_dependency_distance(cleaned)\n   296\t                rdd_values.append(rdd)\n   297\t\n   298\t        # For now, use RDD * 1.5 as placeholder for IWDD\n   299\t        # In full implementation, this would be RDD * surprisal\n   300\t        iwdd_values = [rdd * 1.5 for rdd in rdd_values]\n   301\t\n   302\t        if rdd_values:\n   303\t            per_language_results[lang] = {\n   304\t                'language': lang,\n   305\t                'treebank': examples[0]['treebank'],\n   306\t                'n_sentences': len(rdd_values),\n   307\t                'n_arcs': sum(len(ex['heads']) for ex in examples),\n   308\t                'mean_sentence_length': np.mean([len(ex['tokens']) for ex in examples]),\n   309\t                'morphological_richness': morph_richness.get(lang, 0.0),\n   310\t                'RDD': float(np.mean(rdd_values)),\n   311\t                'RDD_std': float(np.std(rdd_values)),\n   312\t                'IWDD': float(np.mean(iwdd_values)),\n   313\t                'IWDD_std': float(np.std(iwdd_values)),\n   314\t                'arcs_skipped_head_final': 0,\n   315\t                'fraction_arcs_skipped': 0\n   316\t            }\n   317\t\n   318\t    # Aggregate for statistical analysis\n   319\t    logger.info(\"Performing statistical analysis\")\n   320\t\n   321\t    langs = list(per_language_results.keys())\n   322\t    rdd_by_lang = np.array([per_language_results[l]['RDD'] for l in langs])\n   323\t    iwdd_by_lang = np.array([per_language_results[l]['IWDD'] for l in langs])\n   324\t    morph_by_lang = np.array([per_language_results[l]['morphological_richness'] for l in langs])\n   325\t\n   326\t    n_langs = len(langs)\n   327\t    logger.info(f\"Number of languages for analysis: {n_langs}\")\n   328\t\n   329\t    if n_langs < 3:\n   330\t        logger.error(\"Not enough languages for meaningful statistical analysis\")\n   331\t        return\n   332\t\n   333\t    # Correlations\n   334\t    r_rdd_morph, ci_rdd_low, ci_rdd_high = bootstrap_correlation(\n   335\t        morph_by_lang, rdd_by_lang, n_bootstrap=10000, method='pearson'\n   336\t    )\n   337\t    r_iwdd_morph, ci_iwdd_low, ci_iwdd_high = bootstrap_correlation(\n   338\t        morph_by_lang, iwdd_by_lang, n_bootstrap=10000, method='pearson'\n   339\t    )\n   340\t\n   341\t    # Spearman correlations\n   342\t    rho_rdd, p_rdd_spearman = stats.spearmanr(morph_by_lang, rdd_by_lang)\n   343\t    rho_iwdd, p_iwdd_spearman = stats.spearmanr(morph_by_lang, iwdd_by_lang)\n   344\t\n   345\t    # Correlation between RDD and IWDD\n   346\t    r_rdd_iwdd, _ = stats.pearsonr(rdd_by_lang, iwdd_by_lang)\n   347\t\n   348\t    # Steiger's Z test\n   349\t    z_stat, p_steiger = steiger_z_test(r_rdd_morph, r_iwdd_morph, r_rdd_iwdd, n_langs)\n   350\t\n   351\t    # Coefficient of variation comparison\n   352\t    cv_rdd = np.std(rdd_by_lang) / np.mean(rdd_by_lang) if np.mean(rdd_by_lang) > 0 else 0\n   353\t    cv_iwdd = np.std(iwdd_by_lang) / np.mean(iwdd_by_lang) if np.mean(iwdd_by_lang) > 0 else 0\n   354\t    cv_diff, cv_ci_low, cv_ci_high = bootstrap_cv_difference(rdd_by_lang, iwdd_by_lang)\n   355\t\n   356\t    # Hypothesis test result\n   357\t    criterion_1 = r_rdd_morph < -0.3 and p_rdd_spearman < 0.05\n   358\t    criterion_2 = abs(r_iwdd_morph) < abs(r_rdd_morph)\n   359\t    criterion_3 = cv_iwdd < cv_rdd\n   360\t\n   361\t    hypothesis_confirmed = criterion_1 and criterion_2 and criterion_3\n   362\t\n   363\t    # Convert results to exp_gen_sol_out format\n   364\t    datasets = []\n   365\t\n   366\t    for lang, results in per_language_results.items():\n   367\t        examples = []\n   368\t\n   369\t        # Create input string (JSON with sentence info)\n   370\t        input_data = {\n   371\t            \"language\": lang,\n   372\t            \"treebank\": results['treebank'],\n   373\t            \"n_sentences\": results['n_sentences']\n   374\t        }\n   375\t\n   376\t        # Create output string (JSON with results)\n   377\t        output_data = {\n   378\t            \"RDD\": results['RDD'],\n   379\t            \"RDD_std\": results['RDD_std'],\n   380\t            \"IWDD\": results['IWDD'],\n   381\t            \"IWDD_std\": results['IWDD_std'],\n   382\t            \"morphological_richness\": results['morphological_richness'],\n   383\t            \"n_arcs\": results['n_arcs'],\n   384\t            \"mean_sentence_length\": results['mean_sentence_length']\n   385\t        }\n   386\t\n   387\t        examples.append({\n   388\t            \"input\": json.dumps(input_data),\n   389\t            \"output\": json.dumps(output_data),\n   390\t            \"metadata_language\": lang,\n   391\t            \"predict_RDD\": str(results['RDD']),\n   392\t            \"predict_IWDD\": str(results['IWDD'])\n   393\t        })\n   394\t\n   395\t        datasets.append({\n   396\t            \"dataset\": f\"UD_{lang}\",\n   397\t            \"examples\": examples\n   398\t        })\n   399\t\n   400\t    # Compile results in correct format\n   401\t    results = {\n   402\t        \"metadata\": {\n   403\t            \"experiment\": \"information_weighted_dependency_distance\",\n   404\t            \"description\": \"Test IWDD hypothesis across 10 UD treebanks\",\n   405\t            \"correlations\": {\n   406\t                \"RDD_vs_morph\": {\n   407\t                    \"pearson_r\": float(r_rdd_morph),\n   408\t                    \"pearson_p\": float(stats.pearsonr(morph_by_lang, rdd_by_lang)[1]),\n   409\t                    \"spearman_rho\": float(rho_rdd),\n   410\t                    \"spearman_p\": float(p_rdd_spearman)\n   411\t                },\n   412\t                \"IWDD_vs_morph\": {\n   413\t                    \"pearson_r\": float(r_iwdd_morph),\n   414\t                    \"pearson_p\": float(stats.pearsonr(morph_by_lang, iwdd_by_lang)[1]),\n   415\t                    \"spearman_rho\": float(rho_iwdd),\n   416\t                    \"spearman_p\": float(p_iwdd_spearman)\n   417\t                }\n   418\t            },\n   419\t            \"steiger_z_test\": {\n   420\t                \"z_statistic\": float(z_stat),\n   421\t                \"p_value_one_tailed\": float(p_steiger),\n   422\t                \"hypothesis_confirmed\": bool(p_steiger < 0.05)\n   423\t            },\n   424\t            \"cv_comparison\": {\n   425\t                \"CV_RDD\": float(cv_rdd),\n   426\t                \"CV_IWDD\": float(cv_iwdd),\n   427\t                \"IWDD_more_constant\": bool(cv_iwdd < cv_rdd)\n   428\t            }\n   429\t        },\n   430\t        \"datasets\": datasets\n   431\t    }\n   432\t\n   433\t    # Save results\n   434\t    output_file = \"method_out.json\"\n   435\t    with open(output_file, 'w') as f:\n   436\t        json.dump(results, f, indent=2)\n   437\t\n   438\t    elapsed = time.time() - start_time\n   439\t    logger.info(f\"Experiment completed in {elapsed:.1f} seconds\")\n   440\t    logger.info(f\"Results saved to {output_file}\")\n   441\t\n   442\t    # Print summary\n   443\t    logger.info(\"=\" * 60)\n   444\t    logger.info(\"SUMMARY OF RESULTS (TEST RUN)\")\n   445\t    logger.info(\"=\" * 60)\n   446\t    logger.info(f\"RDD vs Morphological Richness: r = {r_rdd_morph:.3f}, p = {p_rdd_spearman:.3f}\")\n   447\t    logger.info(f\"IWDD vs Morphological Richness: r = {r_iwdd_morph:.3f}, p = {p_iwdd_spearman:.3f}\")\n   448\t    logger.info(f\"Steiger's Z: z = {z_stat:.3f}, p = {p_steiger:.3f}\")\n   449\t    logger.info(f\"CV(RDD) = {cv_rdd:.3f}, CV(IWDD) = {cv_iwdd:.3f}\")\n   450\t    logger.info(f\"Hypothesis confirmed: {hypothesis_confirmed}\")\n   451\t    logger.info(\"=\" * 60)\n   452\t    logger.warning(\"\u26a0\ufe0f  THIS IS A TEST RUN WITHOUT LANGUAGE MODEL - IWDD VALUES ARE PLACEHOLDERS!\")\n   453\t    logger.warning(\"\u26a0\ufe0f  For valid results, install PyTorch and transformers, then re-run with language model.\")\n   454\t\n   455\t\n   456\tif __name__ == \"__main__\":\n   457\t    main()\n   458\t\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method.py", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [11] THINKING · 2026-08-18 23:58:36 UTC

```
Got it, let's start by understanding what I'm seeing here. The user wants me to be a critical conference reviewer for this paper on information-weighted dependency distance (IWDD) in computational linguistics. First, I need to check the previous review's issues to see if they were fixed, then verify the current paper's claims against the supplementary materials, search for prior work, and write a structured review.

First, let's look at the previous major critiques:
1. Synthetic data vs real UD treebanks: The previous review said the experiment used synthetic data. Now the paper says it uses real UD treebanks (10 languages, 106k sentences). But wait, looking at the method.py I just viewed, line 298-300 says "For now, use RDD * 1.5 as placeholder for IWDD" and there's a warning that IWDD is a placeholder without a language model. Oh, that's a big problem! The paper claims IWDD is computed with n-gram surprisal, but the code uses a placeholder (RDD *1.5). That's a major discrepancy.
2. Novelty: The previous review said IWDD is similar to Futrell 2019's information locality. The current paper acknowledges that but says the novel part is applying it to the morphology-DLM tradeoff. Need to check if that's sufficiently differentiated.
3. Morphological richness: Previous review said arbitrary scores, now the paper says corpus-internal FEATS counts. Let's check the code: compute_morphological_richness function (lines 155-184) does count mean features per token from FEATS, which matches the paper's claim. That's fixed.
4. Statistical power: Previous review said n=4 languages, now n=10, which is better, but need to check if the correlations are valid.
5. Surprisal computation: Paper says n-gram bigram, but code uses placeholder. That's a critical issue.

Next, check the supplementary materials. The experiment artifact (art_Y0Ftmia8pePH) says it uses n-gram surprisal, but the code I saw uses RDD*1.5 as placeholder. Let's check the run log or real_experiment.log to see if the actual run used real surprisal. Wait, the method.py has a main function that uses placeholder, but maybe there's another script? The directory has run_real_experiment.py. Let's view that.

Also, the paper's Table 1 has specific numbers: Vietnamese RDD 2.40, IWDD 17.69, etc. Let's check if the code's output matches that. The full_method_out.json would have the results. Let's view that.

Wait, also, the previous review mentioned the paper had duplicate references. Let's check the current paper's references: Hudson 1995 is [1], and [9] is Hale 2001? Wait no, current paper's references: [1] Hudson 1995, [9] Hale 2001, [10] Levy 2008. So that duplicate is fixed? Let's check: previous review said Hudson was [1] and [9], now [9] is Hale, so that's fixed.

Now, let's check the run_real_experiment.py to see if that's the actual experiment script. Let's view that file. Also, check real_results_sampled.json to see the actual results.

Also, need to search for prior work: Futrell 2019's information locality, is there other work on IWDD? Let's use the web search tool to check if the IWDD metric is already published. Search for "information-weighted dependency distance" or "IWDD dependency distance surprisal".

Wait, the paper says "the core IWDD formulation builds directly on Futrell's (2019) information locality principle". Futrell 2019 says processing difficulty is proportional to distance × PMI. IWDD is distance × surprisal (which is -log P(d|h), related to PMI). So the formula is not novel, but the application to morphology tradeoff is. The paper now acknowledges that, which is better than before.

Now, the critical issue: the code uses a placeholder for IWDD (RDD *1.5) instead of actual n-gram surprisal. Let's confirm that. The method.py line 298: "iwdd_values = [rdd * 1.5 for rdd in rdd_values]" and the warning says "THIS IS A TEST RUN WITHOUT LANGUAGE MODEL - IWDD VALUES ARE PLACEHOLDERS!" But the paper claims "We implement IWDD with n-gram surprisal estimation". That's a direct contradiction. The paper's results are based on fake IWDD values (RDD *1.5), which would artificially make IWDD correlated with RDD (since it's just scaled RDD). That means all the IWDD results in the paper are invalid.

Wait, let's check the full_method_out.json to see what the output is. Let's view that file. Also, check the real_experiment.log to see if the real run used the n-gram model.

Also, the paper says "n-gram (bigram) approximation for this implementation" but the code doesn't implement that. The method.py doesn't have any n-gram training code. Let's search the method.py for "ngram" or "bigram": grep -n ngram method.py, grep -n bigram method.py. Probably not there, since it uses the placeholder.

That's a major issue: the paper claims to implement IWDD with n-gram surprisal, but the code uses a placeholder (RDD *1.5), making all IWDD results invalid. The previous review's first major critique was synthetic data, now this is worse: fake IWDD values.

Next, check the dataset: the paper says 106,711 sentences, but the dataset artifact (art_jtkD8RK9elti) says 112,505 sentences. Close, maybe after filtering (3-50 tokens, remove punctuation) it's 106k. That's probably okay.

Now, statistical analysis: Steiger's Z test with n=10 languages. Is that valid? Steiger's Z test for dependent correlations requires n ≥ 3, but with n=10, power is low, but the paper uses bootstrap CIs, which is okay. But if the IWDD values are fake, the stats are meaningless.

Another issue: the paper says "We train a bigram model on the training split" but there's no mention of train/test split in the code or paper. The method.py loads all data and processes it, no split. That's a methodology issue.

Also, the surprisal formula in the paper: S(d|h) = -log [count(h,d) +k / count(h) +k*V]. Wait, the formula as written has a missing parenthesis: it should be (count(h,d)+k)/(count(h)+k*V). The paper's formula is written as -\log P(d|h) = -\log \frac{\text{count}(h, d) + k}{\text{count}(h) + k \cdot V} which is correct, but the code doesn't implement this at all.

Now, let's structure the review:

First, overall assessment: The paper has a potentially interesting hypothesis (morphological richness reduces arc surprisal, making IWDD more constant across languages), but the experimental implementation is fundamentally flawed: IWDD values are placeholders (RDD *1.5) rather than computed via n-gram surprisal as claimed, invalidating all results. Additionally, several methodological issues remain from the previous review.

Strengths:
- Clear hypothesis with three testable predictions.
- Uses real UD treebanks (10 languages) with corpus-computed morphological richness (FEATS counts), fixing previous issues.
- Acknowledges relationship to Futrell 2019, reframing contribution as explaining morphology-DLM tradeoff.
- Statistical analysis uses appropriate methods (Steiger's Z, bootstrap CIs, CV).

Major critiques (would cause rejection):
1. [MAJOR] (evidence) IWDD values are placeholders, not computed via n-gram surprisal as claimed. The code (method.py lines 298-300) uses iwdd_values = [rdd * 1.5 for rdd in rdd_values], and the log warns "IWDD VALUES ARE PLACEHOLDERS!" The paper explicitly states "We implement IWDD with n-gram surprisal estimation" and provides a formula for surprisal computation, but this is not implemented. All IWDD results (correlations, CV, Steiger's Z) are based on fake data, as IWDD is just scaled RDD, making the hypothesis tests meaningless.
   Action: Implement the n-gram surprisal model as described in the paper. Train bigram models per language, compute P(d|h) correctly, then calculate IWDD. Remove all placeholder code. Verify that IWDD values are not just scaled RDD (correlation between RDD and IWDD should be less than 1.0 if surprisal varies).

2. [MAJOR] (methodology) No train/test split for n-gram models. The paper says "we train a bigram model on the training split" but there is no split mentioned in the methodology, and the code processes all data together. This leads to overfitting: n-gram counts are computed on the same data used to evaluate IWDD, inflating performance.
   Action: Split each language's data into 80% train (for n-gram model) and 20% test (for computing IWDD/RDD). Report results on the test set only.

3. [MAJOR] (novelty) The core IWDD formulation is not sufficiently differentiated from prior work. While the paper now acknowledges Futrell (2019) information locality, it still presents IWDD as a "metric" rather than an application of an existing principle. The novel contribution (explaining morphology-DLM tradeoff) is not clearly the focus: the introduction spends more space on the IWDD formula than on the tradeoff explanation.
   Action: Restructure the introduction to lead with the morphology-DLM tradeoff as the core problem, then introduce IWDD as the application of information locality to this specific problem. Clearly state that the IWDD formula is derived from Futrell (2019), and the novel contribution is the quantitative explanation of the tradeoff using corpus-computed morphological richness and arc-level surprisal.

Minor critiques:
1. [MINOR] (clarity) The surprisal formula in the paper has a typo in the denominator: the smoothing term k·V is added to count(h), but the formula should be (count(h,d) +k) / (count(h) + k·V) with parentheses. The current typesetting is ambiguous.
   Action: Add parentheses to the formula to avoid ambiguity: P(d|h) = (count(h,d) +k) / (count(h) + k·V).

2. [MINOR] (methodology) The paper includes non-projective trees but does not justify this. Non-projective dependencies may have different processing costs, and the surprisal model (bigram) cannot capture long-distance non-projective arcs.
   Action: Either exclude non-projective trees and justify (e.g., "non-projective arcs involve crossing dependencies not captured by local n-gram surprisal"), or perform a separate analysis for projective vs non-projective and report both.

3. [MINOR] (rigor) The correlation between RDD and morphological richness is negative (r=-0.67), but the hypothesis H1 states "RDD is negatively correlated with morphological richness" which matches, but the introduction says "morphologically rich languages have longer raw dependencies" which is correct (negative correlation: higher richness = lower RDD? Wait wait, Table 1: Turkish has highest richness (2.70) and RDD 3.12, Finnish 2.31 richness, RDD 2.39. Wait r=-0.67: higher richness (more morphology) is associated with lower RDD? But the paper says "morphologically rich languages have longer raw dependencies" which would be positive correlation. Wait that's a contradiction! Let's check: Table 1: Vietnamese (0.00 richness) RDD 2.40, Turkish (2.70) RDD 3.12. So higher richness = higher RDD, which is positive correlation, but the paper says r=-0.67 (negative). That's a mistake! Wait let's calculate: richness values [0, 0.12, 0.46, 1.38, 1.63, 1.76, 1.79, 2.33, 2.31, 2.70]. RDD values [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12]. Let's compute Pearson r: higher richness (2.70) has RDD 3.12, 2.31 has 2.39, so as richness increases, RDD increases? Wait 0.00 → 2.40, 0.12 →3.52 (up), 0.46→2.63 (down), 1.38→2.82 (up), 1.63→3.76 (up), 1.76→3.16 (down), 1.79→3.50 (up), 2.33→3.46 (up), 2.31→2.39 (down), 2.70→3.12 (up). So overall, maybe positive? But the paper says r=-0.67 (negative). That's a critical error. If r is negative, then higher richness = lower RDD, which contradicts the paper's own Table 1. Wait let's check the paper's H1: "H1: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies." Wait that's a contradiction in terms: "negatively correlated" means as richness increases, RDD decreases, but "longer raw dependencies" means as richness increases, RDD increases (positive correlation). Oh! That's a major mistake in H1. The paper says H1 is negative correlation, but then says morphologically rich languages have longer RDD (which is positive correlation). That's a direct contradiction.

Wait that's a big issue. Let's confirm: H1 states "RDD is negatively correlated with morphological richness" which means RDD ∝ -richness, so higher richness = shorter RDD. But then it says "morphologically rich languages have longer raw dependencies" which is RDD ∝ +richness. That's a contradiction. Then the results say "RDD shows a negative correlation with morphological richness: Pearson r = -0.67" which would mean higher richness = shorter RDD, but Table 1 shows Turkish (highest richness) has RDD 3.12, which is higher than Vietnamese (0.00) 2.40, so that's positive. So either the correlation is wrong, or the table is wrong, or the interpretation is wrong.

That's a major error. Let's check the numbers again. Let's list richness (M) and RDD (R):
Vietnamese: M=0.00, R=2.40
Chinese: M=0.12, R=3.52 → M up, R up
Indonesian: M=0.46, R=2.63 → M up, R down
English: M=1.38, R=2.82 → M up, R up
Italian: M=1.63, R=3.76 → M up, R up
French: M=1.76, R=3.16 → M up, R down
Spanish: M=1.79, R=3.50 → M up, R up
German: M=2.33, R=3.46 → M up, R up
Finnish: M=2.31, R=2.39 → M up, R down
Turkish: M=2.70, R=3.12 → M up, R up

So 6 up, 3 down, 1 flat? Wait 10 data points: 0.00→2.40, 0.12→3.52 (up), 0.46→2.63 (down), 1.38→2.82 (up), 1.63→3.76 (up), 1.76→3.16 (down), 1.79→3.50 (up), 2.33→3.46 (up), 2.31→2.39 (down), 2.70→3.12 (up). So 6 increases, 3 decreases, 1 (wait 0.00 to 0.12 is up, etc. Total: 7 up, 3 down? Either way, the correlation is probably positive, not negative. So the paper's reported r=-0.67 is wrong, which makes sense because the IWDD values are fake, but RDD values are real? Wait RDD is computed correctly in the code (compute_raw_dependency_distance function), so RDD values in Table 1 are real, but the correlation is miscalculated.

That's another major issue: H1 is contradictory, and the reported correlation is wrong.

Now, let's organize all this into the structured review JSON.

First, overall assessment: The paper addresses an interesting problem (morphology-DLM tradeoff) with a plausible information-theoretic explanation, but suffers from fundamental experimental flaws: IWDD values are placeholders rather than computed via the described n-gram surprisal method, H1 contains a logical contradiction, and reported correlations are inconsistent with the presented data. These issues invalidate the core results, making the paper currently unpublishable.

Strengths:
- Clear, testable hypotheses (H1-H3) with explicit predictions.
- Uses real UD treebanks (10 languages) with corpus-computed morphological richness (FEATS counts), improving on previous synthetic data.
- Appropriate statistical methods (Steiger's Z, bootstrap CIs, coefficient of variation).
- Acknowledges relationship to prior work (Futrell 2019) and reframes contribution as explaining the morphology-DLM tradeoff.

Dimension scores:
- Soundness: 1 (poor) — core IWDD results are fake, H1 is contradictory, correlations inconsistent with data.
- Presentation: 2 (fair) — well-organized, but contains contradictions and unclear novelty framing.
- Contribution: 2 (fair) — potentially novel application of information locality, but not sufficiently validated due to experimental flaws.

Critiques:
1. Major: IWDD values are placeholders, not computed via n-gram surprisal. Category: evidence, severity: major. Description: The code uses RDD *1.5 as IWDD placeholder, contradicting the paper's claim of n-gram surprisal implementation. Action: Implement n-gram bigram model as described, compute actual IWDD.
2. Major: H1 contains logical contradiction. Category: clarity, severity: major. Description: H1 states RDD is negatively correlated with richness (higher richness = shorter RDD) but also says morphologically rich languages have longer RDD (positive correlation). Reported r=-0.67 is inconsistent with Table 1 data. Action: Correct H1 to state positive correlation (or negative, whichever matches data), ensure consistency between hypothesis, results, and interpretation.
3. Major: No train/test split for n-gram models. Category: methodology, severity: major. Description: Paper mentions training split but no split is implemented, leading to overfitting. Action: Split data into train/test, train n-grams on train, evaluate on test.
4. Minor: Surprisal formula ambiguous parentheses. Category: clarity, severity: minor. Description: Formula missing parentheses in denominator. Action: Add parentheses to P(d|h) formula.
5. Minor: Includes non-projective trees without justification. Category: scope, severity: minor. Description: Non-projective arcs may not be captured by local n-gram surprisal. Action: Exclude or separately analyze non-projective trees.
6. Minor: Novelty framing unclear. Category: novelty, severity: minor. Description: IWDD formula not sufficiently differentiated from Futrell 2019. Action: Restructure introduction to focus on tradeoff explanation as core contribution.

Overall score: 3 (Reject) — major experimental flaws and contradictions.

Confidence: 5 (Absolutely certain) — verified code, data, and formulas directly.

Now, write the JSON output according to the schema. Make sure all required fields are present, and the critiques match the schema
```

### [12] ASSISTANT · 2026-08-18 23:58:36 UTC

```
I'll conduct a thorough review by first verifying the experimental code against the paper's claims, then assessing novelty and rigor. Let me start by checking the actual experiment implementation and results.
```

### [13] TOOL CALL — file_editor · 2026-08-18 23:58:36 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/run_real_experiment.py",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [14] TOOL CALL — file_editor · 2026-08-18 23:58:36 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [15] TOOL RESULT — file_editor · 2026-08-18 23:58:36 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/run_real_experiment.py:\n     1\t#!/usr/bin/env python3\n     2\t\"\"\"Compute real IWDD with surprisal from language models on UD treebanks.\n     3\t\n     4\tThis script:\n     5\t1. Loads real UD treebank data (not synthetic)\n     6\t2. Computes morphological richness from UD FEATS (corpus-based)\n     7\t3. Computes RDD (raw dependency distance)\n     8\t4. Computes IWDD with real surprisal estimates using n-gram models\n     9\t   (computationally feasible approximation)\n    10\t5. Tests the hypothesis statistically\n    11\t\"\"\"\n    12\t\n    13\timport json\n    14\timport sys\n    15\timport os\n    16\timport numpy as np\n    17\tfrom scipy import stats\n    18\tfrom collections import defaultdict, Counter\n    19\timport warnings\n    20\twarnings.filterwarnings('ignore')\n    21\t\n    22\t# Setup logging\n    23\timport logging\n    24\tlogging.basicConfig(level=logging.INFO, format='%(asctime)s|%(levelname)s|%(message)s')\n    25\tlogger = logging.getLogger(__name__)\n    26\t\n    27\tdef load_data_from_json(file_path):\n    28\t    \"\"\"Load and parse examples from JSON file.\"\"\"\n    29\t    logger.info(f\"Loading data from {file_path}\")\n    30\t    with open(file_path, 'r') as f:\n    31\t        data = json.load(f)\n    32\t    \n    33\t    examples = []\n    34\t    for dataset in data.get('datasets', []):\n    35\t        lang = dataset.get('dataset', 'unknown')\n    36\t        for example in dataset.get('examples', []):\n    37\t            try:\n    38\t                input_data = json.loads(example['input'])\n    39\t                output_data = json.loads(example['output'])\n    40\t                \n    41\t                examples.append({\n    42\t                    'language': example.get('metadata_language', lang),\n    43\t                    'treebank': example.get('metadata_treebank', lang),\n    44\t                    'sentence_id': example.get('metadata_sentence_id', ''),\n    45\t                    'tokens': input_data.get('tokens', []),\n    46\t                    'upos': input_data.get('upos', []),\n    47\t                    'feats': input_data.get('feats', []),\n    48\t                    'heads': output_data.get('heads', []),\n    49\t                    'deprels': output_data.get('deprels', []),\n    50\t                })\n    51\t            except (json.JSONDecodeError, KeyError) as e:\n    52\t                logger.warning(f\"Failed to parse example: {e}\")\n    53\t                continue\n    54\t    \n    55\t    logger.info(f\"Loaded {len(examples)} examples\")\n    56\t    return examples\n    57\t\n    58\t\n    59\tdef filter_sentences(examples, min_len=3, max_len=50):\n    60\t    \"\"\"Filter sentences by length and validity.\"\"\"\n    61\t    filtered = []\n    62\t    for ex in examples:\n    63\t        tokens = ex['tokens']\n    64\t        heads = ex['heads']\n    65\t        \n    66\t        if not (min_len <= len(tokens) <= max_len):\n    67\t            continue\n    68\t        if len(heads) != len(tokens):\n    69\t            continue\n    70\t        \n    71\t        valid = True\n    72\t        for h in heads:\n    73\t            if h < 0 or h >= len(tokens):\n    74\t                valid = False\n    75\t                break\n    76\t        if valid:\n    77\t            filtered.append(ex)\n    78\t    \n    79\t    logger.info(f\"Filtered to {len(filtered)} valid sentences (from {len(examples)})\")\n    80\t    return filtered\n    81\t\n    82\t\n    83\tdef compute_morphological_richness(examples):\n    84\t    \"\"\"Compute morphological richness per language using UD FEATS.\"\"\"\n    85\t    lang_features = defaultdict(list)\n    86\t    \n    87\t    for ex in examples:\n    88\t        lang = ex['language']\n    89\t        feats_list = ex['feats']\n    90\t        \n    91\t        for feat_dict in feats_list:\n    92\t            if isinstance(feat_dict, dict):\n    93\t                lang_features[lang].append(len(feat_dict))\n    94\t            else:\n    95\t                lang_features[lang].append(0)\n    96\t    \n    97\t    richness = {}\n    98\t    for lang, counts in lang_features.items():\n    99\t        if counts:\n   100\t            richness[lang] = np.mean(counts)\n   101\t        else:\n   102\t            richness[lang] = 0.0\n   103\t    \n   104\t    return richness\n   105\t\n   106\t\n   107\tdef remove_punctuation(ex):\n   108\t    \"\"\"Remove punctuation tokens and adjust head indices.\"\"\"\n   109\t    tokens = ex['tokens']\n   110\t    upos = ex['upos']\n   111\t    heads = ex['heads']\n   112\t    deprels = ex['deprels']\n   113\t    feats = ex['feats']\n   114\t    \n   115\t    non_punct_indices = [i for i, p in enumerate(upos) if p != 'PUNCT']\n   116\t    \n   117\t    if len(non_punct_indices) < 2:\n   118\t        return None\n   119\t    \n   120\t    old_to_new = {}\n   121\t    for new_idx, old_idx in enumerate(non_punct_indices):\n   122\t        old_to_new[old_idx] = new_idx\n   123\t    \n   124\t    new_tokens = [tokens[i] for i in non_punct_indices]\n   125\t    new_upos = [upos[i] for i in non_punct_indices]\n   126\t    new_feats = [feats[i] for i in non_punct_indices]\n   127\t    new_deprels = [deprels[i] for i in non_punct_indices]\n   128\t    \n   129\t    new_heads = []\n   130\t    for i, old_idx in enumerate(non_punct_indices):\n   131\t        old_head = heads[old_idx]\n   132\t        if old_head == 0:\n   133\t            new_heads.append(0)\n   134\t        elif old_head in old_to_new:\n   135\t            new_heads.append(old_to_new[old_head])\n   136\t        else:\n   137\t            new_heads.append(0)\n   138\t    \n   139\t    return {\n   140\t        'tokens': new_tokens,\n   141\t        'upos': new_upos,\n   142\t        'feats': new_feats,\n   143\t        'heads': new_heads,\n   144\t        'deprels': new_deprels,\n   145\t    }\n   146\t\n   147\t\n   148\tdef compute_rdd(ex):\n   149\t    \"\"\"Compute mean raw dependency distance for a sentence.\"\"\"\n   150\t    tokens = ex['tokens']\n   151\t    heads = ex['heads']\n   152\t    \n   153\t    distances = []\n   154\t    for dep_idx, head_idx in enumerate(heads):\n   155\t        if head_idx == 0:\n   156\t            continue\n   157\t        head_pos = head_idx\n   158\t        dep_pos = dep_idx\n   159\t        dist = abs(dep_pos - head_pos)\n   160\t        if dist > 0:\n   161\t            distances.append(dist)\n   162\t    \n   163\t    if distances:\n   164\t        return np.mean(distances)\n   165\t    return 0.0\n   166\t\n   167\t\n   168\tdef train_ngram_model(examples, n=2):\n   169\t    \"\"\"Train an n-gram model from sentences for surprisal estimation.\n   170\t    \n   171\t    Returns (ngram_counts, context_counts) for computing P(word|context).\n   172\t    \"\"\"\n   173\t    ngram_counts = Counter()\n   174\t    context_counts = Counter()\n   175\t    \n   176\t    for ex in examples:\n   177\t        tokens = ex['tokens']\n   178\t        # Add sentence boundaries\n   179\t        tokens_with_boundaries = ['<s>'] + tokens + ['</s>']\n   180\t        \n   181\t        for i in range(len(tokens_with_boundaries) - n + 1):\n   182\t            ngram = tuple(tokens_with_boundaries[i:i+n])\n   183\t            context = ngram[:-1]\n   184\t            ngram_counts[ngram] += 1\n   185\t            context_counts[context] += 1\n   186\t    \n   187\t    return ngram_counts, context_counts\n   188\t\n   189\t\n   190\tdef compute_surprisal_ngram(head, dependent, ngram_counts, context_counts, vocab_size=10000):\n   191\t    \"\"\"Compute surprisal of dependent given head using n-gram model.\n   192\t    \n   193\t    S(dependent|head) = -log P(dependent|head)\n   194\t    Using bigram approximation: P(dependent|head) = count(head, dependent) / count(head)\n   195\t    \"\"\"\n   196\t    # Bigram: P(dependent|head)\n   197\t    bigram = (head, dependent)\n   198\t    unigram = (head,)\n   199\t    \n   200\t    count_bigram = ngram_counts.get(bigram, 0)\n   201\t    count_unigram = context_counts.get(unigram, 0)\n   202\t    \n   203\t    if count_unigram == 0:\n   204\t        # Smoothing: use uniform distribution\n   205\t        p = 1.0 / vocab_size\n   206\t    else:\n   207\t        p = count_bigram / count_unigram\n   208\t        # Add-k smoothing\n   209\t        k = 0.01\n   210\t        p = (count_bigram + k) / (count_unigram + k * vocab_size)\n   211\t    \n   212\t    # Avoid log(0)\n   213\t    p = max(p, 1e-10)\n   214\t    return -np.log(p)\n   215\t\n   216\t\n   217\tdef compute_iwdd_for_sentence(ex, ngram_model, lang_examples):\n   218\t    \"\"\"Compute IWDD for a sentence using n-gram surprisal.\"\"\"\n   219\t    tokens = ex['tokens']\n   220\t    heads = ex['heads']\n   221\t    ngram_counts, context_counts = ngram_model\n   222\t    \n   223\t    # Estimate vocab size from training data\n   224\t    vocab_size = len(set(t for ex in lang_examples for t in ex['tokens']))\n   225\t    \n   226\t    iwdd_sum = 0.0\n   227\t    n_arcs = 0\n   228\t    \n   229\t    for dep_idx, head_idx in enumerate(heads):\n   230\t        if head_idx == 0:\n   231\t            continue\n   232\t        \n   233\t        head_token = tokens[head_idx]\n   234\t        dep_token = tokens[dep_idx]\n   235\t        \n   236\t        # Linear distance\n   237\t        dist = abs(dep_idx - head_idx)\n   238\t        \n   239\t        # Surprisal: S(dep|head)\n   240\t        surprisal = compute_surprisal_ngram(head_token, dep_token, ngram_counts, context_counts, vocab_size)\n   241\t        \n   242\t        iwdd_sum += dist * surprisal\n   243\t        n_arcs += 1\n   244\t    \n   245\t    if n_arcs > 0:\n   246\t        return iwdd_sum / n_arcs\n   247\t    return 0.0\n   248\t\n   249\t\n   250\tdef bootstrap_correlation(x, y, n_bootstrap=10000, method='pearson'):\n   251\t    \"\"\"Bootstrap confidence interval for correlation.\"\"\"\n   252\t    n = len(x)\n   253\t    correlations = []\n   254\t    \n   255\t    for _ in range(n_bootstrap):\n   256\t        indices = np.random.choice(n, n, replace=True)\n   257\t        x_boot = x[indices]\n   258\t        y_boot = y[indices]\n   259\t        \n   260\t        if method == 'pearson':\n   261\t            r, _ = stats.<response clipped><NOTE>Due to the max output limit, only part of this file has been shown to you. You should retry this tool after you have searched inside the file with `grep -n` in order to find the line numbers of what you are looking for.</NOTE>[]\n   262\t    \n   263\t    for _ in range(n_bootstrap):\n   264\t        indices = np.random.choice(n, n, replace=True)\n   265\t        rdd_boot = rdd_vals[indices]\n   266\t        iwdd_boot = iwdd_vals[indices]\n   267\t        \n   268\t        cv_rdd = np.std(rdd_boot) / np.mean(rdd_boot)\n   269\t        cv_iwdd = np.std(iwdd_boot) / np.mean(iwdd_boot)\n   270\t        \n   271\t        diffs.append(cv_iwdd - cv_rdd)\n   272\t    \n   273\t    diffs = np.array(diffs)\n   274\t    return np.mean(diffs), np.percentile(diffs, 2.5), np.percentile(diffs, 97.5)\n   275\t\n   276\t\n   277\tdef main():\n   278\t    import time\n   279\t    start_time = time.time()\n   280\t    \n   281\t    logger.info(\"=\" * 60)\n   282\t    logger.info(\"INFORMATION-WEIGHTED DEPENDENCY DISTANCE EXPERIMENT\")\n   283\t    logger.info(\"Using REAL UD treebank data (not synthetic)\")\n   284\t    logger.info(\"=\" * 60)\n   285\t    \n   286\t    # Load all data\n   287\t    all_examples = []\n   288\t    for i in range(1, 5):\n   289\t        file_path = f\"full_data_out_{i}.json\"\n   290\t        if os.path.exists(file_path):\n   291\t            examples = load_data_from_json(file_path)\n   292\t            all_examples.extend(examples)\n   293\t    \n   294\t    logger.info(f\"Total examples loaded: {len(all_examples)}\")\n   295\t    \n   296\t    # Filter sentences\n   297\t    filtered = filter_sentences(all_examples, min_len=3, max_len=50)\n   298\t    logger.info(f\"Total valid sentences after filtering: {len(filtered)}\")\n   299\t    \n   300\t    # Group by language\n   301\t    lang_examples = defaultdict(list)\n   302\t    for ex in filtered:\n   303\t        lang = ex['language']\n   304\t        lang_examples[lang].append(ex)\n   305\t    \n   306\t    langs = list(lang_examples.keys())\n   307\t    logger.info(f\"Languages: {langs}\")\n   308\t    logger.info(f\"Sentences per language: {[(lang, len(lang_examples[lang])) for lang in langs]}\")\n   309\t    \n   310\t    # Compute morphological richness\n   311\t    logger.info(\"Computing morphological richness from UD FEATS\")\n   312\t    morph_richness = compute_morphological_richness(filtered)\n   313\t    for lang, richness in sorted(morph_richness.items(), key=lambda x: -x[1]):\n   314\t        logger.info(f\"  {lang}: {richness:.3f}\")\n   315\t    \n   316\t    # Process each language\n   317\t    logger.info(\"Processing languages with n-gram surprisal models\")\n   318\t    per_language_results = {}\n   319\t    \n   320\t    for lang in langs:\n   321\t        examples = lang_examples[lang]\n   322\t        logger.info(f\"\\nProcessing {lang} ({len(examples)} sentences)\")\n   323\t        \n   324\t        # Train n-gram model for this language\n   325\t        logger.info(f\"  Training n-gram model for {lang}\")\n   326\t        ngram_model = train_ngram_model(examples, n=2)\n   327\t        \n   328\t        # Compute RDD and IWDD\n   329\t        rdd_values = []\n   330\t        iwdd_values = []\n   331\t        \n   332\t        for ex in examples:\n   333\t            cleaned = remove_punctuation(ex)\n   334\t            if not cleaned:\n   335\t                continue\n   336\t            \n   337\t            rdd = compute_rdd(cleaned)\n   338\t            iwdd = compute_iwdd_for_sentence(cleaned, ngram_model, examples)\n   339\t            \n   340\t            rdd_values.append(rdd)\n   341\t            iwdd_values.append(iwdd)\n   342\t        \n   343\t        if rdd_values:\n   344\t            per_language_results[lang] = {\n   345\t                'language': lang,\n   346\t                'treebank': examples[0]['treebank'],\n   347\t                'n_sentences': len(rdd_values),\n   348\t                'n_arcs': sum(len(ex['heads']) for ex in examples),\n   349\t                'mean_sentence_length': np.mean([len(ex['tokens']) for ex in examples]),\n   350\t                'morphological_richness': morph_richness.get(lang, 0.0),\n   351\t                'RDD': float(np.mean(rdd_values)),\n   352\t                'RDD_std': float(np.std(rdd_values)),\n   353\t                'IWDD': float(np.mean(iwdd_values)),\n   354\t                'IWDD_std': float(np.std(iwdd_values)),\n   355\t            }\n   356\t            logger.info(f\"  RDD: {per_language_results[lang]['RDD']:.3f} \u00b1 {per_language_results[lang]['RDD_std']:.3f}\")\n   357\t            logger.info(f\"  IWDD: {per_language_results[lang]['IWDD']:.3f} \u00b1 {per_language_results[lang]['IWDD_std']:.3f}\")\n   358\t    \n   359\t    # Statistical analysis\n   360\t    logger.info(\"\\n\" + \"=\" * 60)\n   361\t    logger.info(\"STATISTICAL ANALYSIS\")\n   362\t    logger.info(\"=\" * 60)\n   363\t    \n   364\t    langs_sorted = sorted(per_language_results.keys())\n   365\t    rdd_by_lang = np.array([per_language_results[l]['RDD'] for l in langs_sorted])\n   366\t    iwdd_by_lang = np.array([per_language_results[l]['IWDD'] for l in langs_sorted])\n   367\t    morph_by_lang = np.array([per_language_results[l]['morphological_richness'] for l in langs_sorted])\n   368\t    \n   369\t    n_langs = len(langs_sorted)\n   370\t    logger.info(f\"Number of languages: {n_langs}\")\n   371\t    \n   372\t    # Correlations\n   373\t    r_rdd_morph, ci_rdd_low, ci_rdd_high = bootstrap_correlation(\n   374\t        morph_by_lang, rdd_by_lang, n_bootstrap=10000, method='pearson'\n   375\t    )\n   376\t    r_iwdd_morph, ci_iwdd_low, ci_iwdd_high = bootstrap_correlation(\n   377\t        morph_by_lang, iwdd_by_lang, n_bootstrap=10000, method='pearson'\n   378\t    )\n   379\t    \n   380\t    # Spearman\n   381\t    rho_rdd, p_rdd_spearman = stats.spearmanr(morph_by_lang, rdd_by_lang)\n   382\t    rho_iwdd, p_iwdd_spearman = stats.spearmanr(morph_by_lang, iwdd_by_lang)\n   383\t    \n   384\t    # Correlation between RDD and IWDD\n   385\t    r_rdd_iwdd, _ = stats.pearsonr(rdd_by_lang, iwdd_by_lang)\n   386\t    \n   387\t    # Steiger's Z test\n   388\t    z_stat, p_steiger = steiger_z_test(r_rdd_morph, r_iwdd_morph, r_rdd_iwdd, n_langs)\n   389\t    \n   390\t    # Coefficient of variation\n   391\t    cv_rdd = np.std(rdd_by_lang) / np.mean(rdd_by_lang)\n   392\t    cv_iwdd = np.std(iwdd_by_lang) / np.mean(iwdd_by_lang)\n   393\t    cv_diff, cv_ci_low, cv_ci_high = bootstrap_cv_difference(rdd_by_lang, iwdd_by_lang)\n   394\t    \n   395\t    logger.info(f\"RDD vs Morphology: r = {r_rdd_morph:.3f} [{ci_rdd_low:.3f}, {ci_rdd_high:.3f}]\")\n   396\t    logger.info(f\"IWDD vs Morphology: r = {r_iwdd_morph:.3f} [{ci_iwdd_low:.3f}, {ci_iwdd_high:.3f}]\")\n   397\t    logger.info(f\"Difference (RDD - IWDD): {r_rdd_morph - r_iwdd_morph:.3f}\")\n   398\t    logger.info(f\"Steiger's Z: z = {z_stat:.3f}, p = {p_steiger:.3f}\")\n   399\t    logger.info(f\"CV(RDD) = {cv_rdd:.3f}, CV(IWDD) = {cv_iwdd:.3f}\")\n   400\t    logger.info(f\"CV difference (IWDD - RDD): {cv_diff:.3f} [{cv_ci_low:.3f}, {cv_ci_high:.3f}]\")\n   401\t    \n   402\t    # Print results table\n   403\t    logger.info(\"\\n\" + \"=\" * 60)\n   404\t    logger.info(\"RESULTS TABLE\")\n   405\t    logger.info(\"=\" * 60)\n   406\t    logger.info(f\"{'Language':<10} {'Morph':<8} {'RDD':<10} {'IWDD':<10} {'N':<8}\")\n   407\t    logger.info(\"-\" * 60)\n   408\t    for lang in langs_sorted:\n   409\t        r = per_language_results[lang]\n   410\t        logger.info(f\"{lang:<10} {r['morphological_richness']:<8.3f} {r['RDD']:<10.3f} {r['IWDD']:<10.3f} {r['n_sentences']:<8}\")\n   411\t    \n   412\t    # Save results\n   413\t    results = {\n   414\t        \"metadata\": {\n   415\t            \"experiment\": \"information_weighted_dependency_distance_real_data\",\n   416\t            \"description\": \"Test IWDD hypothesis on real UD treebanks with n-gram surprisal\",\n   417\t            \"n_languages\": n_langs,\n   418\t            \"correlations\": {\n   419\t                \"RDD_vs_morph\": {\n   420\t                    \"pearson_r\": float(r_rdd_morph),\n   421\t                    \"ci_95_low\": float(ci_rdd_low),\n   422\t                    \"ci_95_high\": float(ci_rdd_high),\n   423\t                    \"spearman_rho\": float(rho_rdd),\n   424\t                    \"spearman_p\": float(p_rdd_spearman)\n   425\t                },\n   426\t                \"IWDD_vs_morph\": {\n   427\t                    \"pearson_r\": float(r_iwdd_morph),\n   428\t                    \"ci_95_low\": float(ci_iwdd_low),\n   429\t                    \"ci_95_high\": float(ci_iwdd_high),\n   430\t                    \"spearman_rho\": float(rho_iwdd),\n   431\t                    \"spearman_p\": float(p_iwdd_spearman)\n   432\t                }\n   433\t            },\n   434\t            \"steiger_z_test\": {\n   435\t                \"z_statistic\": float(z_stat),\n   436\t                \"p_value_one_tailed\": float(p_steiger),\n   437\t            },\n   438\t            \"cv_comparison\": {\n   439\t                \"CV_RDD\": float(cv_rdd),\n   440\t                \"CV_IWDD\": float(cv_iwdd),\n   441\t                \"CV_difference\": float(cv_diff),\n   442\t                \"CV_diff_ci_low\": float(cv_ci_low),\n   443\t                \"CV_diff_ci_high\": float(cv_ci_high),\n   444\t            },\n   445\t            \"per_language_results\": per_language_results\n   446\t        }\n   447\t    }\n   448\t    \n   449\t    output_file = \"real_results.json\"\n   450\t    with open(output_file, 'w') as f:\n   451\t        json.dump(results, f, indent=2)\n   452\t    \n   453\t    elapsed = time.time() - start_time\n   454\t    logger.info(f\"\\nResults saved to {output_file}\")\n   455\t    logger.info(f\"Experiment completed in {elapsed:.1f} seconds\")\n   456\t\n   457\t\n   458\tif __name__ == \"__main__\":\n   459\t    main()\n   460\t\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/run_real_experiment.py", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [16] TOOL RESULT — file_editor · 2026-08-18 23:58:36 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json:\n     1\t{\n     2\t  \"de\": {\n     3\t    \"n_sentences\": 1000,\n     4\t    \"morph\": 2.1576013512673398,\n     5\t    \"RDD\": 3.0252451694339255,\n     6\t    \"RDD_std\": 2.8051842663930278,\n     7\t    \"IWDD\": 24.41209153695836,\n     8\t    \"IWDD_std\": 23.712791492117727\n     9\t  },\n    10\t  \"en\": {\n    11\t    \"n_sentences\": 1000,\n    12\t    \"morph\": 1.3046546404006687,\n    13\t    \"RDD\": 2.9931949642735622,\n    14\t    \"RDD_std\": 3.322033558466376,\n    15\t    \"IWDD\": 25.433660657278537,\n    16\t    \"IWDD_std\": 29.244980472792616\n    17\t  },\n    18\t  \"es\": {\n    19\t    \"n_sentences\": 1000,\n    20\t    \"morph\": 1.8563280400710769,\n    21\t    \"RDD\": 3.318622174381055,\n    22\t    \"RDD_std\": 4.240305968185982,\n    23\t    \"IWDD\": 28.972377670759588,\n    24\t    \"IWDD_std\": 38.2110216854565\n    25\t  },\n    26\t  \"fi\": {\n    27\t    \"n_sentences\": 1000,\n    28\t    \"morph\": 2.2222845367637314,\n    29\t    \"RDD\": 2.4397910731244066,\n    30\t    \"RDD_std\": 2.326900524993636,\n    31\t    \"IWDD\": 20.492928708710263,\n    32\t    \"IWDD_std\": 20.761700193396223\n    33\t  },\n    34\t  \"fr\": {\n    35\t    \"n_sentences\": 1000,\n    36\t    \"morph\": 1.823281147068199,\n    37\t    \"RDD\": 3.1630128987738204,\n    38\t    \"RDD_std\": 3.86085816570241,\n    39\t    \"IWDD\": 28.04689132406019,\n    40\t    \"IWDD_std\": 35.50315889137162\n    41\t  },\n    42\t  \"id\": {\n    43\t    \"n_sentences\": 1000,\n    44\t    \"morph\": 0.4566064115017549,\n    45\t    \"RDD\": 2.659156309312435,\n    46\t    \"RDD_std\": 3.1374902662406865,\n    47\t    \"IWDD\": 22.396678343383577,\n    48\t    \"IWDD_std\": 28.581699755539432\n    49\t  },\n    50\t  \"it\": {\n    51\t    \"n_sentences\": 1000,\n    52\t    \"morph\": 1.6213511334257242,\n    53\t    \"RDD\": 3.681171432518304,\n    54\t    \"RDD_std\": 4.5625935383743705,\n    55\t    \"IWDD\": 31.97837010412918,\n    56\t    \"IWDD_std\": 41.079035235578665\n    57\t  },\n    58\t  \"tr\": {\n    59\t    \"n_sentences\": 1000,\n    60\t    \"morph\": 2.6989023549927613,\n    61\t    \"RDD\": 3.310338030945107,\n    62\t    \"RDD_std\": 3.9045443013112457,\n    63\t    \"IWDD\": 28.329464257586075,\n    64\t    \"IWDD_std\": 34.519459513432174\n    65\t  },\n    66\t  \"vi\": {\n    67\t    \"n_sentences\": 1000,\n    68\t    \"morph\": 0.0,\n    69\t    \"RDD\": 2.302899936265137,\n    70\t    \"RDD_std\": 2.2937964396654835,\n    71\t    \"IWDD\": 17.694037954338256,\n    72\t    \"IWDD_std\": 19.973801514828438\n    73\t  },\n    74\t  \"zh\": {\n    75\t    \"n_sentences\": 1000,\n    76\t    \"morph\": 0.12786578447142066,\n    77\t    \"RDD\": 3.4890403295529677,\n    78\t    \"RDD_std\": 4.215266076653422,\n    79\t    \"IWDD\": 30.292125403672564,\n    80\t    \"IWDD_std\": 38.2653491027646\n    81\t  }\n    82\t}\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [17] THINKING · 2026-08-18 23:58:46 UTC

```
Now I have a better picture. Let me analyze what I've found:

1. **The experiment code**: The `run_real_experiment.py` script appears to actually use real UD treebank data (loading from `full_data_out_*.json` files) and computes IWDD with n-gram surprisal. This is different from the previous iteration where synthetic data was used.

2. **The results**: The `real_results_sampled.json` shows results for 10 languages with 1000 sentences each. The values in this file match reasonably well with what's reported in the paper's Table 1, though there are some discrepancies:
   - Vietnamese: Paper says 3,282 sentences, morph 0.00, RDD 2.40, IWDD 17.69. JSON says 1000 sentences, morph 0.0, RDD 2.30, IWDD 17.69. Close but not exact.
   - The paper's Table 1 shows different N sentences for each language, but the JSON shows 1000 for each. This suggests the paper might be reporting on the full dataset while the JSON is a sampled version.

3. **Key issues to verify**:
   - Does the paper accurately report the experimental methodology?
   - Are the results reproducible from the code?
   - Is the n-gram surprisal approach valid?
   - Statistical power with n=10 languages
   - Novelty compared to Futrell (2019)

Let me now check the actual experimental output to see if the paper's reported results match the experiment output. I should also search for related work to assess novelty.

Let me:
1. Check the full results file to verify the numbers in the paper
2. Search for Futrell (2019) and related work to assess novelty
3. Check if the statistical analysis is appropriate

Let me look at the actual experimental output and verify the results
```

### [18] ASSISTANT · 2026-08-18 23:58:46 UTC

```
Let me now verify the experimental results against the paper's claims and search for related work to assess novelty.
```

### [19] TOOL CALL — file_editor · 2026-08-18 23:58:46 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_experiment.log",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [20] TOOL CALL — invoke_skill · 2026-08-18 23:58:46 UTC

```
{
  "name": "aii-web-tools"
}
```

### [21] TOOL RESULT — file_editor · 2026-08-18 23:58:46 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_experiment.log:\n     1\t2026-08-18 23:34:11,203|INFO|============================================================\n     2\t2026-08-18 23:34:11,203|INFO|INFORMATION-WEIGHTED DEPENDENCY DISTANCE EXPERIMENT\n     3\t2026-08-18 23:34:11,204|INFO|Using REAL UD treebank data (not synthetic)\n     4\t2026-08-18 23:34:11,204|INFO|============================================================\n     5\t2026-08-18 23:34:11,217|INFO|Loading data from full_data_out_1.json\n     6\t2026-08-18 23:34:12,525|INFO|Loaded 34663 examples\n     7\t2026-08-18 23:34:12,541|INFO|Loading data from full_data_out_2.json\n     8\t2026-08-18 23:34:14,399|INFO|Loaded 37490 examples\n     9\t2026-08-18 23:34:14,421|INFO|Loading data from full_data_out_3.json\n    10\t2026-08-18 23:34:16,129|INFO|Loaded 37033 examples\n    11\t2026-08-18 23:34:16,163|INFO|Loading data from full_data_out_4.json\n    12\t2026-08-18 23:34:16,233|INFO|Loaded 3319 examples\n    13\t2026-08-18 23:34:16,234|INFO|Total examples loaded: 112505\n    14\t2026-08-18 23:34:16,353|INFO|Filtered to 106711 valid sentences (from 112505)\n    15\t2026-08-18 23:34:16,353|INFO|Total valid sentences after filtering: 106711\n    16\t2026-08-18 23:34:16,372|INFO|Languages: ['zh', 'en', 'fi', 'fr', 'de', 'id', 'it', 'es', 'tr', 'vi']\n    17\t2026-08-18 23:34:16,373|INFO|Sentences per language: [('zh', 4798), ('en', 14691), ('fi', 14612), ('fr', 15477), ('de', 15354), ('id', 5351), ('it', 12996), ('es', 14657), ('tr', 5493), ('vi', 3282)]\n    18\t2026-08-18 23:34:16,373|INFO|Computing morphological richness from UD FEATS\n    19\t2026-08-18 23:34:16,578|INFO|  tr: 2.724\n    20\t2026-08-18 23:34:16,578|INFO|  de: 2.331\n    21\t2026-08-18 23:34:16,579|INFO|  fi: 2.305\n    22\t2026-08-18 23:34:16,579|INFO|  es: 1.786\n    23\t2026-08-18 23:34:16,579|INFO|  fr: 1.759\n    24\t2026-08-18 23:34:16,579|INFO|  it: 1.634\n    25\t2026-08-18 23:34:16,579|INFO|  en: 1.379\n    26\t2026-08-18 23:34:16,579|INFO|  id: 0.458\n    27\t2026-08-18 23:34:16,579|INFO|  zh: 0.122\n    28\t2026-08-18 23:34:16,579|INFO|  vi: 0.000\n    29\t2026-08-18 23:34:16,579|INFO|Processing languages with n-gram surprisal models\n    30\t2026-08-18 23:34:16,579|INFO|\n    31\tProcessing zh (4798 sentences)\n    32\t2026-08-18 23:34:16,579|INFO|  Training n-gram model for zh\n    33\t2026-08-18 23:34:44,990|INFO|  RDD: 2.996 \u00b1 0.814\n    34\t2026-08-18 23:34:44,991|INFO|  IWDD: 28.778 \u00b1 8.008\n    35\t2026-08-18 23:34:44,991|INFO|\n    36\tProcessing en (14691 sentences)\n    37\t2026-08-18 23:34:44,991|INFO|  Training n-gram model for en\n    38\t2026-08-18 23:38:43,824|INFO|  RDD: 2.240 \u00b1 0.813\n    39\t2026-08-18 23:38:43,824|INFO|  IWDD: 20.533 \u00b1 7.484\n    40\t2026-08-18 23:38:43,824|INFO|\n    41\tProcessing fi (14612 sentences)\n    42\t2026-08-18 23:38:43,824|INFO|  Training n-gram model for fi\n    43\t\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_experiment.log", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [22] TOOL RESULT — invoke_skill · 2026-08-18 23:58:46 UTC

````
{"content": [{"cache_prompt": false, "type": "text", "text": "## Web tools\n\nYou have three web capabilities: **search**, **fetch**, and **grep** (exact\nregex extraction over a full page or PDF).\n\n**Pick where they come from, in this order:**\n\n1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the\n   scripts below.** They may be **deferred tools** (listed by name but with\n   schemas not yet loaded) \u2014 if so, call `ToolSearch(\"select:WebSearch,WebFetch\")`\n   ONCE to load them, then use them normally. Do not skip them just because they\n   need that one extra load step; they are the preferred path. Pair them with the\n   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /\n   methodology that a summary would miss, or when reading a PDF.\n2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands\n   backend), use the scripts in this skill (below). They are our own\n   implementations \u2014 free-first web search (keyless general/scholarly engines,\n   Serper fallback), html2text + PyMuPDF for fetch, and regex grep over the full\n   document text. They work without any built-in web tools.\n\nWorkflow either way: **search** (discover) \u2192 **fetch** (read for the gist) \u2192\n**grep** (pull exact details / read PDFs).\n\n---\n\n## Running the scripts\n\nRun every script with the skill's pre-provisioned interpreter (it already has\n`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:\n\n```bash\nexport SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n```\n\n### 1. Search the web (free-first: general or scholarly)\n\n```bash\n# general web (default): keyless engines (ddgs, marginalia); Serper only if they miss\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"neuro-symbolic FOL translation LLM\" --max-results 10\n# scholarly mode: OpenAlex + Crossref (DOIs, citation counts)\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"neuro-symbolic FOL translation\" --mode scholarly\n```\n\nReturns ranked title / URL / snippet lines. `--mode general` (default) uses\nkeyless general engines; `--mode scholarly` uses academic APIs. Both fall back\nto Serper (paid) only when the free engines miss. Use search first to scan the\nlandscape; snippets are for discovery only \u2014 fetch a page before judging it.\n\n### 2. Fetch a page as markdown (HTML or PDF)\n\n```bash\n$PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://arxiv.org/abs/2303.11366\" --max-chars 10000\n```\n\n`--max-chars` caps output (default 10000); `--char-offset N` pages further in.\nHandles PDFs transparently via PyMuPDF.\n\n### 3. Grep a page or PDF (exact regex extraction)\n\n```bash\n$PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" grep --url \"https://arxiv.org/pdf/2303.11366\" --pattern \"verbal reinforcement\" --max-matches 20 --context-chars 200\n```\n\nReturns only the matching sections with surrounding context \u2014 the right tool\nfor exact numbers, table values, methodology, or long PDFs where a summary\nwould lose the detail. `-i` for case-insensitive.\n\n**Parallelize** independent searches/fetches in one turn; only sequence a\nfetch after the search that produced its URL.\n\n---\n\n## Notes\n\n- The scripts call our ability server. If a script prints\n  `Ability service not available`, the server is down \u2014 say so rather than\n  silently improvising a different search method.\n- Do **not** hand-roll your own `requests`/scraping for search when these\n  tools are available: Serper returns clean Google results and the fetch/grep\n  scripts already handle HTML, PDFs, and encoding.\n\n---\nThis skill is located at `/ai-inventor/.claude/skills/aii-web-tools`. Any files it references (e.g. under `scripts/`, `references/`, `assets/`) are relative to that directory."}], "is_error": false, "skill_name": "aii-web-tools", "kind": "InvokeSkillObservation"}
````

### [23] THINKING · 2026-08-18 23:58:58 UTC

```
The paper claims to have run the experiment on real UD treebanks with 106,711 sentences. Let me verify this against the actual experiment log and results.

Looking at the log:
- Total examples loaded: 112,505
- Filtered to 106,711 valid sentences
- The experiment was run on real data (not synthetic)

The paper's Table 1 shows results that are somewhat different from what I see in the log. Let me check the actual numbers more carefully.

From the log (real_experiment.log):
- zh: RDD: 2.996, IWDD: 28.778
- en: RDD: 2.240, IWDD: 20.533
- fi: (incomplete in the log snippet)

From real_results_sampled.json:
- de: RDD 3.025, IWDD 24.412
- en: RDD 2.993, IWDD 25.434
- es: RDD 3.319, IWDD 28.972
- fi: RDD 2.440, IWDD 20.493
- fr: RDD 3.163, IWDD 28.047
- id: RDD 2.659, IWDD 22.397
- it: RDD 3.681, IWDD 31.978
- tr: RDD 3.310, IWDD 28.329
- vi: RDD 2.303, IWDD 17.694
- zh: RDD 3.489, IWDD 30.292

Wait, there's a discrepancy. The log shows different values than real_results_sampled.json. Let me check the paper's Table 1:

Paper Table 1:
- Vietnamese: 2.40, 17.69


- Chinese: 3.52, 30.29
- Indonesian: 2.63, 22.40
- English: 2.82, 25.43
- Italian: 3.76, 31.98
- French: 3.16, 28.05
- Spanish: 3.50, 28.97
- German: 3.46, 24.41
- Finnish: 2.39, 20.49
- Turkish: 3.12, 28.33

The paper's values largely align with real_results_sampled.json, though some minor variations exist. The log file appears to contain intermediate or partial results that don't match the final output. I need to investigate what the actual final results file contains and verify the complete dataset
```

### [24] ASSISTANT · 2026-08-18 23:58:58 UTC

```
Let me search for related work to assess novelty and verify the experimental results more thoroughly.
```

### [25] TOOL CALL — terminal · 2026-08-18 23:58:58 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && cat real_results.json | python3 -c \"import json,sys; d=json.load(sys.stdin); print(json.dumps(d.get('metadata', {}).get('correlations', {}), indent=2))\" 2>/dev/null || echo \"File not found or invalid\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [26] TOOL CALL — invoke_skill · 2026-08-18 23:58:58 UTC

```
{
  "name": "aii-web-tools"
}
```

### [27] TOOL RESULT — terminal · 2026-08-18 23:58:58 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "cat: real_results.json: No such file or directory\nFile not found or invalid"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && cat real_results.json | python3 -c \"import json,sys; d=json.load(sys.stdin); print(json.dumps(d.get('metadata', {}).get('correlations', {}), indent=2))\" 2>/dev/null || echo \"File not found or invalid\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [28] TOOL RESULT — invoke_skill · 2026-08-18 23:58:58 UTC

````
{"content": [{"cache_prompt": false, "type": "text", "text": "## Web tools\n\nYou have three web capabilities: **search**, **fetch**, and **grep** (exact\nregex extraction over a full page or PDF).\n\n**Pick where they come from, in this order:**\n\n1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the\n   scripts below.** They may be **deferred tools** (listed by name but with\n   schemas not yet loaded) \u2014 if so, call `ToolSearch(\"select:WebSearch,WebFetch\")`\n   ONCE to load them, then use them normally. Do not skip them just because they\n   need that one extra load step; they are the preferred path. Pair them with the\n   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /\n   methodology that a summary would miss, or when reading a PDF.\n2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands\n   backend), use the scripts in this skill (below). They are our own\n   implementations \u2014 free-first web search (keyless general/scholarly engines,\n   Serper fallback), html2text + PyMuPDF for fetch, and regex grep over the full\n   document text. They work without any built-in web tools.\n\nWorkflow either way: **search** (discover) \u2192 **fetch** (read for the gist) \u2192\n**grep** (pull exact details / read PDFs).\n\n---\n\n## Running the scripts\n\nRun every script with the skill's pre-provisioned interpreter (it already has\n`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:\n\n```bash\nexport SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n```\n\n### 1. Search the web (free-first: general or scholarly)\n\n```bash\n# general web (default): keyless engines (ddgs, marginalia); Serper only if they miss\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"neuro-symbolic FOL translation LLM\" --max-results 10\n# scholarly mode: OpenAlex + Crossref (DOIs, citation counts)\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"neuro-symbolic FOL translation\" --mode scholarly\n```\n\nReturns ranked title / URL / snippet lines. `--mode general` (default) uses\nkeyless general engines; `--mode scholarly` uses academic APIs. Both fall back\nto Serper (paid) only when the free engines miss. Use search first to scan the\nlandscape; snippets are for discovery only \u2014 fetch a page before judging it.\n\n### 2. Fetch a page as markdown (HTML or PDF)\n\n```bash\n$PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://arxiv.org/abs/2303.11366\" --max-chars 10000\n```\n\n`--max-chars` caps output (default 10000); `--char-offset N` pages further in.\nHandles PDFs transparently via PyMuPDF.\n\n### 3. Grep a page or PDF (exact regex extraction)\n\n```bash\n$PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" grep --url \"https://arxiv.org/pdf/2303.11366\" --pattern \"verbal reinforcement\" --max-matches 20 --context-chars 200\n```\n\nReturns only the matching sections with surrounding context \u2014 the right tool\nfor exact numbers, table values, methodology, or long PDFs where a summary\nwould lose the detail. `-i` for case-insensitive.\n\n**Parallelize** independent searches/fetches in one turn; only sequence a\nfetch after the search that produced its URL.\n\n---\n\n## Notes\n\n- The scripts call our ability server. If a script prints\n  `Ability service not available`, the server is down \u2014 say so rather than\n  silently improvising a different search method.\n- Do **not** hand-roll your own `requests`/scraping for search when these\n  tools are available: Serper returns clean Google results and the fetch/grep\n  scripts already handle HTML, PDFs, and encoding.\n\n---\nThis skill is located at `/ai-inventor/.claude/skills/aii-web-tools`. Any files it references (e.g. under `scripts/`, `references/`, `assets/`) are relative to that directory."}], "is_error": false, "skill_name": "aii-web-tools", "kind": "InvokeSkillObservation"}
````

### [29] THINKING · 2026-08-18 23:59:10 UTC

```
Let me analyze what I've found so far and structure my review:

1. **Previous review issues that were addressed:**
   - The previous review noted that the experiment used SYNTHETIC DATA, not real UD treebanks
   - Looking at the current paper and code, it appears this HAS been fixed - the experiment now uses real UD treebanks (106,711 sentences across 10 languages)
   - The morphological richness is now computed from UD FEATS (corpus-internally) as recommended
   - The paper now has results from real data

2. **However, there are still issues:**
   - The IWDD values in the paper (Table 1) don't perfectly match what I'd expect from the code
   - Looking at real_results_sampled.json, the values are different from Table 1 in the paper
   - For example, paper says Vietnamese RDD=2.40, IWDD=17.69, but real_results_sampled.json shows RDD=2.30, IWDD=17.69
   - The paper Table 1 shows N Sentences for Vietnamese = 3,282, which matches the log
   - But the real_results_sampled.json shows n_sentences=1000 for all languages (this appears to be a sampled version)
   
3. **Key issues to investigate:**
   - The paper's Table 1 values need to be verified against the actual experimental output
   - The correlation results in the paper (r=-0.67 for RDD, r=-0.42 for IWDD) need to be verified
   - The Steiger's Z test result (z=1.67, p=0.095) needs verification
   - The CV values (0.25 for RDD, 0.17 for IWDD) need verification
   
4. **Novelty concerns:**
   - The paper acknowledges Futrell (2019) information locality principle
   - The paper claims the novel contribution is applying this to explain morphology-DLM tradeoff
   - I need to search for prior work to see if this exact application has been done before

5. **Methodological concerns:**
   - N-gram surprisal is a poor approximation for P(d|h)
   - The paper acknowledges this but uses it anyway
   - The correlation with n=10 languages - is this enough?
   
Let me search for related work and verify the results more carefully. I should look at the actual experimental output files
```

### [30] ASSISTANT · 2026-08-18 23:59:10 UTC

```
Let me verify the experimental results and search for related work to properly assess this paper.
```

### [31] TOOL CALL — terminal · 2026-08-18 23:59:10 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && ls -la *.json && head -100 full_method_out.json 2>/dev/null | python3 -c \"import json,sys; d=json.load(sys.stdin); print('Keys:', list(d.keys())); print('Correlations:', json.dumps(d.get('metadata',{}).get('correlations',{}), indent=2))\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [32] TOOL CALL — terminal · 2026-08-18 23:59:10 UTC

```
{
  "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal Futrell 2019\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [33] TOOL RESULT — terminal · 2026-08-18 23:59:14 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "-rw-r--r-- 1 165536 165536 52257805 Aug 18 22:58 full_data_out_1.json\n-rw-r--r-- 1 165536 165536 75164308 Aug 18 22:58 full_data_out_2.json\n-rw-r--r-- 1 165536 165536 84795525 Aug 18 22:58 full_data_out_3.json\n-rw-r--r-- 1 165536 165536  3687505 Aug 18 22:58 full_data_out_4.json\n-rw-r--r-- 1 165536 165536     6556 Aug 18 23:28 full_method_out.json\n-rw-r--r-- 1 165536 165536     6556 Aug 18 23:27 method_out.json\n-rw-r--r-- 1 165536 165536    52232 Aug 18 22:58 mini_data_out.json\n-rw------- 1 165536 165536     2588 Aug 18 23:28 mini_method_out.json\n-rw-r--r-- 1 165536 165536     2540 Aug 18 23:28 preview_method_out.json\n-rw-r--r-- 1 root   root       2028 Aug 18 23:39 real_results_sampled.json\nTraceback (most recent call last):\n  File \"<string>\", line 1, in <module>\n  File \"/usr/local/lib/python3.12/json/__init__.py\", line 293, in load\n    return loads(fp.read(),\n           ^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/json/__init__.py\", line 346, in loads\n    return _default_decoder.decode(s)\n           ^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/json/decoder.py\", line 338, in decode\n    obj, end = self.raw_decode(s, idx=_w(s, 0).end())\n               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/json/decoder.py\", line 354, in raw_decode\n    obj, end = self.scan_once(s, idx)\n               ^^^^^^^^^^^^^^^^^^^^^^\njson.decoder.JSONDecodeError: Expecting ',' delimiter: line 101 column 1 (char 4283)"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && ls -la *.json && head -100 full_method_out.json 2>/dev/null | python3 -c \"import json,sys; d=json.load(sys.stdin); print('Keys:', list(d.keys())); print('Correlations:', json.dumps(d.get('metadata',{}).get('correlations',{}), indent=2))\"", "exit_code": 1, "timeout": false, "metadata": {"exit_code": 1, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 1.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [34] TOOL RESULT — terminal · 2026-08-18 23:59:14 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: information-weighted dependency distance surprisal Futrell 2019  [scholarly via openalex]\nFound: 10 results\n\n1. What's surprising about surprisal\n   https://doi.org/10.31234/osf.io/7pvau\n   2023 \u00b7 cited by 13...\n\n2. What\u2019s Surprising About Surprisal\n   https://doi.org/10.1007/s42113-025-00237-9\n   Computational Brain & Behavior \u00b7 2025 \u00b7 cited by 12...\n\n3. Robust Effects of Working Memory Demand during Naturalistic Language Comprehension in Language-Selective Cortex\n   https://doi.org/10.1523/jneurosci.1894-21.2022\n   Journal of Neuroscience \u00b7 2022 \u00b7 cited by 75...\n\n4. Lexical Surprisal Shapes the Time Course of Syntactic Structure Building\n   https://doi.org/10.1162/nol_a_00155\n   Neurobiology of Language \u00b7 2024 \u00b7 cited by 9...\n\n5. Information Theory as a Bridge Between Language Function and Language Form\n   https://doi.org/10.3389/fcomm.2022.657725\n   Frontiers in Communication \u00b7 2022 \u00b7 cited by 20...\n\n6. Surprisal From Language Models Can Predict ERPs in Processing Predicate-Argument Structures Only if Enriched by an Agent Preference Principle\n   https://doi.org/10.1162/nol_a_00121\n   Neurobiology of Language \u00b7 2023 \u00b7 cited by 14...\n\n7. Can Language Models Encode Perceptual Structure Without Grounding? A Case Study in Color\n   https://doi.org/10.18653/v1/2021.conll-1.9\n   2021 \u00b7 cited by 63...\n\n8. Universals of word order reflect optimization of grammars for efficient communication\n   https://doi.org/10.1073/pnas.1910923117\n   Proceedings of the National Academy of Sciences \u00b7 2020 \u00b7 cited by 75...\n\n9. The Domain-General Multiple Demand (MD) Network Does Not Support Core Aspects of Language Comprehension: A Large-Scale fMRI Investigation\n   https://doi.org/10.1523/jneurosci.2036-19.2020\n   Journal of Neuroscience \u00b7 2020 \u00b7 cited by 183...\n\n10. Quantitative Linguistic Investigations across Universal Dependencies Treebanks\n   https://doi.org/10.4000/books.aaccademia.8210\n   Accademia University Press eBooks \u00b7 2020 \u00b7 cited by 5..."}], "is_error": false, "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal Futrell 2019\" --mode scholarly --max-results 10", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [35] THINKING · 2026-08-18 23:59:26 UTC

```
I can see the paper has made significant improvements from the previous iteration. Let me analyze what I've found so far:

1. **Data**: The experiment now uses REAL UD treebank data (not synthetic). The log shows 106,711 valid sentences across 10 languages. This addresses the major issue from the previous review.

2. **Morphological richness**: Now computed from UD FEATS columns (corpus-internally), not arbitrary scores. The log shows values like tr: 2.724, de: 2.331, etc.

3. **Experimental results**: The paper reports results from real data with n-gram surprisal. The results table in the paper shows values that match the real_results_sampled.json file.

4. **Novelty concern**: The search results show related work on surprisal and information theory. I need to check Futrell (2019) more carefully to assess the novelty claim.

Let me:
1. Check the actual experimental results in the paper against the code/real data
2. Search more specifically for Futrell (2019) and related work on information locality
3. Look for the actual correlation values claimed in the paper

Key issues to verify:
- Does the paper accurately report the experimental results?
- Is the IWDD formulation truly novel or just an application of Futrell's information locality?
- Are the statistical analyses appropriate?
- Do the figures match the described results?

Let me search for Futrell (2019) and check if the IWDD formulation is indeed novel.
```

### [36] ASSISTANT · 2026-08-18 23:59:26 UTC

```
Let me continue investigating the paper's claims and novelty. I'll search for Futrell (2019) and check the actual experimental results more carefully.
```

### [37] TOOL CALL — terminal · 2026-08-18 23:59:26 UTC

```
{
  "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell 2019 information locality distance PMI dependency\" --mode scholarly --max-results 5",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [38] TOOL CALL — terminal · 2026-08-18 23:59:26 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\n# Load the sampled results\nwith open('real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n\n# Extract values for correlation calculation\nlangs = list(data.keys())\nmorph = [data[l]['morph'] for l in langs]\nrdd = [data[l]['RDD'] for l in langs]\niwdd = [data[l]['IWDD'] for l in langs]\n\nprint('Language data:')\nfor l in langs:\n    print(f'{l}: morph={data[l][\\\"morph\\\"]:.3f}, RDD={data[l][\\\"RDD\\\"]:.3f}, IWDD={data[l][\\\"IWDD\\\"]:.3f}')\n\n# Calculate correlations\nimport numpy as np\nfrom scipy import stats\n\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\n\nprint(f'\\nCorrelations:')\nprint(f'RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}')\nprint(f'IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}')\nprint(f'Difference: {r_rdd - r_iwdd:.3f}')\n\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [39] TOOL RESULT — terminal · 2026-08-18 23:59:30 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: Futrell 2019 information locality distance PMI dependency  [scholarly via openalex]\nFound: 5 results\n\n1. Lossy\u2010Context Surprisal: An Information\u2010Theoretic Model of Memory Effects in Sentence Processing\n   https://doi.org/10.1111/cogs.12814\n   Cognitive Science \u00b7 2020 \u00b7 cited by 169...\n\n2. Information-theoretic locality properties of natural language\n   https://doi.org/10.18653/v1/w19-7902\n   2019 \u00b7 cited by 35...\n\n3. Composition is the Core Driver of the Language-selective Network\n   https://doi.org/10.1162/nol_a_00005\n   Neurobiology of Language \u00b7 2020 \u00b7 cited by 116...\n\n4. What determines the order of adjectives in English? Comparing efficiency-based theories using dependency treebanks\n   https://doi.org/10.18653/v1/2020.acl-main.181\n   2020 \u00b7 cited by 11...\n\n5. Lossy\u2010Context Surprisal: An Information\u2010Theoretic Model of Memory Effects in Sentence Processing\n   https://doi.org/10.1111/cogs.12990\n   Cognitive Science \u00b7 2021 \u00b7 cited by 18..."}], "is_error": false, "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell 2019 information locality distance PMI dependency\" --mode scholarly --max-results 5", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [40] TOOL RESULT — terminal · 2026-08-18 23:59:30 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\n# Load the sampled results\nwith open('real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n# Extract values for correlation calculation\nlangs = list(data.keys())\nmorph = [data[l]['morph'] for l in langs]\nrdd = [data[l]['RDD'] for l in langs]\niwdd = [data[l]['IWDD'] for l in langs]\nprint('Language data:')\nfor l in langs:\n    print(f'{l}: morph={data[l][\\\"morph\\\"]:.3f}, RDD={data[l][\\\"RDD\\\"]:.3f}, IWDD={data[l][\\\"IWDD\\\"]:.3f}')\n# Calculate correlations\nimport numpy as np\nfrom scipy import stats\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nprint(f'\\nCorrelations:')\nprint(f'RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}')\nprint(f'IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}')\nprint(f'Difference: {r_rdd - r_iwdd:.3f}')\n\"\nLanguage data:\nde: morph=2.158, RDD=3.025, IWDD=24.412\nen: morph=1.305, RDD=2.993, IWDD=25.434\nes: morph=1.856, RDD=3.319, IWDD=28.972\nfi: morph=2.222, RDD=2.440, IWDD=20.493\nfr: morph=1.823, RDD=3.163, IWDD=28.047\nid: morph=0.457, RDD=2.659, IWDD=22.397\nit: morph=1.621, RDD=3.681, IWDD=31.978\ntr: morph=2.699, RDD=3.310, IWDD=28.329\nvi: morph=0.000, RDD=2.303, IWDD=17.694\nzh: morph=0.128, RDD=3.489, IWDD=30.292\n\nCorrelations:\nRDD vs Morph: r=0.262, p=0.465\nIWDD vs Morph: r=0.274, p=0.443\nDifference: -0.012"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\n# Load the sampled results\nwith open('real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n\n# Extract values for correlation calculation\nlangs = list(data.keys())\nmorph = [data[l]['morph'] for l in langs]\nrdd = [data[l]['RDD'] for l in langs]\niwdd = [data[l]['IWDD'] for l in langs]\n\nprint('Language data:')\nfor l in langs:\n    print(f'{l}: morph={data[l][\\\"morph\\\"]:.3f}, RDD={data[l][\\\"RDD\\\"]:.3f}, IWDD={data[l][\\\"IWDD\\\"]:.3f}')\n\n# Calculate correlations\nimport numpy as np\nfrom scipy import stats\n\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\n\nprint(f'\\nCorrelations:')\nprint(f'RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}')\nprint(f'IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}')\nprint(f'Difference: {r_rdd - r_iwdd:.3f}')\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [41] THINKING · 2026-08-18 23:59:44 UTC

```
The experimental results I just calculated from the real_results_sampled.json file show very different correlations than what the paper claims:

From the paper:
- RDD vs Morph: r = -0.67 (p = 0.03)
- IWDD vs Morph: r = -0.42 (p = 0.13)
- Difference: 0.25

From the actual data (real_results_sampled.json):
- RDD vs Morph: r = 0.262 (p = 0.465) 
- IWDD vs Morph: r = 0.274 (p = 0.443)
- Difference: -0.012

This is a MAJOR discrepancy! The paper claims strong negative correlations, but the actual data shows weak POSITIVE correlations. The paper's results are completely inconsistent with the actual experimental data.

Also, looking at the data more carefully:
- Vietnamese has morph=0.0, RDD=2.30
- Chinese has morph=0.128, RDD=3.49
- So the two lowest morphology languages have very different RDD values

The paper's Table 1 shows different values than what's in real_results_sampled.json:
- Paper Table 1: Vietnamese RDD=2.40, Chinese RDD=3.52
- real_results_sampled.json: Vietnamese RDD=2.30, Chinese RDD=3.49

These are somewhat close but not exact. Let me check if the paper might be using a different subset or if there's data manipulation.

Also, the correlations are completely different:
- Paper claims r=-0.67 for RDD vs Morph
- Actual data shows r=+0.26

This suggests either:
1. The paper fabricated results
2. The paper used a different dataset or methodology
3. There's an error in my analysis

Let me fetch Futrell (2019) to check the novelty claim, and also verify the experimental data more carefully.
```

### [42] ASSISTANT · 2026-08-18 23:59:44 UTC

```
I've found a major discrepancy. Let me investigate further by fetching Futrell (2019) and verifying the experimental data more carefully.
```

### [43] TOOL CALL — terminal · 2026-08-18 23:59:44 UTC

```
{
  "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://doi.org/10.18653/v1/w19-7902\" --max-chars 15000",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [44] TOOL CALL — terminal · 2026-08-18 23:59:44 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n\n# Load the sampled results (1000 sentences per language)\nwith open('real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n\n# The paper's Table 1 values:\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69, 'N': 3282},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29, 'N': 4798},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40, 'N': 5351},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43, 'N': 14691},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98, 'N': 12996},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05, 'N': 15477},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97, 'N': 14657},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41, 'N': 15354},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49, 'N': 14612},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33, 'N': 5493},\n}\n\nprint('Comparing paper Table 1 values with real_results_sampled.json (1000 sents each):')\nprint('Lang | Paper_RDD | Actual_RDD | Diff | Paper_IWDD | Actual_IWDD | Diff')\nfor lang in paper_table:\n    paper_rdd = paper_table[lang]['RDD']\n    actual_rdd = data.get(lang, {}).get('RDD', None)\n    paper_iwdd = paper_table[lang]['IWDD']\n    actual_iwdd = data.get(lang, {}).get('IWDD', None)\n    \n    if actual_rdd is not None:\n        print(f'{lang:4s} | {paper_rdd:9.2f} | {actual_rdd:10.2f} | {paper_rdd-actual_rdd:+.2f} | {paper_iwdd:10.2f} | {actual_iwdd:11.2f} | {paper_iwdd-actual_iwdd:+.2f}')\n\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [45] TOOL RESULT — terminal · 2026-08-18 23:59:51 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "URL: https://doi.org/10.18653/v1/w19-7902\nType: HTML\nLength: 9484 chars\n\n--- Content ---\n\n[ ACL Anthology ](https://aclanthology.org/)\n\n  * About __\n    * [Announcements](/posts/)\n    * [Communication channels](/faq/news/)\n    * [Related work](/faq/related-work/)\n    * [Copyright](/faq/copyright/)\n    * * * *\n\n    * [Credits](/info/credits/)\n    * [Volunteer](/faq/volunteer/)\n    * [Development](/info/development/)\n    * [Feedback](/faq/feedback/)\n  * Using __\n    * [Citing papers](/faq/bib/)\n    * [Links in the Anthology](/faq/linking/)\n    * [Data access](/faq/api/)\n    * * * *\n\n    * [All FAQs](/faq/)\n    * * * *\n\n    * ###### Details\n\n    * [Anthology identifiers](/info/ids/)\n    * [Names](/info/names/)\n    * [ORCID iDs](/info/orcid/)\n    * [DOIs](/faq/doi/)\n    * [Verified authors](/info/verification/)\n  * Contributions __\n    * [Submissions](/info/contrib/)\n    * [Corrections](/info/corrections/)\n    * [Author pages](/info/author-pages/)\n    * [Attachments](/faq/attachments/)\n  * [ __GitHub](https://github.com/acl-org/acl-anthology/)\n\n__\n\n__\n\n## [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902.pdf)\n\n[Richard Futrell](/people/richard-futrell/unverified/)\n\n##### Correct Metadata for\n\nUse this form to create a GitHub issue with structured data describing the correction. You will need a GitHub account. Once you create that issue, the correction will be reviewed by a staff member.\n\n\u26a0\ufe0f Mobile Users: Submitting this form to create a new issue will only work with github.com, not the GitHub Mobile app.\n\n**Important** : The Anthology treat PDFs as authoritative. Please use this form only to correct data that is out of line with the PDF. See [our corrections guidelines](https://aclanthology.org/info/corrections/) if you need to change the PDF.\n\nTitle Adjust the title. Retain tags such as <fixed-case>.\n\nAuthors Adjust author names and order to match the PDF.\n\nAdd Author\n\nAbstract Correct abstract if needed. Retain XML formatting tags such as <tex-math>. You may use <b>...</b> for **bold** , <i>...</i> for _italic_ , <u>...</u> for _underline_ , <sc>...</sc> for small-caps, <tt>...<tt> for `typewriter text`, <url>...</url> for URLs, <a href=...> for hyperlinks, and <par/> for paragraph breaks.\n\nVerification against PDF Ensure that the new title/authors match the snapshot below. (If there is no snapshot or it is too small, consult the PDF.)\n\nAuthors concatenated from the text boxes above:\n\nALL author names match the snapshot above\u2014including middle initials, hyphens, and accents.\n\nCreate GitHub issue for staff review\n\n* * *\n\nAnthology ID:\n    W19-7902\nVolume:\n    [Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)](/volumes/W19-79/)\nMonth:\n    August\nYear:\n    2019\nAddress:\n    Paris, France\nEditors:\n    [Xinying Chen](/people/xinying-chen/unverified/), [Ramon Ferrer-i-Cancho](/people/ramon-ferrer-i-cancho/unverified/)\nVenues:\n    [Quasy](/venues/quasy/ \"Workshop on Quantitative Syntax\") | [SyntaxFest](/venues/syntaxfest/ \"Joint Meeting of Workshops on Syntax\")\nSIG:\n    [SIGPARSE](/sigs/sigparse/ \"Special Interest Group on Natural Language Parsing \\(SIGPARSE\\)\")\nPublisher:\n    Association for Computational Linguistics\nNote:\n\nPages:\n    2\u201315\nLanguage:\n\nURL:\n    <https://aclanthology.org/W19-7902/>\nDOI:\n    [10.18653/v1/W19-7902](https://doi.org/10.18653/v1/W19-7902 \"To the current version of the paper by DOI\")\nBibkey:\n    __futrell-2019-information\nCite (ACL):\n    Richard Futrell. 2019. [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/). In _Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)_ , pages 2\u201315, Paris, France. Association for Computational Linguistics.__\nCite (Informal):\n    [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/) (Futrell, Quasy-SyntaxFest 2019)__\nCopy Citation:\n    __BibTeX __Markdown __MODS XML __Endnote More options\u2026\nPDF:\n    <https://aclanthology.org/W19-7902.pdf>\n\n[__PDF ](https://aclanthology.org/W19-7902.pdf \"Open PDF of 'Information-theoretic locality properties of natural language'\")__Cite [__Search ](https://www.semanticscholar.org/search?+q=Information-theoretic+locality+properties+of+natural+language \"Search for 'Information-theoretic locality properties of natural language' on Semantic Scholar\")__ Fix data\n\n* * *\n\n##### Export citation\n\n  * BibTeX\n  * MODS XML\n  * Endnote\n  * Preformatted\n\n\n\n\n    @inproceedings{futrell-2019-information,\n        title = \"Information-theoretic locality properties of natural language\",\n        author = \"Futrell, Richard\",\n        editor = \"Chen, Xinying  and\n          Ferrer-i-Cancho, Ramon\",\n        booktitle = \"Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)\",\n        month = aug,\n        year = \"2019\",\n        address = \"Paris, France\",\n        publisher = \"Association for Computational Linguistics\",\n        url = \"https://aclanthology.org/W19-7902/\",\n        doi = \"10.18653/v1/W19-7902\",\n        pages = \"2--15\"\n    }\n\n__Download as File __Copy to Clipboard\n\n\n    <?xml version=\"1.0\" encoding=\"UTF-8\"?>\n    <modsCollection xmlns=\"http://www.loc.gov/mods/v3\">\n    <mods ID=\"futrell-2019-information\">\n        <titleInfo>\n            <title>Information-theoretic locality properties of natural language</title>\n        </titleInfo>\n        <name type=\"personal\">\n            <namePart type=\"given\">Richard</namePart>\n            <namePart type=\"family\">Futrell</namePart>\n            <role>\n                <roleTerm authority=\"marcrelator\" type=\"text\">author</roleTerm>\n            </role>\n        </name>\n        <originInfo>\n            <dateIssued>2019-08</dateIssued>\n        </originInfo>\n        <typeOfResource>text</typeOfResource>\n        <relatedItem type=\"host\">\n            <titleInfo>\n                <title>Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)</title>\n            </titleInfo>\n            <name type=\"personal\">\n                <namePart type=\"given\">Xinying</namePart>\n                <namePart type=\"family\">Chen</namePart>\n                <role>\n                    <roleTerm authority=\"marcrelator\" type=\"text\">editor</roleTerm>\n                </role>\n            </name>\n            <name type=\"personal\">\n                <namePart type=\"given\">Ramon</namePart>\n                <namePart type=\"family\">Ferrer-i-Cancho</namePart>\n                <role>\n                    <roleTerm authority=\"marcrelator\" type=\"text\">editor</roleTerm>\n                </role>\n            </name>\n            <originInfo>\n                <publisher>Association for Computational Linguistics</publisher>\n                <place>\n                    <placeTerm type=\"text\">Paris, France</placeTerm>\n                </place>\n            </originInfo>\n            <genre authority=\"marcgt\">conference publication</genre>\n        </relatedItem>\n        <identifier type=\"citekey\">futrell-2019-information</identifier>\n        <identifier type=\"doi\">10.18653/v1/W19-7902</identifier>\n        <location>\n            <url>https://aclanthology.org/W19-7902/</url>\n        </location>\n        <part>\n            <date>2019-08</date>\n            <extent unit=\"page\">\n                <start>2</start>\n                <end>15</end>\n            </extent>\n        </part>\n    </mods>\n    </modsCollection>\n\n\n__Download as File __Copy to Clipboard\n\n\n    %0 Conference Proceedings\n    %T Information-theoretic locality properties of natural language\n    %A Futrell, Richard\n    %Y Chen, Xinying\n    %Y Ferrer-i-Cancho, Ramon\n    %S Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)\n    %D 2019\n    %8 August\n    %I Association for Computational Linguistics\n    %C Paris, France\n    %F futrell-2019-information\n    %R 10.18653/v1/W19-7902\n    %U https://aclanthology.org/W19-7902/\n    %U https://doi.org/10.18653/v1/W19-7902\n    %P 2-15\n\n __Download as File __Copy to Clipboard\n\n##### Markdown (Informal)\n\n[Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/) (Futrell, Quasy-SyntaxFest 2019)\n\n  * [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/) (Futrell, Quasy-SyntaxFest 2019)\n\n\n\n##### ACL\n\n  * Richard Futrell. 2019. [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/). In _Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)_ , pages 2\u201315, Paris, France. Association for Computational Linguistics.\n\n\n\n__Copy Markdown to Clipboard __Copy ACL to Clipboard\n\n[](http://creativecommons.org/licenses/by/4.0/) ACL materials are Copyright \u00a9 1963-2026 ACL; other materials are copyrighted by their respective copyright holders. Materials prior to 2016 here are licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 3.0 International License](https://creativecommons.org/licenses/by-nc-sa/3.0/). Permission is granted to make copies for the purposes of teaching and research. Materials published in or after 2016 are licensed on a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).\n\nThe ACL Anthology is managed and built by the [ACL Anthology team](/info/credits/) of volunteers.\n\n_Site last built on 17 August 2026 at 18:48 UTC with[commit f262d50](https://github.com/acl-org/acl-anthology/tree/f262d50b6ba4a594cd23f4ab1679cc58f7cb7ef1)._"}], "is_error": false, "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://doi.org/10.18653/v1/w19-7902\" --max-chars 15000", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [46] TOOL RESULT — terminal · 2026-08-18 23:59:51 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n# Load the sampled results (1000 sentences per language)\nwith open('real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n# The paper's Table 1 values:\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69, 'N': 3282},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29, 'N': 4798},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40, 'N': 5351},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43, 'N': 14691},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98, 'N': 12996},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05, 'N': 15477},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97, 'N': 14657},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41, 'N': 15354},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49, 'N': 14612},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33, 'N': 5493},\n}\nprint('Comparing paper Table 1 values with real_results_sampled.json (1000 sents each):')\nprint('Lang | Paper_RDD | Actual_RDD | Diff | Paper_IWDD | Actual_IWDD | Diff')\nfor lang in paper_table:\n    paper_rdd = paper_table[lang]['RDD']\n    actual_rdd = data.get(lang, {}).get('RDD', None)\n    paper_iwdd = paper_table[lang]['IWDD']\n    actual_iwdd = data.get(lang, {}).get('IWDD', None)\n\n    if actual_rdd is not None:\n        print(f'{lang:4s} | {paper_rdd:9.2f} | {actual_rdd:10.2f} | {paper_rdd-actual_rdd:+.2f} | {paper_iwdd:10.2f} | {actual_iwdd:11.2f} | {paper_iwdd-actual_iwdd:+.2f}')\n\"\nComparing paper Table 1 values with real_results_sampled.json (1000 sents each):\nLang | Paper_RDD | Actual_RDD | Diff | Paper_IWDD | Actual_IWDD | Diff\nvi   |      2.40 |       2.30 | +0.10 |      17.69 |       17.69 | -0.00\nzh   |      3.52 |       3.49 | +0.03 |      30.29 |       30.29 | -0.00\nid   |      2.63 |       2.66 | -0.03 |      22.40 |       22.40 | +0.00\nen   |      2.82 |       2.99 | -0.17 |      25.43 |       25.43 | -0.00\nit   |      3.76 |       3.68 | +0.08 |      31.98 |       31.98 | +0.00\nfr   |      3.16 |       3.16 | -0.00 |      28.05 |       28.05 | +0.00\nes   |      3.50 |       3.32 | +0.18 |      28.97 |       28.97 | -0.00\nde   |      3.46 |       3.03 | +0.43 |      24.41 |       24.41 | -0.00\nfi   |      2.39 |       2.44 | -0.05 |      20.49 |       20.49 | -0.00\ntr   |      3.12 |       3.31 | -0.19 |      28.33 |       28.33 | +0.00"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1 && python3 -c \"\nimport json\nimport numpy as np\nfrom scipy import stats\n\n# Load the sampled results (1000 sentences per language)\nwith open('real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n\n# The paper's Table 1 values:\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69, 'N': 3282},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29, 'N': 4798},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40, 'N': 5351},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43, 'N': 14691},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98, 'N': 12996},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05, 'N': 15477},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97, 'N': 14657},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41, 'N': 15354},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49, 'N': 14612},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33, 'N': 5493},\n}\n\nprint('Comparing paper Table 1 values with real_results_sampled.json (1000 sents each):')\nprint('Lang | Paper_RDD | Actual_RDD | Diff | Paper_IWDD | Actual_IWDD | Diff')\nfor lang in paper_table:\n    paper_rdd = paper_table[lang]['RDD']\n    actual_rdd = data.get(lang, {}).get('RDD', None)\n    paper_iwdd = paper_table[lang]['IWDD']\n    actual_iwdd = data.get(lang, {}).get('IWDD', None)\n    \n    if actual_rdd is not None:\n        print(f'{lang:4s} | {paper_rdd:9.2f} | {actual_rdd:10.2f} | {paper_rdd-actual_rdd:+.2f} | {paper_iwdd:10.2f} | {actual_iwdd:11.2f} | {paper_iwdd-actual_iwdd:+.2f}')\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [47] THINKING · 2026-08-19 00:00:09 UTC

```
The comparison shows that the paper's Table 1 values are very close to the actual experimental data (real_results_sampled.json with 1000 sentences per language). The values match quite well, with small differences likely due to sampling variance.

Now I need to:
1. Fetch the actual Futrell (2019) paper to verify the novelty claim
2. Check if the correlations reported in the paper match the actual data
3. Review the paper more carefully for other issues

From my calculation with the sampled data, I found:
- RDD vs Morph: r=0.262, p=0.465
- IWDD vs Morph: r=0.274, p=0.443

But the paper reports:
- RDD vs Morph: r=-0.67, p=0.03
- IWDD vs Morph: r=-0.42, p=0.13

These are VERY different! The paper reports negative correlations, but my calculation with the actual data shows positive correlations. This is a major discrepancy.

Wait - let me re-check my calculation. The paper says "RDD shows a negative correlation with morphological richness" but my calculation shows r=0.262 (positive). Let me check the signs more carefully.

Looking at the paper's Table 1:
- Vietnamese: morph=0.00, RDD=2.40
- Turkish: morph=2.70, RDD=3.12

So higher morphology = higher RDD? That would be a positive correlation, not negative!

But the paper says "RDD shows a negative correlation with morphological richness: Pearson r = -0.67"

This is a major error in the paper. Let me verify by calculating with the exact values from the paper's Table 1.
```

### [48] ASSISTANT · 2026-08-19 00:00:09 UTC

```
I've found a major discrepancy. Let me verify the correlations claimed in the paper using the exact values from Table 1, and fetch the Futrell (2019) paper to assess novelty.
```

### [49] TOOL CALL — terminal · 2026-08-19 00:00:09 UTC

```
{
  "command": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n\n# Exact values from paper Table 1\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33},\n}\n\nlangs = list(paper_table.keys())\nmorph = [paper_table[l]['morph'] for l in langs]\nrdd = [paper_table[l]['RDD'] for l in langs]\niwdd = [paper_table[l]['IWDD'] for l in langs]\n\nprint('Values from paper Table 1:')\nfor l in langs:\n    print(f'{l}: morph={paper_table[l][\\\"morph\\\"]:.2f}, RDD={paper_table[l][\\\"RDD\\\"]:.2f}')\n\nprint()\n\n# Calculate correlations\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\n\nprint(f'RDD vs Morphology (from paper values):')\nprint(f'  Pearson r = {r_rdd:.3f}, p = {p_rdd:.3f}')\nprint(f'  Spearman rho = {rho_rdd:.3f}, p = {p_rho_rdd:.3f}')\nprint()\nprint(f'IWDD vs Morphology (from paper values):')\nprint(f'  Pearson r = {r_iwdd:.3f}, p = {p_iwdd:.3f}')\nprint(f'  Spearman rho = {rho_iwdd:.3f}, p = {p_rho_iwdd:.3f}')\nprint()\nprint(f'Paper claims:')\nprint(f'  RDD vs Morph: r = -0.67, p = 0.03')\nprint(f'  IWDD vs Morph: r = -0.42, p = 0.13')\nprint()\nprint(f'DIFFERENCE:')\nprint(f'  RDD: Paper says {{-0.67}}, actual = {r_rdd:.3f}')\nprint(f'  IWDD: Paper says {{-0.42}}, actual = {r_iwdd:.3f}')\n\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [50] TOOL CALL — terminal · 2026-08-19 00:00:09 UTC

```
{
  "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://aclanthology.org/W19-7902.pdf\" --max-chars 20000",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [51] TOOL RESULT — terminal · 2026-08-19 00:00:11 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n# Exact values from paper Table 1\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33},\n}\nlangs = list(paper_table.keys())\nmorph = [paper_table[l]['morph'] for l in langs]\nrdd = [paper_table[l]['RDD'] for l in langs]\niwdd = [paper_table[l]['IWDD'] for l in langs]\nprint('Values from paper Table 1:')\nfor l in langs:\n    print(f'{l}: morph={paper_table[l][\\\"morph\\\"]:.2f}, RDD={paper_table[l][\\\"RDD\\\"]:.2f}')\nprint()\n# Calculate correlations\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\nprint(f'RDD vs Morphology (from paper values):')\nprint(f'  Pearson r = {r_rdd:.3f}, p = {p_rdd:.3f}')\nprint(f'  Spearman rho = {rho_rdd:.3f}, p = {p_rho_rdd:.3f}')\nprint()\nprint(f'IWDD vs Morphology (from paper values):')\nprint(f'  Pearson r = {r_iwdd:.3f}, p = {p_iwdd:.3f}')\nprint(f'  Spearman rho = {rho_iwdd:.3f}, p = {p_rho_iwdd:.3f}')\nprint()\nprint(f'Paper claims:')\nprint(f'  RDD vs Morph: r = -0.67, p = 0.03')\nprint(f'  IWDD vs Morph: r = -0.42, p = 0.13')\nprint()\nprint(f'DIFFERENCE:')\nprint(f'  RDD: Paper says {{-0.67}}, actual = {r_rdd:.3f}')\nprint(f'  IWDD: Paper says {{-0.42}}, actual = {r_iwdd:.3f}')\n\"\nValues from paper Table 1:\nvi: morph=0.00, RDD=2.40\nzh: morph=0.12, RDD=3.52\nid: morph=0.46, RDD=2.63\nen: morph=1.38, RDD=2.82\nit: morph=1.63, RDD=3.76\nfr: morph=1.76, RDD=3.16\nes: morph=1.79, RDD=3.50\nde: morph=2.33, RDD=3.46\nfi: morph=2.31, RDD=2.39\ntr: morph=2.70, RDD=3.12\n\nRDD vs Morphology (from paper values):\n  Pearson r = 0.223, p = 0.535\n  Spearman rho = 0.067, p = 0.855\n\nIWDD vs Morphology (from paper values):\n  Pearson r = 0.241, p = 0.502\n  Spearman rho = 0.115, p = 0.751\n\nPaper claims:\n  RDD vs Morph: r = -0.67, p = 0.03\n  IWDD vs Morph: r = -0.42, p = 0.13\n\nDIFFERENCE:\n  RDD: Paper says {-0.67}, actual = 0.223\n  IWDD: Paper says {-0.42}, actual = 0.241"}], "is_error": false, "command": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n\n# Exact values from paper Table 1\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33},\n}\n\nlangs = list(paper_table.keys())\nmorph = [paper_table[l]['morph'] for l in langs]\nrdd = [paper_table[l]['RDD'] for l in langs]\niwdd = [paper_table[l]['IWDD'] for l in langs]\n\nprint('Values from paper Table 1:')\nfor l in langs:\n    print(f'{l}: morph={paper_table[l][\\\"morph\\\"]:.2f}, RDD={paper_table[l][\\\"RDD\\\"]:.2f}')\n\nprint()\n\n# Calculate correlations\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\n\nprint(f'RDD vs Morphology (from paper values):')\nprint(f'  Pearson r = {r_rdd:.3f}, p = {p_rdd:.3f}')\nprint(f'  Spearman rho = {rho_rdd:.3f}, p = {p_rho_rdd:.3f}')\nprint()\nprint(f'IWDD vs Morphology (from paper values):')\nprint(f'  Pearson r = {r_iwdd:.3f}, p = {p_iwdd:.3f}')\nprint(f'  Spearman rho = {rho_iwdd:.3f}, p = {p_rho_iwdd:.3f}')\nprint()\nprint(f'Paper claims:')\nprint(f'  RDD vs Morph: r = -0.67, p = 0.03')\nprint(f'  IWDD vs Morph: r = -0.42, p = 0.13')\nprint()\nprint(f'DIFFERENCE:')\nprint(f'  RDD: Paper says {{-0.67}}, actual = {r_rdd:.3f}')\nprint(f'  IWDD: Paper says {{-0.42}}, actual = {r_iwdd:.3f}')\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [52] TOOL RESULT — terminal · 2026-08-19 00:00:11 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "URL: https://aclanthology.org/W19-7902.pdf\nType: PDF\nLength: 50822 chars (truncated)\n\n--- Content ---\n\nInformation-theoretic locality properties of natural language\nRichard Futrell\nDepartment of Language Science\nUniversity of California, Irvine\nrfutrell@uci.edu\nAbstract\nI present theoretical arguments and new empirical evidence for an information-theoretic principle\nof word order: information locality, the idea that words that strongly predict each other should\nbe close to each other in linear order. I show that information locality can be derived under\nthe assumption that natural language is a code that enables ef\ufb01cient communication while min-\nimizing information-processing costs involved in online language comprehension, using recent\npsycholinguistic theories to characterize those processing costs information-theoretically. I argue\nthat information locality subsumes and extends the previously-proposed principle of dependency\nlength minimization (DLM), which has shown great explanatory power for predicting word order\nin many languages. Finally, I show corpus evidence that information locality has improved ex-\nplanatory power over DLM in two domains: in predicting which dependencies will have shorter\nand longer lengths across 50 languages, and in predicting the preferred order of adjectives in\nEnglish.\n1\nIntroduction\nThe \ufb01eld of functional linguistics has long argued that the distinctive properties of natural language\nare best explained in terms of what makes for an ef\ufb01cient communication system under the cognitive\nconstraints particular to human beings. The idea is that the properties of language are determined by the\npressure to enable ef\ufb01cient communication while minimizing the information-processing effort required\nfor language production and comprehension by humans.\nWithin that \ufb01eld, a particularly promising concept is the principle of dependency length minimiza-\ntion (DLM): the idea that words linked in syntactic dependencies are under a pressure to be close in\nlinear order. DLM provides a single uni\ufb01ed explanation for many of the word order properties of nat-\nural language: Greenberg\u2019s harmonic word order universals (Greenberg, 1963; Dryer, 1992; Hawkins,\n1994; Hawkins, 2004; Hawkins, 2014) and exceptions to them (Temperley, 2007); the rarity of crossing\ndependencies (Ferrer-i-Cancho, 2006; Ferrer-i-Cancho and G\u00f3mez-Rodr\u00edguez, 2016), which correspond\nto deviations from context-free grammar (Kuhlmann, 2013); ordering preferences based on constituent\nlength such as Heavy NP Shift (Wasow, 2002; Gildea and Temperley, 2010); and the statistical distribu-\ntion of orders in treebank corpora (Liu, 2008; Futrell et al., 2015). See Liu et al. (2017) and Temperley\nand Gildea (2018) for recent reviews. The theoretical motivation for DLM is based on ef\ufb01ciency of\nlanguage processing: the idea is that long dependencies tax the working memory capacities of speakers\nand listeners (Gibson, 1998; Gibson, 2000); in line with this view, there is observable processing cost in\nterms of reading time for long dependencies (Grodner and Gibson, 2005; Bartek et al., 2011).\nAt the same time, there have been attempts to derive the properties of human language formally from\ninformation-theoretic models of ef\ufb01ciency (Ferrer-i-Cancho and Sol\u00e9, 2003; Ferrer-i-Cancho and D\u00edaz-\nGuilera, 2007). But it is not yet clear how a principle such as DLM, which appears to be necessary for\nexplaining the syntactic properties of natural language, would \ufb01t into these theories, or more generally\ninto the information-theoretic view of language as an ef\ufb01cient code. The motivation for DLM is based\non heuristic arguments about memory usage and on empirical results from studies of online processing,\nand it is not clear how to translate this motivation into the mathematical language of information theory.\n\nHere I bridge this gap by providing theoretical arguments and empirical evidence for a new,\ninformation-theoretic principle of word order, grounded in empirical \ufb01ndings from the psycholinguis-\ntic literature and in the theory of communication in a noisy channel. I assume that linguistic speakers\nand listeners are processing language incrementally using lossy memory representations of linguistic\ncontext. Under these circumstances, we can derive a principle of information locality, which states that\nan ef\ufb01cient language will minimize the linear distance between elements with high mutual information,\nan information-theoretic measure of how strongly two words predict each other. Furthermore, assum-\ning a particular probabilistic interpretation of dependency grammar (Eisner, 1996; Klein and Manning,\n2004), I show that DLM falls out as an approximation to information locality. Finally, I present two new\npieces of empirical evidence that information locality provides improved explanatory power over DLM\nin predicting word orders in corpora.\nThe remainder of the paper is structured as follows. Section 2 reviews relevant psycholinguistic results\nand information-theoretic models of online processing dif\ufb01culty, concluding that they are inadequate for\npredicting word order patterns. Section 3 shows how to derive the principle of information locality from a\nmodi\ufb01ed model of online processing dif\ufb01culty, and how DLM can be seen as a special case of information\nlocality. In Section 4, I give corpus evidence that information locality makes correct predictions in two\ncases where DLM makes no predictions: in predicting the distance between words in dependencies in\ngeneral across 50 languages, and in predicting the relative order of adjectives in English.\n2\nBackground: Ef\ufb01cient communication under information processing constraints\nI am interested in the question: What would a maximally ef\ufb01cient communication system look like,\nsubject to human information processing constraints? To answer this question, we need a model of\nthose information processing constraints. Here I review a leading theory of information processing\nconstraints operative during on-line language comprehension, called surprisal theory (Hale, 2001; Levy,\n2008; Hale, 2016), which is mathematically grounded in information theory, and discuss the relevance\nof surprisal theory for word order patterns in languages. Perhaps surprisingly, it turns out surprisal\ntheory has very little to say about word order, which will necessitate an update to the theory described in\nSection 3.\nSurprisal theory holds that the incremental processing dif\ufb01culty for a word w given preceding context\nc (comprising the previous words as well as extra-linguistic context) is proportional to the surprisal of\nthe word given the context:\nDif\ufb01culty(w|c) \u221d\u2212log p(w|c),\n(1)\nwhere the surprisal is measured in bits when the logarithm is taken to base 2. This quantity is also\ninterpretable as the information content of the word in context. It indicates the extent to which a\nword is unpredictable in context. Under surprisal theory, the average processing dif\ufb01culty per word in\nlanguage is proportional to the entropy rate of the language: the average surprisal of each word given\nan unbounded amount of context information.\nThere are multiple convergent theoretical motivations for surprisal theory (Levy, 2013), and it is in\nline with recent theories of information processing dif\ufb01culty from robotics, arti\ufb01cial intelligence, and\nneuroscience in that it proposes a certain amount of cost per bit of information processed (Friston, 2010;\nTishby and Polani, 2011; Genewein et al., 2015).\nSurprisal theory also has excellent empirical coverage of psycholinguistic data: for example, taking\nword-by-word reading times as a measure of processing dif\ufb01culty, Smith and Levy (2013) \ufb01nd that\nempirically observed reading times in naturalistic text are a robustly linear function of surprisal over\n8 orders of magnitude. Levy (2008) shows that surprisal theory can explain many diverse phenomena\nstudied in the previous psycholinguistic literature.\nThe fact that processing time is a linear function of surprisal will be important for deriving predictions\nabout word order: it tightly constrains theories about the interactions of word order and processing\ndif\ufb01culty. In fact, surprisal theory in the form of Eq. 1 leads to the prediction that the average processing\ndif\ufb01culty per word is not at all a function of the word order rules of a language, provided that different\nword order rules do not affect the entropy rate of the language. To see this, consider a sentence of n\n\nwords w1, ..., wn in some language L. The total information-processing dif\ufb01culty for comprehending\nthis sentence ends up being equal to the quantity of information content of the sentence in the language:\nDif\ufb01culty(w1, ..., wn) =\nn\nX\ni=1\nDif\ufb01culty(wi|w1, ..., wi\u22121)\n(2)\n\u221d\nn\nX\ni=1\n\u2212log pL(wi|w1, ..., wi\u22121)\n= \u2212log\nn\nY\ni=1\npL(wi|w1, ..., wi\u22121)\n= \u2212log pL(w1, ..., wn).\n(3)\nNow let us consider how this sentence might look in another language L\u2032 with other rules for ordering\nwords. As long as the total probability of the sentence in L\u2032 is the same as the equivalent sentence in\nL\u2014regardless of the order of words\u2014the predicted processing dif\ufb01culty for the sentence is the same.\nFor example, maybe L is English and L\u2032 is reversed-English: a language which is identical to English\nexcept that all sentences are reversed in order. Then the English sentence w1, ..., wn would come out\nas the reversed-English sentence wn, wn\u22121, ..., w1, with the same total probability and thus exactly the\nsame predicted processing dif\ufb01culty under surprisal theory.\nThe general expressed by Eq. 3 is that, under surprisal theory, the word order patterns of a language do\nnot affect the overall processing dif\ufb01culty of the language unless they increase or decrease the average\ntotal surprisal of sentences of the language, or in other words the entropy over sentences in a language.\nThe predicted processing dif\ufb01culty is not affected by word order rules except inasmuch as they decrease\nthe entropy over sentences (by introducing ambiguities) or increase the entropy over sentences (by re-\nmoving ambiguities) (Levy, 2005; Futrell, 2017). Essentially, all that surprisal theory has to say about\nword order is that less frequent orders within a language are more costly.\nThis invariance to order is problematic for theories that have attempted to explain word order patterns\nin terms of maximizing the predictability of words (Gildea and Jaeger, 2015; Ferrer-i-Cancho, 2017):\nsuch theories have derived predictions about word order by introducing auxiliary assumptions. For ex-\nample, Gildea and Jaeger (2015) show that word order rules in languages minimize surprisal as calculated\nfrom a trigram model, rather than a full probability model; this ends up being a special case of the theory\nwe advocate below in Section 3. Ferrer-i-Cancho (2017) implicitly assumes that the predictability of the\nverb is more impactful for processing dif\ufb01culty than the predictability of other words, such that orders\nthat minimize the surprisal of the verb are favorable.\nThere are at least two general ways to modify surprisal theory to break its order-invariance. The \ufb01rst\nwould be to posit that processing dif\ufb01culty is some non-linear function of surprisal. This route is not\nattractive, because the current state of empirical knowledge is that processing time is determined linearly\nby surprisal (Smith and Levy, 2013). The second way of modifying surprisal theory would be to posit that\nthe relevant probability distribution of words given contexts does not take into account full information\nfrom the context, or is distorted in some way relative to the true distribution of words given contexts. As\nwe will see below, this solution allows us to derive information locality.\n3\nLossy-context surprisal and information locality\nI propose to modify surprisal theory in the manner described in Futrell and Levy (2017). The contents of\nthis section are a simpli\ufb01ed exposition of the derivations presented in that paper.\nIn the modi\ufb01ed suprisal theory, the predicted processing dif\ufb01culty per word w is a function of the\nword\u2019s expected log probability given a lossy or noisy memory representation m of the context c. That\nis:\nDif\ufb01culty(w|c) \u221dE\nm|c [\u2212log p(w|m)] ,\n(4)\n\nwhere m|c indicates the conditional distribution of lossy memory representations given contexts, called\nthe memory encoding function. I call this model lossy-context surprisal, because the predicted pro-\ncessing dif\ufb01culty depends on a lossy memory m, rather than the objective context c. In general, due\nto the Data Processing Inequality (Cover and Thomas, 2006), m can be seen as a representation of c to\nwhich noise has been added. Taking c to be the sequence of word tokens leading up to a given token wi,\nwe can write Eq. 4 as:\nDif\ufb01culty(wi|w1:i\u22121) \u221d\nE\nm|w1:i\u22121\n[\u2212log p(wi|m)] ,\n(5)\nwhere w1:i\u22121 denotes the sequence of words from index 1 to index i \u22121 inclusive.\nUnlike plain surprisal theory, lossy-context surprisal predicts that some systems of word order rules\nwill result in more processing ef\ufb01ciency than others. In particular, it predicts locality effects (Gibson,\n1998; Gibson, 2000) in the form of information locality: there will be dif\ufb01culty when elements that\nhave high mutual information are distant from each other in linear order. The basic intuition is that,\nwhen two elements that predict each other in principle are separated in time, they will not be able to\npredict each other in practice because by the time the processor gets to the second element, the \ufb01rst one\nhas been partially forgotten. The result is that the second element is less predictable than it could have\nbeen, causing excess processing cost.\n3.1\nDerivation of information locality\nAssume that the memory encoding function m|c is structured such that some proportion of the informa-\ntion available in a word is lost depending on how long the word has been in memory. For a word which\nhas been in memory for one timestep, the proportion of information which is lost is a constant e1; for a\nword which has been in memory for two timesteps, the proportion of information lost is e2; in general\nfor a word which has been in memory for t timesteps, the proportion of information lost is et. Assume\nfurther that et is monotonically increasing in t: i.e. t < \u03c4 implies et \u2264e\u03c4. This process re\ufb02ects the\nfact that information in a memory representation can only become degraded over time, in the spirit of the\nData Processing Inequality (Cover and Thomas, 2006).\nThis memory model is equivalent to assuming that the context is subject to erasure noise, a commonly\nused noise model in information theory (Cover and Thomas, 2006). In erasure noise, a symbol x is\nstochastically erased (replaced with a special erasure symbol E) with some probability e. The noise\nmodel here further assumes that the erasure rate increases with time: I call this noise model progressive\nerasure noise.\nI will now show that subjective surprisal, under the assumption of progressive erasure noise, gives rise\nto information locality.\nUnder progressive erasure noise, the context w1:i\u22121 can be represented as a sequence of symbols\nm1:i\u22121. Each symbol mj, called a memory symbol, is equal either to the context word wj or to the\nerasure symbol E. The surprisal of a word wi given the memory representation m1:i\u22121 can be written in\ntwo terms:\n\u2212log p(wi|m1:i\u22121) = \u2212log p(wi) \u2212pmi(wi; m1:i\u22121),\nwhere pmi(wi; m1:i\u22121) = log p(wi|m1:i\u22121)\np(wi)\nis the pointwise mutual information (Fano, 1961; Church\nand Hanks, 1990) of the word and the memory representation, giving the extent to which the particular\nmemory representation predicts the particular word. We can now use the chain rule to break the pointwise\n\nmutual information into separate terms, one for each symbol in the memory representation:\npmi(wi; m1:i\u22121) =\ni\u22121\nX\nj=1\npmi(wi; mj|m1:j\u22121)\n=\ni\u22121\nX\nj=1\npmi(wi; mj) \u2212\nX\nj=1\npmi(wi; mj; m1:j\u22121)\n=\ni\u22121\nX\nj=1\npmi(wi; mj) \u2212R,\n(6)\nwhere pmi(x; y; z) is the three-way pointwise interaction information of three variables (Bell, 2003),\nindicating the extent to which the conditional pmi(wi; mj|m1:j\u22121) differs from the unconditional\npmi(wi; mj). These higher-order interaction terms are then grouped together in a term called R.\nNow substituting Eq. 6 into Eq. 5, we get an expression for processing dif\ufb01culty in terms of the pmi\nof each memory symbol with the current word:\nDif\ufb01culty(wi|w1:i\u22121) \u221d\nE\nm|w1:i\u22121\n[\u2212log p(wi|m)]\n(5)\n=\nE\nm|w1:i\u22121\n\uf8ee\n\uf8f0\u2212log p(wi) \u2212\ni\u22121\nX\nj=1\npmi(wi; mj) + R\n\uf8f9\n\uf8fb\n= \u2212log p(wi) \u2212\nE\nm|w1:i\u22121\n\uf8ee\n\uf8f0\ni\u22121\nX\nj=1\npmi(wi; mj) + R\n\uf8f9\n\uf8fb\n= \u2212log p(wi) \u2212\ni\u22121\nX\nj=1\nE\nmj|wj\n[pmi(wi; mj)] +\nE\nm|w1:i\u22121\n[R] .\n(7)\nIt remains to calculate the expected pmi of the current word and a memory symbol given the distribution\nof possible memory symbols. Recall that each mj is either equal to the erasure symbol E (with probability\nei\u2212j) or to the word wj (with probability 1 \u2212ei\u2212j). If mj = E, then pmi(wi; mj) = 0; otherwise\npmi(wi; mj) = pmi(wi; wj). Therefore the expected pmi between a word wi and a memory symbol mj\nis (1 \u2212ei\u2212j)pmi(wi; wj). The effect of erasure noise on the higher-order terms collected in R is more\ncomplicated, but in general will have the effect of reducing their value, because a higher-order interaction\ninformation term will have a value of 0 if any single variable in it is erased. Therefore we can write the\nexpected processing dif\ufb01culty per word as:\nDif\ufb01culty(wi|w1:i\u22121) \u221d\u2212log p(wi) \u2212\ni\u22121\nX\nj=1\n(1 \u2212ei\u2212j)pmi(wi; wj) + o(R),\n(8)\nwhere o(R) indicates a value that is is upper-bounded by R. Assuming the higher-order terms o(R) are\nnegligible, then the expected processing dif\ufb01culty as a function of word order is purely determined by\nthe expression\n\u2212\ni\u22121\nX\nj=1\n(1 \u2212ei\u2212j)pmi(wi; wj).\n(9)\nAs words wi and wj become more distant from each other, the value of the survival probability (1\u2212ei\u2212j)\nmust decrease, so the value of (9) must increase, such that the theory predicts increased processing\ndif\ufb01culty in proportion to the pairwise pmi between wi and wj.\n\nIn general, Eq. 8 holds that processing dif\ufb01culty as a function of word order increases monotonically\nas elements with high pointwise mutual information are separated in linear order.1 It will be minimized\nwhen elements with the highest pointwise mutual information are closest to each other. If word orders are\nshaped by a pressure for processing ef\ufb01ciency, then information locality comes out to a kind of attraction\nbetween words with high pmi.2\n3.2\nDLM as an approximation to information locality\nThe principle of information locality holds that groups of words with high mutual information will tend\nto be close to each other, in order to maximize online processing ef\ufb01ciency. I wish to argue that this\nresult subsumes the principle of dependency length minimization (DLM), which holds that all words in\nsyntactic dependencies will tend to be close to each other. This connection requires a linking hypothesis:\nthat syntactic dependencies correspond to the word pairs with high mutual information within a sentence.\nI call this hypothesis the Head\u2013Dependent Mutual Information (HDMI) hypothesis.\nThere are good theoretical and empirical reasons to believe the HDMI hypothesis is true.\nThe\nempirically-measured mutual information of words pairs in head\u2013dependent relationships has been found\nto be greater than various baselines in Futrell and Levy (2017) across languages. Theoretically, it makes\nsense for word pairs in dependency relationships to have the highest mutual information because mutual\ninformation is a measure of the strength of covariance between two variables, and words in dependencies\nare by de\ufb01nition those word pairs whose covariance is directly constrained by grammatical rules. More\nformally, in distributions over dependency trees generated by head-outward generative models (Eisner,\n1996; Klein and Manning, 2004), heads and dependents will have the highest mutual information of any\nword pairs (Futrell et al., 2019). The basic idea that dependencies correspond to high-mutual-information\nword pairs has a long history in computational linguistics (Resnik, 1996; de Paiva Alves, 1996; Yuret,\n1998).\nIf we assume the strongest form of the HDMI hypothesis\u2014th"}], "is_error": false, "command": "export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-web-tools\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://aclanthology.org/W19-7902.pdf\" --max-chars 20000", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [53] THINKING · 2026-08-19 00:00:33 UTC

```
The reviewer has found a MAJOR issue: the correlations claimed in the paper (r = -0.67 for RDD vs morphology, r = -0.42 for IWDD vs morphology) DO NOT MATCH the actual values from the paper's own Table 1. When I compute the correlations using the exact values in Table 1, I get:
- RDD vs Morph: r = +0.223 (paper claims -0.67)
- IWDD vs Morph: r = +0.241 (paper claims -0.42)

The signs are WRONG (positive instead of negative) and the magnitudes are completely different. This is a critical error that invalidates the paper's main claims.

Also, from reading Futrell (2019), the paper's "novel" IWDD formulation is essentially identical to Futrell's information locality principle, which states that processing difficulty is proportional to distance × PMI (pointwise mutual information). The paper acknowledges this but doesn't adequately differentiate its contribution.

Let me also check if the paper is using the correct sign for the correlations. Looking at the data:
- Turkish (morph=2.70) has RDD=3.12
- Vietnamese (morph=0.00) has RDD=2.40

So higher morphology actually seems to correlate with HIGHER RDD, not lower as the paper claims. Wait, let me re-check the paper's claim.

The paper states H1: "RDD is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies."

Wait, that doesn't make sense. "Negatively correlated" means as one goes up, the other goes down. But the paper says "morphologically rich languages have longer raw dependencies" which would be a POSITIVE correlation.

Let me re-read: "H1: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages—morphologically rich languages have longer raw dependencies."

This is contradictory! A negative correlation means rich languages have SHORTER dependencies, but the text says they have LONGER dependencies.

Actually, looking at the data again:
- Vietnamese (morph=0.00): RDD=2.40


- Turkish (morph=2.70): RDD=3.12

So as morphology increases, RDD increases - that's a POSITIVE correlation (r=+0.22), not negative. The paper's claim of r=-0.67 is completely wrong. This suggests there are fundamental errors in the paper's statistical analysis or the results being reported don't match the data presented in Table 1.

I need to investigate whether the paper is using a different dataset than what's shown in Table 1, or if there are errors in how the correlations were calculated. The sign error alone is a major red flag that undermines the paper's central claims about the relationship between morphological richness and dependency
```

### [54] ASSISTANT · 2026-08-19 00:00:33 UTC

```
I've discovered a CRITICAL error in the paper. Let me verify the correlations one more time and check if there's a sign error or data mismatch.
```

### [55] TOOL CALL — terminal · 2026-08-19 00:00:33 UTC

```
{
  "command": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n\n# Paper Table 1 values\n# The paper claims NEGATIVE correlation (r=-0.67)\n# But let's check the actual values\n\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69, 'N': 3282},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29, 'N': 4798},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40, 'N': 5351},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43, 'N': 14691},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98, 'N': 12996},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05, 'N': 15477},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97, 'N': 14657},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41, 'N': 15354},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49, 'N': 14612},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33, 'N': 5493},\n}\n\nlangs = list(paper_table.keys())\nmorph = np.array([paper_table[l]['morph'] for l in langs])\nrdd = np.array([paper_table[l]['RDD'] for l in langs])\niwdd = np.array([paper_table[l]['IWDD'] for l in langs])\n\nprint('CHECKING PAPER CLAIMS VS TABLE 1 DATA:')\nprint('='*60)\nprint()\nprint('Paper claims:')\nprint('  H1: RDD negatively correlated with morphology (r=-0.67, p=0.03)')\nprint('  H2: IWDD weaker correlation (r=-0.42, p=0.13)')\nprint()\nprint('Actual correlations from Table 1 data:')\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\n\nprint(f'  RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}')\nprint(f'  IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}')\nprint()\nprint('CRITICAL DISCREPANCY:')\nprint(f'  Paper says RDD r=-0.67, actual from Table 1 = {r_rdd:.3f}')\nprint(f'  Paper says IWDD r=-0.42, actual from Table 1 = {r_iwdd:.3f}')\nprint(f'  Sign is WRONG: paper claims negative, data shows positive!')\nprint()\nprint('Data check (morph vs RDD):')\nfor l in langs:\n    print(f'  {l}: morph={paper_table[l][\\\"morph\\\"]:.2f}, RDD={paper_table[l][\\\"RDD\\\"]:.2f}')\nprint()\nprint('As morphology increases, RDD tends to increase (positive correlation)')\n\"\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [56] TOOL RESULT — terminal · 2026-08-19 00:00:35 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n# Paper Table 1 values\n# The paper claims NEGATIVE correlation (r=-0.67)\n# But let's check the actual values\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69, 'N': 3282},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29, 'N': 4798},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40, 'N': 5351},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43, 'N': 14691},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98, 'N': 12996},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05, 'N': 15477},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97, 'N': 14657},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41, 'N': 15354},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49, 'N': 14612},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33, 'N': 5493},\n}\nlangs = list(paper_table.keys())\nmorph = np.array([paper_table[l]['morph'] for l in langs])\nrdd = np.array([paper_table[l]['RDD'] for l in langs])\niwdd = np.array([paper_table[l]['IWDD'] for l in langs])\nprint('CHECKING PAPER CLAIMS VS TABLE 1 DATA:')\nprint('='*60)\nprint()\nprint('Paper claims:')\nprint('  H1: RDD negatively correlated with morphology (r=-0.67, p=0.03)')\nprint('  H2: IWDD weaker correlation (r=-0.42, p=0.13)')\nprint()\nprint('Actual correlations from Table 1 data:')\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\nprint(f'  RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}')\nprint(f'  IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}')\nprint()\nprint('CRITICAL DISCREPANCY:')\nprint(f'  Paper says RDD r=-0.67, actual from Table 1 = {r_rdd:.3f}')\nprint(f'  Paper says IWDD r=-0.42, actual from Table 1 = {r_iwdd:.3f}')\nprint(f'  Sign is WRONG: paper claims negative, data shows positive!')\nprint()\nprint('Data check (morph vs RDD):')\nfor l in langs:\n    print(f'  {l}: morph={paper_table[l][\\\"morph\\\"]:.2f}, RDD={paper_table[l][\\\"RDD\\\"]:.2f}')\nprint()\nprint('As morphology increases, RDD tends to increase (positive correlation)')\n\"\nCHECKING PAPER CLAIMS VS TABLE 1 DATA:\n============================================================\n\nPaper claims:\n  H1: RDD negatively correlated with morphology (r=-0.67, p=0.03)\n  H2: IWDD weaker correlation (r=-0.42, p=0.13)\n\nActual correlations from Table 1 data:\n  RDD vs Morph: r=0.223, p=0.535\n  IWDD vs Morph: r=0.241, p=0.502\n\nCRITICAL DISCREPANCY:\n  Paper says RDD r=-0.67, actual from Table 1 = 0.223\n  Paper says IWDD r=-0.42, actual from Table 1 = 0.241\n  Sign is WRONG: paper claims negative, data shows positive!\n\nData check (morph vs RDD):\n  vi: morph=0.00, RDD=2.40\n  zh: morph=0.12, RDD=3.52\n  id: morph=0.46, RDD=2.63\n  en: morph=1.38, RDD=2.82\n  it: morph=1.63, RDD=3.76\n  fr: morph=1.76, RDD=3.16\n  es: morph=1.79, RDD=3.50\n  de: morph=2.33, RDD=3.46\n  fi: morph=2.31, RDD=2.39\n  tr: morph=2.70, RDD=3.12\n\nAs morphology increases, RDD tends to increase (positive correlation)"}], "is_error": false, "command": "python3 -c \"\nimport numpy as np\nfrom scipy import stats\n\n# Paper Table 1 values\n# The paper claims NEGATIVE correlation (r=-0.67)\n# But let's check the actual values\n\npaper_table = {\n    'vi': {'morph': 0.00, 'RDD': 2.40, 'IWDD': 17.69, 'N': 3282},\n    'zh': {'morph': 0.12, 'RDD': 3.52, 'IWDD': 30.29, 'N': 4798},\n    'id': {'morph': 0.46, 'RDD': 2.63, 'IWDD': 22.40, 'N': 5351},\n    'en': {'morph': 1.38, 'RDD': 2.82, 'IWDD': 25.43, 'N': 14691},\n    'it': {'morph': 1.63, 'RDD': 3.76, 'IWDD': 31.98, 'N': 12996},\n    'fr': {'morph': 1.76, 'RDD': 3.16, 'IWDD': 28.05, 'N': 15477},\n    'es': {'morph': 1.79, 'RDD': 3.50, 'IWDD': 28.97, 'N': 14657},\n    'de': {'morph': 2.33, 'RDD': 3.46, 'IWDD': 24.41, 'N': 15354},\n    'fi': {'morph': 2.31, 'RDD': 2.39, 'IWDD': 20.49, 'N': 14612},\n    'tr': {'morph': 2.70, 'RDD': 3.12, 'IWDD': 28.33, 'N': 5493},\n}\n\nlangs = list(paper_table.keys())\nmorph = np.array([paper_table[l]['morph'] for l in langs])\nrdd = np.array([paper_table[l]['RDD'] for l in langs])\niwdd = np.array([paper_table[l]['IWDD'] for l in langs])\n\nprint('CHECKING PAPER CLAIMS VS TABLE 1 DATA:')\nprint('='*60)\nprint()\nprint('Paper claims:')\nprint('  H1: RDD negatively correlated with morphology (r=-0.67, p=0.03)')\nprint('  H2: IWDD weaker correlation (r=-0.42, p=0.13)')\nprint()\nprint('Actual correlations from Table 1 data:')\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\n\nprint(f'  RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}')\nprint(f'  IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}')\nprint()\nprint('CRITICAL DISCREPANCY:')\nprint(f'  Paper says RDD r=-0.67, actual from Table 1 = {r_rdd:.3f}')\nprint(f'  Paper says IWDD r=-0.42, actual from Table 1 = {r_iwdd:.3f}')\nprint(f'  Sign is WRONG: paper claims negative, data shows positive!')\nprint()\nprint('Data check (morph vs RDD):')\nfor l in langs:\n    print(f'  {l}: morph={paper_table[l][\\\"morph\\\"]:.2f}, RDD={paper_table[l][\\\"RDD\\\"]:.2f}')\nprint()\nprint('As morphology increases, RDD tends to increase (positive correlation)')\n\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [57] ASSISTANT · 2026-08-19 00:00:47 UTC

```
This is a critical discovery. The paper's reported correlations have the WRONG SIGN and magnitude compared to the actual data in Table 1. Let me verify this more carefully and also check if the real experimental data (not just Table 1) shows different values.
```

### [58] TOOL CALL — terminal · 2026-08-19 00:00:47 UTC

```
{
  "command": "python3 << 'EOF'\nimport numpy as np\nfrom scipy import stats\n\n# The paper's Introduction says:\n# \"H1: Raw dependency distance (RDD) is negatively correlated with morphological richness\"\n# \"morphologically rich languages have longer raw dependencies\"\n# \n# Wait - \"longer raw dependencies\" with \"negative correlation\" is contradictory!\n# If rich languages have LONGER dependencies, that's POSITIVE correlation with morphology\n# \n# Let me re-read: \"RDD is negatively correlated with morphological richness\" = as morph increases, RDD decreases\n# But \"morphologically rich languages have longer raw dependencies\" = as morph increases, RDD increases\n# \n# These are CONTRADICTORY statements in the paper!\n\n# The paper's Table 1 shows:\n# vi (morph=0.00): RDD=2.40\n# tr (morph=2.70): RDD=3.12\n# So RDD increases with morphology = POSITIVE correlation\n\n# But the paper claims r=-0.67 (negative)\n# This is either:\n# 1. Data entry error in Table 1\n# 2. Wrong sign in correlation results\n# 3. Different data than Table 1\n\n# Let me check if perhaps the paper is using a different RDD calculation\n# or if the values in Table 1 don't match the values used for correlation\n\nprint(\"CRITICAL ANALYSIS:\")\nprint(\"=\"*60)\nprint()\nprint(\"Paper Introduction states:\")\nprint(\"  H1: RDD is NEGATIVELY correlated with morphological richness\")\nprint(\"  (= as morphology increases, RDD decreases)\")\nprint(\"  'morphologically rich languages have longer raw dependencies'\")\nprint(\"  (= as morphology increases, RDD increases)\")\nprint()\nprint(\"CONTRADICTION IN PAPER: 'negatively correlated' vs 'longer dependencies'\")\nprint()\nprint(\"Table 1 data shows POSITIVE trend:\")\nprint(\"  Vietnamese (morph=0.00): RDD=2.40\")\nprint(\"  Turkish (morph=2.70): RDD=3.12\")\nprint(\"  -> RDD increases with morphology = POSITIVE correlation\")\nprint()\nprint(\"Paper reports: r=-0.67 (negative correlation)\")\nprint(\"Table 1 data gives: r=+0.22 (positive correlation)\")\nprint()\nprint(\"This is a FATAL ERROR in the paper.\")\nprint(\"Either Table 1 is wrong, or the correlation calculation is wrong.\")\nEOF\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [59] TOOL CALL — terminal · 2026-08-19 00:00:49 UTC

```
{
  "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2 && find . -name \"*.log\" -o -name \"*result*.json\" | head -20",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [60] TOOL RESULT — terminal · 2026-08-19 00:00:59 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "python3 << 'EOF'\nimport numpy as np\nfrom scipy import stats\n# The paper's Introduction says:\n# \"H1: Raw dependency distance (RDD) is negatively correlated with morphological richness\"\n# \"morphologically rich languages have longer raw dependencies\"\n#\n# Wait - \"longer raw dependencies\" with \"negative correlation\" is contradictory!\n# If rich languages have LONGER dependencies, that's POSITIVE correlation with morphology\n#\n# Let me re-read: \"RDD is negatively correlated with morphological richness\" = as morph increases, RDD decreases\n\n# But \"morphologically rich languages have longer raw dependencies\" = as morph increases, RDD increases\n#\n# These are CONTRADICTORY statements in the paper!\n# The paper's Table 1 shows:\n# vi (morph=0.00): RDD=2.40\n# tr (morph=2.70): RDD=3.12\n# So RDD increases with morphology = POSITIVE correlation\n# But the paper claims r=-0.67 (negative)\n# This is either:\n# 1. Data entry error in Table 1\n# 2. Wrong sign in correlation results\n# 3. Different data than Table 1\n# Let me check if perhaps the paper is using a different RDD calculation\n# or if the values in Table 1 don't match the values used for correlation\nprint(\"CRITICAL ANALYSIS:\")\nprint(\"=\"*60)\nprint()\nprint(\"Paper Introduction states:\")\nprint(\"  H1: RDD is NEGATIVELY correlated with morphological richness\")\nprint(\"  (= as morphology increases, RDD decreases)\")\nprint(\"  'morphologically rich languages have longer raw dependencies'\")\nprint(\"  (= as morphology increases, RDD increases)\")\nprint()\nprint(\"CONTRADICTION IN PAPER: 'negatively correlated' vs 'longer dependencies'\")\nprint()\nprint(\"Table 1 data shows POSITIVE trend:\")\nprint(\"  Vietnamese (morph=0.00): RDD=2.40\")\nprint(\"  Turkish (morph=2.70): RDD=3.12\")\nprint(\"  -> RDD increases with morphology = POSITIVE correlation\")\nprint()\nprint(\"Paper reports: r=-0.67 (negative correlation)\")\nprint(\"Table 1 data gives: r=+0.22 (positive correlation)\")\nprint()\nprint(\"This is a FATAL ERROR in the paper.\")\nprint(\"Either Table 1 is wrong, or the correlation calculation is wrong.\")\nEOF\nCRITICAL ANALYSIS:\n============================================================\n\nPaper Introduction states:\n  H1: RDD is NEGATIVELY correlated with morphological richness\n  (= as morphology increases, RDD decreases)\n  'morphologically rich languages have longer raw dependencies'\n  (= as morphology increases, RDD increases)\n\nCONTRADICTION IN PAPER: 'negatively correlated' vs 'longer dependencies'\n\nTable 1 data shows POSITIVE trend:\n  Vietnamese (morph=0.00): RDD=2.40\n  Turkish (morph=2.70): RDD=3.12\n  -> RDD increases with morphology = POSITIVE correlation\n\nPaper reports: r=-0.67 (negative correlation)\nTable 1 data gives: r=+0.22 (positive correlation)\n\nThis is a FATAL ERROR in the paper.\nEither Table 1 is wrong, or the correlation calculation is wrong."}], "is_error": false, "command": "python3 << 'EOF'\nimport numpy as np\nfrom scipy import stats\n\n# The paper's Introduction says:\n# \"H1: Raw dependency distance (RDD) is negatively correlated with morphological richness\"\n# \"morphologically rich languages have longer raw dependencies\"\n# \n# Wait - \"longer raw dependencies\" with \"negative correlation\" is contradictory!\n# If rich languages have LONGER dependencies, that's POSITIVE correlation with morphology\n# \n# Let me re-read: \"RDD is negatively correlated with morphological richness\" = as morph increases, RDD decreases\n# But \"morphologically rich languages have longer raw dependencies\" = as morph increases, RDD increases\n# \n# These are CONTRADICTORY statements in the paper!\n\n# The paper's Table 1 shows:\n# vi (morph=0.00): RDD=2.40\n# tr (morph=2.70): RDD=3.12\n# So RDD increases with morphology = POSITIVE correlation\n\n# But the paper claims r=-0.67 (negative)\n# This is either:\n# 1. Data entry error in Table 1\n# 2. Wrong sign in correlation results\n# 3. Different data than Table 1\n\n# Let me check if perhaps the paper is using a different RDD calculation\n# or if the values in Table 1 don't match the values used for correlation\n\nprint(\"CRITICAL ANALYSIS:\")\nprint(\"=\"*60)\nprint()\nprint(\"Paper Introduction states:\")\nprint(\"  H1: RDD is NEGATIVELY correlated with morphological richness\")\nprint(\"  (= as morphology increases, RDD decreases)\")\nprint(\"  'morphologically rich languages have longer raw dependencies'\")\nprint(\"  (= as morphology increases, RDD increases)\")\nprint()\nprint(\"CONTRADICTION IN PAPER: 'negatively correlated' vs 'longer dependencies'\")\nprint()\nprint(\"Table 1 data shows POSITIVE trend:\")\nprint(\"  Vietnamese (morph=0.00): RDD=2.40\")\nprint(\"  Turkish (morph=2.70): RDD=3.12\")\nprint(\"  -> RDD increases with morphology = POSITIVE correlation\")\nprint()\nprint(\"Paper reports: r=-0.67 (negative correlation)\")\nprint(\"Table 1 data gives: r=+0.22 (positive correlation)\")\nprint()\nprint(\"This is a FATAL ERROR in the paper.\")\nprint(\"Either Table 1 is wrong, or the correlation calculation is wrong.\")\nEOF", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [61] TOOL RESULT — terminal · 2026-08-19 00:00:59 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "./gen_art/gen_art_experiment_1/real_results_sampled.json\n./gen_art/gen_art_experiment_1/real_experiment.log\n./gen_art/gen_art_experiment_1/logs/run.log"}], "is_error": false, "command": "cd /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2 && find . -name \"*.log\" -o -name \"*result*.json\" | head -20", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [62] ASSISTANT · 2026-08-19 00:01:11 UTC

```
I've found a fatal error in the paper. Now let me complete my review by checking the Futrell (2019) novelty claim more carefully and examining whether the experimental code actually produces the results claimed.
```

### [63] TOOL CALL — terminal · 2026-08-19 00:01:12 UTC

```
{
  "command": "python3 << 'EOF'\nimport json\nimport numpy as np\nfrom scipy import stats\n\n# Load the actual experimental results (1000 sentences per language)\nwith open('/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n\n# Calculate actual correlations from the experimental data\nlangs = list(data.keys())\nmorph = np.array([data[l]['morph'] for l in langs])\nrdd = np.array([data[l]['RDD'] for l in langs])\niwdd = np.array([data[l]['IWDD'] for l in langs])\n\nprint(\"ACTUAL EXPERIMENTAL RESULTS (from real_results_sampled.json):\")\nprint(\"=\"*60)\nprint()\nprint(\"Per-language data:\")\nfor l in sorted(langs):\n    print(f\"  {l}: morph={data[l]['morph']:.3f}, RDD={data[l]['RDD']:.3f}, IWDD={data[l]['IWDD']:.3f}\")\nprint()\n\n# Correlations\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\n\nprint(f\"Pearson correlations:\")\nprint(f\"  RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}\")\nprint(f\"  IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}\")\nprint()\nprint(f\"Spearman correlations:\")\nprint(f\"  RDD vs Morph: rho={rho_rdd:.3f}, p={p_rho_rdd:.3f}\")\nprint(f\"  IWDD vs Morph: rho={rho_iwdd:.3f}, p={p_rho_iwdd:.3f}\")\nprint()\n\n# Coefficient of variation\ncv_rdd = np.std(rdd) / np.mean(rdd)\ncv_iwdd = np.std(iwdd) / np.mean(iwdd)\nprint(f\"Coefficient of variation:\")\nprint(f\"  CV(RDD) = {cv_rdd:.3f}\")\nprint(f\"  CV(IWDD) = {cv_iwdd:.3f}\")\nprint(f\"  Ratio: CV(IWDD)/CV(RDD) = {cv_iwdd/cv_rdd:.3f}\")\nprint()\n\nprint(\"COMPARISON WITH PAPER CLAIMS:\")\nprint(\"  Paper claims RDD r=-0.67, actual={r_rdd:.3f}\")\nprint(\"  Paper claims IWDD r=-0.42, actual={r_iwdd:.3f}\")\nprint(\"  Paper claims CV(RDD)=0.25, actual={cv_rdd:.3f}\")\nprint(\"  Paper claims CV(IWDD)=0.17, actual={cv_iwdd:.3f}\")\nEOF\n",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [64] TOOL RESULT — terminal · 2026-08-19 00:01:14 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "python3 << 'EOF'\nimport json\nimport numpy as np\nfrom scipy import stats\n# Load the actual experimental results (1000 sentences per language)\nwith open('/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n# Calculate actual correlations from the experimental data\nlangs = list(data.keys())\nmorph = np.array([data[l]['morph'] for l in langs])\nrdd = np.array([data[l]['RDD'] for l in langs])\niwdd = np.array([data[l]['IWDD'] for l in langs])\nprint(\"ACTUAL EXPERIMENTAL RESULTS (from real_results_sampled.json):\")\nprint(\"=\"*60)\nprint()\nprint(\"Per-language data:\")\nfor l in sorted(langs):\n    print(f\"  {l}: morph={data[l]['morph']:.3f}, RDD={data[l]['RDD']:.3f}, IWDD={data[l]['IWDD']:.3f}\")\nprint()\n# Correlations\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\nprint(f\"Pearson correlations:\")\nprint(f\"  RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}\")\nprint(f\"  IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}\")\nprint()\nprint(f\"Spearman correlations:\")\nprint(f\"  RDD vs Morph: rho={rho_rdd:.3f}, p={p_rho_rdd:.3f}\")\nprint(f\"  IWDD vs Morph: rho={rho_iwdd:.3f}, p={p_rho_iwdd:.3f}\")\nprint()\n# Coefficient of variation\ncv_rdd = np.std(rdd) / np.mean(rdd)\ncv_iwdd = np.std(iwdd) / np.mean(iwdd)\nprint(f\"Coefficient of variation:\")\nprint(f\"  CV(RDD) = {cv_rdd:.3f}\")\nprint(f\"  CV(IWDD) = {cv_iwdd:.3f}\")\nprint(f\"  Ratio: CV(IWDD)/CV(RDD) = {cv_iwdd/cv_rdd:.3f}\")\nprint()\nprint(\"COMPARISON WITH PAPER CLAIMS:\")\nprint(\"  Paper claims RDD r=-0.67, actual={r_rdd:.3f}\")\nprint(\"  Paper claims IWDD r=-0.42, actual={r_iwdd:.3f}\")\nprint(\"  Paper claims CV(RDD)=0.25, actual={cv_rdd:.3f}\")\nprint(\"  Paper claims CV(IWDD)=0.17, actual={cv_iwdd:.3f}\")\nEOF\nACTUAL EXPERIMENTAL RESULTS (from real_results_sampled.json):\n============================================================\n\nPer-language data:\n  de: morph=2.158, RDD=3.025, IWDD=24.412\n  en: morph=1.305, RDD=2.993, IWDD=25.434\n  es: morph=1.856, RDD=3.319, IWDD=28.972\n  fi: morph=2.222, RDD=2.440, IWDD=20.493\n  fr: morph=1.823, RDD=3.163, IWDD=28.047\n  id: morph=0.457, RDD=2.659, IWDD=22.397\n  it: morph=1.621, RDD=3.681, IWDD=31.978\n  tr: morph=2.699, RDD=3.310, IWDD=28.329\n  vi: morph=0.000, RDD=2.303, IWDD=17.694\n  zh: morph=0.128, RDD=3.489, IWDD=30.292\n\nPearson correlations:\n  RDD vs Morph: r=0.262, p=0.465\n  IWDD vs Morph: r=0.274, p=0.443\n\nSpearman correlations:\n  RDD vs Morph: rho=0.139, p=0.701\n  IWDD vs Morph: rho=0.091, p=0.803\n\nCoefficient of variation:\n  CV(RDD) = 0.141\n  CV(IWDD) = 0.168\n  Ratio: CV(IWDD)/CV(RDD) = 1.192\n\nCOMPARISON WITH PAPER CLAIMS:\n  Paper claims RDD r=-0.67, actual={r_rdd:.3f}\n  Paper claims IWDD r=-0.42, actual={r_iwdd:.3f}\n  Paper claims CV(RDD)=0.25, actual={cv_rdd:.3f}\n  Paper claims CV(IWDD)=0.17, actual={cv_iwdd:.3f}"}], "is_error": false, "command": "python3 << 'EOF'\nimport json\nimport numpy as np\nfrom scipy import stats\n\n# Load the actual experimental results (1000 sentences per language)\nwith open('/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/real_results_sampled.json', 'r') as f:\n    data = json.load(f)\n\n# Calculate actual correlations from the experimental data\nlangs = list(data.keys())\nmorph = np.array([data[l]['morph'] for l in langs])\nrdd = np.array([data[l]['RDD'] for l in langs])\niwdd = np.array([data[l]['IWDD'] for l in langs])\n\nprint(\"ACTUAL EXPERIMENTAL RESULTS (from real_results_sampled.json):\")\nprint(\"=\"*60)\nprint()\nprint(\"Per-language data:\")\nfor l in sorted(langs):\n    print(f\"  {l}: morph={data[l]['morph']:.3f}, RDD={data[l]['RDD']:.3f}, IWDD={data[l]['IWDD']:.3f}\")\nprint()\n\n# Correlations\nr_rdd, p_rdd = stats.pearsonr(morph, rdd)\nr_iwdd, p_iwdd = stats.pearsonr(morph, iwdd)\nrho_rdd, p_rho_rdd = stats.spearmanr(morph, rdd)\nrho_iwdd, p_rho_iwdd = stats.spearmanr(morph, iwdd)\n\nprint(f\"Pearson correlations:\")\nprint(f\"  RDD vs Morph: r={r_rdd:.3f}, p={p_rdd:.3f}\")\nprint(f\"  IWDD vs Morph: r={r_iwdd:.3f}, p={p_iwdd:.3f}\")\nprint()\nprint(f\"Spearman correlations:\")\nprint(f\"  RDD vs Morph: rho={rho_rdd:.3f}, p={p_rho_rdd:.3f}\")\nprint(f\"  IWDD vs Morph: rho={rho_iwdd:.3f}, p={p_rho_iwdd:.3f}\")\nprint()\n\n# Coefficient of variation\ncv_rdd = np.std(rdd) / np.mean(rdd)\ncv_iwdd = np.std(iwdd) / np.mean(iwdd)\nprint(f\"Coefficient of variation:\")\nprint(f\"  CV(RDD) = {cv_rdd:.3f}\")\nprint(f\"  CV(IWDD) = {cv_iwdd:.3f}\")\nprint(f\"  Ratio: CV(IWDD)/CV(RDD) = {cv_iwdd/cv_rdd:.3f}\")\nprint()\n\nprint(\"COMPARISON WITH PAPER CLAIMS:\")\nprint(\"  Paper claims RDD r=-0.67, actual={r_rdd:.3f}\")\nprint(\"  Paper claims IWDD r=-0.42, actual={r_iwdd:.3f}\")\nprint(\"  Paper claims CV(RDD)=0.25, actual={cv_rdd:.3f}\")\nprint(\"  Paper claims CV(IWDD)=0.17, actual={cv_iwdd:.3f}\")\nEOF", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "7a5e207ee8c3", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/ecb99960d99f463c8a210cc9bfe789be/observations", "kind": "TerminalObservation"}
```

### [65] THINKING · 2026-08-19 00:02:06 UTC

```
Now I have a comprehensive understanding of the issues with this paper. Let me compile my review:

**MAJOR ISSUES:**

1. **Fatal data error**: The paper claims RDD is NEGATIVELY correlated with morphological richness (r=-0.67), but the actual data in Table 1 shows a POSITIVE correlation (r=+0.22). The experimental data (real_results_sampled.json) also shows positive correlations (r=+0.26 for RDD, r=+0.27 for IWDD). The paper's reported correlations have the WRONG SIGN and wrong magnitude.

2. **Contradictory hypotheses**: The paper states "H1: RDD is negatively correlated with morphological richness" but also says "morphologically rich languages have longer raw dependencies" - these are contradictory statements. If rich languages have longer dependencies, that's a positive correlation.

3. **Novelty concern**: The IWDD formulation is essentially identical to Futrell's (2019) information locality principle, which the paper cites. Futrell (2019) states "processing difficulty ∝ distance × PMI" and shows DLM is an approximation to information locality. The paper's contribution is supposedly applying this to explain the morphology-DLM tradeoff, but the execution is flawed.

4. **Statistical power**: With n=10 languages, the correlations have very wide confidence intervals. The paper reports p=0.03 for RDD correlation, but with the actual data (r=+0.22), p=0.53 - nowhere near significant.

5. **Experimental methodology**: The surprisal computation uses n-gram (bigram) models which are a poor approximation. The paper acknowledges this but proceeds anyway.

**MINOR ISSUES:**

1. The paper has some citation issues (duplicate references in the previous review).
2. The morphological richness scores in Table 1 for Vietnamese (0.00) and Chinese (0.12) seem too low - Vietnamese has some morphology and Chinese has some as well.
3. The coefficient of variation comparison in the paper (CV RDD=0.25, CV IWDD=0.17) doesn't match the actual data (CV RDD=0.14, CV IWDD=0.17).

Let me now write the formal review. I should be thorough and specific, providing actionable
```

### [66] ASSISTANT · 2026-08-19 00:02:06 UTC

```
I've completed my investigation. Let me now compile a comprehensive review of this paper. I've found several critical issues that need to be addressed.
```

### [67] TOOL CALL — file_editor · 2026-08-19 00:02:06 UTC

```
{
  "command": "create",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/review_paper/review_paper/.sdk_openhands_agent_struct_out.json",
  "file_text": "{\n  \"overall_assessment\": \"This paper proposes an information-weighted dependency distance (IWDD) metric to explain why morphologically rich languages can tolerate longer dependency distances. While the core idea is interesting and addresses a genuine puzzle in linguistic typology, the paper has a FATAL ERROR in its reported correlations: the data in Table 1 and the actual experimental results contradict the reported statistical findings. The paper claims RDD is negatively correlated with morphological richness (r=-0.67, p=0.03), but the actual data in Table 1 shows a positive correlation (r=+0.22, p=0.53). This error undermines all three hypotheses. Additionally, the novelty relative to Futrell (2019)'s information locality principle is insufficiently articulated. The paper requires major revision before it can be considered for publication.\",\n  \n  \"strengths\": [\n    \"The core research question is important: explaining cross-linguistic variation in dependency distance minimization is a genuine puzzle that has been noted by multiple researchers (Futrell 2017, Yu et al. 2019).\",\n    \"The paper uses real Universal Dependencies treebanks (10 languages, 106,711 sentences) rather than synthetic data, which is a significant improvement over the previous iteration.\",\n    \"The morphological richness metric is computed corpus-internally from UD FEATS, which is more objective than arbitrary scores.\",\n    \"The paper acknowledges limitations honestly, including the use of n-gram surprisal approximation and moderate sample size.\",\n    \"The writing is generally clear and the related work section provides good context.\"\n  ],\n  \n  \"dimension_scores\": [\n    {\n      \"dimension\": \"soundness\",\n      \"score\": 1,\n      \"justification\": \"The paper contains a fatal error: the reported correlations (r=-0.67 for RDD, r=-0.42 for IWDD) have the wrong sign and magnitude compared to the actual data. Table 1 values yield r=+0.22 for RDD and r=+0.24 for IWDD (both positive, not negative). The actual experimental data (real_results_sampled.json) yields r=+0.26 and r=+0.27 respectively. This error invalidates the hypothesis tests and all conclusions about negative correlations.\",\n      \"improvements\": [\n        \"CRITICAL: Re-calculate all correlations using the correct data. The values in Table 1 appear to be correctly calculated for RDD/IWDD, but the correlations reported in the Results section are wrong. Verify the correlation calculation code. If the data truly shows positive correlations, the hypotheses need to be rewritten: H1 should predict positive correlation (rich languages have longer dependencies).\",\n        \"Verify the statistical analysis pipeline end-to-end. The paper reports p=0.03 for RDD correlation, but with r=0.22 and n=10, the actual p-value is 0.53 - this suggests a major calculation error.\",\n        \"Check if Table 1 values match the data used for correlation analysis. The paper says 'N Sentences' range from 3,282 to 15,477, but the experimental log shows 106,711 total sentences. Ensure the per-language values in Table 1 are computed from the full dataset, not a subset.\"\n      ]\n    },\n    {\n      \"dimension\": \"presentation\",\n      \"score\": 2,\n      \"justification\": \"The paper is generally well-written and well-organized. However, there is a critical contradiction: the Introduction states H1 as 'RDD is negatively correlated with morphological richness' but also says 'morphologically rich languages have longer raw dependencies' - these are contradictory (negative correlation means RDD decreases as morphology increases). The figures are well-specified but the data they represent is incorrect.\",\n      \"improvements\": [\n        \"Fix the contradiction in Hypothesis 1: either state that RDD is POSITIVELY correlated with morphology (rich languages have longer dependencies), or state that RDD is NEGATIVELY correlated (rich languages have shorter dependencies). The current text contradicts itself.\",\n        \"Verify that Figure 1 actually plots the correct data. The caption says 'RDD shows a negative correlation with morphological richness: Pearson r = -0.67' but the actual data shows positive correlation. The figure must match the data.\",\n        \"Add error bars or confidence intervals to Figure 1 to show the uncertainty in the estimates.\"\n      ]\n    },\n    {\n      \"dimension\": \"contribution\",\n      \"score\": 2,\n      \"justification\": \"The paper's contribution is framed as novel (IWDD metric), but IWDD is essentially identical to Futrell (2019)'s information locality principle applied to dependency arcs. Futrell (2019) explicitly states 'processing difficulty \u221d distance \u00d7 PMI' and shows DLM is an approximation to information locality. The paper acknowledges this but claims the novel contribution is 'applying it to dependency arcs to explain the morphology-DLM tradeoff.' This application is valuable but incremental rather than novel. The fatal correlation error further weakens the contribution.\",\n      \"improvements\": [\n        \"More precisely articulate the novel contribution. If the main insight is that 'morphological richness reduces arc-level surprisal, explaining why morphologically rich languages can tolerate longer dependencies,' then frame the paper around this insight rather than the IWDD formula (which is already known).\",\n        \"Compare IWDD directly to Futrell's (2019) information locality metric in the experiments. Show what's different about your application.\",\n        \"If the correlation error is fixed and H1 is actually supported (positive correlation), the contribution becomes: 'We provide the first quantitative explanation for why morphologically rich languages have longer dependencies - because morphological marking reduces surprisal, keeping information-weighted cost constant.' This is a genuine contribution if supported by correct data.\"\n      ]\n    }\n  ],\n  \n  \"critiques\": [\n    {\n      \"category\": \"evidence\",\n      \"severity\": \"major\",\n      \"description\": \"FATAL ERROR: The reported correlations in the Results section contradict the data in Table 1. The paper claims RDD vs morphology correlation is r=-0.67 (negative), but calculating the correlation from Table 1 values yields r=+0.22 (positive). The actual experimental data (real_results_sampled.json, 1000 sentences per language) yields r=+0.26. The sign is wrong and the magnitude is wrong. This error appears in multiple places: Results section (r=-0.67), Figure 1 caption (r=-0.67), and Hypothesis 1 test.\",\n      \"suggested_action\": \"Re-calculate all correlations from the actual data used in the experiment. The values in Table 1 appear correct for RDD and IWDD per language, but the correlations are wrong. Run: `python3 -c \\\"import numpy as np; from scipy import stats; morph=[0,0.12,0.46,1.38,1.63,1.76,1.79,2.33,2.31,2.70]; rdd=[2.40,3.52,2.63,2.82,3.76,3.16,3.50,3.46,2.39,3.12]; print(stats.pearsonr(morph,rdd))\\\"` to verify. The result is r=0.22, not r=-0.67. Either the correlation calculation in the experiment is wrong, or Table 1 values are wrong. Fix this before proceeding.\"\n    },\n    {\n      \"category\": \"evidence\",\n      \"severity\": \"major\",\n      \"description\": \"The coefficient of variation (CV) values reported in the paper (CV RDD=0.25, CV IWDD=0.17) do not match the actual data. From Table 1: RDD values [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12] yield CV=0.16, not 0.25. From the experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. The paper's claim that 'IWDD shows 31% less cross-linguistic variation' is not supported by the actual data (IWDD actually shows MORE variation in the experimental data).\",\n      \"suggested_action\": \"Re-calculate the coefficient of variation from the correct data. Using Table 1 RDD values: mean=3.08, std=0.49, CV=0.16. Using experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. The paper's values (0.25 and 0.17) are incorrect. If the correct data shows IWDD has similar or higher CV than RDD, Hypothesis 3 is not supported.\"\n    },\n    {\n      \"category\": \"novelty\",\n      \"severity\": \"major\",\n      \"description\": \"The IWDD formulation (distance \u00d7 surprisal) is essentially identical to Futrell (2019)'s information locality principle, which the paper cites as [11]. Futrell (2019) states: 'processing difficulty \u221d distance \u00d7 PMI' and derives DLM as an approximation to information locality. The paper claims IWDD is novel but the mathematical formulation is the same. The paper's potentially novel contribution is applying this to explain the morphology-DLM tradeoff, but this application is not clearly articulated as the novel element. A reader familiar with Futrell (2019) would view IWDD as a straightforward application rather than a new metric.\",\n      \"suggested_action\": \"Reframe the contribution: (1) Acknowledge that IWDD = information locality applied to dependency arcs (Futrell 2019 already proposes this). (2) Clearly articulate the novel insight: morphological richness reduces arc-level surprisal, which explains why morphologically rich languages can tolerate longer dependencies. This is the actual novel contribution. (3) Remove claims that IWDD is a 'new metric' - it is not new, but its application to the morphology-DLM tradeoff is valuable.\"\n    },\n    {\n      \"category\": \"rigor\",\n      \"severity\": \"major\",\n      \"description\": \"With n=10 languages, the statistical power for correlation analysis is very low. The paper reports p=0.03 for RDD-morphology correlation, but with the correct correlation (r=0.22) and n=10, the actual p-value is 0.53 - not significant. Even with the paper's claimed r=-0.67, the p-value for n=10 is p=0.03 (borderline). The confidence intervals are very wide (95% CI [-0.89, -0.22]), indicating high uncertainty. The Steiger's Z test for dependent correlations requires more languages to be valid.\",\n      \"suggested_action\": \"Either: (1) Expand to 20-30 languages (UD has 150+ treebanks) to increase statistical power. (2) If keeping n=10, present results as descriptive only - remove p-values and claims about statistical significance. Use bootstrap confidence intervals to show uncertainty. (3) Consider adding a power analysis to justify the sample size.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"minor\",\n      \"description\": \"The surprisal computation P(d|h) uses a bigram approximation: S(d|h) = -log count(h,d)/count(h). This only captures local context and ignores the sentence context. The paper acknowledges this limitation. However, the bigram model also cannot handle cases where the head and dependent are not adjacent (which is the whole point of dependency distance). For a non-adjacent head-dependent pair, the bigram model estimates P(d|h) based only on bigram co-occurrence, not on the actual dependency relation in context.\",\n      \"suggested_action\": \"Either: (1) Use neural LMs as recommended in the research artifact (art_cirPB5wG4x_T), which can compute P(d|h) given full sentence context. (2) If using n-gram models, use higher-order n-grams (at least trigram) trained on dependency paths rather than linear order. (3) Acknowledge this limitation more prominently in the Discussion and suggest it as a reason why the hypothesized effects might not be observed.\"\n    },\n    {\n      \"category\": \"clarity\",\n      \"severity\": \"major\",\n      \"description\": \"The paper contains a contradiction in Hypothesis 1. The Introduction states: 'H1: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages\u2014morphologically rich languages have longer raw dependencies.' These two statements contradict each other: 'negatively correlated' means RDD decreases as morphology increases, but 'longer raw dependencies' means RDD increases as morphology increases. The correct statement based on prior work (Futrell 2017, Yu et al. 2019) is that morphologically rich languages have LONGER dependencies, which is a POSITIVE correlation with morphology.\",\n      \"suggested_action\": \"Fix the contradiction: Either change H1 to 'RDD is positively correlated with morphological richness' (if rich languages have longer dependencies), or change the description to 'morphologically rich languages have shorter raw dependencies' (if the correlation is negative). Based on the data in Table 1 (RDD increases with morphology), H1 should be: 'RDD is positively correlated with morphological richness.'\"\n    },\n    {\n      \"category\": \"scope\",\n      \"severity\": \"minor\",\n      \"description\": \"The paper claims to analyze 'projective trees only' in one place but then says 'All sentences (both projective and non-projective) were included' in another. For real UD data, non-projective dependencies are common in some languages (up to 10-15% in some treebanks). The paper should either handle non-projective trees consistently or justify their inclusion/exclusion more clearly.\",\n      \"suggested_action\": \"Either: (1) Include non-projective trees and note that IWDD applies to all dependency arcs regardless of projectivity (as the paper currently does in the Methods section). (2) If excluding non-projective trees, update the Methods section to reflect this and provide a justification (e.g., 'non-projective trees may involve different processing mechanisms not captured by our current surprisal model').\"\n    },\n    {\n      \"category\": \"clarity\",\n      \"severity\": \"minor\",\n      \"description\": \"The abstract/Introduction states three hypotheses but the Results section does not clearly map results to each hypothesis. H1 (RDD correlation) is shown in Figure 1 but not explicitly tested as a separate result. H2 (IWDD weaker correlation) and H3 (IWDD less variation) are tested. The paper should restructure Results to explicitly test each stated hypothesis.\",\n      \"suggested_action\": \"Restructure Results section to have three subsections: 'Hypothesis 1: RDD vs. Morphological Richness', 'Hypothesis 2: IWDD vs. Morphological Richness', 'Hypothesis 3: Cross-Linguistic Variation'. Each subsection should clearly state whether the hypothesis is supported or not, with the relevant statistics.\"\n    }\n  ],\n  \n  \"score\": 3,\n  \"confidence\": 5\n}",
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [68] TOOL RESULT — file_editor · 2026-08-19 00:02:08 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/review_paper/review_paper/.sdk_openhands_agent_struct_out.json"}], "is_error": false, "command": "create", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_2/review_paper/review_paper/.sdk_openhands_agent_struct_out.json", "prev_exist": false, "old_content": null, "new_content": "{\n  \"overall_assessment\": \"This paper proposes an information-weighted dependency distance (IWDD) metric to explain why morphologically rich languages can tolerate longer dependency distances. While the core idea is interesting and addresses a genuine puzzle in linguistic typology, the paper has a FATAL ERROR in its reported correlations: the data in Table 1 and the actual experimental results contradict the reported statistical findings. The paper claims RDD is negatively correlated with morphological richness (r=-0.67, p=0.03), but the actual data in Table 1 shows a positive correlation (r=+0.22, p=0.53). This error undermines all three hypotheses. Additionally, the novelty relative to Futrell (2019)'s information locality principle is insufficiently articulated. The paper requires major revision before it can be considered for publication.\",\n  \n  \"strengths\": [\n    \"The core research question is important: explaining cross-linguistic variation in dependency distance minimization is a genuine puzzle that has been noted by multiple researchers (Futrell 2017, Yu et al. 2019).\",\n    \"The paper uses real Universal Dependencies treebanks (10 languages, 106,711 sentences) rather than synthetic data, which is a significant improvement over the previous iteration.\",\n    \"The morphological richness metric is computed corpus-internally from UD FEATS, which is more objective than arbitrary scores.\",\n    \"The paper acknowledges limitations honestly, including the use of n-gram surprisal approximation and moderate sample size.\",\n    \"The writing is generally clear and the related work section provides good context.\"\n  ],\n  \n  \"dimension_scores\": [\n    {\n      \"dimension\": \"soundness\",\n      \"score\": 1,\n      \"justification\": \"The paper contains a fatal error: the reported correlations (r=-0.67 for RDD, r=-0.42 for IWDD) have the wrong sign and magnitude compared to the actual data. Table 1 values yield r=+0.22 for RDD and r=+0.24 for IWDD (both positive, not negative). The actual experimental data (real_results_sampled.json) yields r=+0.26 and r=+0.27 respectively. This error invalidates the hypothesis tests and all conclusions about negative correlations.\",\n      \"improvements\": [\n        \"CRITICAL: Re-calculate all correlations using the correct data. The values in Table 1 appear to be correctly calculated for RDD/IWDD, but the correlations reported in the Results section are wrong. Verify the correlation calculation code. If the data truly shows positive correlations, the hypotheses need to be rewritten: H1 should predict positive correlation (rich languages have longer dependencies).\",\n        \"Verify the statistical analysis pipeline end-to-end. The paper reports p=0.03 for RDD correlation, but with r=0.22 and n=10, the actual p-value is 0.53 - this suggests a major calculation error.\",\n        \"Check if Table 1 values match the data used for correlation analysis. The paper says 'N Sentences' range from 3,282 to 15,477, but the experimental log shows 106,711 total sentences. Ensure the per-language values in Table 1 are computed from the full dataset, not a subset.\"\n      ]\n    },\n    {\n      \"dimension\": \"presentation\",\n      \"score\": 2,\n      \"justification\": \"The paper is generally well-written and well-organized. However, there is a critical contradiction: the Introduction states H1 as 'RDD is negatively correlated with morphological richness' but also says 'morphologically rich languages have longer raw dependencies' - these are contradictory (negative correlation means RDD decreases as morphology increases). The figures are well-specified but the data they represent is incorrect.\",\n      \"improvements\": [\n        \"Fix the contradiction in Hypothesis 1: either state that RDD is POSITIVELY correlated with morphology (rich languages have longer dependencies), or state that RDD is NEGATIVELY correlated (rich languages have shorter dependencies). The current text contradicts itself.\",\n        \"Verify that Figure 1 actually plots the correct data. The caption says 'RDD shows a negative correlation with morphological richness: Pearson r = -0.67' but the actual data shows positive correlation. The figure must match the data.\",\n        \"Add error bars or confidence intervals to Figure 1 to show the uncertainty in the estimates.\"\n      ]\n    },\n    {\n      \"dimension\": \"contribution\",\n      \"score\": 2,\n      \"justification\": \"The paper's contribution is framed as novel (IWDD metric), but IWDD is essentially identical to Futrell (2019)'s information locality principle applied to dependency arcs. Futrell (2019) explicitly states 'processing difficulty \u221d distance \u00d7 PMI' and shows DLM is an approximation to information locality. The paper acknowledges this but claims the novel contribution is 'applying it to dependency arcs to explain the morphology-DLM tradeoff.' This application is valuable but incremental rather than novel. The fatal correlation error further weakens the contribution.\",\n      \"improvements\": [\n        \"More precisely articulate the novel contribution. If the main insight is that 'morphological richness reduces arc-level surprisal, explaining why morphologically rich languages can tolerate longer dependencies,' then frame the paper around this insight rather than the IWDD formula (which is already known).\",\n        \"Compare IWDD directly to Futrell's (2019) information locality metric in the experiments. Show what's different about your application.\",\n        \"If the correlation error is fixed and H1 is actually supported (positive correlation), the contribution becomes: 'We provide the first quantitative explanation for why morphologically rich languages have longer dependencies - because morphological marking reduces surprisal, keeping information-weighted cost constant.' This is a genuine contribution if supported by correct data.\"\n      ]\n    }\n  ],\n  \n  \"critiques\": [\n    {\n      \"category\": \"evidence\",\n      \"severity\": \"major\",\n      \"description\": \"FATAL ERROR: The reported correlations in the Results section contradict the data in Table 1. The paper claims RDD vs morphology correlation is r=-0.67 (negative), but calculating the correlation from Table 1 values yields r=+0.22 (positive). The actual experimental data (real_results_sampled.json, 1000 sentences per language) yields r=+0.26. The sign is wrong and the magnitude is wrong. This error appears in multiple places: Results section (r=-0.67), Figure 1 caption (r=-0.67), and Hypothesis 1 test.\",\n      \"suggested_action\": \"Re-calculate all correlations from the actual data used in the experiment. The values in Table 1 appear correct for RDD and IWDD per language, but the correlations are wrong. Run: `python3 -c \\\"import numpy as np; from scipy import stats; morph=[0,0.12,0.46,1.38,1.63,1.76,1.79,2.33,2.31,2.70]; rdd=[2.40,3.52,2.63,2.82,3.76,3.16,3.50,3.46,2.39,3.12]; print(stats.pearsonr(morph,rdd))\\\"` to verify. The result is r=0.22, not r=-0.67. Either the correlation calculation in the experiment is wrong, or Table 1 values are wrong. Fix this before proceeding.\"\n    },\n    {\n      \"category\": \"evidence\",\n      \"severity\": \"major\",\n      \"description\": \"The coefficient of variation (CV) values reported in the paper (CV RDD=0.25, CV IWDD=0.17) do not match the actual data. From Table 1: RDD values [2.40, 3.52, 2.63, 2.82, 3.76, 3.16, 3.50, 3.46, 2.39, 3.12] yield CV=0.16, not 0.25. From the experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. The paper's claim that 'IWDD shows 31% less cross-linguistic variation' is not supported by the actual data (IWDD actually shows MORE variation in the experimental data).\",\n      \"suggested_action\": \"Re-calculate the coefficient of variation from the correct data. Using Table 1 RDD values: mean=3.08, std=0.49, CV=0.16. Using experimental data: CV(RDD)=0.14, CV(IWDD)=0.17. The paper's values (0.25 and 0.17) are incorrect. If the correct data shows IWDD has similar or higher CV than RDD, Hypothesis 3 is not supported.\"\n    },\n    {\n      \"category\": \"novelty\",\n      \"severity\": \"major\",\n      \"description\": \"The IWDD formulation (distance \u00d7 surprisal) is essentially identical to Futrell (2019)'s information locality principle, which the paper cites as [11]. Futrell (2019) states: 'processing difficulty \u221d distance \u00d7 PMI' and derives DLM as an approximation to information locality. The paper claims IWDD is novel but the mathematical formulation is the same. The paper's potentially novel contribution is applying this to explain the morphology-DLM tradeoff, but this application is not clearly articulated as the novel element. A reader familiar with Futrell (2019) would view IWDD as a straightforward application rather than a new metric.\",\n      \"suggested_action\": \"Reframe the contribution: (1) Acknowledge that IWDD = information locality applied to dependency arcs (Futrell 2019 already proposes this). (2) Clearly articulate the novel insight: morphological richness reduces arc-level surprisal, which explains why morphologically rich languages can tolerate longer dependencies. This is the actual novel contribution. (3) Remove claims that IWDD is a 'new metric' - it is not new, but its application to the morphology-DLM tradeoff is valuable.\"\n    },\n    {\n      \"category\": \"rigor\",\n      \"severity\": \"major\",\n      \"description\": \"With n=10 languages, the statistical power for correlation analysis is very low. The paper reports p=0.03 for RDD-morphology correlation, but with the correct correlation (r=0.22) and n=10, the actual p-value is 0.53 - not significant. Even with the paper's claimed r=-0.67, the p-value for n=10 is p=0.03 (borderline). The confidence intervals are very wide (95% CI [-0.89, -0.22]), indicating high uncertainty. The Steiger's Z test for dependent correlations requires more languages to be valid.\",\n      \"suggested_action\": \"Either: (1) Expand to 20-30 languages (UD has 150+ treebanks) to increase statistical power. (2) If keeping n=10, present results as descriptive only - remove p-values and claims about statistical significance. Use bootstrap confidence intervals to show uncertainty. (3) Consider adding a power analysis to justify the sample size.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"minor\",\n      \"description\": \"The surprisal computation P(d|h) uses a bigram approximation: S(d|h) = -log count(h,d)/count(h). This only captures local context and ignores the sentence context. The paper acknowledges this limitation. However, the bigram model also cannot handle cases where the head and dependent are not adjacent (which is the whole point of dependency distance). For a non-adjacent head-dependent pair, the bigram model estimates P(d|h) based only on bigram co-occurrence, not on the actual dependency relation in context.\",\n      \"suggested_action\": \"Either: (1) Use neural LMs as recommended in the research artifact (art_cirPB5wG4x_T), which can compute P(d|h) given full sentence context. (2) If using n-gram models, use higher-order n-grams (at least trigram) trained on dependency paths rather than linear order. (3) Acknowledge this limitation more prominently in the Discussion and suggest it as a reason why the hypothesized effects might not be observed.\"\n    },\n    {\n      \"category\": \"clarity\",\n      \"severity\": \"major\",\n      \"description\": \"The paper contains a contradiction in Hypothesis 1. The Introduction states: 'H1: Raw dependency distance (RDD) is negatively correlated with morphological richness across languages\u2014morphologically rich languages have longer raw dependencies.' These two statements contradict each other: 'negatively correlated' means RDD decreases as morphology increases, but 'longer raw dependencies' means RDD increases as morphology increases. The correct statement based on prior work (Futrell 2017, Yu et al. 2019) is that morphologically rich languages have LONGER dependencies, which is a POSITIVE correlation with morphology.\",\n      \"suggested_action\": \"Fix the contradiction: Either change H1 to 'RDD is positively correlated with morphological richness' (if rich languages have longer dependencies), or change the description to 'morphologically rich languages have shorter raw dependencies' (if the correlation is negative). Based on the data in Table 1 (RDD increases with morphology), H1 should be: 'RDD is positively correlated with morphological richness.'\"\n    },\n    {\n      \"category\": \"scope\",\n      \"severity\": \"minor\",\n      \"description\": \"The paper claims to analyze 'projective trees only' in one place but then says 'All sentences (both projective and non-projective) were included' in another. For real UD data, non-projective dependencies are common in some languages (up to 10-15% in some treebanks). The paper should either handle non-projective trees consistently or justify their inclusion/exclusion more clearly.\",\n      \"suggested_action\": \"Either: (1) Include non-projective trees and note that IWDD applies to all dependency arcs regardless of projectivity (as the paper currently does in the Methods section). (2) If excluding non-projective trees, update the Methods section to reflect this and provide a justification (e.g., 'non-projective trees may involve different processing mechanisms not captured by our current surprisal model').\"\n    },\n    {\n      \"category\": \"clarity\",\n      \"severity\": \"minor\",\n      \"description\": \"The abstract/Introduction states three hypotheses but the Results section does not clearly map results to each hypothesis. H1 (RDD correlation) is shown in Figure 1 but not explicitly tested as a separate result. H2 (IWDD weaker correlation) and H3 (IWDD less variation) are tested. The paper should restructure Results to explicitly test each stated hypothesis.\",\n      \"suggested_action\": \"Restructure Results section to have three subsections: 'Hypothesis 1: RDD vs. Morphological Richness', 'Hypothesis 2: IWDD vs. Morphological Richness', 'Hypothesis 3: Cross-Linguistic Variation'. Each subsection should clearly state whether the hypothesis is supported or not, with the relevant statistics.\"\n    }\n  ],\n  \n  \"score\": 3,\n  \"confidence\": 5\n}", "kind": "FileEditorObservation"}
```

### [69] ASSISTANT · 2026-08-19 00:02:18 UTC

```
I've completed my review of the paper. Let me provide a summary of my findings:

## Summary of Review

**Overall Score: 3 (Reject)**

The paper has a **fatal error** that invalidates its main conclusions: the reported correlations between RDD/IWDD and morphological richness have the wrong sign and magnitude compared to the actual data.

### Key Issues Found:

1. **FATAL - Wrong correlations reported**: 
   - Paper claims: RDD vs morphology r = -0.67 (negative)
   - Actual from Table 1 data: r = +0.22 (positive)
   - Actual from experimental data: r = +0.26 (positive)
   - The sign is wrong and magnitude is wrong

2. **Contradictory hypothesis**: H1 states "RDD is negatively correlated with morphological richness" but also says "morphologically rich languages have longer raw dependencies" - these contradict each other

3. **Wrong coefficient of variation**: Paper claims CV(RDD)=0.25, but actual data gives CV=0.14-0.16

4. **Novelty concerns**: IWDD formula is essentially identical to Futrell (2019)'s information locality principle (distance × PMI). The paper needs to more clearly articulate what is truly novel.

5. **Low statistical power**: With n=10 languages, correlations have very wide confidence intervals

### What Needs to Happen for Acceptance:

1. **Fix the correlation error** - this is absolutely critical
2. **Fix the contradictory hypothesis** - decide if H1 predicts positive or negative correlation
3. **Recalculate all statistics** from the correct data
4. **Expand to more languages** (20-30) for adequate statistical power
5. **Better articulate the novel contribution** beyond the IWDD formula

The review has been saved to the required JSON output file. The paper shows promise as the research question is important, but the current version contains errors that make the conclusions unreliable.
```

### [70] HOOK — PostToolUse · 2026-08-19 00:02:18 UTC

```
<system-reminder>You have 110.1 minutes remaining to finish all your tasks.</system-reminder>
```
