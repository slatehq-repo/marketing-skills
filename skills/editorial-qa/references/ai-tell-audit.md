# AI-tell audit (gate 4)

The question is not "was AI used?" (it usually was) but "would a careful editor ship this?". This file is for detecting and reporting tells with counts and locations. The fixes themselves belong to the `humanizer` skill; each row here has a one-line example so the writer sees what the finding means. Examples are invented.

## How to run it

1. **Take the samples.** First 200 words; two paragraphs from the middle 60% of the piece; last 200 words. On a piece under 800 words, read all of it.
2. **Mark strong tells in the samples** using table A. Count each distinct pattern once per sample, with its location.
3. **Count the countable tells across the whole piece** using table B.
4. **Apply the thresholds** in table C and write the gate result.
5. **Check the author's voice rules or samples** before reporting a tell the brand uses on purpose (some brands use dashes or rhetorical questions). Those aren't findings.

## A. Strong tells (one sighting is a finding)

| Tell | What it looks like | Example finding and fix |
|---|---|---|
| Staged contrast | "It's not just X, it's Y"; "This isn't about X. It's about Y."; "…, no code required." | "Churn isn't a support issue, it's a product issue" → state the evidence-backed claim: "Most churned accounts never used the reporting module." (only if the data shows it) |
| One-line closer | A one-sentence paragraph restating the last one; "That's the difference."; "Read that again." | Cut it, or replace it with the consequence it implies |
| Fragment row | "Faster. Smarter. Simpler." | Merge into one sentence with a fact |
| Announced point | "Here's the thing:", "Let's break it down.", "The best part?", "Spoiler:" | Delete the run-up |
| Self-answered question | "The result? 40% fewer tickets." | "Tickets fell 40%." |
| Fake-depth saying | "At its core…", "The real question is…", "X is the new Y" | Replace with the specific claim, or cut |
| Objection nobody raised | "Don't get me wrong…", "This isn't to say…", "To be clear…" | Cut the defence, keep the claim |
| Inflated significance | "plays a pivotal role", "marks a turning point", "has never been more important" | State the plain fact |
| "-ing" tail | "…, ensuring alignment across teams", "…, empowering marketers to…" | Cut, or turn into "so <real consequence>" |
| Unnamed authority | "Studies show", "Experts agree", "Many leading brands" | Name and link the source, or cut (also a gate 2 finding) |
| Universal opener | An opening sentence about the era, the fast-moving world or rising pressure | Open with the reader's situation or the answer |
| Audience sweep | "Whether you're a startup or an enterprise…" | Write to the briefed reader |
| Stock pitch phrase | "Look no further", "Say goodbye to X", "Take it to the next level", "We've got you covered" | Cut |
| Document talk | "In this article, we'll explore…", "As mentioned above", "In conclusion" | Start with the subject; cut navigation sentences |
| Heading echo | "## Pricing" followed by "Pricing matters." | Delete the echo |
| Empty ending | "The future looks bright." "Happy optimising!" | End on the last useful fact or the CTA |
| Chatbot leftover | "Certainly!", "I hope this helps", "Let me know if you'd like…", "Here's the revised version:" | Delete. Any one of these is an automatic return |
| Knowledge-limit hedge | "As of my last update…", "While details are scarce, it's likely…" | State what the source shows or cut; never keep a guess |
| Bold-label list | Every bullet begins "**Label:**" and the sentence repeats the label | Rewrite as a sentence or a plain list |

## B. Countable tells (measure across the whole piece)

| Tell | How to count | Flag at |
|---|---|---|
| Dashes used as joints | Em dashes and spaced hyphens between clauses, per 1,000 words | More than 4 per 1,000 words, unless the voice uses them |
| Groups of three | Lists of exactly three adjectives, benefits or examples, per 1,000 words | More than 3 per 1,000 words, or two in one sentence |
| Stock vocabulary | Words from the stock list in the `humanizer` skill (delve-type verbs, puffery adjectives, abstract "landscape") per 1,000 words | More than 5 per 1,000 words, or three in one paragraph |
| Hedge stacks | Two or more qualifiers on one claim ("can potentially", "may often") | More than 2 in the piece |
| Bridging filler | "That said", "With that in mind", "Moving on", "Now let's look at" as sentence openers | More than 3 in the piece |
| "However" and "On the other hand" | Count as sentence openers | More than 4 per 1,500 words |
| Repeated openers | Three or more consecutive sentences starting with the same word | Any run |
| Uniform rhythm | In each sample, the shortest and longest sentence differ by fewer than 8 words | Two or more samples |
| Bold density | Bolded phrases inside body paragraphs, excluding warnings and first-use definitions | More than 1 per 300 words |
| Emoji | Any emoji in an article, report, email or doc | Any, unless the voice allows them |

These thresholds are working defaults for review, not laws. A brand with a sample that breaks one on purpose is exempt from that one.

## C. Thresholds and gate result

| Situation | Gate 4 result | Route |
|---|---|---|
| Any chatbot leftover or knowledge-limit hedge | Fail | Return; `humanizer` pass required |
| 3 or more distinct strong tells across the samples | Fail | Return; `humanizer` pass required |
| Middle samples carry most of the tells while the ends are clean | Fail | Return with "drift in sections <n>–<m>" |
| 1–2 strong tells, or countable tells over the flag line | Flag | Writer or editor fixes inline; list each |
| No strong tells; countable tells under the lines | Pass | — |

## Reporting

One line per finding: tell, location, count where relevant, and the fix direction.

> AI tells, fail. Samples show 4 distinct strong tells: staged contrast (intro, sentence 2), self-answered question (H2 "Results", para 1), fragment row (H2 "Results", para 3), empty ending (last paragraph). Whole piece: 9 dash joints per 1,000 words (house style: none). Route: humanizer pass, then recheck the four locations.

Two reminders for the report:
- Removing tells without adding specifics produces correct, empty text. If the fix needs a fact the draft doesn't have, the finding says what to collect.
- A clean audit doesn't make the facts true. Gate 2 still decides that.
