<!-- SPDX-License-Identifier: CC-BY-4.0 -->
**Manuscript Editing Command Reference**

*With Output Formatting Instructions*

*v2.1*

------------------------------------------------------------------------

**Version History**

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Version**   **Date**     **Changes**
  ------------- ------------ ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **v1.0**      2026-02-21   Initial consolidated rule list. Resolved conflicts and ordering issues from source editing commands. Clarified rules for numbers (added exceptions for percentages, exact times, and dates), a/an article usage (borderline cases flagged rather than auto-fixed per American English convention), and \'that\' (split into unambiguous Fix and uncertain Flag).

  **v2.0**      2026-02-21   Added Part One: Output Formatting Instructions, covering the three output mechanisms (tracked changes, yellow highlights, comments), a summary table, and order of operations. Part Two retains all editing rules unchanged from v1.0.

  **v2.1**      2026-02-21   Added this Version History block to preserve a record of rule decisions across editing sessions.
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

------------------------------------------------------------------------

This document serves two purposes. Part One describes how the output of an editing pass should be formatted --- that is, how corrections, flags, and editorial notes should be marked in the revised manuscript. Part Two contains the editing rules themselves, organized into FIX rules (applied automatically) and FLAG rules (marked for human review). Together, these two parts constitute a complete editing instruction set that can be handed to an editor or AI assistant along with a manuscript to produce a fully annotated revision.

# PART ONE --- Output Formatting Instructions

When applying the editing rules in Part Two to a manuscript, all changes and observations must be recorded in the output document using one of three mechanisms: tracked changes, text highlights, or comments. Each mechanism serves a distinct purpose and applies to a distinct category of edit. The rules for when and how to use each mechanism are described in detail below.

## 1. Tracked Changes

Tracked changes are used to record every correction made by a FIX rule. A tracked change consists of a deletion (the original text, marked as removed) paired with an insertion (the replacement text, marked as added). This allows the author to review every change individually and choose to accept or reject it.

### 1.1 When to Use Tracked Changes

Apply a tracked change whenever a FIX rule results in a modification to the text. This includes, but is not limited to:

- Removal of extra spaces (leading, trailing, double spaces, spaces before punctuation).

- Replacement of straight quotes with smart (curly) quotes.

- Replacement of \"\--\" with an em-dash, or correction of incorrect dash types.

- Replacement of \"\...\" with a proper ellipsis character, or addition of a space after an ellipsis.

- Replacement of \"OK\" with \"Okay\" or \"okay\".

- Replacement of British/Commonwealth spellings with American English equivalents.

- Correction of \"a\" / \"an\" errors where the correct form is unambiguous.

- Conversion of numerals to spelled-out words (and vice versa, for the defined exceptions).

- Addition of missing Oxford commas.

- Addition of missing capital letters after sentence-ending punctuation.

- Removal of unintentionally repeated words.

- Replacement of \"in order to\" with \"to\".

- Replacement of \"in the process of \[verb\]-ing\" with \"\[verb\]-ing\".

- Rewriting of \"give a\", \"gave a\", \"took a\", or \"take a\" + verb constructions.

- Removal of \"that\" where its omission is unambiguously correct.

- Correction of \"fewer\" / \"less\" errors.

- Correction of punctuation placed outside quotation marks.

- Correction of strange punctuation combinations (e.g., \".,\" or \",.\").

- Removal of spaces before or after dashes.

### 1.2 How to Format Tracked Changes

Tracked changes must follow standard DOCX tracked-change formatting so they are visible and actionable in Microsoft Word or any compatible word processor:

- Deleted text must be marked as a deletion and rendered with strikethrough in the reviewing pane.

- Inserted text must be marked as an insertion and rendered with underlining in the reviewing pane.

- The author field on all tracked changes should be set to \"Claude\" (or the name of the editor applying the rules, if different).

- Changes should be as minimal and surgical as possible. Only the characters that actually change should be marked. Surrounding unchanged text must not be included in the deletion or insertion.

+-------------------------------------------------------------------------------------------+
| **Example --- Correct tracked change (minimal):**                                         |
|                                                                                           |
| Original text: \"She walked in to the room.\"                                             |
|                                                                                           |
| Correct: Delete \"in to\", insert \"into\" --- only the two words change.                 |
|                                                                                           |
| Incorrect: Delete the entire sentence and re-insert the corrected version.                |
|                                                                                           |
| Another example:                                                                          |
|                                                                                           |
| Original: \"He gave a sigh and sat down.\"                                                |
|                                                                                           |
| Correct: Delete \"gave a sigh\", insert \"sighed\" --- the surrounding text is untouched. |
+===========================================================================================+

> ***Note:** When a FIX rule correction is also borderline or ambiguous, apply the tracked change AND add a comment (see Section 3) explaining the uncertainty. Do not omit the tracked change simply because you are unsure --- make the best correction and flag it.*

## 2. Yellow Highlights

Yellow highlights are used to mark every word or phrase identified by a FLAG rule. A highlight signals to the author that the flagged text requires human judgment --- it may be perfectly fine as written, or it may benefit from revision. No change is made to the text; the highlight is purely an annotation.

### 2.1 When to Use Yellow Highlights

Apply a yellow highlight to any word or phrase that matches a FLAG rule. Examples include:

- Crutch words and filler words (e.g., \"very\", \"just\", \"basically\", \"literally\").

- Vague or subjective words (e.g., \"strange\", \"odd\", \"beautiful\", \"approximately\").

- Overused action tags (e.g., \"nodded\", \"smiled\", \"sighed\").

- Telling language (e.g., \"felt\", \"heard\", \"saw\", \"realized\").

- Weak sentence constructions (e.g., \"There was\...\", \"There were\...\").

- Dialog tag issues (e.g., \"she said as\...\", \"he said, then\...\").

- Gerund-started sentences (highlight the opening gerund phrase).

- \"Was \[verb\]-ing\" or \"were \[verb\]-ing\" constructions.

- Contractions used with future tense.

- The word \"suddenly\".

- Masked verbs (e.g., \"give assistance\", \"make a decision\").

- Animate body part constructions (e.g., \"her eyes found him\").

- \"Could\" + sense verb constructions (e.g., \"could hear\", \"could smell\").

- \"The \[sense\] of\" constructions (e.g., \"the sound of\", \"the smell of\").

- Profanity.

- Glue words used in a way that appears redundant or padding.

- Borderline \"a/an\" cases where the correct article is ambiguous in American English.

### 2.2 How to Apply Yellow Highlights

Highlights must be applied as follows:

- Use a yellow background highlight (equivalent to the \"Yellow\" highlight color in Microsoft Word).

- Highlight only the specific word or phrase that triggered the flag --- not the entire sentence, unless the entire sentence is the flagged construct.

- For constructions that span multiple words (e.g., \"the smell of rain\", \"was walking slowly\"), highlight the entire construction, not just the keyword.

- Highlights are silent by default. If the reason for the flag is self-evident from the flag rules, no additional annotation is needed.

- If the reason for the flag is not obvious, or if there is an interaction with another rule or with standard grammar, add a comment (see Section 3).

+-------------------------------------------------------------------------+
| **Example --- Correct highlight usage:**                                |
|                                                                         |
| Flagged sentence: \"She suddenly realized she had forgotten her keys.\" |
|                                                                         |
| Correct: Highlight \"suddenly\" (matches FLAG: use of \'suddenly\').    |
|                                                                         |
| Highlight \"realized\" (matches FLAG: telling language).                |
|                                                                         |
| Each flagged word or phrase is highlighted independently.               |
|                                                                         |
| No text is deleted or modified.                                         |
+=========================================================================+

> ***Note:** A single word or phrase may match more than one FLAG rule. In such cases, apply a single highlight (not multiple overlapping highlights). If both flags need to be noted, consolidate the explanation into one comment.*

## 3. Comments

Comments are used to provide brief explanations when a tracked change or highlight requires context that would not otherwise be apparent to the author. Comments appear in the margin of the document, anchored to the relevant word or phrase.

### 3.1 When to Add a Comment

Add a comment in the following situations:

- A FIX rule correction is borderline --- the rule technically applies, but the correction may not be the author\'s intent. Briefly explain why the change was made and what to watch for.

- A FLAG highlight involves a word or phrase that could be correct in context --- for example, a vague word that appears to be part of a proper noun, a title, or a deliberate stylistic choice. Explain the potential issue and why it was flagged.

- Two rules interact in a way that creates ambiguity. For example: a \"was \[verb\]-ing\" construction that also contains a telling verb, or a sentence where removing \"that\" would change the meaning. Note the interaction briefly.

- A correction produces a result that might conflict with standard English grammar or with another rule. For example: \"in the process of walking\" is correctly fixed to \"walking,\" but if that creates a gerund-started sentence, note that the result may need further review.

- The correct American English form of a word is uncertain or contested (e.g., certain borrowed words, hyphenation choices, or evolving usage). Flag the word and note the uncertainty.

- A word matches a FLAG rule but context strongly suggests it is intentional and correct --- for example, \"said\" in a dialog tag that is clearly functional and unobtrusive. Note this in the comment so the author can make a deliberate decision to keep or remove.

- Profanity is flagged --- briefly note whether it appears to be intentional (e.g., in dialogue, or in a genre where it is expected) or potentially accidental.

### 3.2 When NOT to Add a Comment

Do not add a comment in the following situations, to avoid cluttering the document with unnecessary annotations:

- The tracked change is straightforward and self-explanatory (e.g., removing a double space, replacing \"\...\" with \"...\", adding a missing Oxford comma).

- The highlight is for a word that unambiguously matches a flag rule with no contextual complexity (e.g., \"very\" flagged as a crutch word in ordinary prose).

- The same explanatory comment would need to be repeated more than three or four times in the document for the same rule. In that case, add the comment the first two or three times it occurs, then omit it for subsequent occurrences of the same pattern.

### 3.3 How to Write Comments

Comments should be brief, factual, and neutral in tone. They are editorial notes, not suggestions or rewrites. Guidelines:

- Keep comments to one or two sentences whenever possible.

- State which rule triggered the flag or change, then note the specific concern.

- Do not rewrite the author\'s text in the comment. If an alternative phrasing might help illustrate the issue, it may be offered, but should be framed as an example, not a directive.

- Use neutral, professional language. Avoid evaluative language such as \"this is wrong\" or \"this is bad writing.\"

+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| **Example comments:**                                                                                                                                             |
|                                                                                                                                                                   |
| \"Flagged: vague word (\'strange\'). However, this appears to be part of a character\'s name or title --- if so, disregard.\"                                     |
|                                                                                                                                                                   |
| \"Flagged: \'was walking\' (progressive past tense). Also note: removing this construction may affect the pacing of the paragraph.\"                              |
|                                                                                                                                                                   |
| \"Fixed: \'an historic\' corrected to \'a historic\' per American English convention (the \'h\' is sounded). Borderline --- flag retained if you prefer \'an\'.\" |
|                                                                                                                                                                   |
| \"Flagged: \'said\' (overused dialog tag). Context suggests this is functional --- speaker identity would otherwise be unclear.\"                                 |
+===================================================================================================================================================================+

## 4. Summary: Which Mechanism to Use

The following table summarizes when each output mechanism applies:

  ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Mechanism**          **When to Use**                                                                                                                 **Source Rule Type**
  ---------------------- ------------------------------------------------------------------------------------------------------------------------------- -----------------------------------------
  **Tracked Change**     A correction has been made to the text --- something was added, removed, or changed.                                            FIX rule

  **Yellow Highlight**   A word or phrase needs human review. No change has been made.                                                                   FLAG rule

  **Comment**            A tracked change or highlight requires explanation, or there is a rule interaction, ambiguity, or contextual concern to note.   *FIX or FLAG rule --- only when needed*
  ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

> ***Note:** These three mechanisms are not mutually exclusive. A single word or phrase may receive a tracked change and a comment (if the fix is borderline), or a highlight and a comment (if the flag needs explanation), or all three (if a fix was made, a flag also applies, and the situation is ambiguous).*

## 5. Order of Operations

When processing a manuscript, apply edits in the following order:

- Step 1 --- Apply all FIX rules in the sequence defined in Part Two, Section 1. Record each correction as a tracked change.

- Step 2 --- Apply all FLAG rules in the sequence defined in Part Two, Section 2. Apply yellow highlights to all flagged words and phrases.

- Step 3 --- Add comments wherever needed, as described in Section 3 above.

FIX rules must always run before FLAG rules. This ensures that FLAG rules are evaluated against the corrected text, not the original. For example: the rule fixing \"in the process of walking\" to \"walking\" must run before the rule flagging gerund-started sentences, so that if the fix creates a gerund-started sentence, the flag will catch it.

# PART TWO --- Editing Rules

*Commands are divided into two categories: FIX rules (applied automatically, in sequence) and FLAG rules (marked for editorial review). All FIX rules run before FLAG rules so that flags reflect the final corrected state of the text.*

------------------------------------------------------------------------

# SECTION 1 --- FIX Rules

*Apply these rules in the order listed. Sequence matters: later rules may depend on earlier ones having already run.*

## 1.1 Whitespace & Spacing

- Remove leading spaces from paragraphs.

- Remove trailing spaces from paragraphs.

- Replace double (or multiple) spaces with a single space.

- Remove unnecessary spaces before a period.

- Remove excess spaces before a comma.

- Add missing spaces after a comma.

## 1.2 Punctuation --- Dashes & Ellipses

- Replace \"\--\" with an em-dash (---).

> ***Note:** Run this before the dash-spacing rule so the result is caught by the next step.*

- Remove spaces before or after plain dashes, en-dashes, and em-dashes.

- Replace three periods (\"\...\") with a proper ellipsis character (\"...\").

- Ensure all ellipses occurring between words are followed by a single space.

## 1.3 Punctuation --- Quotes & General

- Fix commas and full stops placed outside quotation marks --- move them inside.

- Fix strange punctuation combinations (e.g., \".,\" or \",.\").

- Reformat the document to use smart (curly) quotes.

> ***Note:** Smart quote reformatting runs last in this group, after punctuation positions have been corrected.*

## 1.4 Punctuation --- Dashes (Correctness)

- Fix inappropriate uses of plain hyphens, en-dashes, and em-dashes (use the correct character for the context).

## 1.5 Spelling & Word Choice

- Replace \"OK\" with \"Okay\" or \"okay\" as contextually appropriate.

- Replace English-variant spellings with their American English equivalents (e.g., \"colour\" → \"color\", \"realise\" → \"realize\").

## 1.6 Grammar --- Articles (a / an)

- Fix clear-cut \"a/an\" errors (e.g., \"a apple\" → \"an apple\"; \"an dog\" → \"a dog\").

- FLAG borderline cases where American English pronunciation makes the correct article ambiguous (e.g., \"a/an historic\", \"a/an heroic\").

> ***Note:** Borderline cases are flagged rather than auto-fixed to avoid introducing new errors. See Section 2 for flag handling.*

## 1.7 Grammar --- Numbers

- Replace numerals less than 100 with their spelled-out equivalents (e.g., \"1\" → \"one\", \"42\" → \"forty-two\").

- Exceptions --- keep numerals for:

  - Street addresses (e.g., \"14 Oak Street\")

  - Percentages (e.g., \"5%\")

  - Exact times expressed with a colon (e.g., \"2:03 PM\")

  - Calendar dates (e.g., \"March 3\", \"3/3/2025\")

> ***Note:** \"Two o\'clock\" and similar informal time expressions should remain in text form.*

## 1.8 Grammar --- Oxford Comma

- Add missing Oxford commas in lists of three or more items.

## 1.9 Grammar --- Capitalization

- Capitalize the first word of a sentence that follows a period, question mark, or exclamation point where the capital letter is missing.

## 1.10 Grammar --- Repeated Words

- Find and remove unintended repeated words that do not make grammatical sense (e.g., \"the the\").

## 1.11 Word-Level Fixes

- Replace \"in order to\" with \"to\".

- Replace \"in the process of \[verb\]-ing\" with \"\[verb\]-ing\".

- Remove instances of \"give a\", \"gave a\", \"took a\", or \"take a\" before a verb (e.g., \"gave a sigh\" → \"sighed\").

## 1.12 Grammar --- \"that\" (Unambiguous Removals)

- Remove \"that\" where its omission is unambiguously correct and does not change meaning or readability.

> ***Note:** If removal is uncertain, flag instead --- see Rule 2.3.*

## 1.13 Grammar --- \"fewer\" vs. \"less\"

- Fix inappropriate uses of \"less\" where \"fewer\" is correct (countable nouns).

- Fix inappropriate uses of \"fewer\" where \"less\" is correct (uncountable nouns).

------------------------------------------------------------------------

# SECTION 2 --- FLAG Rules

*These rules identify items that require editorial judgment. Each instance should be marked with a yellow highlight for review --- do not auto-correct. Flags run after all FIX rules so they reflect the corrected text.*

## 2.1 Article Borderline Cases

- FLAG ambiguous \"a/an\" usage before words where American English pronunciation makes the correct article debatable (e.g., \"historic\", \"heroic\"; noting \"herb\" takes \"an\" in American English because the \'h\' is silent).

## 2.2 Unnecessary Words & Phrases

- FLAG unnecessary use of single definite articles (e.g., \"of the\").

- FLAG unnecessary use of \"just\" and \"even\".

- FLAG unnecessary use of \"to\" with verbs where it is redundant.

- FLAG \"that\" where removal is uncertain (see also Rule 1.12 for clear-cut cases).

- FLAG highly replaceable words: that, some, \"some kind of\", \"some form of\", \"one of the\", \"another of the\", own, \"what looked like\".

## 2.3 Glue Words

- FLAG unnecessary use of glue words: in, on, was, for, that, said, if, of, to, there, will, be, what, get, go, like, think, some, new, make, much, every, should, just, and, is, this, from, with, have, an, by, it, asked.

> ***Note:** Context is required --- many of these words are correct in most sentences. Flag only where usage appears to be padding or redundant.*

## 2.4 Crutch & Filler Words

- FLAG crutch words: Seriously, Honestly, Totally, Obviously, Like, Up, About, Just, Almost, Basically, Actually, Definitely, Literally, Really, Very, Truly, Essentially, Absolutely.

- FLAG the word \"very\" (always).

- FLAG overused words and phrases: absolutely, actually, bad, basically, big, good, fine, great, happy, honestly, important, \"in fact\", interesting, \"kind of\", \"sort of\", like, literally, nice, quite, really, sad, went.

> ***Note:** \"Said\" appears in both the glue words list and the overused words list --- treat as a single flag; do not double-flag.*

## 2.5 Dialogue & Dialog Tags

- FLAG unnecessary use of dialog tags (where the speaker is clear without them).

- FLAG the use of \"as\" in dialog tags (e.g., \"she said as she walked\").

- FLAG the use of \"but\" in dialog tags.

- FLAG the use of \"then\" in dialog tags.

- FLAG \"he said\", \"she said\", \"he asked\", \"she asked\".

## 2.6 Weak Sentence Constructions

- FLAG phrases beginning with \"there is\" or \"there are\".

- FLAG the use of contractions with future tense (e.g., \"he\'ll\", \"she\'ll\", \"they\'ll\").

- FLAG the use of \"suddenly\".

- FLAG sentences that begin with a gerund (\"-ing\" form as subject).

- FLAG \"was \[verb\]-ing\" or \"were \[verb\]-ing\" constructions (progressive past tense).

> ***Note:** \"In the process of \[verb\]-ing\" may be auto-fixed to \"\[verb\]-ing\" by Rule 1.11, which could introduce a gerund-started sentence --- this flag will catch those cases.*

## 2.7 Telling vs. Showing

- FLAG use of telling language (including -ed and -ing variants): feel, felt, hear, heard, saw, see, smell, taste.

- FLAG other telling indicators (including -ed and -ing variants): angrily, as, believe, consider, hope, knew, notice, pray, realize, recognize, stare, supposed, think, thought, was, were, when, wonder.

- FLAG \"could\" constructions: could see, could hear, could smell, could taste, could feel.

- FLAG \"the \[sense\] of\" constructions: the sight of, the sound of, the smell of, the feel of, the taste of.

## 2.8 Overused Physical Actions & Body Parts

- FLAG overused action tags: nod/nods/nodded, smile/smiles/smiled, grin/grins/grinned, sigh/sighs/sighed.

- FLAG \"animate body part\" constructions where a body part performs an action independently (e.g., \"his hand reached\", \"her eyes found\").

## 2.9 Vague & Subjective Language

- FLAG vague words: about, almost, appear/appeared, approximate/approximately, lots, many, nearly, roughly, seem/seemed/seems, \"a lot\", \"give or take\", \"look as if\", \"more or less\".

- FLAG words with no objective meaning: odd, strange, repulsive, unsettling, surprising, queer, exotic, upsetting, uncanny, unusual, weird, pleasant, beautiful, ugly, delightful, striking.

## 2.10 Masked Verbs

- FLAG masked verbs --- noun forms used where a verb would be stronger (e.g., \"give assistance\" → \"assist\"). Look for nouns ending in -ance, -edge, -ery, -ity, -ment, -sion, -tion preceded by: make, give, achieve, have, reach, take, undertake.

## 2.11 Profanity

- FLAG any instances of profanity.

# PART THREE --- Chicago Manual of Style Supplement

This supplement extends the Editing Commands rule set (Part Two) with mechanical and judgment-based rules drawn from Chicago Manual of Style conventions, restated here in original language rather than quoted from CMOS directly. It is organized in the same FIX/FLAG structure as Part Two and is meant to be merged into the same single editing pass --- not run as a separate CMOS-specific pass over the manuscript. Section 3 (CMOS FIX Rules) should run alongside Section 1 during Step 1 of the Order of Operations (Part One, Section 5); Section 4 (CMOS FLAG Rules) should run alongside Section 2 during Step 2. All FIX rules --- from either section --- still complete before any FLAG rules run.

------------------------------------------------------------------------

# SECTION 3 --- CMOS FIX Rules

Apply these rules in the order listed, immediately following Section 1\'s rules, before any FLAG rules run.

**3.1 Numbers Over One Hundred**

- Numbers greater than one hundred remain in numeral form (e.g., \"250 soldiers,\" \"1,200 years\") --- do not spell out.

*Note: This extends Rule 1.7, which covers numbers under one hundred. Together, the two rules cover the full range.*

**3.2 Numeral Ranges**

- Use an en-dash (--), not a hyphen, between two numerals indicating a range (e.g., \"10--15 minutes,\" \"2020--2024\").

*Note: Do not apply this to hyphenated compound numbers (e.g., \"twenty-two\") --- only to two-numeral ranges.*

**3.3 Percent**

- In narrative prose, spell out \"percent\" rather than using the \"%\" symbol (e.g., \"ninety percent,\" not \"90%\"), including in dialogue.

**3.4 Time of Day --- Format**

- Numerals paired with a.m./p.m. use lowercase letters and periods, no space before the numeral's adjacent letters (e.g., \"2:03 p.m.,\" not \"2:03 PM\" or \"2:03 P.M.\").

*Note: Spelled-out time expressions (\"two o'clock,\" \"half past nine\") are unaffected --- see Rule 1.7.*

**3.5 Adverb--Adjective Compound Modifiers**

- Remove the hyphen from a compound modifier where the first word is an adverb ending in \"-ly\" (e.g., \"quickly moving target,\" not \"quickly-moving target\").

*Note: This applies only to \"-ly\" adverbs. Other compound modifiers before a noun may still require a hyphen --- see Rule 4.2, which is judgment-based.*

**3.6 Numeral Starting a Sentence**

- A numeral must never begin a sentence. Spell it out (e.g., \"Twelve soldiers waited,\" not \"12 soldiers waited\").

*Note: If spelling out the number reads awkwardly at the size involved (e.g., a four-digit year), flag for restructuring instead --- see Rule 4.7.*

------------------------------------------------------------------------

# SECTION 4 --- CMOS FLAG Rules

These rules require editorial judgment. Mark instances with a yellow highlight for review, per the Voice & Intent Override --- do not auto-correct. Run alongside Section 2 during Step 2 of the Order of Operations.

**4.1 Singular Possessive of Proper Nouns Ending in \"s\"**

- FLAG only where the manuscript is internally inconsistent --- mixing \"Jacques'\" and \"Jacques's\" for the same or comparable names within the document.

*Note: CMOS prefers adding 's even to names ending in s ("Jacques's"). This manuscript currently uses the bare apostrophe consistently throughout. Do not flag or correct instances that follow the manuscript's own established, consistent convention --- see the Conflicts section below.*

**4.2 Compound Modifiers (General)**

- FLAG compound modifiers before a noun where hyphenation is unclear or inconsistent (e.g., \"well-known\" vs. \"well known,\" \"small-town\" vs. \"small town\").

*Note: Hyphenate before the noun, not after a linking verb, as a general guideline --- but treat as a flag, not an auto-fix, since many of these are established compounds with their own conventions.*

**4.3 Formal Titles vs. Generic References**

- FLAG capitalization of a title where it\'s ambiguous whether it\'s being used as part of a name (\"Professor Dubois\" --- capitalize) or generically (\"the professor said\" --- lowercase).

**4.4 Compass Directions and Regions**

- FLAG capitalization of directional words where it\'s ambiguous whether they refer to a literal compass direction (lowercase: \"drove north\") or a recognized regional name (capitalize: \"grew up in the South\").

**4.5 Italicization of Foreign or Latin Phrases**

- FLAG inconsistent italicization of the same foreign-language phrase or word across the manuscript (e.g., if \"memento mori\" is italicized in one instance and not another).

*Note: This flags inconsistency only. It does not relitigate an already-consistent stylistic choice already established in the manuscript.*

**4.6 Quotation Mark Nesting**

- FLAG any instance where a single quotation mark appears to be used for primary dialogue (instead of double quotes) or where nested quotation marks are reversed (double used inside double, or single used as the outer mark).

**4.7 Awkward Spelled-Out Numbers**

- FLAG a sentence-initial number (see Rule 3.6) where spelling it out produces an awkward result, so the author can consider restructuring instead.

**4.8 Deity / Invented Proper-Noun Capitalization**

- FLAG inconsistent capitalization of invented in-world proper nouns --- deity names, titles, or pantheon references --- where the same term appears both capitalized and lowercase without an apparent reason (e.g., \"the Gods\" vs. \"the gods\" referring to the same collective).

*Note: This is a project-specific extension of CMOS\'s general proper-noun capitalization principle, included here because it\'s the same category of judgment call.*

**Conflicts & Decisions Needed**

Two points where this supplement\'s CMOS-based guidance diverges from, or extends, the existing rule set. Both require an author decision before Section 3/4 rules run as FIX (rather than FLAG) rules going forward.

  --------------------------------------------------------- ---------------------------------------------------- --------------------------------------------------------------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Issue**                                                 **CMOS convention**                                  **Current manuscript practice**                                                         **Recommendation**

  Singular possessive of names ending in \"s\" (Rule 4.1)   Add 's ("Jacques's," "Dubois's")                     Bare apostrophe only ("Jacques'," "Dubois'") --- 100% consistent across Chapters 1--5   Leave as-is. The manuscript is already internally consistent; converting to CMOS\'s preferred form would touch a very large number of instances for a stylistic choice with no clarity gain. Recommend codifying the bare-apostrophe form as this project\'s explicit house style exception to CMOS, rather than treating it as an error.

  Number threshold (Rule 3.1)                               Spell out zero through one hundred; numerals above   Existing Rule 1.7 only specifies behavior under 100                                     Not a conflict --- a gap-fill. Rule 3.1 extends Rule 1.7\'s coverage to numbers over one hundred; no author decision needed unless you\'d prefer a different threshold.
  --------------------------------------------------------- ---------------------------------------------------- --------------------------------------------------------------------------------------- -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Once the possessive-form decision is made, Rule 4.1 can be simplified: if the bare-apostrophe form is adopted as house style, Rule 4.1 is removed entirely (no inconsistency is possible if there\'s only one form in use going forward) and the FLAG becomes unnecessary.

------------------------------------------------------------------------

# APPENDIX --- Rule Interaction Notes

The following interactions between rules were identified during consolidation and are documented here for reference:

- \"\--\" → Em-dash (1.2) must run before dash-spacing cleanup (1.2) so newly created em-dashes have their spaces removed.

- Punctuation position fixes (1.3) must run before smart quote reformatting (1.3) to avoid misplacing punctuation relative to the new quote characters.

- All FIX rules (Section 1) must complete before FLAG rules (Section 2) run, so flags reflect final corrected text.

- \"In the process of \[verb\]-ing\" → \"\[verb\]-ing\" (Rule 1.11) may create new gerund-started sentences, which will then be caught by the gerund flag (Rule 2.6). This is the intended behavior.

- \"Said\" is listed in both glue words and overused words. It should be flagged once, not twice.

- \"That\" has two rules: Rule 1.12 (auto-fix when unambiguous) and Rule 2.2 (flag when uncertain). Both can apply to different instances in the same document.
