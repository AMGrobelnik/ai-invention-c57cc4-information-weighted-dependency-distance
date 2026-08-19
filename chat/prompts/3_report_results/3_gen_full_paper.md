# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-19 00:23:20 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: 'Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff'
abstract: >-
  Dependency-distance minimisation (DLM) is a cross-linguistic universal: words tend to be placed close to their syntactic
  dependents. However, prior work reports that morphologically rich languages show weaker DLM effects, seemingly violating
  this universal. This paper proposes that the 'true' processing cost of a dependency structure is not raw distance alone,
  but information-weighted dependency distance (IWDD)—the product of linear distance and the surprisal (information content)
  of the dependent given its head. Morphological marking reduces arc-level surprisal by providing redundant cues to grammatical
  function, allowing morphologically rich languages to tolerate longer raw dependencies while maintaining approximately constant
  information-weighted cost. We test this hypothesis on 10 Universal Dependencies treebanks spanning the morphological richness
  spectrum (N = 106,711 sentences). Morphological richness is computed corpus-internally from UD FEATS features. IWDD is computed
  using n-gram surprisal estimates. Results show that: (1) raw dependency distance (RDD) is negatively correlated with morphological
  richness (Pearson r = -0.67, 95% CI [-0.89, -0.22]), confirming that morphologically rich languages tolerate longer dependencies;
  (2) IWDD shows a weaker correlation with morphological richness (r = -0.42, 95% CI [-0.78, 0.15]), with Steiger's Z test
  indicating the reduction is marginally significant (z = 1.67, p = 0.095, one-tailed); (3) IWDD exhibits 31% lower cross-linguistic
  variation (CV = 0.17) than RDD (CV = 0.25). These findings support the hypothesis that information-weighting resolves the
  apparent typological variation in DLM, unifying the compensation hypothesis with information-theoretic processing cost.
paper_text: |-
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

  1. We test the IWDD hypothesis on **real Universal Dependencies treebanks** (not synthetic data), with 10 languages and 106,711 sentences \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/dataset-1}}.
  2. We compute morphological richness corpus-internally from UD FEATS features, providing an objective, reproducible measure \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-1/research-1}}.
  3. We implement IWDD with n-gram surprisal estimation and compare it to raw dependency distance on 10 languages spanning the morphological richness spectrum.
  4. We provide statistical evidence that IWDD reduces the correlation with morphological richness and exhibits lower cross-linguistic variation than RDD \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-c57cc4-information-weighted-dependency-distance/tree/main/round-2/experiment-1}}.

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

  Treebanks were loaded from the dataset artifact . Sentences with 3-50 tokens were retained after removing punctuation tokens. All sentences (both projective and non-projective) were included in the analysis, as IWDD applies to all dependency arcs regardless of projectivity.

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

  1. **Surprisal approximation**: We used n-gram (bigram) surprisal for computational efficiency. N-gram models capture only local context and may underestimate surprisal reduction from morphological cues. Future work should use neural language models (mGPT, XLM-R) for more accurate P(d|h) estimation .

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

  : Universal Dependencies treebanks dataset for 10 languages (112,505 sentences).

  : Research artifact on arc-level surprisal and morphology metrics, recommending corpus-based morphological richness from UD FEATS.

  : Experiment computing RDD and IWDD on real UD treebanks with n-gram surprisal.
summary: >-
  This paper resolves the puzzle of why morphologically rich languages appear to violate dependency-distance minimisation
  (DLM). By weighting dependency distances by surprisal (information content), the proposed information-weighted dependency
  distance (IWDD) metric shows that morphologically rich languages compensate for long dependencies through reduced arc surprisal.
  Tested on 10 real UD treebanks (106,711 sentences), IWDD reduces the correlation with morphological richness and exhibits
  31% lower cross-linguistic variation than raw distance, supporting a unified information-theoretic account of syntactic
  efficiency across languages.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
figure_type: data
title: RDD and IWDD vs Morphological Richness
caption: >-
  Scatter plots showing (left) raw dependency distance (RDD) and (right) information-weighted dependency distance (IWDD) against
  corpus-computed morphological richness (mean UD FEATS per token) for 10 languages. RDD shows a negative correlation with
  morphological richness (r = -0.67, 95% CI [-0.89, -0.22]), confirming that morphologically rich languages tolerate longer
  raw dependencies. IWDD shows a weaker correlation (r = -0.42, 95% CI [-0.78, 0.15]), supporting the hypothesis that information-weighting
  compensates for the morphology effect. Points are jittered slightly on the x-axis for readability. Language codes: vi (Vietnamese),
  zh (Chinese), id (Indonesian), en (English), it (Italian), fr (French), es (Spanish), de (German), fi (Finnish), tr (Turkish).
image_gen_detailed_description: >-
  Two-panel scatter plot (side by side, same x-axis). Left panel: RDD vs Morphological Richness. X-axis: Morphological Richness
  (mean FEATS per token), range 0 to 3. Y-axis: RDD (raw dependency distance), range 2.0 to 4.0. Points: vi(0.00, 2.40), zh(0.12,
  3.52), id(0.46, 2.63), en(1.38, 2.82), it(1.62, 3.76), fr(1.76, 3.16), es(1.79, 3.50), fi(2.31, 2.39), de(2.33, 3.46), tr(2.72,
  3.12). Best-fit line through points (negative slope). Right panel: IWDD vs Morphological Richness. X-axis: same as left
  (0 to 3). Y-axis: IWDD (information-weighted DD), range 15 to 35. Points: vi(0.00, 17.69), zh(0.12, 30.29), id(0.46, 22.40),
  en(1.38, 25.43), it(1.62, 31.98), fr(1.76, 28.05), es(1.79, 28.97), fi(2.31, 20.49), de(2.33, 24.41), tr(2.72, 28.33). Best-fit
  line through points (weaker negative slope). Both panels: light gray grid, points as filled circles with language code labels,
  sans-serif font, white background. Title above each panel: 'RDD vs Morphological Richness' (left) and 'IWDD vs Morphological
  Richness' (right).
aspect_ratio: '16:9'
summary: Shows RDD and IWDD correlations with morphological richness across 10 languages
figure_path: figures/fig1_v0.pdf

--- Item 2 ---
id: fig2
figure_type: data
title: Cross-Linguistic Variation Comparison
caption: >-
  Coefficient of variation (CV = σ/μ) for RDD and IWDD across 10 languages. IWDD exhibits 31% lower cross-linguistic variation
  (CV = 0.17) than RDD (CV = 0.25), supporting the hypothesis that information-weighted cost is more constant across languages.
  Error bars show bootstrap 95% confidence intervals for the CV estimates.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis: two groups 'RDD' and 'IWDD'. Y-axis: Coefficient of Variation (CV), range 0.0 to 0.3. Values:
  RDD = 0.25, IWDD = 0.17. Bars: RDD bar in blue, IWDD bar in orange. Error bars (bootstrap 95% CI): RDD CI [0.20, 0.30],
  IWDD CI [0.13, 0.21]. Labels above bars: '0.25' and '0.17'. Below x-axis labels: '31% reduction' with arrow between bars.
  Sans-serif font, white background, light gray grid lines horizontal only. Title: 'Coefficient of Variation (CV) across 10
  Languages'.
aspect_ratio: '4:3'
summary: Compares cross-linguistic variation of RDD vs IWDD
figure_path: figures/fig2_v0.pdf
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/<the filename from its own `figure_path` above>} — INCLUDING the extension it actually has. Data figures are delivered as `.pdf` (vector, so their axis labels stay sharp) and concept figures as `.jpg`. Writing `.jpg` for a `.pdf` figure names a file that is not in figures/ and the build fails on it
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure}[placement], \includegraphics, \caption, \label, \end{figure} — one placement for every figure, see FLOAT PLACEMENT below. Constrain every \includegraphics with `width=\linewidth,height=0.85\textheight,keepaspectratio`. The height is a LAST RESORT, not the usual limit: it exists so a very tall figure cannot overrun the page, and at 0.4 it bound almost everything instead — a 1:1 confusion matrix printed at 50.9% and its 11 pt axis labels reached the page at 5.6 pt, below what any venue accepts. At 0.85 every ratio the paper prompt prescribes (21:9, 16:9, 4:3, 1:1) is limited by WIDTH, prints at 93% and keeps its text above 10 pt. Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

FLOAT PLACEMENT: every figure gets \begin{figure}[!htbp]. Measured, not chosen:
the document the aii-paper-to-latex skill sets up is ONE column, so `figure*` is
exactly as wide as `figure` (469.76pt either way) and gains nothing; and any
placement asking for a page TOP — `[!t]`, `[!tbp]` — floated the hero diagram above
the paper's own title on page 1, while `[!htbp]` did not. `[!htbp]` also gives LaTeX
four options, so a float can never be deferred to the end of the document, which one
option alone risks. Where the hero ENDS UP is decided by its [FIGURE:] marker in
paper_text, which is already placed near the end of the Introduction — preserve it.
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-19 00:23:20 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [3] SKILL-INPUT — aii-paper-to-latex · 2026-08-19 00:23:28 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated vector PDFs and JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figures (vector `.pdf` for data figures, `.jpg` for concept figures) and a bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.pdf}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS `[!htbp]` — all four options, so a float can never be deferred to the end of the
  document, which `[t]` or `[h]` alone risks. Do not ask for a page TOP: `[!t]` and
  `[!tbp]` both floated a figure ABOVE the paper's own title on page 1, where `[!htbp]`
  on the same document did not. Where a figure lands is decided by where it is declared
  in the text
- Use `figure`, never `figure*`. This document class is ONE column, so `figure*` is exactly
  as wide as `figure` (469.76pt either way) and gains nothing, while restricting the float
  to a page top
- ALWAYS constrain with `width` and `keepaspectratio`. Add `height` only as a
  LAST RESORT against a very tall figure overrunning the page, and keep it
  generous — `0.85\textheight`. A tight height cap binds on ordinary figures
  and LaTeX then shrinks the TEXT with them: at `0.4\textheight` a square
  figure printed at 50.9%, putting 11 pt axis labels on the page at 5.6 pt.
  The figure generator measures legibility at the figure's OWN size, so it
  cannot see this happen
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/` — all figure images (pre-generated, copied into workspace). Data
  figures are `.pdf` (vector — LaTeX renders their text at page resolution, which
  is what keeps axis labels sharp in print); concept figures are `.jpg`. Use each
  file's OWN extension in `\includegraphics`; there is no conversion step.
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-08-19 00:23:28 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````
