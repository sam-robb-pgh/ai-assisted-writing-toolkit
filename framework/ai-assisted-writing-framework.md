**AI-Assisted Writing:**

**A Framework for Classification**

*Version 1.6 --- Working Draft*

*Note: Open this document in Microsoft Word or LibreOffice and select Update Table of Contents to populate page numbers in the TOC below.*

**Table of Contents**

Statement of Purpose1

First Principles1

    Definitions1

Why Atomic Operations?2

The Two-Dimensional Test2

    Verifiability in Practice2

The Atomic Operations3

    1. Score (Assistive)3

    2. Flag (Assistive)3

    3. Substitute (Assistive or Generative)4

    4. Reorder (Assistive or Generative)4

    5. Expand (Generative)5

Transcription: A Meta-Operation5

    Input Transcription5

    Output Transcription6

The Substitute Operation: The Three-Condition Test6

Scope and Purpose of This Framework7

Appendix A: Quick Reference8

Appendix B: Transcription Compliance Checklist9

Appendix C: Disclosure Templates10

Appendix D: Author Self-Audit Worksheet11

Appendix E: Frequently Asked Questions12

# Statement of Purpose

This framework exists to provide a clear, shared definition of "AI-Assisted Writing" --- one that authors, publishers, platforms, and communities can use consistently when discussing, declaring, or evaluating the role of AI in the creation of a written work.

This framework is intended to:

- **Provide authors with a clear good-faith standard** for avoiding generative AI use in their work, recognizing that complete verification is neither possible nor the goal.

- **Establish a shared vocabulary** so that declarations of "AI-Assisted" carry consistent meaning across publishers, platforms, and communities.

- **Define operations by what they do to text, not by what technology performs them** --- making the framework applicable regardless of whether the underlying tool is a spell checker, an LLM, or a human editor, and durable as those tools continue to evolve.

- **Serve as a starting point for an ongoing conversation** about human creative practice in an environment where AI tools are increasingly embedded in everyday software.

This framework is not a detection tool, an enforcement mechanism, or a legal or moral judgment. It is a good-faith standard of practice. It acknowledges that complete verification of AI involvement in any written work is not possible, and responds to that reality by establishing clear principles rather than absolute guarantees.

This framework complements, rather than competes with, publisher disclosure requirements by providing the precise classification language those policies currently lack.

*A note on language: this document uses terms such as "atomic operations," "rule-determinable," and "meta-operation" because precision matters for a classification framework. Readers who find this terminology unfamiliar are encouraged to read the FAQ in Appendix E first, which covers the most common use cases in plain language, before returning to the formal definitions.*

# First Principles

## Definitions

**LLM (Large Language Model):** For the purposes of this framework, "AI" and "LLM" are used interchangeably. An LLM is a computational system trained on large bodies of text, capable of processing and generating natural language.

**Human-Authored Source Material:** The baseline input for this framework. Any expression of authorial intent, regardless of medium, that can be rendered into a digital text representation for further processing. This includes, but is not limited to:

- Text-based digital representations (typed documents, emails, word processor files)

- Typed, printed, scanned, and OCR'd pages

- Handwritten, scanned, and OCR'd pages

- Handwriting on a tablet processed in real-time

- Audio narration processed into a digital text representation

The common thread across all these forms is not the medium but the authorial intent. In every case, a human being is making creative and linguistic decisions, and the technology is rendering those decisions into a workable digital form. The medium is incidental; the authorship is not.

**Assistive Operation:** An operation performed by an AI on human-authored source material that does not alter the authorial content, meaning, or creative decisions embodied in that material. The human remains the sole creative author of the work.

**Evaluative Operation:** A subset of assistive operations. An operation that examines the text and returns an observation, measurement, or identification of a deficiency, without making any change to the text itself.

**Generative Operation:** An operation performed by an AI that produces or arranges text through decisions not traceable to an explicit, author-specified rule or reference.¹ Generative operations introduce new authorial decisions into the work, regardless of the degree of human editing applied afterward.

¹ This framework makes no claim about LLM consciousness or intent; the test is the traceability of creative agency to an author-specified rule, not the internal mechanism of the model.

**Good-Faith Standard:** This framework governs intent and practice, not outcomes. An author operating in good faith is one who has taken all reasonable steps to constrain AI judgment, and has explicitly required that any ambiguity be returned to human control rather than resolved autonomously by the AI.

**Transcription:** A meta-operation that converts human-authored source material from one medium to another. Transcription is not itself an atomic operation; its classification as Assistive or Generative is determined entirely by which atomic operations were applied during the conversion process.

# Why Atomic Operations?

Previous attempts to define AI-Assisted Writing have focused on the intent of the user, the tool being used, or the degree of AI involvement. These approaches all suffer from the same problem: they rely on judgments that are inherently subjective, context-dependent, and easy to game.

A more stable foundation is to ask: **what is the AI actually doing to the text?**

Every AI interaction with human-authored source material can be decomposed into a small set of atomic operations --- discrete, well-defined actions that cannot be broken down further. By classifying each atomic operation as either Assistive or Generative, we can evaluate any AI use, however complex, by asking which atomic operations it involves.

Critically, these operations are defined by **what they do to the text**, not by what technology performs them. A Flag is a Flag whether it is produced by a regular expression, an LLM, or a human editor with a red pen. This makes the framework applicable regardless of the tools involved, and durable as those tools continue to evolve.

If all operations involved are Assistive, the result is AI-Assisted Writing.

If any operation involved is Generative, the result is AI-Generated Writing --- regardless of what other Assistive operations accompany it. For bundled tool outputs that include both flags and rewrite suggestions in the same response, the Generative operation is the suggestion itself: if the suggestion is not accepted or incorporated into the text, it does not make the work AI-Generated. If it is accepted, the affected passage is AI-Generated. The flag component remains Assistive in either case.

# The Two-Dimensional Test

For any operation to qualify as Assistive, it must pass on two dimensions:

**Dimension 1: The output must not introduce new authorial decisions into the text.**

The operation must not add, remove, or rearrange content in a way that reflects decisions not traceable to an author-specified rule or reference.

**Dimension 2: The process used to produce the output must not require judgment.**

The operation must be executable using a pre-existing, human-specified ruleset, without the AI filling in gaps using its own discretion.

Both dimensions must pass for an operation to be classified as Assistive. An operation that produces innocent-looking output --- such as a flag or a score --- can still be Generative if the process required to produce it involved judgment. The form of the output does not determine the classification; the nature of both the output and the process does.

"Rule-determinable" covers two distinct cases, both of which qualify as Assistive: **(1) Corrections against a codified external reference** --- a dictionary, grammar guide, or style standard that exists independently of any LLM --- and **(2) Corrections derivable by grammatical rule applied to immediate context** --- such as resolving a homophone from sentence structure, where the correct form is grammatically determined rather than stylistically chosen. Where reasonable disagreement exists about whether a correction is rule-determinable or judgment-based, the operation should default to Generative for disclosure purposes. This is consistent with the good-faith standard: when in doubt, disclose.

## Verifiability in Practice

The two-dimensional test is designed to be observable at the human-tool boundary, not inside the model. **This protocol applies to publication and disclosure contexts only --- not to everyday personal writing practice.** In publication contexts where classification may be subject to review, an author should be able to produce three inspectable artifacts for any operation claimed as Assistive:

- **(a) The exact prompt or tool configuration used** --- demonstrating that the operation was constrained to a specific, rule-based task

- **(b) The raw output returned by the tool** --- flags or scores only, with no bundled suggestions or rewrites

- **(c) A one-sentence justification** linking the operation to a specific external reference or author-provided instruction

If any artifact is missing, or if the output contains generative suggestions, the operation defaults to Generative for the affected passage. Note that this protocol applies to publication and disclosure contexts; authors using AI tools for personal drafting are not required to archive every interaction, but should be able to describe their process in general terms consistent with this framework.

A note on chained operations: it is common for an author to use the output of one operation as the basis for a second. For example, an LLM flags a passive voice instance, and the author then asks the LLM to fix it. The flag is Assistive; the fix is a Substitute operation that must pass the Three-Condition Test on its own merits. Each operation in a chain is classified independently. Where a single tool response performs multiple operations simultaneously --- flagging and suggesting a rewrite in the same output --- each operation is assessed separately, and the chain is Generative if any link is Generative.

Any tool that returns a flag or score bundled with rewrite suggestions, alternative phrasing, or "how to fix" commentary has performed a Generative Substitute in the same pass. Authors must disable suggestion features or configure tools to return flag and score output only. A flag that turns out to be incorrect --- for example, a passive voice detector that misidentifies an active sentence --- is a mechanical error, not a creative act. Just as a human proofreader's mistaken flag does not make a book "editor-generated," a hallucinated flag does not make a manuscript AI-Generated.

# The Atomic Operations

The framework defines five atomic operations. Following the five atomic operations, the framework defines Transcription as a meta-operation that applies these atomic operations when converting content between media.

- **Score** (Assistive) --- measure a property of the text against a defined standard without changing it

- **Flag** (Assistive) --- identify an element of the text without changing it

- **Substitute** (Assistive or Generative) --- replace one token or phrase with another; encompasses deletion ("replace with nothing") and insertion ("replace nothing with something")

- **Reorder** (Assistive or Generative) --- rearrange existing elements of the text

- **Expand** (Generative) --- increase the length or detail of existing text in a way that cannot be reduced to a rule-determined substitution

## 1. Score (Assistive)

The LLM measures a quantifiable property of the text against a defined standard and returns a result, without making any change to the text. Scoring necessarily implies that a measurement outside a defined range may warrant the author's attention --- that is its purpose. What scoring does not do is tell the author specifically how to address the result, or make decisions about what should change that are not traceable to an author-specified standard. The author retains full creative authority over whether and how to respond.

### Examples:

- Calculating the Flesch-Kincaid readability score of the text or a passage within it

- Measuring the Lexile level of the text against the target reading level for the intended audience

- Reporting the percentage of sentences written in passive voice relative to the whole

- Comparing the proportional length of each act or section against a specified story structure framework, such as Save the Cat or the Three Act Structure

- Counting the frequency of a specific word or phrase across the manuscript and reporting it as a ratio to total word count

## 2. Flag (Assistive)

The LLM identifies an element of the text and brings it to the author's attention, without making any change to the text. Flagging necessarily implies the flagged element may warrant attention --- that is its purpose. What flagging does not do is tell the author how to address the element or make decisions about correction that are not traceable to an author-specified rule. The author retains full creative authority over whether and how to respond.

A Flag operation must pass the two-dimensional test. An operation that produces flag-shaped output --- "this element may need attention" --- is still Generative if the process required to identify it involved judgment rather than a mechanical, rule-based operation. Authors must ensure tools are configured to return flag output only, with no bundled suggestions or rewrites.

### Examples:

- Identifying sentences written in passive voice, so the author can decide whether to revise them

- Flagging instances of a word or phrase that appears with unusual frequency, suggesting possible overuse

- Identifying sentences that exceed a defined length threshold, for the author's review

- Marking dialogue that does not end with a dialogue tag, in case the omission was unintentional

- Identifying sentences where the point of view appears to shift away from the established narrative perspective

- Identifying a factual inconsistency between two elements of the text --- for example, a character's eye color changing between chapters

- Identifying a missing element that is referenced elsewhere in the text but does not appear to have been written

## 3. Substitute (Assistive or Generative)

The Substitute operation covers any replacement of one element with another, including the special cases of deletion ("replace with nothing") and insertion ("replace nothing with something"). It is the critical boundary operation in this framework, because it can fall on either side of the Assistive/Generative line depending on how it is applied.

**Substitute is Assistive** when it corrects a demonstrable, explainable deficiency in the existing text, and the correction is fully determined by a pre-existing, human-specified rule or reference.

**Substitute is Generative** when the replacement is selected through decisions not traceable to an explicit, author-specified rule or reference.

### Assistive Substitute --- Examples:

- Correcting misspelled words per Merriam-Webster or an equivalent dictionary standard

- Normalizing British variant spellings to American equivalents per a specified style guide (e.g., "colour → color", "towards → toward")

- Removing duplicate words (e.g., "the the") as an identifiable typographical error

- Replacing straight quotation marks with curly quotation marks per a specified typographical standard

- Correcting a grammatically required word that is missing from a sentence (e.g., inserting a missing article or verb where the correct form is unambiguous by grammatical rule)

- Correcting a word that is correctly spelled but demonstrably wrong in context per a grammar reference (e.g., "their" used where "there" is grammatically required)

- Correcting a transcription error where the author's intended word is determinable by grammatical rule and context

### Generative Substitute --- Examples:

- Replacing a verb with a "stronger" or "more vivid" alternative selected by the LLM

- Rewriting a sentence for "clarity" or "flow" based on decisions not traceable to an author-specified rule

- Suggesting a "better" word from a thesaurus based on context and tone assessment

- Replacing "weak" sentence openings with alternatives the LLM selects

- Inserting a transition sentence between paragraphs based on narrative flow assessment

## 4. Reorder (Assistive or Generative)

The Reorder operation rearranges existing elements of the text. Like Substitute, it can fall on either side of the Assistive/Generative line depending on how it is applied.

**Reorder is Assistive** when the intended sequence is fully specified by the author in advance --- for example, through internal notes or explicit ordering instructions --- and the LLM is purely executing those instructions. In this case the LLM is making no authorial decisions; the author has already made them.

**Reorder is Generative** when the LLM determines the sequence through decisions not traceable to an explicit author-specified instruction.

When an author's ordering instructions are incomplete or ambiguous, the good-faith standard requires that the LLM flag ambiguous cases for human resolution rather than resolving them autonomously. Any ambiguity resolved without author direction renders that operation Generative.

### Assistive Reorder --- Examples:

- Arranging scenes into the sequence explicitly specified in the author's internal notes

- Reordering a list of items according to a sequence the author has defined in advance

- Placing chapters into the order indicated by the author's outline

### Generative Reorder --- Examples:

- Suggesting that a scene be moved to a different position based on narrative flow assessment

- Restructuring the order of sentences within a paragraph for "better flow"

- Recommending that chapters be resequenced to improve pacing

- Rearranging the order of arguments in a non-fiction passage for "greater impact"

## 5. Expand (Generative)

The Expand operation increases the length or detail of existing text in a way that cannot be reduced to a rule-determined substitution. It is distinguished from Substitute in two ways: it operates at a scope larger than a token or phrase, and its output cannot be fully determined by a pre-existing, LLM-independent rule or reference. Expand is always Generative.

### Examples:

- Expanding a one-paragraph scene summary into a fully written scene

- Adding sensory detail to a passage

- Elaborating on a character's internal monologue based on context provided elsewhere in the text

- Extending a piece of dialogue

- Taking a brief outline or set of notes and generating a full draft from them

# Transcription: A Meta-Operation

Transcription is the process of converting human-authored source material from one medium to another --- audio to text, handwriting to text, text to speech, text to image, and so on. Unlike the five atomic operations, Transcription is not itself a discrete action; it is a meta-operation that applies atomic operations in the course of converting content between media.

The classification of any Transcription as Assistive or Generative is determined entirely by which atomic operations were applied during the conversion:

- **A Transcription is Assistive** if every atomic operation applied during the conversion is Assistive.

- **A Transcription is Generative** if any atomic operation applied during the conversion is Generative.

## Input Transcription (Converting Source Material into Digital Text)

When converting human-authored source material into digital text, a variety of atomic operations may be applied in the course of faithful rendering. These are not departures from transcription --- they are part of it.

For example, spoken audio does not encode written grammatical distinctions such as "they're," "there," and "their." Resolving these during transcription is an Assistive Substitute operation --- the correct form is determined by grammatical rule and surrounding context. Inferring an unclear word from context is Assistive provided the inference is **defensible by rule and context** --- that is, a human transcriptionist following the same rules would arrive at the same result. The standard is not that the answer be unambiguous, but that it be rule-determinable. Where no rule-determinable answer exists, the passage must be flagged for human review rather than resolved autonomously. See Appendix B for a Transcription Compliance Checklist.

A note on the timing distinction: contextual inference during transcription is Assistive because transcription is a fidelity operation --- its purpose is to recover the author's intent from the source material as faithfully as possible. The same inference made during revision would be Generative, because revision is an editorial operation whose purpose is to improve the text, and any change made on the basis of contextual judgment rather than rule constitutes a new authorial decision. The distinction is not arbitrary: it reflects the fundamentally different purposes of the two activities.

### Assistive Input Transcription --- Examples:

- OCR conversion of a cleanly printed, typed page into digital text

- Real-time rendering of legible tablet handwriting into typed text

- Audio transcription of clearly spoken dictation

- Resolving homophones (e.g., "they're/there/their") by grammatical rule and sentence context

- Correcting a transcription error where the intended word is determinable by rule and context

- Flagging an unclear or inaudible passage for human review rather than guessing

One specific case worth noting: inferring punctuation from speech pauses and prosodic cues (e.g., placing a comma or period based on where the speaker paused) is Assistive provided the inference follows standard punctuation conventions and is consistent with the grammatical structure of the sentence. Where the prosodic cue is ambiguous or the correct punctuation is genuinely unclear, the passage should be flagged rather than resolved autonomously.

### Generative Input Transcription --- Examples:

- Choosing a word to fill an inaudible passage based on narrative fit or stylistic judgment rather than grammatical rule

- Auto-correcting ambiguous handwriting by selecting the interpretation that "sounds better" rather than the one supported by context and rule

- Silently resolving an ambiguity that should have been flagged for human review

## Output Transcription (Converting Digital Text into Another Medium)

Transcription also covers the conversion of digital text into other media. The same classification principle applies.

### Text to Speech:

A robotic, phonetic rendering of text into audio applies no atomic operations beyond the mechanical conversion itself --- it is purely Assistive. An expressive rendering that adds warmth, inflection, pacing, or emotional tone applies Generative Substitute or Expand operations during conversion, and is therefore Generative.

### Text to Image:

Any conversion of text into an image is Generative by definition. Generating a visual representation from a written description requires decisions not traceable to any rule derivable from the source text alone. There is no Assistive form of text-to-image transcription.

# The Substitute Operation: The Three-Condition Test

A Substitute operation --- including deletion and insertion --- qualifies as Assistive if and only if you can point to a rule, standard, or reference that:

- **Exists independently of any LLM**

- **Identifies the deficiency without appealing to taste, style, or judgment**

- **Specifies a correction that does not require generative output to execute**

If all three conditions are met, the operation is Assistive. If any one condition is not met, the operation is Generative.

**Condition 1: The reference exists independently of any LLM.**

The rule, standard, or reference must be a documented, human-codified resource --- a dictionary, a grammar reference, a style guide, a dialect guide, or equivalent. A reference work is not disqualified simply because computational tools were used in its production. What disqualifies a reference is if it prescribes consulting an LLM to determine the appropriate correction --- that is self-referential and does not qualify.

**Condition 2: The deficiency is identifiable without appealing to taste, style, or judgment.**

There must be an identifiable, objective error or variance in the existing text --- not merely something that could be improved, but something that is verifiably wrong or inconsistent by reference to the external standard. A misspelled word is demonstrably wrong. A verb that could be "stronger" is not demonstrably wrong.

**Condition 3: The correction does not require generative output to execute.**

The correction must be deterministic given the rule and the deficiency. The LLM must be performing a lookup or pattern match, not generating a response. Where multiple corrections are possible and the correct choice is ambiguous, the good-faith standard requires that the ambiguity be flagged for human resolution rather than resolved autonomously.

# Scope and Purpose of This Framework

This framework is a classification tool. Its purpose is to provide a common, consistent definition of "AI-Assisted Writing" so that writers, publishers, editors, and readers can use the term with a shared understanding of what it means.

This framework **does not make legal determinations**. Questions of copyright, ownership, and intellectual property are governed by law and are outside the scope of this document. A work classified as AI-Generated under this framework may or may not be eligible for copyright protection depending on applicable law and jurisdiction.

This framework **does not make moral determinations**. Whether any use of an LLM is ethically acceptable is a question each writer, community, and institution must answer for itself. This framework applies equally regardless of how an LLM was trained, what data it was trained on, or what broader views one holds about the role of LLMs in creative work.

This framework **acknowledges that complete verification is not possible**. As AI tools become more deeply embedded in everyday software, the line between AI-assisted and non-AI-assisted work will become increasingly difficult to locate with precision. This framework responds to that reality by establishing a good-faith standard of practice rather than an absolute guarantee --- one that gives authors clear guidance on how to avoid generative AI use, and a shared vocabulary for declaring that they have done so.

**This framework does not cover translation.** Translation --- whether human or AI-assisted --- is a creative act in its own right. Even the most literal translation requires choices between possible words, phrases, and constructions, and may require synthesis where no equivalent exists in the target language. AI translation is therefore Generative by definition. Human translation is an act of authorship that falls outside the scope of this framework entirely. Neither case requires this framework's classification machinery.

**This framework does not govern undisclosed AI use by third parties.** The good-faith standard applies to the author's own use of AI tools. It cannot and does not extend to cases where a third party --- an editor, beta reader, collaborator, or anyone else --- uses AI tools without the author's knowledge and returns AI-influenced or AI-generated content as their own feedback or edits. Such deception is a failure of the third party's honesty, not a failure of this framework. No classification standard for human creative work can guarantee against undisclosed third-party deception; this framework does not attempt to do so. Moral responsibility in such cases rests entirely with the party who was dishonest.

# Appendix A: Quick Reference

*A condensed summary of the framework for quick consultation. This appendix is derived from the main document and updated alongside it.*

**AI-Assisted Writing: Quick Reference**

*Version 1.6 \| A Framework for Classification*

## The Core Rule

If all operations applied to a human-authored text are Assistive, the result is **AI-Assisted Writing**. If any operation is Generative, the result is **AI-Generated Writing** --- regardless of what Assistive operations also occurred.

## The Five Atomic Operations

**Score** --- Always Assistive. Measure a quantifiable property of the text against a defined standard. No changes made. No suggestions offered.

**Flag** --- Assistive, subject to the Two-Dimensional Test. Identify an element for the author's attention. No changes made. No suggestions offered. The process used to produce the flag must not itself require judgment --- a flag generated by the AI's narrative or creative assessment is Generative, even if the output resembles a simple identification. Tools must be configured for flag/score output only --- no bundled rewrites.

**Substitute** --- Assistive or Generative. Replace one token or phrase with another. Encompasses deletion ("replace with nothing") and insertion ("replace nothing with something"). Assistive only when the three-condition test is met. Otherwise Generative.

**Reorder** --- Assistive or Generative. Rearrange existing elements. Assistive only when the sequence is fully specified by the author in advance and the AI executes --- not decides. Any unresolved ambiguity must be flagged, not resolved autonomously.

**Expand** --- Always Generative. Increase the length or detail of text beyond what a rule-determined substitution can produce. Always Generative, without exception.

## The Substitute Three-Condition Test

A Substitute operation is Assistive if and only if you can point to a rule, standard, or reference that:

- **Exists independently of any LLM**

- **Identifies the deficiency without appealing to taste, style, or judgment**

- **Specifies a correction that does not require generative output to execute**

All three conditions must be met. If any one fails, the operation is Generative.

## The Two-Dimensional Test

For any operation to be Assistive, both must be true:

- **Output:** Does not introduce decisions not traceable to an author-specified rule or reference

- **Process:** Does not require judgment to produce --- executable by pre-existing, human-specified rules alone

## Transcription: A Meta-Operation

Transcription converts human-authored source material between media. Its classification is inherited entirely from the atomic operations applied during conversion. Assistive if all operations are Assistive; Generative if any are Generative. Resolving homophones or unclear words by grammatical rule and context is Assistive. Guessing where no rule-determinable answer exists is Generative. Text-to-image conversion is always Generative.

## Human-Authored Source Material

The framework applies to any expression of authorial intent regardless of medium: typed text, scanned pages, OCR'd documents, tablet handwriting, or audio dictation. The medium is incidental; the authorship is not.

## The Good-Faith Standard

The author took all reasonable steps to constrain AI judgment, and explicitly required that any ambiguity be returned to human control rather than resolved autonomously. In publication contexts, this means being able to produce: (a) the prompt or tool configuration, (b) the raw output, and (c) a one-sentence justification linking the operation to a specific rule or instruction.

*This framework is a classification tool only. It makes no legal or moral determinations.*

# Appendix B: Transcription Compliance Checklist

*Use this checklist when converting human-authored source material from one medium to another. Each item must be satisfied for the transcription to qualify as Assistive.*

## Before Transcription

- Transcription tool is configured to flag --- not silently resolve --- ambiguous segments

- Homophone and word-choice resolution is limited to grammatical rules and immediate sentence context

- No "narrative fit" or stylistic inference is enabled; tool is not permitted to choose words based on story content or tone

- Tool suggestion or rewrite features are disabled; output is transcript only

## During Transcription

- Ambiguous segments are returned as flagged placeholders (e.g., \[unclear\]) rather than guessed words

- Any word the tool cannot determine by rule and context is flagged for human review

- No Expand operations are applied --- the tool does not elaborate, complete, or extend any portion of the source material

## After Transcription

- Author reviews all flagged segments and resolves them manually

- Any segment resolved by the author --- not the tool --- is recorded as a human editorial decision

- Any segment silently resolved by the tool that should have been flagged is reclassified as Generative and disclosed accordingly

## Output Transcription (Text to Speech)

- Text-to-speech output is a faithful, phonetic rendering of the text as written

- No expressive inflection, emotional tone, pacing adjustments, or interpretive additions are applied by the tool

- If expressive features are used, the audio output is classified as Generative

## Text to Image

Text-to-image conversion is always Generative. No checklist applies. Disclose accordingly.

# Appendix C: Disclosure Templates

*The following templates are provided for authors disclosing AI use in publication contexts. Select and adapt the appropriate template. These templates are consistent with current publisher disclosure practices and are designed to complement rather than replace any specific publisher requirements.*

## Template 1: AI-Assisted Only

Use when all AI operations applied to the work are Assistive under this framework.

**AI Use Disclosure**

This work was produced using AI-Assisted operations only, as defined by the AI-Assisted Writing Framework v\[version\]. AI tools were used exclusively for \[describe operations: e.g., spell check, grammar check, readability scoring, continuity flagging\]. No AI-generated text, structure, or content appears in this work. All creative and editorial decisions were made by the author.

## Template 2: Mixed AI-Assisted and AI-Generated

Use when the work contains both Assistive and Generative AI operations.

**AI Use Disclosure**

This work contains both AI-Assisted and AI-Generated elements, as defined by the AI-Assisted Writing Framework v\[version\]. AI-Assisted operations (spell check, grammar check, \[other\]) were applied throughout. AI-Generated content appears in the following locations: \[describe locations or percentage, e.g., "the outline was AI-generated; all prose is human-authored" or "Sections 3.2--3.4 (approximately 12% of text) were produced using \[tool\] for \[operation\]"\]. All other content is human-authored.

## Template 3: AI-Assisted Transcription

Use when the work originated as audio dictation or other non-text source material processed by an AI transcription tool.

**AI Use Disclosure**

This work was originally composed as \[audio dictation / handwritten manuscript / other\] and converted to digital text using \[tool name\]. The transcription process applied Assistive operations only (homophone resolution by grammatical rule, correction of mechanical transcription errors). All ambiguous segments were reviewed and resolved by the author. No AI-generated content was introduced during transcription. Subsequent AI use: \[describe or state "none"\].

# Appendix D: Author Self-Audit Worksheet

*Work through this checklist for each AI tool interaction before submitting or publishing your work. This worksheet is designed to take under 10 minutes per tool session.*

## Step 1: Identify the Operation

For each AI tool interaction, answer the following:

- What did I ask the tool to do?

- What did the tool return?

- Did the tool's output include any suggested rewrites, alternative phrasing, or "how to fix" commentary?

If yes to the last question: the tool performed a Generative Substitute in the same pass as any flag or score. Discard the suggestions and use only the flag/score output, or disclose the affected passages as AI-Generated.

## Step 2: Apply the Two-Dimensional Test

For each operation, confirm both:

- **Output:** The tool's output does not introduce decisions not traceable to a rule or reference I specified

- **Process:** The tool could have been replaced by a human following the same rules and arrived at the same result

If either fails: the operation is Generative. Disclose accordingly.

## Step 3: Apply the Three-Condition Test (Substitute operations only)

For any substitution, deletion, or insertion, confirm all three:

- I can name the specific rule, standard, or reference that identifies the deficiency

- That reference exists independently of any LLM

- The correction is deterministic --- the same rule applied to the same deficiency always produces the same result

If any condition fails: the operation is Generative. Disclose accordingly.

## Step 4: Confirm Tool Configuration

- Suggestion/rewrite features were disabled or ignored

- Output was flags, scores, or rule-determined corrections only

- Any ambiguous cases were returned to me for manual resolution

## Step 5: Record Your Process (Publication Contexts)

For each Assistive operation you intend to declare, note:

- \(a\) The exact prompt or tool configuration used

- \(b\) The raw output returned by the tool

- \(c\) A one-sentence justification linking the operation to a specific rule or instruction

Keep these records until the work is published. If any record is missing, the operation defaults to Generative for the affected passage.

## Step 6: Complete Your Disclosure

Select the appropriate template from Appendix C and complete it before submission. If in doubt about any passage, disclose it as AI-Generated. Overclaiming AI-Assisted status is a greater risk than overclaiming AI-Generated status.

# Appendix E: Frequently Asked Questions

### Q: If I use an LLM only for spell check and grammar check, do I need to disclose AI assistance?

Under this framework, spell check and grammar check --- when limited to correcting demonstrable errors against an LLM-independent reference --- are classified as Assistive operations. Whether disclosure is required is a separate question determined by the policies of the publisher, platform, or community to which you are submitting. This framework provides the classification; disclosure requirements are set by others.

### Q: My writing tool flags passive voice and suggests rewrites at the same time. Is that AI-Assisted or AI-Generated?

Both, simultaneously. The flagging component is Assistive. The rewrite suggestion is Generative. Under this framework, any interaction that includes a Generative operation --- even alongside Assistive ones --- produces AI-Generated content for the affected passage. You may choose to ignore the rewrite suggestions and use only the flags, in which case your use of the tool is Assistive. If you accept or incorporate any suggested rewrites, the affected portions are AI-Generated.

### Q: I asked an LLM to check my manuscript for continuity errors. Is that AI-Assisted?

Yes, if the LLM only identifies the inconsistency without suggesting how to resolve it. Identifying a factual inconsistency is a Flag operation. If the LLM goes further and suggests which version is correct or proposes new text to resolve the inconsistency, those additional operations are Generative.

### Q: I wrote all my scenes out of sequence and used an LLM to put them in order. Is that AI-Assisted or AI-Generated?

It depends on whether the ordering was specified by you in advance. If you provided explicit ordering instructions --- through internal notes, an outline, or direct instructions --- and the LLM executed those instructions, flagging any ambiguities for your review, that is an Assistive Reorder operation. If the LLM determined the ordering based on its own assessment, that is Generative.

### Q: I dictate my writing and use AI transcription software. Is that AI-Assisted?

In most cases, yes. Resolving homophones like "they're/there/their" by grammatical rule is an Assistive Substitute applied during transcription. Inferring an unclear word from context is also Assistive, provided the inference is defensible by rule and context. Where a word genuinely cannot be determined by rule and context, the good-faith standard requires flagging it for human review rather than guessing. See Appendix B for a full Transcription Compliance Checklist.

### Q: My transcription software rendered a word incorrectly because it wasn't in its vocabulary. Is that Generative?

No. A transcription error --- where the tool attempts faithful reproduction but fails --- is a mechanical failure of the Assistive operation, not a Generative act. Correcting it afterward is an Assistive Substitute, provided your intended word is unambiguously determinable from context or explicit instruction.

### Q: Is text-to-speech AI-Assisted or AI-Generated?

It depends. A phonetic, robotic rendering that faithfully represents the text as written is Assistive. An expressive rendering that adds warmth, inflection, pacing, or emotional interpretation is Generative --- it introduces decisions not traceable to rules derivable from the source text.

### Q: Is AI-generated artwork based on my text considered AI-Assisted?

No. Any conversion of text into an image is Generative by definition. There is no Assistive form of text-to-image transcription.

### Q: What if I use an LLM for research and then write entirely in my own words?

Research assistance falls outside the scope of this framework entirely. This framework governs operations performed on human-authored source material. Using an LLM as a research tool does not constitute an operation on your text. The writing you produce from that research is your own.

### Q: I used an LLM to generate an outline, but wrote every word of the manuscript myself. Is the manuscript AI-Generated?

Under this framework, the outline is AI-Generated, because generating it required Expand or Generative Substitute operations. The manuscript contains AI-Generated elements and should be disclosed as such.

### Q: Does the volume of Assistive operations matter?

No. Classification is determined by the nature of the operations performed, not their quantity. A manuscript corrected by ten thousand rule-based spellcheck substitutions is AI-Assisted to the same degree as one corrected by ten.

### Q: My spell checker suggests replacements that may be generated by an LLM rather than looked up from a table. Does that make it Generative?

This is precisely the kind of edge case the good-faith standard is designed to address. The good-faith standard requires that you take all reasonable steps to constrain AI judgment and return ambiguous cases to human control. If a tool does not allow you to disable suggestion features or verify its correction method, treat those suggestions as Generative and disclose accordingly.

### Q: Some people believe any use of an LLM is wrong, regardless of how it is used. Does this framework take a position on that?

No. This framework is a classification tool, not an ethical or moral arbiter. It is intended to ensure that when people discuss AI use in writing, they are using the term "AI-Assisted" consistently and with a shared understanding of what it means.

### Q: Can I use this framework to prove my work is not AI-Generated?

No. This framework establishes a good-faith standard of practice, not a guarantee. It cannot be used to prove a negative. What it can do is give you a clear basis for declaring, in good faith, that you followed its guidelines.

*Version 1.6 --- Working Draft*

*This document is intended as a living framework, subject to revision as AI tools and creative practices continue to evolve.*

# Revision History

*This page records key changes between versions. Update this section whenever a new version is issued.*

## Version 1.0

**Date:** Febuary 2026 (initial draft)

Initial framework established. Defined the five atomic operations (Score, Flag, Substitute, Reorder, Expand), the Two-Dimensional Test, and the Three-Condition Test for Substitute. Introduced the good-faith standard. Included definitions, rationale for atomic operations, operation-by-operation examples, and an FAQ appendix.

## Version 1.1

**Date:** Febuary 2026

Expanded the definition of baseline input from "Human-Generated Text" to "Human-Authored Source Material" to encompass typed text, scanned pages, handwriting, and audio dictation. Added Transcription as a preliminary meta-operation covering input and output media conversion, with Assistive and Generative forms. Added FAQ entries for dictation, transcription errors, text-to-speech, and AI-generated artwork.

## Version 1.2

**Date:** Febuary 2026

Reclassified Transcription as a meta-operation that inherits its Assistive/Generative status from the atomic operations applied during conversion, rather than a standalone preliminary step. Clarified that homophone resolution and contextual inference during transcription are Assistive Substitute operations, provided they are defensible by rule and context. Added symmetric treatment of output transcription (text-to-speech, text-to-image). Added Quick Reference as Appendix A.

## Version 1.3

**Date:** Febuary 2026

Integrated Quick Reference as Appendix A and FAQ as Appendix B within the main document, replacing standalone files. Added manual dot-leader Table of Contents. Corrected duplicate Statement of Purpose introduced in v1.2. Minor editorial cleanup throughout.

## Version 1.4

**Date:** March 2026

Added Verifiability in Practice subsection (three-artifact observable compliance protocol, scoped to publication contexts). Added Flag-Only Mode rule and hallucinated-flag clarification to the Flag operation. Replaced anthropomorphic "AI judgment/taste" language with "decisions not traceable to an author-specified rule or reference" throughout, with a clarifying footnote. Added statement positioning the framework relative to publisher disclosure requirements. Added Appendix B (Transcription Compliance Checklist), Appendix C (Disclosure Templates), Appendix D (Author Self-Audit Worksheet). Renumbered FAQ to Appendix E. Minor author edits applied to uploaded canonical version.

## Version 1.5

**Date:** March 2026

Added explicit statement to Scope and Purpose clarifying that the good-faith standard applies to the author's own AI use only, and that the framework does not govern undisclosed AI use by third parties. Moral responsibility for such deception rests with the third party, not the author.

## Version 1.6

**Date:** March 2026

Incorporated feedback from ChatGPT and Grok peer reviews. Changes: (1) Added plain-language orientation note for non-technical readers in Statement of Purpose. (2) Explicitly distinguished the two types of rule-determinable correction (codified external reference vs. grammatical inference from context) in the Two-Dimensional Test, with a default-to-Generative rule where reasonable disagreement exists. (3) Clarified the bundled-output rule in the core classification statement: a suggestion is only Generative if accepted and incorporated. (4) Added chained operations guidance to the Verifiability section. (5) Added explicit argument for the transcription-vs-revision timing distinction. (6) Added punctuation-from-prosody note to Input Transcription. (7) Added translation to Scope section, placing it outside the framework as an inherently creative act. (8) Fixed Flag "Always Assistive" contradiction in Appendix A Quick Reference. (9) Made publication-context scoping of the three-artifact protocol more prominent.
