# AI-rate Signal Vocabulary

Use these signals to keep evaluation and reduction self-consistent. They are evidence for the assistant's judgment, not automatic indicators of probability.

## Risk Signals

- Template phrase: `首先...其次...最后`, `综上所述`, `由此可见`, `值得注意的是`, `不可否认`,
  `毋庸置疑`, `显而易见`, `众所周知`, `不言而喻`.
- Contribution-list style: `主要研究工作如下`, `本文提出...实验结果表明`, or several claims with
  the same sentence structure.
- Uniform rhythm: many sentences with similar lengths and a polished, frictionless cadence.
- Dense connectors: frequent `因此`, `然而`, `同时`, `此外`, `另外`, `进一步`, `具体而言`, `一方面`,
  `另一方面`.
- Generic value claims: broad claims about important significance, broad prospects, theoretical and
  practical value, reliable/intelligent systems, or a series of challenges without local detail.
- Generic closure: a paragraph ending with broad praise or a one-size-fits-all conclusion.
- Missing boundary: no limitation, condition, method choice, data source, or local research context.
- Trend openers and closers: `随着…的快速发展`, `在…背景下`, `总而言之`, `总的来说`, `值得一提的是`, `需要指出的是`.
- Enumerations: `一是…二是…三是`, `不仅…更是…`.
- Buzzwords: `赋能`, `助力`, `深度融合`, `全方位`, `多维度`, `新范式`, `至关重要`, `发挥着重要作用`,
  `提供了有力支撑`, `奠定了坚实基础`, `日益凸显`.
- Stacked dashes: two or more `——` (or English em dashes `—`) used to connect clauses in one passage.
- Reframing contrast: `不是…而是…`, `并非…而是…` used to dramatise an ordinary point.
- Role and closing formulas: `扮演着…角色`, `为…提供了新的思路/视角/参考`, `具有一定的参考价值`,
  `从…到…再到…` staged ranges.
- Policy-report jargon in a paper: `抓手`, `提质增效`, `降本增效`, `全链条`, `多措并举`.
- Repeated sentence openers (句首重复): three or more sentences in one passage, with at least 40% of
  them starting with the same word, e.g. `本文…本文…本文…`.
- Unquantified effect claims (效果表述缺少数据): `显著提升`, `有效降低`, `大幅改善` in a sentence
  that contains no number.
- Rhetorical question answered immediately (设问自答): `为什么…？这是因为…`, `…？答案是：…`. A list of
  research questions (`本文拟回答以下问题：…？…？`) does not count.
- Colon reveal (冒号揭示句): `关键在于：`, `核心是：`, `问题在于：`.
- Inflated sentence ending (意义拔高尾句): `，充分彰显了…的重要性`, `，体现了…的价值`.
- Deep-logic buzzwords (泛化套话:深层逻辑流行语): `底层逻辑`, `深层逻辑`, `核心要义`, `归根结底`,
  `究其本质`, `本质上，`.
- No specifics (缺少具体信息): a methods, results, or discussion passage of 200+ characters with no
  digit, citation, method/model name, formula, or quotation. Procedures containing parameters and
  symbol lists are exempt (see Context Notes).
- Generic background framing（背景铺垫模板）: `在当今……快速发展的背景下`, `随着……不断深入`, `近年来，……受到了广泛关注`, `……已成为当前研究的重要议题`.
- Generic importance framing（重要性强调模板）: `……的重要性日益凸显`, `具有不可忽视的意义`, `对于……具有重要的理论和现实意义`, `为……提供了重要依据`.
- Formulaic explanation（解释模板）: `具体而言`, `换言之`, `从本质上看`, `深入分析可以发现`, `这主要体现在以下几个方面`.
- Formulaic causal progression（因果推进模板）: `这主要是由于……`, `进而导致……`, `从而使得……`, `由此可以看出……`, `这也进一步说明……`.
- Generic research-result framing（研究结果模板）: `研究结果表明`, `研究发现`, `这一结果充分说明`, `这进一步揭示了`, `研究结果为……提供了新的视角`.
- Generic future-outlook framing（未来展望模板）: `未来仍有广阔的研究空间`, `未来可以进一步探索`, `有必要开展更加深入的研究`, `为后续研究提供参考`.
- Formulaic definition framing（定义模板）: `所谓……，是指……`, `……的核心内涵在于……`, `从广义上讲……`, `可以将……理解为……`.
- Inflated transition framing（过度衔接模板）: `在此基础上进一步`, `从这一角度出发`, `值得进一步思考的是`, `更为重要的是`, `由此引申出……`.


## English Risk Signals

- Template phrases: `In conclusion`, `In summary`, `It is worth noting that`, `It is important to note`,
  `not only … but also`, `Firstly … Secondly … Finally`, `In today's rapidly evolving …`.
- Dense connectors: `moreover`, `furthermore`, `additionally`, `however`, `therefore`, `consequently`,
  `notably`, `overall`.
- LLM-flavoured vocabulary: `delve`, `tapestry`, `pivotal`, `underscore`, `showcase`, `intricate`,
  `multifaceted`, `realm`, `seamless`, `cutting-edge`, `paving the way`, `shed light on`,
  `plays a crucial role`, `significant implications`.
- Contribution lists: `Our main contributions are …`.
- Reframing: `It's not just X, it's Y`; scene-setting: `In the realm/landscape of …`;
  `serves as a testament/cornerstone`; `highlights the importance of`.
- Additional LLM-flavoured vocabulary: `foster`, `leverage`, `holistic`, `nuanced`, `meticulous`,
  `interplay`, `a myriad of`, `plethora`, `bolster`, `elucidate`, `unveil`, `harness`.
- Unquantified effect claims: `significantly improves`, `substantially reduces` with no number in the
  sentence.
- Rhetorical Q&A: `…? The answer is …`, `…? Simply put, …`.
- Colon reveal: `The key insight is simple:`, `The real lesson here is:`.
- Participial significance tail: `, highlighting the need for …`, `, underscoring how …`,
  `, showcasing its …` (`, suggesting that …` when reporting a result does not count).
- Negated escalation: `does not merely memorize; it generalizes` (`not just X, but also Y` does
  not count).
- Evaluative sentence openers: two or more sentences in one passage starting with `Crucially,`,
  `Importantly,`, `Notably,`, `Ultimately,`, or `Fundamentally,`.
- Generic background framing: `In recent years, increasing attention has been paid to...`, `With the rapid development of...`, `Against this backdrop,...`, `X has emerged as an increasingly important topic in...`.
- Generic importance framing: `X plays an increasingly important role in...`, `The importance of X cannot be overstated`, `X is of particular significance for...`, `This is of considerable importance to...`.
- Formulaic explanation: `More specifically,...`, `In other words,...`, `At its core,...`, `A closer examination reveals that...`, `This can be understood in terms of...`.
- Formulaic causal progression: `This is primarily due to...`, `This in turn leads to...`, `As a result, this enables...`, `This further suggests that...`.
- Generic research-result framing: `The findings of this study demonstrate that...`, `The results provide valuable insights into...`, `These findings contribute to a better understanding of...`, `This study sheds further light on...`.
- Generic future-outlook framing: `Future research should further investigate...`, `There remains considerable scope for further research`, `Further studies are needed to explore...`, `This provides a foundation for future work on...`.
- Formulaic definition framing: `X can be defined as...`, `X refers to the process by which...`, `At its core, X involves...`, `The concept of X encompasses...`.
- Inflated transition framing: `Building on these findings,...`, `From this perspective,...`, `More importantly,...`, `It is therefore worth considering...`, `This leads to a broader consideration of...`.

Each English signal is weak evidence on its own; many of these words and structures are legitimate in technical prose.

## Additional Discourse and Structural Risk Signals

These signals capture recurring discourse-level and structural tendencies that may occur in LLM-generated academic writing. They are contextual indicators, not authorship tests. Evaluate their function and distribution rather than counting isolated occurrences.

### Chinese Discourse and Argumentation Signals

- **空泛论断与具体内容脱节 (Generic Claim–Specificity Gap):** A passage repeatedly makes claims about importance, effectiveness, innovation, significance, or contribution without explaining the specific mechanism, conditions, evidence, or scope. Examples include `具有重要意义`, `取得了显著成效`, `具有广阔的应用前景`, and `为相关研究提供了新的思路`. Count this only when the surrounding passage also lacks meaningful elaboration.
- **论点—证据脱节 (Claim–Evidence Disconnect):** A paragraph introduces a claim, then provides background information or loosely related examples without showing how they support the claim. The issue is the missing reasoning link, not simply the absence of citations.
- **论证闭环过于简单 (Oversimplified Argument Closure):** A complex research question is reduced to a predictable sequence of general claim, supporting statement, and broad conclusion, without addressing competing explanations, boundary conditions, or unresolved questions where these are relevant.
- **反方观点形式化 (Token Counterargument):** A passage briefly mentions possible limitations or opposing views, then dismisses them with generic language such as `尽管存在一定挑战`, `然而总体而言`, or `但这并不影响其重要性`, without examining the actual objection.
- **例证套路化 (Formulaic Exemplification):** Examples are repeatedly introduced through the same pattern, such as `例如……`, `具体而言……`, `以……为例`, followed by a generic explanation that merely restates the original claim. Evaluate whether examples provide new information and are interpreted in relation to the argument.
- **例证与研究对象脱节 (Detached Examples):** A passage uses familiar or widely applicable examples that do not establish a meaningful connection to the paper's dataset, research object, case, experiment, or theoretical framework.
- **立场表达扁平化 (Flattened Authorial Stance):** The text repeatedly presents all claims with the same degree of certainty, without distinguishing established findings, plausible interpretations, hypotheses, limitations, and unresolved questions.
- **限定语机械堆叠 (Mechanical Hedging):** Repeated use of expressions such as `可能`, `一定程度上`, `在某种意义上`, `或许`, and `potentially`, without specifying what uncertainty exists or what conditions qualify the claim. Hedging itself is normal academic practice; the signal concerns repetitive, uninformative hedging.
- **评价性结论缺少判断依据 (Unsupported Evaluation):** Words such as `优越`, `有效`, `先进`, `合理`, `显著`, or `突出` appear repeatedly without an explicit comparison criterion, measurement, or explanation.
- **段落功能重复 (Repeated Paragraph Function):** Several adjacent paragraphs perform essentially the same rhetorical function, such as repeatedly introducing background, restating the research gap, or summarising the same contribution using different wording.
- **段落结尾模式化 (Formulaic Paragraph Closure):** Multiple paragraphs end with broad statements about significance, value, importance, or future prospects instead of developing the next step of the argument.
- **概念替换式扩写 (Conceptual Synonym Expansion):** The same concept is repeatedly renamed using near-synonyms or abstract paraphrases, creating an appearance of development without adding distinctions or information.
- **抽象名词密集但缺少行动主体 (Abstract Noun Accumulation):** A passage contains many abstract nouns such as `发展`, `建设`, `提升`, `优化`, `推动`, `实现`, and `促进`, but does not identify who performs the action, what is changed, or how it happens.
- **研究过程被概括性语言替代 (Process Abstraction):** Descriptions of methods or analytical procedures rely on phrases such as `进行深入分析`, `开展系统研究`, `构建完善体系`, or `进行综合评价`, without identifying the actual procedure, variables, criteria, or analytical steps.
- **修辞模板重复(Repeated rhetorical templates):** Multiple sentences use different vocabulary but repeatedly perform the same rhetorical function, such as introducing importance, asserting significance, presenting implications, or announcing contributions. Do not count this when the repeated function is required by the section or genre.
### English Discourse and Argumentation Signals

- **Generic Claim–Specificity Gap:** Repeated claims about importance, effectiveness, novelty, contribution, or broad implications without paper-specific mechanisms, conditions, evidence, or scope. Examples include `This is of great significance`, `offers valuable insights`, and `has far-reaching implications`.
- **Claim–Evidence Disconnect:** Evidence is presented near a claim but its relevance is not explained. The paragraph relies on adjacency rather than an explicit reasoning relationship.
- **Formulaic Counterargument:** A competing position is briefly acknowledged using phrases such as `Although there are some limitations` or `Despite these challenges`, then dismissed without substantive examination.
- **Formulaic Exemplification:** Examples repeatedly follow a small number of predictable patterns, such as `For example`, `For instance`, or `Specifically`, but contribute little beyond restating the general claim.
- **Detached Examples:** Examples are broadly applicable and are not meaningfully connected to the paper's actual data, cases, research setting, or theoretical framework.
- **Flattened Authorial Stance:** Claims, interpretations, hypotheses, and established findings are expressed with nearly identical levels of certainty, without meaningful distinctions in epistemic commitment.
- **Mechanical Hedging:** Repeated use of `may`, `might`, `could`, `potentially`, `to some extent`, or `in certain contexts` without specifying the source or scope of uncertainty.
- **Unsupported Evaluation:** Evaluative terms such as `superior`, `effective`, `robust`, `advanced`, `significant`, or `promising` appear without an explicit comparison, measurement, or justification.
- **Repeated Paragraph Function:** Adjacent paragraphs repeatedly perform the same rhetorical task, such as introducing background, restating a gap, or summarising contributions, without advancing the argument.
- **Formulaic Paragraph Closure:** Multiple paragraphs end with generic claims about significance, implications, or future prospects rather than establishing a specific transition or inference.
- **Conceptual Synonym Expansion:** Near-synonymous expressions are repeatedly substituted for the same concept, creating lexical variation without adding conceptual distinctions.
- **Abstract Noun Accumulation:** Dense nominalisations and abstract nouns obscure the actual actors, actions, variables, or processes being discussed.
- **Methodological Abstraction:** Descriptions rely on expressions such as `conduct a comprehensive analysis`, `provide valuable insights`, or `adopt a systematic approach` without identifying the actual procedure, analytical choices, or criteria.
- **Repeated rhetorical templates:** Multiple sentences use different vocabulary but repeatedly perform the same rhetorical function, such as introducing importance, asserting significance, presenting implications, or announcing contributions. Do not count this when the repeated function is required by the section or genre.
### Syntactic and Stylistic Homogeneity

- **Repeated Syntactic Templates:** Multiple consecutive sentences use the same grammatical construction, even when their vocabulary differs. For example, repeated subject–verb–object structures or repeated introductory clauses.
- **Low Structural Variation:** A long passage exhibits unusually uniform sentence construction, clause organisation, and syntactic complexity. Do not infer this from sentence length alone.
- **Limited Subordination in Complex Argumentation:** A passage discussing multiple conditions, qualifications, or causal relationships expresses nearly all ideas through simple, independent sentence structures, without appropriately representing their logical relationships.
- **Synonym Substitution Without Structural Development:** Several sentences preserve almost identical syntactic frames while replacing key nouns, adjectives, or verbs with synonyms.
- **Uniform Information Density:** Every sentence appears to contain a similar amount of explanation and abstraction, with little variation between central claims, supporting detail, qualifications, and transitions.
- **Mechanical Parallelism:** Repeated parallel sentence structures or balanced clauses create an overly regular rhetorical rhythm without serving a clear comparative or logical purpose.
- **Predictable Sentence Openings:** Repeated use of the same grammatical opening pattern, even when the exact opening words differ.
- **Over-regularised Paragraph Architecture:** Several paragraphs have nearly identical internal structures, such as a general opening claim, an explanation, an example, and a generic concluding sentence.

These signals must be assessed relative to genre, discipline, language proficiency, and section purpose. Technical descriptions, mathematical explanations, procedural writing, and structured abstracts may legitimately exhibit high syntactic regularity.

### Interactional and Rhetorical Signals

- **Insufficient Engagement With Alternative Positions:** An argumentative passage presents one position without meaningfully considering relevant alternative explanations, competing interpretations, or objections where these are expected.
- **Weak Counterargument Development:** A counterargument is mentioned but not examined, qualified, or answered with evidence or reasoning.
- **Impersonal Exposition Without Analytical Position:** A passage reports information in a consistently neutral tone but rarely explains why the evidence matters, how it relates to the research question, or what interpretation the author supports.
- **Unclear Epistemic Position:** The reader cannot distinguish whether a statement is an established fact, a result from the present study, a claim from prior literature, or the author's interpretation.
- **Citation Substitution for Argument:** Citations are listed or accumulated without explaining how the cited studies agree, differ, support, or challenge the current argument.
- **Mechanical Reader Guidance:** Repeated textual signposting tells readers what the paper will discuss or has discussed, but does not contribute meaningful orientation or argument development.

The presence or absence of hedges, boosters, attitude markers, self-mentions, or reader-engagement expressions is not independently suspicious. Their rhetorical function and appropriateness must be considered.

### Cross-Chunk and Document-Level Signals

- **Cross-Chunk Repetition:** Similar claims or explanations recur in multiple chunks with only minor wording changes, without a clear reason such as a necessary chapter summary or recap.
- **Contribution Restatement:** The same contribution is repeatedly described in the abstract, introduction, literature review, discussion, and conclusion without adding new qualifications or evidence.
- **Research-Gap Recycling:** The same research gap is repeatedly restated across sections instead of being developed into specific research questions, methodological choices, and findings.
- **Terminology Drift Through Paraphrase:** A concept is repeatedly renamed across sections, potentially obscuring whether the terms refer to the same construct or different concepts.
- **Section-Level Voice Discontinuity:** A substantial and unexplained change in vocabulary, sentence construction, terminology, or level of technical specificity occurs between sections. This is a consistency observation, not proof of mixed authorship.
- **Repeated Generic Context:** Broad background statements recur in multiple chapters without adding new literature, data, disciplinary context, or analytical relevance.
- **Conclusion Expansion Beyond Results:** The conclusion introduces broader claims, implications, or achievements that are not adequately supported by the results and discussion.

Cross-chunk signals require comparison of the relevant chunks. Do not infer document-level repetition from a single isolated passage.

## Interpretation Rules

- **Article-type awareness:** Interpret all risk signals in relation to the article's type, research design, disciplinary conventions, and section purpose. Different article types naturally exhibit different structures, evidence patterns, and rhetorical styles. Do not penalise features merely because they are common or necessary in a particular genre.
  - Literature reviews may naturally contain extensive citation, synthesis, comparison, and recurring discussion of prior studies.
  - Empirical research papers should be evaluated in relation to their research questions, methods, data, results, and interpretation.
  - Theoretical or conceptual papers may rely primarily on conceptual reasoning, definitions, and theoretical development rather than empirical metrics.
  - Methodological papers may legitimately contain repeated procedural descriptions, technical terminology, and structured explanations of methods.
  - Case studies may rely heavily on contextual description, case-specific evidence, and qualitative interpretation.
  - Other article types should be assessed according to their own research purposes and conventions.
- These signals are weak contextual evidence, not independent indicators of AI authorship.
- Do not count the same underlying issue multiple times merely because it matches several descriptions.
- Prefer identifying the underlying discourse problem over accumulating signal labels.
- Distinguish a genuine lack of reasoning from concise writing that appropriately omits unnecessary explanation.
- Distinguish legitimate disciplinary conventions from formulaic writing.
- Do not penalise a passage for having a clear structure, appropriate transitions, conventional academic vocabulary, or correct grammar.
- A signal should be raised only when the pattern is observable in the source text and relevant to its context.
- If the assessment depends on information outside the document, explicitly state that the relevant context is unavailable.
- Do not use these signals to claim that a specific passage was written by AI.

## Few Signals Is Not Evidence of Human Writing

The absence of familiar AI-associated expressions or structural patterns does not establish human authorship. Some models and writing workflows may produce fewer recognisable surface-level signals, while generic or insufficiently specific writing can occur without any obvious template phrases.

Evaluate whether the passage contains meaningful, paper-specific content, such as its research object, data, site, sample, parameters, methodological choices, observations, or limitations. Consider whether these details are relevant and meaningfully integrated into the argument rather than merely present.

A passage with few explicit risk signals may still warrant scrutiny if it remains generic, lacks substantive development, or could be applied to almost any study. Any resulting evaluation should be justified through observable characteristics of the passage, not through an invented signal or an assumption about its authorship.

Abbreviations such as `Fig.`, `Eq.`, `et al.`, `e.g.`, `i.e.`, `No.`, and `vs.` do not end a sentence. English sentence counts and rhythm measurements must therefore use actual sentence boundaries.

## Mitigating Signals

The following features may provide contextual evidence of research specificity, traceability, or substantive development. They do not establish human authorship, automatically reduce the assigned evaluation value, or cancel out risk signals.

- **Citation traceability:** Citation markers such as `[4]`, `[20-22]`, `[3, 5]`, author-year citations such as `(Smith et al., 2024)`, LaTeX `\cite{key}` / `\citep{..}`, and Pandoc `[@key]`. Consider whether citations are verifiable, relevant, and meaningfully integrated into the argument.
- **Concrete metrics:** Relevant measurements such as `%`, FLOPs, ms, Hz, kHz, dB, AUC, F1, MB, GB, mAP, mIoU, BLEU, PSNR, and SSIM. Consider whether the values are connected to the research question, method, or results.
- **Statistical details:** Information such as `p < 0.05`, `±`, `95% CI`, `n = 30`, standard deviations, and confidence intervals. Assess whether the statistics are relevant and consistently interpreted.
- **Named methods or models:** Specific methods, models, or technical frameworks such as CNN, LSTM, Transformer, ResNet-50, YOLOv8, Grad-CAM, XGBoost, and CQT. Consider whether they are used in a meaningful and verifiable research context. The mere presence of technical names is insufficient.
- **Experiment traces:** Identifiable datasets, comparison experiments, ablation studies, evaluation protocols, computational complexity, and documented failure cases. Consider whether these details are internally consistent and connected to the reported findings.
- **Research-specific details:** Details about the actual research object, sample, site, experimental conditions, parameters, analytical decisions, observations, or implementation constraints that are specific to the paper.
- **Explicit scope or limitations:** Methodological constraints, research boundaries, assumptions, selected method boundaries, and authorial trade-offs. Consider whether they are specific to the study and appropriately discussed.

Evaluate these features in relation to the article type, research design, and available document context. Their presence alone is not evidence of human authorship, and their absence should not automatically be treated as evidence of AI-generated writing.
## Context Notes

`traceFeatures.contextNotes` explain wording that is formulaic because the genre or document structure requires it.
They are not mitigating signals and never change an evaluation value by themselves; they tell the judge not to
count the matching pattern as evidence.

| Note | When it is set | Consequence |
| --- | --- | --- |
| `论文结构说明` | Three or more chapter references (第一章…, Chapter 2…) in one passage | A thesis roadmap; the uniform-rhythm signal is not raised |
| `步骤描述` | Sequence words (首先/其次/最后, first/then/finally, 第N步) appear in steps that contain numbers, units, or method names | A procedure; the sequence words are not counted as template connectors |
| `符号说明` | Three or more definitions such as `x 表示…`, `W 为…`, `σ denotes…` | Symbol lists are uniform by nature; the uniform-rhythm signal is not raised |
| `引文占比高` | At least 40% of the passage is inside quotation marks | Interview quotes or quoted sources; judge the author's own sentences rather than treating quoted wording as the author's writing |
| `本章小结` | The section title is 本章小结 / 小结 / Summary | A summary is expected to restate the chapter; this does not exempt generic value claims |

## Self-consistency Rule

Reduction should address the risk signals that caused high scores. A reduction that simply
makes prose more formal, smoother, and more balanced may fail because it can preserve or even
increase the AI-writing style signals.

## Document-level Checks

- Generation residue (生成痕迹残留): chatbot reply phrases (`以下是为您润色后的`, `希望以上内容对您有所帮助`,
  `Here is the revised version`, `As an AI language model`), citation markers pasted from an assistant
  (`oaicite`, `contentReference[…]`, `turn0search3`, `【4†source】`, `utm_source=chatgpt.com`), unfilled
  placeholders (`【此处插入…】`, `（此处需补充…）`, `[insert citation]`, `[citation needed]`) and, in Word or
  PDF sources only, Markdown left in the text (two `**bold**` spans in a paragraph, or a line starting `## `).
  Matches inside quoted source text are ignored. These findings are listed in the report but never change the evaluation rate.
- Target and revision order (`report --target`, `--chapter-target`): the gap between the reference rate and
  the target, chapters above the chapter target, and the chunks to revise first (largest flagged character
  count × value first), with the estimated rate after each revision. Estimates are based on this tool's
  evaluation values only.
- Judgment warnings (`judgmentWarnings`): consistency checks on the assistant's assigned values: `high_value_few_signals`
  (≥ 0.70 with no reason or fewer than two signals), `high_value_strong_evidence` (≥ 0.70, three or more
  mitigating signals and no risk signal), `flat_values` (80% or more of 10+ chunks share one value), and
  `verdict_value_mismatch` (`human` at ≥ 0.45 or `ai` below 0.45).

- Internal repetition (前后重复表述): near-identical sentences of similar length that appear twice in
  the same paper (shingle containment >= 0.8). Common causes include the abstract being copied into the
  conclusion and chapter summaries repeating the introduction. This compares the paper with itself only;
  it is not a similarity or plagiarism check against other sources.
- Chapter breakdown: suspicious character counts and weighted rates per chapter (with its top three
  subsections), ranked by contribution to the overall rate, so the user can identify which chapter to revise first.
- Re-check delta (`report --previous`): overall and per-chapter rates before and after, and how many
  flagged passages were resolved, remain, or are new. Unchanged chunks retain their earlier judgments;
  carried judgments must be distinguished from re-judged chunks when reporting the comparison.
- Before/after comparison (`compare`): signal counts, uniform-rhythm passages, citation markers, and
  text length before and after a revision. A revision that removes template phrases but adds uniform rhythm
  or drops citations is flagged.