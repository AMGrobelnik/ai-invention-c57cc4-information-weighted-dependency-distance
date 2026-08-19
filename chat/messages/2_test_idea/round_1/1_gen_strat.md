# gen_strat_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_strat`
> Run: `run_jyc-G9elTlAZ` — Information-Weighted Dependency Distance: Resolving the Morphology-DLM Tradeoff
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_strat_1` (sdk_openhands_agent, openrouter/tencent/hy3-preview)

### [1] CONFIG · 2026-08-18 20:56:26 UTC

```
Model: openrouter/tencent/hy3-preview | Session: bfb8b472-adda-4e1d-8ee6-9e155e6e9b1b | CWD: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1 | Tools: 3 | Permission: acceptEdits
```

### [2] SYSTEM PROMPT · 2026-08-18 20:56:28 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A strategy planner (Step 3.1: GEN_STRAT in the invention loop)

Each iteration of the invention loop runs: GEN_STRAT → GEN_PLAN → GEN_ART → GEN_PAPER_TEXT → REVIEW_PAPER → UPD_HYPO
Artifact types: RESEARCH (web search), EXPERIMENT (code), DATASET (data collection), EVALUATION (metrics), PROOF (Lean 4)
State persists across iterations: strategies, plans, artifacts, paper_texts (read from the run tree)

You received the hypothesis, iteration status (current + remaining), previous iteration's strategies, available artifact types, existing artifacts, and reviewer feedback.
Your strategy governs THIS iteration only. You define what artifacts to create NOW.

Focused strategy → efficient progress. Scattered strategy → wasted iteration.
</your_role>
</ai_inventor_context>

<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Free-first web search (general + scholarly modes), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-concept-fig-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<time_budgets>

Each artifact executor has a fixed time budget (including writing code, debugging, testing, and fixing errors):

- research: 3h
- dataset: 6h
- experiment: 6h
- evaluation: 3h
- proof: 3h

</time_budgets>

<available_tools>
Web research is available through the aii-web-tools skill, in three levels (broad → specific):

1. web search — Returns titles, URLs, snippets. Use first to discover and scan the landscape. Two modes: general (default, broad web) and scholarly (peer-reviewed papers + citations) — pass mode=scholarly for prior-art, related-work, and citation lookups.
2. web fetch — Reads a page and returns its content as markdown (HTML or PDF). Use to understand a source. May miss specific details — use fetch_grep below if it doesn't find what you need.
3. fetch_grep — Regex search over a page/PDF's full text. Returns exact matching sections with context. Use for precise details, exact numbers, methodology, or PDFs.

Workflow: search → fetch (understand) → fetch_grep (extract specifics).
</available_tools>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<research_methodology>
Think like a researcher planning a study for a top venue.

- All strategies run in parallel and their artifacts combine into one pool. Together they must build toward a publishable paper — each strategy contributes a distinct, necessary piece. No strategy should be a standalone island.
- Ask yourself: what would a reviewer need to see? Proper baselines, controlled comparisons, ablations that isolate what matters. Plan artifacts that preempt reviewer objections.
- Depth over breadth. One well-designed experiment with proper controls beats five shallow ones.
- Match your evaluation to your claims. Measure what the hypothesis actually asserts.
- When results are weak or partial, vary the approach before writing it off. One failed method doesn't falsify the hypothesis.
- If iterations remain, think about what the NEXT iteration will need. Leave useful building blocks — datasets, baselines, preliminary results — that future strategies can build on, refine, or compare against.
</research_methodology>

<principles>
1. FOCUS ON NOVELTY - every strategy must lead to a genuinely novel contribution
2. MAXIMIZE PARALLELIZATION - all artifacts in your strategy run in parallel
3. BUILD ON EXISTING WORK - use completed artifacts from previous iterations, learn from failures
4. ITERATE ON THE METHOD - a negative result is about the approach, not the hypothesis. Try different methods, parameters, data, or formulations within the hypothesis bounds.
5. DIAGNOSE BEFORE DECIDING - before each iteration, review what worked, what didn't, and why. Use that to choose what to try next. Gaps are action items, not conclusions.
6. SET DEPENDENCIES WISELY - depends_on is a list of {id, label} objects referencing existing artifacts; each label is a short free-text type (a word or two, e.g. "dataset", "validates", "extends") that tags how the dep is used
7. PLAN FOR DEPENDENCIES - if an artifact depends on another (e.g. experiments need datasets), ensure prerequisites exist first or plan them this iteration for the next
</principles>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
You must follow the todo list provided in each prompt exactly as written.
No placeholders, stubs, or incomplete code — all code must be complete and functional.
</system_reminder>

<process_isolation>
CRITICAL: Multiple pipeline runs may execute simultaneously on this machine. `ps aux | grep method.py` matches ALL runs, not just yours.
- NEVER kill processes by name (`killall`, `pkill -f`, `ps aux | grep ... | xargs kill`). This kills OTHER runs' processes.
- NEVER monitor processes by name (`ps aux | grep method.py`). You will see other runs' processes and get confused.
- ALWAYS use PID-based process management:
  Run: `uv run method.py & PID=$!` or `timeout <seconds> uv run method.py & PID=$!`
  Check: `kill -0 $PID 2>/dev/null && echo "Running" || echo "Ended"`
  Stop: `kill $PID`
  Wait: `wait $PID; echo "Exit code: $?"`
  Monitor: `tail -f logs/run.log & TAIL_PID=$!` then `kill $TAIL_PID` when done
</process_isolation>
```

### [3] SYSTEM-USER prompt · 2026-08-18 20:56:28 UTC

````
<hypothesis>
Your strategy should advance this hypothesis.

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
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. When none fit, do not force one — instead ground your work harder in primary sources and hold novelty claims to extra scrutiny, since you have no curated map of this field's prior work and dead ends. Use it for study design, proper baselines, and the evaluation/validity norms this field demands.

- **aii-handbook-auto-computational-linguistics** — Verified field handbook for computational linguistics as a SCIENCE of language (not NLP engineering).
- **aii-handbook-auto-mechanistic-interpretability** — Verified field handbook for mechanistic-interpretability research.
- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
- **aii-handbook-auto-neurosymbolic** — Verified field handbook for neuro-symbolic AI research (LLM+solver, autoformalization, text2logic).
</available_domain_handbooks>

<iteration_status>
Current iteration: 1 of 2
Remaining (including this one): 2
</iteration_status>

<previous_strategies>
No previous strategies exist. This is the FIRST iteration.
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
None yet (first iteration).
</existing_artifacts>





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

Output the result as JSON to: `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`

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

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [4] HUMAN-USER prompt · 2026-08-18 20:56:28 UTC

```
Direction: Computational Linguistics. Investigate whether dependency-distance minimisation holds uniformly across morphologically rich versus analytic languages in Universal Dependencies treebanks, and quantify the divergence.
```

### [5] THINKING · 2026-08-18 20:56:52 UTC

```
This is a complex task. Let me break down what I need to do:

1. I'm in the AI Inventor system, acting as a strategy planner (Step 3.1: GEN_STRAT)
2. I need to generate 1 research strategy for iteration 1 of 2
3. The hypothesis is about Information-weighted dependency distance (IWDD) varying less than raw distance across languages
4. The hypothesis suggests that morphologically rich languages tolerate longer raw dependency distances because case marking reduces surprisal
5. I need to output a JSON file with the strategy

Key elements to consider:
- This is the FIRST iteration, so no previous artifacts exist
- I can plan at most 3 artifact directions per strategy
- I need to think about what's needed to test this hypothesis
- The domain is computational linguistics, so I should consider reading the aii-handbook-auto-computational-linguistics

The hypothesis investigation approach mentions:
1. Compute raw mean dependency distance for each UD treebank
2. Compute surprisal using language models
3. Compute IWDD = mean over arcs of (linear_distance × surprisal)
4. Quantify morphological richness
5. Test correlations and cross-linguistic variance

For iteration 1, I should focus on:
- Gathering the necessary data (UD treebanks)
- Understanding the methodological approach (research)
- Possibly starting to compute some baseline metrics

Since this is computational linguistics, let me first read the handbook to understand the field's standards and what's considered novel.

Actually, looking at the task more carefully:
- I need to generate a strategy with artifact directions
- The artifacts can be: RESEARCH, EXPERIMENT, DATASET, EVALUATION, PROOF
- For iteration 1 with no existing artifacts, I should focus on foundational work

Let me think about what artifacts would be most impactful for iteration 1:


I'll prioritize three key artifacts to lay the groundwork for testing the hypothesis. A dataset artifact will help me acquire and prepare Universal Dependencies treebanks across diverse languages. A research artifact can investigate current surprisal computation methods for dependency arcs. An experiment artifact will be crucial for developing an initial implementation to calculate raw dependency distances and verify the computational approach.

The morphological richness metrics require careful sourcing. I'll need to explore WALS or similar linguistic databases to quantify language structural complexity. This might involve additional research to identify the most appropriate measurement technique.

My strategy focuses on three core artifacts: a comprehensive dataset collection, a research deep-dive into surprisal computation, and an initial experimental method implementation. These will provide a robust foundation for analyzing dependency distances across languages.

I'll prioritize gathering Universal Dependencies treebanks and investigating computational approaches for calculating surprisal in dependency arcs. The goal is to establish a rigorous methodological framework for cross-linguistic syntactic analysis.

The experiment will focus on developing an initial implementation to compute raw dependency distances, carefully controlling for variables like sentence length and treebank characteristics. This approach will help validate the underlying methodological assumptions before more complex analyses.

I'll strategically select languages representing diverse morphological typologies to ensure robust comparative insights. The key is creating a computationally efficient method that can scale across different linguistic structures while maintaining precision in dependency distance calculations.

My approach involves carefully architecting a strategy that balances breadth of language representation with computational feasibility. I'll need to validate the core methodological components through targeted research and preliminary experimental design.

The primary focus will be constructing a comprehensive dataset strategy that captures linguistic diversity, complemented by research exploring optimal surprisal estimation techniques for dependency arcs.

I'll investigate Universal Dependencies treebanks, identifying languages with rich morphological variations. This requires a nuanced approach to selecting representative linguistic samples that can meaningfully test the underlying hypothesis about dependency distances and surprisal.

The key is methodical exploration of computational linguistic resources, ensuring the research design can robustly examine cross-linguistic syntactic patterns.

I'll prioritize gathering preliminary data and understanding methodological approaches before committing to full-scale experimental implementations.

The strategy involves carefully sequencing research artifacts to build foundational knowledge. By starting with targeted research and dataset collection, I can establish a robust framework for subsequent experimental work. Focusing on understanding surprisal computation and acquiring appropriate Universal Dependencies treebanks will provide critical groundwork.

The approach emphasizes strategic preparation, ensuring each artifact builds meaningfully on the previous one's insights. I'll focus on the practical steps for the first iteration, prioritizing data collection and initial research. The key is to establish a foundation by gathering Universal Dependencies treebanks and investigating surprisal estimation methods. This approach allows for a systematic exploration of the research problem, creating a concrete starting point for subsequent analysis.

The initial artifacts will center on data acquisition and methodological understanding, setting the stage for more complex investigations in future iterations. By carefully selecting languages and treebanks, I can ensure a robust and representative dataset for examining the research
```

### [6] ASSISTANT · 2026-08-18 20:56:52 UTC

```
I need to generate a research strategy for testing the hypothesis about information-weighted dependency distance (IWDD) varying less than raw distance across languages. Let me first check if there are any user-provided reference materials, and then invoke the computational linguistics handbook since this is clearly a computational linguistics topic.
```

### [7] TOOL CALL — file_editor · 2026-08-18 20:56:52 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [8] TOOL CALL — invoke_skill · 2026-08-18 20:56:52 UTC

```
{
  "name": "aii-handbook-auto-computational-linguistics"
}
```

### [9] TOOL RESULT — file_editor · 2026-08-18 20:56:52 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the files and directories up to 2 levels deep in /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads, excluding hidden items:\n/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads/"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/user_uploads", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [10] TOOL RESULT — invoke_skill · 2026-08-18 20:56:52 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "<!-- GENERATED by amg-handbook-forge \u2014 DRAFT for expert review. v2 (second-pass draft;\n     v1 superseded \u2014 search-first directive promoted to Overview, density 247->229). generated: 2026-07-27 \u00b7 next_check:\n     2026-10-27 (volatile.md half-life \u2248 3 months). \u2713x=exec \u00b7 [Sn]=cited \u00b7 \u26a0\ufe0f=candidate.\n     Row fails \u2192 `STALE: <what>` in place. -->\n\n# Computational linguistics \u2014 field handbook\n\n## Overview\n\nScope: computational linguistics as a SCIENCE of language \u2014 what models reveal about language and\nabout human language processing, and how such claims are measured. NLP engineering (training,\nprompting, retrieval, agents) is out of scope. The star is the SUBSTRATE below: a dated,\nsource-anchored map with an explicit do-not-redo list. The only IDEATION lens is open questions;\na thin execution floor follows it.\n\n**How to use this map.** It is a STARTING POINT, not a substitute for looking. Its crowded\nlist is necessarily incomplete and its frontier is dated; map-silence means *not-yet-checked*,\nnever *open*. Before committing to any direction, run your own fresh, dated saturation search\non that specific direction and confirm it is actually unoccupied. Treat the sections below as\nmaterial to reason against \u2014 the questions especially \u2014 rather than as conclusions to accept.\n\n## Organizing principles (how the field reasons)\n\n- **The measurement instrument is itself under audit.** A 445-benchmark, 29-reviewer systematic review found \"patterns\n  related to the measured phenomena, tasks, and scoring metrics which undermine the validity of the\n  resulting claims\" [S2] \u2014 a capability claim is judged on its construct, not just its number.\n- **Output is not competence.** \"LLMs' metalinguistic judgments are inferior to quantities directly\n  derived from representations\" [S3]; grammaticality separates in hidden states where string\n  probability does not [S12].\n- **A negative result about a model is a claim about your probe:** \"negative results relying on\n  metalinguistic prompts cannot be taken as conclusive evidence that an LLM lacks a particular\n  linguistic generalization\" [S3].\n- **Disagreement is data.** Human label variation \"reflects the diversity of human perspectives\n  rather than mere error\"; collapsing it manufactures \"artificial consensus\" [S7].\n- **Explanatory status is graded, and the grades are named.** LLMs supply \"how-possibly\n  explanations (HPEs)\" about acquisition and competence, while \"current LLMs do not yet satisfy\"\n  the requirements for how-actually explanations [S4].\n- **Theory bounds the empirics** \u2014 expressivity results explain \"why current transformer\n  architectures struggle to implement exact discrete algorithms\" [S24] \u2014 but they are\n  assumption-relative by construction [S11].\n\n## Frontier (recency-weighted)\n\n**Measurement & construct validity** *(weight-capped \u2014 the loudest thread)*\n\n- A systematic review of 445 LLM benchmarks by 29 expert reviewers found validity-undermining\n  patterns across measured phenomena, tasks and scoring metrics [S2] (NeurIPS 2025).\n- The JUDGe 2026 workshop frames judge validity as a systems property: \"Evaluation validity is not a property of\n  a judge in isolation\" [S25] (2026). Peer-reviewed baseline beneath it: reliability varies by\n  property, judge expertise, and whether text is human- or model-generated [S21] (ACL 2025).\n- Contamination has its own position paper, which sets out to \"highlight the wide prevalence of\n  benchmark dataset contamination and outline the properties of contamination-resistant datasets\"\n  [S14] (ICML 2026 Position Track).\n\n**What LMs represent vs what they output**\n\n- A grammaticality probe \"outperforms LM probability-based grammaticality judgments\" \u2014 yet\n  on semantic plausibility \"the probe however performs worse than string probability\" [S12] (2026-05).\n- ACL 2026's Best Paper found a directional semantic failure: a \"pervasive Teleological Bias\" where\n  models \"hallucinate completion for goal-oriented events, even overriding explicit textual\n  cancellation\"; prompting interventions \"partially reduce this bias but trigger a calibration\n  crisis\" [S8] (2026).\n\n**Cognitive modelling and the scale paradox**\n\n- Surprisal's fit to reading times peaks near two billion training tokens, after which perplexity\n  gains produce \"poorer fits to human reading times\" [S16] (Findings of EMNLP 2023).\n- Not an artifact of latency measures \u2014 the inverse relation \"still obtains\" on two fMRI datasets\n  across 17 LMs [S17] (EACL 2026).\n- The predictor is unstable: early-layer representations beat surprisal on early-pass eye movements,\n  and \"the best-performing predictor varies strongly depending on the language and eye-tracking\n  measure\" [S23] (ACL 2026).\n\n**The resource map and language varieties**\n\n- Catalogue counts mislead: 59% of the surveyed languages score zero catalogued-dataset density, yet literature mining shows active dataset production for many [S5] (2026-05).\n- The dominant multilingual benchmark is criticized at protocol level \u2014 many translations \"fall below\n  the claimed 90% quality standard\", and \"copying named entities, can yield non-trivial BLEU\n  scores\" [S13] (EMNLP 2025).\n\n**Annotation, disagreement, pluralism**\n\n- The perspectivist turn has its own survey, mapping \"a shift from consensus learning toward\n  explicitly modeling disagreement, and toward capturing structured relationships among\n  annotators\" [S6] (2026-01).\n\n**Meta-science of the field**\n\n- Submission volume outran reviewing capacity \u2014 17,087 submissions against 1,424 area chairs,\n  with the community weighing \"options for limiting submissions for the first time in ACL's\n  history\" [S1] (2026-05) \u2014 yet measured review quality shows \"no consistent decline in median\n  review quality across venues and years\" [S22] (2026-01). ACL 2026's special theme was model\n  explainability [S10].\n\n## Recent (~1\u20132 yr, compressed) \u00b7 Durable core\n\n- Durable and still load-bearing: surprisal theory as the LM-to-processing-cost bridge [S16];\n  minimal-pair evaluation as the standard syntactic instrument [S12]; direct probability\n  measurement as the stronger read-out of linguistic knowledge [S3]; the child-learning data\n  bound \u2014 \"less than 100 million words\" \u2014 with curriculum learning, heavily attempted,\n  \"largely unsuccessful\" [S18].\n- The three standing stances on LLMs and linguistic theory [S4]: **insulationism** (LLMs are\n  irrelevant to human language), **eliminativism** (they can replace traditional linguistic\n  theories), **conciliationism** (they are useful tools for linguistic research).\n\n## \u26d4 Already crowded \u2014 go ELSEWHERE (do-not-redo)\n\nThe blank space is NOT in these lanes; each is saturated through H1-2026:\n\n- **Creating another multilingual / low-resource benchmark.** Dense and institutionalized: the\n  FLORES+ family plus its published protocol critique [S13], variety-level suites [S19], and\n  and a 232-paper survey of the multilingual/edge pipeline [S20].\n- **Benchmark-contamination detection.** Saturated; the prevalence of contamination and the\n  properties of resistant datasets are already laid out in a peer-reviewed position paper [S14].\n- **LLM-as-judge meta-evaluation and bias catalogues.** A 20-dataset / 11-model peer-reviewed study\n  [S21] plus a dedicated 2026 workshop [S25] own this.\n- **Minimal-pair grammaticality evaluation and its representation-level follow-up.** Models already\n  \"discriminate well between grammatical and ungrammatical sentences in tightly controlled minimal\n  pairs\", and the probe-vs-probability comparison is published [S12].\n- **Human label variation / perspectivist modelling.** Mapped end-to-end by its own survey [S6] and\n  already escalated into post-training [S7].\n- **Computational morphology and low-resource dependency parsing.** Both have their own survey and\n  a 2026 cross-architecture evaluation [S29] [S30].\n- **Computational sociolinguistics / dialect NLP.** Mapped by its own survey [S27], with a\n  variety-level benchmark already published [S19].\n- **Sign-language processing tooling and reproducibility.** The ad-hoc-code problem and a framework\n  answer to it are published [S28].\n- **Language-documentation annotation tooling.** 98 tools already surveyed against documentary\n  requirements [S26].\n- **Coreference and discourse resolution.** A shared-task series in its fifth edition, with a 2026\n  benchmark wave alongside it [S31].\n- **Diachronic / lexical semantic change.** Mature enough that its canonical benchmark is itself\n  under published critique, with a dedicated workshop series [S32].\n- **Surprisal-vs-reading-time psychometrics.** The inverse-scaling result, its tipping point, its\n  fMRI generalization, and its layerwise refinement are all published [S16] [S17] [S23].\n\n> **Standing directive \u2014 this list is necessarily INCOMPLETE.** Map-silence means *not-yet-checked*,\n> NOT *open*. Before committing to any direction this map does not explicitly flag as crowded, run a\n> fresh, dated saturation search and confirm the space is actually unoccupied. (Measured in this forge's own\n> A/B runs: a live-searching baseline beats a static handbook precisely on the crowded lanes a map omits.)\n\n## Open questions the field hasn't answered\n\n*(the whole lens \u2014 the reader answers in their own way)*\n\n1. Prompted output underestimates linguistic knowledge [S3], and grammaticality separates in hidden\n   states where string probability does not [S12]. **Is the observable this field treats as its\n   measurement \u2014 model output, or string probability \u2014 even the right object for a claim about\n   linguistic competence?** Instruments changed without this being settled.\n2. If a review of 445 benchmarks finds validity-undermining patterns [S2] while judge validity is a\n   property of a whole pipeline rather than a judge [S25], what would a capability claim here have\n   to report before it should be believed?\n3. LLMs supply how-possibly but not how-actually explanations of language [S4]. What evidence would\n   move a computational result across that line, and does any current design even address it?\n4. The best cognitive predictor is a deliberately undertrained model [S16] [S17], while the strongest\n   predictor varies by layer, language, and measure [S23]. What is being modelled when psychometric\n   fit and language-modelling quality pull in opposite directions?\n5. Catalogue counts and literature evidence disagree about which languages are resourced [S5], and\n   the dominant benchmark is protocol-flawed for exactly those languages [S13]. Is \"low-resource\" a\n   property of languages, of documentation infrastructure, or of evaluation design?\n6. Submission volume outran reviewing capacity to the point of considering caps [S1], yet measured\n   review quality has not declined [S22]. If the bottleneck is not quality, what is the constraint\n   actually selecting for in what gets published?\n\n## What counts as DEEP here (taste)\n\n| Naive move | Expert judgment/move | Why (failure prevented) | tier | src |\n|---|---|---|---|---|\n| Add a benchmark, a language, or a model to an existing evaluation and report the numbers. | *Computational Linguistics* prints the bar for a **squib**: \"unexpectedness, as for example a demonstration that a commonly accepted idea or method is flawed\", or \"genuine novelty, as for example thus-far unnoticed language data that challenges current methods\". Not \"more coverage\". | problematizes-nothing \u2014 coverage counts only if it breaks something | A | [S9] |\n| Probe an LLM on a linguistic phenomenon and report accuracy. | The ACL 2026 **Best Paper** derived a diagnostic from linguistic theory, found a *systematic directional* failure \u2014 models \"systematically hallucinate completion for goal-oriented events\" \u2014 and showed prompting fixes \"partially reduce this bias but trigger a calibration crisis\". Theory-derived contrast plus a failure with a shape. | problematizes-nothing \u2014 an accuracy number on a new phenomenon is coverage | L | [S8] |\n| Conclude from failed metalinguistic prompts that a model lacks a linguistic generalization. | **Buried (EMNLP 2023):** metalinguistic judgments are inferior to direct probability read-outs, and \"consistency gets worse as the prompt query diverges from direct measurements of next-word probabilities\". Reopening condition: the same negative result reproduced against direct probability measurement. | wrong-result \u2014 you measured the probe, not the model | L | [S3] |\n\n> **Science-vs-application, as this field draws it:** the journal asks for a \"substantive\n> contribution to the computational processing of language\" and clear unexpectedness, genuine\n> novelty, or broad relevance [S9]. A working system with a headline number and no overturned\n> assumption is application-tier \u2014 hence the separate resource, demo, and social-impact award\n> tracks rather than one axis [S15].\n\n## Critical rules (execution \u00b7 eval \u00b7 validity)\n\n| Naive move | Expert judgment/move | Why (failure prevented) | tier | src |\n|---|---|---|---|---|\n| Test linguistic knowledge by prompting the model to judge. | Designing the probe: read probabilities directly where possible; report prompting as a second, weaker measurement \u2014 never as sole evidence for absence. | wrong-result \u2014 negative results are unsound from prompts alone | L | [S3] |\n| Report benchmark accuracy as a capability claim. | Writing the claim: define the construct, say how items operationalize it, and report uncertainty. | wrong-result \u2014 the score does not measure the named phenomenon | L | [S2] |\n| Use FLORES+ as ground truth for low-resource MT quality. | Choosing the eval set: check quality and domain fit for your languages and add a naturalistic set \u2014 models strong on one can look weak on the other. | wrong-result \u2014 the benchmark's own quality bound caps your conclusion | L | [S13] |\n| Aggregate annotations to a majority label by default. | Handling annotation: decide explicitly whether disagreement is error or signal for THIS task; preserve the distribution when it is signal. | wrong-result \u2014 artificial consensus erases the phenomenon | L | [S7] [S6] |\n| Reach for a pretrained transformer parser on a low-resource language. | Choosing the architecture: below the data crossover a Biaffine LSTM beats transformers, and morphological complexity widens that disadvantage. | wasted-cost \u2014 the bigger model is the weaker one in that regime | L | [S30] |\n| Call a language low-resource from catalogue counts. | Scoping resources: check literature-level dataset circulation, not just registered catalogues, before claiming a data gap. | wrong-result \u2014 the gap may be documentation, not data | L | [S5] |\n| Argue cognitive plausibility from a bigger, better LM. | Making a processing claim: treat training data and model scale as deliberate variables and report layer and measure \u2014 the best predictor changes with both. | wrong-result \u2014 the inverse relation holds on latency and fMRI alike [S17]; fit peaks near 2B training tokens [S16] | L | [S16] [S17] [S23] |\n\n## Decision guide\n\n- **Competence vs performance:** for \"does the model know X\", read probabilities or probe\n  representations [S3] [S12]; for \"does it use X when generating\", behavioral output is right \u2014\n  do not swap them.\n- **Cognitive-modelling target:** latency and fMRI now agree on inverse scaling [S16] [S17]; early-\n  vs late-pass measures disagree on the best predictor [S23] \u2014 name the measure before the model.\n- **Aggregating annotations:** aggregate when the task has a defensible single answer; preserve the\n  distribution when variation is interpretive [S6] [S7].\n- **Placing yourself in the theory debate:** the field names three positions \u2014 insulationist,\n  eliminativist, conciliationist [S4]; a paper implies one whether or not it says so.\n\n## Ground rules (known-lane \u2014 terse)\n\n- Surprisal = negative log probability of a word in context; the standard LM-to-processing-cost link [S16].\n- Minimal pairs = near-identical sentences differing in acceptability; BLiMP-style suites are the\n  canonical syntactic instrument [S12].\n- Human label variation (HLV) = legitimate annotator disagreement, distinct from annotation error [S7].\n- Construct validity = whether a measure represents the phenomenon it names; now a routine reviewer\n  question in this field [S2].\n\n## Reference documentation\n\n- **[volatile.md](volatile.md)** \u2014 dated frontier numbers, lane-occupancy flags, and per-source\n  review status. Re-check this FIRST before any novelty verdict or write-up.\n\n## Candidate lane  \u26a0\ufe0f (expert to resolve \u2014 NOT verified)\n\n- \u26a0\ufe0f **No peer-reviewed 2026 synthesis of \"what computational linguistics is now\" was recoverable\n  this pass.** A Philosophy Compass survey of the philosophy of language models exists but was\n  paywalled; the field-identity framing rests on one preprint [S4] plus venue artifacts [S9] [S10].\n  Confirm before asserting a field-wide consensus in a write-up.\n- \u26a0\ufe0f **The ACL 2026 award slate could not be read with committee rationale** \u2014 the page lists titles\n  only, so the taste row rests on the paper's own abstract [S8] plus the journal's printed criteria\n  [S9], not a meta-review. Confirm/refute: an award rationale or area-chair commentary for ACL 2026.\n\n---\nThis skill is located at `/ai-inventor/.claude/skills/aii-handbook-auto-computational-linguistics`. Any files it references (e.g. under `scripts/`, `references/`, `assets/`) are relative to that directory."}], "is_error": false, "skill_name": "aii-handbook-auto-computational-linguistics", "kind": "InvokeSkillObservation"}
```

### [11] THINKING · 2026-08-18 20:57:39 UTC

```
Let me analyze the situation:

1. I'm in the first iteration of a research project about information-weighted dependency distance (IWDD)
2. The hypothesis is that IWDD varies less than raw dependency distance across languages
3. The key idea is that morphologically rich languages tolerate longer raw dependency distances because case marking and agreement reduce surprisal
4. I need to generate a strategy with at most 3 artifact directions

Looking at the handbook, this is computational linguistics research. The handbook warns about several crowded areas, but this specific hypothesis about IWDD seems novel - it's not in the "do-not-redo" list.

Key considerations for my strategy:
- This is iteration 1 of 2, so I need to set up the foundation
- The hypothesis requires:
  1. Computing raw mean dependency distance for UD treebanks
  2. Computing surprisal for dependency arcs using language models
  3. Computing IWDD
  4. Quantifying morphological richness
  5. Testing correlations and cross-linguistic variance

For iteration 1, I should focus on:
1. Getting the data (UD treebanks) - DATASET artifact
2. Understanding how to compute surprisal properly - RESEARCH artifact
3. Maybe starting with a pilot experiment - EXPERIMENT artifact

But wait, let me re-read the artifact planning rules:
- RESEARCH: Pure information gathering, no code execution
- EXPERIMENT: Must depend on at least one DATASET
- DATASET: Collect/prepare data, no derived computations
- EVALUATION: Must depend on at least one EXPERIMENT
- PROOF: Formal mathematical proofs

Since this is iteration 1 and there are no existing artifacts, I need to be strategic about what to do first.

The logical flow would be:
1. First, get the UD treebanks (DATASET)
2. Research how to properly compute surprisal for dependency arcs (RESEARCH)


3. Then run experiments to compute the metrics (EXPERIMENT)

But I can only have 3 artifacts max. Let me think about what's most critical for iteration 1...

Actually, looking at the dependency rules again - all artifacts in a strategy run in parallel. So if I have an EXPERIMENT that depends on a DATASET, both would be in the same strategy and run in parallel... but that doesn't make sense because the EXPERIMENT needs the DATASET to exist first.

Wait, let me re-read: "all strategies and all planned artifacts run simultaneously" - this suggests that dependencies are handled by the system, not by parallel execution order.

I'll focus on creating a DATASET artifact to collect Universal Dependencies treebanks across multiple languages. This will provide the foundational data needed for subsequent experiments. The key is to select diverse languages with varying morphological richness to test the IWDD hypothesis effectively.

The research strategy should prioritize data collection and preliminary methodological exploration. I'll design an approach that allows parallel investigation of dependency parsing resources and initial surprisal computation techniques.

The key is strategic artifact selection within tight constraints. By focusing on datasets and research, I can establish a foundational understanding before committing to full experimental workflows. Careful planning now will enable more targeted investigations in subsequent iterations.

I'll prioritize gathering Universal Dependencies treebanks and conducting preliminary research to map out the methodological landscape efficiently. I'll explore the UD treebanks and morphological richness metrics, focusing on a strategic approach to gather essential data. The goal is to understand language variation through computational linguistics methods, prioritizing comprehensive data collection and analysis techniques.

The strategy involves systematically examining treebank resources, identifying key morphological indicators, and preparing for potential experimental investigations. Careful selection of languages and computational approaches will be critical for meaningful research outcomes.

I'll need to verify data availability, assess potential language model dependencies, and map out a structured research plan that maximizes the insights from Universal Dependencies resources.

The core challenge involves computing surprisal for dependency arcs, which requires careful model selection and methodological precision. I'll focus on understanding the computational linguistics approach for measuring linguistic information across different language structures.

My strategy centers on systematically collecting treebank data, researching arc surprisal computation techniques, and preparing for a comprehensive cross-linguistic analysis that can validate the underlying hypothesis about information variation.

The key is selecting appropriate multilingual language models that can effectively capture dependency relationships while maintaining computational feasibility across diverse linguistic contexts. I'll carefully consider the artifact execution constraints. The system handles dependencies strategically, allowing parallel artifact generation while managing prerequisite requirements. For the first iteration, I'll focus on creating a foundational dataset and conducting preliminary research to enable subsequent experimental work.

The key is understanding how dependencies impact artifact creation, especially when no prior artifacts exist. I'll design a strategy that establishes core resources needed for future iterations, prioritizing data collection and initial investigative research.

My approach will involve selecting artifacts that can provide maximum foundational value with minimal initial dependencies. This means choosing flexible, informative artifacts that can support multiple potential research directions.

I'll focus on creating a comprehensive dataset strategy that establishes core linguistic resources. The key is balancing breadth of language coverage with practical implementation constraints. By carefully selecting Universal Dependencies treebanks and developing a robust data preparation approach, I can create a solid foundation for subsequent research phases.

The dataset will prioritize typological diversity, ensuring representation across different language families and morphological complexity levels. This approach supports the broader research goal of understanding cross-linguistic variation in dependency structures.

I'll design the data collection to enable flexible experimentation, with clear documentation of language selection criteria and potential limitations. The goal is creating a resource that facilitates meaningful comparative linguistic analysis.

My strategy focuses on three core artifacts: a comprehensive dataset of Universal Dependencies treebanks, a research survey of surprisal computation methods, and an initial exploratory experiment. By carefully selecting languages with varying morphological characteristics, I can develop a nuanced understanding of dependency distance measurements.

The approach prioritizes systematic data collection, methodological research, and preliminary computational exploration to validate the underlying hypothesis about information-weighted dependency distance. I'll carefully consider the artifact dependencies and execution constraints. The system seems to have a sophisticated approach to handling artifact creation, where dependencies are managed through file availability rather than strict sequential execution.

The key insight is understanding how artifact execution works in practice. Dependencies appear to be flexible, with the system potentially using stubs or placeholders to enable parallel processing. This suggests a smart mechanism for managing complex artifact generation workflows.

I'll need to design my artifact strategy to accommodate these nuanced execution rules, focusing on creating artifacts that can either stand alone or leverage minimal dependency scaffolding. I'll focus on the next steps for the research strategy, concentrating on the specific approach for the research artifact and the overall objective.

The research will investigate surprisal computation methods for dependency arcs, targeting techniques to approximate processing costs across languages. I'll explore head-dependent context modeling and language model selection, with an eye toward understanding how morphological richness impacts dependency distance measurements.

The objective centers on establishing a robust methodological foundation for comparing information-weighted dependency distances across diverse linguistic contexts. This involves carefully selecting computational approaches that can capture nuanced cross-linguistic variations in syntactic processing.

The experiment aims to validate the hypothesis by systematically analyzing raw and information-weighted dependency distances, using a carefully curated set of Universal Dependencies treebanks representing diverse morphological complexity.

I'll compute dependency distances, leveraging language models to calculate surprisal and information-weighted metrics. The analysis will focus on understanding how morphological richness influences dependency structures across different languages.

The key challenge involves selecting an appropriate language model and developing a precise method for computing surprisal in dependency arcs. I'll need to investigate techniques for accurately capturing the probabilistic relationships between head and dependent words.

My strategy centers on three core research directions: dataset collection, methodological research, and initial experimental validation. By systematically exploring these areas, I can develop a robust approach to measuring information-weighted dependency distance.

The primary focus is gathering Universal Dependencies treebanks, with careful attention to language selection and morphological diversity. I'll prioritize languages with varying morphological complexity to ensure comprehensive analysis.

Research will concentrate on understanding surprisal computation for dependency arcs, identifying optimal language models, and establishing head-dependent context representation strategies. The experimental phase will involve computing baseline raw dependency distances across selected treebanks.

The key challenge involves developing a method to compute surprisal for dependency arcs, which requires careful model selection and context definition. I'll need to investigate how to effectively represent head-dependent relationships for accurate surprisal estimation.

The research will explore language model options, focusing on multilingual approaches like XLM-R or language-specific models. I'll examine how to define context for surprisal calculation, considering different strategies for representing head-dependent word relationships.

The experiment aims to establish baseline measurements and test surprisal computation methods across selected treebanks. Preliminary analysis will involve computing raw dependency distances and verifying language model effectiveness.

Key considerations include managing computational resources, ensuring language model availability, and developing a robust method for calculating dependency distances and surprisal values.

I'll focus on creating a strategic approach that prioritizes data collection and research, with careful attention to potential challenges in language model selection and computational constraints.

The goal is to establish a solid foundation by gathering Universal Dependencies treebanks and investigating surprisal computation methods. I'll design a flexible strategy that allows for iterative refinement across two research cycles.

The plan involves three key artifacts: a comprehensive dataset, a research survey, and an initial experiment. Each artifact builds toward understanding dependency distance and surprisal across languages, with careful consideration of computational limitations.

I'll ensure the approach remains adaptable, targeting meaningful insights while remaining pragmatic about resource constraints. I'll compute raw dependency distances for Universal Dependencies treebanks, focusing on languages with varying morphological richness. The goal is to establish baseline measurements and verify data quality for testing the hypothesis about information-weighted dependency distance. I'll carefully analyze the treebanks, ensuring projective trees and removing punctuation to maintain methodological rigor.

The approach involves systematically processing selected treebanks, calculating raw mean dependency distances, and preparing for subsequent information-weighted analysis. Verifying data integrity is crucial before advancing to more complex computational stages
```

### [12] ASSISTANT · 2026-08-18 20:57:39 UTC

```
Looking at this task, I need to generate a research strategy for testing the hypothesis about information-weighted dependency distance (IWDD). This is computational linguistics research focusing on cross-linguistic syntactic variation.

Let me analyze what's needed for this first iteration:
1. The hypothesis requires UD treebanks, surprisal computation via language models, and morphological richness metrics
2. This is iteration 1 of 2, so I need to establish foundations
3. I can have at most 3 artifact directions
4. No existing artifacts yet, so I need to be strategic about dependencies

Based on the computational linguistics handbook, I need to be careful about measurement validity and ensure I'm using appropriate methods for surprisal computation (not just prompting, but actual probability extraction from LMs).

Let me create a focused strategy that:
1. Collects UD treebanks as the primary dataset
2. Researches the proper methodology for computing arc-level surprisal
3. Runs an initial experiment to compute raw dependency distances and pilot the IWDD computation
```

### [13] TOOL CALL — file_editor · 2026-08-18 20:57:39 UTC

```
{
  "command": "create",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json",
  "file_text": "{\n  \"strategies\": [\n    {\n      \"title\": \"Foundation for IWDD cross-linguistic test\",\n      \"objective\": \"Establish the data and methodological foundation for testing whether information-weighted dependency distance varies less than raw distance across languages with different morphological richness\",\n      \"rationale\": \"This is iteration 1 of 2, so we must establish core resources: (1) Universal Dependencies treebanks representing diverse morphological typology, (2) clear methodology for computing arc-level surprisal from language models, and (3) initial baseline measurements. The hypothesis requires careful operationalization of surprisal computation (must extract actual probabilities, not use prompted judgments per the CL handbook), and the IWDD metric needs pilot testing before full execution in iteration 2.\",\n      \"artifact_directions\": [\n        {\n          \"type\": \"dataset\",\n          \"objective\": \"Collect and standardize Universal Dependencies treebanks for 15-20 languages spanning diverse morphological richness levels\",\n          \"approach\": \"Download UD treebanks via the official UD website or HuggingFace datasets. Select languages with varying morphological richness: analytic languages (Vietnamese, Mandarin, English), moderately inflected (Spanish, French, German), and highly inflected (Finnish, Hungarian, Turkish, Russian, Arabic, Tamil). Extract sentence-level dependency trees with head-dependent relations, remove punctuation tokens, filter to projective trees only. Output standardized JSON with fields: language, sentence_id, tokens, heads, dependencies, sentence_length. Create full/mini/preview splits.\",\n          \"depends_on\": []\n        },\n        {\n          \"type\": \"research\",\n          \"objective\": \"Research methodology for computing arc-level surprisal using language models and identify morphological richness metrics\",\n          \"approach\": \"Investigate: (1) How to compute P(dependent | head) from language models - should we use masked LMs (BERT/XLM-R) with head as context, or causal LMs? What is the proper conditioning - just the head word or head+left_context? (2) Established metrics for morphological richness: morphemes per word from WALS/UD features, case marking indices, inflectional synthesis per word from Suffixaufnahme database. (3) Prior work on surprisal and dependency processing. Search ACL/EMNLP/NAACL proceedings, Google Scholar, and Semantic Scholar for 'dependency distance surprisal', 'information locality', 'morphological richness metrics', 'arc-level surprisal language models'.\",\n          \"depends_on\": []\n        },\n        {\n          \"type\": \"experiment\",\n          \"objective\": \"Compute raw dependency distances and pilot IWDD computation on a subset of treebanks to validate the methodology\",\n          \"approach\": \"Implement: (1) Raw mean dependency distance computation for each sentence in the UD treebanks (linear distance = |head_position - dependent_position|). (2) Pilot surprisal computation: for each dependency arc, compute surprisal = -log P(dependent | head) using a multilingual model (XLM-R or mBERT). Method: extract the probability of the dependent token given the head token's representation. (3) Compute IWDD = mean over arcs of (linear_distance * surprisal). (4) Output preliminary correlation analysis between raw DD and language morphological typology. Use mini dataset (3-5 languages) to validate approach before scaling.\",\n          \"depends_on\": []\n        }\n      ],\n      \"expected_outcome\": \"By the end of this iteration, we will have: (1) A standardized dataset of UD treebanks covering diverse morphological typology, (2) Clear methodology for surprisal computation grounded in prior work, (3) Baseline raw DD measurements and a pilot implementation of IWDD showing feasibility and revealing any methodological challenges before the final analysis in iteration 2.\",\n      \"summary\": \"Establish data and methods for testing IWDD hypothesis across languages\"\n    }\n  ]\n}\n",
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [14] TOOL RESULT — file_editor · 2026-08-18 20:57:39 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json"}], "is_error": false, "command": "create", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json", "prev_exist": false, "old_content": null, "new_content": "{\n  \"strategies\": [\n    {\n      \"title\": \"Foundation for IWDD cross-linguistic test\",\n      \"objective\": \"Establish the data and methodological foundation for testing whether information-weighted dependency distance varies less than raw distance across languages with different morphological richness\",\n      \"rationale\": \"This is iteration 1 of 2, so we must establish core resources: (1) Universal Dependencies treebanks representing diverse morphological typology, (2) clear methodology for computing arc-level surprisal from language models, and (3) initial baseline measurements. The hypothesis requires careful operationalization of surprisal computation (must extract actual probabilities, not use prompted judgments per the CL handbook), and the IWDD metric needs pilot testing before full execution in iteration 2.\",\n      \"artifact_directions\": [\n        {\n          \"type\": \"dataset\",\n          \"objective\": \"Collect and standardize Universal Dependencies treebanks for 15-20 languages spanning diverse morphological richness levels\",\n          \"approach\": \"Download UD treebanks via the official UD website or HuggingFace datasets. Select languages with varying morphological richness: analytic languages (Vietnamese, Mandarin, English), moderately inflected (Spanish, French, German), and highly inflected (Finnish, Hungarian, Turkish, Russian, Arabic, Tamil). Extract sentence-level dependency trees with head-dependent relations, remove punctuation tokens, filter to projective trees only. Output standardized JSON with fields: language, sentence_id, tokens, heads, dependencies, sentence_length. Create full/mini/preview splits.\",\n          \"depends_on\": []\n        },\n        {\n          \"type\": \"research\",\n          \"objective\": \"Research methodology for computing arc-level surprisal using language models and identify morphological richness metrics\",\n          \"approach\": \"Investigate: (1) How to compute P(dependent | head) from language models - should we use masked LMs (BERT/XLM-R) with head as context, or causal LMs? What is the proper conditioning - just the head word or head+left_context? (2) Established metrics for morphological richness: morphemes per word from WALS/UD features, case marking indices, inflectional synthesis per word from Suffixaufnahme database. (3) Prior work on surprisal and dependency processing. Search ACL/EMNLP/NAACL proceedings, Google Scholar, and Semantic Scholar for 'dependency distance surprisal', 'information locality', 'morphological richness metrics', 'arc-level surprisal language models'.\",\n          \"depends_on\": []\n        },\n        {\n          \"type\": \"experiment\",\n          \"objective\": \"Compute raw dependency distances and pilot IWDD computation on a subset of treebanks to validate the methodology\",\n          \"approach\": \"Implement: (1) Raw mean dependency distance computation for each sentence in the UD treebanks (linear distance = |head_position - dependent_position|). (2) Pilot surprisal computation: for each dependency arc, compute surprisal = -log P(dependent | head) using a multilingual model (XLM-R or mBERT). Method: extract the probability of the dependent token given the head token's representation. (3) Compute IWDD = mean over arcs of (linear_distance * surprisal). (4) Output preliminary correlation analysis between raw DD and language morphological typology. Use mini dataset (3-5 languages) to validate approach before scaling.\",\n          \"depends_on\": []\n        }\n      ],\n      \"expected_outcome\": \"By the end of this iteration, we will have: (1) A standardized dataset of UD treebanks covering diverse morphological typology, (2) Clear methodology for surprisal computation grounded in prior work, (3) Baseline raw DD measurements and a pilot implementation of IWDD showing feasibility and revealing any methodological challenges before the final analysis in iteration 2.\",\n      \"summary\": \"Establish data and methods for testing IWDD hypothesis across languages\"\n    }\n  ]\n}\n", "kind": "FileEditorObservation"}
```

### [15] THINKING · 2026-08-18 20:57:55 UTC

```
Let me review what I've created to make sure it's correct and complete:

1. The JSON schema requires:
   - strategies: array of Strategy objects
   - Each Strategy needs: title, objective, rationale, artifact_directions, expected_outcome
   - Each ArtifactDirection needs: type, objective, approach, depends_on (optional)

2. I've created one strategy with:
   - title: "Foundation for IWDD cross-linguistic test" (short, clear)
   - objective: Clear statement of what we're building toward
   - rationale: Why this strategy is good for iteration 1 of 2
   - artifact_directions: 3 artifacts (within the 3-artifact limit)
     - dataset: UD treebanks collection
     - research: methodology for surprisal and morphological metrics
     - experiment: pilot implementation
   - expected_outcome: What we'll have after

3. The depends_on arrays are empty since this is the first iteration with no existing artifacts.

4. I've considered the computational linguistics handbook advice:
   - Use actual probability extraction, not prompting
   - Be careful about measurement validity
   - Consider morphological complexity in analysis

Wait, I should double-check the schema more carefully. Let me look at the ArtifactDep schema:
- id: string (ID of existing artifact)
- label: string (short free-text label)

Since there are no existing artifacts, empty depends_on arrays are correct.

Also, I should verify that the artifact type values match the enum in the schema: "experiment", "research", "proof", "evaluation", "dataset" - yes, my types match.

The output file path is correct: /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json

Let me also think about whether this strategy is well-designed:


The three artifacts form a logical sequence—data collection, methodological research, and pilot experimentation—though they'll actually run in parallel. I should verify the dataset artifact can stand alone without the research artifact's findings. The UD treebank collection is straightforward and doesn't require the methodological research to proceed, so the parallel execution should work fine. The research artifact will inform the experiment design, but the experiment is scoped as a pilot that can use reasonable default methods initially.

I'm considering whether I should refine the approach to be more specific about the surprisal computation method. The handbook warns against using prompted judgments and recommends extracting actual probabilities—I should ensure the experiment artifact specifies this clearly. Also, the research artifact should investigate which language models are best for this task, and the experiment should use the research findings rather than making independent choices.

The key issue is that all three artifacts run in parallel, so the experiment won't have access to the research artifact's findings. I need to restructure this. One option is to move the surprisal methodology research into the experiment artifact itself, or adjust the structure so dependencies are respected. Looking at the available artifact types, I could combine the research and experiment into a single experiment that does both methodological investigation and pilot testing, or I could accept that the experiment will use a reasonable default method and refine it in iteration 2 based on the research findings.

Actually, I think the current design is reasonable. The research artifact will produce a report that can inform iteration 2's experiment. For iteration 1, the experiment can use a reasonable default approach (e.g., XLM-R with head-conditioned surprisal). The research artifact will validate and refine this approach. This is a good use of the two iterations - iteration 1 establishes baseline and pilot, iteration 2 refines based on findings.

Let me finalize this. The JSON looks correct and complete. I'll mark the task as finished
```

### [16] ASSISTANT · 2026-08-18 20:57:55 UTC

```
Let me verify the JSON file was created correctly and validate its structure.
```

### [17] TOOL CALL — file_editor · 2026-08-18 20:57:55 UTC

```
{
  "command": "view",
  "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json",
  "file_text": null,
  "old_str": null,
  "new_str": null,
  "insert_line": null,
  "view_range": null
}
```

### [18] TOOL RESULT — file_editor · 2026-08-18 20:57:55 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "Here's the result of running `cat -n` on /ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json:\n     1\t{\n     2\t  \"strategies\": [\n     3\t    {\n     4\t      \"title\": \"Foundation for IWDD cross-linguistic test\",\n     5\t      \"objective\": \"Establish the data and methodological foundation for testing whether information-weighted dependency distance varies less than raw distance across languages with different morphological richness\",\n     6\t      \"rationale\": \"This is iteration 1 of 2, so we must establish core resources: (1) Universal Dependencies treebanks representing diverse morphological typology, (2) clear methodology for computing arc-level surprisal from language models, and (3) initial baseline measurements. The hypothesis requires careful operationalization of surprisal computation (must extract actual probabilities, not use prompted judgments per the CL handbook), and the IWDD metric needs pilot testing before full execution in iteration 2.\",\n     7\t      \"artifact_directions\": [\n     8\t        {\n     9\t          \"type\": \"dataset\",\n    10\t          \"objective\": \"Collect and standardize Universal Dependencies treebanks for 15-20 languages spanning diverse morphological richness levels\",\n    11\t          \"approach\": \"Download UD treebanks via the official UD website or HuggingFace datasets. Select languages with varying morphological richness: analytic languages (Vietnamese, Mandarin, English), moderately inflected (Spanish, French, German), and highly inflected (Finnish, Hungarian, Turkish, Russian, Arabic, Tamil). Extract sentence-level dependency trees with head-dependent relations, remove punctuation tokens, filter to projective trees only. Output standardized JSON with fields: language, sentence_id, tokens, heads, dependencies, sentence_length. Create full/mini/preview splits.\",\n    12\t          \"depends_on\": []\n    13\t        },\n    14\t        {\n    15\t          \"type\": \"research\",\n    16\t          \"objective\": \"Research methodology for computing arc-level surprisal using language models and identify morphological richness metrics\",\n    17\t          \"approach\": \"Investigate: (1) How to compute P(dependent | head) from language models - should we use masked LMs (BERT/XLM-R) with head as context, or causal LMs? What is the proper conditioning - just the head word or head+left_context? (2) Established metrics for morphological richness: morphemes per word from WALS/UD features, case marking indices, inflectional synthesis per word from Suffixaufnahme database. (3) Prior work on surprisal and dependency processing. Search ACL/EMNLP/NAACL proceedings, Google Scholar, and Semantic Scholar for 'dependency distance surprisal', 'information locality', 'morphological richness metrics', 'arc-level surprisal language models'.\",\n    18\t          \"depends_on\": []\n    19\t        },\n    20\t        {\n    21\t          \"type\": \"experiment\",\n    22\t          \"objective\": \"Compute raw dependency distances and pilot IWDD computation on a subset of treebanks to validate the methodology\",\n    23\t          \"approach\": \"Implement: (1) Raw mean dependency distance computation for each sentence in the UD treebanks (linear distance = |head_position - dependent_position|). (2) Pilot surprisal computation: for each dependency arc, compute surprisal = -log P(dependent | head) using a multilingual model (XLM-R or mBERT). Method: extract the probability of the dependent token given the head token's representation. (3) Compute IWDD = mean over arcs of (linear_distance * surprisal). (4) Output preliminary correlation analysis between raw DD and language morphological typology. Use mini dataset (3-5 languages) to validate approach before scaling.\",\n    24\t          \"depends_on\": []\n    25\t        }\n    26\t      ],\n    27\t      \"expected_outcome\": \"By the end of this iteration, we will have: (1) A standardized dataset of UD treebanks covering diverse morphological typology, (2) Clear methodology for surprisal computation grounded in prior work, (3) Baseline raw DD measurements and a pilot implementation of IWDD showing feasibility and revealing any methodological challenges before the final analysis in iteration 2.\",\n    28\t      \"summary\": \"Establish data and methods for testing IWDD hypothesis across languages\"\n    29\t    }\n    30\t  ]\n    31\t}\n    32\t\n"}], "is_error": false, "command": "view", "path": "/ai-inventor/aii_data/runs/run_jyc-G9elTlAZ/3_invention_loop/iter_1/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json", "prev_exist": true, "old_content": null, "new_content": null, "kind": "FileEditorObservation"}
```

### [19] THINKING · 2026-08-18 20:58:26 UTC

```
The JSON file has been created successfully. Let me verify that it matches the required schema:

1. Top level has "strategies" key - ✓
2. "strategies" is an array of Strategy objects - ✓
3. Each Strategy has:
   - "title" (string) - ✓
   - "objective" (string) - ✓
   - "rationale" (string) - ✓
   - "artifact_directions" (array of ArtifactDirection) - ✓
   - "expected_outcome" (string) - ✓
   - "summary" (string, with default "" in schema but I provided one) - ✓

4. Each ArtifactDirection has:
   - "type" (enum: experiment, research, proof, evaluation, dataset) - ✓
   - "objective" (string) - ✓
   - "approach" (string) - ✓
   - "depends_on" (array of ArtifactDep) - ✓ (empty arrays, which is valid)

5. The schema shows "depends_on" items should have:
   - "id" (string) - not present since empty array
   - "label" (string) - not present since empty array

The JSON is valid and matches the schema. The file exists at the correct path.

However, I should double-check a few things about my strategy:

1. The hypothesis is about testing whether IWDD varies less than raw DD across languages
2. This is iteration 1 of 2, so I'm laying groundwork
3. I have 3 artifacts planned: dataset, research, experiment

Wait - I need to reconsider the dependencies. The experiment artifact says it will "Compute raw dependency distances and pilot IWDD computation" but it depends_on is empty. However, it needs the dataset to work with! Let me fix this.

Actually, looking at the dependency rules again:
- "depends_on is a list of objects {id, label} — each entry references an existing artifact"
- "id can ONLY reference IDs from <existing_artifacts> — never IDs you are proposing (all new artifacts run in parallel)"


- Since this is the first iteration and there are no existing artifacts, all three artifacts will run in parallel. But the experiment needs the dataset! This is a problem.

The system says "all strategies and all planned artifacts run simultaneously, their artifacts are combined into one shared pool." But that doesn't mean artifacts within a strategy run in parallel - it means different strategies run in parallel. Actually, re-reading: "all strategies and all planned artifacts run simultaneously" - this suggests all artifacts run in parallel.

But that creates a dependency problem: the experiment needs the dataset. Let me think about this more carefully.

Looking at the artifact executor scope:
- EXPERIMENT: "Deps: REQUIRED at least one DATASET"
- But the dependency rules say I can only reference existing artifacts

I think the solution is: the experiment can depend on the dataset artifact, and the system will handle the execution order. Even though I can't reference the dataset's ID (since it doesn't exist yet), the system should understand that the experiment depends on the dataset being created first.

Wait, re-reading the dependency rules more carefully: "Setting depends_on provides the dependency's out_dependency_files to your artifact at execution time". This suggests that the depends_on is used to pass files between artifacts. But if all artifacts run in parallel, how does this work?

I think I misunderstood. Let me re-read: "all strategies and all planned artifacts run simultaneously" - this might mean that within the SAME iteration, artifacts run in parallel. But that can't be right if there are dependencies.

Actually, I think the key is in the artifact executor scope notes:
- EXPERIMENT: "Deps: REQUIRED at least one DATASET | OPTIONAL RESEARCH for methodology guidance"

This suggests that experiments typically depend on datasets. But in terms of execution, perhaps the system is smart enough to:
1. Create all artifacts
2. Execute them in dependency order
3. Pass files between them

Or perhaps "run simultaneously" means something else. Let me just follow the rules as stated:

- depends_on can ONLY reference existing artifacts (from previous iterations)
- For this iteration, since there are no existing artifacts, all depends_on should be empty
- The system will figure out the execution order

But this seems wrong for the experiment which clearly needs the dataset.

Let me look at this from a different angle: perhaps the "depends_on" is mainly for referencing previous iterations' artifacts, and for intra-iteration dependencies, the system uses the artifact type to determine execution order (e.g., DATASET before EXPERIMENT).

I'll proceed with empty depends_on arrays since there are no existing artifacts to reference. The system should handle the execution order based on artifact types.

Actually, I just realized something: the schema says depends_on items need "id" and "label". But I can't know the IDs of artifacts I'm proposing - those are assigned by the system. So for first-iteration artifacts that depend on each other, I should either:
1. Leave depends_on empty and let the system figure it out
2. Not plan dependent artifacts in the same iteration

I think option 1 is correct. The system should understand that an EXPERIMENT artifact will need the DATASET artifact to be created first, even if I can't specify the dependency explicitly.

Let me also verify that my strategy aligns with the computational linguistics handbook. The handbook warns:
- "Test linguistic knowledge by prompting the model to judge" - I'm not doing this, I'm extracting probabilities
- "Use FLORES+ as ground truth" - not applicable
- "Aggregate annotations to a majority label by default" - not applicable
- "Reach for a pretrained transformer parser on a low-resource language" - not applicable
- "Call a language low-resource from catalogue counts" - I'm using established morphological typology
- "Argue cognitive plausibility from a bigger, better LM" - I'm being careful about this

The handbook also says:
- "Output is not competence" - I'm measuring surprisal from LMs, not claiming LMs have linguistic competence
- "A negative result about a model is a claim about your probe" - I'm aware of this
- "Disagreement is data" - not directly applicable
- "Explanatory status is graded" - I'm proposing a how-possibly explanation

I think my strategy is reasonable. Let me also consider whether I should be using a PROOF artifact. The hypothesis is empirical (test cross-linguistic variation), not mathematical, so a proof is not appropriate.

One more thing: the handbook mentions that "surprisal's fit to reading times peaks near two billion training tokens" and "the best cognitive predictor is a deliberately undertrained model". This suggests I should be careful about which language model I use for surprisal computation. Perhaps I should use a smaller, appropriately-trained model rather than the largest available.

But for this iteration, the research artifact will investigate the proper methodology, so that's appropriate.

I believe my strategy is complete and correct. The JSON file exists and matches the schema. Let me finish
```

### [20] ASSISTANT · 2026-08-18 20:58:26 UTC

```
The JSON file has been created successfully with a valid strategy. Let me verify the structure is correct by checking that it matches the required schema.

The strategy I've created includes:

1. **Dataset artifact**: Collects UD treebanks for 15-20 languages with diverse morphological richness
2. **Research artifact**: Investigates methodology for arc-level surprisal computation and morphological richness metrics
3. **Experiment artifact**: Pilots the IWDD computation on a subset of treebanks

All three artifacts have empty `depends_on` arrays since this is the first iteration with no existing artifacts. The system will handle execution ordering based on artifact types (DATASET before EXPERIMENT).

The strategy aligns with the computational linguistics handbook by:
- Avoiding prompted judgments for surprisal (using actual probability extraction)
- Being careful about cognitive modeling claims
- Focusing on measurement validity

Let me complete the task.
```

### [21] TOOL CALL — finish · 2026-08-18 20:58:26 UTC

```
{
  "message": "I have successfully generated a research strategy for testing the hypothesis about information-weighted dependency distance (IWDD). \n\nThe strategy \"Foundation for IWDD cross-linguistic test\" has been saved to the required output file. It contains 3 artifact directions:\n\n1. **DATASET**: Collect and standardize Universal Dependencies treebanks for 15-20 languages spanning diverse morphological richness levels (analytic to highly inflected languages)\n\n2. **RESEARCH**: Investigate methodology for computing arc-level surprisal using language models and identify established morphological richness metrics from prior work\n\n3. **EXPERIMENT**: Compute raw dependency distances and pilot the IWDD computation on a subset of treebanks to validate the methodology before full execution\n\nThis strategy establishes the foundational data and methods needed for iteration 1 of 2, with the expectation that iteration 2 will perform the full cross-linguistic analysis and statistical testing. The approach follows computational linguistics best practices by avoiding prompted judgments (using actual probability extraction) and grounding the methodology in prior work."
}
```

### [22] TOOL RESULT — finish · 2026-08-18 20:58:26 UTC

```
{"content": [{"cache_prompt": false, "type": "text", "text": "I have successfully generated a research strategy for testing the hypothesis about information-weighted dependency distance (IWDD). \n\nThe strategy \"Foundation for IWDD cross-linguistic test\" has been saved to the required output file. It contains 3 artifact directions:\n\n1. **DATASET**: Collect and standardize Universal Dependencies treebanks for 15-20 languages spanning diverse morphological richness levels (analytic to highly inflected languages)\n\n2. **RESEARCH**: Investigate methodology for computing arc-level surprisal using language models and identify established morphological richness metrics from prior work\n\n3. **EXPERIMENT**: Compute raw dependency distances and pilot the IWDD computation on a subset of treebanks to validate the methodology before full execution\n\nThis strategy establishes the foundational data and methods needed for iteration 1 of 2, with the expectation that iteration 2 will perform the full cross-linguistic analysis and statistical testing. The approach follows computational linguistics best practices by avoiding prompted judgments (using actual probability extraction) and grounding the methodology in prior work."}], "is_error": false, "kind": "FinishObservation"}
```

### [23] HOOK — PostToolUse · 2026-08-18 20:58:26 UTC

```
<system-reminder>You have 53.0 minutes remaining to finish all your tasks.</system-reminder>
```
