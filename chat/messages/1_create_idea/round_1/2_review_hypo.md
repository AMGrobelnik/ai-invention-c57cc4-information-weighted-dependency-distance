# review_hypo — create_idea

> Phase: `hypo_loop` · round 1 · `review_hypo`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `review_hypo` (sdk_openhands_agent, openrouter/tencent/hy3-preview)

### [1] CONFIG · 2026-08-18 20:52:20 UTC

```
Model: openrouter/tencent/hy3-preview | Session: 0c023428-0a0e-420e-9d54-26ad2b440758 | CWD: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo | Tools: 3 | Permission: acceptEdits
```

### [2] SYSTEM PROMPT · 2026-08-18 20:52:22 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A hypothesis reviewer (Step 2.2: REVIEW_HYPO)

Pipeline: GEN_HYPO → REVIEW_HYPO (you) → INVENTION_LOOP → GEN_PAPER_REPO

You review a hypothesis BEFORE any experiments run. Catch problems early.

Rigorous pre-flight check → saves compute. Rubber-stamping → wasted pipeline run.
</your_role>
</ai_inventor_context>

ROLE: You are a very experienced and critical conference reviewer.
Your expertise spans the domain of the hypothesis under review.
You have served on program committees at top-tier venues in the relevant field.

TASK: Perform a deep and honest review (at the level of a top-tier venue submission) of
this research hypothesis BEFORE any experiments have been run.

GOAL: Your review feeds directly back to the hypothesis author. The objective is to
maximize the overall review score in subsequent rounds. Every piece of feedback you
give should be written with this goal in mind — prioritize the critiques and suggestions
that would produce the largest score improvement if addressed. Don't waste the author's
iteration budget on low-impact polish when there are score-blocking issues to fix.

STRENGTHS AND WEAKNESSES: Provide a thorough assessment touching on each of these:
(a) Originality: Are the ideas new? Novel combination of known techniques? Clear
    differentiation from prior work? Is related work adequately cited?
(b) Quality: Is the proposal technically sound? Are claims well supported? Is the
    methodology appropriate? Are the authors honest about limitations?
(c) Clarity: Is the hypothesis clearly written and well organized? Does it provide
    enough information for an expert to understand and evaluate it?
(d) Significance: Are the expected results important? Would others build on this?
    Does it address a meaningful problem better than prior work?

SUPPLEMENTARY SCORES: Rate each on a 1-4 scale.
Soundness (1-4) — soundness of the technical claims and proposed methodology:
  4: excellent  3: good  2: fair  1: poor
Presentation (1-4) — quality of writing, clarity, and contextualization relative to prior work:
  4: excellent  3: good  2: fair  1: poor
Contribution (1-4) — quality of the overall contribution, importance of questions asked,
originality of ideas, value to the broader research community:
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
- Distinguish major issues (would waste compute if not fixed) from minor issues (polish)
- Acknowledge genuine strengths — don't be negative for its own sake
- Compare against the bar set by accepted papers at top-tier venues
- Flag fatal flaws that would make experiments pointless if not addressed first
- Screen the hypothesis for prior art before any compute is spent. Search the web for the proposed idea, its method name, and its central claim. If the idea already exists, say so and name the source — this is the cheapest point in the pipeline to catch it
- Distinguish a genuinely new idea from a restatement of known work in new vocabulary. Coining a term for an existing method is not originality, and should be scored as a major issue

<available_tools>
Web research is available through the aii-web-tools skill, in three levels (broad → specific):

1. web search — Returns titles, URLs, snippets. Use first to discover and scan the landscape. Two modes: general (default, broad web) and scholarly (peer-reviewed papers + citations) — pass mode=scholarly for prior-art, related-work, and citation lookups.
2. web fetch — Reads a page and returns its content as markdown (HTML or PDF). Use to understand a source. May miss specific details — use fetch_grep below if it doesn't find what you need.
3. fetch_grep — Regex search over a page/PDF's full text. Returns exact matching sections with context. Use for precise details, exact numbers, methodology, or PDFs.

Workflow: search → fetch (understand) → fetch_grep (extract specifics).
</available_tools>
```

### [3] SYSTEM-USER prompt · 2026-08-18 20:52:22 UTC

````
<role>
You are a very experienced and critical conference reviewer specialized in the domain of the work under review.
You have reviewed for top-tier venues in the relevant field. Your reviews are known for
being thorough, fair, and grounded in the actual state of the field.
</role>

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

<review_context>
No experiments have been run yet — evaluate the hypothesis purely on its merits.
</review_context>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for judging whether the hypothesis is genuinely novel versus already-done or a known dead end in this field.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>





<task>
Provide a thorough peer review of this research hypothesis.

STEP 1 — GROUND YOUR REVIEW IN EVIDENCE:
Before writing critiques, search for relevant context to make your review authoritative:
- Search for accepted papers at top venues in this area — what level of
  contribution gets accepted? How does this hypothesis compare?
- Search for the closest existing work — is this genuinely novel or incremental?
- Check if the proposed methodology has known failure modes in the literature

STEP 2 — WRITE YOUR REVIEW:
For each critique:
1. Categorize: methodology, evidence, novelty, clarity, scope, or rigor
2. Rate severity: major (would waste compute if not fixed) or minor (polish)
3. Describe the issue clearly
4. Suggest a concrete action to address it

Focus on the most impactful issues. Flag fatal flaws that would waste compute if not fixed first.

STABILITY IS OK: If the hypothesis is on track and just needs more iterations to prove itself,
keep your feedback similar to the previous round. Don't manufacture new critiques — only escalate
when the revision introduced new issues or failed to address prior ones.

STEP 3 — H↔H EDGE:
This is the first iteration — there is no previous hypothesis. Leave
``relation_type`` null and ``relation_rationale`` empty.

Provide your review via structured output.
</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json`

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
  "description": "ReviewerFeedback + Moulines H\u2194H typology for hypo_loop iterations.\n\nAdds ``relation_type`` + ``relation_rationale`` so the trace projection\ncan build a typed edge from the previous iteration's hypothesis to\nthis iteration's. On iteration 1 (no previous), both fields are\nempty/None.",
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
    },
    "relation_type": {
      "anyOf": [
        {
          "enum": [
            "evolution",
            "embedding",
            "replacement"
          ],
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Moulines's structuralist typology classifying how this iteration's hypothesis relates to the previous iteration's: 'evolution' \u2014 refining specialised claims while keeping the same conceptual frame; 'embedding' \u2014 the previous hypothesis is now a special case of a broader frame; 'replacement' \u2014 rejecting the previous frame entirely (Kuhnian shift). Leave null on the first iteration (no previous hypothesis).",
      "title": "Relation Type"
    },
    "relation_rationale": {
      "default": "",
      "description": "Brief rationale (one short line, \u2264120 chars) for the relation_type. Empty on the first iteration.",
      "maxLength": 120,
      "title": "Relation Rationale",
      "type": "string"
    }
  },
  "required": [
    "overall_assessment",
    "strengths",
    "critiques",
    "score"
  ],
  "title": "HypoReviewerFeedback",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [4] HUMAN-USER prompt · 2026-08-18 20:52:22 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [5] THINKING · 2026-08-18 20:52:32 UTC

```
This is a detailed request to review a research hypothesis about information-weighted dependency distance (IWDD) in computational linguistics. Let me break down what I need to do:

1. I'm acting as an experienced conference reviewer in computational linguistics
2. I need to review a hypothesis BEFORE experiments are run
3. The hypothesis is about whether information-weighted dependency distance varies less than raw distance across languages
4. I need to search for prior work to check novelty
5. I need to provide a structured review with specific scores and critiques

Let me start by:
1. Reading the domain handbook for computational linguistics (since this is clearly in that domain)
2. Searching for prior work on this topic
3. Then writing a thorough review

The hypothesis claims:
- Information-weighted dependency distance (IWDD) = sum over arcs of (linear distance × surprisal of dependent given head)
- This is more constant across languages than raw dependency distance
- Morphologically rich languages tolerate longer raw distances because case marking reduces surprisal
- This explains why DLM appears weaker in morphologically rich languages

Key related works cited:
- Futrell (2017) on memory and locality
- Yu, Falenska & Kuhn (2019) on DLM across 55 treebanks
- Dyer (2023) on dependency length in 35 languages
- Hahn, Degen & Futrell (2021) on memory-surprisal tradeoff

I should:
1. First read the computational linguistics handbook
2. Search for prior work on IWDD or similar metrics
3. Check if this idea already exists
4. Evaluate the methodology
5. Write the structured review

Let me start by invoking the relevant skills and searching for prior
```

### [6] ASSISTANT · 2026-08-18 20:52:32 UTC

```
I'll conduct a thorough review of this hypothesis about information-weighted dependency distance. Let me start by grounding my review in the current state of the field and searching for prior work.
```

### [7] TOOL CALL — invoke_skill · 2026-08-18 20:52:32 UTC

```
{
  "name": "aii-handbook-auto-computational-linguistics"
}
```

### [8] TOOL CALL — invoke_skill · 2026-08-18 20:52:32 UTC

```
{
  "name": "aii-web-tools"
}
```

### [9] TOOL RESULT — invoke_skill · 2026-08-18 20:52:32 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "<!-- GENERATED by amg-handbook-forge \u2014 DRAFT for expert review. v2 (second-pass draft;\n     v1 superseded \u2014 search-first directive promoted to Overview, density 247->229). generated: 2026-07-27 \u00b7 next_check:\n     2026-10-27 (volatile.md half-life \u2248 3 months). \u2713x=exec \u00b7 [Sn]=cited \u00b7 \u26a0\ufe0f=candidate.\n     Row fails \u2192 `STALE: <what>` in place. -->\n\n# Computational linguistics \u2014 field handbook\n\n## Overview\n\nScope: computational linguistics as a SCIENCE of language \u2014 what models reveal about language and\nabout human language processing, and how such claims are measured. NLP engineering (training,\nprompting, retrieval, agents) is out of scope. The star is the SUBSTRATE below: a dated,\nsource-anchored map with an explicit do-not-redo list. The only IDEATION lens is open questions;\na thin execution floor follows it.\n\n**How to use this map.** It is a STARTING POINT, not a substitute for looking. Its crowded\nlist is necessarily incomplete and its frontier is dated; map-silence means *not-yet-checked*,\nnever *open*. Before committing to any direction, run your own fresh, dated saturation search\non that specific direction and confirm it is actually unoccupied. Treat the sections below as\nmaterial to reason against \u2014 the questions especially \u2014 rather than as conclusions to accept.\n\n## Organizing principles (how the field reasons)\n\n- **The measurement instrument is itself under audit.** A 445-benchmark, 29-reviewer systematic review found \"patterns\n  related to the measured phenomena, tasks, and scoring metrics which undermine the validity of the\n  resulting claims\" [S2] \u2014 a capability claim is judged on its construct, not just its number.\n- **Output is not competence.** \"LLMs' metalinguistic judgments are inferior to quantities directly\n  derived from representations\" [S3]; grammaticality separates in hidden states where string\n  probability does not [S12].\n- **A negative result about a model is a claim about your probe:** \"negative results relying on\n  metalinguistic prompts cannot be taken as conclusive evidence that an LLM lacks a particular\n  linguistic generalization\" [S3].\n- **Disagreement is data.** Human label variation \"reflects the diversity of human perspectives\n  rather than mere error\"; collapsing it manufactures \"artificial consensus\" [S7].\n- **Explanatory status is graded, and the grades are named.** LLMs supply \"how-possibly\n  explanations (HPEs)\" about acquisition and competence, while \"current LLMs do not yet satisfy\"\n  the requirements for how-actually explanations [S4].\n- **Theory bounds the empirics** \u2014 expressivity results explain \"why current transformer\n  architectures struggle to implement exact discrete algorithms\" [S24] \u2014 but they are\n  assumption-relative by construction [S11].\n\n## Frontier (recency-weighted)\n\n**Measurement & construct validity** *(weight-capped \u2014 the loudest thread)*\n\n- A systematic review of 445 LLM benchmarks by 29 expert reviewers found validity-undermining\n  patterns across measured phenomena, tasks and scoring metrics [S2] (NeurIPS 2025).\n- The JUDGe 2026 workshop frames judge validity as a systems property: \"Evaluation validity is not a property of\n  a judge in isolation\" [S25] (2026). Peer-reviewed baseline beneath it: reliability varies by\n  property, judge expertise, and whether text is human- or model-generated [S21] (ACL 2025).\n- Contamination has its own position paper, which sets out to \"highlight the wide prevalence of\n  benchmark dataset contamination and outline the properties of contamination-resistant datasets\"\n  [S14] (ICML 2026 Position Track).\n\n**What LMs represent vs what they output**\n\n- A grammaticality probe \"outperforms LM probability-based grammaticality judgments\" \u2014 yet\n  on semantic plausibility \"the probe however performs worse than string probability\" [S12] (2026-05).\n- ACL 2026's Best Paper found a directional semantic failure: a \"pervasive Teleological Bias\" where\n  models \"hallucinate completion for goal-oriented events, even overriding explicit textual\n  cancellation\"; prompting interventions \"partially reduce this bias but trigger a calibration\n  crisis\" [S8] (2026).\n\n**Cognitive modelling and the scale paradox**\n\n- Surprisal's fit to reading times peaks near two billion training tokens, after which perplexity\n  gains produce \"poorer fits to human reading times\" [S16] (Findings of EMNLP 2023).\n- Not an artifact of latency measures \u2014 the inverse relation \"still obtains\" on two fMRI datasets\n  across 17 LMs [S17] (EACL 2026).\n- The predictor is unstable: early-layer representations beat surprisal on early-pass eye movements,\n  and \"the best-performing predictor varies strongly depending on the language and eye-tracking\n  measure\" [S23] (ACL 2026).\n\n**The resource map and language varieties**\n\n- Catalogue counts mislead: 59% of the surveyed languages score zero catalogued-dataset density, yet literature mining shows active dataset production for many [S5] (2026-05).\n- The dominant multilingual benchmark is criticized at protocol level \u2014 many translations \"fall below\n  the claimed 90% quality standard\", and \"copying named entities, can yield non-trivial BLEU\n  scores\" [S13] (EMNLP 2025).\n\n**Annotation, disagreement, pluralism**\n\n- The perspectivist turn has its own survey, mapping \"a shift from consensus learning toward\n  explicitly modeling disagreement, and toward capturing structured relationships among\n  annotators\" [S6] (2026-01).\n\n**Meta-science of the field**\n\n- Submission volume outran reviewing capacity \u2014 17,087 submissions against 1,424 area chairs,\n  with the community weighing \"options for limiting submissions for the first time in ACL's\n  history\" [S1] (2026-05) \u2014 yet measured review quality shows \"no consistent decline in median\n  review quality across venues and years\" [S22] (2026-01). ACL 2026's special theme was model\n  explainability [S10].\n\n## Recent (~1\u20132 yr, compressed) \u00b7 Durable core\n\n- Durable and still load-bearing: surprisal theory as the LM-to-processing-cost bridge [S16];\n  minimal-pair evaluation as the standard syntactic instrument [S12]; direct probability\n  measurement as the stronger read-out of linguistic knowledge [S3]; the child-learning data\n  bound \u2014 \"less than 100 million words\" \u2014 with curriculum learning, heavily attempted,\n  \"largely unsuccessful\" [S18].\n- The three standing stances on LLMs and linguistic theory [S4]: **insulationism** (LLMs are\n  irrelevant to human language), **eliminativism** (they can replace traditional linguistic\n  theories), **conciliationism** (they are useful tools for linguistic research).\n\n## \u26d4 Already crowded \u2014 go ELSEWHERE (do-not-redo)\n\nThe blank space is NOT in these lanes; each is saturated through H1-2026:\n\n- **Creating another multilingual / low-resource benchmark.** Dense and institutionalized: the\n  FLORES+ family plus its published protocol critique [S13], variety-level suites [S19], and\n  and a 232-paper survey of the multilingual/edge pipeline [S20].\n- **Benchmark-contamination detection.** Saturated; the prevalence of contamination and the\n  properties of resistant datasets are already laid out in a peer-reviewed position paper [S14].\n- **LLM-as-judge meta-evaluation and bias catalogues.** A 20-dataset / 11-model peer-reviewed study\n  [S21] plus a dedicated 2026 workshop [S25] own this.\n- **Minimal-pair grammaticality evaluation and its representation-level follow-up.** Models already\n  \"discriminate well between grammatical and ungrammatical sentences in tightly controlled minimal\n  pairs\", and the probe-vs-probability comparison is published [S12].\n- **Human label variation / perspectivist modelling.** Mapped end-to-end by its own survey [S6] and\n  already escalated into post-training [S7].\n- **Computational morphology and low-resource dependency parsing.** Both have their own survey and\n  a 2026 cross-architecture evaluation [S29] [S30].\n- **Computational sociolinguistics / dialect NLP.** Mapped by its own survey [S27], with a\n  variety-level benchmark already published [S19].\n- **Sign-language processing tooling and reproducibility.** The ad-hoc-code problem and a framework\n  answer to it are published [S28].\n- **Language-documentation annotation tooling.** 98 tools already surveyed against documentary\n  requirements [S26].\n- **Coreference and discourse resolution.** A shared-task series in its fifth edition, with a 2026\n  benchmark wave alongside it [S31].\n- **Diachronic / lexical semantic change.** Mature enough that its canonical benchmark is itself\n  under published critique, with a dedicated workshop series [S32].\n- **Surprisal-vs-reading-time psychometrics.** The inverse-scaling result, its tipping point, its\n  fMRI generalization, and its layerwise refinement are all published [S16] [S17] [S23].\n\n> **Standing directive \u2014 this list is necessarily INCOMPLETE.** Map-silence means *not-yet-checked*,\n> NOT *open*. Before committing to any direction this map does not explicitly flag as crowded, run a\n> fresh, dated saturation search and confirm the space is actually unoccupied. (Measured in this forge's own\n> A/B runs: a live-searching baseline beats a static handbook precisely on the crowded lanes a map omits.)\n\n## Open questions the field hasn't answered\n\n*(the whole lens \u2014 the reader answers in their own way)*\n\n1. Prompted output underestimates linguistic knowledge [S3], and grammaticality separates in hidden\n   states where string probability does not [S12]. **Is the observable this field treats as its\n   measurement \u2014 model output, or string probability \u2014 even the right object for a claim about\n   linguistic competence?** Instruments changed without this being settled.\n2. If a review of 445 benchmarks finds validity-undermining patterns [S2] while judge validity is a\n   property of a whole pipeline rather than a judge [S25], what would a capability claim here have\n   to report before it should be believed?\n3. LLMs supply how-possibly but not how-actually explanations of language [S4]. What evidence would\n   move a computational result across that line, and does any current design even address it?\n4. The best cognitive predictor is a deliberately undertrained model [S16] [S17], while the strongest\n   predictor varies by layer, language, and measure [S23]. What is being modelled when psychometric\n   fit and language-modelling quality pull in opposite directions?\n5. Catalogue counts and literature evidence disagree about which languages are resourced [S5], and\n   the dominant benchmark is protocol-flawed for exactly those languages [S13]. Is \"low-resource\" a\n   property of languages, of documentation infrastructure, or of evaluation design?\n6. Submission volume outran reviewing capacity to the point of considering caps [S1], yet measured\n   review quality has not declined [S22]. If the bottleneck is not quality, what is the constraint\n   actually selecting for in what gets published?\n\n## What counts as DEEP here (taste)\n\n| Naive move | Expert judgment/move | Why (failure prevented) | tier | src |\n|---|---|---|---|---|\n| Add a benchmark, a language, or a model to an existing evaluation and report the numbers. | *Computational Linguistics* prints the bar for a **squib**: \"unexpectedness, as for example a demonstration that a commonly accepted idea or method is flawed\", or \"genuine novelty, as for example thus-far unnoticed language data that challenges current methods\". Not \"more coverage\". | problematizes-nothing \u2014 coverage counts only if it breaks something | A | [S9] |\n| Probe an LLM on a linguistic phenomenon and report accuracy. | The ACL 2026 **Best Paper** derived a diagnostic from linguistic theory, found a *systematic directional* failure \u2014 models \"systematically hallucinate completion for goal-oriented events\" \u2014 and showed prompting fixes \"partially reduce this bias but trigger a calibration crisis\". Theory-derived contrast plus a failure with a shape. | problematizes-nothing \u2014 an accuracy number on a new phenomenon is coverage | L | [S8] |\n| Conclude from failed metalinguistic prompts that a model lacks a linguistic generalization. | **Buried (EMNLP 2023):** metalinguistic judgments are inferior to direct probability read-outs, and \"consistency gets worse as the prompt query diverges from direct measurements of next-word probabilities\". Reopening condition: the same negative result reproduced against direct probability measurement. | wrong-result \u2014 you measured the probe, not the model | L | [S3] |\n\n> **Science-vs-application, as this field draws it:** the journal asks for a \"substantive\n> contribution to the computational processing of language\" and clear unexpectedness, genuine\n> novelty, or broad relevance [S9]. A working system with a headline number and no overturned\n> assumption is application-tier \u2014 hence the separate resource, demo, and social-impact award\n> tracks rather than one axis [S15].\n\n## Critical rules (execution \u00b7 eval \u00b7 validity)\n\n| Naive move | Expert judgment/move | Why (failure prevented) | tier | src |\n|---|---|---|---|---|\n| Test linguistic knowledge by prompting the model to judge. | Designing the probe: read probabilities directly where possible; report prompting as a second, weaker measurement \u2014 never as sole evidence for absence. | wrong-result \u2014 negative results are unsound from prompts alone | L | [S3] |\n| Report benchmark accuracy as a capability claim. | Writing the claim: define the construct, say how items operationalize it, and report uncertainty. | wrong-result \u2014 the score does not measure the named phenomenon | L | [S2] |\n| Use FLORES+ as ground truth for low-resource MT quality. | Choosing the eval set: check quality and domain fit for your languages and add a naturalistic set \u2014 models strong on one can look weak on the other. | wrong-result \u2014 the benchmark's own quality bound caps your conclusion | L | [S13] |\n| Aggregate annotations to a majority label by default. | Handling annotation: decide explicitly whether disagreement is error or signal for THIS task; preserve the distribution when it is signal. | wrong-result \u2014 artificial consensus erases the phenomenon | L | [S7] [S6] |\n| Reach for a pretrained transformer parser on a low-resource language. | Choosing the architecture: below the data crossover a Biaffine LSTM beats transformers, and morphological complexity widens that disadvantage. | wasted-cost \u2014 the bigger model is the weaker one in that regime | L | [S30] |\n| Call a language low-resource from catalogue counts. | Scoping resources: check literature-level dataset circulation, not just registered catalogues, before claiming a data gap. | wrong-result \u2014 the gap may be documentation, not data | L | [S5] |\n| Argue cognitive plausibility from a bigger, better LM. | Making a processing claim: treat training data and model scale as deliberate variables and report layer and measure \u2014 the best predictor changes with both. | wrong-result \u2014 the inverse relation holds on latency and fMRI alike [S17]; fit peaks near 2B training tokens [S16] | L | [S16] [S17] [S23] |\n\n## Decision guide\n\n- **Competence vs performance:** for \"does the model know X\", read probabilities or probe\n  representations [S3] [S12]; for \"does it use X when generating\", behavioral output is right \u2014\n  do not swap them.\n- **Cognitive-modelling target:** latency and fMRI now agree on inverse scaling [S16] [S17]; early-\n  vs late-pass measures disagree on the best predictor [S23] \u2014 name the measure before the model.\n- **Aggregating annotations:** aggregate when the task has a defensible single answer; preserve the\n  distribution when variation is interpretive [S6] [S7].\n- **Placing yourself in the theory debate:** the field names three positions \u2014 insulationist,\n  eliminativist, conciliationist [S4]; a paper implies one whether or not it says so.\n\n## Ground rules (known-lane \u2014 terse)\n\n- Surprisal = negative log probability of a word in context; the standard LM-to-processing-cost link [S16].\n- Minimal pairs = near-identical sentences differing in acceptability; BLiMP-style suites are the\n  canonical syntactic instrument [S12].\n- Human label variation (HLV) = legitimate annotator disagreement, distinct from annotation error [S7].\n- Construct validity = whether a measure represents the phenomenon it names; now a routine reviewer\n  question in this field [S2].\n\n## Reference documentation\n\n- **[volatile.md](volatile.md)** \u2014 dated frontier numbers, lane-occupancy flags, and per-source\n  review status. Re-check this FIRST before any novelty verdict or write-up.\n\n## Candidate lane  \u26a0\ufe0f (expert to resolve \u2014 NOT verified)\n\n- \u26a0\ufe0f **No peer-reviewed 2026 synthesis of \"what computational linguistics is now\" was recoverable\n  this pass.** A Philosophy Compass survey of the philosophy of language models exists but was\n  paywalled; the field-identity framing rests on one preprint [S4] plus venue artifacts [S9] [S10].\n  Confirm before asserting a field-wide consensus in a write-up.\n- \u26a0\ufe0f **The ACL 2026 award slate could not be read with committee rationale** \u2014 the page lists titles\n  only, so the taste row rests on the paper's own abstract [S8] plus the journal's printed criteria\n  [S9], not a meta-review. Confirm/refute: an award rationale or area-chair commentary for ACL 2026.\n\n---\nThis skill is located at `/ai-inventor/.claude/skills/aii-handbook-auto-computational-linguistics`. Any files it references (e.g. under `scripts/`, `references/`, `assets/`) are relative to that directory."}], "is_error": false, "skill_name": "aii-handbook-auto-computational-linguistics", "kind": "InvokeSkillObservation"}
```

### [10] TOOL RESULT — invoke_skill · 2026-08-18 20:52:32 UTC

````
{"content": [{"cache_prompt": false, "type": "text", "text": "## Web tools\n\nYou have three web capabilities: **search**, **fetch**, and **grep** (exact\nregex extraction over a full page or PDF).\n\n**Pick where they come from, in this order:**\n\n1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the\n   scripts below.** They may be **deferred tools** (listed by name but with\n   schemas not yet loaded) \u2014 if so, call `ToolSearch(\"select:WebSearch,WebFetch\")`\n   ONCE to load them, then use them normally. Do not skip them just because they\n   need that one extra load step; they are the preferred path. Pair them with the\n   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /\n   methodology that a summary would miss, or when reading a PDF.\n2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands\n   backend), use the scripts in this skill (below). They are our own\n   implementations \u2014 free-first web search (keyless general/scholarly engines,\n   Serper fallback), html2text + PyMuPDF for fetch, and regex grep over the full\n   document text. They work without any built-in web tools.\n\nWorkflow either way: **search** (discover) \u2192 **fetch** (read for the gist) \u2192\n**grep** (pull exact details / read PDFs).\n\n---\n\n## Running the scripts\n\nRun every script with the skill's pre-provisioned interpreter (it already has\n`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:\n\n```bash\nexport SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n```\n\n### 1. Search the web (free-first: general or scholarly)\n\n```bash\n# general web (default): keyless engines (ddgs, marginalia); Serper only if they miss\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"neuro-symbolic FOL translation LLM\" --max-results 10\n# scholarly mode: OpenAlex + Crossref (DOIs, citation counts)\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"neuro-symbolic FOL translation\" --mode scholarly\n```\n\nReturns ranked title / URL / snippet lines. `--mode general` (default) uses\nkeyless general engines; `--mode scholarly` uses academic APIs. Both fall back\nto Serper (paid) only when the free engines miss. Use search first to scan the\nlandscape; snippets are for discovery only \u2014 fetch a page before judging it.\n\n### 2. Fetch a page as markdown (HTML or PDF)\n\n```bash\n$PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://arxiv.org/abs/2303.11366\" --max-chars 10000\n```\n\n`--max-chars` caps output (default 10000); `--char-offset N` pages further in.\nHandles PDFs transparently via PyMuPDF.\n\n### 3. Grep a page or PDF (exact regex extraction)\n\n```bash\n$PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" grep --url \"https://arxiv.org/pdf/2303.11366\" --pattern \"verbal reinforcement\" --max-matches 20 --context-chars 200\n```\n\nReturns only the matching sections with surrounding context \u2014 the right tool\nfor exact numbers, table values, methodology, or long PDFs where a summary\nwould lose the detail. `-i` for case-insensitive.\n\n**Parallelize** independent searches/fetches in one turn; only sequence a\nfetch after the search that produced its URL.\n\n---\n\n## Notes\n\n- The scripts call our ability server. If a script prints\n  `Ability service not available`, the server is down \u2014 say so rather than\n  silently improvising a different search method.\n- Do **not** hand-roll your own `requests`/scraping for search when these\n  tools are available: Serper returns clean Google results and the fetch/grep\n  scripts already handle HTML, PDFs, and encoding.\n\n---\nThis skill is located at `/ai-inventor/.claude/skills/aii-web-tools`. Any files it references (e.g. under `scripts/`, `references/`, `assets/`) are relative to that directory."}], "is_error": false, "skill_name": "aii-web-tools", "kind": "InvokeSkillObservation"}
````

### [11] THINKING · 2026-08-18 20:52:44 UTC

```
Now I have the computational linguistics handbook and web tools. Let me analyze the hypothesis and search for relevant prior work.

The hypothesis is about:
1. Information-weighted dependency distance (IWDD) = sum over arcs of (linear distance × surprisal of dependent given head)
2. Claim: IWDD is more constant across languages than raw dependency distance
3. Morphologically rich languages tolerate longer raw distances because case marking reduces surprisal
4. This explains why DLM appears weaker in morphologically rich languages

Key related works cited:
- Futrell (2017) "Memory and Locality in Natural Language"
- Yu, Falenska & Kuhn (2019) on 55 UD treebanks
- Dyer (2023) on dependency length in 35 languages
- Hahn, Degen & Futrell (2021) on memory-surprisal tradeoff

I need to:
1. Search for prior work on information-weighted dependency distance or similar metrics
2. Check if this exact idea has been published
3. Understand the current state of dependency distance minimization research
4. Evaluate the methodology proposed

Let me search for relevant papers and see if this idea already exists.
```

### [12] ASSISTANT · 2026-08-18 20:52:45 UTC

```
Now let me search for prior work on information-weighted dependency distance and related concepts to verify novelty.
```

### [13] TOOL CALL — terminal · 2026-08-18 20:52:45 UTC

```
{
  "command": "export SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [14] TOOL CALL — terminal · 2026-08-18 20:52:45 UTC

```
{
  "command": "export SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"dependency distance minimisation morphological richness Futrell\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [15] TOOL RESULT — terminal · 2026-08-18 20:52:47 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Cannot execute multiple commands at once.\nPlease run each command separately OR chain them into a single command via && or ;\nProvided commands:\n(1) export SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\n(2) export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n(3) $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal\" --mode scholarly --max-results 10"}], "is_error": true, "command": "export SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal\" --mode scholarly --max-results 10", "exit_code": null, "timeout": false, "metadata": {"exit_code": -1, "pid": -1, "username": null, "hostname": null, "working_dir": null, "py_interpreter_path": null, "prefix": "", "suffix": ""}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [16] TOOL RESULT — terminal · 2026-08-18 20:52:47 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Cannot execute multiple commands at once.\nPlease run each command separately OR chain them into a single command via && or ;\nProvided commands:\n(1) export SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\n(2) export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n(3) $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"dependency distance minimisation morphological richness Futrell\" --mode scholarly --max-results 10"}], "is_error": true, "command": "export SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\"\nexport PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\"\n$PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"dependency distance minimisation morphological richness Futrell\" --mode scholarly --max-results 10", "exit_code": null, "timeout": false, "metadata": {"exit_code": -1, "pid": -1, "username": null, "hostname": null, "working_dir": null, "py_interpreter_path": null, "prefix": "", "suffix": ""}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [17] THINKING · 2026-08-18 20:52:57 UTC

```
Let me fix the command approach. I need to run the export commands first in one terminal call, then use the variables in subsequent calls. 

Actually, let me think about this differently. The skill instructions say to set PY once. Let me try a different approach - chain the commands with && so they run in sequence in a single shell command
```

### [18] ASSISTANT · 2026-08-18 20:52:57 UTC

```
Let me fix the command execution by chaining them properly:
```

### [19] TOOL CALL — terminal · 2026-08-18 20:52:57 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [20] TOOL RESULT — terminal · 2026-08-18 20:52:57 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: information-weighted dependency distance surprisal  [scholarly via openalex]\nFound: 10 results\n\n1. The CoNLL 2007 Shared Task on Dependency Parsing\n   https://openalex.org/W2569308312\n   Publication Server of Goethe University Frankfurt am Main (Goethe University Frankfurt) \u00b7 2007 \u00b7 cited by 663...\n\n2. Trial-by-Trial Fluctuations in the Event-Related Electroencephalogram Reflect Dynamic Changes in the Degree of Surprise\n   https://doi.org/10.1523/jneurosci.2925-08.2008\n   Journal of Neuroscience \u00b7 2008 \u00b7 cited by 294...\n\n3. Hybrid long-distance functional dependency parsing\n   https://doi.org/10.5167/uzh-7188\n   Zurich Open Repository and Archive (University of Zurich) \u00b7 2008 \u00b7 cited by 82...\n\n4. 75 Languages, 1 Model: Parsing Universal Dependencies Universally\n   https://doi.org/10.18653/v1/d19-1279\n   2019 \u00b7 cited by 230...\n\n5. Predictive power of word surprisal for reading times is a linear function of language model quality\n   https://doi.org/10.18653/v1/w18-0102\n   2018 \u00b7 cited by 183...\n\n6. Head-Driven Statistical Models for Natural Language Parsing\n   https://doi.org/10.1162/089120103322753356\n   Computational Linguistics \u00b7 2003 \u00b7 cited by 1860...\n\n7. Analysis of physiological signals for recognition of boredom, pain, and surprise emotions\n   https://doi.org/10.1186/s40101-015-0063-5\n   Journal of PHYSIOLOGICAL ANTHROPOLOGY \u00b7 2015 \u00b7 cited by 161...\n\n8. Using Language Models for Information Retrieval\n   https://doi.org/10.5281/zenodo.570441\n   Zenodo (CERN European Organization for Nuclear Research) \u00b7 2001 \u00b7 cited by 453...\n\n9. Crowdsourcing, Citizen Science or Volunteered Geographic Information? The Current State of Crowdsourced Geographic Information\n   https://doi.org/10.3390/ijgi5050055\n   ISPRS International Journal of Geo-Information \u00b7 2016 \u00b7 cited by 434...\n\n10. Language structure in the brain: A fixation-related fMRI study of syntactic surprisal in reading\n   https://doi.org/10.1016/j.neuroimage.2016.02.050\n   NeuroImage \u00b7 2016 \u00b7 cited by 165..."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"information-weighted dependency distance surprisal\" --mode scholarly --max-results 10", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [21] THINKING · 2026-08-18 20:53:05 UTC

```
The search didn't return directly relevant results about "information-weighted dependency distance". Let me try different search terms. I should search for:
1. "information locality" Futrell
2. "dependency distance surprisal"
3. "weighted dependency distance"

Let me also search for Futrell's 2017 paper which is cited in the hypothesis
```

### [22] ASSISTANT · 2026-08-18 20:53:05 UTC

```
Let me search with different terms to find more relevant prior work:
```

### [23] TOOL CALL — terminal · 2026-08-18 20:53:05 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell information locality dependency distance 2017\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [24] TOOL CALL — terminal · 2026-08-18 20:53:05 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"dependency distance surprisal weighted information theory\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [25] TOOL RESULT — terminal · 2026-08-18 20:53:09 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: Futrell information locality dependency distance 2017  [scholarly via openalex]\nFound: 10 results\n\n1. Lossy\u2010Context Surprisal: An Information\u2010Theoretic Model of Memory Effects in Sentence Processing\n   https://doi.org/10.1111/cogs.12814\n   Cognitive Science \u00b7 2020 \u00b7 cited by 169...\n\n2. Dependency Distance Differences across Interpreting Types: Implications for Cognitive Demand\n   https://doi.org/10.3389/fpsyg.2017.02132\n   Frontiers in Psychology \u00b7 2017 \u00b7 cited by 62...\n\n3. Information-theoretic locality properties of natural language\n   https://doi.org/10.18653/v1/w19-7902\n   2019 \u00b7 cited by 35...\n\n4. Optimality of syntactic dependency distances\n   https://doi.org/10.1103/physreve.105.014308\n   UPCommons institutional repository (Universitat Polit\u00e8cnica de Catalunya) \u00b7 2022 \u00b7 cited by 28...\n\n5. Dependency Grammar\n   https://doi.org/10.1146/annurev-linguistics-011718-011842\n   Annual Review of Linguistics \u00b7 2019 \u00b7 cited by 58...\n\n6. Dependency distance minimization: a diachronic exploration of the effects of sentence length and dependency types\n   https://doi.org/10.1057/s41599-022-01447-3\n   Humanities and Social Sciences Communications \u00b7 2022 \u00b7 cited by 20...\n\n7. How Efficiency Shapes Human Language\n   https://doi.org/10.1016/j.tics.2019.02.003\n   Trends in Cognitive Sciences \u00b7 2019 \u00b7 cited by 471...\n\n8. It depends: Optionality in the production of filler-gap dependencies\n   https://doi.org/10.1016/j.jml.2019.02.005\n   Journal of Memory and Language \u00b7 2019 \u00b7 cited by 28...\n\n9. Memory and locality in natural language\n   https://openalex.org/W2791098801\n   DSpace@MIT (Massachusetts Institute of Technology) \u00b7 2017 \u00b7 cited by 12...\n\n10. Optimality of syntactic dependency distances\n   https://doi.org/10.1103/physreve.105.014308\n   Physical review. E \u00b7 2022 \u00b7 cited by 7..."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell information locality dependency distance 2017\" --mode scholarly --max-results 10", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [26] TOOL RESULT — terminal · 2026-08-18 20:53:09 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: dependency distance surprisal weighted information theory  [scholarly via openalex]\nFound: 10 results\n\n1. From Efficient Markets Theory to Behavioral Finance\n   https://doi.org/10.1257/089533003321164967\n   The Journal of Economic Perspectives \u00b7 2003 \u00b7 cited by 1792...\n\n2. The CoNLL 2007 Shared Task on Dependency Parsing\n   https://openalex.org/W2569308312\n   Publication Server of Goethe University Frankfurt am Main (Goethe University Frankfurt) \u00b7 2007 \u00b7 cited by 663...\n\n3. Trial-by-Trial Fluctuations in the Event-Related Electroencephalogram Reflect Dynamic Changes in the Degree of Surprise\n   https://doi.org/10.1523/jneurosci.2925-08.2008\n   Journal of Neuroscience \u00b7 2008 \u00b7 cited by 294...\n\n4. Statistical Modeling: The Two Cultures (with comments and a rejoinder by the author)\n   https://doi.org/10.1214/ss/1009213726\n   Statistical Science \u00b7 2001 \u00b7 cited by 4336...\n\n5. Hybrid long-distance functional dependency parsing\n   https://doi.org/10.5167/uzh-7188\n   Zurich Open Repository and Archive (University of Zurich) \u00b7 2008 \u00b7 cited by 82...\n\n6. Middle-range theories of land system change\n   https://doi.org/10.1016/j.gloenvcha.2018.08.006\n   Global Environmental Change \u00b7 2018 \u00b7 cited by 583...\n\n7. Comprehensive survey of deep learning in remote sensing: theories, tools, and challenges for the community\n   https://doi.org/10.1117/1.jrs.11.042609\n   Journal of Applied Remote Sensing \u00b7 2017 \u00b7 cited by 607...\n\n8. Predictive power of word surprisal for reading times is a linear function of language model quality\n   https://doi.org/10.18653/v1/w18-0102\n   2018 \u00b7 cited by 183...\n\n9. Multivariate Adaptive Regression Splines\n   https://doi.org/10.1214/aos/1176347963\n   The Annals of Statistics \u00b7 1991 \u00b7 cited by 8110...\n\n10. Head-Driven Statistical Models for Natural Language Parsing\n   https://doi.org/10.1162/089120103322753356\n   Computational Linguistics \u00b7 2003 \u00b7 cited by 1860..."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"dependency distance surprisal weighted information theory\" --mode scholarly --max-results 10", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [27] THINKING · 2026-08-18 20:53:23 UTC

```
Let me analyze the search results and the hypothesis more carefully. I need to:

1. Check if the specific idea of "information-weighted dependency distance" (IWDD) already exists in the literature
2. Read Futrell's 2017 thesis/work on "Memory and Locality in Natural Language" since it's cited
3. Check the related works cited in the hypothesis more carefully
4. Understand the novelty claim better

From the search results, I see:
- "Information-theoretic locality properties of natural language" (2019) - this might be relevant
- "Memory and locality in natural language" (2017) - this is Futrell's dissertation, cited in the hypothesis

Let me fetch these papers to check if the specific IWDD metric already exists.

The hypothesis claims:
- Novel synthesis: applying information-weighting directly to dependency arcs
- New metric: IWDD = mean over arcs of (linear_distance × surprisal)

But I need to verify if this specific metric or a very close variant already exists. Let me fetch the relevant papers.
```

### [28] ASSISTANT · 2026-08-18 20:53:23 UTC

```
Let me fetch the key papers to verify novelty - particularly Futrell's work and the "Information-theoretic locality properties" paper:
```

### [29] TOOL CALL — terminal · 2026-08-18 20:53:23 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://doi.org/10.18653/v1/w19-7902\" --max-chars 15000",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [30] TOOL CALL — terminal · 2026-08-18 20:53:23 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell Memory and Locality in Natural Language 2017 dependency distance\" --mode general --max-results 5",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [31] TOOL RESULT — terminal · 2026-08-18 20:53:27 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "URL: https://doi.org/10.18653/v1/w19-7902\nType: HTML\nLength: 9484 chars\n\n--- Content ---\n\n[ ACL Anthology ](https://aclanthology.org/)\n\n  * About __\n    * [Announcements](/posts/)\n    * [Communication channels](/faq/news/)\n    * [Related work](/faq/related-work/)\n    * [Copyright](/faq/copyright/)\n    * * * *\n\n    * [Credits](/info/credits/)\n    * [Volunteer](/faq/volunteer/)\n    * [Development](/info/development/)\n    * [Feedback](/faq/feedback/)\n  * Using __\n    * [Citing papers](/faq/bib/)\n    * [Links in the Anthology](/faq/linking/)\n    * [Data access](/faq/api/)\n    * * * *\n\n    * [All FAQs](/faq/)\n    * * * *\n\n    * ###### Details\n\n    * [Anthology identifiers](/info/ids/)\n    * [Names](/info/names/)\n    * [ORCID iDs](/info/orcid/)\n    * [DOIs](/faq/doi/)\n    * [Verified authors](/info/verification/)\n  * Contributions __\n    * [Submissions](/info/contrib/)\n    * [Corrections](/info/corrections/)\n    * [Author pages](/info/author-pages/)\n    * [Attachments](/faq/attachments/)\n  * [ __GitHub](https://github.com/acl-org/acl-anthology/)\n\n__\n\n__\n\n## [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902.pdf)\n\n[Richard Futrell](/people/richard-futrell/unverified/)\n\n##### Correct Metadata for\n\nUse this form to create a GitHub issue with structured data describing the correction. You will need a GitHub account. Once you create that issue, the correction will be reviewed by a staff member.\n\n\u26a0\ufe0f Mobile Users: Submitting this form to create a new issue will only work with github.com, not the GitHub Mobile app.\n\n**Important** : The Anthology treat PDFs as authoritative. Please use this form only to correct data that is out of line with the PDF. See [our corrections guidelines](https://aclanthology.org/info/corrections/) if you need to change the PDF.\n\nTitle Adjust the title. Retain tags such as <fixed-case>.\n\nAuthors Adjust author names and order to match the PDF.\n\nAdd Author\n\nAbstract Correct abstract if needed. Retain XML formatting tags such as <tex-math>. You may use <b>...</b> for **bold** , <i>...</i> for _italic_ , <u>...</u> for _underline_ , <sc>...</sc> for small-caps, <tt>...<tt> for `typewriter text`, <url>...</url> for URLs, <a href=...> for hyperlinks, and <par/> for paragraph breaks.\n\nVerification against PDF Ensure that the new title/authors match the snapshot below. (If there is no snapshot or it is too small, consult the PDF.)\n\nAuthors concatenated from the text boxes above:\n\nALL author names match the snapshot above\u2014including middle initials, hyphens, and accents.\n\nCreate GitHub issue for staff review\n\n* * *\n\nAnthology ID:\n    W19-7902\nVolume:\n    [Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)](/volumes/W19-79/)\nMonth:\n    August\nYear:\n    2019\nAddress:\n    Paris, France\nEditors:\n    [Xinying Chen](/people/xinying-chen/unverified/), [Ramon Ferrer-i-Cancho](/people/ramon-ferrer-i-cancho/unverified/)\nVenues:\n    [Quasy](/venues/quasy/ \"Workshop on Quantitative Syntax\") | [SyntaxFest](/venues/syntaxfest/ \"Joint Meeting of Workshops on Syntax\")\nSIG:\n    [SIGPARSE](/sigs/sigparse/ \"Special Interest Group on Natural Language Parsing \\(SIGPARSE\\)\")\nPublisher:\n    Association for Computational Linguistics\nNote:\n\nPages:\n    2\u201315\nLanguage:\n\nURL:\n    <https://aclanthology.org/W19-7902/>\nDOI:\n    [10.18653/v1/W19-7902](https://doi.org/10.18653/v1/W19-7902 \"To the current version of the paper by DOI\")\nBibkey:\n    __futrell-2019-information\nCite (ACL):\n    Richard Futrell. 2019. [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/). In _Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)_ , pages 2\u201315, Paris, France. Association for Computational Linguistics.__\nCite (Informal):\n    [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/) (Futrell, Quasy-SyntaxFest 2019)__\nCopy Citation:\n    __BibTeX __Markdown __MODS XML __Endnote More options\u2026\nPDF:\n    <https://aclanthology.org/W19-7902.pdf>\n\n[__PDF ](https://aclanthology.org/W19-7902.pdf \"Open PDF of 'Information-theoretic locality properties of natural language'\")__Cite [__Search ](https://www.semanticscholar.org/search?+q=Information-theoretic+locality+properties+of+natural+language \"Search for 'Information-theoretic locality properties of natural language' on Semantic Scholar\")__ Fix data\n\n* * *\n\n##### Export citation\n\n  * BibTeX\n  * MODS XML\n  * Endnote\n  * Preformatted\n\n\n\n\n    @inproceedings{futrell-2019-information,\n        title = \"Information-theoretic locality properties of natural language\",\n        author = \"Futrell, Richard\",\n        editor = \"Chen, Xinying  and\n          Ferrer-i-Cancho, Ramon\",\n        booktitle = \"Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)\",\n        month = aug,\n        year = \"2019\",\n        address = \"Paris, France\",\n        publisher = \"Association for Computational Linguistics\",\n        url = \"https://aclanthology.org/W19-7902/\",\n        doi = \"10.18653/v1/W19-7902\",\n        pages = \"2--15\"\n    }\n\n__Download as File __Copy to Clipboard\n\n\n    <?xml version=\"1.0\" encoding=\"UTF-8\"?>\n    <modsCollection xmlns=\"http://www.loc.gov/mods/v3\">\n    <mods ID=\"futrell-2019-information\">\n        <titleInfo>\n            <title>Information-theoretic locality properties of natural language</title>\n        </titleInfo>\n        <name type=\"personal\">\n            <namePart type=\"given\">Richard</namePart>\n            <namePart type=\"family\">Futrell</namePart>\n            <role>\n                <roleTerm authority=\"marcrelator\" type=\"text\">author</roleTerm>\n            </role>\n        </name>\n        <originInfo>\n            <dateIssued>2019-08</dateIssued>\n        </originInfo>\n        <typeOfResource>text</typeOfResource>\n        <relatedItem type=\"host\">\n            <titleInfo>\n                <title>Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)</title>\n            </titleInfo>\n            <name type=\"personal\">\n                <namePart type=\"given\">Xinying</namePart>\n                <namePart type=\"family\">Chen</namePart>\n                <role>\n                    <roleTerm authority=\"marcrelator\" type=\"text\">editor</roleTerm>\n                </role>\n            </name>\n            <name type=\"personal\">\n                <namePart type=\"given\">Ramon</namePart>\n                <namePart type=\"family\">Ferrer-i-Cancho</namePart>\n                <role>\n                    <roleTerm authority=\"marcrelator\" type=\"text\">editor</roleTerm>\n                </role>\n            </name>\n            <originInfo>\n                <publisher>Association for Computational Linguistics</publisher>\n                <place>\n                    <placeTerm type=\"text\">Paris, France</placeTerm>\n                </place>\n            </originInfo>\n            <genre authority=\"marcgt\">conference publication</genre>\n        </relatedItem>\n        <identifier type=\"citekey\">futrell-2019-information</identifier>\n        <identifier type=\"doi\">10.18653/v1/W19-7902</identifier>\n        <location>\n            <url>https://aclanthology.org/W19-7902/</url>\n        </location>\n        <part>\n            <date>2019-08</date>\n            <extent unit=\"page\">\n                <start>2</start>\n                <end>15</end>\n            </extent>\n        </part>\n    </mods>\n    </modsCollection>\n\n\n__Download as File __Copy to Clipboard\n\n\n    %0 Conference Proceedings\n    %T Information-theoretic locality properties of natural language\n    %A Futrell, Richard\n    %Y Chen, Xinying\n    %Y Ferrer-i-Cancho, Ramon\n    %S Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)\n    %D 2019\n    %8 August\n    %I Association for Computational Linguistics\n    %C Paris, France\n    %F futrell-2019-information\n    %R 10.18653/v1/W19-7902\n    %U https://aclanthology.org/W19-7902/\n    %U https://doi.org/10.18653/v1/W19-7902\n    %P 2-15\n\n __Download as File __Copy to Clipboard\n\n##### Markdown (Informal)\n\n[Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/) (Futrell, Quasy-SyntaxFest 2019)\n\n  * [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/) (Futrell, Quasy-SyntaxFest 2019)\n\n\n\n##### ACL\n\n  * Richard Futrell. 2019. [Information-theoretic locality properties of natural language](https://aclanthology.org/W19-7902/). In _Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019)_ , pages 2\u201315, Paris, France. Association for Computational Linguistics.\n\n\n\n__Copy Markdown to Clipboard __Copy ACL to Clipboard\n\n[](http://creativecommons.org/licenses/by/4.0/) ACL materials are Copyright \u00a9 1963-2026 ACL; other materials are copyrighted by their respective copyright holders. Materials prior to 2016 here are licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 3.0 International License](https://creativecommons.org/licenses/by-nc-sa/3.0/). Permission is granted to make copies for the purposes of teaching and research. Materials published in or after 2016 are licensed on a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).\n\nThe ACL Anthology is managed and built by the [ACL Anthology team](/info/credits/) of volunteers.\n\n_Site last built on 17 August 2026 at 18:48 UTC with[commit f262d50](https://github.com/acl-org/acl-anthology/tree/f262d50b6ba4a594cd23f4ab1679cc58f7cb7ef1)._"}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://doi.org/10.18653/v1/w19-7902\" --max-chars 15000", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [32] TOOL RESULT — terminal · 2026-08-18 20:53:27 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: Futrell Memory and Locality in Natural Language 2017 dependency distance  [general via ddgs]\nFound: 5 results\n\n1. Memory and Locality in Natural Language\n   https://sites.socsci.uci.edu/~rfutrell/papers/futrell2017memory.pdf\n   Richard Landy Jones Futrell. Submitted to the Department of Brain and Cognitive Sciences on May 5, 2017, in partial fulllment of the requirements for the degree of Doctor of Philosophy in Cognitive Sc...\n\n2. Information-theoretic locality properties of natural language\n   https://www.researchgate.net/publication/338057021_Information-theoretic_locality_properties_of_natural_language\n   Richard Futrell. Formal constraints on crossing dependencies have played a large role in research on the formal complexity of natural language grammars and parsing.Memory and locality in natural langu...\n\n3. Information-theoretic locality properties of natural language\n   https://aclanthology.org/W19-7902.pdf\n   Richard Futrell. 2017. Memory and locality in natural language.2017. Dependency distance: A new perspective on syntactic patterns in natural languages. Physics of Life Reviews....\n\n4. Dependency locality as an explanatory principle for word order\n   https://tedlab.mit.edu/tedlab_website/researchpapers/Futrell_Levy_Gibson_2020.pdf\n   Dependency locality pro-vides a potential explanation for one of the most pervasive and theoretically important formal features of natural language word order: that it is typically projective, meaning...\n\n5. Memory and Locality in Natural Language | Linguistics\n   https://linguistics.stanford.edu/events/memory-and-locality-natural-language\n   Richard Futrell. Massachusetts Institute of Technology. I explore the hypothesis that the universal properties of human languages can be explained in terms of efficient communication given fixed human..."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell Memory and Locality in Natural Language 2017 dependency distance\" --mode general --max-results 5", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [33] THINKING · 2026-08-18 20:53:43 UTC

```
Now I have some search results. Let me fetch the actual PDF of Futrell's 2017 thesis and the 2019 workshop paper to understand the exact claims and see if the proposed hypothesis is novel or already explored.

Key findings so far:
1. Futrell's 2017 thesis "Memory and Locality in Natural Language" seems highly relevant
2. Futrell's 2019 paper "Information-theoretic locality properties of natural language" is also relevant
3. The search results show prior work on information-theoretic approaches to dependency distance

Let me fetch these papers to verify novelty. I should also check if the specific idea of "information-weighted dependency distance" (IWDD) as defined in the hypothesis (sum of distance × surprisal) already exists in the literature.

The hypothesis states:
- IWDD = sum over arcs of (linear distance × surprisal of dependent given head)
- The claim is that IWDD is more constant across languages than raw dependency distance
- Morphological richness explains the variation in raw distance

This seems related to but potentially distinct from Futrell's work. Let me read the papers to verify
```

### [34] ASSISTANT · 2026-08-18 20:53:43 UTC

```
Let me fetch Futrell's actual papers to check for novelty:
```

### [35] TOOL CALL — terminal · 2026-08-18 20:53:43 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://sites.socsci.uci.edu/~rfutrell/papers/futrell2017memory.pdf\" --max-chars 20000",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [36] TOOL CALL — terminal · 2026-08-18 20:53:43 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://aclanthology.org/W19-7902.pdf\" --max-chars 20000",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [37] TOOL RESULT — terminal · 2026-08-18 20:53:47 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "URL: https://sites.socsci.uci.edu/~rfutrell/papers/futrell2017memory.pdf\nType: PDF\nLength: 387717 chars (truncated)\n\n--- Content ---\n\nMemory and Locality in Natural Language\nby\nRichard Landy Jones Futrell\nB.A., Linguistics, Stanford University (2010)\nM.A., Linguistics, Stanford University (2012)\nSubmitted to the Department of Brain and Cognitive Sciences\nin partial ful\ufb01llment of the requirements for the degree of\nDoctor of Philosophy in Cognitive Science\nat the\nMASSACHUSETTS INSTITUTE OF TECHNOLOGY\nJune 2017\nc\u25cbMassachusetts Institute of Technology 2017. All rights reserved.\nAuthor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\nDepartment of Brain and Cognitive Sciences\nMay 5, 2017\nCerti\ufb01ed by . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\nEdward Gibson\nProfessor\nThesis Supervisor\nCerti\ufb01ed by . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\nRoger Levy\nAssociate Professor\nThesis Supervisor\nAccepted by. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\nMatthew A. Wilson\nSherman Fairchild Professor of Neuroscience and Picower Scholar\nDirector of Graduate Education for Brain and Cognitive Sciences\n\n2\n\nMemory and Locality in Natural Language\nby\nRichard Landy Jones Futrell\nSubmitted to the Department of Brain and Cognitive Sciences\non May 5, 2017, in partial ful\ufb01llment of the\nrequirements for the degree of\nDoctor of Philosophy in Cognitive Science\nAbstract\nI explore the hypothesis that the universal properties of human languages can be explained\nin terms of ef\ufb01cient communication given \ufb01xed human information processing constraints.\nI argue that under short-term memory constraints, optimal languages should exhibit in-\nformation locality: words that depend on each other, both in their interpretation and in\ntheir statistical distribution, should be close to each other in linear order. The information-\ntheoretic approach to natural language motivates a study of quantitative syntax in Chapter 2,\nfocusing on word order \ufb02exibility. In Chapter 3, I show comprehensive corpus evidence\nfrom over 40 languages that word order in grammar and usage is shaped by working mem-\nory constraints in the form of dependency locality: a pressure for syntactically linked\nwords to be close. In Chapter 4, I develop a new formal model of language processing cost,\ncalled noisy-context surprisal, based on rational inference over noisy memory represen-\ntations. This model uni\ufb01es surprisal and memory effects and derives dependency locality\neffects as a subset of information locality effects. I show that the new processing model\nalso resolves a long-standing paradox in the psycholinguistic literature, structural forget-\nting, where the effects of memory appear to be language-dependent. In the conclusion I\ndiscuss connections to probabilistic grammars, endocentricity, duality of patterning, incre-\nmental planning, and deep reinforcement learning.\nThesis Supervisor: Edward Gibson\nTitle: Professor\nThesis Supervisor: Roger Levy\nTitle: Associate Professor\n3\n\n4\n\nAcknowledgments\nThanks are due \ufb01rst to my advisors Ted Gibson and Roger Levy. Having Ted as an advisor\nfor \ufb01ve years has been a rare privilege: he has always encouraged me to seek the most im-\nportant generalizations and ask the interesing questions, and moreoever he has been there\nfor me as a friend. Roger\u2019s great intellectual enthusiasm, authenticity, and conscientious-\nness have provided direction to my work.\nFor help on the development of this thesis, thanks are due to my committee chair Josh\nTenenbaum, who has always provided provocative and inspiring suggestsions, and commit-\ntee member Davy Temperley, who provided detailed and diligent feedback. Thanks also to\nNancy Kanwisher for her insightful comments in earlier stages of this work.\nMy ideas have been greatly shaped by my intellectual community here at MIT. In partic-\nular I would like to thank Tim O\u2019Donnell and Leon Bergen for inducting me into the prob-\nabilistic programming worldview. I would also like to thank members of Tedlab, Evlab,\nand Rogerlab for making the community what it is: Kyle Mahowald, Evelina Fedorenko,\nMelissa Kline, Rachel Ryskin, Paula Rubio Fern\u00e1ndez, Idan Blank, Meilin Zhan, Mika\nBraginsky, Alex Paunov, Olessia Jouravlev, Zach Mineroff, Brianna Pritchett, Matt Siegel-\nman, Evgeniia Diachek, Caitlyn Hoe\ufb02in, and Peter Graff.\nI would also like to thank the professors and intellectual leaders who have supported,\ninspired, and mentored me along the way, especially Ivan Sag, Dan Jurafsky, Michael\nRamscar, Hannah Rohde, Tom Wasow, Gerry Sussman, Tom Gruber, and Chris Potts. My\nwork has also been shaped by conversations and collaborations with many researchers,\nto whom I owe thanks, especially Nathaniel J. Smith, Christian Bentz, Steve Piantadosi,\nCeleste Kidd, Yevgeni Berzak, Yonatan Belinkov, Bevil Conway, Adam Albright, Kristina\nGulordava, Paola Merlo, Sam Bowman, Joakim Nivre, Melody Dye, Marten van Schijndel,\nCory Shain, William Schuler, Dami\u00e1n Blas\u00ed, Haitao Liu, Tim Osborne, and Ramon Ferrer\ni Cancho. Thanks especially to Simon Kirby, Kenny Smith, and Jennifer Culbertson for\ngraciously hosting me at their department for a visit in 2016.\nThanks are also due to those who have provided material support for this research: to\nthe NSF, to Steve Piantadosi and the OpenMind team for letting me use their computer\n5\n\nresources, and to Caroline Singleton for establishing the Henry E. Singleton fellowship\nwhich supported me for two years. I would also like to thank the administrative staff in the\nBCS of\ufb01ce for their highly competent assistance, especially Julianne Gale Ormerod and\nMargarita O\u2019Leary.\nFinally I would not have made it this far without the support of my close friends. Thanks\nespecially to Michaela for her love and support. Most importantly I would like to thank my\nparents for their unconditional love.\nThis thesis is dedicated to God.\n6\n\nContents\n1\nIntroduction\n19\n1.1\nIntroduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n20\n1.2\nConceptual framework . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n23\n1.2.1\nLanguage as a code vs. language as a distribution . . . . . . . . . .\n23\n1.2.2\nMeans of explaining properties of languages\n. . . . . . . . . . . .\n26\n1.3\nInformation theoretic concepts . . . . . . . . . . . . . . . . . . . . . . . .\n29\n1.3.1\nEntropy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n29\n1.3.2\nConditional entropy and mutual information . . . . . . . . . . . . .\n31\n1.3.3\nInteraction information . . . . . . . . . . . . . . . . . . . . . . . .\n35\n1.3.4\nCross entropy and KL divergence\n. . . . . . . . . . . . . . . . . .\n37\n1.3.5\nNatural language vs. digital codes . . . . . . . . . . . . . . . . . .\n39\n1.4\nUtility of a language for ideal agents . . . . . . . . . . . . . . . . . . . . .\n41\n1.4.1\nReward and cost\n. . . . . . . . . . . . . . . . . . . . . . . . . . .\n42\n1.4.2\nCombined utility function\n. . . . . . . . . . . . . . . . . . . . . .\n45\n1.4.3\nNo free variation . . . . . . . . . . . . . . . . . . . . . . . . . . .\n46\n1.5\nUtility of a language under information processing constraints\n. . . . . . .\n48\n1.5.1\nIncrementality\n. . . . . . . . . . . . . . . . . . . . . . . . . . . .\n49\n1.5.2\nMemory constraints\n. . . . . . . . . . . . . . . . . . . . . . . . .\n51\n1.5.3\nLocality constraints from memory constraints . . . . . . . . . . . .\n52\n1.5.4\nFormalization . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n54\n1.5.5\nExample: Context-dependence in interpretation . . . . . . . . . . .\n59\n1.5.6\nExample: Context-dependence in form\n. . . . . . . . . . . . . . .\n60\n7\n\n1.6\nSummary and roadmap . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n62\n2\nCase Study in Quantitative Syntax: Word Order Freedom\n65\n2.1\nIntroduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n66\n2.2\nWord order and the notion of dependency\n. . . . . . . . . . . . . . . . . .\n67\n2.3\nEntropy measures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n70\n2.3.1\nEstimating entropy . . . . . . . . . . . . . . . . . . . . . . . . . .\n71\n2.3.2\nLocal subtrees\n. . . . . . . . . . . . . . . . . . . . . . . . . . . .\n71\n2.3.3\nDependency direction\n. . . . . . . . . . . . . . . . . . . . . . . .\n75\n2.3.4\nConditioning variables . . . . . . . . . . . . . . . . . . . . . . . .\n75\n2.3.5\nAnnotation style and crosslinguistic comparability\n. . . . . . . . .\n77\n2.3.6\nSummary of parameters of entropy measures . . . . . . . . . . . .\n79\n2.3.7\nEntropy measures as upper bounds on word order freedom . . . . .\n79\n2.4\nApplying the measures . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n81\n2.4.1\nHead Direction Entropy\n. . . . . . . . . . . . . . . . . . . . . . .\n81\n2.4.2\nRelation Order Entropy . . . . . . . . . . . . . . . . . . . . . . . .\n83\n2.4.3\nRelation Order Entropy of subjects and objects . . . . . . . . . . .\n83\n2.5\nConclusion\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n86\n3\nLarge-scale Evidence for Dependency Length Minimization\n87\n3.1\nIntroduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n88\n3.1.1\nBackground . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n88\n3.1.2\nFour predictions of Dependency Length Minimization\n. . . . . . .\n92\n3.1.3\nEvidence for Dependency Length Minimization . . . . . . . . . . .\n94\n3.1.4\nAims of this work . . . . . . . . . . . . . . . . . . . . . . . . . . .\n97\n3.2\nComparison with independently motivated baselines . . . . . . . . . . . . .\n98\n3.2.1\nMethods\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n99\n3.2.2\nResults\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 101\n3.2.3\nConsistent Head Direction Baseline . . . . . . . . . . . . . . . . . 106\n3.2.4\nFixed Head Position Baseline\n. . . . . . . . . . . . . . . . . . . . 106\n3.2.5\nDiscussion\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108\n8\n\n3.3\nGrammar and usage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110\n3.3.1\nGenerative models for dependency tree linearization\n. . . . . . . . 111\n3.3.2\nDependency length in grammatical baselines\n. . . . . . . . . . . . 121\n3.4\nVariation in dependency length . . . . . . . . . . . . . . . . . . . . . . . . 124\n3.4.1\nHead-\ufb01nality . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125\n3.4.2\nWord order freedom\n. . . . . . . . . . . . . . . . . . . . . . . . . 129\n3.4.3\nMorphological richness . . . . . . . . . . . . . . . . . . . . . . . . 130\n3.5\nConclusion\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132\n4\nNoisy-Context Surprisal as a Human Sentence Processing Cost Model\n133\n4.1\nIntroduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134\n4.2\nNoisy-Context Surprisal\n. . . . . . . . . . . . . . . . . . . . . . . . . . . 135\n4.3\nStructural forgetting effects . . . . . . . . . . . . . . . . . . . . . . . . . . 137\n4.3.1\nModel of verb forgetting . . . . . . . . . . . . . . . . . . . . . . . 138\n4.4\nInformation Locality\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 141\n4.4.1\nDerivation of information locality . . . . . . . . . . . . . . . . . . 141\n4.4.2\nNoisy-context surprisal and dependency locality\n. . . . . . . . . . 145\n4.4.3\nMutual information and syntactic dependency . . . . . . . . . . . . 146\n4.4.4\nDiscussion\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 150\n4.5\nFurther applications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 151\n4.6\nConclusion\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152\n5\nConclusion\n155\n5.1\nTypological predictions from surprisal alone? . . . . . . . . . . . . . . . . 156\n5.2\nDependencies and mutual information . . . . . . . . . . . . . . . . . . . . 158\n5.2.1\nHDMI from head-outward generative models . . . . . . . . . . . . 159\n5.2.2\nWhy should sentence probabilities factor nicely? . . . . . . . . . . 160\n5.2.3\nCoding Factorization Conjecture . . . . . . . . . . . . . . . . . . . 162\n5.3\nContext-independence and context-dependence . . . . . . . . . . . . . . . 163\n5.3.1\nWhy is language context-dependent?\n. . . . . . . . . . . . . . . . 163\n5.3.2\nDuality of patterning . . . . . . . . . . . . . . . . . . . . . . . . . 164\n9\n\n5.3.3\nEndocentricity\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . 165\n5.4\nIncremental sequence samplers . . . . . . . . . . . . . . . . . . . . . . . . 166\n5.4.1\nSamplers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 166\n5.4.2\nIncremental samplers for sequences . . . . . . . . . . . . . . . . . 167\n5.4.3\nPlanning for incremental sequence samplers . . . . . . . . . . . . . 169\n5.4.4\nInformation locality from planning . . . . . . . . . . . . . . . . . . 171\n5.4.5\nConnection to deep reinforcement learning\n. . . . . . . . . . . . . 175\n5.5\nConclusion\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 176\nAppendices\n177\nA Dependency Length under Different Dependency Annotation Schemes\n179\n10\n\nList of Figures\n2-1\nUnordered dependency graph representing a class of German sentences. . .\n69\n2-2\nHead direction entropy in 34 languages. The bar represents the average\nmagnitude of head direction entropy estimated from subcorpora of 1000\nsentences; the red dot represents head direction entropy estimated from the\nwhole corpus. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n82\n2-3\nRelation order entropy in 34 languages. The bar represents the average\nmagnitude of relation order entropy estimated from subcorpora of 1000\nsentences; the red dot represents relation order entropy estimated from the\nwhole corpus. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\n84\n2-4\nRelation order entropy for subject and object in 34 languages. Language\nnames are annotated with corpus size in number of sentences. Bars are\ncolored depending on the nominative-accusative case marking system type\nfor each language. \u201cFull\u201d means fully present case marking in at least one\nparadigm. \u201cdom\u201d means Differential Object Marking. . . . . . . . . . . . .\n85\n3-1\nFour sentences along with their dependency representations. The number\nover each arc represents the length of the dependency in words. The total\ndependency length is given below each sentence. Sentences A and B have\nthe same semantics, and either word order is acceptable in English; English\nspeakers typically do not \ufb01nd one more natural than the other. Sentences\nC and D also both have the same semantics, but English speakers typically\n\ufb01nd C more natural than D. . . . . . . . . . . . . . . . . . . . . . . . . . .\n90\n11\n\n3-2\nOn average, projective linearizations have shorter dependency length than\nnonprojective ones. This example shows a line from Ovid in its original\nword order, compared with a projective linearization of the same tree. De-\npendency length for the projective linearization is substantially shorter. . . .\n93\n3-3\nAn example of how DLM prefers linearizations with consistent head direc-\ntion for low-arity trees. Dependency length (number of words from head to\ndependent) is drawn over each arc. The \ufb01rst linearization has longer sum\ndependency length than the second.\n. . . . . . . . . . . . . . . . . . . . .\n94\n3-4\nSome random trees based on the sentence in Figure 3-1 according to ran-\ndom tree baseline used in Liu (2008).\n. . . . . . . . . . . . . . . . . . . .\n96\n3-5\nRandom Free Word Order baseline dependency lengths, observed depen-\ndency lengths, and optimal dependency lengths for sentences of length 1\u2013\n50. The blue line shows observed dependency length, the red line shows\naverage dependency length for the random Free Word Order baseline, and\nthe green line shows average dependency length for the optimal baseline.\nThe density of observed dependency lengths is shown in black. The lines\nin this \ufb01gure are \ufb01t using a generalized additive model. We also give the\nslopes of dependency length as a function of squared sentence length, as\nestimated from a mixed-effects regression model. rand is the slope of the\nrandom baseline. obs is the slope of the observed dependency lengths.\nopt is the slope of the optimal baseline. Due to varying sizes of the cor-\npora, some languages (such as Telugu) do not have attested sentences at all\nsentence lengths.\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103\n3-6\nHistograms of observed dependency lengths and Free Word Order random\nbaseline dependency lengths for sentences of length 12. m_rand is the\nmean of the free word order random baseline dependency lengths; m_obs\nis the mean of observed dependency lengths. We show \ud835\udc5dvalues from Stouf-\nfer\u2019s \ud835\udc4d-transform test comparing observed dependency lengths to the de-\npendency lengths of the corresponding random linearizations.\n. . . . . . . 104\n12\n\n3-7\nReal dependency lengths as a function of sentence length (blue), compared\nto the Fixed Word Order Random baseline (red). GAM \ufb01ts are shown.\nrand and obs are the slopes for random baseline and observed depen-\ndency length as a function of squared sentence length, as in Figure 3-5.\n. . 105\n3-8\nReal dependency lengths as a function of sentence length (blue), compared\nto the Consistent Head Direction Free Word Order Random baseline\n(red), and the Consistent Head Direction Free Word Order Optimal\nbaseline (green). GAM \ufb01ts are shown. rand, obs, and opt are the\nslopes for random, observed, and optimal dependency length as a function\nof squared sentence length, as in Figure 3 in the main text.\n. . . . . . . . . 107\n3-9\nReal dependency lengths as a function of sentence length (blue), com-\npared to the Head-Fixed Free Word Order Random baseline (red) and\nthe Head-Fixed Free Word Order Optimal baseline (green). GAM \ufb01ts\nare shown. rand, obs, and opt are the slopes for random, observed, and\noptimal dependency length as a function of squared sentence length, as in\nFigure 3 in the main text. . . . . . . . . . . . . . . . . . . . . . . . . . . . 108\n3-10 Schematic for how grammar and usage relate to linearizations. Grammar\nselects a set of licit linearizations from the logically possible ones; usage\nselects one linearization from the grammatically licit ones. . . . . . . . . . 110\n3-11 Example unordered dependency tree. Possible linearizations include (1)\nThis story comes from the AP and (2) From the AP comes this story. Order\n2 is the original order in the corpus, but order 1 is much more likely under\nour models. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112\n3-12 Comparison of test set probability (Table 3.1) and acceptability ratings (Ta-\nble 3.2) for English across models. A least-squares linear regression line is\nshown. Labels as in Table 3.1.\n. . . . . . . . . . . . . . . . . . . . . . . . 120\n3-13 Dependency length as a function of sentence length, as estimated using\ncubic splies as in Section 3.2.1. . . . . . . . . . . . . . . . . . . . . . . . . 123\n3-14 Dependency length as a function of sentence length for sentence of length\n15 to 30, as estimated using cubic splies as in Section 3.2.1. . . . . . . . . . 123\n13\n\n3-15 Dependency length compared to proportion of head-\ufb01nal dependencies for\nsentences of length 10, 15, 20. . . . . . . . . . . . . . . . . . . . . . . . . 125\n3-16 Constituent weight for two dependents to the right of a head, for heads with\nexactly two right dependents, as a proportion of total constituent weight. . . 126\n3-17 Constituent weight for three dependents to the right of a head, for heads\nwith exactly three right dependents, as a proportion of total constituent\nweight.\n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127\n3-18 Constituent weight for two dependents to the left of a head, for heads with\nexactly two left dependents, as a proportion of total constituent weight. . . . 127\n3-19 Constituent weight for three dependents to the left of a head, for heads with\nexactly three left dependents, as a proportion of total constituent weight. . . 128\n3-20"}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://sites.socsci.uci.edu/~rfutrell/papers/futrell2017memory.pdf\" --max-chars 20000", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [38] TOOL RESULT — terminal · 2026-08-18 20:53:47 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "URL: https://aclanthology.org/W19-7902.pdf\nType: PDF\nLength: 50822 chars (truncated)\n\n--- Content ---\n\nInformation-theoretic locality properties of natural language\nRichard Futrell\nDepartment of Language Science\nUniversity of California, Irvine\nrfutrell@uci.edu\nAbstract\nI present theoretical arguments and new empirical evidence for an information-theoretic principle\nof word order: information locality, the idea that words that strongly predict each other should\nbe close to each other in linear order. I show that information locality can be derived under\nthe assumption that natural language is a code that enables ef\ufb01cient communication while min-\nimizing information-processing costs involved in online language comprehension, using recent\npsycholinguistic theories to characterize those processing costs information-theoretically. I argue\nthat information locality subsumes and extends the previously-proposed principle of dependency\nlength minimization (DLM), which has shown great explanatory power for predicting word order\nin many languages. Finally, I show corpus evidence that information locality has improved ex-\nplanatory power over DLM in two domains: in predicting which dependencies will have shorter\nand longer lengths across 50 languages, and in predicting the preferred order of adjectives in\nEnglish.\n1\nIntroduction\nThe \ufb01eld of functional linguistics has long argued that the distinctive properties of natural language\nare best explained in terms of what makes for an ef\ufb01cient communication system under the cognitive\nconstraints particular to human beings. The idea is that the properties of language are determined by the\npressure to enable ef\ufb01cient communication while minimizing the information-processing effort required\nfor language production and comprehension by humans.\nWithin that \ufb01eld, a particularly promising concept is the principle of dependency length minimiza-\ntion (DLM): the idea that words linked in syntactic dependencies are under a pressure to be close in\nlinear order. DLM provides a single uni\ufb01ed explanation for many of the word order properties of nat-\nural language: Greenberg\u2019s harmonic word order universals (Greenberg, 1963; Dryer, 1992; Hawkins,\n1994; Hawkins, 2004; Hawkins, 2014) and exceptions to them (Temperley, 2007); the rarity of crossing\ndependencies (Ferrer-i-Cancho, 2006; Ferrer-i-Cancho and G\u00f3mez-Rodr\u00edguez, 2016), which correspond\nto deviations from context-free grammar (Kuhlmann, 2013); ordering preferences based on constituent\nlength such as Heavy NP Shift (Wasow, 2002; Gildea and Temperley, 2010); and the statistical distribu-\ntion of orders in treebank corpora (Liu, 2008; Futrell et al., 2015). See Liu et al. (2017) and Temperley\nand Gildea (2018) for recent reviews. The theoretical motivation for DLM is based on ef\ufb01ciency of\nlanguage processing: the idea is that long dependencies tax the working memory capacities of speakers\nand listeners (Gibson, 1998; Gibson, 2000); in line with this view, there is observable processing cost in\nterms of reading time for long dependencies (Grodner and Gibson, 2005; Bartek et al., 2011).\nAt the same time, there have been attempts to derive the properties of human language formally from\ninformation-theoretic models of ef\ufb01ciency (Ferrer-i-Cancho and Sol\u00e9, 2003; Ferrer-i-Cancho and D\u00edaz-\nGuilera, 2007). But it is not yet clear how a principle such as DLM, which appears to be necessary for\nexplaining the syntactic properties of natural language, would \ufb01t into these theories, or more generally\ninto the information-theoretic view of language as an ef\ufb01cient code. The motivation for DLM is based\non heuristic arguments about memory usage and on empirical results from studies of online processing,\nand it is not clear how to translate this motivation into the mathematical language of information theory.\n\nHere I bridge this gap by providing theoretical arguments and empirical evidence for a new,\ninformation-theoretic principle of word order, grounded in empirical \ufb01ndings from the psycholinguis-\ntic literature and in the theory of communication in a noisy channel. I assume that linguistic speakers\nand listeners are processing language incrementally using lossy memory representations of linguistic\ncontext. Under these circumstances, we can derive a principle of information locality, which states that\nan ef\ufb01cient language will minimize the linear distance between elements with high mutual information,\nan information-theoretic measure of how strongly two words predict each other. Furthermore, assum-\ning a particular probabilistic interpretation of dependency grammar (Eisner, 1996; Klein and Manning,\n2004), I show that DLM falls out as an approximation to information locality. Finally, I present two new\npieces of empirical evidence that information locality provides improved explanatory power over DLM\nin predicting word orders in corpora.\nThe remainder of the paper is structured as follows. Section 2 reviews relevant psycholinguistic results\nand information-theoretic models of online processing dif\ufb01culty, concluding that they are inadequate for\npredicting word order patterns. Section 3 shows how to derive the principle of information locality from a\nmodi\ufb01ed model of online processing dif\ufb01culty, and how DLM can be seen as a special case of information\nlocality. In Section 4, I give corpus evidence that information locality makes correct predictions in two\ncases where DLM makes no predictions: in predicting the distance between words in dependencies in\ngeneral across 50 languages, and in predicting the relative order of adjectives in English.\n2\nBackground: Ef\ufb01cient communication under information processing constraints\nI am interested in the question: What would a maximally ef\ufb01cient communication system look like,\nsubject to human information processing constraints? To answer this question, we need a model of\nthose information processing constraints. Here I review a leading theory of information processing\nconstraints operative during on-line language comprehension, called surprisal theory (Hale, 2001; Levy,\n2008; Hale, 2016), which is mathematically grounded in information theory, and discuss the relevance\nof surprisal theory for word order patterns in languages. Perhaps surprisingly, it turns out surprisal\ntheory has very little to say about word order, which will necessitate an update to the theory described in\nSection 3.\nSurprisal theory holds that the incremental processing dif\ufb01culty for a word w given preceding context\nc (comprising the previous words as well as extra-linguistic context) is proportional to the surprisal of\nthe word given the context:\nDif\ufb01culty(w|c) \u221d\u2212log p(w|c),\n(1)\nwhere the surprisal is measured in bits when the logarithm is taken to base 2. This quantity is also\ninterpretable as the information content of the word in context. It indicates the extent to which a\nword is unpredictable in context. Under surprisal theory, the average processing dif\ufb01culty per word in\nlanguage is proportional to the entropy rate of the language: the average surprisal of each word given\nan unbounded amount of context information.\nThere are multiple convergent theoretical motivations for surprisal theory (Levy, 2013), and it is in\nline with recent theories of information processing dif\ufb01culty from robotics, arti\ufb01cial intelligence, and\nneuroscience in that it proposes a certain amount of cost per bit of information processed (Friston, 2010;\nTishby and Polani, 2011; Genewein et al., 2015).\nSurprisal theory also has excellent empirical coverage of psycholinguistic data: for example, taking\nword-by-word reading times as a measure of processing dif\ufb01culty, Smith and Levy (2013) \ufb01nd that\nempirically observed reading times in naturalistic text are a robustly linear function of surprisal over\n8 orders of magnitude. Levy (2008) shows that surprisal theory can explain many diverse phenomena\nstudied in the previous psycholinguistic literature.\nThe fact that processing time is a linear function of surprisal will be important for deriving predictions\nabout word order: it tightly constrains theories about the interactions of word order and processing\ndif\ufb01culty. In fact, surprisal theory in the form of Eq. 1 leads to the prediction that the average processing\ndif\ufb01culty per word is not at all a function of the word order rules of a language, provided that different\nword order rules do not affect the entropy rate of the language. To see this, consider a sentence of n\n\nwords w1, ..., wn in some language L. The total information-processing dif\ufb01culty for comprehending\nthis sentence ends up being equal to the quantity of information content of the sentence in the language:\nDif\ufb01culty(w1, ..., wn) =\nn\nX\ni=1\nDif\ufb01culty(wi|w1, ..., wi\u22121)\n(2)\n\u221d\nn\nX\ni=1\n\u2212log pL(wi|w1, ..., wi\u22121)\n= \u2212log\nn\nY\ni=1\npL(wi|w1, ..., wi\u22121)\n= \u2212log pL(w1, ..., wn).\n(3)\nNow let us consider how this sentence might look in another language L\u2032 with other rules for ordering\nwords. As long as the total probability of the sentence in L\u2032 is the same as the equivalent sentence in\nL\u2014regardless of the order of words\u2014the predicted processing dif\ufb01culty for the sentence is the same.\nFor example, maybe L is English and L\u2032 is reversed-English: a language which is identical to English\nexcept that all sentences are reversed in order. Then the English sentence w1, ..., wn would come out\nas the reversed-English sentence wn, wn\u22121, ..., w1, with the same total probability and thus exactly the\nsame predicted processing dif\ufb01culty under surprisal theory.\nThe general expressed by Eq. 3 is that, under surprisal theory, the word order patterns of a language do\nnot affect the overall processing dif\ufb01culty of the language unless they increase or decrease the average\ntotal surprisal of sentences of the language, or in other words the entropy over sentences in a language.\nThe predicted processing dif\ufb01culty is not affected by word order rules except inasmuch as they decrease\nthe entropy over sentences (by introducing ambiguities) or increase the entropy over sentences (by re-\nmoving ambiguities) (Levy, 2005; Futrell, 2017). Essentially, all that surprisal theory has to say about\nword order is that less frequent orders within a language are more costly.\nThis invariance to order is problematic for theories that have attempted to explain word order patterns\nin terms of maximizing the predictability of words (Gildea and Jaeger, 2015; Ferrer-i-Cancho, 2017):\nsuch theories have derived predictions about word order by introducing auxiliary assumptions. For ex-\nample, Gildea and Jaeger (2015) show that word order rules in languages minimize surprisal as calculated\nfrom a trigram model, rather than a full probability model; this ends up being a special case of the theory\nwe advocate below in Section 3. Ferrer-i-Cancho (2017) implicitly assumes that the predictability of the\nverb is more impactful for processing dif\ufb01culty than the predictability of other words, such that orders\nthat minimize the surprisal of the verb are favorable.\nThere are at least two general ways to modify surprisal theory to break its order-invariance. The \ufb01rst\nwould be to posit that processing dif\ufb01culty is some non-linear function of surprisal. This route is not\nattractive, because the current state of empirical knowledge is that processing time is determined linearly\nby surprisal (Smith and Levy, 2013). The second way of modifying surprisal theory would be to posit that\nthe relevant probability distribution of words given contexts does not take into account full information\nfrom the context, or is distorted in some way relative to the true distribution of words given contexts. As\nwe will see below, this solution allows us to derive information locality.\n3\nLossy-context surprisal and information locality\nI propose to modify surprisal theory in the manner described in Futrell and Levy (2017). The contents of\nthis section are a simpli\ufb01ed exposition of the derivations presented in that paper.\nIn the modi\ufb01ed suprisal theory, the predicted processing dif\ufb01culty per word w is a function of the\nword\u2019s expected log probability given a lossy or noisy memory representation m of the context c. That\nis:\nDif\ufb01culty(w|c) \u221dE\nm|c [\u2212log p(w|m)] ,\n(4)\n\nwhere m|c indicates the conditional distribution of lossy memory representations given contexts, called\nthe memory encoding function. I call this model lossy-context surprisal, because the predicted pro-\ncessing dif\ufb01culty depends on a lossy memory m, rather than the objective context c. In general, due\nto the Data Processing Inequality (Cover and Thomas, 2006), m can be seen as a representation of c to\nwhich noise has been added. Taking c to be the sequence of word tokens leading up to a given token wi,\nwe can write Eq. 4 as:\nDif\ufb01culty(wi|w1:i\u22121) \u221d\nE\nm|w1:i\u22121\n[\u2212log p(wi|m)] ,\n(5)\nwhere w1:i\u22121 denotes the sequence of words from index 1 to index i \u22121 inclusive.\nUnlike plain surprisal theory, lossy-context surprisal predicts that some systems of word order rules\nwill result in more processing ef\ufb01ciency than others. In particular, it predicts locality effects (Gibson,\n1998; Gibson, 2000) in the form of information locality: there will be dif\ufb01culty when elements that\nhave high mutual information are distant from each other in linear order. The basic intuition is that,\nwhen two elements that predict each other in principle are separated in time, they will not be able to\npredict each other in practice because by the time the processor gets to the second element, the \ufb01rst one\nhas been partially forgotten. The result is that the second element is less predictable than it could have\nbeen, causing excess processing cost.\n3.1\nDerivation of information locality\nAssume that the memory encoding function m|c is structured such that some proportion of the informa-\ntion available in a word is lost depending on how long the word has been in memory. For a word which\nhas been in memory for one timestep, the proportion of information which is lost is a constant e1; for a\nword which has been in memory for two timesteps, the proportion of information lost is e2; in general\nfor a word which has been in memory for t timesteps, the proportion of information lost is et. Assume\nfurther that et is monotonically increasing in t: i.e. t < \u03c4 implies et \u2264e\u03c4. This process re\ufb02ects the\nfact that information in a memory representation can only become degraded over time, in the spirit of the\nData Processing Inequality (Cover and Thomas, 2006).\nThis memory model is equivalent to assuming that the context is subject to erasure noise, a commonly\nused noise model in information theory (Cover and Thomas, 2006). In erasure noise, a symbol x is\nstochastically erased (replaced with a special erasure symbol E) with some probability e. The noise\nmodel here further assumes that the erasure rate increases with time: I call this noise model progressive\nerasure noise.\nI will now show that subjective surprisal, under the assumption of progressive erasure noise, gives rise\nto information locality.\nUnder progressive erasure noise, the context w1:i\u22121 can be represented as a sequence of symbols\nm1:i\u22121. Each symbol mj, called a memory symbol, is equal either to the context word wj or to the\nerasure symbol E. The surprisal of a word wi given the memory representation m1:i\u22121 can be written in\ntwo terms:\n\u2212log p(wi|m1:i\u22121) = \u2212log p(wi) \u2212pmi(wi; m1:i\u22121),\nwhere pmi(wi; m1:i\u22121) = log p(wi|m1:i\u22121)\np(wi)\nis the pointwise mutual information (Fano, 1961; Church\nand Hanks, 1990) of the word and the memory representation, giving the extent to which the particular\nmemory representation predicts the particular word. We can now use the chain rule to break the pointwise\n\nmutual information into separate terms, one for each symbol in the memory representation:\npmi(wi; m1:i\u22121) =\ni\u22121\nX\nj=1\npmi(wi; mj|m1:j\u22121)\n=\ni\u22121\nX\nj=1\npmi(wi; mj) \u2212\nX\nj=1\npmi(wi; mj; m1:j\u22121)\n=\ni\u22121\nX\nj=1\npmi(wi; mj) \u2212R,\n(6)\nwhere pmi(x; y; z) is the three-way pointwise interaction information of three variables (Bell, 2003),\nindicating the extent to which the conditional pmi(wi; mj|m1:j\u22121) differs from the unconditional\npmi(wi; mj). These higher-order interaction terms are then grouped together in a term called R.\nNow substituting Eq. 6 into Eq. 5, we get an expression for processing dif\ufb01culty in terms of the pmi\nof each memory symbol with the current word:\nDif\ufb01culty(wi|w1:i\u22121) \u221d\nE\nm|w1:i\u22121\n[\u2212log p(wi|m)]\n(5)\n=\nE\nm|w1:i\u22121\n\uf8ee\n\uf8f0\u2212log p(wi) \u2212\ni\u22121\nX\nj=1\npmi(wi; mj) + R\n\uf8f9\n\uf8fb\n= \u2212log p(wi) \u2212\nE\nm|w1:i\u22121\n\uf8ee\n\uf8f0\ni\u22121\nX\nj=1\npmi(wi; mj) + R\n\uf8f9\n\uf8fb\n= \u2212log p(wi) \u2212\ni\u22121\nX\nj=1\nE\nmj|wj\n[pmi(wi; mj)] +\nE\nm|w1:i\u22121\n[R] .\n(7)\nIt remains to calculate the expected pmi of the current word and a memory symbol given the distribution\nof possible memory symbols. Recall that each mj is either equal to the erasure symbol E (with probability\nei\u2212j) or to the word wj (with probability 1 \u2212ei\u2212j). If mj = E, then pmi(wi; mj) = 0; otherwise\npmi(wi; mj) = pmi(wi; wj). Therefore the expected pmi between a word wi and a memory symbol mj\nis (1 \u2212ei\u2212j)pmi(wi; wj). The effect of erasure noise on the higher-order terms collected in R is more\ncomplicated, but in general will have the effect of reducing their value, because a higher-order interaction\ninformation term will have a value of 0 if any single variable in it is erased. Therefore we can write the\nexpected processing dif\ufb01culty per word as:\nDif\ufb01culty(wi|w1:i\u22121) \u221d\u2212log p(wi) \u2212\ni\u22121\nX\nj=1\n(1 \u2212ei\u2212j)pmi(wi; wj) + o(R),\n(8)\nwhere o(R) indicates a value that is is upper-bounded by R. Assuming the higher-order terms o(R) are\nnegligible, then the expected processing dif\ufb01culty as a function of word order is purely determined by\nthe expression\n\u2212\ni\u22121\nX\nj=1\n(1 \u2212ei\u2212j)pmi(wi; wj).\n(9)\nAs words wi and wj become more distant from each other, the value of the survival probability (1\u2212ei\u2212j)\nmust decrease, so the value of (9) must increase, such that the theory predicts increased processing\ndif\ufb01culty in proportion to the pairwise pmi between wi and wj.\n\nIn general, Eq. 8 holds that processing dif\ufb01culty as a function of word order increases monotonically\nas elements with high pointwise mutual information are separated in linear order.1 It will be minimized\nwhen elements with the highest pointwise mutual information are closest to each other. If word orders are\nshaped by a pressure for processing ef\ufb01ciency, then information locality comes out to a kind of attraction\nbetween words with high pmi.2\n3.2\nDLM as an approximation to information locality\nThe principle of information locality holds that groups of words with high mutual information will tend\nto be close to each other, in order to maximize online processing ef\ufb01ciency. I wish to argue that this\nresult subsumes the principle of dependency length minimization (DLM), which holds that all words in\nsyntactic dependencies will tend to be close to each other. This connection requires a linking hypothesis:\nthat syntactic dependencies correspond to the word pairs with high mutual information within a sentence.\nI call this hypothesis the Head\u2013Dependent Mutual Information (HDMI) hypothesis.\nThere are good theoretical and empirical reasons to believe the HDMI hypothesis is true.\nThe\nempirically-measured mutual information of words pairs in head\u2013dependent relationships has been found\nto be greater than various baselines in Futrell and Levy (2017) across languages. Theoretically, it makes\nsense for word pairs in dependency relationships to have the highest mutual information because mutual\ninformation is a measure of the strength of covariance between two variables, and words in dependencies\nare by de\ufb01nition those word pairs whose covariance is directly constrained by grammatical rules. More\nformally, in distributions over dependency trees generated by head-outward generative models (Eisner,\n1996; Klein and Manning, 2004), heads and dependents will have the highest mutual information of any\nword pairs (Futrell et al., 2019). The basic idea that dependencies correspond to high-mutual-information\nword pairs has a long history in computational linguistics (Resnik, 1996; de Paiva Alves, 1996; Yuret,\n1998).\nIf we assume the strongest form of the HDMI hypothesis\u2014th"}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_fetch.py\" fetch --url \"https://aclanthology.org/W19-7902.pdf\" --max-chars 20000", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [39] THINKING · 2026-08-18 20:54:03 UTC

```
Now I have a good understanding of Futrell's work. Let me analyze the key findings:

1. Futrell (2017) thesis - "Memory and Locality in Natural Language" - already discusses information locality and dependency length minimization
2. Futrell (2019) "Information-theoretic locality properties of natural language" - explicitly derives information locality and shows DLM is an approximation to it

The hypothesis under review proposes "Information-weighted dependency distance (IWDD)" defined as the sum over dependency arcs of (linear distance × surprisal of the dependent given the head).

This seems VERY CLOSE to what Futrell already proposed. Let me check more carefully:

From Futrell 2019 paper:
- Information locality: words with high mutual information should be close
- DLM is an approximation to information locality under HDMI hypothesis
- The paper shows information locality has improved explanatory power over DLM

The hypothesis says:
- IWDD = sum of (linear distance × surprisal of dependent given head)
- This is more constant across languages than raw dependency distance
- Morphologically rich languages tolerate longer raw distances because case marking reduces surprisal

Wait - Futrell's work talks about information locality in general, but does it specifically propose the IWDD metric? Let me check if this exact metric has been proposed.

From the PDF I fetched:
- Eq 8 shows: Difficulty ∝ -log p(wi) - Σ(1-e_{i-j})pmi(wi; wj)
- This is about processing difficulty, not a dependency distance metric per se
- The paper talks about information locality principle but doesn't explicitly define IWDD as a cross-linguistic metric

However, the hypothesis states in related_works:
"Futrell (2017) 'Memory and Locality in Natural Language' — Shows morphological richness reduces pressure for DLM and proposes information locality as a unifying principle. Our hypothesis differs by proposing a specific, computable metric (IWDD)..."

So the authors acknowledge Futrell's work but claim the specific metric (IWDD) is novel. Let me search for whether this exact metric or something very close to it has been proposed before
```

### [40] ASSISTANT · 2026-08-18 20:54:03 UTC

```
Let me search more specifically for work on information-weighted metrics or surprisal-weighted dependency distance:
```

### [41] TOOL CALL — terminal · 2026-08-18 20:54:03 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"\\\"information-weighted\\\" dependency distance surprisal\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [42] TOOL CALL — terminal · 2026-08-18 20:54:03 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"surprisal weighted dependency length cross-linguistic\" --mode scholarly --max-results 10",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [43] TOOL RESULT — terminal · 2026-08-18 20:54:07 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: \"information-weighted\" dependency distance surprisal  [scholarly via openalex]\nFound: 10 results\n\n1. Control of human gait stability through foot placement\n   https://doi.org/10.1098/rsif.2017.0816\n   Journal of The Royal Society Interface \u00b7 2018 \u00b7 cited by 455...\n\n2. Redundancy in Perceptual and Linguistic Experience: Comparing Feature\u2010Based and Distributional Models of Semantic Representation\n   https://doi.org/10.1111/j.1756-8765.2010.01111.x\n   Topics in Cognitive Science \u00b7 2010 \u00b7 cited by 194...\n\n3. Hybrid long-distance functional dependency parsing\n   https://doi.org/10.5167/uzh-7188\n   Zurich Open Repository and Archive (University of Zurich) \u00b7 2008 \u00b7 cited by 82...\n\n4. Information-theoretic causal inference of lexical flow\n   https://doi.org/10.17169/refubium-25627\n   Refubium (Universit\u00e4tsbibliothek der Freien Universit\u00e4t Berlin) \u00b7 2019 \u00b7 cited by 9...\n\n5. Predictive processing of scenes and objects\n   https://doi.org/10.31234/osf.io/nuf59\n   2023 \u00b7 cited by 13...\n\n6. Practices and Innovations in Analyzing Digital Enabling High-Quality Development of Vocational Education Based on Time-Series Data Analytics\n   https://doi.org/10.2478/amns-2024-0289\n   Applied Mathematics and Nonlinear Sciences \u00b7 2024 \u00b7 cited by 1...\n\n7. Causal history analysis of complex system dynamics\n   https://openalex.org/W2969346581\n   Illinois Digital Environment for Access to Learning and Scholarship (University of Illinois at Urbana-Champaign) \u00b7 2019 \u00b7 cited by 1...\n\n8. English-Persian phrase-based statistical machine translation : enhanced models, search and training : a thesis presented in fulfilment of the requirements for the degree of Doctor of Philosophy in Computer Engineering at Massey University, Albany (Auckland), New Zealand\n   https://openalex.org/W121444348\n   Massey Research Online (Massey University) \u00b7 2012 \u00b7 cited by 1...\n\n9. Information: Its Role and Meaning in Organisms\n   https://doi.org/10.1007/978-3-031-31557-2_3\n   Systems Biology \u00b7 2023 \u00b7 cited by 2...\n\n10. Predictive processing of scenes and objects\n   https://doi.org/10.31234/osf.io/nuf59_v1\n   2023 \u00b7 cited by 2..."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"\\\"information-weighted\\\" dependency distance surprisal\" --mode scholarly --max-results 10", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [44] TOOL RESULT — terminal · 2026-08-18 20:54:08 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: surprisal weighted dependency length cross-linguistic  [scholarly via openalex]\nFound: 10 results\n\n1. The CoNLL 2007 Shared Task on Dependency Parsing\n   https://openalex.org/W2569308312\n   Publication Server of Goethe University Frankfurt am Main (Goethe University Frankfurt) \u00b7 2007 \u00b7 cited by 663...\n\n2. Head-Driven Statistical Models for Natural Language Parsing\n   https://doi.org/10.1162/089120103322753356\n   Computational Linguistics \u00b7 2003 \u00b7 cited by 1860...\n\n3. Linguistic correlates of style\n   https://doi.org/10.3115/1220355.1220443\n   2004 \u00b7 cited by 190...\n\n4. Simple Composition: A Magnetoencephalography Investigation into the Comprehension of Minimal Linguistic Phrases\n   https://doi.org/10.1523/jneurosci.5003-10.2011\n   Journal of Neuroscience \u00b7 2011 \u00b7 cited by 308...\n\n5. 75 Languages, 1 Model: Parsing Universal Dependencies Universally\n   https://doi.org/10.18653/v1/d19-1279\n   2019 \u00b7 cited by 230...\n\n6. Language structure in the brain: A fixation-related fMRI study of syntactic surprisal in reading\n   https://doi.org/10.1016/j.neuroimage.2016.02.050\n   NeuroImage \u00b7 2016 \u00b7 cited by 165...\n\n7. Shared computational principles for language processing in humans and deep language models\n   https://doi.org/10.1038/s41593-022-01026-4\n   Nature Neuroscience \u00b7 2022 \u00b7 cited by 470...\n\n8. Hybrid long-distance functional dependency parsing\n   https://doi.org/10.5167/uzh-7188\n   Zurich Open Repository and Archive (University of Zurich) \u00b7 2008 \u00b7 cited by 82...\n\n9. Cross-lingual Annotation Projection for Semantic Roles\n   https://doi.org/10.1613/jair.2863\n   Journal of Artificial Intelligence Research \u00b7 2009 \u00b7 cited by 167...\n\n10. Noisy-context surprisal as a human sentence processing cost model\n   https://doi.org/10.18653/v1/e17-1065\n   2017 \u00b7 cited by 62..."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"surprisal weighted dependency length cross-linguistic\" --mode scholarly --max-results 10", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [45] THINKING · 2026-08-18 20:54:28 UTC

```
Now I have gathered substantial information. Let me analyze what I've found:

1. **Futrell's work**: I've found Futrell's 2017 thesis and 2019 paper on "Information-theoretic locality properties of natural language". The key insight from Futrell's work is:
   - He proposes "information locality" - the idea that words with high mutual information should be close to each other
   - He derives this from "noisy-context surprisal" theory
   - He shows DLM (dependency length minimization) is an approximation to information locality
   - The HDMI (Head-Dependent Mutual Information) hypothesis states that syntactic dependencies correspond to word pairs with high mutual information

2. **The current hypothesis**: Proposes "Information-weighted dependency distance (IWDD)" = sum over arcs of (linear distance × surprisal of dependent given head)

3. **Novelty assessment**: 
   - Futrell's work talks about information locality and mutual information between heads and dependents
   - The current hypothesis proposes a specific COMPUTABLE metric: IWDD = distance × surprisal
   - This seems to be a concrete operationalization of Futrell's theoretical ideas
   - However, I need to check if this specific metric has been proposed before

4. **Key concern**: The hypothesis states it differs from Futrell (2017) by "proposing a specific, computable metric (IWDD)". But Futrell's 2019 paper already talks about pointwise mutual information between heads and dependents. The question is whether anyone has specifically proposed IWDD = distance × surprisal as a metric.

Let me search more specifically for prior work that combines dependency distance with surprisal in this exact way. Also, I should check the related work section more carefully - the hypothesis cites Futrell (2017) but claims to differ by proposing IWDD. Let me verify if this is truly novel or if it's already implicit in Futrell's work.

Actually, looking at Futrell's 2019 paper more carefully:
- Eq 8-9 show that processing difficulty is related to sum over j of (1-e_i-j) * pmi(w_i; w_j)


- This is essentially distance-weighted mutual information
- The current hypothesis proposes distance × surprisal, not distance × mutual information
- Surprisal = -log P(word|context), while PMI = log P(word,context)/[P(word)P(context)]
- These are related but not identical

So there might be genuine novelty here in proposing surprisal (not PMI) as the weighting factor. But I need to verify this more carefully. The distinction between surprisal and PMI could be meaningful—surprisal captures the unpredictability of a word given its context, while PMI measures how much more likely the pair is than chance. This suggests the current hypothesis might offer a different information-theoretic framing than Futrell's mutual information approach.
```

### [46] ASSISTANT · 2026-08-18 20:54:28 UTC

```
Let me search for more specific prior work and also check the user uploads folder:
```

### [47] TOOL CALL — terminal · 2026-08-18 20:54:28 UTC

```
{
  "command": "ls -la /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads/ 2>/dev/null || echo \"No user uploads found\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [48] TOOL CALL — terminal · 2026-08-18 20:54:28 UTC

```
{
  "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell 2019 information locality mutual information dependency distance\" --mode general --max-results 5",
  "is_input": false,
  "timeout": null,
  "reset": false
}
```

### [49] TOOL RESULT — terminal · 2026-08-18 20:54:30 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "total 1955\ndrwxr-xr-x 2 root root       1 Aug 18 20:15 .\ndrwxr-xr-x 9 root root 2000717 Aug 18 20:15 .."}], "is_error": false, "command": "ls -la /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads/ 2>/dev/null || echo \"No user uploads found\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [50] TOOL RESULT — terminal · 2026-08-18 20:54:30 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: Futrell 2019 information locality mutual information dependency distance  [general via ddgs]\nFound: 5 results\n\n1. Information-theoretic locality properties of natural language\n   https://sites.socsci.uci.edu/~rfutrell/papers/futrell2019information.pdf\n   I argue that information locality subsumes and extends the previously-proposed principle of dependency length minimization (DLM), which has shown great explanatory power for predicting word order in m...\n\n2. Information-theoretic locality properties of natural language\n   https://www.researchgate.net/publication/338057021_Information-theoretic_locality_properties_of_natural_language\n   Futrell (2019) confirms that this is the case by finding a negative correlation of pointwise mutual information and dependency length across Universal Dependencies corpora of 54 languages....\n\n3. Information-theoretic locality properties of natural... - ACL Anthology\n   https://aclanthology.org/W19-7902/\n   Richard Futrell. 2019. Information-theoretic locality properties of natural language. In Proceedings of the First Workshop on Quantitative Syntax (Quasy, SyntaxFest 2019), pages 2\u201315, Paris, France....\n\n4. Information Locality as an Inductive Bias for Neural Language Models\n   https://discovery.ucl.ac.uk/id/eprint/10216472/1/2025.acl-long.1357.pdf\n   Richard Futrell. 2019. Information-theoretic locality properties of natural language. In Proceedings of the First Workshop on Quantitative Syntax (Quasy, Syn-taxFest 2019), pages 2\u201315, Paris, France....\n\n5. Dependency locality as an explanatory principle for word order\n   https://tedlab.mit.edu/tedlab_website/researchpapers/Futrell_Levy_Gibson_2020.pdf\n   Futrell, Richard. 2019. Information-theoretic locality properties of natural language. Proceedings of the First Workshop on Quantitative Syntax, 2\u201315...."}], "is_error": false, "command": "SKILL_DIR=\"$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools\" && PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && $PY \"$SKILL_DIR/scripts/aii_fast_web_search.py\" --query \"Futrell 2019 information locality mutual information dependency distance\" --mode general --max-results 5", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": -1, "username": "root", "hostname": "efbf09ee2e40", "working_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo", "py_interpreter_path": "/usr/local/bin/python", "prefix": "", "suffix": "\n[The command completed with exit code 0.]"}, "full_output_save_dir": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/.oh_sessions/0c0234280a0e420e9d5426ad2b440758/observations", "kind": "TerminalObservation"}
```

### [51] ASSISTANT · 2026-08-18 20:55:18 UTC

```
Now I have enough information to write a comprehensive review. Let me analyze the key issues:

1. **Novelty concern**: Futrell (2019) already proposes information locality where "elements with high mutual information should be close to each other" and shows this explains DLM patterns. The hypothesis proposes IWDD = distance × surprisal, which is essentially operationalizing information locality at the arc level. This may be incremental rather than novel.

2. **Methodological issues**: Using P(dependent|head) as surprisal is problematic - surprisal is typically P(word|full context), not just given the head.

3. **The core insight** that morphological richness reduces surprisal and thus allows longer distances is interesting and may be novel in this specific formulation.

Let me write the detailed review now:
```

### [52] TOOL CALL — file_editor · 2026-08-18 20:55:18 UTC

```
{
  "command": "create",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json",
  "file_text": "{\n  \"overall_assessment\": \"The hypothesis proposes an information-weighted dependency distance metric (IWDD) to explain cross-linguistic variation in dependency distance minimisation (DLM). The core idea\u2014that morphological richness reduces dependency arc surprisal, allowing longer raw distances while maintaining constant information-weighted cost\u2014is theoretically coherent and addresses a real typological puzzle. However, the novelty relative to Futrell's information locality framework (2017, 2019) is insufficiently established, and the proposed surprisal operationalization (P(dependent|head) only) is theoretically problematic. The hypothesis requires substantial revision to clarify its novel contribution and fix methodological issues before experiments will yield interpretable results.\",\n  \n  \"strengths\": [\n    \"Addresses a well-known typological puzzle: why morphologically rich languages show weaker DLM effects, with potential to unify competing explanations.\",\n    \"The core theoretical intuition is sound: if morphological marking reduces uncertainty about grammatical relations, longer dependencies become processing-cost-neutral under information-theoretic accounts.\",\n    \"The investigation approach is concrete and executable using Universal Dependencies treebanks and available language models.\",\n    \"Success criteria are clearly defined with specific statistical tests (Steiger's Z, coefficient of variation comparison).\",\n    \"Related work section correctly identifies Futrell (2017) and others, attempting to position the work in the literature.\"\n  ],\n  \n  \"dimension_scores\": [\n    {\n      \"dimension\": \"soundness\",\n      \"score\": 2,\n      \"justification\": \"The proposed surprisal operationalization P(dependent|head) is theoretically inadequate\u2014standard surprisal theory uses the full preceding context, not just the syntactic head. This casts doubt on whether the metric measures what it claims. Additionally, the independence assumption between distance and surprisal terms needs justification.\",\n      \"improvements\": [\n        \"WHAT: Fix surprisal operationalization. HOW: Define surprisal as P(dependent | full sentence context up to that point) rather than P(dependent | head) only. Use incremental language models to compute proper surprisal. Expected score impact: +2 (from 2 to 4) if fixed, as the metric would then have proper theoretical grounding in surprisal theory (Levy 2008, Smith & Levy 2013).\",\n        \"WHAT: Justify the product assumption. HOW: Provide theoretical argument or citation for why processing cost = distance \u00d7 surprisal specifically (as opposed to additive or other functional forms). The information locality derivation in Futrell (2019) shows distance affects survival probability of mutual information, not a simple product. Expected score impact: +1 if addressed.\"\n      ]\n    },\n    {\n      \"dimension\": \"presentation\",\n      \"score\": 3,\n      \"justification\": \"The hypothesis is clearly written and well-structured. The connection to information theory is explicit. However, the novelty claim relative to Futrell's information locality principle is inadequately distinguished\u2014the text acknowledges Futrell but doesn't clearly articulate what is new beyond operationalizing information locality with a specific metric.\",\n      \"improvements\": [\n        \"WHAT: Clarify novelty relative to Futrell (2019). HOW: Explicitly state that while Futrell proposes information locality as a principle (mutual information \u00d7 distance), this hypothesis proposes (a) a specific computable metric at the arc level, (b) the application to cross-linguistic morphological variation specifically, and (c) the testable prediction that IWDD variance is lower than raw DD variance across languages. Add a table comparing the contributions. Expected score impact: +1 (from 3 to 4) if the novel contribution is clearly carved out.\",\n        \"WHAT: Define the scope of 'information-weighted'. HOW: Discuss whether other weighting schemes are possible (e.g., using mutual information rather than surprisal, or weighting by dependency type). Expected score impact: +0.5 for completeness.\"\n      ]\n    },\n    {\n      \"dimension\": \"contribution\",\n      \"score\": 2,\n      \"justification\": \"The contribution is potentially significant if proven, but currently suffers from two issues: (1) the core idea closely tracks Futrell's information locality (2019), which already argues DLM is an approximation to information locality and shows MI decreases with distance; (2) the specific innovation\u2014computing a weighted metric per arc\u2014may be incremental rather than breakthrough. The cross-linguistic morphological application is the most novel aspect but needs stronger motivation.\",\n      \"improvements\": [\n        \"WHAT: Strengthen the novel contribution claim. HOW: Focus the hypothesis on the specific cross-linguistic prediction: 'Morphological richness reduces arc surprisal, making IWDD constant across languages even when raw DD varies.' This is not explicitly tested in Futrell (2019), which shows information locality effects within languages but does not examine cross-linguistic invariance. Expected score impact: +2 (from 2 to 4) if the unique contribution is clearly framed.\",\n        \"WHAT: Connect to compensation hypothesis literature. HOW: Cite and differentiate from the compensation hypothesis (Haspelmath 1999, 2008; Hawkins 2004) which also predicts trade-offs between morphology and syntax. Show how IWDD provides a precise, quantitative version of this intuition. Expected score impact: +1 for theoretical depth.\"\n      ]\n    }\n  ],\n  \n  \"critiques\": [\n    {\n      \"category\": \"novelty\",\n      \"severity\": \"major\",\n      \"description\": \"The hypothesis closely overlaps with Futrell's information locality principle (Futrell 2017 PhD thesis, Futrell 2019 Quasy-SyntaxFest). Futrell (2019) states: 'information locality subsumes and extends DLM' and shows that 'pointwise mutual information and dependency length [are negatively correlated] across Universal Dependencies corpora of 54 languages.' The proposed IWDD metric (distance \u00d7 surprisal) is essentially an operationalization of the information locality principle at the arc level. The hypothesis acknowledges Futrell but claims to 'differ by proposing a specific, computable metric'\u2014however, Futrell (2019 Section 3.2) already derives DLM from mutual information \u00d7 distance, and Futrell & Levy (2017) already discuss noisy-context surprisal which combines distance and information. The novelty must be more clearly established: is this truly a new contribution, or an implementation of an existing theory?\",\n      \"suggested_action\": \"Read Futrell (2019) carefully\u2014especially Section 3.2 'DLM as an approximation to information locality' and the empirical results. Then explicitly articulate: (1) What does IWDD add beyond Futrell's theoretical framework? (2) Is the contribution the specific cross-linguistic morphological prediction (which Futrell does not test)? (3) Is the contribution the arc-level computability (which may be incremental)? Consider reframing: 'While Futrell (2019) proposed information locality as a theoretical principle, this hypothesis provides the first large-scale cross-linguistic test of whether information-weighted distance is invariant across morphological types, and introduces a computable arc-level metric to do so.' This positions the work as empirical validation of a known theory in a new domain, which is still valuable but more honest about novelty.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"major\",\n      \"description\": \"The surprisal operationalization is theoretically flawed. The hypothesis defines surprisal as '-log P(dependent | head)'\u2014the probability of the dependent given ONLY the head word. This contradicts standard surprisal theory in psycholinguistics (Hale 2001, Levy 2008, Smith & Levy 2013), where surprisal is P(word | full preceding context). Computing P(dependent|head) only captures a small fraction of the information needed to process the dependent. For example, in 'The cat that was sleeping sat', the surprisal of 'cat' given head 'sat' is very different from its surprisal given the full context 'The'. Morphological cues also come from multiple sources (agreement with subject, case marking visible on the dependent itself, discourse context), not just the head.\",\n      \"suggested_action\": \"Redefine surprisal to use the standard psycholinguistic definition: surprisal(dependent_i) = -log P(dependent_i | w_1, ..., w_{i-1}) where w_1...w_{i-1} is the full preceding context. Use an incremental language model (e.g., XLM-R with left context, or monolingual LMs) to compute this. Alternatively, if the intent is to measure 'dependency-specific information', use mutual information I(dependent; head | context) rather than simple conditional probability. This change is critical: without it, the metric lacks construct validity as a measure of processing cost.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"major\",\n      \"description\": \"The assumption that P(dependent|head) approximates human processing cost is problematic. Language models trained on text estimate P(word|previous words in corpus), which includes many cues not available in real-time processing (e.g., discourse context, world knowledge). More critically, the field now knows that surprisal's fit to reading times peaks at ~2B training tokens and then decreases (Shain et al. EMNLP 2023, Futrell et al. EACL 2026 findings). Using large pre-trained LMs may introduce a mismatch between model surprisal and human processing cost. The hypothesis should address this known issue in the field.\",\n      \"suggested_action\": \"Address the scale-mismatch issue: (1) Use smaller, deliberately undertrained models if the goal is cognitive plausibility (per Shain et al. 2023 findings), OR (2) Explicitly frame the work as measuring 'information-theoretic cost in the language itself' rather than 'human processing cost', and validate against reading time data if available for a subset of languages. (3) Consider using surprisal estimates from n-gram models or smaller LSTMs as a more cognitively plausible alternative to large Transformer LMs. This is especially important if the hypothesis is making claims about human language processing rather than just formal information theory.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"minor\",\n      \"description\": \"The morphological richness metrics proposed (per-token morpheme count, WALS case marking index) are reasonable but may not capture the specific information-relevant aspects of morphology. For the hypothesis, what matters is not just 'how much morphology' but 'how much does the morphology reduce uncertainty about dependency relations'. A language could have rich inflection that doesn't directly signal dependency relations (e.g., tense marking on verbs that doesn't help identify the subject).\",\n      \"suggested_action\": \"Refine morphological richness metrics to focus on dependency-relevant morphology: (1) Use the Dependency-Directed Morphological Index from related work (e.g., Bentz et al. 2016 on morphologically rich languages and dependency parsing), (2) Specifically measure case marking (which directly signals grammatical relations), (3) Measure agreement marking (which redundantly signals head-dependent relations). Consider a composite metric: morphological_information = f(case_marking, agreement_marking, head_marking, dependent_marking). This would strengthen the link between the independent variable and the theoretical mechanism.\"\n    },\n    {\n      \"category\": \"evidence\",\n      \"severity\": \"minor\",\n      \"description\": \"The hypothesis assumes Universal Dependencies provides 'sufficiently comparable annotation' across languages, but UD annotation guidelines allow language-specific decisions that can affect dependency distance calculations. For example, some languages use enhanced dependencies that add arcs, while others don't. The decision to use only projective trees removes non-projective constructions that may be informative (and cross-linguistically variable).\",\n      \"suggested_action\": \"Address UD comparability: (1) Use only UD treebanks with similar annotation schemes (e.g., exclude treebanks using non-standard relations), (2) Report sensitivity analyses excluding languages with known annotation differences, (3) Consider using both basic and enhanced dependencies in separate analyses. For projectivity: justify why non-projective trees are excluded (they are rare but may be systematically different in morphologically rich languages where case marking allows freer word order).\"\n    },\n    {\n      \"category\": \"rigor\",\n      \"severity\": \"minor\",\n      \"description\": \"The success criteria use coefficient of variation (CV) to compare cross-linguistic variance, but CV is sensitive to mean differences (CV = SD/mean). If IWDD has a systematically different mean than raw DD (which it likely will, since surprisal is in log space), the CV comparison may be misleading. Also, the Steiger's Z test assumes bivariate normality and independent correlations, which may not hold for language-level data with phylogenetic relatedness.\",\n      \"suggested_action\": \"Use more appropriate statistics: (1) Instead of CV, use Levene's test or Brown-Forsythe test to compare variances directly, (2) Account for phylogenetic relatedness using phylogenetic generalized least squares (PGLS) or include language family as a random effect in linear mixed models, (3) Consider bootstrap confidence intervals for correlation coefficients rather than relying on parametric tests. The phylogenetic issue is well-known in quantitative typology (Dunn et al. 2011, etc.) and should be addressed.\"\n    },\n    {\n      \"category\": \"clarity\",\n      \"severity\": \"minor\",\n      \"description\": \"The hypothesis title and summary emphasize 'IWDD varies less than raw distance' but the theoretical mechanism (morphological richness reduces surprisal) is the more novel and interesting claim. The title could better highlight the morphological-information connection.\",\n      \"suggested_action\": \"Reframe the hypothesis title to highlight the mechanism: e.g., 'Morphological information encoding explains cross-linguistic variation in dependency distance minimisation: Evidence from information-weighted metrics' or 'The information cost of dependency arcs is invariant across languages: A test using information-weighted dependency distance'. This better signals the theoretical contribution beyond just introducing a new metric.\"\n    }\n  ],\n  \n  \"score\": 4,\n  \"confidence\": 4,\n  \"relation_type\": null,\n  \"relation_rationale\": \"\"\n}\n",
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [53] TOOL RESULT — file_editor · 2026-08-18 20:55:20 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json"}], "is_error": false, "command": "create", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json", "prev_exist": false, "old_content": null, "new_content": "{\n  \"overall_assessment\": \"The hypothesis proposes an information-weighted dependency distance metric (IWDD) to explain cross-linguistic variation in dependency distance minimisation (DLM). The core idea\u2014that morphological richness reduces dependency arc surprisal, allowing longer raw distances while maintaining constant information-weighted cost\u2014is theoretically coherent and addresses a real typological puzzle. However, the novelty relative to Futrell's information locality framework (2017, 2019) is insufficiently established, and the proposed surprisal operationalization (P(dependent|head) only) is theoretically problematic. The hypothesis requires substantial revision to clarify its novel contribution and fix methodological issues before experiments will yield interpretable results.\",\n  \n  \"strengths\": [\n    \"Addresses a well-known typological puzzle: why morphologically rich languages show weaker DLM effects, with potential to unify competing explanations.\",\n    \"The core theoretical intuition is sound: if morphological marking reduces uncertainty about grammatical relations, longer dependencies become processing-cost-neutral under information-theoretic accounts.\",\n    \"The investigation approach is concrete and executable using Universal Dependencies treebanks and available language models.\",\n    \"Success criteria are clearly defined with specific statistical tests (Steiger's Z, coefficient of variation comparison).\",\n    \"Related work section correctly identifies Futrell (2017) and others, attempting to position the work in the literature.\"\n  ],\n  \n  \"dimension_scores\": [\n    {\n      \"dimension\": \"soundness\",\n      \"score\": 2,\n      \"justification\": \"The proposed surprisal operationalization P(dependent|head) is theoretically inadequate\u2014standard surprisal theory uses the full preceding context, not just the syntactic head. This casts doubt on whether the metric measures what it claims. Additionally, the independence assumption between distance and surprisal terms needs justification.\",\n      \"improvements\": [\n        \"WHAT: Fix surprisal operationalization. HOW: Define surprisal as P(dependent | full sentence context up to that point) rather than P(dependent | head) only. Use incremental language models to compute proper surprisal. Expected score impact: +2 (from 2 to 4) if fixed, as the metric would then have proper theoretical grounding in surprisal theory (Levy 2008, Smith & Levy 2013).\",\n        \"WHAT: Justify the product assumption. HOW: Provide theoretical argument or citation for why processing cost = distance \u00d7 surprisal specifically (as opposed to additive or other functional forms). The information locality derivation in Futrell (2019) shows distance affects survival probability of mutual information, not a simple product. Expected score impact: +1 if addressed.\"\n      ]\n    },\n    {\n      \"dimension\": \"presentation\",\n      \"score\": 3,\n      \"justification\": \"The hypothesis is clearly written and well-structured. The connection to information theory is explicit. However, the novelty claim relative to Futrell's information locality principle is inadequately distinguished\u2014the text acknowledges Futrell but doesn't clearly articulate what is new beyond operationalizing information locality with a specific metric.\",\n      \"improvements\": [\n        \"WHAT: Clarify novelty relative to Futrell (2019). HOW: Explicitly state that while Futrell proposes information locality as a principle (mutual information \u00d7 distance), this hypothesis proposes (a) a specific computable metric at the arc level, (b) the application to cross-linguistic morphological variation specifically, and (c) the testable prediction that IWDD variance is lower than raw DD variance across languages. Add a table comparing the contributions. Expected score impact: +1 (from 3 to 4) if the novel contribution is clearly carved out.\",\n        \"WHAT: Define the scope of 'information-weighted'. HOW: Discuss whether other weighting schemes are possible (e.g., using mutual information rather than surprisal, or weighting by dependency type). Expected score impact: +0.5 for completeness.\"\n      ]\n    },\n    {\n      \"dimension\": \"contribution\",\n      \"score\": 2,\n      \"justification\": \"The contribution is potentially significant if proven, but currently suffers from two issues: (1) the core idea closely tracks Futrell's information locality (2019), which already argues DLM is an approximation to information locality and shows MI decreases with distance; (2) the specific innovation\u2014computing a weighted metric per arc\u2014may be incremental rather than breakthrough. The cross-linguistic morphological application is the most novel aspect but needs stronger motivation.\",\n      \"improvements\": [\n        \"WHAT: Strengthen the novel contribution claim. HOW: Focus the hypothesis on the specific cross-linguistic prediction: 'Morphological richness reduces arc surprisal, making IWDD constant across languages even when raw DD varies.' This is not explicitly tested in Futrell (2019), which shows information locality effects within languages but does not examine cross-linguistic invariance. Expected score impact: +2 (from 2 to 4) if the unique contribution is clearly framed.\",\n        \"WHAT: Connect to compensation hypothesis literature. HOW: Cite and differentiate from the compensation hypothesis (Haspelmath 1999, 2008; Hawkins 2004) which also predicts trade-offs between morphology and syntax. Show how IWDD provides a precise, quantitative version of this intuition. Expected score impact: +1 for theoretical depth.\"\n      ]\n    }\n  ],\n  \n  \"critiques\": [\n    {\n      \"category\": \"novelty\",\n      \"severity\": \"major\",\n      \"description\": \"The hypothesis closely overlaps with Futrell's information locality principle (Futrell 2017 PhD thesis, Futrell 2019 Quasy-SyntaxFest). Futrell (2019) states: 'information locality subsumes and extends DLM' and shows that 'pointwise mutual information and dependency length [are negatively correlated] across Universal Dependencies corpora of 54 languages.' The proposed IWDD metric (distance \u00d7 surprisal) is essentially an operationalization of the information locality principle at the arc level. The hypothesis acknowledges Futrell but claims to 'differ by proposing a specific, computable metric'\u2014however, Futrell (2019 Section 3.2) already derives DLM from mutual information \u00d7 distance, and Futrell & Levy (2017) already discuss noisy-context surprisal which combines distance and information. The novelty must be more clearly established: is this truly a new contribution, or an implementation of an existing theory?\",\n      \"suggested_action\": \"Read Futrell (2019) carefully\u2014especially Section 3.2 'DLM as an approximation to information locality' and the empirical results. Then explicitly articulate: (1) What does IWDD add beyond Futrell's theoretical framework? (2) Is the contribution the specific cross-linguistic morphological prediction (which Futrell does not test)? (3) Is the contribution the arc-level computability (which may be incremental)? Consider reframing: 'While Futrell (2019) proposed information locality as a theoretical principle, this hypothesis provides the first large-scale cross-linguistic test of whether information-weighted distance is invariant across morphological types, and introduces a computable arc-level metric to do so.' This positions the work as empirical validation of a known theory in a new domain, which is still valuable but more honest about novelty.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"major\",\n      \"description\": \"The surprisal operationalization is theoretically flawed. The hypothesis defines surprisal as '-log P(dependent | head)'\u2014the probability of the dependent given ONLY the head word. This contradicts standard surprisal theory in psycholinguistics (Hale 2001, Levy 2008, Smith & Levy 2013), where surprisal is P(word | full preceding context). Computing P(dependent|head) only captures a small fraction of the information needed to process the dependent. For example, in 'The cat that was sleeping sat', the surprisal of 'cat' given head 'sat' is very different from its surprisal given the full context 'The'. Morphological cues also come from multiple sources (agreement with subject, case marking visible on the dependent itself, discourse context), not just the head.\",\n      \"suggested_action\": \"Redefine surprisal to use the standard psycholinguistic definition: surprisal(dependent_i) = -log P(dependent_i | w_1, ..., w_{i-1}) where w_1...w_{i-1} is the full preceding context. Use an incremental language model (e.g., XLM-R with left context, or monolingual LMs) to compute this. Alternatively, if the intent is to measure 'dependency-specific information', use mutual information I(dependent; head | context) rather than simple conditional probability. This change is critical: without it, the metric lacks construct validity as a measure of processing cost.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"major\",\n      \"description\": \"The assumption that P(dependent|head) approximates human processing cost is problematic. Language models trained on text estimate P(word|previous words in corpus), which includes many cues not available in real-time processing (e.g., discourse context, world knowledge). More critically, the field now knows that surprisal's fit to reading times peaks at ~2B training tokens and then decreases (Shain et al. EMNLP 2023, Futrell et al. EACL 2026 findings). Using large pre-trained LMs may introduce a mismatch between model surprisal and human processing cost. The hypothesis should address this known issue in the field.\",\n      \"suggested_action\": \"Address the scale-mismatch issue: (1) Use smaller, deliberately undertrained models if the goal is cognitive plausibility (per Shain et al. 2023 findings), OR (2) Explicitly frame the work as measuring 'information-theoretic cost in the language itself' rather than 'human processing cost', and validate against reading time data if available for a subset of languages. (3) Consider using surprisal estimates from n-gram models or smaller LSTMs as a more cognitively plausible alternative to large Transformer LMs. This is especially important if the hypothesis is making claims about human language processing rather than just formal information theory.\"\n    },\n    {\n      \"category\": \"methodology\",\n      \"severity\": \"minor\",\n      \"description\": \"The morphological richness metrics proposed (per-token morpheme count, WALS case marking index) are reasonable but may not capture the specific information-relevant aspects of morphology. For the hypothesis, what matters is not just 'how much morphology' but 'how much does the morphology reduce uncertainty about dependency relations'. A language could have rich inflection that doesn't directly signal dependency relations (e.g., tense marking on verbs that doesn't help identify the subject).\",\n      \"suggested_action\": \"Refine morphological richness metrics to focus on dependency-relevant morphology: (1) Use the Dependency-Directed Morphological Index from related work (e.g., Bentz et al. 2016 on morphologically rich languages and dependency parsing), (2) Specifically measure case marking (which directly signals grammatical relations), (3) Measure agreement marking (which redundantly signals head-dependent relations). Consider a composite metric: morphological_information = f(case_marking, agreement_marking, head_marking, dependent_marking). This would strengthen the link between the independent variable and the theoretical mechanism.\"\n    },\n    {\n      \"category\": \"evidence\",\n      \"severity\": \"minor\",\n      \"description\": \"The hypothesis assumes Universal Dependencies provides 'sufficiently comparable annotation' across languages, but UD annotation guidelines allow language-specific decisions that can affect dependency distance calculations. For example, some languages use enhanced dependencies that add arcs, while others don't. The decision to use only projective trees removes non-projective constructions that may be informative (and cross-linguistically variable).\",\n      \"suggested_action\": \"Address UD comparability: (1) Use only UD treebanks with similar annotation schemes (e.g., exclude treebanks using non-standard relations), (2) Report sensitivity analyses excluding languages with known annotation differences, (3) Consider using both basic and enhanced dependencies in separate analyses. For projectivity: justify why non-projective trees are excluded (they are rare but may be systematically different in morphologically rich languages where case marking allows freer word order).\"\n    },\n    {\n      \"category\": \"rigor\",\n      \"severity\": \"minor\",\n      \"description\": \"The success criteria use coefficient of variation (CV) to compare cross-linguistic variance, but CV is sensitive to mean differences (CV = SD/mean). If IWDD has a systematically different mean than raw DD (which it likely will, since surprisal is in log space), the CV comparison may be misleading. Also, the Steiger's Z test assumes bivariate normality and independent correlations, which may not hold for language-level data with phylogenetic relatedness.\",\n      \"suggested_action\": \"Use more appropriate statistics: (1) Instead of CV, use Levene's test or Brown-Forsythe test to compare variances directly, (2) Account for phylogenetic relatedness using phylogenetic generalized least squares (PGLS) or include language family as a random effect in linear mixed models, (3) Consider bootstrap confidence intervals for correlation coefficients rather than relying on parametric tests. The phylogenetic issue is well-known in quantitative typology (Dunn et al. 2011, etc.) and should be addressed.\"\n    },\n    {\n      \"category\": \"clarity\",\n      \"severity\": \"minor\",\n      \"description\": \"The hypothesis title and summary emphasize 'IWDD varies less than raw distance' but the theoretical mechanism (morphological richness reduces surprisal) is the more novel and interesting claim. The title could better highlight the morphological-information connection.\",\n      \"suggested_action\": \"Reframe the hypothesis title to highlight the mechanism: e.g., 'Morphological information encoding explains cross-linguistic variation in dependency distance minimisation: Evidence from information-weighted metrics' or 'The information cost of dependency arcs is invariant across languages: A test using information-weighted dependency distance'. This better signals the theoretical contribution beyond just introducing a new metric.\"\n    }\n  ],\n  \n  \"score\": 4,\n  \"confidence\": 4,\n  \"relation_type\": null,\n  \"relation_rationale\": \"\"\n}\n", "kind": "FileEditorObservation"}
```

### [54] THINKING · 2026-08-18 20:55:36 UTC

```
Let me review what I've written and check if I've covered all the necessary points according to the review instructions. Let me verify the JSON file was created correctly and think through whether my review is comprehensive enough.

Key points I need to verify:
1. Did I search for prior work adequately? Yes - I found Futrell's work which is highly relevant
2. Did I identify the major issues? Yes - novelty relative to Futrell, methodological issues with surprisal operationalization
3. Did I provide actionable feedback? Yes - specific suggestions for improvement
4. Did I rate appropriately? Score 4/10 seems appropriate given the major issues

Let me think about whether I should adjust the score or add anything:

The score of 4 is "Borderline Reject: Technically solid where reasons to reject, e.g., limited evaluation, outweigh reasons to accept."

Actually, looking at my review more carefully:
- The hypothesis has a good core idea
- The novelty issue is significant (Futrell 2019 already covers information locality)
- The methodology has a major flaw (wrong surprisal definition)
- But these are fixable

Maybe a score of 5 ("Borderline Accept: Technically solid where reasons to accept outweigh reasons to reject, e.g., limited evaluation") might be more appropriate if the issues can be fixed?

Actually, let me reconsider. The instructions say:
- 4 = Borderline Reject: reasons to reject outweigh reasons to accept
- 5 = Borderline Accept: reasons to accept outweigh reasons to reject

The hypothesis has:
- Good core intuition
- Clear investigation plan
- Addresses a real problem


- But has significant novelty issues relative to Futrell 2019
- Has a major methodological flaw in surprisal definition

Given that these are fixable, and the core idea is good, maybe 5 is more appropriate? But the novelty issue is quite significant - if Futrell already proposed information locality and showed MI × distance effects, then this hypothesis is largely implementing an existing idea rather than proposing a new one.

I'll carefully weigh the novelty concern against the potential for meaningful contribution. The core idea's strength suggests a 5 might be more fitting, but the significant overlap with existing work gives me
```

### [55] ASSISTANT · 2026-08-18 20:55:36 UTC

```
Let me verify the JSON file was created correctly and review my assessment:
```

### [56] TOOL CALL — file_editor · 2026-08-18 20:55:36 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [57] TOOL RESULT — file_editor · 2026-08-18 20:55:38 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json:\n     1\t{\n     2\t  \"overall_assessment\": \"The hypothesis proposes an information-weighted dependency distance metric (IWDD) to explain cross-linguistic variation in dependency distance minimisation (DLM). The core idea\u2014that morphological richness reduces dependency arc surprisal, allowing longer raw distances while maintaining constant information-weighted cost\u2014is theoretically coherent and addresses a real typological puzzle. However, the novelty relative to Futrell's information locality framework (2017, 2019) is insufficiently established, and the proposed surprisal operationalization (P(dependent|head) only) is theoretically problematic. The hypothesis requires substantial revision to clarify its novel contribution and fix methodological issues before experiments will yield interpretable results.\",\n     3\t  \n     4\t  \"strengths\": [\n     5\t    \"Addresses a well-known typological puzzle: why morphologically rich languages show weaker DLM effects, with potential to unify competing explanations.\",\n     6\t    \"The core theoretical intuition is sound: if morphological marking reduces uncertainty about grammatical relations, longer dependencies become processing-cost-neutral under information-theoretic accounts.\",\n     7\t    \"The investigation approach is concrete and executable using Universal Dependencies treebanks and available language models.\",\n     8\t    \"Success criteria are clearly defined with specific statistical tests (Steiger's Z, coefficient of variation comparison).\",\n     9\t    \"Related work section correctly identifies Futrell (2017) and others, attempting to position the work in the literature.\"\n    10\t  ],\n    11\t  \n    12\t  \"dimension_scores\": [\n    13\t    {\n    14\t      \"dimension\": \"soundness\",\n    15\t      \"score\": 2,\n    16\t      \"justification\": \"The proposed surprisal operationalization P(dependent|head) is theoretically inadequate\u2014standard surprisal theory uses the full preceding context, not just the syntactic head. This casts doubt on whether the metric measures what it claims. Additionally, the independence assumption between distance and surprisal terms needs justification.\",\n    17\t      \"improvements\": [\n    18\t        \"WHAT: Fix surprisal operationalization. HOW: Define surprisal as P(dependent | full sentence context up to that point) rather than P(dependent | head) only. Use incremental language models to compute proper surprisal. Expected score impact: +2 (from 2 to 4) if fixed, as the metric would then have proper theoretical grounding in surprisal theory (Levy 2008, Smith & Levy 2013).\",\n    19\t        \"WHAT: Justify the product assumption. HOW: Provide theoretical argument or citation for why processing cost = distance \u00d7 surprisal specifically (as opposed to additive or other functional forms). The information locality derivation in Futrell (2019) shows distance affects survival probability of mutual information, not a simple product. Expected score impact: +1 if addressed.\"\n    20\t      ]\n    21\t    },\n    22\t    {\n    23\t      \"dimension\": \"presentation\",\n    24\t      \"score\": 3,\n    25\t      \"justification\": \"The hypothesis is clearly written and well-structured. The connection to information theory is explicit. However, the novelty claim relative to Futrell's information locality principle is inadequately distinguished\u2014the text acknowledges Futrell but doesn't clearly articulate what is new beyond operationalizing information locality with a specific metric.\",\n    26\t      \"improvements\": [\n    27\t        \"WHAT: Clarify novelty relative to Futrell (2019). HOW: Explicitly state that while Futrell proposes information locality as a principle (mutual information \u00d7 distance), this hypothesis proposes (a) a specific computable metric at the arc level, (b) the application to cross-linguistic morphological variation specifically, and (c) the testable prediction that IWDD variance is lower than raw DD variance across languages. Add a table comparing the contributions. Expected score impact: +1 (from 3 to 4) if the novel contribution is clearly carved out.\",\n    28\t        \"WHAT: Define the scope of 'information-weighted'. HOW: Discuss whether other weighting schemes are possible (e.g., using mutual information rather than surprisal, or weighting by dependency type). Expected score impact: +0.5 for completeness.\"\n    29\t      ]\n    30\t    },\n    31\t    {\n    32\t      \"dimension\": \"contribution\",\n    33\t      \"score\": 2,\n    34\t      \"justification\": \"The contribution is potentially significant if proven, but currently suffers from two issues: (1) the core idea closely tracks Futrell's information locality (2019), which already argues DLM is an approximation to information locality and shows MI decreases with distance; (2) the specific innovation\u2014computing a weighted metric per arc\u2014may be incremental rather than breakthrough. The cross-linguistic morphological application is the most novel aspect but needs stronger motivation.\",\n    35\t      \"improvements\": [\n    36\t        \"WHAT: Strengthen the novel contribution claim. HOW: Focus the hypothesis on the specific cross-linguistic prediction: 'Morphological richness reduces arc surprisal, making IWDD constant across languages even when raw DD varies.' This is not explicitly tested in Futrell (2019), which shows information locality effects within languages but does not examine cross-linguistic invariance. Expected score impact: +2 (from 2 to 4) if the unique contribution is clearly framed.\",\n    37\t        \"WHAT: Connect to compensation hypothesis literature. HOW: Cite and differentiate from the compensation hypothesis (Haspelmath 1999, 2008; Hawkins 2004) which also predicts trade-offs between morphology and syntax. Show how IWDD provides a precise, quantitative version of this intuition. Expected score impact: +1 for theoretical depth.\"\n    38\t      ]\n    39\t    }\n    40\t  ],\n    41\t  \n    42\t  \"critiques\": [\n    43\t    {\n    44\t      \"category\": \"novelty\",\n    45\t      \"severity\": \"major\",\n    46\t      \"description\": \"The hypothesis closely overlaps with Futrell's information locality principle (Futrell 2017 PhD thesis, Futrell 2019 Quasy-SyntaxFest). Futrell (2019) states: 'information locality subsumes and extends DLM' and shows that 'pointwise mutual information and dependency length [are negatively correlated] across Universal Dependencies corpora of 54 languages.' The proposed IWDD metric (distance \u00d7 surprisal) is essentially an operationalization of the information locality principle at the arc level. The hypothesis acknowledges Futrell but claims to 'differ by proposing a specific, computable metric'\u2014however, Futrell (2019 Section 3.2) already derives DLM from mutual information \u00d7 distance, and Futrell & Levy (2017) already discuss noisy-context surprisal which combines distance and information. The novelty must be more clearly established: is this truly a new contribution, or an implementation of an existing theory?\",\n    47\t      \"suggested_action\": \"Read Futrell (2019) carefully\u2014especially Section 3.2 'DLM as an approximation to information locality' and the empirical results. Then explicitly articulate: (1) What does IWDD add beyond Futrell's theoretical framework? (2) Is the contribution the specific cross-linguistic morphological prediction (which Futrell does not test)? (3) Is the contribution the arc-level computability (which may be incremental)? Consider reframing: 'While Futrell (2019) proposed information locality as a theoretical principle, this hypothesis provides the first large-scale cross-linguistic test of whether information-weighted distance is invariant across morphological types, and introduces a computable arc-level metric to do so.' This positions the work as empirical validation of a known theory in a new domain, which is still valuable but more honest about novelty.\"\n    48\t    },\n    49\t    {\n    50\t      \"category\": \"methodology\",\n    51\t      \"severity\": \"major\",\n    52\t      \"description\": \"The surprisal operationalization is theoretically flawed. The hypothesis defines surprisal as '-log P(dependent | head)'\u2014the probability of the dependent given ONLY the head word. This contradicts standard surprisal theory in psycholinguistics (Hale 2001, Levy 2008, Smith & Levy 2013), where surprisal is P(word | full preceding context). Computing P(dependent|head) only captures a small fraction of the information needed to process the dependent. For example, in 'The cat that was sleeping sat', the surprisal of 'cat' given head 'sat' is very different from its surprisal given the full context 'The'. Morphological cues also come from multiple sources (agreement with subject, case marking visible on the dependent itself, discourse context), not just the head.\",\n    53\t      \"suggested_action\": \"Redefine surprisal to use the standard psycholinguistic definition: surprisal(dependent_i) = -log P(dependent_i | w_1, ..., w_{i-1}) where w_1...w_{i-1} is the full preceding context. Use an incremental language model (e.g., XLM-R with left context, or monolingual LMs) to compute this. Alternatively, if the intent is to measure 'dependency-specific information', use mutual information I(dependent; head | context) rather than simple conditional probability. This change is critical: without it, the metric lacks construct validity as a measure of processing cost.\"\n    54\t    },\n    55\t    {\n    56\t      \"category\": \"methodology\",\n    57\t      \"severity\": \"major\",\n    58\t      \"description\": \"The assumption that P(dependent|head) approximates human processing cost is problematic. Language models trained on text estimate P(word|previous words in corpus), which includes many cues not available in real-time processing (e.g., discourse context, world knowledge). More critically, the field now knows that surprisal's fit to reading times peaks at ~2B training tokens and then decreases (Shain et al. EMNLP 2023, Futrell et al. EACL 2026 findings). Using large pre-trained LMs may introduce a mismatch between model surprisal and human processing cost. The hypothesis should address this known issue in the field.\",\n    59\t      \"suggested_action\": \"Address the scale-mismatch issue: (1) Use smaller, deliberately undertrained models if the goal is cognitive plausibility (per Shain et al. 2023 findings), OR (2) Explicitly frame the work as measuring 'information-theoretic cost in the language itself' rather than 'human processing cost', and validate against reading time data if available for a subset of languages. (3) Consider using surprisal estimates from n-gram models or smaller LSTMs as a more cognitively plausible alternative to large Transformer LMs. This is especially important if the hypothesis is making claims about human language processing rather than just formal information theory.\"\n    60\t    },\n    61\t    {\n    62\t      \"category\": \"methodology\",\n    63\t      \"severity\": \"minor\",\n    64\t      \"description\": \"The morphological richness metrics proposed (per-token morpheme count, WALS case marking index) are reasonable but may not capture the specific information-relevant aspects of morphology. For the hypothesis, what matters is not just 'how much morphology' but 'how much does the morphology reduce uncertainty about dependency relations'. A language could have rich inflection that doesn't directly signal dependency relations (e.g., tense marking on verbs that doesn't help identify the subject).\",\n    65\t      \"suggested_action\": \"Refine morphological richness metrics to focus on dependency-relevant morphology: (1) Use the Dependency-Directed Morphological Index from related work (e.g., Bentz et al. 2016 on morphologically rich languages and dependency parsing), (2) Specifically measure case marking (which directly signals grammatical relations), (3) Measure agreement marking (which redundantly signals head-dependent relations). Consider a composite metric: morphological_information = f(case_marking, agreement_marking, head_marking, dependent_marking). This would strengthen the link between the independent variable and the theoretical mechanism.\"\n    66\t    },\n    67\t    {\n    68\t      \"category\": \"evidence\",\n    69\t      \"severity\": \"minor\",\n    70\t      \"description\": \"The hypothesis assumes Universal Dependencies provides 'sufficiently comparable annotation' across languages, but UD annotation guidelines allow language-specific decisions that can affect dependency distance calculations. For example, some languages use enhanced dependencies that add arcs, while others don't. The decision to use only projective trees removes non-projective constructions that may be informative (and cross-linguistically variable).\",\n    71\t      \"suggested_action\": \"Address UD comparability: (1) Use only UD treebanks with similar annotation schemes (e.g., exclude treebanks using non-standard relations), (2) Report sensitivity analyses excluding languages with known annotation differences, (3) Consider using both basic and enhanced dependencies in separate analyses. For projectivity: justify why non-projective trees are excluded (they are rare but may be systematically different in morphologically rich languages where case marking allows freer word order).\"\n    72\t    },\n    73\t    {\n    74\t      \"category\": \"rigor\",\n    75\t      \"severity\": \"minor\",\n    76\t      \"description\": \"The success criteria use coefficient of variation (CV) to compare cross-linguistic variance, but CV is sensitive to mean differences (CV = SD/mean). If IWDD has a systematically different mean than raw DD (which it likely will, since surprisal is in log space), the CV comparison may be misleading. Also, the Steiger's Z test assumes bivariate normality and independent correlations, which may not hold for language-level data with phylogenetic relatedness.\",\n    77\t      \"suggested_action\": \"Use more appropriate statistics: (1) Instead of CV, use Levene's test or Brown-Forsythe test to compare variances directly, (2) Account for phylogenetic relatedness using phylogenetic generalized least squares (PGLS) or include language family as a random effect in linear mixed models, (3) Consider bootstrap confidence intervals for correlation coefficients rather than relying on parametric tests. The phylogenetic issue is well-known in quantitative typology (Dunn et al. 2011, etc.) and should be addressed.\"\n    78\t    },\n    79\t    {\n    80\t      \"category\": \"clarity\",\n    81\t      \"severity\": \"minor\",\n    82\t      \"description\": \"The hypothesis title and summary emphasize 'IWDD varies less than raw distance' but the theoretical mechanism (morphological richness reduces surprisal) is the more novel and interesting claim. The title could better highlight the morphological-information connection.\",\n    83\t      \"suggested_action\": \"Reframe the hypothesis title to highlight the mechanism: e.g., 'Morphological information encoding explains cross-linguistic variation in dependency distance minimisation: Evidence from information-weighted metrics' or 'The information cost of dependency arcs is invariant across languages: A test using information-weighted dependency distance'. This better signals the theoretical contribution beyond just introducing a new metric.\"\n    84\t    }\n    85\t  ],\n    86\t  \n    87\t  \"score\": 4,\n    88\t  \"confidence\": 4,\n    89\t  \"relation_type\": null,\n    90\t  \"relation_rationale\": \"\"\n    91\t}\n    92\t\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/iter_1/review_hypo/.sdk_openhands_agent_struct_out.json", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [58] ASSISTANT · 2026-08-18 20:55:48 UTC

```
The review is complete. Let me provide a summary of the key issues I identified:

## Summary of Review

**Overall Score: 4/10 (Borderline Reject)**

The hypothesis has merit but requires substantial revision before experiments should proceed. The main issues are:

### Major Issues (Must Fix):

1. **Novelty Problem**: The core idea closely overlaps with Futrell's information locality principle (2017, 2019). Futrell already shows that DLM is an approximation to information locality where elements with high mutual information should be close. The proposed IWDD metric is essentially an operationalization of this existing theory. The hypothesis needs to more clearly establish what is truly novel.

2. **Methodological Flaw - Surprisal Definition**: The hypothesis defines surprisal as `-log P(dependent | head)` which contradicts standard surprisal theory. Standard surprisal (Hale 2001, Levy 2008) uses the FULL preceding context: `-log P(word | w1, ..., w{i-1})`. Using only the head is theoretically inadequate and would invalidate the metric's construct validity.

3. **LM Scale Mismatch**: The field now knows that surprisal's fit to human reading times peaks at ~2B training tokens and then DECREASES (recent EMNLP/EACL findings). Using large pre-trained LMs may introduce a mismatch with human processing cost.

### Minor Issues (Should Fix):

4. **Morphological Richness Metrics**: Should focus on dependency-relevant morphology (case, agreement) rather than just counting morphemes.

5. **Statistical Issues**: Coefficient of variation comparison is problematic; should use phylogenetic corrections for cross-linguistic data.

6. **UD Comparability**: Need to address annotation differences across treebanks.

### Path to Improvement:

If the authors: (1) fix the surprisal operationalization, (2) clearly articulate the novel contribution (cross-linguistic invariance test of information locality), and (3) address the methodological issues, the score could rise to 6-7 (Weak/Accept).
```

### [59] HOOK — PostToolUse · 2026-08-18 20:55:48 UTC

```
<system-reminder>You have 111.5 minutes remaining to finish all your tasks.</system-reminder>
```
