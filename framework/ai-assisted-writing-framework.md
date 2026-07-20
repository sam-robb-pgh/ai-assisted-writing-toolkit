<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# AI-Assisted Writing: A Framework for Classification

Version 1.9 -- *DRAFT*

By Sam Robb with assistance from Claude, ChatGPT, and Grok

*This document is intended as a living framework, subject to revision as AI tools and creative practices continue to evolve.*

# Statement of Purpose

This framework provides a clear, shared definition of "AI-Assisted Writing" --- one that authors, publishers, and communities can use consistently when discussing or declaring the role of AI in a written work.

It is not a detection tool, an enforcement mechanism, or a legal or moral judgment. It is a good-faith standard of practice that defines operations by **what they do to the text**, not by what technology performs them --- making it durable as tools continue to evolve.

This framework complements publisher disclosure requirements by providing the precise classification language those policies currently lack. Questions of whether AI use serves a given work and its readers --- and what it means for the relationship between author and audience --- are for writers, communities, and institutions to answer. This framework provides the vocabulary to have that conversation precisely.

# First Principles

## Definitions

**LLM (Large Language Model):** For the purposes of this framework, "AI" and "LLM" are used interchangeably --- a computational system trained on large bodies of text, capable of processing and generating natural language.

**Human-Authored Source Material:** Any expression of authorial intent that can be rendered into digital text, regardless of original medium: typed documents, scanned or handwritten pages, tablet input, or audio dictation. The medium is incidental; the authorship is not.

**Assistive Operation:** An AI operation on human-authored source material that does not alter the authorial content, meaning, or creative decisions in that material. The human remains the sole creative author.

**Generative Operation:** An AI operation that produces or arranges text through decisions not traceable to an explicit, author-specified rule or reference. Generative operations introduce new authorial decisions into the work regardless of how much human editing follows.

**Good-Faith Standard:** This framework governs intent and practice, not outcomes. An author operating in good faith has taken all reasonable steps to constrain AI judgment, and has explicitly required that any ambiguity be returned to human control rather than resolved autonomously.

**Transcription:** A meta-operation that converts human-authored source material from one medium to another. Not itself an atomic operation --- its classification is determined entirely by which atomic operations were applied during conversion.

Operations are defined by what they do to the text, not by what technology performs them. A Flag is a Flag whether produced by a regular expression, an LLM, or a human editor with a red pen. This makes the framework applicable across tools and durable as those tools evolve.

*This framework makes no claim about LLM consciousness or intent. The test is the traceability of creative agency to an author-specified rule, not the model's internal mechanism.*

# The Two-Dimensional Test

For any operation to qualify as Assistive, it must pass on both dimensions:

**Dimension 1 --- Output:** The result must not introduce any decision not traceable to a rule or reference the author specified in advance.

**Dimension 2 --- Process:** The operation must be executable by a person or program following the same rules, without creative interpretation.

If either fails, the operation is Generative. An operation that produces innocent-looking output --- such as a flag or a score --- is still Generative if the process required judgment.

"Rule-determinable" covers two cases, both Assistive: **(1)** corrections against a codified external reference (dictionary, grammar guide, style standard) that exists independently of any LLM; and **(2)** corrections derivable by grammatical rule applied to immediate context, such as resolving a homophone from sentence structure. Where reasonable disagreement exists about which applies, default to Generative. When in doubt, disclose.

**Bundled outputs:** Where a tool returns both a flag and a rewrite suggestion, the suggestion is Generative only if accepted and incorporated. The flag component remains Assistive. Each operation in a chain is classified independently --- including chains performed by agentic tools --- provided each step is inspectable and verifiable. Where intermediate steps cannot be verified, the chain defaults to Generative for affected content.

## Verifiability in Practice

**This protocol applies to publication and disclosure contexts only --- not to everyday personal writing practice.** In contexts where classification may be subject to review, an author should be able to produce three inspectable artifacts for any Assistive operation:

- **(a)** The exact prompt or tool configuration used

- **(b)** The raw output returned --- flags or scores only, no bundled suggestions

- **(c)** A one-sentence justification linking the operation to a specific rule or instruction

If any artifact is missing, or if the output contains generative suggestions, the operation defaults to Generative for the affected passage.

# The Atomic Operations

Every AI interaction with human-authored source material decomposes into one or more of five atomic operations:

- **Score** (Assistive) --- measure a property of the text against a defined standard without changing it

- **Flag** (Assistive) --- identify an element of the text without changing it

- **Substitute** (Assistive or Generative) --- replace one token or phrase with another; encompasses deletion and insertion

- **Reorder** (Assistive or Generative) --- rearrange existing elements of the text

- **Expand** (Generative) --- increase the length or detail of existing text beyond what rule-determined substitution can produce

If all operations are Assistive, the result is AI-Assisted Writing. If any operation is Generative, the affected content is AI-Generated Writing.

## 1. Score (Assistive)

Measure a quantifiable property of the text against a defined standard and return a result, without changing the text. Score tells the author a measurement; it does not tell them how to respond.

### Examples

- Flesch-Kincaid or Lexile readability score against a target audience level

- Percentage of passive-voice sentences relative to the whole

- Frequency of a specific word or phrase as a ratio to total word count

*Note: A score is Assistive only when the standard is codified, LLM-independent, and mechanically reproducible --- as with a published readability formula. A "narrative tension" or "pacing" score produced by an AI model is Generative: the standard is not independently codifiable and the process requires judgment.*

## 2. Flag (Assistive)

Identify an element of the text and bring it to the author's attention, without changing the text. Flag tells the author something may warrant attention; it does not tell them what to do about it.

A Flag must pass the two-dimensional test. Flag-shaped output is still Generative if the process required judgment. Tools must be configured to return flag output only --- no bundled suggestions.

### Examples

- Sentences written in passive voice

- A word or phrase appearing with unusual frequency

- Dialogue not followed by a dialogue tag

- A point-of-view shift away from the established narrative perspective

- A factual inconsistency within the text (e.g., a character's eye color changing between chapters)

## 3. Substitute (Assistive or Generative)

Replace one element with another. Encompasses deletion ("replace with nothing") and insertion ("replace nothing with something"). This is the critical boundary operation --- it can fall on either side of the line depending on how it is applied.

**Assistive** when the correction is fully determined by a pre-existing, human-specified rule or reference. **Generative** when the replacement involves decisions not traceable to such a rule.

### Assistive Substitute --- Examples

- Correcting a misspelled word per a specified dictionary standard

- Normalizing spelling variants per a specified style guide (e.g., "colour → color")

- Removing a duplicate word (e.g., "the the")

- Correcting a grammatically required word where the correct form is unambiguous by rule

### Generative Substitute --- Examples

- Replacing a verb with a "stronger" alternative selected by the LLM

- Inserting a transition sentence based on the LLM's assessment of flow

### The Three-Condition Test

A Substitute operation is Assistive if and only if you can point to a rule, standard, or reference that:

- **Exists independently of any LLM**

- **Identifies the deficiency without appealing to taste, style, or judgment**

- **Specifies a correction that does not require generative output to execute**

All three conditions must be met. If any one fails, the operation is Generative.

**Condition 1:** The reference must be a human-codified resource --- a dictionary, grammar guide, style standard, or equivalent. A reference is disqualified only if it prescribes consulting an LLM to determine the correction.

**Condition 2:** The deficiency must be verifiably wrong by reference to the standard --- not merely improvable. A misspelled word is wrong. A verb that could be stronger is a matter of judgment.

**Condition 3:** The correction must be deterministic given the rule and the deficiency. Where multiple corrections are possible and the choice is ambiguous, flag for human resolution rather than resolve autonomously.

## 4. Reorder (Assistive or Generative)

Rearrange existing elements of the text.

**Assistive** when the sequence is fully specified by the author in advance --- through notes, an outline, or explicit instructions --- and the LLM executes those instructions, flagging ambiguities rather than resolving them. **Generative** when the LLM determines the sequence based on its own assessment.

### Examples

- Assistive: arranging scenes into the order specified in the author's notes

- Generative: suggesting a scene be moved based on the LLM's assessment of narrative flow

## 5. Expand (Generative)

Increase the length or detail of existing text in a way that cannot be reduced to a rule-determined substitution. Operates at a scope larger than a token or phrase; output cannot be fully determined by an LLM-independent rule. Always Generative.

### Examples

- Expanding a scene summary into a written scene

- Taking an outline or notes and generating a draft

# Transcription: A Meta-Operation

Transcription converts human-authored source material between media. It is not itself an atomic operation --- its classification is inherited from the atomic operations applied during conversion. Assistive if all operations are Assistive; Generative if any are Generative.

## Input Transcription (Source Material to Digital Text)

Atomic operations applied during faithful rendering are part of transcription, not departures from it. Resolving homophones by grammatical rule is an Assistive Substitute. Inferring an unclear word is Assistive provided the inference is defensible by rule and context --- the standard is that a person following the same rules would arrive at the same result, not that the answer be unambiguous. Where no rule-determinable answer exists, the passage must be flagged, not guessed.

The timing distinction matters: transcription is a fidelity operation whose purpose is to recover authorial intent. The same contextual inference made during revision would be Generative, because revision is an editorial operation whose purpose is to improve the text.

### Assistive --- Examples

- OCR or handwriting-to-text conversion of legible source material

- Resolving homophones (e.g., "they're/there/their") by grammatical rule and sentence context

- Inferring punctuation from speech pauses per standard punctuation conventions

- Flagging an unclear passage for human review rather than guessing

### Generative --- Examples

- Choosing a word to fill an inaudible passage based on narrative fit rather than grammatical rule

- Silently resolving an ambiguity that should have been flagged

## Output Transcription (Digital Text to Another Medium)

**Text to speech:** A phonetic, faithful rendering is Assistive. An expressive rendering that adds inflection, pacing, or emotional tone is Generative --- it introduces decisions not encoded in the source text.

**Text to image:** Always Generative. Generating a visual representation requires countless creative decisions not derivable from the text by rule. There is no Assistive form of text-to-image conversion.

**Translation:** Outside the scope of this framework. Translation is a creative act in its own right --- even the most literal translation requires choices among possible words, phrases, and constructions. AI translation is Generative by nature; human translation is independent authorship.

# Scope and Purpose

This framework is a classification tool. It provides a shared definition of "AI-Assisted Writing" so that writers, publishers, and communities can use the term consistently.

This framework makes no legal or moral determinations --- a work classified as AI-Generated may or may not be eligible for copyright protection depending on applicable law, and whether any use of an LLM is ethically acceptable is a question each writer, community, and institution must answer for itself. It is a community norm framework, not a technical or legal specification: it gives authors clear guidance and a shared vocabulary for declaring their practice, and acknowledges that complete verification is not possible, responding instead with a good-faith standard rather than an absolute guarantee.

This framework **does not govern undisclosed AI use by third parties**. The good-faith standard applies to the author's own practice. Where a third party --- an editor, beta reader, or collaborator --- uses AI without the author's knowledge and returns AI-influenced content as their own, that is a failure of the third party's honesty, not a failure of this framework. Moral responsibility rests with the party who was dishonest.

## Disclosure Templates

*The following templates are provided for authors disclosing AI use in publication contexts. Adapt as needed. These templates are intended to complement, not replace, any specific publisher requirements.*

### Template 1: AI-Assisted Only

This work was produced using AI-Assisted operations only, as defined by the AI-Assisted Writing Framework v\[version\]. AI tools were used exclusively for \[describe operations: e.g., spell check, grammar check, readability scoring, continuity flagging\]. No AI-generated text, structure, or content appears in this work. All creative and editorial decisions were made by the author.

### Template 2: Mixed AI-Assisted and AI-Generated

This work contains both AI-Assisted and AI-Generated elements, as defined by the AI-Assisted Writing Framework v\[version\]. AI-Assisted operations (\[describe\]) were applied throughout. AI-Generated content appears in the following locations: \[describe locations, e.g., "the outline was AI-generated; all prose is human-authored"\]. All other content is human-authored.

### Template 3: AI-Assisted Transcription

This work was originally composed as \[audio dictation / handwritten manuscript / other\] and converted to digital text using \[tool name\]. The transcription process applied Assistive operations only. All ambiguous segments were reviewed and resolved by the author. Subsequent AI use: \[describe or state "none"\].

# Appendix: Frequently Asked Questions

### Q: If I use an LLM only for spell check and grammar check, do I need to disclose AI assistance?

Under this framework, spell check and grammar check --- when limited to correcting demonstrable errors against an LLM-independent reference --- are Assistive operations. Whether disclosure is required is determined by the policies of the publisher or platform you are submitting to. This framework provides the classification; disclosure requirements are set by others.

### Q: My writing tool flags passive voice and suggests rewrites at the same time. Is that AI-Assisted or AI-Generated?

Both, simultaneously. The flag is Assistive. The rewrite suggestion is Generative. If you ignore the suggestion and act only on the flag, your use is Assistive. If you accept the rewrite, the affected passage is AI-Generated.

### Q: I asked an LLM to check my manuscript for continuity errors. Is that AI-Assisted?

Yes, if the LLM only identifies the inconsistency without suggesting how to resolve it. If it goes further and proposes new text, that additional step is Generative.

### Q: I wrote all my scenes out of sequence and used an LLM to put them in order. Is that AI-Assisted or AI-Generated?

It depends on whether the ordering was specified by you in advance. If you provided explicit ordering instructions and the LLM executed them --- flagging ambiguities for your review rather than resolving them --- that is Assistive Reorder. If the LLM determined the ordering based on its own assessment, that is Generative.

### Q: I dictate my writing and use AI transcription software. Is that AI-Assisted?

In most cases, yes. Resolving homophones by grammatical rule is an Assistive Substitute; inferring an unclear word from context is also Assistive, provided the inference is defensible by rule and context. A transcription error --- where the tool attempts faithful reproduction but fails mechanically --- is not a creative act; correcting it afterward is an Assistive Substitute, provided your intended word is determinable from context or explicit instruction. Where a word genuinely cannot be determined by rule or context, the good-faith standard requires flagging it rather than guessing.

### Q: What if I use an LLM for research and then write entirely in my own words?

Research assistance falls outside the scope of this framework. The framework governs operations performed on human-authored source material. Using an LLM as a research tool does not constitute an operation on your text.

### Q: I used an LLM to generate an outline, but wrote every word of the manuscript myself. Is the manuscript AI-Generated?

The outline is AI-Generated. The manuscript contains AI-Generated elements and should be disclosed as such.

### Q: My spell checker suggests replacements that may be LLM-generated rather than looked up from a dictionary. Does that make it Generative?

If you cannot verify that the suggestion was produced by rule rather than judgment, treat it as Generative and disclose accordingly. The good-faith standard requires taking all reasonable steps to constrain AI judgment.

### Q: Can I use this framework to prove my work is not AI-Generated?

No. This framework establishes a good-faith standard of practice, not a guarantee. It cannot prove a negative. What it provides is a clear basis for declaring, in good faith, that you followed its guidelines.

# Licensing

AI-Assisted Writing: A Framework for Classification, and associated reference
documents (files under framework/, reference/, docs/, and archive/) are
licensed under the Creative Commons Attribution 4.0 International License
(CC BY 4.0).

You are free to:
  - Share    — copy and redistribute the material in any medium or format
  - Adapt    — remix, transform, and build upon the material

for any purpose, even commercially.

Under the following terms:
  - Attribution — You must give appropriate credit to Sam Robb, provide
    a link to this license, and indicate if changes were made. You may do
    so in any reasonable manner, but not in any way that suggests the
    licensor endorses you or your use.
  - No additional restrictions — You may not apply legal terms or
    technological measures that legally restrict others from doing
    anything the license permits.

No warranties are given. The license may not give you all of the
permissions necessary for your intended use. For example, other rights
such as publicity, privacy, or moral rights may limit how you use the
material.

Full legal code:
https://creativecommons.org/licenses/by/4.0/legalcode

Human-readable summary (not a substitute for the license):
https://creativecommons.org/licenses/by/4.0/

# Revision History

*Update this section whenever a new version is issued.*

## Version 1.0

**Date:** Febuary 2026 (initial draft)

Initial framework. Defined five atomic operations (Score, Flag, Substitute, Reorder, Expand), the Two-Dimensional Test, the Three-Condition Test for Substitute, and the good-faith standard.

## Version 1.1

**Date:** Febuary 2026

Expanded baseline input definition to Human-Authored Source Material. Added Transcription as a meta-operation covering input and output media conversion.

## Version 1.2

**Date:** Febuary 2026

Reclassified Transcription as a meta-operation inheriting classification from atomic operations applied during conversion. Added output transcription treatment (text-to-speech, text-to-image). Added Quick Reference appendix.

## Version 1.3

**Date:** Febuary 2026

Integrated Quick Reference and FAQ into the main document. Added manual Table of Contents. Corrected duplicate Statement of Purpose.

## Version 1.4

**Date:** March 2026

Added Verifiability in Practice (three-artifact protocol, scoped to publication contexts). Added Flag-Only Mode rule and hallucinated-flag clarification. Replaced anthropomorphic language with "decisions not traceable to an author-specified rule." Added Transcription Compliance Checklist, Disclosure Templates, and Self-Audit Worksheet appendices.

## Version 1.5

**Date:** March 2026

Added explicit statement that the good-faith standard applies to the author's own practice only, and that undisclosed third-party AI use is outside the framework's scope.

## Version 1.6

**Date:** March 2026

Incorporated ChatGPT and Grok peer review feedback. Added plain-language orientation note; distinguished two types of rule-determinable correction; clarified bundled-output rule; added chained operations guidance; argued the transcription-vs-revision timing distinction; added punctuation-from-prosody note; placed translation outside scope; fixed Flag "Always Assistive" contradiction in Quick Reference; made publication-context scoping more prominent.

## Version 1.7

**Date:** March 2026

Structural simplification. Removed Quick Reference appendix (superseded by companion definition document), Transcription Compliance Checklist, and Self-Audit Worksheet. Promoted Disclosure Templates into Scope section. Trimmed FAQ from 13 to 10 entries. Condensed Statement of Purpose. Folded atomic operations rationale into Definitions. Moved Three-Condition Test to immediately follow the Substitute operation. Trimmed examples throughout. Removed non-authorial scope items (artwork, text-to-speech) from FAQ.

## Version 1.8

**Date:** June 2026

Removed orphaned v1.0 header material. Added two sentences to Statement of Purpose acknowledging the moral and cultural conversation the framework serves. Consolidated Scope and Purpose "does not" paragraphs from five to two. Merged FAQ Q5 and Q6 (dictation transcription and transcription errors) into a single entry; FAQ reduced from 10 to 9 entries. Added clarifying note to Score section distinguishing rule-based scoring (Assistive) from AI model-derived narrative scoring (Generative). Extended bundled outputs note to address agentic tool chains.

## Version 1.9

**Date:** July 2026

General cleanup. Added CC-BY license and SPDX identifier. Removed external changelog. Added title secton with byline; moved living framework text to title section. Merged footnotes into text. 
